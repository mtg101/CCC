# Week 5 · micro:bits: Blocks to Python
## The Techno:bit tracker: four sounds at once
Blocks can only play **one sound at a time**. Real **MicroPython** can mix several: that, and talking, are things only it can do. First you'll find the blocks' limit for yourself, then hear what MicroPython does with the same kind of melody grid.

![The Techno:bit tracker's Beat maker: a grid of 16 beats by 8 notes, like MakeCode's melody editor, with tabs for Melody, Bass, Harmony and Drums, and Song and Send to micro:bit along the top.](../images/week_5/techno.png)

1. **Two tunes at once, in blocks?** In [MakeCode](https://makecode.microbit.org/), start a **New Project** (Blocks). From **Input**, drag in **on button A pressed**, and from **Music**, put **play melody ... until done** inside it. Click the little melody to open its grid, and click squares to make a tune.
   - **Two tunes on A?** Right-click your **on button A pressed** block and pick **Duplicate**, and give the copy a different tune. The copy goes grey and stripy: it's **switched off**. MakeCode only lets a button have one.

     ![Two on button A pressed blocks, each playing a melody: the second one is grey and stripy, switched off.](../images/week_5/two_a.png)
   - **A tune on A, another on B:** change the copy to **on button B pressed**, so it comes back on. Change both **until done** to **in background**. **Predict first:** if you press **A**, then **B** straight away, will you hear both tunes **at the same time**? Try it on the simulator. You don't: the button you just pressed **stops** the other tune, then plays its own. Blocks have **one voice**.

     ![on button A pressed plays one melody in background, and on button B pressed plays a different melody in background.](../images/week_5/a_and_b.png)
2. **Now the same kind of grid, in MicroPython.** Open the **Techno:bit tracker's Beat maker: [mtg101.github.io/Techno-bit/tracker/?fresh](https://mtg101.github.io/Techno-bit/tracker/?fresh)**. It looks like MakeCode's melody grid, but with 16 beats, and **four tabs**: **Melody**, **Bass**, **Harmony** and **Drums**. Press **▶ Song**: all four play **at once**. The dots on the grid are the other tracks' notes, playing at the same time. The player that runs it on the micro:bit is written in MicroPython, which mixes **4 sounds** together.
3. **Put it on your micro:bit:** plug it in and press **Send to micro:bit**. The first time, a box pops up: pick your micro:bit and press **Connect** (like [connecting in MakeCode](../../connecting.md)). It plays straight away (**B** stops it).
   - **Send to micro:bit** doesn't work? Press **Download .hex** and drag the file onto the **MICROBIT** drive.
   - **Too quiet?** The micro:bit's speaker is small, and a classroom's noisy. Ask an assistant for a pair of wired headphones (or a speaker) on crocodile clips: pin 0 to the plug's tip, GND to the part nearest the cable (on headsets with a microphone, the next part along). How: [Techno:bit extras](../../techno_bit_extras.md).

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [what's different from MakeCode](w5_whats_different.md).

### More: make your own music
For when you've finished the week, or at home: the tracker can do much more.
1. **Make your own beats:** press **▶ Show me** and watch it build a song, beat by beat (your song comes back afterwards). Then press **New**. Click a square to put a note on a beat, and again to take it off: one note a beat on each tab. Start with the **Drums**, then a **Bass** line, then a **Melody** on top. **M** mutes a tab, and **S** plays it on its own. **Scale** changes the notes you can pick from (the same tune in a minor scale sounds sadder).
2. **Take your song home:** press **Share…** at the top, and your song turns into a QR code. Scan it with a phone (yours, or your family's at pickup) and tap the link: the phone plays your song, and **Send this link to your computer** sends it on, by email or a message. At home, the link opens your song in the tracker, ready to play and change. Keep the link safe: your whole song is inside it, and it's the only copy.

Opened the **?fresh** link again by mistake? It starts a new song: **Undo** brings yours back.

- **More examples:** **Examples** at the top has more songs: the **Beat maker songs** play on the grid. Make one faster or slower (**bpm**), or change its scale.
- **The full Tracker** (the **Tracker** switch at the top): every note in rows down four tracks, notes between the beats, any instrument, and effects. It takes a while to get the hang of: try it at home, with **Show me** there too.
- **Light it up:** clip on the light strip (on **pin 1**, as always) and pick an effect under **LED strip**: the lights play along. How: [Techno:bit extras](../../techno_bit_extras.md).
- **With a friend:** take turns on one laptop: one of you makes the drums and bass, the other adds the melody on top.
- **Curious how it works?** Your song is saved as text (**Save song.py** shows you), the page packs it small, and a Python program on the micro:bit reads it and turns it into sound. Ask an assistant to show you.

---

Back to [Week 5's page](../week_5.md).
