// Makes the editor screenshots and short GIFs for the micro:bit handouts, by driving the real editors
// (MakeCode, python.microbit.org) in a hidden browser. Rerun it when an editor changes how it looks.
//
// First time, in this folder:   npm install
// Then, from the top folder:    node Microbit/tools/screenshots/make_screenshots.js            (all of them)
//                               node Microbit/tools/screenshots/make_screenshots.js btp3-dice  (names starting with...)
//
// It uses the Microsoft Edge that's already on the PC (or Chrome), headless: no window opens. GIFs need ffmpeg.
// Each picture is listed below: where it goes, and what to do in the editor to get it. SHOTS are the editor
// screenshots; SIM_SHOTS (MakeCode) and PY_SHOTS (python.microbit.org) are "what you'll make": the finished
// program running in the simulator, cropped to the micro:bit (radio programs: both boards, side by side).
// Never edit the pictures by hand: change the list and rerun.

const path = require("path");
const fs = require("fs");
const { execFileSync } = require("child_process");
const { chromium } = require("playwright-core");

const MICROBIT = path.resolve(__dirname, "..", "..");
const BTP = "1 - Microbits - Blocks to Python";
const HACK = "2 - Microbits - Microbit to Pico";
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

  // ---- The simulator: run the program, press its buttons, and crop to the micro:bit(s) ----

  async startSim() {
    // The grey "<" tab that folds the simulator away pokes into the crop: hide it.
    await this.page.addStyleTag({ content: "#computertogglesim { visibility: hidden !important; }" });
    await this.page.locator(".simtoolbar .play-button").filter({ visible: true }).first().click();
    await sleep(3500);
  }

  // One frame per simulated micro:bit (a radio program gets two), top to bottom.
  simFrames() { return this.page.frames().filter((f) => f.url().includes("---simulator")); }

  async press(button = "A", board = 0, hold = 150) {
    // By name, not by place: a program that uses the logo gets a "logo touch" button first (December 2026).
    const f = this.simFrames()[board];
    const b = button === "logo" ? f.locator('g[aria-label^="logo touch"]').first()
      : f.locator(`g[aria-label="${{ A: "A", B: "B", AB: "A+B" }[button]}"] .sim-button-outer`).first();
    await b.dispatchEvent("pointerdown");
    await sleep(hold);
    await b.dispatchEvent("pointerup");
  }

  // A program that plays sound gets headphones drawn on pins 0 and GND, with leads that look like wiring (and it
  // shrinks the board to fit them): hide everything but the micro:bit itself, and the pins' number labels.
  async hideParts() {
    for (const f of this.simFrames()) {
      await f.evaluate(() => {
        let el = document.querySelector("svg.sim");
        while (el.parentElement && !["body", "div"].includes(el.parentElement.tagName.toLowerCase())) {
          for (const s of el.parentElement.children) if (s !== el && !["defs", "style"].includes(s.tagName)) s.style.display = "none";
          el = el.parentElement;
        }
        // Then zoom the picture to the board alone, so it's drawn as big as one without parts.
        const root = el, board = document.querySelector("svg.sim");
        const r = root.getBoundingClientRect(), bb = board.getBoundingClientRect(), vb = root.viewBox.baseVal;
        const sx = vb.width / r.width, sy = vb.height / r.height;
        root.setAttribute("viewBox", [vb.x + (bb.x - r.x) * sx, vb.y + (bb.y - r.y) * sy, bb.width * sx, bb.height * sy].join(" "));
        const st = document.createElement("style");
        st.textContent = ".sim-text-pin { display: none !important; }";
        document.head.append(st);
      });
    }
    await sleep(800);
  }

  // Makes randint's answers come out in this order, over and over, so a short GIF shows every face (left to
  // chance, a few shakes can easily repeat one). The program itself is unchanged: it still picks with randint.
  async fixRandom(results) {
    await this.simFrames()[0].evaluate((v) => { let i = 0; pxsim.Math_.randomRange = () => v[i++ % v.length]; }, results);
  }

  // A real click on the simulator's SHAKE button (a click event on its own doesn't reach it).
  async shake(board = 0) {
    await this.simFrames()[board].locator(".sim-shake").first().click({ force: true });
  }

  // Around every simulated micro:bit, as one box.
  async boardsRect(pad = 8) {
    const boxes = [];
    // With parts on the pins (a light strip), the whole picture: board and parts.
    for (const f of this.simFrames()) {
      if (!this.withParts) { boxes.push(await f.locator(".sim-board").first().boundingBox()); continue; }
      const all = [];
      for (const s of await f.locator("svg").all()) { const b = await s.boundingBox(); if (b && b.width > 60) all.push(b); }
      // As wide as the board (the parts hang below it), as tall as everything.
      const board = await f.locator(".sim-board").first().boundingBox();
      const y = Math.min(...all.map((b) => b.y));
      boxes.push({ x: board.x, y, width: board.width, height: Math.max(...all.map((b) => b.y + b.height)) - y });
    }
    // Several boards: each one on its own (sideBySide scrolls to each, as a parts can push one off the screen).
    if (boxes.length > 1 && !this.oneBox) return this.simFrames().map((f) => f.locator(".sim-board").first());
    const x = Math.min(...boxes.map((b) => b.x)), y = Math.min(...boxes.map((b) => b.y));
    const r = Math.max(...boxes.map((b) => b.x + b.width)), btm = Math.max(...boxes.map((b) => b.y + b.height));
    return grow({ x, y, width: r - x, height: btm - y }, pad);
  }

  // An extension, the way a student adds one: Extensions, search, pick it.
  async addExtension(name) {
    const p = this.page;
    await p.getByText("Extensions", { exact: true }).filter({ visible: true }).first().click({ force: true });
    const search = p.locator("input[placeholder*='Search']").filter({ visible: true }).last();
    await search.waitFor({ timeout: 60000 });
    await search.fill(name);
    await search.press("Enter");
    await sleep(4000);
    const title = p.getByText(name, { exact: true }).filter({ visible: true }).first();
    const box = await title.boundingBox();
    await p.mouse.click(box.x + box.width / 2, box.y + box.height / 2);
    await sleep(6000);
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

  // Up to the Home page (My projects, Import, New project), as a student first sees it.
  async home() {
    const p = this.page;
    await p.goto(PYTHON_EDITOR, { waitUntil: "domcontentloaded", timeout: 120000 });
    // The cookie box: keep only the cookies the site needs (its default), in a profile thrown away afterwards.
    await p.getByRole("button", { name: "Manage cookies" }).click({ timeout: 90000 });
    await sleep(800);
    await p.getByRole("button", { name: "Save settings" }).click();
    // Since December 2026 the editor opens on a Home page, with a "What's new" box the first time.
    await p.getByRole("button", { name: "Get started" }).click({ timeout: 20000 }).catch(() => {});
    await p.getByText("New project", { exact: true }).first().waitFor({ timeout: 30000 });
    await sleep(1000);
  }

  // A new project, as a student starts one: New project, keep the name, Create, then the welcome box's Start coding.
  async open() {
    const p = this.page;
    await this.home();
    await p.getByText("New project", { exact: true }).first().click();
    await p.getByRole("button", { name: "Create" }).click({ timeout: 20000 });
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
      if (side === "below-left") Object.assign(tag.style, { right: innerWidth - b.x - b.width + "px", top: b.y + b.height + 10 + "px" });
      if (side === "above") Object.assign(tag.style, { left: b.x + "px", top: b.y - 40 + "px" });
      if (side === "inside") Object.assign(tag.style, { right: innerWidth - b.x - b.width + 14 + "px", top: b.y + b.height - 46 + "px" });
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

// A tutorial page's first program (its first ```python block, indents under a numbered step taken off).
function pageCode(file, n = 1) { // the page's nth python block
  const md = fs.readFileSync(path.join(MICROBIT, BTP, file), "utf8").replace(/\r/g, "");
  const m = [...md.matchAll(/^( *)```python\n([\s\S]*?)^ *```/gm)][n - 1];
  return m[2].split("\n").map((l) => l.slice(m[1].length)).join("\n");
}
const HELLO = pageCode("week_3.md", 1); // Week 3's Type one yourself (the bug hunt breaks it)
const RACE1 = pageCode("tutorials/w4_two_races.md"); // Week 4's Race 1: seven pictures, seven pauses

const GUESS = {
  heartbeat: `def on_forever():
    basic.show_icon(IconNames.HEART)
    basic.pause(500)
    basic.show_icon(IconNames.SMALL_HEART)
    basic.pause(500)
basic.forever(on_forever)
`,
  counter: `def on_button_pressed_a():
    global score
    score += 1
    basic.show_number(score)
input.on_button_pressed(Button.A, on_button_pressed_a)

score = 0
score = 0
`, // twice: MakeCode's blocks drop a lone "score = 0" (it counts as just making the variable), and the page asks for on start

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


// The take-your-code-home page, from this repo, and a short program to take home on it.
const TAKE_HOME = require("url").pathToFileURL(path.join(MICROBIT, "tools", "take_home", "index.html")).href;
const TAKE_HOME_CODE = `from microbit import *

while True:
    if button_a.was_pressed():
        display.show(Image.HAPPY)
    if button_b.was_pressed():
        display.scroll("Hello!")
`;

// A key press can't be seen in a recording: show the key's name in a caption box at (x, y) on the page while it's pressed.
async function pressShown(page, key, label, x, y, hold = 1400) {
  await page.evaluate(({ label, x, y }) => {
    let d = document.getElementById("key-caption");
    if (!d) {
      d = document.createElement("div");
      d.id = "key-caption";
      d.style.cssText = "position:fixed;z-index:2147483647;pointer-events:none;background:#3454d1;color:white;" +
        "font:bold 26px 'Segoe UI',sans-serif;padding:6px 16px;border-radius:8px;box-shadow:0 2px 6px rgba(0,0,0,.3)";
      document.body.appendChild(d);
    }
    d.textContent = label; d.style.left = x + "px"; d.style.top = y + "px"; d.style.display = "block";
  }, { label, x, y });
  await sleep(500);
  await page.keyboard.press(key);
  await sleep(hold);
  await page.evaluate(() => { const d = document.getElementById("key-caption"); if (d) d.style.display = "none"; });
}

// Headless recordings have no mouse pointer: draw one into the page, following the mouse, so a GIF shows where it hovers and clicks.
async function showPointer(page) {
  await page.evaluate(() => {
    if (document.getElementById("fake-pointer")) return;
    const d = document.createElement("div");
    d.id = "fake-pointer";
    d.style.cssText = "position:fixed;left:-50px;top:-50px;width:22px;height:32px;z-index:2147483647;pointer-events:none";
    d.innerHTML = '<svg width="22" height="32" viewBox="0 0 22 32"><path d="M1 1 L1 25 L7 19 L11 30 L15 28 L11 18 L19 18 Z" fill="black" stroke="white" stroke-width="1.5"/></svg>';
    document.body.appendChild(d);
    document.addEventListener("mousemove", (e) => { d.style.left = e.clientX + "px"; d.style.top = e.clientY + "px"; }, true);
  });
}

// The bug hunt's way of reading a squiggle, with the mouse only: hover over the squiggle on the cursor's line (the first one,
// if that line has none), wait for its message to pop up, then click View Problem in it, which opens the message in a strip
// under the line. Escape closes it.
async function hoverViewProblem(page) {
  await showPointer(page);
  const boxes = (await Promise.all((await page.locator(".monaco-editor .squiggly-error").all()).map((l) => l.boundingBox()))).filter(Boolean);
  const cur = await page.locator(".monaco-editor .current-line").first().boundingBox();
  const onLine = boxes.filter((b) => cur && b.y + b.height / 2 > cur.y && b.y + b.height / 2 < cur.y + cur.height);
  const pick = (onLine.length ? onLine : boxes).sort((a, b) => a.y - b.y || a.x - b.x)[0];
  await page.mouse.move(pick.x + Math.min(pick.width / 2, 20), pick.y + pick.height / 2, { steps: 15 });
  await sleep(2500); // the message pops up
  const link = page.locator(".monaco-hover a, .monaco-hover .action").filter({ hasText: "View Problem" }).first();
  const lb = await link.boundingBox();
  await page.mouse.move(lb.x + lb.width / 3, lb.y + lb.height / 2, { steps: 12 });
  await sleep(600);
  await page.mouse.click(lb.x + lb.width / 3, lb.y + lb.height / 2);
  await page.mouse.move(5, 795, { steps: 10 }); // out of the way, so the hover doesn't come back
}

const SHOTS = [
  {
    // For saving.md: the Share box, before and after. **This publishes a real project** (a heart called "My heart")
    // on makecode.microbit.org, where anyone with its link can see it, so it only runs when asked for by name:
    //   node Microbit/tools/screenshots/make_screenshots.js saving-share
    // It writes share_1.png itself (the box before you share), and returns the crop for share_2.png (the link and QR code).
    name: "saving-share", out: ["images/saving/share_2.png"], byNameOnly: true,
    async run(mc) {
      const p = mc.page;
      await p.goto(MAKECODE, { waitUntil: "domcontentloaded", timeout: 120000 });
      await p.waitForSelector(".newprojectcard", { timeout: 120000 });
      await sleep(500);
      await p.click(".newprojectcard");
      await sleep(800);
      await p.keyboard.type("My heart");
      await p.keyboard.press("Enter");
      await p.waitForSelector(".blocklySvg", { timeout: 120000 });
      await sleep(1500);
      await p.keyboard.press("Escape");
      await sleep(800);
      await mc.toPython();
      await mc.setPython("basic.show_icon(IconNames.HEART)\n");
      await mc.toBlocks();
      const shareButton = p.locator(".shareproject").filter({ visible: true }).first();
      await shareButton.click();
      await sleep(2000);
      const publish = p.locator("[role=dialog] button").filter({ hasText: "Share Project" }).filter({ visible: true }).last();
      await annotate(p, [{ box: await shareButton.boundingBox(), text: "Share", side: "left" },
                         { box: await publish.boundingBox(), text: "Share Project", side: "below" }]);
      await sleep(300);
      await p.screenshot({ path: path.join(MICROBIT, "images/saving/share_1.png"), clip: { x: 0, y: 0, width: 1280, height: 600 } });
      await p.evaluate(() => document.querySelectorAll("body > div[style*='99998'], body > div[style*='99999']").forEach((d) => d.remove()));
      await publish.click();
      await p.waitForSelector("img.qrcode-image", { timeout: 60000 });
      await sleep(2000);
      const qr = await p.locator("button.project-qrcode").first().boundingBox();
      const link = await p.locator("input[aria-label='Your shareable project link']").boundingBox();
      await annotate(p, [{ box: link, text: "Your link", side: "above" },
                         { box: qr, text: "QR code: click it to make it big, then scan it", side: "below-left" }]);
      await sleep(300);
      return { x: 160, y: 243, width: 960, height: 320 };
    },
  },
  {
    // For saving.md: the take-your-code-home page (our own, opened from this repo, so nothing is published).
    // It writes take_home_1.png itself (the code pasted in), and returns the crop for take_home_2.png (its QR code).
    name: "saving-take-home", out: ["images/saving/take_home_2.png"],
    async run(mc) {
      const p = mc.page;
      await p.goto(TAKE_HOME, { waitUntil: "load" });
      await p.fill("#code", TAKE_HOME_CODE);
      await sleep(300);
      await annotate(p, [{ box: await p.locator("#code").boundingBox(), text: "Paste your code here", side: "inside" },
                         { box: await p.locator("#go").boundingBox(), text: "Make the QR code", side: "below" }]);
      await sleep(300);
      const go = await p.locator("#go").boundingBox();
      await p.screenshot({ path: path.join(MICROBIT, "images/saving/take_home_1.png"), clip: { x: 170, y: 0, width: 940, height: go.y + go.height + 60 } });
      await p.evaluate(() => document.querySelectorAll("body > div[style*='99998'], body > div[style*='99999']").forEach((d) => d.remove()));
      await p.click("#go");
      await sleep(1500);
      await p.evaluate(() => window.scrollTo(0, 0));
      await p.locator("#shown").scrollIntoViewIfNeeded();
      await sleep(500);
      const qr = await p.locator("#shown").boundingBox();
      return { x: 170, y: qr.y, width: 940, height: Math.min(qr.height, 800 - qr.y) };
    },
  },
  {
    // For saving.md: what the phone shows after scanning that QR code (the same program, packed into the link here).
    name: "saving-take-home-phone", out: ["images/saving/take_home_3.png"],
    async run(mc) {
      const p = mc.page;
      await p.goto(TAKE_HOME, { waitUntil: "load" });
      await p.fill("#code", TAKE_HOME_CODE);
      await p.click("#go");
      await sleep(800);
      const link = await p.textContent("#thelink");
      await p.setViewportSize({ width: 390, height: 844 });
      await p.goto(TAKE_HOME + link.slice(link.indexOf("#")), { waitUntil: "load" });
      await p.reload({ waitUntil: "load" }); // only the # changed, so open it afresh, at the top
      await sleep(800);
      await p.evaluate(() => window.scrollTo(0, 0));
      return { x: 0, y: 0, width: 390, height: 844 };
    },
  },
  {
    // Week 5: the Techno:bit tracker's Beat maker (a MakeCode-style grid), opened fresh with its first example, the
    // club's link (?fresh forgets anything a laptop kept, and opens the Beat maker).
    name: "btp5-techno", out: [BTP, "images/week_5/techno.png"],
    async run(mc) {
      const p = mc.page;
      await p.goto("https://mtg101.github.io/Techno-bit/tracker/?fresh", { waitUntil: "networkidle", timeout: 120000 });
      await sleep(2000);
      return { x: 0, y: 0, width: 1280, height: 800 };
    },
  },
  {
    // Week 5: two "on button A pressed" blocks, each with a melody: MakeCode greys out the second.
    name: "btp5-two-a", out: [BTP, "images/week_5/two_a.png"],
    async run(mc) {
      // One A block, then copied in Blocks (as a student would): typed in as Python, the second turns to grey <python code>.
      await mc.newProject("python");
      await mc.setPython(TWO_A.split("\n\n")[0] + "\n");
      await mc.toBlocks();
      const p = mc.page;
      const hat = p.locator(".blocklyBlockCanvas > g.blocklyDraggable").first();
      await hat.click({ button: "right", position: { x: 40, y: 20 } });
      await sleep(600);
      await p.getByText("Duplicate", { exact: true }).filter({ visible: true }).first().click();
      await sleep(800);
      const copy = p.locator(".blocklyBlockCanvas > g.blocklyDraggable").last();
      const box = await copy.boundingBox();
      await p.mouse.move(box.x + 40, box.y + 20);
      await p.mouse.down();
      await p.mouse.move(box.x + 40, box.y + 200, { steps: 10 });
      await p.mouse.move(box.x + 20, box.y + 330, { steps: 10 });
      await p.mouse.up();
      await sleep(1500);
      const r = await mc.blocksRect();
      // Click empty workspace, so the copy isn't left selected (a yellow outline).
      const ws = await p.locator(".blocklyMainBackground").boundingBox();
      await p.mouse.click(ws.x + ws.width - 60, ws.y + ws.height - 60);
      await sleep(800);
      return r;
    },
  },
  {
    // Week 5: A and B each play a melody in the background: pressing one stops the other's.
    name: "btp5-a-and-b", out: [BTP, "images/week_5/a_and_b.png"],
    async run(mc) {
      await mc.newProject("python");
      await mc.setPython(A_AND_B);
      await mc.toBlocks();
      return mc.blocksRect();
    },
  },
  {
    name: "btp3-roll-blocks", out: [BTP, "images/week_3/roll_blocks.png"],
    async run(mc) {
      await mc.newProject("python");
      await mc.setPython(pageCode("week_3.md", 2)); // Functions: roll, called on shake and on A
      await mc.toBlocks();
      return mc.blocksRect();
    },
  },
  // Weeks 5 and 6 in Blocks (for students struggling with Python): each program's blocks, from the Python on its page.
  ...[["btp5-blocks-flash", "week_5/blocks_flash.png", "tutorials/w5_blocks.md", 1, "neopixel", 1400],
    ["btp5-blocks-story", "week_5/blocks_story.png", "tutorials/w5_blocks.md", 2, undefined, 1500],
    ["btp6-blocks-beacon", "week_6/blocks_beacon.png", "tutorials/w6_blocks.md", 1],
    ["btp6-blocks-detector", "week_6/blocks_detector.png", "tutorials/w6_blocks.md", 3]].map(([name, out, file, n, ext, tall]) => ({
    name, out: [BTP, "images/" + out], view: tall && { width: 1280, height: tall }, // tall, so every block fits
    async run(mc) {
      await mc.newProject("python");
      if (ext) await mc.addExtension(ext);
      await mc.setPython(pageCode(file, n));
      await mc.toBlocks();
      return mc.blocksRect();
    },
  })),
  {
    name: "btp3-hello-blocks", out: [BTP, "images/week_3/hello_blocks.png"],
    async run(mc) {
      await mc.newProject("python");
      await mc.setPython(HELLO);
      await mc.toBlocks();
      return mc.blocksRect();
    },
  },
  {
    name: "btp3-flip", out: [BTP, "images/week_3/flip.gif"], gif: true, title: "Blocks to Python, and back",
    // As a laptop that's never picked Python shows it: the switch says Blocks | JavaScript, and Python is under the arrow.
    // Blocks, then Python from the arrow, back to Blocks, change the 6 to 20, then Python again.
    async setup(mc) {
      await mc.newProject("blocks");
      await mc.page.getByText("JavaScript", { exact: true }).filter({ visible: true }).first().click();
      await mc.page.waitForSelector(".monaco-editor .view-lines", { state: "attached", timeout: 60000 });
      await sleep(2000);
      await mc.setPython("input.onGesture(Gesture.Shake, function () {\n    basic.showNumber(randint(1, 6))\n})\n");
      await mc.toBlocks();
    },
    async run(mc) {
      await sleep(2000);
      await mc.openLanguageMenu();
      await sleep(1500);
      await mc.page.getByText("Python", { exact: true }).filter({ visible: true }).last().click();
      await mc.page.waitForSelector(".monaco-editor .view-lines", { state: "attached", timeout: 60000 });
      await sleep(3500);
      await mc.toBlocks();
      await sleep(2000);
      // A small change in Blocks: the 6 in pick random becomes 20, then back to Python to see it there too.
      const six = mc.page.locator(".blocklyBlockCanvas .blocklyNumberField").filter({ hasText: /^6$/ }).first();
      await six.click();
      await sleep(800);
      await mc.page.keyboard.press("Control+A");
      await mc.page.keyboard.type("20", { delay: 300 });
      await sleep(600);
      await mc.page.keyboard.press("Enter");
      await sleep(2000);
      await mc.toPython();
      await sleep(3500);
      return { x: 410, y: 0, width: 870, height: 300 };
    },
  },
  {
    name: "btp3-autocomplete", out: [BTP, "images/week_3/autocomplete.gif"], gif: true, title: "The popup list",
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
    // Indents, before students type: Enter after a line ending in : pushes the next line in, Backspace brings it out,
    // then Tab pushes a line in (now it's inside the def) and Shift + Tab brings it back. Each key shows in a caption.
    name: "btp3-indent", out: [BTP, "images/week_3/indent.gif"], gif: true, title: "Indents: Enter, Backspace and Tab",
    view: { width: 1600, height: 800 }, // wide, so the long last line doesn't scroll the indents out of sight
    async setup(mc) {
      await mc.newProject("python");
      await mc.focusCode();
    },
    async run(mc) {
      const p = mc.page, k = p.keyboard;
      const typeLine = async (t) => { await k.type(t, { delay: 55 }); await sleep(300); await k.press("Escape"); await sleep(600); };
      const key = (name, label) => pressShown(p, name, label, 632 + 720 - 230, 64 + 230 - 58);
      await sleep(800);
      await typeLine("def on_button_pressed_a():");
      await key("Enter", "Enter"); // the editor pushes the next line in
      await typeLine("basic.show_icon(IconNames.HEART");
      await k.press("End");
      await key("Enter", "Enter");
      await key("Backspace", "Backspace"); // back out, for the line after
      await typeLine("input.on_button_pressed(Button.A, on_button_pressed_a");
      await k.press("End");
      await k.press("Escape"); // no hint box over the end
      await p.mouse.move(5, 795);
      await sleep(1200);
      await k.press("Home");
      await key("Tab", "Tab", 1800); // pushed in: now it's inside the def
      await key("Shift+Tab", "Shift + Tab", 1800); // back out
      await sleep(1500);
      return { x: 632, y: 64, width: 720, height: 230 };
    },
  },
  {
    // The bug hunt's first example, above its list: bug 1 only (the colon), so it gives away just the one answer.
    // The squiggle, the mouse hovering over it (its message pops up), View Problem clicked (the message in a strip under the line), then the colon back.
    name: "btp3-squiggle-one", out: [BTP, "images/week_3/squiggle_one.gif"], gif: true, title: "Reading a squiggle",
    async setup(mc) {
      await mc.newProject("python");
      await mc.setPython(HELLO);
      await sleep(2500);
    },
    async run(mc) {
      const k = mc.page.keyboard;
      await mc.page.click(".monaco-editor .view-lines");
      await k.press("Control+Home"); await k.press("ArrowDown"); await k.press("ArrowDown"); await k.press("End");
      await mc.page.mouse.move(5, 795);
      await sleep(1500);
      await k.press("Backspace"); // the colon goes
      await sleep(3000); // the squiggle appears
      await hoverViewProblem(mc.page);
      await sleep(4500); // read the message
      await k.press("Escape");
      await k.press("End");
      await sleep(800);
      await k.type(":", { delay: 200 }); // put it back
      await sleep(3000); // the squiggle's gone
      const code = await mc.codeRect(0);
      return { x: code.x, y: code.y, width: Math.max(code.width + 16, 640), height: code.height + 130 };
    },
  },
  {
    // The bug hunt: the Hello program broken one way at a time, as the page lists them. Each time: the squiggle,
    // the mouse hovers over it and clicks View Problem (its message in a strip under the line), then Ctrl+Z undoes it.
    // Bug 7 (Button.B in A's line) gets no squiggle at all.
    name: "btp3-squiggle", out: [BTP, "images/week_3/squiggle.gif"], gif: true, title: "Seven bugs, one at a time", fps: 4, // a minute long: 4 frames a second (it mostly holds still), so the file's not too big
    async setup(mc) {
      await mc.newProject("python");
      await mc.setPython(HELLO);
      await sleep(2500);
    },
    async run(mc) {
      const p = mc.page, k = p.keyboard;
      const model = () => p.evaluate(() => monaco.editor.getModels().find((m) => m.uri.toString().endsWith("main.py")).getValue());
      const original = await model();
      const line = async (n) => { await k.press("Control+Home"); for (let i = 1; i < n; i++) await k.press("ArrowDown"); };
      const right = async (n) => { for (let i = 0; i < n; i++) await k.press("ArrowRight"); };
      const typeIn = async (t) => { await k.type(t, { delay: 150 }); await sleep(200); await k.press("Escape"); };
      const bug = async (breakIt, message = true) => {
        await breakIt();
        await p.mouse.move(5, 795);
        await sleep(2500); // the squiggle appears
        if (message) { await hoverViewProblem(p); await sleep(3500); await k.press("Escape"); await sleep(500); }
        for (let i = 0; i < 12 && (await model()) !== original; i++) { await k.press("Control+z"); await sleep(150); }
        await sleep(1500); // fixed
      };
      await p.click(".monaco-editor .view-lines");
      await sleep(1500);
      await bug(async () => { await line(3); await k.press("End"); await k.press("Backspace"); }); // 1. no colon
      await bug(async () => { await line(4); await k.press("End"); await k.press("Home"); await k.press("Shift+Home"); await k.press("Backspace"); }); // 2. no spaces
      await bug(async () => { await line(5); await k.press("Home"); await typeIn(" "); }); // 3. one space too many
      await bug(async () => { await line(5); await k.press("Home"); await right(24); for (let i = 0; i < 8; i++) await k.press("Shift+ArrowRight"); await typeIn("button.a"); }); // 4. button.a
      await bug(async () => { await line(1); await k.press("End"); await k.press("ArrowLeft"); await k.press("Backspace"); }); // 5. a missing "
      await bug(async () => { await line(8); await k.press("End"); await k.press("Home"); await right(14); await k.press("Delete"); }); // 6. show_strng
      await bug(async () => { await line(5); await k.press("Home"); await right(31); await k.press("Shift+ArrowRight"); await typeIn("B"); await sleep(2000); }, false); // 7. no squiggle
      const code = await mc.codeRect(0);
      return { x: code.x, y: code.y, width: Math.max(code.width + 16, 640), height: code.height + 130 };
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
  // The Home page: Week 5's Start here (a new project) and micro:bit to Pico's Week 2 (importing the starter).
  {
    name: "btp5-new-project", out: [BTP, "images/week_5/new_project.png"], editor: "python",
    async run(ed) {
      await ed.home();
      await annotate(ed.page, [{ box: await ed.rect(ed.page.getByText("New project", { exact: true }).first().locator("xpath=.."), 2), text: "New project", side: "right" }]);
      await sleep(500);
      return { x: 0, y: 320, width: 640, height: 250 };
    },
  },
  {
    name: "hack2-import", out: [HACK, "images/week_2/import.png"], editor: "python",
    async run(ed) {
      await ed.home();
      await annotate(ed.page, [{ box: await ed.rect(ed.page.getByRole("button", { name: "Import" }), 2), text: "Import", side: "right" }]);
      await sleep(500);
      return { x: 0, y: 320, width: 640, height: 250 };
    },
  },
  {
    name: "btp5-editor", out: [BTP, "images/week_5/editor.png"], editor: "python",
    async run(ed) {
      await ed.open();
      await ed.setCode(TALK);
      const p = ed.page;
      await annotate(p, [
        { box: await ed.rect(p.getByRole("link", { name: "Home" }).filter({ hasText: "Home" }).first(), 2), text: "Home: your projects", side: "right" },
        { box: await ed.rect(p.getByRole("tab", { name: "Reference" }), 2), text: "Reference", side: "right" },
        { box: await ed.rect(p.getByRole("tab", { name: "API" }), 2), text: "API", side: "right" },
        { box: await ed.rect(p.locator(".cm-content"), 0).then((b) => ({ ...b, width: 560, height: 120 })), text: "Your code", side: "right" },
        { box: grow(await p.frameLocator("iframe").first().locator("svg").first().boundingBox(), 4), text: "The simulator: press ▶", side: "below" },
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
    name: "btp5-dot-popup", out: [BTP, "images/week_5/dot_popup.gif"], gif: true, title: "The dot and its list", editor: "python",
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

// ---------- "What you'll make" in MicroPython: python.microbit.org's simulator ----------

function pySim(name, file, code, act, opts = {}) {
  const box = async (ed) => {
    const b = await ed.page.frameLocator("iframe").first().locator("svg").first().boundingBox();
    return grow(b, 6);
  };
  const prepare = async (ed) => {
    await ed.open();
    await ed.setCode(code);
    await ed.startSimulator();
    await sleep(2500);
  };
  if (opts.gif) {
    return { name, out: [opts.course || BTP, file], gif: true, editor: "python", setup: prepare, fps: opts.fps, hold: opts.hold, length: opts.length,
      async run(ed) { const b = await box(ed); if (act) await act(ed); else await sleep(opts.gif); return b; } };
  }
  return { name, out: [opts.course || BTP, file], editor: "python",
    async run(ed) { await prepare(ed); if (act) await act(ed); return opts.clip || box(ed); } };
}

const PY_SHOTS = [
  {
    name: "btp5-datalog", out: [BTP, "images/week_5/data_log_sim.png"], editor: "python",
    async run(ed) {
      await ed.page.setViewportSize({ width: 1280, height: 1500 });
      await ed.open();
      await ed.setCode(`from microbit import *
import log

log.set_labels("temperature", "light", timestamp=log.SECONDS)

while True:
    log.add({"temperature": temperature(), "light": display.read_light_level()})
    display.show(Image.YES)
    sleep(10000)
`);
      await ed.startSimulator();
      await sleep(43000); // 5 readings
      const rows = ed.page.getByText("rows logged").first();
      await rows.scrollIntoViewIfNeeded();
      await rows.locator("xpath=ancestor::*[.//button][1]").locator("button").last().click();
      await sleep(1500);
      const head = await ed.page.getByText("Data log", { exact: true }).first().boundingBox();
      const save = await ed.page.getByRole("button", { name: "Save log" }).first().boundingBox();
      return grow({ x: head.x - 4, y: head.y - 4, width: save.x + save.width - head.x + 4, height: save.y + save.height - head.y + 4 }, 8);
    },
  },
  pySim("btp6-beacon", "images/week_6/beacon.gif", finishedCode(6, "The beacon"), null, { gif: 4000, fps: 20, hold: 0, length: 3 }), // 20 a second: the waves change every 100 ms; exactly 3 beeps (one a second), no hold, so it loops smoothly
  // Python Hackers, Week 6's Start here: the safe. A, B, B, A opens it (a tick).
  pySim("hack6-safe", "images/week_6/safe.gif", fs.readFileSync(path.join(__dirname, "..", "..", HACK, "week_6.md"), "utf8")
    .match(/```python\n([\s\S]*?)```/)[1], async (ed) => {
    await sleep(1200); // a blank moment first, so the first A is in the picture
    for (const b of ["A", "B", "B", "A"]) {
      const btn = ed.page.frameLocator("iframe").first().locator(`[aria-label="Button ${b}"]`);
      await btn.focus();
      await ed.page.keyboard.down("Space"); await sleep(150); await ed.page.keyboard.up("Space");
      await sleep(900);
    }
    // It ends on the tick (held), before the screen clears.
  }, { gif: 6000, course: HACK, hold: 2 }),
  pySim("btp5-clocks", "images/week_5/clocks.gif", `from microbit import *

display.show(Image.ALL_CLOCKS, loop=True, delay=100)
`, null, { gif: 3000, fps: 10, hold: 0, length: 2.4 }), // 12 clocks, 100 ms each: exactly twice round, no hold, so it loops smoothly
  pySim("btp5-heart", "images/week_5/button_heart.png", `from microbit import *

while True:
    if button_a.was_pressed():
        display.show(Image.HEART)
    sleep(100)
`, async (ed) => {
    const a = ed.page.frameLocator("iframe").first().locator('[aria-label="Button A"]');
    await a.focus();
    await ed.page.keyboard.down("Space"); await sleep(200); await ed.page.keyboard.up("Space");
    await sleep(800);
  }),
  pySim("btp5-8ball", "images/week_5/8ball.png", EIGHT_BALL, async (ed) => {
    await ed.page.getByRole("button", { name: "Send gesture" }).click();
    await sleep(400);
  }),
  pySim("btp6-bars", "images/week_6/bars.png", `from microbit import *

def bars(rows):
    display.clear()
    for y in range(5 - rows, 5):
        for x in range(5):
            display.set_pixel(x, y, 9)

bars(3)
while True:
    sleep(1000)
`, () => sleep(800)),
  pySim("btp6-tests", "images/week_6/tests.png", `from microbit import *

NEAR = -46   # your "right next to it" number: shows 9
FAR = -100   # your "as far as you're allowed" number: shows 0

def level_for(strength):
    level = (strength - FAR) * 9 // (NEAR - FAR)
    return min(9, max(0, level))

assert level_for(FAR) == 0          # as far as you're allowed: 0
assert level_for(NEAR) == 9         # right next to it: 9
assert level_for(FAR - 50) == 0     # even further: never less than 0
assert level_for(NEAR + 10) == 9    # even closer: never more than 9
print("All tests passed")

while True:  # not in the tutorial: keeps the program running, so the serial still shows the message
    sleep(1000)
`, async (ed) => {
    await ed.page.getByRole("button", { name: "Show serial" }).click();
    await sleep(1500);
  }, { clip: { x: 920, y: 0, width: 360, height: 540 } }),
];

// ---------- "What you'll make": the finished programs, running in the simulator ----------

const SIM = {
  heart: `basic.show_icon(IconNames.HEART)
`,
  chat: `radio.set_group(1)
def on_button_pressed_a():
    radio.send_string("hi")
input.on_button_pressed(Button.A, on_button_pressed_a)
def on_received_string(receivedString):
    basic.show_string(receivedString)
radio.on_received_string(on_received_string)
`,
  morse: `radio.set_group(1)
def on_button_pressed_b():
    radio.send_number(2)
input.on_button_pressed(Button.B, on_button_pressed_b)
def on_received_number(receivedNumber):
    if receivedNumber == 2:
        basic.show_leds("""
            . . . . .
            . . . . .
            # # # # #
            . . . . .
            . . . . .
            """)
radio.on_received_number(on_received_number)
`,
  pet: `pet = "Biscuit"
food = 3
def on_button_pressed_a():
    global food
    food = food + 1
    basic.show_number(food)
input.on_button_pressed(Button.A, on_button_pressed_a)
`,
  rocket: `basic.show_leds("""
    . . # . .
    . # # # .
    . # # # .
    # # # # #
    # . # . #
    """)
`,
  loop: `for x in range(5):
    led.plot(x, 2)
    basic.pause(400)
`,
  stick: `def on_forever():
    basic.show_leds("""
        . . # . .
        . # # # .
        # . # . #
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        . . # . .
        # # # # #
        . . # . .
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        # . # . .
        . # # # #
        . . # . .
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        # . # . #
        . # # # .
        . . # . .
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        . . # . #
        # # # # .
        . . # . .
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        . . # . #
        . # # # .
        # . # . .
        . # . # .
        # . . . #
        """)
basic.forever(on_forever)
`,
  edge: `def on_forever():
    for x in range(5):
        led.plot(x, 0)
        basic.pause(80)
        led.unplot(x, 0)
    for y in range(5):
        led.plot(4, y)
        basic.pause(80)
        led.unplot(4, y)
    for x2 in range(4, -1, -1):
        led.plot(x2, 4)
        basic.pause(80)
        led.unplot(x2, 4)
    for y2 in range(4, -1, -1):
        led.plot(0, y2)
        basic.pause(80)
        led.unplot(0, y2)
basic.forever(on_forever)
`,
  rainbow: `strip = neopixel.create(DigitalPin.P1, 30, NeoPixelMode.RGB)
strip.set_brightness(40)
strip.show_rainbow(1, 360)
def on_forever():
    strip.rotate(1)
    strip.show()
    basic.pause(100)
basic.forever(on_forever)
`,
  list: `codebook = ["Yes", "No", "Run!"]
def on_forever():
    basic.show_string(codebook[1])
    basic.pause(500)
basic.forever(on_forever)
`,
  eight_ball: `answers = ["Yes", "No", "Maybe", "Ask again", "Definitely", "No way"]
def on_gesture_shake():
    basic.show_string(answers[randint(0, 5)])
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
`,
  debug: `def on_gesture_shake():
    roll = randint(0, 5)
    basic.show_number(roll)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
`,
};

// A MakeCode program, running in the simulator: then act(mc) (press a button...), and crop to the micro:bit(s).
// A program from a finished code page (made from the tested cases: see code_tests/finished.js), by its heading.
function finishedCode(week, heading) {
  const md = require("fs").readFileSync(require("path").join(__dirname, "..", "..", BTP, "tutorials", `w${week}_finished_code.md`), "utf8").replace(/\r/g, "");
  const at = md.indexOf(`### ${heading}`);
  if (at < 0) throw new Error(`no "${heading}" on Week ${week}'s finished code page`);
  const start = md.indexOf("```python\n", at) + "```python\n".length;
  return md.slice(start, md.indexOf("\n```", start)) + "\n";
}

const EDGE_LAP = 1.64; // seconds for the edge runner's light to go once round, in MakeCode's simulator

function simShot(name, file, code, act, opts = {}) {
  const prepare = async (mc) => {
    mc.withParts = !!opts.withParts;
    mc.oneBox = !!opts.gif; // a GIF is one crop of the video: all the boards in one box
    await mc.newProject("python");
    if (opts.extension) await mc.addExtension(opts.extension);
    await mc.setPython(code);
    await sleep(2500);
    await mc.startSim();
    if (opts.noParts) await mc.hideParts();
    if (opts.warmup) await opts.warmup(mc); // before the recording starts (a radio's second board only appears once it's used)
  };
  if (opts.gif) {
    return { name, out: [opts.course || BTP, file], gif: true, title: opts.title, setup: prepare, view: opts.view, fps: opts.fps, hold: opts.hold, length: opts.length,
      async run(mc) { const box = await mc.boardsRect(); if (act) await act(mc); else await sleep(opts.gif); return box; } };
  }
  return { name, out: [opts.course || BTP, file],
    async run(mc) { await prepare(mc); if (act) await act(mc); return mc.boardsRect(); } };
}

// Week 5: two tunes at once in blocks. First two "on button A pressed" blocks (MakeCode disables the second),
// then A and B, each playing its own tune in the background (a new one stops the one playing).
const TWO_A = `def on_button_pressed_a():
    music.play(music.string_playable("C D E F G A B C5 ", 120), music.PlaybackMode.UNTIL_DONE)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_a2():
    music.play(music.string_playable("C C G G A A G - ", 120), music.PlaybackMode.UNTIL_DONE)
input.on_button_pressed(Button.A, on_button_pressed_a2)
`;
const A_AND_B = `def on_button_pressed_a():
    music.play(music.string_playable("C D E F G A B C5 ", 120), music.PlaybackMode.IN_BACKGROUND)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    music.play(music.string_playable("C C G G A A G - ", 120), music.PlaybackMode.IN_BACKGROUND)
input.on_button_pressed(Button.B, on_button_pressed_b)
`;

const SIM_SHOTS = [
  simShot("btp1-heart", "images/week_1/heart.png", SIM.heart),
  simShot("btp1-chat", "images/week_1/chat.gif", SIM.chat, async (mc) => { await sleep(500); await mc.press("A", 0); await sleep(3000); },
    { gif: true, view: { width: 1280, height: 1000 }, warmup: async (mc) => { await mc.press("A", 0); await sleep(3500); } }),
  simShot("btp2-morse", "images/week_2/morse.png", SIM.morse, async (mc) => { await mc.press("B", 0); await sleep(800); }),
  simShot("btp3-pet", "images/week_3/pet.png", SIM.pet, async (mc) => { await mc.press("A"); await sleep(900); }),
  // Week 3's pet project: "meh", then A feeds it and B plays with it, until it's happy.
  simShot("btp3-pet-project", "images/week_3/pet_project.gif", finishedCode(3, "A pet to look after"), async (mc) => {
    // Twice each: the simulator's already been running a few seconds, so food and fun may have dropped to 2.
    await sleep(1200);
    for (const b of ["A", "A", "B", "B"]) { await mc.press(b, 0); await sleep(1100); }
    await sleep(1500);
  }, { gif: 7000 }),
  // Week 4's Copy me, starting from a known list (left, right) so the picture shows two arrows: copied with A, B, then a tick.
  // One clean round: restarted once the recording runs, so it starts from the top, and it ends on the tick (held),
  // before the next round's arrows.
  simShot("btp4-copy-me", "images/week_4/copy_me.gif",
    finishedCode(4, "Copy me").replace("sequence = [randint(0, 1)]", "sequence = [0, 1]").replace(/^show_sequence\(\)$/m, "basic.pause(800)\nshow_sequence()"), async (mc) => {
      await mc.page.locator(".simtoolbar .restart-button").filter({ visible: true }).first().click();
      await sleep(3200); await mc.press("A", 0); await sleep(700); await mc.press("B", 0); await sleep(350);
    }, { gif: true, hold: 2 }),
  simShot("btp3-rocket", "images/week_3/rocket.png", SIM.rocket, () => sleep(800)),
  simShot("btp4-loop", "images/week_4/loop.gif", SIM.loop, async (mc) => {
    await mc.page.locator(".simtoolbar .restart-button").filter({ visible: true }).first().click(); await sleep(3500);
  }, { gif: true }),
  // Race 1's program: A, then all seven pictures to the end, when the screen clears (each picture is held a
  // moment by show_icon itself, then the pause: about 7.5 seconds in all).
  simShot("btp4-races", "images/week_4/races.gif", RACE1, async (mc) => { await sleep(600); await mc.press("A"); await sleep(8500); }, { gif: true, hold: 1 }),
  simShot("btp4-stick", "images/week_4/stick_person.gif", SIM.stick, () => sleep(3000), { gif: 2400 }),
  // Round and round, no hold: exactly EDGE_ROUNDS laps (one lap measured from the recording), so it loops smoothly.
  simShot("btp4-edge", "images/week_4/edge_runner.gif", SIM.edge, () => sleep(6000), { gif: true, hold: 0, fps: 12.5, length: EDGE_LAP * 3 }),
  // Week 2's fruit piano, the page's three notes: touching pin 1, then pin 2, then the logo (each lights up orange
  // while it's touched). The headphones MakeCode draws for the sound are hidden (noParts): they look like wiring.
  simShot("btp2-piano", "images/week_2/fruit_piano_sim.gif", `def on_pin_pressed_p1():
    music.play_tone(262, music.beat(BeatFraction.WHOLE))
input.on_pin_pressed(TouchPin.P1, on_pin_pressed_p1)
def on_pin_pressed_p2():
    music.play_tone(330, music.beat(BeatFraction.WHOLE))
input.on_pin_pressed(TouchPin.P2, on_pin_pressed_p2)
def on_logo_pressed():
    music.play_tone(392, music.beat(BeatFraction.WHOLE))
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)
`, async (mc) => {
    await sleep(600);
    for (const pin of [1, 2, "logo"]) {
      if (pin === "logo") await mc.press("logo", 0, 700);
      else {
        const t = mc.simFrames()[0].locator(".sim-pin-touch").nth(pin);
        await t.dispatchEvent("pointerdown"); await sleep(700); await t.dispatchEvent("pointerup");
      }
      await sleep(600);
    }
  }, { gif: true, noParts: true, hold: 0.5 }),
  // Week 2's remote alarm: the magnet comes close to the top board's door sensor (pin 2 held: a tick), then the
  // door opens (let go: a cross), and the other board shows the skull and flashes its light strip red. Both boards
  // run the one program, so both have a strip: the top one is the sensor, the bottom one the alarm.
  // No siren: a GIF is silent, and music makes MakeCode draw headphones, which look like wiring.
  simShot("btp2-alarm", "images/week_2/remote_alarm.gif", `radio.set_group(1)
strip = neopixel.create(DigitalPin.P1, 30, NeoPixelMode.RGB)
strip.set_brightness(40)
def on_pin_pressed_p2():
    basic.show_icon(IconNames.YES)
input.on_pin_pressed(TouchPin.P2, on_pin_pressed_p2)
def on_pin_released_p2():
    basic.show_icon(IconNames.NO)
    radio.send_string("ALARM")
input.on_pin_released(TouchPin.P2, on_pin_released_p2)
def on_received_string(receivedString):
    basic.show_icon(IconNames.SKULL)
    for index in range(4):
        strip.show_color(neopixel.colors(NeoPixelColors.RED))
        basic.pause(250)
        strip.clear()
        strip.show()
        basic.pause(250)
    basic.clear_screen()
radio.on_received_string(on_received_string)
`, async (mc) => {
    const t = mc.simFrames()[0].locator(".sim-pin-touch").nth(2);
    await sleep(500); await t.dispatchEvent("pointerdown"); await sleep(1800); await t.dispatchEvent("pointerup"); await sleep(4000);
  }, { gif: true, title: "A remote alarm", extension: "neopixel", withParts: true, view: { width: 1280, height: 1400 }, warmup: async (mc) => {
    const t = mc.simFrames()[0].locator(".sim-pin-touch").nth(2);
    await t.dispatchEvent("pointerdown"); await sleep(300); await t.dispatchEvent("pointerup"); await sleep(6000);
  } }),
  // Week 3's Guess the Python 3: the light-level dial appears on the simulator once the code uses light level.
  simShot("btp3-light", "images/week_3/light_level.png", `def on_button_pressed_a():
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
`, async (mc) => { await mc.press("A"); await sleep(1200); }),
  {
    name: "btp4-8ball-blocks", out: [BTP, "images/week_4/8ball_blocks.png"],
    async run(mc) {
      await mc.newProject("python");
      await mc.setPython(SIM.eight_ball);
      await mc.toBlocks();
      return mc.blocksRect();
    },
  },
  {
    name: "btp4-replace", out: [BTP, "images/week_4/find_replace.png"],
    async run(mc) {
      await mc.newProject("python");
      await mc.setPython(RACE1); // the page's own program: seven 500s, so the box says 1 of 7
      await mc.page.keyboard.press("Control+Home");
      await mc.page.keyboard.press("Control+H");
      await sleep(1000);
      await mc.page.keyboard.type("500", { delay: 80 });
      await mc.page.keyboard.press("Tab");
      await mc.page.keyboard.type("250", { delay: 80 });
      await sleep(1500);
      return mc.codeRect(12, 700);
    },
  },
  {
    name: "btp4-replace-gate", out: [BTP, "images/week_4/find_replace_gate.png"],
    async run(mc) {
      await mc.newProject("python");
      await mc.setPython("# Our codebook\n#\n#\n" + pageCode("tutorials/w4_codebook.md")); // the page's own codebook, pushed down clear of the find box: three gates, so the box says 1 of 3
      await mc.page.keyboard.press("Control+Home");
      await mc.page.keyboard.press("Control+H");
      await sleep(1000);
      await mc.page.keyboard.type("gate", { delay: 80 });
      await mc.page.keyboard.press("Tab");
      await mc.page.keyboard.type("library", { delay: 80 });
      await sleep(1500);
      return mc.codeRect(8, 1010);
    },
  },
  {
    name: "btp4-debugger", out: [BTP, "images/week_4/debugger.png"],
    async run(mc) {
      const p = mc.page;
      await p.setViewportSize({ width: 1500, height: 800 }); // wide enough for the whole of line 4
      await mc.newProject("python");
      await mc.setPython(SIM.debug);
      await sleep(2500);
      await p.locator(".simtoolbar .debug-button").filter({ visible: true }).first().click();
      await sleep(5000);
      // A breakpoint on the show_number line: click just left of its line number.
      const line = p.locator(".monaco-editor .line-numbers").filter({ hasText: /^3$/ }).first();
      const b = await line.boundingBox();
      await p.mouse.click(b.x - 6, b.y + b.height / 2);
      await sleep(1500);
      // Restart with the debugger's green arrows, as the page says (the simulator's own restart is greyed out
      // in debug mode), so the code runs again with the red dot in place; then shake.
      await p.addStyleTag({ content: "#computertogglesim { visibility: hidden !important; }" });
      await p.locator("i.icon.refresh.green").filter({ visible: true }).first().click();
      await sleep(5000);
      await mc.shake();
      await sleep(4000);
      return { x: 0, y: 64, width: 1500, height: 520 };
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

// Several boxes (two simulated micro:bits), each shot on its own, then put side by side with a gap.
async function sideBySide(page, clips, file) {
  const parts = [];
  for (const [i, clip] of clips.entries()) {
    parts.push(path.join(__dirname, `_part${i}.png`));
    if (clip.screenshot) await clip.screenshot({ path: parts[i] });
    else await page.screenshot({ path: parts[i], clip });
  }
  const inputs = parts.flatMap((f) => ["-i", f]);
  // A white edge round each board (16 = 8 px at 2x), and a gap between them.
  // Every piece as tall as the tallest (a board can come out a pixel or two short).
  const h = Math.max(...parts.map((f) => Number(execFileSync("ffprobe", ["-v", "error", "-show_entries", "stream=height", "-of", "csv=p=0", f]).toString().trim())));
  const padded = parts.map((_, i) => `[${i}]pad=iw+32:${h + 32}:16:16:color=white,pad=iw+${i < parts.length - 1 ? 60 : 0}:ih:0:0:color=white[p${i}]`).join(";");
  const stack = parts.map((_, i) => `[p${i}]`).join("") + `hstack=inputs=${parts.length}`;
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", ...inputs, "-filter_complex", `${padded};${stack}`, file]);
  for (const f of parts) fs.rmSync(f, { force: true });
}

async function png(browser, shot, file) {
  const ctx = await browser.newContext({ viewport: shot.view || VIEW, deviceScaleFactor: 2, permissions: ["clipboard-read", "clipboard-write"] });
  const page = await ctx.newPage();
  try {
    const clip = await shot.run(shot.editor === "python" ? new PythonEditor(page) : new MakeCode(page));
    if (Array.isArray(clip)) await sideBySide(page, clip, file);
    else await page.screenshot({ path: file, clip });
  } catch (e) {
    await page.screenshot({ path: path.join(__dirname, "_failed.png") }).catch(() => {});
    throw e;
  } finally { await ctx.close(); }
}

// The titles' font: Segoe UI bold, on Windows (the GIFs are made on Kuro's PC).
const TITLE_FONT = "C:/Windows/Fonts/segoeuib.ttf";

async function gif(browser, shot, file) {
  const videoDir = path.join(__dirname, "_video");
  fs.rmSync(videoDir, { recursive: true, force: true });
  const ctx = await browser.newContext({
    viewport: shot.view || VIEW, deviceScaleFactor: 1, permissions: ["clipboard-read", "clipboard-write"],
    recordVideo: { dir: videoDir, size: shot.view || VIEW },
  });
  const page = await ctx.newPage();
  const t0 = Date.now();
  let clip, start;
  try {
    const mc = shot.editor === "python" ? new PythonEditor(page) : new MakeCode(page);
    await shot.setup(mc);
    start = (Date.now() - t0) / 1000;
    clip = await shot.run(mc);
  } catch (e) {
    await page.screenshot({ path: path.join(__dirname, "_failed.png") }).catch(() => {});
    throw e;
  } finally { await ctx.close(); }
  const video = await page.video().path();
  const c = `${Math.round(clip.width)}:${Math.round(clip.height)}:${Math.round(clip.x)}:${Math.round(clip.y)}`;
  // A title first (shot.title), for animations that don't loop smoothly: the first frame, faded, with the title on it for
  // a moment, so someone who looks up mid-way knows when it starts again.
  let title = "";
  if (shot.title) {
    const textFile = path.join(videoDir, "title.txt");
    fs.writeFileSync(textFile, shot.title);
    const w = clip.width * (shot.scale || 1);
    const size = Math.min(40, Math.floor(w / (shot.title.length * 0.55)));
    const esc = (f) => f.replace(/\\/g, "/").replace(/:/g, "\\:");
    const on = "enable='lt(t,1.6)'";
    title = `tpad=start_mode=clone:start_duration=1.6,drawbox=x=0:y=0:w=iw:h=ih:color=white@0.9:t=fill:${on},` +
      `drawtext=fontfile='${esc(TITLE_FONT)}':textfile='${esc(textFile)}':fontsize=${size}:fontcolor=0x3454d1:x=(w-text_w)/2:y=(h-text_h)/2:${on},`;
  }
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-ss", String(start), ...(shot.length ? ["-t", String(shot.length)] : []), "-i", video, "-vf",
    `crop=${c},${shot.scale ? `scale=iw*${shot.scale}:-1:flags=lanczos,` : ""}fps=${shot.fps || 6},${title}tpad=stop_mode=clone:stop_duration=${shot.hold ?? 1.5},split[a][b];[a]palettegen=max_colors=64:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle`,
    "-loop", "0", file]);
  fs.rmSync(videoDir, { recursive: true, force: true });
}

(async () => {
  const wanted = process.argv.slice(2);
  // A shot marked byNameOnly (one that publishes something) only runs when its name is given.
  const shots = [...SHOTS, ...SIM_SHOTS, ...PY_SHOTS].filter((s) =>
    wanted.length ? wanted.some((w) => s.name.startsWith(w)) && (!s.byNameOnly || wanted.includes(s.name)) : !s.byNameOnly);
  if (!shots.length) { console.log("Nothing matches. Names:\n" + [...SHOTS, ...SIM_SHOTS, ...PY_SHOTS].map((s) => "  " + s.name).join("\n")); return; }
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
