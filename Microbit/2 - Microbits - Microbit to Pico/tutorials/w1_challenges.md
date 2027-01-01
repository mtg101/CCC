# Week 1 · micro:bits: micro:bit to Pico
## Change it, and challenges: more lights
Start with a quick change, then pick a challenge: they get harder as you go down. The Python editor: https://python.microbit.org/

- Make the green man beep 10 times instead of 5. Which number did you change?
- Show a countdown on the micro:bit's screen while it's safe to cross: `display.show(5 - i)`.
- Try `colour(1023, 1023, 0)`, `colour(1023, 0, 1023)`, and all three at 1023. What colours do you get?
- Make the knob fade from green to red instead.

### Challenges
They get harder as you go down.
1. **A wait for green:** after someone presses the button, keep the lights green for 3 more seconds first, like a real crossing.
2. **SOS:** flash the red LED in Morse code: three short, three long, three short. Write two functions, `dot()` and `dash()`, and use them nine times.
3. **A mood light:** press **A** for a random colour, with `randint(0, 1023)` for each of the three. (Add `from random import randint` at the top.)
4. **A traffic light in one LED:** your `lights` sequence, using `colour()` instead. What's amber?
5. **A breathing light:** with no knob, fade the RGB LED slowly up and then down, over and over, like a sleeping laptop. Two `for` loops: one going up, one coming down (`1023 - i`).
6. **Pick a colour with the buttons:** **A** chooses which colour the knob controls (red, then green, then blue: show R, G or B on the screen), so the knob can mix any colour. (Hint: a variable that remembers which one, and `button_a.was_pressed()`.)
7. **Find the secret colour:** the micro:bit picks a secret number from 0 to 1023. As you turn the knob, the LED goes blue when you're far away and red when you're close. Press **B** when you think you've found it. (Hint: `abs(knob - secret)` is how far away you are, either way.)

### More to try
Still going? Pick any of these: they're not in order. Some use the micro:bit's own sensors, and some need another pair.
- **Count in binary:** your three traffic light LEDs can show any number from 0 to 7, the way computers count: green is 1, amber is 2, red is 4, and you add up the ones that are on. Make button **A** count up, one each press. What's 5? What comes after 7?

  ![Counting in binary with the three traffic light LEDs: red is worth 4, amber 2 and green 1. Red and green on, amber off: 1 0 1, which is 4 + 1 = 5.](../ideas/binary_count.png)

- **A night mode:** at night, real lights sometimes just flash amber. If `display.read_light_level()` is below 30, flash amber only. Test it by covering the micro:bit with your hand.
- **Clap for the green man:** use the micro:bit's microphone instead of the button: `if microphone.was_event(SoundEvent.LOUD):`.
- **A thermometer light:** the RGB LED goes from blue when it's cold to red when it's warm, using `temperature()`. Hold the micro:bit in your hands to warm it up.
- **A knob instrument:** the knob picks a note: `music.pitch(200 + knob, 100, pin=None)`. Then make it play only the notes of a scale, using a list of notes and `knob // 128` to pick one of 8.
- **A combination lock:** turn the knob to three secret numbers in turn (show the number on the screen as you turn), pressing **A** at each one. All three right? The RGB LED goes green.
- **30 lights on one pin:** borrow a **light strip** and 3 crocodile leads from Blocks to Python's kit (ask an assistant), and clip the strip onto your **spare micro:bit**: pin 1, 3V and GND ([how](../../1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w5_light_strip.md#clip-it-on)). Start from [Blocks to Python's light strip program](../../1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w5_light_strip.md#code-it), then make it your traffic lights: red, amber and green, 10 lights each. Each light has a tiny chip that reads its own colour off one wire, three numbers each: keep them 40 or less.
- **Remote colour** (with another pair): your knob sets the colour of **their** RGB LED, by radio, and theirs sets yours. Agree a radio group first.

---

Back to [Week 1's page](../week_1.md).
