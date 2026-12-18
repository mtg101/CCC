# Introduction to Block Code
A 6-week course for students new to making computers do what they're told. 

All classes: https://github.com/mtg101/CCC/tree/main/Scratch%202026-11

## Class 6 - December 19th
**Short link to this page: [mtg101.github.io/CCC/nov26-6](https://mtg101.github.io/CCC/nov26-6)** ([TV version](https://mtg101.github.io/CCC/nov26-6/tv))


### Title: Happy Holidays!
Let's make our own animated scenes in Scratch showing how we all celebrate winter in different ways, and then show them to our families when they pick us up. 

### Goal 1: Make an animated winter celebration scene
- start with a blank new project and create a winter celebration scene: https://scratch.mit.edu/
- start with a background, then add sprites for people and objects, probably some food :)
- add a winter tune with Scratch's **Music** blocks (click **Add Extension** at the bottom left to find them)
- not sure what to make? Pick one of these:
    - **a digital Christmas card:** a winter backdrop, snowflakes that `glide` down the screen, and a message that pops up with `say`
    - **an animated menorah:** draw candles that each have an unlit and a lit costume, and `switch costume` to light one each time you click
    - **Diwali lights:** a row of diya lamps that twinkle by changing colour with `change color effect`
    - **a Christmas tree:** lights that flash in different colours, and presents that open when you click them
    - **a winter feast:** a table of your family's favourite food, where each dish says what it is when you click it
    - **a snowy day:** a snowman, people in hats and scarves, and snow falling from the sky
- make the scene interactive
    - can you change the colour of lights by clicking them?
    - can people in the scene say things when you click on them?

### Goal 2: Make a winter tune: the Techno:bit tracker
Remember the music demo last week using lots of micro:bits? Now you can make your own winter tune on a web page, and play it on a single micro:bit! When you code a micro:bit with blocks (like MakeCode last week), it can only play one sound at a time. The tracker's player is written in **MicroPython**, a kind of Python, which can mix **4 sounds** together: so one micro:bit plays all the parts of your song at once, the drums, the bass and the tune.
1. Open the **Techno:bit tracker: [mtg101.github.io/Techno-bit/tracker](https://mtg101.github.io/Techno-bit/tracker/)** in a new tab.
2. Click **Examples** at the top and pick a winter song: **Jingle Bells**, **Deck the Halls**, **We Wish You a Merry Christmas**, **Carol of the Bells**, **The Skaters' Waltz** or **Maoz Tzur** (a Hanukkah song). Press **▶ Song** to hear it.
3. **Want to make your own?** Press **▶ Show me** (top left) and watch it make a little song in front of you, key by key. Your song is safe: it comes back afterwards.
4. Make it your own: change some notes, try a different instrument, add drums. Not sure how? Click **? Help** at the top left.
5. **Download it to a micro:bit**, like we did with MakeCode last week:
    - Get a micro:bit and a USB cable from an assistant, and plug the micro:bit into your laptop.
    - In the tracker, press **Send to micro:bit**.
    - The first time, a box pops up at the top of the browser: click **BBC micro:bit CMSIS-DAP** (that's your micro:bit), then **Connect**.
    - The light on the back of the micro:bit flashes while your song downloads, then it plays straight away (**A** pauses it, **B** stops it).
    - Changed your song? Press **Send to micro:bit** again: no box this time.
    - **Doesn't work?** Check the cable's pushed in at both ends, and you're in Chrome or Edge. Still stuck? Press **Download .hex**, open the laptop's file explorer, and drag the file onto the **MICROBIT** drive. Ask an assistant if you're not sure how. (More help: [connecting your micro:bit](../Microbit/connecting.md#if-it-doesnt-work).)
6. **Teacher extras:** once you've made your own tune, the teacher might have other parts to connect to your micro:bit. Want to try them yourself, here or at home? **[How to wire them up](../Microbit/techno_bit_extras.md)**.
    - **A loudspeaker:** four notes at once on the micro:bit's tiny speaker is very quiet
        - if the teacher has a loudspeaker or headphones they can show you how to connect it to the micro:bit with crocodile clips
    - **A tiny screen:** the tracker can show the four sounds as moving pictures on a tiny screen
        - if the teacher has a micro:bit wired up to a tiny OLED screen they can show you how that works too!
    - **A light strip:** the tracker can make a strip of lights flash and change colour along with your music
        - if the teacher has a light strip on crocodile clips they can show you how to light up your song!

### Before you go
- show your scene and your tune to your family when they pick you up
    - and talk to them about the ways that other people celebrate
    - do you have any special family celebrations that have been passed down?
- then give your micro:bit and its cable back to an assistant: they stay at the club
- want to keep working on your tracker song at home? Ask the teacher before you go

### How to ask for help
If you get stuck, ask for help. When you ask, it helps if you tell us what you're trying to do, and what isn't working, like 'my snowflakes glide down once and then stop, but I want them to keep falling', or 'I pressed Send to micro:bit but no box popped up', rather than just shouting 'it's broken it's broken'.

