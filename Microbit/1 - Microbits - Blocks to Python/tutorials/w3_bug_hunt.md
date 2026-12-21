# Week 3 · micro:bits: Blocks to Python
## Bug hunt
You'll break your code on purpose, and learn what the red squiggles mean. Use the Hello program you typed in [Type one yourself](w3_type_your_own.md), in [MakeCode](https://makecode.microbit.org/), in **Python**. (Not got it? Type that page's program first: it takes five minutes.)

A **bug** is a mistake in code. Everyone makes them, every day, even people who code for a job. Finding and fixing them is called **debugging**.

The editor spots some bugs for you: it puts a **red squiggly line** under the problem, like a spelling mistake. Hover your mouse over it to read what's wrong. The message can be confusing, but it tells you **where** to look. (Some bugs get no squiggle at all: the code runs, but does the wrong thing. You find those by testing.)

![A squiggle, for example: the Hello program's def line for button A with its colon missing: a small red squiggle after the brackets, and hovering over it says: expecting ':'.](../images/week_3/squiggle.png)

### Make bugs on purpose
Break your code one way at a time. Read the red squiggle, then fix it before the next one (**Ctrl+Z** undoes your last change). **Predict first:** before each one, guess: will it get a red squiggle, and where?
- Delete the `:` at the end of a `def` line
- Remove the spaces in front of `basic.show_icon(...)`
- Change `Button.A` to `button.a`
- Delete one of the `"` marks
- Misspell `show_string` as `show_strng`

What happens if you try to flip to Blocks while there's a bug?

### From now on
When you get a squiggle: read it, look at that line (and the one above it), and check the fussy bits: spelling, capitals, brackets, quotes, colons and indents.

---

Done? Go back to the tab with [Week 3's page](../week_3.md) for the next one: variables, with the official [Counter](https://microbit.org/projects/make-it-code-it/counter/), then [a hungry pet](w3_hungry_pet.md).
