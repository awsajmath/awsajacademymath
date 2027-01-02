/* Show answer finishes the picture (Tim, 25 Dec): the hands on the clock, the bars, the lines that match, the shaded parts, and a red
   ring round the right choice. magic.js calls draw() when Show answer opens on a slide and clear() when it closes.
   The marks and choices are made ahead of time by lessons/_kit/show_pics/build_show_pics.js, one file for each grade:
     showpic/<grade>.json = {lesson id: {key: {m: [marks], n: which picture (0), u: one line-width unit, more: [[picture, marks, unit]] for an exit ticket with 2 pictures, p: [right choices], x: [crossed out], w: [words on the writing lines], q: [what goes in the place of each "?"]}}}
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

  // the words on a writing line are longer than the slide has room for: they go on 2 or more rows, as big as fits.
  // All of it is on the span, so Hide answer (which takes the span away) leaves the line as it was
  function fitWord(sec, s) {
    const S = sec.getBoundingClientRect(), pad = S.width * .02, off = () => { const r = s.parentElement.getBoundingClientRect(); return r.right > S.right - pad || r.left < S.left + pad || r.bottom > S.bottom - S.width * .006; };
    if (!S.width || !off()) return;
    const own = parseFloat(getComputedStyle(s).fontSize), k = (s.offsetWidth || 1) / (s.getBoundingClientRect().width || 1);
    s.style.whiteSpace = 'normal'; s.style.textAlign = 'left';
    const fit = () => { for (const f of [1, .85, .72, .62, .54, .46, .4]) { s.style.fontSize = own * f + 'px'; for (const w of [.85, .75, .65, .55, .45, .35]) { s.style.maxWidth = S.width * w * k + 'px'; if (!off()) return true; } } return false; };
    if (fit()) return;
    // the empty line itself runs past the edge: a shorter line first
    const L = s.parentElement, room = S.right - pad - L.getBoundingClientRect().left; if (room > S.width * .2) { L.style.maxWidth = room * k + 'px'; fit(); }
  }

  // the "?" of the question's pictures ("? cm", "b = ?"): Show answer writes the number there in red.
  // "" = nothing (the finished picture has it), " " = only the "?" goes, ">3 cm" = starts where the "?" starts, "~4.20" = smaller, for a narrow box
  const asks = sec => pics(sec).flatMap(v => [...v.querySelectorAll('text')]).filter(t => !t.closest('[data-mg]') && /\?/.test(t.textContent));
  function fillAsks(sec, vals) {
    const over = new Map(); asks(sec).forEach((t, i) => { if (vals[i] == null || t.classList.contains('mg-hid')) return; const how = /^[>~]?/.exec(vals[i])[0], val = vals[i].slice(how.length); const g = document.createElementNS(NS, 'g'), f = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(val); g.setAttribute('data-mg', 'pic'); g.setAttribute('pointer-events', 'none');
      if (f) { const b = t.getBBox(), z = b.height * (how === '~' ? .46 : .62); if (how === '~') b.x -= z * .5; const w = Math.max(f[2].length, f[3].length) * z * .66, x = f[1] ? b.x + z * 1.15 + w / 2 : b.x + b.width / 2, y = b.y + b.height / 2, T = (s, x, y, z) => `<text x="${x}" y="${y}" font-size="${z}" font-family="Andika, sans-serif" font-weight="700" fill="${RED}" text-anchor="middle" dominant-baseline="central">${s}</text>`;
        g.innerHTML = (f[1] ? T(f[1], x - w / 2 - z * .6, y, z * 1.3) : '') + T(f[2], x, y - z * .62, z) + `<path d="M${x - w / 2} ${y}H${x + w / 2}" stroke="${RED}" stroke-width="${z * .09}"/>` + T(f[3], x, y + z * .66, z); }
      else { const c = t.cloneNode(true), w = document.createTreeWalker(c, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) n.data = n.data.replace('?', val.trim()); if (how === '>') { c.setAttribute('x', t.getBBox().x); c.style.textAnchor = 'start'; } if (how === '~') c.style.fontSize = parseFloat(getComputedStyle(t).fontSize) * .72 + 'px'; c.style.fill = RED; c.style.fontWeight = '700'; g.appendChild(c); }
      t.classList.add('mg-hid'); if (!val) return; t.after(g);
      let v = t.ownerSVGElement; while (v.ownerSVGElement) { if (!v.hasAttribute('data-mg-over')) v.setAttribute('data-mg-over', JSON.stringify([v.getAttribute('style'), v.getAttribute('viewBox')])); v.style.overflow = 'visible'; v = v.ownerSVGElement; } over.set(v, [...(over.get(v) || []), g]); });
    // an answer wider than its "?" at the edge of the picture
    over.forEach((G, v) => { if (!v.hasAttribute('data-mg-over')) v.setAttribute('data-mg-over', JSON.stringify([v.getAttribute('style'), v.getAttribute('viewBox')])); v.style.overflow = 'visible'; const k = v.getScreenCTM(); if (!k) return; const I = k.inverse(), B = G.map(g => g.getBoundingClientRect()), x = Math.min(...B.map(r => r.left)) * I.a + I.e, y = Math.min(...B.map(r => r.top)) * I.d + I.f; fit(sec, v, { getBBox: () => ({ x, y, width: Math.max(...B.map(r => r.right)) * I.a + I.e - x, height: Math.max(...B.map(r => r.bottom)) * I.d + I.f - y }) }); });
  }
  // from: the slide that the marks were made for (a row of the You Do answers slide with the same picture)
  const drawAs = (row, from, slideKey) => draw(row, slideKey, from);
  function draw(sec, slideKey, from) {
    const NN = window.AwsajNewNums, own = !from && NN && NN.marks && NN.marks(sec), d = own ? own.pic : DATA && DATA[slideKey + '.' + hash(from || sec)]; if (!d) return false;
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
    (d.q || []).length && fillAsks(sec, d.q);
    // the words on the writing lines ("because ____"), in order
    const lines = [...sec.querySelectorAll('.wline')].filter(e => !e.closest('.answer')); (d.w || []).forEach((w, i) => { if (!w || !lines[i] || lines[i].firstChild) return; const s = document.createElement('span'); s.className = 'mg-word'; s.setAttribute('data-mg', 'word'); try { window.AwsajMagic.ans.fracText(s, w); } catch (e) { s.textContent = w; } lines[i].appendChild(s); });
    sec.querySelectorAll('.wline > .mg-word').forEach(s => fitWord(sec, s));
    const ch = choices(sec);
    (d.p || []).forEach(i => ch[i] && ch[i].classList.add('mg-pick')); (d.x || []).forEach(i => ch[i] && ch[i].classList.add('mg-out'));
    return true;
  }
  // a Check or Warm-up problem has no marks made ahead: its answer gets a red ring when it names exactly one of the choices on
  // the problem (a choice box, "5 or 10?", picture A, "the middle cup"). Not certain: no ring, and false. clear() takes it away
  const low = t => String(t || '').toLowerCase().replace(/[’‘`]/g, "'").replace(/−/g, '-').replace(/\s+/g, ' ').trim(), esc = t => t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const POS = { left: 'l', right: 'r', middle: 'm', center: 'm', top: 't', bottom: 'b', first: 0, '1st': 0, second: 1, '2nd': 1, third: 2, '3rd': 2, fourth: 3, '4th': 3, last: 'z' };
  function ringOne(p, ans) {
    if (p.querySelector('.ringa, .ringb, .mgr, .mgq, .mg-pick, .mg-one, g[data-mg="pic"]')) return false;
    const all = low(ans).replace(/^[= ]+/, ''), core = all.replace(/\([^)]*\)/g, ' ').replace(/^\s*[a-e]\)\s*/, '').replace(/^(?:picture|the|an?)\s+(?=\S)/, '').replace(/[.\s]+$/, '').trim(); if (!core) return false;
    const ch = choices(p).filter(e => low(e.textContent).replace(/^\(?[a-e]\)\s*/, '') === core);
    if (choices(p).length) { if (ch.length === 1 && choices(p).length > 1) ch[0].classList.add('mg-pick'); return ch.length === 1 && choices(p).length > 1; }
    if (/^[<>=]$/.test(core) && p.querySelector('.sbox, .jbox')) return false;      // the sign is written in its box
    // "A or B?" and Pre-K: the picture, not its name in the question
    return /^[a-f]$/.test(core) || /^pk/.test(slug || '') ? ringPic(p, all, core) || ringWord(p, core) : ringWord(p, core) || ringPic(p, all, core);
  }
  // "Is 7 odd or even?": the answer in just one of the choices beside "or"
  function ringWord(p, core) {
    const at = []; let t = '', f = null; const put = (s, n, i) => { for (let k = 0; k < s.length; k++) { t += s[k]; at.push([n, i + k]); } };
    const w = document.createTreeWalker(p, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) { const e = n.parentElement; if (e.closest(UI + ', svg, style, script, template, .aval, .ylist .a, .jbox, .sbox, .mg-blank') || !e.offsetParent) { if (n.data.trim() && !/[/ ]$/.test(t)) put(' ', n, 0); continue; }
      const q = e.closest('.sfrac'); if (q && q === f && n.data.trim()) put('/', n, 0); else if (t && !/\s$/.test(t) && (q !== f || e.closest('div') !== at[at.length - 1][0].parentElement.closest('div'))) put(' ', n, 0); f = q || null; if (!q || n.data.trim()) put(n.data, n, 0); }
    const T = t.toLowerCase().replace(/[’‘`]/g, "'").replace(/[−]/g, '-').replace(/\s/g, ' '), hits = [];
    const re = new RegExp('(?<![\\w/-]|\\d[.,])' + esc(core).replace(/ /g, ' +') + '(?![\\w/-]|[.,]\\d)', 'g');
    for (const m of T.matchAll(/(?:^|[?:!]|\.(?=\s))((?:[^?:!.]|\.(?=\d)|:(?=\d))*?\S) +or +((?:[^?!.]|\.(?=\d))+)/g)) {
      const b = m.index + m[0].length - m[2].length, a = m.index + m[0].indexOf(m[1]), O = []; let i = a;
      m[1].split(/,(?!\d{3})/).forEach(s => { O.push([i, s]); i += s.length + 1; }); O.push([b, m[2]]);
      const num = /^[\d., /-]+$/.test(core), last = O.length - 1;
      O.forEach(([i, s], k) => { const h = [...s.matchAll(re)].filter(x => { const pre = s.slice(0, x.index).trim(), post = s.slice(x.index + x[0].length).trim(); return !num || (k === last ? !post && /^(?:to|the|by|at)?$/.test(pre) : !post); }); if (h.length === 1) hits.push([i + h[0].index, h[0][0].length]); else if (h.length) hits.push(0, 0); });
    }
    if (hits.length !== 1) return false;
    const [i, n] = hits[0], r = document.createRange(), a = at[i], z = at[i + n - 1], fr = q => q[0].parentElement.closest('.sfrac');
    if (fr(a)) r.setStartBefore(fr(a)); else r.setStart(a[0], a[1]); if (fr(z)) r.setEndAfter(fr(z)); else r.setEnd(z[0], z[1] + 1);
    const s = document.createElement('span'); s.className = 'mg-one'; try { r.surroundContents(s); } catch (e) { return false; }
    if (!s.firstElementChild) s.classList.add('mg-tok');      // plain words: a ring like the others (magic.js)
    // words too long for one line of a narrow card break as they did before
    const w0 = s.getBoundingClientRect(), pr = p.getBoundingClientRect(); if (w0.right > pr.right - 4 || w0.left < pr.left + 4) s.style.whiteSpace = 'normal';
    // a comma or "?" after it gets a little room, when the line stays one line
    const box = s.closest('div') || p, h = box.offsetHeight; if (/^[,.?!:;]/.test((s.nextSibling || {}).data || '')) { s.style.marginRight = '.16em'; if (box.offsetHeight !== h) s.style.marginRight = ''; }
    return true;
  }
  // the kind of a simple drawn shape, or ''
  function kindOf(e) {
    const n = k => parseFloat(e.getAttribute(k)) || 0, t = e.tagName;
    if (t === 'circle' || (t === 'ellipse' && Math.abs(n('rx') - n('ry')) < 1)) return 'circle';
    if (t === 'rect') return Math.abs(n('width') - n('height')) < 1 ? 'square' : 'rectangle';
    return t === 'polygon' && { 6: 'triangle', 10: 'pentagon', 12: 'hexagon', 20: 'star' }[(e.getAttribute('points') || '').trim().split(/[\s,]+/).length] || '';
  }
  // the picture's choice: its letter (A), its number or word, or its place ("the triangle (in the middle)")
  function ringPic(p, all, core) {
    const V = pics(p), v = V[0], ask = low([...p.querySelectorAll('.ctxt, .wtxt, .atxt, .yq')].map(e => e.textContent).join(' ')); if (V.length !== 1 || !v.getScreenCTM()) return false;
    const I = v.getScreenCTM().inverse(), box = e => { const r = e.getBoundingClientRect(), X = [r.left, r.right].map(x => I.a * x + I.e), Y = [r.top, r.bottom].map(y => I.d * y + I.f); return { e, x: X[0], y: Y[0], r: X[1], b: Y[1] }; };
    const D = [...v.querySelectorAll(DRAWN)].filter(e => !e.closest('defs, clipPath, [data-mg]') && getComputedStyle(e).visibility !== 'hidden').map(box).filter(q => q.r - q.x + q.b - q.y > 1);
    const S = D.reduce((s, q) => [Math.min(s[0], q.x), Math.min(s[1], q.y), Math.max(s[2], q.r), Math.max(s[3], q.b)], [1e9, 1e9, -1e9, -1e9]), W = S[2] - S[0], H = S[3] - S[1];
    const T = D.filter(q => q.e.tagName === 'text' && q.e.textContent.trim()).map(q => Object.assign(q, { t: q.e.textContent.trim() })), row = Q => Q.length > 1 && Q.every(q => Math.abs(q.b - Q[0].b) < (q.b - q.y) * .4);
    const mid = q => [(q.x + q.r) / 2, (q.y + q.b) / 2], has = (o, q) => { const [x, y] = mid(q); return x > o.x && x < o.r && y > o.y && y < o.b; };
    const words = [...new Set(all.match(/\b(?:left|right|middle|center|top|bottom|first|second|third|fourth|last|1st|2nd|3rd|4th)\b/g) || [])].map(x => POS[x]), at = words.length === 1 && !/^\d+(?!\d|st|nd|rd|th)|\band\b/.test(core) && /circle|which/.test(ask) && !/^(?:color|draw|trace)\b/.test(ask) ? words[0] : null;
    const long = (q, down) => down ? q.b - q.y : q.r - q.x;
    const pick = (Q, down) => { const n = Q.length, z = Q.map(q => long(q, down)); if (Math.min(...z) < Math.max(...z) * .12) return null;      // a thin part is a line between a sample and its choices
      const i = at === 'l' || at === 't' ? 0 : at === 'r' || at === 'b' || at === 'z' ? n - 1 : at === 'm' ? (n % 2 ? (n - 1) / 2 : -1) : at; if (n < 2 || i == null || i < 0 || i >= n || (/[lr]/.test(at) && down) || (/[tb]/.test(at) && !down)) return null; return Q[i]; };
    // the parts that stand apart from each other, side by side or one under the other
    const parts = (down, Q = D) => { const [a, z] = down ? ['y', 'b'] : ['x', 'r'], o = []; Q.filter(q => !(q.r - q.x > W * .9 && q.b - q.y > H * .9)).sort((q, s) => q[a] - s[a]).forEach(q => { const l = o[o.length - 1]; if (l && q[a] < l[z] + (down ? H : W) * .012) { l.x = Math.min(l.x, q.x); l.y = Math.min(l.y, q.y); l.r = Math.max(l.r, q.r); l.b = Math.max(l.b, q.b); } else o.push({ x: q.x, y: q.y, r: q.r, b: q.b }); }); return o; };
    const L = T.filter(q => /^[A-F]$/.test(q.t)).sort((q, s) => q.x - s.x), names = new Set(L.map(q => q.t)), letter = /^[a-f]$/.test(core) && core.toUpperCase();
    let q = null;
    if (L.length > 1 && names.size === L.length) {
      const l = letter ? L.find(x => x.t === letter) : at != null && row(L) ? pick(L, false) : null; if (!l) return false;
      const cards = D.filter(o => o.e.tagName === 'rect' && has(o, l) && L.filter(x => has(o, x)).length === 1).sort((o, s) => (s.r - s.x) - (o.r - o.x)), one = P => P.length === L.length && P.every(o => L.filter(x => has(o, x)).length === 1);
      // the choices in a row of their own under the question's picture ("What comes next?"): the ring stays off that picture
      let under = null; const R = parts(true), at0 = R.findIndex(o => L.every(x => has(o, x))), big = o => o.r - o.x > W * .9 && o.b - o.y > H * .9;
      for (let i = at0; i > 0 && !under; i--) { const Q = D.filter(o => o.y >= R[i].y - .5 && o.b <= R[at0].b + .5), P = parts(false, Q); if (!one(P) || !P.every(c => Q.some(o => o.e.tagName !== 'text' && has(c, o)))) continue;
        if (parts(false, D.filter(o => o.b < R[i].y && !big(o))).length === L.length) break; under = P; }      // as many parts above as choices: they belong to the choices
      const G = under || [parts(false), parts(true)].find(one);
      // a small letter in front of its card: the ring goes round both
      const next = x => D.filter(o => o.e.tagName === 'rect' && o.x > x.r - 2 && o.x - x.r < (x.b - x.y) * 2.2 && mid(x)[1] > o.y && mid(x)[1] < o.b && D.some(i => i !== o && has(o, i))).sort((o, s) => o.x - s.x)[0], F = L.map(next);
      const f = F.every(Boolean) && new Set(F).size === L.length && F[L.indexOf(l)];
      q = cards[0] || f && { x: Math.min(...D.filter(o => o === l || o.e.tagName === 'circle' && has(o, l)).map(o => o.x)), y: f.y, r: f.r, b: f.b } || (G && G.find(o => has(o, l))) || l;
    } else if (!letter) {
      const same = T.filter(x => low(x.t) === core), num = /^\d+$/.test(core), N = num ? T.filter(x => /^\d+$/.test(x.t)) : T;
      if (same.length === 1 && /circle|which/.test(ask) && (num ? /\bcircle\b/.test(ask) && row(N) : /[a-z]{3}/.test(core) && row(N))) { const c = D.filter(o => /^(rect|circle)$/.test(o.e.tagName) && has(o, same[0]) && N.filter(x => has(o, x)).length === 1).sort((o, s) => (s.r - s.x) - (o.r - o.x)); q = c[0] || same[0]; }
      else if (/^(?:triangle|square|circle|rectangle|star|pentagon|hexagon)$/.test(core) && /\bcircle the\b/.test(ask) && !T.length) { const Z = D.filter(o => kindOf(o.e) === core); if (Z.length === 1) q = Z[0]; }      // "Circle the triangle.": the only one of its kind
      else if (at != null && !T.some(x => x.t === '?')) { const X = parts(false), Y = parts(true); q = X.length > 1 && Y.length > 1 ? null : pick(X, false) || pick(Y, true); }
    }
    if (!q) return false;
    const k = 1 / (v.getScreenCTM().a * 1600 / (p.closest('section').getBoundingClientRect().width || 1600)), g0 = 9 * k, d = document.createElementNS(NS, 'g');
    // on a small picture a ring of the usual size lies over the numbers beside it: it comes closer and thinner until it is off them
    const side = T.filter(o => o !== q && !has(q, o));      // the numbers and words that are not in the ring
    const over = f => { const w = (9 + 5.9) * k * f, i = (9 - 3.3) * k * f; return side.some(o => { const h = (o.b - o.y) * .24, x = o.x, r = o.r, y = o.y + h, b = o.b - h; return x < q.r + w && r > q.x - w && y < q.b + w && b > q.y - w && !(x > q.x - i && r < q.r + i && y > q.y - i && b < q.b + i); }); };
    let f = 1; while (f > .25 && over(f)) f = Math.max(.25, f * .8); const g = g0 * f;
    d.setAttribute('data-mg', 'pic'); d.setAttribute('pointer-events', 'none'); d.innerHTML = svgOf([['ring', q.x - g, q.y - g, q.r - q.x + 2 * g, q.b - q.y + 2 * g, 'r']], 1.3 * k * f);
    v.setAttribute('data-mg-over', JSON.stringify([v.getAttribute('style'), v.getAttribute('viewBox')])); v.style.overflow = 'visible'; v.appendChild(d); return true;
  }
  function clear(root) {
    root.querySelectorAll('.mg-one').forEach(e => { const b = e.parentNode; e.replaceWith(...e.childNodes); b.normalize(); });
    root.querySelectorAll('.mg-hid').forEach(e => e.classList.remove('mg-hid'));
    root.querySelectorAll('g[data-mg="pic"], .mg-word').forEach(g => g.remove());
    root.querySelectorAll('svg[data-mg-over]').forEach(v => { const [st, vb] = JSON.parse(v.getAttribute('data-mg-over')); [['style', st], ['viewBox', vb]].forEach(([k, x]) => x == null ? v.removeAttribute(k) : v.setAttribute(k, x)); v.removeAttribute('data-mg-over'); });
    root.querySelectorAll('.mg-out').forEach(x => x.classList.remove('mg-out'));
  }
  window.AwsajShowPic = { DRAWN, draw, drawAs, ringOne, clear, hash, pics, choices, svgOf, ready, data: () => DATA };
})();
