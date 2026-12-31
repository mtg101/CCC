# Weeks 2 and 5, and at home: micro:bit tree lights
Back to [Week 2](week_2.md) · [Week 5](week_5.md) · [the course page](README.md) · MakeCode: https://makecode.microbit.org/

In Weeks 2 and 5 you try this at club, on a light strip connected with crocodile clips. Got a micro:bit as a present? Use it at home to run your own Christmas tree lights (or lights for Hanukkah, Diwali, Kwanzaa, Lunar New Year, the winter solstice, or just your bedroom). You write the patterns, so your lights can do things no shop-bought set can: rainbows, twinkles, chases, and a new mode every time you press a button or shake the micro:bit.

The lights are a **NeoPixel strip** (the chip on each light is a **WS2812** or **SK6812**). Unlike a single LED, every light on the strip has its own tiny chip, so **one pin** can control the colour of **every light separately**. Light 0 is the one nearest the wire, then 1, 2, 3... up to 29 on our 30-light strip.

You can do all of this in the **simulator** first, with no strip at all. MakeCode draws the strip for you.

## Ask a grown-up to read this bit with you
- **Up to 30 lights, powered by the micro:bit:** no mains, no extra power supply. The micro:bit gets its power from its USB cable or battery pack, and the lights get theirs from the micro:bit.
- Clip everything on with the micro:bit **unplugged**. Plug in last.
- **Flashing lights:** some people are affected by fast flashing. Keep flashes slow: no more than 3 whole-strip flashes a second (a **pause** of 300 ms or more), and don't make a strobe (fast flashing on and off).
- Keep the brightness low: **40 or less** (out of 255). It looks great, is kinder on eyes, and is all the power the micro:bit can give.
- LED strips stay cool, but still **switch them off** when you go to bed or leave the house, keep wires off the floor where people (and pets) trip on them, and keep everything away from the water in a real tree's stand.

## What you need
| Item | Notes |
|---|---|
| A **micro:bit V2**, with its USB cable or battery pack | |
| A **NeoPixel light strip** (ours has **30 lights**), with a plug on its input end | The one we use at club is on the [shopping list](BOM.md). |
| A **3-pin JST lead** that plugs onto the strip's plug, with **three wires**: on ours, white (GND), green (DIN) in the middle, and red (5V). Their ends need stripping (the plastic taken off the last 1 cm), for the crocodile clips to grip: at club, they come ready stripped. | Also on the [shopping list](BOM.md). Stripping them at home: a wire stripper for **thin** wire (down to 24 AWG). |
| **3 crocodile clip leads** | |

