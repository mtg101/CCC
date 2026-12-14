# micro:bits: Blocks to Python
## Week 4: Why Type? Blocks vs Python
Week 4 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-4](https://mtg101.github.io/CCC/mb-btp-4)** ([TV version](https://mtg101.github.io/CCC/mb-btp-4/tv))

How every class works, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks and Python side by side.

**Asking for help?** Say what you're trying to do and what happens instead, like "my magic 8-ball only ever says the first answer in the list", not just "it's broken".

Blocks and Python can do the same things in MakeCode. So why do programmers type? Today you find out for yourselves, **in pairs**: for each job below, **one of you does it in Blocks, the other in Python**, side by side. Then compare: which was easier? Which was quicker? Swap for the next job.

**Getting to Python:** use the switch at the top of MakeCode. If its second half says **JavaScript**, click the arrow ▾ next to it and pick **Python** (code with `{ }` and `;` is JavaScript).

### Quick win: what's a list?
A variable is a box that holds **one** thing (Week 3's `food = 3`). A **list** holds **lots** of things, in order, under one name. In Python you write it in square brackets `[ ]`, with commas between the things:

```python
answers = ["Yes", "No", "Maybe"]
```

Every thing in a list has a **number** saying where it is, and the numbers **start at 0**, not 1. Programmers count from 0, a bit like floors in a UK building: the ground floor is floor 0, and the first floor is one up.

| | `"Yes"` | `"No"` | `"Maybe"` |
|---|---|---|---|
| Its number | 0 | 1 | 2 |

So `answers[0]` is `"Yes"`, and `answers[2]` is `"Maybe"`. And `len(answers)` is how many things are in the list: 3. In Blocks, a list is called an **array**: it's the same thing.

**Try it:** start a **New Project** in Python and type the list above, then `basic.show_string(answers[1])`. Which word shows? Change the `1` to `0`, then `2`. What happens with `3`?

### Then: a magic 8-ball, two ways
Shake it, and it answers your question. One of you does **Blocks**, the other **Python**, each on your own laptop. Both give it **20** answers.

**Blocks:**
1. In **Arrays**, drag **set text list to array of "a" "b" "c"** into **on start**. Rename `text list` to `answers` (click the name, **Rename variable**).
2. Type your answers into the boxes. Click the **+** to add another box, until there are 20.
3. **On shake** (in **Input**) → **show string**. Into it, drag **answers get value at 0** (in **Arrays**).
4. Put **pick random 0 to 19** (in **Math**) where the 0 is. Why 19, not 20? (Look at the list's numbers above.)

**Python:** type this, then add answers until there are 20. You can carry on onto a new line after any comma:

```python
answers = ["Yes", "No", "Maybe", "Ask again", "Definitely", "No way",
           "Of course", "Never", "Probably", "I doubt it"]

def on_gesture_shake():
    basic.show_string(answers[randint(0, len(answers) - 1)])
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

**Reading the long line:** `randint(0, len(answers) - 1)` picks a random number from 0 to (how many answers, take away 1): with 20 answers, that's 0 to 19, one for each answer. Then `answers[...]` gets the answer with that number. The Python version works it out itself, so you can add a 21st answer and nothing else needs changing. Does the Blocks one?

**Compare:** Which was quicker for 20 answers? Which one is easier to change an answer in? Shake both, in the simulator (click **SHAKE**) or on a real micro:bit.

### More jobs, two ways
For each job, decide who does it in Blocks and who in Python, and **swap each time**. Time yourselves if you like. Then talk: which was quicker, and which was easier?

#### Job 1: a waving stick person
Make an animation of a stick person waving, with **6 frames** (pictures), one after the other, in a **forever**.
- **Blocks:** 6 **show leds** blocks, clicking the dots of each one.
- **Python:** type the first frame, then **copy** it (select it, **Ctrl+C**), **paste** it 5 times (**Ctrl+V**), and change a few `#`s (on) and `.`s (off) in each:

```python
def on_forever():
    basic.show_leds("""
        . . # . .
        # # # # #
        . . # . .
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        # . # . .
        . # # # #
        . . # . .
        . # . # .
        # . . . #
        """)
basic.forever(on_forever)
```

#### Job 2: make everything twice as fast
1. The **Python** partner: start a **New Project**, switch to **Python**, and **copy** this in (copying is fine for this one): pictures one after another, with lots of **pause**s.
2. The **Blocks** partner does the same on their laptop, then flips it to **Blocks**. Now you both have the same program, one as Blocks and one as Python.
3. **Race:** make every pause twice as quick (500 becomes 250).
   - **Blocks:** find every **pause** block and change it.
   - **Python:** press **Ctrl+H** (find and replace). Find `500`, replace with `250`, and click **Replace all** (the last button on the replace line).

```python
def on_button_pressed_a():
    basic.show_icon(IconNames.HEART)
    basic.pause(500)
    basic.show_icon(IconNames.SMALL_HEART)
    basic.pause(500)
    basic.show_icon(IconNames.HAPPY)
    basic.pause(500)
    basic.show_icon(IconNames.SURPRISED)
    basic.pause(500)
    basic.show_icon(IconNames.DIAMOND)
    basic.pause(500)
    basic.show_icon(IconNames.SMALL_DIAMOND)
    basic.pause(500)
    basic.show_icon(IconNames.HEART)
    basic.pause(500)
    basic.clear_screen()
input.on_button_pressed(Button.A, on_button_pressed_a)
```

#### Job 3: a combo score
In lots of games, getting things right **in a row** scores more each time: your **streak**. Button A means "I got one right": the streak goes up by 1, and you score **10 times your streak** (10, then 20, then 30...). Button B means "I missed": the streak goes back to 0.
- **Blocks:**
  1. Make two variables (in **Variables**): `score` and `streak`. In **on start**, **set** both **to** 0.
  2. **On button A pressed** → **change** `streak` **by** 1. Then **set** `score` **to** ( `score` **+** ( 10 **×** `streak` ) ): that's a **+** block from **Math** with a **×** block inside it. Build it from the inside out. Then **show number** `score`.
  3. **On button B pressed** → **set** `streak` **to** 0, and **show icon** (a cross).
- **Python:**

```python
score = 0
streak = 0

def on_button_pressed_a():
    global score
    global streak
    streak = streak + 1
    score = score + 10 * streak
    basic.show_number(score)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global streak
    streak = 0
    basic.show_icon(IconNames.NO)
input.on_button_pressed(Button.B, on_button_pressed_b)
```

Python does the `×` first, then the `+`, like in maths at school.

#### Job 4: give your code to a friend
Imagine your friend wants your 8-ball, at home, with no internet to share it. Both of you: write down how to make it, on paper.
- **Blocks:** describe every block, where it goes and what's in it (or draw them).
- **Python:** copy the code out.

Swap papers. Could you build it again from your partner's paper alone? Which paper was quicker to write?

#### Job 5: see your whole program
Open the biggest program you've made today (the stick person, or Job 2's pictures) and look at it in **Blocks**, then **Python**. Which one fits on the screen? Which is easier to read all at once?

#### Job 6: rename a variable
Open Job 3's combo score. Rename `streak` to `combo` **everywhere** it's used.
- **Blocks:** click the variable's name, then **Rename variable**.
- **Python:** **Ctrl+H**: find `streak`, replace with `combo`, **Replace all**.

Which was easier? (Blocks might win this one! That's fine: it's good at some things.)

#### Job 7: the 7 times table
Show 7, 14, 21... all the way to 84 (7 × 12), one after another.
- **Blocks:** you could use 12 **show number** blocks, or find a loop that does it.
- **Python:**

```python
def on_button_pressed_a():
    for n in range(1, 13):
        basic.show_number(7 * n)
input.on_button_pressed(Button.A, on_button_pressed_a)
```

`range(1, 13)` is the numbers from 1 up to 12 (it stops just *before* 13). Now change it to the 9 times table. Which was quicker to change?

#### Job 8: find the bugs
This should be a dice: shake it for a number from **1 to 6**, and press **A** for a smile. But it has **two bugs**, and neither gets a red squiggle. Both of you copy it into a **New Project**; one of you flips to **Blocks**. Who finds both bugs first, by reading and testing?

```python
def on_gesture_shake():
    basic.show_number(randint(0, 5))
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

def on_button_pressed_a():
    basic.show_icon(IconNames.HAPPY)
input.on_button_pressed(Button.B, on_button_pressed_a)
```

**Stuck?** Try the debugger, further down this page, or make the program tell you what it's doing. Put the number in a variable, `roll = randint(0, 5)`, then add `serial.write_value("roll", roll)` (in Blocks: **serial write value**, in **Advanced** → **Serial**). Shake it a few times, then click **Show data** under the simulator: you'll see every number it picked. Spot anything odd?

#### Job 9: sparkle
Make 100 random LEDs flicker on and off, really fast, like sparkles.
- **Blocks:** **on shake** → **repeat** 100 times: **toggle x** (**pick random** 0 to 4) **y** (**pick random** 0 to 4) (in **Led**, under **more**), then **pause** 20.
- **Python:**

```python
def on_gesture_shake():
    for i in range(100):
        led.toggle(randint(0, 4), randint(0, 4))
        basic.pause(20)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

Now make it 500 sparkles, twice as fast. Which one did you change quicker?

### Then: loops and lists
Python really wins when you do the same thing lots of times. A **loop** does it for you. Type this:

```python
for x in range(5):
    led.plot(x, 2)
    basic.pause(200)
```

**What it means:** `range(5)` is the numbers 0, 1, 2, 3, 4 (five numbers, starting at 0 again!). The loop runs the pushed-in lines once for each, with `x` being that number. `led.plot(x, 2)` lights the LED `x` along and `2` down: so it lights the middle row, one LED at a time.

Flip to Blocks to see it. Now loop through a **list**: a tune as a list of notes (262 is middle C):

```python
notes = [262, 294, 330, 349, 392, 440, 494, 523]

def on_button_pressed_a():
    for note in notes:
        music.play_tone(note, 300)
input.on_button_pressed(Button.A, on_button_pressed_a)
```

`for note in notes:` takes each thing in the list, in order, and calls it `note` while the pushed-in lines run.

**Change it:**
- Write your own tune by changing the numbers (higher numbers are higher notes).
- Light up **every** LED with a loop inside a loop. Hint: `for y in range(5):`, and inside it (pushed in further) `for x in range(5):`, and inside *that* `led.plot(x, y)`.
- Make a list of pictures, `pictures = [IconNames.HEART, IconNames.HAPPY, IconNames.DUCK]`, and loop through it for an animation: `for picture in pictures:`, and pushed in under it, `basic.show_icon(picture)`.

### Then: watch your code run, step by step
When code runs but does the wrong thing, it helps to slow it right down. MakeCode has a **debugger**: a tool that runs your code **one line at a time**, and shows you what's in every variable as it goes. You're in charge of when it moves on.

1. Use the loop that lights the middle row (`for x in range(5):`), in **Python**.
2. Click the **bug button** under the simulator. The debugger's buttons appear above your code, and a **Variables** panel.
3. Add a **breakpoint**, a place where the code will stop and wait: click just to the left of the line number of `led.plot(x, 2)`. A red dot appears.
4. The code runs, and stops at the red dot. That line is highlighted: it's the next one to run. The **Variables** panel shows `x` is 0.
5. Click **Step over**: one line runs, and the highlight moves on. Keep clicking. Watch `x` go up, and the lights come on one at a time.

**Step over or step into?** When the highlighted line uses a `def` of your own, **step into** goes inside it, one line at a time. **Step over** runs the whole thing in one go and stops on the next line. **Continue** runs until the next red dot.

**Try it on a bug:** go back to Job 8's dice. So the debugger can show you the number, put it in a variable first: `roll = randint(0, 5)`, then `basic.show_number(roll)`. Put a red dot on the `show_number` line, shake a few times, and look at `roll` in **Variables** each time it stops. Spot the bug?

### Read the code: what will it do?
Programmers read code much more than they write it. For each one: **don't type it yet**. Read it together and write down what you think the micro:bit will show. Then type it in and check. Were you right? If not, work out why.

```python
x = 2
x = x + 3
x = x * 2
basic.show_number(x)
```

```python
for i in range(3):
    basic.show_number(i)
```

```python
words = ["cat", "dog", "fish"]
basic.show_string(words[len(words) - 1])
```

```python
total = 0
for n in range(1, 5):
    total = total + n
basic.show_number(total)
```

```python
lights = 0
for y in range(5):
    for x in range(5):
        lights = lights + 1
basic.show_number(lights)
```

Now write one for your partner: a short program that does something surprising. Can they work out what it shows before running it?

### Challenges: lists and loops
Done the jobs and read the code? These use lists and loops, and get harder as you go down. Do them on your own or together: in **Python** first, and then, if you dare, try one in **Blocks** too. Which wins?

1. **An excuse machine:** make three lists: `who = ["My dog", "A robot", "My little brother"]`, `did = ["ate", "deleted", "sat on"]` and `what = ["my homework", "the micro:bit", "my lunch"]`. On shake, pick one random thing from each list and join them with `+`, with spaces: `basic.show_string(who[randint(0, len(who) - 1)] + " " + ...)`. Add lots more to each list: the more you add, the sillier it gets.
2. **Decide for me:** a list of things to choose between (games to play, pizza toppings, what to draw). Button A shows a random one. Button B shows **how many** there are (`len`).
3. **Pictures at your speed:** a list of pictures that loops in a **forever**, with a variable `speed` for the pause. Button A makes it faster, B slower. (Remember `global speed`.)
4. **A tune with rhythm:** two lists the same length: `notes`, and `beats` for how long each lasts (try 200 and 400). Loop with `for i in range(len(notes)):` and play `notes[i]` for `beats[i]`. Write a tune you know.
5. **Edge runner:** one LED runs all the way round the edge of the screen. Four loops: along the top (`led.plot(x, 0)`), down the right side, back along the bottom, up the left side. Use `led.unplot` to switch each one off after it moves on.
6. **Fill it up:** light the LEDs one by one, row by row, until the whole screen is on, then switch them off one by one, the other way. Hint: a loop inside a loop, and `range(4, -1, -1)` counts backwards: 4, 3, 2, 1, 0.
7. **Your own job:** invent a job you think Python would win, or one where you think Blocks would. Try it both ways with your partner. Were you right?

### Talk about it
When would you still use Blocks? (There are good answers! Blocks are great for starting out, and for seeing the shape of a program.) When would you rather type?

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
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, about **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack). Everything we do in class also works in the simulator at home, for free.

---

[← Week 3](week_3.md) · [All weeks](students.md) · [Week 5 →](week_5.md)
