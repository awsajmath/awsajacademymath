/* Kit tool: numbertrack (Number track). Key and set-up keys as before: { k: 'numbertrack', from, to, hide: [values], marker, marks: [v] }.
   Squares from..to (from > to counts back; up to 120 squares), hidden squares show "?", the marker on `marker` (or marks[0]).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a "?" = show it (tap it again = hide it); tap a number =
   the marker hops there (or hide it / ring it, as the gear's "Tap a number to" says); drag the marker along (its hops are
   drawn under the track and counted in the note). Under the picture: Marker − / + (1 less, 1 more). Behind the gear: Tap a
   number to Hop there | Hide it | Ring it, Count hops from the marker, Track starts at − / +, Track ends at − / +, Show
   every number. An answer on the track is a "?" there until Show answer. Show steps: hop from the marker to the hidden number, one square lit a step, then each other hidden number. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, HELPBTN, pt, size, fmt } = TK.util;
  // the squares are S tall and SW wide (wider, up to 1.25 S, when that fills a wide room: Tim, 4 Dec), the marker above the
  // top row (TOP), the hops under a row (BOT), RG between rows
  const S = 86, X0 = 8, TOP = 60, BOT = 44, RG = 84;
  // squares to a row: one row up to 12, else rows of 10; drawn in rows of 10, half the track or 5 when that makes it much bigger in its
  // room (a narrow tab), kept on the state out of its JSON (s._per, not enumerable)
  const per0 = n => n <= 12 ? n : 10;
  function geo(s, per, sw) {
    const n = Math.abs(s.z - s.a) + 1; per = Math.min(n, per || s._per || per0(n));
    const SW = sw || s._sw || S, rows = Math.ceil(n / per), RH = S + RG;
    const W = Math.max(per, 5) * SW + 2 * X0, H = TOP + rows * S + (rows - 1) * RG + BOT;
    const ox = (W - per * SW) / 2;
    const at = v => { const k = (v - s.a) * s.dir; return [ox + (k % per) * SW, TOP + Math.floor(k / per) * RH, Math.floor(k / per)]; };
    return { n, per, rows, RH, W, H, at, SW };
  }
  const val = (s, k) => s.a + s.dir * k;
  const inT = (s, v) => v >= Math.min(s.a, s.z) && v <= Math.max(s.a, s.z);
  const def = {
    key: 'numbertrack', title: 'Number track', icon: '🔢', place: 'band', kit: 'Line', headH: 0, winId: 'p-numbertrack', fluid: 'both',
    init(cfg) {
      let a = int(cfg.from, 1), z = int(cfg.to, NaN); if (!Number.isFinite(z)) z = a + 9;
      const dir = z < a ? -1 : 1; z = a + dir * Math.min(Math.abs(z - a), 119);
      const lo = Math.min(a, z), hi = Math.max(a, z);
      const m0 = cfg.marker != null ? cfg.marker : Array.isArray(cfg.marks) ? cfg.marks[0] : cfg.marks;
      const mk = m0 != null && Number.isFinite(num(m0, NaN)) ? clamp(Math.round(num(m0, 0)), lo, hi) : null;
      const hid = W2.list(cfg.hide).map(x => int(x, NaN)).filter(Number.isFinite);
      return { a, z, dir, hid, mk, m0: mk, ring: [], mode: 'hop', rev: {} };
    },
    fix(ctx) { const s = ctx.s; s.hid = s.hid || []; s.ring = s.ring || []; s.mode = s.mode || 'hop'; },
    // no readings: the marker is the stepper under the picture, the hops are in the note
    read: () => [],
    note(ctx) { const s = ctx.s, h = s.mk == null || s.m0 == null ? 0 : Math.abs(s.mk - s.m0); return h ? `<span class="w2-big">${fmt(s.m0)} to ${fmt(s.mk)}: ${h} hop${h === 1 ? '' : 's'}</span>` : ''; },
    // what the model shows (tools_touch_test): every number on the track not hidden, the marker, the hops
    shows(ctx) {
      const s = ctx.s, G = geo(s), out = [];
      for (let k = 0; k < G.n; k++) { const x = val(s, k); if (!s.hid.includes(x) || ctx.shown('q' + x)) out.push(fmt(x)); }
      if (s.mk != null && s.m0 != null && s.mk !== s.m0) out.push(String(Math.abs(s.mk - s.m0)));
      return out;
    },
    // an answer that is a number on the track: a "?" there until Show answer
    hideAnswer(cfg, A) {
      const a = int(cfg.from, 1), z0 = int(cfg.to, NaN), z = Number.isFinite(z0) ? z0 : a + 9, lo = Math.min(a, z), hi = Math.max(a, z);
      const h = W2.list(cfg.hide).map(x => int(x, NaN)).filter(Number.isFinite);
      A.vals.forEach(v => { if (Number.isInteger(v) && v >= lo && v <= hi && A.hit(v) && !h.includes(v)) h.push(v); });
      if (h.length) cfg.hide = h; return cfg;
    },
    controls(ctx) {
      const s = ctx.s, lo = Math.min(s.a, s.z), hi = Math.max(s.a, s.z);
      const rg = (a, z, why) => { if (def.range(s, a, z) === false) { ctx.toast(why); return false; } };
      return [
        { t: 'step', k: 'm', label: 'Marker', val: s.mk == null ? NaN : s.mk, html: s.mk == null ? '–' : fmt(s.mk), min: lo, max: hi, inc: () => this.step(ctx, 1), dec: () => this.step(ctx, -1) },
        { t: 'seg', k: 'mode', label: 'Tap a number to', val: s.mode, opt: true, opts: [['hop', 'Hop there'], ['hide', 'Hide it'], ['ring', 'Ring it']], pick: v => { s.mode = v; } },
        { t: 'btn', k: 'h0', label: 'Count hops from the marker', ic: 'reset', opt: true, dis: s.mk == null || s.m0 === s.mk, why: s.mk == null ? 'There is no marker yet' : 'The hops already start here', run: () => { s.m0 = s.mk; } },
        { t: 'step', k: 'a', label: 'Track starts at', val: s.a, html: fmt(s.a), opt: true, inc: () => rg(s.a + 1, s.z, 'The track needs at least 2 squares'), dec: () => rg(s.a - 1, s.z, 'Up to 120 squares') },
        { t: 'step', k: 'z', label: 'Track ends at', val: s.z, html: fmt(s.z), opt: true, inc: () => rg(s.a, s.z + 1, 'Up to 120 squares'), dec: () => rg(s.a, s.z - 1, 'The track needs at least 2 squares') },
        { t: 'btn', k: 'unhide', label: 'Show every number', ic: 'eye', opt: true, dis: !s.hid.length, why: 'No number is hidden', run: () => { s.hid = []; s.all = false; } },
      ];
    },
    // Show steps (Tim, 4 Dec): one square lit a step. With the marker before a hidden number (up to 9 hops away): start at the
    // marker, then hop on one square a step ("13 + 2 = 15") to it; then each other hidden number, 1 more than the one before
    steps(ctx) {
      const s = ctx.s, G = geo(s), hid = [], sq = x => `[data-v="${x}"] .nt-sq`;
      for (let k = 0; k < G.n && hid.length < 10; k++) { const x = val(s, k); if (s.hid.includes(x)) hid.push(x); }
      const out = [], m0 = s.mk, tg = m0 == null ? null : hid.slice().sort((a, b) => Math.abs(a - m0) - Math.abs(b - m0))[0];
      if (tg != null && tg !== m0 && Math.abs(tg - m0) <= 9) {
        const d = tg > m0 ? 1 : -1, op = d > 0 ? '+' : '−';
        out.push({ say: `Start at ${fmt(m0)}`, run: S => { S.mk = m0; S.m0 = m0; }, hi: sq(m0) });
        for (let x = m0 + d, k = 1; x !== tg + d; x += d, k++) {
          const xx = x, kk = k;
          out.push({ say: `Hop ${kk}: ${fmt(m0)} ${op} ${kk} = ${fmt(xx)}`, run: S => { S.m0 = m0; S.mk = xx; if (S.hid.includes(xx)) S.rev['q' + xx] = true; }, hi: sq(xx) });
        }
      }
      hid.filter(x => x !== tg || !out.length).slice(0, 10 - out.length).forEach(x => {
        const p = x - s.dir, inside = inT(s, p);
        out.push({ say: inside ? `${s.dir > 0 ? '1 more than' : '1 less than'} ${fmt(p)} is ${fmt(x)}` : `The track starts at ${fmt(x)}`, run: S => { S.rev['q' + x] = true; }, hi: sq(x) });
      });
      return out;
    },
    range(s, a, z) {
      if (a === z || Math.abs(z - a) > 119) return false;
      s.a = a; s.z = z; s.dir = z < a ? -1 : 1;
      if (s.mk != null && !inT(s, s.mk)) s.mk = null; if (s.m0 != null && !inT(s, s.m0)) s.m0 = s.mk;
      s.ring = s.ring.filter(x => inT(s, x));
      Object.keys(s.col).forEach(v => { if (!inT(s, +v)) delete s.col[v]; });
    },
    summary: ctx => { const s = ctx.s; return { from: s.a, to: s.z, marker: s.mk, start: s.m0, hops: s.mk == null || s.m0 == null ? 0 : Math.abs(s.mk - s.m0), hidden: s.hid.filter(v => !ctx.shown('q' + v)), rings: s.ring.slice(), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    fit(ctx) {
      const s = ctx.s, n = Math.abs(s.z - s.a) + 1, rm = ctx.room(), p0 = per0(n);
      let best = p0;
      if (rm.w > 0 && rm.h > 0) {
        const k = p => { const G = geo(s, p, S); return Math.min(rm.w / G.W, rm.h / G.H); };
        // more rows when the squares come out about as big (within 3%) or bigger: the track then fills its room
        [10, Math.ceil(n / 2), 5].filter(p => p < n && p < p0).forEach(p => { if (k(p) >= k(best) * 0.97) best = p; });
      }
      // then the squares widen into the spare width (the track as tall as before, its cells wider)
      let sw = S;
      if (rm.w > 0 && rm.h > 0) { const G = geo(s, best, S), kk = Math.min(rm.w / G.W, rm.h / G.H); sw = clamp(((rm.w / kk) - 2 * X0) / Math.max(best, 5), S, S * 1.25); }
      Object.defineProperty(s, '_per', { value: best, writable: true, configurable: true, enumerable: false });
      Object.defineProperty(s, '_sw', { value: Math.floor(sw), writable: true, configurable: true, enumerable: false });
    },
    draw(ctx) {
      this.fit(ctx);
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || {};
      let g = '';
      for (let k = 0; k < G.n; k++) {
        const x = val(s, k), [bx, by] = G.at(x), hid = s.hid.includes(x) && !ctx.shown('q' + x), cc = s.col[x];
        const cls = 'nt-sq' + (x % 10 === 0 ? ' ten' : '') + (hid ? ' hid' : '') + (sel.v === x ? ' hi' : '') + (s.ring.includes(x) ? ' mk' : '');
        g += `<g data-v="${x}"><rect class="${cls}" x="${bx}" y="${by}" width="${G.SW}" height="${S}"${cc && !hid ? ` style="fill:${cc}"` : ''}/>` +
          `<text x="${bx + G.SW / 2}" y="${by + S / 2 + 1}" font-size="${Math.min(42, (G.SW - 12) / (String(x).length * 0.6))}" text-anchor="middle" dominant-baseline="middle" font-weight="700" class="${hid ? 'hs-q' : 'w2-ink'}">${hid ? '?' : fmt(x)}</text></g>`;
        if (s.ring.includes(x)) g += `<circle cx="${bx + G.SW / 2}" cy="${by + S / 2}" r="${S * 0.46}" fill="none" stroke="var(--mark)" stroke-width="5" pointer-events="none"/>`;
      }
      // the hops from the start to the marker: one arrow per square, under the track (same row only)
      if (s.mk != null && s.m0 != null && s.mk !== s.m0 && Math.abs(s.mk - s.m0) <= 40) {
        const st = s.mk > s.m0 ? 1 : -1, neg = st * s.dir < 0;
        for (let x = s.m0; x !== s.mk; x += st) {
          const [ax, ay, ar] = G.at(x), [cx, , cr] = G.at(x + st); if (ar !== cr) continue;
          const x1 = ax + G.SW / 2, x2 = cx + G.SW / 2, y = ay + S + 6, bend = (x2 > x1 ? 1 : -1) * 30;
          g += W2.arrow(x1 + (x2 > x1 ? 8 : -8), y, x2 - (x2 > x1 ? 8 : -8), y, { bend, head: 15, w: 4, cls: 'nt-hop' + (neg ? ' neg' : '') });
        }
      }
      if (s.mk != null) {
        const [bx, by] = G.at(s.mk), cx = bx + G.SW / 2;
        g += `<g class="nt-mk${sel.mk ? ' sel' : ''}" data-mk="1"><rect class="w2-hit" x="${cx - 30}" y="${by - 58}" width="60" height="58" rx="12"/>` +
          `<path d="M${cx} ${by - 4} l-15 -24 h30 z"/><circle cx="${cx}" cy="${by - 38}" r="13"/></g>`;
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Number track from ${fmt(s.a)} to ${fmt(s.z)}">${g}</svg>`;
      size(ctx, G.W, G.H);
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
    // a tap acts at once (no pop-up): a "?" shows (tap again hides it); a number does what the gear's "Tap a number to" says
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const m = el.closest && el.closest('[data-mk]'), q = el.closest && el.closest('[data-v]');
      if (m) return ctx.toast('Drag the marker, or use Marker − and +');
      if (!q) return;
      const x = +q.dataset.v, hid = s.hid.includes(x);
      if (hid && !ctx.shown('q' + x)) { ctx.act(() => { s.rev['q' + x] = true; }); return ctx.toast('It is ' + fmt(x)); }
      if (hid && s.mode !== 'hop') return ctx.act(() => { s.rev['q' + x] = false; s.all = false; });
      if (s.mode === 'hide') return ctx.act(() => { s.hid.push(x); s.rev['q' + x] = false; });
      if (s.mode === 'ring') return ctx.act(() => { s.ring = s.ring.includes(x) ? s.ring.filter(y => y !== x) : s.ring.concat(x); });
      ctx.act(() => this.hop(ctx, x));
    },
    sqAt(ctx, p) { const s = ctx.s, G = geo(s); for (let k = 0; k < G.n; k++) { const x = val(s, k), [bx, by] = G.at(x); if (p[0] >= bx && p[0] <= bx + G.SW && p[1] >= by - TOP && p[1] <= by + S + BOT) return x; } return null; },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => (el.closest && el.closest('[data-mk]')) ? { mk: true } : null,
        over: (ref, p) => { const x = this.sqAt(ctx, p); v.box.querySelectorAll('.nt-sq').forEach(r => r.classList.toggle('hi', +r.parentNode.dataset.v === x)); return x == null || x === ctx.s.mk ? null : { text: 'Hop to ' + fmt(x), go: true }; },
        drop: (ref, p) => { const x = this.sqAt(ctx, p); if (x == null || x === ctx.s.mk) return ctx.draw(); ctx.act(() => this.hop(ctx, x)); },
        noRing: () => true,
      });
    },
    sqC(ctx, x) { const G = geo(ctx.s), [bx, by] = G.at(clamp(x, Math.min(ctx.s.a, ctx.s.z), Math.max(ctx.s.a, ctx.s.z))); return P2S(ctx, bx + G.SW / 2, by + S / 2); },
    mkC(ctx) { const s = ctx.s, G = geo(s), [bx, by] = G.at(s.mk == null ? s.a : s.mk); return P2S(ctx, bx + G.SW / 2, by - 30); },
    help: [
      { demo: 'drag', say: 'Drag the marker to a number. The hops show under the track.', show: ctx => { const s = ctx.s, m = s.mk == null ? s.a : s.mk; return { pts: [def.mkC(ctx), def.sqC(ctx, m + 2 * s.dir)] }; } },
      { demo: 'tap', say: 'Tap a number to hop there.', show: ctx => ({ tap: true, pts: [def.sqC(ctx, ctx.s.a + ctx.s.dir)] }) },
      { demo: 'step', say: 'Use Marker + for 1 more and Marker − for 1 less.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="m"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'The gear has more: hide or ring numbers, or change where the track starts and ends.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
      { demo: 'field', say: 'Tap a ? on the track to see the number.', show: ctx => { const x = ctx.s.hid[0]; return { tap: true, pts: [x != null ? def.sqC(ctx, x) : def.sqC(ctx, ctx.s.a)] }; } },
    ],
    tips: ['Ask "What is 1 more? 1 less?" and let a student drag the marker; the hops under the track show each step.',
      'For a missing-number puzzle, pick "Tap a number to: Hide it" in the gear, then tap numbers to hide them.',
      '"Count hops from the marker" (in the gear) starts counting again from the marker.',
      'The gear changes where the track starts and ends: teen numbers, or counting back (from 20 to 10).'],
    coach: [
      { at: ctx => { const s = ctx.s, G = geo(s), [bx, by] = G.at(s.mk == null ? s.a : s.mk); return R2S(ctx, bx, by - TOP + 4, G.SW, TOP + S); }, say: 'Drag the marker to hop along the track.', side: 'below' },
      { at: ctx => { const s = ctx.s, G = geo(s), [bx, by] = G.at(s.a); return R2S(ctx, bx, by, G.SW, S); }, say: 'Tap a number to hop there.', side: 'below' },
      HELPBTN],
    geo,
  };
  TK.define(def);
})();
