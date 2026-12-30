/* Magic color fills (Tim, 10 Dec, handoff/PLAN.md S13; lessons/player/magic.js partFill, player.js inkFillAt):
   - pictures: a tap fills only the closed part under the finger, inside its outline, the outline on top. Scripted taps
     (up to 3 per picture) on every picture of 13 lessons, K to G4 (297 pictures): no fill is crossed by a line running
     edge to edge (a fraction circle's spokes, an area grid, a fraction bar's cuts). A ten rod still fills whole.
   - counters on a plate (Tim, option B): a tap on the plate fills only the open space tapped, not under the counters
   - pen shapes on a slide: a circle, a rough square, a circle with a small gap and a ring round a plate of counters fill;
     an open C does not; every fill is at least 50 % see-through; the same colour again clears it; Undo brings it back;
     Clear takes ink and fills; Undo brings them back
   - pen shapes on a PDF sheet (a lesson with only sheet.pdf): Magic color fills a circle drawn on a page; Magic answer
     stays off there
     python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/magic_fill_test.js PORT */
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8773);
const BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
const LESSONS = ['g3-partition-shapes-into-equal-areas', 'g1-find-a-quarter', 'g1-recognise-a-quarter', 'g1-equal-and-unequal-parts',
  'g2-equivalent-fractions-as-bar-models', 'g3-partition-numbers-to-1000', 'g1-add-equal-groups', 'k-count-by-making-groups-of-tens',
  'k-compose-shapes-from-smaller-shapes', 'g2-hundreds-tens-and-ones', 'g2-understand-the-denominators-of-unit-fractions',
  'g4-area-of-compound-shapes', 'g4-add-fractions-within-1'];

async function open(b, lesson, route) {
  const ctx = await b.newContext({ viewport: { width: 1600, height: 1000 } });
  const p = await ctx.newPage(); p.errs = [];
  p.on('pageerror', e => p.errs.push(String(e)));
  if (route) await route(p);
  await p.goto(`${BASE}lessons/${lesson}/index.html?layout=aplus&bar=simple`, { waitUntil: 'load' });
  await p.waitForFunction(() => window.AwsajPlayer && window.AwsajMagic, null, { timeout: 20000 }).catch(() => { });
  await wait(1200);
  await p.evaluate(() => { try { localStorage.removeItem('awsajPlayer:magicT'); } catch (e) { } });
  return p;
}
const undoAll = p => p.evaluate(() => { while (AwsajPlayer.hist.can(true)) AwsajPlayer.hist.undo(); });
// a tap with Magic color, then wait for its mark (a part fill is drawn a moment later)
async function tapWait(p, x, y) {
  await p.mouse.click(x, y);
  await p.waitForFunction(() => AwsajPlayer.hist.can(true), null, { timeout: 1500 }).catch(() => { });
  await wait(30);
}

