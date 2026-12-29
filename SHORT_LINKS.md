# Short links
GitHub page addresses are long, and assistants have to type them into every laptop. So pages we share in class get a short link:

**mtg101.github.io/CCC/** + the short name, e.g. **mtg101.github.io/CCC/nov26-5**

Each one shows the page as a web page on GitHub Pages, built from its Markdown here. They're ours, so they never expire and have no adverts. On those pages:
- **Every link opens in a new tab**, so clicking a tutorial never loses the handout. (Markdown on GitHub can't do that, which is why we don't send students to the GitHub page.)
- **Leaving the page asks "are you sure?"** (the back button, closing the tab). Browsers only ask once the page has been clicked, and write their own message.
- **Made for the school's small laptop screens:** soft colours rather than bright white (and dark, if the laptop is set to dark mode), compact headings, and pictures as wide as the text. Click a picture (a wiring diagram, say) to open it full size in a new tab.
- **A QR code in the top corner**, for getting the page onto a phone (families at pickup, or carrying on at home). Click it and it fills the screen, to scan from a laptop; click again to put it back.
- Pages a handout links to (the course's README, a guide like the [connecting guide](Microbit/connecting.md)) are built too, so students stay off GitHub. Each page has a "This page on GitHub" link at the bottom.

Keep editing the Markdown here as usual: the web pages rebuild by themselves a couple of minutes after a push.

**For the big TV:** add **/tv** to any short link, e.g. **mtg101.github.io/CCC/nov26-5/tv**. It shows which course it is and what we're doing this week (the course, title and summary from the table), the short link in giant letters, filling the screen, so assistants can copy it onto every laptop, and the page's QR code, for phones.

## Adding one
Add a row to the table below and push. GitHub makes the link within a couple of minutes (see [TESTS.md](TESTS.md#short-links)).
- **Short name:** lower-case letters, numbers and dashes only. Keep it short, it's for typing.
- **Page:** the file's path in this repo, exactly as it is, spaces and all.
- **Course, title and summary:** for the TV page: which course it is, and what we're doing this week in a line or two. Don't use the `|` character in them. They can be left empty.
- Put the short link at the top of the page too, with its TV version next to it:
  `**Short link to this page: [mtg101.github.io/CCC/nov26-5](https://mtg101.github.io/CCC/nov26-5)** ([TV version](https://mtg101.github.io/CCC/nov26-5/tv))`
- Nothing to do for the QR codes: the build makes them from the short name, on the page and its TV version. They only show on the web pages, not on GitHub's view of the Markdown.

Never change or reuse a short name once it's been used in class: someone might have it written down.

**Every real course has them.** Each week's student handout gets a short link, a TV page and a row here (with the week's title and summary), and the link at the top of the handout. A course with one handout for the whole course (like the Intro Scratch Course) gets one short link for the course, with the course's name and summary. Ideas in [Other Courses](Other%20Courses/IDEAS.md) don't need them until they become real courses.

**A course's README has one too** (decided 28 December 2026), so families and assistants can scan its QR code and find the rest from there: **mb-btp** (Blocks to Python), **mb-hack** (Python Hackers) and **mb** (both micro:bit courses). Other pages for assistants can have one, to send round (on WhatsApp, say): like **mb-btp-bom** (Blocks to Python's shopping list). Name them after the course's short links.

