# Week 2 · micro:bits: Python Hackers
## Change it, and challenges: more on the screen
Start with a quick change, then pick a challenge: they get harder as you go down. The Python editor: https://python.microbit.org/

- Make the pen move 2 dots at a time. Faster? Smoother?
- Press **A** to clear the screen (`oled.clear()`) and start a new drawing.
- Show a fourth line on the dashboard: how long the micro:bit's been on, `running_time() // 1000`, in seconds.
- Make the tilt gentler or stronger. Which number?
- Make the parking sensor show **STOP!** when you're closer than 5 cm.

### Challenges
They get harder as you go down.
1. **Draw a picture** with `oled.rect()` and `oled.circle()` (`oled.circle(64, 32, 10)` is a circle in the middle, 10 dots from its centre to its edge): x goes from 0 to 127, y from 0 to 63. A house? A face? A robot?

   ![Challenge 1 on the screen: a house made of rectangles, with a roof of two lines, and a circle for the sun.](../ideas/screen_house.png)

2. **Hottest and coldest:** remember the highest and lowest temperature since it was switched on, and show them under the temperature. (Hint: two variables, and `if` the new one's bigger.)
3. **A pen that lifts:** press **B** to lift the pen (it moves without drawing) and press it again to put it down. Show a small cross where the pen is when it's up.
4. **A menu:** the screen shows three choices (Draw, Dashboard, Game). **Down** moves an arrow down the list, and **right** picks one. (Hint: a variable for which line the arrow's on, and `% 3` to go back to the top.)
5. **Catch:** a basket (a short line) along the bottom moves with left and right. A dot falls from the top: catch it, and it falls again from somewhere new. Keep score.
6. **A maze:** draw a maze with lines, and steer a dot from the start to the end. Touch a wall, and you go back to the start. (Hint: remember where the walls are as rectangles, and check before you move.)
7. **Snake:** a snake that keeps moving the way you last pressed, getting longer each time it eats a dot. Hit yourself, and it's game over. (Hint: keep the snake's squares in a list; each step, add a new head and remove the tail.)

### More to try
Still going? Pick any of these: they're not in order. Some use the micro:bit's own sensors, and some need another pair.
- **A name badge:** your name in the middle of the screen, with a rectangle round it as a frame. Then make the frame flash.
- **A spirit level:** a circle in the middle of the screen, and a dot that rolls the way you tilt. Can you keep the dot in the circle?
- **A quiz:** a question on the screen, **left** for true and **right** for false, and a score at the end. Write five questions, in a list.
- **A dice you can see:** shake it, and draw the dots of a dice with `oled.circle(x, y, 4, fill=True)`, the way a real dice looks.
- **A clock:** count the time since it started, as minutes and seconds, like `2:07`. (Hint: `// 60` and `% 60`. What goes wrong at 2:7, and how do you add the 0?)
- **A sound meter:** a bar across the screen that grows with `microphone.sound_level()`, like a music studio.
- **Messages on the big screen** (with another pair): send words by radio, and show them on each other's screens. (That's Week 5's big idea: you're ahead!)

---

Back to [Week 2's page](../week_2.md).
