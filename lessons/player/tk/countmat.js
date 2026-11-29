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
   Gestures: tap an object -> it is counted (it lights up, its number shows above it and is spoken); it cannot be counted twice:
   a second tap wiggles it, says its number and opens its bubble (take back the count, colour, take it away, to the tray);
   tap the mat -> bubble (count again, mix them up, add 1 more, hide them); drag an object to move it, onto the tray / plate,
   or off the mat (take it away); ring objects -> group bubble. The last number counted grows into the big "How many?" box. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, P1 = window.AwsajP1; if (!TK || !W1 || !W2 || !P1) return;
  const { esc, clamp, int, T, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  const S = 104, P = 140, M = 30, BADGE = 52, HM = 190;
  const LAYS = ['line', 'array', 'ring', 'scatter'];
  // a small seeded random (Mix gives a new seed)
  const rnd = seed => () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
  // slot centres for n objects in a layout, in the pile area (0, 0 at its top left)
  function slots(n, lay, seed) {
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
    const per = lay === 'array' ? (n <= 10 ? Math.max(1, Math.ceil(n / 2)) : 5) : 10;
    for (let i = 0; i < n; i++) o.push([(i % per) * P + P / 2, Math.floor(i / per) * (P + BADGE) + P / 2 + BADGE]);
    return { o, w: Math.max(1, Math.min(n, per)) * P, h: Math.max(1, Math.ceil(n / per)) * (P + BADGE) };
  }
  const cnt = s => s.it.filter(x => x.n).length;
  const onPile = s => s.it.filter(x => !x.side);
  const side = s => s.it.filter(x => x.side);
  function geo(s) {
    const pile = onPile(s), L = slots(pile.length, s.lay, s.seed);
    // the mat on the left; the plate / Counted tray (when there is one) and the big "How many?" box in a column at the right
    const hasSide = s.target != null || s.done, sideW = 3 * P + 2 * M, two = (s.target != null ? Math.max(side(s).length, s.target) : s.it.length + s.from) > 10 ? 2 : 1;
    const sideH = hasSide ? Math.max(2, Math.ceil(Math.max(side(s).length, s.target || 0) / 3)) * (P + BADGE) + 2 * M : 0;
    // with no side column the "How many?" box is a low strip under the mat (the picture stays wide and short: big objects)
    const row = !hasSide, hmH = row ? 150 : HM + 30 + two * 92;
    const matW = Math.max(L.w + 2 * M, row ? 640 + two * 236 : 520), matH = Math.max(L.h + 2 * M, row ? 240 : 300, hasSide ? sideH + 24 + hmH + 4 : 0);
    const sideX = matW + 24, trackY = matH + 24, trackH = s.track ? 90 : 0;
    const hmY = hasSide ? sideH + 24 : trackY + (trackH ? trackH + 10 : 0), hx = hasSide ? sideX : 4;
    const W = hasSide ? matW + sideW + 24 + 8 : matW + 8, H = hasSide ? matH + (trackH ? trackH + 30 : 0) + 8 : hmY + hmH + 8;
    const sideAt = i => [sideX + M + (i % 3) * P + P / 2, M + Math.floor(i / 3) * (P + BADGE) + P / 2 + BADGE];
    return { L, matW, matH, hasSide, sideW, sideX, sideH, trackY, trackH, hmY, hmH, hx, two, row, W, H, sideAt, ox: (matW - L.w) / 2, oy: (matH - L.h) / 2 };
  }
  // where each object is drawn (its own place on the mat when it was dragged; its slot otherwise)
  function posOf(s, G) {
    const m = {}; let k = 0, j = 0;
    s.it.forEach(it => { if (it.side) { m[it.id] = G.sideAt(j++); return; } const sl = G.L.o[k++]; m[it.id] = it.x != null ? [it.x, it.y] : [G.ox + sl[0], G.oy + sl[1]]; });
    return m;
  }
  const label = (s, n) => P1.kindWord(s.kraw, n);
  const def = {
    key: 'countmat', title: 'Counting mat', icon: '🍎', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-countmat',
    winW: (ctx, AW) => Math.min(AW * 0.82, Math.max(760, geo(ctx.s).W * 1.1 + 60)),
    swatches: [['#e53935', 'Red'], ['#fdd835', 'Yellow']].concat(TK.util.COLORS.filter(c => !/E53935|FDD835/i.test(c[0]))),
    init(cfg) {
      const n = clamp(int(cfg.n, Object.keys(cfg).length ? 7 : 7), 0, 30), lay = LAYS.includes(cfg.layout) ? cfg.layout : 'line';
      const it = Array.from({ length: n }, (_, i) => ({ id: i, n: 0 }));
      const tg = cfg.target != null ? clamp(int(cfg.target, 0), 0, 30) : null;
      return { it, nid: n, kraw: String(cfg.kind || 'counter'), kind: P1.kindOf(cfg.kind), lay, seed: 7, from: clamp(int(cfg.start_from, 0), 0, 100), target: tg,
        done: cfg.done_side === true, speak: cfg.speak !== false, track: cfg.track === true, hide: false, rev: { c: true, tg: true, p: true } };
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.it)) s.it = []; s.nid = Math.max(s.nid || 0, ...s.it.map(x => x.id + 1), 0); },
    read(ctx) {
      const s = ctx.s;
      if (s.target != null) return [{ k: 'p', label: 'On the plate', val: String(side(s).length), big: true }, { k: 'tg', label: 'Give me', val: String(s.target) }];
      return [{ k: 'n', label: 'How many?', val: String(s.it.length + s.from), big: true }, { k: 'c', label: 'Counted', val: String(cnt(s)) }];
    },
    edit: {
      n: ctx => ({ title: 'How many objects? (0 to 30)', value: ctx.s.it.length, ok: v => Number.isInteger(v) && v >= 0 && v <= 30 ? def.setN(ctx, v) : false, bad: 'Up to 30 objects' }),
      tg: ctx => ({ title: 'Give me how many? (0 to 30)', value: ctx.s.target, ok: v => Number.isInteger(v) && v >= 0 && v <= 30 ? void (ctx.s.target = v) : false }),
    },
    settings: { lay: ctx => ({ title: 'Put them in', value: ctx.s.lay, choice: [['line', 'A line'], ['array', 'Rows (an array)'], ['ring', 'A ring'], ['scatter', 'Scattered']], ok: v => { ctx.s.lay = v; def.clear(ctx.s); ctx.s.it.forEach(x => { delete x.x; delete x.y; }); } }) },
    extras(ctx) {
      const s = ctx.s;
      return `<span class="wy-set small">In <button type="button" data-f="lay" title="How the objects are laid out" aria-label="Layout: ${esc(s.lay)}">${esc({ line: 'a line', array: 'rows', ring: 'a ring', scatter: 'a scatter' }[s.lay])}</button></span>` +
        `<button type="button" class="wy-tb" data-spk="1" aria-pressed="${s.speak}" title="${s.speak ? 'Numbers are spoken: tap to turn off' : 'Speech is off: tap to turn on'}" aria-label="Speak the numbers">${TK.util.icon(s.speak ? 'speak' : 'mute')}<span>${s.speak ? 'Speak' : 'Quiet'}</span></button>`;
    },
    headClick(ctx, b) { if (b.dataset.spk) { ctx.s.speak = !ctx.s.speak; ctx.draw(); } },
    setN(ctx, v) { const s = ctx.s; while (s.it.length < v) s.it.push({ id: s.nid++, n: 0 }); while (s.it.length > v) { const x = s.it.pop(); delete s.col[x.id]; } },
    clear(s) { s.it.forEach(x => { x.n = 0; }); if (s.target == null) s.it.forEach(x => { if (!s.done) x.side = false; }); },
    note(ctx) {
      const s = ctx.s, c = cnt(s), n = s.it.length;
      if (s.target != null) { const p = side(s).length; return p >= s.target && s.target ? `<b>Is that ${s.target}? Count to check.</b>` : `Drag ${W2.plural(s.target, label(s, 1), label(s, 2))} onto the plate, one at a time.`; }
      if (n && c === n) return `<b>The last number is ${c + s.from}: there are ${c + s.from} ${esc(label(s, c + s.from))}.</b>`;
      return c ? `${c} counted. ${n - c} more to count.` : `Tap each ${esc(label(s, 1))} once to count it.`;
    },
    summary: ctx => { const s = ctx.s; return { n: s.it.length, kind: s.kind, lay: s.lay, counted: cnt(s), order: s.it.filter(x => x.n).sort((a, b) => a.n - b.n).map(x => x.id), side: side(s).length, target: s.target, hide: s.hide, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), pos = posOf(s, G), sel = new Set(ctx.sel && ctx.sel.ids || []), wig = ctx.wig; ctx.wig = null;
      let g = `<rect class="cm-mat${ctx.sel && ctx.sel.mat ? ' hi' : ''}" data-mat="1" x="4" y="4" width="${G.matW - 8}" height="${G.matH - 8}" rx="22"/>`;
      if (G.hasSide) g += `<rect class="cm-tray" data-side="1" x="${G.sideX}" y="4" width="${G.sideW}" height="${G.sideH}" rx="${s.target != null ? 60 : 22}"/>` + T(G.sideX + G.sideW / 2, 30, s.target != null ? 'Plate' : 'Counted', 24, 't-muted');
      const left = ctx.left ? new Set(ctx.left) : null; ctx.left = null;
      s.it.forEach(it => {
        const [x, y] = pos[it.id], fill = s.col[it.id] || P1.kindCol(s.kraw);
        g += `<g class="cm-o${it.n ? ' on' : ''}${sel.has(it.id) ? ' sel' : ''}${wig === it.id ? ' wig' : ''}${left && left.has(it.id) ? ' left' : ''}" data-o="${it.id}">` +
          `<circle class="cm-glow" cx="${x}" cy="${y}" r="${S / 2 + 10}"/>${P1.pic(s.kraw, fill, x - S / 2, y - S / 2, S)}<rect class="w2-hit" x="${x - P / 2 + 8}" y="${y - P / 2 + 8}" width="${P - 16}" height="${P - 16}" rx="16"/>`;
        if (it.n) g += `<g class="cm-badge"><circle cx="${x}" cy="${y - S / 2 - 22}" r="23"/>${T(x, y - S / 2 - 21, String(it.n + s.from), 26, '')}</g>`;
        g += '</g>';
      });
      if (s.hide) g += `<g data-cover="1"><rect class="cm-cover" x="4" y="4" width="${G.matW - 8}" height="${G.matH - 8}" rx="22"/>${T(G.matW / 2, G.matH / 2, 'How many were there? Tap to look', 30, 'cm-cover-t')}</g>`;
      if (s.track) { const m = Math.max(10, s.it.length), w = Math.min(70, (G.W - 16) / m); for (let i = 0; i < m; i++) g += `<rect class="cm-tk${i < cnt(s) ? ' on' : ''}" x="${8 + i * w}" y="${G.trackY}" width="${w}" height="${G.trackH - 20}"/>` + T(8 + i * w + w / 2, G.trackY + (G.trackH - 20) / 2, String(i + 1 + s.from), Math.min(28, w * 0.5), 't-ink'); }
      // the big "How many?" box: the count, the numeral and the amount (ten-frame dots) side by side
      const total = s.target != null ? side(s).length : s.it.length + s.from, k = s.target != null ? 'p' : 'n', shw = ctx.shown(k), y0 = G.hmY;
      const hx = G.hx, hw = G.row ? G.matW - 8 : G.sideW, R = G.row;      // a strip under the mat (R) or a box in the right column
      g += `<g data-hm="1"><rect class="cm-hm" x="${hx}" y="${y0}" width="${hw}" height="${G.hmH}" rx="24"/>` + T(hx + 130, R ? y0 + G.hmH / 2 : y0 + 50, s.target != null ? 'On the plate' : 'How many?', 32, 't-ink') + '</g>';
      g += W2.qbox(R ? hx + 340 : hx + hw - 100, R ? y0 + G.hmH / 2 : y0 + 96, 150, R ? 126 : 150, k, shw, String(total), R ? 84 : 96, 'cm-big');
      if (shw && total <= 20) for (let f = 0; f < G.two; f++) for (let i = 0; i < 10; i++) { const fx = R ? hx + 450 + f * 236 + (i % 5) * 44 : hx + 30 + (i % 5) * 44, fy = R ? y0 + G.hmH / 2 - 44 + Math.floor(i / 5) * 44 : y0 + HM + f * 92 + Math.floor(i / 5) * 44; g += `<rect class="cm-tf" x="${fx}" y="${fy}" width="44" height="44"/>` + (f * 10 + i < total ? `<circle class="cm-tfd" cx="${fx + 22}" cy="${fy + 22}" r="15"/>` : ''); }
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
    objActs(ctx, ref) {
      const s = ctx.s, it = s.it.find(x => x.id === ref.id); if (!it) return null; ctx.sel = { ids: [it.id] };
      const acts = [];
      if (s.target != null) acts.push(it.side ? { id: 'back', ic: 'back', label: 'Back to the pile', hint: 'The plate counts again', pri: true, close: true, run: () => this.back(ctx, it.id) }
        : { id: 'plate', ic: 'next', label: 'Put it on the plate', hint: 'Or drag it onto the plate', pri: true, close: true, run: () => this.toSide(ctx, it.id) });
      else if (it.n) acts.push({ id: 'uncount', ic: 'undo', label: `Take back ${it.n + s.from}`, hint: 'Takes back this count and every one after it', pri: true, close: true, run: () => this.uncount(ctx, it.id) });
      else acts.push({ id: 'count', ic: 'tap', label: 'Count it', hint: 'Or just tap it', pri: true, close: true, run: () => this.count(ctx, it.id) });
      acts.push(W2.colAct(() => s.col[it.id] || null, x => this.setCol(ctx, 'o' + it.id, x), 'Pick any color for this one'));
      if (s.done && !it.side && s.target == null) acts.push({ id: 'side', ic: 'next', label: 'Move it to Counted', hint: 'Counted ones go to the side, so none are missed', close: true, run: () => this.toSide(ctx, it.id) });
      acts.push({ id: 'take', ic: 'minus', label: 'Take it away', hint: 'Or drag it off the mat', close: true, run: () => this.take(ctx, [it.id]) });
      return { title: it.n ? `${label(s, 1)}: ${it.n + s.from}` : label(s, 1), acts: acts.slice(0, 4) };
    },
    matActs(ctx) {
      const s = ctx.s; ctx.sel = { mat: true };
      return { title: W2.plural(s.it.length, label(s, 1), label(s, 2)), acts: [
        { id: 'again', ic: 'reset', label: 'Count again', hint: 'Clears the counts: start from the other end', pri: true, dis: !cnt(s) && !side(s).length, why: 'Nothing is counted yet', run: () => { this.clear(s); s.it.reverse(); s.rev.n = false; } },
        { id: 'mix', ic: 'split', label: 'Mix them up', hint: 'Same objects, new places: are there more now?', dis: s.it.length < 2, why: 'Mix needs 2 or more', run: () => this.mix(ctx) },
        { id: 'add', ic: 'plus', label: `Add 1 more ${label(s, 1)}`, hint: '1 more: the next number', dis: s.it.length >= 30, why: 'Up to 30 objects', run: () => { s.it.push({ id: s.nid++, n: 0 }); s.rev.n = false; } },
        { id: 'hide', ic: 'eyeoff', label: s.hide ? 'Show them again' : 'Hide them', hint: '"How many were there?"', run: () => { s.hide = !s.hide; } }] };
    },
    groupActs(ctx, ref) {
      const s = ctx.s; ref.ids = ref.ids.filter(i => s.it.some(x => x.id === i)); if (!ref.ids.length || ref.gone) return null; ctx.sel = { ids: ref.ids };
      return { title: `${W2.plural(ref.ids.length, label(s, 1), label(s, 2))} circled`, acts: [
        { id: 'count', ic: 'tap', label: 'Count them', hint: 'One number each, in order', pri: true, dis: ref.ids.every(i => s.it.find(x => x.id === i).n), why: 'They are all counted', run: () => ref.ids.forEach(i => this.count(ctx, i)) },
        W2.colAct(() => s.col[ref.ids[0]] || null, x => ref.ids.forEach(i => this.setCol(ctx, 'o' + i, x)), 'Show this group in one color', 'Color them'),
        { id: 'take', ic: 'minus', label: 'Take them away', hint: 'Takes away the circled ones', close: true, run: () => { this.take(ctx, ref.ids); ref.gone = true; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s;
      if (el.closest && el.closest('[data-cover]')) return ctx.act(() => { s.hide = false; });
      const q = el.closest && el.closest('[data-q], [data-hm]');
      if (q) { const k = s.target != null ? 'p' : 'n', left = s.target == null ? s.it.filter(x => !x.n).map(x => x.id) : [];
        if (left.length && !ctx.shown(k)) { ctx.left = left; ctx.draw(); return ctx.toast(`${left.length} more to count`); }
        s.rev[k] = !ctx.shown(k); if (s.all && !s.rev[k]) s.all = false; return ctx.draw(); }
      const o = el.closest && el.closest('[data-o]');
      if (o) {
        const id = +o.dataset.o, it = s.it.find(x => x.id === id);
        if (it && !it.n && s.target == null) return ctx.act(() => this.count(ctx, id));
        if (it && it.n) { this.say(ctx, it.n + (it.side && s.target != null ? 0 : s.from)); ctx.wig = id; }
        ctx.sel = { ids: [id] }; ctx.draw(); return ctx.bubble(at, () => this.objActs(ctx, { id }));
      }
      if (el.closest && el.closest('svg')) { ctx.sel = { mat: true }; ctx.draw(); return ctx.bubble(at, () => this.matActs(ctx)); }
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
        ring: (ids, r, e) => { const ref = { ids }; ctx.sel = { ids }; ctx.draw(); ctx.bubble(pt(e), () => this.groupActs(ctx, ref)); },
        inside: rr => { const s = ctx.s, G = geo(s), pos = posOf(s, G), ids = []; s.it.forEach(it => { const [x, y] = pos[it.id], inn = W1.inRect(rr, x, y); const el = v.box.querySelector(`[data-o="${it.id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(it.id); }); return ids; },
        good: ids => ids.length > 0,
        noRing: el => !!(el.closest && el.closest('[data-q], [data-hm], [data-cover]')),
      });
    },
    objC(ctx, i) { const s = ctx.s, G = geo(s), pos = posOf(s, G), it = s.it[clamp(i, 0, s.it.length - 1)]; return it ? P2S(ctx, pos[it.id][0], pos[it.id][1]) : P2S(ctx, G.matW / 2, G.matH / 2); },
    help: [
      { demo: 'tap', say: 'Tap each one once to count it. It lights up and its number is said. It cannot be counted twice.', show: ctx => ({ tap: true, pts: [def.objC(ctx, 0)] }) },
      { demo: 'field', say: 'The last number tells how many. Tap the ? in the big box to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-svg [data-q]') || def.objC(ctx, 0)] }) },
      { demo: 'drag', say: 'Drag one to move it, onto the plate or the Counted side, or off the mat to take it away.', show: ctx => { const G = geo(ctx.s); return { pts: [def.objC(ctx, 0), P2S(ctx, G.hasSide ? G.sideX + G.sideW / 2 : G.matW - 60, 120)] }; } },
      { demo: 'circle', say: 'Draw a ring around some to count them, color them or take them away.', show: ctx => { const p = def.objC(ctx, 0), G = geo(ctx.s), pos = posOf(ctx.s, G), f = ctx.s.it[0]; const c = f ? pos[f.id] : [G.matW / 2, G.matH / 2]; void p; return { pts: ellipse(ctx, c[0] + P / 2, c[1], P * 1.2, P * 0.6) }; } },
      { demo: 'tap', say: 'Tap the mat to count again, mix them up, add 1 more or hide them.', show: ctx => { const G = geo(ctx.s); return { tap: true, pts: [P2S(ctx, 20, G.matH - 20)] }; } },
    ],
    tips: ['Model first: "I touch each one and say a number." Tap slowly: the last number tells how many.',
      'Mix them up (tap the mat): "Are there more now? Let\'s count." The count stays the same.',
      '"Did you miss any?" Tap the big ? before everything is counted: the ones left are outlined.',
      'Hide them (tap the mat): "How many were there?" Then tap to look.'],
    coach: [
      { at: ctx => { const p = def.objC(ctx, 0); return p ? { left: p[0] - 50, top: p[1] - 50, right: p[0] + 50, bottom: p[1] + 50, width: 100, height: 100 } : null; }, say: 'Tap each one once to count it.', side: 'below' },
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.hx, G.hmY, G.sideW, G.hmH); }, say: 'The last number tells how many.', side: 'above' },
      HELPBTN],
    geo, slots, cnt,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    countmat: ['🍎 Counting mat', c => TK.open('countmat', c)],
  });
})();
