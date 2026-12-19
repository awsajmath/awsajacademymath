/* Kit tool: doublenumberline (Double number line; planned tool, batch A). Set-up keys (every shape the lessons use):
     { k: 'doublenumberline', top: { from, to, step, label, den }, bottom: { from, to, step, label, den },
       pairs: [[top, bottom], ...], jumps: [[from, to], ...] (top values), rule: "× 100", write, answers: [...] }
   from / to / step may be numbers or strings ("10,560", "2.5"); step "1/4" or den 4 = fraction ticks (labels stacked, mixed
   numbers as a whole number beside a stacked fraction). A pair value may be a number, "?", "1 2/4" or money "QR 1 and 75 dh"
   (= 1.75, written as given). answers[i] is the value behind the i-th "?" (pairs in order, top before bottom); with no answer
   the "?" is worked out from the lines. The two lines are drawn over the same width, so matching values sit one above the other.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Tap a number on a line = link it to the other line
   (its partner shows as "?"); tap a "?" = show it (tap the shown value again = hide it); tap a link or a value = pick that
   link; tap a jump = pick it; tap a unit (m, cm) = hide or show that line's numbers; drag from one number to another on a
   line = a jump drawn on both lines. Under the picture: the Rule reading ("?" until tapped); with nothing picked, Next link
   (links the next number); for a picked link, Link at − / + (moves it along the top line), Hide (?) / Show, Take away; for
   a picked jump, Take the jump away. Behind the gear: Lines (m and cm, kg and g, quarters and eighths ...), Hide the top
   numbers, Hide the bottom numbers, Hide the jump sizes, Take away the links and jumps. Show steps: the rule, then each
   "?" worked out with it (3 × 100 = 300). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PA = window.AwsajPA; if (!TK || !W1 || !W2 || !PA) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const { num, isQ, fin, round, nfmt } = PA;
  const W = 1000, X0 = 160, X1 = 955, GAP = 200;
  // the two lines' heights: room above and below for jumps only when there are jumps (no empty bands)
  // and the lines further apart when the room is tall (fluid 'both': the picture fills its room)
  // a pair value between two ticks (9.5 cm) has its box out past the tick numbers (onTk), so the 9 and 10 stay readable
  // (tool audit 18 Dec): the band above / below the lines grows for it
  const onTk = (L, v) => ticks(L).some(t => Math.abs(X(L, t) - X(L, v)) < 1);
  const offTk = s => (s.pairs || []).some(p => !onTk(s.top, p.t) || !onTk(s.bot, p.b));
  const geo = (s, rm) => {
    const pad = Math.max(s.jumps && s.jumps.length ? 166 : 92, offTk(s) ? 146 : 0), want = rm && rm.w > 60 && rm.h > 60 ? W * rm.h / rm.w - 2 * pad : 0;
    const TY = pad, BY = TY + Math.round(clamp(want, GAP, GAP * 2)); return { TY, BY, H: BY + pad };
  };
  const PRESETS = [
    ['m|cm', { from: 0, to: 5, step: 1, label: 'm' }, { from: 0, to: 500, step: 100, label: 'cm' }],
    ['cm|mm', { from: 0, to: 5, step: 1, label: 'cm' }, { from: 0, to: 50, step: 10, label: 'mm' }],
    ['km|m', { from: 0, to: 5, step: 1, label: 'km' }, { from: 0, to: 5000, step: 1000, label: 'm' }],
    ['kg|g', { from: 0, to: 5, step: 1, label: 'kg' }, { from: 0, to: 5000, step: 1000, label: 'g' }],
    ['L|mL', { from: 0, to: 5, step: 1, label: 'L' }, { from: 0, to: 5000, step: 1000, label: 'mL' }],
    ['QR|dh', { from: 0, to: 5, step: 1, label: 'QR' }, { from: 0, to: 500, step: 100, label: 'dh' }],
    ['h|min', { from: 0, to: 4, step: 1, label: 'h' }, { from: 0, to: 240, step: 60, label: 'min' }],
    ['quarters|eighths', { from: 0, to: 3, den: 4, label: 'quarters' }, { from: 0, to: 3, den: 8, label: 'eighths' }],
  ];
  // one line from its set-up: { a, b, st (step), den, lab }
  function line(c, dflt) {
    c = c && typeof c === 'object' ? c : dflt;
    let a = num(c.from), b = num(c.to), den = 0, st = c.step;
    if (typeof st === 'string' && /^\d+\/\d+$/.test(st.trim())) { den = +st.split('/')[1]; st = 1 / den; }
    if (+c.den > 0) { den = Math.round(+c.den); st = 1 / den; }
    st = num(st);
    if (!fin(a)) a = 0; if (!fin(b) || b <= a) b = a + (fin(st) && st > 0 ? st * 4 : 4);
    if (!fin(st) || st <= 0 || (b - a) / st > 120) st = (b - a) / Math.min(10, Math.max(1, Math.round(b - a)));
    return { a, b, st: round(st, 9), den, lab: c.label != null ? String(c.label) : '' };
  }
  const ticks = L => { const n = Math.round((L.b - L.a) / L.st), out = []; for (let i = 0; i <= n; i++) out.push(round(L.a + i * L.st, 9)); return out; };
  const X = (L, v) => X0 + (v - L.a) / (L.b - L.a) * (X1 - X0);
  const other = (s, side, v) => { const A = side ? s.bot : s.top, B = side ? s.top : s.bot; return round(B.a + (v - A.a) / (A.b - A.a) * (B.b - B.a), 6); };
  // a value written on a line: fraction lines in quarters (stacked, mixed), money / given strings as written
  function txt(L, v) {
    if (typeof v === 'string' && !isQ(v)) return v;
    if (!fin(v)) return String(v);
    if (L.den) return PA.fracStr(Math.round(v * L.den), L.den);
    return nfmt(v);
  }
  function init(cfg, ctx) {
    const c = cfg || {}, has = c.top || c.bottom, pre = PRESETS[0];
    const top = line(c.top, pre[1]), bot = line(c.bottom, has ? Object.assign({}, pre[2], { from: top.a * 100, to: top.b * 100 }) : pre[2]);
    const ans = Array.isArray(c.answers) ? c.answers.slice() : c.answer != null ? [c.answer] : [];
    let qi = 0;
    const pairs = (Array.isArray(c.pairs) ? c.pairs : []).filter(p => Array.isArray(p) && p.length >= 2).slice(0, 8).map((p, id) => {
      const o = { id, t: null, b: null, ts: null, bs: null, tq: isQ(p[0]), bq: isQ(p[1]), ta: null, ba: null };
      if (o.tq) o.ta = ans[qi++] != null ? ans[qi - 1] : null; else { o.t = num(p[0]); if (typeof p[0] === 'string' && !/^[\d.,]+$/.test(p[0].trim())) o.ts = p[0]; }
      if (o.bq) o.ba = ans[qi++] != null ? ans[qi - 1] : null; else { o.b = num(p[1]); if (typeof p[1] === 'string' && !/^[\d.,]+$/.test(p[1].trim())) o.bs = p[1]; }
      if (o.tq && o.bq) { o.t = top.a; o.tq = false; }
      if (o.t == null || !fin(o.t)) o.t = fin(o.b) ? other({ top, bot }, 1, o.b) : top.a;
      if (o.b == null || !fin(o.b)) o.b = other({ top, bot }, 0, o.t);
      return o;
    });
    const jumps = (Array.isArray(c.jumps) ? c.jumps : []).filter(j => Array.isArray(j) && fin(num(j[0])) && fin(num(j[1]))).slice(0, 6).map((j, id) => ({ id, a: num(j[0]), b: num(j[1]) }));
    return { top, bot, pairs, jumps, nid: pairs.length, njid: jumps.length, hideL: [false, false], hideT: {}, eq: {}, rule: c.rule ? String(c.rule) : null, write: !!c.write };
  }
  // the rule between the lines: "× 100" (both start at 0), "+ 12" (same steps), else "× 2.2"
  function rule(s) {
    if (s.rule) return s.rule;
    const T = s.top, B = s.bot, r = (B.b - B.a) / (T.b - T.a);
    if (T.a === 0 && B.a === 0) return Math.abs(r - 1) < 1e-9 ? '=' : '× ' + nfmt(round(r, 4));
    if (Math.abs(r - 1) < 1e-9) return (B.a - T.a >= 0 ? '+ ' : '− ') + nfmt(Math.abs(B.a - T.a));
    return '× ' + nfmt(round(r, 4));
  }
  // the pair's two values as shown (a "?" side: its answer or the worked-out value)
  const pv = (s, p, side) => side ? (p.bq && p.ba != null ? p.ba : p.bs != null ? p.bs : p.b) : (p.tq && p.ta != null ? p.ta : p.ts != null ? p.ts : p.t);
  const pq = (p, side) => side ? p.bq : p.tq;
  const qk = (p, side) => 'q' + p.id + (side ? 'b' : 't');
  const eqTxt = (s, p) => `${txt(s.top, pv(s, p, 0))} ${s.top.lab} = ${txt(s.bot, pv(s, p, 1))} ${s.bot.lab}`.replace(/\s+/g, ' ').trim();

  const inv = r => /^×/.test(r) ? r.replace(/^×/, '÷') : /^÷/.test(r) ? r.replace(/^÷/, '×') : /^\+/.test(r) ? r.replace(/^\+/, '−') : /^[−-]/.test(r) ? r.replace(/^[−-]/, '+') : null;
  const sayN = t => String(t).replace(/(\d+)\/(\d+)/g, '$1 over $2');

  const def = {
    key: 'doublenumberline', title: 'Double number line', icon: '📏', place: 'tab', kit: 'Line', ctrlAt: 'under', headH: 0, winId: 'p-dnl', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW, 1240),
    init,
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.hideT = s.hideT || {}; s.hideL = s.hideL || [false, false]; },
    // only the rule: the pairs' "?" are on the picture (tap them there)
    read(ctx) { return [{ k: 'rule', label: 'Rule', val: rule(ctx.s), big: true }]; },
    // what the model shows (tools_touch_test): the numbers written on the lines, the values on show, the jump sizes, the rule
    shows: ctx => (ctx._shows || []).concat(ctx.shown('rule') ? [rule(ctx.s)] : []),
    // an answer that is a pair's value: a "?" there (its answer kept in answers) until Show answer
    hideAnswer(cfg, A) {
      if (!Array.isArray(cfg.pairs)) return cfg;
      const old = Array.isArray(cfg.answers) ? cfg.answers.slice() : cfg.answer != null ? [cfg.answer] : [], ans = []; let qi = 0;
      cfg.pairs = cfg.pairs.map(p => {
        if (!Array.isArray(p)) return p;
        return p.map((v, i) => {
          if (i > 1) return v;
          if (isQ(v)) { ans.push(old[qi] != null ? old[qi] : null); qi++; return v; }
          if (!isQ(p[1 - i]) && A.hit(num(v))) { ans.push(v); return '?'; }
          return v;
        });
      });
      cfg.answers = ans; delete cfg.answer; return cfg;
    },
    pick(ctx) {
      const s = ctx.s, k = ctx.sel && ctx.sel.k; if (!k) return {};
      if (k[0] === 'p') { const p = s.pairs.find(x => 'p' + x.id === k); return p ? { p } : {}; }
      if (k[0] === 'j') { const j = s.jumps.find(x => 'j' + x.id === k); return j ? { j } : {}; }
      return {};
    },
    // the next top number to link (after the last link), its partner a "?"
    nextFree(s) {
      const ts = ticks(s.top), free = ts.filter(t => !s.pairs.some(p => Math.abs(p.t - t) < 1e-9)), last = Math.max(-Infinity, ...s.pairs.map(p => p.t));
      const zero = t => Math.abs(t - s.top.a) < 1e-9 && Math.abs(other(s, 0, t)) < 1e-9 && free.length > 1;
      const list = free.filter(t => !zero(t));
      return list.find(t => t > last + 1e-9) != null ? list.find(t => t > last + 1e-9) : list[0];
    },
    controls(ctx) {
      const s = ctx.s, { p, j } = this.pick(ctx), k = ctx.sel && ctx.sel.k, keep = () => { ctx.sel = { k }; };
      const out = [];
      if (p) {
        const side = p.bq ? 1 : p.tq ? 0 : 1, kq = qk(p, side), hid = pq(p, side) && !ctx.shown(kq);
        out.push({ t: 'step', k: 'pair', label: 'Link at', val: p.t, html: esc(`${txt(s.top, pv(s, p, 0))} ${s.top.lab}`.trim()), min: s.top.a, max: s.top.b,
          inc: () => { keep(); return def.movePair(s, p, 1); }, dec: () => { keep(); return def.movePair(s, p, -1); } });
        out.push(hid ? { t: 'btn', k: 'show', label: 'Show the partner', html: 'Show', ic: 'eye', pri: true, run: () => { keep(); s.rev[kq] = true; } }
          : { t: 'btn', k: 'hide', label: 'Hide the partner (?)', html: 'Hide (?)', ic: 'eyeoff', run: () => { keep(); if (!p.tq && !p.bq) { p.bq = true; p.ba = null; } s.rev[qk(p, p.bq ? 1 : 0)] = false; s.all = false; } });
        out.push({ t: 'btn', k: 'unlink', label: 'Take this link away', html: 'Take away', ic: 'trash', run: () => { s.pairs = s.pairs.filter(x => x !== p); delete s.col['p' + p.id]; ctx.sel = null; } });
      } else if (j) {
        out.push({ t: 'btn', k: 'unjump', label: 'Take the jump away', ic: 'trash', pri: true, run: () => { s.jumps = s.jumps.filter(x => x !== j); delete s.col['j' + j.id]; ctx.sel = null; } });
      } else {
        const nx = this.nextFree(s), full = s.pairs.length >= 8;
        out.push({ t: 'btn', k: 'next', label: 'Link the next number', html: 'Next link', ic: 'plus', dis: full || nx == null, why: full ? 'Up to 8 links' : 'Every number is linked',
          run: () => { const o = def.link(s, 0, nx); if (!o) return false; ctx.sel = { k: 'p' + o.id }; } });
      }
      const cur = `${s.top.lab}|${s.bot.lab}`, jn = s.jumps.length;
      out.push(
        { t: 'seg', k: 'lines', label: 'Lines', val: PRESETS.some(x => x[0] === cur) ? cur : '', opt: true, opts: PRESETS.map(x => [x[0], x[0].replace('|', ', ')]),
          pick: v => { const x = PRESETS.find(y => y[0] === v); if (!x) return false; s.top = line(x[1]); s.bot = line(x[2]); s.pairs = []; s.jumps = []; s.hideT = {}; s.hideL = [false, false]; s.rule = null; s.col = {}; s.rev = {}; s.all = false; ctx.sel = null; } },
        { t: 'btn', k: 'hl0', label: s.hideL[0] ? 'Show the top numbers' : 'Hide the top numbers', ic: s.hideL[0] ? 'eye' : 'eyeoff', opt: true, on: !!s.hideL[0], run: () => { s.hideL[0] = !s.hideL[0]; } },
        { t: 'btn', k: 'hl1', label: s.hideL[1] ? 'Show the bottom numbers' : 'Hide the bottom numbers', ic: s.hideL[1] ? 'eye' : 'eyeoff', opt: true, on: !!s.hideL[1], run: () => { s.hideL[1] = !s.hideL[1]; } },
        { t: 'btn', k: 'jl', label: s.jhide ? 'Show the jump sizes' : 'Hide the jump sizes', ic: s.jhide ? 'eye' : 'eyeoff', opt: true, on: !!s.jhide, dis: !jn, why: 'Drag from one number to another for a jump', run: () => { s.jhide = !s.jhide; } },
        { t: 'btn', k: 'clear', label: 'Take away the links and jumps', ic: 'trash', opt: true, dis: !s.pairs.length && !jn, why: 'There are no links or jumps', run: () => { s.pairs = []; s.jumps = []; ctx.sel = null; } });
      return out;
    },
    // move pair p to the next (d 1) or last (d -1) top tick that has no link (false = nowhere to go)
    movePair(s, p, d) {
      const ts = ticks(s.top), list = d > 0 ? ts.filter(t => t > p.t + 1e-9) : ts.filter(t => t < p.t - 1e-9).reverse();
      const to = list.find(t => !s.pairs.some(o => o !== p && Math.abs(o.t - t) < 1e-9)); if (to == null) return false;
      def.putPair(s, p, 0, to, true);
    },
    // Show steps: the rule, then each "?" worked out with it
    // Show steps: a link we know, lit, gives the rule; then each link with a "?", lit, worked out with the rule
    steps(ctx) {
      const s = ctx.s, r = rule(s), qs = s.pairs.filter(p => p.tq || p.bq); if (!qs.length) return [];
      const T = s.top, B = s.bot, ok = /^[×÷+−-]/.test(r), link = p => [`[data-pair="${p.id}"]`, `[data-pv="${p.id}_0"]`, `[data-pv="${p.id}_1"]`];
      const known = s.pairs.find(p => !p.tq && !p.bq && !(Math.abs(p.t - T.a) < 1e-9 && Math.abs(p.b - B.a) < 1e-9)) || s.pairs.find(p => !p.tq && !p.bq);
      const kt = known ? `${txt(T, pv(s, known, 0))} ${T.lab} = ${txt(B, pv(s, known, 1))} ${B.lab}`.replace(/\s+/g, ' ').trim() : '';
      const out = [known ? { say: ok ? `${kt}. ${txt(T, pv(s, known, 0))} ${r} = ${txt(B, pv(s, known, 1))}: the rule is ${r}` : `${kt}: the rule is ${T.lab || 'top'} ${r} = ${B.lab || 'bottom'}`, hi: link(known), run: S => { S.rev.rule = true; } }
        : { say: `The rule: ${T.lab || 'top'} ${r} = ${B.lab || 'bottom'}`, hi: '[data-line]', run: S => { S.rev.rule = true; } }];
      qs.slice(0, 9).forEach(p => {
        const a = txt(T, pv(s, p, 0)), b = txt(B, pv(s, p, 1)), k = qk(p, p.bq ? 1 : 0);
        const say = !ok ? `${a} ${T.lab} = ${b} ${B.lab}` : p.bq ? `${a} ${r} = ${b}, so ${a} ${T.lab} = ${b} ${B.lab}` : `${b} ${inv(r)} = ${a}, so ${b} ${B.lab} = ${a} ${T.lab}`;
        out.push({ say: say.replace(/\s+/g, ' ').trim(), hi: link(p), run: S => { S.rev[k] = true; } });
      });
      return out;
    },
    // put pair p's side value at n (false = refused)
    putPair(s, p, side, n, dec) {
      const L = side ? s.bot : s.top; if (!(n >= L.a - 1e-9 && n <= L.b + 1e-9)) return false;
      if (!dec && !Number.isInteger(round(n, 6))) return false;
      if (side) { p.b = n; p.bs = null; p.ba = null; p.t = other(s, 1, n); p.ts = null; p.ta = null; }
      else { p.t = n; p.ts = null; p.ta = null; p.b = other(s, 0, n); p.bs = null; p.ba = null; }
    },
    summary: ctx => { const s = ctx.s; return { top: s.top, bottom: s.bot, pairs: s.pairs.map(p => [pv(s, p, 0), pv(s, p, 1), p.tq ? 'top?' : p.bq ? 'bottom?' : '']), jumps: s.jumps.map(j => [j.a, j.b]), rule: rule(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // with the answer on show: each link as an equation (1 m = 100 cm)
    note(ctx) {
      const s = ctx.s; if (!s.all || !s.pairs.length) return '';
      return '<span class="pa-eqs">' + s.pairs.map(p => `<b>${PA.fhtml(eqTxt(s, p))}</b>`).join('<span class="pa-sep">·</span>') + '</span>';
    },
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, { TY, BY, H } = ctx._g = geo(s, ctx.room ? ctx.room() : null), SH = ctx._shows = [];
      let g = '';
      const LS = [s.top, s.bot], LY = [TY, BY], dir = [-1, 1];
      const used = [new Set(), new Set()];           // tick labels a pair label covers
      s.pairs.forEach(p => [0, 1].forEach(side => { const L = LS[side], x = X(L, side ? p.b : p.t); ticks(L).forEach((t, i) => { if (Math.abs(X(L, t) - x) < 1) used[side].add(i); }); }));
      // the lines, ticks and numbers
      LS.forEach((L, side) => {
        const y = LY[side], d = dir[side], ts = ticks(L), gapPx = (X1 - X0) / Math.max(1, ts.length - 1), fs = 32;
        const wMax = Math.max(...ts.map(t => String(txt(L, t)).length)) * fs * 0.5 + 18, every = Math.max(1, Math.ceil(wMax / gapPx));
        const c = s.col['L' + side];
        g += `<g data-line="${side}"><rect class="pa-hit${s.hideL[side] ? ' hi' : ''}" x="8" y="${y - 44}" width="${X0 - 24}" height="88" rx="14"/>` + def.unitLab((X0 - 16) / 2 + 4, y, L.lab || (side ? 'bottom' : 'top'), X0 - 30) + '</g>';
        g += `<line class="nl-line" pointer-events="none" x1="${X0 - 14}" x2="${X1 + 14}" y1="${y}" y2="${y}"${c ? ` style="stroke:${c}"` : ''}/>`;
        ts.forEach((t, i) => {
          const x = X(L, t), major = i % every === 0 || i === ts.length - 1, tk = 't' + side + '_' + i, tc = s.col[tk];
          g += `<line class="nl-tick" pointer-events="none" x1="${x}" x2="${x}" y1="${y - (major ? 16 : 10)}" y2="${y + (major ? 16 : 10)}" stroke-width="${major ? 4 : 2.5}"/>`;
          const show = major && !used[side].has(i) && !s.hideL[side] && !s.hideT[tk] && !(i === ts.length - 1 && i % every && ts.length - 1 - Math.floor((ts.length - 1) / every) * every < every * 0.6 && (ts.length - 1) % every);
          if (show) SH.push(String(txt(L, t)));
          g += `<g data-tick="${side}_${i}"><rect class="pa-hit" x="${x - Math.min(gapPx, 84) / 2}" y="${side ? y - 30 : y - 84}" width="${Math.min(gapPx, 84)}" height="114" rx="10"/>` +
            (show ? PA.label(x, y + d * 48, txt(L, t), fs, 'pa-tl', Math.max(gapPx * every - 8, 40)) : '') + '</g>';
          if (tc) g += `<circle cx="${x}" cy="${y}" r="10" style="fill:${tc}" pointer-events="none"/>`;
        });
      });
      // jumps: the same jump on both lines (top above its numbers, bottom below its numbers); heads exactly at the ends
      s.jumps.forEach(j => {
        const c = s.col['j' + j.id];
        [0, 1].forEach(side => {
          const L = LS[side], a = side ? other(s, 0, j.a) : j.a, b = side ? other(s, 0, j.b) : j.b, x1 = X(L, a), x2 = X(L, b), y = LY[side] + dir[side] * 82;
          const bend = (x2 > x1 ? 1 : -1) * dir[side] * -1 * Math.min(70, Math.abs(x2 - x1) * 0.45 + 18);
          g += `<g data-jump="${j.id}"${sel.k === 'j' + j.id ? ' class="sel"' : ''}>` + W2.arrow(x1, y, x2, y, { bend: side ? -bend : bend, c, w: 5, head: 20, cls: sel.k === 'j' + j.id ? 'hi' : '' });
          const m = W2.arrowMid(x1, y, x2, y, side ? -bend : bend), d = round(b - a, 6), lt = (d < 0 ? '− ' : '+ ') + txt(L, Math.abs(d));
          if (!s.jhide) { SH.push(lt); g += `<rect class="pa-jl" x="${m[0] - 56}" y="${m[1] + dir[side] * 22 - 20}" width="112" height="40" rx="10"/>` + PA.label(m[0], m[1] + dir[side] * 22, lt, 26, 'pa-jt', 104); }
          g += `<rect class="pa-hit" x="${Math.min(x1, x2) + 8}" y="${side ? y : y - 90}" width="${Math.max(30, Math.abs(x2 - x1) - 16)}" height="90"/></g>`;
        });
      });
      // pairs: a dashed link and both values (a "?" box until shown)
      s.pairs.forEach(p => {
        const x1 = X(s.top, p.t), x2 = X(s.bot, p.b), c = s.col['p' + p.id], on = sel.k === 'p' + p.id;
        g += `<g data-pair="${p.id}"><line class="pa-link${on ? ' hi' : ''}" x1="${x1}" x2="${x2}" y1="${TY + 12}" y2="${BY - 12}"${c ? ` style="stroke:${c}"` : ''}/>` +
          `<polygon class="pa-hit" points="${x1 - 26},${TY + 18} ${x1 + 26},${TY + 18} ${x2 + 26},${BY - 18} ${x2 - 26},${BY - 18}"/>` +
          `<circle class="pa-dot" cx="${x1}" cy="${TY}" r="11"${c ? ` style="fill:${c}"` : ''}/><circle class="pa-dot" cx="${x2}" cy="${BY}" r="11"${c ? ` style="fill:${c}"` : ''}/></g>`;
        [0, 1].forEach(side => {
          const L = LS[side], x = side ? x2 : x1, out = !onTk(L, side ? p.b : p.t), y = LY[side] + dir[side] * (out ? 106 : 50), k = qk(p, side), q = pq(p, side), hid = q && !ctx.shown(k);
          // out past the tick numbers: a dashed lead from the box down (up) to its dot on the line, between the numbers
          if (out) g += `<line class="pa-link" pointer-events="none" x1="${x}" x2="${x}" y1="${y - dir[side] * 30}" y2="${LY[side] + dir[side] * 12}"${s.col['p' + p.id] ? ` style="stroke:${s.col['p' + p.id]}"` : ''}/>`;
          const t = String(txt(L, pv(s, p, side))), w = Math.min(260, Math.max(76, t.replace(/\d+\/\d+/, 'xx').length * 19 + 28)), xc = clamp(x, w / 2 + 6, W - w / 2 - 6);
          if (!hid) SH.push(t);
          g += `<g data-pv="${p.id}_${side}">` + (hid ? `<rect class="qbox" x="${x - 40}" y="${y - 30}" width="80" height="60" rx="12"/>` + `<text x="${x}" y="${y + 2}" font-size="36" text-anchor="middle" dominant-baseline="middle" class="qtxt">?</text>`
            : `<rect class="pa-pv${q ? ' ans' : ''}${on ? ' hi' : ''}" x="${xc - w / 2}" y="${y - 28}" width="${w}" height="56" rx="12"${c ? ` style="stroke:${c}"` : ''}/>` + PA.label(xc, y + 1, t, 32, q ? 'atxt' : 'pa-pt', w - 14)) + '</g>';
        });
      });
      if (ctx.tmp) { const L = LS[ctx.tmp.side], y = LY[ctx.tmp.side] + dir[ctx.tmp.side] * 82; g += `<path class="pa-ghost" d="M${X(L, ctx.tmp.a)} ${y} L${ctx.tmp.x} ${y}"/>`; }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Double number line: ${esc(s.top.lab)} and ${esc(s.bot.lab)}">${g}</svg>`;
      // colors on tick labels
      v.box.querySelectorAll('[data-tick]').forEach(el => { const c = s.col['t' + el.dataset.tick]; if (c) el.querySelectorAll('text').forEach(t => { t.style.fill = c; }); });
      size(ctx, W, H);
    },
    parts: '[data-tick], [data-pair], [data-pv], [data-jump], [data-line]',
    part(ctx, el) {
      const c = el.closest && el.closest('.wyt [data-tick], .wyt [data-pair], .wyt [data-pv], .wyt [data-jump], .wyt [data-line]'); if (!c) return null;
      if (c.dataset.tick) return 't' + c.dataset.tick; if (c.dataset.pair) return 'p' + c.dataset.pair; if (c.dataset.pv) return 'p' + c.dataset.pv.split('_')[0];
      if (c.dataset.jump) return 'j' + c.dataset.jump; return 'L' + c.dataset.line;
    },
    partLabel(ctx, el) {
      const s = ctx.s, id = def.part(ctx, el) || '';
      if (id[0] === 't') { const [sd, i] = id.slice(1).split('_').map(Number), L = sd ? s.bot : s.top; return sayN(`${txt(L, ticks(L)[i])} ${L.lab}`); }
      if (id[0] === 'p') { const p = s.pairs.find(x => x.id === +id.slice(1)); return p ? 'Link at ' + sayN(txt(s.top, pv(s, p, 0))) + ' ' + s.top.lab : 'Link'; }
      if (id[0] === 'j') return 'Jump'; return (id === 'L0' ? s.top.lab : s.bot.lab) + ' line';
    },
    // a unit name at the left: one line, or two when long ("24-hour / clock"), never under 22 units
    unitLab(x, y, t, w) {
      const one = W1.fitSize(t, w, 32);
      if (one >= 24 || !/\s/.test(t)) return PA.label(x, y, t, Math.max(one, 22), 'pa-unit');
      const ws = t.split(/\s+/); let best = 1, bd = 1e9;
      for (let i = 1; i < ws.length; i++) { const d = Math.abs(ws.slice(0, i).join(' ').length - ws.slice(i).join(' ').length); if (d < bd) { bd = d; best = i; } }
      const a = ws.slice(0, best).join(' '), b = ws.slice(best).join(' '), fs = Math.max(22, Math.min(W1.fitSize(a, w, 32), W1.fitSize(b, w, 32)));
      return PA.label(x, y - fs * 0.6, a, fs, 'pa-unit') + PA.label(x, y + fs * 0.6, b, fs, 'pa-unit');
    },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // add a pair at a tick value (side 0 top / 1 bottom): the partner is a "?" to tap
    link(s, side, v) {
      if (v == null || s.pairs.some(p => Math.abs((side ? p.b : p.t) - v) < 1e-9)) return false;
      if (s.pairs.length >= 8) return false;
      const o = { id: s.nid++, t: side ? other(s, 1, v) : v, b: side ? v : other(s, 0, v), ts: null, bs: null, tq: !!side, bq: !side, ta: null, ba: null };
      s.pairs.push(o); return o;
    },
    addJump(s, a, b) { if (Math.abs(a - b) < 1e-9 || s.jumps.length >= 6) return false; s.jumps.push({ id: s.njid++, a, b }); },
    // a tap acts at once (no pop-up): a "?" shows (a shown answer hides again), a number links, a link or jump is picked,
    // a unit hides or shows its line's numbers
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, q = el.closest && el.closest('[data-pv]');
      if (q) {
        const [id, side] = q.dataset.pv.split('_').map(Number), p = s.pairs.find(x => x.id === id); if (!p) return;
        const k = qk(p, side);
        if (pq(p, side)) return ctx.act(() => { if (ctx.shown(k)) { s.rev[k] = false; s.all = false; } else s.rev[k] = true; ctx.sel = { k: 'p' + id }; });
        ctx.sel = { k: 'p' + id }; return ctx.draw();
      }
      const pe = el.closest && el.closest('[data-pair]'); if (pe) { ctx.sel = { k: 'p' + pe.dataset.pair }; return ctx.draw(); }
      const j = el.closest && el.closest('[data-jump]'); if (j) { ctx.sel = { k: 'j' + j.dataset.jump }; return ctx.draw(); }
      const t = el.closest && el.closest('[data-tick]');
      if (t) {
        const [side, i] = t.dataset.tick.split('_').map(Number), L = side ? s.bot : s.top, v = ticks(L)[i];
        const had = s.pairs.find(p => Math.abs((side ? p.b : p.t) - v) < 1e-9); if (had) { ctx.sel = { k: 'p' + had.id }; return ctx.draw(); }
        if (s.pairs.length >= 8) return ctx.toast('Up to 8 links');
        return ctx.act(() => { const o = def.link(s, side, v); if (!o) return false; ctx.sel = { k: 'p' + o.id }; });
      }
      const l = el.closest && el.closest('[data-line]'); if (l) { const side = +l.dataset.line; return ctx.act(() => { s.hideL[side] = !s.hideL[side]; }); }
      if (ctx.sel) { ctx.sel = null; ctx.draw(); }
    },
    nearTick(s, side, x) { const L = side ? s.bot : s.top, ts = ticks(L); let best = 0; ts.forEach((t, i) => { if (Math.abs(X(L, t) - x) < Math.abs(X(L, ts[best]) - x)) best = i; }); return ts[best]; },
    mount(ctx) {
      // drag from a number to another on the same line: a jump on both lines
      PA.drag(ctx, '[data-tick], [data-pv]', {
        start: el => {
          if (el.dataset.pv) { const [id, side] = el.dataset.pv.split('_').map(Number), p = ctx.s.pairs.find(x => x.id === id); return p ? { side, a: def.nearTick(ctx.s, side, X(side ? ctx.s.bot : ctx.s.top, side ? p.b : p.t)) } : null; }
          const [side, i] = el.dataset.tick.split('_').map(Number), L = side ? ctx.s.bot : ctx.s.top; return { side, a: ticks(L)[i] };
        },
        move: (st, p) => { ctx.tmp = { side: st.side, a: st.a, x: clamp(p[0], X0, X1) }; ctx.draw(); },
        end: (st, p) => {
          ctx.tmp = null; if (!p) return ctx.draw();
          const b = def.nearTick(ctx.s, st.side, p[0]), toTop = v => st.side ? other(ctx.s, 1, v) : v;
          if (Math.abs(b - st.a) < 1e-9) return ctx.draw();
          ctx.act(() => def.addJump(ctx.s, toTop(st.a), toTop(b)));
          ctx.toast(sayN(`Jump of ${txt(st.side ? ctx.s.bot : ctx.s.top, Math.abs(round(b - st.a, 6)))} ${(st.side ? ctx.s.bot : ctx.s.top).lab} on both lines`));
        },
      });
      W1.gestures(ctx, { noRing: () => true });
    },
    tickC(ctx, side, i) { const L = side ? ctx.s.bot : ctx.s.top, ts = ticks(L), G = ctx._g || geo(ctx.s); i = clamp(i, 0, ts.length - 1); return P2S(ctx, X(L, ts[i]), side ? G.BY + 44 : G.TY - 44); },
    pairC(ctx, id, side) { const p = ctx.s.pairs.find(x => x.id === id) || ctx.s.pairs[0], G = ctx._g || geo(ctx.s); if (!p) return null; return P2S(ctx, side ? X(ctx.s.bot, p.b) : X(ctx.s.top, p.t), side == null ? (G.TY + G.BY) / 2 : side ? G.BY + 50 : G.TY - 50); },
    lineC(ctx, side) { const G = ctx._g || geo(ctx.s); return P2S(ctx, (X0 - 16) / 2 + 4, side ? G.BY : G.TY); },
    help: [
      { demo: 'tap', say: 'Tap a number on a line. Its partner on the other line shows as ?.', show: ctx => ({ tap: true, pts: [def.tickC(ctx, 0, 1)] }) },
      { demo: 'tap', say: 'Tap a ? to see the matching number.', show: ctx => ({ tap: true, pts: [def.pairC(ctx, (ctx.s.pairs.find(p => p.tq || p.bq) || ctx.s.pairs[0] || {}).id, 1) || def.tickC(ctx, 1, 1)] }) },
      { demo: 'step', say: 'Tap a link, then move it with Link at − and + under the picture.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="pair"][data-cd="1"]') || elC(ctx, '[data-cc="next"]')] }) },
      { demo: 'jump', say: 'Drag from one number to the next. The jump shows on both lines.', show: ctx => ({ pts: [def.tickC(ctx, 0, 0), def.tickC(ctx, 0, 1)] }) },
      { demo: 'field', say: 'Tap the Rule ? to see how the lines match.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="rule"]')] }) },
      { demo: 'tap', say: 'Tap a unit, like cm, to hide its numbers. The gear changes the lines.', show: ctx => ({ tap: true, pts: [def.lineC(ctx, 1)] }) },
    ],
    tips: ['Start with the link at 1: "1 meter is 100 centimeters." Then tap Next link for 2, 3 ... before showing the rule.',
      'Hide the bottom numbers (tap its unit) and let students say each partner before you tap the ?.',
      'Draw the same jump on both lines: one jump on top matches one jump below (× 100 becomes visible).',
      'Ask "which line has more?" to settle multiply or divide: the smaller unit always has the bigger number.'],
    coach: [
      { at: ctx => { const G = ctx._g || geo(ctx.s); return R2S(ctx, X0 - 20, G.TY - 84, 120, 110); }, say: 'Tap a number to link it to the other line.', side: 'below' },
      { at: ctx => { const G = ctx._g || geo(ctx.s); return R2S(ctx, X0, G.BY - 30, X1 - X0, 120); }, say: 'Drag from number to number to draw a jump on both lines.', side: 'above' },
      HELPBTN],
    ticks, X, other, rule,
  };
  TK.define(def);
})();
