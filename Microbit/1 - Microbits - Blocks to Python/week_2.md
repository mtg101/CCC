# micro:bits: Blocks to Python
## Week 2: Alarming!
Week 2 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-2](https://mtg101.github.io/CCC/mb-btp-2)** ([TV version](https://mtg101.github.io/CCC/mb-btp-2/tv))

How every class works: [the course page](README.md#for-students-how-every-class-works).

**Alarming** means scary enough to make you jump. It's also what you're doing today: making alarms. You work **in pairs**, with two micro:bits talking by radio and sensors clipped onto them with **crocodile clips**.

**Coming up, at the end: a remote alarm.** A treasure box that knows when someone opens it, and tells you from across the room, with flashing lights and a siren.

### How to work in pairs
1. **Agree the plan and the test.** "We'll make button A send a 1, and we'll test it by pressing A and seeing a 1 on the other micro:bit."
2. **One of you builds it, the other tests it.** Then swap for the next thing.
3. **Stuck?** Talk to each other first. Still stuck? Work out together what to ask an assistant: say what you're trying to do and what happens instead. "I open the box, but my partner's micro:bit doesn't go off" gets a much better answer than "it's broken".

### Start here: send a message
Ask an assistant for your pair's **radio group number**. Only use your number, or you'll fill other people's screens!
- **on start** → **radio set group** (your number)
- **on button A pressed** → **radio send string** "hi" (a **string** is the programmers' word for text: letters on a string, like beads)
- **on radio received** receivedString → **show string** receivedString (drag the orange `receivedString` out of the **on radio received** block)

The radio blocks are in **Radio**; **on button A pressed** is in **Input**, and **show string** in **Basic**.

![Animation of two boxes. Your pair, on your group number: you press A, your micro:bit sends "hi" by radio, and it scrolls across your partner's lights. Another pair, on a different number: they send "yo", and only they see it.](ideas/radio_groups.gif)

[Download](#download-it-to-your-microbit) the same code to both micro:bits, and press A. Then send numbers instead (**radio send number**), and show a different picture for each number.

### Today: a remote alarm
**Someone keeps getting into your things.** Today you catch them. You'll build what real burglar alarms are made of: a treasure that knows when it's touched, a box that knows when it's opened, and a siren that goes off somewhere else, so the burglar doesn't even know they've been spotted. Then you make a sensor of your own: a pad that knows when it's stepped on.

One micro:bit is the **sensor**: it stays with your treasure box. The other is the **alarm**: it stays with you, and when the sensor's radio message arrives, it flashes a strip of lights and plays a siren. First two sensors, one at a time, then the alarm, then join them by radio. Last, a sensor you make yourself.

![A remote alarm. On the left, a sensor on crocodile clips: a door sensor (it goes off when it opens), a foil pressure pad (when it's pressed) or a touch. It's clipped to the sensor micro:bit, which sends "ALARM" by radio to the alarm micro:bit: that one shows a skull, plays a siren and flashes its light strip red.](ideas/remote_alarm.png)

Each one opens in a new tab. Do every step together: one builds, one tests, then swap. **Steps 1 and 2 are on one micro:bit (the sensor), step 3 on the other (the alarm):** the sensors and the light strip both clip onto the same gold strip, pin 1, so they can't share. **Get through steps 1 to 4:** that's your remote alarm. Step 5 is for when it works.
1. **[Treasure that knows it's touched](tutorials/w2_fruit_piano.md):** a touch sensor. Two crocodile clips play a note when they touch, then your fingers do it: you're part of the circuit!
2. **[A box that knows it's been opened](tutorials/w2_door_alarm.md):** a real burglar alarm's door sensor, on the lid (Steps 1 and 2): a tick while it's shut, a cross when it opens.
3. **[The siren and lights](tutorials/w2_remote_alarm.md):** the alarm, on your other micro:bit. Clip on a strip of 30 colour-changing lights, and make it flash red with a siren (Steps 1 and 2). Keep the **brightness at 40 or less**.
4. **[Catch the burglar](tutorials/w2_remote_alarm.md#step-3-join-them-by-radio):** join them by radio. Your partner opens the box, and the alarm goes off across the room (Steps 3 and 4). Then swap: can you get into theirs?
5. **[A pad that knows it's been stepped on](tutorials/w2_door_alarm.md#step-3-make-your-own-from-foil):** make your own sensor for your alarm, a pressure pad from folded card and kitchen foil (Step 3). It works the other way round: the door sensor goes off when it opens, your pad when its foils touch.

### More
**Finished fast?** The hard ones are at the bottom: both sensors at once, a secret off switch, and a voting machine.

- **[More for your alarm](tutorials/w2_remote_alarm.md#change-it):** a tilt alarm, for a burglar who picks up the micro:bit itself; an all clear when the lid shuts again; your own siren.
- **[More with clips](tutorials/w2_more_with_clips.md):** a human chain, what else conducts (a pencil line?), and a speaker or headphones on crocodile clips.
- **[Other ways to make an alarm](tutorials/w2_door_alarm.md#change-it):** your sensors work the other way round too: an alarm when a magnet arrives, or when foils come apart. And a tripwire! How many can you think of?
- **[A doormat alarm](tutorials/w2_more_with_clips.md#a-pressure-pad-a-doormat-alarm):** a bigger, flatter pressure pad. Hide it under a mat or a cushion, and nobody reaches your box without setting off the alarm.
- **For home: [sound and light alarms](tutorials/w2_remote_alarm.md#try-at-home-sound-and-light-alarms):** the micro:bit can hear a noise and see a drawer open. Too noisy and bright to test in class, but a good project at home.
- **More with the strip and the radio:**
  - **A remote control:** button A on one micro:bit sends a number, and the other one's strip changes colour (1 for red, 2 for green...).
  - **Lights that hear a message:** the strip flashes when any message arrives (no faster than 3 flashes a second).
  - **A long-distance piano:** each button or pin you touch sends a note's number (Middle C is 262, E is 330, G is 392), and your partner's micro:bit plays it (**on radio received** receivedNumber → **play tone** receivedNumber).
- **[More with the light strip](christmas_lights.md#step-3-more-patterns-to-try):** in the light strip guide, **Step 3** (twinkle, candy cane, fill up) and **Step 4** (switch between your patterns with the buttons, and a sparkle when you shake it). Then try its [stretch ideas](christmas_lights.md#stretch-ideas): lights that come on at dusk, music lights, a countdown...
- **[More with radio](tutorials/w2_more_with_radio.md):** secret Morse code, a guard for your pencil case, a spy sensor, and steering a light by tilting.
- **[Harder, for your alarm](tutorials/w2_remote_alarm.md#change-it):** both sensors at once, so the alarm tells you whether it was the pad or the box; and a secret off switch only you know (it needs a variable).
- **[A voting machine](tutorials/w2_more_with_radio.md#stretch-a-double-pair):** join up with another pair or two, and count everyone's votes by radio, with two variables. Or a band.
- **[A motion sensor for your alarm](tutorials/w2_motion_sensor.md):** it spots anyone who moves nearby, without them touching a thing. Ask an assistant or the teacher if the club's kit has a **motion sensor** today. If it does, you can try wiring one to your alarm, on a breadboard.
- **Your own idea?** Want to try something an assistant showed the class, or have an idea of your own about this week? Ask an assistant: tell them what you'd like to make.

### Download it to your micro:bit
Try it in the simulator first. Then plug your micro:bit in with the USB cable and click **Download**.
- **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps, click your micro:bit in the list, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
- **After that,** **Download** puts it straight on. Changed your code? Download it again.

### Before you go
- **Show your family** what you made at pickup: leave it running on your micro:bit.
- **Missed this class, or want to play at home?** [The finished projects](tutorials/w2_finished_projects.md): every project from this week, finished, to open in MakeCode. **Not in class:** you learn by building it, so if you're stuck, ask an assistant.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, take a photo of the **link**, or copy it onto paper. It opens in MakeCode at home, no account needed. Anyone with the link can see it, so don't put your full name, school or photo in it. More: [Keeping your projects](../saving.md).
- Unclip everything and put the strip, crocodile clips, door sensors and headphones back where an assistant says. Your pressure pad is yours to take home.

### For families
- **What we did:** Your child built a remote alarm with a partner: sensors on crocodile clips (their own fingers, a real door sensor, and a pressure pad they made from card and kitchen foil) on one micro:bit, which sets off a siren and a strip of lights on the other by radio. The current is tiny and safe, from the micro:bit's own battery.
- **At home:** Open their **Share** link, or [the finished projects](tutorials/w2_finished_projects.md). No micro:bit needed: every project runs in the editor's **simulator**, the picture of a micro:bit on screen. **Try at home:** [sound and light alarms](tutorials/w2_remote_alarm.md#try-at-home-sound-and-light-alarms) (a noise alarm, and one for a drawer that goes off when it opens), and [a fruit piano](tutorials/w2_fruit_piano.md#try-at-home-fruit), with a banana and two easy peelers (we don't use fruit in class). The pressure pad they made needs only card, kitchen foil, tape and two crocodile leads. The [Christmas lights guide](christmas_lights.md) is a project to build at home with a grown-up.
- **Want to buy the kit to try at home?**
  - **Two micro:bits** (the alarm needs a pair): the **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).
  - **A light strip:** the [M5Stack SK6812 strip](https://thepihut.com/products/m5stack-digital-rgb-led-weatherproof-strip-sk6812), about £6 plus postage, from The Pi Hut.
  - **Leads to plug onto the strip:** [JST leads](https://www.amazon.co.uk/dp/B01DC0KIT2), £11.99 for 10, from Amazon. The wire ends need stripping.
  - **Crocodile leads:** [a pack of 10](https://kitronik.co.uk/products/2485-crocodile-leads-10pk-alligator-clips-with-150mm-leads), £3.60, from Kitronik.
  - **Door sensors:** [MC-38 magnetic door switches, a pack of 5](https://www.amazon.co.uk/dp/B07Z63MFYC), £5.99, from Amazon.
  - **Card, kitchen foil and tape:** a cereal box and the kitchen drawer.
  - Prices checked December 2026.

---

[← Week 1](week_1.md) · [All weeks](README.md#the-six-weeks) · [Week 3 →](week_3.md)
