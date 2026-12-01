---
title: Work and energy
summary: What physicists mean by work, the energy of height and the energy of movement, why energy is never lost, and how fast you can transfer it.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Force, Work, Energy and Power", code: "4.4–4.5" }
  - { subject: physics, grade: 9, unit: "Force, Work, Energy and Power", code: "4.6" }
problems:
  - id: push-cart
    type: numeric
    q: "A trader pushes a loaded cart along a flat road with a steady force of 120 N for 15 m. How much work does she do?"
    answer: 1800
    tolerancePct: 1
    unit: "J"
    explanation: "Work = force × distance moved in the direction of the force = 120 N × 15 m = 1800 J."
  - id: mango-pe
    type: numeric
    q: "A 0.25 kg mango hangs 4.0 m above the ground. How much gravitational potential energy does it have, compared with lying on the ground? (Use g = 9.8 N/kg.)"
    answer: 9.8
    tolerancePct: 2
    unit: "J"
    explanation: "PE = m g h = 0.25 kg × 9.8 N/kg × 4.0 m = 9.8 J."
  - id: ball-ke
    type: numeric
    q: "A 0.2 kg ball rolls at 3 m/s. What is its kinetic energy?"
    answer: 0.9
    tolerancePct: 2
    unit: "J"
    explanation: "KE = ½ m v² = 0.5 × 0.2 kg × (3 m/s)² = 0.5 × 0.2 × 9 = 0.9 J. Square the speed first, then multiply."
  - id: drop-speed
    type: numeric
    q: "A stone is dropped from 1.8 m. Ignoring air resistance, how fast is it moving just before it hits the ground? (Use g = 9.8 m/s².)"
    answer: 5.94
    tolerancePct: 2
    unit: "m/s"
    explanation: "All the PE becomes KE: m g h = ½ m v². The mass cancels, so v = √(2 g h) = √(2 × 9.8 × 1.8) = √35.28 ≈ 5.94 m/s."
  - id: double-speed
    type: mcq
    q: "A bajaj doubles its speed from 20 km/h to 40 km/h. What happens to its kinetic energy?"
    choices: ["It stays the same", "It doubles", "It becomes four times bigger", "It halves"]
    answerIndex: 2
    explanation: "KE = ½ m v². Doubling v multiplies v² by 2 × 2 = 4. That's why a crash at 40 km/h is so much worse than at 20 km/h, and why the brakes need four times as much distance to stop it."
  - id: holding-bucket
    type: mcq
    q: "You hold a heavy bucket of water perfectly still for two minutes. Your arms get tired. How much work do you do ON THE BUCKET?"
    choices: ["None, because the bucket doesn't move", "Its weight × 2 minutes", "Its weight × the height of your arms", "It depends on how strong you are"]
    answerIndex: 0
    explanation: "Work on an object needs a force AND a distance moved in the direction of that force. The bucket doesn't move, so no work is done on it. Your muscles still use energy (it becomes heat in your body), which is why you get tired."
  - id: stair-power
    type: numeric
    q: "A 50 kg student runs up stairs that rise 3.0 m vertically in 5.0 s. What is her useful power output? (Use g = 9.8 N/kg.)"
    answer: 294
    tolerancePct: 2
    unit: "W"
    explanation: "Work = m g h = 50 × 9.8 × 3.0 = 1470 J. Power = work ÷ time = 1470 J ÷ 5.0 s = 294 W."
  - id: kettle-kwh
    type: numeric
    q: "A 1000 W electric kettle runs for 6 minutes. How much energy does it use, in kilowatt-hours?"
    answer: 0.1
    tolerancePct: 2
    unit: "kWh"
    explanation: "1000 W = 1 kW, and 6 minutes = 0.1 hours. Energy = 1 kW × 0.1 h = 0.1 kWh (which is 360,000 J)."
  - id: horsepower
    type: numeric
    q: "One horsepower is 746 W. A small water pump is rated at 373 W. What is that in horsepower?"
    answer: 0.5
    tolerancePct: 2
    unit: "hp"
    explanation: "373 W ÷ 746 W per hp = 0.5 hp."
---
A woman carries a jerrycan of water up a hill. A mango falls from a tree. A runner sprints up the stadium steps. In each one, **energy** is moving from one place or form to another. This unit gives you the tools to measure it.

## Work: force times distance

In everyday speech, "work" means anything tiring. In physics it has an exact meaning. You do **work** on an object when you push or pull it and it moves in the direction of your force:

