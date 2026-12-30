// Independent solvers for the Fractions strand (lessons/regen/strands/fractions.js).
// Used by the shared runner (node lessons/regen/strands_test.js 60 fractions) and runnable alone:
//   node lessons/regen/strands/fractions_test.js 60
// Every answer is worked out here from the student text (prompt, frame, story) and by counting
// the drawn parts in the picture, never from p.values or p.meta.
'use strict';

const BLUE = '#9ecbe8', ORNG = '#f6b26b', GREEN = '#9fd38a';
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a; }
function lowest(n, d) { const g = gcd(n, d); return [n / g, d / g]; }
// a rational as [num, den] (BigInt-free; numbers stay small)
function fracAnswer(n, d, forceMixed) {
  const [a, b] = lowest(n, d);
  if (forceMixed || a > b) { const w = Math.floor(a / b), r = a % b; return r ? [String(w), String(r), String(b)] : [String(w)]; }
  return [String(a), String(b)];
}
// '2 3/4' or '3/4' or '5' -> [num, den]
function parseQ(s) {
  s = s.trim();
  let m = /^(\d+) (\d+)\/(\d+)$/.exec(s); if (m) return [+m[1] * +m[3] + +m[2], +m[3], true];
  m = /^(\d+)\/(\d+)$/.exec(s); if (m) return [+m[1], +m[2], false];
  m = /^(\d+)$/.exec(s); if (m) return [+m[1], 1, false];
  throw new Error('not a fraction: ' + s);
}
// exact decimals: string -> [units, dp]
function dparse(s) { s = String(s).replace(/,/g, ''); const p = s.split('.'); return [Number(p[0] + (p[1] || '')), (p[1] || '').length]; }
function dfmt(u, dp) {
  let s = String(Math.abs(u)); if (!dp) return s;
  while (s.length <= dp) s = '0' + s;
  return s.slice(0, s.length - dp) + '.' + s.slice(s.length - dp);
}
function dtrim(s) { return s.includes('.') ? s.replace(/0+$/, '').replace(/\.$/, '') : s; }
function same(a, b, dp) { return a * 10 ** (dp - b[1]); }
function addDec(x, y, sub) { const a = dparse(x), b = dparse(y), dp = Math.max(a[1], b[1]); const u = a[0] * 10 ** (dp - a[1]) + (sub ? -1 : 1) * b[0] * 10 ** (dp - b[1]); return [u, dp]; }
function commaFmt(s) { const [w, f] = s.split('.'); return Number(w).toLocaleString('en-US') + (f ? '.' + f : ''); }
function plain(svgText) { return svgText.replace(/<[^>]+>/g, ''); }
function texts(svg) { return [...String(svg).matchAll(/<text\b[^>]*>(.*?)<\/text>/g)].map((m) => ({ attrs: m[0].slice(0, m[0].indexOf('>')), t: plain(m[1]) })); }

// ---- picture readers
function rects(svg) { return [...String(svg).matchAll(/<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)" fill="([^"]+)"/g)].map((m) => ({ x: +m[1], y: +m[2], w: +m[3], h: +m[4], fill: m[5] })); }
function readBar(H, svg, name) {
  const g = H.part(svg, name);
  if (!g) return null;
  const rs = rects(g);
  const widths = rs.map((r) => r.w), eq = widths.every((w) => Math.abs(w - widths[0]) < 0.02);
  let touch = true; for (let i = 1; i < rs.length; i++) if (Math.abs(rs[i].x - (rs[i - 1].x + rs[i - 1].w)) > 0.03) touch = false;
  H.ok(eq && touch, 'fractions: bar parts are truly equal and side by side');
  return { d: rs.length, blue: rs.filter((r) => r.fill === BLUE).length, orange: rs.filter((r) => r.fill === ORNG).length,
    x0: rs[0].x, x1: rs[rs.length - 1].x + rs[rs.length - 1].w, crosses: (g.match(/data-x="1"/g) || []).length };
}
function readBars(H, svg) { const out = []; for (let i = 0; ; i++) { const b = readBar(H, svg, 'bar' + i); if (!b) break; out.push(b); } return out; }
function readPie(H, svg, name) {
  const g = H.part(svg, name);
  if (!g) return null;
  const ps = [...g.matchAll(/<path d="M ([\d.]+) ([\d.]+) L ([\d.-]+) ([\d.-]+) A [\d.]+ [\d.]+ 0 0 1 ([\d.-]+) ([\d.-]+) Z" fill="([^"]+)"/g)];
  if (!ps.length) { const c = /<circle[^>]*fill="([^"]+)"/.exec(g); return { d: 1, blue: c && c[1] === BLUE ? 1 : 0 }; }
  const ang = ps.map((m) => { const cx = +m[1], cy = +m[2]; let a0 = Math.atan2(+m[4] - cy, +m[3] - cx), a1 = Math.atan2(+m[6] - cy, +m[5] - cx); let da = a1 - a0; while (da <= 0) da += 2 * Math.PI; return da; });
  H.ok(ang.every((a) => Math.abs(a - 2 * Math.PI / ps.length) < 1e-3), 'fractions: circle parts are truly equal');
  return { d: ps.length, blue: ps.filter((m) => m[7] === BLUE).length };
}
function readPies(H, svg) { const out = []; for (let i = 0; ; i++) { const p = readPie(H, svg, 'pie' + i); if (!p) break; out.push(p); } return out; }
function readGrid(H, svg, name) {
  const g = H.part(svg, name); if (!g) return null;
  const rs = rects(g).filter((r) => r.fill !== 'none');
  H.ok(rs.every((r) => Math.abs(r.w - rs[0].w) < 0.01 && Math.abs(r.h - rs[0].w) < 0.01), 'fractions: grid squares are equal');
  return { d: rs.length, blue: rs.filter((r) => r.fill === BLUE).length, orange: rs.filter((r) => r.fill === ORNG).length, green: rs.filter((r) => r.fill === GREEN).length,
    cols: new Set(rs.map((r) => r.x)).size, rows: new Set(rs.map((r) => r.y)).size };
}
function readGrids(H, svg) { const out = []; for (let i = 0; ; i++) { const p = readGrid(H, svg, 'grid' + i); if (!p) break; out.push(p); } return out; }
function ticks(svg) { return [...String(svg).matchAll(/<line data-tick="1" x1="([\d.]+)"/g)].map((m) => +m[1]); }
function arrowX(H, svg) { return +/<line x1="([\d.]+)"/.exec(H.part(svg, 'arrow'))[1]; }
const dBand = (d) => (d <= 2 ? 0 : d <= 4 ? 1 : d <= 6 ? 2 : d <= 8 ? 3 : d <= 10 ? 4 : 5);
const totBand = (t) => (t <= 10 ? 0 : t <= 20 ? 1 : t <= 100 ? 2 : 3);
const FR = String.raw`(\d+ \d+\/\d+|\d+\/\d+)`;

// one shape cut into parts (fractions_equal_shape): each part's size from its own rect or circle sector
function readShape(H, svg) {
  const g = H.part(svg, 'shape0');
  if (!g) return null;
  const shape = (/data-shape="(\w+)"/.exec(g) || [])[1];
  let parts = rects(g).map((r) => ({ a: r.w * r.h, fill: r.fill }));
  if (!parts.length) {
    parts = [...g.matchAll(/<path d="M ([\d.]+) ([\d.]+) L ([\d.-]+) ([\d.-]+) A [\d.]+ [\d.]+ 0 [01] 1 ([\d.-]+) ([\d.-]+) Z" fill="([^"]+)"/g)].map((m) => {
      const cx = +m[1], cy = +m[2]; let da = Math.atan2(+m[6] - cy, +m[5] - cx) - Math.atan2(+m[4] - cy, +m[3] - cx);
      while (da <= 1e-9) da += 2 * Math.PI;
      return { a: da, fill: m[7] };
    });
    H.ok(Math.abs(parts.reduce((s, x) => s + x.a, 0) - 2 * Math.PI) < 1e-3, 'fractions_equal_shape: the sectors make a whole circle');
  }
  const mn = Math.min(...parts.map((x) => x.a)), mx = Math.max(...parts.map((x) => x.a)), eq = mx / mn < 1.005;
  // not equal parts are never nearly equal: the smallest is at most 4 fifths of the biggest
  H.ok(eq || mn / mx <= 0.81, 'fractions_equal_shape: unequal parts look unequal');
  return { shape, n: parts.length, k: parts.filter((x) => x.fill === BLUE).length, eq, pie: shape === 'pie' ? 1 : 0, grid: shape === 'grid2' ? 1 : 0 };
}
const HOW_VAL = { 'one third': [1, 3], 'one half': [1, 2], 'one fourth (quarter)': [1, 4], 'two fourths': [2, 4], 'three fourths (quarters)': [3, 4], 'one whole': [1, 1] };

