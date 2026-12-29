/* Awsaj lesson player: interactive maths tools that open already set up for a problem.
   Loaded before player.js. Registers window.LESSON_TOOLS_EXTRA = { key: [buttonLabel, fn(cfg)] }.
   Each tool takes the problem's setup dict (see the guide's Tools row); with no cfg it opens a sensible default.
   The teacher sets nothing: "Change numbers" inside each tool is an optional extra.
   Any number may be "?": an unknown, drawn as a "?" box the teacher taps to reveal the value
   (from answers[i], then answer, then worked out from the other numbers). */
(function () {
  'use strict';
  const FONT = 'font-family="Andika, sans-serif"';
  const INK = '#1d2a3a', GREEN = '#1E7B34', ORANGE = '#E07B00';
  const PARTS = ['#ffe08a', '#a8d5a2', '#f4b6a6', '#c9b3f0'];
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  // text for HTML with every fraction drawn stacked (numerator over denominator, never a slash): "3/4" -> stacked 3 over 4
  const fracH = s => esc(s).replace(/(\d+)\/(\d+)/g, '<span class="tk-fr"><span>$1</span><span>$2</span></span>');
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const fin = v => typeof v === 'number' && isFinite(v);
  const sum = a => a.reduce((s, x) => s + x, 0);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  // read a number from 7, "7", "QR 2.50", "1,200", "3/4", "1 1/2"
  function num(v) {
    if (typeof v === 'number') return v;
    if (typeof v !== 'string') return NaN;
    const s = v.replace(/[$¢,]|\bQR\b|\bdh\b/gi, '').replace(/\s+/g, ' ').trim();
    let m = s.match(/^(-?\d+) (\d+)\/(\d+)$/); if (m) return +m[1] + m[2] / m[3];
    m = s.match(/^(-?\d+(?:\.\d+)?)\/(\d+(?:\.\d+)?)$/); if (m) return m[1] / m[2];
    return /^-?\d*\.?\d+$/.test(s) ? parseFloat(s) : NaN;
  }
  function fmt(v, unit) {
    if (typeof v !== 'number') return v == null ? '' : String(v);
    // money units are Qatari only: "QR" (or an old "$") writes QR 4.50; "dh" (or an old "¢") writes 45 dh
    if (unit === 'QR' || unit === '$') return 'QR ' + (Number.isInteger(v) ? v.toLocaleString('en-US') : v.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }));
    const s = v.toLocaleString('en-US', { maximumFractionDigits: 3 });
    return unit === 'dh' || unit === '¢' || unit === 'c' ? s + ' dh' : s;
  }
  const unitWord = u => (u && !['QR', '$', 'dh', '¢', 'c'].includes(u)) ? String(u) : '';
  // the value a "?" reveals: answers[i], then answer (when it is the only unknown), then the worked-out value
  function pick(st, i, computed, nUnknown) {
    if (Array.isArray(st.answers) && st.answers[i] != null) return st.answers[i];
    if (st.answer != null && nUnknown === 1) return st.answer;
    if (fin(computed)) return Math.round(computed * 1000) / 1000;
    return st.answer != null ? st.answer : '?';
  }
  const shown = (st, key) => !!(st.all || (st.rev && st.rev[key]));
  // a cfg from the guide is a plain object; a click from a toolbar button passes an Event
  function norm(cfg) {
    if (!cfg || typeof cfg !== 'object' || Array.isArray(cfg) || typeof cfg.preventDefault === 'function' || cfg.nodeType) return {};
    try { return JSON.parse(JSON.stringify(cfg)); } catch (e) { return {}; }
  }

  /* ---------- SVG pieces ---------- */
  const T = (x, y, s, size = 30, fill = INK, anchor = 'middle', weight = 700) =>
    `<text x="${x}" y="${y}" font-size="${size}" font-weight="${weight}" fill="${fill}" text-anchor="${anchor}" dominant-baseline="central" ${FONT}>${esc(s)}</text>`;
  const R = (x, y, w, h, fill, extra = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${fill}" stroke="${INK}" stroke-width="3" ${extra}/>`;
  const fitSize = (s, w, base) => clamp((w - 10) / (Math.max(1, String(s).length) * 0.6), 13, base);
  const svgOpen = (w, h) => `<svg class="tk-svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" xmlns="http://www.w3.org/2000/svg">`;
  // a bar cell: filled part with its value, or a dashed "?" part that reveals on tap
  function cell(st, key, x, y, w, h, fill, value, unknown, unit) {
    const txt = unknown ? (shown(st, key) ? fmt(value, unit) : '?') : fmt(value, unit);
    const col = unknown ? (shown(st, key) ? GREEN : ORANGE) : INK;
    const body = R(x, y, w, h, unknown ? '#fff' : fill, unknown ? 'stroke-dasharray="10 6"' : '') + T(x + w / 2, y + h / 2, txt, fitSize(txt, w, 34), col);
    return unknown ? `<g class="tk-q" data-q="${key}">${body}</g>` : body;
  }
  // a stand-alone "?" box (or a plain value when known)
  function qbox(st, key, cx, cy, value, unknown, size = 30, unit) {
    const v = fmt(value, unit);
    if (!unknown) return T(cx, cy, v, size);
    const on = shown(st, key), w = Math.max(size * 1.9, String(v).length * size * 0.62 + 26), h = size * 1.55;
    return `<g class="tk-q" data-q="${key}"><rect x="${cx - w / 2}" y="${cy - h / 2}" width="${w}" height="${h}" rx="8" fill="#fff" stroke="${on ? GREEN : ORANGE}" stroke-width="3" stroke-dasharray="${on ? '' : '8 5'}"/>${T(cx, cy, on ? v : '?', size, on ? GREEN : ORANGE)}</g>`;
  }
  // a row of words and boxes centred on cx: items are strings or {key, value, unknown}
  function line(st, cx, cy, items, size = 30, unit) {
    const wOf = it => typeof it === 'string' ? it.length * size * 0.6 : Math.max(size * 1.9, String(fmt(it.value, unit)).length * size * 0.62 + 26);
    const gap = size * 0.45, total = sum(items.map(wOf)) + gap * (items.length - 1);
    let x = cx - total / 2, out = '';
    items.forEach(it => {
      const w = wOf(it);
      out += typeof it === 'string' ? T(x + w / 2, cy, it, size) : qbox(st, it.key, x + w / 2, cy, it.value, it.unknown, size, unit);
      x += w + gap;
    });
    return out;
  }
  // widths in proportion to values, each at least min, adding up to total
  function fitW(vals, total, min) {
    let v = vals.map(x => Math.max(0, fin(x) ? x : 0)); if (!sum(v)) v = v.map(() => 1);
    if (min * v.length > total) min = total / v.length;
    let w = v.map(x => x / sum(v) * total);
    for (let k = 0; k < 4; k++) {
      const small = w.map(x => x < min - 0.01), n = small.filter(Boolean).length;
      if (!n || n === w.length) break;
      const big = sum(w.filter((x, i) => !small[i])), rest = total - n * min;
      w = w.map((x, i) => small[i] ? min : x / big * rest);
    }
    return w;
  }
  // "one whole": a blue rounded ring round every part of a whole that is fully shaded, with a small "1 whole" tag on the ring
  const WHOLE = '#1F5FA8';
  const wholeTag = (cx, cy) => `<g class="tk-whole-tag" pointer-events="none"><rect x="${cx - 52}" y="${cy - 14}" width="104" height="28" rx="14" fill="${WHOLE}"/>` +
    `<text x="${cx}" y="${cy + 1}" font-size="18" font-weight="700" fill="#fff" text-anchor="middle" dominant-baseline="central" ${FONT}>1 whole</text></g>`;
  // a ring box round x, y, w, h (pad outside it); the tag sits on the ring's top edge (tagX: its center, default the box's right end)
  const wholeRing = (x, y, w, h, pad = 12, tagX) => `<rect class="tk-whole" x="${x - pad}" y="${y - pad}" width="${w + 2 * pad}" height="${h + 2 * pad}" rx="${pad + 6}" fill="none" stroke="${WHOLE}" stroke-width="5" pointer-events="none"/>` +
    wholeTag(tagX != null ? tagX : x + w - 52, y - pad);
  const wholeCircle = (cx, cy, r, pad = 10) => `<circle class="tk-whole" cx="${cx}" cy="${cy}" r="${r + pad}" fill="none" stroke="${WHOLE}" stroke-width="5" pointer-events="none"/>` + wholeTag(cx, cy - r - pad);
  function svgXY(svg, e) {
    const r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal;
    return [(e.clientX - r.left) * vb.width / (r.width || 1), (e.clientY - r.top) * vb.height / (r.height || 1)];
  }

  /* ---------- panel frame, buttons, "Change numbers" ---------- */
  function frame(b) {
    b.classList.add('tk');
    b.innerHTML = '<div class="tk-view"></div><div class="tk-out"></div><div class="tk-btns"></div><details class="tk-set"><summary>Change numbers</summary><div class="tk-row"></div></details>';
    const q = s => b.querySelector(s);
    return { b, view: q('.tk-view'), out: q('.tk-out'), btns: q('.tk-btns'), set: q('.tk-set'), row: q('.tk-row') };
  }
  function btn(box, label, fn, cls) {
    const x = document.createElement('button'); x.type = 'button'; x.textContent = label; if (cls) x.className = cls;
    x.addEventListener('click', fn); box.appendChild(x); return x;
  }
  const pv = s => { s = String(s).trim(); if (s === '') return undefined; if (s === '?') return '?'; const n = Number(s.replace(/,/g, '')); return isNaN(n) ? s : n; };
  // f: {l: label, t: 'num'|'list'|'text'|'sel'|'chk', o: [[value, text]], get, set}
  const fld = (st, key, l, t = 'num', o) => ({ l, t, o, get: () => st[key], set: v => { st[key] = v; } });
  function fields(row, list, redraw) {
    row.innerHTML = '';
    list.forEach(f => {
      const lab = document.createElement('label'); lab.appendChild(document.createTextNode(f.l + ' '));
      let inp;
      if (f.t === 'sel') {
        inp = document.createElement('select');
        f.o.forEach(o => { const op = document.createElement('option'); op.value = o[0]; op.textContent = o[1]; inp.appendChild(op); });
        inp.value = f.get();
      } else {
        inp = document.createElement('input');
        if (f.t === 'chk') { inp.type = 'checkbox'; inp.checked = !!f.get(); }
        else { inp.type = 'text'; const v = f.get(); inp.value = f.t === 'list' ? (Array.isArray(v) ? v.join(', ') : '') : (v == null ? '' : v); inp.size = f.t === 'list' ? 12 : f.t === 'text' ? 9 : 4; }
      }
      inp.addEventListener('change', () => {
        let v;
        if (f.t === 'chk') v = inp.checked;
        else if (f.t === 'sel' || f.t === 'text') v = inp.value;
        else if (f.t === 'list') v = inp.value.split(',').map(s => s.trim()).filter(s => s !== '').map(pv);
        else v = pv(inp.value);
        f.set(v); redraw(true);
      });
      lab.appendChild(inp); row.appendChild(lab);
    });
  }
  // "?" taps inside an SVG view
  function tapQ(view, st, redraw) {
    view.addEventListener('click', e => {
      const g = e.target.closest && e.target.closest('[data-q]'); if (!g) return;
      const k = g.getAttribute('data-q'); st.rev[k] = !st.rev[k]; redraw();
    });
  }
  function showAll(box, st, redraw) {
    const x = btn(box, 'Show answers', () => { st.all = !st.all; if (!st.all) st.rev = {}; x.textContent = st.all ? 'Hide answers' : 'Show answers'; redraw(); });
    return x;
  }
  // an HTML "?" readout: <span> that reveals on tap
  function hq(st, key, value) {
    const on = shown(st, key);
    return `<span class="tk-hq${on ? ' on' : ''}" data-q="${key}">${on ? fracH(value) : '?'}</span>`;
  }
  function tapHQ(el, st, redraw) {
    el.addEventListener('click', e => { const s = e.target.closest && e.target.closest('[data-q]'); if (!s) return; const k = s.getAttribute('data-q'); st.rev[k] = !st.rev[k]; redraw(); });
  }

  // open (or replace) a tool panel; with no cfg a second press closes it, like the other tools
  function open(id, title, cfg, build, x, y) {
    const AP = window.AwsajPlayer; if (!AP || !AP.panel) return;
    const given = norm(cfg), has = Object.keys(given).length > 0, old = document.getElementById(id);
    let pos = null;
    if (old) { if (!has) { old.remove(); return; } pos = [old.style.left, old.style.top]; old.remove(); }
    const t = given.label ? String(given.label) : title;
    AP.panel(id, fracH(t), b => build(b, given, !has), x, y);
    const p = document.getElementById(id);
    if (p && pos) { p.style.left = pos[0]; p.style.top = pos[1]; }
  }

  /* ========== 1. Bar model ========== */
  const BAR_DEF = {
    partwhole: { whole: 10, parts: [6, '?'] },
    compare: { bars: [{ label: 'A', value: 12 }, { label: 'B', value: 7 }], diff: '?' },
    equal: { groups: 3, each: 4, total: '?' },
    share: { total: 12, groups: 3, each: '?' },
    group: { total: 12, each: 4, groups: '?' },
  };
  // part-whole numbers: works out the unknowns (shared with the cherry model)
  function solvePW(st) {
    const parts = Array.isArray(st.parts) && st.parts.length ? st.parts : [6, '?'];
    const wq = isQ(st.whole), pq = parts.map(isQ), nq = (wq ? 1 : 0) + pq.filter(Boolean).length;
    const known = parts.map((p, i) => pq[i] ? 0 : num(p));
    let wv = wq ? NaN : num(st.whole);
    const nPartQ = pq.filter(Boolean).length;
    let i = 0;
    const whole = { unknown: wq, value: wq ? pick(st, i++, nPartQ ? NaN : sum(known), nq) : st.whole };
    if (wq) wv = num(whole.value);
    const partQ = nPartQ === 1 && fin(wv) ? wv - sum(known) : NaN;
    const ps = parts.map((p, j) => pq[j] ? { unknown: true, value: pick(st, i++, partQ, nq) } : { unknown: false, value: p });
    // lengths for drawing
    const kn = ps.filter(p => !p.unknown).map(p => num(p.value)).filter(fin);
    const fill = fin(wv) && nPartQ ? (wv - sum(kn)) / nPartQ : (kn.length ? sum(kn) / kn.length : 1);
    ps.forEach(p => { const n = num(p.value); p.len = fin(n) && n > 0 ? n : (fill > 0 ? fill : 1); });
    return { whole, parts: ps };
  }
  function barmodel(b, cfg, fresh) {
    const f = frame(b);
    const mode0 = BAR_DEF[cfg.mode] ? cfg.mode : 'partwhole';
    // compare with a / b: the two bars (a is the first), the difference to find
    if (mode0 === 'compare' && !Array.isArray(cfg.bars) && (cfg.a != null || cfg.b != null)) {
      cfg = Object.assign({}, cfg, { bars: [{ value: cfg.a != null ? cfg.a : '?' }, { value: cfg.b != null ? cfg.b : '?' }] });
      if (cfg.diff === undefined) cfg.diff = '?';
    }
    let st = Object.assign({ mode: mode0 }, JSON.parse(JSON.stringify(BAR_DEF[mode0])), cfg, { mode: mode0, rev: {} });
    const X = 40, BW = 820, W = 900;
    function draw(reset) {
      if (reset) st.rev = {};
      const u = st.unit, word = unitWord(u);
      let g = '', H = 0;
      if (st.mode === 'partwhole') {
        const s = solvePW(st);
        g += cell(st, 'w', X, 20, BW, 90, '#cfe3f7', s.whole.value, s.whole.unknown, u);
        const ws = fitW(s.parts.map(p => p.len), BW, 70);
        let x = X;
        s.parts.forEach((p, i) => {
          g += cell(st, 'p' + i, x, 120, ws[i], 90, PARTS[i % 4], p.value, p.unknown, u);
          if (Array.isArray(st.labels) && st.labels[i] != null) g += T(x + ws[i] / 2, 240, st.labels[i], fitSize(st.labels[i], ws[i], 24), '#444', 'middle', 400);
          x += ws[i];
        });
        H = Array.isArray(st.labels) ? 265 : 230;
      } else if (st.mode === 'compare') {
        const bars = (Array.isArray(st.bars) && st.bars.length ? st.bars : BAR_DEF.compare.bars).map(x => (x && typeof x === 'object') ? x : { value: x });
        const bq = bars.map(x => isQ(x.value)), dq = isQ(st.diff), hasDiff = st.diff !== undefined && bars.length >= 2;
        const nq = bq.filter(Boolean).length + (dq && hasDiff ? 1 : 0);
        const vals = bars.map(x => num(x.value)), dn = num(st.diff);
        let i = 0;
        const shownV = bars.map((x, j) => {
          if (!bq[j]) return x.value;
          let c = NaN;
          if (bars.length >= 2 && j < 2 && fin(dn) && fin(vals[1 - j])) c = j === 0 ? vals[1] + dn : vals[0] - dn;  // first bar is the longer one
          return pick(st, i++, c, nq);
        });
        const lens = shownV.map(num);
        const dv = hasDiff ? (dq ? pick(st, i++, fin(lens[0]) && fin(lens[1]) ? Math.abs(lens[0] - lens[1]) : NaN, nq) : st.diff) : null;
        const known = lens.filter(fin), mx = Math.max(1, ...known);
        const LW = 170, AW = W - LW - 30;
        bars.forEach((x, j) => {
          const y = 20 + j * 120, L = fin(lens[j]) && lens[j] > 0 ? lens[j] : mx * 0.6, w = Math.max(70, L / mx * AW);
          if (x.label != null) g += T(LW - 14, y + 40, x.label, fitSize(x.label, LW - 20, 30), INK, 'end');
          g += cell(st, 'b' + j, LW, y, w, 80, PARTS[j % 4], shownV[j], bq[j], u);
        });
        if (hasDiff) {
          const L0 = fin(lens[0]) ? lens[0] : mx * 0.6, L1 = fin(lens[1]) ? lens[1] : mx * 0.6;
          const s = L0 < L1 ? 0 : 1, a = Math.max(70, Math.min(L0, L1) / mx * AW), z = Math.max(70, Math.max(L0, L1) / mx * AW);
          if (z - a > 4) {
            const y = 20 + s * 120, on = shown(st, 'd') || !dq, dtxt = dq ? (shown(st, 'd') ? fmt(dv, u) : '?') : fmt(dv, u);
            g += `<line x1="${LW + z}" y1="20" x2="${LW + z}" y2="${140 + 80}" stroke="#666" stroke-width="2" stroke-dasharray="6 5"/>`;
            g += `<g class="tk-q" data-q="d"><rect x="${LW + a}" y="${y}" width="${z - a}" height="80" fill="#fff" stroke="${on ? GREEN : ORANGE}" stroke-width="3" stroke-dasharray="10 6"/>` +
              T(LW + a + (z - a) / 2, y + 40, dtxt, fitSize(dtxt, z - a, 34), on ? GREEN : ORANGE) + '</g>';
            if (!dq) g = g.replace('class="tk-q" data-q="d"', '');
          }
        }
        H = 20 + bars.length * 120;
      } else {
        // equal groups, sharing, grouping: the whole on top, equal parts below
        const tq = isQ(st.total), gq = isQ(st.groups), eq = isQ(st.each);
        const nq = (tq ? 1 : 0) + (gq ? 1 : 0) + (eq ? 1 : 0);
        let i = 0;
        const tn = num(st.total), gn = num(st.groups), en = num(st.each);
        const T0 = tq ? pick(st, i++, fin(gn) && fin(en) ? gn * en : NaN, nq) : st.total;
        const G0 = gq ? pick(st, i++, fin(tn) && fin(en) && en ? tn / en : NaN, nq) : st.groups;
        const E0 = eq ? pick(st, i++, fin(tn) && fin(gn) && gn ? tn / gn : NaN, nq) : st.each;
        let n = Math.round(num(G0)); if (!fin(n) || n < 1) n = 4; n = Math.min(n, 60);
        g += cell(st, 't', X, 20, BW, 90, '#cfe3f7', T0, tq, u);
        const pw = BW / n;
        if (gq && !shown(st, 'g')) {
          // grouping: one group shown, the rest still to find
          g += cell(st, 'e', X, 120, pw, 90, PARTS[0], E0, eq, u);
          g += `<g class="tk-q" data-q="g">${R(X + pw, 120, BW - pw, 90, '#fff', 'stroke-dasharray="10 6"')}${T(X + pw + (BW - pw) / 2, 165, '. . .', 34, ORANGE)}</g>`;
        } else {
          for (let k = 0; k < n; k++) g += cell(st, 'e', X + k * pw, 120, pw, 90, PARTS[0], E0, eq, u);
        }
        g += `<path d="M${X} 225 v12 H${X + BW} v-12" fill="none" stroke="#666" stroke-width="2"/>`;
        g += line(st, W / 2, 268, [{ key: 'g', value: G0, unknown: gq }, (num(G0) === 1 ? 'group' : 'groups')], 28);
        H = 300;
      }
      if (word) { g += T(W / 2, H + 18, word, 26, '#555', 'middle', 400); H += 40; }
      f.view.innerHTML = svgOpen(W, H + 10) + g + '</svg>';
    }
    const MODES = [['partwhole', 'Part-whole'], ['compare', 'Compare'], ['equal', 'Equal groups'], ['share', 'Share'], ['group', 'Group']];
    function ctl() {
      const m = { l: 'Model', t: 'sel', o: MODES, get: () => st.mode, set: v => { st = Object.assign({ mode: v, unit: st.unit }, JSON.parse(JSON.stringify(BAR_DEF[v])), { rev: {} }); sa.textContent = 'Show answers'; ctl(); } };
      const list = [m];
      if (st.mode === 'partwhole') list.push(fld(st, 'whole', 'Whole'), fld(st, 'parts', 'Parts', 'list'));
      else if (st.mode === 'compare') {
        const bar = (j, k) => ({ l: (k === 'label' ? 'Bar ' + (j + 1) + ' name' : 'value'), t: k === 'label' ? 'text' : 'num',
          get: () => (st.bars[j] || {})[k], set: v => { st.bars = (st.bars || []).slice(); st.bars[j] = Object.assign({}, st.bars[j], { [k]: v }); } });
        if (!Array.isArray(st.bars)) st.bars = BAR_DEF.compare.bars.slice();
        list.push(bar(0, 'label'), bar(0, 'value'), bar(1, 'label'), bar(1, 'value'), fld(st, 'diff', 'Difference'));
      } else list.push(fld(st, 'total', 'Total'), fld(st, 'groups', 'Groups'), fld(st, 'each', 'Each'));
      list.push(fld(st, 'unit', 'Unit', 'text'));
      fields(f.row, list, r => { draw(r); });
    }
    // st is replaced when the model type changes, so taps always read the current one
    f.view.addEventListener('click', e => { const t = e.target.closest && e.target.closest('[data-q]'); if (!t) return; const k = t.getAttribute('data-q'); st.rev[k] = !st.rev[k]; draw(); });
    const sa = btn(f.btns, 'Show answers', () => { st.all = !st.all; if (!st.all) st.rev = {}; sa.textContent = st.all ? 'Hide answers' : 'Show answers'; draw(); });
    ctl(); draw(); if (fresh) f.set.open = true;
  }

  /* ========== 2. Part-whole (cherry) model ========== */
  function partwhole(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ whole: 10, parts: [6, '?'] }, cfg, { rev: {} });
    function draw(reset) {
      if (reset) st.rev = {};
      if (Array.isArray(st.parts)) st.parts = st.parts.slice(0, 4);
      if (!Array.isArray(st.parts) || st.parts.length < 2) st.parts = [st.parts && st.parts[0] != null ? st.parts[0] : 6, '?'];
      const s = solvePW(st), n = s.parts.length, W = 760, cx = W / 2;
      const sp = n <= 2 ? 320 : n === 3 ? 240 : 180, pr = n > 3 ? 70 : 80, wr = 88;
      const xs = s.parts.map((p, i) => cx + (i - (n - 1) / 2) * sp);
      let g = xs.map(x => `<line x1="${cx}" y1="110" x2="${x}" y2="330" stroke="${INK}" stroke-width="4"/>`).join('');
      const circ = (key, x, y, r, fill, p) => {
        const t = p.unknown ? (shown(st, key) ? fmt(p.value, st.unit) : '?') : fmt(p.value, st.unit);
        const col = p.unknown ? (shown(st, key) ? GREEN : ORANGE) : INK;
        const body = `<circle cx="${x}" cy="${y}" r="${r}" fill="${p.unknown ? '#fff' : fill}" stroke="${INK}" stroke-width="4" ${p.unknown ? 'stroke-dasharray="12 7"' : ''}/>` + T(x, y, t, fitSize(t, r * 1.8, 44), col);
        return p.unknown ? `<g class="tk-q" data-q="${key}">${body}</g>` : body;
      };
      g += circ('w', cx, 110, wr, '#cfe3f7', s.whole);
      s.parts.forEach((p, i) => { g += circ('p' + i, xs[i], 330, pr, '#ffe08a', p); });
      f.view.innerHTML = svgOpen(W, 430) + g + '</svg>';
      // fact family (facts: true, or the factfamily tool): the 4 (or 8) number sentences from the whole and 2 parts, tap each to show
      const w = fmt(s.whole.value, st.unit), a = s.parts[0] && fmt(s.parts[0].value, st.unit), c = s.parts[1] && fmt(s.parts[1].value, st.unit);
      if (st.facts && n === 2) {
        let fs = [`${a} + ${c} = ${w}`, `${c} + ${a} = ${w}`, `${w} − ${a} = ${c}`, `${w} − ${c} = ${a}`];
        if (eight) fs = fs.concat([`${w} = ${a} + ${c}`, `${w} = ${c} + ${a}`, `${c} = ${w} − ${a}`, `${a} = ${w} − ${c}`]);
        f.out.innerHTML = '<div class="tk-facts">' + fs.map((x, i) => hq(st, 'f' + i, x)).join('') + '</div>';
      } else f.out.innerHTML = '';
    }
    let eight = st.facts === 8 || st.facts === '8';
    if (st.facts) { const eb = btn(f.btns, eight ? '4 facts' : '8 facts', () => { eight = !eight; eb.textContent = eight ? '4 facts' : '8 facts'; draw(); }); }
    tapQ(f.view, st, () => draw());
    tapHQ(f.out, st, () => draw());
    showAll(f.btns, st, () => draw());
    fields(f.row, [fld(st, 'whole', 'Whole'), fld(st, 'parts', 'Parts (2 to 4)', 'list')], draw);
    draw(); if (fresh) f.set.open = true;
  }

  /* ========== 3. Fraction bars ========== */
  function fractionbar(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ den: 4, shaded: 3 }, cfg, { rev: {} });
    let on = [];
    // shaded "?" with an answer: the bars open empty (the children shade them) and "Show answer" shades the answer
    const target = () => isQ(st.shaded) ? Math.max(0, Math.round(num(Array.isArray(st.answers) ? st.answers[0] : st.answer)) || 0) : null;
    const setup = () => {
      st.den = clamp(Math.round(num(st.den)) || 4, 1, 100);
      const sh = Math.max(0, Math.round(num(st.shaded)) || 0), need = Math.max(sh, target() || 0);
      st.nb = clamp(Math.round(num(st.bars)) || Math.max(1, Math.ceil(need / st.den)), 1, 8);
      on = Array.from({ length: st.nb * st.den }, (x, i) => i < sh);
    };
    // each bar is one whole: rows leave room for the "1 whole" ring and its tag
    const RH = 136, Y0 = 40;
    function draw(reset) {
      if (reset) { st.rev = {}; setup(); }
      const W = 900, X = 70, BW = 790, d = st.den, pw = BW / d, lab = st.labelParts === true;
      let g = '';
      for (let k = 0; k < st.nb; k++) {
        const y = Y0 + k * RH;
        g += T(X - 34, y + 45, '1', 30);
        for (let j = 0; j < d; j++) {
          const i = k * d + j;
          g += `<g class="tk-part" data-i="${i}">${R(X + j * pw, y, pw, 90, on[i] ? '#7fb3e6' : '#fff')}` +
            (lab ? fracT(X + j * pw + pw / 2, y + 45, 1, d, clamp(pw / 3.2, 12, 24), INK) : '') + '</g>';
        }
        if (on.slice(k * d, k * d + d).every(Boolean)) g += wholeRing(X, y, BW, 90, 14);
      }
      f.view.innerHTML = svgOpen(W, Y0 + st.nb * RH - 20) + g + '</svg>';
      const c = on.filter(Boolean).length, wh = Math.floor(c / d), r = c % d;
      const txt = c + '/' + d + (c > d && d > 1 ? ' = ' + wh + (r ? ' ' + r + '/' + d : '') : '');
      f.out.innerHTML = 'Shaded: ' + hq(st, 'f', txt);
    }
    f.view.addEventListener('click', e => { const p = e.target.closest && e.target.closest('[data-i]'); if (!p) return; const i = +p.getAttribute('data-i'); on[i] = !on[i]; draw(); });
    tapHQ(f.out, st, () => draw());
    if (target() != null) btn(f.btns, 'Show answer', () => { const t = target(); while (st.nb < 8 && st.nb * st.den < t) { st.nb++; on = on.concat(Array(st.den).fill(false)); } on = on.map((x, i) => i < t); st.rev.f = true; draw(); });
    btn(f.btns, 'Clear', () => { on = on.map(() => false); draw(); });
    btn(f.btns, '+ 1 bar', () => { st.nb = Math.min(8, st.nb + 1); st.bars = st.nb; on = on.concat(Array(st.den).fill(false)); draw(); });
    btn(f.btns, '− 1 bar', () => { if (st.nb > 1) { st.nb--; st.bars = st.nb; on = on.slice(0, st.nb * st.den); draw(); } });
    fields(f.row, [fld(st, 'den', 'Parts in each bar'), fld(st, 'shaded', 'Shaded'), fld(st, 'bars', 'Bars'), fld(st, 'labelParts', 'Label parts', 'chk')], draw);
    setup(); draw(); if (fresh) f.set.open = true;
  }

  /* ========== 4. Array ========== */
  function array(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ rows: 3, cols: 4 }, cfg, { rev: {} });
    function draw(reset) {
      if (reset) st.rev = {};
      const rq = isQ(st.rows), cq = isQ(st.cols), tn = num(st.total);
      let r = Math.round(num(st.rows)), c = Math.round(num(st.cols));
      if (rq && fin(tn) && fin(c) && c) r = tn / c; if (cq && fin(tn) && fin(r) && r) c = tn / r;
      r = clamp(Math.round(r) || 3, 1, 30); c = clamp(Math.round(c) || 4, 1, 30);
      const W = 900, sp = Math.min(70, 760 / c, 400 / r), dr = sp * 0.36, ox = (W - c * sp) / 2 + 20, oy = 60;
      const s = Math.round(num(st.split)), hasS = fin(s) && s > 0 && s < c;
      let g = T(ox + c * sp / 2, 28, cq && !shown(st, 'c') ? '? columns' : c + (c === 1 ? ' column' : ' columns'), 24, '#555', 'middle', 400);
      g += T(ox - 18, oy + r * sp / 2, rq && !shown(st, 'r') ? '?' : String(r), 28, '#555', 'end', 400);
      for (let i = 0; i < r; i++) for (let j = 0; j < c; j++)
        g += `<circle cx="${ox + j * sp + sp / 2}" cy="${oy + i * sp + sp / 2}" r="${dr}" fill="${hasS && j >= s ? '#ffd23f' : '#e63946'}" stroke="${INK}" stroke-width="2"/>`;
      if (hasS) g += `<line x1="${ox + s * sp}" y1="${oy - 12}" x2="${ox + s * sp}" y2="${oy + r * sp + 12}" stroke="${INK}" stroke-width="4" stroke-dasharray="10 6"/>`;
      let y = oy + r * sp + 40;
      const nq = (rq ? 1 : 0) + (cq ? 1 : 0) + 1;
      if (st.showTotal !== false) {  // showTotal: false hides the rows × columns = total line
        let i = 0;
        const R0 = rq ? pick(st, i++, r, nq) : r, C0 = cq ? pick(st, i++, c, nq) : c;
        const tot = pick(st, i++, r * c, nq);
        g += line(st, W / 2, y, [{ key: 'r', value: R0, unknown: rq }, '×', { key: 'c', value: C0, unknown: cq }, '=', { key: 't', value: tot, unknown: true }], 34);
        y += 55;
        if (hasS) {
          g += line(st, ox + s * sp / 2, y, [r + ' × ' + s, '=', { key: 's1', value: r * s, unknown: true }], 26);
          g += line(st, ox + s * sp + (c - s) * sp / 2, y, [r + ' × ' + (c - s), '=', { key: 's2', value: r * (c - s), unknown: true }], 26);
          y += 45;
        }
      }
      f.view.innerHTML = svgOpen(W, y) + g + '</svg>';
    }
    tapQ(f.view, st, () => draw());
    showAll(f.btns, st, () => draw());
    btn(f.btns, 'Turn around', () => { const r = st.rows; st.rows = st.cols; st.cols = r; delete st.split; st.rev = {}; fields(f.row, list, draw); draw(); });
    const list = [fld(st, 'rows', 'Rows'), fld(st, 'cols', 'Columns'), fld(st, 'split', 'Split after column'), { l: 'Show rows × columns', t: 'chk', get: () => st.showTotal !== false, set: x => { st.showTotal = x; } }];
    fields(f.row, list, draw);
    draw(); if (fresh) f.set.open = true;
  }

  /* ========== 5. Equal groups ========== */
  function equalgroups(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ groups: 3, each: 4 }, cfg, { rev: {} });
    let m = {}, dealt = 0;
    const setup = () => {
      const tq = isQ(st.total) || st.total == null || st.total === '', gq = isQ(st.groups), eq = isQ(st.each);  // no total given: tap to show it
      const nq = (tq ? 1 : 0) + (gq ? 1 : 0) + (eq ? 1 : 0), tn = num(st.total), gn = num(st.groups), en = num(st.each);
      let G = gn, E = en, rem = num(st.remainder);
      if (gq && fin(tn) && fin(en) && en > 0) { G = Math.floor(tn / en); if (!fin(rem)) rem = tn - G * en; }
      if (eq && fin(tn) && fin(gn) && gn > 0) { E = Math.floor(tn / gn); if (!fin(rem)) rem = tn - gn * E; }
      let i = tq ? 1 : 0;  // unknowns in order: total, groups, each
      const gA = gq ? pick(st, i++, G, nq) : st.groups, eA = eq ? pick(st, i++, E, nq) : st.each;
      if (!fin(G)) G = num(gA); if (!fin(E)) E = num(eA);
      G = clamp(Math.round(G) || 3, 1, 20); E = clamp(Math.round(E) || 0, 0, 40);
      if (!fin(rem)) rem = fin(tn) ? Math.max(0, tn - G * E) : 0;
      rem = clamp(Math.round(rem), 0, 40);
      const tA = tq ? pick(st, 0, G * E + rem, nq) : (st.total != null ? st.total : G * E + rem);
      m = { G, E, rem, tq, gq, eq, gA, eA, tA, fillMode: gq };
      dealt = (gq || eq) ? 0 : G * E;
    };
    function draw(reset) {
      if (reset) { st.rev = {}; setup(); }
      const { G, E, rem } = m, full = G * E, done = dealt >= full;
      const pr = clamp(38 + E * 4, 52, 96), per = Math.max(1, Math.min(G, Math.floor(840 / (2 * pr + 24)))), W = 900;
      const plates = m.fillMode && !shown(st, 'g') && !st.all ? Math.ceil(dealt / Math.max(1, E)) : G;
      const rows = Math.max(1, Math.ceil(plates / per)), pool = Math.max(0, full + rem - dealt - (done ? rem : 0));
      let g = '', y0 = 20;
      if (pool) {
        g += T(30, y0 + 18, 'To share: ' + pool, 24, '#555', 'start', 400);
        const k = Math.min(pool, 40);
        for (let i = 0; i < k; i++) g += `<circle cx="${240 + i * 16}" cy="${y0 + 18}" r="7" fill="#e63946" stroke="${INK}" stroke-width="1.5"/>`;
        y0 += 50;
      }
      const cnt = i => m.fillMode ? clamp(dealt - i * E, 0, E) : Math.floor(dealt / G) + (i < dealt % G ? 1 : 0);
      const gw = Math.ceil(Math.sqrt(Math.max(1, E))), dr = Math.min(13, pr / (gw + 0.6) / 1.15), dsp = dr * 2.3;
      for (let i = 0; i < plates; i++) {
        const row = Math.floor(i / per), colN = Math.min(per, plates - row * per), col = i % per;
        const cx = W / 2 + (col - (colN - 1) / 2) * (2 * pr + 24), cy = y0 + pr + row * (2 * pr + 24);
        g += `<circle cx="${cx}" cy="${cy}" r="${pr}" fill="#f5f0e6" stroke="${INK}" stroke-width="3"/>`;
        const n = cnt(i), gr = Math.ceil(Math.sqrt(Math.max(1, n))), gh = Math.ceil(n / gr);
        for (let k = 0; k < n; k++) {
          const a = k % gr, bb = Math.floor(k / gr);
          g += `<circle cx="${cx + (a - (gr - 1) / 2) * dsp}" cy="${cy + (bb - (gh - 1) / 2) * dsp}" r="${dr}" fill="#e63946" stroke="${INK}" stroke-width="1.5"/>`;
        }
      }
      let y = y0 + rows * (2 * pr + 24) + 10;
      if (done && rem) {
        g += `<rect x="${W / 2 - 150}" y="${y}" width="300" height="70" rx="10" fill="#fff" stroke="#888" stroke-width="2" stroke-dasharray="8 5"/>` + T(W / 2 - 140, y + 35, 'left over', 22, '#555', 'start', 400);
        for (let k = 0; k < rem; k++) g += `<circle cx="${W / 2 - 20 + (k % 8) * 20}" cy="${y + 22 + Math.floor(k / 8) * 22}" r="8" fill="#e63946" stroke="${INK}" stroke-width="1.5"/>`;
        y += 90;
      }
      const item = st.item ? ' ' + st.item : '';
      const parts = [{ key: 'g', value: m.gA, unknown: m.gq }, (G === 1 ? 'group of' : 'groups of'), { key: 'e', value: m.eA, unknown: m.eq }];
      if (item) parts.push(item.trim());
      parts.push('=', { key: 't', value: m.tA, unknown: m.tq });
      if (rem && done) parts.push('(' + rem + ' left over)');
      g += line(st, W / 2, y + 25, parts, 28);
      f.view.innerHTML = svgOpen(W, y + 60) + g + '</svg>';
    }
    tapQ(f.view, st, () => draw());
    showAll(f.btns, st, () => { if (st.all) dealt = m.G * m.E; draw(); });
    btn(f.btns, 'Empty plates', () => { dealt = 0; draw(); });
    btn(f.btns, 'Give 1', () => { dealt = Math.min(m.G * m.E, dealt + 1); draw(); });
    btn(f.btns, 'Fill next', () => { dealt = Math.min(m.G * m.E, m.fillMode ? (Math.floor(dealt / Math.max(1, m.E)) + 1) * m.E : dealt + m.G); draw(); });
    btn(f.btns, 'Fill all', () => { dealt = m.G * m.E; draw(); });
    fields(f.row, [fld(st, 'groups', 'Groups'), fld(st, 'each', 'In each'), fld(st, 'total', 'Total'), fld(st, 'item', 'Item', 'text')], draw);
    setup(); draw(); if (fresh) f.set.open = true;
  }

  /* ========== 6. Clock ========== */
  function parseTime(s) {
    const m = String(s == null ? '' : s).match(/(\d{1,2})(?::(\d{2}))?\s*([ap])?\.?\s*m?/i);
    if (!m) return null;
    let h = +m[1] % 24, mi = +(m[2] || 0) % 60, ap = m[3] ? m[3].toLowerCase() : '';
    if (ap) h = (h % 12) + (ap === 'p' ? 12 : 0);
    return { t: h * 60 + mi, ap: !!ap };
  }
  const clockTxt = (t, ap) => { t = ((t % 1440) + 1440) % 1440; const h = Math.floor(t / 60), m = t % 60; return ((h + 11) % 12 + 1) + ':' + String(m).padStart(2, '0') + (ap ? (h < 12 ? ' a.m.' : ' p.m.') : ''); };
  const minsTxt = n => n + ' minutes' + (n >= 60 ? ' = ' + Math.floor(n / 60) + (n >= 120 ? ' hours' : ' hour') + (n % 60 ? ' ' + (n % 60) + ' minutes' : '') : '');
  function clock(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ time: '8:10' }, cfg, { rev: {} });
    let ts = [], ap = false, act = 0, drag = null;
    const setup = () => {
      const a = parseTime(st.time) || { t: 490, ap: false }, z = st.to ? parseTime(st.to) : null;
      ap = a.ap || !!(z && z.ap);
      ts = [a.t]; if (z) ts.push(z.t);
    };
    const two = () => ts.length > 1;
    function face(i, cx, cy, r) {
      let g = `<g data-clock="${i}"><circle cx="${cx}" cy="${cy}" r="${r}" fill="#fff" stroke="${INK}" stroke-width="6"/>`;
      for (let k = 0; k < 60; k++) {
        const a = k * Math.PI / 30, l = k % 5 ? r * 0.05 : r * 0.1, w = k % 5 ? 2 : 4;
        g += `<line x1="${cx + Math.sin(a) * (r - 6)}" y1="${cy - Math.cos(a) * (r - 6)}" x2="${cx + Math.sin(a) * (r - 6 - l)}" y2="${cy - Math.cos(a) * (r - 6 - l)}" stroke="${INK}" stroke-width="${w}"/>`;
      }
      for (let k = 1; k <= 12; k++) { const a = k * Math.PI / 6; g += T(cx + Math.sin(a) * r * 0.74, cy - Math.cos(a) * r * 0.74, String(k), r * 0.2); }
      const t = ts[i], hA = ((t / 60) % 12) * 30, mA = (t % 60) * 6;
      if (st.hands !== false || shown(st, 'hands')) {
        g += `<line x1="${cx}" y1="${cy}" x2="${cx}" y2="${cy - r * 0.48}" stroke="#2f6fbd" stroke-width="${r * 0.07}" stroke-linecap="round" transform="rotate(${hA} ${cx} ${cy})"/>`;
        g += `<line x1="${cx}" y1="${cy}" x2="${cx}" y2="${cy - r * 0.8}" stroke="#e63946" stroke-width="${r * 0.045}" stroke-linecap="round" transform="rotate(${mA} ${cx} ${cy})"/>`;
      }
      return g + `<circle cx="${cx}" cy="${cy}" r="${r * 0.05}" fill="${INK}"/></g>`;
    }
    let geo = [];
    function draw(reset) {
      if (reset) { st.rev = {}; setup(); }
      const W = 900, r = two() ? 140 : 175;
      geo = two() ? [[225, 170, r], [675, 170, r]] : [[450, 200, r]];
      let g = geo.map((c, i) => face(i, c[0], c[1], c[2])).join('');
      let y = geo[0][1] + r + 40;
      if (two()) g += T(450, 170, '→', 60, '#555');
      if (st.digital !== false) geo.forEach((c, i) => {
        const v = clockTxt(ts[i], ap);
        g += st.digital === true ? `<rect x="${c[0] - 95}" y="${y - 27}" width="190" height="54" rx="8" fill="#1d2a3a"/>` + T(c[0], y, v, 34, '#7CFC9A') : qbox(st, 'd' + i, c[0], y, v, true, 34);
      });
      if (st.hands === false) {
        const hx = two() ? 450 : 90;
        g += `<g class="tk-q" data-q="hands"><rect x="${hx - 75}" y="8" width="150" height="40" rx="8" fill="#fff" stroke="${ORANGE}" stroke-width="3"/>${T(hx, 28, shown(st, 'hands') ? 'Hide hands' : 'Show hands', 20, ORANGE)}</g>`;
      }
      if (st.digital !== false) y += 55;
      if (two()) {
        // time line: start, each o'clock between, end
        let a = ts[0], z = ts[1];
        while (z <= a) z += ap ? 1440 : 720;
        const pts = [a]; for (let h = Math.floor(a / 60) + 1; h * 60 < z; h++) pts.push(h * 60); pts.push(z);
        const X0 = 80, X1 = 820, px = t => X0 + (t - a) / (z - a) * (X1 - X0), ly = y + 80;
        g += `<line x1="${X0}" y1="${ly}" x2="${X1}" y2="${ly}" stroke="${INK}" stroke-width="4"/>`;
        pts.forEach((t, k) => {
          g += `<line x1="${px(t)}" y1="${ly - 12}" x2="${px(t)}" y2="${ly + 12}" stroke="${INK}" stroke-width="3"/>` + T(px(t), ly + 32, clockTxt(t, false), pts.length > 7 ? 16 : 22, INK, 'middle', 400);
          if (k) {
            const x1 = px(pts[k - 1]), x2 = px(t), mid = (x1 + x2) / 2;
            g += `<path d="M${x1} ${ly - 4} Q${mid} ${ly - 60} ${x2} ${ly - 4}" fill="none" stroke="#2f6fbd" stroke-width="3"/>`;
            if (pts.length <= 8) g += qbox(st, 's' + k, mid, ly - 52, (t - pts[k - 1]) + ' min', true, 18);
          }
        });
        g += line(st, 450, ly + 85, ['Time between:', { key: 'el', value: minsTxt(z - a), unknown: true }], 28);
        y = ly + 115;
      }
      f.view.innerHTML = svgOpen(W, y + 10) + g + '</svg>';
    }
    const v = f.view;
    v.addEventListener('pointerdown', e => {
      const svg = v.querySelector('svg'); if (!svg) return;
      const [x, y] = svgXY(svg, e), i = geo.findIndex(c => Math.hypot(x - c[0], y - c[1]) < c[2]);
      if (i < 0 || (st.hands === false && !shown(st, 'hands'))) return;
      act = i; drag = { i }; v.setPointerCapture && v.setPointerCapture(e.pointerId); e.preventDefault();
    });
    v.addEventListener('pointermove', e => {
      if (!drag) return;
      const svg = v.querySelector('svg'), c = geo[drag.i], [x, y] = svgXY(svg, e);
      let m = Math.round((Math.atan2(x - c[0], c[1] - y) * 180 / Math.PI + 360) % 360 / 6) % 60;
      const t = ts[drag.i], old = t % 60; let h = Math.floor(t / 60);
      if (old > 45 && m < 15) h++; else if (old < 15 && m > 45) h--;
      const nt = ((h * 60 + m) % 1440 + 1440) % 1440;
      if (nt !== t) { ts[drag.i] = nt; draw(); }
    });
    const up = () => { drag = null; };
    v.addEventListener('pointerup', up); v.addEventListener('pointercancel', up);
    tapQ(v, st, () => draw());
    const step = n => { ts[act] = ((ts[act] + n) % 1440 + 1440) % 1440; draw(); };
    btn(f.btns, '− 5 min', () => step(-5)); btn(f.btns, '+ 5 min', () => step(5));
    btn(f.btns, '− 1 hour', () => step(-60)); btn(f.btns, '+ 1 hour', () => step(60));
    showAll(f.btns, st, () => draw());
    fields(f.row, [fld(st, 'time', 'Time', 'text'), fld(st, 'to', 'End time', 'text'),
      { l: 'Digital', t: 'sel', o: [['tap', 'Tap to show'], ['true', 'Always'], ['false', 'Off']], get: () => String(st.digital === undefined ? 'tap' : st.digital), set: x => { st.digital = x === 'tap' ? undefined : x === 'true'; } },
      { l: 'Hands', t: 'chk', get: () => st.hands !== false, set: x => { st.hands = x; } }], draw);
    setup(); draw(); if (fresh) f.set.open = true;
  }

  /* ========== 7. Money: Qatari riyals and dirhams, plain circles and notes (no real designs) ========== */
  // coins are circles with the amount written in (1, 5, 10, 25, 50 dh); notes are plain rectangles (QR 1, 5, 10, 50, 100,
  // 200, 500); 100 dh = QR 1. Amounts are written for the grade: up to Grade 2 in dirhams ("120 dirhams", coins read "25 dh");
  // Grade 3 in riyals and dirhams with no decimal point ("QR 1 and 25 dh"); from Grade 4 in riyals ("QR 1.25", "QR 0.75"),
  // coins read the riyal decimal ("0.25"). Decimals start where the CCSS starts them (4.NF.C, 4.MD.A.2; Tim, 27 Nov).
  // One neutral color for every coin and note: generic, never the real Qatari colors or designs.
  const COIN_SIZE = { 1: 60, 5: 68, 10: 76, 25: 86, 50: 96 };
  const COIN_FILL = '#e9e9e9', NOTE_FILL = '#f2f2f2';
  const DH_COINS = [1, 5, 10, 25, 50], QR_NOTES = [1, 5, 10, 50, 100, 200, 500];
  const OLD_COIN = { p: 1, n: 5, d: 10, q: 25, h: 50 };  // old letter codes still work (as dirham coins)
  const gradeNum = g => { const m = String(g == null ? '' : g).match(/(\d)/); return m ? +m[1] : 0; };   // PK4, K -> 0
  // one item from 25, "25 dh", "25 dirhams", "q", or a note "QR 5" (old "$5" / "25¢" are read as QR 5 / 25 dh)
  function coinOf(c) {
    if (typeof c === 'number' && c > 0 && c < 1) c = Math.round(c * 100);   // a riyal decimal coin: 0.25 -> 25 dh
    if (typeof c === 'number') return c > 0 ? (c >= 100 && c % 100 === 0 ? { v: c, note: true } : { v: Math.round(c) }) : null;
    const s = String(c).trim().toLowerCase();
    if (OLD_COIN[s]) return { v: OLD_COIN[s] };
    if (/\$|qr|riyal/.test(s)) { const n = num(s.replace(/qr|riyals?/g, '')); return n > 0 ? { v: Math.round(n * 100), note: Number.isInteger(n) } : null; }
    const n = num(s.replace(/dirhams?|dh|¢|c$/g, '')); return n > 0 ? coinOf(/dh|dirham|¢/.test(s) ? Math.round(n) : n) : null;
  }
  function coins(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({}, cfg, { rev: {} });
    const G = () => gradeNum(st.grade != null ? st.grade : (window.LESSON || {}).grade);
    // no coins or notes given (the Tools menu, or a problem that only names the money): a starter purse for the grade
    if (cfg.coins == null && cfg.bills == null && cfg.notes == null && cfg.price == null) st.coins = G() >= 3 ? [50, 25, 10, 5, 1] : [10, 10, 5, 1, 1];
    if (st.notes != null && st.bills == null) st.bills = st.notes;
    let items = [];
    const mat = document.createElement('div'); mat.className = 'tk-mat'; f.view.appendChild(mat);
    const qr = r => 'QR ' + r.toLocaleString('en-US');
    const coinTxt = v => G() >= 4 ? (v / 100).toFixed(2) : v + ' dh';     // the text on a coin for the grade
    // an amount in dirhams, written for the grade
    const money = dh => {
      dh = Math.round(dh);
      const r = Math.floor(dh / 100), d = dh % 100;
      if (G() >= 4) return 'QR ' + r.toLocaleString('en-US') + (d ? '.' + String(d).padStart(2, '0') : '');
      if (G() === 3) return r && d ? 'QR ' + r.toLocaleString('en-US') + ' and ' + d + ' dh' : r ? 'QR ' + r.toLocaleString('en-US') : d + ' dh';
      if (items.length && items.every(it => it.note) && !d) return qr(r);   // only notes: riyals (QR 30), not 3,000 dirhams
      return dh.toLocaleString('en-US') + (dh === 1 ? ' dirham' : ' dirhams');
    };
    const setup = () => {
      let cs = st.coins;
      if (typeof cs === 'string') cs = /\d/.test(cs) ? cs.split(/[\s,]+/) : cs.replace(/[\s,]/g, '').split('');
      if (!Array.isArray(cs)) cs = cs != null ? [cs] : [];
      items = [];
      (Array.isArray(st.bills) ? st.bills : st.bills != null ? String(st.bills).split(/[\s,]+/) : []).forEach(v => {
        const n = Math.round(num(String(v).replace(/qr|\$/ig, ''))); if (n > 0) items.push({ v: n * 100, note: true }); });
      cs.forEach(c => { const it = coinOf(c); if (it) items.push(it); });
      let x = 16, y = 16, rowH = 0;
      items.forEach(it => {
        const w = it.note ? 176 : (COIN_SIZE[it.v] || 80), h = it.note ? 80 : w;
        if (x + w > 880) { x = 16; y += rowH + 14; rowH = 0; }
        it.x = x; it.y = y; x += w + 14; rowH = Math.max(rowH, h);
      });
      if (st.total === true) st.rev.tot = true;
    };
    const total = () => sum(items.map(it => it.v));
    // the price in dirhams: "45 dh", "45 dirhams", "QR 4.50"; a plain number is dirhams unless only notes are shown
    function priceDh() {
      const p = st.price; if (p == null || p === '') return null;
      const t = String(p).toLowerCase(), n = num(t.replace(/qr|riyals?|dirhams?|dh|¢|\$/g, '')); if (!fin(n)) return null;
      if (/dh|dirham|¢/.test(t)) return Math.round(n);
      if (/qr|riyal|\$/.test(t)) return Math.round(n * 100);
      return items.length && items.every(it => it.note) ? Math.round(n * 100) : Math.round(n);
    }
    function draw(reset) {
      if (reset) { st.rev = {}; setup(); }
      mat.innerHTML = '';
      items.forEach((it, i) => {
        const d = document.createElement('div');
        if (it.note) { d.className = 'tk-bill'; d.style.background = NOTE_FILL; d.innerHTML = `<b>${esc(qr(it.v / 100))}</b>`; }
        else { const s = COIN_SIZE[it.v] || 80; d.className = 'tk-coin'; d.style.cssText = `width:${s}px;height:${s}px;background:${COIN_FILL}`; d.innerHTML = G() >= 4 ? `<b>${coinTxt(it.v)}</b>` : `<b>${it.v}</b><small>dh</small>`; }
        d.style.left = it.x + 'px'; d.style.top = it.y + 'px'; d.title = 'Drag to move. Double-click to take away.';
        let s = null;
        d.addEventListener('pointerdown', e => {
          const r = mat.getBoundingClientRect(); s = { x: e.clientX, y: e.clientY, ox: it.x, oy: it.y, k: (mat.offsetWidth / (r.width || mat.offsetWidth || 1)) || 1 };
          d.setPointerCapture && d.setPointerCapture(e.pointerId); d.style.zIndex = 5; e.preventDefault(); e.stopPropagation();
        });
        d.addEventListener('pointermove', e => { if (!s) return; it.x = s.ox + (e.clientX - s.x) * s.k; it.y = s.oy + (e.clientY - s.y) * s.k; d.style.left = it.x + 'px'; d.style.top = it.y + 'px'; });
        d.addEventListener('pointerup', () => { s = null; d.style.zIndex = ''; });
        d.addEventListener('dblclick', () => { items.splice(i, 1); draw(); });
        mat.appendChild(d);
      });
      const c = total(), pc = priceDh();
      let o = (pc != null ? '<span>Price: <b>' + esc(money(pc)) + '</b></span>' : '') + '<span>Total: ' + hq(st, 'tot', money(c)) + '</span>';
      if (pc != null && c > pc) o += '<span>Change: ' + hq(st, 'chg', money(c - pc)) + '</span>';
      if (pc != null && c < pc) o += '<span>Still to pay: ' + hq(st, 'need', money(pc - c)) + '</span>';
      f.out.innerHTML = o;
    }
    tapHQ(f.out, st, () => draw());
    const add = it => { const n = items.length; it.x = 20 + (n * 37) % 700; it.y = 230 + (n * 23) % 120; items.push(it); draw(); };
    function bank() {
      f.btns.innerHTML = '';
      DH_COINS.forEach(v => btn(f.btns, '+ ' + coinTxt(v), () => add({ v })));
      (G() >= 3 ? QR_NOTES : QR_NOTES.slice(0, 4)).forEach(v => btn(f.btns, '+ ' + qr(v), () => add({ v: v * 100, note: true })));
      btn(f.btns, 'Clear', () => { items = []; draw(); });
    }
    fields(f.row, [fld(st, 'coins', 'Coins in dh (50, 25, 10, 5, 1)', 'list'), fld(st, 'bills', 'Notes in QR (1, 5, 10)', 'list'), fld(st, 'price', 'Price (45 dh or QR 4.50)', 'text')], r => { bank(); draw(r); });
    bank(); setup(); draw(); if (fresh) f.set.open = true;
  }

  /* ========== 8. Rekenrek (bead string) ========== */
  function rekenrek(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ beads: 20, show: 0 }, cfg, { rev: {} });
    let rows = [], nr = 2;
    const setup = () => {
      nr = num(st.beads) >= 100 ? 10 : 2;
      const n = clamp(Math.round(num(st.show)) || 0, 0, nr * 10);
      rows = Array.from({ length: nr }, (x, i) => clamp(n - i * 10, 0, 10));
    };
    function draw(reset) {
      if (reset) { st.rev = {}; setup(); }
      const W = 900, r = nr > 2 ? 17 : 28, D = 2 * r + 2, rh = nr > 2 ? 44 : 80, X0 = 50, X1 = 850;
      let g = R(X0 - 20, 10, X1 - X0 + 40, nr * rh + 20, '#f3e3c8', 'rx="12"');
      rows.forEach((c, i) => {
        const y = 20 + i * rh + rh / 2;
        g += `<line x1="${X0 - 20}" y1="${y}" x2="${X1 + 20}" y2="${y}" stroke="#555" stroke-width="4"/>`;
        for (let j = 0; j < 10; j++) {
          const x = j < c ? X0 + r + j * D + (j >= 5 ? 8 : 0) : X1 - r - (9 - j) * D - (j < 5 ? 8 : 0);
          g += `<circle class="tk-bead" data-r="${i}" data-j="${j}" cx="0" cy="0" r="${r}" style="transform:translate(${x}px,${y}px)" fill="${j < 5 ? '#d93a3a' : '#f7f7f7'}" stroke="${INK}" stroke-width="2"/>`;
        }
      });
      const svg = f.view.querySelector('svg');
      if (svg && svg.getAttribute('data-n') === String(nr)) {
        // move the beads that are already there so they slide
        rows.forEach((c, i) => { for (let j = 0; j < 10; j++) { const el = svg.querySelector(`[data-r="${i}"][data-j="${j}"]`), y = 20 + i * rh + rh / 2; if (el) el.style.transform = `translate(${j < c ? X0 + r + j * D + (j >= 5 ? 8 : 0) : X1 - r - (9 - j) * D - (j < 5 ? 8 : 0)}px,${y}px)`; } });
      } else f.view.innerHTML = svgOpen(W, nr * rh + 40).replace('<svg ', `<svg data-n="${nr}" `) + g + '</svg>';
      f.out.innerHTML = 'Beads on the left: ' + hq(st, 'n', String(sum(rows)));
    }
    f.view.addEventListener('click', e => {
      const el = e.target.closest && e.target.closest('[data-j]'); if (!el) return;
      const i = +el.getAttribute('data-r'), j = +el.getAttribute('data-j');
      rows[i] = j >= rows[i] ? j + 1 : j; draw();
    });
    tapHQ(f.out, st, () => draw());
    btn(f.btns, 'All to the right', () => { rows = rows.map(() => 0); draw(); });
    btn(f.btns, 'Start again', () => { setup(); draw(); });
    fields(f.row, [{ l: 'Beads', t: 'sel', o: [['20', '20'], ['100', '100']], get: () => String(num(st.beads) >= 100 ? 100 : 20), set: x => { st.beads = +x; } }, fld(st, 'show', 'On the left')], r => { f.view.innerHTML = ''; draw(r); });
    setup(); draw(); if (fresh) f.set.open = true;
  }

  /* ========== 9. Number track ========== */
  function numbertrack(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ from: 1, to: 10 }, cfg, { rev: {} });
    let a = 1, z = 10, dir = 1, lo = 1, hi = 10, mk = null, drag = null, geo = [], curS = 80;
    const setup = () => {
      a = Math.round(num(st.from)); z = Math.round(num(st.to));
      if (!fin(a)) a = 1; if (!fin(z)) z = a + 9;
      dir = z < a ? -1 : 1; z = a + dir * Math.min(Math.abs(z - a), 119);  // from > to counts back: squares run in that order
      lo = Math.min(a, z); hi = Math.max(a, z);
      const m0 = st.marker != null ? st.marker : Array.isArray(st.marks) ? st.marks[0] : st.marks;   // marks [6]: the marker on 6
      mk = m0 != null && fin(num(m0)) ? clamp(Math.round(num(m0)), lo, hi) : null;
    };
    function draw(reset) {
      if (reset) { st.rev = {}; setup(); }
      const n = Math.abs(z - a) + 1, per = n <= 12 ? n : 10, S = curS = Math.min(80, 840 / per), rows = Math.ceil(n / per), W = 900, ox = (W - per * S) / 2, rh = S + 50;
      const hide = (Array.isArray(st.hide) ? st.hide : []).map(num);
      let g = ''; geo = [];
      for (let k = 0; k < n; k++) {
        const v = a + dir * k, x = ox + (k % per) * S, y = 64 + Math.floor(k / per) * rh, hid = hide.includes(v);
        geo.push([v, x + S / 2, y + S / 2]);
        const on = !hid || shown(st, 'h' + v);
        g += `<g class="tk-sq" data-v="${v}"${hid ? ` data-q="h${v}"` : ''}>${R(x, y, S, S, hid ? '#fff8e6' : (v % 10 === 0 ? '#e6f4ea' : '#fff'), hid && !on ? 'stroke-dasharray="8 5"' : '')}` +
          (on ? T(x + S / 2, y + S / 2, String(v), fitSize(String(v), S, 34), hid ? GREEN : INK) : '') + '</g>';
      }
      if (mk != null || drag) {
        const p = drag ? [null, drag.x, drag.y] : geo[(mk - a) * dir] || geo[0];
        g += `<g class="tk-marker"><path d="M${p[1]} ${p[2] - S / 2 - 4} l-16 -26 h32 z" fill="#2f6fbd" stroke="${INK}" stroke-width="2"/><circle cx="${p[1]}" cy="${p[2] - S / 2 - 38}" r="14" fill="#2f6fbd" stroke="${INK}" stroke-width="2"/></g>`;
      }
      f.view.innerHTML = svgOpen(W, 64 + rows * rh) + g + '</svg>';
    }
    const v = f.view;
    v.addEventListener('pointerdown', e => {
      if (!(e.target.closest && e.target.closest('.tk-marker'))) return;
      const [x, y] = svgXY(v.querySelector('svg'), e); drag = { x, y: y + curS / 2 + 38, moved: false };
      v.setPointerCapture && v.setPointerCapture(e.pointerId); e.preventDefault();
    });
    v.addEventListener('pointermove', e => { if (!drag) return; const [x, y] = svgXY(v.querySelector('svg'), e); drag.x = x; drag.y = y + curS / 2 + 38; drag.moved = true; draw(); });
    v.addEventListener('pointerup', () => {
      if (!drag) return;
      let best = null, bd = 1e9; geo.forEach(p => { const d = Math.hypot(p[1] - drag.x, p[2] - drag.y); if (d < bd) { bd = d; best = p[0]; } });
      if (drag.moved && best != null) mk = best; drag = null; v.dragEnd = Date.now(); draw();
    });
    v.addEventListener('click', e => {
      if (Date.now() - (v.dragEnd || 0) < 350) return;
      const sq = e.target.closest && e.target.closest('[data-v]'); if (!sq) return;
      const q = sq.getAttribute('data-q');
      if (q) st.rev[q] = !st.rev[q]; else mk = +sq.getAttribute('data-v');
      draw();
    });
    btn(f.btns, '◀ 1 less', () => { mk = mk == null ? a : Math.max(lo, mk - 1); draw(); });
    btn(f.btns, '1 more ▶', () => { mk = mk == null ? a : Math.min(hi, mk + 1); draw(); });
    btn(f.btns, 'Show all', () => { st.all = !st.all; if (!st.all) st.rev = {}; draw(); });
    fields(f.row, [fld(st, 'from', 'From'), fld(st, 'to', 'To'), fld(st, 'hide', 'Hide', 'list'), fld(st, 'marker', 'Marker on')], draw);
    setup(); draw(); if (fresh) f.set.open = true;
  }

  /* ========== 10. Hundreds, tens and ones bundles (sticks) ==========
     A hundred is a big bundle of 10 ten-bundles (blue band). Tap a hundred to break it into 10 tens,
     tap a ten to break it into 10 ones. The Hundreds column shows when cfg.hundreds is set (even 0),
     when there are hundreds, or after "Make a hundred". */
  function bundles(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ tens: 2, ones: 4 }, cfg, { rev: {} });
    let h = 0, t = 0, o = 0, showH = cfg && cfg.hundreds != null;
    const setup = () => { h = clamp(Math.round(num(st.hundreds)) || 0, 0, 9); t = clamp(Math.round(num(st.tens)) || 0, 0, 30); o = clamp(Math.round(num(st.ones)) || 0, 0, 40); if (h) showH = true; };
    const stick = (x, y, w = 9) => `<rect x="${x}" y="${y}" width="${w}" height="120" rx="3" fill="#e9b96e" stroke="#8a5a1a" stroke-width="1.5"/>`;
    // one ten: 10 sticks with a red band
    const ten = (x, y) => { let s = ''; for (let j = 0; j < 10; j++) s += stick(x + j * 11, y); return s + `<rect x="${x - 4}" y="${y + 52}" width="${10 * 11 + 6}" height="14" rx="4" fill="#c0392b"/>`; };
    // one hundred: 10 thin ten-bundles side by side (each with its red band) tied by a blue band
    const hundred = (x, y) => {
      let s = '';
      for (let k = 0; k < 10; k++) { const bx = x + k * 21; for (let j = 0; j < 4; j++) s += stick(bx + j * 4.5, y, 4); s += `<rect x="${bx - 1}" y="${y + 30}" width="20" height="8" rx="2" fill="#c0392b"/>`; }
      return s + `<rect x="${x - 6}" y="${y + 52}" width="${10 * 21 + 10}" height="18" rx="5" fill="#1f5fbf"/>`;
    };
    function draw(reset) {
      if (reset) { st.rev = {}; showH = cfg && cfg.hundreds != null; setup(); }
      const HW = showH ? 380 : 0, HX = 20, TX = HX + HW + (showH ? 20 : 0), TW = 580, OX = TX + TW + 30, OW = 260, W = OX + OW + 10;
      const hper = 2, per = 4, oper = 10;
      const rows = Math.max(showH ? 3 : 1, Math.ceil(t / per), Math.ceil(o / oper));
      const H = 50 + rows * 150;
      let g = '';
      g += `<rect x="${TX}" y="10" width="${TW}" height="${H}" rx="10" fill="#eef5ff" stroke="#9bb" stroke-width="2"/>` +
        `<rect x="${OX}" y="10" width="${OW}" height="${H}" rx="10" fill="#fff6e6" stroke="#cba" stroke-width="2"/>` +
        T(TX + TW / 2, 34, 'Tens', 28) + T(OX + OW / 2, 34, 'Ones', 28);
      if (showH) {   // the hundreds bucket: each bundle of 100 drops in; the label on the bucket shows the value (200)
        const cx0 = HX + HW / 2, bw = HW - 50, bx = cx0 - bw / 2, by = 150, bh = Math.max(300, H - 170), inset = 34;
        const val = (h * 100).toLocaleString('en-US');
        g += T(cx0, 34, 'Hundreds', 28) +
          `<defs><linearGradient id="tkPail" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#9fb8e6"/><stop offset=".35" stop-color="#e8f0ff"/><stop offset=".6" stop-color="#c3d5f5"/><stop offset="1" stop-color="#7f9fd8"/></linearGradient>` +
          `<linearGradient id="tkPailIn" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#5d7fb8"/><stop offset="1" stop-color="#8fb0e6"/></linearGradient></defs>` +
          // handle
          `<path d="M${bx + 8} ${by + 4} C ${bx + 8} ${by - 70}, ${bx + bw - 8} ${by - 70}, ${bx + bw - 8} ${by + 4}" fill="none" stroke="#56657a" stroke-width="6" stroke-linecap="round"/>` +
          `<circle cx="${bx + 8}" cy="${by + 6}" r="7" fill="#56657a"/><circle cx="${bx + bw - 8}" cy="${by + 6}" r="7" fill="#56657a"/>` +
          // body (tapered) with ribs
          `<path d="M${bx} ${by} L${bx + bw} ${by} L${bx + bw - inset} ${by + bh} Q ${cx0} ${by + bh + 16} ${bx + inset} ${by + bh} Z" fill="url(#tkPail)" stroke="#1f4f9f" stroke-width="4" stroke-linejoin="round"/>` +
          `<path d="M${bx + inset * 0.12} ${by + 26} L${bx + bw - inset * 0.12} ${by + 26}" stroke="#1f4f9f" stroke-opacity=".35" stroke-width="3"/>` +
          `<path d="M${bx + inset * 0.9} ${by + bh - 18} L${bx + bw - inset * 0.9} ${by + bh - 18}" stroke="#1f4f9f" stroke-opacity=".35" stroke-width="3"/>` +
          // opening (inside dark) + rim
          `<ellipse cx="${cx0}" cy="${by}" rx="${bw / 2}" ry="16" fill="url(#tkPailIn)"/>`;
        // bundles stand up in the bucket, sticking out above the rim (back row first)
        for (let k = 0; k < h; k++) {
          const col = k % 2, row = Math.floor(k / 2), sc = 0.55;
          const x = bx + 34 + col * (bw - 68 - 220 * sc) + (row % 2) * 10, y = by - 32 - row * 13;
          g += `<g class="tk-bundle" data-h="${k}" transform="translate(${x} ${y}) scale(${sc})">${hundred(0, 0)}</g>`;
        }
        g += `<path d="M${bx} ${by} A ${bw / 2} 16 0 0 0 ${bx + bw} ${by}" fill="none" stroke="#1f4f9f" stroke-width="5"/>` +
          `<path d="M${bx} ${by} L${bx + inset * 0.2} ${by + 60}" stroke="#1f4f9f" stroke-width="0"/>` +
          // front of the bucket covers the lower part of the bundles
          `<path d="M${bx + 1} ${by + 2} A ${bw / 2} 16 0 0 0 ${bx + bw - 1} ${by + 2} L${bx + bw - 3} ${by + 40} L${bx + 3} ${by + 40} Z" fill="url(#tkPail)"/>` +
          `<path d="M${bx} ${by} A ${bw / 2} 16 0 0 0 ${bx + bw} ${by}" fill="none" stroke="#1f4f9f" stroke-width="5"/>`;
        // the label plate on the bucket: the value, big
        const lw = Math.min(bw - 2 * inset - 10, 60 + val.length * 34), ly = by + bh * 0.45;
        g += `<rect x="${cx0 - lw / 2}" y="${ly - 50}" width="${lw}" height="92" rx="14" fill="#fff" stroke="#1f4f9f" stroke-width="4"/>` +
          T(cx0, ly - 4, val, 64, '#1f4f9f') +
          T(cx0, ly + 92, `${h} hundred${h === 1 ? '' : 's'}`, 26, '#1f3550');
      }
      for (let k = 0; k < t; k++) g += `<g class="tk-bundle" data-b="${k}">${ten(TX + 22 + (k % per) * 140, 70 + Math.floor(k / per) * 150)}</g>`;
      for (let k = 0; k < o; k++) g += stick(OX + 20 + (k % oper) * 22, 70 + Math.floor(k / oper) * 150);
      f.view.innerHTML = svgOpen(W, 70 + rows * 150) + g + '</svg>';
      f.out.innerHTML = (showH ? 'Hundreds: ' + hq(st, 'h', String(h)) + ' ' : '') + 'Tens: ' + hq(st, 't', String(t)) + ' Ones: ' + hq(st, 'o', String(o)) +
        ' Number: ' + hq(st, 'n', (h * 100 + t * 10 + o).toLocaleString('en-US'));
    }
    f.view.addEventListener('click', e => {
      const el = e.target.closest && e.target.closest('[data-h],[data-b]'); if (!el) return;
      if (el.hasAttribute('data-h') && h > 0 && t <= 20) { h--; t += 10; draw(); }
      else if (el.hasAttribute('data-b') && t > 0 && o <= 30) { t--; o += 10; draw(); }
    });
    tapHQ(f.out, st, () => draw());
    btn(f.btns, 'Make a ten', () => { if (o >= 10 && t < 30) { o -= 10; t++; draw(); } });
    btn(f.btns, 'Break a ten', () => { if (t > 0 && o <= 30) { t--; o += 10; draw(); } });
    btn(f.btns, 'Make a hundred', () => { if (t >= 10 && h < 9) { t -= 10; h++; showH = true; draw(); } });
    btn(f.btns, 'Break a hundred', () => { if (h > 0 && t <= 20) { h--; t += 10; draw(); } });
    btn(f.btns, '+ 1 hundred', () => { if (h < 9) { h++; showH = true; draw(); } });
    btn(f.btns, '+ 1 ten', () => { if (t < 30) { t++; draw(); } });
    btn(f.btns, '+ 1 one', () => { if (o < 40) { o++; draw(); } });
    btn(f.btns, '− 1 hundred', () => { if (h > 0) { h--; draw(); } });
    btn(f.btns, '− 1 ten', () => { if (t > 0) { t--; draw(); } });
    btn(f.btns, '− 1 one', () => { if (o > 0) { o--; draw(); } });
    btn(f.btns, 'Show all', () => { st.all = !st.all; if (!st.all) st.rev = {}; draw(); });
    fields(f.row, [fld(st, 'hundreds', 'Hundreds'), fld(st, 'tens', 'Tens'), fld(st, 'ones', 'Ones')], () => { if (num(st.hundreds) > 0) showH = true; draw(); });
    setup(); draw(); if (fresh) f.set.open = true;
  }

  /* ---------- fractions drawn the school way: numerator over a bar over the denominator ---------- */
  function fracT(cx, cy, n, d, size, fill = INK, w) {
    const fw = Math.max(String(n).length, String(d).length) * size * 0.62 + 8;
    let out = '', x = cx;
    if (w) {
      const ww = String(w).length * size * 0.78, tot = ww + 6 + fw;
      out += T(cx - tot / 2 + ww / 2, cy, String(w), size * 1.3, fill);
      x = cx - tot / 2 + ww + 6 + fw / 2;
    }
    return out + T(x, cy - size * 0.6, String(n), size, fill) +
      `<line x1="${x - fw / 2}" y1="${cy}" x2="${x + fw / 2}" y2="${cy}" stroke="${fill}" stroke-width="${Math.max(2, size / 10)}"/>` + T(x, cy + size * 0.62, String(d), size, fill);
  }
  // c parts of size 1/d as a mixed number (or a whole number, or a proper fraction)
  function mixedT(cx, cy, c, d, size, fill = INK) {
    const w = Math.floor(c / d), r = c % d;
    return r ? fracT(cx, cy, r, d, size, fill, w || null) : T(cx, cy, String(w), size * 1.3, fill);
  }
  // "3/4" -> [3, 4]; "1 1/4" -> [5, 4]; {num, den} -> [num, den]; 0.5 -> [1, 2]
  function fracOf(v) {
    if (v && typeof v === 'object') { const a = fracOf(v.at != null ? v.at : null); if (a) return a; const n = num(v.num), d = num(v.den); return fin(n) && fin(d) && d ? [n, d] : null; }
    if (typeof v === 'number') { for (let d = 1; d <= 12; d++) if (Math.abs(v * d - Math.round(v * d)) < 1e-9) return [Math.round(v * d), d]; return null; }
    const s = String(v == null ? '' : v).trim();
    let m = s.match(/^(\d+)\s+(\d+)\/(\d+)$/); if (m) return [+m[1] * +m[3] + +m[2], +m[3]];
    m = s.match(/^(\d+)\/(\d+)$/); if (m) return [+m[1], +m[2]];
    m = s.match(/^\d+$/); if (m) return [+s, 1];
    return null;
  }

  /* ========== 11. Place value chart with counters (millions to thousandths) ========== */
  // [power of ten, heading, full name, counter label, colour]
  const PV = [[6, 'M', 'Millions', '1,000,000', '#16a085'], [5, 'HTh', 'Hundred thousands', '100,000', '#d35400'], [4, 'TTh', 'Ten thousands', '10,000', '#8e44ad'],
    [3, 'Th', 'Thousands', '1,000', '#2f6fbd'], [2, 'H', 'Hundreds', '100', '#3f9b3a'], [1, 'T', 'Tens', '10', '#f2b705'], [0, 'O', 'Ones', '1', '#e04a3a'],
    [-1, 't', 'Tenths', '0.1', '#e86fa6'], [-2, 'h', 'Hundredths', '0.01', '#7d5ba6'], [-3, 'th', 'Thousandths', '0.001', '#2e9fb0']];
  const pvInfo = p => PV.find(c => c[0] === p);
  const pvCol = s => {
    s = String(s).trim(); const lo = s.toLowerCase();
    const e = PV.find(c => c[1] === s) || PV.find(c => c[2].toLowerCase() === lo || c[2].toLowerCase().replace(/s$/, '') === lo);
    return e ? e[0] : null;
  };
  // "3,045.27" -> {3: 3, 2: 0, 1: 4, 0: 5, -1: 2, -2: 7}
  function pvParse(v) {
    let s = typeof v === 'number' ? (Number.isInteger(v) ? String(v) : v.toFixed(3).replace(/0+$/, '')) : String(v == null ? '' : v).replace(/[,\s$¢]/g, '');
    const m = s.match(/^(\d*)(?:\.(\d*))?$/); if (!m || s === '') return null;
    const I = (m[1] || '').replace(/^0+(?=\d)/, ''), F = (m[2] || '').slice(0, 3), out = {};
    for (let k = 0; k < I.length; k++) { const p = I.length - 1 - k; if (p <= 6) out[p] = +I[k]; }
    for (let k = 0; k < F.length; k++) out[-(k + 1)] = +F[k];
    return out;
  }
  function pvchart(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ cols: ['H', 'T', 'O'] }, cfg, { rev: {} });
    if (st.digits == null) st.digits = st.n != null ? st.n : st.value;   // n / value: other names for the number
    if (fresh && st.digits == null) st.digits = 245;
    let ps = [2, 1, 0], cnt = {};
    const setup = () => {
      const d = pvParse(st.digits) || {};
      let want = (Array.isArray(st.cols) ? st.cols : typeof st.cols === 'string' ? st.cols.split(/[\s,]+/) : []).map(pvCol).filter(p => p != null);
      if (!want.length) want = [2, 1, 0];
      if (cfg.cols == null) want.push(2, 1, 0);
      // never lose a digit: the columns run from the highest to the lowest place needed
      Object.keys(d).forEach(k => { if (d[k] || +k < 0) want.push(+k); });
      const hi = Math.max(...want), lo = Math.min(...want);
      ps = []; for (let p = hi; p >= lo; p--) ps.push(p);
      cnt = {}; ps.forEach(p => { cnt[p] = d[p] || 0; });
    };
    const valueTxt = () => {
      const tot = sum(ps.map(p => cnt[p] * Math.pow(10, p + 3)));  // in thousandths, so no rounding errors
      const dec = Math.max(0, -Math.min(...ps)), I = Math.floor(tot / 1000), F = Math.round(tot % 1000);
      return I.toLocaleString('en-US') + (dec ? '.' + String(F).padStart(3, '0').slice(0, dec) : '');
    };
    let geo = null;
    function draw(reset) {
      if (reset) { st.rev = {}; setup(); }
      const n = ps.length, hasPt = ps.includes(0) && ps.includes(-1), PT = hasPt ? 28 : 0, W = 900;
      const cw = Math.min(150, (W - 40 - PT) / n), X0 = (W - (cw * n + PT)) / 2;
      const per = cw >= 120 ? 3 : 2, r = Math.min(26, cw / (2 * per) - 3), maxN = Math.max(9, ...ps.map(p => cnt[p]));
      const rows = Math.ceil(maxN / per), bodyH = rows * (2 * r + 6) + 16, by = 84, ay = by + bodyH + 8;
      const cx = p => X0 + ps.indexOf(p) * cw + (p < 0 && hasPt ? PT : 0);
      let g = '';
      ps.forEach(p => {
        const [, sh, name, lab, col] = pvInfo(p), x = cx(p);
        const words = name.length * 15 * 0.6 > cw - 8 && name.includes(' ') ? name.split(' ') : [name], ns = Math.min(15, (cw - 8) / (Math.max(...words.map(x => x.length)) * 0.6));
        g += `<g><title>${esc(name)}</title>${R(x, 10, cw, 70, col + '33')}${T(x + cw / 2, words.length > 1 ? 30 : 36, sh, 28)}` +
          words.map((wd, k) => T(x + cw / 2, (words.length > 1 ? 55 : 64) + k * 15, wd, ns, '#444', 'middle', 400)).join('') + '</g>';
        g += `<g class="tk-pvcol" data-col="${p}">${R(x, by, cw, bodyH, '#fff')}`;
        for (let k = 0; k < cnt[p]; k++) {
          const ccx = x + cw / 2 + ((k % per) - (per - 1) / 2) * (2 * r + 6), ccy = by + 8 + r + Math.floor(k / per) * (2 * r + 6);
          g += `<g data-rm="${p}"><circle cx="${ccx}" cy="${ccy}" r="${r}" fill="${col}" stroke="${INK}" stroke-width="2"/>${T(ccx, ccy, lab, Math.min(18, (2 * r + 2) / (lab.length * 0.56)), p === 1 ? INK : '#fff')}</g>`;
        }
        g += '</g>';
        const bw = (cw - 12) / 2, sb = (act, x0, y, txt, on) => `<g class="tk-q" data-act="${act}:${p}" opacity="${on ? 1 : 0.3}"><rect x="${x0}" y="${y}" width="${bw}" height="34" rx="6" fill="#f4f4f4" stroke="#333" stroke-width="2"/>${T(x0 + bw / 2, y + 17, txt, txt.length > 2 ? 15 : 24)}</g>`;
        g += sb('add', x + 4, ay, '+', cnt[p] < 20) + sb('sub', x + 8 + bw, ay, '−', cnt[p] > 0);
        g += sb('up', x + 4, ay + 42, '◀ 10', cnt[p] >= 10 && ps.includes(p + 1) && cnt[p + 1] < 20) + sb('down', x + 8 + bw, ay + 42, '1 ▶', cnt[p] >= 1 && ps.includes(p - 1) && cnt[p - 1] <= 10);
      });
      if (hasPt) { const x = cx(-1) - PT / 2; g += `<circle cx="${x}" cy="${by + bodyH / 2}" r="9" fill="${INK}"/><circle cx="${x}" cy="45" r="7" fill="${INK}"/>`; }
      geo = { cw };
      f.view.innerHTML = svgOpen(W, ay + 86) + g + '</svg>';
      const v = valueTxt();
      f.out.innerHTML = st.show === 'hidden' ? '' : 'Number: ' + (st.show === 'number' ? `<span class="tk-num">${esc(v)}</span>` : hq(st, 'n', v));
    }
    f.view.addEventListener('click', e => {
      const t = e.target.closest ? e.target : null; if (!t) return;
      const a = t.closest('[data-act]'), rm = t.closest('[data-rm]'), col = t.closest('[data-col]');
      if (a) {
        const [act, ps0] = a.getAttribute('data-act').split(':'), p = +ps0;
        if (act === 'add' && cnt[p] < 20) cnt[p]++;
        else if (act === 'sub' && cnt[p] > 0) cnt[p]--;
        else if (act === 'up' && cnt[p] >= 10 && ps.includes(p + 1) && cnt[p + 1] < 20) { cnt[p] -= 10; cnt[p + 1]++; }
        else if (act === 'down' && cnt[p] >= 1 && ps.includes(p - 1) && cnt[p - 1] <= 10) { cnt[p]--; cnt[p - 1] += 10; }
        else return;
      } else if (rm) { const p = +rm.getAttribute('data-rm'); if (cnt[p] > 0) cnt[p]--; }
      else if (col) { const p = +col.getAttribute('data-col'); if (cnt[p] < 20) cnt[p]++; }
      else return;
      draw();
    });
    tapHQ(f.out, st, () => draw());
    btn(f.btns, 'Clear', () => { ps.forEach(p => { cnt[p] = 0; }); draw(); });
    btn(f.btns, 'Load the number again', () => draw(true));
    fields(f.row, [fld(st, 'cols', 'Columns (M, HTh, TTh, Th, H, T, O, t, h, th)', 'list'), fld(st, 'digits', 'Number', 'text'),
      { l: 'Show the number', t: 'sel', o: [['tap', 'Tap to show'], ['number', 'Always'], ['hidden', 'Off']], get: () => st.show === 'number' || st.show === 'hidden' ? st.show : 'tap', set: x => { st.show = x === 'tap' ? undefined : x; } }],
      r => { cfg = Object.assign({}, cfg, { cols: st.cols }); draw(r); });
    setup(); draw(); if (fresh) f.set.open = true;
  }

  /* ========== 12. Mixed numbers and improper fractions (squares or circles) ========== */
  const GRID = { 4: [2, 2], 6: [3, 2], 8: [4, 2], 9: [3, 3], 10: [5, 2], 12: [4, 3] };
  // any other denominator: the most square grid it divides into (20: 5 × 4, 100: 10 × 10; a prime is one row)
  const gridOf = d => { if (GRID[d]) return GRID[d]; let c = d; for (let k = Math.ceil(Math.sqrt(d)); k <= d; k++) if (d % k === 0) { c = k; break; } return [c, d / c]; };
  function mixedfrac(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ num: 11, den: 4 }, cfg, { rev: {} });
    let d = 4, on = [], nW = 1, shape = 'square';
    const setup = () => {
      d = clamp(Math.round(num(st.den)) || 4, 1, 100);
      const wn = num(st.whole), nn = num(st.num);
      let c = st.whole != null && fin(wn) && fin(nn) ? wn * d + nn : fin(nn) ? nn : NaN;
      if (!fin(c)) { const a = fracOf(Array.isArray(st.answers) ? st.answers[0] : st.answer); if (a && a[1]) c = a[0] / a[1] * d; }
      c = clamp(Math.round(c) || 0, 0, 8 * d);
      nW = clamp(Math.ceil(c / d), 1, 8); on = Array.from({ length: nW * d }, (x, i) => i < c);
      shape = st.shape === 'circle' ? 'circle' : 'square';
    };
    function draw(reset) {
      if (reset) { st.rev = {}; setup(); }
      const W = 900, S = Math.min(150, (860 - (nW - 1) * 24) / nW), x0 = (W - (nW * S + (nW - 1) * 24)) / 2, y0 = 44;
      let g = '';
      for (let k = 0; k < nW; k++) {
        const x = x0 + k * (S + 24);
        for (let j = 0; j < d; j++) {
          const i = k * d + j, fill = on[i] ? '#7fb3e6' : '#fff';
          if (shape === 'square') {
            const [gc, gr] = gridOf(d), w = S / gc, h = S / gr;
            g += `<g class="tk-part" data-i="${i}">${R(x + (j % gc) * w, y0 + Math.floor(j / gc) * h, w, h, fill)}</g>`;
          } else {
            const cx = x + S / 2, cy = y0 + S / 2, r = S / 2 - 2;
            if (d === 1) { g += `<g class="tk-part" data-i="${i}"><circle cx="${cx}" cy="${cy}" r="${r}" fill="${fill}" stroke="${INK}" stroke-width="3"/></g>`; continue; }
            const a0 = 2 * Math.PI * j / d - Math.PI / 2, a1 = 2 * Math.PI * (j + 1) / d - Math.PI / 2;
            g += `<g class="tk-part" data-i="${i}"><path d="M${cx} ${cy} L${cx + r * Math.cos(a0)} ${cy + r * Math.sin(a0)} A${r} ${r} 0 ${d === 2 ? 1 : 0} 1 ${cx + r * Math.cos(a1)} ${cy + r * Math.sin(a1)} Z" fill="${fill}" stroke="${INK}" stroke-width="3"/></g>`;
          }
        }
        // a whole with every part shaded: the blue "1 whole" ring
        if (on.slice(k * d, k * d + d).every(Boolean)) g += shape === 'square' ? wholeRing(x, y0, S, S, 10, x + S / 2) : wholeCircle(x + S / 2, y0 + S / 2, S / 2 - 2, 9);
      }
      const c = on.filter(Boolean).length, ry = y0 + S + 50, fy = ry + 80;
      // the unknown reading: from show, or from a "?" (num "?" with a whole given is the mixed number's numerator)
      const wholeGiven = st.whole != null && !isQ(st.whole);
      const mixedQ = st.show === 'improper' || isQ(st.whole) || (isQ(st.num) && wholeGiven), impQ = st.show === 'mixed' || (isQ(st.num) && !wholeGiven && !isQ(st.whole));
      const reading = (key, cx, q, art) => {
        if (!q) return art(INK);
        const o = shown(st, key);
        return `<g class="tk-q" data-q="${key}"><rect x="${cx - 90}" y="${fy - 62}" width="180" height="124" rx="10" fill="#fff" stroke="${o ? GREEN : ORANGE}" stroke-width="3" stroke-dasharray="${o ? '' : '8 5'}"/>${o ? art(GREEN) : T(cx, fy, '?', 44, ORANGE)}</g>`;
      };
      if (st.reading === 'fraction') {
        // fraction circles: one reading, the fraction shaded (tap to show)
        g += T(W / 2, ry, 'Shaded', 22, '#555', 'middle', 400) + reading('fr', W / 2, true, col => fracT(W / 2, fy, c, d, 36, col));
      } else {
        g += T(W / 2 - 200, ry, 'Mixed number', 22, '#555', 'middle', 400) + T(W / 2 + 200, ry, 'Improper fraction', 22, '#555', 'middle', 400);
        g += reading('mx', W / 2 - 200, mixedQ, col => mixedT(W / 2 - 200, fy, c, d, 36, col));
        g += T(W / 2, fy, '=', 44);
        g += reading('im', W / 2 + 200, impQ, col => fracT(W / 2 + 200, fy, c, d, 36, col));
      }
      f.view.innerHTML = svgOpen(W, fy + 75) + g + '</svg>';
    }
    f.view.addEventListener('click', e => {
      const t = e.target.closest && e.target.closest('[data-i],[data-q]'); if (!t) return;
      if (t.hasAttribute('data-i')) { const i = +t.getAttribute('data-i'); on[i] = !on[i]; } else { const k = t.getAttribute('data-q'); st.rev[k] = !st.rev[k]; }
      draw();
    });
    const sb = btn(f.btns, 'Circles', () => { shape = shape === 'square' ? 'circle' : 'square'; sb.textContent = shape === 'square' ? 'Circles' : 'Squares'; draw(); });
    btn(f.btns, '+ 1 whole', () => { if (nW < 8) { nW++; on = on.concat(Array(d).fill(false)); draw(); } });
    btn(f.btns, '− 1 whole', () => { if (nW > 1) { nW--; on = on.slice(0, nW * d); draw(); } });
    btn(f.btns, 'Clear', () => { on = on.map(() => false); draw(); });
    showAll(f.btns, st, () => draw());
    fields(f.row, [fld(st, 'whole', 'Whole'), fld(st, 'num', 'Numerator'), fld(st, 'den', 'Denominator (up to 12)'),
      { l: 'Shape', t: 'sel', o: [['square', 'Squares'], ['circle', 'Circles']], get: () => st.shape === 'circle' ? 'circle' : 'square', set: x => { st.shape = x; } },
      { l: 'Show', t: 'sel', o: [['both', 'Both'], ['mixed', 'Mixed number'], ['improper', 'Improper fraction']], get: () => st.show || 'both', set: x => { st.show = x; } }],
      r => { draw(r); sb.textContent = shape === 'square' ? 'Circles' : 'Squares'; });
    setup(); draw(); sb.textContent = shape === 'square' ? 'Circles' : 'Squares'; if (fresh) f.set.open = true;
  }

  /* ========== 13. Compare fraction number lines ========== */
  const DEN_WORD = ['', 'wholes', 'halves', 'thirds', 'fourths', 'fifths', 'sixths', 'sevenths', 'eighths', 'ninths', 'tenths', 'elevenths', 'twelfths'];
  function fractionlines(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ dens: [2, 4, 8], to: 1 }, cfg, { rev: {} });
    let dens = [], to = 1, labels = true, gx = null, drag = false;
    const X0 = 150, X1 = 860, L = X1 - X0, W = 900;
    let RH = 105;
    const setup = () => {
      dens = (Array.isArray(st.dens) ? st.dens : typeof st.dens === 'string' ? st.dens.split(/[\s,]+/) : [2, 4, 8]).map(x => clamp(Math.round(num(x)) || 2, 1, 100)).slice(0, 5);
      if (!dens.length) dens = [2];
      to = clamp(Math.round(num(st.to)) || 1, 1, 3); labels = st.labels !== false; gx = null;
    };
    // each mark on its line: the line with its own den, or the first line where it falls on a tick
    const markList = () => (Array.isArray(st.marks) ? st.marks : st.marks != null ? [st.marks] : []).map((m, i) => {
      const fr = fracOf(m); if (!fr || !fr[1]) return null;
      const v = fr[0] / fr[1]; if (v < 0 || v > to) return null;
      const want = m && typeof m === 'object' && fin(num(m.den)) ? num(m.den) : fr[1];
      let li = dens.indexOf(want);
      if (li < 0) li = dens.findIndex(d => Math.abs(v * d - Math.round(v * d)) < 1e-9);
      if (li < 0) li = 0;
      const q = !!(m && typeof m === 'object' && isQ(m.show));
      const txt = m && typeof m === 'object' && m.at != null ? String(m.at) : typeof m === 'string' ? m : fr[0] + '/' + fr[1];
      return { i, v, li, q, txt, fr: fracOf(txt) || fr };
    }).filter(Boolean);
    const px = v => X0 + v / to * L;
    function draw(reset) {
      if (reset) { st.rev = {}; setup(); }
      const marks = markList();
      RH = marks.length ? 140 : 105;          // a mark's label is a stacked fraction above its line: more room
      const top = marks.length ? 95 : 60, H = top + dens.length * RH - (marks.length ? 35 : 0);
      let g = '';
      if (st.align !== false) for (let w = 0; w <= to; w++) g += `<line x1="${px(w)}" y1="30" x2="${px(w)}" y2="${H - 30}" stroke="#bbb" stroke-width="2" stroke-dasharray="6 6"/>`;
      dens.forEach((d, li) => {
        const y = top + li * RH, n = to * d, sp = L / n, fs = clamp(sp * 0.42, 10, 20);
        g += T(X0 - 20, y - 6, DEN_WORD[d] || d + 'ths', 20, '#555', 'end', 400);
        for (let k = 0; k < n; k++) g += `<rect x="${px(k / d)}" y="${y - 16}" width="${sp}" height="16" fill="${k % 2 ? '#fff3c4' : '#ffe08a'}" stroke="#c9a640" stroke-width="1"/>`;
        g += `<line x1="${X0}" y1="${y}" x2="${X1}" y2="${y}" stroke="${INK}" stroke-width="3"/>`;
        for (let k = 0; k <= n; k++) {
          const x = px(k / d), whole = k % d === 0, hit = gx != null && Math.abs(x - gx) < 0.6;
          g += `<line x1="${x}" y1="${y - (whole ? 24 : 18)}" x2="${x}" y2="${y + (whole ? 12 : 8)}" stroke="${INK}" stroke-width="${whole ? 4 : 2}"/>`;
          if (hit) g += `<circle cx="${x}" cy="${y}" r="11" fill="none" stroke="${GREEN}" stroke-width="4"/>`;
          const hidden = marks.some(m => m.q && m.li === li && Math.abs(m.v * d - k) < 1e-9 && !shown(st, 'm' + m.i));
          if (labels && !hidden) g += whole ? T(x, y + 32, String(k / d), 24) : mixedT(x, y + 36, k, d, fs);
        }
      });
      // a mark's label: its fraction drawn stacked (a "?" box for an unknown, tap to show)
      const markLab = (m, cx, cy, col) => { const [n0, d0] = m.fr; return d0 === 1 ? T(cx, cy, String(n0), 26, col) : mixedT(cx, cy, n0, d0, 19, col); };
      marks.forEach(m => {
        const x = px(m.v), y = top + m.li * RH, cy = y - 56;
        g += `<circle cx="${x}" cy="${y}" r="9" fill="#e63946" stroke="${INK}" stroke-width="2"/>`;
        if (!m.q) { g += markLab(m, x, cy, '#c0392b'); return; }
        const o = shown(st, 'm' + m.i);
        g += `<g class="tk-q" data-q="m${m.i}"><rect x="${x - 34}" y="${cy - 30}" width="68" height="60" rx="8" fill="#fff" stroke="${o ? GREEN : ORANGE}" stroke-width="3" stroke-dasharray="${o ? '' : '8 5'}"/>` +
          (o ? markLab(m, x, cy, GREEN) : T(x, cy, '?', 30, ORANGE)) + '</g>';
      });
      if (gx != null) g += `<line x1="${gx}" y1="24" x2="${gx}" y2="${H - 24}" stroke="#e63946" stroke-width="3"/>`;
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      // the fractions the guide line passes exactly through: equal amounts
      if (gx == null) { f.out.innerHTML = ''; return; }
      const eq = []; dens.forEach(d => { const k = (gx - X0) / L * to * d; if (Math.abs(k - Math.round(k)) < 0.01) { const kk = Math.round(k); eq.push(kk % d === 0 ? String(kk / d) : (kk > d ? Math.floor(kk / d) + ' ' + (kk % d) + '/' + d : kk + '/' + d)); } });
      f.out.innerHTML = eq.length > 1 ? fracH(eq.join(' = ')) : '';
    }
    const v = f.view;
    const snap = x => {
      x = clamp(x, X0, X1); let best = x, bd = 12;
      dens.forEach(d => { for (let k = 0; k <= to * d; k++) { const t = px(k / d), dd = Math.abs(t - x); if (dd < bd) { bd = dd; best = t; } } });
      return best;
    };
    v.addEventListener('pointerdown', e => {
      if (e.target.closest && e.target.closest('[data-q]')) return;
      const svg = v.querySelector('svg'); if (!svg) return;
      drag = true; gx = snap(svgXY(svg, e)[0]); v.setPointerCapture && v.setPointerCapture(e.pointerId); e.preventDefault(); draw();
    });
    v.addEventListener('pointermove', e => { if (!drag) return; gx = snap(svgXY(v.querySelector('svg'), e)[0]); draw(); });
    const up = () => { drag = false; }; v.addEventListener('pointerup', up); v.addEventListener('pointercancel', up);
    tapQ(v, st, () => draw());
    const inp = document.createElement('input'); inp.type = 'text'; inp.size = 3; inp.placeholder = 'den'; inp.className = 'tk-den';
    btn(f.btns, 'Add line', () => { const d = Math.round(num(inp.value)); if (d >= 1 && d <= 12 && dens.length < 5) { dens.push(d); st.dens = dens.slice(); draw(); } });
    f.btns.insertBefore(inp, f.btns.firstChild);
    btn(f.btns, 'Remove line', () => { if (dens.length > 1) { dens.pop(); st.dens = dens.slice(); draw(); } });
    const lb = btn(f.btns, 'Labels off', () => { labels = !labels; lb.textContent = labels ? 'Labels off' : 'Labels on'; draw(); });
    btn(f.btns, 'Hide guide', () => { gx = null; draw(); });
    showAll(f.btns, st, () => draw());
    fields(f.row, [fld(st, 'dens', 'Denominators (2 to 5 lines)', 'list'), fld(st, 'to', 'Up to (1 to 3)'), fld(st, 'marks', 'Marks (3/4, 5/8)', 'list')],
      r => { draw(r); lb.textContent = labels ? 'Labels off' : 'Labels on'; });
    setup(); draw(); lb.textContent = labels ? 'Labels off' : 'Labels on'; if (fresh) f.set.open = true;
  }

  const X = window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    barmodel: ['▭ Bar model', c => open('p-barmodel', 'Bar model', c, barmodel, 100, 80)],
    partwhole: ['🍒 Part-whole model', c => open('p-partwhole', 'Part-whole model', c, partwhole, 140, 90)],
    fractionbar: ['▤ Fraction bars', c => open('p-fractionbar', 'Fraction bars: tap a part to shade it', c, fractionbar, 100, 90)],
    array: ['⠿ Array', c => open('p-array', 'Array', c, array, 120, 70)],
    equalgroups: ['🍽 Equal groups', c => open('p-equalgroups', 'Equal groups', c, equalgroups, 110, 70)],
    clock: ['🕒 Clock', c => open('p-clock', 'Clock: drag the minute hand', c, clock, 120, 60)],
    coins: ['🪙 Money', c => open('p-coins', 'Money (QR notes, dh coins): drag them', c, coins, 100, 70)],
    rekenrek: ['🧮 Rekenrek', c => open('p-rekenrek', 'Rekenrek: tap a bead to slide it', c, rekenrek, 110, 90)],
    numbertrack: ['🔢 Number track', c => open('p-numbertrack', 'Number track', c, numbertrack, 100, 100)],
    bundles: ['🥢 Hundreds, tens and ones bundles', c => open('p-bundles', 'Hundreds, tens and ones: tap a bundle to break it', c, bundles, 110, 80)],
    pvchart: ['▥ Place value chart', c => open('p-pvchart', 'Place value chart: tap a column to add a counter, tap a counter to take it away', c, pvchart, 70, 60)],
    mixedfrac: ['◔ Mixed numbers', c => open('p-mixedfrac', 'Mixed numbers: tap a part to shade it', c, mixedfrac, 110, 70)],
    // fraction circles: the mixed-number circles with one reading; den, shaded (parts shaded, may be more than one whole)
    fractioncircles: ['◕ Fraction circles', c => { const g = norm(c); const has = Object.keys(g).length > 0;
      open('p-mixedfrac', 'Fraction circles: tap a part to shade it', has ? Object.assign({ shape: 'circle', den: 4, num: g.shaded != null ? g.shaded : 1 }, g, { k: 'fractioncircles', reading: num(g.shaded) > num(g.den) ? undefined : 'fraction' }) : {}, mixedfrac, 110, 70); }],
    // money: the Qatari money mat (QR notes, dh coins); currency is always QR / dh
    money: ['🪙 Money', c => X.coins[1](c)],
    // bar: a part-whole bar model; parts [41, 19] (the whole is their total unless whole is given)
    bar: ['▭ Bar model', c => { const g = norm(c); if (!Object.keys(g).length) return X.barmodel[1](c);
      const ps = Array.isArray(g.parts) ? g.parts : [], ok = ps.length && ps.every(p => fin(num(p)));
      X.barmodel[1](Object.assign({ mode: 'partwhole', whole: ok ? sum(ps.map(num)) : '?' }, g, { k: 'bar' })); }],
    // fact family: the part-whole model with its number sentences; whole, parts [a, b], facts 8 for the eight facts
    factfamily: ['👪 Fact family', c => { const g = norm(c); open('p-partwhole', 'Fact family', Object.assign({ k: 'factfamily' }, g, { facts: g.facts || true }), partwhole, 140, 90); }],
    fractionlines: ['📏 Compare fraction lines', c => open('p-fractionlines', 'Compare fraction lines: tap or drag to line up', c, fractionlines, 90, 60)],
  });
  // for testing and for lessons that want to call a tool directly
  window.AwsajTools = { open, num, fmt, keys: Object.keys(X), frame, btn, fields, fld, svgXY, svgOpen, esc, fracH, T, R, fitSize, INK, GREEN, ORANGE, WHOLE, wholeRing, wholeTag, wholeCircle, fracT, norm };
  // the one icon set (vendor/lucide.js, Lucide, ISC): first, so tk/tk.js, player.js, nav.js and aplus.js can draw their icons
  if (!window.AwsajIcons && document.readyState === 'loading') {
    const me = document.currentScript && document.currentScript.src;
    if (me) document.write('<script src="' + me.replace(/tools\.js(\?.*)?$/, 'vendor/lucide.js') + '"><\/script>');
  }
  // the lesson's homework as its last part (homework.js; Tim, 23 Dec): its slides are added before player.js reads the slides
  if (!window.AwsajHomework && document.readyState === 'loading') {
    const me = document.currentScript && document.currentScript.src;
    if (me && window.LESSON && /\/lessons\/(?:pk|k|g[1-5])-[^/]+\/(?:index\.html)?$/.test(location.pathname) && document.querySelector('#stage section[data-sec="Title"]'))
      ['../paper/clock.js', 'classgrade.js', 'homework.js', '../paper/paper.js'].forEach(f => document.write('<script src="' + me.replace(/tools\.js(\?.*)?$/, f) + '"><\/script>'));
  }
  // more tools (tools2.js: fingers, dice, dot cards, ruler, pattern blocks, ...): loaded right here, before player.js reads the tool list
  if (!window.AwsajTools2 && document.readyState === 'loading') {
    const me = document.currentScript && document.currentScript.src;
    if (me) document.write('<script src="' + me.replace(/tools\.js(\?.*)?$/, 'tools2.js') + '"><\/script>');
  }
  // the tool kit ("Touch + Context", lessons/player/tk/): its shell, then the tools rebuilt on it (they wrap the old ones,
  // which stay selectable with ⚙ "New tools (beta)" off), in this order. A new tool file goes in this list
  const GRADE = (location.pathname.match(/\/lessons\/(pk|k|g[1-5])-[^/]+\/(?:index\.html)?$/) || [])[1];
  const TK_FILES = [
    'tk/tk.js', 'tk/slideart.js', 'tk/slidecolors.js', 'tk/slideshapes.js', 'tk/hop.js', 'tk/motion.js', 'tk/fracplan.js', 'tk/chartplan.js', 'tk/chartplan2.js', 'tk/extraplans.js', 'tk/numberline.js', 'tk/bundles.js', 'tk/decimalgrid.js',
    // wave 1, part A (tk/w1a.js: shared helpers and styles for these tools)
    'tk/probparts.js', 'tk/ownparts.js', ...(GRADE ? [`tk/own/${GRADE}.js`] : []), 'tk/keyparts.js', 'tk/showmore.js', 'tk/more/line.js', ...[['g4', 'line_g4'], ['g2 g3', 'line_g23'], ['pk k g1', 'line_gk1'], ['g5', 'line_g5']].filter(x => !GRADE || x[0].split(' ').includes(GRADE)).map(x => `tk/more/${x[1]}.js`), 'tk/more/pvchart.js', 'tk/more/base10.js', 'tk/more/array.js', 'tk/more/stick.js', 'tk/w1a.js', 'tk/pvchart.js', 'tk/tenframe.js', 'tk/fractionbar.js', 'tk/partwhole.js', 'tk/barmodel_show.js', 'tk/barmodel.js', 'tk/column.js',
    // wave 1 part B: multiplication chart, array, equal groups, 2D shapes
    'tk/multchart.js', 'tk/array.js', 'tk/equalgroups.js', 'tk/smd.js', 'tk/shapes2d.js',
    // wave 2: the early-years, money and time tools (tk/w2.js: shared helpers and styles for these tools)
    'tk/w2.js', 'tk/counters.js', 'tk/numbertrack.js', 'tk/grid.js', 'tk/coins.js', 'tk/clock.js', 'tk/timeline.js', 'tk/thermometer_art.js', 'tk/thermometer.js', 'tk/symmetry_art.js', 'tk/symmetry.js', 'tk/tangram_art.js', 'tk/tangram.js', 'tk/picturegraph_art.js', 'tk/picturegraph.js', 'tk/cube.js', 'tk/objects.js', 'tk/dotcards.js', 'tk/hundred.js', 'tk/compare.js', 'tk/hands.js', 'tk/fingers.js', 'tk/calendar.js',
    // the first planned tools, built (tk/p1.js: shared helpers and styles for base10, fractionstrips, countmat)
    'tk/p1.js', 'tk/base10.js', 'tk/base10_move.js', 'tk/fractionstrips.js', 'tk/countmat.js', 'tk/storymat.js',
    // wave 4: the data, rule and classroom tools (tk/w4.js: shared helpers and styles for these tools)
    'tk/w4.js', 'tk/dice.js', 'tk/position.js', 'tk/tally.js', 'tk/lineplot.js', 'tk/ruletable.js', 'tk/functionmachine.js', 'tk/factorpairs.js', 'tk/sorter.js', 'tk/barchart.js', 'tk/turns.js', 'tk/volume.js', 'tk/timer.js',
    // wave 3: the measures, shapes and fractions tools (tk/w3.js: shared helpers and styles for these tools)
    'tk/w3.js', 'tk/convert.js', 'tk/jug.js', 'tk/angle.js', 'tk/ruler.js', 'tk/scale.js', 'tk/unitmeasure.js', 'tk/numcards.js', 'tk/datatable.js', 'tk/rekenrek.js', 'tk/patternmaker.js', 'tk/mixedfrac.js', 'tk/fractionlines.js', 'tk/patternblocks.js', 'tk/gridmap.js', 'tk/shapes3d.js',
    // Job 3 new tools (Tim's other account, 13 Dec): one file each, after w1a / p1 (they use AwsajW1.gestures and AwsajP1)
    'tk/ordercards_pics.js', 'tk/ordercards.js', 'tk/placescene.js', 'tk/numeralwrite.js', 'tk/expression.js', 'tk/roman.js', 'tk/m_pour.js', 'tk/m_pourfill.js', 'tk/m_shapehunt.js', 'tk/m_topview_art.js', 'tk/m_topview.js', 'tk/m_actionpattern.js', 'tk/m_shapepicture.js', 'tk/m_equationbalance.js', 'tk/m_linegraph.js', 'tk/m_pvslide.js', 'tk/sortcircles.js', 'tk/walkedge.js', 'tk/fracamount.js', 'tk/rodtrain.js', 'tk/uscoins.js', 'tk/quadgrid.js', 'tk/piegraph.js',
    // Rounding (Tim 22 Dec): rounding_read.js reads the problem
    'tk/rounding_read.js', 'tk/rounding.js',
    // planned tools, batch A (tk/pa.js: shared helpers, styles and the TOOLS keys for these four tools)
    'tk/pa.js', 'tk/pa_doublenumberline.js', 'tk/pa_zoomline.js', 'tk/pa_areamodel.js', 'tk/pa_barbuilder.js',
    // planned tools, batch B: arrow cards, counting stick, share and group, part-whole mat (tk/pb.js: shared helpers, styles and their player keys)
    'tk/pb.js', 'tk/pb_arrowcards.js', 'tk/pb_countingstick.js', 'tk/pb_sharemat.js', 'tk/pb_partmat.js',
    // planned tools, batch C (tk/pc.js: shared helpers and styles for these tools; each registers its own new key)
    // Column method and Area model on every problem with a sum for them (Ana, 29 Dec)
    'tk/always.js',
    'tk/pc.js', 'tk/geoboard.js', 'tk/paperfold.js', 'tk/partition.js', 'tk/matchline.js',
    // steps many tools can share, asked last (after every plan a tool has of its own)
    'tk/extra_keys.js', 'tk/extrawork.js', 'tk/extra_a_count.js', 'tk/extra_b_groups.js', 'tk/extra_c_parts.js', 'tk/extra_d_shapes.js', 'tk/extra_f_line.js', 'tk/extra_f_line2.js', 'tk/extra_f_place.js', 'tk/extra_f_ten.js', 'tk/extra_f_array.js', 'tk/extra_e_last.js', ...(GRADE ? [`tk/gaps/${GRADE}.js`, 'tk/gapsteps.js'] : []),
  ];
  if (!window.AwsajTK && document.readyState === 'loading') {
    const me = document.currentScript && document.currentScript.src, put = f => document.write('<script src="' + me.replace(/tools\.js(\?.*)?$/, f) + '"><\/script>');
    // a lesson: the kit's files are 2.9 MB squeezed, so they come after the lesson is ready (tk/later.js; Tim, 25 Dec). Until then the player
    // has their names (tk/names.js), and a tool tapped early opens as soon as it is here. Every other page loads them right away, as does
    // a page that sets window.AWSAJ_TOOLS_NOW
    const later = !window.AWSAJ_TOOLS_NOW && window.LESSON && !window.LESSON.mwSheet && /\/lessons\/(?:pk|k|g[1-5])-[^/]+\/(?:index\.html)?$/.test(location.pathname);
    if (me && later) { window.AwsajToolFiles = TK_FILES.filter(f => !/^tk\/(?:motion|hop)\.js$/.test(f)); ['tk/motion.js', 'tk/hop.js', 'tk/names.js', 'tk/later.js'].forEach(put); }
    else if (me) TK_FILES.forEach(put);
  }
})();
