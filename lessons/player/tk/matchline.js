/* Kit tool: matchline (Match and compare: one-to-one lines). New key (planned in tools_catalog.py, built here).
   Set-up keys: { k: 'matchline', a, b, kind_a, kind_b, spread: "even"|"tricky", mode: "objects"|"towers"|"lengths", label }.
   objects: two rows of pictures (a on top, b below); draw lines to match them one to one; what is left over glows.
     spread "tricky" spreads the smaller row out so it looks longer. b: "?" starts the bottom row empty: students build it.
   towers: two cube towers (a and b cubes) side by side; tricky stands the right tower on a step. lengths: two rows of
   pictures packed end to end (a and b long); tricky starts the bottom row further along. Up to 20 in a row.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Each row's count is a "?" box beside it (tap it = show it, tap
   again = hide it). Taps act at once: objects: tap a picture = match it to the nearest free one in the other row (tap a
   matched one = take its line off); tap the space around the rows = match them all; the empty bottom row ("?") = add one.
   towers and lengths: tap a tower or a row = line them up (then match). Drags stay: objects: drag from a picture to one in
   the other row = a matching line; lengths: drag a row along; towers: drag a tower up or down. Under the picture: Match them
   all; the verdict ("Which has more?") is the "?" reading. Behind the gear: Top (or Left) − / +, Bottom (or Right)
   − / +, Model (Objects, Towers, Lengths), Spread them out / Line them up, Take the lines off. Show steps: match one pair at
   a time (towers and lengths: line them up, then match), then which has more. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PC = window.AwsajPC; if (!TK || !W1 || !W2 || !PC) return;
  const { clamp, int, NS, P2S, elC, HELPBTN, size, esc } = TK.util;
  const MAX = 20, TB = 540, CUBE = ['#e5484d', '#3b7dd8'], X0 = 150;
  const KW = { cups: 'cup', saucers: 'saucer', buns: 'bun', apples: 'apple', cubes: 'cube', counters: 'counter' };
  const kindOf = k => { const t = String(k || 'counter').toLowerCase().trim().replace(/ (card|shadow|box)$/, ''), n = noun1(t); if (n && drawable(n)) return n; const x = KW[t] || t; return PC.hasKind(x) ? x : PC.hasKind(x.replace(/s$/, '')) ? x.replace(/s$/, '') : 'counter'; };
  const plural = (n, k) => W2.plural(n, k, k === 'teddy' ? 'teddies' : k === 'fish' ? 'fish' : k === 'sweet' ? 'candies' : /(sh|ch|x|s)$/.test(k) ? k + 'es' : k + 's');
  const WORDS = { objects: ['Top row', 'Bottom row', 'Which has more?', 'more', 'fewer'], lengths: ['Top row', 'Bottom row', 'Which is longer?', 'longer', 'shorter'], towers: ['Left tower', 'Right tower', 'Which is taller?', 'taller', 'shorter'] };
  /* the rows' geometry (objects, lengths): few pictures draw big, and the drawing is only as wide as the rows need
     (no empty margin): { W, z (picture size), even (spacing), YA, YB (the rows' middles), H } */
  function geo(s) {
    if (s.mode === 'towers') return { W: 1120, H: TB + 110 };
    const m = Math.max(s.A.length, s.B.length, 1) + (s.mode === 'lengths' ? Math.max(s.offA, s.offB) : 0);
    const even = clamp(980 / m, 40, s.mode === 'lengths' ? 140 : 156), z = s.mode === 'lengths' ? even : Math.min(136, even - 10);
    const W = clamp(Math.round(X0 + 30 + m * even * (s.tricky && s.mode === 'objects' ? 1.35 : 1)), 640, 1120);
    const YA = 22 + z / 2 + 16, YB = YA + z + 110;
    return { W, z, even, YA, YB, H: YB + z / 2 + 40 };
  }
  /* ------------------------------------------------------------- the pictures: the kit's own (p1.js) and the ones the matching lessons name */
  const E1 = '#5b4636', SW1 = `stroke="${E1}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"`, OWN = {
    bird: ['#6db3e8', c => `<path d="M12 52C12 34 28 22 46 24C54 10 78 10 82 28L94 34L82 40C84 66 62 78 44 74C24 72 12 66 12 52Z" fill="${c}" ${SW1}/><path d="M30 48Q44 66 60 48" fill="none" ${SW1}/><circle cx="70" cy="28" r="4" fill="${E1}"/><path d="M42 75V90M54 74V90" ${SW1}/>`],
    worm: ['#ee9aa8', c => `<path d="M10 66Q24 34 40 56T68 56T88 36" fill="none" stroke="${E1}" stroke-width="22" stroke-linecap="round"/><path d="M10 66Q24 34 40 56T68 56T88 36" fill="none" stroke="${c}" stroke-width="15" stroke-linecap="round"/><circle cx="87" cy="35" r="3" fill="${E1}"/>`],
    dog: ['#c98d4a', c => `<path d="M24 30L10 58L26 60ZM76 30L90 58L74 60Z" fill="#8a5a2a" ${SW1}/><circle cx="50" cy="52" r="32" fill="${c}" ${SW1}/><circle cx="38" cy="46" r="4" fill="${E1}"/><circle cx="62" cy="46" r="4" fill="${E1}"/><ellipse cx="50" cy="61" rx="8" ry="6" fill="${E1}"/><path d="M50 67V74M40 74Q50 82 60 74" fill="none" ${SW1}/>`],
    bone: ['#fff6e0', c => `<path d="M26 40H74C70 24 92 22 90 38C98 46 92 62 84 58C78 72 66 66 72 58H28C34 66 22 72 16 58C8 62 2 46 10 38C8 22 30 24 26 40Z" fill="${c}" ${SW1}/>`],
    cat: ['#f2a65a', c => `<path d="M20 48L18 14L42 28H58L82 14L80 48C82 72 66 86 50 86S18 72 20 48Z" fill="${c}" ${SW1}/><circle cx="38" cy="50" r="4" fill="${E1}"/><circle cx="62" cy="50" r="4" fill="${E1}"/><path d="M46 62H54L50 67ZM30 66H10M70 66H90" fill="${E1}" ${SW1}/>`],
    cow: ['#fff', c => `<path d="M24 34L8 28L16 46ZM76 34L92 28L84 46Z" fill="#8a5a2a" ${SW1}/><path d="M24 26H76V62C76 80 64 90 50 90S24 80 24 62Z" fill="${c}" ${SW1}/><path d="M24 26H46C48 44 36 50 24 46Z" fill="#6b5b4d"/><ellipse cx="50" cy="74" rx="20" ry="13" fill="#f4b6a6" ${SW1}/><circle cx="38" cy="52" r="4" fill="${E1}"/><circle cx="62" cy="52" r="4" fill="${E1}"/><path d="M42 74H43M57 74H58" ${SW1}/>`],
    seat: ['#7fb9e2', c => `<path d="M24 10H48V54H80V68H24Z" fill="${c}" ${SW1}/><path d="M30 68V92M74 68V92" ${SW1}/>`],
    acorn: ['#c98d4a', c => `<path d="M24 44H76C76 66 62 82 50 92C38 82 24 66 24 44Z" fill="${c}" ${SW1}/><path d="M16 44C16 24 34 18 50 18S84 24 84 44Z" fill="#8a5a2a" ${SW1}/><path d="M50 18V8" ${SW1}/>`],
    orange: ['#f28c28', c => `<circle cx="50" cy="54" r="36" fill="${c}" ${SW1}/><path d="M50 18C56 6 70 6 76 12C70 22 58 22 50 18Z" fill="#2fb36b" ${SW1}/>`],
    shoe: ['#3b7dd8', c => `<path d="M10 28H40L54 48C66 54 90 52 92 74V80H10Z" fill="${c}" ${SW1}/><path d="M10 80H92M44 46L36 52M52 54L44 60" ${SW1}/>`],
    sweet: ['#ec7fb0', c => `<path d="M30 50L8 34V66ZM70 50L92 34V66Z" fill="${c}" ${SW1}/><circle cx="50" cy="50" r="24" fill="${c}" ${SW1}/>`],
    pear: ['#a8cf5a', c => `<path d="M50 20C62 20 62 38 66 48C82 60 76 92 50 92S18 60 34 48C38 38 38 20 50 20Z" fill="${c}" ${SW1}/><path d="M50 20Q50 10 58 6" fill="none" ${SW1}/>`],
    key: ['#f5c518', c => `<path d="M44 44H92V58H84V68H74V58H66V68H56V58H44Z" fill="${c}" ${SW1}/><circle cx="28" cy="50" r="22" fill="${c}" ${SW1}/><circle cx="28" cy="50" r="8" fill="#fff" ${SW1}/>`],
    stone: ['#9aa4ae', c => `<path d="M10 66C10 44 28 28 50 28S92 46 90 68C88 82 14 84 10 66Z" fill="${c}" ${SW1}/>`],
    stick: ['#a9713d', c => `<path d="M8 74L88 22L92 30L12 84ZM50 48L46 26L54 24L60 42Z" fill="${c}" ${SW1}/>`] };
  const pic = (k, c, x, y, z) => { const P1 = window.AwsajP1, sa = window.AwsajSlide && window.AwsajSlide.art(k, c); if (sa) return `<svg x="${x}" y="${y}" width="${z}" height="${z}" viewBox="0 0 100 100" overflow="visible">${sa}</svg>`; if (OWN[k]) return `<svg x="${x}" y="${y}" width="${z}" height="${z}" viewBox="0 0 100 100" overflow="visible">${OWN[k][1](c || OWN[k][0])}</svg>`; return P1 && P1.hasKind(k) ? P1.pic(k, c || P1.kindCol(k), x, y, z) : PC.pic(PC.hasKind(k) ? k : 'counter', c || PC.kindCol(k), x, y, z); };
  const drawable = k => !!OWN[k] || !!(window.AwsajP1 && window.AwsajP1.hasKind(k)) || PC.hasKind(k);
  // 5 yellow ducks and 2 blue ones: both rows are ducks, each in its color on the slide
  const rowCol = (D, r, n) => { const S = window.AwsajSlide; if (!S || !D.k || D.k[0] !== D.k[1]) return undefined; const L = S.things().filter(q => q.k === D.k[r] && q.c), z = L.length === 2 && L[0].n !== L[1].n && L.find(q => q.n === n); return z ? z.c : undefined; };
  const picCol = k => (window.AwsajSlide && window.AwsajSlide.main(k)) || (OWN[k] ? OWN[k][0] : window.AwsajP1 && window.AwsajP1.hasKind(k) ? window.AwsajP1.kindCol(k) : PC.kindCol(k));
  window.AwsajMLPics = { has: k => !!OWN[k], pic, col: picCol };
  // the things the problem names, as the tool's kinds ("each child ... an apple" -> child, apple)
  const NOUN = { children: 'child', kids: 'child', candy: 'sweet', candies: 'sweet', mug: 'cup', mugs: 'cup', shoes: 'shoe', strawberries: 'strawberry', bears: 'teddy', bear: 'teddy', teddies: 'teddy', dots: 'dot', spot: 'dot', spots: 'dot', leaves: 'leaf', beanbags: 'beanbag', grapes: 'counter', fingers: 'finger' };
  const KNOWN = 'bird worm dog bone cat cow child frog cookie seat ball star shell button strawberry sock shoe cube counter dot finger chick spoon cup bowl acorn leaf orange duck fish car teddy sweet sheep date banana pencil beanbag apple bun flower pear key stone stick marble candle bowl'.split(' ');
  const noun1 = w => NOUN[w] || (KNOWN.includes(w) ? w : KNOWN.includes(w.replace(/s$/, '')) ? w.replace(/s$/, '') : '');
  function kindsOf(low, ka, kb) {
    const L = [...new Set((String(low || '').match(/[a-z]+/g) || []).map(noun1).filter(Boolean))], e = String(low || '').match(/each (\w+)/), x = e && noun1(e[1]); let a = ka, b = kb;
    if (x && L.length > 1) { a = x; b = L.includes('seat') ? 'seat' : L.find(k => k !== x); } else if (L.length === 1 && a === b && (a === 'apple' || a === 'counter' || a === 'cube' && L[0] === 'counter')) a = b = L[0];
    return [a, b];
  }
  let MUG = 0; const words1 = (n, k) => { const P1 = window.AwsajP1, w = { sweet: 'candy', teddy: 'bear', cup: MUG ? 'mug' : 'cup' }[k] || k; return n === 1 || w === 'fish' ? w : w === 'candy' ? 'candies' : w === 'leaf' ? 'leaves' : P1 ? P1.kindWord(w, n) : w + 's'; };

  /* ------------------------------------------------------------- Show me: two rows (or two towers) matched one to one, or two lengths lined up at the start line.
     S.dm: { m: 'rows' | 'towers' | 'bars' | 'high', n: [a, b], k: [kinds], nm: [names], num: [shown counts], link, left, ring, res, look, off: [a, b] units, ends, extra } */
  const SM = window.AwsajSM, INK = '#22303c', BLUE = '#1857b8', OG = [['#ffd8b5', '#e07a1f'], ['#cdeedb', '#1e8a4c']], COLS = { red: '#e5484d', blue: '#3b7dd8', green: '#2fb36b', yellow: '#f5c518', orange: '#f28c28', purple: '#9b59b6', pink: '#ec7fb0', brown: '#a9713d' };
  let NOW = null; const els = q => NOW ? [...NOW.querySelectorAll(q)] : [], tw = (t, z) => String(t).length * z * 0.56;
  const TX = (x, y, t, z, col, an) => `<text x="${x}" y="${y}" font-size="${z}" font-weight="800" fill="${col || INK}" text-anchor="${an || 'middle'}" dominant-baseline="middle">${esc(t)}</text>`;
  function shape(k, x, y, L, h, c) { // a length drawn to the right from x, middle y
    const st = `stroke="${INK}" stroke-width="4" stroke-linejoin="round"`, t = y - h / 2, b = y + h / 2;
    if (k === 'pencil' || k === 'crayon' || k === 'pen') { const p = Math.min(L * .3, h * 1.1), q = h * .45; return `<rect x="${x}" y="${t}" width="${L - p}" height="${h}" fill="${c}" ${st}/><rect x="${x}" y="${t}" width="${q}" height="${h}" fill="${k === 'pencil' ? '#f4b6a6' : c}" ${st}/><path d="M${x + L - p} ${t}L${x + L} ${y}L${x + L - p} ${b}Z" fill="${k === 'pencil' ? '#f3d9a4' : c}" ${st}/>`; }
    if (k === 'line') return `<path d="M${x} ${y}H${x + L}" stroke="${c}" stroke-width="${h * .3}" fill="none"/>`;
    if (k === 'worm') return `<rect x="${x}" y="${t}" width="${L}" height="${h}" rx="${h / 2}" fill="${c}" ${st}/>${Array.from({ length: Math.max(1, Math.floor(L / 60)) }, (_, i) => `<path d="M${x + 45 + i * 60} ${t + 4}Q${x + 54 + i * 60} ${y} ${x + 45 + i * 60} ${b - 4}" fill="none" stroke="${INK}" stroke-width="3"/>`).slice(0, -1).join('')}<circle cx="${x + L - h * .4}" cy="${y - h * .12}" r="5" fill="${INK}"/>`;
    if (k === 'ribbon') { const v = h * .4; return `<path d="M${x} ${t}H${x + L}L${x + L - v} ${y}L${x + L} ${b}H${x}Z" fill="${c}" ${st}/>`; }
    return `<rect x="${x}" y="${t}" width="${L}" height="${h}" rx="6" fill="${c}" ${st}/>`;
  }
  function tall(k, x, y, H, w, c, n) { // a height standing on y, middle x
    const st = `stroke="${INK}" stroke-width="4" stroke-linejoin="round"`, t = y - H;
    if (k === 'flower') { const r = Math.min(w * .42, H * .3); return `<path d="M${x} ${y}V${t + r}" stroke="#1e8a4c" stroke-width="12"/><path d="M${x} ${y - H * .25}q${r} ${-r * .9} ${r * 1.3} ${-r * .2}q${-r * .6} ${r * .6} ${-r * 1.3} ${r * .2}Z" fill="#2fb36b" ${st}/>${[0, 72, 144, 216, 288].map(d => `<circle cx="${x + Math.sin(d * Math.PI / 180) * r * .55}" cy="${t + r - Math.cos(d * Math.PI / 180) * r * .55}" r="${r * .45}" fill="${c}" ${st}/>`).join('')}<circle cx="${x}" cy="${t + r}" r="${r * .36}" fill="#f5c518" ${st}/>`; }
    if (k === 'tree') return `<rect x="${x - w * .11}" y="${y - H * .45}" width="${w * .22}" height="${H * .45}" fill="#a9713d" ${st}/><ellipse cx="${x}" cy="${t + H * .33}" rx="${w * .46}" ry="${H * .33}" fill="${c}" ${st}/>`;
    if (k === 'person') { const r = Math.min(w * .22, H * .14); return `<path d="M${x - w * .2} ${y}V${t + r * 3}Q${x - w * .2} ${t + r * 2.1} ${x} ${t + r * 2.1}T${x + w * .2} ${t + r * 3}V${y}Z" fill="${c}" ${st}/><circle cx="${x}" cy="${t + r}" r="${r}" fill="#f2c9a0" ${st}/>`; }
    if (k === 'cubes') { const q = H / n; return Array.from({ length: n }, (_, i) => `<rect x="${x - w * .3}" y="${y - (i + 1) * q}" width="${w * .6}" height="${q}" fill="${c}" ${st}/>`).join(''); }
    return `<rect x="${x - w * .32}" y="${t}" width="${w * .64}" height="${H}" rx="8" fill="${c}" ${st}/>`;
  }
  function drawDm(ctx, D) {
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, on = rm.w > 40 && rm.h > 40, W = 900, H = on ? Math.max(380, Math.min(1050, W * rm.h / rm.w)) : 620, fz = on ? Math.max(26, Math.min(42, 17 * W / rm.w)) : 27, g = [], rh = fz * 2.5, B = H - rh, [a, b] = D.n, mx = Math.max(a, b, 1); let nm = D.nm || ['', ''];
    // lengths and heights: the slide's own two things (tk/slidecolors.js); cubes and trains take their colors only
    const SL = window.AwsajSlide, two = SL && SL.match && /^(bars|high|towers)$/.test(D.m); let MM = null; if (two) { try { MM = SL.match(D.n, nm) || (/new|my/i.test(nm[1]) && D.m !== 'towers' ? SL.match(D.n.slice(0, 1), []) : null); } catch (e) { MM = null; } if (MM && !MM.every(m => m.n)) MM = null; }
    if (MM) { D = Object.assign({}, D, { col: [0, 1].map(r => MM[r] ? MM[r].c : D.col && D.col[r] || (MM[0].n === 'green' ? '#f5a04e' : '#5cc48a')) }); const T0 = ((ctx.dplan && ctx.dplan.steps) || []).map(z => String(z.say)).join(' ').toLowerCase(); if (MM[1] && MM[0].n !== MM[1].n && !/the (top|bottom|left|right)\b/.test(T0) && /^(top|left)$/i.test(nm[0]) && /^(bottom|right)$/i.test(nm[1]) && MM.some(m => new RegExp(`\\b${m.n}\\b`).test(T0))) nm = MM.map(m => cap(m.n)); }
    const own = (r, x, y, w, h, base) => { const m = MM && MM[r]; if (!m || !SL.cut || /^(cubes|train|rod)$/.test(D.k[r])) return ''; if (base) { const cw = Math.min(w * 1.3, h * m.w / m.h); return SL.cut(m, x - cw / 2, y - h, cw, h); } const ch = Math.max(16, Math.min(h, w * m.h / m.w)); return SL.cut(m, x, y - ch / 2, w, ch); };
    const col = i => D.col && D.col[i] ? D.col[i] : OG[i][1], lab = (i, x, y, an) => nm[i] ? TX(x, y, nm[i], Math.min(fz * 1.1, 150 / Math.max(1, tw(nm[i], 1))), MM ? INK : OG[i][1], an) : '';
    if (D.m === 'rows') {
      const lw = nm[0] || nm[1] ? 176 : 100, max = D.max || mx, z = Math.min((W - lw - 24) / max, B * .36), gap = Math.max(50, Math.min(B - 2 * z - 30, z * 1.4)), y0 = (B - 2 * z - gap) / 2, Y = [y0 + z / 2 + 4, y0 + z * 1.5 + gap + 4], X = i => lw + (i + .5) * z, p = z * .86;
      D.n.forEach((n, r) => { const y = Y[r], hd = D.hide && D.hide[r];
        g.push(`<rect x="${lw - 8}" y="${y - z / 2 - 6}" width="${W - lw}" height="${z + 12}" rx="16" fill="${OG[r][0]}" fill-opacity=".45" stroke="${OG[r][1]}" stroke-width="4"/>`);
        g.push(lab(r, lw / 2 - 6, y - fz * .85) + (D.num && D.num[r] ? `<g data-num="${r}">${TX(lw / 2 - 6, nm[r] ? y + fz * .65 : y, String(n), fz * 1.9, OG[r][1])}</g>` : ''));
        if (!hd) for (let i = 0; i < n; i++) { const out = D.left && i >= Math.min(a, b), k = D.k[r]; g.push(`<g data-it="${r}-${i}">${out ? `<circle data-left="1" cx="${X(i)}" cy="${y}" r="${z * .47}" fill="#dbe8fb" stroke="${BLUE}" stroke-width="6"/>` : ''}${k === 'cube' ? `<rect x="${X(i) - p * (out ? .29 : .42)}" y="${y - p * (out ? .29 : .42)}" width="${p * (out ? .58 : .84)}" height="${p * (out ? .58 : .84)}" rx="5" fill="${r ? '#5cc48a' : '#f5a04e'}" stroke="${INK}" stroke-width="4"/>` : pic(k, D.col && D.col[r] || rowCol(D, r, n), X(i) - (out ? p * .38 : p / 2), y - (out ? p * .38 : p / 2), out ? p * .76 : p)}</g>`); }
        if (D.slot && r === 1) for (let i = n; i < D.slot; i++) g.push(`<circle data-slot="1" cx="${X(i)}" cy="${y}" r="${z * .36}" fill="none" stroke="${BLUE}" stroke-width="4" stroke-dasharray="9 8"/>`); });
      for (let i = 0; i < (D.link || 0); i++) g.push(`<path data-link="${i}" d="M${X(i)} ${Y[0] + z / 2 + 10}V${Y[1] - z / 2 - 10}" stroke="${INK}" stroke-width="7" stroke-linecap="round" fill="none"/>`);
      if (D.loop) for (let i = 0; i < D.loop; i++) g.push(`<rect data-link="${i}" x="${X(i) - z * .46}" y="${Y[0] - z / 2 + 2}" width="${z * .92}" height="${Y[1] - Y[0] + z - 4}" rx="${z * .4}" fill="none" stroke="${INK}" stroke-width="6"/>`);
    } else if (D.m === 'towers' || D.m === 'high') {
      const base = B - fz * 2.1, max = D.max || Math.max(a, b, 1), q = Math.min((base - 20) / max, 78), X = [W * .3, W * .7], w = D.m === 'towers' ? Math.min(130, q * 1.5) : 200;
      g.push(`<path d="M${W * .08} ${base}H${W * .92}" stroke="${INK}" stroke-width="6"/>`);
      D.n.forEach((n, r) => { const x = X[r];
        if (D.m === 'towers') { for (let i = 0; i < n; i++) g.push(`<rect data-it="${r}-${i}"${D.left && i >= Math.min(a, b) ? ' data-left="1"' : ''} x="${x - w / 2}" y="${base - (i + 1) * q}" width="${w}" height="${q}" fill="${D.left && i >= Math.min(a, b) ? '#9cc2f5' : D.col && D.col[r] || (r ? '#5cc48a' : '#f5a04e')}" stroke="${INK}" stroke-width="4"/>`); }
        else if (n && !(D.hide && D.hide[r])) g.push(`<g data-bar="${r}">${own(r, x, base, w, n * q, 1) || tall(D.k[r], x, base, n * q, w, D.col && D.col[r] || (r ? '#5cc48a' : '#f5a04e'), n)}</g>`);
        const t = nm[r], N = D.num && D.num[r], z = Math.min(fz * 1.25, 300 / Math.max(1, tw(t + (N ? ': ' + n : ''), 1))); g.push(`<g data-num="${r}">${TX(x, base + fz * 1.15, t ? t + (N ? ': ' + n : '') : N ? String(n) : '', t ? z : fz * 1.7, MM ? INK : OG[r][1])}</g>`); });
      for (let i = 0; i < (D.link || 0); i++) g.push(`<path data-link="${i}" d="M${X[0] + w / 2 + 8} ${base - (i + .5) * q}H${X[1] - w / 2 - 8}" stroke="${INK}" stroke-width="5" stroke-dasharray="12 9" fill="none"/>`);
      if (D.ends) D.n.forEach((n, r) => { if (D.hide && D.hide[r]) return; const y = base - n * q; g.push(`<path data-end="${r}" d="M${r ? X[1] + w * .55 : X[0] - w * .55} ${y}H${r ? W * .08 : W * .92}" stroke="${BLUE}" stroke-width="5" stroke-dasharray="14 10" fill="none"/>`); });
      if (D.ring != null) [].concat(D.ring).forEach(r => { const h = Math.max(D.n[r], .3) * q; g.push(`<rect data-ring="1" x="${X[r] - w * .72}" y="${Math.max(4, base - h - 12)}" width="${w * 1.44}" height="${Math.min(h + 15, base)}" rx="18" fill="none" stroke="${BLUE}" stroke-width="8"/>`); });
    } else {
      const lw = Math.min(200, Math.max(90, 26 + Math.max(tw(nm[0], fz * 1.1), tw(nm[1], fz * 1.1)))), max = D.max || mx, u = (W - lw - 60) / max, h = Math.min(B * .24, 100), Y = [B * .27, B * .7], of = D.off || [0, 0];
      g.push(`<path data-start="1" d="M${lw} ${B * .06}V${B * .92}" stroke="${INK}" stroke-width="6"/>`);
      D.n.forEach((n, r) => { g.push(lab(r, lw / 2 - 4, Y[r])); if (n && !(D.hide && D.hide[r])) g.push(`<g data-bar="${r}" data-u="${u}">${D.k[r] === 'train' || D.k[r] === 'rod' ? Array.from({ length: n }, (_, i) => `<rect x="${lw + (of[r] + i) * u}" y="${Y[r] - Math.min(h, u) / 2}" width="${u}" height="${Math.min(h, u)}" fill="${D.col && D.col[r] || (r ? '#5cc48a' : '#f5a04e')}" stroke="${INK}" stroke-width="4"/>`).join('') : own(r, lw + of[r] * u, Y[r], n * u, h) || shape(D.k[r], lw + of[r] * u, Y[r], n * u, D.k[r] === 'worm' ? h * .7 : h, D.col && D.col[r] || (r ? '#5cc48a' : '#f5a04e'))}</g>`); });
      if (D.ends) D.n.forEach((n, r) => { if (D.hide && D.hide[r]) return; const x = lw + (of[r] + n) * u; g.push(`<path data-end="${r}" d="M${x} ${r ? Y[1] + h * .6 : Y[0] - h * .6}V${r ? B * .06 : B * .92}" stroke="${BLUE}" stroke-width="5" stroke-dasharray="14 10" fill="none"/>`); });
      if (D.ring != null) [].concat(D.ring).forEach(r => g.push(`<rect data-ring="1" x="${lw - 10}" y="${Y[r] - h * .68}" width="${D.n[r] * u + 24}" height="${h * 1.36}" rx="18" fill="none" stroke="${BLUE}" stroke-width="8"/>`));
      if (D.max > mx && D.more) g.push(`<path data-more="1" d="M${lw + mx * u + 6} ${Y[1]}H${W - 40}" stroke="${BLUE}" stroke-width="7" stroke-dasharray="16 12"/>`);
    }
    if (D.res) { const z = Math.min(fz * 1.6, (W - 60) / Math.max(1, tw(D.res, 1))); g.push(`<g data-res="1"><rect x="${W / 2 - Math.min(W - 16, tw(D.res, z) + 56) / 2}" y="${H - rh + 6}" width="${Math.min(W - 16, tw(D.res, z) + 56)}" height="${rh - 14}" rx="16" fill="#fff" stroke="${BLUE}" stroke-width="5"/>${TX(W / 2, H - rh / 2 + 1, D.res, z, BLUE)}</g>`); }
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Match and compare">${g.join('')}</svg>`; NOW = ctx.v.box.querySelector('svg'); size(ctx, W, H);
  }
  const EQT = (t, v, d) => `${TK.EQ.op(t)}${TK.EQ.op('=')}${TK.EQ.a(v, d)}`, cap = t => t.charAt(0).toUpperCase() + t.slice(1);
  const NUMW = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty'];
  function planOf(s, I) {
    const Q = I.low, { y, o, g, a } = SM, A = SM.lower(I.answer), near = A + (I.exact ? '' : ' ' + SM.lower(I.how.join(' ')).replace(/circle yes or no|yes or no/g, ' ') + ' ' + Q.replace(/yes ?no|yes or no|circle (yes|no)\b.*|\?.*\bno\b/g, ' ')), YN = /^(circle |answer:? )?(yes|true|no|false)\b/.exec(A), yn = YN ? /yes|true/.test(YN[2]) : / circle (yes|no)\b|(yes|no)\.?$/.test(near) ? /yes/.test(/ circle (yes|no)\b|(yes|no)\.?$/.exec(near)[0]) : null;
    let n = [s.A.length, s.bq && !s.B.length ? s.bans == null ? s.A.length : s.bans : s.B.length], [ka, kb] = kindsOf(Q, s.ka, s.kb); MUG = /\bmug/.test(Q); const T = I.text, st = [];
    const push = (say, d, mo) => { const D = JSON.parse(JSON.stringify(Object.assign(cur, d))); st.push({ say, run: S => { S.dm = JSON.parse(JSON.stringify(D)); }, mo }); }, cur = {};
    /* names for the two rows: "Ali has 5 ... Sara has 7", "KhalidYousef", A and B, or the counts */
    const NOTN = /^(Circle|Draw|Count|Write|Yes|No|True|False|Is|Can|Compare|Which|The|Who|Find|Is|You)$/, hs = [...T.matchAll(/([A-Z][a-z]+) has (\d+)/g)].filter(m => !NOTN.test(m[1])), run = T.match(/\b([A-Z][a-z]+)([A-Z][a-z]+)\b/); let nm = null;
    if (hs.length > 1 && +hs[0][2] === n[0] && +hs[1][2] === n[1]) nm = [hs[0][1], hs[1][1]]; else if (hs.length > 1 && +hs[0][2] === n[1] && +hs[1][2] === n[0]) { nm = [hs[0][1], hs[1][1]]; n.reverse(); } else if (run && !NOTN.test(run[1]) && !/^(Qr|Mm)/.test(run[1])) nm = [run[1], run[2]]; else if (/(^|[^A-Za-z])AB($|[^A-Za-z])/.test(T)) nm = ['A', 'B'];
    const d = Math.abs(n[0] - n[1]), hi = n[0] >= n[1] ? 0 : 1, lo = 1 - hi, m = Math.min(...n), sp = i => (i ? g : o), same = d === 0;

    /* ---- lengths and heights */
    const isL = s.mode === 'lengths' || s.mode === 'towers' && /tall|short|high|height/.test(Q + near) && !/more|<|less|greater/.test(Q); if (/which word is/.test(Q)) return null;
    const tower = s.mode === 'towers', M = tower ? 'towers' : 'rows', kn = i => words1(n[i], tower ? 'cube' : [ka, kb][i]), NM = i => nm ? nm[i] : tower ? `the tower of ${n[i]}` : /plate/.test(Q) ? `the plate of ${n[i]}` : `the set of ${n[i]}`, one = n[0] + n[1] === 2 && n[0] === 1;
    const base = { m: M, n, k: [ka, kb], nm: nm || ['', ''], num: [1, 1], max: Math.max(...n, 1) };
    const nl = [T.match(/\d+/) ? 0 : 0], showN = i => `${nm ? nm[i] + ': ' : ''}${n[i]} ${kn(i)}`; void nl;
    const s1 = say => push(say || (n[0] === n[1] && !nm && ka === kb ? `Here are the 2 ${tower ? 'towers' : /plate/.test(Q) ? 'plates' : 'groups'}: ${o(String(n[0]))} and ${g(String(n[1]))}.` : `Count each one. ${o(showN(0))}. ${g(showN(1))}.`), base, q => { q.appear(els('[data-it^="0-"]'), { gap: 90 }); q.appear(els('[data-it^="1-"]'), { gap: 90 }); q.fade(els('[data-num]')); });
    const s2 = say => { if (m) push(say || `Match them: 1 with 1. ${W2.plural(m, 'pair')}.`, { link: m }, q => q.draw(els('[data-link]'), { gap: 120 })); };
    const s3 = say => push(say || (same ? 'All have a partner. 0 left over.' : `${sp(hi)(cap(NM(hi)))} has ${y(String(d))} left over.`), { left: !same }, q => same ? q.light(els('[data-link]')) : q.ring(els('[data-left]')));
    const end = (say, why, echo, res, d2, mo) => push(say + SM.end(why, echo), Object.assign({ res }, d2), q => { if (mo) mo(q); q.fade(els('[data-res]')); });
    const fin = (kind, eq) => ({ kind, eq: eq ? z => EQT(eq[0], eq[1], z) : () => '', steps: st }), sgn = (p, q) => p < q ? '<' : p > q ? '>' : '=', rel = (p, q) => p < q ? 'less than' : p > q ? 'greater than' : 'equal to';

    if (isL) return lengths();
    /* <, > or = ; "4 is less than ... 5" ; which card is true or false */
    const claimed = I.claim ? SM.lower(I.claim.say) : Q, NW = t => t.replace(new RegExp('\\b(' + NUMW.join('|') + ')\\b', 'g'), w => String(NUMW.indexOf(w)));
    if (/<, > or =|write the sign|<|>/.test(Q) || /is less than|is greater than|is equal to|is bigger than|bigger than/.test(NW(claimed)) && /\d/.test(NW(Q)) || /^\d+ \d+$/.test(Q) && /[<>=]/.test(near)) {
      const cards = [...Q.replace(/<, > or =/g, '').matchAll(/(\d)\s*([<>=])\s*(\d+)/g)].map(z => [+z[1], z[2], +z[3]]).map(z => z), pair = `${n[0]} ${sgn(...n)} ${n[1]}`;
      const tail = NW(Q).split(/or =\.?|sign\./).pop().match(/\d+/g) || [], two = tail.length === 4 ? [[+tail[0], +tail[1]], [+tail[2], +tail[3]]].filter(z => !(z[0] === n[0] && z[1] === n[1])) : [];
      const cl = NW(claimed).match(/(\d+) ?(?:is )?(less than|greater than|equal to|bigger than|smaller than|<|>|=) ?(\d+)/), isC = /true|false/.test(Q) || I.claim, bad = /false card|card is false/.test(Q);
      s1(); s2(); s3(same ? 'All have a partner. They are the same.' : `${sp(hi)(String(n[hi]))} has ${y(String(d))} left over. So ${n[hi]} is more.`);
      if (/card/.test(Q)) { if (!near.replace(/ /g, '').includes(`${n[0]}${bad ? '' : sgn(...n)}`) ) return null; const w = bad ? `${n[0]} ${sgn(n[1], n[0])} ${n[1]}` : pair; if (!near.includes(w)) return null;
        end(`${n[0]} is ${rel(...n)} ${n[1]}. So the ${bad ? 'false' : 'true'} card is ${a(w)}.`, same ? 'The 2 towers are the same.' : `${n[hi]} has cubes left over.`, `<b>${n[0]}</b> is ${rel(...n)} <b>${n[1]}</b>.`, bad ? `${w} is false. ${pair}` : pair); return fin('card', [bad ? 'False card' : 'True card', w]); }
      if (isC && cl) { if (+cl[1] !== n[0] || +cl[3] !== n[1]) return null; const ok = { '<': n[0] < n[1], '>': n[0] > n[1], '=': same, 'less than': n[0] < n[1], 'smaller than': n[0] < n[1], 'greater than': n[0] > n[1], 'bigger than': n[0] > n[1], 'equal to': same }[cl[2]]; if (yn == null || yn !== ok) return null; const w = ok ? 'True' : 'False';
        end(`${n[0]} is ${rel(...n)} ${n[1]}. The answer is ${a(w)}.`, same ? 'All have a partner.' : `${n[hi]} has ${d} left over.`, `<b>${n[0]}</b> is ${rel(...n)} <b>${n[1]}</b>.`, `${w}: ${pair}`); return fin('claim', ['The answer', w]); }
      if (two.length) push(`Now the other one: ${o(String(two[0][0]))} and ${g(String(two[0][1]))}. ${two[0][0]} is ${rel(...two[0])} ${two[0][1]}.`, { n: two[0], link: Math.min(...two[0]), left: two[0][0] !== two[0][1], max: Math.max(...n, ...two[0]) }, q => { q.appear(els('[data-it]'), { gap: 60 }); q.draw(els('[data-link]'), { gap: 60 }); });
      const words = /circle the words/.test(Q), all = [n].concat(two), ord = two.length && NW(Q).indexOf(`${two[0][0]} ${two[0][1]}`) < NW(Q).indexOf(`${n[0]} ${n[1]}`) ? all.slice().reverse() : all, R = ord.map(z => `${z[0]} ${sgn(...z)} ${z[1]}`); if (I.exact && !words && !R.every(r => NW(near).includes(r) || NW(near).trim() === r[r.indexOf(' ') + 1])) return null; if (words && I.exact && !near.includes(rel(...n))) return null;
      end(words ? `${n[0]} is ${a(rel(...n))} ${n[1]}.` : `Write the sign: ${R.map(a).join(' and ')}.`, same ? 'The 2 numbers are the same.' : 'The open side looks at the greater number.', `<b>${n[0]}</b> is ${rel(...n)} <b>${n[1]}</b>.`, words ? `${n[0]} is ${rel(...n)} ${n[1]}` : R.join(' and ')); return fin('sign', [words ? 'Words' : 'Sign', words ? rel(...n) : R.map(r => r.split(' ')[1]).join(' and ')]);
    }
    /* 1 for each: can each child have an apple? */
    const each = Q.match(/each (\w+)/), L0 = each && noun1(each[1]) === ka && ka !== kb && /can each|for each|each \w+ (can|sit)|1 \w+ for/.test(Q);
    if (s.odd && !tower && !(each && L0)) return null;
    if (L0 || /for each/.test(Q) && each && noun1(each[1])) {
      const X = words1(2, ka), x = words1(1, ka), yy = words1(2, kb), y1 = words1(1, kb), ok = n[1] >= n[0], cap1 = cap(x);
      if (/draw 1|1 \w+ for each/.test(Q)) { if (n[0] !== n[1] || !I.ans.concat(TK.numsIn(near)).includes(n[0])) return null; push(`There are ${o(String(n[0]))} ${words1(n[0], ka)}.`, Object.assign({}, base, { hide: [0, 1], num: [1, 0] }), q => q.appear(els('[data-it]'), { gap: 120 })); push(`Give each ${x} 1 ${y1}.`, { hide: null, link: m }, q => { q.appear(els('[data-it^="1-"]'), { gap: 160 }); q.draw(els('[data-link]'), { gap: 100 }); });
        end(`Count the ${yy}: ${a(String(n[1]))}.`, `${cap(yy)} match ${X}: 1 with 1.`, `<b>${n[0]}</b> ${X}, <b>${n[1]}</b> ${yy}.`, `${n[1]} ${words1(n[1], kb)}`, { num: [1, 1] }, q => q.ring(els('[data-it^="1-"]'))); return fin('one each', [cap(yy), String(n[1])]); }
      if (yn == null ? I.exact : yn !== ok) return null; const w = ok ? 'Yes' : 'No';
      push(`There are ${o(`${n[0]} ${words1(n[0], ka)}`)} and ${g(`${n[1]} ${words1(n[1], kb)}`)}.`, base, q => { q.appear(els('[data-it^="0-"]'), { gap: 100 }); q.appear(els('[data-it^="1-"]'), { gap: 100 }); }); push(`Draw a line from each ${x} to 1 ${y1}.`, { link: m }, q => q.draw(els('[data-link]'), { gap: 260 }));
      push(ok ? `Each ${x} has 1 ${y1}.${d ? ` ${d} ${words1(d, kb)} left over.` : ''}` : `${d} ${words1(d, ka)} ${d === 1 ? 'has' : 'have'} no ${y1}.`, { left: !same }, q => same ? q.light(els('[data-it]')) : q.ring(els('[data-left]')));
      end(`Can each ${x} have 1 ${y1}? ${a(w)}.`, ok ? `No ${x} is left over.` : `There are not enough ${yy}.`, ok ? `Each <b>${x}</b> has a <b>${y1}</b>.` : `<b>${d}</b> ${words1(d, ka)} ${d === 1 ? 'has' : 'have'} no <b>${y1}</b>.`, `${w}. ${ok ? `Each ${x} has 1 ${y1}` : `${d} ${words1(d, ka)} ${d === 1 ? 'has' : 'have'} no ${y1}`}`); void cap1; return fin('each', ['Yes or no', w]);
    }
    if (/difference|how many (more|fewer)/.test(Q) || !Q && /partner|extra/.test(near)) {
      const cl = Q.match(/is (\d+)\. ?circle true/) || I.claim && SM.lower(I.claim.say).match(/is (\d+)/), few = /how many fewer/.test(Q), fw = few ? lo : hi; if (!cl && !TK.numsIn(near).includes(d)) return null; if (cl && (yn == null || (+cl[1] === d) !== yn)) return null;
      s1(); s2(); s3(`${W2.plural(d, words1(1, tower ? 'cube' : [ka, kb][hi])).replace(/^(\d+) .*/, '$1')} left over. That is the difference.`);
      const w = cl ? (yn ? 'True' : 'False') : String(d); end(cl ? `The difference is ${d}, not ${cl[1]}. The answer is ${a(w)}.`.replace(`, not ${d}`, '') : nm && /how many/.test(Q) ? `${nm[fw]} has ${a(String(d))} ${few ? 'fewer' : 'more'}.` : `The difference is ${a(w)}.`, `${n[hi]} − ${n[lo]} = ${d}.`, nm && /how many/.test(Q) ? `${nm[fw]} has <b>${d}</b> ${few ? 'fewer' : 'more'}.` : `The difference is <b>${d}</b>.`, `${n[hi]} − ${n[lo]} = ${d}`); return fin('difference', cl ? ['The answer', w] : ['Difference', w]);
    }
    /* pairs: odd or even */
    if (/odd|even\b|make pairs|each pair|no partner/.test(Q)) {
      const N = n[0] + n[1], ev = N % 2 === 0; if (d > 1) return null; if (/odd or even|even or odd|evenodd/.test(Q) && !new RegExp('\\b' + (ev ? 'even' : 'odd') + '\\b').test(near)) return null; if (!/odd or even|even or odd|evenodd/.test(Q) && I.exact && !TK.numsIn(near).includes(m) && !/no partner/.test(near)) return null;
      const w = kn(0) === 'child' ? 'children' : words1(2, ka), po = /odd|even\b/.test(Q + near); push(`Count them all: ${y(`${N} ${words1(N, ka)}`)}. Put them in 2 rows.`, Object.assign({}, base, { num: [0, 0] }), q => q.appear(els('[data-it]'), { gap: 120 })); push(`Make pairs. A pair is 2. We have ${o(W2.plural(m, 'pair'))}.`, { loop: m }, q => q.draw(els('[data-link]'), { gap: 260 }));
      push(ev ? `Is 1 left over? No. All the ${w} have a partner.` : `Is 1 left over? Yes. 1 ${words1(1, ka)} has no partner.`, { left: !ev }, q => ev ? q.light(els('[data-link]')) : q.ring(els('[data-left]')));
      end(/no partner/.test(Q) ? `Circle the ${a(`1 ${words1(1, ka)}`)} left over.` : po ? `${N} is ${a(ev ? 'even' : 'odd')}.` : `${N} ${w} make ${a(W2.plural(m, 'pair'))}.`, ev ? 'Even: 0 left over.' : 'Odd: 1 left over.', po ? `<b>${N}</b> is <b>${ev ? 'even' : 'odd'}</b>.` : `<b>${m}</b> pairs${ev ? '' : ', 1 left over'}.`, `${W2.plural(m, 'pair')}${ev ? '' : ' and 1 left over'}${po ? `: ${ev ? 'even' : 'odd'}` : ''}`); return fin('pairs', po ? [String(N), ev ? 'even' : 'odd'] : ['Pairs', String(m)]);
    }
    /* draw more, fewer or the same; make it fair */
    if (/make it fair|make the sets the same/.test(Q) && d) {
      const mv = /move/.test(near); if (mv && d % 2) return null; const k = mv ? d / 2 : d; if (!TK.numsIn(near).includes(k)) return null; s1(); s2(); s3(`${sp(hi)(cap(NM(hi)))} has ${y(String(d))} more. ${mv ? 'It is not fair.' : 'They are not the same.'}`);
      const e = mv ? n[hi] - k : n[hi], nn = [e, e]; end(mv ? `Move ${a(String(k))} to the other one. Now both have ${e}.` : `Add ${a(String(k))} more ${words1(k, [ka, kb][lo])}. Now both have ${e}.`, 'The same number in each one.', `Now <b>${e}</b> and <b>${e}</b>.`, `${e} and ${e}`, { n: nn, link: e, left: false }, q => q.appear(els(`[data-it="${lo}-${e - 1}"], [data-link="${e - 1}"]`), { gap: 200 })); return fin('make it fair', [mv ? 'Move' : 'Add', String(k)]);
    }
    /* the doubling pot: put n in, the same again comes out */
    if (/doubling pot|on the other side/.test(Q) && same) {
      const N = 2 * m, w = words1(2, ka), b1 = /doubling pot/.test(Q); if (I.exact && !TK.numsIn(near).includes(N)) return null;
      push(b1 ? `Put ${o(`${m} ${words1(m, ka)}`)} in the pot.` : `Count one side: ${o(`${m} ${words1(m, ka)}`)}.`, Object.assign({}, base, { nm: ['', ''], hide: [0, 1], num: [1, 0] }), q => q.appear(els('[data-it^="0-"]'), { gap: 160 }));
      push(`Double means the same again. Put ${g(`${m} more`)}: 1 under 1.`, { hide: null, num: [1, 1], link: m }, q => { q.appear(els('[data-it^="1-"]'), { gap: 200 }); q.draw(els('[data-link]'), { gap: 90 }); });
      end(`Count them all: ${a(`${N} ${w}`)}.`, `Double ${m} is ${m} and ${m}.`, `Double <b>${m}</b> is <b>${N}</b>.`, `${m} + ${m} = ${N}`, {}, q => q.ring(els('[data-it]'), { gap: 120 })); return fin('double', ['Double ' + m, String(N)]);
    }
    const dr = Q.match(/draw (more|fewer)|draw the same|same (amount|dots|spots)|show double|make (a )?double/);
    if (dr && !/\?/.test(Q.replace(/double or not.*/, '?'))) {
      const more = dr[1]; if (more && !(s.bq && s.bans != null) && !same) { if ((more === 'more') !== (n[1] > n[0])) return null; } if (more) n[1] = more === 'more' ? n[0] + 1 : Math.max(0, n[0] - 1); else if (!same) return null;
      const dbl = /double/.test(Q + near), k1 = words1(2, kb); if (more ? !new RegExp(`\\b${n[1]}\\b|\\b0 to`).test(near) && I.exact : I.exact && !TK.numsIn(near).includes(dbl ? 2 * n[0] : n[0]) && !TK.numsIn(near).includes(n[0])) return null;
      push(`Count the first one: ${o(`${n[0]} ${words1(n[0], ka)}`)}.`, Object.assign({}, base, { n: [n[0], n[1]], hide: [0, 1], num: [1, 0], max: Math.max(...n) }), q => q.ring(els('[data-it^="0-"]')));
      push(more ? `${cap(more)} than ${n[0]}: we need ${more === 'more' ? 'a greater' : 'a smaller'} number. ${more === 'more' ? n[1] : n[1]} is ${more === 'more' ? '1 more' : '1 fewer'}.` : `Put 1 under each one. Stop when all have a partner.`, { hide: null, link: Math.min(...n) }, q => { q.appear(els('[data-it^="1-"]'), { gap: 200 }); q.draw(els('[data-link]'), { gap: 80 }); });
      const L = more === 'more' ? `${n[0] + 1} or more` : `0 to ${n[0] - 1}`; end(more ? `Draw ${a(L)} ${k1}. We drew ${n[1]}.` : dbl ? `${n[0]} and ${n[1]}: the same. Double ${n[0]} is ${a(String(2 * n[0]))}.` : `Draw ${a(String(n[1]))} ${k1}. They are the same.`, more ? `Any number ${more === 'more' ? 'greater' : 'less'} than ${n[0]} is right.` : 'Each one has a partner.', more ? `<b>${n[1]}</b> is ${more} than <b>${n[0]}</b>.` : dbl ? `Double <b>${n[0]}</b> is <b>${2 * n[0]}</b>.` : `<b>${n[0]}</b> and <b>${n[1]}</b>: the same.`, more ? `${L} ${k1}` : dbl ? `${n[0]} + ${n[1]} = ${2 * n[0]}` : `${n[1]} ${k1}`, { num: [1, 1] }); return fin(more ? 'draw ' + more : dbl ? 'double' : 'the same', [more ? 'Draw' : dbl ? 'Double ' + n[0] : 'Draw', more ? L : String(dbl ? 2 * n[0] : n[1])]);
    }
    /* one thing and its match */
    if (one && ka === kb && /match|same|shadow|circle the \w+\.?$|where does/.test(Q)) {
      if (/which|2 that/.test(Q) && !/match|same/.test(near)) return null; const w = words1(1, ka); push(`Look at the ${y(w)}.`, Object.assign({}, base, { num: [0, 0], hide: [0, 1], max: 3 }), q => q.appear(els('[data-it]'))); push('Find the one that looks the same.', { hide: null, link: 1 }, q => { q.appear(els('[data-it="1-0"]')); q.draw(els('[data-link]')); });
      end(/different/.test(Q) ? `They are ${a('the same')}.` : `The ${w} matches ${a('the ' + w)}.`, 'They are the same kind.', `The <b>${w}</b> matches the <b>${w}</b>.`, `The ${w} matches the ${w}`, {}, q => q.ring(els('[data-it]'))); return fin('match', ['Match', w]);
    }
    /* are they the same? fair, equal, halves, a double, an array */
    const word = /fair/.test(Q) ? 'fair' : /hal(f|ves)/.test(Q) ? 'halves' : /double/.test(Q) ? 'a double' : /array/.test(Q) ? 'an array' : /equal(ly)?|the same|both|6 too/.test(Q) ? 'equal' : /same amount|dots/.test(Q) && ka !== kb ? 'the same' : /share/.test(Q + near) || !Q && /each: \d/.test(near) ? 'shared' : '';
    if (word && !/more/.test(Q)) {
      if (word === 'shared' || !Q && !/circle (yes|no)/.test(near)) { const to = NW(Q + ' ' + near).match(/(?:between|among|for|with) (?:the )?(\d) (?!each)[a-z]/); if (to && +to[1] !== 2) return null; if (d > 1 || !TK.numsIn(near).includes(m)) return null; s1(`Share 1 at a time. 1 here, 1 there.`); s2(`Match them: 1 with 1. ${W2.plural(m, 'pair')}.`); if (d) s3('1 is left over. We do not share it.'); end(`Each one gets ${a(String(m))}.${d ? ' 1 is left over.' : ''}`, 'Both have the same number.', `<b>${m}</b> and <b>${m}</b>. It is fair.`, `${m} each${d ? ', 1 left over' : ''}`); return fin('share', ['Each', String(m)]); }
      const pick = /\b(circle|find|point to) the|which shows/.test(Q) && !/yes|no\b/.test(Q.replace(/not? /g, '')), neg = /^not|not a double|not (fair|equal|double|the same|an array)|\bno\b/.test(near); if (pick && !same) return null; if (!pick && (I.exact || yn != null) && (yn != null ? yn !== same : neg === same)) return null; const TF = /yes ?or ?no|yes ?no|are the|is the|is it|is \w+ right|is half|too\?/.test(Q) && !/double or not/.test(Q);
      s1(); s2(); s3(same ? 'All have a partner. 0 left over.' : `${sp(hi)(String(n[hi]))} has ${y(String(d))} left over. They are not the same.`);
      const Z = word === 'halves' ? `half of ${2 * m}` : word, res = same ? `${n[0]} and ${n[1]}: ${word === 'halves' ? 'halves' : word}` : `${n[0]} and ${n[1]}: not ${word}`; end(`${TF ? a(same ? 'Yes' : 'No') + '. ' : ''}${n[0]} and ${n[1]} are ${same ? 'the same' : 'not the same'}${word === 'halves' && !same ? `: they are ${TF ? 'not halves' : a('not halves')}` : word === 'equal' || word === 'the same' ? '' : `: ${same ? (word === 'halves' ? 'each group is ' : 'it is ') : 'it is '}${TF ? Z : a((same ? '' : 'not ') + word)}`.replace(/: it is (fair|a double|an array)/, same ? '$&' : ': it is not $1')}.`, word === 'halves' ? 'Halves are 2 equal groups.' : word === 'fair' ? 'Fair means the same for each one.' : word === 'a double' ? 'A double is the same number 2 times.' : word === 'an array' ? 'In an array, the rows are equal.' : 'The same number means equal.', word === 'a double' && same ? `Double <b>${m}</b> is <b>${2 * m}</b>.` : `<b>${n[0]}</b> and <b>${n[1]}</b>: ${same ? '' : 'not '}${word === 'halves' ? 'halves' : word}.`, res); return fin(word.replace(/^an? /, ''), [cap(word.replace(/^an? /, '')) + '?', same ? 'Yes' : 'No']);
    }
    /* which has more, fewer, is greater ... */
    const less = /fewer|less|smaller|smallest/.test(Q.replace(/fewer ?more ?(same)?|fewermore(same)?|more ?fewer/g, '')), more = /more|bigger|greater|most|greatest|compare/.test(Q.replace(/fewer ?more ?(same)?|fewermore(same)?/g, '')), pickW = /circle the word/.test(Q), num = /number|bigger|greater|smaller/.test(Q) && !/set|group|box|tower/.test(Q);
    if (pickW) { const sb = (T.match(/([A-Z][a-z]+) has ?(?:\.\.\.|…|fewer|more)/g) || []).map(z => z.split(' ')[0]).filter(z => nm && nm.includes(z)).pop(), i = sb ? nm.indexOf(sb) : 0, w = same ? 'the same' : n[i] < n[1 - i] ? 'fewer' : 'more'; if (!near.includes(w.replace('the ', '')) || !nm) return null; s1(); s2(); s3(); end(`${nm[i]} has ${a(w)}${same ? ' as' : ''} ${same ? '' : 'than '}${nm[1 - i]}.`.replace('</span> as ', '</span> number as '), same ? 'All have a partner.' : `${nm[hi]} has ${d} left over.`, same ? `<b>${n[0]}</b> and <b>${n[1]}</b>: the same.` : `<b>${n[i]}</b> is ${w} than <b>${n[1 - i]}</b>.`, `${nm[i]}: ${w}`); return fin('the word', [nm[i], w]); }
    if (less || more) {
      if (/fewer than \d|more than \d/.test(Q)) return null; const both = less && more || /compare the/.test(Q) || /show the set with more/.test(Q), w = less && !both ? lo : hi, nn = n[w], O = n[1 - w]; if (same) { if (!/same/.test(near)) return null; s1(); s2(); s3(); end(`They have ${a('the same')} amount.`, 'All have a partner.', `<b>${n[0]}</b> and <b>${n[1]}</b>: the same.`, `${n[0]} and ${n[1]}: the same`); return fin('more', ['Compare', 'the same']); }
      const kW = [ka, kb][w], hit = TK.numsIn(near).includes(nn) || nm && new RegExp('\\b' + nm[w].toLowerCase() + '\\b').test(near) || ka !== kb && near.includes(words1(2, kW)) && !near.startsWith(words1(2, [ka, kb][1 - w])), pos = /\b(top|bottom|on top)\b/.exec(near); if (I.exact && !hit && !both && !/\w+ (set|socks)|taller|more/.test(near)) return null; void pos; if (I.exact && TK.numsIn(A).length && !TK.numsIn(A).includes(nn) && !both && !(ka !== kb && A.includes(`circle the ${words1(2, kW)}`))) return null;
      const cW = [...A.matchAll(/(red|blue|green|yellow|orange|purple|pink)/g)].map(z => z[1]); if (cW.length && ka === kb && !cur.col) { const c = [null, null]; c[/fewer (red|blue|green|yellow)/.test(A) && !/more \w+ \w+; fewer/.test(A) ? lo : hi] = COLS[cW[0]]; if (cW[1]) c[c[0] ? 1 : 0] = COLS[cW[1]]; if (c[0] || c[1]) base.col = c.map((q, i) => q || (cW[0] === 'blue' ? COLS.yellow : COLS.blue)); }
      if (num && !nm) s1(`Show each number: ${o(String(n[0]))} and ${g(String(n[1]))}.`); else s1(); s2(); s3(num && !nm ? `${sp(hi)(String(n[hi]))} has ${y(String(d))} left over. ${sp(lo)(String(n[lo]))} has 0 left over.` : null);
      const nW = num && !nm ? String(nn) : ka !== kb && !nm ? 'the ' + words1(2, kW) : nm ? nm[w] : NM(w), v = num ? (less ? 'smaller' : /bigger/.test(Q) ? 'bigger' : 'greater') : less && !both ? 'fewer' : 'more';
      end(both ? `More: ${a(nm ? nm[hi] : `${n[hi]} ${words1(n[hi], [ka, kb][hi])}`)}. Fewer: ${a(nm ? nm[lo] : `${n[lo]} ${words1(n[lo], [ka, kb][lo])}`)}.` : num && !nm ? `The ${v} number is ${a(nW)}.` : `${a(cap(nW))} ${/^the \w+s$/.test(nW) ? 'have' : 'has'} ${v}.`, `${n[hi]} has ${d} left over.`, `<b>${n[w]}</b> is ${num ? v : less && !both ? 'fewer' : 'more'} than <b>${O}</b>.`, both ? `More: ${n[hi]}   Fewer: ${n[lo]}` : num && !nm ? `${n[w]} is ${v} than ${O}` : `${cap(nW)}: ${v}`); return fin(v, [cap(v), nm || num ? nW : String(nn)]);
    }
    /* how many? */
    if (/how many|count the|box with|hoop with|ten frames? that/.test(Q)) {
      const wn = Q.match(/(?:with|shows?) (\d+)/); if (wn) { const v = +wn[1], i = n.indexOf(v); if (i < 0 || same) return null; if (nm && I.exact && !new RegExp('\\b' + nm[i].toLowerCase() + '\\b').test(near)) return null; s1(); push(`Find ${y(String(v))}. The other one has ${n[1 - i]}. That is ${n[1 - i] < v ? 'too few' : 'too many'}.`, {}, q => q.ring(els(`[data-it^="${1 - i}-"]`), { gap: 60 })); end(`Circle ${a(nm ? nm[i] : NM(i))}.`, `It has ${v}.`, `This one shows <b>${v}</b>.`, `${nm ? nm[i] + ' shows ' : ''}${v}`, {}, q => q.ring(els(`[data-it^="${i}-"]`), { gap: 60 })); return fin('find', ['Circle', nm ? nm[i] : String(v)]); }
      const i = ka !== kb && !Q.includes(words1(2, ka)) || ka !== kb && new RegExp('count the ' + words1(2, kb)).test(Q) ? 1 : 0; if (!TK.numsIn(near).includes(n[i])) return null; const w = words1(n[i], [ka, kb][i]), solo = ka === kb; push(solo ? `Touch each ${words1(1, ka)} 1 time.` : `Look at the 2 rows. 1 ${words1(1, kb)} for each ${words1(1, ka)}.`, Object.assign({}, base, solo ? { hide: [0, 1], nm: ['', ''] } : { link: m }, { num: [0, 0] }), q => q.appear(els('[data-it]'), { gap: 100 }));
      push(`Count: ${Array.from({ length: n[i] }, (_, j) => j + 1).join(', ')}.`, {}, q => q.ring(els(`[data-it^="${i}-"]`), { gap: 420 })); end(`There ${n[i] === 1 ? 'is' : 'are'} ${a(`${n[i]} ${w}`)}.`, 'The last number we say tells how many.', `There are <b>${n[i]}</b> ${w}.`, `${n[i]} ${w}`); return fin('how many', ['How many', String(n[i])]);
    }
    return null;

    function lengths() {
      const high = s.mode === 'towers' || /tall|height|tower|flower|tree|higher/.test(Q.replace(/lengths? and heights?/g, '')); let it = (Q.match(/ribbon|pencil|line\b|worm|rod\b|train|tower|flower|tree|crayon|pen\b/) || [])[0] || (high || window.AwsajSlide && window.AwsajSlide.longs(2).length === 2 && !/ribbon|strip/i.test(Q) ? '' : 'ribbon');
      const cw = (near.match(/\b(red|blue|green|yellow|orange|purple|pink)\b/g) || []), P2 = near.match(/(?:the )?([a-z]+(?: noor| tree| ribbon| pencil| worm| rod| tower)?) (?:is|was) (?:taller|longer|shorter) than (?:the )?([a-z]+(?: noor| tree| ribbon| pencil| worm| rod| tower)?)/), sho = /short/.test(Q.replace(/longer ?shorter|taller ?shorter/g, '').replace(/show the tall.*/, '')), wn = same ? -1 : sho ? lo : hi;
      // the winner's place on the slide ("the pink worm (top)"): the row that wins must be that one
      const pos = I.exact || /\((at the |on the )?(top|bottom|left|right)|on top|\bthe (top|bottom)/.test(Q) ? (Q + ' ' + near).match(/\bon top\b|\btop\b(?! line or)|\bbottom\b|\bon the (left|right)\b/) : null; let N = n.slice(); let V = high ? ['Left', 'Right'] : ['Top', 'Bottom'], L = nm || V;
      if (pos && !same && !/2 (towers|ribbons)/.test(Q)) { const r = /bottom|right/.test(pos[0]) ? 1 : 0; if (r !== wn) N.reverse(); }
      const H1 = N[0] >= N[1] ? 0 : 1, L1 = 1 - H1, win = same ? -1 : sho ? L1 : H1; if (nm && I.exact && !same && !P2 && /^[ab]\b/.test(A) && A[0] !== nm[win].toLowerCase()) return null;
      const lc = Q.match(/^(?:the )?.*?\bthe (\w+) is than the (\w+)/); let col = null;
      if (lc) L = [cap(lc[1]), cap(lc[2])]; else if (!nm && P2 && !same) { const ls = /is shorter than/.test(near), u = [0, 0]; u[ls ? L1 : H1] = P2[1]; u[ls ? H1 : L1] = P2[2]; L = u.map(z => cap(z.replace(/^ms noor$/, 'Ms Noor').replace(/noor$/, 'Noor'))); if (L.some(z => z.length < 2 || /^(It|One|This|That)$/.test(z))) L = V; if (/ms noor|omar/i.test(L.join())) L = L.map(z => z.replace(/^Noor/, 'Ms Noor')); }
      // the answer says a color: the two are called by the slide's colors all the way, not "the top one" first
      if (L === V && cw.length && !same) try { const M = window.AwsajSlide.match(N, []); if (M && M[0].n && M[1].n && M[0].n !== M[1].n && M[win].n === cw[0] && M.every(m => COLS[m.n])) V = L = M.map(m => cap(m.n)); } catch (e) { /* top and bottom */ }
      const cl = L.map(z => (z.toLowerCase().match(/red|blue|green|yellow|orange|purple|pink/) || [])[0]); if (cl[0] && cl[1]) col = cl.map(c => COLS[c]); else if (cw.length && !same) { col = [0, 0]; col[win] = COLS[cw[0]]; col[1 - win] = COLS[cw.find(c => c !== cw[0]) || (cw[0] === 'blue' ? 'red' : 'blue')]; } else if (same && cw.length > 1) col = [COLS[cw[0]], COLS[cw[1]]];
      const up = high ? 'taller' : 'longer', w3 = it && !L.some(z => z.toLowerCase().includes(it)) ? ' ' + it : '', X = i => (nm || lc ? (nm && nm[i].length > 1 ? nm[i] : lc ? 'the ' + L[i].toLowerCase() : `${it ? it + ' ' : ''}${L[i]}`) : /^ms |^omar/i.test(L[i]) ? L[i] : `the ${L[i].toLowerCase()}${L === V ? (it ? ' ' + it : ' one') : ''}`); void w3;
      const kd = i => high ? (it === 'flower' ? 'flower' : /tree/.test(L[i].toLowerCase()) || it === 'tree' && L[i].length < 7 ? 'tree' : nm && nm[i].length > 1 || /^(ms |omar|sara|mo$)/i.test(L[i]) ? 'person' : it === 'tower' || !it && L === V ? 'cubes' : 'bar') : /pen$|pencil|crayon/i.test(L[i]) ? L[i].toLowerCase().match(/pencil|crayon|pen/)[0] : it === 'rod' || it === 'train' ? it : it || 'ribbon', K = [kd(0), kd(1)];
      const draw = /\bdraw (a|an) |show a tower/.test(Q) && !/ and a /.test(Q), off = /not start at|line them up|not fair: |start further/.test(Q + near) && !high ? (() => { const f = [0, 0]; f[L1] = N[H1] - N[L1] + 1; return f; })() : null, claim = I.claim ? SM.lower(I.claim.say) : null, B0 = { m: high ? 'high' : 'bars', n: N, k: K, nm: L.map(z => /ribbon|pencil|worm|rod|tower/i.test(z) && z.includes(' ') ? cap(z.split(' ')[0]) : z), col, off: off || [0, 0], max: Math.max(...N) + (off ? 2 : 0) };
      const LN = high ? 'floor' : 'start line', sb = i => sp(i)(cap(X(i)));
      if (draw) { const wantL = /longer|taller/.test(Q); if (!wantL && !/shorter/.test(Q)) return null; const big = Math.max(...N) + (N[0] === N[1] ? 2 : 0), sm = Math.min(...N), w = it || 'one'; B0.n = wantL ? [sm, big] : [big, Math.max(1, Math.min(sm, big - 1))]; const UP = wantL ? up : 'shorter'; B0.nm = ['This one', 'New one']; B0.max = big + 1; B0.col = null; B0.off = [0, 0];
        push(`Look where this ${y(w)} ${high ? 'stops at the top' : 'ends'}.`, Object.assign({}, B0, { hide: [0, 1], ends: 1 }), q => { q.grow(els('[data-bar="0"]'), { from: high ? 'bottom' : 'left' }); q.draw(els('[data-end="0"]')); }); push(`Start your ${w} on the same ${LN}. ${wantL ? 'Go' : 'Stop'} ${wantL ? (high ? 'higher' : 'further') + ' than' : 'before'} the dashed line.`, { hide: null }, q => q.grow(els('[data-bar="1"]'), { from: high ? 'bottom' : 'left' }));
        end(`Your ${w} is ${a(UP)}. Any ${w} that ${wantL ? 'goes ' + (high ? 'higher' : 'further') : 'stops before the line'} is right.`, wantL ? `It goes past the end of the first one.` : 'It stops first.', `My ${w} is <b>${UP}</b>.`, `The new ${w} is ${UP}`, { ring: 1 }, q => q.draw(els('[data-ring]'))); return fin('draw ' + UP, ['New ' + w, UP]); }
      push(off ? `Look at the starts. They do not start at the same line.` : `Both ${high ? 'stand on the same floor' : 'start at the same line'}. Now we can compare.`, B0, q => { q.grow(els('[data-bar="0"]'), { from: high ? 'bottom' : 'left', ms: 700 }); q.grow(els('[data-bar="1"]'), { from: high ? 'bottom' : 'left', ms: 700, with: true }); if (!high) q.light(els('[data-start]')); });
      if (off) push('Slide them to the start line.', { off: [0, 0] }, q => off.forEach((f, r) => { if (f) { const e = els(`[data-bar="${r}"]`)[0]; q.move(e, { dx: f * +e.dataset.u, ms: 900 }); } }));
      push(same ? `Look at the ${high ? 'tops' : 'other ends'}. They stop at the same place.` : `Look at the ${high ? 'tops' : 'other ends'}. ${sb(H1)} goes ${high ? 'higher' : 'further'}.`, { ends: 1 }, q => q.draw(els('[data-end]'), { gap: 300 }));
      if (same || /same (length|height|size)/.test(Q)) { if (!same || !/same|both|match/.test(near + Q)) return null; end(`They are ${a('the same ' + (high ? 'height' : 'length'))}.`, high ? 'Same floor, same top.' : 'Same start, same end.', `Both are the <b>same</b> ${high ? 'height' : 'length'}.`, `The same ${high ? 'height' : 'length'}`, { ring: [0, 1] }, q => q.draw(els('[data-ring]'))); return fin('same ' + (high ? 'height' : 'length'), ['Compare', 'the same']); }
      if (claim) { const c = claim.match(/(\w+) is (longer|taller|shorter)/), i = c && L.findIndex(z => z.toLowerCase() === c[1]); if (!c || i < 0 || yn == null) return null; const ok = (c[2] === 'shorter') === (i === L1); if (ok !== yn) return null; end(`${cap(X(H1))} is ${up}. The answer is ${a(ok ? 'Yes' : 'No')}.`, 'Line up the starts first. Then compare the ends.', `<b>${cap(X(H1))}</b> is ${up}.`, `${ok ? 'Yes' : 'No'}: ${X(H1)} is ${up}`, { ring: H1 }, q => q.draw(els('[data-ring]'))); return fin('claim', ['The answer', ok ? 'Yes' : 'No']); }
      if (/circle the word|is than/.test(Q)) { const v = H1 === 0 ? up : 'shorter'; if (!near.includes(v)) return null; end(`${cap(X(0))} is ${a(v)} than ${X(1)}.`, H1 === 0 ? `It goes ${high ? 'higher' : 'further'}.` : 'It stops first.', `<b>${cap(X(0))}</b> is ${v} than ${X(1)}.`, `${cap(X(0))} is ${v}`, { ring: 0 }, q => q.draw(els('[data-ring]'))); return fin('the word', [cap(X(0)), v]); }
      const two = /compare|show the tall|point to the (?:long|tall).*short|who is taller\?.*shorter/.test(Q) && !/(find|circle) the/.test(Q); if (!sho && !/long|tall|high|compare/.test(Q)) return null;
      // the answer's own name for the winner ("the tree"): said, and written on it, in the last step
      let wnm = ''; if (I.exact && L === V && !cw.length && !two) { const z = A.match(/^the ([a-z]+(?: [a-z]+)?)(?=$|[ .(])/); wnm = z ? z[1].replace(/ (is|to|on).*/, '') : ''; if (!wnm) return null; if (!it || !wnm.includes(it)) { it = ''; B0.k = B0.k.map((_, i) => i === win && /tree|flower/.test(wnm) ? wnm.match(/tree|flower/)[0] : 'bar'); st.length = 0; push(`Both ${high ? 'stand on the same floor' : 'start at the same line'}. Now we can compare.`, B0, q => { q.grow(els('[data-bar="0"]'), { from: high ? 'bottom' : 'left', ms: 700 }); q.grow(els('[data-bar="1"]'), { from: high ? 'bottom' : 'left', ms: 700, with: true }); }); push(`Look at the ${high ? 'tops' : 'other ends'}. ${sb(H1)} goes ${high ? 'higher' : 'further'}.`, { ends: 1 }, q => q.draw(els('[data-end]'), { gap: 300 })); } }
 if (nm && nm[0].length === 1 && I.answer && !new RegExp('\\b' + nm[win].toLowerCase() + '\\b').test(near)) return null; if (nm && nm[0].length > 1 && I.answer && !near.includes(nm[win].toLowerCase())) return null;
      const cn = wnm ? 'the ' + wnm : L === V && cw.length ? `the ${cw[0]} ${it || 'one'}` : X(win), v = sho ? 'shorter' : up, vs = /\btall\b|\blong\b|\bshort\b/.exec(Q.replace(/show the tall.*/, ''));
      end(two ? `${cap(X(H1))} is ${a(up)}. ${cap(X(L1))} is ${a('shorter')}.` : `The ${vs ? vs[0] : v} one is ${a(cn)}.`, `${cap(two ? X(H1) : cn)} ${sho && !two ? 'stops first' : 'goes ' + (high ? 'higher' : 'further')}.`, `<b>${cap(cn)}</b> is ${v}.`, two ? `${cap(X(H1))}: ${up}` : `${cap(cn)}: ${v}`, Object.assign({ ring: win }, wnm ? { nm: B0.nm.map((z, i) => i === win ? cap(wnm) : z) } : {}), q => q.draw(els('[data-ring]'))); return fin(v, [cap(v), cn]);
    }
  }

  const def = {
    key: 'matchline', fluid: 'both', title: 'Match and compare', icon: '🔗', place: 'tab', kit: 'Counting', ctrlAt: 'under', headH: 0, winId: 'p-matchline',
    winW: (ctx, AW) => Math.min(AW * 0.6, 980),
    init(cfg) {
      const mode = ['towers', 'lengths'].includes(String(cfg.mode)) ? String(cfg.mode) : 'objects';
      const bq = typeof cfg.b === 'string' && cfg.b.trim() === '?', a = clamp(int(cfg.a, 5), 0, MAX), b = bq ? 0 : clamp(int(cfg.b, 3), 0, MAX);
      const ka = kindOf(cfg.kind_a || cfg.kind), kb = kindOf(cfg.kind_b || cfg.kind_a || cfg.kind), tricky = String(cfg.spread || '') === 'tricky';
      let id = 0; const A = Array.from({ length: a }, () => id++), B = Array.from({ length: b }, () => id++);
      const bans = bq ? clamp(int(cfg.answer, a), 0, MAX) : null;
      const odd = [cfg.kind_a || cfg.kind, cfg.kind_b || cfg.kind_a || cfg.kind].some(k => k && !drawable(kindOf(k)) || k && kindOf(k) === 'counter' && !/counter/.test(k));
      return { mode, A, B, nid: id, ka, kb, odd, bq, bans, tricky, links: [], match: false, offA: 0, offB: tricky && mode !== 'objects' ? (mode === 'towers' ? 3 : 2) : 0, rev: {} };
    },
    fix(ctx) { const s = ctx.s; s.links = (s.links || []).filter(([x, y]) => s.A.includes(x) && s.B.includes(y)); },
    words: s => WORDS[s.mode],
    verdict(s) {
      const a = s.A.length, b = s.B.length, w = this.words(s), d = Math.abs(a - b);
      if (a === b) return { val: 'The same', txt: s.mode === 'objects' ? 'The same: every one has a partner.' : `The same ${s.mode === 'towers' ? 'height' : 'length'}.` };
      const big = a > b ? w[0].toLowerCase() : w[1].toLowerCase(), k = a > b ? s.ka : s.kb;
      if (s.mode === 'objects') return { val: `${a > b ? 'Top' : 'Bottom'}: ${d} more`, txt: `${plural(d, k).replace(/^(\d+)/, '$1 more')} in the ${big}. The ${a > b ? w[1].toLowerCase() : w[0].toLowerCase()} has fewer.` };
      return { val: `${a > b ? w[0] : w[1]}`, txt: `The ${big} is ${w[3]}, by ${s.mode === 'towers' ? W2.plural(d, 'cube') : d}.` };
    },
    // each row's count is a "?" box on the picture: only the verdict is a reading
    read(ctx) { const s = ctx.s; return [{ k: 'm', label: this.words(s)[2], val: this.verdict(s).val, big: true }]; },
    // what the model shows (tools_touch_test): the counts and the verdict on show, the numbers in the words
    shows(ctx) {
      const s = ctx.s, out = [];
      if (ctx.shown('a')) out.push(String(s.A.length)); if (ctx.shown('b')) out.push(String(s.B.length));
      if (ctx.shown('m')) out.push(this.verdict(s).val);
      out.push(...(String(this.note(ctx)).match(/\d+/g) || []));
      return out;
    },
    // a bottom row that is the problem's answer starts empty ("?"): students build it
    hideAnswer(cfg, A) { if (cfg.b != null && !(typeof cfg.b === 'string' && cfg.b.trim() === '?') && A.hit(int(cfg.b, -1))) { cfg.answer = int(cfg.b, 0); cfg.b = '?'; } return cfg; },
    setN(s, r, v) { while (s[r].length > v) this.take(s, r, s[r][s[r].length - 1]); while (s[r].length < v) s[r].push(s.nid++); },
    take(s, r, id) { s[r] = s[r].filter(x => x !== id); s.links = s.links.filter(l => l[r === 'A' ? 0 : 1] !== id); delete s.col[(r === 'A' ? 'a' : 'b') + id]; },
    link(s, x, y) { s.links = s.links.filter(l => l[0] !== x && l[1] !== y); s.links.push([x, y]); },
    matchAll(s) { if (s.mode !== 'objects') { s.match = true; s.offA = s.offB = 0; return; } s.links = []; s.A.forEach((x, i) => { if (i < s.B.length) s.links.push([x, s.B[i]]); }); },
    // objects: match picture id of row r to the nearest free one in the other row (false: none is free)
    matchOne(s, r, id) {
      const other = r === 'A' ? 'B' : 'A', free = s[other].filter(x => !s.links.some(l => l[other === 'A' ? 0 : 1] === x)); if (!free.length) return false;
      const P = this.pos(s), x = P[r][s[r].indexOf(id)][0];
      const best = free.reduce((m, o) => { const d = Math.abs(P[other][s[other].indexOf(o)][0] - x); return !m || d < m.d ? { o, d } : m; }, null);
      if (r === 'A') this.link(s, id, best.o); else this.link(s, best.o, id);
    },
    allMatched(s) { return s.mode === 'objects' ? s.links.length >= Math.min(s.A.length, s.B.length) && (s.A.length || s.B.length) : s.match; },
    note(ctx) {
      const s = ctx.s; if (s.dm && ctx.mode === 'show') return '';
      if (s.bq && !s.B.length) return 'Make the bottom row: tap it to add one.';
      if (this.allMatched(s) || s.all) return esc(this.verdict(s).txt).replace(/(\d+)/, n => ctx.shown('m') ? n : '?');
      return s.mode === 'objects' ? 'Drag a line from each one to a partner.' : s.mode === 'towers' ? 'Line up the bottoms, then match the cubes.' : 'Line up the ends, then match them.';
    },
    controls(ctx) {
      const s = ctx.s, w = this.words(s), T = s.mode === 'towers', O = s.mode === 'objects';
      const row = (r, k) => ({ t: 'step', k, label: T ? (r === 'A' ? 'Left' : 'Right') : (r === 'A' ? 'Top' : 'Bottom'), val: s[r].length, min: 0, max: MAX, opt: true,
        inc: () => { s[r].push(s.nid++); }, dec: () => this.take(s, r, s[r][s[r].length - 1]) });
      void w;
      return [row('A', 'a'), row('B', 'b'),
        { t: 'btn', k: 'all', label: O ? 'Match them all' : T ? 'Match the cubes' : 'Match them', html: 'Match all', ic: 'join', pri: !this.allMatched(s), dis: !s.A.length || !s.B.length, why: 'A row is empty', run: () => this.matchAll(s) },
        { t: 'seg', k: 'mode', label: 'Model', val: s.mode, opt: true, opts: [['objects', 'Objects'], ['towers', 'Towers'], ['lengths', 'Lengths']], pick: v => { s.mode = v; s.links = []; s.match = false; s.offA = 0; s.offB = s.tricky && v !== 'objects' ? (v === 'towers' ? 3 : 2) : 0; ctx.sel = null; } },
        O ? { t: 'btn', k: 'spread', label: s.tricky ? 'Line them up' : 'Spread them out', ic: 'split', opt: true, run: () => { s.tricky = !s.tricky; } }
          : { t: 'btn', k: 'line', label: T ? 'Line up the bottoms' : 'Line up the ends', ic: 'split', opt: true, dis: !s.offA && !s.offB, why: 'They are already lined up', run: () => { s.offA = s.offB = 0; } },
        { t: 'btn', k: 'clear', label: 'Take the lines off', ic: 'trash', opt: true, dis: O ? !s.links.length : !s.match, why: 'There are no lines', run: () => { s.links = []; s.match = false; } }];
    },
    demo(ctx, P) { const s0 = JSON.parse(ctx.start || 'null'); return s0 && SM ? SM.demo(ctx, planOf(s0, SM.info(P))) : null; },
    // Show steps: match one pair at a time (towers, lengths: line them up, then match), then which has more
    // Show steps (Tim, 4 Dec): one pair a step (a group of pairs when there are many), both lit, with the pairs so far;
    // then what is left over, lit, and which has more
    steps(ctx) {
      const s = ctx.s, out = [], v = this.verdict(s).txt, build = s.bq && !s.B.length && s.bans;
      const A = s.A.slice(), B = build ? Array.from({ length: s.bans }, (_, i) => s.nid + i) : s.B.slice();
      const it = k => [`[data-it="${k}"] .w2-hit`, `rect[data-it="${k}"]`], n = Math.min(A.length, B.length);
      const kA = s.mode === 'towers' ? 'cube' : s.ka, kB = s.mode === 'towers' ? 'cube' : s.kb;
      if (build) out.push({ say: `Make the bottom row: ${plural(s.bans, s.kb)}.`, run: S => { this.setN(S, 'B', S.bans); }, hi: B.map(id => it('b' + id)).flat() });
      if (s.mode === 'objects') {
        const g = Math.max(1, Math.ceil(n / 8));
        for (let i = 0; i < n; i += g) { const j = Math.min(n, i + g), ps = Array.from({ length: j - i }, (_, k) => i + k);
          out.push({ say: (j - i === 1 ? `1 ${kA} on top matches 1 ${kB} below.` : `${j - i} on top match ${j - i} below.`) + ` ${W2.plural(j, 'pair')} so far.`,
            run: S => { ps.forEach(k => { if (S.A[k] != null && S.B[k] != null) this.link(S, S.A[k], S.B[k]); }); }, hi: ps.map(k => it('a' + A[k]).concat(it('b' + B[k]))).flat() }); }
      } else {
        if (s.offA || s.offB) out.push({ say: s.mode === 'towers' ? 'Line up the bottoms.' : 'Line up the ends.', run: S => { S.offA = S.offB = 0; }, hi: ['[data-row] .w2-hit', '.ml-row'] });
        out.push({ say: `${s.mode === 'towers' ? 'Match the cubes across' : 'Match them across'}: ${W2.plural(n, 'pair')}.`, run: S => this.matchAll(S), hi: A.slice(0, n).map(id => it('a' + id)).concat(B.slice(0, n).map(id => it('b' + id))).flat() });
      }
      const left = A.length > n ? A.slice(n).map(id => 'a' + id) : B.slice(n).map(id => 'b' + id);
      out.push({ say: build ? 'The same: every one has a partner.' : (left.length ? `${left.length} left over. ` : '') + v, run: S => { this.matchAll(S); S.rev.a = S.rev.b = S.rev.m = true; }, hi: left.length ? left.map(it).flat() : ['[data-q] rect.w2-hit'] });
      return out.length > 10 ? out.slice(0, 9).concat(out.slice(-1)) : out;
    },
    answer(ctx, on) {
      const s = ctx.s;
      if (on) { s.ansL = JSON.stringify({ B: s.B, nid: s.nid, links: s.links, match: s.match, offA: s.offA, offB: s.offB }); if (s.bq && !s.B.length && s.bans) this.setN(s, 'B', s.bans); this.matchAll(s); }
      else if (s.ansL) { Object.assign(s, JSON.parse(s.ansL)); delete s.ansL; }
    },
    summary(ctx) { const s = ctx.s; return { mode: s.mode, a: s.A.length, b: s.B.length, kinds: [s.ka, s.kb], links: s.links.length, match: s.match, tricky: s.tricky, offA: s.offA, offB: s.offB, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // ------------------------------------------------------------- where everything is
    pos(s) {
      const a = s.A.length, b = s.B.length, G = geo(s);
      if (s.mode === 'towers') { const m = Math.max(a, b, 1), q = Math.min(46, 400 / (m + Math.max(s.offA, s.offB))); return { q, A: s.A.map((_, i) => [380, TB - (s.offA + i + 0.5) * q]), B: s.B.map((_, i) => [740, TB - (s.offB + i + 0.5) * q]) }; }
      const { z, even, YA, YB, W } = G;
      if (s.mode === 'lengths') return { z, A: s.A.map((_, i) => [X0 + (s.offA + i + 0.5) * z, YA]), B: s.B.map((_, i) => [X0 + (s.offB + i + 0.5) * z, YB]) };
      if (!s.tricky || a === b && a < 2) return { z, A: s.A.map((_, i) => [X0 + (i + 0.5) * even, YA]), B: s.B.map((_, i) => [X0 + (i + 0.5) * even, YB]) };
      const few = a <= b ? 'A' : 'B', nf = Math.min(a, b), tight = z + 6, wide = nf > 1 ? Math.max(tight, Math.min(W - X0 - 30 - z, (Math.max(a, b) * tight) * 1.35) / (nf - 1)) : 0;
      const row = (r, n) => Array.from({ length: n }, (_, i) => [X0 + z / 2 + i * (r === few ? wide : tight), r === 'A' ? YA : YB]);
      return { z, A: row('A', a), B: row('B', b) };
    },
    // a row's count: a "?" box until shown (tap it)
    qbox(ctx, k, x, y, n) {
      const on = ctx.shown(k);
      return `<g data-q="${k}" aria-label="${on ? n : 'How many? Tap to show'}"><rect class="w2-hit" x="${x - 58}" y="${y - 50}" width="116" height="100" rx="14"/><rect class="${on ? 'abox' : 'qbox'}" x="${x - 50}" y="${y - 42}" width="100" height="84" rx="14"/>` +
        `<text class="${on ? 'atxt' : 'qtxt'}" x="${x}" y="${y + 2}" font-size="54" text-anchor="middle" dominant-baseline="middle">${on ? n : '?'}</text></g>`;
    },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx, G = geo(s), P = this.pos(s), sel = ctx.sel || {}, done = this.allMatched(s), W = G.W, H = G.H;
      const lefts = new Set(); if (done || s.all) { if (s.mode === 'objects') { const la = new Set(s.links.map(l => l[0])), lb = new Set(s.links.map(l => l[1])); s.A.forEach(x => { if (!la.has(x)) lefts.add('a' + x); }); s.B.forEach(x => { if (!lb.has(x)) lefts.add('b' + x); }); }
        else { const n = Math.min(s.A.length, s.B.length); s.A.slice(n).forEach(x => lefts.add('a' + x)); s.B.slice(n).forEach(x => lefts.add('b' + x)); } }
      let g = `<rect class="ml-mat" data-mat="1" x="6" y="6" width="${W - 12}" height="${H - 12}" rx="20"/>`;
      if (s.mode === 'towers') {
        const q = P.q;
        [['A', 380, s.offA], ['B', 740, s.offB]].forEach(([r, cx, off]) => {
          const top = TB - (off + s[r].length) * q - 20;
          g += `<g data-row="${r}"${sel.row === r ? ' class="sel"' : ''}><rect class="w2-hit" x="${cx - 90}" y="${Math.min(top, TB - 60)}" width="180" height="${TB + 30 - Math.min(top, TB - 60)}" rx="16"/>`;
          if (off) g += `<rect class="ml-step" x="${cx - 70}" y="${TB - off * q}" width="140" height="${off * q}" rx="6"/>`;
          s[r].forEach((id, i) => { const [x, y] = P[r][i], k = (r === 'A' ? 'a' : 'b') + id; g += `<rect class="ml-cube${lefts.has(k) ? ' left' : ''}" data-it="${k}" x="${x - 44}" y="${y - q / 2}" width="88" height="${q}" style="fill:${s.col[k] || CUBE[r === 'A' ? 0 : 1]}"/>`; });
          g += `<text class="w2-lab" x="${cx - 60}" y="${TB + 56}" font-size="28" text-anchor="middle" pointer-events="none">${r === 'A' ? 'Left' : 'Right'}</text></g>`;
          g += this.qbox(ctx, r === 'A' ? 'a' : 'b', cx + 50, TB + 56, s[r].length);
        });
        g += `<line class="ml-base" x1="200" x2="920" y1="${TB}" y2="${TB}"/>`;
        if (s.match) for (let i = 0; i < Math.min(s.A.length, s.B.length); i++) { const a = P.A[i], b = P.B[i]; g += `<line class="ml-link dash" x1="${a[0] + 44}" y1="${a[1]}" x2="${b[0] - 44}" y2="${b[1]}"/>`; }
      } else {
        const z = P.z;
        ['A', 'B'].forEach(r => { const y = r === 'A' ? G.YA : G.YB, k0 = r === 'A' ? s.ka : s.kb;
          g += `<g data-row="${r}"${sel.row === r ? ' class="sel"' : ''}><rect class="ml-row" x="${X0 - 14}" y="${y - z / 2 - 16}" width="${W - X0 - 6}" height="${z + 32}" rx="18"/></g>`;
          g += this.qbox(ctx, r === 'A' ? 'a' : 'b', 70, y, s[r].length);
          if (s.bq && r === 'B' && !s.B.length) g += `<text class="w2-lab" x="${(X0 + W) / 2}" y="${y + 2}" font-size="30" text-anchor="middle" dominant-baseline="middle" pointer-events="none">Tap here to add one</text>`;
          s[r].forEach((id, i) => { const [x, yy] = P[r][i], k = (r === 'A' ? 'a' : 'b') + id;
            g += `<g class="ml-it${lefts.has(k) ? ' left' : ''}${sel.it === k ? ' sel' : ''}" data-it="${k}"><rect class="w2-hit" x="${x - z / 2 - 3}" y="${yy - z / 2 - 3}" width="${z + 6}" height="${z + 6}" rx="12"/>` +
              (s.mode === 'lengths' ? `<rect x="${x - z / 2}" y="${yy - Math.min(z, 80) / 2}" width="${z}" height="${Math.min(z, 80)}" fill="${s.col[k] || (lefts.has(k) ? '#9cc2f5' : r === 'A' ? '#f5a04e' : '#5cc48a')}" stroke="#22303c" stroke-width="4"/></g>` : lefts.has(k) ? `<circle class="ml-glow" cx="${x}" cy="${yy}" r="${z / 2 + 4}"/>` : '') + (s.mode === 'lengths' ? '' : pic(k0, s.col[k] || picCol(k0), x - z / 2 + 2, yy - z / 2 + 2, z - 4) + '</g>'); });
        });
        if (s.mode === 'objects') s.links.forEach(([x, y]) => { const i = s.A.indexOf(x), j = s.B.indexOf(y); if (i < 0 || j < 0) return; const a = P.A[i], b = P.B[j];
          g += `<line class="ml-link" x1="${a[0]}" y1="${a[1] + z / 2 + 6}" x2="${b[0]}" y2="${b[1] - z / 2 - 6}"/>`; });
        else if (s.match) for (let i = 0; i < Math.min(s.A.length, s.B.length); i++) { const a = P.A[i], b = P.B[i]; g += `<line class="ml-link dash" x1="${a[0]}" y1="${a[1] + z / 2 + 6}" x2="${b[0]}" y2="${b[1] - z / 2 - 6}"/>`; }
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${s.A.length} and ${s.B.length} to match">${g}</svg>`;
      size(ctx, W, H);
    },
    // ------------------------------------------------------------- parts, taps
    parts: '[data-it], [data-row], [data-q]',
    rowOf: k => k[0] === 'a' ? 'A' : 'B',
    partLabel(ctx, el) { const s = ctx.s; if (el.dataset.q) return 'How many in the ' + this.words(s)[el.dataset.q === 'a' ? 0 : 1].toLowerCase(); if (el.dataset.row) return this.words(s)[el.dataset.row === 'A' ? 0 : 1]; const k = el.dataset.it, r = this.rowOf(k); return s.mode === 'towers' ? 'A cube' : 'A ' + (r === 'A' ? s.ka : s.kb); },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-it]'); return c ? c.dataset.it : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const s = ctx.s, r = id[0] === 'a' ? 'A' : 'B'; if (!/^[ab]\d+$/.test(id) || !s[r].includes(+id.slice(1))) return; if (c) s.col[id] = c; else delete s.col[id]; },
    // a tap acts at once (no pop-up): a count "?" shows (or hides); objects: a picture is matched (or its line taken off);
    // the empty "?" row gets one; towers and lengths: a tower or row lines them up; the space around: match them all
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, c = q => el.closest && el.closest(q), qb = c('[data-q]'), it = c('[data-it]'), rw = c('[data-row]');
      ctx.sel = null;
      if (qb) { const k = qb.dataset.q, on = ctx.shown(k); return ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); }
      if (rw && s.bq && rw.dataset.row === 'B' && !s.B.length) return ctx.act(() => { s.B.push(s.nid++); });
      if (s.mode !== 'objects' && (it || rw)) {
        if (!s.offA && !s.offB) return s.match ? ctx.toast(this.verdict(s).txt.replace(/\d+/, '?')) : ctx.act(() => this.matchAll(s));
        return ctx.act(() => { s.offA = s.offB = 0; });
      }
      if (it) {
        const k = it.dataset.it, r = this.rowOf(k), id = +k.slice(1);
        if (s.links.some(l => l[r === 'A' ? 0 : 1] === id)) return ctx.act(() => { s.links = s.links.filter(l => l[r === 'A' ? 0 : 1] !== id); });
        ctx.sel = { it: k };
        return ctx.act(() => { if (this.matchOne(s, r, id) === false) { ctx.toast('Every one in the other row has a partner'); return false; } });
      }
      if (rw || c('[data-mat]')) { if (!s.A.length || !s.B.length) return ctx.toast('A row is empty'); return ctx.act(() => this.matchAll(s)); }
    },
    itemAt(s, p, r) { const P = this.pos(s), z = s.mode === 'towers' ? P.q : P.z; let best = null; s[r].forEach((id, i) => { const [x, y] = P[r][i], d = Math.hypot(x - p[0], y - p[1]); if (d < Math.max(z, 60) && (!best || d < best.d)) best = { id, d }; }); return best && best.id; },
    mount(ctx) {
      const { v } = ctx;
      const pre = (a, b) => { const svg = ctx.svg(); if (!svg) return; let l = svg.querySelector('.ml-pre'); if (!l) { l = document.createElementNS(NS, 'line'); l.setAttribute('class', 'ml-pre'); svg.appendChild(l); } l.setAttribute('x1', a[0]); l.setAttribute('y1', a[1]); l.setAttribute('x2', b[0]); l.setAttribute('y2', b[1]); };
      W1.gestures(ctx, {
        grab: el => { const it = el.closest && el.closest('[data-it]'); if (it) return { k: it.dataset.it, r: this.rowOf(it.dataset.it) }; const rw = el.closest && el.closest('[data-row]'); return rw && ctx.s.mode !== 'objects' ? { r: rw.dataset.row } : null; },
        over: (ref, p) => { const s = ctx.s;
          if (s.mode === 'objects') { if (!ref.k) return null; const P = this.pos(s), i = s[ref.r].indexOf(+ref.k.slice(1)); pre(P[ref.r][i], p); const o = this.itemAt(s, p, ref.r === 'A' ? 'B' : 'A');
            v.box.querySelectorAll('.ml-it.tgt').forEach(e => e.classList.remove('tgt')); if (o != null) { const e = v.box.querySelector(`[data-it="${ref.r === 'A' ? 'b' : 'a'}${o}"]`); if (e) e.classList.add('tgt'); }
            return o != null ? { text: 'Let go to match them', go: true } : { text: 'Drag to one in the other row' }; }
          if (!ref.p0) ref.p0 = p; return { text: s.mode === 'towers' ? 'Slide the tower' : 'Slide the row', go: true }; },
        drop: (ref, p) => { const s = ctx.s;
          if (s.mode === 'objects') { const o = this.itemAt(s, p, ref.r === 'A' ? 'B' : 'A'); if (o == null || !ref.k) return ctx.draw(); const id = +ref.k.slice(1); return ctx.act(() => { if (ref.r === 'A') this.link(s, id, o); else this.link(s, o, id); }); }
          const P = this.pos(s), u = s.mode === 'towers' ? P.q : P.z, p0 = ref.p0 || p, d = Math.round((s.mode === 'towers' ? p0[1] - p[1] : p[0] - p0[0]) / u), key = ref.r === 'A' ? 'offA' : 'offB';
          ctx.act(() => { const nv = clamp(s[key] + d, 0, 6); if (nv === s[key]) return false; s[key] = nv; }); },
        noRing: () => true,
      });
    },
    itC(ctx, r, i) { const s = ctx.s, P = this.pos(s), G = geo(s); if (!s[r].length) return P2S(ctx, G.W / 2, r === 'A' ? G.YA || 100 : G.YB || 300); return P2S(ctx, ...P[r][clamp(i || 0, 0, s[r].length - 1)]); },
    help: [
      { demo: 'drag', say: 'Drag a line from one picture to a partner in the other row.', show: ctx => ctx.s.mode === 'objects' ? { pts: [def.itC(ctx, 'A', 0), def.itC(ctx, 'B', 0)] } : { pts: [def.itC(ctx, 'B', 0), def.itC(ctx, 'A', 0)] } },
      { demo: 'tap', say: 'Tap a picture to match it. Tap it again to take the line off.', show: ctx => ({ tap: true, pts: [def.itC(ctx, 'A', 1)] }) },
      { demo: 'tap', say: 'Tap a ? beside a row to see how many.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-q="a"]') || def.itC(ctx, 'A', 0)] }) },
      { demo: 'tap', say: 'Match all draws every line. Look at the ones left over.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="all"]') || def.itC(ctx, 'B', 0)] }) },
      { demo: 'tap', say: 'The gear has Top and Bottom − and +, Towers and Lengths, and Spread them out.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['"Give each cup a saucer. Draw a line." Every line joins one to one; a second line from the same one replaces the first.',
      'Spread them out (in the gear): the longer row is not always more. Match them to find out.',
      'Ask "Are any left over? How many more? Which has fewer?" before tapping the ? under the picture.',
      'Towers and lengths: line up the bottoms (or the ends) first, then compare.'],
    coach: [
      { at: ctx => { const p = def.itC(ctx, 'A', 0); return p && { left: p[0] - 40, top: p[1] - 40, right: p[0] + 40, bottom: p[1] + 40, width: 80, height: 80 }; }, say: 'Drag a line to a partner in the other row.', side: 'right' },
      { at: ctx => { const e = (ctx.win || ctx.root).querySelector('[data-cc="all"]'); return e ? e.getBoundingClientRect() : null; }, say: 'Match all draws every line.', side: 'above' },
      HELPBTN],
  };
  if (window.AwsajWork) window.AwsajWork.tool(def);   // the set-up field `work` (tk/cube.js)
