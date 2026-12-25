# micro:bits: Blocks to Python

**Short link to this page: [mtg101.github.io/CCC/mb-btp](https://mtg101.github.io/CCC/mb-btp)** ([TV version](https://mtg101.github.io/CCC/mb-btp/tv))

A 6-week course on the **BBC micro:bit**: BBC as in the British Broadcasting Corporation, which designed it, partly paid for by the UK's TV licence fee payers ([more](../README.md#why-bbc)). Students make this tiny real computer do what they tell it: its lights, buttons and sensors, quick games, radio messages between micro:bits, a fruit piano and a strip of colour-changing lights on crocodile clips. Then they find out that every block has a Python version MakeCode can show them, discover why programmers type, and finish in real MicroPython: making the micro:bit talk and sing, then a radio treasure hunt.

## The six weeks
| Week | Handout (web page) | Big idea | Pairs? |
|---|---|---|---|
| 1 | [**Hello micro:bit**](https://mtg101.github.io/CCC/mb-btp-1) ([Markdown](week_1.md)) | A tour of what the micro:bit can do: lights, buttons, sensors, sound, radio | On your own |
| 2 | [**Radio and Clips**](https://mtg101.github.io/CCC/mb-btp-2) ([Markdown](week_2.md)) | micro:bits talk to each other, and the pins control things outside: a fruit piano, a light strip, a door alarm | **Pairs** |
| 3 | [**Blocks Are Python Too**](https://mtg101.github.io/CCC/mb-btp-3) ([Markdown](week_3.md)) | Why programmers type their code. Flip Week 1's dice to Python, read it against the blocks, type your first program, fix its bugs, variables, and make your own blocks (functions) | On your own |
| 4 | [**Why Type? Blocks vs Python**](https://mtg101.github.io/CCC/mb-btp-4) ([Markdown](week_4.md)) | The same jobs in Blocks and in Python, side by side: lists, loops, find and replace, the debugger, then Copy me, a memory game | **Pairs** |
| 5 | [**Real Python**](https://mtg101.github.io/CCC/mb-btp-5) ([Markdown](week_5.md)) | MicroPython on python.microbit.org: make it talk (blocks can't), a loop instead of events, finding bugs with `print`, the light strip with your own function, then a talking adventure where you choose | On your own (a light strip between two) |
| 6 | [**Radio Treasure Hunt**](https://mtg101.github.io/CCC/mb-btp-6) ([Markdown](week_6.md)) | Hide a beacon, and find the other pair's with a detector you write in Python: measure the radio signal around our rooms, tune your detector's levels to match, then hunt | **Pairs** |

Each title opens the handout as a web page, as students see it in class (add `/tv` for the classroom TV, like [mb-btp-1/tv](https://mtg101.github.io/CCC/mb-btp-1/tv)). Edit the Markdown: the web pages are built from it (see [SHORT_LINKS.md](../../SHORT_LINKS.md)).

Each handout is short: the Start here step, a **Today** list of 3 to 5 steps (the core), and **More** for anyone who finishes. Each step links to its own tutorial page: ours are in [tutorials/](tutorials/), named by week (`w3_hungry_pet.md`). Two weeks keep it on the page: Week 1's tour links straight to MakeCode's tutorials, and Week 3 writes out its start of Python (read it, type it, bug hunt). **Struggling with Python?** Weeks 3 to 6 each have a section for students not ready to type it: Blocks is always allowed, and Weeks 5 and 6 have Blocks versions in MakeCode ([Week 5 in Blocks](tutorials/w5_blocks.md), [the treasure hunt in Blocks](tutorials/w6_blocks.md)).

## Links

- **Assistant's guide** (for assistants, a few minutes: helping in class, an it's-not-working checklist and a short card for each week; then for the teacher: a dated before-the-course checklist, timings, and running it yourself, with Kuro's own kit and what to use without it): [assistant_guide.md](assistant_guide.md)
- Student page (share this one): [students.md](students.md)
- Blocks, MakeCode Python and MicroPython side by side: [cheatsheet.md](cheatsheet.md)
- **Taking code home** (no logins): MakeCode's **Share** link in Weeks 1 to 4, and in Weeks 5 and 6 our **take-your-code-home page**, [mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code) (paste the code in, scan its QR code with a phone; nothing uploaded). Both in [Keeping your projects](../saving.md).
- Kit list: [KIT.md](KIT.md) · Shopping list: [BOM.md](BOM.md), **about £101 for a class of 12, bought December 2026** (plus a micro:bit each; what we bought: [PURCHASES.md](PURCHASES.md)), plus about £4 of fruit each time it runs
- The light strip guide (Weeks 2 and 5, and an at-home project): [christmas_lights.md](christmas_lights.md), with wiring diagrams in [diagrams/](diagrams/) (such as the light strip and the fruit piano), drawn by [../tools/draw_wiring.py](../tools/draw_wiring.py)
- Pictures: each handout has one of what the week makes, and each tutorial starts with one, then its step pictures. Simulator pictures, editor screenshots and GIFs are in [images/](images/), made by [../tools/screenshots/](../tools/screenshots/make_screenshots.js) from the real editors; idea pictures (such as radio groups, what conducts, reading code, the treasure hunt and a rubber duck) are in [ideas/](ideas/), drawn by [../tools/draw_ideas.py](../tools/draw_ideas.py)
- Planning: done (25 December 2026), so the course is off [PLAN.md](../../PLAN.md); ideas from running it are new work
- MakeCode: https://makecode.microbit.org/ · MicroPython editor (Weeks 5 and 6): https://python.microbit.org/
- Quick top link: https://github.com/mtg101/CCC

**Kit:** Weeks 2 and 5 use light strips and crocodile clips, and Week 2 door sensors (see [BOM.md](BOM.md)), bought before the course starts, and some fruit. Everything else is just micro:bits.

## How it works
Built on [the one-off micro:bit class we ran in December 2026](../../Scratch%202026-11/learnings.md#microbits-class-5-12-december-they-loved-it-and-raced-through-it), where students raced through a page of tutorials in an hour, so it moves fast: something lights up or beeps in the first 5 minutes, every week has more than anyone can finish, and every class runs the same way. The details are in the [assistant's guide](assistant_guide.md).

## After this course
- **The club's Python course** (run by another teacher): algorithms and data structures, in Python on Raspberry Pis (small, cheap computers made in the UK for learning to code, used with a screen, keyboard and mouse). Week 6's "the same Python runs everywhere" leads into it.
- **[micro:bits: Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/README.md)**: real circuits on a breadboard (knobs, screens, game controllers, infrared and alarms), robots that drive, follow roads and sense the world, all coded in Python, and how security works.
