// Checker for area2.js (perimeter, area and volume, round 2).
//   node lessons/regen/strands/area2_test.js [runs]
// Every answer is measured from the picture (the polygon's corners against the grid or the side labels, the drawn cubes
// and prisms) or read from the words. Never the engine's values.
'use strict';
const n = (s) => Number(String(s).replace(/,/g, ''));
const S = String, C = (x) => Number(x).toLocaleString('en-US');
const FAR = 0.03;

// the polygon named S (or in part A / B): { sides, per, area, labels, px }
function shape(svg, H, what) {
  const m = /<polygon points="([^"]+)"[^>]*data-shape=/.exec(svg); H.ok(!!m, what + ': a shape is drawn');
  const pts = m[1].trim().split(/\s+/).map((q) => q.split(',').map(Number));
  const labels = [...svg.matchAll(/<text x="([-\d.]+)" y="([-\d.]+)"[^>]*data-side="(\d+)"[^>]*>([^<]*)<\/text>/g)].map((q) => ({ i: +q[3], t: q[4], x: +q[1], y: +q[2] }));
  const px = pts.map((p, i) => { const q = pts[(i + 1) % pts.length]; return Math.hypot(p[0] - q[0], p[1] - q[1]); });
  let u;
  const grid = H.part(svg, 'grid');
  if (grid) { const xs = [...grid.matchAll(/<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2/g)].filter((q) => q[1] === q[3]).map((q) => +q[1]); u = (xs[xs.length - 1] - xs[0]) / (xs.length - 1); }
  else { const L = labels.filter((q) => /^\d/.test(q.t)).sort((a, b) => px[b.i] - px[a.i])[0]; H.ok(!!L, what + ': a labelled side'); u = px[L.i] / parseFloat(L.t); }
  const sides = px.map((x) => x / u);
  labels.forEach((q) => { if (/^\d/.test(q.t)) H.ok(Math.abs(sides[q.i] - parseFloat(q.t)) < 0.02 * parseFloat(q.t) + 0.05, what + ': side labels fit the drawing'); });
  // no two labels on top of each other
  labels.forEach((a, i) => labels.slice(i + 1).forEach((b) => H.ok(Math.abs(a.y - b.y) > 17 || Math.abs(a.x - b.x) > 5.2 * (a.t.length + b.t.length) - 2, what + ': labels do not overlap')));
  const box = /viewBox="([^"]+)"/.exec(svg); if (box) { const [, , w, h] = box[1].split(/\s+/).map(Number); labels.forEach((a) => H.ok(a.x - 5.6 * a.t.length >= -2 && a.x + 5.6 * a.t.length <= w + 2 && a.y < h + 1 && a.y > 12, what + ': labels fit the frame')); }
  let s2 = 0; pts.forEach((p, i) => { const q = pts[(i + 1) % pts.length]; s2 += p[0] * q[1] - q[0] * p[1]; });
  const diag = pts.map((p, i) => { const q = pts[(i + 1) % pts.length]; return Math.abs(p[0] - q[0]) > 1 && Math.abs(p[1] - q[1]) > 1; });
  const R = (x) => Math.round(x * 100) / 100;
  const w = Math.max(...pts.map((p) => p[0])) - Math.min(...pts.map((p) => p[0])), h = Math.max(...pts.map((p) => p[1])) - Math.min(...pts.map((p) => p[1]));
  return { pts, sides: sides.map((x) => Math.round(x)), raw: sides, per: R(sides.reduce((a, b) => a + b, 0)), area: Math.round(Math.abs(s2) / 2 / u / u * 2) / 2, labels, u, diag, w: Math.round(w / u), h: Math.round(h / u),
    names: labels.filter((q) => !/^\d/.test(q.t)) };
}
function evalLine(s) { return Function('return (' + s.replace(/×/g, '*').replace(/÷/g, '/').replace(/−/g, '-').replace(/,/g, '') + ')')(); }
// a frame line by line, given the facts of the shape: { P, A, W, L, sides }
function fill(frame, f, H, what) {
  const out = [];
  let prev = [];
  frame.split('\n').forEach((ln) => {
    const k = (ln.match(/\[\]/g) || []).length; let a = null, m;
    if (/^Perimeter = \[\]|^The perimeter is \[\]/.test(ln)) a = [f.P];
    else if (/^(Area|The area is) =? ?\[\]/.test(ln)) a = [f.A];
    else if (/^The shape covers \[\] squares/.test(ln)) a = [f.A];
    else if (/^The shape has \[\] sides/.test(ln)) a = [f.n];
    else if (/^\[\] rows of \[\] squares/.test(ln)) a = [f.W, f.L];
    else if (/^\[\] × \[\] = \[\]/.test(ln)) a = [f.W, f.L, f.A];
    else if (/^\[\] \+ \[\] \+ \[\] \+ \[\] = \[\]/.test(ln)) a = [f.L, f.W, f.L, f.W, f.P];
    else if (/^\[\] \+ \[\] = \[\]/.test(ln)) a = [prev[0], prev[1], prev[0] + prev[1]];
    else if (/^2 × \[\] = \[\]/.test(ln)) a = [prev[0], 2 * prev[0]];
    else if ((m = /^([\d ×+()]+) = \[\]/.exec(ln))) a = [evalLine(m[1])];
    else if (/^(1 side|Width|The width is|The side is) ?=? ?\[\]/.test(ln)) a = [f.W];
    else if ((m = /^(\d+) ÷ 4 = \[\]/.exec(ln))) a = [+m[1] / 4];
    else if ((m = /^(?:Check: )?(\d+) × \[\] = (\d+)$/.exec(ln))) a = [+m[2] / +m[1]];
    else if (/^\[\] (?!×|\+)/.test(ln)) a = [f.one];
    H.ok(!!a && a.length === k, what + ': reads the line "' + ln + '"');
    prev = prev.concat(a || []); if (k === 1 && prev.length > 2) prev = prev.slice(-2); out.push(...(a || []));
  });
  return out;
}
const circ = (p, w) => p.choices.items.indexOf(w);

