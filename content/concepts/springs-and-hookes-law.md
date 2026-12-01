---
title: Springs and Hooke's law
summary: A force can change an object's shape. A spring stretches in step with the force on it, which lets us measure forces in newtons, and a mass on a spring bounces with a beat that depends on the mass.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Mechanical Oscillation and Sound Wave", code: "6.2" }
  - { subject: physics, grade: 9, unit: "Force, Work, Energy and Power", code: "4.1" }
  - { subject: mathematics, grade: 9, unit: "Ratio, proportion and percentage" }
problems:
  - id: find-k
    type: numeric
    q: "A spring stretches 4.0 cm when you pull it with a force of 2.0 N. What is its spring constant, in N/m?"
    answer: 50
    tolerancePct: 2
    unit: "N/m"
    explanation: "Change the extension to metres first: 4.0 cm = 0.040 m. Then k = F ÷ x = 2.0 N ÷ 0.040 m = 50 N/m."
  - id: teff-weight
    type: numeric
    q: "A bag of teff has a mass of 2.5 kg. What is its weight, in newtons? Use g = 9.8 N/kg."
    answer: 24.5
    tolerancePct: 2
    unit: "N"
    explanation: "W = mg = 2.5 kg × 9.8 N/kg = 24.5 N. Mass is in kilograms; weight is a force, in newtons."
  - id: coffee-stretch
    type: numeric
    q: "A 300 g packet of coffee hangs on a spring with k = 50 N/m. How far does the spring stretch, in centimetres? Use g = 9.8 N/kg."
    answer: 5.9
    tolerancePct: 3
    unit: "cm"
    explanation: "Weight: W = 0.300 kg × 9.8 N/kg = 2.94 N. Extension: x = F ÷ k = 2.94 ÷ 50 = 0.0588 m, which is about 5.9 cm."
  - id: elastic-limit
    type: mcq
    q: "You hang heavier and heavier loads on a pen spring. After the biggest load you take everything off, and the spring stays 1 cm longer than before. What has happened?"
    choices: ["The spring has become stiffer", "The spring was stretched past its elastic limit", "Hooke's law now works better", "The spring's mass has changed"]
    answerIndex: 1
    explanation: "Below the elastic limit, a spring goes back to its first length when the load is taken off. Past the elastic limit it is permanently stretched, and Hooke's law no longer holds for it."
  - id: graph-gradient
    type: mcq
    q: "You plot force (y-axis) against extension (x-axis) for a spring and get a straight line through the origin. What does the gradient of the line tell you?"
    choices: ["The mass of the spring", "The spring constant k", "The elastic limit", "The value of g"]
    answerIndex: 1
    explanation: "F = kx has the same form as y = mx. The gradient, rise ÷ run = force ÷ extension, is the spring constant k, in N/m. A steeper line means a stiffer spring."
  - id: moon-scale
    type: numeric
    q: "On the Moon, g is about 1.6 N/kg. You hang a 1.0 kg bag of sugar on a spring scale there. What does the scale read, in newtons?"
    answer: 1.6
    tolerancePct: 2
    unit: "N"
    explanation: "W = mg = 1.0 kg × 1.6 N/kg = 1.6 N. The mass is still 1.0 kg, but the Moon pulls on it less, so the spring stretches less."
  - id: bounce-period
    type: numeric
    q: "A 0.50 kg bottle of water bounces on a spring with k = 200 N/m. Use T = 2π√(m/k) to find the period, in seconds."
    answer: 0.314
    tolerancePct: 3
    unit: "s"
    explanation: "m ÷ k = 0.50 ÷ 200 = 0.0025. √0.0025 = 0.05. T = 2π × 0.05 ≈ 0.314 s, so about 3 full bounces every second."
  - id: four-times-mass
    type: mcq
    q: "A bottle bounces on a spring with a period of 0.5 s. You hang a bottle with four times the mass on the same spring. What is the new period?"
    choices: ["0.125 s", "0.25 s", "0.5 s (mass does not matter)", "1.0 s", "2.0 s"]
    answerIndex: 3
    explanation: "T = 2π√(m/k), so the period grows with the square root of the mass. Four times the mass gives √4 = 2 times the period: 2 × 0.5 s = 1.0 s. This is different from a pendulum, where the mass makes no difference."
---
## What a force does

A **force** is a push or a pull. You can't see a force, but you can see what it does. A force can:

- start something moving, or stop it,
- make it go faster or slower, or change its direction,
- **change its shape**: squash a sponge, bend a ruler, stretch a spring.

