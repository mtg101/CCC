# Techno:bit extras: a louder speaker, a light strip and a tiny screen
Made a song in the **[Techno:bit tracker](https://mtg101.github.io/Techno-bit/tracker/)** and sent it to a micro:bit? (Blocks can only play one sound at a time; the tracker's player is written in MicroPython, which mixes 4 sounds, so one micro:bit plays every part of your song at once.) These extras make it louder, or light it up. The teacher may have one to show you in class, or you can try them at home if you've got the parts.

- **One at a time:** the light strip *or* the screen, not both (both at once is too much for the micro:bit). The speaker works with either.
- In the tracker, pick the strip or the screen on the left, **before** you press **Send to micro:bit**. The page shows a pretend one, so you can see what yours will do.
- Everything here is in more detail on Techno:bit's own page: [Techno:bit's extras](https://github.com/mtg101/Techno-bit/blob/main/single/README.md#a-louder-speaker).

## A louder speaker
Four sounds at once on the micro:bit's tiny speaker is very quiet. The micro:bit sends the same sound out of **pin 0**, so two crocodile clips can take it to a proper speaker. Nothing changes in the tracker.

You need: a speaker with an **AUX IN** socket (one with its own power, like a Bluetooth speaker or computer speakers), a 3.5 mm aux cable (a plug at both ends) and 2 crocodile clips.

![Wiring diagram: a crocodile clip from the micro:bit's GND to the sleeve of an aux cable's plug, and one from pin 0 to its tip; the cable's other end goes into a speaker's AUX IN socket.](1%20-%20Microbits%20-%20Blocks%20to%20Python/diagrams/techno_bit_speaker.png)

1. **Turn the speaker's volume right down**, and switch it to AUX. Plug the aux cable into it.
2. On the cable's other plug, clip **GND** to the **sleeve** (the long metal part by the handle) first, then **pin 0** to the **tip**. Don't let the two clips touch.
3. Play your song, then turn the speaker up slowly.

No sound? Check the speaker's on AUX, and the GND clip hasn't slipped off. A loud buzz means GND isn't clipped on.

**Headphones** clip on the same way, onto their own plug (you'll only hear it in one ear). On headsets with a microphone, GND goes on the next part along, not the one nearest the cable. They can't be turned down, so hold them away from your ears until you know how loud it is.

## A light strip
A strip of coloured lights can flash and change colour along with the song: a level meter, a rainbow of notes, or a colour for each track.

You need: a light strip (NeoPixel or WS2812, up to 30 lights; ours has a 3-pin plug, with a JST lead plugged onto it: its wires' ends stripped bare, green data, red 5V and white GND) and 3 crocodile clips. Clip on firmly: a loose clip makes the lights show only red.

![Wiring diagram: crocodile clips from the micro:bit's pin 1 to the strip's DIN, 3V to its 5V and GND to its GND, onto the wires of a JST lead plugged onto the strip.](1%20-%20Microbits%20-%20Blocks%20to%20Python/diagrams/techno_bit_strip.png)

1. Clip onto the strip's **input** end (the little arrows on the strip point away from it): **pin 1** to DIN (data in), **3V** to 5V (power) and **GND** to GND.
2. **Pin 1, not pin 0:** the music comes out of pin 0 too, and it would muddle the lights.
3. **Clip on firmly**, right round the micro:bit's rings. If the lights only show red, or only some of them light up, a clip isn't gripping well: clip it on again.
4. In the tracker, pick an effect under **LED strip**, and how many lights your strip has. Then **Send to micro:bit**.

The tracker keeps the lights dim, so the micro:bit can power them on its own.

## A tiny screen
A little OLED screen can show the song as it plays: the notes scrolling past, a bar for each track, or the sound's waves.

You need: a 0.96" **SSD1306 OLED** screen (128x64, I2C, 4 pins), and a breakout board for the micro:bit, because the screen uses pins 19 and 20, which are too small for crocodile clips. At the club, that's the breadboard kit from [micro:bits: micro:bit to Pico](2%20-%20Microbits%20-%20Microbit%20to%20Pico/KIT.md), with its pins 19 and 20 ready to use.

![Wiring diagram: the micro:bit in a breakout board, with jumper wires from 0V to the screen's GND, 3V to VCC, pin 19 to SCL and pin 20 to SDA, the screen on a breadboard.](2%20-%20Microbits%20-%20Microbit%20to%20Pico/diagrams/oled.png)

| Screen | micro:bit |
|---|---|
| GND | 0V (GND) |
| VCC | 3V |
| SCL | pin 19 |
| SDA | pin 20 |

1. Read the labels on your screen: the order of its pins varies from screen to screen.
2. Wire it up as above. Only pins 19 and 20 work for the screen.
3. In the tracker, pick an effect under **OLED screen**. Then **Send to micro:bit**.

---
Used in: [Introduction to Block Code, Class 6](../Scratch%202026-11/class_6_handout.md) (Scratch 2026-11), and [micro:bits: Blocks to Python, Week 5](1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w5_techno.md). The diagrams are drawn by [tools/draw_wiring.py](tools/draw_wiring.py).
