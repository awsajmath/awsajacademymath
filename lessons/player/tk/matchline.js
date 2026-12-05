/* Kit tool: matchline (Match and compare: one-to-one lines). New key (planned in tools_catalog.py, built here).
   Set-up keys: { k: 'matchline', a, b, kind_a, kind_b, spread: "even"|"tricky", mode: "objects"|"towers"|"lengths", label }.
   objects: two rows of pictures (a on top, b below); draw lines to match them one to one; what is left over glows.
     spread "tricky" spreads the smaller row out so it looks longer. b: "?" starts the bottom row empty: students build it.
   towers: two cube towers (a and b cubes) side by side; tricky stands the right tower on a step. lengths: two rows of
   pictures packed end to end (a and b long); tricky starts the bottom row further along. Up to 20 in a row.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Each row's count is a "?" box beside it (tap it = show it, tap
   again = hide it). Taps act at once: objects: tap a picture = match it to the nearest free one in the other row (tap a
   matched one = take its line off); tap the space around the rows = match them all; the empty bottom row ("?") = add one.
   towers and lengths: tap a tower or a row = line them up (then match). Drags stay: objects: drag from a picture to one in
   the other row = a matching line; lengths: drag a row along; towers: drag a tower up or down. Under the picture: Match them
   all; the verdict ("Which has more?") is the "?" reading. Behind the gear: Top (or Left) − / +, Bottom (or Right)
   − / +, Model (Objects, Towers, Lengths), Spread them out / Line them up, Take the lines off. Show steps: match one pair at
   a time (towers and lengths: line them up, then match), then which has more. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PC = window.AwsajPC; if (!TK || !W1 || !W2 || !PC) return;
  const { clamp, int, NS, P2S, elC, HELPBTN, size, esc } = TK.util;
  const MAX = 20, TB = 540, CUBE = ['#e5484d', '#3b7dd8'], X0 = 150;
  const KW = { cups: 'cup', saucers: 'saucer', buns: 'bun', apples: 'apple', cubes: 'cube', counters: 'counter' };
  const kindOf = k => { const t = String(k || 'counter').toLowerCase().trim(); const x = KW[t] || t; return PC.hasKind(x) ? x : PC.hasKind(x.replace(/s$/, '')) ? x.replace(/s$/, '') : 'counter'; };
  const plural = (n, k) => W2.plural(n, k, k === 'teddy' ? 'teddies' : k === 'fish' ? 'fish' : k === 'sweet' ? 'sweets' : /(sh|ch|x|s)$/.test(k) ? k + 'es' : k + 's');
  const WORDS = { objects: ['Top row', 'Bottom row', 'Which has more?', 'more', 'fewer'], lengths: ['Top row', 'Bottom row', 'Which is longer?', 'longer', 'shorter'], towers: ['Left tower', 'Right tower', 'Which is taller?', 'taller', 'shorter'] };
  /* the rows' geometry (objects, lengths): few pictures draw big, and the drawing is only as wide as the rows need
     (no empty margin): { W, z (picture size), even (spacing), YA, YB (the rows' middles), H } */
  function geo(s) {
    if (s.mode === 'towers') return { W: 1120, H: TB + 110 };
    const m = Math.max(s.A.length, s.B.length, 1) + (s.mode === 'lengths' ? Math.max(s.offA, s.offB) : 0);
    const even = clamp(980 / m, 40, s.mode === 'lengths' ? 140 : 156), z = s.mode === 'lengths' ? even : Math.min(136, even - 10);
    const W = clamp(Math.round(X0 + 30 + m * even * (s.tricky && s.mode === 'objects' ? 1.35 : 1)), 640, 1120);
    const YA = 22 + z / 2 + 16, YB = YA + z + 110;
    return { W, z, even, YA, YB, H: YB + z / 2 + 40 };
  }
  const def = {
    key: 'matchline', title: 'Match and compare', icon: '🔗', place: 'tab', kit: 'Counting', ctrlAt: 'under', headH: 0, winId: 'p-matchline',
    winW: (ctx, AW) => Math.min(AW * 0.6, 980),
    init(cfg) {
      const mode = ['towers', 'lengths'].includes(String(cfg.mode)) ? String(cfg.mode) : 'objects';
      const bq = typeof cfg.b === 'string' && cfg.b.trim() === '?', a = clamp(int(cfg.a, 5), 0, MAX), b = bq ? 0 : clamp(int(cfg.b, 3), 0, MAX);
      const ka = kindOf(cfg.kind_a || cfg.kind), kb = kindOf(cfg.kind_b || cfg.kind_a || cfg.kind), tricky = String(cfg.spread || '') === 'tricky';
      let id = 0; const A = Array.from({ length: a }, () => id++), B = Array.from({ length: b }, () => id++);
      const bans = bq ? clamp(int(cfg.answer, a), 0, MAX) : null;
      return { mode, A, B, nid: id, ka, kb, bq, bans, tricky, links: [], match: false, offA: 0, offB: tricky && mode !== 'objects' ? (mode === 'towers' ? 3 : 2) : 0, rev: {} };
    },
    fix(ctx) { const s = ctx.s; s.links = (s.links || []).filter(([x, y]) => s.A.includes(x) && s.B.includes(y)); },
    words: s => WORDS[s.mode],
    verdict(s) {
      const a = s.A.length, b = s.B.length, w = this.words(s), d = Math.abs(a - b);
      if (a === b) return { val: 'The same', txt: s.mode === 'objects' ? 'The same: every one has a partner.' : `The same ${s.mode === 'towers' ? 'height' : 'length'}.` };
      const big = a > b ? w[0].toLowerCase() : w[1].toLowerCase(), k = a > b ? s.ka : s.kb;
      if (s.mode === 'objects') return { val: `${a > b ? 'Top' : 'Bottom'}: ${d} more`, txt: `${plural(d, k).replace(/^(\d+)/, '$1 more')} in the ${big}. The ${a > b ? w[1].toLowerCase() : w[0].toLowerCase()} has fewer.` };
      return { val: `${a > b ? w[0] : w[1]}`, txt: `The ${big} is ${w[3]}, by ${s.mode === 'towers' ? W2.plural(d, 'cube') : W2.plural(d, k)}.` };
    },
    // each row's count is a "?" box on the picture: only the verdict is a reading
    read(ctx) { const s = ctx.s; return [{ k: 'm', label: this.words(s)[2], val: this.verdict(s).val, big: true }]; },
    // what the model shows (tools_touch_test): the counts and the verdict on show, the numbers in the words
    shows(ctx) {
      const s = ctx.s, out = [];
      if (ctx.shown('a')) out.push(String(s.A.length)); if (ctx.shown('b')) out.push(String(s.B.length));
      if (ctx.shown('m')) out.push(this.verdict(s).val);
      out.push(...(String(this.note(ctx)).match(/\d+/g) || []));
      return out;
    },
    // a bottom row that is the problem's answer starts empty ("?"): students build it
    hideAnswer(cfg, A) { if (cfg.b != null && !(typeof cfg.b === 'string' && cfg.b.trim() === '?') && A.hit(int(cfg.b, -1))) { cfg.answer = int(cfg.b, 0); cfg.b = '?'; } return cfg; },
    setN(s, r, v) { while (s[r].length > v) this.take(s, r, s[r][s[r].length - 1]); while (s[r].length < v) s[r].push(s.nid++); },
    take(s, r, id) { s[r] = s[r].filter(x => x !== id); s.links = s.links.filter(l => l[r === 'A' ? 0 : 1] !== id); delete s.col[(r === 'A' ? 'a' : 'b') + id]; },
    link(s, x, y) { s.links = s.links.filter(l => l[0] !== x && l[1] !== y); s.links.push([x, y]); },
    matchAll(s) { if (s.mode !== 'objects') { s.match = true; s.offA = s.offB = 0; return; } s.links = []; s.A.forEach((x, i) => { if (i < s.B.length) s.links.push([x, s.B[i]]); }); },
    // objects: match picture id of row r to the nearest free one in the other row (false: none is free)
    matchOne(s, r, id) {
      const other = r === 'A' ? 'B' : 'A', free = s[other].filter(x => !s.links.some(l => l[other === 'A' ? 0 : 1] === x)); if (!free.length) return false;
      const P = this.pos(s), x = P[r][s[r].indexOf(id)][0];
      const best = free.reduce((m, o) => { const d = Math.abs(P[other][s[other].indexOf(o)][0] - x); return !m || d < m.d ? { o, d } : m; }, null);
      if (r === 'A') this.link(s, id, best.o); else this.link(s, best.o, id);
    },
    allMatched(s) { return s.mode === 'objects' ? s.links.length >= Math.min(s.A.length, s.B.length) && (s.A.length || s.B.length) : s.match; },
    note(ctx) {
      const s = ctx.s;
      if (s.bq && !s.B.length) return 'Make the bottom row: tap it to add one.';
      if (this.allMatched(s) || s.all) return esc(this.verdict(s).txt).replace(/(\d+)/, n => ctx.shown('m') ? n : '?');
      return s.mode === 'objects' ? 'Drag a line from each one to a partner.' : s.mode === 'towers' ? 'Line up the bottoms, then match the cubes.' : 'Line up the ends, then match them.';
    },
    controls(ctx) {
      const s = ctx.s, w = this.words(s), T = s.mode === 'towers', O = s.mode === 'objects';
      const row = (r, k) => ({ t: 'step', k, label: T ? (r === 'A' ? 'Left' : 'Right') : (r === 'A' ? 'Top' : 'Bottom'), val: s[r].length, min: 0, max: MAX, opt: true,
        inc: () => { s[r].push(s.nid++); }, dec: () => this.take(s, r, s[r][s[r].length - 1]) });
      void w;
      return [row('A', 'a'), row('B', 'b'),
        { t: 'btn', k: 'all', label: O ? 'Match them all' : T ? 'Match the cubes' : 'Match them', html: 'Match all', ic: 'join', pri: !this.allMatched(s), dis: !s.A.length || !s.B.length, why: 'A row is empty', run: () => this.matchAll(s) },
        { t: 'seg', k: 'mode', label: 'Model', val: s.mode, opt: true, opts: [['objects', 'Objects'], ['towers', 'Towers'], ['lengths', 'Lengths']], pick: v => { s.mode = v; s.links = []; s.match = false; s.offA = 0; s.offB = s.tricky && v !== 'objects' ? (v === 'towers' ? 3 : 2) : 0; ctx.sel = null; } },
        O ? { t: 'btn', k: 'spread', label: s.tricky ? 'Line them up' : 'Spread them out', ic: 'split', opt: true, run: () => { s.tricky = !s.tricky; } }
          : { t: 'btn', k: 'line', label: T ? 'Line up the bottoms' : 'Line up the ends', ic: 'split', opt: true, dis: !s.offA && !s.offB, why: 'They are already lined up', run: () => { s.offA = s.offB = 0; } },
        { t: 'btn', k: 'clear', label: 'Take the lines off', ic: 'trash', opt: true, dis: O ? !s.links.length : !s.match, why: 'There are no lines', run: () => { s.links = []; s.match = false; } }];
    },
    // Show steps: match one pair at a time (towers, lengths: line them up, then match), then which has more
    // Show steps (Tim, 4 Dec): one pair a step (a group of pairs when there are many), both lit, with the pairs so far;
    // then what is left over, lit, and which has more
    steps(ctx) {
      const s = ctx.s, out = [], v = this.verdict(s).txt, build = s.bq && !s.B.length && s.bans;
      const A = s.A.slice(), B = build ? Array.from({ length: s.bans }, (_, i) => s.nid + i) : s.B.slice();
      const it = k => [`[data-it="${k}"] .w2-hit`, `rect[data-it="${k}"]`], n = Math.min(A.length, B.length);
      const kA = s.mode === 'towers' ? 'cube' : s.ka, kB = s.mode === 'towers' ? 'cube' : s.kb;
      if (build) out.push({ say: `Make the bottom row: ${plural(s.bans, s.kb)}.`, run: S => { this.setN(S, 'B', S.bans); }, hi: B.map(id => it('b' + id)).flat() });
      if (s.mode === 'objects') {
        const g = Math.max(1, Math.ceil(n / 8));
        for (let i = 0; i < n; i += g) { const j = Math.min(n, i + g), ps = Array.from({ length: j - i }, (_, k) => i + k);
          out.push({ say: (j - i === 1 ? `1 ${kA} on top matches 1 ${kB} below.` : `${j - i} on top match ${j - i} below.`) + ` ${W2.plural(j, 'pair')} so far.`,
            run: S => { ps.forEach(k => { if (S.A[k] != null && S.B[k] != null) this.link(S, S.A[k], S.B[k]); }); }, hi: ps.map(k => it('a' + A[k]).concat(it('b' + B[k]))).flat() }); }
      } else {
        if (s.offA || s.offB) out.push({ say: s.mode === 'towers' ? 'Line up the bottoms.' : 'Line up the ends.', run: S => { S.offA = S.offB = 0; }, hi: ['[data-row] .w2-hit', '.ml-row'] });
        out.push({ say: `${s.mode === 'towers' ? 'Match the cubes across' : 'Match them across'}: ${W2.plural(n, 'pair')}.`, run: S => this.matchAll(S), hi: A.slice(0, n).map(id => it('a' + id)).concat(B.slice(0, n).map(id => it('b' + id))).flat() });
      }
      const left = A.length > n ? A.slice(n).map(id => 'a' + id) : B.slice(n).map(id => 'b' + id);
      out.push({ say: build ? 'The same: every one has a partner.' : (left.length ? `${left.length} left over. ` : '') + v, run: S => { this.matchAll(S); S.rev.a = S.rev.b = S.rev.m = true; }, hi: left.length ? left.map(it).flat() : ['[data-q] rect.w2-hit'] });
      return out.length > 10 ? out.slice(0, 9).concat(out.slice(-1)) : out;
    },
    answer(ctx, on) {
      const s = ctx.s;
      if (on) { s.ansL = JSON.stringify({ B: s.B, nid: s.nid, links: s.links, match: s.match, offA: s.offA, offB: s.offB }); if (s.bq && !s.B.length && s.bans) this.setN(s, 'B', s.bans); this.matchAll(s); }
      else if (s.ansL) { Object.assign(s, JSON.parse(s.ansL)); delete s.ansL; }
    },
    summary(ctx) { const s = ctx.s; return { mode: s.mode, a: s.A.length, b: s.B.length, kinds: [s.ka, s.kb], links: s.links.length, match: s.match, tricky: s.tricky, offA: s.offA, offB: s.offB, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // ------------------------------------------------------------- where everything is
    pos(s) {
      const a = s.A.length, b = s.B.length, G = geo(s);
      if (s.mode === 'towers') { const m = Math.max(a, b, 1), q = Math.min(46, 400 / (m + Math.max(s.offA, s.offB))); return { q, A: s.A.map((_, i) => [380, TB - (s.offA + i + 0.5) * q]), B: s.B.map((_, i) => [740, TB - (s.offB + i + 0.5) * q]) }; }
      const { z, even, YA, YB, W } = G;
      if (s.mode === 'lengths') return { z, A: s.A.map((_, i) => [X0 + (s.offA + i + 0.5) * z, YA]), B: s.B.map((_, i) => [X0 + (s.offB + i + 0.5) * z, YB]) };
      if (!s.tricky || a === b && a < 2) return { z, A: s.A.map((_, i) => [X0 + (i + 0.5) * even, YA]), B: s.B.map((_, i) => [X0 + (i + 0.5) * even, YB]) };
      const few = a <= b ? 'A' : 'B', nf = Math.min(a, b), tight = z + 6, wide = nf > 1 ? Math.max(tight, Math.min(W - X0 - 30 - z, (Math.max(a, b) * tight) * 1.35) / (nf - 1)) : 0;
      const row = (r, n) => Array.from({ length: n }, (_, i) => [X0 + z / 2 + i * (r === few ? wide : tight), r === 'A' ? YA : YB]);
      return { z, A: row('A', a), B: row('B', b) };
    },
    // a row's count: a "?" box until shown (tap it)
    qbox(ctx, k, x, y, n) {
      const on = ctx.shown(k);
      return `<g data-q="${k}" aria-label="${on ? n : 'How many? Tap to show'}"><rect class="w2-hit" x="${x - 58}" y="${y - 50}" width="116" height="100" rx="14"/><rect class="${on ? 'abox' : 'qbox'}" x="${x - 50}" y="${y - 42}" width="100" height="84" rx="14"/>` +
        `<text class="${on ? 'atxt' : 'qtxt'}" x="${x}" y="${y + 2}" font-size="54" text-anchor="middle" dominant-baseline="middle">${on ? n : '?'}</text></g>`;
    },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), P = this.pos(s), sel = ctx.sel || {}, done = this.allMatched(s), W = G.W, H = G.H;
      const lefts = new Set(); if (done || s.all) { if (s.mode === 'objects') { const la = new Set(s.links.map(l => l[0])), lb = new Set(s.links.map(l => l[1])); s.A.forEach(x => { if (!la.has(x)) lefts.add('a' + x); }); s.B.forEach(x => { if (!lb.has(x)) lefts.add('b' + x); }); }
        else { const n = Math.min(s.A.length, s.B.length); s.A.slice(n).forEach(x => lefts.add('a' + x)); s.B.slice(n).forEach(x => lefts.add('b' + x)); } }
      let g = `<rect class="ml-mat" data-mat="1" x="6" y="6" width="${W - 12}" height="${H - 12}" rx="20"/>`;
      if (s.mode === 'towers') {
        const q = P.q;
        [['A', 380, s.offA], ['B', 740, s.offB]].forEach(([r, cx, off]) => {
          const top = TB - (off + s[r].length) * q - 20;
          g += `<g data-row="${r}"${sel.row === r ? ' class="sel"' : ''}><rect class="w2-hit" x="${cx - 90}" y="${Math.min(top, TB - 60)}" width="180" height="${TB + 30 - Math.min(top, TB - 60)}" rx="16"/>`;
          if (off) g += `<rect class="ml-step" x="${cx - 70}" y="${TB - off * q}" width="140" height="${off * q}" rx="6"/>`;
          s[r].forEach((id, i) => { const [x, y] = P[r][i], k = (r === 'A' ? 'a' : 'b') + id; g += `<rect class="ml-cube${lefts.has(k) ? ' left' : ''}" data-it="${k}" x="${x - 44}" y="${y - q / 2}" width="88" height="${q}" style="fill:${s.col[k] || CUBE[r === 'A' ? 0 : 1]}"/>`; });
          g += `<text class="w2-lab" x="${cx - 60}" y="${TB + 56}" font-size="28" text-anchor="middle" pointer-events="none">${r === 'A' ? 'Left' : 'Right'}</text></g>`;
          g += this.qbox(ctx, r === 'A' ? 'a' : 'b', cx + 50, TB + 56, s[r].length);
        });
        g += `<line class="ml-base" x1="200" x2="920" y1="${TB}" y2="${TB}"/>`;
        if (s.match) for (let i = 0; i < Math.min(s.A.length, s.B.length); i++) { const a = P.A[i], b = P.B[i]; g += `<line class="ml-link dash" x1="${a[0] + 44}" y1="${a[1]}" x2="${b[0] - 44}" y2="${b[1]}"/>`; }
      } else {
        const z = P.z;
        ['A', 'B'].forEach(r => { const y = r === 'A' ? G.YA : G.YB, k0 = r === 'A' ? s.ka : s.kb;
          g += `<g data-row="${r}"${sel.row === r ? ' class="sel"' : ''}><rect class="ml-row" x="${X0 - 14}" y="${y - z / 2 - 16}" width="${W - X0 - 6}" height="${z + 32}" rx="18"/></g>`;
          g += this.qbox(ctx, r === 'A' ? 'a' : 'b', 70, y, s[r].length);
          if (s.bq && r === 'B' && !s.B.length) g += `<text class="w2-lab" x="${(X0 + W) / 2}" y="${y + 2}" font-size="30" text-anchor="middle" dominant-baseline="middle" pointer-events="none">Tap here to add one</text>`;
          s[r].forEach((id, i) => { const [x, yy] = P[r][i], k = (r === 'A' ? 'a' : 'b') + id;
            g += `<g class="ml-it${lefts.has(k) ? ' left' : ''}${sel.it === k ? ' sel' : ''}" data-it="${k}"><rect class="w2-hit" x="${x - z / 2 - 3}" y="${yy - z / 2 - 3}" width="${z + 6}" height="${z + 6}" rx="12"/>` +
              (lefts.has(k) ? `<circle class="ml-glow" cx="${x}" cy="${yy}" r="${z / 2 + 4}"/>` : '') + PC.pic(k0, s.col[k] || PC.kindCol(k0), x - z / 2 + 2, yy - z / 2 + 2, z - 4) + '</g>'; });
        });
        if (s.mode === 'objects') s.links.forEach(([x, y]) => { const i = s.A.indexOf(x), j = s.B.indexOf(y); if (i < 0 || j < 0) return; const a = P.A[i], b = P.B[j];
          g += `<line class="ml-link" x1="${a[0]}" y1="${a[1] + z / 2 + 6}" x2="${b[0]}" y2="${b[1] - z / 2 - 6}"/>`; });
        else if (s.match) for (let i = 0; i < Math.min(s.A.length, s.B.length); i++) { const a = P.A[i], b = P.B[i]; g += `<line class="ml-link dash" x1="${a[0]}" y1="${a[1] + z / 2 + 6}" x2="${b[0]}" y2="${b[1] - z / 2 - 6}"/>`; }
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${s.A.length} and ${s.B.length} to match">${g}</svg>`;
      size(ctx, W, H);
    },
    // ------------------------------------------------------------- parts, taps
    parts: '[data-it], [data-row], [data-q]',
    rowOf: k => k[0] === 'a' ? 'A' : 'B',
    partLabel(ctx, el) { const s = ctx.s; if (el.dataset.q) return 'How many in the ' + this.words(s)[el.dataset.q === 'a' ? 0 : 1].toLowerCase(); if (el.dataset.row) return this.words(s)[el.dataset.row === 'A' ? 0 : 1]; const k = el.dataset.it, r = this.rowOf(k); return s.mode === 'towers' ? 'A cube' : 'A ' + (r === 'A' ? s.ka : s.kb); },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-it]'); return c ? c.dataset.it : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const s = ctx.s, r = id[0] === 'a' ? 'A' : 'B'; if (!/^[ab]\d+$/.test(id) || !s[r].includes(+id.slice(1))) return; if (c) s.col[id] = c; else delete s.col[id]; },
    // a tap acts at once (no pop-up): a count "?" shows (or hides); objects: a picture is matched (or its line taken off);
    // the empty "?" row gets one; towers and lengths: a tower or row lines them up; the space around: match them all
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, c = q => el.closest && el.closest(q), qb = c('[data-q]'), it = c('[data-it]'), rw = c('[data-row]');
      ctx.sel = null;
      if (qb) { const k = qb.dataset.q, on = ctx.shown(k); return ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); }
      if (rw && s.bq && rw.dataset.row === 'B' && !s.B.length) return ctx.act(() => { s.B.push(s.nid++); });
      if (s.mode !== 'objects' && (it || rw)) {
        if (!s.offA && !s.offB) return s.match ? ctx.toast(this.verdict(s).txt.replace(/\d+/, '?')) : ctx.act(() => this.matchAll(s));
        return ctx.act(() => { s.offA = s.offB = 0; });
      }
      if (it) {
        const k = it.dataset.it, r = this.rowOf(k), id = +k.slice(1);
        if (s.links.some(l => l[r === 'A' ? 0 : 1] === id)) return ctx.act(() => { s.links = s.links.filter(l => l[r === 'A' ? 0 : 1] !== id); });
        ctx.sel = { it: k };
        return ctx.act(() => { if (this.matchOne(s, r, id) === false) { ctx.toast('Every one in the other row has a partner'); return false; } });
      }
      if (rw || c('[data-mat]')) { if (!s.A.length || !s.B.length) return ctx.toast('A row is empty'); return ctx.act(() => this.matchAll(s)); }
    },
    itemAt(s, p, r) { const P = this.pos(s), z = s.mode === 'towers' ? P.q : P.z; let best = null; s[r].forEach((id, i) => { const [x, y] = P[r][i], d = Math.hypot(x - p[0], y - p[1]); if (d < Math.max(z, 60) && (!best || d < best.d)) best = { id, d }; }); return best && best.id; },
    mount(ctx) {
      const { v } = ctx;
      const pre = (a, b) => { const svg = ctx.svg(); if (!svg) return; let l = svg.querySelector('.ml-pre'); if (!l) { l = document.createElementNS(NS, 'line'); l.setAttribute('class', 'ml-pre'); svg.appendChild(l); } l.setAttribute('x1', a[0]); l.setAttribute('y1', a[1]); l.setAttribute('x2', b[0]); l.setAttribute('y2', b[1]); };
      W1.gestures(ctx, {
        grab: el => { const it = el.closest && el.closest('[data-it]'); if (it) return { k: it.dataset.it, r: this.rowOf(it.dataset.it) }; const rw = el.closest && el.closest('[data-row]'); return rw && ctx.s.mode !== 'objects' ? { r: rw.dataset.row } : null; },
        over: (ref, p) => { const s = ctx.s;
          if (s.mode === 'objects') { if (!ref.k) return null; const P = this.pos(s), i = s[ref.r].indexOf(+ref.k.slice(1)); pre(P[ref.r][i], p); const o = this.itemAt(s, p, ref.r === 'A' ? 'B' : 'A');
            v.box.querySelectorAll('.ml-it.tgt').forEach(e => e.classList.remove('tgt')); if (o != null) { const e = v.box.querySelector(`[data-it="${ref.r === 'A' ? 'b' : 'a'}${o}"]`); if (e) e.classList.add('tgt'); }
            return o != null ? { text: 'Let go to match them', go: true } : { text: 'Drag to one in the other row' }; }
          if (!ref.p0) ref.p0 = p; return { text: s.mode === 'towers' ? 'Slide the tower' : 'Slide the row', go: true }; },
        drop: (ref, p) => { const s = ctx.s;
          if (s.mode === 'objects') { const o = this.itemAt(s, p, ref.r === 'A' ? 'B' : 'A'); if (o == null || !ref.k) return ctx.draw(); const id = +ref.k.slice(1); return ctx.act(() => { if (ref.r === 'A') this.link(s, id, o); else this.link(s, o, id); }); }
          const P = this.pos(s), u = s.mode === 'towers' ? P.q : P.z, p0 = ref.p0 || p, d = Math.round((s.mode === 'towers' ? p0[1] - p[1] : p[0] - p0[0]) / u), key = ref.r === 'A' ? 'offA' : 'offB';
          ctx.act(() => { const nv = clamp(s[key] + d, 0, 6); if (nv === s[key]) return false; s[key] = nv; }); },
        noRing: () => true,
      });
    },
    itC(ctx, r, i) { const s = ctx.s, P = this.pos(s), G = geo(s); if (!s[r].length) return P2S(ctx, G.W / 2, r === 'A' ? G.YA || 100 : G.YB || 300); return P2S(ctx, ...P[r][clamp(i || 0, 0, s[r].length - 1)]); },
    help: [
      { demo: 'drag', say: 'Drag a line from one picture to a partner in the other row.', show: ctx => ctx.s.mode === 'objects' ? { pts: [def.itC(ctx, 'A', 0), def.itC(ctx, 'B', 0)] } : { pts: [def.itC(ctx, 'B', 0), def.itC(ctx, 'A', 0)] } },
      { demo: 'tap', say: 'Tap a picture to match it. Tap it again to take the line off.', show: ctx => ({ tap: true, pts: [def.itC(ctx, 'A', 1)] }) },
      { demo: 'tap', say: 'Tap a ? beside a row to see how many.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-q="a"]') || def.itC(ctx, 'A', 0)] }) },
      { demo: 'tap', say: 'Match all draws every line. Look at the ones left over.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="all"]') || def.itC(ctx, 'B', 0)] }) },
      { demo: 'tap', say: 'The gear has Top and Bottom − and +, Towers and Lengths, and Spread them out.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['"Give each cup a saucer. Draw a line." Every line joins one to one; a second line from the same one replaces the first.',
      'Spread them out (in the gear): the longer row is not always more. Match them to find out.',
      'Ask "Are any left over? How many more? Which has fewer?" before tapping the ? under the picture.',
      'Towers and lengths: line up the bottoms (or the ends) first, then compare.'],
    coach: [
      { at: ctx => { const p = def.itC(ctx, 'A', 0); return p && { left: p[0] - 40, top: p[1] - 40, right: p[0] + 40, bottom: p[1] + 40, width: 80, height: 80 }; }, say: 'Drag a line to a partner in the other row.', side: 'right' },
      { at: ctx => { const e = (ctx.win || ctx.root).querySelector('[data-cc="all"]'); return e ? e.getBoundingClientRect() : null; }, say: 'Match all draws every line.', side: 'above' },
      HELPBTN],
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    matchline: ['🔗 Match and compare', c => TK.open('matchline', c)],
  });
})();
