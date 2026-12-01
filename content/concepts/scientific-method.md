---
title: The scientific method
summary: How physics finds out what is true by asking nature, not famous books. Questions, hypotheses, predictions and tests, told through Ibn al-Haytham's dark room and Galileo's ramp.
status: ai-draft
public: true
curriculum:
  - { subject: physics, grade: 9, unit: "Physics and Human Society", code: "1.1, 1.4" }
  - { subject: mathematics, grade: 9, unit: "Ratio, proportion and percentage" }
problems:
  - id: testable
    type: mcq
    q: "Which of these is a hypothesis you can test with an experiment?"
    choices: ["Physics is the most beautiful subject", "A heavy ball rolls down a ramp faster than a light ball of the same size", "Galileo was a clever man", "Balls want to reach the ground"]
    answerIndex: 1
    explanation: "A testable hypothesis makes a prediction you can check by measuring. You can roll a heavy and a light ball down the same ramp and time them. The other answers are opinions, or say nothing you could measure."
  - id: authority
    type: mcq
    q: "For almost 2,000 years many teachers repeated Aristotle's claim that a heavy object falls faster than a light one. What did Galileo do that was new?"
    choices: ["He found an older book that disagreed with Aristotle", "He asked the most important teachers at his university", "He measured falling and rolling objects and trusted the results", "He decided that Aristotle must be right because he was famous"]
    answerIndex: 2
    explanation: "Galileo tested the claim with careful experiments and measurements. When the measurements disagreed with the famous book, he believed the measurements. That is the heart of the scientific method: evidence beats authority."
  - id: water-clock-time
    type: numeric
    q: "A water clock lets out 8.0 g of water every second. During one roll of a ball down a ramp, a student collects 36 g of water. How long did the roll take?"
    answer: 4.5
    unit: "s"
    tolerancePct: 2
    explanation: "time = mass of water ÷ flow rate = 36 g ÷ 8.0 g/s = 4.5 s. The water clock turns a time into a mass, and a mass is easy to measure on a scale."
  - id: twice-the-time
    type: numeric
    q: "A ball starts from rest and rolls 0.40 m down a ramp in 2.0 s. Using Galileo's rule (distance grows with time squared), how far does it roll in 4.0 s?"
    answer: 1.6
    unit: "m"
    tolerancePct: 2
    explanation: "Twice the time gives 2² = 4 times the distance. 4 × 0.40 m = 1.6 m."
  - id: odd-numbers
    type: numeric
    q: "A ball starts from rest on a ramp. In the first second it rolls 0.10 m. Using Galileo's odd-number rule, how far does it roll during the third second alone?"
    answer: 0.5
    unit: "m"
    tolerancePct: 2
    explanation: "In equal times the distances go 1 : 3 : 5 : 7 … So the third second covers 5 × 0.10 m = 0.50 m. Check: total after 3 s = 0.10 + 0.30 + 0.50 = 0.90 m = 9 × 0.10 m, and 9 = 3²."
  - id: water-ratio
    type: numeric
    q: "With a water clock, a roll of 0.60 m collects 20 g of water. A longer roll collects 40 g. How long was the longer roll, in metres?"
    answer: 2.4
    unit: "m"
    tolerancePct: 2
    explanation: "Twice the water means twice the time. Twice the time gives four times the distance: 4 × 0.60 m = 2.4 m. You don't even need to know the time in seconds, only the ratio. Galileo worked this way."
  - id: quarter-plank
    type: numeric
    q: "A ball takes 4.0 s to roll the whole length of a plank from rest. How long does it take to roll the first quarter of the plank?"
    answer: 2
    unit: "s"
    tolerancePct: 2
    explanation: "Distance grows with time squared, so time grows with the square root of distance. A quarter of the distance takes √(1/4) = 1/2 of the time: 4.0 s ÷ 2 = 2.0 s. Half the time is spent on the first quarter!"
  - id: lamps
    type: mcq
    q: "Ibn al-Haytham put three lamps outside a dark room with one small hole. Three spots of light appeared on the inside wall. He covered the lamp on the left. What happened, and what did it show?"
    choices: ["All three spots went dim: light spreads out evenly in the room", "The spot on the right went out: light from each lamp travels in a straight line through the hole", "The spot on the left went out: light bends round the hole", "Nothing changed: the spots come from the wall, not the lamps"]
    answerIndex: 1
    explanation: "The left lamp's light goes in a straight line through the hole and lands on the right of the far wall. Covering that lamp removes only that one spot. The spots come from the lamps, through the hole, in straight lines."
  - id: disagree
    type: mcq
    q: "Your careful measurements disagree with what a textbook says. What should a scientist do first?"
    choices: ["Change the numbers so they agree with the book", "Repeat the measurements, check the method, and ask others to try it too", "Throw away the results", "Decide the book must be wrong"]
    answerIndex: 1
    explanation: "First make sure the result is real: repeat it, look for mistakes, and let other people test it. If the evidence still disagrees, the idea must change, even if it is in a famous book. That is how Galileo and Ibn al-Haytham worked."
