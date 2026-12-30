/* Steps on an MW4K sheet (Tim, 23 Dec: a sample of 7 sheets, one per grade). A blue number sits on each problem of the
   sheet; a tap puts a gold frame round that problem and opens its steps in the first tab (Steps), one at a time, with a
   picture made from the problem's own numbers. The 3 best tools open with the same numbers.

   Data: home/mw4k_steps.json { sheet Drive id: { kind, at: [[x, y, w, h] of each problem, parts of the page], n: [x, y] from that corner
   to the middle of the printed number (and how much further left a 2-digit one is), names,
   p: [ [problem, ...] for each page ] } }. Only numbers and short labels: no words or pictures of the sheet are kept.
   KINDS below turns a problem's numbers into { line, ans, tools, steps: [{ say, eq, pic }] }; a new sheet of a known
   kind needs numbers only. Test: node lessons/_kit/mw4k_steps_test.js

   Every other sheet (Tim, 23 Dec: numbers and steps on every page): the same blue numbers and frame, and the 3 best tools open with
   the problem's own numbers. Steps: the Show me of the first of these tools that can show this problem, inside the tab; when no
   tool can, the steps of ownsteps.js. Numbers: home/mw4k_p1/<0 to 31>.json { id: { at: [[x, y]
   of each printed number], f: [[x, y, w, h] of each frame] (thousandths of the page), n: names, p: [[type, numbers...]], more: [the same for
   page 2, page 3, ...; no at and f when they are those of page 1; 0 when there is nothing to open] } };
   types.js makes the tools from them. */
