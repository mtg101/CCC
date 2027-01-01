// Builds micro:bit to Pico's starter project, drivers/hackers.hex, in the real python.microbit.org (in a hidden
// browser): the three drivers in drivers/ (oled.py, ir.py and robot.py) added as modules, and a short main.py.
// Students open it in the editor at the start of every class from Week 2. Rerun after changing a driver:
//
//   node make_starter.js
//
// test_code.js checks the hex still holds the drivers as they are.
const fs = require("fs");
const path = require("path");
const { launch, newPage, PythonEditor, sleep } = require("./editors.js");

const DRIVERS = path.resolve(__dirname, "..", "..", "2 - Microbits - Microbit to Pico", "drivers");
const MODULES = ["oled.py", "ir.py", "robot.py"];
const MAIN = `# micro:bit to Pico: type your program here.
# Its drivers: oled (the screen), ir (infrared)
# and robot (the robot).
from microbit import *
`;

const PATHS = MODULES.map((m) => path.join(DRIVERS, m));

async function main() {
  const browser = await launch();
  try {
    const ed = new PythonEditor(await newPage(browser), PATHS);
    await ed.setCode(MAIN);
    const p = ed.page;
    // Name the project, so the file is hackers.hex.
    await p.getByRole("button", { name: /Edit project name/i }).click();
    await p.keyboard.press("Control+A");
    await p.keyboard.insertText("hackers");
    await p.keyboard.press("Enter");
    await sleep(800);
    const [download] = await Promise.all([p.waitForEvent("download", { timeout: 30000 }),
      p.getByRole("button", { name: "Save", exact: true }).click()]);
    const out = path.join(DRIVERS, "hackers.hex");
    await download.saveAs(out);
    console.log(`Wrote ${out} (${fs.statSync(out).size} bytes)`);
  } finally {
    await browser.close();
  }
}

if (require.main === module) main().catch((e) => { console.error(e); process.exit(1); });
module.exports = { DRIVERS, MODULES, PATHS };
