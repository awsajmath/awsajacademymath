#!/usr/bin/env node
// Drawing audit for the strand types (Tim, 4 Dec: "make sure you audit the drawings").
// For every strand type: 20 problems (seeds v1..v20, spread over the type's grades, params and levels),
// drawn on demo-size cards (325 x 690 px, key on) by demo_strands.html's own renderer, at 1x and 2x.
// Checks on every card:
//   cut   - an element of the card (story, prompt, frame, picture, answer boxes, key note) runs past the card edge
//   clip  - the SVG's drawing runs outside its own viewBox (cut off)
//   text  - two labels in the picture overlap
//   over  - two parts of the card (prompt, frame, picture, answer row ...) overlap
//   box   - a digit sits outside its answer box, or two answer boxes overlap
//   fill  - the picture uses less than 55% of its area in both directions (too small)
//   small - a label in the picture is drawn under 11 px tall on the card
// The picture-matches-numbers checks are the solvers in strands/*_test.js (they count the drawn parts);
// this script runs them through strands_test.js and reports the result.
// Usage: python3 -m http.server PORT (repo root), then
//   node lessons/regen/drawing_audit.js PORT [--types a,b] [--sheets DIR] [--md FILE]
'use strict';
const path = require('path'), fs = require('fs'), cp = require('child_process');
const { chromium } = require('playwright');
const ROOT = path.join(__dirname, '..', '..');
const args = process.argv.slice(2), PORT = args[0] || '8740';
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const ONLY = opt('--types', '') ? opt('--types').split(',') : null;
const SHEETS = path.resolve(ROOT, opt('--sheets', 'handoff/regen-strands/audit'));
const MD = path.resolve(ROOT, opt('--md', 'handoff/regen-strands/DRAWING_AUDIT.md'));
const SEEDS = 20, LEVELS = ['same', 'easier', 'harder'];

// combos per type, the same way the runner picks them (grades x solver params)
const R = require('./regen.js');
const CPV = new Set(Object.keys(R.TYPES));
const DIR = path.join(__dirname, 'strands'), files = fs.readdirSync(DIR).sort();
const owner = {};
for (const f of files.filter((f) => /\.js$/.test(f) && !/_test\.js$/.test(f))) {
  const before = new Set(Object.keys(R.TYPES)); require(path.join(DIR, f));
  for (const t of Object.keys(R.TYPES)) if (!before.has(t)) owner[t] = f.replace(/\.js$/, '');
}
const mods = files.filter((f) => /_test\.js$/.test(f)).map((f) => require(path.join(DIR, f)));
const types = Object.keys(R.TYPES).filter((t) => !CPV.has(t) && (!ONLY || ONLY.includes(t)));
function combos(type) {
  const mod = mods.find((m) => m.solve && m.solve[type]) || {}, out = [];
  for (const grade of R.TYPES[type].grades) for (const params of (mod.params && mod.params[type]) || [{}]) {
    if (params.grades && params.grades.indexOf(grade) < 0) continue;
    const P = Object.assign({ grade }, params); delete P.grades; out.push(P);
  }
  return out;
}
function plan(type) {
  const c = combos(type);
  return Array.from({ length: SEEDS }, (_, i) => ({ P: c[i % c.length], level: LEVELS[Math.floor(i / c.length) % 3 === 0 ? i % 3 : (i + Math.floor(i / c.length)) % 3], code: 'v' + (i + 1) }));
}

