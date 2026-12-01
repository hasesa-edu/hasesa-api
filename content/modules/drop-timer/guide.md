# Drop Timer: guide's notes

These notes are for the guide only. The module is one 2-hour session for up to 16 students in teams of three or four (dropper, filmer, frame-stepper, recorder; swap roles between drops). It needs one phone with slow-motion video per team (teams can share, taking turns to film; the analysis takes longer than the filming). It needs no electricity beyond charged phones.

The whole module rests on one idea: **if you know where something is at equal small time steps, you know its velocity in each step, and the gradient of velocity against time is its acceleration.** The phone does only one job: it gives you positions at exactly known times. Keep the words consistent: "frame", "frame rate" (frames per second), "time gap" (0.1 s), "velocity in the gap".

---

## Before the session

### 1. Test the phones (the day before, essential)

Find out, on the phones your students will actually use, **how to step through a video one frame at a time.** This is the step most likely to go wrong. Some options:

- In many phones' gallery apps, open the video, tap *Edit* or *Trim*, and drag the frame strip very slowly. Some Android galleries have an *Export frame* or *Capture* view with arrow buttons that move one frame at a time.
- On an iPhone, slow-motion videos can be scrubbed frame by frame in the Photos *Edit* view.
- If a school computer is available, the free program **Tracker** (Open Source Physics) steps through frames and reads positions with a click.

Film one drop yourself and work through step 3 with your own phone. Your numbers are the best answer key.

If no phone has slow motion, normal 30 frames-per-second video still works: 0.1 s is 3 frames. The bottle is more blurred, and you get only about five positions, so expect values of g within 15% rather than 5%.

### 2. Choose the walls

Each team needs a flat, bright wall at least 2.2 m high, with 3–4 m of clear floor in front of it for the filmer. Outside in the shade is best (slow motion needs much more light than normal video; indoor light often gives dark, grainy videos with flicker from tube lights). A plain, light-coloured wall makes the bottle easy to see.

### 3. Shopping

