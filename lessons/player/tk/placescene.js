/* Kit tool: placescene (Position scene). New tool (Job 3, 13 Dec; design: Fable 5.2 brief). Its own file: tk/position.js stays as it is.
   What it does: shows where things are. A thing and a place (on, under, in, next to, in front of, behind, above, below the table,
   box, chair, bench ...), or places along a road or path (what comes first, what comes after), from the side or from above (a map).
   Why it was made: 401 lesson set-ups named placescene, and the Position tool only has one teddy and one table.
   Set-ups (as the lessons write them):
     { scene: 'table' | 'park' | 'classroom' | 'bedroom', items: [[thing, word, place], ...], ask: word | 'first' | 'after X' | a question, hide }
     A road or path: items [[place, 'on', 'road' | 'path'], ...] in order, path: [start, end], above: true (seen from above, a map).
   Two items with the same thing (a ball on the table and a ball under it): two balls; the ask word says which one is the answer.
   Touch (Try it): drag a thing to a dashed circle (it settles on the nearest); tap a thing = its position word shows (tap again: ?).
   On a road: tap a place = the walker goes there. Show me: find the place, find the thing, the word in blue; Why and Class echo. */
(function () {
  'use strict';
  const TK = window.AwsajTK, P1 = window.AwsajP1; if (!TK) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0', C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f';
  const SW = `stroke="${INK}" stroke-width="3" stroke-linejoin="round"`;
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const B = x => `<b>${esc(x)}</b>`;
  const lc = w => String(w == null ? '' : w).trim().toLowerCase();
  const cap = w => String(w).charAt(0).toUpperCase() + String(w).slice(1);
  const nm = w => ({ palms: 'palm trees', forest: 'trees', palm: 'palm tree', grandma: "Grandma's house", teddy: 'Teddy' })[lc(w)] || String(w);
  const the = w => /^[A-Z]/.test(nm(w)) ? nm(w) : 'the ' + nm(w);
  const is = w => /^(children|trees|forest|palms|ducks|apples|bananas|plums|pears|strawberries|bushes|cones)$/.test(lc(w)) ? 'are' : 'is';

  /* ---------------- pictures in a 100 x 100 box (the kit's own first: tools2 ICON, p1 MORE) */
  const OWN = {
    circle: c => `<circle cx="50" cy="54" r="38" fill="${c}" ${SW}/>`,
    'red cube': () => OWN.square('#e53935'), 'blue cube': () => OWN.square('#3b82f6'), 'green cube': () => OWN.square('#3fae5a'), 'yellow cube': () => OWN.square('#f5c518'),
    square: c => `<rect x="14" y="18" width="72" height="72" rx="4" fill="${c}" ${SW}/>`,
    rectangle: c => `<rect x="6" y="34" width="88" height="56" rx="4" fill="${c}" ${SW}/>`,
    triangle: c => `<path d="M50 12 L90 88 H10z" fill="${c}" ${SW}/>`,
    pencil: () => `<g transform="rotate(-35 50 50)"><rect x="12" y="40" width="62" height="20" fill="#f5c518" ${SW}/><path d="M74 40 L94 50 L74 60z" fill="#f1c9a0" ${SW}/><path d="M88 47 L94 50 L88 53z" fill="${INK}"/><rect x="4" y="40" width="10" height="20" rx="3" fill="#f28c28" ${SW}/></g>`,
    lollipop: () => `<rect x="47" y="50" width="6" height="46" fill="#fff" ${SW}/><circle cx="50" cy="34" r="28" fill="#e85d9b" ${SW}/><path d="M50 34 m-16 0 a16 16 0 1 0 16 -16" fill="none" stroke="#fff" stroke-width="5"/>`,
    cat: c => `<path d="M24 40 l6 -26 l16 16 h8 l16 -16 l6 26" fill="${c}" ${SW}/><ellipse cx="50" cy="52" rx="28" ry="24" fill="${c}" ${SW}/><ellipse cx="50" cy="84" rx="26" ry="12" fill="${c}" ${SW}/><circle cx="40" cy="48" r="4" fill="${INK}"/><circle cx="60" cy="48" r="4" fill="${INK}"/><path d="M46 58 q4 4 8 0" fill="none" ${SW}/>`,
    dog: c => `<ellipse cx="50" cy="54" rx="26" ry="24" fill="${c}" ${SW}/><ellipse cx="24" cy="50" rx="9" ry="20" fill="#7a4a24" ${SW}/><ellipse cx="76" cy="50" rx="9" ry="20" fill="#7a4a24" ${SW}/><circle cx="42" cy="48" r="4" fill="${INK}"/><circle cx="58" cy="48" r="4" fill="${INK}"/><ellipse cx="50" cy="62" rx="7" ry="5" fill="${INK}"/><ellipse cx="50" cy="88" rx="22" ry="9" fill="${c}" ${SW}/>`,
    bird: c => `<ellipse cx="50" cy="58" rx="32" ry="24" fill="${c}" ${SW}/><circle cx="72" cy="38" r="16" fill="${c}" ${SW}/><path d="M86 38 l12 4 l-12 4z" fill="#f5a623" ${SW}/><circle cx="75" cy="34" r="3" fill="${INK}"/>`,
    house: () => `<path d="M12 48 L50 14 L88 48z" fill="#c0504d" ${SW}/><rect x="20" y="48" width="60" height="44" fill="#f3d9a4" ${SW}/><rect x="42" y="64" width="16" height="28" fill="#8a5a2b" ${SW}/>`,
    school: () => `<path d="M8 44 L50 16 L92 44z" fill="#c0504d" ${SW}/><rect x="14" y="44" width="72" height="48" fill="#e8b973" ${SW}/><rect x="44" y="64" width="12" height="28" fill="#6b4423" ${SW}/><rect x="22" y="54" width="14" height="12" fill="#dff1ff" ${SW}/><rect x="64" y="54" width="14" height="12" fill="#dff1ff" ${SW}/><path d="M50 16 V4 h14 v8 h-14" fill="#e53935" ${SW}/>`,
    shop: () => `<rect x="14" y="36" width="72" height="56" fill="#fff" ${SW}/><path d="M10 36 h80 l-6 -16 h-68z" fill="#3b82f6" ${SW}/><rect x="24" y="52" width="24" height="18" fill="#dff1ff" ${SW}/><rect x="58" y="56" width="16" height="36" fill="#8a5a2b" ${SW}/>`,
    tree: () => `<rect x="44" y="58" width="12" height="34" fill="#8a5a2b" ${SW}/><circle cx="50" cy="40" r="28" fill="#5cb85c" ${SW}/>`,
    palms: () => `<path d="M46 92 q-2 -36 6 -60" fill="none" stroke="#8a5a2b" stroke-width="8"/><path d="M52 32 q-22 -10 -36 6 M52 32 q20 -14 36 2 M52 32 q-8 -20 -26 -20 M52 32 q10 -20 28 -18" fill="none" stroke="#2f9e44" stroke-width="7" stroke-linecap="round"/>`,
    forest: () => [18, 50, 82].map((x, i) => `<path d="M${x} ${16 + (i % 2) * 8} L${x + 18} 70 H${x - 18}z" fill="#2f9e44" ${SW}/><rect x="${x - 4}" y="70" width="8" height="20" fill="#8a5a2b"/>`).join(''),
    ducks: () => `<ellipse cx="50" cy="74" rx="44" ry="14" fill="#5bb8e8" ${SW}/>` + [30, 66].map(x => `<ellipse cx="${x}" cy="62" rx="14" ry="10" fill="#f5c518" ${SW}/><circle cx="${x + 10}" cy="50" r="7" fill="#f5c518" ${SW}/><path d="M${x + 16} 50 l7 2 l-7 2z" fill="#f28c28"/>`).join(''),
    wolf: () => `<path d="M26 34 l8 -22 l10 16 h12 l10 -16 l8 22" fill="#8d99a6" ${SW}/><ellipse cx="50" cy="52" rx="26" ry="22" fill="#8d99a6" ${SW}/><path d="M50 56 l-10 18 h20z" fill="#cfd6de" ${SW}/><circle cx="41" cy="46" r="4" fill="${INK}"/><circle cx="59" cy="46" r="4" fill="${INK}"/>`,
    grandma: () => `<circle cx="50" cy="28" r="16" fill="#f1c9a0" ${SW}/><path d="M34 22 q16 -18 32 0" fill="#d9d9d9" ${SW}/><path d="M30 92 l8 -46 h24 l8 46z" fill="#8e5bd6" ${SW}/>`,
    park: () => `<rect x="6" y="70" width="88" height="22" rx="8" fill="#9bd47a" ${SW}/><path d="M26 70 V34 M74 70 V34 M22 34 H78" stroke="${INK}" stroke-width="5"/><path d="M40 34 V56 M60 34 V56 M36 56 h28" stroke="${INK}" stroke-width="3"/>`,
    grass: () => `<rect x="6" y="64" width="88" height="28" rx="10" fill="#9bd47a" ${SW}/>` + [18, 34, 50, 66, 82].map(x => `<path d="M${x} 66 l-6 -18 M${x} 66 l0 -22 M${x} 66 l6 -18" stroke="#2f9e44" stroke-width="4" stroke-linecap="round"/>`).join(''),
    river: () => `<path d="M2 50 q24 -16 48 0 t48 0 v30 q-24 -16 -48 0 t-48 0z" fill="#5bb8e8" ${SW}/>`,
    mud: () => `<ellipse cx="50" cy="70" rx="44" ry="18" fill="#8a5a2b" ${SW}/><circle cx="34" cy="66" r="5" fill="#a9744a"/><circle cx="62" cy="74" r="6" fill="#a9744a"/>`,
    cave: () => `<path d="M4 92 Q16 20 50 16 Q84 20 96 92z" fill="#9aa5b1" ${SW}/><path d="M30 92 Q34 50 50 48 Q66 50 70 92z" fill="#2b2f36"/>`,
    cow: () => `<rect x="18" y="38" width="60" height="34" rx="14" fill="#fff" ${SW}/><circle cx="36" cy="52" r="7" fill="${INK}"/><circle cx="62" cy="60" r="6" fill="${INK}"/><rect x="72" y="26" width="22" height="22" rx="8" fill="#fff" ${SW}/><path d="M24 72 v18 M70 72 v18" ${SW}/>`,
    cone: () => `<path d="M50 6 L78 84 H22z" fill="#f28c28" ${SW}/><path d="M38 44 h24 l5 14 h-34z" fill="#fff"/><rect x="12" y="84" width="76" height="12" rx="4" fill="#f28c28" ${SW}/>`,
    bush: () => `<circle cx="32" cy="62" r="24" fill="#3fae5a" ${SW}/><circle cx="68" cy="62" r="24" fill="#3fae5a" ${SW}/><circle cx="50" cy="44" r="26" fill="#4cbf68" ${SW}/>`,
    pond: () => `<ellipse cx="50" cy="70" rx="46" ry="20" fill="#5bb8e8" ${SW}/>`,
    sun: () => `<circle cx="50" cy="50" r="22" fill="#ffc21a" stroke="#f28c28" stroke-width="3"/>` + Array.from({ length: 8 }, (_, i) => `<path d="M50 14 v-10" stroke="#ffc21a" stroke-width="6" stroke-linecap="round" transform="rotate(${i * 45} 50 50)"/>`).join(''),
  };
  const COL = { ball: '#3b82f6', teddy: '#9c6b3f', cat: '#f28c28', dog: '#c98a4a', duck: '#f5c518', frog: '#3fae5a', car: '#e53935', bird: '#4a90e2', square: '#3b82f6', circle: '#f5c518', triangle: '#e53935', cube: '#e53935', star: '#f5c518', apple: '#e53935' };
  const ALIAS = { trees: 'forest', palm: 'palms', children: 'child', 'palm tree': 'palms', 'palm trees': 'palms', playground: 'slide' };
  function pic(kind, x, y, s) {
    const k0 = lc(kind), k = ALIAS[k0] || k0, T2 = (window.AwsajTools2 || {}).ICON || {};
    const c = (OWN[k] && window.AwsajSlide && window.AwsajSlide.shapeCol(k)) || COL[k] || (P1 ? P1.kindCol(k) : '#e53935');
    let body = (window.AwsajSlide && window.AwsajSlide.art(k, c)) || (OWN[k] ? OWN[k](c) : T2[k] ? T2[k](c) : null);
    if (body) return `<svg x="${x}" y="${y}" width="${s}" height="${s}" viewBox="0 0 100 100" overflow="visible">${body}</svg>`;
    if (P1 && P1.hasKind(k)) return P1.pic(k, c, x, y, s);
    const mp = window.AwsajMapPics && window.AwsajMapPics(k); if (mp) return `<svg x="${x}" y="${y}" width="${s}" height="${s}" viewBox="0 0 100 100" overflow="visible">${mp()}</svg>`;
    // a sign with the word (a place the kit has no picture of)
    return `<g><rect x="${x + s * 0.06}" y="${y + s * 0.3}" width="${s * 0.88}" height="${s * 0.4}" rx="10" fill="#fff" ${SW}/><text x="${x + s / 2}" y="${y + s * 0.58}" text-anchor="middle" font-size="${Math.min(26, s * 0.8 / Math.max(3, k.length) * 1.6)}" font-weight="800" fill="${INK}">${esc(kind)}</text></g>`;
  }

  /* ---------------- the places around a reference thing (feet x, y; scale; drawn behind it) */
  const W = 760, H = 560, FLOOR = 470;
  const REF = {                     // x0, x1, top (the surface), the floor; under: room under it
    cone: { w: 130, top: 300, pic: 'cone' }, bush: { w: 220, top: 300, pic: 'bush' }, tree: { w: 220, top: 200, pic: 'tree' },
    table: { w: 320, top: 290, under: true }, chair: { w: 170, top: 330, under: true, back: true }, bench: { w: 300, top: 360, under: true },
    box: { w: 220, top: 340 }, school: { w: 300, top: 220, pic: 'school' }, bus: { w: 340, top: 300, pic: 'bus' }, swing: { w: 220, top: 230, pic: 'swing', under: true },
    slide: { w: 240, top: 260, pic: 'slide' }, pond: { w: 340, top: 392, pic: 'pond' }, door: { w: 150, top: 200 }, cup: { w: 120, top: 380 }, fence: { w: 330, top: 385, pic: 'fence' }, hay: { w: 230, top: 340, s: 240, pad: 29 }, log: { w: 230, top: 372, s: 240, pad: 38 },
  };
  const SING = { cones: 'cone', trees: 'tree', boxes: 'box', chairs: 'chair', bushes: 'bush' };
  function refOf(name, cx = W / 2, sc = 1) {
    const k0 = lc(name), k = SING[k0] || k0, r = REF[k] || { w: 200, top: 330, pic: k }, w = r.w * sc;
    return Object.assign({}, r, { k, two: !!SING[k0], name: String(name), x0: cx - w / 2, x1: cx + w / 2, cx, w, sc, floor: FLOOR, top: FLOOR - (FLOOR - r.top) * sc });
  }
  // the reference things of a scene: each its own part of the picture (a chair on the left, a box on the right)
  function refsOf(s) { const n = s.refs.length, sc = s.split ? (n > 2 ? 0.8 : 0.95) : n > 1 ? 0.62 : 1; return s.refs.map((r, j) => refOf(r, W * (j + 0.5) / n, sc)); }
  function spotXY(R, w, n) {
    const k = R.sc, o = (q) => Object.assign(q, { s: q.s * k });
    const own = /^(table|chair|bench|box|swing|slide|bus|door)$/.test(R.k), z = R.s ? R.s * k : Math.min(R.w, R.floor - R.top + 20);   // z: how big the picture of the reference thing is
    switch (w) {
      case 'on': return o({ x: R.cx, y: R.top, s: 1 });
      case 'under': case 'below': return R.under ? o({ x: R.cx, y: R.floor, s: 0.85 }) : o({ x: R.cx, y: R.floor + 70 * k, s: 0.85, low: true });
      case 'in': if (R.k === 'fence') return o({ x: R.cx, y: R.floor - 8, s: 1.35, back: true }); if (R.k !== 'box') return o({ x: R.cx, y: R.k === 'pond' ? R.floor - 12 * k : R.floor - z * 0.42, s: 0.8 });
        return o({ x: R.cx, y: R.top + 36 * k, s: 0.9, inside: true });
      case 'next to': return o({ x: R.x1 + 100 * k, y: R.floor, s: 1 });
      case 'in front of': return o({ x: R.cx + 30 * k, y: R.floor + 70 * k, s: 1.15 });
      case 'behind': if (!own) return o({ x: R.cx - z * (R.k === 'tree' ? 0.2 : 0.36), y: R.floor - 12, s: 0.95, back: true });
        return o({ x: R.cx - 40 * k, y: R.top + 30 * k, s: 0.75, back: true });
      case 'above': return o({ x: R.cx, y: R.top - 150 * k, s: 0.9 });
      case 'between': return o({ x: R.cx, y: R.floor, s: 1 });
      default: return o({ x: R.x0 - 100 * k, y: R.floor, s: 1 });
    }
  }
  // Show me: the picture is cut to the things in it, so they are big (the same cut on every step)
  function cropOf(s) {
    const B = [W, H, 0, 0], add = (x0, y0, x1, y1) => { B[0] = Math.min(B[0], x0); B[1] = Math.min(B[1], y0); B[2] = Math.max(B[2], x1); B[3] = Math.max(B[3], y1); }, RS = refsOf(s);
    RS.forEach(R => add(R.x0 - 30 - (R.two ? 170 * R.sc : 0), R.top - (R.k === 'chair' ? 160 : R.k === 'bench' ? 90 : R.k === 'box' ? 50 : 30), R.x1 + 30 + (R.two ? 170 * R.sc : 0), R.floor + 24));
    s.things.forEach(t => { const q = spotXY(RS[t.r], t.w), z = 130 * q.s, x = Math.min(W - 90, Math.max(90, q.x)); add(Math.min(q.x - z / 2 - 16, x - 90), q.y - z - 18, Math.max(q.x + z / 2 + 16, x + 90), Math.min(H, q.y + 56)); });
    let x0 = Math.max(0, B[0]), x1 = Math.min(W, B[2]), y0 = Math.max(0, B[1]), y1 = Math.min(H, B[3]); const w = Math.max(x1 - x0, (y1 - y0) * 1.25); x0 = Math.max(0, (x0 + x1) / 2 - w / 2); x1 = Math.min(W, x0 + w); return [x0, y0, x1 - x0, y1 - y0].map(v => +v.toFixed(1));
  }
  const WORDS = ['on', 'under', 'in', 'next to', 'in front of', 'behind', 'above'];

  function refSVG(R, open) {
    if (R.two) { const d = 170 * R.sc, one = x => refSVG(Object.assign({}, R, { two: false, cx: x, x0: x - R.w / 2, x1: x + R.w / 2 }), open); return one(R.cx - d) + one(R.cx + d); }
    const st = `fill="#c98a4a" ${SW}`;
    if (R.k === 'table') return `<rect x="${R.x0}" y="${R.top}" width="${R.w}" height="24" rx="6" ${st}/><rect x="${R.x0 + 16}" y="${R.top + 24}" width="22" height="${R.floor - R.top - 24}" ${st}/><rect x="${R.x1 - 38}" y="${R.top + 24}" width="22" height="${R.floor - R.top - 24}" ${st}/>`;
    if (R.k === 'chair') return `<rect x="${R.x1 - 26}" y="${R.top - 140}" width="22" height="160" ${st.replace("#c98a4a", "#2f6fd0")}/><rect x="${R.x0}" y="${R.top}" width="${R.w}" height="22" rx="5" ${st.replace("#c98a4a", "#2f6fd0")}/><rect x="${R.x0 + 8}" y="${R.top + 22}" width="18" height="${R.floor - R.top - 22}" ${st.replace("#c98a4a", "#2f6fd0")}/><rect x="${R.x1 - 26}" y="${R.top + 22}" width="18" height="${R.floor - R.top - 22}" ${st.replace("#c98a4a", "#2f6fd0")}/>`;      // blue, as on the slides
    if (R.k === 'bench') return `<rect x="${R.x0}" y="${R.top - 70}" width="${R.w}" height="18" rx="5" ${st}/><rect x="${R.x0}" y="${R.top}" width="${R.w}" height="20" rx="5" ${st}/><rect x="${R.x0 + 20}" y="${R.top + 20}" width="16" height="${R.floor - R.top - 20}" fill="#555"/><rect x="${R.x1 - 36}" y="${R.top + 20}" width="16" height="${R.floor - R.top - 20}" fill="#555"/>`;
    if (R.k === 'box') return open ? `<path d="M${R.x0} ${R.top} l-30 -40 M${R.x1} ${R.top} l30 -40" stroke="#b0743c" stroke-width="10" stroke-linecap="round"/><rect x="${R.x0}" y="${R.top}" width="${R.w}" height="${R.floor - R.top}" fill="#d9a05b" ${SW}/>`
      : `<rect x="${R.x0}" y="${R.top}" width="${R.w}" height="${R.floor - R.top}" fill="#d9a05b" ${SW}/><rect x="${R.x0 - 8}" y="${R.top - 4}" width="${R.w + 16}" height="22" fill="#c98a4a" ${SW}/>`;
    if (R.k === 'swing') return `<path d="M${R.x0} ${R.floor} L${R.x0 + 30} ${R.top - 40} H${R.x1 - 30} L${R.x1} ${R.floor}" fill="none" stroke="#3b82f6" stroke-width="10"/><path d="M${R.cx - 40} ${R.top - 40} V${R.top + 60} M${R.cx + 40} ${R.top - 40} V${R.top + 60}" stroke="${INK}" stroke-width="3"/><rect x="${R.cx - 50}" y="${R.top + 60}" width="100" height="14" rx="4" fill="#e53935" ${SW}/>`;
    if (R.k === 'slide') return `<path d="M${R.x0 + 40} ${R.floor} V${R.top - 20} M${R.x0 + 80} ${R.floor} V${R.top - 20}" stroke="${INK}" stroke-width="5"/><path d="M${R.x0 + 80} ${R.top - 10} L${R.x1} ${R.floor - 10}" stroke="#e53935" stroke-width="18" stroke-linecap="round"/>`;
    if (R.k === 'bus') return `<rect x="${R.x0}" y="${R.top}" width="${R.w}" height="${R.floor - R.top - 30}" rx="24" fill="#ffd23f" ${SW}/>` + [0, 1, 2, 3].map(i => `<rect x="${R.x0 + 24 + i * 76}" y="${R.top + 20}" width="56" height="44" rx="8" fill="#dff1ff" ${SW}/>`).join('') + `<circle cx="${R.x0 + 70}" cy="${R.floor - 26}" r="24" fill="#333"/><circle cx="${R.x1 - 70}" cy="${R.floor - 26}" r="24" fill="#333"/>`;
    if (R.k === 'fence') { const n = 7, d = (R.w - 30) / (n - 1); return [28, 58].map(y => `<rect x="${R.x0}" y="${R.top + y * R.sc}" width="${R.w}" height="11" fill="#c98a4b" ${SW}/>`).join('') + Array.from({ length: n }, (_, i) => { const x = R.x0 + 4 + i * d; return `<path d="M${x} ${R.floor} V${R.top + 16} l11 -14 l11 14 V${R.floor} Z" fill="#e3b078" ${SW}/>`; }).join(''); }
    if (R.k === 'pond') return `<ellipse cx="${R.cx}" cy="${R.floor - 34 * R.sc}" rx="${R.w / 2}" ry="${44 * R.sc}" fill="#5bb8e8" ${SW}/>`;
    if (R.k === 'door') return `<rect x="${R.x0}" y="${R.top}" width="${R.w}" height="${R.floor - R.top}" fill="#8a5a2b" ${SW}/><circle cx="${R.x1 - 24}" cy="${(R.top + R.floor) / 2}" r="8" fill="#f5c518"/>`;
    const s = R.s ? R.s * R.sc : Math.min(R.w, R.floor - R.top + 20);
    return pic(R.pic || R.k, R.cx - s / 2, R.floor - s + (R.pad || 0) * R.sc, s);
  }

  /* ---------------- the set-up */
  function parse(cfg) {
    const items = (Array.isArray(cfg.items) ? cfg.items : []).filter(x => Array.isArray(x) && x.length >= 3).map(x => [String(x[0]), lc(x[1]), String(x[2])].concat(x.length > 3 ? [String(x[3])] : []));
    const isPath = Array.isArray(cfg.path) || (items.length > 1 && items.every(x => /^(road|path)$/.test(lc(x[2]))));
    const ask = String(cfg.ask == null ? '' : cfg.ask);
    // left of / right of / between two things: a row on a table, seen from the class (18 Dec)
    const LR = /^(?:to the )?(left|right)(?: of)?$|^between$/;
    if (items.length === 1 && LR.test(items[0][1]) && (items[0][1] !== 'between' || items[0][3] != null)) {
      const [t, w0, r1] = items[0], w = w0 === 'between' ? 'between' : w0.match(/left|right/)[0], r2 = String(cfg.items[0][3] || '');
      const row = w === 'left' ? [t, r1] : w === 'right' ? [r1, t] : [r1, t, r2];
      const a = lc(ask).replace(/^(?:to the )?(left|right)(?: of)?$/, '$1');
      return { m: 'lr', row, ti: row.indexOf(t), t, w, refs: w === 'between' ? [r1, r2] : [r1], ask: a, ans: a === w || (!a && w) ? 0 : -1, seen: {}, lit: [] };
    }
    if (isPath) return { m: 'path', places: items.map(x => x[0]), road: lc((items[0] || [])[2]) || 'road', above: !!cfg.above, ask: lc(ask), at: 0, seen: {}, lit: [] };
    if (items.length) {
      // one picture each when the places would crowd one thing (in, on and behind the same box): A, B, C side by side
      const split = items.length >= 3 || (items.length > 1 && items.some(x => x[1] === 'in'));
      const refs = split ? items.slice(0, 3).map(x => x[2]) : [...new Set(items.map(x => x[2]))].slice(0, 2);
      const things = (split ? items.slice(0, 3) : items.filter(x => refs.includes(x[2]))).map((x, i) => ({ k: x[0], w: x[1], r: split ? i : refs.indexOf(x[2]), i }));
      // the asked words (one, or a list: "in, behind, on"); a thing's name asks where that thing is
      const asks = lc(ask).split(/\s*,\s*/).filter(Boolean);
      let ans = asks.map(a => things.findIndex(t => t.w === a)).filter(i => i >= 0);
      if (!ans.length && things.length === 1 && lc(things[0].k) === lc(ask)) ans = [0];
      return { m: 'spot', split, refs, things, ask: lc(ask), ans: [...new Set(ans)], seen: {}, lit: [], open: things.some(t => t.w === 'in') };
    }
    // only a question: the two things it names, in a row (no Show me: the picture is on the slide)
    const m = ask.match(/(?:the|a)\s+(\w+)\s+.*?(?:the|a)\s+(\w+)\?*$/i);
    return { m: 'row', names: m ? [m[1], m[2]] : ['ball', 'box'], ask, seen: {}, lit: [] };
  }

  const def = {
    key: 'placescene', title: 'Position scene', icon: '🧭', place: 'tab', kit: 'Shapes', headH: 0, winId: 'p-place', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) { const s = parse(cfg || {}); s.rev = {}; s.hide = (cfg || {}).hide !== false; return s; },
    fix(ctx) { const s = ctx.s; s.rev = s.rev || {}; s.lit = s.lit || []; s.seen = s.seen || {}; },
    hideAnswer(cfg) { return Object.assign({}, cfg, { hide: true }); },
    read() { return []; },
    controls(ctx) {
      const s = ctx.s;
      return [{ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const n = JSON.parse(ctx.start || 'null'); if (n) Object.keys(n).forEach(k => { if (k !== 'ink') s[k] = n[k]; }); s.all = false; } }];
    },
    shows(ctx) { const s = ctx.s, out = []; if (s.m === 'lr') { if (s.seen[s.ti] || !s.hide || s.all) out.push(s.w); return out; } if (s.m === 'spot') s.things.forEach((t, i) => { if (s.seen[i] || !s.hide || (s.all && s.ans.includes(i))) out.push(t.w); }); return out; },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx, P) {
      const s0 = JSON.parse(ctx.start || 'null'), SM = window.AwsajSM; if (!s0 || !PLAN[s0.m]) return null;
      if (s0.m === 'path' && !s0.ask && SM && P && P.text) { const Q = SM.info(P).low; if (/going|leads|end of/.test(Q)) s0.ask = 'end'; else if (/way (from|to)|then (the )?(school|grandma)/.test(Q)) s0.ask = 'way'; const L = s0.places[s0.places.length - 1], A = SM.info(P).answer.toLowerCase(); if (s0.ask === 'end' && A && !A.includes(lc(L))) return null; }
      const p = PLAN[s0.m](s0); if (!p || !SM) return p;
      const d = SM.demo(ctx, Object.assign({ kind: s0.m === 'spot' ? 'where is it' : s0.m === 'lr' ? (s0.w === 'between' ? 'between' : 'left or right') : 'along the road' }, p)); return d && Object.assign(d, { hidden: true });
    },
    draw(ctx) {
      const s = ctx.s, g = DRAW[s.m](ctx, s), h = s.m === 'path' ? 420 : H, bx = s.m === 'spot' && ctx.mode === 'show' ? cropOf(s) : [0, 0, W, h];
      ctx.v.box.innerHTML = `<svg viewBox="${bx.join(' ')}" xmlns="${NS}" style="overflow:hidden" role="img" aria-label="Position scene">${g}</svg>`;
      size(ctx, bx[2], bx[3]);
    },
    parts: '[data-th], [data-sp], [data-pl]',
    partLabel: (ctx, el) => el.dataset.sp != null ? 'A place' : el.dataset.pl != null ? 'A place on the road' : 'A thing',
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, q = x => el.closest && el.closest(x);
      const th = q('[data-th]'), sp = q('[data-sp]'), pl = q('[data-pl]');
      if (s.m === 'spot') {
        if (th) { const i = +th.dataset.th; return ctx.act(() => { s.seen[i] = !s.seen[i]; s.pick = i; }); }
        if (sp && s.things.length === 1) return ctx.act(() => { s.things[0].w = sp.dataset.sp; s.seen = {}; });
      }
      if (s.m === 'lr' && th) { const i = +th.dataset.th; if (i === s.ti) return ctx.act(() => { s.seen[i] = !s.seen[i]; }); return; }
      if (s.m === 'path' && pl) return ctx.act(() => { s.at = +pl.dataset.pl; s.seen[s.at] = true; });
      if (s.m === 'row' && th) return ctx.act(() => { s.names.reverse(); });
    },
    mount(ctx) {
      if (!window.AwsajW1 || !window.AwsajW1.gestures) return;
      const near = (p, i) => { const s = ctx.s, R = refsOf(s)[s.things[i].r]; let b = null, bd = 1e9; WORDS.forEach(w => { if (w === 'in' && R.k !== 'box') return; const q = spotXY(R, w); const d = Math.hypot(p[0] - q.x, p[1] - (q.y - 60 * q.s)); if (d < bd) { bd = d; b = w; } }); return b; };
      window.AwsajW1.gestures(ctx, {
        grab: el => { const s = ctx.s, t = el.closest && el.closest('[data-th]'); return s.m === 'spot' && t ? { i: +t.dataset.th } : null; },
        over: (ref, p) => { const s = ctx.s, w = near(p, ref.i); return { text: s.hide && !s.seen[ref.i] ? 'Put it here' : `${w} ${the(s.refs[s.things[ref.i].r])}`, go: true }; },
        drop: (ref, p) => { const s = ctx.s, w = near(p, ref.i); if (!w || s.things[ref.i].w === w) return ctx.draw(); ctx.act(() => { s.things[ref.i].w = w; s.seen[ref.i] = false; }); },
        noRing: () => true,
      });
    },
    summary: ctx => ({ m: ctx.s.m }),
    help: [{ demo: 'drag', say: 'Drag the thing to a new place. Tap it to see the word.', show: () => ({ pts: [] }) }],
    tips: ['Ask "Where is the ball?" Students answer in a full sentence: "The ball is under the table."', 'Give directions: "Put the cat in the box."'],
    coach: [HELPBTN],
    parse, refOf, refsOf, spotXY,
  };

  /* ---------------- drawing */
  const DRAW = {
    lr(ctx, s) {
      const n = s.row.length, z = n > 2 ? 150 : 180, gap = (W - 120 - n * z) / Math.max(1, n - 1), TOP = 330;
      let g = `<rect x="0" y="0" width="${W}" height="${H}" fill="#eef6fd"/><rect x="0" y="${FLOOR + 20}" width="${W}" height="${H - FLOOR - 20}" fill="#e9dfcf"/>`;
      g += `<rect x="40" y="${TOP}" width="${W - 80}" height="22" rx="6" fill="#c98a4a" ${SW}/><rect x="70" y="${TOP + 22}" width="20" height="${FLOOR + 20 - TOP - 22}" fill="#c98a4a" ${SW}/><rect x="${W - 90}" y="${TOP + 22}" width="20" height="${FLOOR + 20 - TOP - 22}" fill="#c98a4a" ${SW}/>`;
      const show = ctx.mode === 'show', on = s.seen[s.ti] || !s.hide || s.all;
      s.row.forEach((k, i) => {
        const x = 60 + i * (z + gap), y = TOP - z - 4, lit = s.lit.includes(i), me = i === s.ti, A = me && (s.all || (show && s.seen[i]));
        g += `<g data-th="${i}"><rect class="w2-hit" x="${x - 8}" y="${y - 8}" width="${z + 16}" height="${z + 16}" rx="18" fill="${lit ? C_Y : 'transparent'}" stroke="${A ? BLUE : lit ? C_YB : 'none'}" stroke-width="${A ? 7 : 6}"/>${pic(k, x, y, z)}</g>`;
        g += `<text x="${x + z / 2}" y="${TOP + 56}" text-anchor="middle" font-size="28" font-weight="800" fill="${INK}" pointer-events="none">${esc(k)}</text>`;
      });
      // left and right arrows under the table (the class's left), the left hand in the corner
      const ly = FLOOR + 56, lw = s.w === 'left' && on, rw = s.w === 'right' && on;
      const arr = (x0, x1, c, t) => `<path data-ar="${t}" d="M${x0} ${ly} H${x1} m0 0 ${x1 < x0 ? 'l18 -14 m-18 14 l18 14' : 'l-18 -14 m18 14 l-18 14'}" stroke="${c}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="${(x0 + x1) / 2}" y="${ly - 14}" text-anchor="middle" font-size="28" font-weight="800" fill="${c}">${t}</text>`;
      if (s.w !== 'between') g += `<g pointer-events="none">${arr(W / 2 - 30, 140, lw ? BLUE : GREY, 'left')}${arr(W / 2 + 30, W - 140, rw ? BLUE : GREY, 'right')}</g>`;
      if (s.w !== 'between' && s.lit.includes('hand')) g += `<g pointer-events="none"><path data-hand="1" d="M26 84 V52 Q26 44 32 44 V18 Q32 12 38 12 Q43 12 43 18 V40 V12 Q43 6 49 6 Q55 6 55 12 V40 V14 Q55 8 61 8 Q66 8 66 14 V42 V22 Q66 17 71 17 Q76 17 76 22 V56 H96 Q103 56 103 63 Q103 69 96 69 H80 Q76 84 66 84 Z" fill="#f1c9a0" ${SW}/><text x="18" y="112" font-size="22" font-weight="800" fill="${INK}">your left hand</text></g>`;
      if (on) { const x = 60 + s.ti * (z + gap) + z / 2; g += `<g data-wd="0" pointer-events="none"><rect x="${x - 80}" y="${TOP - z - 66}" width="160" height="44" rx="12" fill="#fff" stroke="${s.all || show ? BLUE : '#b9c2cc'}" stroke-width="${s.all || show ? 4 : 2.5}"/><text x="${x}" y="${TOP - z - 34}" text-anchor="middle" font-size="26" font-weight="800" fill="${s.all || show ? BLUE : INK}">${esc(s.w)}</text></g>`; }
      return g;
    },
    spot(ctx, s) {
      const RS = refsOf(s), Rof = t => RS[t.r];
      let g = `<rect x="0" y="0" width="${W}" height="${FLOOR}" fill="#eef6fd"/><rect x="0" y="${FLOOR}" width="${W}" height="${H - FLOOR}" fill="#e9dfcf"/>`;
      // dashed circles: the places a single thing can go (Try it)
      if (s.things.length === 1 && ctx.mode !== 'show') { const R = RS[0]; WORDS.forEach(w => { if (w === 'in' && R.k !== 'box') return; if (w === s.things[0].w) return; const q = spotXY(R, w); g += `<g data-sp="${w}"><circle cx="${q.x}" cy="${q.y - 60 * q.s}" r="34" fill="#fff" fill-opacity=".5" stroke="#9aa5b1" stroke-width="3" stroke-dasharray="7 6"/></g>`; }); }
      const isAns = i => s.all && s.ans.includes(i);
      const thing = (t, i) => {
        const q = spotXY(Rof(t), t.w), z = 130 * q.s, x = q.x - z / 2, y = q.y - z, lit = s.lit.includes(i), ans = isAns(i) || (s.seen[i] && s.ans.includes(i) && ctx.mode === 'show'), pk = s.pick === i;
        return `<g data-th="${i}"><rect class="w2-hit" x="${x - 8}" y="${y - 8}" width="${z + 16}" height="${z + 16}" rx="18" fill="${lit ? C_O : 'transparent'}" stroke="${ans || pk ? BLUE : lit ? C_OB : 'none'}" stroke-width="${ans || pk ? 7 : 6}"/>${pic(t.k, x, y, z)}</g>`;
      };
      const L = s.things.map((t, i) => [t, i]), at = ([t]) => spotXY(Rof(t), t.w);
      RS.forEach((R, j) => {
        const mine = L.filter(([t]) => t.r === j), back = mine.filter(x => at(x).back), inn = mine.filter(x => at(x).inside), front = mine.filter(x => !at(x).back && !at(x).inside);
        g += back.map(([t, i]) => thing(t, i)).join('');
        if (inn.length) g += `<rect x="${R.x0 + 6}" y="${R.top - 6}" width="${R.w - 12}" height="30" fill="#8a5a2b"/>` + inn.map(([t, i]) => thing(t, i)).join('');
        const lit = s.lit.includes('ref' + j);
        g += `<g data-ref="${j}">${lit ? `<rect x="${R.x0 - 18 - (R.two ? 170 * R.sc : 0)}" y="${R.top - 18}" width="${R.w + 36 + (R.two ? 340 * R.sc : 0)}" height="${R.floor - R.top + 22}" rx="18" fill="${C_Y}" stroke="${C_YB}" stroke-width="3" opacity=".7"/>` : ''}${refSVG(R, inn.length > 0)}</g>`;
        g += front.map(([t, i]) => thing(t, i)).join('');
      });
      // the word under each thing that shows it (tap a thing; Show me)
      s.things.forEach((t, i) => {
        const q = spotXY(Rof(t), t.w), on = s.seen[i] || !s.hide || isAns(i);
        if (!on) return;
        const x = Math.min(W - 90, Math.max(90, q.x)), y = Math.min(H - 8, q.y + 40), A = isAns(i) || (s.ans.includes(i) && ctx.mode === 'show');
        g += `<g data-wd="${i}" pointer-events="none"><rect x="${x - 80}" y="${y - 34}" width="160" height="42" rx="12" fill="#fff" stroke="${A ? BLUE : '#b9c2cc'}" stroke-width="${A ? 4 : 2.5}"/><text x="${x}" y="${y - 5}" text-anchor="middle" font-size="26" font-weight="800" fill="${A ? BLUE : INK}">${esc(t.w)}</text></g>`;
      });
      return g;
    },
    path(ctx, s) {
      const n = s.places.length, x0 = 70, x1 = W - 70, step = n > 1 ? (x1 - x0) / (n - 1) : 0, ry = s.above ? 210 : 300;
      let g = s.above ? `<rect x="0" y="0" width="${W}" height="420" fill="#cfe9b8"/>` : `<rect x="0" y="0" width="${W}" height="250" fill="#eef6fd"/><rect x="0" y="250" width="${W}" height="170" fill="#cfe9b8"/>`;
      // the road (from above: a band across the map with a dashed middle line)
      g += s.above ? `<path d="M20 ${ry} C ${W * 0.3} ${ry - 60}, ${W * 0.6} ${ry + 60}, ${W - 20} ${ry}" fill="none" stroke="#b9b2a5" stroke-width="44" stroke-linecap="round"/><path d="M20 ${ry} C ${W * 0.3} ${ry - 60}, ${W * 0.6} ${ry + 60}, ${W - 20} ${ry}" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="14 12"/>`
        : `<rect x="10" y="${ry - 20}" width="${W - 20}" height="40" rx="20" fill="#b9b2a5"/><path d="M30 ${ry} H${W - 30}" stroke="#fff" stroke-width="4" stroke-dasharray="14 12"/>`;
      const yAt = x => s.above ? (() => { const t = (x - 20) / (W - 40); return ry + (1 - t) ** 3 * 0 + 3 * (1 - t) ** 2 * t * -60 + 3 * (1 - t) * t * t * 60; })() : ry;
      s.places.forEach((p, i) => {
        const x = x0 + i * step, y = yAt(x), z = Math.min(118, step * 0.84 || 118), up = i % 2 === 0 || !s.above, py = up ? y - 72 - z : y + 34;
        const lit = s.lit.includes(i), isA = s.all && s.ans === i;
        g += `<g data-pl="${i}"><rect class="w2-hit" x="${x - z / 2 - 6}" y="${py - 6}" width="${z + 12}" height="${z + 44}" rx="14" fill="${lit ? C_Y : 'transparent'}" stroke="${isA ? BLUE : lit ? C_YB : 'none'}" stroke-width="${isA ? 7 : 6}"/>${pic(p, x - z / 2, py, z)}` +
          `<text x="${x}" y="${py + z + 28}" text-anchor="middle" font-size="${n > 4 ? 22 : 26}" font-weight="800" fill="${isA ? BLUE : INK}" pointer-events="none">${esc(lc(p) === 'grandma' ? 'Grandma' : nm(p))}</text></g>`;
      });
      // the walker (a child) on the road at its place
      const wx = x0 + s.at * step, wy = yAt(wx);
      g += `<g class="ps-walk" pointer-events="none">${pic('child', wx - 27, wy - 36, 54)}</g>`;
      g += `<text x="16" y="${ry + 52}" font-size="20" font-weight="800" fill="${GREY}">start</text>`;
      return g;
    },
    row(ctx, s) {
      let g = `<rect x="0" y="0" width="${W}" height="${H}" fill="#eef6fd"/><rect x="40" y="380" width="${W - 80}" height="16" rx="6" fill="#c98a4a"/>`;
      s.names.forEach((n, i) => { const x = 170 + i * 280; g += `<g data-th="${i}"><rect class="w2-hit" x="${x - 10}" y="${180}" width="200" height="210" fill="transparent"/>${pic(n, x, 190, 180)}<text x="${x + 90}" y="440" text-anchor="middle" font-size="26" font-weight="800" fill="${INK}">${esc(n)}</text></g>`; });
      g += `<text x="40" y="500" font-size="22" font-weight="800" fill="${GREY}">left</text><text x="${W - 40}" y="500" text-anchor="end" font-size="22" font-weight="800" fill="${GREY}">right</text>`;
      return g;
    },
  };

  /* ---------------- Show me plans */
  const EQ = TK.EQ;
  const WHY = { between: 'It is in the middle of them.', on: 'It sits on the top.', under: 'It is lower, below the top.', below: 'It is lower down.', in: 'It is inside.', 'next to': 'It is beside it.', 'in front of': 'It is closer to us.', behind: 'It is at the back, half hidden.', above: 'It is higher up, not touching.' };
  const EACH = { under: { dx: 190 }, below: { dx: 190 }, on: { dy: -110 }, in: { dy: -120 }, 'next to': { dx: 150 }, 'in front of': { dy: 60, s: 0.6 }, behind: { dx: 130 }, above: { dy: 130 }, between: { dy: -160 } };   // the thing moves into its place: what the word means
  const all = (svg, a) => [...svg.querySelectorAll(a)];
  const PLAN = {
    lr(s) {
      if (s.ans < 0) return null;
      const t = s.t, w = s.w, ref = w === 'between' ? `${the(s.refs[0])} and ${the(s.refs[1])}` : the(s.refs[0]), v = is(t);
      const steps = [{ say: `Find ${ref}.`, run: S => { S.lit = S.row.map((_, i) => i).filter(i => i !== S.ti); }, mo: (q, svg) => q.ring(s.row.map((_, i) => i).filter(i => i !== s.ti).map(i => svg.querySelector(`[data-th="${i}"]`))) }];
      steps.push(w === 'between' ? { say: `Look at ${the(t)}. There is 1 thing on each side.`, run: S => { S.lit = [S.ti]; }, mo: (q, svg) => q.ring([0, 2, 1].map(i => svg.querySelector(`[data-th="${i}"]`))) }
        : { say: 'Hold up your left hand. This side is left.', run: S => { S.lit = ['hand']; }, mo: (q, svg) => { q.fade(svg.querySelector('[data-hand]').parentNode); q.draw(svg.querySelector('[data-ar="left"]'), { ms: 900 }); } });
      const why = w === 'between' ? 'It is in the middle of them.' : w === 'left' ? 'It is on the side of your left hand.' : 'It is on the side of your right hand.';
      steps.push({ say: `${cap(the(t))} ${v} ${w === 'between' ? SP('a', 'between') : `to the ${SP('a', w)} of`} ${ref}.` + EQ.end(why, `${cap(the(t))} ${v} ${w === 'between' ? B('between') : `to the ${B(w)} of`} ${ref}.`), run: S => { S.lit = []; S.seen = {}; S.seen[S.ti] = true; }, mo: (q, svg) => { if (w !== 'between') q.draw(svg.querySelector(`[data-ar="${w}"]`), { ms: 900 }); q.ring(svg.querySelector(`[data-th="${s.ti}"]`)); q.appear(all(svg, '[data-wd]')); } });
      const eq = d => `<span class="eq-op">${esc(cap(the(t)))} ${v}${w === 'between' ? '' : ' to the'}</span>${EQ.a(w, d)}<span class="eq-op">${w === 'between' ? '' : 'of '}${esc(ref)}.</span>`;
      return { eq, steps, hint: 'Tap a thing to see the word.', hidden: true };
    },
    spot(s) {
      if (!s.ans.length) return null;
      const many = s.things.length > 1, ref = t => s.refs[t.r], A = s.ans.map(i => s.things[i]), t0 = A[0], v = is(t0.k), uniq = [...new Set(s.refs.map(r => the(r)))];
      const same = s.things.every(x => lc(x.k) === lc(t0.k)), into = (q, svg, i) => { q.move(svg.querySelector(`[data-th="${i}"]`), Object.assign({ ms: 1100 }, EACH[s.things[i].w] || { dx: 150 })); q.appear(all(svg, `[data-wd="${i}"]`)); };
      const steps = [{ say: `Find ${uniq.join(' and ')}.`, run: S => { S.lit = S.refs.map((_, j) => 'ref' + j); }, mo: (q, svg) => q.ring(all(svg, '[data-ref]')) }];
      if (A.length === 1) {
        const w = t0.w, i0 = s.ans[0];
        steps.push(many && same ? { say: `${v === 'are' ? `Look at all the ${t0.k}. Which are` : `Look at each ${t0.k}. Which one is`} ${w} ${the(ref(t0))}?`, run: S => { S.lit = S.things.map((_, i) => i); }, mo: (q, svg) => q.ring(all(svg, '[data-th]').sort((a, b) => a.dataset.th - b.dataset.th)) } : { say: `Now find ${the(t0.k)}.`, run: S => { S.lit = [i0]; }, mo: (q, svg) => q.ring(svg.querySelector(`[data-th="${i0}"]`)) });
        steps.push({ say: `${many && same ? (v === 'are' ? 'These ' : 'This ') + t0.k : cap(the(t0.k))} ${v} ${SP('a', w)} ${the(ref(t0))}.` + EQ.end(v === 'are' ? (WHY[w] || 'Look where they are.').replace(/^It is/, 'They are').replace(/^It sits/, 'They sit').replace(/ it\.$/, ' it.') : WHY[w] || 'Look where it is.', `${cap(the(t0.k))} ${v} ${B(w)} ${the(ref(t0))}.`), run: S => { S.lit = []; S.seen = {}; S.seen[i0] = true; }, mo: (q, svg) => into(q, svg, i0) });
      } else {
        A.forEach((t, k) => { const i = s.ans[k], last = k === A.length - 1;
          steps.push({ say: `This ${t.k} is ${SP('a', t.w)} ${the(ref(t))}.` + (last ? EQ.end('Each word tells where it is.', A.map(x => `${B(x.w)} ${the(ref(x))}`).join(', ') + '.') : ''), run: S => { S.lit = [i]; S.seen[i] = true; }, mo: (q, svg) => into(q, svg, i) }); });
      }
      const eq = d => A.length > 1 ? `<span class="eq-op">Where is ${esc(the(t0.k))}?</span>${EQ.a(A.map(t => t.w).join(', '), d)}` : many && same ? `<span class="eq-op">Which ${esc(t0.k)} ${v} ${esc(t0.w)} ${esc(the(ref(t0)))}?</span>` : `<span class="eq-op">${esc(cap(the(t0.k)))} ${v}</span>${EQ.a(t0.w, d)}<span class="eq-op">${esc(the(ref(t0)))}.</span>`;
      return { eq, steps, hint: 'Drag it to a place. Tap it to see the word.', hidden: true };
    },
    path(s) {
      const P = s.places, n = P.length, step = n > 1 ? (W - 140) / (n - 1) : 0; let ans = -1, q = '';
      const walk = (from, to) => (z, svg) => { if (from !== to) z.move(svg.querySelector('.ps-walk'), { dx: (from - to) * step, ms: 700 + 500 * Math.abs(to - from) }); z.ring(svg.querySelector(`[data-pl="${to}"]`)); };
      const S0 = { say: `Start at ${the(P[0])}.`, run: S => { S.at = 0; S.lit = [0]; }, mo: walk(0, 0) }, go = (a, b, x) => ({ say: x || `Walk along the ${s.road} to ${the(P[b])}.`, run: S => { S.at = b; S.lit = [b]; }, mo: walk(a, b) });
      if ((s.ask === 'way' || s.ask === 'end') && n > 1) {
        const L = n - 1, mid = []; for (let i = 1; i < L; i++) mid.push(i); if (mid.length > 4) return null;
        const end = s.ask === 'end', st = [S0]; if (end) { if (L > 1) st.push(go(0, L - 1, `Follow the ${s.road}. Go past each place.`)); } else mid.forEach(i => st.push(go(i - 1, i, `${i === 1 ? 'First' : 'Next'} walk to ${the(P[i])}.`)));
        st.push({ say: `${end ? `The ${s.road} ends at` : 'Then walk to'} ${SP('a', the(P[L]))}.` + EQ.end(end ? `The last place on the ${s.road} is the end.` : `Follow the ${s.road} from the start to the end.`, `From ${the(P[0])} to ${B(the(P[L]))}.`), run: S => { S.at = L; S.lit = []; S.ans = L; }, mo: walk(L - 1, L) });
        return { eq: d => `<span class="eq-op">${end ? `The end of the ${s.road}` : `From ${esc(the(P[0]))} to`}</span>${EQ.a(the(P[L]), d || !end)}`, steps: st, hint: 'Tap a place: the child walks there.', hidden: true };
      }
      if (s.ask === 'first') { ans = Math.min(1, n - 1); q = `What do we pass first?`; }
      else if (/^after /.test(s.ask)) { const k = P.findIndex(p => lc(p) === s.ask.slice(6)); if (k >= 0 && k < n - 1) { ans = k + 1; q = `What comes after ${the(P[k])}?`; } }
      else if (/^before /.test(s.ask)) { const k = P.findIndex(p => lc(p) === s.ask.slice(7)); if (k > 0) { ans = k - 1; q = `What comes before ${the(P[k])}?`; } }
      if (ans < 0) return null;
      const first = s.ask === 'first', bef = /^before/.test(s.ask), from = first ? 0 : bef ? ans + 1 : ans - 1, steps = [S0];
      if (from > 0) steps.push(go(0, from));
      steps.push({ say: `${first ? 'The first place we pass is' : bef ? 'The place before it is' : 'The next place is'} ${SP('a', the(P[ans]))}.` + EQ.end(first ? 'We pass it before the other places.' : `The ${s.road} shows the order.`, bef ? `${B(the(P[ans]))} is before ${the(P[from])}.` : `${cap(the(P[from]))}, then ${B(the(P[ans]))}.`), run: S => { S.at = ans; S.lit = []; S.ans = ans; }, mo: walk(from, ans) });
      return { eq: d => `<span class="eq-op">${esc(q)}</span>${EQ.a(nm(P[ans]), d)}`, steps, hint: 'Tap a place: the child walks there.', hidden: true };
    },
  };

