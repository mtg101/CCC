# Week 1 · micro:bits: Python Hackers
## A crossing button
Keep your traffic lights in, and add a button. MakeCode: https://makecode.microbit.org/

![Wiring diagram: the three traffic light LEDs as before, plus a button across the middle gap in e20, f20, e22 and f22. A jumper wire from pin 8 to j20, a short wire from j22 to the minus line, and 0V to the minus line.](../diagrams/crossing.png)

1. **Build:** the button across the middle gap, in **e20**, **f20**, **e22** and **f22**. Pin **8** → **j20**, and a short wire from **j22** to the **− line**.
2. **Code:** keep your `lights` function, and change the rest:

```python
pins.set_pull(DigitalPin.P8, PinPullMode.PULL_UP)
pins.set_audio_pin_enabled(False)

def on_forever():
    lights(0, 0, 1, 0)
    if pins.digital_read_pin(DigitalPin.P8) == 0:
        lights(0, 1, 0, 2000)
        lights(1, 0, 0, 0)
        basic.show_icon(IconNames.STICK_FIGURE)
        for i in range(5):
            music.play_tone(880, 200)
            basic.pause(300)
        basic.clear_screen()
        lights(1, 1, 0, 1000)
basic.forever(on_forever)
```

- **Pull up** means pin 8 reads **1** until you press the button, which joins it to 0V: then it reads **0**. So `== 0` means "pressed".
- `set_audio_pin_enabled(False)` keeps the beeps on the speaker, not on pin 0, so the red LED doesn't flicker.

---

Done? Go back to the tab with [Week 1's page](../week_1.md) for the next one: [circuit or code?](w1_circuit_or_code.md).
