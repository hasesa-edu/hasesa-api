---
title: Measurement uncertainty
summary: How a vernier scale reads to a tenth of a millimetre, and how to say how sure you are of a measurement, with zero errors, repeat readings, percentage uncertainty and percentage error.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Physical Quantities", code: "2.2" }
  - { subject: mathematics, grade: 9, unit: "Statistics: mean and range" }
problems:
  - id: read-vernier
    type: numeric
    q: "On a vernier calliper, the vernier's 0 line is just past the 17 mm line on the main scale. The 6th vernier line lines up exactly with a main-scale line. What is the reading, in mm?"
    answer: 17.6
    unit: "mm"
    tolerancePct: 0.5
    explanation: "Whole millimetres come from the main scale, just before the vernier's 0: 17 mm. The vernier line that lines up gives the tenths: line 6 means 0.6 mm. Reading = 17 + 0.6 = 17.6 mm."
  - id: least-count
    type: numeric
    q: "A vernier has 20 divisions that together span 19 mm of the main scale (marked in mm). What is its least count, in mm?"
    answer: 0.05
    unit: "mm"
    tolerancePct: 1
    explanation: "Each vernier division is 19 ÷ 20 = 0.95 mm. The least count is the difference between one main-scale division and one vernier division: 1 − 0.95 = 0.05 mm."
  - id: zero-error
    type: numeric
    q: "With the jaws closed, a card vernier reads 0.3 mm instead of 0. A coin between the jaws then reads 2.1 mm. What is the coin's real thickness, in mm?"
    answer: 1.8
    unit: "mm"
    tolerancePct: 1
    explanation: "The zero error is +0.3 mm: every reading is 0.3 mm too big. Corrected reading = 2.1 − 0.3 = 1.8 mm."
  - id: percent-uncertainty
    type: numeric
    q: "A wire's diameter is 1.8 mm ± 0.1 mm. What is the percentage uncertainty?"
    answer: 5.6
    unit: "%"
    tolerancePct: 3
    explanation: "Percentage uncertainty = (uncertainty ÷ value) × 100 = (0.1 ÷ 1.8) × 100 ≈ 5.6%."
  - id: mean-of-repeats
    type: numeric
    q: "Five readings of the same coin's thickness are 1.7, 1.9, 1.8, 1.8 and 1.8 mm. What is the mean, in mm?"
    answer: 1.8
    unit: "mm"
    tolerancePct: 1
    explanation: "Add them: 1.7 + 1.9 + 1.8 + 1.8 + 1.8 = 9.0 mm. Divide by 5: 9.0 ÷ 5 = 1.8 mm. The readings go from 1.7 to 1.9 mm, so the spread is about ±0.1 mm: write 1.8 ± 0.1 mm."
  - id: percent-error
    type: numeric
    q: "House wire sold as 2.5 mm² should have a copper core about 1.78 mm across. A student measures 1.70 mm. What is the percentage error?"
    answer: 4.5
    unit: "%"
    tolerancePct: 3
    explanation: "Percentage error = |measured − accepted| ÷ accepted × 100 = (1.78 − 1.70) ÷ 1.78 × 100 = 0.08 ÷ 1.78 × 100 ≈ 4.5%."
  - id: coin-stack
    type: numeric
    q: "A stack of 10 identical coins measures 18 mm on a ruler, read to ± 0.5 mm. What is the uncertainty in the thickness of one coin, in mm?"
    answer: 0.05
    unit: "mm"
    tolerancePct: 1
    explanation: "One coin = 18 ÷ 10 = 1.8 mm. The ± 0.5 mm is shared over 10 coins too: 0.5 ÷ 10 = ± 0.05 mm. Measuring many and dividing makes the uncertainty smaller."
  - id: ruler-or-vernier
    type: mcq
    q: "A coin is about 2 mm thick. Why is a vernier better than a ruler for measuring it?"
    choices: ["The vernier is longer", "The ruler's ± 0.5 mm is about 25% of 2 mm, but the vernier's ± 0.1 mm is only about 5%", "The vernier has no uncertainty at all", "Rulers can't measure anything smaller than 1 cm"]
    answerIndex: 1
    explanation: "Both tools have an uncertainty, but the vernier's is five times smaller. On a small object, that makes a big difference to the percentage uncertainty: 0.5 ÷ 2 = 25% against 0.1 ÷ 2 = 5%."
  - id: precise-not-accurate
    type: mcq
    q: "Four readings of a wire are 2.1, 2.1, 2.2 and 2.1 mm. The wire is really 1.8 mm. What is the best description?"
    choices: ["Accurate and precise", "Precise but not accurate: probably a zero error", "Accurate but not precise", "Neither: the readings are random"]
    answerIndex: 1
    explanation: "The readings agree closely with each other, so they are precise. But they are all about 0.3 mm too big, so they are not accurate. A constant shift like this is usually a zero error: check the reading with the jaws closed."
---
No measurement is perfect. A good measurer always says **how sure** they are. That's what this unit is about.

## Every measurement has an uncertainty

