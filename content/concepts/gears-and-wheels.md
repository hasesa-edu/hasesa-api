---
title: Gears and wheels
summary: How a chain and two toothed wheels set how far a bicycle goes for each pedal turn, how to work out its gear ratio, velocity ratio and efficiency, and how to choose a gear for a hill or a flat road.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Simple Machines", code: "5.2–5.5" }
  - { subject: mathematics, grade: 9, unit: "Ratio, proportion and percentage" }
problems:
  - id: gear-ratio
    type: numeric
    q: "A bicycle has 44 teeth on the front chainring and 16 teeth on the back sprocket. What is its gear ratio (how many times does the back wheel turn for one pedal turn)?"
    answer: 2.75
    tolerancePct: 1
    explanation: "Gear ratio = front teeth ÷ back teeth = 44 ÷ 16 = 2.75. One pedal turn pulls 44 links of chain, and the back sprocket turns once for every 16 links, so it turns 44 ÷ 16 = 2.75 times. The wheel is fixed to the sprocket, so it turns 2.75 times too."
  - id: distance-per-turn
    type: numeric
    q: "The same bicycle (gear ratio 2.75) has a back wheel that rolls 2.1 m in one turn. How far does the bicycle move for one turn of the pedals?"
    answer: 5.78
    tolerancePct: 2
    unit: "m"
    explanation: "Distance per pedal turn = gear ratio × wheel circumference = 2.75 × 2.1 m = 5.775 m, about 5.8 m."
  - id: easiest-gear
    type: mcq
    q: "A rider on a mountain bike starts up the steep road to Entoto. Which gear is easiest to push?"
    choices: ["Biggest chainring at the front, smallest sprocket at the back", "Smallest chainring at the front, biggest sprocket at the back", "Biggest chainring and biggest sprocket", "It makes no difference which gear she uses"]
    answerIndex: 1
    explanation: "Small front and big back gives the smallest gear ratio. The wheel turns the fewest times for each pedal turn, so the bike moves the shortest distance per turn. Your foot moves the same distance round the pedal circle, so the force on the pedal is smallest. The price is that you must pedal many more turns to get up the hill."
  - id: bike-vr
    type: numeric
    q: "A bicycle's cranks are 17 cm long, and in its middle gear it moves 4.27 m for each pedal turn. What is its velocity ratio (distance the pedal moves ÷ distance the bike moves)?"
    answer: 0.25
    tolerancePct: 2
    explanation: "In one turn the pedal goes round a circle of 2π × 0.17 m = 1.07 m. VR = 1.07 m ÷ 4.27 m = 0.25. The VR is less than 1: the bike moves 4 times further than your foot."
  - id: bike-efficiency
    type: numeric
    q: "In that gear (VR = 0.25), a pull of 90 N on the pedal holds a 20 N load hanging from the back tyre and lifts it slowly. What is the efficiency of the bicycle?"
    answer: 89
    tolerancePct: 2
    unit: "%"
    explanation: "MA = load ÷ effort = 20 N ÷ 90 N = 0.222. Efficiency = MA ÷ VR × 100% = 0.222 ÷ 0.25 × 100% ≈ 89%. The rest of the work is lost to friction in the chain and the bearings."
  - id: cadence-speed
    type: numeric
    q: "A delivery rider in Addis is in a gear that moves the bike 4.2 m for each pedal turn. She pedals at 60 turns a minute. What is her speed in km/h?"
    answer: 15.1
    tolerancePct: 2
    unit: "km/h"
    explanation: "60 turns a minute is 1 turn a second, so she moves 4.2 m every second: 4.2 m/s. To change m/s to km/h, multiply by 3.6: 4.2 × 3.6 = 15.12 km/h."
  - id: brake-lever
    type: numeric
    q: "On a brake lever, your fingers pull 8 cm from the pivot, and the cable is fixed 2 cm from the pivot. What is the velocity ratio of the lever?"
    answer: 4
    tolerancePct: 1
    explanation: "For a lever, VR = distance from pivot to effort ÷ distance from pivot to load = 8 cm ÷ 2 cm = 4. Your fingers move 4 times further than the cable, so the cable is pulled with up to 4 times the force of your fingers."
  - id: chainring-radius
    type: numeric
    q: "Bicycle chain links are 1.27 cm apart, and each link sits on one tooth. A chainring has 48 teeth. What is the radius of the circle the chain wraps round, in cm?"
    answer: 9.70
    tolerancePct: 2
    unit: "cm"
    explanation: "The distance round the chainring is 48 × 1.27 cm = 60.96 cm. Circumference = 2πr, so r = 60.96 ÷ (2π) = 9.70 cm. More teeth means a bigger circle, which is why we can use teeth instead of radii in the gear ratio."
  - id: vr-below-one
    type: mcq
    q: "The velocity ratio of a bicycle is less than 1. What does this tell you?"
    choices: ["The bicycle is broken", "The force on the pedal is bigger than the force the tyre pushes with, but the tyre moves further and faster than your foot", "The tyre pushes with a bigger force than your foot", "The bicycle gives out more work than you put in"]
    answerIndex: 1
    explanation: "A bicycle is a machine for distance and speed, not for force. Your foot moves a short way round the pedal circle while the bike moves several metres. You pay for that with a bigger force on the pedal than the tyre gives on the road."
  - id: same-work
    type: mcq
    q: "Two riders of the same mass climb the same hill to Entoto, one in the lowest gear and one in a high gear. Ignoring friction, how does the work they do compare?"
    choices: ["The rider in the low gear does less work", "The rider in the high gear does less work", "They do the same work; the low gear needs a smaller force but more pedal turns", "Neither does any work, because the road does it"]
    answerIndex: 2
    explanation: "The work to lift a rider and bike up a hill is weight × height gained, whatever the gear. A low gear only changes how that work is shared out: a smaller force on the pedal, many more pedal turns. No gear saves work."