---
Physics is not a list of facts to remember. It is a way of finding out. Physicists ask nature a question, make a guess, and then **test** the guess with careful measurements. If the measurements disagree with the guess, the guess must change, no matter who made it.

## The steps of the method

1. **Notice** something and ask a question. *Do heavy things fall faster?*
2. Make a **hypothesis**: a guess that could be wrong. *A ball twice as heavy falls twice as fast.*
3. Make a **prediction** from it. *On the same ramp, the heavy ball should reach the bottom in half the time.*
4. **Test** it with a fair experiment. Change one thing, keep the rest the same, repeat, and measure.
5. **Conclude.** Does the evidence agree with the prediction? If not, change the hypothesis and test again.
6. **Share** what you did, so other people can repeat it and check.

A good hypothesis must be **testable**: it must say something you can measure. "Balls want to reach the ground" can't be tested. "A heavy ball reaches the bottom first" can.

## Evidence beats authority

For a very long time, people learned science by reading famous old books. If Aristotle (Greece, 384–322 BC) said it, it was believed. Aristotle taught that a heavy object falls faster than a light one, in proportion to its weight. It sounds sensible: a stone falls faster than a feather.

Two scientists you meet in Hasesa modules did something different. They asked nature instead of the books.

- **Ibn al-Haytham** (about 965–1040) was born in Basra and worked in Cairo. In his **Book of Optics** (written around 1011–1021) he tested ideas about light with experiments in a dark room. He wrote that a person looking for the truth should not simply trust old writers, but should test what they say, and even doubt his own ideas.
- **Galileo Galilei** (1564–1642), in Italy, rolled balls down long ramps and timed them. His results showed that, without air in the way, heavy and light objects speed up in the same way. Aristotle was wrong.

Neither man ignored the old books. They read them carefully, then tested them. That is the big change: in physics, **an experiment that anyone can repeat counts for more than a famous name**.

## Ibn al-Haytham's lamps

Old Greek writers argued about sight. Some said the eye sends out rays that touch what we see. Ibn al-Haytham argued the other way: light comes **from** objects **into** the eye. Bright sunlight hurts your eyes, and you still see a bright patch after you look away. Something must be coming in.

He also tested how light travels. He put several lamps outside a dark room with one small hole. Each lamp made its own spot of light on the wall inside, on the **opposite** side. When he covered one lamp, only its spot went out. A spot, the hole and its lamp were always in one **straight line**. So light travels in straight lines, from the source, through the hole.

## Galileo's ramp

Galileo wanted to know **how** a falling object speeds up. But a ball dropped from a desk lands in less than half a second, and in 1600 there were no stopwatches. So he did two clever things.

1. **Slow it down.** A ball rolling down a gentle slope speeds up in the same way as a falling ball, only more slowly. Galileo used a long wooden beam with a smooth groove, and a hard bronze ball.
2. **Time it with water.** He let water run from a big container through a thin pipe into a cup for as long as the ball was rolling. Then he **weighed** the water. Twice the water meant twice the time.

He repeated each roll many times, and the results agreed closely. He found a simple rule:

$$\text{distance} \propto \text{time}^2$$

The symbol $\propto$ means "is proportional to". Twice the time gives $2^2 = 4$ times the distance. Three times the time gives $3^2 = 9$ times the distance. He found the same rule at every slope he tried, so he argued it is also true for straight-down falling.

## The odd-number rule

Galileo also looked at what happens in each equal piece of time. If the ball rolls 1 unit in the first second, it rolls 3 more in the next second, then 5, then 7. The distances in equal times go up like the **odd numbers**: 1, 3, 5, 7. Add them up: $1$, $1+3=4$, $1+3+5=9$, $1+3+5+7=16$. These are the square numbers, so the two rules agree.

The ball covers more ground every second because it keeps getting faster. Speed that grows steadily is called **acceleration**.

**Worked example.** At a school in Bahir Dar, a ball rolls 15 cm in the first second down a ramp. How far has it gone after 4 s?

- Time is 4 times bigger, so distance is $4^2 = 16$ times bigger.
- Distance $= 16 \times 15 \text{ cm} = 240$ cm $= 2.4$ m.

## Turning water into time

A water clock with a steady flow gives the same mass of water every second. So:

$$\text{time} = \frac{\text{mass of water}}{\text{flow rate}}$$

**Worked example.** Hana fills a cup from her water clock for 10.0 s by a phone stopwatch and collects 85 g. Flow rate $= 85 \div 10.0 = 8.5$ g/s. Later a ball's roll collects 39 g. Time $= 39 \div 8.5 \approx 4.6$ s.

You don't always need seconds. To test Galileo's rule you only need **ratios**: if one roll collects 20 g and another 40 g, the second took twice as long, so it should have gone four times as far.

## Why repeat, and why share?

Every measurement has a small error. A finger on a stopwatch or on a water hole is late by about 0.2 s. Repeat a roll three times and take the mean. If one result is far from the others, check it and try again.

Then share your method. A result only becomes part of physics when other people, in other places, can repeat the experiment and get the same answer. Galileo's rule works in Italy, in Addis Ababa and on the Moon. That is what makes it a **law of physics**.