async function auditPage(page, type, items) {
  return page.evaluate(({ type, items }) => {
    const W = 325, H = 690;
    const main = document.querySelector('#main');
    main.style.overflow = 'visible'; main.style.height = 'auto';
    document.body.style.height = 'auto'; document.documentElement.style.height = 'auto';
    const probs = items.map((it) => Regen.generate(type, it.P, it.level, it.code));
    main.innerHTML = '<div id="sheet" style="display:grid;grid-template-columns:repeat(5,' + W + 'px);grid-auto-rows:' + H + 'px;gap:12px;padding:8px;background:#eef1f5;width:max-content">' +
      probs.map((p, i) => '<div class="card" data-i="' + i + '"><div class="bar ' + p.level + '"><span>' + (i + 1) + '. ' + p.level + ' <small>' + p.grade + ' tier ' + p.tier + '</small></span><span class="code">' + p.code + '</span></div>' +
        '<div class="body">' + problemHTML(p, { key: true, scale: 0.85, avail: 290 }) + '<div class="src"><b>Answer:</b> ' + esc(answerText(p)) + '</div></div></div>').join('') + '</div>';
    fitPictures(); fitLines();
    const R2 = (r) => ({ l: r.left, t: r.top, r: r.right, b: r.bottom, w: r.width, h: r.height });
    const inter = (a, b) => Math.max(0, Math.min(a.r, b.r) - Math.max(a.l, b.l)) * Math.max(0, Math.min(a.b, b.b) - Math.max(a.t, b.t));
    const issues = [];
    document.querySelectorAll('#sheet .card').forEach((card) => {
      const i = +card.dataset.i, p = probs[i], cr = R2(card.getBoundingClientRect()), add = (kind, msg) => issues.push({ i: i + 1, code: p.code, level: p.level, grade: p.grade, tier: p.tier, kind, msg });
      const body = card.querySelector('.body');
      // cut: anything past the card edge
      body.querySelectorAll('.story,.prompt,.frame,.pic,.ans,.keynote,.jb,.pic svg').forEach((el) => {
        const r = R2(el.getBoundingClientRect());
        if (r.w === 0 && r.h === 0) return;
        if (r.l < cr.l - 1 || r.r > cr.r + 1 || r.b > cr.b + 1) add('cut', (el.className.baseVal != null ? 'svg' : el.className) + ' runs past the card (' + Math.round(Math.max(cr.l - r.l, r.r - cr.r, r.b - cr.b)) + ' px)');
      });
      // over: card parts on top of each other
      const parts = [...body.children].filter((el) => !el.classList.contains('src')).map((el) => ({ el, r: R2(el.getBoundingClientRect()) })).filter((x) => x.r.h > 0);
      for (let a = 0; a < parts.length; a++) for (let b = a + 1; b < parts.length; b++) {
        const ov = inter(parts[a].r, parts[b].r);
        if (ov > 0 && Math.min(parts[a].r.b, parts[b].r.b) - Math.max(parts[a].r.t, parts[b].r.t) > 2) add('over', parts[a].el.className + ' overlaps ' + parts[b].el.className);
      }
      // picture
      const svg = body.querySelector('.pic svg');
      if (svg) {
        const vb = svg.viewBox && svg.viewBox.baseVal && svg.viewBox.baseVal.width ? svg.viewBox.baseVal : { x: 0, y: 0, width: +svg.getAttribute('width'), height: +svg.getAttribute('height') };
        // every drawn element, in the svg's own units; a text's box is cut down to its ink (no line gap below digits)
        const ctm = svg.getScreenCTM().inverse(), pt = svg.createSVGPoint();
        const toUser = (x, y) => { pt.x = x; pt.y = y; const q = pt.matrixTransform(ctm); return q; };
        svg.querySelectorAll('rect,circle,ellipse,line,polyline,polygon,path,text').forEach((el) => {
          const r = el.getBoundingClientRect(); if (!r.width && !r.height) return;
          let a = toUser(r.left, r.top), b = toUser(r.right, r.bottom);
          if (el.tagName === 'text') { const h = b.y - a.y; a = { x: a.x + 1, y: a.y + h * 0.22 }; b = { x: b.x - 1, y: b.y - h * 0.2 }; }
          const out = Math.max(vb.x - a.x, vb.y - a.y, b.x - (vb.x + vb.width), b.y - (vb.y + vb.height));
          if (out > 1.5) add('clip', el.tagName + (el.tagName === 'text' ? ' "' + el.textContent.trim() + '"' : '') + ' is cut off at the picture edge (' + Math.round(out) + ' units)');
        });
        const texts = [...svg.querySelectorAll('text')].map((t) => ({ t, r: R2(t.getBoundingClientRect()) })).filter((x) => x.r.w > 0 && x.t.textContent.trim());
        for (let a = 0; a < texts.length; a++) for (let b = a + 1; b < texts.length; b++) {
          const ov = inter(texts[a].r, texts[b].r), small = Math.min(texts[a].r.w * texts[a].r.h, texts[b].r.w * texts[b].r.h);
          if (small > 0 && ov / small > 0.2) add('text', '"' + texts[a].t.textContent.trim() + '" overlaps "' + texts[b].t.textContent.trim() + '"');
        }
        // small: a label drawn under 11 px tall on the card cannot be read at slide size
        const tiny = texts.filter((x) => x.r.h < 11);
        if (tiny.length) add('small', tiny.length + ' label(s) drawn under 11 px tall (' + tiny.slice(0, 3).map((x) => '"' + x.t.textContent.trim() + '" ' + x.r.h.toFixed(0) + ' px').join(', ') + ')');
        const pic = R2(svg.parentElement.getBoundingClientRect()), sr = R2(svg.getBoundingClientRect());
        // drawn size: the viewBox is fitted into the svg box keeping its shape
        const k = Math.min(sr.w / vb.width, sr.h / vb.height), dw = vb.width * k, dh = vb.height * k;
        const fw = dw / pic.w, fh = dh / Math.max(1, pic.h - 12);
        if (Math.max(fw, fh) < 0.55) add('fill', 'picture fills ' + Math.round(fw * 100) + '% of the width and ' + Math.round(fh * 100) + '% of the height');
      }
      // box: digits inside their boxes, boxes apart
      const jbs = [...body.querySelectorAll('.jb')].map((el) => ({ el, r: R2(el.getBoundingClientRect()) }));
      jbs.forEach((j) => j.el.querySelectorAll('.dc').forEach((d) => {
        const rng = document.createRange(); rng.selectNodeContents(d);
        const tr = [...rng.getClientRects()].filter((x) => x.width > 0)[0];
        if (tr && (tr.left < j.r.l - 1 || tr.right > j.r.r + 1)) add('box', 'digit "' + d.textContent + '" outside its box');
      }));
      // a box drawn in the picture (meta.slots) must fit its slot
      body.querySelectorAll('foreignObject').forEach((fo) => {
        const fr = R2(fo.getBoundingClientRect()), jb = fo.querySelector('.jb'); if (!jb) return;
        const r = R2(jb.getBoundingClientRect());
        if (r.l < fr.l - 1 || r.r > fr.r + 1 || r.t < fr.t - 1 || r.b > fr.b + 1) add('box', 'answer box runs out of its place in the picture');
      });
      for (let a = 0; a < jbs.length; a++) for (let b = a + 1; b < jbs.length; b++) if (inter(jbs[a].r, jbs[b].r) > 4) add('box', 'answer boxes overlap');
    });
    const sheet = document.querySelector('#sheet').getBoundingClientRect();
    return { issues, w: Math.ceil(sheet.width), h: Math.ceil(sheet.height) };
  }, { type, items });
}

