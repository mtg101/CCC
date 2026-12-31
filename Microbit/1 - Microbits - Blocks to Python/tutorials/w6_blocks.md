# Week 6 · micro:bits: Blocks to Python
## The treasure hunt in Blocks
**Struggling with Python?** That's fine: make your beacon and detector in **MakeCode**, in **Blocks**, and flip to Python whenever you want to see what you made. The hunt, the measuring and the rules are the same as on [Week 6's page](../week_6.md).

**Decide together, as a pair:** make both your micro:bits in Blocks, or both in Python. A partner who wants Python can flip to **Python** at any time, to read it and change it there.

Open MakeCode: https://makecode.microbit.org/ and start a **New Project** on each laptop. [Download it](../../connecting.md) to your micro:bits the same way as in Weeks 1 to 4. Ask an assistant for your pair's **radio group number** first.

![The beacon's blocks: on start sets the radio group; forever sends a number by radio, shows a radio tower and its waves, then pauses.](../images/week_6/blocks_beacon.png)

### Step 1: your beacon
On one micro:bit:
1. **on start** → **radio set group** (in **Radio**), with your pair's number in place of 7.
2. **forever** → **radio send number 0**, then two **show leds** (in **Basic**): a radio tower (a line up the middle), then the same with waves either side. Then **clear screen** and **pause 200**.

**Did it work?** In the simulator, a second micro:bit appears when you use radio. On your micro:bit, battery pack on: the tower and its waves, about once a second.

<details><summary>The Python MakeCode shows (click to expand)</summary>

```python
def on_forever():
    radio.send_number(0)
    basic.show_leds("""
        . . # . .
        . . # . .
        . . # . .
        . . # . .
        . # # # .
        """)
    basic.show_leds("""
        # . # . #
        # . # . #
        # . # . #
        . . # . .
        . # # # .
        """)
    basic.clear_screen()
    basic.pause(200)
basic.forever(on_forever)

radio.set_group(7)
```
</details>

**Make it your own:** your own two pictures (drawn on paper first). Keep it quick: under about a second in all.

### Step 2: your detector
On your other micro:bit, a detector that shows how strong your beacon's signal is.
1. **on start** → **radio set group**, with your beacon's number.
2. **on radio received receivedNumber** (in **Radio**) → **show number**, with **received packet signal strength** in it (at the bottom of **Radio**).

**Did it work?** Battery packs on both. The number is a minus number: closer to 0 means stronger (about -40 right next to it), and further below means weaker (about -100 far away). Walk away from your beacon and back: does it change?

<details><summary>The Python MakeCode shows (click to expand)</summary>

```python
def on_received_number(receivedNumber):
    basic.show_number(radio.received_packet(RadioPacketProperty.SIGNAL_STRENGTH))
radio.on_received_number(on_received_number)

radio.set_group(7)
```
</details>

### Step 3: measure it
The same as everyone's: follow [Step 3 on the detector page](w6_detector.md#step-3-measure-it), and write down the strength in five places. Then choose your **NEAR** (right next to it) and **FAR** (as far as you're allowed) from your numbers, or the class's.

### Step 4: warmer, colder
**This step is "make it better".** The hunt works with Step 2's number alone: the closer it is to 0, the closer you are. Short of time, or is this step too much? Skip it, and hunt with Step 2's detector.

Turn the strength into a level from 0 (far) to 9 (right here), with a beep that gets higher as you get closer.
1. **Three variables:** **NEAR**, **FAR** and **level**. In **on start**: **set NEAR to** -46 and **set FAR to** -100 (or your own numbers from Step 3).
2. In **on radio received**, in place of the **show number**:
   - **set level to** **map** (in **Math**) the **received packet signal strength** from low **FAR**, high **NEAR**, to low 0, high 9.
   - **set level to** **constrain** **round** level between 0 and 9 (so it never goes past 0 or 9).
   - **show number** level, then **play tone** (in **Music**) at 200 + level × 100 Hz for **1/16 beat**.

![The detector's blocks: on start sets the group, NEAR and FAR; on radio received maps the signal strength to a level from 0 to 9, shows it and plays a tone.](../images/week_6/blocks_detector.png)

**Did it work?** Right next to your beacon it shows 9, and it goes down as you walk away. Did 9 mean "it's right here"? If not, change NEAR and FAR.

<details><summary>The Python MakeCode shows (click to expand)</summary>

```python
def on_received_number(receivedNumber):
    global level
    level = Math.map(radio.received_packet(RadioPacketProperty.SIGNAL_STRENGTH),
        FAR,
        NEAR,
        0,
        9)
    level = Math.constrain(Math.round(level), 0, 9)
    basic.show_number(level)
    music.play_tone(200 + level * 100, music.beat(BeatFraction.SIXTEENTH))
radio.on_received_number(on_received_number)

level = 0
FAR = 0
NEAR = 0
NEAR = -46
FAR = -100
radio.set_group(7)
```

The `= 0` lines are MakeCode setting up each variable first, before **on start** gives it its number. The long **map** line is spread over a few lines: Python knows it isn't finished until its brackets close.
</details>

### The hunt
Back to [Week 6's page](../week_6.md) for teaming up and the hunt: change your detector's group number to the other pair's beacon's. **Team up with another pair who made theirs in Blocks if you can:** a detector made in Blocks may not hear a beacon made in Python, as they send their messages differently. 

**No Blocks pair to team up with?** Nobody has to make anything again. Swap beacons to hide: each pair hides the **other** pair's beacon, and hunts for its **own**. Keep your detector's group number as it is. Something still not working? Ask an assistant: they have a Blocks beacon ready to lend.

### More
- **Signal bars:** swap the **show number** for **plot bar graph of** level **up to** 9 (in **LED**).
- **Found it!** When the level gets to 9, play a tune and show a happy face.
- **A quieter beacon:** **radio set transmit power** 1 (in **Radio** → **... more**) in the beacon's **on start**. The signal's weaker, so you have to get closer.
- The official **[Hot and cold game](https://microbit.org/projects/make-it-code-it/hot-and-cold-game/)** and **[Treasure hunt](https://microbit.org/projects/make-it-code-it/treasure-hunt/)**: other ways to do what you just did, with MakeCode versions on their pages.

Done? Go back to the tab with [Week 6's page](../week_6.md).
