# Week 4 · micro:bits: Python Hackers
## Change it, and challenges: more roads
Start with a quick change, then pick a challenge: they get harder as you go down. The Python editor: https://python.microbit.org/

![Following a line: when both sensors see black, it goes straight on; when only the left one does, it turns left; when only the right one does, it turns right.](../../ideas/line_follow.png)

- Add a new bend, or a wiggle, to your road. Can your robot still do it?
- Make the car beep (a horn) when it stops for something in the road.
- Show a different face for each way it's turning.
- Let **B** pause it, and **A** carry on, instead of stopping.

### Challenges
They get harder as you go down.
1. **Against the clock:** time three laps with a phone's stopwatch (an assistant's), then tune `SPEED` and `TURN` to beat your time without leaving the road. Write every try in your test table. Then race the other pair's code on the same robot and road: same laps, same rules.
2. **Smoother:** turn gently at first, and harder the longer it's been off-centre. Count how many times round the loop it's been turning (`turning = turning + 1`, back to 0 when both sensors see black), and make the turn bigger as the count goes up.
3. **A room it can't escape:** make a "room" with a border of black tape all round, and a box or two inside as furniture. Turn your robot into a robot vacuum that wanders about inside: when a line sensor sees the border, it backs off and turns away; when the distance sensor sees furniture, the same.
4. **A program written in tape:** lay strips of tape across a straight run on the floor, in groups: one strip, a gap, then two strips close together. The robot drives straight (not following a line), counts the strips in each group, and does what the number says: 1, beep; 2, spin; 3, dance. A program a robot reads off the floor, like a barcode!
5. **A convoy:** team up with another pair, and put both robots on one road. Your self-driving car already stops for things in front: does the second robot follow the first round the road without ever touching it?
6. **Night driving:** `left, right = robot.light()` says how bright it is on each side, 0 to 1023. Turn the headlights on only when it's dark (cover the robot with a box, or turn off the lights if an assistant says yes).

### More to try
Still going? Pick any of these: they're not in order.
- **A city:** join your town to the next pair's, with a road between them (black tape), and parking bays and signs. Can both robots drive the whole city?
- **Count the laps:** add a strip of tape across the road at the start line, and a bit of the road the robot drives straight over. Can it tell the start line from the road? (With only two sensors, it's hard: why?)
- **Log the journey:** `print` what the sensors see and what the wheels do, every time round, with the cable in and the robot on a box, wheels up. Slide the road under it by hand. Does what it thinks match what you'd do?
- **Turn right only:** can you make a road the robot can only follow if it never turns left? What does that teach you about the code?

---

Back to [Week 4's page](../week_4.md).