/* ---------- the taps on the pictures: points inside each shape of each picture ---------- */
const PICK = () => {
  const sec = AwsajPlayer.slides.find(s => s.classList.contains('on')); if (!sec) return [];
  const out = [];
  [...sec.querySelectorAll('svg')].filter(s => !s.parentElement.closest('svg')).forEach((svg, k) => {
    const r = svg.getBoundingClientRect(); if (r.width < 40 || r.height < 30 || r.bottom > 990 || r.top < 0) return;
    const shapes = [...svg.querySelectorAll('rect,circle,ellipse,polygon,path')].filter(s => !s.closest('defs,clipPath,mask,pattern,marker,symbol'));
    if (shapes.length < 2) return;
    const keep = [];
    shapes.forEach(s => { const q = s.getBoundingClientRect(); if (q.width < 10 || q.height < 10) return;
      [[0.5, 0.5], [0.27, 0.3], [0.75, 0.72]].forEach(([fx, fy]) => {
        const x = q.left + q.width * fx, y = q.top + q.height * fy;
        if (keep.length >= 3) return;
        const el = document.elementFromPoint(x, y); if (!el || !svg.contains(el) || el.closest('text')) return;
        if (keep.some(([a, c]) => Math.hypot(a - x, c - y) < 22)) return;
        keep.push([x, y]);
      }); });
    keep.forEach(([x, y]) => out.push({ k, x, y }));
  });
  return out;
};
// the fill made by the tap: a line (line, polyline, unfilled open path) that runs across it from edge to edge, or spokes
// that meet inside it, means the colour went past a part's outline. A part fill (its own picture) is checked by pixels:
// none of its coloured pixels sits on such a line's middle.
const CHECK = () => {
  const sec = AwsajPlayer.slides.find(s => s.classList.contains('on'));
  const part = sec.querySelector('g[data-mgk="part"]');
  if (part) {
    const im = part.querySelector('image'), r = im.getBoundingClientRect(), m = part._m;
    const svg = part.ownerSVGElement; let outer = svg; while (outer.parentElement && outer.parentElement.closest('svg')) outer = outer.parentElement.closest('svg');
    // sample the middle of every line in the picture: the part's colour must not be under it at full strength unless the
    // line is drawn over the part (later in the picture)
    let bad = 0;
    const opaque = el => { const cs = getComputedStyle(el); return cs.fill !== 'none' && !/rgba\([^)]*,\s*0\)$/.test(cs.fill) && +cs.fillOpacity > 0.95 && +cs.opacity > 0.95; };
    const shapes = [...outer.querySelectorAll('rect,circle,ellipse,polygon,path')].filter(e => !e.closest('[data-mg],defs') && opaque(e));
    // a line point hidden under a filled shape drawn after the line (and before the part) is not a line the teacher sees
    const hidden = (l, q) => shapes.some(e => (l.compareDocumentPosition(e) & Node.DOCUMENT_POSITION_FOLLOWING) && (e.compareDocumentPosition(part) & Node.DOCUMENT_POSITION_FOLLOWING) && (() => { const m = e.getScreenCTM(); if (!m) return false; const u = new DOMPoint(q.x, q.y).matrixTransform(m.inverse()); try { return e.isPointInFill(u); } catch (x) { return false; } })());
    [...outer.querySelectorAll('line')].forEach(l => {
      if (!(l.compareDocumentPosition(part) & Node.DOCUMENT_POSITION_FOLLOWING)) return;   // drawn over the part: fine
      const M = l.getScreenCTM(); if (!M) return;
      for (let i = 1; i < 10; i++) {
        const f = i / 10, q = new DOMPoint(l.x1.baseVal.value + (l.x2.baseVal.value - l.x1.baseVal.value) * f, l.y1.baseVal.value + (l.y2.baseVal.value - l.y1.baseVal.value) * f).matrixTransform(M);
        const px = Math.floor((q.x - r.left) / r.width * m.bw), py = Math.floor((q.y - r.top) / r.height * m.bh);
        if (px >= 0 && py >= 0 && px < m.bw && py < m.bh && m.m[py * m.bw + px] > 200 && !hidden(l, q)) bad++;
      }
    });
    return { kind: 'part', div: bad > 2 ? 1 : 0 };
  }
  const s = sec.querySelector('[data-mg-fill]'); if (!s) return null;
  if (/^(text|tspan)$/i.test(s.tagName)) return { kind: 'text', div: 0 };
  const svg = s.ownerSVGElement; let outer = svg; while (outer.parentElement && outer.parentElement.closest('svg')) outer = outer.parentElement.closest('svg');
  const Ms = s.getScreenCTM(); if (!Ms) return { kind: s.tagName, div: 0 };
  const Mi = Ms.inverse(), rS = s.getBoundingClientRect(), dim = Math.min(rS.width, rS.height);
  if (Math.max(rS.width, rS.height) / Math.max(1, dim) >= 4) return { kind: 'rod', div: 0 };     // a ten rod fills whole
  const inS = (X, Y) => { const q = new DOMPoint(X, Y).matrixTransform(Mi); try { return s.isPointInFill(q); } catch (e) { return false; } };
  const near = (X, Y) => { if (!inS(X, Y)) return true; for (const [dx, dy] of [[6, 0], [-6, 0], [0, 6], [0, -6], [4, 4], [-4, -4], [4, -4], [-4, 4]]) if (!inS(X + dx, Y + dy)) return true; return false; };
  let div = 0; const hubs = [];
  [...outer.querySelectorAll('line,polyline,path')].forEach(d => {
    if (d === s || d.closest('defs,clipPath,mask,pattern,marker,symbol,text,[data-mg]')) return;
    const cs = getComputedStyle(d); if (cs.stroke === 'none' || cs.display === 'none') return;
    const tag = d.tagName.toLowerCase(), dd = d.getAttribute('d') || '';
    if (tag === 'path' && cs.fill !== 'none' && /z\s*$/i.test(dd)) return;
    if (tag === 'path' && /[CcSsQqTtAa]/.test(dd) && !/[Zz]\s*$/.test(dd.trim())) return;     // an open curve: a drawing detail
    let len; try { len = d.getTotalLength(); } catch (e) { return; }
    const M = d.getScreenCTM(); if (!M || !len) return;
    const pt = f => { const q = d.getPointAtLength(len * f); const r = new DOMPoint(q.x, q.y).matrixTransform(M); return [r.x, r.y]; };
    const a = pt(0), z = pt(1);
    if (Math.hypot(a[0] - z[0], a[1] - z[1]) < dim * 0.3) return;
    const na = near(...a), nz = near(...z); if (!na && !nz) return;
    let inside = 0; for (let i = 1; i < 10; i++) if (!near(...pt(i / 10))) inside++;
    if (inside < 5) return;
    if (na && nz) div++; else hubs.push(na ? z : a);
  });
  hubs.forEach((h, i) => { if (hubs.some((g, j) => j !== i && Math.hypot(g[0] - h[0], g[1] - h[1]) < 4)) div++; });
  return { kind: s.tagName, div };
};

