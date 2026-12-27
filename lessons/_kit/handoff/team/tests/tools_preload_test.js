// Tools pre-load test: every tool key a guide's data-tools uses opens set up with that problem's values.
// 1. Census: reads every lessons/*/index.html, collects the data-tools configs per key (several distinct ones per key).
// 2. In a browser (Playwright), on one lesson page, calls window.AwsajPlayer.TOOLS[k][1](cfg) for each config, and once with no cfg,
//    and checks: no console or page errors, a panel or a slide piece appears, and (per key) the problem's values are shown.
// 3. Fraction "1 whole" rings: a fully shaded whole has a blue ring; a part-shaded one has none.
// Run: (cd <repo> && python3 -m http.server 8765 &) ; node lessons/_kit/handoff/team/tests/tools_preload_test.js [--shots]
// --shots also writes screenshots to lessons/_kit/handoff/team/qa/pl1/.
require('./teacher_view.js');
require('./tools_ready.js');
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../../../..');              // lessons/
const BASE = process.env.BASE || 'http://localhost:8765/lessons/';
const PAGE = process.env.PAGE || 'g4-multiples';
const PER_KEY = +(process.env.PER_KEY || 8);
const SHOTS = process.argv.includes('--shots');
const QA = path.resolve(__dirname, '../qa/pl1');

