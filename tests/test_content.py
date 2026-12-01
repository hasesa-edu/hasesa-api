"""Content: the real content/ folder must load, follow the course rules, and never
leak answers. Ported from the web app's content, sections, catalogue and
search-index tests. None of these need a database."""

import base64
import json
from pathlib import Path

import httpx
import pytest

from hasesa_api import config
from hasesa_api.content.loader import (
    ContentError,
    get_content,
    load_content,
    module_units,
    mystery_of,
    split_sections,
)

content = get_content()
pytestmark = pytest.mark.anyio


# ---------- the real content ----------


def test_has_modules() -> None:
    assert content.modules


@pytest.mark.parametrize("m", content.modules, ids=lambda m: m.id)
def test_module_rules(m) -> None:
    minutes = sum(s.minutes for s in m.steps)
    assert m.hours * 60 * 0.75 <= minutes <= m.hours * 60 * 1.25, "steps must add up to the module's hours"
    for s in m.steps:
        assert s.sections, f"{s.id} has no named sections"
        assert len(split_sections(s.body)) >= 2, f"{m.id}/{s.id}"
    assert m.steps[0].kind == "hook"
    assert m.steps[-1].kind == "finish"
    units = module_units(m)
    assert units and all(u in content.concepts for u in units)
    assert len({s.id for s in m.signoff}) == len(m.signoff)
    assert mystery_of(m.hook, m.tagline).endswith("?")


def test_every_concept_is_used_by_some_module() -> None:
    used = {u for m in content.modules for u in module_units(m)}
    assert [c for c in content.concepts if c not in used] == []


def test_every_concept_has_at_least_3_problems() -> None:
    for c in content.concepts.values():
        assert len(c.problems) >= 3, c.id


def test_modules_are_listed_easiest_first() -> None:
    order = ["beginner", "intermediate", "advanced"]
    ranks = [order.index(m.level) for m in content.modules]
    assert ranks == sorted(ranks)


# ---------- sections ----------


def test_split_sections_labels_and_kinds() -> None:
    s = split_sections(
        "Intro text\n\n## Safety first\nCareful.\n\n## Do: string up the antenna\n1. One\n\n"
        "## Notice\nHmm\n\n## Theory: just enough\nMaths"
    )
    assert [(x["label"], x["kind"]) for x in s] == [
        ("Start", "other"),
        ("Safety first", "safety"),
        ("Do", "do"),
        ("Notice", "notice"),
        ("Theory", "theory"),
    ]
    assert s[2]["title"] == "Do: string up the antenna"
    assert s[2]["body"] == "1. One"


def test_split_sections_ignores_code_blocks_and_drops_empty_sections() -> None:
    s = split_sections("## Code\n```\n## not a heading\n```\n## Empty\n\n## Last\nx")
    assert [x["title"] for x in s] == ["Code", "Last"]


def test_split_sections_unique_ids() -> None:
    assert [x["id"] for x in split_sections("## Do\na\n## Do\nb")] == ["do", "do-2"]


def test_long_labels_are_shortened() -> None:
    [s] = split_sections("## A very long section title indeed here\nx")
    assert s["label"] == "A very long section ti…"


# ---------- validation errors name the file ----------


def _write(root: Path, rel: str, text: str) -> None:
    f = root / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")


CONCEPT = """---
title: T
summary: S
status: ai-draft
public: true
problems:
  - {id: a, type: mcq, q: "?", choices: ["x", "y"], answerIndex: 1, explanation: "e"}
  - {id: b, type: numeric, q: "?", answer: 1.5e3, explanation: "e"}
---
Body
"""

MODULE = """---
title: M
tagline: T
disciplines: [physics]
level: beginner
hook: "Why?"
goal: G
whatYouBuild: W
hours: 1
status: ai-draft
materials: [{item: I}]
safety: [S]
signoff: [{id: s, text: T}]
publicSample: unit
---
Intro
"""

STEP = """---
title: Step
kind: hook
minutes: 60
units: [unit]
---
## Watch
x
"""


PATH = """---
stages:
  - id: start
    title: Start
    summary: The first stage.
    modules:
      - module: demo
        why: Start here.
---
"""


def _tree(tmp_path: Path) -> Path:
    root = tmp_path / "content"
    _write(root, "concepts/unit.md", CONCEPT)
    _write(root, "modules/demo/module.md", MODULE)
    _write(root, "modules/demo/steps/01-start.md", STEP)
    _write(root, "modules/demo/guide.md", "Guide notes")
    return root


def test_small_tree_loads(tmp_path: Path) -> None:
    c = load_content(_tree(tmp_path))
    [m] = c.modules
    assert m.steps[0].id == "start" and m.steps[0].sections == ["Watch"]
    a, b = c.concepts["unit"].problems
    assert b.answer == 1500 and b.tolerancePct == 2  # YAML number and default tolerance