- Masking tape (2 rolls), thick black markers, a measuring tape per team.
- Two identical 330 mL plastic bottles with caps per team. Fill one to the top with **dry** sand the day before, and screw the cap on tight (tape it if it's loose). It weighs about 0.5 kg; the empty one about 15–20 g.
- Paper cupcake cases (bakery-supply shops), 2 per team, or A4 paper to make folded-edge circles about 12 cm across.
- A cushion, folded blanket, or a cardboard box filled with crumpled paper per team.
- Graph paper (2 sheets per team), rulers, calculators.

---

## Safety briefing (read aloud at the start)

- Drop only from as high as you can reach with your feet flat on the floor. **Nobody** stands on a chair, desk or bucket.
- Always drop onto the cushion. No hands, feet or heads under the bottle; nobody tries to catch it.
- Check the sand bottle's cap before every drop; sweep up spilt sand straight away.
- One dropper at the wall; everyone else stands behind the filmer.

The risks are small: a 0.5 kg bottle from 2 m onto a foot hurts, and climbing to drop from higher is the real danger. Watch for it.

---

## Session plan

### Step 1: Too fast to see (15 min)

Drop the two bottles together from about 2 m onto a cushion: they land together (to the eye). Then race the flat sheet against the same sheet crumpled: the ball wins easily. Then drop a cupcake case: it settles into a slow, steady fall. Don't explain.

**Common predictions:** most students say the heavy bottle "should" land first, and many guess an impact speed of 1–2 m/s (the real value is about 6 m/s). Collect their guesses for question 2 on the board.

### Step 2: Film the fall (30 min)

Check every scale against the measuring tape before filming: a scale that starts at the top of the skirting board instead of the floor shifts every height (that doesn't matter for g, but it confuses teams), and uneven gaps between marks do matter.

**Frame rate check.** Expected counts from 0.50 s to 1.00 s on the stopwatch: about **120** frames at 240 fps, **60** at 120 fps. A phone stopwatch screen only updates about 60 times a second, so ±4 frames is normal. If a team counts about 15, their video is normal speed (30 fps): they're not in slow-motion mode.

Watch the first drop of each team. Common problems:

- The bottle swings out from the wall because the dropper pushed it. Drop it with fingers opening sideways.
- The phone is too close (under 2 m) and pointed upwards: big parallax errors. Move it back and level.
- Only the top half of the scale is in the shot. Zoom out or move back.

### Step 3: Find g (35 min)

**Expected results** (sand bottle, released with its bottom at 195 cm, "time 0" chosen at the first frame where it has clearly moved, about 0.05 s after release):

| t (s) | Height (cm) | Fallen in gap (m) | Velocity in gap (m/s) | Plotted at (s) |
|---|---|---|---|---|
| 0.0 | 194 | | | |
| 0.1 | 184 | 0.10 | 1.0 | 0.05 |
| 0.2 | 164 | 0.20 | 2.0 | 0.15 |
| 0.3 | 135 | 0.29 | 2.9 | 0.25 |
| 0.4 | 96 | 0.39 | 3.9 | 0.35 |
| 0.5 | 47 | 0.49 | 4.9 | 0.45 |

Gradient = (4.9 − 1.0) ÷ (0.45 − 0.05) = 3.9 ÷ 0.40 ≈ **9.8 m/s²**. The "extra" per gap is 10, 9, 10, 10 cm: mean ≈ 0.098 m × 100 = **9.8 m/s²**.

**Realistic class results:** 9.0–10.5 m/s². Within 5% is very good; within 10% passes the sign-off. Each centimetre of reading error moves a velocity by 0.1 m/s, so a single bad reading shows up clearly as a point off the line: ask the team to re-read that frame.

**Where students get stuck:**

- Plotting velocities at 0.1, 0.2… instead of the middle of each gap. The gradient comes out the same, but the line no longer passes near the origin of the true fall; insist on mid-gap points because it is correct and it matters later.
- Using the total fallen distance ÷ total time as "the velocity". That's an average from the start; the gradient comes out about half of g. Ask: "velocity in which gap?"
- Mixing cm and m. Velocities of "10, 20, 29" are in cm per 0.1 s, not m/s.
- Stepping the wrong number of frames. With 12 frames at 240 fps, every gap is really 0.05 s, and g comes out four times too small (about 2.5 m/s²); with 48 frames, it comes out four times too big (about 39 m/s²). Ask them to recheck the frame count.

### Step 4: Heavy, light and paper (25 min)

**Expected results:**

- **Sand bottle:** g ≈ 9.8 m/s². Air resistance at 6 m/s is under 1% of its weight.
- **Empty bottle:** a straight line too, with a slightly lower gradient, often **8.5–9.5 m/s²**, and a little flattening near the bottom. By the end of a 1.8 m fall, air resistance is roughly a fifth of its weight. Many teams will find no clear difference; that is a fine result too ("the same within our errors").
- **Cupcake case:** the velocity rises for about 0.2–0.3 s and then levels off at about **1–1.5 m/s**. The flat part is uniform motion (zero acceleration). Flat A4 sheets flutter sideways too much to measure; that's why we use the case.

Key point to draw out: gravity gives every object the **same acceleration**. Air resistance is a separate force that depends on size, shape and speed, not on mass. It matters a lot for a light, wide object and hardly at all for a heavy, compact one.

### Step 5: Explain the drop (15 min)

**Errors and their direction:**

- **Parallax** (bottle closer to the camera than the scale): with the camera at mid-height, positions near the top and bottom are read slightly too far from the middle, so the distances look slightly **bigger**, and g comes out a little **too big**. With the bottle 5 cm from the wall and the camera 3 m back, the effect is under 2%.
- **Blur:** random errors of about ±1–2 cm per reading; they scatter the points, not shift g one way.
- **Frame rate wrong:** if the real rate is lower than you think, each "0.1 s" is really longer, and g comes out too big (g goes as 1/Δt²: a 5% error in frame rate gives a 10% error in g).
- **Air resistance:** always makes the measured value **too small**.

**Answer key for "Use it":** (1) with g = 9.8 and s = 1.8 m: v = √(2 × 9.8 × 1.8) ≈ **5.9 m/s** (compare with their step 1 guesses). (2) t = √(2 × 20 ÷ 9.8) ≈ **2.0 s**.

Do the sign-off conversations during steps 4 and 5, team by team.

---

## Troubleshooting

| Problem | Likely cause and fix |
|---|---|
| Video dark, grainy or flickering | Not enough light, or fluorescent tubes. Move outside into bright shade. |
| Bottle a blur in every frame | Too little light (long exposure), or normal-speed video. Brighter place; check slow-motion mode. |
| g about 4 times too big or too small | Wrong number of frames per gap (half or double). Recheck the frame rate. |
| g about half | Velocities worked out from the start, not per gap. |
| Points don't lie on a line | Mis-read heights, or the bottle tumbled. Re-read the odd frame; re-drop holding the cap. |
| Can't step frame by frame on a phone | Use another team's phone, the computer with Tracker, or film at normal speed and count 3 frames per 0.1 s. |

---

## Judging the sign-off items

- **scale:** check two random marks with the tape; ask why the phone is far back and at 1 m high.
- **frames:** ask how they know their frame rate, and how many frames make 0.1 s (24 at 240 fps, 12 at 120 fps, 3 at 30 fps).
- **positions:** at least five rows, heights in cm, a time every 0.1 s.
- **g-value:** mid-gap plotting, a best-fit line (not dot-to-dot), the gradient worked from two points on the line, a result between 8.8 and 10.8 m/s².
- **air:** must say the bottles fall nearly together because gravity gives the same acceleration to every mass, and the paper is slow because air resistance grows with speed until it balances its weight.
- **errors:** two real errors, each with a direction (too big / too small / scatter), not just "human error".

---

## Notes for experts reviewing this draft

- g in Addis Ababa (about 9° N, about 2,350 m altitude) is taken as **9.78 m/s²**; free-air and latitude corrections give roughly 9.775–9.78. This matches the value used in the Pendulum Clock module. The 0.3% difference from 9.81 is noted as unmeasurable with this method.
- The empty-bottle estimate assumes a 330 mL bottle of about 17 g falling bottom-first, drag coefficient around 0.8, air density about 0.95 kg/m³ at Addis altitude: drag ≈ 20% of weight at 6 m/s, giving an average apparent acceleration a few percent to about 10% below g. Real bottles tumble; please check the stated range.
- The cupcake case's terminal speed (about 1–1.5 m/s) assumes 0.5 g and about 7 cm diameter; thin air at altitude makes it slightly faster than sea-level textbook values.
- The parallax direction depends on where the camera is; the note in step 5 assumes the camera at mid-height of the fall.
- Phone stopwatch displays refresh at about 60 Hz, which limits the frame-rate check to about ±3%. It is good enough to tell 30, 120 and 240 fps apart, which is its purpose.
- We avoid timing from the exact moment of release (t = 0) because it is hard to see in the video; the velocity–time gradient and the "extra distance per gap" method are both independent of where t = 0 is chosen.
