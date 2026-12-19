// The tests for micro:bits: Python Hackers' code: every ```python block on its pages, run in python.microbit.org
// with the course's drivers (oled, ir, cards) added to the project, the way students get them from the starter.
// Same case format as cases.js (see the notes at its top). The simulator has none of the course's parts, so:
// - the screen driver prints what would be on the screen ("Screen: Hello!"), which the tests read;
// - the card reader says "No card reader found", and cards.read() gives None;
// - ir.receive() and ir.record() hear nothing (None), and ir.send() runs without a receiver;
// - every pin reads 0, so a button on a pin with a pull-up looks pressed, and the knob reads 0.
// So these check that each program runs without an error, and its logic where the simulator can reach it.
// Real parts are checked by hand on the test kit (see PLAN).
const fs = require("fs");
const path = require("path");

const HACK = "2 - Microbits - Python Hackers";

// Swaps one piece of a program for another; the piece must be there exactly once.
function swap(code, from, to) {
  const n = code.split(from).length - 1;
  if (n !== 1) throw new Error(`expected ${JSON.stringify(from)} once, found it ${n} times`);
  return code.replace(from, to);
}
const has = (...wanted) => (lines) => wanted.every((w) => lines.some((l) => (w instanceof RegExp ? w.test(l) : l === w)))
  || `expected ${wanted.map(String).join(", ")} in ${JSON.stringify(lines.slice(0, 12))}`;

const P = (id) => `tutorials/${id}`;
const crossing = P("w1_crossing.md#1");
const audit = P("w4_audit_trail.md#1");

// Week 4's alarmed door, put together the way the burglar alarm page says.
function alarm(b) {
  let code = b[audit];
  code = swap(code, "log = []\n", "log = []\n" + b[P("w4_burglar_alarm.md#1")]);
  const oldIf = code.slice(code.indexOf('    if name != "":'), code.indexOf("    sleep(2000)\n    ready()"));
  code = swap(code, oldIf, b[P("w4_burglar_alarm.md#2")]);
  code = swap(code, "def swipe(card):\n", "def swipe(card):\n    global mode\n");
  code = swap(code, "ready()\nwhile True:", b[P("w4_burglar_alarm.md#3")] + "\nready()\nwhile True:");
  return swap(code, "        show_log()\n    sleep(100)\n", "        show_log()\n    sleep(100)\n    watch()\n");
}

// The radio door, with its loop swapped for the rolling code's.
const door = P("w5_radio_door.md#1");
const doorLoop = 'while True:\n    message = radio.receive()\n    if message == "open":\n        open_door()\n';
const secret = P("w5_secret_messages.md#1");
const bob = (b) => swap(b[secret], 'display.scroll(caesar("ADA", 3))\n', b[P("w5_secret_messages.md#2")]);

