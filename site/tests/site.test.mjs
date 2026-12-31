// node --test site/tests/site.test.mjs   (run scripts/build_site.py first)
// The maths, search and escaping tests need nothing installed. The page tests run the built pages in
// happy-dom when it can be found (NODE_PATH or DOM_LIB=<path to happy-dom/lib/index.js>) and skip
// otherwise. Neither has WebGL, so they also cover the no-3D path.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { createRequire, registerHooks } from 'node:module';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const siteDir = join(dirname(fileURLToPath(import.meta.url)), '..');
const built = join(siteDir, '..', 'build', 'site');
const appUrl = pathToFileURL(join(siteDir, 'app.js')).href;
const app = await import(appUrl);

let dom = null;
try {
  dom = await import(process.env.DOM_LIB
    ? pathToFileURL(process.env.DOM_LIB).href
    : pathToFileURL(createRequire(import.meta.url).resolve('happy-dom')).href);
} catch { /* page tests skip */ }
const skip = !dom ? 'happy-dom not installed' : !existsSync(join(built, 'index.html')) ? 'site not built' : false;

test('Möbius readout: holonomy depends on the number of half-turns, not on the marker position', () => {
  for (const phase of [0, 0.65, 1, 2, 3.4, 4]) {
    assert.match(app.mobiusReadout(1, phase), /= -1 \| Non-orientable/);
    assert.match(app.mobiusReadout(2, phase), /= \+1 \| Orientable/);
  }
  assert.doesNotMatch(app.mobiusReadout(1, 3), /-0\.000/);
  assert.match(app.mobiusReadout(1, 1), /1 half-turn \|/);
});

test('Seam readout: only σ = 0.50 is reported as on the critical seam', () => {
  assert.match(app.seamReadout(0.5), /On Critical Seam/);
  for (const s of [0.49, 0.51]) assert.match(app.seamReadout(s), /Off-axis slice .* = 0\.010/);
});

test('Palatini readout matches the formulas printed beside it', () => {
  assert.match(app.palatiniReadout(50, 1), /n_s = 0\.9600 \| r_R2 = 0\.0048 .* = 8\.00e-5/);
});

test('search ignores case and accents and needs every word', () => {
  assert.ok(app.matches(['Möbius Screw Electron'], 'mobius ELECTRON'));
  assert.ok(app.matches(['Paper B′ — Spectral Witness'], "b' witness"));
  assert.ok(!app.matches(['Möbius Screw Electron'], 'mobius riemann'));
  assert.ok(app.matches(['anything'], '   '));
});

test('data is escaped before it becomes HTML', () => {
  assert.equal(app.esc('a < b & "c" <img>'), 'a &lt; b &amp; &quot;c&quot; &lt;img&gt;');
});

// Accepts any 2D drawing call, so chart code runs without a real canvas.
const ctx2d = new Proxy({}, { get: (t, k) => k in t ? t[k] : (k === 'createImageData' || k === 'getImageData')
    ? (w, h) => ({ data: new Uint8ClampedArray(4 * w * h), width: w, height: h }) : k === 'measureText' ? () => ({ width: 1 }) : () => ({ addColorStop() {} }), set: (t, k, v) => { t[k] = v; return true; } });

let run = 0;
async function openHome({ hash = '', failing = [], storage = {} } = {}) {
  const window = new dom.Window({ url: `https://example.test/${hash}`, settings: { disableJavaScriptFileLoading: true, disableCSSFileLoading: true } });
  const { document } = window;
  document.write((await readFile(join(built, 'index.html'), 'utf8')).replace(/<script[\s\S]*?<\/script>/g, ''));
  for (const [k, v] of Object.entries(storage)) window.localStorage.setItem(k, v);
  const scrolled = [];
  window.Element.prototype.scrollIntoView = function () { scrolled.push(this.id); };
  const calls = [];
  Object.assign(globalThis, { window, document, localStorage: window.localStorage, location: window.location });
  globalThis.fetch = async path => {
    calls.push(path);
    if (failing.includes(path)) return { ok: false, status: 404, json: async () => ({}) };
    return { ok: true, json: async () => JSON.parse(await readFile(join(built, path), 'utf8')) };
  };
  await import(`${appUrl}?run=${++run}`);
  window.dispatchEvent(new window.Event('DOMContentLoaded'));
  for (let i = 0; i < 100 && !document.querySelector('#timeline-list > *'); i++) await new Promise(r => setTimeout(r, 10));
  await new Promise(r => setTimeout(r, 30));
  const type = (id, value) => {
    const box = document.getElementById(id);
    box.value = value;
    box.dispatchEvent(new window.Event('input', { bubbles: true }));
  };
  return { window, document, type, scrolled, text: id => document.getElementById(id).textContent };
}

