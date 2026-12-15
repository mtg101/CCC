# Week 2 · micro:bits: Python Hackers
## Words and numbers
Keep the screen in from Start here. MakeCode: https://makecode.microbit.org/

![The screen as a dashboard: Temp: 21 C, Light: 120, Tilt: -40, from three of the micro:bit's own sensors.](../ideas/screen_dashboard.png)

Show three of the micro:bit's own sensors at once, each with a label, like a car's dashboard:

```python
OLED.init(128, 64)

def on_forever():
    OLED.clear()
    OLED.write_string_new_line("Temp: " + str(input.temperature()) + " C")
    OLED.write_string_new_line("Light: " + str(input.light_level()))
    OLED.write_string_new_line("Tilt: " + str(input.acceleration(Dimension.X)))
    basic.pause(500)
basic.forever(on_forever)
```

- `"Temp: "` is a **string**: text, in quotes. `input.temperature()` is a **number**.
- `str()` turns the number into text, and `+` joins the bits of text together. Python won't join text and a number without it. Try taking `str()` out and see what MakeCode says.

---

Done? Go back to the tab with [Week 2's page](../week_2.md) for the next one: [how far away?](w2_distance.md).
