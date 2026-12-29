# micro:bits: Blocks to Python

**Short link to this page: [mtg101.github.io/CCC/mb-btp](https://mtg101.github.io/CCC/mb-btp)** ([TV version](https://mtg101.github.io/CCC/mb-btp/tv))

A 6-week course on the **BBC micro:bit**: BBC as in the British Broadcasting Corporation, which designed it, partly paid for by the UK's TV licence fee payers ([more](../README.md#why-bbc)). Students make this tiny real computer do what they tell it: its lights, buttons and sensors, quick games, radio messages between micro:bits, and a remote alarm they build in pairs: sensors on crocodile clips (one made of kitchen foil) that set off a siren and a strip of colour-changing lights. Then they find out that every block has a Python version MakeCode can show them, discover why programmers type, and finish in real MicroPython: making the micro:bit talk and sing, then a radio treasure hunt.

## The six weeks
| Week | Handout (web page) | Big idea | Pairs? |
|---|---|---|---|
| 1 | [**Hello micro:bit**](https://mtg101.github.io/CCC/mb-btp-1) ([Markdown](week_1.md)) | A tour of what the micro:bit can do: lights, buttons, sensors, sound, radio | On your own |
| 2 | [**Alarming!**](https://mtg101.github.io/CCC/mb-btp-2) ([Markdown](week_2.md)) | micro:bits talk to each other, and the pins sense and control things outside: a remote alarm, from a touch sensor, a real door sensor and a light strip, then a pressure pad made of card and foil as a second sensor | **Pairs** |
| 3 | [**Blocks Are Python Too**](https://mtg101.github.io/CCC/mb-btp-3) ([Markdown](week_3.md)) | Why programmers type their code. Flip Week 1's dice to Python, read it against the blocks, type your first program, fix its bugs, variables, and make your own blocks (functions) | On your own |
| 4 | [**Secret Codes: Why Spies Type**](https://mtg101.github.io/CCC/mb-btp-4) ([Markdown](week_4.md)) | Spies send secret messages by radio: a codebook (a list) built in Blocks and in Python, side by side, to see why programmers type; a loop sends a whole message; then spy radio, a cipher with a secret key, a double cipher with a fake key, and cracking another pair's | **Pairs** |
| 5 | [**Real Python**](https://mtg101.github.io/CCC/mb-btp-5) ([Markdown](week_5.md)) | MicroPython on python.microbit.org: make it talk (blocks can't), a loop instead of events, finding bugs with `print`, a talking adventure where you choose, then the light strip with your own function | On your own (a light strip between two) |
| 6 | [**Radio Treasure Hunt**](https://mtg101.github.io/CCC/mb-btp-6) ([Markdown](week_6.md)) | Hide a beacon, and find the other pair's with a detector you write in Python: measure the radio signal around our rooms, tune your detector's levels to match, then hunt | **Pairs** |

Each title opens the handout as a web page, as students see it in class (add `/tv` for the classroom TV, like [mb-btp-1/tv](https://mtg101.github.io/CCC/mb-btp-1/tv)). Edit the Markdown: the web pages are built from it (see [SHORT_LINKS.md](../../SHORT_LINKS.md)).

Each handout is short: a first step on the page, 3 to 5 core steps, and **More** for anyone who finishes. Most weeks that's **Start here**, then a **Today** list; a week that's one story is told in parts instead (Week 4's spies). Each step links to its own tutorial page: ours are in [tutorials/](tutorials/), named by week (`w3_hungry_pet.md`). Two weeks keep it on the page: Week 1's tour links straight to MakeCode's tutorials, and Week 3 writes out its start of Python (read it, type it, bug hunt). **Struggling with Python?** Weeks 3 to 6 each have a section for students not ready to type it: Blocks is always allowed, and Weeks 5 and 6 have Blocks versions in MakeCode ([Week 5 in Blocks](tutorials/w5_blocks.md), [the treasure hunt in Blocks](tutorials/w6_blocks.md)).

## For students: how every class works
Each week has its own page, in the table above: open this week's one in class (an assistant will show its short link on the TV).

1. **Start here:** do this week's **Start here** step as soon as you sit down. It takes 5 minutes. (Week 4 is one story: start at its Part 1.)
2. **Today:** work through this week's **Today** list. Each one opens its own page in a new tab: your week's page stays open in the tab behind it. Finished? Pick anything from **More**.
3. **Change it:** when something works, change the *code* to make it do something different. Then try the next one!
4. **Try it in the simulator** first, then **Download** to your micro:bit (Weeks 5 and 6: **Send to micro:bit**).
5. **Done everything, and More too?** Invent something of your own with this week's ideas, or ask an assistant if you can help someone who's stuck. Helping means pointing and asking questions: let them do the typing.

### Working in pairs (Weeks 2, 4 and 6)
1. **Agree the plan and the test.**
2. **One of you builds it, the other tests it.** Then swap.
3. **Stuck?** Talk to each other first, then ask an assistant together.

## Keep going at home
- **Carry on with your class projects:** before you go, in MakeCode (Weeks 1 to 4) click **Share**, then scan the **QR code** with a phone, or copy the **link** onto paper. In python.microbit.org (Weeks 5 and 6), paste your code into our **take-your-code-home page**, [mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code), and scan the QR code it makes. Both open at home, no account needed: [Keeping your projects](../saving.md).
- You don't need your own micro:bit: everything works in the **simulator**, on https://makecode.microbit.org/ and https://python.microbit.org/
- More tutorials: the MakeCode home page has loads more projects and games.
- Got a micro:bit and a light strip as a present? Make your own tree (or other celebration) lights: [christmas_lights.md](christmas_lights.md)
- Music fans: make your own techno tracks in the **Techno:bit tracker** (from Week 5): https://mtg101.github.io/Techno-bit/tracker/, and play them on a micro:bit. Start in its **Beat maker** (a grid like MakeCode's melody editor, with four tracks); the full **Tracker** does more, once you've got the hang of it. Blocks can only play one sound at a time, but the player is written in real MicroPython, which mixes 4 sounds together: so one micro:bit plays every track of your song at once. Made one at club? Its **Share…** QR code takes it home on a phone: see [Keeping your projects](../saving.md#songs-from-the-technobit-tracker).
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, everything you need. About **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).
- **Robots:** a robot can carry a micro:bit as its brain, and we have one to show you. (A course that codes robots in real Python, [Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/README.md), is an idea for later: still a draft.) Want one at home? Ours is the [Keyestudio Smart Robot Car (KS4036F)](https://www.amazon.co.uk/dp/B0BY43BB3F), about £28 (December 2026), plus 3 AAA batteries, and your own micro:bit to carry. You can code it in MakeCode **blocks** too: [our robot guide](../2%20-%20Microbits%20-%20Python%20Hackers/robot/keyestudio_robot.md) shows how to build it, add its blocks, and drive it with its remote, in blocks or Python. Other robots for the micro:bit are available too: most come with MakeCode blocks, and any of them can be coded in Python (some need a **driver** first: code that knows how to talk to that robot).
- Robots and add-ons to browse:
  - https://kitronik.co.uk/collections/coding/microbit-and-accessories/accessories-for-the-bbc-micro-bit
  - https://thepihut.com/collections/bbc-micro-bit-robotics

## Links

- **Assistant's guide** (for assistants, a few minutes: helping in class, an it's-not-working checklist and a short card for each week; then for the teacher: a dated before-the-course checklist, timings, and running it yourself, with Kuro's own kit and what to use without it): [assistant_guide.md](assistant_guide.md)
- For students and families, on this page (share its short link): [how every class works](#for-students-how-every-class-works) and [keep going at home](#keep-going-at-home)
- Blocks, MakeCode Python and MicroPython side by side: [cheatsheet.md](cheatsheet.md)
- **Taking code home** (no logins): MakeCode's **Share** link in Weeks 1 to 4, and in Weeks 5 and 6 our **take-your-code-home page**, [mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code) (paste the code in, scan its QR code with a phone; nothing uploaded). Both in [Keeping your projects](../saving.md).
- Kit list: [KIT.md](KIT.md) · Shopping list: [BOM.md](BOM.md), **about £101 for a class of 12, bought December 2026** (plus a micro:bit each; what we bought: [PURCHASES.md](PURCHASES.md)); nothing to buy each time it runs
- The light strip guide (Weeks 2 and 5, and an at-home project): [christmas_lights.md](christmas_lights.md), with wiring diagrams in [diagrams/](diagrams/) (such as the light strip and the fruit piano), drawn by [../tools/draw_wiring.py](../tools/draw_wiring.py)
- Pictures: each handout has one of what the week makes, and each tutorial starts with one, then its step pictures. Simulator pictures, editor screenshots and GIFs are in [images/](images/), made by [../tools/screenshots/](../tools/screenshots/make_screenshots.js) from the real editors; idea pictures (such as radio groups, what conducts, reading code, the treasure hunt and a rubber duck) are in [ideas/](ideas/), drawn by [../tools/draw_ideas.py](../tools/draw_ideas.py)
- Planning: done (25 December 2026), so the course is off [PLAN.md](../../PLAN.md); ideas from running it are new work
- MakeCode: https://makecode.microbit.org/ · MicroPython editor (Weeks 5 and 6): https://python.microbit.org/
- Quick top link: https://github.com/mtg101/CCC

**Kit:** Weeks 2 and 5 use light strips and crocodile clips, and Week 2 door sensors (see [BOM.md](BOM.md)), bought before the course starts, plus kitchen foil, card, tape and small boxes. Everything else is just micro:bits.

## How it works
Built on [the one-off micro:bit class we ran in December 2026](../../Scratch%202026-11/learnings.md#microbits-class-5-12-december-they-loved-it-and-raced-through-it), where students raced through a page of tutorials in an hour, so it moves fast: something lights up or beeps in the first 5 minutes, every week has more than anyone can finish, and every class runs the same way. The details are in the [assistant's guide](assistant_guide.md).

## After this course
- **The club's Python course** (run by another teacher): algorithms and data structures, in Python on Raspberry Pis (small, cheap computers made in the UK for learning to code, used with a screen, keyboard and mouse). Week 6's "the same Python runs everywhere" leads into it.
- **[micro:bits: Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/README.md)** (a draft, on hold until this course has run at least twice): real circuits on a breadboard (knobs, screens, game controllers, infrared and alarms), robots that drive, follow roads and sense the world, all coded in Python, and how security works.
