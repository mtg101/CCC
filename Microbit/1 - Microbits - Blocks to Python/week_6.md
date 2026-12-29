# micro:bits: Blocks to Python
## Week 6: Radio Treasure Hunt
Week 6 of 6. Python again: https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-6](https://mtg101.github.io/CCC/mb-btp-6)** ([TV version](https://mtg101.github.io/CCC/mb-btp-6/tv))

How every class works: [the course page](README.md#for-students-how-every-class-works). Stuck on a name? The [cheat sheet](cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) has MakeCode and MicroPython side by side.

**Asking for help?** Say what you're trying to do and what happens instead, like "my detector shows the beacon's signal, but the number doesn't change when I walk closer", not just "it's broken".

Today you work **in pairs**, and your pair plays against another pair. Each pair makes a **beacon**: a micro:bit that beeps by radio, over and over. Then you make a **detector**: a micro:bit that shows how strong the signal is (the stronger, the closer you are), measure how strong it really is around our rooms, and tune your detector to match. Then you hide your beacon, and hunt for the other pair's.

Agree the plan and the test, one of you builds while the other tests, then swap. **Build and test in the classroom first.** The only time you leave it before the hunt is to measure (Step 3 of the detector), following the rules below. The hunt starts when an assistant says. Struggling with Python? [There's a Blocks way too](#struggling-with-python).

![The treasure hunt: a beacon micro:bit hidden in the room sends radio beeps; the hunting pair's detector shows a bigger number the closer they get.](ideas/treasure_hunt.png)

### Today
1. **[Make your beacon](tutorials/w6_beacon.md):** ask an assistant for your pair's **radio group number**, then make one micro:bit beep by radio, with an animation on its lights each time it does: a radio tower sending out waves, then your own design.
2. **[Build and tune your detector](tutorials/w6_detector.md):** on your other micro:bit, a detector that shows how strong your beacon's signal is. Then measure it: nobody knows how far the radio reaches in our rooms until you do. Write down the strength in different places, add your numbers to the class board, and use them to turn it into warmer and colder (0 to 9), with a pulse of light and a beep each time your beacon's signal arrives.
3. **Team up with another pair**, and tell them your beacon's group number. They tell you theirs. In your detector's code, change the group number to **their beacon's** number, so your detector listens for their beacon instead of yours. Then [send your code to the detector micro:bit](#send-it-to-your-microbit) again.
4. **The hunt:** choose which pair hunts first. The other pair goes and hides their beacon, while the hunters wait in the classroom (no peeking!). Then the hunters find it with their detector. Then swap: the pair that hid it hunts, and the hunters hide theirs. Stay with your partner the whole time (the rules are below).
5. **Time left? Tune it again:** back in the classroom, did 9 mean "it's right here"? Change your `NEAR` and `FAR`, [send your code to the detector micro:bit](#send-it-to-your-microbit) again, then hide your beacon somewhere harder and hunt again.

**The rules** (for measuring too):
- **Stay with your partner** the whole time.
- **Stay on our floor**, and **don't cross the bridge** over the entrance. Only go into the rooms an assistant says are ours, and never into a classroom that's being used.
- **Walk**, don't run.
- Hide it where people can see it if they look: not inside bags, cupboards or anything that closes, not on the floor (someone could tread on it or trip), and nowhere you have to climb.
- Come back to the classroom when an assistant calls time.

### Struggling with Python?
That's fine: **[the treasure hunt in Blocks](tutorials/w6_blocks.md)** makes the beacon and detector in MakeCode, in Blocks, with the same measuring, rules and hunt.
- **Decide together, as a pair.** Make both your micro:bits the same way, Blocks or Python: a detector made in Blocks may not hear a beacon made in Python. A partner who wants Python can flip to **Python** in MakeCode at any time, to read it and change it there.
- **Step 4 on that page is "make it better":** the hunt works with Step 2's number alone.
- **For the hunt,** team up with another pair who used Blocks if you can. If not, nobody makes their beacon again: that page says how.

### More
**Finished fast?** The hard ones are at the bottom of each list: the **Challenges**, **Tests that check your code for you**, and the robot.

For while the other pair is hiding, after the hunt, or if you finish early. For the official projects, press **Open in Python** on the project's page. In class, give them your pair's group number (`radio.config(group=7)`, after `radio.on()`), so they don't pick up everyone else's.

**Your hunt, better:**
- **A quieter beacon:** add `power=1` to the beacon's `radio.config` (it goes from 0 to 7, normally 6). Now the signal's weaker, so you have to get closer.
- **Found it!** When the level gets to 9, the detector plays a tune and shows a happy face.
- **Two beacons** on the same group: which one are you getting closer to?
- The official **[Hot and cold game](https://microbit.org/projects/make-it-code-it/hot-and-cold-game/?editor=python)**, **[Proximity beacon](https://microbit.org/projects/make-it-code-it/proximity-beacon/?editor=python)** and **[Treasure hunt](https://microbit.org/projects/make-it-code-it/treasure-hunt/?editor=python)** (with several beacons): other ways to do what you just did. Borrow an idea.
- **[Challenges: more radio](tutorials/w6_challenges.md):** which way is it? Signal bars, a secret word, warmer and colder out loud, a beacon that knows it's been found...

**More radio, and more Python:**
- The official **[Send a smile](https://microbit.org/projects/make-it-code-it/send-a-smile/?editor=python)** (the simplest radio message), **[Tell me a secret](https://microbit.org/projects/make-it-code-it/tell-me-a-secret/?editor=python)** (answer questions in secret) and **[Teleporting duck](https://microbit.org/projects/make-it-code-it/teleporting-duck/?editor=python)** (a duck that flies from one micro:bit to the other).
- **[Tests that check your code for you](tutorials/w6_tests.md):** how real programmers stop old bugs coming back.

**Anything micro:bit:** it's the last class, so make whatever you like, as long as it's on a micro:bit.
- **Go back to a favourite** from any week, and make it bigger: your pet, your 8-ball, your adventure, your song.
- **Try the kit again:** ask an assistant for a light strip, crocodile clips or the door sensors. Ideas: Week 2's [remote alarm](tutorials/w2_remote_alarm.md), the [light strip in Python](tutorials/w5_light_strip.md), or [Christmas lights](christmas_lights.md).
- **[A tiny screen](../techno_bit_extras.md#a-tiny-screen):** made a song in the Techno:bit tracker? A little screen can show its notes as it plays. Ask an assistant first: there's only one, and it needs wiring up.
- **[Try the robot](../2%20-%20Microbits%20-%20Python%20Hackers/robot/keyestudio_robot.md#your-first-10-minutes-makecode):** finished everything? Ask an assistant first: there's only one. Start with its first 10 minutes, in MakeCode: it drives for a second and stops. Keep its power switch **off** while you download. Then pick from [what you can do with it](../2%20-%20Microbits%20-%20Python%20Hackers/robot/keyestudio_robot.md#what-you-can-do-with-it-easy-first).
- **Your own idea?** Want to try something an assistant showed the class, or have an idea of your own about this week? Ask an assistant: tell them what you'd like to make.

### Last few minutes: you're a programmer now
An assistant will talk about [how real programmers work](tutorials/w6_how_programmers_work.md). You've been doing it all course: small steps, working in pairs, debugging, reading the docs.

**The same Python runs everywhere.** The Python you've learned (variables, `if`, `while`, `for` loops, lists, `random.choice`, your own functions) works the same on a laptop, a Raspberry Pi (a small, cheap computer for learning to code), a website or a games server. Only the micro:bit bits (`display`, `button_a`, `speech`) are special. Want more Python? Ask an assistant which club course is next.

### Send it to your micro:bit
Try your code in the editor's simulator first (but the simulator can't show distance: test the detector on real micro:bits). Then plug your micro:bit in with the USB cable and click **Send to micro:bit**.
- **The first time**, follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
- **After that,** it goes straight on. Changed your code? Send it again.
- **Send to micro:bit** doesn't work? Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.

### Before you go
- Bring back both micro:bits, switch off the battery packs, and check nothing's still hidden!
- **Show your family** your detector at pickup. Got two micro:bits at home? Hide a beacon for them to find.
- **Carry on at home: take your code home as a QR code**, one for the beacon and one for the detector. In the editor, click in your code and press **Ctrl+A**, then **Ctrl+C**. Open **[mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code)**, paste it in (**Ctrl+V**), click **Make the QR code**, and scan it with a phone (your family's, at pickup). Your code is inside the link: nothing is uploaded. [Step by step](../saving.md#the-microbit-python-editor-pythonmicrobitorg-take-your-code-home).
- **Missed this class, or want to play at home?** [The finished code](tutorials/w6_finished_code.md): every program from this week's tutorials, ready to copy and paste. **Not in class:** you learn by typing it and fixing it, so if you're stuck, ask an assistant.
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, about **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack). Everything we do in class also works in the simulator at home, for free.

### For families
- **What we did:** Your child worked in a pair on a radio treasure hunt: one micro:bit hidden as a beacon, the other a detector that reads how strong its signal is, tuned by measuring, as engineers do.
- **At home:** Open the links from the QR codes your child made at pickup (send them from the phone to a computer): each shows a program, and how to put it into [python.microbit.org](https://python.microbit.org/). Or copy the programs from [the finished code](tutorials/w6_finished_code.md). The hunt needs two micro:bits.
- **Next:** robots like the one at the end of class are coded in the same real Python. Your child may have tried it, if they finished everything early. Want one at home? Which one, and how to code it in blocks or Python: [the course page](README.md#keep-going-at-home).
- **Want to buy the kit to try at home?**
  - **A micro:bit:** the **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).

---

[← Week 5](week_5.md) · [All weeks](README.md#the-six-weeks)
