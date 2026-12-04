/* Kit tool: barbuilder (Bar model builder: students draw it; planned tool, batch A). Set-up keys (every shape the lessons use):
     { k: 'barbuilder', story: "Ali has 386 marbles ...", target: { a barmodel set-up: mode partwhole | compare | equal | share |
       group, whole, parts, labels, bars: [{ label, value }], diff, total, groups, each, unit, answer, label, k: 'barmodel' },
       start: 'blank' | 'bars' | 'partial', scale, allowSplit, answer }
   Every lesson set-up has story (or none) + target; start is never given, so it is 'blank' from G3 and 'bars' (the target's
   bars drawn to size, no numbers) in G1-G2 (TOOL_SPECS 3.5 "Bars placed for younger students"). target values may be numbers,
   "?", decimals, fractions ("2/5", written stacked) or money; target.k and target.label are ignored here. `parts` and `tiny`
   are not used (the tray always offers bar, brace and "?").
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. The story sits under the picture with its names and
   numbers as buttons: tap a name = a bar with that name (a picked name: that bar's name); tap a part, then a number = the
   number goes in the part. Taps on the picture: a part, the difference, the total or a bar's name = pick it (tap again to
   let go); the tray: New bar = a new bar at the bottom, Total = a brace under the picked bar (again: take it away), ? = a
   "?" on the picked part (again: take it away; nothing picked: the last blank part); Next step (in the problem's model).
   Drags: a tray item onto the bars; a bar's right end = stretch it (equal parts stay equal).
   Under the picture: for a picked part its number − / + (hold to go faster) and Parts − / + (split into equal parts or
   join); for a picked name the names to choose; Check (ticks what matches the problem's model and asks one question about
   the first difference). Behind the gear: Show the problem's model (built under the students' one, step by step), Add a
   bar, Add a bar the same size, Add / take away the brace or the difference of the picked bar, Clear this part, Take this
   bar away, Clear all bars. Show steps builds the problem's model one step at a time; Show answer shows it all, the
   answer and the equation. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, PA = window.AwsajPA; if (!TK || !W1 || !PA) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const { num, isQ, fin, round, nfmt } = PA;
  const W = 900, LW = 160, BX = 172, AW = 698, BH = 84, MAXB = 5, MAXS = 12, Y0 = 16;
  const clone = o => JSON.parse(JSON.stringify(o));
  const STOP = new Set('The A An And Find How What Which Write Is Are Each There Use Draw Circle Then If It He She They We I Explain Show Complete Share Double Half Round Subtract Add Link Start Undo Who When Where Why Do Does Did In On At Of For To Some All One Two Three Four Five Six Seven Eight Nine Ten Total Altogether Mark Fill Work Look Say Tell Try Give Put Make Count Estimate Convert Compare Order Multiply Divide Step Part Whole Choose Copy Next Now Not No Yes Both This That These Those His Her Their Its Our Your My So But Or As By From With Into Than'.split(' '));
  const decode = h => { const t = document.createElement('textarea'); t.innerHTML = String(h || '').replace(/<[^>]*>/g, ' '); return t.value.replace(/\s+/g, ' ').trim(); };
  const vtxt = (s, v) => v === '' || v == null ? '' : isQ(v) ? '?' : typeof v === 'number' ? (s.unit === 'QR' || s.unit === '$' || s.unit === 'dh' ? W1.fmtU(v, s.unit) : nfmt(v)) : String(v);
  const key = v => isQ(v) ? '?' : fin(num(v)) ? String(round(num(v), 6)) : String(v || '').trim().toLowerCase();

  // the problem's model (from the barmodel tool's own solver): bars in this tool's shape, the "?" values and the answer
  function target(cfg) {
    const t = cfg && cfg.target && typeof cfg.target === 'object' ? cfg.target : null, BM = TK.defs.barmodel;
    if (!t || !BM || !BM.solve) return null;
    const c = Object.assign({}, t); delete c.k; delete c.label;
    if (c.answer == null && cfg.answer != null && fin(num(cfg.answer))) c.answer = num(cfg.answer);      // the one "?" (barmodel's compare solver assumes the first bar is the longer one)
    const bs = BM.init(c, { key: 'barmodel' }), it = BM.solve(bs), get = k => it.find(x => x.k === k);
    const vq = x => x ? (x.q ? '?' : x.v) : '';
    const wOf = x => { const n = num(x && x.v); return fin(n) && n > 0 ? n : NaN; };
    const bars = [];
    let id = 0;
    if (bs.mode === 'partwhole') {
      const ps = it.filter(x => /^p\d/.test(x.k)), ws = ps.map(wOf), fill = ws.filter(fin).length ? ws.filter(fin).reduce((a, b) => a + b, 0) / ws.filter(fin).length : 1;
      bars.push({ id: id++, label: '', segs: ps.map((p, i) => ({ v: vq(p), w: fin(ws[i]) ? ws[i] : fill })), gap: null, brace: { v: vq(get('w')) } });
      if (Array.isArray(bs.m.labels)) bars[0].label = '';
    } else if (bs.mode === 'compare') {
      const B = it.filter(x => /^b\d/.test(x.k)), ws = B.map(wOf), mx = Math.max(1, ...ws.filter(fin));
      B.forEach((b, j) => bars.push({ id: id++, label: b.label && !/^Bar \d/.test(b.label) ? b.label : String.fromCharCode(65 + j), segs: [{ v: vq(b), w: fin(ws[j]) ? ws[j] : mx * 0.6 }], gap: null, brace: null }));
      const d = get('d');
      if (d && bars.length >= 2) { const a = bars[0].segs[0].w, b = bars[1].segs[0].w, sh = a < b ? 0 : 1; if (Math.abs(a - b) > 1e-9) bars[sh].gap = { v: vq(d), w: Math.abs(a - b) }; }
    } else {
      const g = get('g'), e = get('e'), T = get('t');
      let n = Math.round(num(g.v)); if (!fin(n) || n < 1) n = 4; n = Math.min(n, MAXS);
      const ew = fin(num(e.v)) && num(e.v) > 0 ? num(e.v) : 1;
      bars.push({ id: id++, label: g.q ? '?' : '', eq: true, segs: Array.from({ length: n }, (_, i) => ({ v: i === 0 || !e.q ? vq(e) : '', w: ew })), gap: null, brace: { v: vq(T) } });
      if (e.q) bars[0].segs.forEach((sg, i) => { sg.v = i === 0 ? '?' : ''; });
    }
    const q = it.find(x => x.q);
    return { mode: bs.mode, bars, nid: id, items: it.map(x => ({ k: x.k, v: x.v, q: x.q, label: x.label })), unit: bs.unit || '', ans: cfg.answer != null ? cfg.answer : t.answer != null ? t.answer : q ? q.v : null, qk: q ? q.k : null };
  }
  function init(cfg, ctx) {
    const c = cfg || {}, T = target(c), G = PA.gradeN();
    const start = ['blank', 'bars', 'partial'].includes(c.start) ? c.start : (T && G && G <= 2 ? 'bars' : 'blank');
    let bars = [];
    if (T && start !== 'blank') bars = clone(T.bars).map(b => { b.segs.forEach(sg => { if (start === 'bars' || isQ(sg.v)) sg.v = ''; }); if (b.gap) b.gap.v = start === 'bars' || isQ(b.gap.v) ? '' : b.gap.v; if (b.brace) b.brace.v = start === 'bars' || isQ(b.brace.v) ? '' : b.brace.v; if (b.label === '?') b.label = ''; return b; });
    return { story: decode(c.story), T, start, unit: T ? T.unit : '', bars, nid: T ? T.nid + 10 : 1, show: 0, chk: false, scale: fin(num(c.scale)) && num(c.scale) > 0 ? num(c.scale) : 0, split: c.allowSplit !== false };
  }
  const total = b => b.segs.reduce((a, sg) => a + sg.w, 0);
  // the drawing: every bar row, in drawing units; px per unit from the longest bar
  function layout(bars, y0, bh = BH) {
    const mx = Math.max(1e-9, ...bars.map(b => total(b) + (b.gap ? b.gap.w : 0))), u = AW / mx, rows = [];
    let y = y0;
    bars.forEach(b => {
      const r = { b, y, bh, segs: [], gap: null, brace: null }; let x = BX;
      b.segs.forEach(sg => { const w = Math.max(44, sg.w * u); r.segs.push([x, y, w, bh]); x += w; });
      r.end = x; if (b.gap) { const w = Math.max(44, b.gap.w * u); r.gap = [x, y, w, bh]; }
      y += bh;
      if (b.brace) { r.brace = [BX, y + 6, r.end - BX, 104]; y += 112; } else y += 26;
      r.h = y - r.y; rows.push(r);
    });
    return { rows, u, end: y };
  }
  // a taller row draws its numbers bigger (up to 1.5 times)
  const fz = r => Math.min(1.5, Math.max(1, r.bh / BH));
  // the students' bars: as tall as the room's shape allows (s._bh, kept out of the state's JSON)
  const lay = s => layout(s.bars, Y0, s._bh || BH);
  // one model's SVG (the students' one: interactive; the problem's: pre = 'm', non-interactive, `step` 1-4)
  function bars2svg(s, L, o = {}) {
    const sel = o.sel || {}, pre = o.pre || '', col = o.col || {}, lit = o.lit || null, step = o.step == null ? 9 : o.step;
    let g = '';
    // o.mv (Show steps): the problem's numbers written so far, one part a step (keys of the parts)
    const mv = pre && o.mv ? o.mv : null, val = (v, k) => step < 2 && !isQ(v) ? '' : step < 3 && isQ(v) ? '' : mv && !isQ(v) && step < 4 && !mv.includes(k) ? '' : v;
    const mp = k => pre ? ` data-mpart="${k}"` : '';
    L.rows.forEach(r => {
      const b = r.b, bid = pre + 'b' + b.id;
      const lab = b.label || '', lq = lab === '?';
      g += `<g ${pre ? '' : `data-blab="${b.id}"`}><rect class="pa-hit${sel.k === bid + 'l' ? ' hi' : ''}" x="8" y="${r.y}" width="${LW - 14}" height="${r.bh}" rx="12"/>` +
        (lq ? `<rect class="qbox" x="${LW / 2 - 34}" y="${r.y + r.bh / 2 - 26}" width="68" height="52" rx="10"/>` + PA.label(LW / 2, r.y + r.bh / 2, '?', 34, 'qtxt')
          : lab ? PA.label(LW / 2, r.y + r.bh / 2, lab, Math.round(30 * fz(r)), 'pa-unit', LW - 24) : PA.label(LW / 2, r.y + r.bh / 2, pre ? '' : 'name?', 22, 'pa-empty')) + '</g>';
      r.segs.forEach((q, i) => {
        const sg = b.segs[i], k = bid + 's' + i, v = val(sg.v, k), c = col[k], t = vtxt(s, v), hid = isQ(v);
        g += `<g ${pre ? '' : `data-seg="${b.id}_${i}"`}${mp(k)}><rect class="pa-seg${b.segs.length > 1 && i % 2 ? ' alt' : ''}${hid ? ' q' : ''}${sel.k === k || (lit && lit.has(k)) ? ' hi' : ''}" x="${q[0]}" y="${q[1]}" width="${q[2]}" height="${q[3]}"${c && !hid ? ` style="fill:${c}"` : ''}/>` +
          (t ? PA.label(q[0] + q[2] / 2, q[1] + q[3] / 2, t, Math.round((hid ? 38 : 32) * fz(r)), hid ? 'qtxt' : 'pa-pt', q[2] - 10) : '') + '</g>';
      });
      if (r.gap) {
        const q = r.gap, k = bid + 'g', v = val(b.gap.v, k), t = vtxt(s, v), hid = isQ(v), c = col[k];
        g += `<g ${pre ? '' : `data-gap="${b.id}"`}${mp(k)}><rect class="pa-seg gap${hid ? ' q' : ''}${sel.k === k || (lit && lit.has(k)) ? ' hi' : ''}" x="${q[0]}" y="${q[1]}" width="${q[2]}" height="${q[3]}"${c ? ` style="fill:${c};fill-opacity:.5"` : ''}/>` + (t ? PA.label(q[0] + q[2] / 2, q[1] + q[3] / 2, t, Math.round(32 * fz(r)), hid ? 'qtxt' : 'atxt', q[2] - 10) : '') + '</g>';
      }
      if (r.brace && (step >= 4 || !pre || (mv && (isQ(b.brace.v) ? step >= 3 : mv.includes(bid + 'r'))))) {
        const [x, y, w] = r.brace, m = x + w / 2, k = bid + 'r', v = val(b.brace.v, k), t = vtxt(s, v), hid = isQ(v), c = col[k];
        g += `<g ${pre ? '' : `data-brace="${b.id}"`}${mp(k)}><path class="pa-brace${sel.k === k ? ' hi' : ''}" d="M${x + 2} ${y} v10 Q${x + 2} ${y + 20} ${x + 14} ${y + 20} H${m - 14} Q${m} ${y + 20} ${m} ${y + 34} Q${m} ${y + 20} ${m + 14} ${y + 20} H${x + w - 14} Q${x + w - 2} ${y + 20} ${x + w - 2} ${y + 10} v-10"${c ? ` style="stroke:${c}"` : ''}/>`;
        const bw = Math.max(90, (t || 'xx').length * 20 + 30);
        g += `<rect class="${hid ? 'qbox' : 'pa-pv'}${sel.k === k ? ' hi' : ''}" x="${m - bw / 2}" y="${y + 42}" width="${bw}" height="56" rx="12"${c && !hid ? ` style="stroke:${c}"` : ''}/>` + (t ? PA.label(m, y + 71, t, hid ? 36 : 32, hid ? 'qtxt' : 'pa-pt', bw - 12) : PA.label(m, y + 71, pre ? '' : 'total?', 22, 'pa-empty')) + '</g>';
      }
      if (!pre) g += `<rect class="pa-end" data-end="${b.id}" x="${r.end - 18}" y="${r.y - 8}" width="36" height="${r.bh + 16}" rx="8"/><line class="bm-grip" x1="${r.end - 4}" x2="${r.end - 4}" y1="${r.y + 24}" y2="${r.y + r.bh - 24}"/><line class="bm-grip" x1="${r.end + 4}" x2="${r.end + 4}" y1="${r.y + 24}" y2="${r.y + r.bh - 24}"/>`;
    });
    return g;
  }
  // the number sentence from the problem's model: tokens ("?" replaced by the answer when `ans`)
  function equation(s, ans) {
    const T = s.T; if (!T) return null;
    const it = T.items, get = k => it.find(x => x.k === k), tx = x => x.q ? (ans ? vtxt(s, x.v) : { t: '?', q: true }) : vtxt(s, x.v), n = x => num(x.v);
    if (T.mode === 'partwhole') {
      const w = get('w'), ps = it.filter(x => /^p\d/.test(x.k)), pq = ps.find(x => x.q);
      if (pq) { const t = [tx(w)]; ps.filter(x => x !== pq).forEach(x => t.push('−', tx(x))); return t.concat(['=', tx(pq)]); }
      const t = []; ps.forEach((x, i) => { if (i) t.push('+'); t.push(tx(x)); }); return t.concat(['=', tx(w)]);
    }
    if (T.mode === 'compare') {
      const B = it.filter(x => /^b\d/.test(x.k)), d = get('d'); if (B.length < 2) return null;
      const [a, b] = B, big = n(a) >= n(b) ? a : b, sm = big === a ? b : a;
      if (!d) return [tx(big), '−', tx(sm)];
      if (d.q) return [tx(big), '−', tx(sm), '=', tx(d)];
      if (big.q) return [tx(sm), '+', tx(d), '=', tx(big)];
      return [tx(big), '−', tx(d), '=', tx(sm)];
    }
    const t = get('t'), g = get('g'), e = get('e');
    if (t.q || (!g.q && !e.q)) return [tx(g), '×', tx(e), '=', tx(t)];
    if (e.q) return [tx(t), '÷', tx(g), '=', tx(e)];
    return [tx(t), '÷', tx(e), '=', tx(g)];
  }
  const eqHTML = toks => toks.map(t => typeof t === 'object' ? '<span class="pa-q">?</span>' : PA.fhtml(t)).join(' ');
  /* Check: the students' model against the problem's. Returns { ok: [ticks], ask: one question or '', full } */
  function check(s) {
    const T = s.T; if (!T) return { ok: [], ask: 'There is no model to check against: compare with a partner.', full: false };
    let bars = s.bars.filter(b => b.segs.length);
    if (!bars.length) return { ok: [], ask: 'Drag a bar from the tray to start.', full: false };
    const ok = [], tb = T.bars;
    // a whole bar over a parts bar counts as a brace (part-whole, equal groups)
    if (T.mode !== 'compare' && bars.length === 2) { const one = bars.find(b => b.segs.length === 1), many = bars.find(b => b.segs.length > 1); if (one && many && !many.brace) bars = [Object.assign({}, many, { brace: { v: one.segs[0].v } })]; }
    if (bars.length !== tb.length) return { ok, ask: T.mode === 'compare' ? `How many things do we compare? Make ${tb.length} bars.` : 'Use one bar for this story: the whole, split into its parts.', full: false };
    ok.push(tb.length === 1 ? 'one bar' : tb.length + ' bars');
    // parts
    if (T.mode === 'compare') { if (bars.some(b => b.segs.length !== 1)) return { ok, ask: 'In a compare model each bar is one piece. Why is one split?', full: false }; }
    else {
      const want = tb[0].segs.length, got = bars[0].segs.length, gq = tb[0].label === '?';
      if (gq ? got < 2 : got !== want) return { ok, ask: T.mode === 'partwhole' ? `How many parts does the whole have? The story has ${want}.` : `How many equal parts? Look for the number of groups.`, full: false };
      ok.push(gq ? 'equal parts' : got + ' parts');
    }
    // numbers (each known number of the problem somewhere)
    const roles = (bs, isT) => {
      const out = [];
      bs.forEach((b, j) => {
        b.segs.forEach(sg => out.push([T.mode === 'compare' ? 'bar' + j : T.mode === 'partwhole' ? 'part' : 'each', sg.v]));
        if (b.gap) out.push(['diff', b.gap.v]); if (b.brace) out.push([T.mode === 'compare' ? 'diff' : 'whole', b.brace.v]);
        if (b.label === '?') out.push(['groups', '?']);
      });
      if (isT && T.mode !== 'compare' && T.qk === 'g') out.push(['groups', '?']);
      return out;
    };
    const tr = roles(tb, true), sr = roles(bars, false);
    const tn = new Set(tr.filter(r => r[1] !== '' && !isQ(r[1])).map(r => key(r[1]))), sn = new Set(sr.filter(r => r[1] !== '' && !isQ(r[1])).map(r => key(r[1])));
    const miss = [...tn].filter(x => !sn.has(x)), extra = [...sn].filter(x => !tn.has(x));
    if (miss.length) return { ok, ask: `Where does ${vtxt(s, num(miss[0]))} go in the model?`, full: false };
    if (extra.length) return { ok, ask: `Check ${vtxt(s, num(extra[0]))}: is it a number from the story?`, full: false };
    ok.push('the numbers');
    // the "?"
    const tq = tr.filter(r => isQ(r[1])).map(r => r[0]), sq = sr.filter(r => isQ(r[1])).map(r => r[0]);
    if (tq.length && !sq.length) return { ok, ask: 'What do we want to find? Put the ? there.', full: false };
    if (tq.length && !tq.some(r => sq.includes(r))) {
      const q = T.mode === 'partwhole' ? 'Is the ? on the whole or a part?' : T.mode === 'compare' ? 'Is the ? on a bar or on the difference?' : 'Is the ? the total, one part, or how many parts?';
      return { ok, ask: q, full: false };
    }
    if (tq.length) ok.push('the ?');
    // sizes: the bigger number has the longer bar
    if (T.mode === 'compare') {
      const tv = tb.map(b => total(b) + (b.gap ? b.gap.w : 0) * 0), sv = bars.map(total), bi = tv[0] >= tv[1] ? 0 : 1;
      if (Math.abs(tv[0] - tv[1]) > 1e-9 && !(sv[bi] > sv[1 - bi])) return { ok, ask: 'Which bar should be longer? Drag its end.', full: false };
      ok.push('the sizes');
    }
    return { ok, ask: '', full: true };
  }
  const nameList = s => {
    const out = [], add = x => { x = String(x || '').trim(); if (x && x.length <= 16 && !out.includes(x)) out.push(x); };
    if (s.T) s.T.bars.forEach(b => { if (b.label && b.label !== '?') add(b.label); });
    (s.story.match(/[A-Z][a-z]+/g) || []).forEach(w => { if (!STOP.has(w) && new RegExp('[a-z,] ' + w + '\\b').test(s.story)) add(w); });
    if (s.T && s.T.bars.length === 1) add('Whole');
    return out.slice(0, 7);
  };
  // the story with its names and numbers as buttons
  function storyHTML(s) {
    if (!s.story) return '';
    const names = new Set(nameList(s));
    const parts = s.story.split(/(\d[\d,]*(?:\.\d+)?(?:\s*\d+\/\d+)?|\d+\/\d+|[A-Z][a-z]+)/);
    return '<span class="pa-story">' + parts.map(p => {
      if (/^\d/.test(p) && fin(num(p))) return `<button type="button" data-sn="${esc(p)}" title="Put ${esc(p)} in a part">${PA.fhtml(p)}</button>`;
      if (names.has(p)) return `<button type="button" class="nm" data-name="${esc(p)}" title="A bar for ${esc(p)}">${esc(p)}</button>`;
      return esc(p);
    }).join('') + '</span>';
  }
  const STEPS = 4;
  // the picked thing (ctx.sel.k): 'b<id>s<i>' a part, 'b<id>g' the difference, 'b<id>r' the total (brace), 'b<id>l' the name
  function picked(ctx) {
    const k = ctx.sel && ctx.sel.k, m = k && String(k).match(/^b(\d+)([sgrl])(\d*)$/); if (!m) return null;
    const b = ctx.s.bars.find(x => x.id === +m[1]); if (!b) return null;
    const kind = { s: 'seg', g: 'gap', r: 'brace', l: 'lab' }[m[2]], i = +m[3] || 0;
    const o = kind === 'seg' ? b.segs[i] : kind === 'gap' ? b.gap : kind === 'brace' ? b.brace : b;
    return o ? { k, b, kind, i, o } : null;
  }
  // the problem's model as drawn: all of it (Show answer) has the answer in place of its "?"
  function modelBars(s) {
    if (!s.all) return s.T.bars;
    const a = s.T.ans, fill = x => isQ(x) ? (a != null ? (fin(num(a)) ? num(a) : String(a)) : x) : x;
    return s.T.bars.map(b => { const c = clone(b); c.segs.forEach(sg => { sg.v = fill(sg.v); }); if (c.gap) c.gap.v = fill(c.gap.v); if (c.brace) c.brace.v = fill(c.brace.v); return c; });
  }
  const def = {
    key: 'barbuilder', title: 'Bar model builder', icon: '▭', place: 'tab', kit: 'Bar', ctrlAt: 'under', headH: 0, winId: 'p-barbuilder', fluid: 'both',
    noSide: true,       // the story (under the picture) needs the full width: the controls never go in a column beside it
    winW: (ctx, AW) => Math.min(AW, 1280),
    init,
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.bars = Array.isArray(s.bars) ? s.bars : []; },
    // no readings under the picture (the room is the picture's): the answer shows in the problem's model and its equation
    hasAnswer: ctx => !!(ctx.s.T && ctx.s.T.ans != null),
    ansTxt(s) { const T = s.T, u = W1.unitWord(s.unit); return (typeof T.ans === 'number' ? vtxt(s, T.ans) : String(T.ans)) + (u && typeof T.ans === 'number' ? ' ' + u : ''); },
    // what the model shows (tools_touch_test): the story's numbers, the students' bars, the problem's model on show, the answer
    shows(ctx) {
      const s = ctx.s, out = (s.story.match(/\d[\d,]*(?:\.\d+)?(?:\s+\d+\/\d+)?|\d+\/\d+/g) || []).slice();
      const add = bs => bs.forEach(b => { if (b.label && b.label !== '?') out.push(b.label); b.segs.forEach(sg => { if (sg.v !== '' && !isQ(sg.v)) out.push(vtxt(s, sg.v)); }); [b.gap, b.brace].forEach(x => { if (x && x.v !== '' && !isQ(x.v)) out.push(vtxt(s, x.v)); }); });
      add(s.bars);
      if (s.T && (s.all || s.show >= 2)) add(modelBars(s));
      if (s.T && s.T.ans != null && s.all) out.push(def.ansTxt(s));
      return out;
    },
    // a target value that is the problem's answer (and not one it gives) becomes the "?" (when the target has none)
    hideAnswer(cfg, A) {
      const t = cfg && cfg.target; if (!t || typeof t !== 'object') return cfg;
      if (JSON.stringify(t).includes('"?"')) return cfg;
      const c = clone(t); let hit = null;
      const mark = v => { if (v != null && !isQ(v) && fin(num(v)) && A.hit(num(v)) && hit == null) { hit = num(v); return '?'; } return v; };
      ['whole', 'diff', 'total', 'groups', 'each'].forEach(k => { if (c[k] != null) c[k] = mark(c[k]); });
      if (Array.isArray(c.parts)) c.parts = c.parts.map(mark);
      if (Array.isArray(c.bars)) c.bars = c.bars.map(b => b && typeof b === 'object' ? Object.assign({}, b, { value: mark(b.value) }) : mark(b));
      if (hit == null) return cfg;
      if (c.answer == null && cfg.answer == null) c.answer = hit;
      return Object.assign({}, cfg, { target: c });
    },
    controls(ctx) {
      const s = ctx.s, P = picked(ctx), keep = () => { if (P) ctx.sel = { k: P.k }; }, out = [];
      if (P && P.kind !== 'lab') {
        const v = P.o.v, n = num(v), has = v !== '' && !isQ(v) && fin(n);
        out.push({ t: 'step', k: 'val', label: P.kind === 'gap' ? 'Difference' : P.kind === 'brace' ? 'Total' : P.b.segs.length > 1 ? 'Part ' + (P.i + 1) : P.b.label && P.b.label !== '?' && P.b.label.length <= 8 ? P.b.label : 'Bar', val: has ? n : 0, html: has ? PA.fhtml(vtxt(s, v)) : isQ(v) ? '?' : '–', min: 0, max: 99999999,
          inc: () => { keep(); def.setVal(s, P.b, P.kind, P.i, has ? round(n + 1, 6) : 1); },
          dec: () => { keep(); if (!has) return false; def.setVal(s, P.b, P.kind, P.i, n - 1 > 1e-9 ? round(n - 1, 6) : ''); } });
      }
      if (P && P.kind === 'seg' && s.split) out.push({ t: 'step', k: 'parts', label: 'Parts', val: P.b.segs.length, min: 1, max: MAXS,
        inc: () => { const r = def.resplit(s, P.b, P.i, 1); ctx.sel = { k: 'b' + P.b.id + 's' + Math.min(P.i, P.b.segs.length - 1) }; if (r === false) ctx.toast('Up to 12 parts'); return r; },
        dec: () => { const r = def.resplit(s, P.b, P.i, -1); ctx.sel = { k: 'b' + P.b.id + 's' + Math.min(P.i, P.b.segs.length - 1) }; return r; } });
      if (P && P.kind === 'lab') {
        const opts = nameList(s).concat(['A', 'B']).concat(s.T && s.T.mode !== 'compare' && s.T.mode !== 'partwhole' ? ['?'] : []).filter((x, i, a) => a.indexOf(x) === i).slice(0, 7);
        if (P.b.label && !opts.includes(P.b.label)) opts.push(P.b.label);
        out.push({ t: 'seg', k: 'name', label: 'Name', val: P.b.label, opts: opts.map(x => [x, x === '?' ? '? parts' : esc(x)]), pick: v => { keep(); P.b.label = v; } });
      }
      // behind the gear
      const B = P ? P.b : null, mx = Math.max(0, ...s.bars.map(total));
      if (s.T) out.push({ t: 'btn', k: 'show', label: "Show the problem's model", ic: 'eye', on: s.show > 0, opt: true, run: () => { keep(); s.show = s.show > 0 ? 0 : 1; delete s.mv; } });
      out.push({ t: 'btn', k: 'add', label: 'Add a bar', ic: 'plus', opt: true, dis: s.bars.length >= MAXB, why: 'Up to 5 bars', run: () => { const b = def.newBar(s); ctx.sel = { k: 'b' + b.id + 'l' }; } });
      out.push({ t: 'btn', k: 'same', label: 'Add a bar the same size', ic: 'plus', opt: true, dis: !s.bars.length || s.bars.length >= MAXB, why: s.bars.length ? 'Up to 5 bars' : 'Add a first bar', run: () => { const l = B || s.bars[s.bars.length - 1], b = def.newBar(s); b.segs[0].w = total(l); def.fitGaps(s); ctx.sel = { k: 'b' + b.id + 'l' }; } });
      out.push({ t: 'btn', k: 'brace', label: B && B.brace ? 'Take the brace away' : 'Add a brace for the total', ic: B && B.brace ? 'trash' : 'plus', opt: true, dis: !B, why: 'Tap a bar first', run: () => { def.brace(s, B); ctx.sel = B.brace ? { k: 'b' + B.id + 'r' } : { k: 'b' + B.id + 'l' }; } });
      out.push({ t: 'btn', k: 'gap', label: B && B.gap ? 'Take the difference away' : 'Add the difference', ic: B && B.gap ? 'trash' : 'plus', opt: true, dis: !B || (!B.gap && total(B) >= mx - 1e-9), why: B ? 'This bar is the longest' : 'Tap a bar first',
        run: () => { if (B.gap) { B.gap = null; delete s.col['b' + B.id + 'g']; ctx.sel = { k: 'b' + B.id + 'l' }; } else { B.gap = { v: '', w: mx - total(B) }; ctx.sel = { k: 'b' + B.id + 'g' }; } } });
      out.push({ t: 'btn', k: 'blank', label: 'Clear this part', ic: 'none', opt: true, dis: !P || P.kind === 'lab' || P.o.v === '', why: 'Tap a part with a number or ? first', run: () => { keep(); P.o.v = ''; } });
      out.push({ t: 'btn', k: 'del', label: 'Take this bar away', ic: 'trash', opt: true, dis: !B, why: 'Tap a bar first', run: () => { def.delBar(s, B); ctx.sel = null; } });
      out.push({ t: 'btn', k: 'clear', label: 'Clear all bars', ic: 'trash', opt: true, dis: !s.bars.length, why: 'There are no bars', run: () => { s.bars = []; s.col = {}; s.chk = false; ctx.sel = null; } });
      return out;
    },
    // Show steps: the problem's model, one step at a time (the bars, the numbers, the ?, the equation); the last is the answer
    // Show steps (Tim, 4 Dec): the problem's model one part a step, lit: the bars, then each number the story gives in its
    // part (what we know so far), the ? on what we want to find, then the equation with the answer
    steps(ctx) {
      const s = ctx.s, T = s.T; if (!T) return [];
      const n = T.bars[0].segs.length, sel = k => [`[data-mpart="${k}"] rect`, `[data-mpart="${k}"] path`];
      const say1 = T.mode === 'compare' ? `Draw ${T.bars.length} bars. The bigger number has the longer bar.` : T.mode === 'partwhole' ? `Draw one bar for the whole, in ${n} parts.` : T.bars[0].label === '?' ? 'Draw one bar in equal parts.' : `Draw one bar in ${n} equal parts.`;
      const known = [], qs = [];
      T.bars.forEach(b => { const bid = 'mb' + b.id, nm = b.label && b.label !== '?' ? b.label + ': ' : '';
        b.segs.forEach((sg, i) => { if (sg.v === '') return; (isQ(sg.v) ? qs : known).push({ k: bid + 's' + i, t: isQ(sg.v) ? (nm ? `${b.label}'s bar` : 'this part') : `${nm}${vtxt(s, sg.v)}` + (b.segs.length > 1 ? ' in this part' : ''), sh: (nm ? b.label + ' ' : '') + vtxt(s, sg.v) }); });
        if (b.gap && b.gap.v !== '') (isQ(b.gap.v) ? qs : known).push({ k: bid + 'g', t: isQ(b.gap.v) ? 'the difference' : `The difference: ${vtxt(s, b.gap.v)}`, sh: `difference ${vtxt(s, b.gap.v)}` });
        if (b.brace && b.brace.v !== '') (isQ(b.brace.v) ? qs : known).push({ k: bid + 'r', t: isQ(b.brace.v) ? 'the total' : `The total: ${vtxt(s, b.brace.v)}`, sh: `total ${vtxt(s, b.brace.v)}` }); });
      const out = [{ say: say1, run: S => { S.show = 1; S.mv = []; }, hi: T.bars.map(b => `[data-mpart^="mb${b.id}s"] rect`) }];
      const ks = known.slice(0, 6);
      ks.forEach((x, i) => { const so = ks.slice(0, i + 1);
        out.push({ say: `${x.t}.` + (i ? ` So far: ${so.map(y => y.sh).join(', ')}.` : ''), run: S => { S.show = 2; S.mv = so.map(y => y.k); }, hi: sel(x.k) }); });
      const all = known.map(y => y.k), q = qs[0];
      out.push({ say: q ? `The ? goes on ${q.t}. That is what we want to find.` : 'Put the ? on what we want to find.', run: S => { S.show = 3; S.mv = all; }, hi: q ? sel(q.k) : null });
      const e = equation(s, true);
      out.push({ say: e ? 'Work it out: ' + e.map(t => typeof t === 'object' ? t.t : t).join(' ') + '.' : 'Work out the ?.', run: S => { S.show = 4; S.mv = all; }, hi: q ? sel(q.k) : null });
      return out;
    },
    note(ctx) {
      const s = ctx.s; let h = storyHTML(s);
      if (s.chk && s.T) {
        const c = check(s);
        h += '<span class="pa-chk">' + c.ok.map(o => `<span class="y">✓ ${esc(o)}</span>`).join('') + (c.ask ? `<span class="ask">${esc(c.ask)}</span>` : '<span class="y">It matches the problem.</span>') + '</span>';
        if (c.full) { const e = equation(s, s.all); if (e) h += `<span class="pa-eqs">Equation: <b>${eqHTML(e)}</b></span>`; }
      } else if (s.all || s.show >= STEPS) { const e = equation(s, s.all); if (e) h += `<span class="pa-eqs">Equation: <b>${eqHTML(e)}</b></span>`; }
      return h;
    },
    summary: ctx => { const s = ctx.s, c = s.T ? check(s) : null; return { bars: s.bars.map(b => ({ label: b.label, parts: b.segs.map(sg => sg.v), gap: b.gap ? b.gap.v : null, brace: b.brace ? b.brace.v : null })), check: c, show: s.show, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // the drawing's height with bars bh tall (and the empty workspace grown by `more`)
    height(s, bh, more) {
      let y = layout(s.bars, Y0, bh).end + (s.bars.length ? 4 : 0);
      if (!s.bars.length) y += (s.story ? 180 : 280) + more + 4;
      y += 6 + 88 + 10;
      const step = s.all ? 9 : s.show;
      if (s.T && step > 0) y = layout(s.T.bars, y + 50).end + 16;
      return y;
    },
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {};
      // laid out for the room's shape (Tim, 4 Dec: the picture fills the tool area): the bars grow taller (or the empty
      // workspace fills) into the height the room has over the 900-wide drawing
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, Ht = rm.w > 40 && rm.h > 40 ? W * rm.h / rm.w : 0;
      Object.defineProperty(s, '_bh', { value: BH, writable: true, configurable: true, enumerable: false });
      let spare = Ht ? Ht - this.height(s, BH, 0) : 0;
      if (spare > 0 && s.bars.length) s._bh = Math.round(Math.min(200, BH + spare / s.bars.length));
      const L = lay(s);
      let g = bars2svg(s, L, { sel, col: s.col, lit: ctx.lit || null });
      let y = L.end + (s.bars.length ? 4 : 0);
      // no bars yet: the empty workspace (a tap = a new bar)
      if (!s.bars.length) { const h0 = (s.story ? 180 : 280) + Math.max(0, Math.floor(spare) - 2); g += `<g data-tray="bar"><rect class="pa-ti" x="6" y="${y}" width="${W - 12}" height="${h0}" rx="18" style="stroke:var(--line)"/><text x="${W / 2}" y="${y + h0 / 2}" font-size="32" text-anchor="middle" dominant-baseline="middle" class="pa-empty" pointer-events="none">Tap New bar${s.story ? ', or a name in the story' : ''}</text></g>`; y += h0 + 4; }
      // the tray: a tap acts (a new bar, a brace for the picked bar, a ? on the picked part); a drag puts it where it drops
      const ty = y + 6, TH = 88;
      g += `<rect class="pa-trayb" x="6" y="${ty}" width="${W - 12}" height="${TH}" rx="16"/>`;
      const qx = 512, qw = s.T ? 120 : W - 532;
      g += `<g data-tray="bar"><rect class="pa-ti" x="20" y="${ty + 10}" width="230" height="${TH - 20}" rx="12"/>` + PA.label(135, ty + TH / 2, '＋ New bar', 34, 'pa-tt', 210) + '</g>';
      g += `<g data-tray="brace"><rect class="pa-ti" x="266" y="${ty + 10}" width="230" height="${TH - 20}" rx="12"/><path class="pa-brace" d="M284 ${ty + 32} v8 Q284 ${ty + 46} 294 ${ty + 46} H322 Q332 ${ty + 46} 332 ${ty + 58} Q332 ${ty + 46} 342 ${ty + 46} H370 Q380 ${ty + 46} 380 ${ty + 40} v-8"/>` + PA.label(436, ty + TH / 2, 'Total', 34, 'pa-tt') + '</g>';
      g += `<g data-tray="q"><rect class="qbox" x="${qx}" y="${ty + 10}" width="${qw}" height="${TH - 20}" rx="12"/>` + PA.label(qx + qw / 2, ty + TH / 2, '?', 50, 'qtxt') + '</g>';
      if (s.T) g += `<g data-tray="chk"><rect class="pa-ti${s.chk ? ' on' : ''}" x="648" y="${ty + 10}" width="${W - 668}" height="${TH - 20}" rx="12"/>` + PA.label(648 + (W - 668) / 2, ty + TH / 2, '✓ Check', 34, 'pa-tt', W - 690) + '</g>';
      y = ty + TH + 10;
      // the problem's model, step by step (or all of it with Show answer)
      const step = s.all ? 9 : s.show;
      if (s.T && step > 0) {
        const M = layout(s.T.bars, y + 50);
        g += `<rect class="pa-modelbox" x="6" y="${y}" width="${W - 12}" height="${M.end - y + 10}" rx="16"/><text x="26" y="${y + 34}" font-size="26" font-weight="700" class="t-muted">The problem's model${s.all ? '' : ` (step ${Math.min(step, STEPS)} of ${STEPS})`}</text>`;
        const Tb = modelBars(s);
        g += bars2svg(s, Object.assign({}, M, { rows: M.rows.map((r, i) => Object.assign({}, r, { b: Tb[i] })) }), { pre: 'm', step, mv: s.all ? null : s.mv });
        if (!s.all && step < STEPS) g += `<g data-next="1"><rect class="pa-next" x="${W - 240}" y="${y + 6}" width="220" height="60" rx="14"/>` + PA.label(W - 130, y + 36, 'Next step ▸', 28, 'pa-nextt') + '</g>';
        y = M.end + 16;
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${y}" xmlns="${NS}" role="img" aria-label="Bar model builder">${g}</svg>`;
      size(ctx, W, y);
    },
    parts: '[data-seg], [data-gap], [data-brace], [data-blab], [data-tray], [data-next]',
    part(ctx, el) {
      const c = el.closest && el.closest('.wyt [data-seg], .wyt [data-gap], .wyt [data-brace]'); if (!c) return null;
      if (c.dataset.seg) { const [b, i] = c.dataset.seg.split('_'); return 'b' + b + 's' + i; }
      return 'b' + (c.dataset.gap || c.dataset.brace) + (c.dataset.gap ? 'g' : 'r');
    },
    partLabel(ctx, el) {
      const d = el.dataset, s = ctx.s;
      if (d.tray) return { bar: 'New bar', brace: 'Brace for the total of the picked bar', q: 'Question mark for the picked part', chk: 'Check my model' }[d.tray];
      if (d.next) return 'Next step of the model';
      const b = s.bars.find(x => x.id === +(d.seg || d.gap || d.brace || d.blab || '').split('_')[0]);
      const nm = b && b.label ? b.label : 'Bar';
      if (d.seg) return nm + ': part ' + (+d.seg.split('_')[1] + 1); if (d.gap) return nm + ': the difference'; if (d.brace) return nm + ': the total'; return nm + ': its name';
    },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    bar: (s, id) => s.bars.find(b => b.id === id),
    // the size a number gives a part; with no number the part keeps its size
    setVal(s, b, kind, i, v) {
      const n = num(v);
      if (kind === 'seg') {
        const old = b.segs[i].w; b.segs[i].v = v;
        if (fin(n) && n > 0) {
          // bars with no numbers yet keep their size next to this one (the first number sets the scale)
          const f = n / old, bare = x => x !== b && !x.segs.some(sg => fin(num(sg.v))) && !(x.gap && fin(num(x.gap.v)));
          if (!s.bars.some(x => x !== b && !bare(x)) && !b.segs.some((sg, j) => j !== i && fin(num(sg.v)))) s.bars.forEach(x => { if (bare(x)) { x.segs.forEach(sg => { sg.w *= f; }); if (x.gap) x.gap.w *= f; } });
          if (b.eq) b.segs.forEach(sg => { sg.w = n; }); else b.segs[i].w = n; def.fitGaps(s);
        }
      }
      else if (kind === 'gap') { b.gap.v = v; if (fin(n) && n > 0) b.gap.w = n; }
      else b.brace.v = v;
    },
    // a difference reaches to the longest bar
    fitGaps(s) { const mx = Math.max(0, ...s.bars.map(total)); s.bars.forEach(b => { if (b.gap) { const d = mx - total(b); if (d > 1e-9 && !fin(num(b.gap.v))) b.gap.w = d; } }); },
    newBar(s, label, at) {
      if (s.bars.length >= MAXB) return false;
      const mx = Math.max(0, ...s.bars.map(total)), w = mx ? mx * 0.6 : 10, b = { id: s.nid++, label: label || '', segs: [{ v: '', w }], gap: null, brace: null };
      s.bars.splice(at == null ? s.bars.length : clamp(at, 0, s.bars.length), 0, b); return b;
    },
    delBar(s, b) { const bid = b.id; s.bars = s.bars.filter(x => x !== b); Object.keys(s.col).forEach(k => { if (k.startsWith('b' + bid + 's') || k === 'b' + bid + 'g' || k === 'b' + bid + 'r') delete s.col[k]; }); },
    brace(s, b) { if (b.brace) { b.brace = null; delete s.col['b' + b.id + 'r']; } else b.brace = { v: '' }; },
    split(s, b, i, n) {
      n = Math.min(n, MAXS - b.segs.length + 1); if (n < 2) return false;
      const sg = b.segs[i], each = sg.w / n, nv = fin(num(sg.v)) ? round(num(sg.v) / n, 6) : '';
      const pre = 'b' + b.id + 's', c = s.col[pre + i], col = {};
      Object.keys(s.col).forEach(k => { const m = k.startsWith(pre) && k.slice(pre.length).match(/^(\d+)$/); if (!m) { col[k] = s.col[k]; return; } const j = +m[1]; if (j < i) col[k] = s.col[k]; else if (j > i) col[pre + (j + n - 1)] = s.col[k]; });
      if (c) for (let j = 0; j < n; j++) col[pre + (i + j)] = c; s.col = col;
      b.segs.splice(i, 1, ...Array.from({ length: n }, () => ({ v: nv, w: each })));
      if (b.segs.length === n) b.eq = true;
    },
    // Parts + / −: a bar in one piece or in equal parts gets one equal part more / less (equal numbers stay: 4 groups of 25
    // -> 5 groups of 25); a bar in unequal parts splits the picked part in 2, or joins it with the next one
    resplit(s, b, i, d) {
      const n = b.segs.length, pre = 'b' + b.id + 's';
      if (d > 0 && n >= MAXS) return false;
      if (d < 0 && n <= 1) return false;
      if (d > 0 && n === 1) return def.split(s, b, 0, 2);
      if (d > 0 && !b.eq) return def.split(s, b, i, 2);
      if (b.eq) {
        // the numbers in it all the same (4 groups of 25): each part keeps its size and number, the bar grows or shrinks;
        // else the bar keeps its length and its parts lose their numbers (a "?" stays)
        const m = n + d, vs = b.segs.map(sg => sg.v), ns = vs.filter(x => x !== '' && !isQ(x) && fin(num(x))), same = ns.length && ns.every(x => key(x) === key(ns[0]));
        const T = total(b), w0 = b.segs[0].w;
        b.segs = Array.from({ length: m }, (_, k) => { const x = k < n ? vs[k] : ''; return same ? { v: x, w: w0 } : { v: isQ(x) ? '?' : '', w: T / m }; });
        b.eq = m > 1; Object.keys(s.col).forEach(k => { if (k.startsWith(pre)) delete s.col[k]; }); def.fitGaps(s); return;
      }
      const j = i < n - 1 ? i : i - 1, a = b.segs[j], c = b.segs[j + 1], ok = x => x !== '' && !isQ(x) && fin(num(x));
      b.segs.splice(j, 2, { v: ok(a.v) && ok(c.v) ? round(num(a.v) + num(c.v), 6) : '', w: a.w + c.w });
      const col = {}; Object.keys(s.col).forEach(k => { const m = k.startsWith(pre) && k.slice(pre.length).match(/^(\d+)$/); if (!m) { col[k] = s.col[k]; return; } const x = +m[1]; if (x <= j) col[k] = s.col[k]; else if (x > j + 1) col[pre + (x - 1)] = s.col[k]; }); s.col = col;
    },
    blank(s) { for (let j = s.bars.length - 1; j >= 0; j--) { const b = s.bars[j]; if (b.brace && b.brace.v === '') return { o: b.brace }; if (b.gap && b.gap.v === '') return { o: b.gap }; for (let i = b.segs.length - 1; i >= 0; i--) if (b.segs[i].v === '') return { o: b.segs[i] }; } return null; },
    // a tap on the tray acts at once
    trayTap(ctx, kind) {
      const s = ctx.s, P = picked(ctx);
      if (kind === 'bar') {
        if (s.bars.length >= MAXB) return ctx.toast('Up to 5 bars');
        ctx.act(() => { const b = def.newBar(s); ctx.sel = { k: 'b' + b.id + 'l' }; });
        return ctx.toast(s.story ? 'A new bar: tap a name for it' : 'A new bar');
      }
      if (kind === 'chk') return ctx.act(() => { s.chk = !s.chk; if (P) ctx.sel = { k: P.k }; });
      if (kind === 'brace') {
        let B = P ? P.b : null; if (!B) for (let j = s.bars.length - 1; j >= 0 && !B; j--) if (!s.bars[j].brace) B = s.bars[j];
        if (!B) return ctx.toast(s.bars.length ? 'Tap a bar first' : 'Add a bar first');
        return ctx.act(() => { def.brace(s, B); ctx.sel = { k: 'b' + B.id + (B.brace ? 'r' : 'l') }; });
      }
      if (P && P.kind !== 'lab') return ctx.act(() => { P.o.v = isQ(P.o.v) ? '' : '?'; ctx.sel = { k: P.k }; });
      const x = def.blank(s); if (!x) return ctx.toast(s.bars.length ? 'Tap a part first' : 'Add a bar first');
      ctx.act(() => { x.o.v = '?'; });
    },
    // a tap acts at once (no pop-up): the tray adds; a part, the difference, the total or a name is picked (its controls
    // under the picture); a picked thing tapped again is let go
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, d = el.closest && el.closest('[data-seg], [data-gap], [data-brace], [data-blab], [data-tray], [data-next]'); if (!d) return;
      const ds = d.dataset;
      if (ds.next) return ctx.act(() => { s.show = Math.min(STEPS, s.show + 1); delete s.mv; });
      if (ds.tray) return def.trayTap(ctx, ds.tray);
      const k = ds.seg ? 'b' + ds.seg.replace('_', 's') : ds.gap ? 'b' + ds.gap + 'g' : ds.brace ? 'b' + ds.brace + 'r' : 'b' + ds.blab + 'l';
      ctx.sel = ctx.sel && ctx.sel.k === k ? null : { k }; ctx.draw();
    },
    // what is under a drawing point: { bar, kind, i } (a row: the bar)
    hit(s, p) {
      const L = lay(s), inR = (r, m = 0) => r && p[0] >= r[0] - m && p[0] <= r[0] + r[2] + m && p[1] >= r[1] - m && p[1] <= r[1] + r[3] + m;
      for (const r of L.rows) {
        for (let i = 0; i < r.segs.length; i++) if (inR(r.segs[i])) return { b: r.b, kind: 'seg', i };
        if (inR(r.gap)) return { b: r.b, kind: 'gap', i: 0 };
        if (r.brace && inR([r.brace[0], r.brace[1], r.brace[2], r.brace[3]])) return { b: r.b, kind: 'brace', i: 0 };
        if (p[1] >= r.y - 10 && p[1] <= r.y + r.h) return { b: r.b, kind: 'row', i: 0, at: L.rows.indexOf(r) };
      }
      return { b: null, kind: 'space', at: p[1] < Y0 ? 0 : L.rows.length, inWork: p[1] < L.end + 20 };
    },
    mount(ctx) {
      const s0 = () => ctx.s;
      // the story: a name makes (or finds, or names the picked) bar; a number goes into the picked part
      ctx.v.note.addEventListener('click', e => {
        const s = s0(), b = e.target.closest('button'); if (!b) return;
        const P = picked(ctx);
        if (b.dataset.name) {
          const nm = b.dataset.name;
          if (P && P.kind === 'lab') { ctx.act(() => { P.b.label = nm; ctx.sel = { k: P.k }; }); return ctx.toast(`The bar is ${nm}`); }
          const f = s.bars.find(x => x.label === nm);
          if (f) { ctx.sel = { k: 'b' + f.id + 'l' }; ctx.draw(); return ctx.toast(`${nm} has a bar`); }
          const free = s.bars.find(x => !x.label);
          if (!free && s.bars.length >= MAXB) return ctx.toast('Up to 5 bars');
          ctx.act(() => { const x = free || def.newBar(s, nm); x.label = nm; ctx.sel = null; });
          return ctx.toast(free ? `The bar is ${nm}` : `A bar for ${nm}`);
        }
        if (b.dataset.sn) {
          const v = round(num(b.dataset.sn), 6);
          if (P && P.kind !== 'lab') { ctx.act(() => { def.setVal(s, P.b, P.kind, P.i, v); ctx.sel = { k: P.k }; }); return ctx.toast(`${b.dataset.sn} is in the model`); }
          const lit = new Set(); s.bars.forEach(x => { x.segs.forEach((sg, i) => { if (key(sg.v) === key(v)) lit.add('b' + x.id + 's' + i); }); if (x.gap && key(x.gap.v) === key(v)) lit.add('b' + x.id + 'g'); });
          ctx.lit = lit; ctx.draw(); setTimeout(() => { ctx.lit = null; ctx.draw(); }, 1600);
          return ctx.toast(lit.size ? `${b.dataset.sn} is lit up in the model` : `Tap a part, then tap ${b.dataset.sn} to put it in`);
        }
      });
      // stretch a bar by its right end (equal parts stay equal)
      PA.drag(ctx, '[data-end]', {
        start: el => { const s = s0(), b = def.bar(s, +el.dataset.end); if (!b) return null; const L = lay(s); return { b, u: L.u, x0: L.rows.find(r => r.b === b).end, t0: total(b), saved: false }; },
        move: (st, p) => {
          const s = s0(), b = def.bar(s, st.b.id); if (!b) return;
          let t = Math.max(st.t0 * 0.08, st.t0 + (p[0] - st.x0) / st.u);
          const unit = s.scale || 10 ** Math.floor(Math.log10(Math.max(st.t0, 1e-6)) - 1); t = Math.max(unit, Math.round(t / unit) * unit);
          if (!st.saved) { ctx.save(); st.saved = true; }
          if (b.eq || b.segs.length === 1) b.segs.forEach(sg => { sg.w = t / b.segs.length; });
          else { const rest = total(b) - b.segs[b.segs.length - 1].w; b.segs[b.segs.length - 1].w = Math.max(unit, t - rest); }
          def.fitGaps(s); ctx.draw();
        },
        end: () => ctx.draw(),
      });
      // drag from the tray: a new bar, a brace onto a bar, a "?" onto a part
      W1.gestures(ctx, {
        noRing: () => true,
        grab: el => { const t = el.closest && el.closest('[data-tray]:not([data-tray="chk"])'); return t ? t.dataset.tray : null; },
        over: (ref, p) => {
          const h = def.hit(s0(), p);
          if (ref === 'bar') return { text: s0().bars.length >= MAXB ? 'Up to 5 bars' : 'A new bar', go: s0().bars.length < MAXB && (h.kind !== 'space' || h.inWork) };
          if (ref === 'brace') return { text: h.b ? 'Total of ' + (h.b.label || 'this bar') : 'Onto a bar', go: !!h.b && !h.b.brace };
          return { text: h.kind === 'seg' || h.kind === 'gap' || h.kind === 'brace' ? '? here' : 'Onto a part', go: ['seg', 'gap', 'brace'].includes(h.kind) };
        },
        drop: (ref, p) => {
          const s = s0(), h = def.hit(s, p);
          if (ref === 'bar') return ctx.act(() => { if (h.kind === 'space' && !h.inWork) return false; if (!def.newBar(s, '', h.kind === 'space' ? h.at : h.at != null ? h.at + 1 : s.bars.indexOf(h.b) + 1)) return false; });
          if (ref === 'brace') return ctx.act(() => { if (!h.b || h.b.brace) return false; h.b.brace = { v: '' }; });
          return ctx.act(() => { if (h.kind === 'seg') h.b.segs[h.i].v = '?'; else if (h.kind === 'gap') h.b.gap.v = '?'; else if (h.kind === 'brace') h.b.brace.v = '?'; else return false; });
        },
      });
    },
    trayC(ctx, k) { return elC(ctx, `[data-tray="${k}"]`); },
    segC(ctx, j, i) { const s = ctx.s, L = lay(s), r = L.rows[clamp(j, 0, L.rows.length - 1)]; if (!r) return null; const q = r.segs[clamp(i, 0, r.segs.length - 1)]; return P2S(ctx, q[0] + q[2] / 2, q[1] + q[3] / 2); },
    endC(ctx, j) { const s = ctx.s, L = lay(s), r = L.rows[clamp(j, 0, L.rows.length - 1)]; return r ? P2S(ctx, r.end, r.y + r.bh / 2) : null; },
    help: [
      { demo: 'tap', say: 'Tap New bar in the tray, or drag it up. Or tap a name in the story.', show: ctx => ({ tap: true, pts: [def.trayC(ctx, 'bar') || elC(ctx, '.wy-f button')] }) },
      { demo: 'drag', say: 'Drag the right end of a bar to make it longer or shorter.', show: ctx => { const a = def.endC(ctx, 0) || def.trayC(ctx, 'bar'); return { pts: [a, [a[0] + 60, a[1]], [a[0] + 110, a[1]]] }; } },
      { demo: 'tap', say: 'Tap a part, then tap a number in the story to put it in. Or use − and + under the picture.', show: ctx => ({ tap: true, pts: [def.segC(ctx, 0, 0) || def.trayC(ctx, 'bar')] }) },
      { demo: 'split', say: 'Tap a part, then Parts + to split the bar into equal parts.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="parts"][data-cd="1"]') || def.segC(ctx, 0, 0) || def.trayC(ctx, 'bar')] }) },
      { demo: 'tap', say: 'Tap a part, then tap the ? in the tray to show what we want to find. Total puts a brace under the bar.', show: ctx => ({ tap: true, pts: [def.trayC(ctx, 'q')] }) },
      { demo: 'tap', say: 'Tap Check in the tray. It ticks what matches and asks you one question.', show: ctx => ({ tap: true, pts: [def.trayC(ctx, 'chk') || def.trayC(ctx, 'bar')] }) },
    ],
    tips: ['Read the story twice: "Who is in it? Who has more?" Tap the names to make the bars, then size them before any numbers.',
      'Keyword traps: "more" does not always mean add. The longer bar shows who has more.',
      'Use Check, not a red cross: it asks one question about the first difference. The gear shows the problem\'s model under the class\'s one.',
      'Two-step problems: build the first step, check it, then add a bar for the second step.'],
    coach: [
      { at: ctx => { const r = (ctx.win || ctx.root).querySelector('[data-tray="bar"] rect'); return r ? r.getBoundingClientRect() : null; }, say: 'Tap New bar, or tap a name in the story.', side: 'above' },
      { at: ctx => { const r = (ctx.win || ctx.root).querySelector('[data-tray="q"] rect'); return r ? r.getBoundingClientRect() : null; }, say: 'Tap a part, then tap the ? to put it there.', side: 'above' },
      HELPBTN],
    check, equation, target, layout, init,
  };
  TK.define(def);
})();
