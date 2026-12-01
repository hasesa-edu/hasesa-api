---
title: Thermal expansion
summary: Why solids, liquids and gases grow when they warm, how to calculate the change in length with ΔL = αLΔT, and why rails, bridges and power lines are built to allow for it.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Temperature and Thermometry", code: "7.7" }
  - { subject: mathematics, grade: 9, unit: "Solving equations" }
problems:
  - id: rail-length
    type: numeric
    q: "A 25 m steel rail near Dire Dawa warms from 10 °C at dawn to 60 °C in the afternoon sun. Steel has α = 0.000012 per °C. How much longer does the rail get, in millimetres?"
    answer: 15
    unit: "mm"
    tolerancePct: 2
    explanation: "ΔT = 60 − 10 = 50 °C. ΔL = αLΔT = 0.000012 × 25 m × 50 = 0.015 m = 15 mm."
  - id: afar-line
    type: numeric
    q: "An aluminium power line in Afar has a 300 m span between towers. It warms from 15 °C at night to 55 °C at midday. Aluminium has α = 0.000023 per °C. How much longer is the wire at midday, in centimetres?"
    answer: 27.6
    unit: "cm"
    tolerancePct: 2
    explanation: "ΔT = 55 − 15 = 40 °C. ΔL = 0.000023 × 300 m × 40 = 0.276 m = 27.6 cm. This extra length makes the line sag lower, so engineers must leave room under it for trucks and trees."
  - id: find-alpha
    type: numeric
    q: "A 1.00 m copper wire gets 0.51 mm longer when its temperature rises by 30 °C. What is α for copper? Give your answer as a decimal, per °C."
    answer: 0.000017
    unit: "per °C"
    tolerancePct: 5
    explanation: "Rearrange ΔL = αLΔT to α = ΔL ÷ (L × ΔT). ΔL = 0.51 mm = 0.00051 m. α = 0.00051 ÷ (1.00 × 30) = 0.000017 per °C, or 1.7 × 10⁻⁵ per °C."
  - id: pavement-gap
    type: numeric
    q: "Concrete pavement slabs in Addis Ababa are 4 m long. Concrete has α = 0.000012 per °C. How wide a gap (in mm) is needed for a temperature rise of 35 °C?"
    answer: 1.68
    unit: "mm"
    tolerancePct: 2
    explanation: "ΔL = 0.000012 × 4 m × 35 = 0.00168 m = 1.68 mm. Builders leave a bit more than this, often filled with a soft material."
  - id: bimetal-bend
    type: mcq
    q: "A strip of aluminium foil is glued to a strip of paper. When it is warmed, which way does it curl?"
    choices: ["Towards the foil side: the foil ends up on the inside of the curve", "Towards the paper side: the foil ends up on the outside of the curve", "It stays straight", "It twists into a spiral"]
    answerIndex: 1
    explanation: "The foil grows more than the paper (paper hardly grows, and it even shrinks a little as it dries). The longer layer must be on the outside of a curve, so the strip bends with the foil outside."
  - id: jar-lid
    type: mcq
    q: "A metal lid is stuck on a glass jar of honey. Why does holding the lid under hot tap water help?"
    choices: ["Hot water makes the honey thinner", "The metal lid expands more than the glass, so it loosens", "Hot water makes the glass shrink", "The water acts like oil"]
    answerIndex: 1
    explanation: "The lid warms first and metal expands more than glass for each degree. The lid grows a tiny bit bigger than the glass neck, and the grip loosens."
  - id: water-four
    type: mcq
    q: "In winter, a lake in a cold country freezes on top, but fish survive at the bottom in water at about 4 °C. Why is the bottom water at 4 °C?"
    choices: ["Fish keep it warm", "Water is densest at 4 °C, so the 4 °C water sinks to the bottom", "Ice is heavier than water", "The ground below heats it to exactly 4 °C"]
    answerIndex: 1
    explanation: "Unlike most liquids, water expands as it cools below 4 °C. So water at 4 °C is the densest and sinks; colder water and then ice float on top and act like a blanket."
  - id: hot-metal
    type: mcq
    q: "Your guide has just heated a steel washer in a flame. After 20 seconds it looks exactly as it did before. What should you do?"
    choices: ["Pick it up: it looks cold, so it is cold", "Touch it quickly with one finger to test", "Treat it as hot: move it only with tongs or drop it into water", "Blow on it for 5 seconds, then pick it up"]
    answerIndex: 2
    explanation: "Metal at 200 °C looks just the same as metal at 20 °C. It only glows when it is far hotter. Assume heated metal is hot until it has been cooled in water."
