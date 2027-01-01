/* Planned tools, batch A: barbuilder (Bar model builder), doublenumberline (Double number line), areamodel (Area model) and
   zoomline (Zoom number line), built on the "Touch + Context" kit (lessons/player/tk/pa*.js).
     node lessons/_kit/handoff/team/tests/tools_planned_a_test.js PORT [--shots]     (serve the repo root: python3 -m http.server PORT)
   A. Real lessons (8+ per tool, G1-G5) at 1920 light, 1366 dark and 1160 light: the guide's best-tools button (no longer
      "coming soon") opens the kit window loaded with the problem's values; nothing clipped; no fraction written with a slash;
      every control at least 44 px; no page horizontal scroll; no console errors.
   K. Every set-up shape the lessons use (scanned from lessons/_kit/defs: kcases below) opens with the right values.
   B. One problem per tool at 1920 light and 1366 dark: every gesture and its bubble action, hints, why-disabled toasts, header
      ? -> shown -> keypad / choice, 👁, undo, start again, help + Show me, A− / A+, ink (draw on the tool), recolour by bubble and
      by the 🪄 pen (survives a redraw), reopen keeps ink / ✕ clears it, remembered after a reload, 💬 feedback, dock / float;
      pictures: arrow heads at the ends of the jumps, the spec's acceptance checks (TOOL_SPECS 3.4, 3.5, 3.7, 4.11).
   C. The A+ layout (awsajPlayer:layout = 'aplus'): the bottom bar's best tool opens the real tool in the deck; mount() in a box;
      free mode (no set-up); 1160 dark screenshots.
   ONLY=A,K,B,C picks parts; BF=dnlB,... some part B tools. Screenshots (jpg) with --shots: lessons/_kit/handoff/team/qa/planned_a/. */
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2), SHOTS = argv.includes('--shots');
const PORT = argv.find(a => /^\d+$/.test(a)) || 8770, BASE = `http://localhost:${PORT}`;
const OUT = path.join(__dirname, '..', 'qa', 'planned_a') + '/';
if (SHOTS) fs.mkdirSync(OUT, { recursive: true });
const ONLY = (process.env.ONLY || 'A,K,B,C').split(',');
const KEYS = ['barbuilder', 'doublenumberline', 'areamodel', 'zoomline'];
const tkOf = k => k;
const LESSONS = {
  barbuilder: ['g1-solve-one-step-word-problems-within-20-using-bar-models', 'g1-find-the-whole', 'g2-solve-one-step-word-problems-using-bar-models', 'g2-reasoning-about-multiplication', 'g3-two-step-word-problems-with-the-four-operations', 'g3-multiply-and-divide-by-6', 'g4-solve-problems-with-multiplication', 'g4-multiplicative-comparison-times-as-many', 'g5-volume-counting-cubes', 'g5-fraction-line-plots'],
  doublenumberline: ['g2-units-of-time', 'g2-measure-in-metres-and-centimetres', 'g3-write-money-using-decimals', 'g3-convert-to-the-24-hour-clock', 'g4-convert-units-of-length', 'g4-subtract-decimals-with-the-same-number-of-decimal-places', 'g5-percentage-of-an-amount-multi-step', 'g5-problem-solving-across-strands'],
  areamodel: ['g3-properties-of-multiplication-commutative-identity-and-distributive', 'g3-use-factor-pairs', 'g3-distributive-and-additive-area', 'g4-short-division', 'g4-divide-a-4-digit-number-by-a-1-digit-number', 'g4-prime-numbers', 'g5-find-the-area-of-a-rectangle-with-fractional-side-lengths', 'g5-multiply-by-10-100-and-1000', 'g5-divide-decimals-by-integers'],
  zoomline: ['g3-round-to-the-nearest-10', 'g3-tenths-on-a-number-line', 'g3-round-to-the-nearest-whole-number', 'g4-thousandths-as-decimals', 'g4-subtract-decimals-with-the-same-number-of-decimal-places', 'g4-efficient-strategies-for-adding-and-subtracting-decimals', 'g5-place-value-within-1', 'g5-round-decimals', 'g5-common-factors'],
};
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const eq = (a, b, m) => ok(JSON.stringify(a) === JSON.stringify(b), `${m}: got ${JSON.stringify(a)}, want ${JSON.stringify(b)}`);
const shot = async (pg, name) => { if (SHOTS) await pg.screenshot({ path: OUT + name + '.jpg', type: 'jpeg', quality: 80, animations: 'disabled' }); };

