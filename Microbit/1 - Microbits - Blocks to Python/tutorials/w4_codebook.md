# Week 4 · micro:bits: Blocks to Python
## A codebook, two ways
Spies don't send "Meet at the gate" over the radio: anyone could be listening. They use a **codebook**: a list of secret phrases, each with a number, that both spies have a copy of. They send only the **number**, and only someone with the same codebook knows what it means.

**Meet Alice, Bob and Eve.** People who make and break codes for a living (**cryptographers**) always tell the story with the same three names: **Alice** sends the message, **Bob** receives it, and **Eve** is listening in (an **eavesdropper**). Today you'll be all three. In pairs: one of you makes it in **Blocks**, the other in **Python**, each on your own laptop, in a **New Project** in MakeCode: https://makecode.microbit.org/. It's not a race between you: take your time. The difference shows up when you **change** it.

![Animation of how a codebook works. Before their missions, Alice (you) and Bob (your partner) each took a copy of the same codebook, a numbered list of secret phrases. On the mission, Alice picks number 2 and sends only the 2 by radio; Bob's micro:bit looks up number 2 and shows "Meet at the gate". Eve, listening in, hears just a 2, which means nothing without the codebook.](../ideas/codebook.gif)

**How it works:** press **A** to pick a number. Press **B** to send it. Your partner's micro:bit looks the number up in its codebook, and scrolls the phrase. Your two micro:bits will talk to each other, one made in Blocks and one in Python: so you need the **same phrases, in the same order**, and the same **radio group** (your pair's number, from an assistant).

### The codebook's numbers
A **list** holds lots of things, in order, under one name. In Python it's in square brackets `[ ]`, with commas between the things. In Blocks, a list is called an **array**: it's the same thing. Each thing has a number saying where it is, and the numbers start at 0:

| | `"Yes"` | `"No"` | `"Meet at the gate"` | `"Watch the gate"` | `"Hide it by the gate"` | `"Run!"` |
|---|---|---|---|---|---|---|
| Its number | 0 | 1 | 2 | 3 | 4 | 5 |

So a codebook of 6 phrases is numbered 0 to 5. `len(codebook)` is how many things are in the list.

### Blocks
1. In **on start**: from **Arrays**, **set text list to array of "a" "b" "c"**. Rename `text list` to `codebook` (click the name, **Rename variable**). Type the six phrases from the table into the boxes, in order: click the **+** for more boxes.
2. Still in **on start**: make a variable called `code` (in **Variables**) and **set code to 0**. Then **radio set group** (your pair's number).
3. **On button A pressed** → **change code by 1**. Then an **if** (in **Logic**): **if code > 5 then** → **set code to 0**. Then **show number** code. (Why 5? Look at the table.)
4. **On button B pressed** → **radio send number** code.
5. **On radio received** receivedNumber → **show string**. Into it, drag **get value at 0** (in **Arrays**): its first box says **codebook**, and drag `receivedNumber` onto the 0.

### Python
Switch to **Python** (the switch at the top: if it says **JavaScript**, click the arrow ▾ and pick **Python**). Type this, with your pair's group number where it says 1. You can carry on onto a new line after any comma:

```python
codebook = ["Yes", "No", "Meet at the gate", "Watch the gate",
            "Hide it by the gate", "Run!"]
code = 0
radio.set_group(1)

def on_button_pressed_a():
    global code
    code += 1
    if code >= len(codebook):
        code = 0
    basic.show_number(code)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    radio.send_number(code)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_received_number(receivedNumber):
    basic.show_string(codebook[receivedNumber])
radio.on_received_number(on_received_number)
```

**Reading it:** `code += 1` means "add 1 to `code`". `if code >= len(codebook):` means "if `code` has gone past the end of the codebook", and then it goes back to 0. `receivedNumber`, in the brackets of the `def`, is a box the radio fills for you with the number that arrived: the orange `receivedNumber` you dragged out of the block in Week 2. So `codebook[receivedNumber]` gets the phrase with that number. `global code` is from Week 3: it lets the function change the `code` box.

### Try it
In the simulator, a second micro:bit appears as soon as you send: press **A** twice, then **B**, and the other one scrolls "Meet at the gate". Then [download it](../week_4.md#download-it-to-your-microbit), each to your own micro:bit, and send each other secrets. Does the Blocks one understand the Python one?

**Did it work?** Nothing arrives: the same group number on both? The wrong phrase: are your two codebooks in the same order?

### Compare: now change it
Your codebook's too small. Both of you **add 4 more phrases**, the same four, in the same order: "All clear", "Help!", "Tonight", "Trust nobody".
- **Blocks:** click **+** four times, type each phrase, then find **if code > 5** and change it to 9. Forget that last bit, and you can never send your new phrases.
- **Python:** type the 4 phrases into the list. That's it: `len(codebook)` counts them for you.

**Predict first:** Blocks partner, before you change the 5 to 9: which phrases can you send? Press **A** lots of times and see, then change it.

### The gate's being watched!
Your spymaster says: never meet at the gate again. Every "gate" in the codebook must become "library". **Swap first:** whoever did Blocks does Python now, on the other laptop. (Staying in Blocks? Stay where you are: your partner does the Python again.)
- **Blocks:** find every box with "gate" in it, and retype it.
- **Python:** press **Ctrl+H** (find and replace). Find `gate`, replace with `library`, and click **Replace all** (the last button on the replace line).

![MakeCode's find and replace box over the codebook's Python: find gate, replace with library, every gate in the codebook highlighted, and the Replace all button at the end of the replace line.](../images/week_4/find_replace_gate.png)

**The score:** Blocks needed a change for every phrase, one box at a time (miss one and a spy goes to the gate). Python needed **one**, however long the codebook. A real codebook has hundreds of phrases, and spies change them all the time. That's why spies type, and programmers too: changing typed code is quick, and the computer does the counting.

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for the next one: [a whole message](w4_secret_message.md).
