# Week 2 · micro:bits: Blocks to Python
## A door alarm
A real alarm's door sensor, on crocodile clips: open the box it's guarding, and your partner's micro:bit sounds the alarm. MakeCode: https://makecode.microbit.org/

![A door alarm: a door sensor on a box, its magnet on the lid, clipped to pin 2 and GND of one micro:bit. When the lid opens, the magnet moves away, the micro:bit sends OPEN by radio, and the partner's micro:bit plays a siren.](../ideas/door_alarm.png)

**You need:** a **door sensor** (two white plastic blocks: the **sensor**, with two wires, and its **magnet**), 2 crocodile leads, and your partner, on the same radio group.

**How it works:** inside the sensor is a tiny switch. When the magnet's close, it pulls the switch shut, and that joins its two wires, just like tapping the fruit joined pin 1 to GND. Move the magnet away (open the door) and the switch springs open. Real burglar alarms use exactly these, on doors and windows.

### Step 1: clip it on
1. Use **pin 2**, so the light strip can stay on pin 1. Got fruit on pin 2? Unclip it first.
2. Clip one of the sensor's wires to **pin 2** and the other to **GND**, on the bare metal at their ends. Either way round works.

![Wiring diagram: a crocodile clip from pin 2 (the middle big pin) to the bare end of one of the door sensor's two white wires, and one from GND (the big pin on the right) to the other wire's bare end, either way round. The magnet, which has no wires, lies beside the sensor, lined up with it: the door's shut.](../diagrams/door_sensor.png)

### Step 2: test it
1. Start a **[New Project](https://makecode.microbit.org/)**. From **Input**, drag in **on pin P0 pressed** and change it to **P2**. Put **show icon** (the tick) inside it.
2. Drag in another **on pin P0 pressed**, change it to **P2**, and click **pressed** to change it to **released**. Put **show icon** (the cross) inside it.
3. **Predict first:** bring the magnet right up to the sensor, lined up side by side. Which picture will show? Then pull the magnet away. Which one now?
4. [Download it](#download-it-to-your-microbit) and try it. **Did it work?** A tick when the magnet's close, a cross when it moves away. Nothing happens? Touch the two clips together, then pull them apart: a tick and a cross means the code's fine, so look at the magnet (close enough? lined up with the sensor?) and the clips.

**That's the door sensor.** Go back to the tab with [Week 2's page](../week_2.md) for the next one. When you get to **Join them together**, come back here for the alarm.

### Step 3: the alarm
1. Add **radio set group** (your pair's number) to **on start**.
2. In **on pin P2 released**, add **radio send string** "OPEN".
3. Now the alarm for when a message arrives: **on radio received** receivedString → **show icon** (the skull), then **repeat 4 times** (in **Loops**) → two **play tone**s (in **Music**), one high and one low: a siren.
4. Put the same code on your partner's micro:bit, so you can guard each other's things.

![The door alarm in MakeCode's simulator: the top micro:bit shows a tick while its door sensor's shut, then a cross when the door opens, and the bottom one, its partner, shows a skull (a real one plays the siren too).](../images/week_2/door_alarm.gif)

### Step 4: guard something
Tape the magnet to the lid of a box, a door or your pencil case, and the sensor next to it, so they line up when it's shut. Shut it: a tick. Now get your partner to open it... Then swap: your partner guards something of theirs.

### Change it
- Make your partner's strip flash red as well as the siren (in **on radio received**: **show color** red, **pause**, **clear**, **show**). No faster than 3 flashes a second. First put **set strip** at the top of **on start** on the micro:bit with the strip (the [light strip guide](../christmas_lights.md#step-1-light-it-up)'s Step 1): without it, the strip blocks show errors.
- Count how many times the box has been opened: a variable that goes up by 1 each time, shown when you press **A**.
- A secret way to switch the alarm off: press **B** to turn it off and on. You'll need a variable that remembers whether it's on (the [Python Hackers course](../../2%20-%20Microbits%20-%20Python%20Hackers/README.md) does a lot more with alarms like this).

### Download it to your micro:bit
Click **Download**. Paired before? It goes straight on. If not, follow MakeCode's steps: [Connecting your micro:bit](../../connecting.md).

---

Done? Go back to the tab with [Week 2's page](../week_2.md) for the next one.
