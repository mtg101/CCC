# Week 3 · micro:bits: Blocks to Python
## Challenges: Python first
MakeCode: https://makecode.microbit.org/ · Stuck on a name? The [cheat sheet](../cheatsheet.md).

![Challenge 3's rocket, drawn on the simulator's lights at the end of its countdown.](../images/week_3/rocket.png)

Got the hang of it? These start in **Python**: type them in a **New Project**, and only flip to **Blocks** at the end, to see what you made. Stuck on one line? Use the trick: flip, add that one block, flip back. They get harder as you go down.

1. **A thermometer with opinions:** **if** it's below 18, show "COLD", **elif** below 24, a happy face, **else** "HOT". Use `input.temperature()`. Flip to Blocks: what did `elif` turn into?
2. **Both buttons:** add something for A and B pressed together (hint: `Button.AB`).
3. **Rocket launch:** on button A, count down from 10 to 1, then show a rocket you drew and play a sound. Use a `for` loop: `for i in range(10):` counts 0 to 9, so what do you show to count *down*? (Hint: `10 - i`.)

4. **Your own `def`:** write `def celebrate():` with a picture and a tune inside. Then use `celebrate()` in **three** places: on button A, on shake, and on logo pressed. Change the tune once, and all three change. What does it look like in Blocks?
5. **A stopwatch:** button A remembers the time (`start = input.running_time()`), and button B shows how many seconds have passed since. `running_time` is in milliseconds: there are 1000 in a second. (Remember `global start`.) Count to 10 in your head, then check: how close were you?
6. **Higher or lower:** the micro:bit picks a secret number from 1 to 10 (`randint(1, 10)`). Button A adds 1 to your guess and shows it. Button B checks: a tick if you're right, "UP" if the secret's higher, "DOWN" if it's lower. Then a new secret, and keep score?
7. **Week 2's radio, in Python:** with a partner, type your own radio project from Week 2 (Morse code, a remote control, a guard alarm) in Python, without any blocks.

---

Back to [Week 3's page](../week_3.md).
