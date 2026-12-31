// The tests for micro:bits: Blocks to Python's code: every ```python block on its pages, plus
// the code its challenges and "Change it" lines ask for.
//
// Each case is one program, run in the real editor:
//   editor: "makecode" (Weeks 1 to 4) or "micropython" (Weeks 5 and 6, python.microbit.org).
//   block: a block's id ("tutorials/w4_read_the_code.md#2": the page, and which block on it),
//     and the code is taken from the page itself, so a change to the page is tested too.
//   Or code: (blocks) => "...", for a program built from a page's pieces (blocks[id] is a block's code),
//     with uses: [ids] for the blocks it's built from.
//   Then what to check (all optional):
//   errors: true (it must get a red squiggle, for the bug hunts), or a regex the error must match.
//   run: { actions: ["A", "B", "shake", ms], expect: [lines] or (lines) => true/"what's wrong" }:
//     runs it in the simulator. What it would show on the lights is written to serial instead
//     (show_number and show_string in MakeCode; display.scroll, display.show and speech.say in
//     MicroPython), so the test can read it.
//   MakeCode only: flips to Blocks and back. It must flip with no grey "<python code>" block
//     (grey: true where Blocks can't show it and its page never flips it). roundtrip: true where a page shows the Python MakeCode
//     writes from blocks: then it must come back with the same lines (MakeCode moves code about, so
//     not in order). extension: "neopixel" adds an extension first.
//   MicroPython only: the editor's own red underlines must be empty (lintOk: true if the case breaks it
//     on purpose), and nothing it runs may stop with an error ("Traceback"), unless run.raw.
//   report: true prints what happened even when it passes (for answers a page asks about).
//   check: (blocks) => true or "what's wrong", for a check that needs no editor.

const BTP = "1 - Microbits - Blocks to Python";

const between = (lo, hi) => (lines) => lines.length >= 1 && lines.every((l) => /^-?\d+$/.test(l) && +l >= lo && +l <= hi)
  || `expected numbers from ${lo} to ${hi}, got ${JSON.stringify(lines)}`;
const oneOf = (list, prefix = "") => (lines) => lines.length >= 1 && lines.every((l) => list.some((a) => l === prefix + a))
  || `expected one of the answers, got ${JSON.stringify(lines)}`;
const answersIn = (code) => [...code.matchAll(/"([^"]+)"/g)].map((m) => m[1]);
const MP = "from microbit import *\n";

// Week 4's whole message, put together the way its page says: the codebook's program with its 10 phrases (4 added,
// every gate a library), the message under the codebook, and the loop that sends it at the bottom.
function wholeMessage(b) {
  let code = b["tutorials/w4_codebook.md#1"];
  const end = '"Hide it by the gate", "Run!"]\n';
  if (!code.includes(end)) throw new Error("the codebook's last line has changed");
  code = code.replace(end, '"Hide it by the gate", "Run!", "All clear", "Help!",\n            "Tonight", "Trust nobody"]\n' + b["tutorials/w4_secret_message.md#1"]);
  return code.replaceAll("gate", "library") + "\n" + b["tutorials/w4_secret_message.md#2"];
}

// Week 3's dice, as its Start here builds it (flip.gif at the top shows it flipping).
const DICE = `def on_gesture_shake():
    basic.show_number(randint(1, 6))
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
`;

// Week 3's typed program, broken one way at a time (the bug hunt).
const typed = "week_3.md#1";
const bug = (name, from, to) => ({ name: `Week 3 bug hunt: ${name}`, editor: "makecode", uses: [typed], errors: true, report: true,
  code: (b) => { if (!b[typed].includes(from)) throw new Error(`"${from}" isn't in the typed program`); return b[typed].replace(from, to); } });

// The detector, put together the way its tutorial says, step by step.
function detector(b) {
  const d = "tutorials/w6_detector.md#";
  // Code block 1 (Step 1), then: blocks 2 (readings = []) and 4 (NEAR and FAR) before the loop, block 3 (smoothing)
  // after the details line, block 5 (the level lines) in place of the scroll; Step 5: block 6 (dim) before the loop,
  // block 7 (sleep and dim) after display.show(level); Step 6: block 8 (the beep, with import music) just after
  // display.show(level), before the sleep.
  const line = (n) => b[d + n].replace(/\n+$/, "\n");
  let code = b[d + 1];
  code = code.replace("        display.scroll(strength)", b[d + 5].trimEnd());
  code = code.replace("while True:", b[d + 2].trim() + "\n" + b[d + 4].trim() + "\n" + b[d + 6].trimEnd() + "\nwhile True:");
  code = code.replace("        message, strength, time = details\n", "        message, strength, time = details\n" + line(3));
  code = code.replace("        display.show(level)\n", "        display.show(level)\n" + line(7));
  code = code.replace("import radio\n", "import radio\nimport music\n");
  code = code.replace("        display.show(level)\n", "        display.show(level)\n" + line(8));
  return code;
}

// The tests page's function and tests, as one program.
const levelTests = (b) => MP + b["tutorials/w6_tests.md#1"] + "\n" + b["tutorials/w6_tests.md#2"];


// Replaces one piece of a program with another, and fails loudly if the piece isn't there (the page changed).
function swap(code, from, to) {
  if (!code.includes(from)) throw new Error(`can't find ${JSON.stringify(from.slice(0, 40))} to replace`);
  return code.replace(from, to);
}
// The part of a program from one line up to (not including) another.
function cut(code, start, end) {
  const a = code.indexOf(start), z = end ? code.indexOf(end, a + 1) : code.length;
  if (a < 0 || z < 0) throw new Error(`can't find ${JSON.stringify(start.slice(0, 40))}`);
  return code.slice(a, z);
}

// Week 3's pet project, put together the way its page says, up to a step (1 to 5).
const PET = "tutorials/w3_pet_project.md#";
function petProject(b, step) {
  let code = b[PET + 1];
  if (step >= 2) code += "\n" + b[PET + 2];
  if (step >= 3) code += "\n" + b[PET + 3];
  if (step >= 4) {
    code = swap(code, "fun = 3\n", "fun = 3\n" + b[PET + 4]);
    code = swap(code, cut(b[PET + 1], "def show_mood():", "\nshow_mood()"), b[PET + 5]);
    code = swap(code, b[PET + 3], b[PET + 7]) + "\n" + b[PET + 6];
  }
  if (step >= 5) {
    const [fed, played] = b[PET + 8].split("\n").filter((l) => l.trim());
    code = swap(code, "        food += 1\n", "        food += 1\n" + fed + "\n");
    code = swap(code, "        fun += 1\n", "        fun += 1\n" + played + "\n");
  }
  return code;
}
const petUses = (n) => Array.from({ length: n }, (_, i) => PET + (i + 1));
const petSteps = [1, 2, 3, 7, 8];   // the last block each step uses

