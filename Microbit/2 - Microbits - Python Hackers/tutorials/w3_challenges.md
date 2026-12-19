# Week 3 · micro:bits: Python Hackers
## Change it, and challenges: more remote hacking
Start with a quick change, then pick a challenge: they get harder as you go down. The Python editor: https://python.microbit.org/

![Today's whole circuit: the screen, the infrared receiver on pin 8 and the infrared LED on pin 0. Most of these start from it.](../diagrams/ir_oled.png)

- Make different buttons play different notes, so the remote's a piano.
- Count how many times each button's been pressed, and show it on the screen.
- Make the logo cycle the light strip through its colours: each touch sends the next colour's code.
- Show the button number in big numbers with `oled.text(button, 0, 20, size=3)`.

### Challenges
They get harder as you go down.
1. **Remote-controlled lights:** wire up Week 1's red, amber and green LEDs (pin 0's taken: use 1, 2 and 12), and make the strip remote's red, green and blue buttons switch them on and off.
2. **A remote-controlled Etch-a-Sketch:** Week 2's Etch-a-Sketch, but the remote's arrow buttons move the pen.
3. **A secret button code:** the micro:bit switches the light strip on only after the remote's buttons are pressed in the right order, like red, blue, red. (Next week you'll build safes properly.)
4. **A light show in time:** your light show plays one a second. Make it keep the gaps you left between presses on the remote. (Hint: `running_time()` when each one's recorded.)
5. **One press, lots of codes:** a "macro" that sends several codes in a row, with a short pause between, like "strip on, red, brighter, brighter", from codes you've typed in, not recorded. (Hint: a list of codes and a `for` loop.)
6. **An infrared tripwire,** like a bank in a film (with another pair): your LED sends a code every tenth of a second across a gap to their receiver. If their receiver hears nothing for half a second, something's broken the beam: sound the alarm. (Hint: remember `running_time()` when each code arrives.)
7. **Infrared chat:** send numbers to the next pair's micro:bit by infrared, not radio. (Hint: `ir.send()` sends any 8 hexadecimal digits, and `"0x%08X" % number` turns a number into them. `int(code, 16)` turns them back.) Which is better for secrets, infrared or radio? Why?

### More to try
Still going? Pick any of these: they're not in order.
- **What blocks infrared?** Put things between the remote and the receiver: paper, your hand, a glass, a plastic bag, a water bottle. Which let it through?
- **Bank shot:** can you bounce the remote's flashes off the ceiling, or a wall, or a whiteboard, and still reach the receiver?
- **How far, and what angle?** How far away does the remote still work? From the side? Behind the receiver?
- **Remotes from home:** do other remotes show codes with the Start here program? Remotes speak different code "languages" (**protocols**). `ir.receive()` understands three: **NEC** (the light strip's remote, and LG's TVs), Samsung's (`SAMSUNG 0xE0E0F00F`) and Sony's (`SONY 0xA90`). Others, like Philips', show nothing. Does Record and replay copy them anyway? Which is longer: their list of times, or the light strip remote's?
- **Remote-control music:** each button on the remote plays a different note on the micro:bit's speaker. Can you play a tune?
- **Count the flashes:** each press of a button is 32 flashes, 0 or 1, one after the other. Write your code in binary (each hex digit is four 0s and 1s): can you see a pattern between the buttons?
- **Sunlight:** does the receiver work by a sunny window? Sunlight is full of infrared.

---

Back to [Week 3's page](../week_3.md).
