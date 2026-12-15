# Week 4 · micro:bits: Blocks to Python
## Challenges: lists and loops
Six challenges with lists and loops, getting harder as you go down. Do them on your own or together, each in a **New Project** in MakeCode: https://makecode.microbit.org/. Type them in **Python** first (the switch at the top: if it says **JavaScript**, click the arrow ▾ and pick **Python**). Then, if you dare, try one in **Blocks** too. Which wins? New to lists and loops? Start with [Loops and lists](w4_loops_and_lists.md). Stuck on a name? The [cheat sheet](../cheatsheet.md).

![The edge runner challenge: one light runs all the way round the edge of the screen.](../images/week_4/edge_runner.gif)

1. **An excuse machine:** make three lists: `who = ["My dog", "A robot", "My little brother"]`, `did = ["ate", "deleted", "sat on"]` and `what = ["my homework", "the micro:bit", "my lunch"]`. On shake, pick one random thing from each list and join them with `+`, with spaces: `basic.show_string(who[randint(0, len(who) - 1)] + " " + ...)`. Add lots more to each list: the more you add, the sillier it gets.
2. **Decide for me:** a list of things to choose between (games to play, pizza toppings, what to draw). Button A shows a random one. Button B shows **how many** there are (`len`).
3. **Pictures at your speed:** a list of pictures that loops in a **forever**, with a variable `speed` for the pause. Button A makes it faster, B slower. (The button `def`s that change `speed` need `global speed`.) Don't let it go below 100: in A's `def`, only take 100 off **if** `speed > 100`.
4. **A tune with rhythm:** two lists the same length: `notes`, and `beats` for how long each lasts (try 200 and 400). Loop with `for i in range(len(notes)):` and play `notes[i]` for `beats[i]` with `music.play_tone`. Write a tune you know.
5. **Edge runner:** one LED runs all the way round the edge of the screen. Four loops: along the top (`led.plot(x, 0)`), down the right side, back along the bottom, up the left side. Use `led.unplot` to switch each one off after it moves on.
6. **Fill it up:** light the LEDs one by one, row by row, until the whole screen is on, then switch them off one by one, the other way. Hint: a loop inside a loop, and `range(4, -1, -1)` counts backwards: 4, 3, 2, 1, 0.

---

Back to [Week 4's page](../week_4.md).
