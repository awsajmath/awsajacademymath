// Slide fill (ON by default, off with fill=0; player.js fillSlide; Tim, 4 Dec, SPED_ELL_DECISIONS "Slide size fix"): checks and screenshots.
//   node lessons/_kit/handoff/team/tests/slide_fill_pilot_test.js [PORT] [--lessons=a,b] [--per-grade=N] [--shots=<dir>]
// No PORT: the lessons are opened from disk (file://), no server needed.
// For each lesson (default: the 7 pilot lessons, one per grade; --per-grade=N adds N more per grade, spread across the list),
// at 1366 x 768 and 1920 x 1080, every slide, with the default (fill on):
//  - nothing is cut off or covered: the content (text, pictures, answer boxes) is inside the slide (0..1600 x 0..900), below
//    the bar, and on grid slides inside its own box; the prompt-only work box is inside the slide
//  - the switch: with fill=0 no slide has a .fillarea (the slides as they were)
// --shots=<dir>: before / after screenshots (1366 x 768, guide closed): every G2 Compare numbers to 1,000 slide, 2 per other lesson.
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2);
const arg = (k, d) => { const a = argv.find(x => x.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const PORT = argv.find(a => /^\d+$/.test(a));
const ROOT = path.resolve(__dirname, '../../../../..');
const BASE = PORT ? `http://127.0.0.1:${PORT}/` : 'file://' + ROOT + '/';
const PILOT = ['pk-match-objects', 'k-count-objects', 'g1-recognise-tens-and-ones', 'g2-compare-numbers-to-1000', 'g3-add-up-to-two-4-digit-numbers-no-exchange', 'g4-multiply-a-2-digit-number-by-a-2-digit-number', 'g5-the-mean']
  .map(l => fs.existsSync(path.join(ROOT, 'lessons', l, 'index.html')) ? l : null);
const ALL = fs.readdirSync(path.join(ROOT, 'lessons')).filter(d => /^(pk|k|g\d)-/.test(d) && fs.existsSync(path.join(ROOT, 'lessons', d, 'index.html'))).sort();
// a missing pilot name: the grade's first lesson
const GR = ['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5'];
PILOT.forEach((l, i) => { if (!l) PILOT[i] = ALL.find(x => x.startsWith(GR[i] + '-')); });
let LESSONS = arg('lessons', '') ? arg('lessons').split(',') : PILOT.slice();
const per = +arg('per-grade', 0);
if (per) GR.forEach(g => { const L = ALL.filter(x => x.startsWith(g + '-')); for (let i = 1; i <= per; i++) LESSONS.push(L[Math.floor(i * L.length / (per + 1))]); });
LESSONS = [...new Set(LESSONS)];
const SHOTS = arg('shots', null);

let passes = 0, fails = 0; const failList = [];
const ok = (c, m) => { if (c) passes++; else { fails++; failList.push(m); console.log('  FAIL', m); } };

async function page(b, W, H) {
  const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await ctx.addInitScript(() => { try { localStorage.clear(); } catch (e) { } });
  const p = await ctx.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message)); return p;
}
async function open(p, L, n, fill) {
  await p.goto('about:blank');
  await p.goto(`${BASE}lessons/${L}/index.html#slide=${n}${fill ? '' : '&fill=0'}`, { waitUntil: 'load' });   // fill is the default
  await p.waitForTimeout(500);
  await p.evaluate(() => document.fonts && document.fonts.ready);
  await p.waitForTimeout(150);
}
async function guideShut(p) { if (await p.evaluate(() => document.body.classList.contains('guideopen'))) { await p.keyboard.press('g'); await p.waitForTimeout(700); } }

