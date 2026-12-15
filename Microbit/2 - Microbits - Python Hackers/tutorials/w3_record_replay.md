# Week 3 · micro:bits: Python Hackers
## Record and replay
MakeCode: https://makecode.microbit.org/

![Record: the remote sends its code, 0x00FF30CF, and your micro:bit's receiver remembers it. Replay: your micro:bit's infrared LED sends the same code to your partner's micro:bit, which can't tell the copy from the real remote.](../ideas/record_replay.png)

Why type the codes in? Let the micro:bit **record** whatever it hears, and **replay** it on **B**:

```python
heard = ""

def on_ir_datagram():
    global heard
    heard = makerbit.ir_datagram()
    OLED.clear()
    OLED.write_string_new_line("Heard: " + heard)
makerbit.on_ir_datagram(on_ir_datagram)

def on_button_pressed_b():
    makerbit.send_ir_datagram(heard)
    OLED.write_string_new_line("Sent it again!")
input.on_button_pressed(Button.B, on_button_pressed_b)
```

Press a button on your remote, then point your breadboard at your partner's receiver and press **B**. It's a copy of the remote, and you never had to know what the code was. This is a **replay attack**.

### Why is this hacking?
- **A remote has no secret.** Anything that sends the same flashes **is** the remote, as far as the TV knows. Nobody minds for a TV: you have to be in the room, and the worst you can do is change the channel.
- **But a door is different.** Some early car key fobs used infrared, and crooks recorded them and played them back, just like you did. In Week 5 you'll see the same attack by radio, which goes through walls, and how real car keys beat it.
- **Infrared is everywhere:** remotes, air conditioning, the beams across lift doors and in shop doorways, hand dryers and taps that see your hands, night-vision cameras, and the face scanner on some phones (it shines dots of infrared you can't see).

---

Done? Go back to the tab with [Week 3's page](../week_3.md).
