# Meta-review: micro:bits: Blocks to Python (eight personas, 20 December 2026)

## Kuro's answers (21 December 2026)
- **Theme 1 (the hour too full for beginners):** not convinced: each warm up is small, and the persona's worry isn't evidence. No change (M1, M3, D12 dropped).
- **Theme 2 (the adults' pages assume Kuro's there):** fine for now, as Kuro runs it in a few weeks. A PLAN to-do to make it easy for someone else to pick up and run.
- **Theme 3 (nothing for families):** each week's handout ends with **For families**: what we did, at home, and buy links. Done.
- **D2 Week 6 safety extras:** none needed. **D3:** yes, the 2 spare micro:bits as a ready-made beacon and detector, lent once the hunt starts. Done.
- **D4 Week 4:** no racing each other; the 8-ball has 6 answers then adds 4 (Blocks also needs its pick random fixing); the races are scored by changes, making clear how much better typing can be. Done.
- **D5 Week 5:** the tracker in Today is just "blocks play one note, the tracker plays four": see the grid, send it, listen. Making your own music is in More. Done.
- **D7:** yes to Predict first lines and a Your turn each week (Weeks 3 to 6).
- **D8 fast students** (21 December 2026): most weeks have plenty; a student who's done everything, More too, with no ideas of their own, helps someone who's stuck (pointing and asking, never typing for them). Returners skip Week 1's tour and start inventing (already on the page). Star ratings on tutorials and challenges: a PLAN to-do for every course.
- **D10:** PLAN is right: device tests Sessions 1 and 2 before the course. Done.

Personas: P1 first-time teacher, P2 assistant (Blocks, not Python), P3 beginner (8 or 9), P4 fast student (12 or 13), P5 parent, P6 Club Manager, P7 accessibility, P8 computing teacher. Answer by ID. "(checked)" means I opened the page.

## 1. Overall
- All eight would run, send a child to, or sign off the course. Praised by several: the same shape every week with a Start here for latecomers, "Did it work?" after every step, the bug hunt, `=` against `==`, Week 6's measure-then-tune hunt, cheap 3V kit, and no accounts.
- Theme 1: **the hour from Week 3 on is too full** for beginners. Big projects bring in many ideas, "replace this part" edits go wrong, and Week 5 is a lot to get through before the story.
- Theme 2: **the adults' pages assume Kuro.** Not enough on the teacher's own job, timings, Python errors for assistants, the Club Manager's jobs, or Kuro's own kit.
- Theme 3: **Week 6 and the families.** Nothing tells families what's coming, and supervision isn't written as club policy. There are tensions too: the fast student wants stretch, the pedagogue wants predicting and writing code from scratch.

## 2. Where personas agree (ranked)

**M1. Say it's fine not to finish the big project; add stopping points.** P3 #1 #6, P2 #12, P8 #3. Pages: week_3–5.md, students.md, w3_pet_project.md, w4_copy_me.md. Only w5_story.md has one ("That's a whole game already. Out of time? Stop here", checked). The guide says "not everyone reaches Copy me: that's fine", but students never see it. *Change:* add the story's kind of stop line after the pet's first working step and Copy me's Step 2. Add one line to students.md's "How every class works": "Finished the warm up? That's a great class. The big project is for if you have time."

**M2. Python errors: assistants have no table and no way of helping.** P2 #1 #2 #3 #6 #7, P8 #8, P3 #13, P7 (dyslexia). Pages: assistant_guide.md ("It's not working"), cheatsheet.md, w5_when_it_goes_wrong.md. The guide gives only "look at the red underline". *Change:* (a) an "Errors you'll see" table in the cheat sheet, MakeCode Python and MicroPython, giving each message, what it means and the usual cause here. Check the exact wording in the editors. (b) One "When it doesn't work" routine, linked from every week: read the message, check that line and the one above, compare a character at a time with the page, flip to Blocks (Weeks 3–4), and fetch the teacher after 5 minutes. (c) Week 5 *Watch for*: `basic.`, `input.` or `IconNames` typed into MicroPython (NameError), and scrolling text the student didn't write being an error (read it under Show serial). (d) "python.microbit.org sends broken code; an error right after sending is a bug, not the connection."

**M3. "Replace this part" edits will take more of assistants' time than the ideas do.** P2 #4, P3 #6, P8 #4. Pages: w3_pet_project.md Steps 4–5, w4_copy_me.md Steps 3–4 (`check` replaced twice), w5_story.md Steps 3–4. *Change:* after each replace step, a collapsed `<details>` "Check your whole program", for checking, not pasting. Each one is a new ```python block, so it needs a case in code_tests. Add one line on Tab and Shift+Tab to indent a whole block (check both editors), plus the rule: "if it's tangled, delete that part and type the step again". Say in the guide that assistants may open the finished code page on their own phone to compare.

