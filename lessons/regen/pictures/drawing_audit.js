// Drawing audit (report first, Tim 4 Dec): checks every picture the Regenerate engine draws.
//
//   node lessons/regen/pictures/drawing_audit.js [--seeds 20] [--json OUT.json] [--md OUT.md] [--sheet OUT.png]
//                                                [--no-new] [--quiet]
//
// What it draws:
//   - every counting object (pictures/objects.js, the engine's own OBJECTS shapes, and the NEW objects in
//     pictures/objects_new.js, added in memory only) in groups of 1 to 20 in a ten frame, 6 to 20 scattered
//     (--seeds layouts each; the engine never scatters fewer than 6) and 21 to 50 (rows of 10);
//   - every problem type in Regen.TYPES (and any registered from lessons/regen/types/*.js) over its grades,
//     tiers and parameter variants: --seeds seeds per type and tier, through Regen.generate.
// What it checks, for each picture, in Chrome (Playwright, page.setContent, Andika loaded from lessons/_kit/fonts):
//   right    it is the right object or picture for the problem (the kind the problem names, the checked drawing,
//            blocks to 999 and place value counters above, ...);
//   count    the count shown matches the answer (objects, counters, blocks, place value counters, chart digits,
//            the number at the arrow, the hops, the number track);
//   overlap  nothing overlaps: objects, counters, blocks, and text over text or over a mark (arrow, hop, dot);
//   cut      nothing is cut off: every element, with its stroke, lies inside the viewBox;
//   fill     the drawn content's bounding box fills at least 75% of the viewBox area;
//   render   rendered as an image at 1x and 2x (canvas), the inked area agrees with the geometry (within 5%).
// It also measures the smallest object or counter in px at 1x (for the report; no pass mark).
// Output: a summary on stdout, --json the full results, --md the problem list (markdown), --sheet a contact
// sheet PNG of every object and every picture type (with the worst examples and their problems).
'use strict';
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const HERE = __dirname, ROOT = path.resolve(HERE, '../../..');
const argv = process.argv.slice(2);
const opt = (k, d) => { const i = argv.indexOf(k); return i >= 0 ? argv[i + 1] : d; };
const SEEDS = +opt('--seeds', 20), QUIET = argv.includes('--quiet'), WITH_NEW = !argv.includes('--no-new');

// ---------------------------------------------------------------- the engine, with the new objects in memory
const OBJ = require('./objects.js');
const OLD_KINDS = Object.keys(OBJ);
let NEW = {};
if (WITH_NEW && fs.existsSync(path.join(HERE, 'objects_new.js'))) {
  NEW = require('./objects_new.js');
  Object.keys(NEW).forEach((k) => { if (!OBJ[k]) OBJ[k] = NEW[k]; });
}
const Regen = require('../regen.js');
const typesDir = path.join(HERE, '..', 'types');
if (fs.existsSync(typesDir)) {
  fs.readdirSync(typesDir).filter((f) => /\.js$/.test(f) && !/_solve\.js$/.test(f)).forEach((f) => {
    try { require(path.join(typesDir, f)); } catch (e) { console.error('could not load types/' + f + ': ' + e.message); }
  });
}
const BUILTIN = Object.keys(Regen.kit.OBJECTS);

// parameter variants per type (other types: {})
const VARIANTS = {
  moreless: [1, 10, 100, 1000, 10000, 100000].reduce((a, d) => a.concat([{ delta: d, dir: 'more' }, { delta: d, dir: 'less' }]), []),
  round: [10, 100, 1000, 10000, 100000].map((p) => ({ place: p })),
  times10: ['×', '÷'].reduce((a, op) => a.concat([1, 2, 3].map((p) => ({ op, power: p }))), []),
  sequence: [1, 2, 5, 10, 100, 1000].map((s) => ({ step: s })),
  order: [{ dir: 'up' }, { dir: 'down' }]
};

// ---------------------------------------------------------------- the pictures to check
function collect() {
  const items = [];
  // 1. counting objects: groups of 1 to 20 (ten frame, scattered) and 21 to 50 (rows)
  const kinds = OLD_KINDS.concat(Object.keys(NEW).filter((k) => OLD_KINDS.indexOf(k) < 0));
  kinds.forEach((k) => {
    for (let n = 1; n <= 20; n++) {
      items.push({ group: 'object', obj: k, isNew: !!NEW[k] && OLD_KINDS.indexOf(k) < 0, show: 'frame', n, layout: 1 });
      // scattered from 6 only: the engine never scatters 1 to 5 (T.count scatters 6 to 10 and 11 to 20; 1 to 5 are
      // always in a ten frame). Trimmed to its objects, a 1 to 5 object picture is so small (one apple: 36 x 41) that
      // the 3 px margin for the outlines alone takes it under 75% fill, and its antialiased edges under the render rule
      if (n >= 6) for (let s = 1; s <= SEEDS; s++) items.push({ group: 'object', obj: k, isNew: !!NEW[k] && OLD_KINDS.indexOf(k) < 0, show: 'scatter', n, layout: 1000 * n + s });
    }
    [21, 30, 37, 50].forEach((n) => items.push({ group: 'object', obj: k, isNew: !!NEW[k] && OLD_KINDS.indexOf(k) < 0, show: 'rows', n, layout: n }));
  });
  items.forEach((it) => {
    const p = Regen.build('count', { grade: 'K' }, { n: it.n, obj: it.obj, show: it.show, layout: it.layout });
    it.type = 'count'; it.picture = p.picture; it.meta = p.meta; it.answer = p.answer; it.prompt = p.prompt;
  });
  // 2. every problem type over grades, tiers, variants and seeds
  const seen = new Set(), errors = [];
  Object.keys(Regen.TYPES).forEach((type) => {
    const T = Regen.TYPES[type], grades = T.grades || Regen.GRADES, vars = VARIANTS[type] || [{}];
    let maxT = 0;
    grades.forEach((g) => vars.forEach((v) => { try { maxT = Math.max(maxT, Regen.tiers(type, Object.assign({ grade: g }, v)).length); } catch (e) { /* no tiers */ } }));
    for (let ti = 0; ti < maxT; ti++) {
      for (let s = 1; s <= SEEDS; s++) {
        const g = grades[s % grades.length], v = vars[Math.floor(s / grades.length) % vars.length];
        const P = Object.assign({ grade: g, tier: ti }, v);
        let list; try { list = Regen.tiers(type, P); } catch (e) { continue; }
        if (ti >= list.length) continue;
        let p;
        try { p = Regen.generate(type, P, 'same', s); } catch (e) { errors.push({ type, grade: g, tier: ti, seed: s, params: v, error: e.message }); continue; }
        if (!p.picture) continue;
        const key = type + '|' + p.picture;
        if (seen.has(key)) continue;
        seen.add(key);
        items.push({ group: 'type', type, grade: g, tier: ti, seed: s, params: v, picture: p.picture, meta: p.meta, answer: p.answer,
          answerParts: p.answerParts, prompt: p.prompt, obj: p.meta && p.meta.obj, values: p.values, choices: p.choices });
      }
    }
  });
  return { items, errors };
}

