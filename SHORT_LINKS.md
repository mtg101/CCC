# Short links
GitHub page addresses are long, and assistants have to type them into every laptop. So pages we share in class get a short link:

**mtg101.github.io/CCC/** + the short name, e.g. **mtg101.github.io/CCC/nov26-5**

Each one shows the page as a web page on GitHub Pages, built from its Markdown here. They're ours, so they never expire and have no adverts. On those pages:
- **Every link opens in a new tab**, so clicking a tutorial never loses the handout. (Markdown on GitHub can't do that, which is why we don't send students to the GitHub page.)
- **Leaving the page asks "are you sure?"** (the back button, closing the tab). Browsers only ask once the page has been clicked, and write their own message.
- **Made for the school's small laptop screens:** soft colours rather than bright white (and dark, if the laptop is set to dark mode), compact headings, and pictures as wide as the text. Click a picture (a wiring diagram, say) to open it full size in a new tab.
- Pages a handout links to (the course's student page, a guide like the [connecting guide](Microbit/connecting.md)) are built too, so students stay off GitHub. Each page has a "This page on GitHub" link at the bottom.

Keep editing the Markdown here as usual: the web pages rebuild by themselves a couple of minutes after a push.

**For the big TV:** add **/tv** to any short link, e.g. **mtg101.github.io/CCC/nov26-5/tv**. It shows which course it is and what we're doing this week (the course, title and summary from the table), and the short link in giant letters, filling the screen, so assistants can copy it onto every laptop.

