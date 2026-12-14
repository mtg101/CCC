// Makes the editor screenshots and short GIFs for the micro:bit handouts, by driving the real editors
// (MakeCode, python.microbit.org) in a hidden browser. Rerun it when an editor changes how it looks.
//
// First time, in this folder:   npm install
// Then, from the top folder:    node Microbit/tools/screenshots/make_screenshots.js            (all of them)
//                               node Microbit/tools/screenshots/make_screenshots.js btp3-dice  (names starting with...)
//
// It uses the Microsoft Edge that's already on the PC (or Chrome), headless: no window opens. GIFs need ffmpeg.
// Each picture is listed in SHOTS below: where it goes, and what to do in the editor to get it.
// Never edit the pictures by hand: change the list and rerun.

const path = require("path");
const fs = require("fs");
const { execFileSync } = require("child_process");
const { chromium } = require("playwright-core");

const MICROBIT = path.resolve(__dirname, "..", "..");
const BTP = "1 - Microbits - Blocks to Python";
const HACK = "2 - Microbits - Python Hackers";
const MAKECODE = "https://makecode.microbit.org/";
const VIEW = { width: 1280, height: 800 };
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// ---------- MakeCode ----------

class MakeCode {
  constructor(page) { this.page = page; }

  async newProject(language = "blocks") {
    const p = this.page;
    await p.goto(MAKECODE, { waitUntil: "domcontentloaded", timeout: 120000 });
    await p.waitForSelector(".newprojectcard", { timeout: 120000 });
    await sleep(500);
    await p.click(".newprojectcard");
    await sleep(800);
    await p.keyboard.press("Enter"); // the name box: keep "Untitled"
    await p.waitForSelector(".blocklySvg", { timeout: 120000 });
    await sleep(1500);
    await p.keyboard.press("Escape"); // the "take a tour" box
    await sleep(800);
    if (language === "python") await this.toPython();
  }

  async openLanguageMenu() {
    await this.page.locator("i.icon.chevron.down").filter({ visible: true }).first().click();
    await sleep(700);
  }

  async toPython() {
    const p = this.page;
    const tab = p.getByText("Python", { exact: true }).filter({ visible: true });
    if (await tab.count()) await tab.first().click();
    else {
      await this.openLanguageMenu();
      await p.getByText("Python", { exact: true }).filter({ visible: true }).last().click();
    }
    await p.waitForSelector(".monaco-editor .view-lines", { state: "attached", timeout: 60000 });
    await sleep(2500);
  }

  async toBlocks() {
    await this.page.getByText("Blocks", { exact: true }).filter({ visible: true }).first().click();
    await this.page.waitForSelector(".blocklyBlockCanvas", { state: "attached", timeout: 60000 });
    await sleep(2500);
  }

  // Replaces the whole program, typed into the Python editor as one paste.
  async setPython(code) {
    const p = this.page;
    await p.click(".monaco-editor .view-lines");
    await p.keyboard.press("Control+A");
    await p.evaluate((t) => navigator.clipboard.writeText(t), code);
    await p.keyboard.press("Control+V");
    await sleep(2000);
  }

  // What MakeCode itself writes as the Python: a check that the handouts quote it right.
  async readPython() {
    return this.page.evaluate(() =>
      [...document.querySelectorAll(".monaco-editor .view-line")]
        .map((l) => ({ top: parseFloat(l.style.top), text: l.innerText.replace(/ /g, " ") }))
        .sort((a, b) => a.top - b.top).map((l) => l.text).join("\n").trimEnd());
  }

  // Clicks into the empty Python editor, ready to type.
  async focusCode() {
    await this.page.click(".monaco-editor .view-lines");
    await this.page.keyboard.press("Control+A");
    await this.page.keyboard.press("Delete");
    await sleep(500);
  }

