// Check for the Number Fluency print pages in lessons/player/nfpages-b.js (four-box cards, four-box work page,
// number chains, two-page step practice). Runs in Chromium (Playwright) against a local server of the repo:
//   cd <repo> && python3 -m http.server 8791      then      node lessons/_kit/check_nfpages_b.js [--shots DIR] [--grades G1,G2] [--seeds 3]
// For every grade's levels and skills, alone and mixed, with and without timer and twin sets, it checks:
//   (a) every answer recomputed and right (chains: each running total), and the key shows the same answers, in order
//   (b) nothing drawn past the bottom or side of its A4 sheet, nothing out of its cell, box or chain
//   (c) no em dash, no grade on the paper
// --shots DIR also saves pictures of each page type (sheet and key) and the approved mockup beside the built page.
'use strict';
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.join(__dirname, '../..'), DIR = path.join(ROOT, 'lessons/player/fluency');
const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };
const BASE = arg('--base') || 'http://127.0.0.1:8791', SHOTS = arg('--shots'), SEEDS = +(arg('--seeds') || 2);
const GRADES = (arg('--grades') || 'PK,K,G1,G2,G3,G4,G5').split(',');
const TYPES = (arg('--types') || 'fourcards,fourwork,chains,steppr').split(',');
const num = s => +String(s).replace(/,/g, '');

/* ------------------------------------------------------------ recompute an answer from its prompt */
function value(e) {   // a side of an equation: numbers with + − × ÷, Double n, Half of n, ½ of n
  e = e.trim();
  let m;
  if ((m = /^Double ([\d,.]+)$/.exec(e))) return num(m[1]) * 2;
  if ((m = /^(?:Half of|½ of) ([\d,.]+)$/.exec(e))) return num(m[1]) / 2;
  const tk = e.split(' ');
  if (tk.length % 2 === 0 || !tk.every((t, i) => i % 2 ? /^[+−×÷]$/.test(t) : /^[\d,]+(\.\d+)?$/.test(t))) return NaN;
  // × and ÷ first, then + and − from the left
  const v = [num(tk[0])], o = [];
  for (let i = 1; i < tk.length; i += 2) { const b = num(tk[i + 1]); if (tk[i] === '×') v.push(v.pop() * b); else if (tk[i] === '÷') v.push(v.pop() / b); else { o.push(tk[i]); v.push(b); } }
  let r = v[0]; o.forEach((op, i) => { r = op === '+' ? r + v[i + 1] : r - v[i + 1]; });
  return r;
}
const close = (x, y) => Math.abs(x - y) < 1e-9;
function recompute(t, a) {   // true, false, or null when the prompt is not arithmetic
  let m;
  if ((m = /^([\d,]+) and ([\d,]+) make ([\d,]+)\? Circle □$/.exec(t))) return a === 'yes' && num(m[1]) + num(m[2]) === num(m[3]);
  if ((m = /^([\d,]+) and ([\d,]+): a double\? Circle □$/.exec(t))) return a === 'yes' && num(m[1]) === num(m[2]);
  if (/^[<>=]$/.test(a) && /^[^=]+ □ [^=]+$/.test(t)) { const [l, r] = t.split(' □ ').map(value); if (isNaN(l) || isNaN(r)) return null; return a === (close(l, r) ? '=' : l < r ? '<' : '>'); }
  const s = t.replace('□', a).split(' = ');
  if (s.length < 2) return null;
  const v = s.map(value);
  if (v.some(isNaN)) return null;
  return v.every(x => close(x, v[0]));
}