// ---------------------------------------------------------------- the in-page checker
function pageCheck(batch) {
  /* eslint-env browser */
  const NS = 'http://www.w3.org/2000/svg';
  const host = document.getElementById('host');
  const out = [];
  function corners(el, b, root) {
    const m = root.getScreenCTM().inverse().multiply(el.getScreenCTM());
    const pts = [[b.x, b.y], [b.x + b.width, b.y], [b.x, b.y + b.height], [b.x + b.width, b.y + b.height]].map(([x, y]) => {
      const p = root.createSVGPoint(); p.x = x; p.y = y; return p.matrixTransform(m);
    });
    const xs = pts.map((p) => p.x), ys = pts.map((p) => p.y);
    return { x: Math.min(...xs), y: Math.min(...ys), x2: Math.max(...xs), y2: Math.max(...ys), k: Math.hypot(m.a, m.b) };
  }
  function attr(el, a) {
    let e = el;
    while (e && e.getAttribute) { const v = e.getAttribute(a); if (v != null) return v; if (e.tagName === 'svg' && e.parentNode && e.parentNode.id === 'host') break; e = e.parentNode; }
    return null;
  }
  const inter = (a, b, tol) => a.x2 > b.x + tol && b.x2 > a.x + tol && a.y2 > b.y + tol && b.y2 > a.y + tol;
  const inside = (a, b, tol) => a.x >= b.x - tol && a.y >= b.y - tol && a.x2 <= b.x2 + tol && a.y2 <= b.y2 + tol;
  const fmtN = (n) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  const num = (s) => Number(String(s).replace(/,/g, ''));
  batch.forEach((it) => {
    host.innerHTML = it.picture;
    const root = host.querySelector('svg');
    const vb = (root.getAttribute('viewBox') || '').trim().split(/\s+/).map(Number);
    const W = vb[2], H = vb[3], label = root.getAttribute('aria-label') || '';
    const probs = [];
    const add = (kind, detail) => probs.push({ kind, detail });
    const leaves = [];
    root.querySelectorAll('rect,circle,ellipse,line,path,polygon,polyline,text').forEach((el) => {
      if (el.closest('defs')) return;
      const fill = attr(el, 'fill'), stroke = attr(el, 'stroke');
      const op = Number(attr(el, 'opacity') || 1);
      const noFill = fill === 'none' || (fill == null && el.tagName === 'line');
      const noStroke = stroke == null || stroke === 'none';
      if (op === 0 || (noFill && noStroke)) return;
      let b = el.getBBox();
      if (el.tagName === 'text') {
        // getBBox gives the em box (line height); use the ink of the digits and letters: cap height above the
        // baseline, and below it only for a comma or a letter with a descender
        const fs = Number(attr(el, 'font-size') || 16), y0 = Number(el.getAttribute('y') || 0), t = el.textContent;
        b = { x: b.x, width: b.width, y: y0 - 0.74 * fs, height: 0.74 * fs + (/[,;gjpqy]/.test(t) ? 0.2 * fs : 0.02 * fs) };
      }
      const c = corners(el, b, root);
      const sw = noStroke ? 0 : Number(attr(el, 'stroke-width') || 1) * c.k / 2;
      c.x -= sw; c.y -= sw; c.x2 += sw; c.y2 += sw;
      c.el = el; c.tag = el.tagName; c.fill = (fill || '').toLowerCase(); c.stroke = (stroke || '').toLowerCase();
      c.bg = !noFill && /^(#fff|#ffffff|white)$/.test(c.fill) && noStroke;     // a plain white background
      leaves.push(c);
    });
    // cut off
    const cut = leaves.filter((c) => c.x < -0.75 || c.y < -0.75 || c.x2 > W + 0.75 || c.y2 > H + 0.75);
    if (cut.length) {
      const c = cut[0], what = c.tag === 'text' ? 'text "' + c.el.textContent + '"' : c.tag;
      add('cut', cut.length + ' element(s) outside the viewBox (' + W + ' x ' + H + '), e.g. ' + what + ' at x ' + c.x.toFixed(1) + ' to ' + c.x2.toFixed(1) + ', y ' + c.y.toFixed(1) + ' to ' + c.y2.toFixed(1));
    }
    // fill: drawn content's bounding box (clipped to the viewBox) against the viewBox
    const ink = leaves.filter((c) => !c.bg);
    let ux = Infinity, uy = Infinity, ux2 = -Infinity, uy2 = -Infinity;
    ink.forEach((c) => { ux = Math.min(ux, c.x); uy = Math.min(uy, c.y); ux2 = Math.max(ux2, c.x2); uy2 = Math.max(uy2, c.y2); });
    ux = Math.max(0, ux); uy = Math.max(0, uy); ux2 = Math.min(W, ux2); uy2 = Math.min(H, uy2);
    const fill = ink.length ? (ux2 - ux) * (uy2 - uy) / (W * H) : 0;
    if (fill < 0.75) add('fill', 'content fills ' + Math.round(fill * 100) + '% of the picture (' + (ux2 - ux).toFixed(0) + ' x ' + (uy2 - uy).toFixed(0) + ' of ' + W + ' x ' + H + ')');
    // units: lesson objects (data-obj), counters, blocks, place value counters
    const objs = [...root.querySelectorAll('[data-obj]')].map((g) => { const c = corners(g, g.getBBox(), root); c.kind = g.getAttribute('data-obj'); c.el = g; return c; });
    const inObj = (c) => !!c.el.closest('[data-obj]');
    const counters = leaves.filter((c) => c.tag === 'circle' && !inObj(c) && (c.fill === '#e04a3a' || c.stroke === '#222') && c.fill !== '#fff' && c.fill !== '#111');
    const flats = leaves.filter((c) => c.tag === 'rect' && c.stroke === '#3d6b12'), rods = leaves.filter((c) => c.tag === 'rect' && c.stroke === '#9a7a00'),
      cubes = leaves.filter((c) => c.tag === 'rect' && c.stroke === '#7a1010');
    const units = objs.length ? objs : counters.concat(flats, rods, cubes);
    let over = 0, ex = '';
    for (let i = 0; i < units.length; i++) for (let j = i + 1; j < units.length; j++) {
      // geometry without the stroke for blocks and counters (touching outlines are fine)
      if (inter(units[i], units[j], objs.length ? 0.5 : 1.6)) { over++; if (!ex) ex = (units[i].kind || units[i].tag) + ' and ' + (units[j].kind || units[j].tag); }
    }
    if (over) add('overlap', over + ' pair(s) of objects overlap, e.g. ' + ex);
    // objects stay inside their ten frame cell
    const cells = leaves.filter((c) => c.tag === 'rect' && c.fill === '#fff' && c.stroke === '#333');
    if (cells.length && /ten frame|two pictures/.test(label)) {
      const outside = units.filter((u) => !cells.some((c) => inside(u, c, 1.0)));
      if (outside.length) add('overlap', outside.length + ' object(s) cross the ten frame lines');
    }
    // text over text, and text over marks (arrow, hops, dots, counters)
    const texts = leaves.filter((c) => c.tag === 'text');
    for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) if (inter(texts[i], texts[j], 1)) add('overlap', 'text "' + texts[i].el.textContent + '" over text "' + texts[j].el.textContent + '"');
    const marks = leaves.filter((c) => c.tag !== 'text' && !inObj(c) && (c.tag === 'polygon' || c.tag === 'path' || c.tag === 'circle' || (c.tag === 'line' && Number(attr(c.el, 'stroke-width') || 1) >= 4)));
    texts.forEach((t) => {
      const tb = { x: t.x + 1, y: t.y + 2, x2: t.x2 - 1, y2: t.y2 - 2 };
      marks.forEach((m) => {
        if (!inter(tb, m, 0)) return;
        let hit = true;
        if (m.tag === 'path' || m.tag === 'line') {           // sample the stroke, not its box
          const el = m.el, L = el.getTotalLength ? el.getTotalLength() : 0; hit = false;
          const mm = root.getScreenCTM().inverse().multiply(el.getScreenCTM());
          for (let s = 0; s <= 40 && !hit; s++) { const p = el.getPointAtLength(L * s / 40).matrixTransform(mm); if (p.x > tb.x && p.x < tb.x2 && p.y > tb.y && p.y < tb.y2) hit = true; }
        }
        if (hit) add('overlap', 'text "' + t.el.textContent + '" over a ' + m.tag);
      });
    });
    const badText = [...root.querySelectorAll('text')].filter((t) => /undefined|NaN|null/.test(t.textContent));
    if (badText.length) add('right', 'text "' + badText[0].textContent + '" in the picture');
    // right object, and the count shown against the answer
    const meta = it.meta || {}, ans = it.answer;
    function blocksValue(region) {
      const inR = (c) => !region || inside(c, region, 2);
      return 100 * flats.filter(inR).length + 10 * rods.filter(inR).length + cubes.filter(inR).length;
    }
    function pvCountersValue() {
      const heads = leaves.filter((c) => c.tag === 'rect' && Math.abs((c.y2 - c.y) - 27.5) < 2).sort((a, b) => a.x - b.x);
      let v = 0;
      heads.forEach((h, i) => {
        const k = heads.length - 1 - i;
        const n = counters.filter((c) => c.x >= h.x - 0.5 && c.x2 <= h.x2 + 0.5 && c.y > h.y2 - 0.5).length;
        if (n > 9) add('count', 'more than 9 counters in one column');
        v += n * Math.pow(10, k);
      });
      return v;
    }
    const big = (s) => [...root.querySelectorAll('text')].filter((t) => Number(t.getAttribute('font-size')) >= 24);
    if (it.type === 'count') {
      const want = meta.n;
      if (objs.length) {
        if (objs.length !== want || String(want) !== String(ans)) add('count', objs.length + ' objects drawn, answer ' + ans + ' (meta.n ' + want + ')');
        const wrong = objs.filter((o) => o.kind !== meta.obj);
        if (wrong.length) add('right', wrong.length + ' object(s) are not ' + meta.obj);
        if (it.noun && it.prompt.indexOf(it.noun) < 0) add('right', 'the question does not name the ' + it.noun);
        const smallest = Math.min(...objs.map((o) => Math.max(o.x2 - o.x, o.y2 - o.y)));
        it._min = smallest;
      } else {
        const n = counters.length;
        if (n !== want) add('count', n + ' shapes drawn, answer ' + ans);
      }
      if (it.bodyOk === false) add('right', 'the ' + meta.obj + ' drawing is not the checked one in objects.js');
    } else if (/base ten blocks/.test(label)) {
      const v = blocksValue(null);
      if (v !== meta.n) add('count', 'the blocks show ' + v + ', the problem is about ' + meta.n);
      if (meta.n > 999) add('right', 'blocks for a number over 999');
    } else if (/place value counters/.test(label)) {
      const v = pvCountersValue();
      if (v !== meta.n) add('count', 'the counters show ' + fmtN(v) + ', the problem is about ' + fmtN(meta.n));
      if (meta.n <= 999) add('right', 'place value counters for a number to 999 (blocks expected)');
    } else if (/two pictures/.test(label)) {
      const gs = [...root.children].filter((g) => g.tagName === 'g').map((g) => corners(g, g.getBBox(), root));
      const vals = gs.map((g) => {
        const os = counters.filter((c) => inside(c, g, 2)).length;
        return os || blocksValue(g);
      });
      if (vals[0] !== meta.a || vals[1] !== meta.b) add('count', 'the pictures show ' + vals.join(' and ') + ', the numbers are ' + meta.a + ' and ' + meta.b);
    } else if (/^place value chart$/.test(label)) {
      const d = big().sort((a, b) => a.getBBox().x - b.getBBox().x).map((t) => t.textContent).join('');
      if (num(d) !== meta.n) add('count', 'the chart shows ' + d + ', the number is ' + meta.n);
    } else if (/^rounding number line$/.test(label)) {
      // the rounding line (round, story_round): two candidates at the ends, halfway between them at the middle,
      // the number in its box and its dot at its place, and the answer is one of the two candidates
      const T = (sel) => [...root.querySelectorAll('text' + sel)].map((t) => ({ x: +t.getAttribute('x'), v: num(t.textContent) }));
      const cand = T('[data-cand]').sort((a, b) => a.x - b.x), half = T('[data-half]'), nT = T('[data-n]');
      const dot = root.querySelector('circle'), arrow = root.querySelector('line[data-arrow]');
      if (cand.length !== 2 || half.length !== 1 || nT.length !== 1 || !dot || !arrow) add('count', 'the rounding line is missing its candidates, halfway, number, dot or arrow');
      else {
        const at = (x) => cand[0].v + (x - cand[0].x) * (cand[1].v - cand[0].v) / (cand[1].x - cand[0].x), tol = 1e-3 * (cand[1].v - cand[0].v);
        const n = nT[0].v, dx = +dot.getAttribute('cx');
        if (meta.n != null && n !== meta.n) add('count', 'the box shows ' + n + ', the number is ' + meta.n);
        if (!(n >= cand[0].v && n <= cand[1].v)) add('count', 'the number ' + n + ' is not between ' + cand[0].v + ' and ' + cand[1].v);
        if (Math.abs(at(dx) - n) > tol) add('count', 'the dot is at ' + at(dx) + ', the number is ' + n);
        if (Math.abs(+arrow.getAttribute('x1') - dx) > 0.01) add('count', 'the arrow does not point at the dot');
        if (half[0].v !== (cand[0].v + cand[1].v) / 2 || Math.abs(at(half[0].x) - half[0].v) > tol) add('count', 'halfway is not ' + (cand[0].v + cand[1].v) / 2 + ' at the middle');
        if (cand.every((c) => c.v !== num(ans))) add('count', 'the answer ' + ans + ' is not one of the two candidates');
      }
    } else if (/^number line from /.test(label)) {
      // the estimate line (est_*): end labels as named, each under its end mark, the halfway mark at halfway,
      // arrows between the ends, the dot's number at the dot, the ? at halfway (and the answer is halfway)
      const m = /^number line from ([\d,]+) to ([\d,]+)$/.exec(label), A = m ? num(m[1]) : NaN, B = m ? num(m[2]) : NaN;
      const ends = [...root.querySelectorAll('text[data-k="end"]')].map((t) => ({ x: +t.getAttribute('x'), v: num(t.textContent) })).sort((a, b) => a.x - b.x);
      const xs = (sel) => [...root.querySelectorAll(sel)].map((e) => +(e.getAttribute('x1') || e.getAttribute('cx') || e.getAttribute('x')));
      if (ends.length !== 2 || ends[0].v !== A || ends[1].v !== B) add('count', 'the end labels are not ' + A + ' and ' + B);
      else {
        const at = (x) => A + (x - ends[0].x) * (B - A) / (ends[1].x - ends[0].x), tol = 1e-3 * (B - A);
        const endX = xs('line[data-k="end"]').sort((a, b) => a - b);
        if (endX.length !== 2 || Math.abs(endX[0] - ends[0].x) > 0.01 || Math.abs(endX[1] - ends[1].x) > 0.01) add('count', 'an end label is not under its end mark');
        xs('line[data-k="half"]').forEach((x) => { if (Math.abs(at(x) - (A + B) / 2) > tol) add('count', 'the halfway mark is at ' + at(x)); });
        xs('line[data-k="arrow"]').forEach((x) => { if (!(at(x) > A && at(x) < B)) add('count', 'an arrow is outside the line, at ' + at(x)); });
        const dotC = xs('circle[data-k="dot"]'), dotT = [...root.querySelectorAll('text[data-k="dot"]')];
        if (dotC.length !== dotT.length || dotC.some((x, i) => Math.abs(at(x) - num(dotT[i].textContent)) > tol || Math.abs(+dotT[i].getAttribute('x') - x) > 0.01)) add('count', 'the dot is not at its number');
        const ask = xs('text[data-k="ask"]');
        if (ask.length && (Math.abs(at(ask[0]) - (A + B) / 2) > tol || num(ans) !== (A + B) / 2)) add('count', 'the ? is not at halfway, or the answer ' + ans + ' is not halfway');
      }
    } else if (/^word card$/.test(label)) {
      // the words the question names (match_numeral, match_parts), and the right choice is the number
      const card = [...root.querySelectorAll('text')].map((t) => t.textContent).join(' ').replace(/\s+/g, ' ').trim();
      const q = /^Which number (?:is|has) (.+)\?$/.exec(it.prompt || '');
      if (!card || !q || q[1] !== card) add('count', 'the card says "' + card + '", the question names "' + (q ? q[1] : '') + '"');
      const ch = it.choices;
      if (!ch || meta.n == null || num(ch.items[ch.right]) !== meta.n) add('count', 'the right choice is not ' + meta.n);
    } else if (/^two numbers to compare$/.test(label)) {
      const ns = [...root.querySelectorAll('text')].sort((a, b) => +a.getAttribute('x') - +b.getAttribute('x')).map((t) => num(t.textContent));
      if (ns.length !== 2 || ns[0] !== meta.a || ns[1] !== meta.b) add('count', 'the picture shows ' + ns.join(' and ') + ', the numbers are ' + meta.a + ' and ' + meta.b);
      if (!root.querySelector('circle')) add('count', 'no circle for the sign');
    } else if (/number line/.test(label)) {
      const ticks = leaves.filter((c) => c.tag === 'line' && c.stroke === '#222' && Math.abs(c.el.getAttribute('x1') - c.el.getAttribute('x2')) < 0.01).map((c) => +c.el.getAttribute('x1')).sort((a, b) => a - b);
      const labs = [...root.querySelectorAll('text')].map((t) => ({ x: +t.getAttribute('x'), v: num(t.textContent) })).sort((a, b) => a.x - b.x);
      const arrow = leaves.find((c) => c.tag === 'line' && c.stroke === '#1f4e8c');
      if (!arrow || labs.length < 2) add('count', 'no arrow or fewer than 2 labels');
      else {
        const ax = +arrow.el.getAttribute('x1'), a0 = labs[0], a1 = labs[labs.length - 1];
        const v = a0.v + (ax - a0.x) / (a1.x - a0.x) * (a1.v - a0.v);
        if (Math.abs(v - num(ans)) > 1e-6 * Math.max(1, Math.abs(v))) add('count', 'the arrow is at ' + v + ', the answer is ' + ans);
        if (!ticks.some((x) => Math.abs(x - ax) < 0.01)) add('count', 'the arrow is not on a tick mark');
      }
    } else if (/hops/.test(label)) {
      const d = big().filter((t) => /^\d$/.test(t.textContent)).sort((a, b) => a.getBBox().x - b.getBBox().x).map((t) => t.textContent).join('');
      const want = String(meta.a).replace(/[.,]/g, '');
      if (d !== want) add('count', 'the chart shows the digits ' + d + ', the number is ' + meta.a);
      const hops = [...root.querySelectorAll('text')].filter((t) => /[×÷]10/.test(t.textContent)).length;
      const P = it.params || {};
      if (P.power && hops !== P.power) add('count', hops + ' hops drawn for ' + (P.op || '×') + ' 10^' + P.power);
    } else if (/number track/.test(label)) {
      let cellsT = [...root.querySelectorAll('text')].sort((a, b) => +a.getAttribute('x') - +b.getAttribute('x')).map((t) => t.textContent);
      const seq = meta.seq || [], parts = it.answerParts || [];
      // tiny_count: the track leaves the missed number out (no ? cell); put a ? where it belongs, then check as usual
      if (cellsT.indexOf('?') < 0 && meta.m != null && seq.indexOf(meta.m) > 0) { cellsT = cellsT.slice(); cellsT.splice(seq.indexOf(meta.m), 0, '?'); }
      let bad = cellsT.length !== seq.length, qi = 0;
      cellsT.forEach((c, i) => {
        if (c === '?') { if (String(seq[i]) !== String(parts[qi])) bad = true; qi++; } else if (num(c) !== seq[i]) bad = true;
      });
      if (qi !== parts.length) bad = true;
      if (bad) add('count', 'the track shows ' + cellsT.join(' ') + ', the sequence is ' + seq.join(' ') + ', the answer ' + parts.join(', '));
    } else {
      add('right', 'no count rule for a picture labeled "' + label + '" (' + it.type + ')');
    }
    // the smallest counter or block cube, in px at 1x
    if (it._min == null && units.length) it._min = Math.min(...units.map((u) => Math.max(u.x2 - u.x, u.y2 - u.y)));
    out.push({ W, H, label, fill: +fill.toFixed(3), probs, min: it._min == null ? null : +it._min.toFixed(1) });
  });
  return out;
}

