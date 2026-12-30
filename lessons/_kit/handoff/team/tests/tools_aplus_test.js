// Tool audit leftovers (A+ and text size, Start again), in the A+ lesson player:
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/tools_aplus_test.js PORT
//   options: ONLY=key,key (some tools)   SHOTS=dir (z1 / z2 screenshots, deviceScaleFactor 2)   JOBS=4 (browsers at once)
// 1. Small text: the protractor and the equal groups tool have no visible label under 16 px at normal size, and their
//    smallest label grows with A+ (in their A+ place at 1366 x 768 and 1920 x 1080, and in a floating window).
// 2. The times chart at A+ x2 fits without scrolling (A+ layout and a floating window), its numbers at least 16 px.
// 3. Every kit tool, opened at its A+ place at 1366 x 768, then A+ pressed twice:
//    - nothing scrolls (the picture, the tool, its tab, band or split);
//    - the picture grows (at least 8%), unless it already fills its room's height or width and that room is as big as
//      the screen allows (a full-height tab or split, or a band as wide as the stage): then it must not shrink by more
//      than 6% (the bigger header). Those tools are listed as "bound by the screen". A tool that already scrolls at
//      normal size (its readable-text floor needs more than a 1366 x 768 band) only has to fit at A+ x2 (listed too).
//    - no console errors.
// 4. Start again in the place value tools (place value chart, base-ten blocks, arrow cards, hundreds tens and ones,
//    decimal grid, column methods): after header changes, typed values, bubble actions, drags on the picture and
//    Show answer, Start again brings back exactly the start: the model, the picture, the header, the note, no
//    selection, no open bubble, no lit digit.
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2);
const PORT = +(argv.find(a => /^\d+$/.test(a)) || 8991);
const BASE = `http://127.0.0.1:${PORT}/`;
const LESSON = 'lessons/g3-6-times-table-and-division-facts/index.html';
const ONLY = process.env.ONLY ? process.env.ONLY.split(',') : null;
const SHOTS = process.env.SHOTS || null;
const JOBS = +(process.env.JOBS || 4);
if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });
let passes = 0, fails = 0; const failList = [], info = [];
const ok = (c, m) => { if (c) passes++; else { fails++; failList.push(m); console.log('  FAIL', m); } };

async function open(b, o = {}) {
  const ctx = await b.newContext({ viewport: { width: o.W || 1366, height: o.H || 768 }, deviceScaleFactor: SHOTS ? 2 : 1 });
  await ctx.addInitScript(layout => {
    try { if (!sessionStorage.getItem('apInit')) { localStorage.clear(); sessionStorage.setItem('apInit', '1'); }
      localStorage.setItem('awsajPlayer:layout', layout); localStorage.setItem('awsajPlayer:toolTips', '0'); } catch (e) { }
  }, o.layout || 'aplus');
  const p = await ctx.newPage();
  p.errs = [];
  p.on('console', m => { if (m.type() === 'error') p.errs.push(m.text()); });
  p.on('pageerror', e => p.errs.push(String(e)));
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await p.goto(BASE + LESSON);
  await p.waitForFunction(aplus => window.AwsajTK && window.AwsajPlayer && (!aplus || (window.AwsajAplus && window.AwsajAplus.ready)), (o.layout || 'aplus') === 'aplus', { timeout: 30000 });
  await p.waitForTimeout(400);
  return { ctx, p };
}
// open a tool the way a teacher does (A+: the Tools menu; classic: the player's tool, a floating window)
async function tool(p, k) {
  await p.evaluate(k => { if (window.AwsajAplus && window.AwsajAplus.openTool) window.AwsajAplus.openTool(k); else window.AwsajTK.open(k, { k }); }, k);
  await p.waitForFunction(k => window.AwsajTK.live().some(x => x.def === window.AwsajTK.defs[k] && x.root.isConnected), k, { timeout: 8000 });
  await p.waitForTimeout(700);
}
// press the tool's own A+ (or A-) button n times
async function zoom(p, k, n, minus) {
  for (let i = 0; i < n; i++) {
    await p.evaluate(([k, minus]) => { const c = window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs[k]); const b = (c.win || c.root).querySelector(minus ? '.ph .zm, .wyzo' : '.ph .zp, .wyzi'); b.click(); }, [k, !!minus]);
    await p.waitForTimeout(450);
  }
  await p.waitForTimeout(400);
}
// the picture, its room, scrolling, the smallest text and where the tool is
function measure(p, k) {
  return p.evaluate(k => {
    const c = window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs[k]); if (!c) return null;
    const svg = c.svg(), r = (svg || c.v.pic).getBoundingClientRect(), h = c.v.host.getBoundingClientRect(), headH = c.v.head.offsetHeight || 0;
    let scroll = c.root.classList.contains('wy-tall') ? 'wy-tall' : '';
    for (let e = c.root; e && e !== document.body; e = e.parentElement) {
      const cs = getComputedStyle(e);
      if (/(auto|scroll)/.test(cs.overflowY + cs.overflowX) && (e.scrollHeight > e.clientHeight + 2 || e.scrollWidth > e.clientWidth + 2)) scroll = scroll || ('scrolls: ' + (e.id || e.className));
    }
    const pr = c.root.parentElement; if (!scroll && pr && pr.scrollHeight > pr.clientHeight + 2 && getComputedStyle(pr).overflowY !== 'visible') scroll = 'tool taller than its window';
    const texts = [];
    c.root.querySelectorAll('*').forEach(el => {
      if (![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return;
      const rr = el.getBoundingClientRect(); if (!rr.width || !rr.height) return;
      const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0 || el.closest('[hidden]')) return;
      let fs = parseFloat(cs.fontSize);
      if (el instanceof SVGElement) { const m = el.getScreenCTM(); fs *= m ? Math.hypot(m.a, m.b) : 1; }
      texts.push([+fs.toFixed(1), el.textContent.trim().slice(0, 24)]);
    });
    texts.sort((a, b) => a[0] - b[0]);
    const pane = c.win && c.win.closest('.appane') ? 'tab' : c.win && c.win.closest('#apStHost, .st-host, [class*="st-"]') ? 'stage' : c.win && c.win.parentElement === document.body ? 'window' : 'other';
    return { w: r.width, h: r.height, rw: h.width, rh: h.height - headH, z: c.z, scroll, min: texts[0] || [99, ''], small: texts.filter(t => t[0] < 16).map(t => t[0] + ' "' + t[1] + '"'), pane,
      stageW: window.AwsajAplus && document.getElementById('apStage') ? 0 : 0, side: c.root.classList.contains('wy-side') };
  }, k);
}
async function shot(p, name) { if (!SHOTS) return; await p.screenshot({ path: path.join(SHOTS, name + '.png') }); }

