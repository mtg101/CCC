# Week 3 · micro:bits: Python Hackers
## Change it, and challenges: more robots
Start with a quick change, then pick a challenge: they get harder as you go down. The Python editor: https://python.microbit.org/

![Your robot steers like a tank: drive(60, 60) goes straight on, drive(20, 70) curves left, and drive(-50, 50) spins left on the spot.](../../ideas/tank_steer.png)

Every one of these runs on the robot: try your code in the simulator first (**Show serial** says what the wheels would do), then take your turn on the robot.

- Make the robot drive a triangle (three sides, a third of a turn each), then a circle (one wheel a little faster than the other, for a few seconds).
- Give your pet a sound for each mood.
- Make **A** and **B** together (`button_a.is_pressed() and button_b.is_pressed()`) do a victory spin.
- Show the distance on the micro:bit's screen as a bar: more lights, closer.

### Challenges
They get harder as you go down.
1. **Draw with your robot:** tape a felt tip to the back of the robot (an assistant can help), pen down on a sheet of lining paper, and drive a shape: a square, a star, your initial. (Pen marks only on the paper!)
2. **A robot vacuum:** it drives about, and when something's close, it backs up a little and turns a random amount (`import random`, then `random.randint(300, 900)` milliseconds), then carries on. Count the bumps, and show the count on **B**.
3. **A guard dog:** it sits still, watching. Anything closer than 30 cm: flash the headlights red and blue, sound a siren, and lunge forward a little, then back. Count the intruders. Give it a countdown at the start, so you can get out of the way.
4. **Shy:** the pet runs **away** from your hand and hides in a corner. Then make it brave: it charges, but always stops in time.
5. **Light sensors:** the robot has two more sensors at the front: `left, right = robot.light()` says how bright it is on each side, 0 (dark) to 1023. Shine a phone torch at it (an assistant's), and make it turn towards the brighter side: a **moth**. Then a **cockroach**, which runs from the light.
6. **Remember the moves:** keep a list of every move you do (`moves.append("F")`), then make the robot drive the whole list back to front, in reverse, so it comes home.

### More to try
Still going? Pick any of these: they're not in order.
- **A dance to music:** `music.play(music.NYAN, pin=None, wait=False)` starts a tune while the robot dances. Line the moves up with the beat.
- **Clap to go:** the micro:bit's microphone hears a clap: `microphone.current_event() == SoundEvent.LOUD`. Clap once to start your pet, twice to stop it. (Does it hear claps over its own motors?)
- **Don't pick me up:** the accelerometer knows when it's lifted (`accelerometer.get_z()` changes). Make it squeal and flash red when someone picks it up.
- **Slowest wins:** a race to a line on the floor where the **slowest** robot that still keeps moving wins. No crashing, no touching.

---

Back to [Week 3's page](../week_3.md).
