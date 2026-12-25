/* Kit tool: barmodel (Bar model, tape diagram) and bar (its part-whole preset). Keys and setup keys as before:
   { k: 'barmodel', mode: 'partwhole' | 'compare' | 'equal' | 'share' | 'group', whole, parts, labels, bars: [{ label, value }],
     a, b (compare), diff, total, groups, each, unit, answer, answers, label }, { k: 'bar', parts: [41, 19], whole? }.
   Any value may be "?" (worked out from the others, or answers[i] / answer, in the old order). Units: words ("pencils"),
   lengths and masses ("1 kg 100 g" shows as written), money in QR / dh. No mode = part-whole (as the old tool).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Tap a part to pick it (tap a "?" to show it); drag
   a part's (or a bar's) right end = resize (whole numbers). Under the picture, for the picked part: its value − / + (hold
   to go faster), Hide it (?) / Show it; behind the gear: Model (Part-whole | Compare | Equal groups | Share | Group), Split
   this part in 2 / in 3, Add a part. Show steps: how each "?" is worked out (6 + 4 = 10, 10 − 6 = 4). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const { isQ, num, fin, sum, fmtU, pick } = W1;
  const DEF = {
    partwhole: { whole: 10, parts: [6, '?'] },
    compare: { bars: [{ label: 'A', value: 12 }, { label: 'B', value: 7 }], diff: '?' },
    equal: { groups: 3, each: 4, total: '?' }, share: { total: 12, groups: 3, each: '?' }, group: { total: 12, each: 4, groups: '?' },
  };
  const MODES = [['partwhole', 'Part-whole'], ['compare', 'Compare'], ['equal', 'Equal groups'], ['share', 'Share'], ['group', 'Group']];
  // the bars grow taller to fill a tall room (fluid): s._bh is the bar height draw picks for the room's shape
  const X = 24, BW = 1000, W = 1048, LW = 180, T = 12, BH0 = 92;
  const clone = o => JSON.parse(JSON.stringify(o));

  // every value of the model: { k, label, v (shown), q (a "?"), set(n) }
  function solve(s) {
    const m = s.m, st = s.st, out = [];
    if (s.mode === 'partwhole') {
      const S = W1.solvePW(m.whole, m.parts, st);
      out.push({ k: 'w', label: 'Whole', v: S.whole.v, q: S.whole.q, set: n => { m.whole = n; } });
      S.parts.forEach((p, i) => out.push({ k: 'p' + i, label: m.labels && m.labels[i] != null ? String(m.labels[i]) : 'Part ' + (i + 1), v: p.v, q: p.q, set: n => { m.parts[i] = n; } }));
    } else if (s.mode === 'compare') {
      const bars = m.bars, bq = bars.map(x => isQ(x.value)), dq = isQ(m.diff), hasD = m.diff !== undefined && m.diff !== null && bars.length >= 2;
      const nq = bq.filter(Boolean).length + (dq && hasD ? 1 : 0), vals = bars.map(x => num(x.value)), dn = num(m.diff);
      let i = 0;
      const sv = bars.map((x, j) => { if (!bq[j]) return x.value; let c = NaN; if (bars.length >= 2 && j < 2 && fin(dn) && fin(vals[1 - j])) c = j === 0 ? vals[1] + dn : vals[0] - dn; return pick(st, i++, c, nq); });
      const L = sv.map(num);
      bars.forEach((x, j) => out.push({ k: 'b' + j, label: x.label != null ? String(x.label) : 'Bar ' + (j + 1), v: sv[j], q: bq[j], set: n => { x.value = n; } }));
      if (hasD) out.push({ k: 'd', label: 'Difference', v: dq ? pick(st, i++, fin(L[0]) && fin(L[1]) ? Math.abs(L[0] - L[1]) : NaN, nq) : m.diff, q: dq, set: n => { m.diff = n; } });
    } else {
      const tq = isQ(m.total), gq = isQ(m.groups), eq = isQ(m.each), nq = (tq ? 1 : 0) + (gq ? 1 : 0) + (eq ? 1 : 0), tn = num(m.total), gn = num(m.groups), en = num(m.each);
      let i = 0;
      const T0 = tq ? pick(st, i++, fin(gn) && fin(en) ? gn * en : NaN, nq) : m.total;
      const G0 = gq ? pick(st, i++, fin(tn) && fin(en) && en ? tn / en : NaN, nq) : m.groups;
      const E0 = eq ? pick(st, i++, fin(tn) && fin(gn) && gn ? tn / gn : NaN, nq) : m.each;
      out.push({ k: 't', label: 'Total', v: T0, q: tq, set: n => { m.total = n; } }, { k: 'g', label: s.mode === 'group' ? 'Groups' : s.mode === 'share' ? 'Shared by' : 'Groups', v: G0, q: gq, set: n => { m.groups = n; } },
        { k: 'e', label: s.mode === 'share' ? 'Each gets' : 'In each', v: E0, q: eq, set: n => { m.each = n; } });
    }
    return out;
  }
  const item = (s, k) => solve(s).find(x => x.k === k);
  // a bar's label is a name ("Huda", "Bar A"), not its number ("13"): only a name is written on the left (design review 12 Dec)
  const isName = l => { l = String(l == null ? '' : l).trim(); return !!l && !/^[\d.,\s]+$/.test(l); };
  const txt = (s, v) => typeof v === 'number' ? fmtU(v, s.unit) : String(v == null ? '' : v);
  // the number of parts is a count: "2 shares", never "QR 2 shares"
  const txtOf = (s, x, v = x.v) => txt(x.k === 'g' ? { unit: '' } : s, v);
  const len = v => { const n = num(v); if (fin(n)) return n; const m = String(v || '').match(/(\d+(?:\.\d+)?)\s*kg(?:\s+(\d+)\s*g)?|(\d+(?:\.\d+)?)\s*g\b/); return m ? (m[1] ? +m[1] * 1000 + (+m[2] || 0) : +m[3]) : NaN; };

  // the drawing: rects for every part, by key, in drawing units
  function layout(s) {
    const it = solve(s), R = {}, extra = {}, bh = s._bh || BH0, gp = Math.round(bh * 0.18), y2 = T + bh + gp;
    let H = 0;
    if (s.mode === 'partwhole') {
      const ps = it.filter(x => x.k[0] === 'p'), kn = ps.filter(p => fin(len(p.v)) && len(p.v) > 0).map(p => len(p.v));
      const wv = len(it[0].v), fill = kn.length ? sum(kn) / kn.length : 1;
      const ws = W1.fitW(ps.map(p => fin(len(p.v)) && len(p.v) > 0 ? len(p.v) : fill), BW, 80);
      R.w = [X, T, BW, bh];
      let x = X; ps.forEach((p, i) => { R[p.k] = [x, y2, ws[i], bh]; x += ws[i]; });
      extra.unitPx = fin(wv) && wv > 0 ? BW / wv : (kn.length ? BW / sum(ps.map((p, i) => ws[i] / BW * 1)) : 0);
      extra.scale = sum(ps.map(p => fin(len(p.v)) ? len(p.v) : 0)) || 1;
      extra.ly = y2 + bh + 30; H = y2 + bh + (s.m.labels ? 58 : 4);
    } else if (s.mode === 'compare') {
      // the names column only when a bar has a name (a bar named by its number shows the number once, in the bar)
      const bs = it.filter(x => x.k[0] === 'b'), lw = bs.some(b => isName(b.label)) ? LW : X, L = bs.map(b => len(b.v)), known = L.filter(fin), mx = Math.max(1, ...known), AW = W - lw - 40;
      const st = bh + Math.round(bh * 0.28);
      bs.forEach((b, j) => { const l = fin(L[j]) && L[j] > 0 ? L[j] : mx * 0.6; R[b.k] = [lw, T + j * st, Math.max(70, l / mx * AW), bh]; });
      extra.mx = mx; extra.AW = AW; extra.lw = lw;
      const d = it.find(x => x.k === 'd');
      if (d && R.b0 && R.b1) {
        const a = R.b0, b = R.b1, short = a[2] < b[2] ? a : b, long = a[2] < b[2] ? b : a;
        if (long[2] - short[2] > 4) R.d = [lw + short[2], short[1], long[2] - short[2], bh];
        extra.long = long;
      }
      H = T + bs.length * st - Math.round(bh * 0.28) + 4;
    } else {
      const g = it.find(x => x.k === 'g'), e = it.find(x => x.k === 'e');
      let n = Math.round(num(g.v)); if (!fin(n) || n < 1) n = 4; n = Math.min(n, 60);
      R.t = [X, T, BW, bh]; extra.n = n;
      if (g.q && !(s.rev.g || s.all || s.gsh)) { R.e0 = [X, y2, BW / n, bh]; R.rest = [X + BW / n, y2, BW - BW / n, bh]; }
      else for (let k = 0; k < n; k++) R['e' + k] = [X + k * BW / n, y2, BW / n, bh];
      extra.e = e; extra.by = y2 + bh + 12; H = extra.by + 88;
    }
    if (W1.unitWord(s.unit) && !it.some(x => typeof x.v === 'string' && /[a-z]/i.test(x.v))) H += 40;
    return { it, R, H: H + 8, extra };
  }

  /* Show me (M18, Tim 11 Dec; rebuilt 22 Dec): the problem worked on the bar, one move a step, with the problem's own
     numbers. This file reads the set-up and the problem's words and checks them; tk/barmodel_show.js draws and animates the
     plan: build the bar from the story, choose the sign from what is missing, then work it out. Anything that does not fit
     the problem: null (Try it only). */
  const near = (a, b) => fin(a) && fin(b) && Math.abs(a - b) < 1e-6 * Math.max(1, Math.abs(b));
  const rnd = v => Math.round(v * 1e6) / 1e6;
  // every number a text writes ("1,353", "0.5"); a header's "4-digit" and a unit fraction's 1 ("1/3 of") are not numbers it gives
  const numsOf = t => { const out = []; String(t || '').replace(/(\d+\.\d\d)(?=\d+\.\d\d)/g, '$1 ').replace(/\d+-digit/gi, ' ').replace(/(?<![\d.,])1\s*\/\s*(?=\d)/g, ' ').replace(/\d+(?:,\d{3})*(?:\.\d+)?/g, m => { const v = +m.replace(/,/g, ''); if (isFinite(v)) out.push(v); return m; }); return out; };
  const FRW = { half: 2, halves: 2, third: 3, thirds: 3, fourth: 4, fourths: 4, quarter: 4, quarters: 4, fifth: 5, fifths: 5, sixth: 6, sixths: 6, eighth: 8, eighths: 8, tenth: 10, tenths: 10 };
  // "3/4 of 12", "3 fourths of 12", "30% of 60": how many of the n equal parts are asked for ({ a, pct }); null = not a fraction
  function fracOf(text, n) {
    const out = [];
    text.replace(/(?<![\d.,/])(\d+)\s*\/\s*(\d+)(?![\d/])/g, (m, a, b) => { if (+b === n && +a < n) out.push({ a: +a }); return m; });
    text.replace(/\b(\d+|one|two|three|a)[\s-]+(halves|half|thirds?|fourths?|quarters?|fifths?|sixths?|eighths?|tenths?)\b/gi, (m, a, w) => { const k = { one: 1, a: 1, two: 2, three: 3 }[a.toLowerCase()] || +a; if (FRW[w.toLowerCase()] === n && k < n) out.push({ a: k }); return m; });
    text.replace(/(?<![\d.,])(\d+(?:\.\d+)?)\s*%/g, (m, p) => { const k = rnd(+p * n / 100); if (Number.isInteger(k) && k >= 1 && k < n) out.push({ a: k, pct: +p }); return m; });
    if (!out.length && n === 2 && /\bhalf of\b/i.test(text)) out.push({ a: 1 });
    return out;
  }
  // a bar's name for the words ("Huda"); none when the bar is named by its number ("40")
  const barName = b => { const l = String(b.label || '').trim(); return l && !/^(QR|\$)?\s*[\d.,]+(\s*(and\s*)?\d*\s*(cm|mm|m|km|g|kg|ml|l|dh|c|¢|°)\b)*$/i.test(l) && !/^Bar \d+$/.test(l) ? l[0].toUpperCase() + l.slice(1) : null; };
  /* the one value the problem asks for. A set-up can come with every value filled in, or with its answers hidden (raw = the
     set-up before that): each value is tried as the "?", best first: one that is an answer, that the problem's words do not
     give, with the other values given. Returns set-ups with one "?" */
  function asks(raw, text, ans) {
    const ns = numsOf(text), c0 = Object.assign({}, raw); delete c0.raw;
    if (c0.mode === 'group' && !isQ(c0.groups) && fracOf(text, num(c0.groups)).length) c0.mode = 'share';      // "1 fourth of 20" is a share
    const mode = DEF[c0.mode] ? c0.mode : 'partwhole';
    if (mode === 'compare') return [c0];
    if (mode === 'partwhole' && c0.whole == null && Array.isArray(c0.parts) && c0.parts.every(p => fin(num(p)))) c0.whole = sum(c0.parts.map(num));
    const at = mode === 'partwhole' ? ['whole'].concat((Array.isArray(c0.parts) ? c0.parts : []).map((_, i) => i)) : mode === 'equal' ? ['total', 'groups', 'each'] : mode === 'share' ? ['each', 'groups', 'total'] : ['groups', 'each', 'total'];
    const get = k => typeof k === 'number' ? c0.parts[k] : c0[k], put = k => { const c = Object.assign({}, c0); if (typeof k === 'number') { c.parts = c0.parts.slice(); c.parts[k] = '?'; } else c[k] = '?'; return c; };
    // the "?" of the set-up is a number the problem gives, and another value is the one asked for ("7 is half of __")
    const qs = at.filter(k => isQ(get(k))), A0 = num(c0.answer);
    if (qs.length === 1 && fin(A0) && ans.length && (!ans.some(a => near(a, A0)) || at.some(k => k !== qs[0] && near(ans[ans.length - 1], num(get(k))) && !near(A0, num(get(k))))) && ns.some(n => near(n, A0)) && at.some(k => k !== qs[0] && ans.some(a => near(a, num(get(k)))))) { if (typeof qs[0] === 'number') { c0.parts = c0.parts.slice(); c0.parts[qs[0]] = A0; } else c0[qs[0]] = A0; delete c0.answer; }
    if (at.some(k => isQ(get(k)) || get(k) == null)) return [c0];
    const v = at.map(k => num(get(k))); if (!v.every(fin)) return [c0];
    // the numbers before the last "?" are given: they are not asked for
    const qx = text.lastIndexOf('?'), qn = qx > 0 && numsOf(text.slice(0, qx)).length || 0;
    const first = x => { const i = ns.findIndex(n => near(n, x)); return i < 0 ? 99 : i; }, inA = x => ans.some(a => near(a, x));
    const sc = v.map((x, i) => v.reduce((t, y, j) => t + (j !== i && first(y) === 99 ? 12 : 0), 0) + (first(x) < qn && !(ans.length && near(ans[ans.length - 1], x)) ? 30 : first(x) < 99 ? 5 : 0) + (ans.length && !inA(x) ? 20 : 0) + (ans.length && near(ans[ans.length - 1], x) ? -3 : 0) - (ans.length ? 0 : Math.min(first(x), 20) * 0.2) + i * 0.05);
    return at.map((k, i) => [sc[i], put(k)]).sort((a, b) => a[0] - b[0]).slice(0, 3).map(x => x[1]);
  }
  const WN = { 2: /\b(half|halves|double|twice)\b/i, 3: /\bthirds?\b/i, 4: /\b(fourths?|quarters?)\b/i, 5: /\bfifths?\b/i, 10: /\btenths?\b/i };
  // units a problem can change: how many of the small unit are in one of the big one
  const CONV = [['g', 'kg', 1000, /\bkg\b/i, /\d\s*g\b/], ['mL', 'L', 1000, /\d\s*l\b|lit(?:er|re)s?\b/i, /\bml\b/i], ['m', 'km', 1000, /\bkm\b/i, /\bm\b/], ['cm', 'm', 100, /(?:\d|\b)\s*m\b/, /cm\b/], ['mm', 'cm', 10, /cm\b/, /mm\b/], ['dh', 'QR', 100, /\bQR|riyals?\b/i, /dh\b|dirhams?\b/i], ['inches', 'feet', 12, /\b(ft|feet|foot)\b/i, /\binch(?:es)?\b/i], ['minutes', 'hours', 60, /\bhours?\b|\d\s*h(?![a-z])/i, /\bmin(?:ute)?s?(?![a-z])/i], ['seconds', 'minutes', 60, /\bminutes?\b/i, /\bseconds?\b/i], ['hours', 'day', 24, /\bdays?\b/i, /\bhours?\b/i]];
  // a value the set-up starts from that the problem does not write: how the problem gives it ("15 + 68 = 83", "2 m = 200 cm"); null = no way found
  function howOf(v, text) {
    const q0 = text.replace(/Add or subtract|I (?:Do|need).*$/gi, ' '), q = q0.replace(/\d+(?:\.\d+)?\s*%/g, ' '), pcs = [...q0.matchAll(/(\d+(?:\.\d+)?)\s*%/g)].map(m => +m[1]), ns = numsOf(q).filter((n, i, a) => a.indexOf(n) === i && n > 0), F = n => fmtU(n, '');
    for (const [s, b, k, rb, rs] of CONV) if (rb.test(q) && rs.test(q)) for (const n of ns.concat(1)) if (near(n * k, v) && !near(n, v) && (n !== 1 || ns.includes(1) || v === k)) return `${b === 'QR' ? 'QR ' + F(n) : F(n) + ' ' + b} = ${F(v)} ${s}`;
    // a percent is not an amount: 50% of 20 = 10, never 50 − 40 = 10
    for (const c of pcs) for (const n of ns) if (c < 100 && near(n * c / 100, v)) return `${c}% of ${F(n)} = ${F(v)}`;
    const whole = numsOf(q.split('?')[0]).filter(n => n > 0); if (whole.length > 2 && near(sum(whole), v)) return `${whole.map(F).join(' + ')} = ${F(v)}`;
    const mx = /(\d+)\s*(km|kg|m|L|l)\s*(\d+)\s*(m|g|cm|mL|ml)\b/g; for (let m; (m = mx.exec(q));) { const k = m[2] === 'm' ? 100 : 1000; if (near(+m[1] * k + +m[3], v)) return `${m[0]} = ${F(v)} ${m[4]}`; }
    for (let i = 0; i < ns.length; i++) for (let j = 0; j < ns.length; j++) { if (i === j) continue; const [a, b] = [ns[i], ns[j]];
      if (i < j && near(a + b, v)) return `${F(a)} + ${F(b)} = ${F(v)}`; if (near(a - b, v)) return `${F(a)} − ${F(b)} = ${F(v)}`; if (b > 1 && near(a / b, v)) return `${F(a)} ÷ ${F(b)} = ${F(v)}`; if (i < j && near(a * b, v) && a > 1 && b > 1) return `${F(a)} × ${F(b)} = ${F(v)}`; }
    let fr = null; q.replace(/(?<![\d.,/])(\d+)\s*\/\s*(\d+)(?![\d/])/g, (m, a, b) => { for (const n of ns) if (!fr && +a < +b && n !== +a && n !== +b && near(n * a / b, v)) fr = `${m.replace(/\s/g, '')} of ${F(n)} = ${F(v)}`; return m; }); if (fr) return fr;
    const tm = (q.match(/\b\d{1,2}:\d\d(?!\d)/g) || q.match(/\d{1,2}:\d\d/g) || []), mn = t => +t.split(':')[0] * 60 + +t.split(':')[1]; for (const a of tm) { const m = mn(a), up = (60 - m % 60) % 60, dn = m % 60; if (near(up, v) && a === tm[0]) return `${a} to ${Math.floor(m / 60) + 1}:00 = ${F(v)} min`; if (near(dn, v) && a !== tm[0]) return `${Math.floor(m / 60)}:00 to ${a} = ${F(v)} min`; }
    for (const n in WN) if (WN[n].test(q)) for (const a of ns) if (near(a / n, v)) return `${F(a)} ÷ ${n} = ${F(v)}`;
    const all = numsOf(q); for (let i = 0; i < all.length; i++) { let t = 0; for (let j = i; j < Math.min(all.length, i + 8); j++) { t += all[j]; if (j - i > 1 && near(t, v)) return `${all.slice(i, j + 1).map(F).join(' + ')} = ${F(v)}`; } }
    return null;
  }
  // "3 + 6", "45 − 11": a bar named by a sum
  const sumOf = l => { const m = /^\s*(\d[\d,]*(?:\.\d+)?)\s*([+−-])\s*(\d[\d,]*(?:\.\d+)?)\s*$/.exec(String(l || '')); return m ? { a: num(m[1].replace(/,/g, '')), b: num(m[3].replace(/,/g, '')), op: m[2] === '+' ? '+' : '-' } : null; };
  // the set-up as the bar can work it: a letter is the "?" (x + 3 = 8), and a whole already split to divide it
  // (560 into 400 and 160 for 560 ÷ 4) is that division
  const LET = /^[a-z]$/;
  function ready(L0, text) {
    let x = '', many = 0;
    const go = c => {
      c = Object.assign({}, c); const ps = Array.isArray(c.parts) ? c.parts : [];
      // a gap in a table (5, blank, 10)
      if (c.mode === 'partwhole' && ps.filter(v => v === null).length === 1 && !ps.some(isQ)) { c.parts = ps.map(v => v === null ? '?' : v); return c; }
      // "3 minutes in seconds": 3 groups of 60 with no total set up; "50% of 624" with the number of parts not set
      if (c.mode === 'group' && c.total == null && fin(num(c.groups)) && fin(num(c.each))) return Object.assign(c, { mode: 'equal', total: '?' });
      const pc = /(\d+)\s*%\s+of\b/.exec(text); if (pc && isQ(c.groups) && c.each != null && !isQ(c.each) && 100 % +pc[1] === 0 && near(num(c.total) * +pc[1] / 100, num(c.each))) return Object.assign(c, { mode: 'share', groups: 100 / +pc[1], each: '?' });
      const dv = c.mode === 'partwhole' && ps.length > 1 && fin(num(c.whole)) && new RegExp('(?<![\\d.,])' + fmtU(num(c.whole), '') + '\\s*÷\\s*(\\d+)(?![\\d.,])').exec(text), known = ps.map(num).filter(fin);
      if (dv && +dv[1] > 1 && known.every(v => v < num(c.whole)) && Number.isInteger(num(c.whole) / +dv[1])) return { k: c.k, mode: 'share', total: num(c.whole), groups: +dv[1], each: '?', unit: c.unit };
      const ls = [c.whole, c.each, c.total].concat(ps).filter(v => LET.test(v)), one = new Set(ls).size === 1;
      if (!one) return c;
      x = ls[0];
      // a + a = 140: equal parts
      if (c.mode === 'partwhole' && ps.length > 1 && ps.every(v => v === x)) return { k: c.k, mode: 'share', total: c.whole, groups: ps.length, each: '?', unit: c.unit };
      // 3x + 3 = 21: the equal parts not known are found together, then shared
      if (ls.length > 1) { if (c.mode !== 'partwhole' || LET.test(c.whole) || ps.length - ls.length < 1) { x = ''; return c; } many = ls.length; }
      ['whole', 'each', 'total'].forEach(k => { if (c[k] === x) c[k] = '?'; }); if (ps.length) c.parts = ps.map(v => v === x ? '?' : v);
      if (c.mode === 'equal' && c.each === '?') c.mode = 'share';
      return c;
    };
    const L = go(L0); if (L0.raw) L.raw = go(L0.raw); else delete L.raw;
    return { L, x, many };
  }
  // problems a plain set-up can not say: read from the words
  function special(L, text, ans, P) {
    L = L.raw || L;
    const BS = window.AwsajBarShow, F = v => fmtU(v, ''), n0 = t => num(String(t).replace(/,/g, '')), D = { text, grade: P.grade }, ps = Array.isArray(L.parts) ? L.parts : [], uw = L.unit ? W1.unitWord(L.unit) : '', U = v => uw ? F(v) + (/^[°%]$/.test(uw) ? uw : ' ' + uw) : F(v);
    const has = v => !ans.length || ans.some(a => near(a, v));
    // 6,253 ÷ 4 = 1,563 r 1
    const rm = /^(\d[\d,]*) r (\d+)$/.exec(String(L.answer || '').trim()), g = num(L.groups), t = num(L.total);
    if (L.mode === 'share' && rm && Number.isInteger(g) && Number.isInteger(t) && Math.floor(t / g) === n0(rm[1]) && t % g === +rm[2]) return BS.shareRem(D, t, g, F, U);
    // write the equation, or the expression, of a bar
    const ls = (L.mode === 'partwhole' ? ps : L.mode === 'equal' && LET.test(L.each) ? Array(num(L.groups) || 0).fill(L.each) : []).filter(v => LET.test(v)), cs = L.mode === 'partwhole' ? ps.filter(v => !LET.test(v)).map(num) : [], T = L.mode === 'equal' ? L.total : L.whole;
    if (ls.length && ls.length < 9 && new Set(ls).size === 1 && cs.length < 2 && cs.every(v => v > 0) && (isQ(T) || T == null || fin(num(T))) && /\bwrite\b[^.?]*\b(equation|expression)|\bform\b/i.test(text.replace(/Form equations/g, '')) && !/\b(solve|find)\b/i.test(text) || ls.length > 1 && isQ(T) && new Set(ls).size === 1 && !cs.length && /=/.test(text)) return BS.equation(D, ls[0], ls.length, cs[0] || 0, isQ(T) || T == null ? null : num(T), F);
    // "3y + 4 + 2y", "x, times 3, add 2": the same letters put together, then the numbers
    if (L.mode === 'partwhole' && isQ(L.whole) && L.answer != null || /\bsimplify\b/i.test(text) && L.mode === 'partwhole') {
      const tm = ps.map(v => /^(\d*)([a-z])$/.exec(String(v))), k = tm.filter(Boolean), c = ps.filter((v, i) => !tm[i]).map(num);
      if (k.length && new Set(k.map(m => m[2])).size === 1 && c.length < 2 && c.every(v => v > 0)) { const m = sum(k.map(z => +(z[1] || 1))); if (m > 1 && m < 9) return BS.equation(D, k[0][2], m, c[0] || 0, null, F); }
    }
    // ratios
    const RN = '([A-Za-z]+)', r2 = new RegExp(`${RN} : ${RN}(?: : ${RN})? = (\\d+) : (\\d+)(?: : (\\d+))?`).exec(text), rw = /\bratio\b/i.test(text) && L.mode === 'partwhole' && ps.length < 4 && ps.map(num).every(v => Number.isInteger(v));
    if (r2) {
      const nm = [r2[1], r2[2], r2[3]].filter(Boolean), v = [r2[4], r2[5], r2[6]].filter(Boolean).map(Number), at = w => nm.findIndex(n => n.toLowerCase() === String(w || '').toLowerCase()), mo = /(\d+) more ([a-z]+) than ([a-z]+)/i.exec(text), wt = /find the (?:number of )?([a-z]+)\b/i.exec(text), fw = /fraction (?:that is|of|are) ([a-z]+)/i.exec(text);
      if (nm.length === v.length) {
        if (/fraction/i.test(text)) return BS.ratio(D, nm, v, 'part', { want: fw && at(fw[1]) >= 0 ? at(fw[1]) : null });
        if (mo && nm.length === 2 && at(mo[2]) >= 0 && v[at(mo[2])] > v[1 - at(mo[2])]) return BS.ratio(D, nm, v, 'diff', { d: +mo[1], want: wt && at(wt[1]) >= 0 ? at(wt[1]) : null });
      }
    } else if (rw && /\bwrite\b|=\s*\?/i.test(text)) {
      const q = new RegExp(`${RN} : ${RN}(?: : ${RN})?`).exec(text) || /\bratio of ([A-Za-z]+) to ([A-Za-z]+)(?: to ([A-Za-z]+))?/.exec(text), nm = q && [q[1], q[2], q[3]].filter(Boolean);
      if (nm && nm.length === ps.length) return BS.ratio(D, nm, ps.map(num), 'write');
    }
    const ev = /for every/i.test(text) && /(\d+) ([a-z]+)(?: [a-z]+)? and (\d+) ([a-z]+)/i.exec(text); if (ev && +ev[1] !== +ev[3]) { const q = BS.forEvery(D, [ev[2], ev[4]], [+ev[1], +ev[3]]); if (q) return q; }
    // two unknowns: both together, and how they compare
    const N = '([A-Za-z]+)', tot = /\b([a-z]) \+ ([a-z]) = (\d[\d,]*)/.exec(text) || /\bsum of ([a-z]) and ([a-z]) is (\d[\d,]*)/.exec(text), inAll = /(?:they|there) (?:have|are|has|collect|score|read)\s+(\d[\d,]*) [a-z]+(?: [a-z]+)? ?(?:altogether|in total|in all|\.)/i.exec(text), df = new RegExp('\\b([a-z]) is (\\d[\\d,]*) (more|less|greater) than ([a-z])\\b').exec(text), tm = /\b([a-z]) is (double|twice|(\d+) times) ([a-z])\b/.exec(text), pl = /(\d[\d,]*) more ([a-z]+) than ([a-z]+)/.exec(text), as = /\b([A-Z][a-z]+) has (twice|double|(\d+) times) as many [a-z]+ as ([A-Z][a-z]+)/.exec(text);
    // "983 + 410 or 983 + 510, which is greater?": the set-up is the first sum, the second one is next to it
    if (L.mode === 'partwhole' && ps.length === 2 && /\b(?:compare|greater|greatest)|</i.test(text)) {
      const w = num(L.whole), v = ps.map(num), hd = (a, o, b) => { const e = `${F(a)} ${o} ${F(b)}`, i = text.lastIndexOf(e), t = i < 0 ? '' : text.slice(i + e.length), m = /^\s*(\d[\d,]*) ([+−]) (\d[\d,]*?)(?=$|[^\d,]*$)/.exec(t); return m && m[2] === o ? [[a, b], [n0(m[1]), n0(m[3])]] : null; };
      const f = v.every(fin) && isQ(L.whole) ? hd(v[0], '+', v[1]) || hd(v[1], '+', v[0]) : fin(w) && fin(v[0]) ? hd(w, '−', v[0]) : null;
      if (f && f.every(z => z[0] > 0 && z[1] > 0)) { const o = isQ(L.whole) ? '+' : '-'; if (o === '+' || f.every(z => z[0] > z[1])) { const q = BS.sentences(D, f[0], f[1], o, F); if (q) return q; } }
    }
    const nn = /sum of 2 numbers is (\d[\d,]*)\. One number is (\d[\d,]*) more/i.exec(text), mi = tot && new RegExp(`\\b${tot[1]} − ${tot[2]} = (\\d[\\d,]*)`).exec(text), hf = /\b([a-z]) is half of ([a-z])\b/.exec(text);
    const TT = nn ? n0(nn[1]) : tot ? n0(tot[3]) : inAll ? n0(inAll[1]) : NaN; if (!fin(TT)) return null;
    const cap = w => w[0].toUpperCase() + w.slice(1);
    let a = null;
    if (nn) a = ['Larger', 'Smaller', n0(nn[2]), 0];
    else if (tot && mi) a = [tot[1], tot[2], n0(mi[1]), 0];
    else if (tot && hf) a = [hf[2], hf[1], 0, 2];
    else if (tot && df) { const more = df[3] !== 'less'; a = [more ? df[1] : df[4], more ? df[4] : df[1], n0(df[2]), 0]; }
    else if (tot && tm) a = [tm[1], tm[4], 0, tm[3] ? +tm[3] : 2];
    else if (inAll && pl) a = [cap(pl[2]), cap(pl[3]), n0(pl[1]), 0];
    else if (inAll && as) a = [as[1], as[4], 0, as[3] ? +as[3] : 2];
    if (!a) return null;
    const lo = a[3] ? TT / (a[3] + 1) : (TT - a[2]) / 2, hi = TT - lo; if (!Number.isInteger(lo) || lo <= 0 || a[3] > 6 || !(has(lo) || has(hi))) return null;
    return BS.pair(D, TT, a[0], a[1], a[2], a[3], F, F);
  }
  // the plan with the letter in place of every "?", and x = 5 at the end
  function named(r, x, many) {
    // before the second sum starts, the "?" is all the equal parts together: 3x
    const at = i => many && r.cut && i < r.cut ? many + x : x;
    const pics = r.pics.map((f, i) => W => f(W).replace(/>\?<\/text>/g, `>${at(i)}</text>`)), eq = r.eq;
    r.steps.forEach((s, i) => { s.say = s.say.replace(/<span class="dm-q">\?<\/span>/g, `<span class="dm-q">${at(i)}</span>`); });
    if (many && r.cut) { const k = r.steps[r.cut - 1]; k.say = k.say.replace(/The missing part is (<span class="dm-a">)/, `So <b>${many}${x}</b> = $1`); }
    const z = r.steps[r.steps.length - 1]; z.say = z.say.replace(/(?:The missing part|One part|The whole) is (<span class="dm-a">)/, `So <b>${x}</b> = $1`);
    return Object.assign(r, { pics, eq: done => eq(done).replace(/>\?</g, `>${x}<`) });
  }
  /* a set-up can say, in the problem's own words, what the bar works out: fits: "3 packs of 16 cards. How many cards?".
     It is for a problem whose words the tool cannot read (a picture's numbers, a first step). The bar works that sentence,
     its answer is the set-up's answer (gets: 60 when the
     bar goes on past the "?", as in 20% of 300), pct: [50, -5] when a percent is made of two easy ones (45%), and then: "Take away 9." says what comes next, on the last step. */
  function demo(ctx, P) {
    if (!ctx.start || !window.AwsajBarShow) return null;
    const c0 = ctx.loaded || {}, own = c0.raw && c0.raw.fits ? c0.raw : c0.fits ? c0 : null;
    if (!own) return plans(ctx, P);
    if (own.pct) { const T = num(own.total), F = v => fmtU(v, own.unit === 'QR' ? 'QR' : ''); return window.AwsajBarShow.percents({ text: String(own.fits), grade: P.grade }, T, own.pct[0], own.pct[1], F, F); }
    const A = num(own.gets != null ? own.gets : own.answer), r = plans(Object.assign(Object.create(ctx), { loaded: Object.assign({}, own, { raw: undefined }) }), Object.assign({}, P, { text: String(own.fits), ex: null, exA: null, ans: fin(A) ? [A] : [], gives: numsOf(own.fits) }));
    if (r && own.then) { const e = r.steps[r.steps.length - 1]; e.say = e.say.replace('<!--end-->', `<br><b>${W1.esc ? W1.esc(own.then) : String(own.then).replace(/[&<>]/g, '')}</b><!--end-->`); }
    return r;
  }
  function plans(ctx, P) {
    const text = String(P.text || ''), { L, x, many } = ready(ctx.loaded || {}, text), ans = P.ans && P.ans.length ? P.ans : worked(text), raw = L.raw, sp = special(ctx.loaded || {}, text, ans, P); if (sp) return sp;
    for (const c of raw ? asks(raw, text, ans) : asks(L, text, ans)) {
      const S = def.init(c, ctx); S.st = S.st || {};
      const r = planFor(S, c, many ? Object.assign({}, P, { many }) : P); if (r) return x ? named(r, x, many) : r;
    }
    // a longer problem: the set-up works out one number the problem asks for on the way (Spent, then Left); its steps say so
    if (!x) for (const c of raw ? asks(raw, text, ans) : asks(L, text, ans)) {
      const S = def.init(c, ctx); S.st = S.st || {};
      const r = planFor(S, c, Object.assign({}, P, { part: 1 })); if (r) return r;
    }
    return null;
  }
  const MIX = [['kg', 'g', 1000], ['L', 'mL', 1000], ['l', 'ml', 1000], ['km', 'm', 1000], ['m', 'cm', 100], ['cm', 'mm', 10]];
  // riyals and dirhams ("QR 5 and 50 dh"): worked in dirhams, written as the problem writes it
  const QRD = /^\s*(?:QR\s*(\d[\d,]*))?\s*(?:and\s*)?(?:(\d+)\s*dh)?\s*$/, dhOf = v => { const m = QRD.exec(String(v)); return m && (m[1] || m[2]) ? (+(m[1] || '0').replace(/,/g, '')) * 100 + (+m[2] || 0) : NaN; };
  const sayDh = v => { const n = Math.floor(v / 100 + 1e-9), g = rnd(v - n * 100); return [n ? `QR ${n}` : '', g || !n ? `${g} dh` : ''].filter(Boolean).join(' and '); };
  function riyals(S, text) {
    const m = S.m, cmp = S.mode === 'compare', vs = cmp ? m.bars.map(b => b.value).concat([m.diff]) : S.mode === 'partwhole' ? [m.whole].concat(m.parts) : [];
    const two = /(?:QR\s*\d+|riyals?)\s*and\s*\d*\s*(?:dh|dirhams?)/i;
    const str = !S.unit && vs.some(v => typeof v === 'string' && /QR\s*\d|\d\s*dh/.test(v)), small = !str && (S.unit === 'dh' || !S.unit && vs.every(v => isQ(v) || v == null || Number.isInteger(v) && v >= 100));
    if (S.unit !== 'QR' && !small && !str || !vs.length || !vs.concat(cmp ? m.bars.map(b => b.label) : [], text).some(v => two.test(String(v)))) return null;
    const x = vs.map(v => isQ(v) || v == null ? v : typeof v === 'number' ? rnd(small ? v : v * 100) : /^[\d.]+$/.test(v) ? rnd(+v * 100) : dhOf(v)); if (x.some(v => typeof v === 'number' && !fin(v))) return null;
    if (cmp) { m.bars.forEach((b, i) => { b.value = x[i]; }); m.diff = x[x.length - 1]; } else { m.whole = x[0]; m.parts = x.slice(1); }
    S.st = {}; S.unit = ''; S.dhIn = small;
    return sayDh;
  }
  // parts of 1 whole (3/7 and the rest): worked in sevenths, written as fractions
  function parts1(S) {
    if (S.mode !== 'partwhole' || num(S.m.whole) !== 1) return null;
    const fs = S.m.parts.map(p => isQ(p) ? null : /^(\d+)\/(\d+)$/.exec(String(p))), kn = S.m.parts.filter(p => !isQ(p)); if (!kn.length || kn.length === S.m.parts.length) return null;
    const d = fs.find(Boolean) && +fs.find(Boolean)[2]; if (!d || fs.some((f, i) => !isQ(S.m.parts[i]) && !(f && +f[2] === d))) return null;
    S.m.whole = d; S.m.parts = S.m.parts.map((p, i) => fs[i] ? +fs[i][1] : p); S.st = {}; S.unit = '';
    return Object.assign(v => v === d ? '1' : `${v}/${d}`, { of: d });
  }
  // fractions stay fractions (3 × 3/7 = 9/7, 9/10 − 4/10 = 5/10): worked in one size of part, never as 0.429
  function fracs(S, text) {
    const m = S.m, FR = /^(?:(\d+) )?(\d+)\/(\d+)$/, grp = ['equal', 'share'].includes(S.mode), n = grp ? num(m.groups) : 1;
    const vs = grp ? [m.total, m.each] : S.mode === 'compare' ? m.bars.map(b => b.value).concat([m.diff]) : S.mode === 'partwhole' ? [m.whole].concat(m.parts) : [], fr = vs.map(v => FR.exec(String(v).trim())), kn = vs.filter(v => !isQ(v) && v != null);
    if (!fr.some(Boolean) || !Number.isInteger(n) || n < 1 || n > 12 || /\d\.\d|decimal/i.test(text) || !kn.every(v => fin(num(v)))) return null;
    const gcd = (a, b) => b ? gcd(b, a % b) : a, lcm = (a, b) => a * b / gcd(a, b); let d = fr.filter(Boolean).reduce((x, f) => lcm(x, +f[3]), 1);
    if (S.mode === 'share' && fin(num(m.total))) { const t = Math.round(num(m.total) * d); d *= n / gcd(t, n); }
    if (d < 2 || d > 100) return null; const up = v => isQ(v) || v == null ? v : Math.round(num(v) * d), whole = fr.some(f => f && f[1]);
    if (grp) { m.total = up(m.total); m.each = up(m.each); } else if (S.mode === 'compare') { m.bars.forEach(b => { b.value = up(b.value); }); m.diff = up(m.diff); } else { m.whole = up(m.whole); m.parts = m.parts.map(up); }
    S.st = {};
    const say = v => { v = Math.round(v); const w = Math.floor(v / d), r = v - w * d; return !r ? String(w) : whole && w > 0 ? `${w} ${r}/${d}` : `${v}/${d}`; };
    // the same amount in the new size of part, said first ("2 1/2 = 2 2/4")
    const same = [...new Set(fr.filter(f => f && +f[3] !== d).map(f => `${f[0]} = ${say(num(f[0]) * d)}`))];
    return Object.assign(say, { of: d, unit: true, same });
  }
  // "3 caps at QR 3 and 60 dh each": the number of groups stays a plain number
  function riyalGroups(S, text) {
    const m = S.m, n = num(m.groups), k = S.unit === 'dh' ? 1 : S.unit === 'QR' ? 100 : 0; if (!k || !['equal', 'share'].includes(S.mode) || !Number.isInteger(n) || n > 12 || !/QR\s*\d/.test(text) || k === 100 && !/\d\s*dh\b/.test(text)) return null;
    const val = v => isQ(v) ? v : typeof v === 'number' || /^[\d.]+$/.test(v) ? rnd(+v * k) : dhOf(v), t = val(m.total), e = val(m.each); if ([t, e].some(v => typeof v === 'number' && (!fin(v) || v <= n))) return null;
    m.total = t; m.each = e; S.st = {}; S.unit = ''; S.dhIn = k === 1;
    return Object.assign(v => v <= n ? fmtU(v, '') : sayDh(v), { dh: 1 });
  }
  function mixed(S, text) {
    const q = riyals(S, text) || riyalGroups(S, text) || parts1(S) || fracs(S, text); if (q) return q;
    if (S.mode !== 'partwhole') return null; const all = [S.m.whole].concat(S.m.parts), str = all.filter(v => typeof v === 'string' && !isQ(v)); if (!str.length) return null;
    for (const [b, s, k] of MIX) {
      const re = new RegExp(`^(?:(\\d+)\\s*${b})?\\s*(?:(\\d+)\\s*${s})?$`), val = v => { if (isQ(v)) return v; const m = re.exec(String(v).trim()); return m && (m[1] || m[2]) ? (+m[1] || 0) * k + (+m[2] || 0) : NaN; }, x = all.map(val);
      if (x.some(v => typeof v === 'number' && !fin(v))) continue;
      S.m.whole = x[0]; S.m.parts = x.slice(1); S.st = {}; S.unit = '';
      return v => { const n = Math.floor(v / k + 1e-9), g = rnd(v - n * k); return [n ? `${n} ${b}` : '', g || !n ? `${g} ${s}` : ''].filter(Boolean).join(' '); };
    }
    return null;
  }
  // the answers a page writes after its question ("How many are left?6 × 8 = 48; 48 − 20 = 28 stickers")
  const worked = t => { const i = t.lastIndexOf('?'); return i < 0 ? [] : numsOf((t.slice(i + 1).match(/=\s*(?:QR\s*)?\d[\d,]*(?:\.\d+)?(?!\s*[+−×÷\d.])/g) || []).join(' ; ')); };
  // a list to choose from ("20, 50 or 98?") is not made of numbers the problem gives
  const noList = t => t.replace(/\d{1,2}:\d\d/g, ' ').replace(/\d[\d,.]*(?:,\s*\d[\d,.]*)*\s+or\s+\d[\d,.]*/g, ' ');
  function planFor(S0, cfg, P) {
    // "1 kg 100 g": worked in the small unit, written as the problem writes it
    const mix = mixed(S0, String(P.text || ''));
    const it = solve(S0), text = String(P.text || ''), given = !!(P.ans && P.ans.length), ans = (given ? P.ans : worked(text)).map(a => mix && mix.of ? rnd(a * mix.of) : a), unit = S0.unit;
    // money values keep QR in the sums (QR 1.20 + QR 0.50); other units are said in the words only (27 cm, 8 candies, 75°)
    const strQ = it.some(x => typeof x.v === 'string' && /^QR \d/.test(x.v)), money = strQ ? 'QR' : ['QR', '$', 'dh', '¢', 'c'].includes(unit) ? unit : '', uw = W1.unitWord(unit);
    // "78 min" asked for as "1 h 18 min" (4,300 m as 4 km 300 m)
    const BIG = { min: [60, 'h'], m: [1000, 'km'], g: [1000, 'kg'], mL: [1000, 'L'], cm: [100, 'm'], dh: [100, 'QR'] }[unit], hm = v => !!BIG && v > BIG[0] && ans.some((a, i) => i + 1 < ans.length && ans[i + 1] < BIG[0] && near(a * BIG[0] + ans[i + 1], v));
    const F = v => mix ? mix(v) : fmtU(v, money), U = v => { const t = F(v); if (mix && !mix.unit) return t; if (hm(v)) { const n = Math.floor(v / BIG[0]), g = v % BIG[0]; return unit === 'dh' ? `QR ${n} and ${g} dh` : `${n} ${BIG[1]} ${g} ${unit}`; } return !uw ? t : /^[°%]$/.test(uw) ? t + uw : t + ' ' + (v === 1 ? uw.replace(/([^s])s$/, '$1').replace(/(ch|sh)e$/, '$1') : uw); };
    const D = { text, grade: P.grade, many: P.many }, ang = unit === '°' || /angle|°/i.test(text), ns = numsOf(text);
    // algebra pairs ("3a + b = 12, find every pair"): many answers, no plan
    if (/\bpairs?\b/i.test(text) && (/\b\d*[a-z]\s*[+−-]\s*\d*[a-z]\b/i.test(text) || /\b(every|all|possible|find)\s+(the\s+)?pairs?\b/i.test(text))) return null;
    const A = cfg.answer == null ? NaN : (mix && (mix === sayDh || mix.dh)) ? (typeof cfg.answer === 'number' ? rnd(cfg.answer * (S0.dhIn ? 1 : 100)) : dhOf(cfg.answer)) : num(cfg.answer) * (mix && mix.of || 1), inAns = v => ans.some((a, i) => near(a, v) || i + 1 < ans.length && [60, 100, 1000].some(k => ans[i + 1] < k && (mix || hm(v)) && near(a * k + ans[i + 1], v))) || !!mix && ans.some(a => near(a * ((mix && (mix === sayDh || mix.dh)) ? 100 : 1000), v)), seen = v => ns.some(n => near(n, v));
    // a set-up made for another problem: its answer is not one of this problem's, and its numbers are not in the words
    const giv = it.filter(x => !x.q).map(x => num(x.v)).filter(fin);
    // 672 ÷ 16 = 42 worked in parts (40 + 2 = 42): the parts are the working, the answer is the first one
    const whole = () => { const m = [...text.matchAll(/(\d[\d,]*)\s*([÷×])\s*(\d[\d,]*)\s*=/g)].pop(); if (!m || ans.length < 3) return false;
      const a = num(m[1].replace(/,/g, '')), b = num(m[3].replace(/,/g, '')); return near(m[2] === '÷' ? a / b : a * b, ans[0]) && near(ans.slice(1).reduce((x, y) => x + y, 0), ans[0]); };
    const z = ans.length ? ans[whole() ? 0 : ans.length - 1] : NaN;
    // a scale cut into equal parts: the set-up finds one part, the problem reads the arrow (3 parts along: 60)
    const one = S0.mode === 'share' && fin(A) && given && ans.length < 4 && /\b(scales?|arrows?|read the|interval|volume|(?:jug|pitcher)|number line)\b/i.test(text) ? ans.filter(a => a >= A).map(a => rnd(a / A)) : null, gn0 = num((it.find(x => x.k === 'g') || {}).v), tn0 = num((it.find(x => x.k === 't') || {}).v);
    if (one && one.length && near(gn0 * A, tn0) && one.every(k => Number.isInteger(k) && k >= 1 && k <= gn0) && one[one.length - 1] > 1 && one[one.length - 1] < gn0) return window.AwsajBarShow.share(D, tn0, gn0, A, F, U, { a: one[one.length - 1], scale: one });
    const pn = num((it.find(x => x.k === 'g') || {}).v), PT = P.part && given;
    if (fin(A) && given && ns.length && seen(A) && !near(z, A) && !giv.every(seen)) return null;
    if (fin(A) && given && ns.length && !inAns(A) && !fracOf(text, pn).length && giv.length && !giv.every(v => seen(v) || inAns(v))) return null;
    const jump = v => S0.mode === 'share' && v > 1 && fin(A) && near(A, v) && /missing numbers?|number line|\barrows?\b|\bscales?\b|degrees/i.test(text) && ans.every(a => Number.isInteger(rnd(a / v)));
    // the plan's answer must be the problem's, when it says one (or the answer its author wrote in the set-up)
    let got = NaN;
    const ansOk = v => {
      got = v;
      // one of the numbers on the way: in the answers, not in the question; or a jump all the answers are made of
      if (PT) return giv.every(g => seen(g) || howOf(g, text) || S0.mode === 'share' && near(g, pn)) && !seen(v) && (!/\bpairs\b/i.test(text) && ans.length > 1 && inAns(v) && !near(z, v) || jump(v));
      if (fin(A) && near(A, v) || !ans.length) return true;
      if (mix || hm(v)) return inAns(v);
      if (!inAns(v)) return giv.every(g => seen(g) || howOf(g, text)) && !!next(v, z);
      return z < 10 && !next(v, z) || near(z, v) || giv.some(g => near(g, z)) || [10, 100, 1000].some(k => near(z * k, v)) || !!next(v, z);
    };
    // the answer is not the last one the problem asks for: one more sum with a number not used yet (77 − 20 = 57)
    const next = (v, z) => { if (near(v, z)) return null; if (seen(v) || giv.some(g => near(g, z))) return null; const free = ns.filter(n => n > 0 && ns.filter(m => near(m, n)).length > giv.filter(g => near(g, n)).length && !near(n, v) && !near(n, z));
      for (const n of free) { if (near(v - n, z)) return ['-', n, z]; if (near(v + n, z)) return ['+', n, z]; if (n > 1 && near(v * n, z)) return ['*', n, z]; if (n > 1 && near(v / n, z) && Number.isInteger(n)) return ['/', n, z]; } return null; };
    const how = mix && mix.same ? mix.same.slice() : [];
    const inProb = x => {
      if (x.q || fin(A) || mix || x.k[0] === 'b' && /\d/.test(x.label) && text.includes(x.label)) return true;
      const v = num(x.v); if (!fin(v)) return false;
      if (ang && [90, 180, 360].includes(v) || WN[v] && WN[v].test(text) || !ns.length) return true;
      const forms = [String(x.v).replace(/^[^\d]+|[^\d]+$/g, ''), String(v), fmtU(v, ''), Number.isInteger(v) ? '' : v.toFixed(2)].filter(f => f && /\d/.test(f));
      // written only after the question (a worked answer): said where it comes from too
      const h = howOf(v, text), qx = text.lastIndexOf('?'), inQ = qx < 0 || ans.length || seen(v) && numsOf(text.slice(0, qx)).some(n => near(n, v));
      if (h && !inQ && !seen(v)) { how.push(h); return true; }
      if (h && !inQ) how.push(h);
      if (forms.some(f => new RegExp('(?<![\\d.])' + f.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?!\\d|[.,]\\d)').test(text) || text.includes(f))) return true;
      if (h) { if (!how.includes(h)) how.push(h); return true; }
      // found in an earlier part of the problem, or counted in its picture (3 bottles drawn; the answer is the problem's)
      if (ans.length > 1 && inAns(v) || x.k === 'g' && ans.length > 0) return true;
      // read from the problem's graph or picture: the value to find is the problem's own answer, or both bars are named in the words
      const X = it.filter(y => y.q).map(y => num(y.v)), some = giv.some(seen), free = ns.filter(n => !giv.some(g => near(g, n))).length;
      if (X.length === 1 && ans.length && near(X[0], ans[ans.length - 1]) && (some || free < 3)) return true;
      const nb = it.filter(y => y.k[0] === 'b').map(barName); return nb.length === 2 && nb.every(n => n && n.length > 1 && text.toLowerCase().includes(n.toLowerCase()));
    };
    const twoSums = S0.mode === 'compare' && it.filter(x => x.k[0] === 'b').every(b => sumOf(b.label));
    let r = null;
    const build = () => { let r = S0.mode === 'compare' ? storyPlan(D, it, F, U, ansOk) : null; if (r) return r;
      if (S0.mode === 'partwhole') r = partPlan(D, S0, it, F, U, ansOk, strQ, P, ans);
      else if (S0.mode === 'compare') r = cmpPlan(D, it, F, U, ansOk, ans);
      else r = grpPlan(D, S0, it, F, U, ansOk, ans, P.ex);
      return r; };
    const story = S0.mode === 'compare' && !!storyPlan(D, it, F, U, ansOk);
    if (!story && !twoSums && !it.every(inProb)) return null;
    r = build();
    if (!r || r.steps.length < 2 || r.steps.length > (r.cut ? 9 : 7)) return null;
    // never find a number the question gives from one it does not
    const qx = text.lastIndexOf('?'), qn = qx > 0 ? numsOf(text.slice(0, qx)) : given ? ns : [], inQ = v => qn.some(n => near(n, v));
    if (qn.length && inQ(got) && !(ans.length && near(z, got)) && !fin(A) && giv.some(v => !inQ(v))) return null;
    const nx = !PT && fin(z) && fin(got) && !(fin(A) && !inAns(A)) && !(fin(A) && near(A, got) && /△/.test(text)) && !fracOf(text, num((it.find(x => x.k === 'g') || {}).v)).length ? next(got, z) : null;
    if (nx) {
      D.mid = true; r = build();       // the first sum is not the answer: no "77 yellow"
      const BS = window.AwsajBarShow, D2 = { text: '', grade: P.grade }, [op, n] = nx;
      const b = op === '-' ? BS.missing(D2, got, [{ v: n }, { v: z, q: true }], null, F, U) : op === '+' ? BS.whole(D2, [got, n], null, z, F, U, strQ) : op === '*' ? BS.equal(D2, n, got, z, F, U, false) : BS.share(D2, got, n, z, F, U, null);
      const c = BS.chain(r, b, F(got)); if (c && c.steps.length <= 9) r = c;
    }
    // a known part the problem does not write is two of its amounts put together (36 dh and 25 dh: 61 dh)
    if (!how.length && S0.mode === 'partwhole' && !nx && !ang && !/\b(estimate|about|perimeter|volume|table|chart|graph|angles?)\b|\d:\d\d/i.test(text)) giv.forEach(v => {
      const am = [...text.matchAll(/QR\s*(\d+)(?:\.(\d\d))?(?:\s*and\s*(\d+)\s*dh)?|(\d+)\s*dh\b/g)].map(m => m[4] ? +m[4] : +m[1] * 100 + +(m[2] || m[3] || 0)), lab = F(v), u = /QR|dh/.test(U(v)) ? dhOf(/QR|dh/.test(lab) ? lab : U(v)) : NaN;
      if (fin(u) && am.length > 1) { if (seen(v) || seen(v / 100) || am.some(n => near(n, u))) return; for (let i = 0; i < am.length; i++) for (let j = i + 1; j < am.length; j++) if (near(am[i] + am[j], u)) { how.push(`${sayDh(am[i])} + ${sayDh(am[j])} = ${sayDh(u)}`); return; } }
      else if (!mix && fin(A) && !seen(v) && giv.filter(g => !seen(g)).length === 1) { const h = howOf(v, text) || '', m = /^([\d,.]+) [+×] ([\d,.]+) = [\d,.]+$/.exec(h); if (m ? ![m[1], m[2]].some(n => near(num(n.replace(/,/g, '')), got)) : /^[\d.,]+ (m|kg|km|L) = /.test(h)) how.push(h); }
    });
    // where a number the problem does not write comes from, said first
    if (how.length) { const f = how.join(', '), s0 = r.steps[0]; s0.say = `First: <b>${f}</b>. ` + s0.say; }
    if (PT) { const e = r.steps[r.steps.length - 1], u = `<b>${F(got)}</b>`; e.say = e.say.replace('<!--end-->', (jump(got) ? ` Count in ${u}s to find the other numbers.` : /missing numbers|complete the/i.test(text) ? ' Now find the other numbers.' : /\b(circle|rows)\b/i.test(text) ? '' : ` Now use ${u} to finish the problem.`) + '<!--end-->'); }
    // never a number that is not a number: a NaN anywhere is no plan
    if (r.steps.some(s => /NaN|undefined/.test(s.say))) return null;
    // no answer to check against: every number the problem writes must be one the plan uses (6 cookies use 60 g, 240 g:
    // the greatest number of cookies is not 240 ÷ 60), else no plan
    if (!given) {
      // a split the problem already gives leaves nothing to find (he splits 43 into 40 and 3)
      if (/\b(splits?|(?:partitions?|breaks? apart)|breaks?)\s+(QR\s*)?[\d,.]+\s+into\s+(QR\s*)?\d/i.test(text) && giv.every(seen) && seen(got)) return null;
      const used = it.map(x => num(x.v)).filter(fin).concat(numsOf(giv.filter(g => !inQ(g)).map(g => howOf(g, text)).filter(Boolean).join(' ; ')), numsOf(r.steps.map(s => s.say.replace(/<[^>]+>/g, ' ')).join(' ')));
      // a picture's labels run together in the words ("425" and "238" read as 425238): those are numbers the plan uses
      if (/\d\s*\/\s*\d|\b(half|third|fourth|quarter|fifth|sixth|eighth|tenth)/i.test(text)) used.push(1);
      const us = [...new Set(used.filter(u => Number.isInteger(u) && u >= 0).map(String))];
      const glued = (t, d) => t === '' || (d < 6 && us.some(u => t.startsWith(u) && glued(t.slice(u.length), d + 1)));
      if (mix) return r;
      const per = /perimeter/i.test(text), conv = [1, 10, 100, 1000];
      const nq = qn.length ? (qx > 0 ? numsOf(noList(text.slice(0, qx + 1))) : qn) : numsOf(noList(text)), dec = n => { const m = /^(\d+)\.(\d+)$/.exec(String(n)); return !!m && us.includes(m[1]) && us.some(u => u.startsWith(m[2])); };       // the numbers of the question itself, not those of a worked answer or a list of choices after it
      const extra = nq.filter(n => !conv.includes(n) && !dec(n) && !(per && n === 2) && !used.some(u => near(u, n)) && !(Number.isInteger(n) && glued(String(n), 0)));
      // the set-up has its own answer: trust it, unless an unused number counts the very thing asked for (6 cookies ... how many cookies)
      const asked = (/\b(?:how many|number of)\s+([a-z]{3,})/i.exec(text) || [])[1];
      if (extra.length && (!fin(A) || asked && extra.some(n => new RegExp('(^|[^\\d.,])' + fmtU(n, '') + ' ' + asked + '\\b', 'i').test(text)))) return null;
    }
    return r;
  }
  function partPlan(D, S0, it, F, U, ansOk, qr, P, ans) {
    const BS = window.AwsajBarShow, w = it[0], ps = it.slice(1), qp = ps.filter(p => p.q), lab = Array.isArray(S0.m.labels) ? S0.m.labels : null;
    // equal parts not known (an isosceles triangle, 3x + 3 = 21, the 2 widths of a rectangle): take away what we know, then share what is left
    if (qp.length > 1 && qp.length < ps.length && fin(num(w.v)) && !w.q && (D.many === qp.length || qp.length === 2 && /isosceles|equal|width|length/i.test(D.text))) {
      const kn = ps.filter(p => !p.q).map(p => num(p.v)), rest = rnd(num(w.v) - sum(kn)), x = rnd(rest / qp.length); if (!kn.every(v => v > 0) || !(rest > 0) || !(ansOk(x) || /isosceles|\ba and b\b/i.test(D.text) && ans.some(a => near(a, x)))) return null;
      D.mid = true; const one = BS.missing(D, num(w.v), kn.map(v => ({ v })).concat({ v: rest, q: true }), null, F, U), two = BS.share({ text: '', grade: D.grade }, rest, qp.length, x, F, U, null); return BS.chain(one, two, F(rest));
    }
    if (ps.some(p => !fin(num(p.v)) || !(num(p.v) > 0)) || !fin(num(w.v))) return null;
    const strs = ps.concat([w]).filter(x => !x.q && typeof x.v === 'string' && /[a-z]/i.test(x.v)); if (strs.length && !qr) return null;
    const vals = ps.map(p => num(p.v)), W = num(w.v); if (!near(rnd(sum(vals)), W)) return null;
    if (w.q) return !qp.length && ps.length >= 2 && ps.length <= 8 && ansOk(W) ? BS.whole(D, vals, lab, W, F, U, qr) : null;
    // equal parts of a whole ("a fourth of 8", 2 2 2 2): one part is asked for, so share
    const n = vals.length, sh = fracOf(D.text, n);
    if (n >= 2 && vals.every(x => near(x, vals[0])) && (sh.length || /\b(equal|share|half|third|fourth|quarter)/i.test(D.text)) && ansOk(vals[0])) return BS.share(D, W, n, vals[0], F, U, sh.find(f => f.a === 1) || null);
    if (!qp.length || qp.length > 3 || qp.length === ps.length && qp.length > 1 || ps.length > 7) return null;
    if (qp.length === ps.length || !qp.every(p => near(num(p.v), num(qp[0].v))) || !ansOk(num(qp[0].v))) return null;
    return BS.missing(D, W, ps.map(p => ({ v: num(p.v), q: p.q })), lab, F, U);
  }
  function cmpPlan(D, it, F, U, ansOk, ans) {
    const BS = window.AwsajBarShow, bs = it.filter(x => x.k[0] === 'b'), d = it.find(x => x.k === 'd'), text = D.text, v = bs.map(b => num(b.v)), nm = bs.map(barName);
    if (!v.every(x => fin(x) && x > 0)) return null;
    const sm2 = bs.map(b => sumOf(b.label)), much = /\bhow (many|much)\b|\bdifference\b/i.test(text);
    if (bs.length === 2 && sm2[0] && sm2[1] && sm2[0].op === sm2[1].op && !much) { const r = BS.sentences(D, [sm2[0].a, sm2[0].b], [sm2[1].a, sm2[1].b], sm2[0].op, F); if (r) return r; }
    if (bs.length > 2) return bs.length <= 4 && !bs.some(b => b.q) && (!d || d.q) && /\b(order|longest|shortest|greatest|smallest|tallest|heaviest|lightest|most|least|biggest|compare)\b/i.test(text) ? BS.order(D, bs.map((b, i) => ({ v: v[i], name: nm[i] || (/[a-z]/i.test(b.label) && !/^Bar \d+$/.test(b.label) ? b.label : null) })), F, U) : null;
    if (bs.length !== 2) return null;
    const names = nm[0] && nm[1] ? nm : null, [a, b] = v;
    if (!bs[0].q && !bs[1].q) {
      const lb = bs.map(b => String(b.label || '').trim()), nl = lb.every(l => l && !/^[\d.,\s]+$/.test(l) && !/^Bar \d+$/.test(l)) ? lb : names;
      const wm = text.match(/\b(?:which|who)\b[^?.]*?\b(longer|shorter|taller|heavier|lighter|greater|smaller|bigger|more|fewer|less)\b/i);
      if (wm && !/\bhow (many|much)\b/i.test(text) && nl && a !== b) return BS.which(D, a, b, nl, F, U, wm[1].toLowerCase());
      // "3 + 6 ○ 7 + 1", "Compare 45 and 54": which is greater, not how many more
      const CMP = /\b(compare|greater than|less than)\b|[○◯]|<\s*,\s*>|\bgreater value\b|\b(?:who|which)\b[^?.]*\bmore\b|\bis (?:more|longer|shorter|heavier|lighter|taller|less)\b[^?.]*\bthan\b/i.test(text) && !/\bhow (many|much)\b|\bdifference\b|\d\s*[−-]\s*[\d,.]+\s*=/i.test(text);
      if (CMP && !ans.some(x => near(x, Math.abs(a - b)))) return BS.which(D, a, b, nl, F, U, null);
      const tm = rnd(Math.max(a, b) / Math.min(a, b));
      // "40 is 5 times as much as a book": the 5 is given, so one bar is asked for
      if (/\btimes\b/i.test(text) && Number.isInteger(tm) && tm > 1 && !/\bhow many times\b/i.test(text)) { const q = numsOf(text.slice(0, Math.max(0, text.lastIndexOf('?')) || text.length)), h = x => q.some(n => near(n, x)), B0 = Math.max(a, b), s0 = Math.min(a, b);
        if (h(tm) && h(B0) && !h(s0) && ansOk(s0)) return BS.share(D, B0, tm, s0, F, U, null);
        if (h(tm) && h(s0) && !h(B0) && ansOk(B0)) return BS.equal(D, tm, s0, B0, F, U, false); }
      if (/\btimes as\b|\bhow many times\b/i.test(text) && Number.isInteger(tm) && tm > 1 && (!ans.length || ans.some(x => near(x, tm)))) return BS.times(D, a, b, F, U);
      if (d && d.q) { const X = rnd(Math.abs(a - b)); if (X > 0 && near(num(d.v), X) && ansOk(X)) return BS.gap(D, a, b, names, F, U); }
      const big = Math.max(a, b), sm = Math.min(a, b), n = rnd(big / sm);
      if (/\btimes\b/i.test(text) && Number.isInteger(n) && n > 1 && (!ans.length || ans.some(x => near(x, n)))) return BS.times(D, a, b, F, U);
      if ((!d || a === b) && /\b(compare|greater|less|more|fewer|bigger|smaller|equal|longer|shorter|heavier|lighter|taller)\b|[<>○◯]/i.test(text)) return BS.which(D, a, b, names, F, U, null);
      return null;
    }
    if (d && !d.q && bs.filter(x => x.q).length === 1 && names) {
      // a bar is the "?": the other bar and the difference (more or fewer: the story, else the answer, says which)
      const j = bs[0].q ? 0 : 1, k = v[1 - j], dn = num(d.v); if (!(dn > 0)) return null;
      const X = [rnd(k + dn), rnd(k - dn)].filter(x => x > 0 && (ans.length ? ans.some(z => near(z, x)) : near(x, v[j]))); if (X.length !== 1) return null;
      return BS.other(D, k, dn, X[0] > k, names[1 - j], names[j], F, U, false, /\b(shorter|taller|longer|older|younger|heavier|lighter)\b/i.test(text) ? (X[0] > k ? 'more' : 'less') : null);
    }
    return null;
  }
  /* the story compare: "Huda scores 1,353. Ali scores 230 fewer than Huda. How many altogether?" The bar whose number the
     story gives comes first; the other is that number and the difference (more or fewer); then, when the story asks for both
     together, the two bars are added. Everything is read from the words and checked against the set-up's bars; anything that
     does not fit is no plan. */
  function storyPlan(D, it, F, U, ansOk) {
    const bs = it.filter(x => x.k[0] === 'b'); if (bs.length !== 2) return null;
    // the story up to its question: words after it (a worked answer, a picture's labels) are not the story
    const qi = D.text.indexOf('?'), text = qi > 0 ? D.text.slice(0, qi + 1) : D.text;
    const dm = text.match(/(?<![\d.,])(\d+(?:,\d{3})*(?:\.\d+)?)\s+(?:[a-z]+\s+){0,2}?(more|further|farther|longer|taller|older|heavier|bigger|fewer|less|shorter|lighter|younger|smaller)\b/i); if (!dm) return null;
    const dn = +dm[1].replace(/,/g, ''), more = /more|further|farther|longer|taller|older|heavier|bigger/i.test(dm[2]), L = bs.map(barName); if (!L[0] || !L[1] || !(dn > 0)) return null;
    const ns = numsOf(text), kj = [0, 1].filter(j => !bs[j].q && fin(num(bs[j].v)) && ns.some(n => near(n, num(bs[j].v)))); if (kj.length !== 1) return null;
    const j = kj[0], o = 1 - j, k = num(bs[j].v); if (bs.some(b => near(num(b.v), dn))) return null;
    const X = rnd(more ? k + dn : k - dn); if (!(X > 0) || (!bs[o].q && !near(num(bs[o].v), X))) return null;
    const total = /\b(altogether|in all|in total|total|together|both|combined)\b/i.test(text), TOT = rnd(k + X);
    if (!ansOk(total ? TOT : X)) return null;
    return window.AwsajBarShow.other(D, k, dn, more, L[j], L[o], F, U, total);
  }
  function grpPlan(D, S0, it, F, U, ansOk, ans, ex) {
    const BS = window.AwsajBarShow, t = it.find(x => x.k === 't'), g = it.find(x => x.k === 'g'), e = it.find(x => x.k === 'e');
    if ([t, g, e].filter(x => x.q).length > 1) return null;
    const tn = num(t.v), gn = num(g.v), en = num(e.v);
    // some left over (26 children, 4 in each car; "6 r 2")
    const rem = (T, E) => Number.isInteger(T) && Number.isInteger(E) && E > 1 && T % E ? BS.groups(D, T, E, T / E, F, U, null) : null;
    if (fin(tn) && fin(en) && !t.q && !e.q && (g.q ? !Number.isInteger(gn) || near(gn, Math.floor(tn / en) + 1) && !near(gn * en, tn) : !near(gn * en, tn) && Math.floor(tn / en) === gn)) { const q = Math.floor(tn / en), lf = tn - q * en; return !ans.length || [q, q + 1, lf].includes(ans[ans.length - 1]) ? rem(tn, en) : null; }
    // "a third of 6" set up as 3 equal parts of 2 with the total hidden: the total is given, one part is asked for
    if (t.q && fracOf(D.text, gn).some(f => f.a === 1) && new RegExp('\\bof\\s+' + tn + '\\b').test(D.text) && ansOk(en)) return BS.share(D, tn, gn, en, F, U, { a: 1 });
    if (![tn, gn, en].every(fin) || !Number.isInteger(gn) || gn < 1 || gn > 1e5 || !(en > 0) || !near(gn * en, tn)) return null;
    if (![t, g, e].some(x => x.q)) return null;
    // 1,010 groups are too many to draw: 32 groups of 1,010 is the same total
    if (t.q && gn > 100 && Number.isInteger(en) && en > 1 && en < gn) return ansOk(tn) ? BS.equal(D, en, gn, tn, F, U, false) : null;
    if (t.q) return ansOk(tn) ? BS.equal(D, gn, en, tn, F, U, !!(ex && ex.op === '*' && near(ex.a, en) && near(ex.b, gn) && !near(en, gn))) : null;
    if (e.q) {
      // "1/4 are eaten. How many are left?": the other parts are asked for
      const f0 = fracOf(D.text, gn), rest = f0.length && f0.every(f => f.a === f0[0].a) && /\b(left|not|rest|remain\w*)\b/i.test(D.text) ? gn - f0[0].a : 0;
      if (rest > 0 && f0[0].a > (rest > 1 ? 0 : 1) && !f0[0].pct && (!ans.length || near(ans[ans.length - 1], rest * en))) { ansOk(rnd(rest * en)); return BS.share(D, tn, gn, en, F, U, { a: rest, rest: f0[0].a }); }
      // one part; or several of them ("3/4 of 12", "30% of 60"): the plan goes on to the amount asked for
      const fs = fracOf(D.text, gn), fr = fs.find(f => ans.some(a => near(a, f.a * en)) && f.a > 1) || (fs.length && fs.every(f => f.a === fs[0].a) ? fs[0] : null);
      if (fr && fr.a > 1) return BS.share(D, tn, gn, en, F, U, fr);
      return ansOk(en) ? BS.share(D, tn, gn, en, F, U, fr) : null;
    }
    return ansOk(gn) ? BS.groups(D, tn, en, gn, F, U, e.v) : null;
  }

  const def = {
    key: 'barmodel', aliases: ['bar'], title: 'Bar model', icon: '▭', place: 'band', kit: 'Bar', ctrlAt: 'under', headH: 0, winId: 'p-barmodel', fluid: 'both',
    demo,
    /* a set-up with no "?" and no answer (spec 3: "Part-whole and share with no stored answer"): the value the problem's
       words do not give is the one to find, so it becomes the "?" (worked out from the others). Only when exactly one
       value is missing from the words; otherwise the set-up stays as it is (and Show me has no plan). */
    fromProb(cfg, P) {
      const c = Object.assign({}, cfg); if (c.answer != null || c.answers != null) return null;
      const text = String((P && P.text) || ''), ns = numsOf(text);
      const WN = { 2: /\b(half|halves|double|twice)\b/i, 3: /\bthirds?\b/i, 4: /\b(fourths?|quarters?)\b/i, 5: /\bfifths?\b/i, 10: /\btenths?\b/i };
      const seen = v => { const n = num(v); return fin(n) && (ns.some(x => near(x, n)) || (WN[n] && WN[n].test(text))); };
      const isN = v => typeof v === 'number' && fin(v);
      const mode = c.mode || 'partwhole';
      if (mode === 'partwhole') {
        let parts = Array.isArray(c.parts) ? c.parts.slice() : null; if (!parts || !parts.length || !parts.every(isN)) return null;
        if (c.whole == null && c.k === 'bar') c.whole = sum(parts);
        if (!isN(c.whole)) return null;
        const vals = [c.whole].concat(parts), miss = vals.map((v, i) => seen(v) ? -1 : i).filter(i => i >= 0);
        if (miss.length !== 1) return null;
        if (miss[0] === 0) c.whole = '?'; else { parts[miss[0] - 1] = '?'; c.parts = parts; }
        if (!c.mode) c.mode = 'partwhole';
        return c;
      }
      if (mode === 'share' || mode === 'group' || mode === 'equal') {
        const ks = ['total', 'groups', 'each']; if (!ks.every(k => isN(c[k]))) return null;
        const miss = ks.filter(k => !seen(c[k])); if (miss.length !== 1) return null;
        c[miss[0]] = '?'; return c;
      }
      if (mode === 'compare') {
        const bars = Array.isArray(c.bars) ? c.bars : null; if (!bars || bars.length !== 2 || !bars.every(b => b && isN(b.value)) || !isN(c.diff)) return null;
        if (seen(c.diff) || !bars.every(b => seen(b.value))) return null;
        c.diff = '?'; return c;
      }
      return null;
    },
    winW: (ctx, AW) => Math.min(AW, 1300),
    init(cfg, ctx) {
      let c = Object.assign({}, cfg);
      if (ctx.key === 'bar' || c.k === 'bar') {            // bar: the whole is the parts' total unless whole is given
        const ps = Array.isArray(c.parts) ? c.parts : [], ok = ps.length && ps.every(p => fin(num(p)));
        if (Object.keys(c).filter(k => k !== 'k').length) c = Object.assign({ mode: 'partwhole', whole: ok ? sum(ps.map(num)) : '?' }, c);
      }
      const mode = DEF[c.mode] ? c.mode : 'partwhole';
      if (mode === 'compare' && !Array.isArray(c.bars) && (c.a != null || c.b != null)) { c.bars = [{ value: c.a != null ? c.a : '?' }, { value: c.b != null ? c.b : '?' }]; if (c.diff === undefined) c.diff = '?'; }
      const m = Object.assign(clone(DEF[mode]), {});
      Object.keys(c).forEach(k => { if (['whole', 'parts', 'labels', 'bars', 'diff', 'total', 'groups', 'each'].includes(k)) m[k] = clone(c[k]); });
      if (mode === 'partwhole' && (!Array.isArray(m.parts) || !m.parts.length)) m.parts = [6, '?'];
      if (mode === 'compare') m.bars = (Array.isArray(m.bars) && m.bars.length ? m.bars : clone(DEF.compare.bars)).map(x => (x && typeof x === 'object') ? x : { value: x });
      const s = { mode, m, unit: c.unit || '', st: { answers: c.answers, answer: c.answer }, hid: {} };
      s.rev = {}; solve(s).forEach(x => { if (!x.q) s.rev[x.k] = true; });
      return s;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.hid = s.hid || {}; s.st = s.st || {}; },
    hidden(ctx, k) { if (/^e\d+$/.test(k)) k = 'e'; const x = item(ctx.s, k); return !!x && (x.q || ctx.s.hid[k]) && !ctx.shown(k); },
    read(ctx) {
      const s = ctx.s, it = solve(s), firstQ = (it.find(x => x.q) || {}).k;
      return it.map(x => ({ k: x.k, label: x.label.length > 14 ? x.label.slice(0, 13) + '…' : x.label, val: txtOf(s, x), html: TK.util.fracText(txtOf(s, x)), big: x.k === firstQ, small: it.length > 4 && x.k !== firstQ && x.k !== 'w' }));
    },
    // what the model shows (tools_touch_test): every value not hidden, the bars' names, the parts' labels
    shows(ctx) {
      const s = ctx.s, out = [];
      solve(s).forEach(x => { if (!this.hidden(ctx, x.k)) out.push(txtOf(s, x)); if (s.mode === 'compare' && x.k[0] === 'b') out.push(x.label); });
      if (Array.isArray(s.m.labels)) s.m.labels.forEach(l => { if (l != null) out.push(String(l)); });
      return out;
    },
    // a value that is the problem's answer (and not one it gives) becomes a "?" (worked out from the others)
    hideAnswer(cfg, A) {
      // the set-up already asks for one value and says its answer: the other values are given (a step's answer is not a "?")
      if (cfg.answer != null && [cfg.whole, cfg.diff, cfg.total, cfg.groups, cfg.each].concat(cfg.parts || [], (cfg.bars || []).map(b => b && b.value)).some(isQ)) return cfg;
      if (cfg.fits) return cfg;
      // the set-up as it came, for Show me: it hides the one value its plan finds (Try it hides every answer)
      if (!cfg.raw) { const raw = clone(cfg); cfg.raw = raw; }
      const q = v => v != null && !isQ(v) && A.hit(num(v));
      ['whole', 'diff', 'total', 'groups', 'each'].forEach(k => { if (q(cfg[k])) cfg[k] = '?'; });
      if (Array.isArray(cfg.parts)) cfg.parts = cfg.parts.map(v => q(v) ? '?' : v);
      if (Array.isArray(cfg.bars)) cfg.bars = cfg.bars.map(b => b && typeof b === 'object' && q(b.value) ? Object.assign({}, b, { value: '?' }) : b);
      return cfg;
    },
    // the picked part: a tap on it; else the first value that is a number on show
    pick(ctx) {
      const s = ctx.s, it = solve(s), k = ctx.sel && ctx.sel.k, kk = k && /^e\d+$/.test(k) ? 'e' : k;
      return kk && it.some(x => x.k === kk) ? kk : null;
    },
    controls(ctx) {
      // nothing picked: only the readings (the picture keeps its room); a tap on a part brings its − / + and Hide
      const s = ctx.s, k = this.pick(ctx), x = k ? item(s, k) : null, hid = !!x && this.hidden(ctx, k), n = x ? num(x.v) : NaN, lab = !x ? '' : x.label.length > 16 ? x.label.slice(0, 15) + '…' : x.label;
      const keep = () => { ctx.sel = { k }; }, low = k === 'g' ? 1 : 0, hi = k === 'g' ? 60 : 1e7;
      const pi = /^p\d+$/.test(k) ? +k.slice(1) : -1, en = pi >= 0 && fin(n);
      return [
        !hid && fin(n) ? { t: 'step', k: 'val', label: lab, val: n, html: TK.util.fracText(txtOf(s, x)), min: low, max: hi,
          inc: () => { keep(); this.resize(s, k, Math.round((n + 1) * 1000) / 1000); }, dec: () => { keep(); if (n - 1 < low) return false; this.resize(s, k, Math.round((n - 1) * 1000) / 1000); } } : null,
        !x ? null : hid ? { t: 'btn', k: 'show', label: `Show ${lab}`, ic: 'eye', pri: true, run: () => { keep(); s.rev[k] = true; } }
          : { t: 'btn', k: 'hide', label: 'Hide (?)', ic: 'eyeoff', run: () => { keep(); s.hid[k] = true; s.rev[k] = false; s.all = false; } },
        { t: 'seg', k: 'mode', label: 'Model', val: s.mode, opt: true, opts: MODES, pick: v => { s.mode = v; s.m = clone(DEF[v]); s.st = {}; s.hid = {}; s.rev = {}; solve(s).forEach(y => { if (!y.q) s.rev[y.k] = true; }); s.all = false; ctx.sel = null; } },
        s.mode === 'partwhole' ? { t: 'btn', k: 'sp2', label: 'Split this part in 2', ic: 'split', opt: true, dis: !en || s.m.parts.length >= 12, why: en ? 'Up to 12 parts' : 'Pick a part with a number first', run: () => this.split(s, pi, 2) } : null,
        s.mode === 'partwhole' ? { t: 'btn', k: 'sp3', label: 'Split this part in 3', ic: 'split', opt: true, dis: !en || s.m.parts.length >= 11, why: en ? 'Up to 12 parts' : 'Pick a part with a number first', run: () => this.split(s, pi, 3) } : null,
        s.mode === 'partwhole' ? { t: 'btn', k: 'addp', label: 'Add a part', ic: 'plus', opt: true, dis: s.m.parts.length >= 12, why: 'Up to 12 parts', run: () => { s.m.parts.push(1); const w = num(s.m.whole); if (!isQ(s.m.whole) && fin(w) && !solve(s).slice(1).some(y => y.q)) s.m.whole = w + 1; s.rev['p' + (s.m.parts.length - 1)] = true; } } : null,
      ];
    },
    // Show steps (Tim, 4 Dec): one part a step, lit, with its value and the running result; the last step is the answer
    steps(ctx) {
      const s = ctx.s, it = solve(s), I = k => it.find(x => x.k === k) || {}, T = v => txt(s, v), N = k => len(I(k).v), out = [];
      const P = k => k === 'g' ? '[data-p="g"]' : `[data-p="${k}"] > rect`, rv = k => S => { S.rev[k] = true; }, all = S => { it.forEach(x => { S.rev[x.k] = true; }); };
      // a run of parts, added one at a time (at most 8 steps: the later ones go together)
      const adds = ps => {
        let tot = 0; const per = Math.max(1, Math.ceil(ps.length / 8));
        for (let i = 0; i < ps.length; i += per) {
          const grp = ps.slice(i, i + per), add = sum(grp.map(p => N(p.k))), was = tot; tot += add;
          const val = grp.length > 1 ? `${grp.length} parts: ${T(add)}` : (grp[0].label && !/^Part \d/.test(grp[0].label) ? `${grp[0].label}: ${T(add)}` : T(add));
          out.push({ say: i === 0 ? `${val}.` : `${val}. ${T(was)} + ${T(add)} = ${T(tot)}.`, hi: grp.map(p => P(p.k)), run: S => grp.forEach(p => { S.rev[p.k] = true; }) });
        }
        return tot;
      };
      if (s.mode === 'partwhole') {
        const ps = it.slice(1), w = it[0];
        if (w.q) {
          const tot = adds(ps);
          out.push({ say: `The whole is ${T(tot)}.`, hi: P('w'), run: all });
        } else {
          out.push({ say: `The whole is ${T(w.v)}.`, hi: P('w'), run: rv('w') });
          let left = N('w');
          ps.filter(p => !p.q).forEach(p => { const was = left; left -= N(p.k); out.push({ say: `${T(p.v)}. ${T(was)} − ${T(p.v)} = ${T(left)} left.`, hi: P(p.k), run: rv(p.k) }); });
          const qs = ps.filter(p => p.q);
          out.push({ say: qs.length === 1 ? `The missing part is ${T(qs[0].v)}.` : `The missing parts are ${qs.map(p => T(p.v)).join(' and ')}.`, hi: qs.map(p => P(p.k)), run: all });
        }
      } else if (s.mode === 'compare') {
        const bs = it.filter(x => x.k[0] === 'b'), d = I('d');
        bs.filter(b => !b.q).forEach(b => out.push({ say: `${b.label}: ${T(b.v)}.`, hi: P(b.k), run: rv(b.k) }));
        if (d.k && !d.q) out.push({ say: `The difference is ${T(d.v)}.`, hi: P('d'), run: rv('d') });
        if (d.k && d.q && bs.length >= 2) { const a = N('b0'), b = N('b1'); out.push({ say: `${T(Math.max(a, b))} − ${T(Math.min(a, b))} = ${T(d.v)}. The difference is ${T(d.v)}.`, hi: P('d'), run: all }); }
        else {
          const qb = bs.filter(b => b.q);
          qb.forEach((b, j) => {
            const on = N(b.k === 'b0' ? 'b1' : 'b0'), dn = len(d.v);
            const say = d.k && fin(on) && fin(dn) ? `${T(on)} ${b.k === 'b0' ? '+' : '−'} ${T(dn)} = ${T(b.v)}. ${b.label} is ${T(b.v)}.` : `${b.label} is ${T(b.v)}.`;
            out.push({ say, hi: P(b.k), run: j === qb.length - 1 ? all : rv(b.k) });
          });
          if (!qb.length && !out.length) out.push({ say: 'The bars, all shown.', hi: bs.map(b => P(b.k)), run: all });
        }
      } else {
        const t = I('t'), g = I('g'), e = I('e'), n = Math.round(num(g.v)), en = num(e.v), tn = num(t.v);
        // groups that do not make the total (7 groups of 4 is not 30): no steps that count to a wrong total
        if (fin(n) && fin(en) && fin(tn) && !near(n * en, tn)) return [];
        const unit = s.mode === 'share' ? 'share' : 'group', pl = k => k === 1 ? unit : unit + 's';
        const boxes = () => { const per = Math.max(1, Math.ceil(n / 8)); const r = []; for (let i = 0; i < n; i += per) r.push([...Array(Math.min(per, n - i)).keys()].map(j => i + j)); return r; };
        if (t.q) {
          let tot = 0;
          if (!e.q) out.push({ say: `${T(e.v)} in each ${unit}.`, hi: P('e0'), run: S => { S.rev.e = true; } });
          if (fin(n) && n > 0 && n <= 60) boxes().forEach(grp => { const was = tot; tot += grp.length * en; out.push({ say: grp.length > 1 ? `${grp.length} more ${pl(2)}. ${T(was)} + ${T(grp.length * en)} = ${T(tot)}.` : grp[0] === 0 ? `${unit[0].toUpperCase() + unit.slice(1)} 1: ${T(en)}.` : `${unit[0].toUpperCase() + unit.slice(1)} ${grp[0] + 1}: ${T(was)} + ${T(en)} = ${T(tot)}.`, hi: grp.map(j => P('e' + j)), run: S => { S.rev.e = true; S.rev.g = true; } }); });
          out.push({ say: `${T(g.v)} × ${T(e.v)} = ${T(t.v)}. The total is ${T(t.v)}.`, hi: P('t'), run: all });
        } else if (e.q) {
          out.push({ say: `${T(t.v)} in all.`, hi: P('t'), run: rv('t') });
          out.push({ say: `${T(g.v)} ${pl(n)}.`, hi: P('g'), run: rv('g') });
          out.push({ say: `${T(t.v)} ÷ ${T(g.v)} = ${T(e.v)}. ${T(e.v)} in each ${unit}.`, hi: '[data-p^="e"] > rect', run: all });
        } else {
          out.push({ say: `${T(t.v)} in all.`, hi: P('t'), run: rv('t') });
          let tot = 0;
          if (fin(n) && n > 0 && n <= 60 && fin(en)) boxes().forEach(grp => { const was = tot; tot += grp.length * en; out.push({ say: grp.length > 1 ? `${grp.length} more ${pl(2)} of ${T(en)}. ${T(was)} + ${T(grp.length * en)} = ${T(tot)}.` : grp[0] === 0 ? `${unit[0].toUpperCase() + unit.slice(1)} 1: ${T(en)}.` : `${unit[0].toUpperCase() + unit.slice(1)} ${grp[0] + 1}: ${T(was)} + ${T(en)} = ${T(tot)}.`, hi: grp.map(j => P('e' + j)), run: S => { S.rev.e = true; S.gsh = true; } }); });
          out.push({ say: `${T(t.v)} ÷ ${T(e.v)} = ${T(g.v)}. ${T(g.v)} ${pl(n)}.`, hi: P('g'), run: all });
        }
      }
      // never a step that says NaN (a value the set-up leaves out and nothing works out)
      return out.filter(x => !/NaN/.test(x.say));
    },
    summary: ctx => { const s = ctx.s; return { mode: s.mode, values: solve(s).map(x => [x.k, x.v]), unit: s.unit, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      // text grows with A− / A+ (tz); the kit keeps the numbers readable (minFs: the bar numbers' own size)
      const { s, v } = ctx, sel = ctx.sel || {}, tz = ctx.z || 1, rm = ctx.room(), dp = ctx.dplan;
      // Show me: the plan's own picture for this step (tk/barmodel_show.js), as wide as the room's shape allows
      if (ctx.mode === 'show' && s.sc != null && dp && dp.pics && dp.pics[s.sc]) {
        const PW = clamp(Math.round(dp.H * (rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 1.4)), 440, 900);
        v.box.innerHTML = `<svg viewBox="0 0 ${PW} ${dp.H}" xmlns="${NS}" role="img" aria-label="Bar model">${dp.pics[s.sc](PW)}</svg>`;
        ctx.minFs = 22; return size(ctx, PW, dp.H);
      }
      // the bar height for the room's shape (the drawing's height is linear in it): taller bars in a taller room
      const setBh = b => Object.defineProperty(s, '_bh', { value: b, writable: true, configurable: true, enumerable: false });
      setBh(BH0); const h0 = layout(s).H; setBh(BH0 + 100); const h1 = layout(s).H;
      const Ht = rm.w > 40 && rm.h > 40 ? W * rm.h / rm.w : 0;
      setBh(Ht && h1 > h0 ? clamp(Math.floor(BH0 + (Ht - h0) * 100 / (h1 - h0)), BH0, 260) : BH0);
      const L = layout(s), bh = s._bh, kz = clamp(bh / BH0, 1, 1.9);
      let g = '', grips = '';
      const cell = (k, r, cls, val, showT) => {
        const hid = this.hidden(ctx, k), t = hid ? '?' : txt(s, val), c = s.col[k] || s.col[k.replace(/\d+$/, '') + '*'];
        // Show me's colors: a tint with its own edge; the answer's number blue
        const ans = !hid && s.dmA && (s.dmA === k || (s.dmA === 'e' && /^e\d+$/.test(k)));
        return `<g data-p="${k}"><rect class="bm-p ${hid ? 'q' : cls}${sel.k === k ? ' hi' : ''}" x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}"${c && !hid ? ` style="fill:${c}"` : ''}/>` +
          (showT === false ? '' : W1.textSVG(r[0] + r[2] / 2, r[1] + r[3] / 2 + 2, t, hid ? 40 * tz * kz : W1.fitSize(t, r[2], Math.min(r[3] * 0.62, 36 * tz * kz)), hid ? 'qtxt' : ans ? 'atxt' : 'bm-lab')) + '</g>';
      };
      const grip = (k, r) => `<rect class="bm-end" data-end="${k}" x="${r[0] + r[2] - 16}" y="${r[1] - 6}" width="32" height="${r[3] + 12}" rx="8"/><line class="bm-grip" x1="${r[0] + r[2] - 4}" x2="${r[0] + r[2] - 4}" y1="${r[1] + 26}" y2="${r[1] + r[3] - 26}"/><line class="bm-grip" x1="${r[0] + r[2] + 4}" x2="${r[0] + r[2] + 4}" y1="${r[1] + 26}" y2="${r[1] + r[3] - 26}"/>`;
      if (s.mode === 'partwhole') {
        g += cell('w', L.R.w, 'w', L.it[0].v);
        L.it.slice(1).forEach((p, i) => { g += cell(p.k, L.R[p.k], 'c' + (i % 4), p.v); });
        L.it.slice(1).forEach(p => { if (!p.q) grips += grip(p.k, L.R[p.k]); });
        if (Array.isArray(s.m.labels)) L.it.slice(1).forEach((p, i) => { if (s.m.labels[i] != null) { const r = L.R[p.k]; g += W1.textSVG(r[0] + r[2] / 2, L.extra.ly, String(s.m.labels[i]), W1.fitSize(s.m.labels[i], r[2], 30 * tz), 't-muted'); } });
      } else if (s.mode === 'compare') {
        const bs = L.it.filter(x => x.k[0] === 'b');
        bs.forEach((b, j) => { const r = L.R[b.k]; if (isName(b.label)) g += W1.textSVG(LW / 2, r[1] + r[3] / 2, b.label, W1.fitSize(b.label, LW - 24, 32 * tz * kz), 'bm-lab'); g += cell(b.k, r, 'c' + (j % 4), b.v); if (!b.q) grips += grip(b.k, r); });
        if (L.R.d) {
          const r = L.R.d, d = L.it.find(x => x.k === 'd'), hid = this.hidden(ctx, 'd'), t = hid ? '?' : txt(s, d.v), lg = L.extra.long;
          g += `<line class="bm-dash" x1="${lg[0] + lg[2]}" x2="${lg[0] + lg[2]}" y1="16" y2="${L.H - 12}"/>`;
          g += `<g data-p="d"><rect class="bm-gap${hid ? ' q' : ''}${sel.k === 'd' ? ' hi' : ''}" x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}"${s.col.d ? ` style="fill:${s.col.d};fill-opacity:.5"` : ''}/>` + W1.textSVG(r[0] + r[2] / 2, r[1] + r[3] / 2 + 2, t, hid ? 40 * tz * kz : W1.fitSize(t, r[2], 34 * tz * kz), hid ? 'qtxt' : ctx.mode === 'show' && !d.q ? 'bm-lab' : 'atxt') + '</g>';
        }
      } else {
        const t = L.it.find(x => x.k === 't'), gi = L.it.find(x => x.k === 'g'), e = L.it.find(x => x.k === 'e');
        g += cell('t', L.R.t, 'w', t.v);
        Object.keys(L.R).filter(k => /^e\d+$/.test(k)).forEach(k => { g += cell(k, L.R[k], 'c0', e.v, L.R[k][2] >= 30); });
        if (L.R.rest) { const r = L.R.rest; g += `<g data-p="g"><rect class="bm-p q" x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}"/>` + W1.textSVG(r[0] + r[2] / 2, r[1] + r[3] / 2, '. . .', 36 * kz, 'qtxt') + '</g>'; }
        // the brace under the equal parts, and "n groups"
        const by = L.extra.by, bq = by + 20, ty = by + 64;
        g += `<path class="bm-br" d="M${X} ${by} v12 Q${X} ${bq} ${X + 10} ${bq} H${X + BW / 2 - 12} Q${X + BW / 2} ${bq} ${X + BW / 2} ${by + 32} Q${X + BW / 2} ${bq} ${X + BW / 2 + 12} ${bq} H${X + BW - 10} Q${X + BW} ${bq} ${X + BW} ${by + 12} v-12"/>`;
        const hid = this.hidden(ctx, 'g'), n = num(gi.v), wd = s.mode === 'share' ? (n === 1 ? 'share' : 'shares') : (n === 1 ? 'group' : 'groups');
        g += `<g data-p="g">` + (hid ? `<rect class="qbox" x="${W / 2 - 140}" y="${ty - 22}" width="80" height="44" rx="10"/>` + W1.textSVG(W / 2 - 100, ty, '?', 32 * tz, 'qtxt') : W1.textSVG(W / 2 - 100, ty, txtOf(s, gi), 32 * tz, s.dmA === 'g' ? 'atxt' : 'bm-lab')) +
          `<text x="${W / 2 - 50 + 8 * (tz - 1)}" y="${ty + 1}" font-size="${30 * tz}" dominant-baseline="middle" class="t-muted" pointer-events="none">${wd}</text></g>`;
      }
      g += grips;      // the resize handles on top (the compare gap starts where a bar ends)
      const uw = W1.unitWord(s.unit) && !L.it.some(x => typeof x.v === 'string' && /[a-z]/i.test(x.v)) ? W1.unitWord(s.unit) : ''; if (uw) g += `<text x="${W / 2}" y="${L.H - 22}" font-size="${30 * tz}" text-anchor="middle" dominant-baseline="middle" class="t-muted">${esc(uw)}</text>`;
      // the player's own .atxt rule (36px) would win over the drawing's size: keep each answer number at its size
      g = g.replace(/font-size="([\d.]+)"([^>]*?)class="atxt"/g, (m, f, mid) => `font-size="${f}"${mid}class="atxt" style="font-size:${f}px"`);
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${L.H}" xmlns="${NS}" role="img" aria-label="Bar model">${g}</svg>`;
      ctx.minFs = 32 * tz; size(ctx, W, L.H);
    },
    parts: '[data-p]',
    partLabel: (ctx, el) => { const k = el.dataset.p, x = item(ctx.s, k.replace(/^e\d+$/, 'e')); return x ? x.label : 'Part'; },
    part: (ctx, el) => { const c = el.closest && el.closest('.wyt [data-p]'); return c ? c.dataset.p : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // split part i of the part-whole bar into k equal parts (the values become value / k)
    split(s, i, k) {
      const it = solve(s).find(x => x.k === 'p' + i), v = num(it.v); if (!fin(v)) return false;
      const each = Math.round(v / k * 1000) / 1000, ps = s.m.parts.slice();
      ps.splice(i, 1, ...new Array(k).fill(each)); s.m.parts = ps;
      const c = s.col['p' + i]; const col = {}; Object.keys(s.col).forEach(id => { const m = id.match(/^p(\d+)$/); if (!m) { col[id] = s.col[id]; return; } const j = +m[1]; if (j < i) col[id] = s.col[id]; else if (j > i) col['p' + (j + k - 1)] = s.col[id]; });
      if (c) for (let j = 0; j < k; j++) col['p' + (i + j)] = c; s.col = col;
      if (Array.isArray(s.m.labels)) s.m.labels.splice(i, 1, ...new Array(k).fill(s.m.labels[i]));
    },
    // a tap acts at once (no pop-up): a "?" shows; a part is picked (its − / + and Hide under the picture)
    tap(ctx, el) {
      TK.closePops();
      const p = el.closest && el.closest('[data-p]'); if (!p) return;
      const k = p.dataset.p, kk = /^e\d+$/.test(k) ? 'e' : k;
      if (this.hidden(ctx, kk)) return ctx.act(() => { ctx.s.rev[kk] = true; ctx.sel = { k }; });
      ctx.sel = { k }; ctx.draw();
    },
    isQ(ctx, k) { const x = item(ctx.s, k); return !!x && x.q; },
    mount(ctx) {
      const { v } = ctx;
      // drag a part's right end: its value in whole numbers (the units per pixel come from the drawing)
      let g = null;
      v.box.addEventListener('pointerdown', e => {
        const h = e.target.closest && e.target.closest('[data-end]'); if (!h || e.button) return;
        e.stopPropagation(); const k = h.dataset.end, L = layout(ctx.s), r = L.R[k], x = item(ctx.s, k), n = num(x.v); if (!fin(n) || n <= 0) return;
        g = { k, r, n, per: r[2] / n, p0: TK.util.svgPt(ctx.svg(), e)[0], moved: false }; v.box.setPointerCapture(e.pointerId); h.classList.add('on');
      }, true);
      v.box.addEventListener('pointermove', e => {
        if (!g) return; e.stopPropagation(); const dx = TK.util.svgPt(ctx.svg(), e)[0] - g.p0;
        const n = Math.max(1, Math.round((g.r[2] + dx) / g.per)); if (n === g.cur) return;
        if (!g.moved) { TK.closePops(); ctx.save(); g.moved = true; }
        g.cur = n; this.resize(ctx.s, g.k, n); ctx.draw(); ctx.toast(`${item(ctx.s, g.k).label}: ${txtOf(ctx.s, item(ctx.s, g.k), n)}`);
      }, true);
      const end = e => { if (!g) return; e.stopPropagation(); const G0 = g; g = null; if (!G0.moved && e.type === 'pointerup') { const el = v.box.querySelector(`[data-p="${G0.k}"]`); if (el) this.tap(ctx, el, TK.util.pt(e)); } else ctx.draw(); };
      v.box.addEventListener('pointerup', end, true); v.box.addEventListener('pointercancel', end, true);
      W1.gestures(ctx, { noRing: () => true });
    },
    resize(s, k, n) {
      const x = item(s, k); x.set(n);
      if (s.mode === 'partwhole') { const it = solve(s); if (!it.slice(1).some(p => p.q) && !isQ(s.m.whole) && fin(num(s.m.whole))) s.m.whole = sum(it.slice(1).map(p => num(p.v))); }
      if (s.mode === 'compare' && s.m.diff != null && !isQ(s.m.diff) && s.m.bars.length >= 2) { const a = num(item(s, 'b0').v), b = num(item(s, 'b1').v); if (fin(a) && fin(b)) s.m.diff = Math.abs(a - b); }
    },
    pC(ctx, k) { const L = layout(ctx.s), r = L.R[k] || L.R.w || L.R.t || L.R.b0; return P2S(ctx, r[0] + r[2] / 2, r[1] + r[3] / 2); },
    endC(ctx) { const L = layout(ctx.s), k = Object.keys(L.R).find(k => /^(p|b)\d/.test(k) && !item(ctx.s, k).q); if (!k) return null; const r = L.R[k]; return [P2S(ctx, r[0] + r[2], r[1] + r[3] / 2), P2S(ctx, r[0] + r[2] + 60, r[1] + r[3] / 2), P2S(ctx, r[0] + r[2] + 110, r[1] + r[3] / 2)]; },
    help: [
      { demo: 'tap', say: 'Tap a part of the bar, then change it with − and +.', show: ctx => ({ tap: true, pts: [def.pC(ctx, ctx.s.mode === 'compare' ? 'b0' : ctx.s.mode === 'partwhole' ? 'p0' : 'e0')] }) },
      { demo: 'drag', say: 'Drag the right end of a part to make it bigger or smaller.', show: ctx => ({ pts: def.endC(ctx) || [def.pC(ctx, 'w'), def.pC(ctx, 't')] }) },
      { demo: 'split', say: 'Tap a part, then Split this part (in the gear).', show: ctx => ({ tap: true, pts: [def.pC(ctx, ctx.s.mode === 'partwhole' ? 'p0' : 'w')] }) },
      { demo: 'tap', say: 'The gear changes the Model: compare two bars or make equal groups.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
      { demo: 'field', say: 'Tap a ? to see the value.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Cover the answer: keep the "?" and ask what the bar shows before revealing it (👁 shows every value).',
      'Drag a part\'s end to explore: the whole changes with it, or the "?" part takes up the rest.',
      'Split a part into equal parts to move from addition to multiplication (3 parts of 4).',
      'Compare bars line up at the left; the dashed box is the difference.'],
    coach: [
      { at: ctx => { const L = layout(ctx.s), k = Object.keys(L.R).find(k => k !== 'w' && k !== 't') || 'w', r = L.R[k]; return R2S(ctx, r[0], r[1], r[2], r[3]); }, say: 'Tap a part, then use − and + under the bar.', side: 'below' },
      { at: ctx => { const L = layout(ctx.s), k = Object.keys(L.R).find(k => /^(p|b)\d/.test(k) && !item(ctx.s, k).q); if (!k) return null; const r = L.R[k]; return R2S(ctx, r[0] + r[2] - 20, r[1], 40, r[3]); }, say: 'Drag the end of a part to change its size.', side: 'below' },
      HELPBTN],
    solve, layout,
  };
  TK.define(def);
})();
