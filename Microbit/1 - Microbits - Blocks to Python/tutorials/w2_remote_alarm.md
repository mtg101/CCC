# Week 2 · micro:bits: Blocks to Python
## A remote alarm
Today's big project. One micro:bit stays with your treasure box, its door sensor on the lid, or your pressure pad on the floor in front of it. The moment someone opens the box or steps on the pad, it tells your other micro:bit by radio, and that one, across the room with you, flashes its light strip and plays a siren. Caught! MakeCode: https://makecode.microbit.org/

![A remote alarm. On the left, a sensor on crocodile clips: a door sensor (it goes off when it opens), a foil pressure pad (when it's pressed) or a touch. It's clipped to the sensor micro:bit, which sends "ALARM" by radio to the alarm micro:bit: that one shows a skull, plays a siren and flashes its light strip red.](../ideas/remote_alarm.png)

**You need:** both your micro:bits, your pair's radio group number, the **sensor micro:bit** with a sensor on it (the door sensor or your foil pressure pad: [how to make them](w2_door_alarm.md)), and for the **alarm micro:bit** a light strip and 3 more crocodile leads.

Do every step together: one builds, one tests, then swap.

### Step 1: the alarm's lights
1. On your **other** micro:bit (the alarm), start a **[New Project](https://makecode.microbit.org/)**.
2. Clip on the strip of 30 colour-changing lights: in the [light strip guide](../christmas_lights.md#wiring-it-up), do **Wiring it up**, then **Step 1** (the whole strip red). An assistant will show you the three clips. Keep the **brightness at 40 or less**.

![The light strip wired to a micro:bit: a JST lead plugged onto the strip, and crocodile clips from pin 1 to its middle wire (green), 3V to the red wire and GND to the white wire. The strip's lights are lit in a rainbow of colours.](../diagrams/xmas_microbit_power.png)

**Did it work?** The whole strip red. Only some lights, or only a few colours? A clip isn't gripping: clip each one on again, firmly.

### Step 2: the alarm goes off
Still on the alarm micro:bit.
1. In **on start**, take out **strip show color red** (the alarm starts dark), and add **radio set group** (your pair's number) at the bottom. **set strip** stays first.
2. Drag in **on radio received** receivedString (in **Radio**). Inside it:
   - **show icon** (the skull)
   - **repeat 4 times** (in **Loops**), and inside that, in this order:
     - **strip show color red**
     - **play tone High A** for **1/2 beat**
     - **strip clear**, then **strip show** (both in **Neopixel**: together they turn the lights off)
     - **play tone Middle A** for **1/2 beat**
3. **Test it without a sensor:** add **on button A pressed** → **radio send string** "ALARM". In the simulator, a second micro:bit appears: press **A** on one, and the other goes off.
4. [Download it](#download-it-to-your-microbit) to the alarm micro:bit.

**No faster than 3 flashes a second:** fast flashing lights can make some people ill. Half a beat on and half a beat off is 2 a second, so don't make the notes shorter.

### Step 3: join them by radio
Now the sensor micro:bit, in its own project (the one with **on pin P2 released** in it).
1. Add **radio set group** (the same number) to **on start**.
2. **The door sensor on?** Its alarm is the circuit breaking: in **on pin P2 released**, under the cross, add **radio send string** "ALARM".
   **Your pressure pad on?** Its alarm is the circuit joining: put it in **on pin P2 pressed**, under the tick, instead.
3. [Download it](#download-it-to-your-microbit) to the sensor micro:bit. Shut the box, then open it (or press the pad)...

![The alarm in MakeCode's simulator: the top micro:bit shows a tick while its door sensor's shut, then a cross when the door opens, and the bottom one, its partner, shows a skull (a real one plays the siren, and yours flashes its strip too).](../images/week_2/door_alarm.gif)

**Did it work?** A skull, a siren and red flashes on the alarm micro:bit. If not:
- **Nothing at all:** are both micro:bits on the same group number? In the simulator, does pressing **A** on one micro:bit still set off the other (Step 2's test)?
- **A skull but no lights:** is **set strip** still the first block in **on start**? Are the strip's three clips on firmly?
- **A cross on the sensor micro:bit, but no alarm:** is **radio send string** inside **on pin P2 released**? (For the pad, a tick but no alarm: is it inside **on pin P2 pressed**?)

### Step 4: guard something
1. Fix your sensor where it can guard something: the door sensor's magnet on a lid, a door or a pencil case, and the sensor next to it, lined up when it's shut (masking tape or Blu Tack holds them). Or your pressure pad: on the floor in front of the box, under a sheet of paper, a mat or a cushion.
2. Carry the alarm micro:bit as far away as its cable lets you. One of you guards, one of you is the burglar. Then swap.
3. **Try the other sensor:** swap the door sensor for your pressure pad, or back, and move **radio send string** "ALARM" to the other block (**released** for the door sensor, **pressed** for the pad). Which makes the better alarm?

### Change it
- **Both sensors at once:** the door sensor stays on pin 2, and the pad goes on **pin 1** with two more leads (two clips can share GND: one from each side). Make **on pin P1 pressed** send "PAD" and **on pin P2 released** send "DOOR". On the alarm, use **if** receivedString **=** "DOOR" (in **Logic**) to flash red for the door and blue for the pad: now you know how far the burglar got.
- **A tilt alarm, the last line of defence:** a clever burglar gets past the door sensor, and picks up the micro:bit itself to prove it. But the micro:bit can feel itself move! On the sensor micro:bit, **on shake** (in **Input**) → **radio send string** "MOVED". Click **shake** to see what else it can feel: **tilt left**, **screen down**, **free fall**... Make the alarm scroll what it heard (**show string** receivedString). It needs its battery pack, so it can sit on the box with no cable.
- **All clear:** when the door shuts again (**on pin P2 pressed**), send "OK": the alarm shows a tick and the strip goes green for a second.
- **Other ways to make an alarm:** an alarm when a magnet arrives, when foils come apart, a tripwire... [ideas on the sensors' page](w2_door_alarm.md#change-it). How many can you think of?
- **A doormat:** a bigger, flatter pressure pad, to hide under a mat: [More with clips](w2_more_with_clips.md#a-pressure-pad-a-doormat-alarm).
- **Your own siren:** a tune, a message scrolling on the alarm's screen (**show string** receivedString), or a different pattern on the strip (see the [light strip guide](../christmas_lights.md#step-3-more-patterns-to-try)).
- **A secret off switch:** press **B** on the sensor micro:bit to turn the alarm off and on. You'll need a variable that remembers whether it's on.
- **Count the break-ins:** a variable that goes up by 1 each time, shown when you press **A**.

### Try at home: sound and light alarms
The micro:bit has two more sensors that make good alarms: its **microphone** and its **light sensor**. A classroom is too noisy and too bright to test them, so they're for home, where it can be quiet and dark. No micro:bit at home? The simulator has a sound level and a light level you can slide up and down.
- **A noise alarm:** **on loud sound** (in **Input**) → sound the alarm. Leave it in a quiet room: a door, a footstep or a voice sets it off.
- **A light alarm, for a drawer or a cupboard:** it's dark in there until someone opens it. In **forever**: **if** **light level** **>** 50 (in **Logic** and **Input**) then sound the alarm. Try different numbers until it only goes off when the drawer opens.

### Download it to your micro:bit
Click **Download**. Paired before? It goes straight on. If not, follow MakeCode's steps: [Connecting your micro:bit](../../connecting.md). You have two micro:bits today: check which one is plugged in before you download.

---

Done? Go back to the tab with [Week 2's page](../week_2.md) for what's next.
