# Week 4 · micro:bits: Blocks to Python
## A whole message
One number is one phrase. A real message is lots of them: "Meet at the library", "Tonight", "Trust nobody". Both of you in **Python** now, on one laptop: one types, the other checks every line, then swap. MakeCode: https://makecode.microbit.org/ · Stuck on a name? The [cheat sheet](../cheatsheet.md).

![A whole message. Alice's list, message = [2, 8, 9], is sent by a loop, one number at a time: 2 first, then 8, then 9. Bob's micro:bit looks each one up in the codebook: "Meet at the library", "Tonight", "Trust nobody".](../ideas/message_list.png)

**You need:** the Python [codebook](w4_codebook.md) from the last step, with its 10 phrases, on both your micro:bits. (Only have the Blocks one? Flip it to Python.)

### A list of numbers
Your codebook is a list of phrases. A message is a list too: a list of **numbers**, one for each phrase. Under your `codebook`, add:

```python
message = [2, 8, 9]
```

**Predict first:** look at your codebook, and count from 0. What does this message say?

### A loop sends it
Sending three numbers could be three **radio send number** lines. But a message could be any length, so let a **loop** do it. Add this at the bottom:

```python
def on_button_pressed_ab():
    for secret in message:
        radio.send_number(secret)
        basic.pause(200)
input.on_button_pressed(Button.AB, on_button_pressed_ab)
```

`for secret in message:` takes each thing in the list, in order, and calls it `secret` while the pushed-in lines run. So it sends 2, then 8, then 9, with a little pause between them. Three numbers or thirty: the loop's the same two lines. **A phrase goes missing on the real micro:bits?** The other one was still scrolling the last phrase when the next number arrived. Make the pause longer: try `basic.pause(2000)`.

**Try it:** press **A+B** together (in the simulator, the **A+B** button under the micro:bit). Your partner's micro:bit scrolls the whole message, one phrase after another. Then [download it](../week_4.md#download-it-to-your-microbit) to both micro:bits.

**Did it work?** Only one phrase? Check `radio.send_number(secret)` is pushed in under the `for` line, not level with it. `undefined` in the message? One of your numbers is past the end of the codebook.

### Your turn: your own message
No code to copy this time. Change `message` to say something of your own: as long as you like, from the phrases in your codebook. Then add two new phrases to the codebook and use them (on **both** micro:bits: why?).

**Now flip to Blocks** and look at your program. Find the list of numbers and the loop. Which would you rather change the message in?

**Stuck?** Ask your partner first, then an assistant.

### Change it
- **Send it backwards:** `message.reverse()` on a line of its own, just before the `for`, turns the list round. Does it still make sense?
- **Send it three times**, in case of bad reception: a loop inside a loop. `for count in range(3):`, and the `for secret in message:` loop pushed in under it.
- **A different message on shake:** a second list, `sos = [7, 5]`, and an **on shake** that sends it. (Flip to Blocks, drag in **on shake**, and flip back, to get its lines.)

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for the next one: [a cipher, and spy radio](w4_spy_radio.md).
