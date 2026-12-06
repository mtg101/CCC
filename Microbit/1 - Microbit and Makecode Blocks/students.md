# Intro to micro:bit
Make a tiny real computer do what you tell it!

- MakeCode (where we write the code): https://makecode.microbit.org/
- Quick top link: https://github.com/mtg101/CCC

## How every class works
1. **Quick win:** do this week's quick win as soon as you sit down. It takes 5 minutes.
2. **Pick a tutorial:** choose one from the menu. Easier ones are at the top.
3. **Change it:** when it works, change the *code* to make it do something different. Then try the next one!
4. **Try it in the simulator** on the left of MakeCode first, then **Download** to your micro:bit.

### How to ask for help
Tell us what you're trying to do, and what isn't working, like "I pressed A but the heart doesn't show on my micro:bit" rather than "it's broken it's broken". Good questions get good answers!

---

## Week 1: Hello micro:bit
### Getting started (a helper will show you)
- **MakeCode** is where you write the code. It works like Scratch: find a block, drag it in. The instructions are at the top: click **Next** to go on.
- **The simulator** is the pretend micro:bit on the left. It runs your code straight away. Click its **A** and **B** buttons to try them. Always try your code here first!
- **Download it to a real micro:bit:**
  1. Plug your micro:bit into the laptop with the USB cable.
  2. The first time, click the **...** next to **Download**, choose **Connect device**, and pick your micro:bit. After that, just click **Download**.
  3. Watch the light on the back flash. Now your code is on the real micro:bit!
  4. Plug in the battery pack, unplug the cable, and take it for a walk.
  5. Changed your code? Download it again.