// Week 4's Copy me, put together the way its page says, up to a step (1 to 4).
const COPY = "tutorials/w4_copy_me.md#";
function copyMe(b, step) {
  let code = b[COPY + 1];
  if (step >= 2) code += "\n" + b[COPY + 2];
  if (step >= 3) {
    code = swap(code, "sequence = [0, 1, 1, 0]\n", b[COPY + 3]);
    code = swap(code, cut(b[COPY + 2], "def check(button):", "def on_button_pressed_a"), b[COPY + 4] + "\n" + b[COPY + 5] + "\n");
  }
  if (step >= 4) code = swap(code, b[COPY + 5], b[COPY + 6]);
  return code;
}
const copyUses = (n) => Array.from({ length: n }, (_, i) => COPY + (i + 1));
const copySteps = [1, 2, 5, 6];

// Week 5's talking adventure, put together the way its page says, up to a step (1 to 4).
const STORY = "tutorials/w5_story.md#";
function story(b, step) {
  if (step === 1) return b[STORY + 1];
  if (step === 2) return b[STORY + 2];
  let code = cut(b[STORY + 2], "from microbit", "speech.say(") + b[STORY + 3];
  if (step >= 4) {
    code = swap(code, "import speech\n", "import speech\n" + b[STORY + 4]);
    code = swap(code, 'place = "cave"\n', b[STORY + 5] + 'place = "cave"\n');
    code = swap(code, cut(b[STORY + 3], '    if place == "cave":', '    elif place == "forest":'), b[STORY + 6]);
    code = swap(code, '    elif place == "home":', b[STORY + 7] + '    elif place == "home":');
    code = swap(code, cut(b[STORY + 3], '        speech.say("From the top', "        break"), b[STORY + 8]);
  }
  return code;
}
const storyUses = (n) => Array.from({ length: n }, (_, i) => STORY + (i + 1));
const storySteps = [1, 2, 3, 8];
const said = (l) => l.filter((x) => x.startsWith("say: "));

