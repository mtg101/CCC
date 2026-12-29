# micro:bits: Blocks to Python
## Week 4: Why Type? Blocks vs Python
Week 4 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-4](https://mtg101.github.io/CCC/mb-btp-4)** ([TV version](https://mtg101.github.io/CCC/mb-btp-4/tv))

How every class works: [the course page](README.md#for-students-how-every-class-works). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks and Python side by side.

**Asking for help?** Say what you're trying to do and what happens instead, like "my magic 8-ball only ever says the first answer in the list", not just "it's broken".

Blocks and Python can do the same things in MakeCode. So why do programmers type? Today you find out for yourselves, **in pairs**: first some jobs side by side, **one of you in Blocks, the other in Python**, then both of you in Python together.

**Coming up, at the end:** this week's big project, Copy me: a memory game, built with a list that grows. First, a warm up, to get you there.

**Getting to Python:** use the switch at the top of MakeCode. If its second half says **JavaScript**, click the arrow ▾ next to it and pick **Python** (code with `{ }` and `;` is JavaScript).

### Start here: what's a list?
A variable is a box that holds **one** thing (Week 3's `food = 3`). A **list** holds **lots** of things, in order, under one name, in square brackets:

```python
answers = ["Yes", "No", "Maybe"]
basic.show_string(answers[1])
```

Type it in a **New Project** in Python, in MakeCode: https://makecode.microbit.org/ Which word shows? Every thing in a list has a **number** saying where it is (programmers say its **index**), and the numbers **start at 0**, like floors in a UK building: the ground floor is floor 0. So `answers[0]` is `"Yes"`. Change the `1` to `0`, then `2`. What happens with `3`?

![The simulator's micro:bit scrolling the word "No": answers[1] is the second thing in the list, because the numbers start at 0.](images/week_4/list.gif)

### Today
Each one opens in a new tab. Go in order.

**Warm up:**
1. **[A magic 8-ball, two ways](tutorials/w4_magic_8ball.md):** one of you in Blocks, one in Python, 6 answers each. Then add 4 more: which one needs fixing?
2. **[Two races](tutorials/w4_two_races.md):** make everything twice as fast, and the 7 times table. **Swap** who does Blocks and who does Python.
3. **[Loops and lists](tutorials/w4_loops_and_lists.md):** where Python really wins. Both of you in Python now: one types, one checks, then swap.
   - Then the official **[Poetry generator](https://microbit.org/projects/make-it-code-it/poetry-generator/)**: random phrases for a poem or a story. Build it from its page's **MakeCode** code, flip it, find its lists.
4. **[Find the bugs, with the debugger](tutorials/w4_debugger.md):** watch your code run one line at a time, and catch two bugs that get no red squiggle.

**This week's big project: Copy me, a memory game**

![Copy me in the simulator: it shows a left arrow and a right arrow, then A and B are pressed to copy them, and it shows a tick.](images/week_4/copy_me.gif)

5. **[Copy me: a memory game](tutorials/w4_copy_me.md):** a list that grows, and a loop that shows it: this week's ideas in one real game. Then flip it to Blocks: which would you rather build?

### Talk about it
Which was quicker, and which was easier? When would you still use Blocks? (There are good answers! Blocks are great for starting out, and for seeing the shape of a program.) When would you rather type?

### Struggling with Python?
That's fine: you can do this week in Blocks.
- **The 8-ball and the races:** be the Blocks partner, every time. Your partner does the Python, and you compare.
- **Loops and lists, the debugger and Copy me:** put the tutorial's Python into MakeCode, flip to **Blocks**, and work on the blocks: what does each one do? Change something, and flip back to see what changed in the Python.
- A few programs on these pages don't fit in Blocks (part of them turns into a grey block): ask an assistant which.

### More
- **[Read the code](tutorials/w4_read_the_code.md):** five short programs. What will each one show? Work it out before you type it.
- The official **[Magic 8-ball](https://microbit.org/projects/make-it-code-it/magic-8ball/)**: how is it different from yours?
- The official **[Activity picker](https://microbit.org/projects/make-it-code-it/activity-picker/)**: the micro:bit decides what to do.
- **[More jobs, two ways](tutorials/w4_more_jobs.md):** a waving stick person, a combo score, renaming a variable (Blocks might win!), and sparkles.
- The official **[Times tables tester](https://microbit.org/projects/make-it-code-it/times-tables-tester/)**: test your times tables.
- **[Challenges: lists and loops](tutorials/w4_challenges.md):** an excuse machine, a tune with rhythm, an edge runner, and more.

### Download it to your micro:bit
Try it in the simulator first. Then plug your micro:bit in with the USB cable and click **Download**.
- **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps, click your micro:bit in the list, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
- **After that,** **Download** puts it straight on. Changed your code? Download it again.

### Before you go
- **Show your family** what you made at pickup: leave it running on your micro:bit.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, take a photo of the **link**, or copy it onto paper. It opens in MakeCode at home, no account needed. Anyone with the link can see it, so don't put your full name, school or photo in it. More: [Keeping your projects](../saving.md).
- **Missed this class, or want to play at home?** [The finished code](tutorials/w4_finished_code.md): every program from this week's tutorials, ready to copy and paste. **Not in class:** you learn by typing it and fixing it, so if you're stuck, ask an assistant.

### For families
- **What we did:** Your child raced Blocks against typed Python to see why programmers type, used lists and loops, found bugs with the debugger, and made a copy-me memory game.
- **At home:** Open their **Share** link, or copy a program from [the finished code](tutorials/w4_finished_code.md). No micro:bit needed: every project runs in the editor's **simulator**, the picture of a micro:bit on screen.
- **Want to buy the kit to try at home?**
  - **A micro:bit:** the **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).

---

[← Week 3](week_3.md) · [All weeks](README.md#the-six-weeks) · [Week 5 →](week_5.md)
