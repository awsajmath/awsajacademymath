/* Kit tool: compare (Compare with <, > or =). Key and set-up keys as before: { k: 'compare', a, b, towers: false }.
   a and b may be whole numbers, decimals ("0.45"), fractions ("3/8") or big numbers ("7,050"); whole numbers up to 20 also show
   as cube towers (towers: false hides them). The box in the middle holds the sign: a "?" until it is picked or shown.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Tap the box = show the right sign (tap again hides
   it); tap a tower = add a cube; drag the top cube of a tower to the other tower = move it across. Under the picture: the
   sign buttons < > = (a picked sign turns green when it is right, and the sentence shows under the picture), and for whole
   numbers Left − / + and Right − / + (hold to go faster). Behind the gear: Cube towers (on / off, whole numbers up to 20),
   Clear the sign. Show steps: compare place by place (or the fractions), then the sign. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { NS, P2S, elC, HELPBTN, size, parseNum, esc } = TK.util;
  if (!document.getElementById('tk-css-compare')) {
    const st = document.createElement('style'); st.id = 'tk-css-compare';
    st.textContent = `.wyt[data-tool="compare"] [data-ck="sign"] .wy-seg button { font-size: calc(40px * var(--z)); font-weight: 700; min-width: 84px; justify-content: center; color: var(--ink); }
.wyt[data-tool="compare"] [data-ck="sign"] .wy-seg button[aria-pressed="true"] { color: var(--accent-ink); }
.wyt[data-tool="compare"] svg tspan.wy-shi { fill: var(--accent); stroke-width: 2px !important; }`;
    document.head.appendChild(st);
  }
  const Q = 34, PAD = 12, GAP = 20, SB = 140;
  const val = x => { const v = parseNum(typeof x === 'string' ? x.replace(/,/g, '') : x); return Number.isFinite(v) ? v : NaN; };
  const right = s => { const a = val(s.a), b = val(s.b); return !Number.isFinite(a) || !Number.isFinite(b) ? '' : Math.abs(a - b) < 1e-9 ? '=' : a < b ? '<' : '>'; };
  const small = x => { const v = val(x); return Number.isInteger(v) && v >= 0 && v <= 20 && !/[./]/.test(String(x)); };
  const towers = s => s.tw && small(s.a) && small(s.b);
  const WORD = { '<': 'is less than', '>': 'is greater than', '=': 'is equal to' };
  const def = {
    key: 'compare', title: 'Compare', icon: '⚖', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-compare', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.5, 640),
    init(cfg) { return { a: cfg.a != null ? cfg.a : 7, b: cfg.b != null ? cfg.b : 5, sign: '', tw: cfg.towers !== false, rev: { a: true, b: true } }; },
    // the numbers are on the picture and the sign is in its box: no readings row, so the picture keeps its room
    read: () => [],
    controls(ctx) {
      const s = ctx.s, int = k => /^\d+$/.test(String(s[k]).replace(/,/g, '')), T = towers(s);
      const stp = (k, lab) => int(k) ? { t: 'step', k, label: lab, opt: true, val: val(s[k]), html: esc(String(s[k])), min: 0, max: 1e7,
        inc: () => def.setN(s, k, val(s[k]) + 1), dec: () => def.setN(s, k, val(s[k]) - 1) } : null;
      return [
        stp('a', 'Left'),
        { t: 'seg', k: 'sign', label: 'Sign', val: s.sign, opts: [['<', '&lt;'], ['>', '&gt;'], ['=', '=']], pick: v => def.choose(ctx, v) },
        stp('b', 'Right'),
        small(s.a) && small(s.b) ? { t: 'btn', k: 'tw', label: T ? 'Hide the cube towers' : 'Show cube towers', ic: 'chart-column', opt: true, on: T, run: () => { s.tw = !s.tw; } } : null,
        { t: 'btn', k: 'clr', label: 'Clear the sign', ic: 'trash', opt: true, dis: !s.sign, why: 'No sign is picked', run: () => { s.sign = ''; } },
      ];
    },
    setN(s, k, n) { if (n < 0) return false; s[k] = n; s.sign = ''; },
    // what the model shows (tools_touch_test): both numbers, and the right sign once it is shown
    shows(ctx) { const s = ctx.s, out = [String(s.a), String(s.b)]; if (ctx.shown('s')) out.push(right(s)); return out; },
    // Show steps (Tim, 4 Dec): one place a step from the biggest, both digits lit, with what we know so far; then the sign
    steps(ctx) {
      const s = ctx.s, r = right(s); if (!r) return [];
      const A = String(s.a).replace(/,/g, ''), B = String(s.b).replace(/,/g, ''), va = val(s.a), vb = val(s.b), out = [];
      const pl = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
      const dec = /^\d+(\.\d+)?$/, fr = /^\d+\/\d+$/, nums = ['[data-num="a"] rect', '[data-num="b"] rect'];
      const add = (say, hi) => out.push({ say, run: () => { }, hi });
      if (r === '=') add(`${s.a} and ${s.b} are the same amount.`, nums);
      else if (dec.test(A) && dec.test(B)) {
        const [ia0, da0 = ''] = A.split('.'), [ib0, db0 = ''] = B.split('.'), ia = ia0.replace(/^0+(?=\d)/, ''), ib = ib0.replace(/^0+(?=\d)/, '');
        const big = va > vb ? s.a : s.b;
        if (ia.length !== ib.length) add(`${big} has more digits${da0 || db0 ? ' before the point' : ''}, so it is greater.`, va > vb ? nums[0] : nums[1]);
        else if (ia.length === 1 && !da0 && !db0) add(towers(s) ? `The towers: ${pl(va, 'cube')} and ${pl(vb, 'cube')}.` : `${Math.min(va, vb)} comes before ${Math.max(va, vb)} when we count.`, towers(s) ? ['[data-tw] .cu-c'] : nums);
        else {
          const n = Math.max(da0.length, db0.length), x = ia + da0.padEnd(n, '0'), y = ib + db0.padEnd(n, '0');
          const IP = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands', 'millions', 'ten millions'], DP = ['tenths', 'hundredths', 'thousandths', 'ten thousandths'];
          // the digit at place i (from the left) in each number's drawn digits (no commas; the point is a digit slot)
          const at = (k, i, i0, il, d0) => { const z = i0.length - il.length; if (i < il.length) return `[data-dg="${k}${z + i}"]`; const j = i - il.length; return j < d0.length ? `[data-dg="${k}${i0.length + 1 + j}"]` : null; };
          const hiAt = i => [at('a', i, ia0, ia, da0), at('b', i, ib0, ib, db0)].filter(Boolean);
          let d = 0; while (d < x.length && x[d] === y[d]) d++;
          const placeOf = i => i < ia.length ? IP[ia.length - 1 - i] : DP[i - ia.length] || 'digits';
          const from = Math.max(0, d - 6);
          if (from > 0) add(`The first ${from} digits are the same.`, Array.from({ length: from }, (_, i) => hiAt(i)).flat());
          for (let i = from; i <= d && i < x.length; i++) {
            const P = placeOf(i), cap = P[0].toUpperCase() + P.slice(1);
            add(i < d ? `${cap}: ${x[i]} and ${y[i]}. The same, so far they are equal.` : `${cap}: ${x[i]} ${+x[i] < +y[i] ? 'is less than' : 'is greater than'} ${y[i]}. So ${s.a} ${WORD[r]} ${s.b}.`, hiAt(i));
          }
        }
      } else if (fr.test(A) && fr.test(B)) {
        const [na, da] = A.split('/').map(Number), [nb, db] = B.split('/').map(Number);
        if (da === db) add(`Both are in ${da} equal parts: compare the top numbers, ${na} and ${nb}.`, nums);
        else if (na === nb) add(`Both have ${pl(na, 'part')}: fewer parts in a whole means bigger parts.`, nums);
        else { const f = v => (Math.round(v * 1000) / 1000).toString(); add(`${s.a} is about ${f(va)}.`, nums[0]); add(`${s.b} is about ${f(vb)}.`, nums[1]); }
      } else add(`${s.a} is ${va < vb ? 'less' : 'more'} than ${s.b}.`, nums);
      return out.concat([{ say: `${s.a} ${WORD[r]} ${s.b}: ${s.a} ${r} ${s.b}`, run: S => { S.rev.s = true; }, hi: '[data-sign] rect' }]);
    },
    note(ctx) { const s = ctx.s, r = right(s); return s.sign && s.sign === r && !ctx.shown('s') ? `<span class="w2-big">${esc(String(s.a))} ${WORD[r]} ${esc(String(s.b))}</span>` : ''; },
    summary: ctx => { const s = ctx.s; return { a: s.a, b: s.b, sign: s.sign, right: right(s), towers: towers(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // a tight layout: the two numbers either side of the sign box, each tower over its number. In a room too tall for
    // that row (Tim, 4 Dec: the picture fills the tool area) the sign box drops under the gap between the numbers (still
    // left to right: the number, the sign, the number), so all three draw bigger; kept on s._fit (not saved)
    geo(s, f) {
      f = f || s._fit || {};
      const T = towers(s), ta = String(s.a), tb = String(s.b), fs = t => t.length > 5 ? 56 : 84, bw = t => Math.max(130, t.length * fs(t) * 0.6 + 36);
      const wa = bw(ta), wb = bw(tb), V = !T && !!f.v;
      if (V) {
        const gp = Math.max(GAP, f.gap || GAP), xa = PAD + wa / 2, xb = PAD + wa + gp + wb / 2, W = xb + wb / 2 + PAD, xs = (xa + xb) / 2;
        const ny = PAD + 55, sy = PAD + 110 + 14 + SB / 2, H = sy + SB / 2 + PAD;
        return { T, V, W, H, xa, xb, xs, wa, wb, base: PAD, ny, sy, fs };
      }
      const xa = PAD + wa / 2, xs = PAD + wa + GAP + SB / 2, xb = xs + SB / 2 + GAP + wb / 2, W = xb + wb / 2 + PAD;
      const base = PAD + (T ? Math.min(10, Math.max(5, val(s.a), val(s.b))) * Q + 8 : 0), ny = T ? base + 24 + 55 : PAD + SB / 2, H = ny + SB / 2 + PAD;
      return { T, V, W, H, xa, xb, xs, wa, wb, base, ny, sy: ny, fs };
    },
    fitRoom(ctx) {
      const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      const set = f => Object.defineProperty(s, '_fit', { value: f, writable: true, configurable: true, enumerable: false });
      if (!(rm.w > 40 && rm.h > 40) || towers(s)) return set({});
      const k = f => { const G = this.geo(s, f); return Math.min(rm.w / G.W, rm.h / G.H); };
      if (k({ v: true }) <= k({}) * 1.04) return set({});
      const G = this.geo(s, { v: true }), kk = k({ v: true });
      set({ v: true, gap: Math.min(260, GAP + Math.max(0, rm.w / kk - G.W)) });
    },
    draw(ctx) {
      this.fitRoom(ctx);
      const { s, v } = ctx, G = this.geo(s), sel = ctx.sel || {}, r = right(s), on = ctx.shown('s'), ny = G.ny, sy = G.sy;
      let g = '';
      if (G.T) [['a', G.xa, G.wa, '#e5484d'], ['b', G.xb, G.wb, '#3b7dd8']].forEach(([k, cx, bw, c0]) => {
        const n = val(s[k]), sz = Math.min(Q, 10 * Q / Math.max(10, n)), c = s.col['t' + k] || c0, cw = Math.min(84, bw - 20);
        g += `<g data-tw="${k}"><rect class="w2-hit${sel.tw === k ? ' sel' : ''}" x="${cx - bw / 2}" y="${PAD}" width="${bw}" height="${G.base + 12 - PAD}" rx="14"/>`;
        for (let i = 0; i < n; i++) g += `<rect class="cu-c" data-cube="${k}${i}" x="${cx - cw / 2}" y="${G.base - (i + 1) * sz}" width="${cw}" height="${sz}" style="fill:${c}"/>`;
        g += `<line class="cu-base" x1="${cx - bw / 2 + 4}" x2="${cx + bw / 2 - 4}" y1="${G.base + 3}" y2="${G.base + 3}"/></g>`;
      });
      [['a', G.xa, G.wa], ['b', G.xb, G.wb]].forEach(([k, cx, bw]) => { const t = String(s[k]); // each digit its own tspan (data-dg="a0"...: the digits without commas), so Show steps can light one place
        let j = 0; const dg = [...t].map(ch => ch === ',' ? esc(ch) : `<tspan data-dg="${k}${j++}">${esc(ch)}</tspan>`).join('');
        g += `<g data-num="${k}">${W2.qbox(cx, ny, bw, 110, k, true, t, G.fs(t)).replace('class="w2-q on ', 'class="w2-q on cp-n ').replace(`>${esc(t)}</text>`, `>${dg}</text>`)}</g>`; });
      // the box: the right sign once shown, else the sign picked (green when right), else a "?"
      const sg = on ? r : s.sign, ok = sg && sg === r;
      g += `<g data-sign="1"><rect class="cp-box${sg ? (ok ? ' ok' : ' no') : ''}${sel.sign ? ' hi' : ''}" x="${G.xs - SB / 2}" y="${sy - SB / 2}" width="${SB}" height="${SB}" rx="18"/>` +
        `<text class="cp-sign" x="${G.xs}" y="${sy + 4}" font-size="100" text-anchor="middle" dominant-baseline="middle"${sg ? '' : ' style="fill:var(--q)"'}>${esc(sg || '?')}</text></g>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Compare ${esc(String(s.a))} and ${esc(String(s.b))}">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    choose(ctx, sg) {
      const s = ctx.s, r = right(s); s.sign = sg; s.rev.s = false; s.all = false;
      ctx.toast(sg === r ? `Yes: ${s.a} ${WORD[sg]} ${s.b}` : 'Look again: which one is greater?');
    },
    move(ctx, from) { const s = ctx.s, to = from === 'a' ? 'b' : 'a'; if (!(val(s[from]) > 0)) { ctx.toast('That tower has no cubes'); return false; } if (val(s[to]) >= 20) { ctx.toast('Up to 20 cubes in a tower'); return false; } s[from] = val(s[from]) - 1; s[to] = val(s[to]) + 1; s.sign = ''; },
    parts: '[data-tw], [data-sign], [data-num]',
    partLabel: (ctx, el) => el.dataset.tw ? (el.dataset.tw === 'a' ? 'The left tower' : 'The right tower') : el.dataset.sign ? 'The sign box' : (el.dataset.num === 'a' ? 'The left number' : 'The right number'),
    part(ctx, el) { const t = el.closest && el.closest('.wyt [data-tw]'); return t ? 't' + t.dataset.tw : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^t[ab]$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): the box shows (or hides) the right sign; a tower gets a cube
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const sg = el.closest && el.closest('[data-sign]'), t = el.closest && el.closest('[data-tw]');
      if (sg) { const on = ctx.shown('s'); return ctx.act(() => { s.rev.s = !on; if (on) s.all = false; }); }
      if (t) { const k = t.dataset.tw; return ctx.act(() => { if (val(s[k]) >= 20) { ctx.toast('Up to 20 cubes in a tower'); return false; } s[k] = val(s[k]) + 1; s.sign = ''; }); }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-cube]'); return c ? { k: c.dataset.cube[0] } : null; },
        over: (ref, p) => { const to = p[0] > def.geo(ctx.s).xs ? 'b' : 'a'; return to === ref.k ? null : { text: 'Move a cube across', go: true }; },
        drop: (ref, p) => { const to = p[0] > def.geo(ctx.s).xs ? 'b' : 'a'; if (to === ref.k) return ctx.draw(); ctx.act(() => this.move(ctx, ref.k)); },
        noRing: () => true,
      });
    },
    signC(ctx) { const G = def.geo(ctx.s); return P2S(ctx, G.xs, G.sy); },
    topC(ctx, k) { const G = def.geo(ctx.s), n = val(ctx.s[k]), sz = Math.min(Q, 10 * Q / Math.max(10, n)); return P2S(ctx, k === 'a' ? G.xa : G.xb, G.base - (n - 0.5) * sz); },
    help: [
      { demo: 'tap', say: 'Pick <, > or = under the picture. The box turns green when it is right.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="sign"]')] }) },
      { demo: 'drag', say: 'Tap a tower to add a cube. Drag the top cube to the other tower.', show: ctx => towers(ctx.s) ? { pts: [def.topC(ctx, 'a'), def.topC(ctx, 'b')] } : { tap: true, pts: [def.signC(ctx)] } },
      { demo: 'step', say: 'Use Left and Right − and + to change the numbers.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="a"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap the box in the middle to see the right sign.', show: ctx => ({ tap: true, pts: [def.signC(ctx)] }) },
    ],
    tips: ['Ask "Which is greater? How do you know?" The towers show it; then pick the sign.',
      'Say the whole sentence: "6 is less than 9". It shows under the picture when the sign is right.',
      'Drag a cube across to make the towers equal: what do you notice?'],
    coach: [
      { at: ctx => { const p = def.signC(ctx); return p && { left: p[0] - 40, top: p[1] - 40, right: p[0] + 40, bottom: p[1] + 40, width: 80, height: 80 }; }, say: 'Pick <, > or = under the picture. Tap the box to see the right sign.', side: 'right' },
      HELPBTN],
    right, towers,
  };
  TK.define(def);
})();
