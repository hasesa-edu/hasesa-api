# Marble Racer: guide's notes

These notes are for the guide only. The module is one 2-hour session for up to 16 students in teams of four (releaser, two spotters, recorder; swap roles every run). It runs indoors on a smooth floor and needs no electricity beyond charged phones.

The whole module rests on one idea: **a steady acceleration makes motion predictable.** Measure the acceleration once, early in the run, and the equations of motion tell you the time, distance and speed for the rest of it. Students then check the predictions with a stopwatch. Keep the words consistent: "click" (every 0.5 s), "gap" (the distance rolled between two clicks), "uniform motion" (equal gaps), "uniformly accelerated motion" (gaps growing by the same amount each time).

---

## Before the session

### 1. Shopping

- Plastic cable trunking (the square channel electricians use to hide wires), about 25 mm wide, in 2 m lengths: **two per team**. Electrical shops in Merkato sell it. Take the lids off; you only need the channel. Check a marble rolls smoothly along the flat bottom.
- Glass marbles all the same size, 3 per team plus spares (toy sellers in Merkato, or kiosks near schools).
- Masking tape, fine markers, a measuring tape or metre stick per team.
- Exercise books or bricks to raise the track: enough for 15 cm per team.
- A folded cloth or shoe box lid per team to stop the marble at the end.
- Install a metronome app on your phone. Students need one per team (set to 120 beats per minute); a free app is fine. If phones are scarce, run one loud metronome for two neighbouring teams.

### 2. Set up the hook track (before students arrive)

Use one team's track, with **no** flat part. Raise the top end about **6–7 cm** above the 2.0 m mark. Adjust the height until a marble released on a click (metronome at **60** beats per minute) reaches about **10 cm** at the first click. Then it should be at about 40 cm at the second click and 90 cm at the third. Practise twice: release by lifting a finger, never by pushing.

### 3. Try the method yourself

Run step 2 once at 10 cm height. The spotter method takes practice; your own numbers are the best answer key. Trunking from different shops differs a little.

---

## Safety briefing (read aloud at the start)

- Tracks lie on the floor along a wall, out of walkways.
- Count marbles out and in. A marble on the floor is a slipping hazard: pick up strays at once.
- Marbles are a choking hazard for small children. They stay in the classroom.
- Raise tracks only with stable piles on the floor.

The real risk here is someone slipping on a stray marble. Keep a tray or cup for each team's marbles.

---

## Session plan

### Step 1: Galileo's race (15 min)

Release on a click; a student puts tape next to the marble on each click (1, 2, 3 s). The gaps are about 10, 30 and 50 cm: they grow. Then raise the top end a few centimetres and roll again: it's clearly faster. Don't explain.

**Common predictions:** most students say "30 cm after 3 s". Some say "a bit more than 30". Very few say 90. Many expect the marble to "keep speeding up" on a flat floor, or to stop quickly.

### Step 2: Mark the race (35 min)

Check each team's height: the start line must be **10 cm** above the 2.0 m mark (measure both from the floor and subtract; the floor may not be level).

**Expected results** (height 10 cm, slope 2.0 m; a real marble in trunking usually gives about 0.30–0.34 m/s²):

| t (s) | Position (m) | Gap (m) | Velocity in gap (m/s) | Plotted at (s) |
|---|---|---|---|---|
| 0 | 0 | | | |
| 0.5 | 0.04 | 0.04 | 0.08 | 0.25 |
| 1.0 | 0.16 | 0.12 | 0.24 | 0.75 |
| 1.5 | 0.36 | 0.20 | 0.40 | 1.25 |
| 2.0 | 0.64 | 0.28 | 0.56 | 1.75 |
| 2.5 | 1.00 | 0.36 | 0.72 | 2.25 |
| 3.0 | 1.44 | 0.44 | 0.88 | 2.75 |

Gradient = (0.88 − 0.08) ÷ (2.75 − 0.25) = 0.80 ÷ 2.5 = **0.32 m/s²**. The gaps are in the ratio **1 : 3 : 5 : 7 : 9 : 11**. Running totals 1, 4, 9, 16, 25, 36 are the square numbers: that's why the odd numbers appear, and it's the same as $s = \tfrac12 at^2$.

Real spotter data scatter by ±2–4 cm, so the first gap (only 4 cm) is the least reliable; the ratio pattern is clearest from the 2nd gap on. Accept accelerations from 0.25 to 0.40 m/s².

**Where students get stuck:**

- Spotters point late (reaction time). Their positions are all a little too far along. It shifts the graph but hardly changes the gradient. Tell them to *expect* the click.
- The releaser pushes or lets go late. Then position 0.5 s is far too big. Re-run.
- Plotting velocities at 0.5, 1.0… instead of the middle of each gap.

### Step 3: Test the equations (25 min)

**Answer key** (with a = 0.32 m/s², s = 2.0 m):

- $t = \sqrt{2s \div a} = \sqrt{4.0 \div 0.32} = \sqrt{12.5} \approx$ **3.5 s**.
- $v = \sqrt{2as} = \sqrt{2 \times 0.32 \times 2.0} = \sqrt{1.28} \approx$ **1.13 m/s**.
- Check: $v = at = 0.32 \times 3.54 \approx 1.13$ m/s. ✓

Measured mean times are usually within **5%** of the prediction (3.4–3.7 s). A larger gap often means the height in step 2 was different from now (books moved) or the acceleration came from wrong early points. A prediction that "fails" honestly, with a sensible reason, is as good as one that passes; reward the reasoning.

