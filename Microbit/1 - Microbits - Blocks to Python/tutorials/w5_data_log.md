# Week 5 · micro:bits: Blocks to Python
## Log data like a scientist
`print` only works while the cable is plugged in. A micro:bit V2 can also keep a **log**: a table of readings it writes down on its own, on battery, with no laptop. Scientists do this with weather stations and space probes. Editor: https://python.microbit.org/

![The micro:bit on its battery pack writes a row every 10 seconds: the time, the temperature and the light level. Plug it in, and the table is on the MICROBIT drive.](../ideas/data_log.png)

This one writes down the temperature and the light level every 10 seconds:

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

### Leave it somewhere
[Send it](../week_5.md#send-it-to-your-microbit), put the battery pack on, unplug it, and leave it somewhere **in the classroom**: by the window, by the radiator, under a coat, in a bag. Come back in 10 minutes and plug it in.

### Read your table
On the laptop, open the **MICROBIT** drive (like a USB stick) and open **MY_DATA**: there's your table, and a graph. Where's warmest? Where's darkest?

Want a fresh, empty log? Put `log.delete()` near the top of your program, [send it](../week_5.md#send-it-to-your-microbit) once, then take that line out.

---

Back to [Week 5's page](../week_5.md).
