---
title: Measurement and units
summary: Why the world agreed on SI units, how prefixes work, fundamental and derived quantities, scalars and vectors, unit conversion, and how to measure carefully with an honest uncertainty.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Physical Quantities", code: "2.1–2.4" }
  - { subject: mathematics, grade: 9, unit: "The number system" }
  - { subject: mathematics, grade: 9, unit: "Vectors in two dimensions" }
problems:
  - id: paper-thickness
    type: numeric
    q: "A team squeezes 100 sheets of an exercise book together and measures the stack with a ruler: 9.5 mm. How thick is one sheet, in millimetres?"
    answer: 0.095
    unit: "mm"
    tolerancePct: 3
    explanation: "One sheet = 9.5 mm ÷ 100 = 0.095 mm. One sheet is far too thin for a ruler, but 100 sheets are not. Dividing also divides the reading error by 100."
  - id: kend-rope
    type: numeric
    q: "Abebe's kend (elbow to fingertip) is 46 cm. He measures a rope as 23 kend long. How long is the rope in metres?"
    answer: 10.58
    unit: "m"
    tolerancePct: 2
    explanation: "23 × 46 cm = 1,058 cm. There are 100 cm in 1 m, so 1,058 ÷ 100 = 10.58 m. If Almaz, with a 42 cm kend, measured the same rope, she would count about 25 kend. That is why trade needs a standard unit."
  - id: kmh-to-ms
    type: numeric
    q: "A minibus on the road to Adama travels at 72 km/h. What is this speed in metres per second?"
    answer: 20
    unit: "m/s"
    tolerancePct: 1
    explanation: "72 km/h = 72,000 m ÷ 3,600 s = 20 m/s. A quick rule: divide km/h by 3.6 to get m/s."
  - id: stone-volume
    type: numeric
    q: "A measuring jug holds 250 mL of water. A stone is lowered in and the level rises to 310 mL. What is the volume of the stone in cm³?"
    answer: 60
    unit: "cm³"
    tolerancePct: 1
    explanation: "The stone pushes aside its own volume of water: 310 − 250 = 60 mL. 1 mL is the same as 1 cm³, so the stone's volume is 60 cm³."
  - id: density-convert
    type: numeric
    q: "Honey has a density of 1.4 g/cm³. What is this in kg/m³?"
    answer: 1400
    unit: "kg/m³"
    tolerancePct: 1
    explanation: "1 g = 0.001 kg and 1 cm³ = 0.000001 m³. So 1 g/cm³ = 0.001 ÷ 0.000001 = 1,000 kg/m³, and 1.4 g/cm³ = 1,400 kg/m³."
  - id: which-vector
    type: mcq
    q: "Which of these is a vector quantity?"
    choices: ["A mass of 2 kg", "A time of 30 s", "A walk of 10 m to the north", "A temperature of 25 °C"]
    answerIndex: 2
    explanation: "A vector has a size and a direction. \"10 m to the north\" tells you both. Mass, time and temperature have only a size: they are scalars."
  - id: which-derived
    type: mcq
    q: "Which quantity is derived, not fundamental (base)?"
    choices: ["Length", "Mass", "Density", "Time"]
    answerIndex: 2
    explanation: "Density is mass divided by volume, so it is built from base quantities (mass and length). Length, mass and time are three of the seven SI base quantities."
  - id: sig-figs
    type: mcq
    q: "How many significant figures does 0.0450 m have?"
    choices: ["2", "3", "4", "5"]
    answerIndex: 1
    explanation: "Zeros at the front only show where the decimal point is, so they don't count. The 4, the 5 and the final 0 count: 3 significant figures. The final 0 says the measurer read to the nearest 0.1 mm."
  - id: why-repeat
    type: mcq
    q: "Three timings of the same ball rolling down a ramp are 2.1 s, 2.3 s and 2.2 s. What is the best value to report?"
    choices: ["2.1 s, the fastest", "2.3 s, the slowest", "2.2 s, the mean, with a spread of about ±0.1 s", "6.6 s, the total"]
    answerIndex: 2
    explanation: "The mean is (2.1 + 2.3 + 2.2) ÷ 3 = 2.2 s. The readings spread from 2.1 to 2.3 s, so about ±0.1 s around the mean. Reporting the spread is honest: it shows how sure you are."
---
To **measure** something is to compare it with an agreed **unit**. "This rope is 10 metres" means the rope is ten times as long as one metre.

## Old units: the body and the basket

For a very long time, people in Ethiopia measured with what they had.

- A **sinzir** (ስንዝር) is a hand span: the distance across a hand spread wide, from the tip of the thumb to the tip of the furthest finger.
- A **kend** (ክንድ) is a cubit: from the elbow to the tip of the middle finger.
- Grain is still sold in many markets by the **kunna** or **kuna**, a measuring basket or tin, and by other local containers.

