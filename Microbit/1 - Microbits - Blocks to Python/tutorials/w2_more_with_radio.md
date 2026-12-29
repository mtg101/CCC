# Week 2 · micro:bits: Blocks to Python
## More with radio
Ideas for two micro:bits talking by radio, in pairs, in any order. Start a **New Project** for each one in MakeCode: https://makecode.microbit.org/

Every project starts the same way, on **both** micro:bits: **on start** → **radio set group** (in **Radio**) with your pair's radio group number. It's the number an assistant gave you for [Week 2's first step](../week_2.md#start-here-send-a-message): only micro:bits on the same number hear each other. The strip ideas need a light strip clipped on and set up: see the [light strip guide](../christmas_lights.md#wiring-it-up) (**Wiring it up** and **Step 1**). **set strip** goes at the top of **on start**, before any other strip block, or they show errors. Most of these need one micro:bit on its **battery pack**, so you can move it around. In the simulator, a second micro:bit appears so you can test both sides on one laptop.

### Secret Morse code
Button A sends a 1 and B sends a 2 (**radio send number**). When your partner's micro:bit gets a number (**on radio received** receivedNumber), an **if** checks it: a 1 plays a short beep and shows a dot; a 2 is a long beep and a dash. Put the same code on both micro:bits. Send **SOS** (· · · – – – · · ·), then spell your names using a [Morse code chart](https://en.wikipedia.org/wiki/Morse_code#/media/File:International_Morse_Code.svg). Can your partner write down what you sent?

![Secret Morse code in the simulator: B pressed on one micro:bit, and a long dash shows on the other.](../images/week_2/morse.png)

### A guard micro:bit
Put one micro:bit on your pencil case or water bottle. **On shake**, it sends "ALARM" (**radio send string**). Your partner's micro:bit, in **on radio received** receivedString, plays a siren (and turns its strip red, if it has one clipped on). There's no siren block: make one with a **repeat** (in **Loops**) of two **play tone**s (in **Music**), one high and one low. Who's touching my stuff?

### A spy sensor
One micro:bit sends its **light level** (or **temperature**) every second: **forever** → **radio send number** → **pause 1000**. Your partner's shows it with **show number**. Put the sender by the window, under the table, in your sleeve. Then make the strip brighter as the number goes up (**map** the number, in **Pins**, from 0 to 255 onto 0 to 40, **set brightness** to it, then **strip show**).

### Steer a light
Tilt one micro:bit left and right, and a single light moves along your partner's strip. Send **acceleration (mg) x** (in **Input**), and on the other side **map** it (in **Pins**) from -1023 to 1023 onto 0 to 29 (use **round** so it's a whole number). Then **clear** the strip, **set pixel color** at that number, and **show**.

### Stretch: a double pair
Join up with another pair on one radio group, so there are 4 micro:bits:
- **A voting machine:** with another pair or two, all on one radio group (ask an assistant for one). Every voter's micro:bit sends "A" or "B" (**radio send string**) when you press that button. One micro:bit is the counter: make two variables, `votesA` and `votesB`, and in **on radio received** receivedString, **if** receivedString **=** "A", **change** `votesA` **by** 1, **else** **change** `votesB` **by** 1. Its own button A shows `votesA`, and B shows `votesB`. Which question will you vote on?
- **A band:** touch your sensor and every micro:bit in the band plays your note (send the note's number, as in the long-distance piano).

---

Done? Go back to the tab with [Week 2's page](../week_2.md).
