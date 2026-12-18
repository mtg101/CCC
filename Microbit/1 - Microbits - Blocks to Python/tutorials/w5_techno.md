# Week 5 · micro:bits: Blocks to Python
## Your own techno track
Make your own music on a web page, the **Techno:bit tracker**, and play it on your micro:bit: drums, bass and a tune all at once (it's the music from Week 1's demos). Blocks can't do that: they're stuck with one sound at a time. The player that runs your song on the micro:bit is written in real **MicroPython**, which mixes **4 sounds** together, so one micro:bit plays all the parts (the tracks) of your song at once. No Python editor needed for this one, and no code to type. There's no wrong answer: only what sounds good to you.

![The Techno:bit tracker as it opens, with a tune: its notes in rows down four tracks, the instruments (lead, bass, kick, snare...) on the right, and ▶ Song and Send to micro:bit along the top.](../images/week_5/techno.png)

1. Open the **Techno:bit tracker: [mtg101.github.io/Techno-bit/tracker](https://mtg101.github.io/Techno-bit/tracker/)**. It opens with a tune: press **▶ Song** to hear it. **Examples** at the top has more songs to play and take apart.
2. Press **▶ Show me** (top left) and watch it make a little song in front of you, key by key (your song comes back afterwards). Then press **New** to start your own. Time runs down the page, and there are 4 tracks side by side: each can play any instrument.
3. Pick an instrument on the right, click a square, and type a note: the bottom row of letters (**Z X C V**...) plays like a piano. **Start with the drums:** a kick (the big drum) every 4 rows and a snare in between. Then add a bass line, then a tune on top. Press **▶ Song** to hear it.
4. **Put it on your micro:bit:** plug it in and press **Send to micro:bit**. The first time, a box pops up: pick your micro:bit and press **Connect** (like [connecting in MakeCode](../../connecting.md)). It plays straight away (**B** stops it). Unplug it, battery pack on: your micro:bit plays your track!
   **Send to micro:bit** doesn't work? Press **Download .hex** and drag the file onto the **MICROBIT** drive.
5. **Take your song home:** press **Share…** at the top, and your song turns into a QR code. Scan it with a phone (yours, or your family's at pickup) and tap the link: the phone plays your song, and **Send this link to your computer** sends it on, by email or a message. At home, the link opens your song in the tracker, ready to play and change. Keep the link safe: your whole song is inside it, and it's the only copy.

### Change it
- Make it faster or slower, try a different instrument, add a second part that plays after the first.
- **Light it up:** clip on the light strip (on **pin 1** this time, not pin 0) and pick an effect under **LED strip** in the tracker: the lights play along. Or clip on a louder speaker. How: [Techno:bit extras](../../techno_bit_extras.md).
- **With a friend:** take turns on one laptop: one of you makes the drums and bass, the other adds the tune on top.
- **Curious how it works?** Your song is saved as text (**Save song.py** shows you), the page packs it small, and a Python program on the micro:bit reads it and turns it into sound. Ask an assistant to show you.

---

Back to [Week 5's page](../week_5.md).
