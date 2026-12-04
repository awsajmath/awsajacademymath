/* Kit tool: barbuilder (Bar model builder: students draw it; planned tool, batch A). Set-up keys (every shape the lessons use):
     { k: 'barbuilder', story: "Ali has 386 marbles ...", target: { a barmodel set-up: mode partwhole | compare | equal | share |
       group, whole, parts, labels, bars: [{ label, value }], diff, total, groups, each, unit, answer, label, k: 'barmodel' },
       start: 'blank' | 'bars' | 'partial', scale, allowSplit, answer }
   Every lesson set-up has story (or none) + target; start is never given, so it is 'blank' from G3 and 'bars' (the target's
   bars drawn to size, no numbers) in G1-G2 (TOOL_SPECS 3.5 "Bars placed for younger students"). target values may be numbers,
   "?", decimals, fractions ("2/5", written stacked) or money; target.k and target.label are ignored here. `parts` and `tiny`
   are not used (the tray always offers bar, brace and "?").
   The story sits under the header with its names and numbers as buttons: tap a name = a bar with that name; tap a part, then a
   number = the number goes in the part. The workspace: bars line up at the left; the tray under them holds a new bar, a brace
   (the total) and a "?". Gestures: drag from the tray onto the workspace or a bar; drag a bar's right end = stretch it; tap a
   part -> bubble (type the number, ?, split into equal parts, colour); tap a bar's name -> bubble (name it, brace, the
   difference, take it away). Check ticks what matches the problem's model and asks one question about the first difference;
   Show model builds the problem's model step by step under the students' one (theirs is kept); 👁 shows it all, the answer and
   the equation. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, PA = window.AwsajPA; if (!TK || !W1 || !PA) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const { num, isQ, fin, round, nfmt } = PA;
  const W = 1100, LW = 190, BX = 210, AW = 850, BH = 84, MAXB = 5, MAXS = 12;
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
  function layout(bars, y0) {
    const mx = Math.max(1e-9, ...bars.map(b => total(b) + (b.gap ? b.gap.w : 0))), u = AW / mx, rows = [];
    let y = y0;
    bars.forEach(b => {
      const r = { b, y, segs: [], gap: null, brace: null }; let x = BX;
      b.segs.forEach(sg => { const w = Math.max(44, sg.w * u); r.segs.push([x, y, w, BH]); x += w; });
      r.end = x; if (b.gap) { const w = Math.max(44, b.gap.w * u); r.gap = [x, y, w, BH]; }
      y += BH;
      if (b.brace) { r.brace = [BX, y + 6, r.end - BX, 104]; y += 112; } else y += 26;
      r.h = y - r.y; rows.push(r);
    });
    return { rows, u, end: y };
  }
  // one model's SVG (the students' one: interactive; the problem's: pre = 'm', non-interactive, `step` 1-4)
  function bars2svg(s, L, o = {}) {
    const sel = o.sel || {}, pre = o.pre || '', col = o.col || {}, lit = o.lit || null, step = o.step == null ? 9 : o.step;
    let g = '';
    const val = v => step < 2 && !isQ(v) ? '' : step < 3 && isQ(v) ? '' : v;
    L.rows.forEach(r => {
      const b = r.b, bid = pre + 'b' + b.id;
      const lab = b.label || '', lq = lab === '?';
      g += `<g ${pre ? '' : `data-blab="${b.id}"`}><rect class="pa-hit${sel.k === bid + 'l' ? ' hi' : ''}" x="8" y="${r.y}" width="${LW - 14}" height="${BH}" rx="12"/>` +
        (lq ? `<rect class="qbox" x="${LW / 2 - 34}" y="${r.y + BH / 2 - 26}" width="68" height="52" rx="10"/>` + PA.label(LW / 2, r.y + BH / 2, '?', 34, 'qtxt')
          : lab ? PA.label(LW / 2, r.y + BH / 2, lab, 30, 'pa-unit', LW - 24) : PA.label(LW / 2, r.y + BH / 2, pre ? '' : 'name?', 22, 'pa-empty')) + '</g>';
      r.segs.forEach((q, i) => {
        const sg = b.segs[i], k = bid + 's' + i, v = val(sg.v), c = col[k], t = vtxt(s, v), hid = isQ(v);
        g += `<g ${pre ? '' : `data-seg="${b.id}_${i}"`}><rect class="pa-seg${b.segs.length > 1 && i % 2 ? ' alt' : ''}${hid ? ' q' : ''}${sel.k === k || (lit && lit.has(k)) ? ' hi' : ''}" x="${q[0]}" y="${q[1]}" width="${q[2]}" height="${q[3]}"${c && !hid ? ` style="fill:${c}"` : ''}/>` +
          (t ? PA.label(q[0] + q[2] / 2, q[1] + q[3] / 2, t, hid ? 38 : 32, hid ? 'qtxt' : 'pa-pt', q[2] - 10) : '') + '</g>';
      });
      if (r.gap) {
        const q = r.gap, k = bid + 'g', v = val(b.gap.v), t = vtxt(s, v), hid = isQ(v), c = col[k];
        g += `<g ${pre ? '' : `data-gap="${b.id}"`}><rect class="pa-seg gap${hid ? ' q' : ''}${sel.k === k || (lit && lit.has(k)) ? ' hi' : ''}" x="${q[0]}" y="${q[1]}" width="${q[2]}" height="${q[3]}"${c ? ` style="fill:${c};fill-opacity:.5"` : ''}/>` + (t ? PA.label(q[0] + q[2] / 2, q[1] + q[3] / 2, t, 32, hid ? 'qtxt' : 'atxt', q[2] - 10) : '') + '</g>';
      }
      if (r.brace && step >= 4 || r.brace && !pre) {
        const [x, y, w] = r.brace, m = x + w / 2, k = bid + 'r', v = val(b.brace.v), t = vtxt(s, v), hid = isQ(v), c = col[k];
        g += `<g ${pre ? '' : `data-brace="${b.id}"`}><path class="pa-brace${sel.k === k ? ' hi' : ''}" d="M${x + 2} ${y} v10 Q${x + 2} ${y + 20} ${x + 14} ${y + 20} H${m - 14} Q${m} ${y + 20} ${m} ${y + 34} Q${m} ${y + 20} ${m + 14} ${y + 20} H${x + w - 14} Q${x + w - 2} ${y + 20} ${x + w - 2} ${y + 10} v-10"${c ? ` style="stroke:${c}"` : ''}/>`;
        const bw = Math.max(90, (t || 'xx').length * 20 + 30);
        g += `<rect class="${hid ? 'qbox' : 'pa-pv'}${sel.k === k ? ' hi' : ''}" x="${m - bw / 2}" y="${y + 42}" width="${bw}" height="56" rx="12"${c && !hid ? ` style="stroke:${c}"` : ''}/>` + (t ? PA.label(m, y + 71, t, hid ? 36 : 32, hid ? 'qtxt' : 'pa-pt', bw - 12) : PA.label(m, y + 71, pre ? '' : 'total?', 22, 'pa-empty')) + '</g>';
      }
      if (!pre) g += `<rect class="pa-end" data-end="${b.id}" x="${r.end - 18}" y="${r.y - 8}" width="36" height="${BH + 16}" rx="8"/><line class="bm-grip" x1="${r.end - 4}" x2="${r.end - 4}" y1="${r.y + 24}" y2="${r.y + BH - 24}"/><line class="bm-grip" x1="${r.end + 4}" x2="${r.end + 4}" y1="${r.y + 24}" y2="${r.y + BH - 24}"/>`;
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
  const def = {
    key: 'barbuilder', title: 'Bar model builder', icon: '▭', place: 'tab', kit: 'Bar', headH: 0, winId: 'p-barbuilder',
    winW: (ctx, AW) => Math.min(AW, 1280),
    init,
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.bars = Array.isArray(s.bars) ? s.bars : []; },
    read(ctx) {
      const s = ctx.s, T = s.T; if (!T || T.ans == null) return [];
      const a = typeof T.ans === 'number' ? vtxt(s, T.ans) : String(T.ans), u = W1.unitWord(s.unit);
      return [{ k: 'ans', label: 'Answer', val: a + (u && typeof T.ans === 'number' ? ' ' + u : ''), html: PA.fhtml(a + (u && typeof T.ans === 'number' ? ' ' + u : '')), big: true }];
    },
    edit: {},
    settings: { _pa: ctx => PA.edit(ctx) },
    extras(ctx) {
      const s = ctx.s; if (!s.T) return '';
      return `<div class="wy-seg" role="group" aria-label="Check"><button type="button" data-bb="chk" aria-pressed="${!!s.chk}" title="Check my model against the problem">${TK.util.icon('check')}<span>Check</span></button>` +
        `<button type="button" data-bb="show" aria-pressed="${s.show > 0}" title="Build the problem's model step by step under yours">${s.show > 0 ? 'Hide model' : 'Show model'}</button></div>`;
    },
    headClick(ctx, b) {
      const s = ctx.s;
      if (b.dataset.bb === 'chk') ctx.act(() => { s.chk = !s.chk; });
      if (b.dataset.bb === 'show') ctx.act(() => { s.show = s.show > 0 ? 0 : 1; });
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
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {};
      const L = layout(s.bars, 24);
      let g = bars2svg(s, L, { sel, col: s.col, lit: ctx.lit || null });
      let y = L.end + (s.bars.length ? 6 : 0);
      if (!s.bars.length) { g += `<text x="${W / 2}" y="${y + 60}" font-size="26" text-anchor="middle" class="pa-empty" pointer-events="none">Drag a bar from the tray${s.story ? ', or tap a name in the story' : ''}</text>`; y += 110; }
      // the tray
      const ty = y + 10;
      g += `<rect class="pa-trayb" x="10" y="${ty}" width="${W - 20}" height="112" rx="16"/>`;
      g += `<g data-tray="bar"><rect class="pa-ti" x="40" y="${ty + 18}" width="330" height="76" rx="10"/>` + PA.label(205, ty + 56, '＋ New bar', 30, 'pa-tt') + '</g>';
      g += `<g data-tray="brace"><rect class="pa-ti" x="410" y="${ty + 18}" width="300" height="76" rx="10"/><path class="pa-brace" d="M440 ${ty + 36} v8 Q440 ${ty + 52} 452 ${ty + 52} H510 Q522 ${ty + 52} 522 ${ty + 64} Q522 ${ty + 52} 534 ${ty + 52} H592 Q604 ${ty + 52} 604 ${ty + 44} v-8"/>` + PA.label(655, ty + 56, 'Total', 28, 'pa-tt') + '</g>';
      g += `<g data-tray="q"><rect class="qbox" x="750" y="${ty + 18}" width="140" height="76" rx="12"/>` + PA.label(820, ty + 56, '?', 44, 'qtxt') + '</g>';
      g += `<text x="${W - 40}" y="${ty + 62}" font-size="22" text-anchor="end" class="pa-empty" pointer-events="none">drag onto a bar</text>`;
      y = ty + 112 + 16;
      // the problem's model, step by step (or all of it with 👁)
      const step = s.all ? 9 : s.show;
      if (s.T && step > 0) {
        const M = layout(s.T.bars, y + 54);
        g += `<rect class="pa-modelbox" x="10" y="${y}" width="${W - 20}" height="${M.end - y + 14}" rx="16"/><text x="30" y="${y + 34}" font-size="24" font-weight="700" class="t-muted">The problem's model${s.all ? '' : ` (step ${Math.min(step, STEPS)} of ${STEPS})`}</text>`;
        const sT = Object.assign({}, s, { unit: s.unit }), Tb = s.all ? s.T.bars.map(b => { const c = clone(b); const fill = x => isQ(x) ? (s.T.ans != null ? (fin(num(s.T.ans)) ? num(s.T.ans) : String(s.T.ans)) : x) : x; c.segs.forEach(sg => { sg.v = fill(sg.v); }); if (c.gap) c.gap.v = fill(c.gap.v); if (c.brace) c.brace.v = fill(c.brace.v); return c; }) : s.T.bars;
        g += bars2svg(sT, Object.assign({}, M, { rows: M.rows.map((r, i) => Object.assign({}, r, { b: Tb[i] })) }), { pre: 'm', step });
        if (!s.all && step < STEPS) g += `<g data-next="1"><rect class="pa-next" x="${W - 230}" y="${y + 6}" width="200" height="56" rx="14"/>` + PA.label(W - 130, y + 34, 'Next step ▸', 26, 'pa-nextt') + '</g>';
        y = M.end + 30;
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
      if (d.tray) return { bar: 'New bar: drag it up', brace: 'Brace for the total: drag it onto a bar', q: 'Question mark: drag it onto a part' }[d.tray];
      if (d.next) return 'Next step of the model';
      const b = s.bars.find(x => x.id === +(d.seg || d.gap || d.brace || d.blab || '').split('_')[0]);
      const nm = b && b.label ? b.label : 'Bar';
      if (d.seg) return nm + ': part ' + (+d.seg.split('_')[1] + 1); if (d.gap) return nm + ': the difference'; if (d.brace) return nm + ': the total'; return nm + ': its name';
    },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    bar: (s, id) => s.bars.find(b => b.id === id),
    // the size a typed number gives a part; with no number the part keeps its size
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
    askVal(ctx, b, kind, i, what) {
      const s = ctx.s;
      PA.ask(ctx, { title: `Type ${what}`, value: '', dot: true, ok: n => { if (!(n >= 0 && n < 1e8)) return 'Up to 99,999,999'; def.setVal(s, b, kind, i, round(n, 6)); } });
    },
    segBub(ctx, bid, i) {
      const s = ctx.s, b = def.bar(s, bid); if (!b) return null; const sg = b.segs[i], k = 'b' + bid + 's' + i, q = isQ(sg.v);
      ctx.last = { bid, kind: 'seg', i, t: Date.now() };
      return { title: (b.label ? b.label + ': ' : '') + (b.segs.length > 1 ? 'part ' + (i + 1) : 'the bar') + (sg.v !== '' ? ' = ' + vtxt(s, sg.v) : ''), acts: [
        { id: 'type', ic: 'pencil', label: 'Type the number', hint: 'Or tap a number in the story', pri: true, close: true, run: () => { setTimeout(() => def.askVal(ctx, b, 'seg', i, 'the number in this part'), 0); return false; } },
        q ? { id: 'unq', ic: 'none', label: 'Take the ? away', hint: 'The part is blank again', run: () => { sg.v = ''; } } : { id: 'q', ic: 'eye', label: 'Put ? here', hint: 'Or drag the ? from the tray', run: () => { sg.v = '?'; } },
        { id: 'split', ic: 'split', label: 'Split into equal parts', hint: 'Pick 2 to 10 parts', dis: !s.split || b.segs.length >= MAXS, why: s.split ? 'Up to 12 parts' : 'Splitting is off for this problem', close: true, run: () => { setTimeout(() => def.splitMenu(ctx, b, i), 0); return false; } },
        PA.colAct(() => s.col[k] || null, c => def.setCol(ctx, k, c), b.eq ? 'Color this part' : 'Color this part')] };
    },
    splitMenu(ctx, b, i) {
      const el = ctx.v.box.querySelector(`[data-seg="${b.id}_${i}"]`) || ctx.v.box;
      PA.choose(ctx, el, 'Split into how many equal parts?', '', [2, 3, 4, 5, 6, 7, 8, 9, 10].map(n => [n, n]), v => ctx.act(() => def.split(ctx.s, b, i, +v)));
    },
    split(s, b, i, n) {
      n = Math.min(n, MAXS - b.segs.length + 1); if (n < 2) return false;
      const sg = b.segs[i], each = sg.w / n, nv = fin(num(sg.v)) ? round(num(sg.v) / n, 6) : '';
      const pre = 'b' + b.id + 's', c = s.col[pre + i], col = {};
      Object.keys(s.col).forEach(k => { const m = k.startsWith(pre) && k.slice(pre.length).match(/^(\d+)$/); if (!m) { col[k] = s.col[k]; return; } const j = +m[1]; if (j < i) col[k] = s.col[k]; else if (j > i) col[pre + (j + n - 1)] = s.col[k]; });
      if (c) for (let j = 0; j < n; j++) col[pre + (i + j)] = c; s.col = col;
      b.segs.splice(i, 1, ...Array.from({ length: n }, () => ({ v: nv, w: each })));
      if (b.segs.length === n) b.eq = true;
    },
    gapBub(ctx, bid) {
      const s = ctx.s, b = def.bar(s, bid); if (!b || !b.gap) return null; const k = 'b' + bid + 'g', q = isQ(b.gap.v);
      ctx.last = { bid, kind: 'gap', i: 0, t: Date.now() };
      return { title: 'The difference' + (b.gap.v !== '' ? ' = ' + vtxt(s, b.gap.v) : ''), acts: [
        { id: 'type', ic: 'pencil', label: 'Type the difference', hint: 'Or tap a number in the story', pri: true, close: true, run: () => { setTimeout(() => def.askVal(ctx, b, 'gap', 0, 'the difference'), 0); return false; } },
        q ? { id: 'unq', ic: 'none', label: 'Take the ? away', hint: 'It is blank again', run: () => { b.gap.v = ''; } } : { id: 'q', ic: 'eye', label: 'Put ? here', hint: 'Or drag the ? from the tray', run: () => { b.gap.v = '?'; } },
        { id: 'del', ic: 'trash', label: 'Take the difference away', hint: 'The bar stays', close: true, run: () => { b.gap = null; delete s.col[k]; } },
        PA.colAct(() => s.col[k] || null, c => def.setCol(ctx, k, c), 'Color the difference')] };
    },
    braceBub(ctx, bid) {
      const s = ctx.s, b = def.bar(s, bid); if (!b || !b.brace) return null; const k = 'b' + bid + 'r', q = isQ(b.brace.v);
      ctx.last = { bid, kind: 'brace', i: 0, t: Date.now() };
      return { title: 'The total' + (b.brace.v !== '' ? ' = ' + vtxt(s, b.brace.v) : ''), acts: [
        { id: 'type', ic: 'pencil', label: 'Type the total', hint: 'Or tap a number in the story', pri: true, close: true, run: () => { setTimeout(() => def.askVal(ctx, b, 'brace', 0, 'the total'), 0); return false; } },
        q ? { id: 'unq', ic: 'none', label: 'Take the ? away', hint: 'It is blank again', run: () => { b.brace.v = ''; } } : { id: 'q', ic: 'eye', label: 'Put ? here', hint: 'Or drag the ? from the tray', run: () => { b.brace.v = '?'; } },
        { id: 'del', ic: 'trash', label: 'Take the brace away', hint: 'The bar stays', close: true, run: () => { b.brace = null; delete s.col[k]; } },
        PA.colAct(() => s.col[k] || null, c => def.setCol(ctx, k, c), 'Color the brace')] };
    },
    labBub(ctx, bid) {
      const s = ctx.s, b = def.bar(s, bid); if (!b) return null; const mx = Math.max(...s.bars.map(total));
      return { title: b.label ? 'Bar: ' + b.label : 'This bar', acts: [
        { id: 'name', ic: 'pencil', label: 'Name the bar', hint: 'Or tap a name in the story', pri: !b.label, close: true, run: () => { setTimeout(() => def.nameMenu(ctx, b), 0); return false; } },
        { id: 'brace', ic: 'plus', label: 'Add a brace for the total', hint: 'Or drag the brace from the tray', dis: !!b.brace, why: 'It has a brace already', run: () => { b.brace = { v: '' }; } },
        { id: 'gap', ic: 'plus', label: 'Add the difference', hint: 'A dashed part up to the longest bar', dis: !!b.gap || total(b) >= mx - 1e-9, why: b.gap ? 'It has one already' : 'This bar is the longest', run: () => { b.gap = { v: '', w: mx - total(b) }; } },
        { id: 'del', ic: 'trash', label: 'Take this bar away', hint: 'Undo brings it back', close: true, run: () => { s.bars = s.bars.filter(x => x !== b); Object.keys(s.col).forEach(k => { if (k.startsWith('b' + bid + 's') || k === 'b' + bid + 'g' || k === 'b' + bid + 'r') delete s.col[k]; }); } }] };
    },
    nameMenu(ctx, b) {
      const el = ctx.v.box.querySelector(`[data-blab="${b.id}"]`) || ctx.v.box, opts = nameList(ctx.s).concat(['A', 'B', 'Part', '?']).filter((x, i, a) => a.indexOf(x) === i).slice(0, 10);
      PA.choose(ctx, el, 'Name the bar', b.label, opts.map(x => [x, x === '?' ? '? (how many parts)' : x]), v => ctx.act(() => { b.label = v; }));
    },
    trayBub(ctx, kind) {
      const s = ctx.s;
      if (kind === 'bar') return { title: 'A new bar', acts: [
        { id: 'add', ic: 'plus', label: 'Add a bar', hint: 'Or drag it up to the bars', pri: true, dis: s.bars.length >= MAXB, why: 'Up to 5 bars', run: () => { def.newBar(s); } },
        { id: 'same', ic: 'plus', label: 'Add a bar the same size', hint: 'As the last bar', dis: !s.bars.length || s.bars.length >= MAXB, why: s.bars.length ? 'Up to 5 bars' : 'Add a first bar', run: () => { const l = s.bars[s.bars.length - 1], b = def.newBar(s); b.segs[0].w = total(l); } }] };
      if (kind === 'brace') return { title: 'Brace for the total', acts: [
        { id: 'last', ic: 'plus', label: 'Put it under the last bar', hint: 'Or drag it onto any bar', pri: true, dis: !s.bars.length || !!s.bars[s.bars.length - 1].brace, why: s.bars.length ? 'It has a brace already' : 'Add a bar first', run: () => { s.bars[s.bars.length - 1].brace = { v: '' }; } },
        { id: 'help', ic: 'eye', label: 'What is a brace?', hint: 'It shows the total of a bar', run: () => { setTimeout(() => ctx.toast('A brace joins the parts: the number under it is the total.'), 0); return false; } }] };
      return { title: 'The ?', acts: [
        { id: 'help', ic: 'eye', label: 'Drag it onto a part', hint: 'The ? is what we want to find', pri: true, run: () => { setTimeout(() => ctx.toast('Drag the ? onto the part we want to find.'), 0); return false; } },
        { id: 'last', ic: 'plus', label: 'Put it in the last blank part', hint: 'Or drag it', dis: !def.blank(s), why: 'There is no blank part', run: () => { const x = def.blank(s); if (x) x.o.v = '?'; } }] };
    },
    blank(s) { for (let j = s.bars.length - 1; j >= 0; j--) { const b = s.bars[j]; if (b.brace && b.brace.v === '') return { o: b.brace }; if (b.gap && b.gap.v === '') return { o: b.gap }; for (let i = b.segs.length - 1; i >= 0; i--) if (b.segs[i].v === '') return { o: b.segs[i] }; } return null; },
    tap(ctx, el, at) {
      TK.closePops();
      const s = ctx.s, d = el.closest && el.closest('[data-seg], [data-gap], [data-brace], [data-blab], [data-tray], [data-next]'); if (!d) return;
      const ds = d.dataset;
      if (ds.next) return ctx.act(() => { s.show = Math.min(STEPS, s.show + 1); });
      if (ds.tray) return ctx.bubble(at, () => def.trayBub(ctx, ds.tray));
      if (ds.seg) { const [b, i] = ds.seg.split('_').map(Number); ctx.sel = { k: 'b' + b + 's' + i }; ctx.draw(); return ctx.bubble(at, () => def.segBub(ctx, b, i)); }
      if (ds.gap) { const b = +ds.gap; ctx.sel = { k: 'b' + b + 'g' }; ctx.draw(); return ctx.bubble(at, () => def.gapBub(ctx, b)); }
      if (ds.brace) { const b = +ds.brace; ctx.sel = { k: 'b' + b + 'r' }; ctx.draw(); return ctx.bubble(at, () => def.braceBub(ctx, b)); }
      if (ds.blab) { const b = +ds.blab; ctx.sel = { k: 'b' + b + 'l' }; ctx.draw(); return ctx.bubble(at, () => def.labBub(ctx, b)); }
    },
    // what is under a drawing point: { bar, kind, i } (a row: the bar)
    hit(s, p) {
      const L = layout(s.bars, 24), inR = (r, m = 0) => r && p[0] >= r[0] - m && p[0] <= r[0] + r[2] + m && p[1] >= r[1] - m && p[1] <= r[1] + r[3] + m;
      for (const r of L.rows) {
        for (let i = 0; i < r.segs.length; i++) if (inR(r.segs[i])) return { b: r.b, kind: 'seg', i };
        if (inR(r.gap)) return { b: r.b, kind: 'gap', i: 0 };
        if (r.brace && inR([r.brace[0], r.brace[1], r.brace[2], r.brace[3]])) return { b: r.b, kind: 'brace', i: 0 };
        if (p[1] >= r.y - 10 && p[1] <= r.y + r.h) return { b: r.b, kind: 'row', i: 0, at: L.rows.indexOf(r) };
      }
      return { b: null, kind: 'space', at: p[1] < 24 ? 0 : L.rows.length, inWork: p[1] < L.end + 20 };
    },
    mount(ctx) {
      const s0 = () => ctx.s;
      // the story: a name makes (or finds) its bar; a number goes into the part tapped last
      ctx.v.note.addEventListener('click', e => {
        const s = s0(), b = e.target.closest('button'); if (!b) return;
        if (b.dataset.name) {
          const nm = b.dataset.name, f = s.bars.find(x => x.label === nm);
          if (f) { ctx.sel = { k: 'b' + f.id + 'l' }; ctx.draw(); return ctx.toast(`${nm} has a bar`); }
          const free = s.bars.find(x => !x.label);
          ctx.act(() => { if (free) free.label = nm; else if (!def.newBar(s, nm)) return false; });
          return ctx.toast(free ? `The bar is ${nm}` : `A bar for ${nm}`);
        }
        if (b.dataset.sn) {
          const v = round(num(b.dataset.sn), 6), L = ctx.last, bb = L && Date.now() - L.t < 20000 ? def.bar(s, L.bid) : null;
          if (bb && (L.kind !== 'seg' || bb.segs[L.i]) && (L.kind !== 'gap' || bb.gap) && (L.kind !== 'brace' || bb.brace)) {
            ctx.act(() => def.setVal(s, bb, L.kind, L.i, v)); ctx.last = null; return ctx.toast(`${b.dataset.sn} is in the model`);
          }
          const lit = new Set(); s.bars.forEach(x => { x.segs.forEach((sg, i) => { if (key(sg.v) === key(v)) lit.add('b' + x.id + 's' + i); }); if (x.gap && key(x.gap.v) === key(v)) lit.add('b' + x.id + 'g'); });
          ctx.lit = lit; ctx.draw(); setTimeout(() => { ctx.lit = null; ctx.draw(); }, 1600);
          return ctx.toast(lit.size ? `${b.dataset.sn} is lit up in the model` : `Tap a part, then tap ${b.dataset.sn} to put it in`);
        }
      });
      // stretch a bar by its right end (equal parts stay equal)
      PA.drag(ctx, '[data-end]', {
        start: el => { const s = s0(), b = def.bar(s, +el.dataset.end); if (!b) return null; const L = layout(s.bars, 24); return { b, u: L.u, x0: L.rows.find(r => r.b === b).end, t0: total(b), saved: false }; },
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
        grab: el => { const t = el.closest && el.closest('[data-tray]'); return t ? t.dataset.tray : null; },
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
    segC(ctx, j, i) { const s = ctx.s, L = layout(s.bars, 24), r = L.rows[clamp(j, 0, L.rows.length - 1)]; if (!r) return null; const q = r.segs[clamp(i, 0, r.segs.length - 1)]; return P2S(ctx, q[0] + q[2] / 2, q[1] + q[3] / 2); },
    endC(ctx, j) { const s = ctx.s, L = layout(s.bars, 24), r = L.rows[clamp(j, 0, L.rows.length - 1)]; return r ? P2S(ctx, r.end, r.y + BH / 2) : null; },
    help: [
      { demo: 'drag', say: 'Drag a new bar from the tray up to the bars. Or tap a name in the story.', show: ctx => { const a = def.trayC(ctx, 'bar'); return { pts: a ? [a, [a[0] + 20, a[1] - 60], [a[0] + 40, a[1] - 130]] : [elC(ctx, '.wy-f button')] }; } },
      { demo: 'drag', say: 'Drag the right end of a bar to make it longer or shorter.', show: ctx => { const a = def.endC(ctx, 0) || def.trayC(ctx, 'bar'); return { pts: [a, [a[0] + 60, a[1]], [a[0] + 110, a[1]]] }; } },
      { demo: 'tap', say: 'Tap a part, then tap a number in the story to put it in.', show: ctx => ({ tap: true, pts: [def.segC(ctx, 0, 0) || def.trayC(ctx, 'bar')] }) },
      { demo: 'split', say: 'Tap a part, then Split into equal parts.', show: ctx => ({ tap: true, pts: [def.segC(ctx, 0, 0) || def.trayC(ctx, 'bar')] }) },
      { demo: 'drag', say: 'Drag the ? onto the part we want to find. Drag the brace under a bar for its total.', show: ctx => { const a = def.trayC(ctx, 'q'), b = def.segC(ctx, 0, 0) || [a[0], a[1] - 120]; return { pts: [a, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], b] }; } },
      { demo: 'tap', say: 'Tap Check. It ticks what matches and asks you one question.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-bb="chk"]') || def.trayC(ctx, 'bar')] }) },
    ],
    tips: ['Read the story twice: "Who is in it? Who has more?" Tap the names to make the bars, then size them before any numbers.',
      'Keyword traps: "more" does not always mean add. The longer bar shows who has more.',
      'Use Check, not a red cross: it asks one question about the first difference. Show model builds the right model under the class\'s one.',
      'Two-step problems: build the first step, check it, then add a bar for the second step.'],
    coach: [
      { at: ctx => { const r = (ctx.win || ctx.root).querySelector('[data-tray="bar"] rect'); return r ? r.getBoundingClientRect() : null; }, say: 'Drag a new bar up, or tap a name in the story.', side: 'above' },
      { at: ctx => { const r = (ctx.win || ctx.root).querySelector('[data-tray="q"] rect'); return r ? r.getBoundingClientRect() : null; }, say: 'Drag the ? onto the part we want to find.', side: 'above' },
      HELPBTN],
    check, equation, target, layout, init,
  };
  TK.define(def);
})();
