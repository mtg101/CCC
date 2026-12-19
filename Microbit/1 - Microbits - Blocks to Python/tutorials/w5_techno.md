# Week 5 · micro:bits: Blocks to Python
## The Techno:bit tracker: four sounds at once
Hear what real **MicroPython** can do. The **Techno:bit tracker** is a web page that plays songs on your micro:bit: drums, bass and a tune all at once (it's the music from Week 1's demos). Blocks can't do that: they're stuck with one sound at a time (like MakeCode's **melody** block: one note, then the next). The player that runs a song on the micro:bit is written in MicroPython, which mixes **4 sounds** together, so one micro:bit plays all the parts (the tracks) of a song at once. No Python editor needed, and no code to type.

![The Techno:bit tracker as it opens, with a tune: its notes in rows down four tracks, the instruments (lead, bass, kick, snare...) on the right, and ▶ Song and Send to micro:bit along the top.](../images/week_5/techno.png)

1. Open the **Techno:bit tracker: [mtg101.github.io/Techno-bit/tracker](https://mtg101.github.io/Techno-bit/tracker/)**. It opens with a tune: press **▶ Song** to hear it. **Examples** at the top has more songs: try a few.
2. **Put one on your micro:bit:** plug it in and press **Send to micro:bit**. The first time, a box pops up: pick your micro:bit and press **Connect** (like [connecting in MakeCode](../../connecting.md)). It plays straight away (**B** stops it).
   **Send to micro:bit** doesn't work? Press **Download .hex** and drag the file onto the **MICROBIT** drive.
   **Too quiet?** The micro:bit's speaker is small, and a classroom's noisy. Ask an assistant for a pair of wired headphones (or a speaker) on crocodile clips: pin 0 to the plug's tip, GND to the part nearest the cable. How: [Techno:bit extras](../../techno_bit_extras.md).
3. **Want to make your own?** It takes a while to get the hang of, so it's best tried at home, with time to play. Press **▶ Show me** (top left) and watch it make a little song, key by key (your song comes back afterwards). Then press **New**: time runs down the page, and there are 4 tracks side by side. Pick an instrument on the right, click a square, and type a note: the bottom row of letters (**Z X C V**...) plays like a piano. Start with the drums (a kick every 4 rows, a snare in between), then a bass line, then a tune on top.
4. **Take a song home:** press **Share…** at the top, and the song turns into a QR code. Scan it with a phone (yours, or your family's at pickup) and tap the link: the phone plays the song, and **Send this link to your computer** sends it on, by email or a message. At home, the link opens it in the tracker, ready to play and change. Keep the link safe: the whole song is inside it, and it's the only copy.

### Change it
- Take an example apart: make it faster or slower, or try a different instrument on one of its tracks.
- **Light it up:** clip on the light strip (on **pin 1** this time, not pin 0) and pick an effect under **LED strip** in the tracker: the lights play along. How: [Techno:bit extras](../../techno_bit_extras.md).
- **With a friend:** take turns on one laptop: one of you makes the drums and bass, the other adds the tune on top.
- **Curious how it works?** Your song is saved as text (**Save song.py** shows you), the page packs it small, and a Python program on the micro:bit reads it and turns it into sound. Ask an assistant to show you.

---

Back to [Week 5's page](../week_5.md).
