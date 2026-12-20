/* Thermometer: the drawings (tools audit 18 Dec; Tim approved the mockup "Build it as shown"). Approved mockup:
   mockups/thermometer_mock.html (panels A-G), 34-thermometer-rebuild-before-after.png. The mockup's draw functions are here as
   they were: a clip-art upright thermometer (a thick dark outline, a glass tube with a shine, shaded red liquid, a bulb with a
   shine, a soft shadow), chunky ticks (the labelled ones longer), 26 px weight 800 labels, a light-blue band and a long zero
   line below 0; a friendly sun and a snowflake; arrows whose heads follow the curve; a readout bubble; chips; braces; the hand.
   window.AwsajThermoArt = { thermo(o), sun, flake, arrow, readout, chip, brace, hand, handle, TX, RR, C, fmt, f2 } is used by
   tk/thermometer.js. Every function returns an SVG string. Ids are made from o.id, so the same picture draws the same text
   (Show me compares a step's parts with the step before: only what changed animates). */
(function () {
  'use strict';
  const OL = '#2B211B', LW = 5;
  const C = { ink: '#1A1614', mut: '#6B6158', bl: '#1857b8', bk: '#0D47A1', o: '#FFD8B5', oe: '#E07A1F', ot: '#8A4A0B', g: '#CDEEDB', ge: '#1E8A4C',
    y: '#fde68a', ye: '#d4a514', red: '#E8392F', redd: '#B3201A', redl: '#FF9A8C', paper: '#F6F3EC', band: '#D6E8FF', neg: '#174A9C', hint: '#FFF4DC', hinte: '#E8D2A8', hintt: '#5A3D00' };
  const f2 = n => +(+n).toFixed(2);
  const MINUS = '−';
  const fmt = v => { const r = Math.round(v * 100) / 100; return r < 0 ? MINUS + (-r) : String(r); };
  const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const G = (x, y, s, inner, rot = 0) => `<g transform="translate(${f2(x)} ${f2(y)})${rot ? ` rotate(${rot})` : ''} scale(${s})">${inner}</g>`;
  const SK = (s, w = LW, c = OL) => `stroke="${c}" stroke-width="${f2(w / s)}" stroke-linejoin="round" stroke-linecap="round"`;
  const RR = (x, y, w, h, r) => `M${f2(x + r)} ${f2(y)}H${f2(x + w - r)}A${r} ${r} 0 0 1 ${f2(x + w)} ${f2(y + r)}V${f2(y + h - r)}A${r} ${r} 0 0 1 ${f2(x + w - r)} ${f2(y + h)}H${f2(x + r)}A${r} ${r} 0 0 1 ${f2(x)} ${f2(y + h - r)}V${f2(y + r)}A${r} ${r} 0 0 1 ${f2(x + r)} ${f2(y)}Z`;
  const TX = (x, y, t, { c = C.ink, sz = 22, w = 800, a = 'middle', halo = false, id = '' } = {}) => `<text${id ? ` data-id="${id}"` : ''} class="th-t" x="${f2(x)}" y="${f2(y)}" text-anchor="${a}" dominant-baseline="central" font-size="${sz}" font-weight="${w}" fill="${c}"${halo ? ` stroke="${halo === true ? C.paper : halo}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"` : ''}>${esc(t)}</text>`;

  /* an arrow with a head that follows the curve. bend > 0 curves to the left of travel. cls: the line gets cls-l, the head cls-h */
  function arrow(x1, y1, x2, y2, { c = C.bl, w = 6, bend = 0, head = 20, dash = '', halo = true, cls = '' } = {}) {
    const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy) || 1, nx = dy / L, ny = -dx / L;
    const cx = (x1 + x2) / 2 + nx * bend, cy = (y1 + y2) / 2 + ny * bend;
    let ux = x2 - cx, uy = y2 - cy; const ul = Math.hypot(ux, uy) || 1; ux /= ul; uy /= ul;
    const bx = x2 - ux * head, by = y2 - uy * head, px = -uy, py = ux, hw = head * 0.62;
    const ex = x2 - ux * head * 0.6, ey = y2 - uy * head * 0.6;
    const d = `M${f2(x1)} ${f2(y1)}Q${f2(cx)} ${f2(cy)} ${f2(ex)} ${f2(ey)}`;
    const h = `M${f2(x2)} ${f2(y2)}L${f2(bx + px * hw)} ${f2(by + py * hw)}L${f2(bx - px * hw)} ${f2(by - py * hw)}Z`;
    let o = '';
    if (halo) o += `<path d="${d}" fill="none" stroke="${C.paper}" stroke-width="${w + 7}" stroke-linecap="round"/><path d="${h}" fill="${C.paper}" stroke="${C.paper}" stroke-width="8" stroke-linejoin="round"/>`;
    o += `<path class="th-arc${cls ? ' ' + cls + '-l' : ''}" d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"${dash ? ` stroke-dasharray="${dash}"` : ''}/>`;
    o += `<path class="th-head${cls ? ' ' + cls + '-h' : ''}" d="${h}" fill="${c}" stroke="${c}" stroke-width="3" stroke-linejoin="round"/>`;
    return o;
  }

  /* ---------- THERMOMETER ----------
     cx = the middle of the tube; yt / yb = y of max / min; lv = the level of the red liquid (null: an empty tube, the bulb red).
     lab = a label every lab degrees (from min; and 0 when min < 0). ghost = an earlier level (dashed). noLab = labels hidden
     (the answer before its step). id = a name for this thermometer (clip ids, data-id of its liquid).
     Returns { s (all of it), Y (value -> y), cx, TW, BR, bcy, sx0 (the scale's left edge), capY, top } */
  function thermo(o) {
    const { cx, yt, yb, min, max, step, lab } = o, TW = o.tw || 25, BR = o.br || 44, BW = o.bw || 11, tk = o.tick !== false, id = o.id || 't';
    const Y = v => yb - (v - min) / (max - min) * (yb - yt);
    const capY = yt - 22, bcy = yb + BR + 16, jy = bcy - Math.sqrt(BR * BR - TW * TW);
    const outer = `M${cx - TW} ${f2(jy)}V${capY}A${TW} ${TW} 0 0 1 ${cx + TW} ${capY}V${f2(jy)}A${BR} ${BR} 0 1 1 ${cx - TW} ${f2(jy)}Z`;
    const bore = RR(cx - BW, capY - TW + 11, 2 * BW, bcy - (capY - TW + 11), BW);
    const idO = id + 'o', idB = id + 'b', id3 = id + 'c';
    let s = '', labs = '';
    const sx0 = cx + TW + 3, mk = Math.abs(Y(min + step) - Y(min));
    // a light-blue band behind the scale below zero
    if (min < 0 && tk) s += `<path d="${RR(sx0, Y(Math.min(0, max)), o.bandW || 92, Y(min) - Y(Math.min(0, max)) + 14, 10)}" fill="${C.band}"/>`;
    // the soft shadow
    s += `<ellipse cx="${cx + 4}" cy="${bcy + BR + 6}" rx="${f2(BR * 0.95)}" ry="7" fill="#3A2A1A" opacity=".13"/>`;
    // glass
    s += `<clipPath id="${idO}"><path d="${outer}"/></clipPath><path d="${outer}" fill="#F3FAFF"/>`;
    s += `<g clip-path="url(#${idO})"><rect x="${cx + TW - 11}" y="${capY - TW}" width="14" height="${f2(bcy - capY + TW)}" fill="#D3E8F8"/><circle cx="${cx + 10}" cy="${bcy + 10}" r="${BR}" fill="#D3E8F8"/><circle cx="${cx}" cy="${bcy}" r="${BR - 8}" fill="#F3FAFF"/></g>`;
    // the empty bore
    s += `<path d="${bore}" fill="#fff" stroke="#A9C8E2" stroke-width="2.5"/>`;
    // the liquid: one tall group (its own data-id, so a new level can slide from the old one), clipped to the bore
    const ly = Y(o.lv == null ? min - (max - min) * 0.04 : o.lv), tall = bcy - ly + (yb - yt) + 60;
    s += `<clipPath id="${idB}"><path d="${bore}"/></clipPath><g clip-path="url(#${idB})"><g data-id="liq-${id}" class="th-liq" data-lv="${o.lv == null ? '' : o.lv}">` +
      `<rect x="${cx - BW}" y="${f2(ly)}" width="${2 * BW}" height="${f2(tall)}" fill="${C.red}"/><rect x="${cx + BW - 6}" y="${f2(ly)}" width="6" height="${f2(tall)}" fill="${C.redd}"/>` +
      `<rect x="${cx - BW + 3.5}" y="${f2(ly + 5)}" width="4.5" height="${f2(Math.max(0, bcy - ly - 30))}" rx="2.2" fill="${C.redl}"/>` +
      `<line x1="${cx - BW}" y1="${f2(ly)}" x2="${cx + BW}" y2="${f2(ly)}" stroke="${C.redd}" stroke-width="3"/></g></g>`;
    // the bulb's liquid
    const r2 = BR - 10;
    s += `<clipPath id="${id3}"><circle cx="${cx}" cy="${bcy}" r="${r2}"/></clipPath><circle cx="${cx}" cy="${bcy}" r="${r2}" fill="${C.red}"/><g clip-path="url(#${id3})"><circle cx="${cx + 12}" cy="${bcy + 12}" r="${r2}" fill="none" stroke="${C.redd}" stroke-width="14"/></g><circle cx="${cx}" cy="${bcy}" r="${r2}" fill="none" stroke="${C.redd}" stroke-width="2.5"/>`;
    s += `<ellipse cx="${f2(cx - r2 * 0.38)}" cy="${f2(bcy - r2 * 0.4)}" rx="${f2(r2 * 0.26)}" ry="${f2(r2 * 0.17)}" transform="rotate(-35 ${f2(cx - r2 * 0.38)} ${f2(bcy - r2 * 0.4)})" fill="#fff" opacity=".9"/><circle cx="${f2(cx - r2 * 0.05)}" cy="${f2(bcy - r2 * 0.62)}" r="3" fill="#fff" opacity=".9"/>`;
    // the glass shine
    s += `<path d="M${cx - TW + 8} ${capY + 4}V${f2(jy - 4)}" stroke="#fff" stroke-width="6" stroke-linecap="round"/><path d="M${cx - TW + 6} ${capY - 10}Q${cx - TW + 9} ${capY - TW + 8} ${cx - 8} ${capY - TW + 6}" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>`;
    // an earlier level (dashed)
    if (o.ghost != null) { const gy = Y(o.ghost); s += `<line data-id="gh-${id}" x1="${cx - TW - 10}" y1="${f2(gy)}" x2="${cx + TW + 2}" y2="${f2(gy)}" stroke="${OL}" stroke-width="4" stroke-dasharray="7 6" stroke-linecap="round"/>`; }
    // the outline
    s += `<path d="${outer}" fill="none" ${SK(1, LW)}/>`;
    // ticks and labels on the right (chunky; the labelled ones longer); a long zero line when the scale goes below 0
    // labels that would touch: a smaller size, and in a very short picture every other label
    const labPx = Math.abs(Y(min + lab) - Y(min)), lsz = Math.round(Math.max(15, Math.min(o.lsz || 26, labPx * 0.92))), skip = labPx < 16 ? 2 : 1;
    if (tk) {
      const n = Math.round((max - min) / step), thin = mk < 9;
      let tks = '';
      for (let i = 0; i <= n; i++) {
        const v = Math.round((min + i * step) * 1e6) / 1e6, y = Y(v), L = Math.abs(((v - min) / lab) - Math.round((v - min) / lab)) < 1e-6 || (v === 0 && min < 0);
        if (v === 0 && min < 0) tks += `<line x1="${cx - TW - 14}" y1="${f2(y)}" x2="${sx0 + 38}" y2="${f2(y)}" stroke="${C.ink}" stroke-width="7" stroke-linecap="round"/>`;
        else tks += `<line x1="${sx0 + 3}" y1="${f2(y)}" x2="${sx0 + (L ? 32 : 18)}" y2="${f2(y)}" stroke="${L ? C.ink : '#3B322A'}" stroke-width="${L ? 6 : thin ? 3 : 4}" stroke-linecap="round"/>`;
        const li = Math.round((v - min) / lab);
        if (L && (skip === 1 || li % skip === 0 || v === 0) && !(o.noLab || []).some(x => Math.abs(x - v) < 1e-6)) labs += TX(sx0 + 42, y + 1, fmt(v), { sz: lsz, a: 'start', c: v < 0 ? C.neg : C.ink, halo: v < 0 ? C.band : C.paper, id: `lab-${id}-${v}` });
      }
      s += `<g data-id="tk-${id}">${tks}</g>`;
    }
    return { s: s + labs, Y, cx, TW, BR, bcy, sx0, capY, top: capY - TW, mk, lsz };
  }

  /* a small friendly sun and a snowflake */
  function sun(x, y, s = 1) {
    let r = ''; for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; r += `<line x1="${f2(Math.cos(a) * 21)}" y1="${f2(Math.sin(a) * 21)}" x2="${f2(Math.cos(a) * 29)}" y2="${f2(Math.sin(a) * 29)}" stroke="#F29B0C" stroke-width="5" stroke-linecap="round"/>`; }
    return G(x, y, s, r + `<circle r="16" fill="#FFD23F" stroke="${OL}" stroke-width="3.5"/><circle cx="-5.5" cy="-3" r="2.2" fill="${OL}"/><circle cx="5.5" cy="-3" r="2.2" fill="${OL}"/><path d="M-6 4Q0 10 6 4" fill="none" stroke="${OL}" stroke-width="2.6" stroke-linecap="round"/><circle cx="-10" cy="4" r="2.6" fill="#FF9F80" opacity=".8"/><circle cx="10" cy="4" r="2.6" fill="#FF9F80" opacity=".8"/>`);
  }
  function flake(x, y, s = 1) {
    let r = ''; for (let i = 0; i < 3; i++) { const a = i * 60; r += `<g transform="rotate(${a})"><line x1="0" y1="-20" x2="0" y2="20" /><path d="M-6 -15L0 -9L6 -15M-6 15L0 9L6 15"/></g>`; }
    return G(x, y, s, `<g stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none">${r}</g><g stroke="#3B82D6" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none">${r}</g>`);
  }

  /* a readout bubble with a tail pointing at (px, py) */
  function readout(x, y, txt, { px = null, py = null, c = C.bl, w = 118, h = 54, sz = 30, fill = '#fff' } = {}) {
    let t = '';
    if (px != null) { const side = px > x ? 1 : -1, bx = x + side * w / 2; t = `<path d="M${f2(bx - side * 2)} ${f2(y - 11)}L${f2(px)} ${f2(py)}L${f2(bx - side * 2)} ${f2(y + 11)}Z" fill="${fill}" stroke="${c}" stroke-width="4" stroke-linejoin="round"/>`; }
    return t + `<path d="${RR(x - w / 2, y - h / 2, w, h, 14)}" fill="${fill}" stroke="${c}" stroke-width="4"/>` + (px != null ? `<path d="M${f2(px > x ? x + w / 2 - 2 : x - w / 2 + 2)} ${f2(y - 9)}V${f2(y + 9)}" stroke="${fill}" stroke-width="6"/>` : '') + TX(x, y + 1, txt, { c, sz });
  }
  /* a chip label */
  function chip(x, y, txt, fill, edge, { w = null, sz = 21, c = C.ink, h = 38 } = {}) {
    const ww = w || String(txt).length * sz * 0.62 + 24;
    return `<path d="${RR(x - ww / 2, y - h / 2, ww, h, h / 2)}" fill="${fill}" stroke="${edge}" stroke-width="3"/>` + TX(x, y + 1, txt, { sz, c });
  }
  /* a curly brace along x = bx from y1 to y2 (y1 < y2), its point to the left (dir = -1) or the right (dir = 1) */
  function brace(bx, y1, y2, dir, c) {
    const m = (y1 + y2) / 2, k = 14 * dir, q = Math.min(14, (y2 - y1) / 4);
    return `<path d="M${f2(bx)} ${f2(y1)}q${k} 0 ${k} ${f2(q)}V${f2(m - q)}q0 ${f2(q)} ${k} ${f2(q)}q${-k} 0 ${-k} ${f2(q)}V${f2(y2 - q)}q0 ${f2(q)} ${-k} ${f2(q)}" transform="translate(${-k} 0)" fill="none" stroke="${c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`;
  }
  /* the hand (the mockup's pointing hand) */
  let _hid = 0;
  function hand(x, y, s = 1, rot = 0, { skin = '#FFDDBF', skinD = '#F2C29C', line = OL, cuff = '#F6B26B', shine = '#fff' } = {}) {
    const K = (w = LW) => SK(s, w, line);
    const hp = 'M-11 11A11 11 0 0 1 11 11V48C11 38 29 36 30 47C30 40 45 40 46 51C46 46 57 48 57 58V88Q55 106 38 108H6Q-9 106 -11 94V88Q-30 86 -36 68Q-40 54 -29 54Q-20 55 -11 66Z';
    let o = `<path d="${RR(-10, 104, 60, 18, 5)}" fill="${cuff}" ${K(4)}/>`; const id = 'thk' + (++_hid % 9);
    o += `<clipPath id="${id}"><path d="${hp}"/></clipPath><path d="${hp}" fill="${skin}"/><g clip-path="url(#${id})"><path d="M30 60Q44 58 60 62V112H30Z" fill="${skinD}"/></g><path d="${hp}" fill="none" ${K()}/>`;
    o += `<path d="M11 48V66M30 47V62M46 51V63M-11 66Q-4 74 2 86" fill="none" ${K(3)}/>`;
    o += `<path d="M-5 16Q-4 9 2 8" fill="none" stroke="${shine}" stroke-width="${f2(3.2 / s)}" stroke-linecap="round"/>`;
    return G(x, y, s, o, rot);
  }
  /* the round handle on the top of the red line (Try it): up / down chevrons */
  function handle(x, y) {
    return `<circle cx="${f2(x)}" cy="${f2(y)}" r="21" fill="#fff" stroke="${C.bl}" stroke-width="5"/><path d="M${f2(x - 7)} ${f2(y - 4)}L${f2(x)} ${f2(y - 12)}L${f2(x + 7)} ${f2(y - 4)}M${f2(x - 7)} ${f2(y + 4)}L${f2(x)} ${f2(y + 12)}L${f2(x + 7)} ${f2(y + 4)}" fill="none" stroke="${C.bl}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>`;
  }

  window.AwsajThermoArt = { thermo, sun, flake, arrow, readout, chip, brace, hand, handle, TX, RR, C, fmt, f2, esc, MINUS };
})();
