"""The guide's tools. Ported from hasesa-lab-web app/guide/actions.ts and lib/tracker.ts."""

import secrets
import uuid
from dataclasses import dataclass
from datetime import UTC, datetime

from sqlalchemy import delete, exists, func, or_, select, update
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from hasesa_api.content.models import Module
from hasesa_api.models import (
    GuideFeedback,
    ModuleEnrollment,
    QuestionAttempt,
    Signoff,
    StepProgress,
    UnitAssignment,
    UnitProgress,
    User,
)

MAX_FEEDBACK = 2000
MAX_ASSIGNMENT_NOTE = 500
MAX_FLAG_NOTE = 300
MAX_SIGNOFF_NOTE = 1000

# 10 characters without look-alikes (0/O, 1/I/L), e.g. "HX7K-MP3Q9R".
_CODE_ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"


def certificate_code() -> str:
    s = "".join(secrets.choice(_CODE_ALPHABET) for _ in range(10))
    return f"{s[:4]}-{s[4:]}"


async def student_exists(db: AsyncSession, student_id: str) -> bool:
    return bool(await db.scalar(select(exists().where(User.id == student_id))))


# Wrong tries on one question, never answered right, before the tracker flags it.
STUCK_AFTER = 3


@dataclass
class AttemptSummary:
    user_id: str
    last_attempt_at: datetime
    stuck_questions: int


@dataclass
class RosterData:
    students: list[User]
    enrollments: list[ModuleEnrollment]
    steps: list[StepProgress]
    units: list[UnitProgress]
    signoffs: list[Signoff]
    attempt_summaries: list[AttemptSummary]


async def roster_data(db: AsyncSession) -> RosterData:
    """Every student the guide should see: anyone who has started a module,
    answered a question or been assigned a unit. (Not paid_until: every new
    account gets the pilot's date, so that would be everyone who ever signed in.)
    Answers are summarised here, because the raw rows grow without limit."""
    active = or_(
        User.id.in_(select(ModuleEnrollment.user_id)),
        User.id.in_(select(QuestionAttempt.user_id)),
        User.id.in_(select(UnitAssignment.student_id)),
    )
    users = (await db.scalars(select(User).where(active, User.role != "guide").order_by(User.display_name))).all()
    ids = [u.id for u in users]
    if not ids:
        return RosterData([], [], [], [], [], [])

    async def rows(model, col):  # type: ignore[no-untyped-def]
        return list((await db.scalars(select(model).where(col.in_(ids)))).all())

    return RosterData(
        students=list(users),
        enrollments=await rows(ModuleEnrollment, ModuleEnrollment.user_id),
        steps=await rows(StepProgress, StepProgress.user_id),
        units=await rows(UnitProgress, UnitProgress.user_id),
        signoffs=await rows(Signoff, Signoff.user_id),
        attempt_summaries=await attempt_summaries(db, ids),
    )


async def attempt_summaries(db: AsyncSession, user_ids: list[str]) -> list[AttemptSummary]:
    """Per student: when they last answered, and how many questions they've got
    wrong STUCK_AFTER or more times without ever getting right."""
    q = QuestionAttempt
    per_question = (
        select(
            q.user_id,
            func.max(q.created_at).label("last"),
            func.count().filter(q.correct.is_(False)).label("wrong"),
            func.bool_or(q.correct).label("right"),
        )
        .where(q.user_id.in_(user_ids))
        .group_by(q.user_id, q.unit_id, q.question_id)
        .subquery()
    )
    stmt = select(
        per_question.c.user_id,
        func.max(per_question.c.last),
        func.count().filter(per_question.c.wrong >= STUCK_AFTER, per_question.c.right.is_(False)),
    ).group_by(per_question.c.user_id)
    return [AttemptSummary(user_id=u, last_attempt_at=last, stuck_questions=n) for u, last, n in await db.execute(stmt)]


async def student_attempts(db: AsyncSession, student_id: str) -> list[QuestionAttempt]:
    """A student's answers, newest first."""
    stmt = (
        select(QuestionAttempt).where(QuestionAttempt.user_id == student_id).order_by(QuestionAttempt.created_at.desc())
    )
    return list((await db.scalars(stmt)).all())


async def give_feedback(
    db: AsyncSession, guide_id: str, student_id: str, body: str, module_id: str | None, step_id: str | None
) -> str:
    fid = str(uuid.uuid4())
    db.add(
        GuideFeedback(id=fid, student_id=student_id, guide_id=guide_id, module_id=module_id, step_id=step_id, body=body)
    )
    await db.commit()
    return fid


async def assign_unit(db: AsyncSession, guide_id: str, student_id: str, unit_id: str, note: str | None) -> str:
    aid = str(uuid.uuid4())
    db.add(UnitAssignment(id=aid, student_id=student_id, unit_id=unit_id, note=note, guide_id=guide_id))
    await db.commit()
    return aid


async def remove_assignment(db: AsyncSession, student_id: str, assignment_id: str) -> None:
    await db.execute(
        delete(UnitAssignment).where(UnitAssignment.id == assignment_id, UnitAssignment.student_id == student_id)
    )
    await db.commit()


async def set_flag(db: AsyncSession, student_id: str, module_id: str, flagged: bool, note: str | None) -> bool:
    """Flag (or clear) a student's module. False when they haven't started it."""
    res = await db.execute(
        update(ModuleEnrollment)
        .where(ModuleEnrollment.user_id == student_id, ModuleEnrollment.module_id == module_id)
        .values(flagged=flagged, flag_note=note if flagged else None)
        .returning(ModuleEnrollment.user_id)
    )
    found = res.first() is not None
    await db.commit()
    return found


async def sign_off(db: AsyncSession, guide_id: str, student_id: str, m: Module, note: str | None) -> str:
    """Sign off a module and mark it completed. Returns the certificate code
    (an earlier sign-off keeps its code)."""
    now = datetime.now(UTC)
    await db.execute(
        insert(Signoff)
        .values(
            user_id=student_id,
            module_id=m.id,
            checks=[s.id for s in m.signoff],
            note=note,
            guide_id=guide_id,
            signed_at=now,
            certificate_code=certificate_code(),
        )
        .on_conflict_do_nothing()
    )
    await db.execute(
        insert(ModuleEnrollment)
        .values(
            user_id=student_id, module_id=m.id, status="completed", started_at=now, updated_at=now, completed_at=now
        )
        .on_conflict_do_update(
            index_elements=[ModuleEnrollment.user_id, ModuleEnrollment.module_id],
            set_={"status": "completed", "completed_at": now, "updated_at": now, "flagged": False, "flag_note": None},
        )
    )
    code = await db.scalar(
        select(Signoff.certificate_code).where(Signoff.user_id == student_id, Signoff.module_id == m.id)
    )
    await db.commit()
    return code or ""


async def undo_sign_off(db: AsyncSession, student_id: str, module_id: str) -> None:
    await db.execute(delete(Signoff).where(Signoff.user_id == student_id, Signoff.module_id == module_id))
    await db.execute(
        update(ModuleEnrollment)
        .where(ModuleEnrollment.user_id == student_id, ModuleEnrollment.module_id == module_id)
        .values(status="active", completed_at=None, updated_at=datetime.now(UTC))
    )
    await db.commit()
