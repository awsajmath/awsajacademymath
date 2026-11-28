/* Kit tool: matchline (Match and compare: one-to-one lines). New key (planned in tools_catalog.py, built here).
   Set-up keys: { k: 'matchline', a, b, kind_a, kind_b, spread: "even"|"tricky", mode: "objects"|"towers"|"lengths", label }.
   objects: two rows of pictures (a on top, b below); draw lines to match them one to one; what is left over glows.
     spread "tricky" spreads the smaller row out so it looks longer. b: "?" starts the bottom row empty: students build it.
   towers: two cube towers (a and b cubes) side by side; tricky stands the right tower on a step. lengths: two rows of
   pictures packed end to end (a and b long); tricky starts the bottom row further along. Up to 20 in a row.
   Gestures: objects: drag from a picture to one in the other row = a matching line (a second line from the same picture
   replaces the first); lengths: drag a row along; towers: drag a tower up or down. Tap a picture / row / tower -> bubble;
   tap the space between the rows -> bubble (match them all, take the lines off, line them up). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PC = window.AwsajPC; if (!TK || !W1 || !W2 || !PC) return;
  const { clamp, int, NS, P2S, R2S, elC, HELPBTN, size, esc } = TK.util;
  const W = 1120, MAX = 20, YA = 110, YB = 330, TB = 540, CUBE = ['#e5484d', '#3b7dd8'];
  const KW = { cups: 'cup', saucers: 'saucer', buns: 'bun', apples: 'apple', cubes: 'cube', counters: 'counter' };
  const kindOf = k => { const t = String(k || 'counter').toLowerCase().trim(); const x = KW[t] || t; return PC.hasKind(x) ? x : PC.hasKind(x.replace(/s$/, '')) ? x.replace(/s$/, '') : 'counter'; };
  const plural = (n, k) => W2.plural(n, k, k === 'teddy' ? 'teddies' : k === 'fish' ? 'fish' : k === 'sweet' ? 'sweets' : /(sh|ch|x|s)$/.test(k) ? k + 'es' : k + 's');
  const WORDS = { objects: ['Top row', 'Bottom row', 'Which has more?', 'more', 'fewer'], lengths: ['Top row', 'Bottom row', 'Which is longer?', 'longer', 'shorter'], towers: ['Left tower', 'Right tower', 'Which is taller?', 'taller', 'shorter'] };
  const def = {
    key: 'matchline', title: 'Match and compare', icon: '🔗', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-matchline',
    winW: (ctx, AW) => Math.min(AW * 0.6, 980),
    init(cfg) {
      const mode = ['towers', 'lengths'].includes(String(cfg.mode)) ? String(cfg.mode) : 'objects';
      const bq = typeof cfg.b === 'string' && cfg.b.trim() === '?', a = clamp(int(cfg.a, 5), 0, MAX), b = bq ? 0 : clamp(int(cfg.b, 3), 0, MAX);
      const ka = kindOf(cfg.kind_a || cfg.kind), kb = kindOf(cfg.kind_b || cfg.kind_a || cfg.kind), tricky = String(cfg.spread || '') === 'tricky';
      let id = 0; const A = Array.from({ length: a }, () => id++), B = Array.from({ length: b }, () => id++);
      return { mode, A, B, nid: id, ka, kb, bq, tricky, links: [], match: false, offA: 0, offB: tricky && mode !== 'objects' ? (mode === 'towers' ? 3 : 2) : 0, rev: {} };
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
    read(ctx) {
      const s = ctx.s, w = this.words(s);
      return [{ k: 'm', label: w[2], val: this.verdict(s).val, big: true }, { k: 'a', label: w[0], val: String(s.A.length) }, { k: 'b', label: w[1], val: String(s.B.length) }];
    },
    edit: {
      a: ctx => ({ title: `How many in the ${def.words(ctx.s)[0].toLowerCase()}? (0 to ${MAX})`, value: ctx.s.A.length, ok: v => Number.isInteger(v) && v >= 0 && v <= MAX ? def.setN(ctx, 'A', v) : false }),
      b: ctx => ({ title: `How many in the ${def.words(ctx.s)[1].toLowerCase()}? (0 to ${MAX})`, value: ctx.s.B.length, ok: v => Number.isInteger(v) && v >= 0 && v <= MAX ? def.setN(ctx, 'B', v) : false }),
    },
    setN(ctx, r, v) { const s = ctx.s; while (s[r].length > v) this.take(ctx, r, s[r][s[r].length - 1]); while (s[r].length < v) s[r].push(s.nid++); },
    take(ctx, r, id) { const s = ctx.s; s[r] = s[r].filter(x => x !== id); s.links = s.links.filter(l => l[r === 'A' ? 0 : 1] !== id); delete s.col[(r === 'A' ? 'a' : 'b') + id]; },
    link(ctx, x, y) { const s = ctx.s; s.links = s.links.filter(l => l[0] !== x && l[1] !== y); s.links.push([x, y]); },
    matchAll(ctx) { const s = ctx.s; if (s.mode !== 'objects') { s.match = true; return; } s.links = []; s.A.forEach((x, i) => { if (i < s.B.length) s.links.push([x, s.B[i]]); }); },
    allMatched(s) { return s.mode === 'objects' ? s.links.length >= Math.min(s.A.length, s.B.length) && (s.A.length || s.B.length) : s.match; },
    note(ctx) {
      const s = ctx.s;
      if (s.bq && !s.B.length) return 'Make the bottom row: tap it to add one.';
      if (this.allMatched(s) || s.all) return esc(this.verdict(s).txt);
      return s.mode === 'objects' ? 'Drag a line from each one to a partner in the other row.' : s.mode === 'towers' ? 'Line up the bottoms, then match the cubes.' : 'Line up the ends, then match them.';
    },
    summary(ctx) { const s = ctx.s; return { mode: s.mode, a: s.A.length, b: s.B.length, kinds: [s.ka, s.kb], links: s.links.length, match: s.match, tricky: s.tricky, offA: s.offA, offB: s.offB, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // ------------------------------------------------------------- where everything is
    pos(s) {
      const a = s.A.length, b = s.B.length, m = Math.max(a, b, 1);
      if (s.mode === 'towers') { const q = Math.min(46, 400 / (m + Math.max(s.offA, s.offB))); return { q, A: s.A.map((_, i) => [380, TB - (s.offA + i + 0.5) * q]), B: s.B.map((_, i) => [740, TB - (s.offB + i + 0.5) * q]) }; }
      if (s.mode === 'lengths') { const z = Math.min(84, 1020 / (m + Math.max(s.offA, s.offB))); return { z, step: z, A: s.A.map((_, i) => [50 + (s.offA + i + 0.5) * z, YA]), B: s.B.map((_, i) => [50 + (s.offB + i + 0.5) * z, YB]) }; }
      const even = Math.min(104, 1020 / m), z = Math.min(84, even - 5);
      if (!s.tricky || a === b && a < 2) return { z, A: s.A.map((_, i) => [50 + (i + 0.5) * even, YA]), B: s.B.map((_, i) => [50 + (i + 0.5) * even, YB]) };
      const few = a <= b ? 'A' : 'B', nf = Math.min(a, b), tight = z + 6, wide = nf > 1 ? Math.max(tight, Math.min(980 - z, (Math.max(a, b) * tight) * 1.35) / (nf - 1)) : 0;
      const row = (r, n) => Array.from({ length: n }, (_, i) => [50 + z / 2 + i * (r === few ? wide : tight), r === 'A' ? YA : YB]);
      return { z, A: row('A', a), B: row('B', b) };
    },
    H: s => s.mode === 'towers' ? TB + 70 : YB + 110,
    draw(ctx) {
      const { s, v } = ctx, P = this.pos(s), sel = ctx.sel || {}, done = this.allMatched(s);
      const lefts = new Set(); if (done || s.all) { if (s.mode === 'objects') { const la = new Set(s.links.map(l => l[0])), lb = new Set(s.links.map(l => l[1])); s.A.forEach(x => { if (!la.has(x)) lefts.add('a' + x); }); s.B.forEach(x => { if (!lb.has(x)) lefts.add('b' + x); }); }
        else { const n = Math.min(s.A.length, s.B.length); s.A.slice(n).forEach(x => lefts.add('a' + x)); s.B.slice(n).forEach(x => lefts.add('b' + x)); } }
      let g = `<rect class="ml-mat${sel.mat ? ' hi' : ''}" data-mat="1" x="6" y="6" width="${W - 12}" height="${this.H(s) - 12}" rx="20"/>`;
      if (s.mode === 'towers') {
        const q = P.q;
        [['A', 380, s.offA], ['B', 740, s.offB]].forEach(([r, cx, off]) => {
          const top = TB - (off + s[r].length) * q - 20;
          g += `<g data-row="${r}"${sel.row === r ? ' class="sel"' : ''}><rect class="w2-hit" x="${cx - 90}" y="${Math.min(top, TB - 60)}" width="180" height="${TB + 30 - Math.min(top, TB - 60)}" rx="16"/>`;
          if (off) g += `<rect class="ml-step" x="${cx - 70}" y="${TB - off * q}" width="140" height="${off * q}" rx="6"/>`;
          s[r].forEach((id, i) => { const [x, y] = P[r][i], k = (r === 'A' ? 'a' : 'b') + id; g += `<rect class="ml-cube${lefts.has(k) ? ' left' : ''}" data-it="${k}" x="${x - 44}" y="${y - q / 2}" width="88" height="${q}" style="fill:${s.col[k] || CUBE[r === 'A' ? 0 : 1]}"/>`; });
          g += `<text class="w2-lab" x="${cx}" y="${TB + 34}" font-size="22" text-anchor="middle">${r === 'A' ? 'Left' : 'Right'}</text></g>`;
        });
        g += `<line class="ml-base" x1="200" x2="920" y1="${TB}" y2="${TB}"/>`;
        if (s.match) for (let i = 0; i < Math.min(s.A.length, s.B.length); i++) { const a = P.A[i], b = P.B[i]; g += `<line class="ml-link dash" x1="${a[0] + 44}" y1="${a[1]}" x2="${b[0] - 44}" y2="${b[1]}"/>`; }
      } else {
        const z = P.z;
        ['A', 'B'].forEach(r => { const y = r === 'A' ? YA : YB, k0 = r === 'A' ? s.ka : s.kb;
          g += `<g data-row="${r}"${sel.row === r ? ' class="sel"' : ''}><rect class="ml-row" x="20" y="${y - z / 2 - 16}" width="${W - 40}" height="${z + 32}" rx="18"/></g>`;
          if (s.bq && r === 'B' && !s.B.length) g += `<text class="w2-lab" x="${W / 2}" y="${y + 2}" font-size="28" text-anchor="middle" dominant-baseline="middle">Tap here to add one</text>`;
          s[r].forEach((id, i) => { const [x, yy] = P[r][i], k = (r === 'A' ? 'a' : 'b') + id;
            g += `<g class="ml-it${lefts.has(k) ? ' left' : ''}${sel.it === k ? ' sel' : ''}" data-it="${k}"><rect class="w2-hit" x="${x - z / 2 - 3}" y="${yy - z / 2 - 3}" width="${z + 6}" height="${z + 6}" rx="12"/>` +
              (lefts.has(k) ? `<circle class="ml-glow" cx="${x}" cy="${yy}" r="${z / 2 + 4}"/>` : '') + PC.pic(k0, s.col[k] || PC.kindCol(k0), x - z / 2 + 2, yy - z / 2 + 2, z - 4) + '</g>'; });
        });
        if (s.mode === 'objects') s.links.forEach(([x, y]) => { const i = s.A.indexOf(x), j = s.B.indexOf(y); if (i < 0 || j < 0) return; const a = P.A[i], b = P.B[j];
          g += `<line class="ml-link" x1="${a[0]}" y1="${a[1] + z / 2 + 6}" x2="${b[0]}" y2="${b[1] - z / 2 - 6}"/>`; });
        else if (s.match) for (let i = 0; i < Math.min(s.A.length, s.B.length); i++) { const a = P.A[i], b = P.B[i]; g += `<line class="ml-link dash" x1="${a[0]}" y1="${a[1] + z / 2 + 6}" x2="${b[0]}" y2="${b[1] - z / 2 - 6}"/>`; }
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${this.H(s)}" xmlns="${NS}" role="img" aria-label="${s.A.length} and ${s.B.length} to match">${g}</svg>`;
      size(ctx, W, this.H(s));
    },
    // ------------------------------------------------------------- parts, bubbles
    parts: '[data-it], [data-row]',
    rowOf: k => k[0] === 'a' ? 'A' : 'B',
    partLabel(ctx, el) { const s = ctx.s; if (el.dataset.row) return this.words(s)[el.dataset.row === 'A' ? 0 : 1]; const k = el.dataset.it, r = this.rowOf(k); return s.mode === 'towers' ? 'A cube' : 'A ' + (r === 'A' ? s.ka : s.kb); },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-it]'); return c ? c.dataset.it : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const s = ctx.s, r = id[0] === 'a' ? 'A' : 'B'; if (!/^[ab]\d+$/.test(id) || !s[r].includes(+id.slice(1))) return; if (c) s.col[id] = c; else delete s.col[id]; },
    itActs(ctx, k) {
      const s = ctx.s, r = this.rowOf(k), id = +k.slice(1); if (!s[r].includes(id)) return null; ctx.sel = { it: k };
      if (s.mode !== 'objects') return this.rowActs(ctx, r);
      const other = r === 'A' ? 'B' : 'A', linked = s.links.some(l => l[r === 'A' ? 0 : 1] === id), free = s[other].filter(x => !s.links.some(l => l[other === 'A' ? 0 : 1] === x));
      const kind = r === 'A' ? s.ka : s.kb;
      return { title: 'A ' + kind, acts: [
        { id: 'match', ic: 'join', label: 'Match it', hint: 'Or drag a line to one in the other row', pri: true, dis: !free.length, why: 'Everyone in the other row has a partner', run: () => { const P = this.pos(s), i = s[r].indexOf(id), x = P[r][i][0]; const best = free.reduce((m, o) => { const d = Math.abs(P[other][s[other].indexOf(o)][0] - x); return !m || d < m.d ? { o, d } : m; }, null); if (r === 'A') this.link(ctx, id, best.o); else this.link(ctx, best.o, id); } },
        { id: 'unlink', ic: 'minus', label: 'Take the line off', hint: 'It has no partner then', dis: !linked, why: 'It has no line yet', run: () => { s.links = s.links.filter(l => l[r === 'A' ? 0 : 1] !== id); } },
        W2.colAct(() => s.col[k] || null, c => this.setCol(ctx, k, c), 'Colour this one'),
        { id: 'take', ic: 'trash', label: 'Take it away', hint: 'One fewer in this row', close: true, run: () => this.take(ctx, r, id) }] };
    },
    rowActs(ctx, r) {
      const s = ctx.s, w = this.words(s), n = s[r].length, T = s.mode === 'towers'; ctx.sel = { row: r };
      const line = s.mode === 'objects' ? { id: 'spread', ic: 'split', label: s.tricky ? 'Line them up' : 'Spread them out', hint: s.tricky ? 'One above the other: easy to match' : 'The longer row is not always more', run: () => { s.tricky = !s.tricky; } }
        : { id: 'line', ic: 'split', label: T ? 'Line up the bottoms' : 'Line up the ends', hint: T ? 'Or drag a tower up or down' : 'Or drag a row along', dis: !s.offA && !s.offB, why: 'They are already lined up', run: () => { s.offA = s.offB = 0; } };
      return { title: `${w[r === 'A' ? 0 : 1]}: ${T ? W2.plural(n, 'cube') : plural(n, r === 'A' ? s.ka : s.kb)}`, acts: [
        { id: 'add', ic: 'plus', label: T ? 'Add a cube' : 'Add one', hint: 'One more in this row', pri: true, dis: n >= MAX, why: `Up to ${MAX}`, run: () => { s[r].push(s.nid++); } },
        { id: 'sub', ic: 'minus', label: T ? 'Take a cube' : 'Take one away', hint: 'One fewer in this row', dis: !n, why: 'This row is empty', run: () => this.take(ctx, r, s[r][n - 1]) },
        line,
        W2.colAct(() => s.col[(r === 'A' ? 'a' : 'b') + s[r][0]] || null, c => s[r].forEach(id => this.setCol(ctx, (r === 'A' ? 'a' : 'b') + id, c)), 'Colour the whole row', 'Colour them')] };
    },
    matActs(ctx) {
      const s = ctx.s, T = s.mode === 'towers', O = s.mode === 'objects'; ctx.sel = { mat: true };
      return { title: WORDS[s.mode][2], acts: [
        { id: 'all', ic: 'join', label: O ? 'Match them all' : T ? 'Match the cubes' : 'Match them', hint: O ? 'A line from each one to a partner' : 'Lines across: what is left over?', pri: true, dis: !s.A.length || !s.B.length, why: 'A row is empty', run: () => this.matchAll(ctx) },
        { id: 'clear', ic: 'trash', label: 'Take the lines off', hint: 'Start matching again', dis: O ? !s.links.length : !s.match, why: 'There are no lines', run: () => { s.links = []; s.match = false; } },
        O ? { id: 'spread', ic: 'split', label: s.tricky ? 'Line them up' : 'Spread them out', hint: s.tricky ? 'One above the other' : 'The longer row is not always more', run: () => { s.tricky = !s.tricky; } }
          : { id: 'line', ic: 'split', label: T ? 'Line up the bottoms' : 'Line up the ends', hint: T ? 'Or drag a tower up or down' : 'Or drag a row along', dis: !s.offA && !s.offB, why: 'They are already lined up', run: () => { s.offA = s.offB = 0; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const it = el.closest && el.closest('[data-it]'), rw = el.closest && el.closest('[data-row]');
      if (it) { const k = it.dataset.it; ctx.sel = { it: k }; ctx.draw(); return ctx.bubble(at, () => this.itActs(ctx, k)); }
      if (rw) { const r = rw.dataset.row; if (ctx.s.bq && r === 'B' && !ctx.s.B.length) return ctx.act(() => { ctx.s.B.push(ctx.s.nid++); }); ctx.sel = { row: r }; ctx.draw(); return ctx.bubble(at, () => this.rowActs(ctx, r)); }
      if (el.closest && el.closest('[data-mat]')) { ctx.sel = { mat: true }; ctx.draw(); return ctx.bubble(at, () => this.matActs(ctx)); }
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
          if (s.mode === 'objects') { const o = this.itemAt(s, p, ref.r === 'A' ? 'B' : 'A'); if (o == null || !ref.k) return ctx.draw(); const id = +ref.k.slice(1); return ctx.act(() => { if (ref.r === 'A') this.link(ctx, id, o); else this.link(ctx, o, id); }); }
          const P = this.pos(s), u = s.mode === 'towers' ? P.q : P.z, p0 = ref.p0 || p, d = Math.round((s.mode === 'towers' ? p0[1] - p[1] : p[0] - p0[0]) / u), key = ref.r === 'A' ? 'offA' : 'offB';
          ctx.act(() => { const nv = clamp(s[key] + d, 0, 6); if (nv === s[key]) return false; s[key] = nv; }); },
        noRing: () => true,
      });
    },
    itC(ctx, r, i) { const s = ctx.s, P = this.pos(s); if (!s[r].length) return P2S(ctx, W / 2, r === 'A' ? YA : YB); return P2S(ctx, ...P[r][clamp(i || 0, 0, s[r].length - 1)]); },
    help: [
      { demo: 'drag', say: 'Drag a line from one picture to a partner in the other row.', show: ctx => ctx.s.mode === 'objects' ? { pts: [def.itC(ctx, 'A', 0), def.itC(ctx, 'B', 0)] } : { pts: [def.itC(ctx, 'B', 0), def.itC(ctx, 'A', 0)] } },
      { demo: 'tap', say: 'Tap a picture to match it, colour it or take it away.', show: ctx => ({ tap: true, pts: [def.itC(ctx, 'A', 1)] }) },
      { demo: 'tap', say: 'Tap the space between the rows to match them all.', show: ctx => ({ tap: true, pts: [P2S(ctx, W - 60, ctx.s.mode === 'towers' ? 60 : (YA + YB) / 2)] }) },
      { demo: 'tap', say: 'Look at the ones left over. Which row has more?', show: ctx => ({ tap: true, pts: [def.itC(ctx, ctx.s.A.length >= ctx.s.B.length ? 'A' : 'B', 99)] }) },
      { demo: 'field', say: 'Tap the ? to check which has more.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="m"]')] }) },
    ],
    tips: ['"Give each cup a saucer. Draw a line." Every line joins one to one; a second line from the same one replaces the first.',
      'Spread them out: the longer row is not always more. Match them to find out.',
      'Ask "Are any left over? How many more? Which has fewer?" before tapping the ? in the header.',
      'Towers and lengths: line up the bottoms (or the ends) first, then compare.'],
    coach: [
      { at: ctx => { const p = def.itC(ctx, 'A', 0); return p && { left: p[0] - 40, top: p[1] - 40, right: p[0] + 40, bottom: p[1] + 40, width: 80, height: 80 }; }, say: 'Drag a line to a partner in the other row.', side: 'right' },
      { at: ctx => R2S(ctx, W - 120, ctx.s.mode === 'towers' ? 20 : YA + 70, 100, 80), say: 'Tap between the rows to match them all.', side: 'below' },
      HELPBTN],
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    matchline: ['🔗 Match and compare', c => TK.open('matchline', c)],
  });
})();
