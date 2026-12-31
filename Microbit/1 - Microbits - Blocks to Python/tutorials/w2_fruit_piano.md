# Week 2 · micro:bits: Blocks to Python
## A touch sensor: clips and fingers
Treasure that knows when it's touched: your first sensor for the alarm, a switch with no moving parts. Join **pin 1** to **GND** and the micro:bit knows, whether it's two crocodile clips touching or your own fingers. (At home, it can be a banana.) MakeCode: https://makecode.microbit.org/

![A touch sensor, three ways. One: the metal of the pin 1 clip touching the metal of the GND clip. Two: a finger on each clip, so the current goes through you. Three, to try at home: the pin 1 clip on a banana, which you tap while holding the GND clip.](../ideas/touch_sensor.png)

**You need:** one micro:bit and 2 crocodile leads.

### Step 1: clip to clip
1. Clip one lead onto **pin 1** and the other onto **GND**: the big gold strips along the micro:bit's bottom edge, labelled **0**, **1**, **2**, **3V** and **GND**. Clip onto the gold, not the gaps between. (**GND**, short for ground, is the way back into the micro:bit: every circuit needs a way out and a way back. **3V** is its power, for things like the light strip.) Leave the other two ends loose.
2. Start a **[New Project](https://makecode.microbit.org/)**. From **Input**, drag in **on pin P0 pressed** and change it to **P1**. Put **play tone Middle C** (in **Music**) inside it.
3. Try it in the simulator: click the simulator's **P1** pin. A note?
4. [Download it](../../connecting.md), then touch the metal of the two loose clips together. A note: your first sensor!

#### Nothing plays?
Did you download your latest code? Is one lead on **pin 1** and the other on **GND**, on the gold? Then try a different lead: one might be broken.

### Step 2: you're the wire
1. **Predict first:** hold the metal of the GND clip in one hand, and touch the metal of the pin 1 clip with the other. Will it play?
2. Try it. Then let go of the GND clip and touch pin 1 again. What's different?

**Why does it work? You're part of the circuit!** Your body **conducts** electricity: it lets it flow through. A tiny electric current goes from pin 1 into your finger, up your arm, across your body, down your other arm, into the GND clip and back to the micro:bit. It's far too small to feel. Let go of GND and the circuit is broken, so nothing plays.

### Step 3: who's touching my things?
1. Make it an alarm: in **on pin P1 pressed**, add **show icon** (the angry face, in **Basic**) above the note.
2. [Download it](../../connecting.md). Clip the pin 1 lead onto something metal: a spoon, a key, a pencil tin. Your partner holds the GND clip and tries to "steal" it.
3. **Talk about it:** this alarm only works if the burglar is holding the GND clip. Not much use! The next two sensors fix that.

**That's the touch sensor.** Go back to the tab with [Week 2's page](../week_2.md) for the next one: a real door sensor.

### Change it
- **A human chain:** your partner holds the GND clip, you touch the pin 1 clip, and you hold hands. Does it still play? More like this (what else conducts, a pressure pad, a speaker): [More with clips](w2_more_with_clips.md).
- Play a short tune instead of one note.

### Try at home: fruit
Fruit conducts electricity too, so a banana can be the button. You need a micro:bit, crocodile leads, a banana and two easy peelers (little oranges). Don't eat the fruit afterwards.

1. **A banana button:** squeeze the pin 1 clip open and let it bite the banana's **skin**, near its stalk. The teeth only need to dig into the peel: don't push anything into the fruit. Hold the GND clip in one hand and tap the banana with the other. A note!
2. **A fruit piano:** move the **GND** clip onto an **orange** (pinch up a fold of peel for it to bite), and hold the orange in one hand. Clip a third lead from **pin 2** to the other orange. Add two more notes: **on pin P2 pressed** → **play tone Middle E**, and **on logo pressed** → **play tone Middle G** (the gold logo feels your finger without needing GND).

   ![The fruit piano: crocodile clips from the micro:bit's pin 1 to a banana, pin 2 to an orange, and GND to an orange you hold in one hand](../diagrams/fruit_piano.png)

3. No micro:bit at home? Try it in the simulator: click **P1**, **P2** and the logo. A pin lights up orange while it's touched.

   ![The fruit piano in the simulator: pin 1 lights up orange while it's clicked, then pin 2, then the logo.](../images/week_2/fruit_piano_sim.gif)

4. **A fruit thief alarm:** lay a sheet of kitchen foil on the table, clipped to **GND**, and sit the banana on it, clipped to **pin 1**. The banana joins pin 1 to GND while it sits there. Use **on pin P1 released** to sound the alarm when someone lifts it. Does it work? Try a different fruit, or a damp one.

**Nothing plays?** Go back a step at a time: clip to clip first (Step 1), then your fingers (Step 2), then the fruit. Whichever step stops working is the broken bit. For the fruit, move the clip to a different bit of peel, so its teeth bite in.

---

Done? Go back to the tab with [Week 2's page](../week_2.md) for what's next.
