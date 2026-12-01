---
title: Friction
summary: Why shoes slip on wet tiles, why a heavy box is harder to drag, and the simple number that tells you how grippy two surfaces are.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Force, Work, Energy and Power", code: "4.3" }
problems:
  - id: brick-mu-static
    type: numeric
    q: "A 2.5 kg brick sits on a cement floor. You pull it sideways with a spring scale. The highest reading, just before it starts to move, is 14.7 N. Using g = 9.8 N/kg, what is the coefficient of static friction?"
    answer: 0.6
    tolerancePct: 3
    explanation: "The normal force equals the brick's weight on a flat floor: N = 2.5 kg × 9.8 N/kg = 24.5 N. μ = F ÷ N = 14.7 ÷ 24.5 = 0.60. It has no unit, because it is newtons divided by newtons."
  - id: kg-to-newtons
    type: numeric
    q: "A luggage scale reads 1.2 kg while you drag a shoe steadily across a floor. What is the friction force in newtons? (Use g = 9.8 N/kg.)"
    answer: 11.76
    tolerancePct: 2
    unit: "N"
    explanation: "A luggage scale is marked in kilograms, but it really measures force. Each 'kilogram' on the scale means 9.8 N. So 1.2 × 9.8 = 11.76 N, about 11.8 N. Dragging at a steady speed, your pull equals the friction force."
  - id: kinetic-force
    type: numeric
    q: "The coefficient of kinetic friction between a wooden box and a wooden floor is 0.4. The box presses on the floor with a normal force of 30 N. What friction force acts on the box while it slides?"
    answer: 12
    tolerancePct: 2
    unit: "N"
    explanation: "Rearrange μ = F ÷ N to get F = μ × N = 0.4 × 30 N = 12 N."
  - id: graph-gradient
    type: numeric
    q: "A team plots sliding friction force (y-axis) against normal force (x-axis). Their straight line goes through (0, 0) and (40 N, 22 N). What is the coefficient of friction?"
    answer: 0.55
    tolerancePct: 2
    explanation: "The gradient of a friction force against normal force graph is μ. Gradient = rise ÷ run = 22 N ÷ 40 N = 0.55."
  - id: peak-reading
    type: mcq
    q: "You pull a brick with a spring scale, slowly pulling harder. When is the reading highest?"
    choices: ["Before you start pulling", "Just before the brick starts to move", "While it slides at a steady speed", "The reading is the same the whole time"]
    answerIndex: 1
    explanation: "Static friction grows to match your pull, up to a maximum. The reading peaks just before the brick breaks free. Once it slides, kinetic friction is smaller, so the reading drops."
  - id: double-load
    type: mcq
    q: "You stack a second, identical brick on top of the first and drag them together over the same floor. What happens to the sliding friction force?"
    choices: ["It stays the same", "It roughly doubles", "It roughly halves", "It becomes four times bigger"]
    answerIndex: 1
    explanation: "Friction is proportional to the normal force: F = μN. Two bricks press down twice as hard, so the friction is about twice as big. μ itself stays the same, because the surfaces have not changed."
  - id: wet-tile
    type: mcq
    q: "Why do ordinary shoes slip much more easily on a wet, smooth tile than on a dry one?"
    choices: ["The water makes the shoe lighter", "A thin layer of water keeps the sole from gripping the tile, so μ becomes much smaller", "Water increases the normal force", "Wet tiles are colder"]
    answerIndex: 1
    explanation: "The water fills the tiny gaps and lies between the sole and the tile, so the two surfaces can't grip each other well. The normal force hasn't changed, but μ has dropped. Sports shoes with deep grooves push the water out of the way so the rubber can touch the tile."
  - id: harmful-friction
    type: mcq
    q: "Which of these is an example of friction we try to REDUCE?"
    choices: ["Friction between bajaj brake pads and the wheel", "Friction between your shoes and the road", "Friction in a squeaky door hinge", "Friction between your fingers and a pencil"]
    answerIndex: 2
    explanation: "In a hinge, friction wastes energy, wears the metal and makes noise, so we oil it. The other three are useful: without them a bajaj couldn't stop, you couldn't walk, and you couldn't write."
---
Push a heavy sack of teff across the floor and you feel the floor pushing back. Step onto a wet tiled floor in the rainy season and your foot can shoot away from under you. Both are about **friction**: the force that tries to stop one surface sliding over another.

## What friction is

Friction is a force between two surfaces that touch. It always acts **along** the surfaces and **against** the sliding (or the start of sliding).

Even surfaces that look smooth are rough when you look very closely: tiny hills and valleys catch on each other, and the atoms in the two surfaces stick together a little where they touch. To slide, you have to keep breaking these contacts.

This module is about **sliding** friction. When a wheel rolls, there is much less friction, which is why wheels were such a great invention.

## Static and kinetic friction