**M4. Week 4's races are unfair and turn into a typing race.** P3 #3, P4 #3, P8 #9. Pages: w4_magic_8ball.md ("Which of you finishes first?"), w4_two_races.md ("Time yourselves"). A slow typist loses either way, a fast one always wins, and in Race 2 the Python side is given the loop. It is close to the "press as fast as you can" ban. *Change:* race the job, not each other: count clicks or keystrokes, or ask "which is quicker to *change*?". Cut the 8-ball to 6–10 answers. Make Race 2 the same spec for both sides, or keep only one race and move Read the code into Today (see M20).

**M5. Week 6: a pair not ready at 35 minutes misses the hunt.** P1 #5, P3 #4. Pages: week_6.md, w6_detector.md, assistant_guide.md Week 6. *Change:* say on w6_detector.md which steps the hunt needs (Step 1 already hunts by number; 4 makes it easier) and label the rest "make it better". Have a ready-made beacon and detector on the 2 spare micro:bits for any pair still stuck, who finish their own afterwards. This touches "Week 6 is for working things out": see D3.

**M6. Week 5's Today is too long, and its strip has no plan.** P3 #5 #10, P1 #10 #11, P2 #11. Pages: week_5.md (5 steps plus the story), w5_techno.md, w5_light_strip.md. Seven strips for 12 working alone; the tracker is open-ended. python.microbit.org's simulator probably doesn't draw a light strip (not checked), so students wait for the shared one. *Change:* time-box the tracker in the card (about 10 minutes, then Share QR). Pre-clip each strip at every second seat, with one assistant on strips. Or move the strip or the tracker to More (D5). Say on w5_light_strip.md whether the simulator shows the strip.

**M7. The guide's week cards are dense, give no timings, and leave out the teacher's own job.** P1 #2 #3 #9 #13, P2 #9 #15. Page: assistant_guide.md. Only Week 6 has rough timings. Week 5's Techno:bit bullet runs to about 250 words. Nobody says who stops the room, or who gives Week 6's closing chat. *Change:* open each card with **Must-do / Set up / Stop the room for** and a three-line "hour at a glance" (by 20 min, by 40, 5 min before the end). Put background in `<details>`. Add a short "Teacher's jobs" line per week (Week 1 welcome: names, toilets, the signal). In Before each class, add "open mb-btp-N/tv on the TV". Say "the teacher" gives Week 6's chat.

**M8. One before-the-course checklist, with deadlines and the Club Manager's jobs.** P1 #6 #7 #8, P6 #2, P7 #2, P5 #1. Pages: assistant_guide.md (Before the course), device_tests.md Session 4 (agreeing the rooms lives only there), BOM.md. *Change:* a dated list (3 weeks before, the week before, the day before Weeks 2 and 6) with a "For the Club Manager" part: the message to families, the Week 6 rooms agreed with the school by Week 5, and students' needs (epilepsy and flashing lights, hearing, colour vision, a quieter seat; allergies only if D1 changes). Also the phones and photos rule (M14) and paying back what Kuro bought (M28). Move "agree the rooms" here from device_tests.md.

**M9. Week 6 supervision: written as an assistant's note, not club policy.** P6 #1 #15, P5 #2, P7 #4. Page: assistant_guide.md Week 6 (checked). Kuro's rules stand (see M37). These are additions: a tick list of pairs at the start and at call time; where to go if the fire alarm sounds; the minimum number of adults; read the rules aloud before anyone leaves. A lone student joins a pair as a three, so no adult goes round alone with one child. Drop "where you can" from "keep the door open, in sight of the corridor where you can" (checked): Kuro's rule has no "where you can". The Club Manager tells families before Week 6. See D2.

**M10. A page for families.** P5 #1 #3 #5 #7 #9 #10 #14, P6 #6. students.md speaks to children. *Change:* `families.md` (the Vibe Coding sketch already has one), with a short link, for the Club Manager to send. It covers: the course in two lines, one line a week with a question to ask your child, no cost and no accounts, no micro:bit needed, QR codes at pickup, Weeks 5–6 work staying at club (finished code pages to rebuild it), flashing lights, 3V only, which devices work at home (sending needs Chrome or Edge), optional own wired headphones, and where buying a micro:bit goes. See D6.