const solve = {
  ms_rect(p, H) {
    const w = 'ms_rect', nums = (p.prompt.replace(/\b(1 square = 1 \w+|each square is 1 (square )?\w+|all 4 sides|4 equal sides|1 side|[12]\. (?=[A-Z]))/gi, '').match(/\d+/g) || []).map(Number); let L, W, P, A, m;
    if (p.choices && p.choices.style === 'rows') {
      const g = +/(?:perimeter|area) (\d+)/.exec(p.prompt)[1], per = /perimeter/.test(p.prompt);
      const ans = p.choices.rows.map((x) => { const [a, b] = x.text.match(/\d+/g).map(Number); return (per ? 2 * (a + b) : a * b) === g ? 'Yes' : 'No'; });
      H.ok(ans.includes('Yes') && ans.includes('No'), w + ': both answers are used');
      p.choices.rows.forEach((x, i) => H.ok(p.choices.items[x.right] === ans[i], w + ': the right word on each line'));
      return { answer: ans, score: [Math.floor(Math.max(...p.choices.rows.map((x) => +x.text.match(/\d+/)[0]))/1)] };
    }
    if (p.picture) { const s = shape(p.picture, H, w); H.ok(s.pts.length === 4 && s.sides[0] === s.sides[2] && s.sides[1] === s.sides[3], w + ': a rectangle'); L = s.sides[0]; W = s.sides[1]; P = 2 * (L + W); A = L * W; if (/(\?)/.test(s.labels.map((q) => q.t).join())) { const g = nums; H.ok(g.includes(P) || g.includes(A), w + ': the total is given'); } }
    else if ((m = /square has a perimeter of (\d+)|perimeter of a square is (\d+)/.exec(p.prompt))) { P = +(m[1] || m[2]); L = W = P / 4; A = L * W; }
    else if (/perimeter (of|is)/.test(p.prompt) && /width/.test(p.prompt)) { P = nums[0]; L = nums[1]; W = P / 2 - L; A = L * W; }
    else if (/area (of|is)/i.test(p.prompt) && nums.length >= 2 || /× \[\] = \d/.test(p.frame)) { A = nums[0]; L = nums.length > 1 ? nums[1] : +/^(\d+)/.exec(p.frame)[1]; W = A / L; P = 2 * (L + W); }
    else if (nums.length === 1) { L = W = nums[0]; P = 4 * L; A = L * L; }
    else { const f = nums.length ? nums : (p.frame.match(/\d+/g) || []).map(Number).filter((x) => x !== 2 || !/^2 ×/.test(p.frame)); L = Math.max(f[0], f[1]); W = Math.min(f[0], f[1]); P = 2 * (L + W); A = L * W; }
    H.ok(Number.isInteger(W) && W > 0 && Number.isInteger(L), w + ': whole sides'); const score = [Math.max(L, W)];
    if (/width/i.test(p.prompt + p.frame) && !p.picture) H.ok(W <= L, w + ': the width is not longer');
    const lo = Math.min(L, W), hi = Math.max(L, W), f = { P, A, L: hi, W: lo, n: 4, one: /square (cm|m|units|mm|inch|feet)|²|squares/.test(p.frame) ? A : /side/.test(p.prompt) ? lo : P };
    if (p.choices && !p.choices.boxes) {
      const want = p.choices.items.map((x) => (/[+×]/.test(x) ? evalLine(x) : parseFloat(x)));
      const hits = want.map((x, i) => (x === P ? i : -1)).filter((i) => i >= 0); H.ok(hits.length === 1, w + ': exactly one choice is right');
      return { answer: ['ABCD'[hits[0]]], right: hits[0], score };
    }
    const ans = fill(p.frame, f, H, w).map(S);
    if (p.choices) { const X = +/\b(\d+)\b/.exec(p.prompt.replace(/^[^“]*“/, ''))[1]; return { answer: ans, right: circ(p, X === A ? 'Yes' : 'No'), score }; }
    return { answer: ans.map(C), score };
  },
  ms_shape(p, H) {
    const w = 'ms_shape', s = shape(p.picture, H, w), score = [Math.max(s.w, s.h)], ch = p.choices;
    H.ok(s.pts.length >= 6 && s.diag.every((d) => !d), w + ': straight sides with square corners');
    const per = s.sides.reduce((a, b) => a + b, 0), hid = s.names.sort((a, b) => a.t < b.t ? -1 : 1);
    // each hidden side can be worked out: its direction has one long side and the short sides that make it
    hid.forEach((q) => { const h = Math.abs(s.pts[q.i][1] - s.pts[(q.i + 1) % s.pts.length][1]) < 1; const same = s.sides.filter((x, i) => (Math.abs(s.pts[i][1] - s.pts[(i + 1) % s.pts.length][1]) < 1) === h); H.ok(same.length >= 3 && Math.max(...same) * 2 === same.reduce((a, b) => a + b, 0), w + ': the missing side can be found'); H.ok(hid.filter((z) => (Math.abs(s.pts[z.i][1] - s.pts[(z.i + 1) % s.pts.length][1]) < 1) === h).length === 1, w + ': one missing side each way'); });
    if (ch && ch.boxes) { const X = +/= (\d+)\./.exec(p.prompt)[1], sm = evalLine(/adds ([\d +]+) =/.exec(p.prompt)[1]); H.ok(sm === X, w + ': Tiny adds rightly'); return { answer: [S(per)], right: circ(p, X === per ? 'True' : 'False'), score }; }
    if (ch) {
      let v = ch.items.map((x) => (/=/.test(x) ? x : /[+×]/.test(x) ? evalLine(x) : parseFloat(x))), want = /area/.test(p.prompt) ? s.area : per;
      if (hid.length) { v = ch.items.map((x) => { const [a, b] = x.split(' = '); return evalLine(a) === +b ? +b : -1; }); want = s.sides[hid[0].i]; }
      const hits = v.map((x, i) => (x === want ? i : -1)).filter((i) => i >= 0); H.ok(hits.length === 1, w + ': exactly one choice is right'); return { answer: ['ABCD'[hits[0]]], right: hits[0], score };
    }
    const ans = [];
    p.frame.split('\n').forEach((ln) => {
      let m;
      if (/^Perimeter|^The perimeter/.test(ln)) ans.push(per); else if (/^The shape has/.test(ln)) ans.push(s.pts.length);
      else if (/^Area|^Total|^A \+ B/.test(ln)) ans.push(s.area);
      else if (/^Whole/.test(ln)) ans.push(s.w * s.h); else if (/^Cut-out/.test(ln)) ans.push(s.w * s.h - s.area);
      else if (/^A =/.test(ln)) { const l = /<line x1="([\d.]+)" y1="([\d.]+)"[^>]*stroke-dasharray/.exec(p.picture), x0 = Math.min(...s.pts.map((q) => q[0])); s.wa = Math.round((+l[1] - x0) / s.u); ans.push(s.wa * s.h); }
      else if (/^B =/.test(ln)) ans.push(s.area - s.wa * s.h);
      else if (/^[ab] =|^\? =/.test(ln)) ans.push(s.sides[hid.find((q) => q.t === ln[0]).i]);
      else if (/^Missing side/.test(ln)) ans.push(s.sides[hid[0].i]);
      else if ((m = /^([\d +−]+) = \[\]/.exec(ln))) { ans.push(evalLine(m[1])); if (hid.length) H.ok(ans[0] === s.sides[hid[0].i], w + ': the calculation fits the side'); else H.ok(ans[0] === per, w + ': the sum is every side'); }
      else if (/^\[\]/.test(ln)) ans.push(hid.length ? s.sides[hid[0].i] : /²|square/.test(ln) ? s.area : per);
      else H.ok(false, w + ': reads ' + ln);
    });
    return { answer: ans.map(C), score };
  },
  ms_poly(p, H) {
    const w = 'ms_poly', N = { triangle: 3, square: 4, pentagon: 5, hexagon: 6, octagon: 8 };
    const nm = (/regular (\w+)|(square)/i.exec(p.prompt) || []).slice(1).find(Boolean) || (/(octagon|hexagon|pentagon)(?:\.? .*)? has (?:\d|sides)/.exec(p.prompt) || [])[1];
    let s = p.picture ? shape(p.picture, H, w) : null, per, sc, ln = p.frame.split('\n'), ans = [];
    if (nm && N[nm]) {
      const k = N[nm]; if (s) H.ok(s.pts.length === k && s.sides.every((x) => x === s.sides[0]), w + ': a regular ' + nm);
      const nn = (p.prompt.match(/\d+/g) || []).map(Number).filter((x, i, a) => !(a.length > 1 && x === k && i === 0));
      if (/has a perimeter of/.test(p.prompt)) { const side = +/perimeter of (\d+)/.exec(p.prompt)[1] / k; H.ok(Number.isInteger(side), w + ': whole side'); return { answer: [S(side)], score: [side] }; }
      const side = s ? s.sides[0] : nn[nn.length - 1]; per = k * side; sc = side;
      ln.forEach((l) => { let m; if (/has \[\] sides/.test(l)) ans.push(k); else if (/^\[\] × (\d+) = \[\]/.test(l)) ans.push(k, per); else if ((m = /^([\d ×+]+) = \[\]/.exec(l))) ans.push(evalLine(m[1])); else if (l) ans.push(per); });
      H.ok(ans.every((x) => x === per || x === k), w + ': the calculation is the perimeter');
    } else {
      H.ok(!!s, w + ': a picture'); per = Math.round(s.raw.reduce((a, b) => a + b, 0)); sc = Math.max(...s.sides); const q = s.names[0];
      if (q) { H.ok(+/perimeter is (\d+)/.exec(p.prompt)[1] === per, w + ': the perimeter given'); ans = [s.sides[q.i]]; } else ans = [per];
      if (/pentagon/.test(p.prompt)) H.ok(s.pts.length === 5, w + ': 5 sides'); if (/triangle/.test(p.prompt)) H.ok(s.pts.length === 3, w + ': 3 sides');
    }
    if (p.choices) { const hits = p.choices.items.map((x, i) => (parseFloat(x) === per ? i : -1)).filter((i) => i >= 0); H.ok(hits.length === 1, w + ': one right choice'); return { answer: ['ABCD'[hits[0]]], right: hits[0], score: [sc] }; }
    return { answer: ans.map(C), score: [sc] };
  },
  ms_count(p, H) {
    const w = 'ms_count', tri = /triangle/.test(p.prompt), cls = (a) => (tri ? (a <= 4 ? 0 : a <= 18 ? 1 : 2) : a <= 6 ? 0 : a <= 10 ? 1 : a <= 16 ? 2 : 3), AB = ['A', 'B', 'C'].map((l) => H.part(p.picture, l)).filter(Boolean);
    if (AB.length >= 2) {
      const ar = AB.map((g) => shape(g, H, w).area), sc = [Math.max(...ar)];
      AB.forEach((g, i) => H.ok((g.match(/fill="none"/g) || []).length === ar[i], w + ': every square inside is drawn'));
      if (AB.length === 3) { const g = +(/\d+/.exec(p.prompt) || [])[0], ix = ar.indexOf(g); H.ok(ar.filter((x) => x === g).length === 1, w + ': one shape has that area'); return { answer: ['ABC'[ix]], right: ix, score: [g] }; }
      if (p.choices) { const small = /smaller/.test(p.prompt), r = (ar[0] > ar[1]) !== small ? 0 : 1; H.ok(ar[0] !== ar[1], w + ': different areas'); return { answer: ['AB'[r]], right: r, score: [cls(ar[0])] }; }
      const o = [S(ar[0]), S(ar[1])]; if (/A \[\] B/.test(p.frame)) o.push(ar[0] > ar[1] ? '>' : ar[0] < ar[1] ? '<' : '='); return { answer: o, score: [cls(ar[0])] };
    }
    const s = shape(p.picture, H, w), full = (p.picture.match(/fill="none"/g) || []).length;
    if (/perimeter/i.test(p.prompt)) {
      const per = s.sides.reduce((a, b) => a + b, 0), o = [];
      if (p.choices && !p.choices.boxes) { const h = p.choices.items.map((x, i) => (parseFloat(x) === per ? i : -1)).filter((i) => i >= 0); H.ok(h.length === 1, w + ': one right choice'); return { answer: ['ABCD'[h[0]]], right: h[0], score: [cls(s.area)] }; }
      if (/has \[\] sides/.test(p.frame)) o.push(s.pts.length); o.push(per);
      const r = p.choices ? circ(p, +/perimeter is (\d+)/.exec(p.prompt)[1] === per ? 'Yes' : 'No') : undefined;
      return { answer: o.map(S), right: r, score: [cls(s.area)] };
    }
    const halves = Math.round((s.area - full) * 2);
    if (/more/.test(p.prompt)) { const g = +/area (\d+)|total of (\d+)/.exec(p.prompt).slice(1).find(Boolean); return { answer: [S(g - s.area)], score: [g] }; }
    if (/half square/.test(p.prompt + p.frame) || halves) { H.ok(s.diag.filter(Boolean).length <= 2, w + ': one slanted side'); const f = (p.frame.match(/\[\]/g) || []).length; H.ok(Math.round(s.pts.reduce((a, q, i) => a + (s.diag[i] ? Math.abs(q[0] - s.pts[(i + 1) % s.pts.length][0]) / s.u : 0), 0)) === halves, w + ': the slope cuts squares in half'); return { answer: f === 1 ? [S(s.area)] : [S(full), S(halves), S(s.area)], score: [cls(s.area)] }; }
    H.ok(full === s.area, w + ': every square inside is drawn');
    return { answer: (p.frame.match(/\[\]/g) || []).map(() => S(s.area)), score: [cls(s.area)] };
  },
  ms_cubes(p, H) {
    const w = 'ms_cubes', count = (g) => { const c = [...g.matchAll(/data-cube="(\d+),(\d+),(\d+)"/g)].map((m) => [+m[1], +m[2], +m[3]]); const has = new Set(c.map(String)); c.forEach(([x, y, z]) => H.ok(y === 0 || has.has(S([x, y - 1, z])), w + ': no cube floats')); return c; };
    const a = H.part(p.picture, 'A'), b = H.part(p.picture, 'B');
    if (a && b) { const A = count(a).length, B = count(b).length; H.ok(A !== B, w + ': different volumes'); return { answer: [S(A), S(B)], right: A > B ? 0 : 1, score: [Math.max(A, B) <= 5 ? 0 : Math.max(A, B) <= 10 ? 1 : Math.max(A, B) <= 16 ? 2 : 3] }; }
    let V, lay = [], c;
    if (!p.picture) { const q = p.prompt.match(/\d+/g).map(Number); V = q[0] * q[1]; } else { c = count(p.picture); V = c.length; c.forEach(([x, y]) => { lay[y] = (lay[y] || 0) + 1; }); }
    const score = [V];
    if (/^\[\] × \[\] × \[\]/.test(p.frame)) { const d = [0, 2, 1].map((k) => Math.max(...c.map((q) => q[k])) + 1); return { answer: d.concat(V).map(S), score }; }
    if (/^\[\] ×/.test(p.frame)) { H.ok(lay.every((x) => x === lay[0]), w + ': equal layers'); return { answer: [lay[0], lay.length, V].map(S), score }; }
    if (/^\[\] \+/.test(p.frame)) return { answer: lay.concat(V).map(S), score };
    if (/hidden/.test(p.prompt)) H.ok(Math.max(...c.map((q) => q[2])) > 0, w + ': some cubes are behind');
    return { answer: [S(V)], score };
  },
  ms_box(p, H) {
    const w = 'ms_box', q = (p.prompt.match(/\d+/g) || []).map(Number); let l, wd, h, V;
    if (/height|tall/.test(p.prompt) && /volume (is|of)/i.test(p.prompt) && q.length === 3 && /height\.$/.test(p.prompt)) { V = q[0]; h = V / q[1] / q[2]; H.ok(Number.isInteger(h), w + ': a whole height'); return { answer: [S(h)], score: [q[1]] }; }
    if (p.picture) {
      const d = (k) => parseInt(new RegExp('data-dim="' + k + '"[^>]*>(\\d+)').exec(p.picture)[1], 10); l = d('l'); wd = d('w'); h = d('h');
      const m = /<rect x="[\d.]+" y="[\d.]+" width="([\d.]+)" height="([\d.]+)"/.exec(H.part(p.picture, 'box')); H.ok(Math.abs(m[1] / l - m[2] / h) < 0.5, w + ': drawn to scale');
    } else [l, wd, h] = q;
    V = l * wd * h; return { answer: (/×/.test(p.frame) ? [l, wd, h, V] : [V]).map(C), score: [Math.max(l, p.picture ? 0 : wd)] };
  },
  ms_solid(p, H) {
    const w = 'ms_solid'; let A, B, cl = (v, a) => a.findIndex((x) => v <= x);
    if (!p.picture) { const q = p.prompt.match(/\d+/g).map(Number); A = q[0] * q[1] * q[2]; B = q[3] * q[4] * q[5]; }
    else if (/data-cube/.test(p.picture)) { [A, B] = ['A', 'B'].map((k) => (H.part(p.picture, k).match(/data-cube/g) || []).length); return { answer: [A, B, A + B].map(C), score: [cl(A + B, [9, 16, 28, 44])] }; }
    else {
      const d = (k) => parseInt(new RegExp('data-dim="' + k + '"[^>]*>(\\d+)').exec(p.picture)[1], 10); A = d('la') * d('w') * d('ha'); B = d('lb') * d('w') * d('hb');
      const R = ['A', 'B'].map((k) => /width="([\d.]+)" height="([\d.]+)"/.exec(H.part(p.picture, k))); const u = R[0][1] / d('la');
      H.ok(Math.abs(R[0][2] / d('ha') - u) < 0.6 && Math.abs(R[1][1] / d('lb') - u) < 0.6 && Math.abs(R[1][2] / d('hb') - u) < 0.6, w + ': drawn to scale');
    }
    return { answer: [A, B, A + B].map(C), score: [cl(A + B, [40, 90, 180, 400])] };
  },
  ms_split(p, H) {
    const A = (p.picture.match(/data-cell="A"/g) || []).length, B = (p.picture.match(/data-cell="B"/g) || []).length, t = H.svgTexts(p.picture).map((x) => (typeof x === 'string' ? x : x.t || x.text)).filter((x) => /^\d+$/.test(x)).map(Number);
    H.ok(t[0] * t[2] === A && t[1] * t[2] === B, 'ms_split: the labels fit the squares');
    return { answer: [A, B, A + B].map(S), score: [t[0] + t[1]] };
  }
};
function cls(a) { return a <= 5 ? 0 : a <= 9 ? 1 : a <= 15 ? 2 : 3; }
const G = (l, ...g) => l.map((x) => Object.assign({ grades: g.length ? g : undefined }, x)).map((x) => { if (!x.grades) delete x.grades; return x; });
const params = {
  ms_rect: ['eq', 'the', 'sum4', 'given', 'two', 'br', 'dbl2', 'then', 'calc', 'abc'].map((fr) => ({ ask: 'P', pic: 'lab', fr, grades: ['G3'] })).concat(
    ['eq', 'the', 'x', 'xeq', 'rows', 'rowsthe', 'one'].map((fr) => ({ ask: 'A', pic: 'grid', fr, au: 'units', grades: ['G3'] })),
    [{ ask: 'P', pic: 'grid' }, { ask: 'P', sq: 1, pic: 'lab', fr: 'x4', grades: ['G4'] }, { ask: 'P', sq: 1, q: 'Each side is {L} cm. Find the perimeter.', grades: ['G2'] }, { ask: 'A', pic: 'lab', fr: 'xeq', u: 'm' }, { ask: 'A', pic: 'grid', fr: 'yn', au: 'units', grades: ['G3'] },
      { ask: 'AP', pic: 'lab', grades: ['G4', 'G5'] }, { ask: 'AP', sq: 1, u: 'm', q: 'A square has sides of {L} m. Find the area and the perimeter.', grades: ['G5'] }, { ask: 'S', grades: ['G4'] }, { ask: 'S', fr: 'check', grades: ['G4'] }, { ask: 'W', grades: ['G3', 'G4'] }, { ask: 'WA', grades: ['G4'] },
      { ask: 'WA', fr: 'x', q: 'The area is {A} square cm. Find the missing side length.', pic: 'lab', grades: ['G3'] }, { ask: 'WAP', grades: ['G5'] }, { ask: 'rows', grades: ['G4'] }, { ask: 'rows', of: 'A', grades: ['G4'] }, { ask: 'P', fr: 'the', u: 'm', q: 'The school garden is a rectangle. It is {L} m long. It is {W} m wide. Find the perimeter.', grades: ['G3'] }]),
  ms_shape: ['eq', 'sides', 'the', 'given', 'abc', 'tf'].map((fr) => ({ ask: 'P', fr })).concat([{ ask: 'P', pic: 'grid', fr: 'sides' }, { ask: 'P', kind: 'T' }, { ask: 'm' }, { ask: 'm', fr: 'calc' }, { ask: 'm', long: 1 }, { ask: 'm', nm: 'a', fr: 'nm' }, { ask: 'm', fr: 'abc' }, { ask: 'mP' }, { ask: 'ab' }, { ask: 'abP' }, { ask: 'mA', nm: '?', au: 'sup' }, { ask: 'A', au: 'sup', fr: 'one' }, { ask: 'A', pic: 'grid', au: 'sup', fr: 'one' }, { ask: 'AB', au: 'sup' }, { ask: 'AB', fr: 'sum' }, { ask: 'AP' }, { ask: 'cut', au: 'sup' }, { ask: 'calcA' }, { ask: 'calcP' }]),
  ms_poly: [{ kind: 'tri' }, { kind: 'pent' }, { kind: 'quad' }, { kind: 'pent', ask: 'miss' }, { kind: 'tri', ask: 'miss' }, { kind: 'reg' }, { kind: 'reg', n: 8, fr: 'x' }, { kind: 'reg', n: 3, fr: 'given' }, { kind: 'reg', n: 6, fr: 'sidesx' }, { kind: 'reg', n: 5, fr: 'both' }, { kind: 'reg', fr: 'abc' }, { kind: 'reg', ask: 'side' }],
  ms_count: [{}, { kind: 'rect', fr: 'eq', au: 'units' }, { fr: 'cover', au: 'units' }, { ask: 'half' }, { ask: 'half', kind: 'tri', au: 'sq', q: 'Count the squares. Find the area of the triangle.' }, { ask: 'half', fr: 'only', kind: 'tri', au: 'sup', q: 'Find the area of the triangle.' }, { ask: 'per' }, { ask: 'per', fr: 'sides' }, { ask: 'per', fr: 'abc' }, { ask: 'per', fr: 'yn' }, { ask: 'cmp' }, { ask: 'cmp', fr: 'small' }, { ask: 'cmp', fr: 'sign', eq: 1 }, { ask: 'more' }, { ask: 'which' }, { ask: 'two' }].map((x) => Object.assign({ grades: ['G3'] }, x)),
  ms_cubes: [{}, { kind: 'steps' }, { kind: 'steps', fr: 'sum' }, { kind: 'layers', fr: 'x' }, { kind: 'layers', fr: 'xx' }, { kind: 'cmp' }, { kind: 'layers', nopic: 1, q: 'A cuboid has {b} cubes in each layer. It has {h} layers. Find the volume.' }],
  ms_box: [{}, { fr: 'one' }, { ask: 'h' }, { ask: 'h', fr: 'x', u: 'm' }, { nopic: 1, q: 'A box is {l} cm long, {w} cm wide and {h} cm tall. Find the volume.' }],
  ms_solid: [{}, { kind: 'cubes' }, { words: 1 }, { u: 'm' }], ms_split: [{}, { q: 'Use the split to find {W} × {L}.' }]
};
module.exports = { strand: 'area2', strandId: 'measurement', solve, params, storyNoName: true };
if (require.main === module) process.exit(require('child_process').spawnSync('node', [require('path').join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'area2'], { stdio: 'inherit' }).status);