// runs in the page: the slide that is on now, every way it could be cut off or covered
function check() {
  const stage = document.getElementById('stage'), sec = stage.querySelector('section.on');
  const t = stage.getBoundingClientRect(), k = t.width / 1600;
  const R = r => ({ x0: (r.left - t.left) / k, y0: (r.top - t.top) / k, x1: (r.right - t.left) / k, y1: (r.bottom - t.top) / k });
  const SKIP = '.badge, .wtag, .answer, template, style, script, .fillwork, .enrbadge, .bar';
  const ink = [];
  const tw = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT);
  for (let n = tw.nextNode(); n; n = tw.nextNode()) {
    if (!n.nodeValue.trim()) continue; const p = n.parentElement; if (!p || p.closest(SKIP) || p.closest('svg')) continue;
    if (getComputedStyle(p).display === 'none' || p.closest('[hidden]')) continue;
    const rg = document.createRange(); rg.selectNodeContents(n); [...rg.getClientRects()].forEach(r => r.width && ink.push({ r: R(r), el: p, t: n.nodeValue.trim().slice(0, 30) }));
  }
  sec.querySelectorAll('img, svg, .sbox').forEach(e => { if (e.closest(SKIP) || (e.tagName.toLowerCase() === 'svg' && e.parentElement.closest('svg'))) return;
    const r = e.getBoundingClientRect(); if (r.width > 1) ink.push({ r: R(r), el: e, t: e.tagName }); });
  const bar = sec.querySelector('.bar'), bb = bar ? R(bar.getBoundingClientRect()) : null;
  const probs = [];
  const E = 3;   // slide px of slack
  ink.forEach(i => {
    if (i.r.x0 < -E || i.r.y0 < -E || i.r.x1 > 1600 + E || i.r.y1 > 900 + E) probs.push(`off the slide: "${i.t}"`);
    if (bb && i.r.y0 < bb.y1 - E && i.r.y1 > bb.y0 + E) probs.push(`under the bar: "${i.t}"`);
    const cell = i.el.closest('.fillcell');
    if (cell) { const c = R(cell.getBoundingClientRect()); if (i.r.x0 < c.x0 - E || i.r.x1 > c.x1 + E || i.r.y0 < c.y0 - E || i.r.y1 > c.y1 + E) probs.push(`out of its box: "${i.t}"`); }
  });
  const w = sec.querySelector('.fillwork'); if (w) { const r = R(w.getBoundingClientRect()); if (r.y1 > 900 + E || r.y0 < (bb ? bb.y1 : 0) || r.y1 - r.y0 < 0) probs.push('work space off the slide');
    if (w.classList.contains('fillgrid') && (r.x1 - r.x0 < 700 || r.y1 - r.y0 < 200)) probs.push(`grid paper too small (${Math.round(r.x1 - r.x0)} x ${Math.round(r.y1 - r.y0)})`);
    if (w.classList.contains('fillgrid') && Math.abs(((r.x1 - r.x0) - 4) % 56) > 2 && Math.abs(((r.x1 - r.x0) - 4) % 56 - 56) > 2) probs.push('grid paper not whole squares'); }
  // overlap between the problem and the badge
  const pb = sec.querySelector(':scope > .badge.pb');
  if (pb) { const b = R(pb.getBoundingClientRect()); ink.forEach(i => { if (i.r.x0 < b.x1 && i.r.x1 > b.x0 && i.r.y0 < b.y1 && i.r.y1 > b.y0) probs.push(`covers the badge: "${i.t}"`); }); }
  const z = sec.querySelector('.fillin');
  return { sec: sec.dataset.sec, own: /^(chart|finish)$/.test(sec.dataset.ms || '') || /^(Title|Homework|Where we are)$/.test(sec.dataset.sec), probs: [...new Set(probs)].slice(0, 4), filled: !!sec.querySelector('.fillarea'), zoom: z ? +(+z.style.zoom || 1).toFixed(2) : null };
}

async function run() {
  const b = await chromium.launch();
  if (SHOTS) {
    fs.mkdirSync(SHOTS, { recursive: true });
    const p = await page(b, 1366, 768);
    for (const L of PILOT) {
      await open(p, L, 1, false);
      const n = await p.evaluate(() => document.querySelectorAll('#stage section').length);
      const kinds = await p.evaluate(() => [...document.querySelectorAll('#stage section')].map(s => {
        const bt = (s.querySelector('.bar span') || {}).textContent || '';
        return (/extra/i.test(bt) ? 'Extra' : s.dataset.sec + (/answers/i.test(bt) ? ' answers' : '')) + (s.querySelector('.prompt') && !s.querySelector('.pvis, .frame, .bignum') ? ' prompt-only' : '');
      }));
      // all slides of G2 Compare numbers to 1,000; for the others 2: the You Do list and an Extra Practice (a prompt-only one first)
      const firstOf = xs => { for (const x of xs) { const i = kinds.findIndex(k => k === x); if (i > 0) return i + 1; } return 0; };
      const pick = L === 'g2-compare-numbers-to-1000' ? kinds.map((_, i) => i + 1).slice(1) :
        [firstOf(['You Do']), firstOf(['Extra prompt-only', 'I Do prompt-only', 'We Do prompt-only', 'Extra', 'Exit'])].filter(Boolean);
      for (const s of pick) for (const f of [false, true]) {
        await open(p, L, s, f); await guideShut(p);
        await p.screenshot({ path: path.join(SHOTS, `${L}-s${String(s).padStart(2, '0')}-${f ? 'after' : 'before'}.png`) });
      }
    }
    await b.close(); return;
  }
  for (const [W, H] of [[1366, 768], [1920, 1080]]) {
    const p = await page(b, W, H);
    console.log(`${W}x${H}: ${LESSONS.length} lessons`);
    for (const L of LESSONS) {
      await open(p, L, 1, true);
      const n = await p.evaluate(() => document.querySelectorAll('#stage section').length);
      let grow = [];
      for (let s = 2; s <= n; s++) {
        await open(p, L, s, true);
        const r = await p.evaluate(check);
        ok(r.filled || r.own, `${W} ${L} slide ${s} (${r.sec}): fill on`)      /* the Advanced Practice charts, Homework and Where we are have their own layout (player.js fillSlide) */;
        ok(!r.probs.length, `${W} ${L} slide ${s} (${r.sec}): ${r.probs.join('; ')}`);
        if (r.zoom) grow.push(r.zoom);
      }
      ok(!p.errs.length, `${W} ${L}: page errors ${p.errs.slice(0, 2).join(' | ')}`); p.errs = [];
      if (W === 1366) console.log(`  ${L}: ${n} slides, slide zoom ${Math.min(...grow)}..${Math.max(...grow)}`);
      // the switch: off with fill=0
      if (W === 1366) { await open(p, L, 2, false); ok(await p.evaluate(() => !document.querySelector('.fillarea') && !document.body.classList.contains('fill')), `${L}: fill off with fill=0`); }
    }
  }
  await b.close();
  console.log(`${passes} passed, ${fails} failed`);
  if (fails) { console.log(failList.slice(0, 40).join('\n')); process.exitCode = 1; }
}
run();
