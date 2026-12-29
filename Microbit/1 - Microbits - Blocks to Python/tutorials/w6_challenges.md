# Week 6 · micro:bits: Blocks to Python
## Challenges: more radio
For while the other pair is hiding, after the hunt, or if you finish early. They get harder as you go down. Most change your detector or your beacon, in https://python.microbit.org/: no detector yet? Make it first with [Build your detector](w6_detector.md) (and the beacon with [Make your beacon](w6_beacon.md)).

![Challenge 3, signal bars: three rows lit from the bottom of the simulator's lights, like a phone's signal.](../images/week_6/bars.png)

1. **Which way is it?** Your body blocks radio a bit. Stand still, hold the detector against your chest, and turn round slowly. Is the level highest when you face the beacon, or when your back's to it? Use it in the next hunt.
2. **Lost it?** When the beacon's out of range, the detector keeps showing its last level, which is wrong. Make it show 0 when it's heard nothing for 3 seconds. Keep the time of the last message (`last = running_time()` when one arrives: `running_time()` is how many milliseconds the micro:bit has been on), and in the loop, `if running_time() - last > 3000:` show 0.
3. **A bar instead of a number:** show the level as rows lighting up from the bottom, like a phone's signal bars. `display.set_pixel(x, y, 9)` lights one LED (x across, y down, 0 to 4). A loop inside a loop, and `display.clear()` first.
4. **A treasure with a secret:** the beacon sends a secret word instead of `"beep"`. The detector only shows the word when the level is 8 or more: you have to really find it to read it. The `message` from `receive_full()` isn't words yet: it's **bytes**, with 3 extra bytes on the front that the radio adds. `word = str(message[3:], "utf8")` skips those 3 and turns the rest back into words.
5. **Warmer, colder, out loud:** keep the last level in a variable. With `import speech`, if the new level is higher, say "warmer"; if it's lower, say "colder". (Only say it when the level changes, or it'll never stop talking!)
6. **A timer:** the detector counts how long the hunt takes. Button A starts it: `start = running_time()` (the milliseconds since the micro:bit was switched on). When the level reaches 9, it stops, and shows how many seconds went by: `(running_time() - start) // 1000`. Keep your best time in a variable. Can you beat it?
7. **A beacon that knows it's been found:** when the detector reaches 9, it sends `"found"` back, on the same group. The beacon listens with `radio.receive()` between beeps, and when it hears `"found"` it plays a tune and shows a happy face. Now both ends talk!
8. **Measure it, like a scientist:** stand 1 step from the beacon and write down the strength (the smoothed one). Then 2 steps, 4 steps, 8 steps, and through a wall. Does doubling the distance always drop it by the same amount? Does a wall or a person in the way matter more? Easier with Week 5's [data log](w5_data_log.md): `log` the strength as you walk (battery pack on), then read the table in **MY_DATA** back in the classroom.
9. **Two treasures:** each pair's beacon sends its own name (`"red"`, `"blue"`) on one shared group. (Turn each message back into words first, as in challenge 4.) The detector keeps a strength for each name, in two variables, and button A switches which one you're hunting. Team up with another pair and hide both.

---

Back to [Week 6's page](../week_6.md).