def test_path_must_list_every_open_module(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _write(root, "path.md", PATH)
    assert [m.module for s in load_content(root).path for m in s.modules] == ["demo"]
    _write(
        root,
        "path.md",
        PATH.replace("stages:", "stages:\n  - id: empty\n    title: E\n    summary: E\n    modules: []"),
    )
    with pytest.raises(ContentError):
        load_content(root)
    _write(root, "modules/other/module.md", MODULE)
    _write(root, "modules/other/steps/01-start.md", STEP)
    _write(root, "modules/other/guide.md", "Guide notes")
    _write(root, "path.md", PATH)
    with pytest.raises(ContentError) as e:
        load_content(root)
    assert "open modules missing from the path: other" in str(e.value)


def test_real_path_covers_every_open_module_once() -> None:
    on_path = [m.module for s in content.path for m in s.modules]
    assert sorted(on_path) == sorted(m.id for m in content.modules if not m.locked)
    assert len(on_path) == len(set(on_path))


async def test_path_is_public(client) -> None:
    r = await client.get("/v1/path")
    assert r.status_code == 200
    assert r.json()[0]["modules"][0] == {"module": "bottle-rocket", "why": content.path[0].modules[0].why}


@pytest.mark.parametrize(
    ("rel", "text", "message"),
    [
        ("modules/demo/steps/01-start.md", STEP.replace("minutes: 60", "minutes: 2"), "steps/01-start.md:\n  minutes"),
        ("modules/demo/steps/02-guide.md", STEP, 'Step id "guide" is reserved'),
        ("modules/demo/steps/2.md", STEP, "Step file must be named NN-slug.md"),
        ("modules/demo/steps/01-start.md", STEP.replace("[unit]", "[nope]"), 'uses unknown concept "nope"'),
        ("modules/demo/guide.md", "", "Module demo is missing guide.md"),
        ("concepts/unit.md", CONCEPT.replace("public: true", "public: false"), "must have public: true"),
        ("concepts/unit.md", CONCEPT.replace("id: b", "id: a"), 'Duplicate problem id "a"'),
        ("concepts/unit.md", CONCEPT.replace("answerIndex: 1", "answerIndex: 2"), "answerIndex is past"),
        ("concepts/Bad_Name.md", CONCEPT, "Concept file name must be a lowercase slug"),
        ("modules/demo/module.md", MODULE.replace("level: beginner", "level: easy"), "module.md:\n  level"),
        ("path.md", PATH.replace("module: demo", "module: nope"), 'unknown module "nope"'),
        (
            "path.md",
            PATH.replace(
                "      - module: demo\n        why: Start here.\n",
                "      - module: demo\n        why: Start here.\n      - module: demo\n        why: Again.\n",
            ),
            '"demo" is already on the path',
        ),
        ("path.md", PATH.replace("why: Start here.", "why: ''"), "path.md:\n  stages.0.modules.0.why"),
    ],
)
def test_invalid_content_is_refused(tmp_path: Path, rel: str, text: str, message: str) -> None:
    root = _tree(tmp_path)
    _write(root, rel, text)
    with pytest.raises(ContentError) as e:
        load_content(root)
    assert message in str(e.value)


# ---------- endpoints ----------

WEB_SECRET = "content-test-secret"


@pytest.fixture
async def client(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("CLIENT_SECRETS", f"hasesa-web:{WEB_SECRET}")
    config.get_settings.cache_clear()
    from hasesa_api.main import create_app

    transport = httpx.ASGITransport(app=create_app())
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as c:
        yield c
    config.get_settings.cache_clear()


def _no_answers(data) -> None:
    text = json.dumps(data)
    for key in ('"answer":', '"answerIndex":', '"explanation":', '"tolerancePct":', '"guide":'):
        assert key not in text, f"{key} leaked"


async def test_module_list_is_public_and_cacheable(client) -> None:
    r = await client.get("/v1/modules")
    assert r.status_code == 200
    assert [m["id"] for m in r.json()] == [m.id for m in content.modules]
    assert "s-maxage" in r.headers["cache-control"]
    _no_answers(r.json())


async def test_module_page_shows_previews_but_not_step_bodies(client) -> None:
    m = content.modules[0]
    r = await client.get(f"/v1/modules/{m.id}")
    assert r.status_code == 200
    data = r.json()
    assert data["publicSample"]["id"] == m.publicSample
    assert [s["id"] for s in data["stepPreviews"]] == [s.id for s in m.steps]
    assert all("body" not in s for s in data["stepPreviews"])
    _no_answers(data)
    assert (await client.get("/v1/modules/nope")).status_code == 404


async def test_public_concept_is_open_without_answers(client) -> None:
    c = next(x for x in content.concepts.values() if x.public)
    r = await client.get(f"/v1/concepts/{c.id}")
    assert r.status_code == 200
    assert len(r.json()["problems"]) == len(c.problems)
    _no_answers(r.json())


async def test_locked_content_needs_sign_in(client) -> None:
    locked = next(x for x in content.concepts.values() if not x.public and not x.locked)
    m = next(x for x in content.modules if not x.locked)
    assert (await client.get(f"/v1/concepts/{locked.id}")).status_code == 401
    assert (await client.get(f"/v1/modules/{m.id}/steps/{m.steps[0].id}")).status_code == 401
    assert (await client.get(f"/v1/modules/{m.id}/guide")).status_code == 403
    assert (await client.get(f"/v1/modules/{m.id}/steps/nope")).status_code == 404
    bad = {"Authorization": "Bearer not-a-token"}
    assert (await client.get(f"/v1/concepts/{locked.id}", headers=bad)).status_code == 401


async def test_search_index_lists_everything_and_nothing_private(client) -> None:
    r = await client.get("/v1/search-index")
    data = r.json()
    assert len(data["modules"]) == len(content.modules)
    assert len(data["units"]) == len(content.concepts)
    assert set(data["modules"][0]) == {"id", "title", "tagline", "mystery", "disciplines", "level", "hours", "locked"}
    assert set(data["units"][0]) == {"id", "title", "summary"}


# ---------- the Grade 9 Physics pilot ----------

PILOT = {
    "measure-the-earth",
    "archimedes-crown",
    "galileos-ramp",
    "camera-obscura",
    "old-units-new-units",
    "build-a-balance",
    "card-vernier",
    "taxi-tracker",
    "drop-timer",
    "marble-racer",
    "bicycle-gears",
    "pulley-power",
    "ramp-and-wedge",
    "well-windlass",
    "slide-and-grip",
    "energy-drop",
    "power-climb",
    "spring-scale",
    "wave-tank",
    "bottle-orchestra",
    "speed-of-sound",
    "measuring-masters",
    "expansion-ring",
    "physics-around-us",
    "bottle-rocket",
    "motion-lab",
    "thermometer",
    "catapult-range",
    "clay-pot-fridge",
    "keep-it-hot",
    "krar-lab",
    "lever-lift",
    "pendulum-clock",
    "sun-oven",
    "better-stove",
    "rift-valley-shake",
    "sun-clock",
}


def test_only_pilot_modules_are_open() -> None:
    assert {m.id for m in content.modules if not m.locked} == PILOT


def test_every_open_module_names_a_textbook_unit_it_is_tagged_with() -> None:
    for m in content.modules:
        if m.locked:
            continue
        assert m.textbookUnit, f"{m.id}: set textbookUnit (1-7)"
        tagged = {
            int(c.code.split(".")[0])
            for u in module_units(m)
            for c in content.concepts[u].curriculum
            if c.subject == "physics" and c.grade == 9 and c.code and c.code[0].isdigit()
        }
        assert m.textbookUnit in tagged, f"{m.id}: textbookUnit {m.textbookUnit} isn't in its tags {sorted(tagged)}"


def test_a_unit_is_locked_only_when_no_open_module_uses_it() -> None:
    open_units = {u for m in content.modules if not m.locked for u in module_units(m)}
    for c in content.concepts.values():
        assert c.locked == (not c.public and c.id not in open_units), c.id


async def test_locked_module_shows_its_overview_but_nothing_else(client) -> None:
    m = next(x for x in content.modules if x.locked)
    r = await client.get(f"/v1/modules/{m.id}")
    assert r.status_code == 200 and r.json()["locked"] is True
    for path in (f"/v1/modules/{m.id}/steps/{m.steps[0].id}", f"/v1/modules/{m.id}/guide"):
        r = await client.get(path)
        assert (r.status_code, r.json()["detail"]) == (403, "This isn't part of the pilot yet."), path
    c = next(x for x in content.concepts.values() if x.locked)
    assert (await client.get(f"/v1/concepts/{c.id}")).status_code == 403
    listed = {x["id"]: x["locked"] for x in (await client.get("/v1/modules")).json()}
    assert {k for k, v in listed.items() if not v} == PILOT


def _basic(client_id: str, secret: str) -> dict:
    return {"Authorization": "Basic " + base64.b64encode(f"{client_id}:{secret}".encode()).decode()}


async def test_bundle_is_only_for_the_website_server(client) -> None:
    assert (await client.get("/v1/content/bundle")).status_code == 401
    assert (await client.get("/v1/content/bundle", headers=_basic("hasesa-web", "wrong"))).status_code == 401
    assert (await client.get("/v1/content/bundle", headers=_basic("hasesa-mobile", ""))).status_code == 401
    r = await client.get("/v1/content/bundle", headers=_basic("hasesa-web", WEB_SECRET))
    assert r.status_code == 200
    data = r.json()
    assert len(data["modules"]) == len(content.modules)
    assert data["modules"][0]["guide"]
    assert r.headers["etag"].strip('"') == (await client.get("/v1/content/version")).json()["content"]