module.exports = { course: HACK, file: "hackers_cases.js",
  // An old planning note, not a page students use: its code is MakeCode's and was never tested.
  skip: (id) => id.startsWith("oled_sessions_notes.md"),
  // The starter students open holds the drivers as they are in drivers/.
  checks: () => {
    const dir = path.resolve(__dirname, "..", "..", HACK, "drivers");
    const hex = path.join(dir, "hackers.hex");
    if (!fs.existsSync(hex)) return ["drivers/hackers.hex is missing (run: node make_starter.js)"];
    const uh = require("@microbit/microbit-universal-hex");
    const { getIntelHexFiles } = require("./node_modules/@microbit/microbit-fs/dist/cjs/micropython-fs-builder.js");
    const problems = [];
    for (const part of uh.separateUniversalHex(fs.readFileSync(hex, "utf8"))) {
      const files = getIntelHexFiles(part.hex);
      for (const m of ["oled.py", "ir.py", "cards.py"]) {
        const inHex = files[m] ? Buffer.from(files[m]).toString("utf8") : null;
        if (inHex !== fs.readFileSync(path.join(dir, m), "utf8").replace(/\r/g, "")) {
          problems.push(`drivers/hackers.hex: its ${m} doesn't match drivers/${m} (run: node make_starter.js)`);
          return problems;
        }
      }
    }
    return problems;
  },
  cases: [
  // ---- Week 1 ----
  { name: "Hackers Week 1 Start here: blink", editor: "micropython", block: "week_1.md#1", run: { wait: 1500 } },
  { name: "Hackers Week 1 Traffic lights", editor: "micropython", block: P("w1_traffic_lights.md#1"), run: { wait: 1500 } },
  { name: "Hackers Week 1 A crossing button", editor: "micropython", block: crossing,
    run: { wait: 3500, expect: has("Image.STICKFIGURE") } }, // pin 8 reads 0 in the simulator: "pressed"
  { name: "Hackers Week 1 Circuit or code: print the lights", editor: "micropython", uses: [crossing, P("w1_circuit_or_code.md#1")],
    code: (b) => swap(b[crossing], "def lights(red, amber, green, wait):\n", "def lights(red, amber, green, wait):\n" + b[P("w1_circuit_or_code.md#1")]),
    run: { wait: 1500, expect: has("0 0 1", "0 1 0") } },
  { name: "Hackers Week 1 Circuit or code: print the button", editor: "micropython", uses: [crossing, P("w1_circuit_or_code.md#2")],
    code: (b) => swap(b[crossing], "while True:\n", "while True:\n" + b[P("w1_circuit_or_code.md#2")]),
    run: { wait: 1500, expect: has("button 0") } },
  { name: "Hackers Week 1 A knob that mixes colours", editor: "micropython", block: P("w1_knob.md#1"),
    run: { wait: 1500, expect: has("0") } },

  // ---- Week 2 ----
  { name: "Hackers Week 2 Start here: hello", editor: "micropython", block: "week_2.md#1",
    run: { wait: 1500, expect: has("Screen: Hello!") } },
  { name: "Hackers Week 2 Words and numbers", editor: "micropython", block: P("w2_words_and_numbers.md#1"),
    run: { wait: 1500, expect: has(/^Screen: Temp: -?\d+ C \| Light: \d+ \| Tilt: -?\d+$/) } },
  { name: "Hackers Week 2 How far away", editor: "micropython", block: P("w2_distance.md#1"),
    run: { wait: 1500, expect: has("Screen: Distance: 0 cm") } }, // no echo in the simulator
  { name: "Hackers Week 2 A parking sensor", editor: "micropython", uses: [P("w2_distance.md#1"), P("w2_distance.md#2")],
    code: (b) => swap(swap(b[P("w2_distance.md#1")], "import oled\n", "import oled\nimport music\n"),
      "    oled.show()\n", "    oled.show()\n" + b[P("w2_distance.md#2")]),
    run: { wait: 1500, expect: has("Screen: Distance: 0 cm") } },
  // Your own driver: the file distance.py, then main.py importing it. The test joins them into one program:
  // the driver's code, then main.py with distance.read() called as read().
  { name: "Hackers Week 2 Your own driver: distance.py and main.py", editor: "micropython",
    uses: [P("w2_distance.md#3"), P("w2_distance.md#4")],
    code: (b) => b[P("w2_distance.md#3")] + "\n" + swap(swap(b[P("w2_distance.md#4")], "import distance\n", ""), "distance.read()", "read()"),
    run: { wait: 1500, expect: has("Screen: Distance: 0 cm") } },
  { name: "Hackers Week 2 A game controller", editor: "micropython", block: P("w2_controller.md#1"),
    run: { wait: 1500, expect: has("Image.ARROW_W") } }, // every pin reads 0: left looks pressed
  { name: "Hackers Week 2 An Etch-a-Sketch", editor: "micropython", block: P("w2_etch_a_sketch.md#1"), run: { wait: 2000 } },
  { name: "Hackers Week 2 Shake to erase", editor: "micropython", uses: [P("w2_etch_a_sketch.md#1"), P("w2_etch_a_sketch.md#2")],
    code: (b) => swap(b[P("w2_etch_a_sketch.md#1")], "    oled.pixel(x, y)\n", b[P("w2_etch_a_sketch.md#2")] + "    oled.pixel(x, y)\n"),
    run: { wait: 2000, expect: has(/^Screen:/) } },
  { name: "Hackers Week 2 Tilt to draw", editor: "micropython", uses: [P("w2_etch_a_sketch.md#1"), P("w2_etch_a_sketch.md#2"), P("w2_etch_a_sketch.md#3")],
    code: (b) => swap(swap(b[P("w2_etch_a_sketch.md#1")], "    oled.pixel(x, y)\n", b[P("w2_etch_a_sketch.md#2")] + "    oled.pixel(x, y)\n"),
      "    x = min(max(x, 0), 127)\n", b[P("w2_etch_a_sketch.md#3")] + "    x = min(max(x, 0), 127)\n"),
    run: { wait: 2000 } },
  { name: "Hackers Week 2 The Game of Life", editor: "micropython", block: P("w2_game_of_life.md#1"),
    run: { wait: 4000, expect: has(/^Screen:/) } },

  // ---- Week 3 ----
  { name: "Hackers Week 3 Start here: read the remote", editor: "micropython", block: "week_3.md#1", run: { wait: 1500 } },
  { name: "Hackers Week 3 The remote controls your micro:bit", editor: "micropython", block: P("w3_remote_controls.md#1"), run: { wait: 1500 } },
  { name: "Hackers Week 3 Be the remote", editor: "micropython", uses: [P("w3_remote_controls.md#1"), P("w3_be_the_remote.md#1")],
    code: (b) => b[P("w3_remote_controls.md#1")] + b[P("w3_be_the_remote.md#1")],
    run: { actions: ["A"], wait: 1500 } },
  { name: "Hackers Week 3 Record and replay", editor: "micropython", block: P("w3_record_replay.md#1"),
    run: { actions: ["B"], wait: 1500 } },
  { name: "Hackers Week 3 A light show: record lots of buttons", editor: "micropython", block: P("w3_record_replay.md#2"),
    run: { actions: ["A", "B"], wait: 1500, expect: has(/^Screen:/) } },

  // The ir driver's three protocols: each code sent, its flashes fed back into ir.receive() (the simulator
  // has no infrared, so the test stands in for the receiver), and the same code must come out.
  { name: "Hackers ir driver: NEC, Samsung and Sony codes, sent and read back", editor: "micropython", code: () => `from microbit import *
import ir

def signal(times):
    segments = [[i % 2, t] for i, t in enumerate(times)] + [[1, 50000]]
    def pulse(pin, level, timeout):
        while segments:
            seg_level, t = segments.pop(0)
            if seg_level == level:
                return t
            if t > timeout:
                return -1
        return -1
    return pulse

for code in ["0x00FF30CF", "SAMSUNG 0xE0E0F00F", "SONY 0xA90", "SONY 0x1A90", "SONY 0x12345"]:
    sent = []
    ir.replay = lambda times: sent.append(list(times))
    ir.send(code)
    ir.time_pulse_us = signal(sent[0])
    got = ir.receive()
    print(code + " -> " + str(got) + " " + str(ir.button(got)))
`, lintOk: true, run: { wait: 1500, expect: ["0x00FF30CF -> 0x00FF30CF 48", "SAMSUNG 0xE0E0F00F -> SAMSUNG 0xE0E0F00F 240",
    "SONY 0xA90 -> SONY 0xA90 21", "SONY 0x1A90 -> SONY 0x1A90 44", "SONY 0x12345 -> SONY 0x12345 72"] } },

  // ---- Week 4 ----
  { name: "Hackers Week 4 Start here: the safe (ABBA opens it)", editor: "micropython", block: "week_4.md#1",
    run: { actions: ["A", "B", "B", "A"], wait: 1500, expect: ["A", "B", "B", "A", "Image.YES"] } },
  { name: "Hackers Week 4 The safe: a wrong code", editor: "micropython", uses: ["week_4.md#1"], code: (b) => b["week_4.md#1"],
    run: { actions: ["B", "B", "B", "B"], wait: 1500, expect: ["B", "B", "B", "B", "Image.NO"] } },
  { name: "Hackers Week 4 What's my card's number", editor: "micropython", block: P("w4_card_number.md#1"),
    run: { wait: 1500, expect: has("No card reader found: check its wires", "Screen: Swipe a card...") } },
  { name: "Hackers Week 4 A door with an audit trail", editor: "micropython", block: audit,
    run: { wait: 1500, expect: has("Screen: Swipe your card") } },
  { name: "Hackers Week 4 The audit trail: a card on the list, one that isn't, and the log", editor: "micropython", uses: [audit],
    code: (b) => swap(b[audit], "ready()\nwhile True:", "swipe(123456789)\nswipe(98765)\nshow_log()\nwhile False:"),
    run: { wait: 9000, expect: has(/^\d+:\d+ IN Ada$/, /^\d+:\d+ DENIED 98765$/, "Screen: Welcome, Ada!",
      "Screen: ACCESS DENIED", /^Screen: Last 3: \| \d+:\d+ IN Ada \| \d+:\d+ DENIED 98765$/) } },
  { name: "Hackers Week 4 The burglar alarm", editor: "micropython",
    uses: [audit, P("w4_burglar_alarm.md#1"), P("w4_burglar_alarm.md#2"), P("w4_burglar_alarm.md#3")],
    code: alarm, run: { wait: 1500, expect: has("Screen: Swipe your card") } },
  { name: "Hackers Week 4 The burglar alarm: arm it, nothing moves, then off", editor: "micropython",
    uses: [audit, P("w4_burglar_alarm.md#1")],
    code: (b) => swap(alarm(b), "ready()\nwhile True:", "swipe(123456789)\nwatch()\nprint(mode)\nswipe(123456789)\nprint(mode)\nwhile False:"),
    run: { wait: 6000, expect: has(/ARMED by Ada$/, "Screen: Alarm on. Bye, Ada", "ARMED", /OFF by Ada$/, "OFF") } },

  // ---- Week 5 ----
  { name: "Hackers Week 5 Start here: a message on their screen", editor: "micropython", block: "week_5.md#1",
    run: { actions: ["A", "radio:Hi from Bo!"], wait: 1500, expect: has("Screen: Hi from Bo!") } },
  { name: "Hackers Week 5 The door", editor: "micropython", block: door,
    run: { actions: ["radio:open"], wait: 4000, expect: has("Screen: DOOR OPEN", "Image.YES", "Screen: Locked") } },
  { name: "Hackers Week 5 The key fob", editor: "micropython", block: P("w5_radio_door.md#2"), run: { actions: ["A"], wait: 1000 } },
  { name: "Hackers Week 5 The spy", editor: "micropython", block: P("w5_radio_door.md#3"),
    run: { actions: ["radio:open", "B"], wait: 1000, expect: has("Screen: Heard: open", "Screen: Heard: open | Sent it again!") } },
  { name: "Hackers Week 5 A secret word", editor: "micropython", uses: [door, P("w5_radio_door.md#4")],
    code: (b) => swap(b[door], '    if message == "open":\n', b[P("w5_radio_door.md#4")]),
    run: { actions: ["radio:open", "radio:open swordfish"], wait: 4000,
      expect: (l) => l.filter((x) => x === "Screen: DOOR OPEN").length === 1 || `expected the door to open once, got ${JSON.stringify(l)}` } },
  { name: "Hackers Week 5 The rolling code's fob", editor: "micropython", block: P("w5_rolling_code.md#1"), run: { actions: ["A", "A"], wait: 1000 } },
  { name: "Hackers Week 5 The rolling code's door: open1 opens, open1 again doesn't, open3 does", editor: "micropython",
    uses: [door, P("w5_rolling_code.md#2")],
    code: (b) => swap(b[door], doorLoop, b[P("w5_rolling_code.md#2")]),
    run: { actions: ["radio:open1", 4000, "radio:open1", 4000, "radio:open3"], wait: 4000,
      expect: (l) => l.filter((x) => x === "Screen: DOOR OPEN").length === 2 || `expected the door to open twice, got ${JSON.stringify(l)}` } },
  { name: "Hackers Week 5 Caesar: ADA", editor: "micropython", block: secret, run: { wait: 1500, expect: ["DGD"] } },
  { name: "Hackers Week 5 Alice and Bob", editor: "micropython", uses: [secret, P("w5_secret_messages.md#2")], code: bob,
    run: { actions: ["A", "radio:PHHW DW WKH GRRU"], wait: 1500, expect: has("Screen: Heard: PHHW DW WKH GRRU | Means: MEET AT THE DOOR") } },
  { name: "Hackers Week 5 Be Eve, and crack it", editor: "micropython", uses: [secret, P("w5_secret_messages.md#2"), P("w5_secret_messages.md#3")],
    code: (b) => swap(bob(b), "        oled.show()\n", "        oled.show()\n" + b[P("w5_secret_messages.md#3")]),
    run: { actions: ["radio:PHHW DW WKH GRRU"], wait: 1500, expect: has("23: MEET AT THE DOOR", "1: QIIX EX XLI HSSV") } },
  { name: "Hackers Week 5 The key exchange: Bob's 19, mixed with Alice's 6, is 2", editor: "micropython", block: P("w5_key_exchange.md#1"),
    run: { actions: ["A", "radio:mix 19"], wait: 2500, expect: ["2"] } },

  // ---- Week 6 ----
  { name: "Hackers Week 6 A combination dial", editor: "micropython", block: P("w6_plan.md#1"),
    run: { actions: ["A", "B"], wait: 1000, expect: has("0") } }, // the knob reads 0 in the simulator
] };
