# Week 4 · micro:bits: Blocks to Python
## Spy on a remote control
**Only if the club's kit has an infrared receiver today: ask an assistant or the teacher first.** A remote control talks in a secret code too: flashes of light you can't see. Build a spy's ear for it, read each button's secret number, and make a lock that only opens for the right button. It's built on a **breadboard**, a board full of holes that holds parts and wires without any glue. Back to [Week 4](../week_4.md).

![Wiring diagram: a micro:bit plugged into a breakout board above a breadboard. An infrared receiver stands with its three legs in f10, f11 and f12, labelled OUT, GND and VCC, its dome facing out. A green wire from pin 8 to j10, a black wire from 0V to j11, and a red wire from 3V to j12.](../diagrams/ir_receiver.png)

**You need:** one of the club's breadboards, with its breakout board and wires; an **infrared receiver** (a small black part with a dome on its front and three legs); and a **remote control** (the light strip's, or the robot's).

**How it works:** press a button, and a tiny light at the front of the remote flashes a pattern, far too fast to see, in **infrared**: light our eyes can't see at all. Every button has its own pattern, like every phrase in your codebook has its own number. The remote doesn't hide it: it shouts it across the room, to anyone who's listening.

### Step 1: see the invisible
Point the remote at a phone's camera and press a button. **Predict first:** what will the camera see? (No phone? Ask an assistant to show you.)

A camera can see infrared, even though you can't. No flash on the screen? Try the camera on the front of the phone.

### Step 2: build it
1. Push your micro:bit into the slot on the **breakout board** (the black board with a row of metal pins, beside the breadboard), lights facing you. Every pin has its own metal pin, with its number under it. (GND is called **0V** on this board.) **Two kinds of wire:** from one of these pins to a hole, use a wire with a **socket** on one end (it pushes onto the pin) and a **pin** on the other. From hole to hole, a wire with a pin on both ends. **Leave its cable unplugged** until the wires are checked.
2. **Find the holes:** every hole has a name, a letter and a number, like **f10**. Each numbered line of five holes (f to j) is joined inside, so a wire in **j10** is joined to a leg in **f10**.
3. Push the receiver's three legs into **f10**, **f11** and **f12**, its dome facing away from the micro:bit. With the dome facing you, the legs go **OUT**, **GND**, **VCC**.
4. Three wires: pin **8** → **j10** (OUT), **0V** → **j11** (GND), **3V** → **j12** (VCC, its power).
5. **Ask an assistant to check your wires** before you plug the cable in. Power the wrong way round can break the receiver.

### Step 3: listen in
MakeCode doesn't know about infrared. So you add an **extension**: extra blocks somebody else has written.

1. In a **New Project**, click **Extensions** (in the blocks list). Paste `https://github.com/keyestudio2019/MiniCar` into the search box (the whole address) and press Enter, then click **Mini Car**. (MakeCode says it's "not endorsed by Microsoft": that's normal for a maker's own blocks.) It's a robot's extension, and it brings the blocks we want with it: a new group called **IrRemote**.
2. Into **on start**, drag **connect IR receiver at** (in **IrRemote**). This block tells the micro:bit which pin to listen on. Your receiver's **OUT** wire goes to pin **8**, so click the block's dropdown (it starts on **P0**) and pick **P8**. Then add **show icon**, a happy face, so you know it's running.
3. Make a variable called **button**. Into **forever**: **set button to** the round **IR button** block (the one with no dropdown: it's the number of the button being pressed, or 0 for none).
4. Under it, an **if**: **button ≠ 0**, then **show number** button.
5. **Predict first:** will two different buttons give the same number? Will the same button always give the same one?
6. [Download it](#download-it-to-your-microbit). Point the remote at the receiver's dome and press a button. **Did it work?** A number scrolls past. Wait for it to finish before you press the next one: the micro:bit isn't listening while it scrolls.
   - **Nothing?** Did Step 1 work for this remote (is its battery in, with the plastic tab pulled out)? Is the wire from pin 8 in line with the receiver's **OUT** leg? Does **connect IR receiver at** say **P8**?
7. **Flip to Python** and find your blocks:

```python
button = 0
irRemote.connect_infrared(DigitalPin.P8)
basic.show_icon(IconNames.HAPPY)

def on_forever():
    global button
    button = irRemote.return_ir_button()
    if button != 0:
        basic.show_number(button)
basic.forever(on_forever)
```

8. **Make the remote's codebook:** on paper, write each button and its number. ON, OFF, the colours... You never opened the remote, and nobody told you its code. You just listened.

### Step 4: a lock for one secret button
Pick one button from your codebook, and don't tell your partner which.

1. Change **on start**'s icon to a cross (**No**).
2. In **forever**, take out the **if** and put in an **if then else**. Click its **+** once, then its **−** on the last part, so it reads **if**, **else if**.
   - **if** button **=** your secret number: **show icon**, the diamond. The treasure!
   - **else if** button **≠ 0**: **show icon**, the cross.
3. [Download it](#download-it-to-your-microbit). Hand your partner the remote. How many tries to find the button?

In Python, with **70** as the secret number (use yours):

```python
button = 0
irRemote.connect_infrared(DigitalPin.P8)
basic.show_icon(IconNames.NO)

def on_forever():
    global button
    button = irRemote.return_ir_button()
    if button == 70:
        basic.show_icon(IconNames.DIAMOND)
    elif button != 0:
        basic.show_icon(IconNames.NO)
basic.forever(on_forever)
```

**Is it a good lock?** A remote has about 20 buttons, so 20 tries opens it. And a spy who was listening, like you in Step 3, needs no tries at all: they heard the number the first time you used it. That's why a car key doesn't send the same code twice: its code changes every press, and only the car knows what comes next.

### Change it
- **A secret knock:** three buttons, in the right order. You need a variable, **step**, that starts at 0 and goes up by 1 for each right button, and back to 0 for a wrong one. The diamond shows when step reaches 3. How many tries would that take to guess?
- **Another remote:** does the robot's remote give numbers too? One from home? (Some speak a different code, and give nothing.) Do two remotes ever share a number?
- **Round corners:** radio goes through walls. Does infrared? Try it through paper, through your hand, and bounced off the ceiling or a wall.
- **How far?** Step back until it stops hearing you. Does it matter where you point?
- **Send it on by radio:** when a number arrives, **radio send number** button, and your partner's micro:bit shows it. Now your spy's ear works from across the room.

### Download it to your micro:bit
Click **Download**. Paired before? It goes straight on. If not, follow MakeCode's steps: [Connecting your micro:bit](../../connecting.md).

**Before you go:** take the receiver and wires out, and give the breadboard, the receiver and the remote back to an assistant.

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for the next one.