test('home: ledger and library filter, search, empty state and reset', { skip }, async () => {
  const { document, type, text } = await openHome();
  assert.equal(document.querySelectorAll('.claim-card').length, 20);
  assert.equal(document.querySelectorAll('.paper-card').length, 35);

  const t4 = document.querySelector('[data-tier-filter="T4"]');
  t4.click();
  assert.equal(t4.getAttribute('aria-pressed'), 'true');
  assert.equal(document.querySelector('[data-tier-filter="ALL"]').getAttribute('aria-pressed'), 'false');
  type('claims-search', 'benchmark_efficiency.py'); // the box promises a search over scripts
  assert.match(text('claims-count'), /^Showing 1 of 20/);

  type('claims-search', 'zzz <b>');
  assert.match(text('claims-grid'), /No claims match/);
  document.querySelector('#claims-grid [data-reset]').click();
  assert.match(text('claims-count'), /^Showing 20 of 20/);
  assert.equal(document.querySelector('[data-tier-filter="ALL"]').getAttribute('aria-pressed'), 'true');

  for (const btn of document.querySelectorAll('[data-group-filter]')) {
    btn.click();
    const promised = Number(btn.textContent.match(/\((\d+)\)/)[1]);
    assert.equal(document.querySelectorAll('.paper-card').length, promised, btn.textContent);
  }
  document.querySelector('[data-group-filter="ALL"]').click();
  type('catalog-search', 'mobius');
  assert.equal(document.querySelectorAll('.paper-card').length, 2); // the titles say "Möbius"
});

test('home: without WebGL the stills show and every slider still drives its readout', { skip }, async () => {
  const { document, type, text } = await openHome();
  for (const host of document.querySelectorAll('[data-scene]')) assert.equal(host.dataset.state, 'fallback');
  assert.match(text('readout-mobius'), /^k = 1 /);
  type('ctrl-mobius-twist', '2');
  assert.match(text('readout-mobius'), /^k = 2 .*Orientable/);
  type('ctrl-palatini-efolds', '60');
  assert.match(text('readout-palatini'), /^N = 60 /);
  type('ctrl-seam-sigma', '0.6');
  assert.match(text('readout-seam'), /0\.60 \| Off-axis/);
});

test('home: one missing data file is reported and leaves the other lists alone', { skip }, async () => {
  const { document, text } = await openHome({ failing: ['data/claims.json'] });
  assert.match(text('claims-grid'), /could not be loaded/);
  assert.equal(text('claims-count'), 'Not loaded');
  assert.equal(document.querySelectorAll('.paper-card').length, 35);
  assert.equal(document.querySelectorAll('.timeline-step').length, 6);
});

test('home: a link to a late section returns to it once the lists have loaded', { skip }, async () => {
  assert.deepEqual((await openHome({ hash: '#pipeline' })).scrolled, ['pipeline']);
  assert.deepEqual((await openHome()).scrolled, []);
});

test('home: the theme button remembers the choice', { skip }, async () => {
  const { document, window } = await openHome();
  const btn = document.getElementById('theme-toggle');
  btn.click();
  const chosen = document.documentElement.dataset.theme;
  assert.equal(window.localStorage.getItem('acs-theme'), chosen);
  assert.match(btn.getAttribute('aria-label'), new RegExp(`currently ${chosen}`));
  btn.click();
  assert.notEqual(document.documentElement.dataset.theme, chosen);
});

test('home: 3D scenes start, label themselves, and leave vertical swipes to the page', { skip }, async () => {
  // Real vendored three.js with only the WebGL renderer replaced.
  const three = pathToFileURL(join(siteDir, 'vendor/three/three.module.js')).href;
  const orbit = pathToFileURL(join(siteDir, 'vendor/three/addons/controls/OrbitControls.js')).href;
  const fake = 'data:text/javascript,' + encodeURIComponent(`export * from ${JSON.stringify(three)};
    export class WebGLRenderer { constructor() { this.domElement = document.createElement('canvas'); globalThis.renderers.push(this); this.frames = 0; }
      setPixelRatio() {} setSize() {} setClearColor() {} render() { this.frames++; } }`);
  const hooks = registerHooks({
    resolve(spec, ctx, next) {
      if (spec === 'three') return { url: ctx.parentURL?.startsWith('file:') ? fake : three, shortCircuit: true, format: 'module' };
      if (spec.startsWith('three/addons/')) return { url: orbit, shortCircuit: true, format: 'module' };
      return next(spec, ctx);
    },
  });
  globalThis.renderers = [];
  globalThis.ResizeObserver = globalThis.IntersectionObserver = class { observe() {} };
  const frames = [];
  globalThis.requestAnimationFrame = f => frames.push(f);
  try {
    const { document, type } = await openHome();
    for (let i = 0; i < 100 && globalThis.renderers.length < 3; i++) await new Promise(r => setTimeout(r, 10));
    for (const host of document.querySelectorAll('[data-scene]')) {
      assert.equal(host.dataset.state, 'running', host.dataset.scene);
      const canvas = host.querySelector('canvas');
      assert.equal(canvas.style.touchAction, 'pan-y');
      assert.ok(canvas.getAttribute('aria-label').length > 20);
    }
    const before = globalThis.renderers.map(r => r.frames);
    for (const id of ['ctrl-mobius-twist', 'ctrl-palatini-xi', 'ctrl-seam-relief']) type(id, '2');
    globalThis.renderers.forEach((r, i) => assert.ok(r.frames > before[i], `scene ${i} redraws when its slider moves`));
    frames.shift()(0);
    assert.equal(frames.length, 1, 'one shared animation loop');
  } finally {
    hooks.deregister();
  }
});

