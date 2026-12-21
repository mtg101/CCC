# Week 2 · micro:bits: Blocks to Python
## More with clips
Four things to try with crocodile clips, in any order. They carry on from the [fruit piano](w2_fruit_piano.md): get that working first, and keep its project open in MakeCode: https://makecode.microbit.org/

### A human chain
One partner holds the orange clipped to **GND**, the other taps the banana, and you **hold hands**. Does it still play? The current goes through both of you! Join up with another pair and try a chain of 4.

### What conducts?
1. Add this to your code: **on pin P1 pressed** → **show icon** (the tick) → **pause** → **clear screen** (**show icon** and **pause** are in **Basic**, and **clear screen** is under its **more**). If your piano already has an **on pin P1 pressed**, put these blocks inside that one.
2. Unclip the banana and the GND orange, but leave the leads on pin 1 and GND.
3. Touch both clips onto the same thing: a spoon, a coin, foil, a plastic ruler, paper, a damp tissue, a leaf. Hold the plastic, not the metal: you conduct too, so touching the metal spoils the test.
4. Guess first, then test, and make a list of what works. A tick means it conducts.

![What conducts? A test object between a crocodile clip on pin 1 and one on GND: if it conducts, the circuit is complete and a tick shows.](../ideas/what_conducts.png)

Then scribble a thick, dark pencil line on paper and touch a clip to each end. Pencil lead is carbon, and it conducts!

### A pressure pad: a doormat alarm
Make a switch of your own, from card and foil: press it (or step on it) and your micro:bit knows.

![A pressure pad from the side: card with foil underneath on top, two spacers at the edges, and foil on card at the bottom. Not pressed, the spacers keep the foils apart; pressed, the foils touch, joining pin 1 to GND, so on pin P1 pressed runs.](../ideas/pressure_pad.png)

1. **Make the pad:** two pieces of card about the size of your hand (a cereal box is fine). Cover one side of each with foil, folding it round an edge and taping it on the back.
2. Tape two thin strips of folded card along opposite edges of one piece, on its foil side: these **spacers** keep the foils apart.
3. Lay the other piece on top, **foil down**, and tape the edges together. The foils mustn't touch until you press.
4. Clip **pin 1** to one foil and **GND** to the other, where the foil folds round the edge.
5. **Code it:** **on pin P1 pressed** → **show icon** (surprised), then **play sound** (in **Music**). Press the middle of the pad. Did it go off? Nothing? Squeeze the two clips together first, to check the code (like the fruit piano's [Nothing plays?](w2_fruit_piano.md#code-it) steps), then check the foils are touching when you press.
6. **With your partner:** add **radio send string** "Someone's here!" to **on pin P1 pressed**, and on your partner's micro:bit, **on radio received** → **show string**. Put the pad under a cushion: when someone sits on it, your partner's micro:bit says so.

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
