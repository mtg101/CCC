# Week 5 · micro:bits: Blocks to Python
## Week 5 in Blocks
**Struggling with Python?** That's fine: this page is Week 5 in **MakeCode**, where you can build everything in **Blocks**, and flip to Python whenever you want to see what you made. (Want to go back to real Python later? [Week 5's page](../week_5.md) is still there.)

**First, make it talk.** Do [Week 5's Start here](../week_5.md#start-here-make-it-talk) with your partner or an assistant: four lines, and your micro:bit talks. MakeCode can't do that. Then come back here.

Open MakeCode: https://makecode.microbit.org/ and start a **New Project** for each step. [Download it](../../connecting.md) to your micro:bit the same way as in Weeks 1 to 4.

![This page's story in Blocks: on button A pressed and on button B pressed change the place, and a look block shows where you are and plays a sound.](../images/week_5/blocks_story.png)

### 1. Four sounds at once
**[The Techno:bit tracker](w5_techno.md):** it starts in Blocks, where you find out that blocks can only play one tune at a time. Then the tracker plays a whole band on one micro:bit (it's a web page: no typing).

### 2. The light strip, with your own block
One strip between two, clipped on as in Week 2: **pin 1** to the middle (**green**) wire, **3V** to **red**, **GND** to **white** ([how](../christmas_lights.md#wiring-it-up)).

1. Add the strip's blocks: **Extensions**, search **neopixel**, and add it.
2. In **on start**: **set strip to NeoPixel at pin P1 with 30 leds as RGB** (from **Neopixel**), then **strip set brightness 40** (in **Neopixel** → **... more**).
3. **Make your own block:** **Advanced** → **Functions** → **Make a Function...**. Call it **flash**, and add a **Number** for it to take: call it **colour**. Inside it: **strip show color**, with **colour** dragged in from the function's top, then **pause 200**, **strip clear** and **strip show**.
4. Use it: **on button A pressed** → **call flash** with **red** (the little colour block, in **Neopixel** → **... more**), and **on button B pressed** → **call flash** with **blue**.

![The blocks: on start sets up the strip; function flash with colour shows the colour, pauses, clears; button A calls flash red, button B calls flash blue.](../images/week_5/blocks_flash.png)

**Did it work?** A flashes the strip red, and B blue. Then flip to **Python** at the top: your block is a `def`, and `colour` is the value you hand it.

<details><summary>The Python MakeCode shows (click to expand)</summary>

```python
def on_button_pressed_a():
    flash(neopixel.colors(NeoPixelColors.RED))
input.on_button_pressed(Button.A, on_button_pressed_a)

def flash(colour: number):
    strip.show_color(colour)
    basic.pause(200)
    strip.clear()
    strip.show()

def on_button_pressed_b():
    flash(neopixel.colors(NeoPixelColors.BLUE))
input.on_button_pressed(Button.B, on_button_pressed_b)

strip: neopixel.Strip = None
strip = neopixel.create(DigitalPin.P1, 30, NeoPixelMode.RGB)
strip.set_brightness(40)
```

`colour: number` says that `colour` holds a number (MakeCode's colours are numbers). The `strip: neopixel.Strip = None` line is MakeCode setting up the variable before it's used.
</details>

**Change it:** a third colour on shake. Make it flash twice. Make the pause something you hand it too (a second Number).

### 3. A story you choose
A story on the micro:bit's lights: you start in a cave, and **A** and **B** choose where to go. In the cave, **A** goes outside to a forest, and **B** down a tunnel, where there's gold. From the forest, **A** climbs a tree and gets you home: you win, with all the gold you found. **B** goes back to the cave.

1. **Two variables** (**Variables** → **Make a Variable...**): **place** and **gold**. In **on start**: **set place to** "cave" (a text block from **Text**, under **Advanced**). **gold** starts at 0 on its own.
2. **A function, look:** **Advanced** → **Functions** → **Make a Function...**, called **look**. Inside it, from the top:
   - **show string**, with **place** in it.
   - An **if** (in **Logic**): **if place = "tunnel"**. The **=** that compares is in **Logic** too. Put **place** in its first gap. In its second, a text block (in **Text**, under **Advanced**), with tunnel typed in.
   - Inside the **if**: **change gold by 1**.
   - Under that: **play giggle until done** (in **Music**, near the bottom, under **micro:bit (V2)**).
   - Click the **+** on the **if** to get an **else if**: **else if place = "home"**.
   - Inside the **else if**: **play happy until done** (the same block: click **giggle** to choose).
   - Under that: **show number**, with **gold** in it.

   Nothing for the cave or the forest: **look** only shows their names.
3. **The buttons:** **on button A pressed**: **if place = "cave"**, set place to "forest"; **else if place = "forest"**, set place to "home". Then **call look**. **On button B pressed**: in the cave, set place to "tunnel"; else if it's the forest **or** the tunnel, set place to "cave" (**or** is in **Logic**). Then **call look**.
4. At the end of **on start**: **call look**, so it shows the cave at the beginning.

![The story's blocks: on start sets place and gold, then calls look; look shows the place and plays sounds; A and B change the place, then call look.](../images/week_5/blocks_story.png)

**Did it work?** Press **A**, **A**: forest, then home. Now **B**, **B**, **A**, **A**: the tunnel's gold comes home with you.

<details><summary>The Python MakeCode shows (click to expand)</summary>

```python
def look():
    global gold
    basic.show_string(place)
    if place == "tunnel":
        gold += 1
        music.play(music.builtin_playable_sound_effect(soundExpression.giggle),
            music.PlaybackMode.UNTIL_DONE)
    elif place == "home":
        music.play(music.builtin_playable_sound_effect(soundExpression.happy),
            music.PlaybackMode.UNTIL_DONE)
        basic.show_number(gold)

def on_button_pressed_a():
    global place
    if place == "cave":
        place = "forest"
    elif place == "forest":
        place = "home"
    look()
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global place
    if place == "cave":
        place = "tunnel"
    elif place == "forest" or place == "tunnel":
        place = "cave"
    look()
input.on_button_pressed(Button.B, on_button_pressed_b)

gold = 0
place = ""
place = "cave"
look()
```

`place = ""` is MakeCode setting up the variable first, empty. A long line carries on, pushed in, on the next line: Python knows it isn't finished until its brackets close.
</details>

**Make it your own:** a new place (a river? a castle?), with its own sound. A dragon in the tunnel that takes your gold. A picture for each place (**show icon** or **show leds**) instead of its name.

### More
- **[The light strip guide](../christmas_lights.md)**'s Steps 3 and 4: more patterns (twinkle, candy cane, fill up), then buttons to switch between them, in Blocks.
- The official **[Jukebox](https://microbit.org/projects/make-it-code-it/jukebox/)**, **[Clap lights](https://microbit.org/projects/make-it-code-it/clap-lights/)** and **[Sound meter](https://microbit.org/projects/make-it-code-it/sound-meter/)**: each has a MakeCode version on its page.
- **Ready for a bit more real Python?** Go back to your talking program from [Week 5's Start here](../week_5.md#start-here-make-it-talk), and make it say something new.

Done? Go back to the tab with [Week 5's page](../week_5.md).