// a number line with missing labels (fractions_line_fill): every label by its tick, the letters A, B, C in the boxes
function readFillLine(H, svg) {
  const g = H.part(svg, 'line'), tx = ticks(g);
  const at = (x) => tx.findIndex((t) => Math.abs(t - x) < 1);
  const labels = {}, letters = [];
  for (const m of g.matchAll(/<text x="([\d.]+)" y="([\d.]+)"[^>]*>(.*?)<\/text>/g)) {
    const i = at(+m[1]), t = plain(m[3]), lt = /data-letter="1"/.test(m[0]);
    H.ok(i >= 0, 'fractions_line_fill: every label sits on a tick mark');
    if (lt) { letters.push([t, i]); continue; }
    (labels[i] = labels[i] || []).push({ y: +m[2], t, whole: /data-whole="1"/.test(m[0]) });
  }
  return { n: tx.length - 1, labels, letters: letters.sort((a, b) => a[1] - b[1]) };
}
const solve = {
  fractions_equal_shape(p, H) {
    const items = p.choices.items, pick1 = (want) => { const i = items.indexOf(want); H.ok(i >= 0, 'fractions_equal_shape: the answer is a choice'); return i; };
    const yes = items[0], no = items[1];
    if (/^Are the groups equal\?/.test(p.prompt)) {
      const a = (H.part(p.picture, 'plate0').match(/data-date="1"/g) || []).length, b = (H.part(p.picture, 'plate1').match(/data-date="1"/g) || []).length;
      const m = /share (\d+) dates\./.exec(p.story);
      H.ok(!!m && +m[1] === a + b, 'fractions_equal_shape: the story has all the dates');
      const i = a === b ? 0 : 1, t = a + b;
      return { answer: [items[i]], right: i, score: [t <= 6 ? 0 : t <= 10 ? 1 : 2] };
    }
    const s = readShape(H, p.picture);
    if (/^How much is shaded\?/.test(p.prompt)) {
      H.ok(s.eq, 'fractions_equal_shape: how much: the parts are equal');
      const hits = items.map((x, i) => [x, i]).filter(([x]) => HOW_VAL[x] && HOW_VAL[x][0] * s.n === s.k * HOW_VAL[x][1]);
      H.ok(hits.length === 1 && items.every((x) => HOW_VAL[x]), 'fractions_equal_shape: exactly one choice is the shaded amount');
      return { answer: ['ABCD'[hits[0][1]]], right: hits[0][1], score: [s.n === 4 ? 1 : 0, s.pie] };
    }
    const q = /^(?:Is|Does this show) (one half|one third|one fourth \(quarter\)|three fourths \(quarters\))(?: shaded)?\?/.exec(p.prompt);
    if (q) {
      const f = HOW_VAL[q[1]], ok = s.eq && s.k * f[1] === f[0] * s.n, i = pick1(ok ? 'Yes' : 'No');
      return { answer: [items[i]], right: i, score: [f[1] === 2 ? 0 : f[0] === 1 ? 1 : 2, s.pie] };
    }
    H.ok(/^Are the parts equal\?/.test(p.prompt), 'fractions_equal_shape: a known question');
    const i = s.eq ? 0 : 1;
    H.ok(yes === 'Yes' || yes === 'equal', 'fractions_equal_shape: the choices');
    return { answer: [items[i]], right: i, score: [s.n >= 5 ? 4 : s.grid ? 3 : s.pie ? 2 : s.n >= 3 ? 1 : 0] };
  },
  fractions_line_fill(p, H) {
    const L = readFillLine(H, p.picture), miss = L.letters.map((x) => x[1]);
    H.ok(L.letters.map((x) => x[0]).join(', ') + ' = []' === p.frame && p.prompt === 'Complete the number line. Write ' + (miss.length === 1 ? 'A.' : miss.length === 2 ? 'A and B.' : 'A, B and C.'), 'fractions_line_fill: the letters left to right');
    const idx = Object.keys(L.labels).map(Number).sort((a, b) => a - b);
    const frac = idx.some((i) => L.labels[i].length === 2);
    if (frac) {
      // each label: a whole number, or a stacked fraction (numerator above the denominator)
      let d = null; const k = {};
      idx.forEach((i) => { const ls = L.labels[i].sort((a, b) => a.y - b.y); if (ls.length === 2) { d = +ls[1].t; k[i] = +ls[0].t; } });
      idx.forEach((i) => { const ls = L.labels[i]; if (ls.length === 1) { H.ok(ls[0].whole, 'fractions_line_fill: a whole number label'); k[i] = +ls[0].t * d; } });
      const c = k[idx[1]] - k[idx[0]], per = c / (idx[1] - idx[0]);
      H.ok(idx.every((i) => k[i] === k[idx[0]] + per * (i - idx[0])) && per === 1, 'fractions_line_fill: the labels count on in ones of 1/d');
      const ans = []; miss.forEach((i) => ans.push(String(k[idx[0]] + per * (i - idx[0])), String(d)));
      return { answer: ans, score: [L.n / d, d >= 6 ? 1 : 0, miss.length] };
    }
    const val = {}; let dp = 0;
    idx.forEach((i) => { const x = dparse(L.labels[i][0].t); val[i] = x; dp = Math.max(dp, x[1]); });
    const u = (i) => val[i][0] * 10 ** (dp - val[i][1]), step = (u(idx[1]) - u(idx[0])) / (idx[1] - idx[0]);
    H.ok(idx.every((i) => u(i) === u(idx[0]) + step * (i - idx[0])), 'fractions_line_fill: the labels go up by one step');
    const start = u(idx[0]) - step * idx[0], D = 10 ** dp;
    return { answer: miss.map((i) => dtrim(dfmt(start + step * i, dp))), score: [dp, start === 0 ? 0 : start % D === 0 ? 1 : 2, miss.length] };
  },
  fractions_parts(p, H) {
    const b = readBar(H, p.picture, 'bar0'), c = readPie(H, p.picture, 'pie0'), g = readGrid(H, p.picture, 'grid0');
    const d = (b || c || g).d, shape = b ? 0 : c ? 1 : 2;
    H.ok(p.prompt === 'How many equal parts?', 'fractions_parts: prompt');
    return { answer: [String(d)], score: [d <= 4 ? 0 : d <= 9 ? 1 : 2, shape] };
  },
  fractions_shaded(p, H) {
    const b = readBar(H, p.picture, 'bar0'), c = readPie(H, p.picture, 'pie0'), x = b || c;
    H.ok(x.blue >= 1 && x.blue < x.d, 'fractions_shaded: some parts shaded');
    return { answer: [String(x.blue), String(x.d)], score: [x.blue > 1 ? 1 : 0, dBand(x.d), c ? 1 : 0] };
  },
  fractions_of_amount(p, H) {
    const m = /^Find (half of|a quarter of|(\d+)\/(\d+) of) (\d+)\.$/.exec(p.prompt);
    const k = m[2] ? +m[2] : 1, d = m[2] ? +m[3] : m[1] === 'half of' ? 2 : 4, tot = +m[4];
    H.ok(tot % d === 0, 'fractions_of_amount: shares equally');
    if (p.picture) {
      const b = readBar(H, p.picture, 'bar0');
      H.ok(b.d === d && b.blue === k, 'fractions_of_amount: bar shows the fraction');
      H.ok(texts(H.part(p.picture, 'whole')).some((t) => t.t === String(tot)), 'fractions_of_amount: bar shows the whole');
    }
    if (p.story) H.ok(p.story.indexOf(String(tot)) >= 0, 'fractions_of_amount: story has the same number');
    return { answer: [String(tot / d * k)], score: [k > 1 ? 1 : 0, totBand(tot), p.picture ? 0 : 1] };
  },
  fractions_whole(p, H) {
    const m = /^(\d+)\/(\d+) of \[\] = (\d+)$/.exec(p.frame), k = +m[1], d = +m[2], part = +m[3];
    H.ok(part % k === 0, 'fractions_whole: the part shares into ' + 'its parts');
    const whole = part / k * d;
    if (p.picture) {
      const b = readBar(H, p.picture, 'bar0');
      H.ok(b.d === d && b.blue === k, 'fractions_whole: bar shows the fraction');
      H.ok(texts(H.part(p.picture, 'part')).some((t) => t.t === String(part)), 'fractions_whole: bar shows the part');
    }
    return { answer: [String(whole)], score: [k > 1 ? 1 : 0, totBand(whole), p.picture ? 0 : 1] };
  },
  fractions_numline(p, H) {
    const tk = ticks(p.picture), wl = texts(H.part(p.picture, 'line')).map((t) => +t.t), ax = arrowX(H, p.picture);
    const W = Math.max(...wl), d = (tk.length - 1) / W, at = tk.findIndex((x) => Math.abs(x - ax) < 0.02);
    H.ok(at > 0 && at % d !== 0, 'fractions_numline: the arrow points at a tick mark between wholes');
    const gaps = tk.slice(1).map((x, i) => x - tk[i]); H.ok(gaps.every((g) => Math.abs(g - gaps[0]) < 0.03), 'fractions_numline: equal intervals');
    const ans = at > d ? fracAnswer(at, d, true) : [String(at), String(d)];
    H.ok((at > d) === /mixed number/.test(p.prompt), 'fractions_numline: asks for a mixed number when past 1');
    return { answer: ans, score: [W > 1 ? 1 : 0, d <= 4 ? 0 : d <= 6 ? 1 : d <= 8 ? 2 : 3] };
  },
  fractions_equiv(p, H) {
    let m, ans, a, b, A, B, missDen = 0, down = 0;
    if ((m = /^(\d+)\/(\d+) = (\d+)\/\[\]$/.exec(p.frame))) { a = +m[1]; b = +m[2]; A = +m[3]; B = b * A / a; ans = B; missDen = 1; }
    else {
      m = /^(\d+)\/(\d+) = \[\]\/(\d+)$/.exec(p.frame);
      if (+m[2] < +m[3]) { a = +m[1]; b = +m[2]; B = +m[3]; A = a * B / b; ans = A; }
      else { A = +m[1]; B = +m[2]; b = +m[3]; a = A * b / B; ans = a; down = 1; }
    }
    H.ok(Number.isInteger(ans), 'fractions_equiv: whole-number answer');
    const s = lowest(A, B), f = B / b;
    if (p.picture) {
      const t = readBar(H, p.picture, 'bar0'), u = readBar(H, p.picture, 'bar1');
      H.ok(t.d === b && t.blue === a && u.d === B && u.blue === 0 && Math.abs(t.x1 - u.x1) < 0.05, 'fractions_equiv: bars match the fractions');
    }
    return { answer: [String(ans)], score: [s[0] > 1 ? 1 : 0, p.picture ? 0 : 1, down, f > 2 ? 1 : 0, missDen] };
  },
  fractions_simplify(p) {
    const m = /^Simplify (\d+)\/(\d+)\.$/.exec(p.prompt), A = +m[1], B = +m[2], g = gcd(A, B), [a, b] = lowest(A, B);
    return { answer: [String(a), String(b)], score: [g === 2 ? 0 : g <= 5 ? 1 : 2, b <= 6 ? 0 : 1] };
  },
  fractions_compare(p, H) {
    const m = new RegExp('^' + FR + ' \\[\\] ' + FR + '$').exec(p.frame), x = parseQ(m[1]), y = parseQ(m[2]);
    const l = x[0] * y[1], r = y[0] * x[1], sym = l > r ? '>' : l < r ? '<' : '=';
    let rank = x[1] === y[1] ? 0 : x[0] === y[0] ? 1 : (x[1] % y[1] === 0 || y[1] % x[1] === 0) ? 2 : 3;
    if (x[0] > x[1] || y[0] > y[1]) rank = 4;
    if (p.picture) {
      const b0 = readBar(H, p.picture, 'bar0'), b1 = readBar(H, p.picture, 'bar1');
      H.ok(b0.d === x[1] && b0.blue === x[0] && b1.d === y[1] && b1.blue === y[0], 'fractions_compare: bars match the fractions');
    }
    return { answer: [sym], score: [rank, p.picture ? 0 : 1] };
  },
  fractions_numline_two(p, H) {
    // each line: its ticks (equal intervals from 0 to 1) and the dot on one of them; both dots at the same place
    const line = (name) => {
      const g = H.part(p.picture, name), tk = ticks(g), dot = +/<circle data-dot="1" cx="([\d.]+)"/.exec(g)[1];
      const gaps = tk.slice(1).map((x, i) => x - tk[i]); H.ok(gaps.every((x) => Math.abs(x - gaps[0]) < 0.03), 'fractions_numline_two: equal intervals');
      const at = tk.findIndex((x) => Math.abs(x - dot) < 0.03), lab = texts(g).map((t) => t.t);
      H.ok(at > 0 && at < tk.length - 1, 'fractions_numline_two: the dot sits on a tick mark between 0 and 1');
      H.ok(lab.includes('0') && lab.includes('1'), 'fractions_numline_two: the line is labeled 0 and 1');
      return { d: tk.length - 1, at, x: dot };
    };
    const a = line('lineA'), b = line('lineB');
    H.ok(Math.abs(a.x - b.x) < 0.05, 'fractions_numline_two: the same point on both lines');
    H.ok(a.at * b.d === b.at * a.d && a.d !== b.d, 'fractions_numline_two: two different equal fractions');
    H.ok(p.prompt === 'Write the point two ways.', 'fractions_numline_two: the lesson wording');
    const lo = Math.min(a.d, b.d), f = Math.max(a.d, b.d) / lo;
    return { answer: [String(a.at), String(a.d), String(b.at), String(b.d)], score: [f, lo] };
  },
  fractions_order(p) {
    const fr = p.frame.split(/,\s+/).map((s) => parseQ(s)), up = /smallest to greatest|ascending order/.test(p.prompt);
    const s = fr.slice().sort((a, b) => (up ? 1 : -1) * (a[0] * b[1] - b[0] * a[1]));
    const rank = fr.every((f) => f[1] === fr[0][1]) ? 0 : fr.every((f) => f[0] === fr[0][0]) ? 1 : 2;
    return { answer: s.flatMap((f) => [String(f[0]), String(f[1])]), score: [rank, fr.length] };
  },
  fractions_improper_to_mixed(p, H) {
    const m = /^Write (\d+)\/(\d+) as a mixed number\.$/.exec(p.prompt), N = +m[1], d = +m[2];
    if (p.picture) { const ps = readPies(H, p.picture); H.ok(ps.every((x) => x.d === d) && ps.reduce((s, x) => s + x.blue, 0) === N, 'fractions_improper_to_mixed: circles show the fraction'); }
    const w = Math.floor(N / d);
    return { answer: [String(w), String(N % d), String(d)], score: [p.picture ? 0 : 1, w === 1 ? 0 : w <= 3 ? 1 : 2, d <= 4 ? 0 : 1] };
  },
  fractions_mixed_to_improper(p, H) {
    const m = /^Write (\d+) (\d+)\/(\d+) as an improper fraction\.$/.exec(p.prompt), w = +m[1], n = +m[2], d = +m[3];
    if (p.picture) { const ps = readPies(H, p.picture); H.ok(ps.every((x) => x.d === d) && ps.reduce((s, x) => s + x.blue, 0) === w * d + n, 'fractions_mixed_to_improper: circles show the number'); }
    return { answer: [String(w * d + n), String(d)], score: [p.picture ? 0 : 1, w === 1 ? 0 : w <= 3 ? 1 : 2, d <= 4 ? 0 : 1] };
  },
  fractions_addsub(p, H) {
    const m = new RegExp('^' + FR + ' ([+−]) ' + FR + ' = \\[\\]$').exec(p.frame), x = parseQ(m[1]), op = m[2], y = parseQ(m[3]);
    const n = op === '+' ? x[0] * y[1] + y[0] * x[1] : x[0] * y[1] - y[0] * x[1], d = x[1] * y[1];
    H.ok(n > 0, 'fractions_addsub: positive answer');
    // tenths and hundredths (3/10 + 7/100): related denominators, with a 2-digit numerator to think in hundredths
    const mix = x[2] || y[2], rel = x[1] === y[1] ? 0 : x[1] * y[1] === 1000 ? 1.5 : (x[1] % y[1] === 0 || y[1] % x[1] === 0) ? 1 : 2;
    let big;
    if (!mix) big = op === '+' ? (n > d ? 1 : 0) : (x[0] > x[1] ? 1 : 0);
    else { const fx = (x[0] % x[1]) / x[1], fy = (y[0] % y[1]) / y[1]; big = op === '+' ? (fx + fy >= 1 ? 1 : 0) : (fx < fy ? 1 : 0); }
    const ans = fracAnswer(n, d, mix || n > d);
    H.ok((ans.length === 3) === /mixed number/.test(p.prompt), 'fractions_addsub: says when to write a mixed number');
    if (p.picture) {
      const b = readBar(H, p.picture, 'bar0');
      H.ok(b.d === x[1] && b.blue === x[0] && (op === '+' ? b.orange === y[0] : b.crosses === y[0]), 'fractions_addsub: bar shows both fractions');
    }
    return { answer: ans, score: [mix ? 1 : 0, rel, big, p.picture ? 0 : 1] };
  },
  fractions_times_whole(p, H) {
    const m = new RegExp('^(?:' + FR + ' × (\\d+)|(\\d+) × ' + FR + ') = \\[\\]$').exec(p.frame);
    const q = parseQ(m[1] || m[4]), k = +(m[2] || m[3]), n = q[0] * k, d = q[1];
    const ans = fracAnswer(n, d, n > d);
    H.ok((ans.length === 3) === /mixed number/.test(p.prompt), 'fractions_times_whole: says when to write a mixed number');
    if (p.picture) { const bs = readBars(H, p.picture); H.ok(bs.length === k && bs.every((b) => b.d === d && b.blue === q[0]), 'fractions_times_whole: one bar for each group'); }
    return { answer: ans, score: [q[2] ? 1 : 0, (q[0] % q[1]) > 1 ? 1 : 0, n > d ? 1 : 0, p.picture ? 0 : 1] };
  },
  fractions_times_fraction(p, H) {
    const m = /^(\d+)\/(\d+) × (\d+)\/(\d+) = \[\]$/.exec(p.frame), a = +m[1], b = +m[2], c = +m[3], d = +m[4];
    const simp = gcd(a * c, b * d) > 1 ? 1 : 0;
    H.ok(!!simp === /simplest form/.test(p.prompt), 'fractions_times_fraction: says simplest form when needed');
    if (p.picture) { const g = readGrid(H, p.picture, 'grid0'); H.ok(g.d === b * d && g.green === a * c && g.blue + g.green === a * d && g.orange + g.green === c * b, 'fractions_times_fraction: area model matches'); }
    return { answer: lowest(a * c, b * d).map(String), score: [a > 1 || c > 1 ? 1 : 0, simp, p.picture ? 0 : 1] };
  },
  fractions_div_whole(p, H) {
    const m = /^(\d+)\/(\d+) ÷ (\d+) = \[\]$/.exec(p.frame), a = +m[1], b = +m[2], k = +m[3];
    if (p.picture) { const x = readBar(H, p.picture, 'bar0'); H.ok(x.d === b && x.blue === a, 'fractions_div_whole: bar shows the fraction'); }
    return { answer: lowest(a, b * k).map(String), score: [a % k ? 1 : 0, p.picture ? 0 : 1, a > 1 ? 1 : 0] };
  },
  fractions_div_unit(p, H) {
    const chk = /^(\d+) ÷ 1\/(\d+) = \[\]\n\[\] × 1\/(\d+) = (\d+)$/.exec(p.frame);   // the "Then check." form (round 9)
    if (chk) H.ok(chk[2] === chk[3] && chk[1] === chk[4] && /Then check\.$/.test(p.prompt), 'fractions_div_unit: the check row undoes the division');
    const m = chk || /^(\d+) ÷ 1\/(\d+) = \[\]$/.exec(p.frame), w = +m[1], d = +m[2];
    if (p.picture) { const bs = readBars(H, p.picture); H.ok(bs.length === w && bs.every((b) => b.d === d), 'fractions_div_unit: one bar for each whole'); }
    const a = w * d;
    return { answer: chk ? [String(a), String(a)] : [String(a)], score: [p.picture ? 0 : 1, a <= 12 ? 0 : a <= 40 ? 1 : 2] };
  },
  fractions_dec_shaded(p, H) {
    const grids = readGrids(H, p.picture), barsL = readBars(H, p.picture), hund = grids.length > 0, list = hund ? grids : barsL;
    const per = hund ? 100 : 10;
    H.ok(list.every((x) => x.d === per), 'fractions_dec_shaded: each whole has ' + per + ' parts');
    list.slice(0, -1).forEach((x) => H.ok(x.blue === per, 'fractions_dec_shaded: full wholes come first'));
    const k = list.reduce((s, x) => s + x.blue, 0);
    let ans;
    if (/as a decimal/.test(p.prompt)) ans = [dfmt(k, hund ? 2 : 1)];
    else { ans = k > per ? [String(Math.floor(k / per)), String(k % per), String(per)] : [String(k), String(per)]; H.ok(gcd(k % per, per) === 1, 'fractions_dec_shaded: the fraction is in simplest form'); }
    return { answer: ans, score: [hund ? 1 : 0, k > per ? 1 : 0] };
  },
  fractions_dec_convert(p, H) {
    let m = /^Write (\d+)\/(\d+) as a decimal\.$/.exec(p.prompt);
    if (m) {
      const n = +m[1], d = +m[2];
      let dp = 0; while ((n * 10 ** dp) % d) dp++;
      const u = n * 10 ** dp / d, dec = dtrim(dfmt(u, dp));
      const rank = d === 10 ? 0 : d === 100 ? (n >= 10 ? 1 : 2) : d === 8 ? 5 : d === 1000 ? 4 : 3;
      return { answer: [dec], score: [rank] };
    }
    m = /^Write (\d+) (tenths?|hundredths?|thousandths?) as a decimal\.$/.exec(p.prompt);
    if (m) {
      const n = +m[1], dp = { tenth: 1, hundredth: 2, thousandth: 3 }[m[2].replace(/s$/, '')];
      H.ok(n === 1 ? !/s$/.test(m[2]) : /s$/.test(m[2]), 'fractions_dec_convert: singular for 1');
      return { answer: [dtrim(dfmt(n, dp))], score: [dp === 1 ? 0 : dp === 3 ? 4 : n >= 10 ? 1 : 2] };
    }
    m = /^Write ([\d.]+) as a fraction\.$/.exec(p.prompt);
    const [u, dp] = dparse(m[1]), [a, b] = lowest(u, 10 ** dp);
    return { answer: [String(a), String(b)], score: [dp, dp === 2 && u < 10 ? 1 : 0] };
  },
  fractions_dec_numline(p, H) {
    let mk;
    // round 10 (r6): draw arrows / mark and label points; the key picture has a red arrow (and a letter) at each number
    if ((mk = /^(?:Draw (?:an arrow|arrows) (?:to show |to )(.+)\.|Mark and label each point: (.+)|Mark and label each point on the number line: (.+))$/.exec(p.prompt))) {
      const key = p.meta.keyPicture, tk = ticks(p.picture), lab = texts(H.part(p.picture, 'line')).map((t) => t.t);
      const xs = [...H.part(p.picture, 'line').matchAll(/<text x="([\d.]+)"/g)].map((m) => +m[1]);
      const v0 = dparse(lab[0]), v1 = dparse(lab[lab.length - 1]), u0 = same(v0[0], v0, 3), u1 = same(v1[0], v1, 3);
      const i0 = tk.findIndex((x) => Math.abs(x - xs[0]) < 0.02), i1 = tk.findIndex((x) => Math.abs(x - xs[xs.length - 1]) < 0.02), step = (u1 - u0) / (i1 - i0);
      H.ok(tk.length === 11 && Number.isInteger(step) && !/data-part="key/.test(p.picture), 'fractions_dec_numline: mark: an empty line of 10 jumps');
      let want, names = null;
      if (mk[1]) want = mk[1].split(/, | and /);
      else if (mk[2]) { const it = [...mk[2].matchAll(/([A-D]) is ([\d.]+)\./g)]; names = it.map((m) => m[1]); want = it.map((m) => m[2]); H.ok(it.map((m) => m[0]).join(' ') === mk[2], 'fractions_dec_numline: mark: label wording'); }
      else { const it = [...mk[3].matchAll(/([A-D]) ([\d.]+)/g)]; names = it.map((m) => m[1]); want = it.map((m) => m[2]); H.ok(it.map((m) => m[0]).join(', ') === mk[3], 'fractions_dec_numline: mark: label2 wording'); }
      H.ok(want.length === (/^Draw an arrow /.test(p.prompt) ? 1 : want.length) && new Set(want).size === want.length, 'fractions_dec_numline: mark: different numbers');
      want.forEach((w, j) => {
        const g = H.part(key, 'key' + j), x = +/<line x1="([\d.]+)"/.exec(g)[1], at = tk.findIndex((t) => Math.abs(t - x) < 0.02);
        H.ok(at > 0 && at < 10 && dtrim(dfmt(u0 + step * (at - i0), 3)) === w, 'fractions_dec_numline: mark: the key arrow sits on ' + w);
        if (names) H.ok(texts(g).map((t) => t.t).join('') === names[j], 'fractions_dec_numline: mark: the key letter');
      });
      H.ok(!H.part(key, 'key' + want.length), 'fractions_dec_numline: mark: one key arrow for each number');
      const and = (a) => (a.length === 1 ? a[0] : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]);
      const keyText = names ? and(want.map((w, j) => names[j] + ' at ' + w)) : (want.length === 1 ? 'An arrow at ' : 'Arrows at ') + and(want);
      return { answer: [], key: keyText, score: [step === 100 ? 0 : step === 10 ? 1 : 2, u0 ? 1 : 0, -lab.length] };
    }
    const tk = ticks(p.picture), lab = texts(H.part(p.picture, 'line')).map((t) => t.t), ax = arrowX(H, p.picture);
    const xs = [...H.part(p.picture, 'line').matchAll(/<text x="([\d.]+)"/g)].map((m) => +m[1]);
    const dp = Math.max(...lab.map((s) => dparse(s)[1]), 1);
    const v0 = dparse(lab[0]), v1 = dparse(lab[lab.length - 1]), u0 = same(v0[0], v0, 3), u1 = same(v1[0], v1, 3);
    const i0 = tk.findIndex((x) => Math.abs(x - xs[0]) < 0.02), i1 = tk.findIndex((x) => Math.abs(x - xs[xs.length - 1]) < 0.02), at = tk.findIndex((x) => Math.abs(x - ax) < 0.02);
    H.ok(at > 0, 'fractions_dec_numline: the arrow points at a tick mark');
    const step = (u1 - u0) / (i1 - i0); H.ok(Number.isInteger(step), 'fractions_dec_numline: whole steps');
    const val = dtrim(dfmt(u0 + step * (at - i0), 3));
    // the middle label (if any) agrees with the scale
    if (lab.length === 3) { const vm = dparse(lab[1]), im = tk.findIndex((x) => Math.abs(x - xs[1]) < 0.02); H.ok(same(vm[0], vm, 3) === u0 + step * (im - i0), 'fractions_dec_numline: labels agree'); }
    return { answer: [val], score: [step === 100 ? 0 : step === 10 ? 1 : 2, u0 ? 1 : 0, -lab.length] };
  },
  fractions_dec_compare(p) {
    const m = /^([\d.]+) \[\] ([\d.]+)$/.exec(p.frame), x = dparse(m[1]), y = dparse(m[2]), dp = Math.max(x[1], y[1]);
    const a = same(x[0], x, dp), b = same(y[0], y, dp), sym = a > b ? '>' : a < b ? '<' : '=';
    const sa = dfmt(a, dp), sb = dfmt(b, dp);
    let pos = 4;
    const [wa, fa] = sa.split('.'), [wb, fb] = sb.split('.');
    if (wa !== wb) pos = 0; else for (let i = 0; i < dp; i++) if (fa[i] !== fb[i]) { pos = i + 1; break; }
    return { answer: [sym], score: [x[1] !== y[1] ? 1 : 0, pos] };
  },
  fractions_dec_order(p) {
    const nums = p.frame.split(/,\s+/), up = /smallest to greatest/.test(p.prompt);
    const val = (s) => { const d = dparse(s); return same(d[0], d, 3); };
    const s = nums.slice().sort((a, b) => (up ? 1 : -1) * (val(a) - val(b)));
    const dps = nums.map((x) => dparse(x)[1]);
    return { answer: s, score: [Math.max(...dps), new Set(dps).size > 1 ? 1 : 0, nums.length] };
  },
  fractions_dec_round(p) {
    const q = /^How many decimal places does (\d+)\.(\d+) have\?$/.exec(p.prompt);
    if (q) return { answer: [String(q[2].length)], score: [q[2].length, 0, 0, 0] };
    const m = /^Round ([\d.]+) to (the nearest whole number|1 decimal place|the nearest tenth|2 decimal places|the nearest hundredth)\.$/.exec(p.prompt);
    const [u, from] = dparse(m[1]), to = /whole/.test(m[2]) ? 0 : /1 dec|tenth/.test(m[2]) ? 1 : 2, sh = 10 ** (from - to);
    const rem = u % sh, down = (u - rem) / sh, up = rem * 2 >= sh, res = up ? down + 1 : down;
    const next = Math.floor(rem / (sh / 10)), kept = down % 10;
    const kind = up && kept === 9 ? 2 : next === 5 ? 1 : 0;
    return { answer: [dfmt(res, to)], score: [from, to, Math.floor(u / 10 ** from) >= 20 ? 1 : 0, kind] };
  },
  fractions_dec_addsub(p) {
    const m = /^([\d.]+) ([+−]) ([\d.]+) = \[\]$/.exec(p.frame), sub = m[2] === '−';
    const [u, dp] = addDec(m[1], m[3], sub);
    // exchange: any column carries (add) or borrows (subtract)
    const a = dparse(m[1]), b = dparse(m[3]);
    let A = String(same(a[0], a, dp)), B = String(same(b[0], b, dp)); const L = Math.max(A.length, B.length); A = A.padStart(L, '0'); B = B.padStart(L, '0');
    let ex = 0; for (let i = L - 1; i >= 0; i--) if (sub ? +A[i] < +B[i] : +A[i] + +B[i] >= 10) ex = 1;
    // size first: a tens-and-ones whole part (23.42 − 1.06) or thousandths are a bigger problem than ones with hundredths
    const size = (Math.max(Math.floor(a[0] / 10 ** a[1]), Math.floor(b[0] / 10 ** b[1])) >= 10 ? 1 : 0) + (dp === 3 ? 1 : 0);
    return { answer: [dfmt(u, dp)], score: [size, dp, a[1] !== b[1] ? 1 : 0, ex] };
  },
  fractions_dec_complement(p) {
    const m = /^([\d.]+) \+ \[\] = (\d+)$/.exec(p.frame), x = dparse(m[1]), T = +m[2];
    return { answer: [dfmt(T * 10 ** x[1] - x[0], x[1])], score: [x[1], T > 1 ? 1 : 0] };
  },
  fractions_dec_muldiv(p) {
    const m = /^([\d.]+) ([×÷]) ([\d.]+) = \[\]$/.exec(p.frame), a = dparse(m[1]), b = dparse(m[3]);
    if (m[2] === '×') {
      const u = a[0] * b[0], dp = a[1] + b[1];
      const sig = String(a[0]).length, ex = b[1] === 0 && a[0] < 10 && a[0] * b[0] >= 10 ? 1 : 0;
      return { answer: [dtrim(dfmt(u, dp))], score: [b[1] ? 1 : 0, dp, sig, ex] };
    }
    const k = b[0]; let dp = a[1], u = a[0];
    while (u % k) { u *= 10; dp++; }
    const digitwise = String(a[0]).split('').every((c) => +c % k === 0);
    return { answer: [dtrim(dfmt(u / k, dp))], score: [digitwise ? 0 : 1, a[1]] };
  },
  fractions_dec_shift(p, H) {
    const m = /^Find ([\d.]+) ([×÷]) (10|100|1,000|10¹|10²|10³)\.$/.exec(p.prompt);
    const pw = { '10': 1, '100': 2, '1,000': 3, '10¹': 1, '10²': 2, '10³': 3 }[m[3]], [u, dp] = dparse(m[1]);
    const res = m[2] === '×' ? (pw >= dp ? [u * 10 ** (pw - dp), 0] : [u, dp - pw]) : [u, dp + pw];
    const hops = H.countFill(p.picture, /<path d="M[^"]*Q[^"]*" fill="none" stroke="#C45500"/g);
    H.ok(hops === pw, 'fractions_dec_shift: one hop per power of 10');
    return { answer: [commaFmt(dtrim(dfmt(res[0], res[1])))], score: [dp, String(u).length] };
  },
  fractions_dec_pv(p, H) {
    const order = ['T', 'O', 't', 'h', 'th'], cols = order.filter((k) => H.part(p.picture, 'col' + k));
    let mk;
    // round 10 (r6): draw counters (the key shows them) or write the digits in the chart; the chart starts empty
    if ((mk = /^(?:Draw counters to show ([\d.]+)\.|Write ([\d.]+) in the chart\.( One digit in each column\.)?)$/.exec(p.prompt))) {
      const n = mk[1] || mk[2], [w, f] = n.split('.'), digs = w.split('').concat(f.split(''));
      const want = (w.length === 2 ? ['T', 'O'] : ['O']).concat(['t', 'h', 'th'].slice(0, f.length));
      H.ok(JSON.stringify(cols) === JSON.stringify(want) && cols.every((k) => !/<circle/.test(H.part(p.picture, 'col' + k))), 'fractions_dec_pv: an empty chart with a column for each digit of ' + n);
      const NAME = { T: ['ten', 'tens'], O: ['one', 'ones'], t: ['tenth', 'tenths'], h: ['hundredth', 'hundredths'], th: ['thousandth', 'thousandths'] };
      const score = [cols.length, /0/.test(f) ? 1 : 0];
      if (mk[1]) {
        const key = p.meta.keyPicture, got = cols.map((k) => (H.part(key, 'col' + k).match(/<circle/g) || []).length);
        H.ok(got.join('') === digs.join(''), 'fractions_dec_pv: the key has the counters for each digit');
        const said = cols.map((k, i) => digs[i] + ' ' + NAME[k][+digs[i] === 1 ? 0 : 1]);
        return { answer: [], key: said.length === 1 ? said[0] : said.slice(0, -1).join(', ') + ' and ' + said[said.length - 1], score };
      }
      const cap = { T: 'Tens', O: 'Ones', t: 'Tenths', h: 'Hundredths', th: 'Thousandths' };
      H.ok(p.frame === cols.map((k) => cap[k] + ' []').join('   '), 'fractions_dec_pv: write: one box for each column');
      return { answer: digs, score };
    }
    const dig = {}; cols.forEach((k) => { dig[k] = (H.part(p.picture, 'col' + k).match(/<circle/g) || []).length; });
    const w = cols.filter((k) => k === 'T' || k === 'O').map((k) => dig[k]).join(''), f = cols.filter((k) => k !== 'T' && k !== 'O').map((k) => dig[k]).join('');
    H.ok(cols.includes('O'), 'fractions_dec_pv: the chart has a ones column');
    return { answer: [String(Number(w)) + '.' + f], score: [cols.length, /0/.test(f) ? 1 : 0] };
  },
  fractions_dec_partition(p) {
    const s = /^(?:Partition|Break apart) ([\d.]+)\.$/.exec(p.prompt)[1], [w, f] = s.split('.'), parts = [];
    for (let i = 0; i < w.length; i++) if (w[i] !== '0') parts.push(String(+w[i] * 10 ** (w.length - 1 - i)));
    for (let i = 0; i < f.length; i++) if (f[i] !== '0') parts.push(dfmt(+f[i], i + 1));
    return { answer: parts, score: [f.length, /0/.test(w + f) ? 1 : 0, w.length] };
  },
  fractions_dec_digit(p, H) {
    const placeOf = (num, i) => { const w = num.split('.')[0]; return i < w.length ? w.length - 1 - i : -(i - w.length + 1); };
    const valueOf = (d, pl) => (pl >= 0 ? (d * 10 ** pl).toLocaleString('en-US') : dfmt(d, -pl));
    let m = /^What is the value of the (\d) in ([\d,.]+)\?$/.exec(p.prompt), num, ans, score;
    if (m) {
      num = m[2].replace(/,/g, ''); const d = +m[1], digs = num.replace('.', '');
      H.ok(digs.split(String(d)).length === 2 && p.frame === 'The ' + d + ' is worth []', 'fractions_dec_digit: the digit is there once');
      const pl = placeOf(num, digs.indexOf(String(d)));
      H.ok(pl !== 0, 'fractions_dec_digit: not the ones digit (its value is the digit)');
      ans = valueOf(d, pl); score = [dparse(num)[1], p.picture ? 0 : 1];
    } else {
      m = /^Compare the two (\d)s in ([\d,.]+)\.$/.exec(p.prompt); num = m[2].replace(/,/g, '');
      const d = +m[1], digs = num.replace('.', ''), idx = [...digs].map((c, i) => (+c === d ? i : -1)).filter((i) => i >= 0);
      H.ok(idx.length === 2, 'fractions_dec_digit: the digit is there twice');
      const p1 = placeOf(num, idx[0]), p2 = placeOf(num, idx[1]), f = /^([\d,.]+) = \[\] × ([\d,.]+)$/.exec(p.frame);
      H.ok(f[1] === valueOf(d, p1) && f[2] === valueOf(d, p2), 'fractions_dec_digit: the frame uses the two values');
      ans = (10 ** (p1 - p2)).toLocaleString('en-US'); score = [p1 - p2, p.picture ? 0 : 1];
    }
    if (p.picture) {
      const read = ['H', 'T', 'O', 't', 'h', 'th'].filter((k) => H.part(p.picture, 'col' + k)).map((k) => texts(H.part(p.picture, 'col' + k)).filter((t) => t.t !== k).map((t) => t.t).join(''));
      H.ok(read.join('') === num.replace('.', ''), 'fractions_dec_digit: the chart shows the number');
    }
    return { answer: [ans], score };
  },
  fractions_dec_units(p, H) {
    const UV = { one: 1000, tenth: 100, tenths: 100, hundredth: 10, hundredths: 10, thousandths: 1 };
    let m = /^(1|10|100) (one|tenths?|hundredths) = \[\] (one|tenths?|hundredths)$/.exec(p.frame);
    if (m) {
      const left = +m[1] * UV[m[2]], ans = left / UV[m[3]];
      const b = readBar(H, p.picture, 'bar0'), g = readGrid(H, p.picture, 'grid0');
      H.ok(b ? b.d === 10 && b.blue * 100 === left : g.d === 100 && g.blue * 10 === left, 'fractions_dec_units: the picture shows the amount');
      return { answer: [String(ans)], score: [0] };
    }
    let U, dp, unit;
    m = /^(\d+) tenths? = \[\] hundredths$/.exec(p.frame);
    if (m) { U = +m[1]; dp = 1; unit = 'hundredths'; }
    else { m = /^([\d.]+) = \[\] (tenths|hundredths|thousandths)$/.exec(p.frame); [U, dp] = dparse(m[1]); unit = m[2]; }
    const ut = { tenths: 1, hundredths: 2, thousandths: 3 }[unit], n = U * 10 ** (ut - dp);
    H.ok(ut >= dp, 'fractions_dec_units: a whole number of ' + unit);
    if (p.picture) {
      const b = readBar(H, p.picture, 'bar0'), g = readGrid(H, p.picture, 'grid0');
      H.ok(b ? b.d === 10 && b.blue === n && ut === 1 : g.d === 100 && g.blue === n && ut === 2, 'fractions_dec_units: the picture shows the number');
    }
    return { answer: [n.toLocaleString('en-US')], score: [ut, p.picture ? 0 : 1, U >= 10 ** dp ? 1 : 0, dp] };
  },
  fractions_dec_missing(p) {
    const big = (s) => { const [u, dp] = dparse(s); return u * 10 ** (6 - dp); };
    let m = /^([\d,.]+) ([×÷]) \[\] = ([\d,.]+)$/.exec(p.frame);
    if (m) {
      const a = big(m[1]), b = big(m[3]); let pw = 0;
      for (let k = 1; k <= 3; k++) if (m[2] === '×' ? a * 10 ** k === b : b * 10 ** k === a) pw = k;
      if (!pw) throw new Error('fractions_dec_missing: no power of 10');
      return { answer: [(10 ** pw).toLocaleString('en-US')], score: [0, pw] };
    }
    m = /^\[\] ([×÷]) (10|100|1,000) = ([\d,.]+)$/.exec(p.frame);
    const pw = { 10: 1, 100: 2, '1,000': 3 }[m[2]], c = big(m[3]);
    const start = m[1] === '×' ? c / 10 ** pw : c * 10 ** pw;
    if (!Number.isInteger(start)) throw new Error('fractions_dec_missing: more than 6 decimal places');
    return { answer: [commaFmt(dtrim(dfmt(start, 6)))], score: [1, pw] };
  },
  fractions_dec_sequence(p, H) {
    const items = p.frame.split(/,\s+/), known = items.map((s) => (s === '[]' ? null : dparse(s))), dp = Math.max(...known.filter(Boolean).map((x) => x[1]));
    const val = known.map((x) => (x ? x[0] * 10 ** (dp - x[1]) : null));
    let step = null;
    for (let i = 0; i + 1 < val.length && step === null; i++) if (val[i] !== null && val[i + 1] !== null) step = val[i + 1] - val[i];
    if (step === null) step = (val[2] - val[0]) / 2;
    const full = val.map((v, i) => val[0] + step * i);
    H.ok(val.every((v, i) => v === null || v === full[i]), 'fractions_dec_sequence: the terms follow one rule');
    const blanks = items.map((s, i) => (s === '[]' ? i : -1)).filter((i) => i >= 0), mid = blanks[0] < items.length - blanks.length ? 1 : 0;
    H.ok(p.prompt === (mid ? 'Find the missing terms.' : blanks.length === 2 ? 'Find the next 2 terms.' : 'Find the next term.'), 'fractions_dec_sequence: prompt');
    const D = 10 ** dp, cross = Math.floor(full[0] / D) !== Math.floor(full[full.length - 1] / D) ? 1 : 0;
    return { answer: blanks.map((i) => dtrim(dfmt(full[i], dp))), score: [dp, mid, blanks.length, step < 0 ? 1 : 0, cross] };
  },
  fractions_dec_rule(p, H) {
    // read the terms from the boxes in the picture, the sign from the rule hop; the boxes sit on the rule hop and where it lands
    const pic = p.picture, term = (i) => H.part(pic, 'term' + i).replace(/<[^>]+>/g, '').trim();
    const items = [0, 1, 2].map(term), known = items.map(dparse), dp = Math.max(...known.map((x) => x[1]));
    const val = known.map((x) => x[0] * 10 ** (dp - x[1])), step = val[1] - val[0];
    H.ok(step !== 0 && val[2] - val[1] === step, 'fractions_dec_rule: the terms follow one rule');
    const sign = H.part(pic, 'sign').replace(/<[^>]+>/g, '').trim();
    H.ok(sign === (step < 0 ? '−' : '+'), 'fractions_dec_rule: the rule hop shows the sign of the rule');
    const hop = (name) => { const g = /data-from="([\d.]+)" data-to="([\d.]+)"/.exec(H.part(pic, name)); return [+g[1], +g[2]]; };
    const slots = [...pic.matchAll(/<foreignObject data-slot="(\d)" x="([\d.]+)" y="[\d.]+" width="([\d.]+)"/g)].map((x) => +x[2] + +x[3] / 2);
    const hr = hop('hoprule'), h0 = hop('hop0'), h1 = hop('hop1');
    H.ok(slots.length === 2 && Math.abs(slots[0] - (hr[0] + hr[1]) / 2) < 1 && Math.abs(slots[1] - hr[1]) < 1, 'fractions_dec_rule: the rule box sits on the last hop, the term box where it lands');
    H.ok(h0[1] === h1[0] && h1[1] === hr[0] && Math.abs((h0[1] - h0[0]) - (hr[1] - hr[0])) < 1, 'fractions_dec_rule: the hops join term to term, the same length');
    H.ok(/stroke="#C62828"/.test(H.part(pic, 'hoprule')) === step < 0 && /stroke="#2E7D32"/.test(H.part(pic, 'hoprule')) === step > 0, 'fractions_dec_rule: minus hop red, plus hop green');
    H.ok(p.meta.slots === 2 && p.frame === '' && p.prompt === 'Find the rule. Find the next term.', 'fractions_dec_rule: the boxes are in the picture');
    const S = Math.abs(step), D = 10 ** dp, next = val[2] + step, cross = Math.floor(val[0] / D) !== Math.floor(next / D) ? 1 : 0;
    return { answer: [dtrim(dfmt(S, dp)), dtrim(dfmt(next, dp))], score: [dp, S >= 10 ? 1 : 0, step < 0 ? 1 : 0, S >= 2 ? 1 : 0, cross] };
  },
  fractions_decompose(p, H) {
    let m = /^(\d+) (\d+)\/(\d+) = \[\]\/(\d+) \+ (\d+)\/(\d+)$/.exec(p.frame);
    if (m) { H.ok(m[2] === m[5] && m[3] === m[4] && m[4] === m[6], 'fractions_decompose: the same fraction part'); return { answer: [String(+m[1] * +m[3])], score: [1, 2, 1] }; }
    m = /^(\d+) (\d+)\/(\d+) = (\d+) \+ \[\]\/(\d+)$/.exec(p.frame);
    if (m) return { answer: [String((+m[1] - +m[4]) * +m[3] + +m[2])], score: [2, 2, 1] };
    m = /^(\d+)\/(\d+) = (.+)$/.exec(p.frame);
    const N = +m[1], d = +m[2], terms = m[3].split(' + '), parts = terms.map((t) => /^(\d+|\[\])\/(\d+)$/.exec(t));
    H.ok(parts.every((x) => +x[2] === d), 'fractions_decompose: one denominator');
    const ans = N - parts.filter((x) => x[1] !== '[]').reduce((s, x) => s + +x[1], 0);
    H.ok(ans >= 1, 'fractions_decompose: the missing part is at least 1');
    if (p.picture) {
      const b = readBar(H, p.picture, 'bar0'), a0 = parts[0][1] === '[]' ? ans : +parts[0][1];
      H.ok(b.d === d && b.blue === a0 && b.blue + b.orange === N, 'fractions_decompose: the bar shows both parts');
    }
    return { answer: [String(ans)], score: [0, terms.length, p.picture ? 0 : 1] };
  },
  fractions_make_whole(p, H) {
    const DEN = { half: 2, halves: 2, third: 3, thirds: 3, quarter: 4, quarters: 4, fourth: 4, fourths: 4, fifth: 5, fifths: 5, sixth: 6, sixths: 6, seventh: 7, sevenths: 7, eighth: 8, eighths: 8 };
    let m = /^\[\] (\w+) = one whole$/.exec(p.frame);
    if (m) { const b = readBar(H, p.picture, 'bar0'); H.ok(b.d === DEN[m[1]] && b.blue === b.d, 'fractions_make_whole: all the parts are shaded'); return { answer: [String(b.d)], score: [0, 0] }; }
    m = /^(\d+) (\w+) \+ \[\] more = one whole$/.exec(p.frame);
    if (m) {
      const d = DEN[m[2]], k = +m[1], b = readBar(H, p.picture, 'bar0');
      H.ok((k === 1) === !/s$/.test(m[2]) && b.d === d && b.blue === k, 'fractions_make_whole: the bar shows the part');
      return { answer: [String(d - k)], score: [1, 0] };
    }
    const side = p.frame.replace(/^1 = /, '').replace(/ = 1$/, ''), parts = side.split(' + ').map((t) => /^(\d+|\[\])\/(\d+)$/.exec(t)), d = +parts[0][2];
    H.ok(parts.every((x) => +x[2] === d) && side !== p.frame, 'fractions_make_whole: one denominator, makes 1');
    const ans = d - parts.filter((x) => x[1] !== '[]').reduce((s, x) => s + +x[1], 0);
    H.ok(ans >= 1, 'fractions_make_whole: the missing part is at least 1');
    if (p.picture) { const b = readBar(H, p.picture, 'bar0'); H.ok(b.d === d && b.blue === +parts[0][1], 'fractions_make_whole: the bar shows the part'); }
    return { answer: [String(ans)], score: [2, p.picture ? 0 : 1, d === 100 ? 1 : 0, parts.length] };
  },
  fractions_dec_partwhole(p, H) {
    const sides = p.frame.split(' = '), sumSide = /\+/.test(sides[0]) ? 0 : 1, W = sides[1 - sumSide], terms = sides[sumSide].split(' + ');
    const u = (s) => { const [x, dp] = dparse(s); return x * 10 ** (2 - dp); };
    const U = u(W), ansU = U - terms.filter((t) => t !== '[]').reduce((s, t) => s + u(t), 0);
    H.ok(ansU > 0, 'fractions_dec_partwhole: the missing part is more than 0');
    const vals = terms.map((t) => (t === '[]' ? ansU : u(t)));
    let pic = 2;
    if (p.picture) {
      pic = 1;
      H.ok(texts(H.part(p.picture, 'whole'))[0].t === W, 'fractions_dec_partwhole: the model shows the whole');
      terms.forEach((t, i) => H.ok(texts(H.part(p.picture, 'part' + i))[0].t === (t === '[]' ? '?' : t), 'fractions_dec_partwhole: the model shows each part'));
      const g = readGrid(H, p.picture, 'grid0');
      if (g) { pic = 0; H.ok(g.d === 100 && g.blue === vals[0] && g.blue + g.orange === U, 'fractions_dec_partwhole: the hundred square shows both parts'); }
    }
    const std = terms.length === 2 && vals.some((x) => x % 10 === 0 && x < 100) && vals.some((x) => x < 10) ? 0 : 1;
    return { answer: [dtrim(dfmt(ansU, 2))], score: [terms.length, pic, std] };
  },
  fractions_as_division(p, H) {
    let m = /^(\d+)\/(\d+) = \[\] ÷ \[\]$/.exec(p.frame);
    if (m) return { answer: [m[1], m[2]], score: [1, 1] };
    m = /^(\d+)\/(\d+) = (\d+) ÷ (\d+) = \[\]$/.exec(p.frame);
    if (m) {
      H.ok(m[1] === m[3] && m[2] === m[4], 'fractions_as_division: the same numbers');
      const n = +m[1], d = +m[2]; let dp = 0; while ((n * 10 ** dp) % d) dp++;
      return { answer: [dtrim(dfmt(n * 10 ** dp / d, dp))], score: [3, 1] };
    }
    m = /^(\d+) ÷ (\d+) = \[\]$/.exec(p.frame);
    const a = +m[1], b = +m[2];
    if (a > b) { H.ok(/mixed number/.test(p.prompt), 'fractions_as_division: asks for a mixed number'); return { answer: fracAnswer(a, b, true), score: [2, 1] }; }
    if (p.picture) { const ps = readPies(H, p.picture); H.ok(ps.length === a && ps.every((x) => x.d === b && x.blue === 1), 'fractions_as_division: one part of each whole is shaded'); }
    H.ok(gcd(a, b) === 1, 'fractions_as_division: simplest form');
    return { answer: [String(a), String(b)], score: [0, p.picture ? 0 : 1] };
  },
  fractions_dec_div_dec(p, H) {
    const m = /^([\d.]+) ÷ ([\d.]+) = \[\]$/.exec(p.frame), a = dparse(m[1]), b = dparse(m[2]), dp = Math.max(a[1], b[1]);
    const A = a[0] * 10 ** (dp - a[1]), B = b[0] * 10 ** (dp - b[1]), q = A / B;
    H.ok(Number.isInteger(q), 'fractions_dec_div_dec: a whole number answer');
    if (p.picture) {
      const bs = readBars(H, p.picture), cols = [];
      bs.forEach((x, i) => { H.ok(x.d === 10, 'fractions_dec_div_dec: each whole is 10 tenths'); rects(H.part(p.picture, 'bar' + i)).forEach((r) => cols.push(r.fill)); });
      const runs = []; cols.forEach((c, i) => { if (i === 0 || c !== cols[i - 1]) runs.push(1); else runs[runs.length - 1]++; });
      H.ok(bs.length * 10 === A && dp === 1 && runs.every((n) => n === B) && runs.length === q, 'fractions_dec_div_dec: the groups of tenths match');
    }
    return { answer: [String(q)], score: [b[1] === 2 ? 2 : a[1] === 0 ? 0 : 1, p.picture ? 0 : 1] };
  }
};

