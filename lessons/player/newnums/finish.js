/* Show answer finishes the picture of a problem with new numbers too (newnums.js; the lesson's own problems have showpic.js).
   What is finished is drawn into the new picture straight away, as parts that show only with the answer:
     class "nqa" = shows with the answer      class "nq" = goes away with the answer (the ? of a bar)      (newnums.css)
   finish(D, p)  changes p.blocks; false = this picture can't be finished with these numbers (newnums.js then tries other numbers)
   leave(D)      true = Show answer would leave the picture unfinished whatever the numbers: the problem opens the window, as before */
(function (reg) { if (typeof module !== 'undefined' && module.exports) module.exports = reg; else reg(window.AwsajNewNums.core); })(function (C) {
  'use strict';
  const RED = '#C62828', num = s => /^-?\d[\d,]*(?:\.\d+)?$/.test(String(s).trim()) ? +String(s).replace(/,/g, '') : null, r1 = x => Math.round(x * 10) / 10, near = (a, b, e) => Math.abs(a - b) <= (e || 1);
  const words = h => String(h).replace(/<svg[\s\S]*<\/svg>/g, ' ').replace(/<[^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();

  /* every part of a picture, in the units of the outer picture (an inner <svg> has its own place and size) */
  function parts(svg) {
    const o = [], st = []; let m; const re = /<(\/?)([a-z]+)\b([^>]*?)(\/?)>([^<]*)/gi;
    while ((m = re.exec(svg))) {
      const [, end, tag, at, self, txt] = m, a = {}; at.replace(/([\w-]+)="([^"]*)"/g, (z, k, v) => { a[k] = v; }); const n = k => parseFloat(a[k]) || 0;
      if (tag === 'svg') { if (end) { st.pop(); continue; }
        const up = st[st.length - 1], vb = (a.viewBox || `0 0 ${n('width')} ${n('height')}`).split(/[\s,]+/).map(Number);
        if (!up) st.push({ x: 0, y: 0, k: 1, vb }); else { const w = n('width') || vb[2], k = Math.min(w / vb[2], (n('height') || vb[3]) / vb[3]); st.push({ x: up.x + up.k * (n('x') + (w - vb[2] * k) / 2) - vb[0] * k * up.k, y: up.y + up.k * n('y') - vb[1] * k * up.k, k: k * up.k }); }
        continue; }
      if (end) continue; const T = st[st.length - 1]; if (!T) continue; if (/transform/.test(at) && tag === 'g') return null;
      const X = v => T.x + T.k * v, Y = v => T.y + T.k * v, e = { tag, at: m.index, end: re.lastIndex, fill: a.fill, stroke: a.stroke, sw: n('stroke-width') * T.k, cell: a['data-cell'], box: st.length };
      if (tag === 'rect') Object.assign(e, { x: X(n('x')), y: Y(n('y')), w: n('width') * T.k, h: n('height') * T.k });
      else if (tag === 'circle') Object.assign(e, { x: X(n('cx')), y: Y(n('cy')), r: n('r') * T.k });
      else if (tag === 'line') Object.assign(e, { x: X(n('x1')), y: Y(n('y1')), x2: X(n('x2')), y2: Y(n('y2')) });
      else if (tag === 'text') Object.assign(e, { x: X(n('x')), y: Y(n('y')), size: n('font-size') * T.k, text: txt.trim() });
      else if (tag === 'path') Object.assign(e, { d: a.d, raw: T });
      else if (tag === 'polygon') { const q = (a.points || '').trim().split(/[\s,]+/).map(Number); Object.assign(e, { xs: q.filter((_, i) => i % 2 === 0).map(X), ys: q.filter((_, i) => i % 2).map(Y) }); }
      o.push(e);
    }
    return o;
  }
  const text = (x, y, s, size, fill, at) => `<text x="${r1(x)}" y="${r1(y)}" font-family="Andika, sans-serif" font-size="${r1(size)}" font-weight="700" fill="${fill || RED}" text-anchor="${at || 'middle'}" stroke="#fff" stroke-width="${r1(size / 6)}" paint-order="stroke">${s}</text>`;
  const dot = (x, y, r, f) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r)}" fill="${f}" stroke="#222" stroke-width="1.6"></circle>`;
  const ring = (x, y, rx, ry) => `<ellipse cx="${r1(x)}" cy="${r1(y)}" rx="${r1(rx)}" ry="${r1(ry)}" fill="none" stroke="${RED}" stroke-width="3"></ellipse>`;
  function jump(x1, x2, y, h, label, size) {
    const mx = (x1 + x2) / 2, a = Math.atan2(2 * h, x2 - mx), w = Math.max(9, Math.min(15, Math.abs(x2 - x1) * .3)), q = t => `${r1(x2 - w * Math.cos(a + t))},${r1(y - w * Math.sin(a + t))}`;
    return `<path d="M${r1(x1)},${r1(y)} Q${r1(mx)},${r1(y - 2 * h)} ${r1(x2 - w * .6 * Math.cos(a))},${r1(y - w * .6 * Math.sin(a))}" fill="none" stroke="${RED}" stroke-width="3"></path><polygon points="${r1(x2)},${r1(y)} ${q(.42)} ${q(-.42)}" fill="${RED}"></polygon>` + (label ? text(mx, y - h - size * .35, label, size) : '');
  }

  /* a number line or a strip of numbers: where each number is, and the height of the line */
  function lineOf(P) {
    const T = P.filter(e => e.tag === 'text' && num(e.text) != null), rows = {}; T.forEach(t => { const k = Object.keys(rows).find(k => near(+k, t.y, 2)) || t.y; (rows[k] = rows[k] || []).push(t); });
    const R = Object.values(rows).sort((a, b) => b.length - a.length)[0]; if (!R || R.length < 2) return null; R.sort((a, b) => a.x - b.x);
    const a = R[0], z = R[R.length - 1], v0 = num(a.text), k = (z.x - a.x) / (num(z.text) - v0); if (!(k > 0) || R.some(t => !near(a.x + (num(t.text) - v0) * k, t.x, 2.5))) return null;
    const L = P.filter(e => e.tag === 'line' && near(e.y, e.y2, .5) && Math.abs(e.x2 - e.x) >= (z.x - a.x) * .95 && e.y < a.y).sort((p, q) => q.y - p.y)[0], cell = P.find(e => e.tag === 'rect' && a.x > e.x && a.x < e.x + e.w && a.y > e.y && a.y < e.y + e.h && e.w < (z.x - a.x) * .5);
    if (!L && !cell) return null; const tick = L ? Math.max(0, ...P.filter(e => e.tag === 'line' && near(e.x, e.x2, .5) && e.y < L.y && e.y2 > L.y && e.y2 - e.y < 60).map(e => L.y - e.y)) : 0;
    return { px: v => a.x + (v - v0) * k, lo: v0, hi: num(z.text), k, top: L ? L.y - tick - 1 : cell.y - 1, size: a.size, ty: a.y, all: R };
  }
  const EQ = e => { const m = /^([\d,]+) ([+−]) ([\d,]+) = ([\d,]+)$/.exec(e) || (/^([\d,]+) = ([\d,]+) ([+−]) ([\d,]+)$/.exec(e) || []).reduce((o, x, i) => { if (i) o[[0, 4, 1, 2, 3][i]] = x; return o; }, []); return m && m[1] ? { a: num(m[1]), op: m[2], b: num(m[3]), c: num(m[4]) } : null; };

  const need = (P, L, h) => { P.grow = Math.max(P.grow || 0, h + 5 - L.top + P.Y0); };      // the picture gets this much more room above the line
  function jumps(P, p, prompt, big) {
    let E = (p.eqs || []).map(EQ); const L = lineOf(P); if (P.said) E = [P.said]; if (!L || !E.length || E.some(e => !e)) return null; let o = '';
    // an adding fact with its numbers the other way round (4 + 26 = 30) starts on the number that is on the line
    if (E.length === 1 && E[0].op === '+' && (E[0].a < L.lo || E[0].b > E[0].a && /missing|number line/i.test(prompt) && E[0].b >= L.lo)) [E[0].a, E[0].b] = [E[0].b, E[0].a];
    const on = v => v >= L.lo && v <= L.hi; if (E.some(e => !on(e.a) || !on(e.c)) || E.some((e, i) => i && e.a !== E[i - 1].c)) return null;
    const arcs = P.filter(e => e.tag === 'path' && /Q/.test(e.d) && e.stroke && e.fill === 'none').length, size = Math.min(26, Math.max(18, L.size * .8)), room = 72, above = e => e.y < L.top;
    // the jumps are drawn and named already; or they are drawn with an empty box on each one
    if (arcs && P.some(e => e.tag === 'text' && /^[+−-]\s?\d/.test(e.text) && above(e))) return '';
    const B = arcs ? P.filter(e => e.tag === 'rect' && above(e) && e.w > 14 && /^(?:white|#fff)$/i.test(e.fill)).sort((a, b) => a.x - b.x) : [];
    if (B.length) { const e = E[0], T = e.op === '+' ? Math.ceil(e.a / 10) * 10 : Math.floor(e.a / 10) * 10, v = [Math.abs(T - e.a), Math.abs(e.c - T)]; if (E.length !== 1 || B.length !== 2 || arcs !== 2 || !v[0] || !v[1] || v[0] + v[1] !== e.b) return null; if (e.op !== '+') v.reverse(); return B.map((b, i) => text(b.x + b.w / 2, b.y + b.h / 2 + b.h * .2, (e.op === '+' ? '+' : '−') + v[i], b.h * .56)).join(''); }
    for (const e of E) {
      const s = e.op === '+' ? 1 : -1;
      if (!big && E.length === 1 && e.b <= 12 && L.k >= 16) { const h = Math.min(L.k * .55, 34); need(P, L, h); for (let i = arcs; i < e.b; i++) o += jump(L.px(e.a + s * i), L.px(e.a + s * (i + 1)), L.top, h, '', size); }
      else { if (arcs) return null; const h = Math.max(14, Math.min(Math.abs(L.px(e.c) - L.px(e.a)) * .4, room - size)); need(P, L, h + size * 1.2); o += jump(L.px(e.a), L.px(e.c), L.top, h, (s > 0 ? '+' : '−') + C.fmt(e.b), size); }
    }
    if (/\b(?:Circle|Ring) (?:\d|the start)/.test(prompt)) o += ring(L.px(E[0].a), L.ty - L.size * .34, Math.max(L.size * .75, String(E[0].a).length * L.size * .42), L.size * .72);
    return o;
  }
  const fillOf = P => { const c = P.filter(e => e.tag === 'circle' && e.fill && !/none|white|#fff|#222|#f4f4f4/i.test(e.fill)); return c.length ? c[0].fill : '#d62828'; };
  // the boxes of the ten frames and five frames, frame by frame, and what is in each
  function frames(P) {
    const R = P.filter(e => e.tag === 'rect' && near(e.w, e.h, 1) && e.w > 15), w = R.length && R.map(e => e.w).sort((a, b) => R.filter(e => near(e.w, b, .6)).length - R.filter(e => near(e.w, a, .6)).length)[0], B = R.filter(e => near(e.w, w, .6)); if (!B.length || B.length % 5) return null;
    const cs = P.filter(e => e.tag === 'circle' && e.r > w * .2); B.forEach(b => { b.c = cs.find(c => c.x > b.x && c.x < b.x + b.w && c.y > b.y && c.y < b.y + b.h && !/^(?:white|#fff|none)$/.test(c.fill)); b.any = cs.some(c => c.x > b.x && c.x < b.x + b.w && c.y > b.y && c.y < b.y + b.h); });
    const F = []; B.forEach(b => { const f = F.find(f => f.some(q => near(Math.abs(q.x - b.x) + Math.abs(q.y - b.y), w, 1.5))); if (f) f.push(b); else F.push([b]); });
    F.forEach(f => f.sort((a, b) => near(a.y, b.y, 2) ? a.x - b.x : a.y - b.y)); if (F.some(f => f.length !== 10 && f.length !== 5)) return null;
    return { F, w, all: [].concat(...F) };
  }
  const into = (b, f, r) => dot(b.x + b.w / 2, b.y + b.h / 2, r || b.w * .37, f), sizeOf = f => (f.all.find(b => b.c) || { c: {} }).c.r;      // as big as the counters that are there
  const cross = q => { const r = q.r * .95, d = `M${r1(q.x - r)} ${r1(q.y - r)}L${r1(q.x + r)} ${r1(q.y + r)}M${r1(q.x + r)} ${r1(q.y - r)}L${r1(q.x - r)} ${r1(q.y + r)}`; return `<path d="${d}" fill="none" stroke="#fff" stroke-width="6"></path><path d="${d}" fill="none" stroke="${RED}" stroke-width="3"></path>`; };
  function fillFrames(P, p, prompt, type) {
    const f = frames(P); if (!f) return null; const has = f.all.filter(b => b.c).length, col = fillOf(P), other = has ? (/f2c300/i.test(col) ? '#d62828' : '#f2c300') : '#d62828', free = f.all.filter(b => !b.any);
    let need;
    if (type === 'pk_double' || type === 'multdiv_double' && f.F.length === 1) {
      if (f.F.length !== 1) return null; const [t, u] = [f.all.slice(0, 5), f.all.slice(5)], n = t.filter(b => b.c).length; if (!n || u.some((b, i) => b.c && i >= n)) return null; const blue = (u.find(b => b.c) || { c: { fill: '#2f8fd8' } }).c.fill;
      return u.filter((b, i) => i < n && !b.c).map(b => into(b, blue, sizeOf(f))).join('');
    }
    if (type === 'multdiv_double') { const full = f.F.filter(x => x.some(b => b.c)), empty = f.F.filter(x => !x.some(b => b.any)); if (full.length !== 1 || !empty.length || empty.length > 2) return null; const n = full[0].filter(b => b.c).length; return empty.map((x, i) => x.slice(0, n).map(b => into(b, i === empty.length - 1 ? '#f2c300' : col, sizeOf(f))).join('')).join(''); }
    if (type === 'addsub_tens' || type === 'addsub_objects') {
      const e = EQ((p.eqs || [])[0] || ''); if (!e || P.some(q => q.tag === 'path' || q.tag === 'line' || q.tag === 'circle' && q.r > 8 && /^(?:none|white|#fff)$/.test(q.fill || 'none'))) return ''; const t = EQ((/[\d,]+ [+−] [\d,]+/.exec(prompt) || [''])[0] + ' = 0') || e;
      if (t.op === '−') return has === t.a && t.b < t.a ? f.all.filter(b => b.c).slice(t.a - t.b).map(b => cross(b.c)).join('') : has === t.a - t.b ? '' : null;
      const all = e.op === '+' ? e.c : t.a + t.b; if (has === all || has !== e.a) return ''; return all - has <= free.length ? free.slice(0, all - has).map(b => into(b, other, sizeOf(f))).join('') : null;
    }
    if (/^addsub_/.test(type)) { const e = EQ((p.eqs || [])[0] || ''); if (!e || e.op !== '+' || has !== e.a && has !== e.b) return null; need = e.c - has; }
    else if (/fill the ten frame/.test(prompt)) need = free.length;
    else { const m = !/for each/.test(prompt) && /(?:show|make|Draw|Color) (\d+)/.exec(prompt) || /^(\d+)/.exec(String(p.answers[0])); if (!m) return null; const to = /(?:show|make) (\d+)/.exec(prompt); need = +(to || m)[1] - has; }
    if (!(need > 0) || need > free.length || f.all.some(b => b.any && !b.c)) return null; return free.slice(0, need).map(b => into(b, other, sizeOf(f))).join('');
  }
  // n things in a box, in even rows
  function grid(b, n, aspect, max) {
    let best = null; for (let c = 1; c <= n; c++) { const r = Math.ceil(n / c), s = Math.min(b.w / c, b.h / r / (aspect || 1), max || 1e9); if (!best || s > best.s + .01) best = { s, c, r }; }
    const h = best.s * (aspect || 1), y0 = b.y + (b.h - best.r * h) / 2, o = []; for (let i = 0; i < n; i++) { const row = Math.floor(i / best.c), in_ = Math.min(best.c, n - row * best.c); o.push([b.x + (b.w - in_ * best.s) / 2 + (i % best.c) * best.s, y0 + row * h, best.s, h]); } return o;
  }
  // the equal parts that hold nothing yet: the number in each, or the counters shared out
  function shares(P, n, label, src) {
    const R = P.filter(e => (e.tag === 'rect' && e.w > 22 && e.h > 18 || e.tag === 'circle' && e.r > 20) && !/^(?:none|#222)$/.test(e.fill)).map(e => e.tag === 'rect' ? e : { x: e.x - e.r * .68, y: e.y - e.r * .68, w: e.r * 1.36, h: e.r * 1.36, round: 1, e });
    const inn = (b, e) => e.x > b.x - 1 && e.x < b.x + b.w + 1 && e.y > b.y - 1 && e.y < b.y + b.h + 1, small = P.filter(e => e.tag === 'circle' && e.r <= 20 || e.tag === 'text'), empty = R.filter(b => !small.some(e => inn(b, e)));
    if (empty.length < 1 || empty.some(b => !near(b.w, empty[0].w, 1.5) || !near(b.h, empty[0].h, 1.5))) return null;
    const c = small.filter(e => e.tag === 'circle'), col = c.length ? c[0].fill : '#d62828', maxR = c.length ? Math.max(...c.map(e => e.r)) : 14;
    return { n: empty.length, svg: empty.map(b => label != null ? text(b.x + b.w / 2, b.y + b.h / 2 + Math.min(32, b.h * .6) * .35, label, Math.min(32, b.h * .6, b.w / String(label).length * 1.3)) : grid({ x: b.x + 5, y: b.y + 4, w: b.w - 10, h: b.h - 8 }, n, 1, maxR * 2.3).map(([x, y, s]) => dot(x + s / 2, y + s / 2, s * .42, col)).join('')).join('') };
  }
  function placeValue(P, v, counters) {
    const H = P.filter(e => e.tag === 'text' && /^(?:Hundreds|Tens|Ones)$/.test(e.text)); if (H.length < 2 || P.some(e => e.tag === 'circle')) return null;
    let o = ''; for (const h of H) {
      const u = { H: 100, T: 10, O: 1 }[h.text[0]], n = Math.floor(v / u) % 10, b = P.filter(e => e.tag === 'rect' && h.x > e.x && h.x < e.x + e.w && e.y > h.y - 2 && e.h > 60)[0]; if (!b) return null; if (!n) { o += text(b.x + b.w / 2, b.y + b.h / 2 + Math.min(80, b.h * .6) * .35, 0, Math.min(80, b.h * .6)); continue; }
      const box = { x: b.x + 8, y: b.y + 8, w: b.w - 16, h: b.h - 16 };
      if (counters) grid(box, n, 1, 46).forEach(([x, y, s]) => { o += dot(x + s / 2, y + s / 2, s * .44, { 100: '#3F9B3A', 10: '#F2A900', 1: '#E04A3A' }[u]) + `<text x="${r1(x + s / 2)}" y="${r1(y + s / 2 + s * .12)}" font-family="Andika, sans-serif" font-size="${r1(s * .34)}" font-weight="700" fill="${u === 10 ? '#222' : '#fff'}" text-anchor="middle">${u}</text>`; });
      else if (u === 100) grid(box, n, 1, 62).forEach(([x, y, s]) => { const q = s * .88, g = q / 10; let d = ''; for (let i = 1; i < 10; i++) d += `M${r1(x + i * g)} ${r1(y)}v${r1(q)}M${r1(x)} ${r1(y + i * g)}h${r1(q)}`; o += `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(q)}" height="${r1(q)}" fill="#8CC63F" stroke="#222" stroke-width="1.6"></rect><path d="${d}" fill="none" stroke="#3b6b1f" stroke-width=".7"></path>`; });
      else if (u === 10) { const h1 = Math.min(box.h, 150), w1 = Math.min(h1 / 10, box.w / n * .7), gap = Math.min(box.w / n, w1 * 2), x0 = box.x + (box.w - gap * n) / 2 + (gap - w1) / 2, y0 = box.y + (box.h - w1 * 10) / 2; for (let i = 0; i < n; i++) { let d = ''; for (let j = 1; j < 10; j++) d += `M${r1(x0 + i * gap)} ${r1(y0 + j * w1)}h${r1(w1)}`; o += `<rect x="${r1(x0 + i * gap)}" y="${r1(y0)}" width="${r1(w1)}" height="${r1(w1 * 10)}" fill="#F2C300" stroke="#222" stroke-width="1.6"></rect><path d="${d}" fill="none" stroke="#222" stroke-width="1"></path>`; } }
      else grid(box, n, 1, 26).forEach(([x, y, s]) => { o += `<rect x="${r1(x + s * .1)}" y="${r1(y + s * .1)}" width="${r1(s * .8)}" height="${r1(s * .8)}" fill="#D62828" stroke="#222" stroke-width="1.6"></rect>`; });
    } return o;
  }

    // an adding line of tens has its tens in bold: the bold goes to the tens of the new numbers too
  function boldTens(svg, P, own) {
    const W = e => /font-weight="(?:700|bold)"/.test(e), oP = own && parts(own), o = oP && lineOf(oP), n = lineOf(P); if (!o || !n) return svg;
    const b = o.all.filter(t => W(own.slice(t.at, t.end))); if (!b.length || b.length === o.all.length || b.some(t => num(t.text) % 10)) return svg;
    n.all.slice().sort((x, y) => y.at - x.at).forEach(t => { const g = svg.slice(t.at, t.end), z = g.replace(/ font-weight="[^"]*"/, '').replace('<text', num(t.text) % 10 ? '<text' : '<text font-weight="700"'); svg = svg.slice(0, t.at) + z + svg.slice(t.end); }); return svg;
  }
  // "Draw the jumps from 9 back to 5": the rings are on these 2 numbers
  function ringEnds(svg, P, prompt) {
    const m = /from (\d+) (?:back )?to (\d+)/.exec(prompt), L = m && lineOf(P); if (!L) return svg; const R = P.filter(e => e.tag === 'circle' && /^(?:none|transparent)$/.test(e.fill || 'none') && near(e.y, L.ty - L.size * .34, L.size)); if (R.length !== 2) return svg;
    const at = R.map(c => Math.round(L.lo + (c.x - L.px(L.lo)) / L.k)), want = [+m[1], +m[2]], off = at.findIndex(v => !want.includes(v)), free = want.find(v => !at.includes(v)); if (off < 0) return svg; if (free == null || R[off].box > 1) return null;
    const g = svg.slice(R[off].at, R[off].end); return svg.slice(0, R[off].at) + g.replace(/cx="[^"]*"/, `cx="${r1(L.px(free))}"`) + svg.slice(R[off].end);
  }

  /* what each picture still needs. null = can't, '' = nothing */
  const LINE = /^(?:addsub_(?:numberline|countback|fill|missing|tens|objects)|check_addsub|pk_counton)$/;
  function marksFor(D, p, P, prompt, boxes) {
    const t = D.at.type, one = boxes.length ? boxes[boxes.length - 1] : String(p.answers[0]), v1 = num(one) != null ? num(one) : num((/\d[\d,]*/.exec(p.answers[0]) || [''])[0]), L = lineOf(P);
    if (t === 'numberline' || t === 'fractions_dec_numline') {
      const A = P.filter(e => e.tag === 'polygon' && e.xs.length === 3 && !/^#222$/.test(e.fill) && Math.max(...e.ys) - Math.min(...e.ys) > 6), v = String(one); if (A.length !== 1 || !/^[\d,.]+$/.test(v) || P.some(e => e.tag === 'text' && /^[A-Z?]$/.test(e.text))) return '';
      const a = A[0], x = (Math.min(...a.xs) + Math.max(...a.xs)) / 2, Y = Math.min(...a.ys), T = P.filter(e => e.tag === 'text'), size = Math.min(26, (T[0] || { size: 24 }).size), W = P.W, w = size * .58 * v.length, right = x + 14 + w < W; if (T.some(e => near(e.x, x + (right ? 1 : -1) * w / 2, w) && near(e.y, Y, size))) return '';
      return text(right ? x + 14 : x - 14, Y + size * .1, v, size, RED, right ? 'start' : 'end');
    }
    if (t === 'pk_counton' && L === null) {      // an empty strip after the first number
      const B = P.filter(e => e.tag === 'rect'), T = P.filter(e => e.tag === 'text' && num(e.text) != null); if (T.length !== 1 || B.length < 2) return null; const e = EQ((p.eqs || [])[0] || ''); if (!e || num(T[0].text) !== e.a || B.length < e.b + 1) return null;
      return B.slice(1, e.b + 1).map((b, i) => text(b.x + b.w / 2, b.y + b.h / 2 + T[0].size * .35, e.a + i + 1, T[0].size)).join('');
    }
    if (LINE.test(t) && L) return jumps(P, p, prompt, t === 'addsub_fill' && p.eqs.length > 1);
    if (/^(?:addsub_missing|addsub_bond|pk_draw|pk_toframe|pk_double|multdiv_double|addsub_tens|addsub_objects)$/.test(t) && frames(P)) { if (/Half|Halve/.test(prompt)) { const s = shares(P, v1); return s && s.n === 2 ? s.svg : null; } return fillFrames(P, p, prompt, t); }
    if (t === 'pk_double') {      // 2 rows of 3 or 4 boxes
      const R = P.filter(e => e.tag === 'rect' && near(e.w, e.h, 1) && e.w > 15), y = [...new Set(R.map(e => r1(e.y)))].sort((a, b) => a - b), C2 = P.filter(e => e.tag === 'circle' && e.r > 8 && !/^(?:none|white|#fff|#222)$/.test(e.fill)), top = C2.filter(c => c.y < y[1]); if (y.length !== 2 || R.length > 8 || R.length % 2 || !/Draw the same/.test(prompt)) return '';
      return C2.length === top.length && top.length ? R.filter(e => r1(e.y) === y[1]).sort((a, b) => a.x - b.x).slice(0, top.length).map(b => into(b, '#2f8fd8', top[0].r)).join('') : null;
    }
    if (t === 'multdiv_compare') {      // the number in each part of the 2 bars
      const F = P.filter(e => e.tag === 'text').map(e => ({ e, m: /^([\d,]+) ÷ ([\d,]+)$/.exec(e.text) })).filter(q => q.m), R = P.filter(e => e.tag === 'rect' && e.w > 14 && e.h > 20); if (F.length !== 2 || !R.length || P.some(e => e.tag === 'text' && R.some(b => e.x > b.x && e.x < b.x + b.w && e.y > b.y && e.y < b.y + b.h))) return '';
      const S = F.map(q => R.filter(b => { const x = b.x + b.w / 2; return Math.abs(x - q.e.x) === Math.min(...F.map(z => Math.abs(x - z.e.x))); })), v = F.map(q => num(q.m[1]) / num(q.m[2])); if (S.some((b, i) => b.length !== num(F[i].m[2])) || v.some(x => x % 1)) return null;
      return S.map((B, i) => B.map(b => text(b.x + b.w / 2, b.y + b.h / 2 + Math.min(22, b.w * .6) * .35, v[i], Math.min(22, b.w * .6))).join('')).join('');
    }
    if (/^multdiv_(?:fact|groups)$/.test(t) && /(?:on each|in each) /.test(prompt)) {      // counters in columns: a ring around each group
      const d = /([\d,]+) ÷ ([\d,]+) = ([\d,]+)/.exec((p.eqs || []).join(' ')), c = P.filter(e => e.tag === 'circle'); if (d && c.length === num(d[1]) && c.length === P.length) {
        const X = [...new Set(c.map(e => r1(e.x)))], G = X.map(x => c.filter(e => r1(e.x) === x)); if (G.length !== num(d[3]) || G.some(g => g.length !== num(d[2]))) return null; const q = c[0].r + 3.5;
        return G.map(g => { const y = Math.min(...g.map(e => e.y)), z = Math.max(...g.map(e => e.y)); return `<rect x="${r1(g[0].x - q)}" y="${r1(y - q)}" width="${r1(2 * q)}" height="${r1(z - y + 2 * q)}" rx="${r1(q)}" fill="none" stroke="#2f6fd1" stroke-width="3"></rect>`; }).join('');
      }
    }
    if (t === 'multdiv_pkdraw' && /into (\d+) equal groups/.test(prompt)) { const s = shares(P, v1); return s && s.n === +/into (\d+)/.exec(prompt)[1] ? s.svg : null; }
    if (t === 'pk_drawpv') { const n = /show ([\d,]+)|Draw ([\d,]+)/.exec(prompt); return n && !/lines and dots/.test(prompt) ? placeValue(P, num(n[1] || n[2]), /counters/.test(prompt)) : null; }
    if (t === 'addsub_objects' && /Cross out|Take away/i.test(prompt)) {
      const e = EQ((p.eqs || [])[0] || ''), c = P.filter(e => e.tag === 'circle' && e.r > 8 && !/none|white|#fff/.test(e.fill)); if (!e || e.op !== '−' || c.length !== e.a || P.some(q => q.tag === 'line')) return '';
      return c.slice(e.a - e.b).map(cross).join('');
    }
    if (t === 'multdiv_dbl' && /half/i.test(prompt) || t === 'multdiv_double' && /half/i.test(prompt)) { const s = shares(P, v1); return s && s.n === 2 ? s.svg : null; }
    if (/^(?:fractions_of_amount|multdiv_share|multdiv_pkdraw|multdiv_story|times10|multdiv_fact)$/.test(t) && v1 > 0) {
      const dots = P.some(e => e.tag === 'circle' && e.r <= 20), s = shares(P, v1, /number in each/.test(prompt) || !dots && !P.some(e => e.tag === 'circle') ? one : null); if (!s) return ''; if (s.n < 2) return '';
      const u = /1\/(\d+) of ([\d,]+) = ([\d,]+)/.exec((p.eqs || []).join(' ')), d = /([\d,]+) ÷ ([\d,]+) = ([\d,]+)/.exec((p.eqs || []).join(' ')); if (u && t === 'fractions_of_amount' && +u[1] !== s.n && s.n !== +u[1] - 1) return null; if (u ? +u[1] !== s.n : d ? num(d[2]) !== s.n : true) return ''; return s.svg;
    }
    if (t === 'fractions_whole') {
      const s0 = P.filter(e => e.tag === 'circle').length, m = /1\/(\d+) of ([\d,]+) = ([\d,]+)/.exec((p.eqs || []).join(' ')); if (!m) return ''; const s = shares(P, num(m[3]), s0 ? null : m[3]); if (!s) return ''; return s.n === +m[1] - 1 ? s.svg : null;
    }
    if (t === 'pk_side') { const n = /does (\d+) go/.exec(prompt); if (!n || !L) return null; need(P, L, 28 + L.size * .8); const x = L.px(+n[1]); return `<line x1="${r1(x)}" y1="${r1(L.top - 20)}" x2="${r1(x)}" y2="${r1(L.top - 4)}" stroke="${RED}" stroke-width="3"></line><polygon points="${r1(x)},${r1(L.top + 4)} ${r1(x - 7)},${r1(L.top - 8)} ${r1(x + 7)},${r1(L.top - 8)}" fill="${RED}"></polygon>` + text(x, L.top - 26, n[1], L.size); }
    return '';
  }

  function finish(D, p) {
    const own = D.at.blocks.map(b => b.html), H = p.blocks.map((h, i) => h == null ? own[i] : h), prompt = words(H.join(' ')), boxes = [...H.join(' ').replace(/<svg[\s\S]*?<\/svg>/g, '').matchAll(/data-an="([^"]*)"/g)].map(m => m[1]);
    if (p.marks && (p.marks.pic || p.marks.own)) return true;      // own: the kit drew it itself (data.js)
    if (D.at.type === 'addsub_tiny' && /Check with/.test(prompt)) { const e = EQ((/[\d,]+ [+−] [\d,]+ = [\d,]+/.exec(prompt) || [''])[0]); if (e && (e.op === '+' ? e.a + e.b : e.a - e.b) !== e.c) return false; }      // the bar shows the 2 numbers that are added
    // a number sentence with its box filled in: what the jumps of a "Yes or No" problem show
    const said = D.at.type === 'check_addsub' ? [...words(H.slice(1).join(' ').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<span class="jbox" data-an="([^"]*)"[\s\S]*?<\/span><\/span><\/span>/g, '$1').replace(/<br>/g, ' ; ')).matchAll(/([\d,]+ [+−] [\d,]+ = [\d,]+)/g)].map(m => EQ(m[1])).filter(e => e && (e.op === '+' ? e.a + e.b : e.a - e.b) === e.c).pop() : null;
    for (let i = 0; i < H.length; i++) {
      if (/<template/.test(H[i])) { if (p.blocks[i] != null) { const w = /<svg\b[^>]*?viewBox="[\d.-]+ [\d.-]+ ([\d.]+)[^>]*? style="width: ([\d.]+)px/.exec(H[i]), k = w && w[2] / w[1]; if (k) p.blocks[i] = H[i].replace(/(<template>\s*<svg\b)([^>]*?)>/, (z, a, b) => { const v = /viewBox="[\d.-]+ [\d.-]+ ([\d.]+) ([\d.]+)/.exec(b); return v && !/ style=/.test(b) ? `${a}${b} style="width: ${r1(v[1] * k)}px; height: ${r1(v[2] * k)}px;">` : z; }); } continue; }      // both pictures get their size from the slide
      if (!/<svg/.test(H[i])) continue; const s = H[i].indexOf('<svg'), z = H[i].lastIndexOf('</svg>'); let svg = H[i].slice(s, z + 6), P = parts(svg); if (!P) continue; const own0 = (/<svg[\s\S]*<\/svg>/.exec(own[i]) || [''])[0], was = svg;
      svg = ringEnds(svg, P, prompt); if (svg == null) return false; P = parts(svg); if (own0) { svg = boldTens(svg, P, own0); P = parts(svg); } P.said = said;
      P.Y0 = +(/viewBox="[\d.-]+[\s,]+([\d.-]+)/.exec(svg) || [0, 0])[1]; P.W = +(/viewBox="[^"]*?([\d.]+) [\d.]+"/.exec(svg) || [0, 1e4])[1];
      const add = marksFor(D, p, P, prompt, boxes); if (add == null) return false; let out = add ? svg.slice(0, -6) + `<g class="nqa">${add}</g></svg>` : svg;
      // the ? of a bar becomes the number
      const Q = [...out.matchAll(/<text\b[^>]*>\?<\/text>/g)]; if (Q.length === 1 && !/^fractions_(?:addsub|times|sub|add)/.test(D.at.type)) {
        const others = P.filter(e => e.tag === 'text' && num(e.text) != null).map(e => num(e.text)), all = [...new Set(boxes.concat((p.answers.join(' ').match(/\d[\d,]*(?:\.\d+)?/g) || [])))].filter(b => num(b) != null), ok = all.length === 1 ? all : all.filter(b => others.some((x, j) => others.some((y, k) => k > j && (near(x + y, num(b), 1e-6) || near(Math.abs(x - y), num(b), 1e-6)))));
        const a0 = /^fractions_/.test(D.at.type) && p.answers.length === 1 ? num(String(p.answers[0]).replace(/<[^>]*>/g, '')) : null, n = a0 != null ? [a0] : [...new Set(ok.map(num))], big = /<tspan[^>]*>\.<\/tspan>/.exec(out); if (n.length === 1) { const v = big ? C.fmt(n[0]).replace('.', big[0]) : C.fmt(n[0]); out = out.replace(Q[0][0], Q[0][0].replace('<text', '<text class="nq"') + Q[0][0].replace('<text', '<text class="nqa"').replace(/ fill="[^"]*"/, '').replace('<text', `<text fill="${RED}"`).replace('>?<', `>${v}<`)); }
        else if (/^(?:wp_|addsub_)/.test(D.at.type)) return false;
      }
      if (P.grow > 1) out = out.replace(/^<svg\b[^>]*>/, g => g.replace(/ style="[^"]*"/, '').replace(/viewBox="([^"]*)"/, (z, v) => { v = v.split(/[\s,]+/).map(Number); return `viewBox="${v[0]} ${r1(v[1] - P.grow)} ${v[2]} ${r1(v[3] + P.grow)}"`; }).replace(/ height="([\d.]+)"/, (z, h) => ` height="${r1(+h + P.grow)}"`));
      if (out !== was) p.blocks[i] = H[i].slice(0, s) + out + H[i].slice(z + 6);
    }
    return true;
  }
  /* pictures that the teacher finishes by drawing, and that this file can't draw */
  const LEAVE = /^(?:pk_(?:match|circlen|pairs)|addsub_(?:nextten|add2x|sub2|add)|multdiv_doublefact)$/;
  function leave(D) {
    const pr = words(D.at.blocks.map(b => b.html).join(' ')), pic = D.at.blocks.some(b => /<svg/.test(b.html)); if (!pic) return false; const t = D.at.type;
    return LEAVE.test(t) || t === 'pk_draw' && !frames(parts(D.at.blocks.map(b => b.html).join(' ').replace(/^[\s\S]*?(<svg[\s\S]*<\/svg>)[\s\S]*$/, '$1')) || []) || t === 'pk_double' && /Draw \d+ more|same again|pot/.test(pr) || t === 'pk_parts' && /^\W*Draw|Draw the/.test(pr) || /^addsub_(?:tens|objects)$/.test(t) && /Use base/.test(pr) && /Hundreds|Tens|>T</.test(D.at.blocks.map(b => b.html).join(' ')) || t === 'fractions_grid' && /Draw lines/.test(pr) || /^multdiv_(?:fact|groups)$/.test(t) && /Make groups|Circle groups|Ring groups/i.test(pr) || t === 'tensones' && D.at.kind === 'cell' && /height="120" rx="3"/.test(D.at.blocks.map(b => b.html).join(' '));
  }
  C.finisher({ finish, leave, parts, lineOf, frames });
});