/*TRY*/
  /* ---------------- Try it, one step at a time (AwsajDataTap, tk/tally.js): tap the one that goes further, make the pairs by tapping, tap the row with more */
  const AT = window.AwsajDataTap;
  const TRY = c => {
    const { D, P, say, i, n, k: kind } = c, S = AT.sents(c.html.replace(/<span class="dm-whyl[\s\S]*$/, '')), T = S.map(AT.plain), W = [...AT.el(c.html).querySelectorAll('.dm-a')].map(x => x.textContent.trim()), last = i === n - 1, low = x => String(x).toLowerCase().trim(), V = AT.prob().replace(/\s+/g, ' ');
    if (c.s.work) { const w = c.s.work;
      if (w.do === 'join' && i && w.right.length > 1) { const s0 = S.filter(z => !/^(That is|Draw a line|They match|How )/.test(AT.plain(z)))[0] || S[0]; return { ask: `${s0} Tap the one that goes with it.`, cand: w.right.map((_, j) => ({ id: j, q: `[data-wk="r${j}"]` })), ans: [w.to[i - 1]], hint: 'Say what you see. Then read each card.', alt: null }; }
      if (w.do === 'find' && i === 1) return { ask: 'Which one is it? Tap it.', cand: w.of.map((_, j) => ({ id: j, q: `[data-wk="o${j}"]` })), ans: [w.i], hint: 'Look at the yellow card again.' };
      const q = AT.words(c.html, (x, a) => { if (!a) return null; const L = w.right && w.right.some(z => typeof z === 'string' && low(z) === low(x)) ? w.right : w.left && w.left.some(z => typeof z === 'string' && low(z) === low(x)) ? w.left : w.rows ? Object.keys(w.rows) : null; return L && L.some(z => low(z) === low(x)) ? AT.rnd([x].concat([...new Set(L)].filter(z => low(z) !== low(x)).slice(0, 3))) : null; }); return q ? { ask: q } : null; }
    if (!D.n) return null; const nm = (D.nm || ['', '']).map(low), hid = r => D.hide && D.hide[r], base = JSON.parse(JSON.stringify(P));
    const row = r => D.m === 'rows' ? { id: r, q: `[data-it^="${r}-"], [data-num="${r}"]`, pad: 6 } : D.m === 'towers' ? { id: r, q: `[data-it^="${r}-"]`, pad: 6 } : { id: r, q: `[data-bar="${r}"]`, pad: 6 }, cand = [0, 1].map(row), dif = D.n[0] !== D.n[1], hi = D.n[0] > D.n[1] ? 0 : 1, both = dif && !hid(0) && !hid(1) && D.n[0] > 0 && D.n[1] > 0;
    // lengths and heights: which one goes further
    if (/^Look at the (other ends|tops)\./.test(say)) { const top = /tops/.test(say); if (/same place/.test(say)) return { ask: `${S[0]} Do they stop at the same place? [[Yes|No:Yes]]` }; if (both && D.m !== 'rows') return { ask: `${S[0]} Which one goes ${top ? 'higher' : 'further'}? Tap it.`, cand, ans: [hi], hint: top ? 'Look at the dashed lines.' : 'They start at the same line. Look where each one stops.', dm: Object.assign(base, { ring: null }) }; }
    { const m = /^The (longer|shorter|taller) (?:one|\w+) is /.exec(say); if (m && both && last && kind === m[1] && D.m !== 'rows') return { ask: `Which one is ${m[1]}? Tap it.`, cand, ans: [m[1] === 'shorter' ? 1 - hi : hi], hint: 'Look at both ends.' }; }
    // counting and matching
    { const L = [...D.n.map(String)]; if (/^Count each one\./.test(say) && D.num && dif | 1 && T.length === 3) { const box = z => z.replace(/(\d+)(?!.*\d)/, '§').replace(/(^|: )§/, (q, a) => a + '§'), u = [T[1], T[2]].map((t, r) => t.replace(new RegExp('(^|: )' + L[r] + ' '), `$1[[${L[r]}]] `)); if (u.every(t => /\[\[/.test(t))) { void box; return { ask: `Count each one. ${u.join(' ')}`, dm: { ...D, num: null, link: 0, left: false }, hint: 'Touch each one as you count.' }; } } }
    const pairs = (N, ask) => { return { ask, add: { to: N, max: N, set: (E, m) => { E.link = m; }, at: svg => { const a = svg.querySelector('[data-it="0-0"]'), b = svg.querySelector('[data-it="1-0"]'), I = svg.getScreenCTM().inverse(), z = [a, b].map(e => { const r = e.getBoundingClientRect(), p = new DOMPoint(r.left, r.top).matrixTransform(I), q = new DOMPoint(r.right, r.bottom).matrixTransform(I); return [p.x, p.y, q.x, q.y]; }), e2 = svg.querySelector(`[data-it="0-${N - 1}"]`).getBoundingClientRect(), x1 = new DOMPoint(e2.right, e2.top).matrixTransform(I).x; return [z[0][0], z[0][3] - 4, Math.max(x1 - z[0][0], 120), Math.max(50, z[1][1] - z[0][3] + 8)]; }, sign: N > 4 }, hint: null, dm: Object.assign(base, { link: 0 }), alt: null }; };
    if (/^Match them: 1 with 1\./.test(say) && D.link && D.m === 'rows') return Object.assign(pairs(D.link, 'Match them: 1 with 1. Tap to draw a line for each pair.'), { alt: `Match them: 1 with 1. How many pairs? [[${D.link}]]` });
    if (/^(Give each|Put 1 under each)/.test(say) && D.m === 'rows' && D.n[1] > 0 && P.hide && P.hide[1]) { const N = D.n[1]; return { ask: `${S[0]} Tap to put them in.`, add: { to: N, max: N + 1, set: (E, m) => { E.n = [E.n[0], m]; E.hide = null; E.link = Math.min(m, E.n[0]); }, at: svg => { const b = [...svg.querySelectorAll('rect[fill-opacity]')][1].getBBox(); return [b.x, b.y, b.width, b.height]; } }, hint: null, dm: { ...P, max: Math.max(P.max || 0, N + 1) } }; }
    if (/^Draw a line from each/.test(say) && D.link && D.m === 'rows') { const m = pairs(D.link, `${S[0]} Tap to draw the lines.`); if (m) return m; }
    if (kind === 'find' && last && both && D.m === 'rows' && W.length === 1 && D.n.map(String).includes(W[0])) return { ask: `Which set has ${W[0]}? Tap it.`, cand, ans: [D.n.indexOf(+W[0])], hint: 'Count each set again.' };
    if (kind === 'match') return i === n - 1 ? false : null;
    if (/^Match them/.test(say) && D.link) return { ask: `Match them: 1 with 1. How many pairs? [[${D.link}]]`, hint: 'Each one goes with 1 other one.' };
    if (/left over\./.test(say) && !W.length && dif) { const d = Math.abs(D.n[0] - D.n[1]); if (/^(\S.*?) has \d+ left over/.test(say)) return { ask: `${T[0].replace(/ has \d+ left over\.$/, '')} has [[${d}]] left over.`, hint: 'Count the ones with no partner.' }; if (/^\d+ left over/.test(say)) return { ask: `[[${d}]] left over. That is the difference.`, hint: 'Count the ones with no partner.' }; }
    if (last && W.length === 1 && both && D.m === 'rows' && nm[0] && nm.includes(low(W[0]).replace(/^the /, '')) && /more|fewer|less|bigger|smaller|greater/.test(say)) return { ask: `${AT.blank(c.html).t} Tap the row.`, cand, ans: [nm.indexOf(low(W[0]).replace(/^the /, ''))], hint: 'Look at the ones left over.', dm: P };
    const own = (w, a) => { if (!a) return null; const l = low(w); for (const [x, y] of [['more', 'fewer'], ['less than', 'greater than', 'equal to'], ['longer', 'shorter'], ['taller', 'shorter'], ['fair', 'not fair'], ['the same', 'not the same'], ['even', 'odd']].map(z => z).map(z => [z, z])) if (y.includes(l)) return x; if (nm[0] && nm.includes(l)) return D.nm.slice(); const m = /^the (left|right) (.*)$/.exec(l); if (m) return ['the left ' + m[2], 'the right ' + m[2]]; const B = /^([A-Z][a-z]+ )([AB])$/.exec(w); if (B) return [B[1] + 'A', B[1] + 'B'];
      if (/^\d+$/.test(w)) return null; const K = (D.k || []).map(low); const t = l.replace(/^the /, ''), th = l === t ? '' : 'the '; if (K.length === 2 && K[0] !== K[1] && K.some(z => z === t || z + 's' === t)) { const pl = K.some(z => z + 's' === t && z !== t); return K.map(z => th + z + (pl ? 's' : '')).map(z => low(z) === l ? w : /^[A-Z]/.test(w) ? z[0].toUpperCase() + z.slice(1) : z); } return null; };
    void V; let q = AT.count(c.html) || AT.words(c.html, own); const QQ = { double: 'Is it a double?', fair: 'Is it fair?', equal: 'Are they the same?', halves: 'Are they halves?', array: 'Is it an array?' }[kind]; if (q && QQ && /^\[\[Yes\|No:/.test(q)) q = `${QQ} ${q.replace(/\]\][.:].*$/, ']]')}`; return q ? { ask: q } : null;
  };
  if (AT) AT.tool(def, c => { const r = TRY(c); if (c.i || r === false || r && (r.cand || r.add || r.dm) || c.s.work || !c.D.n) return r; return Object.assign({}, r, { dm: { ...c.D, num: null, link: 0, left: false, res: null } }); });
/*END TRY*/
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    matchline: ['🔗 Match and compare', c => TK.open('matchline', c)],
  });
})();

/* Match and compare: `work` kinds (AwsajWork, tk/cube.js). Things are pictures by name (AwsajWork.pic: 'red button', '3 dots', 'cloth check',
   'shirt plain', 'shadow duck', 'word three', 'tower 5'):
     join     { left, right, to: [right number], why }     cards joined by lines            find   { one, of, ask, i, no }   one thing matched to a card
     pairof   { pairs: [[x, y], ...], thing, ask: 'pair' | 'double' | 'fair' | 'same', names }   which box has 2 the same: join them one to one
     twin     { of, how }   2 the same in a row             sets   { sets, ask: 'same' | 'missing' | 'odd' | 'mine', word: 'box' }   sets matched thing by thing
     each     { a, b, top, bot, ask: 'draw' | 'full' | 'gap' | 'fewer', box }    rows    { rows: { A: 3 }, n, thing, ask: 'fewer' | 'array', shape }
     sidecmp  { sides, name, given, claim, who, u }   the sides laid side by side           size   { thing, ask }   one put on top of the other
     odd      { of, i, same, fin, wh, echo }   the ones that are the same joined by one line; the one with no line is the odd one out
     ask      { q, of, yes: [numbers], boxes: [yes words, no words], fin, wh, echo, eq }   one yes or no question asked of each thing: a line up or down
     share    { n, by, thing, to }   deal them out, a line each                             long   { objs: [[thing, units, unit, size]], ask, who } */
(function () {
  'use strict';
  const K = window.AwsajWork; if (!K) return;
  const { add, HEX, INK, BLUE, GREEN, RED, GREY, y, o, g, a, end, range, W, E, ands, cap, pl, count, txt, T, box, line, ring, thing, fit, cubeG } = K;
  const pic0 = K.pic; K.pic = (nm, z) => { const m = String(nm).match(/^(tower|train) (\d+)(?: (\w+))?$/), v = m && +m[2], tc = m && m[3] && Object.keys(K.NAME).find(k => K.NAME[k] === m[3]); if (!m) return pic0(nm, z); const q = Math.min(z * .3, z * .96 / v), up = m[1] === 'tower'; return range(v, i => `<g transform="translate(${up ? 0 : (i - (v - 1) / 2) * q} ${up ? z * .48 - (i + .5) * q : 0})">${cubeG(q * .97, tc || (up ? ['', 'r', 'g', 'b', 'o', 'g'][v] || 'b' : 'o'))}</g>`).join(''); };
  const card = (z, hot, f) => `<rect x="${-z / 2}" y="${-z / 2}" width="${z}" height="${z}" rx="14" fill="${f || '#fff'}" stroke="${hot || '#8a97a5'}" stroke-width="${hot ? 7 : 4}"/>`;
  const cd = (id, x, yy, z, nm, hot, ex) => Object.assign({ id, x, y: yy, g: card(z, hot, ex && ex.f) + K.pic(nm, z * .78), in: 'pop' }, ex);
  const say = t => String(t).replace(/^(\w+) dots$/, '$1 dots').replace(/^(cloth|shirt) stripes/, 'striped $1').replace(/^(cloth|shirt) check/, 'check $1').replace(/^(cloth|shirt) spots/, 'spotted $1').replace(/^(cloth|shirt) stars/, 'star $1').replace(/^(cloth|shirt) flowers/, 'flower $1').replace(/^(cloth|shirt) plain/, 'plain $1').replace('shadow ', '').replace(/^word /, '').replace(/^tower (\d)/, 'tower of $1').replace(/^train (\d)/, 'train of $1').replace(/ cloth$/, ' pattern');

  add('join', w => { const Lf = w.left, Rt = w.right, to = w.to, n = Lf.length, sm = i => say(Rt[to[i]]) === say(Lf[i]) || /^(\w+) dots$/.test(Rt[to[i]]) && !w.why, st = [{ say: w.ask || `Look at the ${y('left')} side. Find the same on the right.`, d: { n: 0 } }];
    Lf.forEach((t, i) => st.push({ say: `${w.why ? w.why[i] : `${o(cap(say(t)))}: ${/^\d$/.test(t) ? `count the dots to find ${t}` : /shadow/.test(Rt[to[i]]) ? 'look at the outside shape' : `find the ${say(t)}`}.`} ${sm(i) ? 'They match. ' : ''}Draw a line.` + (i === n - 1 ? ` ${a(w.done || 'All matched')}.` + end(w.wh || 'Each one has 1 match.', w.echo || ands(Lf.map(z => `<b>${say(z)}</b>`)) + ': all matched.') : ''), d: { n: i + 1 } }));
    return { ans: null, eq: d => `${W('Matched:')}${E.a(w.eq || ands(Lf.map(say)), d)}`, steps: st, pic(d, X, H) { const nr = Rt.length, z = Math.min(190, (H - 30) / Math.max(n, nr) - 12), yy = i => H / 2 + (i - (n - 1) / 2) * (z + 14), yr = i => H / 2 + (i - (nr - 1) / 2) * (z + 14), out = []; Lf.forEach((t, i) => { out.push(cd('l' + i, 210, yy(i), z, t, i < d.n ? BLUE : '')); if (i < d.n) out.push(line('k' + i, 210 + z / 2 + 6, yy(i), 790 - z / 2 - 6, yr(to[i]), i === d.n - 1 ? BLUE : GREEN, 9)); }); Rt.forEach((t, j) => out.push(cd('r' + j, 790, yr(j), z, t, to.indexOf(j) < d.n && to.includes(j) ? BLUE : ''))); return out; } }; });

  add('find', w => { const O = w.of, n = O.length, j = w.i, bad = range(n, i => i).filter(i => i !== j), nm = w.names || O.map(say), one = say(w.one), st = [{ say: w.ask ? w.ask.replace(/\[(.*?)\]/g, (m, t) => y(t)) : `Look at the ${y(one)}. Find one just the same.`, d: { x: 0 } }];
    st.push({ say: `${bad.map((i, k) => `${cap(nm[i])}: ${w.no ? w.no[k] : 'not the same'}`).join('. ')}.`, d: { x: 1 } }, { say: `${w.yes || `${cap(nm[j])}: the same`}. ${a(w.fin || 'They match')}.` + end(w.wh || `It is the same thing: a ${one}.`, w.echo || `The <b>${one}</b> matches the <b>${one}</b>.`), d: { x: 1, ok: 1 } });
    return { ans: null, eq: d => `${W(w.eq || 'The match:')}${E.a(w.res || nm[j], d)}`, steps: st, pic(d, X, H) { const z = Math.min(230, 900 / n - 20, H * .34), x = i => 500 + (i - (n - 1) / 2) * Math.min(300, 940 / n), ya = 14 + z / 2, yb = H - z / 2 - 60, out = [cd('one', 500, ya, z, w.one, '#d4a514', { f: '#fff8dc' })]; O.forEach((t, i) => { out.push(cd('o' + i, x(i), yb, z, t, d.ok && i === j ? BLUE : '', d.x && i !== j ? { o: .4 } : null), T('n' + i, x(i), yb + z / 2 + 32, nm[i], fit(nm[i], 900 / n - 10, 40), d.ok && i === j ? BLUE : INK, { in: 'fade' })); if (d.x && i !== j) out.push({ id: 'x' + i, x: x(i), y: yb, g: `<path d="M${-z * .3} ${-z * .3}L${z * .3} ${z * .3}M${z * .3} ${-z * .3}L${-z * .3} ${z * .3}" stroke="${RED}" stroke-width="10" stroke-linecap="round"/>`, in: 'pop' }); }); if (d.ok) out.push(line('ln', 500, ya + z / 2 + 6, x(j), yb - z / 2 - 6, BLUE, 10)); return out; } }; });

  const mk = t => t.replace(/\[(.*?)\]/g, (m, x) => a(x)), nmL = L => { const S = [...new Set(L)]; return S.map(t => { const k = L.filter(z => z === t).length; return k > 1 ? `${k} ${say(t)}s`.replace(/fishs$/, 'fish').replace(/leafs$/, 'leaves') : say(t); }); };
  add('odd', w => { const O = w.of, n = O.length, k = w.i, S = range(n, i => i).filter(i => i !== k), nm = w.names || O.map(say), st = [{ say: w.ask ? w.ask.replace(/\[(.*?)\]/g, (m, t) => y(t)) : `Look at each one: ${nm.map(t => y(t)).join(', ')}.`, d: {} }, { say: `Join the ones that are ${o(w.same)}: ${S.map(i => nm[i]).join(', ')}.`, d: { j: 1 } }, { say: `The ${a(w.odd || nm[k])} has no line. ${mk(w.fin || 'It is the [odd one out].')}` + end(w.wh || `The others are all ${w.same}.`, w.echo || `The <b>${nm[k]}</b> is the odd one out.`), d: { j: 1, ok: 1 } }];
    return { ans: null, eq: d => `${W(w.eq || 'Odd one out:')}${E.a(w.res || nm[k], d)}`, steps: st, pic(d, X, H) { const g0 = 940 / n, z = Math.min(230, g0 - 24, H * .5), x = i => 500 + (i - (n - 1) / 2) * g0, c = H * .4, b = c + z / 2 + 74, out = O.map((t, i) => cd('o' + i, x(i), c, z, t, d.j && i !== k ? GREEN : d.ok && i === k ? BLUE : '')); if (d.j) { S.forEach(i => out.push(line('v' + i, x(i), c + z / 2 + 8, x(i), b, GREEN, 10))); out.push(line('h', x(S[0]), b, x(S[S.length - 1]), b, GREEN, 10)); out.push(T('sm', (x(S[0]) + x(S[S.length - 1])) / 2, b + 44, w.tag || w.same, fit(w.tag || w.same, 700, 50), GREEN)); } if (d.ok) out.push(ring('r', x(k), c, z + 22, z + 22)); return out; } }; });

  add('ask', w => { const O = w.of, n = O.length, Y = w.yes, N = range(n, i => i).filter(i => !Y.includes(i)), nm = w.names || O.map(say), B = w.boxes, L = I => nmL(I.map(i => nm[i])).join(', '), st = [{ say: `${w.lead ? w.lead + ' ' : ''}Ask about each one: ${y(w.q)}`, d: {} }];
    if (Y.length) st.push({ say: `${o('Yes')}: ${L(Y)}. Draw a line up to ${o(B[0])}.`, d: { y: 1 } }); if (N.length) st.push({ say: `${g(w.no || 'No')}: ${L(N)}. Draw a line down to ${g(B[1])}.`, d: { y: 1, n: 1 } });
    st.push({ say: mk(w.fin) + end(w.wh, w.echo), d: { y: 1, n: 1, ok: 1 } }); const hot = w.hot || 0;
    return { ans: w.ans || null, eq: d => `${W(w.eq[0])}${E.a(w.eq[1], d)}`, steps: st, pic(d, X, H) { const g0 = 950 / n, z = Math.min(170, g0 - 12, H * .3), x = i => 500 + (i - (n - 1) / 2) * g0, c = H / 2, bh = Math.min(96, H * .16), ya = bh / 2 + 12, yb = H - bh / 2 - 12, out = []; [[ya, B[0], '#e0701a', d.y], [yb, B[1], GREEN, d.n]].forEach(([yy, t, col], i) => { const h = d.ok && (hot === i || hot === 2); out.push(box('b' + i + (h ? 'h' : ''), 500, yy, 960, bh, { f: h ? '#e6f0fd' : '#fffdf2', c: h ? BLUE : col, w: h ? 9 : 5, rx: 18 }), T('bt' + i, 500, yy, w.plain ? t : `${i ? 'no' : 'yes'}: ${t}`, fit(t + '     ', 900, 54), h ? BLUE : INK, { in: 'fade' })); });
      O.forEach((t, i) => { const u = Y.includes(i), on = u ? d.y : d.n; out.push(cd('o' + i, x(i), c, z, t, on ? (d.ok && (hot === 2 || (hot === 0) === u) ? BLUE : u ? '#e0701a' : GREEN) : '')); if (on) out.push(line('l' + i, x(i), u ? c - z / 2 - 6 : c + z / 2 + 6, x(i), u ? ya + bh / 2 + 6 : yb - bh / 2 - 6, u ? '#e0701a' : GREEN, 9)); }); if (d.ok && w.count) (hot ? N : Y).forEach((i, k) => out.push(T('c' + i, x(i) + 32, hot ? (c + z / 2 + yb - bh / 2) / 2 : (c - z / 2 + ya + bh / 2) / 2, k + 1, 50, BLUE))); return out; } }; });

  add('pairof', w => { const R = w.pairs, n = R.length, num = typeof R[0][0] === 'number', eqs = R.map(p => p[0] === p[1]), nm = w.names || R.map((_, i) => ['the top box', 'the bottom box'][i] || `box ${i + 1}`), ok = nm.filter((_, i) => eqs[i]), wd = { pair: 'a pair', double: 'a double', fair: 'fair', same: 'the same' }[w.ask], th = w.thing;
    const st = [{ say: { pair: `A pair is ${y('2 that are the same')}. Look in each box.`, double: `A double is ${y('2 numbers the same')}. Look at the 2 sides.`, fair: `Fair means ${y('the same on each plate')}. Match them one to one.`, same: `The same means ${y('each one has a partner')}. Match them one to one.` }[w.ask], d: { n: 0 } }];
    const word = i => num ? (eqs[i] ? `${R[i][0]} and ${R[i][1]}, ${g('none left over')}` : `${R[i][0]} and ${R[i][1]}, ${o(`${Math.abs(R[i][0] - R[i][1])} left over`)}`) : `a ${R[i][0]} and a ${R[i][1]}, ${eqs[i] ? g('the same') : o('not the same')}`, G = n > 3 ? [[0, 1], [2, 3]] : R.map((_, i) => [i]); let c = 0;
    G.forEach(q => { c += q.length; st.push({ say: q.map(i => `${cap(nm[i])}: ${word(i)}.`).join(' '), d: { n: c } }); }); const vals = num && w.ask === 'double' ? R.filter((_, i) => eqs[i]).map(p => `${p[0]} and ${p[1]}`).join(', ') : ands(ok), vb = ok.length > 1 || w.ask === 'double' || /s$/.test(vals) ? 'are' : w.ask === 'same' ? 'has' : 'is';
    st.push({ say: `${a(cap(vals))} ${vb} ${w.ask === 'double' ? 'doubles' : wd}.` + end(w.ask === 'pair' ? 'A pair is 2 the same.' : 'None left over: the same number.', `<b>${cap(vals)}</b> ${vb} ${w.ask === 'double' ? 'doubles' : wd}.`), d: { n, ok: 1 } });
    return { ans: null, eq: d => `${W({ pair: 'The pair:', double: 'Doubles:', fair: 'Fair:', same: 'The same:' }[w.ask])}${E.a(vals.replace(/^the /, ''), d)}`, steps: st, pic(d, X, H) { const cols = n > 3 ? 2 : 1, rows = Math.ceil(n / cols), bw = 960 / cols, bh = (H - 20) / rows, out = [];
      R.forEach((p, i) => { const cx = 20 + bw * (i % cols + .5), cy = 10 + bh * (Math.floor(i / cols) + .5), hot = d.ok && eqs[i]; out.push(box('b' + i + (hot ? 'h' : ''), cx, cy, bw - 16, bh - 16, { c: hot ? BLUE : '#c3ccd6', w: hot ? 9 : 4, rx: 22, f: '#fbfcfd' }));
        if (!num) { const z = Math.min(bh * .7, 200); [0, 1].forEach(s => out.push(thing(`t${i}_${s}`, cx + (s ? 1 : -1) * Math.min(230, bw * .28), cy, z, p[s]))); if (i < d.n) out.push(line('k' + i, cx - Math.min(230, bw * .28) + z * .55, cy, cx + Math.min(230, bw * .28) - z * .55, cy, eqs[i] ? GREEN : RED, 9, !eqs[i])); }
        else { const mx = Math.max(...R.flat()), u = Math.min((bw - 50) / mx, 130, bh * .4), rr = bh * .24; [0, 1].forEach(s => range(p[s], k => out.push(thing(`t${i}_${s}_${k}`, cx + (k - (mx - 1) / 2) * u, cy + (s ? 1 : -1) * rr, u * .8, th)))); if (i < d.n) { range(Math.min(...p), k => out.push(line(`k${i}_${k}`, cx + (k - (mx - 1) / 2) * u, cy - rr + u * .42, cx + (k - (mx - 1) / 2) * u, cy + rr - u * .42, GREEN, 7))); range(Math.abs(p[0] - p[1]), k => out.push(ring(`x${i}_${k}`, cx + (Math.min(...p) + k - (mx - 1) / 2) * u, cy + (p[1] > p[0] ? 1 : -1) * rr, u * .95, u * .95, RED))); } } });
      return out; } }; });

  add('twin', w => { const O = w.of, n = O.length; let p = null; for (let i = 0; i < n && !p; i++) for (let j = i + 1; j < n; j++) if (O[i] === O[j]) { p = [i, j]; break; } const [i, j] = p, two = `2 ${/fish$/.test(O[i]) ? O[i] : O[i] + 's'}`, col = /^(red|blue|green|yellow|orange|purple|pink|brown|black|white) /.test(O[i]), nt = range(n, k => k).filter(k => !p.includes(k)); return { ans: null, eq: d => `${W('They match:')}${E.a(two, d)}`, steps: [{ say: `Look at each one: ${ands(O.map(t => y(t)))}.`, d: {} }, { say: `${cap(ands(nt.map(k => `the ${O[k]}`)))}: ${o('no other one is the same')}.`, d: { x: 1 } }, { say: `${a('The ' + two)} match. ${w.how || 'Draw a line.'}` + end(w.wh || (col ? 'They are the same color. That makes a pair.' : 'They are the same.'), w.echo || `<b>${two}</b> ${col ? 'make a pair' : 'match'}.`), d: { x: 1, ok: 1 } }], pic(d, X, H) { const z = Math.min(230, 900 / n - 30), x = k => 500 + (k - (n - 1) / 2) * 300, c = H * .42, out = O.map((t, k) => cd('o' + k, x(k), c, z, t, d.ok && p.includes(k) ? BLUE : '', d.x && nt.includes(k) ? { o: .4 } : null)); if (d.ok) out.push({ id: 'ln', x: 0, y: 0, g: `<path d="M${x(i)} ${c + z / 2 + 8}V${c + z / 2 + 60}H${x(j)}V${c + z / 2 + 8}" fill="none" stroke="${BLUE}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>`, in: 'draw' }); return out; } }; });

  add('sets', w => { const S = w.sets, n = S[0].length, A = w.ask, two = S.length === 2, un = z => /button$/.test(z) ? z.replace(' button', '') : z, L = S[0].map(un), st = [], miss = S[1] && S[1].indexOf(null); let eq, fin;
    if (two) { st.push({ say: `${A === 'missing' ? 'This is the full set' : 'This is my set'}: ${ands(L.map(t => y(t)))}.`, d: { n: 0 } }); L.forEach((t, i) => { if (i < n - 1) st.push({ say: `${o(cap(t))}: ${i === miss ? 'no match in the other set' : `match it to the other ${t}`}.`, d: { n: i + 1 } }); });
      fin = A === 'missing' ? `${i0()}The ${a(L[miss])} is missing. ${w.draw ? `Draw the ${a(L[miss])}.` : `Put in the ${a(L[miss])}.`}` + end('Each thing needs a match. One has none.', `The <b>${L[miss]}</b> is missing.`) : `${cap(L[n - 1])}: a match too. The sets are ${a('the same')}: ${a('yes')}.` + end('Each thing has a match. None is left over.', 'The sets are <b>the same</b>.'); st.push({ say: fin, d: { n, ok: 1 } }); eq = A === 'missing' ? d => `${W('Missing:')}${E.a(L[miss], d)}` : d => `${W('The same?')}${E.a('Yes', d)}`; }
    else { const mine = A === 'mine', K0 = S.map(s => s.slice().sort().join()), odd = mine ? -1 : K0.findIndex(k => K0.filter(z => z === k).length === 1), hit = mine ? K0.findIndex((k, i) => i && k === K0[0]) : -1, bw = w.word || 'set', nm = i => mine ? (i ? `${bw} ${i}` : 'my set') : `${bw} ${i + 1}`;
      st.push({ say: mine ? `My set is ${ands(L.map(t => y(t)))}.` : `Look at set 1: ${ands(L.map(t => y(t)))}. Match each thing to the next set.`, d: { n: 0, r: 0 } }); S.slice(1).forEach((s, i) => { const good = K0[i + 1] === K0[0], no = L.filter(t => !s.map(un).includes(t)); st.push({ say: `${cap(nm(i + 1))} is ${ands(s.map((t, z) => (good ? g : o)(un(t))))}. ${good ? 'Each one has a match.' : `There is no ${ands(no)}.`}`, d: { n, r: i + 1 } }); });
      st.push({ say: mine ? `${a(cap(nm(hit)))} matches mine: ${ands(L)}.` + end('Each thing in my set has a match.', `<b>${cap(nm(hit))}</b> matches.`) : `${a(cap(nm(odd)))} does not match.` + end('Something in it has no match.', `<b>${cap(nm(odd))}</b> does not match.`), d: { n, r: S.length, ok: 1, h: mine ? hit : odd } }); eq = d => `${W(mine ? 'It matches:' : 'Does not match:')}${E.a(nm(mine ? hit : odd), d)}`; }
    function i0() { return ''; }
    return { ans: null, eq, steps: st, pic(d, X, H) { const R = S.length, rh = (H - 16) / R, z = Math.min(rh * .68, 200), x = i => 560 + (i - (n - 1) / 2) * Math.min(250, z * 1.45), Y = r => 8 + rh * (r + .5), out = [];
      S.forEach((s, r) => { const hot = d.ok && (two || r === d.h || A === 'mine' && !r); out.push(box('s' + r + (hot ? 'h' : ''), 500, Y(r), 970, rh - 14, { c: hot && !(two && A === 'missing' && !r) ? BLUE : '#c3ccd6', w: hot ? 7 : 4, rx: 22, f: r === 0 && A !== 'odd' ? '#fff8dc' : '#fbfcfd' }), T('n' + r, 115, Y(r), two ? (r ? (A === 'missing' ? 'this set' : 'other set') : A === 'missing' ? 'full set' : 'my set') : A === 'mine' ? (r ? `${w.word || 'set'} ${r}` : 'my set') : `set ${r + 1}`, 46, INK, { in: 'fade' }));
        s.forEach((t, i) => { if (t) out.push(thing(`t${r}_${i}`, x(i), Y(r), z, t)); else { if (!d.ok) out.push(box(`q${r}_${i}`, x(i), Y(r), z * .8, z * .8, { c: GREY, d: 1, rx: 40 })); else out.push(thing(`f${r}_${i}`, x(i), Y(r), z, S[0][i], { in: 'drop' }), ring('mr', x(i), Y(r), z * 1.08, z * 1.08)); } }); });
      if (two) range(d.n, i => { const j = S[1].indexOf(S[0][i]); if (j >= 0) out.push(line('k' + i, x(i), Y(0) + z * .5, x(j), Y(1) - z * .5, GREEN, 9)); }); else if (d.r) range(d.r, r0 => { const r = r0 + 1; if (r >= R || (d.ok && r !== d.h && A === 'mine')) return; const us = new Set(); S[0].forEach((t, i) => { const j = S[r][i] === t && !us.has(i) ? i : S[r].findIndex((q, k) => q === t && !us.has(k)); if (j >= 0 && (r === d.r || d.ok) && r === 1) { us.add(j); out.push(line(`k${r}_${i}`, x(i), Y(0) + z * .48, x(j), Y(r) - z * .48, GREEN, 8)); } if (j < 0) out.push(box(`x${r}_${i}`, x(S[r].findIndex((q, k) => q !== S[0][k])), Y(r), z * 1.06, z * 1.06, { c: RED, w: 7, rx: 20 })); }); }); return out; } }; });

  add('each', w => { const p = w.a, q = w.b, A = w.ask, tp = w.top, bt = w.bot, pt = t => t.replace(/y$/, 'ie') + 's', dif = Math.abs(p - q), st = []; let eq, ans = null;
    if (A === 'draw') { const h = Math.min(5, p - 1); st.push({ say: `There are ${y(`${p} ${pt(tp)}`)}. Draw 1 ${bt} for each ${tp}.`, d: { n: 0 } }, { say: `Match them: ${o(count(0, h))}.`, d: { n: h } }, { say: `Keep going: ${o(count(h, p))}. That is ${a(`${p} ${pt(bt)}`)}.` + end(`Each ${tp} has 1 ${bt}. None left over.`, `<b>${p} ${pt(tp)}</b>, <b>${p} ${pt(bt)}</b>.`), d: { n: p, ok: 1 } }); eq = d => `${W(`${p} ${pt(tp)}:`)}${E.a(`${p} ${pt(bt)}`, d)}`; }
    else if (A === 'full') { st.push({ say: `A ten frame has ${y('10 spaces')}. There are ${y(`${p} ${pt(tp)}`)}.`, d: { n: 0 } }, { say: `Put 1 ${tp} on each space: ${o(count(0, 5))}.`, d: { n: 5 } }, { say: `Keep going: ${o(count(5, p))}. No space is empty. Is it full? ${a('Yes')}.` + end(`${p} ${pt(tp)} and 10 spaces: all matched.`, `<b>${p}</b> fills the ten frame.`), d: { n: p, ok: 1 } }); eq = d => `${W('Is it full?')}${E.a('Yes', d)}`; ans = 'Yes'; }
    else if (A === 'gap') { st.push({ say: `There are ${y(`${q} boxes`)}. Match each counter to a box.`, d: { n: 0 } }, { say: `Count the counters: ${o(count(0, p))}. ${o(`${p} counters`)}.`, d: { n: p } }, { say: `${dif} box has no counter. There are ${a(`${p} counters`)} and ${a(`${dif} gap`)}.` + end(`${p} and ${dif} more make ${q}.`, `<b>${p} counters</b>, <b>${dif} gap</b>.`), d: { n: p, ok: 1 } }); eq = d => `${E.a(`${p} counters, ${dif} gap`, d)}`; }
    else { st.push({ say: `Look at the 2 groups of ${pt(tp)}. Match them one to one.`, d: { n: 0 } }, { say: `Draw a line from each ${tp} to a ${tp}: ${o(count(0, Math.min(p, q)))}.`, d: { n: Math.min(p, q) } }, { say: `${dif} ${tp} has no partner. ${a(Math.min(p, q))} is ${a('fewer')} than ${Math.max(p, q)}.` + end('Fewer means not as many.', `<b>${Math.min(p, q)}</b> is <b>fewer</b> than ${Math.max(p, q)}.`), d: { n: Math.min(p, q), ok: 1 } }); eq = d => `${W('Fewer:')}${E.a(Math.min(p, q), d)}`; }
    return { ans, eq, steps: st, pic(d, X, H) { const m = Math.max(p, q), u = Math.min(180, 940 / m), z = Math.min(u * .9, H * .3), x = i => 500 + (i - (m - 1) / 2) * u, ya = H * .24, yb = H * .7, out = [], bx = A === 'full' || A === 'gap'; const flip = A === 'full'; void flip;
      if (bx) { range(q, i => out.push(box('b' + i, x(i), yb, u, u, { c: INK, w: 5, rx: 0 }))); range(p, i => out.push(thing('t' + i, x(i), i < d.n ? yb : ya, z * .86, tp))); if (d.n) range(p, i => i < d.n && out.push(T('n' + i, x(i), yb + u / 2 + 34, String(i + 1), 40, GREY))); if (d.ok && A === 'gap') range(dif, i => out.push(ring('g' + i, x(p + i), yb, u + 6, u + 6))); if (d.ok && A === 'full') out.push(ring('g', 500, yb, u * q + 18, u + 18)); return out; }
      range(p, i => out.push(thing('t' + i, x(i), ya, z, tp))); range(A === 'draw' ? d.n : q, i => out.push(thing('u' + i, x(i), yb, z * .92, bt || tp))); range(d.n, i => out.push(line('k' + i, x(i), ya + z * .52, x(i), yb - z * .52, GREEN, 8))); if (A === 'draw') range(d.n, i => out.push(T('n' + i, x(i), yb + z * .5 + 38, String(i + 1), 44, d.ok && i === p - 1 ? BLUE : GREY))); if (d.ok && A === 'fewer') { range(dif, i => out.push(ring('g' + i, x(Math.min(p, q) + i), p > q ? ya : yb, z * 1.05, z * 1.05, RED))); out.push(T('s', x(m - 1) - (p > q ? 0 : 0), p > q ? yb : ya, 'none', 46, RED)); } return out; } }; });

  add('rows', w => { const nm = Object.keys(w.rows), R = nm.map(k => w.rows[k]), n = w.n, th = w.thing; if (w.ask === 'array') { const bad = R.findIndex(r => new Set(r).size > 1), ok = 1 - bad; return { ans: nm[ok], eq: d => `${W('The array:')}${E.a(nm[ok], d)}`, steps: [{ say: `An array has ${y('equal rows')}. Match each row to the row above it.`, d: { n: 0 } }, { say: `${cap(nm[bad])}: the rows are ${ands(R[bad].map(v => o(v)))}. One row is short. Not an array.`, d: { n: 1 } }, { say: `${cap(nm[ok])}: the rows are ${ands(R[ok].map(v => g(v)))}. Every ${th} has a partner. Circle ${a(nm[ok])}.` + end('All the rows have the same number.', `<b>${R[ok].length} equal rows</b> of <b>${R[ok][0]}</b>.`), d: { n: 2, ok: 1 } }], pic(d, X, H) { const out = [], mx = Math.max(...R.flat()), rr = R[0].length, u = Math.min(440 / mx, (H - 90) / rr, 150); R.forEach((r, s) => { const cx = 260 + s * 480, x = k => cx + (k - (mx - 1) / 2) * u, yy = j => (H - 60) / 2 + (j - (rr - 1) / 2) * u * 1.02; r.forEach((v, j) => { range(v, k => out.push(thing(`c${s}_${j}_${k}`, x(k), yy(j), u * .68, th))); }); if ((s === bad ? d.n > 0 : d.n > 1)) range(rr - 1, j => range(mx, k => { if (k < Math.min(r[j], r[j + 1])) out.push(line(`k${s}_${j}_${k}`, x(k), yy(j) + u * .34, x(k), yy(j + 1) - u * .34, GREEN, 7)); })); if (s === bad && d.n) r.forEach((v, j) => range(mx - v, k => out.push(box(`x${j}_${k}`, x(v + k), yy(j), u * .7, u * .7, { c: RED, d: 1, w: 5, rx: 50 })))); out.push(T('n' + s, cx, H - 34, nm[s], 52, d.ok && s === ok ? BLUE : INK)); if (d.ok && s === ok) out.push(ring('r', cx, H / 2, 466, H - 14)); }); return out; } }; }
    const F = nm.filter((_, i) => R[i] < n); return { ans: F, eq: d => `${W(`Fewer than ${n}:`)}${E.a(ands(F), d)}`, steps: [{ say: `Make a row of ${y(n)}. Match the ${th}s in each box to it.`, d: { n: 0 } }, { say: nm.map((t, i) => `${t}: ${o(R[i])}`).join('. ') + `. Look at who does not reach ${n}.`, d: { n: 1 } }, { say: `${ands(F)} stop before ${n}. They have ${a('fewer')}: circle ${a(ands(F))}.` + end(`${ands(R.filter(v => v < n).map(String))} are fewer than ${n}. ${ands(R.filter(v => v >= n).map(String))} is not.`, `<b>${ands(F)}</b> have fewer than <b>${n}</b>.`), d: { n: 1, ok: 1 } }], pic(d, X, H) { const mx = Math.max(n, ...R), rs = nm.length + 1, rh = (H - 16) / rs, u = Math.min(840 / mx, rh * .92), x = k => 150 + (k + .5) * u, out = []; range(n, k => out.push(thing('m' + k, x(k), 8 + rh / 2, u * .7, 'yellow counter'))); out.push(T('mn', 80, 8 + rh / 2, String(n), 60, '#7a5a00', { in: 'fade' }), line('mk', 150 + n * u, 10, 150 + n * u, H - 10, BLUE, 6, 1)); nm.forEach((t, i) => { const yy = 8 + rh * (i + 1.5); out.push(T('n' + i, 80, yy, t, 60, d.ok && R[i] < n ? BLUE : INK)); if (d.n) range(R[i], k => out.push(thing(`b${i}_${k}`, x(k), yy, u * .82, th))); if (d.ok && R[i] < n) out.push(ring('r' + i, 80, yy, 100, rh * .8)); }); return out; } }; });

  add('sidecmp', w => { const S = w.sides, gv = w.given == null ? 4 : w.given, sq = S.every(v => v === S[0]), nm = sq ? 'square' : 'rectangle', cl = w.claim, st = [], P = [[0, 0, 1, 0], [1, 0, 1, 1], [1, 1, 0, 1], [0, 1, 0, 0]], sd = v => pl(v, w.u || 'space');
    const lens = sq ? `4 sides the same: ${S[0]}, ${S[0]}, ${S[0]}, ${S[0]}` : `2 long sides of ${Math.max(...S)} and 2 short sides of ${Math.min(...S)}`;
    if (gv < 4) { st.push({ say: `Look at the ${gv === 1 ? 'side' : 'sides'} we have: ${ands(S.slice(0, gv).map(v => y(v)))} long. We make a ${nm}.`, d: { n: gv } }, { say: sq ? `A square has 4 sides the same. So the last side is ${g(S[3])} long too.` : `A rectangle has 2 long sides and 2 short sides. ${gv === 1 ? `Choose ${o(S[1])} for the short sides. This is one way.` : 'The side across from each one is the same.'}`, d: { n: gv, l: 1 } }); }
    else st.push({ say: cl ? `Join the 4 crosses. ${w.who} says it is a ${y(cl)}.` : `We want a ${y(nm)}. ${sq ? `Draw 4 sides, ${S[0]} long.` : `Draw 2 long sides and 2 short sides.`}${w.own ? ' This is one way.' : ''}`, d: { n: 4 } });
    st.push({ say: `Lay the 4 sides side by side: ${S.map((v, i) => i % 2 ? g(v) : o(v)).join(', ')}.`, d: { n: 4, l: 1, m: 1 } });
    st.push({ say: `${cap(lens)}. ${cl && cl !== nm ? `It is a ${nm}, not a ${cl}: ${a('False')}` : w.count ? `It has ${a('4 sides')}. It is a ${a(nm)}` : `It is a ${a(nm)}`}.` + end(sq ? 'All 4 sides match.' : 'The long ones match. The short ones match. A square has 4 the same.', `A <b>${nm}</b>: <b>4 sides</b>.`), d: { n: 4, l: 1, m: 1, ok: 1 } });
    return { ans: cl ? 'False' : null, eq: d => cl ? `${W(`Is it a ${cl}?`)}${E.a('False', d)}` : w.count ? `${W('Sides:')}${E.a(4, d)}` : `${W('4 sides:')}${E.a(nm, d)}`, steps: st, pic(d, X, H) { const wd = S[0], ht = S[1], u = Math.min(400 / wd, (H - 100) / ht, 120), x0 = 250 - wd * u / 2, y0 = H / 2 - ht * u / 2, out = [], mx = Math.max(...S), v = Math.min(420 / mx, 100), rh = Math.min(110, (H - 60) / 4), C = i => i % 2 ? '#1e8a4c' : '#e0701a';
      range(Math.min(8, Math.floor(480 / u) - 0), () => 0); const nx = wd + 2, ny = ht + 2; range(nx + 1, i => range(ny + 1, j => { const x = x0 + (i - 1) * u, yy = y0 + (j - 1) * u; if (x > 8 && x < 492 && yy > 8 && yy < H - 8) out.push({ id: `d${i}_${j}`, x, y: yy, g: '<circle r="6" fill="#9aa4ae"/>', in: 'fade' }); }));
      P.forEach(([a1, b1, a2, b2], i) => { if (i < d.n) out.push(line('s' + i, x0 + a1 * wd * u, y0 + b1 * ht * u, x0 + a2 * wd * u, y0 + b2 * ht * u, C(i), 12)); });
      if (d.l) S.forEach((s, i) => { if (!d.m && i >= gv) return; const yy = H / 2 + (i - 1.5) * rh; out.push(line('m' + i, 530, yy, 530 + s * v, yy, C(i), 16)); range(s + 1, k => out.push({ id: `t${i}_${k}`, x: 530 + k * v, y: yy, g: `<circle r="8" fill="#fff" stroke="${C(i)}" stroke-width="5"/>`, in: 'fade' })); out.push(T('v' + i, 530 + s * v + 42, yy, String(s), 54, C(i))); });
      if (d.ok) { const L0 = [...new Set(S)]; L0.forEach((s, i) => out.push(line('q' + i, 530 + s * v, H / 2 - 1.5 * rh - 30, 530 + s * v, H / 2 + 1.5 * rh + 30, BLUE, 5, 1))); } return out; } }; });

  add('size', w => { const t = w.thing, A = w.ask, C = w.cap || t; return { ans: null, eq: d => `${W(`The ${A} ${t}:`)}${E.a(A === 'big' ? 'it sticks out' : 'it fits inside', d)}`, steps: [{ say: `Here are 2 ${t}s. Which one is ${y(A)}?`, d: { n: 0 } }, { say: `Put one ${t} on top of the other.`, d: { n: 1 } }, { say: A === 'big' ? `The ${a('big')} ${t} sticks out all around. Circle it.` + end('The big one takes up more space.', `This is the <b>big ${t}</b>.`) : `The ${a('small')} ${t} fits inside. Circle it.` + end('The small one takes up less space.', `This is the <b>small ${t}</b>.`), d: { n: 1, ok: 1 } }], pic(d, X, H) { const z = Math.min(360, H * .72), xb = d.n ? 500 : 700, ys = H * .46, out = [{ id: 'b', x: xb, y: ys, g: K.pic((w.col ? w.col[0] + ' ' : '') + C, z), in: 'pop' }, { id: 's', x: d.n ? 500 : 260, y: ys, g: K.pic((w.col ? w.col[1] + ' ' : '') + C, z * .46), in: 'pop' }]; if (d.ok) { const b = A === 'big'; out.push(ring('r', 500, ys, b ? z + 26 : z * .46 + 20, b ? z + 26 : z * .46 + 20), T('l', 500 + z / 2 + 100, ys, A, 60, BLUE)); } return out; } }; });

  add('share', w => { const { n, by, thing: t, to } = w, e = n / by, tn = t + 's', st = [{ say: `Share ${y(`${n} ${tn}`)}. There are ${y(`${by} teddies`)}. Give 1 to each, in turn.`, d: { n: 0 } }]; range(Math.min(e, 3), r => st.push({ say: `${r ? `Again. Now each has ${o(r + 1)}` : `Match 1 ${t} to each teddy. Each has ${o(1)}`}. ${n - (r + 1) * by} left.`, d: { n: (r + 1) * by } })); st.push({ say: `None left. Each teddy gets ${a(e)}. It is fair.` + end(`${by} teddies, ${e} each: ${n} in all.`, `<b>${e}</b> each. <b>${n}</b> in all.`), d: { n, ok: 1 } }); void to; return { ans: e, eq: d => `${W('Each gets')}${E.a(e, d)}`, steps: st, pic(d, X, H) { const u = Math.min(110, 940 / n), xs = i => 500 + (i - (n - 1) / 2) * u, gx = 940 / by, tx = i => 500 + (i - (by - 1) / 2) * gx, z = Math.min(170, H * .28), ty = H - z / 2 - 14, out = [], q = Math.min(u * .82, 88); range(by, i => out.push(thing('b' + i, tx(i), ty, z, 'teddy'))); range(n, i => { const p = i % by, r = Math.floor(i / by), on = i < d.n; if (on && i >= d.n - by && !d.ok) out.push(line('k' + i, xs(i), H * .14 + q * .1, tx(p), ty - z / 2 - 14 - q * 1.1, '#9fd0b2', 6)); out.push(thing('t' + i, on ? tx(p) + (r - (e - 1) / 2) * q * 1.08 : xs(i), on ? ty - z / 2 - q * .56 - 6 : H * .14, q, t)); }); if (d.ok) range(by, i => out.push(ring('r' + i, tx(i), ty - z / 2 - q * .56 - 6, Math.max(e, 1.1) * q * 1.12 + 12, q + 16))); return out; } }; });

  add('long', w => { const O = w.objs, L = O.map(x => x[1] * x[3]), hi = L.indexOf(Math.max(...L)), cl = w.who, st = []; if (cl) st.push({ say: `${cl} says they are ${y('the same')}. Both say ${O[0][1]}. But look at the units.`, d: { u: 1, off: 1 } }, { say: `A ${o('paper clip')} is longer than a ${g('cube')}. The units are not the same.`, d: { u: 1, off: 1, c: 1 } }, { say: 'Put the 2 things side by side. Make one end level.', d: { u: 1 } }, { say: `The ${O[hi][0]} goes further. The ${O[hi][0]} is ${a('longer')}. Is ${cl} right? ${a('No')}.` + end('Use the same unit to compare 2 lengths.', `The <b>${O[hi][0]}</b> is <b>longer</b>.`), d: { u: 1, ok: 1 } }); else st.push({ say: `Draw a ${y('long')} worm. It goes a long way.`, d: { k: 1 } }, { say: `Draw a ${o('short')} worm. Start it level.`, d: { k: 2 } }, { say: `Look at the ends. This is one way: ${a('one long, one short')}.` + end('The long one goes further.', 'A <b>long</b> worm and a <b>short</b> worm.'), d: { k: 2, ok: 1 } });
    return { ans: cl ? 'No' : null, eq: d => cl ? `${W('The same length?')}${E.a('No', d)}` : `${W('2 worms:')}${E.a('long, short', d)}`, steps: st, pic(d, X, H) { const mx = Math.max(...L) + 0, s = 780 / mx, out = [], rh = H / 2, h = Math.min(100, H * .16), C = ['#e5484d', '#7fb9e2']; O.forEach((x, i) => { if (d.k && i >= d.k) return; const x0 = 90 + (d.off && i ? 70 : 0), yy = rh * i + rh * (x[2] ? .3 : .45), l = L[i] * s; out.push({ id: 'o' + i, x: x0, y: yy, in: d.k ? 'draw' : 'fade', g: /worm/.test(x[0]) ? `<path d="M${h * .4} 0${range(Math.round(L[i]), k => `q${s * .25} ${-h * .6} ${s * .5} 0q${s * .25} ${h * .6} ${s * .5} 0`).join('').replace(/t/g, 't')}" fill="none" stroke="${i ? '#e58ab5' : '#6bbf59'}" stroke-width="${h * .42}" stroke-linecap="round" stroke-linejoin="round"/>` : `<rect x="0" y="${-h / 2}" width="${l}" height="${h}" rx="14" fill="${C[i]}" stroke="${INK}" stroke-width="4"/><g transform="translate(${l / 2} 0)">${txt(x[0], 46)}</g>` }); if (x[2]) range(x[1], k => { const u = x[3] * s, xx = x0 + (k + .5) * u; out.push(/clip/.test(x[2]) ? { id: `u${i}_${k}`, x: xx, y: yy + h * .95, g: `<rect x="${-u * .47}" y="${-h * .26}" width="${u * .94}" height="${h * .52}" rx="${h * .26}" fill="#fff" stroke="#6b7a88" stroke-width="10"/>${txt(k + 1, 42)}`, in: 'pop' } : { id: `u${i}_${k}`, x: xx, y: yy + h * .55 + u * .5, g: cubeG(u * .96, 'y') + txt(k + 1, 42), in: 'pop' }); }); if (d.c && x[2]) out.push(ring('c' + i, x0 + x[3] * s / 2, yy + (/clip/.test(x[2]) ? h * .95 : h * .55 + x[3] * s / 2), x[3] * s + 10, /clip/.test(x[2]) ? h * .8 : x[3] * s + 10, i ? GREEN : '#e0701a')); });
      if (!d.off) out.push(line('l0', 90, 14, 90, H - 14, GREY, 5, 1)); if (d.ok) { const lo = 1 - hi; out.push(line('l1', 90 + L[lo] * s + (d.k ? h * .4 : 0), 14, 90 + L[lo] * s + (d.k ? h * .4 : 0), H - 14, BLUE, 6, 1)); if (d.k) out.push(T('a', 800, rh * .45 + h, 'long', 60, BLUE), T('b', 90 + L[1] * s + 170, rh * 1.45, 'short', 60, BLUE)); else out.push(ring('r', 90 + L[hi] * s / 2, rh * hi + rh * .3, L[hi] * s + 20, h + 20)); } return out; } }; });
})();
