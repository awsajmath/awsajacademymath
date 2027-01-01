/* Kit tool: countmat (Counting mat: one-to-one and how many). TOOL_SPECS 3.3. Built on the Touch + Context kit (tk.js).
   Set-up keys (every shape the lessons use, scanned 28 Nov from lessons/_kit/defs):
     n          how many objects (0 to 30; the lessons use 0 to 27)
     kind       the picture: any word the lessons use (counter, cube, apple, star, ball, duck, car, fish, shell, frog, pencil,
                cup, marble, strawberry, teddy, dot, stone, date, cookie, beanbag, pom-pom, leaf, sheep, flower, chick, raisin,
                child, bear, camel, coin, finger, pine cone, brick, button, bead, banana, bowl, spoon, candle, bun, crab, starfish);
                an unknown word is drawn as a counter
     layout     "line" (rows of up to 10), "array" (2 rows; rows of 5 past 10), "ring" or "scatter" (no two overlap)
     target     count-out mode: "Give me 5": a pile and a plate; the plate takes exactly `target`, the next one goes back
     done_side  true: a "Counted" tray at the side; an object dragged there is counted
     speak      false: no spoken numbers (default on: the browser's own English voice, no network); track (true: a number
                track under the mat lights up as you count); start_from (count on from this number); answer; label.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap an object = it is counted (it lights up, its number shows
   above it and is spoken; a second tap says its number again); with a plate (target), tap = onto the plate or back to the pile.
   Drag an object to move it, onto the tray / plate, or off the mat (take it away). Tap the cover of hidden objects to look.
   Under the picture: "How many?" (a ? until shown), Count again, Mix them up, Hide them (Give me − / + with a plate).
   Behind the gear: Objects − / +, Put them in: A line | Rows | A ring | Scattered, Speak, Number track.
   Show steps: count one at a time (or in small groups), then the last number tells how many. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, P1 = window.AwsajP1; if (!TK || !W1 || !W2 || !P1) return;
  const { esc, clamp, int, T, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const S = 106, P = 118, M = 16, BADGE = 50;
  const LAYS = ['line', 'array', 'ring', 'scatter'];
  // a small seeded random (Mix gives a new seed)
  const rnd = seed => () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
  // slot centres for n objects in a layout, in the pile area (0, 0 at its top left)
  function slots(n, lay, seed, fitPer) {
    const o = [];
    if (lay === 'ring') {
      const R = Math.max(P * Math.max(n, 3) / (2 * Math.PI), 150);
      for (let i = 0; i < n; i++) { const a = -Math.PI / 2 + i * 2 * Math.PI / n; o.push([R + P / 2 + R * Math.cos(a), R + P / 2 + BADGE + R * Math.sin(a)]); }
      return { o, w: 2 * R + P, h: 2 * R + P + BADGE };
    }
    if (lay === 'scatter') {
      const cols = Math.max(4, Math.ceil(Math.sqrt(n * 3.2))), rows = Math.max(2, Math.ceil(n * 1.35 / cols)), r = rnd(seed || 7);
      const cells = Array.from({ length: cols * rows }, (_, i) => i).sort(() => r() - 0.5).slice(0, n);
      cells.forEach(c => o.push([(c % cols) * P + P / 2 + (r() - 0.5) * 18, Math.floor(c / cols) * (P + BADGE / 2) + P / 2 + BADGE + (r() - 0.5) * 14]));
      return { o, w: cols * P, h: rows * (P + BADGE / 2) + BADGE / 2 };
    }
    const per = lay === 'array' ? (n <= 10 ? Math.max(1, Math.ceil(n / 2)) : 5) : (fitPer || 10);
    for (let i = 0; i < n; i++) o.push([(i % per) * P + P / 2, Math.floor(i / per) * (P + BADGE) + P / 2 + BADGE]);
    return { o, w: Math.max(1, Math.min(n, per)) * P, h: Math.max(1, Math.ceil(n / per)) * (P + BADGE) };
  }
  const cnt = s => s.it.filter(x => x.n).length;
  const onPile = s => s.it.filter(x => !x.side);
  const side = s => s.it.filter(x => x.side);
  function geo(s) {
    // the mat fits its objects (no wide empty margins: the objects draw big); the plate / Counted tray at the right
    const pile = onPile(s), L = slots(pile.length, s.lay, s.seed, s._per);
    const hasSide = s.target != null || s.done, sideW = 3 * P + 2 * M;
    const sideH = hasSide ? Math.max(2, Math.ceil(Math.max(side(s).length, s.target || 0) / 3)) * (P + BADGE) + 2 * M : 0;
    let matW = Math.max(L.w + 2 * M, 3 * P + 2 * M), matH = Math.max(L.h + 2 * M, P + BADGE + 2 * M, sideH);
    const trackH = s.track ? 90 : 0, ex = (hasSide ? sideW + 24 : 0) + 8, ey = (trackH ? trackH + 16 : 0) + 8, ra = s._ra || 0;
    // the mat takes the room's shape (Tim, 4 Dec: the picture fills the tool area), the objects centered on it
    if (ra > 0) { if ((matW + ex) / (matH + ey) < ra) matW = (matH + ey) * ra - ex; else matH = (matW + ex) / ra - ey; }
    const sideX = matW + 24, trackY = matH + 16;
    const W = matW + ex, H = matH + ey;
    const sideAt = i => [sideX + M + (i % 3) * P + P / 2, M + Math.floor(i / 3) * (P + BADGE) + P / 2 + BADGE];
    return { L, matW, matH, hasSide, sideW, sideX, sideH, trackY, trackH, W, H, sideAt, ox: (matW - L.w) / 2, oy: (matH - L.h) / 2 };
  }
  // where each object is drawn (its own place on the mat when it was dragged; its slot otherwise)
  function posOf(s, G) {
    const m = {}; let k = 0, j = 0;
    s.it.forEach(it => { if (it.side) { m[it.id] = G.sideAt(j++); return; } const sl = G.L.o[k++]; m[it.id] = it.x != null ? [clamp(it.x, S / 2 + 8, G.matW - S / 2 - 8), clamp(it.y, S / 2 + BADGE, G.matH - S / 2 - 8)] : [G.ox + sl[0], G.oy + sl[1]]; });
    return m;
  }
  const label = (s, n) => P1.kindWord(s.kraw, n);
  const def = {
    // Show me with the set-up's own things (one-to-one: touch each once, the last number tells how many)
    demo(ctx, P) {
      const C = window.AwsajCount, s0 = ctx.start ? JSON.parse(ctx.start) : ctx.s, n = s0.target != null ? s0.target : s0.it.length + (s0.from || 0); if (/not circled/i.test(C.read(P).q) || s0.from || !s0.it.length && !/\b(0|zero|none|no|empty)\b/i.test(C.read(P).at)) return null;
      const w = [label(s0, 1), label(s0, 2)], give = s0.target != null && !C.jobs(P).some(J => J.kind === 'count' && J.n === n);
      if (give) { const J = { kind: 'count', n, give: 1 }, t = C.read(P).q; if (!new RegExp('(?<!\\d)' + n + '(?!\\d)').test(t) || !/\b(give|put|draw|color|colour|count|show|take|get|make|find|circle)\b/i.test(t)) return null; const sc = C.scenes(Object.assign({ out: s0.it.length }, J), w); return sc && C.fromScenes(J, sc, { hint: `Now you try: count out ${n}.` }); }
      return C.things(ctx, P, w, J => /^(count|groups)$/.test(J.kind) ? n === J.n : J.kind === 'skip' ? !(n % J.d) && (!J.last || J.last === n) && (J.n = n) : true, { set: { n } });
    },
    fromProb(c, P) { const C = window.AwsajCount, v = C && c.target == null && C.load(P, c, 'v'); return !v || v.b != null || v.a > 30 || v.a < 1 || +c.n === v.a ? null : Object.assign({}, c, { n: v.a }); },
    key: 'countmat', title: 'Counting mat', icon: '🍎', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-countmat', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.82, Math.max(760, geo(ctx.s).W * 1.1 + 60)),
    swatches: [['#e53935', 'Red'], ['#fdd835', 'Yellow']].concat(TK.util.COLORS.filter(c => !/E53935|FDD835/i.test(c[0]))),
    init(cfg) {
      const n = clamp(int(cfg.n, Object.keys(cfg).length ? 7 : 7), 0, 30), lay = LAYS.includes(cfg.layout) ? cfg.layout : 'line';
      const it = Array.from({ length: n }, (_, i) => ({ id: i, n: 0 }));
      const tg = cfg.target != null ? clamp(int(cfg.target, 0), 0, 30) : null;
      const kr = window.AwsajSlide ? window.AwsajSlide.kindFor(cfg.kind, n) : String(cfg.kind || 'counter');      // no picture named, or one that is not there: the slide's
      return { it, nid: n, kraw: kr, kind: P1.kindOf(kr), lay, seed: 7, from: clamp(int(cfg.start_from, 0), 0, 100), target: tg,
        done: cfg.done_side === true, speak: cfg.speak !== false, track: cfg.track === true, hide: false, rev: {} };
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.it)) s.it = []; s.nid = Math.max(s.nid || 0, ...s.it.map(x => x.id + 1), 0); },
    // "How many?" is the one reading (a ? until shown); the counted numbers are on the objects
    read(ctx) { const s = ctx.s; return s.target != null ? [] : [{ k: 'n', label: 'How many?', val: String(s.it.length + s.from), big: true }]; },
    controls(ctx) {
      const s = ctx.s, n = s.it.length, T = s.target != null;
      return [
        T ? { t: 'step', k: 'tg', label: 'Give me', val: s.target, min: 0, max: 30, inc: () => { s.target++; }, dec: () => { if (side(s).length >= s.target) { ctx.toast('Take one off the plate first'); return false; } s.target--; } } : null,
        { t: 'btn', k: 'again', label: 'Count again', ic: 'reset', pri: true, dis: !cnt(s) && !side(s).length, why: 'Nothing is counted yet', run: () => { this.clear(s); s.it.reverse(); s.rev.n = false; s.all = false; } },
        { t: 'btn', k: 'mix', label: 'Mix them up', ic: 'split', dis: n < 2, why: 'Mix needs 2 or more', run: () => this.mix(ctx) },
        T ? null : { t: 'btn', k: 'hide', label: s.hide ? 'Show them' : 'Hide them', ic: s.hide ? 'eye' : 'eyeoff', on: s.hide, run: () => { s.hide = !s.hide; } },
        { t: 'step', k: 'n', label: 'Objects', val: n, min: 0, max: 30, opt: true, inc: () => { this.setN(ctx, n + 1); s.rev.n = false; }, dec: () => { this.setN(ctx, n - 1); } },
        { t: 'seg', k: 'lay', label: 'Put them in', val: s.lay, opt: true, opts: [['line', 'A line'], ['array', 'Rows'], ['ring', 'A ring'], ['scatter', 'Scattered']], pick: v => { s.lay = v; this.clear(s); s.it.forEach(x => { delete x.x; delete x.y; }); s.rev.n = false; } },
        { t: 'btn', k: 'spk', label: 'Speak the numbers', html: s.speak ? 'Speak' : 'Quiet', ic: s.speak ? 'speak' : 'mute', opt: true, on: s.speak, run: () => { s.speak = !s.speak; } },
        T ? null : { t: 'btn', k: 'trk', label: 'Number track', ic: 'next', opt: true, on: !!s.track, run: () => { s.track = !s.track; } },
      ];
    },
    // what the model shows (tools_touch_test): the counted numbers, the plate's target, "How many?" once shown
    shows(ctx) {
      const s = ctx.s, out = []; if (!s.hide) s.it.forEach(it => { if (it.n) out.push(String(it.n + s.from)); });
      if (s.target != null) out.push(String(s.target)); else if (ctx.shown('n')) out.push(String(s.it.length + s.from));
      if (s.from) out.push(String(s.from)); return out;
    },
    // Show steps: touch and count one at a time (in small groups past 9), each lit with its number, then the last number
    // tells how many (written only: the steps never speak)
    steps(ctx) {
      const s = ctx.s, T = s.target != null, n = T ? s.target : s.it.length, f = T ? 0 : s.from; if (!n) return [];
      const per = Math.ceil(n / 9), out = [];
      // the objects in counting order: on the mat in order (with a plate: those not on it yet, in order, after those on it)
      const order = T ? s.it.filter(x => x.side).concat(s.it.filter(x => !x.side)).map(x => x.id) : s.it.map(x => x.id);
      for (let m = per; m - per < n; m += per) {
        const hi = Math.min(m, n), lo = m - per, nums = [], ids = order.slice(lo, hi); for (let k = lo + 1; k <= hi; k++) nums.push(k + f);
        const tot = `${hi + f} ${label(s, hi + f)}`;
        const say = (lo ? `${nums.join(', ')}: ` : f ? `Start at ${f}, count on: ${nums.join(', ')}: ` : nums.length > 1 ? `${nums.join(', ')}: ` : '') + tot + (T ? ' on the plate' : '');
        out.push({ say, hi: ids.map(id => `[data-o="${id}"]`),
          run: X => { X.hide = false; if (T) { let have = X.it.filter(x => x.side).length; X.it.forEach(x => { if (have < hi && !x.side) { x.side = true; x.n = ++have; } }); } else X.it.forEach((x, j) => { if (j < hi) x.n = j + 1; }); } });
      }
      out.push({ say: T ? `That is ${n}: ${n} ${label(s, n)} on the plate.` : `The last number is ${n + f}. There are ${n + f} ${label(s, n + f)}.`, hi: order.slice(0, n).map(id => `[data-o="${id}"]`), run: X => { X.hide = false; X.rev.n = true; } });
      return out;
    },
    setN(ctx, v) { const s = ctx.s; while (s.it.length < v) s.it.push({ id: s.nid++, n: 0 }); if (s.it.length > v) this.take(ctx, s.it.slice(v).map(x => x.id)); },
    clear(s) { s.it.forEach(x => { x.n = 0; x.side = false; }); },
    note(ctx) {
      if (ctx.stp) return '';   // the steps say it
      const s = ctx.s, c = cnt(s), n = s.it.length;
      if (s.target != null) { const p = side(s).length; return p >= s.target && s.target ? `<b>Is that ${s.target}? Count to check.</b>` : `Drag or tap ${W2.plural(s.target, label(s, 1), label(s, 2))} onto the plate, one at a time.`; }
      if (n && c === n) return `<b>The last number is ${c + s.from}: there are ${c + s.from} ${esc(label(s, c + s.from))}.</b>`;
      return c ? `${c} counted. ${n - c} more to count.` : `Tap each ${esc(label(s, 1))} once to count it.`;
    },
    summary: ctx => { const s = ctx.s; return { n: s.it.length, kind: s.kind, lay: s.lay, counted: cnt(s), order: s.it.filter(x => x.n).sort((a, b) => a.n - b.n).map(x => x.id), side: side(s).length, target: s.target, hide: s.hide, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // a line of objects takes as many rows as draw them biggest in the tool's room (fluid); kept off the saved state
    fit(ctx) {
      const s = ctx.s, rm = ctx.room(), n = onPile(s).length, set = p => Object.defineProperty(s, '_per', { value: p, writable: true, configurable: true, enumerable: false });
      let best = Math.max(1, Math.min(n, 10)); set(best);
      Object.defineProperty(s, '_ra', { value: 0, writable: true, configurable: true, enumerable: false });
      if (s.lay !== 'line' || !(rm.w > 0 && rm.h > 0) || n < 2) return this.ra(s, rm);
      const k = p => { set(p); const G = geo(s); return Math.min(rm.w / G.W, rm.h / G.H); }, k0 = k(best); let kb = k0;
      [Math.ceil(n / 2), Math.ceil(n / 3), 5, 4].filter(p => p >= 2 && p < best).forEach(p => { const kp = k(p); if (kp > kb * 1.03) { best = p; kb = kp; } });
      set(best); this.ra(s, rm);
    },
    ra(s, rm) { Object.defineProperty(s, '_ra', { value: rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 0, writable: true, configurable: true, enumerable: false }); },
    draw(ctx) {
      const kr = ctx.s.kraw, EC = window.AwsajSlide && window.AwsajSlide.eachOf(kr), KC = (window.AwsajSlide && window.AwsajSlide.setCol(kr, ctx.s.it.length)) || P1.kindCol(kr); if (window.AwsajCount.scene(ctx, { pic: (c, t) => P1.pic(kr, (EC && t && EC[t.at]) || KC, -41, -41, 82) })) return;
      this.fit(ctx);
      const { s, v } = ctx, G = geo(s), pos = posOf(s, G), sel = new Set(ctx.sel && ctx.sel.ids || []), wig = ctx.wig; ctx.wig = null;
      let g = `<rect class="cm-mat" data-mat="1" x="4" y="4" width="${G.matW - 8}" height="${G.matH - 8}" rx="22"/>`;
      if (G.hasSide) g += `<rect class="cm-tray" data-side="1" x="${G.sideX}" y="4" width="${G.sideW}" height="${G.sideH}" rx="${s.target != null ? 60 : 22}"/>` + T(G.sideX + G.sideW / 2, 30, s.target != null ? 'Plate' : 'Counted', 24, 't-muted');
      s.it.forEach(it => {
        const [x, y] = pos[it.id], fill = s.col[it.id] || (EC && EC[it.id]) || KC;
        g += `<g class="cm-o${it.n ? ' on' : ''}${sel.has(it.id) ? ' sel' : ''}${wig === it.id ? ' wig' : ''}" data-o="${it.id}">` +
          `<circle class="cm-glow" cx="${x}" cy="${y}" r="${S / 2 + 4}"/>${P1.pic(s.kraw, fill, x - S / 2, y - S / 2, S)}<rect class="w2-hit" x="${x - P / 2 + 8}" y="${y - P / 2 + 8}" width="${P - 16}" height="${P - 16}" rx="16"/>`;
        if (it.n) g += `<g class="cm-badge"><circle cx="${x}" cy="${y - S / 2 - 22}" r="23"/>${T(x, y - S / 2 - 21, String(it.n + s.from), 26, '')}</g>`;
        g += '</g>';
      });
      if (s.hide) g += `<g data-cover="1"><rect class="cm-cover" x="4" y="4" width="${G.matW - 8}" height="${G.matH - 8}" rx="22"/>${T(G.matW / 2, G.matH / 2, 'How many were there? Tap to look', Math.min(30, G.matW / 20), 'cm-cover-t')}</g>`;
      if (s.track) { const m = Math.max(10, s.it.length), w = Math.min(70, (G.W - 16) / m); for (let i = 0; i < m; i++) g += `<rect class="cm-tk${i < cnt(s) ? ' on' : ''}" x="${8 + i * w}" y="${G.trackY}" width="${w}" height="${G.trackH - 20}"/>` + T(8 + i * w + w / 2, G.trackY + (G.trackH - 20) / 2, String(i + 1 + s.from), Math.min(28, w * 0.5), 't-ink'); }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${s.it.length} ${esc(label(s, s.it.length))}">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    say(ctx, n) { const s = ctx.s; if (P1.say(P1.words(n), s.speak)) ctx.spoken = (ctx.spoken || 0) + 1; },
    count(ctx, id) {
      const s = ctx.s, it = s.it.find(x => x.id === id); if (!it || it.n) return false;
      it.n = cnt(s) + 1; this.say(ctx, it.n + s.from);
      if (cnt(s) === s.it.length && s.target == null) s.rev.n = true;
    },
    uncount(ctx, id) {           // takes back this count and every later one
      const s = ctx.s, it = s.it.find(x => x.id === id); if (!it || !it.n) return false; const k = it.n;
      s.it.forEach(x => { if (x.n >= k) x.n = 0; }); s.rev.n = false;
    },
    toSide(ctx, id) {
      const s = ctx.s, it = s.it.find(x => x.id === id); if (!it || it.side) return false;
      if (s.target != null) {
        if (side(s).length >= s.target) { ctx.toast(`That is ${s.target}. Count to check.`); return false; }
        it.side = true; it.n = side(s).length; this.say(ctx, it.n); return;
      }
      it.side = true; if (!it.n) { it.n = cnt(s) + 1; this.say(ctx, it.n + s.from); } if (cnt(s) === s.it.length) s.rev.n = true;
    },
    back(ctx, id) { const s = ctx.s, it = s.it.find(x => x.id === id); if (!it || !it.side) return false; it.side = false; delete it.x; delete it.y; if (s.target != null) { s.it.filter(x => x.side).forEach((x, i) => { x.n = i + 1; }); it.n = 0; } },
    take(ctx, ids) { const s = ctx.s; s.it = s.it.filter(x => !ids.includes(x.id)); ids.forEach(i => delete s.col[i]); s.it.filter(x => x.n).sort((a, b) => a.n - b.n).forEach((x, i) => { x.n = i + 1; }); },
    mix(ctx) { const s = ctx.s; s.seed = (s.seed * 48271) % 2147483647 || 11; s.it.forEach(x => { delete x.x; delete x.y; }); for (let i = s.it.length - 1; i > 0; i--) { const j = Math.floor(rnd(s.seed + i)() * (i + 1)); [s.it[i], s.it[j]] = [s.it[j], s.it[i]]; } this.clear(s); s.rev.n = false; },
    part(ctx, el) { const o = el.closest && el.closest('.wyt [data-o]'); return o ? 'o' + o.dataset.o : null; },
    parts: '[data-o]',
    partLabel(ctx, el) { const s = ctx.s, it = s.it.find(x => x.id === +el.dataset.o); return it && it.n ? `${label(s, 1)}, counted: ${it.n + s.from}` : `${label(s, 1)}, not counted yet`; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!ctx.s.it.some(x => x.id === i)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    // a tap acts at once (no pop-up): an object is counted (a counted one says its number again); with a plate, it goes
    // onto the plate or back to the pile; the cover over hidden objects comes off
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      if (el.closest && el.closest('[data-cover]')) return ctx.act(() => { s.hide = false; });
      const o = el.closest && el.closest('[data-o]'); if (!o) return;
      const id = +o.dataset.o, it = s.it.find(x => x.id === id); if (!it) return;
      if (s.target != null) return ctx.act(() => it.side ? this.back(ctx, id) : this.toSide(ctx, id));
      if (!it.n) return ctx.act(() => this.count(ctx, id));
      this.say(ctx, it.n + s.from); ctx.wig = id; ctx.sel = { ids: [id] }; ctx.draw();
    },
    mount(ctx) {
      const { v } = ctx;
      const inSide = (G, p) => G.hasSide && p[0] >= G.sideX && p[0] <= G.sideX + G.sideW && p[1] <= G.sideH + 12;
      const inMat = (G, p) => p[0] >= 0 && p[1] >= 0 && p[0] <= G.matW && p[1] <= G.matH;
      W1.gestures(ctx, {
        grab: el => { const o = el.closest && el.closest('[data-o]'); return o ? { id: +o.dataset.o } : null; },
        lift: (ref, on) => { const el = v.box.querySelector(`[data-o="${ref.id}"]`); if (el) el.classList.toggle('sel', on); },
        over: (ref, p) => { const s = ctx.s, G = geo(s), it = s.it.find(x => x.id === ref.id); const tr = v.box.querySelector('[data-side]'); if (tr) tr.classList.toggle('hi', inSide(G, p));
          if (inSide(G, p)) return it.side ? null : s.target != null ? (side(s).length >= s.target ? { text: `That is ${s.target}` } : { text: 'On the plate', go: true }) : { text: 'Counted', go: true };
          if (inMat(G, p)) return it.side ? { text: 'Back to the mat', go: true } : { text: 'Move it here', go: true };
          return { text: 'Take it away', go: true }; },
        drop: (ref, p) => {
          const s = ctx.s, G = geo(s), it = s.it.find(x => x.id === ref.id); if (!it) return ctx.draw();
          if (inSide(G, p)) { if (it.side) return ctx.draw(); return ctx.act(() => this.toSide(ctx, it.id)); }
          if (inMat(G, p)) return ctx.act(() => { if (it.side) this.back(ctx, it.id); it.x = clamp(p[0], S / 2 + 8, G.matW - S / 2 - 8); it.y = clamp(p[1], S / 2 + BADGE, G.matH - S / 2 - 8); });
          return ctx.act(() => this.take(ctx, [it.id]));
        },
        noRing: () => true,
      });
    },
    objC(ctx, i) { const s = ctx.s, G = geo(s), pos = posOf(s, G), it = s.it[clamp(i, 0, s.it.length - 1)]; return it ? P2S(ctx, pos[it.id][0], pos[it.id][1]) : P2S(ctx, G.matW / 2, G.matH / 2); },
    help: [
      { demo: 'tap', say: 'Tap each one once to count it. It lights up and its number is said. It cannot be counted twice.', show: ctx => ({ tap: true, pts: [def.objC(ctx, 0)] }) },
      { demo: 'field', say: 'The last number tells how many. Tap the ? under How many? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]') || def.objC(ctx, 0)] }) },
      { demo: 'drag', say: 'Drag one to move it, onto the plate or the Counted side, or off the mat to take it away.', show: ctx => { const G = geo(ctx.s); return { pts: [def.objC(ctx, 0), P2S(ctx, G.hasSide ? G.sideX + G.sideW / 2 : G.matW - 60, 120)] }; } },
      { demo: 'tap', say: 'Count again, Mix them up and Hide them are under the mat.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="mix"]') || def.objC(ctx, 0)] }) },
      { demo: 'tap', say: 'The gear has more or fewer objects, how they are laid out, and speech on or off.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Model first: "I touch each one and say a number." Tap slowly: the last number tells how many.',
      'Mix them up: "Are there more now? Let\'s count." The count stays the same.',
      'Keep "How many?" hidden until every one is counted, then tap the ? to check.',
      'Hide them: "How many were there?" Then tap the cover to look.'],
    coach: [
      { at: ctx => { const p = def.objC(ctx, 0); return p ? { left: p[0] - 50, top: p[1] - 50, right: p[0] + 50, bottom: p[1] + 50, width: 100, height: 100 } : null; }, say: 'Tap each one once to count it.', side: 'below' },
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, 4, 4, G.matW - 8, G.matH - 8); }, say: 'The last number tells how many. Count again or mix them up under the mat.', side: 'below' },
      HELPBTN],
    geo, slots, cnt,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    countmat: ['🍎 Counting mat', c => TK.open('countmat', c)],
  });
})();
