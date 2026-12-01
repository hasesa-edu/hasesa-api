---
title: Speed and velocity
summary: Distance and displacement on a real route, average and instantaneous speed, average velocity, and how to get all of them from a real trip.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Motion in a Straight Line", code: "3.1–3.3" }
  - { subject: physics, grade: 9, unit: "Physical Quantities", code: "2.3–2.4" }
  - { subject: mathematics, grade: 9, unit: "Ratio, proportion and percentage" }
problems:
  - id: round-trip-displacement
    type: mcq
    q: "Hana takes a minibus from home to school, 4 km along the road, and comes home the same way in the evening. What is her displacement for the whole day?"
    choices: ["8 km", "4 km", "Zero", "It depends on how fast the minibus went"]
    answerIndex: 2
    explanation: "Displacement only compares where you end with where you started. Hana ends at home, where she started, so her displacement is zero. The distance she travelled is 4 + 4 = 8 km."
  - id: taxi-average-speed
    type: numeric
    q: "A minibus covers 6 km in 20 minutes. What is its average speed in km/h?"
    answer: 18
    tolerancePct: 2
    unit: "km/h"
    explanation: "20 minutes is 20 ÷ 60 = 1/3 of an hour. Average speed = 6 km ÷ (1/3 h) = 18 km/h. Or: in 60 minutes it would go three times as far, 3 × 6 = 18 km."
  - id: kmh-to-ms
    type: numeric
    q: "A speed app shows 54 km/h. What is that in metres per second?"
    answer: 15
    tolerancePct: 1
    unit: "m/s"
    explanation: "1 km/h = 1000 m ÷ 3600 s, so divide by 3.6: 54 ÷ 3.6 = 15 m/s."
  - id: not-the-average-of-speeds
    type: numeric
    q: "A bus goes 3.0 km in 6 minutes on a clear road, then crawls 1.0 km in 14 minutes in traffic. What is its average speed for the whole trip, in km/h?"
    answer: 12
    tolerancePct: 2
    unit: "km/h"
    explanation: "Total distance = 4.0 km. Total time = 20 min = 1/3 h. Average speed = 4.0 ÷ (1/3) = 12 km/h. The two part speeds are 30 km/h and about 4.3 km/h, but their simple average (about 17 km/h) is wrong: the bus spent much longer at the slow speed."
  - id: average-velocity-ride
    type: numeric
    q: "A minibus ride is 5.3 km along the road and takes 16 minutes. On the map, the end stop is 4.2 km from the start in a straight line. What is the size of the average velocity, in m/s?"
    answer: 4.4
    tolerancePct: 3
    unit: "m/s"
    explanation: "Average velocity uses the displacement, not the road distance: 4200 m ÷ (16 × 60 s) = 4200 ÷ 960 ≈ 4.4 m/s. The average speed is bigger: 5300 ÷ 960 ≈ 5.5 m/s."
  - id: speedometer-reading
    type: mcq
    q: "At one moment, the speed app on your phone shows 38 km/h. What is this number?"
    choices: ["The average speed of the whole ride", "The instantaneous speed", "The displacement", "The average velocity since the last stop"]
    answerIndex: 1
    explanation: "A speedometer or speed app shows how fast you are going right now, at that instant. That is the instantaneous speed."
  - id: area-under-speed-time
    type: numeric
    q: "A bus pulls away from a stop and speeds up steadily from 0 to 10 m/s in 20 s. Using the area under its speed–time graph, how far does it go in those 20 s?"
    answer: 100
    tolerancePct: 2
    unit: "m"
    explanation: "The graph is a triangle with base 20 s and height 10 m/s. Area = ½ × 20 × 10 = 100 m."
  - id: velocity-never-bigger
    type: mcq
    q: "For any trip, how does the size of the average velocity compare with the average speed?"
    choices: ["It is always bigger", "It is always equal", "It is equal or smaller", "It can be anything"]
    answerIndex: 2
    explanation: "Average velocity uses the displacement (the straight line from start to end), and the straight line is the shortest way. So the displacement is never longer than the distance, and the average velocity is never bigger than the average speed. They are equal only for a straight trip in one direction."