/*TRY*/
  /* ---------------- Try it, one step at a time (AwsajDataTap, tk/tally.js): tap the one that is in the box, tap the next place on the road; the place word is a choice.
     Dragging the thing about stays for a scene with no steps. */
  if (window.AwsajDataTap) window.AwsajDataTap.tool(def, c => {
    if (c.s.work) { const q = window.AwsajDataTap.words(c.html); return q ? { ask: q } : null; }
    const AT = window.AwsajDataTap, { say, i, n, s } = c, last = i === n - 1, low = x => String(x).toLowerCase().trim();
    if (s.m === 'path') {
      const P = s.places.map(the), cand = P.map((_, k) => ({ id: k, q: `[data-pl="${k}"]` })), m = /^(The first place we pass is|The place before it is|The next place is|The (?:road|path) ends at|First walk to|Next walk to|Then walk to) (.*)\.$/.exec(say); if (!m) return null;
      const k = P.findIndex(p => low(p) === low(m[2])); if (k < 0) return null; const ways = /walk to$/.test(m[1]);
      const ask = ways ? `${m[1].startsWith('First') ? 'Where do we walk first?' : 'Where do we walk next?'}` : /first/.test(m[1]) ? 'Which place do we pass first?' : /before/.test(m[1]) ? 'Which place comes before it?' : /next/.test(m[1]) ? 'Which place comes next?' : 'Where does it end?';
      const oth = P.filter((_, j) => j !== k), three = AT.rnd([P[k], ...oth.slice(-2)]);
      return { ask: `${ask} Tap it.`, cand, ans: [k], hint: ways || /first|next/.test(m[1]) ? 'Look at the child. Go along the road.' : 'Look along the road.', alt: three.length > 1 ? `${ask} [[${three.map(AT.esc).join('|')}:${AT.esc(P[k])}]]` : null };
    }
    if (s.m === 'spot') {
      const q = /^Look at (?:each|all the) .*? Which (one is|are) (.*)\?$/.exec(say); if (q && s.ans.length === 1) return { ask: `${say.replace(/^.*?\. /, '')} Tap it.`.replace(/^(Which are.*) Tap it\.$/, '$1 Tap them.'), cand: s.things.map((_, k) => ({ id: k, q: `[data-th="${k}"]` })), ans: s.ans.slice(), hint: 'Look at each one again.' };
      if (last && i && /^Look at (each|all)/.test(c.all[i - 1])) return false;
      const W = { on: ['on', 'under', 'next to'], under: ['on', 'under', 'next to'], in: ['in', 'on', 'next to'], 'next to': ['next to', 'on', 'under'], behind: ['behind', 'in front of', 'on'], 'in front of': ['in front of', 'behind', 'on'], above: ['above', 'below', 'next to'], below: ['above', 'below', 'next to'], between: ['between', 'on', 'under'] };
      const z = s.ans.length > 1 && i > 0 && s.ans[i - 1], T = z !== false && s.things[z];
      if (T) {
        const same = s.things.map((x, k) => k).filter(k => low(s.things[k].w) === low(T.w)), kids = s.things.every(x => low(x.k) === low(T.k)), r = the(s.refs[T.r]);
        const L = W[low(T.w)], alt = L ? `Look at the ${last ? 'last' : 'next'} ${AT.esc(T.k)}. It is [[${L.join('|')}:${AT.esc(T.w)}]] ${AT.esc(r)}.` : null;
        if (same.length === 1 && kids) return { ask: `Which ${AT.esc(T.k)} is ${AT.esc(T.w)} ${AT.esc(r)}? Tap it.`, cand: s.things.map((_, k) => ({ id: k, q: `[data-th="${k}"]` })), ans: [z], hint: 'Look at each one again.', alt };
        return alt ? { ask: alt } : null;
      }
      const w = AT.words(c.html, (x, a) => a && W[low(x)] ? W[low(x)] : null); return w ? { ask: w, hint: 'Look at the picture again.' } : null;
    }
    const w = AT.words(c.html, (x, a) => a ? (/^(left|right)$/.test(low(x)) ? ['left', 'right'] : low(x) === 'between' ? ['between', 'next to', 'under'] : null) : null); return w ? { ask: w, hint: /left|right/.test(s.w) ? 'Hold up your left hand. That side is left.' : 'Look at both sides.' } : null;
  });
/*END TRY*/
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { placescene: ['🧭 Position scene', c => TK.open('placescene', c)] });
})();
