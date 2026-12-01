---
title: Motion graphs
summary: Position, speed, velocity and acceleration, and how a position–time or velocity–time graph tells the story of a trip.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Motion in a Straight Line", code: "3.1–3.6" }
  - { subject: physics, grade: 9, unit: "Force, Work, Energy and Power", code: "4.3" }
  - { subject: mathematics, grade: 9, unit: "Linear equations and graphs" }
problems:
  - id: distance-vs-displacement
    type: numeric
    q: "Selam walks 8 m east along a track, then turns and walks 3 m back west. What is her displacement from the start? (Give the size, in metres.)"
    answer: 5
    tolerancePct: 1
    unit: "m"
    explanation: "Displacement only cares where she ends up compared with where she started: 8 − 3 = 5 m east. The distance she walked is 8 + 3 = 11 m."
  - id: average-speed-minibus
    type: numeric
    q: "A minibus travels 100 km from Addis Ababa to Adama in 2.5 hours, including a tea stop. What is its average speed?"
    answer: 40
    tolerancePct: 2
    unit: "km/h"
    explanation: "Average speed = total distance ÷ total time = 100 km ÷ 2.5 h = 40 km/h. The tea stop is part of the total time, so it lowers the average."
  - id: flat-line
    type: mcq
    q: "Part of a position–time graph is a flat (horizontal) line. What was the object doing during that time?"
    choices: ["Moving at a steady speed", "Standing still", "Speeding up", "Moving backwards"]
    answerIndex: 1
    explanation: "A flat line means the position is not changing as time goes on. The gradient is zero, so the velocity is zero: the object is standing still."
  - id: gradient-speed
    type: numeric
    q: "On a position–time graph of a runner, the straight line goes from 10 m at 2 s to 40 m at 8 s. What is the runner's velocity?"
    answer: 5
    tolerancePct: 2
    unit: "m/s"
    explanation: "Velocity = gradient = (40 − 10) ÷ (8 − 2) = 30 ÷ 6 = 5 m/s."
  - id: acceleration-bajaj
    type: numeric
    q: "A bajaj pulls away from a stop. Its velocity goes from 0 to 6 m/s in 4 s. What is its acceleration?"
    answer: 1.5
    tolerancePct: 2
    unit: "m/s²"
    explanation: "a = Δv ÷ Δt = (6 − 0) ÷ 4 = 1.5 m/s². Each second, it goes 1.5 m/s faster."
  - id: curving-graph
    type: mcq
    q: "A position–time graph curves upwards, getting steeper and steeper. What does this tell you?"
    choices: ["The object is slowing down", "The object is standing still", "The object is speeding up", "The object is moving at a steady speed"]
    answerIndex: 2
    explanation: "The gradient of a position–time graph is the velocity. A line that gets steeper means the velocity keeps growing: the object is accelerating."
  - id: vt-area
    type: numeric
    q: "A velocity–time graph of a cyclist is a flat line at 4 m/s from 0 s to 10 s. How far does she go in those 10 s?"
    answer: 40
    tolerancePct: 2
    unit: "m"
    explanation: "Distance = velocity × time = 4 × 10 = 40 m. On the graph, this is the area of the rectangle under the line."
  - id: friction-surface
    type: mcq
    q: "The same bottle rolls off a ramp onto three surfaces. On which one will it most likely stop soonest?"
    choices: ["Smooth concrete floor", "A thick cloth laid on the floor", "A polished tile floor", "It will stop at the same place on all three"]
    answerIndex: 1
    explanation: "The soft, rough cloth gives the biggest friction force against the motion, so the bottle loses its speed fastest and stops soonest."
---
A minibus leaves Addis Ababa. It sits in traffic at Megenagna, speeds up on the expressway, stops for tea, then arrives in Adama. You could describe that trip in many sentences, or in **one graph**.

## Position, distance and displacement

To describe motion along a straight line, first choose a **starting point** (zero) and a **direction** that counts as positive.

- **Position** ($x$): where something is, measured from zero. On a track marked in metres, a student standing at the 6 m mark has $x = 6$ m.
- **Distance**: how far something has travelled in total, along its path. It is never negative.
- **Displacement** ($\Delta x$): the change in position, $\Delta x = x_{\text{end}} - x_{\text{start}}$. It has a direction (a sign).

