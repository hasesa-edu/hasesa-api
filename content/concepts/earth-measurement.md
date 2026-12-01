---
title: Measuring the Earth with shadows
summary: How two noon shadows in two cities, a map and one simple ratio give the size of the whole Earth, the way Eratosthenes did it about 2,200 years ago.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Physics and Human Society", code: "1.1, 1.4" }
  - { subject: mathematics, grade: 9, unit: "Trigonometry: right-angled triangles" }
problems:
  - id: shadow-angle
    type: numeric
    q: "At noon in Addis Ababa, a vertical stick 1.000 m tall casts a shadow 0.637 m long. What is the Sun's angle from the vertical, in degrees? (Use tan⁻¹ on a calculator.)"
    answer: 32.5
    unit: "°"
    tolerancePct: 1
    explanation: "tan z = shadow ÷ height = 0.637 ÷ 1.000 = 0.637. z = tan⁻¹(0.637) ≈ 32.5°. The angle is measured between the stick (the vertical) and the sun's ray that just passes the top of the stick."
  - id: eratosthenes-result
    type: numeric
    q: "Eratosthenes found that the noon sun was 7.2° from the vertical in Alexandria while it was straight overhead in Syene, 5,000 stadia to the south. What circumference did this give, in stadia?"
    answer: 250000
    unit: "stadia"
    tolerancePct: 1
    explanation: "7.2° is 7.2 ÷ 360 = 1/50 of a full circle. So 5,000 stadia is 1/50 of the way round the Earth, and the circumference is 50 × 5,000 = 250,000 stadia."
  - id: addis-mekelle
    type: numeric
    q: "On the same day, the noon sun is 32.3° from the vertical in Addis Ababa and 36.8° from the vertical in Mekelle. Mekelle is 497 km north of Addis Ababa. What is the Earth's circumference, in km?"
    answer: 39760
    unit: "km"
    tolerancePct: 2
    explanation: "Difference in angle = 36.8° − 32.3° = 4.5°. Circumference = 360° × 497 km ÷ 4.5° ≈ 39,760 km, very close to the modern value of about 40,000 km."
  - id: one-degree
    type: numeric
    q: "The Earth's circumference round the poles is about 40,000 km. How far north must you travel for the noon sun to move 1° lower in the sky?"
    answer: 111
    unit: "km"
    tolerancePct: 1
    explanation: "One degree is 1/360 of the circle: 40,000 km ÷ 360 ≈ 111 km. Mekelle is about 4.5° north of Addis Ababa, so it is about 4.5 × 111 ≈ 500 km further north."
  - id: parallel-rays
    type: mcq
    q: "Why can we treat the sun's rays reaching Addis Ababa and Mekelle as parallel?"
    choices: ["Because light always travels in parallel lines", "Because the Sun is about 150 million km away, so the rays reaching two cities a few hundred km apart are almost exactly parallel", "Because both cities are in Ethiopia", "Because the measurements are made at noon"]
    answerIndex: 1
    explanation: "Rays from the Sun do spread out, but the Sun is so far away (about 150,000,000 km) that two rays arriving 500 km apart differ in direction by only about 0.0002°. That is far too small to measure with a stick."
  - id: flat-earth
    type: mcq
    q: "If the Earth were flat, what would two equal vertical sticks in Addis Ababa and Mekelle show at the same moment?"
    choices: ["Equal shadows, because parallel rays hit flat ground at the same angle everywhere", "The Mekelle shadow would always be longer", "The Addis shadow would always be longer", "No shadows at all"]
    answerIndex: 0
    explanation: "Parallel rays falling on a flat surface make the same angle with every vertical stick, so the shadows would be equal. Different shadows on the same day mean the ground itself is curved."
  - id: angle-error
    type: numeric
    q: "A team gets every step right except one: they measure the Addis–Mekelle angle difference as 4.0° instead of the true 4.47°. With a distance of 497 km, what circumference do they calculate, in km?"
    answer: 44730
    unit: "km"
    tolerancePct: 1
    explanation: "360° × 497 km ÷ 4.0° = 44,730 km. An error of under half a degree in the angle makes the answer about 12% too big. Small angles need careful measuring."
  - id: biggest-error
    type: mcq
    q: "Which mistake would spoil an Addis–Mekelle measurement the most?"
    choices: ["Using a 1.5 m stick instead of a 1.0 m stick", "Measuring the shadow 2 minutes after noon", "A stick that leans 1° towards the north or south", "Measuring the shadow in centimetres instead of metres"]
    answerIndex: 2
    explanation: "A lean of 1° changes the measured angle by about 1°, which is more than 20% of the whole 4.47° difference. A longer stick is fine (only the ratio matters), and near noon the shadow hardly changes for a few minutes. That is why we use a plumb line."
---
About 2,200 years ago, a scholar in Egypt measured the size of the whole Earth without leaving his city. He used a shadow, a distance and one clever idea. You can repeat his measurement in Ethiopia with a stick, a tape measure and a phone call to another city.

## The Sun's rays are parallel

