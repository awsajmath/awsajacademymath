// Check for the Number Fluency page types in lessons/player/nfpages-a.js (sprint, eight, ladder20, hwhalf).
// For every grade, many picks (each level, each skill, mixes) and several seeds, each type is planned and built
// (answer key on, twin sets, timer on and off), drawn in Chromium, and checked:
//   (a) every printed answer is right (+ − × ÷, missing numbers, doubles, halves, rounding, units, time, money,
//       counting on, compare) and the key shows the same answers as the marking list, in number order
//   (b) nothing runs past the bottom of its A4 sheet, no prompt runs out of its box
//   (c) no em dash and no "Grade" on the paper
// Run (serve the repo first: python3 -m http.server 8790 from the repo root):
//   node lessons/_kit/check_nfpages_a.js [--port 8790] [--seeds 3] [--grades PK,K,G1] [--shots DIR] [--mock DIR]
'use strict';
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1] : d; };
const PORT = arg('port', '8790'), SEEDS = +arg('seeds', 3), GRADES = arg('grades', 'PK,K,G1,G2,G3,G4,G5').split(','), SHOTS = arg('shots', ''), MOCK = arg('mock', '');
const BASE = `http://localhost:${PORT}/lessons/player/`;
const TYPES = ['sprint', 'eight', 'ladder20', 'hwhalf'];
const DIR = path.join(__dirname, '../player/fluency');

/* ---------------------------------------------------------------- the math check */
const N = s => { const x = String(s).replace(/(\d),(?=\d)/g, '$1').trim(); return /^\d+( \d+)?\/\d+$/.test(x) ? ev(x) : +x; };   // fractions and mixed numbers (Grade 5) too
// ev reads mixed numbers too (3 1/6, Grade 5)
const ev = s => { const e = s.replace(/(\d),(?=\d)/g, '$1').replace(/(\d+)\/(\d+)/g, '($1/$2)').replace(/×/g, '*').replace(/÷/g, '/').replace(/−/g, '-').replace(/QR/g, '').trim().replace(/(\d+) \((\d+)\/(\d+)\)/g, '($1+$2/$3)'); if (!/^[\d.+\-*/ ()]+$/.test(e)) return NaN; return Function('return (' + e + ')')(); };
const near = (a, b) => Math.abs(a - b) < 1e-9;
const UNIT = { mm: 0.001, cm: 0.01, m: 1, km: 1000, g: 1, kg: 1000, mL: 1, L: 1000, seconds: 1 / 60, second: 1 / 60, minutes: 1, minute: 1, hours: 60, hour: 60, day: 1440, days: 1440, week: 10080, weeks: 10080 };
function right(f) {   // true, false, or null when this check cannot read the fact
  const t = f.t, a = String(f.a);
  let m;
  if (f.d) return N(a) === f.d;
  if (f.g) { if (f.g.k === 'clock') return a === f.g.h + ':' + String(f.g.m).padStart(2, '0'); if (f.g.k === 'money') return N(a) === f.g.v.reduce((s, x) => s + x, 0); return null; }
  if (f.p) return null;
  if (f.f && f.x) return near(N(f.x[0]) / N(f.x[1]), N(a));
  if ((m = /^Double (\S+)$/.exec(t))) return near(2 * N(m[1]), N(a));
  if ((m = /^(?:Half of|½ of) (\S+)$/.exec(t))) return near(N(m[1]) / 2, N(a));
  if ((m = /^(\S+) more than (\S+)$/.exec(t))) return near(N(m[2]) + N(m[1]), N(a));
  if ((m = /^(\S+) less than (\S+)$/.exec(t))) return near(N(m[2]) - N(m[1]), N(a));
  if ((m = /^Round (\S+) to the nearest (whole number|\S+)$/.exec(t))) { const u = { 'whole number': 1, tenth: 0.1, hundredth: 0.01 }[m[2]] || N(m[2]); return near(Math.round(N(m[1]) / u + 1e-6) * u, N(a)); }
  if ((m = /^From (\d+):(\d+) to (\d+):(\d+) is □ minutes$/.exec(t))) return (+m[3] * 60 + +m[4]) - (+m[1] * 60 + +m[2]) === N(a);
  if ((m = /^Pay QR ([\d,.]+) for QR ([\d,.]+?)\.? Change: QR □$/.exec(t))) return near(N(m[1]) - N(m[2]), N(a));
  if ((m = /^(A quarter of an hour|Half an hour|Half a day|[\d.,]+ \w+) = □ (\w+)$/.exec(t))) {
    const L = m[1] === 'A quarter of an hour' ? 15 : m[1] === 'Half an hour' ? 30 : m[1] === 'Half a day' ? 720 : (() => { const q = /^([\d.,]+) (\w+)$/.exec(m[1]); return UNIT[q[2]] != null ? N(q[1]) * UNIT[q[2]] : NaN; })();
    if (m[2] === 'months') return N(a) === 12 * N(/^(\d+)/.exec(m[1])[1]);
    if (UNIT[m[2]] == null || isNaN(L)) return null;
    return near(L / UNIT[m[2]], N(a)) || Math.abs(L / UNIT[m[2]] - N(a)) < 1e-6;
  }
  if (/^[<>=]$/.test(a) && t.indexOf('□') > 0) { const [x, y] = t.split('□').map(ev); if (isNaN(x) || isNaN(y)) return null; return a === (x < y ? '<' : x > y ? '>' : '='); }
  if (/\d, |□, |, □/.test(t) && !/=/.test(t)) {   // counting on or back: same step each time
    const v = t.replace(/:$/, '').split(/, /).map(s => s.trim() === '□' ? N(a) : N(s));
    if (v.some(isNaN)) return null; const d = v[1] - v[0]; return v.every((x, i) => !i || near(x - v[i - 1], d));
  }
  if (t.indexOf('□') >= 0) { const s = t.replace('□', a).replace(/QR /g, ''); if (/=/.test(s)) { const [l, r] = s.split('='); const x = ev(l), y = ev(r); return isNaN(x) || isNaN(y) ? null : near(x, y); } return null; }
  const x = ev(t); return isNaN(x) ? null : near(x, N(a));
}