// pixels at 1x and 2x: the inked bounding box of the image, against the geometry
async function pagePixels(batch) {
  const out = [];
  for (const it of batch) {
    const vb = /viewBox="([^"]+)"/.exec(it.picture)[1].trim().split(/\s+/).map(Number);
    const W = vb[2], H = vb[3], res = {};
    const img = new Image();
    // an SVG drawn as an image cannot use the page's fonts, so the Andika @font-face goes inside it (as on a card,
    // where the picture is inline and uses Andika); without it the text is measured in a fallback font
    const fcss = (document.getElementById('fcss') || {}).textContent || '';
    const svg = it.picture.replace(/ width="[\d.]+" height="[\d.]+"/, ' width="' + W + '" height="' + H + '"').replace(/(<svg[^>]*>)/, '$1<style>' + fcss + ' svg{font-family:Andika,sans-serif}</style>');
    img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
    try { await img.decode(); } catch (e) { out.push({ error: 'image did not decode' }); continue; }
    for (const k of [1, 2]) {
      const cv = document.createElement('canvas'); cv.width = Math.ceil(W * k); cv.height = Math.ceil(H * k);
      const cx = cv.getContext('2d'); cx.fillStyle = '#fff'; cx.fillRect(0, 0, cv.width, cv.height); cx.drawImage(img, 0, 0, cv.width, cv.height);
      const d = cx.getImageData(0, 0, cv.width, cv.height).data;
      let x0 = cv.width, y0 = cv.height, x1 = -1, y1 = -1, inked = 0;
      for (let y = 0; y < cv.height; y++) for (let x = 0; x < cv.width; x++) {
        const i = (y * cv.width + x) * 4;
        if (d[i] < 235 || d[i + 1] < 235 || d[i + 2] < 235) { inked++; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
      }
      res['fill' + k] = x1 < 0 ? 0 : +(((x1 - x0 + 1) * (y1 - y0 + 1)) / (cv.width * cv.height)).toFixed(3);
      res['ink' + k] = inked;
    }
    out.push(res);
  }
  return out;
}