// ---------------------------------------------------------------- 1. small text: protractor, equal groups
async function smallText(b) {
  console.log('1. Small text: protractor and equal groups');
  for (const [W, H] of [[1366, 768], [1920, 1080]]) for (const k of ['protractor', 'equalgroups']) {
    const { ctx, p } = await open(b, { W, H });
    await tool(p, k);
    const a = await measure(p, k);
    await shot(p, `text_${k}_${W}_z1`);
    await zoom(p, k, 2);
    const z = await measure(p, k);
    await shot(p, `text_${k}_${W}_z2`);
    ok(a && !a.small.length, `${k} ${W}: no text under 16 px at normal size (${a && a.small.join(', ')})`);
    ok(a && z && z.min[0] >= a.min[0] * 1.15 - 0.2, `${k} ${W}: the smallest text grows with A+ x2 (${a && a.min[0]} -> ${z && z.min[0]} px)`);
    ok(z && !z.scroll, `${k} ${W}: no scroll at A+ x2 (${z && z.scroll})`);
    ok(!p.errs.length, `${k} ${W}: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
    await ctx.close();
  }
  // a floating window (classic layout)
  for (const k of ['protractor', 'equalgroups']) {
    const { ctx, p } = await open(b, { layout: 'classic' });
    await tool(p, k);
    const a = await measure(p, k); await zoom(p, k, 2); const z = await measure(p, k);
    await shot(p, `text_${k}_window_z2`);
    ok(a && !a.small.length, `${k} window: no text under 16 px (${a && a.small.join(', ')})`);
    ok(a && z && z.min[0] >= a.min[0] * 1.15 - 0.2, `${k} window: the smallest text grows with A+ x2 (${a && a.min[0]} -> ${z && z.min[0]} px)`);
    ok(z && !z.scroll, `${k} window: no scroll at A+ x2 (${z && z.scroll})`);
    await ctx.close();
  }
}

// ---------------------------------------------------------------- 2. the times chart at A+ x2
async function timesChart(b) {
  console.log('2. Times chart at A+ x2');
  for (const o of [{ layout: 'aplus', W: 1366, H: 768 }, { layout: 'aplus', W: 1920, H: 1080 }, { layout: 'classic', W: 1366, H: 768 }]) {
    const { ctx, p } = await open(b, o);
    await tool(p, 'multchart');
    await zoom(p, 'multchart', 2);
    const z = await measure(p, 'multchart');
    await shot(p, `multchart_${o.layout}_${o.W}_z2`);
    const inside = await p.evaluate(() => { const c = window.AwsajTK.live().find(x => x.def.key === 'multchart'), r = c.svg().getBoundingClientRect(), w = (c.win || c.root).getBoundingClientRect();
      return r.top >= w.top - 1 && r.bottom <= w.bottom + 1 && r.left >= w.left - 1 && r.right <= w.right + 1 && r.bottom <= innerHeight; });
    const tag = `times chart ${o.layout} ${o.W}`;
    ok(z && !z.scroll, `${tag}: no scroll at A+ x2 (${z && z.scroll})`);
    ok(inside, `${tag}: the whole chart shows inside its window`);
    ok(z && z.min[0] >= 16, `${tag}: its numbers stay readable, at least 16 px (${z && z.min[0]} "${z && z.min[1]}")`);
    await ctx.close();
  }
}

// ---------------------------------------------------------------- 3. every tool: A+ grows the picture, no scroll
async function everyTool(b) {
  console.log('3. Every tool: A+ x2 grows the picture and nothing scrolls (1366 x 768, A+ places)');
  const { ctx: c0, p: p0 } = await open(b);
  let keys = await p0.evaluate(() => { const D = window.AwsajTK.defs, seen = new Set(); return Object.keys(D).filter(k => { const d = D[k]; if (seen.has(d)) return false; seen.add(d); return k === d.key; }); });
  await c0.close();
  keys = keys.filter(k => k !== 'position');                  // Position opens Position scene (Tim, 13 Dec: one tool), which is played under its own name
  keys = keys.map(k => k === 'grid' ? 'areatiles' : k);       // grid with no size is the whole-slide paper: the kit tool is area tiles
  if (ONLY) keys = keys.filter(k => ONLY.includes(k));
  const bound = [], shrunk = [], Q = keys.slice();
  const one = async k => {
    const { ctx, p } = await open(b);
    try {
      await tool(p, k);
      const a = await measure(p, k); await shot(p, `${k}_z1`);
      await zoom(p, k, 2);
      const z = await measure(p, k); await shot(p, `${k}_z2`);
      const g = Math.sqrt((z.w * z.h) / (a.w * a.h));
      const full = (z.h >= z.rh - 4 || z.w >= z.rw - 4);
      ok(!z.scroll, `${k}: no scroll at A+ x2 (${z.scroll})`);
      if (g >= 1.08) ok(true, '');
      else {
        // a tool that already scrolls at normal size (its readable-text floor is taller than a 1366 x 768 band) fits its room at A+ x2
        if (full && a.scroll) shrunk.push(`${k} (x${g.toFixed(2)}: scrolls at normal size, fits at A+ x2)`);
        ok(full && (g >= 0.94 || !!a.scroll), `${k}: the picture grows with A+ x2 (x${g.toFixed(2)}: ${a.w | 0}x${a.h | 0} -> ${z.w | 0}x${z.h | 0} in a ${z.rw | 0}x${z.rh | 0} room)`);
        if (full && !a.scroll) bound.push(`${k} (x${g.toFixed(2)}, ${z.h >= z.rh - 4 ? 'as tall' : 'as wide'} as its ${z.pane} allows)`);
      }
      ok(!p.errs.length, `${k}: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
      console.log(`  ${k.padEnd(16)} x${g.toFixed(2)} ${a.w | 0}x${a.h | 0} -> ${z.w | 0}x${z.h | 0} (room ${z.rw | 0}x${z.rh | 0}, ${z.pane}${z.side ? ', header beside' : ''})${z.scroll ? ' SCROLL' : ''}`);
    } catch (e) { ok(false, `${k}: opens and zooms (${String(e).slice(0, 160)})`); }
    await ctx.close();
  };
  await Promise.all(Array.from({ length: JOBS }, async () => { while (Q.length) await one(Q.shift()); }));
  if (shrunk.length) info.push(`Already scroll at normal size at 1366 x 768 (readable-text floor); at A+ x2 they fit without scrolling: ${shrunk.sort().join('; ')}`);
  if (bound.length) info.push(`Bound by the screen at 1366 x 768 (the picture already fills its room; no scroll): ${bound.sort().join('; ')}`);
}