/* ---------------------------------------------------------------- the picks */
function picksFor(g, r) {
  const D = JSON.parse(fs.readFileSync(path.join(DIR, g + '.json'), 'utf8'));
  const out = [];
  D.levels.forEach(lv => out.push([{ name: 'Level ' + lv.l, level: lv.l, facts: lv.facts }]));
  D.skills.forEach(s => out.push([{ name: s.name, level: 0, facts: s.facts }]));
  for (let k = 0; k < 6; k++) { const n = 2 + (k % 3), sk = D.skills.slice().sort(() => r() - .5).slice(0, n); out.push(sk.map(s => ({ name: s.name, level: 0, facts: s.facts }))); }
  for (let k = 0; k < 3; k++) { const a = 1 + Math.floor(r() * 16); out.push([a, a + 2].map(l => { const lv = D.levels.find(x => x.l === l) || D.levels[0]; return { name: 'Level ' + lv.l, level: lv.l, facts: lv.facts }; })); }
  return out;
}
function rng(seed) { let a = seed >>> 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

/* ---------------------------------------------------------------- in the page: draw and measure */
function measure(arg) {
  const out = { over: [], wide: [], keys: [], nums: [] };
  document.querySelectorAll('section.sheet').forEach((sh, si) => {
    const R = sh.getBoundingClientRect();
    sh.querySelectorAll('*').forEach(el => { const b = el.getBoundingClientRect(); if (!b.width && !b.height) return; if (b.bottom > R.bottom + 0.5 || b.right > R.right + 0.5) out.over.push(si + ':' + el.tagName + '.' + el.className + ' ' + (el.textContent || '').slice(0, 30)); });
    sh.querySelectorAll('.h').forEach(h => { const box = h.closest('.c,.rung,.ctop'); if (!box) return; const b = box.getBoundingClientRect(); let right = 0, left = 1e9; h.querySelectorAll('*').forEach(x => { const q = x.getBoundingClientRect(); if (q.width) { right = Math.max(right, q.right); left = Math.min(left, q.left); } }); const rg = document.createRange(); rg.selectNodeContents(h); const q = rg.getBoundingClientRect(); right = Math.max(right, q.right); left = Math.min(left, q.left); if (right > b.right + 0.5 || left < b.left - 0.5) out.wide.push(si + ': ' + h.textContent.slice(0, 40)); });
    out.nums.push([...sh.querySelectorAll('b.n')].map(b => +b.textContent));
    if (sh.classList.contains('key')) out.keys.push([...sh.querySelectorAll('.fr.fb,.db,.cmp')].filter(d => !d.closest('.fr.fb') || d.matches('.fr.fb')).map(d => d.matches('.fr.fb') ? [...d.querySelectorAll('.db')].map(x => x.textContent.trim()).join('/') : d.textContent.trim()));   // a stacked fraction answer reads n/d
  });
  return out;
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto(BASE + 'fluency/index.json');
  await page.setContent('<!doctype html><html><body></body></html>');
  for (const f of ['nfprint.js', 'nfpages-a.js']) await page.addScriptTag({ url: BASE + f });
  const view = await browser.newPage({ viewport: { width: 900, height: 1200 } });
  await view.goto(BASE + 'fluency/index.json');   // same origin, so the fonts load
  const stats = { docs: 0, sheets: 0, facts: 0, mathChecked: 0, mathSkipped: 0, notOk: {} }, fails = [];
  const fail = (...x) => { fails.push(x.join(' · ')); };
  const okTypes = {}; TYPES.forEach(t => okTypes[t] = 0);
  for (const g of GRADES) {
    const sets = picksFor(g, rng(g.length * 99 + g.charCodeAt(g.length - 1)));
    for (const picks of sets) for (const type of TYPES) for (let s = 0; s < SEEDS; s++) {
      const opt = [{ count: 'fit', timer: 0, sets: 1 }, { count: 30, timer: 60, sets: 2 }, { count: 20, timer: 120, sets: 2 }, { count: 40, timer: 0, sets: 1 }][s % 4];
      const res = await page.evaluate(([type, picks, opt, code, fonts]) => {
        const NP = window.AwsajNFPrint, pl = NP.plan(type, picks, opt);
        if (!pl.ok) return { ok: false, why: pl.why };
        const D = NP.doc(type, picks, Object.assign({ key: true, code, fonts: fonts }, opt));
        return D ? { ok: true, html: D.html, items: D.items, n: D.n, pages: D.pages, pn: pl.n, short: !!pl.short } : { ok: false, why: 'doc null' };
      }, [type, picks, opt, 1000 + s * 37 + picks.length, BASE + 'fonts/']);
      const label = `${g} ${type} [${picks.map(p => p.name).join(' + ').slice(0, 60)}] seed ${s}`;
      if (!res.ok) { stats.notOk[type] = (stats.notOk[type] || 0) + 1; if (!res.why || /—/.test(res.why) || /Grade/.test(res.why)) fail(label, 'bad why', res.why); continue; }
      okTypes[type]++; stats.docs++;
      const H = res.html;
      if (/—/.test(H)) fail(label, 'em dash');
      if (/Grade|Kindergarten/.test(H)) fail(label, 'grade text');
      if (res.items.length !== (opt.sets || 1)) fail(label, 'sets', res.items.length);
      // Tim 20 Dec: no fact more than twice on a sheet, so a pick with few facts makes a short sheet (plan says short)
      const want = { sprint: null, eight: 8, ladder20: 20 }[type] && (res.short ? res.pn : { eight: 8, ladder20: 20 }[type]);
      res.items.forEach((it, si) => {
        if (want && it.list.length !== want) fail(label, 'count', it.list.length);
        if (type === 'hwhalf' && (res.short ? it.list.length !== res.pn : ![10, 12].includes(it.list.length))) fail(label, 'hw count', it.list.length);
        // facts that name the form of the answer ("Decimal: 7/100") are wide: 2 columns, so 16 fill the page
        if (type === 'sprint' && (it.list.length !== res.pn || (opt.count !== 'fit' && it.list.length > opt.count) || (it.list.length < (it.list.some(f => /^(Decimal|Mixed number): /.test(f.t)) ? 16 : 20) && !res.short))) fail(label, 'sprint count', it.list.length, opt.count);
        it.list.forEach(f => { stats.facts++; const ok = right(f); if (ok === null) stats.mathSkipped++; else { stats.mathChecked++; if (!ok) fail(label, 'wrong answer', f.t, f.a); } });
        if (si === 1) { const a = res.items[0].list.map(f => f.k || 0), b = it.list.map(f => f.k || 0); if (type === 'ladder20') { a.sort(); b.sort(); }   /* a ladder climbs in every set, so only the mix of skills is the same */ if (a.join() !== b.join() && !res.short) fail(label, 'twin set skills differ'); }
      });
      await view.setContent(H, { waitUntil: 'load' });
      await view.evaluate(() => document.fonts.ready);
      const M = await view.evaluate(measure);
      stats.sheets += M.nums.length;
      M.over.slice(0, 2).forEach(x => fail(label, 'overflow', x));
      M.wide.slice(0, 2).forEach(x => fail(label, 'too wide', x));
      // numbers 1..n in order (twice on a half page); keys show the marking list in order
      const per = type === 'hwhalf' ? 2 : 1;
      M.nums.forEach((ns, i) => { const it = res.items[Math.floor(i / 2)]; const n = it.list.length; const exp = Array.from({ length: n * per }, (_, j) => j % n + 1); if (ns.join() !== exp.join()) fail(label, 'numbers', ns.join(',')); });
      if (M.keys.length !== res.items.length) fail(label, 'keys', M.keys.length);
      M.keys.forEach((k, i) => { const exp = []; for (let c = 0; c < per; c++) res.items[i].list.forEach(f => exp.push(/^[\d,]+$/.test(f.a) ? f.a.replace(/,/g, '') : String(f.a))); if (k.join('|') !== exp.join('|')) fail(label, 'key answers', k.join('|').slice(0, 80), 'vs', exp.join('|').slice(0, 80)); });
    }
    console.log(g, 'done; docs so far', stats.docs, 'fails', fails.length);
  }
  console.log(JSON.stringify(stats), 'built per type', JSON.stringify(okTypes));
  console.log(fails.length + ' failures');
  fails.slice(0, 40).forEach(x => console.log('  ' + x));

  if (SHOTS) {   // pictures: each type and its key, and approved mockup beside the built page
    fs.mkdirSync(SHOTS, { recursive: true });
    const D3 = JSON.parse(fs.readFileSync(path.join(DIR, 'G3.json'), 'utf8')), D5 = JSON.parse(fs.readFileSync(path.join(DIR, 'G5.json'), 'utf8')), D1 = JSON.parse(fs.readFileSync(path.join(DIR, 'G1.json'), 'utf8'));
    const sk = (D, id) => { const s = D.skills.find(x => x.id === id); return { name: s.name, level: 0, facts: s.facts }; };
    const lv = (D, l) => ({ name: 'Level ' + l, level: l, facts: D.levels.find(x => x.l === l).facts });
    const cases = { sprint: [[sk(D1, 'G1-m-dblhalf')], { timer: 60, count: 40 }, '11-sprint.png'], eight: [[sk(D5, 'G5-11'), sk(D5, 'G5-8'), sk(D5, 'G5-m-round'), sk(D5, 'G5-x-units')], { timer: 300 }, '19-eight-up.png'], ladder20: [[lv(D3, 3)], { timer: 300 }, '17-ladder-20.png'], hwhalf: [[lv(D3, 6), sk(D3, 'G3-x-time')], {}, '15-homework-half-page.png'] };
    const shot = await browser.newPage({ viewport: { width: 820, height: 1160 }, deviceScaleFactor: 2 });
    await shot.goto(BASE + 'fluency/index.json');
    for (const [type, [picks, opt, mock]] of Object.entries(cases)) {
      const html = await page.evaluate(([type, picks, opt, fonts]) => window.AwsajNFPrint.doc(type, picks, Object.assign({ key: true, code: 2412, fonts }, opt)).html, [type, picks, opt, BASE + 'fonts/']);
      await shot.setContent(html, { waitUntil: 'load' }); await shot.evaluate(() => document.fonts.ready);
      const secs = await shot.$$('section.sheet');
      await secs[0].screenshot({ path: path.join(SHOTS, `a-${type}.png`) });
      await secs[1].screenshot({ path: path.join(SHOTS, `a-${type}-key.png`) });
      if (MOCK) {
        const b64 = p => 'data:image/png;base64,' + fs.readFileSync(p).toString('base64');
        await shot.setViewportSize({ width: 1700, height: 1240 });
        await shot.setContent(`<html><body style="margin:0;background:#E9E6DF;font:700 26px sans-serif;display:flex;gap:30px;padding:20px"><div><div style="padding:6px 0 10px">Approved mockup</div><img src="${b64(path.join(MOCK, mock))}" style="width:794px;border:1px solid #999"></div><div><div style="padding:6px 0 10px">Built</div><img src="${b64(path.join(SHOTS, `a-${type}.png`))}" style="width:794px;border:1px solid #999"></div></body></html>`, { waitUntil: 'load' });
        await shot.screenshot({ path: path.join(SHOTS, `a-${type}-side-by-side.png`), fullPage: true });
        await shot.setViewportSize({ width: 820, height: 1160 });
      }
    }
    console.log('pictures in', SHOTS);
  }
  await browser.close();
  process.exit(fails.length ? 1 : 0);
})();
