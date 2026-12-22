// Writes the finished code pages, tutorials/w3_finished_code.md to w6_finished_code.md, from finished.js:
// each tutorial's finished program, taken from the tested cases in cases.js, ready to copy and paste.
//
//   node make_finished_code.js     writes the pages
//
// test_code.js checks the pages still match (build() below), so rerun this after changing a tutorial's code.
const fs = require("fs");
const path = require("path");
const { codeBlocks } = require("./pages.js");
const { course, cases } = require("./cases.js");
const FINISHED = require("./finished.js");

const COURSE = path.resolve(__dirname, "..", "..", course);
const isFinishedPage = (id) => /_finished_code\.md#/.test(id);
const pagePath = (week) => `tutorials/w${week}_finished_code.md`;

const HOW = {
  makecode: (week) => [
    "**How to use it:**",
    "1. Start a **New Project** in MakeCode: https://makecode.microbit.org/",
    "2. Switch to **Python** at the top (the switch says Blocks and JavaScript or Python).",
    "3. Click in the code, select it all (**Ctrl+A**) and paste over it (**Ctrl+V**).",
    "4. Try it in the simulator, then [download it](../../connecting.md). Flip back to **Blocks** to see the blocks it makes.",
  ],
  micropython: (week) => [
    "**How to use it:**",
    "1. Open the micro:bit Python editor, https://python.microbit.org/, and start a **New project** (on its **Home** page: **New project**, then **Create**).",
    "2. Click in the code, select it all (**Ctrl+A**) and paste over it (**Ctrl+V**).",
    `3. Try it in the simulator, then [send it to your micro:bit](../week_${week}.md#send-it-to-your-microbit).`,
  ],
};

function build() {
  const blocks = Object.fromEntries(codeBlocks(COURSE).filter((b) => !isFinishedPage(b.id)).map((b) => [b.id, b.code]));
  const pages = {};
  for (const [week, { editor, entries }] of Object.entries(FINISHED)) {
    const weekPage = fs.readFileSync(path.join(COURSE, `week_${week}.md`), "utf8");
    const title = (weekPage.match(/^## Week \d+: (.+)$/m) || [])[1];
    if (!title) throw new Error(`week_${week}.md has no "## Week ${week}: ..." heading`);
    const out = [
      `# Week ${week} · micro:bits: Blocks to Python`,
      `## Finished code: ${title}`,
      "> **Only for a class you missed, or to play with at home.** In class, don't copy and paste: you learn by typing the code and fixing it. Stuck? Ask an assistant.",
      "",
      `Every program from Week ${week}'s tutorials, finished, ready to copy and paste. (Not the challenges: they're yours to work out.)`,
      "",
      ...HOW[editor](week),
      "",
    ];
    for (const [name, heading, from, note] of entries) {
      const c = cases.find((x) => x.name === name);
      if (!c) throw new Error(`finished.js names a case that isn't in cases.js: "${name}"`);
      const code = (c.block && !c.code ? blocks[c.block] : c.code(blocks)).replace(/\r/g, "").replace(/\n+$/, "");
      const link = from.startsWith("tutorials/") ? from.slice("tutorials/".length) : `../${from}`;
      out.push(`### ${heading}`, `From: [${from.startsWith("week_") ? `Week ${week}'s page` : "its tutorial"}](${link})${note ? `. ${note}` : ""}`, "", "```python", code, "```", "");
    }
    out.push("---", "", `Back to [Week ${week}'s page](../week_${week}.md).`, "");
    pages[pagePath(week)] = out.join("\n");
  }
  return pages;
}

if (require.main === module) {
  for (const [rel, text] of Object.entries(build())) {
    fs.writeFileSync(path.join(COURSE, rel), text, "utf8");
    console.log(`wrote ${rel}`);
  }
}

module.exports = { build, isFinishedPage };
