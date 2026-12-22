# Week 5 · micro:bits: Blocks to Python
## Make it sing
Play a ready-made tune, then write your own. Tunes are text in MicroPython: a list of notes, where `"C4:4"` is the note C, held for 4 ticks (one beat, at the normal speed: `:8` is twice as long). A note with no `:` keeps the last note's length. A new program: start a **New project** in https://python.microbit.org/ (on its **Home** page: **New project**, then **Create**), delete what's there, type this in, and press **▶** on the simulator. You should hear Nyan Cat, then the start of Frère Jacques.

![A tune is text: in "C4:4", C is the note, 4 is which C (the middle one), and :4 is how long: 4 ticks, one beat.](../ideas/tune_as_text.png)

```python
from microbit import *
import music

music.play(music.NYAN)
music.play(["C4:4", "D4", "E4", "C4", "C4", "D4", "E4", "C4"])
```

### Change it
- Write a tune you know as a list.
- Try `music.BIRTHDAY`, `music.ENTERTAINER` and the others in the **Reference** tab.
- **Challenge:** it can sing words too: `speech.sing("#115DOWWWW")` (with `import speech`). The number after the `#` is the pitch (smaller is higher).

---

Back to [Week 5's page](../week_5.md).
