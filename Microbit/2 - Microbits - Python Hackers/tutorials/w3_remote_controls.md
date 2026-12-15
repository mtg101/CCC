# Week 3 · micro:bits: Python Hackers
## The remote controls your micro:bit
Keep the circuit from Start here. MakeCode: https://makecode.microbit.org/

![The remote sends button 48: the screen shows Button 48, and the micro:bit shows a happy face.](../ideas/screen_button.png)

Each code has a **button number** inside it too. Swap `on_ir_datagram` for this:

```python
def on_ir_datagram():
    button = makerbit.ir_button()
    OLED.clear()
    OLED.write_string_new_line("Button " + str(button))
    if button == 48:
        basic.show_icon(IconNames.HAPPY)
    elif button == 24:
        basic.show_icon(IconNames.SAD)
    else:
        basic.clear_screen()
makerbit.on_ir_datagram(on_ir_datagram)
```

- Press each button and write its **number** next to its code. Then change 48 and 24 to two of **your** remote's numbers.
- Now your remote controls a gadget nobody built it for. Make it do something better than faces: music, a counter, your name.

---

Done? Go back to the tab with [Week 3's page](../week_3.md) for the next one: [be the remote](w3_be_the_remote.md).
