/* What a finished answer key shows for each problem of a page (Ana, 29 Dec 2026: "Fill the boxes on the paper keys, so a key
   looks like a finished student page"). Runs in a browser on a sheet.html, extra.html or assessment -key.html, after
   lessons/player/magic.js: the values come first from the same solver as Show answer in the lessons (AwsajMagic.solve).
   This file adds what paper pictures need: boxes with no mark, stacked fractions in reading order, one number over several
   digit boxes, number sentences drawn in the picture, and lettered choices.
   Nothing is guessed: a problem's picture is filled whole or not at all, and a drawn number sentence must be true.
     window.keyFill() -> [{ q, i, pt, ans, sig, b: [[box, value]], c: [[shape, value]], r: [choice], open: [empty shapes] , bad }]
   shape: its place among every rect and circle of the problem's pictures; box: among its .box; choice: among CH. */
(function () {
  'use strict';
  const M = window.AwsajMagic, CH = '.choices .ch, .pick, .lch .lc, .frame span[style*="border:1px solid #8a939d"], .frame span[style*="border:1px solid #7a8794"]';
  const flat = t => String(t || '').replace(/[−–]/g, '-').replace(/\u00a0/g, ' ').replace(/\s+/g, ' ').trim();
  const NAMES = ['half', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh', 'twelfth'];
  const fracWords = t => flat(t).replace(/(\d+) (hal(?:f|ves)|thirds?|fourths?|quarters?|fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?|twelfths?|hundredths?)\b/gi, (x, a, w) => {
    w = w.toLowerCase().replace(/s$/, '').replace('halve', 'half').replace('quarter', 'fourth'); return a + '/' + (w === 'hundredth' ? 100 : NAMES.indexOf(w) + 2); });
  const bare = t => flat(t).replace(/\([^()]*[a-z=][^()]*\)/gi, ' ').replace(/[“"][^”"]*[”"]/g, ' ').replace(/\s+/g, ' ').trim();
  const hash = s => { let h = 5381; for (let i = 0; i < s.length; i++) h = (Math.imul(h, 33) ^ s.charCodeAt(i)) >>> 0; return h.toString(36); };

  // ---- a number sentence worked out exactly: "7/9-5/9=2/9", "1 3/4", "3,000"
  const g = (a, b) => b ? g(b, a % b) : Math.abs(a) || 1;
  const F = (n, d) => { const k = g(n, d) * (d < 0 ? -1 : 1); return [n / k, d / k]; };
  function value(s) {
    const T = flat(s).replace(/,(?=\d{3})/g, '').match(/\d+ \d+\/\d+|\d+\/\d+|\d+\.\d+|\.\d+|\d+|[-+×÷()]|\S/g); if (!T) return null; let i = 0;
    const atom = () => { const t = T[i++]; if (t === '(') { const v = sum(); return T[i++] === ')' ? v : null; }
      if (!t || !/\d/.test(t)) return null; let m;
      if ((m = /^(\d+) (\d+)\/(\d+)$/.exec(t))) return +m[3] ? F(m[1] * m[3] + +m[2], +m[3]) : null;
      if ((m = /^(\d+)\/(\d+)$/.exec(t))) return +m[2] ? F(+m[1], +m[2]) : null;
      const p = (t.split('.')[1] || '').length; return F(Math.round(+t * 10 ** p), 10 ** p); };
    const prod = () => { let a = atom(); while (a && /^[×÷]$/.test(T[i] || '')) { const o = T[i++], b = atom(); if (!b || (o === '÷' && !b[0])) return null; a = o === '×' ? F(a[0] * b[0], a[1] * b[1]) : F(a[0] * b[1], a[1] * b[0]); } return a; };
    const sum = () => { let a = prod(); while (a && /^[-+]$/.test(T[i] || '')) { const o = T[i++], b = prod(); if (!b) return null; a = F(a[0] * b[1] + (o === '+' ? 1 : -1) * b[0] * a[1], a[1] * b[1]); } return a; };
    const v = sum(); return i === T.length ? v : null;
  }
  // true, false, or null: no number sentence that can be worked out
  function holds(line) {
    const P = flat(line).split(/([=<>])/); if (P.length < 3) return null;
    const V = P.filter((x, i) => i % 2 === 0).map(value); if (V.some(v => !v)) return null;
    return V.slice(1).every((v, i) => { const d = V[i][0] * v[1] - v[0] * V[i][1], o = P[i * 2 + 1]; return o === '=' ? d === 0 : o === '<' ? d < 0 : d > 0; });
  }

  // ---- the empty answer boxes of a picture
  const LIGHT = /^(white|#fff|#ffffff|#fefefe|#fff3b0|#fffbe6|#fffdf3|#fffdf5|#fffef5|#fffde7|#fff8e1|#fff9e6|#fffef7|none|transparent)$/i;
  function drawn(cell) {
    const shapes = [...cell.querySelectorAll('svg rect, svg circle')], box = new Map(), R = e => { if (!box.has(e)) box.set(e, e.getBoundingClientRect()); return box.get(e); };
    const all = [...cell.querySelectorAll('svg rect, svg circle, svg ellipse, svg path, svg polygon, svg polyline, svg text, svg line, svg image, svg use')].filter(e => !e.closest('defs, clipPath, mask, pattern, marker, symbol'));
    const texts = all.filter(e => e.tagName === 'text' && e.textContent.trim() && e.textContent.trim() !== '?');
    const at = (r, q) => { const x = q.left + q.width / 2, y = q.top + q.height / 2; return x > r.left + 1 && x < r.right - 1 && y > r.top + 1 && y < r.bottom - 1; };
    const light = e => LIGHT.test(e.getAttribute('fill') || (e.closest('g[fill]') || { getAttribute: () => '' }).getAttribute('fill') || 'black');
    const cand = shapes.filter(e => {
      if (e.hasAttribute('data-an')) return false;      // it holds its own answer: player/sheetkey.js fills it
      if (e.closest('defs, clipPath, mask, pattern, marker, symbol') || e.getAttribute('data-cell') === '0' || e.getAttribute('opacity') === '0' || !light(e)) return false;
      if ((e.getAttribute('stroke') || (e.closest('g[stroke]') ? 'x' : 'none')) === 'none') return false;
      const r = R(e); if (r.width < 13 || r.height < 13 || r.width / r.height > 6 || r.height / r.width > 2.6) return false;
      return !texts.some(t => at(r, R(t)));
    });
    // a frame round other things is no answer box; a lone "?" may stand in one
    const out = cand.filter(e => { const r = R(e); return !all.some(o => o !== e && !(o.tagName === 'text') && !(light(o) && /^(rect|circle)$/.test(o.tagName) && !cand.includes(o)) && at(r, R(o)) && R(o).width * R(o).height < r.width * r.height * .95 &&
      !(o.tagName === 'line' && /dash/.test(o.outerHTML))); });
    // cells that touch and hold no words or numbers at all are a bar, a ten frame or a grid to color, not answer boxes
    const rects = shapes.filter(e => e.tagName === 'rect' && !e.closest('defs, clipPath, mask, pattern') && R(e).width > 5), near = (a, b) => a < b + 3 && b < a + 3;
    const touch = (p, q) => { const a = R(p), b = R(q); return (near(a.top, b.top) && near(a.bottom, b.bottom) && (near(a.right, b.left) || near(b.right, a.left))) || (near(a.left, b.left) && near(a.right, b.right) && (near(a.bottom, b.top) || near(b.bottom, a.top))); };
    const isBar = new Map(), words = e => texts.some(t => at(R(e), R(t)));
    out.filter(e => e.tagName === 'rect').forEach(e => { if (isBar.has(e)) return; const G = [e]; for (let i = 0; i < G.length; i++) rects.forEach(x => { if (!G.includes(x) && touch(G[i], x)) G.push(x); });
      const bar = G.length > 1 && !G.some(words); G.forEach(x => isBar.set(x, bar)); });
    // a column method: the cells under the line are for the answer; an empty cell in a row of printed digits is only the grid
    const place = texts.filter(t => /^(O|T|H|Th|TTh|HTh)$/.test(t.textContent.trim())).length > 1, digits = texts.filter(t => /^\d$/.test(t.textContent.trim())).map(R);
    const grid = e => place && e.tagName === 'rect' && digits.some(q => { const r = R(e), y = q.top + q.height / 2; return y > r.top && y < r.bottom && Math.min(Math.abs(q.left - r.right), Math.abs(r.left - q.right)) < r.width * 2.5; });
    const mark = e => { const v = e.closest('svg'); return v.querySelector('[data-cell="1"]') ? e.getAttribute('data-cell') === '1' : !(e.tagName === 'circle' && R(e).width < 24) && !grid(e) && (place || !isBar.get(e)); };
    return { shapes, slots: out.filter(mark), texts, R, place };
  }
  // the picture's lines as they are read: words, boxes, and fractions (a box or number over another with a bar between them)
  function lines(D) {
    const it = [...D.texts.map(e => ({ t: e.textContent.trim(), r: D.R(e) })), ...D.slots.map(e => ({ s: e, r: D.R(e) }))].filter(x => x.r.width);
    const bars = [...new Set(D.shapes.concat(D.texts).map(e => e.ownerSVGElement))].flatMap(v => [...v.querySelectorAll('line, rect')]).map(e => e.getBoundingClientRect()).filter(r => r.height < 6 && r.width > 8 && r.width < 160);
    const used = new Set(), items = [];
    for (const b of bars) {
      const x = b.left + b.width / 2, near = (up) => it.filter(k => !used.has(k) && (k.s || /^\d[\d,]*$/.test(k.t)) && Math.abs(k.r.left + k.r.width / 2 - x) < b.width * .3 && k.r.width < b.width * 1.25 && (up ? k.r.bottom <= b.top + k.r.height * .35 && b.top - k.r.bottom < k.r.height * .8 : k.r.top >= b.bottom - k.r.height * .35 && k.r.top - b.bottom < k.r.height * .8))
        .sort((p, q) => up ? q.r.bottom - p.r.bottom : p.r.top - q.r.top)[0];
      const n = near(true), d = near(false); if (!n || !d) continue;
      if (Math.max(n.r.width, d.r.width) < b.width * .3 && !n.s && !d.s) continue;
      used.add(n); used.add(d); items.push({ f: [n, d], r: { left: Math.min(b.left, n.r.left), right: Math.max(b.right, n.r.right), top: n.r.top, bottom: d.r.bottom, bar: b.top } });
    }
    it.forEach(k => { if (!used.has(k)) items.push(k); });
    const mid = k => k.r.bar != null ? k.r.bar : (k.r.top + k.r.bottom) / 2, rows = [];
    items.sort((a, b) => mid(a) - mid(b)).forEach(k => { const h = k.r.bottom - k.r.top, w = rows.find(w => Math.abs(w.y - mid(k)) < Math.max(5, Math.min(w.h, h) * .45)); if (w) { w.k.push(k); } else rows.push({ y: mid(k), h, k: [k] }); });
    rows.forEach(w => w.k.sort((a, b) => a.r.left - b.r.left)); return rows.map(w => w.k);
  }
  // boxes side by side, the same size, touching or nearly: the digits of one number
  function runs(slots, R) {
    const left = slots.slice(), out = [];
    while (left.length) {
      const run = [left.shift()];
      for (;;) { const a = R(run[run.length - 1]), k = left.findIndex(e => { const b = R(e); return e.tagName === 'rect' && run[0].tagName === 'rect' && Math.abs(a.top - b.top) < 2 && Math.abs(a.width - b.width) < 2 && Math.abs(a.height - b.height) < 2 && b.left > a.left && b.left - a.right < a.width * .5; }); if (k < 0) break; run.push(left.splice(k, 1)[0]); }
      out.push(run);
    }
    return out;
  }
  const order = (S, R) => S.slice().sort((a, b) => { const p = R(a), q = R(b); return Math.abs(p.top - q.top) > Math.min(p.height, q.height) * .55 ? p.top - q.top : p.left - q.left; });
  const nums = s => flat(s).match(/\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?/g) || [];

  const pt = cell => ((cell.querySelector('.prompt, .qtxt') || {}).textContent || '').trim();
  // the numbers of a track or number line go up all the way, or down all the way, with the ones already printed
  const climbs = (rows, vals, cell) => /part-whole/i.test(pt(cell)) || rows.every(w => {
    if (w.some(k => k.s && k.s.tagName === 'circle')) return true;      // a part-whole model
    const V = w.map(k => { const g = x => x.s ? vals.get(x.s) : x.t; const t = k.f ? g(k.f[0]) + '/' + g(k.f[1]) : g(k); return { t: flat(t), own: k.f ? k.f.some(x => x.s) : !!k.s }; });
    if (!V.every(x => /^-?\d[\d,]*(\.\d+)?$|^\d+\/\d+$/.test(x.t))) return true;
    const N = V.map(x => { const v = value(x.t.replace(/^-/, '')); return v ? v[0] / v[1] * (x.t[0] === '-' ? -1 : 1) : NaN; }), P = N.filter((x, i) => !V[i].own), up = a => a.every((x, i) => !i || x > a[i - 1]), dn = a => a.every((x, i) => !i || x < a[i - 1]);
    return P.length < 2 || !(up(P) || dn(P)) || (up(P) ? up(N) : dn(N)); });
  function picture(cell, ans, D) {
    const vals = new Map(), S = D.slots; if (!S.length || !ans) return vals;
    const rows = lines(D), A = [...new Set([fracWords(bare(ans)), fracWords(ans)])];
    const seq = rows.flatMap(w => w.flatMap(k => k.f ? k.f.filter(x => x.s).map(x => x.s) : k.s ? [k.s] : []));
    if (seq.length !== S.length) return vals;
    const put = (L, v) => L.forEach((s, i) => vals.set(s, v[i]));
    // a circle between two numbers holds a sign
    const sign = new Set(); if (/[<>]|(^|[^a-z])=/.test(ans)) rows.forEach(w => w.forEach((k, i) => { const a = w[i - 1], b = w[i + 1], d = x => x && (x.f || /\d$|^\d/.test(x.t || '')); if (k.s && k.s.tagName === 'circle' && d(a) && d(b)) sign.add(k.s); }));
    const word = (k, val) => k.f ? word(k.f[0], val) + '/' + word(k.f[1], val) : k.s ? (val ? val.get(k.s) : sign.has(k.s) ? '◯' : '□') : flat(k.t).replace(/^(\d+\)|[A-Z]:|\d\.)\s*/, '');
    const read = (w, val) => w.map((k, i) => (!val && i && k.s && w[i - 1].s ? '¦ ' : '') + word(k, val)).join(' ');
    const check = () => rows.every(w => !w.some(k => k.s || k.f) || holds(read(w, vals)) !== false);
    // 1. each line that holds boxes, as it stands in the answer
    const esc = t => t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const need = rows.filter(w => w.some(k => k.s || (k.f && k.f.some(x => x.s))));
    const N = '(\\d[\\d,]*(?:\\.\\d+)?)';
    for (const a of A) {
      vals.clear(); let ok = true;
      for (const w of need) {
        const t = read(w), L = w.flatMap(k => k.f ? k.f.filter(x => x.s).map(x => x.s) : k.s ? [k.s] : []);
        const got = new Set(), eq = t.split('='), k0 = eq.findIndex(x => /[□◯]/.test(x));
        for (const p of [t, ...(eq.length > 1 && k0 > 0 ? [eq.slice(k0).join('=').trim()] : [])]) {
          if (got.size || /^[□¦ ]+$/.test(p) && w.length > 1) continue;
          if (p === '□' && nums(a).length !== 1) continue;
          const part = esc(p).replace(/([\d□]) (?=[\d□]+\/)/g, '$1\\s+').replace(/(\d) (?=□)/g, '$1[\\s,;·]+').replace(/ /g, '[\\s,;·]*').replace(/¦/g, '[^\\d]{1,12}?').replace(/□/g, N).replace(/◯/g, '([<>=])');
          const re = new RegExp('(?:^|[^\\d/.])' + part + '(?![\\d/])', 'gi'); let m; while ((m = re.exec(a))) got.add(JSON.stringify(m.slice(1, L.length + 1).map(x => x.replace(/,$/, ''))));
        }
        if (got.size !== 1 && L.length === 1 && w.some(k => k.s) && /^[^=]*[-+×÷][^=]*= □/.test(t)) {      // a step that can only be worked out: "6 × 2 = [ ]"
          const v = value(t.split('=')[0].replace(/^[A-Za-z :]+/, '')); if (v && v[1] === 1) { got.clear(); got.add(JSON.stringify([v[0].toLocaleString('en-US').replace(/^(\d),(\d{3})$/, /\d,\d{3}/.test(ans + pt(cell)) ? '$1,$2' : '$1$2')])); }
        }
        if (got.size !== 1) { ok = false; break; }
        put(L, JSON.parse([...got][0]));
      }
      if (ok && vals.size === S.length && check() && climbs(rows, vals, cell)) { vals.by = need.some(w => /^[□¦ ]+$/.test(read(w)) || !/\d/.test(read(w).replace(/[□¦]/g, ''))) ? 'alone' : 'line'; return vals; }
    }
    vals.clear();
    // 2. as many numbers in the answer as boxes, in reading order
    const fr = s => { const o = []; s.replace(/(\d[\d,]*(?:\.\d+)?)(?:\s*\/\s*(\d+))?/g, (x, p, q) => { o.push(p.replace(/,$/, '')); if (q) o.push(q); }); return o; };
    for (const a of A) { let n = fr(a); if (/(^|[,;·] |and )-\d/.test(flat(ans)) && !/[a-z]{4}|=|[-+] to|\d - /i.test(flat(ans).split(' · ')[0])) n = flat(ans).split(' · ')[0].match(/-?\d[\d.]*/g).map(x => x.replace('-', '−'));
      if (n.length === S.length && !sign.size && (a.match(/[a-z]{3,}/gi) || []).length <= n.length + 1) { put(seq, n); if (!climbs(rows, vals, cell)) { put(seq, /\//.test(a) ? n.map((x, i) => n[n.length - 2 - i + 2 * (i % 2)]) : n.slice().reverse()); if (!climbs(rows, vals, cell)) { vals.clear(); continue; } } if (check()) { vals.by = rows.every(w => !w.some(k => k.s || k.f) || holds(read(w, vals)) === true) ? 'true' : 'order'; return vals; } vals.clear(); } }
    // 3. one number in each row of digit boxes
    const rn = runs(order(S, D.R), D.R);
    const place = D.place || D.texts.filter(t => /^(Ones|Tens)$/.test(t.textContent.trim())).length > 1;
    if (rn.some(x => x.length > 1)) for (const a of A) {
      const n = nums(a), eq = [...a.matchAll(/=\s*(\d[\d,]*)/g)].map(m => m[1].replace(/,$/, '')); for (const L of [n, eq, n.slice(-rn.length)]) {
        if (L.length !== rn.length || !L.every((v, i) => { const d = v.replace(/\D/g, '').length; return d === rn[i].length || (d < rn[i].length && place); })) continue;
        rn.forEach((x, i) => { const d = L[i].replace(/\D/g, ''); x.forEach((s, j) => vals.set(s, d[j - (x.length - d.length)] || '')); });
        if (!climbs(rows, vals, cell)) { vals.clear(); continue; }
        vals.by = 'digits'; return vals;
      }
    }
    // 4. a sign alone in its circle
    vals.clear(); if (S.length === 1 && sign.size) { const m = [...new Set(flat(ans).match(/[<>=]/g))]; if (m.length === 1) { vals.set(S[0], m[0]); vals.by = 'sign'; if (check()) return vals; } }
    return new Map();
  }

  // ---- lettered and boxed choices
  function rings(cell, ans, S) {
    const all = [...cell.querySelectorAll(CH)]; if (!all.length || !ans || /^\W*\w*\W*(cross out|order|sort|put)\b|\bcross out\b|, order\b/i.test(pt(cell))) return { all, right: [] };
    const norm = s => flat(s).toLowerCase().replace(/[’‘`]/g, "'").replace(/[.\s]+$/, ''), a = norm(ans), first = norm(ans.split(/(?:\.\s|\s·|;|:\s|\s\(|,\s(?=[a-z]))/i)[0]);
    const lc = all.filter(e => e.matches('.lc')).map(e => { const v = e.querySelector('.v') || e, c = v.cloneNode(true); c.querySelectorAll('.sfrac').forEach(f => f.replaceWith(' ' + (f.querySelector('.fn') || f).textContent + '/' + (f.querySelector('.fd') || f).textContent + ' ')); c.querySelectorAll('svg, style').forEach(x => x.remove()); return { e, L: ((e.querySelector('.L') || {}).textContent || '').trim(), v: norm(c.textContent) }; });
    if (!lc.length) {
      let q = S ? S.right.map(x => all.indexOf(x)) : [];
      const T = all.map(e => norm(e.textContent));
      // the same choices on each row ("True False / True False"): the answer gives one for each row, in order
      const per = T.findIndex((t, i) => i && T.length % i === 0 && T.every((x, j) => x === T[j % i])), rows = per > 0 ? T.length / per : 1;
      if (rows > 1) { const P = flat(ans).toLowerCase().split(/\s*[;·]\s*|,\s+|\.\s+/).map(p => T.slice(0, per).map((t, i) => [t.length, i, /[a-z]/.test(t) ? new RegExp('(^|[^a-z])' + t + '($|[^a-z])').test(p) : t === p.trim()]).filter(x => x[2]).sort((x, y) => y[0] - x[0])[0]).filter(Boolean);
        return { all, right: P.length >= rows ? P.slice(0, rows).map((x, i) => i * per + x[1]) : [] }; }
      const L = T.map(t => (/^([a-e])\)/.exec(t) || [])[1]);
      if (L.every(Boolean)) { const m = /^\s*([a-e]\)?(?:\s*(?:,|and)\s*(?:and\s+)?[a-e]\))*)/i.exec(ans.replace(/([a-e]\)) [\d,./]+(?= and|,|$)/gi, '$1')); if (m && /\)/.test(m[1])) { const k = m[1].toLowerCase().match(/[a-e](?=\))/g).filter((x, i, y) => y.indexOf(x) === i); q = k.map(x => L.indexOf(x)); } }
      else if (!q.length && new Set(T).size === T.length) { const k = T.map((t, i) => i).filter(i => /[a-z]{4}/.test(T[i]) && new RegExp('(^|[^a-z])' + T[i].replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![a-z])').test(first)); if (k.length === 1) q = k; }
      return { all, right: q.filter(i => i >= 0) };
    }
    const many = /\b(all|every|two|three|2|3|both)\b/i.test((cell.querySelector('.prompt, .qtxt') || {}).textContent || '');
    let r = lc.filter(x => x.v && (x.v === a || x.v === first));
    if (!r.length || many) { const L = flat(ans).match(/^([A-F](?:\s*(?:,|and|·|&)\s*(?:and\s+)?[A-F])*)(?! ?[a-z])/); if (L && !lc.some(x => x.v === norm(L[1]))) { const k = L[1].match(/[A-F]/g); const q = lc.filter(x => k.includes(x.L)); if (q.length === k.length) r = q; } }
    if (!r.length) { const p = a.split(/\s*(?:,(?!\d{3})|·|;|\band\b)\s*/).map(norm); const q = lc.filter(x => x.v && p.includes(x.v)); if (q.length && (many || q.length === 1)) r = q; }
    if (!r.length) { const q = lc.filter(x => x.v && new RegExp('^' + x.v.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![a-z0-9/]|[.,]\\d)').test(a)); if (q.length === 1) r = q; }
    const LL = flat(ans).match(/^([A-F](?:\s*(?:,|and|·|&)\s*(?:and\s+)?[A-F])+)(?![a-z])/), parts = bare(ans).split(/[.;:]\s/)[0].split(/\s*(?:,(?!\d{3})|·|;|\band\b)\s*/).filter(Boolean);
    if (LL) { const k = LL[1].match(/[A-F]/g), q = lc.filter(x => k.includes(x.L)); r = q.length === new Set(k).size ? q : []; }
    else if (many && r.length !== parts.length && !(r.length === 1 && r[0].v === first)) r = [];
    else if (!many && r.length > 1) r = [];
    if (r.length > 1 && !many && new Set(r.map(x => x.v)).size === 1) r = [];
    return { all, right: r.map(x => all.indexOf(x.e)) };
  }

  // "Circle all ..." (or "Circle the multiples of 10"): every choice the answer names, by its letter ("a), b) and d)") or by its words; null when the answer doesn't name 2 or more
  function named(q, ans, texts) {
    const norm = s => flat(s).toLowerCase().replace(/[’‘`]/g, "'").replace(/^[a-h]\) ?/, '').replace(/[.\s]+$/, ''), T = texts.map(norm), a = flat(ans).toLowerCase().replace(/[’‘`]/g, "'");
    if (T.length < 2 || T.some((t, i) => !t || T.indexOf(t) !== i) || /\b(order|sort|cross out|match)\b/i.test(q)) return null;
    const open = a.replace(/\([^()]*\)/g, m => T.some(t => t.includes(m)) ? m : ' '), first = open.split(/\.\s+(?=[a-z\d(])/)[0], L = [...first.matchAll(/(?:^|[ ,(])([a-h])\)/g)].map(m => m[1].charCodeAt(0) - 97).filter((x, i, y) => x < T.length && y.indexOf(x) === i);
    if (L.length && /^[a-h]\)/.test(a)) return L.sort((x, y) => x - y);
    if (T.length < 3 || !/\b(all|every|both|them|two|three|\d facts)\b|\b(circle|ring|check|tick|color) (the |all )?([a-z\d-]+ )*?(?!this|is|has|less|does)[a-z]+s\b|\bwhich ([a-z-]+ )?([a-z]+s|ones) (are|have|round|will|could)\b/i.test(q)) return null;
    const hits = s => { const H = []; T.map((t, i) => [t, i]).sort((x, y) => y[0].length - x[0].length).forEach(([t, i]) => { const re = new RegExp('(^|[^\\w/.])' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![\\w/%°]|[.,:]\\d| ?\\/)', 'g'); let n = 0; s = s.replace(re, (m, p) => { n++; return p + '\u0001'; }); if (n) H.push(i); }); return H.sort((x, y) => x - y); };
    const h = hits(first); if (h.length > 1) return h;
    const all = hits(open.split(/\bnot\b/)[0]); return all.length > 1 && all.length < T.length ? all : null;
  }
  const says = e => { const c = e.cloneNode(true); c.querySelectorAll('svg, style, .L').forEach(x => x.remove()); c.querySelectorAll('.sfrac').forEach(f => f.replaceWith(' ' + (f.querySelector('.fn') || f).textContent + '/' + (f.querySelector('.fd') || f).textContent + ' ')); return c.textContent; };

  // "(−3, 2)": the solver reads 3 and 2, so the minus goes back in. When the numbers don't follow the answer in order, the box stays empty.
  const signs = (o, bx, ans) => {
    if (!o.b.length || !/(^|[(,;·:→]|and|to|or|is)\s*[−-]\d/.test(ans)) return;
    const tok = a => [...a.matchAll(/([−-])?(\d[\d,]*(?:\.\d+)?)/g)].map(m => [m[2].replace(/,$/, ''), m[1] && !/[\w)°?]\s*$/.test(a.slice(0, m.index).replace(/\b(and|to|or|is) $/, '')) ? '−' : '']);
    const T = tok(ans.split(/\. (?=[A-Z(])/)[0]), all = tok(ans);
    if (!all.some(t => t[1])) return;
    const E = bx.map((b, k) => k).filter(k => !bx[k].textContent.replace(/[,.:\s]/g, '')), was = o.b.map(x => x[0] + ':' + x[1]).join(' '), have = new Map(o.b.map(x => [x[0], x]));
    if (E.length === T.length && o.b.every(x => /^[−-]?\d/.test(x[1]))) { o.b = E.map((k, i) => { const v = T[i][1] + T[i][0], d = bx[k].dataset.an; return [k, v, d === v ? 1 : 0]; }); delete o.bopen; }
    else o.b = o.b.filter(x => { if (x[2] || !/^\d/.test(x[1])) return true; const m = all.filter(t => t[0] === x[1]); if (m.some(t => !t[1])) return true;
      if (m.length) { x[1] = '−' + x[1]; return true; } (o.bopen = o.bopen || []).push(x[0]); return false; });
    const now = o.b.map(x => x[0] + ':' + x[1]).join(' '); if (now !== was) o.sg = [was, now, E.length, E.map(k => bx[k].dataset.an || '_').join(' ')];
  };
  window.keyFill = function () {
    const K = document.getElementById('aw-key'), Q = K ? JSON.parse(K.textContent).q : {}, out = [];
    [...document.querySelectorAll('[data-q]')].forEach((cell, i) => {
      if (cell.parentElement.closest('[data-q]')) return;
      const kn = cell.querySelector('.knote'), q = cell.dataset.q, ans = (kn ? kn.textContent.replace(/^\s*Answer:\s*/, '') : Q[q] || '').trim(), pt = ((cell.querySelector('.prompt, .qtxt') || {}).textContent || '').trim();
      if (kn) kn.remove();
      const bx = [...cell.querySelectorAll('.box')].filter(b => !b.parentNode.closest('.box')), empty = b => !b.textContent.replace(/[,.:\s]/g, '');
      const D = drawn(cell), o = { q, i, pt, ans, b: [], c: [], r: [], open: [] };
      o.sig = hash([pt, ans, bx.length, D.shapes.length, D.texts.map(t => t.textContent.trim()).join('|')].join('#'));
      const S = ans ? M.solve(cell, ans, true) : null;
      if (ans) {
        bx.forEach((b, k) => { if (empty(b)) { const v = S.vals.get(b); if (v) o.b.push([k, String(v), b.dataset.an === String(v) ? 1 : 0]); else (o.bopen = o.bopen || []).push(k); } });
        // draw, color, match, build: a picture to work on, not boxes to write in
        if (/\b(draw|colou?r|shade|match|build|put|cut|trace|show|circle|sort|copy|cross out|tally marks|picture graph)\b/i.test(pt) && !/\b(write|complete the (?:sum|number|equation|sentence)|fill|find the (?!match)|convert)\b/i.test(pt) || /picture graph/i.test(pt)) D.slots = [];
        let P = D.slots.length ? picture(cell, ans, D) : new Map(), how = P.by || 'own';
        if (P.size !== D.slots.length || !D.slots.length) {      // the lessons' own solver: only when it fills every box it sees
          const c = S.cells, V = new Map(c.map(x => [x, String(S.vals.get(x) || '')]));
          const L = lines(D), F1 = L.some(w => w.some(k => k.f && k.f.some(x => x.s))), rd = k => k.f ? k.f.map(rd).join('/') : k.s ? V.get(k.s) || '' : k.t;
          const fine = c.length && c.every(x => D.slots.includes(x) && /^([\d,.:]+|[<>=+−×÷]|[A-H])$/.test(V.get(x)) && (D.place || !/\d/.test(V.get(x)) || nums(ans).concat((flat(ans).match(/\d+/g) || [])).includes(V.get(x))) && (D.place || nums(ans).includes(V.get(x)) || /\d\/\d|\D/.test(ans))) && !F1 && L.every(w => !w.some(k => k.s) || holds(w.map(rd).join(' ')) !== false);
          if (fine) { P = V; how = 'magic'; } else P = new Map();
        }
        // a place value chart takes one digit in each cell; on the lesson sheets (thousands, not all looked at) the solver's guess for a picture counts only when it is the whole answer
        const said = [...P.values()].join('').replace(/,/g, ''), sole = nums(ans).length === 1 && nums(ans)[0].replace(/,/g, '') === said;
        if (K && how === 'magic' && !sole || K && how !== 'line' && D.texts.filter(t => /^(O|T|H|Th|TTh|HTh|Ones|Tens|Hundreds|Tenths|Tth)$/.test(t.textContent.trim())).length > 1 && [...P].some(([e, v]) => v.length > 1 && e.tagName === 'rect') || K && how !== 'line' && /\be\.g\.|\bany\b/i.test(ans)) P = new Map();
        P.forEach((v, e) => { if (v !== '') o.c.push([D.shapes.indexOf(e), v]); }); if (P.size) o.how = how;
        if (!P.size) o.open = D.slots.map(e => D.shapes.indexOf(e));
        const R = rings(cell, ans, S); o.r = R.right; o.nr = R.all.length;
        const N = K && R.all.length ? named(says(cell.querySelector('.prompt, .qtxt') || cell), ans, R.all.map(says)) : null; if (N && N.length > 1) o.r = N;
      }
      // "17 ÷ 3 = [ ]" with 5 r 2 in the answer: the whole quotient; "A is a [ ]": the word without its letter
      o.b.forEach(x => { const r = document.createRange(); r.selectNodeContents(cell); r.setEndBefore(bx[x[0]]); const before = flat(r.toString()).slice(-40), after = flat((bx[x[0]].nextSibling || {}).textContent), m = /(?:(\d[\d,]*)|[a-z]) ÷ (\d+) =$/.exec(before);
        if (m) { const q = flat(ans).match(new RegExp((m[1] || '\\d[\\d,]*') + ' ÷ ' + m[2] + ' = (' + x[1] + ' r \\d+)')); if (q && !/^r/.test(after)) x[1] = q[1]; }
        const wd = /\bwords?:?$/i.test(before) && /[;·]\s*([a-z][a-z -]+)/i.exec(ans); if (wd && /^\d/.test(x[1])) x[1] = wd[1].trim();
        o.ctx = (o.ctx || []).concat(before.slice(-25) + '[' + x[1] + ']' + after.slice(0, 12));
        const l = /^([A-F]) [a-z]/.exec(x[1]); if (l && new RegExp(l[1] + ' is an? ?$').test(before + ' ')) x[1] = x[1].slice(2); });
      signs(o, bx, ans);
      if (K && bx.length === 1 && o.b.length === 1 && /find (all|both)|\ball the\b|which numbers|find all|what could/i.test(pt)) {      // "Find all": the 1 box takes the whole list
        const N = '(?:QR )?(?:\\d{1,3}(?:,\\d{3})+|\\d+(?:\\.\\d+)?)(?: ?(?:°|[a-z]{1,2}|votes|children|eggs|books|more|cups)\\b(?<!and|or))?', m = new RegExp(N + '(?:(?:, (?:and |or )?| and | or )' + N + ')+').exec(ans);
        if (m) o.b[0] = [0, m[0].replace(/QR |(?<=\d) (?!and|or)[a-z]+/g, ''), 0]; }
      if (K) o.b.forEach(x => { const m = /^(\d+)\/(\d+)$/.exec(x[1]) && new RegExp('(\\d+) ' + x[1].replace('/', '\\/') + '(?!\\d)').exec(ans); if (m && bx[x[0]].dataset.an !== x[1] && !/(^|[^\d ] ?)\d+\/\d+/.test(ans.slice(0, m.index)) && !/\d\s*$/.test((bx[x[0]].previousSibling || {}).textContent || '') && !bx.some((b, k) => k === x[0] - 1 && o.b.some(y => y[0] === k))) { x[1] = m[1] + ' ' + x[1]; x[2] = 0; }
        const u = flat((bx[x[0]].nextSibling || {}).textContent); if (/ (m²|ft²|cm²|m)$/.test(x[1]) && u.startsWith(x[1].split(' ').pop())) x[1] = x[1].replace(/ \S+$/, ''); });
      const TX = [...cell.querySelectorAll('svg text')], X = (window.KEY_FIXES || {})[o.sig];
      if (X && X.skip) { o.c = []; o.how = 'skip'; o.open = D.slots.map(e => D.shapes.indexOf(e)); }
      else if (X) { ['b', 'c', 'r', 'o'].forEach(k => { if (X[k]) o[k] = X[k]; }); o.how = 'table'; if (X.c) o.open = []; if (X.b && X.b.length) delete o.bopen; if (X.t) o.w = TX.map((t, i) => t.textContent.trim() === '?' ? i : -1).filter(i => i >= 0).map((i, k) => [i, X.t[k], 1]); }
      { const u = TX.findIndex(t => t.textContent.trim() === 'Rule:'), m = /^(?:Rule: )?((?:add|subtract|multiply by|divide by) [\d.,]*\d)/i.exec(ans); if (u >= 0 && m && !D.shapes.some(e => e.dataset.an === m[1])) o.w = [[u, m[1]]]; }      // not when the box of the rule holds its own answer: it printed twice
      // a "?" that stands in a box now filled goes
      const Z = o.c.map(([k]) => D.R(D.shapes[k])); TX.forEach((t, k) => { if (t.textContent.trim() !== '?') return; const b = D.R(t), x = b.left + b.width / 2, y = b.top + b.height / 2; if (Z.some(r => x > r.left && x < r.right && y > r.top && y < r.bottom)) (o.x = o.x || []).push(k); });
      if (cell.querySelector('.kc') || [...cell.querySelectorAll(CH)].some(e => /#?c62828|198, 40, 40/i.test(e.getAttribute('style') || ''))) { o.kc = 1; if (!X || !X.r) o.r = []; }
      if (window.AwsajKeyMark) { o.m = o.c.map(([k, v]) => [k, window.AwsajKeyMark(D.shapes[k], v)]).concat((o.o || []).map(k => [k, window.AwsajKeyMark(D.shapes[k], 'ring')])); }
      o.n = [bx.length, D.shapes.length, cell.querySelectorAll(CH).length, TX.length];
      o.ch = [...cell.querySelectorAll(CH)].map((e, i) => (o.r.includes(i) ? '*' : '') + flat(e.textContent).slice(0, 40));
      if (cell.querySelector('svg')) o.svg = 1;
      if (cell.querySelector('.c62828') || /c62828/i.test(cell.innerHTML)) o.red = 1;
      out.push(o);
    });
    return out;
  };

})();
