# Week 3 · micro:bits: Python Hackers
## The remote controls your micro:bit
Keep the circuit from Start here. The Python editor: https://python.microbit.org/

![The remote sends button 48: the screen shows Button 48, and the micro:bit shows a happy face.](../ideas/screen_button.png)

Each code has a **button number** inside it too: the third of its four pairs of hexadecimal digits. In `0x00FF30CF` that's `30`, which is 48 in ordinary numbers. Change your program to this:

```python
from microbit import *
import oled
import ir

while True:
    code = ir.receive()
    if code:
        button = ir.button(code)
        oled.clear()
        oled.text("Button " + str(button), 0, 0)
        oled.show()
        if button == 48:
            display.show(Image.HAPPY)
        elif button == 24:
            display.show(Image.SAD)
        else:
            display.clear()
```

- Press each button and write its **number** next to its code. Then change 48 and 24 to two of **your** remote's numbers.
- Now your remote controls a gadget nobody built it for. Make it do something better than faces: music, a counter, your name.

---

Done? Go back to the tab with [Week 3's page](../week_3.md) for the next one: [be the remote](w3_be_the_remote.md).
