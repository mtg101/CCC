# Week 2 · micro:bits: Blocks to Python
## A fruit piano
Fruit conducts electricity (lets it flow through), so it can be a button! Make a piano that plays a note when you tap a piece of fruit. You need a micro:bit, a banana, two oranges (easy peelers) and three crocodile leads. Start a **New Project** in MakeCode: https://makecode.microbit.org/

![The fruit piano: crocodile clips from the micro:bit's pin 1 to a banana, pin 2 to an orange, and GND to an orange you hold in one hand](../diagrams/fruit_piano.png)

### Clip it on
**Clipping onto fruit:** clip one end of the lead onto one of the micro:bit's big pins: the gold strips along its bottom edge, labelled **0**, **1**, **2**, **3V** and **GND**. At the other end, squeeze the clip open and let it bite the fruit's **skin**: a fold of orange peel you've pinched up, or the banana's peel near its stalk. The teeth only need to dig into the skin. Don't push anything into the fruit. If a clip keeps slipping off, try a different spot.

1. Clip a crocodile lead from **GND** to an **orange**, and hold the orange in one hand.
2. Clip a lead from **pin 1** to the **banana**, and one from **pin 2** to the other orange.

### Code it
**on pin P1 pressed** and **on logo pressed** are in **Input**, and **play tone** is in **Music**.
- **on pin P1 pressed** → **play tone Middle C**
- **on pin P2 pressed** → **play tone Middle E**
- And for a third note: **on logo pressed** → **play tone Middle G**

Try it in the simulator first: click the simulator's **P1** and **P2** pins, and its logo, to hear each note. A pin lights up orange while it's touched.

![The fruit piano in the simulator: pin 1 lights up orange while it's clicked, then pin 2, then the logo.](../images/week_2/fruit_piano_sim.gif)

Then [download it](../../connecting.md), hold the GND orange and tap the banana or the other orange. Music!

**Nothing plays?** Are you holding the GND orange? Did you download your latest code? Then find the broken bit, one step at a time, starting with no fruit at all:
1. **Clip to clip:** touch the metal of the GND clip onto the metal of the pin 1 clip. A note should play. Nothing? Check that lead is on **GND** and the other is on **pin 1** (the gold strips, not the gaps between them), then try a different lead: one might be broken.
2. **Orange on GND:** clip the GND lead back onto the orange and hold the orange in one hand. With your other hand, touch the metal of the pin 1 clip. A note? The orange works. Nothing? Move the GND clip to a different bit of peel, so its teeth bite in.
3. **Banana on pin 1:** clip the pin 1 lead back onto the banana, keep holding the orange, and tap the banana. Nothing? Move that clip to a different bit of peel.
4. Do the same for pin 2 and the other orange.

Whichever step stops working is the broken bit.

### Why does it work? You're part of the circuit!
A tiny electric current goes from the pin into the banana, through your finger, up your arm, across your body, down your other arm, into the GND orange and back to the micro:bit. It's far too small to feel. Let go of the GND orange and the circuit is broken, so nothing plays. (The gold logo is different: it feels your finger without needing GND.)

### Change it
- **Fruit or fingers?** Take the fruit out: hold the metal of the GND clip in one hand, and touch the metal of the pin 1 clip with the other. Does it still play? Which works better, fruit or fingers? Why might that be?
- Play a short tune instead of one note.
- Make each fruit show a picture too.
- More things to try with the clips (a human chain, what else conducts, a speaker): [More with clips](w2_more_with_clips.md).

---

Done? Go back to the tab with [Week 2's page](../week_2.md) for what's next.
