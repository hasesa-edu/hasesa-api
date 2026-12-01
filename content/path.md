---
# The project path: the suggested order of the open modules, project first.
# Each build brings in the theory it needs, and later builds reuse it. The
# Academy page shows this as its main way in; the textbook units are a lookup.
# Every open module must appear exactly once. `why` is one short sentence a
# student reads: what this build adds to what they already did.
stages:
  - id: launch-and-measure
    title: Launch and measure
    summary: Launch a rocket, then build the tools to measure it, and learn units, precision and density on the way.
    modules:
      - module: bottle-rocket
        why: Start with a launch. To explain why it flies, you need force, motion and careful measurement.
      - module: measuring-masters
        why: Your rocket needed good measurements. Learn units, prefixes and how to measure very small things.
      - module: old-units-new-units
        why: Measure like your grandparents did, then see why the world agreed on the metre and how to convert.
      - module: card-vernier
        why: Make a card tool that reads tenths of a millimetre, and learn to say how sure you are.
      - module: build-a-balance
        why: Build your own scale, make gram masses from water, and learn why mass and weight are different.
      - module: archimedes-crown
        why: Use your balance and water to catch a cheating goldsmith, and discover a law that is 2,000 years old.
  - id: time-and-motion
    title: Time and motion
    summary: Measure time with the Sun, then track, film and race moving things until you can predict their motion.
    modules:
      - module: sun-clock
        why: Measure time with only the Sun and a shadow, and see where our units of time come from.
      - module: measure-the-earth
        why: Use the same noon shadow to measure the whole Earth, as Eratosthenes did.
      - module: taxi-tracker
        why: Log a real minibus ride, and find out why speed, average speed and velocity give different answers.
      - module: motion-lab
        why: Turn your own walks into graphs, and read speed and acceleration from them.
      - module: drop-timer
        why: Slow time down with a phone camera and measure how fast gravity speeds things up.
      - module: galileos-ramp
        why: Re-create Galileo's ramp and water clock, and find his rule for falling by experiment, not by trusting books.
      - module: marble-racer
        why: Test the equations that predict any steady acceleration, on your own marble track.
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
      - module: bicycle-gears
        why: See every simple machine working together in a real bicycle, and choose the right gear for a hill.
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
    summary: See how everything you built fits together as physics, and meet the people who discovered it.
    modules:
      - module: camera-obscura
        why: Rebuild Ibn al-Haytham's dark room, watch the Sun safely, and see how optics grew into photography and astronomy.
      - module: physics-around-us
        why: Find the physics in everyday objects, and the people who discovered it.
---

The project path. See the comments above; the format is checked by
hasesa_api/content/loader.py and tests/test_content.py.