---
Bicycles are everywhere in Ethiopia: the delivery riders in Addis, farmers carrying sacks of grain to market, the busy streets of Bahir Dar and Hawassa, and the riders who train before sunrise on the steep road to Entoto. A bicycle is not one simple machine. It is several simple machines joined together, and its gears let the rider choose between a big force and a high speed.

## Teeth and chains

At the pedals, the big toothed wheel is the **chainring**. At the back wheel, the small toothed wheel is the **sprocket** (bike mechanics also call it a cog). The chain joins them. Every link of the chain sits on one tooth, so when the chain moves, the same number of teeth pass on both wheels.

On a bicycle with gears, there are up to 3 chainrings at the front and 5 to 12 sprockets at the back. The **derailleur** (the gear changer) lifts the chain from one to another.

Bicycle chain links are always 1.27 cm apart (half an inch). So a wheel with more teeth is a bigger circle:

$$\text{radius} = \frac{\text{teeth} \times 1.27\ \text{cm}}{2\pi}$$

A 48-tooth chainring has a radius of $48 \times 1.27 \div 2\pi \approx 9.7$ cm. A 14-tooth sprocket has a radius of about 2.8 cm.

## Gear ratio

For one turn of the pedals, the chainring pulls its number of teeth of chain round. The sprocket turns once for every one of **its** number of teeth. The back wheel is fixed to the sprocket, so:

$$\text{gear ratio} = \frac{\text{teeth on the chainring}}{\text{teeth on the sprocket}} = \text{turns of the back wheel for one pedal turn}$$

With 48 teeth at the front and 14 at the back, the gear ratio is $48 \div 14 \approx 3.4$: the wheel turns 3.4 times for each pedal turn. With 28 at the front and 28 at the back, it is exactly 1.

A **high gear** has a big gear ratio (big chainring, small sprocket). A **low gear** has a small gear ratio (small chainring, big sprocket).

## How far for each pedal turn

Each turn of the back wheel moves the bicycle forward by the wheel's **circumference**: the distance round the tyre. So:

$$\text{distance per pedal turn} = \text{gear ratio} \times \text{wheel circumference}$$

Measure the circumference by rolling: make a chalk mark on the tyre where it touches the ground, roll the bike forward until the mark is at the ground again, and measure how far it went. A mountain bike with 26-inch wheels rolls about 2.05 m per wheel turn. A big roadster with 28-inch wheels rolls about 2.24 m.

If you know how many pedal turns you make each minute (your **cadence**), you can find your speed:

$$\text{speed} = \text{distance per pedal turn} \times \text{pedal turns per second}$$

## The bicycle as two wheels and axles

A **wheel and axle** is a big wheel and a small wheel fixed together so they turn together. A bicycle has two of them, joined by the chain:

- **At the pedals:** the crank (the arm to the pedal, about 17 cm long) is the big "wheel", and the chainring is the small "axle". Your foot pushes on the big one, the chain is pulled by the small one. This one **multiplies force**: the chain is pulled harder than you push.
- **At the back wheel:** the chain pulls the small sprocket, and the big back wheel pushes on the road. This one works the other way round. The effort is on the small wheel, so it **multiplies distance and speed**: the tyre moves much further than the chain.

