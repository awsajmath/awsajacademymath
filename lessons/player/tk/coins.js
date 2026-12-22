/* Kit tool: coins (Money: Qatari dirham coins and riyal notes) and its alias money. Keys and set-up keys as before:
   { k: 'coins', coins: [50, 25, 10, 5, 1] (dh; "25 dh", 0.25, old p n d q h), bills | notes: [1, 5, 10, ...] (QR), price ("45 dh",
   "QR 4.50"; a plain number is dirhams unless only notes are shown), total: true (the total shows at once when it is given: with a price; else it is the answer, a "?" shown in blue), grade }.
   Money words by grade (TOOL_SPECS 1.5, as tools.js): up to Grade 2 in dirhams, Grade 3 "QR 1 and 25 dh", Grade 4+ "QR 1.25";
   the coins themselves always say their dirhams ("50 dh") at every grade.
   Generic plain coins (circles with the amount) and notes (rectangles): never the real designs.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a coin or note in the bank (top) = put one on the mat; tap
   one on the mat = swap it for smaller ones (10 dh = 5 dh + 5 dh); drag from the bank onto the mat = a new one there; drag
   one on the mat to move it, back to the bank (or off) to take it away; draw a ring around coins = swap them for 1 coin or
   note (when one is worth the same). Readings: the Price (when there is one), the Total "?" and the Change / Still to pay
   "?". Under the picture: Line them up (biggest first). Behind the gear: Price − / + (5 dh a tap) and Take them all away.
   Show steps: line them up, then each coin lit in turn with its amount and the running total, then the change. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, NS, P2S, R2S, elC, ellipse, HELPBTN, size } = TK.util;
  const W = 1000, TRAY = 236, CR = { 1: 42, 5: 46, 10: 51, 25: 56, 50: 62 }, NW = 150, NH = 74;
  const BREAK = { 5: [1, 1, 1, 1, 1], 10: [5, 5], 25: [10, 10, 5], 50: [25, 25], 100: [50, 50], 500: [100, 100, 100, 100, 100], 1000: [500, 500], 5000: [1000, 1000, 1000, 1000, 1000],
    10000: [5000, 5000], 20000: [10000, 10000], 50000: [20000, 20000, 10000] };
  const isNote = v => v >= 100;
  const dim = v => isNote(v) ? [NW, NH] : [CR[v] * 2 || 80, CR[v] * 2 || 80];
  const G = ctx => W2.gradeNum(ctx.s.grade != null ? ctx.s.grade : (window.LESSON || {}).grade);
  const total = s => s.it.reduce((a, x) => a + x.v, 0);
  const bank = g => W2.DH_COINS.map(v => v).concat((g >= 3 ? W2.QR_NOTES : W2.QR_NOTES.slice(0, 4)).map(v => v * 100));
  function priceDh(s) {
    const p = s.price; if (p == null || p === '') return null;
    const t = String(p).toLowerCase(), n = parseFloat(t.replace(/qr|riyals?|dirhams?|dh|¢|\$|,/g, '')); if (!Number.isFinite(n)) return null;
    if (/dh|dirham|¢/.test(t)) return Math.round(n);
    if (/qr|riyal|\$/.test(t)) return Math.round(n * 100);
    return s.it.length && s.it.every(x => isNote(x.v)) ? Math.round(n * 100) : Math.round(n);
  }
  function layout(s, from) {        // flow the coins on the mat in rows (notes first, then coins, biggest first)
    let x = 20, y = TRAY + 24, rowH = 0;
    s.it.slice(from || 0).forEach(it => {
      const [w, h] = dim(it.v);
      if (x + w > W - 20) { x = 20; y += rowH + 16; rowH = 0; }
      it.x = x + w / 2; it.y = y + h / 2; x += w + 16; rowH = Math.max(rowH, h);
    });
  }
  const H = s => Math.max(TRAY + 240, ...s.it.map(it => it.y + dim(it.v)[1] / 2 + 24));
  // Qatar's own money colors (Tim, 18 Dec: "match actual denominations"): fifth-series notes QR 1 green, 5 brown, 10 blue,
  // 50 red, 100 teal, 200 orange, 500 violet; 1 / 5 / 10 dh coins copper, 25 / 50 dh silver. [fill, edge]; a Magic color wins.
  const REAL = { 1: ['#E3A67C', '#9C5A2E'], 5: ['#E3A67C', '#9C5A2E'], 10: ['#E3A67C', '#9C5A2E'], 25: ['#DADEE3', '#7D858F'], 50: ['#DADEE3', '#7D858F'],
    100: ['#CDE8C4', '#3E8E41'], 500: ['#E8D2B8', '#8B5A2B'], 1000: ['#C8DAF2', '#2F5FA8'], 5000: ['#F4C7C2', '#B83A32'],
    10000: ['#BFE5E3', '#1F8A86'], 20000: ['#F9D3AC', '#D2691E'], 50000: ['#DDCCEE', '#6E4A9E'] };
  const paint = (v, cc) => { const c = REAL[v]; return cc ? ` style="fill:${cc}"` : c ? ` style="fill:${c[0]};stroke:${c[1]}"` : ''; };
  const edge = (v, cc) => { const c = REAL[v]; return !cc && c ? ` style="stroke:${c[1]}"` : ''; };
  const ink = (v, cc) => !cc && REAL[v] ? ' style="fill:#1A1614"' : '';
  function coinSVG(ctx, v, x, y, attrs, cc) {
    const g = G(ctx);
    if (isNote(v)) return `<g class="mo-note" ${attrs}><rect class="n" x="${x - NW / 2}" y="${y - NH / 2}" width="${NW}" height="${NH}" rx="8"${paint(v, cc)}/>` +
      `<rect class="r" x="${x - NW / 2 + 7}" y="${y - NH / 2 + 7}" width="${NW - 14}" height="${NH - 14}" rx="5"${edge(v, cc)}/>` +
      `<text class="mo-t"${ink(v, cc)} x="${x}" y="${y + 1}" font-size="${String(v / 100).length > 2 ? 28 : 32}" text-anchor="middle" dominant-baseline="middle">QR ${(v / 100).toLocaleString('en-US')}</text></g>`;
    // every grade: a coin says its dirhams, "50" over "dh" (tool audit 18 Dec: Grade 4+ coins said 0.50 / 0.25 while
    // others said 50 dh; Qatar's coins are dirhams). The totals still follow the grade's money words.
    void g; const r = CR[v] || 40, t = String(v), fs = r * (t.length > 1 ? 0.78 : 0.9);
    return `<g class="mo-coin" ${attrs}><circle class="c" cx="${x}" cy="${y}" r="${r}"${paint(v, cc)}/><circle class="r" cx="${x}" cy="${y}" r="${r - 6}"${edge(v, cc)}/>` +
      `<text class="mo-t"${ink(v, cc)} x="${x}" y="${y - r * 0.12}" font-size="${fs}" text-anchor="middle" dominant-baseline="middle">${t}</text><text class="mo-t"${ink(v, cc)} x="${x}" y="${y + r * 0.5}" font-size="${r * 0.46}" text-anchor="middle" dominant-baseline="middle">dh</text>` + '</g>';
  }
  function bankPos(g) {        // coins in the top row, then 2 notes; the other notes in the second row
    const B = bank(g), out = {};
    let x = 24; B.filter(v => !isNote(v)).forEach(v => { const r = CR[v]; out[v] = [x + r, 74]; x += 2 * r + 22; });
    B.filter(isNote).forEach((v, i) => { out[v] = i < 2 ? [x - 4 + NW / 2 + i * (NW + 14), 74] : [24 + NW / 2 + (i - 2) * (NW + 16), 180]; });
    return out;
  }
  const BL = x => `<span style="color:var(--dm-blue)">${TK.util.esc(x)}</span>`;          // an answer: blue
  const word = (v, ctx) => { void ctx; return isNote(v) ? 'QR ' + (v / 100).toLocaleString('en-US') + ' note' : v + ' dh coin'; };
/*DM*/
  /* ---------------- Show me (Tim, 22 Dec: every Best tool works through its own problems, step by step, animated)
     The problem's money on one clean picture (rows of notes and coins, no bank). planOf reads the words, finds the kind of
     problem, and works it out; the result must be the problem's answer, else no plan:
       count    how much money: biggest first, notes then coins, a running total under each one (100 dh = QR 1 at the end)
       add      two or three amounts: riyals with riyals, dirhams with dirhams, trade 100 dh for QR 1
       up       change, how much is left, how much more: count on from the price to the money paid with real notes and coins
       compare  2 or 3 sets: count each set, then say which is more / the same / worth the amount asked
       many     how many of one coin make an amount        make     choose coins that make an amount (1 or 2 ways)
       toDh / toQR   QR 1 = 100 dh                         find     read each coin or note, ring the one asked for */
  const SM = window.AwsajSM, FACE = [50000, 20000, 10000, 5000, 1000, 500, 100, 50, 25, 10, 5, 1], INK = '#1d2733';
  const CC = { o: ['#ffd8b5', '#e07a1f'], g: ['#cdeedb', '#1e8a4c'], y: ['#fde68a', '#d4a514'], a: ['#fff', '#1857b8'], n: ['#fff', '#1d2733'] };
  // amounts written in words or on the slide's own coins: "QR 3 and 20 dh", "QR 2.50", "50dh25dh", "QR 1010 riyals" (a note)
  function tidy(t) { return String(t || '').replace(/QR (\d+?)\1 ?riyals?(?:\1\1)?/g, (m, n) => ` QR ${n} | `).replace(/QR (500|200|100|50|10|5|1)(50|25|10|5|1) ?dh/g, 'QR $1 | $2 dh ').replace(/(\d)dh/g, '$1 dh ').replace(/−/g, '-').replace(/\s+/g, ' '); }
  function amts(t) {
    const out = [], re = /QR ?(\d[\d,]*(?:\.\d\d?)?)(?!\d)(?: ?and (\d+) dh)?|(\d+) riyals? and (\d+) (?:dirhams?|dh)|(\d[\d,]*) ?(?:dh\b|dirhams?)|(\d[\d,]*) riyals?/g; let m; const n = x => +String(x).replace(/,/g, '');
    while ((m = re.exec(t))) out.push({ v: Math.round(m[1] != null ? n(m[1]) * 100 + (m[2] ? +m[2] : 0) : m[3] != null ? n(m[3]) * 100 + +m[4] : m[5] != null ? n(m[5]) : n(m[6]) * 100), i: m.index, e: re.lastIndex, raw: m[0] });
    return out;
  }
  const split = (v, cap) => { const L = []; for (const f of FACE) while (v >= f && f <= (cap || 1e9)) { L.push(f); v -= f; } return L; };
  const sum = L => L.reduce((a, b) => a + b, 0);
  const tw = (t, fs) => String(t).length * fs * 0.56;
  // ---- the picture: rows of money; every item keeps its id from step to step, so what is in both pictures slides
  function layDm(D) {
    const W0 = 620, rows = D.rows, labW = Math.max(0, ...rows.map(r => r.lab ? tw(r.lab, 25) + 26 : 0)), totW = Math.max(0, ...rows.map(r => r.tot ? tw(r.tot.t, 27) + 34 : 0)), foot = D.foot ? 64 : 0, any = r => r.it.some(x => x.run != null);
    const calc = k => { let y = 10; const pos = {}, R = [];
      rows.forEach(r => { const x0 = 8 + labW, x1 = W0 - 8 - totW; let x = x0, lh = 0, line = []; const y0 = y, rl = any(r) ? 36 : 0, pad = D.box || r.hit ? 8 : 0; y += pad;
        const end = () => { if (!line.length) return; const w = x - x0 - 10, dx = labW ? 0 : Math.max(0, (x1 - x0 - w) / 2); line.forEach(p => { p.x += dx; p.y = y + lh / 2; p.ry = y + lh + 21; }); y += lh + rl + 10; line = []; x = x0; lh = 0; };
        r.it.forEach(it => { const h = it.t != null ? 50 : isNote(it.v) ? 58 * k : 2 * k * (CR[it.v] || 40) * 0.72, w = it.t != null ? tw(it.t, 26) + 28 : isNote(it.v) ? 118 * k : h, sw = Math.max(w, it.run != null ? tw(it.run, 24) + 4 : 0);
          if (line.length && x + sw > x1) end();
          const p = { x: x + sw / 2, w, h, k, it }; pos[it.id] = p; line.push(p); x += sw + 10; lh = Math.max(lh, h + (it.ok ? 12 : 0)); });
        end(); if (!r.it.length) y += 56; y += pad; R.push({ r, y0, y1: y - 10 }); y += 8; });
      return { pos, R, y }; };
    let k = 1.55, L = calc(k); while (k > 0.5 && L.y + foot > 318) { k -= 0.05; L = calc(k); }
    return Object.assign(L, { W: W0, H: L.y + foot, x1: W0 - 8 - totW, totW, foot });
  }
  const txt = (x, y, t, fs, c, an, at) => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${fs}" font-weight="800" fill="${c || INK}" text-anchor="${an || 'middle'}" dominant-baseline="middle" ${at || ''}>${TK.util.esc(t)}</text>`;
  function boxT(x, y, w, h, t, fs, c, at) { return `<g ${at || ''}><rect x="${(x - w / 2).toFixed(1)}" y="${(y - h / 2).toFixed(1)}" width="${w.toFixed(1)}" height="${h}" rx="11" fill="${CC[c][0]}" stroke="${CC[c][1]}" stroke-width="3"/>${txt(x, y + 1, t, fs, c === 'a' ? '#1857b8' : INK)}</g>`; }
  function drawDm(ctx, D) {
    const L = layDm(D); let g = '';
    L.R.forEach((o, i) => { const mid = (o.y0 + o.y1) / 2, r = o.r;
      if (r.hit) g += `<rect data-hit="${i}" x="3" y="${o.y0}" width="${L.W - 6}" height="${o.y1 - o.y0}" rx="14" fill="#eaf2ff" stroke="#1857b8" stroke-width="5"/>`;
      if (r.lab) g += txt(12, mid, r.lab, 25, r.lc ? CC[r.lc][1] : INK, 'start', `data-lab="${i}"`);
      if (r.tot) g += boxT(L.x1 + L.totW / 2, mid, L.totW - 14, 48, r.tot.t, 27, r.tot.c || 'n', `data-tot="${i}"`); });
    Object.keys(L.pos).forEach(id => { const p = L.pos[id], it = p.it, s = isNote(it.v) ? p.h / NH : p.h / (2 * (CR[it.v] || 40));
      const body = it.t != null ? boxT(p.x, p.y, p.w, 50, it.t, 26, it.c || 'y') : `<g transform="translate(${p.x.toFixed(1)} ${p.y.toFixed(1)}) scale(${s.toFixed(3)})">${coinSVG(ctx, it.v, 0, 0, '', null)}</g>`;
      g += `<g data-id="${id}"${it.dim ? ' opacity="0.3"' : ''}>${body}${it.x ? `<path d="M${p.x - p.w / 2} ${p.y + p.h / 2}L${p.x + p.w / 2} ${p.y - p.h / 2}" stroke="#c0392b" stroke-width="6" stroke-linecap="round"/>` : ''}</g>`;
      if (it.ok) g += `<rect data-ok="${id}" x="${(p.x - p.w / 2 - 6).toFixed(1)}" y="${(p.y - p.h / 2 - 6).toFixed(1)}" width="${(p.w + 12).toFixed(1)}" height="${(p.h + 12).toFixed(1)}" rx="${isNote(it.v) ? 12 : p.h / 2 + 6}" fill="none" stroke="#1857b8" stroke-width="5"/>`;
      if (it.run != null) g += txt(p.x, p.ry, it.run, 24, it.rc ? CC[it.rc][1] : INK, 'middle', `data-run="${id}"`); });
    if (D.foot) { const w = Math.min(L.W - 12, tw(D.foot.t, 32) + 44); g += boxT(L.W / 2, L.H - 32, w, 54, D.foot.t, 32, D.foot.c || 'n', 'data-foot="1"'); }
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${L.W} ${L.H.toFixed(1)}" xmlns="${NS}" role="img" aria-label="Money">${g}</svg>`; size(ctx, L.W, L.H);
  }
  // a step's moves: money in both pictures slides to its new place, new money is put down one at a time, and as each one is
  // counted (a ring round it) its running total comes in
  function moveDm(P0, D) {
    return (q, svg) => {
      const A = P0 ? layDm(P0) : { pos: {} }, N = layDm(D), el = (k, id) => svg.querySelector(`[data-${k}="${id}"]`), nw = [], mv = [], rn = [], ok = [];
      Object.keys(N.pos).forEach(id => { const a = A.pos[id], b = N.pos[id]; if (!a) nw.push(id); else if (Math.abs(a.x - b.x) + Math.abs(a.y - b.y) > 2) mv.push(id); if (b.it.run != null && !(a && a.it.run === b.it.run)) rn.push(id); if (b.it.ok && !(a && a.it.ok)) ok.push(id); });
      let first = 1;
      mv.forEach(id => { const a = A.pos[id], b = N.pos[id], s = a.h / b.h; q.to(el('id', id), [{ transform: `translate(${(a.x - s * b.x).toFixed(1)}px,${(a.y - s * b.y).toFixed(1)}px) scale(${s.toFixed(3)})`, transformOrigin: '0 0' }, { transform: 'translate(0px,0px) scale(1)', transformOrigin: '0 0' }], { ms: 900, with: !first }); first = 0; });
      const gap = n => Math.min(520, 3200 / Math.max(1, n)), rNew = rn.filter(id => nw.includes(id)), rOld = rn.filter(id => !nw.includes(id));
      if (nw.length) { q.appear(nw.map(id => el('id', id)), { gap: gap(nw.length) }); if (rNew.length) q.appear(nw.map(id => el('run', id)).map(x => x || document.createElementNS(NS, 'g')), { gap: gap(nw.length), with: true }); }
      if (rOld.length) { q.ring(rOld.map(id => el('id', id).firstElementChild), { gap: gap(rOld.length) }); q.appear(rOld.map(id => el('run', id)), { gap: gap(rOld.length), with: true }); }
      if (ok.length) q.draw(ok.map(id => el('ok', id)), { gap: 300 });
      const S = r => r ? JSON.stringify([r.lab, r.tot, r.hit]) : '', lb = [], ho = []; D.rows.forEach((r, i) => { const b = P0 && P0.rows[i]; if (S(r) === S(b)) return; if (r.lab && !(b && b.lab === r.lab)) lb.push(el('lab', i)); if (r.tot && !(b && JSON.stringify(b.tot) === JSON.stringify(r.tot))) lb.push(el('tot', i)); if (r.hit && !(b && b.hit)) ho.push(el('hit', i)); });
      if (lb.length) q.fade(lb.filter(Boolean)); if (ho.length) q.fade(ho);
      if (D.foot && !(P0 && P0.foot && P0.foot.t === D.foot.t)) q.fade(el('foot', 1));
      return q;
    };
  }
  const plan = (kind, eq, L, P0) => { L = L.filter(Boolean); return { kind, eq, steps: L.map((x, i) => ({ say: x.say, run: S => { S.dm = x.D; }, mo: moveDm(i ? L[i - 1].D : P0 || null, x.D) })) }; };

  function planOf(s, I) {
    if (!I) return null;
    const { y, o, g, a } = SM, cfgIt = s.it.map(x => x.v), blank = !I.text, T = tidy(blank ? I.how.join(' ') : I.text).replace(/^.{0,60}\((?:riyals and dirhams|US: dollars & cents|QR riyals|dirhams)\)/, ''), Q = T.toLowerCase(), ansT = tidy(I.answer), dec = /QR ?\d+\.\d\d/.test(T + ' ' + ansT) || /\b0\.\d\d/.test(T), sep = t => dec ? t : t.replace(/(\d)\.(\d)/g, '$1. $2'), near = sep(tidy(I.exact ? I.answer : [I.answer].concat(I.how, I.tp).join(' ; ')));
    const L = amts(T), inDh = v => new RegExp('(^|\\D)' + v + ' ?(dh|dirham)').test(ansT.replace(/,/g, '')) || (/dirhams?|\bdh\b/.test(Q) && !/QR|riyal/.test(T));
    const M = v => v % 100 && !dec && v < 100 || inDh(v) ? v.toLocaleString('en-US') + ' dh' : dec ? 'QR ' + (v / 100).toLocaleString('en-US', v % 100 ? { minimumFractionDigits: 2 } : {}) : v % 100 ? `QR ${Math.floor(v / 100).toLocaleString('en-US')} and ${v % 100} dh` : v ? 'QR ' + (v / 100).toLocaleString('en-US') : '0 dh';
    const AV = amts(near).map(x => x.v), bare = (near.replace(/,(?=\d{3})/g, '').match(/\d+(?:\.\d+)?/g) || []).map(Number), qrOnly = /QR|riyal/.test(T) && !/\bdh\b|dirham/.test(T);
    const AL = I.exact || /^\W*(coins|dirhams|notes|riyals)\b/i.test(I.how[I.how.length - 1] || '') ? [] : amts(sep(tidy(I.how[I.how.length - 1] || ''))).map(x => x.v), ok = v => (AL.length === 1 && AL[0] > v ? false : 1) && AV.includes(v) || bare.some(n => Math.abs(n - v) < 1e-6 && !qrOnly) || (qrOnly || /QR|riyal/.test(T + near)) && bare.some(n => Math.abs(n * 100 - v) < 1e-6);
    const yn = (I.answer.match(/\b(true|false|yes|no)\b/i) || I.how.join(' ').match(/circle (true|false|yes|no)\b/i) || [])[1], YN = yn ? yn[0].toUpperCase() + yn.slice(1).toLowerCase() : '', isT = /true|yes/i.test(yn || ''), asksTF = /true or false|true false|yes ?no|yes or no|is \w+ right|do they make|yes no\b/i.test(T);
    if (asksTF && !yn) return null;
    const lst = (R, n) => R.length > 7 ? `${R.slice(0, 3).join(', ')} ... ${R[R.length - 1]}` : R.join(', ');
    const word = v => isNote(v) ? 'note' : 'coin', nm = v => isNote(v) ? `QR ${v / 100}` : `${v} dh`, mk = (vs, p, x) => vs.map((v, i) => Object.assign({ id: p + i, v }, x)), S5 = v => isNote(v) ? v / 100 : v;
    const srt = vs => vs.slice().sort((p, q) => q - p), same = vs => vs.length > 1 && vs.every(v => v === vs[0]);
    // items with their running totals (notes in riyals, coins in dirhams, each section from 0)
    const runs = (it, c) => { let n = 0, d = 0; return it.map(x => { if (x.t != null) return x; const nt = isNote(x.v); if (nt) n += x.v / 100; else d += x.v; return Object.assign({}, x, { run: nt ? 'QR ' + n : String(d), rc: c || (nt ? 'o' : 'g') }); }); };
    const nums = it => it.map(x => String(x.run).replace('QR ', ''));

    /* find: "Circle the 10 dh coin", the note worth the most, "What is this note?" */
    { const m = T.match(/circle the (?:QR (\d+) note|(\d+) dh coin)/i), most = /(note|coin) (?:is )?(?:worth|with|has) (?:the )?(most|more|greater|greatest)|greater value|which (note|coin) (is worth more|has the greater)/i.test(T), one = cfgIt.length === 1 && /what is this (note|coin)|how much is this/i.test(T);
      const lo = /(?:smallest|least) value|worth (?:the )?least/i.test(T), t = m ? (m[1] ? +m[1] * 100 : +m[2]) : lo ? Math.min(...cfgIt) : most ? Math.max(...cfgIt) : one ? cfgIt[0] : 0;
      if (t && cfgIt.includes(t) && cfgIt.length <= 6 && !same(cfgIt) && !asksTF) {
        const mix = most && cfgIt.some(isNote) && cfgIt.some(v => !isNote(v)), it = mk(cfgIt, 'c'), k = cfgIt.indexOf(t); if (one ? !ok(t) : most && !ok(t)) return null;
        return plan('find', d => `${EQ0(lo ? 'Worth the least' : most ? 'Worth the most' : one ? 'This ' + word(t) : 'Find ' + nm(t))}${TK.EQ.a(nm(t), d)}`, [
          { say: one ? `Look at the ${word(t)}. Find the number on it.` : `Look at the money. Read the number on each one.`, D: { rows: [{ it }] } },
          !one && { say: mix ? `Change riyals to dirhams: ${o(cfgIt.filter(isNote).map(v => `${nm(v)} = ${v} dh`).join(', '))}.` : `Read them: ${o(cfgIt.map(nm).join(', '))}.`, D: { rows: [{ it: it.map(x => Object.assign({}, x, { run: mix ? x.v + ' dh' : nm(x.v) })) }] } },
          { say: `${mix ? `${t} is more than ${Math.min(...cfgIt)}. ` : lo ? `${S5(t)} is the smallest number. ` : most ? `${S5(t)} is the greatest number. ` : one ? `The number is ${o(S5(t))}. ` : ''}${one ? `It is a ${a(nm(t) + ' ' + word(t))}` : `Circle the ${a(nm(t) + ' ' + word(t))}`}.` + SM.end(`The number tells how much the ${word(t)} is worth.`, `This ${word(t)} is <b>${nm(t)}</b>.`), D: { rows: [{ it: it.map((x, i) => Object.assign({}, x, { run: mix ? x.v + ' dh' : nm(x.v), ok: i === k })) }] } }]);
      } }

    { const m = T.match(/(how many|circle all the) (?:QR (\d+) notes|(\d+) dh coins)(?=\?|\.)/i), t = m ? (m[2] ? +m[2] * 100 : +m[3]) : 0, n = cfgIt.filter(v => v === t).length;
      if (n > 1 && n < cfgIt.length && !/worth|make/i.test(T)) { if (!bare.includes(n)) return null; let k = 0; const it = mk(cfgIt, 'c'); return plan('find', d => `${EQ0(nm(t) + ' ' + word(t) + 's')}${TK.EQ.a(n, d)}`, [
        { say: `Read the number on each ${word(t)}. We look for ${y(nm(t))}.`, D: { rows: [{ it }] } },
        { say: `Circle each ${o(nm(t))} ${word(t)}. Count them: ${o(lst(Array.from({ length: n }, (_, i) => i + 1)))}.`, D: { rows: [{ it: it.map(x => x.v === t ? Object.assign({}, x, { ok: 1, run: String(++k), rc: 'o' }) : x) }] } },
        { say: `There are ${a(n + ' ' + word(t) + 's')} of ${nm(t)}.` + SM.end('We only count the ones with this number.', `<b>${n}</b> ${word(t)}s are ${nm(t)}.`), D: { rows: [{ it: it.map(x => x.v === t ? Object.assign({}, x, { ok: 1 }) : Object.assign({}, x, { dim: 1 })) }], foot: { t: `${n} ${word(t)}s`, c: 'a' } } }]); } }
    if (/how many coins\? how many notes/i.test(T)) { const N = cfgIt.filter(isNote).length, C = cfgIt.length - N, it = mk(cfgIt, 'c'), D = (cn, nt, f) => { let p = 0, q = 0; return { rows: [{ it: it.map(x => !isNote(x.v) ? (cn ? Object.assign({}, x, { run: String(++p), rc: 'o' }) : x) : nt ? Object.assign({}, x, { run: String(++q), rc: 'g' }) : x) }], foot: f && { t: `${C} coins, ${N} notes`, c: 'a' } }; };
      return ok(C) && ok(N) ? plan('find', d => `${EQ0('Coins and notes')}${TK.EQ.a(`${C} and ${N}`, d)}`, [{ say: 'Coins are round. Notes are paper.', D: D(0, 0) }, { say: `Count the coins: ${o(C)}.`, D: D(1, 0) }, { say: `Count the notes: ${g(N)}.`, D: D(1, 1) }, { say: `There are ${a(C + ' coins')} and ${a(N + ' notes')}.` + SM.end('We count each kind one time.', `<b>${C}</b> coins and <b>${N}</b> notes.`), D: D(1, 1, 1) }]) : null; }

    /* the problem's own sets: runs of coins with a letter after them, or a name before them */
    const sets = (() => { const R = [], tk = amts(T); tk.forEach(x => { const p = R[R.length - 1], gap = p ? T.slice(p.e, x.i) : ''; if (p && /^[\s|,]*$/.test(gap)) { p.vs.push(x.v); p.e = x.e; } else R.push({ vs: [x.v], i: x.i, e: x.e }); });
      const pre = R.some(r => /(^|[^A-Za-z])A$/.test(T.slice(0, r.i).trim())) && !R.some(r => /^[\s|]*A(?![a-z])/.test(T.slice(r.e)));
      R.forEach(r => { const af = !pre && T.slice(r.e).match(/^[\s|]*([A-C])(?![a-z'])/), bf = T.slice(0, r.i).match(/([A-Z][a-z]+|\d+ coins|[A-C])\s*$/); r.lab = af ? af[1] : bf && !/^(Circle|Write|Find|Count|Pay|Cost|Total)$/.test(bf[1]) ? bf[1] : ''; });
      const G0 = R.filter(r => r.lab && r.vs.every(v => FACE.includes(v)) && (r.vs.length > 1 || /^[A-C]$|coins/.test(r.lab))); return G0.length >= 2 && new Set(G0.map(r => r.lab)).size === G0.length ? G0.slice(0, 3) : null; })();
    // "Noor has a QR 5 note and 2 coins of 50 dh. Omar has 3 notes of QR 1 and ..."
    const inWords = t => { const vs = [], re = /(\d+|an?|one|two|three) (?:(?:notes?|coins?) of )?(QR \d+|\d+ dh) ?(notes?|coins?)?/gi; let m; while ((m = re.exec(t))) { const n = { a: 1, an: 1, one: 1, two: 2, three: 3 }[m[1].toLowerCase()] || +m[1], v = amts(m[2])[0].v; if (!FACE.includes(v) || n > 12 || !/note|coin/.test(m[0])) return null; for (let i = 0; i < n; i++) vs.push(v); } return vs.length ? vs : null; };
    let grp = sets; if (!grp && /who has more|which is more|more money/i.test(T)) { const P = T.split(/(?<=\.)\s/).map(z => ({ lab: (z.match(/([A-Z][a-z]+) has/) || [])[1], vs: inWords(z) })).filter(z => z.lab && z.vs); if (P.length === 2) grp = P; }
    if (!grp && /which is more|bigger total/i.test(T)) { const u = [...new Set(cfgIt)]; if (u.length === 2) grp = u.map((v, i) => ({ lab: 'AB'[i], anon: 1, vs: cfgIt.filter(x => x === v) })); }
    if (!grp && /<, >/.test(T) && L.length === 2) grp = L.map((x, i) => ({ lab: 'AB'[i], anon: 1, amt: 1, vs: split(x.v) }));
    const not = /not (?:QR )?\d/i.test(T); if (!grp && I.opts.length >= 2 && I.opts.length <= 4) { const G1 = I.opts.map(z => ({ lab: z.id, vs: /\+/.test(z.t) && !/dh|QR/.test(z.t) ? TK.numsIn(z.t) : amts(tidy(z.t)).map(x => x.v) })); if (G1.every(r => r.vs.length > 1 && r.vs.every(v => FACE.includes(v)))) grp = G1; }
    if (grp && grp.some(r => r.vs.length > 12)) return null;
    if (grp && /more|greater|less|<|worth|same|who|makes?|which shows|equal/i.test(T) && !/how many|how much more|altogether/i.test(T)) {
      const tot = grp.map(r => sum(r.vs)), tg = (T.match(/(?:worth(?: the same as)?|shows?|makes?|not) (QR \d+(?: and \d+ dh)?|\d+ (?:dh|dirhams|riyals)(?: and \d+ dirhams)?)/i) || [])[1], tv = tg ? amts(tidy(tg))[0].v : null;
      const row = (r, i, on, hit) => ({ lab: r.anon ? null : r.lab, it: on ? runs(mk(srt(r.vs), 'r' + i + '_')) : mk(srt(r.vs), 'r' + i + '_'), tot: on ? { t: M(tot[i]), c: 'n' } : null, hit });
      const say = (r, i) => { const it = runs(mk(srt(r.vs), 'q')), n = nums(it), c = i ? g : o; return `${r.amt ? (i ? 'Look at the second amount' : 'Look at the first amount') : 'Count ' + (r.anon ? 'the ' + nm(r.vs[0]) + ' coins' : r.lab)}: ${n.length < 2 ? '' : r.vs.some(isNote) && r.vs.some(v => !isNote(v)) ? c('QR ' + sum(r.vs.filter(isNote)) / 100) + ' and ' + c(sum(r.vs.filter(v => !isNote(v))) + ' dh') + '. That is ' : c(lst(n)) + '. That is '}${M(tot[i])}.`; };
      const st = grp.map((r, i) => ({ say: say(r, i), D: { box: 1, rows: grp.map((q, j) => row(q, j, j <= i)) } }));
      let hit, end, res, why, echo; const nmR = i => grp[i].anon ? M(tot[i]) : grp[i].lab;
      if (tv != null) { hit = tot.map(v => (v === tv) !== not); const H = hit.map((z, i) => z ? i : -1).filter(z => z >= 0), an = (ansT || near).replace(/\(.*/, ''); if (!H.length || H.length === hit.length || (H.length > 1 && !/all/i.test(T)) || !hit.every((z, i) => new RegExp('(^|[^A-Za-z])' + nmR(i) + '\\b').test(an) === z || !z && !I.exact)) return null; res = H.map(nmR).join(' and '); end = `We look for ${not ? 'not ' : ''}${M(tv)}. It is ${a(res)}.`; why = not ? `${res} makes ${M(tot[H[0]])}. The others make ${M(tv)}.` : `The coins in ${res} make ${M(tv)}.`; echo = not ? `<b>${res}</b> does not make <b>${M(tv)}</b>.` : `<b>${res}</b> make${H.length > 1 ? '' : 's'} <b>${M(tv)}</b>.`; }
      else if (tot.length === 2) { const [p, q] = tot, less = /\bless\b(?! than)|smaller|fewer/i.test(T) && !/more|greater/i.test(T), h = p === q ? -1 : (p > q) !== less ? 0 : 1; hit = tot.map((v, i) => i === h || h < 0);
        const sym = p > q ? '>' : p < q ? '<' : '='; if (/write <|<, >/i.test(T)) { if (!near.includes(sym)) return null; res = sym; end = `${M(p)} ${a(sym)} ${M(q)}.`; }
        else if (h < 0) { if (!/same|equal|true|yes|=/i.test(near)) return null; res = 'the same'; end = `${M(p)} and ${M(q)} are ${a('the same')}.`; }
        else { if (!asksTF && !new RegExp('(^|[^A-Za-z])' + nmR(h) + '\\b').test(ansT || near)) return null; res = nmR(h); end = `${M(tot[h])} is ${less ? 'less' : 'more'} than ${M(tot[1 - h])}. ${grp[h].anon ? 'Circle' : 'It is'} ${a(res)}.`; }
        why = 'We compare how much it is worth, not how many coins.'; echo = h < 0 ? 'They are <b>the same</b>.' : `<b>${M(tot[h < 0 ? 0 : h])}</b> is ${less ? 'less' : 'more'}.`;
        if (asksTF) { const c = I.claim ? I.claim.say.toLowerCase() : Q, ps = grp.map(r => { const k = c.search(new RegExp('(^|[^a-z0-9])' + r.lab.toLowerCase() + '(?![a-z])')); return k < 0 ? 1e9 : k; }), t = /same|equal/.test(c) ? h < 0 : /more/.test(c) && Math.min(...ps) < 1e9 ? h === (ps[0] < ps[1] ? 0 : 1) : null; if (t == null || t !== isT) return null; end += ` ${a(YN)}.`; res = YN; } }
      else return null;
      st.push({ say: end + SM.end(why, echo), D: { box: 1, rows: grp.map((q, j) => row(q, j, true, hit[j])) } });
      return plan('compare', d => asksTF ? `${EQ0('Is it true?').replace('<span class="eq-op">=</span>', '')}${TK.EQ.a(res, d)}` : tot.length === 2 && tv == null ? `${TK.EQ.g(grp[0].anon ? M(tot[0]) : grp[0].lab)}${EQ1('or')}${TK.EQ.g(grp[1].anon ? M(tot[1]) : grp[1].lab)}${EQ1(':')}${TK.EQ.a(res, d)}` : `${EQ0('Makes ' + M(tv))}${TK.EQ.a(res, d)}`, st);
    }

    /* many: how many 5 dh coins make 20 dh / QR 50 is worth the same as how many QR 10 notes */
    { let u = 0, t = 0, m; const AM = '(QR \\d+(?: and \\d+ dh)?|\\d+ (?:dh|dirhams|riyals?))';
      if ((m = T.match(new RegExp('how many (QR \\d+|\\d+ dh) (?:coins?|notes?) (?:make|are in|do you need to make) ' + AM, 'i')))) { u = m[1]; t = m[2]; }
      else if ((m = T.match(new RegExp(AM + '(?: coin| note)? is worth the same as how many (QR \\d+|\\d+ dh)', 'i')))) { t = m[1]; u = m[2]; }
      else if ((m = T.match(new RegExp('costs ' + AM + '\\. how many (QR \\d+|\\d+ dh)', 'i')))) { t = m[1]; u = m[2]; }
      else if ((m = T.match(new RegExp(AM + ' in (QR \\d+|\\d+ dh) (?:coins|notes)', 'i')))) { t = m[1]; u = m[2]; }
      if (u) { u = amts(u)[0].v; t = amts(t)[0].v; const n = t / u; if (Number.isInteger(n) && n >= 2 && n <= 12 && bare.includes(n) && FACE.includes(u)) {
        const w = word(u) + 's', it = mk(Array(n).fill(u), 'c'); let k = 0; const big = !isNote(u) && t >= 100, R = it.map(x => { k += u; return Object.assign({}, x, { run: isNote(u) ? 'QR ' + k / 100 : String(k), rc: 'o' }); }), tag = { lab: 'Make', it: [{ id: 't', t: M(t) }] };
        return plan('many', d => `${TK.EQ.g(M(t))}${EQ1('=')}${TK.EQ.a(n, d)}${EQ1('× ' + nm(u))}`, [
          { say: `We need ${y(M(t))}${big ? ' (' + t + ' dh)' : ''}. Each ${word(u)} is ${nm(u)}.`, D: { rows: [tag, { it: it.slice(0, 1) }] } },
          { say: `Count in ${S5(u)}s. Stop at ${isNote(u) ? t / 100 : t}: ${o(lst(nums(R)))}.`, D: { rows: [tag, { it: R }] } },
          { say: `Count the ${w}: ${a(n + ' ' + w)}.` + SM.end(`${n} × ${S5(u)} = ${isNote(u) ? t / 100 : t}.`, `<b>${n}</b> ${w} make <b>${M(t)}</b>.`), D: { rows: [tag, { it: R }], foot: { t: `${n} ${w}`, c: 'a' } } }]); }
      } }

    /* make: choose coins that make an amount */
    { const mm = T.match(/(?:that|to|which coins|ways to|can) (?:make|show) (QR \d+(?:\.\d\d)?(?: and \d+ dh)?|\d+ (?:dh|dirhams?|riyals?))|make (QR \d+(?:\.\d\d)?(?: and \d+ dh)?) in 2 ways|costs (\d+ dh)\. pay with 2 coins|draw (?:notes and )?coins to (?:make|show) (QR [\d.]+)|(?:they make) (QR \d+ and \d+ dh)/i), tg = mm && amts(mm.slice(1).find(Boolean))[0], t = tg ? tg.v : 0;
      if (t && !asksTF && !/a\) |not \d/i.test(T) && cfgIt.length) {
        const need = +((T.match(/(?:use|with|has) (\d) coins/i) || [])[1] || 0), two = /2 ways/.test(T), pool = srt(cfgIt), found = [];
        const go = (i, left, pick) => { if (found.length > 40) return; if (!left) { if (!need || pick.length === need) found.push(pick); return; } for (let j = i; j < pool.length; j++) { if (pool[j] > left || (j > i && pool[j] === pool[j - 1])) continue; go(j + 1, left - pool[j], pick.concat(j)); } };
        go(0, t, []); if (!found.length) return null; found.sort((p, q) => p.length - q.length); const all = found[0].length === pool.length, W1_ = found[0], W2_ = two ? found[1] : null; if (two && !W2_ && !all) return null;
        const tag = { lab: 'Make', it: [{ id: 't', t: M(t) }] }, base = mk(pool, 'c'), show = (P, n, end) => { let c = 0, on = 0; return base.map((x, j) => { const k = P.indexOf(j); if (k < 0 || k >= n) return end ? Object.assign({}, x, { dim: 1 }) : x; on++; c += x.v; void on; return Object.assign({}, x, { ok: 1, run: c >= 100 && !isNote(x.v) && c % 100 === 0 && !inDh(c) ? 'QR ' + c / 100 : isNote(x.v) ? 'QR ' + c / 100 : String(c), rc: 'o' }); }); };
        const sumT = P => P.map(j => S5(pool[j])).join(' + '), w = isNote(pool[0]) ? 'note' : 'coin', tt = isNote(pool[0]) ? t / 100 : t, mixed = isNote(pool[0]) !== isNote(pool[pool.length - 1]); if (mixed) { if (!all) return null; const R = runs(base), nn = pool.filter(isNote).length, D = k => ({ rows: [tag, { it: R.slice(0, k) }] });
          return plan('make', d => `${EQ0('Make')}${TK.EQ.a(M(t), d)}`, [{ say: `We need to make ${y(M(t))}.`, D: D(0) }, { say: `Put down notes for the riyals: ${o('QR ' + Math.floor(t / 100))}.`, D: D(nn) }, { say: `Put down coins for the dirhams: ${g(lst(nums(R).slice(nn)))}.`, D: D(99) }, { say: `It makes ${a(M(t))}.` + SM.end('Notes make the riyals. Coins make the dirhams.', `This is <b>${M(t)}</b>.`), D: Object.assign(D(99), { foot: { t: M(t), c: 'a' } }) }]); }
        const f1 = pool[W1_[0]], st = all ? [{ say: `We need to make ${y(M(t))}.`, D: { rows: [tag] } }] : [{ say: `We need ${y(M(t))}. Look at the ${w}s.`, D: { rows: [tag, { it: base }] } }];
        const pre = all ? P => ({ rows: [tag, { it: base.slice(0, P).map((x, j) => show(W1_, P)[j]) }] }) : P => ({ rows: [tag, { it: show(W1_, P) }] });
        if (pool[0] > t && !all) st[0].say += ` ${nm(pool[0])} is too big.`;
        if (W1_.length > 1) st.push({ say: `Start with the biggest ${w} that fits: ${o(nm(f1))}. We need ${M(t - f1)} more.`, D: pre(1) });
        const rest = W1_.slice(1).map(j => S5(pool[j])); let D1 = pre(W1_.length); if (!all) D1 = { rows: [tag, { it: show(W1_, 99, 1) }] };
        const fin = !W2_; st.push({ say: `${W1_.length > 1 ? `Add ${g(rest.join(', then '))}. ` : ''}${two ? 'Way 1: ' : ''}${fin ? a(sumT(W1_) + ' = ' + tt) : o(sumT(W1_))}${fin ? '.' + SM.end('We start big, then add small.', `<b>${sumT(W1_)}</b> makes <b>${tt}</b>.`) : '.'}`, D: Object.assign({}, D1, { foot: { t: `${sumT(W1_)} = ${tt}`, c: fin ? 'a' : 'o' } }) });
        if (W2_) st.push({ say: `Now use other ${w}s. Way 2: ${a(sumT(W2_))}.` + SM.end('Different coins can make the same amount.', `Both ways make <b>${M(t)}</b>.`), D: { rows: [tag, { it: show(W2_, 99, 1) }], foot: { t: `${sumT(W2_)} = ${tt}`, c: 'a' } } });
        return plan('make', d => `${EQ0('Make ' + M(t))}${TK.EQ.a(sumT(W2_ || W1_), d)}`, st);
      } }

    if (/round|nearest|estimate|about how|count back|track|fraction|\d\/\d|percent|%|picture graph|symmetr|arrows? point/i.test(T)) return null;

    /* toDh / toQR */
    { let am = L[0], ad = L.find(x => x.v > 100 && /^\d+ ?(dh|dirh)/.test(x.raw)), toD = am && am.v >= 100 && !dec && (/(to|in) dirhams/i.test(T) || /how many dirhams (make|are|is)/i.test(T) || /^\W*(?:QR [\d]+(?: and \d+ dh)?|\d+ riyals?(?: and \d+ dirhams)?)[\s|]*= ?(?:dh|dirhams)?\s*(?:$|QR|\|)/i.test(T.replace(/^[^Q\d]*/, '')) || /QR \d+ (and \d+ dh )?= ?dh/.test(T) || /equal to QR/.test(T) && inDh(am.v)), tfD = asksTF && T.match(/(QR \d+(?: and \d+ dh)?) (?:=|is) (\d+) dh/), toR = !toD && ad && (/to riyals/i.test(T) || /\d+ dh ?= ?QR|dirhams\. how many riyals/i.test(T)); if (toR) am = ad;
      if ((toD || toR) && !asksTF && ok(am.v) || tfD) { const tl = tfD ? (+tfD[2] === am.v) : null; if (tfD && (tl !== isT || am.v < 100)) return null; const R = Math.floor(am.v / 100), d = am.v % 100; if (R > 10) return null;
        const n1 = mk(Array(R).fill(100), 'n').map((x, i) => Object.assign({}, x, { run: String((i + 1) * 100), rc: 'o' })), c1 = mk(split(d), 'd'), full = `QR ${R}${d ? ' and ' + d + ' dh' : ''}`, dh = `${am.v} dh`, N = lst(n1.map(x => x.run));
        if (toD || tfD) return plan('toDh', q => `${TK.EQ.g(full)}${EQ1('=')}${TK.EQ.a(dh, q)}`, [
          { say: `Show ${y(full)}. Each QR 1 is ${o('100 dh')}.`, D: { rows: [{ it: n1.map(x => ({ id: x.id, v: x.v })).concat(c1) }] } },
          { say: R > 1 ? `Count the riyals in 100s: ${o(N)}.` : `QR 1 is ${o('100')} dirhams.`, D: { rows: [{ it: n1.concat(c1) }] } },
          { say: `${d ? `Add the ${g(d + ' dh')}: ${R * 100} + ${d} = ` : `QR ${R} is `}${a(dh)}.${tfD ? ` ${tfD[2]} dh is ${tl ? 'right' : 'not right'}. ${a(YN)}.` : ''}` + SM.end('QR 1 is the same as 100 dirhams.', `<b>${full}</b> is <b>${dh}</b>.`), D: { rows: [{ it: n1.concat(c1) }], foot: { t: d ? `${R * 100} + ${d} = ${am.v} dh` : dh, c: 'a' } } }]);
        return plan('toQR', q => `${TK.EQ.g(dh)}${EQ1('=')}${TK.EQ.a(full, q)}`, [
          { say: `We have ${y(dh)}. ${o('100 dh')} makes QR 1.`, D: { rows: [{ it: [{ id: 't', t: dh }] }] } },
          { say: `Take out the 100s: ${o(N)}. That is QR ${R}.`, D: { rows: [{ it: [{ id: 't', t: dh }] }, { it: n1 }] } },
          { say: `${d ? `${g(d + ' dh')} are left. ` : ''}It is ${a(full)}.` + SM.end('100 dirhams is the same as QR 1.', `<b>${dh}</b> is <b>${full}</b>.`), D: { rows: [{ it: [{ id: 't', t: dh }] }, { it: n1.concat(c1) }], foot: { t: full, c: 'a' } } }]);
      } }

    /* up: change / left / how much more, by counting on with real money */
    const minus = T.match(/(QR \d[\d,]*(?:\.\d\d)?(?: and \d+ dh)?|\d+ dh) ?- ?(QR \d[\d,]*(?:\.\d\d)?(?: and \d+ dh)?|\d+ dh)/), up = minus || /change|left|spends?|how much more|needs?|difference|gives away/i.test(T);
    if (up && !/share|equal groups|each friend/i.test(T)) up: {
      const vals = [...new Set(L.map(x => x.v).concat(priceDh(s) || []))], ints = (T.replace(/QR ?[\d.,]+|\d+ (dh|dirhams|riyals)/g, ' ').match(/\b\d\b/g) || []).map(Number).filter(n => n > 1); let P = null, why = null;
      if (minus) { const p = amts(minus[1])[0].v, q = amts(minus[2])[0].v; if (p > q && ok(p - q)) P = [p, q]; }
      const pays = vals.slice().sort((p, q) => q - p);
      for (const lax of [0, 1]) if (!P) for (const p of pays) for (const q of pays) if (!P && p > q && ok(p - q) && !(!lax && vals.length > 2 && vals.some(z => z !== p && z !== q && vals.includes(p - q)))) P = [p, q];
      // the cost first: two prices, or a number of the same price
      if (!P || vals.length > 2 && !minus) { const E = L.filter((x, i) => L.findIndex(z => z.v === x.v) === i); let F = null; for (const p of pays) { const R = E.filter(x => x.v !== p); if (F) break;
          if (R.length >= 2 && p > R[0].v + R[1].v && ok(p - R[0].v - R[1].v)) F = [p, R[0].v + R[1].v, `Add the prices: ${o(M(R[0].v))} + ${g(M(R[1].v))} = ${M(R[0].v + R[1].v)}.`, R.slice(0, 2).map(x => x.v)];
          else if (R.length >= 1) for (const n of ints) if (!F && n <= 6 && p > n * R[0].v && ok(p - n * R[0].v) && /each|buys?|\d (?:books|pens|boxes)/i.test(T)) F = [p, n * R[0].v, `Find the cost: ${n} × ${o(M(R[0].v))} = ${M(n * R[0].v)}.`, Array(n).fill(R[0].v)]; }
        if (F && (!P || ok(F[1]))) { P = [F[0], F[1]]; why = F; } }
      if (!P || !P[1]) { if (/left|change|needs?\b|difference/i.test(T) || minus) return null; break up; }
      const [p, q] = P, un = [];
      // take away: when the riyals and the dirhams are both enough, the money itself is moved away
      { const r1 = Math.floor(p / 100), r2 = Math.floor(q / 100), d1 = p % 100, d2 = q % 100, F2 = FACE.filter(v => v !== 25), sp = v => { const Z = []; for (const f of F2) while (v >= f) { Z.push(f); v -= f; } return Z; };
        if (!why && d1 >= d2 && (d1 || !d2 && minus && p <= 1000) && !/change|pay|more|differ|need/i.test(T)) { const kp = sp((r1 - r2) * 100).concat(sp(d1 - d2)).map((v, i) => ({ id: 'k' + i, v })), of = sp(r2 * 100).concat(sp(d2)).map((v, i) => ({ id: 'f' + i, v }));
          if (kp.length + of.length <= 14 && kp.length) { const S0 = kp.concat(of).sort((x, z) => z.v - x.v), nf = of.filter(x => isNote(x.v)), cf = of.filter(x => !isNote(x.v)), W = z => ({ rows: [{ lab: 'Have', it: S0.filter(x => !z.includes(x)) }, { lab: 'Away', lc: 'o', it: z.map(x => Object.assign({}, x, { x: 1 })) }] }), KR = runs(kp), lk = nums(KR);
            let tl = ''; if (asksTF) { const cl = L.map(x => x.v).filter(v => v !== p && v !== q), t = cl.includes(p - q); if (!cl.length || t !== isT) return null; tl = ` ${a(YN)}.`; }
            return plan('away', d => `${TK.EQ.g(M(p))}${TK.EQ.op('-')}${TK.EQ.g(M(q))}${EQ1('=')}${TK.EQ.a(M(p - q), d)}`, [
              { say: `Start with ${y(M(p))}.`, D: W([]) },
              nf.length && { say: `Take away the riyals: ${o('QR ' + r2)}. ${r1} − ${r2} = ${r1 - r2}.`, D: W(nf) },
              cf.length && { say: `Take away the dirhams: ${o(d2 + ' dh')}. ${d1} − ${d2} = ${d1 - d2}.`, D: W(of) },
              { say: `Count what is left${lk.length > 1 && lk.length < 8 ? ': ' + lst(lk) : ''}. It is ${a(M(p - q))}.${tl}` + SM.end('Take away means the money goes.', `<b>${M(p - q)}</b> is left.`), D: { rows: [{ lab: 'Have', it: KR }, { lab: 'Away', lc: 'o', it: of.map(x => Object.assign({}, x, { x: 1 })) }], foot: { t: 'Left: ' + M(p - q), c: 'a' } } }]); } } } let c = q; while (c < p) { const left = p - c; let u; if (c % 5) u = 1; else if (c % 10) u = 5; else if (c % 50) u = 10; else if (c % 100) u = 50; else if (c % 500) u = 100; else if (c % 1000) u = 500; else if (c % 5000) u = 1000; else if (c % 10000) u = 5000; else u = 10000; while (u > left) u = FACE[FACE.indexOf(u) + 1]; un.push(u); c += u; if (un.length > 14) return null; }
      const df = p - q, more = /how much more|needs?/i.test(T) && !/change|left/i.test(T), dif = /difference/i.test(T) || minus && !/change|left|pay|spend|cost/i.test(T), chg = /change|pays?\b/i.test(T), W3 = more ? ['Has', 'Needs'] : dif ? ['Start', 'Go to'] : chg ? ['Price', 'Pay'] : ['Spends', 'Has'];
      const short = v => inDh(v) || p <= 100 ? String(v) : dec ? (v / 100).toFixed(2) : v % 100 ? `${Math.floor(v / 100)}.${String(v % 100).padStart(2, '0')}` : 'QR ' + v / 100; const wh = un.every(isNote) && q % 100 === 0, sh2 = v => wh ? 'QR ' + v / 100 : short(v); let k = q; const it = un.map((u, i) => { k += u; return { id: 'u' + i, v: u, run: sh2(k), rc: isNote(u) ? 'g' : 'o' }; }), nc = it.filter(x => !isNote(x.v)).length, both = nc && nc < it.length;
      const tag = { id: 't', t: M(q), c: 'y' }, top = { lab: W3[1], it: p <= 100 && !FACE.includes(p) ? [{ id: 'p', t: M(p), c: 'y' }] : mk(split(p), 'p').length <= 6 ? mk(split(p), 'p') : [{ id: 'p', t: M(p), c: 'y' }] };
      const row = n => ({ lab: W3[0], it: [tag].concat(it.slice(0, n)) }), out = [];
      if (why) out.push({ say: why[2], D: { rows: [{ lab: 'Cost', it: why[3].map((v, i) => ({ id: 'w' + i, t: M(v), c: i ? 'g' : 'o' })), tot: { t: M(q), c: 'y' } }] } });
      out.push({ say: `${more ? `We have ${y(M(q))}. We need ${y(M(p))}.` : dif ? `Start at ${y(M(q))}. Go up to ${y(M(p))}.` : chg ? `The price is ${y(M(q))}. You pay ${y(M(p))}.` : `${y(M(q))} is spent from ${y(M(p))}.`} Count on from ${M(q)}.`, D: { rows: [top, row(0)] } });
      const gp = []; un.forEach(u => { const z = gp[gp.length - 1], w = word(u) + 's'; if (z && z.w === w) { z.n++; z.v += u; } else gp.push({ w, n: 1, v: u }); });
      if (gp.length > 3) return null; let gn = 0, gv = q;
      if (both) gp.forEach((z, i) => { gn += z.n; gv += z.v; out.push({ say: `Put down ${z.w} to get to ${M(gv)}: ${(z.w === 'coins' ? o : g)('+ ' + M(z.v))}.`, D: { rows: [top, row(gn)] } }); });
      else out.push({ say: `Put down ${nc ? 'coins' : 'notes'} until we get to ${M(p)}: ${(nc ? o : g)(lst(it.map(x => x.run)))}.`, D: { rows: [top, row(99)] } });
      let tail = ''; if (asksTF) { const cl = L.map(x => x.v).filter(v => v !== p && v !== q), t = cl.includes(df); if (!cl.length || t !== isT) return null; tail = ` ${a(YN)}.`; }
      out.push({ say: `Add what we put down: ${both ? gp.map(z => M(z.v)).join(' + ') + ' = ' : ''}${a(M(df))}.${tail}` + SM.end(`${M(q)} and ${M(df)} make ${M(p)}.`, more ? `We need <b>${M(df)}</b> more.` : dif ? `The difference is <b>${M(df)}</b>.` : chg ? `The change is <b>${M(df)}</b>.` : `<b>${M(df)}</b> is left.`), D: { rows: [{ lab: W3[0], it: [tag].concat(it.map(x => Object.assign({}, x, { ok: 1 }))) }], foot: { t: `${more ? 'More' : dif ? 'Difference' : chg ? 'Change' : 'Left'}: ${M(df)}`, c: 'a' } } });
      return plan('up', d => `${TK.EQ.g(M(p))}${TK.EQ.op('-')}${TK.EQ.g(M(q))}${EQ1('=')}${TK.EQ.a(M(df), d)}`, out);
    }

    /* times: 5 packs, each QR 3 */
    { const m = T.match(/^\W*(QR \d+(?:\.\d\d)?|\d+ dh) × (?=\d)/) || T.match(/(?:each|every|one|1)\b[^.?]*?(?:costs?|is|are|has|for)\W*(QR \d+(?:\.\d\d)?(?: and \d+ dh)?|\d+ (?:dh|dirhams|riyals))/i), u = m && amts(m[1])[0].v, n = u && (T.replace(/QR ?[\d.,]+|\d+ (dh|dirhams|riyals)|★/g, ' ').match(/\b\d{1,2}\b/g) || []).map(Number).find(z => z > 1 && z <= 10 && ok(z * u));
      if (n && !asksTF && !/left|change|share/i.test(T) && !(same(cfgIt) && cfgIt[0] === u)) { const it = Array.from({ length: n }, (_, i) => ({ id: 'g' + i, t: M(u), c: 'o' })), R = it.map((x, i) => Object.assign({}, x, { run: u % 100 ? (dec ? ((i + 1) * u / 100).toFixed(2) : String((i + 1) * u)) : 'QR ' + (i + 1) * u / 100, rc: 'o' }));
        return plan('times', d => `${TK.EQ.g(n)}${TK.EQ.op('*')}${TK.EQ.g(M(u))}${EQ1('=')}${TK.EQ.a(M(n * u), d)}`, [{ say: `There are ${y(n)}. Each one is ${o(M(u))}.`, D: { rows: [{ it }] } }, { say: `Count up: ${o(lst(nums(R)))}.`, D: { rows: [{ it: R }] } }, { say: `${n} × ${M(u)} = ${a(M(n * u))}.` + SM.end(`${n} equal amounts are added.`, `The total is <b>${M(n * u)}</b>.`), D: { rows: [{ it: R }], foot: { t: M(n * u), c: 'a' } } }]); } }

    /* add: amounts that are not single coins */
    { const ex = T.match(/((?:QR \d[\d,]*(?:\.\d\d)?(?: and \d+ dh)?|\d+ dh)(?: ?\+ ?(?:QR \d[\d,]*(?:\.\d\d)?(?: and \d+ dh)?|\d+ dh)){1,2})/); let V = ex ? amts(ex[1]).map(x => x.v) : null;
      if (!V && /total|altogether|in all|how much money\?|how much does|how much (?:money )?do(?:es)? (?:she|he|they|\w+) (?:spend|pay|have)|cost/i.test(T)) { const D0 = L.map(x => x.v); for (const n of [2, 3]) if (!V && D0.length >= n && ok(sum(D0.slice(0, n)))) V = D0.slice(0, n); }
      const mine = cfgIt.length > 1 && cfgIt.every(v => FACE.includes(v) && L.some(x => x.v === v)) && L.every(x => cfgIt.includes(x.v) || x.v === sum(cfgIt)), real = mine || V && V.every(v => FACE.includes(v)) && sum(V) === sum(cfgIt) && V.length === cfgIt.length;
      if (V && !real && V.every(v => v > 0)) { const tot = sum(V); let tail = ''; if (asksTF) { const cl = L.map(x => x.v), c = cl[cl.length - 1], t = c === tot; if (t !== isT || cl.length <= V.length) return null; tail = ` ${a(YN)}.`; } else if (!ok(tot)) return null;
        const parts = V.map((v, i) => mk(split(v), 'v' + i + '_')); if (parts.some(x => x.length > 9)) return null; const LB = 'ABC', cs = ['o', 'g', 'n'], r = V.map(v => Math.floor(v / 100)), d = V.map(v => v % 100), Rs = sum(r), Ds = sum(d), allN = [].concat(...parts).filter(x => isNote(x.v)).sort((p, q) => q.v - p.v), allC = [].concat(...parts).filter(x => !isNote(x.v)).sort((p, q) => q.v - p.v);
        const two = Rs && Ds, st = [{ say: `Show ${V.length === 2 ? 'both' : 'all the'} amounts: ${o(M(V[0]))}, ${g(M(V[1]))}${V[2] ? ', ' + y(M(V[2])) : ''}.`, D: { rows: V.map((v, i) => ({ it: parts[i], tot: { t: M(v), c: cs[i] } })) } }];
        if (two) { const rowN = on => ({ lab: 'QR', it: on ? runs(allN, 'o') : allN, tot: on ? { t: 'QR ' + Rs, c: 'o' } : null }), rowC = on => ({ lab: 'dh', it: on ? runs(allC, 'g') : allC, tot: on ? { t: Ds + ' dh', c: 'g' } : null }), jr = r.filter(Boolean), jd = d.filter(Boolean);
          st.push({ say: `Put the riyals together. ${jr.length > 1 ? jr.join(' + ') + ' = ' : ''}${o('QR ' + Rs)}.`, D: { rows: [rowN(1), rowC(0)] } }, { say: `Put the dirhams together. ${jd.length > 1 ? jd.join(' + ') + ' = ' : ''}${g(Ds + ' dh')}.`, D: { rows: [rowN(1), rowC(1)] } });
          if (Ds >= 100) st.push({ say: `100 dh makes ${o('QR 1')}. So ${Ds} dh is ${M(Ds)}.`, D: { rows: [{ lab: 'QR', it: runs(allN, 'o').concat([{ id: 'x', v: 100, run: 'QR ' + (Rs + 1), rc: 'o' }]), tot: { t: 'QR ' + (Rs + 1), c: 'o' } }].concat(Ds % 100 ? [{ lab: 'dh', it: runs(mk(split(Ds % 100), 'z'), 'g'), tot: { t: Ds % 100 + ' dh', c: 'g' } }] : []) } });
          st.push({ say: `The total is ${a(M(tot))}.${tail}` + SM.end('Riyals go with riyals. Dirhams go with dirhams.', `The total is <b>${M(tot)}</b>.`), D: Object.assign({}, st[st.length - 1].D, { foot: { t: M(tot), c: 'a' } }) });
        } else { const j = allN.concat(allC), R = runs(j, 'o'), show = M => M; void show; const bg = Ds >= 100 && !Rs;
          st.push({ say: `Put them together. Count on: ${o(lst(nums(R)))}.`, D: { rows: [{ it: R }] } }, { say: `${V.map(v => Rs ? v / 100 : v).join(' + ')} = ${Rs ? Rs : Ds}. ${bg && !inDh(tot) ? '100 dh makes QR 1. ' : ''}The total is ${a(M(tot))}.${tail}` + SM.end('Add means put together.', `The total is <b>${M(tot)}</b>.`), D: { rows: [{ it: R }], foot: { t: M(tot), c: 'a' } } }); }
        return plan('add', q => V.map(v => TK.EQ.g(M(v))).join(TK.EQ.op('+')) + EQ1('=') + TK.EQ.a(M(tot), q), st);
      } }

    /* count: the money on the mat is the problem's money */
    { const inW = inWords(T), vs0 = cfgIt.length ? cfgIt : inW || [], tot = sum(vs0); if (!vs0.length || vs0.length > 16 || !tot || /each week|share|equal groups|how many (?:coins|notes)|less than|more than \d|order/i.test(T) && !/pencils|cards/.test(T)) return null;
      let tail = ''; if (asksTF) { const cl = I.claim ? amts(tidy(I.claim.say)).map(x => x.v) : amts(T.replace(/\| /g, '')).map(x => x.v).filter(v => !vs0.includes(v) || /QR 1\b|1 riyal/.test(T) && v === 100); if (!cl.length || !I.claim && !/make|worth|= \d|equal to/i.test(T)) return null; const t = cl.includes(tot); if (t !== isT) return null; tail = ` ${a(YN)}.`; } else if (!ok(tot)) return null;
      if (/A:.*B:/.test(I.answer) || /×/.test(T) && !same(vs0)) return null; const plain = !blank && !/dh\b|dirham|QR|riyal|coin|money|note/i.test(T); if (minus || /note\?/.test(T) && asksTF) return null;
      const s0 = srt(vs0), pk = (T.match(/each (box|pack|bag) has (\d+) (\w+)/i) || []), nt = s0.filter(isNote), cn = s0.filter(v => !isNote(v)), it = mk(s0, 'c'), R = runs(it), unsort = s0.some((v, i) => v !== vs0[i]), order = vs0.map((v, i) => v), used = {}; if (pk[2] && +pk[2] !== s0[0]) return null; if (s0.some(v => !FACE.includes(v) && v !== 2)) return null;
      const id0 = order.map(v => { used[v] = used[v] || 0; const k = s0.indexOf(v) + used[v]++; return { id: 'c' + k, v }; }), all = same(s0), kind = nt.length && cn.length ? 'notes and coins' : nt.length ? 'notes' : 'coins', mt = M(tot), pl = pk[3] ? ` ${pk[3]}` : '';
      const res = plain ? String(nt.length ? tot / 100 : tot) + pl : pk[3] ? `${tot}${pl}` : mt, st = [{ say: pk[1] ? `Each coin of 50 stands for 1 ${pk[1]} of 50.` : plain && all ? `Each ${word(s0[0])} stands for ${o(S5(s0[0]))}.` : all ? `Each ${word(s0[0])} is ${o(nm(s0[0]))}.` : s0.length === 1 ? `Look at the ${word(s0[0])}. Read the number.` : `Put the ${kind} in order. ${nt.length && cn.length ? 'Notes first, then coins' : 'The biggest goes first'}.`, D: { rows: [{ it }] } }];
      const chunk = (b, c, col) => st.push({ say: c, D: { rows: [{ it: R.map((x, i) => i < b ? x : it[i]) }] } }), n = nums(R);
      if (s0.length > 1) { if (nt.length && cn.length) { chunk(nt.length, nt.length > 1 ? `Count the notes: ${o(lst(n.slice(0, nt.length)))}. That is QR ${sum(nt) / 100}.` : `The note is ${o('QR ' + nt[0] / 100)}.`); chunk(99, cn.length > 1 ? `Count the coins: ${g(lst(n.slice(nt.length)))}. That is ${sum(cn)} dh.` : `The coin is ${g(cn[0] + ' dh')}.`); if (sum(cn) >= 100) st.push({ say: `${o('100 dh')} makes QR 1. So ${sum(cn)} dh is ${M(sum(cn)).replace(/^(\d+) dh$/, (m, z) => `QR ${Math.floor(z / 100)}${z % 100 ? ' and ' + z % 100 + ' dh' : ''}`)}.`, D: { rows: [{ it: R }], foot: { t: `QR ${sum(nt) / 100} + QR ${Math.floor(sum(cn) / 100)}${sum(cn) % 100 ? ' + ' + sum(cn) % 100 + ' dh' : ''}`, c: 'o' } } }); }
        else if (all) chunk(99, `Count in ${S5(s0[0])}s: ${o(lst(n))}.`);
        else { const gs = []; s0.forEach((v, i) => { if (i && v === s0[i - 1]) gs[gs.length - 1]++; else gs.push(1); }); const h = Math.ceil(gs.length / 2), b = sum(gs.slice(0, h)); chunk(b, b === 1 ? `Start with ${o(n[0])}.` : `Start at ${n[0]}. Count on: ${o(lst(n.slice(1, b)))}.`); chunk(99, s0.length - b === 1 ? `Add ${S5(s0[b])} more: ${g(n[b])}.` : `Go on from ${n[b - 1]}: ${g(lst(n.slice(b)))}.`); } }
      const isQR = !nt.length && tot >= 100 && !inDh(tot) && !plain; st.push({ say: `${isQR ? `${tot} dh is the same as ` : tail ? 'It is ' : 'The total is '}${a(res)}.${tail}` + SM.end(all ? `${s0.length} × ${S5(s0[0])} = ${isNote(s0[0]) ? tot / 100 : tot}.` : nt.length && cn.length ? 'Riyals and dirhams are counted one after the other.' : s0.length === 1 ? 'The number tells how much it is worth.' : 'We counted on from the biggest to the smallest.', `There ${pk[3] ? 'are' : 'is'} <b>${res}</b>.`), D: { rows: [{ it: R }], foot: { t: res, c: 'a' } } });
      return plan('count', d => `${EQ0(pk[3] ? 'How many ' + pk[3] : 'Total')}${TK.EQ.a(res, d)}`, st, unsort ? { rows: [{ it: id0 }] } : null);
    }
  }
  const EQ0 = t => `<span>${TK.util.esc(t)}</span><span class="eq-op">=</span>`, EQ1 = t => `<span class="eq-op">${TK.util.esc(t)}</span>`;
/*DM*/
  const def = {
    key: 'coins', aliases: ['money'], title: 'Money', icon: '🪙', place: 'split', kit: 'Counting', headH: 0, winId: 'p-coins',
    winW: (ctx, AW) => Math.min(AW * 0.58, 980),
    init(cfg, ctx) {
      const st = Object.assign({}, cfg); if (st.notes != null && st.bills == null) st.bills = st.notes;
      const g = W2.gradeNum(st.grade != null ? st.grade : (window.LESSON || {}).grade);
      if (st.coins == null && st.bills == null && st.price == null) st.coins = g >= 3 ? [50, 25, 10, 5, 1] : [10, 10, 5, 1, 1];
      let cs = st.coins; if (typeof cs === 'string') cs = /\d/.test(cs) ? cs.split(/[\s,]+/) : cs.replace(/[\s,]/g, '').split('');
      if (!Array.isArray(cs)) cs = cs != null ? [cs] : [];
      const it = []; let id = 0;
      W2.list(st.bills).forEach(v => { const n = Math.round(parseFloat(String(v).replace(/qr|\$|,/ig, ''))); if (n > 0) it.push({ id: id++, v: n * 100 }); });
      cs.forEach(c => { const o = W2.coinOf(c); if (o) it.push({ id: id++, v: o.v }); });
      // total: true shows the total at once only when it is given (a price, or the problem gives it); with no price the
      // total is the answer: a "?", blue once shown (tool audit 18 Dec: "QR 6 and 50 dh" showed at once)
      const tOn = st.total === true && (st.price != null || !!st.totalGiven);
      const s = { it, nid: id, price: st.price != null ? st.price : null, grade: st.grade != null ? st.grade : null, tq: !tOn, rev: Object.assign({ p: true }, tOn ? { t: true } : {}) };
      layout(s); return s;
    },
    fix(ctx) { const s = ctx.s; s.it = s.it || []; s.nid = Math.max(s.nid || 0, ...s.it.map(x => x.id + 1), 0); },
    read(ctx) {
      const s = ctx.s, g = G(ctx), t = total(s), p = priceDh(s), out = [];
      if (p != null) out.push({ k: 'p', label: 'Price', val: W2.money(p, g) });
      out.push({ k: 't', label: 'Total', val: W2.money(t, g), html: s.tq !== false ? BL(W2.money(t, g)) : undefined, big: p == null });
      if (p != null && t !== p) out.push({ k: 'd', label: t > p ? 'Change' : 'Still to pay', val: W2.money(Math.abs(t - p), g), html: BL(W2.money(Math.abs(t - p), g)), small: true });
      return out;
    },
    controls(ctx) {
      const s = ctx.s, g = G(ctx), p = priceDh(s);
      return [
        { t: 'btn', k: 'line', label: 'Line them up, biggest first', html: 'Line them up', ic: 'split', dis: !s.it.length, why: 'The mat is empty', run: () => { s.it.sort((a, b) => b.v - a.v); layout(s); } },
        { t: 'step', k: 'pr', label: 'Price', val: p || 0, html: p ? W2.money(p, g) : 'none', min: 0, max: 100000, opt: true, inc: () => this.setPrice(ctx, (p || 0) + 5), dec: () => this.setPrice(ctx, (p || 0) - 5) },
        { t: 'btn', k: 'clear', label: 'Take them all away', ic: 'trash', opt: true, dis: !s.it.length, why: 'The mat is empty', run: () => { s.it = []; s.col = {}; } },
      ];
    },
    setPrice(ctx, v) { const s = ctx.s; v = Math.max(0, Math.round(v)); s.price = v ? v + ' dh' : null; s.rev.p = true; },
    // what the model shows (tools_touch_test): the money on the mat (as written on it), the price, the total and change once shown
    shows(ctx) {
      const s = ctx.s, g = G(ctx), out = [], p = priceDh(s);
      [...new Set(s.it.map(x => x.v))].forEach(v => out.push(isNote(v) ? String(v / 100) : String(v)));
      this.read(ctx).forEach(it => { if (ctx.shown(it.k)) out.push(it.val); });
      void p; return out;
    },
    // the total that is the problem's answer stays a "?" (total: true would show it at once)
    hideAnswer(cfg, A) {
      if (cfg.total === true) { try { const s = def.init(Object.assign({}, cfg, { total: false }), {}), T = total(s); if (A.hit(T) || A.hit(T / 100)) cfg.total = false;
        else if ((A.gives || []).some(x => Math.abs(x - T) < 1e-9 || Math.abs(x - T / 100) < 1e-9)) cfg.totalGiven = true; } catch (e) { /* an odd set-up */ } }
      return cfg;
    },
    // Show steps (Tim, 4 Dec): line them up biggest first, then light each coin (or note) in turn with its amount and the
    // running total ("25 dh. 50 + 25 = 75 dh"); more than 9: the same coins together in one step; then the change
    steps(ctx) {
      const s = ctx.s, g = G(ctx), t = total(s), p = priceDh(s); if (!s.it.length) return [];
      const M = v => W2.money(v, g), ord = s.it.slice().sort((x, y) => y.v - x.v);
      // one coin a step, or (more than 9) the coins of one value together
      let units = ord.map(x => [x]);
      if (units.length > 9) { units = []; ord.forEach(x => { const u = units[units.length - 1]; if (u && u[0].v === x.v) u.push(x); else units.push([x]); }); }
      if (units.length > 9) { const k = Math.ceil(units.length / 9), u2 = []; for (let i = 0; i < units.length; i += k) u2.push([].concat(...units.slice(i, i + k))); units = u2; }
      const line = S => { S.it.sort((x, y) => y.v - x.v); layout(S); };
      let a = 0;
      const out = units.map((u, i) => {
        const v = u.reduce((q, x) => q + x.v, 0), b = a, last = i === units.length - 1;
        const what = u.length === 1 ? M(v) : u.every(x => x.v === u[0].v) ? `${u.length} × ${M(u[0].v)} = ${M(v)}` : M(v);
        a += v;
        return { say: `${what}. ${b ? `${M(b)} + ${M(v)} = ${M(a)}` : `${M(a)}`}${last ? `. The total is ${M(t)}` : ''}`,
          run: S => { line(S); if (last) S.rev.t = true; }, hi: u.map(x => `[data-it="${x.id}"] .mo-coin > .c, [data-it="${x.id}"] .mo-note > .n`) };
      });
      if (p != null && p !== t) out.push({ say: t > p ? `${M(t)} − ${M(p)}: the change is ${M(t - p)}` : `${M(p)} − ${M(t)}: ${M(p - t)} still to pay`,
        run: S => { line(S); S.rev.t = true; S.rev.d = true; }, hi: ord.map(x => `[data-it="${x.id}"] .mo-coin > .c, [data-it="${x.id}"] .mo-note > .n`) });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { n: s.it.length, total: total(s), price: priceDh(s), values: s.it.map(x => x.v), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    note(ctx) { const s = ctx.s; return s.it.length ? '' : '<span>Tap a coin or note in the bank to put it on the mat.</span>'; },
    demo(ctx, P) { if (!SM) return null; const s = JSON.parse(ctx.start || JSON.stringify(ctx.s)); return SM.demo(ctx, planOf(s, (window.AwsajDataQ || SM).info(P))); },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx, g = G(ctx), BP = bankPos(g), sel = new Set(ctx.sel && ctx.sel.ids || []), hh = H(s);
      let o = `<rect class="w2-tray${ctx.sel && ctx.sel.tray ? ' hi' : ''}" data-tray="1" x="6" y="6" width="${W - 12}" height="${TRAY - 12}" rx="18"/>` +
        `<text class="w2-lab" x="${W - 24}" y="${TRAY - 24}" font-size="20" text-anchor="end">Bank</text>` +
        `<rect class="w2-mat${ctx.sel && ctx.sel.mat ? ' hi' : ''}" data-mat="1" x="6" y="${TRAY + 6}" width="${W - 12}" height="${hh - TRAY - 12}" rx="18"/>`;
      Object.entries(BP).forEach(([vv, [x, y]]) => { o += coinSVG(ctx, +vv, x, y, `data-bank="${vv}"`, null); });
      s.it.forEach(it => {
        const [w, h] = dim(it.v);
        o += `<g class="mo-it${sel.has(it.id) ? ' sel' : ''}" data-it="${it.id}"><rect class="w2-hit" x="${it.x - w / 2 - 5}" y="${it.y - h / 2 - 5}" width="${w + 10}" height="${h + 10}" rx="${isNote(it.v) ? 10 : w / 2 + 5}"/>` +
          coinSVG(ctx, it.v, it.x, it.y, '', s.col[it.id]) + '</g>';
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${hh}" xmlns="${NS}" role="img" aria-label="Money: ${s.it.length} coins and notes">${o}</svg>`;
      size(ctx, W, hh);
    },
    add(ctx, val, x, y) { const s = ctx.s; if (s.it.length >= 60) { ctx.toast('Up to 60 coins and notes'); return false; } const it = { id: s.nid++, v: val, x, y }; s.it.push(it); if (x == null) this.spot(s, it); return it; },
    spot(s, it) {       // a new coin goes in the first free spot on the mat
      const [w, h] = dim(it.v);
      for (let y = TRAY + 24 + h / 2; y < TRAY + 2000; y += 30) for (let x = 20 + w / 2; x < W - 20 - w / 2; x += 30) {
        if (!s.it.some(o => o !== it && Math.abs(o.x - x) < (dim(o.v)[0] + w) / 2 + 8 && Math.abs(o.y - y) < (dim(o.v)[1] + h) / 2 + 8)) { it.x = x; it.y = y; return; }
      }
    },
    take(ctx, ids) { const s = ctx.s; s.it = s.it.filter(x => !ids.includes(x.id)); ids.forEach(i => delete s.col[i]); },
    brk(ctx, id) {
      const s = ctx.s, i = s.it.findIndex(x => x.id === id), it = s.it[i]; if (!it || !BREAK[it.v]) return false;
      const c = s.col[id]; this.take(ctx, [id]);
      BREAK[it.v].forEach((v, k) => { const n = { id: s.nid++, v }; s.it.push(n); if (c) s.col[n.id] = c; this.spot(s, n); });
      ctx.toast(`${word(it.v, ctx).replace(/ (coin|note)$/, '')} = ${BREAK[it.v].map(v => word(v, ctx).replace(/ (coin|note)$/, '')).join(' + ')}`);
    },
    make(ctx, ids) {
      const s = ctx.s, sum = s.it.filter(x => ids.includes(x.id)).reduce((a, x) => a + x.v, 0); if (!this.canMake(s, ids)) return false;
      const keep = s.it.find(x => ids.includes(x.id)), cs = new Set(ids.map(i => s.col[i] || '')), c = cs.size === 1 ? [...cs][0] : '';
      this.take(ctx, ids); const n = { id: s.nid++, v: sum, x: keep.x, y: keep.y }; s.it.push(n); if (c) s.col[n.id] = c; this.spot(s, n);
      ctx.toast(`They make 1 ${word(sum, ctx)}`);
    },
    canMake(s, ids) { const sum = s.it.filter(x => ids.includes(x.id)).reduce((a, x) => a + x.v, 0); return ids.length > 1 && (W2.DH_COINS.includes(sum) || W2.QR_NOTES.includes(sum / 100)); },
    parts: '[data-it], [data-bank]',
    partLabel: (ctx, el) => el.dataset.bank ? 'Bank: ' + word(+el.dataset.bank, ctx) : (it => it ? word(it.v, ctx) : 'Coin')(ctx.s.it.find(x => x.id === +el.dataset.it)),
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-it]'); return c ? 'm' + c.dataset.it : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!ctx.s.it.some(x => x.id === i)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    // a tap acts at once (no pop-up): the bank puts one on the mat, a coin or note on the mat swaps for smaller ones
    tap(ctx, el) {
      TK.closePops(); ctx.sel = null;
      const it = el.closest && el.closest('[data-it]'), bk = el.closest && el.closest('[data-bank]');
      if (bk) return ctx.act(() => this.add(ctx, +bk.dataset.bank));
      if (it) {
        const m = ctx.s.it.find(x => x.id === +it.dataset.it); if (!m) return;
        if (!BREAK[m.v]) return ctx.toast('1 dirham is the smallest coin. Drag it to the bank to take it away.');
        return ctx.act(() => this.brk(ctx, m.id));
      }
    },
    mount(ctx) {
      const { v } = ctx;
      const where = p => p[0] < 0 || p[0] > W || p[1] < 0 || p[1] > H(ctx.s) ? 'off' : p[1] < TRAY ? 'tray' : 'mat';
      W1.gestures(ctx, {
        grab: el => { const it = el.closest && el.closest('[data-it]'), bk = el.closest && el.closest('[data-bank]'); return it ? { id: +it.dataset.it } : bk ? { bank: +bk.dataset.bank } : null; },
        lift: (ref, on) => { if (ref.id != null) { const el = v.box.querySelector(`[data-it="${ref.id}"]`); if (el) el.classList.toggle('sel', on); } },
        over: (ref, p) => { const w = where(p); v.box.querySelector('.w2-mat').classList.toggle('hi', w === 'mat'); v.box.querySelector('.w2-tray').classList.toggle('hi', w !== 'mat' && ref.id != null);
          return ref.bank ? (w === 'mat' ? { text: 'Put it on the mat', go: true } : null) : w === 'mat' ? { text: 'Move it', go: true } : { text: 'Take it away' }; },
        drop: (ref, p) => {
          const w = where(p), s = ctx.s;
          if (ref.bank) { if (w !== 'mat') return ctx.draw(); return ctx.act(() => { const [ww, hh] = dim(ref.bank); this.add(ctx, ref.bank, clamp(p[0], 20 + ww / 2, W - 20 - ww / 2), Math.max(p[1], TRAY + 20 + hh / 2)); }); }
          if (w !== 'mat') return ctx.act(() => this.take(ctx, [ref.id]));
          ctx.act(() => { const it = s.it.find(x => x.id === ref.id); if (!it) return false; const [ww, hh] = dim(it.v); it.x = clamp(p[0], 20 + ww / 2, W - 20 - ww / 2); it.y = Math.max(p[1], TRAY + 20 + hh / 2); s.it.splice(s.it.indexOf(it), 1); s.it.push(it); });
        },
        // a ring swaps the coins in it for 1 coin or note worth the same (the one thing a ring does)
        ring: ids => { const s = ctx.s; if (this.canMake(s, ids)) return ctx.act(() => this.make(ctx, ids));
          ctx.draw(); ctx.toast(ids.length < 2 ? 'Draw a ring around 2 or more coins' : `${W2.money(s.it.filter(x => ids.includes(x.id)).reduce((a, x) => a + x.v, 0), G(ctx))}: no one coin or note is worth that`); },
        inside: r => { const s = ctx.s, ids = []; s.it.forEach(it => { const inn = W1.inRect(r, it.x, it.y); const el = v.box.querySelector(`[data-it="${it.id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(it.id); }); return ids; },
        good: ids => this.canMake(ctx.s, ids),
      });
    },
    itC(ctx, i) { const it = ctx.s.it[clamp(i, 0, ctx.s.it.length - 1)]; return it ? P2S(ctx, it.x, it.y) : null; },
    bankC(ctx, val) { const p = bankPos(G(ctx))[val]; return p ? P2S(ctx, p[0], p[1]) : null; },
    help: [
      { demo: 'tap', say: 'Tap a coin or a note in the bank to put one on the mat.', show: ctx => ({ tap: true, pts: [def.bankC(ctx, 10)] }) },
      { demo: 'drag', say: 'Or drag it from the bank onto the mat. Drag it back to take it away.', show: ctx => ({ pts: [def.bankC(ctx, 10), P2S(ctx, 500, TRAY + 200)] }) },
      { demo: 'tap', say: 'Tap a coin on the mat to swap it for smaller ones.', show: ctx => ({ tap: true, pts: [def.itC(ctx, 0) || def.bankC(ctx, 10)] }) },
      { demo: 'circle', say: 'Draw a ring around coins to swap them for 1 coin.', show: ctx => ({ pts: ellipse(ctx, 200, TRAY + 70, 190, 60) }) },
      { demo: 'field', say: 'Tap the ? to see the total.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="t"]')] }) },
    ],
    tips: ['Ask "How much money is there? Which coin will you count first?" Line them up (under the picture) puts the biggest first.',
      'Tap a 10 dh coin to swap it for two 5 dh coins: money can be made in different ways.',
      'Ring 5 one-dirham coins to swap them for one 5 dh coin: same money, fewer coins.',
      'With a price (Price − / + in the gear), the change (or how much is still to pay) is a ? until students work it out.'],
    coach: [
      { at: ctx => { const p = bankPos(G(ctx))[10]; return R2S(ctx, p[0] - 50, p[1] - 50, 100, 100); }, say: 'Tap a coin in the bank to put it on the mat.', side: 'below' },
      { at: ctx => { const it = ctx.s.it[0]; return it ? R2S(ctx, it.x - 50, it.y - 50, 100, 100) : null; }, say: 'Tap a coin on the mat to swap it for smaller ones.', side: 'below' },
      HELPBTN],
    BREAK, total, priceDh,
  };
  TK.define(def);
})();