| Short name | Page | Course | Title | Summary |
|---|---|---|---|---|
| nov26-1 | Scratch 2026-11/class_1_handout.md | Introduction to Block Code | Class 1: Drum Star | Make a clicker game about playing drums, and learn how to make computers do what we really want them to do! |
| nov26-2 | Scratch 2026-11/class_2_handout.md | Introduction to Block Code | Class 2: Animations | Last class we made sprites react to things. Now we make them move on their own, in Lost in Space. |
| nov26-3 | Scratch 2026-11/class_3_handout.md | Introduction to Block Code | Class 3: Pair Programming a Book | Work in pairs: write a short story together, then turn it into an interactive book in Scratch. |
| nov26-4 | Scratch 2026-11/class_4_handout.md | Introduction to Block Code | Class 4: Your Own Platform Jumper Game | Put together everything we've learned to make your own platform jumping game, with your own designs. |
| nov26-5 | Scratch 2026-11/class_5_handout.md | Introduction to Block Code | Class 5: Hello, Micro:bit! | Today we play with micro:bits: tiny computers with lights, buttons, sensors and a speaker. We program them in MakeCode, with blocks just like Scratch. |
| nov26-6 | Scratch 2026-11/class_6_handout.md | Introduction to Block Code | Class 6: Happy Holidays! | Make an animated scene in Scratch showing how you celebrate winter, and a winter tune for a micro:bit, then show your family at pickup. |
| scratch | Intro Scratch Course/handout.md | Intro Scratch Course | Make games, animations and stories | A 6-week course for students new to making computers do what they're told: games, animations and stories, made by snapping blocks together. |
| mb | Microbit/README.md | micro:bit | The micro:bit courses | Two 6-week courses on the BBC micro:bit, one after the other: Blocks to Python, then Python Hackers. |
| mb-btp | Microbit/1 - Microbits - Blocks to Python/README.md | micro:bits: Blocks to Python | The course summary | A 6-week course: two weeks of MakeCode Blocks, then four of Python. For assistants. |
| mb-btp-bom | Microbit/1 - Microbits - Blocks to Python/BOM.md | micro:bits: Blocks to Python | Shopping list | What to buy to run the course, and what it costs. |
| mb-btp-1 | Microbit/1 - Microbits - Blocks to Python/week_1.md | micro:bits: Blocks to Python | Week 1: Hello micro:bit | A tiny real computer: lights, buttons, a dice, sensors that hear and feel, and messages to a friend by radio. Then invent your own machine. |
| mb-btp-2 | Microbit/1 - Microbits - Blocks to Python/week_2.md | micro:bits: Blocks to Python | Week 2: Alarming! | Someone keeps getting into your things! In pairs, build a remote alarm: a treasure box that knows when it's opened, and a pressure pad you make from card and kitchen foil, set off a siren and flashing lights across the room by radio. |
| mb-btp-3 | Microbit/1 - Microbits - Blocks to Python/week_3.md | micro:bits: Blocks to Python | Week 3: Blocks Are Python Too | Every block has a Python version, and MakeCode can show it. Flip a dice to Python, read it, type your first program and fix its bugs, variables with a hungry pet, and make your own blocks (functions). |
| mb-btp-4 | Microbit/1 - Microbits - Blocks to Python/week_4.md | micro:bits: Blocks to Python | Week 4: Secret Codes: Why Spies Type | You're spies! In pairs, send secret messages by radio with a codebook, in Blocks and in Python, and find out why programmers type. Then scramble them with a secret key, and crack another pair's. |
| mb-btp-5 | Microbit/1 - Microbits - Blocks to Python/week_5.md | micro:bits: Blocks to Python | Week 5: Real Python | Real Python can do things blocks can't: make your micro:bit talk, give your magic 8-ball a voice, light up the strip with your own function, and build a talking adventure. |
| mb-btp-6 | Microbit/1 - Microbits - Blocks to Python/week_6.md | micro:bits: Blocks to Python | Week 6: Radio Treasure Hunt | In pairs: write a radio beacon and a detector in Python, measure the signal and tune your detector, then hide your beacon and hunt for the other pair's. |
| mb-hack | Microbit/2 - Microbits - Python Hackers/README.md | micro:bits: Python Hackers | The course summary | A 6-week course in Python: real circuits on a breadboard, robots, remote control hacking, alarms and secret codes. Still being drafted. |
| mb-hack-1 | Microbit/2 - Microbits - Python Hackers/week_1.md | micro:bits: Python Hackers | Week 1: Lights, Buttons and Knobs | Your first breadboard code in Python: blink an LED, a knob that mixes colours, traffic lights with your own function, then a pedestrian crossing with a button. |
| mb-hack-2 | Microbit/2 - Microbits - Python Hackers/week_2.md | micro:bits: Python Hackers | Week 2: A Screen of Your Own | A real screen: words and numbers, what a driver is, then a game controller built from buttons, and an Etch-a-Sketch. |
| mb-hack-3 | Microbit/2 - Microbits - Python Hackers/week_3.md | micro:bits: Python Hackers | Week 3: Robots: Make It Move | Code a robot in Python: drive, turn, a square and a dance, then a robot pet that stops before walls and comes to your hand. |
| mb-hack-4 | Microbit/2 - Microbits - Python Hackers/week_4.md | micro:bits: Python Hackers | Week 4: Robots: Follow the Road | Teach the robot to follow a road on the floor, then make a self-driving car that stops for things in its way. |
| mb-hack-5 | Microbit/2 - Microbits - Python Hackers/week_5.md | micro:bits: Python Hackers | Week 5: Remote Control Hacking | Read a light strip remote's invisible codes, copy its buttons, then hijack a robot by radio and stop the hijackers with a rolling code. |
| mb-hack-6 | Microbit/2 - Microbits - Python Hackers/week_6.md | micro:bits: Python Hackers | Week 6: Alarms, Scams and Secret Codes | Crack a safe, build a burglar alarm and fool its sensors, send secret messages and crack them, and spot the phish. |
| mb-hack-safe | Microbit/2 - Microbits - Python Hackers/staying_safe.md | micro:bits: Python Hackers | Staying safe | The tricks crooks use on people, online and off, how to spot them, a family password, and where to get help. For students and their families. |