  async blocksRect(pad = 16) {
    const measure = () => this.page.evaluate(() => {
      // The workspace's blocks, not the hidden drawer's: the biggest one on the page.
      const all = [...document.querySelectorAll(".blocklyBlockCanvas")].map((e) => e.getBoundingClientRect());
      const b = all.sort((p, q) => q.width * q.height - p.width * p.height)[0];
      return { x: b.x, y: b.y, width: b.width, height: b.height };
    });
    // The part of the workspace you can see: right of the toolbox, which sits on top of it.
    const area = () => this.page.evaluate(() => {
      const w = document.querySelector(".blocklyMainBackground").getBoundingClientRect();
      const tb = document.querySelector(".blocklyToolboxDiv, .blocklyToolbox");
      const left = tb ? Math.max(w.left, tb.getBoundingClientRect().right) : w.left;
      return { x: left, y: w.top, width: w.right - left - 20, height: w.height - 20 };
    });
    let r = await measure();
    let ws = await area();
    // Too wide for the workspace? Widen the window until it fits.
    const want = r.width + 80 - ws.width;
    if (want > 0) {
      const v = this.page.viewportSize();
      await this.page.setViewportSize({ width: Math.ceil(v.width + want), height: v.height });
      await sleep(800);
      ws = await area();
      r = await measure();
    }
    // Drag an empty corner of the workspace, like a person would, so the blocks sit in its top left.
    const dx = ws.x + 40 - r.x, dy = ws.y + 40 - r.y;
    if (Math.abs(dx) > 2 || Math.abs(dy) > 2) {
      const sx = dx > 0 ? ws.x + 20 : ws.x + ws.width - 20, sy = ws.y + ws.height - 30;
      await this.page.mouse.move(sx, sy);
      await this.page.mouse.down();
      await this.page.mouse.move(sx + dx, sy + dy, { steps: 10 });
      await this.page.mouse.up();
      // The workspace glides on for a moment after a drag: measure once it has stopped.
      for (let i = 0, still = 0; i < 40 && still < 5; i++) {
        await sleep(300);
        const again = await measure();
        still = Math.abs(again.x - r.x) < 0.5 && Math.abs(again.y - r.y) < 0.5 ? still + 1 : 0;
        r = again;
      }
    }
    return grow(r, pad);
  }

  // The code that's there (with its line numbers), not the empty editor below it.
  async codeRect(pad = 12, minWidth = 0) {
    const r = await this.page.evaluate(() => {
      const ed = document.querySelector(".monaco-editor").getBoundingClientRect();
      let right = 0, bottom = 0;
      for (const l of document.querySelectorAll(".monaco-editor .view-line")) {
        const span = l.querySelector("span > span:last-child") || l;
        const b = l.getBoundingClientRect();
        const t = span.getBoundingClientRect();
        if (l.innerText.trim()) { right = Math.max(right, t.right); bottom = Math.max(bottom, b.bottom); }
      }
      return { x: ed.x, y: ed.y, width: right - ed.x, height: bottom - ed.y };
    });
    r.width = Math.max(r.width, minWidth);
    return grow(r, pad);
  }
}

function grow(r, pad) {
  return { x: Math.max(0, r.x - pad), y: Math.max(0, r.y - pad), width: r.width + 2 * pad, height: r.height + 2 * pad };
}

// ---------- python.microbit.org ----------

const PYTHON_EDITOR = "https://python.microbit.org/";

class PythonEditor {
  constructor(page) { this.page = page; }

  async open() {
    const p = this.page;
    await p.goto(PYTHON_EDITOR, { waitUntil: "domcontentloaded", timeout: 120000 });
    // The cookie box: keep only the cookies the site needs (its default), in a profile thrown away afterwards.
    await p.getByRole("button", { name: "Manage cookies" }).click({ timeout: 90000 });
    await sleep(800);
    await p.getByRole("button", { name: "Save settings" }).click();
    // The welcome box, the first time: "Start coding" closes it, as a student would.
    await p.getByRole("button", { name: "Start coding" }).click({ timeout: 20000 }).catch(() => {});
    await sleep(800);
    await p.waitForSelector(".cm-content", { timeout: 60000 });
    await sleep(1500);
  }

  async setCode(code) {
    const p = this.page;
    await p.click(".cm-content");
    await p.keyboard.press("Control+A");
    await p.evaluate((t) => navigator.clipboard.writeText(t), code);
    await p.keyboard.press("Control+V");
    await sleep(1200);
  }

  async clearCode() {
    await this.page.click(".cm-content");
    await this.page.keyboard.press("Control+A");
    await this.page.keyboard.press("Delete");
    await sleep(500);
  }

  async rect(locator, pad = 0) {
    const b = await locator.boundingBox({ timeout: 10000 });
    return grow(b, pad);
  }

  // The simulator's ▶ is inside its own frame.
  async startSimulator() {
    const sim = this.page.frameLocator("iframe").first();
    const play = sim.getByRole("button", { name: "Start simulator" });
    await play.waitFor({ timeout: 20000 });
    await play.evaluate((el) => el.click()); // a mouse click lands on the box around it
    await play.waitFor({ state: "hidden", timeout: 10000 }); // it goes once the simulator runs
  }

