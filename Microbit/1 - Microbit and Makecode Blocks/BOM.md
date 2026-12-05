# Shopping list (BOM): Intro to micro:bit
> **DRAFT.** Don't order yet. Finalise this once the 6-week plan is agreed (see [PLAN.md](../../PLAN.md)). The plan decides whether we need breakouts and NeoPixel strips at all, and whether it's one kit per student or per pair.

Back to the [course plan](README.md) · What each week uses in class: [KIT.md](KIT.md)

**How this fits with KIT.md:** KIT.md says what goes on the tables each week. This page is only what we still need to **buy**, with quantities and costs. When the plan is agreed, update both so they match.

## Assumptions
- A class of **12**, plus **2 spare kits** (things break, go missing, or a 13th kid turns up). So **14 kits** if it's one each, or **7** (6 pairs + 1 spare) if it's pairs.
- **Already in the cupboard, not on this list:** micro:bits, battery packs, USB cables. The micro:bits are all V2 (checked). (Still to do: count them, and test the cables are data cables. See KIT.md.)
- Budget matters. Prices are from The Pi Hut where we know them, otherwise a rough guess marked **~**. Check before ordering.

## Candidate kit
| Item | Per kit | 14 kits (each) | 7 kits (pairs) | Price | Notes |
|---|---|---|---|---|---|
| **4tronix Bit:170** breadboard + breakout | 1 | 14 = **£88.20** | 7 = **£44.10** | £6.30 each (The Pi Hut) | Plug the micro:bit straight in: unlocks more pins and replaces croc-to-pin leads. **Headers need soldering**, so that's helper prep (check they're included). |
| Male pin headers | - | if not included | if not included | ~£2–3 a pack | Only if the Bit:170 doesn't come with them. |
| Male-to-male jumper wires | ~8 | 1–2 packs | 1 pack | ~£3–5 a pack | |
| 5 mm LEDs: red, yellow/amber, green | 2 of each | 1 mixed pack | 1 mixed pack | ~£3–5 for 100+ | They go missing and get bent. Buy plenty. |
| Resistors: 220 Ω (LEDs) and 470 Ω (strip data line) | 6 × 220 Ω, 1 × 470 Ω | 1 mixed pack | 1 mixed pack | ~£3–5 | A mixed pack covers both values (and 100–330 Ω all work for LEDs at 3 V). |
| Push buttons (6 mm tactile, breadboard-friendly) | 2 | 1 pack | 1 pack | ~£2–4 a pack | Only if the plan has a button week. |
| **WS2812 strip**, 1 m, 30 LEDs | ⅓ or ½ a strip | 5 strips = **£37.50** (cut in 3) | 3 strips = **£22.50** (cut in 3) | ~£7.50 each (The Pi Hut) | Cut each strip into 2–3 pieces (10–15 LEDs). Cut on the marked copper pads. Only if NeoPixels are in the plan. |
| **3-pin LED strip-to-wire clips, 10 mm** | 1 | 15 | 9 | check | [The Pi Hut](https://thepihut.com/products/3-pin-led-strip-connectors-strip-to-wire-10mm). Gives each cut piece wires without soldering. Check the wire ends push into the breadboard; if not, add jumpers. |
| 470 Ω resistor in the strip data line | 1 | (in mixed pack) | (in mixed pack) | - | Protects the first LED. Goes between the micro:bit pin and DIN. |
| Small pots or bags | 1 | 14 | 7 | ~£0 (reuse) | Keeps the small bits off the floor. |

**Rough total:** about **£150–170** for 14 kits (each) or **£90–110** for 7 kits (pairs), if we buy everything above. Drop the strips and clips and it's about £45 less (14 kits) or £30 less (7 kits). The clip price isn't known yet, so these are guesses.

## Things that would come off the list
- If we use the Bit:170: KIT.md's **croc-to-male jumper leads** (24) and **half-size breadboards** (6) aren't needed. Keep a few croc clips for Week 6 Step 1 (the quick win).
- If NeoPixels stay an at-home project ([christmas_lights.md](christmas_lights.md)) rather than a class session: drop the strips, clips and 470 Ω resistors. Maybe buy one strip for a helper demo.
- If there's no button week: drop the buttons (the micro:bit's own A and B do a lot).

## Russell's Kitronik 5609 prototyping system
We already have one. Use it as the **helper demo board** on the projector, and to try the Week 6 build (and a strip piece) before ordering the rest. If it turns out much easier for kids than the Bit:170 in that test, compare prices before ordering 14 Bit:170s.

## Check before ordering
- [ ] 6-week plan agreed: each or pairs? breakouts? NeoPixels in class? button week?
- [ ] Cupboard count done (micro:bits, battery packs, cables, croc clips, any leftover LEDs and resistors).
- [ ] Buy **one** Bit:170 and **one** strip first: check the headers, check a 10-LED piece runs from the micro:bit's own power at low brightness (brightness 40 or less, like christmas_lights.md), and check the clip wires fit the breadboard.
- [ ] Prices still right, and postage included.
- [ ] Then update KIT.md to match this list.
