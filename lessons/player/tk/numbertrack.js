/* Kit tool: numbertrack (Number track). Key and set-up keys as before: { k: 'numbertrack', from, to, hide: [values], marker, marks: [v] }.
   Squares from..to (from > to counts back; up to 120 squares), hidden squares show "?" (tap to show), the marker on `marker`
   (or marks[0]). Gestures: drag the marker along (its hops are drawn under the track and counted); tap a square -> bubble
   (hop here, hide / show, mark, colour); tap the marker -> bubble (1 more, 1 less, count hops from here); − / + at the top. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, HELPBTN, pt, size, fmt } = TK.util;
  const S = 86, X0 = 20, TOP = 60, BOT = 52;
  function geo(s) {
    const n = Math.abs(s.z - s.a) + 1, per = n <= 12 ? n : 10, rows = Math.ceil(n / per), RH = TOP + S + BOT;
    const W = Math.max(per, 5) * S + 2 * X0, H = rows * RH;
    const ox = (W - per * S) / 2;
    const at = v => { const k = (v - s.a) * s.dir; return [ox + (k % per) * S, TOP + Math.floor(k / per) * RH, Math.floor(k / per)]; };
    return { n, per, rows, RH, W, H, at };
  }
  const val = (s, k) => s.a + s.dir * k;
  const inT = (s, v) => v >= Math.min(s.a, s.z) && v <= Math.max(s.a, s.z);
  const def = {
    key: 'numbertrack', title: 'Number track', icon: '🔢', place: 'band', kit: 'Line', headH: 70, winId: 'p-numbertrack',
    init(cfg) {
      let a = int(cfg.from, 1), z = int(cfg.to, NaN); if (!Number.isFinite(z)) z = a + 9;
      const dir = z < a ? -1 : 1; z = a + dir * Math.min(Math.abs(z - a), 119);
      const lo = Math.min(a, z), hi = Math.max(a, z);
      const m0 = cfg.marker != null ? cfg.marker : Array.isArray(cfg.marks) ? cfg.marks[0] : cfg.marks;
      const mk = m0 != null && Number.isFinite(num(m0, NaN)) ? clamp(Math.round(num(m0, 0)), lo, hi) : null;
      const hid = W2.list(cfg.hide).map(x => int(x, NaN)).filter(Number.isFinite);
      return { a, z, dir, hid, mk, m0: mk, ring: [], rev: { m: true, h: true } };
    },
    fix(ctx) { const s = ctx.s; s.hid = s.hid || []; s.ring = s.ring || []; },
    read(ctx) {
      const s = ctx.s;
      return [{ k: 'm', label: 'Marker on', val: s.mk == null ? '–' : fmt(s.mk), big: true }, { k: 'h', label: 'Hops', val: s.mk == null || s.m0 == null ? '0' : String(Math.abs(s.mk - s.m0)), small: true }];
    },
    edit: {
      m: ctx => ({ title: `Put the marker on (${fmt(Math.min(ctx.s.a, ctx.s.z))} to ${fmt(Math.max(ctx.s.a, ctx.s.z))})`, value: ctx.s.mk == null ? '' : ctx.s.mk, neg: true, ok: v => Number.isInteger(v) && inT(ctx.s, v) ? void (ctx.s.mk = v, ctx.s.m0 == null && (ctx.s.m0 = v)) : false, bad: 'That number is not on the track' }),
    },
    settings: {
      a: ctx => ({ title: 'The track starts at', value: ctx.s.a, neg: true, ok: v => Number.isInteger(v) ? def.range(ctx.s, v, ctx.s.z) : false }),
      z: ctx => ({ title: 'The track ends at (up to 120 squares)', value: ctx.s.z, neg: true, ok: v => Number.isInteger(v) ? def.range(ctx.s, ctx.s.a, v) : false, bad: 'Up to 120 squares' }),
    },
    range(s, a, z) {
      if (a === z || Math.abs(z - a) > 119) return false;
      s.a = a; s.z = z; s.dir = z < a ? -1 : 1;
      if (s.mk != null && !inT(s, s.mk)) s.mk = null; if (s.m0 != null && !inT(s, s.m0)) s.m0 = s.mk;
      Object.keys(s.col).forEach(v => { if (!inT(s, +v)) delete s.col[v]; });
    },
    extras(ctx) {
      const s = ctx.s;
      return `<span class="wy-set">From <button type="button" data-f="a" aria-label="The track starts at ${fmt(s.a)}">${fmt(s.a)}</button> to <button type="button" data-f="z" aria-label="The track ends at ${fmt(s.z)}">${fmt(s.z)}</button></span>`;
    },
    answer(ctx, on) { /* 👁 shows every hidden square (ctx.shown('h' + v)) */ },
    summary: ctx => { const s = ctx.s; return { from: s.a, to: s.z, marker: s.mk, start: s.m0, hops: s.mk == null || s.m0 == null ? 0 : Math.abs(s.mk - s.m0), hidden: s.hid.filter(v => !ctx.shown('q' + v)), rings: s.ring.slice(), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || {};
      let g = '';
      for (let k = 0; k < G.n; k++) {
        const x = val(s, k), [bx, by] = G.at(x), hid = s.hid.includes(x) && !ctx.shown('q' + x), cc = s.col[x];
        const cls = 'nt-sq' + (x % 10 === 0 ? ' ten' : '') + (hid ? ' hid' : '') + (sel.v === x ? ' hi' : '') + (s.ring.includes(x) ? ' mk' : '');
        g += `<g data-v="${x}"><rect class="${cls}" x="${bx}" y="${by}" width="${S}" height="${S}"${cc && !hid ? ` style="fill:${cc}"` : ''}/>` +
          `<text x="${bx + S / 2}" y="${by + S / 2 + 1}" font-size="${Math.min(34, (S - 10) / (String(x).length * 0.6))}" text-anchor="middle" dominant-baseline="middle" font-weight="700" class="${hid ? 'hs-q' : 'w2-ink'}">${hid ? '?' : fmt(x)}</text></g>`;
        if (s.ring.includes(x)) g += `<circle cx="${bx + S / 2}" cy="${by + S / 2}" r="${S * 0.46}" fill="none" stroke="var(--mark)" stroke-width="5" pointer-events="none"/>`;
      }
      // the hops from the start to the marker: one arrow per square, under the track (same row only)
      if (s.mk != null && s.m0 != null && s.mk !== s.m0 && Math.abs(s.mk - s.m0) <= 40) {
        const st = s.mk > s.m0 ? 1 : -1, neg = st * s.dir < 0;
        for (let x = s.m0; x !== s.mk; x += st) {
          const [ax, ay, ar] = G.at(x), [cx, , cr] = G.at(x + st); if (ar !== cr) continue;
          const x1 = ax + S / 2, x2 = cx + S / 2, y = ay + S + 6, bend = (x2 > x1 ? 1 : -1) * 30;
          g += W2.arrow(x1 + (x2 > x1 ? 8 : -8), y, x2 - (x2 > x1 ? 8 : -8), y, { bend, head: 15, w: 4, cls: 'nt-hop' + (neg ? ' neg' : '') });
        }
      }
      if (s.mk != null) {
        const [bx, by] = G.at(s.mk), cx = bx + S / 2;
        g += `<g class="nt-mk${sel.mk ? ' sel' : ''}" data-mk="1"><rect class="w2-hit" x="${cx - 30}" y="${by - 58}" width="60" height="58" rx="12"/>` +
          `<path d="M${cx} ${by - 4} l-15 -24 h30 z"/><circle cx="${cx}" cy="${by - 38}" r="13"/></g>`;
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Number track from ${fmt(s.a)} to ${fmt(s.z)}">${g}</svg>`;
      size(ctx, G.W, G.H);
      W2.stepHead(ctx, 'Marker', '1 less: move the marker back', '1 more: move the marker on');
    },
    hop(ctx, x) { const s = ctx.s; if (!inT(s, x)) return false; if (s.mk === x) { ctx.toast('You are already there'); return false; } if (s.m0 == null || s.mk == null) s.m0 = s.mk == null ? x : s.mk; s.mk = x; },
    step(ctx, d) {
      const s = ctx.s; if (s.mk == null) { s.mk = s.m0 = s.a; return; }
      const x = s.mk + d; if (!inT(s, x)) { ctx.toast(d > 0 ? 'That is the biggest number on the track' : 'That is the smallest number on the track'); return false; } s.mk = x;
    },
    parts: '[data-v], [data-mk]',
    partLabel: (ctx, el) => el.dataset.mk ? 'The marker' : (ctx.s.hid.includes(+el.dataset.v) && !ctx.shown('q' + el.dataset.v) ? 'A hidden number' : 'Number ' + el.dataset.v),
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-v]'); return c ? 'v' + c.dataset.v : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const x = +id.slice(1); if (!inT(ctx.s, x)) return; if (c) ctx.s.col[x] = c; else delete ctx.s.col[x]; },
    sqActs(ctx, x) {
      const s = ctx.s; ctx.sel = { v: x }; const hid = s.hid.includes(x), shown = !hid || ctx.shown('q' + x);
      return { title: shown ? 'Number ' + fmt(x) : 'A hidden number', acts: [
        { id: 'hop', ic: 'jump', label: 'Hop here', hint: 'Or drag the marker here', pri: true, dis: s.mk === x, why: 'The marker is already here', run: () => this.hop(ctx, x) },
        hid ? { id: 'hide', ic: 'eye', label: shown ? 'Hide it again' : 'Show it', hint: shown ? 'It turns back into ?' : 'Or tap the ?', run: () => { s.rev['q' + x] = !shown; if (shown) s.all = false; } }
          : { id: 'hide', ic: 'eyeoff', label: 'Hide it', hint: 'It turns into ? to find', run: () => { s.hid.push(x); s.rev['q' + x] = false; s.all = false; } },
        { id: 'ring', ic: 'mark', label: s.ring.includes(x) ? 'Take the ring off' : 'Ring it', hint: 'A red ring marks a number', run: () => { s.ring = s.ring.includes(x) ? s.ring.filter(y => y !== x) : s.ring.concat(x); } },
        W2.colAct(() => s.col[x] || null, c => this.setCol(ctx, 'v' + x, c), 'Colour this square')] };
    },
    mkActs(ctx) {
      const s = ctx.s; if (s.mk == null) return null; ctx.sel = { mk: true };
      const lo = Math.min(s.a, s.z), hi = Math.max(s.a, s.z);
      return { title: 'Marker on ' + fmt(s.mk), acts: [
        { id: 'more', ic: 'next', label: '1 more', hint: 'Or tap + at the top', pri: true, dis: s.mk >= hi, why: 'That is the biggest number on the track', run: () => this.step(ctx, 1) },
        { id: 'less', ic: 'back', label: '1 less', hint: 'Or tap − at the top', dis: s.mk <= lo, why: 'That is the smallest number on the track', run: () => this.step(ctx, -1) },
        { id: 'start', ic: 'reset', label: 'Count hops from here', hint: 'The hops start again at 0', dis: s.m0 === s.mk, why: 'The hops already start here', run: () => { s.m0 = s.mk; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s;
      const m = el.closest && el.closest('[data-mk]'), q = el.closest && el.closest('[data-v]');
      if (m) { ctx.sel = { mk: true }; ctx.draw(); return ctx.bubble(at, () => this.mkActs(ctx)); }
      if (q) {
        const x = +q.dataset.v;
        if (s.hid.includes(x) && !ctx.shown('q' + x)) { ctx.act(() => { s.rev['q' + x] = true; }); return ctx.toast('It is ' + fmt(x)); }
        ctx.sel = { v: x }; ctx.draw(); return ctx.bubble(at, () => this.sqActs(ctx, x));
      }
    },
    sqAt(ctx, p) { const s = ctx.s, G = geo(s); for (let k = 0; k < G.n; k++) { const x = val(s, k), [bx, by] = G.at(x); if (p[0] >= bx && p[0] <= bx + S && p[1] >= by - TOP && p[1] <= by + S + BOT) return x; } return null; },
    mount(ctx) {
      const { v } = ctx;
      v.head.addEventListener('click', e => { const b = e.target.closest('[data-d]'); if (b) ctx.act(() => this.step(ctx, +b.dataset.d)); });
      W1.gestures(ctx, {
        grab: el => (el.closest && el.closest('[data-mk]')) ? { mk: true } : null,
        over: (ref, p) => { const x = this.sqAt(ctx, p); v.box.querySelectorAll('.nt-sq').forEach(r => r.classList.toggle('hi', +r.parentNode.dataset.v === x)); return x == null || x === ctx.s.mk ? null : { text: 'Hop to ' + fmt(x), go: true }; },
        drop: (ref, p) => { const x = this.sqAt(ctx, p); if (x == null || x === ctx.s.mk) return ctx.draw(); ctx.act(() => this.hop(ctx, x)); },
        noRing: () => true,
      });
    },
    sqC(ctx, x) { const G = geo(ctx.s), [bx, by] = G.at(clamp(x, Math.min(ctx.s.a, ctx.s.z), Math.max(ctx.s.a, ctx.s.z))); return P2S(ctx, bx + S / 2, by + S / 2); },
    mkC(ctx) { const s = ctx.s, G = geo(s), [bx, by] = G.at(s.mk == null ? s.a : s.mk); return P2S(ctx, bx + S / 2, by - 30); },
    help: [
      { demo: 'drag', say: 'Drag the marker to a number. The hops show under the track.', show: ctx => { const s = ctx.s, m = s.mk == null ? s.a : s.mk; return { pts: [def.mkC(ctx), def.sqC(ctx, m + 2 * s.dir)] }; } },
      { demo: 'tap', say: 'Tap a number to hop there, hide it, ring it or colour it.', show: ctx => ({ tap: true, pts: [def.sqC(ctx, ctx.s.a + ctx.s.dir)] }) },
      { demo: 'step', say: 'Tap + for 1 more. Tap − for 1 less.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-head .wy-step[data-d="1"]')] }) },
      { demo: 'field', say: 'Tap a ? on the track to see the number.', show: ctx => { const x = ctx.s.hid[0]; return { tap: true, pts: [x != null ? def.sqC(ctx, x) : elC(ctx, '.wy-f [data-k="m"]')] }; } },
    ],
    tips: ['Ask "What is 1 more? 1 less?" and let a student drag the marker; the hops under the track show each step.',
      'Hide a number (tap it) to make a missing-number puzzle; 👁 shows every hidden number.',
      '"Count hops from here" (tap the marker) starts counting again from the marker.',
      'Change From / To at the top for teen numbers or for counting back (from 20 to 10).'],
    coach: [
      { at: ctx => { const s = ctx.s, G = geo(s), [bx, by] = G.at(s.mk == null ? s.a : s.mk); return R2S(ctx, bx, by - TOP + 4, S, TOP + S); }, say: 'Drag the marker to hop along the track.', side: 'below' },
      { at: ctx => { const s = ctx.s, G = geo(s), [bx, by] = G.at(s.a); return R2S(ctx, bx, by, S, S); }, say: 'Tap a number to see what you can do.', side: 'below' },
      HELPBTN],
    geo,
  };
  TK.define(def);
})();
