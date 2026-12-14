# micro:bits: Blocks to Python
## Week 1: Hello micro:bit
Week 1 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-1](https://mtg101.github.io/CCC/mb-btp-1)** ([TV version](https://mtg101.github.io/CCC/mb-btp-1/tv))

How every class works, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "I shake the micro:bit but no number comes up", not just "it's broken".

A micro:bit is a tiny real computer, with lights, buttons, sensors, a speaker and a radio. Today: a tour of everything it can do. Go at your own speed, and skip anything you've done before.

### Been here before?
Done a micro:bit class with us before? Skip to [Invent a machine](#invent-a-machine), or try the [games](#more-games-to-try) at the bottom.

### Getting started (an assistant will show you)
- **MakeCode** is where you write the code. It works like Scratch: find a block, drag it in. A tutorial's instructions are at the top: click **Next** to go on.
- **The simulator** is the pretend micro:bit on the left. It runs your code straight away. Click its **A** and **B** buttons to try them. Always try your code here first!
- **Download it to a real micro:bit:**
  1. Plug your micro:bit into the laptop with the USB cable.
  2. Click **Download**.
     - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
     - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
  3. Watch the light on the back flash. Now your code is on the real micro:bit!
  4. Plug in the battery pack, unplug the cable, and take it for a walk.
  5. Changed your code? Download it again.

### The tour
Start with number 1: it's your **quick win**. Then go in order, or skip around: it's up to you.
1. **Draw your own emoji:** [Flashing Heart](https://makecode.microbit.org/#tutorial:/projects/flashing-heart). Then draw your own picture instead: happy, sad, a cat...
2. **A name badge:** [Name Tag](https://makecode.microbit.org/#tutorial:/projects/name-tag). Scroll your name across the lights.
3. **Buttons and sounds:** [Smiley Buttons](https://makecode.microbit.org/#tutorial:/projects/smiley-buttons) shows a different face for each button. It has no sounds, so add them yourself: put a **play sound** or **play melody** block (in **Music**) with each face.
4. **Shake it:** [Dice](https://makecode.microbit.org/#tutorial:/projects/dice). Shaking is spotted by the **accelerometer**, a sensor that feels movement.
5. **More sensors:** pick any you like.
   - **Light:** [Light Level Meter](https://makecode.microbit.org/#tutorial:/projects/light-level-meter). Cover the micro:bit with your hand and watch the bars.
   - **Sound:** from **Input**, an **on loud sound** block with a **show icon** inside. Clap! (In the simulator, drag the sound slider up.) More: [Clap Lights](https://makecode.microbit.org/#tutorial:/projects/v2-clap-lights). Or make a **sound meter**: in a **forever**, **plot bar graph of** (in **Led**) **sound level** up to **255**. Sing, clap, whisper, and watch the bars.
   - **Touch:** from **Input**, an **on logo pressed** block with a **play sound** inside, then touch the gold logo. More: [Pet Hamster](https://makecode.microbit.org/#tutorial:/projects/v2-pet-hamster), a pet that giggles when you tickle it.
6. **Radio:** [Micro Chat](https://makecode.microbit.org/#tutorial:/projects/micro-chat). Send messages to a friend's micro:bit. Agree a **radio group** number first, and ask an assistant which numbers are free, so you don't fill other people's screens.
7. **Make a sound when a message arrives.** Work this one out yourself!

### Invent a machine
Join **three** things together with an **if**. One class invented this: cover the light sensor, then shout at it, and it rolls a dice. If you get a 6, it plays a tune! What will yours do?
- Some blocks to try: **if**, **light level**, **sound level**, **on shake**, **on logo pressed**, **pick random**, **play melody**.
- Plan it first: "when ___ happens, and ___, then ___".

### Change it
Whatever you made: what happens if you change *that number*? Can you make it happen on a *different* button, shake or touch? Twice? Forever? Only *sometimes*?

### More games to try
Finished the tour, or invented your machine? Each of these is a quick game. Pick any, and **change it** once it works.
- [Coin Flipper](https://makecode.microbit.org/#tutorial:/projects/coin-flipper): heads or tails, picked at random. Make the coin spin longer before it lands, and add a sound for each side.
- [Heads Guess!](https://makecode.microbit.org/#tutorial:/projects/heads-guess): hold it on your forehead and guess the word your friends act out. Tilt forward if you got it, back to pass.
- [7 Seconds](https://makecode.microbit.org/#tutorial:/projects/7-seconds): press the button when you think exactly 7 seconds have passed.
- [Hot Potato](https://makecode.microbit.org/#tutorial:/projects/hot-potato): pass it round (gently!) before it goes off. Needs the battery pack.
- [Step Counter](https://makecode.microbit.org/#tutorial:/projects/step-counter): put it in your sock and walk round the room. Needs the battery pack.
- [Rock Paper Scissors](https://makecode.microbit.org/#tutorial:/projects/rock-paper-scissors): long, but every step is easy. Then add lizard and Spock, or keep score: how many wins for you, how many for your friend?

**What's a variable?** Some of these use one. It's a box with a name that holds a number (or words). **set** puts something in the box. **change** adds to it. Ask yourself: what's in the box, and when does it change?

### Before you go
- **Show your family** what you made at pickup: leave it running on your micro:bit.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, about **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack). Everything we do in class also works in the simulator at home, for free.

---

[All weeks](students.md) · [Week 2 →](week_2.md)