// one pixel of the ink canvas over a screen point: its alpha (0 to 255)
const inkA = (p, sel, x, y) => p.evaluate(([sel, x, y]) => {
  const cv = typeof sel === 'string' ? document.querySelector(sel) : null; if (!cv) return -1;
  const r = cv.getBoundingClientRect(); const px = Math.floor((x - r.left) * cv.width / r.width), py = Math.floor((y - r.top) * cv.height / r.height);
  return cv.getContext('2d').getImageData(px, py, 1, 1).data[3];
}, [sel, x, y]);
const draw = async (p, pts) => { await p.mouse.move(...pts[0]); await p.mouse.down(); for (const q of pts.slice(1)) await p.mouse.move(...q, { steps: 2 }); await p.mouse.up(); await wait(60); };
const ring = (cx, cy, rx, ry, gapDeg = 0, jit = 0) => { const o = []; for (let a = gapDeg / 2; a <= 360 - gapDeg / 2; a += 6) { const j = jit ? Math.sin(a * 7) * jit : 0; o.push([cx + (rx + j) * Math.cos(a * Math.PI / 180), cy + (ry + j) * Math.sin(a * Math.PI / 180)]); } return o; };

(async () => {
  const b = await chromium.launch();

  /* ---------- 1. pictures: no leaks ---------- */
  const pics = {}; let taps = 0, filled = 0;
  for (const lesson of LESSONS) {
    const p = await open(b, lesson);
    await p.keyboard.press('m'); await wait(100);
    const n = await p.evaluate(() => AwsajPlayer.slides.length);
    for (let si = 0; si < n; si++) {
      await p.evaluate(i => AwsajPlayer.show(i), si); await wait(250);
      for (const t of await p.evaluate(PICK)) {
        await tapWait(p, t.x, t.y);
        const r = await p.evaluate(CHECK);
        await undoAll(p);
        taps++; if (r) filled++;
        const id = `${lesson} slide ${si + 1} picture ${t.k + 1}`; pics[id] = pics[id] || { leak: 0, at: [] };
        if (r && r.div) { pics[id].leak++; pics[id].at.push([Math.round(t.x), Math.round(t.y), r.kind]); }
      }
    }
    ok(!p.errs.length, `${lesson}: no page errors ${p.errs.slice(0, 2).join(' | ')}`);
    await p.context().close();
  }
  const P = Object.entries(pics), leaky = P.filter(([, v]) => v.leak);
  console.log(`  pictures ${P.length}, taps ${taps}, filled ${filled}, pictures that leak ${leaky.length}`);
  ok(P.length >= 290, `pictures tried: ${P.length} (expected about 297)`);
  ok(filled >= taps * 0.95, `taps that colored something: ${filled} of ${taps}`);
  ok(!leaky.length, `no picture leaks: ${leaky.length} ${JSON.stringify(leaky.slice(0, 5))}`);

  /* ---------- 2. specific pictures ---------- */
  {
    const p = await open(b, 'g3-partition-shapes-into-equal-areas');
    await p.keyboard.press('m'); await p.evaluate(() => AwsajPlayer.show(15)); await wait(400);
    // the fraction circle (eight slices: spokes drawn as lines over a circle with no fill): one slice only
    const c = await p.evaluate(() => { const s = AwsajPlayer.slides[15].querySelector('svg circle'); const r = s.getBoundingClientRect(); return [r.left + r.width * 0.8, r.top + r.height * 0.4, r.left + r.width * 0.2, r.top + r.height * 0.6]; });
    await tapWait(p, c[0], c[1]);
    const one = await p.evaluate(([x, y, x2, y2]) => { const g = document.querySelector('#stage section.on g[data-mgk="part"]'); return !!g && g._hit(x, y) && !g._hit(x2, y2); }, c);
    ok(one, 'fraction circle: the tapped eighth fills, the opposite eighth does not');
    await tapWait(p, c[0], c[1]);
    ok(await p.evaluate(() => !document.querySelector('#stage section.on g[data-mgk="part"]')), 'fraction circle: the same colour again clears it');
    await p.context().close();
  }
  {
    const p = await open(b, 'g1-add-equal-groups');
    await p.keyboard.press('m'); await p.evaluate(() => AwsajPlayer.show(18)); await wait(400);
    // a plate with six counters touching its edge: option B, only the open space tapped
    const c = await p.evaluate(() => { const svg = [...AwsajPlayer.slides[18].querySelectorAll('svg')].find(s => s.querySelectorAll('circle').length > 6); const pl = [...svg.querySelectorAll('circle')].sort((a, b) => b.r.baseVal.value - a.r.baseVal.value)[0]; const r = pl.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2, r.left + r.width / 2, r.top + r.height * 0.04 + 3]; });
    await tapWait(p, c[0], c[1]);
    const st = await p.evaluate(([x, y, x2, y2]) => { const g = document.querySelector('#stage section.on g[data-mgk="part"]'); return { part: !!g, mid: !!g && g._hit(x, y), top: !!g && g._hit(x2, y2), whole: !!document.querySelector('#stage section.on [data-mg-fill]') }; }, c);
    ok(st.part && st.mid && !st.whole, `plate (option B): the open middle fills, not the whole plate ${JSON.stringify(st)}`);
    await p.context().close();
  }
  {
    const p = await open(b, 'k-count-by-making-groups-of-tens');
    await p.keyboard.press('m'); await p.evaluate(() => AwsajPlayer.show(25)); await wait(400);
    const c = await p.evaluate(() => { const s = [...AwsajPlayer.slides[25].querySelectorAll('svg rect')].find(r => { const q = r.getBoundingClientRect(); return q.height > 4 * q.width && q.width > 10; }); const r = s.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height * 0.33]; });
    await tapWait(p, c[0], c[1]);
    ok(await p.evaluate(() => { const f = document.querySelector('#stage section.on [data-mg-fill], #stage section.on g[data-mgk="part"]'); if (!f) return false; const r = f.getBoundingClientRect(); return r.height > 4 * r.width; }), 'a pencil, long like a ten rod: the whole of it fills');
    await p.context().close();
  }

  /* ---------- 3. pen shapes on a slide ---------- */
  {
    const p = await open(b, 'g1-find-a-quarter');
    await p.evaluate(() => { localStorage.clear(); }); await p.reload(); await p.waitForFunction(() => window.AwsajPlayer && window.AwsajMagic); await wait(1200);
    await p.evaluate(() => AwsajPlayer.show(3)); await wait(400);
    await p.evaluate(() => AwsajPlayer.setTool('pen'));
    await draw(p, ring(560, 720, 45, 45));                                                       // a circle
    await draw(p, [[860, 690], [905, 688], [952, 693], [957, 735], [955, 780], [910, 783], [858, 779], [861, 735], [856, 684]]);   // a rough square
    await draw(p, ring(680, 470, 42, 42, 16));                                                   // a small gap
    await draw(p, ring(165, 580, 74, 74, 0, 4));                                                 // a ring round a plate of counters
    await draw(p, ring(250, 710, 40, 40, 110));                                                  // an open C
    await p.keyboard.press('m'); await wait(150);
    const T = [[560, 720, 'circle'], [905, 735, 'rough square'], [680, 470, 'circle with a small gap'], [165, 580, 'ring round counters'], [250, 710, 'open C']];
    for (const [x, y] of T) { await p.mouse.click(x, y); await wait(150); }
    for (const [x, y, n] of T) {
      const a = await inkA(p, '#ink', x, y);
      if (n === 'open C') ok(a === 0, `pen shapes: the ${n} does not fill (alpha ${a})`);
      else ok(a > 60 && a <= 140, `pen shapes: the ${n} fills, at least 50% see-through (alpha ${a})`);
    }
    await p.mouse.click(560, 720); await wait(150);
    ok(await inkA(p, '#ink', 560, 720) === 0, 'pen shapes: the same colour again clears the fill');
    await p.evaluate(() => AwsajPlayer.hist.undo()); await wait(150);
    ok(await inkA(p, '#ink', 560, 720) > 60, 'pen shapes: Undo brings the fill back');
    await p.evaluate(() => document.getElementById('clear').click()); await wait(250);
    const gone = await Promise.all(T.slice(0, 4).map(([x, y]) => inkA(p, '#ink', x, y)));
    ok(gone.every(a => a === 0), `pen shapes: Clear takes ink and fills ${gone}`);
    await p.evaluate(() => AwsajPlayer.hist.undo()); await wait(250);
    const back = await Promise.all(T.slice(0, 4).map(([x, y]) => inkA(p, '#ink', x, y)));
    ok(back.every(a => a > 60), `pen shapes: Undo brings ink and fills back ${back}`);
    const saved = await p.evaluate(() => { const k = Object.keys(localStorage).find(k => /:ink$/.test(k)); return k ? localStorage.getItem(k).length : 0; });
    ok(saved > 0 && saved < 20000, `pen shapes: the fills save small (${saved} characters with the strokes)`);
    ok(!p.errs.length, `pen shapes: no page errors ${p.errs.slice(0, 2).join(' | ')}`);
    await p.context().close();
  }

  /* ---------- 4. pen shapes on a PDF sheet (a lesson with only sheet.pdf) ---------- */
  {
    const route = async q => {
      await q.route(/g2-hundreds\/index\.html/, async r => { const res = await r.fetch(); r.fulfill({ response: res, body: (await res.text()).replace(/"sheetHtml":\s*"sheet\.html",?\s*/, '') }); });
      await q.route(/g2-hundreds\/sheet\.html/, r => r.fulfill({ status: 404, body: 'gone' }));
    };
    const p = await open(b, 'g2-hundreds', route);
    await p.evaluate(() => AwsajPlayer.setMode('sheet'));
    await p.waitForFunction(() => document.querySelectorAll('#sheet .spage canvas.sink').length > 0, null, { timeout: 15000 }).catch(() => { });
    await wait(1500);
    const pdf = await p.evaluate(() => !LESSON.sheetHtml && !document.querySelector('#sheet iframe.hframe'));
    ok(pdf, 'PDF sheet: the sheet view shows the PDF pages');
    const c = await p.evaluate(() => { const r = document.querySelector('#sheet .spage canvas.sink').getBoundingClientRect(); return [r.left + r.width * 0.5, Math.min(r.top + r.height * 0.45, innerHeight - 200)]; });
    await p.evaluate(() => AwsajPlayer.setTool('pen'));
    await draw(p, ring(c[0], c[1], 60, 50));
    await p.keyboard.press('m'); await wait(150);
    ok(await p.evaluate(() => AwsajMagic.mode() === 'color'), 'PDF sheet: Magic color turns on');
    await p.mouse.click(c[0], c[1]); await wait(200);
    const a = await inkA(p, '#sheet .spage canvas.sink', c[0], c[1]);
    ok(a > 60 && a <= 140, `PDF sheet: the pen circle fills, see-through (alpha ${a})`);
    await p.mouse.click(c[0], c[1]); await wait(200);
    ok(await inkA(p, '#sheet .spage canvas.sink', c[0], c[1]) === 0, 'PDF sheet: the same colour again clears it');
    await p.evaluate(() => AwsajPlayer.hist.undo()); await wait(200);
    ok(await inkA(p, '#sheet .spage canvas.sink', c[0], c[1]) > 60, 'PDF sheet: Undo brings it back');
    await p.evaluate(() => AwsajMagic.off()); await p.keyboard.press('Shift+M'); await wait(150);
    ok(await p.evaluate(() => AwsajMagic.mode() !== 'answer'), 'PDF sheet: Magic answer stays off');
    ok(!p.errs.length, `PDF sheet: no page errors ${p.errs.slice(0, 2).join(' | ')}`);
    await p.context().close();
  }

  await b.close();
  console.log(`magic_fill_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
