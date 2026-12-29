# Week 2 · micro:bits: Blocks to Python
## A door sensor, and a pressure pad you make
A box that knows when it's been opened, with a real burglar alarm's door sensor on crocodile clips. Then a sensor you make yourself, from card and kitchen foil: a pressure pad, which knows when it's been pressed or stepped on. Later, either one sets off your [remote alarm](w2_remote_alarm.md). MakeCode: https://makecode.microbit.org/

![A door alarm: a door sensor on a box, its magnet on the lid, clipped to pin 2 and GND of one micro:bit. When the lid opens, the magnet moves away, the micro:bit sends a message by radio, and the partner's micro:bit plays a siren.](../ideas/door_alarm.png)

**You need:** the micro:bit with your touch sensor on it and its 2 crocodile leads, a **door sensor** (two white plastic blocks: the **sensor**, with two wires, and its **magnet**), a small box with a lid, and for Step 3 a piece of card (about the size of two hands), kitchen foil and masking tape.

**How it works:** inside the sensor is a tiny switch. When the magnet's close, it pulls the switch shut, and that joins its two wires, just like touching your two clips together joined pin 1 to GND. Move the magnet away (open the door) and the switch springs open. Real burglar alarms use exactly these, on doors and windows.

### Step 1: clip it on
1. Move your pin 1 lead along to **pin 2**. The GND lead stays where it is. (Pin 2, so pin 1 stays free: for a second sensor later, and for the light strip on your other micro:bit.)
2. Clip the loose end of one lead to one of the sensor's wires, and the other lead to the other wire, on the bare metal at their ends. Either way round works.

![Wiring diagram: a crocodile clip from pin 2 (the middle big pin) to the bare end of one of the door sensor's two white wires, and one from GND (the big pin on the right) to the other wire's bare end, either way round. The magnet, which has no wires, lies beside the sensor, lined up with it: the door's shut.](../diagrams/door_sensor.png)

### Step 2: test it
1. Carry on in your touch sensor's project. From **Input**, drag in **on pin P0 pressed** and change it to **P2**. Put **show icon** (the tick) inside it.
2. Drag in another **on pin P0 pressed**, change it to **P2**, and click **pressed** to change it to **released**. Put **show icon** (the cross) inside it.
3. **Predict first:** bring the magnet right up to the sensor, lined up side by side. Which picture will show? Then pull the magnet away. Which one now?
4. [Download it](#download-it-to-your-microbit) and try it. **Did it work?** A tick when the magnet's close, a cross when it moves away. Nothing happens? Touch the two clips together, then pull them apart: a tick and a cross means the code's fine, so look at the magnet (close enough? lined up with the sensor?) and the clips.

**That's the real one.** Now make your own.

### Step 3: make your own from foil
What's inside that white block? A switch: two bits of metal that touch. You can make one. Yours is a **pressure pad**: press it, or step on it, and its two foils touch.

![A pressure pad made of foil, from the side: card folded in half, with foil inside each half, one foil clipped to pin 2 and the other to GND. Not pressed, the fold holds the foils apart, and the micro:bit shows a cross. Pressed, the two foils touch, and it shows a tick.](../ideas/foil_sensor.png)

1. **Fold it:** fold a piece of card in half, like a birthday card (a cereal box or a delivery box is fine). Let go: it springs open a little.
2. **Foil inside:** tear off two pieces of kitchen foil and fold each one over three or four times: thin foil tears in a crocodile clip, and folded foil doesn't. Tape one inside each half of the card, so they face each other, with an end of each sticking out of the side for a clip: one out of the left, one out of the right, so the clips can't touch each other. Keep the tape to the edges: tape doesn't conduct.
3. **Swap the sensor:** unclip the real door sensor. Clip the **pin 2** lead onto one foil's end and the **GND** lead onto the other's.
4. **Predict first:** it's the same code. Press the pad shut. Which picture will show? Then let go.
5. Try it. **Did it work?** A tick while it's pressed, a cross when you let go.
   - **A tick all the time?** The foils are touching already: bend the fold open wider, or tape a little roll of card inside, next to the fold, as a spring.
   - **Never a tick?** Pinch the two foils together with your fingers. A tick now means they don't meet when you press: move one, or make it bigger. Still nothing: is there tape where they touch?

**It's the other way round!** The door sensor's circuit is joined while all's well, and **breaks** when someone opens the box. Your pad's circuit is broken while all's well, and **joins** when someone steps on it. So the door sensor's alarm goes in **on pin P2 released**, and the pad's in **on pin P2 pressed**. Real alarms use both kinds.

**Talk about it:** where would you hide your pad? Why do real alarms hide the door sensor's switch inside a plastic block, and use a magnet to work it?

**That's both sensors.** Go back to the tab with [Week 2's page](../week_2.md) for the next one: the alarm.

### Change it
- **Other ways to make an alarm:** both sensors work the other way round too. How many alarms can you think of? Some to start you off:
  - **When a magnet arrives** (the door sensor, with **on pin P2 pressed**): tape the magnet under a toy car, and the alarm goes off when it parks on the sensor.
  - **When foils come apart** (**on pin P2 released**): put your pad under the treasure, so its weight holds it shut. Lift the treasure, the pad springs open, and the alarm goes off. Or tape one foil to a lid and one to the box, so they touch until it opens: a door sensor you made.
  - **A tripwire:** a strip of paper between the pad's foils, with a thread tied to it across the doorway. Walk into the thread, the paper pulls out, and the foils touch.
- **Hack it:** can your partner get to the treasure **without** setting it off? Step over the pad? Hold a second magnet against the door sensor while the lid opens? How could you stop them? The [Python Hackers course](../../2%20-%20Microbits%20-%20Python%20Hackers/README.md) builds a burglar alarm and breaks into it, with permission.
- Count how many times the box has been opened: a variable that goes up by 1 each time, shown when you press **A**.
- A pad or a foil switch for something else: a chair, a drawer, a pencil case, a book that knows when it's opened.

### Download it to your micro:bit
Click **Download**. Paired before? It goes straight on. If not, follow MakeCode's steps: [Connecting your micro:bit](../../connecting.md).

---

Done? Go back to the tab with [Week 2's page](../week_2.md) for the next one.
