/* Kit tool: actionpattern (Action pattern). New tool (Job 3, 13 Dec; design: Fable 5.2 brief 5). Home tool: tk/patternmaker.js
   (look only; that file stays as it is).
   What it does: one big row of action cards (clap = two hands, stamp = a foot, tap = a finger on a knee, jump = a child in
   the air ...), the word under each card; "?" cards at the end to fill; a tray of the action cards under the row. The first
   repeat sits in a yellow bracket. show: 'letters' puts A / B / C under the cards.
   Why it was made: 235 lesson set-ups (21 lessons) name actionpattern, and the Pattern maker only has shapes and colors.
   Set-up keys: { pattern: 'AB' | 'AAB' | 'ABB' | 'ABC' | 'AABB' | 'ABBA' | 'ABCD', actions: [words], repeats, blanks,
   show: 'letters', mistake: n (card n is wrong) }. actions name one action per letter (A = clap, B = stamp) or one per
   letter of the pattern (AAB with clap, clap, stamp): both mean A = clap, B = stamp.
   Touch (Try it): tap a tray card = it fills the next "?" card (or drag it onto a "?" card); tap a filled card = it empties;
   tap any card = it pulses (the class does the action). mistake: tap a card to change it to the next action.
   Show me: say the row, find the part that repeats, then the answer in blue: the "?" cards (blanks), the part that repeats
   (no blanks), or the card that does not fit (mistake). Pattern 'A' (nothing changes): no Show me. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f', BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0';
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const lc = w => String(w == null ? '' : w).trim().toLowerCase();
  const cap = w => String(w).charAt(0).toUpperCase() + String(w).slice(1);
  const LET = i => String.fromCharCode(65 + i);
  const list = a => a.join(', ');

  if (!document.getElementById('tk-css-actionpattern')) {
    const st = document.createElement('style'); st.id = 'tk-css-actionpattern';
    st.textContent = `@keyframes apPulse { 0% { transform: scale(1); } 30% { transform: scale(1.12); } 60% { transform: scale(0.96); } 100% { transform: scale(1); } }
.wyt .ap-pulse { animation: apPulse .6s ease-out 2; transform-box: fill-box; transform-origin: center; }
@media (prefers-reduced-motion: reduce) { .wyt .ap-pulse { animation: none; } }`;
    document.head.appendChild(st);
  }

  /* ---------------- the action pictures (a 100 x 100 box) */
  const SW = `stroke="${INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"`;
  const SKIN = '#f6c79a';
  // a hand seen from the side (palm open, fingers up), at x, y (wrist), turned a degrees, scale k
  const hand = (x, y, a, k = 1, flip = false) => `<g transform="translate(${x} ${y}) rotate(${a}) scale(${flip ? -k : k} ${k})">` +
    `<path d="M-10 0 C -13 -14 -12 -30 -9 -44 C -8 -50 0 -50 0 -44 L 1 -30 L 3 -46 C 4 -52 12 -52 12 -46 L 11 -28 C 13 -34 20 -33 20 -27 C 19 -15 15 -4 10 0 Z" fill="${SKIN}" ${SW}/>` +
    `<path d="M-10 -12 C -18 -16 -22 -24 -18 -28 C -14 -30 -9 -24 -8 -18" fill="${SKIN}" ${SW}/><rect x="-12" y="0" width="24" height="10" rx="3" fill="#7ab8f5" ${SW}/></g>`;
  const motion = (pts) => pts.map(([x1, y1, x2, y2]) => `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="${C_OB}" stroke-width="4" stroke-linecap="round"/>`).join('');
  const kid = (x, y, k, arms) => `<g transform="translate(${x} ${y}) scale(${k})"><circle cx="0" cy="-34" r="10" fill="${SKIN}" ${SW}/>` +
    `<path d="M0 -24 V 4" ${SW} fill="none"/>${arms}<path d="M0 4 L -10 24 M0 4 L 10 24" ${SW} fill="none"/></g>`;
  const PIC = {
    clap: () => hand(36, 82, 14) + hand(64, 82, -14, 1, true) + motion([[50, 12, 50, 22], [30, 18, 36, 26], [70, 18, 64, 26]]),
    'big clap': () => hand(30, 84, 22, 1.08) + hand(70, 84, -22, 1.08, true) + motion([[50, 6, 50, 20], [22, 12, 30, 22], [78, 12, 70, 22], [12, 28, 22, 34], [88, 28, 78, 34]]),
    'small clap': () => hand(42, 80, 8, 0.66) + hand(58, 80, -8, 0.66, true) + motion([[50, 34, 50, 40]]),
    stamp: () => `<path d="M30 14 h22 v40 c 0 6 4 8 12 10 c 14 3 18 8 18 14 v6 h-52 z" fill="${SKIN}" ${SW}/><rect x="28" y="84" width="56" height="6" rx="3" fill="#8a5a2b"/>` + motion([[16, 92, 26, 92], [86, 92, 96, 92], [20, 80, 26, 84], [92, 80, 86, 84]]),
    tap: () => `<path d="M8 66 H 58 Q 68 66 68 76 V 96" fill="none" stroke="#7ab8f5" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>` +
      `<circle cx="62" cy="62" r="5" fill="${C_OB}" opacity=".8"/>` +
      `<path d="M50 8 C 40 8 38 20 40 28 C 42 34 48 36 54 36 L 56 52 C 56 58 64 58 64 52 L 63 34 C 70 30 72 18 66 12 C 62 8 56 8 50 8 Z" fill="${SKIN}" ${SW}/>` +
      `<path d="M44 20 H 62 M44 27 H 62" stroke="${INK}" stroke-width="2" opacity=".5"/>` + motion([[44, 50, 50, 56], [80, 50, 72, 56]]),
    jump: () => kid(50, 58, 1.15, `<path d="M0 -18 L -16 -36 M0 -18 L 16 -36" ${SW} fill="none"/>`) + `<path d="M18 96 H82" stroke="${GREY}" stroke-width="4" stroke-linecap="round"/>` + motion([[34, 88, 34, 96], [50, 86, 50, 96], [66, 88, 66, 96]]),
    'tap head': () => kid(50, 64, 1.2, `<path d="M0 -16 L -14 -6 M0 -16 L 12 -30 L 4 -42" ${SW} fill="none"/>`) + motion([[18, 14, 24, 20], [82, 14, 76, 20]]),
    drum: () => `<ellipse cx="50" cy="52" rx="32" ry="10" fill="#f28c28" ${SW}/><path d="M18 52 V 80 A 32 10 0 0 0 82 80 V 52" fill="#e53935" ${SW}/><ellipse cx="50" cy="52" rx="32" ry="10" fill="#fff4e0" ${SW}/>` +
      `<path d="M26 14 L 46 46 M74 14 L 54 46" stroke="#8a5a2b" stroke-width="5" stroke-linecap="round"/><circle cx="26" cy="14" r="5" fill="#8a5a2b"/><circle cx="74" cy="14" r="5" fill="#8a5a2b"/>`,
    bell: () => `<path d="M50 14 C 30 14 28 34 28 52 C 28 66 22 72 18 76 H 82 C 78 72 72 66 72 52 C 72 34 70 14 50 14 Z" fill="#f5c518" ${SW}/><circle cx="50" cy="84" r="7" fill="#d4a514" ${SW}/><circle cx="50" cy="11" r="5" fill="#f5c518" ${SW}/>` +
      motion([[12, 50, 20, 54], [88, 50, 80, 54], [10, 66, 18, 66], [90, 66, 82, 66]]),
  };
  const ALIAS = { stomp: 'stamp', 'stamp feet': 'stamp', 'clap hands': 'clap', 'tap knees': 'tap', 'tap knee': 'tap', 'pat knees': 'tap', snap: 'clap', 'touch head': 'tap head', hop: 'jump' };
  const picKey = w => { const k = lc(w); return PIC[k] ? k : ALIAS[k] && PIC[ALIAS[k]] ? ALIAS[k] : null; };
  window.AwsajActs = { has: w => !!picKey(w), svg: w => PIC[picKey(w)]() };
  // the word under a card: the lesson's word ("hop" shows as jump: Tim's rule)
  const word = w => lc(w) === 'hop' ? 'jump' : String(w);

  /* ---------------- the set-up */
  function parse(cfg) {
    const pat = String(cfg.pattern || 'AB').toUpperCase().replace(/[^A-Z]/g, '') || 'AB';
    const L = pat.split('').map(ch => ch.charCodeAt(0) - 65);
    const order = []; L.forEach(x => { if (!order.includes(x)) order.push(x); });        // letters in first-seen order
    const A = (Array.isArray(cfg.actions) ? cfg.actions : ['clap', 'stamp', 'tap', 'jump']).map(word);
    // the action of each letter: one per letter of the pattern (AAB: clap, clap, stamp) or one per letter (A, B)
    const acts = {};
    if (A.length === L.length && A.length !== order.length) L.forEach((x, i) => { if (acts[x] == null) acts[x] = A[i]; });
    else order.forEach((x, j) => { acts[x] = A[j] != null ? A[j] : ['clap', 'stamp', 'tap', 'jump'][j % 4]; });
    // two letters must not show the same action: give a later letter the next free action
    const used = [];
    order.forEach(x => { if (used.includes(lc(acts[x]))) acts[x] = ['clap', 'stamp', 'tap', 'jump', 'tap head'].find(a => !used.includes(a)); used.push(lc(acts[x])); });
    const reps = Math.max(1, Math.min(6, Math.round(+cfg.repeats || 2))), nb = Math.max(0, Math.min(6, Math.round(+cfg.next || +cfg.blanks || 0))), len = Math.round(+cfg.len || 0);
    const row = []; for (let r = 0; r < reps; r++) L.forEach(x => row.push(x));
    if (len) { row.length = 0; for (let i = 0; i < len; i++) row.push(L[i % L.length]); }
    const blanks = []; for (let i = 0; i < nb; i++) blanks.push({ w: L[(row.length + i) % L.length], g: null });
    let mis = null;
    const mk = Math.round(+cfg.mistake || 0);
    if (mk >= 1 && mk <= row.length && order.length > 1) { mis = mk - 1; const j = order.indexOf(row[mis]); row[mis] = order[(j + 1) % order.length]; }
    return { pat, L, order, acts, reps, row, blanks, mis, letters: lc(cfg.show) === 'letters', lit: [], hiAll: false, fin: false, want: row.map((x, i) => L[i % L.length]) };
  }
  const nameOf = (s, x) => s.acts[x], asPat = s => ({ pat: s.pat, set: 'objects', names: s.order.map(x => s.acts[x]), row: s.row.map((_, i) => s.L[i % s.L.length]), bl: s.blanks, mis: s.mis, len: s.len, things: s.things, next: s.next });
  const unitWords = s => s.L.map(x => nameOf(s, x));

  /* ---------------- geometry: one row (two rows when long), the tray under it */
  function geo(s) {
    const n = s.row.length + s.blanks.length, U = s.L.length;
    let per = n;
    if (n > 8) { per = Math.ceil(n / 2); const r = Math.ceil(per / U) * U; if (r < n && r <= 9) per = r; }
    const rows = Math.ceil(n / per), W = 960, gap = 14, cw = Math.min(150, (W - 40 - (per - 1) * gap) / per), ch = cw * 1.18 + (s.letters ? 30 : 0);
    const x0 = (W - per * cw - (per - 1) * gap) / 2, y0 = 34;
    const at = i => [x0 + (i % per) * (cw + gap), y0 + Math.floor(i / per) * (ch + 46)];
    const tn = s.order.length, tw = Math.min(140, cw * 1.05), th = tw * 1.18, ty = y0 + rows * (ch + 46) + 40;
    const tx0 = (W - tn * tw - (tn - 1) * 22) / 2;
    return { n, per, rows, W, H: ty + th + 18, cw, ch, gap, at, tw, th, ty, tray: k => [tx0 + k * (tw + 22), ty], tx0 };
  }

  const done = s => s.blanks.length && s.blanks.every(b => b.g === b.w);
  const def = {
    key: 'actionpattern', title: 'Action pattern', icon: '👏', place: 'tab', kit: 'Cards', fluid: 'both', headH: 0, winId: 'p-actionpattern', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.72, 1040),
    init(cfg) {
      const s = parse(cfg || {}); s.k = (cfg || {}).k; s.rev = {}; s.cols = (cfg || {}).cols || null; s.len = +(cfg || {}).len || 0; s.next = +(cfg || {}).next || 0; s.things = Array.isArray((cfg || {}).things) ? cfg.things.map(String) : null;      // the colors and the length of the row in the problem's own picture
      // the problem names its own things (duck, fish): they go on the cards, not clap and stamp
      const A = window.AwsajPattern; if (A) try { const T = A.thingsOf(asPat(s)); if (T) s.order.forEach(x => { if (T[x]) s.acts[x] = T[x]; }); } catch (e) { /* the set-up's own actions */ }
      return s;
    },
    fix(ctx) { const s = ctx.s; s.lit = s.lit || []; s.rev = s.rev || {}; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    read() { return []; },
    controls(ctx) {
      const s = ctx.s;
      return [{ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const n = JSON.parse(ctx.start || 'null'); if (n) Object.keys(n).forEach(k => { if (k !== 'ink') s[k] = n[k]; }); s.all = false; } }];
    },
    shows(ctx) {
      const s = ctx.s, out = s.row.map(x => nameOf(s, x));
      s.blanks.forEach(b => { if (b.g != null) out.push(nameOf(s, b.g)); });
      if (s.letters) s.row.forEach(x => out.push(LET(s.order.indexOf(x))));
      return out;
    },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx, P) { const s0 = JSON.parse(ctx.start || 'null'), A = window.AwsajPattern; return s0 ? A && window.AwsajSM && P ? A.demo(ctx, asPat(s0), P) : plan(s0) : null; },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show' && window.AwsajPattern) return window.AwsajPattern.draw(ctx, ctx.s.dm);
      const s = ctx.s, G = geo(s), pulse = ctx._pulse; ctx._pulse = null;
      let g = '';
      // the yellow bracket over the first repeat (Show me: over every repeat once the part that repeats is found)
      const U = s.L.length, nrep = s.hiAll ? Math.floor(s.row.length / U) : 1;
      for (let r = 0; r < nrep; r++) {
        const a = r * U, b = a + U - 1; if (b >= s.row.length) break;
        const [xa, ya] = G.at(a), [xb, yb] = G.at(b); if (ya !== yb) continue;
        const blue = r === 0 && s.fin && !s.blanks.length && s.mis == null;
        g += `<path d="M${xa - 4} ${ya - 8} V ${ya - 20} H ${xb + G.cw + 4} V ${ya - 8}" fill="none" stroke="${blue ? BLUE : C_YB}" stroke-width="${blue ? 6 : 5}" stroke-linecap="round" stroke-linejoin="round"/>` +
          `<rect x="${xa - 6}" y="${ya - 6}" width="${xb - xa + G.cw + 12}" height="${G.ch + 12}" rx="18" fill="${C_Y}" opacity=".55"/>`;
      }
      s.row.forEach((x, i) => {
        const [cx, cy] = G.at(i), lit = s.lit.includes(i), bad = s.mis === i, fixed = bad && (s.fin || ctx.mode !== 'show');
        const isA = fixed && s.row[i] === s.want[i];
        g += card(s, nameOf(s, x), cx, cy, G.cw, G.ch, { attr: `data-c="${i}"`, fill: lit ? C_Y : '#fff', stroke: isA ? BLUE : lit ? C_YB : INK, sw: isA ? 5 : 2.5, ink: isA ? BLUE : INK, letter: s.letters ? LET(s.order.indexOf(x)) : '', pulse: pulse === 'c' + i });
      });
      s.blanks.forEach((b, k) => {
        const i = s.row.length + k, [cx, cy] = G.at(i), isA = s.fin || (done(s) && ctx.mode !== 'show');
        if (b.g == null) g += `<g data-b="${k}"><rect class="w2-hit" x="${cx - 4}" y="${cy - 4}" width="${G.cw + 8}" height="${G.ch + 8}" rx="16" fill="transparent"/>` +
          `<rect x="${cx}" y="${cy}" width="${G.cw}" height="${G.ch}" rx="14" fill="#fafbfc" stroke="${GREY}" stroke-width="3" stroke-dasharray="9 7"/>` +
          `<text x="${cx + G.cw / 2}" y="${cy + G.ch * 0.5 + G.cw * 0.18}" text-anchor="middle" font-size="${G.cw * 0.5}" font-weight="800" fill="${GREY}" pointer-events="none">?</text></g>`;
        else g += card(s, nameOf(s, b.g), cx, cy, G.cw, G.ch, { attr: `data-b="${k}"`, fill: isA ? '#fff' : C_O, stroke: isA ? BLUE : C_OB, sw: isA ? 5 : 3, ink: isA ? BLUE : INK, letter: s.letters ? LET(s.order.indexOf(b.g)) : '', pulse: pulse === 'b' + k });
      });
      // the tray: one card per action
      g += `<rect x="${G.tx0 - 18}" y="${G.ty - 14}" width="${s.order.length * (G.tw + 22) + 14}" height="${G.th + 28}" rx="18" fill="#eef1f5"/>`;
      s.order.forEach((x, k) => { const [tx, ty] = G.tray(k); g += card(s, nameOf(s, x), tx, ty, G.tw, G.th, { attr: `data-t="${k}"`, fill: '#fff', stroke: '#b9c2cc', sw: 2.5, pulse: pulse === 't' + k }); });
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Action pattern">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    parts: '[data-c], [data-b], [data-t]',
    partLabel: (ctx, el) => el.dataset.b != null ? 'A ? card' : el.dataset.t != null ? 'A card in the tray' : 'An action card',
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, q = x => el.closest && el.closest(x);
      const c = q('[data-c]'), b = q('[data-b]'), t = q('[data-t]');
      if (t) {
        const k = +t.dataset.t, j = s.blanks.findIndex(x => x.g == null);
        if (j < 0) { ctx._pulse = 't' + k; return ctx.draw(); }
        ctx._pulse = 'b' + j; return ctx.act(() => { s.blanks[j].g = s.order[k]; });
      }
      if (b) { const k = +b.dataset.b; if (s.blanks[k].g != null) return ctx.act(() => { s.blanks[k].g = null; }); return; }
      if (c) {
        const i = +c.dataset.c; ctx._pulse = 'c' + i;
        if (s.mis != null) return ctx.act(() => { const j = s.order.indexOf(s.row[i]); s.row[i] = s.order[(j + 1) % s.order.length]; });
        return ctx.draw();
      }
    },
    mount(ctx) {
      if (!window.AwsajW1 || !window.AwsajW1.gestures) return;
      const near = p => { const s = ctx.s, G = geo(s); let best = -1, bd = 1e9; s.blanks.forEach((_, k) => { const [x, y] = G.at(s.row.length + k), d = Math.hypot(p[0] - x - G.cw / 2, p[1] - y - G.ch / 2); if (d < bd) { bd = d; best = k; } }); return bd < G.cw * 1.3 ? best : -1; };
      window.AwsajW1.gestures(ctx, {
        grab: el => { const t = el.closest && el.closest('[data-t]'); return t && ctx.s.blanks.length ? { k: +t.dataset.t } : null; },
        over: (ref, p) => { const j = near(p); return { text: j < 0 ? '' : nameOf(ctx.s, ctx.s.order[ref.k]), go: j >= 0 }; },
        drop: (ref, p) => { const j = near(p); if (j < 0) return ctx.draw(); ctx._pulse = 'b' + j; ctx.act(() => { ctx.s.blanks[j].g = ctx.s.order[ref.k]; }); },
        noRing: () => true,
      });
    },
    summary: ctx => { const s = ctx.s; return { pattern: s.pat, row: s.row.map(x => nameOf(s, x)), blanks: s.blanks.map(b => b.g == null ? null : nameOf(s, b.g)), done: !!done(s) }; },
    help: [{ demo: 'tap', say: 'Tap a card in the tray to fill the next ? card. Tap any card: do the action together.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Do the actions as a class while you point: "clap, stamp, clap, stamp".', 'Ask "What comes next? How do you know?"', 'Say the letters too: "A, B, A, B".'],
    coach: [HELPBTN],
    parse, geo,
  };

  /* ---------------- one card: the picture, the word, the letter */
  function card(s, w, x, y, cw, ch, o) {
    const k = picKey(w), lh = o.letter ? 30 : 0, fs = Math.max(15, Math.min(24, (cw - 10) / (String(w).length * 0.56), cw * 0.19));
    const ph = ch - lh - fs - 16, pz = Math.min(cw - 12, ph);
    let g = `<g ${o.attr}${o.pulse ? ' class="ap-pulse"' : ''}><rect class="w2-hit" x="${x - 4}" y="${y - 4}" width="${cw + 8}" height="${ch + 8}" rx="16" fill="transparent"/>` +
      `<rect x="${x}" y="${y}" width="${cw}" height="${ch}" rx="14" fill="${o.fill}" stroke="${o.stroke}" stroke-width="${o.sw}"/>`;
    if (k) g += `<svg x="${x + (cw - pz) / 2}" y="${y + 6}" width="${pz}" height="${pz}" viewBox="0 0 100 100" pointer-events="none">${PIC[k]()}</svg>`;
    else if (window.AwsajThing && window.AwsajThing.known(w)) g += `<g pointer-events="none">${window.AwsajThing.svg((s.cols && s.cols[w] ? s.cols[w] + ' ' : '') + w, x + cw / 2, y + 6 + pz / 2, pz * .9)}</g>`;
    else g += `<text x="${x + cw / 2}" y="${y + 6 + ph / 2 + fs * 0.5}" text-anchor="middle" font-size="${Math.min(cw * 0.5, 40)}" font-weight="800" fill="${C_OB}" pointer-events="none">♪</text>`;
    g += `<text x="${x + cw / 2}" y="${y + ch - lh - 10}" text-anchor="middle" font-size="${fs}" font-weight="800" fill="${o.ink || INK}" pointer-events="none">${esc(w)}</text>`;
    if (lh) g += `<rect x="${x + 8}" y="${y + ch - lh - 2}" width="${cw - 16}" height="1.5" fill="#d5dae1" pointer-events="none"/><text x="${x + cw / 2}" y="${y + ch - 8}" text-anchor="middle" font-size="24" font-weight="800" fill="${GREY}" pointer-events="none">${esc(o.letter)}</text>`;
    return g + '</g>';
  }

  /* ---------------- Show me (null: pattern 'A', nothing to find) */
  const EQ = TK.EQ;
  function plan(s) {
    if (s.order.length < 2) return null;
    const U = unitWords(s), row = s.row.map(x => nameOf(s, x)), nb = s.blanks.length;
    if (!nb && s.mis == null && s.reps < 2) return null;
    const sayRow = row.length <= 8 ? list(row) : `${list(U)}, and again`;
    const unitTxt = list(U), echo = `${cap(unitTxt)}. ${cap(unitTxt)}.`;
    const steps = [{ say: `Say it and do it: ${esc(sayRow)}.`, run: S => { S.lit = S.row.map((_, i) => i); } }];
    if (s.mis != null) {
      const k = s.mis, good = nameOf(s, s.want[k]);
      steps.push({ say: `The part that repeats is ${esc(unitTxt)}.`, run: S => { S.lit = []; S.hiAll = true; } });
      steps.push({ say: `Card ${SP('a', k + 1)} does not fit. It should be ${esc(good)}.` + EQ.end('The same part repeats.', echo),
        run: S => { S.row[k] = s.want[k]; S.fin = true; } });
      return { eq: d => `<span class="eq-op">Which card does not fit?</span>${EQ.a('card ' + (k + 1), d)}`, steps, hint: 'Tap the card that does not fit.', hidden: true };
    }
    if (nb) {
      const ans = s.blanks.map(b => nameOf(s, b.w));
      steps.push({ say: `The part that repeats is ${esc(unitTxt)}.`, run: S => { S.lit = []; S.hiAll = true; } });
      const next = ans.length === 1 ? `Next comes ${SP('a', ans[0])}.` : ans.length === 2 ? `Next come ${SP('a', ans[0])}, then ${SP('a', ans[1])}.` : `Next come ${ans.map(a => SP('a', a)).join(', ')}.`;
      steps.push({ say: next + EQ.end('The same part repeats.', echo), run: S => { S.blanks.forEach(b => { b.g = b.w; }); S.fin = true; } });
      return { eq: d => `<span class="eq-op">What comes next?</span>${EQ.a(list(ans), d)}`, steps, hint: 'Tap a card in the tray to fill each ? card.', hidden: true };
    }
    steps.push({ say: `It starts again at card ${s.L.length + 1}: ${esc(U[0])}.`, run: S => { S.lit = [0, s.L.length].filter(i => i < S.row.length); } });
    steps.push({ say: `The part that repeats is ${SP('a', unitTxt)}.` + EQ.end('The same part repeats.', echo), run: S => { S.lit = []; S.hiAll = true; S.fin = true; } });
    return { eq: d => `<span class="eq-op">The part that repeats is</span>${EQ.a(unitTxt, d)}`, steps, hint: 'Tap each card and do the action.', hidden: true };
  }

/*TRY*/
  if (window.AwsajDataTap) window.AwsajDataTap.tool(def, c => c.D.row && window.AwsajPattern && window.AwsajPattern.tryIt ? window.AwsajPattern.tryIt(c) : null);   // Try it, one step at a time: tk/patternmaker.js
/*END TRY*/
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { actionpattern: ['👏 Action pattern', c => TK.open('actionpattern', c)] });
})();