Common mistake: computing $t = \sqrt{2s} \div a$ or $\sqrt{s \div a}$. Ask them to check units and the rearrangement (the same as Example 3 in *Rearranging formulas*).

### Step 4: On the flat (20 min)

**Expected results:** gaps on the flat of about **0.50–0.55 m** per half second, nearly equal, with the last gap a few centimetres shorter. Speed ≈ **1.0–1.1 m/s**, a little below the predicted 1.13 m/s: the joint takes a little speed, and rolling friction slows the marble slowly. If a team's flat speed is much lower (under 0.8 m/s), the joint is bumpy: re-tape it.

At 1 m/s the spotters have to be quick. The stopwatch method over 2.0 m (about 1.9 s) is a good backup.

**Velocity–time sketch:** a straight line rising from 0 to about 1.1 m/s over 3.5 s (gradient 0.32 m/s²), then an almost flat line (gradient close to 0, very slightly negative).

**Puzzle:** rolling friction (the marble and the plastic squash a tiny bit) and a little air resistance slow it. On a 20 m track it would slow down and eventually stop; on a perfectly smooth, hard track it would keep going. That is Newton's first law, which students meet in Unit 4.

### Step 5: Race the slopes (25 min)

**Expected results:**

| Height | Mean time for 2.0 m | a = 2s ÷ t² |
|---|---|---|
| 5 cm | about 5.0 s | about 0.16 m/s² |
| 10 cm | about 3.5 s | about 0.32 m/s² |
| 15 cm | about 2.9 s | about 0.48 m/s² |

The graph of a against height is close to a **straight line through the origin**: double the height, double the acceleration (for gentle slopes). It may cross the x-axis at a small positive height: below about 0.5–1 cm the marble hardly rolls at all because of rolling friction.

**The mystery:** with $s = \tfrac12 at^2$ from rest, 3 times the time gives 3² = **9 times** the distance: 9 × 10 cm = **90 cm**. Or with the odd numbers: 10 + 30 + 50 = 90 cm. It is not 30 cm because the marble is going faster every second.

**Vertical slope question:** a good answer is "it would just fall, with acceleration g ≈ 9.8 m/s²". Strong students may extend their line to a height of 2.0 m and get about 7 m/s², not 9.8. Praise this: a rolling marble uses part of its energy to spin, so on any slope it gets only about 5/7 of the acceleration a sliding object would. A vertical marble doesn't roll at all, so it gets the full g.

Do the sign-off conversations during step 5, team by team.

---

## Troubleshooting

| Problem | Likely cause and fix |
|---|---|
| Marble jumps or rattles | Trunking not straight or a bump at the joint. Lay it flat against the wall; smooth the joint with tape. |
| Marble goes much slower than expected | Channel too narrow, so the marble rolls on the side walls. Use wider trunking, or a flat-bottomed groove. |
| Positions at 0.5 s and 1.0 s much too big | Releaser pushed, or let go late. Re-run, lifting the finger on the click. |
| Gaps not growing steadily | Spotters pointing late or early. Practise "expect the click"; take the mean of more runs. |
| Times vary a lot between runs | Different timers' reactions. Use the same timer for a set, take 5 runs. |
| Flat-part gaps shrink fast | The flat track is not level, or the floor is rough. Check with a marble at rest: it should stay still. |

---

## Judging the sign-off items

- **track:** height measured as a difference of two floor heights; marks every 10 cm; ask how they know the marble rolls straight.
- **positions:** at least 6 times, two runs each, means worked out.
- **acceleration:** mid-gap plotting, a best-fit line, a gradient with m/s². Accept 0.25–0.40 m/s² at 10 cm.
- **equations-test:** a prediction written down **before** measuring, the correct rearrangement, five timed runs, and a judgement (pass/fail) with a reason.
- **uniform:** gaps on the flat roughly equal (within a few cm); a speed in m/s; a comparison with $v^2 = 2as$ and a reason for any shortfall.
- **slopes:** three heights, a graph of a against height, and the sentence "doubling the height roughly doubles the acceleration" (or what their data really show).

---

## Notes for experts reviewing this draft

- For a solid sphere rolling without slipping on a flat-bottomed track, $a = \tfrac57 g \sin\theta$. With $\sin\theta = 0.10 \div 2.0 = 0.05$ and g = 9.78 m/s², that gives 0.35 m/s²; the expected values use about 90% of this (0.32 m/s²) for rolling resistance and an imperfect track. If the marble runs on the edges of a groove narrower than itself, $a = g\sin\theta \,/\, (1 + \tfrac25 r^2 / r_{\text{eff}}^2)$, which is lower still. Students are **not** asked to compare with g sin θ; the 5/7 factor appears only in the guide's answer to the vertical-slope question.
- Half-second spotting has a resolution of a few centimetres. The analysis relies on the velocity–time gradient (insensitive to a constant timing offset) rather than on the release instant.
- The "uniform motion on the flat" is only approximately uniform (rolling friction gives a small deceleration, typically under 0.05 m/s² on smooth trunking). Students are told this; please check the wording is not misleading.
- The step 4 flat-speed prediction neglects the loss at the joint, which in practice can be 5–10%.
- The heights (5, 10, 15 cm on 2.0 m) give angles under 5°, so height ∝ sin θ ∝ θ, and a ∝ height is a fair approximation.