### This week
- **Quick win:** [Flashing Heart](https://makecode.microbit.org/#tutorial:/projects/flashing-heart)
- **Menu:**
  - [Name Tag](https://makecode.microbit.org/#tutorial:/projects/name-tag)
  - [Smiley Buttons](https://makecode.microbit.org/#tutorial:/projects/smiley-buttons)
  - [Tug-of-LED](https://makecode.microbit.org/#tutorial:/projects/tug-of-led)
  - [7 Seconds](https://makecode.microbit.org/#tutorial:/projects/7-seconds)
  - [Snap the Dot](https://makecode.microbit.org/#tutorial:/projects/snap-the-dot)
- **Change it:** make the heart beat faster. Draw your own picture. What should button B do?
- **Challenge:** make an animation that plays when you press A.

## Week 2: Shake it, tilt it
- **Quick win:** [Dice](https://makecode.microbit.org/#tutorial:/projects/dice)
- **Menu:**
  - [Coin Flipper](https://makecode.microbit.org/#tutorial:/projects/coin-flipper)
  - [Level](https://makecode.microbit.org/#tutorial:/projects/level)
  - [Step Counter](https://makecode.microbit.org/#tutorial:/projects/step-counter)
  - [Rock Paper Scissors](https://makecode.microbit.org/#tutorial:/projects/rock-paper-scissors)
  - [Rock Paper Scissors V2](https://makecode.microbit.org/#tutorial:/projects/rock-paper-scissors-v2)
  - [Heads Guess!](https://makecode.microbit.org/#tutorial:/projects/heads-guess)
- **Change it:** make a 12-sided dice. Add lizard and Spock to rock paper scissors.
- **Challenge:** a magic 8-ball that gives a random answer when you shake it.

## Week 3: Sensors
- **Quick win:** build it yourself! **on button A pressed** → **show number** → **temperature**. Then make button B show the **light level**. Cover the micro:bit with your hand and press B again.
- **Menu:**
  - [Light Level Meter](https://makecode.microbit.org/#tutorial:/projects/light-level-meter)
  - [Love Meter](https://makecode.microbit.org/#tutorial:/projects/love-meter)
  - [Compass](https://makecode.microbit.org/#tutorial:/projects/compass)
  - [Clap Lights](https://makecode.microbit.org/#tutorial:/projects/v2-clap-lights)
  - [Blow Away](https://makecode.microbit.org/#tutorial:/projects/v2-blow-away)
  - [Magic Button Trick](https://makecode.microbit.org/#tutorial:/projects/magic-button-trick) (ask a helper for a magnet)
  - [Cat Napping](https://makecode.microbit.org/#tutorial:/projects/v2-cat-napping)
- **Change it:** make a night light: **if** it's dark, light up the screen, **else** clear it.
- **Challenge:** a thermometer that says too hot, too cold, or just right. Or an alarm for a dark box!

## Week 4: Make some noise
- **Quick win:** build it yourself! **on button A pressed** → **play melody**. Make button B play a different one.
- **Menu:**
  - [Pet Hamster](https://makecode.microbit.org/#tutorial:/projects/v2-pet-hamster)
  - [Countdown](https://makecode.microbit.org/#tutorial:/projects/v2-countdown)
  - [Dance to the Beat](https://makecode.microbit.org/#tutorial:/projects/v2-play-sound)
  - [Clap Lights](https://makecode.microbit.org/#tutorial:/projects/v2-clap-lights)
- **Change it:** write your own tune with **play tone**. Can a friend guess the song?
- **Challenge:** a light theremin: in a **forever** loop, **play tone** where the note comes from the **light level**. Wave your hand over it!

## Week 5: Radio
- **First:** get your group's **radio group number** from a helper. Only use your number!
- **Quick win:** build it yourself!
  - **on start** → **radio set group** (your number)
  - **on button A pressed** → **radio send string** "hi"
  - **on radio received** string → **show string**
  - Download to two micro:bits and press A.
- **Menu:**
  - [Mood Radio](https://makecode.microbit.org/projects/mood-radio) (build it in a new project)
  - [Micro Chat](https://makecode.microbit.org/#tutorial:/projects/micro-chat)
  - [Hot Potato](https://makecode.microbit.org/#tutorial:/projects/hot-potato)
  - [Morse Chat](https://makecode.microbit.org/#tutorial:/projects/v2-morse-chat)
- **Change it:** send a picture instead of words. Make it beep when a message arrives.
- **Challenge:** a voting machine: everyone votes with A or B, and one micro:bit counts the votes.
- **Peek at the code:** at the end, click the **Python** button at the top of MakeCode. It's the same radio program, written as text! That's what our next course, Microbit Blocks to Python, is all about.
- **Next week:** your micro:bit plugs into a breadboard and controls real lights!

## Week 6: Traffic lights and tree lights
- **Follow the guides:** [traffic_lights.md](traffic_lights.md), then [christmas_lights.md](christmas_lights.md)
- **Start with:** [Getting started](traffic_lights.md#getting-started-connecting-the-microbit-to-other-things): what the breakout and breadboard are, and how the holes are joined.
- **Quick win:** blink one LED on the breadboard (Step 1).
- **Main build:** red, amber and green lights in the real traffic light order.
- **Then:** connect a strip of colour-changing lights with crocodile clips and make a rainbow chase.
- **Challenge:** a pedestrian crossing, or traffic lights you control by radio!
- **No kit today?** Then it's the [Game Arcade](#week-6-backup-game-arcade) instead.


## Week 6 backup: Game Arcade
Only if there's no breadboard kit today. Make real games with everything you've learned!
- **Quick win:** build it yourself! **on start** → **set score to 0**. **on button A pressed** → **change score by 1** → **show number score**. **on shake** → **set score to 0**. How high can you get in 10 seconds?
- **Menu:**
  - [Tug-of-LED](https://makecode.microbit.org/#tutorial:/projects/tug-of-led)
  - [Hot Potato](https://makecode.microbit.org/#tutorial:/projects/hot-potato)
  - [7 Seconds](https://makecode.microbit.org/#tutorial:/projects/7-seconds)
  - [Snap the Dot](https://makecode.microbit.org/#tutorial:/projects/snap-the-dot)
  - [Crashy Bird](https://makecode.microbit.org/#tutorial:/projects/crashy-bird)
- **Change it:** make it get faster the longer you play. Add a winning sound and a losing sound. Show a high score.
- **Challenge:** invent your own game with a sensor or the radio: a reaction duel, a game where any noise loses, or a maze you steer by tilting.
---

## Want to keep going at home?
- You don't need your own micro:bit: everything works in the **simulator** on https://makecode.microbit.org/
- More tutorials: the MakeCode home page has loads more projects and games.
- Got a micro:bit as a present? Make your own Christmas tree (or other celebration) lights: [christmas_lights.md](christmas_lights.md)
- Music fans: try [Techno:bit](https://github.com/mtg101/Techno-bit) to make your own tracks.
- If your family wants to get a micro:bit (look for a **V2** with a speaker on the back):
  - https://kitronik.co.uk/collections/coding/microbit-and-accessories/bbc-microbit
  - https://thepihut.com/collections/micro-bit-kits-bundles
- Robots and add-ons:
  - https://kitronik.co.uk/collections/coding/microbit-and-accessories/accessories-for-the-bbc-micro-bit
  - https://thepihut.com/collections/bbc-micro-bit-robotics
