/* Kit tool: compare (Compare with <, > or =). Key and set-up keys as before: { k: 'compare', a, b, towers: false }.
   a and b may be whole numbers, decimals ("0.45"), fractions ("3/8") or big numbers ("7,050"); whole numbers up to 20 also show
   as cube towers (towers: false hides them). Gestures: tap the box in the middle -> bubble with the 3 signs (< > =); tap a
   tower -> bubble (add / take a cube, move a cube across, colour); drag the top cube of a tower to the other tower;
   tap a number to change it. The header holds a · sign (the answer, ? until shown) · b. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, NS, P2S, R2S, elC, HELPBTN, size, parseNum, esc } = TK.util;
  const W = 840, Q = 30, BASE = 340;
  const val = x => { const v = parseNum(typeof x === 'string' ? x.replace(/,/g, '') : x); return Number.isFinite(v) ? v : NaN; };
  const right = s => { const a = val(s.a), b = val(s.b); return !Number.isFinite(a) || !Number.isFinite(b) ? '' : Math.abs(a - b) < 1e-9 ? '=' : a < b ? '<' : '>'; };
  const small = x => { const v = val(x); return Number.isInteger(v) && v >= 0 && v <= 20 && !/[./]/.test(String(x)); };
  const towers = s => s.tw && small(s.a) && small(s.b);
  const WORD = { '<': 'is less than', '>': 'is greater than', '=': 'is equal to' };
  const def = {
    key: 'compare', title: 'Compare', icon: '⚖', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-compare',
    winW: (ctx, AW) => Math.min(AW * 0.5, 640),
    init(cfg) { return { a: cfg.a != null ? cfg.a : 7, b: cfg.b != null ? cfg.b : 5, sign: '', tw: cfg.towers !== false, rev: { a: true, b: true } }; },
    read(ctx) { const s = ctx.s; return [{ k: 'a', label: 'Left', val: String(s.a) }, { k: 's', label: 'Sign', val: right(s) || '?' }, { k: 'b', label: 'Right', val: String(s.b) }]; },
    edit: { a: ctx => def.numEd(ctx, 'a'), b: ctx => def.numEd(ctx, 'b') },
    numEd: (ctx, k) => ({ title: k === 'a' ? 'The left number' : 'The right number', value: '', dot: true, text: true, ok: x => { if (!Number.isFinite(val(x))) return false; ctx.s[k] = /^\d+$/.test(x) ? +x : x; ctx.s.sign = ''; } }),
    extras(ctx) { return towers({ tw: true, a: ctx.s.a, b: ctx.s.b }) ? `<div class="wy-seg" role="group" aria-label="Towers"><button type="button" data-tw="1" aria-pressed="${!!ctx.s.tw}" title="Cube towers" aria-label="Cube towers">${TK.util.icon('towers')}<span>Towers</span></button></div>` : ''; },
    headClick(ctx, b) { if (b.dataset.tw) ctx.act(() => { ctx.s.tw = !ctx.s.tw; }); },
    note(ctx) { const s = ctx.s, r = right(s); return s.sign && s.sign === r ? `<span class="w2-big">${esc(String(s.a))} ${WORD[r]} ${esc(String(s.b))}</span>` : ''; },
    summary: ctx => { const s = ctx.s; return { a: s.a, b: s.b, sign: s.sign, right: right(s), towers: towers(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    geoH: s => towers(s) ? 470 : 280,
    draw(ctx) {
      const { s, v } = ctx, T = towers(s), H = this.geoH(s), sel = ctx.sel || {}, ny = T ? BASE + 70 : 140;
      let g = '';
      if (T) [['a', 180, '#e5484d'], ['b', 660, '#3b7dd8']].forEach(([k, cx, c0]) => {
        const n = val(s[k]), sz = Math.min(Q, 300 / Math.max(10, n)), c = s.col['t' + k] || c0;
        const top = Math.max(10, BASE - n * sz - 16);
        g += `<g data-tw="${k}"><rect class="w2-hit${sel.tw === k ? ' sel' : ''}" x="${cx - 60}" y="${top}" width="120" height="${BASE + 12 - top}" rx="14"/>`;
        for (let i = 0; i < n; i++) g += `<rect class="cu-c" data-cube="${k}${i}" x="${cx - 26}" y="${BASE - (i + 1) * sz}" width="52" height="${sz}" style="fill:${c}"/>`;
        g += `<line class="cu-base" x1="${cx - 44}" x2="${cx + 44}" y1="${BASE + 3}" y2="${BASE + 3}"/></g>`;
      });
      [['a', 180], ['b', 660]].forEach(([k, cx]) => { const t = String(s[k]); g += `<g data-num="${k}"><rect class="w2-hit" x="${cx - 150}" y="${ny - 48}" width="300" height="96" rx="14"/>${W2.qbox(cx, ny, Math.max(120, t.length * 40 + 30), 90, k, true, t, t.length > 5 ? 48 : 72).replace('class="w2-q on ', 'class="w2-q on cp-n ')}</g>`; });
      const sg = s.sign, ok = sg && sg === right(s);
      g += `<g data-sign="1"><rect class="cp-box${sg ? (ok ? ' ok' : ' no') : ''}${sel.sign ? ' hi' : ''}" x="${W / 2 - 66}" y="${ny - 66}" width="132" height="132" rx="18"/>` +
        `<text class="cp-sign" x="${W / 2}" y="${ny + 4}" font-size="90" text-anchor="middle" dominant-baseline="middle"${sg ? '' : ' style="fill:var(--q)"'}>${sg || '?'}</text></g>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Compare ${esc(String(s.a))} and ${esc(String(s.b))}">${g}</svg>`;
      size(ctx, W, H);
    },
    choose(ctx, sg) {
      const s = ctx.s, r = right(s); s.sign = sg;
      ctx.toast(sg === r ? `Yes: ${s.a} ${WORD[sg]} ${s.b}` : 'Look again: which one is bigger?');
    },
    move(ctx, from) { const s = ctx.s, to = from === 'a' ? 'b' : 'a'; if (!(val(s[from]) > 0)) { ctx.toast('That tower has no cubes'); return false; } if (val(s[to]) >= 20) { ctx.toast('Up to 20 cubes in a tower'); return false; } s[from] = val(s[from]) - 1; s[to] = val(s[to]) + 1; s.sign = ''; },
    parts: '[data-tw], [data-sign], [data-num]',
    partLabel: (ctx, el) => el.dataset.tw ? (el.dataset.tw === 'a' ? 'The left tower' : 'The right tower') : el.dataset.sign ? 'The sign box' : (el.dataset.num === 'a' ? 'The left number' : 'The right number'),
    part(ctx, el) { const t = el.closest && el.closest('.wyt [data-tw]'); return t ? 't' + t.dataset.tw : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^t[ab]$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    signActs(ctx) {
      const s = ctx.s; ctx.sel = { sign: true };
      return { title: `${s.a}  ?  ${s.b}`, acts: ['<', '>', '='].map((sg, i) => ({ id: sg === '<' ? 'lt' : sg === '>' ? 'gt' : 'eq', ic: 'check', label: `${sg}   ${WORD[sg]}`, hint: `${s.a} ${WORD[sg]} ${s.b}`, pri: s.sign === sg, close: true, run: () => this.choose(ctx, sg) })) };
    },
    towerActs(ctx, k) {
      const s = ctx.s, n = val(s[k]); ctx.sel = { tw: k };
      return { title: (k === 'a' ? 'Left' : 'Right') + ' tower: ' + W2.plural(n, 'cube'), acts: [
        { id: 'add', ic: 'plus', label: 'Add a cube', hint: 'The number grows by 1', pri: true, dis: n >= 20, why: 'Up to 20 cubes in a tower', run: () => { s[k] = n + 1; s.sign = ''; } },
        { id: 'sub', ic: 'minus', label: 'Take a cube', hint: 'The number gets 1 smaller', dis: n <= 0, why: 'That tower has no cubes', run: () => { s[k] = n - 1; s.sign = ''; } },
        { id: 'move', ic: 'next', label: 'Move a cube across', hint: 'Or drag the top cube to the other tower', dis: n <= 0, why: 'That tower has no cubes', run: () => this.move(ctx, k) },
        W2.colAct(() => s.col['t' + k] || null, c => this.setCol(ctx, 't' + k, c), 'Colour this tower')] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const sg = el.closest && el.closest('[data-sign]'), t = el.closest && el.closest('[data-tw]'), nm = el.closest && el.closest('[data-num]');
      if (sg) { ctx.sel = { sign: true }; ctx.draw(); return ctx.bubble(at, () => this.signActs(ctx)); }
      if (nm) { const b = ctx.v.vals.querySelector(`[data-k="${nm.dataset.num}"]`); if (b) b.click(); return; }
      if (t) { const k = t.dataset.tw; ctx.sel = { tw: k }; ctx.draw(); return ctx.bubble(at, () => this.towerActs(ctx, k)); }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-cube]'); return c ? { k: c.dataset.cube[0] } : null; },
        over: (ref, p) => { const to = p[0] > W / 2 ? 'b' : 'a'; return to === ref.k ? null : { text: 'Move a cube across', go: true }; },
        drop: (ref, p) => { const to = p[0] > W / 2 ? 'b' : 'a'; if (to === ref.k) return ctx.draw(); ctx.act(() => this.move(ctx, ref.k)); },
        noRing: () => true,
      });
    },
    signC(ctx) { const ny = towers(ctx.s) ? BASE + 70 : 140; return P2S(ctx, W / 2, ny); },
    topC(ctx, k) { const n = val(ctx.s[k]), sz = Math.min(Q, 300 / Math.max(10, n)); return P2S(ctx, k === 'a' ? 180 : 660, BASE - (n - 0.5) * sz); },
    help: [
      { demo: 'tap', say: 'Tap the box in the middle and pick <, > or =.', show: ctx => ({ tap: true, pts: [def.signC(ctx)] }) },
      { demo: 'drag', say: 'Drag the top cube to the other tower.', show: ctx => towers(ctx.s) ? { pts: [def.topC(ctx, 'a'), def.topC(ctx, 'b')] } : { tap: true, pts: [def.signC(ctx)] } },
      { demo: 'field', say: 'Tap a number to change it. Tap the ? to see the sign.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="s"]')] }) },
    ],
    tips: ['Ask "Which is greater? How do you know?" The towers show it; then pick the sign.',
      'Say the whole sentence: "6 is less than 9". The note under the header writes it when the sign is right.',
      'Move a cube across to make the towers equal: what do you notice?'],
    coach: [
      { at: ctx => { const p = def.signC(ctx); return p && { left: p[0] - 40, top: p[1] - 40, right: p[0] + 40, bottom: p[1] + 40, width: 80, height: 80 }; }, say: 'Tap the box to pick <, > or =.', side: 'right' },
      HELPBTN],
    right, towers,
  };
  TK.define(def);
})();