$$W = F \times d$$

- $F$ is the force in newtons (N),
- $d$ is the distance moved **in the direction of the force**, in metres (m),
- $W$ is the work in **joules** (J). One joule is the work done by a 1 N force moving 1 m.

**No movement, no work.** Holding a sack still does no work on the sack, even though your arms get tired.

**Wrong direction, no work.** When you carry a bucket along a flat corridor, your upward force holds it up, but it moves sideways. Your upward force does no work on it.

**Lifting.** To lift something at a steady speed you pull up with a force equal to its weight, $mg$. Lifting it a height $h$:

$$W = m g h$$

where $g = 9.8$ N/kg. Lifting a 20 L jerrycan of water (about 20 kg) onto a 1.5 m high shelf takes $20 \times 9.8 \times 1.5 = 294$ J.

## Energy: the ability to do work

**Energy** is what lets something do work. It is also measured in joules. Doing work on something is one way of giving it energy. Two kinds matter most here.

**Gravitational potential energy** is the energy something has because of its height. Lifting it does work on it, and that work is stored:

$$PE = m g h$$

A 0.25 kg mango 4 m up a tree has $0.25 \times 9.8 \times 4 = 9.8$ J of PE compared with the ground. Twice as high, twice the PE. Twice the mass, twice the PE.

**Kinetic energy** is the energy something has because it is moving:

$$KE = \tfrac{1}{2} m v^2$$

where $v$ is the speed in m/s. The speed is **squared**: double the speed and the KE becomes four times bigger. A 0.2 kg ball at 3 m/s has $\tfrac12 \times 0.2 \times 3^2 = 0.9$ J.

## Energy is conserved

Energy is never made and never destroyed. It only changes form or moves from one thing to another. This is the **law of conservation of energy**.

As a mango falls, it loses PE and gains the same amount of KE (as long as air resistance is small). Just before it lands:

$$m g h = \tfrac12 m v^2 \quad\Rightarrow\quad v = \sqrt{2 g h}$$

The mass cancels: a heavy and a light mango falling from the same branch hit the ground at the same speed. But the heavy one carries more energy, so it makes a bigger dent.

**Worked example.** A mango falls 1.8 m. Its speed at the ground is $v = \sqrt{2 \times 9.8 \times 1.8} = \sqrt{35.3} \approx 5.9$ m/s.

## Where does the energy go?

When the mango hits the ground, its KE seems to vanish. It doesn't. It goes into:

- **squashing and denting** the mango and pushing soil aside (work done on them),
- **heat**: the mango and the ground warm up a tiny amount,
- **sound**: the thud carries a little energy away.

The same happens with a ball rolling down a track. Some of the PE becomes KE of the ball moving along, some becomes the KE of the ball **spinning**, and some is turned into heat and sound by friction and bumps. Add them all up and you get back the PE you started with. Energy that ends up as heat spread around is still there, but we can't easily use it again. People often call it "wasted" or "lost".

**Stopping force.** If a moving object is stopped over a distance $d$, the ground does work on it. The average stopping force is

$$F = \frac{\text{energy}}{d}$$

A soft landing (bigger $d$) means a smaller force. That's why a mango falling onto grass bruises less than one falling onto a concrete path.

## Power: how fast

**Power** is how fast work is done, or how fast energy is transferred:

$$P = \frac{W}{t}$$

It is measured in **watts** (W). One watt is one joule per second.

For climbing stairs or lifting a load:

$$P = \frac{m g h}{t}$$

Two students climbing the same stairs do the same work if they have the same mass. The one who does it faster has more power.

**Worked example.** A 50 kg student runs up 3.0 m of stairs in 5.0 s. Work $= 50 \times 9.8 \times 3.0 = 1470$ J. Power $= 1470 \div 5.0 = 294$ W.

**Other units.**

- **Kilowatt (kW):** 1 kW = 1000 W.
- **Horsepower (hp):** an old unit from the days of steam engines; 1 hp = 746 W. A fit horse can work at about 1 hp for a long time. A strong person can manage that only for a few seconds.
- **Kilowatt-hour (kWh):** a unit of **energy**, not power. It is the energy used by a 1 kW device in one hour: $1 \text{ kWh} = 1000 \text{ W} \times 3600 \text{ s} = 3{,}600{,}000$ J. Your family's electricity bill counts kWh.
