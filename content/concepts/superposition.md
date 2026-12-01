---
title: Wave pulses and superposition
summary: What happens when a wave hits a wall, and when two waves meet. Waves bounce back, pass straight through each other, and add up where they overlap, making some places big and some places calm.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Mechanical Oscillation and Sound Wave", code: "6.1, 6.3, 6.5" }
problems:
  - id: same-side
    type: numeric
    q: "Two pulses travel towards each other on a rope. One is 3 cm high and the other is 2 cm high, both on the same side. How high is the rope at the moment the two pulses are exactly on top of each other, in centimetres?"
    answer: 5
    tolerancePct: 2
    unit: "cm"
    explanation: "Superposition: the displacements add. 3 cm + 2 cm = 5 cm. This is constructive interference."
  - id: opposite-sides
    type: numeric
    q: "A pulse 3 cm high (upwards) meets a pulse 2 cm deep (downwards) on the same rope. How far above the resting line is the rope where they overlap exactly, in centimetres?"
    answer: 1
    tolerancePct: 2
    unit: "cm"
    explanation: "Count up as + and down as −. 3 cm + (−2 cm) = +1 cm. The pulses partly cancel: destructive interference. If both had been 3 cm, the rope would be flat for a moment."
  - id: after-meeting
    type: mcq
    q: "Two pulses on a slinky meet in the middle. What happens after they meet?"
    choices: ["They bounce off each other and go back", "They both stop", "They pass through each other and carry on, the same shape as before", "They join into one big pulse that keeps going"]
    answerIndex: 2
    explanation: "Waves don't crash like balls. They add up only while they overlap. After that, each pulse carries on as if the other had never been there."
  - id: fixed-end
    type: mcq
    q: "You send an upward pulse along a rope tied tightly to a pole. What comes back?"
    choices: ["Nothing: the pole absorbs it", "An upward pulse", "A downward (upside-down) pulse", "Two smaller pulses"]
    answerIndex: 2
    explanation: "At a fixed end, the pulse reflects upside down. The rope pulls up on the pole, the pole pulls down on the rope (Newton's third law), and that sends back an inverted pulse. At a free end the pulse comes back the right way up."
  - id: calm-spot
    type: mcq
    q: "Two stones drop into still water at the same moment, and send out ripples 20 cm from crest to crest. A floating leaf is 50 cm from one stone and 60 cm from the other. What does the leaf do?"
    choices: ["Bobs strongly: crests always arrive together", "Stays nearly still: a crest from one always meets a trough from the other", "Moves only towards the nearer stone", "We cannot say without knowing the speed"]
    answerIndex: 1
    explanation: "The path difference is 60 − 50 = 10 cm, which is half a wavelength. A crest from one stone arrives with a trough from the other, so they cancel: destructive interference."
  - id: smallest-difference
    type: numeric
    q: "Two dippers make ripples with a wavelength of 8 cm. What is the smallest path difference, in centimetres, that gives a calm spot?"
    answer: 4
    tolerancePct: 2
    unit: "cm"
    explanation: "A calm spot needs a crest to meet a trough. That happens when the path difference is half a wavelength: 8 ÷ 2 = 4 cm. (Also at 12 cm, 20 cm, and so on.)"
  - id: tray-wavelength
    type: numeric
    q: "In a water tray, ripples travel at 30 cm/s. You dip a pencil in the water 4 times a second. What is the wavelength, in centimetres?"
    answer: 7.5
    tolerancePct: 2
    unit: "cm"
    explanation: "λ = v ÷ f = 30 cm/s ÷ 4 Hz = 7.5 cm."
  - id: where-energy
    type: mcq
    q: "In an interference pattern, some spots are calm. What has happened to the energy that would have reached them?"
    choices: ["It is destroyed", "It turns into heat at the calm spots", "It goes to the places where the waves add up, so those places are stronger", "It goes back to the source"]
    answerIndex: 2
    explanation: "Energy is never destroyed. Interference only moves it around: less arrives at the calm spots and more arrives where the waves add up. Overall, the energy is the same."
