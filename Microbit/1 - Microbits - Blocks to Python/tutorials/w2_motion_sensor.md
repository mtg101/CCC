# Week 2 · micro:bits: Blocks to Python
## A motion sensor for your alarm
**Only if the club's kit has a motion sensor today: ask an assistant or the teacher first.** A sensor nobody has to touch: it spots anyone who moves near your treasure. It's built on a **breadboard**, a board full of holes that holds parts and wires without crocodile clips. MakeCode: https://makecode.microbit.org/

![Wiring diagram: a micro:bit plugged into a breakout board above a breadboard. A motion sensor (PIR) stands with its three pins in f10, f11 and f12, labelled VCC, OUT and GND. A red wire from 3V to j10, a green wire from pin 8 to j11, and a black wire from 0V to j12.](../diagrams/motion_sensor.png)

**You need:** your [remote alarm](w2_remote_alarm.md), working; one of the club's breadboards, with its box of wires; and a **motion sensor** (a small board with a white dome and three pins).

**How it works:** it's called a **PIR** sensor, and it sees the warmth of a moving body. It's the thing in the corner of a room that turns the lights on, or sets off a burglar alarm. When it sees someone move, its **OUT** pin switches on.

### Step 1: build it
<details>
<summary><b>Is your breakout a small green board, plugged into the breadboard itself? Build it this way instead</b> (click to expand)</summary>

The club has two kinds of breadboard. On this one, the micro:bit stands in a small green **breakout** that sits across the gap in the middle of the breadboard. Each of its pins is joined to the line of holes beside its name (**P8** is pin 8): above the breakout, holes **g** to **j**; below it, holes **a** to **d**.

1. Unclip the crocodile leads from your **sensor micro:bit**. Push the breakout into the breadboard across the middle gap, in columns **2** to **12**, with **3V** in column 2 on the **f** side. Push the micro:bit into its slot, lights facing the 3V side.
2. Push the sensor's three pins into **f16**, **f17** and **f18**, standing up, its dome facing away from the micro:bit. **Read the labels on its pins:** ours go VCC, OUT, GND. If yours are in a different order, follow the labels, not the picture.
3. Three wires: **j2** (3V's line) → **j16** (VCC, its power), **i11** (pin 8's line) → **i17** (OUT), **h12** (GND's line) → **h18** (GND).
4. **Read the names on your breakout:** every wire below starts in the line of holes beside its pin's name. If a name isn't where the picture has it, follow the name, not the hole number.

![Wiring diagram: a green breakout across the middle gap of a breadboard, in columns 2 to 12, with 3V, P0 to P8 and GND along its top side. A motion sensor (PIR) stands with its three pins in f16, f17 and f18, labelled VCC, OUT and GND. A red wire from j2 (3V's line) to j16, a green wire from i11 (pin 8's line) to i17, and a black wire from h12 (GND's line) to h18.](../diagrams/motion_sensor_plug.png)

Then carry on from Step 2.
</details>

1. Unclip the crocodile leads from your **sensor micro:bit**. Push the micro:bit into the slot on the breadboard's **breakout board**, lights facing you. Now every pin has its own metal pin, with its number under it. (GND is called **0V** on this board.)
2. **Find the holes:** every hole has a name, a letter and a number, like **f10**. Each numbered line of five holes (f to j) is joined inside, so a wire in **j10** is joined to a pin in **f10**.
3. Push the sensor's three pins into **f10**, **f11** and **f12**, standing up, its dome facing away from the micro:bit. **Read the labels on its pins:** ours go VCC, OUT, GND. If yours are in a different order, follow the labels, not the picture.
4. Three wires: **3V** → **j10** (VCC, its power), pin **8** → **j11** (OUT), **0V** → **j12** (GND).

### Step 2: test it
Carry on in your sensor micro:bit's project.
1. Take out both **on pin P2** blocks: the door sensor's gone.
2. Into **forever**, drag an **if then else** (in **Logic**).
3. For its question, drag in a **0 = 0** (in **Logic**). Into its first hole goes **digital read pin P0** (click **Advanced**, then **Pins**): change it to **P8**. Change the second number to **1**.
4. In the **then** part: **show icon** (the cross). In the **else** part: **show icon** (the tick).
5. **Predict first:** what will it show when you wave at it? And when you keep perfectly still?
6. [Download it](#download-it-to-your-microbit). Give the sensor a minute to settle down after it gets power, then try it. **Did it work?** A cross when you move, and a tick a few seconds after you stop.
   - **A cross all the time?** Someone's moving near it: point it away from the class, or wait a little longer.
   - **Never a cross?** Check the three wires against the picture, and the labels on the sensor's pins.

### Step 3: set off the alarm
1. In the **then** part, under the cross, add **radio send string** "ALARM", then **pause (ms) 2000**, so it doesn't send a hundred alarms a second.
2. Check **radio set group** (your pair's number) is still in **on start**.
3. [Download it](#download-it-to-your-microbit). Unplug the cable and plug in the battery pack. Point the sensor at your treasure and step back. One of you guards, one of you is the burglar.

### Change it
- **Hack it:** can your partner reach the treasure without setting it off? Moving very, very slowly? From behind it? Hiding behind a sheet of card? People whose job is testing alarms do exactly this, with permission.
- **Where does it see?** Roll a tube of paper and put it over the dome, so it only looks one way: a beam across a doorway.
- **Count them:** a variable that goes up by 1 each time someone's spotted, shown when you press **A**.
- **Which is the better alarm:** this, the door sensor or your pressure pad? Why do real houses have more than one kind?

### Download it to your micro:bit
Click **Download**. Paired before? It goes straight on. If not, follow MakeCode's steps: [Connecting your micro:bit](../../connecting.md).

**Before you go:** take the sensor and wires out, and give the breadboard and the sensor back to an assistant.

---

Done? Go back to the tab with [Week 2's page](../week_2.md) for the next one.
