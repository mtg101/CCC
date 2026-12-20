# Week 1 · micro:bits: Blocks to Python
## Invent a machine
Invent your own machine by joining **three** things together with an **if**: a block that only runs what's inside it when something is true. One class invented this: cover the light sensor (the lights on the front: they sense light too), then shout at it, and it rolls a dice. If you get a 6, it plays a tune! What will yours do?

Start a **New Project** in MakeCode: https://makecode.microbit.org/

![A mood dice, one machine you could invent: each shake, an if picks a happy, sad or surprised face.](../images/week_1/mood_dice.gif)

- Plan it first: "when ___ happens, and ___, then ___".
- Some blocks to try: **if** (in **Logic**), **light level**, **sound level**, **temperature**, **on shake**, **on logo pressed** (all in **Input**), **pick random** (in **Math**), **play melody** (in **Music**).
- Checking a sensor like **light level**? Put your **if** inside a **forever**, so it keeps checking.
- Stuck for an idea?
  - **A night light:** when it's dark, light up the screen; when it's light, clear it. Only if it's quiet, too?
  - **A grumpy thermometer:** press A, and it shows the temperature. Too hot? A sad face and a grumble.
  - **A clap counter:** each loud sound adds 1 to a **variable** (see below). Button A shows how many. Shake to start again.
  - **A mood dice:** shake it for a random face, with a different sound for each one.

**What's a variable?** It's a box with a name that holds a number (or words). Make one in the **Variables** drawer. **set** puts something in the box. **change** adds to it. Ask yourself: what's in the box, and when does it change?

Try it in the simulator first: once your code uses a sensor, a slider for it appears next to the simulator's micro:bit (drag it to make it dark, loud or hot). Then [download it to your micro:bit](../../connecting.md).

### Change it
Whatever you made: what happens if you change *that number*? Can you make it happen on a *different* button, shake or touch? Twice? Forever? Only *sometimes*?

---

Done? Go back to the tab with [Week 1's page](../week_1.md), and try the games under **More**.
