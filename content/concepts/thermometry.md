---
title: Temperature and thermometers
summary: What temperature measures, how a thermometer scale is built from fixed points, and how to convert between Celsius, Fahrenheit and Kelvin.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Temperature and Thermometry", code: "7.1–7.7" }
  - { subject: mathematics, grade: 9, unit: "Linear equations and graphs" }
problems:
  - id: c-to-f
    type: numeric
    q: "On a hot afternoon in Dire Dawa the thermometer shows 35 °C. What is this in degrees Fahrenheit?"
    answer: 95
    unit: "°F"
    tolerancePct: 1
    explanation: "F = 9/5 × C + 32 = 9/5 × 35 + 32 = 63 + 32 = 95 °F."
  - id: c-to-k
    type: numeric
    q: "The average yearly temperature at Dallol, in the Afar region, is about 34 °C. What is this in kelvin? (Use K = C + 273.)"
    answer: 307
    unit: "K"
    tolerancePct: 0.5
    explanation: "K = C + 273 = 34 + 273 = 307 K. A change of 1 °C is the same size as a change of 1 K; only the zero is different."
  - id: fever-f-to-c
    type: numeric
    q: "A visitor's thermometer reads in Fahrenheit and shows 102.2 °F for a sick child. What is this in °C?"
    answer: 39
    unit: "°C"
    tolerancePct: 1
    explanation: "C = 5/9 × (F − 32) = 5/9 × (102.2 − 32) = 5/9 × 70.2 = 39 °C. That is 2 °C above normal body temperature (37 °C): a fever. The child should see a health worker."
  - id: two-point-scale
    type: numeric
    q: "A bottle thermometer's liquid is 2.0 cm up the straw in ice water (0 °C) and 14.0 cm up in water at 60 °C. Later the liquid stands at 9.5 cm. What temperature does it show, assuming the scale is even?"
    answer: 37.5
    unit: "°C"
    tolerancePct: 3
    explanation: "From 0 °C to 60 °C the liquid rises 14.0 − 2.0 = 12.0 cm, so each centimetre is 60 ÷ 12 = 5 °C. At 9.5 cm it is 9.5 − 2.0 = 7.5 cm above the ice mark: 7.5 × 5 = 37.5 °C."
  - id: rail-gap
    type: numeric
    q: "A 12 m steel rail grows by 0.000012 of its length for every 1 °C it warms. How much longer is it, in millimetres, when it warms from 15 °C on a cold morning to 45 °C in the afternoon sun?"
    answer: 4.32
    unit: "mm"
    tolerancePct: 3
    explanation: "Change in temperature = 45 − 15 = 30 °C. Change in length = 12 m × 0.000012 × 30 = 0.00432 m = 4.32 mm. That is why rails and bridges need small gaps or joints."
  - id: boiling-altitude
    type: mcq
    q: "Water in an open pot boils at about 93 °C in Addis Ababa but at about 100 °C in Djibouti. Why?"
    choices: ["The water in Addis Ababa is cleaner", "The air pressure is lower in Addis Ababa, so the water boils at a lower temperature", "Stoves in Addis Ababa are weaker", "Thermometers read lower at high altitude"]
    answerIndex: 1
    explanation: "Addis Ababa is about 2,355 m above sea level, so there is less air pressing down on the water. Water molecules escape as bubbles more easily, and the water boils at about 93 °C. Djibouti is at sea level, where water boils at 100 °C."
  - id: which-thermometer
    type: mcq
    q: "A health worker wants to check the temperature of many people quickly at a school gate without touching them. Which thermometer fits best?"
    choices: ["A liquid-in-glass lab thermometer", "A mercury clinical thermometer", "An infrared (non-contact) thermometer", "A bottle-and-straw thermometer"]
    answerIndex: 2
    explanation: "An infrared thermometer measures the invisible infrared radiation that a warm forehead gives off. It reads in about a second and never touches the skin, so it is quick and hygienic."
  - id: why-expand
    type: mcq
    q: "Why does the liquid rise up the straw of a bottle thermometer when the bottle is put in warm water?"
    choices: ["The liquid gets heavier", "Its particles move faster and spread further apart, so the liquid takes up more space", "Warm water pushes the liquid up through the glass", "The straw shrinks"]
    answerIndex: 1
    explanation: "Warmer particles move faster and push each other further apart. The same liquid now takes up more volume, and the only way out of the bottle is up the narrow straw."
---
Temperature tells you how **hot or cold** something is. A thermometer turns that into a **number** that everyone can agree on.

## What temperature measures

Everything is made of tiny particles that are always moving. In a hot cup of buna they move fast; in a glass of ice water they move slowly. **Temperature** is a measure of how fast, on average, the particles are moving.

Your skin is a poor thermometer. It feels whether heat is flowing **into** it or **out of** it, not the real temperature. A metal bench and a wooden bench in the same shade are at the same temperature, but the metal feels colder because it carries heat away from your hand faster.

## Fixed points: building a scale

To make a scale, you need two temperatures that are always the same and easy to make anywhere. These are **fixed points**.

- **Lower fixed point:** melting ice, **0 °C**. Ice in water stays at 0 °C until it has all melted, almost whatever the air pressure.
- **Upper fixed point:** boiling water, **100 °C**, but only at sea-level air pressure.

Mark where the thermometer's liquid stands at each fixed point, then divide the gap into equal steps. If the liquid rises a length $L_0$ at 0 °C and $L_{100}$ at 100 °C, then a length $L$ means

