# micro:bits: Python Hackers
Hacking hardware: real circuits on a breadboard, coded in Python, made to do cool things: lights, buttons and knobs, a screen and a game controller. Then a robot that drives, follows roads and stops before it crashes. Then hacking the way you hear about on the news, and how to stop it: copying remote controls, hijacking a robot by radio, safe-cracking, a burglar alarm, secret codes, and spotting scams. All on the **BBC micro:bit** (BBC is the British Broadcasting Corporation, the TV and radio people: [why](../README.md#why-bbc)).

- The micro:bit Python editor (where we write the code): https://python.microbit.org/, the real Python you met at the end of Blocks to Python
- The starter, with the drivers for the screen, the robot and infrared (from Week 2): [hackers.hex](drivers/hackers.hex)
- Quick top link: https://github.com/mtg101/CCC

## How every class works
1. **Start here:** build this week's first circuit and type its code as soon as you sit down. It's on this week's page.
2. **Today:** a warm up, then the week's **big project**, in order. Each step opens its own page, and builds on the last. Under each step, **Talk about** is something to talk over with your partner before you move on: it's how you find out why it matters.
3. **Change it, then More:** when it works, change the *code* to make it do something different. Then try the week's More page: challenges, getting harder as you go down, and more than anyone can finish.
4. **Try it in the simulator** on the right of the editor first, then **Send to micro:bit**.

### Working in pairs
Every week. In Weeks 3 and 4 two pairs share a robot, taking turns.
1. **Agree the plan and the test:** "we'll wire the knob to pin 1, and test it by turning it and watching the colour change".
2. **One of you builds, the other types.** Then swap for the next step.
3. **Stuck?** Talk to each other first, then ask an assistant together.

### Hackers in the good sense
- **Hacking as exploring:** taking things apart, working out how they really work, and making them do something clever they weren't built for. That's what you do with the breadboard every week. And it's just cool to find out how things work: how a robot follows a road, how an alarm knows you're there, what a remote control says.
- **White-hat hacking:** breaking into things **with permission**, to find the holes and fix them before the crooks do. In Weeks 5 and 6 you learn how break-ins work, so you can stop them, like the white hats companies pay to test their security. (The crooks are the "black hats".) The one rule: **only ever break into your own things, or ones you've been asked to test.** Breaking into anyone else's lock, computer or messages is a crime, even "just to see".

## Python tips
- **Spaces at the start of a line matter.** Everything inside a `def`, `if` or `for` is pushed in by the same amount. The editor does it for you when you press Enter after a `:`.
- **Type a dot** after `pin0`, `oled` or `radio`, and a list of everything it can do pops up.
- **A red line under your code?** Hover over it to see what's wrong. Usually it's a missing `:` or `)`, or a capital letter.
- **It stopped with an error?** The simulator (or **Show serial**, with the cable in) says which line. Read the last line of the message first.
- **"No module named oled"?** Open [the starter](drivers/hackers.hex) first (on the editor's **Home** page: **Import**, `hackers.hex`), then type your code.
- **See what the micro:bit sees:** `print("knob", knob)` sends it to the laptop. Click **Show serial** under the simulator to see it, from the simulator or your real micro:bit (cable in).

## Breadboard tips
- **Unplug the USB cable before you change any wires.** Plug it back in when you're done.
- **LEDs only work one way round.** Long leg towards the pin, short leg (the flat side) towards 0V.
- **One hole out is the most common mistake.** Check each leg and wire against the diagram, hole by hole: **h3** means row h, column 3. Big circuits are drawn step by step: the faded wires are already in, and the glowing ones are this step's.
- **Never wire 3V straight to 0V** with nothing in between.
- **Not working? Circuit or code?** Check the code with `print` in the simulator. Check the circuit with a tiny program you know works, like the Week 1 blink. Then you know where to look.
- At the end, put every part back in the kit box, so it's all there next week.

### How to ask for help
Tell us what you're trying to do, and what isn't working, like "the LED should go green when I press the button, but nothing happens" rather than "it's broken". Good questions get good answers!

---

## The weeks
Each week has its own page. Open this week's one in class (an assistant will show the short link on the TV).

1. [Lights, Buttons and Knobs](week_1.md): **mtg101.github.io/CCC/mb-hack-1**
2. [A Screen of Your Own](week_2.md): **mtg101.github.io/CCC/mb-hack-2**
3. [Robots: Make It Move](week_3.md): **mtg101.github.io/CCC/mb-hack-3**
4. [Robots: Follow the Road](week_4.md): **mtg101.github.io/CCC/mb-hack-4**
5. [Remote Control Hacking](week_5.md): **mtg101.github.io/CCC/mb-hack-5**
6. [Alarms, Scams and Secret Codes](week_6.md): **mtg101.github.io/CCC/mb-hack-6**

**[Staying safe: scams, tricks and a family password](staying_safe.md)** (**mtg101.github.io/CCC/mb-hack-safe**): the tricks crooks use on people, online and off, how to spot them, who to tell, and how to set up a family password. Read it with your family.

---

## Want to keep going at home?
- **Carry on with your class projects:** python.microbit.org has no share links, so before you go, paste your code into our **take-your-code-home page**, [mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code), and scan the QR code it makes with a phone. Nothing is uploaded: your code is inside the link. At home, open the link on a computer: it shows your code, and says to start from [the starter](drivers/hackers.hex) if it uses the drivers. Step by step: [Keeping your projects](../saving.md#the-microbit-python-editor-pythonmicrobitorg-take-your-code-home).
- You don't need your own micro:bit: the **simulator** on https://python.microbit.org/ is free (it prints what would be on the screen).
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, about **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).
- For circuits too, add a breakout board and a starter pack of LEDs, resistors and buttons:
  - https://kitronik.co.uk/collections/coding/microbit-and-accessories/accessories-for-the-bbc-micro-bit
  - https://thepihut.com/collections/micro-bit-kits-bundles
- **A robot of your own:** the one we use is the [Keyestudio Smart Robot Car (KS4036F)](https://www.amazon.co.uk/dp/B0BY43BB3F), about £28 (December 2026), plus 3 AAA batteries. Put [our robot driver](drivers/robot.py) in a project (it's in [the starter](drivers/hackers.hex)) and the Week 3 and 4 code runs on it.
