// prototype of the bigger sheets. Runs in the page, on top of the real nfprint.js kit
window.PROTO = (() => {
  const NP = AwsajNFPrint, K = NP.K, BODY = 226;
  // digit space (mm): today's 6.3 x 9.6 times the grade's factor, both ways
  const F = { PK: 1.87, K: 1.73, G1: 1.58, G2: 1.58, G3: 1.58, G4: 1.41, G5: 1 };
  const T = { PK: 26, K: 24, G1: 20, G2: 20, G3: 19, G4: 16, G5: 13.5 };   // prompt pt
  const MAX = { PK: 8, K: 12, G1: 24, G2: 24, G3: 24, G4: 27, G5: 30 };
  const css = g => { const f = F[g], w = 6.3 * f, h = 9.6 * f, d = Math.min(15 * f, 15 + 13 * (f - 1)); return `
.g.nb .db{border-width:2.4px;border-radius:2mm}.g.nb .db i,.g.nb .stk2 .db i{width:${w}mm;height:${h}mm;font:700 ${d}pt/${h - .4}mm Andika}
.g.nb .cmp{width:${h * .8}mm;height:${h * .8}mm;font:700 ${d}pt/${h * .8 - 1}mm Andika}
.g.nb .h{font-size:${T[g]}pt;padding:3mm 1mm 0 ${g === 'G5' ? 7 : 9}mm;line-height:1.2}
.g.nb .h.two{padding:4mm 1mm 0;display:flex;flex-direction:column;align-items:center;gap:2mm}
.g.nb .h.al{display:flex;align-items:center;gap:2mm}.g.nb .h.al span:first-child{text-align:right}.g.nb .h.al>span:last-child{text-align:left}.g.nb .h.al .db{margin:0}
.g.nb .n{width:8.4mm;height:8.4mm;font-size:12pt;line-height:8.4mm}
.g.nb .pic{padding-top:2mm;gap:3mm}.g.nb .pic .h{padding:0}
.g.nb .tf{grid-template-columns:repeat(5,${g === 'PK' ? 11 : 10}mm)}.g.nb .tf i{width:${g === 'PK' ? 11 : 10}mm;height:${g === 'PK' ? 11 : 10}mm}
.g.nb .dice{grid-template-columns:repeat(3,6.4mm);gap:1.6mm;padding:2.4mm}.g.nb .dice i{width:6.4mm;height:6.4mm}
.g.nb .pic .svg svg{height:24mm;max-width:62mm}
.g.nb .db.t i{width:auto}
.st{display:grid;grid-template-columns:9mm repeat(var(--k),${w}mm);justify-items:center;align-items:center;font-size:${T[g] + 2}pt;line-height:1;margin-top:2mm}
.st b{font-weight:400;padding:.7mm 0}.st .op{font-weight:700}.st .rule{grid-column:1/-1;width:100%;border-top:2.6px solid var(--ink);margin:.6mm 0 1.6mm}
.st .an{grid-column:2/-1;justify-self:end}
.wk{position:absolute;left:3mm;right:3mm;bottom:3mm;background-image:linear-gradient(#cfdcee 1px,transparent 1px),linear-gradient(90deg,#cfdcee 1px,transparent 1px);background-size:${Math.min(w, 11)}mm ${Math.min(w, 11)}mm;border:1px solid #cfdcee}
`; };
  const pt = .3528, CH = { ' ': .33, ',': .31, '.': .31 };
  const tw = (s, p) => [...s].reduce((t, c) => t + (CH[c] || (/[A-Z]/.test(c) ? .63 : .578)), 0) * p * pt;
  const digits = f => K.isCmp(f) ? 0 : String(f.a).replace(/,/g, '').length;
  const boxW = (f, g) => K.isCmp(f) ? 9.6 * F[g] * .8 + 2 : /^[\d,]+$/.test(f.a) ? digits(f) * 6.3 * F[g] + 3 : Math.max(14, String(f.a).length * 3.6 * Math.max(1, F[g] * .7) + 6);
  const lineW = (f, g) => tw(K.promptOf(f).replace('□', ''), T[g]) + boxW(f, g) + (g === 'G5' ? 9 : 12);
  const isPic = f => f.d || f.p || f.g;
  function two(f, key) {   // the problem on its own line, the box under it
    const p = K.promptOf(f), i = p.indexOf('□'), b = K.isCmp(f) ? K.cmp(f.a, key) : K.box(f.a, key);
    return p.trim().endsWith('□') ? `<div class="h two"><span>${K.esc(p.replace('□', '').trim())}</span>${b}</div>` : null;
  }
  // the layout with the most problems up to the grade's limit where the facts fit: on one line, or the box under the words
  function plan(fs, g) {
    const pics = fs.filter(isPic).length > fs.length / 2, h = 9.6 * F[g], ok = (w, cw) => fs.filter(f => w(f) <= cw).length >= fs.length * .95;
    if (pics) { const rows = Math.min(Math.floor(BODY / (h + 36)), Math.ceil(MAX[g] / 2)); return { cols: 2, rows, n: 2 * rows, cw: 93, stk: false, pics }; }
    let best = null;
    for (const cols of (g === 'G5' ? [2, 3, 4] : [2, 3])) for (const stk of [false, true]) {
      if (g === 'G5' && stk) continue;
      const cw = 186 / cols, w = stk ? f => Math.max(tw(K.promptOf(f).replace('□', ''), T[g]) + 20, boxW(f, g) + 6) : f => lineW(f, g);
      if (!ok(w, cw) && !(cols === 2 && (stk || g === 'G5'))) continue;
      const rows = Math.min(Math.floor(BODY / (h + (stk ? (F[g] > 2 ? 15 : 14) : 9))), Math.ceil(MAX[g] / cols)), n = Math.min(MAX[g], rows * cols);
      if (!best || n > best.n) best = { cols, rows, n, cw, stk };
    }
    return best;
  }
  function pick(pools, n, seed) { const r = K.rng(seed); let L = K.draw(pools, n, r, []); return pools.length > 1 ? K.parted(K.shuffle(L, r)) : L; }
  function page(o, body, key) { return K.sheet(Object.assign({ pg: 1, time: '', tags: [], foot: o.title, code: 'NF-3166' }, o), body, key); }
  function line(f, key, W) {
    const p = K.promptOf(f).trim(); if (!p.endsWith('□') || K.isCmp(f)) return K.inner(f, key);
    return `<div class="h al"><span style="width:${W.p.toFixed(1)}mm">${K.esc(p.replace('□', '').trim())}</span><span style="width:${W.b.toFixed(1)}mm">${K.box(f.a, key)}</span></div>`;
  }
  function practice(picks, g, o, key) {
    const all = picks.flatMap(p => p.facts), P = plan(all, g), n = Math.min(o.n || P.n, P.n), L = pick(picks.map(p => p.facts), n, o.seed || 7), rows = Math.ceil(L.length / P.cols), W = { p: Math.max(...L.map(f => tw(K.promptOf(f).replace('□', '').trim(), T[g]))) + 1, b: Math.max(...L.map(f => boxW(f, g))) + 1 };
    const cells = L.map((f, i) => K.cell(i + 1, isPic(f) ? K.inner(f, key) : (P.stk || lineW(f, g) > P.cw) && two(f, key) || line(f, key, W)));
    return page(Object.assign({ total: L.length, instr: 'Write one digit in each box.' }, o), K.grid(P.cols, cells, BODY / rows, 'nb', true), key);
  }
  function stacked(picks, g, o, key) {
    const V = picks.flatMap(p => p.facts).filter(K.isVert), cols = o.cols || 3, rows = o.rows || 4, L = pick([V], cols * rows, o.seed || 5);
    const one = (f, i) => { const m = K.VERT.exec(f.t), k = Math.max(m[1].replace(/,/g, '').length, m[3].replace(/,/g, '').length, f.a.replace(/,/g, '').length), r = s => { const d = s.replace(/,/g, '').split(''); return Array(k - d.length).fill('<b></b>').concat(d.map(x => `<b>${x}</b>`)).join(''); };
      return K.cell(i + 1, `<div class="st" style="--k:${k}"><b></b>${r(m[1])}<b class="op">${m[2]}</b>${r(m[3])}<span class="rule"></span><span class="an">${K.box(f.a, key)}</span></div>`); };
    return page(Object.assign({ total: L.length, instr: 'Look at the sign. Write one digit in each box.' }, o), K.grid(cols, L.map(one), BODY / rows, 'nb', true), key);
  }
  function work(picks, g, o, key) {   // room to work: the problem, its box, and squares
    const L = pick(picks.map(p => p.facts), o.n || 6, o.seed || 3), rows = L.length / 2;
    return page(Object.assign({ total: L.length, instr: 'Show your work in the squares. Write one digit in each box.' }, o), K.grid(2, L.map((f, i) => K.cell(i + 1, `<div style="align-self:flex-start;padding-top:2mm">${K.inner(f, key)}</div><div class="wk" style="top:${9.6 * F[g] + 10}mm"></div>`)), BODY / rows, 'nb', true), key);
  }
  function half(picks, g, o, key) {
    const L = pick(picks.map(p => p.facts), o.n || 4, o.seed || 11), W = { p: Math.max(...L.map(f => tw(K.promptOf(f).replace('□', '').trim(), T[g]))) + 1, b: Math.max(...L.map(f => boxW(f, g))) + 1 };
    const h = `<div class="hf"><div class="top"><div class="nd">Name: <i class="ln" style="width:62mm"></i> <span class="dt">Date:</span> <i class="ln" style="width:28mm"></i></div></div><div class="head"><div><h1>${o.title}</h1></div></div><div class="instr">Write one digit in each box.</div>${K.grid(2, L.map((f, i) => K.cell(i + 1, line(f, key, W))), 42, 'nb', false)}</div>`;
    return `<section class="sheet" style="padding-top:6mm">${h}<div style="border-top:1.6px dashed #55606C;margin:5mm 0 3mm"></div>${h}</section>`;
  }
  return { css, half, plan, practice, stacked, work, F, lineW, boxW };
})();