// ---------------------------------------------------------------- 4. Start again in the place value tools
const PV = ['pvchart', 'base10', 'arrowcards', 'bundles', 'decimalgrid', 'column'];
async function startAgain(b) {
  console.log('4. Start again in the place value tools');
  for (const k of PV.filter(k => !ONLY || ONLY.includes(k))) {
    const { ctx, p } = await open(b);
    await tool(p, k);
    const snap = () => p.evaluate(k => { const c = window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs[k]);
      return { model: JSON.stringify(Object.assign({}, c.s, { ink: undefined, fresh: undefined })), picture: c.v.box.innerHTML.replace(/ class="[^"]*\bfresh\b[^"]*"/g, ''), header: c.v.vals.innerText.replace(/\s+/g, ' '),
        heads: c.v.head.innerText, note: c.v.note.innerText, sel: JSON.stringify(c.sel || null), bubble: String(document.querySelectorAll('.wy-bub').length), lit: String(c.hl == null ? null : c.hl) }; }, k);
    const a = await snap();
    // header: steppers, segments, fields; typed values; bubble actions on the picture
    await p.evaluate(async k => {
      const sleep = ms => new Promise(r => setTimeout(r, ms)), T = window.AwsajTK, c = T.live().find(x => x.def === T.defs[k]);
      for (const bt of [...c.v.head.querySelectorAll('button'), ...c.v.vals.querySelectorAll('.wy-right button:not([data-t]), .wy-fields button')].slice(0, 12)) { bt.click(); await sleep(60); T.closePops(); }
      if (c.def.edit) for (const ek of Object.keys(c.def.edit)) { try { const ed = c.def.edit[ek](c); c.save(); if (ed.ok && ed.ok(ed.dot ? 3.4 : 7) === false) c.hist.pop(); c.draw(); } catch (e) { } }
      for (let i = 0; i < 6; i++) {
        const ps = [...c.v.box.querySelectorAll(c.def.parts || '[data-x]')], el = ps[(i * 7) % Math.max(1, ps.length)]; if (!el || !c.def.tap) break;
        try { c.def.tap(c, el, el.getBoundingClientRect()); } catch (e) { } await sleep(80);
        const bb = [...document.querySelectorAll('.wy-bub button')].filter(x => !x.dataset.v && !x.dataset.c && !/colou?r/i.test(x.textContent));
        if (bb.length) bb[i % bb.length].click(); await sleep(80);
      }
      T.closePops();
    }, k);
    // drags and taps with the pointer, a digit lit (base-ten blocks), Show answer, and a bubble left open
    const box = await p.evaluate(k => { const c = window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs[k]), r = c.v.box.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; }, k);
    const P = (fx, fy) => [box.x + box.w * fx, box.y + box.h * fy];
    for (const [f0, f1] of [[[0.2, 0.4], [0.5, 0.4]], [[0.5, 0.45], [0.2, 0.45]], [[0.8, 0.4], [0.8, 0.95]]]) {
      const [x0, y0] = P(...f0), [x1, y1] = P(...f1);
      await p.mouse.move(x0, y0); await p.mouse.down(); for (let i = 1; i <= 8; i++) await p.mouse.move(x0 + (x1 - x0) * i / 8, y0 + (y1 - y0) * i / 8); await p.mouse.up(); await p.waitForTimeout(200);
    }
    await p.evaluate(k => { const c = window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs[k]); const d = c.v.box.querySelector('[data-dig]'); if (d && c.def.tap) c.def.tap(c, d, d.getBoundingClientRect());
      const eye = c.v.bar.querySelector('[data-t="eye"]:not([hidden])'); if (eye) eye.click(); window.AwsajTK.closePops(); }, k);
    await p.waitForTimeout(200);
    const m = await snap();
    ok(Object.keys(a).some(x => a[x] !== m[x]), `${k}: the moves changed the tool (so Start again has something to undo)`);
    // Start again: a real press of the bottom bar's button (an open bubble is closed by the press)
    await p.evaluate(k => { const c = window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs[k]); c.v.bar.querySelector('[data-t="reset"]').click(); }, k);
    await p.waitForTimeout(450);
    const z = await snap();
    const diff = Object.keys(a).filter(x => a[x] !== z[x]);
    ok(!diff.length, `${k}: Start again brings back the start (${diff.map(x => x + ': ' + String(a[x]).slice(0, 80) + ' != ' + String(z[x]).slice(0, 80)).join('; ')})`);
    // Undo sits behind the gear (Tim, 4 Dec): open the gear's panel, press Undo there
    const undo = await p.evaluate(k => { const c = window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs[k]); c.v.bar.querySelector('[data-t="gear"]').click(); c.v.gear.querySelector('[data-t="undo"]').click(); return JSON.stringify(c.s); }, k);
    ok(undo !== a.model, `${k}: Undo after Start again brings the work back`);
    ok(!p.errs.length, `${k}: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
    await shot(p, `startagain_${k}`);
    await ctx.close();
  }
}

(async () => {
  const t0 = Date.now();
  const b = await chromium.launch();
  try {
    if (!ONLY || ONLY.some(k => ['protractor', 'equalgroups'].includes(k))) await smallText(b);
    if (!ONLY || ONLY.includes('multchart')) await timesChart(b);
    await everyTool(b);
    await startAgain(b);
  } finally { await b.close(); }
  info.forEach(x => console.log('INFO', x));
  console.log(`\n${passes} passed, ${fails} failed (${Math.round((Date.now() - t0) / 1000)} s)`);
  if (fails) { console.log(failList.map(x => ' - ' + x).join('\n')); process.exit(1); }
})();