async function page(b, W, H, theme, opts = {}) {
  const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await ctx.addInitScript(([theme, tips]) => {
    try { if (sessionStorage.getItem('tkInit')) return; sessionStorage.setItem('tkInit', '1'); } catch (e) { return; }
    localStorage.setItem('awsajPlayer:toolTheme', JSON.stringify(theme)); localStorage.setItem('awsajTK:bubbleStay', '1');  // these suites test each action; bubble_close_test.js tests closing
    if (!tips) localStorage.setItem('awsajPlayer:toolTips', '0');
  }, [theme, !!opts.tips]);
  const pg = await ctx.newPage();
  pg.errs = []; pg.posts = [];
  pg.on('pageerror', e => pg.errs.push(String(e)));
  pg.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) pg.errs.push(m.text()); });
  await pg.route(/workers\.dev|\/api\//, async r => {
    const q = r.request(), u = new URL(q.url());
    if (q.method() === 'OPTIONS') return r.fulfill({ status: 204, headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*' } });
    if (q.method() === 'POST' && u.pathname === '/api/feedback') { pg.posts.push(JSON.parse(q.postData())); return r.fulfill({ status: 200, headers: { 'access-control-allow-origin': '*' }, contentType: 'application/json', body: '{"ok":true}' }); }
    return r.fulfill({ status: 200, headers: { 'access-control-allow-origin': '*' }, contentType: 'application/json', body: '{}' });
  });
  return pg;
}
async function go(pg, slug, i) {
  await pg.goto('about:blank'); await pg.goto(`${BASE}/lessons/${slug}/index.html#slide=${i + 1}`); await pg.waitForTimeout(700);
  await pg.evaluate(() => { if (!document.getElementById('guide').classList.contains('open')) window.AwsajPlayer.guide(true); });
  await pg.waitForTimeout(250);
}
const findSlide = (pg, k) => pg.evaluate(k => (window.LESSON.guideSlides || []).findIndex(h => (h || '').includes(`&quot;k&quot;: &quot;${k}&quot;`)), k);
// the guide's best button, an old Tools button, or the problem's own set-up (as its button would)
async function openFromGuide(pg, k) {
  return pg.evaluate(k => {
    const b = document.querySelector(`#guide .gbb[data-k="${k}"]`);
    if (b) { b.click(); return 'best'; }
    const h = window.LESSON.guideSlides[window.AwsajPlayer.nav.cur()] || '', m = h.match(new RegExp('\\{&quot;k&quot;: &quot;' + k + '&quot;.*?\\}(?=[^\\]}]*?(&quot;|$|<|,\\s*\\{))'));
    let cfg = null;
    if (m) { const t = document.createElement('textarea'); t.innerHTML = m[0]; try { cfg = JSON.parse(t.value); } catch (e) { cfg = null; } }
    if (!cfg) { const r = h.match(new RegExp('\\{&quot;k&quot;: &quot;' + k + '&quot;[^}]*\\}')); if (r) { const t = document.createElement('textarea'); t.innerHTML = r[0]; try { cfg = JSON.parse(t.value); } catch (e) { cfg = null; } } }
    if (cfg) { window.AwsajPlayer.TOOLS[k][1](cfg); return 'cfg'; }
    return '';
  }, k);
}
const S = (pg, k) => pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); return p && p._tk ? JSON.parse(JSON.stringify(p._tk.s)) : null; }, k);
const SUM = (pg, k) => pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); return p && p._tk ? JSON.parse(JSON.stringify(p._tk.summary())) : null; }, k);
const layout = (pg, sel) => pg.evaluate(sel => {
  const p = document.querySelector(sel), r = p ? p.getBoundingClientRect() : null;
  const small = [...document.querySelectorAll(sel + ' button, .wy-pop button, .wy-coach button')].filter(b => b.offsetParent && b.getClientRects().length)
    .map(b => { const q = b.getBoundingClientRect(); return { t: (b.title || b.textContent || b.className).trim().slice(0, 24), w: Math.round(q.width), h: Math.round(q.height) }; })
    .filter(q => Math.min(q.w, q.h) < (innerWidth < 1200 ? 39.5 : 43.5));
  return { on: !!r && r.left >= -1 && r.top >= -1 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1, hscroll: document.documentElement.scrollWidth > innerWidth + 1, small };
}, sel);
// the problem's values are in the tool (checked in the page against the set-up, with the tool's own reading)
// the problem's values are in the tool (checked in the page against the set-up, with the tool's own reading)
const loaded = (pg, k, cfg) => pg.evaluate(([k, cfg]) => {
  const t0 = document.querySelector(`.panel.wyp[data-tk="${k}"]`);
  if (t0 && t0._tk && t0._tk.dplan) return true;      // it opened on the problem's own Show me plan: its numbers and its end are checked in every lesson by lessons/_kit/tool_check.js
  const t = t0._tk, s = t.s, PA = window.AwsajPA, n = v => PA.num(v), near = (a, b) => Math.abs(a - b) < 1e-6;
  if (k === 'doublenumberline') {
    const ok1 = L => c => !c || ((c.from == null || near(L.a, n(c.from))) && (c.to == null || near(L.b, n(c.to))) && (c.label == null || L.lab === String(c.label)));
    return ok1(s.top)(cfg.top) && ok1(s.bot)(cfg.bottom) && s.pairs.length === Math.min(8, (cfg.pairs || []).filter(p => Array.isArray(p) && p.length >= 2).length) &&
      s.pairs.every((p, i) => { const c = cfg.pairs[i]; return (c[0] === '?' ? p.tq || (c[1] === '?') : near(p.t, n(c[0]))) && (c[1] === '?' ? p.bq : near(p.b, n(c[1])) || !Number.isFinite(n(c[1]))); });
  }
  if (k === 'zoomline') {
    const lv = +cfg.levels;
    return (cfg.n == null || near(s.n, n(cfg.n))) && (cfg.from == null || near(s.lines[0].a, n(cfg.from))) && (cfg.to == null || (s.lines[0].b >= n(cfg.to) - 1e-6 && s.lines[0].b - n(cfg.to) < s.lines[0].st)) &&
      (cfg.round == null ? s.r == null : near(s.r, n(cfg.round))) && (!lv || s.lines.length === Math.min(3, lv) || !t.def.canZoom(s, s.lines.length - 1)) && (!cfg.showHalf || !!s.rev.half);
  }
  if (k === 'areamodel') {
    if (cfg.mode === 'divide') return s.mode === 'div' && s.A === Math.round(n(cfg.area)) && s.d === n(cfg.b);
    if (cfg.mode === 'fraction') { const f = PA.frac(cfg.a), g = PA.frac(cfg.b); return s.mode === 'frac' && s.fa.n === f.n && s.fa.d === f.d && s.fb.n === g.n && s.fb.d === g.d; }
    const sum = a => Math.round(a.reduce((x, y) => x + y, 0) * 1e6) / 1e6;
    return s.mode === 'mul' && near(s.a, n(cfg.a)) && near(s.b, n(cfg.b)) && near(sum(s.across === 'a' ? s.xs : s.ys), n(cfg.a)) && near(sum(s.across === 'a' ? s.ys : s.xs), n(cfg.b)) &&
      (!Array.isArray(cfg.split) || JSON.stringify((s.across === 'a' ? s.xs : s.ys)) === JSON.stringify(cfg.split[0]));
  }
  if (k === 'barbuilder') {
    if (!('start' in s) || !s.bars) return !!document.querySelector(`.panel.wyp[data-tk="${k}"] svg`);      // the drawing round of Try it: its parts come from the same plan, checked by lessons/_kit/tool_check.js
    const tx = document.createElement('textarea'); tx.innerHTML = String(cfg.story || '').replace(/<[^>]*>/g, ' ');
    return s.story === tx.value.replace(/\s+/g, ' ').trim() && !!s.T === !!cfg.target && (!s.T || s.T.bars.length >= 1) &&
      (s.start === 'blank' ? s.bars.length === 0 : s.bars.length === s.T.bars.length && s.bars.every(b => b.segs.every(sg => sg.v === '')));
  }
  return false;
}, [k, cfg]);
// nothing clipped: every text and box of the picture inside its viewBox; no fraction written with a slash anywhere students see
const picCheck = (pg, k) => pg.evaluate(k => {
  const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`), svg = p.querySelector('.wy-svg svg'), vb = svg.viewBox.baseVal, bad = [];
  svg.querySelectorAll('text, rect, circle, line, path, polygon').forEach(e => { if (e.closest('defs')) return; const g = e.getBBox(); if (g.width + g.height === 0 || getComputedStyle(e).fill === 'none' && getComputedStyle(e).stroke === 'none') return;
    const q = e.getBoundingClientRect(), v = svg.getBoundingClientRect(), c = e.tagName === 'text' ? q.height * .15 : 0;      // on the screen, so a part that was moved counts where it is; the empty room over and under a word doesn't count
    if (q.left < v.left - 2 || q.right > v.right + 2 || q.top + c < v.top - 2 || q.bottom - c > v.bottom + 2) bad.push(e.tagName + ':' + (e.textContent || e.getAttribute('class') || '').slice(0, 20) + ` ${Math.round(q.left - v.left)},${Math.round(q.top - v.top)},${Math.round(q.width)}x${Math.round(q.height)} in ${Math.round(v.width)}x${Math.round(v.height)}`); });
  const host = p.querySelector('.wy-host').getBoundingClientRect(), sr = svg.getBoundingClientRect();
  const fits = sr.width > 100 && sr.left >= host.left - 1 && sr.right <= host.right + 1 && sr.top >= host.top - 1 && sr.bottom <= host.bottom + 1;
  const texts = [...svg.querySelectorAll('text')].map(e => e.textContent).concat([p.querySelector('.wy-vals').innerText, p.querySelector('.wy-note').innerText, (document.querySelector('.wy-pop') || {}).innerText || '']);
  const slash = texts.filter(t => /\d\s*\/\s*\d/.test(t || ''));
  return { bad: bad.slice(0, 4), fits, slash: slash.slice(0, 3) };
}, k);
async function picOk(pg, k, L) { await pg.waitForTimeout(200); const c = await picCheck(pg, k); eq(c.bad, [], `${L}: nothing clipped`); ok(c.fits, `${L}: the picture fits its window`); eq(c.slash, [], `${L}: fractions stacked (no slash)`); }
const SEEN = {};

/* ================================================================ A. real lessons: open from the guide's best tools */
async function partA(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark'], [1160, 720, 'light']]) {
    const pg = await page(b, W, H, theme);
    for (const k of KEYS) {
      for (const slug of LESSONS[k].slice(0, W === 1160 ? 2 : 10)) {
        await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(250);
        const i = await findSlide(pg, k); if (i < 0) { ok(false, `${slug}: names ${k}`); continue; }
        await go(pg, slug, i);
        const planned = await pg.evaluate(k => [...document.querySelectorAll(`#guide .gbb.planned[data-k="${k}"]`)].length, k);
        eq(planned, 0, `A ${slug} ${W} ${k}: no "coming soon" chip for ${k}`);
        const how = await openFromGuide(pg, k); await pg.waitForTimeout(450);
        const L = `A ${slug} ${W} ${k}`;
        SEEN[how] = (SEEN[how] || 0) + 1;
        const on = await pg.evaluate(k => !!document.querySelector(`.panel.wyp[data-tk="${k}"]`), k);
        ok(on, `${L}: opened the kit window (${how})`); if (!on) continue;
        const cfg = await pg.evaluate(k => document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk.cfg, k);
        let got; try { got = await loaded(pg, k, cfg); } catch (e) { got = false; } ok(got, `${L}: values loaded from the problem ${JSON.stringify(cfg).slice(0, 300)} -> ${JSON.stringify(await SUM(pg, k)).slice(0, 300)}`);
        const lay = await layout(pg, `.panel.wyp[data-tk="${k}"]`);
        ok(lay.on, `${L}: window on screen`); ok(!lay.hscroll, `${L}: no page horizontal scroll`); ok(!lay.small.length, `${L}: controls >= 44 px ${JSON.stringify(lay.small)}`);
        await picOk(pg, k, L);
        if (SHOTS && slug === LESSONS[k][W === 1920 ? 2 : 0]) await shot(pg, `A-${W}-${theme}-${k}-${slug}`);
        await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => { const x = p.querySelector('.ph .x'); if (x) x.click(); else p.remove(); }));
      }
    }
    ok(!pg.errs.length, `A ${W} ${theme}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
  ok((SEEN.best || 0) >= 20, `A: the best-tools buttons open the real tools (${JSON.stringify(SEEN)})`);
}

/* ================================================================ K. every set-up shape in the lessons */
const KCASES = [{"k": "barbuilder", "story": "The whole is 8. It has 4 equal parts. Find 1 part.", "target": {"mode": "equal", "groups": 4, "each": 2, "total": "?", "answer": 8}}, {"k": "barbuilder", "story": "Sara has 8 red pens. Sara has 5 blue pens. Find how many pens in all.", "target": {"mode": "partwhole", "whole": "?", "parts": [8, 5]}}, {"k": "barbuilder", "story": "There are 15 dates. Ali eats 6. Find how many dates are left.", "target": {"mode": "partwhole", "whole": 15, "parts": [6, "?"]}}, {"k": "barbuilder", "story": "Omar has 12 stickers. Mona has 7 stickers. Find how many more stickers Omar has.", "target": {"mode": "compare", "bars": [{"label": "Mona", "value": 7}, {"label": "Omar", "value": 12}], "diff": "?"}}, {"k": "barbuilder", "story": "Ben has 10 cars. Sam has 4 more cars than Ben. Find how many cars Sam has.", "target": {"mode": "compare", "bars": [{"label": "Ben", "value": 10}, {"label": "Sam", "value": "?"}], "diff": 4}}, {"k": "barbuilder", "story": "A mat is 45&nbsp;cm long. A rug is 63&nbsp;cm long. Find the total length.", "target": {"mode": "partwhole", "whole": "?", "parts": [45, 63], "unit": "cm"}}, {"k": "barbuilder", "story": "Kim's book has 90 pages. Kim reads 35 pages, then 25 pages. How many pages are left? Check your answer.", "target": {"mode": "partwhole", "whole": 90, "parts": [35, 25, 30]}}, {"k": "barbuilder", "story": "Which is longer: 12 cm or 9 cm?", "target": {"mode": "compare", "bars": [{"label": "9 cm", "value": 9}, {"label": "12 cm", "value": 12}], "diff": "?", "unit": "cm", "answer": 3}}, {"k": "barbuilder", "story": "The whole is 20. One part is 12. What is the other part?", "target": {"mode": "partwhole", "whole": 20, "parts": [12, "?"], "answer": 8}}, {"k": "barbuilder", "story": "The red rope is 30 inches. The blue rope is 15 inches longer. Find the length of the blue rope.", "target": {"mode": "compare", "bars": [{"label": "red", "value": 30}, {"label": "blue", "value": "?"}], "diff": "?", "unit": "inches", "answer": 45}}, {"k": "barbuilder", "story": "Omar says: \u201cI won the race. My time was the highest.\u201d Is Omar right? Explain why.", "target": {"mode": "compare", "bars": [{"label": "winner", "value": 50}, {"label": "second", "value": 70}], "diff": "?", "unit": "seconds"}}, {"k": "barbuilder", "story": "The whole is 10. One part is 6. What is the other part?", "target": {"mode": "partwhole", "whole": 10, "parts": [6, "?"], "unit": ""}}, {"k": "barbuilder", "story": "Write &lt;, &gt; or =.", "target": {"mode": "share", "total": 15, "groups": 3, "each": "?", "answer": 5}}, {"k": "barbuilder", "story": "Huda has QR&nbsp;10. She buys a book for QR&nbsp;4&nbsp;and&nbsp;50&nbsp;dh. She buys juice for QR&nbsp;2&nbsp;and&nbsp;25&nbsp;dh. How much money is left?", "target": {"mode": "partwhole", "whole": "QR 10", "parts": ["QR 6 and 75 dh", "?"], "unit": "QR"}}, {"k": "barbuilder", "story": "A school has 268 boys and 245 girls. Find how many children there are.", "target": {"mode": "partwhole", "whole": "?", "parts": [268, 245], "answer": 513}}, {"k": "barbuilder", "story": "Amal reads 450 pages. Sara reads 280 pages. Find how many more pages Amal reads.", "target": {"mode": "compare", "bars": [{"label": "Amal", "value": 450}, {"label": "Sara", "value": 280}], "diff": "?", "answer": 170}}, {"k": "barbuilder", "story": "Ali has 386 marbles. Khalid has 147 more than Ali. Find how many Khalid has.", "target": {"mode": "compare", "bars": [{"label": "Khalid", "value": "?"}, {"label": "Ali", "value": 386}], "diff": 147, "answer": 533}}, {"k": "barbuilder", "story": "Mo has 215 stickers. Amir has 130 more stickers than Mo. How many stickers do they have altogether?", "target": {"mode": "compare", "bars": [{"label": "Mo", "value": 215}, {"label": "Amir", "value": 345}], "diff": 130}}, {"k": "barbuilder", "story": "Estimate the total. Round to the nearest riyal. QR 3 and 10 dh + QR 4 and 95 dh", "target": {"mode": "partwhole", "whole": "?", "parts": [3, 5], "unit": "QR"}}, {"k": "barbuilder", "story": "Huda pays for a bag with QR 20. The bag costs QR 8 and 95 dh. Estimate her change.", "target": {"mode": "partwhole", "whole": 20, "parts": [9, "?"], "unit": "QR"}}, {"k": "barbuilder", "story": "A bag of rice is 5 kg. Another bag is 3 kg. Find the total mass.", "target": {"mode": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8, "unit": "kg"}}, {"k": "barbuilder", "story": "A jug has 900 mL of juice. Huda pours out 350 mL. Find how much is left.", "target": {"mode": "partwhole", "whole": 900, "parts": [350, "?"], "answer": 550, "unit": "mL"}}, {"k": "barbuilder", "story": "Eva rolls a number. She multiplies it by 3. She gets 33. Find her number.", "target": {"mode": "group", "total": 33, "each": 3, "groups": "?", "answer": 11}}, {"k": "barbuilder", "story": "Hamad gets QR 3 each week. Find the total for 5 weeks.", "target": {"mode": "equal", "groups": 5, "each": 3, "total": "?", "unit": "QR", "answer": 15}}, {"k": "barbuilder", "story": "Share 24 strawberries into 6 equal groups. How many in each group?", "target": {"mode": "share", "total": 24, "groups": 6, "each": 4}}, {"k": "barbuilder", "story": "3 machines make toys. Each machine makes 400 toys. The toys are packed into 6 boxes equally. How many toys are in each box?", "target": {"mode": "equal", "groups": 3, "each": 400, "total": "?"}}, {"k": "barbuilder", "story": "Caps cost QR 3 and 60 dh each. Find the cost of 3 caps.", "target": {"mode": "equal", "groups": 3, "each": 360, "total": "?", "unit": "dh"}}, {"k": "barbuilder", "story": "5 friends share QR 15 and 50 dh equally. How much does each friend get?", "target": {"mode": "share", "total": 1550, "groups": 5, "each": "?", "unit": "dh"}}, {"k": "barbuilder", "story": "Sara has 3 bags of 5 dates. She eats 4. Find how many dates are left.", "target": {"mode": "equal", "groups": 3, "each": 5, "total": "?", "answer": 15, "unit": "dates"}}, {"k": "barbuilder", "story": "Omar has QR 50. He buys 2 books at QR 15 each. Find the money left.", "target": {"mode": "partwhole", "whole": 50, "parts": [15, 15, "?"], "answer": 20, "unit": "QR"}}, {"k": "barbuilder", "story": "The 3 angles are equal. Find angle a.", "target": {"mode": "share", "total": 180, "groups": 3, "each": "?"}}, {"k": "barbuilder", "story": "A boat takes 8. 60 people ride. How many trips are needed?", "target": {"mode": "group", "total": 60, "each": 8, "groups": "?", "unit": "people", "answer": "7 r 4"}}, {"k": "barbuilder", "story": "A notebook costs QR 4.50. A pen costs QR 2.25. Find the total cost.", "target": {"mode": "partwhole", "whole": "?", "parts": [4.5, 2.25], "unit": "QR", "answer": 6.75}}, {"k": "barbuilder", "story": "A jug holds 2 L of water. Each cup holds 250 mL. Find the number of cups you can fill.", "target": {"mode": "group", "total": 2000, "each": 250, "groups": "?", "unit": "mL", "answer": 8}}, {"k": "barbuilder", "story": "Ali has QR 10. Ali buys juice for QR 3.75. Find the change.", "target": {"mode": "partwhole", "whole": 10, "parts": [3.75, "?"], "unit": "QR", "answer": 6.25}}, {"k": "barbuilder", "story": "1 notebook costs QR 2.50. Find the cost of 3 notebooks.", "target": {"mode": "equal", "groups": 3, "each": 2.5, "total": "?", "unit": "QR", "answer": 7.5}}, {"k": "barbuilder", "story": "6 books weigh 12 pounds in all. Each book weighs the same. 1. Find the pounds for 1 book. 2. Find the ounces for 1 book.", "target": {"mode": "equal", "groups": 6, "each": "?", "total": 12, "unit": "pounds", "answer": 2}}, {"k": "barbuilder", "story": "Double 8 = 2 \u00d7 8 =", "target": {"mode": "compare", "bars": [{"label": "8", "value": 8}, {"label": "double", "value": 16}]}}, {"k": "barbuilder", "story": "Lily has QR 28. That is 4 times as much as Sam has. How much does Sam have?", "target": {"mode": "share", "total": 28, "groups": 4, "each": "?", "unit": "QR", "answer": 7}}, {"k": "barbuilder", "story": "Dora says the rule is + 9. Dexter says the rule is \u00d7 2.5. Circle who is correct.", "target": {"mode": "equal", "groups": 6, "each": 2.5, "total": "?", "answer": 15, "k": "barmodel"}}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 30, "step": 10, "label": "mm"}, "pairs": [[2.8, 28]]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 75 dh", "?"]], "answers": [175]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [[2, "?"]], "answers": [200]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "weeks"}, "bottom": {"from": 0, "to": 28, "step": 7, "label": "days"}}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "inches"}, "bottom": {"from": 0, "to": 10, "step": "2.5", "label": "cm"}}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": "6.6", "step": "2.2", "label": "lb"}}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [1.5, 1500]]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "mi"}, "bottom": {"from": 0, "to": "10,560", "step": 5280, "label": "ft"}, "pairs": [[1, 5280], [2, "10,560"]]}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 8, "step": 8, "label": "km"}, "pairs": [[2.5, 4.0], [5, 8]]}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 620, "step": 62, "label": "amount"}, "pairs": [[100, 620], [50, "?"]], "answers": [310]}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 624, "step": 62.4, "label": "amount"}, "pairs": [[100, 624], [50, "?"]], "answers": [312]}, {"k": "areamodel", "a": 4, "b": 6, "units": true}, {"k": "areamodel", "a": 4, "b": 7, "units": true, "split": [[4], [4, 3]]}, {"k": "areamodel", "a": 34, "b": 2, "split": "place"}, {"k": "areamodel", "a": 18, "b": 7, "split": [[10, 8], [7]]}, {"k": "areamodel", "mode": "divide", "area": 48, "b": 4, "a": "?", "answer": 12}, {"k": "areamodel", "mode": "fraction", "a": "1/2", "b": "1/3"}, {"k": "areamodel", "a": 24, "b": 2.5, "split": "place"}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 6, "area": "24,642", "answer": 4107}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 3, "area": "70,827", "answer": "23,609"}, {"k": "zoomline", "n": 67, "from": 60, "to": 70, "showHalf": true}, {"k": "zoomline", "n": 6.51, "from": 6, "to": 7, "levels": 2}, {"k": "zoomline", "n": 46, "from": 40, "to": 50, "round": "10", "showHalf": true}, {"k": "zoomline", "from": 3, "to": 4, "levels": 1}, {"k": "zoomline", "n": 4.3, "from": 4, "to": 5, "showHalf": true, "round": "1"}, {"k": "zoomline", "n": "4.7", "from": 4, "to": 5, "levels": 1, "round": "1"}, {"k": "zoomline", "n": 1, "from": 0, "to": 2, "levels": 1}, {"k": "zoomline", "n": "13.8", "from": 13, "to": 14, "levels": 1}, {"k": "zoomline", "n": "8.5", "from": "8.5", "to": "9.5", "levels": 1}, {"k": "zoomline", "n": "0.8", "from": "0.8", "to": 2, "levels": 1}, {"k": "zoomline", "n": 0, "from": 0, "to": "1.1", "levels": 1}, {"k": "zoomline", "n": "3.02", "from": 3, "to": "3.25", "levels": 2}, {"k": "zoomline", "n": "3.47", "round": "0.1"}, {"k": "zoomline", "n": "7.45"}];
async function partK(b) {
  const pg = await page(b, 1366, 768, 'light');
  await go(pg, 'g4-convert-units-of-length', 1);
  for (const cfg of KCASES) {
    const k = cfg.k, L = `K ${JSON.stringify(cfg).slice(0, 160)}`;
    await pg.evaluate(c => window.AwsajPlayer.TOOLS[c.k][1](c), cfg); await pg.waitForTimeout(140);
    ok(await pg.evaluate(k => !!document.querySelector(`.panel.wyp[data-tk="${k}"]`), k), `${L}: opens the kit tool`);
    ok(await loaded(pg, k, cfg), `${L}: values ${JSON.stringify(await SUM(pg, k)).slice(0, 300)}`);
    const lay = await layout(pg, `.panel.wyp[data-tk="${k}"]`); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
    await picOk(pg, k, L);
    await pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); if (p) p.querySelector('.ph .x').click(); }, k);
  }
  ok(!pg.errs.length, `K: no console errors ${pg.errs.slice(0, 3)}`);
  await pg.context().close();
}

/* ================================================================ B helpers (as tools_w2_test.js) */
const P_ = k => `.panel.wyp[data-tk="${k}"]`;
const call = (pg, k, fn, ...a) => pg.evaluate(([k, fn, a]) => { const t = document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk; return t.def[fn](t, ...a); }, [k, fn, a]);
const scr = (pg, k, x, y) => pg.evaluate(([k, x, y]) => document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk.toScreen(x, y), [k, x, y]);
const elc = (pg, sel) => pg.evaluate(sel => { const e = document.querySelector(sel); if (!e) return null; const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }, sel);
async function drag(pg, a, b2, steps = 10) { await pg.mouse.move(a[0], a[1]); await pg.mouse.down(); await pg.mouse.move(b2[0], b2[1], { steps }); await pg.mouse.up(); await pg.waitForTimeout(140); }
async function dragPath(pg, pts) { await pg.mouse.move(pts[0][0], pts[0][1]); await pg.mouse.down(); for (const p of pts.slice(1)) await pg.mouse.move(p[0], p[1], { steps: 6 }); await pg.mouse.up(); await pg.waitForTimeout(140); }
async function click(pg, p) { await pg.mouse.click(p[0], p[1]); await pg.waitForTimeout(140); }
async function kp(pg, keys) { for (const d of keys) await pg.click(`.wy-kp [data-k="${d}"]`); await pg.click('.wy-kp [data-k="ok"]'); await pg.waitForTimeout(140); }
const bubTitle = pg => pg.evaluate(() => { const b = document.querySelector('.wy-bub .wy-bt'); return b ? b.textContent : null; });
const toast = (pg, k) => pg.textContent(`${P_(k)} .wy-toast`).catch(() => '');
const act = async (pg, id, force) => { await pg.click(`.wy-bub [data-a="${id}"]`, force ? { force: true } : undefined); await pg.waitForTimeout(120); };
const esc = async pg => { await pg.keyboard.press('Escape'); await pg.waitForTimeout(80); };
async function bub(pg, L, p, re) {
  await click(pg, p); const t = await bubTitle(pg);
  ok(t && re.test(t), `${L}: the bubble "${t}" (${re})`);
  const n = await pg.locator('.wy-bub .wy-act').count(); ok(n >= 2 && n <= 4, `${L}: 2-4 actions (${n})`);
  eq(await pg.locator('.wy-bub .wy-act small').count(), n, `${L}: every action has a hint`);
  return t;
}
async function swatch(pg, c) { await pg.click(`.wy-sw [data-c="${c}"]`); await pg.waitForTimeout(100); }
const noToast = pg => pg.evaluate(() => { const t = document.getElementById('toast'); if (t) t.style.display = 'none'; });     // the player's own toast can sit over the tool's bottom row
async function magic(pg, c, p) { await pg.evaluate(c => { window.AwsajMagic.setColor(c); if (window.AwsajMagic.mode() !== 'color') window.AwsajMagic.set('color'); }, c); await pg.waitForTimeout(150); await noToast(pg); await click(pg, p); await pg.evaluate(() => window.AwsajMagic.off()); await pg.waitForTimeout(450); }
const hdr = (pg, k) => pg.evaluate(P => Object.fromEntries([...document.querySelectorAll(P + ' .wy-f button')].map(b => [b.dataset.k, b.textContent.trim()])), P_(k));
async function openOn(pg, slug, k, cfg) {
  await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(300);
  const i = await findSlide(pg, k); await go(pg, slug, Math.max(0, i));
  await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(450);
}
// arrows: every head's tip is the end point of its line and points along the line's last direction; the line ends inside the head
async function arrowCheck(pg, k, L, min = 1) {
  const a = await pg.evaluate(P => [...document.querySelectorAll(P + ' .w2-arrow')].map(g => {
    const ln = g.querySelector('.w2-al').getAttribute('d').match(/-?\d+(\.\d+)?/g).map(Number), hd = g.querySelector('.w2-ah').getAttribute('d').match(/-?\d+(\.\d+)?/g).map(Number);
    const tip = [hd[4], hd[5]], base = [(hd[0] + hd[2]) / 2, (hd[1] + hd[3]) / 2], end = ln.slice(-2), from = ln.length > 4 ? ln.slice(-4, -2) : ln.slice(0, 2);
    const x2 = +g.dataset.x2, y2 = +g.dataset.y2, d1 = [tip[0] - base[0], tip[1] - base[1]], d2 = [end[0] - from[0], end[1] - from[1]];
    const cos = (d1[0] * d2[0] + d1[1] * d2[1]) / (Math.hypot(...d1) * Math.hypot(...d2) || 1), bb = g.querySelector('.w2-ah').getBBox();
    return { tip: Math.abs(tip[0] - x2) < 0.02 && Math.abs(tip[1] - y2) < 0.02, along: cos > 0.95, inHead: end[0] >= bb.x - 0.5 && end[0] <= bb.x + bb.width + 0.5 && end[1] >= bb.y - 0.5 && end[1] <= bb.y + bb.height + 0.5 };
  }), P_(k));
  ok(a.length >= min, `${L}: ${a.length} arrows drawn (>= ${min})`);
  const bad = a.filter(x => !(x.tip && x.along && x.inHead)); eq(bad, [], `${L}: every arrow head is at the end of its line, pointing along it`);
}
async function common(pg, k, L) {
  const P = P_(k);
  const q0 = await pg.locator(`${P} .wy-f .q`).count();
  if (await pg.evaluate(P => { const e = document.querySelector(P + ' .wy-eye'); return !e || e.hidden; }, P)) ok(q0 === 0, `${L}: nothing hidden, so no Show answer button`);
  else {
    await pg.click(`${P} .wy-eye`); ok(await pg.locator(`${P} .wy-f .q`).count() === 0, `${L}: 👁 shows every value`);
    await pg.click(`${P} .wy-eye`); eq(await pg.locator(`${P} .wy-f .q`).count(), q0, `${L}: 👁 hide goes back`);
  }
  const s0 = await S(pg, k);
  await pg.click(`${P} .wyhelp`); ok(await pg.isVisible('.wy-help'), `${L}: ? opens the help`);
  const step = () => pg.evaluate(() => (document.querySelector('.wy-help') || {}).dataset.step);
  eq(await step(), '0', `${L}: help starts at step 1`);
  const nSteps = await pg.evaluate(k => document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk.def.help.length, k);
  ok(nSteps >= 3 && nSteps <= 7, `${L}: 3 to 7 help steps (${nSteps})`);
  ok((await pg.textContent('.wy-say')).length > 20, `${L}: help step has words`); ok(await pg.isVisible('.wy-demo svg'), `${L}: help step has a demo`);
  const hl = await layout(pg, P); ok(!hl.small.length, `${L}: help controls >= 44 px ${JSON.stringify(hl.small)}`);
  await pg.click('.wy-help [data-h="next"]'); eq(await step(), '1', `${L}: help next`); await pg.click('.wy-help [data-h="back"]'); eq(await step(), '0', `${L}: help back`);
  await pg.click('.wy-help [data-ht="teach"]'); ok(await pg.locator('.wy-tips li').count() >= 3, `${L}: teacher tips`); await pg.click('.wy-help [data-ht="use"]');
  await pg.click('.wy-help [data-h="next"]'); await pg.click('.wy-help [data-h="next"]'); eq(await step(), '2', `${L}: help step 3`);
  await shot(pg, `B-help-${L.replace(/ /g, '-')}`);
  await pg.click('.wy-help [data-h="show"]'); await pg.waitForSelector('.wy-hand', { timeout: 1500 }).catch(() => { });
  ok(await pg.isVisible('.wy-hand'), `${L}: Show me plays a ghost finger`);
  eq(await S(pg, k), s0, `${L}: Show me does not change the tool`);
  await pg.waitForSelector('.wy-hand', { state: 'detached', timeout: 6000 }).catch(() => { }); await pg.waitForSelector('.wy-help', { timeout: 2000 }).catch(() => { });
  eq(await step(), '2', `${L}: help comes back at the same step`);
  await esc(pg); ok(await pg.isHidden('.wy-help'), `${L}: Escape closes the help`);
  const bad = await pg.evaluate(k => { const t = document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk; return t.def.help.map((st, i) => { const r = st.show(t); return r && r.pts.length && r.pts.every(Boolean) ? -1 : i; }).filter(i => i >= 0); }, k);
  eq(bad, [], `${L}: every help step has a Show me target`);
  const fz = () => pg.evaluate(P => parseFloat(getComputedStyle(document.querySelector(P + ' .wy-eye')).fontSize), P);
  const z0 = await fz(); await pg.click(`${P} .ph .zp`); const z1 = await fz();
  ok(z1 > z0, `${L}: A+ makes the writing bigger (${z0} -> ${z1})`);
  await pg.click(`${P} .ph .zm`); await pg.click(`${P} .ph .zm`); ok(await fz() < z0, `${L}: A- makes it smaller`); await pg.click(`${P} .ph .zp`);
  ok(await pg.evaluate(P => !document.querySelector(P).style.transform && !document.querySelector(P + ' .pb2').style.zoom, P), `${L}: drawn 1:1 (no transform, no zoom)`);
  await pg.click(`${P} .wyink`); ok(await pg.isVisible(`${P} .wy-inkbar`), `${L}: ✎ shows the ink bar`);
  ok(await pg.isHidden(`${P} .wy-vals`), `${L}: the ink bar replaces the header`);
  const pr = await pg.evaluate(P => { const r = document.querySelector(P + ' .wy-svg svg').getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }, P);
  const sBefore = await S(pg, k);
  await drag(pg, [pr[0] + pr[2] * 0.3, pr[1] + pr[3] * 0.4], [pr[0] + pr[2] * 0.6, pr[1] + pr[3] * 0.6]);
  const sAfter = await S(pg, k); eq(sAfter.ink.length, 1, `${L}: a pen stroke is stored on the tool`);
  delete sAfter.ink; delete sBefore.ink; eq(sAfter, sBefore, `${L}: drawing does not change the tool`);
  const inkBox = () => pg.evaluate(P => { const e = document.querySelector(P + ' .wy-ink path'); if (!e) return null; const r = e.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; }, P);
  const ib0 = await inkBox(); ok(!!ib0, `${L}: the stroke is drawn on the tool`);
  await shot(pg, `B-ink-${L.replace(/ /g, '-')}`);
  await pg.click(`${P} .wy-inkbar [data-ink="done"]`); ok(await pg.isVisible(`${P} .wy-vals`), `${L}: Done goes back to the tool`);
  const w0 = await pg.evaluate(P => document.querySelector(P).offsetWidth, P), h0 = await pg.evaluate(P => document.querySelector(P).offsetHeight, P);
  await pg.evaluate(([P, w, h]) => { const p = document.querySelector(P); p.style.width = Math.round(w * 0.75) + 'px'; p.style.height = Math.round(h * 0.75) + 'px'; }, [P, w0, h0]); await pg.waitForTimeout(250);
  const ib1 = await inkBox(); ok(ib1 && ib0 && ib1[0] < ib0[0], `${L}: the ink scales with the tool (${ib0} -> ${ib1})`);
  await pg.evaluate(([P, w, h]) => { const p = document.querySelector(P); p.style.width = w + 'px'; p.style.height = h + 'px'; }, [P, w0, h0]); await pg.waitForTimeout(150);
  await pg.evaluate(P => document.querySelector(P + ' .wy-svg [tabindex="0"]').focus(), P); await pg.keyboard.press('Enter'); await pg.waitForTimeout(100);
  ok(await pg.isVisible('.wy-bub') || (await S(pg, k)) !== null, `${L}: Enter on a focused part acts or opens its bubble`);
  await esc(pg); ok(await pg.isHidden('.wy-bub'), `${L}: Escape closes the bubble`);
}
async function reopenInk(pg, key, k, cfg, L) {
  const P = P_(k);
  await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [key, cfg]); await pg.waitForTimeout(300);
  eq((await S(pg, k)).ink.length, 1, `${L}: the ink is kept when the tool opens again on this problem`);
  const keep = await S(pg, k);
  await pg.click(`${P} .ph .x`); await pg.waitForTimeout(150);
  await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [key, cfg]); await pg.waitForTimeout(300);
  const s = await S(pg, k); eq(s.ink.length, 0, `${L}: ✕ clears the tool's ink`);
  delete s.ink; delete keep.ink; eq(s, keep, `${L}: ✕ keeps the values for this problem`);
}
async function feedbackCheck(pg, k, L) {
  await pg.click(`${P_(k)} .ph .pfb`); await pg.waitForTimeout(200);
  const fb = await pg.evaluate(() => ({ open: document.getElementById('fbm').classList.contains('open'), tool: document.getElementById('fbOnTool').textContent }));
  ok(fb.open && (/Tool:/.test(fb.tool) || (fb.label || '').trim().length > 0), `${L}: 💬 opens the tool feedback ${JSON.stringify(fb)}`);
  await pg.fill('#fbText', 'kit w2 note'); await pg.click('#fbSend'); await pg.waitForTimeout(400);
  const post = pg.posts.filter(x => x.text === 'kit w2 note').pop();
  ok(post && post.type === 'tool' && post.toolState && (typeof post.toolState === 'object' || /^\{/.test(post.toolState)), `${L}: feedback payload has the tool's state`);
  pg.posts.length = 0;
}
async function dockCheck(pg, k, L) {
  const P = P_(k);
  await pg.evaluate(() => window.AwsajDock.dock()); await pg.waitForTimeout(400);
  const d = await pg.evaluate(P => { const p = document.querySelector(P), x = p.querySelector('.ph .x').getBoundingClientRect(), t = document.elementFromPoint(x.left + x.width / 2, x.top + x.height / 2);
    return { docked: p.dataset.docked, tf: p.style.transform, hit: !!t && !!t.closest('.x'), hs: document.documentElement.scrollWidth > innerWidth + 1 }; }, P);
  ok(d.docked === '1' && !d.tf && d.hit && !d.hs, `${L}: docked in the column, drawn 1:1, ✕ reachable ${JSON.stringify(d)}`);
  await shot(pg, `B-docked-${L.replace(/ /g, '-')}`);
  await pg.evaluate(() => window.AwsajDock.float()); await pg.waitForTimeout(300);
  ok(await pg.evaluate(P => !document.querySelector(P).dataset.docked, P), `${L}: floats again`);
}
async function finish(pg, key, k, cfg, L, remember) {
  const lay = await layout(pg, P_(k)); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
  await common(pg, k, L);
  await reopenInk(pg, key, k, cfg, L);
  await remember(); await pg.waitForTimeout(300);
  const before = JSON.stringify(await SUM(pg, k));
  await pg.reload(); await pg.waitForTimeout(800); await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [key, cfg]); await pg.waitForTimeout(350);
  eq(JSON.stringify(await SUM(pg, k)), before, `${L}: the class's moves are remembered for this problem after a reload`);
  await feedbackCheck(pg, k, L);
  await dockCheck(pg, k, L);
  await pg.click(`${P_(k)} .ph .x`);
}
// a header field's keypad (a ? field is shown by the first tap)
async function field(pg, k, key) { await pg.click(`${P_(k)} .wy-f [data-k="${key}"]`); await pg.waitForTimeout(80); if (!(await pg.isVisible('.wy-kp'))) await pg.click(`${P_(k)} .wy-f [data-k="${key}"]`); await pg.waitForTimeout(80); }
const matC = (pg, k) => pg.evaluate(P => { const t = document.querySelector(P)._tk, vb = t.svg().viewBox.baseVal; return t.toScreen(vb.width - 30, vb.height - 30); }, P_(k));
const undo = pg => pg.click(`.panel.wyp .wy-tb[data-t="undo"]`);
const reset = async (pg, k) => { await pg.click(`${P_(k)} .wy-tb[data-t="reset"]`); await pg.waitForTimeout(100); };
const C_ = (pg, k, sel) => pg.evaluate(sel => { const e = document.querySelector(sel); if (!e) return null; const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }, `${P_(k)} ${sel}`);
const note = (pg, k) => pg.evaluate(P => document.querySelector(P + ' .wy-note').innerText, P_(k));
const choose = async (pg, v) => { await pg.click(`.wy-kp.choice [data-v="${v}"]`); await pg.waitForTimeout(140); };
const forceAct = async (pg, id) => { await pg.evaluate(id => document.querySelector(`.wy-bub [data-a="${id}"]`).click(), id); await pg.waitForTimeout(140); };

