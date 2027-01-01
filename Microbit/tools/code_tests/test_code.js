// Tests every piece of Python on micro:bits: Blocks to Python's and micro:bit to Pico's pages, in the real
// editors (MakeCode and python.microbit.org), in a hidden browser. The cases are in cases.js (Blocks to
// Python) and hackers_cases.js (micro:bit to Pico, run with its drivers added to the project).
//
//   node test_code.js              every case that changed since it last passed here (see below)
//   node test_code.js "Week 4"     the same, only for cases whose name contains "Week 4"
//   node test_code.js --all        every case, even the ones that passed before
//
// On this PC, a case that passed is remembered (in _passed.json, which git ignores), with its code and checks.
// Next time, it's skipped unless its code, its checks or the test tools changed. On GitHub (CI) every case
// always runs: the editors are other people's websites, and can change without us changing anything.
//
// Ends with OK, or FAILED and what went wrong. See TESTS.md.
const path = require("path");
const { codeBlocks } = require("./pages.js");
const { launch, newPage, MakeCode, PythonEditor, sleep } = require("./editors.js");
const SUITES = [require("./cases.js"), require("./hackers_cases.js")];
const { PATHS: DRIVERS } = require("./make_starter.js");
const fs = require("fs");
const { build, isFinishedPage } = require("./make_finished_code.js");
const crypto = require("crypto");

// ---- Remembering what passed (local runs only) ----
const PASSED = path.join(__dirname, "_passed.json");
const hash = (text) => crypto.createHash("sha256").update(text).digest("hex").slice(0, 16);
// The test tools themselves: change any of them and everything runs again.
// micro:bit to Pico's drivers too: they're part of every Hackers program.
const TOOLS = hash([...["test_code.js", "editors.js"].map((f) => path.join(__dirname, f)), ...DRIVERS]
  .map((f) => fs.readFileSync(f, "utf8")).join("\n"));
// One case: its code and everything it checks (functions included, as their text).
const fingerprint = (c, code) => hash(TOOLS + JSON.stringify({ ...c, blocks: undefined, code }, (k, v) => (typeof v === "function" ? v.toString() : v instanceof RegExp ? v.toString() : v)));

const courseDir = (suite) => path.resolve(__dirname, "..", "..", suite.course);

// ---- What the lights would show, written to serial instead, so the test can read it ----

// Swaps name( for before, and puts after at its closing bracket: show_number(x + 1) -> serial.write_line(str(x + 1)).
function swapCall(code, name, before, after) {
  let out = "", i = 0;
  for (;;) {
    const at = code.indexOf(name + "(", i);
    if (at < 0) return out + code.slice(i);
    out += code.slice(i, at) + before;
    let depth = 0, j = at + name.length;
    for (; j < code.length; j++) {
      if (code[j] === "(") depth++;
      else if (code[j] === ")" && --depth === 0) break;
    }
    out += code.slice(at + name.length + 1, j) + after;
    i = j + 1;
  }
}

function makecodeToSerial(code) {
  code = code.replace(/basic\.show_icon\(IconNames\.(\w+)\)/g, 'serial.write_line("$1")');
  code = swapCall(code, "basic.show_number", "serial.write_line(str(", "))");
  return swapCall(code, "basic.show_string", "serial.write_line(str(", "))");
}

function micropythonToSerial(code) {
  code = code.replace(/display\.show\(Image\.(\w+)\)/g, 'print("Image.$1")');
  code = swapCall(code, "display.scroll", "print(", ")");
  code = swapCall(code, "display.show", "print(", ")");
  return swapCall(code, "speech.say", 'print("say:", ', ")");
}

// What the program printed, without the MicroPython banner and >>> prompt that follow when it ends.
const lines = (s) => s.split(/\r?\n/).map((l) => l.trim())
  .filter((l) => l && !l.startsWith("MicroPython ") && !l.startsWith('Type "help()"') && l !== ">>>");
// MakeCode puts the "when" code (def and its event line) first and "on start" code after it, whatever
// order it was typed in: so the same lines, in any order, count as the same.
const sorted = (c) => c.replace(/\r/g, "").split("\n").map((l) => l.trimEnd()).filter((l) => l.trim()).sort().join("\n");
const same = (a, b) => sorted(a) === sorted(b);