function pictureKind(it, label) {
  const sh = it.show || (it.meta && it.meta.show);
  if (it.type === 'count') return sh === 'frame' ? 'ten frame (objects)' : sh === 'scatter' ? 'scatter (objects)' : 'rows (objects)';
  return { 'base ten blocks': 'blocks', 'place value counters': 'place value counters', 'two pictures': 'side by side', 'number line': 'number line',
    'place value chart with hops': 'hops chart', 'place value chart': 'place value chart', 'number track': 'track' }[label] ||
    (/^number line from /.test(label) ? 'estimate number line' : label) || '(none)';
}

async function fontCss() {
  const f = (w) => fs.readFileSync(path.join(ROOT, 'lessons/_kit/fonts/andika-latin-' + w + '-normal.woff')).toString('base64');
  return `@font-face{font-family:Andika;font-weight:400;src:url(data:font/woff;base64,${f(400)}) format('woff')}` +
    `@font-face{font-family:Andika;font-weight:700;src:url(data:font/woff;base64,${f(700)}) format('woff')}`;
}

async function main() {
  const t0 = Date.now();
  const { items, errors } = collect();
  items.forEach((it) => {
    if (it.type === 'count' && it.obj) {
      it.noun = Regen.objNoun(it.obj, 2);
      const src = (NEW[it.obj] && OLD_KINDS.indexOf(it.obj) < 0 ? NEW : OBJ)[it.obj];
      // each drawn object is the checked drawing (the body in objects.js / objects_new.js)
      if (src && src.body) it.bodyOk = it.picture.split(src.body).length - 1 === it.meta.n;
    }
  });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 }, deviceScaleFactor: 1 });
  await page.setContent(`<html><head><style id="fcss">${await fontCss()}</style><style>body{margin:0;font-family:Andika}</style></head><body><div id="host"></div>` +
    '<div style="font-family:Andika;font-weight:700">0123456789</div><div style="font-family:Andika">0123456789</div></body></html>');
  await page.evaluate(() => document.fonts.ready);
  const B = 200;
  for (let i = 0; i < items.length; i += B) {
    const batch = items.slice(i, i + B);
    const slim = batch.map((it) => ({ picture: it.picture, meta: it.meta, answer: it.answer, answerParts: it.answerParts, type: it.type, prompt: it.prompt, noun: it.noun, bodyOk: it.bodyOk, params: it.params, choices: it.choices }));
    const res = await page.evaluate(pageCheck, slim);
    const px = await page.evaluate(pagePixels, slim.map((s) => ({ picture: s.picture })));
    res.forEach((r, j) => {
      const it = batch[j]; Object.assign(it, r); it.px = px[j];
      it.kind = pictureKind(it, r.label);
      if (px[j].error) it.probs.push({ kind: 'render', detail: px[j].error });
      else {
        if (Math.abs(px[j].fill1 - r.fill) > 0.05 || Math.abs(px[j].fill2 - r.fill) > 0.05) it.probs.push({ kind: 'render', detail: 'inked area at 1x ' + Math.round(px[j].fill1 * 100) + '%, at 2x ' + Math.round(px[j].fill2 * 100) + '%, geometry ' + Math.round(r.fill * 100) + '%' });
        if (!px[j].ink1 || !px[j].ink2) it.probs.push({ kind: 'render', detail: 'blank at 1x or 2x' });
      }
    });
    if (!QUIET) process.stderr.write('\rchecked ' + Math.min(items.length, i + B) + ' of ' + items.length);
  }
  if (!QUIET) process.stderr.write('\n');

  // ---------------------------------------------------------------- summary
  const KINDS = ['right', 'count', 'overlap', 'cut', 'fill', 'render'];
  const table = {};
  items.forEach((it) => {
    const g = it.group === 'object' ? (it.isNew ? 'new objects' : 'objects') : 'types';
    const key = g + '|' + (it.group === 'object' ? it.kind : it.type + ' / ' + it.kind);
    const row = table[key] || (table[key] = { group: g, name: key.split('|')[1], pictures: 0, failed: 0, minPx: Infinity, fillMin: 1, by: {} });
    row.pictures++;
    if (it.probs.length) row.failed++;
    if (it.min != null) row.minPx = Math.min(row.minPx, it.min);
    row.fillMin = Math.min(row.fillMin, it.fill);
    const seenK = new Set(it.probs.map((p) => p.kind));
    seenK.forEach((k) => { row.by[k] = (row.by[k] || 0) + 1; });
  });
  // per object kind (which objects fail where)
  const perObj = {};
  items.filter((it) => it.group === 'object').forEach((it) => {
    const r = perObj[it.obj] || (perObj[it.obj] = { obj: it.obj, isNew: it.isNew, pictures: 0, by: {}, ex: {}, minPx: Infinity });
    r.pictures++;
    if (it.min != null) r.minPx = Math.min(r.minPx, it.min);
    it.probs.forEach((p) => { r.by[p.kind] = (r.by[p.kind] || 0) + 1; if (!r.ex[p.kind]) r.ex[p.kind] = it.kind + ', ' + it.n + ': ' + p.detail; });
  });
  const result = { seeds: SEEDS, pictures: items.length, seconds: Math.round((Date.now() - t0) / 1000), errors,
    table: Object.values(table).map((r) => Object.assign(r, { minPx: r.minPx === Infinity ? null : +r.minPx.toFixed(1) })),
    perObject: Object.values(perObj).map((r) => Object.assign(r, { minPx: r.minPx === Infinity ? null : +r.minPx.toFixed(1) })),
    problems: items.filter((it) => it.probs.length).map((it) => ({ group: it.group, type: it.type, kind: it.kind, obj: it.obj, isNew: it.isNew, n: it.n, show: it.show,
      grade: it.grade, tier: it.tier, seed: it.seed, params: it.params, prompt: it.prompt, answer: it.answer, fill: it.fill, px: it.px, probs: it.probs })) };
  if (opt('--json')) fs.writeFileSync(opt('--json'), JSON.stringify(result, null, 1));
  if (opt('--md')) fs.writeFileSync(opt('--md'), markdown(result, KINDS));
  console.log(`drawing audit: ${items.length} pictures (${SEEDS} seeds), ${result.problems.length} with problems, ${errors.length} generate errors, ${result.seconds} s`);
  result.table.forEach((r) => console.log(`  ${r.group.padEnd(12)} ${r.name.padEnd(42)} ${String(r.pictures).padStart(5)} pictures, ${String(r.failed).padStart(4)} with problems  ` +
    KINDS.filter((k) => r.by[k]).map((k) => k + ' ' + r.by[k]).join(', ')));
  if (opt('--sheet')) await sheet(page, items, opt('--sheet'));
  await browser.close();
}

