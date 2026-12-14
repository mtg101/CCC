# micro:bits: Blocks to Python
## Week 2: Radio and Clips
Week 2 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-2](https://mtg101.github.io/CCC/mb-btp-2)** ([TV version](https://mtg101.github.io/CCC/mb-btp-2/tv))

How every class works, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "I touch the banana but my partner's micro:bit doesn't play a note", not just "it's broken".

Today you work **in pairs**: two micro:bits talking by radio, and things clipped onto them with **crocodile clips**: a fruit piano and a strip of colour-changing lights. Then you join them together.

### How to work in pairs
1. **Agree the plan and the test.** "We'll make button A send a 1, and we'll test it by pressing A and seeing a 1 on the other micro:bit."
2. **One of you builds it, the other tests it.** Then swap for the next thing.
3. **Stuck?** Talk to each other first. Still stuck? Work out together what to ask an assistant: "A sends, but nothing shows on the other one" gets a much better answer than "it's broken".

### Quick win: send a message
Ask an assistant for your pair's **radio group number**. Only use your number, or you'll fill other people's screens!
- **on start** → **radio set group** (your number)
- **on button A pressed** → **radio send string** "hi"
- **on radio received** receivedString → **show string** receivedString

![Two boxes. Group 1: you and your partner, whose micro:bits send each other messages. Group 2: another pair, who only hear each other.](ideas/radio_groups.png)

Put the same code on both micro:bits and press A. Then send pictures, or numbers, instead.

### Then: a fruit piano
Fruit conducts electricity, so it can be a button!

**Clipping onto fruit:** clip one end of the lead onto the micro:bit's pin, as usual. At the other end, squeeze the clip open and let it bite the fruit's **skin**: a fold of orange peel you've pinched up, or the banana's peel near its stalk. The teeth only need to dig into the skin. Don't push anything into the fruit. If a clip keeps slipping off, try a different spot.

1. Clip a crocodile lead from **GND** to an **orange**, and hold the orange in one hand.
2. Clip a lead from **pin 1** to the **banana**, and one from **pin 2** to the other orange.

   ![The fruit piano: crocodile clips from the micro:bit's pin 1 to a banana, pin 2 to an orange, and GND to an orange you hold in one hand](diagrams/fruit_piano.png)

3. Code it: **on pin P1 pressed** → **play tone Middle C**. **On pin P2 pressed** → **play tone Middle E**. And for a third note, **on logo pressed** → **play tone Middle G**.
4. Hold the GND orange and tap the banana or the other orange. Music!

**Why does it work? You're part of the circuit!** A tiny electric current goes from the pin into the banana, through your finger, up your arm, across your body, down your other arm, into the GND orange and back to the micro:bit. It's far too small to feel. Let go of the GND orange and the circuit is broken, so nothing plays. (The gold logo is different: it feels your finger without needing GND.)

**Change it:** play a short tune instead of one note. Make each fruit show a picture too.

### Try it: a speaker or headphones on crocodile clips
The micro:bit sends its sound out of **pin 0** as well as its own little speaker. So you can clip on something louder, or quieter! An assistant has a **big speaker** you can try, and there are **headphones** to borrow if you'd like. You don't have to: the micro:bit's own speaker is fine, and making noise is fine too.
1. **Unclip the light strip first:** it uses pin 0 too.
2. Look at the metal plug on the end of the speaker's or headphones' cable: thin black rings split it into parts. Clip a crocodile lead from **pin 0** to the **tip**, and one from **GND** to the long metal part nearest the cable.
3. Play a tune, or tap your fruit piano. **Headphones: hold them away from your ears first**, as it can be loud. Only hearing it in one ear is normal.
4. Can't hear anything, or it's very quiet? Move the **GND** lead to the next metal part along, towards the tip (headphones with a microphone are wired differently).

**Change it:** add **set built-in speaker OFF** (in **Music**) to **on start**, so the sound only comes out of the crocodile clips.

### Then: light up a strip
Clip a strip of colour-changing lights to the micro:bit, on the pins of its cable: **pin 0** to the **yellow** wire, **3V** to **red**, **GND** to **black** (the white one isn't used). An assistant will show you. Our pieces have **8 lights**.

![Crocodile clips from micro:bit pin 0 to the strip cable's yellow wire, from 3V to its red wire, and from GND to its black wire](diagrams/xmas_microbit_power.png)

Then follow **Step 1** (the whole strip red) and **Step 2** (a rainbow chase) of the [light strip guide](christmas_lights.md#step-1-light-it-up).

Keep the **brightness at 40 or less**, and whole-strip flashes slower than 3 a second (see [the safety notes](christmas_lights.md#ask-a-grown-up-to-read-this-bit-with-you)).

### Then: join them together
Use the radio to connect one partner's micro:bit to the other's lights or fruit:
- **A remote control:** button A on one micro:bit sends a number, and the other one's strip changes colour (1 for red, 2 for green...).
- **Lights that hear a message:** the strip flashes when a message arrives.
- **A long-distance piano:** tapping your fruit sends the note number, and your partner's micro:bit plays it (**on radio received** receivedNumber → **play tone** receivedNumber).
- Your own idea!

### More with clips
- **A human chain:** one partner holds the GND orange, the other taps the banana, and you **hold hands**. Does it still play? The current goes through both of you! Join up with another pair and try a chain of 4.
- **What conducts?** Code **on pin P1 pressed** → **show icon** (tick), **pause**, **clear screen**. Then, without touching the metal yourself, touch the GND clip and the pin 1 clip onto the same thing: a spoon, a coin, foil, a plastic ruler, paper, a damp tissue, a leaf. Guess first, then test, and make a list of what works. Then scribble a thick, dark pencil line on paper and touch a clip to each end. Pencil lead is carbon, and it conducts!

### More with radio
Most of these need one micro:bit on its **battery pack**, so you can move it around.
- **Secret Morse code:** button A sends a 1 and B sends a 2. When your partner's micro:bit gets a 1 it plays a short beep and shows a dot; a 2 is a long beep and a dash. Send **SOS** (· · · – – – · · ·), then spell your names using a [Morse code chart](https://en.wikipedia.org/wiki/Morse_code#/media/File:International_Morse_Code.svg). Can your partner write down what you sent?
- **A guard micro:bit:** put one micro:bit on your pencil case or water bottle. **On shake**, it sends "ALARM". Your partner's micro:bit plays a siren and turns its strip red. Who's touching my stuff?
- **A spy sensor:** one micro:bit sends its **light level** (or **temperature**) every second, and your partner's shows it. Put the sender by the window, under the table, in your sleeve. Then make the strip brighter as the number goes up.
- **Steer a light:** tilt one micro:bit left and right, and a single light moves along your partner's strip. Send **acceleration (mg) x**, and on the other side **map** it from -1023 to 1023 onto 0 to 7 (use **round** so it's a whole number). Then **clear** the strip, **set pixel color** at that number, and **show**.

### Stretch: a double pair
Join up with another pair on one radio group, so there are 4 micro:bits:
- **A voting machine:** everyone votes with A or B, and one micro:bit counts the votes.
- **A band:** each micro:bit plays a different note when its fruit is tapped, all at once.

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug your micro:bit into the laptop with the USB cable.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is on the real micro:bit!
4. Plug in the battery pack, unplug the cable, and take it for a walk.
5. Changed your code? Download it again.

### Before you go
- **Show your family** what you made at pickup: leave it running on your micro:bit.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).
- Unclip everything and put the strip, crocodile clips, headphones and fruit back where an assistant says. Don't eat the fruit: it's had crocodile clips in it!
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, about **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack). Everything we do in class also works in the simulator at home, for free.

---

[← Week 1](week_1.md) · [All weeks](students.md) · [Week 3 →](week_3.md)
