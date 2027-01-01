// Drives the two real editors in a hidden browser: MakeCode (Weeks 3 and 4's Python)
// and python.microbit.org (Weeks 5 and 6's MicroPython, and all of micro:bit to Pico).
const { chromium } = require("playwright-core");

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const VIEW = { width: 1280, height: 800 };

async function launch() {
  // On GitHub, the runner's own Chrome (CHROME_PATH); at home, Edge or Chrome.
  if (process.env.CHROME_PATH) return chromium.launch({ executablePath: process.env.CHROME_PATH, headless: true });
  for (const channel of ["msedge", "chrome", undefined]) {
    try { return await chromium.launch({ channel, headless: true }); } catch (e) { /* try the next */ }
  }
  throw new Error("No Edge, Chrome or Playwright Chromium found");
}

async function newPage(browser) {
  const ctx = await browser.newContext({ viewport: VIEW, permissions: ["clipboard-read", "clipboard-write"] });
  const page = await ctx.newPage();
  // python.microbit.org's simulator sends what the program prints to the page: keep it.
  await page.addInitScript(() => {
    window.__serial = "";
    window.addEventListener("message", (e) => {
      const d = e.data;
      if (d && d.kind === "serial_output" && typeof d.data === "string") window.__serial += d.data;
    });
  });
  return page;
}

// ---------- MakeCode ----------

// Waits until check() gives the same answer for steadyMs, checking every 100 ms: at least minMs, at most maxMs
// (the old fixed wait, so a slow editor is never cut short).
async function settle(check, { minMs = 0, steadyMs = 500, maxMs = 3000 } = {}) {
  const t0 = Date.now();
  let last = await check(), since = Date.now();
  while (Date.now() - t0 < maxMs) {
    await sleep(100);
    const now = await check();
    if (now !== last) { last = now; since = Date.now(); }
    else if (Date.now() - t0 >= minMs && Date.now() - since >= steadyMs) break;
  }
  return last;
}

class MakeCode {
  constructor(page) { this.page = page; this.opened = false; this.extended = false; }

  // A clean editor for the next case. Loading MakeCode takes about 9 seconds, so it's done once per page and
  // reused (each case replaces all the code): again only when a case needs an extension, or after one had one.
  async ready(extension) {
    if (!this.opened || extension || this.extended) {
      await this.newProject();
      this.opened = true;
      this.extended = false;
    }
    if (extension) { await this.addExtension(extension); this.extended = true; }
  }

  // A New Project, switched to Python (from the switch's arrow, as on a laptop that's never used it).
  async newProject() {
    const p = this.page;
    await p.goto("https://makecode.microbit.org/", { waitUntil: "domcontentloaded", timeout: 120000 });
    await p.waitForSelector(".newprojectcard", { timeout: 120000 });
    await sleep(500);
    await p.click(".newprojectcard");
    await sleep(800);
    await p.keyboard.press("Enter"); // the name box: keep "Untitled"
    await p.waitForSelector(".blocklySvg", { timeout: 120000 });
    await sleep(1500);
    await p.keyboard.press("Escape"); // the "take a tour" box
    await sleep(800);
    await p.locator("i.icon.chevron.down").filter({ visible: true }).first().click();
    await sleep(700);
    await p.getByText("Python", { exact: true }).filter({ visible: true }).last().click();
    await p.waitForSelector(".monaco-editor .view-lines", { state: "attached", timeout: 60000 });
    await sleep(2000);
    // Counts MakeCode's checks of main.py: each one ends by setting its squiggles, about 0.7 s after typing stops.
    await p.evaluate(() => {
      window.__checks = 0;
      monaco.editor.onDidChangeMarkers((uris) => { if (uris.some((u) => String(u).endsWith("main.py"))) window.__checks++; });
    });
  }

  // Waits for MakeCode to check the code: its squiggles arrive, then half a second more in case a second check
  // follows. At most 3.5 seconds, the old fixed wait (when nothing changes, it may not say so).
  async checked(before) {
    const p = this.page, t0 = Date.now();
    while (Date.now() - t0 < 3500) {
      await sleep(100);
      if (await p.evaluate(() => window.__checks || 0) !== before) {
        await settle(() => p.evaluate(() => window.__checks), { steadyMs: 500, maxMs: Math.max(0, 3500 - (Date.now() - t0)) });
        return;
      }
    }
  }