---
A minibus ride from one side of Addis Ababa to the other is full of physics: a slow start, a stop at the lights, a fast stretch on the ring road, a crawl through Merkato. This unit gives you the words and the numbers to describe it.

## Distance and displacement on a real road

Roads bend. So we need two different measurements.

- **Distance** is how far you travelled along the road. A speed app or a map route gives you this. It is a **scalar**: it has a size only.
- **Displacement** is the straight line from where you started to where you ended, **with a direction**. It is a **vector**. On a map, put a ruler from the start to the end, measure, and use the map's scale.

**Example.** A minibus goes 5.3 km along winding roads. On the map, the end stop is 4.2 km north-east of the start in a straight line. Distance = 5.3 km. Displacement = 4.2 km north-east.

If you ride from home to school and back home again, your distance is the whole trip, but your displacement is **zero**.

A map scale such as 1 : 50 000 means 1 cm on the map is 50 000 cm = 500 m on the ground. An 8.4 cm line on that map is $8.4 \times 500 = 4200$ m = 4.2 km.

## Average speed

$$\text{average speed} = \frac{\text{total distance}}{\text{total time}}$$

Include **every** minute: the stops at the lights and the wait while passengers get on all count.

**The trap.** You cannot get the average speed by averaging the speeds of the parts. A bus goes 3.0 km in 6 min (30 km/h), then 1.0 km in 14 min (about 4.3 km/h). The true average speed is $4.0 \text{ km} \div \tfrac{20}{60} \text{ h} = 12$ km/h, not $(30 + 4.3) \div 2 \approx 17$ km/h. The bus spent more time going slowly, so the slow part counts for more.

## Instantaneous speed

The **instantaneous speed** is the speed at one moment. A speedometer, or a GPS speed app on a phone, shows it. In city traffic it changes all the time: 0 km/h at the lights, 45 km/h a minute later.

You can also estimate it with a short, quick measurement. If a minibus passes two lamp posts 30 m apart in 2.0 s, its speed between them is $30 \div 2.0 = 15$ m/s. The shorter the gap, the closer this is to the speed at one instant.

## Average velocity

$$\text{average velocity} = \frac{\text{displacement}}{\text{total time}}$$

It has a size **and a direction**, like "4.4 m/s towards the north-east". Because the straight line is the shortest way between two points, the size of the average velocity is **never bigger** than the average speed. On a straight road in one direction, they are the same.

**Example.** The 5.3 km, 16-minute ride above. Time = $16 \times 60 = 960$ s.

- Average speed $= 5300 \div 960 \approx 5.5$ m/s (about 20 km/h).
- Average velocity $= 4200 \div 960 \approx 4.4$ m/s north-east (about 16 km/h).

## Units: km/h and m/s

Roads use km/h. Physics uses m/s. Since $1 \text{ km/h} = \dfrac{1000 \text{ m}}{3600 \text{ s}}$:

- km/h → m/s: **divide by 3.6**. $54$ km/h $= 15$ m/s.
- m/s → km/h: **multiply by 3.6**. $5.5$ m/s $\approx 20$ km/h.

When the time is in minutes, change it to hours (divide by 60) for km/h, or to seconds (multiply by 60) for m/s.

## A speed–time graph of a real ride

Put time on the x-axis and speed on the y-axis. Every point is one reading of the instantaneous speed.

- **Flat at zero**: the minibus is stopped.
- **Rising**: speeding up. **Falling**: slowing down.
- **The area under the graph is the distance.** Split it into thin strips. Each strip is roughly a trapezium: area $= \tfrac12(\text{speed}_1 + \text{speed}_2) \times \text{time gap}$. Add them up.

**Watch the units.** If speed is in km/h and time is in minutes, an area in "km/h × min" must be divided by 60 to give km. A strip from 40 to 50 km/h lasting half a minute is $\tfrac12(40 + 50) \times 0.5 \div 60 \approx 0.38$ km.

Adding up the area is a good check: it should come close to the distance your app or map says you travelled.
