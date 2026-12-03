// Validate checkpoint .sb3 files.
// usage: node lib/check.js COURSE_DIR/tests.js file1.sb3 file2.sb3 ...
// Checks: zip + JSON, assets present, block links, names, scratch-parser schema,
// then loads in headless Chromium (real VM + renderer) and runs the course's behaviour tests.
// The checkpoint number is the first digit after " - " in the file name.
const fs = require('fs');
const path = require('path');
const JSZip = require('jszip');
const parser = require('scratch-parser');
const { open } = require('./harness');

const [testsFile, ...files] = process.argv.slice(2);
const tests = require(path.resolve(testsFile));
const shotDir = path.join(path.dirname(path.resolve(testsFile)), 'screenshots');
fs.mkdirSync(shotDir, { recursive: true });
let failures = 0;
const fail = (f, m) => { failures++; console.log(`  FAIL ${m}`); };
const ok = m => console.log(`  ok   ${m}`);

function structural(f, p, names) {
  let n = 0;
  for (const t of p.targets) {
    for (const a of [...t.costumes, ...t.sounds]) {
      if (!names.has(a.md5ext)) fail(f, `${t.name}: missing asset ${a.md5ext}`);
    }
    const B = t.blocks;
    const bc = Object.values(p.targets.find(x => x.isStage).broadcasts);
    for (const [id, b] of Object.entries(B)) {
      if (Array.isArray(b)) continue;
      n++;
      if (b.next && (!B[b.next] || B[b.next].parent !== id)) fail(f, `${t.name} ${id}: next/parent mismatch`);
      if (b.parent && !B[b.parent]) fail(f, `${t.name} ${id}: parent missing`);
      if (!b.parent && !b.topLevel) fail(f, `${t.name} ${id}: orphan (no parent, not topLevel)`);
      if (b.topLevel && b.parent) fail(f, `${t.name} ${id}: topLevel with parent`);
      if (b.parent) {
        const P = B[b.parent];
        const viaNext = P.next === id;
        const viaInput = Object.values(P.inputs).some(v => v.slice(1).includes(id));
        if (!viaNext && !viaInput) fail(f, `${t.name} ${id}: parent does not reference it`);
      }
      for (const [k, v] of Object.entries(b.inputs)) for (const x of v.slice(1)) {
        if (typeof x === 'string' && (!B[x] || B[x].parent !== id)) fail(f, `${t.name} ${id}.${k}: input child bad`);
        if (Array.isArray(x) && x[0] === 11 && !bc.includes(x[1])) fail(f, `${t.name}: undeclared broadcast ${x[1]}`);
      }
      if (b.fields.BROADCAST_OPTION && !bc.includes(b.fields.BROADCAST_OPTION[0])) fail(f, `${t.name}: undeclared broadcast`);
      if (b.opcode === 'looks_costume' && !t.costumes.some(c => c.name === b.fields.COSTUME[0])) fail(f, `${t.name}: unknown costume ${b.fields.COSTUME[0]}`);
      if (b.opcode === 'sound_sounds_menu' && !t.sounds.some(c => c.name === b.fields.SOUND_MENU[0])) fail(f, `${t.name}: unknown sound`);
      if (b.opcode === 'procedures_call' && !Object.values(B).some(d => d.opcode === 'procedures_prototype' && d.mutation.proccode === b.mutation.proccode)) fail(f, `${t.name}: call to undefined block`);
    }
  }
  ok(`structure: ${n} blocks, all assets present, links consistent`);
}

(async () => {
  for (const f of files) {
    console.log(path.basename(f));
    const buf = fs.readFileSync(f);
    const zip = await JSZip.loadAsync(buf);
    const p = JSON.parse(await zip.file('project.json').async('string'));
    ok('zip + project.json parse');
    structural(f, p, new Set(Object.keys(zip.files)));
    await new Promise(res => parser(buf, false, err => { err ? fail(f, 'scratch-parser: ' + JSON.stringify(err).slice(0, 300)) : ok('scratch-parser schema'); res(); }));
    let h;
    try { h = await open(f); ok('loads in Scratch VM + renderer'); } catch (e) { fail(f, 'load: ' + e.message); continue; }
    const step = Number(path.basename(f).match(/ - (\d+)/)[1]);
    const expect = (cond, msg) => (cond ? ok(msg) : fail(f, msg));
    try { await tests(step, h, expect); } catch (e) { fail(f, 'test crashed: ' + e.message); }
    await h.run(() => S.vm.greenFlag());
    await h.shot(path.join(shotDir, path.basename(f).replace(/\.sb3$/, '.png')));
    if (h.errors.length) fail(f, 'page errors: ' + h.errors.join('; '));
    await h.close();
  }
  console.log(failures ? `\n${failures} FAILURES` : '\nALL CHECKS PASSED');
  process.exit(failures ? 1 : 0);
})();