function markdown(R, KINDS) {
  const L = [];
  const head = '| Group | Picture | Pictures | With problems | ' + KINDS.join(' | ') + ' | Smallest object (px at 1x) | Lowest fill |';
  L.push(head, '|' + '---|'.repeat(5 + KINDS.length + 1));
  R.table.forEach((r) => L.push(`| ${r.group} | ${r.name} | ${r.pictures} | ${r.failed} | ` + KINDS.map((k) => r.by[k] || 0).join(' | ') + ` | ${r.minPx == null ? '' : r.minPx} | ${Math.round(r.fillMin * 100)}% |`));
  L.push('', '### Per object', '', '| Object | New | Pictures | ' + KINDS.join(' | ') + ' | Smallest (px at 1x) | First example of each problem |', '|' + '---|'.repeat(4 + KINDS.length + 1));
  R.perObject.sort((a, b) => (b.isNew - a.isNew) || a.obj.localeCompare(b.obj)).forEach((r) => L.push(`| ${r.obj} | ${r.isNew ? 'yes' : ''} | ${r.pictures} | ` + KINDS.map((k) => r.by[k] || 0).join(' | ') +
    ` | ${r.minPx} | ${Object.keys(r.ex).map((k) => k + ': ' + r.ex[k]).join('; ').replace(/\|/g, '/')} |`));
  L.push('', '### Problem types: first examples of each problem', '');
  const ex = {};
  R.problems.filter((p) => p.group === 'type').forEach((p) => p.probs.forEach((q) => {
    const k = p.type + ' / ' + p.kind + ' / ' + q.kind;
    (ex[k] = ex[k] || []).push(`${p.grade} tier ${p.tier} seed ${p.seed}${p.params && Object.keys(p.params).length ? ' ' + JSON.stringify(p.params) : ''}: "${p.prompt}" (answer ${p.answer}): ${q.detail}`);
  }));
  Object.keys(ex).sort().forEach((k) => { L.push(`- **${k}** (${ex[k].length}):`); ex[k].slice(0, 3).forEach((e) => L.push('  - ' + e)); });
  if (R.errors.length) { L.push('', '### Generate errors', ''); R.errors.slice(0, 20).forEach((e) => L.push(`- ${e.type} ${e.grade} tier ${e.tier} seed ${e.seed} ${JSON.stringify(e.params)}: ${e.error}`)); }
  return L.join('\n') + '\n';
}

