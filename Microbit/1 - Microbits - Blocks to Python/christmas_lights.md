# Weeks 3 and 6, and at home: micro:bit tree lights
Back to [Week 3](week_3.md) · [Week 6](week_6.md) · [the student page](students.md) · MakeCode: https://makecode.microbit.org/

In Weeks 3 and 6 you try this at club, on a short piece of strip connected with crocodile clips. Got a micro:bit as a present? Use it at home to run your own Christmas tree lights (or lights for Hanukkah, Diwali, Kwanzaa, Lunar New Year, the winter solstice, or just your bedroom). You write the patterns, so your lights can do things no shop-bought set can: rainbows, twinkles, chases, and a new mode every time you press a button or shake the micro:bit.

The lights are a **NeoPixel strip** (the chip on each light is called a **WS2812**). Unlike a single LED, every light on the strip has its own tiny chip, so **one pin** can control the colour of **every light separately**. Light 0 is the one nearest the wire, then 1, 2, 3...

You can do all of this in the **simulator** first, with no strip at all. MakeCode draws the strip for you.

## Ask a grown-up to read this bit with you
A short piece of strip can run from the micro:bit itself. A longer strip needs its own power supply, so do the wiring together.

- **Never plug the strip into the mains directly.** Only use a **5 V** USB plug or USB power bank. Not 9 V, not 12 V.
- **Never connect a 5 V supply to the micro:bit**, or the 5 V wire of a strip that has its own power. The micro:bit runs on 3 V and 5 V will break it. The micro:bit gets its own power from its USB cable or battery pack.
- Do all the wiring with the power **unplugged**. Plug in last.
- LED strips stay cool, but still **switch them off** when you go to bed or leave the house, keep wires off the floor where people (and pets) trip on them, and keep everything away from the water in a real tree's stand.
- **Flashing lights:** some people are affected by fast flashing. Keep whole-strip flashes slower than about 3 a second (a **pause** of 300 ms or more), and warn people before you show off a strobe mode.
- Keep the brightness low (we use 40 out of 255). It looks great, is kinder on eyes, and uses far less power.

