# micro:bits: Blocks to Python
## Week 6: Radio Treasure Hunt
Week 6 of 6. Python again: https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-6](https://mtg101.github.io/CCC/mb-btp-6)** ([TV version](https://mtg101.github.io/CCC/mb-btp-6/tv))

How every class works, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) has MakeCode and MicroPython side by side.

**Asking for help?** Say what you're trying to do and what happens instead, like "my detector shows the beacon's signal, but the number doesn't change when I walk closer", not just "it's broken".

Today you work **in pairs**, and your pair plays against another pair. Each pair makes a **beacon**: a micro:bit that beeps by radio, over and over. Then you hide your beacon, and hunt for the other pair's with a **detector**: a micro:bit that shows how strong the signal is. The stronger the signal, the closer you are.

Agree the plan and the test, one of you builds while the other tests, then swap. **Build and test everything in the classroom first:** the hunt starts when an assistant says.

### Quick win: the beacon
Ask an assistant for your pair's **radio group number**. On one micro:bit:

```python
from microbit import *
import radio

radio.on()
radio.config(group=7)   # your pair's number

display.show(Image.HEART)
while True:
    radio.send("beep")
    sleep(200)
```

Send it to the micro:bit, and put the battery pack on. It's beeping (by radio: you can't hear it).

### Then: the detector
On the other micro:bit. `radio.receive_full()` gives you the message, **how strong the signal was**, and the time it arrived. Strength is a number from about -40 (right next to it) down to about -100 (far away).

```python
from microbit import *
import radio

radio.on()
radio.config(group=7)   # the number of the beacon you're hunting

while True:
    details = radio.receive_full()
    if details:
        message, strength, time = details
        display.scroll(strength)
    sleep(50)
```

Test it: walk the detector away from your beacon, then back. Watch the number change.

### Then: warmer, colder
A scrolling number is slow to read while you walk. Turn the strength into a **level from 0 to 9**, and show that instead:

```python
        level = (strength + 100) // 6
        level = min(9, max(0, level))
        display.show(level)
```

(Put these lines in place of `display.scroll(strength)`, pushed in the same amount.) -100 gives 0, and -46 or stronger gives 9. `//` divides and throws away the remainder.

- **Change it:** the 100 and the 6 decide how far away 0 and 9 are. Hide the beacon in the next room: does the level still change? Change the numbers until 9 means "it's right here".

### Then: smooth it out
Signal strength jumps about, even when you stand still. Smooth it by taking the **average** of the last 5 readings, with a list. Before the `while True:`, add:

```python
readings = []
```

Then, after `message, strength, time = details`:

```python
        readings.append(strength)
        if len(readings) > 5:
            readings.pop(0)
        strength = sum(readings) // len(readings)
```

`append` adds to the end of the list, `pop(0)` takes the oldest one off the front (it's item 0!), and `sum` adds them all up.

- **Change it:** average 10 readings instead of 5. Is it smoother? Is it slower to change?

### Then: beep closer
Find it with your ears as well as your eyes: add `import music` at the top, and after `display.show(level)`:

```python
        music.pitch(200 + level * 100, 50)
```

The closer you get, the higher the beep.

### The hunt
1. **Team up with another pair**, and tell them your beacon's group number. They tell you theirs. Change your detector's group to **their** number, and send it again.
2. **Hide your beacon** while they hide theirs, then swap over and hunt. Stay with your partner the whole time.
3. Found it? Bring it back, and hide it somewhere harder.

**The rules:**
- **Stay on our floor**, and **don't cross the bridge** over the entrance. Only go into the rooms an assistant says are ours.
- **Walk**, don't run.
- Hide it where people can see it if they look: not inside bags, cupboards or anything that closes, and nowhere you have to climb.
- Come back to the classroom when an assistant calls time.

### Make it harder
- **A quieter beacon:** add `power=1` to the beacon's `radio.config` (it goes from 0 to 7, normally 6). Now the signal's weaker, so you have to get closer.
- **Two beacons** on the same group: which one are you getting closer to?
- **A timer:** the detector counts how long the hunt takes. Can you beat your best?
- **Found it!** When the level gets to 9, the detector plays a tune and shows a happy face.

### Challenges: more radio
For while the other pair is hiding, after the hunt, or if you finish early. They get harder as you go down.

1. **Which way is it?** Your body blocks radio a bit. Stand still, hold the detector against your chest, and turn round slowly. Is the level highest when you face the beacon, or when your back's to it? Use it in the next hunt.
2. **A bar instead of a number:** show the level as rows lighting up from the bottom, like a phone's signal bars. `display.set_pixel(x, y, 9)` lights one LED (x across, y down, 0 to 4). A loop inside a loop, and `display.clear()` first.
3. **A treasure with a secret:** the beacon sends a secret word instead of `"beep"`. The detector only shows the word when the level is 8 or more: you have to really find it to read it.
4. **Warmer, colder, out loud:** keep the last level in a variable. With `import speech`, if the new level is higher, say "warmer"; if it's lower, say "colder". (Only say it when the level changes, or it'll never stop talking!)
5. **A beacon that knows it's been found:** when the detector reaches 9, it sends `"found"` back, on the same group. The beacon listens with `radio.receive()` between beeps, and when it hears `"found"` it plays a tune and shows a happy face. Now both ends talk!
6. **Measure it, like a scientist:** stand 1 step from the beacon and write down the strength (the smoothed one). Then 2 steps, 4 steps, 8 steps, and through a wall. Does doubling the distance always drop it by the same amount? Does a wall or a person in the way matter more? Easier with Week 5's tricks: `log` the strength as you walk (battery pack on), then read the table in **MY_DATA** back in the classroom.
7. **Two treasures:** each pair's beacon sends its own name (`"red"`, `"blue"`) on one shared group. The detector keeps a strength for each name, in two variables, and button A switches which one you're hunting. Team up with another pair and hide both.

