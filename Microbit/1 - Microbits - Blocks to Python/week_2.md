# micro:bits: Blocks to Python
## Week 2: Radio and Clips
Week 2 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-2](https://mtg101.github.io/CCC/mb-btp-2)** ([TV version](https://mtg101.github.io/CCC/mb-btp-2/tv))

How every class works, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "I touch the banana but my partner's micro:bit doesn't play a note", not just "it's broken".

Today you work **in pairs**: two micro:bits talking by radio, and things clipped onto them with **crocodile clips**: a fruit piano, a strip of colour-changing lights and a door sensor. Then you join them together: a door alarm, a remote control...

### How to work in pairs
1. **Agree the plan and the test.** "We'll make button A send a 1, and we'll test it by pressing A and seeing a 1 on the other micro:bit."
2. **One of you builds it, the other tests it.** Then swap for the next thing.
3. **Stuck?** Talk to each other first. Still stuck? Work out together what to ask an assistant: "A sends, but nothing shows on the other one" gets a much better answer than "it's broken".

### Start here: send a message
Ask an assistant for your pair's **radio group number**. Only use your number, or you'll fill other people's screens!
- **on start** → **radio set group** (your number)
- **on button A pressed** → **radio send string** "hi"
- **on radio received** receivedString → **show string** receivedString (drag the orange `receivedString` out of the **on radio received** block)

The radio blocks are in **Radio**; **on button A pressed** is in **Input**, and **show string** in **Basic**.

![Two simulated micro:bits: pressing A on the top one sends "hi", and it scrolls across the other one's lights.](images/week_1/chat.gif)

![Two boxes. Group 1: you and your partner, whose micro:bits send each other messages. Group 2: another pair, who only hear each other.](ideas/radio_groups.png)

[Download](#download-it-to-your-microbit) the same code to both micro:bits, and press A. Then send numbers instead (**radio send number**), and show a different picture for each number.

### Today
Each one opens in a new tab. Take turns: one builds, one tests. **One of your micro:bits gets the fruit, the other the light strip:** they both use pin 1, so they can't share.
1. **[A fruit piano](tutorials/w2_fruit_piano.md):** fruit on crocodile clips becomes a piano, and you're part of the circuit.
2. **A light strip:** clip on a strip of 30 colour-changing lights. In the [light strip guide](christmas_lights.md#wiring-it-up), do **Wiring it up**, then **Step 1** (the whole strip red) and **Step 2** (a rainbow chase). An assistant will show you the three clips. Keep the **brightness at 40 or less**.

   ![The light strip wired to a micro:bit: a JST lead plugged onto the strip, and crocodile clips from pin 1 to its middle wire (green), 3V to the red wire and GND to the white wire. The strip's lights are lit in a rainbow of colours.](diagrams/xmas_microbit_power.png)

3. **[A door sensor](tutorials/w2_door_alarm.md):** a real alarm's door sensor on pin 2 (Steps 1 and 2): a tick when the magnet's close, a cross when it opens.
4. **Join them together:** use the radio to connect one partner's micro:bit to the other's lights, fruit or door sensor.
   - **[A door alarm](tutorials/w2_door_alarm.md#step-3-the-alarm):** open the box your sensor guards, and your partner's micro:bit sounds the siren.

     ![The door alarm in MakeCode's simulator: the top micro:bit shows a tick while its door sensor's shut, then a cross when the door opens, and the bottom one, its partner, shows a skull (a real one plays the siren too).](images/week_2/door_alarm.gif)

   - **A remote control:** button A on one micro:bit sends a number, and the other one's strip changes colour (1 for red, 2 for green...). The micro:bit with the strip needs **set strip** at the top of its **on start** (the [light strip guide](christmas_lights.md#step-1-light-it-up)'s Step 1), or its strip blocks show errors.
   - **Lights that hear a message:** the strip flashes when a message arrives (no faster than 3 flashes a second).
   - **A long-distance piano:** tapping your fruit sends the note's number (Middle C is 262, E is 330, G is 392), and your partner's micro:bit plays it (**on radio received** receivedNumber → **play tone** receivedNumber).
   - Your own idea!

### More
- **[More with clips](tutorials/w2_more_with_clips.md):** a human chain, what else conducts (a pencil line?), a pressure pad of card and foil (a doormat alarm), and a speaker or headphones on crocodile clips.
- **[More with radio](tutorials/w2_more_with_radio.md):** secret Morse code, a guard for your pencil case, a spy sensor, steering a light by tilting, and a double pair.
- **[More with the light strip](christmas_lights.md#step-3-more-patterns-to-try):** in the light strip guide, **Step 3** (twinkle, candy cane, fill up) and **Step 4** (switch between your patterns with the buttons, and a sparkle when you shake it). Then try its [stretch ideas](christmas_lights.md#stretch-ideas): lights that come on at dusk, music lights, a countdown...

### Download it to your micro:bit
Try it in the simulator first. Then plug your micro:bit in with the USB cable and click **Download**.
- **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps, click your micro:bit in the list, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
- **After that,** **Download** puts it straight on. Changed your code? Download it again.

### Before you go
- **Show your family** what you made at pickup: leave it running on your micro:bit.
- **Missed this class, or want to play at home?** [The finished projects](tutorials/w2_finished_projects.md): every project from this week, finished, to open in MakeCode. **Not in class:** you learn by building it, so if you're stuck, ask an assistant.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, take a photo of the **link**, or copy it onto paper. It opens in MakeCode at home, no account needed. Anyone with the link can see it, so don't put your full name, school or photo in it. More: [Keeping your projects](../saving.md).
- Unclip everything and put the strip, crocodile clips, door sensors, headphones and fruit back where an assistant says. Don't eat the fruit: lots of hands and clips have been on it!

### For families
- **What we did:** Your child sent radio messages between two micro:bits, made a fruit piano (fruit conducts a tiny, safe current from the micro:bit's own battery) and lit a colour light strip, all wired with crocodile clips.
- **At home:** Open their **Share** link, or [the finished projects](tutorials/w2_finished_projects.md). No micro:bit needed: every project runs in the editor's **simulator**, the picture of a micro:bit on screen. The [Christmas lights guide](christmas_lights.md) is a project to build at home with a grown-up.
- **Buying:** Want the bits? Not needed, but a **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack); for the lights, the [light strip](https://thepihut.com/products/m5stack-digital-rgb-led-weatherproof-strip-sk6812) (about £6 plus postage, The Pi Hut), [JST leads](https://www.amazon.co.uk/dp/B01DC0KIT2) to plug onto it (£11.99 for 10, Amazon; the wire ends need stripping) and [crocodile leads](https://kitronik.co.uk/products/2485-crocodile-leads-10pk-alligator-clips-with-150mm-leads) (£3.60 for 10, Kitronik). Prices checked December 2026.

---

[← Week 1](week_1.md) · [All weeks](students.md) · [Week 3 →](week_3.md)
