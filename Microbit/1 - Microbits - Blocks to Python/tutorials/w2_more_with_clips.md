# Week 2 · micro:bits: Blocks to Python
## More with clips
Three things to try with crocodile clips, in any order. They carry on from the [fruit piano](w2_fruit_piano.md): get that working first, and keep its project open in MakeCode: https://makecode.microbit.org/

### A human chain
One partner holds the orange clipped to **GND**, the other taps the banana, and you **hold hands**. Does it still play? The current goes through both of you! Join up with another pair and try a chain of 4.

### What conducts?
1. Add this to your code: **on pin P1 pressed** → **show icon** (the tick) → **pause** → **clear screen** (**show icon** and **pause** are in **Basic**, and **clear screen** is under its **more**). If your piano already has an **on pin P1 pressed**, put these blocks inside that one.
2. Unclip the banana and the GND orange, but leave the leads on pin 1 and GND.
3. Touch both clips onto the same thing: a spoon, a coin, foil, a plastic ruler, paper, a damp tissue, a leaf. Hold the plastic, not the metal: you conduct too, so touching the metal spoils the test.
4. Guess first, then test, and make a list of what works. A tick means it conducts.

![What conducts? A test object between a crocodile clip on pin 1 and one on GND: if it conducts, the circuit is complete and a tick shows.](../ideas/what_conducts.png)

Then scribble a thick, dark pencil line on paper and touch a clip to each end. Pencil lead is carbon, and it conducts!

### A speaker or headphones on crocodile clips
The micro:bit sends its sound out of **pin 0** as well as its own little speaker. So you can clip on something louder, or quieter! An assistant has a **big speaker** you can try, and there are **headphones** to borrow if you'd like. You don't have to: the micro:bit's own speaker is fine, and making noise is fine too.

![A headphone plug lying flat: the cable, then the long metal part nearest it (clip GND here), black rings splitting the metal into parts, and the tip at the end (clip pin 0 here).](../ideas/headphone_plug.png)

1. **Got the light strip on?** It can stay: it's on pin 1, and the sound comes out of pin 0.
2. Look at the metal plug on the end of the speaker's or headphones' cable: thin black rings split it into parts. Clip a crocodile lead from **pin 0** to the **tip**, and one from **GND** to the long metal part nearest the cable.
3. Play a tune, or tap your fruit piano. **Headphones: hold them away from your ears first**, as it can be loud. Only hearing it in one ear is normal.
4. Can't hear anything, or it's very quiet? Move the **GND** lead to the next metal part along, towards the tip (headphones with a microphone are wired differently).

**Change it:** add **set built-in speaker OFF** (in **Music**) to **on start**, so the sound only comes out of the crocodile clips.

---

Done? Go back to the tab with [Week 2's page](../week_2.md) for what's next.