## Adding one
Add a row to the table below and push. GitHub makes the link within a couple of minutes (see [TESTS.md](TESTS.md#short-links)).
- **Short name:** lower-case letters, numbers and dashes only. Keep it short, it's for typing.
- **Page:** the file's path in this repo, exactly as it is, spaces and all.
- **Course, title and summary:** for the TV page: which course it is, and what we're doing this week in a line or two. Don't use the `|` character in them. They can be left empty.
- Put the short link at the top of the page too, with its TV version next to it:
  `**Short link to this page: [mtg101.github.io/CCC/nov26-5](https://mtg101.github.io/CCC/nov26-5)** ([TV version](https://mtg101.github.io/CCC/nov26-5/tv))`

Never change or reuse a short name once it's been used in class: someone might have it written down.

**Every real course has them.** Each week's student handout gets a short link, a TV page and a row here (with the week's title and summary), and the link at the top of the handout. A course with one handout for the whole course (like the Intro Scratch Course) gets one short link for the course, with the course's name and summary. A lesson that may or may not have its kit gets three: a general page for the week that just points to the two versions, plus one for each version (like `mb1-6`, `mb1-6-kit` and `mb1-6-nokit`). Ideas in [Other Courses](Other%20Courses/IDEAS.md) don't need them until they become real courses.

| Short name | Page | Course | Title | Summary |
|---|---|---|---|---|
| nov26-1 | Scratch 2026-11/class_1_handout.md | Introduction to Block Code | Class 1: Drum Star | Make a clicker game about playing drums, and learn how to make computers do what we really want them to do! |
| nov26-2 | Scratch 2026-11/class_2_handout.md | Introduction to Block Code | Class 2: Animations | Last class we made sprites react to things. Now we make them move on their own, in Lost in Space. |
| nov26-3 | Scratch 2026-11/class_3_handout.md | Introduction to Block Code | Class 3: Pair Programming a Book | Work in pairs: write a short story together, then turn it into an interactive book in Scratch. |
| nov26-4 | Scratch 2026-11/class_4_handout.md | Introduction to Block Code | Class 4: Your Own Platform Jumper Game | Put together everything we've learned to make your own platform jumping game, with your own designs. |
| nov26-5 | Scratch 2026-11/class_5_handout.md | Introduction to Block Code | Class 5: Hello, Micro:bit! | Today we play with micro:bits: tiny computers with lights, buttons, sensors and a speaker. We program them in MakeCode, with blocks just like Scratch. |
| nov26-6 | Scratch 2026-11/class_6_handout.md | Introduction to Block Code | Class 6: Happy Holidays! | Make an animated scene in Scratch showing how you celebrate winter, then show it to your family at pickup. |
| scratch | Intro Scratch Course/handout.md | Intro Scratch Course | Make games, animations and stories | A 6-week course for students new to making computers do what they're told: games, animations and stories, made by snapping blocks together. |
| mb1-1 | Microbit/1 - Microbit and Makecode Blocks/week_1.md | Intro to micro:bit with MakeCode Blocks | Week 1: Hello micro:bit | Make a tiny real computer do what you tell it! Draw pictures on its lights and program its buttons, in MakeCode: blocks just like Scratch. |
| mb1-2 | Microbit/1 - Microbit and Makecode Blocks/week_2.md | Intro to micro:bit with MakeCode Blocks | Week 2: Shake it, tilt it | Shake it to roll a dice, tilt it, flip a coin, play rock paper scissors: your micro:bit can feel how it moves. |
| mb1-3 | Microbit/1 - Microbit and Makecode Blocks/week_3.md | Intro to micro:bit with MakeCode Blocks | Week 3: Sensors | Temperature, light, a compass, even a microphone: make your micro:bit sense the world around it. |
| mb1-4 | Microbit/1 - Microbit and Makecode Blocks/week_4.md | Intro to micro:bit with MakeCode Blocks | Week 4: Make some noise | Melodies, sound effects and your own tunes from the micro:bit's speaker. |
| mb1-5 | Microbit/1 - Microbit and Makecode Blocks/week_5.md | Intro to micro:bit with MakeCode Blocks | Week 5: Radio | Send messages, pictures and votes between micro:bits by radio. |
| mb1-6 | Microbit/1 - Microbit and Makecode Blocks/week_6.md | Intro to micro:bit with MakeCode Blocks | Week 6: Wire Up Real Lights, or Game Arcade | With the light strips, we control real lights. Without them, we make real games. Your helper will tell you which page to open. |
| mb1-6-kit | Microbit/1 - Microbit and Makecode Blocks/week_6_kit.md | Intro to micro:bit with MakeCode Blocks | Week 6: Wire Up Real Lights | Your micro:bit can control real things! Clip a strip of colour-changing lights to it and make rainbows, chases and your own traffic lights. |
| mb1-6-nokit | Microbit/1 - Microbit and Makecode Blocks/week_6_nokit.md | Intro to micro:bit with MakeCode Blocks | Week 6: Game Arcade | Make real games with everything you've learned: scores, sounds, sensors and radio. |
| mb2-1 | Microbit/2 - Microbit Blocks to Python/week_1.md | micro:bit Blocks to Python | Week 1: Same Code, Three Languages | A shake dice in blocks, then flip it to see the same program in Python and JavaScript. The blocks were writing code for you all along! |
| mb2-2 | Microbit/2 - Microbit Blocks to Python/week_2.md | micro:bit Blocks to Python | Week 2: Typing Is Coding | Write a name badge in Python, then go on a bug hunt. |
| mb2-3 | Microbit/2 - Microbit Blocks to Python/week_3.md | micro:bit Blocks to Python | Week 3: Keeping Score | A step counter, and a thermometer with opinions. |
| mb2-4 | Microbit/2 - Microbit Blocks to Python/week_4.md | micro:bit Blocks to Python | Week 4: Loops Save Typing | Animations, tunes and traffic lights on the screen, with loops doing the hard work. |
| mb2-5 | Microbit/2 - Microbit Blocks to Python/week_5.md | micro:bit Blocks to Python | Week 5: Talking micro:bits | Send radio messages to a partner, in Python. |
| mb2-6 | Microbit/2 - Microbit Blocks to Python/week_6.md | micro:bit Blocks to Python | Week 6: Real Python | The dice again, in the same Python grown-up programmers use. |
| mb3-1 | Microbit/3 - Microbit Inventors/week_1.md | micro:bit Inventors | Week 1: Your Own Buttons | Your first circuit on a breadboard: blink a real LED, then switch it with your own button. |
| mb3-2 | Microbit/3 - Microbit Inventors/week_2.md | micro:bit Inventors | Week 2: Pedestrian Crossing | Red, amber and green LEDs in the real UK order, then a crossing with a button and a beeping green man. |
| mb3-3 | Microbit/3 - Microbit Inventors/week_3.md | micro:bit Inventors | Week 3: Dimmers, Knobs and Colours | Fade an LED in and out, turn a knob to make a dimmer switch, then mix any colour with one LED. |
| mb3-4 | Microbit/3 - Microbit Inventors/week_4.md | micro:bit Inventors | Week 4: How Far Away? | Give your micro:bit a new sense: a distance sensor, for a parking sensor and an intruder alarm. |
| mb3-5 | Microbit/3 - Microbit Inventors/week_5.md | micro:bit Inventors | Week 5: Words on a Screen | Wire up a real screen, and show words, numbers and sensor readings on it. |
| mb3-6 | Microbit/3 - Microbit Inventors/week_6.md | micro:bit Inventors | Week 6: Invent a Gadget | Put it all together: invent and build a gadget of your own. |
| mb4-1 | Microbit/4 - Python Inventors/week_1.md | Python Inventors | Week 1: Traffic Lights in Python | Your first breadboard code in Python: blink an LED, then traffic lights with your own function, and a crossing button. |
| mb4-2 | Microbit/4 - Python Inventors/week_2.md | Python Inventors | Week 2: Knobs and Colours | Turn a knob to dim a light, then mix any colour on one LED with a little maths. |
| mb4-3 | Microbit/4 - Python Inventors/week_3.md | Python Inventors | Week 3: How Far, on Average? | A distance sensor that beeps like a parking sensor, and averages to smooth out jumpy readings. |
| mb4-4 | Microbit/4 - Python Inventors/week_4.md | Python Inventors | Week 4: A Screen Full of Words | A real screen: a dashboard of the knob, temperature and light, with words and numbers together. |
| mb4-5 | Microbit/4 - Python Inventors/week_5.md | Python Inventors | Week 5: Remote Sensing | Team up: one micro:bit measures distance, and sends it by radio to another's screen. |
| mb4-6 | Microbit/4 - Python Inventors/week_6.md | Python Inventors | Week 6: Real MicroPython | The same Python real programmers use: rebuild a gadget in MicroPython, no blocks to fall back on. |
