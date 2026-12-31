# The multimeter: find out why it isn't working
Back to the [assistant's guide](assistant_guide.md) · [the course page](README.md)

**For assistants and the teacher.** The club has one multimeter (it's in the [cupboard](../../CUPBOARD.md)). It lives on an assistant's table and comes out when something doesn't work, or when a student asks what it is. It's a tool, not a lesson: nobody has to use it, and it's in no week's steps.

A multimeter measures electricity. We only use three of its settings.

## The rules
- **Only on our kit:** micro:bits, crocodile leads, foil, sensors, knobs and AAA batteries. **Never a wall socket, a charger, or anything plugged into the wall.**
- **It stays at an assistant's table.** A student can hold the probes, with an assistant beside them. The probes are pointed: hold them like pencils.
- **The leads stay where they are:** black in **COM**, red in the socket marked **V** and **Ω**. Never the socket marked **A** or **10A**, and never the **A** (amps) settings: used wrongly, that one makes a short circuit.
- **Switch it off** when you're done, or its battery goes flat.

## Before you start: does it work?
Turn the dial to the beep setting (it's marked with a sound symbol, like a little speaker or a dot with curved lines). Touch the two probes together: it beeps. No beep? Check the leads are pushed in, and that the meter's own battery isn't flat.

## 1. The beep: are these two things joined?
The beep setting (its proper name is **continuity**) beeps when electricity can get from one probe to the other. That answers most "why isn't it working?" questions.

| What's wrong | Where the probes go | What it tells you |
|---|---|---|
| A crocodile lead might be broken | One on each end's metal jaws | A beep: the lead's fine. No beep: the wire's broken inside. Put it in the bag marked "broken" and take a spare |
| A foil pressure pad won't go off (Week 2) | One on each foil, then press the pad | A beep: the pad's fine, so look at the clips and the code. No beep: the foils aren't meeting, or there's tape between them |
| A door sensor won't work (Week 2) | One on each wire's bare end | It beeps with the magnet close and stops when the magnet's pulled away. Anything else: swap it for a spare |
| A clip might not be gripping | One on the clip's jaws, one on the gold pin it's clipped to | No beep: it's on the gap between the pins, or not biting. Clip it on again |

**For the curious, in Week 2: what conducts?** Probe a spoon, foil, a coin, a thick 2B pencil line, a plastic ruler, paper. The beep answers straight away, with no code. (Skin doesn't beep: it conducts, but only a little. The micro:bit's touch pins are far more sensitive than the beep.)

## 2. Volts: is the battery flat?
Turn the dial to **V** with a straight line (not the wavy one), and the range marked **20** if it has ranges. Red probe on the battery pack's red wire or the battery's **+** end, black on the other.

| It says | That means |
|---|---|
| About 3 (two fresh AAAs), or 1.5 for one battery | Fine |
| Under about 2.4 for the pack | Nearly flat: the micro:bit may reset, go dim, or lose its radio. New batteries |
| A minus sign in front | The probes are the wrong way round. No harm done: swap them |
| 0 | A battery's in backwards, or the pack's switch is off |

It's most use in Week 6, before the treasure hunt, when every micro:bit runs on its battery pack.

On the micro:bit itself: black on **GND** and red on **3V** reads about 3.3 on USB, or a little under the battery's own number on a battery pack.

## 3. Ohms: watch a knob turn
Only if the club's kit has the knobs out (Week 3's [colour knob](tutorials/w3_colour_knob.md)). Turn the dial to **Ω**, and the range marked **20k** if it has ranges. The knob must be out of the breadboard, with nothing else connected.
- **The two outside legs:** about 10 (it means 10 kΩ, ten thousand ohms), and it doesn't change as you turn.
- **The middle leg and one outside leg:** it sweeps from 0 up to about 10 as you turn. The other outside leg sweeps the other way.

That's why the middle leg is the one wired to the micro:bit's pin: it's the leg that changes.

## If the numbers look wrong
- **It shows 1 or OL, and nothing else:** the number's too big for that range (or nothing's connected). On the beep setting, that's just "not joined".
- **The number jumps about:** a probe isn't touching metal. Press on, or scrape through any dirt.
- **Nothing on the screen:** it's switched off, or its own battery is flat.
