// Finds every ```python block on a course's pages, so each one can be tested.
const fs = require("fs");
const path = require("path");

// Each block: { id: "tutorials/w4_read_the_code.md#2", code }, numbered from 1 in each page.
function codeBlocks(courseDir) {
  const files = [];
  const walk = (d) => { for (const f of fs.readdirSync(d)) { const p = path.join(d, f);
    if (fs.statSync(p).isDirectory()) walk(p); else if (f.endsWith(".md")) files.push(p); } };
  walk(courseDir);
  const blocks = [];
  for (const file of files.sort()) {
    const rel = path.relative(courseDir, file).split(path.sep).join("/");
    const lines = fs.readFileSync(file, "utf8").replace(/\r/g, "").split("\n");
    let n = 0;
    for (let i = 0; i < lines.length; i++) {
      const m = lines[i].match(/^(\s*)```python\s*$/);
      if (!m) continue;
      const indent = m[1].length, body = [];
      for (i++; i < lines.length && !/^\s*```\s*$/.test(lines[i]); i++) body.push(lines[i].slice(Math.min(indent, lines[i].search(/\S|$/))));
      blocks.push({ id: `${rel}#${++n}`, code: body.join("\n") + "\n" });
    }
  }
  return blocks;
}

module.exports = { codeBlocks };
