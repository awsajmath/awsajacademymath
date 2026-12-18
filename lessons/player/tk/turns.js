/* Kit tool: turns and directions. Key and set-up keys as before: { k: 'turns', start: 'up' | 'right' | 'north' | 90 ..., turn: 'quarter' |
   'half' | 'three-quarter' | 'full' | 1-8, dir: 'clockwise' | 'counterclockwise' | 'anticlockwise', end: true (already turned),
   hide: true (the turn's name is ? until shown; with end, only the start shows until then), around: [4 things: up, right, down, left], char: 'arrow' | 'bot' | 'teddy' ...,
   ways: 'clockwise' (no counterclockwise), anti }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap the picture = a quarter turn clockwise; tap a dot on the circle
   = turn clockwise to face it; drag the picture round = turn it (it settles on a quarter turn). Under the picture: Show the
   turn (when the problem has one), Quarter turn clockwise, Quarter turn counterclockwise; with hide, the turn's name (a ?).
   Behind the gear: Half turn, Back to the start, Start facing up | right | down | left. Show steps: where it starts, then one
   quarter turn a step, the dot it faces lit, then the turn's name. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { esc, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const RT = 205;
  // the drawing just big enough for the ring, its dots and the things around it (no wide empty margin)
  function geo(s) {
    let px = RT + 40, py = RT + 40; const I = (window.AwsajTools2 || {}).ICON || {};
    (s.around || []).forEach((w, i) => { if (!w) return; const pic = !!I[String(w).toLowerCase()], hw = pic ? 40 : Math.max(100, w.length * 21 + 30) / 2, hh = pic ? 40 : 29;
      if (i % 2) px = Math.max(px, RT + 66 + hw + 4); else py = Math.max(py, RT + 66 + hh + 4); });
    return { W: 2 * px, H: 2 * py, CX: px, CY: py };
  }
  const DIRS = ['up', 'right', 'down', 'left'];
  const T2 = () => W4.T2();
  const pt = (G, deg, r) => [G.CX + r * Math.sin(deg * Math.PI / 180), G.CY - r * Math.cos(deg * Math.PI / 180)];
  const head = s => ((Math.round(s.ang / 90) % 4) + 4) % 4;
  const word = (s, h) => { const a = s.around[h]; return a ? 'the ' + a : DIRS[h]; };
  const way = (s, cw) => cw ? 'clockwise' : (s.anti ? 'anticlockwise' : 'counterclockwise');
  const tName = q => (T2().turnName ? T2().turnName(q) : q + ' quarter turns');
  const turnTxt = s => s.last ? (s.last.q ? tName(s.last.q) + ' ' + way(s, s.last.cw) : 'no turn') : 'no turn yet';
  // the problem's turn is done (the picture faces where the turn ends)
  const endAng = s => s.start * 90 + (s.cw ? 1 : -1) * s.q * 90;
  const def = {
    key: 'turns', title: 'Turns', icon: '↻', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-turns',
    winW: (ctx, AW) => Math.min(AW * 0.55, 640),
    init(cfg) {
      const t = T2(), start = t.dirOf ? t.dirOf(cfg.start, 0) : 0, q = t.quarters ? t.quarters(cfg.turn) : 0, cw = !/counter|anti|ccw|left/i.test(String(cfg.dir || ''));
      const s = { start, ang: start * 90, last: null, q, cw, ghost: true, hide: !!cfg.hide, char: String(cfg.char || 'arrow'), around: Array.isArray(cfg.around) ? cfg.around.slice(0, 4).map(x => x ? String(x) : '') : [],
        anti: /anti/i.test(String(cfg.dir || '')) || !!cfg.anti, ccw: cfg.ways !== 'clockwise' && cfg.ways !== false, rev: {} };
      while (s.around.length < 4) s.around.push('');
      // end: the turn already done; with hide the turn is the answer, so only the start shows until the last step or Show
      // answer (tool audit 18 Dec: the end arrow and arc gave the quarter turn away)
      if (q && cfg.end && !s.hide) { s.last = { q, cw, from: s.ang }; s.ang += (cw ? 1 : -1) * q * 90; }
      if (!s.hide) s.rev.t = true;
      return s;
    },
    // where it starts, where it faces and the turn (its arrow) are on the picture: the turn's name is a reading only when
    // the problem hides it (a ? to show)
    read(ctx) { const s = ctx.s, v = !s.last && s.q ? tName(s.q) + ' ' + way(s, s.cw) : turnTxt(s); return s.hide ? [{ k: 't', label: 'The turn', val: v, html: `<span style="color:var(--dm-blue)">${esc(v)}</span>` }] : []; },
    // a problem with a turn has an answer (where it faces after the turn, or the turn's name)
    hasAnswer: ctx => !!ctx.s.q,
    controls(ctx) {
      const s = ctx.s;
      return [
        s.q ? { t: 'btn', k: 'play', label: 'Show the turn', ic: 'play', pri: true, run: () => { s.ang = s.start * 90; s.last = null; return def.turn(ctx, s.q, s.cw); } } : null,
        { t: 'btn', k: 'cw', label: 'Quarter turn clockwise', html: '¼ turn ↻', run: () => def.turn(ctx, 1, true) },
        s.ccw ? { t: 'btn', k: 'ccw', label: 'Quarter turn ' + way(s, false), html: '¼ turn ↺', run: () => def.turn(ctx, 1, false) } : null,
        { t: 'btn', k: 'half', label: 'Half turn', ic: 'reset', opt: true, run: () => def.turn(ctx, 2, true) },
        { t: 'btn', k: 'back', label: 'Back to the start', ic: 'undo', opt: true, dis: s.ang === s.start * 90 && !s.last, why: 'It is at the start', run: () => { s.ang = s.start * 90; s.last = null; } },
        { t: 'seg', k: 'start', label: 'Start facing', val: s.start, opt: true, opts: DIRS.map((d, i) => [i, s.around[i] ? esc(s.around[i]) : d]), pick: v => { s.start = +v; s.ang = s.start * 90; s.last = null; } },
      ];
    },
    // what the model shows (tools_touch_test): where it started, where it faces, the turn's name when shown
    shows(ctx) { const s = ctx.s, out = [word(s, s.start), word(s, head(s))]; if (s.last && ctx.shown('t')) out.push(turnTxt(s)); return out; },
    // Show steps (Tim, 4 Dec): where it starts (its dot lit), then one quarter turn a step, the dot it now faces lit with the
    // turns so far ("2 quarter turns: it faces the board"); the last step names the turn
    steps(ctx) {
      const s = ctx.s; if (!s.q) return [];
      const dot = h => `[data-mark="${((h % 4) + 4) % 4}"] .w4-tdot`, nm = `a ${tName(s.q)} ${way(s, s.cw)}`, d = s.cw ? 1 : -1, out = [];
      const done = s.ang === endAng(s) && s.last;
      out.push({ say: `It ${done ? 'started' : 'starts'} facing ${word(s, s.start)}`, run: S => { S.ghost = true; if (!done) { S.ang = S.start * 90; S.last = null; } }, hi: dot(s.start) });
      for (let k = 1; k <= Math.min(s.q, 8); k++) {
        const kk = k, h = s.start + d * k, last = k === Math.min(s.q, 8);
        out.push({ say: `${k === 1 ? `1 quarter turn ${way(s, s.cw)}` : `${k} quarter turns`}: it faces ${word(s, ((h % 4) + 4) % 4)}${last ? `. That is ${nm}` : ''}`,
          run: S => { S.ghost = true; S.last = { q: last ? S.q : kk, cw: S.cw, from: S.start * 90 }; S.ang = last ? endAng(S) : S.start * 90 + d * kk * 90; if (last) S.rev.t = true; }, hi: dot(h) });
      }
      return out;
    },
    summary: ctx => { const s = ctx.s; return { start: s.start, ang: s.ang, faces: DIRS[head(s)], last: s.last ? { q: s.last.q, cw: s.last.cw } : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    charG(ctx, G, ang, ghost) {
      const s = ctx.s, f = T2().charSVG, sz = s.char === 'arrow' ? 130 : 220, c = ghost ? '#9aa5b1' : s.col.c || undefined;
      return `<g class="${ghost ? 'w4-ghost' : 'w4-char'} w2-pic"${ghost ? '' : ' data-char="1"'} transform="translate(${G.CX} ${G.CY}) rotate(${ang})">${ghost ? '' : '<circle class="w2-hit" r="130"/>'}${f ? f(s.char, sz, c) : ''}</g>`;
    },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || {}, an = ctx._anim;
      let g = `<circle class="w4-ring" cx="${G.CX}" cy="${G.CY}" r="${RT}"/>`;
      for (let i = 0; i < 4; i++) { const [x, y] = pt(G, i * 90, RT); g += `<g data-mark="${i}"><circle class="w2-hit" cx="${x}" cy="${y}" r="36"/><circle class="w4-tdot${sel.mark === i ? ' hi' : ''}" cx="${x}" cy="${y}" r="16"/></g>`; }
      s.around.forEach((w, i) => {
        if (!w) return; const [x, y] = pt(G, i * 90, RT + 66), k = w.toLowerCase(), I = (T2().ICON || {});
        if (I[k]) { g += W2.pic(k, W2.COLN[W2.KIND_COL[k] || 'red'], x - 40, y - 40, 80); return; }
        const wd = Math.max(100, w.length * 21 + 30); g += `<rect class="w4-keybox" x="${x - wd / 2}" y="${y - 29}" width="${wd}" height="58" rx="12"/>` + W4.txt(x, y, w, 34);
      });
      if (s.last && s.last.q && !an) { const a0 = s.last.from, a1 = a0 + (s.last.cw ? 1 : -1) * s.last.q * 90;
        g += W4.arcArrow(G.CX, G.CY, 160, a0 + (s.last.cw ? 6 : -6), a1, { cls: s.last.cw ? '' : 'neg', w: 9 }); }
      if (s.ghost) g += this.charG(ctx, G, s.start * 90, true);
      g += this.charG(ctx, G, an ? an.from : s.ang, false);
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="It faces ${esc(word(s, head(s)))}">${g}</svg>`;
      size(ctx, G.W, G.H);
      if (an) { const c = v.box.querySelector('[data-char]'), t0 = performance.now(), dur = an.ms;
        const step = t => { const k = Math.min(1, (t - t0) / dur), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; if (!c.isConnected) return; c.setAttribute('transform', `translate(${G.CX} ${G.CY}) rotate(${an.from + (an.to - an.from) * e})`); if (k < 1) requestAnimationFrame(step); else { ctx._anim = null; ctx.draw(); } };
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
    // a tap acts at once (no pop-up): the picture makes a quarter turn clockwise; a dot: turn clockwise to face it
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const m = el.closest && el.closest('[data-mark]'), c = el.closest && el.closest('[data-char]');
      if (m) { const i = +m.dataset.mark, d = ((i - head(s)) % 4 + 4) % 4; if (!d) { ctx.toast('It faces ' + word(s, i) + ' now'); return; } return ctx.act(() => this.turn(ctx, d, true)); }
      if (c) return ctx.act(() => this.turn(ctx, 1, true));
    },
    mount(ctx) {
      const A = p => { const G = geo(ctx.s); return Math.atan2(p[0] - G.CX, G.CY - p[1]) * 180 / Math.PI; };
      W1.gestures(ctx, {
        // the picture, or anywhere on its ring (a big target on the board), turns it
        grab: el => el.closest && (el.closest('[data-char]') || (el.classList && el.classList.contains('w4-ring'))) ? { a0: ctx.s.ang, acc: 0 } : null,
        over: (ref, p) => { const a = A(p), G = geo(ctx.s); if (ref.prev == null) ref.prev = a; let da = a - ref.prev; if (da > 180) da -= 360; if (da < -180) da += 360; ref.prev = a; ref.acc += da;
          const c = ctx.v.box.querySelector('[data-char]'); if (c) c.setAttribute('transform', `translate(${G.CX} ${G.CY}) rotate(${ref.a0 + ref.acc})`);
          const q = Math.round(ref.acc / 90); return q ? { text: tName(Math.abs(q)) + ' ' + way(ctx.s, q > 0), go: true } : { text: 'Turn it round' }; },
        drop: ref => { const q = Math.round(ref.acc / 90); if (!q) return ctx.draw(); ctx.act(() => { const s = ctx.s; if (q < 0 && !s.ccw) { ctx.toast('This problem turns clockwise only'); return false; } s.ang = ref.a0 + q * 90; s.last = { q: Math.abs(q), cw: q > 0, from: ref.a0 }; if (s.hide) s.rev.t = false; }); },
        noRing: () => true,
      });
    },
    markC(ctx, i) { const G = geo(ctx.s), [x, y] = pt(G, i * 90, RT); return P2S(ctx, x, y); },
    charC(ctx, deg = 0, r = 80) { const G = geo(ctx.s), [x, y] = pt(G, ctx.s.ang + deg, r); return P2S(ctx, x, y); },
    help: [
      { demo: 'drag', say: 'Drag the picture round. It stops on a quarter turn.', show: ctx => ({ pts: [def.charC(ctx, 0), def.charC(ctx, 45), def.charC(ctx, 90)] }) },
      { demo: 'tap', say: 'Tap a dot on the circle to turn clockwise and face it.', show: ctx => ({ tap: true, pts: [def.markC(ctx, (head(ctx.s) + 1) % 4)] }) },
      { demo: 'tap', say: 'Tap the picture for a quarter turn clockwise. The buttons under it turn it either way.', show: ctx => { const G = geo(ctx.s); return { tap: true, pts: [P2S(ctx, G.CX, G.CY), elC(ctx, '[data-cc="cw"]')] }; } },
      { demo: 'field', say: 'Say the turn. Tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="t"]')] }) },
    ],
    tips: ['Ask "Which way will it face after a quarter turn clockwise?" before turning.',
      'The gray picture shows where it started; the blue arrow shows the turn (purple the other way).',
      'Put things around the circle (around) to say "It faces the door".',
      'Hide the turn name so students name the turn from the start and end.',
      'The gear has Half turn, Back to the start and where it starts facing.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.CX - 90, G.CY - 150, 180, 240); }, say: 'Tap or drag the picture to turn it.', side: 'right' },
      { at: ctx => { const p = def.markC(ctx, 1); return { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Tap a dot to turn and face it.', side: 'right' },
      HELPBTN],
    head,
  };
  TK.define(def);
})();