  // From the shake row down to the data log row, under the simulator.
  async sensorsBox() {
    const top = await this.page.getByRole("button", { name: "Send gesture" }).boundingBox();
    const bottom = await this.page.getByRole("button", { name: "Expand Radio module" }).boundingBox();
    return { x: 932, y: top.y - 8, width: 340, height: bottom.y + bottom.height - top.y + 16 };
  }
}

// Draws labelled boxes over the page, to point things out in a screenshot. items: [{ box, text, side }]
async function annotate(page, items) {
  await page.evaluate((items) => {
    for (const [i, it] of items.entries()) {
      const b = it.box;
      const frame = document.createElement("div");
      Object.assign(frame.style, { position: "fixed", left: b.x - 4 + "px", top: b.y - 4 + "px",
        width: b.width + 8 + "px", height: b.height + 8 + "px", border: "4px solid #e8590c",
        borderRadius: "10px", zIndex: 99998, pointerEvents: "none", boxSizing: "border-box" });
      const tag = document.createElement("div");
      tag.textContent = `${i + 1}. ${it.text}`;
      Object.assign(tag.style, { position: "fixed", zIndex: 99999, background: "#e8590c", color: "#fff",
        font: "600 16px Segoe UI, Arial, sans-serif", padding: "4px 10px", borderRadius: "8px",
        whiteSpace: "nowrap", pointerEvents: "none" });
      const side = it.side || "right";
      if (side === "right") Object.assign(tag.style, { left: b.x + b.width + 10 + "px", top: b.y + b.height / 2 - 14 + "px" });
      if (side === "left") Object.assign(tag.style, { right: innerWidth - b.x + 10 + "px", top: b.y + b.height / 2 - 14 + "px" });
      if (side === "below") Object.assign(tag.style, { left: b.x + "px", top: b.y + b.height + 10 + "px" });
      if (side === "above") Object.assign(tag.style, { left: b.x + "px", top: b.y - 40 + "px" });
      document.body.append(frame, tag);
    }
  }, items);
}

const EIGHT_BALL = `from microbit import *
import speech
import random

answers = ["Yes", "No", "Maybe", "Ask me later", "Definitely",
           "No way", "Of course", "I don't think so"]

while True:
    if accelerometer.was_gesture('shake'):
        display.show(Image.SURPRISED)
        answer = random.choice(answers)
        print("Shaken! Picked:", answer)
        speech.say(answer)
        display.clear()
    sleep(100)
`;

const TALK = `from microbit import *
import speech

speech.say("Hello! I am a micro:bit")
`;

// ---------- The pictures ----------

const DICE = `def on_gesture_shake():
    basic.show_number(randint(1, 6))
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
`;

const GUESS = {
  heartbeat: `def on_forever():
    basic.show_icon(IconNames.HEART)
    basic.pause(500)
    basic.show_icon(IconNames.SMALL_HEART)
    basic.pause(500)
basic.forever(on_forever)
`,
  counter: `score = 0
def on_button_pressed_a():
    global score
    score += 1
    basic.show_number(score)
input.on_button_pressed(Button.A, on_button_pressed_a)
`,
  day_or_night: `def on_button_pressed_a():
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
`,
  repeat: `def on_button_pressed_a():
    for index in range(4):
        music.play(music.tone_playable(262, music.beat(BeatFraction.QUARTER)), music.PlaybackMode.UNTIL_DONE)
        music.rest(music.beat(BeatFraction.QUARTER))
input.on_button_pressed(Button.A, on_button_pressed_a)
`,
  radio: `radio.set_group(1)
def on_button_pressed_a():
    radio.send_number(1)
input.on_button_pressed(Button.A, on_button_pressed_a)
def on_received_number(receivedNumber):
    basic.show_number(receivedNumber)
radio.on_received_number(on_received_number)
`,
};

// The switch at the top: Blocks | JavaScript ▾ (or Python).
const SWITCH = { x: 410, y: 0, width: 345, height: 64 };