The second machine is much stronger than the first, so overall a bicycle trades force for distance. There are other simple machines too: the brake levers and the brake arms are **levers**, the handlebars are a wheel and axle for steering, and every bolt is a **screw**.

## Velocity ratio, mechanical advantage and efficiency of a bicycle

Think of the whole bicycle as one machine. The **effort** is your push on the pedal. The **load** is the force the back tyre pushes with, on the road or on anything hung from it.

In one pedal turn, the pedal goes round a circle of $2\pi R$, where $R$ is the crank length. The tyre moves the distance per pedal turn. So:

$$\text{VR} = \frac{2\pi R}{\text{distance per pedal turn}}$$

For a 17 cm crank, $2\pi R = 2\pi \times 0.17 = 1.07$ m. In a gear that moves the bike 7.0 m per pedal turn, VR $= 1.07 \div 7.0 \approx 0.15$. In a gear that moves it 2.05 m, VR $= 1.07 \div 2.05 \approx 0.52$.

A bicycle's VR is **less than 1** in every gear. Your foot moves less than the bike does. That means the mechanical advantage is less than 1 too: you push harder on the pedal than the tyre pushes on the road.

You find MA by measuring, as for any machine: MA $=$ load ÷ effort. Then efficiency $=$ MA ÷ VR $\times 100\%$. A clean, oiled bicycle chain is one of the most efficient machines there is, often over 90%. A dry, rusty chain or a rubbing brake can waste much more.

## Choosing a gear: hills and flats

On a **flat road** at a steady speed, only a small force is needed at the tyre (about 10–15 N at 20 km/h), to beat air and the tyres' rolling friction. The problem is speed: your legs can only turn the pedals about 60–90 times a minute. A high gear moves the bike far for each turn, so you go fast with a comfortable cadence.

Going **up a hill**, the tyre must also push the weight of you and the bike up the slope. That needs a much bigger force at the tyre. A low gear has a bigger VR, and so a bigger MA. It turns your push into a bigger force at the tyre, so the push you need stays possible. You go slower, and make many more pedal turns.

No gear saves work. The work to climb a hill is weight × height gained, in every gear. Gears only let you choose how that work is shared between force and distance.

## Worked example: the Bahir Dar roadster

A single-speed roadster in Bahir Dar has 44 teeth at the front, 18 at the back, and a wheel that rolls 2.24 m per turn. Its cranks are 17 cm.

- Gear ratio $= 44 \div 18 \approx 2.44$
- Distance per pedal turn $= 2.44 \times 2.24 \approx 5.5$ m
- At 50 pedal turns a minute: $5.5 \times 50 = 274$ m per minute $= 4.6$ m/s $\approx 16$ km/h
- VR $= 1.07 \div 5.5 \approx 0.19$

On the flat roads of Bahir Dar, one gear is enough. In hilly Addis it is not, which is why riders there want bikes with gears.

## Worked example: climbing Entoto

A rider and her mountain bike have a mass of 65 kg, so their weight is $65 \times 9.8 = 637$ N. The road rises about 8 m for every 100 m along it, so the tyre must push about $637 \times 0.08 \approx 51$ N up the slope, plus about 5 N for rolling friction: **about 56 N** in total.

Her bike is about 90% efficient.

| Gear | Distance per pedal turn | VR | MA ($0.9 \times$ VR) | Push on the pedal ($56 \div$ MA) |
|---|---|---|---|---|
| 28 front, 28 back | 2.05 m | 0.52 | 0.47 | about 120 N (like holding 12 kg) |
| 48 front, 14 back | 7.0 m | 0.15 | 0.14 | about 400 N (like holding 41 kg) |

In the low gear the push is easy to keep up for half an hour. In the top gear she would need to stand on the pedal with most of her weight on every stroke, and the pedals would turn so slowly that she would fall over.

For 400 m of height, the road is about $400 \div 0.08 = 5000$ m long. In the low gear that is $5000 \div 2.05 \approx 2400$ pedal turns; in the top gear about 710. But the work is the same: $637 \times 400 \approx 255\,000$ J, plus a little more for friction, in either gear.

## Gears and wheels at home and at work

- A treadle sewing machine in a Merkato tailor's shop: a big foot-driven wheel turns a small wheel on the machine with a belt, so the needle goes up and down many times for each push of the foot.
- A hand drill: a big toothed wheel turned by the handle drives a small one on the drill bit, so the bit spins fast.
- A motor-driven grain mill: often a belt joins wheels of different sizes on the engine and the mill, to set how fast the millstone turns.
- A car or a Bajaj: a gearbox does the same job as a bicycle's gears, with a low gear for starting and climbing, and a high gear for speed on the flat.