**M11. Parts of the course depend on Kuro's own kit.** P1 #1 #7, P6 #8. Pages: KIT.md (Week 1 demos, Assistant prep), assistant_guide.md Week 1. The Techno:bit band, Kuro's breadboard, the speaker and "Kuro's wire stripper". *Change:* Week 1 demos "if you have them; otherwise a rainbow strip and the tracker on club micro:bits". Note that the JST leads stay stripped, so only another club needs a stripper.

**M12. Too many new words at once; say what must be learned and what can just be used.** P3 #2 #7 #8, P8 #3 #10. Pages: w3_pet_project.md Step 1 (about seven new ideas), w5_light_strip.md (800,000 pulses), w6_detector.md (tuple, `None`, `//`, `min(max())`), w6_beacon.md Step 1 (15 lines of picture strings). *Change:* split the pet's Step 1 (food only with `if/else` first, then `fun`, `and`, `or`, `elif`). Put the 8 ideas students must own in the guide, and split the cheat sheet's words into "know these" and "seen these". Label the detector's maths "you don't need to follow this: it turns strength into 0 to 9". Move the driver and bytes detail to "Curious?" lines. Start the beacon with built-in images. Week 6 should explain `if asleep` rather than point back to the pet (later weeks assume the big projects).

**M13. The Week 5 switch: what changes from MakeCode isn't said.** P2 #2 #10, P8 #6 #7 #12 #13. Page: w5_whats_different.md. *Change:* one line each. "No `global` here, because the loop isn't in a `def`; your own `def` still needs it." "No flip trick: drag examples from Reference instead." "Going past the end of a list gives `IndexError`, not undefined." Add one investigate line: "change `sleep(100)` to `sleep(3000)`, press A: why is it late?" In the guide, a six-line "Python for Blocks people" box.

**M14. Phones, photos and building details on public pages.** P6 #6 #7, P5 #4 #15. The repo is public. assistant_guide.md names "the second floor", "floor 2" and "the bridge over the entrance", and says pairs go out of sight (checked). students.md's "Quick top link" points at the whole repo (checked). Share projects are public. *Change:* keep building detail generic ("our floor, the agreed rooms") and say the specifics in class. Point Quick top link at mtg101.github.io/CCC/mb-btp. Add a guide line, as Python Hackers has: "we never photograph students; QR codes on a family's phone at pickup". Add one line in each Before you go: "don't put your name, school or photo in a shared project".

**M15. Flashing lights and colour-blind wiring (safety).** P5 #7, P7 (photosensitivity, #1). christmas_lights.md says "warn people before you show off a strobe mode": make it "don't make a strobe". The strip is wired by green and red only (BOM: green data, red power, white GND): add position or labelled tape (check the lead's order first).

**M16. Headphones: count them and say whose they are.** P6 #9, P5 #10, P3 #11. CUPBOARD.md says they're uncounted, and the pages say "the club's" or "the classroom's". *Change:* count them, say whose in one place, over-ear only, and let students bring their own (optional, as decided).

**M17. Talking works only by sound.** P7 #3, P3 #11. *Change:* a "Can't hear it? Scroll it too: `display.scroll(answer)`" line in the Change it of w5_talking_8ball.md and w5_story.md (keep it as inline text, or it needs a code test case).

## 3. Where personas pull against each other

**M18. Beginner (less in Today) against fast student (more stretch).** P3 #5 #12 against P4 #1 #4 #8. *Both:* keep Today the same length, and (a) add one line at the top of the Week 3 and 4 Today lists: "Typed Python before? Do Start here, the bug hunt and the debugger, then skip to the big project." (b) Put each week's Challenges first in More, labelled "Too easy so far?", and split Week 5's ten More items into Quick and Hard. Week 1 has no challenges page; adding one is optional (D8).

**M19. Pedagogue (predict and write from scratch) against short handouts and a full hour.** P8 #1 #2 #5 against P3 and the short-handout rule. *Both:* (a) a one-line "**Predict first:** ..." before key "Did it work?"s on the tutorial pages, not the handouts. It costs seconds. (b) Swap one "Change it" bullet per week for a 5-minute "Your turn" given only as a spec, offered to slower students as a Parsons problem (jumbled lines). This replaces something, so nothing is added. (c) The 8-ball as a translation task fits fast students. Keep it in More, or give the answer in `<details>`, so beginners aren't slowed in Week 5.