The Sun is about 150,000,000 km away. Its rays spread out from it, but by the time they reach Ethiopia, rays that land in Addis Ababa and in Mekelle are parallel to within a tiny fraction of a degree. So at any moment, **every place on Earth gets sunlight from the same direction**.

If the ground were flat, the same sunlight would make the same angle with every upright stick, and the shadows would all be equal. They aren't. On the same day, a noon shadow in Mekelle is longer than one in Addis Ababa. The ground under the two sticks must point in **different directions**: the Earth is curved.

## The Sun's angle from a shadow

Stand a stick of height $h$ exactly upright on level ground. At noon it casts a shadow of length $s$. The stick, the shadow and the sun's ray from the top of the stick make a right-angled triangle.

The angle $z$ between the stick and the sun's ray (the Sun's angle **from the vertical**) is given by

$$\tan z = \frac{s}{h}, \qquad z = \tan^{-1}\!\left(\frac{s}{h}\right).$$

No calculator? Draw the triangle to scale (for example 10 cm for the stick and $10 \times s/h$ cm for the shadow) and measure $z$ with a protractor.

**Worked example.** In Addis Ababa on 15 December, a 1.000 m stick casts a noon shadow 0.631 m long. $\tan z = 0.631$, so $z = \tan^{-1}(0.631) \approx 32.25°$.

We measure at **solar noon**, when the Sun is highest and the shadow is shortest. That is the moment when the shadow points due north (in Ethiopia from October to March), so the angle is measured along the north–south line.

## Eratosthenes' idea

Eratosthenes (about 276–194 BC) ran the great library of Alexandria in Egypt. He knew that at noon on midsummer's day, at Syene (today's Aswan), far up the Nile to the south, the sun shone straight down into deep wells: it was exactly overhead. In Alexandria on the same day, an upright pointer cast a shadow. The sun was about **7.2°** from the vertical, which is $\frac{1}{50}$ of a full circle.

Draw the Earth as a circle, and a line from each city to the centre. Because the sun's rays are parallel, the angle between those two lines at the centre of the Earth is the **same** as the difference between the two sun angles (alternate angles). So the distance from Syene to Alexandria, about **5,000 stadia**, must be $\frac{1}{50}$ of the whole circle. The Earth's circumference is $50 \times 5{,}000 = 250{,}000$ stadia.

We don't know exactly how long his stadion was, so we can't be sure how accurate he was. Depending on the stadion used, his answer was between very close and about 15% too big. Either way, it was a brilliant result from a stick and a shadow.

## The formula

For two places, one due north of the other, with sun angles $z_{\text{S}}$ (south city) and $z_{\text{N}}$ (north city) measured on the **same day**:

$$\frac{\text{distance}}{\text{circumference}} = \frac{z_{\text{N}} - z_{\text{S}}}{360°}
\qquad\Longrightarrow\qquad
\text{circumference} = \frac{360° \times \text{distance}}{z_{\text{N}} - z_{\text{S}}}.$$

The distance is the **north–south** distance, measured on a map with the scale bar, not the road distance.

**Worked example: Addis Ababa and Mekelle.** On 15 December the noon shadow of a 1.000 m stick is 0.631 m in Addis Ababa and 0.746 m in Mekelle.

- $z_{\text{Addis}} = \tan^{-1}(0.631) = 32.25°$
- $z_{\text{Mekelle}} = \tan^{-1}(0.746) = 36.72°$
- difference $= 4.47°$
- Mekelle is about 497 km north of Addis Ababa.

$$\text{circumference} = \frac{360° \times 497\ \text{km}}{4.47°} \approx 40{,}000\ \text{km}.$$

The modern value, measured round the poles by satellites, is about **40,008 km**.

## How good is the answer?

Every measurement has some uncertainty. What matters is how big it is **compared with** the thing you want.

- **Shadow length.** A shadow read to $\pm 0.5$ cm on a 1 m stick gives an angle good to about $\pm 0.2°$. Against a 4.47° difference, that is about $\pm 5\%$.
- **A leaning stick.** A stick leaning just 1° north or south changes the angle by 1°, which is over 20% of 4.47°. Always check it with a plumb line. Sloping ground does the same harm.
- **Close cities.** Addis Ababa and Hawassa differ by only about 2°, so the same $\pm 0.2°$ error is now about $\pm 10\%$. Cities **far apart** give a bigger angle and a more reliable answer.
- **Different days.** From October to March the noon sun's height changes by up to 0.4° a day. Both cities must measure on the **same day**.
- **The fuzzy shadow edge.** The Sun is a disc, not a point, so the tip of a shadow is blurred. Mark the middle of the blur.

The trick is in the method, not the instrument. Eratosthenes did not need to walk round the Earth or build a giant tool. He found a ratio he **could** measure (an angle out of 360°) that was equal to a ratio he **couldn't** (a distance out of the whole circumference).

## What one degree is worth

Turn the method round: once you know the circumference, every degree of difference in the noon sun's angle is worth

$$\frac{40{,}000\ \text{km}}{360} \approx 111\ \text{km}$$

of travel north or south. Sailors and map-makers used exactly this to find their **latitude** from the noon sun, long before satellites and GPS.
