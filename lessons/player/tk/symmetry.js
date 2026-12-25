/* Kit tool: symmetry (fold a shape on a line; complete the half on a grid). It was a "coming soon" chip that opened 2D shapes
   with its symmetry overlay (player.js SWAP); this file is the real tool. Tools audit 18 Dec (Tim approved the mockup "Build it
   as shown": mockups/symmetry_mock.html #A1 #A-#G, 36-symmetry-rebuild-before-after.png). The drawings and the shape geometry
   are in tk/symmetry_art.js. Set-ups:
     { k: 'symmetry', shape: 'hexagon', line: 'vertical' }        one shape and its dashed line (vertical, horizontal, diagonal,
                                                                   diagonal2, slant: a right triangle's right angle to the long side)
     { k: 'symmetry', shapes: ['kite', 'square', 'arrow'] }       a row of shapes A, B, C ... (circle the ones with a line ...)
     { k: 'symmetry', grid: { cols: 8, rows: 6 }, line: 'v', at: 4, cells: [[1, 1], [2, 1]] }   complete the half: the given
                                                                   squares (column, row from 0, top left), the mirror line on
                                                                   grid line `at` (v: from the left, h: from the top; d: the
                                                                   diagonal from the top left corner, d2: from the top right)
   Most set-ups say line 'vertical' whatever the problem asks, so the plan comes from the problem (P = probInfo: its words and
   its answer, readProb):
     yn     A1 A B  is the dashed line a line of symmetry? FOLD: the half lifts over the line (its paler back shows) and lands.
                    A match: the half turns green, a tick, "match", Yes. No match: where it sticks out solid orange with a cross,
                    the gap orange stripes with a cross, No. (Talal: "Explain why it is wrong": the parts do not match.)
     count  C D     how many lines? The lines come one by one with numbered dots, small trial folds under the shape
                    (up-down ✓, side to side ✓, corner to corner ✗). A circle: 4 bold lines and faint ones, "5, 6, 7 … and more!".
     draw           draw the line of symmetry: the fold that matches, drawn green.
     sort           a row of shapes: the ones with a line (or more than 1 line), or a line drawn on each.
     grid   E       complete the half: the given half orange, copied green square by square, counted from the line ("3 from
                    the line", "3 on the other side"); vertical, horizontal and diagonal mirror lines.
   A plan is offered only when it lands on the problem's own answer (Yes / No, the number of lines, the letters, the squares).
   Otherwise no Show me (Try it is free). Show me (def.demo, the shared frame): 2 to 4 steps; the fold moves with Web Animations,
   new lines draw themselves, squares pop in one by one; nothing moves with reduced motion. The last step has a Why line and a
   plain Class echo (TK.EQ.end). Answers blue, parts orange and green.
   Try it (mockups F, G), 1 to 3 steps on a step card in the picture: tap the line (the lines to try glow; a tried one that does
   not match turns orange, "Fold in your head. Do the 2 sides meet?"), tap the shapes, tap squares to fill the other half (a
   wrong tap: a dashed orange "?" square and a hint counted from the line); then pick Yes / No or how many under the picture.
   No plan: tap the lines to fold the shape, or copy the half on the grid. Behind the gear: Clear. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, A = window.AwsajSymArt; if (!TK || !W1 || !A) return;
  const { NS, HELPBTN, elC, size, esc, clamp } = TK.util;
  const { C, COL, f2, RR, TX, wOf, arrow, readout, chip, hand, tick, cross, numDot, P: PTH, bbox } = A;
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  if (!document.getElementById('tk-css-symmetry')) {
    const st = document.createElement('style'); st.id = 'tk-css-symmetry';
    st.textContent = `.wyt .sy-mat { fill: var(--paper, #F6F3EC); stroke: var(--line, #E5DED1); stroke-width: 2; }
.wyt .sy-t { pointer-events: none; font-family: Lexend, Andika, var(--ui, sans-serif); }
.wyt [data-sy-pop] { transform-box: fill-box; transform-origin: center; }
.wyt [data-ln], .wyt [data-sh], .wyt [data-cell], .wyt [data-fold] { cursor: pointer; }
.wyt .sy-card { fill: #EEF4FF; } .wyt .sy-cardbar { fill: ${C.bl}; }
.wyt[data-tool="symmetry"] [data-ck="pick"] .wy-seg button { font-size: calc(24px * var(--z)); font-weight: 800; min-width: 96px; justify-content: center; color: var(--ink); }
.wyt[data-tool="symmetry"] [data-ck="pick"] .wy-seg button[aria-pressed="true"] { color: ${C.bl}; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="symmetry"] .wy-mrow { flex-wrap: wrap; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="symmetry"] .wy-eqn { flex-basis: auto; min-width: 0; }
.wyt[data-tool="symmetry"] .sy-eq { display: inline-flex; flex-wrap: wrap; justify-content: center; max-width: 100%; align-items: center; gap: 4px 8px; font-size: calc(var(--k, 1) * 1em); }
.wyt.narrow[data-tool="symmetry"] .sy-eq { font-size: calc(var(--kn, 1) * 1em); }
`;
    document.head.appendChild(st);
  }

  /* ---------------- reading the problem */
  const norm = t => String(t || '').replace(/[’‘`]/g, "'").replace(/[“”]/g, '"').replace(/\s+/g, ' ').trim();
  // the answer as written (the cell's .answer)
  function answerText(P) {
    if (P && typeof P.answer === 'string') return norm(P.answer).replace(/^Answer:\s*/i, '');
    try { const el = TK.probEl && TK.probEl(); if (!el || !P || norm(TK.textOf(el)) !== norm(P.text)) return ''; const a = el.querySelector('.answer'); return a ? norm(a.textContent).replace(/^Answer:\s*/i, '') : ''; } catch (e) { return ''; }
  }
  const NUMW = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, zero: 0, no: 0 };
  // the letters an answer names ("B, C and E (rectangle, house, hexagon)" -> B C E), before any bracket or colon list
  const lettersOf = t => { const h = String(t).split(/[(:]/)[0]; return [...new Set((h.match(/\b[A-F]\b/g) || []))].sort(); };
  // the Yes / No (or True / False) an answer starts with: true, false or null
  const ynOf = t => { const m = String(t).match(/^\s*(yes|no|true|false)\b/i); return m ? /^(yes|true)$/i.test(m[1]) : null; };
  const SYMQ = /symmetr|fold|halves match|both halves|mirror|reflect/i;
  function readProb(s, P) {
    const raw = norm(P && P.text), at = answerText(P), t = raw.replace(/★/g, ' ');
    if (s.grid) return readGrid(s, t, at);
    if (!SYMQ.test(t)) return null;
    if (s.shapes && s.shapes.length >= 2) return readSort(s, t, at);
    if (!s.sh) return null;
    const box = { cx: 220, cy: 200, w: 300, h: 260 }, S = A.shape(s.sh, box); if (!S) return null;
    const cs = A.cands(S), nSym = S.circ ? Infinity : cs.filter(l => l.sym).length;
    // a Yes / No question about the drawn line, or a claim that it is one (Talal: "Explain why Talal is wrong")
    const wrong = /\bexplain why\b[^.]*\bwrong\b/i.test(t) && /\bline of symmetry\b/i.test(t);
    const ynQ = /\bis (?:it|this|the (?:dashed |red )?line|that) (?:a )?line of symmetry\?|\bdo (?:both |the )?(?:two |2 )?halves match\b|\bdoes (?:this|the) [a-z ]+ have a (vertical|horizontal) line of symmetry\b/i.test(t);
    if (ynQ || wrong) {
      // the line: the set-up's; an answer that says the line is a diagonal (the set-ups all say vertical)
      let spec = s.line;
      const hv = t.match(/\bhave a (vertical|horizontal) line of symmetry\b/i); if (hv) spec = hv[1];
      if (/\bdiagonal\b/i.test(at) && /^v/i.test(spec || 'v')) spec = 'diagonal';
      const L = A.lineOf(S, spec); if (!L) return null;
      const match = A.isSym(S, L.A, L.B);
      // the answer agrees: Yes / No (or the answer on the answers slide, "...? Yes"); "Explain why it is wrong": not a match
      let said = ynOf(at);
      if (said == null) { const t2 = raw.replace(/Circle Yes or No\.?\s*Yes\s*No/i, ' '), m = t2.match(/\?[^?]*?\b(Yes|No)\s*$/); if (m) said = /yes/i.test(m[1]); }
      if (wrong) { if (match) return null; if (at && !/\bmatch|\bno\b|same|fold/i.test(at)) return null; }
      else if (said != null && said !== match) return null;
      return { kind: 'yn', sh: S.name, spec, match, wrong, word: wrong && /\bmatch\b/i.test(at) ? 'match' : null, t };
    }
    // how many lines (draw them all)
    if (/\bhow many lines\b|\bdraw all the lines\b|\bwrite how many\b|\bnumber of lines\b|\bhas (?:_+ )?lines of symmetry\b/i.test(t)) {
      if (S.circ) {
        const w = (at.match(/\b(infinitely many|infinite(?:ly)?|so many|lots|endless|any number|more than you can count|too many to count)\b/i) || [])[1];
        if (at && !w) return null;
        if (S.circ[2] !== S.circ[3]) return null;
        return { kind: 'count', sh: S.name, n: Infinity, word: w ? w.toLowerCase() : 'so many', t };
      }
      // the answer's number: "6", "2 (1 vertical, 1 horizontal)", a choice "d) 5"
      const ch = at.match(/^\s*\(?([a-d])\)\s*(\d+)/i), an = ch ? +ch[2] : (at.match(/\d+/) ? +at.match(/\d+/)[0] : (NUMW[(at.match(/^\s*(\w+)/) || [])[1]] ?? null));
      if (at && an == null) return null;
      if (an != null && an !== nSym) return null;
      if (nSym > 8) return null;
      return { kind: 'count', sh: S.name, n: nSym, choice: ch ? ch[1].toLowerCase() : null, t };
    }
    // draw the line of symmetry (one shape)
    const dm = t.match(/\bdraw (?:the|a) (vertical |horizontal )?line of symmetry\b/i);
    if (dm && !/\beach\b/i.test(t)) {
      const want = dm[1] ? dm[1].trim()[0] : null, sym = cs.filter(l => l.sym && (!want || l.kind === want));
      if (!sym.length) return null;
      const L = sym.find(l => l.kind === 'v') || sym[0];
      if (/\bvertical\b/i.test(at) && L.kind !== 'v') return null;
      if (/\bhorizontal\b/i.test(at) && !/\bvertical\b/i.test(at) && L.kind !== 'h') return null;
      const an = at.match(/^\s*(\d+)\b/); if (an && +an[1] !== nSym && !/\bany\b/i.test(at)) return null;
      return { kind: 'draw', sh: S.name, li: cs.indexOf(L), n: nSym, t };
    }
    return null;
  }
  // a row of shapes: which have a line of symmetry (a vertical one), more than 1 line, or a line drawn on each
  function readSort(s, t, at) {
    const box = { cx: 0, cy: 0, w: 100, h: 100 }, Ss = s.shapes.map(n => A.shape(n, box)); if (Ss.some(x => !x)) return null;
    const info = Ss.map(S => { const cs = A.cands(S); return { n: S.circ ? Infinity : cs.filter(l => l.sym).length, v: cs.some(l => l.sym && l.kind === 'v') || (!!S.circ) }; });
    const L = i => String.fromCharCode(65 + i);
    if (/\bdraw (?:a|the) (?:vertical )?line of symmetry on each\b/i.test(t)) {
      if (info.some(x => !x.n)) return null;
      const vert = /\bvertical\b/i.test(t);
      if (vert && info.some(x => !x.v)) return null;
      // the answer says "B: vertical": that shape's line is up-down
      const segs = {}; String(at).replace(/\b([A-F]):\s*([^.]*)/g, (m, k, v) => { segs[k] = v; return m; });
      for (const k of Object.keys(segs)) { const i = k.charCodeAt(0) - 65; if (!info[i]) return null; if (/^\s*vertical\b/i.test(segs[k]) && !info[i].v) return null; }
      return { kind: 'sort', mode: 'each', shapes: Ss.map(S => S.name), info, vert, t };
    }
    let mode = null, more = 0;
    const mm = t.match(/\bmore than (\d+|one|two) lines? of symmetry\b/i);
    if (mm) { mode = 'more'; more = /\d/.test(mm[1]) ? +mm[1] : NUMW[mm[1].toLowerCase()]; }
    else if (/\b(?:circle|color|colour|find|(?:tick|check(?: off)?)|which)\b[^.?]*\b(?:shapes?|ones?)\b[^.?]*\b(?:have|has|with) (?:a|at least one) (vertical )?line of symmetry\b/i.test(t)) mode = /\b(?:have|has|with) a vertical line\b/i.test(t) ? 'vert' : 'has';
    if (!mode) return null;
    const pick = info.map((x, i) => mode === 'more' ? x.n > more : mode === 'vert' ? x.v : x.n > 0).map((b, i) => b ? L(i) : null).filter(Boolean);
    if (!pick.length) return null;
    const said = lettersOf(at);
    if (at && said.join() !== pick.join()) return null;
    return { kind: 'sort', mode, more, shapes: Ss.map(S => S.name), info, pick, t };
  }
  // complete the half on a grid: the given squares, their partners across the line (all inside the grid), the answer agrees
  function gridGeo(s) {
    const g = s.grid, out = { ok: true, parts: [], given: s.cells };
    const key = (c, r) => c + ',' + r, gv = new Set(s.cells.map(x => key(x[0], x[1])));
    s.cells.forEach(([c, r]) => {
      let p, d;
      if (s.gl === 'v') { p = [2 * s.at - 1 - c, r]; d = c < s.at ? s.at - c : c - s.at + 1; }
      else if (s.gl === 'h') { p = [c, 2 * s.at - 1 - r]; d = r < s.at ? s.at - r : r - s.at + 1; }
      else if (s.gl === 'd') { p = [r, c]; d = Math.abs(c - r); }
      else { p = [g.cols - 1 - r, g.cols - 1 - c]; d = Math.abs(c + r - (g.cols - 1)); }
      if (d === 0) return;
      if (p[0] < 0 || p[1] < 0 || p[0] >= g.cols || p[1] >= g.rows) { out.ok = false; return; }
      if (gv.has(key(p[0], p[1]))) return;
      out.parts.push({ from: [c, r], to: p, d });
    });
    // no two the same
    const seen = new Set(); out.parts = out.parts.filter(x => { const k = key(...x.to); if (seen.has(k)) return false; seen.add(k); return true; });
    // which side the copy goes: right / left / below / above
    const g0 = s.cells[0] || [0, 0];
    out.side = s.gl === 'v' ? (g0[0] < s.at ? 'right' : 'left') : s.gl === 'h' ? (g0[1] < s.at ? 'below' : 'above') : 'across';
    // the distances, in up to 3 groups
    const ds = [...new Set(out.parts.map(x => x.d))].sort((a, b) => a - b);
    const nG = Math.min(3, ds.length), per = Math.ceil(ds.length / Math.max(1, nG));
    out.groups = []; for (let i = 0; i < ds.length; i += per) out.groups.push(ds.slice(i, i + per));
    out.grpOf = d => out.groups.findIndex(gr => gr.includes(d));
    return out;
  }
  function readGrid(s, t, at) {
    if (!/\bshade|\bcomplete|\bcopy|\bsymmetr|\bmirror|\breflect/i.test(t)) return null;
    if (!s.cells.length) return null;
    const G = gridGeo(s); if (!G.ok || !G.parts.length) return null;
    // the answer: the squares it lists "(4, 1), (6, 2)", "3 more squares", "4 squares wide (and 2 squares tall)", the side
    const all = s.cells.map(x => x.join(',')).concat(G.parts.map(x => x.to.join(',')));
    const co = [...at.matchAll(/\((\d+),\s*(\d+)\)/g)].map(m => m[1] + ',' + m[2]);
    if (co.length && (co.length !== G.parts.length || !co.every(k => G.parts.some(x => x.to.join(',') === k)))) return null;
    const more = at.match(/\b(\d+) more squares?\b/i); if (more && +more[1] !== G.parts.length) return null;
    const shd = at.match(/\b(\d+) squares? (?:shaded|copied)\b/i); if (shd && +shd[1] !== G.parts.length && +shd[1] !== all.length) return null;
    const cells = all.map(k => k.split(',').map(Number)), bb = { c0: Math.min(...cells.map(x => x[0])), c1: Math.max(...cells.map(x => x[0])), r0: Math.min(...cells.map(x => x[1])), r1: Math.max(...cells.map(x => x[1])) };
    const wide = at.match(/\b(\d+) squares? wide\b/i), tall = at.match(/\b(\d+) squares? tall\b/i);
    if (wide && +wide[1] !== bb.c1 - bb.c0 + 1) return null;
    if (tall && +tall[1] !== bb.r1 - bb.r0 + 1) return null;
    const sideW = (at.match(/\b(?:on the|to the) (right|left)\b|\b(below|above) the line\b/i) || []).slice(1).find(Boolean);
    if (sideW && G.side !== 'across' && sideW.toLowerCase() !== G.side) return null;
    // "vertices 1 and 2 squares right of the line": the copy reaches as far as the answer says
    const reach = at.match(/\b(\d+)(?: and (\d+))? squares? (?:right|left) of the line\b/i);
    if (reach && Math.max(+reach[1], +(reach[2] || 0)) !== Math.max(...G.parts.map(x => x.d))) return null;
    let name = (at.match(/\b(?:a|an) (rectangle|square|[TIL] shape|cross|arrow)\b(?! has)/i) || [])[1] || null;
    if (name && /^(rectangle|square)$/i.test(name)) {
      const n = (bb.c1 - bb.c0 + 1) * (bb.r1 - bb.r0 + 1), isSq = bb.c1 - bb.c0 === bb.r1 - bb.r0;
      if (n !== all.length || (/square/i.test(name) && !isSq)) return null;
    }
    return { kind: 'grid', G, name: name ? name.replace(/^([til]) shape$/i, (m, x) => x.toUpperCase() + ' shape') : null, add: G.parts.length, t };
  }

  /* ---------------- the pictures (440 wide, H high, centred) */
  const DW0 = 440;
  let W = DW0;
  const grp = (id, inner, o = {}) => inner ? `<g data-id="${id}"${o.pop ? ' data-sy-pop="1"' : ''}${o.seq != null ? ` data-seq="${o.seq}"` : ''} pointer-events="none">${inner}</g>` : '';
  // the area of one shape: above the bottom band (the readout) and, for count, above the trial folds
  // a wide room (W 620 or more): the trial folds stand in a column on the right, the shape keeps its full height on the left
  const sideMinis = () => W >= 620;
  // a low, wide room draws the picture smaller: its words are bigger there
  const bigT = () => W >= 620;
  function oneBox(V, H, bot) {
    const minis = Array.isArray(V.minis), side = minis && sideMinis(), top = 34, low = H - (bot || 0) - (minis && !side ? 252 : 118);
    const h = clamp(low - top, 120, side ? 280 : 330), w = Math.min(V.circle ? h : 330, side ? 250 : 330);
    const box = { cx: side ? 120 : 220, cy: top + (low - top) / 2 + (minis && !side ? 0 : 6), w, h };
    return V.spec && !minis ? fitFold(V, box, top, low) : box;
  }
  // a fold can carry the half past the shape (a rectangle's diagonal, a slanted line): the shape, the lifted half and the
  // folded half all fit, with room above and below for the "sticks out" and "gap" chips
  function fitFold(V, box, top, low) {
    let S, L; try { S = A.shape(V.sh, box); L = A.lineOf(S, V.spec); } catch (e) { return box; }
    if (!S || !L || S.circ) return box;
    const fg = foldGeo(S, L), U = bbox(S.pts.concat(...[-1, -0.42, 0, 0.5].map(fg.at)));
    const ah = low - top - 44, f = Math.min(1, 400 / (U.x1 - U.x0), ah / (U.y1 - U.y0));
    const ux = box.cx + ((U.x0 + U.x1) / 2 - box.cx) * f, uy = box.cy + ((U.y0 + U.y1) / 2 - box.cy) * f;
    return { cx: box.cx + 220 - ux, cy: box.cy + (top + 44 + ah / 2) - uy, w: box.w * f, h: box.h * f };
  }
  // the half that folds: right of an up-down line, below a side to side line, else the side to the lower right
  function foldGeo(S, L) {
    const m = A.middleOf(S), probe = [m[0] + 60, m[1] + 40], sd = A.side(probe, L.A, L.B) >= 0 ? 1 : -1;
    const base = A.clipSide(S.pts, L.A, L.B, -sd), flap = A.clipSide(S.pts, L.A, L.B, sd);
    const dx = L.B[0] - L.A[0], dy = L.B[1] - L.A[1], len = Math.hypot(dx, dy) || 1, up = dy > 0 ? [-dx / len, -dy / len] : [dx / len, dy / len];
    // a point part way: k 1 (flat), 0 (standing on the line), −1 (folded over); the lifted half rises a little (up the line)
    const at = k => flap.map(p => { const q = A.foldPt(p, L.A, L.B, k), d = Math.abs(A.side(p, L.A, L.B)) / len, lift = 0.12 * (1 - k * k) * d; return [q[0] + up[0] * lift, q[1] + up[1] * lift]; });
    return { base, flap, at, sd };
  }
  const halfWord = (L) => L.kind === 'v' ? 'right half' : L.kind === 'h' ? 'bottom half' : 'other half';
  // one shape: its line, the fold, the result, lines found, trial folds, the readout
  function drawOne(V, H, bot) {
    const box = oneBox(V, H, bot), S = A.shape(V.sh, box), col = COL[S.col] || COL.blue;
    const cs = A.cands(S), L = V.spec ? A.lineOf(S, V.spec) : null;
    let g = '', top = '';
    const fg = L ? foldGeo(S, L) : null;
    if (V.fold != null && fg) {
      // part way: the dashed spot where the half was, the half that stays, the lifted half (its paler back when over the line)
      g += A.ghost(fg.flap) + A.shapeArt(fg.base, col);
      const k = V.fold, fp = fg.at(k), back = k < 0;
      g += `<g data-id="flap" data-fold="1" pointer-events="none"><path class="sy-fl" d="${PTH(fp)}" fill="${back ? col.back : col.f}"/><path class="sy-fl-o" d="${PTH(fp)}" fill="none" ${A.SK(1, A.LW)}/></g>`;
    } else if (V.res && fg) {
      const fl = fg.at(-1), match = V.res === 'match';
      g += A.ghost(fg.flap) + grp('res', A.foldResult(fg.base, fl, { match }));
    } else g += A.shapeArt(S.pts, col, { circ: S.circ });
    // the lines found (green, numbered) and tried (orange, crossed); a circle: 4 bold lines and faint ones between
    if (V.circleLines) {
      const [cx, cy, r] = S.circ;
      let s = '';
      for (let i = 0; i < 4; i++) { const a = (i * 45 + 22.5) * Math.PI / 180, dx = Math.cos(a) * (r + 6), dy = Math.sin(a) * (r + 6); s += `<line x1="${f2(cx - dx)}" y1="${f2(cy - dy)}" x2="${f2(cx + dx)}" y2="${f2(cy + dy)}" stroke="#fff" stroke-width="5" stroke-dasharray="10 9" stroke-linecap="round" opacity=".9"/>`; }
      if (V.circleLines >= 5) g += grp('faint', s);
      [-90, -45, 0, 45].slice(0, Math.min(4, V.circleLines)).forEach((dg, i) => {
        const a = dg * Math.PI / 180, dx = Math.cos(a) * (r + 22), dy = Math.sin(a) * (r + 22);
        g += grp('cl' + i, A.solidLine([cx - dx, cy - dy], [cx + dx, cy + dy], C.gnd, 7) + numDot(cx + Math.cos(a) * (r + 38), cy + Math.sin(a) * (r + 38), String(i + 1)), { seq: i });
      });
      g += `<circle cx="${f2(cx)}" cy="${f2(cy)}" r="11" fill="#fff" ${A.SK(1, 4)}/>`;
    }
    (V.lines || []).forEach((ln, j) => {
      const l = cs[ln.i]; if (!l) return;
      const [e0, e1] = A.ends(S, l, 26), ex = e0[1] < e1[1] - 1 || (Math.abs(e0[1] - e1[1]) <= 1 && e0[0] > e1[0]) ? [e0, e1] : [e1, e0];
      const ux = (ex[0][0] - ex[1][0]), uy = (ex[0][1] - ex[1][1]), ul = Math.hypot(ux, uy) || 1;
      // the dot past the top end (the right end of a side to side line); a tried line: a cross past the other end
      const dot = [ex[0][0] + ux / ul * 6, ex[0][1] + uy / ul * 6];
      if (ln.st === 'g') g += grp('ln' + ln.i, A.solidLine(ex[0], ex[1], C.gnd, 8) + numDot(clamp(dot[0], 22, DW0 - 22), clamp(dot[1], 22, H - 22), String(ln.n)), { seq: ln.seq != null ? ln.seq : j });
      else g += grp('ln' + ln.i, A.dashLine(ex[0], ex[1], C.ord, 6) + cross(clamp(ex[1][0] - ux / ul * 4, 20, DW0 - 20), clamp(ex[1][1] - uy / ul * 4, 20, H - 20), 18), { seq: ln.seq != null ? ln.seq : j });
    });
    // Try it: the lines to tap (they glow), the tried ones orange, the found ones green with their number
    if (V.tryL) {
      V.tryL.forEach(tl => {
        const l = cs[tl.i]; if (!l) return;
        const [e0, e1] = A.ends(S, l, 30);
        g += `<g data-ln="${tl.i}" aria-label="A line to fold on">${A.glowLine(e0, e1, tl.tint)}<line x1="${f2(e0[0])}" y1="${f2(e0[1])}" x2="${f2(e1[0])}" y2="${f2(e1[1])}" stroke="transparent" stroke-width="36" stroke-linecap="round"/></g>`;
        if (tl.tint === 'o') { const q = e1[1] > e0[1] + 1 || (Math.abs(e1[1] - e0[1]) <= 1 && e1[0] > e0[0]) ? e1 : e0; g += grp('tr' + tl.i, cross(clamp(q[0], 18, DW0 - 18), clamp(q[1], 18, H - 18), 15) + TX(clamp(q[0], 30, DW0 - 30), clamp(q[1] - 30, 12, H), 'tried', { sz: 15, c: C.ord, w: 700, halo: true })); }
        if (tl.tint === 'g' && tl.n) { const q = e0[1] < e1[1] - 1 || (Math.abs(e0[1] - e1[1]) <= 1 && e0[0] > e1[0]) ? e0 : e1; g += grp('tn' + tl.i, numDot(clamp(q[0], 22, DW0 - 22), clamp(q[1], 22, H - 22), String(tl.n)), { pop: true }); }
      });
    }
    // the dashed line (the problem's); Try it: it takes a tap (the fold)
    if (L && !V.noMirror) {
      const [e0, e1] = A.ends(S, L, 40);
      g += V.tapMirror ? `<g data-ln="m" aria-label="The dashed line">${A.glowLine(e0, e1, 'b')}${A.mirror(e0, e1)}<line x1="${f2(e0[0])}" y1="${f2(e0[1])}" x2="${f2(e1[0])}" y2="${f2(e1[1])}" stroke="transparent" stroke-width="40" stroke-linecap="round"/></g>` : A.mirror(e0, e1);
    }
    if (V.drawn != null) { const l = cs[V.drawn]; if (l) { const [e0, e1] = A.ends(S, l, 26); g += grp('drawn', A.solidLine(e0, e1, C.gnd, 8)); } }
    // the fold arrow and its chip (mid-fold)
    if (V.fold != null && fg && L) {
      const b = bbox(S.pts), m = A.middleOf(S), r = Math.max(b.x1 - b.x0, b.y1 - b.y0) / 2;
      if (L.kind === 'v') g += grp('farr', arrow(m[0] + r * 0.78, b.y0 + 12, m[0] - r * 0.6, b.y0 + 4, { c: '#3B322A', w: 6, bend: 70, head: 18 }));
      else if (L.kind === 'h') g += grp('farr', arrow(b.x1 + 4, m[1] + r * 0.6, b.x1 + 10, m[1] - r * 0.6, { c: '#3B322A', w: 6, bend: 60, head: 18 }));
      else { const c = A.cen(fg.flap), q = A.refl(c, L.A, L.B); g += grp('farr', arrow(c[0], c[1], q[0], q[1], { c: '#3B322A', w: 6, bend: 50, head: 18 })); }
      g += grp('fchip', chip(clamp(m[0] + r * 0.7, 60, DW0 - 50), Math.min(H - (bot || 0) - 40, b.y1 + 52), 'fold', C.o, C.oe, bigT() ? { w: 112, sz: 28, h: 44 } : { w: 86, sz: 21 }));
    }
    // the result: a tick and "match"; or crosses at where it sticks out and at the gap
    if (V.res && fg) {
      const b = bbox(S.pts);
      if (V.res === 'match') {
        const c = A.cen(fg.base); g += grp('rtick', tick(c[0], c[1] - 18, 28) + chip(c[0], c[1] + 40, 'match', C.g, C.ge, bigT() ? { sz: 29, h: 46 } : { w: 96, sz: 21 }), { pop: true });
      } else {
        const mf = A.misfit(fg.base, fg.at(-1)), m = A.middleOf(S), b = bbox(fg.base.concat(fg.at(-1)));
        const lab = (k, at, txt) => { if (!at) return ''; const upw = at[1] < m[1], cy = upw ? Math.max(24, b.y0 - 44) : Math.min(H - (bot || 0) - 100, b.y1 + 40); const far = bigT() && mf.over.n > 0.03 && mf.gap.n > 0.03 && Math.abs(mf.over.at[0] - mf.gap.at[0]) < 150 && (mf.over.at[1] < m[1]) === (mf.gap.at[1] < m[1]), o = k === 'rover' ? mf.gap.at : mf.over.at, cx = clamp(far ? (at[0] + o[0]) / 2 + (at[0] < o[0] ? -1 : 1) * (k === 'rover' ? 60 : 80) : at[0], 70, DW0 - 70); return grp(k, cross(at[0], at[1], 22) + chip(cx, cy, txt, C.o, C.oe, bigT() ? { sz: 28, h: 44 } : { sz: 19, h: 36 }), { pop: true }); };
        if (mf.over.n > 0.03) g += lab('rover', mf.over.at, 'sticks out');
        if (mf.gap.n > 0.03) g += lab('rgap', mf.gap.at, 'gap');
      }
    }
    // the trial folds under the shape (count): small folds, a tick or a cross, their names
    if (V.minis && V.minis.length) {
      const side = sideMinis(), NS = Math.max(V.mN || 0, V.minis.length), N = Math.max(3, NS);
      // side: a column of slots right of the shape (each fold keeps its slot, the column as tall as the folds); else a row under the shape
      const y0 = side ? 24 : H - (bot || 0) - 236, full = H - (bot || 0) - 96 - 24, n = V.minis.length, cw = side ? Math.min(236, Math.floor((W - 440) / 2 + 112)) : 420 / n, ch = side ? full / N : 166, hh = side ? ch * NS : 166, px = side ? 318 : 10;
      top += `<path d="${RR(px, y0, side ? cw : 420, hh, 16)}" fill="#fff" stroke="#E5DED1" stroke-width="3"/>`;
      V.minis.forEach((mi, i) => {
        const mx = side ? px + cw / 2 - 8 : 10 + cw * (i + 0.5), my = side ? y0 + ch * i + (ch - 22) / 2 : y0 + 64;
        const sc = A.shape(V.sh, side ? { cx: mx, cy: my, w: Math.min(80, ch - 44), h: Math.min(80, ch - 44) } : { cx: mx, cy: my, w: Math.min(cw - 50, 110), h: 84 });
        const l = A.cands(sc).find(c => c.kind === mi.kind && c.sym === mi.sym) || A.cands(sc).find(c => c.kind === mi.kind);
        let s = '';
        if (l) {
          const fg2 = foldGeo(sc, l), fl = fg2.at(-1);
          s += A.ghost(fg2.flap) + A.foldResult(fg2.base, fl, { match: l.sym });
          if (l.sym) s += `<path d="${PTH(fl)}" fill="none" ${A.SK(1, 4)}/>`;
        }
        const bb = bbox(sc.pts);
        const tx = side ? px + cw - 18 : Math.min(bb.x1 + 14, mx + cw / 2 - 18), ty = side ? my : bb.y0 - 4;
        s += (mi.sym ? tick(tx, ty, 16) : cross(tx, ty, 16));
        if (side && i < NS - 1) s += `<path d="M${px + 14} ${f2(y0 + ch * (i + 1))}H${px + cw - 14}" stroke="#EFE9DE" stroke-width="2"/>`;
        s += TX(side ? px + cw / 2 : mx, side ? y0 + ch * (i + 1) - 10 : y0 + hh - 20, A.KIND_WORD[mi.kind] || '', { sz: side ? Math.min(28, Math.floor(20 * (cw - 14) / wOf(A.KIND_WORD[mi.kind] || '', 20))) : wOf(A.KIND_WORD[mi.kind] || '', 16) > cw - 10 ? 14 : 16, c: C.mut, w: 800 });
        top += grp('mini' + i, s, { seq: i });
      });
    }
    // the readout and its note
    const yb = H - (bot || 0) - 40;
    if (V.chipMore) g += grp('more', chip(220, V.minis && V.minis.length ? yb - 52 : yb - 58, V.chipMore, C.g, C.ge, { sz: 21 }), { pop: true });
    if (V.ro) {
      const wide = wOf(V.ro, 30) + 34, x = V.note ? clamp(150, wide / 2 + 10, 220) : 220;
      top += grp('ro', readout(x, yb, V.ro, { sz: wOf(V.ro, 30) > 260 ? 24 : 30 }), { pop: true });
      if (V.note) top += grp('note', V.note.map((t, i) => TX(bigT() ? x + wide / 2 + 24 + Math.max(...V.note.map(q => wOf(q, 28))) / 2 : 318, yb - (bigT() ? 16 : 12) * (V.note.length - 1) + i * (bigT() ? 32 : 24), t, { sz: bigT() ? 28 : 19, c: C.mut, w: 700 })).join(''));
    }
    if (V.hand) { const l = V.hand === 'm' ? L : cs[V.hand]; if (l) { const [e0, e1] = A.ends(S, l, 30), q = e1[1] > e0[1] ? e1 : e0; g += `<g data-id="hand" pointer-events="none"><circle cx="${f2(q[0])}" cy="${f2(q[1] - 2)}" r="15" fill="#fff" stroke="${C.bl}" stroke-width="5"/>${hand(q[0] + 6, q[1], 0.6, -10)}</g>`; } }
    return g + top;
  }
  // a row of shapes A, B, C ... (2 rows for 4 or more): lines, rings, crosses, counts
  function sortBoxes(n, H, bot) {
    const rows = n <= 3 ? 1 : 2, per = Math.ceil(n / rows), cw = 420 / per, top = 24, low = H - (bot || 0) - 96, rh = (low - top) / rows;
    return Array.from({ length: n }, (_, i) => { const r = Math.floor(i / per), c = i % per, inRow = r === rows - 1 ? n - per * (rows - 1) : per, x0 = 10 + (420 - inRow * cw) / 2; return { cx: x0 + cw * (c + 0.5), cy: top + rh * r + rh / 2 - 14, w: Math.min(cw - 34, 150), h: Math.min(rh - 64, 130), lx: x0 + cw * (c + 0.5), ly: top + rh * r + rh - 18, cw, rh }; });
  }
  function drawSort(V, H, bot) {
    const bx = sortBoxes(V.shapes.length, H, bot);
    let g = '';
    V.shapes.forEach((nm, i) => {
      const b = bx[i], S = A.shape(nm, b), col = COL[S.col] || COL.blue, st = (V.st || [])[i] || '', L = String.fromCharCode(65 + i);
      if (V.taps) g += `<rect data-sh="${i}" x="${f2(b.cx - b.cw / 2 + 4)}" y="${f2(b.cy - b.rh / 2 + 6)}" width="${f2(b.cw - 8)}" height="${f2(b.rh - 4)}" rx="14" fill="transparent" aria-label="Shape ${L}"/>`;
      g += `<g pointer-events="none">${A.shapeArt(S.pts, col, { circ: S.circ, w: 4 })}</g>`;
      const cs = A.cands(S), sym = cs.filter(l => l.sym);
      // its lines: one (a line drawn on each, or the fold that matches), all (count), or the fold that does not match
      const lines = st === 'all' ? (S.circ ? sym.slice(0, 4) : sym) : st === 'one' || st === 'yes' ? [V.vert ? sym.find(l => l.kind === 'v') || sym[0] : sym.find(l => l.kind === 'v') || sym[0]].filter(Boolean) : st === 'no' ? [cs[0]] : [];
      let s = '';
      lines.forEach(l => { const [e0, e1] = A.ends(S, l, 12); s += st === 'no' ? A.dashLine(e0, e1, C.ord, 5) : A.solidLine(e0, e1, C.gnd, 6); });
      if (st === 'no' || st === 'bad') s += cross(b.cx + b.w / 2 - 4, b.cy - b.h / 2 + 2, 16);
      else if (st && st !== 'ring') s += tick(b.cx + b.w / 2 - 4, b.cy - b.h / 2 + 2, 16);
      if (st === 'all' || (V.counts && st)) { const n = S.circ ? '∞' : String(sym.length); s += chip(b.cx - b.w / 2 + 12, b.cy - b.h / 2 + 4, n, C.g, C.ge, { w: 40, sz: 20, h: 34 }); }
      g += grp('s' + i, s, { seq: i });
      // the letter; a blue ring round it when it is in the answer
      g += TX(b.lx, b.ly, L, { sz: 26 });
      if ((V.ring || []).includes(i)) g += grp('ring' + i, `<circle cx="${f2(b.lx)}" cy="${f2(b.ly)}" r="21" fill="none" stroke="${C.bl}" stroke-width="5"/>`, { pop: true, seq: i });
    });
    const yb = H - (bot || 0) - 40;
    if (V.ro) g += grp('ro', readout(220, yb, V.ro, { sz: wOf(V.ro, 30) > 300 ? 24 : 30 }), { pop: true });
    return g;
  }
  // the grid: the given half orange, the copies green (popping in one by one), the mirror line, the counts from the line
  function gridLay(s, H, bot) {
    const g = s.grid, roomH = H - (bot || 0) - 150, cs = Math.floor(Math.min(56, 400 / g.cols, roomH / g.rows));
    return { cs, x0: Math.round(220 - g.cols * cs / 2), y0: 30 + Math.max(0, Math.round((roomH - g.rows * cs) / 2 * 0.3)) };
  }
  function drawGrid(V, H, bot) {
    const s = V.gs, gl = gridLay(s, H, bot), { cs, x0, y0 } = gl, G = gridGeo(s), cols = s.grid.cols, rows = s.grid.rows;
    let g = `<rect x="${x0}" y="${y0}" width="${cols * cs}" height="${rows * cs}" fill="#fff"/>`;
    if (V.taps) for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) g += `<rect data-cell="${c},${r}" x="${x0 + c * cs}" y="${y0 + r * cs}" width="${cs}" height="${cs}" fill="transparent" aria-label="Square ${c + 1}, ${r + 1}"/>`;
    let cells = '';
    s.cells.forEach(([c, r]) => { cells += A.cellO(x0 + c * cs, y0 + r * cs, cs); });
    g += `<g pointer-events="none">${A.gridLines(x0, y0, cols, rows, cs)}${cells}</g>`;
    // the copies so far (Show me: by groups; Try it: the class's), each its own part so it pops in on its own
    const done = V.copied || [];
    done.forEach((k, i) => { const [c, r] = k.split(',').map(Number); g += grp('c' + k, A.cellG(x0 + c * cs, y0 + r * cs, cs), { pop: true, seq: V.seqFrom != null && i >= V.seqFrom ? i - V.seqFrom : null }); });
    if (V.bad) { const [c, r] = V.bad.split(',').map(Number); g += grp('bad', A.cellBad(x0 + c * cs, y0 + r * cs, cs), { pop: true }); }
    // the mirror line
    const LA = s.gl === 'v' ? [x0 + s.at * cs, y0 - 18] : s.gl === 'h' ? [x0 - 14, y0 + s.at * cs] : s.gl === 'd' ? [x0 - 10, y0 - 10] : [x0 + cols * cs + 10, y0 - 10];
    const LB = s.gl === 'v' ? [x0 + s.at * cs, y0 + rows * cs + 18] : s.gl === 'h' ? [x0 + cols * cs + 14, y0 + s.at * cs] : s.gl === 'd' ? [x0 + cols * cs + 10, y0 + cols * cs + 10] : [x0 - 10, y0 + cols * cs + 10];
    g += `<g pointer-events="none">${A.mirror(LA, LB)}</g>`;
    // the count from the line for one square: 1, 2, 3 on its side (orange), the same on the other side (green), arrows out
    if (V.count) {
      const { from, d } = V.count, [c, r] = from, sz = Math.min(24, cs * 0.5);
      let t = '';
      if (s.gl === 'v' || s.gl === 'h') {
        const away = s.gl === 'v' ? (c < s.at ? -1 : 1) : (r < s.at ? -1 : 1);
        for (let n = 1; n <= d; n++) {
          const pos = s.gl === 'v' ? [s.at + (away < 0 ? -n : n - 1), r] : [c, s.at + (away < 0 ? -n : n - 1)], neg = s.gl === 'v' ? [s.at + (away < 0 ? n - 1 : -n), r] : [c, s.at + (away < 0 ? n - 1 : -n)];
          t += TX(x0 + (pos[0] + 0.5) * cs, y0 + (pos[1] + 0.5) * cs + 1, String(n), { sz, c: C.ot, halo: '#fff' }) + TX(x0 + (neg[0] + 0.5) * cs, y0 + (neg[1] + 0.5) * cs + 1, String(n), { sz, c: C.gt, halo: '#fff' });
        }
        if (s.gl === 'v') { const lx = x0 + s.at * cs, yy = y0 + r * cs - 7; t += arrow(lx + away * 6, yy, lx + away * (d * cs - 8), yy, { c: C.ord, w: 5, head: 13, bend: away * 14 }) + arrow(lx - away * 6, yy, lx - away * (d * cs - 8), yy, { c: C.gnd, w: 5, head: 13, bend: -away * 14 }); }
        else { const ly = y0 + s.at * cs, xx = x0 + (c + 1) * cs + 7; t += arrow(xx, ly + away * 6, xx, ly + away * (d * cs - 8), { c: C.ord, w: 5, head: 13, bend: away * 14 }) + arrow(xx, ly - away * 6, xx, ly - away * (d * cs - 8), { c: C.gnd, w: 5, head: 13, bend: -away * 14 }); }
      } else {
        // a diagonal line: count across from the line (1 next to it, d on the square), then the same down (green)
        const p = s.gl === 'd' ? [r, c] : [cols - 1 - r, cols - 1 - c], dg = s.gl === 'd' ? [r, r] : [cols - 1 - r, r];
        const ctr = ([a, b]) => [x0 + (a + 0.5) * cs, y0 + (b + 0.5) * cs];
        t += arrow(...ctr(from), ...ctr(dg), { c: C.ord, w: 5, head: 13, bend: 0 }) + arrow(...ctr(dg), ...ctr(p), { c: C.gnd, w: 5, head: 13, bend: 0 });
        for (let n = 1; n <= d; n++) {
          const a = s.gl === 'd' ? [r + n * Math.sign(c - r), r] : [(cols - 1 - r) + n * Math.sign(c - (cols - 1 - r)), r], b = s.gl === 'd' ? [r, r + n * Math.sign(c - r)] : [cols - 1 - r, r + n * Math.sign((cols - 1 - c) - r)];
          t += TX(...ctr(a), String(n), { sz, c: C.ot, halo: '#fff' });
          t += TX(...ctr(b), String(n), { sz, c: C.gt, halo: '#fff' });
        }
      }
      g += grp('count', t);
    }
    if (V.handAt) { const [c, r] = V.handAt; g += `<g data-id="hand" pointer-events="none">${hand(x0 + (c + 0.5) * cs + 8, y0 + (r + 0.5) * cs + 14, 0.55, -8)}</g>`; }
    if (V.done) {
      // the tick: right of the grid when there is room, else on a corner square that is empty (never over a square)
      const full = new Set(s.cells.map(x => x.join(',')).concat(done)), right = x0 + cols * cs + 26 <= DW0 - 4;
      const [tx, ty] = right ? [x0 + cols * cs + 22, y0 + rows * cs - 18] : !full.has(`${cols - 1},${rows - 1}`) ? [x0 + cols * cs - cs / 2, y0 + rows * cs - cs / 2] : !full.has(`${cols - 1},0`) ? [x0 + cols * cs - cs / 2, y0 + cs / 2] : [x0 + cs / 2, y0 + rows * cs - cs / 2];
      g += grp('gtick', tick(tx, ty, 22), { pop: true });
    }
    const yc = y0 + rows * cs + 46;
    if (V.chips) {
      const [t1, t2] = V.chips, z1 = bigT() ? 27 : 19, z2 = bigT() ? 27 : 18, hc = bigT() ? 44 : 38, w1 = wOf(t1, z1) + 26, w2 = wOf(t2, z2) + 26, gap = 12, x1 = 220 - (w1 + w2 + gap) / 2 + w1 / 2, x2 = x1 + w1 / 2 + gap + w2 / 2;
      g += grp('gchips', chip(x1, yc, t1, C.o, C.oe, { w: w1, sz: z1, h: hc }) + chip(x2, yc, t2, C.g, C.ge, { w: w2, sz: z2, h: hc }));
    }
    if (V.ro) g += grp('ro', readout(220, Math.min(H - (bot || 0) - 30, yc + 58), V.ro, { sz: 27, h: 50 }), { pop: true });
    return g;
  }
  // the hint pill (Try it) above the card
  const hintG = (t, H, bot) => { if (!t) return ''; const fs = wOf(t, 17) > 380 ? 15 : 17, w = Math.min(430, wOf(t, fs) + 40), y = H - (bot || 0) + 25; return grp('hint', `<path d="${RR(DW0 / 2 - w / 2, y - 21, w, 42, 21)}" fill="${C.hint}" stroke="${C.hinte}" stroke-width="3"/>` + TX(DW0 / 2, y, t, { sz: fs, c: C.hintt, w: 700 })); };
  // the step card at the bottom of the picture (Try it): a hand, the step's words and a line under them
  function cardSVG(card, done) {
    if (!card || !(card[0] || card[1])) return { h: 0, g: () => '' };
    const x = 8, w = DW0 - 16, f1 = 20, f2s = 18, tx = x + 66, max = x + w - tx - 12;
    const wrap = (t, fs) => { const ws = String(t).split(' '), out = []; let cur = ''; ws.forEach(wd => { if (wOf((cur + ' ' + wd).trim(), fs) > max && cur) { out.push(cur); cur = wd; } else cur = (cur + ' ' + wd).trim(); }); if (cur) out.push(cur); return out; };
    const L1 = card[0] ? wrap(card[0], f1) : [], L2 = card[1] ? wrap(card[1], f2s) : [], h = 22 + L1.length * f1 * 1.3 + L2.length * f2s * 1.3;
    return { h: h + 14, g: Hh => {
      const y = Hh - h - 8;
      let g = `<rect class="sy-card" x="${x}" y="${f2(y)}" width="${w}" height="${f2(h)}" rx="12" pointer-events="none"/><rect class="sy-cardbar" x="${x}" y="${f2(y)}" width="6" height="${f2(h)}" rx="3" pointer-events="none"/>`;
      const cr = 21, ccx = x + 14 + cr;
      g += `<circle cx="${ccx}" cy="${f2(y + h / 2)}" r="${cr}" fill="${C.bl}" pointer-events="none"/>`;
      g += done ? TX(ccx, y + h / 2 + 1, '✓', { sz: 24, c: '#fff' }) : `<g pointer-events="none">${hand(ccx - 4, y + h / 2 - 13, 0.21, 0, { skin: '#fff', skinD: '#D5E2F4', line: '#fff', cuff: '#FFD34D', shine: C.bl })}</g>`;
      let yy = y + 11;
      L1.forEach(t => { g += TX(tx, yy + f1 * 0.65, t, { sz: f1, a: 'start', w: 700, c: done ? C.bl : C.ink }); yy += f1 * 1.3; });
      L2.forEach(t => { g += TX(tx, yy + f2s * 0.65, t, { sz: f2s, a: 'start', w: done ? 800 : 700, c: done ? C.bk : C.bl }); yy += f2s * 1.3; });
      return g;
    } };
  }
  const ariaOf = V => V.look === 'grid' ? `A grid ${V.gs.grid.cols} by ${V.gs.grid.rows} with a mirror line` : V.look === 'sort' ? `${V.shapes.length} shapes` : `A ${V.sh} and a fold line`;
  function svgOf(V, H, card) {
    A.ids('sy');
    const cd = card || { h: 0, g: () => '' }, ox = (W - DW0) / 2;
    const body = V.look === 'grid' ? drawGrid(V, H, cd.h) : V.look === 'sort' ? drawSort(V, H, cd.h) : drawOne(V, H, cd.h);
    return `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${esc(ariaOf(V))}"><rect class="sy-mat" x="4" y="3" width="${W - 8}" height="${H - 6}" rx="16"/><g transform="translate(${f2(ox)} 0)">${body}${hintG(V.hint, H, cd.h)}${cd.g(H)}</g></svg>`;
  }
  // the room: 440 wide in a tall room (taller then), wider in a wide one (the picture stays in the middle)
  function roomWH(ctx, extra) {
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, ex = extra || 0;
    if (!(rm.w > 40 && rm.h > 40)) { W = DW0; return 480 + ex; }
    const ar = rm.h / rm.w, lo = 440 + ex, hi = 760 + ex, H = Math.round(DW0 * ar);
    if (H >= lo) { W = DW0; return Math.min(H, hi); }
    W = clamp(Math.round(lo / ar), DW0, 1000); return lo;
  }
  const minFsOf = () => W > DW0 ? 0 : 20;

  /* ---------------- animation: the fold moves (the half lifts, its back shows, it lands); new lines draw themselves; new parts
     pop or fade in one by one (data-seq). prev: the picture (V) of the step before */
  const looks = h => h.replace(/\s(?:x|y|cx|cy|x1|x2|y1|y2|d|transform|width|height|r|rx|ry|font-size)="[^"]*"/g, '');
  const sigOf = html => { const d = document.createElement('div'); d.innerHTML = html; const o = {}; d.querySelectorAll('[data-id]').forEach(el => { o[el.dataset.id] = looks(el.outerHTML); }); return o; };
  const DOK = () => { try { return !!(window.CSS && CSS.supports && CSS.supports('d', 'path("M0 0")')); } catch (e) { return false; } };
  function animate(ctx, prev, cur, H) {
    const svg = ctx.svg && ctx.svg(); if (!svg || RMQ() || !Element.prototype.animate) return null;
    const an = [], go = (el, kf, o) => { try { an.push(el.animate(kf, Object.assign({ duration: 420, easing: 'cubic-bezier(.3,.7,.25,1)', fill: 'backwards' }, o))); } catch (e) { /* no animation */ } };
    const tmp = [];
    let t0 = 0;
    // the fold: part way (the lifted half's outline moves) or landing (a lifted half over the result, then the result)
    if (cur.look === 'one' && (cur.fold != null || cur.res) && DOK()) {
      const k0 = prev.fold != null ? prev.fold : prev.res ? null : 1, k1 = cur.fold != null ? cur.fold : -1;
      if (k0 != null && k0 !== k1) {
        const box = oneBox(cur, H, 0), S = A.shape(cur.sh, box), L = A.lineOf(S, cur.spec), fg = L && foldGeo(S, L);
        if (fg) {
          const col = COL[S.col] || COL.blue, N = 9, ks = Array.from({ length: N + 1 }, (_, i) => k0 + (k1 - k0) * i / N);
          const frames = (f, pre) => ks.map((k, i) => Object.assign({ d: `path("${PTH(f(fg.at(k)))}")`, offset: i / N }, pre ? pre(k) : {}));
          let host = svg.querySelector('[data-fold]');
          const dur = Math.round(Math.abs(k1 - k0) * 620 + 200);
          if (!host) {
            // landing: draw the lifted half over the result for the move, then take it away
            const gg = svg.querySelector('svg > g'); if (gg) { const fp = fg.at(k0); const el = document.createElementNS(NS, 'g'); el.setAttribute('pointer-events', 'none'); el.innerHTML = `<path class="sy-fl" d="${PTH(fp)}" fill="${k0 < 0 ? col.back : col.f}"/><path class="sy-fl-o" d="${PTH(fp)}" fill="none" stroke="${A.OL}" stroke-width="5" stroke-linejoin="round"/>`; gg.appendChild(el); host = el; tmp.push(el); }
          }
          if (host) {
            const ide = x => x;
            host.querySelectorAll('.sy-fl').forEach(p => go(p, frames(ide, k => ({ fill: k < 0 ? col.back : col.f })), { duration: dur, easing: 'linear', fill: 'both' }));
            host.querySelectorAll('.sy-fl-o').forEach(p => go(p, frames(ide), { duration: dur, easing: 'linear', fill: 'both' }));
            if (tmp.includes(host)) go(host, [{ opacity: 1 }, { opacity: 1, offset: 0.85 }, { opacity: 0 }], { duration: dur + 260, fill: 'forwards' });
            t0 = dur - 60;
          }
        }
      }
    }
    const sig = sigOf(svgOf(prev, H));
    const STAG = 340;
    svg.querySelectorAll('[data-id]').forEach(el => {
      const id = el.dataset.id; if (id === 'flap') return;
      const w = sig[id]; if (w && w === looks(el.outerHTML)) return;
      const seq = el.dataset.seq != null ? +el.dataset.seq : 0, delay = t0 + 60 + seq * STAG + (id === 'ro' || id === 'note' || id === 'gtick' || id === 'more' ? 280 : 0);
      // a line draws itself from its top end
      el.querySelectorAll('.sy-ln').forEach(ln => { try { const L = ln.getTotalLength ? ln.getTotalLength() : 0; if (L > 0) go(ln, [{ strokeDasharray: `${L} ${L}`, strokeDashoffset: L }, { strokeDasharray: `${L} ${L}`, strokeDashoffset: 0 }], { duration: 520, delay, easing: 'ease-in-out', fill: 'backwards' }); } catch (e) { /* */ } });
      if (el.hasAttribute('data-sy-pop')) go(el, [{ opacity: 0, transform: 'scale(.6)' }, { opacity: 1, transform: 'scale(1.08)', offset: 0.65 }, { opacity: 1, transform: 'scale(1)' }], { delay: delay + (el.querySelector('.sy-ln') ? 400 : 0), duration: 380 });
      else go(el, [{ opacity: w ? 0.3 : 0 }, { opacity: 1 }], { delay, duration: 450 });
    });
    const fin = () => { tmp.forEach(x => { try { x.remove(); } catch (e) { /* */ } }); };
    if (an.length) Promise.all(an.map(a => a.finished.catch(() => null))).then(fin); else fin();
    return { stop: () => { an.forEach(x => { try { x.finish(); } catch (e) { /* */ } }); fin(); } };
  }

  /* ---------------- the plans (Show me) */
  const Aa = x => `<span class="dm-a">${esc(x)}</span>`, Oo = x => `<span class="dm-o">${esc(x)}</span>`, Gg = x => `<span class="dm-g">${esc(x)}</span>`;
  const cp = (V, o) => Object.assign(JSON.parse(JSON.stringify(V)), o || {});
  const cap = t => t.charAt(0).toUpperCase() + t.slice(1);
  const plural = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
  function planYN(R) {
    const V = { look: 'one', sh: R.sh, spec: R.spec };
    const S = A.shape(R.sh, { cx: 220, cy: 200, w: 300, h: 260 }), L = A.lineOf(S, R.spec), half = halfWord(L), fg = foldGeo(S, L);
    const mf = R.match ? null : A.misfit(fg.base, fg.at(-1)), over = mf && mf.over.n > 0.03, gap = mf && mf.gap.n > 0.03, equal = Math.abs(A.area(fg.base) - A.area(fg.flap)) < 0.02 * A.area(S.pts);
    const st = [];
    st.push({ say: R.wrong ? 'The line cuts the shape in 2 parts. Fold on the dashed line to check.' : 'Does the dashed line fold the shape into 2 matching halves?', D: cp(V) });
    st.push({ say: `Fold the ${Oo(half)} over the dashed line.`, D: cp(V, { fold: -0.42 }) });
    let say, why, echo, D;
    if (R.match) {
      say = `The halves land on top of each other. ${Gg('They match.')} It is a line of symmetry: ${Aa('Yes')}.`;
      why = 'Fold on the line. Same shape on both sides.'; echo = 'Fold it. The halves match. Yes.';
      D = cp(V, { res: 'match', ro: 'Yes', note: ['no bits', 'stick out'] });
    } else {
      const bits = over && gap ? `a corner ${Oo('sticks out')} and a ${Oo('gap')} shows` : over ? `a corner ${Oo('sticks out')}` : `a ${Oo('gap')} shows`;
      say = R.wrong ? `Fold it: ${bits}. The 2 parts do not ${Aa(R.word || 'match')}.` : `Fold it: ${bits}. Not a match: ${Aa('No')}.`;
      why = equal ? 'Equal parts are not enough. They must match.' : 'The 2 halves must land on top of each other.';
      echo = over ? (R.wrong ? 'Fold it. Corners stick out. No match.' : 'Fold it. Corners stick out. No.') : (R.wrong ? 'Fold it. A gap shows. No match.' : 'Fold it. A gap shows. No.');
      D = cp(V, { res: 'miss', ro: R.wrong ? 'no match' : 'No', note: equal ? ['2 equal parts,', 'not a match'] : ['the halves', 'do not match'] });
    }
    st.push({ say: say + TK.EQ.end(why, echo), D });
    const ans = R.wrong ? (R.word || 'match') : R.match ? 'Yes' : 'No';
    return { kind: 'yn', steps: st, eq: done => R.wrong ? `The parts do not${TK.EQ.a(ans, done)}` : `Line of symmetry?${TK.EQ.a(ans, done)}`,
      tr: { mode: 'yn', match: R.match, base: cp(V) } };
  }
  function planCount(R) {
    const V = { look: 'one', sh: R.sh }, st = [];
    if (R.n === Infinity) {
      const VC = cp(V, { circle: true });
      st.push({ say: 'Fold the circle through the center. The halves match.', D: cp(VC, { circleLines: 1 }) });
      st.push({ say: `Turn and fold again: ${Gg('2')}, ${Gg('3')}, ${Gg('4')}. They all match.`, D: cp(VC, { circleLines: 4 }) });
      st.push({ say: `Every line through the center folds the circle into 2 matching halves. A circle has ${Aa(R.word)} lines.` + TK.EQ.end('Any fold through the middle matches.', 'Through the center. It always matches.'), D: cp(VC, { circleLines: 5, chipMore: '5, 6, 7 … and more!', ro: R.word }) });
      return { kind: 'count', steps: st, eq: done => `How many lines?${TK.EQ.a(R.word, done)}`, tr: { mode: 'lines', n: Infinity, word: R.word, base: cp(V) } };
    }
    const S = A.shape(R.sh, oneBox({ minis: [1] }, 480, 0)), cs = A.cands(S);
    // the folds to try, in groups: quads and triangles by direction (up-down, side to side, corner to corner); regular shapes
    // with 5 sides or more by corners and side middles
    // (an equilateral triangle: up-down, then its 2 slanted corner-to-middle folds)
    const ORDER = S.reg >= 5 ? ['cc', 'mm', 'cm'] : ['v', 'h', 'cc', 'cm'];
    const groups = ORDER.map(k => ({ k, ls: cs.map((l, i) => Object.assign({ i }, l)).filter(l => l.kind === k) })).filter(gr => gr.ls.length && (gr.ls.some(l => l.sym) || (S.reg < 5 && gr.k !== 'cm')));
    if (!groups.length || groups.length > 4) return null;
    // a group with lines that match and lines that do not (a kite's corner to corner): only the ones that match, else one try
    groups.forEach(gr => { const m = gr.ls.filter(l => l.sym); gr.ls = m.length ? m : gr.ls.slice(0, 1); gr.sym = !!m.length; });
    if (groups.filter(gr => gr.sym).reduce((a, gr) => a + gr.ls.length, 0) !== R.n) return null;
    V.mN = groups.length;
    st.push({ say: 'Fold it different ways. Count the folds that match.', D: cp(V, { minis: [] }) });
    let num = 0; const lines = [], minis = [];
    groups.forEach((gr, gi) => {
      const word = A.KIND_WORD[gr.k];
      gr.ls.forEach((l, j) => { lines.push({ i: l.i, st: gr.sym ? 'g' : 'o', n: gr.sym ? ++num : 0, seq: j }); });
      minis.push({ kind: gr.k, sym: gr.sym });
      const D = cp(V, { lines: lines.map(x => Object.assign({}, x, { seq: gr.ls.some(l => l.i === x.i) ? x.seq : null })), minis: minis.slice() });
      const many = gr.ls.length > 1;
      const say = gr.sym ? `Fold ${word}: ${many ? `${gr.ls.length} ways match` : 'the halves match'}. ${many ? `Lines ${Gg(`${num - gr.ls.length + 1} to ${num}`)}.` : `That is line ${Gg(String(num))}.`}` : `Fold ${word}: corners stick out. ${Oo('Not a line')}.`;
      st.push({ say, D });
    });
    // the last step: what matched, the answer
    const last = st[st.length - 1];
    const ansT = plural(R.n, 'line');
    // the last kind of fold in its own words, then the answer (short: the card stays small in a narrow tool)
    const own = last.say.replace(/ (?:That is line|Lines) .*$/, '').replace(/ <[^>]*>Not a line<\/[^>]*>\.$/, '');
    last.say = own + (groups.length === 1 ? ` ${Aa(ansT)}.` : ` In all, ${Aa(ansT)}.`) + TK.EQ.end('Count only the folds that match.', 'Try each fold. Count the matches.');
    last.D.ro = ansT;
    if (st.length < 2) return null;
    return { kind: 'count', steps: st, eq: done => `How many lines?${TK.EQ.a(String(R.n), done)}`, tr: { mode: 'lines', n: R.n, base: cp(V) } };
  }
  function planDraw(R) {
    const V = { look: 'one', sh: R.sh }, S = A.shape(R.sh, oneBox(V, 480, 0)), cs = A.cands(S), l = cs[R.li], word = A.KIND_WORD[l.kind];
    const spec = l.kind === 'v' ? 'vertical' : l.kind === 'h' ? 'horizontal' : null;
    if (!spec) return null;
    const st = [];
    st.push({ say: `Find the fold where the 2 sides meet. Try ${word}.`, D: cp(V, { spec }) });
    st.push({ say: `Fold the ${Oo(halfWord(A.lineOf(S, spec)))} over the line.`, D: cp(V, { spec, fold: -0.42 }) });
    const top = S.pts.some(p => Math.abs(p[0] - A.middleOf(S)[0]) < 1 && p[1] <= bbox(S.pts).y0 + 1);
    st.push({ say: `The halves match. Draw the line: ${Aa(word)}${top && spec === 'vertical' ? ', from the top corner down' : ''}.` + TK.EQ.end('The line folds the shape into 2 matching halves.', 'Fold it. The halves match. Draw it.'),
      D: cp(V, { spec, res: 'match', noMirror: true, drawn: R.li, ro: plural(1, 'line') }) });
    return { kind: 'draw', steps: st, eq: done => `Draw the line:${TK.EQ.a(word, done)}`, tr: { mode: 'draw', li: R.li, n: R.n, base: cp(V) } };
  }
  function planSort(R) {
    const n = R.shapes.length, V = { look: 'sort', shapes: R.shapes, vert: !!R.vert }, st = [], Lt = i => String.fromCharCode(65 + i);
    const join = a => a.length <= 1 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
    if (R.mode === 'each') {
      st.push({ say: `Find a fold that matches on each shape.${R.vert ? ' Fold up-down.' : ''}`, D: cp(V) });
      const half = Math.ceil(n / 2), s1 = R.shapes.map((x, i) => i < half ? 'one' : '');
      const circ = R.shapes.indexOf('circle'), cN = ' On the circle, any line through the center works.';
      st.push({ say: `${join(R.shapes.slice(0, half).map((x, i) => Gg(Lt(i))))}: the halves match. Draw the line.${circ >= 0 && circ < half ? cN : ''}`, D: cp(V, { st: s1 }) });
      st.push({ say: `${join(R.shapes.slice(half).map((x, i) => Gg(Lt(i + half))))}: the halves match too. ${Aa('A line on each shape')}.${circ >= half ? cN : ''}` + TK.EQ.end('Each line folds its shape into 2 matching halves.', 'Find the fold. Draw the line.'),
        D: cp(V, { st: R.shapes.map(() => 'one'), ro: 'a line on each' }) });
      return { kind: 'sort', steps: st, eq: done => `A line on each shape${TK.EQ.a('✓', done)}`, tr: { mode: 'each', base: cp(V) } };
    }
    const ix = R.pick.map(L => L.charCodeAt(0) - 65);
    if (R.mode === 'more') {
      st.push({ say: `Count the lines of symmetry on each shape. We want more than ${R.more}.`, D: cp(V) });
      st.push({ say: `Fold each shape every way: ${R.info.map((x, i) => `${Lt(i)} has ${x.n === Infinity ? 'so many' : x.n}`).join(', ')}.`, D: cp(V, { st: R.shapes.map(() => 'all') }) });
      st.push({ say: `${Aa(join(R.pick))} have more than ${R.more}.` + TK.EQ.end(`More than ${R.more} means ${R.more + 1} or more lines.`, `Count the lines. More than ${R.more} means ${R.more + 1} or more.`), D: cp(V, { st: R.shapes.map(() => 'all'), ring: ix, ro: join(R.pick) }) });
    } else {
      const word = R.mode === 'vert' ? 'a vertical line of symmetry' : 'a line of symmetry';
      st.push({ say: `Fold each shape in your head. Do the 2 halves match?`, D: cp(V) });
      const stOf = upto => R.info.map((x, i) => i >= upto ? '' : ix.includes(i) ? 'yes' : 'no');
      const half = Math.ceil(n / 2);
      st.push({ say: `${R.shapes.slice(0, half).map((x, i) => ix.includes(i) ? `${Gg(Lt(i))} matches` : `${Oo(Lt(i))} does not`).join('. ')}.`, D: cp(V, { st: stOf(half), vert: R.mode === 'vert' }) });
      st.push({ say: `${R.shapes.slice(half).map((x, i) => ix.includes(i + half) ? `${Gg(Lt(i + half))} matches` : `${Oo(Lt(i + half))} does not`).join('. ')}. ${Aa(join(R.pick))} ${R.pick.length === 1 ? 'has' : 'have'} ${word}.` + TK.EQ.end('A line of symmetry folds a shape into 2 matching halves.', 'Fold it. Do the halves match?'),
        D: cp(V, { st: stOf(n), ring: ix, ro: join(R.pick), vert: R.mode === 'vert' }) });
    }
    return { kind: 'sort', steps: st, eq: done => `${R.mode === 'more' ? `More than ${R.more} line${R.more === 1 ? '' : 's'}` : 'Have a line'}:${TK.EQ.a(join(R.pick), done)}`, tr: { mode: 'sort', pick: ix, more: R.mode === 'more', vert: R.mode === 'vert', base: cp(V) } };
  }
  // the grid: the given half, then the copies by distance from the line (closest first), the count for one square
  function planGrid(R, s) {
    const G = R.G, V = { look: 'grid', gs: s }, st = [], dirW = { right: 'right', left: 'left', below: 'down', above: 'up', across: '' }[G.side];
    const fromW = d => G.side === 'across' ? `${d} across to the line` : `${d} from the line`, otherW = d => G.side === 'across' ? `${d} down from the line` : `${d} on the other side`;
    st.push({ say: `The ${Oo('given half')} is orange. Fold on the dashed line in your head.`, D: cp(V) });
    let copied = [];
    G.groups.forEach((gr, gi) => {
      const ps = G.parts.filter(x => gr.includes(x.d)), from = copied.length;
      copied = copied.concat(ps.map(x => x.to.join(',')));
      const d = Math.max(...gr), ex = ps.find(x => x.d === d);
      const say = G.side === 'across' ? `${gi === 0 ? 'Count across to the line, then the same down. ' : ''}${Oo(fromW(d))}, so ${Gg(otherW(d))}.` : `${gi === 0 ? 'Row by row, count from the line. ' : ''}${Oo(fromW(d))}, so ${Gg(otherW(d))}.`.replace('Row by row', s.gl === 'h' ? 'Column by column' : 'Row by row');
      st.push({ say, D: cp(V, { copied: copied.slice(), seqFrom: from, count: { from: ex.from, d } }) });
    });
    const last = st[st.length - 1], dMax = Math.max(...G.parts.map(x => x.d));
    const ansT = R.name || plural(R.add, 'square');
    last.say = last.say + (R.name ? ` It makes ${/^[aeiouI]/.test(R.name) ? "an" : "a"} ${Aa(R.name)}.` : ` ${Aa(plural(R.add, 'square'))} copied.`) + TK.EQ.end('A fold puts each square on its partner.', 'Count from the line. Same on both sides.');
    Object.assign(last.D, { done: true, ro: ansT, chips: [fromW(dMax), otherW(dMax)] });
    void dirW;
    return { kind: 'grid', steps: st, eq: done => R.name ? `Complete it:${TK.EQ.a(R.name, done)}` : `Copy:${TK.EQ.a(String(R.add), done)}<span>squares</span>`, tr: { mode: 'grid', base: cp(V) } };
  }
  function planOf(s, P) {
    const R = readProb(s, P); if (!R) return null;
    const p = R.kind === 'yn' ? planYN(R) : R.kind === 'count' ? planCount(R) : R.kind === 'draw' ? planDraw(R) : R.kind === 'sort' ? planSort(R) : planGrid(R, s);
    if (!p) return null;
    p.R = R; return p;
  }
  const frameSteps = list => list.map((x, i) => {
    const j = JSON.stringify(x.D), prev = i ? list[i - 1].D : null;
    return { say: x.say, run: S => { S.dm = JSON.parse(j); }, anim: prev ? ctx => animate(ctx, prev, x.D, ctx._dmH || 480) : null };
  });
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    try { ctx._P = P; } catch (e) { /* the problem as read (tests) */ }
    let p = null; try { p = planOf(S0, P); } catch (e) { p = null; }
    try { ctx._sy = p; } catch (e) { /* */ }
    if (!p || p.steps.length < 2 || p.steps.length > 6 || p.steps.some(x => /NaN|undefined|Infinity/.test(x.say))) { try { ctx._sy = null; } catch (e) { /* */ } return null; }
    return {
      kind: p.kind, steps: frameSteps(p.steps), tr: p.tr,
      eq: done => {
        const tryM = ctx.mode === 'try', s = ctx.s || S0, on = done || (tryM && (!!s.all || !!(s.tr && s.tr.done)));
        const h = p.eq(on), len = h.replace(/<[^>]+>/g, '').length + (on ? 0 : 3), k = len > 19 ? Math.max(0.6, 19 / len) : 1, kn = len > 14 ? Math.max(0.55, 14 / len) : 1;
        return `<span class="sy-eq" style="--k:${k.toFixed(2)};--kn:${kn.toFixed(2)}">${h}</span>`;
      },
    };
  }

  /* ---------------- Try it */
  const freshTr = () => ({ st: 1, done: false, hint: '', found: [], tried: [], folded: false, picked: {}, shp: [], bad: [], cells: [], badCell: null, hintAt: null });
  // the lines a class can tap: the ones that match, and the plain tries (up-down, side to side, corner to corner)
  function tryLines(S) { const cs = A.cands(S); return cs.map((l, i) => Object.assign({ i }, l)).filter(l => l.sym || ['v', 'h', 'cc'].includes(l.kind)).slice(0, 9); }
  const HINT_L = 'Fold in your head. Do the 2 sides meet?';
  function lineChoices(n) { const out = [n]; [n + 1, n - 1, n + 2, n * 2].forEach(x => { if (out.length < 3 && x >= 0 && !out.includes(x)) out.push(x); }); return out.sort((a, b) => a - b); }
  // what Try it draws now: { V, card, step, pick, free }
  function tryView(ctx, H0) {
    const s = ctx.s, p = ctx._sy, T = s.tr, fin = !!s.all || T.done;
    // a finished problem (or Show answer): the last Show me picture
    if (p && fin) { const D = cp(p.steps[p.steps.length - 1].D); return { V: D, card: ['Yes!', yesLine(p)], step: 0 }; }
    // the grid (with or without a plan: the partners are the math)
    if (s.grid) {
      const G = gridGeo(s), ok = G.ok && G.parts.length;
      const V = { look: 'grid', gs: s, taps: !!ok && !T.done, copied: T.cells.slice(), bad: T.badCell };
      if (!ok) return { V, card: ['Look at the grid and the mirror line.', ''], free: true };
      if (s.all) V.copied = G.parts.map(x => x.to.join(','));
      const n = G.groups.length, left = gi => G.parts.filter(x => G.grpOf(x.d) === gi && !T.cells.includes(x.to.join(',')));
      let gi = 0; while (gi < n && !left(gi).length) gi++;
      if (gi >= n || s.all) return { V: Object.assign(V, { done: true, taps: false }), card: ['Yes!', 'Each square has its partner.'], step: 0, free: !p };
      if (T.hint) V.hint = T.hint;
      const where = G.side === 'across' ? 'across the line' : G.side === 'right' ? 'right of the line' : G.side === 'left' ? 'left of the line' : G.side === 'below' ? 'below the line' : 'above the line';
      const half = G.side === 'right' ? 'left half' : G.side === 'left' ? 'right half' : G.side === 'below' ? 'top half' : G.side === 'above' ? 'bottom half' : 'orange half';
      if (!T.cells.length && !T.badCell) V.handAt = left(gi)[0].to;
      else if (T.badCell && T.hintAt && !T.cells.includes(T.hintAt.join(','))) V.handAt = T.hintAt;
      return { V, card: [`Step ${gi + 1} of ${n}: Tap squares to copy the ${half} ${where}.`, ''], step: gi + 1 };
    }
    const tr = p ? p.tr : null;
    if (s.shapes && s.shapes.length >= 2) {
      const V = { look: 'sort', shapes: s.shapes, taps: !T.done, st: s.shapes.map((x, i) => T.shp.includes(i) ? (tr && tr.more ? 'all' : 'yes') : T.bad.includes(i) ? 'bad' : ''), counts: !!(tr && tr.more), vert: !!(tr && tr.vert) };
      if (T.hint) V.hint = T.hint;
      if (!tr) return { V: Object.assign(V, { st: s.shapes.map((x, i) => T.shp.includes(i) ? 'all' : '') }), card: ['Tap a shape to fold it.', 'See its lines of symmetry.'], free: true };
      if (tr.mode === 'each') return { V: Object.assign(V, { st: s.shapes.map((x, i) => T.shp.includes(i) ? 'one' : '') }), card: ['Step 1 of 1: Tap each shape to draw a line of symmetry.', ''], step: 1 };
      const word = tr.more ? `more than ${p.R.more} line${p.R.more === 1 ? '' : 's'}` : tr.vert ? 'a vertical line of symmetry' : 'a line of symmetry';
      return { V, card: [`Step 1 of 1: Tap the shapes with ${word}.`, ''], step: 1 };
    }
    const sh = s.sh || 'square';
    const V = { look: 'one', sh };
    if (tr && tr.mode === 'yn') {
      Object.assign(V, { spec: p.R.spec });
      if (!T.folded) return { V: Object.assign(V, { tapMirror: true, hand: 'm' }), card: ['Step 1 of 2: Tap the dashed line to fold the shape.', ''], step: 1 };
      Object.assign(V, { res: tr.match ? 'match' : 'miss' });
      return { V, card: ['Step 2 of 2: Is it a line of symmetry?', 'Pick under the picture.'], step: 2, pick: { k: 'yn', label: p.R.wrong ? 'Do they match?' : 'Line of symmetry?', ans: tr.match ? 'Yes' : 'No', choices: ['Yes', 'No'], lab: x => x } };
    }
    // lines: tap the lines (count, draw, free)
    const S = A.shape(sh, oneBox(V, H0 || 480, ctx._trBot || 0)), tl = tryLines(S);
    const cnt = tr && tr.mode === 'lines' ? tr.n : null, nSym = S.circ ? Infinity : tl.filter(l => l.sym).length;
    V.tryL = tl.map(l => { const f = T.found.indexOf(l.i); return { i: l.i, tint: f >= 0 ? 'g' : T.tried.includes(l.i) ? 'o' : 'b', n: f >= 0 ? f + 1 : 0 }; });
    if (T.hint) V.hint = T.hint;
    if (!T.found.length && !T.tried.length && tl.length) V.hand = tl[0].i;
    if (!tr) return { V, card: ['Tap a line to fold the shape.', T.found.length ? `${plural(T.found.length, 'line')} of symmetry found.` : 'Do the 2 sides meet?'], free: true };
    if (tr.mode === 'draw') {
      if (!T.found.length) return { V, card: ['Step 1 of 2: Tap the line that folds the shape into 2 matching halves.', ''], step: 1 };
      return { V, card: ['Step 2 of 2: How many lines of symmetry?', 'Pick under the picture.'], step: 2, pick: { k: 'n', label: 'Lines', ans: String(tr.n), choices: lineChoices(tr.n).map(String), lab: x => x } };
    }
    // count: find every line (a circle: 4, then "and more"), then how many
    const need = cnt === Infinity ? 4 : nSym;
    if (T.found.length < need) return { V, card: [`Step 1 of 2: Tap each line that folds the ${sh} into 2 matching halves.`, T.found.length ? `${plural(T.found.length, 'line')} found.` : ''], step: 1 };
    if (cnt === Infinity) V.chipMore = '5, 6, 7 … and more!';
    const ch = cnt === Infinity ? [p.R.word, '4', '8'] : lineChoices(cnt).map(String);
    return { V, card: ['Step 2 of 2: How many lines of symmetry?', 'Pick under the picture.'], step: 2, pick: { k: 'n', label: 'Lines', ans: cnt === Infinity ? p.R.word : String(cnt), choices: ch, lab: x => x } };
  }
  function yesLine(p) {
    const R = p.R;
    if (p.kind === 'yn') return R.wrong ? 'The 2 parts do not match.' : R.match ? 'Yes: the halves match.' : 'No: the halves do not match.';
    if (p.kind === 'count') return R.n === Infinity ? `A circle has ${R.word} lines.` : `${plural(R.n, 'line')} of symmetry.`;
    if (p.kind === 'draw') return 'The line folds it into 2 matching halves.';
    if (p.kind === 'sort') return R.mode === 'each' ? 'A line on each shape.' : `${R.pick.join(', ')}.`;
    return R.name ? `It is a ${R.name}.` : `${plural(R.add, 'square')} copied.`;
  }
  function drawTry(ctx) {
    const s = ctx.s, fin = !!s.all || s.tr.done;
    let Y = tryView(ctx, ctx._tryH ? ctx._tryH - (ctx._tryCd ? ctx._tryCd.h : 0) : 480);
    const cd = cardSVG(Y.card, fin && !Y.free);
    // room for the hint above the card, so nothing moves when a hint comes
    cd.h += 50;
    const H = roomWH(ctx, cd.h);
    ctx._trBot = cd.h; ctx._tryH = H; ctx._tryCd = cd;
    // the shape's box depends on the height: draw again with the real one (the lines to tap stay where they are drawn)
    Y = tryView(ctx, H);
    ctx.v.box.innerHTML = svgOf(Y.V, H, cd);
    ctx._tryY = Y;
    ctx.minFs = minFsOf(); size(ctx, W, H);
  }
  // a tap on a line (Try it): a match turns green with its number; a fold that does not match turns orange, with a hint
  function tapLine(ctx, i) {
    const s = ctx.s, p = ctx._sy, T = s.tr; if (T.done || s.all) return;
    if (i === 'm') { if (p && p.tr.mode === 'yn' && !T.folded) ctx.act(() => { T.folded = true; T.hint = ''; }); return; }
    i = +i;
    const H = ctx._tryH || 480, S = A.shape(s.sh || 'square', oneBox({ look: 'one' }, H, ctx._trBot || 0)), l = A.cands(S)[i]; if (!l) return;
    if (T.found.includes(i)) return;
    if (l.sym) {
      return ctx.act(() => {
        T.found.push(i); T.hint = '';
        ctx.toast(`Yes: ${A.KIND_WORD[l.kind] || 'that fold'} matches.`);
      });
    }
    return ctx.act(() => { if (!T.tried.includes(i)) T.tried.push(i); T.hint = HINT_L; });
  }
  // a tap on a shape (Try it, a row of shapes)
  function tapShape(ctx, i) {
    const s = ctx.s, p = ctx._sy, T = s.tr; if (T.done || s.all) return;
    if (!p) return ctx.act(() => { const k = T.shp.indexOf(i); if (k >= 0) T.shp.splice(k, 1); else T.shp.push(i); });
    const tr = p.tr;
    if (tr.mode === 'each') return ctx.act(() => { if (!T.shp.includes(i)) T.shp.push(i); if (T.shp.length === s.shapes.length) { T.done = true; ctx.toast('Yes: a line on each shape'); } });
    if (tr.pick.includes(i)) return ctx.act(() => { if (!T.shp.includes(i)) T.shp.push(i); T.bad = T.bad.filter(x => x !== i); T.hint = ''; if (tr.pick.every(x => T.shp.includes(x))) { T.done = true; ctx.toast(`Yes: ${p.R.pick.join(', ')}`); } });
    return ctx.act(() => { if (!T.bad.includes(i)) T.bad.push(i); T.hint = tr.more ? 'Count its folds that match. Is it more?' : HINT_L; });
  }
  // a tap on a square (Try it, the grid): a partner turns green; any other square: a dashed "?" and a hint counted from the line
  function tapCell(ctx, k) {
    const s = ctx.s, T = s.tr; if (T.done || s.all) return;
    const G = gridGeo(s); if (!G.ok) return;
    const [c, r] = k.split(',').map(Number);
    if (s.cells.some(x => x[0] === c && x[1] === r)) return;
    const part = G.parts.find(x => x.to.join(',') === k);
    if (part) return ctx.act(() => {
      if (T.cells.includes(k)) return false;
      T.cells.push(k); T.badCell = null; T.hint = ''; T.hintAt = null;
      if (G.parts.every(x => T.cells.includes(x.to.join(',')))) { T.done = true; ctx.toast('Yes: the halves match'); }
    });
    if (T.cells.includes(k)) return;
    return ctx.act(() => { T.badCell = k; T.hint = hintCell(s, G, c, r, T); });
  }
  // "Count down from the line: 1, 2. Stop on 2." for the square to copy nearest the wrong tap (its row or column)
  function hintCell(s, G, c, r, T) {
    const todo = G.parts.filter(x => !T.cells.includes(x.to.join(',')));
    const same = todo.filter(x => s.gl === 'v' ? x.to[1] === r : s.gl === 'h' ? x.to[0] === c : true);
    const near = todo.slice().sort((p, q) => (s.gl === 'h' ? Math.abs(p.to[0] - c) - Math.abs(q.to[0] - c) : Math.abs(p.to[1] - r) - Math.abs(q.to[1] - r)));
    const x = (same.length ? same : near)[0]; if (!x) return '';
    T.hintAt = x.to;
    if (s.gl === 'd' || s.gl === 'd2') return `Count across to the line: ${x.d}. Then the same down: ${x.d}.`;
    const dir = { right: 'right', left: 'left', below: 'down', above: 'up' }[G.side];
    const seq = Array.from({ length: x.d }, (_, i) => i + 1).join(', ');
    const cnt = `Count ${dir} from the line: ${seq}. Stop on ${x.d}.`;
    return same.length ? cnt : `No orange square in this ${s.gl === 'h' ? 'column' : 'row'}. ${cnt}`;
  }

  const def = {
    key: 'symmetry', title: 'Symmetry', icon: '🦋', place: 'split', kit: 'Shapes', headH: 0, winId: 'p-symmetry', fluid: 'both', ctrlAt: 'under',
    demo,
    winW: (ctx, AW) => Math.min(AW * 0.42, 560),
    init(cfg) {
      const out = { tr: freshTr(), col: {}, rev: {} };
      const lines = { vertical: 'v', v: 'v', horizontal: 'h', h: 'h', diagonal: 'd', d: 'd', diagonal2: 'd2', d2: 'd2', antidiagonal: 'd2' };
      const gr = cfg.grid && typeof cfg.grid === 'object' ? cfg.grid : null;
      if (gr && +gr.cols > 0 && +gr.rows > 0) {
        const cols = Math.min(14, Math.round(+gr.cols)), rows = Math.min(14, Math.round(+gr.rows)), gl = lines[String(cfg.line || 'v').toLowerCase()] || 'v';
        const at = Number.isFinite(+cfg.at) && +cfg.at > 0 ? Math.round(+cfg.at) : gl === 'h' ? Math.floor(rows / 2) : Math.floor(cols / 2);
        const cells = (Array.isArray(cfg.cells) ? cfg.cells : []).filter(x => Array.isArray(x) && x.length >= 2 && x[0] >= 0 && x[1] >= 0 && x[0] < cols && x[1] < rows).map(x => [Math.round(x[0]), Math.round(x[1])]);
        return Object.assign(out, { grid: { cols, rows }, gl: (gl === 'd' || gl === 'd2') && cols !== rows ? 'v' : gl, at, cells });
      }
      const shs = Array.isArray(cfg.shapes) ? cfg.shapes.map(x => A.canon(typeof x === 'object' && x ? x.name : x)).filter(Boolean).slice(0, 6) : [];
      if (shs.length >= 2) return Object.assign(out, { shapes: shs });
      const sh = A.canon(cfg.shape) || shs[0] || 'square';
      return Object.assign(out, { sh, line: typeof cfg.line === 'string' ? cfg.line : 'vertical' });
    },
    fix(ctx) { const s = ctx.s; if (!s.tr || typeof s.tr !== 'object') s.tr = freshTr(); const f = freshTr(); Object.keys(f).forEach(k => { if (s.tr[k] == null) s.tr[k] = f[k]; }); if (!s.col) s.col = {}; if (!s.rev) s.rev = {}; },
    read: () => [],
    hasAnswer: () => true,
    controls(ctx) {
      const s = ctx.s, Y = ctx._tryY, T = s.tr;
      const pk = Y && Y.pick;
      const pick = pk ? { t: 'seg', k: 'pick', label: pk.label, val: T.picked[pk.k] != null ? String(T.picked[pk.k]) : '', opts: pk.choices.map(v => [String(v), esc(pk.lab(v))]), pick: v => def.choose(ctx, v) } : null;
      const blank = T.st === 1 && !T.done && !T.found.length && !T.tried.length && !T.folded && !T.shp.length && !T.bad.length && !T.cells.length && !T.badCell && !T.hint;
      return [pick,
        { t: 'btn', k: 'clr', label: 'Clear: start Try it again', ic: 'trash', opt: true, dis: blank, why: 'Nothing to clear yet', run: () => { s.tr = freshTr(); } }];
    },
    choose(ctx, v) {
      const s = ctx.s, p = ctx._sy, Y = ctx._tryY; if (!p || s.tr.done || !Y || !Y.pick) return false;
      const pk = Y.pick, ok = String(v) === String(pk.ans);
      if (!ok) { ctx.toast(pk.k === 'yn' ? 'Look again: do the halves land on top of each other?' : 'Look again: count the folds that match.'); return false; }
      return ctx.act(() => { s.tr.picked[pk.k] = v; s.tr.done = true; ctx.toast(`Yes: ${pk.lab(pk.ans)}`); });
    },
    // what the model shows (tools_touch_test): the shape(s) or the grid; the answer once found or shown
    shows(ctx) {
      const s = ctx.s, p = ctx._sy, out = s.grid ? [`${s.grid.cols} × ${s.grid.rows}`, String(s.cells.length)] : s.shapes ? s.shapes.slice() : [s.sh];
      if (p && ((ctx.shown && ctx.shown('s')) || s.tr.done || s.all)) out.push(yesLine(p));
      return out;
    },
    steps: () => [],
    summary: ctx => { const s = ctx.s, p = ctx._sy, Y = ctx._tryY, T = s.tr; return { kind: p ? p.kind : null, sh: s.sh, shapes: s.shapes, grid: s.grid, gl: s.gl, st: Y ? Y.step : null, done: T.done, hint: T.hint, found: T.found.slice(), tried: T.tried.slice(), folded: T.folded, shp: T.shp.slice(), bad: T.bad.slice(), cells: T.cells.slice(), badCell: T.badCell, demo: !!s.dm, free: !!(Y && Y.free), pick: Y && Y.pick ? Y.pick.k : null, choices: Y && Y.pick ? Y.pick.choices.map(String) : [], W, H: ctx._tryH || ctx._dmH }; },
    draw(ctx) {
      const s = ctx.s;
      if (s.dm && !(ctx.stp && ctx.stp.demo)) delete s.dm;
      if (s.dm) {
        const H = roomWH(ctx, 0); ctx._dmH = H;
        const svg = svgOf(s.dm, H);
        // longer words make the panel change height, and the kit draws again: the same step starts its motion again in the new size
        const key = JSON.stringify(s.dm), now = performance.now(), late = ctx._dmKey === key && ctx.hop && now - ctx._dmAt < 700;
        if (ctx._dmKey !== key) { ctx._dmKey = key; ctx._dmAt = now; }
        if (ctx._dmSvg !== svg || !ctx.svg()) {
          ctx.v.box.innerHTML = svg; ctx._dmSvg = svg;
          const st = late && ctx.stp, step = st && st.list && st.list[st.i - 1];
          if (step && step.anim) { try { ctx.hop.stop(); } catch (e) { /* */ } ctx.hop = step.anim(ctx) || null; }
        }
        ctx.minFs = minFsOf(); size(ctx, W, H); return;
      }
      ctx._dmSvg = null;
      drawTry(ctx);
    },
    parts: '[data-ln], [data-sh], [data-cell]',
    partLabel: (ctx, el) => el.getAttribute('aria-label') || 'The shape',
    getCol: (ctx, id) => (ctx.s.col || {})[id] || null,
    setCol: (ctx, id, c) => { ctx.s.col = ctx.s.col || {}; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s; if (s.dm || ctx.mode === 'show') return;
      const ln = el && el.closest && el.closest('[data-ln]'); if (ln) return tapLine(ctx, ln.dataset.ln);
      const sh = el && el.closest && el.closest('[data-sh]'); if (sh) return tapShape(ctx, +sh.dataset.sh);
      const ce = el && el.closest && el.closest('[data-cell]'); if (ce) return tapCell(ctx, ce.dataset.cell);
    },
    // taps need the kit's gestures (a tool with def.tap and no mount gets no taps)
    mount(ctx) { W1.gestures(ctx, { noRing: () => true }); },
    // where the right tap is (tests and help): an element
    tryTarget(ctx) {
      const s = ctx.s, p = ctx._sy, T = s.tr, box = ctx.v.box; if (T.done || s.all) return null;
      if (s.grid) { const G = gridGeo(s), x = G.parts.find(q => !T.cells.includes(q.to.join(','))); return x ? box.querySelector(`[data-cell="${x.to.join(',')}"]`) : null; }
      if (s.shapes && p && p.tr.pick) { const i = p.tr.pick.find(x => !T.shp.includes(x)); return i != null ? box.querySelector(`[data-sh="${i}"]`) : null; }
      if (s.shapes) return box.querySelector(`[data-sh]:not([data-done])`);
      if (p && p.tr.mode === 'yn') return T.folded ? null : box.querySelector('[data-ln="m"]');
      const S = A.shape(s.sh || 'square', oneBox({ look: 'one' }, ctx._tryH || 480, ctx._trBot || 0)), l = tryLines(S).find(x => x.sym && !T.found.includes(x.i));
      return l ? box.querySelector(`[data-ln="${l.i}"]`) : null;
    },
    help: [
      { demo: 'tap', say: 'Try it: tap a line to fold the shape. Do the 2 sides meet?', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-ln], [data-cell], [data-sh]') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'field', say: 'Show me folds one half over the line. A match turns green.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-mode="show"]') || elC(ctx, '.wy-svg svg')] }) },
    ],
    tips: ['Fold it. Do the halves land on top of each other?', 'Equal parts are not enough. They must match.', 'Count from the line. Same on both sides.', 'A circle folds through its center every way.'],
    coach: [HELPBTN],
    readProb, planOf, gridGeo,
  };
  if (window.AwsajShapeShow && AwsajShapeShow.hook) AwsajShapeShow.hook(def);      // a set-up with task: the slide's own picture (tk/shapes2d.js)
  if (window.AwsajTap) window.AwsajTap.wrap(def, null, c => !!(c.s && c.s.task), true);      // Try it by hand
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    symmetry: ['🦋 Symmetry', c => TK.open('symmetry', c)],
  });
})();