**M20. Week 4: Read the code into Today (P8 #2) against Today already full (P3).** Doing M4's "one race, not two" makes room. Kuro's choice (D4).

**M21. Beginner (warm tone, hints) against fast student (tone too young, try before hints).** P3 #15 against P4 #12. *Both:* keep the tone on the warm-ups. On challenges pages only, hide hints in `<details>` (check that the short-link site shows them) and give "only sometimes?" questions a small hint in brackets.

**M22. Parent (Weeks 5–6 work should come home) against no accounts and no MicroPython share links.** P5 #3. Choices: give the last 5 minutes to **Save** the .py and print it at the club, or a family photographs the screen at pickup (check against M14's photo rule: a photo of a screen, not of a child), or just tell families the finished code pages cover it. D9.

**M23. Fast student (dictionary adventure now) against w5_story.md pointing to the Python course.** P4 #2 #9. *Both:* add it as a Week 5 challenge, hint given, and keep the "if you liked this, the Python course" pointer.

**M24. Club Manager (device tests before sign-off) against Kuro's 17 December decision that they're not needed before the course.** P6 #4. Checked: device_tests.md says "None of this has to be done before the course", while PLAN lists Sessions 1 and 2 to do by 31 December. These don't really clash, but the Club Manager reads them as clashing. Make the two pages' wording match (D10).

## 4. Single-persona findings worth acting on (ranked)
- **M25** (P8 #11) w5_story.md Step 5: warn about calling `choose()` twice. Store it first: `answer = choose()`.
- **M26** (P2 #8) Challenge answers for assistants (Weeks 3–6): a generated, tested answers page like the finished code pages, or at least the harder half in the guide.
- **M27** (P4 #7, checked) week_3.md: "your blocks have been Python all along" isn't quite true. MakeCode is TypeScript underneath, and both Python and JavaScript are views of it. Reword: "your blocks can be shown as Python: same program, different writing."
- **M28** (P6 #5) PURCHASES.md: one grand total, including the Extras (£160.41 + £25.49 = £185.90, check), with columns for "reimbursed (date)" and "receipts to treasurer". Also (checked) PURCHASES says 5 packs of strip clips were bought, while the BOM's "waiting on a decision" table still prices 3 packs to buy. Since they're bought, they belong in KIT as Ours, not on the BOM.
- **M29** (P3 #9) week_2.md Today step 3 "Join them together": give the remote control as a 3-block recipe, then "your own idea".
- **M30** (P2 #5) Assistants new to Python do Week 3's Type one yourself and Bug hunt, and Week 5's What's different and When it goes wrong, before the course (about 45 min, simulator).
- **M31** (P1 #12, P6 #15) Write down a radio group scheme once (pair N gets group 10+N), keep it for Weeks 1, 2 and 6, and make the sticky notes before class.
- **M32** (P5 #12) "Not in class: ... ask an assistant" is confusing at home. Make it "At home: try building it first; look at the finished one when stuck."
- **M33** (P6 #10) Batteries: 24 AAA for Week 6 are a recurring cost. Add them to the BOM's "each time" line, or note that rechargeables cover it.
- **M34** (P4 #14, #13) students.md: a "finished everything?" next-step line (the editor's Reference, the Python Hackers course). Under Week 2's More: "Want to type it? Week 5 does the strip in Python."
- **M35** (P4 #11) Point to w6_tests.md (`assert`) from the Week 6 challenges ("test `level_for` before changing NEAR and FAR").
- **M36** (P3 #14) week_2.md Start here: a screenshot of the three blocks (our own page, so allowed; made with the script).

## 5. Already decided (clashes with Kuro's decisions)
- **M37** Week 6 rules (P5 #2 wants an adult at the stairs; P6 #1 questions the "trusted like the bathroom" approach): already decided. M9 keeps only additions that don't contradict.
- **M38** Fruit allergies: P1 #4, P5 #6, P6 #3. Already decided (no note). **Kuro may want to revisit given 3 personas raised it** (the Club Manager holds the registration forms; the fallback costs nothing). P6's "KIT says take it home" is wrong: KIT says "Not for eating afterwards" (checked).
- **M39** Headphones (P3 #11 wants them on every table in Week 5): fine only as optional, as decided.
- **M40** Device tests as a condition of sign-off (P6 #4): decided 17 December, not needed before the course. See M24 for the wording.
- **M41** Weeks 5–6 share links (P5 #3): python.microbit.org has none, and no accounts by decision. Only the M22 alternatives are possible.
- **M42** Bragging rights (P4 #15): no show and tell to the class. "Show your partner or an assistant" on challenges pages fits within the rule.
- **M43** Strip clips (P6 #5's unused spend): "waiting on a decision", already known. See D11.
- **M44** Week 6 ready-made detector (P3 #4) against "Week 6 is for working it out": a choice, D3.
- **M45** Additions to handouts (P1, P8): the short-handout rule stands. Put them in tutorials and the guide (M18–M19 do).

## 6. Not worth it / low value
- **M46** (P8 #15) "The guide's flicker tip is out of date": checked, and it's fine. It's troubleshooting for a strip wrongly put on pin 0 ("move its clip to pin 1"). It could say "if someone's clipped it to pin 0", at most.
- **M47** (P6 #13) Licence minuted by trustees: a club governance matter, not the course. Mention it to the Club Manager once.
- **M48** (P8 #14) Box against label for variables: one optional sentence in Copy me, not a rewrite.
- **M49** (P5 #13, P6 #14) Shopping links as pester power: the pages already say "you don't need one" next to them. Moving them to families.md (M10) settles it anyway.
- **M50** (P5 #11) The cost of the Christmas lights at home: a nice-to-have.
- **M51** (P6 #11, #12) Food rules near laptops, and the 5V USB cables: fold into the room check (M8), and add one KIT line saying the cables aren't used.
- **M52** (P1 #15) Send assistants only part of the guide: anchor links per card (M7) cover it.
- **M53** (P1 #14) Laptop login, and whether MakeCode keeps "Python": worth one line if someone knows. Otherwise low.
- **M54** (P2 #13, #14) "Blocks has no find and replace", and "press Enter after `:`, let the editor indent": trivial. Do them with M2.
- **M55** (P3 #12) The Counter to More: borderline. It's the Week 3 flip practice, so fine either way.

## 7. Suggested decisions for Kuro
**Questions only you can answer**
- **D1** (M38) Revisit fruit allergies, now that 3 personas raised it? For example, one line for the Club Manager: "ask about fruit or latex allergies; that pair uses fingers".
- **D2** (M9, M14) Week 6: add the headcount tick list, the fire alarm line, the minimum number of adults, "a lone student joins a pair as a three", the rules read aloud, and the Club Manager telling families? Drop "where you can"? Take "floor 2" and the bridge off the public pages?
- **D3** (M5, M44) A ready-made spare beacon and detector for pairs not ready at about 35 minutes, and mark which detector steps the hunt needs?
- **D4** (M4, M20) Week 4: race the job rather than each other, fewer 8-ball answers, a fair Race 2, or one race with Read the code moved into Today?
- **D5** (M6) Week 5: time-box the tracker and pre-clip the strips, or move the tracker or the strip to More?
- **D6** (M10) A `families.md` with a short link, for the Club Manager to send before Week 1?
- **D7** (M19) "Predict first" lines in the tutorials, and a spec-only "Your turn" (with a Parsons version) replacing one Change it per week?
- **D8** (M18) The "Typed Python before?" line in Weeks 3–4, Challenges first in More, and a Week 1 challenges page?
- **D9** (M22) How should Weeks 5–6 work go home: print, a photo of the screen, or just the finished code pages?
- **D10** (M24, M40) Make device_tests.md and PLAN say the same thing about when Sessions 1 and 2 happen.
- **D11** (M28, M43) Decide on the strip clips, and set up PURCHASES' grand total and reimbursement columns (you know whether you've been paid back).
- **D12** (M3) Per-step "Check your whole program" `<details>` blocks (each adds code test cases)?

**Just fix these (no decision needed)**
- M1 stop lines in w3_pet_project.md and w4_copy_me.md, plus the "finished the warm up is a great class" line in students.md.
- M2 errors table and help routine in the cheat sheet; Week 5 *Watch for* lines (MakeCode names, scrolling errors, Show serial). Check the exact messages in the editors.
- M3's Tab/Shift+Tab line (check), the "delete and retype" rule, and assistants may use the finished code pages.
- M7 "open the /tv page" step; "the teacher" gives Week 6's chat.
- M11 Week 1 demo fallback with club kit.
- M13 the four one-liners in w5_whats_different.md and the "Python for Blocks people" box.
- M14 Quick top link to mb-btp; the photos and phones line; the "don't put your name in a shared project" line.
- M15 "don't make a strobe"; wire position or tape labels (check the lead).
- M17 "Can't hear it? Scroll it too".
- M25 `choose()` twice; M27 the "Python all along" wording; M32 the "At home" wording; M33 batteries; M54 the trivia.
- P7's guidance for class (name things by position as well as colour, read the Week 6 rules aloud, Blu Tack the fruit, a 5-minute warning): add as a short "Access" bullet in Helping in class.