**Example.** Abebe walks from the 0 m mark to the 8 m mark, then back to the 4 m mark. Distance $= 8 + 4 = 12$ m. Displacement $= 4 - 0 = +4$ m. If he walked all the way back to 0, his distance would be 16 m but his displacement would be **zero**.

## Speed and velocity

**Speed** tells you how fast. **Velocity** tells you how fast **and which way**.

$$\text{average speed} = \frac{\text{total distance}}{\text{total time}} \qquad \text{average velocity} = \frac{\text{displacement}}{\text{total time}} = \frac{\Delta x}{\Delta t}$$

For Abebe's walk, if it took 14 s: average speed $= 12 \div 14 \approx 0.86$ m/s, but average velocity $= 4 \div 14 \approx 0.29$ m/s.

The **instantaneous** speed is the speed at one moment: what a speedometer shows. An average hides the details. A minibus with an average speed of 50 km/h may have stopped for ten minutes and driven at 90 km/h for a while.

The SI unit is metres per second (m/s). To change km/h to m/s, divide by 3.6: $72$ km/h $= 72 \div 3.6 = 20$ m/s.

## Uniform motion

Motion is **uniform** when the velocity stays the same: equal distances in equal times, in the same direction. Then

$$x = x_0 + vt$$

where $x_0$ is the starting position. This is the equation of a straight line, $y = mx + c$, with the velocity $v$ as the gradient.

## Position–time graphs

Put time $t$ on the x-axis and position $x$ on the y-axis.

| Shape | What it means |
|---|---|
| Flat line | Standing still ($v = 0$) |
| Straight line going up | Moving forward at a steady velocity |
| Steeper straight line | Moving faster |
| Straight line going down | Moving backwards (negative velocity) |
| Curve getting steeper | Speeding up |
| Curve getting flatter | Slowing down |

The **gradient** of a position–time graph is the **velocity**:

$$v = \frac{\text{rise}}{\text{run}} = \frac{x_2 - x_1}{t_2 - t_1}$$

On a curve, the gradient at one point (the slope of a line just touching the curve there) is the instantaneous velocity.

## Acceleration

**Acceleration** is how fast the velocity changes:

$$a = \frac{\Delta v}{\Delta t} = \frac{v_{\text{end}} - v_{\text{start}}}{t_{\text{end}} - t_{\text{start}}}$$

Its unit is metres per second **per second**, m/s². An acceleration of 2 m/s² means the velocity grows by 2 m/s every second. A negative acceleration (the velocity getting smaller) is often called **deceleration**.

**Example.** A bottle rolling down a ramp is moving at 0.15 m/s after 0.5 s and at 0.75 m/s after 2.5 s. Then $a = (0.75 - 0.15) \div (2.5 - 0.5) = 0.60 \div 2.0 = 0.30$ m/s².

## Velocity–time graphs

Put time on the x-axis and velocity on the y-axis.

- A **flat** line: steady velocity (no acceleration).
- A straight line **sloping up**: steady acceleration. The **gradient** is the acceleration.
- A line sloping **down**: slowing down.
- The **area** under the line is the displacement. A cyclist at 4 m/s for 10 s covers $4 \times 10 = 40$ m: the area of a rectangle.

**From a table to a velocity–time graph.** If you know the position every second, the average velocity in each one-second gap is the change in position divided by 1 s. Plot it at the **middle** of the gap (at 0.5 s, 1.5 s, 2.5 s…).

## Friction slows things down

**Friction** is a force that acts where two surfaces touch, and it always pushes **against** the motion (or against the motion that would happen). Rough surfaces like sandpaper, cloth or a layer of sand give more friction than smooth tiles or a bare plank.

A bottle rolling across a floor slows down because friction (and the floor squashing a little under it) acts backwards on it. Its velocity–time graph slopes down, and the bigger the friction, the steeper the slope and the sooner it stops. That is why minibus drivers slow down on wet or sandy roads: less friction between the tyres and the road means a much longer distance to stop.

Friction is not always bad. Without it, you could not walk, a bajaj could not start, and nothing would stay where you put it.
