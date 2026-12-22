/* Kit tool: patternblocks (Pattern blocks; set "tangram" = the same tool with the 7 tangram pieces; the key tangram opens the
   Tangram tool now, tk/tangram.js, tools audit 18 Dec). Set-up keys as before:
   { k: 'patternblocks', pieces: ['triangle', 'square'] (or { k, rot }), set: 'blocks' | 'tangram', outline: 'hexagon' |
   'triangle' | 'square' | 'rectangle' (a shape to fill), big: true (a bigger outline), hideCount: true (how many blocks is ?) }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag a block from the tray onto the mat; drag a block to move it
   (a corner snaps to a near corner); drag it back onto the tray to take it away; drag the white circle above the picked
   block to turn it. Tap a block in the tray = add one; tap a block = pick it (tap it again = turn it); tap the count (top
   right of the mat) = show or hide how many. Under the picture, for the picked block: Turn, Copy (Flip on a tangram), Take
   away. Behind the gear: Blocks | Tangram, a shape to fill (None, Hexagon, Big triangle, Square, Rectangle), Bigger
   outline, Hide how many / Show how many, Clear the mat. Show steps: count the blocks (a number on each), then how many. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, NS, P2S, HELPBTN, elC, size } = TK.util;
  if (!document.getElementById('tk-css-patternblocks')) {
    const st = document.createElement('style'); st.id = 'tk-css-patternblocks';
    st.textContent = '.wyt .pbk-cnt { fill: var(--plate, #fff); stroke: var(--line); stroke-width: 2; cursor: pointer; }';
    document.head.appendChild(st);
  }
  // the blocks' mat is smaller than the tangram's (its pieces are smaller): the blocks draw bigger in the same room
  const PAL = 150, S60 = 64, h3 = Math.sqrt(3) / 2;
  const dims = s => s.set === 'tangram' ? { W: 900, H: 600 } : { W: 620, H: 440 };
  const T2 = () => window.AwsajTools2 || {};
  const lib = s => (s.set === 'tangram' ? T2().TANGRAM : T2().BLOCKS) || {};
  const regPoly = (n, sd) => { const R0 = sd / (2 * Math.sin(Math.PI / n)); return Array.from({ length: n }, (_, i) => [R0 * Math.cos(i * 2 * Math.PI / n), R0 * Math.sin(i * 2 * Math.PI / n)]); };
  const cent = p => { const n = p.length, mx = p.reduce((a, q) => a + q[0], 0) / n, my = p.reduce((a, q) => a + q[1], 0) / n; return p.map(q => [q[0] - mx, q[1] - my]); };
  const ptsOf = (s, p) => { const a = p.rot * Math.PI / 180, c = Math.cos(a), sn = Math.sin(a); return (lib(s)[p.k] || { pts: [] }).pts.map(([x, y]) => { x = p.flip ? -x : x; return [p.x + x * c - y * sn, p.y + x * sn + y * c]; }); };
  const P = pts => pts.map(q => q[0].toFixed(1) + ',' + q[1].toFixed(1)).join(' ');
  const nameOf = k => k.replace(/ 2$/, '');
  const many = (n, w) => `${n} ${n === 1 ? w : /s$/.test(w) ? w + 'es' : w + 's'}`;
  const OUTS = [['', 'None'], ['hexagon', 'Hexagon'], ['triangle', 'Big triangle'], ['square', 'Square'], ['rectangle', 'Rectangle']];
  /* ---------------- Show me (Tim, 22 Dec): the blocks' shapes, or the shapes the problem's words and answer name, go to the
     steps of Know your shapes (window.AwsajShapeShow.planFor) */
  const SM = window.AwsajSM, KEYN = { rhombus: 'rhombus', 'blue rhombus': 'rhombus', 'tan rhombus': 'rhombus', trapezoid: 'trapezium', 'big triangle': 'triangle', 'big triangle 2': 'triangle', 'small triangle': 'triangle', 'small triangle 2': 'triangle', parallelogram: 'parallelogram' }, BYN = { 3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon' };
  // the shapes to show: named by the problem first, then the blocks set up; one of three when the problem says "circle the ..."
  function shapesFor(I, keys, out) {
    const S = window.AwsajShapeShow, Q = I.low, A = SM.lower(I.answer || ''), B = keys.map(k => KEYN[k] || k), nm = t => S.namesIn(t).map(x => x.k), mk = a => a.map(n => ({ n, reg: true, rot: 0 }));
    if (/shaded|denominator/.test(Q) && out === 'hexagon') return mk(['hexagon']);
    if (/not regular/.test(Q) && B.includes('rhombus')) return mk(['rhombus']);
    if (/called|name of this|names this/.test(Q)) { const h = nm(I.exact ? A : SM.lower(I.how.slice(-1)[0] || '')); if (h.length === 1) return mk(h); }
    if (/^(trace each side|circle each vertex)/.test(Q)) { const h = [...new Set(nm(A.split('. ')[0]))]; if (h.length > 2) return mk(h); }
    if (/upside down/.test(Q)) return [{ n: B[0], reg: true, rot: 180 }, { n: B[0], reg: true, rot: 0 }];
    if (/^(circle|which shape is|find) (the|a)? ?(\w+|shape with \d (sides|corners))\b|which shape/.test(Q) && S.nLet(I) < 4) {
      const m = Q.match(/(\d) (sides|corners|vertices)/), t = m ? BYN[m[1]] : nm(Q)[0]; if (!t) return mk(B); const o = [...new Set(B.concat('triangle', 'square', 'circle'))].filter(n => n !== t && !(t === 'rectangle' && n === 'square')).slice(0, 2), at = /left|1st/.test(A) ? 0 : /right|3rd/.test(A) ? 2 : 1; o.splice(at, 0, t); return mk(o);
    }
    const m = A.match(/(?:it|this shape) has (\d) sides|^\W*(\d) (?:sides|vertices)/), t = nm(A), q = nm(Q);
    if (m && /says|agree|yes ?no/.test(Q) && BYN[m[1] || m[2]]) return mk([BYN[m[1] || m[2]]]);
    if (/make the|pieces|bigger/.test(Q)) return mk(B);
    if (/how many|count the|has (sides|vertices)/.test(Q) && q.length && !/ in the /.test(Q)) return mk(q);
    return mk(B.length ? B : out ? [out] : []);
  }
  function plan(ctx, P) { const S = window.AwsajShapeShow; if (!S || !SM) return null; const I = S.infoOf(P), s = JSON.parse(ctx.start || JSON.stringify(ctx.s)); const L = shapesFor(I, s.pc.map(p => p.k), s.outline); if (s.outline === 'hexagon' && /pieces/.test(I.low)) L.push({ n: 'hexagon', reg: true, rot: 0 }); return S.planFor(L, I); }

  const def = {
    key: 'patternblocks', title: 'Pattern blocks', icon: '⬢', place: 'split', kit: 'Shapes', headH: 0, winId: 'p-patternblocks',
    winW: (ctx, AW) => Math.min(AW * 0.6, 880),
    init(cfg, ctx) {
      const s = { set: cfg.set === 'tangram' || (ctx.key === 'tangram' && cfg.set !== 'blocks') ? 'tangram' : 'blocks', outline: ['hexagon', 'triangle', 'square', 'rectangle'].includes(cfg.outline) ? cfg.outline : '', big: !!cfg.big, pc: [], nid: 0, cnt: 0, rev: cfg.hideCount ? {} : { n: true } };
      const L = lib(s), tg = s.set === 'tangram', TP = [[130, 120], [400, 120], [590, 150], [90, 420], [240, 420], [390, 420], [590, 430]];
      (Array.isArray(cfg.pieces) ? cfg.pieces : tg ? Object.keys(L) : []).forEach((p, i) => { const k = typeof p === 'string' ? p : p && p.k; if (!L[k]) return; s.pc.push({ id: s.nid++, k, x: tg ? PAL + (TP[i] || [200, 300])[0] : PAL + 70 + (i % 4) * 110, y: tg ? (TP[i] || [200, 300])[1] : [90, 370, 230][Math.floor(i / 4) % 3], rot: (p && p.rot) || 0, flip: false }); });
      // an outline the blocks set up cannot fill (a triangle in a square, a square in a hexagon) is left out
      if (s.outline && !tg && s.pc.length && (/square|rect/.test(s.outline) ? !s.pc.some(p => p.k === 'square') : s.pc.every(p => p.k === 'square'))) s.outline = '';
      return s;
    },
    fix(ctx) { ctx.s.cnt = ctx.s.cnt || 0; },
    // how many blocks is on the mat (top right, a "?" when hidden): no readings row, so the picture keeps its room
    read: () => [],
    pick(ctx) { const i = ctx.sel && ctx.sel.pc; return Number.isInteger(i) && ctx.s.pc[i] ? i : -1; },
    controls(ctx) {
      const s = ctx.s, i = this.pick(ctx), p = i >= 0 ? s.pc[i] : null, st = s.set === 'tangram' ? 45 : 30, tg = s.set === 'tangram', on = ctx.shown('n');
      return [
        p ? { t: 'btn', k: 'turn', label: `Turn it ${st}°`, html: 'Turn', ic: 'turn', pri: true, run: () => { ctx.sel = { pc: i }; this.turn(s, i, st); } } : null,
        p && tg ? { t: 'btn', k: 'flip', label: 'Flip it over', html: 'Flip', ic: 'next', run: () => { ctx.sel = { pc: i }; p.flip = !p.flip; this.snap(s, i); } } : null,
        p && !tg ? { t: 'btn', k: 'copy', label: 'Copy it', html: 'Copy', ic: 'plus', dis: s.pc.length >= 40, why: 'Up to 40 blocks', run: () => { const id = 'b' + p.id; s.pc.push(Object.assign({}, p, { id: s.nid++, x: Math.min(p.x + 40, dims(s).W - 30), y: Math.min(p.y + 40, dims(s).H - 30) })); if (s.col[id]) s.col['b' + (s.nid - 1)] = s.col[id]; s.cnt = 0; ctx.sel = { pc: s.pc.length - 1 }; } } : null,
        p ? { t: 'btn', k: 'take', label: 'Take it away', html: 'Take away', ic: 'trash', run: () => { s.pc.splice(i, 1); delete s.col['b' + p.id]; s.cnt = 0; ctx.sel = null; } } : null,
        { t: 'seg', k: 'set', label: 'Blocks or tangram', val: s.set, opt: true, opts: [['blocks', 'Blocks'], ['tangram', 'Tangram']], pick: v => { Object.assign(s, this.init({ set: v, outline: s.outline, big: s.big, hideCount: !on }, ctx)); s.col = {}; ctx.sel = null; } },
        { t: 'seg', k: 'out', label: 'A shape to fill', val: s.outline, opt: true, opts: OUTS, pick: v => { s.outline = v; } },
        s.outline ? { t: 'btn', k: 'big', label: 'Bigger outline', ic: 'plus', opt: true, on: s.big, run: () => { s.big = !s.big; } } : null,
        on ? { t: 'btn', k: 'hide', label: 'Hide how many (?)', ic: 'eyeoff', opt: true, run: () => { s.rev.n = false; s.all = false; } }
          : { t: 'btn', k: 'hide', label: 'Show how many', ic: 'eye', opt: true, run: () => { s.rev.n = true; } },
        { t: 'btn', k: 'clear', label: 'Clear the mat', ic: 'trash', opt: true, dis: !s.pc.length, why: 'The mat is empty', run: () => { s.pc = []; s.cnt = 0; Object.keys(s.col).forEach(c => { if (c[0] === 'b') delete s.col[c]; }); ctx.sel = null; } },
      ];
    },
    // what the model shows (tools_touch_test): how many blocks (when shown), the count numbers on the blocks
    shows(ctx) { const s = ctx.s, out = []; if (ctx.shown('n')) out.push(String(s.pc.length)); for (let i = 0; i < Math.min(s.cnt, s.pc.length); i++) out.push(String(i + 1)); return out; },
    // how many blocks is the problem's answer (not a number it gives): it is a "?" until shown
    hideAnswer(cfg, A) { if (Array.isArray(cfg.pieces) && A.hit(cfg.pieces.length)) cfg.hideCount = true; return cfg; },
    // Show steps: a number on each block as it is counted (a block a step, a few when there are many), each lit, with the
    // count so far; the last step is how many
    steps(ctx) {
      const s = ctx.s, n = s.pc.length;
      if (!n) return [{ say: 'There are no blocks on the mat', run: S => { S.rev.n = true; } }];
      const per = Math.ceil(n / 10), L = [], kinds = [...new Set(s.pc.map(p => nameOf(p.k)))], w = s.set === 'tangram' ? 'piece' : 'block';
      for (let a = 0; a < n; a += per) {
        const b = Math.min(n, a + per), m = b - a, nm = m === 1 ? `${w[0].toUpperCase() + w.slice(1)} ${b}: ${nameOf(s.pc[a].k)}` : `${w[0].toUpperCase() + w.slice(1)}s ${a + 1} to ${b}`;
        const hi = []; for (let i = a; i < b; i++) hi.push(`[data-pc="${i}"] > polygon`);
        L.push({ say: `${nm}. ` + (a ? `${a} + ${m} = ${b}` : `${b}`), hi, run: S => { S.cnt = b; } });
      }
      const last = L[L.length - 1];
      last.say += `. ` + (kinds.length === 1 ? many(n, kinds[0]) : many(n, w)) + (s.outline && kinds.length === 1 ? ' on the mat' : '');
      last.run = S => { S.cnt = n; S.rev.n = true; };
      return L;
    },
    summary: ctx => { const s = ctx.s, n = {}; s.pc.forEach(p => { n[nameOf(p.k)] = (n[nameOf(p.k)] || 0) + 1; }); return { set: s.set, outline: s.outline, count: s.pc.length, kinds: n, pieces: s.pc.map(p => ({ k: p.k, x: Math.round(p.x), y: Math.round(p.y), rot: p.rot, flip: p.flip })), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    outlinePts(s) {
      const o = s.outline; if (!o) return null; const { W, H } = dims(s), cx = PAL + (W - PAL) / 2, cy = H / 2, k = s.big ? 2 : 1;
      if (o === 'hexagon') return regPoly(6, S60 * k).map(([x, y]) => [cx + x, cy + y]);
      if (o === 'triangle') return cent([[0, 0], [2 * k * S60, 0], [k * S60, -2 * k * h3 * S60]]).map(([x, y]) => [cx + x, cy + y]);
      if (o === 'square') { const q = s.set === 'tangram' ? 260 : 2 * k * S60; return [[cx - q / 2, cy - q / 2], [cx + q / 2, cy - q / 2], [cx + q / 2, cy + q / 2], [cx - q / 2, cy + q / 2]]; }
      return [[cx - 2 * k * S60, cy - k * S60 / 2], [cx + 2 * k * S60, cy - k * S60 / 2], [cx + 2 * k * S60, cy + k * S60 / 2], [cx - 2 * k * S60, cy + k * S60 / 2]];
    },
    demo(ctx, P) { const p = plan(ctx, P); return p ? SM.demo(ctx, p) : null; },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return window.AwsajShapeShow.draw(ctx, ctx.s.dm);
      const { s, v } = ctx, { W, H } = dims(s), sel = ctx.sel || {}, L = lib(s), keys = Object.keys(L), sc = s.set === 'tangram' ? 0.34 : 0.62, dy = (H - 20) / keys.length;
      let g = `<rect class="pb-tray" x="0" y="0" width="${PAL}" height="${H}"/>`;
      keys.forEach((k, i) => { const pts = L[k].pts.map(([x, y]) => [PAL / 2 + x * sc, 10 + dy * (i + 0.5) + y * sc]); g += `<g data-tray="${esc(k)}"><rect class="w3-hit" x="4" y="${10 + dy * i}" width="${PAL - 8}" height="${dy}" rx="10"/><polygon class="pb-b" points="${P(pts)}" style="fill:${s.col['t' + k] || L[k].fill}"/></g>`; });
      const op = this.outlinePts(s); if (op) g += `<polygon class="pb-out" points="${P(op)}"/>`;
      s.pc.forEach((p, i) => { g += `<g data-pc="${i}"><polygon class="pb-b${sel.pc === i ? ' hi' : ''}" points="${P(ptsOf(s, p))}" style="fill:${s.col['b' + p.id] || s.col['t' + p.k] || (L[p.k] || {}).fill}"/></g>`; });
      // the count numbers (Show steps): one on each block counted so far
      s.pc.slice(0, s.cnt).forEach((p, i) => { g += `<g pointer-events="none"><circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="20" fill="#1f2a37" stroke="#fff" stroke-width="3"/><text x="${p.x.toFixed(1)}" y="${(p.y + 1).toFixed(1)}" font-size="26" font-weight="700" fill="#fff" text-anchor="middle" dominant-baseline="middle">${i + 1}</text></g>`; });
      if (sel.pc != null && s.pc[sel.pc]) { const p = s.pc[sel.pc], top = Math.min(...ptsOf(s, p).map(q => q[1])); g += `<g data-turn="${sel.pc}"><line class="pb-tl" x1="${p.x}" y1="${p.y}" x2="${p.x}" y2="${Math.max(24, top - 34)}"/><circle class="w3-hit" cx="${p.x}" cy="${Math.max(24, top - 34)}" r="30"/><circle class="w3-grip" cx="${p.x}" cy="${Math.max(24, top - 34)}" r="16"/></g>`; }
      // how many blocks, top right of the mat: a "?" box until shown (tap it)
      const on = ctx.shown('n'), word = s.set === 'tangram' ? 'Pieces' : 'Blocks', cw = 150;
      g += `<g data-q="n" aria-label="${word}: ${on ? s.pc.length : 'hidden, tap to show'}"><rect class="${on ? 'pbk-cnt' : 'qbox'}" x="${W - cw - 10}" y="10" width="${cw}" height="50" rx="12"/>` +
        `<text class="w3-mut" x="${W - cw + 2}" y="36" font-size="22" dominant-baseline="middle" pointer-events="none">${word}</text>` +
        `<text class="${on ? 'w3-ink' : 'qtxt'}" x="${W - 40}" y="37" font-size="30" font-weight="700" text-anchor="middle" dominant-baseline="middle" pointer-events="none">${on ? s.pc.length : '?'}</text></g>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${s.set === 'tangram' ? 'Tangram' : 'Pattern blocks'}">${g}</svg>`;
      size(ctx, W, H);
    },
    snap(s, i) {
      const p = s.pc[i], mine = ptsOf(s, p), others = [].concat(...s.pc.map((q, j) => j === i ? [] : ptsOf(s, q)), this.outlinePts(s) || []);
      let best = null, bd = 18; mine.forEach(a => others.forEach(o => { const d = Math.hypot(a[0] - o[0], a[1] - o[1]); if (d < bd) { bd = d; best = [o[0] - a[0], o[1] - a[1]]; } }));
      if (best) { p.x += best[0]; p.y += best[1]; }
    },
    turn(s, i, d) { const p = s.pc[i]; p.rot = ((p.rot + d) % 360 + 360) % 360; this.snap(s, i); },
    add(ctx, k) { const s = ctx.s, { W, H } = dims(s); if (s.pc.length >= 40) { ctx.toast('Up to 40 blocks'); return false; } s.pc.push({ id: s.nid++, k, x: PAL + 70 + (s.pc.length % 4) * Math.round((W - PAL - 140) / 3), y: [90, H - 70, H / 2][Math.floor(s.pc.length / 4) % 3], rot: 0, flip: false }); s.cnt = 0; this.snap(s, s.pc.length - 1); return s.pc.length - 1; },
    parts: '[data-pc], [data-tray], [data-q]',
    partLabel: (ctx, el) => el.dataset.q ? 'How many' : el.dataset.pc != null ? 'A ' + nameOf(ctx.s.pc[+el.dataset.pc].k) : 'A ' + nameOf(el.dataset.tray) + ' in the tray',
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-pc]'); if (g && ctx.s.pc[+g.dataset.pc]) return 'b' + ctx.s.pc[+g.dataset.pc].id; const t = el.closest && el.closest('.wyt [data-tray]'); return t ? 't' + t.dataset.tray : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(b\d+|t[a-z 2]+)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a tray block = add one; a block = pick it (the picked one again = turn it); the count
    // = show or hide how many
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]'), pc = el.closest && el.closest('[data-pc]'), tr = el.closest && el.closest('[data-tray]');
      if (q) { const on = ctx.shown('n'); return ctx.act(() => { s.rev.n = !on; if (on) s.all = false; }); }
      if (pc) {
        const i = +pc.dataset.pc;
        if (this.pick(ctx) === i) return ctx.act(() => { ctx.sel = { pc: i }; this.turn(s, i, s.set === 'tangram' ? 45 : 30); });
        ctx.sel = { pc: i }; return ctx.draw();
      }
      if (tr) {
        const k = tr.dataset.tray;
        if (s.set === 'tangram' && s.pc.some(p => p.k === k)) { ctx.sel = { pc: s.pc.findIndex(p => p.k === k) }; ctx.toast('A tangram has one of each piece'); return ctx.draw(); }
        return ctx.act(() => { const i = this.add(ctx, k); if (i === false) return false; ctx.sel = { pc: i }; });
      }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: (el, p) => {
          const s = ctx.s, t = el.closest && el.closest('[data-turn]'); if (t) return { turn: +t.dataset.turn };
          const tr = el.closest && el.closest('[data-tray]'); if (tr) return { k: tr.dataset.tray };
          const g = el.closest && el.closest('[data-pc]'); if (g) { const i = +g.dataset.pc; return { i, dx: p[0] - s.pc[i].x, dy: p[1] - s.pc[i].y }; }
          return null;
        },
        move: (ref, p) => {
          const s = ctx.s, { W, H } = dims(s);
          if (ref.turn != null) { const q = s.pc[ref.turn], st = s.set === 'tangram' ? 45 : 30, a = Math.atan2(p[0] - q.x, q.y - p[1]) * 180 / Math.PI; q.rot = ((Math.round(a / st) * st) % 360 + 360) % 360; ctx.sel = { pc: ref.turn }; return; }
          if (ref.k != null && ref.i == null) { if (s.set === 'tangram' && s.pc.some(q => q.k === ref.k)) { ref.i = s.pc.findIndex(q => q.k === ref.k); } else { ref.i = this.add(ctx, ref.k); if (ref.i === false) { ref.i = null; return; } } ref.dx = 0; ref.dy = 0; }
          if (ref.i == null) return;
          const q = s.pc[ref.i]; q.x = clamp(p[0] - ref.dx, 10, W - 10); q.y = clamp(p[1] - ref.dy, 10, H - 10); ctx.sel = { pc: ref.i };
        },
        end: (ref, p) => {
          const s = ctx.s;
          if (ref.turn != null) { this.snap(s, ref.turn); return; }
          if (ref.i == null) return;
          if (p[0] < PAL) { const [q] = s.pc.splice(ref.i, 1); delete s.col['b' + q.id]; s.cnt = 0; ctx.sel = null; return; }
          this.snap(s, ref.i); ctx.sel = { pc: ref.i };
        },
      });
    },
    trayC(ctx, k) { const s = ctx.s, keys = Object.keys(lib(s)), i = Math.max(0, keys.indexOf(k)), dy = (dims(s).H - 20) / keys.length; return P2S(ctx, PAL / 2, 10 + dy * (i + 0.5)); },
    pcC(ctx, i) { const p = ctx.s.pc[i], { W, H } = dims(ctx.s); return p ? P2S(ctx, p.x, p.y) : P2S(ctx, (PAL + W) / 2, H / 2); },
    help: [
      { demo: 'drag', say: 'Drag a block from the tray onto the mat. Or tap it in the tray.', show: ctx => { const { W, H } = dims(ctx.s); return { pts: [def.trayC(ctx, Object.keys(lib(ctx.s))[0]), P2S(ctx, (PAL + W) / 2, H / 2)] }; } },
      { demo: 'drag', say: 'Drag a block to move it. Corners snap together.', show: ctx => { const { W, H } = dims(ctx.s); return { pts: [def.pcC(ctx, 0), P2S(ctx, W * 0.7, H * 0.45)] }; } },
      { demo: 'tap', say: 'Tap a block, then Turn, Copy or Take away under the mat.', show: ctx => ({ tap: true, pts: [def.pcC(ctx, ctx.s.pc.length - 1)] }) },
      { demo: 'tap', say: 'The gear has a shape to fill and the tangram.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Fill the hexagon in different ways: 2 trapezoids, 3 rhombuses, 6 triangles. "How many triangles make a hexagon?"',
      'Tangram (in the gear): make the square, then a picture; turn and flip the picked piece with the buttons under the mat.',
      'Drag a block back onto the tray to take it away.'],
    coach: [{ at: ctx => { const p = def.trayC(ctx, Object.keys(lib(ctx.s))[0]); return p && { left: p[0] - 40, top: p[1] - 40, right: p[0] + 40, bottom: p[1] + 40, width: 80, height: 80 }; }, say: 'Drag a block onto the mat, or tap it.', side: 'right' }, HELPBTN],
  };
  TK.define(def);
})();
