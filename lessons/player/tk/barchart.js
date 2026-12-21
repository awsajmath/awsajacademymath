/* Kit tool: bar graph and picture graph (keys barchart, bargraph, pictogram; the key picturegraph opens the Picture graph
   tool now, tk/picturegraph.js, tools audit 18 Dec). Set-up keys as before:
   { cats (or categories, labels), vals (or values; "?" = a bar to find), vals2 (or values2: double bars), series: [2 names],
   step, max, axis (the y-axis title), xlabel, title, showValues, mode: 'picture', key (each picture =), unit, icon, hideKey,
   answers: [values of the ? bars in order] }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag a bar's top (a picture row's end) to its number; tap a
   ? bar to show it; tap a bar to pick it (its − / + under the picture; tap 2 bars to compare: "How many more?" a ?); tap
   the key's ? to show it; tap the graph to stop comparing. Under the picture: the picked bar − / +, Bars | Pictures.
   Behind the gear: Show the numbers, Scale step − / + (bars), Each picture − / + (pictures), All to 0, Stop comparing.
   Readings: Total and How many more? (a ? until shown). Show steps: read the scale, each ? bar, then the total. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { esc, clamp, num, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const W = 900, X0 = 130, X1 = 870;
  const COLS2 = ['#3b7dd8', '#f28c28'];
  const fin = Number.isFinite;
  const niceStep = m => [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000].find(s => m / s <= 10) || 1000;
  const numOrQ = v => W4.isQ(v) ? '?' : (fin(num(v, NaN)) ? num(v) : 0);
  const val = (s, k, i) => { const a = k ? s.B : s.A; if (!a) return NaN; const v = a[i]; return v === '?' ? (k ? s.ans2 : s.ans)[i] : v; };
  const isQb = (s, k, i) => ((k ? s.B : s.A) || [])[i] === '?';
  const dual = s => Array.isArray(s.B);
  const total = s => s.cats.reduce((t, _, i) => t + (fin(val(s, 0, i)) ? val(s, 0, i) : 0) + (dual(s) && fin(val(s, 1, i)) ? val(s, 1, i) : 0), 0);
  const top = s => (s.title ? 1 : 0) + (dual(s) ? 1 : 0);
  const Y0 = s => 44 + 34 * top(s), Y1 = s => Y0(s) + 380;
  const yOf = (s, v) => Y1(s) - (v / s.max) * (Y1(s) - Y0(s));
  const snapB = s => s.step >= 10 ? s.step / 2 : 1;
  const sname = (s, k) => (s.series[k] || (k ? 'B' : 'A'));
  const bname = (s, k, i) => s.cats[i] + (dual(s) ? ' (' + sname(s, k) + ')' : '');
  const maxPics = s => Math.max(1, Math.ceil(s.max / s.key - 1e-9), ...s.cats.map((_, i) => fin(val(s, 0, i)) ? Math.ceil(val(s, 0, i) / s.key - 1e-9) : 0));
  const PX0s = s => clamp(40 + Math.max(...s.cats.map(c => String(c).length)) * 15, 120, 230);
  const PS = s => clamp(Math.floor((W - PX0s(s) - 70) / Math.max(5, maxPics(s)) - 6), 40, 64);
  const PW = s => Math.max(560, PX0s(s) + 8 + Math.max(5, maxPics(s)) * (PS(s) + 6) + 80);
  const picUnit = s => s.key % 4 === 0 && s.key >= 4 ? s.key / 4 : s.key % 2 === 0 ? s.key / 2 : s.key;
  const def = {
    key: 'barchart', aliases: ['bargraph', 'pictogram'], title: 'Bar graph', titleFor: k => /^pic/.test(k) ? 'Picture graph' : 'Bar graph',
    icon: '📊', place: 'tab', kit: 'Table', headH: 0, winId: 'p-barchart',
    winW: (ctx, AW) => Math.min(AW * 0.7, 820),
    init(cfg, ctx) {
      const st = Object.assign({}, cfg); if (st.categories) st.cats = st.categories; if (st.labels && !st.cats) st.cats = st.labels; if (st.values) st.vals = st.values; if (st.values2) st.vals2 = st.values2;
      const key = (ctx && ctx.key) || cfg.k;
      let cats = W4.list(st.cats || ['A', 'B', 'C', 'D']).slice(0, 10).map(String); if (!cats.length) cats = ['A', 'B', 'C'];
      const n = cats.length, arr = v => Array.from({ length: n }, (_, i) => numOrQ(W4.list(v)[i]));
      const A = arr(st.vals != null ? st.vals : (st.cats ? [] : [3, 5, 2, 4])), B = st.vals2 != null && W4.list(st.vals2).length ? arr(st.vals2) : null;
      const al = Array.isArray(st.answers) ? st.answers : []; let k = 0;
      const ans = A.map(v => v === '?' ? num(al[k++], NaN) : null), ans2 = B ? B.map(v => v === '?' ? num(al[k++], NaN) : null) : null;
      const s = { cats, A, B, ans, ans2, series: W4.list(st.series).map(String), title: st.title ? String(st.title) : '', axis: st.axis ? String(st.axis) : '', xlabel: st.xlabel ? String(st.xlabel) : '',
        unit: st.unit ? String(st.unit) : '', icon: st.icon ? String(st.icon).toLowerCase() : 'circle', hideKey: !!st.hideKey, showV: !!st.showValues, lab: {}, sel: [], rev: { step: true } };
      const tp = Math.max(1, ...A.map((v, i) => v === '?' ? ans[i] : v).filter(fin), ...(B || []).map((v, i) => v === '?' ? ans2[i] : v).filter(fin));
      s.step = fin(num(st.step, NaN)) && num(st.step) > 0 ? num(st.step) : niceStep(tp);
      s.max = fin(num(st.max, NaN)) ? num(st.max) : Math.max(s.step * 4, Math.ceil(tp / s.step) * s.step);
      if (s.max / s.step > 20) s.step = niceStep(s.max);
      s.key = fin(num(st.key, NaN)) && num(st.key) > 0 ? num(st.key) : 1;
      s.mode = /pic/.test(String(st.mode)) || /^pic/.test(String(key || '')) ? 'pic' : 'bar';
      if (!s.hideKey) s.rev.key = true;
      return s;
    },
    fix(ctx) { const s = ctx.s; s.sel = s.sel || []; s.lab = s.lab || {}; },
    // readings: the total and (2 bars picked) the difference, each a "?" to show; the scale and the key are on the picture
    read(ctx) {
      const s = ctx.s, f = [{ k: 'tot', label: 'Total', val: String(+total(s).toFixed(3)) }];
      if (s.sel.length === 2) { const [p, q] = s.sel, a = val(s, p[0], p[1]), b = val(s, q[0], q[1]); f.push({ k: 'diff', label: 'How many more?', val: fin(a) && fin(b) ? String(+Math.abs(a - b).toFixed(3)) : '?', big: true }); }
      return f;
    },
    // the bar the − / + change: the last one tapped, else the first bar that is not a "?"
    target(ctx) {
      const s = ctx.s, l = s.sel[s.sel.length - 1];
      if (l && !isQb(s, l[0], l[1]) && (!l[0] || dual(s)) && l[1] < s.cats.length) return l;
      const i = s.A.findIndex(x => x !== '?'); if (i >= 0) return [0, i];
      const j = dual(s) ? s.B.findIndex(x => x !== '?') : -1; return j >= 0 ? [1, j] : null;
    },
    controls(ctx) {
      const s = ctx.s, T = this.target(ctx), pic = s.mode === 'pic', u = pic ? picUnit(s) : snapB(s);
      const KEYS = [1, 2, 4, 5, 10, 20, 50, 100], STEPS = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000];
      const out = [];
      if (T) {
        const [k, i] = T, a = k ? s.B : s.A, v = fin(val(s, k, i)) ? val(s, k, i) : 0;
        out.push({ t: 'step', k: 'bar', label: bname(s, k, i), val: v, min: 0, max: s.max,
          inc: () => { if (v + u > s.max + 1e-9) { ctx.toast('The scale goes up to ' + s.max); return false; } a[i] = +(v + u).toFixed(3); s.sel = s.sel.filter(q => q[0] !== k || q[1] !== i).concat([[k, i]]).slice(-2); s.rev.tot = false; s.rev.diff = false; },
          dec: () => { if (v - u < -1e-9) return false; a[i] = +Math.max(0, v - u).toFixed(3); s.sel = s.sel.filter(q => q[0] !== k || q[1] !== i).concat([[k, i]]).slice(-2); s.rev.tot = false; s.rev.diff = false; } });
      }
      if (!dual(s)) out.push({ t: 'seg', k: 'mode', label: 'Show as', val: s.mode, opts: [['bar', 'Bars'], ['pic', 'Pictures']], pick: m => { if (s.mode === m) return false; s.mode = m; s.sel = []; } });
      out.push({ t: 'btn', k: 'nums', label: s.showV ? 'Hide the numbers' : 'Show the numbers', ic: s.showV ? 'eyeoff' : 'eye', opt: true, on: s.showV, run: () => { s.showV = !s.showV; } });
      if (!pic) out.push({ t: 'step', k: 'step', label: 'Scale step', val: s.step, min: 0, max: 1e5, opt: true,
        inc: () => { const n = STEPS.find(x => x > s.step); if (!n) return false; s.step = n; s.max = Math.max(n * 2, Math.ceil(s.max / n) * n); },
        dec: () => { const n = STEPS.filter(x => x < s.step).pop(); if (!n || Math.ceil(s.max / n) > 20) { ctx.toast('Too many lines for that scale'); return false; } s.step = n; s.max = Math.max(n * 2, Math.ceil(s.max / n) * n); } });
      else out.push({ t: 'step', k: 'key', label: 'Each picture is worth', val: s.key, min: 1, max: 100, opt: true,
        inc: () => { const n = KEYS.find(x => x > s.key); if (!n) return false; s.key = n; },
        dec: () => { const n = KEYS.filter(x => x < s.key).pop(); if (!n) return false; s.key = n; } });
      out.push({ t: 'btn', k: 'zero', label: 'All to 0', ic: 'reset', opt: true, run: () => { s.A = s.A.map(x => x === '?' ? x : 0); if (s.B) s.B = s.B.map(x => x === '?' ? x : 0); s.sel = []; s.rev.tot = false; } });
      out.push({ t: 'btn', k: 'stop', label: 'Stop comparing', ic: 'close', opt: true, dis: !s.sel.length, why: 'No bars are picked', run: () => { s.sel = []; } });
      return out;
    },
    // what the model shows (tools_touch_test): the scale (or the key once shown), the names, the bars that are not a "?",
    // the total and the difference once shown
    shows(ctx) {
      const s = ctx.s, out = s.cats.concat(s.series.slice(0, dual(s) ? 2 : 0));
      if (s.title) out.push(s.title); if (s.axis) out.push(s.axis); if (s.xlabel) out.push(s.xlabel);
      if (s.mode === 'bar') for (let v = 0; v <= s.max + 1e-9; v += s.step) out.push(String(+v.toFixed(2)));
      else if (ctx.shown('key')) out.push(String(s.key));
      s.cats.forEach((_, i) => (dual(s) ? [0, 1] : [0]).forEach(k => { const v = val(s, k, i); if (fin(v) && !this.hidden(ctx, k, i)) out.push(String(v)); }));
      this.read(ctx).forEach(r => { if (ctx.shown(r.k)) out.push(r.val); });
      return out;
    },
    // a bar whose value is the problem's answer (not a number it gives) becomes a "?" bar (answers keeps their order)
    hideAnswer(cfg, A) {
      const kA = cfg.vals != null ? 'vals' : cfg.values != null ? 'values' : null, kB = cfg.vals2 != null ? 'vals2' : cfg.values2 != null ? 'values2' : null;
      if (!kA) return cfg;
      const al = Array.isArray(cfg.answers) ? cfg.answers.slice() : [], ans = []; let j = 0, hit = false;
      const walk = list => W4.list(list).map(v => { if (W4.isQ(v)) { ans.push(al[j++]); return v; } const n = num(v, NaN); if (fin(n) && A.hit(n)) { hit = true; ans.push(n); return '?'; } return v; });
      const a2 = walk(cfg[kA]), b2 = kB ? walk(cfg[kB]) : null;
      if (!hit) return cfg;
      cfg[kA] = a2; if (kB) cfg[kB] = b2; cfg.answers = ans; return cfg;
    },
    // Show steps: read the scale, then each "?" bar (or the two picked bars), then the total
    // Show steps (Tim, 4 Dec): one bar (or picture row) a step, lit, with its value and the running total (the scale or
    // the key read with the first); a ? bar shows its value on its step; then the difference of 2 picked bars
    steps(ctx) {
      const s = ctx.s, out = [], pic = s.mode === 'pic', ser = dual(s) ? [0, 1] : [0];
      const bar = (k, i) => [`[data-b="${k}_${i}"] .w4-bar`, `[data-b="${k}_${i}"] .w4-qbar`, `[data-b="${k}_${i}"] .w4-prow`];
      const lead = pic ? `Each picture is ${s.key}${s.unit ? ' ' + s.unit : ''}. ` : `Each line on the scale is ${s.step}. `;
      const its = []; s.cats.forEach((_, i) => ser.forEach(k => { if (fin(val(s, k, i))) its.push([k, i]); }));
      const g = Math.max(1, Math.ceil(its.length / 8)), nice = v => +v.toFixed(3);
      let run = 0;
      for (let j = 0; j < its.length; j += g) {
        const grp = its.slice(j, j + g), add = grp.reduce((t, [k, i]) => t + val(s, k, i), 0), was = run; run = nice(run + add);
        const one = grp.map(([k, i]) => `${bname(s, k, i)}: ${val(s, k, i)}`).join(', ');
        out.push({ say: (j ? '' : lead) + `${one}. ` + (j ? `${nice(was)} + ${nice(add)} = ${run}.` : `So far: ${run}.`),
          run: S => { S.rev.key = true; grp.forEach(([k, i]) => { if (isQb(s, k, i)) S.rev[`v${k}_${i}`] = true; }); }, hi: grp.map(([k, i]) => bar(k, i)).flat() });
      }
      if (s.sel.length === 2) {
        const [p, q] = s.sel, a = val(s, p[0], p[1]), b = val(s, q[0], q[1]);
        if (fin(a) && fin(b)) out.push({ say: `${Math.max(a, b)} − ${Math.min(a, b)} = ${nice(Math.abs(a - b))}.`, run: S => { S.rev.diff = true; }, hi: bar(...p).concat(bar(...q)) });
      }
      if (out.length) { const L = out[out.length - 1], r0 = L.run; out[out.length - 1] = Object.assign({}, L, { say: L.say + (s.sel.length === 2 ? '' : ` The total is ${nice(total(s))}.`), run: S => { r0(S); S.rev.tot = true; } }); }
      return out;
    },
    note(ctx) {
      const s = ctx.s;
      if (s.sel.length === 2) { const [p, q] = s.sel, a = val(s, p[0], p[1]), b = val(s, q[0], q[1]), big = a >= b ? [p, a, q, b] : [q, b, p, a]; return `<span>${esc(bname(s, big[0][0], big[0][1]))} <b>${big[1]}</b>, ${esc(bname(s, big[2][0], big[2][1]))} <b>${big[3]}</b>: how many more?</span>`; }
      if (s.sel.length === 1) return `<span>Tap another ${s.mode === 'pic' ? 'row' : 'bar'} to compare.</span>`;
      return '';
    },
    summary: ctx => { const s = ctx.s; return { mode: s.mode, cats: s.cats.slice(), A: s.cats.map((_, i) => val(s, 0, i)), B: dual(s) ? s.cats.map((_, i) => val(s, 1, i)) : null, step: s.step, max: s.max, key: s.key, sel: s.sel.slice(), total: total(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    hidden: (ctx, k, i) => isQb(ctx.s, k, i) && !ctx.shown(`v${k}_${i}`),
    labOn: (ctx, k, i) => { const s = ctx.s; return s.showV || !!s.lab[k + '_' + i] || s.sel.some(q => q[0] === k && q[1] === i) || (isQb(s, k, i) && ctx.shown(`v${k}_${i}`)); },
    bars(ctx) {
      const s = ctx.s, n = s.cats.length, slot = (X1 - X0) / n, y0 = Y0(s), y1 = Y1(s), sel = ctx.sel || {};
      let g = `<rect class="w4-plot${sel.bg ? ' hi' : ''}" data-bg="1" x="${X0}" y="${y0 - 14}" width="${X1 - X0}" height="${y1 - y0 + 14}"/>`;
      for (let v = 0; v <= s.max + 1e-9; v += s.step) { const y = yOf(s, v); g += `<line class="${v ? 'w4-gl' : 'w4-ax'}" x1="${X0}" y1="${y}" x2="${X1}" y2="${y}"/>` + W4.txt(X0 - 14, y, String(+v.toFixed(2)), 22, 'w4-t', 'end'); }
      if (s.step > 1) for (let v = s.step / 2; v < s.max; v += s.step) g += `<line class="w4-half" x1="${X0 - 8}" y1="${yOf(s, v)}" x2="${X0}" y2="${yOf(s, v)}"/>`;
      g += `<line class="w4-ax" x1="${X0}" y1="${y0 - 14}" x2="${X0}" y2="${y1}"/>`;
      if (s.axis) g += `<text class="w4-t" x="30" y="${(y0 + y1) / 2}" font-size="22" text-anchor="middle" dominant-baseline="middle" transform="rotate(-90 30 ${(y0 + y1) / 2})" pointer-events="none">${esc(s.axis)}</text>`;
      const ser = dual(s) ? [0, 1] : [0], bw = dual(s) ? slot * 0.34 : slot * 0.56;
      s.cats.forEach((c, i) => {
        const cx = X0 + slot * (i + 0.5);
        ser.forEach(k => {
          const v = val(s, k, i), x = dual(s) ? cx - bw + k * bw : cx - bw / 2, picked = s.sel.some(q => q[0] === k && q[1] === i), h = this.hidden(ctx, k, i), y = yOf(s, fin(v) ? v : 0), col = s.col[`b${k}_${i}`] || COLS2[k];
          g += `<g data-b="${k}_${i}"><rect class="w2-hit" x="${x - 4}" y="${y0 - 14}" width="${bw + 8}" height="${y1 - y0 + 14}"/>`;
          if (h) g += `<rect class="w4-qbar" x="${x}" y="${y0 + 10}" width="${bw}" height="${y1 - y0 - 10}"/>` + W4.txt(x + bw / 2, y1 - 34, '?', 36, 'w4-tq');
          else g += `<rect class="w4-bar${picked || sel.b === k + '_' + i ? ' hi' : ''}" x="${x}" y="${y}" width="${bw}" height="${Math.max(0, y1 - y)}" style="fill:${col}"/>` +
            `<rect class="w4-bartop" data-top="${k}_${i}" x="${x + 4}" y="${y - 8}" width="${bw - 8}" height="14" rx="7"/>` +
            (this.labOn(ctx, k, i) && fin(v) ? W4.txt(x + bw / 2, y - 26, String(v), 26, isQb(s, k, i) ? 'w4-tok' : 'w4-t') : '');
          g += '</g>';
        });
        g += W4.txt(cx, y1 + 30, c, W4.fitSize(c, slot, 24, 16));
      });
      if (s.xlabel) g += W4.txt((X0 + X1) / 2, y1 + 68, s.xlabel, 22);
      if (s.title) g += W4.txt((X0 + X1) / 2, 30, s.title, W4.fitSize(s.title, X1 - X0, 26), 'w4-t');
      if (dual(s)) [0, 1].forEach(k => { const lx = X1 - 340 + k * 170, ly = s.title ? 64 : 24; g += `<rect class="w4-key" x="${lx}" y="${ly - 12}" width="28" height="24" style="fill:${COLS2[k]}"/>` + W4.txt(lx + 38, ly, sname(s, k), W4.fitSize(sname(s, k), 130, 20), 'w4-t', 'start'); });
      return { g, H: y1 + (s.xlabel ? 92 : 58) };
    },
    pics(ctx) {
      const s = ctx.s, P = PS(s), PX0 = PX0s(s), WP = PW(s), sel = ctx.sel || {}, f = W4.T2().PIC ? (W4.T2().PIC(s.icon) || W4.T2().PIC('circle')) : null, RH = P + 18, y00 = s.title ? 50 : 14;
      ctx._uid = ctx._uid || Math.random().toString(36).slice(2, 7);
      let g = s.title ? W4.txt(WP / 2, 28, s.title, W4.fitSize(s.title, WP - 40, 26)) : '';
      g += `<rect class="w4-plot${sel.bg ? ' hi' : ''}" data-bg="1" x="0" y="${y00 - 6}" width="${WP}" height="${s.cats.length * RH + 4}"/>`;
      s.cats.forEach((c, i) => {
        const y = y00 + i * RH, v = val(s, 0, i), h = this.hidden(ctx, 0, i), picked = s.sel.some(q => q[1] === i), col = s.col[`b0_${i}`];
        g += `<g data-b="0_${i}"><rect class="w4-prow${i % 2 ? ' alt' : ''}${picked || sel.b === '0_' + i ? ' hi' : ''}" x="0" y="${y - 6}" width="${WP}" height="${RH - 4}"/>` + W4.txt(PX0 - 18, y + P / 2, c, W4.fitSize(c, PX0 - 30, 26, 16), 'w4-t', 'end') +
          `<line class="w4-ax" x1="${PX0 - 4}" y1="${y - 6}" x2="${PX0 - 4}" y2="${y + P + 6}"/>`;
        if (h) g += W4.txt(PX0 + 40, y + P / 2, '?', 36, 'w4-tq');
        else if (fin(v)) {
          const kk = v / s.key, whole = Math.floor(kk + 1e-9), part = kk - whole, cnt = whole + (part > 1e-6 ? 1 : 0);
          for (let j = 0; j < cnt; j++) {
            const fr = j < whole ? 1 : part, x = PX0 + 8 + j * (P + 6), id = `w4cp${ctx._uid}_${i}_${j}`;
            const pic = `<svg class="w2-pic w4-pic" x="${x}" y="${y}" width="${P}" height="${P}" viewBox="0 0 100 100">${f ? f(col || null) : ''}</svg>`;
            g += fr < 1 ? `<clipPath id="${id}"><rect x="${x}" y="${y - 2}" width="${P * fr}" height="${P + 4}"/></clipPath><g clip-path="url(#${id})">${pic}</g>` : pic;
          }
          g += `<rect class="w4-bartop" data-top="0_${i}" x="${PX0 + 8 + cnt * (P + 6) - 4}" y="${y + 6}" width="10" height="${P - 12}" rx="5"/>`;
          if (this.labOn(ctx, 0, i)) g += W4.txt(PX0 + 8 + cnt * (P + 6) + 34, y + P / 2, String(v), 26, isQb(s, 0, i) ? 'w4-tok' : 'w4-t');
        }
        g += '</g>';
      });
      const ky = y00 + s.cats.length * RH + 10, kt = `= ${ctx.shown('key') ? s.key : '?'} ${s.unit}`.trim();
      g += `<g data-keybox="1"><rect class="w4-keybox" x="${PX0 - 4}" y="${ky}" width="${Math.min(440, WP - PX0 - 10)}" height="${P + 16}" rx="12"/><svg class="w2-pic w4-pic" x="${PX0 + 12}" y="${ky + 8}" width="${P}" height="${P}" viewBox="0 0 100 100">${f ? f() : ''}</svg>` + W4.txt(PX0 + 26 + P, ky + P / 2 + 8, kt, 28, 'w4-t', 'start') + '</g>';
      return { g, H: ky + P + 30, W: WP };
    },
    draw(ctx) {
      const { s, v } = ctx, r = s.mode === 'pic' ? this.pics(ctx) : this.bars(ctx);
      const Wd = r.W || W;
      v.box.innerHTML = `<svg viewBox="0 0 ${Wd} ${r.H}" xmlns="${NS}" role="img" aria-label="${s.mode === 'pic' ? 'Picture graph' : 'Bar graph'}">${r.g}</svg>`;
      size(ctx, Wd, r.H);
    },
    pick(ctx, k, i) {
      const s = ctx.s, j = s.sel.findIndex(q => q[0] === k && q[1] === i);
      if (j >= 0) s.sel.splice(j, 1); else { s.sel.push([k, i]); if (s.sel.length > 2) s.sel.shift(); }
      s.rev.diff = false;
    },
    setV(ctx, k, i, p) {
      const s = ctx.s, a = k ? s.B : s.A; let v;
      if (s.mode === 'pic') { const u = picUnit(s), P = PS(s), PX0 = PX0s(s); v = clamp(Math.round(((p[0] - PX0 - 8) / (P + 6)) * s.key / u) * u, 0, s.max); }
      else { const u = snapB(s); v = clamp(Math.round(((Y1(s) - p[1]) / (Y1(s) - Y0(s))) * s.max / u) * u, 0, s.max); }
      v = +v.toFixed(3); if (a[i] === v) return false; a[i] = v; s.rev.tot = false; s.rev.diff = false;
    },
    parts: '[data-b], [data-bg], [data-keybox]',
    partLabel: (ctx, el) => el.dataset.b ? bname(ctx.s, +el.dataset.b[0], +el.dataset.b.slice(2)) : el.dataset.keybox ? 'The key' : 'The graph',
    part(ctx, el) { const b = el.closest && el.closest('.wyt [data-b]'); return b ? 'b' + b.dataset.b : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const m = id.match(/^b([01])_(\d+)$/); if (!m || +m[2] >= ctx.s.cats.length || (+m[1] && !dual(ctx.s))) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a ? bar shows; a bar is picked (its − / + under the picture; 2 picked = compare);
    // the key's ? shows; the graph stops comparing
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const b = el.closest && el.closest('[data-b]'), kb = el.closest && el.closest('[data-keybox]'), bg = el.closest && el.closest('[data-bg]');
      if (b) { const k = +b.dataset.b[0], i = +b.dataset.b.slice(2); if (this.hidden(ctx, k, i)) return ctx.act(() => { s.rev[`v${k}_${i}`] = true; }); return ctx.act(() => this.pick(ctx, k, i)); }
      if (kb) { if (!ctx.shown('key')) return ctx.act(() => { s.rev.key = true; }); return; }
      if (bg && s.sel.length) return ctx.act(() => { s.sel = []; });
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const b = el.closest && el.closest('[data-b]'); if (!b) return null; const k = +b.dataset.b[0], i = +b.dataset.b.slice(2); return this.hidden(ctx, k, i) || isQb(ctx.s, k, i) ? null : { k, i }; },
        over: (ref, p) => { if (!ref.saved) { ctx.save(); ref.saved = true; } this.setV(ctx, ref.k, ref.i, p); ctx.draw(); return { text: bname(ctx.s, ref.k, ref.i) + ': ' + val(ctx.s, ref.k, ref.i), go: true }; },
        drop: (ref, p) => { if (!ref.saved) ctx.save(); this.setV(ctx, ref.k, ref.i, p); ctx.draw(); },
        noRing: () => true,
      });
    },
    barC(ctx, k, i, v) {
      const s = ctx.s; i = Math.min(i, s.cats.length - 1); v = v == null ? (fin(val(s, k, i)) ? val(s, k, i) : 0) : v;
      if (s.mode === 'pic') { const P = PS(s), PX0 = PX0s(s), y = (s.title ? 50 : 14) + i * (P + 18); return P2S(ctx, PX0 + 8 + Math.max(0.5, v / s.key) * (P + 6) - 3, y + P / 2); }
      const n = s.cats.length, slot = (X1 - X0) / n, bw = dual(s) ? slot * 0.34 : slot * 0.56, cx = X0 + slot * (i + 0.5), x = dual(s) ? cx - bw + k * bw : cx - bw / 2;
      return P2S(ctx, x + bw / 2, yOf(s, v) + (v ? 0 : -1));
    },
    firstBar: s => Math.max(0, s.A.findIndex(x => x !== '?')),
    help: [
      { demo: 'drag', say: 'Drag the top of a bar to its number.', show: ctx => { const s = ctx.s, i = def.firstBar(s), v = fin(val(s, 0, i)) ? val(s, 0, i) : 0; return { pts: [def.barC(ctx, 0, i, v), def.barC(ctx, 0, i, Math.min(s.max, v + (s.mode === 'pic' ? 2 * s.key : 2 * s.step)))] }; } },
      { demo: 'tap', say: 'Tap a bar to pick it. Its − and + are under the graph.', show: ctx => ({ tap: true, pts: [def.barC(ctx, 0, def.firstBar(ctx.s), (fin(val(ctx.s, 0, def.firstBar(ctx.s))) ? val(ctx.s, 0, def.firstBar(ctx.s)) : 0) / 2)] }) },
      { demo: 'tap', say: 'Tap two bars to compare them. Tap the ? to see how many more.', show: ctx => ({ tap: true, pts: [def.barC(ctx, 0, Math.min(def.firstBar(ctx.s) + 1, ctx.s.cats.length - 1), 0)] }) },
      { demo: 'field', say: 'Work out the total. Tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="tot"]')] }) },
    ],
    tips: ['Read the scale first: "What does each line stand for?" Half-way marks help between the lines.',
      'Tap 2 bars to compare: "How many more?" stays ? until students answer.',
      'All to 0 (behind the gear), then students drag each bar to its number from the data.',
      'Pictures shows the same data as a picture graph; each picture is worth the key.'],
    coach: [
      { at: ctx => { const p = def.barC(ctx, 0, def.firstBar(ctx.s)); return p && { left: p[0] - 34, top: p[1] - 24, right: p[0] + 34, bottom: p[1] + 24, width: 68, height: 48 }; }, say: 'Drag the top of a bar to its number.', side: 'right' },
      { at: ctx => { const p = def.barC(ctx, 0, def.firstBar(ctx.s), 0); return p && { left: p[0] - 34, top: p[1] - 80, right: p[0] + 34, bottom: p[1] - 10, width: 68, height: 70 }; }, say: 'Tap two bars to compare them.', side: 'right' },
      { at: ctx => TK.util.elR(ctx, '[data-ck="bar"]'), say: 'Use − and + to change the picked bar.', side: 'above' },
      HELPBTN],
    val, total,
  };
  TK.define(def);
})();
