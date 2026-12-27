/* Show answer finishes the picture (Tim, 25 Dec): the hands on the clock, the bars, the lines that match, the shaded parts, and a red
   ring round the right choice. magic.js calls draw() when Show answer opens on a slide and clear() when it closes.
   The marks and choices are made ahead of time by lessons/_kit/show_pics/build_show_pics.js, one file for each grade:
     showpic/<grade>.json = {lesson id: {key: {m: [marks], n: which picture (0), u: one line-width unit, more: [[picture, marks, unit]] for an exit ticket with 2 pictures, p: [right choices], x: [crossed out], w: [words on the writing lines]}}}
   The key is made from the slide's words, its answer, its choices and its pictures, so a changed slide shows no old marks:
   run the build again. Marks are in the picture's own viewBox units (the "own" marks of cpa_types.js, plus hand, hub and c). */
'use strict';
(function () {
  const NS = 'http://www.w3.org/2000/svg', RED = '#C62828';
  const C = { r: RED, b: '#1565C0', g: '#2E7D32', k: '#222', o: '#EF6C00', y: '#F2C300', p: '#6A1B9A', w: '#fff', n: '#222', m: '#777' };
  const PAINT = { r: '#D62828', b: '#2F6FD1', g: '#3F9B3A', y: '#F2C300', o: '#F28C28', p: '#7C4DBC' };
  const UI = '.answer, .kd, button, .pm, .ps-layer, .cpa-pill, .cpa-chips, .fbb, .ps-btn, .wansv, .bar, .badge, [data-mg]';
  const DRAWN = 'path, rect, circle, ellipse, line, polygon, polyline, text, image, use';
  const pics = sec => [...sec.querySelectorAll('svg')].filter(v => !(v.parentElement && v.parentElement.closest('svg')) && !v.closest(UI));
  const choices = sec => [...sec.querySelectorAll('.spick, .sch')].filter(e => !e.closest('.answer'));
  // where each part of the pictures is, as a short code (colors are left out: Magic color changes them)
  function hash(sec) {
    let h = 5381; const add = t => { for (let i = 0; i < t.length; i++) h = (Math.imul(h, 33) ^ t.charCodeAt(i)) >>> 0; };
    pics(sec).forEach(v => { add('|'); v.querySelectorAll('*').forEach(e => {
      if (e.closest('[data-mg]') || !/^(path|rect|circle|ellipse|line|polygon|polyline|text|image|use)$/.test(e.tagName)) return;
      add(e.tagName); ['d', 'points', 'x', 'y', 'cx', 'cy', 'r', 'x1', 'y1', 'x2', 'y2', 'width', 'height'].forEach(a => { const s = e.getAttribute(a); if (s) add(s); });
      if (e.tagName === 'text') add(e.textContent.trim());
    }); });
    choices(sec).forEach(e => add('~' + e.textContent.replace(/\s+/g, ' ').trim()));
    return h.toString(36);
  }

  function svgOf(marks, u) {
    let m = ''; const col = (c, d) => C[c] || (/^#/.test(c) ? c : d) || RED;   // a letter, or the slide's own color as #rrggbb (colors.json)
    // lines of one color drawn after each other (a shape colored in with many lines): all their white edges go under all of them
    let edge = '', ink = '', inkCol = ''; const flush = () => { m += edge + ink; edge = ink = inkCol = ''; };
    const seg = (d, stroke, w) => { if (stroke !== inkCol) flush(); inkCol = stroke; const p = (c, o, z) => `<path d="${d}" fill="none" stroke="${c}"${o} stroke-width="${z}" stroke-linecap="round" stroke-linejoin="round"/>`; edge += p('#fff', ' stroke-opacity=".85"', w + 3.5 * u); ink += p(stroke, '', w); return ''; };
    // a jump with an open arrow at its end: the same filled head as the number line jumps on the slides (lessons/_kit/jump_heads.py),
    // its tip where the jump lands, pointing the way the curve comes in
    const N = '(-?[\\d.]+)', S = '[ ,]+', JUMP = new RegExp('^M' + N + S + N + ' ?Q' + N + S + N + S + N + S + N + ' ?M' + N + S + N + ' ?(?:L' + N + S + N + ' ?L|l)[^A-Za-z]+(?:M[^A-Za-z]+l[^A-Za-z]+)?$');
    const jump = (d, stroke) => { const m = JUMP.exec(d); if (!m) return false; const [x1, y1, cx, cy, x2, y2, , , tx, ty] = m.slice(1).map(Number); if (m[9] && Math.hypot(tx - x2, ty - y2) > 6 * u) return false;
      const at = k => [(1 - k) ** 2 * x1 + 2 * k * (1 - k) * cx + k * k * x2, (1 - k) ** 2 * y1 + 2 * k * (1 - k) * cy + k * k * y2], H = Math.min(17 * u, Math.hypot(x2 - x1, y2 - y1) * .45);
      let k = 1; while (k > .3 && Math.hypot(x2 - at(k)[0], y2 - at(k)[1]) < H) k -= .02;
      const [bx, by] = at(k), l = Math.hypot(x2 - bx, y2 - by) || 1, ux = (x2 - bx) / l, uy = (y2 - by) / l, w = H * .48, f = n => n.toFixed(1);
      const [ex, ey] = at(Math.min(1, k + .04)); seg(`M${x1} ${y1}Q${f(x1 + (cx - x1) * k)} ${f(y1 + (cy - y1) * k)} ${f(ex)} ${f(ey)}`, stroke, 5 * u);
      const h = `M${f(x2)} ${f(y2)}L${f(bx - uy * w)} ${f(by + ux * w)}L${f(bx + uy * w)} ${f(by - ux * w)}Z`;
      edge += `<path d="${h}" fill="#fff" stroke="#fff" stroke-opacity=".85" stroke-width="${3 * u}" stroke-linejoin="round"/>`; ink += `<path d="${h}" fill="${stroke}"/>`; return true; };
    // the curve and its open arrow can also be 2 marks, one after the other
    const joined = []; for (const q of marks) { const p = joined[joined.length - 1], j = p && p[0] === 'path' && q[0] === 'path' && col(p[2]) === col(q[2]) && !/M/.test(p[1].slice(1)) && !/[QACZHVhv]/.test(q[1]) && `${p[1]} ${q[1]}`; if (j && JUMP.test(j)) joined[joined.length - 1] = ['path', j, p[2]]; else joined.push(q); }
    for (const q of joined) {
      const [t, a, b, c, d, e, z] = q; if (!/^(line|arrow|x|path)$/.test(t)) flush();
      if (t === 'ring' || t === 'oval') {
        const el = (s, w, o) => t === 'ring' ? `<rect x="${a}" y="${b}" width="${c}" height="${d}" rx="${Math.min(Math.min(c, d) / 3, 18 * u)}" fill="none" stroke="${s}" stroke-width="${w}"${o}/>` : `<ellipse cx="${a + c / 2}" cy="${b + d / 2}" rx="${c / 2}" ry="${d / 2}" fill="none" stroke="${s}" stroke-width="${w}"${o}/>`;
        m += el('#fff', 9 * u, ' stroke-opacity=".85"') + el(col(e), 5 * u, '');
      }
      else if (t === 'paint') m += `<path d="${a}" fill="${PAINT[b] || col(b, PAINT.y)}" stroke="#222" stroke-width="${2.5 * u}" stroke-linejoin="round"/>`;
      else if (t === 'fill') m += `<rect x="${a}" y="${b}" width="${c}" height="${d}" fill="${col(e, PAINT.y)}" fill-opacity="${e === 'w' ? 1 : .6}"/>`;
      else if (t === 'dot') m += `<circle cx="${a}" cy="${b}" r="${9 * u}" fill="${col(c)}"/>`;
      else if (t === 'c') m += `<circle cx="${a}" cy="${b}" r="${c}" fill="${col(d)}" stroke="#222" stroke-width="${1.6 * u}"/>`;
      else if (t === 'hand') m += `<line x1="${a}" y1="${b}" x2="${c}" y2="${d}" stroke="${col(e)}" stroke-width="${z}" stroke-linecap="round"/>`;
      else if (t === 'hub') m += `<circle cx="${a}" cy="${b}" r="${c}" fill="#222"/>`;
      else if (t === 't') m += `<text x="${a}" y="${b}" font-size="${(e || 25) * u}" font-family="Andika, sans-serif" font-weight="700" fill="${/w/i.test(d) ? '#fff' : col(d, '#222')}" text-anchor="middle" dominant-baseline="central"${/^[wk]$/i.test(d) ? '' : ` stroke="#fff" stroke-width="${6 * u}" paint-order="stroke"`}>${String(c).replace(/&/g, '&amp;').replace(/</g, '&lt;')}</text>`;
      else if (t === 'line') seg(`M${a} ${b}L${c} ${d}`, col(e), 5 * u);
      else if (t === 'arrow') { const A = Math.atan2(d - b, c - a), h = 14 * u; seg(`M${a} ${b}L${c} ${d}M${c - h * Math.cos(A - .5)} ${d - h * Math.sin(A - .5)}L${c} ${d}L${c - h * Math.cos(A + .5)} ${d - h * Math.sin(A + .5)}`, col(e), 5 * u); }
      else if (t === 'x') seg(`M${a} ${b}L${a + c} ${b + d}M${a + c} ${b}L${a} ${b + d}`, RED, 5 * u);
      else if (t === 'path') jump(a, col(b)) || seg(a, col(b), 6 * u);
      else if (t === 'svg') m += a;       // a ready drawing, in the picture's own units (an object that moves, a second glass)
    }
    flush(); return m;
  }

  let DATA = null;
  const L = window.LESSON || {}, SELF = (document.currentScript || {}).src || '';
  const slug = (/\/lessons\/((?:pk|k|g\d)[^/]*)\//.exec(location.pathname) || [])[1];
  const ready = SELF && slug && L.id ? fetch(new URL('showpic/' + /^(pk|k|g\d)/.exec(slug)[1] + '.json', SELF)).then(r => r.ok ? r.json() : {}).then(d => { DATA = d[L.id] || {}; }).catch(() => { DATA = {}; }) : Promise.resolve();

  // marks that go past the edge of the picture (jumps above a number line, labels under a bar): the picture gets that much more
  // room, as big as the slide allows, so they never sit on the question or the answer boxes
  function fit(sec, v, g) {
    const n = x => parseFloat(x) || 0, V = v.getAttribute('viewBox') ? v.getAttribute('viewBox').trim().split(/[\s,]+/).map(Number) : [0, 0, n(v.getAttribute('width')) || 640, n(v.getAttribute('height')) || 400];
    const b = g.getBBox(); if (!b.width && !b.height) return;
    const pad = Math.max(V[2], V[3]) * .012, x0 = Math.min(V[0], b.x - pad), y0 = Math.min(V[1], b.y - pad), x1 = Math.max(V[0] + V[2], b.x + b.width + pad), y1 = Math.max(V[1] + V[3], b.y + b.height + pad);
    const w = x1 - x0, h = y1 - y0; if (w < V[2] * 1.03 && h < V[3] * 1.03) return;
    const cs = getComputedStyle(v), W = n(cs.width), H = n(cs.height); if (!W || !H) return;
    const others = [...sec.querySelectorAll('.prompt, .jbox, .sbox, .spick, .sch, .sfrac, svg')].filter(e => !e.closest('.answer, .bar, button, .pm') && !v.contains(e) && !e.contains(v) && !(e.tagName === 'svg' && e.parentElement.closest('svg')));
    // how much is off the slide (or outside the problem's own area, so over the title bar) or on top of something else
    const own = v.closest('.fillin'), clash = () => { const S = (own ? own.parentElement : sec).getBoundingClientRect(), R = v.getBoundingClientRect(), off = q => Math.max(0, S.left - q.left) + Math.max(0, S.top - q.top) + Math.max(0, q.right - S.right) + Math.max(0, q.bottom - S.bottom); let t = off(R);
      others.forEach(e => { const q = e.getBoundingClientRect(); if (!q.width) return; t += off(q); const i = Math.min(R.right, q.right) - Math.max(R.left, q.left), j = Math.min(R.bottom, q.bottom) - Math.max(R.top, q.top); if (i > 1 && j > 1) t += Math.min(i, j); }); return t; };
    const was = clash(), s = Math.min(W / V[2], H / V[3]), least = Math.min(W / w, H / h);
    v.setAttribute('viewBox', [x0, y0, w, h].map(q => Math.round(q * 100) / 100).join(' ')); v.style.maxWidth = v.style.maxHeight = 'none'; v.style.minWidth = v.style.minHeight = '0'; v.style.flex = 'none';
    for (let k = s; ; k = Math.max(least, k * .93)) { v.style.width = w * k + 'px'; v.style.height = h * k + 'px'; if (k === least || clash() <= was + 1) break; }
  }

  function draw(sec, slideKey) {
    const NN = window.AwsajNewNums, own = NN && NN.marks && NN.marks(sec), d = own ? own.pic : DATA && DATA[slideKey + '.' + hash(sec)]; if (!d) return false;
    if (d.m && !sec.querySelector('g[data-mg="pic"]')) {
      const all = pics(sec);
      for (const [n, marks, u] of [[d.n || 0, d.m, d.u], ...(d.more || [])]) {
        const v = all[n]; if (!v) continue;
        const g = document.createElementNS(NS, 'g'); g.setAttribute('data-mg', 'pic'); g.setAttribute('pointer-events', 'none'); g.innerHTML = svgOf(marks, u || 1);
        v.setAttribute('data-mg-over', JSON.stringify([v.getAttribute('style'), v.getAttribute('viewBox')])); v.style.overflow = 'visible'; v.appendChild(g);
        // parts of the question's picture that the finished picture replaces: ['hide', place among its drawn parts, ...]
        const parts = [...v.querySelectorAll(DRAWN)].filter(e => !e.closest('[data-mg]')); marks.forEach(q => q[0] === 'hide' && q.slice(1).forEach(i => parts[i] && parts[i].classList.add('mg-hid')));
        // a number that Show answer has just written in its box is not written twice (nor hidden under a white patch)
        const full = [...v.querySelectorAll('[data-mg-on]')].map(b => b.getBoundingClientRect()), inside = (x, y, b) => x > b.left && x < b.right && y > b.top && y < b.bottom, mid = e => { const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; };
        // counters drawn in a box of a chart: the number that Show answer wrote in that box would sit behind them, so it goes and the counters keep theirs
        const dots = [...g.querySelectorAll('circle')].map(mid); v.querySelectorAll('[data-mg-on]').forEach(b => { const r = b.getBoundingClientRect(); if (!b._mg || !dots.some(d => inside(...d, r))) return; [].concat(b._mg).forEach(e => { e.style.display = 'none'; }); full.splice(full.findIndex(f => f.left === r.left && f.top === r.top), 1); });
        // (the small exchanged digit in the corner of a box, data-ex, stays: it is not the number of the box)
        const T = [...g.querySelectorAll('text:not([data-ex])')], white = [...g.querySelectorAll('rect[fill="#fff"][fill-opacity="1"]')];
        full.forEach(b => { const t = T.filter(e => e.isConnected && inside(...mid(e), b)), w = white.filter(e => e.isConnected && inside((b.left + b.right) / 2, (b.top + b.bottom) / 2, e.getBoundingClientRect())); if (!t.length) w.forEach(e => e.remove()); else if (!w.length) t.forEach(e => e.remove()); });
        fit(sec, v, g);
      }
    }
    // the words on the writing lines ("because ____"), in order
    const lines = [...sec.querySelectorAll('.wline')].filter(e => !e.closest('.answer')); (d.w || []).forEach((w, i) => { if (!w || !lines[i] || lines[i].firstChild) return; const s = document.createElement('span'); s.className = 'mg-word'; s.setAttribute('data-mg', 'word'); s.textContent = w; lines[i].appendChild(s); });
    const ch = choices(sec);
    (d.p || []).forEach(i => ch[i] && ch[i].classList.add('mg-pick')); (d.x || []).forEach(i => ch[i] && ch[i].classList.add('mg-out'));
    return true;
  }
  function clear(root) {
    root.querySelectorAll('.mg-hid').forEach(e => e.classList.remove('mg-hid'));
    root.querySelectorAll('g[data-mg="pic"], .mg-word').forEach(g => g.remove());
    root.querySelectorAll('svg[data-mg-over]').forEach(v => { const [st, vb] = JSON.parse(v.getAttribute('data-mg-over')); [['style', st], ['viewBox', vb]].forEach(([k, x]) => x == null ? v.removeAttribute(k) : v.setAttribute(k, x)); v.removeAttribute('data-mg-over'); });
    root.querySelectorAll('.mg-out').forEach(x => x.classList.remove('mg-out'));
  }
  window.AwsajShowPic = { DRAWN, draw, clear, hash, pics, choices, svgOf, ready, data: () => DATA };
})();