// the contact sheet: every object (new ones marked), then every picture type with up to 3 examples (the ones
// with problems first), at 1x, with the problems written under each
async function sheet(page, items, dest) {
  const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const kinds = OLD_KINDS.concat(BUILTIN).concat(Object.keys(NEW).filter((k) => OLD_KINDS.indexOf(k) < 0));
  let objs = '';
  kinds.forEach((k) => {
    const isNew = !!NEW[k] && OLD_KINDS.indexOf(k) < 0;
    const one = Regen.drawObj(k, 45, 45, 90, 1);
    objs += `<div style="display:inline-block;width:112px;margin:4px;text-align:center;background:#fff;border:2px solid ${isNew ? '#c9a227' : '#bbb'};border-radius:8px;font-size:13px">` +
      `<svg width="90" height="90" viewBox="0 0 90 90">${one}</svg><br><b>${esc(k)}</b>${isNew ? ' (new)' : BUILTIN.indexOf(k) >= 0 ? ' (engine shape)' : ''}</div>`;
  });
  const byKind = {};
  items.filter((it) => it.group === 'type' || it.n === 7 || it.n === 20 || it.n === 37).forEach((it) => {
    const key = it.group === 'object' ? 'count: ' + it.kind : it.type + ': ' + it.kind;
    (byKind[key] = byKind[key] || []).push(it);
  });
  let pics = '';
  Object.keys(byKind).sort().forEach((key) => {
    const list = byKind[key], bad = list.filter((x) => x.probs.length), good = list.filter((x) => !x.probs.length);
    const pick = bad.slice(0, 2).concat(good.slice(0, 1)).concat(bad.slice(2)).slice(0, 3);
    pics += `<div style="margin:8px 10px;padding:8px;background:#fff;border:2px solid #999;border-radius:10px"><div style="font-size:18px;font-weight:700">${esc(key)} ` +
      `<span style="font-size:13px;font-weight:400">(${list.length} checked, ${bad.length} with problems)</span></div>`;
    pick.forEach((it) => {
      const w = /width="([\d.]+)"/.exec(it.picture)[1], scale = Math.min(1, 560 / w);
      const p = scale < 1 ? it.picture.replace(/width="([\d.]+)" height="([\d.]+)"/, (m, a, b) => `width="${(a * scale).toFixed(0)}" height="${(b * scale).toFixed(0)}"`) : it.picture;
      const cap = it.group === 'object' ? `${it.obj}, ${it.n}` : `${it.grade} tier ${it.tier} seed ${it.seed}: ${it.prompt} (${it.answer})`;
      pics += `<div style="display:inline-block;vertical-align:top;margin:6px;max-width:580px;font-size:12px"><div style="border:1px dashed #bbb;display:inline-block">${p}</div>` +
        `<div>${esc(cap)}${scale < 1 ? ' [shown at ' + Math.round(scale * 100) + '%]' : ''}</div>` +
        it.probs.slice(0, 3).map((q) => `<div style="color:#b00020">${esc(q.kind + ': ' + q.detail)}</div>`).join('') + '</div>';
    });
    pics += '</div>';
  });
  const html = `<html><head><style>${await fontCss()}</style></head><body style="margin:0;background:#f4f4f4;font-family:Andika,sans-serif"><div style="padding:10px 14px;font-size:24px;font-weight:700">Drawing audit: every object and every picture type the engine draws</div>` +
    `<div style="padding:0 14px;font-size:15px">Objects (gold border = new, not yet in use). Then each picture type at 1x: up to 3 examples, problems first, in red under each.</div>` +
    `<div style="padding:6px 8px">${objs}</div>${pics}</body></html>`;
  await page.setViewportSize({ width: 1840, height: 800 });
  await page.setContent(html);
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: dest, fullPage: true });
}