// params.form 'choices' (lettered choices, fractions.js toChoices): the type's own solver works the problem out from
// the words with the box put back ("= ?" is "= []"), and exactly one choice must have that value.
function ratOf(s) {
  s = String(s).replace(/,/g, '');
  let m = /^(\d+) (\d+)\/(\d+)$/.exec(s); if (m) return [+m[1] * +m[3] + +m[2], +m[3]];
  m = /^(\d+)\/(\d+)$/.exec(s); if (m) return [+m[1], +m[2]];
  m = /^(\d+)(?:\.(\d+))?$/.exec(s); if (m) return [Number(m[1] + (m[2] || '')), 10 ** (m[2] || '').length];
  return null;
}
Object.keys(solve).forEach((t) => {
  const base = solve[t];
  solve[t] = (p, H) => {
    if (!p.choices || p.choices.style !== 'list' || !/ Circle the answer\.$/.test(p.prompt)) return base(p, H);
    const q = Object.assign({}, p, { prompt: p.prompt.replace(/ Circle the answer\.$/, ''), frame: (p.frame || '').replace(/\?/g, '[]'), choices: null });
    const s = base(q, H), a = s.answer, txt = a.length === 3 ? a[0] + ' ' + a[1] + '/' + a[2] : a.length === 2 ? a[0] + '/' + a[1] : a[0];
    const v = ratOf(txt), same = p.choices.items.map((x) => { const y = ratOf(x); return !!y && y[0] * v[1] === v[0] * y[1]; });
    H.ok(same.filter(Boolean).length === 1 && p.choices.items.indexOf(txt) >= 0, t + ': exactly one choice has the answer');
    const right = p.choices.items.indexOf(txt);
    return { answer: ['ABCD'[right]], right, score: s.score };
  };
});