$$T = \frac{L - L_0}{L_{100} - L_0} \times 100\ ^\circ\text{C}$$

You can use any two known temperatures, not only 0 °C and 100 °C. In Addis Ababa it is easier to use ice water and warm water read from a good **reference thermometer**.

**Worked example.** A student's thermometer stands at 3.0 cm in ice water and at 15.0 cm in water at 60 °C. Each centimetre is $60 \div (15.0 - 3.0) = 5$ °C. When the liquid stands at 7.0 cm, the temperature is $(7.0 - 3.0) \times 5 = 20$ °C.

## Celsius, Fahrenheit and Kelvin

| | Celsius (°C) | Fahrenheit (°F) | Kelvin (K) |
|---|---|---|---|
| Ice melts | 0 | 32 | 273 |
| Normal body temperature | 37 | 98.6 | 310 |
| Water boils at sea level | 100 | 212 | 373 |
| Coldest possible (absolute zero) | −273 | −460 | 0 |

- Between ice and boiling there are **100** Celsius degrees but **180** Fahrenheit degrees. So 1 °C is the same as $\frac{9}{5}$ °F.
- A Kelvin degree is the same size as a Celsius degree, but the scale starts at **absolute zero**, the coldest anything can ever be. Kelvin has no minus numbers and no ° sign.

The conversion rules:

$$F = \tfrac{9}{5}C + 32 \qquad C = \tfrac{5}{9}(F - 32) \qquad K = C + 273$$

(The exact number is 273.15; 273 is fine for school problems.)

**Worked example.** Water boils at 93 °C in Addis Ababa. In Fahrenheit: $\frac{9}{5} \times 93 + 32 = 167.4 + 32 = 199.4$ °F. In kelvin: $93 + 273 = 366$ K.

Notice that $F = \frac{9}{5}C + 32$ is a straight-line equation, $y = mx + c$, with gradient $\frac{9}{5}$ and intercept 32. A graph of °F against °C is a straight line.

## Thermal expansion

When most things get warmer, their particles move faster and push further apart, so the material **expands**. When they cool, they **contract**.

- **Liquids** expand more than solids. That is how a liquid thermometer works: a big bulb of liquid expands into a very thin tube, so a small change in volume makes a big change in height.
- **Gases** expand most of all. A balloon on an empty bottle grows when the bottle stands in hot water.
- **Solids** expand only a little, but with great force. Steel rails and concrete bridges have small gaps or joints so they don't buckle on hot days. Electricity wires are hung loose so they don't snap on cold nights; on hot days they sag even more.

For a solid, the change in length is $\Delta L = \alpha \, L \, \Delta T$, where $\alpha$ (alpha) is how much each metre grows per degree. For steel, $\alpha \approx 0.000012$ per °C.

**Worked example.** A 50 m steel section of a bridge on the Addis Ababa ring road warms from 10 °C at dawn to 40 °C at midday. $\Delta L = 0.000012 \times 50 \times 30 = 0.018$ m, almost **2 cm**. The joint must leave room for that.

One strange exception: water **contracts** as it warms from 0 °C to 4 °C, then expands like everything else. That's why ice floats and lakes freeze from the top.

## Kinds of thermometer

| Thermometer | How it works | Good for |
|---|---|---|
| Liquid-in-glass (red alcohol) | A liquid expands up a thin glass tube | Labs, rooms, weather |
| Digital probe | A tiny electronic part whose resistance changes with temperature | Cooking, labs; fast and easy to read |
| Infrared (non-contact) | Measures the infrared radiation a surface gives off | Foreheads, hot stoves, engines, without touching |
| Clinical | A short, accurate scale around body temperature (35–42 °C) | Checking for fever |

Old silver **mercury** thermometers are poisonous if they break. Use red-liquid or digital ones instead.

## Why water boils at 93 °C in Addis Ababa

Water boils when bubbles of steam can form inside it and push back against the air pressing on the surface. At sea level the air pressure is about 101 kPa and water boils at 100 °C. Higher up there is less air above you, so the pressure is lower and the water boils at a **lower temperature**: roughly 1 °C less for every 300 m you climb.

| Place | Height above sea level | Water boils at about |
|---|---|---|
| Djibouti | 0 m | 100 °C |
| Dallol, Afar | **below** sea level | just over 100 °C |
| Dire Dawa | about 1,200 m | 96 °C |
| Bahir Dar | about 1,800 m | 94 °C |
| Mekele | about 2,250 m | 93 °C |
| Addis Ababa | about 2,355 m | 93 °C |
| Ras Dashen | about 4,550 m | 85 °C |

This is why beans and lentils take longer to cook in Addis Ababa than in Djibouti: the water can't get hotter than 93 °C, however strong the fire. A pressure cooker raises the pressure, so the water inside gets above 100 °C and food cooks faster.

## Too hot, too cold: staying safe

A healthy body stays at about **37 °C**. A reading of **38 °C or more** is a fever.

- **Heat:** in the Afar lowlands or Gambella the air can pass 40 °C. Drink water often, rest in the shade in the hottest hours, and wear a hat. Headache, dizziness and hot dry skin can mean heat stroke: cool the person with water and get help.
- **Cold:** highland nights, in Debre Berhan or the Simien Mountains, can drop below 0 °C. Wear layers, cover your head, and keep dry. A body temperature below 35 °C is dangerous.
- **Burns and scalds:** water at 60 °C can scald skin in seconds. Cool a burn under cool running water for 20 minutes.