  // Replaces the whole program. Typed in as one piece (not pasted: the cases run side by side,
  // and a browser has one clipboard), then read back to check it arrived as it was.
  async setCode(code) {
    const p = this.page;
    // Forced: after a long program the editor can be scrolled to one empty line, with nothing to click on
    // (Week 3's pet, December 2026). The code's read back below, so a click in the wrong spot still shows.
    await this.stopSimulator();
    await p.click(".monaco-editor .view-lines", { force: true });
    await p.keyboard.press("Control+A");
    await p.keyboard.press("Delete");
    let before = await p.evaluate(() => window.__checks || 0);
    await p.keyboard.insertText(code);
    await this.checked(before); // MakeCode checks the code a moment after typing stops
    const got = await this.code();
    if (got.replace(/\r/g, "").trimEnd() !== code.trimEnd()) {
      // The editor tidied it as it went in (an indent, a bracket): put it in whole, as the code is the point.
      before = await p.evaluate(() => window.__checks || 0);
      await p.evaluate((t) => monaco.editor.getModels().find((m) => m.uri.toString().endsWith("main.py")).setValue(t), code);
      await this.checked(before);
    }
  }

  // The red squiggles: "line: message" for each.
  async errors() {
    return this.page.evaluate(() => monaco.editor.getModelMarkers({})
      .filter((m) => m.severity >= 8).map((m) => `${m.startLineNumber}: ${m.message}`));
  }

  async code() {
    return this.page.evaluate(() => monaco.editor.getModels().find((m) => m.uri.toString().endsWith("main.py")).getValue());
  }

  // Runs it in the simulator, does each action, and returns the lines it wrote to serial (Show data).
  async run(actions = [], wait = 2500) {
    const p = this.page;
    // A healthy simulator is ready in seconds; a stuck one ("Starting the simulator") never is, and
    // a fresh page fixes it. So give up after 30 seconds and let the test try again on a new page.
    await p.locator(".simtoolbar .play-button").filter({ visible: true }).first().click({ timeout: 30000 });
    await sleep(3000);
    // The simulator doesn't feel the first SHAKE after it starts (December 2026): shake it once first.
    if (actions.includes("shake")) {
      await p.frames().find((f) => f.url().includes("---simulator")).locator(".sim-shake").first().click({ force: true });
      await sleep(1500);
    }
    for (const a of actions) {
      if (typeof a === "number") { await sleep(a); continue; }
      const sim = p.frames().find((f) => f.url().includes("---simulator"));
      if (a === "shake") await sim.locator(".sim-shake").first().click({ force: true });
      else {
        // By name, not by place: a program that uses the logo gets a "logo touch" button first (December 2026).
        const b = sim.locator(`g[aria-label="${{ A: "A", B: "B", AB: "A+B" }[a]}"] .sim-button-outer`).first();
        await b.dispatchEvent("pointerdown");
        await sleep(150);
        await b.dispatchEvent("pointerup");
      }
      await sleep(1200);
    }
    await sleep(wait);
    const show = p.getByText("Show data", { exact: false }).filter({ visible: true });
    if (!(await show.count())) return [];
    await show.first().click();
    await sleep(1500);
    const lines = await p.evaluate(() => [...document.querySelectorAll("#serialConsole > div")].map((d) => d.innerText.trim()));
    await p.getByText("Go back", { exact: true }).first().click();
    await sleep(800);
    return lines;
  }

  // Leaves the simulator stopped before new code goes in, so a page can be reused for the next case. MakeCode
  // starts it by itself after a run and after flipping to Blocks (about 3 s to start), and new code arriving while
  // it's starting leaves it stuck on "Starting the simulator".
  async stopSimulator() {
    const p = this.page;
    const button = p.locator(".simtoolbar .play-button").filter({ visible: true }).first();
    const title = () => button.getAttribute("title", { timeout: 2000 }).catch(() => "");
    const t0 = Date.now();
    while (Date.now() - t0 < 10000 && (await title()).startsWith("Starting")) await sleep(200);
    if ((await title()).startsWith("Stop")) {
      await button.click({ timeout: 5000 }).catch(() => {});
      const t1 = Date.now();
      while (Date.now() - t1 < 5000 && !(await title()).startsWith("Start the")) await sleep(200);
    }
  }