const SHOTS = [
  {
    name: "btp3-switch-javascript", out: [BTP, "images/week_3/switch_javascript.png"],
    async run(mc) {
      await mc.newProject();
      await mc.openLanguageMenu();
      return { ...SWITCH, height: 150 };
    },
  },
  {
    name: "btp3-dice-blocks", out: [BTP, "images/week_3/dice_blocks.png"],
    async run(mc) {
      await mc.newProject("python");
      await mc.setPython(DICE);
      await mc.toBlocks();
      return mc.blocksRect();
    },
  },
  {
    name: "btp3-flip", out: [BTP, "images/week_3/flip.gif"], gif: true,
    async setup(mc) {
      await mc.newProject("python");
      await mc.setPython(DICE);
      await mc.toBlocks();
    },
    async run(mc) {
      await sleep(1500);
      await mc.toPython();
      await sleep(1500);
      await mc.toBlocks();
      await sleep(1000);
      return { x: 410, y: 0, width: 870, height: 260 };
    },
  },
  {
    name: "btp3-autocomplete", out: [BTP, "images/week_3/autocomplete.gif"], gif: true,
    async setup(mc) {
      await mc.newProject("python");
      await mc.focusCode();
    },
    async run(mc) {
      const k = mc.page.keyboard;
      await sleep(800);
      await k.type("basic.", { delay: 250 });
      await sleep(2500);
      await k.type("show_i", { delay: 300 });
      await sleep(2000);
      await k.press("Enter");
      await sleep(2500);
      return { x: 632, y: 64, width: 648, height: 330 };
    },
  },
  {
    name: "btp3-indent", out: [BTP, "images/week_3/indent.gif"], gif: true,
    async setup(mc) {
      await mc.newProject("python");
      await mc.focusCode();
    },
    async run(mc) {
      const k = mc.page.keyboard;
      const typeLine = async (t) => { await k.type(t, { delay: 55 }); await sleep(300); await k.press("Escape"); await sleep(600); };
      await sleep(800);
      await typeLine("def on_button_pressed_a():");
      await k.press("Enter"); await sleep(1500); // the editor pushes the next line in
      await typeLine("basic.show_icon(IconNames.HEART");
      await k.press("End");
      await k.press("Enter"); await sleep(1200);
      await k.press("Backspace"); await sleep(1500); // back out, for the line after
      await typeLine("input.on_button_pressed(Button.A, on_button_pressed_a");
      await k.press("End");
      await sleep(2500);
      return { x: 632, y: 64, width: 648, height: 230 };
    },
  },
  {
    name: "btp3-squiggle", out: [BTP, "images/week_3/squiggle.png"],
    async run(mc) {
      await mc.newProject("python");
      await mc.setPython(DICE.replace("shake():", "shake()"));
      await sleep(3000);
      // The squiggle is tiny, and the editor won't let it be hovered directly: move the mouse onto it.
      const box = await mc.page.evaluate(() => {
        const r = document.querySelector(".squiggly-error").getBoundingClientRect();
        return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
      });
      await mc.page.mouse.move(box.x - 20, box.y - 20);
      await mc.page.mouse.move(box.x, box.y, { steps: 5 });
      await sleep(3000);
      return { x: 632, y: 64, width: 648, height: 200 };
    },
  },
  ...Object.entries(GUESS).map(([key, code], i) => ({
    name: `btp3-guess-${key}`, out: [BTP, `images/week_3/guess_${i + 1}_${key}.png`],
    async run(mc) {
      await mc.newProject("python");
      await mc.setPython(code);
      await mc.toBlocks();
      await mc.toPython(); // what MakeCode writes back, after a round trip through blocks
      console.log("  MakeCode writes:\n" + indent(await mc.readPython()));
      await mc.toBlocks();
      return mc.blocksRect(); // last: switching redraws the blocks somewhere else
    },
  })),
  {
    name: "btp5-editor", out: [BTP, "images/week_5/editor.png"], editor: "python",
    async run(ed) {
      await ed.open();
      await ed.setCode(TALK);
      const p = ed.page;
      await annotate(p, [
        { box: await ed.rect(p.getByText("Reference", { exact: true }).first().locator("xpath=.."), 2), text: "Reference", side: "right" },
        { box: await ed.rect(p.getByText("API", { exact: true }).first().locator("xpath=.."), 2), text: "API", side: "right" },
        { box: await ed.rect(p.locator(".cm-content"), 0).then((b) => ({ ...b, width: 560, height: 120 })), text: "Your code", side: "right" },
        { box: await ed.rect(p.locator("iframe").first(), 0).then((b) => ({ x: b.x + 9, y: b.y + 8, width: 150, height: 116 })), text: "The simulator: press ▶", side: "below" },
        { box: await ed.sensorsBox(), text: "Sensors", side: "left" },
        { box: await ed.rect(p.getByRole("button", { name: "Send to micro:bit" }), 2), text: "Send to micro:bit", side: "above" },
      ]);
      await sleep(500);
      return { x: 0, y: 0, width: 1280, height: 800 };
    },
  },
  {
    name: "btp5-reference", out: [BTP, "images/week_5/reference.png"], editor: "python",
    async run(ed) {
      await ed.open();
      await ed.page.getByText("Reference", { exact: true }).first().click();
      await sleep(2500);
      return { x: 0, y: 0, width: 1280, height: 800 };
    },
  },
  {
    name: "btp5-dot-popup", out: [BTP, "images/week_5/dot_popup.gif"], gif: true, editor: "python",
    async setup(ed) {
      await ed.open();
      await ed.setCode("from microbit import *\n\n");
      await ed.page.keyboard.press("Control+End");
    },
    async run(ed) {
      const k = ed.page.keyboard;
      await sleep(800);
      await k.type("display.", { delay: 250 });
      await sleep(2500);
      await k.type("sc", { delay: 300 });
      await sleep(1500);
      await k.press("Enter");
      await sleep(800);
      await k.type("(", { delay: 200 });
      await sleep(3000);
      return { x: 86, y: 64, width: 834, height: 360 };
    },
  },
  {
    name: "btp5-serial", out: [BTP, "images/week_5/serial.png"], editor: "python",
    async run(ed) {
      await ed.open();
      await ed.setCode(EIGHT_BALL);
      const p = ed.page;
      await ed.startSimulator();
      await sleep(4000);
      await p.getByRole("button", { name: "Show serial" }).click();
      await sleep(800);
      for (let i = 0; i < 4; i++) {
        await p.getByRole("button", { name: "Send gesture" }).click();
        await sleep(2500);
      }
      return { x: 920, y: 0, width: 360, height: 540 };
    },
  },
];