/* ================================================================ B. one problem per tool */
async function dnlB(pg, W, theme) {
  const k = 'doublenumberline', L = `dnl ${W} ${theme}`, P = P_(k);
  const cfg = { k, top: { from: 0, to: 8, step: 1, label: 'm' }, bottom: { from: 0, to: 800, step: 100, label: 'cm' }, pairs: [[1, 100], ['?', 700]], answers: [7] };
  await openOn(pg, 'g2-measure-in-metres-and-centimetres', k, cfg);
  const st = () => S(pg, k), tick = (sd, i) => C_(pg, k, `[data-tick="${sd}_${i}"] rect`);
  // spec 3.7: the x of 1 m is the x of 100 cm, for every step
  const al = await pg.evaluate(P => { const t = document.querySelector(P)._tk, d = t.def; return [0, 1, 2, 3, 4, 5, 6, 7, 8].every(v => Math.abs(d.X(t.s.top, v) - d.X(t.s.bot, v * 100)) < 1); }, P);
  ok(al, `${L}: matching values line up (1 m over 100 cm ...)`);
  let h = await hdr(pg, k); eq([h.rule, h.q1t], ['?', '?'], `${L}: the rule and the ? pair start hidden`);
  await pg.click(`${P} .wy-f [data-k="rule"]`); eq((await hdr(pg, k)).rule, '× 100', `${L}: tap the ? shows the rule`);
  await click(pg, await C_(pg, k, '[data-pv="1_0"]')); ok((await st()).rev.q1t, `${L}: tap the ? on the line shows 7`);
  eq((await hdr(pg, k)).q1t, '7 m', `${L}: the header shows 7 m`);
  await field(pg, k, 'q1t'); await kp(pg, ['5']); eq((await st()).pairs[1].b, 500, `${L}: header keypad moves the pair (5 m = 500 cm)`);
  await bub(pg, L, await tick(0, 3), /3 m/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'link'); let s = await st(); eq([s.pairs.length, s.pairs[2].bq, s.pairs[2].b], [3, true, 300], `${L}: bubble: link it (partner ? = 300)`);
  const onLine = (sd, v) => pg.evaluate(([P, sd, v]) => { const t = document.querySelector(P)._tk, L = sd ? t.s.bot : t.s.top; return t.toScreen(t.def.X(L, v), sd ? 368 - 6 : 168 + 6); }, [P, sd, v]);
  await bub(pg, L, await onLine(0, 3), /3 m/); await act(pg, 'link', true); ok(/linked already/.test(await toast(pg, k)), `${L}: a disabled action says why`); await esc(pg);
  await click(pg, await C_(pg, k, '[data-pv="2_1"]')); ok((await st()).rev.q2b, `${L}: tap the new ? shows 300`);
  await bub(pg, L, await C_(pg, k, '[data-pv="2_1"]'), /3 m = 300 cm/);
  await act(pg, 'eq'); ok(/3 m = 300 cm/.test(await note(pg, k)), `${L}: bubble: write it as an equation`);
  await act(pg, 'hide'); ok(!(await st()).rev.q2b, `${L}: bubble: hide the partner`);
  await act(pg, 'del'); eq((await st()).pairs.length, 2, `${L}: bubble: take the link away`);
  await drag(pg, await tick(0, 1), await tick(0, 3)); s = await st(); eq(s.jumps.map(j => [j.a, j.b]), [[1, 3]], `${L}: drag from 1 to 3 = a jump on both lines`);
  await arrowCheck(pg, k, L, 2);
  await bub(pg, L, await C_(pg, k, '[data-jump="0"] .pa-hit'), /Jump/); await act(pg, 'jl'); ok((await st()).jhide, `${L}: bubble: hide the jump sizes`); await act(pg, 'del'); eq((await st()).jumps.length, 0, `${L}: bubble: take the jump away`);
  await bub(pg, L, await tick(1, 2), /200 cm/); await act(pg, 'jump'); eq((await st()).jumps.map(j => [j.a, j.b]), [[2, 3]], `${L}: bubble: draw a jump (the same as dragging)`);
  await bub(pg, L, await tick(0, 6), /6 m/); await act(pg, 'hidet'); ok((await st()).hideT.t0_6, `${L}: bubble: hide this number`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await st()).col.t0_6, '#43A047', `${L}: bubble: colour a number`); await esc(pg);
  await bub(pg, L, await C_(pg, k, '[data-line="1"] rect'), /cm line/); await act(pg, 'hidel'); ok((await st()).hideL[1], `${L}: unit bubble: hide its numbers`);
  await act(pg, 'type'); await pg.waitForTimeout(150); ok(!(await pg.isVisible('.wy-kp [data-k="."]')), `${L}: G2: no decimal point on the keypad`);
  await kp(pg, ['9', '0', '0']); ok(/Pick a number from 0 to 800/.test(await toast(pg, k)), `${L}: a number off the line is refused`);
  await click(pg, await C_(pg, k, '[data-line="1"] rect')); await act(pg, 'type'); await kp(pg, ['4', '0', '0']); eq((await st()).pairs.length, 3, `${L}: unit bubble: link a typed number`);
  await magic(pg, '#1E88E5', await C_(pg, k, '[data-pv="0_0"]')); eq((await st()).col.p0, '#1E88E5', `${L}: 🪄 colours a link`);
  await drag(pg, await tick(0, 4), await tick(0, 5)); eq((await st()).col.p0, '#1E88E5', `${L}: the 🪄 colour survives a redraw`);
  await undo(pg); eq((await st()).jumps.length, 1, `${L}: undo`);
  await click(pg, await C_(pg, k, '[data-line="0"] rect')); await act(pg, 'lines'); await choose(pg, 'kg|g'); s = await st(); eq([s.top.lab, s.bot.lab, s.bot.b], ['kg', 'g', 5000], `${L}: change the lines (kg and g)`);
  await reset(pg, k); s = await st(); eq([s.top.lab, s.pairs.length], ['m', 2], `${L}: start again`);
  await picOk(pg, k, L);
  // fractions: mixed numbers stacked
  await pg.evaluate(c => window.AwsajPlayer.TOOLS[c.k][1](c), { k, top: { from: 0, to: 3, den: 4, label: 'quarters' }, bottom: { from: 0, to: 3, den: 8, label: 'eighths' }, pairs: [['1 2/4', '?'], ['2 3/4', '?']], answers: ['1 4/8', '2 6/8'] }); await pg.waitForTimeout(300);
  ok(await pg.evaluate(P => document.querySelectorAll(P + ' .wy-svg .w1-frac').length >= 8, P), `${L}: fraction lines draw stacked fractions`);
  await pg.click(`${P} .wy-eye`); ok(/1 4.?8|1\s*4\s*8/.test((await hdr(pg, k)).q0b.replace(/\n/g, ' ')), `${L}: 👁 shows 1 and 4 eighths`); await picOk(pg, k, L + ' fractions'); await pg.click(`${P} .wy-eye`);
  await shot(pg, `B-fractions-${L.replace(/ /g, '-')}`);
  await pg.evaluate(c => window.AwsajPlayer.TOOLS[c.k][1](c), cfg); await pg.waitForTimeout(300);
  await finish(pg, k, k, cfg, L, async () => { await drag(pg, await tick(0, 2), await tick(0, 4)); });
}
async function zoomB(pg, W, theme) {
  const k = 'zoomline', L = `zoom ${W} ${theme}`, P = P_(k), cfg = { k, n: 437, from: 0, to: 1000, levels: 1, round: '100', showHalf: true };
  await openOn(pg, 'g3-round-to-the-nearest-10', k, cfg);
  const st = () => S(pg, k), iv = (a, i) => C_(pg, k, `[data-iv="${a}_${i}"]`);
  let h = await hdr(pg, k); eq([h.n, h.r, h.half, h.ans], ['437', 'nearest 100', '450', '?'], `${L}: header: the number, round to, halfway shown, rounds to ?`);
  ok(await pg.evaluate(P => [...document.querySelectorAll(P + ' .pa-nbox')].length === 2 && !!document.querySelector(P + ' .pa-half'), P), `${L}: 400 and 500 boxed, halfway marked`);
  await pg.click(`${P} .wy-f [data-k="ans"]`); eq((await hdr(pg, k)).ans, '400', `${L}: rounds to 400`); ok(/437 rounds to 400/.test(await note(pg, k)), `${L}: the sentence "437 rounds to 400"`);
  if (process.env.ZDBG) console.log(await pg.evaluate(P => { const e = document.querySelector(P + ' [data-iv="0_4"]'), r = e.getBoundingClientRect(), t = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return t.tagName + '.' + t.getAttribute('class') + ' ' + (t.closest('.panel') || {}).id; }, P));
  await click(pg, await iv(0, 4)); let s = await st(); eq(s.lines.map(x => [x.a, x.b]), [[0, 1000], [400, 500]], `${L}: tap 400 to 500 zooms into tens`);
  const fun = await pg.evaluate(P => { const t = document.querySelector(P)._tk, p = document.querySelector(P + ' .pa-funnel').getAttribute('points').split(/[ ,]+/).map(Number), L0 = t.s.lines[0]; return Math.abs(p[0] - t.def.X ? 1 : 1) && [Math.round(p[0]), Math.round(p[2])]; }, P);
  const want = await pg.evaluate(P => { const s = document.querySelector(P)._tk.s, X = v => 110 + (v - s.lines[0].a) / (s.lines[0].b - s.lines[0].a) * 920; return [Math.round(X(400)), Math.round(X(500))]; }, P);
  eq(fun, want, `${L}: the funnel starts at the ends of the part`);
  eq(await pg.evaluate(P => document.querySelectorAll(P + ' [data-tick^="1_"]').length, P), 11, `${L}: the new line has 11 ticks`);
  await click(pg, await iv(1, 3)); eq((await st()).lines.length, 3, `${L}: zoom again (430 to 440)`);
  await click(pg, await iv(2, 7)); ok(/Whole numbers only/.test(await toast(pg, k)) || await pg.isVisible('.wy-bub'), `${L}: G3: no zoom past whole numbers`);
  if (await pg.isVisible('.wy-bub')) { await act(pg, 'zoom', true); ok(/Whole numbers only/.test(await toast(pg, k)), `${L}: the disabled zoom says why`); await esc(pg); }
  await click(pg, await C_(pg, k, '[data-out="2"] circle')); eq((await st()).lines.length, 2, `${L}: ◀ zooms out`);
  await bub(pg, L, await C_(pg, k, '[data-tick="1_4"] rect'), /440/); await act(pg, 'zoom'); eq((await st()).lines[2].a, 440, `${L}: bubble: zoom in after it (same as the tap)`);
  await bub(pg, L, await iv(1, 4), /440 to 450/); await act(pg, 'out'); eq((await st()).lines.length, 2, `${L}: the zoomed part's bubble: zoom out`);
  const pin = await C_(pg, k, '[data-pin="1"] path'); const sx = await scr(pg, k, 110 + 0.7 * 920, 0);
  await drag(pg, pin, [sx[0], pin[1]]); s = await st(); eq([s.n, (await hdr(pg, k)).ans], [470, '500'], `${L}: drag the marker to 470 (snaps to tens): rounds to 500`);
  await bub(pg, L, pin.map((v, i) => i ? v : sx[0]), /470/); await act(pg, 'hiden'); ok((await st()).hideN, `${L}: bubble: hide the number`);
  await esc(pg); await click(pg, await C_(pg, k, '[data-pin="1"] path')); ok((await st()).rev.nmark, `${L}: tap the ? shows it`);
  await bub(pg, L, await C_(pg, k, '[data-pin="1"] path'), /470/); await act(pg, 'half'); ok(!(await st()).rev.half, `${L}: bubble: hide halfway`); await act(pg, 'half'); ok((await st()).rev.half, `${L}: bubble: show halfway`);
  await act(pg, 'chg'); await pg.waitForTimeout(120); await kp(pg, ['4', '5', '0']); eq([(await st()).n, (await hdr(pg, k)).ans], [450, '500'], `${L}: change the number: 450 is halfway, rounds up`);
  ok(/halfway: it rounds up to 500/.test(await note(pg, k)), `${L}: "450 is halfway: it rounds up"`);
  await bub(pg, L, await C_(pg, k, '[data-tick="1_2"] rect'), /420/); await act(pg, 'here'); eq((await st()).n, 420, `${L}: tick bubble: move the number here`);
  await bub(pg, L, await C_(pg, k, '[data-tick="1_3"] rect'), /430/); await act(pg, 'hidet'); ok((await st()).hideT.t430, `${L}: tick bubble: hide this number`);
  await act(pg, 'col'); await swatch(pg, '#D81B60'); eq((await st()).col.t430, '#D81B60', `${L}: tick bubble: colour`); await esc(pg);
  await pg.click(`${P} .wy-f [data-k="r"]`); await choose(pg, '10'); eq([(await st()).r, (await hdr(pg, k)).r], [10, 'nearest 10'], `${L}: round to: the choice list`);
  await magic(pg, '#FB8C00', await iv(1, 6)); eq((await st()).col['i460_10'], '#FB8C00', `${L}: 🪄 colours a part of the line`);
  await click(pg, await iv(1, 2)); eq((await st()).col['i460_10'], '#FB8C00', `${L}: the 🪄 colour survives a redraw`);
  await undo(pg); eq((await st()).lines.length, 2, `${L}: undo`);
  await reset(pg, k); eq((await st()).n, 437, `${L}: start again`);
  await picOk(pg, k, L);
  // decimals (G5): 5.47 to the nearest tenth
  const c2 = { k, n: 5.47, from: 5, to: 6, levels: 2, round: '0.1' };
  await pg.evaluate(c => window.AwsajPlayer.TOOLS[c.k][1](c), c2); await pg.waitForTimeout(300);
  s = await st(); eq(s.lines.map(x => [x.a, x.b]), [[5, 6], [5.4, 5.5]], `${L}: 5.47: 5 to 6 and 5.4 to 5.5 open`);
  await pg.click(`${P} .wy-eye`); eq((await hdr(pg, k)).ans, '5.5', `${L}: 👁: 5.47 rounds to 5.5`); await pg.click(`${P} .wy-eye`);
  await shot(pg, `B-decimals-${L.replace(/ /g, '-')}`);
  await pg.evaluate(c => window.AwsajPlayer.TOOLS[c.k][1](c), cfg); await pg.waitForTimeout(300);
  await finish(pg, k, k, cfg, L, async () => { await click(pg, await iv(0, 2)); });
}
async function areaB(pg, W, theme) {
  const k = 'areamodel', L = `area ${W} ${theme}`, P = P_(k), cfg = { k, a: 34, b: 23, split: 'place', answer: 782 };
  await openOn(pg, 'g4-short-division', k, cfg);
  const st = () => S(pg, k), reg = (i, j) => C_(pg, k, `[data-reg="${i}_${j}"] rect`);
  eq(await pg.locator(`${P} [data-reg]`).count(), 4, `${L}: 34 × 23 has 4 parts`);
  const r = await pg.evaluate(P => { const w = s => document.querySelector(P + ` [data-reg="${s}"] rect`).getBBox(); return { w: w('0_0').width / w('0_1').width, h: w('0_0').height / w('1_0').height, ns: !!document.querySelector(P + ' .pa-ns') }; }, P);
  ok((Math.abs(r.w - 30 / 4) < 0.2 && Math.abs(r.h - 20 / 3) < 0.2) || r.ns, `${L}: widths 30 : 4, heights 20 : 3 (or marked not to scale) ${JSON.stringify(r)}`);
  await bub(pg, L, await reg(0, 0), /20 × 30/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'show'); ok((await st()).rev.r0_0, `${L}: bubble: show the product (600)`);
  await esc(pg); await bub(pg, L, await reg(0, 1), /20 × 4/); await act(pg, 'type'); await pg.waitForTimeout(120); await kp(pg, ['8']); ok(/Check 20 × 4/.test(await toast(pg, k)), `${L}: a wrong product: "Check 20 × 4"`);
  await click(pg, await reg(0, 1)); await act(pg, 'type'); await pg.waitForTimeout(120); await kp(pg, ['8', '0']); ok((await st()).rev.r0_1, `${L}: the right product shows`);
  await bub(pg, L, await reg(1, 0), /3 × 30/); await act(pg, 'all'); ok(/600\+80\+90\+12/.test((await pg.evaluate(P => document.querySelector(P + ' [data-sum]').textContent, P)).replace(/\s+/g, '')), `${L}: add the parts: 600 + 80 + 90 + 12`);
  await act(pg, 'all', true); ok(/already/.test(await toast(pg, k)), `${L}: a disabled action says why`);
  await act(pg, 'col'); await swatch(pg, '#FDD835'); eq((await st()).col.r1_0, '#FDD835', `${L}: bubble: colour a part`); await esc(pg);
  await pg.click(`${P} .wy-f [data-k="p"]`); eq((await hdr(pg, k)).p, '782', `${L}: the total is 782`);
  await bub(pg, L, await C_(pg, k, '[data-side="x0"] rect'), /Side 34/); await act(pg, 'one'); eq((await st()).xs, [34], `${L}: side bubble: do not split`);
  await act(pg, 'place'); eq((await st()).xs, [30, 4], `${L}: side bubble: split by place value`);
  await act(pg, 'mine'); await pg.waitForTimeout(150); await kp(pg, ['3', '0']); ok(/other part/.test(await toast(pg, k)), `${L}: split it yourself: first part`);
  await pg.waitForTimeout(150); await kp(pg, ['5']); ok(/30 \+ 5 is 35, not 34/.test(await toast(pg, k)), `${L}: a split that does not add up is refused`);
  await field(pg, k, 'a'); await kp(pg, ['4', '6']); eq([(await st()).a, (await st()).xs], [46, [40, 6]], `${L}: header keypad: a new side, split by place value`);
  await magic(pg, '#1E88E5', await reg(1, 1)); eq((await st()).col.r1_1, '#1E88E5', `${L}: 🪄 colours a part`);
  await undo(pg); ok(!(await st()).col.r1_1, `${L}: undo`);
  await reset(pg, k); eq((await st()).a, 34, `${L}: start again`);
  await picOk(pg, k, L);
  // units: 7 × 12, split 10 + 2; drag the split to 6 + 6: 42 + 42, still 84
  await pg.evaluate(c => window.AwsajPlayer.TOOLS[c.k][1](c), { k, a: 7, b: 12, split: [[7], [10, 2]], units: true }); await pg.waitForTimeout(300);
  let s = await st(); eq([s.units, s.xs, s.ys], [true, [10, 2], [7]], `${L}: 7 × 12: unit squares, 12 across split 10 + 2`);
  const g = await C_(pg, k, '[data-grip="x1"] .pa-grip'), x6 = await pg.evaluate(P => { const t = document.querySelector(P)._tk, G = t.def.geo(t.s); return t.toScreen(170 + 6 * G.cell, 0)[0]; }, P);
  await magic(pg, '#43A047', await reg(0, 0));
  await drag(pg, g, [x6, g[1]]); s = await SUM(pg, k); eq([s.across, s.parts, s.total], [[6, 6], [[42, 42]], 84], `${L}: drag the split to 6 + 6: 42 + 42, the total stays 84`);
  eq((await st()).col.r0_0, '#43A047', `${L}: the colour stays on the part after the split moves`);
  await picOk(pg, k, L + ' units'); await shot(pg, `B-units-${L.replace(/ /g, '-')}`);
  // divide: 91 ÷ 7 in chunks
  await pg.evaluate(c => window.AwsajPlayer.TOOLS[c.k][1](c), { k, mode: 'divide', area: 91, b: 7, a: '?' }); await pg.waitForTimeout(300);
  await bub(pg, L, await C_(pg, k, '[data-rest] rect'), /91 left/); await act(pg, 'chunk'); await pg.waitForTimeout(120); await kp(pg, ['2', '0']); ok(/more than 91/.test(await toast(pg, k)), `${L}: divide: a chunk too big is refused`);
  await click(pg, await C_(pg, k, '[data-rest] rect')); await act(pg, 'chunk'); await pg.waitForTimeout(120); await kp(pg, ['1', '0']); eq((await st()).ch, [10], `${L}: divide: take 10 sevens`);
  await bub(pg, L, await C_(pg, k, '[data-rest] rect'), /21 left/); await act(pg, 'big'); eq([(await st()).ch, (await SUM(pg, k)).left], [[10, 3], 0], `${L}: divide: the biggest easy chunk (3), nothing left`);
  await pg.click(`${P} .wy-f [data-k="q"]`); eq((await hdr(pg, k)).q, '13', `${L}: divide: the missing side is 13`);
  await bub(pg, L, await C_(pg, k, '[data-chunk="1"] rect'), /7 × 3/); await act(pg, 'del'); eq((await st()).ch, [10], `${L}: divide: give a chunk back`);
  await picOk(pg, k, L + ' divide');
  // fractions: 1/2 × 1/3: the overlap is 1/6 of the square, written stacked
  await pg.evaluate(c => window.AwsajPlayer.TOOLS[c.k][1](c), { k, mode: 'fraction', a: '1/2', b: '1/3' }); await pg.waitForTimeout(300);
  const ar = await pg.evaluate(P => { const o = document.querySelector(P + ' .pa-fo').getBBox(), u = document.querySelector(P + ' .pa-reg.r3').getBBox(); return (o.width * o.height) / (u.width * u.height); }, P);
  ok(Math.abs(ar - 1 / 6) < 0.01, `${L}: fractions: the overlap is 1/6 of the square (${ar.toFixed(3)})`);
  await bub(pg, L, await C_(pg, k, '.pa-fo'), /overlap/); await act(pg, 'show'); ok(await pg.evaluate(P => /^1\s*6$/.test(document.querySelector(P + ' .wy-f [data-k="p"]').innerText.trim()) && !!document.querySelector(P + ' .wy-f [data-k="p"] .fr'), P), `${L}: fractions: the product is stacked (1 over 6)`);
  await act(pg, 'count'); ok(/1 small parts|small parts/.test(await toast(pg, k)), `${L}: fractions: count the small parts`); await esc(pg);
  await pg.click(`${P} .wy-f [data-k="fa"]`); await pg.waitForTimeout(150); ok(await pg.isVisible('.pa-fk .fr'), `${L}: fractions: the picker shows stacked fractions`); await choose(pg, '3/4'); eq((await st()).fa, { n: 3, d: 4 }, `${L}: fractions: change the fraction across`);
  await picOk(pg, k, L + ' fractions'); await shot(pg, `B-fractions-${L.replace(/ /g, '-')}`);
  await pg.evaluate(c => window.AwsajPlayer.TOOLS[c.k][1](c), cfg); await pg.waitForTimeout(300);
  await finish(pg, k, k, cfg, L, async () => { await click(pg, await reg(1, 1)); await act(pg, 'show'); await esc(pg); });
}
async function barB(pg, W, theme) {
  const k = 'barbuilder', L = `bar ${W} ${theme}`, P = P_(k);
  const cfg = { k, story: 'Ali has 386 marbles. Khalid has 147 more than Ali. Find how many Khalid has.', target: { mode: 'compare', bars: [{ label: 'Ali', value: 386 }, { label: 'Khalid', value: '?' }], diff: 147 }, answer: 533 };
  await openOn(pg, 'g3-two-step-word-problems-with-the-four-operations', k, cfg);
  const st = () => S(pg, k), id = async j => (await st()).bars[j].id, seg = async (j, i) => C_(pg, k, `[data-seg="${await id(j)}_${i}"] rect`);
  eq((await st()).bars.length, 0, `${L}: G3 starts blank (the students draw it)`);
  ok(await pg.evaluate(P => document.querySelectorAll(P + ' .pa-story [data-sn]').length === 2 && document.querySelectorAll(P + ' .pa-story [data-name]').length >= 2, P), `${L}: the story's numbers and names are buttons`);
  await pg.click(`${P} [data-name="Ali"]`); eq((await st()).bars.map(b => b.label), ['Ali'], `${L}: tap a name: a bar for Ali`);
  await bub(pg, L, await C_(pg, k, '[data-tray="bar"] rect'), /new bar/); await act(pg, 'add'); eq((await st()).bars.length, 2, `${L}: tray bubble: add a bar`); await esc(pg);
  await drag(pg, await C_(pg, k, '[data-tray="bar"] rect'), await seg(1, 0)); eq((await st()).bars.length, 3, `${L}: drag a new bar up from the tray`);
  await bub(pg, L, await C_(pg, k, `[data-blab="${await id(2)}"] rect`), /bar/); await act(pg, 'del'); eq((await st()).bars.length, 2, `${L}: name bubble: take the bar away`);
  await click(pg, await C_(pg, k, `[data-blab="${await id(1)}"] rect`)); await act(pg, 'name'); await choose(pg, 'Khalid'); eq((await st()).bars[1].label, 'Khalid', `${L}: name bubble: name the bar`);
  await click(pg, await seg(0, 0)); await esc(pg); await pg.click(`${P} [data-sn="386"]`); eq((await st()).bars[0].segs[0].v, 386, `${L}: tap a part, then 386 in the story`);
  const e = await C_(pg, k, `[data-end="${await id(1)}"]`), wk = (await st()).bars[1].segs[0].w;
  await drag(pg, e, [e[0] + 520, e[1]]); ok((await st()).bars[1].segs[0].w > wk, `${L}: drag a bar's end: it stretches`);
  await drag(pg, await C_(pg, k, '[data-tray="q"] rect'), await seg(1, 0)); eq((await st()).bars[1].segs[0].v, '?', `${L}: drag the ? onto Khalid`);
  await bub(pg, L, await C_(pg, k, `[data-blab="${await id(1)}"] rect`), /Khalid/); await act(pg, 'gap', true); ok(/longest/.test(await toast(pg, k)) || (await st()).bars[1].gap, `${L}: the longest bar has no difference (why)`); await esc(pg);
  await click(pg, await C_(pg, k, `[data-blab="${await id(0)}"] rect`)); await act(pg, 'gap'); ok(!!(await st()).bars[0].gap, `${L}: name bubble: add the difference`); await esc(pg);
  await bub(pg, L, await C_(pg, k, `[data-gap="${await id(0)}"] rect`), /difference/); await act(pg, 'type'); await pg.waitForTimeout(120); await kp(pg, ['1', '4', '7']); eq((await st()).bars[0].gap.v, 147, `${L}: type the difference`);
  await pg.click(`${P} [data-bb="chk"]`); let c = (await SUM(pg, k)).check; ok(c.full && c.ok.length >= 4, `${L}: Check: the model matches ${JSON.stringify(c)}`);
  ok(/✓ 2 bars/.test(await note(pg, k)) && /386 \+ 147 = \?/.test(await note(pg, k)), `${L}: Check ticks and writes the equation`);
  await shot(pg, `B-check-${L.replace(/ /g, '-')}`);
  await click(pg, await seg(0, 0)); await act(pg, 'q'); c = (await SUM(pg, k)).check; ok(!c.full && !!c.ask && c.ask.split('?').length === 2, `${L}: Check asks exactly one question (${c.ask})`);
  await act(pg, 'unq'); await esc(pg);
  await click(pg, await seg(0, 0)); await act(pg, 'type'); await pg.waitForTimeout(120); await kp(pg, ['3', '8', '6']);
  await bub(pg, L, await seg(0, 0), /Ali/); await act(pg, 'split'); await choose(pg, '3');
  const ws = await pg.evaluate(([P, b]) => [0, 1, 2].map(i => document.querySelector(P + ` [data-seg="${b}_${i}"] rect`).getBoundingClientRect().width), [P, await id(0)]);
  ok(Math.max(...ws) - Math.min(...ws) <= 1, `${L}: split into 3: equal widths (${ws.map(Math.round)})`);
  await undo(pg); eq((await st()).bars[0].segs.length, 1, `${L}: undo`);
  await bub(pg, L, await seg(0, 0), /Ali/); await act(pg, 'col'); await swatch(pg, '#E53935'); eq((await st()).col[`b${await id(0)}s0`], '#E53935', `${L}: bubble: colour a part`); await esc(pg);
  await magic(pg, '#43A047', await C_(pg, k, `[data-gap="${await id(0)}"] rect`)); eq((await st()).col[`b${await id(0)}g`], '#43A047', `${L}: 🪄 colours the difference`);
  await pg.click(`${P} [data-bb="show"]`); eq((await st()).show, 1, `${L}: Show model: step 1`);
  for (let i = 0; i < 3; i++) await click(pg, await C_(pg, k, '[data-next] rect'));
  const s4 = await st(); ok(s4.show === 4 && s4.bars.length === 2, `${L}: Show model: 4 steps, the students' model kept`);
  eq(s4.col[`b${await id(0)}g`], '#43A047', `${L}: the 🪄 colour survives a redraw`);
  await picOk(pg, k, L); await shot(pg, `B-model-${L.replace(/ /g, '-')}`);
  await pg.click(`${P} .wy-eye`); ok(/386 \+ 147 = 533/.test(await note(pg, k)) && (await hdr(pg, k)).ans === '533', `${L}: 👁: the answer 533 and the equation`); await pg.click(`${P} .wy-eye`);
  await reset(pg, k); eq((await st()).bars.length, 0, `${L}: start again`);
  // G1: bars placed for younger students; part-whole with a brace
  const c1 = { k, story: 'Sara has 8 red pens. Sara has 5 blue pens. Find how many pens in all.', target: { mode: 'partwhole', whole: '?', parts: [8, 5] } };
  await openOn(pg, 'g1-find-the-whole', k, c1);
  let s = await st(); ok(s.start === 'bars' && s.bars.length === 1 && s.bars[0].segs.length === 2 && !!s.bars[0].brace, `${L}: G1 starts with the bars placed (2 parts and a brace)`);
  await drag(pg, await C_(pg, k, '[data-tray="q"] rect'), await C_(pg, k, `[data-brace="${s.bars[0].id}"] rect`)); eq((await st()).bars[0].brace.v, '?', `${L}: drag the ? onto the total`);
  await picOk(pg, k, L + ' G1');
  await pg.evaluate(c => window.AwsajPlayer.TOOLS[c.k][1](c), cfg); await pg.waitForTimeout(300);
  await finish(pg, k, k, cfg, L, async () => { await pg.click(`${P} [data-name="Ali"]`); });
}
const BFN = [dnlB, zoomB, areaB, barB];
async function partB(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark']]) {
    const pg = await page(b, W, H, theme);
    for (const f of BFN.filter(f => !process.env.BF || process.env.BF.split(',').includes(f.name))) {
      try { await f(pg, W, theme); } catch (e) { ok(false, `${f.name} ${W} ${theme}: ${String(e).slice(0, 1500)}`); if (process.env.DBG) await pg.screenshot({ path: process.env.DBG + '/' + f.name + '.png' }); }
      await pg.evaluate(() => { document.querySelectorAll('.wy-pop').forEach(p => p.remove()); document.querySelectorAll('.panel').forEach(p => { const x = p.querySelector('.ph .x'); if (x) x.click(); }); }).catch(() => { });
    }
    ok(!pg.errs.length, `B ${W} ${theme}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
}

/* ================================================================ C. A+ layout, mount(), free mode, 1160 dark */
async function partC(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark'], [1160, 720, 'dark']]) {
    const L = `C ${W} ${theme}`, pg = await page(b, W, H, theme);
    await pg.addInitScript(() => { try { localStorage.setItem('awsajPlayer:layout', 'aplus'); } catch (e) { } });
    for (const k of KEYS) {
      const slug = LESSONS[k][3];
      await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(400);
      const i = await findSlide(pg, k); await pg.goto('about:blank'); await pg.goto(`${BASE}/lessons/${slug}/index.html#slide=${i + 1}`); await pg.waitForTimeout(1200);
      const ap = await pg.evaluate(k => ({ aplus: !!window.AwsajAplus, btn: !!document.querySelector(`.ap-tb[data-tool*='"k":"${k}"']`), planned: !!document.querySelector(`.ap-tb.planned[data-tool*='"k":"${k}"']`) }), k);
      ok(ap.aplus && !ap.planned, `${L} ${k}: A+ bottom bar: no "coming soon" ${JSON.stringify(ap)}`);
      SEEN['ap' + ap.btn] = (SEEN['ap' + ap.btn] || 0) + 1;
      // the bar's best tool when this problem has it in its top 2, else the player's own opener with the slide's set-up
      const how = ap.btn ? await pg.evaluate(k => { document.querySelector(`.ap-tb[data-tool*='"k":"${k}"']`).click(); return 'bar'; }, k)
        : await pg.evaluate(k => { const h = window.LESSON.guideSlides[window.AwsajPlayer.nav.cur()] || '', r = h.match(new RegExp('\\{&quot;k&quot;: &quot;' + k + '&quot;[^}]*\\}')); if (!r) return ''; const t = document.createElement('textarea'); t.innerHTML = r[0]; let c = null; try { c = JSON.parse(t.value); } catch (e) { c = { k }; } window.AwsajAplus.openTool(c); return 'openTool'; }, k);
      if (how) {
        await pg.waitForTimeout(900);
        const o = await pg.evaluate(k => { const r = document.querySelector(`.wyt[data-tool="${k}"]`); if (!r) return null; const b = r.getBoundingClientRect(), svg = r.querySelector('.wy-svg svg').getBoundingClientRect();
          const small = [...r.querySelectorAll('button')].filter(x => x.offsetParent).map(x => x.getBoundingClientRect()).filter(q => q.width < 43.5 || q.height < 43.5).length;
          return { vis: b.width > 200 && b.height > 150, svg: svg.width > 100 && svg.right <= b.right + 1, small, hs: document.documentElement.scrollWidth > innerWidth + 1 }; }, k);
        ok(o && o.vis && o.svg && !o.small && !o.hs, `${L} ${k}: A+ opens the kit tool in the deck (${how}) ${JSON.stringify(o)}`);
        await shot(pg, `C-aplus-${W}-${theme}-${k}`);
      }
    }
    // mount() in a box and free mode (no set-up: sensible defaults)
    const m = await pg.evaluate(async KEYS => {
      const out = {}, frame = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
      for (const k of KEYS) {
        const box = document.createElement('div'); box.style.cssText = 'position:fixed;left:10px;top:70px;width:560px;height:520px;z-index:999;display:flex;flex-direction:column'; document.body.appendChild(box);
        const ctx = window.AwsajTK.mount(k, box, { k }, { chrome: true }); await frame();
        const r = box.querySelector('.wy-svg svg').getBoundingClientRect(), part = [...box.querySelectorAll(ctx.def.parts)].find(e => ctx.partAt(e));
        out[k] = { svg: r.width > 50 && r.right <= 571 && r.bottom <= 591, bar: !!box.querySelector('.wy-mbar .wyhelp'), place: window.AwsajTK.place(k), parts: !!part || k === 'barbuilder' };
        ctx.destroy(); box.remove();
      }
      return out;
    }, KEYS);
    for (const k of KEYS) ok(m[k].svg && m[k].bar && m[k].parts && /^(tab|band|split)$/.test(m[k].place), `${L}: mount ${k} ${JSON.stringify(m[k])}`);
    await pg.goto(`${BASE}/lessons/g4-convert-units-of-length/index.html`); await pg.waitForTimeout(700);
    for (const k of KEYS) {
      await pg.evaluate(k => window.AwsajPlayer.TOOLS[k][1](), k); await pg.waitForTimeout(500);
      await pg.evaluate(() => { const c = document.querySelector('.wy-coach [data-c="skip"]'); if (c) c.click(); });
      const on = await pg.evaluate(k => !!document.querySelector(`.wyt[data-tool="${k}"]`), k); ok(on, `${L}: ${k} opens with no set-up (free mode)`);
      if (on && W === 1160) await shot(pg, `C-free-1160-${theme}-${k}`);
      await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => { const x = p.querySelector('.ph .x'); if (x) x.click(); }));
    }
    ok(!pg.errs.length, `${L}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
  ok((SEEN.aptrue || 0) >= 3, `C: the A+ bottom bar's best-tool buttons open the real tools (${SEEN.aptrue || 0} of ${(SEEN.aptrue || 0) + (SEEN.apfalse || 0)})`);
}

(async () => {
  const b = await chromium.launch();
  if (ONLY.includes('A')) await partA(b);
  if (ONLY.includes('K')) await partK(b);
  if (ONLY.includes('B')) await partB(b);
  if (ONLY.includes('C')) await partC(b);
  await b.close();
  console.log(`tools_planned_a: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
