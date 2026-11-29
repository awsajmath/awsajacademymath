/* Kit tool: turns and directions. Key and set-up keys as before: { k: 'turns', start: 'up' | 'right' | 'north' | 90 ..., turn: 'quarter' |
   'half' | 'three-quarter' | 'full' | 1-8, dir: 'clockwise' | 'counterclockwise' | 'anticlockwise', end: true (already turned),
   hide: true (the turn's name is ? until shown), around: [4 things: up, right, down, left], char: 'arrow' | 'bot' | 'teddy' ...,
   ways: 'clockwise' (no counterclockwise), anti }. Gestures: drag the picture round (it settles on a quarter turn); tap a dot on
   the circle -> bubble (turn clockwise / counterclockwise to face it); tap the picture -> bubble (quarter, half turn, back to
   start). Header: start · the turn (? when hide) · it faces. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { esc, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const W = 700, H = 600, CX = 350, CY = 300, RT = 205;
  const DIRS = ['up', 'right', 'down', 'left'];
  const T2 = () => W4.T2();
  const pt = (deg, r) => [CX + r * Math.sin(deg * Math.PI / 180), CY - r * Math.cos(deg * Math.PI / 180)];
  const head = s => ((Math.round(s.ang / 90) % 4) + 4) % 4;
  const word = (s, h) => { const a = s.around[h]; return a ? 'the ' + a : DIRS[h]; };
  const way = (s, cw) => cw ? 'clockwise' : (s.anti ? 'anticlockwise' : 'counterclockwise');
  const tName = q => (T2().turnName ? T2().turnName(q) : q + ' quarter turns');
  const turnTxt = s => s.last ? (s.last.q ? tName(s.last.q) + ' ' + way(s, s.last.cw) : 'no turn') : 'not turned yet';
  const def = {
    key: 'turns', title: 'Turns', icon: '↻', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-turns',
    winW: (ctx, AW) => Math.min(AW * 0.55, 640),
    init(cfg) {
      const t = T2(), start = t.dirOf ? t.dirOf(cfg.start, 0) : 0, q = t.quarters ? t.quarters(cfg.turn) : 0, cw = !/counter|anti|ccw|left/i.test(String(cfg.dir || ''));
      const s = { start, ang: start * 90, last: null, q, cw, ghost: true, hide: !!cfg.hide, char: String(cfg.char || 'arrow'), around: Array.isArray(cfg.around) ? cfg.around.slice(0, 4).map(x => x ? String(x) : '') : [],
        anti: /anti/i.test(String(cfg.dir || '')) || !!cfg.anti, ccw: cfg.ways !== 'clockwise' && cfg.ways !== false, rev: { s: true, f: true } };
      while (s.around.length < 4) s.around.push('');
      if (q && cfg.end) { s.last = { q, cw, from: s.ang }; s.ang += (cw ? 1 : -1) * q * 90; }
      if (!s.hide) s.rev.t = true;
      return s;
    },
    read(ctx) { const s = ctx.s; return [{ k: 's', label: 'Start', val: word(s, s.start), small: true }, { k: 'f', label: 'It faces', val: word(s, head(s)), small: true }, { k: 't', label: 'The turn', val: turnTxt(s), big: true }]; },
    edit: { s: ctx => ({ title: 'Start facing', value: String(ctx.s.start), choice: DIRS.map((d, i) => [String(i), d]), ok: v => { const s = ctx.s; s.start = +v; s.ang = s.start * 90; s.last = null; } }) },
    extras(ctx) { return ctx.s.q ? `<button type="button" class="wy-tb w4-next" data-play="1" title="Show the turn" aria-label="Show the turn">${TK.util.icon('play')}<span>Show the turn</span></button>` : ''; },
    headClick(ctx, b) { if (b.dataset.play) ctx.act(() => { const s = ctx.s; s.ang = s.start * 90; def.turn(ctx, s.q, s.cw); }); },
    note(ctx) { const s = ctx.s; if (!s.last || !ctx.shown('f')) return ''; const n = ((Math.round((s.ang - s.start * 90) / 90) % 4) + 4) % 4; return `<span>From the start: <b>${n === 0 ? 'back where it started' : 'a ' + esc(tName(n)) + ' clockwise'}</b></span>`; },
    summary: ctx => { const s = ctx.s; return { start: s.start, ang: s.ang, faces: DIRS[head(s)], last: s.last ? { q: s.last.q, cw: s.last.cw } : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    charG(ctx, ang, ghost) {
      const s = ctx.s, f = T2().charSVG, sz = s.char === 'arrow' ? 120 : 190, c = ghost ? '#9aa5b1' : s.col.c || undefined;
      return `<g class="${ghost ? 'w4-ghost' : 'w4-char'} w2-pic"${ghost ? '' : ' data-char="1"'} transform="translate(${CX} ${CY}) rotate(${ang})">${ghost ? '' : '<circle class="w2-hit" r="120"/>'}${f ? f(s.char, sz, c) : ''}</g>`;
    },
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, an = ctx._anim;
      let g = `<circle class="w4-ring" cx="${CX}" cy="${CY}" r="${RT}"/>`;
      for (let i = 0; i < 4; i++) { const [x, y] = pt(i * 90, RT); g += `<g data-mark="${i}"><circle class="w2-hit" cx="${x}" cy="${y}" r="34"/><circle class="w4-tdot${sel.mark === i ? ' hi' : ''}" cx="${x}" cy="${y}" r="14"/></g>`; }
      s.around.forEach((w, i) => {
        if (!w) return; const [x, y] = pt(i * 90, RT + 62), k = w.toLowerCase(), I = (T2().ICON || {});
        if (I[k]) { g += W2.pic(k, W2.COLN[W2.KIND_COL[k] || 'red'], x - 34, y - 34, 68); return; }
        const wd = Math.max(90, w.length * 15 + 26); g += `<rect class="w4-keybox" x="${x - wd / 2}" y="${y - 22}" width="${wd}" height="44" rx="10"/>` + W4.txt(x, y, w, 24);
      });
      if (s.last && s.last.q && !an) { const a0 = s.last.from, a1 = a0 + (s.last.cw ? 1 : -1) * s.last.q * 90;
        g += W4.arcArrow(CX, CY, 150, a0 + (s.last.cw ? 6 : -6), a1, { cls: s.last.cw ? '' : 'neg', w: 8 }); }
      if (s.ghost) g += this.charG(ctx, s.start * 90, true);
      g += this.charG(ctx, an ? an.from : s.ang, false);
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="It faces ${esc(word(s, head(s)))}">${g}</svg>`;
      size(ctx, W, H);
      if (an) { const c = v.box.querySelector('[data-char]'), t0 = performance.now(), dur = an.ms;
        const step = t => { const k = Math.min(1, (t - t0) / dur), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; if (!c.isConnected) return; c.setAttribute('transform', `translate(${CX} ${CY}) rotate(${an.from + (an.to - an.from) * e})`); if (k < 1) requestAnimationFrame(step); else { ctx._anim = null; ctx.draw(); } };
        requestAnimationFrame(step); }
    },
    turn(ctx, q, cw) {
      const s = ctx.s, from = s.ang; if (!cw && !s.ccw) { ctx.toast('This problem turns clockwise only'); return false; }
      s.ang += (cw ? 1 : -1) * q * 90; s.last = { q, cw, from }; if (s.hide) s.rev.t = false;
      ctx._anim = { from, to: s.ang, ms: 350 + q * 200 };
    },
    parts: '[data-char], [data-mark]',
    partLabel: (ctx, el) => el.dataset.char ? 'The picture' : 'The dot ' + DIRS[+el.dataset.mark],
    part(ctx, el) { return el.closest && el.closest('.wyt [data-char]') ? 'c' : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (id !== 'c') return; if (c) ctx.s.col.c = c; else delete ctx.s.col.c; },
    markActs(ctx, i) {
      const s = ctx.s, h = head(s), d = ((i - h) % 4 + 4) % 4; ctx.sel = { mark: i };
      if (!d) return { title: 'It faces ' + word(s, i), acts: [
        { id: 'full', ic: 'reset', label: 'Full turn clockwise', hint: 'All the way round', pri: true, run: () => this.turn(ctx, 4, true) },
        { id: 'fullc', ic: 'reset', label: 'Full turn ' + way(s, false), hint: 'All the way round the other way', dis: !s.ccw, why: 'This problem turns clockwise only', run: () => this.turn(ctx, 4, false) }] };
      return { title: 'Turn to face ' + word(s, i), acts: [
        { id: 'cw', ic: 'next', label: tName(d) + ' clockwise', hint: 'Or drag the picture round', pri: true, run: () => this.turn(ctx, d, true) },
        { id: 'ccw', ic: 'back', label: tName(4 - d) + ' ' + way(s, false), hint: 'The other way round', dis: !s.ccw, why: 'This problem turns clockwise only', run: () => this.turn(ctx, 4 - d, false) }] };
    },
    charActs(ctx) {
      const s = ctx.s; ctx.sel = null;
      return { title: 'It faces ' + word(s, head(s)), acts: [
        { id: 'q', ic: 'next', label: 'Quarter turn clockwise', hint: 'Or drag it round', pri: true, run: () => this.turn(ctx, 1, true) },
        { id: 'h', ic: 'reset', label: 'Half turn', hint: 'Turn it to face the other way', run: () => this.turn(ctx, 2, true) },
        { id: 'qc', ic: 'back', label: 'Quarter turn ' + way(s, false), hint: 'Or drag it the other way', dis: !s.ccw, why: 'This problem turns clockwise only', run: () => this.turn(ctx, 1, false) },
        { id: 'back', ic: 'undo', label: 'Back to the start', hint: 'Face ' + word(s, s.start) + ' again', dis: s.ang === s.start * 90 && !s.last, why: 'It is at the start', run: () => { s.ang = s.start * 90; s.last = null; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const m = el.closest && el.closest('[data-mark]'), c = el.closest && el.closest('[data-char]');
      if (m) { const i = +m.dataset.mark; ctx.sel = { mark: i }; ctx.draw(); return ctx.bubble(at, () => this.markActs(ctx, i)); }
      if (c) return ctx.bubble(at, () => this.charActs(ctx));
    },
    mount(ctx) {
      const A = p => Math.atan2(p[0] - CX, CY - p[1]) * 180 / Math.PI;
      W1.gestures(ctx, {
        // the picture, or anywhere on its ring (a big target on the board), turns it
        grab: el => el.closest && (el.closest('[data-char]') || (el.classList && el.classList.contains('w4-ring'))) ? { a0: ctx.s.ang, acc: 0 } : null,
        over: (ref, p) => { const a = A(p); if (ref.prev == null) ref.prev = a; let da = a - ref.prev; if (da > 180) da -= 360; if (da < -180) da += 360; ref.prev = a; ref.acc += da;
          const c = ctx.v.box.querySelector('[data-char]'); if (c) c.setAttribute('transform', `translate(${CX} ${CY}) rotate(${ref.a0 + ref.acc})`);
          const q = Math.round(ref.acc / 90); return q ? { text: tName(Math.abs(q)) + ' ' + way(ctx.s, q > 0), go: true } : { text: 'Turn it round' }; },
        drop: ref => { const q = Math.round(ref.acc / 90); if (!q) return ctx.draw(); ctx.act(() => { const s = ctx.s; if (q < 0 && !s.ccw) { ctx.toast('This problem turns clockwise only'); return false; } s.ang = ref.a0 + q * 90; s.last = { q: Math.abs(q), cw: q > 0, from: ref.a0 }; if (s.hide) s.rev.t = false; }); },
        noRing: () => true,
      });
    },
    markC(ctx, i) { const [x, y] = pt(i * 90, RT); return P2S(ctx, x, y); },
    charC(ctx, deg = 0, r = 80) { const [x, y] = pt(ctx.s.ang + deg, r); return P2S(ctx, x, y); },
    help: [
      { demo: 'drag', say: 'Drag the picture round. It stops on a quarter turn.', show: ctx => ({ pts: [def.charC(ctx, 0), def.charC(ctx, 45), def.charC(ctx, 90)] }) },
      { demo: 'tap', say: 'Tap a dot on the circle to turn and face it.', show: ctx => ({ tap: true, pts: [def.markC(ctx, (head(ctx.s) + 1) % 4)] }) },
      { demo: 'tap', say: 'Tap the picture for a quarter turn, a half turn or back to the start.', show: ctx => ({ tap: true, pts: [P2S(ctx, CX, CY)] }) },
      { demo: 'field', say: 'Say the turn. Tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="t"]')] }) },
    ],
    tips: ['Ask "Which way will it face after a quarter turn clockwise?" before turning.',
      'The grey picture shows where it started; the blue arrow shows the turn (purple the other way).',
      'Put things around the circle (around) to say "It faces the door".',
      'Hide the turn name so students name the turn from the start and end.'],
    coach: [
      { at: ctx => R2S(ctx, CX - 90, CY - 150, 180, 240), say: 'Drag the picture round to turn it.', side: 'right' },
      { at: ctx => { const p = def.markC(ctx, 1); return { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Tap a dot to turn and face it.', side: 'right' },
      HELPBTN],
    head,
  };
  TK.define(def);
})();
