---
title: Sound
summary: Sound is a vibration passed on through air, water or solids as a longitudinal wave. Its speed, echoes, pitch, loudness and quality all come from how the vibration is made and what it travels through.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Mechanical Oscillation and Sound Wave", code: "6.4–6.6" }
problems:
  - id: air-moves
    type: mcq
    q: "A kebero (drum) is beaten in the school compound and the sound reaches you 50 m away. What do the bits of air between you and the drum do?"
    choices: ["They travel from the drum all the way to your ear", "They move back and forth a tiny distance, along the direction the sound travels", "They move up and down, at right angles to the direction the sound travels", "They stay completely still"]
    answerIndex: 1
    explanation: "Sound in air is a longitudinal wave. Each bit of air only moves back and forth a tiny distance, along the line the sound travels, and passes the push on to the next bit. The energy travels to you; the air near the drum does not."
  - id: thunder-distance
    type: numeric
    q: "During a storm over Entoto you see lightning, then hear the thunder 6.0 s later. Sound travels at 340 m/s. How far away was the lightning, in kilometres?"
    answer: 2.04
    tolerancePct: 3
    unit: "km"
    explanation: "Light reaches you almost at once, so the 6.0 s is the time the sound took. Distance = speed × time = 340 × 6.0 = 2,040 m = 2.04 km. The quick rule \"seconds ÷ 3 = kilometres\" gives 6 ÷ 3 = 2 km."
  - id: echo-time
    type: numeric
    q: "You clap 85 m in front of a tall stone wall. Sound travels at 340 m/s. How long after the clap do you hear the echo, in seconds?"
    answer: 0.5
    tolerancePct: 2
    unit: "s"
    explanation: "The sound goes to the wall and back, so it travels 2 × 85 = 170 m. Time = distance ÷ speed = 170 ÷ 340 = 0.5 s."
  - id: field-speed
    type: numeric
    q: "A team stands 170 m from a student who bangs a pot. Ten timers measure the delay between seeing and hearing the bang. Their mean is 0.50 s. What speed of sound did they measure, in m/s?"
    answer: 340
    tolerancePct: 2
    unit: "m/s"
    explanation: "Speed = distance ÷ time = 170 ÷ 0.50 = 340 m/s."
  - id: hot-dire-dawa
    type: numeric
    q: "The speed of sound in air is about v = 331 + 0.6T m/s, where T is the temperature in °C. What is the speed of sound on a 35 °C afternoon in Dire Dawa, in m/s?"
    answer: 352
    tolerancePct: 1
    unit: "m/s"
    explanation: "v = 331 + 0.6 × 35 = 331 + 21 = 352 m/s. On a 10 °C morning in Addis Ababa it is 331 + 6 = 337 m/s. Warmer air carries sound a little faster."
  - id: blow-harder
    type: mcq
    q: "You blow across the top of a bottle softly, then harder, and the note stays the same. What changed?"
    choices: ["The frequency got bigger", "The amplitude got bigger, so the sound was louder", "The speed of sound got bigger", "The wavelength got shorter"]
    answerIndex: 1
    explanation: "Blowing harder makes the air vibrate further back and forth: a bigger amplitude. You hear a louder sound. The pitch (frequency) is set by the bottle, so it stays the same."
  - id: moon
    type: mcq
    q: "Two astronauts stand on the Moon, where there is no air. One bangs two rocks together right next to the other's helmet. What does the second astronaut hear?"
    choices: ["A loud bang", "A quiet bang", "Nothing through the empty space, because sound needs something to travel through", "An echo"]
    answerIndex: 2
    explanation: "Sound is a vibration passed from particle to particle. Empty space has no particles, so the sound cannot cross it. (If the astronauts touch helmets, the sound can travel through the solid helmets.)"
  - id: hear-which
    type: mcq
    q: "Which of these sounds can a healthy 15-year-old hear?"
    choices: ["An elephant's rumble at 12 Hz", "A krar note at 440 Hz", "A bat's call at 50,000 Hz", "A clinic ultrasound scan at 3,000,000 Hz"]
    answerIndex: 1
    explanation: "Young people hear from about 20 Hz to about 20,000 Hz. 12 Hz is infrasound (too low) and 50,000 Hz and 3 MHz are ultrasound (too high)."
  - id: ultrasound-wavelength
    type: numeric
    q: "An ultrasound scanner at a clinic in Hawassa uses a frequency of 2.0 MHz. Sound travels through the body at about 1,540 m/s. What is the wavelength, in millimetres?"
    answer: 0.77
    tolerancePct: 3
    unit: "mm"
    explanation: "λ = v ÷ f = 1,540 ÷ (2.0 × 10⁶) = 7.7 × 10⁻⁴ m = 0.77 mm. Such a short wavelength lets the scanner see small details inside the body."
  - id: quality
    type: mcq
    q: "A washint (flute) and a krar both play a note of exactly 392 Hz at the same loudness. You can still tell which is which. Why?"
    choices: ["They have different frequencies", "They have different amplitudes", "Their waves have different shapes, so the sounds have a different quality (timbre)", "Sound travels faster from the krar"]
    answerIndex: 2
    explanation: "Each instrument adds its own mix of higher, weaker frequencies (overtones) to the main note. This gives each wave its own shape and each instrument its own quality, or timbre."
---
## How sound is made

Every sound starts with something **vibrating**: a krar string, the skin of a kebero, the glass of a bottle, the air inside a washint, or the vocal folds in your throat. Touch your throat while you hum: you can feel it buzz.

