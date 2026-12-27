/* Kit tool: objects (Picture counters). Key and set-up keys as before: { k: 'objects', kind, n, color, size: 'small' } or
   { k: 'objects', items: [{ kind, n, color, size }] } (kinds: apple, ball, car, teddy, star, flower, fish, cup, spoon, cube, sock, leaf).
   With no set-up: a small mixed set. The tray (top) holds only the problem's pictures.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a picture in the tray = put one on the mat; tap the dashed
   + in the tray = a new kind of picture in the tray; tap a picture on the mat = pick it (tap it again: unpick); drag a
   picture from the tray onto the mat = a new one there; drag a picture on the mat to move it (into a sorting hoop), drag it
   back to the tray or off the mat to take it away. Under the picture: the readings ("How many?", and each kind, or each
   hoop when the hoops are on: "?" until tapped), the picked kind's − / + (the last one added when nothing is picked), Line them up, and for a picked
   picture Make it small / Make it big (Small / Big). Behind the gear: Sorting hoops, Take them all away. Show steps: count each kind,
   then all of them. The mat is as tall as the tool's room allows. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const W = 800, TRAY = 116, TB = 92, TP = 106, BIG = 140, SMALL = 92, MAX = 60;
  const KW = { apple: 'apple', ball: 'ball', car: 'car', teddy: 'teddy', star: 'star', flower: 'flower', fish: 'fish', cup: 'cup', spoon: 'spoon', cube: 'cube', sock: 'sock', leaf: 'leaf' };
  const kindOf = k => { k = String(k || '').toLowerCase(); const SL = window.AwsajSlide; return KW[k] || (k === 'counter' || SL && (SL.has(k) || SL.FLAT[k]) ? k : 'ball'); };
  const colOf = (k, c) => W2.colHex(c) || W2.COLN[W2.KIND_COL[k]] || window.AwsajSlide && window.AwsajSlide.main(k) || W2.COLN.red;
  const HOOPS = [[208, 1], [592, 2]], HRX = 186, HRY = 150, HY = TRAY + 166;
  const cap1 = k => k[0].toUpperCase() + k.slice(1), nameP = k => k === 'sweet' ? 'Candies' : /^(fish|sheep)$/.test(k) ? cap1(k) : /[^aeiou]y$/.test(k) ? cap1(k).slice(0, -1) + 'ies' : k === 'leaf' ? 'Leaves' : /(s|x|sh|ch)$/.test(k) ? cap1(k) + 'es' : cap1(k) + 's';
  // the drawing's height: the pictures, the hoops, and the room's shape (the mat fills the tool: fluid 'both'); with no
  // hoops the mat is as short as one row of big pictures needs, so the pictures draw big (Tim, 4 Dec)
  const need = s => Math.max(TRAY + (s.hoops ? 340 : BIG + 52), ...s.it.map(it => it.y + it.z / 2 + 16));
  const H = (s, rm) => { const n = need(s); return rm && rm.w > 60 && rm.h > 60 ? Math.round(Math.max(n, Math.min(TRAY + 640, W * rm.h / rm.w))) : n; };
  const inHoop = (s, it) => { if (!s.hoops) return 0; for (const [hx, h] of HOOPS) if (((it.x - hx) / HRX) ** 2 + ((it.y - HY) / HRY) ** 2 <= 1) return h; return 0; };
  function layout(s) { let x = 20, y = TRAY + 20, rowH = 0; s.it.forEach(it => { if (x + it.z > W - 20) { x = 20; y += rowH + 12; rowH = 0; } it.x = x + it.z / 2; it.y = y + it.z / 2; x += it.z + 12; rowH = Math.max(rowH, it.z); }); }
  /* ---------------------------------------------------------------- Show me on the problem's OWN picture (22 Dec): find the one
     asked for (color, size, the same, not the same, the set with more or fewer, the number of things), the ones in a group,
     what is big and what is small, a pattern's rule and what comes next, things that go together, 1 counter for each.
     The page's drawing is read into things (parts that touch are one thing); a plan is only given when what the picture
     shows agrees with the printed answer. */
  const PICK = (() => {
    const A = () => window.AwsajArr, STORE = {}, B = s => `<b>${s}</b>`, SPA = s => `<b class="dm-a">${s}</b>`; let nst = 0;
    const HUES = [['red', 350, 14], ['orange', 14, 38], ['yellow', 38, 66], ['green', 66, 170], ['blue', 170, 255], ['purple', 255, 300], ['pink', 300, 350]];
    const colName = f => { const m = /^#?([0-9a-f]{3}|[0-9a-f]{6})$/i.exec(String(f || '').trim()); if (!m) return { white: 'white', black: 'black', none: '' }[f] || String(f || ''); let h = m[1]; if (h.length === 3) h = h.replace(/./g, '$&$&'); const [r, g, b] = [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)), M = Math.max(r, g, b), n = Math.min(r, g, b), d = M - n, l = (M + n) / 510;
      if (d < 26) return l > 0.85 ? 'white' : l < 0.25 ? 'black' : 'gray'; let q = M === r ? ((g - b) / d) % 6 : M === g ? (b - r) / d + 2 : (r - g) / d + 4; q = (q * 60 + 360) % 360; if (q > 14 && q < 45 && M < 200) return 'brown'; if ((q >= 340 || q < 14) && l > 0.72) return 'pink'; const c = HUES.find(([, a, z]) => a > z ? q >= a || q < z : q >= a && q < z); return c ? c[0] : ''; };
    const OUT = '.answer, .a, button, .pm, .explain, .notes';
    // the things in the page's picture, left to right: { x, y, w, h, fr (its frame: a card or a hoop), n (how many inside), inn, sig, col, let }
    function read() {
      let el = null; try { el = TK.probEl(); } catch (e) { /* */ } if (!el) return null;
      const S = [...el.querySelectorAll('svg')].filter(s => !s.closest(OUT) && !(s.parentElement && s.parentElement.closest('svg')) && s.getAttribute('viewBox') !== '0 0 24 24' && s.querySelector('circle, ellipse, path, rect, polygon')); if (S.length !== 1) return null;
      const src = S[0], vb = (src.getAttribute('viewBox') || '').trim().split(/[\s,]+/).map(Number); if (vb.length !== 4 || !(vb[2] > 0 && vb[3] > 0) || src.outerHTML.length > 220000) return null;
      const h = document.createElement('div'); h.style.cssText = 'position:fixed;left:-6000px;top:0;zoom:1;visibility:hidden'; const c = src.cloneNode(true); c.removeAttribute('style'); c.setAttribute('width', vb[2]); c.setAttribute('height', vb[3]); c.style.cssText = `width:${vb[2]}px;height:${vb[3]}px;display:block`; h.appendChild(c); document.body.appendChild(h);
      try {
        const o = c.getBoundingClientRect(), k = o.width / vb[2] || 1, L = [...c.querySelectorAll('circle, ellipse, rect, path, polygon, polyline, line, text, image, use')].filter(e => !e.closest('defs, clipPath, mask')).map(e => { const r = e.getBoundingClientRect(), t = e.tagName.toLowerCase(); let z = 1; try { const q = e.getCTM(); z = q ? Math.abs(q.a) : 1; } catch (x) { /* */ } void z; return { x: vb[0] + (r.left - o.left) / k, y: vb[1] + (r.top - o.top) / k, w: r.width / k, h: r.height / k, t, f: e.getAttribute('fill') || '', tx: t === 'text' ? e.textContent.trim() : '', lt: e.dataset.letter || '', da: !!e.getAttribute('stroke-dasharray') }; }).filter(e => e.w + e.h > 0.5);
        const join = (E, z) => { const p = E.map((_, i) => i), f = i => p[i] === i ? i : (p[i] = f(p[i])); for (let i = 0; i < E.length; i++) for (let j = i + 1; j < E.length; j++) { const a = E[i], b = E[j]; if ((a.t === 'text') !== (b.t === 'text')) { const [x, y] = a.t === 'text' ? [a, b] : [b, a], cx = x.x + x.w / 2, cy = x.y + x.h / 2; if (cx > y.x && cx < y.x + y.w && cy > y.y && cy < y.y + y.h) p[f(i)] = f(j); continue; } const ox = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x), oy = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y); if (z && Math.min(a.w * a.h, b.w * b.h) > 0.35 * Math.max(a.w * a.h, b.w * b.h) ? ox > z * Math.min(a.w, b.w) - 0.01 && oy > z * Math.min(a.h, b.h) - 0.01 : ox > -0.4 && oy > -0.4) p[f(i)] = f(j); }
          const G = {}; E.forEach((e, i) => { (G[f(i)] = G[f(i)] || []).push(e); }); return Object.values(G).map(E => { const x = Math.min(...E.map(e => e.x)), y = Math.min(...E.map(e => e.y)); return { x, y, w: Math.max(...E.map(e => e.x + e.w)) - x, h: Math.max(...E.map(e => e.y + e.h)) - y, E }; }); };
        const tidy = G => { const m = Math.max(...G.map(c => Math.max(c.w, c.h))), big = G.filter(c => Math.max(c.w, c.h) > m * 0.4 || c.E.some(e => e.tx || e.lt)), sm = G.filter(c => !big.includes(c) && Math.max(c.w, c.h) < m * 0.3); G.forEach(c => { if (!big.includes(c) && !sm.includes(c)) big.push(c); }); if (sm.length && big.length) sm.forEach(c => { const gap = b => Math.max(0, b.x - c.x - c.w, c.x - b.x - b.w) + Math.max(0, b.y - c.y - c.h, c.y - b.y - b.h), b = big.slice().sort((p, q) => gap(p) - gap(q))[0]; if (gap(b) > 4 || c.E.length > 4) { big.push(c); return; } const x = Math.min(b.x, c.x), y = Math.min(b.y, c.y); b.w = Math.max(b.x + b.w, c.x + c.w) - x; b.h = Math.max(b.y + b.h, c.y + c.h) - y; b.x = x; b.y = y; b.E = b.E.concat(c.E); }); return big; };
        const sigOf = c => c.E.map(e => `${e.t}${e.f}${Math.round(20 * e.w / Math.max(c.w, c.h))},${Math.round(20 * e.h / Math.max(c.w, c.h))}${e.tx}`).sort().join(';');
const pips = i => i.E[0].t === 'rect' && i.E.length > 1 && i.E.slice(1).every(e => e.t === 'circle' && /^(#222|#111|#000|#333|black)/.test(e.f)) ? i.E.length - 1 : 0, isDot = c => c.E.length === 1 && c.E[0].t === 'circle' && c.w < 20 && /^(#222|#111|#000|#333|black)/.test(c.E[0].f), J0 = join(L), dots = J0.filter(isDot), J1 = J0.filter(c => !isDot(c)); if (!J1.length) return null; const things = (J1.length < 40 ? tidy(J1) : J1).map(c => { const T = c.E.find(e => e.lt) || (c.E.every(e => e.t !== 'path') && c.E.find(e => /^[A-F]$/.test(e.tx))), fr = c.E.find(e => /^(rect|ellipse|circle|path)$/.test(e.t) && e.w > c.w * 0.97 && e.h > c.h * 0.97 && c.E.length > 1), rest = fr ? c.E.filter(e => e !== fr && !(e.t !== 'text' && e.w > c.w * 0.97 && e.h > c.h * 0.97)) : [], inn0 = rest.length ? join(rest, 0.12) : [], buttonish = fr && !(fr.t === 'rect' || /^(none|transparent|#f|white)/i.test(fr.f || 'none') && !/^#ff?[0-9a-e]/i.test(fr.f)), inn = buttonish ? inn0 : inn0.length ? tidy(inn0) : inn0;
          const card = !!fr && (fr.t === 'rect' || /^(none|transparent|#f|white)/i.test(fr.f || 'none') && !/^#ff?[0-9a-e]/i.test(fr.f)), body = card && inn.length ? inn[0].E : c.E, big = body.filter(e => e.f && !/^(none|white|#fff|#ffffff|transparent)$/i.test(e.f) && e.t !== 'text').sort((a, b) => b.w * b.h - a.w * a.h)[0];
          inn.forEach(i => { i.sig = sigOf(i); const b = i.E.filter(e => e.f && !/^(none|white|#fff|#ffffff)$/i.test(e.f)).sort((p, q) => q.w * q.h - p.w * p.h)[0]; i.col = b ? colName(b.f) : ''; });
          const za = inn.map(i => Math.max(i.w, i.h)), odd = card && inn.length > 1 && Math.min(...za) * 1.7 < Math.max(...za); return { x: c.x, y: c.y, w: c.w, h: c.h, card, el: card && /^(ellipse|circle)$/.test(fr.t) ? 1 : 0, inn, n: odd ? 0 : inn.length === 1 && pips(inn[0]) || inn.length, holes: Math.max(0, c.E.filter(e => /^(circle|ellipse)$/.test(e.t) && e.w < c.w * 0.3).length), sig: card && inn.length ? inn.map(i => i.sig).sort().join('|') : sigOf(c), art: card && inn.length ? Math.max(...inn.map(i => Math.max(i.w, i.h))) : Math.max(c.w, c.h), col: big ? colName(big.f) : '', letter: T ? T.lt || T.tx : '', tx: c.E.filter(e => e.tx).map(e => e.tx).join(' '), txt: c.E.every(e => e.t === 'text'), box: c.E.length === 1 && c.E[0].t === 'rect', da: c.E.some(e => e.da) }; });
        const key = 'p' + (++nst); STORE[key] = src.innerHTML; const olds = Object.keys(STORE); if (olds.length > 6) delete STORE[olds[0]];
        const lets = things.filter(t => t.letter && t.w < 60), all = things.filter(t => !lets.includes(t)), words = all.filter(t => t.txt), T = all.filter(t => !t.txt);
        lets.forEach(l => { const q = T.filter(t => t.x > l.x && t.y < l.y + l.h && t.y + t.h > l.y).sort((a, b) => a.x - b.x)[0] || T.slice().sort((a, b) => Math.hypot(a.x + a.w / 2 - l.x, a.y + a.h / 2 - l.y) - Math.hypot(b.x + b.w / 2 - l.x, b.y + b.h / 2 - l.y))[0]; if (q && !q.L) q.L = l.letter; });
        return { key, vb, T, words, lets, dots };
      } finally { h.remove(); }
    }
    // rows of things, top first, each left to right
    const rowsOf = T => { const R = []; T.slice().sort((a, b) => a.y + a.h / 2 - b.y - b.h / 2).forEach(t => { const r = R[R.length - 1], c = t.y + t.h / 2; if (r && c < r.b && c > r.a) { r.t.push(t); r.a = Math.min(r.a, t.y); r.b = Math.max(r.b, t.y + t.h); } else R.push({ a: t.y, b: t.y + t.h, t: [t] }); }); return R.map(r => r.t.sort((a, b) => a.x - b.x)); };
    /* a step's picture: { look: 'pick', key, vb, ring: [[x, y, w, h, hue]], tag: [[x, y, text, hue]], no: [[x, y]], ln: [[x1, y1, x2, y2, hue]], cap } */
    function scene(D, w, h) {
      const { HUE, chip } = A().kit, fs = clamp(Math.min(w / 22, h / 9), 19, 32), [vx, vy, vw, vh] = D.vb, top = D.hd ? fs * 1.35 + 16 : 0, bot = D.ft ? fs * 1.35 + 16 : 0, pad = 34, tz = D.tg ? fs * 1.35 + 8 : 0, tg = D.tg === 1 ? tz : 0, tb = D.tg === 3 ? tz : 0, tr = D.tg === 2 ? fs * 1.9 : 0, k = Math.min((w - 2 * pad - tr) / vw, (h - 2 * pad - top - bot - tz * (D.tg !== 2)) / vh, 3.4), ox = (w - tr - vw * k) / 2 - vx * k, oy = top + tg + (h - top - bot - tg - tb - vh * k) / 2 - vy * k, X = x => ox + x * k, Y = y => oy + y * k, e1 = v => (+v).toFixed(1); let g = '';
      g += `<rect x="${e1(X(vx) - 24)}" y="${e1(Y(vy) - 24 - tg)}" width="${e1(vw * k + 48 + tr)}" height="${e1(vh * k + 48 + tg + tb)}" rx="18" fill="#fbfaf7" stroke="#e5ded1" stroke-width="2"/><svg x="${e1(X(vx))}" y="${e1(Y(vy))}" width="${e1(vw * k)}" height="${e1(vh * k)}" viewBox="${D.vb.join(' ')}" overflow="visible">${STORE[D.key] || ''}</svg>`;
      (D.ln || []).forEach(([a, b, c, d, q], i) => { g += `<path data-m="ln${i}." d="M${e1(X(a))} ${e1(Y(b))}L${e1(X(c))} ${e1(Y(d))}" stroke="${HUE[q][1]}" stroke-width="6" stroke-linecap="round" fill="none"/>`; });
      (D.ring || []).forEach(([a, b, c, d, q, el], i) => { const p = 9; g += el ? `<ellipse data-m="rg${i}." cx="${e1(X(a + c / 2))}" cy="${e1(Y(b + d / 2))}" rx="${e1(c * k / 2 + 5)}" ry="${e1(d * k / 2 + 5)}" fill="none" stroke="${HUE[q][1]}" stroke-width="${q === 'a' ? 7 : 5}"/>` : `<rect data-m="rg${i}." x="${e1(X(a) - p)}" y="${e1(Y(b) - p)}" width="${e1(c * k + 2 * p)}" height="${e1(d * k + 2 * p)}" rx="20" fill="none" stroke="${HUE[q][1]}" stroke-width="${q === 'a' ? 7 : 5}"/>`; });
      (D.no || []).forEach(([a, b], i) => { const x = X(a), y = Y(b), z = 10; g += `<g data-m="no${i}."><circle cx="${e1(x)}" cy="${e1(y)}" r="19" fill="#fff" stroke="#6B6158" stroke-width="3"/><path d="M${e1(x - z * 0.8)} ${e1(y - z * 0.8)}L${e1(x + z * 0.8)} ${e1(y + z * 0.8)}M${e1(x + z * 0.8)} ${e1(y - z * 0.8)}L${e1(x - z * 0.8)} ${e1(y + z * 0.8)}" stroke="#6B6158" stroke-width="5" stroke-linecap="round"/></g>`; });
      (D.tag || []).forEach(([b, t, q], i) => { g += D.tg === 2 ? chip(`tg${i}.`, X(b[0] + b[2]) + fs * 0.7 + 16, Y(b[1] + b[3] / 2), t, fs, q) : chip(`tg${i}.`, X(b[0] + b[2] / 2), D.tg === 3 ? Y(b[1] + b[3]) + fs * 0.7 + 13 : Y(b[1]) - fs * 0.7 - 12, t, fs, q); });
      if (D.put) { const [f, b] = D.put; g += `<g data-m="put"><rect x="${e1(X(b[0]) + 3)}" y="${e1(Y(b[1]) + 3)}" width="${e1(b[2] * k - 6)}" height="${e1(b[3] * k - 6)}" rx="8" fill="#fff"/><clipPath id="pkc${D.key}"><rect x="${e1(X(b[0]) + 5)}" y="${e1(Y(b[1]) + 5)}" width="${e1(b[2] * k - 10)}" height="${e1(b[3] * k - 10)}"/></clipPath><g clip-path="url(#pkc${D.key})"><svg x="${e1(X(b[0]) + 7)}" y="${e1(Y(b[1]) + 7)}" width="${e1(b[2] * k - 14)}" height="${e1(b[3] * k - 14)}" viewBox="${f.join(' ')}" overflow="hidden">${STORE[D.key] || ''}</svg></g></g>`; }
      if (D.hd && D.hd.t) g += chip('hd', w / 2, 8 + fs * 0.7, D.hd.t, fs, D.hd.k); if (D.ft && D.ft.t) g += chip('cap', w / 2, h - 8 - fs * 0.7, D.ft.t, fs, D.ft.k);
      return { svg: g, W: w, H: h };
    }
    const lst = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1], bare = s => String(s || '').replace(/^\s*(?:the|a|an)\s+/i, '').replace(/\s*\([^)]*\)/g, '').replace(/[.“”"]+/g, '').trim();
    const CW = 'red|blue|green|yellow|orange|purple|pink|brown|black|white|gray';
    function plan(P) {
      if (!A() || !A().kit || !P) return null; A().looks = A().looks || {}; A().looks.pick = scene;
      const t = String(P.text || '').replace(/[★]+/g, ' ').replace(/\s+/g, ' ').trim(), at = String(P.work || '').replace(/\s+/g, ' ').trim(), E = TK.EQ, R = read(); if (!R || !R.T.length) return null;
      const T = R.T, base = o => Object.assign({ look: 'pick', key: R.key, vb: R.vb }, o), rg = (c, q) => c.el ? [c.x, c.y, c.w, c.h, q, 1] : [c.x, c.y, c.w, c.h, q], no = c => [c.x + c.w, c.y + c.h], tag = (c, t, q) => [[c.x, c.y, c.w, c.h], String(t), q];
      const mk = (kind, eq, L) => L.length < 3 ? null : { kind, eq, steps: A().steps(L) }, end = (a, b) => E.end(a, b), eqT = (l, r) => d => `<b>${l}</b> ${E.a(r, d)}`; let m, mw;
      const place = c => c.length > 1 && (m = at.match(/\b(left|right|middle)\b/i)) ? /left/i.test(m[1]) ? c[0] : /right/i.test(m[1]) ? c[c.length - 1] : c.length === 3 ? c[1] : null : null, rows = rowsOf(T), last = rows[rows.length - 1];
      const inA = at.match(/\((\d+)/), col = (t.match(new RegExp(`\\b(${CW})\\b`, 'i')) || [])[1], sz = (t.match(/\b(bigger|smaller|biggest|smallest|big|small)\b/i) || [])[1], small = /^small/i.test(sz || '');
      const lettered = T.filter(c => c.L), row = lettered.length > 1 ? lettered.sort((a, b) => a.x - b.x) : rows.length === 1 ? rows[0] : null, one = i => i && i.L ? ` It is ${SPA(i.L)}.` : '';
      const steps = (S1, S2, L2, S3, c, C, why, echo, o) => [{ say: S1, D: base(o || {}) }, { say: S2, D: base(L2), mv: [['pop', 'no,tg', { gap: 420 }]] }, { say: S3 + (Array.isArray(c) ? '' : one(c)) + end(why, echo), D: base(Object.assign({}, L2, { ring: (L2.ring || []).concat([].concat(c).map(x => rg(x, 'a'))) })), mv: [['draw', 'rg']] }];
      // "Circle all the red (big) buttons", "Circle all the buttons with 2 holes"
      if ((m = t.match(/^(?:circle|find|show me) all (?:the )?(.+?)\.?$/i)) && T.length > 2) { const hl = (t.match(/with (\d) holes?/i) || [])[1], n = +(at.match(/\d+/) || [])[0], mx = Math.max(...T.map(c => c.art)), mn = Math.min(...T.map(c => c.art)); let f = null, w = '', ask = '', notw = '';
        if (hl) { f = c => c.holes === +hl; w = `${hl} holes`; ask = `Count the holes in each one.`; notw = `not ${hl} holes`; } else if (col) { f = c => c.col === col.toLowerCase(); w = col.toLowerCase(); ask = `Look at the color of each one.`; notw = `not ${w}`; } else if (sz) { if (mx < mn * 1.25) return null; f = c => (c.art < (mx + mn) / 2) === small; w = small ? 'small' : 'big'; ask = 'Look at the size of each one.'; notw = `not ${w}`; }
        const nm0 = m[1].split(' ').pop(), G = f ? T.filter(f) : n > 1 && !/ (?:with|that) /.test(m[1]) ? (() => { const by = {}; T.forEach(c => { (by[c.sig] = by[c.sig] || []).push(c); }); const K = Object.values(by).filter(x => x.length === n); return K.length === 1 && new RegExp(nm0, 'i').test(at) ? K[0] : null; })() : null; if (!f && G) { w = nm0.toLowerCase(); return mk('pickname', eqT(`${w}:`, String(G.length)), steps(`Find all the ${B(w)}.`, `Look at each one.<br>✗ means not ${w}.`, { no: T.filter(c => !G.includes(c)).map(no) }, `Circle ${SPA(G.length)} ${w}.`, G, 0, 'They all look the same.', `I found ${B(G.length)} ${B(w)}.`)); } if (!G || !G.length || G.length === T.length || (at && n && n !== G.length)) return null; const N = m[1].replace(/ with .*/, '').split(' ').pop().toLowerCase();
        return mk('pickall', eqT(`${w}:`, String(G.length)), steps(hl ? `Find the ones with ${B(w)}.` : `Find all the ${B(w)} ones.`, `${ask}<br>✗ means ${notw}.`, { no: T.filter(c => !G.includes(c)).map(no) }, hl ? `Circle the ${SPA(G.length)} ${N} with ${w}.` : `Circle the ${SPA(G.length)} ${w} ${N}.`, G, 0, `They are all ${hl ? 'the same: ' + w : w}.`, `${B(G.length)} ${N}. All ${hl ? 'have ' + w : 'are ' + B(w)}.`)); }
      // "Circle the group with fewer", "the set with more"
      if ((m = t.match(/\b(?:group|set|side|one|card|hoop|plate) (?:with|that has) (?:the )?(more|fewer|less|most|fewest)\b/i) || t.match(/\b(?:which (?:set|group|one)|who) has (more|fewer)\b/i)) && !/\bmatch\b/i.test(t)) { const G = T.filter(c => c.n && c.card).sort((a, b) => a.x - b.x), lo = /few|less/i.test(m[1]), v = G.map(c => c.n); if (G.length < 2 || G.length > 4) return null; if (/\bsame\b/i.test(at) || new Set(v).size === 1) { if (new Set(v).size > 1 || (at && !/\bsame\b/i.test(at))) return null; const tq = k => G.map(c => tag(c, v[0], k)); return mk('sameamt', eqT(`${v[0]} and ${v[0]}:`, 'the same'), [{ say: 'Look at each group.', D: base({ tg: 1 }) }, { say: `Touch and count each group:<br>${lst(v)}.`, D: base({ tg: 1, tag: tq('y') }), mv: [['pop', 'tg', { gap: 700 }]] }, { say: `They have ${SPA('the same')} amount.` + end(`${v[0]} is the same as ${v[0]}.`, `Both have ${B(v[0])}. The ${B('same')}.`), D: base({ tg: 1, tag: tq('a') }), mv: [['pop', 'tg']] }]); } const cm = (at.match(new RegExp(`\\b(${CW}) (?:set|group|one)?`, 'i')) || [])[1], r = lo ? Math.min(...v) : Math.max(...v), i = v.indexOf(r); if (v.lastIndexOf(r) !== i || (at && inA && +inA[1] !== r)) return null; const pl = place(G); if ((pl && pl !== G[i]) || (cm && !inA && G[i].col !== cm.toLowerCase())) return null;
        const wd = lo ? 'fewer' : 'more', TG = rows.length > 1 ? 2 : R.words.length ? 3 : 1, nm = R.words.length === G.length ? R.words.slice().sort((a, b) => a.x - b.x).map(x => x.tx) : [], o = v.filter((_, q) => q !== i)[0], tg = q => G.map((c, j) => tag(c, v[j], q && j === i ? 'a' : 'y')); if (nm[i] && at && !at.toLowerCase().includes(nm[i].toLowerCase())) return null; const two = G.length === 2 && /\bmore\b/i.test(t) && /\bfewer\b/i.test(t), D2 = { tg: TG, tag: tg() };
        return mk('fewmore', eqT(`${wd}:`, nm[i] || String(r)), [{ say: 'Look at each group.', D: base({ tg: TG }) }, { say: `Touch and count each group:<br>${lst(v)}.`, D: base(D2), mv: [['pop', 'tg', { gap: 700 }]] }, { say: `${SPA(r)} is ${lo ? 'fewer' : 'more'} than ${o}.<br>Circle ${nm[i] ? `the ${SPA(nm[i])}` : `the group of ${SPA(r)}`}.${two ? `<br>${SPA(o)} is ${lo ? 'more' : 'fewer'}.` : ''}` + end(`Count to be sure. Do not just look.`, `${B(r)} is ${wd} than ${B(o)}.`), D: base({ tg: TG, tag: tg(1), ring: [rg(G[i], 'a')].concat(two ? [rg(G[1 - i], 'g')] : []) }), mv: [['draw', 'rg']] }]); }
      // "Circle the hoop with 3 balls", "the cards that show 3"
      if ((m = t.match(/^circle the (?:hoop|card|set|group|plate|box|tray)s? (?:with|that shows?|that ha(?:s|ve)) (\d+)\b ?([a-z]*)/i))) { const n = +m[1], G = T.filter(c => c.n && c.card), C = G.filter(c => c.n === n), pl = place(G.slice().sort((a, b) => a.x - b.x)); if (G.length < 2 || !C.length || C.length === G.length || (pl && C[0] !== pl)) return null; const k = (at.match(/\d+/g) || []).filter(x => +x === n).length; if (k && k !== C.length && !pl) return null; const tg = q => G.map(c => tag(c, c.n, q && c.n === n ? 'a' : 'y'));
        return mk('shown', eqT(`${n}:`, C.length > 1 ? `${C.length} cards` : 'found'), [{ say: `Find ${B(n)}.`, D: base({ tg: 1 }) }, { say: 'Touch and count each one.', D: base({ tg: 1, tag: tg() }), mv: [['pop', 'tg', { gap: 600 }]] }, { say: `${C.length > 1 ? `${C.length} cards show` : 'This one has'} ${SPA(n)}.` + end(`The things can look different. ${n} is still ${n}.`, `I count ${B(n)}.`), D: base({ tg: 1, tag: tg(1), ring: C.map(c => rg(c, 'a')) }), mv: [['draw', 'rg']] }]); }
      // the one in the wrong group
      if (/\bwrong (?:group|hoop|set)\b/i.test(t)) { const G = T.filter(c => c.card && c.n > 2); let hit = null; for (const g of G) { const by = {}; g.inn.forEach(i => { (by[i.sig] = by[i.sig] || []).push(i); }); const K = Object.values(by).sort((a, b) => b.length - a.length); if (K.length === 2 && K[1].length === 1 && K[0].length > 1) { if (hit) return null; hit = { g, i: K[1][0], ok: K[0] }; } } if (!hit) return null; const w = R.words.slice().sort((a, b) => Math.abs(a.x + a.w / 2 - hit.g.x - hit.g.w / 2) - Math.abs(b.x + b.w / 2 - hit.g.x - hit.g.w / 2))[0], nm = w && w.tx, odd = (at.match(/^the ([a-z ]+?) in the ([a-z]+)/i) || []); if (!nm || (odd[2] && odd[2].toLowerCase() !== nm.toLowerCase()) || !odd[1]) return null;
        return mk('wrong', eqT('Wrong group:', odd[1]), [{ say: `Read the names of the groups:<br>${lst(R.words.map(x => B(x.tx)))}.`, D: base({}) }, { say: `Look in the ${B(nm)} group.<br>These are ${nm}.`, D: base({ ring: hit.ok.map(c => rg(c, 'o')) }), mv: [['draw', 'rg', { gap: 400 }]] }, { say: `The ${SPA(odd[1])} is not with ${nm}.<br>Circle the ${odd[1]}.` + end(`This group is only for ${nm}.`, `The ${B(odd[1])} is in the wrong group.`), D: base({ ring: hit.ok.map(c => rg(c, 'o')).concat([rg(hit.i, 'a')]) }), mv: [['draw', `rg${hit.ok.length}`]] }]); }
      // same / different: two things
      if (/\bsame or different\b/i.test(t) && T.length === 2) { const [a, b] = rows.flat(), d = Math.max(a.art, b.art) / Math.min(a.art, b.art), same = a.sig === b.sig && d < 1.12; if (at && (/\bdifferent\b/i.test(at)) === same) return null; if (!same && a.sig === b.sig ? d < 1.3 : !same && !(a.col && b.col)) return null; const w = same ? 'the same' : 'different', sy = same ? 'They look just alike.' : a.sig === b.sig ? 'One is big. One is small.' : a.col !== b.col ? `One is ${a.col}. One is ${b.col}.` : null; if (!sy) return null; return mk('samediff', eqT('They are', w), [{ say: 'Look at this one.', D: base({ ring: [rg(a, 'o')] }), mv: [['draw', 'rg']] }, { say: 'Now look at this one.', D: base({ ring: [rg(a, 'o'), rg(b, 'g')] }), mv: [['draw', 'rg1']] }, { say: `${sy}<br>They are ${SPA(w)}.` + end(same ? 'Every part looks the same.' : 'One thing is not the same.', `They are ${B(w)}.`), D: base({ ft: { t: w, k: 'a' }, ring: [rg(a, 'o'), rg(b, 'g')] }), mv: [['in', 'cap']] }].map(x => { x.D = Object.assign({ ft: { t: '', k: 'n' } }, x.D); return x; })); }
      // "Circle the 2 socks that match"
      if ((m = t.match(/\b2 ([a-z]+) that match\b/i)) && row) { const C = row.filter(c => row.filter(d => d.sig === c.sig).length === 2); if (C.length !== 2) return null; return mk('match2', eqT('A match:', '2 ' + m[1]), steps(`Find 2 ${m[1]} that look the same.`, `Look at each one.<br>✗ means no match.`, { no: row.filter(c => !C.includes(c)).map(no) }, `Circle the ${SPA('2')} that match.`, C, 0, 'They look just the same.', `${B('2')} ${m[1]} match.`)); }
      // "Circle the one that is the same" (the one to match is on top)
      if (/\b(?:the one that is |which (?:one )?is )the same\b/i.test(t) && (lettered.length > 1 || (rows.length === 2 && rows[0].length === 1))) { const row = lettered.length > 1 ? lettered : last, T0 = T.filter(c => !row.includes(c) && c.y + c.h <= Math.min(...row.map(l => l.y)) + 4); if (T0.length !== 1) return null; const c = place(row); if (!c) return null; const w = bare(at);
        return mk('same', eqT('The same:', w), [{ say: 'Look at the one on top.', D: base({ ring: [rg(T0[0], 'o')] }), mv: [['draw', 'rg']] }, { say: 'Is each one the same?<br>✗ means not the same.', D: base({ ring: [rg(T0[0], 'o')], no: row.filter(x => x !== c).map(no) }), mv: [['pop', 'no', { gap: 500 }]] }, { say: `Circle the ${SPA(w)}.${one(c)}` + end('It looks just like the one on top.', `They are the ${B('same')}.`), D: base({ ring: [rg(T0[0], 'o'), rg(c, 'a')], no: row.filter(x => x !== c).map(no) }), mv: [['draw', 'rg1']] }]); }
      if ((m = t.match(/\b(?:the )?([a-z]+) with no (partner|match|pair)\b/i)) && row && row.length > 2) { const S1 = row.filter(c => row.filter(d => d.sig === c.sig).length === 1), w = bare(at) || m[1]; if (S1.length !== 1 || row.some(c => row.filter(d => d.sig === c.sig).length > 2)) return null; const c = S1[0], pr = [], seen = []; row.forEach((d, i) => { if (d === c || seen.includes(d)) return; const e = row.find((x, j) => j > i && x.sig === d.sig); seen.push(d, e); if (e && row.indexOf(e) === i + 1) pr.push([d.x, Math.min(d.y, e.y), e.x + e.w - d.x, Math.max(d.h, e.h), pr.length % 2 ? 'g' : 'o']); });
        return mk('nopartner', eqT('No partner:', w), [{ say: `Look for 2 ${m[1]}s that match.`, D: base({}) }, { say: 'Ring each pair.', D: base({ ring: pr }), mv: [['draw', 'rg', { gap: 600 }]] }, { say: `The ${SPA(w)} is left. Circle it.` + end('A pair is 2 that match.', `This ${m[1]} has ${B('no partner')}.`), D: base({ ring: pr.concat([rg(c, 'a')]) }), mv: [['draw', `rg${pr.length}`]] }]); }
      // first, last, or a place in a line: count from the front
      if (R.words.some(w => /^front$/i.test(w.tx)) && rows.length === 1 && (m = t.match(/\b(first|last|at the front|what position|(\d+)(?:st|nd|rd|th))\b/i))) { const fl = rows[0].find(c => c.w * 1.9 < c.h && c.h >= Math.max(...rows[0].map(x => x.h)) - 1), I0 = rows[0].filter(c => c !== fl); if (!fl || I0.length < 2) return null; const I = fl.x > I0[0].x ? I0.slice().reverse() : I0, ps = /position/i.test(m[1]), i = /last/i.test(m[1]) ? I.length - 1 : ps ? I.findIndex(c => c.col === (col || '').toLowerCase()) : m[2] ? +m[2] - 1 : 0, c = I[i]; if (!c || (ps && I.filter(x => x.col === c.col).length > 1)) return null;
        const O = n => n + (n % 10 === 1 && n !== 11 ? 'st' : n % 10 === 2 && n !== 12 ? 'nd' : n % 10 === 3 && n !== 13 ? 'rd' : 'th'), w = ps ? O(i + 1) : c.col, nm = (ps ? t.match(new RegExp(`${col} ([a-z]+)`, 'i')) : t.match(/\b(?:last|first|which|\d(?:st|nd|rd|th)) ([a-z]+)/i) || [])[1]; if (!w || !nm || (at && !new RegExp('\\b' + w + '\\b', 'i').test(at))) return null; const tg = q => I.map((x, j) => tag(x, O(j + 1), q && j === i ? 'a' : 'y')), wh = /last/i.test(m[1]) ? 'last' : m[2] ? O(i + 1) : ps ? O(i + 1) : 'first';
        return mk('place', eqT(ps ? `The ${col.toLowerCase()} ${nm} is` : `The ${wh} ${nm}:`, w), [{ say: 'Start at the front.', D: base({ tg: 1, ring: [rg(fl, 'o')] }), mv: [['draw', 'rg']] }, { say: `Count from the front:<br>${I.map((_, j) => O(j + 1)).join(', ')}.`, D: base({ tg: 1, ring: [rg(fl, 'o')], tag: tg() }), mv: [['pop', 'tg', { gap: 600 }]] }, { say: (ps ? `The ${col.toLowerCase()} ${nm} is ${SPA(w)}.` : `The ${wh} ${nm} is ${SPA(w)}. Circle it.`) + end(wh === 'last' ? 'No one is after the last one.' : 'Always count from the front.', `The ${B(c.col)} ${nm} is ${B(wh)}.`), D: base({ tg: 1, tag: tg(1), ring: [rg(fl, 'o'), rg(c, 'a')] }), mv: [['draw', 'rg1']] }]); }
      // how two hoops were sorted, and where the last one goes
      if (T.length > 1 && T[0].card && (m = at.match(/^by (\w+): (.+?) and (.+?)\.?$/i)) && /\bsort/i.test(t) && row && row.length === 2) return mk('sorted', eqT('Sorted by:', m[1]), [{ say: `Look at this group.<br>They are all: ${B(m[2])}.`, D: base({ ring: [rg(row[0], 'o')] }), mv: [['draw', 'rg']] }, { say: `Look at this group.<br>They are all: ${B(m[3])}.`, D: base({ ring: [rg(row[0], 'o'), rg(row[1], 'g')] }), mv: [['draw', 'rg1']] }, { say: `They are sorted by ${SPA(m[1])}.` + end(/holes/.test(m[1]) ? 'Count the holes in each one.' : `Look at the ${m[1]} in each group.`, `I sorted by ${B(m[1])}.`), D: base({ ring: [rg(row[0], 'o'), rg(row[1], 'g')], ft: { t: `by ${m[1]}`, k: 'a' } }), mv: [['in', 'cap']] }].map(x => { x.D = Object.assign({ ft: { t: '', k: 'n' } }, x.D); return x; }));
      if (/\bwhere does the last ([a-z]+) go\b/i.test(t) && row && row.length === 3 && row[0].card && row[1].card && (m = at.match(/^in the ([a-z]+) hoop/i))) { const q = row[2], w = m[1].toLowerCase(), H1 = row.slice(0, 2).filter(c => c.inn.every(i => i.col === w)), nm = t.match(/last ([a-z]+)/i)[1]; if (H1.length !== 1 || q.col !== w) return null; return mk('goesin', eqT('It goes in the', `${w} hoop`), [{ say: `Look at the last ${nm}.<br>It is ${B(w)}.`, D: base({ ring: [rg(q, 'o')] }), mv: [['draw', 'rg']] }, { say: `Find the hoop with only ${w}.`, D: base({ ring: [rg(q, 'o')], no: [no(row.find(c => c !== H1[0]))] }), mv: [['pop', 'no']] }, { say: `It goes in the ${SPA(`${w} hoop`)}.` + end('Things in one hoop are the same in one way.', `${B(w[0].toUpperCase() + w.slice(1))} goes with ${B(w)}.`), D: base({ ring: [rg(q, 'o'), rg(H1[0], 'a')], no: [no(row.find(c => c !== H1[0]))] }), mv: [['draw', 'rg1']] }]); }
      // "Write the ratio of red to blue", "Write red : yellow"
      if (!/true or false|for every/i.test(t) && (m = t.match(/\bratio of ([a-z]+) to ([a-z]+)/i) || t.match(/\bwrite ([a-z]+) : ([a-z]+)/i))) { const by = {}; T.forEach(c => { (by[c.sig] = by[c.sig] || []).push(c); }); const K = Object.values(by); if (K.length !== 2) return null; const a = m[1].toLowerCase(), b = m[2].toLowerCase(), z = at.match(/^(\d+) : (\d+)/), isC = w => new RegExp(`^(${CW})$`).test(w); let g1 = K.find(k => k[0].col === a), g2 = K.find(k => k[0].col === b); if (!isC(a) && z && K[0].length !== K[1].length) { g1 = K.find(k => k.length === +z[1]); g2 = K.find(k => k.length === +z[2]); } if (!g1 || !g2 || g1 === g2 || (z && (g1.length !== +z[1] || g2.length !== +z[2]))) return null;
        const bx = (G, q) => { const x = Math.min(...G.map(c => c.x)), y = Math.min(...G.map(c => c.y)); return [x, y, Math.max(...G.map(c => c.x + c.w)) - x, Math.max(...G.map(c => c.y + c.h)) - y, q]; }, r1 = bx(g1, 'o'), r2 = bx(g2, 'g'); if (r1[0] < r2[0] + r2[2] && r2[0] < r1[0] + r1[2] && r1[1] < r2[1] + r2[3] && r2[1] < r1[1] + r1[3]) return null; const n1 = g1.length, n2 = g2.length, rev = new RegExp(`then write ${b} : ${a}`, 'i').test(t), F = { t: '', k: 'n' };
        return mk('ratio', eqT(`${a} : ${b} =`, `${n1} : ${n2}`), [{ say: `Read the order: ${B(a)} first, then ${B(b)}.`, D: base({ ft: F }) }, { say: `Count ${a}: ${B(n1)}.`, try: { ask: `Count ${a}: [[${n1}]].` }, D: base({ ring: [r1], ft: { t: `${a} ${n1}`, k: 'o' } }), mv: [['draw', 'rg'], ['in', 'cap']] }, { say: `Count ${b}: ${B(n2)}.`, try: { ask: `Count ${b}: [[${n2}]].` }, D: base({ ring: [r1, r2], ft: { t: `${b} ${n2}`, k: 'g' } }), mv: [['draw', 'rg1'], ['in', 'cap']] }, { say: `${a} : ${b} = ${SPA(`${n1} : ${n2}`)}.` + (rev ? `<br>${b} : ${a} = ${SPA(`${n2} : ${n1}`)}.` : '') + end('Write the numbers in the same order as the words.', `${B(n1)} ${a} to ${B(n2)} ${b}.`), D: base({ ring: [r1, r2], ft: { t: `${a} : ${b} = ${n1} : ${n2}`, k: 'a' } }), mv: [['in', 'cap']] }]); }
      // the odd one out, the one that is not ...
      if (/\bodd one out|one that is (?:not|different)\b/i.test(t) && T.length > 2 && T.length < 9) { const row = T, by = {}; row.forEach(c => { (by[c.sig] = by[c.sig] || []).push(c); }); const K = Object.values(by).sort((a, b) => b.length - a.length); if (K.length !== 2 || K[1].length !== 1 || K[0].length < 2) return null; const c = K[1][0], pl = rows.length === 1 ? place(rows[0]) : null, w = bare(at), nt = (t.match(/that is not (an? [a-z]+)/i) || [])[1]; if (pl && pl !== c) return null;
        return mk('odd', eqT('Not the same:', w || 'found'), [{ say: nt ? `Look for ${nt}.` : 'Look at each one.', D: base({}) }, { say: nt ? `✗ means it is ${nt}.` : `${K[0].length} are the same.`, D: base({ no: K[0].map(no) }), mv: [['pop', 'no', { gap: 420 }]] }, { say: `${w ? `The ${SPA(w)} is` : `${SPA('This one')} is`} not ${nt || 'the same'}. Circle it.` + end(nt ? `Each of the others is ${nt}.` : `${K[0].length} are the same. 1 is different.`, nt ? `This one is ${B('not')} ${nt}.` : `${B('1')} is different.`), D: base({ no: K[0].map(no), ring: [rg(c, 'a')] }), mv: [['draw', 'rg']] }]); }
      // "Circle the blue sock", "the green apple": by color
      if (/^(?:circle|find|show me|point to)\b/i.test(t) && col && !sz && row && row.length > 1 && row.length < 6 && !/\b(?:color|counters?|repeat|next)\b/i.test(t)) { const w = col.toLowerCase(), nm = (t.match(new RegExp(`${col} ([a-z]+)`, 'i')) || [])[1], C = row.filter(c => c.col === w); let c = place(row); if (!c && C.length === 1) c = C[0]; if (!c || !nm || (C.length && !C.includes(c)) || (at && !new RegExp(w, 'i').test(at))) return null; if (row.filter(x => x !== c && x.col === w).length) return null;
        return mk('color', eqT('Found:', `the ${w} ${nm}`), steps(`Find the ${B(w)} ${nm}.`, `Is each one ${w}?<br>✗ means not ${w}.`, { no: row.filter(x => x !== c).map(no) }, `This ${nm} is ${SPA(w)}. Circle it.`, c, 0, `Its color is ${w}.`, `The ${nm} is ${B(w)}.`)); }
      // "Which cup is for the small bear?": big goes with big
      if ((mw = t.match(/\bwhich ([a-z]+) is for the (big|small) ([a-z]+)/i)) && rows.length === 2 && rows[0].length === 2 && rows[1].length === 2) { const s = /small/i.test(mw[2]), by = r => r.slice().sort((a, b) => a.art - b.art), q = by(rows[0]), b = by(rows[1]); if (q[0].art * 1.25 > q[1].art || b[0].art * 1.25 > b[1].art) return null; const c = q[s ? 0 : 1], d = b[s ? 0 : 1], pl = place(rows[0]), w = mw[2].toLowerCase(); if ((pl && pl !== c) || (at && !new RegExp(w, 'i').test(at))) return null;
        return mk('goes', eqT(`${w} ${mw[3]}:`, `the ${w} ${mw[1]}`), [{ say: `Find the ${B(w)} ${mw[3]}.`, D: base({ ring: [rg(d, 'o')] }), mv: [['draw', 'rg']] }, { say: `Look at the 2 ${mw[1]}s.<br>✗ is too ${s ? 'big' : 'small'}.`, D: base({ ring: [rg(d, 'o')], no: [no(q[s ? 1 : 0])] }), mv: [['pop', 'no']] }, { say: `Circle the ${SPA(`${w} ${mw[1]}`)}.` + end(`${s ? 'Small' : 'Big'} goes with ${w}.`, `The ${B(w)} ${mw[1]} is for the ${B(w)} ${mw[3]}.`), D: base({ ring: [rg(d, 'o'), rg(c, 'a')], no: [no(q[s ? 1 : 0])] }), mv: [['draw', 'rg1']] }]); }
      // big and small: 2 or 3 things
      if (row && row.length > 1 && row.length < 5 && (sz || /\bbig\b.*\bsmall\b|\bsmall\b.*\bbig\b/i.test(t)) && !/\b(?:what|why|match|draw|sort|box)\b/i.test(t.replace(/bigger box|big box|small box|smaller box/i, ''))) { const o = row.slice().sort((a, b) => a.art - b.art), a = o[0], b = o[o.length - 1]; if (a.art * 1.2 > b.art) return null; const both = /\bbig(?:ger)?\b/i.test(t) && /\bsmall(?:er)?\b/i.test(t), c = small ? a : b, nx = small ? o[1] : o[o.length - 2], pl = place(row), nm = (t.match(/\b(?:big|small|bigger|smaller|biggest|smallest) ([a-z]+)/i) || [])[1] || 'one', w = small ? 'small' : 'big'; if (Math.max(c.art, nx.art) < Math.min(c.art, nx.art) * 1.15) return null;
        const lb = q => [tag(a, 'small', q === 2 || (q && small) ? 'a' : 'g'), tag(b, 'big', q === 2 || (q && !small) ? 'a' : 'o')];
        if (both) { if (row.length !== 2) return null; const nm2 = nm === 'one' ? 'one' : nm; return mk('bigsmall', eqT('big and', 'small'), [{ say: 'Look at the 2 sizes.', D: base({ tg: 1 }) }, { say: `This ${nm2 === 'one' ? 'one' : nm2} is ${SPA('big')}.`, D: base({ tg: 1, tag: [lb(2)[1]], ring: [rg(b, 'o')] }), mv: [['draw', 'rg'], ['in', 'tg']] }, { say: `This ${nm2 === 'one' ? 'one' : nm2} is ${SPA('small')}.` + end('The big one takes up more space.', `This one is ${B('big')}. This one is ${B('small')}.`), D: base({ tg: 1, tag: [lb(2)[1], lb(2)[0]], ring: [rg(b, 'o'), rg(a, 'g')] }), mv: [['draw', 'rg1'], ['in', 'tg1']] }]); }
        if (pl && pl !== c) return null; if (at && !pl && !new RegExp(w, 'i').test(at)) return null;
        return mk('size', eqT('Found:', `the ${w} ${nm}`), [{ say: `Find the ${B(w)} ${nm}.`, D: base({ tg: 1 }) }, { say: 'Look at the sizes.', D: base({ tg: 1, tag: row.length === 2 ? [tag(a, 'small', 'g'), tag(b, 'big', 'o')] : [], no: row.length === 2 ? [] : row.filter(x => x !== c).map(no) }), mv: [['pop', 'tg,no', { gap: 600 }]] }, { say: `This one is ${SPA(w)}. Circle it.${one(c)}` + end(`It takes up ${small ? 'less' : 'more'} space.`, `This ${nm} is ${B(w)}.`), D: base({ tg: 1, tag: row.length === 2 ? lb(1) : [], no: row.length === 2 ? [] : row.filter(x => x !== c).map(no), ring: [rg(c, 'a')] }), mv: [['draw', 'rg']] }]); }
      // match big to big, small to small; match each card to its number
      if (/^(?:match|draw a line)/i.test(t)) { const nums = R.T.concat(R.words).filter(c => /^\d+$/.test(c.tx)), G = T.filter(c => !nums.includes(c)), cx = c => c.x + c.w / 2, cy = c => c.y + c.h / 2;
        const dt = c => R.dots.slice().sort((p, q) => Math.max(0, p.x - c.x - c.w, c.x - p.x - p.w) + Math.max(0, p.y - c.y - c.h, c.y - p.y - p.h) + Math.abs(cx(p) - cx(c)) * 0.01 + Math.abs(cy(p) - cy(c)) * 0.01 - Math.max(0, q.x - c.x - c.w, c.x - q.x - q.w) - Math.max(0, q.y - c.y - c.h, c.y - q.y - q.h) - Math.abs(cx(q) - cx(c)) * 0.01 - Math.abs(cy(q) - cy(c)) * 0.01)[0];
        const lineOf = (a, b, q) => R.dots.length === T.length ? [cx(dt(a)), cy(dt(a)), cx(dt(b)), cy(dt(b)), q] : Math.abs(cx(a) - cx(b)) > Math.abs(cy(a) - cy(b)) && (a.x + a.w < b.x || b.x + b.w < a.x) ? (cx(a) < cx(b) ? [a.x + a.w + 5, cy(a), b.x - 5, cy(b), q] : [a.x - 5, cy(a), b.x + b.w + 5, cy(b), q]) : cy(a) < cy(b) ? [cx(a), a.y + a.h + 5, cx(b), b.y - 5, q] : [cx(a), a.y - 5, cx(b), b.y + b.h + 5, q];
        if (nums.length > 1 && nums.length < 5 && G.length === nums.length && G.every(c => c.n) && /number/i.test(t)) { const pr = G.map(c => [c, nums.find(x => +x.tx === c.n)]); if (pr.some(x => !x[1]) || new Set(pr.map(x => x[1])).size !== pr.length) return null; const L = [{ say: 'Touch and count each card.', D: base({}) }]; const HQ = ['o', 'g', 'a'];
          pr.forEach(([c], i) => { const f = i === pr.length - 1; L.push({ say: `Count: ${Array.from({ length: c.n }, (_, k) => k + 1).join(', ')}.<br>Draw a line to ${SPA(c.n)}.` + (f ? end('The last number you count tells how many.', `Count the card. Find the ${B('number')}.`) : ''), D: base({ ln: pr.slice(0, i + 1).map(([a, b], k) => lineOf(a, b, HQ[k % 3])) }), mv: [['draw', `ln${i}`]] }); }); return mk('matchnum', eqT('Match:', G.map(c => c.n).join(', ')), L); }
        const L4 = T.slice().sort((a, b) => a.x - b.x); if (T.length === 4 && /^(?:the )?(?:big|small)/i.test(at)) { const lf = L4.slice(0, 2).sort((a, b) => b.art - a.art), rt = L4.slice(2).sort((a, b) => b.art - a.art), z = at.match(/the (big|small) ([a-z]+) to the (big|small) ([a-z]+); the (big|small) ([a-z]+) to the (big|small) ([a-z]+)/i); if (!z || lf[0].art < lf[1].art * 1.2 || rt[0].art < rt[1].art * 1.2 || z[1] !== z[3] || z[5] !== z[7] || !/big/i.test(z[1])) return null; const l1 = lineOf(lf[0], rt[0], 'o'), l2 = lineOf(lf[1], rt[1], 'g');
          return mk('matchsize', eqT('Match:', 'big to big, small to small'), [{ say: `Look: big and small.`, D: base({}) }, { say: `The ${B('big')} ${z[2]} goes to the ${B('big')} ${z[4]}.`, D: base({ ln: [l1] }), mv: [['draw', 'ln']] }, { say: `The ${SPA('small')} ${z[6]} goes to the ${SPA('small')} ${z[8]}.` + end('The sizes go together.', `${B('Big')} with big. ${B('Small')} with small.`), D: base({ ln: [l1, l2] }), mv: [['draw', 'ln1']] }]); }
        return null; }
      // a pattern: what comes next, or the rule
      { const nx = /\bcomes? next\b/i.test(t), rl = /\b(?:rule|repeat|pattern)\b/i.test(t); if (nx || rl) { const lw = s => s.toLowerCase().replace(/\b(?:and|then|a|the)\b/g, ' ').replace(/[^a-z, ]/g, '').split(',').map(x => x.trim()).filter(Boolean);
          const sq = (t.match(/^((?:[A-Za-z]+, ?){2,}[A-Za-z]+)/) || [])[1], seq = sq ? lw(sq) : [], per = v => { for (let L = 1; L <= v.length / 2 + 0.5; L++) if (L > 1 && v.every((x, i) => i < L || x === v[i - L])) return L; return 0; };
          if (nx && seq.length > 3) { const L = per(seq), w = L && seq[seq.length % L]; if (!L || (at && !at.toLowerCase().includes(w))) return null; const core = seq.slice(0, L), items = rows[0].filter(c => !c.L), ok = items.length >= seq.length; if (!ok) return null; const I = items.slice(0, seq.length), same = I.every((c, i) => i < L || c.sig === I[i - L].sig); if (!same) return null; const pick = lettered.concat(rows.slice(1).flat()).find(c => { const s = (c.card && c.inn.length ? c.inn.map(i => i.sig).join('|') : c.sig); return s === I[seq.length % L].sig; }), grp = []; for (let i = 0; i + L <= seq.length; i += L) { const a = I[i], b = I[i + L - 1], y = Math.min(...I.slice(i, i + L).map(c => c.y)); grp.push([a.x, y, b.x + b.w - a.x, Math.max(...I.slice(i, i + L).map(c => c.y + c.h)) - y, grp.length % 2 ? 'g' : 'o']); }
            return mk('next', eqT('Next:', w), [{ say: `Say it: ${seq.join(', ')} …`, D: base({}) }, { say: `Find the part that comes again:<br>${B(core.join(', '))}.`, D: base({ ring: grp }), mv: [['draw', 'rg', { gap: 600 }]] }, { say: `Start the part again.<br>Next is ${SPA(w)}.${one(pick)}` + end(`The rule is ${core.join(', ')}, again and again.`, `${core.map(x => B(x)).join(', ')}. Next: ${B(w)}.`), D: base({ ring: grp.concat(pick ? [rg(pick, 'a')] : []), ft: { t: `next: ${w}`, k: 'a' } }), mv: [['draw', `rg${grp.length}`], ['in', 'cap']] }].map(x => { x.D = Object.assign({ ft: { t: '', k: 'n' } }, x.D); return x; })); }
          if (nx && !seq.length && at) { const f = rows.find(r => r.length > 4) || [], q = f.findIndex(c => c.tx === '?'), I = f.slice(0, q), S0 = I.map(c => c.sig), L = q > 3 ? per(S0) : 0, w = bare(at.split('.')[0]); if (!L || !w || w.split(' ').length > 2) return null; const want = I[I.length % L], ch = T.filter(c => !I.includes(c) && c.tx !== '?'), pk = ch.find(c => c.sig === want.sig || c.inn.some(i => i.sig === want.sig)) || (ch.length === 2 && ch.filter(c => c.col === want.col).length === 1 && ch.find(c => c.col === want.col)); if (ch.length && !pk) return null; const grp = []; for (let i = 0; i + L <= I.length; i += L) { const G = I.slice(i, i + L), y = Math.min(...G.map(c => c.y)); grp.push([G[0].x, y, G[L - 1].x + G[L - 1].w - G[0].x, Math.max(...G.map(c => c.y + c.h)) - y, grp.length % 2 ? 'g' : 'o']); }
            return mk('next', eqT('Next:', w), [{ say: 'Point to each one. Say its name.', D: base({}) }, { say: 'Find the part that comes again.', D: base({ ring: grp }), mv: [['draw', 'rg', { gap: 600 }]] }, { say: `Start the part again.<br>Next is the ${SPA(w)}.` + end('The part comes again in the same order.', `The ${B(w)} comes next.`), D: base({ put: pk ? null : [[want.x, want.y, want.w, want.h], [f[q].x, f[q].y, f[q].w, f[q].h]], ring: grp.concat([rg(pk || f[q], 'a')]), ft: { t: `next: ${w}`, k: 'a' } }), mv: [['draw', `rg${grp.length}`], ['pop', 'put'], ['in', 'cap']] }].map(x => { x.D = Object.assign({ ft: { t: '', k: 'n' } }, x.D); return x; })); }
          const src = (t.match(/\brule is ([a-z]+(?:, ?[a-z]+)+)/i) || at.match(/\brule is ([a-z]+(?:, ?[a-z]+)+)/i) || at.match(/^(?:yes: )?([a-z]+(?:, ?[a-z]+)+)/i) || t.match(/: ([a-z]+(?:, ?[a-z]+)+)/i) || [])[1]; if (!src || /circle|color your|draw/i.test(t) || /around the plate|not yet/i.test(at)) return null; const core = lw(src), k = core.length; if (k < 2 || k > 4 || new Set(core).size < 2) return null;
          const it = rows.slice().sort((a, b) => b.length - a.length)[0].filter(c => !c.L && !c.tx); let I = null; for (let s = 0; s + 2 * k <= it.length && !I; s++) { const v = it.slice(s, it.length); const q = v.length - v.length % k, u = v.slice(0, q); if (u.every((c, i) => i < k || c.sig === u[i - k].sig) && core.every((x, i) => core.every((y, j) => (x === y) === (u[i].sig === u[j].sig)))) I = u; if (s > 1) break; } if (!I) return null;
          const grp = []; for (let i = 0; i < I.length; i += k) { const G = I.slice(i, i + k), y = Math.min(...G.map(c => c.y)); grp.push([G[0].x, y, G[k - 1].x + G[k - 1].w - G[0].x, Math.max(...G.map(c => c.y + c.h)) - y, (i / k) % 2 ? 'g' : 'o']); }
          const nm = core.join(', '); return mk('rule', eqT('Rule:', nm), [{ say: 'Point to each one. Say its name.', D: base({}) }, { say: `Find the part that comes again.<br>Ring it one time.`, D: base({ ring: grp.slice(0, 1) }), mv: [['draw', 'rg']] }, { say: 'It comes again, and again.', D: base({ ring: grp }), mv: [['draw', 'rg', { gap: 600 }]] }, { say: `The rule is ${SPA(nm)}.` + end('A rule comes again in the same order.', `My rule is ${core.map(x => B(x)).join(', ')}.`), D: base({ ring: grp, ft: { t: nm, k: 'a' } }), mv: [['in', 'cap']] }].map(x => { x.D = Object.assign({ ft: { t: '', k: 'n' } }, x.D); return x; })); } }
      return null;
    }
    // "Draw 1 counter for each apple": a counter under each one
    function each(P, k, col, n) {
      if (!A() || !A().kit || !P) return null; const m = String(P.text || '').match(/\bdraw (?:1|one) counter for each ([a-z]+)/i), r = +(String(P.work || '').match(/^(\d+) counters?/) || [])[1]; if (!m || !n || n > 10 || r !== n) return null; A().looks = A().looks || {}; A().looks.each = eachScene; const E = TK.EQ, nm = m[1].toLowerCase(), ns = nm.replace(/([^s])$/, '$1s'), D = o => Object.assign({ look: 'each', k, c: col, n }, o);
      return { kind: 'each1', eq: d => `<b>${n} ${ns}:</b> ${E.a(`${n} counters`, d)}`, steps: A().steps([{ say: `Look at the ${ns}.`, D: D({ m: 0 }) }, { say: `Put 1 counter under 1 ${nm}.`, D: D({ m: 1 }), mv: [['pop', 'ct']] }, { say: `Do it again for each ${nm}.`, D: D({ m: n }), mv: [['pop', 'ct', { gap: 420 }]] }, { say: `Count the counters: ${SPA(n)}.` + E.end(`Each ${nm} has 1 counter. None are left out.`, `${B(n)} ${ns}. ${B(n)} counters.`), D: D({ m: n, num: 1 }), mv: [['pop', 'nm', { gap: 350 }], ['in', 'cap']] }]) };
    }
    function eachScene(D, w, h) {
      const { chip } = A().kit, e1 = v => (+v).toFixed(1), fs = clamp(Math.min(w / 22, h / 9), 19, 32), R = D.n > 5 ? 2 : 1, cap = fs * 1.35 + 14, z = Math.min((w - 60) / 5, (h - cap - 24) / R / 1.9, 130), W0 = Math.min(5, D.n) * z, y0 = (h - cap - R * z * 1.9) / 2; let g = `<rect x="${e1((w - W0) / 2 - 16)}" y="${e1(y0 - 6)}" width="${e1(W0 + 32)}" height="${e1(R * z * 1.9 + 12)}" rx="18" fill="#fbfaf7" stroke="#e5ded1" stroke-width="2"/>`;
      for (let i = 0; i < D.n; i++) { const x = (w - W0) / 2 + (i % 5 + 0.5) * z, y = y0 + Math.floor(i / 5) * z * 1.9; g += W2.pic(D.k, D.c, x - z * 0.44, y + z * 0.04, z * 0.88); if (i < D.m) g += `<circle data-m="ct${i}." cx="${e1(x)}" cy="${e1(y + z * 1.36)}" r="${e1(z * 0.34)}" fill="#e07a1f" stroke="rgba(0,0,0,.35)" stroke-width="2"/>`; if (D.num) g += `<text data-m="nm${i}." x="${e1(x)}" y="${e1(y + z * 1.37)}" text-anchor="middle" dominant-baseline="central" font-size="${e1(z * 0.36)}" font-weight="800" fill="#fff">${i + 1}</text>`; }
      if (D.num) g += chip('cap', w / 2, h - 8 - fs * 0.7, `${D.n} counters`, fs, 'a'); return { svg: g, W: w, H: h };
    }
    const safe = f => (...a) => { try { return f(...a); } catch (e) { if (window.__geoErr) window.__geoErr(e); return null; } };
    return { plan: safe(plan), each: safe(each), read, rowsOf };
  })();
  window.AwsajPick = PICK;
  const def = {
    // Show me with the set-up's own picture (apples stay apples); each part gets a coloured tile
    demo(ctx, P) { const d = def.demo0(ctx, P); if (d) return d; const s0 = ctx.start ? JSON.parse(ctx.start) : ctx.s, i0 = s0.it[0]; return PICK.plan(P) || (i0 && s0.it.every(x => x.k === i0.k && x.c === i0.c) ? PICK.each(P, i0.k, i0.c, s0.it.length) : null); },
    demo0(ctx, P) {
      const C = window.AwsajCount, s0 = ctx.start ? JSON.parse(ctx.start) : ctx.s, n = s0.it.length, i0 = s0.it[0]; if (!n) return null;
      const gr = []; s0.it.forEach(x => { const k = x.k + x.c, g = gr.find(y => y.id === k); if (g) g.n++; else gr.push({ id: k, k: x.k, c: x.c, n: 1 }); });
      const R = C.read(P), t = R.q.replace(/\s+/g, ' '), one = gr.length === 1, w = one ? [i0.k, nameP(i0.k).toLowerCase()] : ['one', 'things'], yes = /\byes\b/i.test(R.at), no = /\bno\b/i.test(R.at);
      ctx._obk = s0.it.map(x => [x.k, x.c]); ctx._obg = null; ctx._obp = 0;
      // "Can each dog have a bone?": 1 to 1
      const ea = t.match(/\b(?:can|for) each ([a-z]+)/i);
      if (ea && gr.length === 2) { const x = ea[1].toLowerCase(), y = (t.match(/\bhave (?:a|an|1|the) ([a-z]+)/i) || t.match(/\b(seat|hat|cup)s?\b/i) || [0, gr[1].k])[1].toLowerCase(), a = gr[0].n, b = gr[1].n, ok = b >= a;
        if ((yes || no) && yes !== ok) return null; const J = { kind: 'match', a, b, x, y, yes: ok }, sc = C.scenes(J, w), is = (g, q) => g.k === q || (g.k === 'teddy' && /^(bear|child)$/.test(q)); ctx._obg = gr.map((g, i) => is(g, i ? y : x) ? [g.k, g.c] : null);        // a picture that is not the word: a plain counter
        ctx._obp = 1; return sc && C.fromScenes(J, sc); }
      // "Circle the greatest group": count each group, then look for the number
      const mo = t.match(/\b(greatest|most|smallest|fewest)\b/i);
      if (mo && gr.length > 1 && gr.length < 5 && gr.every(g => g.n <= 10)) { const lo = /^[sf]/i.test(mo[1]), v = gr.map(g => g.n), r = lo ? Math.min(...v) : Math.max(...v), i = v.indexOf(r), L = 'ABCD'[i];
        if (v.lastIndexOf(r) !== i || (R.at && !new RegExp('^' + L + '\\b|\\b' + r + '\\b').test(R.at))) return null; ctx._obg = gr.map(g => [g.k, g.c]);
        const abc = /\b[AB]\b/.test(R.at + ' ' + t), it = []; gr.forEach((g, q) => { for (let e = 0; e < g.n; e++) it.push({ id: q * 20 + e, at: e, g: q, c: '' }); }); const D0 = { lay: 'rows', k: gr.length, m: Math.max(...v), it, lab: {} }, D1 = Object.assign({}, D0, { lab: Object.assign({}, v.map(x => [x, ''])) }), D2 = Object.assign({}, D1, { it: it.map(x => Object.assign({}, x, x.g === i ? { c: 'a' } : null)), lab: Object.assign({}, v.map((x, q) => [x, q === i ? 'a' : ''])) }), wd = lo ? 'smallest' : 'greatest';
        return C.fromScenes({ kind: 'most', v, r, sup: wd }, [{ say: 'Look at each group. Touch and count.', D: D0 }, { say: `The groups have ${v.slice(0, -1).join(', ')} and ${v[v.length - 1]}.`, D: D1 }, { say: `The ${wd} number is ${C.SP('a', r)}.${abc ? ` It is group ${C.SP('a', L)}.` : ''}`, D: D2 }]); }
      // "Count each group. Find the total."
      const all = /^\s*Count\. How many\?\s*$/.test(P.text || '') && String(P.work || '').trim() === String(n);      // 2 balls and 3 cars: how many things
      if ((all || /\b(?:each group|total|tally|how many (?:of )?each)\b/i.test(t)) && gr.length > 1 && gr.length < 5 && gr.every(g => g.n <= 10) && (all || gr.every(g => new RegExp('\\b' + g.n + '\\b').test(R.at)))) { const v = gr.map(g => g.n), tot = v.reduce((x, y) => x + y, 0), wt = all || /total|in all/i.test(t); if (/\b(?:more|fewer)\b/i.test(t) || (R.at.match(/\d+/g) || []).length > v.length + (wt ? 1 : 0)) return null; if (wt && !all && !new RegExp('\\b' + tot + '\\b').test(R.at)) return null; ctx._obg = gr.map(g => [g.k, g.c]);
        const it = []; gr.forEach((g, q) => { for (let e = 0; e < g.n; e++) it.push({ id: q * 20 + e, at: e, g: q, c: '' }); }); const D0 = { lay: 'rows', k: gr.length, m: Math.max(...v), it, lab: {} }, S = [{ say: 'Look at each group.', D: D0 }];
        v.forEach((x, q) => { const L = {}; v.slice(0, q + 1).forEach((y, e) => { L[e] = [y, 'a']; }); if (q === v.length - 1 || v.length < 4) S.push({ say: `Count group ${q + 1}: ${C.SP('a', x)}.`, D: Object.assign({}, D0, { lab: L, it: it.map(z => z.g <= q ? Object.assign({}, z, z.g === q ? { n: z.at + 1 } : null) : z) }) }); });
        if (wt) S.push({ say: `Add: ${v.join(' + ')} = ${C.SP('a', tot)}.`, D: Object.assign({}, S[S.length - 1].D, { it }) });
        return C.fromScenes({ kind: 'each', v, r: tot, wt }, S); }
      if (gr.length === 2 && (C.jobs(P, { a: gr[0].n, b: gr[1].n })[0] || {}).kind === 'more') ctx._obg = gr.map(g => [g.k, g.c]);
      const inG = C.jobs(P).find(J => J.kind === 'count' && J.n !== n), g1 = inG && gr.find(g => g.n === inG.n && new RegExp(/^(ball|counter)$/.test(g.k) ? 'ball|counter|circle' : g.k === 'cube' ? 'cube|square' : g.k, 'i').test(t));
      if (g1) { ctx._obk = [[g1.k, g1.c]]; return C.fromScenes(inG, C.scenes(inG, w)); }
      return C.things(ctx, P, w, J => /^(count|groups)$/.test(J.kind) ? n === J.n : J.kind === 'skip' ? !(n % J.d) && (!J.last || J.last === n) && (J.n = n) : J.kind === 'ord' || J.kind === 'more' || one || n === J.r || n === J.a || n === J.w, { set: gr.length === 2 ? { a: gr[0].n, b: gr[1].n } : { n } });
    },
    fromProb(c, P) { const C = window.AwsajCount, v = C && C.load(P, c, 'v'); if (!v || v.b != null || v.a > 30 || v.a < 1) return null;
      const one = Array.isArray(c.items) ? (c.items.length === 1 ? c.items[0] : null) : c; if (!one || one.n == null || +one.n === v.a) return null;
      return { k: 'objects', kind: one.kind, color: one.color, size: one.size, n: v.a }; },
    key: 'objects', title: 'Picture counters', icon: '🍎', place: 'split', kit: 'Counting', headH: 0, winId: 'p-objects', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.58, 900),
    init(cfg) {
      let items = Array.isArray(cfg.items) ? cfg.items : cfg.n != null ? [{ kind: cfg.kind, n: cfg.n, color: cfg.color, size: cfg.size }] : cfg.kind ? [{ kind: cfg.kind, n: 5, color: cfg.color }] :
        [{ kind: 'apple', n: 2 }, { kind: 'ball', n: 2, color: 'blue' }, { kind: 'teddy', n: 1 }, { kind: 'ball', n: 1, color: 'yellow', size: 'small' }, { kind: 'apple', n: 1, size: 'small' }];
      if (!cfg.own && (cfg.items || cfg.kind || cfg.n != null)) items = window.AwsajSlide && window.AwsajSlide.instead(items) || items;      // the slide's own cats, not the set-up's teddies
      if (!cfg.own && items.length === 1 && items[0] && items[0].kind === 'cube' && !items[0].color) { const c = window.AwsajSlide && window.AwsajSlide.hue(); if (c) items = [Object.assign({}, items[0], { color: c })]; }
      const it = [], tray = []; let id = 0;
      items.forEach(o => { if (!o || typeof o !== 'object') return; const k = kindOf(o.kind), c = colOf(k, o.color), z = o.size === 'small' ? SMALL : BIG;
        if (!tray.some(t => t.k === k && t.c === c)) tray.push({ k, c });
        for (let i = 0; i < clamp(int(o.n, 1), 0, MAX - it.length); i++) it.push({ id: id++, k, c, z }); });
      if (!tray.length) tray.push({ k: 'apple', c: colOf('apple') });
      const s = { it, nid: id, tray: tray.slice(0, 7), hoops: !!cfg.hoops }; layout(s); return s;
    },
    fix(ctx) { const s = ctx.s; s.it = s.it || []; s.tray = s.tray || []; s.nid = Math.max(s.nid || 0, ...s.it.map(x => x.id + 1), 0); },
    read(ctx) {
      const s = ctx.s, out = [], kinds = [...new Set(s.it.map(x => x.k))];
      if (!s.hoops && kinds.length > 1 && kinds.length <= 3) kinds.forEach(k => out.push({ k: 'k_' + k, label: nameP(k), val: String(s.it.filter(x => x.k === k).length), small: true }));
      if (s.hoops) [1, 2].forEach(h => out.push({ k: 'h' + h, label: h === 1 ? 'Red hoop' : 'Blue hoop', val: String(s.it.filter(x => inHoop(s, x) === h).length), small: true }));
      out.push({ k: 'n', label: 'How many?', val: String(s.it.length), big: true });
      return out;
    },
    // what the model shows (tools_touch_test): the counts on show (the pictures are counted, never written)
    shows(ctx) { return def.read(ctx).filter(r => ctx.shown(r.k)).map(r => r.val); },
    // Show steps: count the pictures one at a time (a few at a time when there are many), kind by kind, each lit, with the
    // count so far; the last step is how many in all
    steps(ctx) {
      const s = ctx.s, n = s.it.length; if (!n) return [];
      const kinds = [...new Set(s.it.map(x => x.k))], each = !s.hoops && kinds.length > 1 && kinds.length <= 3 ? kinds : [];
      const one = k => k === 'teddy' ? 'teddy' : k, per = Math.max(1, Math.ceil(n / 10)), out = [];
      let at = 0;
      kinds.forEach(k => {
        const its = s.it.filter(x => x.k === k);
        for (let i = 0; i < its.length; i += per) {
          const e = Math.min(its.length, i + per), m = e - i, last = e === its.length, t0 = at; at += m;
          let say = `${m} ${m === 1 ? one(k) : nameP(k).toLowerCase()}: ${t0 ? `${t0} + ${m} = ${at}` : m}`;
          if (last && each.length) say += `. ${its.length} ${its.length === 1 ? one(k) : nameP(k).toLowerCase()}`;
          out.push({ say, hi: its.slice(i, e).map(x => `[data-it="${x.id}"]`), run: last && each.includes(k) ? S => { S.rev['k_' + k] = true; } : null });
        }
      });
      const L = out[out.length - 1], r0 = L.run;
      L.say += each.length ? `. ${each.map(k => s.it.filter(x => x.k === k).length).join(' + ')} = ${n} in all` : `. ${n} in all`;
      L.run = S => { if (r0) r0(S); S.rev.n = true; };
      return out;
    },
    // the picked picture's kind (the last one added when nothing is picked)
    cur(ctx) {
      const s = ctx.s, id = ctx.sel && ctx.sel.ids && ctx.sel.ids[0], it = s.it.find(x => x.id === id);
      if (it) return { k: it.k, c: it.c, z: it.z, it };
      const l = s.it[s.it.length - 1] || s.tray[0] || { k: 'apple', c: colOf('apple') }; return { k: l.k, c: l.c, z: l.z || BIG };
    },
    controls(ctx) {
      const s = ctx.s, C = this.cur(ctx), same = x => x.k === C.k && x.c === C.c, m = s.it.filter(same).length, keep = () => { if (C.it) ctx.sel = { ids: [C.it.id] }; };
      const ic = `<svg viewBox="0 0 100 100" width="44" height="44" xmlns="${NS}" aria-hidden="true">${W2.pic(C.k, C.c, 2, 2, 96)}</svg>`;
      return [
        { t: 'step', k: 'kind', label: nameP(C.k), val: m, html: ic, min: 0, max: MAX - (s.it.length - m),
          inc: () => { keep(); return this.add(ctx, C.k, C.c, C.z) ? undefined : false; },
          dec: () => { const l = [...s.it].reverse().find(x => same(x) && !(C.it && x.id === C.it.id)) || [...s.it].reverse().find(same); if (!l) return false; if (C.it && l.id === C.it.id) ctx.sel = null; else keep(); this.take(ctx, [l.id]); } },
        { t: 'btn', k: 'line', label: 'Line them up', html: 'Line up', ic: 'split', dis: !s.it.length, why: 'The mat is empty', run: () => { keep(); s.it.sort((a, b) => (a.k > b.k) - (a.k < b.k) || (a.c > b.c) - (a.c < b.c) || b.z - a.z); layout(s); } },
        C.it ? { t: 'btn', k: 'size', label: C.it.z > SMALL ? 'Make it small' : 'Make it big', html: C.it.z > SMALL ? 'Small' : 'Big', ic: C.it.z > SMALL ? 'minus' : 'plus', run: () => { keep(); C.it.z = C.it.z > SMALL ? SMALL : BIG; } } : null,
        { t: 'btn', k: 'hoops', label: 'Sorting hoops', ic: 'join', opt: true, on: !!s.hoops, run: () => { s.hoops = !s.hoops; } },
        { t: 'btn', k: 'clear', label: 'Take them all away', ic: 'trash', opt: true, dis: !s.it.length, why: 'The mat is empty', run: () => { s.it = []; s.col = {}; ctx.sel = null; } },
      ];
    },
    summary: ctx => { const s = ctx.s; return { n: s.it.length, kinds: s.it.map(x => x.k), hoops: s.hoops, inHoops: s.it.map(x => inHoop(s, x)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      if (window.AwsajArr && window.AwsajArr.draw(ctx, 'The picture')) return;
      const PK = ctx._obk || [['apple', colOf('apple')]];
      if (window.AwsajCount.scene(ctx, { pic: (c, t) => { if (ctx._obp && t.g != null && ctx._obg && !ctx._obg[t.g]) return `<circle r="34" fill="${window.AwsajCount.COL[t.g ? 'g' : 'o']}"/>`; const [k, col] = (ctx._obg && t.g != null && ctx._obg[t.g]) || PK[t.id % PK.length]; return W2.pic(k, col, -39, -39, 78); } })) return;
      const { s, v } = ctx, sel = new Set(ctx.sel && ctx.sel.ids || []), hh = ctx._hh = H(s, ctx.room ? ctx.room() : null);
      let g = `<rect class="w2-tray" x="6" y="6" width="${W - 12}" height="${TRAY - 12}" rx="18"/>` +
        `<rect class="w2-mat" data-mat="1" x="6" y="${TRAY + 6}" width="${W - 12}" height="${hh - TRAY - 12}" rx="18"/>`;
      const ty = (TRAY - TB) / 2;
      s.tray.forEach((t, i) => { const x = 18 + i * TP; g += `<g data-tray="${i}"><rect class="w2-hit" x="${x - 6}" y="${ty - 6}" width="${TB + 12}" height="${TB + 12}" rx="14"/>${W2.pic(t.k, t.c, x, ty, TB)}</g>`; });
      if (s.tray.length < 7) { const x = 18 + s.tray.length * TP; g += `<g data-trayadd="1" class="ob-add"><rect class="w2-hit" x="${x - 6}" y="${ty - 6}" width="${TB + 12}" height="${TB + 12}" rx="14"/>` +
        `<rect x="${x}" y="${ty}" width="${TB}" height="${TB}" rx="14" fill="none" stroke="currentColor" stroke-width="3" stroke-dasharray="8 6" opacity=".6"/>` +
        `<path d="M${x + TB / 2} ${ty + 24}v${TB - 48}M${x + 24} ${ty + TB / 2}h${TB - 48}" stroke="currentColor" stroke-width="7" stroke-linecap="round"/></g>`; }
      if (s.hoops) HOOPS.forEach(([hx, h]) => { g += `<ellipse class="ob-hoop h${h}" cx="${hx}" cy="${HY}" rx="${HRX}" ry="${HRY}"/>`; });
      s.it.forEach(it => {
        g += `<g class="ob-it${sel.has(it.id) ? ' sel' : ''}" data-it="${it.id}"><rect class="w2-hit${sel.has(it.id) ? ' hi' : ''}" x="${it.x - it.z / 2 - 4}" y="${it.y - it.z / 2 - 4}" width="${it.z + 8}" height="${it.z + 8}" rx="14"/>${W2.pic(it.k, s.col[it.id] || it.c, it.x - it.z / 2, it.y - it.z / 2, it.z)}</g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${hh}" xmlns="${NS}" role="img" aria-label="${s.it.length} pictures">${g}</svg>`;
      size(ctx, W, hh);
    },
    add(ctx, k, c, z, x, y) {
      const s = ctx.s; if (s.it.length >= MAX) { ctx.toast(`Up to ${MAX} pictures`); return false; }
      const it = { id: s.nid++, k, c, z: z || BIG, x, y }; s.it.push(it);
      if (x == null) { const last = s.it.length - 1; let px = 20, py = TRAY + 20; for (let tries = 0; tries < 400; tries++) { const cx = px + it.z / 2, cy = py + it.z / 2; if (!s.it.some(o => o !== it && Math.abs(o.x - cx) < (o.z + it.z) / 2 + 6 && Math.abs(o.y - cy) < (o.z + it.z) / 2 + 6)) { it.x = cx; it.y = cy; break; } px += 40; if (px + it.z > W - 20) { px = 20; py += 40; } } void last; }
      return it;
    },
    take(ctx, ids) { const s = ctx.s; s.it = s.it.filter(x => !ids.includes(x.id)); ids.forEach(i => delete s.col[i]); },
    parts: '[data-it], [data-tray], [data-trayadd]',
    partLabel: (ctx, el) => { if (el.dataset.trayadd) return 'Add a picture to the tray'; if (el.dataset.tray) { const t = ctx.s.tray[+el.dataset.tray]; return 'Tray: ' + (t ? t.k : 'picture'); } const it = ctx.s.it.find(x => x.id === +el.dataset.it); return it ? 'A ' + it.k : 'A picture'; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-it]'); return c ? 'o' + c.dataset.it : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!ctx.s.it.some(x => x.id === i)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    // the next picture kind that is not in the tray yet
    nextKind(s) { return W2.KINDS().map(kindOf).find(k => !s.tray.some(t => t.k === k)); },
    // a tap acts at once (no pop-up): a tray picture puts one on the mat, the dashed + adds a kind to the tray, a picture
    // on the mat is picked (its − / + and size under the picture), the mat unpicks
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, it = el.closest && el.closest('[data-it]'), tr = el.closest && el.closest('[data-tray]');
      if (it) { const id = +it.dataset.it; ctx.sel = ctx.sel && ctx.sel.ids && ctx.sel.ids[0] === id ? null : { ids: [id] }; return ctx.draw(); }
      if (el.closest && el.closest('[data-trayadd]')) { const k = this.nextKind(s); if (!k || s.tray.length >= 7) return ctx.toast('The tray is full'); return ctx.act(() => { s.tray.push({ k, c: colOf(k) }); }); }
      if (tr) { const t = s.tray[+tr.dataset.tray]; if (!t) return; return ctx.act(() => { const o = this.add(ctx, t.k, t.c, BIG); if (!o) return false; ctx.sel = { ids: [o.id] }; }); }
      if (ctx.sel) { ctx.sel = null; ctx.draw(); }
    },
    mount(ctx) {
      const { v } = ctx;
      const where = p => p[0] < 0 || p[0] > W || p[1] < 0 || p[1] > (ctx._hh || H(ctx.s)) ? 'off' : p[1] < TRAY ? 'tray' : 'mat';
      const fitX = (x, z) => clamp(x, 14 + z / 2, W - 14 - z / 2), fitY = (y, z) => clamp(y, TRAY + 14 + z / 2, (ctx._hh || H(ctx.s)) - 10 - z / 2);
      W1.gestures(ctx, {
        grab: el => { const it = el.closest && el.closest('[data-it]'), tr = el.closest && el.closest('[data-tray]'); return it ? { id: +it.dataset.it } : tr ? { tray: +tr.dataset.tray } : null; },
        lift: (ref, on) => { if (ref.id != null) { const el = v.box.querySelector(`[data-it="${ref.id}"]`); if (el) el.classList.toggle('sel', on); } },
        over: (ref, p) => { const w = where(p), s = ctx.s; v.box.querySelectorAll('.ob-hoop').forEach((e, i) => e.classList.toggle('hi', w === 'mat' && inHoop(s, { x: p[0], y: p[1] }) === i + 1));
          return ref.tray != null ? (w === 'mat' ? { text: 'Put it on the mat', go: true } : null) : w === 'mat' ? { text: s.hoops && inHoop(s, { x: p[0], y: p[1] }) ? 'Put it in the hoop' : 'Move it', go: true } : { text: 'Take it away' }; },
        drop: (ref, p) => {
          const w = where(p), s = ctx.s;
          if (ref.tray != null) { if (w !== 'mat') return ctx.draw(); const t = s.tray[ref.tray]; return ctx.act(() => this.add(ctx, t.k, t.c, BIG, fitX(p[0], BIG), fitY(p[1], BIG))); }
          if (w !== 'mat') return ctx.act(() => this.take(ctx, [ref.id]));
          ctx.act(() => { const it = s.it.find(x => x.id === ref.id); if (!it) return false; it.x = fitX(p[0], it.z); it.y = fitY(p[1], it.z); s.it.splice(s.it.indexOf(it), 1); s.it.push(it); });
        },
        noRing: () => true,
      });
    },
    itC(ctx, i) { const it = ctx.s.it[clamp(i, 0, ctx.s.it.length - 1)]; return it ? P2S(ctx, it.x, it.y) : null; },
    trayC(ctx, i) { return P2S(ctx, 18 + i * TP + TB / 2, TRAY / 2); },
    help: [
      { demo: 'tap', say: 'Tap a picture in the tray to put one on the mat.', show: ctx => ({ tap: true, pts: [def.trayC(ctx, 0)] }) },
      { demo: 'drag', say: 'Or drag a picture from the tray onto the mat.', show: ctx => ({ pts: [def.trayC(ctx, 0), P2S(ctx, 400, TRAY + 200)] }) },
      { demo: 'tap', say: 'Tap a picture on the mat, then use − and + under the picture.', show: ctx => ({ tap: true, pts: [def.itC(ctx, 0) || def.trayC(ctx, 0)] }) },
      { demo: 'drag', say: 'Drag a picture back to the tray to take it away.', show: ctx => ({ pts: [def.itC(ctx, 0) || P2S(ctx, 400, TRAY + 200), def.trayC(ctx, 0)] }) },
      { demo: 'tap', say: 'The gear has sorting hoops. Drag pictures into a hoop.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
      { demo: 'field', say: 'Tap the ? to see how many.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Ask students to count by touching each picture once; Line them up makes it easier.',
      'Ask "How many apples? How many balls? How many in all?" before tapping each ?.',
      'Sorting hoops (the gear): drag pictures into the red or blue hoop; the readings count each hoop.',
      'Make some pictures small (tap one, then Make it small) to sort by size.'],
    coach: [
      { at: ctx => R2S(ctx, 12, (TRAY - TB) / 2 - 6, TB + 12, TB + 12), say: 'Tap or drag a picture from the tray onto the mat.', side: 'below' },
      { at: ctx => { const it = ctx.s.it[0]; return it ? R2S(ctx, it.x - it.z / 2, it.y - it.z / 2, it.z, it.z) : null; }, say: 'Tap a picture, then use − and + under the picture.', side: 'below' },
      HELPBTN],
    inHoop,
  };
  TK.define(def);
})();