---
## Pulses and waves

Flick one end of a long rope once and a single hump runs along it. That is a **pulse**. Keep flicking at a steady rate and you get a train of pulses, one after another: a **continuous wave**.

A pulse is the easiest wave to watch. You can follow it with your eye, see it bounce off the end, and see what happens when it meets another pulse.

## Reflection

When a wave reaches the end of what it travels in, it bounces back. This is **reflection**.

- **Fixed end** (a rope tied tightly to a pole or a door handle): the pulse comes back **upside down**. The rope pulls up on the pole, the pole pulls down on the rope, and that sends back a downward pulse.
- **Free end** (a rope end that can slide up and down, for example a ring on a smooth pole): the pulse comes back **the right way up**.

Water waves reflect too. Ripples hit the side of a basin and come back. If they hit a straight wall at an angle, they bounce off at the same angle, like a ball off a wall. An echo is reflected sound.

## The superposition principle

What happens when two pulses on a rope meet? They don't crash. Where they overlap, the rope's displacement is the **sum** of the two displacements:

$$y_{\text{total}} = y_1 + y_2$$

Count upwards as + and downwards as −. This is the **principle of superposition**.

- **Constructive interference:** two crests meet (or two troughs). They add up to a bigger wave. A 3 cm pulse and a 2 cm pulse on the same side make a 5 cm hump.
- **Destructive interference:** a crest meets a trough. They cancel, fully or partly. A 3 cm crest and a 2 cm trough make a 1 cm hump. A 3 cm crest and a 3 cm trough make the rope flat, just for a moment.

After they meet, each pulse **carries on unchanged**, as if the other had never been there. Waves pass through each other. That is why you can hear a friend talk while a minibus horn is sounding: the sound waves cross without spoiling each other.

## Two sources: interference patterns

Now drop two stones into still water, say on a calm morning on Lake Tana, at the same moment. Each makes rings. Where the rings overlap, a pattern appears: lines where the water bobs strongly, with **calm lines** between them.

Why? Look at one spot. Ripples from both stones reach it.

- If the spot is the **same distance** from both stones, the crests arrive together: big waves.
- If it is **one whole wavelength** further from one stone, the crests still arrive together: big waves again.
- If it is **half a wavelength** further from one stone, a crest from one arrives with a trough from the other: the water stays calm.

The difference in the two distances is the **path difference**. For two sources dipping in step:

| Path difference | What arrives together | Result |
|---|---|---|
| $0, \lambda, 2\lambda, \dots$ | crest with crest | big waves (constructive) |
| $\tfrac{1}{2}\lambda, 1\tfrac{1}{2}\lambda, \dots$ | crest with trough | calm (destructive) |

## Worked example: the floating leaf

Two stones make ripples with a wavelength of 20 cm. A leaf is 50 cm from one stone and 60 cm from the other.

Path difference = 60 − 50 = 10 cm. In wavelengths: $10 \div 20 = \tfrac{1}{2}$. Half a wavelength, so a crest always meets a trough there. The leaf hardly moves.

A second leaf is 50 cm from one and 70 cm from the other. Path difference = 20 cm = $1\lambda$. Crest meets crest: this leaf bobs strongly.

## Where does the energy go?

At a calm spot, two waves seem to cancel each other out. But energy can't be destroyed. Interference only **moves** the energy around: less arrives at the calm lines, and more arrives on the busy lines between them.

## Superposition in daily life

- **Noise-cancelling headphones** make a sound wave that is the upside-down copy of the noise. The two add up to almost nothing.
- Two loudspeakers playing the same note make loud and quiet spots in a hall. Walk across the room and you can hear them.
- Two krar strings that are almost, but not quite, in tune make a sound that grows loud and soft over and over (**beats**). Players use this to tune.