## Wiring it up
Plug the JST lead onto the strip's plug, on its input end, where its little printed **arrows** point **away** from it. Then three crocodile clips, from the micro:bit's big pins to the lead's three bare wire ends:
- **Pin 1** to the **middle** wire (**green**): **DIN**, data in, where your code talks to the lights. (Not pin 0: the micro:bit's sound comes out of pin 0 too, and would upset the lights.)
- **3V** to the **red** wire, on one side: **5V**, the power. The lights run fine on 3 V, just a little dimmer.
- **GND** to the **white** wire, on the other side: **GND**. This is the one people forget.

Your lead's colours different? Go by the labels printed on the strip (5V, DIN, GND), and follow each wire.

![Wiring diagram: a JST lead plugged onto the strip's input plug, and crocodile clips from micro:bit pin 1 to its green wire (DIN), from 3V to the red wire (5V), and from GND to the white wire (GND).](diagrams/xmas_microbit_power.png)

If the micro:bit keeps restarting, or acts strangely when the lights come on, the lights want more power than it can give: turn the brightness down.

## Step 1: Light it up
1. In MakeCode, click **Extensions** (under the blocks list, or in the ⚙ menu) and search **neopixel**. Add it. A new **Neopixel** drawer appears. An extension like this is a **driver**: code someone else wrote that knows how to talk to one kind of part (here, the tiny chip on each light), so your blocks only have to say which colours.
2. Build this in **on start**, in this order:
   - **set strip to NeoPixel at pin P1 with 30 leds as RGB (GRB format)** (the number of lights on your strip). **This one comes first:** it makes `strip`, the name every other strip block uses. Without it, the other blocks show errors ("no strip variable").
   - **strip set brightness 40** (in **Neopixel** → **... more**)
   - **strip show color red**
3. Look at the simulator: you should see a red strip. [Download it](../connecting.md). Red lights? You've done the hard bit!

If the colours come out wrong (red shows as green), your strip uses a different colour order. Try the other formats in the dropdown.

**Only red, or only some lights?** A crocodile clip isn't gripping well: clip each one on again, firmly, onto the gold strip (through its hole, if you can). Red is the easiest colour to light, so it's the one left when a clip loses some.

## Step 2: Rainbow chase
Keep the **set strip** and **set brightness** blocks, and swap **show color** for **strip show rainbow from 1 to 360**. Then:
- **forever** → **strip rotate pixels by 1** → **strip show** → **pause 100 ms**

Each time round the loop, every colour moves one light along, and the last one wraps back to the start.

![The rainbow chase on our wiring diagram: crocodile clips from pin 1 to the JST lead's middle wire (green), 3V to the red wire and GND to the white wire, and a rainbow moving along the strip's lights.](diagrams/xmas_rainbow.gif)

**Change it:** make it faster or slower. Rotate by -1 to go the other way. What does **show rainbow from 1 to 120** look like?

## Step 3: More patterns to try
**Twinkle:** green tree, white sparkles.
- Make a variable called `spot` first, in **Variables**.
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
- **on start**: set up the strip as before.
- **forever** → **for index from 0 to (strip length - 1)** → **strip set pixel color at** index **to gold** (use **red green blue** with 255, 180, 0) → **strip show** → **pause 80 ms**. After the loop: **pause 1000** → **strip clear** → **strip show**.

**Change it:** pick your own colours with the **red green blue** block, or use **hue saturation luminosity** for smooth colour changes. Make the twinkle pick a random colour each time. Can you make three-colour stripes?

## Step 4: Buttons and shake
Make one program with all your patterns, and switch between them:

- **on start**: set up the strip, **set** `mode` **to 0**
- **on button A pressed**: **change** `mode` **by 1**. **If** `mode` > 2, **set** `mode` **to 0**. **Show number** `mode` (so you know which one you're on).
- **on button B pressed**: switch the brightness between 10 and 40. (Hint: **if** brightness is 40 set it to 10, **else** set it to 40. You'll need a variable.)
- **on shake**: a sparkle burst. Set 3 random lights to white, **strip show**, **pause 300**, then put your pattern back.
- **forever**:
  - **if** `mode` = 0 → do one step of the rainbow chase
  - **else if** `mode` = 1 → do one step of the twinkle
  - **else** → **strip show color red** (a calm mode for bedtime)

"One step" is important: each time round **forever**, do just one move of the pattern, not the whole thing. Then your buttons still work straight away.

## Step 5: Flip it to Python
*In class, this one's for Week 3: save it till then.*

Click **Python** at the top of MakeCode. Here's the rainbow chase:

```python
strip = neopixel.create(DigitalPin.P1, 30, NeoPixelMode.RGB)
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
strip = neopixel.create(DigitalPin.P1, 30, NeoPixelMode.RGB)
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

np = neopixel.NeoPixel(pin1, 30)

while True:
    spot = random.randint(0, len(np) - 1)
    np[spot] = (40, 40, 40)    # white
    np.show()
    sleep(100)
    np[spot] = (0, 30, 0)      # dim green
    np.show()
```

(Brightness is done by keeping the numbers small: **40 or less** out of 255.)

## Sound and lights
The micro:bit sends its sound out of pin 0 as well as its speaker. That's why the strip's on pin 1: music and lights work together. (Moved the strip to pin 0? Then add **set audio pin enabled false** in **on start**, or the lights go crazy when music plays.)

## Not working?
- Nothing lights at all: is **pin 1** on the **green** (middle) wire, **3V** on **red** and **GND** on **white**? Is each clip biting the bare metal end of its wire? Is the brightness more than 0?
- Only the first light works, or random flickering: check the GND clip again, or try a different lead.
- Wrong colours: try a different format in the **set strip** block (RGB (GRB format), RGB (RGB format), RGB+W).
- The micro:bit shows a sad face and **989**: the code used `strip` before it was set up. Put **set strip to NeoPixel...** at the very top of **on start**, above every other strip block, and don't make a second **set strip** anywhere else.
- Works in the simulator but not for real: did you actually **download** it? And does **set strip** say how many lights your strip really has (**30** for ours)?

## Stretch ideas
- **Automatic at dusk:** use the **light level** sensor (Week 1) to turn the lights on when the room gets dark, and off in the morning.
- **Sleep timer:** after 2 hours, the lights turn themselves off. (Hint: **running time (ms)**.)
- **Remote control:** a second micro:bit sends radio messages to change mode from across the room (Week 2).
- **Music lights:** the lights pulse with the **sound level** from the microphone. Play some music and watch.
- **Snow falling:** hang the strip straight down and make white dots drop from top to bottom.
- **Countdown:** one more light comes on each time you press A, for the last 8 days before your celebration.
- **Other celebrations:** an 8-candle **menorah** for Hanukkah (A adds one candle each night, and the micro:bit's own screen can be the shamash), 7 lights in red, black and green for a Kwanzaa **kinara**, rows of warm flickering diyas for Diwali, or red and gold for Lunar New Year.
- **Show your family!** Switch them on for them, and teach them to change a colour.