  // An extension, the way a student adds one: Extensions, search, pick it. A name ("neopixel"), or
  // { search, title } for one that isn't in MakeCode's list: its GitHub address, and the card to pick.
  async addExtension(name) {
    const p = this.page;
    const { search: query, title: card } = typeof name === "string" ? { search: name, title: name } : name;
    await p.getByText("Extensions", { exact: true }).filter({ visible: true }).first().click({ force: true });
    const search = p.locator("input[placeholder*='Search']").filter({ visible: true }).last();
    await search.waitFor({ timeout: 60000 });
    await search.fill(query);
    await search.press("Enter");
    await sleep(4000);
    const title = p.getByText(card, { exact: true }).filter({ visible: true }).first();
    const box = await title.boundingBox();
    await p.mouse.click(box.x + box.width / 2, box.y + box.height / 2);
    await sleep(6000);
  }

  // Flips to Blocks: does any of it come out as a grey "<python code>" block? Then back to Python.
  // A page that has run many programs now and then greys code MakeCode can turn into blocks, and goes on doing it,
  // and on GitHub's slow machines it can look clean before the grey block's drawn (December 2026): so when the
  // answer isn't the one expected (expectGrey), it's checked again in a brand new project (code: the program).
  async flip(code, expectGrey = false) {
    let grey = await this.toBlocksGrey();
    await this.toPython();
    if (grey !== expectGrey && code) {
      await this.newProject();
      await this.setCode(code);
      await sleep(2000);
      grey = await this.toBlocksGrey();
      await this.toPython();
    }
    return { grey, code: await this.code() };
  }

  async toBlocksGrey() {
    const p = this.page;
    await p.getByText("Blocks", { exact: true }).filter({ visible: true }).first().click();
    await p.waitForSelector(".blocklyBlockCanvas", { state: "attached", timeout: 60000 });
    // The blocks are drawn about 0.6 s later (much later on a slow machine): wait until the canvas on show has
    // something in it (at most 10 s), then until it stops changing (at least 1 s, at most 4 s).
    const shown = () => p.evaluate(() => [...document.querySelectorAll(".blocklyBlockCanvas")]
      .filter((c) => { const r = c.closest("svg").getBoundingClientRect(); return r.width > 0 && r.height > 0; })
      .map((c) => c.textContent.length).join("/"));
    for (let t = 0; t < 40 && !/[1-9]/.test(await shown()); t++) await sleep(250);
    await settle(shown, { minMs: 1000, steadyMs: 700, maxMs: 4000 });
    // Only the canvas on show: MakeCode keeps hidden ones, which can still hold an earlier program's blocks.
    return p.evaluate(() => [...document.querySelectorAll(".blocklyBlockCanvas")]
      .filter((c) => { const r = c.closest("svg").getBoundingClientRect(); return r.width > 0 && r.height > 0; })
      .some((c) => c.textContent.replace(/\s+/g, " ").includes("<python code>"))); // Blockly draws its spaces as non-breaking ones
  }

  async toPython() {
    const p = this.page;
    await p.getByText("Python", { exact: true }).filter({ visible: true }).first().click();
    await p.waitForSelector(".monaco-editor .view-lines", { state: "attached", timeout: 60000 });
    // The Python's there straight away: wait until it stops changing (at most 2.5 s).
    await settle(() => this.code().catch(() => ""), { minMs: 300, steadyMs: 400, maxMs: 2500 });
  }
}

// ---------- python.microbit.org ----------

class PythonEditor {
  // modules: files to add to the project as it opens (micro:bit to Pico's drivers), each starting with
  // "# microbit-module:", so the editor adds them beside main.py.
  constructor(page, modules = []) { this.page = page; this.opened = false; this.modules = modules; }