function indent(t) { return t.split("\n").map((l) => "    | " + l).join("\n"); }

// ---------- Running them ----------

async function launch() {
  for (const channel of ["msedge", "chrome", undefined]) {
    try { return await chromium.launch({ channel, headless: true }); } catch (e) { /* try the next */ }
  }
  throw new Error("No Edge, Chrome or Playwright Chromium found");
}

async function png(browser, shot, file) {
  const ctx = await browser.newContext({ viewport: VIEW, deviceScaleFactor: 2, permissions: ["clipboard-read", "clipboard-write"] });
  const page = await ctx.newPage();
  try {
    const clip = await shot.run(shot.editor === "python" ? new PythonEditor(page) : new MakeCode(page));
    await page.screenshot({ path: file, clip });
  } catch (e) {
    await page.screenshot({ path: path.join(__dirname, "_failed.png") }).catch(() => {});
    throw e;
  } finally { await ctx.close(); }
}

async function gif(browser, shot, file) {
  const videoDir = path.join(__dirname, "_video");
  fs.rmSync(videoDir, { recursive: true, force: true });
  const ctx = await browser.newContext({
    viewport: VIEW, deviceScaleFactor: 1, permissions: ["clipboard-read", "clipboard-write"],
    recordVideo: { dir: videoDir, size: VIEW },
  });
  const page = await ctx.newPage();
  const t0 = Date.now();
  let clip, start;
  try {
    const mc = shot.editor === "python" ? new PythonEditor(page) : new MakeCode(page);
    await shot.setup(mc);
    start = (Date.now() - t0) / 1000;
    clip = await shot.run(mc);
  } finally { await ctx.close(); }
  const video = await page.video().path();
  const c = `${Math.round(clip.width)}:${Math.round(clip.height)}:${Math.round(clip.x)}:${Math.round(clip.y)}`;
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-ss", String(start), "-i", video, "-vf",
    `crop=${c},fps=6,tpad=stop_mode=clone:stop_duration=1.5,split[a][b];[a]palettegen=max_colors=64:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle`,
    "-loop", "0", file]);
  fs.rmSync(videoDir, { recursive: true, force: true });
}

(async () => {
  const wanted = process.argv.slice(2);
  const shots = SHOTS.filter((s) => !wanted.length || wanted.some((w) => s.name.startsWith(w)));
  if (!shots.length) { console.log("Nothing matches. Names:\n" + SHOTS.map((s) => "  " + s.name).join("\n")); return; }
  const browser = await launch();
  let failed = 0;
  for (const shot of shots) {
    const file = path.join(MICROBIT, ...shot.out);
    fs.mkdirSync(path.dirname(file), { recursive: true });
    try {
      await (shot.gif ? gif : png)(browser, shot, file);
      console.log(`wrote ${path.relative(MICROBIT, file)}`);
    } catch (e) {
      failed++;
      console.log(`FAILED ${shot.name}: ${e.message.split("\n")[0]}`);
    }
  }
  await browser.close();
  if (failed) process.exit(1);
})();
