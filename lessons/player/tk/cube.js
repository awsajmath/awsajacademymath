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
    const pc = n > 1 ? Math.min((W - 3.2 * q) / (n - 1), q * (n > 2 ? 3.1 : 4.4)) : 0, base = H - bot;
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
      if (p) { const [x, y, qq] = p, lx = x + qq * 2.1, ly = y - qq * 0.25, c = colr(D.plus.c);
        g += `<g data-id="plus" pointer-events="none"><path d="M${lx - qq * 0.35} ${ly + 6} Q ${x + qq * 1.3} ${ly + 4} ${x + qq + 8} ${y + qq * 0.3}" stroke="${c}" stroke-width="5" fill="none" stroke-linecap="round"/>${txt('pt', lx + 14, ly - 6, D.plus.t, 50, c)}</g>`; }
    }
    if (D.note) g += txt('note', W / 2, H - 38, D.note.t, 42, colr(D.note.c || 'k'));
    return { svg: `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Cube towers">${g}</svg>`, W, H };
  }
  // one step to the next: a cube that moved glides from where it was (joined onto a tower, into pairs, lifted off), a new
  // cube drops in from above, the count labels come one after another, a ring and its words fade in last
  function morph(ctx, D0, D1, again) {
    const svg = ctx.svg(), H = ctx._dmH; if (!svg || !H || !Element.prototype.animate) return null;
    if (!again) ctx._dmRe = { until: performance.now() + 1600, key: JSON.stringify(D1), A: D0, B: D1 };
    const G0 = lay(D0, H), G1 = lay(D1, H), an = [];
    const had = new Set((renderDemo(D0, H).svg.match(/data-id="[^"]+"/g) || []).map(x => x.slice(9, -1)));
    const go = (el, kf, o) => { try { an.push(el.animate(kf, Object.assign({ duration: 600, easing: 'cubic-bezier(.3,.7,.25,1)', fill: 'backwards' }, o))); } catch (e) { /* no animation */ } };
    let k = 0, kd = 0, kl = 0, moved = false;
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
    return { stop: () => an.forEach(x => { try { x.finish(); } catch (e) { /* */ } }) };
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
    let D = { T: tensOf(K, N, 2) }; D.T.forEach(t => { t.side = big ? 'r' : 'l'; if (!big) t.b = null; });
    labelUp(D.T, big ? 11 : 1, -1);
    st.push({ say: big ? `A ten, then count on: ${Bb(runOn(11, N))}.` : `Count the tower: ${Bb(runOn(1, N))}.`, D });
    D = cl(D);
    if (more) {
      const nw = K.C(k, 2, 'new'); D.from = {};
      nw.forEach((c, i) => { let t = D.T[D.T.length - 1]; if (t.cs.length >= 10) { t = tower([], { side: 'r', b: big ? '0' : null }); D.T.push(t); } t.cs.push(c); D.from[c.id] = '@above'; });
      labelUp(D.T, big ? 11 : 1, R); D.T.forEach(t => { t.cs.forEach(c => { if (c.s === 'new') c.lc = 'b'; }); if (big) t.b = String(t.cs.length); });
      D.ring = { ids: nw.map(c => c.id), c: 'g', dash: true }; D.plus = { id: nw[nw.length - 1].id, t: `+${k}`, c: 'g' };
      st.push({ say: `${N} and ${k} more is ${A(R)}.${k === 1 ? ` ${R} is the next number.` : ''}` + TK.EQ.end(k === 1 ? '1 more is the next number when we count.' : `Count on ${k}: ${runOn(N + 1, R)}.`, `${k} more than ${Bb(N)} is ${Bb(R)}.`), D });
    } else {
      const all = D.T.flatMap(t => t.cs), off = all.slice(R);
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
      const D1 = cl(D); labelUp(D1.T, a + 1, R);
      st.push({ say: end(`${a === 10 ? 'A ten' : a / 10 + ' tens'}, then count on: ${Bb(runOn(a + 1, R))}. ${words ? `${a} and ${b} more` : `${a} + ${b}`} is ${A(R)}.`), D: D1 });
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
      D.T[0].b = null; const D1 = cl(D); labelUp(D1.T, 1, N); D1.T[0].side = 'l';
      st.push({ say: `Count the cubes from the bottom: ${Bb(runOn(1, N))}.`, D: D1 });
      const D2 = cl(D1); D2.T[0].b = String(N);
      st.push({ say: `The last number is how many: ${A(N)} cubes.` + TK.EQ.end('The last number we say tells how many.', `${Bb(N)} cubes.`), D: D2 });
      return st;
    }
    const t = Math.floor(N / 10), r = N % 10, tw = t === 1 ? 'A ten' : `${t} tens`;
    st.push({ say: `${tw}: ${given ? Y(t * 10) : Bb(Array.from({ length: t }, (_, i) => (i + 1) * 10).join(', '))}.${r ? ' The cubes stay big.' : ''}`, D });
    const D1 = cl(D); if (r) labelUp(D1.T, t * 10 + 1, N);
    st.push({ say: (r ? `${tw}, then count on: ${Bb(runOn(t * 10 + 1, N))}. ` : '') + `That is ${A(N)}.` + TK.EQ.end('Count the ten as 10, then count on.', r ? `${Bb(t * 10)} and ${Bb(r)} more is ${Bb(N)}.` : `${t === 1 ? '1 ten' : t + ' tens'} is ${Bb(N)}.`), D: D1 });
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
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    try { ctx._P = P; } catch (e) { /* the problem as read (tests) */ }
    if (!Array.isArray(S0.tw) || !S0.tw.length) return null;
    const Q = readProb(P, S0); if (!Q) return null;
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
          const re = ctx._dmRe;
          if (re && !ctx._anim && !RMQ() && performance.now() < re.until && re.key === JSON.stringify(s.dm)) ctx._anim = () => { ctx.hop = morph(ctx, re.A, re.B, true); };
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