function firstDifference(want, got) {
  const w = sorted(want).split("\n"), g = sorted(got).split("\n");
  const missing = w.filter((l) => !g.includes(l)), extra = g.filter((l) => !w.includes(l));
  return `MakeCode doesn't write ${JSON.stringify(missing)}; it writes ${JSON.stringify(extra)}`;
}

function checkOutput(run, out, code) {
  if (!run.expect) return null;
  if (typeof run.expect === "function") {
    const r = run.expect(out, code);
    return r === true ? null : String(r);
  }
  return JSON.stringify(out) === JSON.stringify(run.expect) ? null
    : `expected ${JSON.stringify(run.expect)}, got ${JSON.stringify(out)}`;
}

// ---- One case in each editor ----

async function makecodeCase(mc, c, code) {
  const problems = [], notes = [];
  await mc.ready(c.extension);
  await mc.setCode(code);
  const errors = await mc.errors();
  if (c.errors) {
    if (!errors.length) problems.push("expected a red squiggle, got none");
    else if (c.errors instanceof RegExp && !errors.some((e) => c.errors.test(e))) problems.push(`the squiggle says ${JSON.stringify(errors)}`);
    notes.push(`squiggles: ${JSON.stringify(errors)}`);
    return { problems, notes };
  }
  if (errors.length) { problems.push(`red squiggles: ${JSON.stringify(errors)}`); return { problems, notes }; }
  if (c.run) {
    const shown = makecodeToSerial(code);
    if (shown !== code) await mc.setCode(shown);
    const out = await mc.run(c.run.actions, c.run.wait);
    notes.push(`showed: ${JSON.stringify(out)}`);
    const wrong = checkOutput(c.run, out, code);
    if (wrong) problems.push(wrong);
    if (shown !== code) await mc.setCode(code);
  }
  const flipped = await mc.flip(code, c.grey === true);
  const greyOk = c.grey === true; // (not c.blocks: that holds the pages' code blocks)
  if (flipped.grey !== greyOk) problems.push(greyOk ? "expected a grey <python code> block in Blocks, but it all flipped" : "part of it turns into a grey <python code> block in Blocks");
  notes.push(flipped.grey ? "Blocks: some grey" : "Blocks: flips cleanly");
  if (!flipped.grey && c.roundtrip && !same(code, flipped.code)) problems.push(`flipped to Blocks and back, it's different: ${firstDifference(code, flipped.code)}`);
  return { problems, notes };
}

async function micropythonCase(py, c, code) {
  const problems = [], notes = [];
  await py.setCode(code);
  const lint = await py.errors();
  if (lint.length && !c.lintOk) problems.push(`red underlines in the editor: ${JSON.stringify(lint)}`);
  const run = c.run || {};
  const shown = run.raw || !run.expect ? code : micropythonToSerial(code);
  if (shown !== code) await py.setCode(shown);
  const raw = await py.run(run.actions, run.wait);
  const out = run.raw ? raw : lines(raw);
  notes.push(`printed: ${JSON.stringify(out)}`);
  if (!run.raw && raw.includes("Traceback")) problems.push(`it stopped with an error: ${JSON.stringify(raw.slice(raw.indexOf("Traceback")))}`);
  const wrong = checkOutput(run, out, shown);
  if (wrong) problems.push(wrong);
  return { problems, notes };
}

// ---- Running them all ----