// The leak check for fraction answers (the runner's default token check would flag a digit that is
// only part of another number): the whole answer as written must not appear in the student text.
const FRACTION_TYPES = ['fractions_shaded', 'fractions_numline', 'fractions_simplify', 'fractions_improper_to_mixed', 'fractions_mixed_to_improper',
  'fractions_addsub', 'fractions_times_whole', 'fractions_times_fraction', 'fractions_div_whole', 'fractions_dec_convert', 'fractions_dec_shaded'];
const leak = {};
FRACTION_TYPES.forEach((t) => {
  leak[t] = (p, text, H) => {
    const a = solve[t](p, Object.assign({}, H, { ok: () => true })).answer;
    const s = a.length === 3 ? a[0] + ' ' + a[1] + '/' + a[2] : a.length === 2 ? a[0] + '/' + a[1] : a[0];
    const plainText = text.replace(/\s+/g, ' ');
    if (a.length === 1) { const toks = (plainText.replace(/\d+\/\d+/g, ' ').match(/\d[\d,.]*\d|\d/g) || []).map((x) => x.replace(/,/g, '')); return toks.includes(s.replace(/,/g, '')); }
    return new RegExp('(^|[^\\d/])' + s.replace(/\//g, '\\/') + '($|[^\\d/])').test(plainText);
  };
});
// ordering: the sorted list is not already on the page
leak.fractions_order = (p, text) => { const a = solve.fractions_order(p).answer, list = []; for (let i = 0; i < a.length; i += 2) list.push(a[i] + '/' + a[i + 1]); return text.replace(/,/g, ' ').replace(/\s+/g, ' ').indexOf(list.join(' ')) >= 0; };

const G = ['G3', 'G4', 'G5'];
const params = {
  fractions_div_unit: [{}, { form: 'check' }],  // round 9: Then check.
  fractions_line_fill: [{}, { kind: 'frac' }, { kind: 'frac', d: 10 }, { kind: 'frac', d: 5 }],
  fractions_equal_shape: [{}, { yn: 'notequal' }, { yn: 'yesno' }, { ask: 'is' }, { ask: 'is', verb: 'does' }, { ask: 'is', fr: 'third' }, { ask: 'howmuch' }, { ask: 'howmuch', nch: 3 },
    { ask: 'groups' }, { ask: 'groups', yn: 'yesno' }],
  fractions_order: [{ dir: 'up' }, { dir: 'down' }, { dir: 'up', word: 'order' }, { dir: 'down', word: 'order' }],
  fractions_dec_order: [{ dir: 'up' }, { dir: 'down' }],
  fractions_addsub: [{ op: '+' }, { op: '−' }],
  fractions_dec_addsub: [{ op: '+' }, { op: '−' }],
  fractions_dec_muldiv: [{ op: '×' }, { op: '÷' }],
  fractions_dec_convert: [{ dir: 'todec' }, { dir: 'tofrac' }, { dir: 'todec', form: 'words' }],
  fractions_dec_shaded: [{}, { as: 'fraction' }],
  fractions_dec_digit: [{}, { ask: 'times', grades: ['G5'] }],
  // round 10 (r6): draw it / mark it forms
  fractions_dec_pv: [{}, { form: 'draw' }, { form: 'write' }, { form: 'write', one: 1 }, { form: 'draw', tier: 0, grades: ['G3'] }, { form: 'draw', tier: 3, grades: ['G4'] }, { form: 'write', tier: 2, grades: ['G5'] }],
  fractions_dec_numline: [{}, { form: 'mark', ask: 'to', k: 2 }, { form: 'mark', ask: 'show', k: 1 }, { form: 'mark', ask: 'label', k: 3 }, { form: 'mark', ask: 'label2', k: 3 },
    { form: 'mark', ask: 'to', k: 2, tier: 0, grades: ['G3'] }, { form: 'mark', ask: 'show', k: 1, tier: 2, grades: ['G3'] }, { form: 'mark', ask: 'label2', k: 3, tier: 4, grades: ['G4'] }],
  fractions_dec_shift: [{ op: '÷', power: 1 }, { op: '÷', power: 2 }, { op: '÷', power: 3 }, { op: '×', power: 1 }, { op: '×', power: 2 }, { op: '×', power: 3 },
    { op: '×', power: 2, exp: true, grades: ['G5'] }, { op: '÷', power: 3, exp: true, grades: ['G5'] }]
};
// the lettered choices form of the types the lessons ask that way ("What is 5/6 of 48? Circle one. | a) 8 b) 40 ...")
const CHOICE_TYPES = ['fractions_of_amount', 'fractions_whole', 'fractions_times_whole', 'fractions_times_fraction', 'fractions_div_whole', 'fractions_addsub',
  'fractions_improper_to_mixed', 'fractions_dec_addsub', 'fractions_dec_muldiv', 'fractions_dec_round', 'fractions_dec_shift', 'fractions_dec_complement',
  'fractions_dec_convert', 'fractions_dec_missing', 'fractions_dec_div_dec'];
CHOICE_TYPES.forEach((t) => { params[t] = (params[t] || [{}]).concat((params[t] || [{}]).map((x) => Object.assign({}, x, { form: 'choices' })), [Object.assign({}, (params[t] || [{}])[0], { form: 'choices', nch: 3 })]); });
const pages = [
  [[{ type: 'fractions_shaded', params: { grade: 'G3' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'fractions_addsub', params: { grade: 'G4', op: '+' } }, { type: 'fractions_addsub', params: { grade: 'G4', op: '−' } }], { count: 8, layout: 'sections' }],
  [[{ type: 'fractions_of_amount', params: { grade: 'G5' } }, { type: 'fractions_whole', params: { grade: 'G5' } }], { count: 10, level: 'mixed' }],
  [[{ type: 'fractions_dec_compare', params: { grade: 'G4' } }, { type: 'fractions_dec_round', params: { grade: 'G4' } }, { type: 'fractions_dec_shift', params: { grade: 'G4', op: '÷', power: 2 } }], { count: 9, layout: 'mixed' }],
  [[{ type: 'fractions_improper_to_mixed', params: { grade: 'G4' } }], { count: 12, level: 'harder' }],
  [[{ type: 'fractions_equal_shape', params: { grade: 'G1', ask: 'is' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'fractions_equal_shape', params: { grade: 'G1', ask: 'howmuch' } }], { count: 8, level: 'same' }],
  [[{ type: 'fractions_line_fill', params: { grade: 'G3' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'fractions_of_amount', params: { grade: 'G4', form: 'choices' } }], { count: 8, level: 'mixed' }]
];

function extra(H) {
  // stacked fraction format: fraction answers are [numerator, denominator], mixed are [whole, numerator, denominator]
  const R = H.R;
  for (const t of Object.keys(solve)) {
    const g = R.TYPES[t].grades[R.TYPES[t].grades.length - 1];
    for (let seed = 1; seed <= 10; seed++) {
      const p = R.generate(t, Object.assign({ grade: g }, (params[t] || [{}])[0]), 'same', seed), f = p.meta.format;
      if (p.choices) continue; // a choice card: the key is the circled item (regen.js choiceAnswer)
      if (f === 'fraction') H.ok(p.answerParts.length === 2 && !p.boxes.some((b) => b.point || b.symbol), t + ': fraction answer has numerator and denominator boxes');
      if (f === 'mixed') H.ok(p.answerParts.length === 3, t + ': mixed answer has whole, numerator and denominator boxes');
      if (f === 'fractions') H.ok(p.answerParts.length === 2 * p.meta.groups.length, t + ': each fraction has two boxes');
      H.ok(typeof p.meta.answerText === 'string' && p.meta.answerText.length > 0, t + ': answer text for the key');
    }
  }
  // picture parts are truly equal also at odd sizes
  for (const d of [3, 6, 7, 9, 11, 12]) { const p = R.generate('fractions_parts', { grade: 'G3' }, 'harder', d); solve.fractions_parts(p, H); }
}


// ------------------------------------------------------------ the words and the key of every fractions problem (audit, 22 Dec)
// One look at every fractions type: singular and plural ("1 tenths"), punctuation ("?." ".."), capitals, a named denominator
// (not "both in parts (24)"), a mistake that is a mistake (not the right answer, not one that cannot happen), and shaded
// amounts that are clearly wrong when the parts are not equal.
const ONE_MANY = /(?:^|[^\d.,\/\s]\s|^\s)1 (?:more |equal |small |decimal )?(?:halves|wholes|ones|tens|hundreds|thousands|marks|jumps|parts|places|pieces|thirds|quarters|[a-z]+ths)\b/;
function ratio(s) {
  s = String(s).replace(/,/g, ''); let m;
  if ((m = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(s))) return ((+m[1] || 0) * +m[3] + +m[2]) / +m[3];
  return /^\d+(\.\d+)?$/.test(s) ? +s : null;
}
const tenths = (x) => { const m = /^(\d+) (tenth|hundredth)s?$/.exec(x); return m ? +m[1] / (m[2] === 'tenth' ? 10 : 100) : ratio(x); };
function words(p, s, H) {
  const t = p.type, key = p.key.mistake || '', say = [p.prompt, p.story, p.frame, key, ...p.steps.map((x) => x.change), ...((p.choices && p.choices.why) || [])], full = [].concat(...p.steps.map((x) => [x.text, x.say]));
  say.concat(full).filter(Boolean).forEach((x) => {
    x = String(x).replace(/<svg[\s\S]*<\/svg>/, '');
    H.ok(!ONE_MANY.test(x), t + ': 1 is singular: ' + x);
    H.ok(!/\?\.|(?:^|[^.])\.\.(?!\.)/.test(x), t + ': punctuation: ' + x);
    H.ok(!/\bin parts \(|\bto parts\.|\bUse parts\b|all in parts\b/.test(x), t + ': the denominator has a name: ' + x);
  });
  full.forEach((x) => H.ok(!/^[a-z]/.test(x), t + ': a step starts with a capital: ' + x));
  H.ok(!/^\d+\.\d+\.\d/.test(key), t + ': the mistake is a number: ' + key);
  const mk = /^(?:QR )?(\d+ \d+\/\d+|\d+\/\d+|[\d,]*\.?\d+)(?: (?:L|m|cm|km|kg|ml))? = /.exec(key);
  if (mk && !p.choices && p.boxes.length && !/not (?:written|changed)|same value|not fully simplified/.test(key)) {
    const a = s.answer.length === 3 ? s.answer[0] + ' ' + s.answer[1] + '/' + s.answer[2] : s.answer.length === 2 && p.meta.format === 'fraction' ? s.answer.join('/') : s.answer.length === 1 ? s.answer[0] : null;
    if (a != null && ratio(a) != null && t !== 'fractions_numline') H.ok(ratio(a) !== ratio(mk[1]), t + ': the mistake is not the right answer: ' + key);
  }
  // Forgot to carry / to break a whole: only where there is one to carry or break
  const two = /^(?:\d+ )(\d+\/\d+) [+−] (?:\d+ )(\d+\/\d+) = /.exec(p.frame || '');
  if (two && /Forgot to carry/.test(key)) H.ok(ratio(two[1]) + ratio(two[2]) >= 1 - 1e-9, t + ': there is a whole to carry: ' + p.frame);
  if (two && /Forgot to break/.test(key)) H.ok(ratio(two[1]) < ratio(two[2]), t + ': there is a whole to break: ' + p.frame);
  p.steps.forEach((x) => { const m = /^(\d+\/\d+) − (\d+\/\d+)(?: =|$)/.exec(x.change); if (m) H.ok(ratio(m[1]) >= ratio(m[2]), t + ': a step never takes more than there is: ' + x.change); });
  if (/number of digits/.test(key)) { const n = p.answer.match(/\d+\.\d+|\d+/g).map((x) => x.replace('.', '').length); H.ok(new Set(n).size > 1, t + ': digits of different lengths: ' + p.answer); }
  // no two choices are the same amount ("10 tenths" and "1 whole" are, in the ten for one questions)
  if (p.choices && p.choices.items && p.choices.style !== 'rows' && !/___|= \?/.test(p.prompt)) {
    const v = p.choices.items.map((x) => ({ '3 thirds': 1, '4 quarters': 1, '6 sixths': 1, '5 fifths': 1, 'two fourths': 0.5, 'one half': 0.5 }[x] || tenths(x))).filter((x) => x != null);
    if (!/simplest|unit fraction|improper|mixed/.test(p.prompt)) H.ok(new Set(v).size === v.length, t + ': no two choices are the same amount: ' + p.choices.items.join(', '));
  }
  // parts that are not equal: the shaded amount is not close to the fraction asked
  if (t === 'fractions_equal_shape' && /Is |Does /.test(p.prompt)) {
    const r = [...p.picture.matchAll(/<rect x="[\d.]+" y="[\d.]+" width="([\d.]+)" height="([\d.]+)" fill="([^"]+)"/g)].map((m) => [m[1] * m[2], m[3] !== '#fff']);
    if (r.length > 1 && Math.max(...r.map((x) => x[0])) / Math.min(...r.map((x) => x[0])) > 1.05) {
      const q = r.filter((x) => x[1]).reduce((u, x) => u + x[0], 0) / r.reduce((u, x) => u + x[0], 0), v = /third/.test(p.prompt) ? 1 / 3 : /half/.test(p.prompt) ? 0.5 : /three/.test(p.prompt) ? 0.75 : 0.25;
      H.ok(Math.abs(q - v) > 0.045, t + ': unequal parts are clearly not ' + v + ': ' + q.toFixed(3));
    }
  }
}
// every fractions module: its solver, then the words
function withWords(solve) { const o = {}; Object.keys(solve).forEach((t) => { o[t] = (p, H) => { const s = solve[t](p, H); words(p, s, H); return s; }; }); return o; }

module.exports = { strand: 'fractions', solve: withWords(solve), params, pages, leak, extra, withWords };

// ---------------------------------------------------------- run alone: node lessons/regen/strands/fractions_test.js 60
if (require.main === module) {
  const path = require('path');
  process.argv = [process.argv[0], path.join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'fractions'];
  require('../strands_test.js');
}
