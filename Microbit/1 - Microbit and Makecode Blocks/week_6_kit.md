# Intro to micro:bit with MakeCode Blocks
## Week 6: Wire Up Real Lights
Week 6 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb1-6-kit](https://mtg101.github.io/CCC/mb1-6-kit)** ([TV version](https://mtg101.github.io/CCC/mb1-6-kit/tv))

How every class works, and how to ask for help: [the course page](students.md).

No light strips today? Then it's the [Game Arcade](week_6_nokit.md) instead.

### Out of the screen, into the real world
So far everything has happened on the micro:bit itself: its lights, buttons, speaker and sensors. But a micro:bit can also **control other things**. Along its bottom edge are **pins**: your code sends signals out of a pin, and whatever is clipped to that pin does what they say. Lights, buzzers, motors, robots: they all work like this.

Today it's a **strip of colour-changing lights**. Every light on the strip has its own tiny chip, so **one pin** can set the colour of **every light separately**. And it's just three crocodile clips: no glue, no soldering, nothing to build first.

### This week
- **Follow the guide:** [christmas_lights.md](christmas_lights.md). A helper will show you how to clip your strip to the micro:bit.
- **Quick win:** light the whole strip up red (Step 1).
- **Main build:** a rainbow chase that runs round and round the strip (Step 2).
  - **Change it:** make the rainbow faster, slower, or go the other way. Pick your own colours.
- **Then: traffic lights on the strip.** Lights 0, 1 and 2 are your red, amber and green (see below).
- **Then:** more patterns: a twinkling tree, a chase, and buttons or a shake to change between them (Steps 3 and on).
- **Challenge:** a pedestrian crossing: press A, the lights change, and the micro:bit beeps while the green man shows on its screen. Or lights that react to the world: brighter when it's dark, a flash when you clap, or lights controlled by radio from another table!

### Traffic lights on the strip
So far you've set the whole strip at once. Now set **one light at a time**: light 0 is red, light 1 is amber, light 2 is green.

In **on start**, keep **set strip to NeoPixel at pin P0** and **strip set brightness 40**. Then in **forever**, the real UK order:
1. **strip clear** → **strip set pixel color at 0 to red** → **strip show** → **pause 3000 ms** (red)
2. **strip set pixel color at 1 to orange** → **strip show** → **pause 1000 ms** (red and amber together)
3. **strip clear** → **strip set pixel color at 2 to green** → **strip show** → **pause 3000 ms** (green)
4. **strip clear** → **strip set pixel color at 1 to orange** → **strip show** → **pause 1000 ms** (amber)

The **set pixel color** block is in the **Neopixel** drawer, under **more**. Nothing changes until **strip show**!

**Change it:** make the green last longer. In many countries there's no red-and-amber step: try their order. Use lights further along the strip so the lights are spread out.

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug your micro:bit into the laptop with the USB cable.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is on the real micro:bit!
4. Changed your code? Download it again.

---

[← Week 5](week_5.md) · [Week 6](week_6.md) · [All weeks](students.md)
