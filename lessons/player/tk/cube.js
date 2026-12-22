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
      say = `${tall} So ${A(h[a])} is ${w}.` + TK.EQ.end(F.why, `${Bb(h[a])} is ${w} than ${Bb(h[o])}.`); }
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
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    try { ctx._P = P; } catch (e) { /* the problem as read (tests) */ }
    if (!Array.isArray(S0.tw) || !S0.tw.length) return null;
    const plain = Object.assign({}, P, { text: String(P.text || '').replace(/MMake it.*?KKnow it/, ' ').replace(/ ?\bcm(?=\b|[A-Z])|cm³|centimet\w*/g, ' ') });
    if (/\balways holds?\b/i.test(P.text || '')) return null;      // "The tall one always holds more": a rule to test, not a count
    const Q = readProb(P, S0) || (/\bcm|cm³/.test(P.text || '') ? readProb(plain, S0) : null) || extraProb(P, S0); if (!Q) return null;
    if (Q.st) return Q.st.length >= 2 && Q.st.length <= 6 ? { eq: Q.eq, steps: frameSteps(Q.st) } : null;
    const E = TK.EQ, W = x => `<span class="eq-w">${x}</span>`, eqOp = '<span class="eq-op">=</span>';
    let st = null, eq = null;
    if (Q.kind === 'cmp') {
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
    return { eq, steps: frameSteps(st) };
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