---
Most things get a little bigger when they warm up and a little smaller when they cool down. This is **thermal expansion**.

## Why things expand

Everything is made of particles that are always moving. In a solid they jiggle about fixed places; in a liquid and a gas they move around freely. When a material warms up, its particles move faster and push each other further apart. The material takes up more space.

- **Gases** expand the most. Stretch a balloon over the neck of an empty bottle and stand the bottle in hot water: the balloon fills up.
- **Liquids** expand less, but enough to see. That is how a liquid thermometer works: the liquid in the bulb expands up a very thin tube.
- **Solids** expand the least, often less than a millimetre. But the push is huge. A steel rail that can't grow will bend sideways.

## How much does a solid grow?

The change in length $\Delta L$ depends on three things:

- the **original length** $L$ (a long rail grows more than a short one),
- the **temperature change** $\Delta T$,
- the **material**, given by its **expansion coefficient** $\alpha$ (alpha).

$$\Delta L = \alpha \, L \, \Delta T$$

$\alpha$ tells you how much each metre grows for each 1 °C. Its unit is "per °C" (written /°C or °C⁻¹).

| Material | $\alpha$ (per °C) |
|---|---|
| Aluminium | 0.000023 ($2.3 \times 10^{-5}$) |
| Brass | 0.000019 |
| Copper | 0.000017 |
| Steel | 0.000012 |
| Concrete | about 0.000012 |
| Ordinary glass | about 0.000009 |

Steel and concrete have almost the same $\alpha$. That is lucky: steel bars inside concrete grow together with it and don't crack it apart.

## Worked example: the railway in the lowlands

The railway from Addis Ababa to Djibouti runs through the hot Afar lowlands. Suppose a 100 m length of steel rail is laid at 20 °C, and on a summer afternoon the sun heats it to 60 °C.

$$\Delta L = 0.000012 \times 100\ \text{m} \times (60 - 20) = 0.048\ \text{m} = 4.8\ \text{cm}$$

Almost 5 cm! Old railways, like the first Ethiopia–Djibouti line built over a hundred years ago, used short rails with small **gaps** between them. Modern lines often weld the rails into very long pieces and clamp them down hard, so the rail can't move and the force is held by the sleepers and stones. Either way, engineers must plan for expansion.

## Worked example: finding α from an experiment

A team stretches a 1.20 m steel wire and warms it by about 30 °C with a hair dryer. A clever pointer shows that the wire grew by 0.43 mm. What is $\alpha$?

Rearrange the formula: $\alpha = \dfrac{\Delta L}{L \, \Delta T} = \dfrac{0.00043}{1.20 \times 30} = 0.000012$ per °C. That matches steel.

## Using expansion: bimetallic strips

Fix two different metals together in a strip, say brass and steel. When it warms, the brass grows more than the steel, so the strip **bends**, with the brass on the outside of the curve. Bimetallic strips switch off electric irons and kettles, and turn the needles of some dial thermometers. You can make a weak one from aluminium foil pressed onto paper.

## Living with expansion

- **Bridges and flyovers** have **expansion joints**: metal teeth across the road that leave room for the deck to grow.
- **Pavements and concrete floors** are laid in slabs with small gaps between them.
- **Power and telephone lines** are hung with some sag. On a hot day they sag more; on a cold night they tighten.
- **Glass**: pour boiling water into a thick cold glass and it may crack, because the inside grows before the outside.
- **Jar lids**: run hot water over a stuck metal lid. It expands more than the glass and loosens.

## Water is strange

Water does something odd. As it cools from 4 °C down to 0 °C, it **expands** instead of shrinking. And when it freezes, it expands by about 9%. So ice floats, water pipes can burst in frost, and lakes freeze from the top down. Water at 4 °C is the densest, so it sinks to the bottom of a cold lake, and fish survive there.

## Safety

Hot metal looks exactly like cold metal. A washer at 300 °C doesn't glow. Move heated things only with **tongs**, put them down on a **heat-proof mat**, and cool them in water before anyone touches them.
