# Week 2 · micro:bits: Blocks to Python
## More with radio
Most of these need one micro:bit on its **battery pack**, so you can move it around. Use your pair's radio group number, as before. MakeCode: https://makecode.microbit.org/

![Secret Morse code in the simulator: B pressed on one micro:bit, and a long dash shows on the other.](../images/week_2/morse.png)

### Secret Morse code
Button A sends a 1 and B sends a 2. When your partner's micro:bit gets a 1 it plays a short beep and shows a dot; a 2 is a long beep and a dash. Send **SOS** (· · · – – – · · ·), then spell your names using a [Morse code chart](https://en.wikipedia.org/wiki/Morse_code#/media/File:International_Morse_Code.svg). Can your partner write down what you sent?

### A guard micro:bit
Put one micro:bit on your pencil case or water bottle. **On shake**, it sends "ALARM". Your partner's micro:bit plays a siren (and turns its strip red, if it has one clipped on). Who's touching my stuff?

### A spy sensor
One micro:bit sends its **light level** (or **temperature**) every second, and your partner's shows it. Put the sender by the window, under the table, in your sleeve. Then make the strip brighter as the number goes up.

### Steer a light
Tilt one micro:bit left and right, and a single light moves along your partner's strip. Send **acceleration (mg) x**, and on the other side **map** it from -1023 to 1023 onto 0 to 7 (use **round** so it's a whole number). Then **clear** the strip, **set pixel color** at that number, and **show**.

### Stretch: a double pair
Join up with another pair on one radio group, so there are 4 micro:bits:
- **A voting machine:** everyone votes with A or B, and one micro:bit counts the votes.
- **A band:** each micro:bit plays a different note when its fruit is tapped, all at once.

---

Done? Go back to the tab with [Week 2's page](../week_2.md).
