---
title: Equations of motion
summary: Three short equations that predict where an object will be, and how fast it will go, when its acceleration stays the same, and the one equation for uniform motion.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Motion in a Straight Line", code: "3.4–3.6" }
  - { subject: mathematics, grade: 9, unit: "Solving equations" }
problems:
  - id: bajaj-final-speed
    type: numeric
    q: "A bajaj starts from rest and speeds up at 2 m/s² for 4 s. How fast is it going at the end?"
    answer: 8
    tolerancePct: 1
    unit: "m/s"
    explanation: "v = u + at = 0 + 2 × 4 = 8 m/s. Each second it gains 2 m/s, and there are 4 seconds."
  - id: marble-distance
    type: numeric
    q: "A marble starts from rest on a ramp and accelerates at 0.40 m/s². How far has it rolled after 3.0 s?"
    answer: 1.8
    tolerancePct: 2
    unit: "m"
    explanation: "s = ut + ½at² = 0 + ½ × 0.40 × 3.0² = 0.20 × 9.0 = 1.8 m."
  - id: well-depth
    type: numeric
    q: "You drop a small stone into a well near Debre Berhan and hear it hit the water 1.5 s later. Ignoring air resistance and the time the sound takes to come back up, how deep is the water surface? Use g = 9.8 m/s²."
    answer: 11
    tolerancePct: 3
    unit: "m"
    explanation: "s = ½gt² = ½ × 9.8 × 1.5² = 4.9 × 2.25 ≈ 11 m. (The sound takes about 0.03 s to come back up, so the true depth is a little less.)"
  - id: minibus-stopping
    type: numeric
    q: "A minibus is moving at 15 m/s (54 km/h). The driver brakes, and it slows down at 3.0 m/s². How far does it travel before it stops?"
    answer: 37.5
    tolerancePct: 2
    unit: "m"
    explanation: "Use v² = u² + 2as with v = 0, u = 15 m/s, a = −3.0 m/s²: 0 = 225 − 6.0s, so s = 225 ÷ 6.0 = 37.5 m. That is longer than three minibuses parked end to end."
  - id: three-seconds
    type: numeric
    q: "A marble starts from rest and rolls 10 cm down a ramp in the first second. If its acceleration stays the same, how far has it rolled after 3 seconds?"
    answer: 90
    tolerancePct: 2
    unit: "cm"
    explanation: "From rest, s = ½at², so the distance grows with the time squared. Three times the time gives 3² = 9 times the distance: 9 × 10 = 90 cm, not 30 cm."
  - id: average-of-u-and-v
    type: numeric
    q: "A cyclist speeds up steadily from 2 m/s to 6 m/s in 5 s. How far does she go in that time?"
    answer: 20
    tolerancePct: 2
    unit: "m"
    explanation: "With steady acceleration, the average velocity is halfway between the start and end: (2 + 6) ÷ 2 = 4 m/s. Distance = 4 × 5 = 20 m. This is also the area under the velocity–time graph (a trapezium)."
  - id: odd-numbers
    type: mcq
    q: "A marble starts from rest and speeds up steadily. Which list could be the distances it rolls in the 1st, 2nd, 3rd and 4th half-seconds?"
    choices: ["2, 2, 2, 2 cm", "2, 4, 6, 8 cm", "2, 6, 10, 14 cm", "2, 4, 8, 16 cm"]
    answerIndex: 2
    explanation: "From rest with steady acceleration, the distances in equal time gaps go in the ratio 1 : 3 : 5 : 7 (the odd numbers). 2, 6, 10, 14 is 2 × (1, 3, 5, 7). The totals are 2, 8, 18, 32 cm: 1, 4, 9, 16 times 2, the squares."
  - id: uniform-equation
    type: mcq
    q: "A marble rolls across a flat floor at a steady 0.8 m/s. Which equation gives how far it goes in a time t?"
    choices: ["s = 0.8t", "s = ½ × 0.8 × t²", "s = 0.8 ÷ t", "s = 0.8 + t"]
    answerIndex: 0
    explanation: "In uniform motion the velocity does not change, so distance = velocity × time: s = vt = 0.8t. The ½at² term is zero because a = 0."
