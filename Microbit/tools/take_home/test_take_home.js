// Tests the take-home page's packing (pack.js), with no browser: every piece of Python on Blocks to Python's
// Weeks 5 and 6 (their finished code pages too: the whole programs) and on micro:bit to Pico's pages goes into links and comes back out, letter for letter, at every size;
// a long program is split, and the pieces join back up. Then it says how many QR codes each program needs.
//
// From the top folder:  node Microbit/tools/take_home/test_take_home.js         (Node 18 or newer)
//                       node Microbit/tools/take_home/test_take_home.js --all   (also lists every program)

"use strict";

const fs = require("fs");
const path = require("path");
const TakeHome = require("./pack.js");

const MICROBIT = path.resolve(__dirname, "..", "..");
const PAGES = [
    ["1 - Microbits - Blocks to Python", /^(week_[56]\.md|w[56]_.*\.md)$/],
    ["2 - Microbits - Microbit to Pico", /\.md$/],
];

function programs() {
    const out = [];
    for (const [course, wanted] of PAGES) {
        const dir = path.join(MICROBIT, course);
        const files = [...fs.readdirSync(dir).map((f) => f), ...fs.readdirSync(path.join(dir, "tutorials")).map((f) => "tutorials/" + f)];
        for (const file of files.filter((f) => wanted.test(path.basename(f)))) {
            const text = fs.readFileSync(path.join(dir, file), "utf8");
            let n = 0;
            for (const m of text.matchAll(/```python\n([\s\S]*?)```/g)) out.push({ name: `${course.slice(16)}: ${file} #${++n}`, code: m[1] });
        }
    }
    return out;
}

async function roundTrip(code, size) {
    const pieces = await TakeHome.make(code, size);
    const back = [];
    for (const p of pieces) {
        if (!p.qr || p.qr.getModuleCount() > size) throw new Error(`a QR code is bigger than ${size} dots`);
        const r = await TakeHome.read(p.link.slice(p.link.indexOf("#")));
        if (r.pieces !== pieces.length) throw new Error("a piece has the wrong count");
        back[r.piece - 1] = r.text;
    }
    if (back.join("\n") !== code.replace(/\r\n?/g, "\n")) throw new Error("the code came back different");
    return pieces;
}

(async () => {
    const all = programs();
    let failed = 0;
    // A long program, made up, so the splitting is tested even if every real one fits in one QR code.
    const long = Array.from({ length: 400 }, (_, i) => `    display.scroll("line ${i} ${(i * 7919) % 1000}")`).join("\n");
    const tests = [...all, { name: "a made-up 400-line program", code: long }];
    const counts = {};
    for (const size of Object.keys(TakeHome.SIZES).map(Number)) {
        counts[size] = [];
        for (const t of tests) {
            try {
                const pieces = await roundTrip(t.code, size);
                counts[size].push({ name: t.name, lines: t.code.split("\n").length, pieces: pieces.length, dots: pieces[0].qr.getModuleCount() });
            } catch (e) {
                failed++;
                console.log(`FAIL ${t.name} at ${size}: ${e.message}`);
            }
        }
    }
    if (counts[97].find((c) => c.name.startsWith("a made-up")).pieces < 2) { failed++; console.log("FAIL the long program wasn't split"); }
    // A broken link is caught, not shown as code.
    for (const bad of ["#1", "#9110000ABC", "#111ABCD!!!"]) {
        try { await TakeHome.read(bad); failed++; console.log(`FAIL a broken link (${bad}) was read`); } catch (e) { /* good */ }
    }

    console.log(`${all.length} programs from the course pages, and a made-up 400-line one.`);
    for (const [size, list] of Object.entries(counts)) {
        const real = list.filter((c) => !c.name.startsWith("a made-up"));
        const tally = {};
        for (const c of real) tally[c.pieces] = (tally[c.pieces] || 0) + 1;
        const longest = real.reduce((a, b) => (b.lines > a.lines ? b : a), real[0]);
        console.log(`  ${size} x ${size} dots at most: ` + Object.entries(tally).map(([p, n]) => `${n} need ${p} QR code${p > 1 ? "s" : ""}`).join(", ")
            + `. Longest: ${longest.lines} lines (${longest.name}), ${longest.pieces} QR code${longest.pieces > 1 ? "s" : ""}.`
            + ` Biggest single QR code: ${Math.max(...real.filter((c) => c.pieces === 1).map((c) => c.dots))} dots.`);
        if (process.argv.includes("--all")) for (const c of list) console.log(`    ${c.pieces} x, first ${c.dots} dots: ${c.name} (${c.lines} lines)`);
    }
    console.log(failed ? `FAILED: ${failed}` : "OK");
    process.exit(failed ? 1 : 0);
})();
