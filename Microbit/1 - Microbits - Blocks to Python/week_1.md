# micro:bits: Blocks to Python
## Week 1: Hello micro:bit
Week 1 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-1](https://mtg101.github.io/CCC/mb-btp-1)** ([TV version](https://mtg101.github.io/CCC/mb-btp-1/tv))

How every class works: [the course page](README.md#for-students-how-every-class-works).

**Asking for help?** Say what you're trying to do and what happens instead, like "I shake the micro:bit but no number comes up", not just "it's broken".

A micro:bit is a tiny real computer, with lights, buttons, sensors, a speaker and a radio. Today: find out what it can do, then invent your own machine.

### Getting started (an assistant will show you)
- **MakeCode** is where you write the code. It works like Scratch: find a block, drag it in. A tutorial's instructions are at the top: click **Next** to go on.
- **The simulator** is the pretend micro:bit on the left. It runs your code straight away. Click its **A** and **B** buttons to try them. Always try your code here first!
- **Download it to a real micro:bit:** plug it into the laptop with the USB cable, and click **Download**.
  - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps, click your micro:bit in the list, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
  - **After that,** **Download** puts it straight on (watch the light on the back flash). Changed your code? Download it again.
  - Battery pack on, cable out: take it for a walk.

### Start here: a flashing heart
[Flashing Heart](https://makecode.microbit.org/#tutorial:/projects/flashing-heart). Then draw your own picture instead (happy, sad, a cat...) and [download it to your micro:bit](#getting-started-an-assistant-will-show-you).

![The simulator's micro:bit showing a red heart on its lights.](images/week_1/heart.png)

### Today
Each link opens a MakeCode tutorial in a new tab. Try everything in the simulator first (a slider for each sensor appears once your code uses it), then [download it to your micro:bit](#getting-started-an-assistant-will-show-you).
1. **The tour:** what the micro:bit can do. Go in order, or skip around. **Done a micro:bit class with us before?** You've done the tour: skip to step 2.
   - **A name badge:** [Name Tag](https://makecode.microbit.org/#tutorial:/projects/name-tag). Scroll your **first name** (or a nickname).
   - **Buttons and sounds:** [Smiley Buttons](https://makecode.microbit.org/#tutorial:/projects/smiley-buttons), then add a **play sound** (in **Music**) with each face.
   - **Shake it:** [Dice](https://makecode.microbit.org/#tutorial:/projects/dice). The **accelerometer** feels movement. In the simulator, click **SHAKE**.
   - **Light:** [Light Level Meter](https://makecode.microbit.org/#tutorial:/projects/light-level-meter). Cover it with your hand.
   - **Sound:** an **on loud sound** block (in **Input**) with a **show icon** inside. Clap! More: [Clap Lights](https://makecode.microbit.org/#tutorial:/projects/v2-clap-lights).
   - **Touch:** an **on logo pressed** block with a **play sound** inside, then touch the gold logo. More: [Pet Hamster](https://makecode.microbit.org/#tutorial:/projects/v2-pet-hamster).
   - **Radio:** [Micro Chat](https://makecode.microbit.org/#tutorial:/projects/micro-chat), messages to a friend's micro:bit. You both need the same **radio group** number (like a walkie-talkie channel): ask an assistant which one. Then work out how to make a sound when a message arrives.
2. **Invent a machine:** join **three** things together with an **if** (in **Logic**: it only runs what's inside when something is true). One class made this: cover the lights, shout at it, and it rolls a dice; a 6 plays a tune! Start a **New Project**.
   - **Plan it first:** "when ___ happens, and ___, then ___".
   - **Blocks to try:** **light level**, **sound level**, **temperature**, **on shake**, **on logo pressed** (in **Input**), **pick random** (in **Math**), **play melody** (in **Music**). Checking a sensor? Use the **0 < 0** block (in **Logic**, under Comparison): drop **light level** into one side, type a number in the other, and put it in the **if**. Put the **if** inside a **forever**, so it keeps checking.
   - **Stuck for an idea?** A **night light** (dark: light up; light: clear). A **grumpy thermometer** (press A for the temperature; too hot, a sad face). A **clap counter** (each clap adds 1 to a **variable**, a named box for a number, from **Variables**; A shows it). A **mood dice** (shake for a random face and sound).
3. **Change it:** whatever you made, what happens if you change *that number*? Can you make it happen on a *different* button? Only *sometimes*?

### More
**Finished fast, or done a micro:bit class with us before?** The hard ones are at the bottom: **A machine across two micro:bits**, **Make it a game**, and Rock Paper Scissors with a score.

Quick games, easier ones first: pick any, and **change it** once it works.
- [Coin Flipper](https://makecode.microbit.org/#tutorial:/projects/coin-flipper): heads or tails, picked at random. Make the coin spin longer before it lands, and add a sound for each side.
- [Step Counter](https://makecode.microbit.org/#tutorial:/projects/step-counter): put it in your sock and walk round the room. Needs the battery pack.
- [Hot Potato](https://makecode.microbit.org/#tutorial:/projects/hot-potato): pass it round (gently!) before it goes off. Needs the battery pack.
- [7 Seconds](https://makecode.microbit.org/#tutorial:/projects/7-seconds): press the button when you think exactly 7 seconds have passed.
- [Heads Guess!](https://makecode.microbit.org/#tutorial:/projects/heads-guess): hold it on your forehead and guess the word your friends act out. Tilt forward if you got it, back to pass.
- [Rock Paper Scissors](https://makecode.microbit.org/#tutorial:/projects/rock-paper-scissors): long, but every step is easy. Then add lizard and Spock, or keep score: how many wins for you, how many for your friend?
- **A machine across two micro:bits:** with a partner, your sensor sets off **their** micro:bit by radio. Yours does **radio send number** (in **Radio**) when it's shaken, goes dark or hears a clap. Theirs has **on radio received**, with a picture and a sound inside. Both need **radio set group** in **on start**, with the same number, as in [Micro Chat](https://makecode.microbit.org/#tutorial:/projects/micro-chat): ask an assistant which one. Then make it work both ways.
- **Make it a game:** give your machine a score, and a way to lose. A **variable** called `score` (in **Variables**) goes up by 1 each time you get it right. Get it wrong, and it shows your score and starts again from 0. One idea: guess whether the next dice roll will be higher (A) or lower (B). Make it a game of guessing or remembering, not of speed.
- **Your own idea?** Want to try something an assistant showed the class, or have an idea of your own about this week? Ask an assistant: tell them what you'd like to make.

### Before you go
- **Show your family** what you made at pickup: leave it running on your micro:bit.
- **Missed this class, or want to play at home?** [The finished projects](tutorials/w1_finished_projects.md): every project from this week, finished, to open in MakeCode. **Not in class:** you learn by building it, so if you're stuck, ask an assistant.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, take a photo of the **link**, or copy it onto paper. It opens in MakeCode at home, no account needed. Anyone with the link can see it, so don't put your full name, school or photo in it. More: [Keeping your projects](../saving.md).
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, about **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack). Everything we do in class also works in the simulator at home, for free.

### For families
- **What we did:** Your child toured the micro:bit's sensors (buttons, light, sound, temperature, tilt and touch) and made quick games with them in MakeCode Blocks, where code is built from blocks like a jigsaw.
- **At home:** Open their **Share** link (the QR code they scanned) at [makecode.microbit.org](https://makecode.microbit.org/), or start from [the finished projects](tutorials/w1_finished_projects.md). No micro:bit needed: every project runs in the editor's **simulator**, the picture of a micro:bit on screen.
- **Want to buy the kit to try at home?**
  - **A micro:bit:** the **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).

---

[All weeks](README.md#the-six-weeks) · [Week 2 →](week_2.md)
