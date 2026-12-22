// Behaviour tests for Puzzle Room checkpoints, run in a real Scratch VM + renderer (lib/harness.js).
// Everything a student does is simulated: clicking sprites, moving the mouse.
module.exports = async (step, h, expect) => {
  const r = await h.run(async () => {
    const out = {};
    await S.flag();
    const m = S.sp('Monet');
    out.start = [m.x, m.y, Math.round(m.size)];
    await S.clickSprite('up'); await S.clickSprite('right');
    out.afterArrows = [m.x, m.y];
    await S.clickSprite('down'); await S.clickSprite('left');
    out.back = [m.x, m.y];
    return out;
  });
  expect(r.start.join() === '0,-130,60', `flag: Monet at (0,-130) size 60 [${r.start}]`);
  expect(r.afterArrows.join() === '10,-120', `click up + right arrows: Monet moves [${r.afterArrows}]`);
  expect(r.back.join() === '0,-130', `click down + left arrows: Monet moves back [${r.back}]`);
  if (step === 1) return;

  const b = await h.run(async () => {
    const out = {};
    await S.flag();
    await S.clickSprite('button');
    out.far = S.v('button pressed');
    const btn = S.sp('button'); btn.setXY(0, 0); await S.wait(100);
    out.pinned = [btn.x, btn.y];
    S.sp('Monet').setXY(-200, 20);
    for (let i = 0; i < 4; i++) await S.clickSprite('button');
    out.four = S.v('button pressed'); out.say4 = S.say('button');
    await S.clickSprite('button', 300);
    out.five = S.v('button pressed'); out.say5 = S.say('button');
    return out;
  });
  expect(Number(b.far) === 0, `button clicked with Monet far away: count stays 0`);
  expect(b.pinned.join() === '-225,27', `button is held at (-225,27)`);
  expect(Number(b.four) === 4 && b.say4 === 'button pressed 4 times', `4 clicks near button: "${b.say4}"`);
  expect(Number(b.five) === 5 && b.say5 === 'task complete', `5th click: "${b.say5}"`);
  if (step === 2) return;

  const w = await h.run(async () => {
    const out = {};
    await S.flag();
    S.sp('Monet').setXY(150, 0);
    for (let i = 0; i < 24; i++) await S.clickSprite('handwheel', 60);
    out.one = [S.v('handwheel turned'), S.v('turned'), S.sp('handwheel').direction, S.say('handwheel')];
    for (let i = 0; i < 48; i++) await S.clickSprite('handwheel', 60);
    await S.wait(200);
    out.three = [S.v('handwheel turned'), S.say('handwheel')];
    await S.flag();
    S.sp('Monet').setXY(150, 0);
    for (let i = 0; i < 24; i++) await S.clickSprite('handwheel', 60);
    S.sp('Monet').setXY(-200, -130); await S.clickSprite('handwheel');
    out.reset = S.v('handwheel turned');
    return out;
  });
  expect(Number(w.one[0]) === 1 && Number(w.one[1]) === 0 && w.one[2] === 90 && w.one[3] === 'handwheel turned 1 times',
    `24 clicks near handwheel = 1 full turn [${w.one}]`);
  expect(Number(w.three[0]) === 3 && w.three[1] === 'task complete', `72 clicks: 3 turns, "${w.three[1]}"`);
  expect(Number(w.reset) === 0, `click handwheel when far away: turns reset to 0`);
  if (step === 3) return;

  const a = await h.run(async () => {
    const out = {};
    await S.flag(); await S.wait(300);
    const rk = S.sp('Rocks'), ch = S.sp('crosshair'), port = S.sp('port');
    // "go to position" jumps the rock to random places, hidden (ghost 100), until one is inside the port: on a slow
    // computer that can take more than 0.3 s, so wait (up to 5 s) for it to land before checking.
    for (let t = 0; rk.effects.ghost > 0 && t < 5000; t += 50) await S.wait(50);
    out.rockInPort = S.touching('Rocks', 'port');
    await S.mouseTo(port.x, port.y);
    out.chInPort = ch.visible;
    await S.mouseTo(0, -100);
    out.chOutside = ch.visible;
    out.atChairFar = S.v('at chair');
    await S.mouseTo(rk.x, rk.y, 300);
    out.notAtChair = S.v('asteroids');
    await S.mouseTo(0, -100);
    const chair = S.sp('chair'); S.sp('Monet').setXY(chair.x, chair.y - 40); await S.wait(200);
    out.atChair = S.v('at chair');
    out.shots = 0;
    // The course's crosshair is a hollow ring, so (like a student) sweep it over the settled rock until
    // the ring touches it. A new rock can land under the crosshair and count twice: course behaviour.
    const offsets = [];
    for (let dx = -20; dx <= 20; dx += 5) for (let dy = -15; dy <= 15; dy += 5) offsets.push([dx, dy]);
    out.misses = 0;
    while (Number(S.v('asteroids')) < 10 && out.shots < 40) {
      while (rk.effects.ghost > 0) await S.wait(30);
      const n = Number(S.v('asteroids'));
      let hit = false;
      for (const [dx, dy] of offsets) {
        await S.mouseTo(rk.x + dx, rk.y + dy, 40);
        if (Number(S.v('asteroids')) > n) { hit = true; break; }
      }
      out.shots++;
      if (!hit) { out.misses++; (out.log = out.log || []).push([Math.round(rk.x), Math.round(rk.y)].join(',')); break; }
      await S.mouseTo(0, -100, 60);
    }
    out.hits = Number(S.v('asteroids'));
    await S.wait(200);
    out.say = S.say('port');
    return out;
  });
  expect(a.rockInPort, `Rocks start inside the port`);
  expect(a.chInPort && !a.chOutside, `crosshair shows over the port, hides elsewhere`);
  expect(a.atChairFar === 'false' && Number(a.notAtChair) === 0, `crosshair on rock with Monet away from chair: no hit`);
  expect(a.atChair === 'true', `Monet at chair: at chair = true`);
  expect(a.hits === 10, `sweeping the crosshair over each rock: 10 asteroids destroyed [${a.hits}]${a.misses ? ' rock unhittable at ' + a.log : ''}`);
  expect(a.say === 'task completed', `port says "${a.say}"`);
};
