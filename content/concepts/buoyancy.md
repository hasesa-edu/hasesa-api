---
title: Buoyancy and Archimedes' principle
summary: Why things feel lighter in water, the rule Archimedes found for how big that upward push is, and how weighing in air and in water catches fake gold.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Physics and Human Society", code: "1.1, 1.3–1.4" }
problems:
  - id: stone-volume
    type: numeric
    q: "A cup of water sits on a kitchen scale. A stone of mass 240 g is hung on a thread and held completely under the water, not touching the cup. The scale reading goes up by 90 g. What is the volume of the stone?"
    answer: 90
    unit: "mL"
    tolerancePct: 2
    explanation: "The extra 90 g on the scale is the upthrust. By Archimedes' principle, the upthrust equals the weight of the water pushed aside, so the stone pushed aside 90 g of water. 90 g of water has a volume of 90 mL, so the stone's volume is 90 mL."
  - id: stone-density
    type: numeric
    q: "For the same stone (mass 240 g, volume 90 mL), what is its density?"
    answer: 2.67
    unit: "g/mL"
    tolerancePct: 2
    explanation: "ρ = m/V = 240 g ÷ 90 mL ≈ 2.67 g/mL. That is typical of ordinary rock such as granite."
  - id: nugget-density
    type: numeric
    q: "A gold buyer in Shakiso weighs a nugget: 38.6 g in air. Hanging under water it seems to weigh only 36.6 g. What is the nugget's density?"
    answer: 19.3
    unit: "g/mL"
    tolerancePct: 2
    explanation: "It seems 38.6 − 36.6 = 2.0 g lighter in water, so it pushed aside 2.0 g of water, which is 2.0 mL. Its volume is 2.0 mL, so ρ = 38.6 ÷ 2.0 = 19.3 g/mL, the density of pure gold."
  - id: same-volume
    type: mcq
    q: "A piece of steel and a piece of aluminium have exactly the same volume. Both are held completely under water. Which gets the bigger upthrust?"
    choices: ["The steel, because it is heavier", "The aluminium, because it is lighter", "They get the same upthrust", "Neither gets any upthrust, because both sink"]
    answerIndex: 2
    explanation: "Upthrust depends only on the water pushed aside. Equal volumes push aside equal amounts of water, so the upthrust is the same. The steel still sinks faster because its weight is much bigger than that upthrust."
  - id: upthrust-newtons
    type: numeric
    q: "A jerrycan held under the water of a well pushes aside 5.0 L of water. What is the upthrust on it, in newtons? (5.0 L of water has a mass of 5.0 kg; take g = 9.8 N/kg.)"
    answer: 49
    unit: "N"
    tolerancePct: 2
    explanation: "Weight of water pushed aside = m × g = 5.0 kg × 9.8 N/kg = 49 N. That is the upthrust: why a full jerrycan feels much lighter while it is still under the water."
  - id: floating-boat
    type: numeric
    q: "A small wooden boat of mass 3.0 kg floats on Lake Tana. What mass of water does it push aside?"
    answer: 3.0
    unit: "kg"
    tolerancePct: 1
    explanation: "A floating object is not moving up or down, so the upthrust equals its weight. The upthrust equals the weight of water pushed aside, so the boat pushes aside 3.0 kg of water (3.0 L)."
  - id: salt-water
    type: mcq
    q: "The same steel nut is held under fresh water and then under strong salt water. In which is the upthrust bigger, and why?"
    choices: ["Fresh water, because it is thinner", "Salt water, because the nut pushes aside the same volume but salt water is denser, so that volume weighs more", "The same in both, because the nut's volume does not change", "Salt water, because salt pulls on metal"]
    answerIndex: 1
    explanation: "The upthrust equals the weight of liquid pushed aside. The volume is the same, but each millilitre of salt water weighs more, so the upthrust is bigger. That is why people float more easily in very salty lakes."
  - id: who-balance
    type: mcq
    q: "About 1,800 years after Archimedes, a scientist argued that Archimedes probably caught the cheating goldsmith with a balance in water, not with overflowing water. Who was he?"
    choices: ["Isaac Newton", "Galileo Galilei", "Nicolaus Copernicus", "Marie Curie"]
    answerIndex: 1
    explanation: "In 1586 the young Galileo wrote a short work called 'The Little Balance'. He calculated that the overflow method was far too rough to see the difference, and showed how a balance with both objects hanging in water could."
