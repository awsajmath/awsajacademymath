// Answers that are drawn (Ana, 29 Dec 2026: the key "still doesn't look like it drew the hands"): clock hands, points and shapes on a
// coordinate grid. keyDraw(cell, prompt, answer, fix) returns {d: [[text number, svg to put before it] or [-1 - picture number, svg to put at
// its end]], left: 1 if a clock or grid stays without its drawing}. fix (draws.json, by problem): d: ["7:35", "7:50"] the times, clock by clock ("" = leave),
// or d: {p: [["A", x, y]], s: [[[x, y], ...]], l: [[x, y], ...]} points, closed shapes, joined points; d: 0 = draw nothing.
window.keyDraw = function (c, pt, ans, fix) {
  const RED = '#c62828', N = 'data-kf="1"', svgs = [...c.querySelectorAll('svg')].filter(s => !s.parentNode.closest('svg')), T = [...c.querySelectorAll('svg text')], out = [], f1 = v => +v.toFixed(2);
  const at = (e, x, y, to) => { const p = to.ownerSVGElement ? new DOMPoint(x, y).matrixTransform(e.getScreenCTM()).matrixTransform(to.getScreenCTM().inverse()) : new DOMPoint(x, y).matrixTransform(e.getScreenCTM()).matrixTransform(to.getScreenCTM().inverse()); return [p.x, p.y]; };
  const mid = (t, to) => { const r = t.getBoundingClientRect(), p = new DOMPoint((r.left + r.right) / 2, (r.top + r.bottom) / 2).matrixTransform(to.getScreenCTM().inverse()); return [p.x, p.y]; };
  // ---- clocks ----
  const clocks = [];
  svgs.forEach(s => {
    let L = T.filter(t => s.contains(t) && !t.closest('[data-kf]') && /^(1[0-2]|[1-9])$/.test(t.textContent.trim()));
    while (L.length) {                                                  // the numbers 1 to 12, once each, for each clock
      const S = {}; const rest = []; L.forEach(t => { const k = t.textContent.trim(); if (!S[k]) S[k] = t; else { const p = S[k].getBoundingClientRect(), q = t.getBoundingClientRect(); if (Math.abs(p.left - q.left) + Math.abs(p.top - q.top) > 3) rest.push(t); } });      // a number is there twice at one place: its white outline and itself
      if (!S[12] || !S[6] || !S[3] || !S[9]) break;
      const first = L.find(t => Object.values(S).includes(t)), U = first.parentNode, p = k => mid(S[k], U), a = p(12), b = p(6), l = p(9), r = p(3), R = (b[1] - a[1]) / 2, x = (l[0] + r[0]) / 2, y = (l[1] + r[1]) / 2;
      if (R < 5 || Math.abs((r[0] - l[0]) / 2 - R) > R * .12 || Math.abs((a[0] + b[0]) / 2 - x) > R * .12) break;
      const hands = [...s.querySelectorAll('line,path,polygon')].filter(e => { if (e.closest('[data-kf]')) return 0; let q; if (e.tagName === 'line') q = [at(e, +e.getAttribute('x1'), +e.getAttribute('y1'), U), at(e, +e.getAttribute('x2'), +e.getAttribute('y2'), U)]; else { if (!e.getTotalLength) return 0; const n = e.getTotalLength(); q = [0, n / 2, n].map(k => { const w = e.getPointAtLength(k); return at(e, w.x, w.y, U); }); } const D = q.map(w => Math.hypot(w[0] - x, w[1] - y)); return Math.min(...D) < R * .12 && Math.max(...D) > R * .3 && (e.getAttribute('stroke') || '') !== 'none' && !/dash/.test(e.outerHTML.split('>')[0]); });
      clocks.push({ i: T.indexOf(first), x, y, R, hands: hands.length }); L = rest;
    }
  });
  const tm = (h, m) => h + ':' + String(m).padStart(2, '0');
  const times = t => { let m; const W = { 'five': 5, 'ten': 10, 'twenty': 20, 'twenty-five': 25 };
    if (m = /(\d{1,2}):(\d\d)/.exec(t)) return tm(+m[1], +m[2]);
    if (m = /half past (\d+)/i.exec(t)) return tm(+m[1], 30); if (m = /quarter past (\d+)/i.exec(t)) return tm(+m[1], 15); if (m = /quarter to (\d+)/i.exec(t)) return tm(+m[1] === 1 ? 12 : m[1] - 1, 45);
    if (m = /(\d+|five|ten|twenty(?:-five)?) minutes past (\d+)/i.exec(t)) return tm(+m[2], +(W[m[1]] || m[1])); if (m = /(\d+|five|ten|twenty(?:-five)?) minutes to (\d+)/i.exec(t)) return tm(+m[2] === 1 ? 12 : m[2] - 1, 60 - (W[m[1]] || m[1]));
    if (m = /(\d+) o.clock/i.exec(t)) return tm(+m[1], 0); return ''; };
  const empty = clocks.filter(k => !k.hands); let D = Array.isArray(fix) ? fix : null, left = 0;
  const asks = clocks.length && /\bdraw\b|\bshow\b.*\bon\b/i.test(pt);
  if (!D && asks && empty.length === 1 && fix !== 0) { const later = /later|after|ends?\b|finish|before|earlier/i.test(pt); D = [later ? times(ans) : times((/draw the hands[^?]*/i.exec(pt) || [pt])[0]) || times(ans)]; }
  if (D && D.length) (D.length === empty.length ? empty : clocks).forEach((k, i) => { const v = /^(\d+):(\d\d)(h|m)?$/.exec(D[i] || ''); if (!v) { if (!k.hands) left = 1; return; }
    const mi = +v[2] * 6, hr = (v[1] % 12) * 30 + v[2] * .5, e = (a, r) => `x2="${f1(k.x + k.R * r * Math.sin(a * Math.PI / 180))}" y2="${f1(k.y - k.R * r * Math.cos(a * Math.PI / 180))}"`, ln = (a, r, w) => `<line x1="${f1(k.x)}" y1="${f1(k.y)}" ${e(a, r)} stroke="${RED}" stroke-width="${f1(k.R * w)}" stroke-linecap="round"/>`;
    out.push([k.i, `<g class="kf" ${N}>` + (v[3] === 'h' ? '' : ln(mi, .94, .075)) + (v[3] === 'm' ? '' : ln(hr, .6, .16)) + `<circle cx="${f1(k.x)}" cy="${f1(k.y)}" r="${f1(k.R * .1)}" fill="${RED}"/></g>`]); });
  else if (asks && empty.length) left = 1;
  // ---- coordinate grids ----
  let grid = 0, G = null;
  const PT = '\\(\\s*([−-]?\\d+(?:\\.\\d+)?)\\s*,\\s*([−-]?\\d+(?:\\.\\d+)?)\\s*\\)', num = v => +v.replace('−', '-'), pts = t => [...t.matchAll(new RegExp('(?:\\b([A-Z]′?)(?:\\s+(?:at|is at|to))?\\s*)?' + PT, 'g'))].map(m => [m[1] || '', num(m[2]), num(m[3])]);
  if (/\b(plot|reflect|translate|join them|vertex|vertices|draw|mark)\b/i.test(pt) && !clocks.length) svgs.forEach((s, si) => {
    const M = T.filter(t => s.contains(t) && /^[−-]?\d+$/.test(t.textContent.trim())).map(t => { const p = mid(t, s); return { v: num(t.textContent.trim()), x: p[0], y: p[1], th: t.getBoundingClientRect().height / Math.abs(s.getScreenCTM().d) }; }); if (M.length < 6) return;
    const line = (a, b) => { let best = []; M.forEach(m => { const L = []; M.filter(o => Math.abs(o[b] - m[b]) < 3).sort((p, q) => p[a] - q[a]).forEach(o => { if (!L.some(w => w.v === o.v)) L.push(o); }); if (L.length > best.length) best = L; }); if (best.length < 4) return null; if (best.length > 4) best = best.filter(o => o.v); /* the 0 often stands in the corner, not under its line */ const p = best[0], q = best[best.length - 1], k = (q[a] - p[a]) / (q.v - p.v); return best.every(o => Math.abs(p[a] + (o.v - p.v) * k - o[a]) < Math.abs(k) * .3) ? { k, o: p[a] - p.v * k, lo: Math.min(...best.map(o => o.v)), hi: Math.max(...best.map(o => o.v)) } : null; };
    const X = line('x', 'y'), M2 = M.map(o => o), Y0 = (() => { const S = {}; M2.forEach(o => { const k = Object.keys(S).find(k => Math.abs(k - (o.x)) < 9); (S[k || o.x] = S[k || o.x] || []).push(o); }); let b = null; Object.values(S).forEach(L => { const U = []; L.forEach(o => { if (!U.some(w => w.v === o.v)) U.push(o); }); if (U.length > 4) U.splice(0, U.length, ...U.filter(o => o.v)); if (U.length > (b ? b.length : 3)) { const p = U[0], q = U[U.length - 1], k = (q.y - p.y) / (q.v - p.v); if (k < 0 && U.every(o => Math.abs(p.y + (o.v - p.v) * k - o.y) < -k * .3)) { b = U; b.f = { k, o: p.y - p.v * k, lo: Math.min(...U.map(o => o.v)), hi: Math.max(...U.map(o => o.v)) }; } } }); return b && b.f; })();
    if (!X || !Y0 || X.k <= 0) return; grid++; if (!G) G = { si, X, Y: Y0, s, h: M.map(o => o.th).sort((a, b) => a - b)[M.length >> 1] };
  });
  if (G && !(fix === 0)) {
    let W = fix && !Array.isArray(fix) ? fix : null;
    if (!W) { const a = pts(ans.split(/·|Check|Next/)[0]), q = pts(pt.split(/says/)[0]), shape = /\b(reflect|translate) (the|it)\b(?! point)|draw the image/i.test(pt);
      if (/\bplot\b/i.test(pt)) { const P = q.length ? q : a, lb = ((/label (?:it|them)([^.]*)/i.exec(pt) || ['', ''])[1].match(/\b[A-Z]\b/g)) || []; if (lb.length === P.length) P.forEach((p, i) => { p[0] = p[0] || lb[i]; }); if (P.length) { const cl = /triangle|rectangle|square|vertices|quadrilateral|parallelogram|shape|pentagon/i.test(ans + pt) && P.length > 2; W = /join/i.test(pt) ? (cl ? { s: [P.map(p => p.slice(1))], p: P } : { l: P.map(p => p.slice(1)), p: P }) : { p: P }; } }
      else if (shape && a.length > 2) W = { s: [a.map(p => p.slice(1))] };
      else if (/\b(reflect|translate|vertex)\b/i.test(pt) && a.length === 1) W = { p: a }; }
    if (W) { const { X, Y } = G, u = Math.max(Math.min(X.k, -Y.k), G.h * .8), xy = p => [f1(X.o + p[0] * X.k), f1(Y.o + p[1] * Y.k)], all = [...(W.p || []).map(p => p.slice(1)), ...(W.l || []), ...(W.s || []).flat()];
      if (all.every(p => p[0] >= Math.min(0, X.lo) && p[0] <= X.hi && p[1] >= Math.min(0, Y.lo) && p[1] <= Y.hi)) {
        const w = f1(Math.max(1.6, u * .1)); let o = '';
        (W.s || []).forEach(S => { o += `<polygon points="${S.map(p => xy(p).join()).join(' ')}" fill="${RED}" fill-opacity=".14" stroke="${RED}" stroke-width="${w}" stroke-linejoin="round"/>`; });
        if (W.l) o += `<polyline points="${W.l.map(p => xy(p).join()).join(' ')}" fill="none" stroke="${RED}" stroke-width="${w}" stroke-linejoin="round"/>`;
        (W.p || []).forEach(p => { const [x, y] = xy(p.slice(1)); o += `<circle cx="${x}" cy="${y}" r="${f1(Math.max(2.4, u * .17))}" fill="${RED}"/>`; if (p[0]) o += `<text x="${f1(x + u * .28)}" y="${f1(y - u * .25)}" font-family="Andika, Lexend, Arial, sans-serif" font-weight="700" font-size="${f1(Math.max(9, u * .62))}" fill="${RED}">${p[0]}</text>`; });
        out.push([-1 - G.si, `<g class="kf" ${N}>${o}</g>`]); W.ok = 1; }
      else W = { bad: all }; }
    if (!out.length) left = 1; G = W;
  }
  return { d: out, left, grid, g: G, clocks: clocks.map(k => k.hands), times: D };
};
