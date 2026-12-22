# Week 5 · micro:bits: Blocks to Python
## Find your way round the editor
Nothing to make yet: a quick tour of the editor you use for the rest of the course. No blocks, but plenty of help. Open https://python.microbit.org/, start a **New project** (like [Start here](../week_5.md#start-here-make-it-talk)), and have a look round:

![The python.microbit.org editor, with its parts numbered: 1 Home (your projects) at the top, 2 Reference and 3 API down the left, 4 your code in the middle, 5 the simulator and its ▶ button top right, 6 the sensors under it, and 7 the Send to micro:bit button at the bottom](../images/week_5/editor.png)

- **At the top: Home.** Back to the Home page: **My projects** (everything you've made on this laptop, kept in its browser: click one to carry on) and **New project**. The name next to it is your project's: click it to change it.
- **On the left: Reference.** Click it and it opens; click it again to fold it away. Everything the micro:bit can do, in groups (display, buttons, sound, radio...), each with a little example. **Drag an example into your code**, or copy it, then change it. **Ideas**, under it, has whole projects to try, and **Files** shows the files in your project (just `main.py`, your program, for now).

  ![The Reference tab open on the left: Variables, Display, Buttons, Loops, Logic, Accelerometer, each with a picture: click one to see its examples](../images/week_5/reference.png)

- **Also on the left: API.** The full list of everything in MicroPython for the micro:bit, a part (programmers say a **module**) at a time: `display`, `music`, `speech`, `radio`, `log` and more, with what each thing does. It's where the hidden extras live: dozens of built-in pictures (try `Image.GIRAFFE`), sound effects, tunes, and ways to make speech sound different.
- **On the right: the simulator.** A pretend micro:bit that runs your code: press **▶** to start it. Under it are the **sensors**: sliders for temperature, light and sound, and buttons to shake or tilt it. So you can test a thermometer without a heater!
- **The dot popup:** type `display.` (with the dot) and a list pops up of everything `display` can do, just like MakeCode in Week 3. The arrow keys and **Enter** pick from it. Type the `(` and it tells you what goes in the brackets. Hover over any name to see what it does.

  ![Typing display. makes a list pop up of everything display can do](../images/week_5/dot_popup.gif)

- **Red squiggles** under your code mean a bug (like MakeCode's in Week 3): hover over one to read what's wrong.

### Explore it
Find three things in **API** you didn't know the micro:bit could do. Try one: type it into your code, then press **▶** on the simulator.

---

Done? Go back to the tab with [Week 5's page](../week_5.md), and try something else from **More**.