---
Once you know an object's acceleration, and it stays the same, you can predict its whole future: where it will be after any time, and how fast it will be going. Galileo found the pattern with rolling balls about 400 years ago. You need only three short equations.

## The letters

| Letter | Means | Unit |
|---|---|---|
| $u$ | velocity at the start | m/s |
| $v$ | velocity at the end | m/s |
| $a$ | acceleration (must stay the same) | m/s² |
| $t$ | time taken | s |
| $s$ | displacement (how far, in a straight line) | m |

The equations below only work when the **acceleration is constant**. This is called **uniformly accelerated motion**: a marble on a straight ramp, a stone falling a few metres, a bus pulling away smoothly.

## Uniform motion: the simplest case

When the velocity does not change, $a = 0$ and

$$s = vt$$

Equal distances in equal times. A position–time graph is a straight line, and a velocity–time graph is flat. A marble rolling on a smooth flat floor is close to uniform motion for a metre or two: friction slows it only a little.

## Equation 1: velocity after a time

Acceleration is the velocity gained each second. After $t$ seconds you have gained $at$:

$$v = u + at$$

**Example.** A bajaj starts from rest ($u = 0$) and accelerates at 2 m/s² for 4 s: $v = 0 + 2 \times 4 = 8$ m/s.

## Equation 2: distance after a time

On a velocity–time graph, the line goes straight from $u$ up to $v$. The **area** under it is the displacement. That area is a rectangle ($u \times t$) plus a triangle ($\tfrac12 \times t \times at$):

$$s = ut + \tfrac12 at^2$$

Starting from rest, $u = 0$, so $s = \tfrac12 at^2$. The distance grows with the **time squared**: twice the time, four times the distance.

There is a friendlier version too. With steady acceleration, the average velocity is halfway between $u$ and $v$:

$$s = \frac{u + v}{2} \times t$$

## Equation 3: speed after a distance

When you know the distance but not the time, use

$$v^2 = u^2 + 2as$$

**Example.** A minibus at 15 m/s brakes at 3.0 m/s². How far until it stops? Here $v = 0$ and $a = -3.0$ m/s² (negative, because it slows down): $0 = 15^2 - 2 \times 3.0 \times s$, so $s = 225 \div 6.0 = 37.5$ m. Double the speed and the stopping distance becomes **four** times longer. That is why speed limits near schools are low.

## The odd-number pattern

Start from rest and look at equal time gaps. With $s = \tfrac12 at^2$, the total distances after 1, 2, 3, 4 gaps are in the ratio $1 : 4 : 9 : 16$. So the distances **in** each gap are

$$1 : 3 : 5 : 7 \ldots$$

the odd numbers. Galileo used this to show that a ball on a ramp has a steady acceleration. You can check it with chalk marks every half second.

## Free fall

A dropped object near the Earth's surface accelerates at $g \approx 9.8$ m/s², if air resistance is small. Use the same equations with $a = g$:

$$v = gt \qquad s = \tfrac12 gt^2 \qquad v^2 = 2gs$$

**Example.** A stone dropped into a well hits the water after 1.5 s. Depth $\approx \tfrac12 \times 9.8 \times 1.5^2 \approx 11$ m.

In Addis Ababa, about 2,350 m above sea level, $g$ is about 9.78 m/s², only about 0.3% less than at sea level. That difference is far too small to see with a phone and a metre stick.

## Finding $a$ from your own measurements

1. **From a velocity–time graph.** Work out the average velocity in each time gap (change in position ÷ time gap), plot it at the middle of the gap, and draw the best straight line. The gradient is $a$.
2. **From one distance and time, starting from rest.** Rearrange $s = \tfrac12 at^2$ to get $a = \dfrac{2s}{t^2}$. A marble that rolls 1.80 m from rest in 3.0 s has $a = 2 \times 1.80 \div 9.0 = 0.40$ m/s².
3. **From a graph of $s$ against $t^2$.** If you start from rest, it is a straight line through the origin with gradient $\tfrac12 a$.

Then **test** the equations: use your $a$ to predict a position or a speed you have not used yet, and measure it. If they agree within your measuring errors, the acceleration really was constant.
