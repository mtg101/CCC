// Run a .sb3 in headless Chromium with the real Scratch VM + WebGL renderer.
// Gives tests real touching/colour sensing, real mouse clicks on sprites, and stage screenshots.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright-core');

const NM = path.join(__dirname, '..', 'node_modules');
const LIBS = ['scratch-vm/dist/web/scratch-vm.js', 'scratch-render/dist/web/scratch-render.js',
  'scratch-storage/dist/web/scratch-storage.js', 'scratch-svg-renderer/dist/web/scratch-svg-renderer.js'].map(f => path.join(NM, f));

const PAGE_SETUP = async (b64) => {
  const buf = Uint8Array.from(atob(b64), c => c.charCodeAt(0)).buffer;
  const canvas = document.createElement('canvas');
  canvas.width = 480; canvas.height = 360; document.body.appendChild(canvas);
  const vm = new window.VirtualMachine();
  const Storage = window.ScratchStorage.ScratchStorage || window.ScratchStorage.default || window.ScratchStorage;
  vm.attachStorage(new Storage());
  const renderer = new window.ScratchRender(canvas);
  vm.attachRenderer(renderer);
  const SR = window.ScratchSVGRenderer;
  vm.attachV2BitmapAdapter(new SR.BitmapAdapter());
  await vm.loadProject(buf);
  vm.setCompatibilityMode(true); // 30 fps like the editor
  vm.start();
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const sp = n => vm.runtime.targets.find(t => t.isOriginal && t.sprite.name === n);
  window.S = {
    vm, renderer, wait, sp,
    clones: n => vm.runtime.targets.filter(t => !t.isOriginal && t.sprite.name === n),
    v: n => { const x = Object.values(vm.runtime.getTargetForStage().variables).find(q => q.name === n); return x && x.value; },
    setv: (n, val) => { Object.values(vm.runtime.getTargetForStage().variables).find(q => q.name === n).value = val; },
    costume: n => { const t = sp(n); return t.getCostumes()[t.currentCostume].name; },
    say: n => { const b = vm.runtime.getTargetForStage() && sp(n); const s = b && b.getCustomState('Scratch.looks'); return s && s.text; },
    flag: async () => { vm.greenFlag(); await wait(500); },
    key: async (key, ms = 150) => {
      vm.postIOData('keyboard', { key, isDown: true }); await wait(40);
      vm.postIOData('keyboard', { key, isDown: false }); await wait(ms);
    },
    // Real click at Scratch stage coordinates (what a student does)
    clickAt: async (x, y, ms = 120) => {
      const m = { x: x + 240, y: 180 - y, canvasWidth: 480, canvasHeight: 360 };
      vm.postIOData('mouse', { ...m, isDown: true }); await wait(40);
      vm.postIOData('mouse', { ...m, isDown: false }); await wait(ms);
    },
    mouseTo: async (x, y, ms = 100) => {
      vm.postIOData('mouse', { x: x + 240, y: 180 - y, canvasWidth: 480, canvasHeight: 360 }); await wait(ms);
    },
    clickSprite: async (n, ms) => { const t = sp(n); await S.clickAt(t.x, t.y, ms); },
    touching: (a, b) => sp(a).isTouchingSprite(b),
  };
  return true;
};

async function open(sb3) {
  // CHROME_PATH: use a Chrome that's already installed instead of Playwright's own (the GitHub test does this).
  const browser = await chromium.launch({
    executablePath: process.env.CHROME_PATH || undefined,
    args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'],
  });
  const page = await browser.newPage({ viewport: { width: 480, height: 360 } });
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  await page.setContent('<html><body style="margin:0"></body></html>');
  for (const f of LIBS) await page.addScriptTag({ path: f });
  await page.evaluate(PAGE_SETUP, fs.readFileSync(sb3).toString('base64'));
  return {
    page, errors,
    run: (fn, arg) => page.evaluate(fn, arg),
    shot: async (out) => { await page.waitForTimeout(100); await page.locator('canvas').screenshot({ path: out }); },
    close: () => browser.close(),
  };
}

module.exports = { open };