test('q-plane simulator: runs on the vendored three.js, and without WebGL keeps its model alive', { skip }, async () => {
  const html = await readFile(join(built, 'visualizations/acs_q_plane_confinement_simulator.html'), 'utf8');
  const { imports } = JSON.parse(html.match(/<script type="importmap">([\s\S]*?)<\/script>/)[1]);
  const base = pathToFileURL(join(built, 'visualizations/')).href;
  const hooks = registerHooks({
    resolve(spec, ctx, next) {
      if (spec === 'three') return { url: new URL(imports.three, base).href, format: 'module', shortCircuit: true };
      if (spec.startsWith('three/addons/')) return { url: new URL(imports['three/addons/'] + spec.slice(13), base).href, format: 'module', shortCircuit: true };
      return next(spec, ctx);
    },
  });
  const window = new dom.Window({ url: 'https://example.test/visualizations/q.html', settings: { disableJavaScriptFileLoading: true } });
  const { document } = window;
  document.write(html.replace(/<script[\s\S]*?<\/script>/g, ''));
  window.HTMLCanvasElement.prototype.getContext = type => (type === '2d' ? ctx2d : null);
  const frames = [];
  Object.assign(globalThis, { window, document, requestAnimationFrame: f => frames.push(f), self: window });
  const quiet = console.error;
  console.error = () => {}; // three reports the missing WebGL context itself
  try {
    await import('data:text/javascript;base64,' + Buffer.from(html.match(/<script type="module">([\s\S]*?)<\/script>/)[1]).toString('base64'));
  } finally {
    console.error = quiet;
  }
  const step = n => { for (let i = 0; i < n; i++) frames.shift()?.(performance.now()); };
  const text = id => document.getElementById(id).textContent;
  step(3);
  assert.equal(document.getElementById('no-webgl').hidden, false);
  assert.notEqual(text('phase-status'), '—');
  assert.equal(text('distance-b-val'), '6.0');
  const before = text('tension-clean');
  const d = document.getElementById('distance-slider');
  d.value = '12';
  d.dispatchEvent(new window.Event('input', { bubbles: true }));
  step(3);
  assert.notEqual(text('tension-clean'), before);
  for (const btn of document.querySelectorAll('button')) {
    btn.click();
    step(2);
  }
  for (const box of document.querySelectorAll('input[type="checkbox"]')) {
    box.click();
    step(2);
  }
  for (const input of document.querySelectorAll('input[type="range"], select')) assert.ok(input.labels.length || document.querySelector(`label[for="${input.id}"]`), `${input.id} has no label`);
  hooks.deregister();
});

test('framing simulator: every control updates its readout', { skip }, async () => {
  const html = await readFile(join(built, 'visualizations/mobius_screw_framing_transformer.html'), 'utf8');
  const window = new dom.Window({ url: 'https://example.test/visualizations/m.html', settings: { disableJavaScriptFileLoading: true } });
  const { document } = window;
  document.write(html.replace(/<script[\s\S]*?<\/script>/g, ''));
  window.HTMLCanvasElement.prototype.getContext = () => ctx2d;
  const frames = [];
  Object.assign(globalThis, { window, document, getComputedStyle: el => window.getComputedStyle(el), devicePixelRatio: 1,
    MutationObserver: window.MutationObserver, matchMedia: q => window.matchMedia(q), requestAnimationFrame: f => frames.push(f) });
  for (const [, code] of html.matchAll(/<script>([\s\S]*?)<\/script>/g)) new Function(code)();
  const step = () => { for (const f of frames.splice(0)) f(performance.now()); };
  const text = id => document.getElementById(id).textContent;
  const set = (id, value) => {
    const input = document.getElementById(id);
    input.value = value;
    input.dispatchEvent(new window.Event('input', { bubbles: true }));
    step();
  };
  assert.equal(text('r-sl'), '−2.000000');
  const twist = text('r-tw');
  set('s-cwf', '0.6');
  assert.notEqual(text('r-tw'), twist);
  assert.match(text('r-sl'), /^−(2\.0000|1\.9999)/);
  const throat = document.getElementById('t-throat');
  throat.click(); step();
  assert.equal(throat.getAttribute('aria-pressed'), 'true');
  assert.equal(text('v-tube'), '0.970');
  set('s-tube', '0.3'); // moving the slider away has to release the button
  assert.equal(throat.getAttribute('aria-pressed'), 'false');
  for (const id of ['t-frame', 't-spin']) {
    const b = document.getElementById(id);
    const was = b.getAttribute('aria-pressed');
    b.click();
    assert.notEqual(b.getAttribute('aria-pressed'), was);
  }
});