(function (root) {
  'use strict';
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const gcd = (a, b) => b ? gcd(b, a % b) : a, lcm = (a, b) => a / gcd(a, b) * b;
  /* ---------- the look: given numbers bold black, the number in use bold blue, one plain answer box ---------- */
  const NAVY = '#0D47A1', FILL = '#BBD7F5', LINE = '#1A1614', GRAY = '#C9C3B8', SOFT = '#F3F1EC';
  const u = s => `<b class="u">${s}</b>`;                                  // the number in use
  const box = (v, on) => `<span class="bx">${on ? v : '?'}</span>`;
  const fr = (n, d) => `<span class="fr"><span>${n}</span><span>${d}</span></span>`;
  const mx = (n, d) => { const w = Math.floor(n / d), r = n % d; return r ? (w ? w : '') + fr(r, d) : String(w); };
  const svg = (w, h, s) => `<svg viewBox="0 0 ${w} ${h}" role="img" aria-hidden="true">${s}</svg>`;
  const T = (x, y, t, o = {}) => `<text x="${x}" y="${y}" text-anchor="${o.a || 'middle'}" dominant-baseline="central" font-size="${o.s || 22}" font-weight="${o.w || 700}" fill="${o.f || LINE}">${t}</text>`;
  const R = (x, y, w, h, f, o = {}) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${o.r || 0}" fill="${f}" stroke="${o.s || LINE}" stroke-width="${o.sw || 2}"${o.d ? ` stroke-dasharray="${o.d}"` : ''}/>`;
  const C = (x, y, r, f, s) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" stroke="${s || LINE}" stroke-width="2"/>`;

  /* ---------- pictures ---------- */
  // two rows matched one to one. st: 1 = first row counted, 2 = both, 3 = matched, the extra ones ringed
  function picMatch(a, b, na, nb, st) {
    const n = Math.max(a, b), g = 42, x0 = 26; let s = '';
    const row = (k, y, sq, on) => { for (let i = 0; i < k; i++) { const x = x0 + i * g, extra = st > 2 && i >= Math.min(a, b);
      s += extra ? R(x - 20, y - 20, 40, 40, '#FFE08A', { r: 8, s: '#C98A00', sw: 3 }) : '';
      s += sq ? R(x - 15, y - 15, 30, 30, on ? FILL : '#fff', { r: 4 }) : C(x, y, 16, on ? FILL : '#fff');
      if (on) s += T(x, y + 1, i + 1, { s: 17, f: NAVY }); } };
    if (st > 2) for (let i = 0; i < Math.min(a, b); i++) s += `<line x1="${x0 + i * g}" y1="60" x2="${x0 + i * g}" y2="126" stroke="${LINE}" stroke-width="2.5"/>`;
    s += T(6, 12, esc(na), { a: 'start', s: 18 }) + T(6, 178, esc(nb), { a: 'start', s: 18 });
    row(a, 44, false, st > 0); row(b, 142, true, st > 1);
    return svg(Math.max(300, x0 * 2 + (n - 1) * g), 190, s);
  }
  // ten frames: a in blue, then b in white with a blue edge (moved: how many of b fill the first frame)
  function picTen(a, b, showB, lab) {
    const cell = 46; let s = ''; const total = a + (showB ? b : 0), frames = a + b > 10 ? 2 : 1;
    for (let f = 0; f < frames; f++) for (let i = 0; i < 10; i++) {
      const x = 6 + (i % 5) * cell + f * (5 * cell + 22), y = 6 + Math.floor(i / 5) * cell, k = f * 10 + i;
      s += R(x, y, cell, cell, '#fff');
      if (k < total) s += C(x + cell / 2, y + cell / 2, 16, k < a ? NAVY : FILL, NAVY);
    }
    return svg(frames * 5 * cell + (frames - 1) * 22 + 12, 2 * cell + (lab ? 40 : 12), s + (lab ? T(6, 2 * cell + 26, lab, { a: 'start', s: 18 }) : ''));
  }
  // a number line from the ten below to past the sum, with the jump to the next ten and the jump after it
  function picJump(w, j1, j2, st) {
    const ten = w + j1, end = ten + j2, from = Math.floor(w / 10) * 10, to = Math.max(ten + 10, end), k = 440 / (to - from), X = v => 20 + (v - from) * k; let s = '';
    s += `<line x1="10" y1="110" x2="470" y2="110" stroke="${LINE}" stroke-width="3"/>`;
    for (let v = from; v <= to; v++) s += `<line x1="${X(v)}" y1="${v % 10 ? 104 : 98}" x2="${X(v)}" y2="${v % 10 ? 116 : 122}" stroke="${LINE}" stroke-width="${v % 10 ? 1.5 : 3}"/>`;
    // two numbers close together: each label moves a little away from the other
    const near = [w, ten].concat(st > 3 ? [end] : []), lx = near.map(X); if (lx[1] - lx[0] < 32) lx[0] = lx[1] - 32; if (near[2] && lx[2] - lx[1] < 32) lx[2] = lx[1] + 32;
    const lab = (v, on) => { const i = near.indexOf(v); s += T(i < 0 ? X(v) : lx[i], 140, v, { f: on ? NAVY : LINE, s: 21 }); };
    const hop = (p, q, on) => { const m = (X(p) + X(q)) / 2, h = 22 + Math.min(36, (X(q) - X(p)) / 4); s += `<path d="M${X(p)} 100 Q${m} ${100 - 2 * h} ${X(q)} 100" fill="none" stroke="${on ? NAVY : GRAY}" stroke-width="4"/>` + T(m, 86 - h, '+' + (q - p), { f: on ? NAVY : '#5F6B7A', s: 21 }); };
    [from, to].forEach(v => { if (v !== w && v !== ten && (v !== end || st < 4) && near.every((_, i) => Math.abs(X(v) - lx[i]) > 30)) lab(v); });
    lab(w, st === 1); if (st > 0) { hop(w, ten, st < 4); } lab(ten, st === 3 || st === 1); if (st > 3) { hop(ten, end, true); lab(end, true); }
    [w].concat(st > 2 ? [ten] : []).concat(st > 3 ? [end] : []).forEach(v => { s += C(X(v), 110, 6, NAVY, NAVY); });
    return svg(480, 156, s);
  }
  const picBar = (a, b, la, lb, whole, unit) => { const W = 440, wa = Math.max(120, Math.min(320, Math.round(W * a / (a + b)))), pre = unit === '$' ? '$' : '';
    return svg(460, 150, R(10, 6, W, 52, whole ? FILL : '#fff') + T(230, 33, whole ? pre + whole : '?', { s: 28, f: whole ? NAVY : LINE }) + R(10, 62, wa, 52, FILL) + R(10 + wa, 62, W - wa, 52, '#fff') + T(10 + wa / 2, 89, pre + a, { s: 26, f: NAVY }) + T(10 + wa + (W - wa) / 2, 89, pre + b, { s: 26, f: NAVY }) +
      T(10 + wa / 2, 133, esc(la), { s: 16, w: 600 }) + T(10 + wa + (W - wa) / 2, 133, esc(lb), { s: 16, w: 600 })); };
  // the sum in columns, with base-ten blocks beside it. st 2 = ones done, 3 = tens done
  function picCol(a, b, st) {
    const o = a % 10 + b % 10, c = o > 9 ? 1 : 0, t = Math.floor(a / 10) + Math.floor(b / 10) + c, X = [44, 84, 124]; let s = '';
    s += R(X[st > 2 ? 1 : 2] - 19, 4, 38, 168, '#FFF4CF', { s: '#C98A00', r: 6 });
    s += T(X[1], 18, 'T', { s: 16 }) + T(X[2], 18, 'O', { s: 16 }); if (t > 9) s += T(X[0], 18, 'H', { s: 16 });
    if (c) s += C(X[1], 42, 12, '#fff', '#D32F2F') + T(X[1], 43, 1, { s: 17, f: '#D32F2F' });
    const col = (p, on) => on ? NAVY : LINE;
    [[a, 74], [b, 108]].forEach(([n, y]) => { s += T(X[1], y, Math.floor(n / 10), { s: 30, f: col(1, st > 2) }) + T(X[2], y, n % 10, { s: 30, f: col(0, st < 3) }); });
    s += T(14, 108, '+', { s: 28 }) + `<line x1="6" y1="128" x2="146" y2="128" stroke="${LINE}" stroke-width="3"/>` + T(X[2], 151, o % 10, { s: 30, f: NAVY });
    if (st > 2) { s += T(X[1], 151, t % 10, { s: 30, f: NAVY }); if (t > 9) s += T(X[0], 151, 1, { s: 30, f: NAVY }); }
    // blocks: tens as rods, ones as cubes; the 10 ones that become 1 ten are ringed
    const bx = 176, rods = (n, y, f) => { for (let i = 0; i < n; i++) s += R(bx + i * 13, y, 9, 66, f, { sw: 1.5 }); }, cubes = (n, x, y, f) => { for (let i = 0; i < n; i++) s += R(x + (i % 5) * 15, y + Math.floor(i / 5) * 15, 12, 12, f, { sw: 1.5 }); };
    const hot = st > 2;
    rods(Math.floor(a / 10), 14, hot ? FILL : SOFT); rods(Math.floor(b / 10), 96, hot ? FILL : SOFT);
    if (!hot) { cubes(a % 10, bx + 130, 26, FILL); cubes(b % 10, bx + 130, 108, FILL); if (c) s += T(bx + 168, 80, `${o} ones`, { s: 17, f: NAVY }); }
    else { if (c) s += R(bx + 9 * 13 + 14, 52, 11, 70, '#fff', { s: '#D32F2F', sw: 3 }) + T(bx + 9 * 13 + 20, 138, '+1 ten', { s: 15, f: '#D32F2F' }); cubes(o % 10, bx + 176, 70, SOFT); }
    return svg(430, 176, s);
  }
  // fraction bars, one under the other, all one whole long
  function picBars(rows, d, st) {
    const W = 440, h = 48; let s = '';
    rows.forEach((n, r) => { const y = 6 + r * (h + 34); for (let i = 0; i < d; i++) s += R(10 + i * W / d, y, W / d, h, st > 1 && i < n ? FILL : '#fff');
      s += st > 1 ? T(10, y + h + 15, `${n} of ${d} parts`, { a: 'start', s: 17, f: NAVY }) : T(10, y + h + 15, `${d} equal parts`, { a: 'start', s: 17 }); });
    return svg(460, rows.length * (h + 34) + 4, s);
  }
  const poly = (x, y, r, n, a0, f, k = 1) => { const m = k === 1 ? n : n * 2; return `<polygon points="${Array.from({ length: m }, (_, i) => { const q = k === 1 || i % 2 === 0 ? r : r * k, a = (a0 + i * 360 / m) * Math.PI / 180; return (x + q * Math.cos(a)).toFixed(1) + ',' + (y + q * Math.sin(a)).toFixed(1); }).join(' ')}" fill="${f}"/>`; };
  const SHAPE = { triangle: (x, y, f) => poly(x, y + 2, 14, 3, -90, f), rectangle: (x, y, f) => `<rect x="${x - 14}" y="${y - 9}" width="28" height="18" fill="${f}"/>`, square: (x, y, f) => `<rect x="${x - 11}" y="${y - 11}" width="22" height="22" fill="${f}"/>`,
    oval: (x, y, f) => `<ellipse cx="${x}" cy="${y}" rx="15" ry="9" fill="${f}"/>`, circle: (x, y, f) => `<circle cx="${x}" cy="${y}" r="12" fill="${f}"/>`, hexagon: (x, y, f) => poly(x, y, 13, 6, 0, f), pentagon: (x, y, f) => poly(x, y, 13, 5, -90, f), diamond: (x, y, f) => poly(x, y, 14, 4, -90, f), star: (x, y, f) => poly(x, y, 14, 5, -90, f, .45) };
  function picRows(d, each, on, shape) {
    const g = 46, w = each * g + 16; let s = '';
    for (let r = 0; r < d; r++) { const y = 4 + r * 40, hot = r < on; s += R(4, y, w, 34, hot ? FILL : '#fff', { r: 17 }); for (let i = 0; i < each; i++) s += SHAPE[shape](12 + g / 2 + i * g, y + 17, hot || !on ? NAVY : '#8B9199'); }
    return svg(w + 8, d * 40 + 2, s);
  }
  // wholes cut into d parts: n parts blue, the last `off` of them crossed out
  function picWholes(n, d, off, unit) {
    const k = Math.ceil(n / d), per = Math.min(k, k > 4 ? 5 : 4), w = Math.min(200, 446 / per - 10), h = 40, rows = Math.ceil(k / per); let s = '';
    for (let i = 0; i < k; i++) { const x = 4 + (i % per) * (w + 10), y = 4 + Math.floor(i / per) * (h + 12), full = Math.min(d, n - i * d), left = Math.max(0, Math.min(full, n - off - i * d));
      s += R(x, y, w, h, '#fff', { sw: 2.5 }); if (full) s += `<rect x="${x + 1}" y="${y + 1}" width="${full / d * w - 2}" height="${h - 2}" fill="${GRAY}"/>`; if (left) s += `<rect x="${x + 1}" y="${y + 1}" width="${left / d * w - 1}" height="${h - 2}" fill="${FILL}"/>`;
      if (off && left < full) s += `<path d="M${x + left / d * w + 2} ${y + h - 3} L${x + full / d * w - 2} ${y + 3}" stroke="#5F6B7A" stroke-width="3"/>`;
      if (w / d > 3.4) for (let j = 1; j < d; j++) s += `<line x1="${x + j * w / d}" y1="${y}" x2="${x + j * w / d}" y2="${y + h}" stroke="${LINE}" stroke-width="${w / d > 9 ? 1.5 : .7}"/>`;
      s += R(x, y, w, h, 'none', { sw: 2.5 }); }
    return svg(per * (w + 10), rows * (h + 12), s);
  }

  /* ---------- the kinds of problem ---------- */
  const cap = s => s.charAt(0).toUpperCase() + s.slice(1);
  const KINDS = {
    // [a, name, b, name, more | fewer]
    more([a, na, b, nb, ask]) {
      const more = a > b ? na : nb, few = a > b ? nb : na, ans = ask === 'more' ? more : few, hi = Math.max(a, b), lo = Math.min(a, b), d = hi - lo;
      return { line: on => `Which are <b>${ask}</b>? ${box(esc(ans), on)}`, ans,
        tools: [{ k: 'matchline', a, b }, { k: 'compare', a, b }, { k: 'cube', towers: [a, b] }],
        steps: [{ ask: `Count the ${esc(na)}. How many?`, askPic: picMatch(a, b, na, nb, 0), say: `Count the ${esc(na)}. There are ${u(a)}.`, pic: picMatch(a, b, na, nb, 1) }, { ask: `Count the ${esc(nb)}. How many?`, say: `Count the ${esc(nb)}. There are ${u(b)}.`, pic: picMatch(a, b, na, nb, 2) },
          { ask: 'Match them 1 to 1. How many have no partner?', say: `Match them 1 to 1. ${u(d)} ${d === 1 ? 'has' : 'have'} no partner.`, pic: picMatch(a, b, na, nb, 3) },
          { ask: `Which are ${ask}?`, askEq: ' ', say: ask === 'more' ? `${u(hi)} is more than <b>${lo}</b>.` : `${u(lo)} is fewer than <b>${hi}</b>.`, eq: `${cap(esc(ans))} are ${ask}.`, pic: picMatch(a, b, na, nb, 3) }] };
    },
    add([a, b]) {
      const s = a + b, big = Math.max(a, b), sm = Math.min(a, b), line = on => `<b>${a}</b> + <b>${b}</b> = ${box(s, on)}`;
      const tools = [{ k: 'tenframe', count: big, count2: sm, frames: s > 10 ? 2 : 1 }, { k: 'partwhole', whole: '?', parts: [a, b], answer: s }, { k: 'numberline', from: 0, to: s > 10 ? 20 : 10, step: 1, jumps: sm ? [[big, s, '+' + sm]] : [] }];
      if (!sm) return { line, ans: s, tools, steps: [{ say: `Show ${u(big)}.`, pic: picTen(big, 0) }, { say: `Add ${u(0)}. Nothing changes.`, eq: `${a} + ${b} = ${u(s)}`, pic: picTen(big, 0) }] };
      const from = a === b ? `Show ${u(big)}.` : `Start with the bigger number, ${u(big)}.`;
      if (s <= 10) return { line, ans: s, tools, steps: [{ say: from, pic: picTen(big, sm, false) }, { say: `Add ${u(sm)} more. Count on: ${Array.from({ length: sm }, (_, i) => big + i + 1).join(', ')}.`, pic: picTen(big, sm, true) }, { say: 'How many now?', eq: `${a} + ${b} = ${u(s)}`, pic: picTen(big, sm, true) }] };
      const n = 10 - big, r = sm - n;
      return { line, ans: s, tools, steps: [{ say: from, pic: picTen(big, sm, false) }, { ask: `<b>${big}</b> needs how many more to make 10?`, say: `<b>${big}</b> needs ${u(n)} more to make 10.`, pic: picTen(big, sm, false) },
        { ask: `Break <b>${sm}</b>: ${u(n)} makes the 10. How many are left?`, askEq: `${sm} = ${n} + ${u('?')}`, say: `Break <b>${sm}</b> into ${u(n)} and ${u(r)}.`, eq: `${big} + ${n} = 10`, pic: picTen(big, sm, true) }, { say: `Now add the ${u(r)}.`, eq: `10 + ${r} = ${u(s)}`, pic: picTen(big, sm, true) }] };
    },
    // break the 1-digit number to make the next ten: the sheet's own 3 lines are filled in
    apart([a, b]) {
      const w = Math.max(a, b), sm = Math.min(a, b), n = 10 - w % 10, r = sm - n, ten = w + n, s = a + b, first = a < b;
      const L1 = k => first ? `${box(r, k > 1)} + ${box(n, k > 1)} + <b>${w}</b>` : `<b>${w}</b> + ${box(n, k > 1)} + ${box(r, k > 1)}`, L2 = k => first ? `${box(r, k > 2)} + ${box(ten, k > 2)}` : `${box(ten, k > 2)} + ${box(r, k > 2)}`;
      return { line: (on, k = 9) => `<b>${a}</b> + <b>${b}</b> <span class="l">= ${L1(k)}</span><span class="l">= ${L2(k)}</span><span class="l">= ${box(s, on)}</span>`, ans: s,
        tools: [{ k: 'numberline', from: Math.floor(w / 10) * 10, to: ten + 10, step: 1, jumps: [[w, ten, '+' + n], [ten, s, '+' + r]] }, { k: 'base10', a: w, b: sm, op: '+' }, { k: 'partwhole', whole: sm, parts: [n, '?'], answer: r }],
        steps: [{ ask: `<b>${w}</b> needs how many more to make <b>${ten}</b>?`, askPic: picJump(w, n, r, 0), say: `<b>${w}</b> needs ${u(n)} more to make ${u(ten)}.`, pic: picJump(w, n, r, 1) }, { ask: `Break <b>${sm}</b> into ${u(n)} and what?`, askEq: `${sm} = ${n} + ${u('?')}`, say: `Break <b>${sm}</b> into ${u(n)} and ${u(r)}.`, eq: `${sm} = ${n} + ${r}`, pic: picJump(w, n, r, 2) }, { say: 'Make the ten.', eq: `${w} + ${n} = ${u(ten)}`, pic: picJump(w, n, r, 3) }, { say: `Add the ${u(r)} left.`, eq: `${ten} + ${r} = ${u(s)}`, pic: picJump(w, n, r, 4) }] };
    },
    // [a, b, unit, first part, second part]: "in all" stories
    story([a, b, unit, la, lb]) {
      const s = a + b, o = a % 10 + b % 10, c = o > 9 ? 1 : 0, ta = Math.floor(a / 10), tb = Math.floor(b / 10), t = ta + tb + c, q = n => unit === '$' ? '$' + n : n + ' ' + esc(unit);
      return { line: on => `<b>${unit === '$' ? '$' : ''}${a}</b> + <b>${unit === '$' ? '$' : ''}${b}</b> = ${box(q(s), on)}`, ans: q(s),
        tools: [{ k: 'barmodel', mode: 'partwhole', whole: '?', parts: [a, b], answer: s }, { k: 'column', op: '+', a, b }, { k: 'base10', a, b, op: '+' }],
        steps: [{ say: `Find the 2 numbers: ${u(q(a))} and ${u(q(b))}. How many in all? Add.`, pic: picBar(a, b, la, lb, 0, unit) },
          { ask: 'Add the ones.', say: `Add the ones.${c ? ` 10 ones make ${u('1 ten')}.` : ''}`, eq: `${a % 10} + ${b % 10} = ${u(o)}`, pic: picCol(a, b, 2) },
          { say: `Add the tens.${c ? ' Do not forget the 1 ten you made.' : ''}`, eq: `${ta} + ${tb}${c ? ' + 1' : ''} = ${u(t + ' tens')}`, pic: picCol(a, b, 3) },
          { say: 'Write the answer with its unit.', eq: u(q(s)), pic: picBar(a, b, la, lb, s, unit) }] };
    },
    // [n, n, d]: the same denominator
    like([p, q, d]) {
      const sg = p > q ? '&gt;' : p < q ? '&lt;' : '=', w = p > q ? 'is greater than' : p < q ? 'is less than' : 'is equal to', pt = n => n === 1 ? '1 part' : n + ' parts';
      return { line: on => `${fr(p, d)} ${box(sg, on)} ${fr(q, d)}`, ans: p > q ? '>' : p < q ? '<' : '=',
        tools: [{ k: 'compare', a: `${p}/${d}`, b: `${q}/${d}` }, { k: 'fractionbar', den: d, shaded: p, bars: 1 }, { k: 'fractionlines', dens: [d], to: 1, marks: p === q ? [`${p}/${d}`] : [`${p}/${d}`, `${q}/${d}`] }],
        steps: [{ say: `Look at the bottom numbers. Both are ${u(d)}. The parts are the same size.`, pic: picBars([p, q], d, 1) }, { say: `Look at the top numbers. ${fr(p, d)} is ${u(pt(p))}. ${fr(q, d)} is ${u(pt(q))}.`, pic: picBars([p, q], d, 2) },
          { say: p === q ? 'The same number of parts.' : `<b>${p}</b> ${w} <b>${q}</b>.`, eq: `${fr(p, d)} ${u(sg)} ${fr(q, d)}`, pic: picBars([p, q], d, 2) }] };
    },
    // [n, d, total, shape]: n/d of a total in d equal rows
    of([n, d, t, sh]) {
      const e = t / d, a = e * n, un = e === 1 ? sh : sh + 's';
      return { line: (on, k = 9) => `${fr(1, d)} of <b>${t}</b> = ${box(e, k > 1)}<span class="l">${fr(n, d)} × <b>${t}</b> = ${box(a, on)}</span>`, ans: a, ans1: e,
        tools: [{ k: 'fracamount', total: t, num: n, den: d, answer: a }, { k: 'barmodel', mode: 'share', total: t, groups: d, each: '?', answer: e }, { k: 'sharemat', total: t, groups: d, mode: 'share' }],
        steps: [{ say: `There are ${u(d)} equal rows. 1 row is ${fr(1, d)}.`, pic: picRows(d, e, 0, sh) }, { say: `1 row has ${u(e)} ${un}.`, eq: `${t} ÷ ${d} = ${u(e)}`, pic: picRows(d, e, 1, sh) }, { say: `${fr(n, d)} is ${u(n + ' rows')}.`, eq: `${n} × ${e} = ${u(a)}`, pic: picRows(d, e, n, sh) }] };
    },
    // ['8 1/2', '2 2/8']: any two fractions, the first one bigger
    sub(ab) {
      const rd = s => { const m = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(s); return { w: +m[1] || 0, n: +m[2], d: +m[3], N: (+m[1] || 0) * +m[3] + +m[2] }; };
      const [A, B] = ab.map(rd), D = lcm(A.d, B.d), p = A.N * D / A.d, q = B.N * D / B.d, r = p - q, g = gcd(r, D), n = r / g, d = D / g;
      const show = f => f.w ? `<b>${f.w}</b>${fr(f.n, f.d)}` : fr(f.n, f.d), st = [];
      if (A.w || B.w) st.push({ askPic: picWholes(A.N, A.d, 0), say: 'Change each mixed number to a fraction.', eq: [A, B].filter(f => f.w).map(f => `<span class="l">${f.w}${fr(f.n, f.d)} = ${u(fr(f.N, f.d))}</span>`).join(''), pic: picWholes(A.N, A.d, 0) });
      if (A.d !== B.d) st.push({ say: `The bottom numbers are <b>${A.d}</b> and <b>${B.d}</b>. Make both ${u(D)}.`, eq: [A, B].filter(f => f.d !== D).map(f => `<span class="l">${fr(f.N, f.d)} = ${u(fr(f.N * D / f.d, D))}</span>`).join(''), pic: picWholes(p, D, 0) });
      st.push({ say: `Take away ${u(q)} parts. The parts are the same size now.`, eq: `${fr(p, D)} − ${fr(q, D)} = ${u(fr(r, D))}`, pic: picWholes(p, D, q) });
      if (g > 1 || n >= d) st.push({ say: g > 1 ? `Simplify. Divide the top and the bottom by ${u(g)}.` : 'Write it as a mixed number.', eq: `${fr(r, D)} = ${g > 1 && n > d && d > 1 ? fr(n, d) + ' = ' : ''}${u(mx(n, d))}`, pic: picWholes(r, D, 0) });
      const lim = Math.ceil(p / D), lo = Math.floor(r / D);
      return { line: on => `${show(A)} − ${show(B)} = ${box(mx(n, d), on)}`, ans: n % d ? (n > d ? Math.floor(n / d) + ' ' : '') + n % d + '/' + d : String(n / d), val: n / d,
        // the bars show up to 4 wholes; the number line starts at the whole below the answer, so the jump is easy to see
        tools: [{ k: 'fractionstrips', dens: [...new Set([1, A.d, B.d, D])] }, lim <= 4 && { k: 'fractionbar', den: D, shaded: p, bars: lim },
          (lim - lo) * D <= 96 && { k: 'numberline', from: lo, to: lim, den: D, labels: 'ends', jumps: [[p + '/' + D, r + '/' + D, '−' + q + '/' + D]] }].filter(Boolean),
        steps: st };
    }
  };
  // the end of the steps: [why the answer is right, what the class echoes]
  const ENDS = {
    more: () => ['The ones with no partner are the extra ones.', 'Match them. Look for the extra.'],
    add: ([a, b]) => a + b > 10 && a && b ? ['Breaking a number does not change how many there are, and 10 is easy to add to.', 'Make 10. Then add the rest.'] : ['We put the 2 groups together, so the last number tells how many.', 'Start big. Count on.'],
    apart: () => ['Breaking a number does not change how many there are, and tens are easy to add to.', 'Make the ten. Then add the rest.'],
    story: () => ['The 2 parts together make the whole.', 'Part and part make the whole.'],
    like: () => ['The parts are the same size, so more parts is more.', 'Same size parts. Compare the top.'],
    of: () => ['The bottom number cuts the whole into equal groups. The top number tells how many groups to take.', 'Divide by the bottom. Times the top.'],
    sub: () => ['We can only take parts away when the parts are the same size.', 'Same size parts. Then subtract.']
  };
  if (typeof module !== 'undefined' && module.exports) { module.exports = { KINDS, ENDS }; return; }

  /* ---------- on the sheet page ---------- */
  root.AwsajSheetSteps = async function (id, dataUrl, api) {
    const all = await fetch(dataUrl).then(r => r.ok ? r.json() : {}).catch(() => ({})), Y = root.AwsajMwTypes; let D = all[id], only = false;
    if ((!D || !KINDS[D.kind]) && Y) { const e = (await fetch(new URL('mw4k_p1/' + Y.shard(id) + '.json', dataUrl)).then(r => r.ok ? r.json() : {}).catch(() => ({})))[id];
      const part = l => l.map(a => a.map(v => v / 1000)), P = e ? [e].concat(e.more || []) : [];
      D = e && { p: P.map(g => g.p || []), names: P.map(g => g.n), c: P.map(g => g.p && part(g.at || e.at)), at: P.map(g => g.p && part(g.f || e.f)) }; only = true; }
    else if (D) D = Object.assign({}, D, { names: D.p.map(() => D.names), at: D.p.map(() => D.at) });
    if (!D || !(only || KINDS[D.kind])) return false;
    // Column method on every problem that adds, subtracts, multiplies or divides, and Area model when it multiplies or divides (Ana, 29 Dec 2026), after its other tools
    const all4 = m => { const R = root.AwsajAlways; if (!R) return m.tools; const w = m.q || (m.line ? m.line(false, 0) : ''), r = R.read({ words: String(w).replace(/<[^>]+>/g, ' '), key: String(m.ans === undefined ? '' : m.ans), row: m.tools });
      return m.tools.concat([r.col, r.area].filter(c => c && !m.tools.some(t => t.k === c.k))); };
    const NAME = 'Steps', make = x => { if (!only) { const o = Object.assign(KINDS[D.kind](x), { end: ENDS[D.kind](x) }); o.tools = all4(o); return o; } let m = null; try { m = Y.T[x[0]](...x.slice(1)); m.tools = all4(m); } catch (e) { } const own = m && root.AwsajSheetOwn && root.AwsajSheetOwn(x[0], x.slice(1));
      return { only: true, q: esc(m ? m.q : ''), line: own ? own.line : null, w: m && Y.words(x[0], x.slice(1), m), own: own ? own.steps : [], first: !!own && root.AwsajSheetOwn.first(x[0], x.slice(1)), tools: m && m.tools.length ? m.tools : api.best(), mine: !!(m && m.tools.length), steps: [], end: root.AwsajSheetOwn && root.AwsajSheetOwn.end(x[0], x.slice(1)), slide: x[0] === 'para', graph: x[0] === 'ask', draws: /^(tri|para|cells|ordinal|lines|weigh|ask)$/.test(x[0]) }; };
    const A = () => root.AwsajAplus || {}, nm = (j, i = pg) => (D.names[i] || [])[j] || j + 1;
    let pg = -1, cur = -1, pt = 0, k = 0, M = null;
    /* Ask, answer, why (Tim, 23 Dec), as in the tools: a step that works a number out asks for it first, the next press gives it,
       and after the answer one more press gives Why and Class echo. ph: 'ask', '' (the step), 'why' */
    let ph = '';
    const askOf = i => root.AWSAJ_ASK_OFF || !M || !root.AwsajSheetOwn ? null : root.AwsajSheetOwn.ask(M.steps, i);
    const at = i => { k = i; ph = askOf(i) ? 'ask' : ''; };
    const partsOf = (p, j) => only && Y.parts && D.p[p] && D.p[p][j] && Y.parts(D.p[p][j]) || null;
    const pane = document.createElement('div'); pane.id = 'mwSteps';
    const host = document.getElementById('guide'); if (!host) return false;
    host.parentElement.classList.add('mw-st'); host.after(pane);
    document.body.classList.add('mwsteps');
    // the first tab is Steps here: a sheet has no Guide
    const tabName = () => { const t = document.querySelector('.ap-tab[data-id=guide]'); if (t && t.querySelector('.tn').textContent !== NAME) { t.querySelector('.tn').textContent = NAME; t.title = 'Steps (each problem, one step at a time)'; } };
    // the blue numbers and the gold frame on the sheet
    const marks = () => document.querySelectorAll('.spage').forEach((sp, i) => {
      if (!D.p[i] || !D.p[i].length || sp.querySelector('.mw-n')) return;
      const cv = sp.querySelector('canvas:not(.sink)'), W = () => [cv.offsetLeft, cv.offsetTop, cv.offsetWidth, cv.offsetHeight];
      const lay = document.createElement('div'); lay.className = 'mw-lay'; const w = W(); Object.assign(lay.style, { left: w[0] / sp.offsetWidth * 100 + '%', top: w[1] / sp.offsetHeight * 100 + '%', width: w[2] / sp.offsetWidth * 100 + '%', height: w[3] / sp.offsetHeight * 100 + '%' });
      lay.innerHTML = '<span class="mw-fr" hidden></span>' + D.p[i].map((_, j) => `<button type="button" class="mw-n" data-i="${i}" data-j="${j}" style="left:${(D.c ? D.c[i][j][0] : D.at[i][j][0] + D.n[0] - (j > 8 ? D.n[2] || 0 : 0)) * 100}%;top:${(D.c ? D.c[i][j][1] : D.at[i][j][1] + D.n[1]) * 100}%" aria-label="Steps for problem ${esc(nm(j, i))}">${esc(nm(j, i))}</button>`).join('');
      sp.append(lay);
      lay.addEventListener('click', e => { const b = e.target.closest('.mw-n'); if (b) { e.stopPropagation(); tap(+b.dataset.i, +b.dataset.j); zoom(); } });
    });
    function frame() { document.querySelectorAll('.spage').forEach((sp, i) => { const f = sp.querySelector('.mw-fr'); if (!f) return; const on = i === pg && cur >= 0; f.hidden = !on; f.classList.toggle('sfocus', on); if (on) { const a = D.at[pg][cur]; Object.assign(f.style, { left: a[0] * 100 + '%', top: a[1] * 100 + '%', width: a[2] * 100 + '%', height: a[3] * 100 + '%' }); }
      sp.querySelectorAll('.mw-n').forEach((b, j) => b.classList.toggle('on', on && j === cur)); }); }
    // the hand on a problem: a click anywhere in its box opens it, not only on its number (a pen writes there, and a drag moves the page)
    const under = e => { const sp = e.target.closest && e.target.closest('.spage'), lay = sp && sp.querySelector('.mw-lay'); if (!lay || document.body.classList.contains('inking') || /\bmg-(color|answer)\b/.test(document.body.className)) return null;
      const i = [...document.querySelectorAll('.spage')].indexOf(sp), b = lay.getBoundingClientRect(), x = (e.clientX - b.left) / b.width, y = (e.clientY - b.top) / b.height;
      const L = (D.at[i] || []).map((a, j) => [j, a]).filter(([, a]) => x >= a[0] && x <= a[0] + a[2] && y >= a[1] && y <= a[1] + a[3]).sort((p, q) => p[1][2] * p[1][3] - q[1][2] * q[1][3]);
      return L.length && D.p[i][L[0][0]] ? [i, L[0][0]] : null; };
    const sheet = document.getElementById('sheet'); let from = null;
    sheet.addEventListener('pointerdown', e => { from = [e.clientX, e.clientY]; }, true);
    sheet.addEventListener('click', e => { if (from && Math.hypot(e.clientX - from[0], e.clientY - from[1]) > 8) return; const h = under(e); if (h) { tap(...h); zoom(); } });
    sheet.addEventListener('pointermove', e => { if (!e.buttons) sheet.classList.toggle('mw-over', !!under(e)); });
    /* the problem goes into the tool that is open, or into Steps when that tool is not one of the problem's own (Tim, 23 Dec) */
    const openTool = () => A().S && !A().S.collapsed && /^tool:/.test(A().S.active) ? A().W[A().S.active.slice(5)] : null;
    function show(tool) { const big = A().toolLarge && A().toolLarge(); if (A().W) Object.values(A().W).forEach(w => { if (w.where !== 'tab') load(w); }); if (!(tool && load(tool)) && A().activate) { A().activate('guide'); if (big) large(true); } }
    // the Steps tab in the large window, the same as a tool's own (aplus.js A.steps); the button stays in the row of the problem numbers
    const LG = () => A().steps, isLarge = () => !!LG() && LG().wide();
    function large(on) { if (LG()) LG().set(on); largeBtn(); }
    const icon = up => `<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${up ? '<path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/>' : '<path d="M4 14h6v6M20 10h-6V4M14 10l7-7M3 21l7-7"/>'}</svg>`;
    function largeBtn() { const b = pane.querySelector('.mw-lg'); if (!b || !LG()) return; const on = isLarge(), t = on ? LG().back : 'Larger window'; b.hidden = !LG().can(); if (b.getAttribute('aria-label') === t) return; b.setAttribute('aria-label', t); delete b.dataset.awtip; if (on) b.removeAttribute('title'); else b.title = t; b.innerHTML = icon(!on) + (on ? `<span>${t}</span>` : ''); }
    function tap(i, j) { const tool = openTool(); pick(i, j); show(tool); }
    // the page zooms in to the problem (the player's own zoom for a lesson's PDF page); the Whole page button or Focus goes back
    function zoom() { if (A().refocus) A().refocus(); }
    const cam = () => A().cam && A().cam(), zoomed = () => { const c = cam(); return !!c && !c.free && !c.overview; };
    const whole = document.createElement('button'); whole.type = 'button'; whole.id = 'mwWhole'; whole.textContent = 'Whole page'; whole.hidden = true;
    whole.onclick = () => { const c = cam(); if (c) { c.overview = true; c.uz = 1; c.focus(); } whole.hidden = true; };
    /* the big Back and Next go from problem to problem (its parts too), then on to the next page; the Page buttons turn the pages (Tim, 23 Dec).
       What is open stays open with the new problem in it, and a zoom moves along. */
    const last = () => !more() && cur === (D.p[pg] || []).length - 1, first = () => cur <= 0 && !pt;
    function step(d) {
      const z = zoomed(), tool = openTool();
      if (d > 0 ? last() : first()) { const q = pg + d; if (q < 0 || q >= D.p.length) return; const L = D.p[q] || [], j = d > 0 && L.length ? 0 : L.length - 1, P = d < 0 && j >= 0 && partsOf(q, j); pick(q, j, P ? P.length - 1 : 0); if (!z || j < 0) A().sheetPage(q); }
      else if (d > 0) { if (more()) pick(pg, cur, pt + 1); else pick(pg, cur + 1); }
      else if (pt) pick(pg, cur, pt - 1); else pick(pg, cur - 1, (partsOf(pg, cur - 1) || [0]).length - 1);
      show(tool); if (z && cur >= 0) zoom();
    }
    // a Page button: the whole page, with its first problem picked
    const page = q => { if (q !== pg) { const tool = openTool(); pick(q, D.p[q] && D.p[q].length ? 0 : -1); if (tool) load(tool); } };
    root.AwsajSheetNav = { step, page, end: d => d > 0 ? last() && pg >= D.p.length - 1 : first() && pg <= 0, line: () => M ? { n: String(nm(cur)), html: (partsOf(pg, cur) ? `<b>${esc(partsOf(pg, cur)[pt].n)}</b> ` : '') + (M.line ? M.line(false, 0) : fracs(M.q || '')) } : null,
      next: () => more() ? 'Next part' : last() ? (pg < D.p.length - 1 ? 'Next page' : 'Next problem') : 'Next problem',
      name: () => M ? `Problem ${nm(cur)}${D.names[pg] ? '' : ` of ${D.p[pg].length}`}${partsOf(pg, cur) ? `, ${partsOf(pg, cur)[pt].n}` : ''}` : '' };
    const seen = new WeakMap(), now = () => [pg, cur, pt].join();   // the problem each open tool shows
    function load(w) {
      const TK = root.AwsajTK, d = TK && TK.defs[w.k], t = M && (M.mine || !M.only) && M.tools.find(t => t.k === w.k || d && TK.defs[t.k] === d); if (!t) return false;
      A().openTool(Object.assign({}, t)); seen.set(w.el, now()); return true;
    }
    // a tool tab opened again after another problem was picked, or after a page turn
    function fresh() { const w = openTool(); if (!w || !w.el) return;
      if (seen.has(w.el) && seen.get(w.el) !== now()) load(w); seen.set(w.el, now()); }
    // the tools read the problem's words and answer from here (tk.js probEl), so that they can show it step by step; never on the screen
    function tell() { const w = M && (M.w || { html: M.line(false), ans: M.ans }), d = w && document.createElement('div'); if (d) { d.innerHTML = (w.html || esc(w.text)) + (w.ans == null || w.ans === '' ? '' : ` <div class="answer">Answer: ${esc(w.ans)}</div>`); } root.AwsajSheetProblem = d || null; }
    /* a tool with no Show me for this problem shows our own steps (tk.js replan): the tool's own picture first (the real thing), then our pictures.
       before: asked before the tool's own Show me (a parallelogram: its tools only know the rectangle).
       Only for the problem's own set-ups, never for another tool the teacher opens. */
    root.AwsajSheetShow = (k, cfg, before) => { if (before && !(M && M.slide)) return null;
      const Q = '<b class="dm-q">?</b>', o = M && M.only && M.own.length && M.tools.some(t => (t.k === k || t.k === (cfg || {}).k) && Object.keys(t).every(f => f === 'k' || JSON.stringify(t[f]) === JSON.stringify((cfg || {})[f]))) ? M : null; if (!o) return null;
      const n = o.own.length, chip = (h, z) => `<span class="dm-own${z ? ' z' : ''}">${h}</span>`; let pic = '';
      return { sheetOwn: true, eq: d => `<span class="dm-own-eq">${o.line(!!d)}</span>`, steps: o.own.map((x, i) => { pic = x.tp || x.pic || pic; const p = i || o.draws ? pic : '', z = i === n - 1, a = i ? root.AwsajSheetOwn.ask(o.own, i, Q) : null;
        return { ask: a ? chip(a.say) + (a.eq ? ` <span class="dm-own-e">${chip(a.eq)}</span>` : '') : '', say: chip(x.say, z) + (x.eq ? ` <span class="dm-own-e">${chip(x.eq, z)}</span>` : '') + (z && o.end ? `<span class="dm-whyl"><span class="dm-tag dm-why-t">Why?</span> ${o.end[0]}</span><span class="dm-echo"><span class="dm-tag dm-echo-t">Class echo</span> ${o.end[1]}</span>` : ''), run: S => { S.own = p; } }; }) };
    };
    function pick(p, j, part = 0) { pg = p; cur = j; pt = part; k = 0; ph = ''; drop(); const P = partsOf(p, j); M = j < 0 ? null : make(P ? P[pt].x : D.p[p][j]); if (M) at(0); tell(); frame(); draw(); if (A().setSheetBest) A().setSheetBest(M ? M.tools : api.best(), M ? `problem ${nm(j)}${P ? `, ${P[pt].n}` : ''}` : ''); }
    // the next part of this problem
    const more = () => { const P = partsOf(pg, cur); return P && pt < P.length - 1 ? P[pt + 1].n : ''; };
    // the Show me of the problem's own tool, inside the tab: the first tool that can show this problem step by step
    let tool = null;
    function drop() { pane.classList.remove('has-tool'); if (tool) { tool.destroy(); tool = null; } }
    function embed(nums) {
      const TK = root.AwsajTK; if (!TK || !TK.embed || !M.mine) return false;
      drop(); pane.classList.add('has-tool'); pane.innerHTML = nums + '<div class="tool"></div>'; const at = pane.querySelector('.tool');
      // a question about a graph: only the graph of the sheet's own kind, else our own steps, which draw that kind
      for (let i = 0; i < (M.graph ? 1 : M.tools.length) && !tool; i++) { let c = null; try { c = TK.embed(M.tools[i].k, at, M.tools[i]); } catch (e) { c = null; } if (c && c.dplan && !c.dplan.sheetOwn) { tool = c; tool.i = i; } else { if (c) c.destroy(); at.innerHTML = ''; } }
      if (!tool) { drop(); return false; }
      const on = pane.querySelector('.nums .on'); if (on) { const r = on.parentElement; r.scrollLeft = on.offsetLeft - r.offsetLeft - r.clientWidth / 2 + 22; }
      tool.draw(); return true;
    }
    const partRow = () => { const P = partsOf(pg, cur); return P ? `<div class="parts" role="group" aria-label="Parts of problem ${esc(nm(cur))}">${P.map((x, i) => `<button type="button" data-pt="${i}" class="${i === pt ? 'on' : ''}"${i === pt ? ' aria-current="true"' : ''}>${esc(x.n)}</button>`).join('')}</div>` : ''; };
    const fracs = q => q.replace(/(\d+) (\d+)\/(\d+)|(\d+|\?)\/(\d+|\?)/g, (_, w, n, d, a, b) => w ? w + fr(n, d) : fr(a, b)).replace(/(^|[^>])\?/g, `$1${box('', false)}`);
    function draw() { paint(); largeBtn(); }
    function paint() {
      const list = D.p[pg] || [], nums = `<div class="mw-top"><div class="mw-nl"><div class="nums" role="group" aria-label="Problems on this page">${list.map((_, j) => `<button type="button" data-j="${j}" class="${j === cur ? 'on' : ''}"${j === cur ? ' aria-current="true"' : ''}>${nm(j)}</button>`).join('')}</div>` + partRow() + `</div>${M ? '<button type="button" class="mw-lg"></button>' : ''}</div>`;
      if (!M) { pane.innerHTML = list.length ? `<h3>Pick a problem</h3>${nums}` : '<h3>No problems to open on this page</h3><p>The Tools tab works on every page.</p>'; return; }
      const tl = M.tools.map((t, i) => `<button type="button" data-t="${i}">${esc(A().toolName ? A().toolName(t.k) : t.k)}</button>`).join('');
      if (only && !M.steps.length) { if (!M.first && embed(nums)) return; if (M.own.length) { M.steps = M.own; at(0); } }
      if (!M.steps.length) { const q = M.q; pane.innerHTML = nums + `<div class="no pn">Problem ${esc(nm(cur))}</div>` + (q ? `<div class="q">${fracs(q)}</div>` : '') + (tl ? `<div class="tl big"><b>★ Tools with these numbers</b><div>${tl}</div></div>` : ''); return; }
      const n = M.steps.length, asks = ph === 'ask' ? askOf(k) : null, why = ph === 'why', last = k === n - 1 && !asks, done = last && (why || !M.end || !!root.AWSAJ_ASK_OFF), s = asks || M.steps[k];
      // the question stands over the picture of the step before, so the picture does not give the answer
      const pic = (asks && !k ? M.steps[0].askPic : (M.steps[asks ? k - 1 : k] || {}).pic) || '';
      pane.innerHTML = nums + `<div class="q">${M.line(last, asks ? k : k + 1)}</div><div class="pic">${pic}</div><div class="no">${why ? 'Why it works' : `Step ${k + 1} of ${n}`}</div>` +
        M.steps.slice(0, why ? n : k).map((x, i) => `<div class="old"><i>${i + 1}</i><span>${x.say}${x.eq ? ` <span class="e">${x.eq}</span>` : ''}</span></div>`).join('') +
        `<div class="now${asks ? ' ask' : why ? ' why' : ''}" aria-live="polite">${why ? `<div><b class="tg">Why?</b> ${M.end[0]}</div><div class="ec"><b class="tg">Class echo</b> ${M.end[1]}</div>` : `<div>${s.say}</div>${s.eq ? `<div class="e">${s.eq}</div>` : ''}`}</div>` +
        `<div class="go"><button type="button" data-g="-1"${k || why || (ph === '' && askOf(0) && !root.AWSAJ_ASK_OFF) ? '' : ' disabled'}>‹ Back</button><button type="button" class="m" data-g="1"${done ? ' disabled' : ''}>Next step ›</button></div>` +
        `<div class="tl"><b>★ Tools with these numbers</b><div>${tl}</div></div>`;
      const now = pane.querySelector('.now'); if (now.scrollIntoView && k) pane.querySelector('.go').scrollIntoView({ block: 'nearest' });
    }
    pane.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b || b.closest('.tool')) return;
      if (b.classList.contains('mw-lg')) large(!isLarge());
      else if (b.dataset.j) pick(pg, +b.dataset.j);
      else if (b.dataset.pt) pick(pg, cur, +b.dataset.pt);
      else if (b.dataset.t) A().openTool(Object.assign({}, M.tools[+b.dataset.t]));
      else if (b.dataset.g) { const g = +b.dataset.g, n = M.steps.length;
        if (g > 0 && ph === 'ask') ph = ''; else if (g > 0 && k < n - 1) at(k + 1); else if (g > 0 && M.end && !root.AWSAJ_ASK_OFF) ph = 'why';
        else if (g < 0 && ph === 'why') ph = ''; else if (g < 0 && k) { k--; ph = ''; } else if (g < 0) at(0);
        draw(); }
    });
    // the picked problem is still on the screen: the page is the same, also when a zoom shows some of the next page
    const inView = () => { const f = document.querySelector('.mw-fr:not([hidden])'); if (!f) return false; const a = f.getBoundingClientRect(), b = sheet.getBoundingClientRect(); return Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > Math.min(a.height, b.height) * .4; };
    document.body.append(whole);
    const seeWhole = () => { whole.hidden = !zoomed() || !!(A().toolLarge && A().toolLarge()); sheet.classList.toggle('mw-zoom', !whole.hidden); if (whole.hidden) return; const d = document.getElementById('apdeck'), b = document.getElementById('mwBar'), l = d ? d.getBoundingClientRect().left : 0; whole.style.top = (b ? b.getBoundingClientRect().bottom : 0) + 10 + 'px'; whole.style.right = innerWidth - (l > innerWidth / 2 ? l : innerWidth) + 14 + 'px'; };   // at the top right of the page's room
    const tick = () => { tabName(); marks(); const p = api.page(); seeWhole(); largeBtn(); if (p !== pg && document.querySelector('.mw-n') && !inView()) pick(p, D.p[p] && D.p[p].length ? 0 : -1); fresh(); };
    setInterval(tick, 250); tick();
    if (A().activate) A().activate('guide');
    return true;
  };
})(typeof window !== 'undefined' ? window : globalThis);
