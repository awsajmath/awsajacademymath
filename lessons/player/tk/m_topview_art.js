/* Side and top view: the drawings (tools audit 18 Dec, round 2: Tim "the drawings need to be better"). Approved mockup:
   mockups/topview_mock2.html (panels A-F). The mockup's draw* functions are here as they were (table, plate, ball, teddy, log,
   eye, house / palm / tree / school from above, girl, hay, sheep, the pointing hand, arrows); every other thing the lessons
   name is drawn in the same style: one dark outline (#2B211B, 4.5 px at any size), flat colours, one shade and one highlight.
   window.AwsajTVArt = { side(kind, x, y, h), top(kind, x, y, size), has(kind), ... } is used by tk/m_topview.js.
   side(): (x, y) = the middle of the ground under the thing, h = its height in px (or the natural size times s with sideS).
   top():  (x, y) = the middle of the thing seen from above, size = the side of the square it fills. */
(function () {
  'use strict';
  const OL = '#2B211B', LW = 4.5, INK = '#1A1614', BL = '#1565C0';
  const OR = '#F6B26B', GN = '#93C47D';
  let _uid = 0; const uid = p => `tv${p}${++_uid}`;
  const f2 = n => +(+n).toFixed(2);
  const G = (x, y, s, inner, rot = 0) => `<g transform="translate(${f2(x)} ${f2(y)})${rot ? ` rotate(${rot})` : ''} scale(${f2(s)})">${inner}</g>`;
  const SK = (s, w = LW, c = OL) => `stroke="${c}" stroke-width="${f2(w / s)}" stroke-linejoin="round" stroke-linecap="round"`;
  const C = (cx, cy, r) => `M${f2(cx - r)} ${f2(cy)}a${r} ${r} 0 1 0 ${f2(2 * r)} 0a${r} ${r} 0 1 0 ${f2(-2 * r)} 0Z`;
  const E = (cx, cy, rx, ry) => `M${f2(cx - rx)} ${f2(cy)}a${rx} ${ry} 0 1 0 ${f2(2 * rx)} 0a${rx} ${ry} 0 1 0 ${f2(-2 * rx)} 0Z`;
  const RR = (x, y, w, h, r) => `M${x + r} ${y}H${x + w - r}A${r} ${r} 0 0 1 ${x + w} ${y + r}V${y + h - r}A${r} ${r} 0 0 1 ${x + w - r} ${y + h}H${x + r}A${r} ${r} 0 0 1 ${x} ${y + h - r}V${y + r}A${r} ${r} 0 0 1 ${x + r} ${y}Z`;
  // a bumpy "cloud" outline round an ellipse (tree crowns, wool)
  function cloud(cx, cy, rx, ry, n, k = 0.62, rot = -90) {
    const p = []; for (let i = 0; i <= n; i++) { const a = (rot + i * 360 / n) * Math.PI / 180; p.push([cx + rx * Math.cos(a), cy + ry * Math.sin(a)]); }
    let d = `M${f2(p[0][0])} ${f2(p[0][1])}`;
    for (let i = 1; i <= n; i++) { const [x0, y0] = p[i - 1], [x1, y1] = p[i], r = Math.hypot(x1 - x0, y1 - y0) * k; d += `A${f2(r)} ${f2(r)} 0 0 1 ${f2(x1)} ${f2(y1)}`; }
    return d + 'Z';
  }
  // a filled shape, its inner art (shade, highlight, texture) clipped to it, the outline on top
  function shaded(d, fill, inner, s, w = LW) { const id = uid('k'); return `<clipPath id="${id}"><path d="${d}"/></clipPath><path d="${d}" fill="${fill}"/><g clip-path="url(#${id})">${inner}</g><path d="${d}" fill="none" ${SK(s, w)}/>`; }
  const P = (d, fill, extra = '') => `<path d="${d}" fill="${fill}" ${extra}/>`;
  const shadow = (cx, cy, rx, ry, o = 0.13) => `<ellipse cx="${f2(cx)}" cy="${f2(cy)}" rx="${f2(rx)}" ry="${f2(ry)}" fill="#3A2A1A" opacity="${o}"/>`;
  // a thick stroke with an outline (tails, trunks, poles): the dark one LW wider each side
  const rope = (d, w, c, s, cap = 'round') => `<path d="${d}" fill="none" stroke="${OL}" stroke-width="${f2(w + 2 * LW / s)}" stroke-linecap="${cap}" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${c}" stroke-width="${f2(w)}" stroke-linecap="${cap}" stroke-linejoin="round"/>`;
  const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  // bold text with a white halo, so it reads on any picture
  const TX = (x, y, t, { c = INK, sz = 22, w = 700, a = 'middle', halo = false, id = '' } = {}) => `<text${id ? ` data-id="${id}"` : ''} x="${f2(x)}" y="${f2(y)}" text-anchor="${a}" dominant-baseline="central" font-size="${sz}" font-weight="${w}" fill="${c}" font-family="Lexend,Andika,sans-serif" pointer-events="none"${halo ? ` stroke="#fff" stroke-width="${halo === true ? 7 : halo}" stroke-linejoin="round" paint-order="stroke"` : ''}>${esc(t)}</text>`;

  /* an arrow with a proper head (on the curve's end tangent). bend > 0 curves to the left of travel. */
  function drawArrow(x1, y1, x2, y2, { c = BL, w = 6, bend = 0, head = 22, dash = '', halo = true, cls = '' } = {}) {
    const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy) || 1, nx = dy / L, ny = -dx / L;
    const cx = (x1 + x2) / 2 + nx * bend, cy = (y1 + y2) / 2 + ny * bend;
    let ux = x2 - cx, uy = y2 - cy; const ul = Math.hypot(ux, uy) || 1; ux /= ul; uy /= ul;
    const bx = x2 - ux * head, by = y2 - uy * head, px = -uy, py = ux, hw = head * 0.62;
    const ex = x2 - ux * head * 0.6, ey = y2 - uy * head * 0.6;
    const d = `M${f2(x1)} ${f2(y1)}Q${f2(cx)} ${f2(cy)} ${f2(ex)} ${f2(ey)}`;
    const h = `M${f2(x2)} ${f2(y2)}L${f2(bx + px * hw)} ${f2(by + py * hw)}L${f2(bx - px * hw)} ${f2(by - py * hw)}Z`;
    let o = '';
    if (halo) o += `<path d="${d}" fill="none" stroke="#fff" stroke-width="${w + 7}" stroke-linecap="round"/><path d="${h}" fill="#fff" stroke="#fff" stroke-width="8" stroke-linejoin="round"/>`;
    o += `<path class="${cls ? cls + '-l' : ''}" d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"${dash ? ` stroke-dasharray="${dash}"` : ''}/>`;
    o += `<path class="${cls ? cls + '-h' : ''}" d="${h}" fill="${c}" stroke="${c}" stroke-width="3" stroke-linejoin="round"/>`;
    return o;
  }
  /* a fat block arrow pointing right, (x, y) = the tail's middle */
  function drawBlockArrow(x, y, len = 80, c = INK) {
    const t = 13, hh = 28, hl = 34;
    return `<path d="M${x} ${y - t}H${x + len - hl}V${y - hh}L${x + len} ${y}L${x + len - hl} ${y + hh}V${y + t}H${x}Z" fill="${c}" stroke="${c}" stroke-width="4" stroke-linejoin="round"/>`;
  }

  /* ================================================================ the mockup's drawings (as they were) */
  /* TABLE. side: (x, y) = the floor under the front legs; top: (x, y) = the middle of the top. W = 340 at s = 1, 180 tall */
  function drawTable(x, y, s = 1, view = 'side') {
    const top = '#EDBB80', topL = '#F8D9AE', edge = '#CF8F53', edgeD = '#B0723A', leg = '#CF8F53', legD = '#A9692F', back = '#9C6230', grain = '#D9A066';
    if (view === 'top') {
      const W = 328, D = 196, d = RR(-W / 2, -D / 2, W, D, 18);
      let inn = `<path d="${RR(-W / 2 + 14, -D / 2 + 14, W - 28, D - 28, 10)}" fill="none" stroke="${topL}" stroke-width="${f2(5 / s)}"/>`;
      inn += `<path d="M${-W / 2} ${D / 2 - 12}H${W / 2}V${D / 2}H${-W / 2}Z" fill="${edge}" opacity=".55"/>`;
      [[-58, -120, 8], [-22, -60, -7], [24, -140, 6], [60, -30, -8]].forEach(([yy, x0, b]) => inn += `<path d="M${x0} ${yy}q45 ${b} 90 0t90 0" fill="none" stroke="${grain}" stroke-width="${f2(3.2 / s)}" stroke-linecap="round"/>`);
      return G(x, y, s, `<path d="${RR(-W / 2 + 9, -D / 2 + 11, W, D, 18)}" fill="#3A2A1A" opacity=".14"/>` + shaded(d, top, inn, s));
    }
    const legP = (cx, yTop, yBot, wt, wb) => `M${cx - wt / 2} ${yTop}L${cx - wb / 2} ${yBot - 5}Q${cx - wb / 2} ${yBot} ${cx - wb / 2 + 5} ${yBot}H${cx + wb / 2 - 5}Q${cx + wb / 2} ${yBot} ${cx + wb / 2} ${yBot - 5}L${cx + wt / 2} ${yTop}Z`;
    let o = shadow(0, -14, 186, 20, 0.12);
    [-104, 104].forEach(cx => o += shaded(legP(cx, -150, -28, 22, 18), back, '', s));
    o += shaded('M-140 -132H140V-112H-140Z', legD, `<path d="M-140 -132H140V-126H-140Z" fill="#8C5526" opacity=".5"/>`, s);
    [-130, 130].forEach(cx => o += shaded(legP(cx, -132, 0, 28, 21), leg, `<path d="M${cx + 4} -140V4H${cx + 20}V-140Z" fill="${edgeD}"/><path d="M${cx - 8} -124V-10" stroke="#E6AE74" stroke-width="${f2(3.5 / s)}" stroke-linecap="round"/>`, s));
    const tf = 'M-166 -152H166L141 -180H-141Z';
    o += shaded(tf, top, `<path d="M-150 -157H150" stroke="${topL}" stroke-width="${f2(4 / s)}" stroke-linecap="round"/><path d="M-96 -170q40 -4 80 0t80 0M-40 -163q36 3 72 0t70 0" fill="none" stroke="${grain}" stroke-width="${f2(3 / s)}" stroke-linecap="round"/>`, s);
    o += shaded(RR(-170, -154, 340, 26, 7), edge, `<path d="M-170 -138H170V-120H-170Z" fill="${edgeD}"/><path d="M-160 -148H160" stroke="#E6AE74" stroke-width="${f2(3.5 / s)}" stroke-linecap="round"/>`, s);
    return G(x, y, s, o);
  }
  /* PLATE. top: (x, y) = middle, r = 46; side: (x, y) = where it sits */
  function drawPlate(x, y, s = 1, view = 'top') {
    if (view === 'top') return G(x, y, s, `<circle cx="5" cy="6" r="46" fill="#3A2A1A" opacity=".16"/>` +
      shaded(C(0, 0, 46), '#FFFFFF', `<path d="${C(9, 10, 46)}" fill="#E9E4DA"/><path d="${C(-2, -2, 45)}" fill="#FFFFFF"/>`, s) +
      `<circle r="35" fill="none" stroke="${OR}" stroke-width="${f2(4 / s)}"/>` +
      shaded(C(0, 0, 26), '#EEF3F8', `<path d="${C(-6, -7, 26)}" fill="#E1E9F2"/>`, s, 3) +
      `<path d="M-36 -24A43 43 0 0 1 -18 -38" fill="none" stroke="#F4F1EA" stroke-width="${f2(3 / s)}" stroke-linecap="round"/>`);
    return G(x, y, s,
      shaded('M-48 -7Q-44 2 -28 3H28Q44 2 48 -7Z', '#ECE7DE', '', s) +
      shaded(E(0, -7, 48, 9), '#FFFFFF', `<path d="${E(0, -7, 38, 5.5)}" fill="none" stroke="${OR}" stroke-width="${f2(3.5 / s)}"/>`, s) +
      P(E(0, -6.5, 25, 3.6), '#E4EBF3'));
  }
  /* BALL. (cx, cy) = middle, r = radius */
  function drawBall(cx, cy, r = 36) {
    const s = r / 36;
    const inn = `<path d="M-44 -4Q0 26 44 -4L44 9Q0 40 -44 9Z" fill="#FFD34D" stroke="${OL}" stroke-width="${f2(3 / s)}"/>` +
      `<path d="${C(0, 0, 36)}${C(-5, -6, 34)}" fill="#5A1015" opacity=".22" fill-rule="evenodd"/>`;
    return G(cx, cy, s, shaded(C(0, 0, 36), '#F2C300', inn.replace('#FFD34D', '#FFE88A').replace('#5A1015', '#5A4A00'), s) +
      `<ellipse cx="-13" cy="-17" rx="11" ry="6.5" transform="rotate(-35 -13 -17)" fill="#fff" opacity=".92"/><circle cx="-25" cy="-3" r="3.2" fill="#fff" opacity=".9"/>`);
  }
  /* TEDDY BEAR sitting, facing us. (x, y) = bottom middle, ~222 tall */
  function drawTeddy(x, y, s = 1) {
    const fur = '#C98A4B', furD = '#A56A32', lt = '#F3D6A9';
    const sh = (d, dx, dy) => `<path d="${d}" fill="${furD}"/><g transform="translate(${-dx} ${-dy})"><path d="${d}" fill="${fur}"/></g>`;
    let o = shadow(0, -6, 92, 13, 0.14);
    const body = E(0, -70, 60, 62);
    o += shaded(body, fur, sh(body, 7, 6) + P(E(-2, -64, 35, 40), lt), s);
    [-40, 40].forEach(cx => { const d = E(cx, -24, 31, 25); o += shaded(d, fur, `<path d="${E(cx + 6, -20, 31, 25)}" fill="${furD}"/><path d="${E(cx, -25, 29, 23)}" fill="${fur}"/>`, s) + P(E(cx, -21, 16, 12), lt) + [-11, 0, 11].map(t => P(C(cx + t, -38, 4.6), lt)).join(''); });
    [[-1, 18], [1, -18]].forEach(([sd, rot]) => { const cx = sd * 56, cy = -80; o += `<g transform="rotate(${rot} ${cx} ${cy})">` + shaded(E(cx, cy, 19, 37), fur, `<path d="${E(cx + sd * 7, cy + 4, 19, 37)}" fill="${furD}"/><path d="${E(cx, cy, 17, 35)}" fill="${fur}"/>` + P(E(cx, cy + 25, 11, 9), lt), s) + `</g>`; });
    [-41, 41].forEach(cx => o += shaded(C(cx, -200, 21), fur, `<path d="${C(cx + 4, -197, 21)}" fill="${furD}"/><path d="${C(cx - 1, -201, 20)}" fill="${fur}"/>`, s) + P(C(cx, -199, 11), lt));
    const head = C(0, -160, 53);
    o += shaded(head, fur, sh(head, 7, 7), s);
    o += `<path d="M0 -108L-22 -120Q-27 -108 -22 -96Z M0 -108L22 -120Q27 -108 22 -96Z" fill="#E5484D" ${SK(s, 3.5)}/><path d="${C(0, -108, 6.5)}" fill="#C0333A" ${SK(s, 3.5)}/>`;
    o += P(E(-36, -147, 9, 5.5), '#EE8E86', 'opacity=".6"') + P(E(36, -147, 9, 5.5), '#EE8E86', 'opacity=".6"');
    o += shaded(E(0, -139, 26, 20), lt, '', s, 3.5);
    o += `<path d="M-10 -148Q0 -154 10 -148Q7 -139 0 -138Q-7 -139 -10 -148Z" fill="${OL}"/><ellipse cx="-3" cy="-148" rx="3" ry="1.8" fill="#fff" opacity=".8"/>`;
    o += `<path d="M0 -138V-131M-9 -129Q-4 -124 0 -131Q4 -124 9 -129" fill="none" ${SK(s, 3.2)}/>`;
    [-20, 20].forEach(cx => o += P(E(cx, -169, 6.5, 7.5), OL) + P(C(cx - 2, -172, 2.4), '#fff'));
    return G(x, y, s, o);
  }
  /* LOG lying down, the cut end to the right. (x, y) = bottom middle. 400 x 112 at s = 1 */
  function drawLog(x, y, s = 1, twig = true) {
    const bark = '#8E5B2E', barkD = '#6E431F', barkL = '#A8723F', line = '#57351A';
    const body = 'M-200 -112H200V0H-200A26 56 0 0 1 -200 -112Z';
    let inn = `<path d="M-240 -28H240V0H-240Z" fill="${barkD}"/><path d="M-240 -112H240V-98H-240Z" fill="${barkL}"/>`;
    inn += [[-196, -88, 70], [-110, -92, 90], [10, -86, 80], [110, -90, 70], [-170, -60, 60], [-70, -56, 110], [70, -62, 90], [-150, -34, 80], [-30, -30, 70], [90, -36, 80]].map(([x0, yy, l]) => `<path d="M${x0} ${yy}q${l / 4} -5 ${l / 2} 0t${l / 2} 0" fill="none" stroke="${line}" stroke-width="${f2(3.2 / s)}" stroke-linecap="round"/>`).join('');
    inn += `<path d="${E(-158, -62, 15, 10)}" fill="${barkD}" ${SK(s, 3)}/><path d="${E(-158, -62, 6, 3.5)}" fill="${line}"/>`;
    let o = shadow(10, -6, 230, 16, 0.14) + shaded(body, bark, inn, s);
    if (twig) o += `<g transform="translate(80 0)"><path d="M70 -110Q66 -132 82 -146" fill="none" ${SK(s, 5)}/><path d="M70 -110Q66 -132 82 -146" fill="none" stroke="${bark}" stroke-width="${f2(2 / s)}" stroke-linecap="round"/><path d="M82 -146Q100 -162 118 -150Q100 -136 82 -146Z" fill="${GN}" ${SK(s, 3.5)}/><path d="M74 -134Q56 -150 42 -138Q58 -124 74 -134Z" fill="#7DB863" ${SK(s, 3.5)}/></g>`;
    o += shaded(E(200, -56, 34, 56), bark, '', s);
    o += shaded(E(200, -56, 26, 47), '#F1CC93', `<path d="${E(206, -50, 26, 47)}" fill="#E5B97C"/><path d="${E(199, -57, 25, 46)}" fill="#F1CC93"/>`, s, 3);
    o += `<path d="${E(200, -56, 17, 31)}M${f2(200 - 9)} -56a9 16 0 1 0 18 0a9 16 0 1 0 -18 0" fill="none" stroke="#C48A50" stroke-width="${f2(3 / s)}"/><circle cx="200" cy="-56" r="3.5" fill="#A86F3A"/><path d="M200 -56L214 -18" stroke="#A86F3A" stroke-width="${f2(3 / s)}" stroke-linecap="round"/>`;
    return G(x, y, s, o);
  }
  /* the EYE ("we look from here"). (x, y) = middle */
  function drawEye(x, y, s = 1) {
    return G(x, y, s, shaded('M-36 0Q0 -30 36 0Q0 30 -36 0Z', '#fff', `<path d="${C(0, 0, 15)}" fill="${BL}"/><path d="${C(0, 0, 6.5)}" fill="${OL}"/><path d="${C(-5, -5, 3.2)}" fill="#fff"/>`, s) +
      `<path d="M-17 -14L-22 -24M0 -16V-27M17 -14L22 -24" fill="none" ${SK(s, 4)}/>`);
  }
  /* house roof from above (hip roof, chimney). (x, y) = middle, 100 x 80 */
  function drawHouseTop(x, y, s = 1, roof = ['#E8705A', '#C0503F', '#F2917A', '#D45E4A', '#9E3D2F'], chim = true) {
    let o = `<path d="${RR(-44, -34, 100, 80, 6)}" fill="#3A2A1A" opacity=".15"/>`;
    o += P('M-50 -40H50L20 0H-20Z', roof[0]) + P('M-50 40H50L20 0H-20Z', roof[1]) + P('M-50 -40L-20 0L-50 40Z', roof[2]) + P('M50 -40L20 0L50 40Z', roof[3]);
    o += `<path d="M-41 -28H41M-31 -15H31M-41 28H41M-31 15H31" stroke="${roof[4]}" stroke-width="${f2(2.6 / s)}" opacity=".55"/>`;
    o += `<path d="M-50 -40L-20 0L-50 40M50 -40L20 0L50 40M-20 0H20" fill="none" ${SK(s, 3)}/><path d="${RR(-50, -40, 100, 80, 4)}" fill="none" ${SK(s, 4)}/>`;
    if (chim) o += `<path d="${RR(22, -32, 16, 16, 2)}" fill="#A79584" ${SK(s, 3.5)}/><path d="M26 -28H34V-20H26Z" fill="#4A3A30"/>`;
    return G(x, y, s, o);
  }
  /* a palm crown from above: a star of long curved fronds. (x, y) = middle, r about 60 */
  function drawPalmTop(x, y, s = 1, { n = 8, L = 60, w = 10.5, bend = 0.28 } = {}) {
    const frond = (a, L, w, fill, dark, vein) => {
      const tx = bend * L, ty = -L;
      const d = `M0 0C${f2(w * 1.3)} ${f2(-L * 0.25)} ${f2(tx + w * 1.1)} ${f2(-L * 0.7)} ${f2(tx)} ${f2(ty)}C${f2(tx - w * 0.6)} ${f2(-L * 0.72)} ${f2(-w * 1.2)} ${f2(-L * 0.3)} 0 0Z`;
      const rib = `M0 0Q${f2(tx * 0.25)} ${f2(-L * 0.55)} ${f2(tx)} ${f2(ty)}`;
      let inn = `<path d="${rib}L${f2(tx + w * 3)} ${f2(ty)}L${f2(w * 3)} 0Z" fill="${dark}"/>`;
      let v = ''; for (const t of [0.22, 0.36, 0.5, 0.64, 0.78]) { const mx = tx * t * t, my = -L * t; v += `M${f2(mx)} ${f2(my)}l${f2(w * 1.4)} ${f2(-L * 0.13)}M${f2(mx)} ${f2(my)}l${f2(-w * 1.4)} ${f2(-L * 0.11)}`; }
      inn += `<path d="${v}" fill="none" stroke="${vein}" stroke-width="${f2(2.2 / s)}" stroke-linecap="round"/><path d="${rib}" fill="none" stroke="${vein}" stroke-width="${f2(2.6 / s)}"/>`;
      return `<g transform="rotate(${f2(a)})">${shaded(d, fill, inn, s, 3.2)}</g>`;
    };
    let o = `<circle cx="6" cy="7" r="${L * 0.7}" fill="#3A2A1A" opacity=".10"/>`;
    for (let i = 0; i < n; i++) o += frond(i * 360 / n, L, w, '#55A63E', '#3F8E2E', '#2E6E22');
    for (let i = 0; i < n; i++) o += frond(i * 360 / n + 180 / n, L * 0.62, w * 0.9, '#86CB62', '#6DB84E', '#3F8E2E');
    o += `<path d="${C(0, 0, 11)}" fill="#7A4A22" ${SK(s, 3)}/>` + [[-4.5, -3], [5, -2.5], [0, 5]].map(([a, b]) => `<path d="${C(a, b, 5)}" fill="#A06A36" ${SK(s, 2.4)}/>`).join('');
    return G(x, y, s, o);
  }
  /* a round tree crown from above. (x, y) = middle, r = radius */
  function drawTreeTop(x, y, r = 44) {
    const s = r / 44, d = cloud(0, 0, 44, 44, 9, 0.62, -80);
    return G(x, y, s, `<path d="${cloud(6, 7, 42, 42, 9, 0.62, -80)}" fill="#3A2A1A" opacity=".14"/>` +
      shaded(d, '#5DAE45', `<path d="${d}" fill="#43903A"/><path d="${cloud(-6, -7, 38, 38, 9, 0.62, -80)}" fill="#5DAE45"/><path d="${C(-14, -16, 10)}${C(4, -22, 6)}${C(-22, 0, 5.5)}" fill="#86CB66"/>`, s));
  }
  /* the school from above: slate roof, ABC sign, a flag. (x, y) = middle, 160 x 100 */
  function drawSchoolTop(x, y, s = 1) {
    let o = `<path d="${RR(-74, -44, 160, 100, 6)}" fill="#3A2A1A" opacity=".15"/>`;
    o += P('M-80 -50H80V0H-80Z', '#A9C0DE') + P('M-80 0H80V50H-80Z', '#7690B5');
    o += `<path d="M-80 -33H80M-80 -17H80M-80 17H80M-80 33H80" stroke="#5E79A0" stroke-width="${f2(2.5 / s)}" opacity=".5"/>`;
    o += `<path d="M-80 0H80" fill="none" ${SK(s, 3)}/><path d="${RR(-80, -50, 160, 100, 5)}" fill="none" ${SK(s, 4)}/>`;
    o += `<path d="${RR(-40, -20, 80, 40, 8)}" fill="#fff" ${SK(s, 3.5)}/>` + [['A', '#E5484D', -22], ['B', '#1565C0', 0], ['C', '#4E8A35', 22]].map(([t, c, dx]) => `<text x="${dx}" y="2" text-anchor="middle" dominant-baseline="central" font-size="26" font-weight="700" fill="${c}" font-family="Lexend,Andika,sans-serif">${t}</text>`).join('');
    o += `<path d="M58 -30V-86" ${SK(s, 4.5)}/><path d="M60 -86Q74 -92 86 -84Q96 -78 106 -82V-58Q96 -54 86 -60Q74 -68 60 -62Z" fill="${OR}" ${SK(s, 3.5)}/><circle cx="58" cy="-88" r="4" fill="#FFD34D" ${SK(s, 2.5)}/>`;
    return G(x, y, s, o);
  }
  /* a little girl, standing. (x, y) = feet, ~110 tall */
  function drawGirl(x, y, s = 1, { dress = '#F28C28', dressD = '#D96F12', skin = '#D9A273', hair = '#3B2A20' } = {}) {
    let o = shadow(0, -2, 24, 6, 0.18);
    o += [-8, 8].map(cx => `<path d="M${cx - 4.5} -32V-8H${cx + 4.5}V-32Z" fill="${skin}" ${SK(s, 3.5)}/><path d="${E(cx + (cx < 0 ? -2 : 2), -5, 8, 5)}" fill="#1F4E8C" ${SK(s, 3.5)}/>`).join('');
    [[-1, 16], [1, -16]].forEach(([sd, r]) => { o += `<g transform="rotate(${r} ${sd * 15} -58)"><path d="${RR(sd * 15 - 5, -62, 10, 28, 5)}" fill="${skin}" ${SK(s, 3.5)}/></g>`; });
    o += shaded('M-12 -66H12L26 -26Q0 -20 -26 -26Z', dress, `<path d="M4 -70L26 -22H40V-70Z" fill="${dressD}"/><path d="M-12 -66Q0 -58 12 -66" fill="none" stroke="#fff" stroke-width="${f2(3.5 / s)}"/>`, s);
    o += `<path d="${C(-25, -98, 10)}${C(25, -98, 10)}" fill="${hair}" ${SK(s, 3.5)}/>` + `<path d="${C(-18, -96, 3.6)}${C(18, -96, 3.6)}" fill="${OR}"/>`;
    o += shaded(C(0, -86, 20), skin, `<path d="M-24 -86Q-24 -112 0 -110Q24 -112 24 -86Q16 -98 2 -96Q-4 -92 -10 -97Q-16 -94 -24 -86Z" fill="${hair}"/>`, s);
    o += P(C(-7, -84, 2.8), OL) + P(C(7, -84, 2.8), OL) + P(E(-12, -77, 4, 2.6), '#EE8E86', 'opacity=".7"') + P(E(12, -77, 4, 2.6), '#EE8E86', 'opacity=".7"');
    o += `<path d="M-5 -76Q0 -72 5 -76" fill="none" ${SK(s, 2.6)}/>`;
    return G(x, y, s, o);
  }
  /* a square hay bale, seen from a little above. (x, y) = the middle of its top face, 84 x 58 */
  function drawHay(x, y, s = 1) {
    let o = `<path d="${RR(-38, -22, 86, 58, 6)}" fill="#3A2A1A" opacity=".14"/>`;
    const top = 'M-42 -30H42V10H-42Z', front = 'M-42 10H42V28H-42Z';
    let st = ''; for (let i = 0; i < 16; i++) { const a = -36 + (i * 37) % 72, b = -24 + (i * 23) % 30; st += `M${a} ${b}l${7 + (i % 3) * 2} ${i % 2 ? 3 : -3}`; }
    o += shaded(top, '#F6D46C', `<path d="${st}" stroke="#CF9E33" stroke-width="${f2(2.4 / s)}" stroke-linecap="round"/>`, s, 3.5);
    let st2 = ''; for (let i = 0; i < 9; i++) { const a = -38 + i * 9; st2 += `M${a} 14v${8 + (i % 3) * 2}`; }
    o += shaded(front, '#E2B243', `<path d="${st2}" stroke="#B8892A" stroke-width="${f2(2.2 / s)}" stroke-linecap="round"/>`, s, 3.5);
    o += `<path d="M-17 -30V28M17 -30V28" stroke="#9B5A22" stroke-width="${f2(3.5 / s)}"/><path d="${RR(-42, -30, 84, 58, 6)}M-42 10H42" fill="none" ${SK(s, 4)}/>`;
    return G(x, y, s, o);
  }
  /* a sheep, side view, facing left. (x, y) = feet, ~108 wide */
  function drawSheep(x, y, s = 1, flip = false) {
    const face = '#3A3330', faceL = '#5A504B';
    let o = shadow(4, -2, 50, 8, 0.15);
    o += [-14, 26].map(cx => `<path d="${RR(cx - 4.5, -34, 9, 32, 4.5)}" fill="#55494A" ${SK(s, 3.5)}/>`).join('');
    o += [-26, 14].map(cx => `<path d="${RR(cx - 5, -34, 10, 34, 5)}" fill="${face}" ${SK(s, 3.5)}/>`).join('');
    o += shaded(cloud(48, -50, 9, 9, 6, 0.7), '#fff', '', s, 3.5);
    const body = cloud(6, -48, 44, 27, 13, 0.66, -90);
    o += shaded(body, '#FFFFFF', `<path d="${body}" fill="#E3DDD2"/><path d="${cloud(2, -53, 42, 24, 13, 0.66, -90)}" fill="#fff"/><path d="M-6 -66q6 -5 12 0M16 -60q6 -5 12 0M-14 -50q6 -5 12 0" fill="none" stroke="#D2CABD" stroke-width="${f2(2.6 / s)}" stroke-linecap="round"/>`, s);
    o += `<g transform="rotate(14 -50 -66)"><path d="${E(-50, -66, 9, 5)}" fill="${face}" ${SK(s, 3.5)}/></g>`;
    o += `<g transform="rotate(-18 -36 -60)">` + shaded(E(-36, -60, 15, 20), face, `<path d="${E(-40, -66, 8, 9)}" fill="${faceL}"/>`, s) + `</g>`;
    o += `<g transform="rotate(-24 -22 -72)"><path d="${E(-22, -72, 10, 5.5)}" fill="${face}" ${SK(s, 3.5)}/><path d="${E(-21, -72, 5, 2.4)}" fill="#E7A0A0"/></g>`;
    o += shaded(cloud(-34, -80, 11, 7, 6, 0.7), '#fff', '', s, 3.5);
    o += P(C(-41, -63, 4.6), '#fff') + P(C(-42, -63, 2.3), OL);
    o += `<path d="M-48 -48Q-44 -45 -40 -48" fill="none" stroke="#8A7F79" stroke-width="${f2(2.4 / s)}" stroke-linecap="round"/>`;
    return G(x, y, s, flip ? `<g transform="scale(-1 1)">${o}</g>` : o);
  }
  /* the pointing hand (a drag hint): the index finger up on the thumb side, three fingers curled. (x, y) = the finger tip,
     rot in degrees (0 = up). ~120 tall. This exact hand (an earlier one read as a rude gesture). */
  function drawHand(x, y, s = 1, rot = 0, { skin = '#FFDDBF', skinD = '#F2C29C', line = OL, cuff = OR, shine = '#fff' } = {}) {
    const K = (w = LW) => SK(s, w, line);
    const hand = 'M-11 11A11 11 0 0 1 11 11V48C11 38 29 36 30 47C30 40 45 40 46 51C46 46 57 48 57 58V88Q55 106 38 108H6Q-9 106 -11 94V88Q-30 86 -36 68Q-40 54 -29 54Q-20 55 -11 66Z';
    let o = `<path d="${RR(-10, 104, 60, 18, 5)}" fill="${cuff}" ${K(4)}/>`;
    const id = uid('k');
    o += `<clipPath id="${id}"><path d="${hand}"/></clipPath><path d="${hand}" fill="${skin}"/><g clip-path="url(#${id})"><path d="M30 60Q44 58 60 62V112H30Z" fill="${skinD}"/></g><path d="${hand}" fill="none" ${K()}/>`;
    o += `<path d="M11 48V66M30 47V62M46 51V63M-11 66Q-4 74 2 86" fill="none" ${K(3)}/>`;
    o += `<path d="M-5 16Q-4 9 2 8" fill="none" stroke="${shine}" stroke-width="${f2(3.2 / s)}" stroke-linecap="round"/>`;
    return G(x, y, s, o, rot);
  }

  /* ================================================================ more things, in the same style. (0, 0) = the ground
     under the middle; each returns the inner art at s (natural units) */
  const eyeDot = (cx, cy, r = 6) => P(E(cx, cy, r * 0.85, r), OL) + P(C(cx - r * 0.3, cy - r * 0.35, r * 0.33), '#fff');
  const cheek = (cx, cy) => P(E(cx, cy, 7, 4.5), '#EE8E86', 'opacity=".6"');
  // CAT sitting, facing us (~128 tall, 120 wide)
  function catSide(s) {
    const fur = '#A3A3A3', furD = '#7D7D7D', cr = '#E9E9E9';      // the cat on the slides is gray
    let o = shadow(4, -4, 56, 9);
    o += rope('M30 -14Q74 -12 68 -48Q64 -66 48 -62', 13, fur, s);
    o += `<path d="M58 -54q6 -4 12 -2" stroke="${furD}" stroke-width="${f2(5 / s)}" stroke-linecap="round" fill="none"/>`;
    const body = 'M-34 -6Q-46 -44 -24 -70Q0 -82 24 -70Q46 -44 34 -6Q30 0 18 0H-18Q-30 0 -34 -6Z';
    o += shaded(body, fur, `<path d="M14 -80Q50 -40 30 4H60V-80Z" fill="${furD}"/>` + P(E(-2, -32, 18, 26), cr) + `<path d="M-30 -52q8 2 12 8M-34 -36q8 2 11 8" stroke="${furD}" stroke-width="${f2(4 / s)}" fill="none" stroke-linecap="round"/>`, s);
    [-14, 14].forEach(cx => o += shaded(E(cx, -7, 13, 8), cr, '', s, 3.5) + `<path d="M${cx - 4} -12v6M${cx + 4} -12v6" stroke="${OL}" stroke-width="${f2(2.4 / s)}" stroke-linecap="round"/>`);
    // ears, then the head
    [[-1], [1]].forEach(([sd]) => { const d = `M${sd * 34} -96L${sd * 32} -130L${sd * 8} -110Z`; o += shaded(d, fur, P(`M${sd * 28} -102L${sd * 28} -120L${sd * 14} -108Z`, '#F5B3AE'), s, 4); });
    const head = E(0, -90, 38, 31);
    o += shaded(head, fur, `<path d="${E(8, -84, 38, 31)}" fill="${furD}"/><path d="${E(-1, -92, 37, 30)}" fill="${fur}"/>` + P(E(0, -78, 20, 13), cr) + `<path d="M-8 -118v10M0 -120v12M8 -118v10" stroke="${furD}" stroke-width="${f2(4 / s)}" stroke-linecap="round"/>`, s);
    o += eyeDot(-14, -94, 6.5) + eyeDot(14, -94, 6.5) + cheek(-24, -80) + cheek(24, -80);
    o += `<path d="M-5 -83H5L0 -78Z" fill="#E86E7A" ${SK(s, 2.4)}/><path d="M0 -78V-74M-7 -71Q-3 -68 0 -74Q3 -68 7 -71" fill="none" ${SK(s, 2.6)}/>`;
    o += `<path d="M-18 -78L-44 -82M-18 -74L-44 -70M18 -78L44 -82M18 -74L44 -70" stroke="${OL}" stroke-width="${f2(2.2 / s)}" stroke-linecap="round"/>`;
    return o;
  }
  // DOG sitting, facing us (~132 tall, 124 wide)
  function dogSide(s) {
    const fur = '#D9A066', furD = '#B97F45', cr = '#FFF3DF', ear = '#8E5B2E';
    let o = shadow(4, -4, 58, 9);
    o += rope('M30 -12Q62 -14 66 -40', 12, fur, s);
    const body = 'M-36 -6Q-48 -50 -22 -74Q0 -82 22 -74Q48 -50 36 -6Q32 0 20 0H-20Q-32 0 -36 -6Z';
    o += shaded(body, fur, `<path d="M16 -84Q52 -40 32 4H60V-84Z" fill="${furD}"/>` + P('M-16 -74Q0 -40 -4 -12H8Q14 -40 16 -74Z', cr), s);
    [-15, 15].forEach(cx => o += shaded(E(cx, -7, 14, 8), cr, '', s, 3.5) + `<path d="M${cx - 4} -12v6M${cx + 4} -12v6" stroke="${OL}" stroke-width="${f2(2.4 / s)}" stroke-linecap="round"/>`);
    o += `<path d="M-26 -74Q0 -66 26 -74" fill="none" stroke="#E5484D" stroke-width="${f2(8 / s)}" stroke-linecap="round"/><path d="M-26 -74Q0 -66 26 -74" fill="none" stroke="${OL}" stroke-width="${f2(1.6 / s)}" opacity=".0"/>`;
    o += `<path d="${C(0, -66, 6)}" fill="#FFD34D" ${SK(s, 2.6)}/>`;
    const head = E(0, -100, 36, 32);
    o += shaded(head, fur, `<path d="${E(7, -95, 36, 32)}" fill="${furD}"/><path d="${E(-1, -102, 35, 31)}" fill="${fur}"/>` + P(E(14, -108, 11, 9), cr), s);
    [-1, 1].forEach(sd => o += `<g transform="rotate(${sd * -12} ${sd * 32} -120)">` + shaded(E(sd * 36, -100, 13, 26), ear, P(E(sd * 39, -96, 7, 18), '#734621'), s) + `</g>`);
    o += shaded(E(0, -84, 19, 14), cr, '', s, 3.5);
    o += `<path d="M-8 -92Q0 -97 8 -92Q6 -85 0 -84Q-6 -85 -8 -92Z" fill="${OL}"/>`;
    o += `<path d="M0 -84V-78M-8 -76Q-4 -72 0 -78Q4 -72 8 -76" fill="none" ${SK(s, 2.6)}/><path d="M-4 -75Q0 -64 4 -75" fill="#F27C8A" ${SK(s, 2.4)}/>`;
    o += eyeDot(-14, -106, 6) + eyeDot(14, -106, 6);
    return o;
  }
  // BIRD (a robin), facing right (~72 tall, 96 wide)
  function birdSide(s) {
    const back = '#8A6A4E', backD = '#6E523A', breast = '#F2804A';
    let o = shadow(0, -2, 26, 5);
    o += `<path d="M-6 -10V-2M-6 -2H-14M-6 -2H2M8 -10V-2M8 -2H0M8 -2H16" stroke="#E08A2E" stroke-width="${f2(3.6 / s)}" stroke-linecap="round"/>`;
    o += shaded('M-30 -36L-54 -44L-48 -28Z', backD, '', s, 3.5);
    const body = 'M-34 -32Q-30 -56 0 -58Q22 -58 30 -46Q40 -30 26 -16Q12 -6 -8 -8Q-30 -12 -34 -32Z';
    o += shaded(body, back, P('M4 -46Q34 -44 30 -24Q22 -8 0 -10Q12 -26 4 -46Z', breast) + P('M-34 -26Q-20 -14 0 -12V-6H-40Z', backD), s);
    o += `<g transform="rotate(-10 -8 -32)">` + shaded(E(-8, -32, 18, 11), backD, P(E(-10, -35, 14, 6), '#A3825F'), s, 3.5) + `</g>`;
    o += `<path d="M30 -48L44 -44L30 -40Z" fill="#FFC23D" ${SK(s, 3)}/>`;
    o += eyeDot(18, -47, 4.5);
    return o;
  }
  // HOUSE, front (~196 tall, 200 wide)
  function houseSide(s) {
    const wall = '#F7E1B5', wallD = '#E8C88C', roof = '#E5684F', roofD = '#C0503F';
    let o = shadow(0, -2, 104, 10);
    o += shaded(RR(36, -176, 22, 44, 3), '#B9A08A', P('M48 -176H58V-132H48Z', '#9C8370'), s);
    o += shaded('M-80 -112H80V0H-80Z', wall, P('M44 -112H80V0H44Z', wallD) + P('M-80 -10H80V0H-80Z', wallD), s);
    o += shaded('M-104 -104L0 -186L104 -104Q104 -96 96 -96H-96Q-104 -96 -104 -104Z', roof, P('M-104 -112L104 -112V-90H-104Z', roofD) + `<path d="M-40 -140L40 -140M-70 -122L70 -122" stroke="${roofD}" stroke-width="${f2(3 / s)}" opacity=".6"/>`, s);
    o += shaded(RR(-20, -64, 40, 64, 4), '#A0623A', P('M8 -64H20V0H8Z', '#86502C') + P(C(10, -30, 3.6), '#FFD34D'), s);
    [-54, 54].forEach(cx => o += shaded(RR(cx - 18, -84, 36, 34, 4), '#CFE8F7', P(`M${cx + 4} -84H${cx + 18}V-50H${cx + 4}Z`, '#B5D7EE') + `<path d="M${cx} -84V-50M${cx - 18} -67H${cx + 18}" stroke="#fff" stroke-width="${f2(4 / s)}"/>`, s, 3.5));
    o += `<path d="M-28 0H28" ${SK(s, 4)}/>`;
    return o;
  }
  // SCHOOL, front (~226 tall, 280 wide)
  function schoolSide(s) {
    const wall = '#F3C98B', wallD = '#DDAE6A', roof = '#7690B5', roofD = '#5E79A0';
    let o = shadow(0, -2, 140, 11);
    o += rope('M104 -120V-214', 5, '#8A8A90', s) + `<path d="M106 -214Q120 -220 132 -212Q142 -206 152 -210V-186Q142 -182 132 -188Q120 -196 106 -190Z" fill="${OR}" ${SK(s, 3.5)}/><circle cx="104" cy="-216" r="4.5" fill="#FFD34D" ${SK(s, 2.5)}/>`;
    o += shaded('M-130 -118H130V0H-130Z', wall, P('M96 -118H130V0H96Z', wallD) + P('M-130 -10H130V0H-130Z', wallD), s);
    o += shaded('M-142 -112L-112 -156H112L142 -112Q142 -106 134 -106H-134Q-142 -106 -142 -112Z', roof, P('M-150 -122H150V-100H-150Z', roofD) + `<path d="M-120 -140H120" stroke="${roofD}" stroke-width="${f2(3 / s)}" opacity=".7"/>`, s);
    o += shaded(RR(-40, -98, 80, 30, 7), '#fff', '', s, 3.5) + [['A', '#E5484D', -22], ['B', '#1565C0', 0], ['C', '#4E8A35', 22]].map(([t, c, dx]) => `<text x="${dx}" y="-82" text-anchor="middle" dominant-baseline="central" font-size="22" font-weight="700" fill="${c}" font-family="Lexend,Andika,sans-serif">${t}</text>`).join('');
    o += shaded(RR(-26, -58, 52, 58, 4), '#A0623A', P('M-1 -58H1V0H-1Z', OL) + P('M14 -58H26V0H14Z', '#86502C'), s) + `<path d="M0 -58V0" ${SK(s, 3)}/>`;
    [-96, -62, 62, 96].forEach(cx => o += shaded(RR(cx - 14, -70, 28, 30, 4), '#CFE8F7', `<path d="M${cx} -70V-40M${cx - 14} -55H${cx + 14}" stroke="#fff" stroke-width="${f2(3.5 / s)}"/>`, s, 3.5));
    return o;
  }
  // TREE (~262 tall, 200 wide; the leaves start ~110 up)
  function treeSide(s) {
    let o = shadow(0, -4, 70, 10);
    o += shaded('M-18 0Q-10 -6 -12 -40L-10 -130H10L12 -40Q10 -6 18 0Z', '#8E5B2E', P('M2 -140H20V4H2Z', '#6E431F') + `<path d="M-4 -96q4 6 0 12M-6 -50q4 6 0 12" stroke="#A8723F" stroke-width="${f2(3 / s)}" fill="none" stroke-linecap="round"/>`, s);
    const d = cloud(0, -174, 96, 82, 11, 0.62, -80);
    o += shaded(d, '#5DAE45', `<path d="${d}" fill="#43903A"/><path d="${cloud(-8, -184, 86, 72, 11, 0.62, -80)}" fill="#5DAE45"/><path d="${C(-40, -214, 18)}${C(-6, -228, 11)}${C(-62, -178, 9)}" fill="#86CB66"/>`, s);
    return o;
  }
  // one palm tree from the side: (x, 0) = foot of the trunk, h = height, lean = top shift
  function palmOne(x, h, lean, s, k = 1) {
    const tx = x + lean, ty = -h;
    let o = '';
    const tr = `M${x - 13} 0Q${x + lean * 0.2 - 8} ${-h * 0.5} ${tx - 6} ${ty + 8}L${tx + 6} ${ty + 8}Q${x + lean * 0.2 + 10} ${-h * 0.5} ${x + 13} 0Z`;
    let rings = ''; for (let i = 1; i < 8; i++) { const t = i / 8, yy = -h * t + 4, xx = x + lean * t * t * 0.9 + lean * 0.1 * t; rings += `M${f2(xx - 8)} ${f2(yy)}q8 4 16 0`; }
    o += shaded(tr, '#B07A45', P(`M${x} 0Q${x + lean * 0.2 + 2} ${-h * 0.5} ${tx + 1} ${ty}L${tx + 20} ${ty}L${x + 24} 0Z`, '#8E5B2E') + `<path d="${rings}" fill="none" stroke="#6E431F" stroke-width="${f2(2.6 / s)}" stroke-linecap="round"/>`, s);
    // fronds: long leaves drooping out from the top
    const fr = (ang, L, droop, fill, dark) => {
      const a = ang * Math.PI / 180, ex = tx + Math.cos(a) * L * k, ey = ty + Math.sin(a) * L * k * 0.55 + droop * k;
      const mx = tx + Math.cos(a) * L * k * 0.5, my = ty + Math.sin(a) * L * k * 0.3 - 22 * k;
      const nx = -(ey - ty), ny = ex - tx, nl = Math.hypot(nx, ny) || 1, w = 16 * k;
      const d = `M${f2(tx)} ${f2(ty)}Q${f2(mx + nx / nl * w)} ${f2(my + ny / nl * w)} ${f2(ex)} ${f2(ey)}Q${f2(mx - nx / nl * w)} ${f2(my - ny / nl * w)} ${f2(tx)} ${f2(ty)}Z`;
      return shaded(d, fill, `<path d="M${f2(tx)} ${f2(ty)}Q${f2(mx)} ${f2(my)} ${f2(ex)} ${f2(ey)}L${f2(ex)} ${f2(ey + 40)}L${f2(tx)} ${f2(ty + 40)}Z" fill="${dark}"/>`, s, 3.4);
    };
    [[200, 92, 40], [-20, 92, 40], [235, 80, 8], [-55, 80, 8], [160, 76, 52], [20, 76, 52]].forEach(([a, L, dr], i) => o += fr(a, L, dr, i < 2 ? '#55A63E' : '#6DB84E', '#3F8E2E'));
    o += [[-6, 4], [7, 6], [0, 13]].map(([a, b]) => shaded(C(tx + a * k, ty + b * k, 6.5 * k), '#7A4A22', '', s, 3)).join('');
    o += fr(-90, 52, -6, '#86CB62', '#6DB84E');
    return o;
  }
  // PALMS: two palm trees (~270 tall, 250 wide)
  const palmsSide = s => shadow(0, -4, 110, 10) + palmOne(54, 200, 24, s, 0.85) + palmOne(-40, 248, -26, s, 1);
  // FOREST: a pine, a round tree, a pine (~250 tall, 320 wide)
  function pine(x, h, s) {
    let o = shaded(`M${x - 10} 0V${f2(-h * 0.3)}H${x + 10}V0Z`, '#8E5B2E', P(`M${x + 2} 4V${-h}H${x + 14}V4Z`, '#6E431F'), s);
    [[0.6, 0.18, 0.36], [0.8, 0.4, 0.28], [1, 0.62, 0.2]].forEach(([ta, tb, w]) => {
      const ya = -h * ta, yb = -h * tb, hw = h * w;
      const d = `M${x} ${f2(ya)}L${f2(x + hw)} ${f2(yb)}Q${x} ${f2(yb + h * 0.07)} ${f2(x - hw)} ${f2(yb)}Z`;
      o += shaded(d, '#3F9A52', P(`M${x} ${f2(ya)}L${f2(x + hw)} ${f2(yb)}L${f2(x + hw)} ${f2(yb + 40)}L${x} ${f2(yb + 40)}Z`, '#2F7D40') + P(`M${x - 4} ${f2(ya + 14)}L${f2(x - hw * 0.5)} ${f2(yb - 4)}`, 'none', `stroke="#5DB86C" stroke-width="${f2(4 / s)}" stroke-linecap="round"`), s);
    });
    return o;
  }
  function forestSide(s) {
    let o = shadow(0, -4, 150, 12);
    o += pine(-104, 210, s);
    o += `<g transform="translate(10 0) scale(.86)">${treeSide(s / 0.86).replace(/^<ellipse[^>]*\/>/, '')}</g>`;
    o += pine(116, 190, s);
    return o;
  }
  // COW, side, facing left (~150 tall, 220 wide)
  function cowSide(s) {
    const wh = '#FFFFFF', whD = '#E6DFD3', bk = '#3A3330';
    let o = shadow(10, -3, 100, 10);
    const leg = (cx, d) => shaded(RR(cx - 9, -60, 18, 60, 6), d ? '#EDE6DA' : wh, P(`M${cx - 9} -12H${cx + 9}V0H${cx - 9}Z`, '#5A504B'), s, 4);
    o += leg(-34, 1) + leg(64, 1);
    o += rope('M88 -104Q104 -96 100 -60', 6, wh, s) + shaded(E(100, -56, 8, 11), bk, '', s, 3.5);
    const body = RR(-70, -126, 166, 78, 34);
    o += shaded(body, wh, P(RR(-80, -66, 190, 30, 0), whD) + P(cloud(18, -104, 26, 18, 7, 0.7), bk) + P(cloud(70, -72, 18, 14, 6, 0.7), bk) + P(cloud(-40, -76, 14, 10, 5, 0.7), bk), s);
    o += P(E(34, -52, 14, 8), '#F4B6B0', `stroke="${OL}" stroke-width="${f2(3 / s)}"`);
    o += leg(-50, 0) + leg(46, 0);
    // head
    o += `<g transform="rotate(14 -96 -150)">` + shaded(E(-98, -150, 13, 7), wh, P(E(-98, -150, 7, 3.6), '#F4B6B0'), s, 3.5) + `</g>`;
    o += `<path d="M-78 -160Q-80 -178 -66 -180" fill="none" ${SK(s, 9)}/><path d="M-78 -160Q-80 -178 -66 -180" fill="none" stroke="#F1E3C6" stroke-width="${f2(4.5 / s)}" stroke-linecap="round"/>`;
    const head = 'M-60 -150Q-60 -168 -78 -168Q-98 -168 -100 -146L-104 -112Q-104 -96 -86 -96Q-68 -96 -66 -112Z';
    o += shaded(head, wh, P(cloud(-70, -152, 12, 12, 6, 0.7), bk) + P('M-62 -100H-110V-92H-62Z', whD), s);
    o += shaded(E(-86, -104, 22, 15), '#F4B6B0', P(E(-94, -104, 3.5, 4.5), '#B9706A') + P(E(-78, -104, 3.5, 4.5), '#B9706A'), s, 4);
    o += eyeDot(-88, -138, 5.5);
    return o;
  }
  // HEN, side, facing left (~108 tall, 112 wide)
  function henSide(s) {
    const red = '#C9673A', redD = '#A44E28', cr = '#F6D7B0';
    let o = shadow(4, -3, 44, 7);
    o += `<path d="M-6 -24V-3M-6 -3H-16M-6 -3H2M10 -24V-3M10 -3H0M10 -3H18" stroke="#F0A030" stroke-width="${f2(4.2 / s)}" stroke-linecap="round"/>`;
    o += shaded('M24 -56Q52 -96 60 -60Q66 -40 40 -34Z', '#6E3A1E', P('M44 -86Q60 -70 52 -44L70 -44V-90Z', '#55301A'), s, 4);
    const body = 'M-36 -64Q-40 -88 -20 -92Q-2 -94 0 -70Q24 -72 40 -56Q50 -32 26 -22Q4 -14 -16 -22Q-38 -32 -36 -64Z';
    o += shaded(body, red, P('M-40 -40Q-10 -20 30 -30V-10H-40Z', redD), s);
    o += `<g transform="rotate(-8 6 -48)">` + shaded(E(6, -48, 22, 14), cr, P(E(10, -44, 18, 8), '#E6BE8E') + `<path d="M-8 -48q8 4 16 0M-4 -42q8 4 16 0" stroke="#C99A63" stroke-width="${f2(2.4 / s)}" fill="none" stroke-linecap="round"/>`, s, 3.8) + `</g>`;
    o += `<path d="M-30 -92Q-30 -104 -22 -100Q-20 -110 -12 -102Q-6 -108 -4 -96Q-10 -92 -30 -92Z" fill="#E5484D" ${SK(s, 3.4)}/>`;
    o += `<path d="M-38 -80L-52 -76L-38 -71Z" fill="#FFC23D" ${SK(s, 3)}/><path d="M-36 -70Q-42 -58 -32 -60Q-30 -66 -32 -70Z" fill="#E5484D" ${SK(s, 3)}/>`;
    o += eyeDot(-24, -80, 4.5);
    return o;
  }
  // DUCK (a yellow duckling), facing right (~74 tall, 92 wide)
  function duckOne(x, k, s, flip = false) {
    const y = '#FFD34D', yD = '#E8B21F';
    let o = shadow(0, -2, 32, 5);
    o += `<path d="M-6 -8L-14 -2H2ZM10 -8L2 -2H18Z" fill="#F28C28" ${SK(s / k, 3)}/>`;
    const body = 'M-38 -34Q-44 -18 -28 -10Q-6 -2 20 -8Q38 -14 34 -30Q26 -40 6 -36Q-20 -32 -38 -34Z';
    o += shaded(body, y, P('M-40 -20Q-6 -6 36 -22V0H-40Z', yD), s / k);
    o += `<g transform="rotate(-14 -4 -26)">` + shaded(E(-4, -26, 18, 9), yD, P(E(-6, -28, 13, 4.5), '#F6C93A'), s / k, 3.5) + `</g>`;
    o += shaded(C(22, -46, 16), y, P(C(28, -40, 16), yD) + P(C(20, -48, 15), y), s / k);
    o += `<path d="M34 -46Q48 -48 50 -40Q42 -36 34 -38Z" fill="#F28C28" ${SK(s / k, 3)}/>`;
    o += eyeDot(26, -50, 3.8);
    const g = `<g transform="translate(${x} 0) scale(${flip ? -k : k} ${k})">${o}</g>`;
    return g;
  }
  const duckSide = s => duckOne(0, 1, s);
  const ducksSide = s => `<path d="${E(0, -4, 104, 12)}" fill="#8EC8F0" ${SK(s, 3.5)}/><path d="M-60 -6q14 -6 28 0M26 -2q14 -6 28 0" stroke="#fff" stroke-width="${f2(3.5 / s)}" fill="none" stroke-linecap="round"/>` + duckOne(-38, 1.05, s) + duckOne(48, 0.72, s);
  // FENCE (~110 tall, 260 wide); back: the far side of a pen (lighter, no shadow)
  function fenceSide(s, w = 260, back = false) {
    const wd = back ? '#D8B48A' : '#E8B77A', wdD = back ? '#BE966B' : '#C98A4A';
    let o = back ? '' : shadow(0, -3, w / 2 + 8, 8, 0.1);
    o += shaded(RR(-w / 2, -82, w, 14, 3), wdD, P(RR(-w / 2, -82, w, 5, 0), '#DDA266'), s, 4) + shaded(RR(-w / 2, -42, w, 14, 3), wdD, P(RR(-w / 2, -42, w, 5, 0), '#DDA266'), s, 4);
    const n = Math.max(3, Math.round(w / 52)), st = (w - 30) / (n - 1);
    for (let i = 0; i < n; i++) { const cx = -w / 2 + 15 + i * st; o += shaded(`M${cx - 13} 0V-96L${cx} -110L${cx + 13} -96V0Z`, wd, P(`M${cx + 4} 4V-110H${cx + 16}V4Z`, wdD) + `<path d="M${cx - 6} -90V-10" stroke="#F4D3A6" stroke-width="${f2(3 / s)}" stroke-linecap="round"/>`, s, 4); }
    return o;
  }
  // BOX (a cardboard box). closed: the tape on top; open: the flaps up (for "in the box"). part: 'all' | 'back' | 'front'
  function boxSide(s, open = false, part = 'all') {
    const kr = '#D9A05B', krD = '#B98040', krL = '#E8BD80', ins = '#7A4E25';
    let back = '', front = '';
    const topF = 'M-72 -104L-46 -126H92L72 -104Z';
    if (!open) {
      front += shadow(10, -3, 92, 9);
      front += shaded('M72 0V-104L92 -126V-20Z', krD, '', s);
      front += shaded('M-72 0V-104H72V0Z', kr, P('M-72 -14H72V0H-72Z', krD) + P(RR(-10, -104, 20, 40, 0), '#C99A5A'), s);
      front += shaded(topF, krL, P('M6 -104L26 -126H40L20 -104Z', '#C99A5A'), s);
      return front;
    }
    back += shaded('M-46 -126L-62 -160L80 -160L92 -126Z', krD, '', s, 4);             // the back flap, up
    back += shaded(topF, ins, P('M-46 -126H92L80 -114H-56Z', '#5E3A1A'), s);
    front += shaded('M72 0V-104L92 -126V-20Z', krD, '', s);
    front += shaded('M-72 0V-104H72V0Z', kr, P('M-72 -14H72V0H-72Z', krD), s);
    front += shaded('M-72 -104L-96 -128L-72 -150V-104Z', krL, '', s, 4) + shaded('M72 -104L104 -124L92 -146V-126Z', krL, '', s, 4);
    front += shaded('M-72 -104H72L60 -84H-84Z', krL, '', s, 4);                        // the front flap, down a little
    if (part === 'back') return shadow(10, -3, 92, 9) + back;
    if (part === 'front') return front;
    return shadow(10, -3, 92, 9) + back + front;
  }
  // BENCH (~150 tall, 280 wide; the seat at 66)
  function benchSide(s) {
    const wd = '#D98E4A', wdD = '#B06A2C', mt = '#5A5F68';
    let o = shadow(0, -3, 140, 10);
    [-110, 110].forEach(cx => o += rope(`M${cx} 0V-66M${cx} -66L${cx + Math.sign(cx) * 6} -140`, 9, mt, s, 'butt'));
    o += shaded(RR(-136, -146, 272, 22, 6), wd, P(RR(-136, -132, 272, 8, 0), wdD), s, 4) + shaded(RR(-136, -116, 272, 22, 6), wd, P(RR(-136, -102, 272, 8, 0), wdD), s, 4);
    o += shaded(RR(-140, -78, 280, 18, 5), wd, P(RR(-140, -66, 280, 6, 0), wdD) + `<path d="M-128 -72H128" stroke="#EDB27A" stroke-width="${f2(3 / s)}" stroke-linecap="round"/>`, s, 4);
    return o;
  }
  const COL = { red: ['#E5484D', '#C0333A', '#F27C80'], blue: ['#4A8FE0', '#2F6CBA', '#7FB2EE'], yellow: ['#FFD34D', '#E8B21F', '#FFE48A'], green: ['#6BBF59', '#4E9A3E', '#9AD68B'], orange: ['#F6A04D', '#D97F25', '#F9C285'], purple: ['#9B6BD6', '#7A4CB5', '#BE9BE6'], pink: ['#F07FB0', '#D35C92', '#F6A9CB'] };
  // a toy CUBE (~92 tall, 96 wide)
  function cubeSide(s, c = 'red') {
    const [f, d, l] = COL[c] || COL.red;
    return shadow(8, -3, 50, 7) + shaded('M40 0V-80L56 -94V-14Z', d, '', s) + shaded(RR(-40, -80, 80, 80, 5), f, P(RR(-30, -70, 60, 60, 4), l, 'opacity=".45"'), s) + shaded('M-40 -80L-24 -94H56L40 -80Z', l, '', s);
  }
  function blockSide(s, c = 'red') {
    const [f, d, l] = COL[c] || COL.red;
    return shadow(8, -3, 84, 8) + shaded('M70 0V-64L86 -78V-14Z', d, '', s) + shaded(RR(-70, -64, 140, 64, 5), f, P(RR(-60, -54, 120, 44, 4), l, 'opacity=".45"'), s) + shaded('M-70 -64L-54 -78H86L70 -64Z', l, '', s);
  }
  function roofSide(s) { return shadow(8, -3, 84, 8) + shaded('M74 0L0 -84L20 -98L94 -14Z', '#C0503F', '', s) + shaded('M-74 0L0 -84L74 0Z', '#E8705A', P('M-74 0L0 -84L10 -72L-56 0Z', '#F2917A', 'opacity=".7"'), s); }
  // GIRAFFE, facing right (~320 tall, 180 wide)
  function giraffeSide(s) {
    const y = '#F6C64E', yD = '#DDA22E', sp = '#B5713A';
    let o = shadow(-10, -3, 76, 9);
    const leg = (cx, d) => shaded(RR(cx - 8, -120, 16, 120, 6), d ? yD : y, P(`M${cx - 8} -12H${cx + 8}V0H${cx - 8}Z`, '#5A3A22'), s, 4);
    o += leg(-56, 1) + leg(14, 1);
    o += rope('M-74 -150Q-92 -130 -90 -100', 5, y, s) + shaded(E(-90, -96, 6, 10), '#5A3A22', '', s, 3);
    o += shaded('M10 -150L46 -270L72 -262L46 -130Z', y, P('M40 -270L72 -262L50 -128H40Z', yD) + [[30, -200, 9], [44, -236, 7], [22, -170, 8]].map(([a, b, r]) => P(cloud(a, b, r, r * 1.1, 6, 0.7), sp)).join(''), s);
    o += `<path d="M44 -272Q34 -230 14 -152" fill="none" stroke="#9E5A2A" stroke-width="${f2(7 / s)}" stroke-linecap="round" opacity=".9"/>`;
    o += shaded(E(-22, -150, 66, 36), y, P(E(-18, -126, 70, 16), yD) + [[-50, -158, 13], [-12, -164, 12], [18, -146, 11], [-34, -136, 10]].map(([a, b, r]) => P(cloud(a, b, r, r * 0.9, 6, 0.7), sp)).join(''), s);
    o += leg(-40, 0) + leg(30, 0);
    // head
    [[52, -298], [66, -296]].forEach(([a, b]) => o += rope(`M${a} ${b + 14}V${b}`, 4, yD, s) + shaded(C(a, b - 2, 5), '#5A3A22', '', s, 3));
    o += shaded('M40 -290Q60 -304 82 -288L96 -270Q100 -258 88 -256L56 -262Q40 -270 40 -290Z', y, P('M70 -268L100 -262V-250H66Z', yD), s);
    o += shaded(E(34, -282, 10, 6), y, '', s, 3.5) + eyeDot(66, -282, 5) + P(C(92, -266, 2.6), OL);
    return o;
  }
  // CAMEL, facing left (~214 tall, 240 wide)
  function camelSide(s) {
    const t = '#D9A86A', tD = '#BB8A4C';
    let o = shadow(10, -3, 100, 9);
    const leg = (cx, d) => shaded(`M${cx - 8} -96L${cx - 6} -50Q${cx - 12} -44 ${cx - 6} -38L${cx - 6} 0H${cx + 8}L${cx + 8} -38Q${cx + 12} -44 ${cx + 8} -50L${cx + 8} -96Z`, d ? tD : t, '', s, 4);
    o += leg(-34, 1) + leg(70, 1);
    o += rope('M100 -126Q112 -110 106 -84', 5, t, s);
    o += shaded('M-56 -110Q-58 -140 -26 -142Q-8 -186 26 -178Q46 -172 48 -146Q80 -150 98 -134Q110 -116 96 -98Q60 -88 -30 -92Q-56 -96 -56 -110Z', t, P('M-60 -104Q20 -88 104 -110V-80H-60Z', tD) + P('M0 -170Q20 -176 34 -160Q20 -168 0 -160Z', '#E8C28E'), s);
    o += leg(-50, 0) + leg(54, 0);
    o += shaded('M-46 -118Q-70 -130 -76 -170L-80 -186Q-96 -196 -112 -188L-118 -178Q-118 -168 -106 -168L-94 -170Q-92 -140 -66 -100Z', t, P('M-120 -176L-90 -172V-160H-120Z', tD), s);
    o += shaded(E(-86, -192, 5, 8), tD, '', s, 3) + eyeDot(-96, -182, 4.5) + `<path d="M-114 -172q4 2 8 0" stroke="${OL}" stroke-width="${f2(2.6 / s)}" fill="none" stroke-linecap="round"/>`;
    return o;
  }
  // WOLF, facing left (~150 tall, 210 wide)
  function wolfSide(s) {
    const g = '#8F9AA6', gD = '#6E7986', lt = '#DCE2E8';
    let o = shadow(10, -3, 92, 9);
    const leg = (cx, d) => shaded(RR(cx - 8, -60, 16, 60, 6), d ? gD : g, P(`M${cx - 8} -8H${cx + 8}V0H${cx - 8}Z`, '#4E5662'), s, 4);
    o += leg(-34, 1) + leg(52, 1);
    o += shaded('M70 -86Q112 -88 120 -56Q104 -62 92 -60Q100 -48 86 -40Q78 -64 62 -70Z', g, P('M100 -76Q120 -66 120 -56L96 -58Z', lt), s);
    o += shaded(RR(-60, -104, 138, 54, 26), g, P(RR(-70, -66, 160, 20, 0), lt), s);
    o += leg(-50, 0) + leg(36, 0);
    o += shaded('M-46 -146L-36 -118L-56 -122Z', g, P('M-44 -136L-40 -122L-48 -124Z', '#E7A0A0'), s, 3.5) + shaded('M-26 -142L-22 -114L-40 -120Z', gD, '', s, 3.5);
    o += shaded('M-20 -112Q-24 -132 -44 -130Q-62 -128 -70 -110L-96 -100Q-102 -92 -92 -88L-60 -84Q-38 -76 -24 -90Z', g, P('M-98 -96L-60 -84Q-40 -80 -30 -88V-76H-100Z', lt), s);
    o += P(E(-96, -97, 5, 4), OL) + eyeDot(-52, -112, 4.5) + `<path d="M-84 -88Q-74 -84 -64 -88" fill="none" ${SK(s, 2.6)}/>`;
    return o;
  }
  // GRANDMA, standing (~124 tall, 80 wide)
  function grandmaSide(s) {
    const skin = '#F1C9A5', dress = '#8E5BD6', dressD = '#7444B8', hair = '#D8D8DE', shawl = '#F07FB0';
    let o = shadow(0, -2, 30, 6, 0.18);
    o += rope('M30 0V-58Q30 -66 22 -66', 5, '#8E5B2E', s);
    o += [-9, 9].map(cx => `<path d="M${cx - 4.5} -26V-8H${cx + 4.5}V-26Z" fill="${skin}" ${SK(s, 3.5)}/><path d="${E(cx + (cx < 0 ? -2 : 2), -5, 9, 5)}" fill="#5A3A22" ${SK(s, 3.5)}/>`).join('');
    o += shaded('M-14 -74H14L30 -24Q0 -16 -30 -24Z', dress, P('M4 -78L30 -20H44V-78Z', dressD) + `<path d="M-20 -40q10 4 20 0t20 0" stroke="#B794E6" stroke-width="${f2(3 / s)}" fill="none"/>`, s);
    o += shaded('M-22 -76Q0 -88 22 -76L18 -56L0 -46L-18 -56Z', shawl, P('M0 -84L22 -76L18 -56L0 -46Z', '#D35C92'), s, 4);
    o += `<g transform="rotate(-30 20 -62)"><path d="${RR(14, -68, 11, 28, 5)}" fill="${skin}" ${SK(s, 3.5)}/></g>`;
    o += shaded(C(0, -122, 9), hair, '', s, 3.5);
    o += shaded(C(0, -96, 20), skin, `<path d="M-22 -96Q-24 -120 0 -118Q24 -120 22 -96Q14 -110 0 -110Q-14 -110 -22 -96Z" fill="${hair}"/>`, s);
    o += `<path d="${C(-8, -95, 6)}${C(8, -95, 6)}M-2 -95H2" fill="none" ${SK(s, 2.6)}/>` + P(C(-8, -95, 1.8), OL) + P(C(8, -95, 1.8), OL);
    o += cheek(-13, -86) + cheek(13, -86) + `<path d="M-5 -84Q0 -80 5 -84" fill="none" ${SK(s, 2.6)}/>`;
    return o;
  }
  // CAR, side, facing left (~104 tall, 220 wide)
  function carSide(s) {
    const r = '#E5484D', rD = '#C0333A', gl = '#CFE8F7';
    let o = shadow(0, -3, 104, 9);
    o += shaded('M-100 -28Q-104 -56 -78 -60L-50 -62L-26 -94H40L70 -62L92 -58Q106 -54 104 -28Q104 -16 92 -16H-90Q-102 -16 -100 -28Z', r, P('M-110 -36H110V-10H-110Z', rD) + P('M-78 -58H90L88 -52H-80Z', '#F27C80'), s);
    o += shaded('M-18 -86H6V-62H-40Z', gl, '', s, 3.5) + shaded('M14 -86H36L58 -62H14Z', gl, P('M30 -86H36L58 -62H48Z', '#fff', 'opacity=".7"'), s, 3.5);
    o += P(RR(-104, -48, 14, 10, 3), '#FFD34D', `stroke="${OL}" stroke-width="${f2(3 / s)}"`) + P(RR(92, -48, 12, 10, 3), '#F6A04D', `stroke="${OL}" stroke-width="${f2(3 / s)}"`);
    [-58, 60].forEach(cx => o += shaded(C(cx, -18, 20), '#3A3330', P(C(cx, -18, 9), '#C9CED6'), s));
    return o;
  }
  // CUP (a mug), ~76 tall, 88 wide
  function cupSide(s) {
    let o = shadow(4, -3, 40, 6);
    o += rope('M30 -56Q54 -56 52 -36Q50 -20 30 -22', 8, '#F6A04D', s);
    o += shaded('M-32 -64V-10Q-32 0 -20 0H20Q32 0 32 -10V-64Z', '#F6A04D', P('M14 -70V4H40V-70Z', '#D97F25') + P('M-24 -50H-16V-14H-24Z', '#F9C285'), s);
    o += shaded(E(0, -64, 32, 8), '#FFE4C4', P(E(0, -62, 24, 5), '#7A4E25'), s, 3.5);
    return o;
  }
  // SHOP, front (~200 tall, 230 wide)
  function shopSide(s) {
    const wall = '#F6E3B4', wallD = '#E3C688';
    let o = shadow(0, -2, 116, 10);
    o += shaded('M-104 -150H104V0H-104Z', wall, P('M70 -150H104V0H70Z', wallD) + P('M-104 -10H104V0H-104Z', wallD), s);
    o += shaded(RR(-112, -196, 224, 50, 8), '#4E9A3E', P(RR(-112, -162, 224, 16, 0), '#3F8132'), s) + TX(0, -172, 'SHOP', { c: '#fff', sz: 30 });
    // the striped awning, with a wavy edge
    let st = ''; for (let i = 0; i < 6; i++) if (i % 2 === 0) st += `M${-112 + i * 37.3} -146h37.3v40h-37.3Z`;
    const aw = `M-112 -146H112V-112${[...Array(6)].map(() => 'q-18.65 18 -37.3 0').join('')}Z`;
    o += shaded(aw, '#fff', `<path d="${st}" fill="#E5484D"/>`, s);
    o += shaded(RR(-90, -92, 100, 66, 5), '#CFE8F7', P(RR(-90, -38, 100, 12, 0), '#D9A066') + [[-70, -46, '#E5484D'], [-50, -46, '#FFD34D'], [-30, -46, '#6BBF59'], [-10, -46, '#F6A04D']].map(([a, b, c]) => P(C(a, b, 8), c, `stroke="${OL}" stroke-width="${f2(2.4 / s)}"`)).join(''), s, 4);
    o += shaded(RR(30, -92, 52, 92, 4), '#A0623A', P(RR(38, -84, 36, 34, 3), '#CFE8F7') + P(C(70, -44, 3.6), '#FFD34D'), s);
    return o;
  }
  // a round bush
  const bush = (x, r, s) => { const d = cloud(x, -r * 0.9, r, r * 0.8, 7, 0.66, -80); return shaded(d, '#5DAE45', `<path d="${d}" fill="#43903A"/><path d="${cloud(x - 4, -r * 0.98, r * 0.9, r * 0.7, 7, 0.66, -80)}" fill="#5DAE45"/><path d="${C(x - r * 0.4, -r * 1.2, r * 0.2)}" fill="#86CB66"/>`, s); };
  // PARK: a tree, bushes and a little pond (~210 tall, 290 wide)
  function parkSide(s) {
    let o = shadow(0, -4, 140, 11);
    o += `<path d="${E(-70, -6, 70, 10)}" fill="#8EC8F0" ${SK(s, 3.5)}/><path d="M-100 -8q12 -5 24 0" stroke="#fff" stroke-width="${f2(3.5 / s)}" fill="none" stroke-linecap="round"/>`;
    o += `<g transform="translate(70 0) scale(.8)">${treeSide(s / 0.8).replace(/^<ellipse[^>]*\/>/, '')}</g>`;
    o += bush(-128, 30, s) + bush(132, 34, s) + bush(-10, 26, s);
    return o;
  }
  // POND: water with reeds (~74 tall, 230 wide)
  function pondSide(s) {
    let o = '';
    o += `<path d="M-84 -10Q-86 -46 -80 -66M-74 -10Q-70 -40 -62 -56M96 -10Q98 -44 92 -62" fill="none" stroke="#4E8A35" stroke-width="${f2(4.5 / s)}" stroke-linecap="round"/>`;
    o += [[-80, -66], [92, -62]].map(([a, b]) => shaded(RR(a - 5, b, 10, 22, 5), '#8E5B2E', '', s, 3)).join('');
    o += shaded(E(0, -10, 112, 18), '#8EC8F0', P(E(10, -4, 112, 14), '#6FB2E0') + `<path d="M-60 -16q14 -5 28 0M10 -18q14 -5 28 0" stroke="#fff" stroke-width="${f2(3.5 / s)}" fill="none" stroke-linecap="round"/>`, s);
    o += shaded('M38 -12A14 5 0 1 0 64 -12L52 -12Z', '#6BBF59', '', s, 3);
    return o;
  }
  // ROAD from the side (~34 tall, 300 wide)
  const roadSide = s => shaded('M-150 -30H150V0H-150Z', '#9A9AA0', P('M-150 -8H150V0H-150Z', '#7E7E86') + `<path d="M-136 -17H136" stroke="#fff" stroke-width="${f2(4.5 / s)}" stroke-dasharray="${f2(26)} ${f2(18)}"/>`, s);
  // PARKING LOT: the lot, a P sign, a car (~150 tall, 280 wide)
  function parkingSide(s) {
    let o = shaded('M-140 -26H140V0H-140Z', '#A9A9B0', P('M-140 -8H140V0H-140Z', '#8C8C94') + `<path d="M-90 -26V0M-20 -26V0M50 -26V0" stroke="#fff" stroke-width="${f2(4 / s)}"/>`, s);
    o += rope('M-112 -26V-118', 5, '#8A8A90', s) + shaded(RR(-136, -158, 48, 48, 8), '#3B7DD8', '', s) + TX(-112, -133, 'P', { c: '#fff', sz: 34 });
    o += `<g transform="translate(40 -14) scale(.62)">${carSide(s * 0.62).replace(/^<ellipse[^>]*\/>/, '')}</g>`;
    return o;
  }
  // GARDEN: a bed of flowers and a small palm (~180 tall, 260 wide)
  function gardenSide(s) {
    let o = palmOne(84, 150, 12, s, 0.62);
    o += shaded('M-124 -30Q-126 0 -110 0H110Q126 0 124 -30Z', '#8E5B2E', P('M-130 -12H130V4H-130Z', '#6E431F'), s);
    [[-98, '#E5484D'], [-62, '#FFD34D'], [-26, '#F07FB0'], [10, '#9B6BD6'], [44, '#F6A04D']].forEach(([x, c], i) => {
      const h = 56 + (i % 2) * 12;
      o += `<path d="M${x} -28V${-h}" stroke="#4E8A35" stroke-width="${f2(4.5 / s)}" stroke-linecap="round"/>` + shaded(E(x + 10, -h * 0.66, 9, 5), '#6BBF59', '', s, 3);
      o += shaded(`M${x - 12} ${-h - 2}L${x - 12} ${-h - 18}L${x - 6} ${-h - 12}L${x} ${-h - 22}L${x + 6} ${-h - 12}L${x + 12} ${-h - 18}L${x + 12} ${-h - 2}Q${x} ${-h + 8} ${x - 12} ${-h - 2}Z`, c, '', s, 3.4);
    });
    return o;
  }
  // PLAYGROUND: a slide and a swing (~180 tall, 280 wide)
  function playgroundSide(s) {
    let o = shaded('M-140 -14H140V0H-140Z', '#F3D9A0', '', s, 3.5);
    // swing frame
    o += rope('M40 -10L64 -170L88 -10M110 -10L134 -170L158 -10', 7, '#E5484D', s) + rope('M58 -170H140', 8, '#C0333A', s);
    o += `<path d="M86 -170V-58M110 -170V-58" stroke="${OL}" stroke-width="${f2(3 / s)}"/>` + shaded(RR(80, -60, 36, 10, 3), '#FFD34D', '', s, 3.5);
    // slide: ladder + platform + chute
    o += rope('M-120 -10V-128M-92 -10V-128', 6, '#3B7DD8', s);
    for (let i = 1; i < 5; i++) o += `<path d="M-120 ${-10 - i * 24}H-92" stroke="${OL}" stroke-width="${f2(4 / s)}" stroke-linecap="round"/>`;
    o += shaded(RR(-128, -138, 44, 12, 3), '#3B7DD8', '', s, 4);
    o += shaded('M-88 -132Q-60 -128 -40 -70Q-24 -22 10 -16V-2Q-36 -4 -54 -60Q-70 -110 -88 -116Z', '#F6A04D', P('M-80 -124Q-56 -110 -44 -66Q-30 -26 10 -12V-2Q-36 -4 -54 -60Z', '#D97F25'), s);
    return o;
  }
  // SOCCER FIELD: grass, a line, a goal, a ball (~120 tall, 300 wide)
  function soccerSide(s) {
    let o = shaded('M-150 -30H150V0H-150Z', '#6BBF59', P('M-150 -10H150V0H-150Z', '#4E9A3E') + `<path d="M10 -30L0 0" stroke="#fff" stroke-width="${f2(4 / s)}"/>`, s);
    o += `<path d="M-136 -26V-108H-56V-26" fill="none" stroke="${OL}" stroke-width="${f2(11 / s)}" stroke-linejoin="round"/><path d="M-136 -26V-108H-56V-26" fill="none" stroke="#fff" stroke-width="${f2(6 / s)}" stroke-linejoin="round"/>`;
    let net = ''; for (let i = 1; i < 5; i++) net += `M${-136 + i * 16} -104V-28`; for (let i = 1; i < 5; i++) net += `M-132 ${-108 + i * 16}H-60`;
    o += `<path d="${net}" stroke="#fff" stroke-width="${f2(2 / s)}" opacity=".85"/>`;
    o += `<g transform="translate(70 -42)">${shaded(C(0, 0, 18), '#fff', P('M-6 -6L6 -6L9 5L0 11L-9 5Z', OL), s)}</g>`;
    return o;
  }
  const tuftP = (x, y, k) => `M${x - 7 * k} ${y}q-1 ${-8 * k} ${-6 * k} ${-12 * k}M${x} ${y}q0 ${-9 * k} ${1 * k} ${-15 * k}M${x + 7 * k} ${y}q1 ${-8 * k} ${6 * k} ${-12 * k}`;
  // GRASS: a patch of tall grass (~60 tall, 220 wide)
  function grassSide(s) {
    let o = shaded(E(0, -6, 110, 12), '#93C47D', P(E(0, 0, 110, 8), '#78AE5F'), s, 3.5);
    let t = ''; [-80, -44, -8, 28, 64, 92].forEach((x, i) => t += tuftP(x, -8, 2.4 + (i % 2) * 0.8));
    o += `<path d="${t}" fill="none" stroke="${OL}" stroke-width="${f2(9 / s)}" stroke-linecap="round"/><path d="${t}" fill="none" stroke="#6BBF59" stroke-width="${f2(4.5 / s)}" stroke-linecap="round"/>`;
    return o;
  }
  // RIVER from the side (~44 tall, 300 wide)
  const riverSide = s => shaded('M-150 -34Q-100 -42 -50 -34T50 -34T150 -34V0H-150Z', '#6FB2E0', P('M-150 -14H150V4H-150Z', '#4F97CC') + `<path d="M-120 -22q14 -6 28 0M-20 -24q14 -6 28 0M80 -22q14 -6 28 0" stroke="#fff" stroke-width="${f2(3.5 / s)}" fill="none" stroke-linecap="round"/>`, s);
  // MUD: a brown puddle (~34 tall, 220 wide)
  const mudSide = s => shaded('M-110 -8Q-104 -30 -60 -28Q-30 -40 10 -30Q60 -38 96 -24Q118 -16 104 -4Q90 0 60 0H-90Q-114 0 -110 -8Z', '#9C6B3F', P('M-120 -10H120V4H-120Z', '#7A4E25') + `<path d="${E(-30, -20, 16, 5)}${E(40, -22, 12, 4)}" fill="#B98A5A"/>`, s);
  // CAVE: a rocky hill with a dark opening (~180 tall, 260 wide)
  function caveSide(s) {
    const d = 'M-130 0Q-140 -60 -96 -110Q-60 -170 0 -172Q60 -170 100 -116Q140 -64 130 0Z';
    let o = shadow(0, -3, 136, 10);
    o += shaded(d, '#A8A39A', P('M40 -180Q140 -100 132 6H200V-180Z', '#8C877E') + `<path d="M-90 -100q20 -10 36 0M60 -136q16 -6 30 4M-40 -150q12 -6 24 0" stroke="#7A766E" stroke-width="${f2(4 / s)}" fill="none" stroke-linecap="round"/>`, s);
    o += shaded('M-50 0V-50Q-50 -96 0 -96Q50 -96 50 -50V0Z', '#2E2A26', P('M-50 0V-50Q-50 -96 0 -96L-8 -80Q-36 -76 -36 -40V0Z', '#45403A'), s);
    return o;
  }

  /* ================================================================ the things the lessons name: side (natural w x h, the art
     at s with (0, 0) on the ground under the middle) and top (seen from above; an animal or a person stays standing, as a map
     sign does) */
  const S = {
    table: { w: 340, h: 180, raw: (x, y, s) => drawTable(x, y, s) },
    plate: { w: 96, h: 16, raw: (x, y, s) => drawPlate(x, y, s, 'side') },
    ball: { w: 72, h: 72, raw: (x, y, s) => drawBall(x, y - 36 * s, 36 * s) },
    teddy: { w: 190, h: 222, raw: (x, y, s) => drawTeddy(x, y, s) },
    log: { w: 440, h: 112, top: 160, raw: (x, y, s) => drawLog(x - 17 * s, y, s) },
    girl: { w: 64, h: 112, raw: (x, y, s) => drawGirl(x, y, s) },
    hay: { w: 88, h: 60, raw: (x, y, s) => drawHay(x, y - 28 * s, s) },
    sheep: { w: 116, h: 90, raw: (x, y, s) => drawSheep(x, y, s) },
    cat: { w: 124, h: 132, f: catSide }, dog: { w: 132, h: 134, f: dogSide }, bird: { w: 100, h: 62, f: birdSide },
    house: { w: 210, h: 190, f: houseSide }, school: { w: 290, h: 222, f: schoolSide }, tree: { w: 196, h: 262, f: treeSide },
    palms: { w: 250, h: 266, f: palmsSide }, forest: { w: 320, h: 230, f: forestSide }, cow: { w: 230, h: 184, f: cowSide },
    hen: { w: 124, h: 112, f: henSide }, duck: { w: 92, h: 64, f: duckSide }, ducks: { w: 210, h: 70, f: ducksSide },
    fence: { w: 262, h: 110, f: s => fenceSide(s) }, box: { w: 200, h: 126, f: s => boxSide(s) }, bench: { w: 282, h: 146, f: benchSide },
    cube: { w: 100, h: 94, f: cubeSide }, block: { w: 160, h: 78, f: blockSide }, roof: { w: 170, h: 98, f: roofSide },
    giraffe: { w: 200, h: 310, f: giraffeSide }, camel: { w: 240, h: 196, f: camelSide }, wolf: { w: 230, h: 146, f: wolfSide },
    grandma: { w: 80, h: 132, f: grandmaSide }, car: { w: 214, h: 94, f: carSide }, cup: { w: 92, h: 72, f: cupSide },
    shop: { w: 228, h: 196, f: shopSide }, park: { w: 300, h: 216, f: parkSide }, pond: { w: 230, h: 66, f: pondSide },
    road: { w: 300, h: 30, f: roadSide }, 'parking lot': { w: 280, h: 158, f: parkingSide }, garden: { w: 260, h: 172, f: gardenSide },
    playground: { w: 300, h: 174, f: playgroundSide }, 'soccer field': { w: 300, h: 110, f: soccerSide }, grass: { w: 230, h: 56, f: grassSide },
    river: { w: 300, h: 42, f: riverSide }, mud: { w: 230, h: 40, f: mudSide }, cave: { w: 270, h: 172, f: caveSide },
  };
  // where a thing's top surface is (a share of its height, from the ground): a thing "on" it stands there
  const SURF = { table: 0.84, bench: 0.47, box: 1, hay: 0.96, log: 0.98, cube: 0.9, block: 0.9, house: 0, school: 0, fence: 0.75, car: 1, roof: 0 };
  // the room under a thing (a share of its height): a thing "under" it fits there
  const UNDER = { table: 0.7, bench: 0.42, tree: 0.38, palms: 0.4, car: 0 };

  /* ---------------- from above, in a box of about 100 x 100 centred on (0, 0) */
  const T = {};
  T.table = (s, o) => drawTable(0, 0, s * 0.3, 'top');
  T.plate = s => drawPlate(0, 0, s * 0.9, 'top');
  T.ball = s => drawBall(0, 0, 34 * s);
  T.house = s => drawHouseTop(0, 0, s * 0.9);
  T.palms = s => drawPalmTop(-14 * s, -10 * s, s * 0.52) + drawPalmTop(18 * s, 12 * s, s * 0.44);
  T.tree = s => drawTreeTop(0, 0, 42 * s);
  T.school = s => drawSchoolTop(0, 6 * s, s * 0.58);
  T.hay = s => drawHay(0, 0, s * 0.95);
  T.forest = s => drawTreeTop(-20 * s, -18 * s, 26 * s) + drawTreeTop(22 * s, -16 * s, 24 * s) + drawTreeTop(-18 * s, 22 * s, 24 * s) + drawTreeTop(20 * s, 22 * s, 27 * s);
  T.box = s => G(0, 0, s, `<path d="${RR(-38, -34, 84, 84, 6)}" fill="#3A2A1A" opacity=".15"/>` + shaded(RR(-42, -42, 84, 84, 6), '#E8BD80', P('M-42 30H42V42H-42Z', '#C99A5A', 'opacity=".6"') + P('M-9 -42H9V42H-9Z', '#C99A5A') + `<path d="M-42 0H-9M9 0H42" stroke="#B98040" stroke-width="${f2(3 / s)}"/>`, s));
  T.cup = s => G(0, 0, s, `<path d="${C(5, 6, 34)}" fill="#3A2A1A" opacity=".15"/>` + rope('M30 -2H48', 12, '#F6A04D', s) + shaded(C(0, 0, 34), '#F6A04D', P(C(6, 6, 34), '#D97F25') + P(C(-1, -1, 33), '#F6A04D'), s) + shaded(C(0, 0, 24), '#7A4E25', P(C(-6, -6, 24), '#9C6B3F'), s, 3.5));
  const cubeTop = (s, c) => { const [f, d, l] = COL[c] || COL.red; return G(0, 0, s, `<path d="${RR(-32, -28, 72, 72, 6)}" fill="#3A2A1A" opacity=".15"/>` + shaded(RR(-36, -36, 72, 72, 6), l, P('M-36 26H36V36H-36Z', d, 'opacity=".5"') + P(RR(-24, -24, 48, 48, 4), f, 'opacity=".55"'), s)); };
  T.cube = cubeTop;
  T.block = (s, c) => { const [f, d, l] = COL[c] || COL.red; return G(0, 0, s, `<path d="${RR(-44, -18, 96, 48, 6)}" fill="#3A2A1A" opacity=".15"/>` + shaded(RR(-48, -24, 96, 48, 6), l, P('M-48 14H48V24H-48Z', d, 'opacity=".5"') + P(RR(-38, -14, 76, 28, 4), f, 'opacity=".55"'), s)); };
  T.roof = s => drawHouseTop(0, 0, s * 0.78, undefined, false);
  T.bench = s => G(0, 0, s, `<path d="${RR(-44, -18, 96, 50, 6)}" fill="#3A2A1A" opacity=".15"/>` + [-20, -4, 12].map(y => shaded(RR(-48, y, 96, 12, 4), '#D98E4A', P(RR(-48, y + 8, 96, 4, 0), '#B06A2C'), s, 3.5)).join('') + shaded(RR(-48, -34, 96, 10, 4), '#B06A2C', '', s, 3.5));
  T.log = s => G(0, 0, s, `<path d="${RR(-48, -14, 100, 36, 18)}" fill="#3A2A1A" opacity=".15"/>` + shaded(RR(-52, -18, 92, 36, 6), '#8E5B2E', P('M-60 8H60V20H-60Z', '#6E431F') + `<path d="M-40 -6q10 -3 20 0t20 0M-30 6q10 -3 20 0" stroke="#57351A" stroke-width="${f2(2.6 / s)}" fill="none" stroke-linecap="round"/>`, s) + shaded(E(40, 0, 12, 18), '#F1CC93', `<path d="${E(40, 0, 6, 10)}" fill="none" stroke="#C48A50" stroke-width="${f2(2.4 / s)}"/>`, s, 3.5));
  // a fence all round (a pen) seen from above: the rails, a post at each corner and side
  T.pen = s => { const r = 44, posts = [[-r, -r], [0, -r], [r, -r], [-r, 0], [r, 0], [-r, r], [0, r], [r, r]];
    return G(0, 0, s, `<rect x="${-r + 3}" y="${-r + 6}" width="${2 * r}" height="${2 * r}" rx="6" fill="none" stroke="#3A2A1A" stroke-width="10" opacity=".12"/><rect x="${-r}" y="${-r}" width="${2 * r}" height="${2 * r}" rx="6" fill="rgba(255,255,255,.18)" stroke="${OL}" stroke-width="13"/><rect x="${-r}" y="${-r}" width="${2 * r}" height="${2 * r}" rx="6" fill="none" stroke="#C98A4A" stroke-width="6.5"/>` + posts.map(([x, y]) => shaded(RR(x - 7.5, y - 7.5, 15, 15, 3), '#E8B77A', '', s, 3.5)).join('')); };
  T.fence = s => G(0, 0, s, `<path d="M-48 4H48" stroke="#3A2A1A" stroke-width="12" opacity=".12"/>` + shaded(RR(-50, -5, 100, 10, 3), '#C98A4A', '', s, 3.5) + [-40, -14, 12, 38].map(x => shaded(RR(x - 6, -8, 12, 16, 3), '#E8B77A', '', s, 3.5)).join(''));
  T.road = s => G(0, 0, s, P('M-50 -30H50V30H-50Z', '#9A9AA0') + `<path d="M-50 -30H50M-50 30H50" stroke="#6E6E76" stroke-width="${f2(5 / s)}"/><path d="M-42 0H42" stroke="#fff" stroke-width="${f2(5 / s)}" stroke-dasharray="16 12"/>`);
  T['parking lot'] = s => G(0, 0, s, shaded(RR(-48, -40, 96, 80, 8), '#A9A9B0', `<path d="M-48 0H48M-16 -40V40M16 -40V40" stroke="#fff" stroke-width="${f2(3.5 / s)}"/>`, s) +
    [[-32, -20, '#E5484D'], [32, 20, '#3B7DD8'], [0, 20, '#FFD34D']].map(([x, y, c]) => G(x, y, 1, shaded(RR(-10, -15, 20, 30, 6), c, P(RR(-7, -9, 14, 7, 2), '#CFE8F7') + P(RR(-7, 4, 14, 5, 2), '#CFE8F7'), s, 3))).join(''));
  T.garden = s => G(0, 0, s, shaded(RR(-48, -42, 96, 84, 10), '#8E5B2E', [-24, 0, 24].map(y => `<path d="M-40 ${y}H40" stroke="#6E431F" stroke-width="${f2(10 / s)}" stroke-linecap="round"/>`).join('') +
    [[-30, -24, '#E5484D'], [-8, -24, '#FFD34D'], [14, -24, '#F07FB0'], [-30, 0, '#9B6BD6'], [-8, 0, '#F6A04D'], [-30, 24, '#FFD34D'], [-8, 24, '#E5484D']].map(([x, y, c]) => P(cloud(x, y, 7, 7, 5, 0.8), c, `stroke="${OL}" stroke-width="${f2(2.2 / s)}"`) + P(C(x, y, 2.4), '#FFF3C4')).join(''), s) + drawPalmTop(24, 10, 0.4));
  T.playground = s => G(0, 0, s, shaded(RR(-48, -44, 96, 88, 12), '#F3D9A0', P(C(26, 22, 16), '#F8E6BC'), s) +
    shaded('M-36 -30H-14V-22L4 26H-18L-30 -10Z', '#F6A04D', P('M-14 -22L4 26H-4L-20 -16Z', '#D97F25'), s, 3.5) + shaded(RR(-40, -38, 30, 12, 3), '#3B7DD8', '', s, 3.2) +
    `<path d="M14 -30H44" stroke="${OL}" stroke-width="${f2(11 / s)}" stroke-linecap="round"/><path d="M14 -30H44" stroke="#E5484D" stroke-width="${f2(6 / s)}" stroke-linecap="round"/>` + [22, 36].map(x => shaded(RR(x - 5, -20, 10, 14, 2), '#FFD34D', '', s, 3)).join(''));
  T['soccer field'] = s => G(0, 0, s, shaded(RR(-50, -36, 100, 72, 6), '#6BBF59', [-34, -14, 6, 26].map(x => P(`M${x} -40H${x + 10}V40H${x}Z`, '#5DAE45')).join('') + `<path d="${RR(-42, -28, 84, 56, 2)}M0 -28V28" fill="none" stroke="#fff" stroke-width="${f2(3 / s)}"/><circle r="11" fill="none" stroke="#fff" stroke-width="${f2(3 / s)}"/><path d="M-42 -12H-32V12H-42M42 -12H32V12H42" fill="none" stroke="#fff" stroke-width="${f2(3 / s)}"/>`, s));
  T.park = s => G(0, 0, s, shaded(RR(-48, -40, 96, 80, 16), '#B9DC95', '', s, 3.5) + `<path d="${E(18, 16, 22, 13)}" fill="#8EC8F0" stroke="${OL}" stroke-width="${f2(3.5 / s)}"/><path d="M8 12q6 -4 14 -1" stroke="#fff" stroke-width="${f2(3 / s)}" fill="none" stroke-linecap="round"/>` + drawTreeTop(-22, -14, 16) + drawTreeTop(10, -20, 13) + drawTreeTop(-24, 18, 12));
  T.pond = s => G(0, 0, s, `<path d="${cloud(4, 5, 46, 34, 9, 0.8)}" fill="#3A2A1A" opacity=".1"/>` + shaded(cloud(0, 0, 46, 34, 9, 0.8), '#8EC8F0', P(E(8, 10, 40, 26), '#6FB2E0') + `<path d="M-24 -10q10 -6 22 -2M6 -16q8 -4 16 0" stroke="#fff" stroke-width="${f2(3.5 / s)}" fill="none" stroke-linecap="round"/>`, s) + shaded('M14 8A10 8 0 1 0 30 4L20 6Z', '#6BBF59', '', s, 3));
  T.river = s => G(0, 0, s, P('M-50 -26Q-25 -34 0 -26T50 -26V26Q25 34 0 26T-50 26Z', '#6FB2E0') + `<path d="M-50 -26Q-25 -34 0 -26T50 -26M-50 26Q-25 34 0 26T50 26" fill="none" stroke="${OL}" stroke-width="${f2(4 / s)}"/><path d="M-34 -6q10 -6 20 0M8 8q10 -6 20 0" stroke="#fff" stroke-width="${f2(3.5 / s)}" fill="none" stroke-linecap="round"/>`);
  T.mud = s => G(0, 0, s, shaded(cloud(0, 0, 42, 30, 8, 0.85), '#9C6B3F', P(E(8, 10, 38, 22), '#7A4E25') + `<path d="${E(-12, -6, 10, 5)}${E(14, -12, 7, 4)}" fill="#B98A5A"/>`, s));
  T.grass = s => { let t = ''; [[-26, -16], [10, -22], [28, 4], [-20, 16], [4, 24], [-4, -2]].forEach(([x, y]) => t += tuftP(x, y, 1.1)); return G(0, 0, s, shaded(cloud(0, 0, 46, 38, 9, 0.8), '#A8D58E', P(E(6, 8, 42, 30), '#93C47D'), s, 3.5) + `<path d="${t}" fill="none" stroke="#4E8A35" stroke-width="${f2(4 / s)}" stroke-linecap="round"/>`); };
  T.cave = s => G(0, 0, s, `<path d="${cloud(5, 6, 44, 38, 8, 0.7)}" fill="#3A2A1A" opacity=".14"/>` + shaded(cloud(0, 0, 44, 38, 8, 0.7), '#A8A39A', P(cloud(8, 8, 40, 34, 8, 0.7), '#8C877E') + P(cloud(-3, -3, 38, 32, 8, 0.7), '#B5B0A7'), s) + shaded('M-18 38Q-18 14 0 14Q18 14 18 38Z', '#2E2A26', '', s, 3.5));
  T.shop = s => G(0, 0, s, `<path d="${RR(-40, -34, 92, 80, 6)}" fill="#3A2A1A" opacity=".15"/>` + shaded(RR(-46, -40, 92, 70, 6), '#C9CED6', P('M-46 -40H46V-30H-46Z', '#DDE1E7') + P(RR(-16, -26, 32, 22, 3), '#AEB4BE'), s) + shaded(`M-46 28H46V40${[...Array(6)].map(() => 'q-7.67 8 -15.33 0').join('')}Z`, '#fff', [0, 2, 4].map(i => P(`M${-46 + i * 15.33} 20h15.33v30h-15.33Z`, '#E5484D')).join(''), s, 3.5));
  T.car = s => G(0, 0, s, `<path d="${RR(-20, -38, 46, 84, 14)}" fill="#3A2A1A" opacity=".15"/>` + shaded(RR(-24, -44, 48, 88, 14), '#E5484D', P(RR(-24, 18, 48, 30, 0), '#C0333A', 'opacity=".5"'), s) + shaded(RR(-17, -26, 34, 16, 4), '#CFE8F7', '', s, 3) + shaded(RR(-17, 14, 34, 12, 4), '#CFE8F7', '', s, 3) + shaded(RR(-15, -8, 30, 20, 4), '#F27C80', '', s, 3));
  // standing things (animals, people, toys): their side picture, smaller, as a map sign
  const STAND = ['cow', 'sheep', 'hen', 'dog', 'cat', 'ducks', 'duck', 'bird', 'wolf', 'giraffe', 'camel', 'girl', 'grandma', 'teddy'];

  const ALIAS = { girls: 'girl', boy: 'girl', kid: 'girl', child: 'girl', granny: 'grandma', 'grandma\'s house': 'grandma', 'palm trees': 'palms', 'palm tree': 'palms', palm: 'palms', trees: 'forest', woods: 'forest', puppy: 'dog', kitten: 'cat', chicken: 'hen', bear: 'teddy', 'teddy bear': 'teddy', cubes: 'cube', blocks: 'block', 'parking lot': 'parking lot', field: 'soccer field', 'football field': 'soccer field', store: 'shop', lake: 'pond', mug: 'cup', bale: 'hay', rock: 'cave', sofa: 'bench', seat: 'bench', desk: 'table', chair: 'bench' };
  // a name -> { k: the drawing, c: a colour word or null }
  function kindOf(name) {
    let n = String(name == null ? '' : name).trim().toLowerCase(), c = null;
    const m = n.match(/^(red|blue|yellow|green|orange|purple|pink)\s+(.+)$/); if (m) { c = m[1]; n = m[2]; }
    n = ALIAS[n] || n;
    if (!S[n] && /s$/.test(n) && S[n.slice(0, -1)]) n = n.slice(0, -1);
    return { k: S[n] ? n : null, c };
  }
  const has = name => !!kindOf(name).k;
  const natural = name => { const K = kindOf(name); return K.k ? S[K.k] : null; };
  // the side picture of a thing: (x, y) = the ground under its middle, s = scale of its natural size
  function sideS(name, x, y, s, o = {}) {
    const K = kindOf(name), D = K.k && S[K.k]; if (!D) return '';
    if (K.k === 'box' && o.open) return G(x, y, s, boxSide(s, true, o.part || 'all'));
    if (K.k === 'fence' && o.part === 'back') return G(x, y, s, fenceSide(s, o.w || 262, true));
    if (K.k === 'fence' && o.w) return G(x, y, s, fenceSide(s, o.w));
    const inner = D.raw ? null : D.f(s, K.c || undefined);
    const body = D.raw ? D.raw(x, y, s) : G(x, y, s, inner);
    return o.flip ? `<g transform="translate(${f2(2 * x)} 0) scale(-1 1)">${body}</g>` : body;
  }
  // by height in px
  const side = (name, x, y, h, o) => { const D = natural(name); return D ? sideS(name, x, y, h / D.h, o) : ''; };
  // the top picture: (x, y) = middle, size = the square it fills
  function top(name, x, y, size) {
    const K = kindOf(name); if (!K.k) return '';
    if (T[K.k]) return `<g transform="translate(${f2(x)} ${f2(y)})">${T[K.k](size / 100, K.c || undefined)}</g>`;
    const D = S[K.k], s = Math.min(size * 0.92 / D.w, size * 0.86 / D.h);
    return sideS(name, x, y + D.h * s / 2, s);
  }

  window.AwsajTVArt = { OL, LW, INK, BL, OR, f2, G, SK, C, E, RR, cloud, shaded, P, shadow, rope, TX, esc, drawArrow, drawBlockArrow, drawTable, drawPlate, drawBall,
    drawTeddy, drawLog, drawEye, drawHouseTop, drawPalmTop, drawTreeTop, drawSchoolTop, drawGirl, drawHay, drawSheep, drawHand, tuftP, boxSide, fenceSide,
    S, T, SURF, UNDER, STAND, ALIAS, kindOf, has, natural, side, sideS, top };
})();
