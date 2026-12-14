# Week 2 · micro:bits: Blocks to Python
## A fruit piano
Fruit conducts electricity, so it can be a button! For this you need a banana, two oranges (easy peelers) and three crocodile leads. MakeCode: https://makecode.microbit.org/

### Clip it on
**Clipping onto fruit:** clip one end of the lead onto the micro:bit's pin, as usual. At the other end, squeeze the clip open and let it bite the fruit's **skin**: a fold of orange peel you've pinched up, or the banana's peel near its stalk. The teeth only need to dig into the skin. Don't push anything into the fruit. If a clip keeps slipping off, try a different spot.

1. Clip a crocodile lead from **GND** to an **orange**, and hold the orange in one hand.
2. Clip a lead from **pin 1** to the **banana**, and one from **pin 2** to the other orange.

![The fruit piano: crocodile clips from the micro:bit's pin 1 to a banana, pin 2 to an orange, and GND to an orange you hold in one hand](../diagrams/fruit_piano.png)

### Code it
- **on pin P1 pressed** → **play tone Middle C**
- **on pin P2 pressed** → **play tone Middle E**
- And for a third note: **on logo pressed** → **play tone Middle G**

[Download it](../../connecting.md), then hold the GND orange and tap the banana or the other orange. Music!

### Why does it work? You're part of the circuit!
A tiny electric current goes from the pin into the banana, through your finger, up your arm, across your body, down your other arm, into the GND orange and back to the micro:bit. It's far too small to feel. Let go of the GND orange and the circuit is broken, so nothing plays. (The gold logo is different: it feels your finger without needing GND.)

### Change it
- Play a short tune instead of one note.
- Make each fruit show a picture too.
- More things to try with the clips (a human chain, what else conducts, a speaker): [More with clips](w2_more_with_clips.md).

---

Done? Go back to the tab with [Week 2's page](../week_2.md) for what's next.