/* ------------------------------------------------------------ the picks */
function picksFor(g) {
  const D = JSON.parse(fs.readFileSync(path.join(DIR, g + '.json'), 'utf8'));
  const L = D.levels.map(l => ({ name: 'Level ' + l.l, level: l.l, facts: l.facts }));
  const S = D.skills.map(s => ({ name: s.name, level: 0, facts: s.facts }));
  const sets = [];
  L.forEach((p, i) => { if (i % 3 === 0 || i === L.length - 1) sets.push([p]); });
  S.forEach(p => sets.push([p]));
  sets.push([L[1], L[Math.floor(L.length / 2)], L[L.length - 2]]);   // three levels mixed
  sets.push(S.slice(0, 3));
  sets.push(S.filter(s => /bond|double|add|subtract/i.test(s.name)).slice(0, 2));
  return sets.filter(s => s.length && s.every(Boolean));
}

/* ------------------------------------------------------------ in the page: layout and key */
const FONTLOAD = () => Promise.all(['400 15pt Andika', '700 15pt Andika', '400 12pt Lexend', '700 12pt Lexend'].map(f => document.fonts.load(f))).then(() => document.fonts.ready).then(() => document.fonts.check('700 12pt Lexend'));
function inPage() {
  const out = { over: [], keyAns: [], sheetSlots: 0, starts: [] };
  const sheets = [...document.querySelectorAll('.sheet')];
  const inside = (a, b, tol) => a.top >= b.top - tol && a.bottom <= b.bottom + tol && a.left >= b.left - tol && a.right <= b.right + tol;
  sheets.forEach((sh, si) => {
    const S = sh.getBoundingClientRect(), key = sh.classList.contains('key');
    sh.querySelectorAll('*').forEach(el => { const r = el.getBoundingClientRect(); if (!r.width && !r.height) return; if (r.bottom > S.bottom + 0.5 || r.right > S.right + 0.5 || r.left < S.left - 0.5) out.over.push(si + ': ' + el.tagName + '.' + el.className + ' past the sheet'); });
    // nothing out of its cell, card, chain, panel or work box
    sh.querySelectorAll('.c, .nbfc, .nbc, .nbpan, .nbfams, .nbwt, .sec').forEach(box => { const B = box.getBoundingClientRect();
      box.querySelectorAll('*').forEach(el => { if (el.tagName === 'line' || el.closest('svg.nbml')) return; const r = el.getBoundingClientRect(); if ((r.width || r.height) && !inside(r, B, 1.2)) out.over.push(si + ': ' + el.tagName + '.' + el.className + ' out of ' + box.className + ' "' + (box.textContent || '').trim().slice(0, 40) + '" ' + [r.top, r.bottom, r.left, r.right, B.top, B.bottom, B.left, B.right].map(Math.round).join(',')); }); });
    // chain step labels: clear of the box before them
    sh.querySelectorAll('.nbst').forEach(st => { const op = st.querySelector('.nbop'), prev = st.previousElementSibling && st.previousElementSibling.querySelector('.nbsb, .nbstart'); if (!op || !op.textContent) return;
      const pv = (prev || st.previousElementSibling).getBoundingClientRect(), o = op.getBoundingClientRect(); const range = document.createRange(); range.selectNodeContents(op); const t = range.getBoundingClientRect();
      if (t.left < pv.right - 0.5 && prev) out.over.push(si + ': chain label "' + op.textContent + '" runs into the box before it'); });
    // match lines end at the right row
    sh.querySelectorAll('line[data-k]').forEach(l => { const row = sh.querySelectorAll('.nbmr')[+l.dataset.r]; const right = row.querySelectorAll('.nbmb')[1].textContent; if (right !== l.dataset.k) out.over.push(si + ': match line to ' + right + ' marked ' + l.dataset.k); });
    if (key) {
      sh.querySelectorAll('.fr.fb, .db, .cmp, .ld .q, .nbsb b, [data-k]').forEach(el => { if (el.closest('.fr.fb') && !el.matches('.fr.fb')) return; out.keyAns.push(el.dataset && el.dataset.k ? el.dataset.k : el.matches('.fr.fb') ? [...el.querySelectorAll('.db')].map(x => x.textContent.trim()).join('/') : el.textContent.trim()); });   // a stacked fraction answer reads n/d
    } else {
      out.sheetSlots += sh.querySelectorAll('.db, .cmp, .ld, .nbsb').length - sh.querySelectorAll('.fr.fb').length + Math.max(0, sh.querySelectorAll('.nbmr').length - 1) + sh.querySelectorAll('.nbpr').length / 2;
      sh.querySelectorAll('.nbstart').forEach(s => out.starts.push(s.textContent.replace('Start', '').trim()));
    }
  });
  out.sheets = sheets.length; out.keys = sheets.filter(s => s.classList.contains('key')).length;
  return out;
}

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ deviceScaleFactor: SHOTS ? 2 : 1, viewport: { width: 900, height: 1200 } });
  const page = await ctx.newPage(), view = await ctx.newPage();
  page.on('pageerror', e => console.log('page error:', e.message));
  await page.goto(BASE + '/lessons/player/fluency/index.json');
  await page.setContent('<!doctype html><title>check</title>');
  await view.goto(BASE + '/lessons/player/fluency/index.json');   // same origin as the fonts, so they load
  await page.addScriptTag({ url: BASE + '/lessons/player/nfprint.js' });
  await page.addScriptTag({ url: BASE + '/lessons/player/nfpages-b.js' });
  const FONTS = BASE + '/lessons/player/fonts/';
  const ids = await page.evaluate(() => window.AwsajNFPrint.TYPES.map(t => t.id + '|' + t.name + '|' + t.what + '|' + (t.sketch ? 1 : 0)));
  for (const id of ['fourcards', 'fourwork', 'chains', 'steppr']) { const t = ids.find(x => x.startsWith(id + '|')); if (!t || /—/.test(t) || !t.endsWith('|1')) { console.log('page type missing or not clean: ' + id); process.exit(1); } }
  let docs = 0, answers = 0, recomputed = 0, byFact = 0, pages = 0, notOk = 0, twinSame = 0, twinAll = 0;
  const bad = [], fail = (...a) => { if (bad.length < 400) bad.push(a.join(' · ')); };
  const allFacts = new Map();
  async function one(g, picks, type, opt) {
    const R = await page.evaluate(([type, picks, opt]) => { const NP = window.AwsajNFPrint, pl = NP.plan(type, picks, opt); if (!pl.ok) return { ok: false, why: pl.why };
      const D = NP.doc(type, picks, opt); return D ? { ok: true, html: D.html, items: D.items, n: D.n, pages: D.pages } : { ok: true, none: true }; }, [type, picks, opt]);
    const name = g + ' ' + type + ' [' + picks.map(p => p.name).join(' | ') + '] ' + JSON.stringify(opt);
    if (!R.ok) { notOk++; if (!R.why || /—|Grade/.test(R.why)) fail(name, 'plan said no without a clean reason: ' + R.why); return null; }
    if (R.none) { fail(name, 'plan ok but no page'); return null; }
    docs++;
    if (/—/.test(R.html)) fail(name, 'em dash');
    if (/Grade|Kindergarten|PK4/.test(R.html.replace(/<style>[\s\S]*?<\/style>/, ''))) fail(name, 'shows a grade');
    // (a) answers
    const pf = new Map(); picks.forEach(p => p.facts.forEach(f => pf.set(f.t + '|' + f.a, f)));
    const maxN = Math.max(...picks.flatMap(p => p.facts).flatMap(f => (f.t + ' ' + f.a).match(/\d[\d,]*/g) || []).map(num));
    const used = R.items.flatMap(it => it.list);
    R.items.forEach(it => {
      it.list.forEach(u => {
        answers++;
        if (!/□/.test(u.t) && !u.d && !u.p) fail(name, 'prompt without □: ' + u.t);
        const ok = recompute(u.t, u.a);
        if (ok === false) fail(name, 'wrong answer: ' + u.t + ' → ' + u.a);
        else if (ok === true) recomputed++;
        else { // not arithmetic: it must be a fact of the picks, unchanged
          const src = [...pf.values()].find(f => f.a === u.a && (f.t === u.t || (f.t + ' = □') === u.t || (f.t + '. □') === u.t || u.t === '□'));
          if (src) byFact++; else fail(name, 'answer not checked and not a pick fact: ' + u.t + ' → ' + u.a);
        }
      });
      if (type === 'chains') it.secs.forEach(sc => { let prev = null;
        it.list.slice(sc.from, sc.to).forEach(u => { const v = num(u.a); if (!Number.isInteger(v) || v <= 0 || v > maxN) fail(name, 'chain total out of range: ' + u.a + ' (max ' + maxN + ')');
          const first = (/^(?:Double |Half of )?([\d,]+)/.exec(u.t) || [])[1]; if (prev != null && num(first) !== prev) fail(name, 'chain step does not start from the last total: ' + u.t); prev = v; }); });
      if (it.secs) { const c = it.secs.reduce((t, s) => t + s.to - s.from, 0); if (c !== it.list.length) fail(name, 'sections cover ' + c + ' of ' + it.list.length); }
    });
    if (opt.sets === 2 && R.items.length === 2) { const k = u => u.t + '|' + u.a, a = new Set(R.items[0].list.map(k)); twinAll += R.items[1].list.length; twinSame += R.items[1].list.filter(u => a.has(k(u))).length; }
    // (b) layout, and the key in order
    await view.setContent(R.html.replace('<style>', '<style>.tools{display:none}'), { waitUntil: 'load' });
    await view.evaluate(FONTLOAD);
    const L = await view.evaluate(inPage);
    pages += L.sheets;
    L.over.slice(0, 3).forEach(o => fail(name, o));
    const want = used.map(u => String(u.a).replace(/,/g, '')), got = L.keyAns.map(x => x.replace(/,/g, ''));
    if (opt.key !== false) { if (want.join(' ') !== got.join(' ')) fail(name, 'key shows [' + got.slice(0, 12).join(' ') + '...] but used is [' + want.slice(0, 12).join(' ') + '...] (' + got.length + ' vs ' + want.length + ')'); }
    if (Math.round(L.sheetSlots) !== used.length) fail(name, 'sheet has ' + L.sheetSlots + ' answer spaces, used has ' + used.length);
    if (type === 'chains') { const st = R.items.flatMap(it => it.secs.map(s => it.list[s.from].t)); st.forEach((t, i) => { const f = (/^(?:Double |Half of )?([\d,]+)/.exec(t) || [])[1]; if (L.starts[i] !== f) fail(name, 'chain ' + i + ' start ' + L.starts[i] + ' vs ' + f); }); }
    const np = R.items.length * (type === 'steppr' ? 2 : 1) * (opt.key === false ? 1 : 2);
    if (L.sheets !== np) fail(name, L.sheets + ' sheets, want ' + np);
    return R;
  }
  const t0 = Date.now();
  for (const g of GRADES) {
    const sets = picksFor(g);
    for (const type of TYPES) for (const picks of sets) for (let s = 0; s < SEEDS; s++) {
      const opts = [{ code: 1000 + s * 37 + docs }, { code: 2000 + s * 53 + docs, timer: 120, sets: 2 }];
      if (type === 'fourcards') opts.push({ code: 3000 + s, cards: [4, 8][s % 2] });
      if (type === 'chains') opts.push({ code: 3000 + s, steps: [5, 10][s % 2], sets: 2 });
      for (const opt of opts) await one(g, picks, type, Object.assign({ key: true, fonts: FONTS }, opt));
    }
    console.log(g + ': ' + docs + ' docs so far, ' + bad.length + ' failures, ' + Math.round((Date.now() - t0) / 1000) + ' s');
  }
  console.log(`${docs} documents, ${pages} A4 pages; ${answers} answers: ${recomputed} recomputed, ${byFact} matched to their pick fact; ${notOk} plans said no (with a reason); twin set 2 repeats ${twinSame} of ${twinAll} problems of set 1; ${bad.length} failures.`);
  bad.slice(0, 40).forEach(b => console.log('  ' + b));

  if (SHOTS) {
    fs.mkdirSync(SHOTS, { recursive: true });
    const pk = (g, f) => picksFor(g).flat().find(f);
    const lv = (g, n) => { const D = JSON.parse(fs.readFileSync(path.join(DIR, g + '.json'), 'utf8')); const l = D.levels.find(l => l.l === n); return { name: 'Level ' + n, level: n, facts: l.facts }; };
    const sk = (g, name) => { const D = JSON.parse(fs.readFileSync(path.join(DIR, g + '.json'), 'utf8')); const s = D.skills.find(s => s.name === name); return { name: s.name, level: 0, facts: s.facts }; };
    const MOCK = '/mnt/project-files/m-jobs/fast-facts/print/png/';
    const plans = [
      ['fourcards', [lv('G3', 2), lv('G3', 8), lv('G3', 17)], {}, ['20-four-box-cards.png', '21-four-box-cards-key.png']],
      ['fourwork', [sk('G5', 'Mental 2-digit × 1-digit'), sk('G4', '± multiples of 10, 100 and 1,000'), sk('G5', '×6, ×9, ×7 and ÷')], { timer: 300 }, ['22-four-box-work.png']],
      ['chains', [lv('G3', 2), lv('G3', 9), lv('G3', 16)], { timer: 180 }, ['23-chains.png', '24-chains-key.png']],
      ['steppr', [sk('PK', 'Bonds to 10')], {}, ['26-step-practice-1.png', '27-step-practice-2.png']],
    ];
    for (const [type, picks, opt, mocks] of plans) {
      const R = await page.evaluate(([type, picks, opt]) => window.AwsajNFPrint.doc(type, picks, opt), [type, picks, Object.assign({ key: true, code: 4321, fonts: FONTS }, opt)]);
      await view.setContent(R.html.replace('<style>', '<style>.tools{display:none}body{background:#fff}.sheet{margin:0}'), { waitUntil: 'load' });
      await view.evaluate(FONTLOAD);
      const sh = await view.$$('.sheet'), names = [];
      for (let i = 0; i < sh.length; i++) { const key = await sh[i].evaluate(e => e.classList.contains('key')); const nm = `b-${type}-${type === 'steppr' ? 'page' + (i % 2 + 1) : 'sheet'}${key ? '-key' : ''}.png`; await sh[i].screenshot({ path: path.join(SHOTS, nm) }); names.push(nm); }
      // approved mockup left, built right
      const pairs = type === 'steppr' ? [[mocks[0], names[0]], [mocks[1], names[1]]] : type === 'fourwork' ? [[mocks[0], names[0]]] : [[mocks[0], names[0]], [mocks[1], names[1]]];
      for (const [k, [m, b]] of pairs.entries()) {
        const img = f => 'data:image/png;base64,' + fs.readFileSync(f).toString('base64');
        await view.setViewportSize({ width: 1500, height: 1100 });
        await view.setContent(`<body style="margin:0;background:#E9E6DF;font:700 22px Lexend,sans-serif"><div style="display:flex;gap:24px;padding:20px">${[['Approved mockup', img(MOCK + m)], ['Built', img(path.join(SHOTS, b))]].map(([l, s]) => `<div style="flex:1"><div style="padding:0 0 10px">${l}</div><img src="${s}" style="width:100%;border:1px solid #999;background:#fff"></div>`).join('')}</div></body>`, { waitUntil: 'load' });
        await view.screenshot({ path: path.join(SHOTS, `b-${type}-side-by-side${pairs.length > 1 ? '-' + (k + 1) : ''}.png`), fullPage: true });
        await view.setViewportSize({ width: 900, height: 1200 });
      }
      console.log('pictures: ' + type + ' ' + names.join(', '));
    }
  }
  await browser.close();
  process.exit(bad.length ? 1 : 0);
})();