---
Lift a full jerrycan out of a well. While it is under the water it feels light. As it comes out into the air, it suddenly feels much heavier. The water was helping you: it was pushing the jerrycan **up**.

## The push of water

Any object in a liquid (or a gas) is pushed upwards by it. This upward force is called **upthrust** or **buoyancy**. It is why:

- a stone feels lighter under water,
- a wooden boat floats on Lake Tana,
- a steel ship floats at Djibouti port, even though steel is much denser than water.

Where does it come from? Water pushes on every surface it touches, and it pushes harder the deeper you go. The bottom of an object is deeper than its top, so the upward push on the bottom is bigger than the downward push on the top. The difference is the upthrust.

## Archimedes' principle

How big is the upthrust? Archimedes of Syracuse (about 287–212 BC) found the rule and wrote it down in his book *On Floating Bodies*:

> **An object in a liquid is pushed up by a force equal to the weight of the liquid it pushes aside.**

The liquid an object pushes aside is called the **displaced** liquid. For a completely submerged object, the displaced volume is the object's own volume.

$$\text{upthrust} = \text{weight of displaced liquid} = \rho_{\text{liquid}} \times V \times g$$

With water ($\rho = 1.00$ g/mL), this gives a handy shortcut: **every millilitre of an object under water makes it seem 1 g lighter.**

## Weighing in air and in water

Two easy ways to measure upthrust:

1. **Hang it from a spring balance**, first in air, then under water. The upthrust is the difference between the two readings.
2. **Put a cup of water on a kitchen scale**. Hold the object under the water on a thread, without touching the cup. The water pushes the object up, and the object pushes the water down just as hard, so the scale reading **goes up** by the upthrust.

**Worked example.** A gold-painted ring of nuts has a mass of 150 g. Held under water on a thread, it makes the kitchen scale reading go up by 19 g.

- Upthrust = 19 g of water pushed aside, so its volume is 19 mL.
- Its "weight in water" is $150 - 19 = 131$ g.
- Density $= \dfrac{150\ \text{g}}{19\ \text{mL}} \approx 7.9$ g/mL. That is steel, not gold.

## Catching fake gold

Pure gold has a density of **19.3 g/mL**, much more than silver (10.5 g/mL), copper (8.9 g/mL) or brass (about 8.5 g/mL). Mix a cheaper metal into gold, and the same mass takes up **more volume**. More volume means more water pushed aside, which means more upthrust.

So for any piece of metal:

$$\rho_{\text{object}} = \frac{\text{mass in air}}{\text{mass in air} - \text{mass in water}} \times \rho_{\text{water}}.$$

**Worked example.** A gold buyer in Shakiso weighs a nugget: 38.6 g in air, 36.6 g under water. It lost 2.0 g, so its volume is 2.0 mL, and its density is $38.6 \div 2.0 = 19.3$ g/mL. Pure gold. Gold buyers and jewellers still use this test today, with careful scales.

## Sink or float?

- If the object's **weight is more** than the biggest upthrust it can get (when fully under), it **sinks**. This happens when it is denser than the liquid.
- If its weight is **less**, it rises until only part of it is under the water. Then it **floats**, and it pushes aside exactly **its own weight** of water.

A steel ship floats because its hull is mostly air inside. The whole ship (steel plus air) is less dense than water, so it settles until it has pushed aside its own weight of water.

**Worked example.** A 3.0 kg wooden boat floats. It pushes aside 3.0 kg of water, which is 3.0 L. Load 60 kg of teff on board, and it sinks lower until it pushes aside 63 kg (63 L) of water.

## From a story to a law

The famous story of Archimedes jumping out of his bath shouting "Eureka!" ("I've found it!") was written by the Roman architect Vitruvius about 200 years after Archimedes died, so it may not be exactly true. What matters is what came after. Archimedes stated the rule clearly and showed why it must be true. For over 2,000 years people have tested it in water, oil, salt water, air, on ships, balloons and submarines. It has always worked. A rule that is tested again and again, in many situations, and that predicts results correctly, becomes a **law** of physics.