// --selftest: known-bad pictures, each must be caught (so a clean report means something)
async function selftest() {
  const ok = Regen.build('count', { grade: 'K' }, { n: 5, obj: 'apple', show: 'frame', layout: 1 });
  const g = (x, y) => Regen.drawObj('apple', x, y, 40);
  const wrap = (w, h, body) => Regen.kit.svgWrap(w, h, body, 'objects');
  const cases = [
    { want: null, it: { type: 'count', picture: ok.picture, meta: ok.meta, answer: ok.answer, prompt: ok.prompt, noun: 'apples' } },
    { want: 'count', it: { type: 'count', picture: ok.picture, meta: Object.assign({}, ok.meta, { n: 6 }), answer: '6', prompt: ok.prompt, noun: 'apples' } },
    { want: 'right', it: { type: 'count', picture: ok.picture, meta: Object.assign({}, ok.meta, { obj: 'pear' }), answer: ok.answer, prompt: ok.prompt, noun: 'apples' } },
    { want: 'overlap', it: { type: 'count', picture: wrap(80, 44, g(20, 22) + g(40, 22)), meta: { n: 2, obj: 'apple' }, answer: '2', prompt: 'How many apples?' } },
    { want: 'cut', it: { type: 'count', picture: wrap(80, 44, g(20, 22) + g(75, 22)), meta: { n: 2, obj: 'apple' }, answer: '2', prompt: 'How many apples?' } },
    { want: 'fill', it: { type: 'count', picture: wrap(300, 300, g(20, 22) + g(64, 22)), meta: { n: 2, obj: 'apple' }, answer: '2', prompt: 'How many apples?' } },
    { want: 'overlap', it: { type: 'numberline', picture: Regen.kit.numberLine(0, 1000000, 10, [0, 1, 2], 5), meta: {}, answer: '5,000,000' } },
    { want: 'count', it: { type: 'numberline', picture: Regen.kit.numberLine(0, 1, 10, [0, 10], 3), meta: {}, answer: '4' } }
  ];
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1000, height: 800 } });
  await page.setContent(`<html><head><style>${await fontCss()}</style></head><body><div id="host"></div></body></html>`);
  const res = await page.evaluate(pageCheck, cases.map((c) => c.it));
  await browser.close();
  let bad = 0;
  res.forEach((r, i) => {
    const kinds = r.probs.map((p) => p.kind), want = cases[i].want;
    const pass = want ? kinds.indexOf(want) >= 0 : kinds.length === 0;
    if (!pass) bad++;
    console.log((pass ? 'ok   ' : 'FAIL ') + 'case ' + i + ': want ' + (want || 'no problem') + ', got ' + (kinds.join(', ') || 'none'));
  });
  if (bad) process.exit(1);
}

if (require.main === module) (argv.includes('--selftest') ? selftest() : main()).catch((e) => { console.error(e); process.exit(1); });
module.exports = { pageCheck, pagePixels, collect };