These units are easy to carry, because you always have your hand and arm with you. But your hand is not the same size as your neighbour's hand, and one trader's kunna is not the same as another's. Two people's sinzir can differ by several centimetres. That is fine for marking out a garden, but not for selling cloth or coffee fairly.

## Standards: units everyone agrees on

A **standard** is a unit that is the same everywhere and for everyone. Today almost every country uses the **International System of Units**, called **SI**.

SI has seven **base units**:

| Quantity | Unit | Symbol |
|---|---|---|
| Length | metre | m |
| Mass | kilogram | kg |
| Time | second | s |
| Electric current | ampere | A |
| Temperature | kelvin | K |
| Amount of substance | mole | mol |
| Brightness of light | candela | cd |

Since 2019 all seven are defined from fixed numbers of nature, such as the speed of light, not from a metal object kept in a safe. Every country has a national measurement office that keeps copies of the standards and checks that shop scales, fuel pumps and taxi meters are honest. In Ethiopia this is the job of the national metrology institute and the standards authority.

## Prefixes

A **prefix** in front of a unit multiplies it by a power of ten.

| Prefix | Symbol | Means | Example |
|---|---|---|---|
| giga | G | $10^9$ | a 4 GB phone memory |
| mega | M | $10^6$ | a 2 MW wind turbine |
| kilo | k | $10^3$ | 1 km = 1,000 m |
| centi | c | $10^{-2}$ | 1 cm = 0.01 m |
| milli | m | $10^{-3}$ | 1 mm = 0.001 m |
| micro | µ | $10^{-6}$ | a hair is about 80 µm thick |

## Fundamental and derived quantities

**Fundamental** (base) quantities are the seven in the table above. **Derived** quantities are made by multiplying or dividing them.

- **Area** = length × width, unit m².
- **Volume** = length × width × height, unit m³. (1 litre = 1,000 cm³, and 1 mL = 1 cm³.)
- **Speed** = distance ÷ time, unit m/s.
- **Density** = mass ÷ volume, unit kg/m³ or g/cm³.

## Scalars and vectors

A **scalar** has only a size: mass 2 kg, time 30 s, temperature 25 °C, distance 10 m.

A **vector** has a size **and a direction**: "10 m to the north", or a push of 50 N downwards.

Walk 10 m north, then 10 m back south. You walked a **distance** of 20 m (a scalar). But your **displacement** (a vector) is zero: you ended where you started. On a map, a vector is drawn as an arrow. Its length shows the size; it points in the direction.

## Converting units

Write the conversion as a fraction that equals 1, and multiply. The unit you don't want cancels.

**Worked example 1.** A bajaj ride is 3.2 km. In metres:
$$3.2\ \text{km} \times \frac{1000\ \text{m}}{1\ \text{km}} = 3200\ \text{m}$$

**Worked example 2.** A runner in Bekoji covers 400 m in 64 s. Her speed is $400 \div 64 = 6.25$ m/s. In km/h:
$$6.25\ \frac{\text{m}}{\text{s}} \times \frac{3600\ \text{s}}{1\ \text{h}} \times \frac{1\ \text{km}}{1000\ \text{m}} = 22.5\ \text{km/h}$$

**Worked example 3.** A classroom floor is 8 m by 6.5 m. Its area is $8 \times 6.5 = 52$ m². In cm²: $1\ \text{m}^2 = 100 \times 100 = 10{,}000\ \text{cm}^2$, so $52\ \text{m}^2 = 520{,}000\ \text{cm}^2$. Careful: square the conversion factor for areas, and cube it for volumes.

## Measuring well

Every measurement has some **uncertainty**. A few habits make it small.

- **Read at eye level.** Look straight at the scale, not from the side, or you get **parallax error**.
- **Check the zero.** Does the scale read 0 with nothing on it? Does your ruler start at 0, or is the end worn?
- **Measure many, then divide.** One sheet of paper is too thin for a ruler. Measure 100 sheets and divide by 100. Time 10 swings, not one.
- **Repeat and average.** Take three readings and find the **mean**. The spread shows how sure you are: $2.2 \pm 0.1$ s.
- **Reaction time.** Your thumb on a stopwatch is late by about 0.2 s. Don't write a hand-timed result as 3.47 s; 3.5 s is honest.

## Significant figures

The **significant figures** in a number are the digits that carry real information. A ruler marked in millimetres can give 12.4 cm (3 significant figures), not 12.4381 cm.

- Zeros at the front don't count: 0.0450 has 3 significant figures (4, 5, 0).
- When you multiply or divide, give the answer to the **fewest** significant figures of the numbers you used. $9.5\ \text{mm} \div 100$ sheets = 0.095 mm (2 significant figures).

## Safety with measuring tools

- Tape measures with metal blades have sharp edges. Let them roll back slowly; never let them snap back.
- Don't overload a kitchen scale beyond its maximum. Put things down gently.
- Glass measuring cylinders and thermometers break. Stand them on a flat table, away from the edge.
- Never taste or smell unknown liquids to "measure" them.