### Then: tests that check your code for you
Here's a problem real programmers have all the time. You fix a bug, then later you change something else... and the old bug comes back, without you noticing. The answer is **automated tests**: little bits of code whose only job is to check your other code. Every time you run them, they check everything, in a blink. If you break something, a test tells you straight away.

Try it on your detector's level maths. First, put the maths in a function of its own, so it can be tested on its own:

```python
def level_for(strength):
    level = (strength + 100) // 6
    return min(9, max(0, level))
```

(In your detector, use `level = level_for(strength)` in place of the two `level =` lines.) Then, at the top of the program, just after the function, write down what you **expect** it to give, as tests:

```python
assert level_for(-100) == 0    # far away: 0
assert level_for(-46) == 9     # right next to it: 9
assert level_for(-200) == 0    # never less than 0
assert level_for(-30) == 9     # never more than 9
print("All tests passed")
```

`assert` means "this **must** be true". If it is, nothing happens, and the program carries on. If it isn't, the program stops with an `AssertionError`, and the line number tells you which test failed.

- **Break it on purpose:** change the `9` in `min(9, ...)` to `8`, and send it. Which test catches it? Put it back.
- **Add a test of your own:** what should `level_for(-73)` be? Work it out on paper first, then add a test.
- **Changing the numbers on purpose** (to make 9 mean "closer")? Then change the tests to match: the tests are where you write down what you *want* the code to do.

Big programs, like games and apps, have thousands of tests, run by a computer every time anyone changes anything. Want to know more? Khan Academy has two short videos (watch them at home): [Unit testing](https://www.youtube.com/watch?v=3OmfTIf-SOU) and [Debugging with test cases](https://www.youtube.com/watch?v=eNmRjbVIZ0s).

### How real programmers work
You've already used lots of the habits professional programmers use every day:
- **Small steps, tested as you go.** Today: beacon, then detector, then levels, then smoothing, testing each one before the next. Never write a lot of code and test it all at the end.
- **Working in pairs** (Weeks 2, 4 and 6). Professionals call it **pair programming**, and lots of teams work this way: one types, one checks, then swap.
- **Debugging:** the debugger (Week 4), `print` (Week 5), and reading error messages.
- **Tests that run themselves** (above).
- **Good names.** `level_for(strength)` says what it does; `f(s)` doesn't. You'll read your code far more often than you write it.
- **Comments.** A `#` starts a note for humans, which Python ignores: `# your pair's number`. Explain *why*, not just what.
- **Reading the docs.** The **Reference** and **API** tabs (Week 5) and the cheat sheet. Nobody remembers every name: looking things up is normal.
- **Explain it to a duck.** Stuck? Explain your code, line by line, out loud, to someone (or a toy, or a duck). Halfway through, you often spot the bug yourself. Programmers really do this: it's called **rubber duck debugging**.
- **Keeping old versions.** Your **Share** links in MakeCode keep a copy of your project as it was. Professionals use a tool called **git** that keeps every version of every file, so they can always go back.

### The same Python runs everywhere
The Python you've learned (variables, `if`, `while`, `for` loops, lists, `random.choice`, your own functions) works the same on a laptop, a Raspberry Pi, a website or a games server. Only the micro:bit bits (`display`, `button_a`, `speech`) are special. Want more Python? Ask an assistant which club course is next.

**Show your family** your detector at pickup. Got two micro:bits at home? Hide a beacon for them to find.

### Send it to your micro:bit
Try your code in the editor's simulator first, then:
1. Plug your micro:bit into the laptop with the USB cable.
2. Click **Send to micro:bit**. The first time, follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
3. Watch the light on the back flash. Now your Python is on the real micro:bit!
4. Plug in the battery pack, unplug the cable, and try it.
5. Changed your code? Send it again.

**Send to micro:bit** doesn't work? Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.

### Before you go
- Bring back both micro:bits, switch off the battery packs, and check nothing's still hidden!
- python.microbit.org has no share links. Everything on this page is here to type in again at home: copy **your own changes** onto paper before you go. More: [Keeping your projects](../saving.md).
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, about **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack). Everything we do in class also works in the simulator at home, for free.

---

[← Week 5](week_5.md) · [All weeks](students.md)