## What you need
| Item | Notes |
|---|---|
| A micro:bit + USB cable or battery pack | V1 or V2 both work. See [V1 or V2?](#v1-or-v2-and-long-strips) |
| A **WS2812B / NeoPixel strip**, **5 V** | 30 to 60 lights is a good size for a small tree. Strips that come with a USB plug for power are the easiest. Make sure it says **5 V** and **WS2812** (or WS2812B / NeoPixel / ZIP LEDs). 12 V strips won't work. |
| A **5 V** power supply, for more than about 10 lights | A USB phone charger (2 A or more) or a USB power bank. A short piece (up to about 10 lights) can run from the micro:bit instead. |
| 3 crocodile clip leads, or an **edge-connector breakout** | Croc clips are fine to start. A breakout board is neater for something that stays up for weeks. |
| Optional: a 330 Ω resistor | In the data wire, it protects the first light. Many strips work without one. |

Kitronik and The Pi Hut sell strips and breakouts made for the micro:bit (links on the [student page](students.md#want-to-keep-going-at-home)). Tiny boards like a Kitronik **ZIP Stick** (5 lights) are made to run straight off the micro:bit with no extra power: a great way to try the code before you buy a long strip.

## Wiring it up
A strip has three wires or pads: **5V** (or +, VCC: power), **DIN** (or DI, Data In: where your code talks to the lights) and **GND** (or −). **Read the labels printed on the strip**, not the wire colours, because colours change between makers.

- **DIN always goes to micro:bit pin 0.**
- **The strip's GND always goes to the micro:bit's GND**, so they share a "ground". This is the step people forget.
- The strip has little **arrows** printed on it. Connect to the end where the arrows point **away** from you (the **DIN** end). If you wire the wrong end, nothing lights.

Where the power comes from depends on how many lights you have.

### A short piece (up to about 10 lights): power from the micro:bit
The easiest and safest way, and what we do at club. The micro:bit's **3V** pin powers the lights, so there's no extra power supply. The lights run fine on 3 V, just a little dimmer. Keep the **brightness at 40 or less**, and use a **micro:bit V2** (a V1 gives less power: keep to about 5 lights).

![Wiring diagram: crocodile clips from micro:bit pin 0 to the strip's DIN, from 3V to the strip's 5V, and from GND to the strip's GND.](diagrams/xmas_microbit_power.png)

**At club**, your piece has **8 lights** and a cable with coloured pins: **pin 0** to **yellow** (that's DIN), **3V** to **red** (5V), **GND** to **black** (GND). The white one isn't used.

If the micro:bit keeps restarting, or acts strangely when the lights come on, the lights want more power than it can give: fewer lights, lower brightness, or a 5 V supply.

### A strip with a USB plug
The 5 V and GND are already sorted by the plug: you only need two croc clips, **DIN → pin 0** and the strip's **GND → micro:bit GND**.

![Wiring diagram: a strip with its own USB plug. Crocodile clips from micro:bit pin 0 to the strip's DIN and from GND to the strip's GND.](diagrams/xmas_usb_strip.png)

### A strip with its own 5 V supply
The supply's **5 V** goes to the strip's 5V, and **only** the strip. Its **GND** goes to the strip's GND, which is also clipped to the micro:bit's GND.

![Wiring diagram: crocodile clips from micro:bit pin 0 to the strip's DIN and from GND to the strip's GND. A 5 V supply's 5V and GND go to the strip's 5V and GND.](diagrams/xmas_own_power.png)

## Step 1: Light it up
1. In MakeCode, click **Extensions** (under the blocks list, or in the ⚙ menu) and search **neopixel**. Add it. A new **Neopixel** drawer appears.
2. Build this in **on start**:
   - **set strip to NeoPixel at pin P0 with 30 leds as RGB (GRB format)** (change 30 to how many lights your strip has)
   - **strip set brightness 40**
   - **strip show color red**
3. Look at the simulator: you should see a red strip. Download it. Red lights? You've done the hard bit!

If the colours come out wrong (red shows as green), your strip uses a different colour order. Try the other formats in the dropdown.

## Step 2: Rainbow chase
Keep the **set strip** and **set brightness** blocks, and swap **show color** for **strip show rainbow from 1 to 360**. Then:
- **forever** → **strip rotate pixels by 1** → **strip show** → **pause 100 ms**

Each time round the loop, every colour moves one light along, and the last one wraps back to the start.

**Change it:** make it faster or slower. Rotate by -1 to go the other way. What does **show rainbow from 1 to 120** look like?

## Step 3: More patterns to try
**Twinkle:** green tree, white sparkles.
- **on start**: set up the strip as before, then **strip show color green**
- **forever**:
  - **set** `spot` **to pick random 0 to (strip length - 1)**
  - **strip set pixel color at** `spot` **to white** → **strip show** → **pause 100 ms**
  - **strip set pixel color at** `spot` **to green** → **strip show**

**Candy cane:** red and white stripes that march along.
- **on start**: set up the strip, then **for index from 0 to (strip length - 1)**:
  - **if** (**remainder of** index ÷ 2) = 0 → **strip set pixel color at** index **to red**
  - **else** → **strip set pixel color at** index **to white**
- **forever** → **strip rotate pixels by 1** → **strip show** → **pause 300 ms**

**Fill up:** lights come on one at a time, then all go off and it starts again.
- **forever** → **for index from 0 to (strip length - 1)** → **strip set pixel color at** index **to gold** (use **red green blue** with 255, 180, 0) → **strip show** → **pause 80 ms**. After the loop: **pause 1000** → **strip clear** → **strip show**.

**Change it:** pick your own colours with the **red green blue** block, or use **hue saturation luminosity** for smooth colour changes. Make the twinkle pick a random colour each time. Can you make three-colour stripes?

## Step 4: Buttons and shake
Make one program with all your patterns, and switch between them:

- **on start**: set up the strip, **set** `mode` **to 0**
- **on button A pressed**: **change** `mode` **by 1**. **If** `mode` > 2, **set** `mode` **to 0**. **Show number** `mode` (so you know which one you're on).
- **on button B pressed**: switch the brightness between 10 and 40. (Hint: **if** brightness is 40 set it to 10, **else** set it to 40. You'll need a variable.)
- **on shake**: a sparkle burst. Set 10 random lights to white, **strip show**, **pause 300**, then put your pattern back.
- **forever**:
  - **if** `mode` = 0 → do one step of the rainbow chase
  - **else if** `mode` = 1 → do one step of the twinkle
  - **else** → **strip show color red** (a calm mode for bedtime)

"One step" is important: each time round **forever**, do just one move of the pattern, not the whole thing. Then your buttons still work straight away.

## Step 5: Flip it to Python
Click **Python** at the top of MakeCode. Here's the rainbow chase:

```python
strip = neopixel.create(DigitalPin.P0, 30, NeoPixelMode.RGB)
strip.set_brightness(40)
strip.show_rainbow(1, 360)

def on_forever():
    strip.rotate(1)
    strip.show()
    basic.pause(100)
basic.forever(on_forever)
```

And the twinkle, typed straight into Python:

```python
strip = neopixel.create(DigitalPin.P0, 30, NeoPixelMode.RGB)
strip.set_brightness(40)
strip.show_color(neopixel.colors(NeoPixelColors.GREEN))

def on_forever():
    spot = randint(0, strip.length() - 1)
    strip.set_pixel_color(spot, neopixel.colors(NeoPixelColors.WHITE))
    strip.show()
    basic.pause(100)
    strip.set_pixel_color(spot, neopixel.colors(NeoPixelColors.GREEN))
    strip.show()
basic.forever(on_forever)
```

Flip back to **Blocks**: same program! Change a number in the Python, flip back, and see the block change too.

**Real MicroPython:** the official editor at https://python.microbit.org/ has NeoPixels built in, no extension needed. Each light is a list item holding (red, green, blue), each 0 to 255:

```python
from microbit import *
import neopixel
import random

np = neopixel.NeoPixel(pin0, 30)

while True:
    spot = random.randint(0, len(np) - 1)
    np[spot] = (60, 60, 60)    # white
    np.show()
    sleep(100)
    np[spot] = (0, 30, 0)      # dim green
    np.show()
```

(Brightness is done by keeping the numbers small: 60 out of 255 is plenty.)

## V1 or V2, and long strips
- **Both work.** With a 5 V supply, the micro:bit only sends the data, so a long strip doesn't drain it.
- **Powered from the micro:bit's 3V pin:** a V2 can give enough power for about 10 lights at brightness 40, a V1 only about 5. That's fine on USB or the battery pack, but batteries run down faster.
- **Memory:** your program keeps 3 numbers (red, green, blue) for every light. A V1 has much less memory than a V2, so on a V1 keep strips to about **150 lights** or fewer, especially in MicroPython, which needs more memory for itself. A V2 happily runs several hundred.
- **Speed:** the more lights, the longer each **strip show** takes, so patterns on very long strips go slower. Shorten your **pause** to make up for it.
- **Power:** each light can use up to 60 mA at full white. 60 lights at full brightness could need over 3 A, more than most USB plugs give. At brightness 40 it's a small fraction of that. If the far end of a long strip looks orange or dim, turn the brightness down.
- **V2 and sound:** a V2 also sends sound out of pin 0. If you add music and the lights go crazy, add **set audio pin enabled false** in **on start**, or move the strip to pin 1 or 2.

## Not working?
- Nothing lights at all: is the croc clip on the **DIN** end (arrows pointing away)? Is the micro:bit **GND** joined to the strip **GND**? Is the power plugged in (or, for a short piece, is the micro:bit's **3V** clipped to the strip's 5V)?
- Only the first light works, or random flickering: check the GND connection again, then try a 330 Ω resistor between pin 0 and DIN, and keep the data wire short.
- Wrong colours: try a different format in the **set strip** block (RGB (GRB format), RGB (RGB format), RGB+W).
- Works in the simulator but not for real: did you actually **download** it? And is the number of lights in **set strip** the same as on your strip?

## Stretch ideas
- **Automatic at dusk:** use the **light level** sensor (Week 1) to turn the lights on when the room gets dark, and off in the morning.
- **Sleep timer:** after 2 hours, the lights turn themselves off. (Hint: **running time (ms)**.)
- **Remote control:** a second micro:bit sends radio messages to change mode from across the room (Week 3).
- **Music lights** (V2): the lights pulse with the **sound level** from the microphone. Play some music and watch.
- **Snow falling:** hang the strip in a vertical line and make white dots drop from top to bottom.
- **Advent lights:** one more light comes on each time you press A, one per day of December.
- **Other celebrations:** a 9-light **menorah** for Hanukkah (the middle light, the shamash, is always on, and A adds one candle each night), 7 lights in red, black and green for a Kwanzaa **kinara**, rows of warm flickering diyas for Diwali, or red and gold for Lunar New Year.
- **Show us!** Bring a photo or video to club. We'd love to see it.
