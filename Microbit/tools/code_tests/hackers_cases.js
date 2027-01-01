// The tests for micro:bits: micro:bit to Pico's micro:bit code, and the parked Python Hackers weeks it grew from
// (python_hackers/): every ```python block on those pages, run in python.microbit.org
// with the course's drivers (oled, ir, robot) added to the project, the way students get them from the starter.
// Same case format as cases.js (see the notes at its top). The simulator has none of the course's parts, so:
// - the screen driver prints what would be on the screen ("Screen: Hello!"), which the tests read;
// - there's no robot: its driver prints what the wheels and headlights would do ("Wheels: 50 50"), the line
//   sensors see no line, and distance() gives 0 (no echo);
// - ir.receive() and ir.record() hear nothing (None), and ir.send() runs without a receiver;
// - every pin reads 0, so a button on a pin with a pull-up looks pressed, and the knob reads 0.
// So these check that each program runs without an error, and its logic where the simulator can reach it.
// Real parts are checked by hand on the test kit (see PLAN).
const fs = require("fs");
const path = require("path");

const HACK = "2 - Microbits - Microbit to Pico";
const demo = (file) => () => fs.readFileSync(path.resolve(__dirname, "..", "..", HACK, "robot", file), "utf8");

// Swaps one piece of a program for another; the piece must be there exactly once.
function swap(code, from, to) {
  const n = code.split(from).length - 1;
  if (n !== 1) throw new Error(`expected ${JSON.stringify(from)} once, found it ${n} times`);
  return code.replace(from, to);
}
const has = (...wanted) => (lines) => wanted.every((w) => lines.some((l) => (w instanceof RegExp ? w.test(l) : l === w)))
  || `expected ${wanted.map(String).join(", ")} in ${JSON.stringify(lines.slice(0, 12))}`;

// Weeks 3 to 6 are parked in python_hackers/ (1 January 2027): Weeks 1 and 2 carried on into micro:bit to Pico.
const PARKED = "python_hackers/";
const P = (id) => (/^w[12]_/.test(id) ? "" : PARKED) + `tutorials/${id}`;
const crossing = P("w1_crossing.md#1");

// Week 3's moves, put together the way the page says: TURN under SPEED, the square in A, the dance, then B.
const moves = P("w3_moves.md#1");
const aBody = "    if button_a.was_pressed():\n        forward(1000)\n        right(500)\n        back(1000)\n        left(500)\n";
function square(b) {
  return swap(swap(b[moves], "SPEED = 50\n", "SPEED = 50\n" + b[P("w3_moves.md#2")]), aBody, b[P("w3_moves.md#3")]);
}
function dancing(b) {
  return swap(square(b), "display.show(Image.ARROW_N)\n", b[P("w3_moves.md#4")] + "\ndisplay.show(Image.ARROW_N)\n")
    + b[P("w3_moves.md#5")];
}

// Week 4's road follower, with the page's "remember the last turn" put in.
const road = P("w4_follow_the_road.md#1");
function remembering(b) {
  let code = swap(b[road], "going = False\n\nwhile", 'going = False\nlast = "left"\n\nwhile');
  const oldIf = code.slice(code.indexOf("        if left and right:"), code.indexOf("    sleep(10)"));
  return swap(code, oldIf, b[P("w4_follow_the_road.md#2")]);
}