Measure a desk with a ruler marked in millimetres. You might say 120.4 cm, but you can't honestly say 120.43 cm: the ruler can't show that. The **uncertainty** is how far the true value might be from your reading. We write it with a ± sign:

$$\text{length} = 120.4 \pm 0.1\ \text{cm}$$

This means the true length is probably between 120.3 cm and 120.5 cm.

## Precision and the least count

The **least count** of a tool is the smallest step it can show.

| Tool | Least count | Usual uncertainty |
|---|---|---|
| Metre stick or ruler | 1 mm | ± 0.5 mm for one careful reading |
| Vernier calliper | 0.1 mm (some 0.05 mm) | ± 0.1 mm |
| Kitchen scale | 1 g | ± 1 g |
| Phone stopwatch, by hand | 0.01 s | about ± 0.2 s (your reaction time) |

A tool with a smaller least count is more **precise**: it can show smaller differences.

## How a vernier works

A **vernier** is a second, small scale that slides along the main scale. On the common kind:

- the main scale is in millimetres,
- the vernier has **10 divisions that together span 9 mm**, so each vernier division is **0.9 mm**.

Each vernier division is $1 - 0.9 = 0.1$ mm shorter than a main-scale division. That 0.1 mm is the least count.

Line the two zeros up. Now vernier line 1 is 0.1 mm short of main line 1, vernier line 2 is 0.2 mm short of main line 2, and so on. Slide the vernier 0.3 mm to the right, and vernier line 3 now sits exactly on a main-scale line. **The vernier line that lines up tells you the tenths of a millimetre.**

**How to read it.**

1. Find the main-scale line just **before** the vernier's 0. That is the whole millimetres.
2. Look along the vernier for the one line that lines up best with any main-scale line. Its number is the tenths.
3. Add them.

**Worked example.** The vernier 0 is between 12 and 13 mm. Vernier line 4 lines up. Reading $= 12 + 0.4 = 12.4$ mm.

The idea is about 400 years old. Pierre Vernier, a French mathematician, described it in 1631. Machine workshops around Merkato still use it every day.

## Zero error

Close the jaws with nothing between them. The reading should be 0.0 mm. If it isn't, the tool has a **zero error**.

- Reads +0.2 mm when closed: every reading is 0.2 mm too big. **Subtract** 0.2 mm.
- The vernier 0 is just **before** the main 0, with line 8 lining up: the reading is −0.2 mm. **Add** 0.2 mm to every reading.

$$\text{true value} = \text{reading} - \text{zero reading}$$

Always check the zero first, and write it down.

## Repeat, then average

Measure the same thing several times, at different places if you can (a coin may not be the same thickness all over). Then:

- **mean** = add the readings, divide by how many there are,
- **spread** = (biggest − smallest) ÷ 2, used as the uncertainty when it is bigger than the least count.

**Worked example.** Five readings of a teff stalk: 1.2, 1.4, 1.3, 1.3, 1.3 mm. Mean $= 6.5 \div 5 = 1.3$ mm. Spread $= (1.4 - 1.2) \div 2 = 0.1$ mm. Result: $1.3 \pm 0.1$ mm.

## Percentage uncertainty

An uncertainty of ± 0.5 mm is tiny for a 2 m door but huge for a 2 mm coin. To compare, use the **percentage uncertainty**:

$$\text{percentage uncertainty} = \frac{\text{uncertainty}}{\text{measured value}} \times 100\%$$

**Worked example.** A coin is 1.8 mm thick.

- With a ruler: $0.5 \div 1.8 \times 100 \approx 28\%$.
- With a vernier: $0.1 \div 1.8 \times 100 \approx 6\%$.
- With a ruler on a stack of 10 coins (18 mm ± 0.5 mm): $0.5 \div 18 \times 100 \approx 3\%$.

Small objects need precise tools, or the "measure many, then divide" trick.

## Percentage error

Sometimes you know the **accepted value**: the value from a careful standard or from the maker. Then you can work out how far off you were:

$$\text{percentage error} = \frac{|\text{measured} - \text{accepted}|}{\text{accepted}} \times 100\%$$

The bars $|\ |$ mean "ignore the minus sign".

**Worked example.** Electrical wire sold in Ethiopian hardware shops as **2.5 mm²** has a copper core with a cross-section area of 2.5 mm². Its diameter is $d = \sqrt{4A/\pi} = \sqrt{4 \times 2.5 \div 3.14} \approx 1.78$ mm. A student measures 1.7 mm. Percentage error $= (1.78 - 1.7) \div 1.78 \times 100 \approx 4.5\%$.

If your percentage error is about the same size as your percentage uncertainty, your measurement agrees with the accepted value. If it is much bigger, something is wrong: a zero error, a bent jaw, or the wire really is thinner than the label says.

## Accuracy and precision

- **Precise** readings agree closely with each other.
- **Accurate** readings are close to the true value.

Readings of 2.1, 2.1, 2.2 and 2.1 mm for a 1.8 mm wire are precise but not accurate. When all your readings are shifted the same way, look for a zero error.