Some forces need contact, like your hand pulling a rope or a spring holding up a bag. Others act at a distance, like gravity pulling a mango down from a tree. A force also has a **direction**, so it is a vector quantity. We draw it as an arrow.

Forces are measured in **newtons** (N). One newton is about the weight of a small mango (100 g).

## Weight

**Weight** is the pull of gravity on a mass:

$$W = mg$$

Near the Earth's surface, $g \approx 9.8$ N/kg. So a 1 kg bag of sugar weighs about 9.8 N, and a 250 g packet of salt weighs $0.25 \times 9.8 = 2.45$ N.

Mass (in kg) is how much stuff there is. It is the same everywhere. Weight (in N) is a force, and it would be smaller on the Moon.

Water is handy for making known masses: **1 mL of water has a mass of 1 g**. So 500 mL of water in a bottle is 500 g, and weighs 4.9 N.

## Hooke's law

Hang a load on a spring and it stretches. The increase in length is the **extension**, $x$:

$$x = \text{stretched length} - \text{original length}$$

For a spring, double the force gives double the extension. Three times the force gives three times the extension. The force and the extension are **directly proportional**. This is **Hooke's law**:

$$F = kx$$

- $F$ is the force on the spring, in newtons (N),
- $x$ is the extension, in metres (m),
- $k$ is the **spring constant**, in newtons per metre (N/m).

A **stiff** spring, like the one in a minibus seat, has a big $k$: it needs a big force to stretch it a little. A **soft** spring, like the one in a ballpoint pen, has a smaller $k$.

If you plot force on the y-axis against extension on the x-axis, you get a straight line through the origin. Its **gradient** is $k$.

## Worked example: a spring in a shop

A shopkeeper in Merkato tests a spring by hanging a 500 mL bottle of water (mass 0.50 kg) on it. It stretches 4.9 cm.

- Force: $F = mg = 0.50 \times 9.8 = 4.9$ N
- Extension: $x = 4.9$ cm $= 0.049$ m
- Spring constant: $k = \dfrac{F}{x} = \dfrac{4.9}{0.049} = 100$ N/m

Now she hangs a 1.2 kg bag of onions on it. How far does it stretch?

$$F = 1.2 \times 9.8 = 11.76 \text{ N} \qquad x = \frac{F}{k} = \frac{11.76}{100} = 0.118 \text{ m} \approx 11.8 \text{ cm}$$

## The elastic limit

Hooke's law only works up to a point. Pull a spring too hard and it is stretched for ever: when you take the load off, it does not go back to its first length. The largest force a spring can take and still return to its first length is its **elastic limit**. Past it, the force–extension graph starts to curve.

Rubber bands are different again. Their graph is curved even for small loads, so a rubber band makes a poor scale.

## Spring scales

Because extension is proportional to force, a spring can **measure** forces. Mark where a pointer sits with no load (0 N), hang a known weight, and mark that too. The marks are evenly spaced, so you can fill in the rest with a ruler. This is a **spring balance** or **newton meter**. The hanging scales in shops and at the airport work this way.

**Worked example.** On a spring with $k = 100$ N/m, every 1 N of force adds $1 \div 100 = 0.01$ m = 1 cm of extension. So the scale has a mark every centimetre, and each mark is 1 N.

## Springs that bounce

Pull a hanging mass down a little and let go. It bounces up and down: it **oscillates**. Each time it passes the middle, the spring pulls it back towards the middle, it overshoots, and the spring pulls it back again.

The time for one full bounce (down, up and back to where it started) is the **period**, $T$. For a mass $m$ on a spring of stiffness $k$:

$$T = 2\pi\sqrt{\frac{m}{k}}$$

- A **heavier** mass bounces **more slowly**: it is harder to speed up and slow down.
- A **stiffer** spring bounces it **faster**: it pulls back harder.
- How far you pull it down (the amplitude) does not change the period.

**Worked example.** A 1.0 kg bottle on a spring with $k = 100$ N/m:

$$T = 2\pi\sqrt{\frac{1.0}{100}} = 2\pi \times 0.1 \approx 0.63 \text{ s}$$

With a 4.0 kg load: $T = 2\pi\sqrt{0.04} = 2\pi \times 0.2 \approx 1.26$ s. **Four times the mass, twice the period.**

## Spring and pendulum: different rules

A pendulum's period is $T = 2\pi\sqrt{L/g}$. The mass is not in it. A heavier bob is pulled harder by gravity, but it is also harder to get moving, and the two effects cancel exactly.

On a spring, the pull back comes from the **spring**, not from gravity. A heavier mass does not make the spring pull harder at the same stretch, but it is still harder to get moving. Nothing cancels, so a heavier mass bounces more slowly.