(async () => {
  const filter = process.argv.slice(2).filter((a) => !a.startsWith("--")).join(" ");
  const failures = [];
  const cases = [];
  let blockCount = 0;
  for (const suite of SUITES) {
    const blocks = Object.fromEntries(codeBlocks(courseDir(suite)).map((b) => [b.id, b.code]));
    blockCount += Object.keys(blocks).length;
    for (const c of suite.cases) { c.blocks = blocks; cases.push(c); }
    // Every block on the pages has a test, and every test's block is still there.
    const used = new Set(suite.cases.flatMap((c) => [c.block, ...(c.uses || [])].filter(Boolean)));
    for (const id of Object.keys(blocks)) if (!used.has(id) && !isFinishedPage(id) && !(suite.skip && suite.skip(id))) failures.push(`${suite.course}/${id}: a code block with no test (add one to ${suite.file})`);
    for (const id of used) if (!(id in blocks)) failures.push(`${suite.file} names ${id}, but there's no such code block in ${suite.course} (moved, or taken out?)`);
    for (const f of suite.checks ? suite.checks() : []) failures.push(f);
  }
  // Blocks to Python's finished code pages are copies of tested cases (finished.js): they only have to match.
  try {
    for (const [rel, text] of Object.entries(build())) {
      const file = path.join(courseDir(SUITES[0]), rel);
      const now = fs.existsSync(file) ? fs.readFileSync(file, "utf8").replace(/\r/g, "") : null;
      if (now !== text) failures.push(`${rel}: out of date with the tutorials (run: node make_finished_code.js)`);
    }
  } catch (e) { failures.push(`the finished code pages: ${e.message}`); }

  const all = process.argv.includes("--all") || !!process.env.CI;
  const remember = !process.env.CI;
  const passed = remember && fs.existsSync(PASSED) ? JSON.parse(fs.readFileSync(PASSED, "utf8")) : {};
  const codeOf = (c) => { try { return c.block && !c.code ? c.blocks[c.block] : c.code ? c.code(c.blocks) : null; } catch (e) { return null; } };
  const named = cases.filter((c) => !filter || c.name.includes(filter));
  for (const c of named) c.print = fingerprint(c, codeOf(c));
  const todo = named.filter((c) => all || passed[c.name] !== c.print);
  const skipped = named.length - todo.length;
  console.log(`${blockCount} code blocks on the pages; running ${todo.length} of ${cases.length} cases` +
    (skipped ? ` (${skipped} skipped: unchanged since they passed here; --all runs them too).` : "."));
  const browser = await launch();
  let done = 0;

  async function runCase(c, editor) {
    let code;
    try { code = c.block && !c.code ? c.blocks[c.block] : c.code ? c.code(c.blocks) : null; } catch (e) { return [`can't build it: ${e.message}`]; }
    if (c.check) { const r = c.check(c.blocks); return { problems: r === true ? [] : [String(r)], notes: [] }; }
    for (let attempt = 1; ; attempt++) {
      try {
        return await (c.editor === "makecode" ? makecodeCase(editor, c, code) : micropythonCase(editor, c, code));
      } catch (e) {
        await editor.page.screenshot({ path: path.join(__dirname, "_failed.png") }).catch(() => {});
        console.log(`       (try ${attempt}: ${e.message.split("\n")[0]})`);
        // The editors are websites: one slow load shouldn't fail the test. Three tries, each on a fresh page
        // (MakeCode's simulator sometimes sticks on "Starting the simulator" until the page is new).
        if (attempt >= 3) return { problems: [`the editor didn't respond: ${e.message.split("\n")[0]}`], notes: [] };
        await editor.page.context().close().catch(() => {});
        const page = await newPage(browser);
        editor.page = page;
        if (editor.opened !== undefined) editor.opened = false;
      }
    }
  }

  // Three MakeCode pages and two python.microbit.org pages, working through the cases side by side.
  async function worker(kind) {
    const page = await newPage(browser);
    const editor = kind === "makecode" ? new MakeCode(page) : new PythonEditor(page, DRIVERS);
    for (;;) {
      const c = todo.find((x) => !x.taken && (x.editor === kind || (x.check && kind === "micropython")));
      if (!c) break;
      c.taken = true;
      const t0 = Date.now();
      const r = await runCase(c, editor);
      const result = Array.isArray(r) ? { problems: r, notes: [] } : r;
      done++;
      const mark = result.problems.length ? "FAIL" : "ok  ";
      console.log(`${mark} [${done}/${todo.length}] ${c.name} (${Math.round((Date.now() - t0) / 1000)}s)`);
      if (result.problems.length || c.report) for (const n of result.notes) console.log(`       ${n}`);
      for (const p of result.problems) { console.log(`       ${p}`); failures.push(`${c.name}: ${p}`); }
      if (remember) {
        if (result.problems.length) delete passed[c.name]; else passed[c.name] = c.print;
        fs.writeFileSync(PASSED, JSON.stringify(passed, null, 1));
      }
    }
    await page.context().close().catch(() => {});
  }

  await Promise.all([worker("makecode"), worker("makecode"), worker("makecode"), worker("micropython"), worker("micropython")]);
  await browser.close();

  if (failures.length) {
    console.log(`\nFAILED: ${failures.length} problem(s):`);
    for (const f of failures) console.log(`- ${f}`);
    process.exit(1);
  }
  console.log("\nOK");
})();
