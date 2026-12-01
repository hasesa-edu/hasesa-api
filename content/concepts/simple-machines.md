---
title: Simple machines
summary: The six simple machines, how to measure what they do for you (mechanical advantage, velocity ratio, efficiency), and why no machine ever gives you free work.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Simple Machines", code: "5.1–5.6" }
  - { subject: physics, grade: 9, unit: "Force, Work, Energy and Power", code: "4.4" }
  - { subject: mathematics, grade: 9, unit: "Ratio, proportion and percentage" }
problems:
  - id: which-machine
    type: mcq
    q: "A farmer splits a log with an axe. Which simple machine is the axe head?"
    choices: ["A lever", "A wedge", "A pulley", "A wheel and axle"]
    answerIndex: 1
    explanation: "The axe head is a wedge: two sloping faces back to back. As it moves down into the log, the slopes push the two halves of the wood apart with a much bigger force than the blow."
  - id: pulley-ma
    type: numeric
    q: "A pulley system lifts a 400 N bucket of concrete when the worker pulls with 125 N. What is its mechanical advantage?"
    answer: 3.2
    tolerancePct: 1
    explanation: "MA = load ÷ effort = 400 N ÷ 125 N = 3.2. It has no unit, because it is newtons divided by newtons."
  - id: pulley-vr
    type: numeric
    q: "The worker pulls 2.4 m of rope through the same pulley system, and the bucket rises 0.6 m. What is the velocity ratio?"
    answer: 4
    tolerancePct: 1
    explanation: "VR = distance moved by the effort ÷ distance moved by the load = 2.4 m ÷ 0.6 m = 4. That fits a block and tackle with 4 rope sections holding up the bottom pulley."
  - id: pulley-efficiency
    type: numeric
    q: "Using the two answers above (MA = 3.2 and VR = 4), what is the efficiency of the pulley system, in percent?"
    answer: 80
    tolerancePct: 1
    unit: "%"
    explanation: "Efficiency = MA ÷ VR × 100% = 3.2 ÷ 4 × 100% = 80%. The other 20% of the work goes into friction in the pulleys and into lifting the bottom pulley itself."
  - id: ramp-vr
    type: numeric
    q: "Workers lay a 3.0 m plank from the ground to the back of a truck, 1.2 m up. What is the velocity ratio of this ramp?"
    answer: 2.5
    tolerancePct: 1
    explanation: "For a ramp, VR = length of the slope ÷ height = 3.0 m ÷ 1.2 m = 2.5. The load travels 3.0 m along the plank to rise 1.2 m."
  - id: windlass-effort
    type: numeric
    q: "A well windlass has a crank of radius 30 cm on an axle of radius 6 cm. It is 75% efficient. What effort at the crank lifts a 150 N bucket of water?"
    answer: 40
    tolerancePct: 2
    unit: "N"
    explanation: "VR = crank radius ÷ axle radius = 30 ÷ 6 = 5. MA = efficiency × VR = 0.75 × 5 = 3.75. Effort = load ÷ MA = 150 N ÷ 3.75 = 40 N."
  - id: work-sack
    type: numeric
    q: "A worker lifts a 200 N sack of cement straight up by 1.5 m. How much work does the worker do on the sack?"
    answer: 300
    tolerancePct: 1
    unit: "J"
    explanation: "Work = force × distance moved in the direction of the force = 200 N × 1.5 m = 300 J."
  - id: why-not-100
    type: mcq
    q: "Why is the efficiency of a real pulley system always less than 100%?"
    choices: ["The load gets lighter as it rises", "Some of the work in goes into friction and into lifting the moving parts of the machine", "The rope stores the energy and gives it back later", "Machines can only use half of your force"]
    answerIndex: 1
    explanation: "Work in = useful work out + wasted work. In a pulley, the wasted work heats the axles and rope (friction) and lifts the bottom pulley. So the useful work out is always a bit less than the work you put in."
  - id: ramp-trade
    type: mcq
    q: "You push a barrel up a long, gentle ramp instead of lifting it straight up. Compared with lifting it, what happens?"
    choices: ["Smaller force and less work", "Smaller force, but the same work or a little more", "Bigger force, but less work", "The same force over a longer distance"]
    answerIndex: 1
    explanation: "The ramp lets you use a smaller force over a longer distance. Force × distance stays the same for a perfect ramp, and is a little more for a real one because of friction. No machine saves work."
---
A worker on a building site in Addis hauls a bucket of concrete up three floors with a rope and a wheel. A farmer splits firewood with an axe. You open a bottle of Ambo with an opener. Each of them is using a **simple machine**: a device that makes a job easier by changing the size or the direction of a force.

## What a machine does for you

A machine never gives you extra energy. What it can do is:

- let you use a **smaller force** to move a heavy load (a crowbar, a ramp, a windlass),
- change the **direction** of your force (pulling down on a rope to lift a bucket up),
- make something move **further or faster** than your hand (a broom, a bicycle).

The force you put in is the **effort**. The force the machine works against, often the weight of something, is the **load**.

## Work: force times distance

In physics, you do **work** when a force moves something in the direction of the force:

$$W = F \times d$$

Work is measured in **joules** (J): 1 J is the work done by a force of 1 N moving 1 m. Lifting a 200 N sack of cement 1.5 m takes $200 \times 1.5 = 300$ J.

A machine has two lots of work:

- **work in** $=$ effort $\times$ distance the effort moves,
- **work out** $=$ load $\times$ distance the load moves.

Work out can never be more than work in. This is the most important rule in this unit. If a machine lets you use a smaller force, your hand **must** move further.

## Six simple machines