// Week 5's hijacked robot, and its loop swapped for the rolling code's.
const hijacked = P("w5_hijack_the_robot.md#1");
const robotLoop = 'while True:\n    message = radio.receive()\n    if message == "F":\n        forward()\n    if message == "L":\n        left()\n';
const secret = P("w6_secret_messages.md#1");
const bob = (b) => swap(b[secret], 'display.scroll(caesar("ADA", 3))\n', b[P("w6_secret_messages.md#2")]);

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
      for (const m of ["oled.py", "ir.py", "robot.py"]) {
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
  { name: "Hackers Week 3 Start here: make it move", editor: "micropython", block: PARKED + "week_3.md#1",
    run: { actions: ["A"], wait: 2000, expect: has("Wheels: 50 50", "Wheels: 0 0") } },
  { name: "Hackers Week 3 Moves as functions", editor: "micropython", block: moves,
    run: { actions: ["A"], wait: 4000, expect: has("Wheels: 50 50", "Wheels: 50 -50", "Wheels: -50 -50", "Wheels: -50 50") } },
  { name: "Hackers Week 3 A square", editor: "micropython", uses: [moves, P("w3_moves.md#2"), P("w3_moves.md#3")], code: square,
    run: { actions: ["A"], wait: 7000, expect: (l) => l.filter((x) => x === "Wheels: 50 -50").length === 4
      || `expected 4 right turns, got ${JSON.stringify(l)}` } },
  { name: "Hackers Week 3 A dance on B", editor: "micropython",
    uses: [moves, P("w3_moves.md#2"), P("w3_moves.md#3"), P("w3_moves.md#4"), P("w3_moves.md#5")], code: dancing,
    run: { actions: ["B"], wait: 3500, expect: has("Lights: (0, 255, 0) (255, 0, 120)", "Lights: (255, 0, 120) (0, 255, 0)", "Lights: (0, 0, 0) (0, 0, 0)") } },
  { name: "Hackers Week 3 Stop before the wall", editor: "micropython", block: P("w3_robot_pet.md#1"),
    run: { actions: ["A"], wait: 1500, expect: has("Wheels: 35 35", "Image.ARROW_N") } }, // distance 0: nothing in front
  { name: "Hackers Week 3 A robot pet", editor: "micropython", block: P("w3_robot_pet.md#2"),
    run: { actions: ["A", 500, "B"], wait: 1500, expect: has("Wheels: 35 35", "Lights: (0, 0, 255) (0, 0, 255)", "Image.ASLEEP", "Wheels: 0 0") } },

  // ---- Week 4 ----
  { name: "Hackers Week 4 Start here: what the robot sees", editor: "micropython", block: PARKED + "week_4.md#1", run: { wait: 1500 } },
  { name: "Hackers Week 4 Follow the road (no road: it stops)", editor: "micropython", block: road,
    run: { actions: ["A"], wait: 1500, expect: has("Wheels: 0 0") } },
  { name: "Hackers Week 4 Remember the last turn (no road: it turns left to look)", editor: "micropython",
    uses: [road, P("w4_follow_the_road.md#2")], code: remembering,
    run: { actions: ["A"], wait: 1500, expect: has("Wheels: -30 35") } },
  { name: "Hackers Week 4 A self-driving car", editor: "micropython", block: P("w4_self_driving.md#1"),
    run: { actions: ["A", 500, "B"], wait: 1500, expect: has("Image.ARROW_N", "Wheels: -30 35", "Wheels: 0 0", "Lights: (0, 0, 0) (0, 0, 0)") } },

  // ---- Week 5 ----
  { name: "Hackers Week 5 Start here: read the remote", editor: "micropython", block: PARKED + "week_5.md#1", run: { wait: 1500 } },
  { name: "Hackers Week 5 The remote controls your micro:bit", editor: "micropython", block: P("w5_remote_controls.md#1"), run: { wait: 1500 } },
  { name: "Hackers Week 5 Be the remote", editor: "micropython", uses: [P("w5_remote_controls.md#1"), P("w5_be_the_remote.md#1")],
    code: (b) => b[P("w5_remote_controls.md#1")] + b[P("w5_be_the_remote.md#1")],
    run: { actions: ["A"], wait: 1500 } },
  { name: "Hackers Week 5 Record and replay", editor: "micropython", block: P("w5_record_replay.md#1"),
    run: { actions: ["B"], wait: 1500 } },
  { name: "Hackers Week 5 A light show: record lots of buttons", editor: "micropython", block: P("w5_record_replay.md#2"),
    run: { actions: ["A", "B"], wait: 1500, expect: has(/^Screen:/) } },
  { name: "Hackers Week 5 Hijack: the robot drives on F, turns on L", editor: "micropython", block: hijacked,
    run: { actions: ["radio:F", 1000, "radio:L"], wait: 1500, expect: has("Wheels: 40 40", "Wheels: -40 40", "Image.ARROW_N", "Image.ARROW_W") } },
  { name: "Hackers Week 5 Hijack: the remote", editor: "micropython", block: P("w5_hijack_the_robot.md#2"), run: { actions: ["A", "B"], wait: 1000 } },
  { name: "Hackers Week 5 Hijack: Eve, the spy", editor: "micropython", block: P("w5_hijack_the_robot.md#3"),
    run: { actions: ["radio:F", "B"], wait: 1000, expect: has("Screen: Heard: F", "Screen: Heard: F | Sent it again!") } },
  { name: "Hackers Week 5 Hijack: a secret word", editor: "micropython", uses: [hijacked, P("w5_hijack_the_robot.md#4")],
    code: (b) => swap(b[hijacked], '    if message == "F":\n', b[P("w5_hijack_the_robot.md#4")]),
    run: { actions: ["radio:F", 1000, "radio:F swordfish"], wait: 1500,
      expect: (l) => l.filter((x) => x === "Wheels: 40 40").length === 1 || `expected it to drive once, got ${JSON.stringify(l)}` } },
  { name: "Hackers Week 5 The rolling code's remote", editor: "micropython", block: P("w5_rolling_code.md#1"), run: { actions: ["A", "A"], wait: 1000 } },
  { name: "Hackers Week 5 The rolling code's robot: F1 drives, F1 again doesn't, F3 does", editor: "micropython",
    uses: [hijacked, P("w5_rolling_code.md#2")],
    code: (b) => swap(b[hijacked], robotLoop, b[P("w5_rolling_code.md#2")]),
    run: { actions: ["radio:F1", 1000, "radio:F1", 1000, "radio:F3"], wait: 1500,
      expect: (l) => l.filter((x) => x === "Wheels: 40 40").length === 2 || `expected it to drive twice, got ${JSON.stringify(l)}` } },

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

  // ---- Week 6 ----
  { name: "Hackers Week 6 Start here: the safe (ABBA opens it)", editor: "micropython", block: PARKED + "week_6.md#1",
    run: { actions: ["A", "B", "B", "A"], wait: 1500, expect: ["A", "B", "B", "A", "Image.YES"] } },
  { name: "Hackers Week 6 The safe: a wrong code", editor: "micropython", uses: [PARKED + "week_6.md#1"], code: (b) => b[PARKED + "week_6.md#1"],
    run: { actions: ["B", "B", "B", "B"], wait: 1500, expect: ["B", "B", "B", "B", "Image.NO"] } },
  { name: "Hackers Week 6 The burglar alarm: ABBA arms it, nothing moves, ABBA turns it off", editor: "micropython",
    block: P("w6_burglar_alarm.md#1"),
    run: { actions: ["A", "B", "B", "A", 1500, "A", "B", "B", "A"], wait: 2500,
      expect: (l) => (has("Screen: OFF", "Screen: ARMED")(l) === true && !l.includes("Screen: INTRUDER!")
        && l.lastIndexOf("Screen: OFF") > l.indexOf("Screen: ARMED")) || `expected OFF, ARMED, OFF, got ${JSON.stringify(l)}` } },
  { name: "Hackers Week 6 The burglar alarm: a wrong code", editor: "micropython", uses: [P("w6_burglar_alarm.md#1")],
    code: (b) => b[P("w6_burglar_alarm.md#1")],
    run: { actions: ["B", "B", "B", "B"], wait: 2000, expect: has("Screen: WRONG CODE") } },
  { name: "Hackers Week 6 Caesar: ADA", editor: "micropython", block: secret, run: { wait: 1500, expect: ["DGD"] } },
  { name: "Hackers Week 6 Alice and Bob", editor: "micropython", uses: [secret, P("w6_secret_messages.md#2")], code: bob,
    run: { actions: ["A", "radio:PHHW DW WKH GRRU"], wait: 1500, expect: has("Screen: Heard: PHHW DW WKH GRRU | Means: MEET AT THE DOOR") } },
  { name: "Hackers Week 6 Be Eve, and crack it", editor: "micropython", uses: [secret, P("w6_secret_messages.md#2"), P("w6_secret_messages.md#3")],
    code: (b) => swap(bob(b), "        oled.show()\n", "        oled.show()\n" + b[P("w6_secret_messages.md#3")]),
    run: { actions: ["radio:PHHW DW WKH GRRU"], wait: 1500, expect: has("23: MEET AT THE DOOR", "1: QIIX EX XLI HSSV") } },
  { name: "Hackers Week 6 The key exchange: Bob's 19, mixed with Alice's 6, is 2", editor: "micropython", block: P("w6_key_exchange.md#1"),
    run: { actions: ["A", "radio:mix 19"], wait: 2500, expect: ["2"] } },

  // ---- Kuro's robot guide (robot/keyestudio_robot.md) ----
  // MakeCode with Keyestudio's Mini Car extension (it brings IrRemote with it): checked it has no errors and flips to
  // blocks; not run, as the simulator has no robot.
  { name: "Robot guide: the remote control (MakeCode, Mini Car extension)", editor: "makecode", block: "robot/keyestudio_robot.md#1",
    extension: { search: "https://github.com/keyestudio2019/MiniCar", title: "Mini Car" } },
  { name: "Robot guide: the remote control (MicroPython)", editor: "micropython", block: "robot/keyestudio_robot.md#2", run: { wait: 1500 } },
  // Kuro's robot demos (robot/*.py: not on a page, so read from their files).
  { name: "Robot demo: check_robot.py (each wheel, both back, the lights, then the sensors)", editor: "micropython", code: demo("check_robot.py"),
    run: { actions: ["A", 2600, "A", 2600, "A", 2600, "A", 6600, "A"], wait: 1500,
      expect: (l) => ["Wheels: 50 0", "Wheels: 0 50", "Wheels: -50 -50"].every((w) => l.includes(w)) && l.some((x) => x.startsWith("line False False cm 0"))
        || `expected each wheel, both back, then the sensors, got ${JSON.stringify(l)}` } },
  { name: "Robot demo: stop_before_hand.py (A creeps forward, nothing in front; B stops it)", editor: "micropython", code: demo("stop_before_hand.py"),
    run: { actions: ["A", 1500, "B"], wait: 1000, expect: has("Image.ARROW_N", "Wheels: 35 35", "Wheels: 0 0") } },
  { name: "Robot demo: line_follower.py (A goes, no line so it stops confused; B ends it)", editor: "micropython", code: demo("line_follower.py"),
    run: { actions: ["A", 2000, "B"], wait: 1000, expect: has("Image.HAPPY", "Image.CONFUSED", "Wheels: 0 0") } },
] };