Pull gently on a brick with a spring scale. At first it doesn't move: friction pushes back exactly as hard as you pull. Pull harder and friction grows to match you. This is **static friction** (static means "not moving").

Static friction has a limit. When your pull reaches it, the brick suddenly breaks free. Now it slides, and you need **less** force to keep it going at a steady speed. The friction on a sliding object is called **kinetic friction** (kinetic means "moving").

| | When | Size |
|---|---|---|
| Static friction | the object is still | anything from 0 up to a maximum |
| Kinetic friction | the object is sliding | about constant, and smaller than the static maximum |

So on a spring scale you see the reading climb, peak, then drop a little when the object starts to slide.

## The normal force

A brick lying on the floor presses down on it. The floor pushes back up with an equal force, called the **normal force** $N$ ("normal" means at right angles to the surface). On a flat floor, with nothing else pushing down, the normal force equals the weight:

$$N = m g$$

where $m$ is the mass in kg and $g = 9.8$ N/kg. A 2.5 kg brick has $N = 2.5 \times 9.8 = 24.5$ N.

The harder two surfaces are pressed together, the bigger the friction. Two bricks stacked up give about **twice** the friction of one.

## The coefficient of friction

Friction is proportional to the normal force:

$$F = \mu N \qquad \text{so} \qquad \mu = \frac{F}{N}$$

The number $\mu$ (the Greek letter "mu") is the **coefficient of friction**. It tells you how grippy a pair of surfaces is. It has no unit, because it is newtons divided by newtons.

- $\mu_s$, the coefficient of **static** friction, uses the peak force just before sliding starts.
- $\mu_k$, the coefficient of **kinetic** friction, uses the force needed to keep sliding at a steady speed.

For the same surfaces, $\mu_k$ is smaller than $\mu_s$.

Some rough values:

| Surfaces | $\mu$ (about) |
|---|---|
| Rubber sole on dry concrete | 0.7–1.0 |
| Brick on cement floor | 0.5–0.7 |
| Wood on wood | 0.3–0.5 |
| Rubber sole on wet smooth tile | 0.2–0.5 |
| Steel on oiled steel | about 0.1 |
| Steel on ice | about 0.03 |

Real values depend a lot on how clean, worn, dusty or wet the surfaces are, so always measure your own.

## Measuring μ with a graph

One measurement can mislead you. A better way: drag the object with 1, 2, then 3 equal loads. Plot the friction force $F$ (y-axis) against the normal force $N$ (x-axis). The points lie close to a straight line through the origin. Its **gradient** is $\mu$.

**Worked example.** A team drags one, two and three bricks (each 2.8 kg) across the classroom floor. The sliding readings on a luggage scale are 1.4 kg, 2.9 kg and 4.2 kg.

- Normal forces: $2.8 \times 9.8 = 27.4$ N, then 54.9 N and 82.3 N.
- Friction forces: $1.4 \times 9.8 = 13.7$ N, then 28.4 N and 41.2 N.
- Gradient through the origin: $41.2 \div 82.3 \approx 0.50$.

So $\mu_k \approx 0.50$ for brick on that floor.

## What changes friction, and what doesn't

- **The surfaces.** Rubber grips better than plastic; rough grips better than polished.
- **Anything in between.** Water, oil, soap, dust or loose sand between the surfaces usually lowers $\mu$ a lot. Dry sand on a tiled floor acts like tiny ball bearings.
- **The normal force.** More push between the surfaces means more friction, but the same $\mu$.
- **Not much: the area.** A brick on its wide face and on its narrow side gives nearly the same friction. The weight is spread over more area, but presses less hard on each part, and the two effects cancel.
- **Not much: the speed.** Kinetic friction is roughly the same at slow and medium sliding speeds.

## Useful and harmful friction

Friction is not good or bad. It depends on what you want.

**Useful friction:**

- Shoe soles on the road. Without friction you couldn't walk at all. On rainy-season mornings, a muddy or wet road lowers $\mu$, and people slip.
- Brakes. A bajaj stops because its brake pads rub on the wheel drum. Wet brakes grip less, so drivers need longer to stop in the rain.
- Tyres on the road, a rope in your hands, a knot holding, a pencil in your fingers.

**Harmful friction:**

- A squeaky door hinge wastes your effort and wears the metal. A drop of oil lowers $\mu$.
- Engine parts rubbing together get hot and wear out, so engines need oil.
- A grinding mill (wefcho or electric) wears its stones and heats the flour.

To **increase** friction: use rougher or rubbery surfaces, deeper treads that push water away, or sprinkle sand or ash on a slippery path. To **reduce** it: polish, oil or grease the surfaces, or use wheels and ball bearings.

## Friction turns movement into heat

Rub your hands together hard: they get warm. When you drag a brick, the work you do against friction becomes heat in the brick and the floor. That's why brakes get hot after a long ride down a hill, and why a match lights when you strike it.
