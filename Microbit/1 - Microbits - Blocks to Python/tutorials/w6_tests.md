# Week 6 · micro:bits: Blocks to Python
## Tests that check your code for you
A problem real programmers have all the time: you fix a bug, later you change something else... and the old bug comes back, without you noticing. The answer is **automated tests**: little bits of code whose only job is to check your other code, every time it runs. If you break something, a test tells you straight away.

You'll add tests to your [detector](w6_detector.md), in https://python.microbit.org/. No detector? Start a **New project** (on the editor's **Home** page) with `from microbit import *` and the two pieces of code below: the tests work on their own.

![python.microbit.org with the serial panel open: the tests ran and printed "All tests passed".](../images/week_6/tests.png)

### Put the maths in a function
The detector's maths turns a signal strength into a level from 0 to 9. Put it in a **function** of its own (named lines you can use again), so it can be tested on its own. It goes near the top, under the `import` lines, with your `NEAR` and `FAR` (if they're already in your detector, move them up here rather than typing them twice):

```python
NEAR = -46   # your "right next to it" number: shows 9
FAR = -100   # your "as far as you're allowed" number: shows 0

def level_for(strength):
    level = (strength - FAR) * 9 // (NEAR - FAR)
    return min(9, max(0, level))
```

(In your detector, use `level = level_for(strength)` in place of the two `level =` lines.)

### Write down what you expect
Just under the function, write down what you **expect** it to give, as tests:

```python
assert level_for(FAR) == 0          # as far as you're allowed: 0
assert level_for(NEAR) == 9         # right next to it: 9
assert level_for(FAR - 50) == 0     # even further: never less than 0
assert level_for(NEAR + 10) == 9    # even closer: never more than 9
print("All tests passed")
```

The tests use your own `NEAR` and `FAR`, so they still work when you tune them.

`assert` means "this **must** be true". If it is, nothing happens, and the program carries on. If it isn't, the program stops with an `AssertionError`, and the line number tells you which test failed.

**Test it:** press **▶** on the simulator and click **Show serial** under it. You should see `All tests passed`.

### Try it
- **Break it on purpose:** change the `9` in `min(9, ...)` to `8`, and run it in the simulator (or [send your code to the micro:bit](../week_6.md#send-it-to-your-microbit)). Which test catches it? Put it back.
- **Add a test of your own:** with `NEAR` -46 and `FAR` -100, what should `level_for(-73)` be? Work it out on paper first, then add a test. (Halfway between should be about halfway up.)
- **Tuning `NEAR` and `FAR`?** The tests above follow them. But a test with a fixed number, like your `-73` one, needs changing to match: the tests are where you write down what you *want* the code to do.

Big programs, like games and apps, have thousands of tests, run by a computer every time anyone changes anything. Even this course has them: a computer runs every piece of code on these pages once a week, and every time we change a page, in the real editors, and tells us if anything's stopped working ([how we test it](https://github.com/mtg101/CCC/blob/main/TESTS.md)). Want to know more? Khan Academy has two short videos (watch them at home): [Unit testing](https://www.youtube.com/watch?v=3OmfTIf-SOU) and [Debugging with test cases](https://www.youtube.com/watch?v=eNmRjbVIZ0s).

---

Back to [Week 6's page](../week_6.md).
