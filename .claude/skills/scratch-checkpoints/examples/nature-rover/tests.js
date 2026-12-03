// Behaviour tests for Nature Rover checkpoints, run in a real Scratch VM + renderer (lib/harness.js).
// Uses real key presses and real clicks on the rover, so touching / touching-colour are tested too.
module.exports = async (step, h, expect) => {
  const a = await h.run(async () => {
    const o = {};
    await S.flag();
    const r = S.sp('rover');
    o.start = [r.x, r.y, Math.round(r.size)];
    await S.key('ArrowUp'); o.up = [r.y, Math.round(r.size)];
    await S.key('ArrowDown'); o.down = [r.y, Math.round(r.size)];
    await S.clickSprite('up'); o.btn = r.y;
    await S.clickSprite('down');
    return o;
  });
  expect(a.start.join() === '0,-90,50', `flag: rover at (0,-90) size 50 [${a.start}]`);
  expect(a.up.join() === '-80,49', `up arrow key: rover up 10, smaller [${a.up}]`);
  expect(a.down.join() === '-90,50', `down arrow key: back [${a.down}]`);
  expect(a.btn === -80, `on-screen up button works [${a.btn}]`);
  if (step === 1) return;

  const b = await h.run(async () => {
    const o = {}; await S.flag();
    const hl = S.sp('hills'), c = S.clones('hills');
    o.setup = [hl.x, c.length, c[0] && c[0].x];
    await S.key('ArrowRight'); o.right = [hl.x, c[0].x];
    hl.setXY(-465, 0); await S.wait(100); o.wrap = hl.x;
    return o;
  });
  expect(b.setup.join() === '460,1,0', `hills: original at 460, one clone at 0 [${b.setup}]`);
  expect(b.right.join() === '457,-3', `right arrow: hills scroll left 3 [${b.right}]`);
  expect(b.wrap === 460, `hills off the left edge jump back to the right (460) [${b.wrap}]`);
  if (step === 2) return;

  const c = await h.run(async () => {
    const o = {}; await S.flag();
    const t = S.sp('tree'), r = S.sp('rover');
    o.start = [t.x, t.y];
    await S.key('ArrowLeft'); o.left = [t.x, r.direction];
    t.setXY(300, -80); await S.wait(100); o.wrap = t.x;
    return o;
  });
  expect(c.start.join() === '-90,-80', `tree starts at (-90,-80)`);
  expect(c.left.join() === '-80,-90', `left arrow: tree +10, rover faces left [${c.left}]`);
  expect(c.wrap === -280, `tree wraps from right edge to -280 [${c.wrap}]`);
  if (step === 3) return;

  // Real fruit sampling: put the rover where it touches the fruit colour, then click it.
  const d = await h.run(async () => {
    const o = {}; await S.flag();
    const r = S.sp('rover'), t = S.sp('tree');
    o.start = S.costume('tree');
    await S.clickSprite('rover', 300); o.awayClick = S.costume('tree');
    let found = null;
    for (let x = -200; x <= 20 && !found; x += 5) {
      for (let y = -140; y <= 0 && !found; y += 5) {
        r.setXY(x, y);
        if (r.isTouchingColor([0xff, 0x95, 0x1c])) found = [x, y];
      }
    }
    o.found = found;
    if (found) { await S.clickSprite('rover', 2000); o.after = S.costume('tree'); }
    t.setXY(-300, -80); await S.wait(100); o.reset = S.costume('tree');
    return o;
  });
  expect(d.start === 'tree with fruit', `tree starts with fruit`);
  expect(d.awayClick === 'tree with fruit', `click rover away from fruit: nothing happens`);
  expect(!!d.found, `rover can touch the fruit colour #ff951c [rover at ${d.found}]`);
  expect(d.after === 'tree without fruit', `click rover on the fruit: fruit collected`);
  expect(d.reset === 'tree with fruit', `tree wrapping round restores the fruit`);
  if (step === 4) return;

  const e = await h.run(async () => {
    const o = {}; await S.flag();
    const r = S.sp('rover'), s = S.sp('soil');
    o.start = S.costume('soil');
    r.setXY(s.x, s.y + 20); await S.wait(60);
    o.touch = S.touching('rover', 'soil');
    await S.clickSprite('rover', 3000);
    o.after = S.costume('soil');
    return o;
  });
  expect(e.start === 'costume1', `soil starts as costume1`);
  expect(e.touch, `rover can touch the soil`);
  expect(e.after === 'costume2', `click rover on the soil: soil sampled (costume2)`);
  if (step === 5) return;

  const f = await h.run(async () => {
    const o = {}; await S.flag();
    const r = S.sp('rover');
    o.vars = [S.v('energy'), S.v('samples')].map(Number);
    await S.key('ArrowRight'); o.drive = Number(S.v('energy'));
    S.setv('energy', 0); const hx = S.sp('hills').x;
    await S.key('ArrowRight'); o.flat = [S.sp('hills').x === hx, S.say('rover')];
    const seen = new Set(); const iv = setInterval(() => seen.add(S.costume('rover')), 20);
    await S.clickSprite('sun', 5500);
    o.recharge = Number(S.v('energy'));
    o.samples = {};
    S.sp('tree').setXY(250, -80); // keep the tree clear so each click samples one thing
    for (const [spr, check] of [['pond', t => !t.visible], ['cloud', t => !t.visible], ['butterfly', t => !t.visible],
      ['soil', () => S.costume('soil') === 'costume2']]) {
      const t = S.sp(spr);
      r.setXY(t.x, t.y + (spr === 'pond' ? 15 : 0)); await S.wait(60);
      const before = Number(S.v('samples'));
      await S.clickSprite('rover', 3500);
      o.samples[spr] = check(t) && Number(S.v('samples')) === before + 1;
    }
    // fruit, using the colour position search again
    S.sp('tree').setXY(-90, -80);
    let found = false;
    for (let x = -200; x <= 20 && !found; x += 5) for (let y = -140; y <= 0 && !found; y += 5) {
      r.setXY(x, y); if (r.isTouchingColor([0xff, 0x95, 0x1c])) found = true;
    }
    await S.clickSprite('rover', 2500);
    o.samples.tree = S.costume('tree') === 'tree without fruit';
    clearInterval(iv);
    o.unused = r.getCostumes().map(q => q.name).filter(n => !seen.has(n));
    // mission complete: 9 samples, then one more
    await S.flag();
    S.setv('samples', 9);
    const p = S.sp('pond'); r.setXY(p.x, p.y + 15); await S.wait(60);
    await S.clickSprite('rover', 9000);
    o.mission = !r.visible;
    return o;
  });
  expect(f.vars.join() === '100,0', `flag: energy 100, samples 0`);
  expect(f.drive === 99, `driving uses 1 energy [${f.drive}]`);
  expect(f.flat[0] && /battery/.test(f.flat[1] || ''), `flat battery: nothing moves, rover says "${f.flat[1]}"`);
  expect(f.recharge === 100, `click the sun: rover recharges to 100 [${f.recharge}]`);
  for (const [k, v] of Object.entries(f.samples)) expect(v, `sample ${k}: click rover on it, it reacts, samples +1`);
  expect(f.unused.length === 0, `every rover costume shown during play${f.unused.length ? ' (missing ' + f.unused + ')' : ''}`);
  expect(f.mission, `10th sample: mission complete, rover flies away`);
};