  async open() {
    const p = this.page;
    await p.goto("https://python.microbit.org/", { waitUntil: "domcontentloaded", timeout: 120000 });
    // The cookie box: keep only the cookies the site needs, in a profile thrown away afterwards.
    await p.getByRole("button", { name: "Manage cookies" }).click({ timeout: 90000 });
    await sleep(800);
    await p.getByRole("button", { name: "Save settings" }).click();
    await p.getByRole("button", { name: "Start coding" }).click({ timeout: 20000 }).catch(() => {});
    // Since December 2026 the editor opens on a Home page (My projects, Ideas), with a "What's new" box the
    // first time: close the box, then start a new project (it asks for a name: keep "Untitled project") to reach the code.
    await p.getByRole("button", { name: "Get started" }).click({ timeout: 20000 }).catch(() => {});
    if (!(await p.locator(".cm-content").count())) {
      await p.getByText("New project", { exact: true }).first().click({ timeout: 30000 }).catch(() => {});
      await p.getByRole("button", { name: "Create" }).click({ timeout: 20000 }).catch(() => {}); // "Name your project"
      await p.getByRole("button", { name: "Start coding" }).click({ timeout: 20000 }).catch(() => {}); // the welcome box
    }
    await p.waitForSelector(".cm-content", { timeout: 60000 });
    await sleep(1500);
    if (this.modules.length) {
      // Since December 2026: the Files tab on the left, then "Add files…" (there's no Open... under the code).
      const expand = p.getByRole("button", { name: "Expand sidebar" });
      if (await expand.count()) { await expand.click(); await sleep(800); }
      await p.getByRole("tab", { name: "Files" }).click({ timeout: 20000 });
      const chooser = p.waitForEvent("filechooser", { timeout: 20000 });
      await p.getByRole("button", { name: "Add files…" }).click();
      await (await chooser).setFiles(this.modules);
      await p.getByRole("button", { name: "Confirm" }).click({ timeout: 10000 }).catch(() => {});
      await sleep(1500);
      await p.getByRole("button", { name: "Collapse sidebar" }).click().catch(() => {});
      await sleep(800);
      // Opening the sidebar folds the simulator away: bring it back.
      const sim = p.getByRole("button", { name: "Expand simulator" });
      if (await sim.count()) { await sim.click(); await sleep(1500); }
    }
    this.opened = true;
  }

  async setCode(code) {
    const p = this.page;
    if (!this.opened) await this.open();
    await p.click(".cm-content");
    await p.keyboard.press("Control+A");
    await p.keyboard.press("Delete");
    await p.keyboard.insertText(code);
    await sleep(2500); // the editor checks the code a moment after typing stops
    const got = await this.code();
    if (got.trimEnd() !== code.trimEnd()) throw new Error(`the code didn't go in as it was: ${JSON.stringify(got.slice(0, 200))}`);
  }

  async code() {
    return this.page.evaluate(() => [...document.querySelectorAll(".cm-content .cm-line")].map((l) => l.textContent).join("\n"));
  }

  // The editor's own red underlines (it checks the code as you type).
  async errors() {
    return this.page.evaluate(() => [...document.querySelectorAll(".cm-lintRange-error")].map((e) => e.textContent));
  }

  // Runs it in the simulator, does each action ("A", "B", "shake", "radio:beep", or a wait in ms),
  // and returns everything it printed (errors too).
  async run(actions = [], wait = 2500) {
    const p = this.page;
    const stop = p.getByRole("button", { name: "Stop simulator" });
    if (await stop.isEnabled().catch(() => false)) { await stop.click().catch(() => {}); await sleep(800); }
    await p.evaluate(() => { window.__serial = ""; });
    const play = p.frameLocator("iframe").first().getByRole("button", { name: "Start simulator" });
    await play.waitFor({ timeout: 20000 });
    await play.evaluate((el) => el.click());
    await sleep(2500);
    for (const a of actions) {
      if (typeof a === "number") { await sleep(a); continue; }
      if (a === "shake") await p.getByRole("button", { name: "Send gesture" }).click();
      else if (a.startsWith("radio:")) {
        // The simulator's Radio panel sends a message, like another micro:bit's radio.send would.
        const expand = p.getByRole("button", { name: "Expand Radio module" });
        if (await expand.count()) { await expand.click(); await sleep(800); }
        await p.locator("input[type=text]").filter({ visible: true }).last().fill(a.slice(6));
        await p.getByRole("button", { name: "Send message" }).click();
      } else await p.getByRole("button", { name: `Press button ${a}` }).click();
      await sleep(1500);
    }
    await sleep(wait);
    return p.evaluate(() => window.__serial);
  }
}

module.exports = { launch, newPage, MakeCode, PythonEditor, sleep };