module.exports = { course: BTP, file: "cases.js", cases: [
  // ---------------- Week 3: MakeCode Python ----------------
  { name: "Week 3 Start here: the dice", editor: "makecode", roundtrip: true, code: () => DICE, // a screenshot on the page
    run: { actions: ["shake", "shake", "shake"], expect: between(1, 6) } },
  { name: "Week 3 Read your first Python: Change it (logo up)", editor: "makecode", code: () => DICE.replace("Gesture.SHAKE", "Gesture.LOGO_UP") }, // no squiggle, and it flips cleanly to Blocks (on logo up)
  // Week 3 Functions: is the name special? Renamed in both places, it still works; in one, a squiggle.
  { name: "Week 3 Functions: on_gesture_shake renamed dice, in both places", editor: "makecode", code: () => DICE.replace(/on_gesture_shake/g, "dice"),
    run: { actions: ["shake"], expect: between(1, 6) } },
  { name: "Week 3 Functions: renamed in one place only", editor: "makecode", errors: true, report: true, code: () => DICE.replace("def on_gesture_shake", "def dice") },
  { name: "Week 3 Functions: roll, called on shake and on A", editor: "makecode", roundtrip: true, block: "week_3.md#2",
    run: { actions: ["shake", "A"], expect: between(1, 6) } },
  { name: "Week 3 Type one yourself", editor: "makecode", block: typed,
    run: { actions: ["A", "B"], expect: ["Hello!", "HEART", "My name is Sam"] } },
  bug("no : on a def", "def on_button_pressed_a():", "def on_button_pressed_a()"),
  bug("no indent", "    basic.show_icon(", "basic.show_icon("),
  bug("one space too many", "\ninput.on_button_pressed(Button.A", "\n input.on_button_pressed(Button.A"),
  bug("button.a", "Button.A", "button.a"),
  bug("a missing quote", '"Hello!"', '"Hello!'),
  bug("show_strng", "show_string(\"Hello", "show_strng(\"Hello"),
  // Bug 7: no squiggle, but A does nothing and B still shows the words (MakeCode keeps one B), and part goes grey in Blocks.
  { name: "Week 3 bug hunt: Button.B in A's line (no squiggle)", editor: "makecode", uses: [typed], grey: true,
    code: (b) => b[typed].replace("input.on_button_pressed(Button.A,", "input.on_button_pressed(Button.B,"),
    run: { actions: ["A", "B"], expect: ["Hello!", "My name is Sam"] } },
  { name: "Week 3 Guess the Python 1: a heartbeat", editor: "makecode", roundtrip: true, code: () =>
`def on_forever():
    basic.show_icon(IconNames.HEART)
    basic.pause(500)
    basic.show_icon(IconNames.SMALL_HEART)
    basic.pause(500)
basic.forever(on_forever)
` },
  { name: "Week 3 Guess the Python 2: a counter (score = 0, score += 1, global score)", editor: "makecode", roundtrip: true, code: () =>
`def on_button_pressed_a():
    global score
    score += 1
    basic.show_number(score)
input.on_button_pressed(Button.A, on_button_pressed_a)

score = 0
`, run: { actions: ["A", "A"], expect: ["1", "2"] } },
  { name: "Week 3 Guess the Python 2: B takes one away", editor: "makecode", roundtrip: true, code: () =>
`def on_button_pressed_a():
    global score
    score += 1
    basic.show_number(score)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global score
    score += -1
    basic.show_number(score)
input.on_button_pressed(Button.B, on_button_pressed_b)

score = 0
`, run: { actions: ["A", "A", "B"], expect: ["1", "2", "1"] } },
  { name: "Week 3 Guess the Python 3: day or night", editor: "makecode", roundtrip: true, code: () =>
`def on_button_pressed_a():
    if input.light_level() < 50:
        basic.show_leds("""
            . # # # .
            # # . . .
            # # . . .
            # # . . .
            . # # # .
            """)
    else:
        basic.show_leds("""
            # . # . #
            . # # # .
            # # # # #
            . # # # .
            # . # . #
            """)
input.on_button_pressed(Button.A, on_button_pressed_a)
` },
  { name: "Week 3 Guess the Python 4: repeat (for index in range(4):)", editor: "makecode", roundtrip: true, code: () =>
`def on_button_pressed_a():
    for index in range(4):
        music.play_tone(262, music.beat(BeatFraction.QUARTER))
        music.rest(music.beat(BeatFraction.QUARTER))
input.on_button_pressed(Button.A, on_button_pressed_a)
` },
  { name: "Week 3 Guess the Python 5: radio (receivedNumber in the def's brackets)", editor: "makecode", roundtrip: true, code: () =>
`def on_button_pressed_a():
    radio.send_number(1)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_number(receivedNumber):
    basic.show_number(receivedNumber)
radio.on_received_number(on_received_number)

radio.set_group(7)
` },
  { name: "Week 3 A hungry pet", editor: "makecode", block: "tutorials/w3_hungry_pet.md#1",
    run: { actions: ["A", "A"], expect: ["Biscuit", "4", "5"] } },
  { name: "Week 3 A hungry pet: button B, and if", editor: "makecode", uses: ["tutorials/w3_hungry_pet.md#1", "tutorials/w3_hungry_pet.md#2"],
    code: (b) => b["tutorials/w3_hungry_pet.md#1"] + "\n" + b["tutorials/w3_hungry_pet.md#2"],
    run: { actions: ["B", "B"], expect: ["Biscuit", "2", "1"] } },
  { name: "Week 3 A hungry pet: without global food", editor: "makecode", uses: ["tutorials/w3_hungry_pet.md#1"],
    code: (b) => b["tutorials/w3_hungry_pet.md#1"].replace("    global food\n", ""), errors: true, report: true },
  { name: "Week 3 A hungry pet: food = \"3\"", editor: "makecode", uses: ["tutorials/w3_hungry_pet.md#1"],
    code: (b) => b["tutorials/w3_hungry_pet.md#1"].replace("food = 3", 'food = "3"'), errors: true, report: true },
  { name: "Week 3 A hungry pet: Change it (B eats, a sad face at 0, +=)", editor: "makecode", code: () =>
`pet = "Biscuit"
food = 3
basic.show_string(pet)
def on_button_pressed_a():
    global food
    food += 1
    basic.show_number(food)
input.on_button_pressed(Button.A, on_button_pressed_a)
def on_button_pressed_b():
    global food
    food = food - 1
    basic.show_number(food)
    if food == 0:
        basic.show_icon(IconNames.SAD)
input.on_button_pressed(Button.B, on_button_pressed_b)
`, run: { actions: ["B", "B", "B"], expect: ["Biscuit", "2", "1", "0", "SAD"] } },
  // Week 3's challenges: typed in Python, then flipped to Blocks at the end.
  ...[1, 2, 3, 4, 5].map((step) => ({ name: `Week 3 Pet project: step ${step}`, editor: "makecode",
    uses: petUses(petSteps[step - 1]), code: (b) => petProject(b, step) })),
  // The Your turn's answer (no code on its page: the finished code page shows this one).
  { name: "Week 3 Your turn: shake it", editor: "makecode", uses: petUses(8), code: (b) => petProject(b, 5) +
`
def on_gesture_shake():
    global fun
    basic.show_icon(IconNames.SURPRISED)
    if fun > 0:
        fun -= 1
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
` },
  { name: "Week 3 Pet project: finished (meh, then fed and played with: happy)", editor: "makecode",
    uses: petUses(8), code: (b) => petProject(b, 5),
    run: { actions: ["A", "B"], expect: (l) => (l[0] === "MEH" && l.includes("HAPPY")) || `expected MEH then HAPPY, got ${JSON.stringify(l)}` } },
  { name: "Week 3 challenge 1: a thermometer with opinions (elif)", editor: "makecode", code: () =>
`def on_forever():
    if input.temperature() < 18:
        basic.show_string("COLD")
    elif input.temperature() < 24:
        basic.show_icon(IconNames.HAPPY)
    else:
        basic.show_string("HOT")
basic.forever(on_forever)
` },
  { name: "Week 3 challenge 2: both buttons (Button.AB)", editor: "makecode", code: () =>
`def on_button_pressed_ab():
    basic.show_icon(IconNames.SURPRISED)
input.on_button_pressed(Button.AB, on_button_pressed_ab)
`, run: { actions: ["AB"], expect: ["SURPRISED"] } },
  { name: "Week 3 challenge 3: rocket launch (10 - i)", editor: "makecode", code: () =>
`def on_button_pressed_a():
    for i in range(10):
        basic.show_number(10 - i)
    basic.show_leds("""
        . . # . .
        . # # # .
        . # # # .
        # # # # #
        # . # . #
        """)
    music.play_tone(523, 500)
input.on_button_pressed(Button.A, on_button_pressed_a)
`, run: { actions: ["A"], expect: ["10", "9", "8", "7", "6", "5", "4", "3", "2", "1"] } },
  { name: "Week 3 challenge 4: your own def, used in three places", editor: "makecode", code: () =>
`times = 0
def celebrate():
    global times
    times += 1
    basic.show_number(times)
    music.play_tone(523, 200)
def on_button_pressed_a():
    celebrate()
input.on_button_pressed(Button.A, on_button_pressed_a)
def on_gesture_shake():
    celebrate()
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
def on_logo_pressed():
    celebrate()
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)
`, run: { actions: ["A", "shake"], expect: ["1", "2"] } },
  { name: "Week 3 challenge 5: a stopwatch (global start, running_time)", editor: "makecode", code: () =>
`start = 0
def on_button_pressed_a():
    global start
    start = input.running_time()
input.on_button_pressed(Button.A, on_button_pressed_a)
def on_button_pressed_b():
    basic.show_number((input.running_time() - start) / 1000)
input.on_button_pressed(Button.B, on_button_pressed_b)
`, run: { actions: ["A", 2000, "B"], expect: (l) => (l.length === 1 && +l[0] >= 2 && +l[0] < 6) || `expected about 3 seconds, got ${JSON.stringify(l)}` } },
  { name: "Week 3 challenge 6: higher or lower (randint(1, 10))", editor: "makecode", code: () =>
`secret = randint(1, 10)
guess = 0
def on_button_pressed_a():
    global guess
    guess += 1
    basic.show_number(guess)
input.on_button_pressed(Button.A, on_button_pressed_a)
def on_button_pressed_b():
    global secret
    if guess == secret:
        basic.show_icon(IconNames.YES)
        secret = randint(1, 10)
    elif secret > guess:
        basic.show_string("UP")
    else:
        basic.show_string("DOWN")
input.on_button_pressed(Button.B, on_button_pressed_b)
`, run: { actions: ["A", "B"], expect: (l) => (l[0] === "1" && ["YES", "UP"].includes(l[1])) || `got ${JSON.stringify(l)}` } },

  // ---------------- Week 4: MakeCode Python ----------------
  { name: "Week 4 Start here: codebook[1]", editor: "makecode", block: "week_4.md#1", run: { expect: ["No"] } },
  { name: "Week 4 Start here: codebook[0] and [2]", editor: "makecode", uses: ["week_4.md#1"],
    code: (b) => b["week_4.md#1"] + "basic.show_string(codebook[0])\nbasic.show_string(codebook[2])\n", run: { expect: ["No", "Yes", "Run!"] } },
  { name: "Week 4 Start here: codebook[3] (one past the end)", editor: "makecode", uses: ["week_4.md#1"],
    code: (b) => b["week_4.md#1"].replace("codebook[1]", "codebook[3]"), report: true, run: { expect: ["undefined"] } },
  // The spies: a codebook by radio, a whole message from a list, then a key added on the way out and taken off on the way in.
  { name: "Week 4 A codebook", editor: "makecode", block: "tutorials/w4_codebook.md#1", report: true,
    run: { actions: ["A", "A", "B", 4000], expect: ["1", "2", "Meet at the gate"] } }, // the last line is the simulator's second micro:bit
  { name: "Week 4 A whole message: the list", editor: "makecode", block: "tutorials/w4_secret_message.md#1" },
  { name: "Week 4 A whole message", editor: "makecode",
    uses: ["tutorials/w4_codebook.md#1", "tutorials/w4_secret_message.md#1", "tutorials/w4_secret_message.md#2"],
    code: (b) => wholeMessage(b),
    run: { actions: ["AB", 9000], expect: ["Meet at the library", "Tonight", "Trust nobody"] } },
  { name: "Week 4 Spy radio: the key", editor: "makecode", block: "tutorials/w4_spy_radio.md#1" },
  { name: "Week 4 Spy radio: a cipher with a key", editor: "makecode", block: "tutorials/w4_spy_radio.md#2",
    run: { actions: ["AB", 9000], expect: ["Meet at the library", "Tonight", "Come alone"] } },
  { name: "Week 4 Spy radio: the fake key (real key add 5) reads the fake twins", editor: "makecode", uses: ["tutorials/w4_spy_radio.md#2"],
    code: (b) => swap(b["tutorials/w4_spy_radio.md#2"], "codebook[receivedNumber - KEY]", "codebook[receivedNumber - (KEY + 5)]"),
    run: { actions: ["AB", 9000], expect: ["Meet at the park", "Tomorrow", "Bring a friend"] } },
  { name: "Week 4 Caesar's cipher, with letters", editor: "makecode", grey: true, // Blocks can't show index_of and char_at (its page never flips it)
    block: "tutorials/w4_caesar.md#1",
    run: { actions: ["A", 9000], expect: ["MEET AT THE RIVER"] } },
  { name: "Week 4 Caesar: RIVER read with the fake key, 20, is ARENA", editor: "makecode", grey: true, uses: ["tutorials/w4_caesar.md#1"],
    code: (b) => swap(swap(b["tutorials/w4_caesar.md#1"], 'shift("MEET AT THE RIVER", KEY)', 'shift("RIVER", KEY)'), "26 - KEY", "26 - 20"),
    run: { actions: ["A", 6000], expect: ["ARENA"] } },
  { name: "Week 4 Caesar: the table's magic words", check: () => {
      const md = require("fs").readFileSync(require("path").join(__dirname, "..", "..", BTP, "tutorials", "w4_caesar.md"), "utf8");
      const rows = [...md.matchAll(/^\| ([A-Z]+) \| (\d+) \| ([A-Z]+) \|/gm)];
      if (rows.length < 5) return `only ${rows.length} rows found in the table`;
      for (const [, word, n, other] of rows) {
        const got = [...word].map((c) => String.fromCharCode((c.charCodeAt(0) - 65 + +n) % 26 + 65)).join("");
        if (got !== other) return `${word} shifted by ${n} is ${got}, not ${other}`;
      }
      return true; } },
  { name: "Week 4 Spy radio: the listeners", editor: "makecode", block: "tutorials/w4_spy_radio.md#3" },
  { name: "Week 4 Spy radio: the micro:bit cracks it", editor: "makecode", uses: ["tutorials/w4_spy_radio.md#2", "tutorials/w4_spy_radio.md#4"],
    code: (b) => b["tutorials/w4_spy_radio.md#2"].split("message = ")[0] + "heard = [8, 11, 12]\n\n" + b["tutorials/w4_spy_radio.md#4"] },
  { name: "Week 4 A magic 8-ball", editor: "makecode", block: "tutorials/w4_magic_8ball.md#1",
    run: { actions: ["shake", "shake"], expect: (l, code) => oneOf(answersIn(code))(l) } },
  { name: "Week 4 Race 1: everything twice as fast", editor: "makecode", block: "tutorials/w4_two_races.md#1" },
  { name: "Week 4 Race 2: the 7 times table", editor: "makecode", grey: true, // Blocks can't show range(1, 13) (its page never flips it)
    block: "tutorials/w4_two_races.md#2",
    run: { actions: ["A"], wait: 3000, expect: ["7", "14", "21", "28", "35", "42", "49", "56", "63", "70", "77", "84"] } },
  { name: "Week 4 Loops and lists: a loop", editor: "makecode", block: "tutorials/w4_loops_and_lists.md#1" },
  { name: "Week 4 Loops and lists: a tune from a list", editor: "makecode", block: "tutorials/w4_loops_and_lists.md#2" },
  { name: "Week 4 Loops and lists: a loop inside a loop", editor: "makecode", code: () =>
`for y in range(5):
    for x in range(5):
        led.plot(x, y)
` },
  { name: "Week 4 Loops and lists: a list of pictures (IconNames.DUCK)", editor: "makecode", grey: true, // Blocks can't show show_icon(picture): a picture from a list (its page never flips it)
    code: () =>
`pictures = [IconNames.HEART, IconNames.HAPPY, IconNames.DUCK]
def on_forever():
    for picture in pictures:
        basic.show_icon(picture)
basic.forever(on_forever)
` },
  // The Your turn's answer (no code on its page: the finished code page shows this one).
  { name: "Week 4 Your turn: a list of names", editor: "makecode", code: () =>
`names = ["Ada", "Sam", "Priya"]

def on_button_pressed_b():
    for name in names:
        basic.show_string(name)
input.on_button_pressed(Button.B, on_button_pressed_b)
`, run: { actions: ["B"], wait: 8000, expect: ["Ada", "Sam", "Priya"] } },
  { name: "Week 4 The debugger's buggy dice (0 to 5, smiles on B)", editor: "makecode", block: "tutorials/w4_debugger.md#1",
    run: { actions: ["shake", "shake", "shake", "shake", "A", "B"], expect: (l) =>
      (l[l.length - 1] === "HAPPY" && l.filter((x) => x === "HAPPY").length === 1 && between(0, 5)(l.slice(0, -1)) === true) || `got ${JSON.stringify(l)}` } },
  { name: "Week 4 Read the code 1", editor: "makecode", block: "tutorials/w4_read_the_code.md#1", run: { expect: ["10"] } },
  { name: "Week 4 Read the code 2", editor: "makecode", block: "tutorials/w4_read_the_code.md#2", run: { expect: ["0", "1", "2"] } },
  { name: "Week 4 Read the code 3", editor: "makecode", block: "tutorials/w4_read_the_code.md#3", run: { expect: ["fish"] } },
  { name: "Week 4 Read the code 4", editor: "makecode", grey: true, // Blocks can't show range(1, 5) (its page never flips it)
    block: "tutorials/w4_read_the_code.md#4", run: { expect: ["10"] } },
  { name: "Week 4 Read the code 5", editor: "makecode", block: "tutorials/w4_read_the_code.md#5", run: { expect: ["25"] } },
  ...[1, 2, 3, 4].map((step) => ({ name: `Week 4 Copy me: step ${step}`, editor: "makecode",
    uses: copyUses(copySteps[step - 1]), code: (b) => copyMe(b, step) })),
  { name: "Week 4 Copy me: step 2 (A, B, B, A all right)", editor: "makecode", uses: copyUses(2),
    code: (b) => copyMe(b, 2), run: { actions: [3000, "A", "B", "B", "A"], expect: ["YES", "YES", "YES", "YES"] } },
  { name: "Week 4 Copy me: finished (a wrong press shows the score, 0)", editor: "makecode", uses: copyUses(6),
    code: (b) => swap(copyMe(b, 4), "sequence = [randint(0, 1)]", "sequence = [0]"),
    run: { actions: [2000, "B"], expect: (l) => (l[0] === "NO" && l[1] === "0") || `expected NO then 0, got ${JSON.stringify(l)}` } },
  { name: "Week 4 More jobs: a waving stick person", editor: "makecode", roundtrip: true, block: "tutorials/w4_more_jobs.md#1" },
  { name: "Week 4 More jobs: a combo score", editor: "makecode", block: "tutorials/w4_more_jobs.md#2",
    run: { actions: ["A", "A", "A", "B", "A"], expect: ["10", "30", "60", "NO", "70"] } },
  { name: "Week 4 More jobs: streak renamed to combo", editor: "makecode", uses: ["tutorials/w4_more_jobs.md#2"],
    code: (b) => b["tutorials/w4_more_jobs.md#2"].replaceAll("streak", "combo") },
  { name: "Week 4 More jobs: sparkle (led.toggle)", editor: "makecode", block: "tutorials/w4_more_jobs.md#3" },
  // Week 4's challenges.
  { name: "Week 4 challenge 1: an excuse machine", editor: "makecode", code: () =>
`who = ["My dog", "A robot", "My little brother"]
did = ["ate", "deleted", "sat on"]
what = ["my homework", "the micro:bit", "my lunch"]
def on_gesture_shake():
    basic.show_string(who[randint(0, len(who) - 1)] + " " + did[randint(0, len(did) - 1)] + " " + what[randint(0, len(what) - 1)])
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
`, run: { actions: ["shake"], wait: 1000, expect: (l) => (l.length === 1 && l[0].split(" ").length >= 4) || `got ${JSON.stringify(l)}` } },
  { name: "Week 4 challenge 2: decide for me (len)", editor: "makecode", code: () =>
`games = ["tag", "chess", "football"]
def on_button_pressed_a():
    basic.show_string(games[randint(0, len(games) - 1)])
input.on_button_pressed(Button.A, on_button_pressed_a)
def on_button_pressed_b():
    basic.show_number(len(games))
input.on_button_pressed(Button.B, on_button_pressed_b)
`, run: { actions: ["B"], expect: ["3"] } },
  { name: "Week 3 challenge 7: Week 2's radio in Python (radio.set_group)", editor: "makecode", code: () =>
`radio.set_group(7)
def on_button_pressed_a():
    radio.send_number(1)
input.on_button_pressed(Button.A, on_button_pressed_a)
def on_received_number(receivedNumber):
    if receivedNumber == 1:
        music.play_tone(523, 200)
        basic.show_string(".")
radio.on_received_number(on_received_number)
` },
  { name: "Week 4 challenge 3: pictures at your speed (global speed)", editor: "makecode", grey: true, // Blocks can't show show_icon(picture): a picture from a list (its page never flips it)
    code: () =>
`speed = 500
pictures = [IconNames.HEART, IconNames.SMALL_HEART]
def on_button_pressed_a():
    global speed
    if speed > 100:
        speed = speed - 100
input.on_button_pressed(Button.A, on_button_pressed_a)
def on_button_pressed_b():
    global speed
    speed = speed + 100
input.on_button_pressed(Button.B, on_button_pressed_b)
def on_forever():
    for picture in pictures:
        basic.show_icon(picture)
        basic.pause(speed)
basic.forever(on_forever)
` },
  { name: "Week 4 challenge 4: a tune with rhythm (range(len(notes)))", editor: "makecode", code: () =>
`notes = [262, 262, 392, 392]
beats = [200, 200, 400, 400]
def on_button_pressed_a():
    for i in range(len(notes)):
        music.play_tone(notes[i], beats[i])
input.on_button_pressed(Button.A, on_button_pressed_a)
` },
  { name: "Week 4 challenge 5: edge runner (led.unplot)", editor: "makecode", code: () =>
`def on_forever():
    for x in range(5):
        led.plot(x, 0)
        basic.pause(80)
        led.unplot(x, 0)
    for y in range(5):
        led.plot(4, y)
        basic.pause(80)
        led.unplot(4, y)
basic.forever(on_forever)
` },
  { name: "Week 4 challenge 6: fill it up (range(4, -1, -1) counts backwards)", editor: "makecode", grey: true, // Blocks can't show range(4, -1, -1) (its page never flips it)
    report: true, code: () =>
`for y in range(5):
    for x in range(5):
        led.plot(x, y)
for y2 in range(4, -1, -1):
    for x2 in range(4, -1, -1):
        serial.write_line(str(x2))
        led.unplot(x2, y2)
`, run: { wait: 1000, expect: (l) => (l.slice(0, 5).join(",") === "4,3,2,1,0" && l.length === 25) || `got ${JSON.stringify(l.slice(0, 10))}...` } },

  // ---------------- Week 5: MakeCode Python, then MicroPython ----------------
  { name: "Week 5 What's different: Week 3's button program in MakeCode", editor: "makecode", roundtrip: true, block: "tutorials/w5_whats_different.md#1" },
  { name: "Week 5 Start here: make it talk", editor: "micropython", block: "week_5.md#1", run: { wait: 4000 } },
  { name: "Week 5 What's different: the button loop", editor: "micropython", block: "tutorials/w5_whats_different.md#2",
    run: { actions: ["A"], expect: ["Image.HEART"] } },
  { name: "Week 5 What's different: Try it (B and shake in the same loop)", editor: "micropython", code: () => MP +
`while True:
    if button_a.was_pressed():
        display.show(Image.HEART)
    if button_b.was_pressed():
        display.show(Image.HAPPY)
    if accelerometer.was_gesture('shake'):
        display.show(Image.SURPRISED)
    sleep(100)
`, run: { actions: ["B", "shake"], expect: ["Image.HAPPY", "Image.SURPRISED"] } },
  // The Your turn's answer (no code on its page: the finished code page shows this one).
  { name: "Week 5 Your turn: press A to ask", editor: "micropython", uses: ["tutorials/w5_talking_8ball.md#1"],
    code: (b) => swap(b["tutorials/w5_talking_8ball.md#1"], "    sleep(100)\n",
      "    if button_a.was_pressed():\n        speech.say(\"Ask me a question\")\n    if button_b.was_pressed():\n        speech.say(\"I know everything\")\n    sleep(100)\n") },
  { name: "Week 5 A talking magic 8-ball", editor: "micropython", block: "tutorials/w5_talking_8ball.md#1",
    run: { actions: ["shake"], wait: 4000, expect: (l) => l.some((x) => x.startsWith("say: ")) || `got ${JSON.stringify(l)}` } },
  { name: "Week 5 When it goes wrong: print", editor: "micropython", uses: ["tutorials/w5_talking_8ball.md#1", "tutorials/w5_when_it_goes_wrong.md#1"],
    code: (b) => b["tutorials/w5_talking_8ball.md#1"].replace("        speech.say(random.choice(answers))\n", b["tutorials/w5_when_it_goes_wrong.md#1"]),
    run: { actions: ["shake"], wait: 4000, expect: (l) => l.some((x) => /^Shaken! Picked: \S/.test(x)) || `got ${JSON.stringify(l)}` } },
  { name: "Week 5 When it goes wrong: anwsers (the error's line number)", editor: "micropython", uses: ["tutorials/w5_talking_8ball.md#1"],
    code: (b) => b["tutorials/w5_talking_8ball.md#1"].replace("random.choice(answers)", "random.choice(anwsers)"), report: true, lintOk: true,
    run: { actions: ["shake"], wait: 2000, raw: true, expect: (out, code) => {
      const line = code.split("\n").findIndex((l) => l.includes("anwsers")) + 1;
      return (out.includes("NameError") && out.includes(`line ${line}`)) || `expected NameError on line ${line}, got ${JSON.stringify(out)}`; } } },
  { name: "Week 5 The light strip, in Python", editor: "micropython", block: "tutorials/w5_light_strip.md#1" },
  // Week 5 and 6 in Blocks (for students struggling with Python): MakeCode, built in Blocks, with the Python it shows.
  { name: "Week 5 in Blocks: the light strip, with your own block", editor: "makecode", extension: "neopixel", roundtrip: true, block: "tutorials/w5_blocks.md#1" },
  { name: "Week 5 in Blocks: a story you choose (A, A)", editor: "makecode", roundtrip: true, block: "tutorials/w5_blocks.md#2",
    run: { actions: ["A", 2500, "A", 2500], expect: ["cave", "forest", "home", "0"] } },
  { name: "Week 5 in Blocks: a story you choose (B, B, A, A brings the gold home)", editor: "makecode", block: "tutorials/w5_blocks.md#2",
    run: { actions: ["B", 6000, "B", 6000, "A", 2500, "A", 2500], expect: ["cave", "tunnel", "cave", "forest", "home", "1"] } },
  { name: "Week 5 The light strip: chase and twinkle", editor: "micropython", code: () => MP +
`import neopixel
import random
np = neopixel.NeoPixel(pin1, 30)
def chase(colour):
    for i in range(len(np)):
        np.clear()
        np[i] = colour
        np.show()
        sleep(100)
def twinkle():
    np.clear()
    np[random.randint(0, 29)] = (40, 40, 40)
    np.show()
    sleep(300)
while True:
    if button_a.was_pressed():
        chase((0, 40, 0))
    twinkle()
` },
  ...[1, 2, 3, 4].map((step) => ({ name: `Week 5 Talking adventure: step ${step}`, editor: "micropython",
    uses: storyUses(storySteps[step - 1]), code: (b) => story(b, step) })),
  { name: "Week 5 Talking adventure: step 2, a press while it talks is forgotten", editor: "micropython", uses: storyUses(2),
    // In the tests the talking is instant (it's printed), so a sleep stands in for it, and A is pressed during it.
    code: (b) => swap(story(b, 2), 'if choose() == "A":', 'sleep(4000)\nif choose() == "A":'), run: { actions: [500, "A"], wait: 6000,
      expect: (l) => !said(l).some((x) => x.includes("forest") && !x.includes("walk outside")) || `answered before the question: ${JSON.stringify(l)}` } },
  { name: "Week 5 Talking adventure: step 3, home by A then A", editor: "micropython", uses: storyUses(3),
    code: (b) => story(b, 3), run: { actions: [7000, "A", 7000, "A"], wait: 9000,
      expect: (l) => said(l).some((x) => x.includes("You win!")) || `never got home: ${JSON.stringify(l)}` } },
  { name: "Week 5 Talking adventure: finished (torch, deeper, give the gold, climb: home with 0)", editor: "micropython",
    uses: storyUses(8), code: (b) => story(b, 4), run: { actions: [7000, "B", 9000, "A", 7000, "B", 7000, "A"], wait: 10000,
      expect: (l) => said(l).some((x) => x.includes("You win, with 0 gold coins!")) || `never got home with 0 gold: ${JSON.stringify(l)}` } },
  { name: "Week 5 Real Python: ready-made animations", editor: "micropython", uses: ["tutorials/w5_real_python_tricks.md#1"],
    code: (b) => MP + b["tutorials/w5_real_python_tricks.md#1"] },
  { name: "Week 5 Real Python: ALL_ARROWS", editor: "micropython", code: () => MP + "display.show(Image.ALL_ARROWS, loop=True, delay=50)\n" },
  { name: "Week 5 Real Python: pictures with brightness", editor: "micropython", uses: ["tutorials/w5_real_python_tricks.md#2"],
    code: (b) => MP + b["tutorials/w5_real_python_tricks.md#2"] + 'ghost2 = Image("09990:95959:99999:99999:90909")\ndisplay.show([ghost, ghost2], delay=300, loop=True)\n' },
  { name: "Week 5 Real Python: enormous numbers", editor: "micropython", uses: ["tutorials/w5_real_python_tricks.md#3"],
    code: (b) => MP + b["tutorials/w5_real_python_tricks.md#3"] + "display.scroll(9 ** 50)\n",
    run: { expect: ["1267650600228229401496703205376", String(9n ** 50n)] } },
  { name: "Week 5 Real Python: word tricks", editor: "micropython", uses: ["tutorials/w5_real_python_tricks.md#4"],
    code: (b) => MP + b["tutorials/w5_real_python_tricks.md#4"] + 'display.scroll("".join(reversed("racecar")))\n',
    run: { wait: 3000, expect: ["olleh", "say: HELLO", "racecar"] } },
  { name: "Week 5 Real Python: a dictionary", editor: "micropython", uses: ["tutorials/w5_real_python_tricks.md#5"],
    code: (b) => MP + b["tutorials/w5_real_python_tricks.md#5"] +
`import random
while True:
    if button_a.was_pressed():
        name = random.choice(list(sounds))
        speech.say(sounds[name])
    sleep(100)
`, run: { actions: ["A"], wait: 3000, expect: (l) => (l[0] === "say: woof" && ["say: meow", "say: woof", "say: moo"].includes(l[1])) || `got ${JSON.stringify(l)}` } },
  { name: "Week 5 Make it sing", editor: "micropython", block: "tutorials/w5_sing.md#1", run: { wait: 1000 } },
  { name: "Week 5 Make it sing: more tunes, and singing words", editor: "micropython", code: () => MP +
    'import music\nimport speech\nmusic.play(music.BIRTHDAY)\nmusic.play(music.ENTERTAINER)\nspeech.sing("#115DOWWWW")\n' },
  { name: "Week 5 Log data like a scientist", editor: "micropython", block: "tutorials/w5_data_log.md#1" },
  { name: "Week 5 Log data: a fresh log (log.delete)", editor: "micropython", uses: ["tutorials/w5_data_log.md#1"],
    code: (b) => b["tutorials/w5_data_log.md#1"].replace("import log\n", "import log\nlog.delete()\n") },
  { name: "Week 5 challenge 1: a talking thermometer", editor: "micropython", uses: ["tutorials/w5_challenges.md#1"],
    code: (b) => MP + "import speech\nwhile True:\n" + b["tutorials/w5_challenges.md#1"].replace(/^/gm, "    ").replace(/\s+$/, "\n") +
      "    if button_b.was_pressed() and temperature() < 18:\n        speech.say(\"brr\")\n    sleep(100)\n",
    run: { actions: ["A"], wait: 3000, expect: (l) => l.some((x) => /^say: It is -?\d+ degrees$/.test(x)) || `got ${JSON.stringify(l)}` } },
  { name: "Week 5 challenge 2: a tilt theremin", editor: "micropython", uses: ["tutorials/w5_challenges.md#2"],
    code: (b) => MP + b["tutorials/w5_challenges.md#2"].replace("while True:\n", "playing = True\nwhile True:\n    if button_b.was_pressed():\n        playing = not playing\n    display.show(accelerometer.get_y() // 300)\n    if playing:\n    ") },
  { name: "Week 5 challenge 3: a counting robot", editor: "micropython", code: () => MP +
`import speech
count = 0
while True:
    if button_a.was_pressed():
        count = count + 1
        if count > 10:
            speech.say("Stop it!")
    if button_b.was_pressed():
        speech.say("You pressed it " + str(count) + " times")
    sleep(100)
`, run: { actions: ["A", "A", "B"], wait: 3000, expect: ["say: You pressed it 2 times"] } },
  { name: "Week 5 challenge 4: a talking maths quiz", editor: "micropython", code: () => MP +
`import speech
import random
a = random.randint(2, 12)
b = random.randint(2, 12)
speech.say("What is " + str(a) + " times " + str(b) + "?")
sleep(5000)
display.scroll(a * b)
`, run: { wait: 7000, expect: (l) => (l.length === 2 && /^say: What is \d+ times \d+\?$/.test(l[0]) && /^\d+$/.test(l[1])) || `got ${JSON.stringify(l)}` } },
  { name: "Week 5 challenge 5: a sound meter on the strip", editor: "micropython", uses: ["tutorials/w5_challenges.md#3"],
    code: (b) => MP + "import neopixel\nnp = neopixel.NeoPixel(pin1, 30)\n" + b["tutorials/w5_challenges.md#3"] +
`print(how_many(100))
while True:
    lit = how_many(microphone.sound_level())
    for i in range(len(np)):
        if i < lit:
            np[i] = (0, 40, 0)
        else:
            np[i] = (0, 0, 0)
    np.show()
    sleep(50)
`, run: { expect: ["11"] } },
  { name: "Week 5 challenge 6: a bag of things (items = [], in)", editor: "micropython", uses: ["tutorials/w5_challenges.md#4"],
    code: (b) => MP + "import speech\n" + b["tutorials/w5_challenges.md#4"],
    run: { wait: 6000, expect: (l) => (said(l)[0] === "say: You wave your sword, and the dragon flies away!" && said(l)[1] === "say: You are carrying 2 things.") || `got ${JSON.stringify(l)}` } },

  // ---------------- Week 6: MicroPython ----------------
  { name: "Week 6 The beacon", editor: "micropython", block: "tutorials/w6_beacon.md#1" },
  { name: "Week 6 in Blocks: the beacon", editor: "makecode", roundtrip: true, block: "tutorials/w6_blocks.md#1" },
  { name: "Week 6 in Blocks: the detector, step 2 (the strength)", editor: "makecode", roundtrip: true, block: "tutorials/w6_blocks.md#2" },
  { name: "Week 6 in Blocks: the detector, step 4 (warmer, colder)", editor: "makecode", roundtrip: true, block: "tutorials/w6_blocks.md#3" },
  { name: "Week 6 The beacon: your own animation (built-in images)", editor: "micropython", uses: ["tutorials/w6_beacon.md#1", "tutorials/w6_beacon.md#2"],
    code: (b) => swap(b["tutorials/w6_beacon.md#1"], "    display.show(beep, delay=100, wait=False)\n", b["tutorials/w6_beacon.md#2"]) },
  { name: "Week 6 The beacon: a quieter one (power=1)", editor: "micropython", uses: ["tutorials/w6_beacon.md#1"],
    code: (b) => swap(b["tutorials/w6_beacon.md#1"], "radio.config(group=7)", "radio.config(group=7, power=1)") },
  { name: "Week 6 Detector step 1", editor: "micropython", block: "tutorials/w6_detector.md#1" },
  { name: "Week 6 Detector steps 1 to 6, put together as the tutorial says", editor: "micropython",
    uses: ["tutorials/w6_detector.md#1", "tutorials/w6_detector.md#2", "tutorials/w6_detector.md#3", "tutorials/w6_detector.md#4", "tutorials/w6_detector.md#5", "tutorials/w6_detector.md#6", "tutorials/w6_detector.md#7", "tutorials/w6_detector.md#8"],
    code: detector },
  { name: "Week 6 Tests: they pass", editor: "micropython", uses: ["tutorials/w6_tests.md#1", "tutorials/w6_tests.md#2"],
    code: levelTests, run: { expect: ["All tests passed"] } },
  { name: "Week 6 Tests: broken on purpose (9 to 8), a test catches it", editor: "micropython", uses: ["tutorials/w6_tests.md#1"],
    code: (b) => levelTests(b).replace("min(9,", "min(8,"), report: true,
    run: { raw: true, expect: (out, code) => {
      const line = code.split("\n").findIndex((l) => l.includes("level_for(NEAR)")) + 1;
      return (out.includes("AssertionError") && out.includes(`line ${line}`) && !out.includes("All tests passed"))
        || `expected an AssertionError on line ${line}, got ${JSON.stringify(out)}`; } } },
  { name: "Week 6 challenges: lost it, bars, a secret word and found", editor: "micropython", code: () => MP +
`import radio
import music
radio.on()
radio.config(group=7)
last = running_time()
level = 0
while True:
    details = radio.receive_full()
    if details:
        message, strength, time = details
        last = running_time()
        level = min(9, max(0, (strength + 100) * 9 // 54))
        if level >= 8:
            display.scroll(str(message[3:], "utf8"))
        if level == 9:
            radio.send("found")
    if running_time() - last > 3000:
        level = 0
    display.clear()
    for y in range(5):
        for x in range(5):
            if 4 - y < level // 2:
                display.set_pixel(x, y, 9)
    if radio.receive() == "found":
        music.play(music.POWER_UP)
    sleep(50)
` },

  { name: "Week 6 challenge 4: the message from receive_full, back into words", editor: "micropython", code: () => MP +
`import radio
radio.on()
radio.config(group=7)
while True:
    details = radio.receive_full()
    if details:
        message, strength, time = details
        word = str(message[3:], "utf8")
        print(word)
    sleep(50)
`, run: { actions: ["radio:beep"], expect: ["beep"] } },

  // ---------------- The light strip guide (Weeks 2 and 5, and at home) ----------------
  { name: "Light strip guide: rainbow chase (MakeCode)", editor: "makecode", block: "christmas_lights.md#1", extension: "neopixel" },
  { name: "Light strip guide: twinkle (MakeCode)", editor: "makecode", block: "christmas_lights.md#2", extension: "neopixel" },
  { name: "Light strip guide: twinkle (MicroPython)", editor: "micropython", block: "christmas_lights.md#3" },

  // ---------------- The cheat sheet: every name in it ----------------
  { name: "Cheat sheet: the MakeCode names", editor: "makecode", extension: "neopixel", code: () =>
`basic.show_string("Hi")
basic.show_number(5)
basic.show_icon(IconNames.HEART)
basic.clear_screen()
led.plot(2, 2)
led.unplot(2, 2)
basic.pause(1000)
score = 0
notes = [262, 294, 330]
def on_forever():
    global score
    score += 1
    if score > 5:
        serial.write_value("x", score)
    elif score > 2:
        basic.show_number(7 // 2)
    else:
        basic.show_string("It is " + str(5))
    for index in range(4):
        music.play_tone(262, 300)
    for note in notes:
        basic.show_number(len(notes) + notes[0] + note)
    if score > 0 and not score > 100 or score < -5:
        notes.append(392)
basic.forever(on_forever)
def on_button_pressed_a():
    basic.show_number(randint(1, 6) + input.temperature() + input.light_level() + input.running_time())
    basic.show_number(input.acceleration(Dimension.X) + input.sound_level())
    basic.show_number(radio.received_packet(RadioPacketProperty.SIGNAL_STRENGTH))
input.on_button_pressed(Button.A, on_button_pressed_a)
def on_gesture_shake():
    pins.digital_write_pin(DigitalPin.P0, 1)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
def on_pin_pressed_p1():
    radio.send_number(3)
input.on_pin_pressed(TouchPin.P1, on_pin_pressed_p1)
def on_logo_pressed():
    radio.send_string("hi")
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)
def on_received_string(receivedString):
    basic.show_string(receivedString)
radio.on_received_string(on_received_string)
radio.set_group(7)
strip = neopixel.create(DigitalPin.P1, 30, NeoPixelMode.RGB)
strip.set_pixel_color(0, neopixel.colors(NeoPixelColors.RED))
strip.show()
` },
  { name: "Cheat sheet: the MicroPython names", editor: "micropython", code: () => MP +
`import random
import music
import radio
import speech
import log
import neopixel
answers = ["Yes", "No"]
display.scroll("Hi")
display.show(5)
display.show(Image.HEART)
display.clear()
display.set_pixel(2, 2, 9)
sleep(100)
print("x is", random.randint(1, 6), temperature(), display.read_light_level())
print(accelerometer.get_x(), microphone.sound_level(), random.choice(answers), "It is " + str(5))
display.show(Image("09090:99999:99999:09990:00900"))
pin0.write_digital(1)
radio.on()
radio.config(group=7)
radio.send("hi")
print(radio.receive(), radio.receive_full())
log.set_labels("temperature")
log.add({"temperature": temperature()})
music.pitch(262, 300)
music.play(["C4:4", "D4", "E4"])
speech.say("Hello")
np = neopixel.NeoPixel(pin1, 30)
np[0] = (40, 0, 0)
np.show()
while True:
    if button_a.was_pressed():
        print("A")
    if accelerometer.was_gesture('shake'):
        print("shake")
    sleep(100)
`, run: { wait: 3000 } },
  // ---- The breadboard stretches (More in Weeks 2, 3 and 5): only where the club's kit has the parts ----
  // The simulator has no knob or screen: pin 1 reads 0, and the screen's driver prints what it would show.
  { name: "Week 3 A knob that mixes colours: the bar graph", editor: "makecode", roundtrip: true, block: "tutorials/w3_colour_knob.md#1" },
  { name: "Week 3 A knob that mixes colours: red to blue", editor: "makecode", roundtrip: true, block: "tutorials/w3_colour_knob.md#2" },
  // Week 4's breadboard stretch: MakeCode with Keyestudio's Mini Car extension (it brings IrRemote with it). Checked it
  // has no errors and flips to blocks and back; not run, as the simulator has no infrared receiver.
  { name: "Week 4 Spy on a remote control: listen in", editor: "makecode", roundtrip: true, block: "tutorials/w4_spy_on_a_remote.md#1",
    extension: { search: "https://github.com/keyestudio2019/MiniCar", title: "Mini Car" } },
  { name: "Week 4 Spy on a remote control: a lock for one button", editor: "makecode", roundtrip: true, block: "tutorials/w4_spy_on_a_remote.md#2",
    extension: { search: "https://github.com/keyestudio2019/MiniCar", title: "Mini Car" } },
  // Week 6's robot page: the two demos cut down. No robot in the simulator: the driver prints what the wheels would do.
  { name: "Week 6 The robot: follow the road", editor: "micropython", block: "tutorials/w6_the_robot.md#1", run: { wait: 1500 } },
  { name: "Week 6 The robot: stop before your hand", editor: "micropython", block: "tutorials/w6_the_robot.md#2", run: { wait: 1500 } },
  { name: "Week 5 A tiny screen: your name", editor: "micropython", block: "tutorials/w5_tiny_screen.md#1",
    run: { wait: 1500, expect: (l) => l.includes("Screen: Sam") || `got ${JSON.stringify(l)}` } },
  { name: "Week 5 A tiny screen: a graph of the knob", editor: "micropython", block: "tutorials/w5_tiny_screen.md#2", run: { wait: 2500 } },
] };