A vibrating object pushes on the air next to it, again and again. Each push squeezes the air a little. Each pull back lets it spread out.

## How sound travels

The squeezed air pushes on the air next to it, which pushes on the next, and so on. The pattern travels outwards from the source. This is a **sound wave**.

- Places where the air is squeezed together are **compressions**.
- Places where the air is spread out are **rarefactions**.

The air particles only move back and forth a tiny distance, **along** the direction the sound travels. A wave like this is called **longitudinal**. (A wave on a rope, where each bit moves sideways, is transverse.) A push-and-pull slinky shows the same pattern of compressions and rarefactions.

The distance from one compression to the next is the **wavelength** $\lambda$. As for every wave, speed, frequency and wavelength are linked by

$$v = f\lambda$$

## Sound needs a medium

The stuff a wave travels through is its **medium**. Sound can travel through gases (air), liquids (water) and solids (wood, string, steel). It **cannot** travel through empty space, because there are no particles to pass the vibration on. That is why space is silent, even though the Sun is very noisy.

Put your ear on one end of a desk while a friend scratches the other end gently. You hear it clearly through the wood, though you can hardly hear it through the air. A string-and-cup telephone works the same way: the string carries the vibration from one cup to the other.

## The speed of sound

| Medium | Speed of sound (about) |
|---|---|
| Air at 15 °C | 340 m/s |
| Water | 1,500 m/s |
| Human body tissue | 1,540 m/s |
| Wood (along the grain) | 4,000 m/s |
| Steel | 5,000 m/s |

Sound is fastest in solids, where the particles are close together and strongly linked. In air, the speed depends on the **temperature**:

$$v \approx 331 + 0.6\,T \quad \text{(v in m/s, T in °C)}$$

**Worked example.** On a cool morning in Addis Ababa, the temperature is 12 °C.

$$v = 331 + 0.6 \times 12 = 331 + 7.2 = 338.2\ \text{m/s}$$

In hot Dire Dawa at 35 °C, $v = 331 + 21 = 352$ m/s. The difference is small, about 4%. The thin air of the highlands does not slow sound down by itself; only the temperature matters.

Light is about a million times faster than sound ($3 \times 10^8$ m/s). So when something far away makes a bang, you **see** it almost at once but **hear** it later. You can use this to measure the speed of sound:

$$v = \frac{\text{distance}}{\text{time delay}}$$

**Worked example: thunder.** Sound goes about 340 m each second, so it takes about 3 s to go 1 km. Count the seconds from the lightning flash to the thunder and divide by 3 to get the distance in kilometres. A 9-second gap means the storm is about 3 km away.

## Echoes

An **echo** is sound that bounces back from a large hard surface, such as a cliff, a stone wall or the side of a building. The sound travels **there and back**, so

$$\text{time for echo} = \frac{2d}{v}$$

where $d$ is the distance to the wall.

**Worked example.** A student stands 68 m from the wall of the school hall and claps. The echo returns after

$$t = \frac{2 \times 68}{340} = \frac{136}{340} = 0.4\ \text{s}$$

Your ear can only hear an echo as separate from the clap if it comes back at least about 0.1 s later. That needs a wall at least about 17 m away.

**Using echoes.** Bats and dolphins find food by listening to the echoes of their calls (**echo-location**). Boats use **sonar** to measure the depth of a lake such as Lake Tana: they send a sound pulse down and time the echo from the bottom. Clinics use **ultrasound** scanners to look at a baby before birth: echoes from inside the body build a picture on a screen, with no harmful radiation.

## Pitch: high and low

**Pitch** is how high or low a sound is. It depends on the **frequency**: the number of vibrations each second, in hertz (Hz). A fast vibration gives a high pitch; a slow vibration gives a low pitch.

- Short, light, tight things vibrate fast: a short krar string, a small glass, a short column of air.
- Long, heavy, loose things vibrate slowly: a long string, a big drum, a long column of air.

When a note goes up by an **octave**, its frequency doubles. 220 Hz and 440 Hz sound like "the same note", one higher.

## Loudness: soft and strong

**Loudness** depends on the **amplitude**: how far the particles move back and forth. Pluck a string hard, beat a drum hard or blow strongly and the amplitude is bigger, the wave carries more energy, and the sound is louder. The pitch stays the same.

Loudness is measured in **decibels** (dB). A phone decibel-meter app shows it.

| Sound | About |
|---|---|
| Quiet library | 30–40 dB |
| Normal talking, 1 m away | 60 dB |
| Busy traffic in Merkato | 80 dB |
| A minibus horn up close | 100 dB |

Every extra 10 dB means ten times as much sound energy. Long hours above about 85 dB can damage your hearing for life.

## Quality: why a washint is not a krar

Play the same note, at the same loudness, on a washint, a krar and a bottle. Your ear still tells them apart. This is the **quality** (or **timbre**) of the sound.

Real instruments do not vibrate at one frequency only. Along with the main note, they make weaker **overtones** at 2, 3, 4… times the main frequency. Each instrument has its own mix, so its wave has its own **shape**. A blown bottle gives an almost pure, smooth wave (it sounds soft and "hooty"); a krar string gives a spiky wave rich in overtones (it sounds bright).

## What we can hear

Young people hear from about **20 Hz to 20,000 Hz**. This is the **audible range**. It shrinks as we get older, especially at the top.

- Below 20 Hz is **infrasound**. Elephants and earthquakes make it.
- Above 20,000 Hz is **ultrasound**. Bats, dogs' whistles and clinic scanners use it.
