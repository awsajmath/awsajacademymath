// Magic color on tools and on PDF-only pages (Tim 14 Dec, item 7). Run with a static server at the repo root:
//   python3 -m http.server PORT   then   node lessons/_kit/handoff/team/tests/magic_tools_test.js PORT
// 1. In the A+ layout a tool is docked inside the A+ panel: a Magic color tap on a tool part fills it (it used to do nothing)
// 2. The same tap again takes the color off
// 3. A closed loop drawn with the pen on a tool fills; the same tap again clears it
// 4. A PDF-only sheet page: a tap inside a shape printed on the page fills it; a tap on the open page does not
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || '8000', BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0; const failList = [];
const ok = (c, m) => { if (c) { passes++; console.log('ok   ' + m); } else { fails++; failList.push(m); console.log('FAIL ' + m); } };
const LESSON = 'lessons/g2-add-fractions/index.html?layout=aplus&bar=simple';
const C = k => `window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs['${k}'])`;

async function openTool(b, k) {
  const p = await b.newPage({ viewport: { width: 1366, height: 768 } }); p.errs = [];
  p.on('pageerror', e => p.errs.push(String(e)));
  await p.goto(BASE + LESSON + '#slide=1'); await p.waitForTimeout(2500);   // the title page: the tool opens free, not on the steps of a problem
  await p.evaluate(k => window.AwsajAplus.openTool(k), k); await p.waitForTimeout(1500);
  await p.evaluate(() => { window.AwsajMagic.set('color'); window.AwsajMagic.setColor('#E53935'); }); await p.waitForTimeout(300);
  return p;
}
const partPt = (p, k) => p.evaluate(C => { const c = eval(C); const e = [...c.v.box.querySelectorAll('*')].find(e => c.partAt(e) && e.getBoundingClientRect().width > 8); const r = e.getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2, id: c.partAt(e) }; }, C(k));

(async () => {
  const b = await chromium.launch();
  try {
    for (const k of ['fractionbar', 'counters']) {
      const p = await openTool(b, k), pt = await partPt(p, k);
      await p.mouse.click(pt.x, pt.y); await p.waitForTimeout(400);
      ok(await p.evaluate(([C, id]) => eval(C).getColour(id) === '#E53935', [C(k), pt.id]), `${k}: a Magic color tap fills part ${pt.id}`);
      await p.mouse.click(pt.x, pt.y); await p.waitForTimeout(400);
      ok(await p.evaluate(([C, id]) => !eval(C).getColour(id), [C(k), pt.id]), `${k}: the same tap again takes the color off`);
      // a hand-drawn loop (not quite closed) on the tool's picture
      const lp = await p.evaluate(C => { const c = eval(C), vb = c.svg().viewBox.baseVal, cx = vb.x + vb.width * 0.7, cy = vb.y + vb.height * 0.5, r = Math.min(vb.width, vb.height) * 0.2, d = [];
        for (let i = 0; i <= 36; i++) { const a = i / 40 * 2 * Math.PI; d.push([Math.round(cx + r * Math.cos(a)), Math.round(cy + r * Math.sin(a))]); }
        c.s.ink.push({ t: 'pen', c: '#111111', d }); c.draw(); const m = c.svg().getScreenCTM(); return { x: m.a * cx + m.e, y: m.d * cy + m.f }; }, C(k));
      await p.mouse.click(lp.x, lp.y); await p.waitForTimeout(400);
      ok(await p.evaluate(C => { const c = eval(C); return c.s.ink[c.s.ink.length - 1].f === '#E53935' && !!c.svg().querySelector('.wy-ink .wy-inkf'); }, C(k)), `${k}: a tap inside a pen loop on the tool fills the loop`);
      await p.mouse.click(lp.x, lp.y); await p.waitForTimeout(400);
      ok(await p.evaluate(C => { const c = eval(C); return !c.s.ink[c.s.ink.length - 1].f && !c.svg().querySelector('.wy-ink .wy-inkf'); }, C(k)), `${k}: the same tap again clears the loop`);
      ok(!p.errs.length, `${k}: no page errors ${p.errs.join(' | ').slice(0, 200)}`);
      await p.close();
    }
    // a PDF-only sheet: the lesson served without its sheet.html
    const p = await b.newPage({ viewport: { width: 1366, height: 900 } }); p.errs = [];
    p.on('pageerror', e => p.errs.push(String(e)));
    await p.route(/index\.html/, async r => { const res = await r.fetch(); const t = (await res.text()).replace(/"sheetHtml":\s*"[^"]*",?/, ''); r.fulfill({ response: res, body: t }); });
    await p.goto(BASE + LESSON + '#slide=1'); await p.waitForTimeout(2500);
    await p.evaluate(() => { const x = [...document.querySelectorAll('button')].find(x => /^\s*PDF\s*$/.test(x.textContent)); x && x.click(); }); await p.waitForTimeout(5000);
    ok(await p.evaluate(() => document.querySelectorAll('#sheet .spage canvas.sink').length > 0), 'PDF-only: the sheet shows as PDF pages');
    await p.evaluate(() => { window.AwsajMagic.set('color'); window.AwsajMagic.setColor('#E53935'); }); await p.waitForTimeout(300);
    const red = () => p.evaluate(() => { const c = document.querySelector('#sheet .spage canvas.sink'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 20 && d[i] > 180 && d[i + 1] < 120) n++; return n; });
    const tap = async (fx, fy) => { const q = await p.evaluate(([fx, fy]) => { const c = document.querySelector('#sheet .spage canvas.sink'); window.scrollTo(0, 0); document.documentElement.scrollTop = 0; c.scrollIntoView({ block: 'start' }); const r = c.getBoundingClientRect(); return { x: r.x + r.width * fx, y: r.y + r.height * fy }; }, [fx, fy]); await p.mouse.click(q.x, q.y); await p.waitForTimeout(500); };
    const r0 = await red();
    await tap(0.2, 0.83);                       // problem 5's answer box, printed on the page
    const r1 = await red();
    ok(r1 - r0 > 500 && r1 - r0 < 60000, `PDF-only: a tap inside a printed box fills it (${r1 - r0} px)`);
    await tap(0.2, 0.83);
    ok(await red() === r0, 'PDF-only: the same tap again clears it');
    await tap(0.03, 0.5);                       // the page's open margin: not a shape (last: a missed tap passes on to the page)
    ok(await red() === r0, 'PDF-only: a tap on the open page fills nothing');
    ok(!p.errs.length, `PDF-only: no page errors ${p.errs.join(' | ').slice(0, 200)}`);
  } finally { await b.close(); }
  console.log(`\nmagic_tools_test: ${passes} passed, ${fails} failed`);
  if (fails) { console.log(failList.map(x => ' - ' + x).join('\n')); process.exit(1); }
})();