| Machine | What it is | Examples |
|---|---|---|
| Lever | a bar turning about a pivot | crowbar, bottle opener, scissors, wheelbarrow |
| Wheel and axle | a big wheel or crank fixed to a thin axle | well windlass, door handle, tap, screwdriver |
| Pulley | a wheel with a rope over it | building-site hoist, flagpole, clothesline |
| Inclined plane | a ramp or slope | plank onto a truck, mountain road |
| Wedge | two ramps back to back that move | axe, knife, door wedge, the iron tip of a *maresha* plough |
| Screw | a ramp wrapped round a rod | screws, bottle tops, jar lids, a vice in a woodwork shop |

Bigger machines, such as a bicycle or a grain mill, are made of several simple machines joined together.

## Mechanical advantage

**Mechanical advantage** (MA) tells you how many times the machine multiplies your force:

$$\text{MA} = \frac{\text{load}}{\text{effort}}$$

MA has no unit (newtons ÷ newtons). If MA $= 4$, a 400 N load needs only 100 N of effort. You find MA by **measuring** the effort, for example with a spring scale.

## Velocity ratio

**Velocity ratio** (VR) tells you how many times further the effort moves than the load:

$$\text{VR} = \frac{\text{distance moved by the effort}}{\text{distance moved by the load}}$$

VR depends only on the shape of the machine, so you can often work it out with a ruler:

| Machine | Velocity ratio |
|---|---|
| Lever | distance from pivot to effort ÷ distance from pivot to load |
| Pulley system | number of rope sections holding up the moving pulley(s) |
| Wheel and axle | radius of wheel (or crank) ÷ radius of axle, $R/r$ |
| Inclined plane | length of slope ÷ height, $L/h$ |
| Screw turned by a handle | distance round the handle ÷ distance between threads, $2\pi R / p$ |

## Efficiency

$$\text{efficiency} = \frac{\text{work out}}{\text{work in}} \times 100\% = \frac{\text{MA}}{\text{VR}} \times 100\%$$

The two forms are the same thing. Work out ÷ work in $= \dfrac{\text{load} \times d_{\text{load}}}{\text{effort} \times d_{\text{effort}}}$, and that is $\dfrac{\text{load}}{\text{effort}} \div \dfrac{d_{\text{effort}}}{d_{\text{load}}} = \text{MA} \div \text{VR}$.

A perfect machine would be 100% efficient, with MA $=$ VR. Real machines are always less than 100%, because some work in is wasted:

- **friction** in axles, between a rope and a wheel, or between a box and a ramp, turns some work into heat,
- the machine has to lift **its own moving parts**, such as the bottom pulley of a block and tackle.

So the measured MA is always smaller than the VR.

## Worked example: the building-site pulley

A block and tackle has 4 rope sections holding the bottom pulley. A worker pulls 2.0 m of rope with a force of 100 N, and a 300 N bucket of concrete rises 0.5 m.

- MA $= 300 \div 100 = 3$
- VR $= 2.0 \div 0.5 = 4$ (it matches the 4 rope sections)
- Efficiency $= 3 \div 4 \times 100\% = 75\%$

Check with work: work in $= 100 \times 2.0 = 200$ J, work out $= 300 \times 0.5 = 150$ J, and $150 \div 200 = 75\%$. The missing 50 J went into friction and lifting the bottom pulley.

## Worked example: loading the Isuzu

Two workers roll a 2000 N oil drum up two planks onto an Isuzu truck. The planks are 3.0 m long and the truck bed is 1.0 m high. Rolling wastes little work, so the ramp is about 90% efficient.

- VR $= 3.0 \div 1.0 = 3$
- MA $= 0.90 \times 3 = 2.7$
- Effort $= 2000 \div 2.7 \approx 740$ N, about 370 N for each worker.

Lifting the drum straight up would need 2000 N. The ramp cuts the force to about a third, but the drum travels three times as far.

## Worked example: the village windlass

A hand-dug well in a village is 15 m deep. The windlass has a crank of radius 30 cm on a wooden drum of radius 7.5 cm, and it lifts a 150 N bucket of water. It is about 75% efficient.

- VR $= 30 \div 7.5 = 4$
- MA $= 0.75 \times 4 = 3$, so the effort is $150 \div 3 = 50$ N
- Each turn lifts the bucket by the distance round the drum: $2\pi \times 0.075 \approx 0.47$ m. So 15 m takes $15 \div 0.47 \approx 32$ turns.

## Machines at home and at work

At home: a knife, a needle and an onion chopper's blade are wedges; a tap, a door handle and a screwdriver are wheels and axles; scissors, a bottle opener and tongs are levers; a jar lid and a bottle top are screws.

At work: builders use crowbars, pulleys and ramps; carpenters use saws (rows of tiny wedges), screws and vices; farmers use the *maresha* (a wedge pulled by oxen) and the sickle; mechanics use spanners (levers) and jacks (screws or levers); a hand-dug well uses a windlass.

## Designing a simple machine

To design a machine for a job, work backwards from what you need:

1. **The load**: how heavy is it, and how far must it move?
2. **The effort** you can give: a person can pull steadily with about 100–200 N.
3. **The MA you need**: load ÷ effort.
4. **The VR to build**: VR $=$ MA ÷ efficiency. Guess the efficiency from a test (60–90% is common), so the VR must be **bigger** than the MA you need.
5. **Build, test, improve**: measure the effort. Too high? Increase the VR (longer crank, more rope sections, gentler ramp) or reduce friction (grease, smooth wheels, rollers).

Remember the cost: a bigger VR means the effort moves further, so the job takes longer.