(async () => {
  fs.mkdirSync(SHEETS, { recursive: true });
  const browser = await chromium.launch();
  const results = [];
  for (const scale of [1, 2]) {
    const ctx = await browser.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: scale });
    const page = await ctx.newPage();
    for (const type of types) {
      await page.goto('http://localhost:' + PORT + '/lessons/regen/demo_strands.html?type=' + type + '&key=1', { waitUntil: 'load' });
      await page.waitForSelector('body[data-ready="1"]');
      await page.evaluate(() => document.fonts.ready);
      const items = plan(type);
      const res = await auditPage(page, type, items);
      if (scale === 1) await page.locator('#sheet').screenshot({ path: path.join(SHEETS, type + '.jpg'), type: 'jpeg', quality: 72 });
      res.issues.forEach((x) => { x.scale = scale; });
      let row = results.find((r) => r.type === type);
      if (!row) results.push(row = { type, strand: owner[type], issues: [] });
      row.issues.push(...res.issues);
      process.stdout.write('.');
    }
    await ctx.close();
  }
  await browser.close();
  // solvers: the picture matches the numbers
  let solver = '';
  try { solver = cp.execSync('node ' + path.join(__dirname, 'strands_test.js') + ' ' + SEEDS, { encoding: 'utf8' }); } catch (e) { solver = e.stdout || String(e); }
  const solverLine = (solver.match(/^\d+ problems.*$/m) || ['(no result)'])[0];
  const total = results.reduce((a, r) => a + r.issues.length, 0);
  const kinds = {}; results.forEach((r) => r.issues.forEach((x) => { kinds[x.kind] = (kinds[x.kind] || 0) + 1; }));
  const L = [];
  L.push('# Drawing audit: Regenerate strands', '');
  L.push('Made by `node lessons/regen/drawing_audit.js PORT` (Tim, 4 Dec: "make sure you audit the drawings").', '');
  L.push('Every strand type: ' + SEEDS + ' problems (codes v1 to v' + SEEDS + ', spread over the type\'s grades, settings and Easier, Same and Harder), drawn with the key on, on demo-size cards (325 x 690 px) by `demo_strands.html`\'s own renderer, at 1x and 2x.', '');
  L.push('**Result: ' + total + ' problems found** in ' + types.length + ' types (' + types.length * SEEDS * 2 + ' cards checked).' + (total ? ' By kind: ' + Object.entries(kinds).map(([k, v]) => k + ' ' + v).join(', ') + '.' : ''), '');
  L.push('**The picture matches the numbers:** the solvers in `strands/*_test.js` read every picture (they count shaded and equal parts, bar and circle part sizes, array rows and columns, number-line marks and hops, column digits, counters and blocks) and work the answer out from it. `node lessons/regen/strands_test.js ' + SEEDS + '`: ' + solverLine + '.', '');
  L.push('Checks on every card: **cut** (a part runs past the card edge), **clip** (the drawing runs outside its own SVG area), **text** (two labels in a picture overlap), **over** (two parts of the card overlap), **box** (a digit outside its answer box, or two boxes overlap), **fill** (the picture uses under 55% of its area both ways), **small** (a label in the picture is drawn under 11 px tall on the card).', '');
  L.push('## Problems', '');
  if (!total) L.push('None.', '');
  for (const r of results.filter((r) => r.issues.length)) {
    L.push('### ' + r.type + ' (' + r.strand + ')', '');
    const seen = new Map();
    r.issues.forEach((x) => { const k = x.kind + ': ' + x.msg.replace(/\d+ px|\d+%/g, 'N') + ' (' + x.grade + ', ' + x.level + ')'; seen.set(k, (seen.get(k) || []).concat(x.i + '@' + x.scale + 'x')); });
    for (const [k, v] of seen) L.push('- ' + k + ': cards ' + [...new Set(v)].join(', '));
    L.push('');
  }
  L.push('## Contact sheets', '');
  L.push('One sheet per type, 20 cards each, key on: `' + path.relative(path.dirname(MD), SHEETS) + '/<type>.png`.', '');
  L.push('| Type | Strand | Problems | Sheet |', '|---|---|---|---|');
  for (const r of results) L.push('| ' + r.type + ' | ' + r.strand + ' | ' + r.issues.length + ' | [' + r.type + '.jpg](' + path.relative(path.dirname(MD), path.join(SHEETS, r.type + '.jpg')) + ') |');
  fs.writeFileSync(MD, L.join('\n') + '\n');
  console.log('\n' + total + ' drawing problems in ' + types.length + ' types; ' + solverLine);
  console.log('wrote ' + path.relative(ROOT, MD));
})();
