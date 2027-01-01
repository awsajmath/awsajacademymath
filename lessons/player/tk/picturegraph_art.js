/* Picture graph: the drawings (tools audit 18 Dec; Tim approved the mockup "Build it as shown"). Approved mockup:
   mockups/picturegraph_mock.html (panels A, B, B2, C, D, E, F), 39-picturegraph-rebuild-before-after.png. The mockup's draw
   functions are here as they were: big round clip-art pictures that match the problem (a QR coin, a basketball, a child's
   face, a book, a pear, an apple, a star sticker, a shell; a plain blue circle when nothing matches), each a flat fill with
   one shade (a crescent bottom-right), a white shine and a thick dark outline; a part picture is a pie piece that grows
   clockwise from 6 o'clock (a quarter is the bottom-left piece, a half the left half, three quarters left and top-right)
   with a light dashed outline for the rest; the key box ("Key: [picture] = 10 riyals", and a part: "[half] = 5"); the graph
   card (row bands, the line after the labels); hop arcs with number chips along a row; total boxes; a line of equation
   boxes; an orange bracket; chips; a readout; the hint pill; the tick; the hand.
   window.AwsajPicArt is used by tk/picturegraph.js. Every draw function returns an SVG string; clip ids come from a counter
   that restarts with each picture (A.ids()), so the same picture draws the same text. */
