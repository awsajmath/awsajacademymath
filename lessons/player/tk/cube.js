/* Kit tool: cube (Unit cubes / cube towers) and its preset cubes. Keys and set-up keys as before:
   { k: 'cube', towers: [6, 4] } or { k: 'cube', n | count: 5 } (one tower), { k: 'cubes', towers: [5, 3] }. A tower of 0 keeps its
   place; a tower "?" (with answer) is that many cubes, its count hidden. With no set-up: one cube. The cubes snap into towers
   on a mat. Each tower starts in its own color and a cube keeps its color when it moves.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a cube = pick it (its tower's − / + and Break here show
   under the picture; tap it again = let go); tap a tower's count = show it or hide it ("?"); tap the dashed place = a new
   tower of 1 cube. Drag a cube (it takes the cubes above it) onto another tower, onto the dashed place (a new tower) or off
   the mat (take away); draw a ring round cubes = join them into 1 tower. Under the picture: the picked tower's cubes − / +
   (one tower: Cubes − / +, always there), Break here (a cube picked). Readings: Difference (2 towers) and Total, "?" until
   tapped. Behind the gear: Towers − / +, Join every tower into 1, Take the empty towers away. Show steps: count each tower, then (2 towers) the difference.
   Rebuild (tools audit 18 Dec, Tim: "Build it as shown", 13-cube-rebuild-before-after.png):
   Show me: def.demo reads the problem (the set-up rarely says the kind) and plays it on its own picture (s.dm): compare (the
   bottoms level, a dashed line across from the top of the short tower, the extra cubes ringed green), 1 more / 1 less (count
   up the tower, a cube drops on top or lifts off), odd or even (the cubes in pairs, 1 left over ringed), add (make a ten,
   count on), take away, count (a tower over 10 stands as a ten and the rest), the answer blue at the end with a Why line and
   a Class echo. Try it: a dashed place over each tower (tap: +1 cube), drag a cube off to take it away, the towers' counts
   "?" until tapped; no Difference / Total readings and no dashed "new" place (it shows only while a cube is dragged there). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, ellipse, HELPBTN, size, esc } = TK.util;
  const Q = 56, GAP = 46, X0 = 16, TOP = 14, LAB = 58, MAXH = 30;
  const TCOL = ['#3b7dd8', '#e5484d', '#2fb36b', '#f5c518', '#f28c28', '#9b59b6', '#ec7fb0', '#9c6b3f'];
  // a narrow side panel in Try it: the frame keeps the switch row from wrapping and gives the equation the whole width, so the
  // Show me | Try it switch went off the right edge; here the equation and the switch share the row (or wrap)
  if (!document.getElementById('tk-css-cube')) {
    const st = document.createElement('style'); st.id = 'tk-css-cube';
    st.textContent = `.wyt .cu-add { fill: transparent; stroke: var(--dm-blue, #1857b8); stroke-width: 3; stroke-dasharray: 9 7; cursor: pointer; }
.wyt .cu-add:hover { fill: var(--dm-blue, #1857b8); fill-opacity: .08; }
.wyt .cu-slot.cu-nw:not(.hi) { stroke: none; }
.wyt .cu-hint { fill: var(--dm-blue, #1857b8); font-weight: 700; pointer-events: none; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="cube"] .wy-mrow { flex-wrap: wrap; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="cube"] .wy-eqn { flex-basis: auto; min-width: 0; }`;
    document.head.appendChild(st);
  }
  const cnt = s => s.tw.reduce((a, t) => a + t.length, 0);
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  /* the mat takes its room's shape (Tim, 4 Dec: the picture fills the tool area): the towers (and the dashed place) spread
     across the room's width, the cubes as tall as the room allows (no empty rows over the tallest tower) */
  function geo(s) {
    const T = s.tw.length, hi = Math.max(3, ...s.tw.map(t => t.length + 1)), H0 = TOP + hi * Q + LAB, F = s._fit || {};
    let W = Math.max(X0 * 2 + (T + 1) * (Q + GAP), 520), H = H0;
    if (F.ra > 0) { W = Math.max(X0 * 2 + (T + 1) * Q + T * 24 + 90, H0 * F.ra); H = Math.max(H0, W / F.ra); }
    // the gap between towers: the spare width, up to 2 cubes wide (then the towers are centered)
    const g = T ? Math.min(Q * 2, (W - X0 * 2 - (T + 1) * Q) / T) : 0, x0 = (W - (T + 1) * Q - T * g) / 2;
    const base = (H - H0) / 2 + TOP + hi * Q, tx = i => x0 + i * (Q + g);
    return { T, W, H, base, g, tx, at: (i, j) => [tx(i), base - (j + 1) * Q] };
  }
  function fitRoom(ctx) {
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
    Object.defineProperty(ctx.s, '_fit', { value: rm.w > 40 && rm.h > 40 ? { ra: rm.w / rm.h } : {}, writable: true, configurable: true, enumerable: false });
  }
  const where = (ctx, p) => { const s = ctx.s, G = geo(s); if (p[0] < 0 || p[1] < 0 || p[0] > G.W || p[1] > G.H) return -2; for (let i = 0; i <= G.T; i++) { const x = G.tx(i); if (p[0] >= x - G.g / 2 - 1 && p[0] < x + Q + G.g / 2 + 1) return i; } return -2; };
  // the key of a tower's count: one tower = the "How many?" (n), else t0, t1 ...
  const tk = (s, i) => s.tw.length === 1 ? 'n' : 't' + i;
  /* ---------------- Show me (tools audit 18 Dec, Tim picked "Build it as shown": 13-cube-rebuild-before-after.png, panels
     A-E of mockups/cube_mock.html). The set-up is only the towers ({ towers } or { n }), so the plan reads the problem:
       cmp     two towers (or a pair of a block diagram's towers): taller / longer / heavier / more / fewer / bigger, how many
               more, the difference, a − b with both towers: the bottoms level, a dashed line across from the top of the
               short tower, the tall tower's extra cubes ringed green ("3 more"); 3 or more towers: the tallest / the most
       shift   "1 more than 6", "1 less than 7", "comes after 3" (1 to 3 more or less): count up the tower (numbers beside
               the cubes), the cube drops on top (or lifts off)
       odd     "Is 17 odd or even?": the cubes in pairs (2 in each column), the one left over ringed
       add     "4 + 3", "10 and 6 make": join the towers (over 10: make a ten first), count on
       take    "7 − 3" (one tower), "Take 2 cubes away": the cubes lift off, count what is left
       count   "Count the cubes", "How many cubes?": count up the tower; over 10 a ten and the rest, count on 11 … 16
     No plan when it would not land on the problem's answer (P.ans), for position, inches / cm, times and sharing problems, or
     when the words fit none of these. Each step's picture glides from the step before (Web Animations; none with reduced
     motion). */
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const DW = 1000, DMG = '#1e8a4c', DMR = '#c0392b', DMB = 'var(--dm-blue, #1857b8)', GREY = '#6B6158', YEL = '#f5c518';
  const CN = ['blue', 'red', 'green', 'yellow', 'orange', 'purple', 'pink', 'brown'];
  const Y = x => `<span class="dm-y">${x}</span>`, A = x => `<span class="dm-a">${x}</span>`, Bb = x => `<b>${x}</b>`;
  const pl = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`, cl = o => JSON.parse(JSON.stringify(o));
  const runOn = (a, b) => b < a ? '' : b - a < 4 ? Array.from({ length: b - a + 1 }, (_, i) => a + i).join(', ') : `${a} … ${b}`;
  // the plan's picture D: towers T [{ cs: [cube], b: base label, t: top label { t, c }, side: 'l' | 'r' (the count labels), dim }]
  // a cube { id, b: colour index, s: '' | new | off (lifted off) | left (odd: no partner), l: label beside it, lc: 'b' (blue) };
  // pairs: the cubes in columns of 2; line { j, i0, i1 }: a dashed line across at the top of j cubes; ring { ids, c, dash };
  // more { t, c }: words beside the ring; plus { id, t, c }: "+1" over a cube; note { t, c }: words under the picture
  function bag() { let n = 0; return { C: (k, b, s) => Array.from({ length: Math.max(0, k) }, () => ({ id: 'c' + (n++), b: b || 0, s: s || '' })) }; }
  const tower = (cs, o) => Object.assign({ cs, b: null, t: null, side: 'r', dim: false }, o || {});
  // a number as towers of ten (16: a ten and 6), the cubes stay big: the tens red, the rest in colour b0
  function tensOf(K, N, b0) {
    const T = []; for (let i = 0; i < N; i += 10) { const k = Math.min(10, N - i), ten = N >= 10 && k === 10; T.push(tower(K.C(k, ten ? 1 : b0), { b: String(k), t: ten ? { t: '1 ten', c: 'r' } : null })); }
    return T;
  }
  const colr = c => c === 'g' ? DMG : c === 'r' ? DMR : c === 'b' ? DMB : c === 'k' ? 'var(--ink, #1A1614)' : c;
  // where everything goes in a picture DW wide and H high
  function lay(D, H) {
    const W = DW, pos = {}, top = 84, bot = 74 + (D.note ? 66 : 0), G = { pos, W, H };
    if (D.pairs) {
      const all = D.T.flatMap(t => t.cs), cols = Math.ceil(all.length / 2);
      const q = Math.min(74, (W - 140) / (cols * 1.14), (H - top - bot) / 2.4), gx = q * 1.14, gy = q * 1.1;
      const x0 = (W - cols * gx) / 2 + (gx - q) / 2, y0 = top + (H - top - bot - gy - q) / 2;
      all.forEach((c, k) => { pos[c.id] = [x0 + Math.floor(k / 2) * gx, y0 + (k % 2) * gy, q]; });
      Object.assign(G, { q, full: Math.floor(all.length / 2), pb: k => [x0 + k * gx - q * 0.07, y0 - q * 0.07, q * 1.14, gy + q * 1.14] });
      return G;
    }
    const n = D.T.length, lab = D.T.some(t => t.cs.some(c => c.l)) ? 1 : 0;
    const hm = Math.max(3, ...D.T.map(t => t.cs.length + (t.cs.some(c => c.s === 'off') ? 0.9 : 0)));
    const q = Math.min(100, (H - top - bot) / (hm * 1.06), W / (n * (2.3 + lab) + 0.8)), gap = q * 0.06;
    const pc = n > 1 ? Math.min((W - 3.2 * q) / (n - 1), Math.max(116, q * (n > 2 ? 3.1 : 4.4))) : 0, base = H - bot;
    const cx = i => W / 2 + (i - (n - 1) / 2) * pc;
    D.T.forEach((t, i) => t.cs.forEach((c, j) => {
      const x = cx(i) - q / 2, y = base - 4 - (j + 1) * q - j * gap;
      pos[c.id] = c.s === 'off' ? [x + q * 1.3, y - q * 0.45, q] : [x, y, q];
      if (c.s === 'off') pos[c.id + 'h'] = [x, y, q];
    }));
    Object.assign(G, { q, gap, base, cx, lvl: j => base - 4 - j * q - (j - 0.5) * gap });
    return G;
  }
  const bbox = (G, ids) => {
    const P = ids.map(id => G.pos[id]).filter(Boolean); if (!P.length) return null;
    const x0 = Math.min(...P.map(p => p[0])), y0 = Math.min(...P.map(p => p[1])), x1 = Math.max(...P.map(p => p[0] + p[2])), y1 = Math.max(...P.map(p => p[1] + p[2]));
    return [x0, y0, x1 - x0, y1 - y0];
  };
  const cubeG = (x, y, q, col) => `<rect class="cu-c" x="${x}" y="${y}" width="${q}" height="${q}" rx="${q * 0.12}" style="fill:${col};cursor:default"/>` +
    `<rect class="cu-top" x="${x + q * 0.1}" y="${y + q * 0.09}" width="${q * 0.8}" height="${q * 0.15}" rx="${q * 0.06}"/><rect class="cu-side" x="${x + q * 0.8}" y="${y + q * 0.09}" width="${q * 0.1}" height="${q * 0.8}" rx="${q * 0.05}"/>`;
  const txt = (id, x, y, t, fs, fill, o = {}) => `<text data-id="${id}" x="${x}" y="${y}" text-anchor="${o.a || 'middle'}" dominant-baseline="middle" font-size="${fs}" font-weight="${o.w || 700}" fill="${fill}" pointer-events="none">${esc(t)}</text>`;
  function renderDemo(D, H) {
    const G = lay(D, H), W = DW, q = G.q; let g = `<rect class="w2-mat" x="4" y="4" width="${W - 8}" height="${H - 8}" rx="18"/>`;
    if (D.pairs) {
      if (D.pairs.boxes) for (let k = 0; k < G.full; k++) { const [x, y, w, h] = G.pb(k); g += `<rect data-id="pb${k}" x="${x}" y="${y}" width="${w}" height="${h}" rx="${q * 0.2}" fill="none" stroke="${DMB}" stroke-width="3" stroke-opacity=".45" pointer-events="none"/>`; }
    } else if (D.line) {
      const y = G.lvl(D.line.j), i0 = Math.min(D.line.i0, D.line.i1), i1 = Math.max(D.line.i0, D.line.i1);
      g += `<path data-id="line" d="M${G.cx(i0) - q * 1.1} ${y}H${G.cx(i1) + q * 1.25}" stroke="${GREY}" stroke-width="4" stroke-dasharray="12 9" pointer-events="none"/>`;
    }
    D.T.forEach((t, i) => {
      if (!D.pairs) {
        const x = G.cx(i);
        g += `<rect x="${x - q / 2 - 10}" y="${G.base}" width="${q + 20}" height="7" rx="3" fill="var(--ink, #1A1614)" opacity="${t.dim ? 0.3 : 1}" pointer-events="none"/>`;
        if (t.b != null) g += txt("b" + i + "_" + t.b, x, G.base + 38, t.b, Math.max(46, q * 0.55), 'var(--ink, #1A1614)', { o: t.dim });
        if (t.t && t.cs.length) { const top = G.pos[t.cs[t.cs.length - 1].id]; g += txt('t' + i + '_' + t.t.t, x, Math.min(top[1], G.lvl(t.cs.length)) - 34, t.t.t, 42, colr(t.t.c)); }
      }
      t.cs.forEach(c => {
        const p = G.pos[c.id]; if (!p) return; const [x, y, qq] = p, col = c.s === 'left' ? YEL : TCOL[c.b % TCOL.length];
        if (c.s === 'off') { const h = G.pos[c.id + 'h']; g += `<rect data-id="${c.id}h" x="${h[0]}" y="${h[1]}" width="${q}" height="${q}" rx="${q * 0.12}" fill="none" stroke="${DMR}" stroke-width="4" stroke-dasharray="9 7" pointer-events="none"/>`; }
        g += `<g class="dm-it" data-id="${c.id}" opacity="${t.dim && !D.pairs ? 0.3 : c.s === 'off' ? 0.55 : 1}" pointer-events="none">${cubeG(x, y, qq, col)}</g>`;
        if (c.l && !D.pairs) { const lx = t.side === 'l' ? x - qq * 0.5 - 8 : x + qq * 1.5 + 8, fs = Math.max(30, Math.min(44, qq * 0.62)); g += txt('L' + c.id + '_' + c.l, lx, y + qq / 2, c.l, fs, c.lc === 'b' ? DMB : GREY, { w: c.lc ? 700 : 500 }); }
      });
    });
    if (D.ring) {
      const b = bbox(G, D.ring.ids);
      if (b) {
        const pd = q * 0.12; g += `<rect data-id="ring" x="${b[0] - pd}" y="${b[1] - pd}" width="${b[2] + 2 * pd}" height="${b[3] + 2 * pd}" rx="${q * 0.22}" fill="none" stroke="${colr(D.ring.c)}" stroke-width="5"${D.ring.dash ? ' stroke-dasharray="11 8"' : ''} pointer-events="none"/>`;
        if (D.more) g += D.more.up ? txt('more', b[0] + b[2] / 2, b[1] - pd - 30, D.more.t, 42, colr(D.more.c)) : txt('more', b[0] + b[2] + pd + 18, b[1] + b[3] / 2, D.more.t, 44, colr(D.more.c), { a: 'start' });
      }
    }
    if (D.plus) {
      const p = G.pos[D.plus.id];
      if (p) { const far = D.plus.far, [x, y, qq] = p, lx = x + qq * 2.1, ly = y - qq * (far ? 0.9 : 0.25), c = colr(D.plus.c);
        g += `<g data-id="plus" pointer-events="none"><path d="M${lx - qq * 0.35} ${ly + 6} Q ${x + qq * 1.3} ${ly + 4} ${x + qq + 8} ${y + qq * 0.3}" stroke="${c}" stroke-width="5" fill="none" stroke-linecap="round"/>${txt('pt', lx + 14, ly - 6, D.plus.t, 50, c)}</g>`; }
    }
    if (D.note) g += txt('note', W / 2, H - 38, D.note.t, 42, colr(D.note.c || 'k'));
    return { svg: `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Cube towers">${g}</svg>`, W, H };
  }
  // one move of the Show me, on the shared motion kit (tk/motion.js): it waits `delay`, then plays
  const mover = (q, base) => (el, kf, o) => { o = Object.assign({ delay: 0 }, base, o); const T = o.delay + o.duration, n = kf.length - 1;
    q.to(el, [Object.assign({}, kf[0], { offset: 0 })].concat(kf.map((k, i) => Object.assign({ easing: o.easing }, k, { offset: (o.delay + o.duration * (k.offset != null ? k.offset : i / n)) / T }))), { ms: T, with: true }); };
  // one step to the next: a cube that moved glides from where it was (joined onto a tower, into pairs, lifted off), a new
  // cube drops in from above, the count labels come one after another, a ring and its words fade in last
  function morph(ctx, D0, D1) {
    const svg = ctx.svg(), H = ctx._dmH; if (!svg || !H || !Element.prototype.animate) return null;
    const G0 = lay(D0, H), G1 = lay(D1, H);
    const had = new Set((renderDemo(D0, H).svg.match(/data-id="[^"]+"/g) || []).map(x => x.slice(9, -1)));
    const mq = window.AwsajMotion.seq(svg), go0 = mover(mq, { duration: 600, easing: 'cubic-bezier(.3,.7,.25,1)' });
    let k = 0, kd = 0, kl = 0, moved = false, moves = 0; const go = (...x) => { moves++; go0(...x); };
    svg.querySelectorAll('.dm-it[data-id]').forEach(el => {
      const id = el.dataset.id, b = G1.pos[id], op = +(el.getAttribute('opacity') || 1); if (!b) return;
      const f = D1.from && D1.from[id];
      if (f === '@above') { go(el, [{ transform: `translate(0px,${-b[2] * 2.4}px)`, opacity: 0 }, { transform: 'translate(0px,0px)', opacity: op }], { delay: 250 + (kd++) * 160, duration: 650, easing: 'cubic-bezier(.5,0,.6,1.35)' }); moved = true; return; }
      const a = G0.pos[id]; if (!a) { go(el, [{ opacity: 0 }, { opacity: op }], { delay: 200, duration: 400 }); return; }
      if (Math.abs(a[0] - b[0]) < 0.5 && Math.abs(a[1] - b[1]) < 0.5 && Math.abs(a[2] - b[2]) < 0.5) return;
      const sc = a[2] / b[2];
      go(el, [{ transform: `translate(${a[0]}px,${a[1]}px) scale(${sc}) translate(${-b[0]}px,${-b[1]}px)` }, { transform: `translate(${b[0]}px,${b[1]}px) scale(1) translate(${-b[0]}px,${-b[1]}px)` }], { delay: (k++) * 28, duration: 800 });
      moved = true;
    });
    const after = moved ? 650 + Math.min(k, 12) * 28 + kd * 160 : 0;
    svg.querySelectorAll('[data-id]:not(.dm-it)').forEach(el => {
      const id = el.dataset.id; if (had.has(id)) return;
      if (id[0] === 'L') go(el, [{ opacity: 0, transform: 'translate(0px,10px)' }, { opacity: 1, transform: 'translate(0px,0px)' }], { delay: after * 0.6 + (kl++) * 150, duration: 300 });
      else go(el, [{ opacity: 0 }, { opacity: 1 }], { delay: after + (/^(more|note|plus|lt)/.test(id) ? 250 : 0), duration: 420 });
    });
    // nothing new in the picture (the answer step): the cubes light up one after another
    if (!moves) svg.querySelectorAll('.dm-it').forEach((el, i) => { const op = +(el.getAttribute('opacity') || 1); go(el, [{ opacity: op }, { opacity: op * 0.25, offset: 0.4 }, { opacity: op }], { delay: Math.min(i, 24) * 60, duration: 420 }); });
    return mq.play();
  }
  const frameSteps = list => list.map((x, i) => {
    const j = JSON.stringify(x.D), prev = i ? list[i - 1].D : null;
    return { say: x.say, run: S => { S.dm = JSON.parse(j); }, anim: prev ? ctx => morph(ctx, prev, x.D) : null };
  });
  const cap = w => w[0].toUpperCase() + w.slice(1);
  // the words a compare uses (the problem's own): the bigger and the smaller side, and why
  const FAM = {
    mass: { big: 'heavier', small: 'lighter', most: 'heaviest', least: 'lightest', why: 'The heavier thing needs more cubes to balance it.' },
    height: { big: 'taller', small: 'shorter', most: 'tallest', least: 'shortest', why: 'Bottoms level: the tower that goes higher is taller.' },
    length: { big: 'longer', small: 'shorter', most: 'longest', least: 'shortest', why: 'Ends level: the one that goes further is longer.' },
    count: { big: 'more', small: 'fewer', most: 'most', least: 'fewest', why: 'Line them up: the extra cubes show who has more.' },
    number: { big: 'bigger', small: 'smaller', most: 'biggest', least: 'smallest', why: 'More cubes make a bigger number.' },
    greater: { big: 'greater', small: 'smaller', most: 'greatest', least: 'smallest', why: 'More cubes make a greater number.' },
    capacity: { big: 'greater', small: 'smaller', most: 'greatest', least: 'smallest', why: 'The one that holds more cubes has the greater capacity.' },
    than: { big: 'greater', small: 'less', most: 'greatest', least: 'least', why: 'More cubes make a greater number.' },
  };
  // compare towers: the bottoms level, a dashed line across from the top of the short tower, the extra cubes ringed
  function cmpPlan(h, Q) {
    const K = bag(), st = [], n = h.length, F = FAM[Q.fam || 'count'];
    const D = { T: h.map((v, i) => tower(K.C(v, i % TCOL.length), { b: String(v) })) };
    if (Q.kind === 'most') {
      const a = Q.a, w = Q.big ? F.most : F.least;
      st.push({ say: `Make the towers: ${h.map(v => Y(v)).join(', ')}. Line up the bottoms.`, D });
      const D1 = cl(D); D1.line = { j: h[a], i0: 0, i1: n - 1 };
      st.push({ say: `Look across from the top of the ${CN[a % 8]} tower: ${Q.big ? 'every other tower is lower' : 'every other tower goes higher'}.`, D: D1 });
      const D2 = cl(D1); D2.ring = { ids: D2.T[a].cs.map(c => c.id), c: 'b' }; D2.more = { t: w, c: 'b', up: true };
      st.push({ say: `The ${CN[a % 8]} tower ${Q.fam === 'count' ? 'has' : 'is'} the ${Bb(w)}: ${A(h[a])} cubes.` + TK.EQ.end(F.why, `${Bb(h[a])} is the ${w}.`), D: D2 });
      return st;
    }
    const [b, s] = Q.pair, d = h[b] - h[s];
    if (Q.dim) D.T.forEach((t, i) => { if (i !== b && i !== s) t.dim = true; });
    st.push({ say: n === 2 ? `Make ${Y(h[0])} and ${Y(h[1])}. Line up the bottoms.` : `Look at ${Y(h[b])} and ${Y(h[s])}. Line up the bottoms.`, D });
    const D1 = cl(D); D1.line = { j: h[s], i0: s, i1: b };
    st.push({ say: d ? 'Look across from the top of the short tower.' : 'Look across the tops.', D: D1 });
    const D2 = cl(D1);
    if (d) { D2.ring = { ids: D2.T[b].cs.slice(h[s]).map(c => c.id), c: 'g' }; D2.more = { t: `${d} more`, c: 'g', up: n > 2 && b < n - 1 }; }      // a tower on the right: the words go over the ring
    const tall = `The ${CN[b % 8]} tower has ${d === 1 ? '1 more cube' : `${d} more cubes`}.`;
    let say;
    if (Q.kind === 'diff') say = (Q.away ? `${h[b]} − ${h[s]} = ${A(d)}. ${d === 1 ? '1 was' : d + ' were'} taken away.` : Q.fewer ? `The ${CN[s % 8]} tower has ${A(d)} fewer ${d === 1 ? 'cube' : 'cubes'}.` : `The ${CN[b % 8]} tower has ${A(d)} more ${d === 1 ? 'cube' : 'cubes'}.`) +
      (Q.away ? TK.EQ.end(`First ${h[b]}, now ${h[s]}: the missing cubes were taken away.`, `${Bb(h[b])} take away ${Bb(d)} is ${Bb(h[s])}.`) : TK.EQ.end('Line up the bottoms. The extra cubes are the difference.', Q.fewer ? `${Bb(h[s])} is ${Bb(d)} fewer than ${Bb(h[b])}.` : `${Bb(h[b])} is ${Bb(d)} more than ${Bb(h[s])}.`));
    else if (Q.kind === 'which') { const a = Q.big ? b : s, o = Q.big ? s : b, w = Q.big ? F.big : F.small;
      say = `${Q.big ? tall : `The ${CN[s % 8]} tower has ${d === 1 ? '1 fewer cube' : `${d} fewer cubes`}.`} So ${A(h[a])} is ${w}.` + TK.EQ.end(F.why, `${Bb(h[a])} is ${w} than ${Bb(h[o])}.`); }
    else if (Q.kind === 'word') { const si = Q.subj, oi = 1 - si, nm = Q.names;
      const rel = d ? (h[si] > h[oi] ? F.big : F.small) : 'the same';
      const lead = d ? tall + ' ' : 'The tops are level. ';
      const who = nm && !d ? `${nm[0]} and ${nm[1]} have` : nm ? `${nm[si]} has` : '';
      say = lead + (nm ? `${who} ${A(rel)}.` : d ? `${h[si]} is ${A(rel)} than ${h[oi]}.` : `${h[si]} is ${A('the same as')} ${h[oi]}.`) +
        TK.EQ.end(d ? F.why : 'No extra cubes: the towers are the same.', nm ? `${who} ${rel}.` : d ? `${Bb(h[si])} is ${rel} than ${Bb(h[oi])}.` : `${Bb(h[si])} is the same as ${Bb(h[oi])}.`); }
    else if (Q.kind === 'eqq') {
      say = (d ? tall + ' ' : 'The tops are level. ') + (Q.dbl ? `${h[0]} and ${h[1]}: ${d ? 'not the same' : 'the same'}. A double? ${A(d ? 'No' : 'Yes')}.` : `${h[0]} and ${h[1]} ${d ? 'are not' : 'are'} equal: ${A(d ? 'No' : 'Yes')}.`) +
        TK.EQ.end(Q.dbl ? 'A double is two the same.' : d ? 'One tower has extra cubes, so they are not equal.' : 'No extra cubes: they are equal.', Q.dbl ? (d ? `${Bb(h[0])} and ${Bb(h[1])} are not a double.` : `${Bb(h[0])} and ${Bb(h[1])} are a double.`) : d ? `${Bb(h[0])} and ${Bb(h[1])} are not equal.` : `${Bb(h[0])} and ${Bb(h[1])} are equal.`); }
    else if (Q.kind === 'sign') { const c = h[0] > h[1] ? '>' : h[0] < h[1] ? '<' : '=';
      say = (d ? tall + ' ' : 'The tops are level. ') + `${h[0]} ${A(esc(c))} ${h[1]}.` + TK.EQ.end(d ? 'The taller tower is the greater number.' : 'The same number of cubes: equal.', c === '=' ? `${Bb(h[0])} is equal to ${Bb(h[1])}.` : `${Bb(h[0])} is ${c === '>' ? 'greater' : 'less'} than ${Bb(h[1])}.`); }
    else say = `The ${CN[b % 8]} tower has ${A(d)} more ${d === 1 ? 'cube' : 'cubes'}.` + TK.EQ.end(F.why, `${Bb(h[b])} is ${Bb(d)} more than ${Bb(h[s])}.`);   // tf (Tiny says ...): the difference, as the mockup
    st.push({ say, D: D2 });
    return st;
  }
  // put labels 1 … on the cubes of the towers (the tens: none, they are 10 each, when there is a tower to count on)
  function labelUp(T, from, last) { let v = 0; T.forEach(t => t.cs.forEach(c => { v++; if (v >= from) { c.l = String(v); if (v === last) c.lc = 'b'; } })); }
  // 1 more / 1 less (k more or less): count up the tower, the new cube drops on top, or the top cube lifts off
  function shiftPlan(N, k, more) {
    const K = bag(), st = [], R = more ? N + k : N - k, big = N > 10 || R > 10;
    let D = { T: tensOf(K, N, 2) }; if (!N) D.T = [tower([])]; D.T.forEach(t => { t.side = big ? 'r' : 'l'; if (!big) t.b = null; });
    labelUp(D.T, big ? 11 : 1, -1);
    st.push({ say: big ? `A ten, then count on: ${Bb(runOn(11, N))}.` : !N ? `Start with ${Bb(0)} cubes.` : `Count the tower: ${Bb(runOn(1, N))}.`, D });
    D = cl(D);
    if (more) {
      const nw = K.C(k, 2, 'new'); D.from = {};
      nw.forEach((c, i) => { let t = D.T[D.T.length - 1]; if (t.cs.length >= 10) { t = tower([], { side: 'r', b: big ? '0' : null }); D.T.push(t); } t.cs.push(c); D.from[c.id] = '@above'; });
      { const M = cl(D); M.ring = { ids: nw.map(c => c.id), c: 'g', dash: true }; if (big) M.T.forEach(t => { t.b = String(t.cs.length); });
        st.push({ say: N ? `Put ${k} more ${k === 1 ? 'cube' : 'cubes'} on top.` : `Put ${k} ${k === 1 ? 'cube' : 'cubes'} down.`, D: M }); D.from = {}; }
      labelUp(D.T, big ? 11 : 1, R); D.T.forEach(t => { t.cs.forEach(c => { if (c.s === 'new') c.lc = 'b'; }); if (big) t.b = String(t.cs.length); });
      D.ring = { ids: nw.map(c => c.id), c: 'g', dash: true }; D.plus = { id: nw[nw.length - 1].id, t: `+${k}`, c: 'g', far: big };
      st.push({ say: `${N} and ${k} more is ${A(R)}.${k === 1 ? ` ${R} is the next number.` : ''}` + TK.EQ.end(k === 1 ? '1 more is the next number when we count.' : `Count on ${k}: ${runOn(N + 1, R)}.`, `${k} more than ${Bb(N)} is ${Bb(R)}.`), D });
    } else {
      const all = D.T.flatMap(t => t.cs), off = all.slice(R);
      { const M = cl(D), mo = M.T.flatMap(t => t.cs).slice(R); M.ring = { ids: mo.map(c => c.id), c: 'r', dash: true };
        st.push({ say: `Find the top ${k === 1 ? 'cube' : k + ' cubes'}. ${k === 1 ? 'It comes' : 'They come'} off next.`, D: M }); }
      off.forEach(c => { c.s = 'off'; delete c.l; }); all.forEach(c => { delete c.lc; }); if (all[R - 1] && all[R - 1].l) all[R - 1].lc = 'b';
      if (big) D.T.forEach(t => { t.b = String(t.cs.filter(c => c.s !== 'off').length); });
      D.plus = { id: off[off.length - 1].id, t: `−${k}`, c: 'r' };
      st.push({ say: `Take ${k === 1 ? '1 cube' : k + ' cubes'} off. ${A(R)} ${R === 1 ? 'is' : 'are'} left.${k === 1 ? ` ${R} comes just before ${N}.` : ''}` +
        TK.EQ.end(k === 1 ? '1 less is the number just before.' : `Count back ${k} from ${N}.`, `${k} less than ${Bb(N)} is ${Bb(R)}.`), D });
    }
    return st;
  }
  // take away from one tower: the cubes lift off, then count what is left
  function takePlan(a, b) {
    const K = bag(), st = [], R = a - b;
    const D = { T: tensOf(K, a, 0) };
    st.push({ say: `Make ${Y(a)}.`, D });
    const D1 = cl(D), all = D1.T.flatMap(t => t.cs), off = all.slice(R);
    off.forEach(c => { c.s = 'off'; }); D1.plus = { id: off[off.length - 1].id, t: `−${b}`, c: 'r' };
    D1.T.forEach(t => { t.b = null; });
    st.push({ say: `Take away ${Y(b)}: lift ${b === 1 ? '1 cube' : b + ' cubes'} off.`, D: D1 });
    const D2 = cl(D1); D2.T.forEach(t => { t.cs = t.cs.filter(c => c.s !== 'off'); t.b = String(t.cs.length); t.side = 'r'; }); D2.T = D2.T.filter(t => t.cs.length || D2.T.length === 1); D2.plus = null;
    if (R && R <= 10) labelUp(D2.T, 1, R);
    st.push({ say: `${R ? `Count what is left: ${Bb(runOn(1, R))}.` : 'None are left.'} ${a} − ${b} = ${A(R)}.` + TK.EQ.end(`Check: ${R} + ${b} = ${a}.`, `${Bb(a)} take away ${Bb(b)} is ${Bb(R)}.`), D: D2 });
    return st;
  }
  // add two towers: join them (over 10: fill the first tower to a ten), then count on; a ten and more: count on from the ten
  function addPlan(a, b, words) {
    const K = bag(), st = [], R = a + b, dbl = a === b;
    const end = (lead) => lead + TK.EQ.end(dbl ? 'A double is two the same.' : a % 10 === 0 ? 'A ten is 10, so count on from it.' : R > 10 ? 'Make a ten first, then count on.' : `Start at ${a} and count on ${b}.`, dbl ? `Double ${Bb(a)} is ${Bb(R)}.` : `${Bb(a)} and ${Bb(b)} ${words ? 'more ' : ''}is ${Bb(R)}.`);
    if (a % 10 === 0 && a >= 10) {      // 10 and 6: a ten, then count on
      const D = { T: tensOf(K, a, 1).concat([tower(K.C(b, 0), { b: String(b) })]) };
      st.push({ say: `${a === 10 ? 'A ten' : a / 10 + ' tens'}: ${Y(a)} cubes. Then ${Y(b)} more.`, D });
      const M = cl(D); labelUp(M.T, a + 1, -1); st.push({ say: `Start at ${Bb(a)}. Count on: ${Bb(runOn(a + 1, R))}.`, D: M });
      const D1 = cl(D); labelUp(D1.T, a + 1, R);
      st.push({ say: end(`${words ? `${a} and ${b} more` : `${a} + ${b}`} is ${A(R)}.`), D: D1 });
      return st;
    }
    const D = { T: [tower(K.C(a, 0), { b: String(a) }), tower(K.C(b, 1), { b: String(b) })] };
    st.push({ say: `Make ${Y(a)} and ${Y(b)}.`, D });
    const D1 = cl(D), mv = R > 10 ? 10 - a : b, moving = D1.T[1].cs.splice(0, mv);
    D1.T[0].cs.push(...moving);
    if (R > 10) { D1.T[0].b = '10'; D1.T[0].t = { t: '1 ten', c: 'r' }; D1.T[1].b = String(R - 10); }
    else { D1.T = [D1.T[0]]; D1.T[0].b = null; }
    st.push({ say: R > 10 ? `Make a ten: move ${pl(mv, 'cube')} onto the ${a}. 10 and ${R - 10}.` : `Put the ${b} on top of the ${a}.`, D: D1 });
    const D2 = cl(D1);
    if (R > 10) { labelUp(D2.T, 11, R); D2.T[1].side = 'r'; }
    else { labelUp(D2.T, a + 1, R); D2.T[0].b = String(R); }
    st.push({ say: end(R > 10 ? `A ten, then count on: ${Bb(runOn(11, R))}. ${a} + ${b} = ${A(R)}.` : `Count on from ${a}: ${Bb(runOn(a + 1, R))}. ${a} + ${b} = ${A(R)}.`), D: D2 });
    return st;
  }
  // count one number: count up the tower; over 10 a ten (or tens) and the rest, count on
  function countPlan(N, given) {
    const K = bag(), st = [];
    const D = { T: tensOf(K, N, 0) };
    if (N <= 10) {
      D.T[0].b = null; const D1 = cl(D); labelUp(D1.T, 1, N > 1 ? -1 : N); D1.T[0].side = 'l';
      if (N > 1) { const D0 = cl(D); D0.T[0].side = 'l'; D0.T[0].cs[0].l = '1'; st.push({ say: `Start at the bottom. Say ${Bb(1)}.`, D: D0 }); }
      st.push({ say: `Count the cubes from the bottom: ${Bb(runOn(1, N))}.`, D: D1 });
      const D2 = cl(D1); labelUp(D2.T, 1, N); D2.T[0].b = String(N);
      st.push({ say: `The last number is how many: ${A(N)} cubes.` + TK.EQ.end('The last number we say tells how many.', `${Bb(N)} cubes.`), D: D2 });
      return st;
    }
    const t = Math.floor(N / 10), r = N % 10, tw = t === 1 ? 'A ten' : `${t} tens`;
    st.push({ say: `${tw}: ${given ? Y(t * 10) : Bb(Array.from({ length: t }, (_, i) => (i + 1) * 10).join(', '))}.${r ? ' The cubes stay big.' : ''}`, D });
    const D1 = cl(D); if (r) { const M = cl(D); labelUp(M.T, t * 10 + 1, -1); st.push({ say: `Count on from ${Bb(t * 10)}: ${Bb(runOn(t * 10 + 1, N))}.`, D: M }); labelUp(D1.T, t * 10 + 1, N); }
    st.push({ say: `That is ${A(N)}.` + TK.EQ.end('Count the ten as 10, then count on.', r ? `${Bb(t * 10)} and ${Bb(r)} more is ${Bb(N)}.` : `${t === 1 ? '1 ten' : t + ' tens'} is ${Bb(N)}.`), D: D1 });
    return st;
  }
  // odd or even: the cubes in pairs (2 in each column), the one left over
  function oddPlan(N, h) {
    const K = bag(), st = [], p = Math.floor(N / 2), odd = N % 2 === 1;
    const own = h.length <= 3 && h.every(v => v > 0 && v <= 10) && h.reduce((x, y) => x + y, 0) === N;
    const D = { T: own ? h.map((v, i) => tower(K.C(v, i % TCOL.length), { b: String(v) })) : tensOf(K, N, 0) };
    st.push({ say: own && h.length > 1 ? `Make ${Y(N)}: ${h.join(' and ')}.` : `Make ${Y(N)}.`, D });
    const D1 = cl(D); D1.pairs = { boxes: true }; D1.T.forEach(t => t.cs.forEach(c => { c.b = 0; }));
    st.push({ say: 'Make pairs: 2 cubes in each column.', D: D1 });
    const D2 = cl(D1), all = D2.T.flatMap(t => t.cs);
    if (odd) { const L = all[N - 1]; L.s = 'left'; D2.ring = { ids: [L.id], c: 'r' }; D2.more = { t: '1 left', c: 'r', up: true }; D2.note = { t: `${pl(p, 'pair')} and 1 left over` }; }
    else D2.note = { t: `${pl(p, 'pair')}, none left over` };
    st.push({ say: odd ? `${pl(p, 'pair')}, ${Bb('1 left over')}. ${N} is ${A('odd')}.` + TK.EQ.end('Odd: 1 cube has no partner.', `1 left over. ${Bb(N)} is odd.`)
      : `${pl(p, 'pair')}, ${Bb('none left over')}. ${N} is ${A('even')}.` + TK.EQ.end('Even: every cube has a partner.', `No cube left over. ${Bb(N)} is even.`), D: D2 });
    return st;
  }

  // read the problem: which plan, with which numbers (null: no plan)
  function readProb(P, S0) {
    let t = String(P.text || '').replace(/Feedback[\s\S]*$/, '').replace(/\s+/g, ' ');
    // the lesson's title is in the problem's text ("Subtraction - finding the difference", "Fewer, more, same"): its words
    // are not the question's
    const ttl = String(document.title || '').split(' · ')[0].trim();
    if (ttl.length > 3) t = t.replace(new RegExp('((?:\\b(?:I|We|You) Do|Know it|Practice)\\s*)' + ttl.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')), '$1 ');
    const ans = (P.ans || []).map(Number).filter(Number.isFinite), has = v => ans.some(x => Math.abs(x - v) < 1e-9), lands = v => !ans.length || has(v);
    const h0 = S0.tw.map(x => x.length), inH = v => h0.includes(v), sum = h0.reduce((a, b) => a + b, 0);
    const ok = v => Number.isInteger(v) && v >= 0 && v <= 30;
    let m;
    // problems the cubes do not fit: position, inches / cm, times, sharing, ordering, a pattern
    if (/\b(?:inch|inches|cm|centimet\w*|ruler|above|below|behind|in front|next to|position|left of|right of)\b|[×÷]|\btimes\b|groups? of|\bshare|\bdivide|\border\b|pattern|count in \d|count (?:in|by) (?:2|5|10)s|skip/i.test(t)) return null;
    // odd or even (one number)
    if (/\bodd\b|\beven\b/i.test(t)) {
      if (/\b(?:odd|even) numbers\b/i.test(t)) return null;
      m = t.match(/\bis (\d+) (?:an? )?(?:odd|even)\b/i) || t.match(/(?<![\d.])(\d+) is (?:an? )?(?:odd|even) or (?:odd|even)/i) || t.match(/(?<![\d.])(\d+),? (?:odd|even) or (?:odd|even)/i);
      if (!m) return null;
      const N = +m[1];
      if (!ok(N) || N < 2 || (ans.length && !ans.every(v => [N, Math.floor(N / 2), N % 2].includes(v)))) return null;
      return { kind: 'odd', N };
    }
    // 1 more / 1 less than N (1 to 3), comes after / before
    const shift = (k, N, more) => { const R = more ? N + k : N - k; if (k < 1 || k > 3 || !ok(N) || !ok(R) || !(inH(N) || inH(R) || sum === N || sum === R) || !lands(R)) return null; return { kind: 'shift', N, k, more, R }; };
    if ((m = t.match(/(?<![\d.])(\d+) (more|less|fewer) than (\d+)(?!\d)/i))) return shift(+m[1], +m[3], /more/i.test(m[2]));
    if ((m = t.match(/\bcomes? (?:just )?(after|before) (\d+)(?!\d)/i))) return shift(1, +m[2], /after/i.test(m[1]));
    // a sum in the problem (the frame's, else the first in the words), or "10 and 6 make"
    const cand = [];
    const ex = P.ex; if (ex && (ex.op === '+' || ex.op === '-') && !ex.miss && Number.isInteger(ex.a) && Number.isInteger(ex.b)) cand.push({ a: ex.a, op: ex.op, b: ex.b, r: ex.r });
    const re = /(?<![\d.])(\d{1,2})\s*([+−–-])\s*(\d{1,2})(?!\d|\.\d)(?:\s*=\s*(\d{1,2})(?!\d))?/g;
    while ((m = re.exec(t))) { cand.push({ a: +m[1], op: m[2] === '+' ? '+' : '-', b: +m[3], r: m[4] != null ? +m[4] : null }); re.lastIndex = m.index + m[1].length; }
    if ((m = t.match(/\bdouble (\d{1,2})(?!\d)/i)) && !/\bis it a double\b/i.test(t)) cand.push({ a: +m[1], op: '+', b: +m[1], r: null, dbl: true });
    // "6 counters. Add 1 more.": the other tower is the start
    if ((m = t.match(/\badd (\d{1,2}) more\b/i)) && h0.length === 2 && h0.includes(+m[1])) { const k = +m[1], i = h0.indexOf(k) === 1 ? 1 : h0.lastIndexOf(k); cand.push({ a: h0[1 - i], op: '+', b: k, r: null }); }
    if ((m = t.match(/\bstart at (\d{1,2})\.? count on (\d{1,2})(?!\d)(?!\s*(?:counters?|cubes?)? at a time)/i))) cand.push({ a: +m[1], op: '+', b: +m[2], r: null });
    if ((m = t.match(/(?<![\d.])(?<!between )(\d{1,2}) and (\d{1,2}) (?:more )?(?:make|makes|is|are|together)\b/i))) cand.push({ a: +m[1], op: '+', b: +m[2], r: null, words: true });
    const two = (a, b) => { const i = h0.indexOf(a); if (i < 0) return null; const j = h0.findIndex((v, k) => k !== i && v === b); return j < 0 ? null : [i, j]; };
    for (const c of cand) {
      const R = c.op === '+' ? c.a + c.b : c.a - c.b;
      if (!ok(c.a) || !ok(c.b) || c.b < 1 || R < 0 || !ok(R) || (c.r != null && c.r !== R)) continue;
      if (c.op === '+') {
        const fit = two(c.a, c.b) || (h0.length === 1 && [c.a, R].includes(h0[0]));
        if (!fit || c.a > 20 || c.b > 10 || (c.a % 10 && c.a > 10)) continue;
        return lands(R) ? { kind: 'add', a: c.a, b: c.b, R, words: !!c.words, dbl: !!c.dbl } : null;
      }
      const pr = two(c.a, c.b);
      if (pr && c.a >= c.b) return lands(R) ? { kind: 'cmp', h: h0, Q: { kind: 'diff', pair: pr }, eq: [c.a, c.b, R] } : null;
      if (inH(c.a) || (h0.length === 1 && h0[0] === R)) return lands(R) ? { kind: 'take', a: c.a, b: c.b, R } : null;
    }
    if (/\d\s*[+−–]\s*\d/.test(t)) return null;      // a sum that does not fit the towers
    // take away from one tower: "Take 2 cubes away"
    if ((m = t.match(/\btake (\d+) (?:cubes? )?(?:away|off)\b/i) || t.match(/\btake away (\d+)\b/i)) && h0.length === 1 && h0[0] >= +m[1]) { const R = h0[0] - +m[1]; return lands(R) ? { kind: 'take', a: h0[0], b: +m[1], R } : null; }
    // compare the towers
    const towersOk = h0.length >= 2 && h0.length <= 5 && h0.every(v => v >= 0 && v <= 20);
    const diffW = /how many (?:more|fewer|less)\b|how much (?:more|less|heavier|lighter|taller|shorter|longer)|\bdifference\b|how many (?:were |are )?taken away/i.test(t);
    if (diffW && towersOk) {
      let pr = null;
      if (h0.length === 2) pr = h0[0] >= h0[1] ? [0, 1] : [1, 0];
      else {      // a block diagram: the two towers whose difference is the answer (both given in the answers)
        const L = []; h0.forEach((x, i) => h0.forEach((y, j) => { if (x > y && has(x - y) && has(x) && has(y)) L.push([i, j]); }));
        const vals = new Set(L.map(p => h0[p[0]] + ',' + h0[p[1]])); if (vals.size === 1) pr = L[0];
      }
      if (!pr || h0[pr[1]] < 1) return null;
      const d = h0[pr[0]] - h0[pr[1]]; if (!lands(d)) return null;
      return { kind: 'cmp', h: h0, Q: { kind: 'diff', pair: pr, dim: h0.length > 2, away: /taken away/i.test(t), fewer: /how many (?:fewer|less)\b/i.test(t) }, eq: [h0[pr[0]], h0[pr[1]], d] };
    }
    const bigRe = /(?<![a-z])(heav(?:ier|iest)|tall(?:er|est)|long(?:er|est)|more|most|bigg(?:er|est)|great(?:er|est)|larg(?:er|est))/gi;
    const smallRe = /(?<![a-z])(light(?:er|est)|short(?:er|est)|fewe(?:r|st)|less(?!on)|least|small(?:er|est))/gi;
    const bigW = (t.match(bigRe) || []).map(x => x.toLowerCase()), smallW = (t.match(smallRe) || []).map(x => x.toLowerCase());
    // the problem's own words: "less than / greater than", "greater", "bigger"
    const numF = /greater than|less than/i.test(t) ? 'than' : /capacity/i.test(t) ? 'capacity' : /great/i.test(t) ? 'greater' : 'number';
    const fam = w => /heav|light/.test(w) ? 'mass' : /tall/.test(w) ? 'height' : /long/.test(w) ? 'length' : /short/.test(w) ? (/tall/i.test(t) || !/long/i.test(t) ? 'height' : 'length') : /bigg|great|larg|small|^big$/.test(w) || numF === 'than' && /less/.test(w) ? numF : 'count';
    const allW = bigW.concat(smallW), famOf = () => { if (numF === 'than') return 'than'; for (const f of ['mass', 'height', 'length', numF, 'count']) if (allW.some(w => fam(w) === f)) return f; return 'count'; };
    if (towersOk && (allW.length || /\bsame\b|\bequal\b|[<>]|\ba double\b|\b(?:tall|long|heavy|light|short)\?|\b(?:find|circle) the (?:tall|short|long|heavy|light) /i.test(t))) {
      let h = h0;
      if (h.length >= 3 && new Set(h).size === 2 && h.length === 3) h = [...new Set(h)];     // "Circle the bigger number: 12 17" on 12, 17, 12
      if (h.some(v => v < 1)) return null;
      const tf = /tiny says|true or false|\btrue\b.*\bfalse\b/i.test(t);
      if (/\bhow many\b/i.test(t)) return null;      // "How many marbles does Khawla have?": a count, not which is more
      const dd = Math.max(...h) - Math.min(...h); if (ans.length && !ans.every(v => h.includes(v) || v === dd)) return null;
      if (h.length === 2) {
        const pr = h[0] >= h[1] ? [0, 1] : [1, 0], d = h[pr[0]] - h[pr[1]];
        const fit = vals => !ans.length || ans.every(v => vals.includes(v));
        if (tf) return fit([h[0], h[1], d]) ? { kind: 'cmp', h, Q: { kind: 'tf', pair: pr, fam: famOf() }, eq: [h[pr[0]], h[pr[1]], d] } : null;
        if (/[<>]/.test(t) || /\bsign\b/i.test(t) && /greater than|less than|equal/i.test(t)) return fit([h[0], h[1]]) ? { kind: 'cmp', h, Q: { kind: 'sign', pair: pr }, sign: true } : null;
        // "Are the 2 groups equal?", "Is it a double?": yes or no
        const dq = /\bis it a double\b/i.test(t);
        if (dq || /\b(?:are|is) (?:the |they |it )?(?:\d+ )?(?:\w+ )?(?:equal|the same)\?/i.test(t)) return fit([h[0], h[1]]) ? { kind: 'cmp', h, Q: { kind: 'eqq', pair: pr, dbl: dq } } : null;
        const qw = t.match(/\b(?:who|which(?: \w+)?) (?:has|is|weighs|holds|have|are) (?:the )?(more|fewer|less|heavier|lighter|taller|shorter|longer|bigger|smaller|greater|tall|long|heavy|light|short)\b/i) ||
          t.match(/\bcircle the (?:\w+ )?(?:with )?(more|fewer|heavier|lighter|taller|shorter|longer|bigger|smaller|greater)\b/i) ||
          t.match(/\b(?:find|circle) the (tall|short|long|heavy|light)(?:er)? (?:tower|pencil|flower|ribbon|one|train|line|snake|stick|tree|box)\b/i);
        if (qw) {
          const w = qw[1].toLowerCase().replace(/^(tall|long|short|light)$/, '$1er').replace(/^heavy$/, 'heavier'), big = /more|heav|tall|long|bigg|great/.test(w), a = big ? pr[0] : pr[1];
          if (!d || (ans.length && !has(h[a]))) return null;
          return { kind: 'cmp', h, Q: { kind: 'which', pair: pr, big, fam: fam(w) } };
        }
        const choose = (bigW.length && smallW.length) || /circle the word/i.test(t);
        if (choose) {
          if (!d && !/same\b/i.test(t)) return null;      // "fewermoresame": the choices are glued
          // the subject: "Rami has ..." (a name with its number), else the first tower
          const nm = {}; let x; const nre = /\b([A-Z][a-z]+) has (\d+)\b/g; while ((x = nre.exec(t))) nm[x[1]] = +x[2];
          let subj = 0, names = null; const sm = t.match(/\b([A-Z][a-z]+) has (?:\.\.\.|…|_+)/);
          const keys = Object.keys(nm);
          if (keys.length === 2 && nm[keys[0]] === h[0] && nm[keys[1]] === h[1]) { names = keys; if (sm && keys.includes(sm[1])) subj = keys.indexOf(sm[1]); }
          return fit([h[0], h[1]]) ? { kind: 'cmp', h, Q: { kind: 'word', pair: pr, fam: famOf(), subj, names } } : null;
        }
        if (!d || (bigW.length && smallW.length) || !allW.length) return null;
        const big = bigW.length > 0, a = big ? pr[0] : pr[1];
        if (ans.length && !has(h[a])) return null;
        return { kind: 'cmp', h, Q: { kind: 'which', pair: pr, big, fam: famOf() } };
      }
      // 3 or more towers: the tallest / the most / the least
      const sup = allW.filter(w => /est$|most|least/.test(w));
      if (!sup.length || (bigW.some(w => /est$|most/.test(w)) && smallW.some(w => /est$|least/.test(w)))) return null;
      const big = bigW.some(w => /est$|most/.test(w)), v = big ? Math.max(...h) : Math.min(...h);
      if (h.filter(x => x === v).length !== 1 || (ans.length && !has(v))) return null;
      return { kind: 'cmp', h, Q: { kind: 'most', a: h.indexOf(v), big, fam: famOf() } };
    }
    // count: "Count the cubes", "How many cubes?"
    if ((m = t.match(/(?<![\d.])1 (?:full )?ten(?: frame)? and (\d)(?: ones?)?\b/i)) && h0.length === 2 && h0[0] === 10 && h0[1] === +m[1]) return lands(sum) ? { kind: 'add', a: 10, b: h0[1], R: sum, words: true, count: true } : null;
    if (/\bcount\b|how many (?:cubes|blocks)|how many now/i.test(t)) {
      if (h0.length === 1 && h0[0] >= 2) return lands(h0[0]) ? { kind: 'count', N: h0[0] } : null;
      if (h0.length === 2 && h0[0] % 10 === 0 && h0[0] >= 10 && h0[1] >= 1 && h0[1] <= 10 && sum <= 30) return lands(sum) ? { kind: 'add', a: h0[0], b: h0[1], R: sum, words: true, count: true } : null;
    }
    return null;
  }
  /* ---- more kinds (21 Dec): order, a count with a gap, equal groups, halves and sharing, times as many, matching, the same
     two, a ten and some more, the missing part, the mean, small rods in a long rod, the whole and its parts */
  const E0 = () => TK.EQ, WD = x => `<span class="eq-w">${x}</span>`, IS = '<span class="eq-op">=</span>';
  const and = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  // the numbers of `set` said in the words, also when they are glued ("1098" = 10, 9, 8)
  function saidIn(text, set) {
    const S = new Set(set), out = new Set();
    const cut = (s, i, acc) => { if (i === s.length) return acc; for (const L of [2, 1]) { const v = s.slice(i, i + L); if (v.length === L && S.has(+v) && String(+v) === v) { const r = cut(s, i + L, acc.concat(+v)); if (r) return r; } } return null; };
    (text.match(/\d+/g) || []).forEach(r => { const g = cut(r, 0, []); if (g) g.forEach(v => out.add(v)); });
    return out;
  }
  const EXTRA = {
    // towers in order: the first one goes to the front, then the rest
    order(h, big, w) {
      const K = bag(), n = h.length, L = h.map((v, i) => i).sort((a, b) => big ? h[b] - h[a] : h[a] - h[b]), S = L.map(i => h[i]);
      const D = { T: h.map((v, i) => tower(K.C(v, i), { b: String(v) })) };
      const D1 = cl(D), f = L[0]; D1.T = [D1.T[f]].concat(D1.T.filter((t, i) => i !== f)); D1.ring = { ids: D1.T[0].cs.map(c => c.id), c: 'g' };
      const D2 = cl(D); D2.T = L.map(i => cl(D.T[i]));
      return { st: [{ say: `Make the towers: ${h.map(Y).join(', ')}. Line up the bottoms.`, D }, { say: `Find the ${w}: ${Bb(S[0])}. Put it first.`, D: D1 },
        { say: `Then put the ${n > 3 ? 'others' : 'other 2'} in order: ${A(S.join(', '))}.` + E0().end(`Each tower is ${big ? 'lower' : 'higher'} than the one before.`, `The ${w} is first: ${Bb(S.join(', '))}.`), D: D2 }],
      eq: done => `${WD(`From the ${w}:`)}${S.map(v => E0().a(v, done)).join(WD(','))}` };
    },
    // a count with a gap: stairs of towers, each 1 more (or 1 less)
    stairs(seq, miss, tf) {
      if (seq.length > 6) {      // a long count: only the towers next to the missing one, so the cubes stay big
        const ix = miss.map(v => seq.indexOf(v)), a = Math.max(0, Math.min(...ix) - 2), b = Math.min(seq.length, Math.max(...ix) + 3); if (b - a >= 3) seq = seq.slice(a, b);
      }
      const K = bag(), up = seq[1] > seq[0], M = new Set(miss), w = up ? 'more' : 'less';
      const cubes = seq.map(v => K.C(v, 0)), mk = full => ({ T: seq.map((v, i) => M.has(v) && !full ? tower([], { b: '?' }) : tower(cl(cubes[i]).map(c => (M.has(v) ? Object.assign(c, { b: 2 }) : c)), { b: String(v) })) });
      const D = mk(false), i0 = seq.findIndex((v, i) => M.has(v)), D1 = mk(false), from = i0 > 0 ? seq[i0 - 1] : seq[i0 + 1], j = i0 > 0 ? i0 - 1 : i0 + 1;
      if (D1.T[j].cs.length) D1.ring = { ids: D1.T[j].cs.map(c => c.id), c: 'g' };
      const D2 = mk(true); D2.from = {}; D2.ring = { ids: D2.T[i0].cs.map(c => c.id), c: 'b' }; if (M.size > 1) D2.ring = { ids: seq.flatMap((v, i) => M.has(v) ? D2.T[i].cs.map(c => c.id) : []).slice(0, 0), c: 'b' };
      const known = seq.filter(v => !M.has(v)), rel = i0 > 0 ? w : up ? 'less' : 'more', ms = and(miss);
      return { st: [{ say: `Make a tower for each number: ${known.map(Y).join(', ')}. ${M.size > 1 ? 'Some are' : 'One is'} missing.`, D },
        { say: `Each tower is ${Bb('1 ' + w)} than the one before. Look at ${Bb(from)}. The missing one is 1 ${rel}.`, D: D1 },
        { say: (tf ? `${A('No')}. ${ms} ${M.size > 1 ? 'are' : 'is'} missing. Count: ${seq.join(', ')}.` : `The missing ${M.size > 1 ? 'numbers are' : 'number is'} ${A(ms)}.`) + E0().end(`When we count ${up ? 'on' : 'back'}, each number is 1 ${w}.`, `Count ${up ? 'on' : 'back'}: ${Bb(seq.join(', '))}.`), D: D2 }],
      eq: tf ? done => `${known.map(v => E0().g(v)).join(WD(','))}${WD('right?')}${E0().a('No', done)}` : done => seq.map(v => M.has(v) ? E0().a(v, done) : E0().g(v)).join(WD(',')) };
    },
    groups(h, ask, said) {
      const K = bag(), same = h.every(v => v === h[0]), n = h.length, half = ask === 'half', lo = Math.min(...h);
      const D = { T: h.map((v, i) => tower(K.C(v, i), { b: String(v) })) }, D1 = cl(D); D1.line = { j: lo, i0: 0, i1: n - 1 };
      const D2 = cl(D1), odd = h.findIndex(v => v !== lo); if (!same) { D2.ring = { ids: D2.T[odd].cs.slice(lo).map(c => c.id), c: 'r' }; }
      const sum = h.reduce((a, b) => a + b, 0), st = [{ say: `Make a tower for each group: ${h.map(Y).join(', ')}.`, D }, { say: 'Line up the bottoms. Look across the tops.', D: D1 }];
      const yes = said ? same && n === said[0] && h[0] === said[1] : same;
      let say, eq;
      if (ask === 'count') { D2.note = { t: `${n} groups of ${h[0]}`, c: 'k' }; say = `The tops are level. ${A(n)} equal groups of ${A(h[0])}.` + E0().end('Equal groups have the same number in each group.', `${Bb(n)} equal groups of ${Bb(h[0])}.`); eq = done => `${E0().a(n, done)}${WD('equal groups of')}${E0().a(h[0], done)}`; }
      else if (ask === 'halfof') { D2.note = { t: `${h[0]} and ${h[1]} make ${sum}`, c: 'k' }; say = `The tops are level, so each group is half. ${h[0]} and ${h[1]} make ${sum}. Half of ${A(sum)} is ${h[0]}.` + E0().end('2 equal groups are 2 halves.', `Half of ${Bb(sum)} is ${Bb(h[0])}.`); eq = done => `${E0().g(h[0])}${WD('is half of')}${E0().a(sum, done)}`; }
      else { const q = half ? 'halves?' : 'equal?'; say = (same ? 'The tops are level. ' : 'The tops are not level. ') + (said ? `${n} groups of ${h[0]}: ` : `The groups are ${same ? '' : 'not '}${half ? 'halves' : 'equal'}: `) + `${A(yes ? 'Yes' : 'No')}.` + E0().end(half ? 'Halves are 2 equal groups.' : 'Equal groups have the same number in each group.', same ? `Level tops. ${half ? 'They are halves' : 'Equal groups'}.` : `Not level. Not ${half ? 'halves' : 'equal'}.`);
        eq = done => `${h.map(v => E0().g(v)).join(WD(','))}${WD(q)}${E0().a(yes ? 'Yes' : 'No', done)}`; }
      st.push({ say, D: D2 }); return { st, eq };
    },
    // N shared into g equal groups (half of N: 2 groups)
    share(N, g, mode) {
      const K = bag(), q = N / g, cs = K.C(N, 0), D = { T: [tower(cl(cs), { b: String(N) })] };
      const D1 = { T: Array.from({ length: g }, (_, i) => tower(cl(cs).filter((c, k) => k % g === i).map(c => Object.assign(c, { b: g === 2 ? [4, 2][i] : i })), { b: null })) };
      const D2 = cl(D1); D2.T.forEach(t => { t.b = String(q); }); if (g > 1) D2.line = { j: q, i0: 0, i1: g - 1 };
      const dbl = mode === 'dbl', half = mode === 'half';
      return { st: [{ say: `Make ${Y(N)}.`, D }, { say: `${dbl ? 'A double is 2 the same. ' : ''}Share the cubes into ${Bb(g + ' equal towers')}, one at a time.`, D: D1 },
        { say: (dbl ? `${q} + ${q} = ${N}. The number is ${A(q)}.` : half ? `Each tower has ${q}. Half of ${N} is ${A(q)}.` : `Each tower has ${A(q)}.`) + E0().end(dbl ? 'A double is 2 the same.' : half ? 'Half is 1 of 2 equal parts.' : 'Equal towers have the same number of cubes.', dbl ? `Double ${Bb(q)} is ${Bb(N)}.` : half ? `Half of ${Bb(N)} is ${Bb(q)}.` : `${Bb(N)} in ${Bb(g)} equal groups is ${Bb(q)} each.`), D: D2 }],
      eq: dbl ? done => `${E0().a(q, done)}${E0().op('+')}${E0().a(q, done)}${IS}${E0().g(N)}` : half ? done => `${WD('Half of')}${E0().g(N)}${IS}${E0().a(q, done)}` : done => `${E0().g(N)}${E0().op('÷')}${E0().g(g)}${IS}${E0().a(q, done)}` };
    },
    // k times as many as s: k towers of s; ask 'big' (how many), 'k' (how many times)
    times(s, k, ask, tf) {
      const K = bag(), one = K.C(s, 4), big = Array.from({ length: k }, () => K.C(s, 2)), B = s * k, D = { T: [tower(cl(one), { b: String(s) })] };
      const tw = k === 2 ? 'twice' : `${k} times`;
      if (ask === 'k') {
        D.T.push(tower(big.flat().map(c => cl(c)), { b: String(B) }));
        const D1 = { T: [tower(cl(one), { b: String(s) })].concat(big.map(g => tower(cl(g), { b: String(s) }))) };
        const D2 = cl(D1); D2.T.slice(1).forEach((t, i) => { t.t = { t: String(i + 1), c: 'b' }; });
        return { st: [{ say: `Make ${Y(s)} and ${Y(B)}.`, D }, { say: `Break the ${B} into towers of ${Bb(s)}.`, D: D1 },
          { say: `Count the towers of ${s}: ${Bb(runOn(1, k))}. ${B} is ${A(k)} times as many as ${s}.` + E0().end(`${k} towers of ${s} make ${B}.`, `${Bb(B)} is ${Bb(k)} times as many as ${Bb(s)}.`), D: D2 }],
        eq: done => `${E0().g(B)}${WD('is')}${E0().a(k, done)}${WD('times as many as')}${E0().g(s)}` };
      }
      const D1 = { T: [tower(cl(one), { b: String(s) })].concat(big.map(g => tower(cl(g), { b: null }))) }, D2 = cl(D1);
      D2.T.slice(1).forEach((t, i) => { t.b = String(s * (i + 1)); });
      return { st: [{ say: `Make ${Y(s)}. This is 1 tower.`, D }, { say: `${cap(tw)} as many: make ${Bb(k + ' towers')} of ${s}.`, D: D1 },
        { say: `Count in ${s}s: ${Array.from({ length: k - 1 }, (_, i) => s * (i + 1)).join(', ')}, ${B}. ${cap(tw)} as many as ${s} is ${A(B)}${tf != null ? ` (not ${tf})` : ''}.` + E0().end(`${k} × ${s} = ${B}.`, `${cap(tw)} ${Bb(s)} is ${Bb(B)}.`), D: D2 }],
      eq: done => `${E0().g(k)}${E0().op('×')}${E0().g(s)}${IS}${E0().a(B, done)}` };
    },
    // "Can each dog have a bone?": the first tower is who, the second is what they get
    match(h) {
      const K = bag(), yes = h[1] >= h[0], d = Math.abs(h[0] - h[1]), lo = Math.min(...h), i = h[0] > h[1] ? 0 : 1;
      const D = { T: h.map((v, j) => tower(K.C(v, j ? 2 : 4), { b: String(v) })) }, D1 = cl(D); D1.line = { j: lo, i0: 0, i1: 1 };
      const D2 = cl(D1); if (d) { D2.ring = { ids: D2.T[i].cs.slice(lo).map(c => c.id), c: yes ? 'g' : 'r' }; D2.more = { t: yes ? `${d} left over` : `${d} with none`, c: yes ? 'g' : 'r', up: i === 1 }; }
      return { st: [{ say: `Make a tower for each group: ${Y(h[0])} and ${Y(h[1])}.`, D }, { say: `Match 1 to 1. ${Bb(lo)} ${lo === 1 ? 'pair matches' : 'pairs match'}.`, D: D1 },
        { say: `${d ? (yes ? `${d} left over. ` : `${d} ${d === 1 ? 'has' : 'have'} no partner. `) : 'None left over. '}Can each one have 1? ${A(yes ? 'Yes' : 'No')}.` + E0().end(yes ? 'Every one has a partner.' : `There are only ${h[1]} for ${h[0]}.`, `Match 1 to 1. ${yes ? 'Yes, enough' : 'No, not enough'}.`), D: D2 }],
      eq: done => `${E0().g(h[0])}${WD('and')}${E0().g(h[1])}${WD('1 each?')}${E0().a(yes ? 'Yes' : 'No', done)}` };
    },
    same(h, v, w) {
      const K = bag(), D = { T: h.map((x, i) => tower(K.C(x, i), { b: String(x) })) }, D1 = cl(D); D1.line = { j: v, i0: 0, i1: h.length - 1 };
      const D2 = cl(D1); D2.T.forEach(t => { if (t.cs.length !== v) t.dim = true; else t.t = { t: 'same', c: 'b' }; });
      const nm = h.map((x, i) => x === v ? CN[i % 8] : 0).filter(Boolean);
      return { st: [{ say: 'Line up the bottoms.', D }, { say: 'Look across. Which 2 tops are level?', D: D1 }, { say: `The ${nm[0]} one and the ${nm[1]} one are the same ${w}: ${A(v)} and ${A(v)}.` + E0().end('The tops are level, so they are the same.', `${Bb(v)} and ${Bb(v)} are the same.`), D: D2 }],
      eq: done => `${WD('The same:')}${E0().a(v, done)}${WD('and')}${E0().a(v, done)}` };
    },
    // 16 is 10 and 6
    ten(N) {
      const K = bag(), r = N - 10, D = { T: [tower(K.C(10, 1), { b: '10', t: { t: '1 ten', c: 'r' } })] }, D1 = cl(D), nw = K.C(r, 3);
      D1.T.push(tower(nw, { b: null })); labelUp(D1.T, 11, -1); const D2 = cl(D1); D2.T[1].b = String(r); D2.note = { t: `10 and ${r} is ${N}`, c: 'k' };
      return { st: [{ say: `Make a tower of ${Bb(10)}.`, D }, { say: `Count on to ${N}: ${Bb(runOn(11, N))}.`, D: D1 }, { say: `${N} is 10 and ${A(r)}.` + E0().end('A ten, then some more.', `${Bb(N)} is ${Bb(10)} and ${Bb(r)}.`), D: D2 }],
      eq: done => `${E0().g(N)}${IS}${E0().g(10)}${WD('and')}${E0().a(r, done)}` };
    },
    // a and ? make W
    miss(a, W0) {
      const K = bag(), r = W0 - a, two = W0 > 12, base = K.C(a, 4), nw = K.C(r, 2), put = (all, o) => two ? [all.slice(0, 10), all.slice(10)].filter(x => x.length).map(cs => tower(cs, { b: o })) : [tower(all, { b: o })];
      const D = { T: put(cl(base), null) }; D.T[D.T.length - 1].b = two ? null : String(a);
      const all = cl(base).concat(cl(nw)); all.forEach((c, i) => { if (i >= a) c.l = String(i + 1); });
      const D1 = { T: put(all, null) }, D2 = cl(D1); let v = 0; D2.T.forEach(t => t.cs.forEach(c => { v++; if (v > a) c.l = String(v - a); }));
      D2.note = { t: `${a} and ${r} make ${W0}`, c: 'k' };
      return { st: [{ say: `Make ${Y(a)}.`, D }, { say: `Count on to ${Y(W0)}: ${Bb(runOn(a + 1, W0))}.`, D: D1 }, { say: `Count the green cubes: ${Bb(runOn(1, r))}. ${a} and ${A(r)} make ${W0}.` + E0().end(`${W0} − ${a} = ${r}.`, `${Bb(a)} and ${Bb(r)} make ${Bb(W0)}.`), D: D2 }],
      eq: done => `${E0().g(a)}${E0().op('+')}${E0().a(r, done)}${IS}${E0().g(W0)}` };
    },
    // the mean: move cubes until the towers are level
    mean(h) {
      const n = h.length, S = h.reduce((a, b) => a + b, 0), q = S / n, K = bag(), D = { T: h.map((v, i) => tower(K.C(v, i), { b: String(v) })) };
      const D1 = cl(D), D1a = cl(D); D1a.line = { j: q, i0: 0, i1: n - 1 };
      const extra = []; D1.T.forEach(t => { if (t.cs.length > q) extra.push(...t.cs.splice(q)); }); const mv = extra.length; D1.T.forEach(t => { while (t.cs.length < q) t.cs.push(extra.pop()); t.b = null; });
      const D2 = cl(D1); D2.line = { j: q, i0: 0, i1: n - 1 }; D2.T.forEach(t => { t.b = String(q); });
      return { st: [{ say: `Make the towers: ${h.map(Y).join(', ')}.`, D }, { say: `Make them level: move ${pl(mv, 'cube')} from tall towers to short towers.`, D: D1 },
        { say: `The towers are level: ${Bb(q)} in each. The mean is ${A(q)}.` + E0().end(`Check: ${S} ÷ ${n} = ${q}.`, `Share them equally. The mean is ${Bb(q)}.`), D: D2 }],
      eq: done => `${WD('Mean of')}${h.map(v => E0().g(v)).join(WD(','))}${IS}${E0().a(q, done)}` };
    },
    // small rods end to end make the long rod
    train(h) {
      const K = bag(), n = h.length, w = h[0], B = n * w, D = { T: h.map((v, i) => tower(K.C(v, i % 2 ? 4 : 2), { b: null })) };
      const D1 = { T: [tower(cl(D.T).flatMap(t => t.cs), { b: null }), tower(K.C(B, 5), { b: null })] }, D2 = cl(D1);
      D2.T[0].cs.forEach((c, i) => { if ((i + 1) % w === 0) c.l = String((i + 1) / w); }); D2.T[0].side = 'l'; D2.line = { j: B, i0: 0, i1: 1 };
      return { st: [{ say: `These are the small rods. Each one is ${Bb(w)} long.`, D }, { say: 'Put them end to end, next to the long rod.', D: D1 }, { say: `They match. Count the small rods: ${Bb(runOn(1, n))}. ${A(n)} small rods make 1 long rod.` + E0().end('The ends are level, so the lengths are the same.', `${Bb(n)} small rods make 1 long rod.`), D: D2 }],
      eq: done => `${E0().a(n, done)}${WD('small rods = 1 long rod')}` };
    },
    // the whole and its 2 parts
    whole(p, q) {
      const K = bag(), N = p + q, cs = K.C(p, 4).concat(K.C(q, 2)), D = { T: [tower(cl(cs).slice(0, p), { b: String(p) }), tower(cl(cs).slice(p), { b: String(q) })] };
      const D1 = { T: [tower(cl(cs), { b: null })] }, D2 = cl(D1); D2.T[0].b = String(N); D2.ring = { ids: D2.T[0].cs.map(c => c.id), c: 'b' }; D2.more = { t: 'whole', c: 'b' };
      return { st: [{ say: `Make the parts: ${Y(p)} and ${Y(q)}.`, D }, { say: 'Put the parts together. This is all of it.', D: D1 }, { say: `The whole is ${A(N)}. The parts are ${p} and ${q}.` + E0().end('The whole is all of the parts together.', `${Bb(p)} and ${Bb(q)} make ${Bb(N)}.`), D: D2 }],
      eq: done => `${WD('Parts')}${E0().g(p)}${WD('and')}${E0().g(q)}${WD('whole')}${E0().a(N, done)}` };
    },
    // 7 and 8: a double and 1 more
    near(a, claim) {
      const K = bag(), R = 2 * a + 1, D = { T: [tower(K.C(a, 4), { b: String(a) }), tower(K.C(a + 1, 2), { b: String(a + 1) })] }, D1 = cl(D); D1.line = { j: a, i0: 0, i1: 1 };
      const D2 = cl(D1); D2.ring = { ids: [D2.T[1].cs[a].id], c: 'g' }; D2.more = { t: '1 more', c: 'g', up: true }; D2.note = { t: `${a} + ${a} = ${2 * a}, and 1 more is ${R}`, c: 'k' };
      const yes = claim == null || claim === R;
      return { st: [{ say: `Make ${Y(a)} and ${Y(a + 1)}.`, D }, { say: `Look across: ${a} and ${a} are a double. ${a} + ${a} = ${Bb(2 * a)}.`, D: D1 },
        { say: (claim == null ? `There is 1 more, so ${A(`${a} + ${a + 1}`)} is a near double.` : `1 more is ${R}. Is it ${claim}? ${A(yes ? 'Yes' : 'No')}.`) + E0().end('A near double is a double and 1 more.', `Double ${Bb(a)} and 1 more is ${Bb(R)}.`), D: D2 }],
      eq: claim == null ? done => `${WD('Near double:')}${E0().a(`${a} + ${a + 1}`, done)}` : done => `${WD('Double')}${E0().g(a)}${WD('and 1 more is')}${E0().g(claim)}${E0().a(yes ? 'Yes' : 'No', done)}` };
    },
    // measure with cubes, or count them out; ask: { said } a claim to check
    measure(N, o) {
      const st = countPlan(N, false), L = st[st.length - 1], yes = o.said == null || o.said === N, u = o.unit;
      const D0 = cl(st[0].D); D0.T.forEach(t => t.cs.forEach(c => { delete c.l; delete c.lc; }));
      if (N <= 10) st.unshift({ say: o.make ? `Get ${Y(N)} cubes. Make a tower.` : 'Make a tower with the same number of cubes.', D: D0 });
      if (o.said != null) { L.say = `It is ${N} ${u}. Is it ${o.said}? ${A(yes ? 'Yes' : 'No')}.` + E0().end('The last number we say tells how many.', `It is ${Bb(N)} ${u}.`); }
      else L.say = L.say.replace(' cubes.', ` ${u}.`);
      return { st, eq: o.said != null ? done => `${WD('Is it')}${E0().g(o.said)}${WD(u + '?')}${E0().a(yes ? 'Yes' : 'No', done)}` : o.make ? done => `${WD('Make')}${E0().g(N)}${WD('Count:')}${E0().a(N, done)}` : done => `${WD('How many ' + u + '?')}${E0().a(N, done)}` };
    },
  };
  function extraProb(P, S0) {
    let t = String(P.text || '').replace(/Feedback[\s\S]*$/, '').replace(/MMake it.*?KKnow it/, ' ').replace(/\s+/g, ' ');
    const ttl = String(document.title || '').split(' · ')[0].trim(); if (ttl.length > 3) t = t.replace(new RegExp('((?:Do|it|Practice)\\s*)' + ttl.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')), '$1 ');
    const ans = (P.ans || []).map(Number).filter(Number.isFinite), has = v => ans.includes(v), lands = v => !ans.length || has(v);
    const h = S0.tw.map(x => x.length), n = h.length, one = n === 1 ? h[0] : 0, sum = h.reduce((a, b) => a + b, 0), all = [...h].sort((a, b) => a - b), same = h.every(v => v === h[0]);
    const X = EXTRA, yn = /yes ?(?:or )?no|true(?: or)? ?false|\bis \w+ right\b/i.test(t); let m;
    if (/\b(?:above|below|behind|in front|left or right|arrow|inch|inches|number line|clock)\b/i.test(t)) return null;
    const run = n >= 3 && all.every((v, i) => !i || v === all[i - 1] + 1);
    // order
    if (n >= 3 && n <= 5 && new Set(h).size === n && !(run && h.every((v, i) => v === all[i])) && /\border\b|in order|find the (?:tallest|longest)[^]*find the shortest/i.test(t + ' ' + ttl) && !/what could|letters? [A-Z]\?/i.test(t)) {
      m = t.match(/smallest|shortest|lightest|least|lowest|fewest|greatest|tallest|longest|heaviest|biggest|largest|most/i); if (!m && !/\border\b/i.test(t)) return null;
      const w = m ? m[0].toLowerCase() : 'smallest'; if (ans.length && !ans.every(v => h.includes(v))) return null;
      return X.order(h, /great|tall|long|heav|bigg|larg|most/.test(w), w);
    }
    // a count on or back with a gap
    if (run && all[0] >= 1 && !/\bpart\b|graph|diagram/i.test(t)) {
      const back = /count(?:s|ing)? back|backward|1 less|less each/i.test(t + ' ' + ttl) || /(?<!\d)(\d+), (\d+),/.test(t) && +RegExp.$1 > +RegExp.$2;
      const D0 = (t.match(/(?<!\d)(\d{1,2}), (\d{1,2}), (\d{1,2}), ?(?!\d| ?,)/) || []).slice(1).map(Number);
      if (D0.length === 3 && Math.abs(D0[1] - D0[0]) === 1 && D0[2] - D0[1] === D0[1] - D0[0] && !/, , |, \d+ \d/.test(t.slice(0, t.indexOf(D0[2] + ',') + 6).replace(/, $/, ''))) {      // "6, 7, 8,": the next number
        const d = D0[1] - D0[0], z = D0[2] + d; if (z >= 1 && z <= 20 && lands(z)) return X.stairs(D0.concat(z), [z]);
      }
      const seq = back && !/(?<!\d)(\d+), (\d+),/.test(t) ? [...all].reverse() : back && +(t.match(/(?<!\d)(\d+), (\d+),/) || [0, 9, 1])[1] > +(t.match(/(?<!\d)(\d+), (\d+),/) || [0, 9, 1])[2] ? [...all].reverse() : all;
      const tf = yn && /count/i.test(t), S = saidIn(t.replace(/from (\d+) to \d+|\bon to \d+/i, '$1').replace(/★/g, ' '), all);
      const gone = /missing (?:rod|tower)|tower is missing|which one\?/i.test(t) && P.ans && +P.ans.find(v => h.includes(+v));
      let miss = gone ? [gone] : seq.filter(v => ans.length && !tf ? has(v) && !(S.has(v) && !t.includes('??')) : !S.has(v));
      if (!miss.length && ans.length && !tf) miss = seq.filter(has);
      if (tf && !miss.length) return null;
      if (!miss.length || miss.length >= seq.length || seq.length > 11) return null;
      return X.stairs(seq, miss, tf);
    }
    // "1 more than __ is 5"
    if ((m = t.match(/\b1 (more|less) than (?:_+ )?is (\d+)/i))) { const R = +m[2], more = /more/i.test(m[1]), N = more ? R - 1 : R + 1; if (!lands(N) || N < 1 || N > 10 || !h.includes(N)) return null;
      const z = X.stairs(more ? [N, R] : [N, R], [N]); z.st[0].say = `Make ${Y(R)}. We do not know the number before it.`.replace('before it', more ? 'that is 1 less' : 'that is 1 more'); z.st[1].say = `${R} is 1 ${more ? 'more' : 'less'}, so ${more ? 'take 1 cube off' : 'put 1 cube on'}.`; z.st[2].say = `1 ${more ? 'more' : 'less'} than ${A(N)} is ${R}.` + TK.EQ.end(`${N} and ${R} are next to each other when we count.`, `1 ${more ? 'more' : 'less'} than ${Bb(N)} is ${Bb(R)}.`); z.eq = done => `${WD(`1 ${more ? 'more' : 'less'} than`)}${E0().a(N, done)}${WD('is')}${E0().g(R)}`; return z; }
    // times as many
    if (n === 2 && !same && h[1] && h[0] && (/times (?:as|the)|twice/i.test(t + ' ' + ttl) || /scaling/i.test(ttl))) {
      const B = Math.max(...h), s = Math.min(...h), k = B / s; if (B > 24 || k > 5 || !Number.isInteger(k)) return null;
      if ((m = t.match(/twice as many as (\d+) is (\d+)/i)) && +m[1] === s) return X.times(s, k, 'big', +m[2] === B ? null : +m[2]);
      if (/is(?: ?_+)? times as|how many times/i.test(t)) return lands(k) ? X.times(s, k, 'k') : null;
      if (new RegExp(`(?:\\b${k} times|${k === 2 ? 'twice' : '#'}|${['', '', 'two', 'three', 'four', 'five'][k]} times)`, 'i').test(t)) return lands(B) || lands(k) ? X.times(s, k, 'big') : null;
      return null;
    }
    if (n === 2 && same && (m = t.match(/(\d+)[^.]*\. [^.]*\b2 times as many/i)) && +m[1] === h[0] && h[0] <= 10) return X.times(h[0], 2, 'big');
    // matching 1 to 1
    if (n === 2 && /\b(?:can|could) each\b|\bfor each\b/i.test(t) && /match/i.test(t + ' ' + ttl)) { const d = Math.abs(h[0] - h[1]); return !ans.length || has(d) || has(h[0]) || has(h[1]) ? X.match(h) : null; }
    // halves
    if (n === 2 && /half|halves/i.test(t + ' ' + ttl) && sum <= 24) {
      if (same && /half of/i.test(t) && !/are the groups|circled/i.test(t)) return lands(sum) ? X.groups(h, 'halfof') : null;
      if (same && /which shows/i.test(t)) return X.groups(h, 'half');
      return yn || /halves\?/i.test(t) ? X.groups(h, 'half') : null;
    }
    // sharing, half of, ÷
    if ((m = t.match(/share (\d+) [^.]*?(?:between|into|among) (\d+)/i)) || (m = t.match(/shares? (\d+)[^.]*into (\d+) groups/i))) { const N = +m[1], g = +m[2]; if (yn) return n > 1 ? X.groups(h, 'yn') : null; return N <= 24 && g >= 2 && g <= 6 && N % g === 0 && lands(N / g) && (sum === N || one === N) ? X.share(N, g) : null; }
    if (one && one <= 20 && one % 2 === 0 && (new RegExp(`half of ${one}\\b`, 'i').test(t) || (new RegExp(`\\b${one}\\b`).test(t) && /half as (?:tall|long|many)/i.test(t)))) return lands(one / 2) ? X.share(one, 2, 'half') : null;
    if (one && one <= 24 && (m = t.match(/(?<!\d)(\d+) ÷ (\d+) =/)) && +m[1] === one && +m[2] >= 2 && +m[2] <= 6 && one % +m[2] === 0) return lands(one / +m[2]) ? X.share(one, +m[2]) : null;
    // doubles
    if (n === 2 && same && h[0] && ((m = t.match(/doubled to make (\d+)/i)) || (m = t.match(/same number in both boxes[^=]*= (\d+)/i))) && +m[1] === sum) return lands(h[0]) ? X.share(sum, 2, 'dbl') : null;
    if (one && (m = t.match(/\bdouble (\d+)/i)) && 2 * m[1] === one && +m[1] <= 10) { const a = +m[1]; return { st: addPlan(a, a), eq: done => `${WD('Double')}${E0().g(a)}${IS}${E0().a(2 * a, done)}` }; }
    if (one && /double the height/i.test(t) && (m = t.match(/\b(\d+) cm/)) && 2 * m[1] === one && +m[1] <= 10) { const a = +m[1]; return { st: addPlan(a, a), eq: done => `${WD('Double')}${E0().g(a)}${IS}${E0().a(2 * a, done)}` }; }
    if (n === 2 && h[1] === h[0] + 1 && /near double/i.test(t + ' ' + ttl) && /circle/i.test(t)) { m = t.match(/(\d+) is double (\d+) and 1 more/i); return X.near(h[0], m ? +m[1] : null); }
    // the same two
    if (n === 3 && /\bsame\b/i.test(t) && /\b2\b|two/i.test(t)) { const v = h.find((x, i) => h.indexOf(x) !== i); if (v && !same) return X.same(h, v, /height|tall|tower/i.test(t) ? 'height' : 'length'); }
    // equal groups
    if (n >= 2 && n <= 6 && /equal|same as/i.test(t) && !/[<>]/.test(t)) {
      if (/\bis (\d+) the same as (\d+)\?|equal means/i.test(t) || /draw a picture to show/i.test(t)) return X.groups(h, 'yn');
      if (/(\d+) equal groups of (\d+)/i.test(t)) { const a = +RegExp.$1, b = +RegExp.$2; return /true|yes/i.test(t) || (n === a && h[0] === b) ? X.groups(h, /true|yes/i.test(t) ? 'yn' : 'count', [a, b]) : null; }
      if (/equal groups of/i.test(t)) return same && (!ans.length || (has(n) && has(h[0]))) ? X.groups(h, 'count') : null;
      if (/shared equally|are (?:the groups|they) equal|not equal|which picture shows|says it is equal/i.test(t)) return X.groups(h, 'yn');
    }
    // the mean
    if (n >= 2 && n <= 5 && /\bmean\b/i.test(t) && sum % n === 0 && !same) return lands(sum / n) && h.every(v => new RegExp(`(?<!\\d)${v}(?!\\d)`).test(t)) ? X.mean(h) : null;
    // small rods
    if (n >= 2 && n <= 8 && same && h[0] <= 3 && /rods?\b/i.test(t) && /count|draw|match/i.test(t)) return lands(n) ? X.train(h) : null;
    // a ten and some more
    if (n === 2 && h[0] === 10 && h[1] >= 1 && h[1] <= 10 && new RegExp(`(?<!\\d)${sum}(?!\\d)`).test(t) && /build|show|colou?r|has 10|match/i.test(t)) return X.ten(sum);
    if (one >= 20 && one % 10 === 0 && one <= 50 && /tens?\b/i.test(t) && lands(one)) { const k = one / 10, st = countPlan(one, true), L = st[1]; st.unshift({ say: `Each red tower is ${Bb('1 ten')}.`, D: cl(st[0].D) }); st[1].say = `Count the towers: ${Bb(runOn(1, k))}. That is ${k} tens.`; st[1].D.note = { t: `${k} tens`, c: 'k' }; L.D.note = { t: Array.from({ length: k }, (_, i) => (i + 1) * 10).join(', '), c: 'k' };
      return { st, eq: done => `${E0().a(k, done)}${WD('tens')}${IS}${E0().a(one, done)}` }; }
    if (n === 2 && /<, > or =/.test(t) && !/kg|graph/.test(t)) return ans.length && !ans.some(v => h.includes(v)) ? null : { kind: 'cmp', h, Q: { kind: 'sign', pair: h[0] >= h[1] ? [0, 1] : [1, 0], fam: 'number' } };
    if (n === 2 && h[0] && h[1] && !yn && !/match|double|build/i.test(t) && /\bcompare the|\b(?:tall|long|short)\b/i.test(t)) {
      if (same) return X.groups(h, 'yn');
      return { kind: 'cmp', h, Q: { kind: 'word', pair: h[0] >= h[1] ? [0, 1] : [1, 0], fam: /tall|height|tower/i.test(t) ? 'height' : /long|length|ribbon/i.test(t) ? 'length' : 'count', subj: h[0] >= h[1] ? 0 : 1, names: null } };
    }
    // a missing part: "18 and __ make 20"
    if ((m = t.match(/\band (\d{1,2}) make (\d{1,2})/i)) && !/(?<!\d)\d{1,2} and \d/.test(t) && +m[1] < +m[2] && +m[2] <= 20 && lands(m[2] - m[1])) return X.miss(+m[1], +m[2]);
    if ((m = t.match(/(?<!\d)(\d{1,2}) and (?:_+ )?make (\d{1,2})/i)) || (m = t.match(/(?<!\d)(\d{1,2}) \+ (?:_+ )?= (\d{1,2})(?!\d)/))) { const a = +m[1], w = +m[2]; if (a >= 1 && a < w && w <= 20 && (h.includes(a) || h.includes(w) || h.includes(w - a))) return lands(w - a) ? X.miss(a, w) : null; }
    // parts and whole
    if (one && /\bwhole\b/i.test(t)) { let best = null; for (let p = 1; p < one && !best; p++) { const S = [one, p, one - p]; [[0, 1, 2], [1, 0, 2], [1, 2, 0]].forEach(o => { if (new RegExp(`(?<!\\d)${o.map(i => S[i]).join('')}(?!\\d)`).test(t)) best = [p, one - p]; }); } return best && one <= 20 && lands(one) ? X.whole(...best) : null; }
    if ((m = t.match(/(\d+) cubes and (\d+) cubes\. how many/i)) && +m[1] + +m[2] === sum) return { st: addPlan(+m[1], +m[2]), eq: done => `${E0().g(+m[1])}${E0().op('+')}${E0().g(+m[2])}${IS}${E0().a(sum, done)}` };
    // add the two towers: "How many animals in all?", a sum written in a column
    if (n === 2 && h[0] && h[1] && sum <= 20 && (h[0] <= 10 || h[0] % 10 === 0) && h[1] <= 10 && (/in all|\+ = ?$|2 colou?rs|write the whole/i.test(t) || (/column/i.test(ttl) && /\+/.test(t) && !/missing/i.test(t)))) return lands(sum) ? { st: addPlan(h[0], h[1]), eq: done => `${E0().g(h[0])}${E0().op('+')}${E0().g(h[1])}${IS}${E0().a(sum, done)}` } : null;
    if (n === 2 && (/colou?r 2 parts/i.test(t) || (/column/i.test(ttl) && /missing/i.test(t))) && new RegExp(`(?<!\\d)\\d?${sum}(?!\\d)`).test(t)) return X.miss(h[0], sum);
    // "Hamad has 12. Hamad has 4 more than Khawla. How many does Khawla have?"
    if ((m = t.match(/has (\d+)\b[^.]*\. [^.]*?has (\d+) more than/i)) && +m[1] > +m[2] && +m[1] <= 20) { const a = +m[1], b = +m[2]; return lands(a - b) ? { st: takePlan(a, b), eq: done => `${E0().g(a)}${E0().op('-')}${E0().g(b)}${IS}${E0().a(a - b, done)}` } : null; }
    // 9/10 − 3/10: each cube is 1 tenth
    if (n === 2 && h[0] > h[1] && h[1] && /fraction/i.test(ttl) && (m = t.match(/(\d+)\/(\d+)[^]*?(\d+)\/(\d+)/) || t.match(/\?(\d)(\d{1,2})−(\d)(\d{1,2})=/)) && m[2] === m[4] && +m[1] === h[0] && +m[3] === h[1]) {
      const d = h[0] - h[1], q = m[2], st = cmpPlan(h, { kind: 'diff', pair: [0, 1] }); st[0].say = `Each cube is ${Bb('1/' + q)}. Make ${Y(h[0] + '/' + q)} and ${Y(h[1] + '/' + q)}.`;
      st[2].say = `The blue tower has ${d} more. ${h[0]}/${q} − ${h[1]}/${q} = ${A(d + '/' + q)}.` + E0().end(`The cubes are the same size, so take away the tops: ${h[0]} − ${h[1]} = ${d}.`, `${Bb(h[0])} take away ${Bb(h[1])} is ${Bb(d)}.`);
      return { st, eq: done => `${E0().g(h[0] + '/' + q)}${E0().op('-')}${E0().g(h[1] + '/' + q)}${IS}${E0().a(d + '/' + q, done)}` };
    }
    // measure and count
    if (one >= 1 && one <= 20 && !/\b(?:which|greatest|greater|heavier|lighter|taller|longer than|all the|as A|A holds)\b|[×÷]/i.test(t)) {
      const vol = /volume|cm³/i.test(t), u = one === 1 ? 'cube' : vol ? 'cubes' : /long|length/i.test(t) ? 'cubes long' : /tall/i.test(t) ? 'cubes tall' : 'cubes';
      if ((m = t.match(/says?:? .*?(\d+)(?: cubes)? long/i)) && yn) return X.measure(one, { said: +m[1], unit: 'cubes long' });
      if ((m = t.match(/draw (?:a |the )?(?:line |ribbon |stick |solid )?(?:with a volume of )?(\d+) (?:unit )?cubes/i)) && +m[1] === one) return X.measure(one, { make: 1, unit: 'cubes' });
      if (/how (?:tall|long|many)|find the (?:length|volume)|write the volume|each cube is 1 cm/i.test(t) && /cube|cm³/i.test(t)) return lands(one) ? X.measure(one, { unit: u }) : null;
    }
    return null;
  }
  /* ---------------- more kinds of problems (Tim, 22 Dec: every Best tool works through its own problems). Read after readProb
     says no: { kind, st, eq } or null. The numbers come from the set-up and the words; each plan must land on the answer.
       order   3 or 4 towers put in order         stairs  count on / back, the missing tower      groups  k equal groups of v, some left
       equal   are the groups equal / halves / one for each?          same2   the 2 towers that match    names  tall / short, long / short
       times   how many times as long, k times as many                split   half of N, N ÷ k           joined  k groups of v = ?
       rods    small rods that match a long rod   whole   parts and whole    fill   15 and __ make 20    mean, two unknowns, block diagram */
  function moreProb(P, S0) {
    const SM = window.AwsajSM; if (!SM) return null;
    const I = SM.info(P), q = I.low, h = S0.tw.map(x => x.length), n = h.length, E = TK.EQ, W = x => `<span class="eq-w">${x}</span>`, is = '<span class="eq-op">=</span>', K = bag();
    const Aa = I.exact ? SM.lower(I.answer) : '', first = Aa.split(/[.(:;]/)[0], nums = TK.numsIn(first), hit = v => SM.agrees(I, v), top = Math.max(...h), low = Math.min(...h), sum = h.reduce((a, b) => a + b, 0), flat = h.every(v => v === h[0]), cm = /\d ?cm\b/.test(q) ? ' cm' : '';
    const no = /^\W*(no|false|unequal)\b/.test(Aa), yes = /^\W*(yes|true|equal)\b/.test(Aa), claim = /\bsays\b|true or false|\btrue ?false\b|is .* right/.test(q), and = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
    const make = (o) => ({ T: h.map((v, i) => tower(K.C(v, i % 8), Object.assign({ b: String(v) }, o && o(i)))) }), out = (kind, eq, st) => ({ kind, eq, st }), fin = (w, e) => E.end(w, e);
    const plan2 = (D, f) => { const x = cl(D); delete x.from; f(x); return x; };
    if (!h.length || h.some(v => v > 30) || !sum) return null;

    /* a missing part: 15 and __ make 20 */
    { const m = q.match(/(?:^|\s)(\d{1,2}) and (?:_+ )?make (\d{1,2})\b/), r = m || q.match(/\band (\d{1,2}) make (\d{1,2})\b/); if (r) { const p = +r[1], w = +r[2], d = w - p; if (d < 1 || w > 30 || w % 10 || !hit(d)) return null;
      const T = tensOf(K, w, 0), all = T.flatMap(t => t.cs), D = { T: cl(T) }; all.forEach(c => { c.b = 0; }); T.forEach(t => { t.t = null; }); D.T = cl(T); D.T.forEach(t => { t.cs = t.cs.filter(c => all.findIndex(x => x.id === c.id) < p); t.b = String(t.cs.length); });
      const D1 = { T: cl(T), from: {} }; let k = 0; D1.T.forEach(t => { t.b = '10'; t.cs.forEach(c => { if (all.findIndex(x => x.id === c.id) >= p) { k++; c.b = 2; c.l = String(k); if (k === d) c.lc = 'b'; if (d < 11) D1.from[c.id] = '@above'; } }); });
      return out('fill', dn => `${m ? E.g(p) + W('and') + E.a(d, dn) : E.a(d, dn) + W('and') + E.g(p)}${W('make')}${E.g(w)}`, [{ say: `Make ${Y(p)}. We need ${Y(w)}: ${w / 10} full towers of 10.`, D }, { say: `Fill the towers to 10. Count the new cubes: ${Bb(runOn(1, d))}.`, D: D1 }, { say: `${m ? `${p} and ${A(d)}` : `${A(d)} and ${p}`} make ${w}.` + fin(`${p} + ${d} = ${w}.`, `${Bb(p)} and ${Bb(d)} make ${Bb(w)}.`), D: plan2(D1, x => { x.ring = null; x.note = { t: `${p} + ${d} = ${w}`, c: 'b' }; }) }]); } }

    /* the mean: move cubes until every tower is the same */
    if (/\bmean of\b/.test(q) && n >= 2 && n <= 5) { if (sum % n) return null; const v = sum / n; if (!hit(v)) return null; const D = make(), D1 = cl(D), sp = []; D1.T.forEach(t => { while (t.cs.length > v) sp.push(t.cs.pop()); }); D1.T.forEach(t => { while (t.cs.length < v) t.cs.push(sp.shift()); t.b = null; });
      return out('mean', dn => W('Mean of') + h.map(x => E.g(x)).join(W(',')) + is + E.a(v, dn), [{ say: `Make a tower for each number: ${h.map(Y).join(', ')}. That is ${sum} cubes.`, D }, { say: 'Move cubes from the tall towers to the short towers. Make them all the same.', D: D1 }, { say: `Each tower has ${A(v)}. ${sum} ÷ ${n} = ${A(v)}, so the mean is ${A(v)}.` + fin('The mean shares the total equally.', `Add. Then ${Bb('share equally')}.`), D: plan2(D1, x => { x.T.forEach(t => { t.b = String(v); }); x.line = { j: v, i0: 0, i1: n - 1 }; }) }]); }

    /* two unknowns: a + b = 30, a is 4 more than b */
    { const m = q.match(/([a-z]) \+ ([a-z]) = (\d+)\. ([a-z]) is (\d+) (more|less) than ([a-z])/); if (m && n === 2) { const t = +m[3], d = +m[5], s = (t - d) / 2, b = s + d, big = m[6] === 'more' ? m[4] : m[7], sm = big === m[4] ? m[7] : m[4]; if (top !== b || low !== s || !hit([t - d, s, b])) return null;
      const D = { T: [tower(K.C(b, 0), { b: big }), tower(K.C(s, 1), { b: sm })], line: { j: s, i0: 1, i1: 0 } }; D.ring = { ids: D.T[0].cs.slice(s).map(c => c.id), c: 'g' }; D.more = { t: `${d} more`, c: 'g', up: true }; const D1 = plan2(D, x => { x.T[0].cs = x.T[0].cs.slice(0, s); x.ring = x.more = null; x.note = { t: `${t} − ${d} = ${t - d}` }; }), D2 = plan2(D1, x => { x.note = null; x.T[1].b = `${sm} = ${s}`; });
      return out('two', dn => `${E.g(m[1])}${E.op('+')}${E.g(m[2])}${is}${E.g(t)}${dn ? W(`${big} = ${b}, ${sm} = ${s}`) : ''}`, [{ say: `${big} and ${sm} make ${Y(t)}. ${big} has ${Y(d)} more than ${sm}.`, D }, { say: `Take the extra ${d} away: ${t} − ${d} = ${Bb(t - d)}. Now the towers are the same.`, D: D1 }, { say: `2 equal towers: ${t - d} ÷ 2 = ${A(s)}. So ${sm} = ${A(s)}.`, D: D2 }, { say: `Put the ${d} back: ${s} + ${d} = ${A(b)}. So ${big} = ${A(b)}.` + fin(`Check: ${b} + ${s} = ${t}.`, `Take off the extra. ${Bb('Halve')}. Put it back.`), D: plan2(D, x => { x.T[0].b = `${big} = ${b}`; x.T[1].b = `${sm} = ${s}`; }) }]); } }

    /* k times as long / as many, twice, double */
    { const tw = /times as (?:long|many|tall|much)|\btwice\b|is double the/.test(q); if (tw && n === 2 && low > 0 && top % low === 0 && top > low && top <= 20) { const i = h[0] > h[1] ? 0 : 1, k = top / low, asksK = /is (?:_+ )?times as|is double the/.test(q), saysNo = no && claim; if (!asksK && !hit(top) || asksK && I.exact && !/double/.test(q) && !hit(k)) return null; if (claim && !no) return null; const cN = claim ? +(q.match(/ is (\d+)/) || [])[1] : 0; if (saysNo && (!cN || cN === top)) return null;
      const D = asksK ? make() : { T: h.map((v, j) => tower(K.C(j === i ? low : v, j === i ? 0 : 1), { b: j === i ? '?' : String(v) })) }, full = { T: h.map((v, j) => tower(Array.from({ length: v }, (_, c) => ({ id: j === i && c < low && !asksK ? D.T[j].cs[c].id : asksK ? D.T[j].cs[c].id : j !== i ? D.T[j].cs[c].id : 'x' + c, b: j === i ? (Math.floor(c / low) % 2 ? 4 : 0) : 1, s: '' })), { b: asksK || j !== i ? String(v) : null })) }; if (!asksK && top - low < 13) { full.from = {}; full.T[i].cs.slice(low).forEach(c => { full.from[c.id] = '@above'; }); } full.T[i].cs.forEach((c, j) => { if ((j + 1) % low === 0) c.l = String((j + 1) / low); });
      return out('times', dn => asksK ? E.g(top) + is + E.a(k, dn) + E.op('×') + E.g(low) : E.g(k) + E.op('×') + E.g(low) + is + E.a(top, dn), [{ say: asksK ? `The long one is ${Y(top)}. The short one is ${Y(low)}.` : `Start with ${Y(low)}. We need ${Y(k + (k === 2 && /twice/.test(q) ? ' times (twice)' : ' times'))} as many.`, D }, { say: asksK ? `Cut the long tower into parts of ${low}. Count the parts: ${Bb(runOn(1, k))}.` : `Make ${k} parts of ${low}.`, D: full }, { say: `${asksK ? `${top} = ${A(k)} × ${low}. It is ${A(k === 2 && /double/.test(q) ? 'double' : k + ' times')} as long.` : `${k} × ${low} = ${A(top)}.`}${saysNo ? ` ${A('No')}, it is not ${cN}.` : ''}` + fin(saysNo ? 'Times means equal parts, not add.' : `Each part is ${low}.`, `${Bb(k + ' parts')} of ${low} is ${top}.`), D: plan2(full, x => { x.T[i].b = String(top); x.more = null; x.note = { t: `${k} × ${low} = ${top}`, c: 'b' }; }) }]); } }

    /* small rods that match a long rod */
    if (/\brods?\b/.test(q) && /match/.test(q) && flat && !/circle the rod/.test(q)) { const v = h[0], k = n === 1 ? v : n, u = n === 1 ? 1 : v, tot = k * u; if (!hit(k) || tot > 12 || k < 2) return null; const nm = u === 1 ? 'small' : 'red', D = { T: [tower(K.C(tot, /purple/.test(q + Aa) ? 5 : /brown/.test(q + Aa) ? 7 : 2), { b: 'long' }), tower([], { b: nm })] }, D1 = cl(D); D1.from = {}; for (let i = 0; i < k; i++) K.C(u, u === 1 ? 4 : i % 2 ? 6 : 1).forEach((c, j) => { D1.T[1].cs.push(c); D1.from[c.id] = '@above'; if (j === u - 1) c.l = String(i + 1); });
      return out('rods', dn => E.a(k, dn) + W(`${nm} rods match 1 long rod`), [{ say: 'Look at the long rod. Start the short rods level with it.', D }, { say: `Put ${nm} rods end to end. No gaps. Count: ${Bb(runOn(1, k))}.`, D: D1 }, { say: `The ends are level. ${A(k)} ${nm} rods are as long as 1 long rod.` + fin('Same start, same end: the same length.', `${Bb(k + ' ' + nm)} rods match the long rod.`), D: plan2(D1, x => { x.line = { j: tot, i0: 0, i1: 1 }; }) }]); }

    /* put them in order */
    if (/\border\b|in order|start with the|longest to shortest|shortest to longest|smallest first|greatest first/.test(q) && n >= 3 && n <= 4 && new Set(h).size === n && !claim && !/missing|could|between/.test(q)) {
      const dn = /start with the (?:greatest|tallest|longest)|longest to shortest|greatest first|greatest to|tallest to/.test(q), ix = h.map((_, i) => i).sort((a, b) => dn ? h[b] - h[a] : h[a] - h[b]), v = ix.map(i => h[i]), len = /long|short|tall|height|length|ribbon|line|bar/.test(q), let1 = 'abcd', lt = /letters|\ba\d? ?\d* ?cm|abc\b/.test(q) || /^\W*[a-d], [a-d]/.test(Aa) || (!I.exact && /\bthen [a-d]\b/.test(SM.lower(I.how.join(' ')))), L = ix.map(i => let1[i].toUpperCase());
      if (I.exact) { const t = lt ? (Aa.match(/\b[a-d]\b/g) || []).join() : nums.join(); if (!lt && /longest|tallest|shortest/.test(q) && !nums.length) { /* colors on the slide: the towers go in order */ } else if (t !== (lt ? L.join().toLowerCase() : v.join())) return null; } else if (lt) { const m = SM.lower(I.how.join(' ')).match(/then ([a-d])\W*$/); if (m && m[1] !== L[n - 1].toLowerCase()) return null; }
      const D = make(i => ({ t: lt ? { t: let1[i].toUpperCase(), c: 'k' } : null })), D1 = plan2(D, x => { x.ring = { ids: (x.T[ix[0]].cs.length ? x.T[ix[0]].cs : []).map(c => c.id), c: 'b' }; }), D2 = plan2(D, x => { x.T = ix.map(i => x.T[i]); }), w1 = dn ? (len ? 'longest' : 'greatest') : (len ? 'shortest' : 'smallest'), w2 = dn ? (len ? 'shortest' : 'smallest') : (len ? 'longest' : 'greatest'), nm = i => lt ? L[i] : v[i] + cm, tall = t => /tall|height|tower/.test(q) ? t.replace('longest', 'tallest') : t;
      return out('order', d => v.map((x, i) => E.a(lt ? L[i] : x, d)).join(W(',')), [{ say: `Make a tower for each one: ${h.map((x, i) => (lt ? let1[i].toUpperCase() + ' ' : '') + Y(x)).join(', ')}.`, D }, { say: `The ${tall(w1)} goes first: ${A(nm(0))}.`, D: D1 }, { say: `Then the next one. The ${tall(w2)} is last: ${ix.map((_, i) => A(nm(i))).join(', ')}.` + fin(`Each tower is ${dn ? 'shorter' : 'taller'} than the one before.`, `${Bb(tall(w1).replace(/^./, c => c.toUpperCase()))} first, ${Bb(tall(w2))} last.`), D: D2 }]);
    }

    /* stairs: count on, count back, the missing tower */
    { const so = h.slice().sort((a, b) => a - b), step = n >= 3 && so.every((v, i) => !i || v === so[i - 1] + 1); if (step && !/how many squares|greater than|between green/.test(q)) {
      let miss = null, m; const list = [...q.matchAll(/(\d+)(?=\s*,)|(?<=,\s*)(\d+)/g)].map(x => +x[0]), dn = /back|1 less/.test(q) || (list.length > 1 ? list[1] < list[0] : !!(m = q.match(/(?:^|\s)(\d)(\d)\d*\s*$/)) && +m[2] < +m[1]), cN = claim ? list : null;
      if (claim) { const gone = so.filter(v => !list.includes(v)); if (!no || gone.length !== 1) return null; miss = gone; }
      else if ((m = q.match(/(\d*)\s*\?\?+\s*(\d*)/))) miss = so.filter(v => m[1].endsWith(String(v - 1)) && (!m[2] || m[2].startsWith(String(v + 1)) || I.exact));
      else if (I.exact) miss = so.filter(v => nums.includes(v));
      else if (list.length || /track/.test(q)) { const g = list.length ? list : (q.match(/\d+/g) || []).map(Number); miss = so.filter(v => !g.includes(v)); }
      if (miss && miss.length && miss.length < n && miss.every(v => hit(v))) { let win = so; if (n > 6) { const a = Math.max(so[0], miss[0] - 2), b = Math.min(so[n - 1], miss[miss.length - 1] + 2); win = so.filter(v => v >= a && v <= b); } if (win.length > 7) return null; const seq = dn ? win.slice().reverse() : win, ms = seq.filter(v => miss.includes(v));
        const D = { T: seq.map(v => ms.includes(v) ? tower([], { b: '?' }) : tower(K.C(v, 0), { b: String(v) })) }, D2 = plan2(D, x => { seq.forEach((v, i) => { if (ms.includes(v)) { x.T[i] = tower(K.C(v, 2), { b: String(v), t: { t: String(v), c: 'b' } }); } }); }), kn = seq.filter(v => !ms.includes(v)), D1 = plan2(D, x => { const i = seq.findIndex((v, j) => j && !ms.includes(v) && !ms.includes(seq[j - 1])); if (i > 0) { const b = dn ? i - 1 : i; x.ring = { ids: [x.T[b].cs[x.T[b].cs.length - 1].id], c: 'g', dash: true }; x.line = { j: Math.min(seq[i], seq[i - 1]), i0: i - 1, i1: i }; } });
        if (kn.length < 1) return null; const each = dn ? '1 cube less' : '1 more cube', who = claim ? (I.text.match(/([A-Z][a-z]+) counts/) || I.text.match(/([A-Z][a-z]+)/) || [])[1] : '';
        return out('stairs', d => seq.map(v => ms.includes(v) ? E.a(v, d) : E.g(v)).join(W(',')), [{ say: `Read the numbers we ${claim ? 'hear' : 'know'}: ${kn.map(Y).join(', ')}.`, D }, { say: `Look at the towers. Each tower has ${each}.`, D: D1 }, { say: (claim ? `${who} missed ${A(ms[0])}. Circle ${A('False')}. Count: ${seq.join(', ')}.` : `Count ${dn ? 'back' : 'on'}: ${seq.map(v => ms.includes(v) ? A(v) : v).join(', ')}.`) + fin(dn ? 'Counting back is 1 less each time.' : 'Counting on is 1 more each time.', `${Bb(seq.slice(0, 5).join(', '))}${seq.length > 5 ? ' ...' : '.'}`), D: D2 }]); } } }

    /* "1 more than __ is 5", the next tower */
    { let m; if ((m = q.match(/(?:^|\s)1 more than (?:_+ )?is (\d+)/)) && top === +m[1] && hit(top - 1)) { const st = shiftPlan(top, 1, false); st[0].say = `${Y(top)} is 1 more than our number. ` + st[0].say; return out('shift', dn => W('1 more than') + E.a(top - 1, dn) + W('is') + E.g(top), st); }
      if (/(?:^|\s)1 more\b/.test(q + ' ' + Aa) && n === 2 && h[1] === h[0] + 1 && nums.length) { const N = nums[0] === top + 1 ? top : nums[0] === top ? h[0] : null; if (N) return out('shift', dn => W('1 more than') + E.g(N) + is + E.a(N + 1, dn), shiftPlan(N, 1, true)); }
      if (/comes? next|comes after/.test(q) && n === 2 && h[0] === 10 && nums[0] === sum + 1) return out('shift', dn => W('After') + E.g(sum) + W('comes') + E.a(sum + 1, dn), shiftPlan(sum, 1, true)); }

    /* the 2 that match; tall and short */
    if (n === 3 && new Set(h).size === 2 && /\b2 (?:\w+ )?(?:towers|rods|ribbons).*(?:same|equal)/.test(q)) { const odd = h.findIndex((v, i) => h.filter(x => x === v).length === 1), pr = [0, 1, 2].filter(i => i !== odd), D = make(), len = /long|length|ribbon|rod/.test(q), w = len ? 'length' : 'height';
      return out('same', dn => W('The same') + is + E.a(`${h[pr[0]]} and ${h[pr[1]]}`, dn), [{ say: `Line up the bottoms. Count: ${h.map(Y).join(', ')}.`, D }, { say: 'Look across the top of the first tower. Which one stops at the same line?', D: plan2(D, x => { x.line = { j: h[pr[0]], i0: 0, i1: 2 }; }) }, { say: `${A(h[pr[0]])} and ${A(h[pr[1]])} are the same. The tower of ${h[odd]} is ${h[odd] > h[pr[0]] ? (len ? 'longer' : 'taller') : 'shorter'}.` + fin('The tops stop at the same line.', `They are ${Bb('the same ' + w)}.`), D: plan2(D, x => { x.line = { j: h[pr[0]], i0: 0, i1: 2 }; x.T[odd].dim = true; pr.forEach(i => { x.T[i].t = { t: 'same', c: 'b' }; }); }) }]); }
    if (n === 2 && flat && /compare the 2/.test(q) && /same/.test(Aa)) { const w = /ribbon|length/.test(q) ? 'length' : 'height', D = make(); return out('same', dn => E.a(`the same ${w}`, dn), [{ say: `Line up the bottoms. Count: ${h.map(Y).join(' and ')}.`, D }, { say: `Look across the tops. They are level. Both are ${A('the same ' + w)}.` + fin('No tower has extra cubes.', `They are ${Bb('the same ' + w)}.`), D: plan2(D, x => { x.line = { j: h[0], i0: 0, i1: 1 }; }) }]); }
    { const long = /\blong\b/.test(q) && /\bshort\b/.test(q), tall = /\btall\b/.test(q) && /\bshort\b/.test(q), sup = /tallest/.test(q) && /shortest/.test(q); if ((long || tall || sup) && n >= 2 && n <= 3 && top !== low && !/taller than|circle|sort/.test(q)) { const a = h.indexOf(top), b = h.indexOf(low), wa = sup ? 'tallest' : long ? 'long' : 'tall', wb = sup ? 'shortest' : 'short', D = make(() => ({ b: null })), D1 = plan2(D, x => { x.line = { j: low, i0: 0, i1: n - 1 }; });
      return out('names', dn => W(wa + ' and ' + wb), [{ say: 'Line up the bottoms. Then look at the tops.', D }, { say: `This one goes ${sup ? 'the ' : ''}${long ? 'further' : sup ? 'highest' : 'higher'}: it is ${sup ? 'the ' : ''}${A(wa)}.`, D: plan2(D1, x => { x.T[a].t = { t: wa, c: 'b' }; }) }, { say: `This one stops first: it is ${sup ? 'the ' : ''}${A(wb)}.` + fin('We compare from the same start.', sup ? `The ${Bb('tallest')} and the ${Bb('shortest')}.` : `One is ${Bb(wa)}. One is ${Bb(wb)}.`), D: plan2(D1, x => { x.T[a].t = { t: wa, c: 'b' }; x.T[b].t = { t: wb, c: 'b' }; }) }]); } }

    /* one for each */
    if (n === 2 && /can each|for each|can the .* each/.test(q) && low > 0) { const [p, r] = h, ok = r >= p, dw = /draw 1 (\w+) for each (\w+)/.exec(q); if (dw ? !hit(p) || p !== r : I.exact ? !(ok ? yes : no) : false) return null; const m = q.match(/can each (\w+) (?:have|sit)(?: an? (\w+))?/) || q.match(/is there a (\w+) for each (\w+)/), who = dw ? dw[2] : /is there/.test(q) ? m && m[2] : m && m[1], what = dw ? dw[1] : /is there/.test(q) ? m && m[1] : (m && m[2]) || 'seat'; if (!who) return null; const D = make(), d = Math.abs(p - r);
      const pw = x => `${x} ${x === 1 ? what : /y$/.test(what) ? what.slice(0, -1) + 'ies' : what + 's'}`, wp = x => `${x} ${x === 1 ? who : who === 'child' ? 'children' : who + 's'}`, D1 = plan2(D, x => { x.line = { j: low, i0: 0, i1: 1 }; }), D2 = plan2(D1, x => { if (d) { const t = r > p ? 1 : 0; x.ring = { ids: x.T[t].cs.slice(low).map(c => c.id), c: ok ? 'g' : 'r' }; x.more = { t: `${d} left`, c: ok ? 'g' : 'r', up: true }; } });
      return out('each', dn => dw ? E.g(p) + W(`${who}s:`) + E.a(pw(p), dn) : W(`1 ${what} for each ${who}?`) + E.a(ok ? 'Yes' : 'No', dn), [{ say: `Blue is ${Y(wp(p))}. Red is ${dw ? 'the ' + what + 's we need' : Y(pw(r))}.`, D: dw ? plan2(D, x => { x.T[1] = tower([], { b: '?' }); }) : D }, { say: `Match them: 1 ${what} for 1 ${who}, then the next.`, D: D1 }, { say: dw ? `${wp(p)} need ${A(pw(p))}.` + fin('Each one has a partner.', `${Bb('One')} for ${Bb('each')} ${who}.`) : `${ok ? (d ? `Each ${who} has one. ${pw(d)} left over.` : 'Every cube has a partner.') : `${wp(d)} ${d === 1 ? 'has' : 'have'} no ${what}.`} ${A(ok ? 'Yes' : 'No')}.` + fin(ok ? `There are enough: ${r} for ${p}.` : `${r} is less than ${p}.`, ok ? `${Bb('Yes')}, one for each.` : `${Bb('No')}, not enough.`), D: D2 }]); }

    /* equal groups? halves? shared equally? */
    if (n >= 2 && n <= 5 && low > 0 && (/\bequal(?:ly)?\b|\bhalf\b|\bhalves\b/.test(q)) && (yes || no || !I.exact) && /yes ?no|true ?false|equal or unequal|are they equal/.test(q) && !/ of (?:_+ )?$|equal parts|=/.test(q)) {
      const says = /not equal/.test(q) && claim, ok = says ? !flat : flat; if (I.exact ? ok !== yes : !flat && !/no\b|not/.test(SM.lower(I.how.join(' ')))) return null; const half = /half|halves/.test(q); if (half && n !== 2) return null; const w = /true ?false/.test(q) ? (ok ? 'True' : 'False') : /equal or unequal/.test(q) ? (ok ? 'Equal' : 'Unequal') : ok ? 'Yes' : 'No';
      const cnt0 = {}; h.forEach(v => { cnt0[v] = (cnt0[v] || 0) + 1; }); const oddI = n > 2 && !flat ? h.findIndex(v => cnt0[v] === 1) : -1, D = make(), D1 = plan2(D, x => { x.line = { j: low, i0: 0, i1: n - 1 }; }), D2 = plan2(D1, x => { if (oddI >= 0) { x.T[oddI].t = { t: 'not the same', c: 'r' }; } });
      return out('equal', dn => W(half ? 'Halves?' : 'Equal groups?') + E.a(w, dn), [{ say: `Count each group: ${h.map(Y).join(', ')}.`, D }, { say: 'Line them up. Look across the tops.', D: D1 }, { say: `${flat ? `Each group has ${h[0]}. The groups ${A('are equal')}.` : `${and([...new Set(h)].map(String))} are not the same. The groups ${A('are not equal')}.`} Circle ${A(w)}.` + fin(half ? 'Halves are 2 equal groups.' : 'Equal groups have the same number.', flat ? (half ? `${Bb(h[0])} is half of ${Bb(sum)}.` : `${Bb(n)} equal groups of ${Bb(h[0])}.`) : `${Bb('Not the same')}, so not equal.`), D: D2 }]); }
    if (n === 2 && flat && /each group is half of/.test(q) && hit(sum)) { const D = make(); return out('equal', dn => E.g(h[0]) + W('is half of') + E.a(sum, dn), [{ say: `The groups are equal: ${Y(h[0])} and ${Y(h[1])}.`, D }, { say: `Put them together. Count them all: ${Bb(sum)}.`, D: plan2(D, x => { x.T[0].cs.push(...x.T[1].cs); x.T = [x.T[0]]; x.T[0].b = String(sum); }) }, { say: `Each group is half of ${A(sum)}.` + fin(`${h[0]} + ${h[0]} = ${sum}.`, `${Bb(h[0])} is half of ${Bb(sum)}.`), D }]); }

    /* k groups of v (and some left over): how many groups? */
    { const k = h.filter(v => v === h[0]).length, left = n > k ? h[n - 1] : 0, v = h[0], ask = /equal groups of|count the (?:cookies|teams|towers)|how many cookies|find what is left|groups of \d|draw \d dots on each/.test(q); if (ask && k >= 2 && k + (left ? 1 : 0) === n && left < v && !claim && !/which|circle/.test(q)) { if (!hit(k) || (/equal groups of/.test(q) && !hit(v))) return null; const D = make(), D1 = plan2(D, x => { x.T.slice(0, k).forEach((t, i) => { t.t = { t: String(i + 1), c: 'b' }; }); });
      return out('groups', dn => E.a(k, dn) + W('groups of') + (/equal groups of/.test(q) ? E.a(v, dn) : E.g(v)), [{ say: `Look at 1 group. It has ${Y(v)}.`, D: plan2(D, x => { x.T.slice(1).forEach(t => { t.dim = true; }); }) }, { say: `Count the groups of ${v}: ${Bb(runOn(1, k))}.${left ? ` ${left} is left over.` : ''}`, D: D1 }, { say: `There are ${A(k)} groups of ${A(v)}.${left ? ` ${A(left)} left over.` : ''}` + fin(left ? `${left} is not enough for a group of ${v}.` : 'Every group has the same number.', `${Bb(k)} groups of ${Bb(v)}.`), D: plan2(D1, x => { x.note = { t: `${k} groups of ${v}`, c: 'b' }; }) }]); } }

    /* k groups of v in all: 3 × 5, count in 2s, cups that fill 2 jugs */
    { let k = 0, v = 0, m; if ((m = q.match(/^(\d+) × (\d+) =\s*$/)) && n === 1) { k = +m[1]; v = +m[2]; } else if ((m = q.match(/(\d+) cubes of (\d+) cm make (\d+)/)) && yes) { k = +m[1]; v = +m[2]; if (k * v !== +m[3]) return null; } else if ((m = q.match(/tower has (\d+) cubes\. each cube is (\d+) cm/))) { k = +m[1]; v = +m[2]; } else if ((m = q.match(/(\d+) \w+ fills? 1 \w+\. how many \w+ fill (\d+)/)) && flat && +m[1] === h[0]) { v = h[0]; k = +m[2]; } else if ((m = q.match(/count in (\d)s/)) && flat && n > 1 && sum % m[1] === 0) { v = +m[1]; k = sum / v; }
      if (k > 1 && k < 7 && v && k * v <= 30 && hit(yes ? k * v : k * v)) { const t = k * v, D = { T: Array.from({ length: k }, (_, i) => tower(K.C(v, i % 8), { b: String(v) })) }; return out('joined', dn => (yes ? E.g(k) + W('of') + E.g(v) : E.g(k) + E.op('×') + E.g(v)) + is + E.a(t, dn), [{ say: `Make 1 group of ${Y(v)}.`, D: { T: [cl(D.T[0])] } }, { say: `Make ${Y(k)} groups of ${v}.`, D }, { say: `Count in ${v}s: ${Array.from({ length: k }, (_, i) => i === k - 1 ? A(t) : (i + 1) * v).join(', ')}.${yes ? ` ${A('True')}.` : ''}` + fin(`${k} groups of ${v} is ${t}.`, `${Bb(k)} × ${Bb(v)} is ${Bb(t)}.`), D: plan2(D, x => { x.T.forEach((c, i) => { c.t = { t: String((i + 1) * v), c: i === k - 1 ? 'b' : 'k' }; }); }) }]); } }

    /* half of N, N ÷ k, the number that was doubled */
    { let N = 0, k = 2, m; if ((m = q.match(/half of (\d+)/)) && !claim) N = +m[1]; else if (/half as (?:tall|long)/.test(q) && n === 1) N = h[0]; else if ((m = q.match(/(\d+) ÷ (\d+)/)) && n === 1) { N = +m[1]; k = +m[2]; } else if (n === 2 && flat && (m = q.match(/doubled to make (\d+)|double (?:_+ )?is (\d+)|put (\d+) counters in 2 equal rows|share (\d+) \w+ between 2/))) N = +(m[1] || m[2] || m[3] || m[4]);
      if (N && N <= 20 && N % k === 0 && k >= 2 && k <= 6 && (n > 1 ? sum === N : h[0] === N) && hit(N / k)) { const v = N / k, cs = K.C(N, 0), D = { T: [tower(cs, { b: String(N) })] }, D1 = { T: Array.from({ length: k }, (_, i) => tower(cs.slice(i * v, i * v + v).map(c => Object.assign({}, c, { b: i % 2 ? 1 : 0 })), { b: null })) }, dbl = /doubl/.test(q);
        return out('split', dn => dbl ? W('Double') + E.a(v, dn) + is + E.g(N) : k === 2 ? W('Half of') + E.g(N) + is + E.a(v, dn) : E.g(N) + E.op('÷') + E.g(k) + is + E.a(v, dn), [{ say: `Make 1 tower of ${Y(N)}.`, D }, { say: `Share it into ${Y(k)} equal towers.`, D: D1 }, { say: `Each tower has ${A(v + cm)}. ${dbl ? `Double ${v} is ${N}.` : k === 2 ? `Half of ${N} is ${A(v)}.` : `${N} ÷ ${k} = ${A(v)}.`}` + fin(`${k} towers of ${v} make ${N}.`, dbl ? `Double ${Bb(v)} is ${Bb(N)}.` : k === 2 ? `Half of ${Bb(N)} is ${Bb(v)}.` : `${Bb(N)} shared by ${Bb(k)} is ${Bb(v)}.`), D: plan2(D1, x => { x.T.forEach(t => { t.b = String(v); }); x.line = { j: v, i0: 0, i1: k - 1 }; }) }]); } }
    { const m = q.match(/double (\d+) cm/) || (/double the height/.test(q) && q.match(/(\d+) cm tall/)); if (m && n === 1 && +m[1] <= 10 && h[0] === 2 * m[1] && hit(h[0])) return out('add', dn => W('Double') + E.g(m[1]) + is + E.a(h[0], dn), addPlan(+m[1], +m[1], false)); }

    /* parts and whole: "Which number is the whole? 1064" */
    if (n === 1 && /whole|greater part/.test(q)) { const t = (q.match(/\d{3,}/) || [])[0], w = h[0], ws = String(w); if (!t) return null; let pr = null; [t.startsWith(ws) ? t.slice(ws.length) : null, t.endsWith(ws) ? t.slice(0, -ws.length) : null].forEach(r => { if (r) for (let i = 1; i < r.length; i++) if (+r.slice(0, i) + +r.slice(i) === w && r[i] !== '0') pr = pr || [+r.slice(0, i), +r.slice(i)]; }); if (!pr) return null; const gp = /greater part/.test(q), nw = no && (q.match(/says (\d+) is the whole/) || [])[1]; if (!hit(gp ? Math.max(...pr) : w) || (claim && !nw)) return null;
      const D = { T: pr.map((v, i) => tower(K.C(v, i), { b: String(v), t: { t: 'part', c: 'k' } })) }, D1 = plan2(D, x => { x.T[0].cs.push(...x.T[1].cs); x.T = [x.T[0]]; x.T[0].b = ws; x.T[0].t = { t: 'whole', c: 'b' }; });
      if (gp) return out('whole', dn => W('The greater part') + is + E.a(Math.max(...pr), dn), [{ say: `${Y(w)} is the whole. The parts are ${Y(pr[0])} and ${Y(pr[1])}.`, D }, { say: 'Look across from the top of the short tower.', D: plan2(D, x => { x.line = { j: Math.min(...pr), i0: 0, i1: 1 }; }) }, { say: `${A(Math.max(...pr))} is the greater part. It has more cubes.` + fin('The whole is not a part.', `${Bb(Math.max(...pr))} is greater than ${Bb(Math.min(...pr))}.`), D: plan2(D, x => { x.ring = { ids: x.T[pr[0] > pr[1] ? 0 : 1].cs.map(c => c.id), c: 'b' }; }) }]);
      return out('whole', dn => E.g(pr[0]) + W('and') + E.g(pr[1]) + W('make') + E.a(w, dn), [{ say: `The 2 small numbers are parts: ${Y(pr[0])} and ${Y(pr[1])}.`, D }, { say: 'Put the parts together. This is the whole.', D: plan2(D1, x => { x.T[0].b = null; x.T[0].t = null; }) }, { say: `The whole is ${A(w)}.${nw ? ` ${A('No')}, ${nw} is a part.` : ''}` + fin(`${pr[0]} + ${pr[1]} = ${w}.`, `The ${Bb('whole')} is the greatest number.`), D: D1 }]); }

    /* add the 2 towers: parts, a bond, "how many in all?", 13 is 10 and 3 */
    { let p = 0, r = 0; const m = q.match(/^(\d) cubes and (\d) cubes\. how many/); if (m) { p = +m[1]; r = +m[2]; } else if (n === 2 && !claim && low > 0 && (/\+|in all|whole|bond|in total|number sentence|\bparts?\b/.test(q) || (h[0] === 10 && /draw|build|make|show|fill/.test(q))) && !/\d \+ \d|how many more/.test(q)) [p, r] = h; if (p && r && p <= 10 && r <= 10 && hit(p + r) && !/ordered|staircase/.test(q)) return out('add', dn => E.g(p) + E.op('+') + E.g(r) + is + E.a(p + r, dn), addPlan(p, r, false)); }

    /* a block diagram: read one bar, or compare two by name */
    if (/chose/.test(q) && n >= 3) { const V = ['strawberry', 'mint', 'lemon', 'vanilla', 'chocolate', 'cat', 'dog', 'fish', 'bird'], g = (q.match(/[a-z]+(?=0123)/) || [])[0] || '', L = V.filter(w => g.includes(w)).sort((a, b) => g.indexOf(a) - g.indexOf(b)), D = make(i => ({ b: L[i] ? L[i].slice(0, 6) : '' })), one = q.match(/how many children chose (?:an? )?(\w+)\./), two = q.match(/how many more chose (?:an? )?(\w+) than (?:an? )?(\w+)/), zero = /flavor 0 children/.test(q); if (L.length < n) return null; D.T.forEach((t, i) => { t.b = L.some(w => w.length > 6) ? L[i][0].toUpperCase() : L[i]; });
      if (one && L.includes(one[1]) && L.indexOf(one[1]) < n) { const i = L.indexOf(one[1]), v = h[i]; if (!v || !hit(v)) return null; return out('block', dn => W(one[1]) + is + E.a(v, dn), [{ say: `Find ${Y(one[1])}. It is block tower ${i + 1}.`, D: plan2(D, x => { x.T.forEach((t, j) => { if (j !== i) t.dim = true; }); }) }, { say: `1 block is 1 child. Count up: ${Bb(runOn(1, v))}. ${A(v)} children chose ${one[1]}.` + fin('The top of the tower tells how many.', `${Bb(v)} children chose ${one[1]}.`), D: plan2(D, x => { x.T.forEach((t, j) => { if (j !== i) t.dim = true; }); x.T[i].cs.forEach((c, j) => { c.l = String(j + 1); if (j === v - 1) c.lc = 'b'; }); }) }]); }
      if (two) { const i = L.indexOf(two[1]), j = L.indexOf(two[2]); if (i < 0 || j < 0 || i >= n || j >= n || h[i] <= h[j] || !hit(h[i] - h[j])) return null; return out('block', dn => E.g(h[i]) + E.op('-') + E.g(h[j]) + is + E.a(h[i] - h[j], dn), cmpPlan(h, { kind: 'diff', pair: [i, j], dim: true })); } return null; }

    /* count one tower: a length in cubes, tens on ten frames, "draw 5 cubes" */
    if (n === 1 && h[0] >= 2 && /how (?:tall|long) is|find the length|what number is on|how many tens\? what number|\d cubes long\. start|draw \d+ cubes on the scale/.test(q) && !/ruler|inches/.test(q) && !/yes ?no|and shorter|frames\. how many full/.test(q) && hit(h[0])) return out('count', dn => W('How many cubes?') + E.a(h[0], dn), countPlan(h[0], false));

    /* lengths in cm: the cubes stand for the centimeters; a problem whose title or unit stopped the first reading */
    if (n === 2 && (cm || !/[×÷]|times/.test(q))) { const Q2 = readProb(Object.assign({}, P, { text: I.text.replace(/0123456789\d*|\d{5,}/g, ' ').replace(/(\d)\s*cm\b/g, '$1').replace(/\bcm\b/g, ' ') }), S0); if (Q2) return { again: Q2 }; if (/^\d+ \d+$/.test(q) && /write [<>=]/.test(SM.lower(I.how.join(' ')))) return { again: { kind: 'cmp', h, Q: { kind: 'sign', pair: h[0] >= h[1] ? [0, 1] : [1, 0] }, sign: true } }; }
    return null;
  }
  /* kinds that need a set-up read from the words: number runs ("9, 8, 7, "), 2 number sentences, near doubles, between, totals */
  const twOf = L => ({ tw: L.map(v => Array.from({ length: v }, () => 0)) }), runs = (a, b) => Array.from({ length: Math.abs(b - a) + 1 }, (_, i) => a + (b < a ? -i : i));
  function runProb(P) {
    const SM = window.AwsajSM; if (!SM) return null; const I = SM.info(P), q = I.low.trim(); let m;
    if (/\bnotes? are worth\b/.test(q)) return 'no';
    if ((m = q.match(/^(?:count back(?:wards)?[.:]? )?(\d+), (\d+), (\d+),? *\d{0,6}$/)) || (m = q.match(/^(?:count back(?:wards)?[.:]? )?(\d+), (\d+), , (\d+)/))) {
      const L = m.slice(1).map(Number), d = L[1] - L[0], gap = /, , /.test(q); if (Math.abs(d) !== 1 || L[2] !== L[1] + (gap ? 2 : 1) * d || Math.max(...L) > 20) return null; const end = gap ? L[2] : L[2] + d; if (end < 1) return null;
      return moreProb(Object.assign({}, P, { text: `${L.join(', ')},` }), twOf(runs(L[0], end))); }
    if ((m = q.match(/count on 1 counter at a time\. (\d+), (?:(\d+), )?/)) && I.exact) { const a = +m[1], v = TK.numsIn(I.answer); if (v.length !== 2 || v[1] !== v[0] + 1 || v[0] !== +(m[2] || a) + 1) return null; return moreProb(Object.assign({}, P, { text: m[2] ? `${a}, ${m[2]},` : `track ${a}` }), twOf(runs(a, v[1]))); }
    return null;
  }
  function moreProb2(P, S0) {
    const SM = window.AwsajSM; if (!SM) return null;
    const I = SM.info(P), q = I.low, h = S0.tw.map(x => x.length), n = h.length, E = TK.EQ, W = x => `<span class="eq-w">${x}</span>`, is = '<span class="eq-op">=</span>', K = bag(), Aa = I.exact ? SM.lower(I.answer) : '', nums = TK.numsIn(Aa), hit = v => SM.agrees(I, v), sum = h.reduce((a, b) => a + b, 0), top = Math.max(...h), low = Math.min(...h);
    const no = /^\W*(no|false|not)\b/.test(Aa), yes = /^\W*(yes|true)\b/.test(Aa), tf = /true ?false|true or false/.test(q), out = (kind, eq, st) => ({ kind, eq, st }), fin = (w, e) => E.end(w, e), plan2 = (D, f) => { const x = cl(D); delete x.from; f(x); return x; };
    const mk = (L, o) => ({ T: L.map((v, i) => tower(K.C(v, i % 8), Object.assign({ b: String(v) }, o && o(i)))) }), across = D => plan2(D, x => { x.line = { j: Math.min(...x.T.map(t => t.cs.length)), i0: 0, i1: x.T.length - 1 }; }); let m;
    if (top > 30) return null;

    /* 2 number sentences: 20 − 5 and 20 − 6 */
    if (n === 2 && (m = q.match(/(\d+) ([+−-]) (\d+) (= )?(\d+) ([+−-]) (\d+)/))) { const mn = x => x.replace('-', '−'), v = (a, o, b) => o === '+' ? +a + +b : a - b, a = v(m[1], m[2], m[3]), b = v(m[5], m[6], m[7]), L = mn(`${m[1]} ${m[2]} ${m[3]}`), R = mn(`${m[5]} ${m[6]} ${m[7]}`); if (a !== h[0] || b !== h[1]) return null;
      const sg = a > b ? '>' : a < b ? '<' : '=', D = mk(h); if (I.exact ? (tf ? (yes ? a !== b : a === b) : !Aa.includes(sg)) : !m[4]) return null; const w = m[4] ? (a === b ? 'True' : 'False') : null;
      return out('sentence', dn => w ? E.g(L) + is + E.g(R) + E.a(w, dn) : E.g(L) + E.a(sg, dn) + E.g(R), [{ say: `Work out each side. ${L} = ${Y(a)}. ${R} = ${Y(b)}.`, D }, { say: 'Look across the tops.', D: across(D) }, { say: `${a === b ? 'The towers are level' : `${Math.max(a, b)} is taller`}: ${a} ${A(sg)} ${b}. ${w ? `Circle ${A(w)}.` : `So ${L} ${A(sg)} ${R}.`}` + fin(a === b ? 'Both sides have the same value.' : 'The taller tower is the greater number.', a === b ? 'The 2 sides are the same.' : `${Bb(a)} is ${a > b ? 'greater' : 'less'} than ${Bb(b)}.`), D: across(D) }]); }

    /* near doubles; double or not; is 3 the same as 3 */
    if (n === 2 && Math.abs(h[0] - h[1]) === 1 && low > 0 && /near double|double \d+ and 1 more/.test(q)) { m = q.match(/(\d+) is double (\d+) and 1 more/); if (m ? +m[2] !== low || !(m[1] == sum ? yes : no) : !new RegExp(`${h[0]} \\+ ${h[1]}`).test(Aa)) return null;
      const D = mk(h), i = h[0] > h[1] ? 0 : 1, D1 = plan2(across(D), x => { x.T[i].cs[top - 1].b = 2; }), w = m ? (yes ? 'True' : 'False') : null;
      return out('near', dn => m ? W(`Double ${low} and 1 more`) + is + E.a(sum, dn) : E.a(`${h[0]} + ${h[1]}`, dn) + W('is a near double'), [{ say: `Make ${Y(h[0])} and ${Y(h[1])}.`, D }, { say: `Look across. ${top} is ${low} and <span class="dm-g">1</span> more.`, D: D1 }, { say: `Double ${low} is ${low * 2}. 1 more is ${A(sum)}. ${m ? `Circle ${A(w)}.` : `${A(`${h[0]} + ${h[1]}`)} is a near double.`}` + fin('A near double is a double and 1 more.', `Double ${Bb(low)}, and 1 more.`), D: D1 }]); }
    if (n === 2 && low > 0 && (/double or not|circle the (?:\w+ )?(?:that (?:is|shows) a )?double/.test(q) || ((m = q.match(/is (\d+) the same as (\d+)/)) && +m[1] === h[0] && +m[2] === h[1]))) { const ok = h[0] === h[1]; if (Aa ? /\bnot\b/.test(Aa) === ok : !ok) return null; if (Aa && !hit(h[0])) return null; const D = mk(h), sm = /the same as/.test(q);
      return out('double', dn => E.g(h[0]) + W('and') + E.g(h[1]) + E.a(sm ? 'the same' : ok ? 'a double' : 'not a double', dn), [{ say: `Count each part: ${Y(h[0])} and ${Y(h[1])}.`, D }, { say: 'Look across the tops.', D: across(D) }, { say: `${ok ? `The tops are level. ${h[0]} and ${h[1]} are the same` : `${h[0]} and ${h[1]} are not the same`}: ${A(sm ? 'yes, the same' : ok ? 'a double' : 'not a double')}.` + fin(sm ? 'The tops stop at the same line.' : 'A double is two the same.', ok ? `${Bb(h[0])} and ${Bb(h[1])}: the same.` : 'Not the same, not a double.'), D: across(D) }]); }

    /* fourths: 4 equal groups */
    if (n === 4 && low > 0 && /fourths/.test(q)) { const ok = low === top; if (I.exact ? (yes || /^a\b/.test(Aa)) !== ok : ok) return null; const D = mk(h), w = ok ? 'Yes' : 'No';
      return out('equal', dn => W('Fourths?') + E.a(w, dn), [{ say: `Count each group: ${h.map(Y).join(', ')}.`, D }, { say: 'There are 4 groups. Look across the tops.', D: across(D) }, { say: ok ? `Each group has ${h[0]}. 4 equal groups are ${A('fourths')}. ${A('Yes')}.` + fin('Fourths are 4 equal groups.', `4 equal groups of ${Bb(h[0])}.`) : `The groups are not the same: ${A('not fourths')}. ${A('No')}.` + fin('Fourths are 4 equal groups.', `${Bb('Not the same')}, so not fourths.`), D: across(D) }]); }

    /* a number between 2 numbers: every answer */
    { let a, b; if ((m = q.match(/longer than (\d+) cubes and shorter than (\d+)/)) || (m = q.match(/between (\d+) and (\d+) cubes/)) || (m = q.match(/greater than (\d+)\. it is less than (\d+)/))) { a = +m[1]; b = +m[2]; } else if ((m = q.match(/missing number be\? (\d+)\?(\d+)/))) { a = Math.min(m[1], m[2]); b = Math.max(m[1], m[2]); }
      if (a && b - a > 1 && b - a < 6 && b <= 20) { const L = runs(a + 1, b - 1); if (!L.every(v => nums.includes(v))) return null; const len = /longer|long/.test(q), D = mk([a, b], () => ({})), D1 = { T: [cl(D.T[0]), ...L.map(v => tower(K.C(v, 2), { b: String(v) })), cl(D.T[1])] };
        return out('between', dn => E.g(a) + W('<') + E.a(L.join(' or '), dn) + W('<') + E.g(b), [{ say: `Make ${Y(a)} and ${Y(b)}. Our tower goes between them.`, D }, { say: `It is ${len ? 'longer' : 'more'} than ${a} and ${len ? 'shorter' : 'less'} than ${b}.`, D: plan2(D, x => { x.line = { j: a, i0: 0, i1: 1 }; }) }, { say: `${A(L.join(' or '))} ${L.length > 1 ? 'can work' : 'works'}. ${L.length > 1 ? 'Any one is right.' : ''}` + fin(`After ${a} and before ${b}.`, `Between ${Bb(a)} and ${Bb(b)}.`), D: D1 }]); } }

    /* how many in all: 3 or more parts, by name or the whole table */
    if (n >= 3 && nums.length && /in all\b|chose a \w+, a \w+ or a/.test(q) && !/chose .*\bmore\b/.test(q)) { const t = nums[nums.length - 1], N = nums.slice(0, -1); if (N.length < 2 || N.length > 3 || !N.every(v => h.includes(v)) || N.reduce((a, b) => a + b, 0) !== t || !hit(t) || t > 20) return null;
      const D = mk(N), all = D.T.flatMap(x => x.cs), D1 = { T: [tower(cl(all), { b: String(t) })] };
      return out('total', dn => N.map(v => E.g(v)).join(E.op('+')) + is + E.a(t, dn), [{ say: `Read the parts: ${N.map(Y).join(', ')}.`, D }, { say: 'Put all the parts together in 1 tower.', D: D1 }, { say: `Add: ${N[0]} + ${N[1]} = ${N[0] + N[1]}${N[2] ? `. ${N[0] + N[1]} + ${N[2]} = ${A(t)}` : ''}. ${A(t)} in all.` + fin('In all means put the parts together.', `${N.map(v => Bb(v)).join(' and ')} is ${Bb(t)}.`), D: D1 }]); }

    /* add 0; the row of 5 and 2 more */
    { let a, b; if ((m = q.match(/(\d+) \+ (\d+) =/)) && (m[1] === '0' || m[2] === '0')) { a = +m[1]; b = +m[2]; } else if ((m = q.match(/(?:^|\. )0(\d)\s?\+/)) && n === 2 && !h[0]) { a = 0; b = +m[1]; }
      if (a !== undefined && a + b > 0 && a + b <= 20 && hit(a + b)) { const t = a + b, D = mk([a, b]); return out('add', dn => E.g(a) + E.op('+') + E.g(b) + is + E.a(t, dn), [{ say: `Make ${Y(a)} and ${Y(b)}. 0 is no cubes.`, D }, { say: `Put them together. We still have ${A(t)}: ${a} + ${b} = ${A(t)}.` + fin('Adding 0 changes nothing.', `${Bb(t)} and 0 is ${Bb(t)}.`), D: { T: [tower(cl(D.T[b ? 1 : 0].cs), { b: String(t) })] } }]); }
      if ((m = q.match(/^(\d) on the top row and (\d) more\. how many/)) && hit(+m[1] + +m[2])) return out('add', dn => E.g(m[1]) + W('and') + E.g(m[2]) + is + E.a(+m[1] + +m[2], dn), addPlan(+m[1], +m[2], false)); }
    /* 6 and 0 */
    if (n === 2 && low === 0 && top > 0 && /<, > or =/.test(q) && I.exact) { const sg = h[0] > h[1] ? '>' : '<', D = mk(h); if (Aa.replace(/\s/g, '') !== `${h[0]}${sg}${h[1]}`) return null; return out('cmp', dn => E.g(h[0]) + E.a(sg, dn) + E.g(h[1]), [{ say: `Make ${Y(h[0])} and ${Y(h[1])}. 0 is no cubes.`, D }, { say: `${top} is more than none: ${h[0]} ${A(sg)} ${h[1]}.` + fin('Any cubes are more than 0.', `${Bb(h[0])} is ${sg === '>' ? 'greater' : 'less'} than ${Bb(h[1])}.`), D }]); }

    /* count one tower: "The ball is __ cubes", "How many tens?" */
    if (n === 1 && h[0] > 1 && (/^the \w+ is (?:_+ )?cubes|^1 full ten frame and \d more|count the small rods|ones tens|^\d tens? is|tens is equal to/.test(q) || (/draw \d+\. fill the first ten/.test(q) && q.includes('draw ' + h[0]))) && hit(h[0])) return out('count', dn => W('How many cubes?') + E.a(h[0], dn), countPlan(h[0], false));
    if (n === 2 && h[0] === h[1] && /^how many (?:apples|\w+)\?$/.test(q.trim()) && hit(h[0])) return out('count', dn => W('How many?') + E.a(h[0], dn), countPlan(h[0], false));
    return null;
  }
  /* 22 Dec, round 2: problems whose words are only in the "how" lines (a picture on the slide), open tasks with more than one right
     answer, fractions as cubes, "all the lengths over 10", 2 signs in 1 problem, notes, tens. Read last. */
  function moreProb3(P, S0) {
    const SM = window.AwsajSM; if (!SM) return null;
    const I = SM.info(P), q = I.low.replace(/★/g, '').trim(), hw = SM.lower((I.how || []).join(' ')), h = S0.tw.map(x => x.length), n = h.length, E = TK.EQ, W = x => `<span class="eq-w">${x}</span>`, is = '<span class="eq-op">=</span>', K = bag();
    const Aa = SM.lower(I.answer || ''), nums = TK.numsIn(Aa), hn = TK.numsIn(hw), hit = v => SM.agrees(I, v), sum = h.reduce((a, b) => a + b, 0), top = Math.max(...h), low = Math.min(...h), no = /^\W*(no|false)\b/.test(Aa), yes = /^\W*(yes|true)\b/.test(Aa), src = q.length > 3 ? q : hw, blank = q.length < 4;
    const out = (kind, eq, st) => ({ kind, eq, st }), fin = (w, e) => E.end(w, e), plan2 = (D, f) => { const x = cl(D); delete x.from; f(x); return x; }, mk = (L, o) => ({ T: L.map((v, i) => tower(K.C(v, i % 8), Object.assign({ b: String(v) }, o && o(i)))) }), and = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1], or = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' or ' + L[L.length - 1];
    const line = (D, j) => plan2(D, x => { x.line = { j, i0: 0, i1: x.T.length - 1 }; }), sig = (a, b) => a > b ? '>' : a < b ? '<' : '=', rel = (a, b) => a > b ? 'greater than' : a < b ? 'less than' : 'equal to', cu = v => v === 1 ? '1 cube' : v + ' cubes'; let m;
    const adds = (a, b) => out('add', dn => E.g(a) + W('and') + E.g(b) + is + E.a(a + b, dn), addPlan(a, b, true)), shift = (N, more) => ({ again: { kind: 'shift', N, k: 1, more, R: more ? N + 1 : N - 1 } }), diff = () => ({ again: { kind: 'cmp', h, Q: { kind: 'diff', pair: h[0] >= h[1] ? [0, 1] : [1, 0] }, eq: [top, low, top - low] } }), whichQ = (big, fam) => ({ again: { kind: 'cmp', h, Q: { kind: 'which', pair: h[0] >= h[1] ? [0, 1] : [1, 0], big, fam } } });
    if (!sum || top > 50) return null;

    /* 10 and some more */
    if (n === 2 && h[0] === 10 && h[1] > 0 && h[1] <= 10 && sum <= 20 && (/full ten frame and \d more|draw 1\d\. fill the first ten|draw counters to show 1\d/.test(q) || blank && (hn.includes(10) || /full ten/.test(hw))) && (I.exact ? hit(sum) || nums.includes(10) && nums.includes(h[1]) && q.includes(String(sum)) : blank ? hn.includes(sum) || new RegExp(`both show ${sum}`).test(hw) || new RegExp(`has 10 and ${h[1]}\\b`).test(hw) : hit(sum) || hn.includes(sum) || q.includes(`frame and ${h[1]} more`))) return adds(10, h[1]);

    /* the picture's words are only in the how lines */
    if (blank) {
      if (n === 1 && ((m = hw.match(/(?:find|say) (\d+)\.? ?1 jump (right|back)/)) || (m = hw.match(/say (\d+)\. count (on|back) 1/))) && +m[1] === h[0] && h[0] > 1) { const up = /right|on/.test(m[2]); return hn.includes(up ? h[0] + 1 : h[0] - 1) ? shift(h[0], up) : null; }
      if (n === 1 && h[0] > 1 && h[0] <= 20 && new RegExp(`touch (?:each mark: )?0(?: to |, 1, )${h[0]}\\b|count to ${h[0]}\\b|count the cubes\\. write ${h[0]}\\b|count the marks to the arrow: ${h[0]}\\b`).test(hw)) return out('count', dn => W('Count to') + E.a(h[0], dn), countPlan(h[0], false));
      if (n === 2 && /find (\d+)\. find (\d+)\. color/.test(hw) && h[1] === h[0] + 1 && hn[0] === h[0] && hn[1] === h[1]) return shift(h[0], true);
      if (n === 2 && top > low && low > 0 && ((/count the extra|with no partner|match the/.test(hw) && hn.includes(top - low)) || hw.replace(/[−–]/g, '-').includes(`${top} - ${low} = ${top - low}`))) return diff();
      if (n === 2 && top > low && low > 0 && (/which comes later|which row is longer|holds more/.test(hw)) && !no && !yes) return whichQ(true, /longer/.test(hw) ? 'length' : /holds/.test(hw) ? 'capacity' : 'greater');
      if (n === 2 && top > low && /balloon|count each tower/.test(hw) && /circle false/.test(hw)) { const D = mk(h, i => ({ b: ['balloon ', 'apple '][i] + h[i] })); if (!/balloon/.test(hw) || h[0] > h[1]) return null;
        return out('claim', dn => W('Is the balloon heavier?') + E.a('No', dn), [{ say: `The balloon balances ${Y(cu(h[0]))}. The apple balances ${Y(cu(h[1]))}.`, D }, { say: 'Line up the bottoms. Look across the tops.', D: line(D, low) }, { say: `The apple is heavier: ${h[1]} is more than ${h[0]}. ${A('False')}.` + fin('Big is not always heavy.', 'Count the cubes, not the size.'), D: line(D, low) }]); }
      if (n === 1 && h[0] > 1 && h[0] < 15 && (m = hw.match(/draw (more|fewer) than (\d+) cubes/)) && +m[2] === h[0]) return openP(h[0], m[1] === 'more', 3);
      if (n === 4 && low === top && low === 2 && /say 2, 4, 6/.test(hw)) return byK(h, 'Count by 2s');
      if (n === 2 && h[0] === h[1] && (m = hw.match(/double (\d+) is (\d+)/)) && +m[1] === h[0] && +m[2] === sum) return dbl(h[0]);
      if (n === 2 && h[0] === h[1] && new RegExp(`write ${h[0]} × 2`).test(hw)) return dbl(h[0], `${h[0]} × 2 = ${sum}`);
      if (n >= 2 && n <= 4 && (m = hw.match(/count each group\. find (\d+)/)) && h.filter(v => v === +m[1]).length === 1) return whichN(+m[1]);
      if (n === 3 && new Set(h).size === 3 && /find the fewest: ([a-c])\. then (\d+), then (\d+)/.test(hw)) { m = hw.match(/find the fewest: ([a-c])\. then (\d+), then (\d+)/); const v = h.slice().sort((a, b) => a - b); return 'abc'[h.indexOf(low)] === m[1] && +m[2] === v[1] && +m[3] === v[2] ? orderP(false, true) : null; }
      if (n === 2 && /the jug holds (\d+) /.test(hw)) { m = hw.match(/the jug holds (\d+) (\w+ ?\w*)/); const v = +m[1]; return top === v && low < v ? countP(v, m[2].trim()) : null; }
      if (n === 3 && /the jug holds (\d+) /.test(hw)) { m = hw.match(/the jug holds (\d+) (\w+)/); return h[0] === +m[1] ? countP(h[0], m[2]) : null; }
      return null;
    }
    function countP(v, w) { const D = mk([v]), D0 = plan2(D, x => { x.T[0].b = null; }), D1 = plan2(D, x => { labelUp(x.T, 1, v); }); if (v < 1) return null; return out('count', dn => W('How many ' + w + '?') + E.a(v, dn), [{ say: `Put 1 cube down for each one that goes in.`, D: D0 }, { say: `Count the cubes: ${Bb(runOn(1, v))}. It holds ${A(v + ' ' + w)}.` + fin('Stop when it is full.', `It holds ${Bb(v)}.`), D: D1 }]); }
    function dbl(v, w) { const D = mk([v, v]), t = v * 2, D1 = { T: [tower(cl(D.T.flatMap(x => x.cs)), { b: String(t) })] }; return out('double', dn => E.g(v) + E.op('+') + E.g(v) + is + E.a(t, dn), [{ say: `Make ${Y(v)}. Make the same again: ${Y(v)}.`, D }, { say: `Put them together: ${v} + ${v} = ${A(t)}.${w ? ` So ${w.replace(/\d+$/, x => A(x))}.` : ''}` + fin('A double is two the same.', `Double ${Bb(v)} is ${Bb(t)}.`), D: D1 }]); }
    function byK(L, w) { const v = L[0], D = mk(L, () => ({ b: '' })), R = L.map((_, i) => (i + 1) * v), D1 = plan2(D, x => { x.T.forEach((t, i) => { t.b = String(R[i]); }); }), t = R[R.length - 1]; return out('byk', dn => R.slice(0, -1).map(x => E.g(x)).join(W(',')) + W(',') + E.a(t, dn), [{ say: `Each tower has ${Y(v)}. Make ${L.length} towers.`, D }, { say: `${w}: ${R.slice(0, -1).join(', ')}, ${A(t)}.` + fin(`Each new tower is ${v} more.`, `${R.slice(0, -1).join(', ')}, ${Bb(t)}.`), D: D1 }]); }
    function openP(v, more, k) { const L = more ? [v + 1, v + 2, v + 3].slice(0, k) : [v - 1, v - 2, v - 3].filter(x => x > 0).slice(0, k), D = mk([v]), D1 = { T: [cl(D.T[0]), tower(K.C(L[0], 1), { b: String(L[0]) })], line: { j: Math.min(v, L[0]), i0: 0, i1: 1 } }, D2 = { T: [cl(D.T[0]), ...L.map((x, i) => tower(i ? K.C(x, 1) : cl(D1.T[1].cs), { b: String(x) }))], line: { j: v, i0: 0, i1: L.length } }, w = more ? 'more' : 'fewer';
      return out('open', dn => W(w[0].toUpperCase() + w.slice(1) + ' than') + E.g(v) + E.a(or(L), dn), [{ say: `Make ${Y(v)}. We need ${w} than ${v}.`, D }, { say: `Try ${Y(L[0])}. It is 1 ${w} than ${v}. It works.`, D: D1 }, { say: `${A(or(L))} all work.${more ? ' Any number after ' + v + ' is right.' : ' Any number before ' + v + ' is right.'}` + fin(`${more ? 'More' : 'Fewer'} means a ${more ? 'taller' : 'shorter'} tower.`, `${Bb(L[0])} is ${w} than ${Bb(v)}.`), D: D2 }]); }
    function whichN(v, nm) { const D = mk(h); if (nm === 'the red shape' && n === 2) D.T.forEach((t, j) => t.cs.forEach(c => { c.b = h[j] === v ? 1 : 0; })); const i = h.indexOf(v), o = h.filter((_, j) => j !== i); return out('which', dn => W('Which has ' + v + '?') + E.a(nm || `the ${CN[i % 8]} tower`, dn), [{ say: `Count each one: ${h.map(Y).join(', ')}.`, D: plan2(D, x => { x.T.forEach(t => t.cs.forEach((c, j) => { c.l = String(j + 1); })); }) }, { say: `The ${nm ? ['1st', '2nd', '3rd', '4th'][i] : CN[i % 8]} tower has ${A(v)}. ${o.length > 1 ? 'The others have ' + and(o) : 'The other has ' + o[0]}.${nm ? ` So it is ${A(nm)}.` : ''}` + fin('The last number we say is how many.', `This one has ${Bb(v)}.`), D: plan2(D, x => { x.ring = { ids: x.T[i].cs.map(c => c.id), c: 'b' }; }) }]); }
    function orderP(dn, let1, rank) { const ix = h.map((_, i) => i).sort((a, b) => dn ? h[b] - h[a] : h[a] - h[b]), D = mk(h, i => ({ t: let1 ? { t: 'ABCD'[i], c: 'k' } : null })), D1 = plan2(D, x => { x.ring = { ids: x.T[ix[0]].cs.map(c => c.id), c: 'b' }; }), nm = i => let1 ? 'ABCD'[i] : h[i], L = ix.map(nm), D2 = rank ? plan2(D, x => { x.T.forEach((t, i) => { t.t = { t: String(ix.indexOf(i) + 1), c: 'b' }; }); }) : plan2(D, x => { x.T = ix.map(i => x.T[i]); }), w = dn ? 'greatest' : 'smallest', w2 = dn ? 'smallest' : 'greatest';
      return out('order', d => L.map(x => E.a(x, d)).join(W(',')), [{ say: `Make a tower for each one: ${h.map((v, i) => (let1 ? 'ABCD'[i] + ' ' : '') + Y(v)).join(', ')}.`, D }, { say: `The ${w} goes first: ${A(L[0])}.`, D: D1 }, { say: rank ? `The tower of ${ix.map((i, j) => `${h[i]} is number ${A(j + 1)}`).join('. The tower of ')}. Write ${A(h.map((_, i) => ix.indexOf(i) + 1).join(', '))}.` + fin('1 is the shortest. 3 is the tallest.', `Shortest first, ${Bb('tallest')} last.`) : `Then the next one. The ${w2} is last: ${L.map(x => A(x)).join(', ')}.` + fin(`Each tower is ${dn ? 'shorter' : 'taller'} than the one before.`, `${Bb(w[0].toUpperCase() + w.slice(1))} first, ${Bb(w2)} last.`), D: D2 }]); }

    /* open tasks: draw more / fewer, a tower taller than mine */
    if ((n === 1 || /taller than my tower/.test(q)) && h[0] > 1 && h[0] < 15 && ((m = q.match(/(?:has|than) (\d+)[^.]*\. draw (more|fewer)/)) ? +m[1] === h[0] : (m = q.match(/a tower (taller) than my/)))) { const more = /more|taller/.test(m[2] || m[1]); if (more ? /taller/.test(m[1]) ? !new RegExp(`${h[0] + 1} or more`).test(Aa) : !nums.includes(h[0] + 1) : !new RegExp(`to ${h[0] - 1}\\b`).test(Aa)) return null; return openP(h[0], more, more && nums.length === 3 ? 3 : 3); }

    /* all the numbers over n */
    if (n >= 3 && (m = q.match(/(?:longer|taller|greater|more) than (\d+)/)) && /\ball\b/.test(q)) { const v = +m[1], G = h.filter(x => x > v); if (!G.length || v > 20 || top > 30) return null; if (nums.length ? nums.slice().sort().join() !== G.slice().sort().join() : false) return null; const nm = nums.length ? null : (I.answer.match(/[a-z]+/gi) || []).filter(x => x !== 'and'), cm = /\d ?cm/.test(q) ? ' cm' : ''; if (nm && nm.length !== G.length) return null;
      const D = mk(h), D1 = line(D, v), w = nm ? and(nm) : and(G.map(x => x + cm)); return out('over', dn => W('More than ' + v) + E.a(w, dn), [{ say: `Make a tower for each one: ${h.map(Y).join(', ')}.`, D }, { say: `Draw a line at ${Y(v)}. Which towers go over it?`, D: D1 }, { say: `${and(G.map(x => A(x + cm)))} go over the line.${nm ? ` That is ${A(w)}.` : ''}` + fin(`${h.includes(v) ? `${v} is not more than ${v}: it is the same.` : 'Over the line means more.'}`, `${Bb(and(G))}: more than ${Bb(v)}.`), D: plan2(D1, x => { x.T.forEach((t, i) => { if (h[i] <= v) t.dim = true; }); }) }]); }

    /* the one with no cubes */
    if (n >= 3 && /flavor 0 children chose/.test(q) && h.filter(v => !v).length === 1 && I.exact) { const D = mk(h), i = h.indexOf(0), w = Aa.replace(/[^a-z ]/g, '').trim(); return out('zero', dn => W('0 children chose') + E.a(w, dn), [{ say: `Read each column: ${h.map(Y).join(', ')}.`, D }, { say: `The ${['1st', '2nd', '3rd', '4th', '5th'][i]} one has no cubes. No cubes is 0: ${A(w)}.` + fin('0 means none.', `No blocks means ${Bb(0)}.`), D: plan2(D, x => { x.T.forEach((t, j) => { if (j !== i) t.dim = true; }); }) }]); }

    /* one is less: 8 kg, 3 kg lighter, find the total */
    if (n === 2 && (m = q.match(/is (\d+) kg\. .* is (\d+) kg lighter\. find the total/)) && +m[1] === h[0] && h[0] - m[2] === h[1] && hit(sum)) { const D = mk([h[0]]), t2 = { T: [cl(D.T[0]), tower(K.C(h[1], 1), { b: String(h[1]) })], line: { j: h[1], i0: 1, i1: 0 } }, D3 = { T: [tower([...cl(D.T[0].cs), ...cl(t2.T[1].cs)], { b: String(sum) })] };
      return out('two', dn => W('Total mass') + is + E.a(sum + ' kg', dn), [{ say: `The first bag is ${Y(h[0] + ' kg')}: 1 cube for each kilogram.`, D }, { say: `The other is ${m[2]} kg lighter: ${h[0]} − ${m[2]} = ${A(h[1])}. It is ${A(h[1] + ' kg')}.`, D: t2 }, { say: `Total means all: ${h[0]} + ${h[1]} = ${A(sum)}. ${A(sum + ' kg')} in all.` + fin('Lighter means less, so take away first.', `Take away. Then ${Bb('add')}.`), D: D3 }]); }

    /* parts of a whole as cubes: 9 tenths and 3 tenths */
    { const F = [...q.replace(/(?:^|\?)(\d)(\d)−(\d)\2=/g, '$1/$2 $3/$2').matchAll(/(\d+)\/(\d+)/g)]; if (n === 2 && top > low && low > 0 && (F.length >= 2 ? +F[0][1] === h[0] && +F[1][1] === h[1] && F[0][2] === F[1][2] : false) && /how much more|difference/.test(q)) { const d = +F[0][2], N = { 2: 'halves', 3: 'thirds', 4: 'fourths', 5: 'fifths', 6: 'sixths', 7: 'sevenths', 8: 'eighths', 9: 'ninths', 10: 'tenths', 12: 'twelfths' }[d], r = h[0] - h[1]; if (!N || !Aa.includes(`${r}/${d}`)) return null;
      const D = mk(h, i => ({ b: `${h[i]} ${N}` })), D2 = plan2(line(D, low), x => { x.ring = { ids: x.T[0].cs.slice(low).map(c => c.id), c: 'g' }; x.more = { t: `${r} more`, c: 'g', up: true }; }); return out('frac', dn => E.g(`${h[0]}/${d}`) + E.op('-') + E.g(`${h[1]}/${d}`) + is + E.a(`${r}/${d}`, dn), [{ say: `Each cube is 1 of the ${N}. Make ${Y(`${h[0]} ${N}`)} and ${Y(`${h[1]} ${N}`)}.`, D }, { say: 'Look across from the top of the short tower.', D: line(D, low) }, { say: `The tall tower has ${r} more. ${h[0]}/${d} − ${h[1]}/${d} = ${A(`${r}/${d}`)}.` + fin(`The parts are the same size, so the ${d} stays.`, `${h[0]} − ${h[1]} = ${Bb(r)}. Still ${N}.`), D: D2 }]); } }

    /* 2 signs in 1 problem */
    if (n === 2 && I.exact && /write <, > or =/.test(q)) { const M2 = [...Aa.matchAll(/(\w+) ?([<>=]) ?(\d+)/g)], v = x => { const i = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'].indexOf(x); return i < 0 ? +x : i; }; if (M2.length === 2) { const L = M2.map(x => [v(x[1]), v(x[3]), x[2], x[1]]); if (!L.every(x => x[0] <= 20 && x[1] <= 20 && sig(x[0], x[1]) === x[2]) || !L.some(x => x[0] === h[0] && x[1] === h[1])) return null;
      const D = L.map(x => mk([x[0], x[1]])), s = x => `${x[3]} ${A(esc(x[2]))} ${x[1]}`; return out('signs', dn => L.map(x => `<span style="white-space:nowrap">${E.g(x[3])}${E.a(x[2], dn)}${E.g(x[1])}</span>`).join(W('&nbsp;')), [{ say: `Make ${/\d/.test(L[0][3]) ? '' : L[0][3] + ', '}${Y(L[0][0])} and ${Y(L[0][1])}. Look across the tops.`, D: line(D[0], Math.min(L[0][0], L[0][1])) }, { say: `${L[0][0]} is ${rel(L[0][0], L[0][1])} ${L[0][1]}: ${s(L[0])}.`, D: line(D[0], Math.min(L[0][0], L[0][1])) }, { say: `Now ${Y(L[1][0])} and ${Y(L[1][1])}.`, D: D[1] }, { say: `${L[1][0]} is ${rel(L[1][0], L[1][1])} ${L[1][1]}: ${s(L[1])}.` + fin('The taller tower is the greater number.', L.map(x => `${Bb(x[0])} is ${rel(x[0], x[1])} ${Bb(x[1])}`).join('. ') + '.'), D: line(D[1], Math.min(L[1][0], L[1][1])) }]); } }

    if (n === 2 && h[0] === h[1] && (m = q.match(/show (\d+) is equal to (\d+)/)) && +m[1] === h[0] && +m[2] === h[1]) return { again: { kind: 'cmp', h, Q: { kind: 'sign', pair: [0, 1] }, sign: true } };

    /* 5 and 5 is the same as 10 (notes) */
    if (n === 3 && h[0] === h[1] && h[2] === h[0] + h[1] && /notes?/.test(q) && (no || hit(h[2]))) { const D = mk(h, i => ({ b: 'QR ' + h[i] })), D1 = { T: [tower([...cl(D.T[0].cs), ...cl(D.T[1].cs)], { b: `${h[0]} + ${h[1]}` }), cl(D.T[2])], line: { j: h[2], i0: 0, i1: 1 } }; return out('notes', dn => E.g(h[0]) + E.op('+') + E.g(h[1]) + is + E.a(h[2], dn), [{ say: `1 cube is 1 riyal. Make ${Y('QR ' + h[0])}, ${Y('QR ' + h[1])} and ${Y('QR ' + h[2])}.`, D }, { say: `Put the two ${h[0]}s together: ${h[0]} + ${h[1]} = ${A(h[2])}.`, D: D1 }, { say: `The tops are level. 2 QR ${h[0]} notes are the same as 1 QR ${A(h[2])} note.${no ? ` Not more. ${A('False')}.` : ''}` + fin('Count the riyals, not the notes.', `${Bb(h[0])} and ${Bb(h[1])} is ${Bb(h[2])}.`), D: D1 }]); }

    /* equal groups or halves: 2 towers */
    if (n === 2 && low > 0 && /halves|equal groups|is half|same number|same or different/.test(q) && !/%/.test(q)) { const ok = h[0] === h[1], hf = /hal/.test(q), w = hf ? 'halves' : 'equal groups'; if (/draw|\bk?which\b.*\b[abc]\b/.test(q) && !ok) return null; if (no ? ok : !ok) return null; if (I.exact && nums.length && !nums.every(v => h.includes(v) || v === sum)) return null; if (/^\W*[abc]\)?\W*$/.test(Aa) && !ok) return null; const D = mk(h), lt = (Aa.match(/^\W*([abc])\b/) || [])[1], wd = lt ? lt.toUpperCase() : ok ? 'Yes' : 'No', same = /same or different/.test(q);
      return out('equal', dn => W(same ? 'Equal means' : hf ? 'Halves?' : 'Equal groups?') + E.a(same ? 'the same' : wd, dn), [{ say: `Count each group: ${Y(h[0])} and ${Y(h[1])}.`, D }, { say: 'Line up the bottoms. Look across the tops.', D: line(D, low) }, { say: (ok ? `The tops are level. ${h[0]} and ${h[1]} are ${same ? A('the same') : 'the same: ' + A(w)}.` : `The tops are not level. ${h[0]} and ${h[1]} are ${A('not equal')}.`) + (lt ? ` It is picture ${A(wd)}.` : same ? '' : ` ${A(wd)}.`) + fin(hf ? 'Halves are 2 equal groups.' : 'Equal means the same number in each.', ok ? `${Bb(h[0])} and ${Bb(h[1])}: the same.` : `${Bb(h[0])} and ${Bb(h[1])}: not the same.`), D: line(D, low) }]); }
    if (n >= 3 && /not equal to the others/.test(q) && (m = Aa.match(/^\W*([a-e])\b/))) { const i = 'abcde'.indexOf(m[1]), o = h.filter((_, j) => j !== i); if (new Set(o).size !== 1 || o[0] === h[i]) return null; const D = mk(h, j => ({ t: { t: 'ABCDE'[j], c: 'k' } })); return out('odd1', dn => W('Not equal:') + E.a(m[1].toUpperCase(), dn), [{ say: `Count each group: ${h.map(Y).join(', ')}.`, D }, { say: 'Look across the tops. Find the one that does not match.', D: line(D, low) }, { say: `Group ${A(m[1].toUpperCase())} has ${h[i]}. The others have ${o[0]}.` + fin('Equal groups have the same number.', `${Bb(h[i])} is not equal to ${Bb(o[0])}.`), D: plan2(line(D, low), x => { x.ring = { ids: x.T[i].cs.map(c => c.id), c: 'b' }; }) }]); }
    if (n === 3 && low === top && /(\d) dots on each plate\. make (\d) equal groups/.test(q)) return byK(h, `${n} equal groups of ${low}`);

    /* make a number in 2 parts */
    if (n === 2 && low > 0 && ((m = q.match(/build a tower of (\d)\. use 2 colors/)) || (m = q.match(/draw (\d) dots in the 2 hoops/))) && +m[1] === sum) { const v = sum, L = runs(1, v - 1), S = L.map(a => tower([...K.C(a, 0), ...K.C(v - a, 3)], { b: `${a} and ${v - a}` })); return out('parts', dn => L.map(a => E.a(`${a} and ${v - a}`, dn)).join(W('or')), [{ say: `We need ${Y(v)}. Start with 1 and add ${v - 1}.`, D: { T: [S[0]] } }, { say: `${L.map(a => A(`${a} and ${v - a}`)).join(', ')} all make ${v}.` + fin('The parts change. The whole stays the same.', `Any one makes ${Bb(v)}.`), D: { T: S } }]); }
    if (n === 3 && (m = q.match(/color (\d+) \w+, (\d+) \w+, (\d+) \w+/)) && +m[1] === h[0] && +m[2] === h[1] && +m[3] === h[2] && hit(sum) && sum <= 20) { const D = mk(h); return out('total', dn => h.map(v => E.g(v)).join(E.op('+')) + is + E.a(sum, dn), [{ say: `Make the 3 parts: ${h.map(Y).join(', ')}.`, D }, { say: `Put them together: ${h[0]} + ${h[1]} = ${h[0] + h[1]}. ${h[0] + h[1]} + ${h[2]} = ${A(sum)}.` + fin('3 parts make 1 whole.', `${h.map(v => Bb(v)).join(', ')} make ${Bb(sum)}.`), D: { T: [tower(cl(D.T.flatMap(t => t.cs)), { b: String(sum) })] } }]); }

    /* which has 4; the missing step of the stairs; shorter or taller of 3; ranks 1, 2, 3; both ways */
    if (n === 2 && (m = q.match(/find the shape with (\d+) cubes/)) && h.filter(v => v === +m[1]).length === 1) { const w = Aa.match(/the (\w+) (?:shape|line)/); return whichN(+m[1], w ? `the ${w[1]} shape` : null); }
    if (n === 2 && h[1] === h[0] + 1 && /which tower is missing/.test(q) && hit(h[1] + 1)) return shift(h[1], true);
    if (n === 5 && /missing rod in the stairs/.test(q) && nums.length && h.includes(nums[0])) { const v = nums[0], i = h.indexOf(v), D = mk(h), D0 = plan2(D, x => { x.T[i].cs = []; x.T[i].b = '?'; }); return out('stairs', dn => h.map(x => x === v ? E.a(x, dn) : E.g(x)).join(W(',')), [{ say: `Read the stairs: ${h.map(x => x === v ? '?' : x).join(', ')}.`, D: D0 }, { say: `Each step is 1 longer. After ${v - 1} comes ${A(v)}.` + fin(`${v} is 1 more than ${v - 1}.`, `${Bb(v - 1)}, then ${Bb(v)}.`), D: plan2(D, x => { x.ring = { ids: x.T[i].cs.map(c => c.id), c: 'b' }; }) }]); }
    if (n === 4 && /build a staircase/.test(q) && h.every((v, i) => !i || v === h[i - 1] + 1)) { const D = mk(h); return out('stairs', dn => h.map(x => E.a(x, dn)).join(W(',')), [{ say: `Start with ${Y(h[0])}.`, D: { T: [cl(D.T[0])] } }, { say: `Each new tower is 1 more: ${h.slice(1).map(x => A(x)).join(', ')}.` + fin('Every step goes up by 1 cube.', `${h.map(x => Bb(x)).join(', ')}.`), D }]); }
    if (n === 3 && (m = q.match(/circle the (shorter|taller|shortest|tallest|longer) tower/)) && new Set(h).size === 3 && !I.exact) return { again: { kind: 'cmp', h, Q: { kind: 'most', a: h.indexOf(/short/.test(m[1]) ? low : top), big: !/short/.test(m[1]), fam: 'height' } } };
    if (n === 3 && /order the towers from short to tall\. write 1, 2, 3/.test(q) && new Set(h).size === 3) { const r = h.map(v => h.filter(x => x < v).length + 1); return Aa.replace(/ /g, '').startsWith(r.join()) ? orderP(false, false, true) : null; }
    if (n === 3 && /greatest first\. then smallest|both ways/.test(q) && new Set(h).size === 3) { const u = h.slice().sort((a, b) => a - b), d = u.slice().reverse(), j = L => L.join(', '); if (!Aa.includes(j(u)) || !Aa.includes(j(d))) return null; const D = mk(h), at = L => plan2(D, x => { x.T = L.map(v => x.T[h.indexOf(v)]); }); return out('order', dn => d.map(x => E.a(x, dn)).join(W(',')), [{ say: `Make a tower for each number: ${h.map(Y).join(', ')}.`, D }, { say: `Greatest first: ${d.map(x => A(x)).join(', ')}.`, D: at(d) }, { say: `Smallest first: ${u.map(x => A(x)).join(', ')}. ${u[1]} is in the middle both times.${yes ? ` ${A('True')}.` : ''}` + fin('Turn the order around. The middle stays.', `${Bb(u[1])} stays in the middle.`), D: at(u) }]); }
    if (n === 3 && /from the least to the most/.test(q) && nums.length === 3 && nums.join() === h.slice().sort((a, b) => a - b).join()) { const nm = Aa.split(',').map(x => x.replace(/\(.*?\)/g, '').trim()), r = orderP(false, false), L = r.st[2]; L.say = L.say.replace(/last: /, `last: ${nm.map(x => A(x)).join(', ')}. That is `); r.st[0].say = `Count the cups. 1 cube for each cup: ${h.map(Y).join(', ')}.`; return r; }
    if (n === 2 && (m = q.match(/how many cups fill the (\w+ \w+)/)) && hit(h[1])) { const D = mk([h[1]]), D0 = plan2(D, x => { x.T[0].cs = x.T[0].cs.slice(0, 1); x.T[0].b = null; }); return out('count', dn => W('Cups in the ' + m[1]) + E.a(h[1], dn), [{ say: 'Pour 1 cup. Put down 1 cube.', D: D0 }, { say: `Count until it is full: ${Bb(runOn(1, h[1]))}. ${A(h[1] + ' cups')}.` + fin('1 cube for each cup.', `The ${m[1]} holds ${Bb(h[1])}.`), D: plan2(D, x => { labelUp(x.T, 1, h[1]); }) }]); }
    if (n === 2 && /shorter than rashid|taller than \w+'s and shorter/.test(q)) return null;
    if (n === 3 && (m = q.match(/tower is (\d+) cm\. .* tower is (\d+) cm\. .*taller than (\w+).* shorter than/)) && nums.length) { const a = Math.min(m[1], m[2]), b = Math.max(m[1], m[2]), L = runs(a + 1, b - 1); if (!L.every(v => nums.includes(v))) return null; const D = mk([a, b]), D1 = { T: [cl(D.T[0]), ...L.map(v => tower(K.C(v, 2), { b: String(v) })), cl(D.T[1])] }; return out('between', dn => E.g(a) + W('<') + E.a(or(L), dn) + W('<') + E.g(b), [{ say: `Make ${Y(a)} and ${Y(b)}. Saad's tower goes between them.`.replace("Saad's", (q.match(/\. (\w+)'s is taller/) || [0, 'the new'])[1].replace(/^./, c => c.toUpperCase()) + "'s"), D }, { say: `Taller than ${a} and shorter than ${b}: ${A(or(L) + ' cm')}. Any one is right.` + fin(`After ${a} and before ${b}.`, `Between ${Bb(a)} and ${Bb(b)}.`), D: D1 }]); }

    /* a part cannot be bigger than the whole */
    if (n === 2 && no && (m = q.match(/(\d+) is a part\. (\d+) is a part\. the whole is (\d+)/)) && +m[1] === h[0] && +m[2] === h[1] && +m[3] !== sum && hit(sum)) { const D = mk(h), D1 = { T: [tower(cl(D.T.flatMap(t => t.cs)), { b: String(sum) })] }; return out('claim', dn => E.g(h[0]) + E.op('+') + E.g(h[1]) + is + E.a(sum, dn), [{ say: `Make the 2 parts: ${Y(h[0])} and ${Y(h[1])}.`, D }, { say: `Put the parts together. The whole is ${A(sum)}, not ${m[3]}. ${A('No')}.` + fin('A part cannot be bigger than the whole.', `${Bb(h[0])} and ${Bb(h[1])} make ${Bb(sum)}.`), D: D1 }]); }

    /* tens */
    if (n === 1 && h[0] > 9 && h[0] < 20 && /^(\d+) counters: how many full tens/.test(q)) { const D = { T: tensOf(K, h[0], 0) }, t = Math.floor(h[0] / 10), D0 = { T: [tower(cl(D.T.flatMap(x => x.cs)), { b: String(h[0]) })] }; return out('tens', dn => E.g(h[0]) + is + E.a(t + ' ten', dn) + W(`and ${h[0] % 10}`), [{ say: `Make ${Y(h[0])}.`, D: D0 }, { say: `Make a tower of 10. ${h[0] % 10} are left. ${A(t)} full ten.` + fin('A full ten has 10 ones.', `${Bb(h[0])} is ${Bb(t)} ten and ${h[0] % 10}.`), D }]); }
    if (n === 1 && h[0] % 10 === 0 && (m = q.match(/(\d) tens is equal to (\d+)[.”]/)) && +m[1] * 10 === h[0] && no && +m[2] !== h[0]) { const D = { T: tensOf(K, h[0], 0) }, k = +m[1], R = runs(1, k).map(x => x * 10), D0 = { T: [cl(D.T[0])] }; return out('tens', dn => E.g(k + ' tens') + is + E.a(h[0], dn), [{ say: `1 ten is ${Y(10)} cubes.`, D: D0 }, { say: `Make ${k} tens. Count by 10s: ${Bb(R.join(', '))}.`, D: plan2(D, x => { x.T.forEach((t, i) => { t.t = null; t.b = String(R[i]); }); }) }, { say: `${k} tens is ${A(h[0])}, not ${m[2]}. ${A('No')}.` + fin(`${m[2]} is only ${m[2]} ones.`, `${k} tens is ${Bb(h[0])}.`), D: plan2(D, x => { x.T.forEach((t, i) => { t.t = null; t.b = String(R[i]); }); }) }]); }
    if (n === 1 && h[0] === 10 && yes && /1 ten is equal to 10 ones/.test(q)) return out('count', dn => W('1 ten') + is + E.a('10 ones', dn), countPlan(10, false));
    if (n >= 2 && (m = q.match(/(\d+) is greater than (\d+), because/)) && no && h.includes(+m[1]) && h.includes(+m[2]) && +m[1] < +m[2] && +m[2] === 20) { const a = +m[1], D = { T: [...tensOf(K, a, 0), ...tensOf(K, 20, 3)] }; return out('claim', dn => E.g(20) + E.a('>', dn) + E.g(a), [{ say: `${Y(a)} is 1 ten and ${a - 10} ones.`, D: { T: cl(D.T.slice(0, 2)) } }, { say: `${Y(20)} is 2 full tens. 1 cube is missing from the ${a}.`, D }, { say: `So 20 is greater than ${a}: 20 ${A('&gt;')} ${a}. ${A('No')}.` + fin('Look at the tens first.', `2 tens is more than ${Bb('1 ten')}.`), D }]); }

    /* the even number of 2; spots the same on the other side; 50% of 20 and 50% of 40; take cubes off a scale */
    if ((m = q.match(/circle the even number\. (\d)(\d\d)\b/)) && +m[2] === sum && sum % 2 === 0 && +m[1] % 2 === 1) return { again: { kind: 'odd', N: sum } };
    if (/same spots on the other wing/.test(q) && (m = Aa.match(/double (\d+) is (\d+)/)) && +m[2] === sum && +m[1] * 2 === sum) return dbl(+m[1]);
    if (n === 2 && no && /50% of 20 is 10\. 50% of 40 is 20/.test(Aa) && h.includes(10) && h.includes(20)) { const D = mk([10, 20]); return out('claim', dn => W('The same number?') + E.a('No', dn), [{ say: `50% is half. Half of 20 is ${Y(10)}. Half of 40 is ${Y(20)}.`, D }, { say: `Look across. 20 is more than 10, so not the same number: ${A('False')}.` + fin('The same percent of a bigger group is more.', `Half of ${Bb('more')} is more.`), D: line(D, 10) }]); }
    if (n === 2 && (m = q.match(/balances (\d+) cubes\. \w+ takes away (\d+) cubes?\. which side goes down/)) && +m[1] === h[0] && h[0] - m[2] === h[1]) { const nm = (Aa.match(/the (\w+)/) || [])[1]; if (!nm || nm === 'cubes') return null; const D = mk([h[0], h[0]], i => ({ b: [`${nm} ${h[0]}`, `cubes ${h[0]}`][i] })), D1 = plan2(D, x => { x.T[1].cs.slice(h[1]).forEach(c => { c.s = 'off'; }); x.T[1].b = `cubes ${h[1]}`; }), D2 = plan2(line(D, h[1]), x => { x.T[1].cs = x.T[1].cs.slice(0, h[1]); x.T[1].b = `cubes ${h[1]}`; }); return out('scale', dn => W('Goes down:') + E.a('the ' + nm, dn), [{ say: `The ${nm} is as heavy as ${Y(cu(h[0]))}.`, D }, { say: `Take ${m[2]} cubes away: ${h[0]} − ${m[2]} = ${h[1]}.`, D: D2 }, { say: `Now the ${nm} is heavier than ${cu(h[1])}. ${A('The ' + nm)} goes down.` + fin('The heavier side goes down.', `${Bb(h[0])} is more than ${Bb(h[1])}.`), D: D2 }]); }
    if (n === 2 && /is a track|how many squares are on/.test(q)) return null;
    /* same capacity: draw the same number */
    if (n === 1 && /b holds the same as a/.test(q) && hit(h[0])) { const D = mk([h[0]], () => ({ b: `A ${h[0]}` })), D1 = { T: [cl(D.T[0]), tower(K.C(h[0], 1), { b: `B ${h[0]}` })], line: { j: h[0], i0: 0, i1: 1 } }; return out('same', dn => W('B holds') + E.a(h[0], dn), [{ say: `Count the cups for A: ${Y(h[0])}.`, D }, { say: `B holds the same. Make B level with A: ${A(h[0])} cups.` + fin('The same means the same number.', `A is ${Bb(h[0])}, B is ${Bb(h[0])}.`), D: D1 }]); }
    if (n === 2 && I.exact && /tall one always holds more/.test(q) && no && h[1] > h[0] && hit(h[1])) { const D = mk(h, i => ({ b: 'AB'[i] + ' ' + h[i] })); return out('claim', dn => W('B holds') + E.a(h[1], dn) + W(`, A holds ${h[0]}`), [{ say: `1 cube for each cup. A, the tall one, holds ${Y(h[0])}. B holds ${Y(h[1])}.`, D }, { say: `The short one holds more: ${A(h[1])} is more than ${h[0]}. ${A('False')}.` + fin('Count the cups. Do not look at the height.', `Tall does not mean ${Bb('more')}.`), D: line(D, low) }]); }
    if (n === 2 && /compare the socks/.test(q) && top > low) return whichQ(true, 'count');
    if (n === 2 && /circle the short bottle/.test(q)) return whichQ(false, 'height');
    if (n === 1 && h[0] > 1 && /how many squares are on the track/.test(q) && hn.includes(h[0])) return out('count', dn => W('How many?') + E.a(h[0], dn), countPlan(h[0], false));
    if (n === 2 && /length of a and b/.test(q) && hn.includes(h[0]) && hn.includes(h[1])) { const D = mk(h, i => ({ b: 'AB'[i] + ' ' + h[i] })), D0 = plan2(D, x => { x.T.forEach((t, i) => { t.b = 'AB'[i]; }); }), D1 = plan2(D0, x => { labelUp([x.T[0]], 1, h[0]); x.T[0].b = `A ${h[0]}`; }); return out('count', dn => W('A') + E.a(h[0], dn) + W('B') + E.a(h[1], dn), [{ say: `Count the cubes in A: ${Bb(runOn(1, h[0]))}. A is ${A(h[0])} cubes long.`, D: D1 }, { say: `Now count B: ${Bb(runOn(1, h[1]))}. B is ${A(h[1])} cubes long.` + fin('Start at the first cube. Count every one.', `A is ${Bb(h[0])}. B is ${Bb(h[1])}.`), D: plan2(D1, x => { labelUp([x.T[1]], 1, h[1]); x.T[1].b = `B ${h[1]}`; }) }]); }
    if (n === 2 && (m = q.match(/(\d+) \+ (\d+) = 20\.?[”"]/)) && no && +m[1] === h[0] && h[0] + h[1] === 20 && hit(h[1])) { const D = { T: tensOf(K, 20, 0) }; return again20(+m[1], +m[2]); }
    function again20(a, b) { const d = 20 - a, r = moreProb(Object.assign({}, P, { text: `${a} and ___ make 20`, answer: String(d), ans: [d] }), twOf([a])); if (!r || !r.st) return null; const L = r.st[2]; L.say = L.say.replace(/<(div|p|span) class="dm-why/, ` It is not ${b}. ${A('False')}.$&`); r.eq = dn => E.g(a) + E.op('+') + E.a(d, dn) + is + E.g(20); return r; }
    return null;
  }
  /* the answer word of a "Circle True or False" / "Is Ali right?" problem ends the last step when the plan did not say it */
  function verdict(P, st) {
    const SM = window.AwsajSM; if (!SM || !st) return st; const I = SM.info(P); if (!I.exact) return st; const L = st[st.length - 1], q = I.low, m = /^\W*(True|False|Yes|No)\b/.exec(I.answer); if (!m) {
      { const c = /^\W*([ABC])\W*$/.exec(I.answer), hN = st[0].D.T.map(t => t.cs.length), v = +((L.say.match(/So <[^>]*>(\d+)<\/[a-z]+> is/) || L.say.match(/(\d+)<\/[a-z]+> cubes\./) || [])[1]); if (c && /container|greater capacity/.test(q) && hN.length < 4 && hN.filter(x => x === v).length === 1 && hN[c[1].charCodeAt(0) - 65] === v) { const i = L.say.search(/<(?:div|p|span) class="dm-why/); if (i > 0) L.say = L.say.slice(0, i) + ` Circle ${A(c[1])}.` + L.say.slice(i); return st; } }
      /* "The can balances 4 cubes": 4 is the can. pearcrayon with 4 cubes A, 1 cube B: A is the pear */
      const w = (SM.lower(I.answer).match(/^\W*(?:the )?([a-z]{3,})/) || [])[1], n = (L.say.match(/So <[^>]*>(\d+)<\/[a-z]+> is/) || [])[1]; if (!w || !n) return st; const bal = [...q.matchAll(/the (\w+) balances (\d+) cubes?/g)].find(x => x[2] === n && x[1] === w), ab = q.match(/(\d+) cubes?a ?(\d+) cubes?b ([a-z]+)/), i = ab ? (ab[1] === n ? 0 : ab[2] === n ? 1 : -1) : -1;
      if (bal || (ab && ab[1] !== ab[2] && (i === 0 ? ab[3].startsWith(w) : i === 1 && ab[3].endsWith(w)))) L.say = L.say.replace(/(So <[^>]*>\d+<\/[a-z]+>) is/, `$1, the ${A(w)}, is`); return st; }
    if (new RegExp(`\\b${m[1]}\\b`, 'i').test(L.say.split(/<div|<p/)[0].replace(/<[^>]*>/g, ''))) return st;
    const i = L.say.search(/<(?:div|p|span) class="dm-why/), c = `${/true|false/i.test(m[1]) ? ' Circle' : ''} ${A(m[1])}.`; L.say = i < 0 ? L.say + c : L.say.slice(0, i) + c + L.say.slice(i); return st;
  }
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    try { ctx._P = P; } catch (e) { /* the problem as read (tests) */ }
    if (!Array.isArray(S0.tw) || !S0.tw.length) return null;
    let Q = null, M = null; const SMi = window.AwsajSM && window.AwsajSM.info(P), more = f => { try { return f(P, S0); } catch (e) { return null; } };
    // a missing number ("2 + __ = 5") or a number in ones and in tens: the plan that ends on that number
    if (/missing number|\bones tens\b/i.test(P.text || '') && S0.tw.length <= 5) { const z = more(extraProb); if (z && z.st && z.st.length >= 2 && z.st.length <= 6) return { eq: z.eq, steps: frameSteps(z.st) }; }
    M = more(runProb); if (M === 'no') { M = more(moreProb3); if (!M || M.again) return null; }
    if (SMi && !M) { const q = SMi.low; if (/tall one always holds more/.test(q)) { M = more(moreProb3); if (!M || M.again) return null; } const hv = window.AwsajSM.lower((SMi.how || []).join(' ')), cp = S0.tw.map(t => t.length); /* which holds more, with no cups counted: a tower of cubes says nothing about it */ if (/\b(?:holds?|hold) (?:more|the most)|capacity/.test(q) && !M && !/cups?\b|marbles|cubes/.test(q + hv) && !/count a: \d/.test(hv)) return null; const ca = hv.match(/count a: (\d+)\. count b: (\d+)/); if (ca && !(cp[0] === +ca[1] && cp[1] === +ca[2])) return null; if (/how many tens\? what number/.test(q) && window.AwsajTK.numsIn(hv).slice(-1)[0] !== cp.reduce((a, b) => a + b, 0)) return null; if (/length of a and b/.test(q) && cp.length < 2) return null; }
    if (!M) { Q = readProb(/the word is longer/i.test(P.text || '') ? Object.assign({}, P, { text: P.text.replace(/the word is longer/i, '') }) : P, S0); if (Q && Q.kind === 'count' && SMi && (/length of a and b/.test(SMi.low) || (!SMi.exact && !window.AwsajSM.agrees(SMi, Q.N)))) return null; }
    if (!Q && !M) { M = more(moreProb) || more(moreProb2) || more(moreProb3); if (M && M.again) { Q = M.again; M = null; } }
    // no plan yet: the second set of kinds (order, equal groups, halves, times as many, the mean ...)
    if (!Q && !M) {
      const plain = Object.assign({}, P, { text: String(P.text || '').replace(/MMake it.*?KKnow it/, ' ').replace(/ ?\bcm(?=\b|[A-Z])|cm³|centimet\w*/g, ' ') });
      if (/\balways holds?\b/i.test(P.text || '')) return null;      // "The tall one always holds more": a rule to test, not a count
      Q = (/\bcm|cm³/.test(P.text || '') ? readProb(plain, S0) : null) || extraProb(P, S0); if (!Q) return null;
      if (Q.st) return Q.st.length >= 2 && Q.st.length <= 6 ? { eq: Q.eq, steps: frameSteps(Q.st) } : null;
    }
    const E = TK.EQ, W = x => `<span class="eq-w">${x}</span>`, eqOp = '<span class="eq-op">=</span>';
    let st = null, eq = null;
    if (M) { st = M.st; eq = M.eq; const Z = st[st.length - 1].D; /* the last step has more words: a bigger picture without the note they repeat */ if (Z.note && /=/.test(Z.note.t)) Z.note = null; if (M.kind === 'fill') Z.T.forEach(t => t.cs.forEach(c => { if (c.lc !== 'b') c.l = ''; })); }
    else if (Q.kind === 'cmp') {
      st = cmpPlan(Q.h, Q.Q); const q = Q.Q, h = Q.h, F = FAM[q.fam || 'count'];
      if (q.kind === 'diff' || q.kind === 'tf') { const [a, b, r] = Q.eq; eq = done => `${E.g(a)}${E.op('-')}${E.g(b)}${eqOp}${E.a(r, done)}`; }
      else if (q.kind === 'which') { const a = q.big ? q.pair[0] : q.pair[1], o = q.big ? q.pair[1] : q.pair[0]; eq = done => `${E.a(h[a], done)}${W(`is ${q.big ? F.big : F.small} than`)}${E.g(h[o])}`; }
      else if (q.kind === 'word') { const si = q.subj, oi = 1 - si, d = h[si] - h[oi]; eq = done => `${E.g(h[si])}${W('is')}${E.a(d ? (d > 0 ? F.big : F.small) : 'the same as', done)}${d ? W('than') : ''}${E.g(h[oi])}`; }
      else if (q.kind === 'eqq') eq = done => `${E.g(h[0])}${W('and')}${E.g(h[1])}${W(q.dbl ? 'a double?' : 'equal?')}${E.a(h[0] === h[1] ? 'Yes' : 'No', done)}`;
      else if (q.kind === 'sign') eq = done => `${E.g(h[0])}${E.a(h[0] > h[1] ? '>' : h[0] < h[1] ? '<' : '=', done)}${E.g(h[1])}`;
      else if (q.kind === 'most') eq = done => `${h.map(v => E.g(v)).join(W(','))}${W(`${q.big ? F.most : F.least}:`)}${E.a(h[q.a], done)}`;
    } else if (Q.kind === 'shift') {
      st = shiftPlan(Q.N, Q.k, Q.more);
      eq = done => `${W(`${Q.k} ${Q.more ? 'more' : 'less'} than`)}${E.g(Q.N)}${eqOp}${E.a(Q.R, done)}`;
    } else if (Q.kind === 'odd') {
      st = oddPlan(Q.N, S0.tw.map(x => x.length));
      eq = done => `${W('Is')}${E.g(Q.N)}${W('odd or even?')}${E.a(Q.N % 2 ? 'odd' : 'even', done)}`;
    } else if (Q.kind === 'add') {
      st = addPlan(Q.a, Q.b, Q.words);
      eq = Q.dbl ? done => `${W('Double')}${E.g(Q.a)}${eqOp}${E.a(Q.R, done)}` : Q.words ? done => `${E.g(Q.a)}${W('and')}${E.g(Q.b)}${W('more')}${eqOp}${E.a(Q.R, done)}` : done => `${E.g(Q.a)}${E.op('+')}${E.g(Q.b)}${eqOp}${E.a(Q.R, done)}`;
    } else if (Q.kind === 'take') {
      st = takePlan(Q.a, Q.b);
      eq = done => `${E.g(Q.a)}${E.op('-')}${E.g(Q.b)}${eqOp}${E.a(Q.R, done)}`;
    } else if (Q.kind === 'count') {
      st = countPlan(Q.N, false); const N = Q.N, r = N % 10;
      eq = N > 10 && r ? done => `${E.g(N - r)}${W('and')}${E.g(r)}${W('more')}${eqOp}${E.a(N, done)}` : done => `${W('How many cubes?')}${E.a(N, done)}`;
    }
    if (!st || st.length < 2 || st.length > 6) return null;
    if (st.some(x => /NaN|undefined|null/.test(x.say))) return null;
    verdict(P, st);
    return { kind: M ? M.kind : Q.kind, eq, steps: frameSteps(st) };
  }
  // Try it: a picture made from the plan's last picture (a tap in Show me goes on from it)
  const fromDm = (s, D) => { let id = 0; s.tw = D.T.map(t => t.cs.filter(c => c.s !== 'off').map(c => ({ id: id++, b: c.s === 'left' ? 3 : c.b }))).filter((t, i, a) => t.length || a.length === 1); if (!s.tw.length) s.tw = [[]]; s.nid = id; s.col = {}; };

  const def = {
    key: 'cube', aliases: ['cubes'], title: 'Cubes', icon: '🧊', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-cube', fluid: 'both',
    titleFor: k => k === 'cubes' ? 'Cube towers' : 'Cubes',
    winW: (ctx, AW) => Math.min(AW * 0.55, Math.max(640, geo(ctx.s).W * 0.85 + 60)),
    init(cfg) {
      const raw = W2.list(cfg.towers), ans = num(cfg.answer, NaN), hide = new Set((Array.isArray(cfg.hide) ? cfg.hide : []).map(Number));
      let tw = raw.map((x, i) => { if (isQ(x)) { hide.add(i); return Number.isFinite(ans) ? clamp(Math.round(ans), 0, MAXH) : 0; } return clamp(int(x, 0), 0, MAXH); });
      if (!tw.length) { const n = int(cfg.n != null ? cfg.n : cfg.count, 0); tw = [n > 0 ? clamp(n, 1, MAXH) : 1]; }
      tw = tw.slice(0, 10); let id = 0;
      const s = { tw: tw.map((h, i) => Array.from({ length: h }, () => ({ id: id++, b: i % TCOL.length }))), nid: id };
      // Try it (mockup E): every tower's count is "?" until tapped (the class counts the cubes); hq: the towers whose count is
      // the problem's answer (def.shows leaves them out until shown)
      s.rev = Object.fromEntries(Array.from({ length: 10 }, (x, i) => ['t' + i, false]));
      s.hq = [...hide];
      return s;
    },
    demo,
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.tw) || !s.tw.length) s.tw = [[]]; if (!Array.isArray(s.hq)) s.hq = []; s.nid = Math.max(s.nid || 0, ...s.tw.flat().map(c => c.id + 1), 0); },
    // the rebuild (mockup E): no Difference / Total readings under the picture (the set-ups never ask for them; a compare
    // problem's difference is its Show me); each tower's count is its "?" under the tower
    read: () => [],
    // what the model shows (tools_touch_test): a tower's cubes show its count (the class can count them), so every tower but
    // one whose count is the problem's answer (hq) until that count is shown
    shows(ctx) {
      const s = ctx.s, hq = new Set(s.hq || []), out = [];
      s.tw.forEach((t, i) => { if (!hq.has(i) || ctx.shown(tk(s, i))) out.push(String(t.length)); });
      return out;
    },
    // a tower whose count is the problem's answer (not a number it gives) shows "?" over it
    hideAnswer(cfg, A) {
      const tw = W2.list(cfg.towers); if (tw.length < 2) return cfg;
      const h = tw.map((x, i) => !isQ(x) && A.hit(int(x, -1)) ? i : -1).filter(i => i >= 0);
      if (h.length) cfg.hide = h;
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one tower a step (one tower: a few cubes a step), lit, with its count and the running total;
    // 2 towers end with the difference (the taller tower's extra cubes lit)
    steps(ctx) {
      const s = ctx.s, h = s.tw.map(t => t.length), T = h.length, out = [], cu = cs => cs.map(c => `[data-cube="${c.id}"] .cu-c`), pl = n => n === 1 ? 'cube' : 'cubes';
      if (T === 1) {
        const t = s.tw[0], per = Math.max(1, Math.ceil(t.length / 8));
        if (!t.length) return [{ say: 'There are no cubes.', hi: '[data-tower="0"] rect', run: S => { S.rev.n = true; } }];
        for (let j = 0; j < t.length; j += per) { const grp = t.slice(j, j + per), to = j + grp.length; out.push({ say: grp.length === 1 ? `${to}.` : `${grp.length} more. ${j} + ${grp.length} = ${to}.`, hi: cu(grp), run: null }); }
        out.push({ say: `There are ${t.length} ${pl(t.length)}.`, hi: '[data-tower="0"] rect', run: S => { S.rev.n = true; } });
        return out;
      }
      let tot = 0;
      s.tw.forEach((t, i) => { const was = tot; tot += t.length; out.push({ say: i ? `Tower ${i + 1}: ${t.length}. ${was} + ${t.length} = ${tot}${i === T - 1 ? ' in all' : ''}.` : `Tower 1: ${t.length} ${pl(t.length)}.`, hi: cu(t).concat(`[data-tower="${i}"] rect`), run: S => { S.rev['t' + i] = true; if (i === T - 1) S.rev.n = true; } }); });
      if (T === 2) {
        const [a, b] = h, big = a >= b ? 0 : 1, d = Math.abs(a - b);
        out.push({ say: d ? `${Math.max(a, b)} − ${Math.min(a, b)} = ${d}. Tower ${big + 1} has ${d} more.` : 'The towers are the same height. The difference is 0.', hi: d ? cu(s.tw[big].slice(Math.min(a, b))) : ['[data-tower="0"] rect', '[data-tower="1"] rect'], run: S => { S.rev.d = true; } });
      }
      return out;
    },
    // the picked tower (ctx.sel.tower), or the only tower
    pick(ctx) { const s = ctx.s, i = ctx.sel && ctx.sel.tower; return i != null && i < s.tw.length ? i : s.tw.length === 1 ? 0 : -1; },
    controls(ctx) {
      const s = ctx.s, T = s.tw.length, i = this.pick(ctx), keep = () => { ctx.sel = Object.assign({}, ctx.sel, { tower: i }); };
      const id = ctx.sel && ctx.sel.ids && ctx.sel.ids[0], f = id != null ? this.find(s, id) : null;
      return [
        { t: 'step', k: 'T', label: 'Towers', val: T, min: 1, max: 10, opt: true, inc: () => this.addTower(ctx), dec: () => this.dropTower(ctx) },
        i >= 0 ? { t: 'step', k: 'h', label: T === 1 ? 'Cubes' : `Tower ${i + 1}`, val: s.tw[i].length, html: ctx.shown(tk(s, i)) ? String(s.tw[i].length) : '?', min: 0, max: MAXH,
          inc: () => { keep(); return this.addTop(ctx, i); }, dec: () => { keep(); if (!s.tw[i].length) return false; delete s.col[s.tw[i].pop().id]; ctx.sel = { tower: i }; } } : null,
        f ? { t: 'btn', k: 'brk', label: 'Break the tower here', html: 'Break here', ic: 'brk', dis: f[1] === 0, why: 'This is the bottom cube: pick a cube higher up',
          run: () => { if (this.moveUp(ctx, id, s.tw.length) === false) return false; s.rev['t' + (s.tw.length - 1)] = true; if (s.tw.length === 2) s.rev.t0 = s.rev.t0 !== false; ctx.sel = { tower: s.tw.length - 1 }; } } : null,
        { t: 'btn', k: 'join', label: 'Join every tower into 1', ic: 'join', opt: true, dis: T < 2, why: 'There is only 1 tower', run: () => { const all = s.tw.flat(); if (all.length > MAXH) { ctx.toast(`Up to ${MAXH} cubes in a tower`); return false; } s.tw = [all]; ctx.sel = null; } },
        { t: 'btn', k: 'tidy', label: 'Take the empty towers away', ic: 'trash', opt: true, dis: T < 2 || !s.tw.some(t => !t.length), why: 'No tower is empty', run: () => { s.tw = s.tw.filter(t => t.length); if (!s.tw.length) s.tw = [[]]; ctx.sel = null; } },
      ];
    },
    setH(s, i, v) { const t = s.tw[i]; while (t.length < v) t.push({ id: s.nid++, b: t.length ? t[t.length - 1].b : i % TCOL.length }); while (t.length > v) delete s.col[t.pop().id]; },
    addTower(ctx) { const s = ctx.s; if (s.tw.length >= 10) { ctx.toast('Up to 10 towers'); return false; } s.tw.push([{ id: s.nid++, b: s.tw.length % TCOL.length }]); s.rev['t' + (s.tw.length - 1)] = true; if (s.tw.length === 2) s.rev.t0 = s.rev.t0 !== false; ctx.sel = { tower: s.tw.length - 1 }; },
    dropTower(ctx) { const s = ctx.s; if (s.tw.length < 2) { ctx.toast('Keep at least 1 tower'); return false; } s.tw.pop().forEach(c => delete s.col[c.id]); ctx.sel = null; },
    summary: ctx => { const s = ctx.s; return { towers: s.tw.map(t => t.length), total: cnt(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    colOf: (s, c) => s.col[c.id] || TCOL[c.b % TCOL.length],
    draw(ctx) {
      const { s, v } = ctx;
      // a tap in Show me leaves the steps keeping what shows: Try it goes on from the plan's picture
      if (s.dm && !(ctx.stp && ctx.stp.demo)) { fromDm(s, s.dm); delete s.dm; }
      // Show me: the plan's own picture, shaped to fill the room; the same picture is not drawn again (a glide in flight keeps
      // going), a new shape (the room changed under a glide) starts the glide again on the new picture
      if (s.dm) {
        const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, H = clamp(Math.round(DW * (rm.w > 40 && rm.h > 40 ? rm.h / rm.w : 0.6)), 420, 1300);
        ctx._dmH = H; const out = renderDemo(s.dm, H);
        if (ctx._dmSvg !== out.svg || !ctx.svg()) {
          v.box.innerHTML = out.svg; ctx._dmSvg = out.svg;
        }
        size(ctx, out.W, out.H); return;
      }
      ctx._dmSvg = null;
      fitRoom(ctx);
      const G = geo(s), sel = new Set(ctx.sel && ctx.sel.ids || []), ts = ctx.sel && ctx.sel.tower;
      let g = `<rect class="w2-mat" data-mat="1" x="4" y="4" width="${G.W - 8}" height="${G.H - 8}" rx="18"/>`;
      s.tw.forEach((t, i) => {
        const x = G.tx(i);
        g += `<line class="cu-base" x1="${x - 10}" x2="${x + Q + 10}" y1="${G.base + 3}" y2="${G.base + 3}"/>`;
        t.forEach((c, j) => {
          const [cx, cy] = G.at(i, j);
          g += `<g class="cu-it${sel.has(c.id) ? ' sel' : ''}" data-cube="${c.id}"><rect class="w2-hit" x="${cx - 6}" y="${cy - 1}" width="${Q + 12}" height="${Q + 2}" rx="8"/>` +
            `<rect class="cu-c" x="${cx}" y="${cy}" width="${Q}" height="${Q}" rx="5" style="fill:${this.colOf(s, c)}"/><rect class="cu-top" x="${cx + 5}" y="${cy + 5}" width="${Q - 10}" height="9" rx="3"/><rect class="cu-side" x="${cx + Q - 11}" y="${cy + 5}" width="6" height="${Q - 10}" rx="3"/></g>`;
        });
        const n = t.length, lab = ctx.shown(tk(s, i));
        g += `<g data-tower="${i}" class="w2-q${lab ? ' on' : ''}"><rect x="${x - 6}" y="${G.base + 10}" width="${Q + 12}" height="46" rx="12"${ts === i ? ' style="stroke:var(--accent);stroke-width:5"' : ''}/>` +
          `<text x="${x + Q / 2}" y="${G.base + 34}" font-size="28" text-anchor="middle" dominant-baseline="middle" font-weight="700" class="${lab ? 'w2-ink' : 'hs-q'}">${lab ? n : '?'}</text></g>`;
      });
      // Try it (mockup E): a dashed place over each tower (tap: +1 cube); the place for a new tower shows only while a cube is
      // dragged there; two short hints on the right
      s.tw.forEach((t, i) => { if (t.length < MAXH) { const [ax, ay] = G.at(i, t.length); g += `<rect class="cu-add" data-add="${i}" x="${ax + 2}" y="${ay + 4}" width="${Q - 4}" height="${Q - 6}" rx="8"><title>Tap: 1 more cube</title></rect>`; } });
      const nx = G.tx(G.T), hy = G.base - Math.max(1, ...s.tw.map(t => t.length)) * Q;
      g += `<rect class="cu-slot cu-nw" data-new="1" x="${nx}" y="${G.base - Q * 3}" width="${Q}" height="${Q * 3}" rx="8"/>`;
      if (cnt(s) && G.T <= 6) {
        // right-aligned in the free column right of the last tower (a narrow tab keeps them in the picture)
        const hx = G.W - 12, fs = 20, y2 = Math.min(G.base - Q * 0.6, hy + Q * 2.6), T0 = (x, y, t) => `<text class="cu-hint" x="${x}" y="${y}" font-size="${fs}" text-anchor="end">${t}</text>`;
        g += T0(hx, hy + 4, 'tap ⬚:') + T0(hx, hy + 4 + fs * 1.2, '+1 cube') + T0(hx, y2, 'drag off:') + T0(hx, y2 + fs * 1.2, 'take away');
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${cnt(s)} cubes in ${s.tw.length} towers">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    find(s, id) { for (let i = 0; i < s.tw.length; i++) { const j = s.tw[i].findIndex(c => c.id === id); if (j >= 0) return [i, j]; } return null; },
    moveUp(ctx, id, to) {      // the cube and every cube above it go on top of tower `to` (to === towers: a new tower)
      const s = ctx.s, f = this.find(s, id); if (!f) return false; const [i, j] = f; if (i === to) return false;
      const stack = s.tw[i].splice(j);
      if (to >= s.tw.length) { if (s.tw.length >= 10) { s.tw[i].push(...stack); ctx.toast('Up to 10 towers'); return false; } s.tw.push(stack); }
      else { if (s.tw[to].length + stack.length > MAXH) { s.tw[i].push(...stack); ctx.toast(`Up to ${MAXH} cubes in a tower`); return false; } s.tw[to].push(...stack); }
    },
    take(ctx, ids) { const s = ctx.s; s.tw = s.tw.map(t => t.filter(c => !ids.includes(c.id))); ids.forEach(i => delete s.col[i]); },
    addTop(ctx, i) { const s = ctx.s; if (s.tw[i].length >= MAXH) { ctx.toast(`Up to ${MAXH} cubes in a tower`); return false; } s.tw[i].push({ id: s.nid++, b: s.tw[i].length ? s.tw[i][s.tw[i].length - 1].b : i % TCOL.length }); },
    parts: '[data-cube], [data-tower]',
    partLabel: (ctx, el) => el.dataset.cube ? 'A cube' : 'Tower ' + (+el.dataset.tower + 1),
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-cube]'); return c ? 'c' + c.dataset.cube : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!def.find(ctx.s, i)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    // a tap acts at once (no pop-up): a cube is picked (its tower's − / + and Break here), a count shows or hides, the dashed
    // place makes a new tower
    tap(ctx, el) {
      if (ctx.s.dm) return;          // the Show me picture is the plan's: Next / Back move it
      TK.closePops(); const s = ctx.s;
      const c = el.closest && el.closest('[data-cube]'), t = el.closest && el.closest('[data-tower]'), nw = el.closest && el.closest('[data-new]'), ad = el.closest && el.closest('[data-add]');
      if (ad) { const i = +ad.dataset.add; ctx.sel = null; return ctx.act(() => this.addTop(ctx, i)); }
      if (c) {
        const id = +c.dataset.cube, f = this.find(s, id); if (!f) return;
        ctx.sel = ctx.sel && ctx.sel.ids && ctx.sel.ids[0] === id ? null : { ids: [id], tower: f[0] }; return ctx.draw();
      }
      if (t) { const i = +t.dataset.tower, k = tk(s, i), on = ctx.shown(k); ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); return; }
      if (nw) return ctx.act(() => this.addTower(ctx));
      if (ctx.sel) { ctx.sel = null; ctx.draw(); }
    },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => { if (ctx.s.dm) return null; const c = el.closest && el.closest('[data-cube]'); return c ? { id: +c.dataset.cube } : null; },
        noRing: () => !!ctx.s.dm,
        lift: (ref, on) => { const s = ctx.s, f = this.find(s, ref.id); if (!f) return; s.tw[f[0]].slice(f[1]).forEach(c => { const el = v.box.querySelector(`[data-cube="${c.id}"]`); if (el) el.classList.toggle('sel', on); }); },
        over: (ref, p) => { const s = ctx.s, f = this.find(s, ref.id), w = where(ctx, p), n = s.tw[f[0]].length - f[1];
          v.box.querySelector('.cu-slot').classList.toggle('hi', w === s.tw.length);
          return w === -2 ? { text: n > 1 ? `Take ${n} cubes away` : 'Take it away' } : w === f[0] ? null : w === s.tw.length ? { text: 'Make a new tower', go: true } : { text: `Put ${W2.plural(n, 'cube')} on tower ${w + 1}`, go: true }; },
        drop: (ref, p) => { const s = ctx.s, f = this.find(s, ref.id), w = where(ctx, p); if (!f || w === f[0]) return ctx.draw();
          ctx.sel = null;
          if (w === -2) return ctx.act(() => this.take(ctx, s.tw[f[0]].slice(f[1]).map(c => c.id)));
          const nw = w === s.tw.length; ctx.act(() => { if (this.moveUp(ctx, ref.id, w) === false) return false; if (nw) s.rev['t' + w] = true; }); },
        // a ring round cubes joins them into 1 tower at once (where the first of them is)
        ring: ids => { const s = ctx.s; ctx.sel = null; if (ids.length < 2) { ctx.toast('Draw a ring round 2 or more cubes to join them'); return ctx.draw(); }
          ctx.act(() => {
            const ord = s.tw.flat().filter(c => ids.includes(c.id)), to = this.find(s, ord[0].id)[0];
            if (s.tw[to].filter(c => !ids.includes(c.id)).length + ord.length > MAXH) { ctx.toast(`Up to ${MAXH} cubes in a tower`); return false; }
            s.tw = s.tw.map(t => t.filter(c => !ids.includes(c.id))); s.tw[to].push(...ord); ctx.toast(`${ord.length} cubes in 1 tower`);
          }); },
        inside: r => { const s = ctx.s, G = geo(s), ids = []; s.tw.forEach((t, i) => t.forEach((c, j) => { const [x, y] = G.at(i, j), inn = W1.inRect(r, x + Q / 2, y + Q / 2); const el = v.box.querySelector(`[data-cube="${c.id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(c.id); })); return ids; },
        good: ids => ids.length > 1,
      });
    },
    cubeC(ctx, i, j) { const G = geo(ctx.s), [x, y] = G.at(i, j); return P2S(ctx, x + Q / 2, y + Q / 2); },
    newC(ctx) { const G = geo(ctx.s); return P2S(ctx, G.tx(G.T) + Q / 2, G.base - Q * 1.5); },
    addC(ctx, i) { const G = geo(ctx.s), [x, y] = G.at(i, ctx.s.tw[i].length); return P2S(ctx, x + Q / 2, y + Q / 2); },
    help: [
      { demo: 'drag', say: 'Drag a cube onto another tower. The cubes above it come too.', show: ctx => { const s = ctx.s, j = Math.max(0, s.tw[0].length - 1); return { pts: [def.cubeC(ctx, 0, j), s.tw.length > 1 ? def.cubeC(ctx, 1, s.tw[1].length) : def.newC(ctx)] }; } },
      { demo: 'tap', say: 'Tap a cube to pick it. Then use − and + under the picture, or Break here.', show: ctx => ({ tap: true, pts: [def.cubeC(ctx, 0, Math.max(0, ctx.s.tw[0].length - 1))] }) },
      { demo: 'tap', say: 'Tap the dashed box over a tower to put 1 more cube on it.', show: ctx => ({ tap: true, pts: [def.addC(ctx, 0)] }) },
      { demo: 'drag', say: 'Drag a cube off the mat to take it away.', show: ctx => { const s = ctx.s, j = Math.max(0, s.tw[0].length - 1), G = geo(s); return { pts: [def.cubeC(ctx, 0, j), P2S(ctx, G.tx(0) + Q / 2, -Q)] }; } },
      { demo: 'circle', say: 'Draw a ring around cubes to join them into 1 tower.', show: ctx => { const G = geo(ctx.s); return { pts: ellipse(ctx, G.tx(0) + Q * 1.2, G.base - Q * 1.5, Q * 2.2, Q * 1.8) }; } },
      { demo: 'field', say: 'Tap a ? to see how many cubes.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]') || elC(ctx, '[data-tower="0"]')] }) },
    ],
    tips: ['Ask "Which tower is taller? How many more?" Line the towers up at the bottom, then look at the difference.',
      'Break a tower of 10 into 6 and 4 (tap a cube, then Break here) to show a number bond; join them again with a ring.',
      'Each tower starts in its own color, so a moved cube shows where it came from.',
      'Tap the dashed box over a tower for 1 more cube; drag a cube off the mat to take it away. Drag cubes to the right of the last tower for a new tower.',
      'The gear has Towers − and +, Join every tower into 1 and Take the empty towers away.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), j = Math.max(0, ctx.s.tw[0].length - 1), [x, y] = G.at(0, j); return R2S(ctx, x, y, Q, Q); }, say: 'Tap a cube to pick it, then use − and + under the picture.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.at(0, ctx.s.tw[0].length); return R2S(ctx, x, y, Q, Q); }, say: 'Tap the dashed box to put 1 more cube on the tower.', side: 'right' },
      HELPBTN],
    geo, cnt, TCOL,
  };
  TK.define(def);
})();
