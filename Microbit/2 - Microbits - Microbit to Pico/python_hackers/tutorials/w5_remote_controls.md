# Week 5 · micro:bits: Python Hackers
## The remote controls your micro:bit
Keep the circuit from Start here. The Python editor: https://python.microbit.org/

![The light strip's remote sends ON, button 192: the screen shows Button 192, and the micro:bit shows a happy face.](../../ideas/screen_button.png)

Each code has a **button number** inside it too: the third of its four pairs of hexadecimal digits. In `0x00F7C03F` that's `C0`, which is 192 in ordinary numbers (C is 12, so 12 sixteens and no ones). Change your program to this:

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
        if button == 192:
            display.show(Image.HAPPY)
        elif button == 64:
            display.show(Image.SAD)
        else:
            display.clear()
```

- On our strips' remotes, **ON** is 192 and **OFF** is 64. Yours may be different: press each button and write its **number** next to its code, then change 192 and 64 to match.
- Now the light strip's remote controls a gadget nobody built it for. Make it do something better than faces: music, a counter, your name.

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [be the remote](w5_be_the_remote.md).
