---
# The project path: the suggested order of the open modules, project first.
# Each build brings in the theory it needs, and later builds reuse it. The
# Academy page shows this as its main way in; the textbook units are a lookup.
# Every open module must appear exactly once. `why` is one short sentence a
# student reads: what this build adds to what they already did.
stages:
  - id: launch-and-measure
    title: Launch and measure
    summary: Fly, time and measure things, and learn the units, graphs and forces you need to explain them.
    modules:
      - module: bottle-rocket
        why: Start with a launch. To explain why it flies, you need force, motion and careful measurement.
      - module: measuring-masters
        why: Your rocket needed good measurements. Learn units, prefixes and how to measure very small things.
      - module: sun-clock
        why: Measure time with only the Sun and a shadow, and see where our units of time come from.
      - module: motion-lab
        why: Turn your own walks into graphs, and read speed and acceleration from them.
      - module: catapult-range
        why: Put it together. Aim a launcher, and use energy and motion to predict where it lands.
  - id: push-pull-lift
    title: Push, pull, lift
    summary: Measure forces, beat friction, and build machines that let a small effort lift a big load.
    modules:
      - module: slide-and-grip
        why: Every machine fights friction. Measure it, and find what makes it bigger or smaller.
      - module: spring-scale
        why: Make your own tool for measuring force, in newtons.
      - module: lever-lift
        why: Lift a heavy sack with a small pull, and find the rule that makes it work.
      - module: pulley-power
        why: More ropes, less effort. Measure what a block and tackle gains, and what it costs.
      - module: ramp-and-wedge
        why: A slope is a machine too. Compare effort and distance on three slopes.
      - module: well-windlass
        why: Design a machine for a real job, using everything this stage taught you.
  - id: energy-and-power
    title: Energy and power
    summary: Follow energy as it changes form, and measure how fast people and stoves do work.
    modules:
      - module: energy-drop
        why: Your machines moved loads. Now follow the energy as things fall and speed up.
      - module: power-climb
        why: Same work, less time, more power. Measure your own power in watts.
      - module: better-stove
        why: Build a stove that wastes less fuel, and measure how efficient it is.
  - id: vibrate-and-sound
    title: Vibrate and sound
    summary: Make things swing, wave and sing, and measure the rules behind rhythm and sound.
    modules:
      - module: pendulum-clock
        why: Begin with something that repeats. Make a pendulum tick once a second.
      - module: krar-lab
        why: A plucked string vibrates like a fast pendulum. Tune a krar and find what sets the note.
      - module: wave-tank
        why: Watch waves travel, reflect and meet in a tray of water.
      - module: bottle-orchestra
        why: Sound is a wave in air. Tune bottles to a scale and predict their notes.
      - module: speed-of-sound
        why: Measure how fast sound travels in your own schoolyard.
      - module: rift-valley-shake
        why: Waves can shake buildings. Build a tower that survives a Rift Valley earthquake.
  - id: heat-and-temperature
    title: Heat and temperature
    summary: Measure temperature, then control heat to cook, cool and keep things warm.
    modules:
      - module: thermometer
        why: Build the tool first. Make a thermometer and mark its scale yourself.
      - module: expansion-ring
        why: Your thermometer worked because liquids expand. See how solids expand too.
      - module: keep-it-hot
        why: Stop heat escaping. Test which wrapping keeps tea hot longest.
      - module: sun-oven
        why: Trap the Sun's heat and cook with it.
      - module: clay-pot-fridge
        why: Use evaporation to keep food cool without electricity.
  - id: look-back
    title: Look back
    summary: See how everything you built fits together as physics, and how physics changes society.
    modules:
      - module: physics-around-us
        why: Find the physics in everyday objects, and the people who discovered it.
---

The project path. See the comments above; the format is checked by
hasesa_api/content/loader.py and tests/test_content.py.
