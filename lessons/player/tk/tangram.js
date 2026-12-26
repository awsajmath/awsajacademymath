/* Kit tool: tangram (slide, turn and flip tangram pieces into an outline). The key used to open Pattern blocks with the 7
   tangram pieces and a tray (tk/patternblocks.js, set "tangram"); this file is the real tool. Tools audit 18 Dec (Tim approved
   the mockup "Build it as shown": mockups/tangram_mock.html #A #B1 #B #C #D #E #F, 38-tangram-rebuild-before-after.png). The
   drawings and the piece geometry are in tk/tangram_art.js (u = a small triangle's short side = the square's side). Set-ups:
     { k: 'tangram' }                                      the problem's words choose the plan (most set-ups are only this)
     { k: 'tangram', target: 'house', ask: 'moves', pieces: ['square', 'small triangle'], move: ['slide', 'turn'] }
        target  triangle | square | parallelogram | rectangle | house | boat | fish | sail | space | picture
        ask     sides | pieces | shape | moves | fit | cut | free
        move    the move(s) the problem needs: slide, turn, flip
        pieces  the pieces: small triangle, medium triangle, large triangle, square, parallelogram
     (outline: 'triangle' | 'square' of the old Pattern blocks set-ups: a hint only; the old outlines did not fit tangram pieces)
   The plan comes from the problem (P = probInfo: its words and its answer, readProb); a set-up's target / ask must agree:
     join   A    2 small triangles, short sides together: a big triangle (count 3 sides), or a shape with 4 sides that leans
                 (the same 2, a new way); "Make the triangle. How many pieces?": 2 pieces
     count  E    2 large triangles make the square: touch each colour, 1, 2: 2 pieces
     turnsq      make the square: the second large triangle turns (a half turn) until its square corner is at the bottom right
     house  B1 B slide the square in, turn the roof triangle until it points up, slide it on: slide, turn
     boat   D    the bottom piece leans the wrong way: turn it, still no; flip it over, it fits: flip
     fit    C    which piece fits the 3-sided space: count the space's sides, each piece's sides; turn the triangle in
     flipfit     which piece fits the 4-sided space that slants: not the triangle, not the square; the blue-green piece fits
                 only after a flip
     sail        turn the sail a half turn: its straight up side on the mast
     cut         cut the rectangle on the line from corner to corner: 2 triangles
     own         make your own picture with 4 pieces (a boat: flip, turn, slide)
   A plan is offered only when it lands on the problem's own answer; otherwise no Show me (Try it is free: the 7 pieces).
   Show me (def.demo, the shared frame): 2 to 4 steps; the pieces slide, turn and flip into the dashed outline one at a time
   (Web Animations), each with its chip and a curved arrow whose head follows the curve, a tick on each piece that lands;
   nothing moves with reduced motion. The last step has a Why line and a plain Class echo (TK.EQ.end). Answers blue, parts
   orange and green.
   Try it (mockup F), 1 to 3 steps on a step card in the picture: drag a piece into the outline (it snaps when it is close and
   the right way round), tap a piece to turn it (a quarter turn; 45° in the free tool), Flip under the picture where the
   problem needs a flip; a gentle hint when it does not fit ("Point it up. Tap the triangle to turn it."); then pick how many
   or what shape under the picture. Behind the gear: Clear. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, A = window.AwsajTanArt; if (!TK || !W1 || !A) return;
  const { NS, HELPBTN, elC, size, esc, clamp, svgPt } = TK.util;
  const { C, TC, R2, f2, RR, TX, wOf, P: PTH, polyOf, poseOf, same, cen, bbox, mat, mul, inv } = A;
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  if (!document.getElementById('tk-css-tangram')) {
    const st = document.createElement('style'); st.id = 'tk-css-tangram';
    st.textContent = `.wyt .tg-mat { fill: var(--paper, #F6F3EC); stroke: var(--line, #E5DED1); stroke-width: 2; }
.wyt .tg-t { pointer-events: none; font-family: Lexend, Andika, var(--ui, sans-serif); }
.wyt [data-tg-pop] { transform-box: fill-box; transform-origin: center; }
.wyt [data-pc] { transform-box: view-box; transform-origin: 0 0; }
.wyt [data-pc].tg-drag, .wyt [data-cut] { cursor: pointer; }
.wyt [data-pc].tg-drag { cursor: grab; touch-action: none; }
.wyt .tg-card { fill: #EEF4FF; } .wyt .tg-cardbar { fill: ${C.bl}; }
.wyt[data-tool="tangram"] [data-ck="pick"] .wy-seg button { font-size: calc(22px * var(--z)); font-weight: 800; min-width: 80px; justify-content: center; color: var(--ink); }
.wyt[data-tool="tangram"] [data-ck="pick"] .wy-seg button[aria-pressed="true"] { color: ${C.bl}; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="tangram"] .wy-mrow { flex-wrap: wrap; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="tangram"] .wy-eqn { flex-basis: auto; min-width: 0; }
.wyt[data-tool="tangram"] .tg-eq { display: inline-flex; flex-wrap: wrap; justify-content: center; max-width: 100%; align-items: center; gap: 4px 8px; font-size: calc(var(--k, 1) * 1em); }
.wyt.narrow[data-tool="tangram"] .tg-eq { font-size: calc(var(--kn, 1) * 1em); }
`;
    document.head.appendChild(st);
  }

  /* ---------------- the scenes: the pieces, their outline (slot) and where they start, in units (y down) */
  const b = 1 / R2;
  const mv = (pose, dx, dy, dr, fl) => ({ x: pose.x + (dx || 0), y: pose.y + (dy || 0), rot: pose.rot + (dr || 0), flip: fl == null ? pose.flip : fl });
  const at = (poly, dx, dy) => poly.map(p => [p[0] + dx, p[1] + dy]);
  // pc(id, kind, colour, slot corners or null, the start: f(slot pose) or a pose; o: fixed (stays put, no drag), poly (start corners))
  function pc(id, kind, col, slot, start, o) {
    const sp = slot ? poseOf(kind, slot) : null;
    const st = typeof start === 'function' ? start(sp) : start && start.length ? poseOf(kind, start) : start || sp;
    return Object.assign({ id, kind, col, slot, sp, start: st }, o || {});
  }
  const HULL = [[0, 0], [R2, 0], [R2 + b, b], [b, b]], HULL2 = [[b, 0], [R2 + b, 0], [R2, b], [0, b]];   // leans left (\), leans right (/)
  const SAIL = [[0, 0], [R2, 0], [0, -R2]];
  const FISH = [[0, -b], [b, 0], [0, b], [-b, 0]], TAIL = [[-b, 0], [-2 * b, -b], [-2 * b, b]];
  const SCN = {
    // 2 small triangles: short sides together, a big triangle
    tri2: () => [pc('g', 'S', 'green', [[-1, 0], [0, 0], [0, -1]], sp => mv(sp, -0.3, 1.2)), pc('o', 'S', 'orange', [[0, 0], [1, 0], [0, -1]], sp => mv(sp, 0.4, 1.2, 90))],
    // the same 2, a new way: a shape with 4 sides that leans (the orange one starts where it made the big triangle)
    para: () => [pc('g', 'S', 'green', [[-1, 0], [0, 0], [0, -1]], null, { fixed: true }), pc('o', 'S', 'orange', [[0, 0], [0, -1], [1, -1]], [[0, 0], [1, 0], [0, -1]])],
    // 2 large triangles make the square
    sq2: () => [pc('r', 'L', 'red', [[0, 0], [2, 0], [0, 2]], sp => mv(sp, -0.75, 0)), pc('u', 'L', 'blue', [[2, 0], [2, 2], [0, 2]], sp => mv(sp, 0.75, 0))],
    // make the square: one triangle is in; the other starts the same way round as it (its square corner top left)
    turnsq: () => [pc('r', 'L', 'red', [[0, 0], [2, 0], [0, 2]], null, { fixed: true }), pc('u', 'L', 'blue', [[2, 0], [2, 2], [0, 2]], at([[0, 0], [2, 0], [0, 2]], 2.3, 0))],
    // the house: the square, then the roof (a small triangle, its long side down)
    house: () => [pc('q', 'Q', 'yellow', [[-0.5, -1], [0.5, -1], [0.5, 0], [-0.5, 0]], sp => mv(sp, -1.15, 0.12)),
      pc('t', 'S', 'orange', [[-b, -1], [b, -1], [0, -1 - b]], sp => mv(sp, 1.2, 0.05, 180))],
    // the boat: the sail is in; the bottom space leans left, the piece leans right (it needs a flip)
    boat: () => [pc('s', 'M', 'purple', SAIL, null, { fixed: true }), pc('h', 'P', 'teal', HULL, at(HULL2, 0.3, 1.25))],
    // which piece fits the space: the fish's tail. The body (the square) is drawn; the 3 pieces wait in the tray
    fit: () => [pc('q', 'Q', 'yellow', null, at([[0, 0], [1, 0], [1, -1], [0, -1]], -1.95, 2.75)),
      pc('t', 'S', 'green', TAIL, at([[-b, 0], [b, 0], [0, -b]], 0.05, 2.62)),
      pc('p', 'P', 'teal', null, at([[0, 0], [0, -R2], [b, -R2 - b], [b, -b]], 1.25, 2.95))],
    // which piece fits the space that slants: the blue-green piece, flipped
    flipfit: () => [pc('p', 'P', 'teal', HULL, at(HULL2, -2.25, 1.4)), pc('q', 'Q', 'yellow', null, at([[0, 0], [1, 0], [1, 1], [0, 1]], 0.15, 1.3)),
      pc('t', 'S', 'green', null, at([[0, 0], [1, 0], [0, 1]], 1.55, 1.3))],
    // turn the sail: its straight up side on the mast; it starts a half turn round
    sail: () => [pc('s', 'M', 'purple', at(SAIL, 0.04, -0.04), sp => mv(sp, 1.95, 0.05, 180))],
    // cut the rectangle on the line from corner to corner
    cut: () => [pc('a', 'C', 'red', [[0, 0], [2, 0], [0, 1.3]], null), pc('c', 'C', 'blue', [[2, 0], [2, 1.3], [0, 1.3]], null)],
    // your own picture: a boat of 4 pieces (flip the bottom, turn the sail and the sun, slide the flag)
    own: () => [pc('h', 'P', 'teal', HULL, at(HULL2, 0.25, 1.15)), pc('s', 'M', 'purple', SAIL, sp => mv(sp, 2.05, 0.2, 180)),
      pc('f', 'S', 'orange', [[0, -R2], [0, -R2 - 1], [-1, -R2]], sp => mv(sp, -0.55, 1.5)),
      pc('q', 'Q', 'yellow', [[2.1, -2.45], [2.1 + b, -2.45 + b], [2.1, -2.45 + R2], [2.1 - b, -2.45 + b]], sp => mv(sp, 1.35, 0.05, 45))],
    // the free tool: the 7 pieces, a square pulled a little apart
    set7: () => {
      const k = 1 / R2, c0 = [2, 2], F = (pts, f) => { const c = cen(pts); return pts.map(p => [(p[0] + (c[0] - c0[0]) * f - c0[0]) * k, (p[1] + (c[1] - c0[1]) * f - c0[1]) * k]); };
      const o = 0.32;
      return [pc('r', 'L', 'red', null, F([[0, 0], [4, 0], [2, 2]], o)), pc('u', 'L', 'blue', null, F([[0, 0], [2, 2], [0, 4]], o)),
        pc('m', 'M', 'purple', null, F([[4, 4], [4, 2], [2, 4]], o)), pc('g', 'S', 'green', null, F([[4, 0], [4, 2], [3, 1]], o)),
        pc('q', 'Q', 'yellow', null, F([[2, 2], [3, 1], [4, 2], [3, 3]], o)), pc('o', 'S', 'orange', null, F([[2, 2], [3, 3], [1, 3]], o)),
        pc('p', 'P', 'teal', null, F([[0, 4], [1, 3], [3, 3], [2, 4]], o))];
    },
  };
  // the scenery behind (not pieces): the fish's body, the boat's hull and mast, the sea
  const BACK = {
    fit: (M, V, s) => {
      const D = FISH.map(M), e = M([0.22, -0.08]);
      let o = A.waves(M([-2.45, 0])[0], M([1.6, 0])[0], M([0, 1.25])[1]) + A.piece(D, 'yellow');
      o += `<circle cx="${f2(e[0])}" cy="${f2(e[1])}" r="${f2(Math.max(6, s * 0.09))}" fill="${A.OL}"/><circle cx="${f2(e[0] + 3)}" cy="${f2(e[1] - 3)}" r="3" fill="#fff"/>`;
      const b1 = M([1.2, -0.55]), b2 = M([1.42, -0.95]);
      o += `<circle cx="${f2(b1[0])}" cy="${f2(b1[1])}" r="9" fill="none" stroke="${C.sea}" stroke-width="4"/><circle cx="${f2(b2[0])}" cy="${f2(b2[1])}" r="6" fill="none" stroke="${C.sea}" stroke-width="4"/>`;
      const t0 = M([-2.5, 1.62]), t1 = M([2.25, 3.55]);
      o += `<path d="${RR(t0[0], t0[1], t1[0] - t0[0], t1[1] - t0[1], 16)}" fill="#fff" stroke="#E5DED1" stroke-width="3"/>`;
      return o;
    },
    flipfit: (M) => { const t0 = M([-2.6, 1.05]), t1 = M([2.85, 2.6]); return `<path d="${RR(t0[0], t0[1], t1[0] - t0[0], t1[1] - t0[1], 16)}" fill="#fff" stroke="#E5DED1" stroke-width="3"/>`; },
    boat: (M) => A.waves(M([-0.7, 0])[0], M([2.9, 0])[0], M([0, b + 0.22])[1]),
    own: (M) => A.waves(M([-1.6, 0])[0], M([3.0, 0])[0], M([0, b + 0.2])[1]),
    sail: (M) => {
      const hull = [[-0.4, 0.04], [1.85, 0.04], [1.5, 0.62], [-0.05, 0.62]].map(M), m0 = M([-0.1, -1.75]), m1 = M([0, 0.04]);
      return A.waves(M([-0.9, 0])[0], M([2.6, 0])[0], M([0, 0.82])[1]) + `<path d="${PTH(hull)}" fill="#E8524A" stroke="${A.OL}" stroke-width="4" stroke-linejoin="round"/><path d="${RR(m0[0], m0[1], m1[0] - m0[0], m1[1] - m0[1], 2)}" fill="#7A4A24" stroke="${A.OL}" stroke-width="3"/>`;
    },
  };
  // a scene's own room: every piece where it starts and where it lands, and the scenery
  const EXTRA = { fit: [[-2.5, -1], [2.3, 3.6]], flipfit: [[-2.6, 0], [2.85, 2.65]], sail: [[-0.9, -1.8], [2.6, 0.9]], boat: [[-0.7, -1.5], [2.9, 0.95]], own: [[-1.6, -2.5]], cut: [[-0.4, -0.3], [2.4, 1.6]] };
  const scCache = {};
  function scene(name) {
    if (scCache[name]) return scCache[name];
    const pcs = SCN[name](), pts = [];
    pcs.forEach(p => { if (p.slot) pts.push(...p.slot); if (p.start) pts.push(...polyOf(p.kind, p.start)); });
    (EXTRA[name] || []).forEach(q => pts.push(q));
    const bb = bbox(pts);
    return (scCache[name] = { name, pcs, bb, by: Object.fromEntries(pcs.map(p => [p.id, p])) });
  }

  /* ---------------- reading the problem */
  const norm = t => String(t || '').replace(/[’‘`]/g, "'").replace(/[“”]/g, '"').replace(/\s+/g, ' ').trim();
  // the answer as written: the cell's .answer, or the answer slide's own answer (.aval, .a)
  function answerText(P) {
    if (P && typeof P.answer === 'string') return norm(P.answer).replace(/^Answer:\s*/i, '');
    try {
      const el = TK.probEl && TK.probEl(); if (!el || !P || norm(TK.textOf(el)) !== norm(P.text)) return '';
      // the cell's own answer; an exit ticket keeps it beside its one cell
      const sec = el.closest && el.closest('section'), one = sec && sec.querySelectorAll('.wcell, .acell, .ccell, .ecell, .ylist > li').length <= 1;
      const a = el.querySelector('.answer, .aval, .a') || (one ? sec.querySelector('.answer') : null);
      return a ? norm(a.textContent).replace(/^Answer:\s*/i, '') : '';
    } catch (e) { return ''; }
  }
  const NUMW = { one: 1, two: 2, three: 3, four: 4 };
  const numIn = t => { const m = String(t).match(/\b(\d+|one|two|three|four)\b/i); return m ? (/\d/.test(m[1]) ? +m[1] : NUMW[m[1].toLowerCase()]) : null; };
  const has = (t, re) => re.test(t);
  // the plan for this problem: { kind, ... } or null
  function readProb(s, P) {
    const raw = norm(P && P.text), at = answerText(P), t = raw.replace(/★/g, ' ');
    // the answer: the cell's, else what follows the question on an answer slide
    const A2 = at || '';
    const tgt = s.target || '', ask = s.ask || '', agree = (...ok) => !tgt || ok.includes(tgt);
    // the house: slide the square, turn the triangle
    if (/\bmake the house\b/i.test(t) && /\bslide\b/i.test(t) && /\bturn\b/i.test(t)) {
      if (!agree('house')) return null;
      if (A2 && !(/\bslide\b/i.test(A2) && /\bturn\b/i.test(A2))) return null;
      return { kind: 'house', sc: 'house', t };
    }
    // the boat: flip the shape
    if (/\bmake the boat\b/i.test(t) && /\bflip\b/i.test(t)) {
      if (!agree('boat')) return null;
      if (A2 && !/\bflip/i.test(A2)) return null;
      return { kind: 'boat', sc: 'boat', t };
    }
    // make the square: which way must the triangle go? (turn it)
    if (/\bmake the square\b/i.test(t) && /\bwhich way\b/i.test(t)) {
      if (!agree('square')) return null;
      if (A2 && !/\bturn\b/i.test(A2)) return null;
      if (A2 && /\bsquare corner\b/i.test(A2) && !/\bbottom right\b/i.test(A2)) return null;
      return { kind: 'turnsq', sc: 'turnsq', t };
    }
    // turn the sail
    if (/\bturn the sail\b/i.test(t)) {
      if (!agree('sail', 'boat')) return null;
      if (A2 && !/\bturn\b/i.test(A2)) return null;
      if (A2 && /\bquarter turn\b/i.test(A2)) return null;
      return { kind: 'sail', sc: 'sail', t, half: !A2 || /\bhalf turn\b/i.test(A2) };
    }
    // the piece that fits, after a flip (the blue-green piece)
    if (/\bpiece that fits\b|\bwhich piece fits\b/i.test(t) && /\bflip\b/i.test(t + ' ' + A2) && (!A2 || /\bblue-green\b|\bparallelogram\b/i.test(A2))) {
      if (!agree('space', 'parallelogram')) return null;
      if (A2 && !/\bflip/i.test(A2)) return null;
      return { kind: 'flipfit', sc: 'flipfit', t };
    }
    // which piece (shape) fits the space: the triangle, turned
    if (/\b(?:which (?:piece|shape) fits the space|(?:piece|shape) that fits the space)\b/i.test(t)) {
      if (!agree('space', 'fish', 'triangle')) return null;
      if (!A2 && tgt !== 'space') return null;
      if (A2 && (!/\btriangle\b/i.test(A2) || /\b(?:square|circle|rectangle) (?:fits|slot)\b/i.test(A2))) return null;
      return { kind: 'fit', sc: 'fit', t };
    }
    // cut the rectangle on the line: 2 triangles
    if (/\bcut (?:the rectangle )?on the line\b/i.test(t) && (/\brectangle\b/i.test(t) || tgt === 'rectangle')) {
      if (!agree('rectangle')) return null;
      if (!A2 ? tgt !== 'rectangle' : !/\b(?:2|two) triangles\b/i.test(A2)) return null;
      return { kind: 'cut', sc: 'cut', t };
    }
    // your own picture: say how each shape moved
    if (/\bmake your own picture\b/i.test(t)) {
      if (!agree('picture')) return null;
      if (A2 && !/\b(?:turned|slid|flipped|slide|turn|flip)\b/i.test(A2)) return null;
      return { kind: 'own', sc: 'own', t };
    }
    // how many pieces: the square (2 large triangles) or the triangle (2 small ones)
    if (/\bhow many pieces\b|\bcount the pieces\b/i.test(t)) {
      const sq = /\bsquare\b/i.test(t), tri = /\btriangle\b/i.test(t);
      if (sq === tri) return null;
      if (!agree(sq ? 'square' : 'triangle')) return null;
      // the answer says 2; with no written answer (a Check slide) the set-up's 2 pieces say it
      const n = A2 ? numIn(A2) : (s.pieces && s.pieces.length === 2 && s.ask === 'pieces' ? 2 : null); if (n !== 2) return null;
      return { kind: 'count', sc: sq ? 'sq2' : 'tri2', t, sq };
    }
    // the 2 triangles: a new shape with 3 sides (a big triangle), or the shape they make
    if (/\b(?:use the 2 triangles|2 triangles make|the shape the 2 triangles make)\b/i.test(t) && (/\b3 sides\b/i.test(t) || /\bshape the 2 triangles make\b/i.test(t))) {
      if (!agree('triangle')) return null;
      if (!A2 || !/\btriangle\b/i.test(A2)) return null;
      return { kind: 'join', sc: 'tri2', t, which: /\bshape the 2 triangles make\b/i.test(t) };
    }
    // one more way: a shape with 4 sides (it leans)
    if (/\bmake a shape with 4 sides\b/i.test(t) && /\bone more way\b|\bnew way\b|\banother way\b/i.test(t)) {
      if (!agree('parallelogram')) return null;
      if (A2 && !/\b4 sides\b/i.test(A2)) return null;
      return { kind: 'para', sc: 'para', t };
    }
    void ask; return null;
  }

  /* ---------------- the pictures (440 wide in the middle of W, H high) */
  const DW0 = 440;
  let W = DW0;
  const X0 = () => (W - DW0) / 2;
  const grp = (id, inner, o = {}) => inner ? `<g data-id="${id}"${o.pop ? ' data-tg-pop="1"' : ''}${o.seq != null ? ` data-seq="${o.seq}"` : ''}${o.now ? ' data-now="1"' : ''} pointer-events="none">${inner}</g>` : '';
  // the scene's place: as big as it fits above the bottom band (the readout), never bigger than 150 px a unit
  function layout(name, H, bot) {
    const S = scene(name), bb = S.bb, top = 24, low = H - (bot || 0) - 84, pad = 0.3;
    // a wide room: the scene may use its width (the card and the hint stay in the middle 440)
    const bw = bb.x1 - bb.x0 + 2 * pad, bh = bb.y1 - bb.y0 + 2 * pad, s = Math.min(150, Math.max(404, W - 40) / bw, (low - top) / bh);
    const ox = W / 2 - s * (bb.x0 + bb.x1) / 2, oy = top + (low - top) / 2 - s * (bb.y0 + bb.y1) / 2;
    return { s, ox, oy, M: p => [ox + s * p[0], oy + s * p[1]], U: q => [(q[0] - ox) / s, (q[1] - oy) / s], low };
  }
  // a pose's matrix in pixels (fx: the flip, part way)
  const pxMat = (L, pose, fx) => { const m = mat(pose, fx); return [L.s * m[0], L.s * m[1], L.s * m[2], L.s * m[3], L.ox + L.s * m[4], L.oy + L.s * m[5]]; };
  const poseNow = (V, p) => (V.pos && V.pos[p.id]) || p.start;
  const shown = (V, p) => !V.only || V.only.includes(p.id);
  // a point near a piece: its centre, moved dx, dy pixels
  const near = (L, V, id, dx, dy) => { const S = scene(V.sc), p = S.by[id]; const c = L.M(cen(polyOf(p.kind, poseNow(V, p)))); return [c[0] + (dx || 0), c[1] + (dy || 0)]; };
  const ptOf = (L, V, a) => a.id ? near(L, V, a.id, a.dx, a.dy) : (() => { const q = L.M(a.u); return [q[0] + (a.dx || 0), q[1] + (a.dy || 0)]; })();
  function drawScene(V, H, bot, tryM) {
    const S = scene(V.sc), L = layout(V.sc, H, bot), M = L.M, x0 = X0();
    let g = '';
    if (BACK[V.sc]) g += `<g pointer-events="none">${BACK[V.sc](M, V, L.s)}</g>`;
    // the outline: the slots (dashed, a soft fill); a slot that a piece does not fit yet: orange stripes
    const slots = S.pcs.filter(p => p.slot && !V.noSlots && !(p.fixed && !V.slotFixed));
    if (slots.length) {
      let o = '';
      slots.forEach(p => { const q = p.slot.map(M); o += V.gap === p.id ? A.gapSlot(q) : A.slot(q, V.hiSlot === p.id ? { fill: '#FFF1E2', c: C.ord } : {}); });
      g += `<g pointer-events="none">${o}</g>`;
    }
    // the pieces: fixed ones in place, the others where they are now (each its own group: Show me moves it, Try it drags it)
    S.pcs.forEach(p => {
      if (!shown(V, p)) return;
      const pose = p.fixed ? p.sp : poseNow(V, p), q = polyOf(p.kind, pose).map(M);
      const lit = V.glow === p.id ? A.glow(q) : '';
      const drag = tryM && !p.fixed && !(V.locked || []).includes(p.id) && !V.noDrag;
      g += `<g data-pc="${p.id}" data-id="pc-${p.id}"${drag ? ` class="tg-drag" aria-label="The ${A.NAME[p.kind]}: drag it, tap to turn it"` : ' pointer-events="none"'}>${lit}${A.piece(q, p.col)}${V.door && p.id === V.door ? door(q) : ''}</g>`;
    });
    // the cut line (Try it: it takes a tap)
    if (V.cutLine) {
      const a = M([2, 0]), c = M([0, 1.3]);
      g += V.cutTap ? `<g data-cut="1" aria-label="The dashed line: tap to cut"><line x1="${f2(a[0])}" y1="${f2(a[1])}" x2="${f2(c[0])}" y2="${f2(c[1])}" stroke="#9CC4FF" stroke-width="24" stroke-linecap="round" opacity=".55"/><line x1="${f2(a[0])}" y1="${f2(a[1])}" x2="${f2(c[0])}" y2="${f2(c[1])}" stroke="${C.ink}" stroke-width="6" stroke-dasharray="16 11" stroke-linecap="round"/><line x1="${f2(a[0])}" y1="${f2(a[1])}" x2="${f2(c[0])}" y2="${f2(c[1])}" stroke="transparent" stroke-width="44"/></g>`
        : grp('cutl', `<line x1="${f2(a[0])}" y1="${f2(a[1])}" x2="${f2(c[0])}" y2="${f2(c[1])}" stroke="${C.paper}" stroke-width="13" stroke-linecap="round"/><line x1="${f2(a[0])}" y1="${f2(a[1])}" x2="${f2(c[0])}" y2="${f2(c[1])}" stroke="${C.ink}" stroke-width="6" stroke-dasharray="16 11" stroke-linecap="round"/>`);
    }
    if (V.rectLine) { const q = [[0, 0], [2, 0], [2, 1.3], [0, 1.3]].map(M); g += grp('rect', `<path d="${PTH(q)}" fill="none" stroke="#9C9085" stroke-width="4" stroke-dasharray="9 8" stroke-linejoin="round"/>`); }
    // the moves: arrows (a slide: a curved arrow; a turn: an arc round the piece), drawn as the piece moves
    (V.arrows || []).forEach((a, i) => {
      if (a.k === 'turn') { const c = a.id ? near(L, V, a.id) : M(a.u), r = Math.max(34, L.s * (a.r || 0.85)); g += grp('arr' + i, A.arcArrow(c[0], c[1], r, a.a0, a.a1, { w: 6, head: 18 }), { now: true, seq: a.seq }); }
      else { const p0 = M(a.from), p1 = M(a.to); g += grp('arr' + i, A.arrow(p0[0], p0[1], p1[0], p1[1], { w: 6, head: 18, bend: a.bend == null ? 40 : a.bend, c: a.c || C.bl }), { now: true, seq: a.seq }); }
    });
    (V.chips || []).forEach((c, i) => { const q = ptOf(L, V, c); g += grp('chip' + i, A.moveChip(clamp(q[0], 48, W - 48), clamp(q[1], 24, H - 24), c.mv, W > 620 ? { sz: 27, h: 44 } : {}), { pop: true, seq: c.seq }); });
    (V.labels || []).forEach((c, i) => { const q = ptOf(L, V, c); g += grp('lab' + i, TX(q[0], q[1], c.t, { sz: c.sz || (W > 620 ? 23 : 18), c: c.c || C.mut, w: c.w || 800, halo: '#fff' }), { seq: c.seq }); });
    (V.nums || []).forEach((n, i) => { const q = ptOf(L, V, n); g += grp('num' + i, A.numDot(q[0], q[1], String(n.n), n.c || C.bl, n.r || 19), { pop: true, seq: n.seq != null ? n.seq : i }); });
    (V.crosses || []).forEach((c, i) => { const q = ptOf(L, V, c); g += grp('x' + i, A.cross(q[0], q[1], 17), { pop: true, seq: c.seq }); });
    (V.ticks || []).forEach((id, i) => { const q = near(L, V, id, 0, 0); g += grp('tk-' + id, A.tick(q[0], q[1], Math.min(22, Math.max(15, L.s * 0.17))), { pop: true, seq: (V.tickSeq || {})[id] != null ? V.tickSeq[id] : i }); });
    if (V.hand) { const q = ptOf(L, V, V.hand); g += `<g data-id="hand" pointer-events="none">${A.hand(q[0] + 6, q[1] + 4, 0.6, -12)}</g>`; }
    if (V.boxes) g += boxesG(V, L, H, bot);
    const yb = H - (bot || 0) - 40;
    if (V.ro) g += grp('ro', A.readout(x0 + 220, yb, V.ro, { sz: wOf(V.ro, 30) > 300 ? 24 : 28, h: 52 }), { pop: true });
    return g;
  }
  // a door on the house (drawn on the square, not a piece)
  function door(q) { const bb = bbox(q), w = (bb.x1 - bb.x0) * 0.3, h = (bb.y1 - bb.y0) * 0.43, x = (bb.x0 + bb.x1) / 2 - w / 2 + 4, y = bb.y1 - h; return `<path d="${RR(x, y, w, h, 8)}" fill="#E8901C" stroke="${A.OL}" stroke-width="4"/><circle cx="${f2(x + w * 0.76)}" cy="${f2(y + h * 0.52)}" r="3.5" fill="${A.OL}"/>`; }
  // the boat's 2 small tries under the sea: turn (no), flip (yes)
  function boxesG(V, L, H, bot) {
    const x0 = X0(), top = L.M([0, b + 0.42])[1], hh = clamp(H - (bot || 0) - 16 - top, 90, 150), k = Math.min(0.5 * L.s, (hh - 52) / b, 150 / (R2 + b)) || 40;
    let o = '';
    const one = (X, lab, ok) => {
      let s = `<path d="${RR(X, top, 196, hh, 14)}" fill="#fff" stroke="#E5DED1" stroke-width="3"/>`;
      const mw = (R2 + b) * k, ox = X + 98 - mw / 2, oy = top + 16 + (hh - 52 - b * k) / 2, Mm = p => [ox + p[0] * k, oy + p[1] * k];
      const sl = HULL.map(Mm);
      if (!ok) { const pp = HULL2.map(Mm); s += A.gapSlot(sl) + `<path d="${PTH(pp)}" fill="${TC.teal.f}" fill-opacity=".9"/><path d="${PTH(pp)}" fill="none" ${A.SK(1, 4)}/>`; s += A.cross(X + 176, top + 18, 15); }
      else { s += A.piece(sl, 'teal', { w: 4 }) + A.tick(X + 176, top + 18, 15); }
      s += TX(X + 98, top + hh - 18, lab, { sz: W > 620 ? 26 : 19, c: ok ? C.gnd : C.ord, w: 800 });
      return s;
    };
    o += one(x0 + 18, 'turn: no', false) + one(x0 + 226, 'flip: yes', true);
    return grp('boxes', o, { pop: true });
  }
  // the hint pill (Try it) above the card
  const hintG = (t, H, bot) => { if (!t) return ''; const fs = wOf(t, 17) > 380 ? 15 : 17, w = Math.min(430, wOf(t, fs) + 40), y = H - (bot || 0) + 25; return grp('hint', A.pill(X0() + DW0 / 2, y, w, t, fs)); };
  // the step card at the bottom of the picture (Try it): a hand, the step's words and a line under them
  function cardSVG(card, done) {
    if (!card || !(card[0] || card[1])) return { h: 0, g: () => '' };
    const f1 = 20, f2s = 18, max = DW0 - 16 - 66 - 12;
    const wrap = (t, fs) => { const ws = String(t).split(' '), out = []; let cur = ''; ws.forEach(wd => { if (wOf((cur + ' ' + wd).trim(), fs) > max && cur) { out.push(cur); cur = wd; } else cur = (cur + ' ' + wd).trim(); }); if (cur) out.push(cur); return out; };
    const L1 = card[0] ? wrap(card[0], f1) : [], L2 = card[1] ? wrap(card[1], f2s) : [], h = 22 + L1.length * f1 * 1.3 + L2.length * f2s * 1.3;
    return { h: h + 14, g: Hh => {
      const x = X0() + 8, w = DW0 - 16, tx = x + 66, y = Hh - h - 8;
      let g = `<rect class="tg-card" x="${f2(x)}" y="${f2(y)}" width="${w}" height="${f2(h)}" rx="12" pointer-events="none"/><rect class="tg-cardbar" x="${f2(x)}" y="${f2(y)}" width="6" height="${f2(h)}" rx="3" pointer-events="none"/>`;
      const cr = 21, ccx = x + 14 + cr;
      g += `<circle cx="${f2(ccx)}" cy="${f2(y + h / 2)}" r="${cr}" fill="${C.bl}" pointer-events="none"/>`;
      g += done ? TX(ccx, y + h / 2 + 1, '✓', { sz: 24, c: '#fff' }) : `<g pointer-events="none">${A.hand(ccx - 4, y + h / 2 - 13, 0.21, 0, { skin: '#fff', skinD: '#D5E2F4', line: '#fff', cuff: '#FFD34D', shine: C.bl })}</g>`;
      let yy = y + 11;
      L1.forEach(t => { g += TX(tx, yy + f1 * 0.65, t, { sz: f1, a: 'start', w: 700, c: done ? C.bl : C.ink }); yy += f1 * 1.3; });
      L2.forEach(t => { g += TX(tx, yy + f2s * 0.65, t, { sz: f2s, a: 'start', w: done ? 800 : 700, c: done ? C.bk : C.bl }); yy += f2s * 1.3; });
      return g;
    } };
  }
  const ARIA = { tri2: '2 small triangles and a triangle outline', para: '2 small triangles', sq2: '2 large triangles and a square outline', turnsq: '2 large triangles and a square', house: 'A house outline, a square and a triangle', boat: 'A boat: the sail and the bottom piece', fit: 'A fish with a space and 3 pieces', flipfit: 'A space that slants and 3 pieces', sail: 'A boat and its sail', cut: 'A rectangle cut on the line', own: '4 pieces and a boat', set7: 'The 7 tangram pieces' };
  function svgOf(V, H, card, tryM) {
    A.ids('tg');
    const cd = card || { h: 0, g: () => '' };
    const body = drawScene(V, H, cd.h, tryM);
    return `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${esc(ARIA[V.sc] || 'Tangram pieces')}"><rect class="tg-mat" x="4" y="3" width="${W - 8}" height="${H - 6}" rx="16"/>${body}${hintG(V.hint, H, cd.h)}${cd.g(H)}</svg>`;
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

  /* ---------------- animation: each piece that moved goes from where it was along its moves (slide: along a gentle curve;
     turn: round its centre; flip: over, through edge-on), one piece after another; then the new parts pop or fade in */
  const looks = h => h.replace(/\s(?:x|y|cx|cy|x1|x2|y1|y2|d|transform|width|height|r|rx|ry|font-size|points)="[^"]*"/g, '');
  const sigOf = html => { const d = document.createElement('div'); d.innerHTML = html; const o = {}; d.querySelectorAll('[data-id]').forEach(el => { o[el.dataset.id] = looks(el.outerHTML); }); return o; };
  const MOVE_MS = 900;
  // where a piece is part way (k 0 to 1) along its moves: each move takes its share of the time; what no move covers changes all the way
  function along(p0, p1, moves, k) {
    const n = moves.length || 1, comp = { slide: ['x', 'y'], turn: ['rot'], flip: ['fx'] };
    const v0 = { x: p0.x, y: p0.y, rot: p0.rot, fx: p0.flip ? -1 : 1 }, v1 = { x: p1.x, y: p1.y, rot: p1.rot, fx: p1.flip ? -1 : 1 }, out = {};
    const done = new Set(); moves.forEach(m => (comp[m] || []).forEach(c => done.add(c)));
    ['x', 'y', 'rot', 'fx'].forEach(c => {
      const i = moves.findIndex(m => (comp[m] || []).includes(c));
      let t = k;
      if (i >= 0) t = clamp(k * n - i, 0, 1);
      const e = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
      out[c] = v0[c] + (v1[c] - v0[c]) * e;
    });
    // a slide arcs a little (up, then down)
    const si = moves.indexOf('slide');
    if (si >= 0) { const t = clamp(k * n - si, 0, 1), d = Math.hypot(v1.x - v0.x, v1.y - v0.y); out.y -= Math.sin(Math.PI * t) * Math.min(0.35, d * 0.18); }
    return { x: out.x, y: out.y, rot: out.rot, fx: out.fx };
  }
  function animate(ctx, prev, cur, H) {
    const svg = ctx.svg && ctx.svg(); if (!svg || RMQ() || !Element.prototype.animate) return null;
    const an = [], go = (el, kf, o) => { try { an.push(el.animate(kf, Object.assign({ duration: 420, easing: 'cubic-bezier(.3,.7,.25,1)', fill: 'backwards' }, o))); } catch (e) { /* no animation */ } };
    const S = scene(cur.sc), L = layout(cur.sc, H, 0);
    let t0 = 0;
    // the pieces that moved, in their order
    const moved = S.pcs.filter(p => !p.fixed && prev.sc === cur.sc && JSON.stringify(poseNow(prev, p)) !== JSON.stringify(poseNow(cur, p)) && shown(cur, p) && shown(prev, p));
    moved.sort((a, c) => ((cur.seq || {})[a.id] || 0) - ((cur.seq || {})[c.id] || 0));
    const slot0 = {};
    moved.forEach((p, i) => {
      const el = svg.querySelector(`[data-pc="${p.id}"]`); if (!el) return;
      const p0 = poseNow(prev, p), p1 = poseNow(cur, p), ms = (cur.mv || {})[p.id] || ['slide'], n = 18;
      const end = inv(pxMat(L, p1)), dur = MOVE_MS * Math.max(1, ms.length) * 0.75;
      const kf = Array.from({ length: n + 1 }, (_, j) => { const q = along(p0, p1, ms, j / n), m = mul(pxMat(L, { x: q.x, y: q.y, rot: q.rot }, q.fx), end); return { transform: `matrix(${m.map(v => f2(v)).join(',')})`, offset: j / n }; });
      const delay = t0;
      go(el, kf, { duration: dur, delay, easing: 'linear', fill: 'backwards' });
      slot0[p.id] = { delay, dur };
      t0 += dur + 120;
    });
    // the new parts: arrows as their piece moves, then chips, ticks, numbers, the readout one by one
    const sig = sigOf(svgOf(prev, H));
    const STAG = 300;
    svg.querySelectorAll('[data-id]').forEach(el => {
      const id = el.dataset.id; if (/^pc-/.test(id)) return;
      const w = sig[id]; if (w && w === looks(el.outerHTML)) return;
      const seq = el.dataset.seq != null ? +el.dataset.seq : 0;
      const delay = el.hasAttribute('data-now') ? (moved[seq] && slot0[moved[seq].id] ? slot0[moved[seq].id].delay : 0) : t0 + 60 + seq * STAG + (id === 'ro' || id === 'boxes' ? 260 : 0);
      if (el.hasAttribute('data-tg-pop')) go(el, [{ opacity: 0, transform: 'scale(.6)' }, { opacity: 1, transform: 'scale(1.08)', offset: 0.65 }, { opacity: 1, transform: 'scale(1)' }], { delay, duration: 380 });
      else go(el, [{ opacity: w ? 0.3 : 0 }, { opacity: 1 }], { delay, duration: 420 });
    });
    return { stop: () => { an.forEach(x => { try { x.finish(); } catch (e) { /* */ } }); } };
  }

  /* ---------------- the plans (Show me) */
  const Aa = x => `<span class="dm-a">${esc(x)}</span>`, Oo = x => `<span class="dm-o">${esc(x)}</span>`, Gg = x => `<span class="dm-g">${esc(x)}</span>`;
  const cp = (V, o) => Object.assign(JSON.parse(JSON.stringify(V)), o || {});
  const slotPose = (sc, id) => scene(sc).by[id].sp, startPose = (sc, id) => scene(sc).by[id].start;
  const cOf = (sc, id, which) => { const p = scene(sc).by[id]; return cen(polyOf(p.kind, which === 'start' ? p.start : p.sp)); };
  // the outline's sides, numbered round the outside (blue dots just outside each side's middle)
  function sideDots(poly, seqFrom, c) {
    const m = cen(poly);
    return poly.map((p, i) => { const q = poly[(i + 1) % poly.length], mid = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], dx = mid[0] - m[0], dy = mid[1] - m[1], l = Math.hypot(dx, dy) || 1; return { u: mid, dx: dx / l * 30, dy: dy / l * 30, n: i + 1, seq: (seqFrom || 0) + i, c }; });
  }
  // the big triangle's sides 1, 2, 3: the bottom first, then left and right
  const TRI_OUT = [[-1, 0], [1, 0], [0, -1]];
  function planJoin(R) {
    const sc = 'tri2', V = { sc }, st = [];
    const both = { g: slotPose(sc, 'g'), o: slotPose(sc, 'o') };
    if (R.kind === 'count') {
      st.push({ say: 'Make the triangle with 2 tangram pieces. Where does each one go?', D: cp(V) });
      st.push({ say: `The ${Gg('green')} one slides in. The ${Oo('orange')} one turns, then slides in.`, D: cp(V, { pos: both, mv: { g: ['slide'], o: ['turn', 'slide'] }, seq: { g: 0, o: 1 }, ticks: ['g', 'o'], arrows: [{ k: 'slide', from: cOf(sc, 'g', 'start'), to: cOf(sc, 'g'), bend: -30, seq: 0 }, { k: 'slide', from: cOf(sc, 'o', 'start'), to: cOf(sc, 'o'), bend: 30, seq: 1 }], chips: [{ id: 'g', dx: -78, dy: 34, mv: 'slide', seq: 0 }, { id: 'o', dx: 84, dy: 34, mv: 'turn', seq: 1 }] }) });
      st.push({ say: `Touch each color. Count: 1, 2. ${Aa('2 pieces')}.` + TK.EQ.end('Every piece has its own color, so we count colors.', 'Each color is 1 piece. 1, 2.'),
        D: cp(V, { pos: both, ticks: [], nums: [{ id: 'g', n: 1, dx: -6, dy: 8, r: 22 }, { id: 'o', n: 2, dx: 6, dy: 8, r: 22 }], hand: { id: 'o', dx: 30, dy: 30 }, ro: '2 pieces' }) });
      return { kind: 'count', steps: st, eq: on => `How many pieces?${TK.EQ.a('2', on)}`, tr: { mode: 'build', pick: { k: 'n', label: 'Pieces', ans: '2', choices: ['1', '2', '3'] }, ask: 'How many pieces?' } };
    }
    st.push({ say: R.which ? 'Put the 2 triangles together. The short sides meet.' : 'Use the 2 small triangles. Put the short sides together.', D: cp(V) });
    st.push({ say: `The ${Gg('green')} one slides in. The ${Oo('orange')} one turns, then slides in.`, D: cp(V, { pos: both, mv: { g: ['slide'], o: ['turn', 'slide'] }, seq: { g: 0, o: 1 }, ticks: ['g', 'o'], arrows: [{ k: 'slide', from: cOf(sc, 'g', 'start'), to: cOf(sc, 'g'), bend: -30, seq: 0 }, { k: 'slide', from: cOf(sc, 'o', 'start'), to: cOf(sc, 'o'), bend: 30, seq: 1 }], chips: [{ id: 'g', dx: -78, dy: 34, mv: 'slide', seq: 0 }, { id: 'o', dx: 84, dy: 34, mv: 'turn', seq: 1 }] }) });
    const word = R.which ? 'big triangle' : 'triangle';
    st.push({ say: `The ${Gg('green')} and ${Oo('orange')} triangles join. Count the sides: 1, 2, 3. A ${Aa('big triangle')}.` + TK.EQ.end('The short sides meet. 3 sides outside.', '2 triangles join. 3 sides. A triangle.'),
      D: cp(V, { pos: both, ticks: ['g', 'o'], nums: sideDots(TRI_OUT, 0).map((d, i) => i === 0 ? Object.assign(d, { dy: 34 }) : d), ro: '3 sides' }) });
    return { kind: 'join', steps: st, eq: on => `${R.which ? 'They make:' : 'New shape:'}${TK.EQ.a(word, on)}`, tr: { mode: 'build', pick: { k: 'shape', label: 'Shape', ans: 'triangle', choices: ['triangle', 'square', 'rectangle'] }, ask: 'What shape did you make?' } };
  }
  function planPara() {
    const sc = 'para', V = { sc }, st = [], to = slotPose(sc, 'o');
    st.push({ say: 'These 2 triangles made a big triangle. Find a new way to put them together.', D: cp(V, { ticks: ['g'], noSlots: true }) });
    st.push({ say: `Turn the ${Oo('orange')} triangle a quarter turn. Slide it up.`, D: cp(V, { pos: { o: to }, mv: { o: ['turn', 'slide'] }, arrows: [{ k: 'turn', u: cOf(sc, 'o', 'start'), r: 0.6, a0: -150, a1: -60, seq: 0 }], chips: [{ id: 'o', dx: 70, dy: -40, mv: 'turn', seq: 0 }], ticks: ['g', 'o'], noSlots: true }) });
    const out = [[-1, 0], [0, 0], [1, -1], [0, -1]];
    st.push({ say: `Count the sides: 1, 2, 3, 4. It leans. ${Aa('4 sides')}.` + TK.EQ.end('Same 2 pieces, a new way. Count the sides.', 'Same pieces. New shape. 4 sides.'),
      D: cp(V, { pos: { o: to }, ticks: ['g', 'o'], nums: sideDots(out, 0), noSlots: true, ro: '4 sides' }) });
    return { kind: 'para', steps: st, eq: on => `New shape:${TK.EQ.a('4 sides', on)}`, tr: { mode: 'build', pick: { k: 'n', label: 'Sides', ans: '4', choices: ['3', '4', '5'] }, ask: 'How many sides?' } };
  }
  function planCountSq() {
    const sc = 'sq2', V = { sc }, st = [], both = { r: slotPose(sc, 'r'), u: slotPose(sc, 'u') };
    st.push({ say: 'Look at the square. The dashed line shows where 2 pieces join.', D: cp(V) });
    st.push({ say: `The ${Oo('red')} piece slides in. The ${Gg('blue')} piece slides in.`, D: cp(V, { pos: both, mv: { r: ['slide'], u: ['slide'] }, seq: { r: 0, u: 1 }, ticks: ['r', 'u'], chips: [{ id: 'r', dx: -40, dy: -50, mv: 'slide', seq: 0 }, { id: 'u', dx: 40, dy: 50, mv: 'slide', seq: 1 }] }) });
    st.push({ say: `Touch each color. Count: 1, 2. ${Aa('2 pieces')}.` + TK.EQ.end('Every piece has its own color, so we count colors.', 'Each color is 1 piece. 1, 2.'),
      D: cp(V, { pos: both, nums: [{ id: 'r', n: 1, dx: -8, dy: -8, r: 24 }, { id: 'u', n: 2, dx: 8, dy: 8, r: 24 }], hand: { id: 'u', dx: 34, dy: 34 }, ro: '2 pieces' }) });
    return { kind: 'count', steps: st, eq: on => `How many pieces?${TK.EQ.a('2', on)}`, tr: { mode: 'build', pick: { k: 'n', label: 'Pieces', ans: '2', choices: ['1', '2', '3'] }, ask: 'How many pieces?' } };
  }
  function planTurnSq() {
    const sc = 'turnsq', V = { sc }, st = [], s0 = startPose(sc, 'u'), turned = mv(s0, 0.3, 0.3, 180), to = slotPose(sc, 'u');
    st.push({ say: `One triangle is in. The space has its ${Oo('square corner')} at the bottom right.`, D: cp(V, { hiSlot: 'u', labels: [{ u: [2, 2], dx: -24, dy: -24, t: '◢', c: C.ord, sz: 26 }] }) });
    st.push({ say: `Turn the ${Gg('blue')} triangle a half turn. Its square corner goes to the bottom right.`, D: cp(V, { hiSlot: 'u', pos: { u: turned }, mv: { u: ['turn'] }, arrows: [{ k: 'turn', id: 'u', r: 1.05, a0: -120, a1: 60, seq: 0 }], chips: [{ id: 'u', dx: 0, dy: -110, mv: 'turn', seq: 0 }] }) });
    st.push({ say: `Slide it in. It fits: a square. ${Aa('Turn it')}.` + TK.EQ.end('A turn moves the square corner around.', 'I turn it. Now it fits.'),
      D: cp(V, { pos: { u: to }, mv: { u: ['slide'] }, ticks: ['u'], chips: [{ u: [2.3, 1.0], dx: 50, dy: 0, mv: 'turn' }], ro: 'turn it' }) });
    return { kind: 'turnsq', steps: st, eq: on => `Which way?${TK.EQ.a('turn', on)}`, tr: { mode: 'build', ask: '' } };
  }
  function planHouse() {
    const sc = 'house', V = { sc }, st = [], q1 = slotPose(sc, 'q'), t0 = startPose(sc, 't'), tUp = mv(t0, 0, 0, -180), t1 = slotPose(sc, 't');
    st.push({ say: `${Gg('Slide')} the square into the bottom space.`, D: cp(V, { pos: { q: q1 }, mv: { q: ['slide'] }, ticks: ['q'], arrows: [{ k: 'slide', from: cOf(sc, 'q', 'start'), to: cOf(sc, 'q'), bend: 30, seq: 0 }], chips: [{ id: 'q', dx: 0, dy: 48, mv: 'slide', seq: 0, under: true }] }), first: true });
    // the first step shows the square in already: start Show me from the pieces where they start
    st[0].D0 = cp(V);
    st.push({ say: `${Oo('Turn')} the triangle until it points up.`, D: cp(V, { pos: { q: q1, t: tUp }, mv: { t: ['turn'] }, ticks: ['q'], arrows: [{ k: 'turn', id: 't', r: 0.85, a0: 70, a1: -60, seq: 0 }], chips: [{ id: 't', dx: 10, dy: -96, mv: 'turn', seq: 0 }] }) });
    st.push({ say: `It slides onto the roof. Moves: ${Aa('slide, turn')}.` + TK.EQ.end('The shape stays the same. Only its place changes.', 'I slide it. I turn it.'),
      D: cp(V, { pos: { q: q1, t: t1 }, mv: { t: ['slide'] }, ticks: ['q', 't'], door: 'q', chips: [{ id: 'q', dx: -100, dy: 6, mv: 'slide' }, { id: 't', dx: 100, dy: -14, mv: 'turn' }], ro: 'slide, turn' }) });
    return { kind: 'house', steps: st, eq: on => `Moves:${TK.EQ.a('slide, turn', on)}`, tr: { mode: 'build', ask: '' } };
  }
  function planBoat() {
    const sc = 'boat', V = { sc }, st = [], h0 = startPose(sc, 'h'), h1 = slotPose(sc, 'h');
    // the piece over the space, turned a half turn: it still leans the wrong way
    const over = { x: h1.x, y: h1.y, rot: h0.rot + 180, flip: h0.flip };
    st.push({ say: 'The sail is in. The bottom space leans the other way.', D: cp(V) });
    st.push({ say: `Slide it over and ${Oo('turn')} it: it still does not fit.`, D: cp(V, { pos: { h: over }, mv: { h: ['slide', 'turn'] }, gap: 'h', arrows: [{ k: 'slide', from: cen(polyOf('P', h0)), to: [h1.x, h1.y], bend: -40, seq: 0 }], crosses: [{ id: 'h', dx: 0, dy: 52 }], chips: [{ id: 'h', dx: 120, dy: 10, mv: 'turn' }] }) });
    st.push({ say: `${Gg('Flip')} it over: it fits. ${Aa('Flip')}.` + TK.EQ.end('A flip shows the other way around. Same piece.', 'I flip it. Now it fits.'),
      D: cp(V, { pos: { h: h1 }, mv: { h: ['flip'] }, ticks: ['s', 'h'], chips: [{ id: 'h', dx: 124, dy: -36, mv: 'flip' }], boxes: true }) });
    return { kind: 'boat', steps: st, eq: on => `Turn or flip?${TK.EQ.a('flip', on)}`, tr: { mode: 'build', flip: true, ask: '' } };
  }
  function planFit() {
    const sc = 'fit', V = { sc }, st = [], t1 = slotPose(sc, 't');
    const gapDots = sideDots(TAIL, 0, C.ord).map(d => Object.assign(d, { r: 17 }));
    st.push({ say: `The space has ${Oo('3 sides')}: 1, 2, 3.`, D: cp(V, { hiSlot: 't', nums: gapDots }) });
    const labs = [{ id: 'q', dy: 72, t: '4 sides', seq: 0 }, { id: 't', dy: 56, t: '3 sides', c: C.gnd, seq: 1 }, { id: 'p', dy: 94, t: '4 sides', seq: 2 }];
    st.push({ say: `Count each piece: 4 sides, ${Gg('3 sides')}, 4 sides.`, D: cp(V, { hiSlot: 't', labels: labs, crosses: [{ id: 'q', dx: 40, dy: -42, seq: 0 }, { id: 'p', dx: 40, dy: -70, seq: 2 }] }) });
    st.push({ say: `The ${Gg('triangle')} has 3 sides too. Turn it in: ${Aa('triangle')}.` + TK.EQ.end('Count the sides of the space first.', 'The space has 3 sides. Triangle fits.'),
      D: cp(V, { pos: { t: t1 }, mv: { t: ['turn', 'slide'] }, glow: 't', ticks: ['t'], labels: labs.filter(l => l.id !== 't'), crosses: [{ id: 'q', dx: 40, dy: -42 }, { id: 'p', dx: 40, dy: -70 }], arrows: [{ k: 'slide', from: cOf(sc, 't', 'start'), to: cOf(sc, 't'), bend: -46, seq: 0 }], chips: [{ u: cOf(sc, 't', 'start'), dx: 0, dy: 6, mv: 'turn', seq: 0 }], ro: 'triangle' }) });
    return { kind: 'fit', steps: st, eq: on => `Which piece fits?${TK.EQ.a('triangle', on)}`, tr: { mode: 'build', ask: '', wrong: 'Count the sides of the space: 3.' } };
  }
  function planFlipFit() {
    const sc = 'flipfit', V = { sc }, st = [], p0 = startPose(sc, 'p'), p1 = slotPose(sc, 'p');
    const over = { x: p1.x, y: p1.y, rot: p0.rot + 180, flip: p0.flip };
    st.push({ say: `The space has ${Oo('4 sides')}. It slants to the left.`, D: cp(V, { hiSlot: 'p', nums: sideDots(HULL, 0, C.ord).map(d => Object.assign(d, { r: 16 })) }) });
    st.push({ say: 'The triangle has 3 sides: no. The square does not slant: no.', D: cp(V, { hiSlot: 'p', crosses: [{ id: 't', dx: 30, dy: -34, seq: 0 }, { id: 'q', dx: 34, dy: -38, seq: 1 }] }) });
    st.push({ say: `The ${Gg('blue-green')} piece has 4 sides. Slide it in and turn it: still no.`, D: cp(V, { pos: { p: over }, mv: { p: ['slide', 'turn'] }, gap: 'p', crosses: [{ id: 't', dx: 30, dy: -34 }, { id: 'q', dx: 34, dy: -38 }, { id: 'p', dx: 0, dy: -52 }], arrows: [{ k: 'slide', from: cen(polyOf('P', p0)), to: [p1.x, p1.y], bend: -40, seq: 0 }], chips: [{ id: 'p', dx: 128, dy: 0, mv: 'turn' }] }) });
    st.push({ say: `${Gg('Flip')} it over: it fits. The ${Aa('blue-green piece')}.` + TK.EQ.end('A flip makes it slant the other way.', 'Turn: no. Flip: yes. It fits.'),
      D: cp(V, { pos: { p: p1 }, mv: { p: ['flip'] }, ticks: ['p'], crosses: [{ id: 't', dx: 30, dy: -34 }, { id: 'q', dx: 34, dy: -38 }], chips: [{ id: 'p', dx: 128, dy: 0, mv: 'flip' }], ro: 'blue-green piece' }) });
    return { kind: 'flipfit', steps: st, eq: on => `Which piece?${TK.EQ.a('blue-green', on)}`, tr: { mode: 'build', flip: true, ask: '', wrong: 'The space has 4 sides, and it slants.' } };
  }
  function planSail() {
    const sc = 'sail', V = { sc }, st = [], s0 = startPose(sc, 's'), turned = mv(s0, 0, 0, 180), s1 = slotPose(sc, 's');
    st.push({ say: `The sail space: its ${Oo('straight up side')} is on the mast.`, D: cp(V, { hiSlot: 's' }) });
    st.push({ say: `${Oo('Turn')} the triangle a half turn.`, D: cp(V, { hiSlot: 's', pos: { s: turned }, mv: { s: ['turn'] }, arrows: [{ k: 'turn', id: 's', r: 0.95, a0: -130, a1: 50, seq: 0 }], chips: [{ id: 's', dx: 0, dy: -104, mv: 'turn', seq: 0 }] }) });
    st.push({ say: `It slides on. Its straight up side is on the mast. ${Aa('A half turn')}.` + TK.EQ.end('Turn a little, check, turn again.', 'I turn it. Now it fits.'),
      D: cp(V, { pos: { s: s1 }, mv: { s: ['slide'] }, ticks: ['s'], chips: [{ id: 's', dx: 116, dy: -10, mv: 'turn' }], ro: 'a half turn' }) });
    return { kind: 'sail', steps: st, eq: on => `Turn it:${TK.EQ.a('half turn', on)}`, tr: { mode: 'build', ask: '' } };
  }
  function planCut() {
    const sc = 'cut', V = { sc }, st = [], a0 = slotPose(sc, 'a'), c0 = slotPose(sc, 'c'), a1 = mv(a0, -0.32, -0.24), c1 = mv(c0, 0.32, 0.24);
    st.push({ say: 'The rectangle has a line from corner to corner. Cut on the line.', D: cp(V, { noSlots: true, cutLine: true }) });
    st.push({ say: `${Gg('Slide')} the 2 parts apart.`, D: cp(V, { noSlots: true, rectLine: true, pos: { a: a1, c: c1 }, mv: { a: ['slide'], c: ['slide'] }, seq: { a: 0, c: 1 }, chips: [{ id: 'a', dx: -70, dy: -54, mv: 'slide', seq: 0 }, { id: 'c', dx: 70, dy: 54, mv: 'slide', seq: 1 }] }) });
    const A3 = polyOf('C', a1), C3 = polyOf('C', c1);
    st.push({ say: `Each part has 3 sides. ${Aa('2 triangles')}.` + TK.EQ.end('Each part has 3 sides.', 'Cut on the line. 2 triangles.'),
      D: cp(V, { noSlots: true, rectLine: true, pos: { a: a1, c: c1 }, nums: sideDots(A3, 0).map(d => Object.assign(d, { r: 15, dx: d.dx * 0.8, dy: d.dy * 0.8 })).concat(sideDots(C3, 3).map(d => Object.assign(d, { r: 15, dx: d.dx * 0.8, dy: d.dy * 0.8, c: C.bl }))), ro: '2 triangles' }) });
    return { kind: 'cut', steps: st, eq: on => `You make:${TK.EQ.a('2 triangles', on)}`, tr: { mode: 'cut', pick: { k: 'shape', label: 'Shapes', ans: 'triangles', choices: ['triangles', 'squares', 'rectangles'] } } };
  }
  function planOwn() {
    const sc = 'own', V = { sc }, st = [], P1 = id => slotPose(sc, id);
    st.push({ say: 'Pick 4 pieces. Make a boat. Say each move.', D: cp(V) });
    st.push({ say: `${Gg('Flip')} the bottom piece. ${Oo('Turn')} the sail.`, D: cp(V, { pos: { h: P1('h'), s: P1('s') }, mv: { h: ['flip', 'slide'], s: ['turn', 'slide'] }, seq: { h: 0, s: 1 }, ticks: ['h', 's'], chips: [{ id: 'h', dx: 116, dy: 10, mv: 'flip', seq: 0 }, { id: 's', dx: 96, dy: -6, mv: 'turn', seq: 1 }] }) });
    st.push({ say: `${Gg('Slide')} the flag. ${Oo('Turn')} the sun. Moves: ${Aa('slide, turn, flip')}.` + TK.EQ.end('Each move keeps the piece the same.', 'I slide. I turn. I flip.'),
      D: cp(V, { pos: { h: P1('h'), s: P1('s'), f: P1('f'), q: P1('q') }, mv: { f: ['slide'], q: ['slide', 'turn'] }, seq: { f: 0, q: 1 }, ticks: ['h', 's', 'f', 'q'], chips: [{ id: 'f', dx: -74, dy: -6, mv: 'slide' }, { id: 'q', dx: -76, dy: 26, mv: 'turn' }, { id: 'h', dx: 116, dy: 10, mv: 'flip' }], ro: 'slide, turn, flip' }) });
    return { kind: 'own', steps: st, eq: on => `Moves:${TK.EQ.a('slide, turn, flip', on)}`, tr: { mode: 'free', sc: 'own' } };
  }
  function planOf(s, P) {
    const R = readProb(s, P); if (!R) return null;
    const p = R.kind === 'join' || (R.kind === 'count' && !R.sq) ? planJoin(R) : R.kind === 'count' ? planCountSq() : R.kind === 'para' ? planPara() : R.kind === 'turnsq' ? planTurnSq()
      : R.kind === 'house' ? planHouse() : R.kind === 'boat' ? planBoat() : R.kind === 'fit' ? planFit() : R.kind === 'flipfit' ? planFlipFit() : R.kind === 'sail' ? planSail()
        : R.kind === 'cut' ? planCut() : R.kind === 'own' ? planOwn() : null;
    if (!p) return null;
    p.R = R; p.sc = R.sc; return p;
  }
  // the house: the first step's picture moves from where the pieces start (D0)
  const frameSteps = list => list.map((x, i) => {
    const j = JSON.stringify(x.D), prev = i ? list[i - 1].D : x.D0 || null;
    return { say: x.say, run: S => { S.dm = JSON.parse(j); }, anim: prev ? ctx => animate(ctx, prev, x.D, ctx._dmH || 480) : null };
  });
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    try { ctx._P = P; } catch (e) { /* the problem as read (tests) */ }
    let p = null; try { p = planOf(S0, P); } catch (e) { p = null; }
    try { ctx._tg = p; } catch (e) { /* */ }
    if (!p || p.steps.length < 2 || p.steps.length > 6 || p.steps.some(x => /NaN|undefined|Infinity/.test(x.say))) { try { ctx._tg = null; } catch (e) { /* */ } return null; }
    return {
      kind: p.kind, steps: frameSteps(p.steps), tr: p.tr,
      eq: done => {
        const tryM = ctx.mode === 'try', s = ctx.s || S0, on = done || (tryM && (!!s.all || !!(s.tr && s.tr.done)));
        const h = p.eq(on), len = h.replace(/<[^>]+>/g, '').length + (on ? 0 : 3), k = len > 19 ? Math.max(0.6, 19 / len) : 1, kn = len > 14 ? Math.max(0.55, 14 / len) : 1;
        return `<span class="tg-eq" style="--k:${k.toFixed(2)};--kn:${kn.toFixed(2)}">${h}</span>`;
      },
    };
  }

  /* ---------------- Try it */
  const freshTr = () => ({ pos: {}, land: {}, done: false, hint: '', picked: {}, cut: false, last: null });
  // the hints when a piece is the right one but the wrong way round
  const TURN_HINT = { house: 'Point it up. Tap the triangle to turn it.', tri2: 'Turn it so the short sides meet. Tap it to turn it.', para: 'Make it lean. Tap the triangle to turn it.',
    turnsq: 'Its square corner goes at the bottom right. Tap it to turn it.', fit: 'Point it at the fish. Tap the triangle to turn it.', sail: 'Its straight up side goes on the mast. Tap it to turn it.',
    sq2: 'Turn it to fit the corner. Tap it to turn it.', boat: 'It leans the wrong way. Press Flip.', flipfit: 'It leans the wrong way. Press Flip.' };
  // what Try it uses: the plan's scene and its pieces, or the free tool (the 7 pieces)
  function trySpec(ctx) {
    const p = ctx._tg;
    if (p && p.tr && p.tr.mode !== 'free') return { sc: p.sc, plan: p, step: p.tr.flip ? 90 : 90, flip: !!p.tr.flip };
    return { sc: p && p.tr && p.tr.sc ? p.tr.sc : 'set7', plan: null, free: true, step: 45, flip: true };
  }
  const trPose = (ctx, sp, pcx) => (ctx.s.tr.pos[pcx.id]) || pcx.start;
  // the slots a piece fits (same kind or the same outline), free ones first
  function fitSlot(ctx, sp, pcx, pose) {
    const S = scene(sp.sc), T = ctx.s.tr, poly = polyOf(pcx.kind, pose), c = cen(poly);
    let best = null;
    S.pcs.forEach(q => {
      if (!q.slot || q.fixed) return;
      const takenBy = Object.keys(T.land).find(k => T.land[k] === q.id && k !== pcx.id); if (takenBy) return;
      const sc = cen(q.slot), d = Math.hypot(sc[0] - c[0], sc[1] - c[1]);
      const shifted = poly.map(pt => [pt[0] + sc[0] - c[0], pt[1] + sc[1] - c[1]]);
      const fits = same(shifted, q.slot, 0.03);
      if (!best || d < best.d) best = { q, d, fits };
    });
    return best;
  }
  // what Try it draws now: { V, card, step, pick, free }
  function tryView(ctx) {
    const s = ctx.s, T = s.tr, sp = trySpec(ctx), S = scene(sp.sc), p = sp.plan, fin = !!s.all || T.done;
    if (p && fin) { const D = cp(p.steps[p.steps.length - 1].D); return { V: D, card: ['Yes!', yesLine(p)], step: 0 }; }
    const pos = {}; S.pcs.forEach(q => { if (!q.fixed) pos[q.id] = trPose(ctx, sp, q); });
    const V = { sc: sp.sc, pos, ticks: Object.keys(T.land), locked: p ? Object.keys(T.land) : [] };
    if (T.hint) V.hint = T.hint;
    if (sp.free) return { V: Object.assign(V, { noSlots: true, ticks: [] }), card: [sp.sc === 'own' ? 'Make your own picture. Say each move.' : 'Drag the pieces. Tap a piece to turn it.', sp.sc === 'own' ? 'Slide, turn, flip.' : 'Flip turns a piece over.'], free: true };
    // cut: tap the line, then what shapes
    if (p.tr.mode === 'cut') {
      if (!T.cut) return { V: Object.assign(V, { noSlots: true, cutLine: true, cutTap: true, noDrag: true, ticks: [] }), card: ['Step 1 of 2: Tap the dashed line to cut the rectangle.', ''], step: 1 };
      const a1 = mv(slotPose(sp.sc, 'a'), -0.32, -0.24), c1 = mv(slotPose(sp.sc, 'c'), 0.32, 0.24);
      return { V: Object.assign(V, { noSlots: true, rectLine: true, pos: { a: a1, c: c1 }, noDrag: true, ticks: [] }), card: ['Step 2 of 2: What shapes did you make?', 'Pick under the picture.'], step: 2, pick: p.tr.pick };
    }
    // build: drag the pieces in, one step for each piece (at most 2), then the question
    const need = S.pcs.filter(q => q.slot && !q.fixed), left = need.filter(q => !T.land[q.id] && !Object.values(T.land).includes(q.id));
    const nSteps = Math.min(2, need.length) + (p.tr.pick ? 1 : 0);
    if (left.length) {
      const k = need.length - left.length, stepN = need.length > 1 ? Math.min(k, 1) + 1 : 1;
      const msg = {
        house: k ? 'Drag the triangle onto the roof. Tap it to turn it.' : 'Drag the square into the house.',
        tri2: 'Drag the 2 triangles into the outline. Tap a piece to turn it.', sq2: 'Drag the 2 triangles into the square.',
        para: 'Move the orange triangle. Make a shape with 4 sides.', turnsq: 'Turn the blue triangle. Drag it into the space.',
        boat: 'Flip the bottom piece. Drag it into the space.', fit: 'Drag the piece that fits into the space.',
        flipfit: 'Drag the piece that fits. Flip it.', sail: 'Tap the triangle to turn it. Drag it onto the sail.' }[sp.sc] || 'Drag each piece into the outline.';
      if (!Object.keys(T.land).length && !T.hint && !T.last && !/fit$/.test(sp.sc)) { const q = left[0], c = cen(polyOf(q.kind, pos[q.id] || q.start)); V.hand = { u: c, dx: 8, dy: 6 }; }
      return { V, card: [`Step ${stepN} of ${nSteps}: ${msg}`, sp.flip ? 'Flip is under the picture.' : ''], step: stepN };
    }
    if (p.tr.pick) return { V, card: [`Step ${nSteps} of ${nSteps}: ${p.tr.ask}`, 'Pick under the picture.'], step: nSteps, pick: p.tr.pick };
    return { V, card: ['Yes!', yesLine(p)], step: 0 };
  }
  function yesLine(p) {
    const k = p.kind;
    return k === 'house' ? 'Slide the square. Turn the triangle.' : k === 'boat' ? 'Flip it over. Now it fits.' : k === 'turnsq' ? 'Turn it: a square.' : k === 'fit' ? 'The triangle fits the space.'
      : k === 'flipfit' ? 'The blue-green piece, flipped.' : k === 'sail' ? 'A half turn. It fits.' : k === 'cut' ? '2 triangles.' : k === 'own' ? 'Slide, turn, flip.' : k === 'para' ? '4 sides. It leans.'
        : k === 'count' ? '2 pieces.' : 'A big triangle: 3 sides.';
  }
  function drawTry(ctx) {
    const s = ctx.s, fin = !!s.all || s.tr.done;
    let Y = tryView(ctx);
    const cd = cardSVG(Y.card, fin && !Y.free);
    cd.h += 50;    // room for the hint above the card, so nothing moves when a hint comes
    const H = roomWH(ctx, cd.h);
    ctx._trBot = cd.h; ctx._tryH = H; ctx._tryCd = cd;
    Y = tryView(ctx);
    ctx.v.box.innerHTML = svgOf(Y.V, H, cd, true);
    ctx._tryY = Y;
    ctx.minFs = minFsOf(); size(ctx, W, H);
  }
  const L_try = ctx => layout(trySpec(ctx).sc, ctx._tryH || 480, ctx._trBot || 0);
  // a piece dropped at a new place (units): it snaps into a slot it fits when it is close; else it stays, with a hint
  function placePiece(ctx, id, pose, why) {
    const s = ctx.s, T = s.tr, sp = trySpec(ctx), S = scene(sp.sc), q = S.by[id]; if (!q || q.fixed) return;
    if (T.land[id] && sp.plan) return;
    // keep it on the mat
    const bb = S.bb; pose = Object.assign({}, pose, { x: clamp(pose.x, bb.x0 - 0.4, bb.x1 + 0.4), y: clamp(pose.y, bb.y0 - 0.4, bb.y1 + 0.4) });
    return ctx.act(() => {
      T.last = id; T.hint = ''; T.pos[id] = pose; delete T.land[id];
      if (sp.free) return;
      const f = fitSlot(ctx, sp, q, pose);
      if (f && f.fits && f.d < 0.6) {
        T.pos[id] = Object.assign({}, f.q.sp); T.land[id] = f.q.id;
        const need = S.pcs.filter(x => x.slot && !x.fixed);
        if (need.every(x => Object.values(T.land).includes(x.id))) { if (!sp.plan.tr.pick) { T.done = true; ctx.toast('Yes: it fits'); } else ctx.toast('It fits'); }
        else ctx.toast('It fits');
        return;
      }
      // close to a space: the right piece the wrong way round, or a piece that cannot fit
      if (f && f.d < 1.1 && why !== 'turn') {
        const kindOk = f.q.kind === q.kind;
        T.hint = kindOk ? (TURN_HINT[sp.sc] || 'Tap it to turn it.') : (sp.plan.tr.wrong || 'That piece does not fit. Try another one.');
        if (kindOk && sp.flip && !(sp.plan.tr.flip && pose.flip !== f.q.sp.flip) && TURN_HINT[sp.sc] && /Flip/.test(TURN_HINT[sp.sc])) T.hint = 'Tap it to turn it.';
      }
    });
  }
  function turnPiece(ctx, id) {
    const s = ctx.s, T = s.tr, sp = trySpec(ctx), q = scene(sp.sc).by[id]; if (!q || q.fixed || (T.land[id] && sp.plan)) return;
    const p0 = trPose(ctx, sp, q);
    return placePiece(ctx, id, Object.assign({}, p0, { rot: ((p0.rot || 0) + sp.step) % 360 }), 'turn');
  }
  function flipPiece(ctx, id) {
    const s = ctx.s, T = s.tr, sp = trySpec(ctx), S = scene(sp.sc);
    const q = (id && S.by[id]) || S.by[T.last] || S.pcs.find(x => !x.fixed && x.kind === 'P' && !T.land[x.id]) || S.pcs.find(x => !x.fixed && !T.land[x.id]);
    if (!q || q.fixed || (T.land[q.id] && sp.plan)) return false;
    const p0 = trPose(ctx, sp, q);
    placePiece(ctx, q.id, Object.assign({}, p0, { flip: !p0.flip }), 'flip');
    return true;
  }
  function tapCut(ctx) {
    const s = ctx.s, T = s.tr, p = ctx._tg; if (!p || p.tr.mode !== 'cut' || T.cut || T.done || s.all) return;
    ctx.act(() => { T.cut = true; T.hint = ''; ctx.toast('Cut: 2 parts'); });
  }

  const def = {
    key: 'tangram', title: 'Tangram', icon: '◩', place: 'split', kit: 'Shapes', headH: 0, winId: 'p-tangram', fluid: 'both', ctrlAt: 'under',
    demo,
    winW: (ctx, AW) => Math.min(AW * 0.42, 560),
    init(cfg) {
      const out = { tr: freshTr(), col: {}, rev: {} };
      const T = ['triangle', 'square', 'parallelogram', 'rectangle', 'house', 'boat', 'fish', 'sail', 'space', 'picture'];
      if (T.includes(cfg.target)) out.target = cfg.target;
      if (['sides', 'pieces', 'shape', 'moves', 'fit', 'cut', 'free'].includes(cfg.ask)) out.ask = cfg.ask;
      const ms = [].concat(cfg.move || []).filter(x => ['slide', 'turn', 'flip'].includes(x)); if (ms.length) out.move = ms;
      if (Array.isArray(cfg.pieces)) out.pieces = cfg.pieces.map(x => String(typeof x === 'object' && x ? x.k || x.name : x)).slice(0, 7);
      return out;
    },
    fix(ctx) { const s = ctx.s; if (!s.tr || typeof s.tr !== 'object') s.tr = freshTr(); const f = freshTr(); Object.keys(f).forEach(k => { if (s.tr[k] == null) s.tr[k] = f[k]; }); if (!s.col) s.col = {}; if (!s.rev) s.rev = {}; },
    read: () => [],
    hasAnswer: () => true,
    controls(ctx) {
      const s = ctx.s, Y = ctx._tryY, T = s.tr, sp = trySpec(ctx);
      const pk = Y && Y.pick;
      const pick = pk ? { t: 'seg', k: 'pick', label: pk.label, val: T.picked[pk.k] != null ? String(T.picked[pk.k]) : '', opts: pk.choices.map(v => [String(v), esc(String(v))]), pick: v => def.choose(ctx, v) } : null;
      const canFlip = sp.flip && !(s.dm) && !T.done && !s.all && !(Y && Y.pick) && !(sp.plan && sp.plan.tr.mode === 'cut');
      const blank = !Object.keys(T.pos).length && !T.done && !T.hint && !T.cut && !Object.keys(T.picked).length;
      return [pick,
        canFlip ? { t: 'btn', k: 'flip', label: 'Flip the piece over', html: 'Flip', run: () => { if (!flipPiece(ctx)) return false; } } : null,
        { t: 'btn', k: 'clr', label: 'Clear: start Try it again', ic: 'trash', opt: true, dis: blank, why: 'Nothing to clear yet', run: () => { s.tr = freshTr(); } }];
    },
    choose(ctx, v) {
      const s = ctx.s, p = ctx._tg, Y = ctx._tryY; if (!p || s.tr.done || !Y || !Y.pick) return false;
      const pk = Y.pick, ok = String(v) === String(pk.ans);
      if (!ok) { ctx.toast(pk.k === 'n' ? 'Look again: touch each one and count.' : 'Look again: count the sides.'); return false; }
      return ctx.act(() => { s.tr.picked[pk.k] = v; s.tr.done = true; ctx.toast(`Yes: ${pk.ans}`); });
    },
    // what the model shows (tools_touch_test): the pieces; the answer once found or shown
    shows(ctx) {
      const s = ctx.s, p = ctx._tg, sp = trySpec(ctx), out = scene(sp.sc).pcs.map(q => A.NAME[q.kind]);
      if (p && ((ctx.shown && ctx.shown('s')) || s.tr.done || s.all)) out.push(yesLine(p));
      return out;
    },
    steps: () => [],
    summary: ctx => { const s = ctx.s, p = ctx._tg, Y = ctx._tryY, T = s.tr, sp = trySpec(ctx); return { kind: p ? p.kind : null, sc: sp.sc, st: Y ? Y.step : null, done: T.done, hint: T.hint, land: Object.assign({}, T.land), pos: JSON.parse(JSON.stringify(T.pos)), cut: T.cut, demo: !!s.dm, free: !!(Y && Y.free), pick: Y && Y.pick ? Y.pick.k : null, choices: Y && Y.pick ? Y.pick.choices.map(String) : [], flip: sp.flip, W, H: ctx._tryH || ctx._dmH }; },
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
    parts: '[data-pc].tg-drag, [data-cut]',
    partLabel: (ctx, el) => el.getAttribute('aria-label') || 'A piece',
    getCol: (ctx, id) => (ctx.s.col || {})[id] || null,
    setCol: (ctx, id, c) => { ctx.s.col = ctx.s.col || {}; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s; if (s.dm || ctx.mode === 'show' || s.tr.done || s.all) return;
      const cu = el && el.closest && el.closest('[data-cut]'); if (cu) return tapCut(ctx);
      const pe = el && el.closest && el.closest('[data-pc].tg-drag'); if (pe) return turnPiece(ctx, pe.dataset.pc);
    },
    // drag a piece (the kit's gestures: a press that moves); a press that does not move is a tap (turn it)
    mount(ctx) {
      ctx.v.box.addEventListener('pointerdown', e => { try { if (ctx.svg()) ctx._p0 = svgPt(ctx.svg(), e); } catch (er) { ctx._p0 = null; } });
      W1.gestures(ctx, {
        grab: el => { const g = el && el.closest && el.closest('[data-pc].tg-drag'); if (!g || ctx.s.dm || ctx.mode === 'show' || ctx.s.tr.done || ctx.s.all) return null; return { id: g.dataset.pc, p0: ctx._p0, el: g }; },
        lift: (ref, on) => { if (ref.el && ref.el.isConnected) { if (on && ref.el.parentNode) ref.el.parentNode.appendChild(ref.el); } },
        over: (ref, p) => { if (!ref.p0 || !ref.el || !ref.el.isConnected) return { text: '' }; ref.el.style.transform = `translate(${f2(p[0] - ref.p0[0])}px, ${f2(p[1] - ref.p0[1])}px)`; return { text: '' }; },
        drop: (ref, p) => {
          if (ref.el) ref.el.style.transform = '';
          if (!ref.p0) return ctx.draw();
          const sp = trySpec(ctx), q = scene(sp.sc).by[ref.id], L = L_try(ctx), p0 = trPose(ctx, sp, q);
          const d = [(p[0] - ref.p0[0]) / L.s, (p[1] - ref.p0[1]) / L.s];
          if (Math.hypot(d[0], d[1]) < 0.02) return ctx.draw();
          placePiece(ctx, ref.id, Object.assign({}, p0, { x: p0.x + d[0], y: p0.y + d[1] }), 'drag');
        },
        noRing: () => true,
      });
    },
    // where the right move is (tests and help): the piece, how to turn / flip it, and where it goes (pixels on the picture)
    tryTarget(ctx) {
      const s = ctx.s, T = s.tr, sp = trySpec(ctx), p = sp.plan; if (!p || T.done || s.all) return null;
      if (p.tr.mode === 'cut') return T.cut ? null : { cut: true, el: ctx.v.box.querySelector('[data-cut]') };
      const S = scene(sp.sc), L = L_try(ctx), q = S.pcs.find(x => x.slot && !x.fixed && !T.land[x.id]); if (!q) return null;
      const p0 = trPose(ctx, sp, q), want = q.sp;
      const turns = ((((want.rot - p0.rot) % 360) + 360) % 360) / sp.step;
      return { id: q.id, from: L.M(cen(polyOf(q.kind, p0))), to: L.M(cen(q.slot)), flip: !!want.flip !== !!p0.flip, turns, el: ctx.v.box.querySelector(`[data-pc="${q.id}"]`) };
    },
    help: [
      { demo: 'drag', say: 'Try it: drag a piece into the outline. Tap a piece to turn it.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-pc].tg-drag') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'field', say: 'Show me slides, turns and flips each piece into the outline.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-mode="show"]') || elC(ctx, '.wy-svg svg')] }) },
    ],
    tips: ['Count the sides of the space first.', 'Slide, turn or flip: the piece stays the same.', 'Turn a little, check, turn again.', 'A flip shows the other way around.'],
    coach: [HELPBTN],
    readProb, planOf, scene, layout,
  };
  if (window.AwsajShapeShow && AwsajShapeShow.hook) AwsajShapeShow.hook(def);      // a set-up with task: the slide's own picture (tk/shapes2d.js)
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    tangram: (window.LESSON_TOOLS_EXTRA && window.LESSON_TOOLS_EXTRA.tangram) || ['◩ Tangram', c => TK.open('tangram', c)],
  });
})();