// ---------- census ----------
function unhtml(s) { return s.replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&'); }
function census() {
  const per = {}, count = {};
  for (const d of fs.readdirSync(ROOT)) {
    const f = path.join(ROOT, d, 'index.html'); if (!fs.existsSync(f)) continue;
    const s = fs.readFileSync(f, 'utf8'), re = /data-tools=\\"(.*?)\\"/g; let m;
    while ((m = re.exec(s))) {
      let list; try { list = JSON.parse(unhtml(JSON.parse('"' + m[1] + '"'))); } catch (e) { continue; }
      for (const c of list) {
        const k = c.k; count[k] = (count[k] || 0) + 1;
        const P = per[k] = per[k] || { seen: new Set(), shapes: {}, list: [] };
        const j = JSON.stringify(c); if (P.seen.has(j)) continue; P.seen.add(j);
        const shape = Object.keys(c).sort().join(',');
        P.shapes[shape] = (P.shapes[shape] || 0) + 1;
        if (P.shapes[shape] <= 3) P.list.push({ cfg: c, lesson: d });
      }
    }
  }
  const out = {};
  Object.keys(per).forEach(k => { out[k] = { n: count[k], list: per[k].list.slice(0, PER_KEY) }; });
  return out;
}

// keys a lesson might name that no lesson uses yet (aliases and small tools): tested with these configs
const EXTRA = {
  cubes: [{ k: 'cubes', towers: [4, 6] }], balance: [{ k: 'balance', left: ['apple'], right: ['cube', 'cube'] }],
  areatiles: [{ k: 'areatiles', cols: 5, rows: 3 }], factorpairs: [{ k: 'factorpairs', n: 24 }],
  factfamily: [{ k: 'factfamily', whole: 9, parts: [4, 5] }, { k: 'factfamily', whole: 7, parts: [3, 4], facts: 8 }],
  money: [{ k: 'money', currency: 'QR' }], lineplot: [{ k: 'lineplot' }],
  functionmachine: [{ k: 'functionmachine', input: 3, rules: ['+ 2', '× 3'], output: '?' }],
  fractioncircles: [{ k: 'fractioncircles', den: 4, shaded: 4 }, { k: 'fractioncircles', den: 3, shaded: 5 }],
  sorter: [{ k: 'sorter', items: [10, 15, 22, 40], sort: 'ones' }],
  pvchart: [{ k: 'pvchart', digits: '3,748,215', cols: ['M', 'HTh', 'TTh', 'Th', 'H', 'T', 'O'] }, { k: 'pvchart', digits: '3045.27' }, { k: 'pvchart', digits: 1000000, cols: ['HTh', 'TTh', 'Th', 'H', 'T', 'O'] }],
  numberline: [{ k: 'numberline', from: 0, to: 1, step: '1/4', labels: 'all', mark: '3/4' }, { k: 'numberline', from: 0, to: 1000, step: 100, marks: [{ at: 300, show: '?' }], answers: ['300'] }],
  cube: [{ k: 'cube', count: 3 }], rod: [{ k: 'rod', n: 3 }], grid: [{ k: 'grid', rows: 3, cols: 7, split: 5 }],
  barmodel: [{ k: 'barmodel', mode: 'compare', a: 9, b: 5 }], bar: [{ k: 'bar', parts: [35, 25] }],
  numbertrack: [{ k: 'numbertrack', from: 1, to: 10, marks: [6] }], tenframe: [{ k: 'tenframe', n: 6 }],
  fractionbar: [{ k: 'fractionbar', den: 3, shaded: '?', bars: 2, answer: 5, label: '5/3' }, { k: 'fractionbar', den: 6, shaded: 11, bars: 2 }],
  decimalgrid: [{ k: 'decimalgrid', shaded: 100 }, { k: 'decimalgrid', grid: 10, shaded: 10 }],
  mixedfrac: [{ k: 'mixedfrac', num: 12, den: 5, shape: 'circle' }, { k: 'mixedfrac', whole: 2, num: 1, den: 4 }],
};

// ---------- per-key checks (run in the page; return '' when fine, or what is wrong) ----------
const CHECKS = String.raw`
(function () {
  const num = v => typeof v === 'number' ? v : +String(v).replace(/,/g, '');
  const txt = el => (el ? el.textContent : '').replace(/\s+/g, ' ');
  const has = (el, s) => txt(el).replace(/,/g, '').includes(String(s).replace(/,/g, ''));
  const sum = a => a.reduce((x, y) => x + y, 0);
  window.__check = function (k, c, P) {
    // P: the newest panel (or null); pieces: the slide pieces now on the slide
    const pieces = [...document.querySelectorAll('.piece')];
    if (!c) return '';
    switch (k) {
      case 'pvchart': {
        const d = c.digits != null ? c.digits : c.n != null ? c.n : c.value; if (d == null || d === '?') return '';
        const s = String(d).replace(/,/g, ''), [I, F = ''] = s.split('.'), want = {};
        [...I.replace(/^0+(?=\d)/, '')].forEach((ch, i, a) => { want[a.length - 1 - i] = +ch; }); [...F].forEach((ch, i) => { want[-(i + 1)] = +ch; });
        for (const p in want) { const col = P && P.querySelector('[data-col="' + p + '"]'); if (!col) return 'no column for place ' + p; const n = col.querySelectorAll('[data-rm]').length; if (n !== want[p]) return 'place ' + p + ': ' + n + ' counters, want ' + want[p]; }
        return '';
      }
      case 'numberline': {
        if (!P) return 'no panel';
        if (P._tk) {        // the kit number line (lessons/player/tk): its model
          const s = P._tk.s, nm = (Array.isArray(c.marks) ? c.marks : c.marks != null ? [c.marks] : c.mark != null ? [c.mark] : []).length;
          if (c.from != null && !isNaN(num(c.from)) && num(c.from) <= num(c.to) && Math.abs(s.a - num(c.from)) > 1e-9) return 'from ' + s.a;
          if (c.to != null && !isNaN(num(c.to)) && num(c.from) <= num(c.to) && Math.abs(s.z - num(c.to)) > 1e-9) return 'to ' + s.z;
          const dots = P.querySelectorAll('.nl-mark').length; if (dots < Math.min(nm, s.marks.length)) return dots + ' marks, want ' + nm;
          return '';
        }
        const a = P.querySelector('input.a'), z = P.querySelector('input.z');
        if (c.from != null && Math.abs(+a.value - num(c.from)) > 1e-9 && !isNaN(num(c.from))) return 'from ' + a.value;
        if (c.to != null && Math.abs(+z.value - num(c.to)) > 1e-9 && !isNaN(num(c.to))) return 'to ' + z.value;
        const nm = (Array.isArray(c.marks) ? c.marks : c.marks != null ? [c.marks] : c.mark != null ? [c.mark] : []).length;
        const dots = P.querySelectorAll('circle[r="10"]').length; if (dots < nm) return dots + ' marks, want ' + nm;
        return '';
      }
      case 'fractionbar': {
        const sh = num(c.shaded); if (isNaN(sh)) return '';
        const n = [...P.querySelectorAll('.tk-part rect')].filter(r => r.getAttribute('fill') === '#7fb3e6').length;
        if (n !== sh) return n + ' parts shaded, want ' + sh;
        const den = num(c.den), rings = P.querySelectorAll('.tk-whole').length; if (rings !== Math.floor(sh / den)) return rings + ' rings, want ' + Math.floor(sh / den);
        return '';
      }
      case 'mixedfrac': case 'fractioncircles': {
        const den = num(c.den), want = k === 'fractioncircles' ? num(c.shaded) : (c.whole != null ? num(c.whole) * den : 0) + num(c.num); if (isNaN(want)) return '';
        const n = [...P.querySelectorAll('.tk-part path, .tk-part rect, .tk-part circle')].filter(r => r.getAttribute('fill') === '#7fb3e6').length;
        if (n !== want) return n + ' parts shaded, want ' + want;
        const rings = P.querySelectorAll('.tk-whole').length; if (rings !== Math.floor(want / den)) return rings + ' rings, want ' + Math.floor(want / den);
        return '';
      }
      case 'decimalgrid': {
        if (P && P._tk) {   // the kit grid: shaded cells (hundredths counts may be read as tenths or thousandths from the problem)
          const s = P._tk.s, t = s.c.split('').filter(x => x !== '0').length, want = num(c.shaded) + (num(c.shaded2) || 0);
          const ok = c.grid != null ? t === Math.min(want, 3 * s.n) : Math.abs(t * 100 / s.n - want) < 1e-6 || t === Math.min(want, 3 * s.n);
          if (!ok) return t + ' shaded of ' + s.n + ', want ' + want;
          const rings = P.querySelectorAll('.g-whole').length; if (rings !== Math.floor(t / s.n)) return rings + ' rings';
          return '';
        }
        const n = [...P.querySelectorAll('[data-c]')].filter(r => r.getAttribute('fill') !== '#fff').length, want = num(c.shaded) + (num(c.shaded2) || 0);
        if (n !== want) return n + ' shaded, want ' + want;
        const N = num(c.grid) === 10 ? 10 : 100, rings = P.querySelectorAll('.tk-whole').length; if (rings !== Math.floor(want / N)) return rings + ' rings';
        return '';
      }
      case 'tenframe': { const want = num(c.count != null ? c.count : c.n) + (num(c.count2) || 0); const n = document.querySelectorAll('.piece.tf i, .piece.tf2 i, .pcpanel i').length; return n === want ? '' : n + ' counters, want ' + want; }
      case 'counters': { const want = Math.min(100, num(c.n != null ? c.n : 10)); const n = pieces.filter(p => /ctr/.test(p.className)).length; return n === want ? '' : n + ' counters, want ' + want; }
      case 'cube': case 'cubes': { const want = c.towers ? sum(c.towers.map(num)) : num(c.n != null ? c.n : c.count); if (isNaN(want)) return ''; const n = pieces.filter(p => /\bcube\b/.test(p.className)).length; return n === want ? '' : n + ' cubes, want ' + want; }
      case 'rod': { const want = num(c.n != null ? c.n : 1); const n = pieces.filter(p => /\brod\b/.test(p.className)).length; return n === want ? '' : n + ' rods, want ' + want; }
      case 'grid': case 'areatiles': { if (!c.cols && !c.rows) return ''; const g = pieces.find(p => /gridp/.test(p.className)); if (!g) return 'no grid'; const n = g.querySelectorAll('.gc').length; return n === num(c.cols) * num(c.rows) ? '' : n + ' squares'; }
      case 'bundles': { if (P && P._tk) return P._tk.s.t === Math.min(30, num(c.tens)) && P._tk.s.o === Math.min(40, num(c.ones) || 0) ? '' : P._tk.s.t + ' tens, want ' + c.tens; const n = P.querySelectorAll('[data-b]').length; return n === Math.min(20, num(c.tens)) ? '' : n + ' bundles, want ' + c.tens; }
      case 'array': { const r = num(c.rows), q = num(c.cols); if (isNaN(r) || isNaN(q)) return ''; const n = P.querySelectorAll('.tk-view circle').length; return n === r * q ? '' : n + ' dots, want ' + r * q; }
      case 'coins': case 'money': { if (!c.coins && !c.bills && !c.notes) return P.querySelectorAll('.tk-coin,.tk-bill').length ? '' : 'empty mat'; const want = (c.coins || []).length + (c.bills || c.notes || []).length; const n = P.querySelectorAll('.tk-coin,.tk-bill').length; return n === want ? '' : n + ' coins and notes, want ' + want; }
      case 'clock': { if (!c.time || c.hands === false) return ''; const m = String(c.time).match(/(\d+):(\d+)/); const want = (+m[2]) * 6; const hand = [...P.querySelectorAll('line[transform]')].map(l => l.getAttribute('transform'))[1] || ''; return hand.includes('rotate(' + want + ' ') ? '' : 'minute hand ' + hand + ', want ' + want; }
      case 'multchart': { const hit = c.hit; if (hit) { const x = P.querySelector('td.hit'); return x && +x.textContent === hit[0] * hit[1] ? '' : 'hit cell'; } if (c.col) return P.querySelector('td.col') ? '' : 'no column'; return ''; }
      case 'hundred': { const sh = (c.shade || []).length; if (sh && P.querySelectorAll('td[data-c]').length < sh) return 'shade'; const hid = (c.hide || []).length; if (hid && P.querySelectorAll('td.hid').length !== hid) return 'hide'; return ''; }
      case 'partwhole': case 'factfamily': { const vals = [c.whole].concat(c.parts || []).filter(v => v != null && v !== '?'); for (const v of vals) if (!has(P.querySelector('.tk-view'), v)) return 'missing ' + v; if (k === 'factfamily' && P.querySelectorAll('.tk-facts .tk-hq').length < 4) return 'no facts'; return ''; }
      case 'barmodel': case 'bar': { const vals = [c.whole, c.total, c.groups, c.each, c.a, c.b].concat(c.parts || [], (c.bars || []).map(b => b && b.value)).filter(v => v != null && v !== '?' && typeof v !== 'object'); for (const v of vals) if (!has(P, v)) return 'missing ' + v; return ''; }
      case 'equalgroups': { for (const v of [c.groups, c.each]) if (v != null && v !== '?' && !has(P, v)) return 'missing ' + v; return ''; }
      case 'numbertrack': { for (const v of [c.from, c.to]) if (!(c.hide || []).includes(v) && !has(P, v)) return 'missing ' + v; if (c.marker != null || c.marks) return P.querySelector('.tk-marker') ? '' : 'no marker'; return ''; }
      case 'compare': if (c.a == null && c.b == null) return ''; return has(P, c.a) && has(P, c.b) ? '' : 'missing a / b';
      case 'column': { if (c.a == null || c.b == null) return ''; const a = String(c.a).replace(/[^\d]/g, ''), b = String(c.b).replace(/[^\d]/g, ''); const t = txt(P).replace(/[^\d]/g, ''); return t.includes(a[0]) && t.includes(b[0]) ? '' : 'missing digits'; }
      case 'functionmachine': { for (const v of [c.input, c.output].concat(c.rules || [])) if (v != null && v !== '?' && !has(P, String(v).replace(/\s+/g, ' '))) return 'missing ' + v; return ''; }
      case 'factorpairs': return has(P, 'Factor pairs of ' + c.n) ? '' : 'no title';
      case 'sorter': { const n = P.querySelectorAll('[data-card]').length; return n === (c.items || [1, 2, 3, 4, 5, 6, 7, 8]).length ? '' : n + ' cards'; }
      case 'ruletable': { for (const v of c.inputs || []) if (v !== '?' && !has(P, v)) return 'missing input ' + v; return ''; }
      case 'barchart': case 'bargraph': { for (const v of c.cats || []) if (!has(P, v)) return 'missing ' + v; return ''; }
      case 'datatable': { for (const v of [].concat(c.cols || [], c.rows || [])) if (!has(P, v)) return 'missing ' + v; return ''; }
      case 'numcards': { return has(P, c.from) && has(P, c.to) ? '' : 'missing from / to'; }
      case 'fingers': case 'dotcards': case 'dots': return '';
      case 'calendar': return c.month && !has(P, c.month) ? 'missing month' : '';
      case 'volume': { if (c.l == null) return ''; return P.querySelector('svg') ? '' : 'no drawing'; }
      default: return '';
    }
  };
})();`;

(async () => {
  const C = census();
  Object.keys(EXTRA).forEach(k => { C[k] = C[k] || { n: 0, list: [] }; EXTRA[k].forEach(cfg => C[k].list.push({ cfg, lesson: '(extra)' })); });
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const errors = [];
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  page.on('pageerror', e => errors.push('pageerror: ' + e.message));
  await page.goto(BASE + PAGE + '/index.html');
  await page.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.TOOLS);
  await page.addScriptTag({ content: CHECKS });
  const registered = await page.evaluate(() => Object.keys(window.AwsajPlayer.TOOLS));
  let pass = 0, fail = 0; const fails = [], perKey = {};
  // slide pieces stay on the slide (saved in localStorage): before a piece tool, start from a clean page
  const PIECE_KEYS = new Set(['counters', 'cube', 'cubes', 'rod', 'tenframe', 'grid', 'areatiles']);
  const fresh = async () => {
    await page.evaluate(() => { try { localStorage.clear(); } catch (e) { } });
    await page.reload(); await page.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.TOOLS);
    await page.addScriptTag({ content: CHECKS });
  };
  const run = async (k, cfg) => {
    if (PIECE_KEYS.has(k)) await fresh();
    errors.length = 0;
    const r = await page.evaluate(([k, cfg]) => {
      document.querySelectorAll('.panel').forEach(p => p.remove());
      const before = document.querySelectorAll('.piece').length, t = window.AwsajPlayer.TOOLS[k];
      if (!t) return { err: 'not registered' };
      try { t[1](cfg || undefined); } catch (e) { return { err: 'threw: ' + e.message }; }
      const ps = [...document.querySelectorAll('.panel')], P = ps[ps.length - 1] || null;
      const pieces = document.querySelectorAll('.piece').length, paper = (document.getElementById('paper') || {}).className;
      const vis = P ? P.querySelector('.pb2, .tk') : null;
      return { panel: !!P, title: P ? P.querySelector('.ph span').textContent : '', pieces, before, paper, check: window.__check(k, cfg, P), text: P ? (P.textContent || '').slice(0, 80) : '', body: !!(vis && vis.innerHTML.length > 20) };
    }, [k, cfg]);
    await page.waitForTimeout(20);
    let why = r.err || '';
    if (!why && !r.panel && !(r.pieces > 0) && !(k === 'grid' || k === 'dots')) why = 'nothing opened';
    if (!why && r.panel && !r.body) why = 'empty panel';
    if (!why && r.check) why = r.check;
    if (!why && errors.length) why = 'console: ' + errors.join(' | ');
    if (r.title && /\d\/\d/.test(r.title)) why = why || 'slash fraction in title';
    perKey[k] = perKey[k] || { pass: 0, fail: 0 };
    if (why) { fail++; perKey[k].fail++; fails.push(k + ' ' + JSON.stringify(cfg) + ' -> ' + why); } else { pass++; perKey[k].pass++; }
    return r;
  };
  for (const k of Object.keys(C).sort()) {
    for (const e of C[k].list) await run(k, e.cfg);
    await run(k, null);                                   // the Tools menu: no cfg (last, so its loose pieces do not add to the counts)
  }
  // every key a lesson uses is registered
  const missing = Object.keys(C).filter(k => !registered.includes(k));
  if (missing.length) { fail += missing.length; fails.push('not registered: ' + missing.join(', ')); }

  if (SHOTS) {
    fs.mkdirSync(QA, { recursive: true });
    const shot = async (name, k, cfg) => {
      await page.evaluate(([k, cfg]) => { document.querySelectorAll('.panel').forEach(p => p.remove()); window.AwsajPlayer.TOOLS[k][1](cfg);
        const ps = document.querySelectorAll('.panel'), P = ps[ps.length - 1]; if (P) { P.style.left = '20px'; P.style.top = '20px'; } }, [k, cfg]);
      await page.waitForTimeout(150);
      const P = await page.$$('.panel'); if (P.length) await P[P.length - 1].screenshot({ path: path.join(QA, name) });
    };
    await shot('ring_fractionbar_9_3.png', 'fractionbar', { k: 'fractionbar', den: 3, shaded: 9, bars: 3, label: '9/3' });
    await shot('ring_fractionbar_11_6.png', 'fractionbar', { k: 'fractionbar', den: 6, shaded: 11, bars: 2 });
    await shot('ring_mixedfrac_circles_12_5.png', 'mixedfrac', { k: 'mixedfrac', num: 12, den: 5, shape: 'circle' });
    await shot('ring_mixedfrac_squares_2_1_4.png', 'mixedfrac', { k: 'mixedfrac', whole: 2, num: 1, den: 4 });
    await shot('ring_decimalgrid_100.png', 'decimalgrid', { k: 'decimalgrid', shaded: 100 });
    await shot('ring_fractioncircles_4_4.png', 'fractioncircles', { k: 'fractioncircles', den: 4, shaded: 4 });
    await shot('pvchart_3748215.png', 'pvchart', { k: 'pvchart', digits: '3,748,215', cols: ['M', 'HTh', 'TTh', 'Th', 'H', 'T', 'O'] });
    await shot('pvchart_3045_27.png', 'pvchart', { k: 'pvchart', digits: '3045.27' });
    await shot('fractionlines_marks.png', 'fractionlines', { k: 'fractionlines', dens: [4, 5], marks: ['3/4', '4/5'] });
    await shot('functionmachine.png', 'functionmachine', { k: 'functionmachine', input: 5, rules: ['× 6'], output: '?', answer: 30 });
  }
  await browser.close();
  console.log('keys tested: ' + Object.keys(C).length);
  Object.keys(perKey).sort().forEach(k => console.log('  ' + k.padEnd(16) + ' pass ' + perKey[k].pass + (perKey[k].fail ? '  FAIL ' + perKey[k].fail : '')));
  fails.forEach(f => console.log('FAIL ' + f));
  console.log('PASS ' + pass + ' FAIL ' + fail);
  process.exit(fail ? 1 : 0);
})();
