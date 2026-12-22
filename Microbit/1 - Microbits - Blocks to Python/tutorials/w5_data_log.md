# Week 5 · micro:bits: Blocks to Python
## Log data like a scientist
Make your micro:bit keep a **log**: a table of readings it writes down on its own, on battery, with no laptop. Scientists do this with weather stations and space probes. A new program: start a **New project** in https://python.microbit.org/ (on its **Home** page: **New project**, then **Create**), delete what's there, and type this in.

![The micro:bit on its battery pack writes a row every 10 seconds: the time, the temperature and the light level. Plug it in, and the table is on the MICROBIT drive.](../ideas/data_log.png)

It writes down the temperature and the light level every 10 seconds, and shows a tick each time:

```python
from microbit import *
import log

log.set_labels("temperature", "light", timestamp=log.SECONDS)

while True:
    log.add({"temperature": temperature(), "light": display.read_light_level()})
    display.show(Image.YES)
    sleep(10000)
```

- `set_labels` names the columns of your table. `timestamp=log.SECONDS` adds a column for when each reading was taken.
- `log.add` adds one row to the table: each label, and the reading that goes with it.

**Try it in the simulator first:** press **▶**, then scroll down under the simulator and open **Data log**. A new row appears every 10 seconds.

![The simulator's Data log: a table with Time (seconds), temperature and light, a row every 10 seconds, and a Save log button.](../images/week_5/data_log_sim.png)

### Leave it somewhere
[Send your code to the micro:bit](../week_5.md#send-it-to-your-microbit), put the battery pack on, unplug it, and leave it somewhere **in the classroom**: by the window, by the radiator, under a coat, in a bag. Come back for it in 10 minutes.

### Read your table
Plug it into the laptop with the USB cable. Open the **MICROBIT** drive (it shows up like a USB stick) and open the file **MY_DATA**: there's your table, and a graph. Where's warmest? Where's darkest?

Want a fresh, empty log? Put `log.delete()` near the top of your program, [send your code to the micro:bit](../week_5.md#send-it-to-your-microbit) once, then take that line out.

---

Back to [Week 5's page](../week_5.md).