(function () {
  'use strict';
  const OL = '#2B211B', LW = 5;
  const C = { ink: '#1A1614', mut: '#6B6158', bl: '#1857b8', bk: '#0D47A1', o: '#FFD8B5', oe: '#E07A1F', g: '#CDEEDB', ge: '#1E8A4C',
    gnd: '#1E8A4C', ord: '#C8620F', paper: '#F6F3EC', hint: '#FFF4DC', hinte: '#E8D2A8', hintt: '#5A3D00', key: '#FFF8E1', keye: '#D4A514', keyt: '#5A3D00',
    glow: '#7ED69B', glowB: '#8EC1FF', band: '#FAF7F1', card: '#E5DED1', slot: '#C9BEAF' };
  const DEG = Math.PI / 180;
  let _u = 0, _p = 'p';
  const ids = p => { _u = 0; _p = p || 'p'; };
  const uid = k => `${_p}${k}${++_u}`;
  const f2 = n => +(+n).toFixed(2);
  const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const G = (x, y, s, inner, rot = 0) => `<g transform="translate(${f2(x)} ${f2(y)})${rot ? ` rotate(${rot})` : ''} scale(${s})">${inner}</g>`;
  const SK = (s, w = LW, c = OL) => `stroke="${c}" stroke-width="${f2(w / s)}" stroke-linejoin="round" stroke-linecap="round"`;
  const RR = (x, y, w, h, r) => `M${f2(x + r)} ${f2(y)}H${f2(x + w - r)}A${r} ${r} 0 0 1 ${f2(x + w)} ${f2(y + r)}V${f2(y + h - r)}A${r} ${r} 0 0 1 ${f2(x + w - r)} ${f2(y + h)}H${f2(x + r)}A${r} ${r} 0 0 1 ${f2(x)} ${f2(y + h - r)}V${f2(y + r)}A${r} ${r} 0 0 1 ${f2(x + r)} ${f2(y)}Z`;
  const TX = (x, y, t, { c = C.ink, sz = 22, w = 800, a = 'middle', halo = false } = {}) => `<text class="pg-t" x="${f2(x)}" y="${f2(y)}" text-anchor="${a}" dominant-baseline="central" font-size="${f2(sz)}" font-weight="${w}" fill="${c}"${halo ? ` stroke="${halo === true ? C.paper : halo}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"` : ''}>${esc(t)}</text>`;
  // the width of a text (Lexend, weight 800) in drawing units
  const wOf = (t, sz) => [...String(t)].reduce((a, ch) => a + (/[ .,:]/.test(ch) ? 0.3 : /[0-9]/.test(ch) ? 0.62 : /[A-Z]/.test(ch) ? 0.7 : /[mw]/.test(ch) ? 0.88 : /[il]/.test(ch) ? 0.3 : /[=+<>−]/.test(ch) ? 0.62 : 0.56), 0) * sz;

  /* ---------- the pictures ---------- */
  // a pie piece of a circle: fraction f, growing clockwise from 6 o'clock
  function sector(r, f) {
    if (f >= 0.999) return `M${f2(-r)} 0A${f2(r)} ${f2(r)} 0 1 1 ${f2(r)} 0A${f2(r)} ${f2(r)} 0 1 1 ${f2(-r)} 0Z`;
    const a0 = 90 * DEG, a1 = (90 + 360 * f) * DEG, large = f > 0.5 ? 1 : 0;
    return `M0 0L${f2(r * Math.cos(a0))} ${f2(r * Math.sin(a0))}A${f2(r)} ${f2(r)} 0 ${large} 1 ${f2(r * Math.cos(a1))} ${f2(r * Math.sin(a1))}Z`;
  }
  // a flat fill and one shade (a crescent bottom-right), in a circle of radius r at 0, 0
  function ball(r, f, d) { const id = uid('b'); return `<circle r="${f2(r)}" fill="${d}"/><clipPath id="${id}"><circle r="${f2(r)}"/></clipPath><g clip-path="url(#${id})"><circle cx="${f2(-r * 0.13)}" cy="${f2(-r * 0.13)}" r="${f2(r)}" fill="${f}"/></g>`; }
  const shine = r => { const a = 205 * DEG, b = 250 * DEG, R = r * 0.74; return `<path d="M${f2(R * Math.cos(a))} ${f2(R * Math.sin(a))}A${f2(R)} ${f2(R)} 0 0 1 ${f2(R * Math.cos(b))} ${f2(R * Math.sin(b))}" fill="none" stroke="#fff" stroke-width="${f2(r * 0.13)}" stroke-linecap="round" opacity=".95"/><circle cx="${f2(R * Math.cos(265 * DEG) + r * 0.16)}" cy="${f2(R * Math.sin(265 * DEG) + 2)}" r="${f2(r * 0.065)}" fill="#fff"/>`; };
  const ln = (r, k = 0.075) => `stroke="${OL}" stroke-width="${f2(Math.max(1.6, r * k))}" stroke-linejoin="round" stroke-linecap="round"`;
  const ART = {
    coin: r => ball(r, '#FFD23F', '#F0A50C') + `<circle r="${f2(r * 0.7)}" fill="none" stroke="#E39B0B" stroke-width="${f2(r * 0.09)}"/>`
      + `<text x="0" y="${f2(r * 0.04)}" text-anchor="middle" dominant-baseline="central" font-size="${f2(r * 0.6)}" font-weight="900" fill="#9A5B00" font-family="Lexend,Andika,sans-serif">QR</text>` + shine(r),
    ball: r => { const s = f2(r * 0.085); return ball(r, '#FF8A3D', '#E0661A') + `<path d="M0 ${f2(-r)}V${f2(r)}M${f2(-r)} 0H${f2(r)}M${f2(-r * 0.66)} ${f2(-r * 0.76)}Q${f2(-r * 0.2)} 0 ${f2(-r * 0.66)} ${f2(r * 0.76)}M${f2(r * 0.66)} ${f2(-r * 0.76)}Q${f2(r * 0.2)} 0 ${f2(r * 0.66)} ${f2(r * 0.76)}" fill="none" stroke="#3A2414" stroke-width="${s}" stroke-linecap="round"/>` + shine(r); },
    kid: r => { const k = r / 30; return ball(r, '#FFD7B5', '#EFB287')
      + `<path d="M${f2(-r - 2)} ${f2(-2 * k)}Q${f2(-27 * k)} ${f2(-34 * k)} 0 ${f2(-33 * k)}Q${f2(27 * k)} ${f2(-34 * k)} ${f2(r + 2)} ${f2(-2 * k)}Q${f2(20 * k)} ${f2(-16 * k)} ${f2(8 * k)} ${f2(-14 * k)}Q${f2(2 * k)} ${f2(-22 * k)} ${f2(-6 * k)} ${f2(-13 * k)}Q${f2(-18 * k)} ${f2(-16 * k)} ${f2(-r - 2)} ${f2(-2 * k)}Z" fill="#5A3420"/>`
      + `<path d="M${f2(-14 * k)} ${f2(-27 * k)}Q${f2(-6 * k)} ${f2(-31 * k)} ${f2(2 * k)} ${f2(-30 * k)}" fill="none" stroke="#9B6A4A" stroke-width="${f2(3 * k)}" stroke-linecap="round"/>`
      + `<ellipse cx="${f2(-10 * k)}" cy="${f2(3 * k)}" rx="${f2(3.3 * k)}" ry="${f2(4.3 * k)}" fill="#2B211B"/><ellipse cx="${f2(10 * k)}" cy="${f2(3 * k)}" rx="${f2(3.3 * k)}" ry="${f2(4.3 * k)}" fill="#2B211B"/>`
      + `<circle cx="${f2(-9 * k)}" cy="${f2(1.5 * k)}" r="${f2(1.2 * k)}" fill="#fff"/><circle cx="${f2(11 * k)}" cy="${f2(1.5 * k)}" r="${f2(1.2 * k)}" fill="#fff"/>`
      + `<circle cx="${f2(-17 * k)}" cy="${f2(12 * k)}" r="${f2(4.6 * k)}" fill="#FF8FA3" opacity=".7"/><circle cx="${f2(17 * k)}" cy="${f2(12 * k)}" r="${f2(4.6 * k)}" fill="#FF8FA3" opacity=".7"/>`
      + `<path d="M${f2(-8 * k)} ${f2(12 * k)}Q0 ${f2(20 * k)} ${f2(8 * k)} ${f2(12 * k)}" fill="none" stroke="#2B211B" stroke-width="${f2(2.8 * k)}" stroke-linecap="round"/>`; },
    // a book: a blue disc, an open book on it
    book: r => { const k = r / 30; const L = `M0 ${f2(-11 * k)}Q${f2(-9 * k)} ${f2(-17 * k)} ${f2(-20 * k)} ${f2(-14 * k)}V${f2(12 * k)}Q${f2(-9 * k)} ${f2(9 * k)} 0 ${f2(15 * k)}Z`, R = `M0 ${f2(-11 * k)}Q${f2(9 * k)} ${f2(-17 * k)} ${f2(20 * k)} ${f2(-14 * k)}V${f2(12 * k)}Q${f2(9 * k)} ${f2(9 * k)} 0 ${f2(15 * k)}Z`;
      return ball(r, '#6FB0FF', '#3D85DE') + `<path d="M${f2(-22 * k)} ${f2(-10 * k)}V${f2(16 * k)}Q${f2(-10 * k)} ${f2(13 * k)} 0 ${f2(19 * k)}Q${f2(10 * k)} ${f2(13 * k)} ${f2(22 * k)} ${f2(16 * k)}V${f2(-10 * k)}" fill="#E8524A" ${ln(r)}/>`
        + `<path d="${L}" fill="#fff" ${ln(r)}/><path d="${R}" fill="#FFF6DA" ${ln(r)}/>`
        + `<path d="M${f2(-15 * k)} ${f2(-7 * k)}Q${f2(-9 * k)} ${f2(-9 * k)} ${f2(-4 * k)} ${f2(-5 * k)}M${f2(-15 * k)} ${f2(-1 * k)}Q${f2(-9 * k)} ${f2(-3 * k)} ${f2(-4 * k)} ${f2(1 * k)}M${f2(4 * k)} ${f2(-5 * k)}Q${f2(9 * k)} ${f2(-9 * k)} ${f2(15 * k)} ${f2(-7 * k)}M${f2(4 * k)} ${f2(1 * k)}Q${f2(9 * k)} ${f2(-3 * k)} ${f2(15 * k)} ${f2(-1 * k)}" fill="none" stroke="#9CC4FF" stroke-width="${f2(2.2 * k)}" stroke-linecap="round"/>` + shine(r); },
    // a pear: a pale yellow disc, a green pear with a stem and a leaf
    pear: r => { const k = r / 30; const d = `M0 ${f2(-15 * k)}C${f2(6 * k)} ${f2(-15 * k)} ${f2(7 * k)} ${f2(-8 * k)} ${f2(8 * k)} ${f2(-3 * k)}C${f2(16 * k)} ${f2(2 * k)} ${f2(16 * k)} ${f2(20 * k)} 0 ${f2(20 * k)}C${f2(-16 * k)} ${f2(20 * k)} ${f2(-16 * k)} ${f2(2 * k)} ${f2(-8 * k)} ${f2(-3 * k)}C${f2(-7 * k)} ${f2(-8 * k)} ${f2(-6 * k)} ${f2(-15 * k)} 0 ${f2(-15 * k)}Z`, id = uid('f');
      return ball(r, '#FFF1B8', '#F1D77A') + `<clipPath id="${id}"><path d="${d}"/></clipPath><path d="${d}" fill="#7FBF3A"/><g clip-path="url(#${id})"><path d="${d}" transform="translate(${f2(-3 * k)} ${f2(-3 * k)})" fill="#A8DC5A"/></g><path d="${d}" fill="none" ${ln(r)}/>`
        + `<path d="M0 ${f2(-15 * k)}Q${f2(1 * k)} ${f2(-21 * k)} ${f2(4 * k)} ${f2(-24 * k)}" fill="none" stroke="#7A4A24" stroke-width="${f2(3 * k)}" stroke-linecap="round"/><path d="M${f2(2 * k)} ${f2(-19 * k)}Q${f2(9 * k)} ${f2(-26 * k)} ${f2(15 * k)} ${f2(-20 * k)}Q${f2(8 * k)} ${f2(-15 * k)} ${f2(2 * k)} ${f2(-19 * k)}Z" fill="#4FB548" ${ln(r, 0.05)}/>`
        + `<path d="M${f2(-7 * k)} ${f2(4 * k)}Q${f2(-8 * k)} ${f2(10 * k)} ${f2(-4 * k)} ${f2(13 * k)}" fill="none" stroke="#fff" stroke-width="${f2(2.6 * k)}" stroke-linecap="round" opacity=".9"/>` + shine(r); },
    // an apple: a pale pink disc, a red apple
    apple: r => { const k = r / 30; const d = `M0 ${f2(-9 * k)}C${f2(8 * k)} ${f2(-17 * k)} ${f2(20 * k)} ${f2(-12 * k)} ${f2(19 * k)} ${f2(2 * k)}C${f2(18 * k)} ${f2(15 * k)} ${f2(9 * k)} ${f2(21 * k)} 0 ${f2(17 * k)}C${f2(-9 * k)} ${f2(21 * k)} ${f2(-18 * k)} ${f2(15 * k)} ${f2(-19 * k)} ${f2(2 * k)}C${f2(-20 * k)} ${f2(-12 * k)} ${f2(-8 * k)} ${f2(-17 * k)} 0 ${f2(-9 * k)}Z`, id = uid('f');
      return ball(r, '#FFE3E0', '#F5BDB8') + `<clipPath id="${id}"><path d="${d}"/></clipPath><path d="${d}" fill="#D93A30"/><g clip-path="url(#${id})"><path d="${d}" transform="translate(${f2(-3 * k)} ${f2(-3 * k)})" fill="#FF5D52"/></g><path d="${d}" fill="none" ${ln(r)}/>`
        + `<path d="M0 ${f2(-9 * k)}Q${f2(1 * k)} ${f2(-16 * k)} ${f2(4 * k)} ${f2(-20 * k)}" fill="none" stroke="#7A4A24" stroke-width="${f2(3 * k)}" stroke-linecap="round"/><path d="M${f2(2 * k)} ${f2(-15 * k)}Q${f2(9 * k)} ${f2(-22 * k)} ${f2(15 * k)} ${f2(-16 * k)}Q${f2(8 * k)} ${f2(-11 * k)} ${f2(2 * k)} ${f2(-15 * k)}Z" fill="#4FB548" ${ln(r, 0.05)}/>`
        + `<path d="M${f2(-12 * k)} ${f2(-2 * k)}Q${f2(-13 * k)} ${f2(6 * k)} ${f2(-8 * k)} ${f2(11 * k)}" fill="none" stroke="#fff" stroke-width="${f2(2.6 * k)}" stroke-linecap="round" opacity=".9"/>` + shine(r); },
    // a sticker: a pink round sticker with a yellow star
    sticker: r => { const k = r / 30, pts = []; for (let i = 0; i < 10; i++) { const a = (-90 + i * 36) * DEG, R = (i % 2 ? 8.5 : 19) * k; pts.push([R * Math.cos(a), R * Math.sin(a) + 1.5 * k]); }
      const d = 'M' + pts.map(p => f2(p[0]) + ' ' + f2(p[1])).join('L') + 'Z';
      return ball(r, '#FF8FC8', '#E5609F') + `<circle r="${f2(r * 0.8)}" fill="none" stroke="#fff" stroke-width="${f2(r * 0.06)}" stroke-dasharray="${f2(r * 0.12)} ${f2(r * 0.1)}" opacity=".85"/><path d="${d}" fill="#FFD23F" ${ln(r)}/>` + shine(r); },
    // a shell: a sandy disc, a pink scallop shell with ridges
    shell: r => { const k = r / 30; const d = `M${f2(-4 * k)} ${f2(15 * k)}Q${f2(-21 * k)} ${f2(2 * k)} ${f2(-16 * k)} ${f2(-9 * k)}Q${f2(-9 * k)} ${f2(-19 * k)} 0 ${f2(-19 * k)}Q${f2(9 * k)} ${f2(-19 * k)} ${f2(16 * k)} ${f2(-9 * k)}Q${f2(21 * k)} ${f2(2 * k)} ${f2(4 * k)} ${f2(15 * k)}Z`, id = uid('f');
      let rid = ''; [-12, -6, 0, 6, 12].forEach(x => { rid += `M${f2(x * 0.3 * k)} ${f2(14 * k)}L${f2(x * k)} ${f2((-16 + Math.abs(x) * 0.25) * k)}`; });
      return ball(r, '#FFE9C7', '#F2CF97') + `<clipPath id="${id}"><path d="${d}"/></clipPath><path d="${d}" fill="#F27C66"/><g clip-path="url(#${id})"><path d="${d}" transform="translate(${f2(-3 * k)} ${f2(-3 * k)})" fill="#FFA08C"/></g>`
        + `<path d="${rid}" fill="none" stroke="#C9503B" stroke-width="${f2(2 * k)}" stroke-linecap="round"/><path d="${d}" fill="none" ${ln(r)}/>`
        + `<path d="M${f2(-8 * k)} ${f2(15 * k)}H${f2(8 * k)}L${f2(5 * k)} ${f2(20 * k)}H${f2(-5 * k)}Z" fill="#F27C66" ${ln(r, 0.06)}/>` + shine(r); },
    // a plain circle, in the color of the slide's circles
    dot: r => { let c = ''; try { c = (window.AwsajSlide && (window.AwsajSlide.circles() || {}).c) || ''; } catch (e) { /* blue */ } return (c ? ball(r, c, c) : ball(r, '#5DADF5', '#3A86D6')) + shine(r); },
  };
  const NOUN = { coin: 'coin', ball: 'ball', kid: 'child', book: 'book', pear: 'pear', apple: 'apple', sticker: 'sticker', shell: 'shell', dot: 'circle' };
  // one picture (or part of one) at x, y. f < 1: a pie piece; the rest is a light dashed ghost so it reads as a cut piece
  function icon(type, x, y, r, f = 1, { ghost = true, glow = null, shadow = true } = {}) {
    const id = uid('c'), sp = sector(r, f), w = f2(Math.max(3.2, r * 0.135)), art = ART[type] || ART.dot;
    let o = '';
    if (shadow) o += `<ellipse cx="4" cy="${f2(r + Math.max(3, r * 0.14))}" rx="${f2(r * (f < 0.6 ? 0.5 : 0.8))}" ry="${f2(r * 0.16)}" fill="#3A2A1A" opacity=".12"/>`;
    if (f < 0.999 && ghost) o += `<circle r="${f2(r)}" fill="#fff" fill-opacity=".7" stroke="#B3A797" stroke-width="3" stroke-dasharray="6 6"/>`;
    if (glow) o += `<path d="${sp}" fill="none" stroke="${glow}" stroke-width="${f2(Math.max(9, r * 0.36))}" stroke-linejoin="round" opacity=".6"/>`;
    o += `<clipPath id="${id}"><path d="${sp}"/></clipPath><g clip-path="url(#${id})">${art(r)}</g><path d="${sp}" fill="none" stroke="${OL}" stroke-width="${w}" stroke-linejoin="round"/>`;
    return `<g transform="translate(${f2(x)} ${f2(y)})">${o}</g>`;
  }
  const emptySlot = (x, y, r, { c = C.slot, fill = '#fff', w = 3 } = {}) => `<circle cx="${f2(x)}" cy="${f2(y)}" r="${f2(r)}" fill="${fill}" stroke="${c}" stroke-width="${w}" stroke-dasharray="7 6"/>`;

  /* ---------- the key box: "Key: [picture] = 10 riyals" (and its part pictures: "[half] = 5") ---------- */
  function keyBoxW(items, { sz = 24, ir = 21, label = true } = {}) {
    let w = label ? wOf('Key:', 20) + 8 : 0; items.forEach((it, i) => { if (i) w += 22; w += ir * 2 + 8 + wOf(it.txt, sz); }); return w + 36;
  }
  function keyBox(cx, y, type, items, { h = 62, sz = 24, ir = 21, glow = false, label = true } = {}) {
    const W = keyBoxW(items, { sz, ir, label });
    let x = cx - W / 2 + 18, o = '';
    if (glow) o += `<path d="${RR(cx - W / 2 - 6, y - 6, W + 12, h + 12, 20)}" fill="none" stroke="#FFD34D" stroke-width="10" opacity=".75"/>`;
    o += `<path d="${RR(cx - W / 2, y, W, h, 16)}" fill="${C.key}" stroke="${C.keye}" stroke-width="3.5"/>`;
    if (label) { o += TX(x, y + h / 2 + 1, 'Key:', { sz: 20, a: 'start', c: C.keyt, w: 700 }); x += wOf('Key:', 20) + 8; }
    items.forEach((it, i) => {
      if (i) { o += `<line x1="${f2(x + 11)}" y1="${f2(y + 14)}" x2="${f2(x + 11)}" y2="${f2(y + h - 14)}" stroke="#E8D2A8" stroke-width="3"/>`; x += 22; }
      o += icon(type, x + ir + 2, y + h / 2, ir, it.f, { shadow: false }); x += ir * 2 + 8;
      o += TX(x, y + h / 2 + 1, it.txt, { sz, a: 'start', c: C.ink, w: 800 }); x += wOf(it.txt, sz);
    });
    return o;
  }

  /* ---------- the graph card: row bands, the line after the labels ---------- */
  function graphCard(x0, y0, x1, y1, axisX, rowYs, pitch, { hi = -1 } = {}) {
    let o = `<path d="${RR(x0, y0, x1 - x0, y1 - y0, 16)}" fill="#fff" stroke="${C.card}" stroke-width="3"/>`;
    rowYs.forEach((y, i) => {
      const t = Math.max(y0 + 3, y - pitch / 2), bt = Math.min(y1 - 3, y + pitch / 2);
      if (i === hi) o += `<rect x="${f2(x0 + 3)}" y="${f2(t)}" width="${f2(x1 - x0 - 6)}" height="${f2(bt - t)}" fill="#EEF4FF"/>`;
      else if (i % 2 === 1) o += `<rect x="${f2(x0 + 3)}" y="${f2(t)}" width="${f2(x1 - x0 - 6)}" height="${f2(bt - t)}" fill="${C.band}"/>`;
    });
    o += `<line x1="${f2(axisX)}" y1="${f2(y0 + 10)}" x2="${f2(axisX)}" y2="${f2(y1 - 10)}" stroke="${C.ink}" stroke-width="4" stroke-linecap="round"/>`;
    return o;
  }
  // a row label (and under it a smaller line: the number from the table)
  const rowLab = (x, y, t, { sz = 26, dim = false, sub = null, subC = C.mut, subSz = 19 } = {}) => `<g${dim ? ' opacity=".35"' : ''}>` + (sub ? TX(x, y - sz * 0.48, t, { sz, a: 'start' }) + TX(x, y + subSz * 0.85, sub, { sz: subSz, a: 'start', c: subC, w: 800 }) : TX(x, y + 1, t, { sz, a: 'start' })) + '</g>';

  /* ---------- hops along a row: an arc from the line to each landing, a number chip over each landing ---------- */
  function hopArcs(xs, y, { c = '#3B322A', startX = null } = {}) {
    let o = '', prev = startX == null ? xs[0] - 40 : startX;
    xs.forEach(x => {
      const mid = (prev + x) / 2, top = y - Math.min(26, Math.abs(x - prev) * 0.4) - 4;
      o += `<path d="M${f2(prev + 5)} ${f2(y)}Q${f2(mid)} ${f2(top - 14)} ${f2(x - 5)} ${f2(y)}" fill="none" stroke="${c}" stroke-width="3.5" stroke-linecap="round"/><path d="${window.AwsajTK.util.jumpHead(prev + 5, y, mid, top - 14, x - 5, y, 3)}" fill="${c}" stroke="${c}" stroke-width="2" stroke-linejoin="round"/>`;
      prev = x;
    });
    return o;
  }
  function hopChip(x, cy, L, { c = '#3B322A', sz = 19, last = false } = {}) {
    const w = Math.max(sz * 1.75, wOf(L, sz) + 16), h = Math.max(24, sz * 1.55);
    return `<path d="${RR(x - w / 2, cy - h / 2, w, h, h / 2)}" fill="#fff" stroke="${c}" stroke-width="${last ? 3.5 : 2.5}"/>` + TX(x, cy + 1, L, { sz, c, w: 800 });
  }
  /* a total box at the end of a row: blue (the answer), orange or green (parts) */
  const BOX = { a: ['#fff', C.bl, C.bl], o: [C.o, C.oe, C.ink], g: [C.g, C.ge, C.ink], n: ['#fff', '#9C9085', C.ink] };
  function totBox(x, y, t, k = 'a', { sz = 24, h = 40 } = {}) {
    const st = BOX[k] || BOX.a, w = Math.max(46, wOf(t, sz) + 20);
    return `<path d="${RR(x - w / 2, y - h / 2, w, h, 11)}" fill="${st[0]}" stroke="${st[1]}" stroke-width="3.5"/>` + TX(x, y + 1, t, { sz, c: st[2] });
  }
  /* a line of boxes: [{ t, k: 'o' | 'g' | 'a' | '' }] */
  function eqLineW(parts, sz) { return parts.reduce((s, p) => s + (p.k ? wOf(p.t, sz) + 22 : wOf(p.t, sz) + 6), 0) + 8 * (parts.length - 1); }
  function eqLine(cx, y, parts, { sz = 28 } = {}) {
    const W = eqLineW(parts, sz); let x = cx - W / 2, o = '';
    parts.forEach(p => {
      const w = p.k ? wOf(p.t, sz) + 22 : wOf(p.t, sz) + 6, m = x + w / 2, st = BOX[p.k];
      if (st) o += `<path d="${RR(x, y - sz * 0.82, w, sz * 1.64, 12)}" fill="${st[0]}" stroke="${st[1]}" stroke-width="3.5"/>`;
      o += TX(m, y + 1, p.t, { sz, c: st ? st[2] : C.ink }); x += w + 8;
    });
    return o;
  }
  /* a chip label */
  function chip(x, y, txt, fill, edge, { w = 0, sz = 21, c = C.ink, h = 38 } = {}) {
    const ww = w || wOf(txt, sz) + 26;
    return `<path d="${RR(x - ww / 2, y - h / 2, ww, h, h / 2)}" fill="${fill}" stroke="${edge}" stroke-width="3"/>` + TX(x, y + 1, txt, { sz, c });
  }
  /* an orange bracket under a span, with its chip ("7 more") */
  function bracket(xa, xb, y, txt, { sz = 21 } = {}) {
    const d = `M${f2(xa)} ${f2(y - 8)}V${f2(y)}H${f2(xb)}V${f2(y - 8)}`;
    return `<path d="${d}" fill="none" stroke="${C.paper}" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/><path d="${d}" fill="none" stroke="${C.oe}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>` + chip((xa + xb) / 2, y + 22, txt, C.o, C.oe, { sz, h: 36 });
  }
  /* the readout (the answer, blue) */
  function readout(x, y, txt, { c = C.bl, w = 0, h = 54, sz = 30 } = {}) {
    const ww = w || Math.max(92, wOf(txt, sz) + 40);
    return `<path d="${RR(x - ww / 2, y - h / 2, ww, h, 14)}" fill="#fff" stroke="${c}" stroke-width="4"/>` + TX(x, y + 1, txt, { c, sz });
  }
  const pill = (cx, y, w, t, sz = 17) => `<path d="${RR(cx - w / 2, y - 22, w, 44, 22)}" fill="${C.hint}" stroke="${C.hinte}" stroke-width="3"/>` + TX(cx, y, t, { sz, c: C.hintt, w: 700 });
  const tick = (x, y, r = 22) => `<circle cx="${f2(x)}" cy="${f2(y)}" r="${r}" fill="${C.gnd}" stroke="#fff" stroke-width="5"/><path d="M${f2(x - r * 0.45)} ${f2(y + r * 0.02)}L${f2(x - r * 0.1)} ${f2(y + r * 0.36)}L${f2(x + r * 0.48)} ${f2(y - r * 0.34)}" fill="none" stroke="#fff" stroke-width="${f2(r * 0.26)}" stroke-linecap="round" stroke-linejoin="round"/>`;
  /* the hand (where to touch) */
  function hand(x, y, s = 1, rot = 0, { skin = '#FFDDBF', skinD = '#F2C29C', line = OL, cuff = '#F6B26B', shine: sh = '#fff' } = {}) {
    const K = (w = LW) => SK(s, w, line);
    const hd = 'M-11 11A11 11 0 0 1 11 11V48C11 38 29 36 30 47C30 40 45 40 46 51C46 46 57 48 57 58V88Q55 106 38 108H6Q-9 106 -11 94V88Q-30 86 -36 68Q-40 54 -29 54Q-20 55 -11 66Z';
    const id = uid('h');
    let o = `<path d="${RR(-10, 104, 60, 18, 5)}" fill="${cuff}" ${K(4)}/>`;
    o += `<clipPath id="${id}"><path d="${hd}"/></clipPath><path d="${hd}" fill="${skin}"/><g clip-path="url(#${id})"><path d="M30 60Q44 58 60 62V112H30Z" fill="${skinD}"/></g><path d="${hd}" fill="none" ${K()}/>`;
    o += `<path d="M11 48V66M30 47V62M46 51V63M-11 66Q-4 74 2 86" fill="none" ${K(3)}/>`;
    o += `<path d="M-5 16Q-4 9 2 8" fill="none" stroke="${sh}" stroke-width="${f2(3.2 / s)}" stroke-linecap="round"/>`;
    return G(x, y, s, o, rot);
  }

  window.AwsajPicArt = {
    C, OL, LW, ids, uid, f2, esc, G, SK, RR, TX, wOf, ART, NOUN, sector, icon, emptySlot, keyBox, keyBoxW, graphCard, rowLab,
    hopArcs, hopChip, totBox, eqLine, eqLineW, chip, bracket, readout, pill, tick, hand,
  };
})();
