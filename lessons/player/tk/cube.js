/* ================================================================================================================
   AwsajWork (22 Dec, "every problem has 3 Best tools"): problems whose picture the words cannot tell the tool (the colors of a
   tower, a solid of cubes, the cards to match) are worked from the set-up's field `work`: { do: kind, ... the problem's own things }.
   A kind is a function (w) -> { eq(done), steps: [{ say, d }], pic(d, W, H) -> [element], ans }. The picture of a step is a list of
   elements { id, x, y, g (svg round 0,0), k (scale), r (turn), in: 'drop' | 'pop' | 'draw' | 'fade' }; from one step to the next an
   element that is in both glides to its new place and a new one drops, pops or draws itself, in the order of the list.
   Used by cube, matchline, patternmaker, sorter, tally, datatable and barchart: AwsajWork.add(kind, fn), AwsajWork.tool(def). */
(function () {
  'use strict';
  const TK = window.AwsajTK, SM = window.AwsajSM; if (!TK || !SM || window.AwsajWork) return;
  const { NS, size, esc, clamp } = TK.util, E = TK.EQ, INK = '#22303c', BLUE = '#1857b8', GREEN = '#1e8a4c', RED = '#c0392b', GREY = '#6B6158';
  const HEX = { r: '#e5484d', b: '#3b7dd8', g: '#2fb36b', y: '#f5c518', o: '#f28c28', p: '#9b59b6', k: '#ec7fb0', w: '#ffffff' }, NAME = { r: 'red', b: 'blue', g: 'green', y: 'yellow', o: 'orange', p: 'purple', k: 'pink', w: 'white' };
  const kinds = {}, y = SM.y, o = SM.o, g = SM.g, a = SM.a, end = SM.end, range = (n, f) => Array.from({ length: Math.max(0, n) }, (_, i) => f(i));
  const W = x => `<span class="eq-w">${x}</span>`, ands = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1], cap = t => t.charAt(0).toUpperCase() + t.slice(1), pl = (n, t) => `${n} ${t}${n === 1 ? '' : 's'}`;
  const count = (p, n) => n - p < 5 ? range(n - p, i => p + i + 1).join(', ') : `${p + 1}, ${p + 2}, ${p + 3} ... ${n}`;
  // the drawing's parts
  const txt = (t, fs, fill, an) => `<text x="0" y="0" font-size="${fs}" font-weight="800" fill="${fill || INK}" text-anchor="${an || 'middle'}" dominant-baseline="central">${esc(t)}</text>`;
  const wide = (t, fs) => String(t).length * fs * 0.58, fit = (t, w, fs) => Math.min(fs, w / Math.max(1, String(t).length * 0.58));
  const T = (id, x, y1, t, fs, fill, ex) => Object.assign({ id: id + ':' + t, x, y: y1, g: txt(t, fs || 44, fill), in: 'pop' }, ex);
  const cubeG = (q, c) => `<rect x="${-q / 2}" y="${-q / 2}" width="${q}" height="${q}" rx="${q * .1}" fill="${HEX[c] || c}" stroke="${INK}" stroke-width="${Math.max(2, q * .04)}"/><rect x="${-q * .2}" y="${-q * .2}" width="${q * .4}" height="${q * .4}" rx="${q * .06}" fill="#fff" fill-opacity=".3"/>`;
  const cube = (id, x, y1, q, c, ex) => Object.assign({ id, x, y: y1, g: cubeG(q, c), in: 'drop' }, ex);
  const box = (id, x, y1, w, h, s, ex) => Object.assign({ id, x, y: y1, g: `<rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="${(s && s.rx) != null ? s.rx : 12}" fill="${(s && s.f) || 'none'}" stroke="${(s && s.c) || INK}" stroke-width="${(s && s.w) || 4}"${s && s.d ? ' stroke-dasharray="11 8"' : ''}/>`, in: 'fade' }, ex);
  const line = (id, x0, y0, x1, y1, c, w, dash, ex) => Object.assign({ id, x: 0, y: 0, g: `<path d="M${x0} ${y0}L${x1} ${y1}" fill="none" stroke="${c || INK}" stroke-width="${w || 5}" stroke-linecap="round"${dash ? ' stroke-dasharray="12 10"' : ''}/>`, in: dash ? 'fade' : 'draw' }, ex);
  const thing = (id, x, y1, z, nm, ex) => Object.assign({ id, x, y: y1, g: pic(nm, z), in: 'pop' }, ex);
  const ring = (id, x, y1, w, h, c, ex) => box(id, x, y1, w, h, { c: c || BLUE, w: 7, rx: 20 }, Object.assign({ in: 'pop' }, ex));
  /* the things the kit has no picture of (100 x 100 round 0,0) */
  const ST = `stroke="${INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"`, OWN = {
    table: '<path d="M4 30H96V44H4Z" fill="#b07a45" S/><path d="M14 44V94M86 44V94" stroke="#7a4f26" stroke-width="9"/>', sandwich: '<path d="M50 14L94 78H6Z" fill="#f3d39b" S/><path d="M10 78H90L84 90H16Z" fill="#e9b872" S/><path d="M22 60Q50 50 78 60" stroke="#2fb36b" stroke-width="7" fill="none"/>', drink: '<path d="M26 30H74V94H26Z" fill="#f28c28" S/><circle cx="50" cy="66" r="13" fill="#e5484d" S/><path d="M52 30L64 6" stroke="#3b7dd8" stroke-width="6"/>',
    book: '<path d="M18 8H82V92H18Z" fill="#3b7dd8" S/><path d="M30 8V92" S/><path d="M42 24H70V40H42Z" fill="#fff" S/>', fork: '<path d="M36 8V34Q36 46 50 46T64 34V8M50 8V92" stroke="#7d8a96" stroke-width="8" fill="none" stroke-linecap="round"/>', bee: '<ellipse cx="52" cy="56" rx="34" ry="24" fill="#f5c518" S/><path d="M42 33V79M60 32V80" stroke="#22303c" stroke-width="9"/><ellipse cx="44" cy="24" rx="15" ry="13" fill="#e4f2fb" S/><ellipse cx="64" cy="22" rx="15" ry="13" fill="#e4f2fb" S/>', cake: '<path d="M10 50H90V88H10Z" fill="#f7b6d2" S/><path d="M10 62Q20 74 30 62T50 62T70 62T90 62" fill="none" stroke="#fff" stroke-width="6"/>',
    house: '<path d="M8 46L50 10L92 46" fill="#c0392b" S/><path d="M18 46H82V92H18Z" fill="#f3d39b" S/><path d="M42 92V66H58V92" fill="#8a5a2a" S/>', bed: '<path d="M6 30V88M94 52V88M6 62H94V78H6Z" fill="#8a5a2a" S/><path d="M14 48H36V62H14Z" fill="#fff" S/><path d="M36 50H92V62H36Z" fill="#3b7dd8" S/>',
    cuboid: '<path d="M6 40L24 22H94V60L76 78H6Z" fill="#a9d4f2" S/><path d="M6 40H76V78M76 40L94 22" fill="none" S/>',
    pencil: '<path d="M2 40H78L98 50L78 60H2Z" fill="#f5c518" S/><path d="M2 40H14V60H2Z" fill="#ec7fb0" S/>' };
  /* pictures in a color: 'red hat', 'green crayon', 'red heart button' (c: the color, i: ink) */
  const BTN = { round: 'M42 0A42 42 0 1 1 -42 0A42 42 0 1 1 42 0Z', square: 'M-36 -40H36Q40 -40 40 -36V36Q40 40 36 40H-36Q-40 40 -40 36V-36Q-40 -40 -36 -40Z', heart: 'M0 42C-60 2 -46 -40 -22 -38Q-6 -37 0 -20Q6 -37 22 -38C46 -40 60 2 0 42Z', star: 'M0 -46L13 -15L47 -12L21 9L30 42L0 24L-30 42L-21 9L-47 -12L-13 -15Z', flower: 'M0 -44A20 20 0 0 1 20 -24A20 20 0 0 1 40 8A20 20 0 0 1 22 36A20 20 0 0 1 -22 36A20 20 0 0 1 -40 8A20 20 0 0 1 -20 -24A20 20 0 0 1 0 -44Z' };
  const MUG = 'M-34 -36H22L16 40H-28Z', BOT = 'M-10 -48H10V-32Q26 -24 26 -8V38Q26 48 16 48H-16Q-26 48 -26 38V-8Q-26 -24 -10 -32Z';
  const OWNC = {
    balloon: ['r', c => `<path d="M0 -46C26 -46 32 -22 26 -4C20 14 8 24 0 26C-8 24 -20 14 -26 -4C-32 -22 -26 -46 0 -46Z" fill="${c}" S/><path d="M0 26L-6 34H6ZM0 34Q8 40 0 48" fill="${c}" S/>`],
    hat: ['p', c => `<path d="M0 -38L40 40H-40Z" fill="${c}" S/><path d="M-10 -14H10M-22 12H22" stroke="#fff" stroke-width="7"/><circle cy="-42" r="7" fill="#f5c518" S/>`],
    crayon: ['b', c => `<path d="M-14 -22L-5 -46H5L14 -22Z" fill="${c}" S/><path d="M-16 -22H16V46H-16Z" fill="${c}" S/><path d="M-16 -8H16M-16 32H16" S fill="none"/>`],
    leaf: ['g', c => `<path d="M-42 40Q-44 -34 42 -42Q40 42 -42 40Z" fill="${c}" S/><path d="M-46 46L20 -22" fill="none" S/>`],
    plate: ['', () => `<circle r="44" fill="#fff" S/><circle r="29" fill="#eef3f8" stroke="#8a97a5" stroke-width="3"/>`],
    mug: ['r', c => `<path d="M18 -20Q44 -24 42 0Q40 22 16 20" fill="none" stroke="${INK}" stroke-width="13"/><path d="M18 -20Q44 -24 42 0Q40 22 16 20" fill="none" stroke="${c}" stroke-width="5"/><path d="${MUG}" fill="${c}" S/>`],
    bucket: ['', () => `<circle cx="-16" cy="-24" r="15" fill="#e5484d" S/><circle cx="16" cy="-24" r="15" fill="#e5484d" S/><circle cy="-30" r="15" fill="#e5484d" S/><path d="M-38 -18H38L28 46H-28Z" fill="#a7b1ba" S/>`],
    letter: ['', () => `<path d="M-46 -30H46V30H-46Z" fill="#fdf3d6" S/><path d="M-46 -30L0 8L46 -30" fill="none" S/>`],
    melon: ['', () => `<ellipse rx="46" ry="38" fill="#2f9e44" S/><path d="M-22 -32Q-34 0 -22 32M0 -38V38M22 -32Q34 0 22 32" fill="none" stroke="#14532d" stroke-width="6"/>`],
    pen: ['b', c => `<g transform="rotate(35)"><path d="M-9 -34H9V26L0 48L-9 26Z" fill="#fff" S/><path d="M-9 -46H9V8H-9Z" fill="${c}" S/><path d="M9 -40H16V-14" fill="none" S/></g>`],
    suitcase: ['', () => `<path d="M-14 -24V-40H14V-24" fill="none" stroke="${INK}" stroke-width="8"/><path d="M-44 -24H44V40H-44Z" fill="#c98b4a" S/><path d="M-26 -24V40M26 -24V40" S fill="none"/>`],
    bottle: ['', () => `<path d="${BOT}" fill="#bfe3f7" S/><path d="M-10 -48H10V-36H-10Z" fill="#3b7dd8" S/><path d="M-26 2H26V22H-26Z" fill="#fff" S/>`],
    box: ['', () => `<path d="M-44 -26L-28 -42H44V24L28 42H-44Z" fill="#f7c66b" S/><path d="M-44 -26H28V42M28 -26L44 -42" fill="none" S/>`],
    'long box': ['', () => `<path d="M-48 -8L-38 -20H48V10L38 22H-48Z" fill="#f7c66b" S/><path d="M-48 -8H38V22M38 -8L48 -20" fill="none" S/>`],
    'tall box': ['', () => `<path d="M-24 -38L-14 -48H24V36L14 48H-24Z" fill="#f7c66b" S/><path d="M-24 -38H14V48M14 -38L24 -48" fill="none" S/>`],
    'child with a hat': ['', () => `<path d="M0 -50L16 -20H-16Z" fill="#9b59b6" S/><path d="M-34 48Q-34 14 0 14T34 48Z" fill="#3b7dd8" S/><circle cy="0" r="20" fill="#f2c9a0" S/><circle cx="-7" cy="0" r="3" fill="${INK}"/><circle cx="7" cy="0" r="3" fill="${INK}"/>`],
    'child, no hat': ['', () => `<path d="M-34 48Q-34 14 0 14T34 48Z" fill="#3b7dd8" S/><circle cy="0" r="20" fill="#f2c9a0" S/><circle cx="-7" cy="0" r="3" fill="${INK}"/><circle cx="7" cy="0" r="3" fill="${INK}"/>`],
    'ball in box': ['', () => `<circle cx="-4" cy="-10" r="22" fill="#f5c518" S/><path d="M-26 -12Q-4 0 18 -12" fill="none" S/><path d="M-42 -4H34V40H-42Z" fill="#c98b4a" S/><path d="M34 -4L46 -16V28L34 40Z" fill="#b07a45" S/>`],
    'ball by box': ['', () => `<path d="M-48 -4L-38 -18H10L0 -4Z" fill="#e0b27c" S/><path d="M-48 -4H0V40H-48Z" fill="#c98b4a" S/><path d="M0 -4L10 -18V26L0 40Z" fill="#b07a45" S/><circle cx="30" cy="22" r="18" fill="#f5c518" S/><path d="M13 20Q30 30 47 20" fill="none" S/>`] };
  const inC = (s, z, x) => `<g transform="scale(${z / 100})${x || ''}">${s.replace(/S\//g, ST + '/').replace(/ S /g, ` ${ST} `)}</g>`;
  // the parts of a colored name: { c: color letter, b: the thing }, or null when it is not one of these pictures
  function own2(k, z) {
    let m; if ((m = k.match(/^color (\w+)$/))) { const q = Object.keys(NAME).find(v => NAME[v] === m[1]); return `<rect x="${-z / 2}" y="${-z * .4}" width="${z}" height="${z * .8}" rx="16" fill="${HEX[q]}" stroke="${INK}" stroke-width="4"/><rect x="${-z * .42}" y="${-z * .2}" width="${z * .84}" height="${z * .4}" rx="8" fill="#fff"/>${txt(m[1], fit(m[1], z * .78, z * .34))}`; }
    if ((m = k.match(/^(cup|bottle) (\d+)%$/))) { const p = +m[2] / 100, C = m[1] === 'cup', id = 'wkl' + (CID++), t0 = C ? -36 : -30, y1 = C ? 40 : 48, yy = y1 - (y1 - t0) * p; return inC(`${C ? `<path d="M18 -20Q44 -24 42 0Q40 22 16 20" fill="none" stroke="${INK}" stroke-width="5"/>` : ''}<path d="${C ? MUG : BOT}" fill="#fff" S/><clipPath id="${id}"><path d="${C ? MUG : BOT}"/></clipPath><rect clip-path="url(#${id})" x="-50" y="${yy}" width="100" height="${y1 - yy}" fill="#7cc4ef"/><path d="${C ? MUG : BOT}" fill="none" S/>`, z); }
    if ((m = k.match(/^(up|down) (.+)$/))) { const u = m[1] === 'up'; return `<g transform="translate(${-z * .13} 0)">${pic(m[2], z * .7)}</g><path transform="translate(${z * .38} 0) scale(${z / 100}${u ? '' : ' -1'.replace(' ', ' ')})" d="M0 34V-30M-12 -14L0 -32L12 -14" fill="none" stroke="${u ? GREEN : RED}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>`.replace(/scale\(([\d.]+) -1\)/, 'scale($1 -$1)'); }
    if ((m = k.match(/^(black|white) triangle$/))) return inC(`<path d="M0 -42L44 38H-44Z" fill="${m[1] === 'black' ? '#3a424b' : '#fff'}" S/>`, z);
    if ((m = k.match(/^flipped (.+)$/))) return `<g transform="rotate(180)">${pic(m[1], z)}</g>`;
    if ((m = k.match(/^turned (.+)$/))) return `<g transform="rotate(45)">${pic(m[1], z * .8)}</g>`;
    if ((m = k.match(/^(big|small) (.+)$/))) { const r = own2(m[2], z * (m[1] === 'small' ? .55 : 1)); if (r) return r; return Object.values(NAME).includes(m[2].split(' ')[0]) && m[2].includes(' ') ? pic(m[2], z * (m[1] === 'small' ? .55 : 1)) : null; }
    const w0 = k.split(' ')[0], q = Object.keys(NAME).find(v => NAME[v] === w0), b = q ? k.slice(w0.length + 1) : k;
    if ((m = b.match(/^(round|square|heart|star|flower) button$/))) return inC(`<path d="${BTN[m[1]]}" fill="${HEX[q || 'b']}" S/>` + [-9, 9].map(x => `<circle cx="${x}" cy="${m[1] === 'heart' ? -6 : 0}" r="6" fill="#fff" stroke="${INK}" stroke-width="3"/>`).join(''), z);
    const O = OWNC[b]; if (!O || b === 'leaf' && !/^[ryo]$/.test(q || '')) return null; return inC(O[1](HEX[q || O[0]] || '#fff'), z);
  }
  const CLOTH = { stripes: 'striped', check: 'check', spots: 'spotted', stars: 'star', flowers: 'flower', plain: 'plain' };
  function clothG(d, w, h, id) {      // a piece of cloth w x h round 0,0 with a design
    const x0 = -w / 2, y0 = -h / 2, u = Math.min(w, h) / 5, C = [], P = [];
    const bg = { stripes: '#fff8ec', check: '#fff', spots: '#fff', stars: '#ffe9a3', flowers: '#dcecf9', plain: '#a9d4f2' }[d] || '#fff';
    if (d === 'stripes') for (let x = 0, i = 0; x < w - 1; x += u / 1.2, i++) if (i % 2 === 0) P.push(`<rect x="${x0 + x}" y="${y0}" width="${Math.min(u / 1.2, w - x)}" height="${h}" fill="${HEX.r}"/>`);
    if (d === 'check') { for (let i = 0; i * u < w; i++) for (let j = 0; j * u < h; j++) if ((i + j) % 2 === 0) P.push(`<rect x="${x0 + i * u}" y="${y0 + j * u}" width="${Math.min(u, w - i * u)}" height="${Math.min(u, h - j * u)}" fill="${HEX.y}"/>`); }
    if (d === 'spots' || d === 'stars' || d === 'flowers') { const m = u * 1.45; for (let j = 0; m * (j + .5) < h; j++) for (let i = 0; m * (i + .5 + (j % 2) * .5) < w; i++) C.push([x0 + m * (i + .5 + (j % 2) * .5), y0 + m * (j + .5)]); C.forEach(([x, z], i) => P.push(d === 'spots' ? `<circle cx="${x}" cy="${z}" r="${u * .3}" fill="${INK}"/>` : d === 'stars' ? `<path transform="translate(${x} ${z}) scale(${u / 90})" d="M0 -50L14 -16L50 -14L22 8L32 44L0 24L-32 44L-22 8L-50 -14L-14 -16Z" fill="${[HEX.p, HEX.b, HEX.r][i % 3]}"/>` : range(5, k => `<circle cx="${x + u * .22 * Math.cos(k * 1.257)}" cy="${z + u * .22 * Math.sin(k * 1.257)}" r="${u * .15}" fill="#fff" stroke="#b98a12" stroke-width="2"/>`).join('') + `<circle cx="${x}" cy="${z}" r="${u * .12}" fill="${HEX.y}"/>`)); }
    return { bg, body: P.join('') };
  }
  let CID = 0;
  function cloth(d, w, h) { const c = clothG(d, w, h), id = 'wkc' + (CID++); return `<defs><clipPath id="${id}"><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="10"/></clipPath></defs><g clip-path="url(#${id})"><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" fill="${c.bg}"/>${c.body}</g><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="10" fill="none" stroke="${INK}" stroke-width="4"/>`; }
  function shirt(d, z) { const c = clothG(d, z, z), id = 'wkc' + (CID++), P = 'M-18 -42Q0 -28 18 -42L46 -26L36 -4L26 -10V44H-26V-10L-36 -4L-46 -26Z'; return `<defs><clipPath id="${id}"><path d="${P}" transform="scale(${z / 100})"/></clipPath></defs><g clip-path="url(#${id})"><rect x="${-z / 2}" y="${-z / 2}" width="${z}" height="${z}" fill="${d === 'plain' || d === 'spots' || d === 'flowers' ? '#a9d4f2' : c.bg}"/>${c.body}</g><path d="${P}" transform="scale(${z / 100})" fill="none" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/>`; }
  /* a picture by its name, z wide, round 0,0: "red cup", "3 dots", "shadow duck", "cloth check", "shirt stripes", "word three", any thing the kit draws */
  function pic(nm, z) {
    const t = String(nm); let m;
    if ((m = t.match(/^(cloth|shirt) (\w+)$/))) return m[1] === 'cloth' ? cloth(m[2], z, z * .74) : shirt(m[2], z);
    if ((m = t.match(/^word (.+)$/))) return `<rect x="${-z / 2}" y="${-z * .3}" width="${z}" height="${z * .6}" rx="12" fill="#fff8dc" stroke="${INK}" stroke-width="4"/>${txt(m[1], fit(m[1], z - 18, z * .42))}`;
    if ((m = t.match(/^(\d) dots$/))) { const D = { 0: [], 1: [[0, 0]], 2: [[-1, -1], [1, 1]], 3: [[-1, -1], [0, 0], [1, 1]], 4: [[-1, -1], [1, -1], [-1, 1], [1, 1]], 5: [[-1, -1], [1, -1], [0, 0], [-1, 1], [1, 1]] }[m[1]] || []; return `<circle r="${z * .48}" fill="#fffdf5" stroke="${INK}" stroke-width="4"/>${D.map(p => `<circle cx="${p[0] * z * .2}" cy="${p[1] * z * .2}" r="${z * .085}" fill="${HEX.r}"/>`).join('')}`; }
    if ((m = t.match(/^(\d) candles$/))) return `<svg x="${-z / 2}" y="${-z / 2}" width="${z}" height="${z}" viewBox="0 0 100 100" overflow="visible">${OWN.cake.replace(/S\//g, ST + '/')}${range(+m[1], i => { const x = 50 + (i - (+m[1] - 1) / 2) * 15; return `<path d="M${x} 50V24" stroke="${[HEX.b, HEX.r, HEX.g, HEX.p, HEX.o][i]}" stroke-width="7"/><path d="M${x} 21Q${x - 6} 13 ${x} 5Q${x + 6} 13 ${x} 21Z" fill="#f28c28"/>`; }).join('')}</svg>`;
    if (/^\d+$/.test(t)) return `<rect x="${-z * .36}" y="${-z * .46}" width="${z * .72}" height="${z * .92}" rx="12" fill="#fff8dc" stroke="${INK}" stroke-width="4"/>${txt(t, z * .56)}`;
    if ((m = own2(t.replace(/^shadow /, ''), z))) return /^shadow /.test(t) ? `<g style="filter:brightness(0) opacity(.75)">${m}</g>` : m;
    const sh = /^shadow /.test(t), k = t.replace(/^shadow /, ''), c = k.split(' ')[0], col = Object.keys(NAME).find(q => NAME[q] === c), b = col && k !== 'orange' ? k.slice(c.length + 1) : k, sz = /^(big|small) /.test(k) ? (/^small/.test(k) ? .55 : 1) : 1;
    let s;
    let sa = window.AwsajSlide && !/ button$|^button$/.test(k) && window.AwsajSlide.art(sz !== 1 || col && k !== 'orange' ? b.replace(/^(big|small) /, '') : k, col && k !== 'orange' ? HEX[col] : '');
    if (!sa && window.AwsajSlide) { const SF = window.AwsajSlide.FLAT[k], sc = SF && window.AwsajSlide.shapeCol(k); if (sc) sa = SF(sc); }      // the slide's blue square
    if (sa) s = `<svg x="${-z * sz / 2}" y="${-z * sz / 2}" width="${z * sz}" height="${z * sz}" viewBox="0 0 100 100" overflow="visible">${sa}</svg>`;
    else if (OWN[k]) s = `<svg x="${-z / 2}" y="${-z / 2}" width="${z}" height="${z}" viewBox="0 0 100 100" overflow="visible">${OWN[k].replace(/S\//g, ST + '/')}</svg>`;
    else if (b === 'button') s = `<circle r="${z * .42}" fill="${HEX[col] || HEX.r}" stroke="${INK}" stroke-width="4"/><circle r="${z * .3}" fill="none" stroke="${INK}" stroke-width="2" stroke-opacity=".5"/>${[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(p => `<circle cx="${p[0] * z * .1}" cy="${p[1] * z * .1}" r="${z * .045}" fill="#fff" stroke="${INK}" stroke-width="2"/>`).join('')}`;
    else if (b === 'counter') s = `<circle r="${z * .44}" fill="${HEX[col] || HEX.r}" stroke="${INK}" stroke-width="4"/>`;
    else s = window.AwsajThing ? window.AwsajThing.svg(sz < 1 ? k.replace(/^small /, '') : k.replace(/^big /, ''), 0, 0, z * sz) : txt(k, z * .3);
    return sh ? `<g style="filter:brightness(0) opacity(.75)">${s}</g>` : s;
  }
  /* ---- the tool's side: the plan, the picture, the motion */
  const REF = {};
  function make(w) { const j = JSON.stringify(w); if (REF[j]) return REF[j]; const f = kinds[w && w.do]; let p = null; try { p = f ? f(w) : null; } catch (e) { console.warn('steps work', e); } return p ? (REF[j] = p) : null; }
  const els = (p, i, H) => { const D = p.steps[i]; return D ? p.pic(D.d || {}, 1000, H).filter(Boolean) : []; };
  const svgOf = e => `<g data-wk="${esc(e.id)}"${e.o != null ? ` opacity="${e.o}"` : ''}><g transform="translate(${+e.x.toFixed(1)} ${+e.y.toFixed(1)})${e.r ? ` rotate(${e.r})` : ''}${e.k && e.k !== 1 ? ` scale(${e.k})` : ''}">${e.g}</g></g>`;
  const Hof = ctx => { const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }; return clamp(Math.round(1000 * (rm.w > 40 && rm.h > 40 ? rm.h / rm.w : 0.6)), 440, 1250); };
  function draw(ctx) {
    const s = ctx.s, p = make(s.work), H = Hof(ctx); if (!p) return;
    ctx._wkH = H; ctx.v.box.innerHTML = `<svg viewBox="0 0 1000 ${H}" xmlns="${NS}" role="img" aria-label="Show me picture"><rect x="4" y="4" width="992" height="${H - 8}" rx="18" fill="#fff"/>${els(p, s.dm.wk, H).map(svgOf).join('')}</svg>`; size(ctx, 1000, H);
  }
  function move(p, i) {
    return (q, svg, ctx) => ({ play() {
      const H = ctx._wkH || 600, A = {}, an = [], L = els(p, i, H); if (i) els(p, i - 1, H).forEach(e => { A[e.id] = e; }); let t = 80, m = 0, last = 0;
      const go = (el, kf, op) => { const D = Object.assign({ duration: 520, easing: 'cubic-bezier(.35,.1,.25,1)', fill: 'backwards' }, op); last = Math.max(last, D.delay + D.duration); try { an.push(el.animate(kf, D)); } catch (x) { /* the still picture */ } };
      const E1 = L.map(e => [e, svg.querySelector(`[data-wk="${CSS.escape(e.id)}"]`)]).filter(z => z[1]);
      E1.forEach(([e, el]) => { const f = A[e.id]; if (!f) return; const k = (f.k || 1) / (e.k || 1), r = (f.r || 0) - (e.r || 0); if (Math.abs(f.x - e.x) < .6 && Math.abs(f.y - e.y) < .6 && k === 1 && !r) return;
        go(el, [{ transform: `translate(${f.x}px,${f.y}px) rotate(${r}deg) scale(${k}) translate(${-e.x}px,${-e.y}px)` }, { transform: `translate(${e.x}px,${e.y}px) rotate(0deg) scale(1) translate(${-e.x}px,${-e.y}px)` }], { delay: t + Math.min(m++, 14) * 70, duration: 750 }); });
      if (m) t += 650 + Math.min(m, 14) * 70;
      const N = E1.filter(([e]) => !A[e.id]), gap = Math.min(230, 2600 / Math.max(1, N.length));
      N.forEach(([e, el]) => { const op = e.o != null ? e.o : 1, h = e.in || 'fade';
        if (h === 'draw') { const P = el.querySelector('path'); if (P) { P.setAttribute('pathLength', '1'); go(P, [{ strokeDasharray: '0 1', opacity: 0 }, { strokeDasharray: '.02 1', opacity: 1, offset: .03 }, { strokeDasharray: '1 0', opacity: 1 }], { delay: t, duration: 550 }); t += gap * 1.4; return; } }
        if (h === 'drop') go(el, [{ transform: 'translate(0px,-90px)', opacity: 0 }, { transform: 'translate(0px,0px)', opacity: op }], { delay: t, duration: 420, easing: 'cubic-bezier(.4,0,.5,1.25)' });
        else if (h === 'pop') go(el, [{ transform: `translate(${e.x}px,${e.y}px) scale(.4) translate(${-e.x}px,${-e.y}px)`, opacity: 0 }, { transform: 'translate(0px,0px) scale(1) translate(0px,0px)', opacity: op }], { delay: t, duration: 320 });
        else { go(el, [{ opacity: 0 }, { opacity: op }], { delay: Math.max(60, t - 60), duration: 320 }); return; }
        t += gap; });
      return { ms: last, stop: () => an.forEach(x => { try { x.finish(); } catch (z) { /* its picture is gone */ } }), done: Promise.all(an.map(x => x.finished)).catch(() => 0) };
    } });
  }
  function demo(ctx, P) {
    const s = ctx.start ? JSON.parse(ctx.start) : null; if (!s || !s.work) return null; const p = make(s.work); if (!p) return null;
    const I = SM.info(P); if (p.ans != null && I.exact && !SM.agrees(I, p.ans)) return null;
    return SM.demo(ctx, { kind: p.kind || s.work.do, eq: p.eq, steps: p.steps.map((x, i) => ({ say: x.say, run: S => { S.dm = { wk: i }; }, mo: move(p, i) })) });
  }
  // a tool takes the field: its own Show me and Try it stay as they are for every set-up without `work`
  function tool(def) {
    const init = def.init, dm = def.demo, dr = def.draw;
    def.init = function (cfg, c) { const s = init.call(this, cfg, c); if (cfg && cfg.work && typeof cfg.work === 'object' && kinds[cfg.work.do]) s.work = cfg.work; return s; };
    def.demo = function (ctx, P) { let s = null; try { s = ctx.start ? JSON.parse(ctx.start) : null; } catch (e) { /* no start */ } if (s && s.work) { if (!ctx.s.work) ctx.s.work = s.work; return demo(ctx, P); } return dm ? dm.call(this, ctx, P) : null; };
    def.draw = function (ctx) { const s = ctx.s; if (s.dm && s.dm.wk != null) { if (ctx.mode === 'show' && (!ctx.stp || ctx.stp.demo)) return draw(ctx); delete s.dm; } return dr.call(this, ctx); };
    ['note', 'read', 'controls'].forEach(k => { const f = def[k]; if (typeof f === 'function') def[k] = function (ctx) { const s = ctx && ctx.s; if (s && s.dm && s.dm.wk != null) { if (ctx.mode === 'show') return k === 'note' ? '' : []; } return f.apply(this, arguments); }; });
    return def;
  }
  window.AwsajWork = { add: (n, f) => { if (kinds[n]) console.warn('AwsajWork: two kinds of steps have the name ' + n); kinds[n] = f; }, tool, move, kinds, make, HEX, NAME, INK, BLUE, GREEN, RED, GREY, y, o, g, a, end, range, W, E, ands, cap, pl, count, txt, wide, fit, T, cubeG, cube, box, line, thing, ring, pic, cloth, shirt };
})();

/* The cube tool's `work` kinds (colors: a tower as letters from the bottom up, or a train from the left: 'ryry'; r b g y o p k = red blue
   green yellow orange purple pink):
     copy     { tower, row, next, own }        copy it cube by cube, add the next cubes (own: make one of our own)
     clues    { tower, order }                 a tower built clue by clue            same { towers, like, names }  which towers are the same
     stack    { ref, put: [[thing, 'above' | 'below' | 'left' | 'right']], draw, under }   blocks above and below
     units    { obj, len, units: [[per, n, word], ...], inch }   one thing measured with 2 sizes of cube
     train    { obj, len, start | gaps | mix, n, claim, who }     cubes in a line under it: ends level, no gaps
     graph    { names, vals, from: 'table' | 'tally' }            a block diagram built from its table
     tall     { names, h, ask, lie, order, things }               line them up, look across
     tens     { nums, ask: 'which' | 'claim' | 'many' | 'more' | 'double', is, claim }   numbers as towers of ten
     line     { min, max, n, from, claim, between, names }        a train of cubes along a number line
     gaps     { s: ['can' | 'cone' | 'sphere' | 'box'], say: [4 steps], pick, eq, why, echo }   a solid cut open and filled with cubes: round sides leave gaps
     solids   { solids: { A: [[2, 1], [1, 0]] }, ask, is, unit, own }   take a solid apart and count its cubes
     pairs    { nums, claim, who }   total { n, v }   groups { sets, ask }   gap { a, b, of }   times { rows, k }
     words    { nums, words, dbl }   part { whole, parts }   sort { row }   count { tower, c, ask }   ends { obj, n, up }
     place    { row, n, claim }      facts { }     whole { tower }   mean { v }
     parts    { row: [colors or things], u: size of the part, next, gap: the hidden one, bad, copy, fin, wh, echo, eq }   a pattern train broken where it starts again;
              the parts go one under the other: all the same; an unfinished part shows what comes next (bad: the part that does not match)
     ratio    { names, vals, cols, ask: 'swap' | 'claim' | 'each' }   one tower for each amount, then the numbers in the order of the words */
(function () {
  'use strict';
  const TK = window.AwsajTK, K = window.AwsajWork; if (!TK || !K) return;
  const { add, HEX, NAME, INK, BLUE, GREEN, RED, GREY, y, o, g, a, end, range, W, E, ands, cap, pl, count, txt, T, cube, box, line, thing, ring, wide, fit } = K;
  const L = t => String(t).split(''), nmC = c => NAME[c], mid = (n, i, s) => 500 + (i - (n - 1) / 2) * s;
  const unit = t => { for (let k = 1; k <= t.length / 2; k++) if (L(t).every((c, i) => c === t[i % k])) return k; return 0; };
  const eqW = (q, v) => d => `${W(q)}${E.a(v, d)}`;

  add('copy', w => {
    const M = String(w.tower), n = M.length, row = !!w.row, nx = +w.next || 0, u = unit(M) || (nx ? n : 0), F = M + range(nx, i => M[(n + i) % u]).join(''), all = F.length, steps = [], own = !!w.own;
    const chunk = u > 1 && n > 3 ? u : n > 4 ? 2 : 1, words = (i, k) => L(F.slice(i, i + k)).map(nmC);
    if (own) steps.push({ say: `Choose 2 colors: ${ands(u ? words(0, u).map((c, i) => i ? g(c) : o(c)) : [])}. This is one way.`, d: { n: 0, pick: 1 } });
    else steps.push({ say: `Look at the ${row ? 'train. Start on the left' : 'tower. Start at the bottom'}: ${ands(words(0, u > 1 ? u : n).map(y))}${u > 1 && n > u ? ', then again' : ''}.`, d: { n: 0, lab: 1 } });
    for (let i = 0; i < n; i += chunk) { const c = words(i, Math.min(chunk, n - i)), fin = i + chunk >= n && !nx;
      steps.push({ say: (own ? (i ? `Do the same again: ${ands(c.map(y))}.` : `Put ${c.map(y).join(', then ')}.`) : row ? `${i ? 'Next' : 'First'}: ${ands(c.map(y))}. Put the same cube${c.length > 1 ? 's' : ''} under ${c.length > 1 ? 'them' : 'it'}.` : `${i ? 'On top' : 'At the bottom'}: ${ands(c.map(y))}.`) +
        (fin ? own ? end(`${cap(ands(words(0, u)))} come again and again. That makes a pattern.`, `My pattern is <b>${words(0, u).join(', ')}</b>.`) : `<br>${row ? 'The 2 trains' : 'The 2 towers'} are ${a('the same')}: ${a(words(0, n > 4 && u ? u : n).join(', '))}${n > 4 && u ? ' again and again' : ''}.` + end('Same colors, in the same order.', `I copy it: <b>${words(0, Math.min(3, n)).join(', ')}</b>.`) : ''), d: { n: Math.min(n, i + chunk), ok: fin } }); }
    while (steps.length > (nx ? 5 : 6)) steps.splice(2, 1);
    if (nx) steps.push({ say: `The part that repeats is ${y(words(0, u).join(', '))}. So ${nx > 3 ? words(n, nx).map(a).join(', ') : a(ands(words(n, nx)))} ${nx > 1 ? 'come' : 'comes'} next.` + end('The same part comes again and again.', nx > 3 ? `<b>${cap(words(n, u).join(', '))}</b>, again and again.` : `<b>${cap(words(n, nx).join(', '))}</b> comes next.`), d: { n: all, ok: 1, u: 1 } });
    return { ans: null, eq: nx ? eqW('Next:', nx > 3 ? words(n, u).join(', ') + ', again' : words(n, nx).join(', ')) : eqW(own ? 'My pattern:' : 'Copy:', words(0, own && u ? u : Math.min(n, 4)).join(', ')), steps, pic(d, X, H) {
      const out = [];
      if (row) { const q = Math.min(150, 900 / all, H * .27), x = i => 500 + (i - (all - 1) / 2) * q * 1.03, y0 = own ? H * .24 : H * .3, y1 = own ? H * .58 : H * .3 + q * 1.75;
        if (own) L(M.slice(0, u)).forEach((c, i) => out.push(cube('m' + i, mid(u, i, q * 1.5), y0, q * .9, c)));
        else L(M).forEach((c, i) => { out.push(cube('m' + i, x(i), y0, q, c)); if (d.lab && (i < u || !u)) out.push(T('w' + i, x(i), y0 - q * .5 - 34, nmC(c), Math.min(44, q / 2.6))); });
        range(all, i => { if (i >= d.n) out.push(box('e' + i, x(i), y1, q * .94, q * .94, { c: GREY, d: 1, w: 3 })); else out.push(cube('c' + i, x(i), y1, q, F[i])); });
        if (d.u) range(Math.floor(all / u), k => out.push(line('u' + k, x(k * u) - q * .4, y1 + q * .66, x(k * u + u - 1) + q * .4, y1 + q * .66, BLUE, 8)));
        if (d.u) out.push(ring('rn', (x(n) + x(all - 1)) / 2, y1, q * (nx * 1.03) + 18, q + 22));
        if (d.ok && !nx && !own) range(n, i => out.push(line('k' + i, x(i), y0 + q * .56, x(i), y1 - q * .56, GREEN, 7)));
      } else { const q = Math.min(130, (H - 60) / (n + .2)), yb = H / 2 + (n * q * 1.02) / 2 - q / 2, Y = i => yb - i * q * 1.02, xa = 330, xb = 670;
        L(M).forEach((c, i) => { out.push(cube('m' + i, xa, Y(i), q, c)); if (d.lab || d.n) out.push(T('w' + i, xa - q / 2 - 24, Y(i), nmC(c), Math.min(46, q * .5), null, { g: txt(nmC(c), Math.min(46, q * .5), INK, 'end') })); });
        range(n, i => out.push(i >= d.n ? box('e' + i, xb, Y(i), q * .94, q * .94, { c: GREY, d: 1, w: 3 }) : cube('c' + i, xb, Y(i), q, M[i])));
        if (d.ok) range(n, i => out.push(line('k' + i, xa + q * .6, Y(i), xb - q * .6, Y(i), GREEN, 6))); }
      return out; } };
  });

  const blkG = (q, t, f) => `<rect x="${-q / 2}" y="${-q / 2}" width="${q}" height="${q}" rx="${q * .1}" fill="${f || '#fff8dc'}" stroke="${INK}" stroke-width="4"/>${K.pic(t, q * .8)}`;
  add('parts', w => {
    const R = w.row, n = R.length, u = w.u, U = R.slice(0, u), full = Math.floor(n / u), left = n % u, nx = w.next || 0, gp = w.gap, rows = Math.ceil((n + nx) / u), bad = w.bad, isC = t => t === 'white' || t === 'black' || Object.values(NAME).includes(t), sh = t => t.replace(/^(\w+) (button|cube)$/, '$1').replace(/^tri@.*/, 'triangle').replace(/@.*/, ''), J = L => L.map(sh).join(', '), F = R.concat(range(nx, i => U[(n + i) % u])), nt = J(F.slice(n)), P = (f, z) => z.length > 15 ? z.split(', ').map(f).join(', ') : f(z), un = isC(R[0]) ? 'cube' : 'block', st = [];
    if (w.copy) st.push({ say: `Look at the train: ${P(y, J(R))}. Say it and do it.`, d: { n } }, { say: `Now copy it. Put ${P(o, J(R))} under it.`, d: { n, c: 1 } }, { say: `The 2 trains are the same: ${P(a, J(R))}.` + end('Same things, in the same order.', `I copy it: <b>${J(R)}</b>.`), d: { n, c: 1, ok: 1 } });
    else { const row1 = gp != null ? J(R.map((t, i) => i === gp ? '?' : t)) : n > 9 ? `${J(R.slice(0, 6))} ...` : J(R);
      st.push({ say: row1.length > 24 ? `${y('Make the pattern')} as a train. Say it: ${row1}.` : `Make the pattern as a train: ${P(y, row1)}.`, d: { n } }, { say: `${u === 1 ? 'Look' : `Find where ${o(sh(U[0]))} starts again`}. Break the train there.`, d: { n, b: 1 } });
      if (bad != null) { st.push({ say: `Put the parts one under the other. Each part must be ${P(y, J(U))}.`, d: { n, b: 2 } }); const k = F.findIndex((t, i) => t !== U[i % u]); st.push({ say: `Part ${bad + 1} does not match. It starts with ${o(sh(R[k]))}. It must be ${a(sh(U[k % u]))}. This is ${a('the mistake')}.` + end('Every part must be the same.', `It must be <b>${sh(U[k % u])}</b>.`), d: { n, b: 2, k, ok: 1 } }); }
      else if (gp != null) st.push({ say: 'Put the parts one under the other. Now look up and down.', d: { n, b: 2 } }, { say: `Look at the other part: after ${g(sh(U[gp - 1]))} comes ${a(sh(R[gp]))}. The missing shape is a ${a(sh(R[gp]))}.` + end('Each part is the same.', `The <b>${sh(R[gp])}</b> is missing.`), d: { n, b: 2, ok: 1 } });
      else if (nx) st.push({ say: `Put the parts one under the other. Each full part is ${P(g, J(U))}. ${left ? 'The last part is not finished.' : 'All the parts are finished. Start a new one.'}`, d: { n, b: 2 } }, { say: w.fin ? w.fin.replace(/\[(.*?)\]/g, (m, x) => a(x)) + end(w.wh || 'Each part is the same.', w.echo || `<b>${cap(nt)}</b> comes next.`) : `${left ? `After ${sh(R[n - 1])}` : `Each part starts with ${sh(U[0])}`}: ${P(a, nt)} ${nx > 1 ? 'come' : 'comes'} next.` + end(w.wh || 'Each part is the same.', w.echo || `<b>${cap(nt)}</b> ${nx > 1 ? 'come' : 'comes'} next.`), d: { n: n + nx, b: 2, ok: 1 } });
      else st.push({ say: `Put the parts one under the other. ${w.fin ? w.fin.replace(/\[(.*?)\]/g, (m, x) => a(x)) : `They are the same. The part that repeats is ${P(a, J(U))}.`}` + end(w.wh || 'The same part comes again and again.', w.echo || `The repeat is <b>${J(U)}</b>.`), d: { n, b: 2, ok: 1 } }); }
    return { ans: w.ans || null, eq: d => `${W(w.eq || (w.copy ? 'Copy:' : bad != null ? 'It must be' : gp != null ? 'Missing:' : nx ? 'Next:' : 'The repeat:'))}${E.a(w.copy ? J(R) : bad != null ? sh(U[F.findIndex((t, i) => t !== U[i % u]) % u]) : gp != null ? sh(R[gp]) : nx ? nt : w.ans || J(U), d)}`, steps: st, pic(d, X, H) {
      const q0 = Math.min(150, 960 / (n + (rows - 1) * .45), H * .3), q2 = Math.min(180, (H - 40) / rows / 1.14, 800 / u), out = [], G = (t, q) => isC(t) ? cubeG0(q, t) : blkG(q, t), two = w.copy;
      if (two) { const q = Math.min(230, 820 / n, H * .36), x = i => 500 + (i - (n - 1) / 2) * q * 1.04, ya = H * .27, yb = H * .73; range(n, i => { out.push({ id: 'c' + i, x: x(i), y: ya, g: G(R[i], q), in: 'drop' }); out.push(d.c ? { id: 'd' + i, x: x(i), y: yb, g: G(R[i], q), in: 'drop' } : box('e' + i, x(i), yb, q * .94, q * .94, { c: GREY, d: 1, w: 4 })); if (d.ok) out.push(line('k' + i, x(i), ya + q * .55, x(i), yb - q * .55, GREEN, 9)); }); return out; }
      const S = d.b === 2, gap = d.b === 1 ? q0 * .45 : 0, tw = n * q0 + gap * (Math.ceil(n / u) - 1);
      F.forEach((t, i) => { const r = Math.floor(i / u), c = i % u, q = S ? q2 : q0, x = S ? 500 + (c - (u - 1) / 2) * q * 1.02 : 500 - tw / 2 + (i + .5) * q + r * gap, yy = S ? H / 2 + (r - (rows - 1) / 2) * q2 * 1.14 : H * .46, on = i < d.n && (i !== gp || d.ok); if (!on) { if (S || i === gp) out.push(box('e' + i, x, yy, q * .94, q * .94, { c: GREY, d: 1, w: 4 }), T('q' + i, x, yy, '?', q * .5, GREY, { in: 'fade' })); return; }
        out.push({ id: 'c' + i, x, y: yy, k: q / 100, g: G(t, 100 * .98), in: 'drop' }); if (d.ok && (i >= n || i === gp)) out.push(ring('r' + i, x, yy, q * 1.06, q * 1.06)); });
      if (S && bad != null) { const yy = H / 2 + (bad - (rows - 1) / 2) * q2 * 1.14; if (d.k != null) { const x = 500 + (d.k % u - (u - 1) / 2) * q2 * 1.02; out.push(ring('b', x, yy, q2 * 1.06, q2 * 1.06, RED)); } }
      if (S && d.ok && !nx && bad == null && gp == null) out.push(ring('u', 500, H / 2 - (rows - 1) / 2 * q2 * 1.14, u * q2 * 1.02 + 16, q2 * 1.1));
      if (d.b === 1) range(Math.ceil(n / u), r => { const m = Math.min(u, n - r * u), x0 = 500 - tw / 2 + r * (u * q0 + gap); out.push(line('l' + r, x0 + 8, H * .46 + q0 * .72, x0 + m * q0 - 8, H * .46 + q0 * .72, r % 2 ? GREEN : '#e0701a', 9)); });
      return out; } };
  });
  const cubeG0 = (q, t) => { return K.cubeG(q, t === 'white' ? '#fff' : t === 'black' ? '#3a424b' : Object.keys(NAME).find(z => NAME[z] === t)); };

  add('ratio', w => {
    const N = w.names, V = w.vals, C = w.cols, n = N.length, A = w.ask, st = [], rt = V.join(' : '), col = [o, g, y], sw = V.slice().reverse().join(' : ');
    if (A === 'each') { const [p, q] = V, k = w.groups; st.push({ say: `There are ${y(`${k} groups`)}. Each group is the same.`, d: { g: k } }, { say: `Look at 1 group. It has ${o(`${p} ${N[0]}`)}.`, d: { g: k, one: 1 } }, { say: `Count the ${N[1]} in this group: ${count(0, q)}. For every ${p} ${N[0]} there are ${a(`${q} ${N[1]}`)}.` + end('The other group is the same.', `For every <b>${p} ${N[0]}</b>, <b>${q} ${N[1]}</b>.`), d: { g: k, one: 1, ok: 1 } });
      return { ans: q, eq: d => `${W(`${p} ${N[0]} :`)}${E.a(`${q} ${N[1]}`, d)}`, steps: st, pic(d, X, H) { const c = Math.min(150, (H - 110) / (p + q)), out = [], hh = (p + q) * c + 50; range(k, i => { const x = 500 + (i - (k - 1) / 2) * 400, hot = d.one && !i; out.push(box('b' + i + (hot ? 'h' : ''), x, H / 2, 330, hh, { c: hot ? BLUE : '#c3ccd6', w: hot ? 8 : 4, rx: 24, f: '#fbfcfd' })); range(p + q, j => { const ly = H / 2 + hh / 2 - 25 - (j + .5) * c; out.push(cube(`c${i}_${j}`, x, ly, c * .97, j < p ? C[0] : C[1], d.one && i ? { o: .3 } : null)); if (hot && j < p) out.push(T('m' + j, x + c * .5 + 34, ly, j + 1, 54, '#b85a14')); if (hot && d.ok && j >= p) out.push(T('n' + j, x + c * .5 + 34, ly, j - p + 1, 54, BLUE)); }); }); return out; } }; }
    N.forEach((t, i) => st.push({ say: `${i ? 'Next' : 'First'}, a tower for ${col[i](t)}. Count: ${count(0, V[i])}. ${col[i](V[i])}.`, d: { n: i + 1 } }));
    const W0 = `The words say ${N.join(n > 2 ? ', then ' : ' to ')}. Keep that order`;
    if (!A) st.push({ say: `${W0}: ${a(rt)}.` + end('The order of the numbers is the order of the words.', `${cap(N.join(' to '))} is <b>${rt}</b>.`), d: { n, s: 1, ok: 1 } });
    else st.push({ say: `${cap(N[0])} first, then ${N[1]}: ${A === 'swap' ? a(rt) : y(rt)}.`, d: { n, s: 1 } }, { say: `Now ${N[1]} first. Swap the towers: ${A === 'swap' ? a(sw) : o(sw)}.` + (A === 'swap' ? end('Change the order of the words. Change the order of the numbers.', `${cap(N[1])} to ${N[0]} is <b>${sw}</b>.`) : ` The first number is now ${N[1]}. The same? ${a('False')}.` + end(`${rt} means ${V[0]} ${N[0]}. ${sw} means ${V[1]} ${N[0]}.`, `<b>${rt}</b> is not <b>${sw}</b>.`)), d: { n, s: 1, w: 1, ok: 1 } });
    return { ans: A === 'claim' ? 'False' : V, eq: d => A === 'claim' ? `${W(`${rt} = ${sw}?`)}${E.a('False', d)}` : A === 'swap' ? `${E.a(rt, d)}${W('and')}${E.a(sw, d)}` : `${W(N.join(' : ') + ' =')}${E.a(rt, d)}`, steps: st, pic(d, X, H) { const mx = Math.max(...V), q = Math.min(120, (H - 200) / mx), yb = H - 160, gx = Math.min(330, 940 / n), out = [], x = i => 500 + ((d.w ? n - 1 - i : i) - (n - 1) / 2) * gx, big = d.ok && A !== 'claim' ? BLUE : INK;
      out.push(line('fl', 60, yb, 940, yb, INK, 6, 0, { in: 'fade' })); N.forEach((t, i) => { if (i < d.n) range(V[i], k => out.push(cube(`c${i}_${k}`, x(i), yb - (k + .5) * q, q * .97, C[i]))); else out.push(box('e' + i, x(i), yb - q / 2, q * .94, q * .94, { c: GREY, d: 1, w: 3 })); out.push(T('n' + i, x(i), yb + 34, t, Math.min(...N.map(z => fit(z, gx - 20, 46))), INK, { in: 'fade' })); if (i < d.n) out.push(T('v' + i, x(i), yb + 108, V[i], 84, d.s ? big : INK)); });
      if (d.s) range(n - 1, i => out.push(T('co' + i, 500 + (i + .5 - (n - 1) / 2) * gx, yb + 104, ':', 84, big))); return out; } };
  });

  add('clues', w => {
    const M = String(w.tower), n = M.length, O = w.order, st = [], done = new Set();
    O.forEach((p, k) => { const c = nmC(M[p]); let t; if (p === 0) t = `${y(cap(c))} is at the bottom. Put it down first.`; else if (p === n - 1) t = `${y(cap(c))} is on top. Leave ${n - 2} spaces.`;
      else if (done.has(p + 1) && done.has(p - 1)) t = `${y(cap(c))} is between ${nmC(M[p - 1])} and ${nmC(M[p + 1])}.`; else if (done.has(p + 1)) t = `${y(cap(c))} is just below ${nmC(M[p + 1])}.`; else t = `${y(cap(c))} is just above ${nmC(M[p - 1])}.`;
      done.add(p); const lastq = k === n - 1; st.push({ say: t + (lastq ? ` From the bottom: ${a(L(M).map(nmC).join(', '))}.` + end('Do the clues we are sure of first.', `<b>${cap(nmC(M[0]))}</b> at the bottom, <b>${nmC(M[n - 1])}</b> on top.`) : ''), d: { on: O.slice(0, k + 1), now: p } }); });
    return { ans: null, eq: eqW('Bottom to top:', L(M).map(nmC).join(', ')), steps: st, pic(d, X, H) { const q = Math.min(150, (H - 50) / (n + .1)), yb = H / 2 + (n - 1) * q * .51, Y = i => yb - i * q * 1.02;
      return range(n, i => d.on.includes(i) ? cube('c' + i, 420, Y(i), q, M[i]) : box('e' + i, 420, Y(i), q * .94, q * .94, { c: GREY, d: 1, w: 3 })).concat(d.on.map(i => ({ id: 'w' + i, x: 420 + q * .72, y: Y(i), g: txt(nmC(M[i]), 48, i === d.now ? BLUE : INK, 'start'), in: 'pop' })), T('b', 420 - q * .72, Y(0), 'bottom', 38, GREY, { g: txt('bottom', 38, GREY, 'end') }), T('t', 420 - q * .72, Y(n - 1), 'top', 38, GREY, { g: txt('top', 38, GREY, 'end') })); } };
  });

  add('same', w => {
    const TW = w.towers, n = TW[0].length, m = TW.length, like = w.like, nm = i => w.names ? w.names[i] : like ? (i ? `tower ${i}` : 'the yellow card') : `tower ${i + 1}`;
    let P = null; for (let i = 0; i < m && !P; i++) for (let j = i + 1; j < m; j++) if (TW[i] === TW[j] && (!like || i === 0)) { P = [i, j]; break; } if (!P) return null;
    const pos = i => i === 0 ? 'bottom' : i === n - 1 ? 'top' : 'middle', st = [{ say: like ? `This is the card: ${y(L(TW[0]).map(nmC).join(', '))}, from the bottom up.` : `Look at the ${m} towers. Same means every cube matches.`, d: { r: -1 } }];
    range(n, i => { const C = TW.map(t => t[i]), un = [...new Set(C)]; st.push({ say: `Look at the ${pos(i)} cubes: ${ands(C.map((c, j) => o(nmC(c))))}. ` + (un.length === 1 ? 'All match.' : like ? ands(C.map((c, j) => j && c !== C[0] ? cap(nm(j)) : '').filter(Boolean)) + ' does not match.' : `${cap(nm(C.findIndex(c => C.filter(z => z === c).length === 1)))} is different.`), d: { r: i, bad: TW.map((t, j) => like ? L(t.slice(0, i + 1)).some((c, k) => c !== TW[0][k]) : !P.includes(j) && L(t.slice(0, i + 1)).some((c, k) => c !== TW[P[0]][k])) } }); });
    const Z = st.length > 5 ? 5 : st.length; st.length = Z; const who = like ? `${cap(nm(P[1]))} is the same as the card` : `${cap(nm(P[0]))} and ${nm(P[1])} are the same`;
    st.push({ say: `${a(who)}: ${TW[P[0]].split('').map(nmC).join(', ')}.` + end('Every cube is the same color, in the same place.', `<b>${cap(nm(P[1]))}</b> matches.`), d: { r: -1, ok: 1, bad: TW.map((_, j) => !P.includes(j)) } });
    return { ans: null, eq: eqW('The same:', like ? nm(P[1]) : P.map(i => i + 1).join(' and ')), steps: st, pic(d, X, H) { const q = Math.min(130, (H - 130) / n), yb = H - 100 - q / 2, Y = i => yb - i * q * 1.02, gap = Math.min(300, 900 / m), out = [];
      TW.forEach((t, j) => { const x = mid(m, j, gap); if (like && !j) out.push({ id: 'card', x, y: (Y(0) + Y(n - 1)) / 2, g: `<rect x="${-q * .75}" y="${-(n * q * 1.02) / 2 - 16}" width="${q * 1.5}" height="${n * q * 1.02 + 32}" rx="18" fill="#fff3c4" stroke="#d4a514" stroke-width="5"/>`, in: 'fade' });
        const bad = d.bad && d.bad[j]; L(t).forEach((c, i) => out.push(cube(`t${j}_${i}`, x, Y(i), q, c, bad ? { o: .35 } : null))); out.push(T('n' + j, x, H - 50, like ? (j ? `tower ${j}` : 'card') : `${j + 1}`, 46)); if (d.ok && P.includes(j)) out.push(ring('ok' + j, x, (Y(0) + Y(n - 1)) / 2, q * 1.5, n * q * 1.02 + 34)); });
      if (d.r >= 0) out.push(ring('rw', 500, Y(d.r), gap * (m - 1) + q * 1.4, q * 1.14, '#C98A00')); return out; } };
  });

  add('stack', w => {
    const R = w.ref, PUT = w.put, lr = /left|right/.test(PUT[0][1]), n = PUT.length, OP = { above: 'below', below: 'above', under: 'on', left: 'right', right: 'left' }, tb = t => `the ${t}`, wd = r => r === 'left' || r === 'right' ? `on the ${r} side of` : r;
    const st = [{ say: `Find ${y(tb(R))}. Put its block down first.`, d: { n: 0 } }];
    PUT.forEach(([t, r], i) => { st.push({ say: w.draw ? `${cap(tb(t))} goes ${o(wd(r))} ${tb(R)}. ${{ above: 'Above means higher', below: 'Below means lower', under: 'Under means lower' }[r] || `${cap(r)} is this side`}.` : `Now find ${o(tb(t))}. Put its block where it is.`, d: { n: i + 1 } }); });
    if (!w.draw) st.push({ say: `Look at ${o(tb(PUT[0][0]))}. It is ${lr ? `on the ${PUT[0][1]}` : PUT[0][1] === 'above' ? 'higher' : 'lower'}.`, d: { n, ar: 1 } });
    st.push({ say: ands(PUT.map(([t, r], i) => `${i ? tb(t) : cap(tb(t))} is ${a(wd(r))} ${tb(R)}`)) + '.' + end(lr ? 'Start at the square. Look which side.' : n > 1 ? 'Above is higher up. Below is lower down.' : PUT[0][1] === 'above' ? 'Higher up means above.' : `Lower down means ${PUT[0][1]}.`, `The <b>${PUT[0][0]}</b> is <b>${PUT[0][1]}</b> the ${R}.`.replace(/<b>(left|right)<\/b> the/, '<b>$1</b> of the')), d: { n, ar: 1, ok: 1 } });
    return { ans: null, eq: d => `${W('The ' + PUT[0][0] + ' is')}${E.a(PUT[0][1], d)}${W(lr ? 'of the ' + R : 'the ' + R)}`, steps: st, pic(d, X, H) {
      const lv = r => r === 'above' || r === 'on' ? -1 : 1, has = r => PUT.some(z => lv(z[1]) === r), rows = lr ? 1 : 1 + (has(-1) ? 1 : 0) + (has(1) ? 1 : 0), q = Math.min(240, (H - 50) / rows - 6), y0 = lr ? H / 2 : H / 2 - ((has(1) ? 1 : 0) - (has(-1) ? 1 : 0)) * q * .515, cx = 440;
      const blk = (id, x, yy, t, c) => ({ id, x, y: yy, in: 'drop', g: `<rect x="${-q / 2}" y="${-q / 2}" width="${q}" height="${q}" rx="${q * .09}" fill="${c}" stroke="${INK}" stroke-width="5"/><g>${K.pic(t, q * .72)}</g>` });
      const at = r => lr ? [r === 'left' ? 500 - q * 1.06 : 500 + q * 1.06, H / 2] : [cx, y0 + lv(r) * q * 1.03], out = [blk('ref', lr ? 500 : cx, y0, R, '#fff3c4')];
      if (!lr) out.push(line('ax', 110, H - 40, 110, 52, GREY, 6), { id: 'ah', x: 110, y: 40, g: `<path d="M-16 18L0 -6L16 18" fill="none" stroke="${GREY}" stroke-width="6" stroke-linecap="round"/>`, in: 'fade' }, T('hi', 135, 56, 'higher', 40, GREY, { g: txt('higher', 40, GREY, 'start') }), T('lo', 135, H - 48, 'lower', 40, GREY, { g: txt('lower', 40, GREY, 'start') }));
      PUT.slice(0, d.n).forEach(([t, r], i) => { const [x, yy] = at(r); out.push(blk('p' + i, x, yy, t, '#ffe2c4')); if (d.ok) out.push(ring('r' + i, x, yy, q + 14, q + 10)); if (d.ok && !lr) out.push(T('l' + i, cx + q * .62, yy, r, 60, BLUE, { g: txt(r, 60, BLUE, 'start') })); if (d.ok && lr) out.push(T('l' + i, x, yy + q * .5 + 44, r, 54, BLUE)); });
      if (d.ar && !d.ok && !lr) { const [, yy] = at(PUT[0][1]); out.push(line('ar', cx + q * .75, y0, cx + q * .75, yy, BLUE, 9)); out.push({ id: 'arh', x: cx + q * .75, y: yy, r: yy < y0 ? 0 : 180, g: `<path d="M-20 24L0 -4L20 24" fill="none" stroke="${BLUE}" stroke-width="9" stroke-linecap="round"/>`, in: 'fade' }); }
      return out; } };
  });

  // a thing of a length, drawn from x to the right
  const OBJ = { ribbon: '#e58ab5', brush: '#b07a45', pencil: '#f5c518', straw: '#ec7fb0', marker: '#3b7dd8', eraser: '#f7b6d2', crayon: '#e5484d', 'glue stick': '#7fb9e2', pen: '#3b7dd8', line: '#3b7dd8', worm: '#7ccf6a', spoon: '#9aa4ae', key: '#f5c518', car: '#e5484d', 'purple rod': '#9b59b6' };
  const objG = (t, l, h, more) => { const c = OBJ[t] || '#7fb9e2', s = `stroke="${INK}" stroke-width="4" stroke-linejoin="round"`; if (t === 'line') return `<rect x="0" y="${-h * .12}" width="${l}" height="${h * .24}" fill="${c}"/>`; const tip = /pencil|pen|crayon|marker/.test(t) ? h * .7 : 0;
    // the slide has this one thing: its own drawing (tk/slidecolors.js)
    const S = window.AwsajSlide, g = more && more.E ? more : S && S.longs && !more && t !== 'line' && l > h * 2 ? S.longs(1)[0] : null; if (g && g.n && (more || g.w > g.h * 2)) { const q = Math.min(h * 1.15, l * g.h / g.w), v = S.cut(g, 0, -q / 2, l, q); if (v) return v; }
    return (tip ? `<path d="M${l - tip} ${-h / 2}L${l} 0L${l - tip} ${h / 2}Z" fill="#f0d2a4" ${s}/>` : '') + `<rect x="0" y="${-h / 2}" width="${l - tip}" height="${h}" rx="${/worm|spoon|straw/.test(t) ? h / 2 : 8}" fill="${c}" ${s}/>` + (t === 'brush' ? `<rect x="${l * .7}" y="${-h * .62}" width="${l * .3}" height="${h * 1.24}" rx="6" fill="#5b6673" ${s}/>` : t === 'pencil' ? `<rect x="0" y="${-h / 2}" width="${h * .5}" height="${h}" fill="#ec7fb0" ${s}/>` : t === 'worm' ? `<circle cx="${l - h * .4}" cy="${-h * .1}" r="${h * .1}" fill="${INK}"/>` : '') + txt('', 1); };
  const obj = (t, x, yy, l, h, ex) => Object.assign({ id: 'obj' + ((ex && ex.i) || ''), x, y: yy, g: objG(t, l, h, ex && (ex.m || ex.i)) + (l > wide(t, 40) + h && !/line|brush/.test(t) ? `<g transform="translate(${l / 2} 0)">${txt(t, 40, INK)}</g>` : ''), in: 'fade' }, ex);

  add('units', w => {
    const U = w.units, len = w.len, st = [{ say: `Here is the ${y(w.obj)}. Line up the cubes with one end.`, d: { n: 0 } }];
    U.forEach(([p, n, t], i) => st.push({ say: `Put ${i ? g(t) : o(t)} under it, end to end. Count: ${count(0, n)}. ${Math.abs(p * n - len) > .06 ? 'About ' : ''}${i ? g(n) : o(n)}.`, d: { n: i + 1 } }));
    const [A, B] = U, bg = A[0] > B[0] ? A : B, sm = bg === A ? B : A, un = t => w.inch ? (/inch/.test(t) ? 'inches' : 'centimeters') : t, ab = z => (Math.abs(z[0] * z[1] - len) > .06 && !(w.inch && /inch/.test(z[2])) ? 'about ' : '');
    st.push({ say: `The ${w.obj} is ${a(`${ab(A)}${A[1]} ${un(A[2])}`)}, or ${a(`${ab(B)}${B[1]} ${un(B[2])}`)}.` + end('The big unit needs fewer. The small unit needs more.', `<b>${bg[1]}</b> big units, <b>${sm[1]}</b> small units.`), d: { n: 2, ok: 1 } });
    return { ans: w.ans || U.map(u => u[1]), eq: d => `${E.a(`${A[1]} ${un(A[2])}`, d)}${W('or')}${E.a(`${ab(B)}${B[1]} ${un(B[2])}`, d)}`, steps: st, pic(d, X, H) {
      const mx = Math.max(len, ...U.map(u => u[0] * u[1])), s = Math.min(900 / mx, H * .3 / Math.max(...U.map(u => u[0]))), x0 = 500 - mx * s / 2, out = [], hs = U.map(u => Math.min(u[0] * s, H * .3)), oh = Math.min(90, H * .14), tot = oh + hs[0] + hs[1] + 210, y0 = (H - tot) / 2; let yy = y0 + oh / 2;
      out.push(obj(w.obj, x0, yy, len * s, oh), line('l0', x0, y0 - 8, x0, y0 + tot - 90, GREY, 4, 1)); yy = y0 + oh + 18;
      U.forEach(([p, n, t], i) => { const q = p * s, h = Math.min(q, H * .3); if (i < d.n) { range(n, k => out.push(/clip/.test(t) ? { id: `u${i}_${k}`, x: x0 + (k + .5) * q, y: yy + q * .3, in: 'drop', g: `<rect x="${-q * .47}" y="${-q * .15}" width="${q * .94}" height="${q * .3}" rx="${q * .15}" fill="#fff" stroke="#6b7a88" stroke-width="11"/>` } : cube(`u${i}_${k}`, x0 + (k + .5) * q, yy + q / 2, q * .985, i ? 'g' : 'o'))); if (q > 46) range(n, k => out.push(T(`n${i}_${k}`, x0 + (k + .5) * q, yy + (/clip/.test(t) ? q * .3 : q / 2), String(k + 1), Math.min(48, q * .5)))); out.push({ id: 'c' + i, x: 500, y: yy + (/clip/.test(t) ? q * .5 : q) + 36, g: txt(`${n} ${t}`, 44, d.ok ? BLUE : i ? GREEN : '#b85a14'), in: 'pop' }); } yy += h + 90; });
      return out; } };
  });

  add('train', w => {
    const t = w.obj, len = w.len, st = [], who = w.who, cl = w.claim, sh = w.start || 0; let S;
    if (w.rod) { st.push({ say: `Here is 1 ${y(t)}.`, d: { m: 0 } }, { say: `Put ${o(w.rod)} rods under it, end to end: ${count(0, len)}.`, d: { m: 1 } }, { say: `${a(`${len} ${w.rod}`)} rods are as long as 1 ${t}. The ${t} is ${a('double')} the ${w.rod} rod.` + end('Double means 2 of the same.', `<b>2 ${w.rod}</b> rods, <b>1 ${t.replace(/ rod/, '')}</b> rod.`), d: { m: 1, ok: 1 } }); }
    else if (w.mix) { st.push({ say: `${who} says ${y(cl)}. Look: a cube, a paper clip and a big cube. They are not the same size.`, d: { m: 0 } }, { say: `Take them away. Use ${o('the same cube')} every time, end to end.`, d: { m: 1 } }, { say: `Now it is a bit more than 4 cubes. ${who} is not right: ${a('No')}.` + end('A number of things only works with same size things.', 'Use the <b>same thing</b> every time.'), d: { m: 1, ok: 1 } }); }
    else if (sh) { st.push({ say: `${who} counts all ${y(cl)} cubes. Look at the ends. The ${t} does not start at the first cube.`, d: { m: 0 } }, { say: `${o(sh)} cubes are not under the ${t}. Take ${sh === 1 ? 'it' : 'them'} away.`, d: { m: 1 } }, { say: `Now both ends are level. Count: ${g(count(0, len))}.`, d: { m: 2 } }, { say: `The ${t} is ${a(len)} cubes long, not ${cl}. Is ${who} right? ${a('No')}.` + end('Start the cubes level with the end.', `The ${t} is <b>${len} cubes</b> long.`), d: { m: 2, ok: 1 } }); }
    else if (w.gaps) { st.push({ say: `${who} counts ${y(cl)} cubes. Look: there are ${o('gaps')} between them.`, d: { m: 0 } }, { say: 'Push the cubes together. No gaps. Now they do not reach the end.', d: { m: 1 } }, { say: `Put in more cubes to the end. Count: ${g(count(0, len))}.`, d: { m: 2 } }, { say: `The ${t} is ${a(len)} cubes long, not ${cl}. Is ${who} right? ${a('No')}.` + end('No gaps when we measure.', `The ${t} is <b>${len} cubes</b> long.`), d: { m: 2, ok: 1 } }); }
    else return null;
    const N = w.mix ? 5 : w.rod ? len : Math.max(len + sh, cl), q = Math.min(170, 900 / N, H0() * .4), SH = [];
    function H0() { return 600; }
    return { ans: w.mix ? 'No' : w.rod ? 'double' : /^No/.test('No') ? ['No', len] : null, eq: d => w.rod ? `${W('1 ' + t + ' =')}${E.a(`${len} ${w.rod}`, d)}` : w.mix ? `${W('Is it 3 long?')}${E.a('No', d)}` : `${W(`Is it ${cl}?`)}${E.a(`No, ${len}`, d)}`, steps: st, pic(d, X, H) { void SH;
      const x0 = 500 - N * q / 2, oh = Math.min(100, q * .7), y1 = H / 2 - 30, y0 = y1 - q / 2 - oh / 2 - 24, y2 = y1 + q / 2 + 60, out = [], C = w.rod ? 'r' : 'y';
      out.push(obj(t, x0 + sh * q, y0, (w.mix ? 4.47 : len) * q, oh));
      out.push(line('e0', x0 + sh * q, y0 - oh / 2 - 14, x0 + sh * q, y1 + q / 2 + 14, d.m || !sh ? GREY : RED, 5, 1));
      if (w.mix && !d.m) out.push(cube('x0', x0 + q / 2, y1, q * .98, 'y'), { id: 'x1', x: x0 + q * 1.98, y: y1, g: `<rect x="${-q * .97}" y="${-q * .25}" width="${q * 1.94}" height="${q * .5}" rx="${q * .25}" fill="#fff" stroke="#6b7a88" stroke-width="12"/><rect x="${-q * .7}" y="${-q * .1}" width="${q * 1.4}" height="${q * .2}" rx="${q * .1}" fill="none" stroke="#6b7a88" stroke-width="9"/>`, in: 'fade' }, cube('x2', x0 + q * 3.72, y1 - q * .25 + q * .25, q * 1.48, 'b'));
      const pos = w.mix ? (d.m ? range(5, k => k) : []) : sh ? range(N, k => k).filter(k => !d.m || (k >= sh && k < sh + len)) : w.gaps && !d.m ? range(cl, k => k * (len - 1) / (cl - 1)) : w.gaps ? range(d.m > 1 ? len : cl, k => k) : w.rod && !d.m ? [] : range(len, k => k);
      pos.forEach((p, i) => out.push(cube('c' + (sh ? p : i), x0 + (p + .5) * q, y1, q * .98, C)));
      if (d.m > 1 || w.rod && d.m || w.mix && d.m) range(w.mix ? 4 : len, k => out.push(T('n' + k, x0 + (k + sh + .5) * q, y1, String(k + 1), Math.min(56, q * .5))));
      if (!d.m && !w.mix && !w.rod) range(cl, k => out.push(T('m' + k, x0 + ((sh ? k : k * (len - 1) / (cl - 1)) + .5) * q, y1, String(k + 1), Math.min(50, q * .45), GREY)));
      if (d.ok) out.push({ id: 'say', x: x0 + (sh + (w.mix ? 2.2 : len / 2)) * q, y: y2 + 6, g: txt(w.mix ? 'the same cube every time' : w.rod ? `2 ${w.rod} rods` : `${len} cubes`, 56, BLUE), in: 'pop' });
      return out; } };
  });

  const tallyG = (n, h) => { const s = []; let x = 0; for (let i = 0; i < n; i++) { if (i % 5 === 4) { s.push(`M${x - h * 1.35} ${h * .3}L${x - h * .12} ${-h * .3}`); x += h * .25; } else { s.push(`M${x} ${-h / 2}V${h / 2}`); x += h * .32; } } return `<path d="${s.join('')}" transform="translate(${-x / 2 + h * .15} 0)" fill="none" stroke="${INK}" stroke-width="6" stroke-linecap="round"/>`; };
  K.tallyG = tallyG;
  add('graph', w => {
    const N = w.names, V = w.vals, n = N.length, max = Math.max(...V), C = ['b', 'r', 'g', 'o', 'p'], st = [{ say: n > 1 ? `Read the ${w.from === 'tally' ? 'tally chart' : 'table'}. One block is ${y(1)}. Start at 0.` : `We need ${y(V[0])} blocks for ${N[0]}. One block is 1. Start at 0.`, d: { n: 0 } }];
    if (n > 1) range(n, i => st.push({ say: `${o(cap(N[i]))}: ${w.from === 'tally' ? `count the marks in 5s, then 1s: ${y(V[i])}` : `the table says ${y(V[i])}`}. Shade ${V[i]} blocks.` + (i === n - 1 ? ` ${ands(N.map((t, j) => `${t} ${a(V[j])}`))}.` + end('Each block shows 1. The top block is at the number.', `<b>${cap(N[i])}</b> has <b>${V[i]}</b> blocks.`) : ''), d: { n: i + 1, now: i } }));
    else { const h = Math.ceil(V[0] / 2); st.push({ say: `Shade the first ${o(h)}, one on top of the other: ${count(0, h)}.`, d: { n: 1, part: h } }, { say: `Keep going to ${V[0]}. ${a(V[0])} blocks for ${N[0]}.` + end(`The top block is level with ${V[0]}.`, `<b>${V[0]}</b> blocks for ${N[0]}.`), d: { n: 1, now: 0 } }); }
    return { ans: V, eq: d => N.map((t, i) => `${W(t)}${E.a(V[i], d)}`).join(' '), steps: st, pic(d, X, H) {
      const out = [], tb = w.from ? 1 : 0, top = Math.max(max + 1, w.max || 0), q = Math.min(104, (H - 110) / top), x0 = tb ? 490 : 380, yb = H - 72, gx = Math.min(230, (980 - x0 - 30) / n), nf = Math.min(...N.map(t => fit(t, gx - 14, 44))), cx = i => x0 + 36 + gx * (i + .5);
      range(top + 1, k => { out.push(line('g' + k, x0, yb - k * q, x0 + 36 + gx * n, yb - k * q, k ? '#cfd8e0' : INK, k ? 3 : 6, 0, { in: 'fade' })); if (q > 34 || k % 2 === 0) out.push(T('s' + k, x0 - 32, yb - k * q, String(k), Math.min(40, q * .95), INK, { in: 'fade' })); });
      N.forEach((t, i) => { out.push(T('n' + i, cx(i), yb + 34, t, nf, INK, { in: 'fade' })); if (i < d.n) range(i === 0 && d.part ? d.part : V[i], k => out.push(cube(`c${i}_${k}`, cx(i), yb - (k + .5) * q, q * .97, w.colors ? w.colors[i] : C[i % 5]))); });
      if (d.now != null) out.push(line('lv', x0, yb - V[d.now] * q, cx(d.now) + q * .5, yb - V[d.now] * q, BLUE, 7), T('v' + d.now, cx(d.now), yb - V[d.now] * q - 34, String(V[d.now]), 52, BLUE));
      if (tb) { const rh = Math.min(110, (H - 60) / n), ty = H / 2 - n * rh / 2; N.forEach((t, i) => { const yy = ty + (i + .5) * rh; out.push(box('t' + i, 200, yy, 360, rh, { f: d.now === i ? '#fff3c4' : '#fff', c: '#8a97a5', w: 3, rx: 0 }), T('tn' + i, 112, yy, t, Math.min(...N.map(z => fit(z, 172, 42))), INK, { in: 'fade' }), w.from === 'tally' ? { id: 'ty' + i, x: 295, y: yy, g: tallyG(V[i], Math.min(56, rh * .55)), in: 'fade' } : T('tv' + i, 300, yy, String(V[i]), 54, '#7a5a00', { in: 'fade' })); }); }
      return out; } };
  });

  add('tall', w => {
    const N = w.names, V = w.h, n = N.length, A = w.ask, C = ['b', 'r', 'g', 'o', 'p'], up = !/short|few|less|small|light/.test(A), hi = V.indexOf(Math.max(...V)), lo = V.indexOf(Math.min(...V)), win = up ? hi : lo, un = w.unit || 'cubes', nm = i => /^[A-F]$/.test(N[i]) ? N[i] : `the ${N[i]}`;
    const ord = V.map((_, i) => i).sort((i, j) => V[i] - V[j]), st = [{ say: `${w.lie ? 'Put cubes under each one' : 'Make each tower with cubes'}: ${ands(V.map((v, i) => `${nm(i)} ${y(v)}`))}. ${w.lie ? 'The ends are level.' : 'The bottoms are level.'}`.replace(/: the /, ': the '), d: { c: 1 } }];
    if (w.order) { ord.forEach((i, k) => st.push({ say: `${k === 0 ? 'The shortest' : k === n - 1 ? 'The tallest' : 'The next one'} has ${o(V[i])} cube${V[i] === 1 ? '' : 's'}. Write ${a(k + 1)}.` + (k === n - 1 ? ` The numbers are ${a(V.map((_, j) => ord.indexOf(j) + 1).join(', '))}.` + end('From short to tall, each tower has more cubes.', `<b>${ands(ord.map(j => String(V[j])))}</b>: short to tall.`) : ''), d: { c: 1, k: k + 1 } })); }
    else if (w.each) { const d0 = V[0] - V[1]; st.push({ say: `Look across from the top of the short tower. ${g(d0)} ${N[0].replace(/s$/, '')} has no partner.`, d: { c: 1, l: 1, m: 1 } }, { say: `Can each ${N[0].replace(/s$/, '')} have a ${N[1].replace(/s$/, '')}? ${a('No')}. ${V[1]} is ${d0} fewer than ${V[0]}.` + end('Count both groups. Spread out does not mean more.', `<b>${V[0]} ${N[0]}</b>, only <b>${V[1]} ${N[1]}</b>.`), d: { c: 1, l: 1, m: 1, ok: 1 } }); }
    else { const oth = V.map((v, i) => i).filter(i => i !== win); st.push({ say: w.lie ? `Look at the ends. ${cap(nm(hi))} goes further.` : `Look across from the top of ${nm(n > 2 ? win : lo)}. ${n > 2 ? `The others are ${up ? 'lower' : 'higher'}.` : `${cap(nm(hi))} goes ${o(`${V[hi] - V[lo]} higher`)}.`}`, d: { c: 1, l: 1, m: n < 3 } }, { say: `${cap(nm(win))} ${w.verb || 'is'} ${a(A)}${n < 3 && /er$|more$|fewer$/.test(A) ? ` ${/^(shorter|taller|longer|bigger|smaller|heavier|lighter|more|fewer|holds more)$/.test(A) ? 'than ' + nm(oth[0]) : ''}` : ''}.${w.then ? ' ' + w.then.replace(/\[(.*?)\]/g, (m, t) => a(t)) : ''}` + end(`${V[win]} is ${n < 3 ? (up ? 'more' : 'less') + ' than ' + V[oth[0]] : up ? 'the greatest number' : 'the smallest number'}.`, `<b>${cap(nm(win))}</b> ${w.verb || 'is'} <b>${A}</b>.`), d: { c: 1, l: 1, m: n < 3, ok: 1 } }); }
    return { ans: w.ans || null, eq: w.order ? eqW('Order:', V.map((_, j) => ord.indexOf(j) + 1).join(', ')) : w.each ? eqW(`One ${N[1].replace(/s$/, '')} each?`, 'No') : d => `${W(w.verb ? cap(w.verb) + ' ' + A + ':' : cap(A) + ':')}${E.a(N[win], d)}`, steps: st, pic(d, X, H) {
      const out = [], mx = Math.max(...V), it = w.things; if (w.lie) { let M = null; try { M = window.AwsajSlide && window.AwsajSlide.match(V, N, true); } catch (e) { M = null; } const q = Math.min(800 / mx, 110, (H - 40) / (n * 2.3)), rh = H / n, x0 = 500 - mx * q / 2; V.forEach((v, i) => { const y0 = rh * (i + .5); out.push(obj(N[i], x0, y0 - q * .55, v * q, Math.min(80, q * .8), { i: i + 1, id: 'ob' + i, m: M && M[i] })); range(v, k => out.push(cube(`c${i}_${k}`, x0 + (k + .5) * q, y0 + q * .42, q * .96, C[i]))); if (d.ok && i === win) out.push(ring('w', x0 + v * q / 2, y0, v * q + 36, q * 2.1)); }); out.push(line('l0', x0, 14, x0, H - 14, GREY, 5, 1)); if (d.l) out.push(line('l1', x0 + V[lo] * q, 14, x0 + V[lo] * q, H - 14, BLUE, 5, 1)); return out; }
      const tp = w.order ? 110 : 60, bt = it ? 150 : 90, q = Math.min(112, (H - tp - bt) / mx), yb = H - bt, gx = Math.min(330, 900 / n), x = i => mid(n, i, gx);
      out.push(line('fl', 60, yb, 940, yb, INK, 6, 0, { in: 'fade' }));
      V.forEach((v, i) => { range(v, k => out.push(cube(`c${i}_${k}`, x(i), yb - (k + .5) * q - 3, q * .97, C[i]))); if (it) out.push(thing('it' + i, x(i), yb + 50, 84, it[i])); out.push(T('n' + i, x(i), H - 36, N[i], fit(N[i], gx - 10, 50), INK, { in: 'fade' })); if (q > 30) out.push(T('v' + i, x(i) + q * .5 + 34, yb - v * q + q / 2 - 3, String(v), 46, d.ok && i === win ? BLUE : GREY)); });
      const ln = n > 2 && !w.each ? win : lo; if (d.l) out.push(line('lv', x(0) - q, yb - V[ln] * q - 5, x(n - 1) + q * 1.4, yb - V[ln] * q - 5, BLUE, 5, 1));
      if (d.m && V[hi] > V[lo]) out.push(ring('mo', x(hi), yb - (V[hi] + V[lo]) / 2 * q - 3, q * 1.24, (V[hi] - V[lo]) * q + 10, GREEN));
      if (d.ok && !w.each) out.push(ring('w', x(win), yb - V[win] / 2 * q, q * 1.6, V[win] * q + 24));
      if (d.k) ord.slice(0, d.k).forEach((i, k) => out.push({ id: 'o' + i, x: x(i), y: yb - V[i] * q - 54, g: `<circle r="38" fill="${BLUE}"/>${txt(k + 1, 48, '#fff')}`, in: 'pop' }));
      return out; } };
  });

  add('tens', w => {
    const N = w.nums, n = N.length, A = w.ask, nt = v => Math.floor(v / 10), st = [], tn = v => `${pl(nt(v), 'ten')}${v % 10 ? ` and ${pl(v % 10, 'one')}` : ''}`; let eq, ans = null;
    if (A === 'many' || A === 'claim') { const v = N[0], k = nt(v); st.push({ say: A === 'claim' ? `${w.who} says 5 tens is ${y(w.claim)}. Make ${o(k + ' tens')}. Each tower is 10 cubes.` : `Each tower is ${y('1 ten')}: 10 cubes.`, d: { n: A === 'claim' ? 1 : 1 } }, { say: `Count the towers: ${count(0, k)}. ${o(`${k} tens`)}.`, d: { n: 1, c: 1 } }, { say: `Count in tens: ${range(k, i => (i + 1) * 10).join(', ')}. ${k} tens = ${a(v)}.` + (A === 'claim' ? ` Is ${w.who} right? ${a('No')}.` : '') + end('Each tower is 10, so count in 10s.', `<b>${k} tens</b> is <b>${v}</b>.`), d: { n: 1, c: 2 } }); eq = d => `${W(`${k} tens =`)}${E.a(v, d)}`; ans = A === 'claim' ? 'No' : null; }
    else if (A === 'which') { st.push({ say: `Make each picture with towers of 10. ${y(w.is)} is ${o(`${nt(w.is)} tens`)}.`, d: { n: 1 } }, { say: `Count each one: ${ands(N.map((v, i) => `${w.names[i]} is ${o(v)}`))}.`, d: { n: 1, c: 3 } }, { say: `${a(ands(N.map((v, i) => v === w.is ? w.names[i] : '').filter(Boolean)))} show ${w.is}.` + end(`${nt(w.is)} full tens and 0 ones make ${w.is}.`, `<b>${nt(w.is)} full tens</b> is <b>${w.is}</b>.`), d: { n: 1, c: 3, ok: 1 } }); eq = eqW(`${w.is}:`, ands(N.map((v, i) => v === w.is ? w.names[i] : '').filter(Boolean))); }
    else if (A === 'more') { const [p, q] = N; st.push({ say: `Make ${y(p)}: ${o(tn(p))}.`, d: { n: 1, only: 1 } }, { say: `Make ${y(q)}: ${g(tn(q))}.`, d: { n: 1 } }, { say: `The tens are the same. Look at the ones: ${p % 10} is more than ${q % 10}.`, d: { n: 1, m: 1 } }, { say: `So ${a(`${p} > ${q}`)}.` + end('Same tens: the ones tell us.', `<b>${p}</b> is greater than <b>${q}</b>.`), d: { n: 1, m: 1, c: 3 } }); eq = d => `${E.g(p)}${E.a('>', d)}${E.g(q)}`; }
    else { const v = N[0], t = nt(v) * 10, r = v % 10; st.push({ say: `Make ${y(v)}: ${o(tn(v))}.`, d: { n: 1, only: 1 } }, { say: `Double means 2 of them. Make ${y(v)} again.`, d: { n: 1 } }, { say: `Put the tens together: ${t} + ${t} = ${o(t * 2)}. Put the ones together: ${r} + ${r} = ${g(r * 2)}.`, d: { n: 1, j: 1 } }, { say: `${t * 2} + ${r * 2} = ${a(v * 2)}. Double ${v} is ${a(v * 2)}.` + end('Double the tens, double the ones, then add.', `Double <b>${v}</b> is <b>${v * 2}</b>.`), d: { n: 1, j: 1, c: 4 } }); eq = d => `${W(`Double ${v} =`)}${E.a(v * 2, d)}`; }
    return { ans, eq, steps: st, pic(d, X, H) {
      const out = [], S = N.map(v => { const c = range(nt(v), () => 10); if (v % 10) c.push(v % 10); return c; }), q = Math.min(54, (H - 150) / 10, n > 2 ? 900 / (n * 5) : 60), yb = H - 100, cw = q * 1.35, bw = 940 / n;
      const put = (id, x, h, c) => range(h, k => out.push(cube(`${id}_${k}`, x, yb - (k + .5) * q, q * .97, c)));
      if (d.j) { const v = N[0], X1 = [380, 380 + cw], X2 = [600, 600 + cw]; put('a0', X1[0], 10, 'r'); put('b0', X1[1], 10, 'r'); put('a1', X2[0], v % 10, 'g'); put('b1', X2[1], v % 10, 'g'); out.push(T('tt', X1[0] + cw / 2, yb + 48, String(nt(v) * 20), 60, '#b85a14'), T('oo', X2[0] + cw / 2, yb + 48, String(v % 10 * 2), 60, GREEN)); if (d.c === 4) out.push(T('sum', 200, H / 2, String(v * 2), 110, BLUE)); return out; }
      S.forEach((c, i) => { if (d.only && i) return; const cx = 500 + (i - (n - 1) / 2) * bw, x0 = cx - (c.length - 1) * cw / 2, id = n === 2 && A === 'double' ? 'ab'[i] : 't' + i; c.forEach((h, j) => put(id + j, x0 + j * cw, h, h === 10 ? 'r' : 'g'));
        if (n > 1) out.push(T('v' + i, cx, yb + 50, w.names ? w.names[i] + (d.c === 3 ? `: ${N[i]}` : '') : String(N[i]), Math.min(56, bw / 5), INK, { id: 'v' + i }));
        else if (d.c) c.forEach((h, j) => out.push(T('k' + j, x0 + j * cw, yb + 44, String(d.c === 2 ? (j + 1) * 10 : j + 1), Math.min(48, cw * .62), d.c === 2 && j === c.length - 1 ? BLUE : '#b85a14')));
        if (d.ok && N[i] === w.is) out.push(ring('r' + i, cx, (yb - 10 * q + yb + 84) / 2, bw - 14, 10 * q + 110)); if (d.m) out.push(ring('m' + i, x0 + (c.length - 1) * cw, yb - c[c.length - 1] * q / 2, q * 1.35, c[c.length - 1] * q + 14, GREEN)); });
      return out; } };
  });

  add('line', w => {
    const lo = w.min || 0, hi = w.max, n = w.n, fr = w.from || 0, st = []; let eq, ans;
    if (w.between) { const [p, q] = w.between, M = range(q - p - 1, i => p + 1 + i), [A, B] = w.names; st.push({ say: `Put a cube on ${o(`${p} for ${A}`)} and on ${g(`${q} for ${B}`)}.`, d: { a: 1 } }, { say: `Greater than ${p}: go to the right of ${A}. Less than ${q}: stay to the left of ${B}.`, d: { a: 1, z: 1 } }, { say: `Fill the gap: ${M.map(a).join(' or ')}. The number can be ${a(ands(M.map(String)).replace(' and ', ' or '))}.` + end(`${ands(M.map(String))} are between ${p} and ${q}.`, `<b>${M[0]}</b> is between <b>${p}</b> and <b>${q}</b>.`), d: { a: 1, z: 1, m: 1 } }); eq = eqW('It can be', M.join(' or ')); ans = M; }
    else if (fr) { st.push({ say: `Make ${y(fr)} with cubes on the line.`, d: { n: fr } }, { say: `Count on. Put 1 more cube each time: ${o(count(fr, n))}.`, d: { n } }, { say: `The next number is ${a(n)}.` + end('Each cube is 1 more.', `<b>${range(4, i => n - 3 + i).join(', ')}</b>.`), d: { n, ok: 1 } }); eq = d => `${W(range(n - fr, i => fr + i).join(', ') + ',')}${E.a(n, d)}`; ans = null; }
    else { const h = Math.ceil(n / 2), c = w.claim; st.push({ say: c ? `${w.who} says ${y(c)}. Put cubes on the line from 0 to the arrow.` : 'Start at 0. Each cube is 1 step on the line.', d: { n: 0 } }, { say: `Put cubes in: ${o(count(0, h))}.`, d: { n: h } }, { say: `Keep counting: ${o(count(h, n))}.`, d: { n } }, { say: c ? `${n} cubes reach the arrow. It points to ${a(n)}, not ${c}: ${a('False')}.` + end('Count the steps from 0.', `The arrow points to <b>${n}</b>.`) : `The end of ${n} cubes is at ${a(n)}. Circle ${a(n)}.` + end(`${n} is ${n} steps from 0.`, `This is <b>${n}</b> on the line.`), d: { n, ok: 1 } }); eq = c ? eqW(`Does it point to ${c}?`, `No, ${n}`) : eqW(`${n} steps from 0:`, n); ans = c ? 'False' : null; }
    return { ans, eq, steps: st, pic(d, X, H) { const u = 880 / (hi - lo), x = v => 60 + (v - lo) * u, yy = H * .58, out = [], q = u * .98; out.push(line('ax', 40, yy, 965, yy, INK, 7, 0, { in: 'fade' }));
      range(hi - lo + 1, i => { const v = lo + i, hd = w.claim && v && v !== hi && !(d.ok && v === n), k = hi - lo > 12 && i % 5; if (!k) { out.push(line('t' + i, x(v), yy, x(v), yy + 22, INK, 5, 0, { in: 'fade' })); if (!hd) out.push(T('n' + v, x(v), yy + 56, String(v), Math.min(46, u * .62), d.ok && v === n || d.m && v > w.between[0] && v < w.between[1] ? BLUE : INK, { in: 'fade', id: 'nn' + v + (d.ok || d.m ? 'k' : '') })); } });
      if (w.between) { const cb = (v, c, id) => out.push(cube(id, x(v), yy - q * .5 - 6, q * .92, c)); cb(w.between[0], 'o', 'p'); cb(w.between[1], 'g', 'q'); out.push(T('pn', x(w.between[0]), yy - q - 44, w.names[0], 40, '#b85a14'), T('qn', x(w.between[1]), yy - q - 44, w.names[1], 40, GREEN)); if (d.z && !d.m) out.push(line('z', x(w.between[0]) + q * .6, yy - q * .5, x(w.between[1]) - q * .6, yy - q * .5, BLUE, 9)); if (d.m) range(w.between[1] - w.between[0] - 1, i => cb(w.between[0] + 1 + i, 'b', 'm' + i)); return out; }
      range(d.n, k => { out.push(cube('c' + k, x(k + .5), yy - q / 2 - 5, q, fr && k >= fr ? 'o' : 'b')); if (u > 50) out.push(T('l' + k, x(k + .5), yy - q / 2 - 5, String(k + 1), q * .46, '#fff')); });
      if (w.claim) out.push({ id: 'arw', x: x(n), y: yy - q - 26, g: `<path d="M0 -90V-8M-20 -34L0 -6L20 -34" fill="none" stroke="${RED}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>`, in: 'fade' });
      if (d.ok) out.push(ring('r', x(n), yy + 56, Math.min(84, u * .98), 74)); return out; } };
  });

  // a solid cut open and filled with cubes: flat sides fill, round sides leave gaps
  add('gaps', w => {
    const L = w.s, n = L.length, OUT = { can: 'M-1 0A1 1 0 1 1 1 0A1 1 0 1 1 -1 0Z', sphere: 'M-1 0A1 1 0 1 1 1 0A1 1 0 1 1 -1 0Z', cone: 'M0 -1L1 1H-1Z', box: 'M-1 -.8H1V.8H-1Z' }, CL = { can: 0, sphere: 0, cone: 0, box: 1 }; if (!L.every(k => OUT[k]) || !w.say || w.say.length !== 4) return null;
    const sq = k => { const P = []; if (k === 'cone') { const q = .3; for (let r = 0; r < 6; r++) { const c = Math.floor((2 - q * (r + 1)) / q + 1e-6); for (let i = 0; i < c; i++) P.push([(i - (c - 1) / 2) * q, 1 - q * (r + .5), q]); } } else if (k === 'box') { for (let j = 0; j < 4; j++) for (let i = 0; i < 5; i++) P.push([(i - 2) * .4, (j - 1.5) * .4, .4]); } else { const q = .36; for (let j = -3; j < 4; j++) for (let i = -3; i < 4; i++) if (Math.hypot((Math.abs(i) + .5) * q, (Math.abs(j) + .5) * q) <= 1) P.push([i * q, j * q, q]); } return P; };
    const MU = t => t.replace(/\{([^}]*)\}/g, (_, x) => y(x)).replace(/\|([^|]*)\|/g, (_, x) => o(x)).replace(/~([^~]*)~/g, (_, x) => g(x)).replace(/\[([^\]]*)\]/g, (_, x) => a(x));
    return { kind: 'fill with cubes', ans: w.ans || null, eq: eqW(w.eq[0], w.eq[1]), steps: w.say.map((t, i) => ({ say: MU(t) + (i === 3 ? end(w.why, w.echo.replace(/\*([^*]+)\*/g, '<b>$1</b>')) : ''), d: { k: i } })), pic(d, X, H) {
      const out = [], R = Math.min((H - (n > 1 ? 150 : 70)) / 2, n > 1 ? 440 / n : 340), cy = n > 1 ? R + 40 : H / 2; L.forEach((k, i) => { const cx = 1000 * (i + .5) / n, P = OUT[k], G = (f, s) => `<g transform="scale(${R.toFixed(1)})"><path d="${P}" fill="${f}" stroke="${s}" stroke-width="7" vector-effect="non-scaling-stroke" stroke-linejoin="round"/></g>`;
        out.push({ id: 'f' + i, x: cx, y: cy, g: G(d.k ? '#fff' : '#fff3bf', INK) }); if (d.k > 1 && !CL[k]) out.push({ id: 'gp' + i, x: cx, y: cy, g: G('#8fd6a8', GREEN) });
        if (d.k) sq(k).forEach((p, j) => out.push(cube(`c${i}_${j}`, cx + p[0] * R, cy + p[1] * R, p[2] * R * .97, 'o')));
        if (n > 1) out.push(T('n' + i, cx, cy + R + 60, w.names ? w.names[i] : 'ABCD'[i], 60, INK)); if (d.k === 3 && w.pick != null && w.pick === i) out.push(ring('w', cx, cy, 2 * R + 40, 2 * R + 40)); });
      return out; } };
  });
  // a solid as heights: rows front first; its cubes back to front, bottom up
  const cells = S => { const o1 = []; for (let r = S.length - 1; r >= 0; r--) S[r].forEach((h, c) => range(h, z => o1.push([c, r, z]))); return o1; };
  const isoC = (q, c) => { const e = q * .42, s = `stroke="${INK}" stroke-width="3" stroke-linejoin="round"`, t = HEX[c] || c; return `<path d="M${-q / 2} ${-q / 2}L${-q / 2 + e} ${-q / 2 - e}H${q / 2 + e}L${q / 2} ${-q / 2}Z" fill="${t}" ${s}/><path d="M${-q / 2} ${-q / 2}L${-q / 2 + e} ${-q / 2 - e}H${q / 2 + e}L${q / 2} ${-q / 2}Z" fill="#fff" fill-opacity=".5"/><path d="M${q / 2} ${-q / 2}L${q / 2 + e} ${-q / 2 - e}V${q / 2 - e}L${q / 2} ${q / 2}Z" fill="${t}" ${s}/><path d="M${q / 2} ${-q / 2}L${q / 2 + e} ${-q / 2 - e}V${q / 2 - e}L${q / 2} ${q / 2}Z" fill="#000" fill-opacity=".18"/><rect x="${-q / 2}" y="${-q / 2}" width="${q}" height="${q}" fill="${t}" ${s}/>`; };
  add('solids', w => {
    const nm = Object.keys(w.solids), S = nm.map(k => w.solids[k]), C = S.map(cells), V = C.map(c => c.length), n = nm.length, U = w.unit === 'cubes' ? v => pl(v, 'cube') : v => `${v} cm³`, st = [], col = ['b', 'o', 'g', 'p'], A = w.ask; let eq, ans = null;
    const nn = i => n > 1 ? nm[i] : 'The solid', mx = V.indexOf(Math.max(...V));
    if (w.own) { const v = V[0], S0 = S[0], b = S0.flat().filter(Boolean).length; st.push({ say: `We need ${y(v + ' cubes')}. This is one way. Put ${o(b)} cubes on the bottom.`, d: { p: b } }, { say: `Now put the other ${g(v - b)} on top. ${b} + ${v - b} = ${v}.`, d: { p: v } }, { say: `The volume is ${a(`${v} cubes`)}. Take it apart to check: ${count(0, v)}.` + end('Any solid of the same cubes has the same volume.', `My solid has <b>${v} cubes</b>.`), d: { on: 1, p: v } }); eq = eqW('Volume:', v + ' cubes'); }
    else {
      st.push({ say: n > 1 ? `Each small cube is ${y(w.unit === 'cubes' ? '1 cube' : '1 cm³')}. Take each solid apart and count.` : `Each cube is ${y(w.unit === 'cubes' ? '1' : '1 cm³')}.${w.claim ? ` ${w.who} sees ${o(w.claim)}. Some cubes can hide at the back.` : ' Take the solid apart, one cube at a time.'}`, d: { on: 0 } });
      V.forEach((v, i) => { const lst = i === n - 1; let t = `${nn(i)}: count ${o(count(0, v))}. ${lst && n === 1 ? '' : `${nn(i)} is ${o(U(v))}.`}`;
        if (n === 1) t = `Count the cubes: ${o(count(0, v))}.`; st.push({ say: t, d: { on: i + 1 } }); });
      let f; if (A === 'most') { f = `${ands(V.map((v, i) => `${nm[i]} ${a(U(v))}`))}. ${a(nm[mx])} has the ${n > 2 ? 'greatest' : 'greater'} volume.` + end('More cubes means more volume.', `<b>${nm[mx]}</b> has the ${n > 2 ? 'greatest' : 'greater'} volume.`); eq = eqW(n > 2 ? 'Greatest:' : 'Greater:', `${nm[mx]}, ${U(V[mx])}`); ans = nm[mx]; }
      else if (A === 'is') { const H1 = nm.filter((_, i) => V[i] === w.is); f = `${a(ands(H1))} have ${w.is} cubes. ${ands(nm.map((t, i) => V[i] !== w.is ? `${t} has ${V[i]}` : '').filter(Boolean))}.` + end('Look at how many cubes, not at the shape.', `<b>${ands(H1)}</b>: ${U(w.is)}.`); eq = eqW(`${U(w.is)}:`, ands(H1)); ans = H1; }
      else if (A === 'same') { f = `${ands(V.map((v, i) => `${nm[i]} ${a(v)}`))}. The volume is ${a('the same')}.` + end('Same cubes, different shape, same volume.', `All are <b>${V[0]} cubes</b>.`); eq = eqW('Each volume:', V[0] + ' cubes'); ans = V[0]; }
      else if (w.claim) { f = `The volume is ${a(U(V[0]))}, not ${w.claim}. Is ${w.who} right? ${a('No')}.` + end('Count the cubes we cannot see too.', `The volume is <b>${U(V[0])}</b>.`); eq = eqW('Volume:', U(V[0])); ans = 'No'; }
      else { f = n > 1 ? `${ands(V.map((v, i) => `${nm[i]} = ${a(U(v))}`))}. ${nm[mx]} has the greater volume.` + end('Volume is how many cubes fill it.', `<b>${nm[mx]}</b> has the greater volume.`) : `The volume is ${a(U(V[0]))}.` + end('Volume is how many cubes fill it.', `The volume is <b>${U(V[0])}</b>.`); eq = d => V.map((v, i) => `${n > 1 ? W(nm[i] + ' =') : W('Volume:')}${E.a(U(v), d)}`).join(' '); ans = V; }
      st.push({ say: f, d: { on: n, ok: 1 } }); }
    return { ans, eq, steps: st, pic(d, X, H) {
      const out = [], bw = 960 / n, mxv = Math.max(...V), rows = Math.max(...S.map(s => Math.max(...s.flat()) + s.length * .42 + .5)), wd = Math.max(...S.map(s => s[0].length + s.length * .42)), apart = n > 1 || d.on, top = H * .5, q = Math.min(90, (bw - 40) / wd, (top - 50) / rows), full = Math.min(150, 620 / wd, (H - 60) / rows);
      const per = n > 1 ? (n > 3 ? 3 : 4) : Math.min(6, mxv), tq = Math.min(n > 1 ? 84 : 96, (bw - 40) / per, (H - top - 100) / Math.ceil(mxv / per));
      S.forEach((s, i) => { const Q = apart ? q : full, cx = 20 + bw * (i + .5), W0 = s[0].length * Q + s.length * .42 * Q, by = apart ? top - 34 : H / 2 + rows * Q / 2 - 10, x0 = cx - W0 / 2, dn = d.on > i; let bi = 0;
        const lay = C[i].map((c, k) => ({ c, k })), bot = lay.filter(z => z.c[2] === 0), od = w.own ? bot.concat(lay.filter(z => z.c[2] > 0)) : lay, vis = w.own ? new Set(od.slice(0, d.p).map(z => z.k)) : null;
        lay.forEach(({ c: [a1, r, z], k }) => { if (vis && !vis.has(k)) return; if (dn) { const cn = k % per, rw = Math.floor(k / per), m = Math.min(per, V[i]); out.push({ id: `s${i}_${k}`, x: cx + (cn - (m - 1) / 2) * tq, y: top + 44 + rw * tq, k: tq * .96 / 100, g: isoC(100, col[i]).replace(/<path[^>]*>/g, '') + '', in: 'drop' }); } else out.push({ id: `s${i}_${k}`, x: x0 + (a1 + .5) * Q + r * .42 * Q, y: by - (z + .5) * Q - r * .42 * Q, k: Q / 100, g: isoC(100, col[i]), in: 'drop' }); });
        if (dn) { lay.forEach(({ k }) => out.push(T(`n${i}_${k}`, cx + (k % per - (Math.min(per, V[i]) - 1) / 2) * tq, top + 44 + Math.floor(k / per) * tq, String(k + 1), tq * .5, '#fff'))); lay.forEach(({ c: [a1, r, z], k }) => out.push({ id: `g${i}_${k}`, x: x0 + (a1 + .5) * Q + r * .42 * Q, y: by - (z + .5) * Q - r * .42 * Q, k: Q / 100, o: .28, g: isoC(100, col[i]), in: 'fade' })); }
        if (n > 1) out.push(T('l' + i, cx, H - 50, dn ? `${nm[i]}: ${V[i]}` : nm[i], 50, d.ok && (A !== 'most' || i === mx) && (A !== 'is' || V[i] === w.is) ? BLUE : INK, { id: 'l' + i + dn })); else if (d.ok) out.push(T('l', 500, H - 40, U(V[0]), 60, BLUE)); void bi;
        if (d.ok && (A === 'most' && i === mx || A === 'is' && V[i] === w.is)) out.push(ring('r' + i, cx, H / 2, bw - 10, H - 16)); });
      return out; } };
  });

  add('pairs', w => {
    const N = w.nums, n = N.length, cl = w.claim, big = n > 4, ev = N.filter(v => v % 2 === 0), st = []; let eq, ans = null;
    if (cl) { const v = N[0], h = Math.floor(v / 2); st.push({ say: `${w.who} says ${v} is ${y(cl)}. Make ${v} with cubes.`, d: { p: 0 } }, { say: `Put the cubes in pairs. ${o(`${h} pairs`)}.`, d: { p: 1 } }, { say: `${v % 2 ? `${g('1')} is left over. ${v} is ${a('odd')}` : `0 left over. ${v} is ${a('even')}`}. Is ${w.who} right? ${a(v % 2 ? 'No' : 'Yes')}.` + end(v % 2 ? 'Odd means 1 is left over.' : 'Even means every cube has a partner.', `<b>${v}</b> is <b>${v % 2 ? 'odd' : 'even'}</b>.`), d: { p: 1, ok: 1 } }); eq = d => `${E.g(v)}${W('is')}${E.a(v % 2 ? 'odd' : 'even', d)}`; ans = v % 2 ? 'No' : 'Yes'; }
    else { st.push({ say: big ? 'The ones tell us odd or even. A ten is always 5 pairs. Make only the ones of each number.' : `Make each number with cubes: ${ands(N.map(y))}.`, d: { p: 0 } }, { say: 'Put the cubes in pairs. Every cube needs a partner.', d: { p: 1 } }, { say: `1 left over: ${g(ands(N.filter(v => v % 2).map(String)))}. ${N.filter(v => v % 2).length > 1 ? 'They are' : 'It is'} odd.`, d: { p: 1, od: 1 } }, { say: `0 left over: ${a(ands(ev.map(String)))}. ${ev.length > 1 ? 'They are' : 'It is'} even.` + end('Even: every cube has a partner.', `<b>${ands(ev.map(String))}</b> ${ev.length > 1 ? 'are' : 'is'} even.`), d: { p: 1, od: 1, ok: 1 } }); eq = d => big ? `${W('Even:')}${E.a(ev.join(', '), d)}` : N.map(v => `${E.g(v)}${E.a(v % 2 ? 'odd' : 'even', d)}`).join(' '); ans = big ? ev : null; }
    return { ans, eq, steps: st, pic(d, X, H) { const cols = big ? 4 : n, rows = Math.ceil(n / cols), bw = 960 / cols, bh = (H - 20) / rows, out = [], mv = Math.max(...N.map(v => big ? v % 10 : v)), k = Math.ceil(mv / 2), q = Math.min(110, (bw - 30) / Math.max(1, k * 1.12), (bh - 110) / 2.3);
      N.forEach((v, i) => { const m = big ? v % 10 : v, cx = 20 + bw * (i % cols + .5), cy = 10 + bh * Math.floor(i / cols), hf = Math.ceil(m / 2), y0 = cy + 90 + q * .6; range(m, j => { const c = Math.floor(j / 2), r = j % 2, odd = m % 2 && j === m - 1; out.push(cube(`c${i}_${j}`, d.p ? cx + (c - (hf - 1) / 2) * q * 1.12 : cx + (j % hf - (hf - 1) / 2) * q * 1.02, d.p ? y0 + r * q * 1.06 : y0 + Math.floor(j / Math.max(1, hf)) * q * 1.02, q * .94, d.p && odd ? 'y' : 'b')); });
        if (d.p) range(Math.floor(m / 2), c => out.push(box(`b${i}_${c}`, cx + (c - (hf - 1) / 2) * q * 1.12, y0 + q * .53, q * 1.08, q * 2.12, { c: BLUE, w: 4 }))); if (m === 0) out.push(T('z' + i, cx, y0 + q * .5, '0 ones', 40, GREY));
        const w1 = d.ok && v % 2 === 0 || d.od && v % 2; out.push(T('v' + i, cx, cy + 46, `${v}${!big && w1 ? (v % 2 ? ': odd' : ': even') : ''}`, 56, d.ok && v % 2 === 0 ? BLUE : d.od && v % 2 ? GREEN : INK)); if (d.ok && big && v % 2 === 0) out.push(ring('r' + i, cx, cy + 46, 120, 78)); });
      return out; } };
  });

  add('total', w => { const { n, v } = w, big = v * n > 40; return { ans: n * v, eq: d => `${E.g(v)}${E.op('×')}${E.g(n)}${W('=')}${E.a(n * v, d)}`, steps: [{ say: `A mean of ${y(v)} means: share it out level, and each number is ${v}.`, d: { n: 1 } }, { say: `There are ${o(n)} numbers. Make ${n} level towers of ${v}.`, d: { n } }, { say: `Add the towers: ${range(n, i => (i + 1) * v).join(', ')}.`, d: { n, c: 1 } }, { say: `The total is ${v} × ${n} = ${a(n * v)}.` + end('Total = mean × how many numbers.', `<b>${n}</b> numbers of <b>${v}</b> make <b>${n * v}</b>.`), d: { n, c: 1, ok: 1 } }], pic(d, X, H) { const q = Math.min(90, (H - 170) / v), yb = H - 90, gx = Math.min(190, 800 / n), x = i => mid(n, i, gx), out = []; void big; out.push(line('lv', x(0) - gx * .5, yb - v * q - 6, x(n - 1) + gx * .5, yb - v * q - 6, GREY, 5, 1));
    range(d.n, i => { range(v, k => out.push(cube(`c${i}_${k}`, x(i), yb - (k + .5) * q, q * .97, 'brgop'[i % 5]))); out.push(T('h' + i, x(i), yb - v * q - 40, String(v), 46, '#7a5a00')); if (d.c) out.push(T('s' + i, x(i), yb + 44, String((i + 1) * v), 52, i === n - 1 ? BLUE : INK)); }); return out; } }; });

  add('groups', w => {
    const nm = Object.keys(w.sets), S = nm.map(k => w.sets[k]), eqs = S.map(s => s.every(v => v === s[0])), ok = nm.filter((_, i) => eqs[i]), hv = w.ask === 'halves', bad = nm.map((t, i) => eqs[i] ? '' : `${t} has ${ands([...new Set(S[i])].map(String))}`).filter(Boolean);
    return { ans: ok, eq: eqW(hv ? 'Halves:' : 'Equal groups:', ands(ok)), steps: [{ say: `Make each group a tower. ${hv ? 'Halves are 2 equal parts.' : 'Equal groups have the same number.'}`, d: {} }, { say: 'Look across the tops. Are the towers in each picture level?', d: { l: 1 } }, { say: `Not level: ${bad.join('. ')}.`, d: { l: 1, x: 1 } }, { say: `Level: ${a(ands(ok))}. ${ok.length > 1 ? 'They show' : 'It shows'} ${hv ? `halves: ${ands(S[eqs.indexOf(true)].map(String))}` : 'equal groups'}.` + end(hv ? 'Halves: 2 parts, the same number.' : 'Equal: every tower is the same height.', `<b>${ands(ok)}</b> ${ok.length > 1 ? 'have' : 'has'} ${hv ? '2 equal parts' : 'equal groups'}.`), d: { l: 1, x: 1, ok: 1 } }], pic(d, X, H) {
      const out = [], tot = S.reduce((t, s) => t + s.length + .9, 0), mx = Math.max(...S.flat()), u = 960 / tot, q = Math.min(u * .92, (H - 160) / mx, 110), yb = H - 100; let x = 20; S.forEach((s, i) => { const bw = (s.length + .9) * u, x0 = x + bw / 2 - (s.length - 1) * u / 2, h = Math.max(...s); s.forEach((v, j) => { range(v, k => out.push(cube(`c${i}_${j}_${k}`, x0 + j * u, yb - (k + .5) * q, q * .96, 'bog'[i % 3]))); out.push(T(`v${i}_${j}`, x0 + j * u, yb + 26, String(v), Math.min(42, u * .6), GREY)); }); if (d.l) out.push(line('l' + i, x + bw * .1, yb - h * q - 7, x + bw * .9, yb - h * q - 7, d.x && !eqs[i] ? RED : BLUE, 5, 1)); out.push(T('n' + i, x + bw / 2, H - 34, nm[i], 52, d.ok && eqs[i] ? BLUE : INK)); if (d.ok && eqs[i]) out.push(ring('r' + i, x + bw / 2, (yb - mx * q + H) / 2 - 8, bw - 12, mx * q + 128)); if (i) out.push(line('dv' + i, x, 30, x, H - 30, '#cfd8e0', 4, 0, { in: 'fade' })); x += bw; }); return out; } };
  });

  add('gap', w => { const { a: p, b: q, of } = w, d0 = p - q, fr = v => `${v}/${of}`; return { ans: null, eq: d => `${E.g(fr(p))}${E.op('-')}${E.g(fr(q))}${W('=')}${E.a(fr(d0), d)}`, steps: [{ say: `Each cube is 1 ${of === 7 ? 'seventh' : 'part'}. Make ${o(fr(p))}: ${p} cubes. Make ${g(fr(q))}: ${q} cubes.`, d: {} }, { say: `Look where the short one ends. Count the extra cubes: ${count(0, d0)}.`, d: { l: 1 } }, { say: `${p} sevenths − ${q} sevenths = ${d0} sevenths. The difference is ${a(fr(d0))}.` + end('The parts are the same size, so subtract the tops.', `<b>${d0} sevenths</b> is the difference.`), d: { l: 1, ok: 1 } }], pic(d, X, H) { const u = 900 / of, h = Math.min(u, H * .3), ya = H * .3, yb = ya + h * 1.35, out = [], x = i => 50 + (i + .5) * u; range(of, i => { out.push(box('fa' + i, x(i), ya, u * .97, h, { c: '#aab4be', w: 3 }), box('fb' + i, x(i), yb, u * .97, h, { c: '#aab4be', w: 3 })); }); range(p, i => out.push(cube('a' + i, x(i), ya, h * .96, 'o'))); range(q, i => out.push(cube('b' + i, x(i), yb, h * .96, 'g'))); if (d.l) { out.push(line('l', 50 + q * u, ya - h * .7, 50 + q * u, yb + h * .6, BLUE, 6, 1), ring('r', 50 + (q + d0 / 2) * u, ya, d0 * u + 6, h + 20, BLUE)); range(d0, i => out.push(T('n' + i, x(q + i), ya, String(i + 1), h * .5, INK))); } if (d.ok) out.push(T('s', 50 + (q + d0 / 2) * u, yb + h * .5 + 50, `${d0} sevenths`, 60, BLUE)); return out; } }; });

  add('times', w => { const R = Object.keys(w.rows), k = w.k, [A0, B0] = w.names, ok = R.find(r => w.rows[r][1] === k * w.rows[r][0]); return { ans: ok, eq: eqW(`${k} times as many:`, ok), steps: [{ say: `Make each picture with cubes. Girls: ${o(1)}. ${ands(R.map(r => `Boys in ${r}: ${g(w.rows[r][1])}`))}.`, d: {} }, { say: `${cap(A0)}: 1 cube. Slide it along the ${B0}. How many times does it fit?`, d: { c: 1 } }, { say: `${ands(R.map(r => `${r}: ${o(w.rows[r][1])} times`))}. We want ${y(k)} times.`, d: { c: 1, n: 1 } }, { say: `${a(ok)} shows ${k} times as many ${B0} as ${A0}.` + end(`${k} groups of 1 is ${k}.`, `<b>${k} times</b> as many ${B0}.`), d: { c: 1, n: 1, ok: 1 } }], pic(d, X, H) { const out = [], bh = H / R.length, q = Math.min(120, bh / 2.7); R.forEach((r, i) => { const y0 = bh * i + bh * .28, y1 = y0 + q * 1.1; out.push(T('n' + i, 70, (y0 + y1) / 2, r, 70, d.ok && r === ok ? BLUE : INK), { id: 'g' + i, x: 330, y: y0, g: txt(A0, 44, INK, 'end') }, { id: 'b' + i, x: 330, y: y1, g: txt(B0, 44, INK, 'end') }, cube('a' + i, 360 + q / 2, y0, q * .96, 'o')); range(w.rows[r][1], j => { out.push(cube(`c${i}_${j}`, 360 + (j + .5) * q, y1, q * .96, 'g')); if (d.c) out.push(T(`t${i}_${j}`, 360 + (j + .5) * q, y1, String(j + 1), q * .5)); }); if (d.n) out.push(T('m' + i, 360 + (w.rows[r][1] + .3) * q + 80, y1, `${w.rows[r][1]} times`, 46, '#b85a14')); if (d.ok && r === ok) out.push(ring('r', 500, bh * (i + .5) - 2, 960, bh - 24)); }); return out; } }; });

  const WD = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'];
  add('words', w => {
    const N = w.nums, n = N.length, dbl = w.dbl, lab = v => dbl ? `${v} + ${v}` : WD[v], P = w.pile || N.map((_, i) => (i + 1) % n), st = [{ say: dbl ? 'Double means 2 of the same. Make 2 towers for each one.' : 'Make each number with cubes. Then find its word.', d: { n: 0 } }];
    N.forEach((v, i) => st.push({ say: `${dbl ? `Double ${y(v)}: a tower of ${v} and a tower of ${v}.` : v ? `Count: ${o(count(0, v))}.` : `${o(0)}: no cubes at all.`} ${dbl ? `${a(lab(v))}.` : `${v} is ${a(lab(v))}.`}` + (i === n - 1 ? end(dbl ? 'A double adds the same number 2 times.' : 'The word and the number say the same amount.', dbl ? `Double <b>${v}</b> is <b>${lab(v)}</b>.` : `<b>${v}</b> is <b>${lab(v)}</b>.`) : ''), d: { n: i + 1 } }));
    return { ans: dbl ? null : N.map(lab), eq: d => N.map(v => `${E.g(dbl ? 'Double ' + v : v)}${E.a(lab(v), d)}`).join(' '), steps: st, pic(d, X, H) { const out = [], mx = Math.max(...N), q = Math.min(84, (H - 270) / mx), yb = H - 190, gx = 320, card = (t) => `<rect x="-120" y="-38" width="240" height="76" rx="14" fill="#fff8dc" stroke="${INK}" stroke-width="4"/>${txt(t, 50)}`;
      N.forEach((v, i) => { const x = mid(n, i, gx); out.push(line('f' + i, x - 100, yb, x + 100, yb, INK, 6, 0, { in: 'fade' }), T('v' + i, x, yb + 40, dbl ? `Double ${v}` : String(v), dbl ? 50 : 64)); if (i < d.n) (dbl ? [-.56, .56] : [0]).forEach((s, m) => range(v, k => { out.push(cube(`c${i}_${m}_${k}`, x + s * q, yb - (k + .5) * q - 3, q * .96, m ? 'o' : 'b')); if (!dbl && q > 34) out.push(T(`k${i}_${k}`, x + q * .5 + 26, yb - (k + .5) * q - 3, String(k + 1), 34, GREY)); }));
        const on = i < d.n; out.push({ id: 'w' + i, x: on ? x : mid(n, P[i], gx), y: on ? yb + 122 : 48, g: card(lab(v)), in: 'fade' }); }); return out; } };
  });

  add('part', w => { const t = w.whole, P = w.parts, st = []; P.forEach((p, i) => { const r = t - p; st.push({ say: `The whole is ${y(t)}. ${o(p)} is one part.`, d: { i, n: p } }, { say: `Count on from ${p} to ${t}: ${r > 5 ? `${r} more cubes` : count(p, t)}. ${t} = ${p} + ${a(r)}.` + (i === P.length - 1 ? end('The 2 parts make the whole.', `<b>${p}</b> and <b>${r}</b> make <b>${t}</b>.`) : ''), d: { i, n: t } }); }); return { ans: P.map(p => t - p), eq: d => P.map(p => `${E.g(t)}${W('=')}${E.g(p)}${E.op('+')}${E.a(t - p, d)}`).join(' '), steps: st, pic(d, X, H) { const out = [], q = Math.min(920 / (t / 2), H / 6.8), rows = 2, per = Math.ceil(t / rows); P.forEach((p, i) => { if (i > d.i) return; const y0 = H * (i + .5) / P.length - q * .55, n = i < d.i ? t : d.n, x0 = 500 - per * q / 2; range(t, k => { const x = x0 + (k % per + .5) * q, yy = y0 + Math.floor(k / per) * q * 1.04 - 10; out.push(k < n ? cube(`c${i}_${k}`, x, yy, q * .96, k < p ? 'o' : 'b') : box(`e${i}_${k}`, x, yy, q * .92, q * .92, { c: '#aab4be', w: 3, d: 1 })); }); if (n === t) out.push(T('s' + i, 500, y0 + q * 1.7 + 14, `${t} = ${p} + ${t - p}`, 56, BLUE)); }); return out; } }; });

  add('sort', w => { const R = L(w.row), C = [...new Set(R)], st = [{ say: 'Look at the cubes. They are all the same shape: a cube.', d: { n: 0 } }].concat(C.map((c, i) => ({ say: `Put ${i ? g(nmC(c)) : o(nmC(c))} with ${nmC(c)}.`, d: { n: i + 1 } })), [{ say: `Each group has 1 color. The rule is ${a('color')}.` + end('The shape does not change. The color does.', 'I sort by <b>color</b>.'), d: { n: C.length, ok: 1 } }]); return { ans: 'color', eq: eqW('The rule is', 'color'), steps: st, pic(d, X, H) { const q = Math.min(120, H * .17), out = [], cnt = {}; C.forEach((c, i) => { out.push(box('h' + i, mid(C.length, i, 470), H * .68, 440, H * .48, { c: HEX[c], w: 7, rx: 90 })); if (d.ok) out.push(T('t' + i, mid(C.length, i, 470), H * .68 + H * .16, nmC(c), 54, BLUE)); }); R.forEach((c, i) => { const k = C.indexOf(c), m = cnt[c] = (cnt[c] || 0) + 1, tot = R.filter(z => z === c).length; out.push(k < d.n ? cube('c' + i, mid(C.length, k, 470) + (m - 1 - (tot - 1) / 2) * q * 1.08, H * .64, q, c) : cube('c' + i, mid(R.length, i, q * 1.2), H * .2, q, c)); }); return out; } }; });

  add('count', w => { const M = String(w.tower), c = w.c, ix = L(M).map((z, i) => z === c ? i : -1).filter(i => i >= 0), k = ix.length, n = M.length, of = L(M).filter(z => z !== c), tot = w.ask === 'full'; const st = tot ? [{ say: `Make it with cubes: ${ands([...new Set(L(M))].map((z, i) => (i ? g : o)(`${L(M).filter(q => q === z).length} ${nmC(z)}`)))}.`, d: {} }, { say: `Count them all: ${count(0, n)}.`, d: { n } }, { say: `${of.length} and ${k} make ${a(n)}. Does it show 10? ${a('Yes')}.` + end('No spaces are empty: it is full.', `<b>${of.length}</b> and <b>${k}</b> make <b>${n}</b>.`), d: { n, ok: 1 } }] : [{ say: `The tower has 2 parts: ${o(nmC(of[0]))} and ${g(nmC(c))}.`, d: {} }, { say: `Look only at ${g(nmC(c))}. Count: ${count(0, k)}.`, d: { g: 1 } }, { say: `There are ${a(k)} ${nmC(c)} cubes.` + end(`Count only the ${nmC(c)} part.`, `<b>${k}</b> ${nmC(c)} cubes.`), d: { g: 1, ok: 1 } }];
    return { ans: tot ? 'yes' : null, eq: eqW(tot ? 'Does it show 10?' : `${cap(nmC(c))} cubes:`, tot ? 'Yes' : k), steps: st, pic(d, X, H) { const out = [], row = tot; if (row) { const q = Math.min(170, 900 / 5, H * .34); L(M).forEach((z, i) => { const x = mid(5, i % 5, q * 1.05), yy = H * .42 + (i < 5 ? -1 : 1) * q * .53; out.push(cube('c' + i, x, yy, q, z)); if (d.n) out.push(T('n' + i, x, yy, String(i + 1), q * .44)); }); if (d.ok) out.push(T('s', 500, H - 60, '2 + 8 = 10', 66, BLUE)); return out; } const q = Math.min(130, (H - 50) / n), yb = H / 2 + (n - 1) * q * .505; L(M).forEach((z, i) => { out.push(cube('c' + i, 420, yb - i * q * 1.01, q, z, d.g && z !== c ? { o: .3 } : null)); if (d.g && z === c) out.push(T('n' + i, 420 + q * .9, yb - i * q * 1.01, String(ix.indexOf(i) + 1), 60, ix.indexOf(i) === k - 1 && d.ok ? BLUE : INK)); }); if (d.ok) out.push(ring('r', 420, yb - (ix[0] + ix[k - 1]) / 2 * q * 1.01, q * 1.3, k * q * 1.01 + 18)); return out; } }; });

  add('ends', w => { const up = w.up, n = w.n, t = w.obj; return { ans: null, eq: up ? eqW('The top:', 'the highest cube') : eqW(`The ${t} has`, '2 ends'), steps: up ? [{ say: `Build the tower. Start at the ${y('bottom')}.`, d: { n } }, { say: `Move your finger up: ${count(0, n)}.`, d: { n, m: 1 } }, { say: `The highest cube is ${a('the top')}. Circle it.` + end('The bottom is the lowest. The top is the highest.', 'This is <b>the top</b>.'), d: { n, m: 1, ok: 1 } }] : [{ say: `Here is the ${y(t)}. It starts here. This is ${o('one end')}.`, d: { e: 1 } }, { say: `Put cubes under it, from this end. Stop where the ${t} stops.`, d: { e: 1, n } }, { say: `It stops here. This is ${a('the other end')}. Circle ${a('2 ends')}.` + end('Length goes from one end to the other end.', `The ${t} has <b>2 ends</b>.`), d: { e: 2, n, ok: 1 } }], pic(d, X, H) { const out = []; if (up) { const q = Math.min(130, (H - 60) / n), yb = H / 2 + (n - 1) * q * .505, Y = i => yb - i * q * 1.01; range(d.n, i => out.push(cube('c' + i, 420, Y(i), q, 'g'))); out.push(T('b', 420 + q * .8, Y(0), 'bottom', 54, INK, { g: txt('bottom', 54, '#7a5a00', 'start') })); if (d.m) out.push(line('m', 420 - q * .9, Y(0) + q * .3, 420 - q * .9, Y(n - 1), BLUE, 10), { id: 'mh', x: 420 - q * .9, y: Y(n - 1), g: `<path d="M-20 22L0 -6L20 22" fill="none" stroke="${BLUE}" stroke-width="10" stroke-linecap="round"/>`, in: 'fade' }); if (d.ok) out.push(ring('r', 420, Y(n - 1), q * 1.2, q * 1.2), T('t', 420 + q * .8, Y(n - 1), 'top', 60, BLUE, { g: txt('top', 60, BLUE, 'start') })); return out; }
    const q = Math.min(860 / n, H * .3), x0 = 500 - n * q / 2, h = Math.min(130, q * 1.2), y0 = H * .36, y1 = y0 + h * .6 + q * .6 + 10; out.push(obj(t, x0, y0, n * q, h)); if (d.n) range(n, k => out.push(cube('c' + k, x0 + (k + .5) * q, y1, q * .97, 'o'))); out.push(line('a', x0, y0 - h * .8, x0, y1 + q * .7, d.ok ? BLUE : '#b85a14', 7), T('at', Math.max(90, x0 + 10), y1 + q * .7 + 40, 'end', 50, d.ok ? BLUE : '#b85a14')); if (d.e > 1) out.push(line('b', x0 + n * q, y0 - h * .8, x0 + n * q, y1 + q * .7, BLUE, 7), T('bt', Math.min(910, x0 + n * q - 10), y1 + q * .7 + 40, 'end', 50, BLUE)); return out; } }; });

  add('place', w => { const R = L(w.row), n = w.n, O = ['1st', '2nd', '3rd', '4th', '5th'], num = w.claim; return { ans: 'False', eq: eqW(`${O[n - 1]} means`, '1 cube'), steps: [{ say: `Start at the front. ${o(O[0])} is ${nmC(R[0])}.`, d: { n: 1 } }, { say: `Count along: ${range(n, i => (i === n - 1 ? o : x => x)(O[i])).join(', ')}.`, d: { n } }, { say: `${O[n - 1]} is ${a(`the ${nmC(R[n - 1])} cube`)}. It is 1 cube, not ${num}: ${a('False')}.` + end(`${O[n - 1]} is a place in the line. ${num} is how many.`, `<b>${O[n - 1]}</b> is <b>1 cube</b>.`), d: { n, ok: 1 } }], pic(d, X, H) { const q = Math.min(160, H * .36), out = [T('f', 90, H * .42, 'front', 44, GREY)]; R.forEach((c, i) => { const x = 250 + i * q * 1.25; out.push(cube('c' + i, x, H * .42, q, c)); if (i < d.n) out.push(T('o' + i, x, H * .42 + q * .5 + 44, O[i], 54, d.ok && i === n - 1 ? BLUE : INK)); if (d.ok && i === n - 1) out.push(ring('r', x, H * .42, q * 1.2, q * 1.2)); }); return out; } }; });

  add('facts', () => ({ ans: null, eq: d => E.a('True, False, True', d), steps: [{ say: `One cube, 1 cm on each edge. Its volume is 1 cm³: ${a('True')}.`, d: { n: 1 } }, { say: `cm² is for flat space. A solid is filled with cubes, so we use cm³: ${a('False')}.`, d: { n: 2 } }, { say: `Take 6 cubes. Move them into a new shape. Still ${y(6)} cubes: ${a('True')}.` + end('Moving cubes does not change the volume.', '<b>6 cubes</b> is always <b>6 cm³</b>.'), d: { n: 3 } }], pic(d, X, H) { const out = [], bh = H / 3, q = Math.min(100, bh * .52), tf = (i, t) => out.push(T('t' + i, 860, bh * (i + .5), t, 62, BLUE)); out.push({ id: 'a', x: 200, y: bh * .56, k: q / 100, g: isoC(100, 'b'), in: 'drop' }, { id: 'al', x: 330, y: bh * .5, g: txt('1 cm³', 54, INK, 'start'), in: 'pop' }); tf(0, 'True');
    if (d.n > 1) { out.push(box('sq', 200, bh * 1.5, q, q, { f: '#ffd8a8', rx: 0 }), T('sl', 200, bh * 1.5, 'cm²', 40), { id: 'c3', x: 420, y: bh * 1.54, k: q / 100, g: isoC(100, 'o'), in: 'drop' }, T('cl', 420, bh * 1.54, 'cm³', 36)); tf(1, 'False'); } if (d.n > 2) { const r = q * .5; range(6, k => out.push({ id: 'p' + k, x: 130 + (k % 3) * r, y: bh * 2.62 - Math.floor(k / 3) * r, k: r / 100, g: isoC(100, 'g'), in: 'drop' })); range(6, k => out.push({ id: 'q' + k, x: 400 + k * r, y: bh * 2.62, k: r / 100, g: isoC(100, 'g'), in: 'drop' })); tf(2, 'True'); } return out; } }));

  add('whole', w => { const M = L(w.tower), C = [...new Set(M)], n = M.length; return { ans: 'True', eq: d => `${W('The whole is all of it:')}${E.a('True', d)}`, steps: [{ say: `Here is a tower of ${y(n)} cubes. All of it is ${y('the whole')}.`, d: {} }, { say: `Break it: ${ands(C.map((c, i) => (i ? g : o)(`${M.filter(z => z === c).length} ${nmC(c)}`)))}. These are ${o('parts')}. A part is some of it.`, d: { b: 1 } }, { say: `Put the parts back. The whole is ${a('all')} of it: ${a('True')}.` + end('The parts together make the whole.', 'The <b>whole</b> is <b>all of it</b>.'), d: { ok: 1 } }], pic(d, X, H) { const q = Math.min(130, 900 / (n + 1)), s = d.b ? 1.1 : 0, out = []; let k0 = 0; C.forEach((c, i) => { const m = M.filter(z => z === c).length; range(m, k => out.push(cube(`c${k0 + k}`, 500 + (k0 + k - (n - 1) / 2) * q + (i ? s / 2 : -s / 2) * q, H * .45, q * .98, c))); if (d.b) out.push(T('p' + i, 500 + (k0 + (m - 1) / 2 - (n - 1) / 2) * q + (i ? s / 2 : -s / 2) * q, H * .45 + q * .5 + 48, 'part', 54, i ? GREEN : '#b85a14')); k0 += m; }); if (!d.b) out.push(T('w', 500, H * .45 + q * .5 + 56, 'whole', 60, d.ok ? BLUE : '#7a5a00', { id: 'w' + (d.ok || '') })); if (d.ok) out.push(ring('r', 500, H * .45, n * q + 26, q + 26)); return out; } }; });
})();

/* Kit tool: cube (Unit cubes / cube towers) and its preset cubes. Keys and set-up keys as before:
   { k: 'cube', towers: [6, 4] } or { k: 'cube', n | count: 5 } (one tower), { k: 'cubes', towers: [5, 3] }. A tower of 0 keeps its
   place; a tower "?" (with answer) is that many cubes, its count hidden. colors: ['ryry', ...]: each tower's cubes by color, from
   the bottom; work: { do: ... } a problem worked from its own things (AwsajWork, first in this file). With no set-up: one cube. The cubes snap into towers
   on a mat. Each tower starts in its own color and a cube keeps its color when it moves.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a cube = pick it (its tower's − / + and Break here show
   under the picture; tap it again = let go); tap a tower's count = show it or hide it ("?"); tap the dashed place = a new
   tower of 1 cube. Drag a cube (it takes the cubes above it) onto another tower, onto the dashed place (a new tower) or off
   the mat (take away); draw a ring round cubes = join them into 1 tower. Under the picture: the picked tower's cubes − / +
   (one tower: Cubes − / +, always there), Break here (a cube picked). Readings: Difference (2 towers) and Total, "?" until
   tapped. Behind the gear: Towers − / +, Join every tower into 1, Take the empty towers away. Show steps: count each tower, then (2 towers) the difference.
   Rebuild (tools audit 18 Dec, Tim: "Build it as shown", 13-cube-rebuild-before-after.png):
   Show me: def.demo reads the problem (the set-up rarely says the kind) and plays it on its own picture (s.dm): compare (the
   bottoms level, a dashed line across from the top of the short tower, the extra cubes ringed green), 1 more / 1 less (count
   up the tower, a cube drops on top or lifts off), odd or even (the cubes in pairs, 1 left over ringed), add (make a ten,
   count on), take away, count (a tower over 10 stands as a ten and the rest), the answer blue at the end with a Why line and
   a Class echo. Try it: a dashed place over each tower (tap: +1 cube), drag a cube off to take it away, the towers' counts
   "?" until tapped; no Difference / Total readings and no dashed "new" place (it shows only while a cube is dragged there). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, ellipse, HELPBTN, size, esc } = TK.util;
  const Q = 56, GAP = 46, X0 = 16, TOP = 14, LAB = 58, MAXH = 30;
  const TCOL = ['#3b7dd8', '#e5484d', '#2fb36b', '#f5c518', '#f28c28', '#9b59b6', '#ec7fb0', '#9c6b3f'];
  // a narrow side panel in Try it: the frame keeps the switch row from wrapping and gives the equation the whole width, so the
  // Show me | Try it switch went off the right edge; here the equation and the switch share the row (or wrap)
  if (!document.getElementById('tk-css-cube')) {
    const st = document.createElement('style'); st.id = 'tk-css-cube';
    st.textContent = `.wyt .cu-add { fill: transparent; stroke: var(--dm-blue, #1857b8); stroke-width: 3; stroke-dasharray: 9 7; cursor: pointer; }
.wyt .cu-add:hover { fill: var(--dm-blue, #1857b8); fill-opacity: .08; }
.wyt .cu-slot.cu-nw:not(.hi) { stroke: none; }
.wyt .cu-hint { fill: var(--dm-blue, #1857b8); font-weight: 700; pointer-events: none; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="cube"] .wy-mrow { flex-wrap: wrap; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="cube"] .wy-eqn { flex-basis: auto; min-width: 0; }
/* Try it in a thin panel: Back and Check stay on their own row under the number keys (the sorter's css puts them on the keys' row) */
.wyt.narrow.dmstack.wy-thin[data-tool="cube"] .wy-dm:has(.tr-card) .dm-nav { grid-column: 1 / -1; grid-row: 3; justify-self: stretch; }`;
    document.head.appendChild(st);
  }
  const cnt = s => s.tw.reduce((a, t) => a + t.length, 0);
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  /* the mat takes its room's shape (Tim, 4 Dec: the picture fills the tool area): the towers (and the dashed place) spread
     across the room's width, the cubes as tall as the room allows (no empty rows over the tallest tower) */
  function geo(s) {
    const T = s.tw.length, hi = Math.max(3, ...s.tw.map(t => t.length + 1)), H0 = TOP + hi * Q + LAB, F = s._fit || {};
    let W = Math.max(X0 * 2 + (T + 1) * (Q + GAP), 520), H = H0;
    if (F.ra > 0) { W = Math.max(X0 * 2 + (T + 1) * Q + T * 24 + 90, H0 * F.ra); H = Math.max(H0, W / F.ra); }
    // the gap between towers: the spare width, up to 2 cubes wide (then the towers are centered)
    const g = T ? Math.min(Q * 2, (W - X0 * 2 - (T + 1) * Q) / T) : 0, x0 = (W - (T + 1) * Q - T * g) / 2;
    const base = (H - H0) / 2 + TOP + hi * Q, tx = i => x0 + i * (Q + g);
    return { T, W, H, base, g, tx, at: (i, j) => [tx(i), base - (j + 1) * Q] };
  }
  function fitRoom(ctx) {
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
    Object.defineProperty(ctx.s, '_fit', { value: rm.w > 40 && rm.h > 40 ? { ra: rm.w / rm.h } : {}, writable: true, configurable: true, enumerable: false });
  }
  const where = (ctx, p) => { const s = ctx.s, G = geo(s); if (p[0] < 0 || p[1] < 0 || p[0] > G.W || p[1] > G.H) return -2; for (let i = 0; i <= G.T; i++) { const x = G.tx(i); if (p[0] >= x - G.g / 2 - 1 && p[0] < x + Q + G.g / 2 + 1) return i; } return -2; };
  // the key of a tower's count: one tower = the "How many?" (n), else t0, t1 ...
  const tk = (s, i) => s.tw.length === 1 ? 'n' : 't' + i;
  /* ---------------- Show me (tools audit 18 Dec, Tim picked "Build it as shown": 13-cube-rebuild-before-after.png, panels
     A-E of mockups/cube_mock.html). The set-up is only the towers ({ towers } or { n }), so the plan reads the problem:
       cmp     two towers (or a pair of a block diagram's towers): taller / longer / heavier / more / fewer / bigger, how many
               more, the difference, a − b with both towers: the bottoms level, a dashed line across from the top of the
               short tower, the tall tower's extra cubes ringed green ("3 more"); 3 or more towers: the tallest / the most
       shift   "1 more than 6", "1 less than 7", "comes after 3" (1 to 3 more or less): count up the tower (numbers beside
               the cubes), the cube drops on top (or lifts off)
       odd     "Is 17 odd or even?": the cubes in pairs (2 in each column), the one left over ringed
       add     "4 + 3", "10 and 6 make": join the towers (over 10: make a ten first), count on
       take    "7 − 3" (one tower), "Take 2 cubes away": the cubes lift off, count what is left
       count   "Count the cubes", "How many cubes?": count up the tower; over 10 a ten and the rest, count on 11 … 16
     No plan when it would not land on the problem's answer (P.ans), for position, inches / cm, times and sharing problems, or
     when the words fit none of these. Each step's picture glides from the step before (Web Animations; none with reduced
     motion). */
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const DW = 1000, DMG = '#1e8a4c', DMR = '#c0392b', DMB = 'var(--dm-blue, #1857b8)', GREY = '#6B6158', YEL = '#f5c518';
  const CN = ['blue', 'red', 'green', 'yellow', 'orange', 'purple', 'pink', 'brown'];
  const Y = x => `<span class="dm-y">${x}</span>`, A = x => `<span class="dm-a">${x}</span>`, Bb = x => `<b>${x}</b>`;
  const pl = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`, cl = o => JSON.parse(JSON.stringify(o));
  const runOn = (a, b) => b < a ? '' : b - a < 4 ? Array.from({ length: b - a + 1 }, (_, i) => a + i).join(', ') : `${a} … ${b}`;
  // the plan's picture D: towers T [{ cs: [cube], b: base label, t: top label { t, c }, side: 'l' | 'r' (the count labels), dim }]
  // a cube { id, b: colour index, s: '' | new | off (lifted off) | left (odd: no partner), l: label beside it, lc: 'b' (blue) };
  // pairs: the cubes in columns of 2; line { j, i0, i1 }: a dashed line across at the top of j cubes; ring { ids, c, dash };
  // more { t, c }: words beside the ring; plus { id, t, c }: "+1" over a cube; note { t, c }: words under the picture
  function bag() { let n = 0; return { C: (k, b, s) => Array.from({ length: Math.max(0, k) }, () => ({ id: 'c' + (n++), b: b || 0, s: s || '' })) }; }
  const tower = (cs, o) => Object.assign({ cs, b: null, t: null, side: 'r', dim: false }, o || {});
  // a number as towers of ten (16: a ten and 6), the cubes stay big: the tens red, the rest in colour b0
  function tensOf(K, N, b0) {
    const T = []; for (let i = 0; i < N; i += 10) { const k = Math.min(10, N - i), ten = N >= 10 && k === 10; T.push(tower(K.C(k, ten ? 1 : b0), { b: String(k), t: ten ? { t: '1 ten', c: 'r' } : null })); }
    return T;
  }
  const colr = c => c === 'g' ? DMG : c === 'r' ? DMR : c === 'b' ? DMB : c === 'k' ? 'var(--ink, #1A1614)' : c;
  // where everything goes in a picture DW wide and H high
  function lay(D, H) {
    const W = DW, pos = {}, top = D.big && !D.T.some(t => t.t) ? 26 : 84, bot = 74 + (D.note ? 66 : 0) - (D.big && !D.T.some(t => t.b) ? 34 : 0), G = { pos, W, H };
    if (D.pairs) {
      const all = D.T.flatMap(t => t.cs), cols = Math.ceil(all.length / 2);
      const q = Math.min(74, (W - 140) / (cols * 1.14), (H - top - bot) / 2.4), gx = q * 1.14, gy = q * 1.1;
      const x0 = (W - cols * gx) / 2 + (gx - q) / 2, y0 = top + (H - top - bot - gy - q) / 2;
      all.forEach((c, k) => { pos[c.id] = [x0 + Math.floor(k / 2) * gx, y0 + (k % 2) * gy, q]; });
      Object.assign(G, { q, full: Math.floor(all.length / 2), pb: k => [x0 + k * gx - q * 0.07, y0 - q * 0.07, q * 1.14, gy + q * 1.14] });
      return G;
    }
    const n = D.T.length, lab = D.T.some(t => t.cs.some(c => c.l)) ? 1 : 0;
    const hm = Math.max(3, D.hm || 0, ...D.T.map(t => t.cs.length + (t.cs.some(c => c.s === 'off') ? 0.9 : 0)));
    const q = Math.min(100, (H - top - bot) / (hm * 1.06), W / (n * (2.3 + lab) + 0.8)), gap = q * 0.06;
    const pc = n > 1 ? Math.min((W - 3.2 * q) / (n - 1), Math.max(116, q * (n > 2 ? 3.1 : 4.4))) : 0, base = H - bot;
    const cx = i => W / 2 + (i - (n - 1) / 2) * pc;
    D.T.forEach((t, i) => t.cs.forEach((c, j) => {
      const x = cx(i) - q / 2, y = base - 4 - (j + 1) * q - j * gap;
      pos[c.id] = c.s === 'off' ? [x + q * 1.3, y - q * 0.45, q] : [x, y, q];
      if (c.s === 'off') pos[c.id + 'h'] = [x, y, q];
    }));
    Object.assign(G, { q, gap, base, cx, lvl: j => base - 4 - j * q - (j - 0.5) * gap });
    return G;
  }
  const bbox = (G, ids) => {
    const P = ids.map(id => G.pos[id]).filter(Boolean); if (!P.length) return null;
    const x0 = Math.min(...P.map(p => p[0])), y0 = Math.min(...P.map(p => p[1])), x1 = Math.max(...P.map(p => p[0] + p[2])), y1 = Math.max(...P.map(p => p[1] + p[2]));
    return [x0, y0, x1 - x0, y1 - y0];
  };
  const cubeG = (x, y, q, col) => `<rect class="cu-c" x="${x}" y="${y}" width="${q}" height="${q}" rx="${q * 0.12}" style="fill:${col};cursor:default"/>` +
    `<rect class="cu-top" x="${x + q * 0.1}" y="${y + q * 0.09}" width="${q * 0.8}" height="${q * 0.15}" rx="${q * 0.06}"/><rect class="cu-side" x="${x + q * 0.8}" y="${y + q * 0.09}" width="${q * 0.1}" height="${q * 0.8}" rx="${q * 0.05}"/>`;
  const txt = (id, x, y, t, fs, fill, o = {}) => `<text data-id="${id}" x="${x}" y="${y}" text-anchor="${o.a || 'middle'}" dominant-baseline="middle" font-size="${fs}" font-weight="${o.w || 700}" fill="${fill}" pointer-events="none">${esc(t)}</text>`;
  function renderDemo(D, H) {
    const G = lay(D, H), W = DW, q = G.q; let g = `<rect class="w2-mat" x="4" y="4" width="${W - 8}" height="${H - 8}" rx="18"/>`;
    if (D.pairs) {
      if (D.pairs.boxes) for (let k = 0; k < G.full; k++) { if (D.pk && !D.pk.includes(k)) continue; const [x, y, w, h] = G.pb(k); g += `<rect data-id="pb${k}" x="${x}" y="${y}" width="${w}" height="${h}" rx="${q * 0.2}" fill="none" stroke="${DMB}" stroke-width="3" stroke-opacity=".45" pointer-events="none"/>`; }
    } else if (D.line) {
      const y = G.lvl(D.line.j), i0 = Math.min(D.line.i0, D.line.i1), i1 = Math.max(D.line.i0, D.line.i1);
      g += `<path data-id="line" d="M${G.cx(i0) - q * 1.1} ${y}H${G.cx(i1) + q * 1.25}" stroke="${GREY}" stroke-width="4" stroke-dasharray="12 9" pointer-events="none"/>`;
    }
    D.T.forEach((t, i) => {
      if (!D.pairs) {
        const x = G.cx(i);
        g += `<rect x="${x - q / 2 - 10}" y="${G.base}" width="${q + 20}" height="7" rx="3" fill="var(--ink, #1A1614)" opacity="${t.dim ? 0.3 : 1}" pointer-events="none"/>`;
        if (t.b != null) g += txt("b" + i + "_" + t.b, x, G.base + 38, t.b, Math.max(46, q * 0.55), 'var(--ink, #1A1614)', { o: t.dim });
        if (t.t && t.cs.length) { const top = G.pos[t.cs[t.cs.length - 1].id]; g += txt('t' + i + '_' + t.t.t, x, Math.min(top[1], G.lvl(t.cs.length)) - 34, t.t.t, 42, colr(t.t.c)); }
      }
      t.cs.forEach(c => {
        const p = G.pos[c.id]; if (!p) return; const [x, y, qq] = p, col = c.s === 'left' ? YEL : TCOL[c.b % TCOL.length];
        if (c.s === 'off') { const h = G.pos[c.id + 'h']; g += `<rect data-id="${c.id}h" x="${h[0]}" y="${h[1]}" width="${q}" height="${q}" rx="${q * 0.12}" fill="none" stroke="${DMR}" stroke-width="4" stroke-dasharray="9 7" pointer-events="none"/>`; }
        g += `<g class="dm-it" data-id="${c.id}" opacity="${t.dim && !D.pairs ? 0.3 : c.s === 'off' ? 0.55 : 1}" pointer-events="none">${cubeG(x, y, qq, col)}</g>`;
        if (c.l && !D.pairs) { const lx = t.side === 'l' ? x - qq * 0.5 - 8 : x + qq * 1.5 + 8, fs = Math.max(30, Math.min(44, qq * 0.62)); g += txt('L' + c.id + '_' + c.l, lx, y + qq / 2, c.l, fs, c.lc === 'b' ? DMB : GREY, { w: c.lc ? 700 : 500 }); }
      });
    });
    if (D.ring) {
      const b = bbox(G, D.ring.ids);
      if (b) {
        const pd = q * 0.12; g += `<rect data-id="ring" x="${b[0] - pd}" y="${b[1] - pd}" width="${b[2] + 2 * pd}" height="${b[3] + 2 * pd}" rx="${q * 0.22}" fill="none" stroke="${colr(D.ring.c)}" stroke-width="5"${D.ring.dash ? ' stroke-dasharray="11 8"' : ''} pointer-events="none"/>`;
        if (D.more) g += D.more.up ? txt('more', b[0] + b[2] / 2, b[1] - pd - 30, D.more.t, 42, colr(D.more.c)) : txt('more', b[0] + b[2] + pd + 18, b[1] + b[3] / 2, D.more.t, 44, colr(D.more.c), { a: 'start' });
      }
    }
    if (D.plus) {
      const p = G.pos[D.plus.id];
      if (p) { const far = D.plus.far, [x, y, qq] = p, lx = x + qq * 2.1, ly = y - qq * (far ? 0.9 : 0.25), c = colr(D.plus.c);
        g += `<g data-id="plus" pointer-events="none"><path d="M${lx - qq * 0.35} ${ly + 6} Q ${x + qq * 1.3} ${ly + 4} ${x + qq + 8} ${y + qq * 0.3}" stroke="${c}" stroke-width="5" fill="none" stroke-linecap="round"/>${txt('pt', lx + 14, ly - 6, D.plus.t, 50, c)}</g>`; }
    }
    if (D.note) g += txt('note', W / 2, H - 38, D.note.t, 42, colr(D.note.c || 'k'));
    return { svg: `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Cube towers">${g}</svg>`, W, H };
  }
  // one move of the Show me, on the shared motion kit (tk/motion.js): it waits `delay`, then plays
  const mover = (q, base) => (el, kf, o) => { o = Object.assign({ delay: 0 }, base, o); const T = o.delay + o.duration, n = kf.length - 1;
    q.to(el, [Object.assign({}, kf[0], { offset: 0 })].concat(kf.map((k, i) => Object.assign({ easing: o.easing }, k, { offset: (o.delay + o.duration * (k.offset != null ? k.offset : i / n)) / T }))), { ms: T, with: true }); };
  // one step to the next: a cube that moved glides from where it was (joined onto a tower, into pairs, lifted off), a new
  // cube drops in from above, the count labels come one after another, a ring and its words fade in last
  function morph(ctx, D0, D1) {
    const svg = ctx.svg(), H = ctx._dmH; if (!svg || !H || !Element.prototype.animate) return null;
    const G0 = lay(D0, H), G1 = lay(D1, H);
    const had = new Set((renderDemo(D0, H).svg.match(/data-id="[^"]+"/g) || []).map(x => x.slice(9, -1)));
    const mq = window.AwsajMotion.seq(svg), go0 = mover(mq, { duration: 600, easing: 'cubic-bezier(.3,.7,.25,1)' });
    let k = 0, kd = 0, kl = 0, moved = false, moves = 0; const go = (...x) => { moves++; go0(...x); };
    svg.querySelectorAll('.dm-it[data-id]').forEach(el => {
      const id = el.dataset.id, b = G1.pos[id], op = +(el.getAttribute('opacity') || 1); if (!b) return;
      const f = D1.from && D1.from[id];
      if (f === '@above') { go(el, [{ transform: `translate(0px,${-b[2] * 2.4}px)`, opacity: 0 }, { transform: 'translate(0px,0px)', opacity: op }], { delay: 250 + (kd++) * 160, duration: 650, easing: 'cubic-bezier(.5,0,.6,1.35)' }); moved = true; return; }
      const a = G0.pos[id]; if (!a) { go(el, [{ opacity: 0 }, { opacity: op }], { delay: 200, duration: 400 }); return; }
      if (Math.abs(a[0] - b[0]) < 0.5 && Math.abs(a[1] - b[1]) < 0.5 && Math.abs(a[2] - b[2]) < 0.5) return;
      const sc = a[2] / b[2];
      go(el, [{ transform: `translate(${a[0]}px,${a[1]}px) scale(${sc}) translate(${-b[0]}px,${-b[1]}px)` }, { transform: `translate(${b[0]}px,${b[1]}px) scale(1) translate(${-b[0]}px,${-b[1]}px)` }], { delay: (k++) * 28, duration: 800 });
      moved = true;
    });
    const after = moved ? 650 + Math.min(k, 12) * 28 + kd * 160 : 0;
    svg.querySelectorAll('[data-id]:not(.dm-it)').forEach(el => {
      const id = el.dataset.id; if (had.has(id)) return;
      if (id[0] === 'L') go(el, [{ opacity: 0, transform: 'translate(0px,10px)' }, { opacity: 1, transform: 'translate(0px,0px)' }], { delay: after * 0.6 + (kl++) * 150, duration: 300 });
      else go(el, [{ opacity: 0 }, { opacity: 1 }], { delay: after + (/^(more|note|plus|lt)/.test(id) ? 250 : 0), duration: 420 });
    });
    // nothing new in the picture (the answer step): the cubes light up one after another
    if (!moves) svg.querySelectorAll('.dm-it').forEach((el, i) => { const op = +(el.getAttribute('opacity') || 1); go(el, [{ opacity: op }, { opacity: op * 0.25, offset: 0.4 }, { opacity: op }], { delay: Math.min(i, 24) * 60, duration: 420 }); });
    return mq.play();
  }
  const frameSteps = list => { const T = tries(list), Y = window.AwsajTry; if (Y && Y.words) { const q = { steps: list }, V = Y.ptx().toLowerCase().match(/strawberry|mint|lemon|vanilla|chocolate|cat|dog|fish|bird/g), names = V ? [...new Set(V)] : null; list.forEach((x, i) => { if (T[i] || !/dm-a">[A-Za-z]/.test(x.say)) return; try { const w = Y.words(q, i, { names }); if (w && !/<span class="dm-a">/.test(w.ask)) T[i] = w; } catch (e) { /* the automatic boxes */ } }); } return list.map((x, i) => {
    const j = JSON.stringify(x.D), prev = i ? list[i - 1].D : null, t = T[i];
    return { say: x.say, run: S => { S.dm = JSON.parse(j); delete S.cm; }, anim: prev ? ctx => t && t.hand && ctx.tr && ctx.tr.done ? null : morph(ctx, prev, x.D) : null, try: t };
  }); };
  /* ---------------- Try it: the student builds the towers, puts one on top of the other, takes cubes off, makes pairs or
     touches each cube to count it. The move is read from the step before (A) and this step (B); at most 2 a problem. The
     student's picture is s.dm too, s.cm says which move it is; the place to touch has the blue dashed line */
  const LISTC = /:\s*<b>\d+(?:(?:, | … )\d+)*<\/b>/g, onT = D => { const m = {}; D.T.forEach((t, i) => t.cs.forEach((c, j) => { m[c.id] = { i, j, c }; })); return m; };
  function tries(list) {
    const C = window.AwsajCount; if (!C) return [];
    const M = list.map((x, i) => { try { return x.D && x.D.T ? moveOf(i ? list[i - 1].D : null, x.D, C.ends(x.say).replace(/<[^>]+>/g, ''), i === list.length - 1, x.say, C) : null; } catch (e) { return null; } }), K = C.best2(M.map(m => m ? m.w : 0));
    return list.map((x, i) => { if (K.includes(i)) return Object.assign({ hand: 1 }, M[i]); const h = C.ends(x.say); const one = h.match(/^(.*<span class="dm-a">(\d+)<\/span>\.) (?:Circle <span class="dm-a">\2<\/span>|\2 is the next number)\.\s*$/) || h.match(/^(.*<span class="dm-a">(\d+)<\/span>\.) <span class="dm-a">\2<\/span> is the next number\.\s*$/); if (one) return { ask: C.slotsOf(one[1]) }; const wd = i === list.length - 1 && (h.match(/^.*So <span class="dm-a">\d+<\/span>(?=, the <span class="dm-a">[^<]*<\/span>, (is [a-z ]+)\.)/)); if (wd) return { ask: `${C.slotsOf(wd[0])} ${wd[1]}.` }; if (/: <span class="dm-a">a double<\/span>\.\s*$/.test(h)) return { ask: h.replace(/: <span class="dm-a">a double<\/span>\.\s*$/, '. Is it a double? [[Yes|No:Yes]]') }; const LT = x.D && x.D.T ? x.D.T.map(t => t.t && String(t.t.t)).filter(t => /^[A-F]$/.test(t || '')).sort() : []; if (LT.length > 1 && /<span class="dm-a">[A-F]<\/span>/.test(h)) return { ask: C.slotsOf(h.replace(/<span class="dm-a">([A-F])<\/span>/g, (m, v) => `[[${LT.join('|')}:${v}]]`)) }; if (!LISTC.test(h)) return undefined; LISTC.lastIndex = 0; const t = h.replace(LISTC, '').trim(); return i === list.length - 1 && /dm-a/.test(t) ? { ask: C.slotsOf(t) } : undefined; });
  }
  function moveOf(A, B, say, last, raw, C) {
    const b = onT(B), nB = Object.keys(b).length, tn = (D, i) => D.T.length > 1 ? `${cap(CN[(D.T[i].cs[0] || {}).b % 8] || 'This')} tower: ` : '';
    if (!A) {      // build the towers
      if (!/^(?:make|get)\b/i.test(say) || B.pairs || nB > 14 || nB < 1 || B.T.some(t => t.cs.length > 10 || !t.cs.length) || B.T.length > 4) return null; const need = B.T.map(t => t.cs.length);
      return { w: 2, move: true, ask: `${C.doSay(raw).replace(/ Line up the bottoms\./, '').replace(/\.$/, need.length > 1 && !need.every(v => new RegExp(`\\b${v}\\b`).test(say)) ? `: ${need.slice(0, -1).join(', ')} and ${need[need.length - 1]}.` : '.')} Tap +.`, start: S => { const D = cl(B); D.T.forEach(t => { t.cs = []; t.b = t.t && String(t.t.t).length === 1 ? t.t.t : null; t.t = null; }); D.hm = Math.max(...need) + 1; D.line = D.ring = D.more = null; S.dm = D; S.cm = { t: 'build', need, src: cl(B.T.map(t => t.cs)) }; },
        check: S => { const k = need.findIndex((v, i) => S.dm.T[i].cs.length !== v); return k < 0 || (S.dm.T.every(t => !t.cs.length) ? 'Tap + to put 1 cube.' : `${tn(B, k)}you have ${S.dm.T[k].cs.length}.`.replace(/^y/, 'Y')); } };
    }
    const a = onT(A), ids = Object.keys(b), nw = ids.filter(k => !a[k]), off = ids.filter(k => b[k].c.s === 'off' && a[k] && a[k].c.s !== 'off'), base = f => S => { S.dm = cl(A); S.dm.ring = S.dm.more = S.dm.plus = S.dm.note = null; S.dm.hm = Math.max(...B.T.map(t => t.cs.length), ...A.T.map(t => t.cs.length)); f(S); };
    if (off.length && off.length <= 10) { const n = off.length, R = nB - n, t = last ? C.slotsOf(C.ends(raw).replace(/ \d+ comes just before \d+\./, '')) : C.doSay(raw);
      return { w: 4, move: true, ask: t + ' Tap a cube to take it off.', start: base(S => { S.dm.T.forEach(z => { z.b = z.t = null; z.cs.forEach(c => { delete c.l; }); }); S.cm = { t: 'off' }; }), check: S => { const k = S.dm.T.flatMap(z => z.cs).filter(c => c.s === 'off').length; return k === n || (k ? `You took off ${k}.` : 'Tap the top cube.'); }, R }; }
    if (last) return null;
    if (nw.length && nw.length <= 10 && !B.pairs && B.T.length === A.T.length && /\b(?:put|count on|make)\b/i.test(say)) { const i = b[nw[0]].i; if (nw.some(k => b[k].i !== i)) return null; const n = nw.length;
      return { w: 4, move: true, ask: `${C.ends(raw).replace(LISTC, '').replace(/ \d+ is .*$/, '')} Tap +.`, start: base(S => { S.dm.T.forEach(t => { t.b = t.t = null; }); S.dm.hm = Math.max(...B.T.map(t => t.cs.length)) + 1; S.cm = { t: 'add', i, k0: A.T[i].cs.length, src: cl(nw.map(k => b[k].c)) }; }), check: S => { const k = S.dm.T[i].cs.length - S.cm.k0; return k === n || (!k ? 'Tap + to put 1 cube.' : /count on to/i.test(say) ? `Now there are ${S.dm.T.reduce((x, t) => x + t.cs.length, 0)}.` : `You put ${k} more.`); } }; }
    const mv = ids.filter(k => a[k] && a[k].i !== b[k].i);
    if (B.pairs && B.pairs.boxes && !(A.pairs && A.pairs.boxes) && nB <= 20 && nB > 1) return { w: 5, move: true, ask: 'Make pairs. Tap 2 cubes at a time.', start: S => { S.dm = cl(B); S.dm.pk = []; S.cm = { t: 'pair' }; }, check: S => S.dm.pk.length === Math.floor(nB / 2) || 'Some have no partner yet.' };
    if (mv.length && mv.length <= 10 && !nw.length && !B.pairs && nB === Object.keys(a).length && new Set(mv.map(k => a[k].i)).size === 1 && new Set(mv.map(k => b[k].i)).size === 1) { const from = a[mv[0]].i, to = b[mv[0]].i, end = B.T[to].cs.length, k0 = A.T[to].cs.length; if (end !== k0 + mv.length) return null;
      return { w: 5, move: true, ask: `${C.doSay(raw).replace(/: move .*$/, '.').replace(/ 10 and \d+\./, '')} Tap a cube to move it.`, start: base(S => { S.dm.T.forEach(t => { t.t = null; t.b = null; t.cs.forEach(c => { delete c.l; }); }); S.dm.hm = Math.max(S.dm.hm, end); S.cm = { t: 'join', from, to, k0 }; }), check: S => { const k = S.dm.T[to].cs.length; return k === end || (k === k0 ? 'Tap a cube to move it.' : S.dm.T[from].cs.length && end !== 10 ? 'Some cubes are not on top yet.' : `That tower has ${k}.`); } }; }
    const lb = ids.filter(k => b[k].c.l && !(a[k] && a[k].c.l && nB > 1 && a[k].c.l !== '1')); 
    if (!nw.length && !mv.length && lb.length > 1 && lb.length <= 10 && !B.pairs) { const L = lb.map(k => +b[k].c.l).sort((x, y) => x - y); if (L.some((v, j) => !v || j && v !== L[j - 1] + 1)) return null;
      return { w: 3, move: true, ask: L[0] > 1 ? `Start at ${L[0] - 1}. Touch each cube. Count on.` : 'Touch each cube. Count.', start: base(S => { S.dm.T.forEach((t, i) => { t.b = null; t.side = B.T[i].side; t.cs.forEach(c => { if (lb.includes(c.id)) delete c.l; }); }); S.cm = { t: 'num', ids: lb, L }; }), check: S => S.dm.T.every(t => t.cs.every(c => !lb.includes(c.id) || c.l)) || 'Touch the cubes with no number.' }; }
    return null;
  }
  // the places to touch, on the student's picture
  function tryHits(ctx, H, C) {
    const D = ctx.s.dm, m = ctx.s.cm, G = lay(D, H), q = G.q, T = D.T; let g = ''; const cell = (i, j) => [G.cx(i) - q / 2, G.base - 4 - (j + 1) * q - j * G.gap], wide = Math.min(q * 0.35, 30);
    // a big touch place: the whole column of a tower, at least 56 px wide, over the cube's own dashed line
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, px = rm.w > 40 && rm.h > 40 ? Math.min(rm.w / DW, rm.h / H) : ctx.v.box.clientWidth / DW || 1, mw = Math.max(q, 80 / px), many = m.t === 'build' || m.t === 'join' || m.t === 'num' && T.filter(t => t.cs.some(c => m.ids.includes(c.id))).length > 1, pcx = T.length > 1 && many ? Math.abs(G.cx(1) - G.cx(0)) - 4 : 999, cw = Math.max(q, Math.min(Math.max(mw, q + 2 * wide), pcx));
    const col = (a, i, j0, j1, o) => { const [, y1] = cell(i, j0), y0 = j1 == null ? 6 : Math.max(6, Math.min(cell(i, j1)[1], j1 === j0 && o.one ? 1e4 : y1 + q - 56 / px)); return C.hit(a, G.cx(i) - cw / 2, y0, cw, Math.max(y1 + q - y0, j1 == null ? 56 / px : 0), Object.assign({ bare: 1 }, o)); };
    const halo = (i, j, t) => { const [x, y] = cell(i, j); return `<g pointer-events="none"><rect x="${x}" y="${y}" width="${q}" height="${q}" rx="${q * 0.12}" ${C.HALO.replace('stroke-width="5" stroke-dasharray="13 9"', `stroke-width="${Math.min(5, q * 0.09)}" stroke-dasharray="${q * 0.2} ${q * 0.13}"`)}/>${t ? `<text x="${x + q / 2}" y="${y + q / 2 + 2}" text-anchor="middle" dominant-baseline="central" font-size="${q * 0.8}" font-weight="800" fill="${DMB}">+</text>` : ''}</g>`; };
    const plus = (i, j) => { const w = Math.max(q, Math.min(52 / px, pcx)), h = Math.max(q, Math.min(44 / px, w)), y1 = cell(i, j)[1] + q, f = Math.min(w, h); return `<g pointer-events="none"><rect x="${G.cx(i) - w / 2}" y="${y1 - h}" width="${w}" height="${h}" rx="${f * 0.16}" ${C.HALO}/><text x="${G.cx(i)}" y="${y1 - h / 2 + 2}" text-anchor="middle" dominant-baseline="central" font-size="${f * 0.85}" font-weight="800" fill="${DMB}">+</text></g>`; };
    if (m.t === 'build' || m.t === 'add') T.forEach((t, i) => { if (m.t === 'add' && i !== m.i) return; const n = t.cs.length, lo = m.t === 'add' ? m.k0 : 0; if (n > lo) g += col('-' + i, i, lo, n - 1, { back: 1, l: 'Take 1 cube back' }); if (n < (D.hm || 11)) g += plus(i, n) + col('+' + i, i, n, null, { l: 'Put 1 cube' }); });
    if (m.t === 'off') { let i = T.length - 1; const on = t => t.cs.filter(c => c.s !== 'off').length; while (i > 0 && !on(T[i])) i--; T.forEach((t, k) => t.cs.forEach(c => { if (c.s === 'off') { const [x, y, z] = G.pos[c.id]; g += C.hit('b' + c.id, x, y, Math.max(z, cw), z, { back: 1, bare: 1, l: 'Put this cube back' }); } })); const n = on(T[i]); if (n) g += halo(i, n - 1) + col('o' + i, i, 0, n - 1, { l: 'Take 1 cube off' }); }
    if (m.t === 'join') { const f = T[m.from].cs.length, n = T[m.to].cs.length; for (let j = 0; j < f; j++) g += halo(m.from, j); if (f) g += col('m', m.from, 0, f - 1, { l: 'Move 1 cube' }); if (n > m.k0) g += col('u', m.to, 0, n - 1, { back: 1, l: 'Move 1 cube back' }); }
    if (m.t === 'pair') for (let k = 0; k < G.full; k++) if (!D.pk.includes(k)) { const [x, y, w, h] = G.pb(k); g += C.hit('p' + k, x, y, w, h, { r: q * 0.2, l: 'Make a pair' }); }
    if (m.t === 'num') T.forEach((t, i) => { const L = t.cs.filter(c => m.ids.includes(c.id) && !c.l), sm = q * px < 56; t.cs.forEach((c, j) => { if (L.includes(c)) g += halo(i, j) + (sm ? '' : col('n' + c.id, i, j, j, { one: 1, l: 'Count this cube' })); }); if (sm && L.length) g += col('n' + L[0].id, i, 0, t.cs.length - 1, { l: 'Count the next cube' }); });
    C.taps(ctx, a => {
      const k = a.slice(1), i = +k;
      if (a[0] === '+') { const t = T[i], j = t.cs.length - (m.t === 'add' ? m.k0 : 0), S = m.t === 'add' ? m.src : m.src[i]; t.cs.push(S[j] ? Object.assign(cl(S[j]), { l: undefined }) : { id: `x${i}_${t.cs.length}`, b: S[0].b, s: '' }); return; }
      if (a[0] === '-') { T[i].cs.pop(); return; }
      if (a[0] === 'o') { const L = T[i].cs.filter(c => c.s !== 'off'); L[L.length - 1].s = 'off'; return; }
      if (a[0] === 'b') { const L = T.flatMap(t => t.cs), z = L.find(c => c.s === 'off'); z.s = ''; return; }
      if (a === 'm') { T[m.to].cs.push(T[m.from].cs.shift()); return; } if (a === 'u') { T[m.from].cs.unshift(T[m.to].cs.pop()); return; }
      if (a[0] === 'p') { D.pk.push(i); return; }
      if (a[0] === 'n') { const L = T.flatMap(t => t.cs), z = L.find(c => c.id === k); z.l = String(m.L[L.filter(c => m.ids.includes(c.id) && c.l).length]); }
    });
    return g;
  }
  const cap = w => w[0].toUpperCase() + w.slice(1);
  // the words a compare uses (the problem's own): the bigger and the smaller side, and why
  const FAM = {
    mass: { big: 'heavier', small: 'lighter', most: 'heaviest', least: 'lightest', why: 'The heavier thing needs more cubes to balance it.' },
    height: { big: 'taller', small: 'shorter', most: 'tallest', least: 'shortest', why: 'Bottoms level: the tower that goes higher is taller.' },
    length: { big: 'longer', small: 'shorter', most: 'longest', least: 'shortest', why: 'Ends level: the one that goes further is longer.' },
    count: { big: 'more', small: 'fewer', most: 'most', least: 'fewest', why: 'Line them up: the extra cubes show who has more.' },
    number: { big: 'bigger', small: 'smaller', most: 'biggest', least: 'smallest', why: 'More cubes make a bigger number.' },
    greater: { big: 'greater', small: 'smaller', most: 'greatest', least: 'smallest', why: 'More cubes make a greater number.' },
    capacity: { big: 'greater', small: 'smaller', most: 'greatest', least: 'smallest', why: 'The one that holds more cubes has the greater capacity.' },
    than: { big: 'greater', small: 'less', most: 'greatest', least: 'least', why: 'More cubes make a greater number.' },
  };
  // compare towers: the bottoms level, a dashed line across from the top of the short tower, the extra cubes ringed
  function cmpPlan(h, Q) {
    const K = bag(), st = [], n = h.length, F = FAM[Q.fam || 'count'];
    const D = { T: h.map((v, i) => tower(K.C(v, i % TCOL.length), { b: String(v) })) };
    if (Q.kind === 'most') {
      const a = Q.a, w = Q.big ? F.most : F.least;
      st.push({ say: `Make the towers: ${h.map(v => Y(v)).join(', ')}. Line up the bottoms.`, D });
      const D1 = cl(D); D1.line = { j: h[a], i0: 0, i1: n - 1 };
      st.push({ say: `Look across from the top of the ${CN[a % 8]} tower: ${Q.big ? 'every other tower is lower' : 'every other tower goes higher'}.`, D: D1 });
      const D2 = cl(D1); D2.ring = { ids: D2.T[a].cs.map(c => c.id), c: 'b' }; D2.more = { t: w, c: 'b', up: true };
      st.push({ say: `The ${CN[a % 8]} tower ${Q.fam === 'count' ? 'has' : 'is'} the ${Bb(w)}: ${A(h[a])} cubes.` + TK.EQ.end(F.why, `${Bb(h[a])} is the ${w}.`), D: D2 });
      return st;
    }
    const [b, s] = Q.pair, d = h[b] - h[s];
    if (Q.dim) D.T.forEach((t, i) => { if (i !== b && i !== s) t.dim = true; });
    st.push({ say: n === 2 ? `Make ${Y(h[0])} and ${Y(h[1])}. Line up the bottoms.` : `Look at ${Y(h[b])} and ${Y(h[s])}. Line up the bottoms.`, D });
    const D1 = cl(D); D1.line = { j: h[s], i0: s, i1: b };
    st.push({ say: d ? 'Look across from the top of the short tower.' : 'Look across the tops.', D: D1 });
    const D2 = cl(D1);
    if (d) { D2.ring = { ids: D2.T[b].cs.slice(h[s]).map(c => c.id), c: 'g' }; D2.more = { t: `${d} more`, c: 'g', up: n > 2 && b < n - 1 }; }      // a tower on the right: the words go over the ring
    const tall = `The ${CN[b % 8]} tower has ${d === 1 ? '1 more cube' : `${d} more cubes`}.`;
    let say;
    if (Q.kind === 'diff') say = (Q.away ? `${h[b]} − ${h[s]} = ${A(d)}. ${d === 1 ? '1 was' : d + ' were'} taken away.` : Q.fewer ? `The ${CN[s % 8]} tower has ${A(d)} fewer ${d === 1 ? 'cube' : 'cubes'}.` : `The ${CN[b % 8]} tower has ${A(d)} more ${d === 1 ? 'cube' : 'cubes'}.`) +
      (Q.away ? TK.EQ.end(`First ${h[b]}, now ${h[s]}: the missing cubes were taken away.`, `${Bb(h[b])} take away ${Bb(d)} is ${Bb(h[s])}.`) : TK.EQ.end('Line up the bottoms. The extra cubes are the difference.', Q.fewer ? `${Bb(h[s])} is ${Bb(d)} fewer than ${Bb(h[b])}.` : `${Bb(h[b])} is ${Bb(d)} more than ${Bb(h[s])}.`));
    else if (Q.kind === 'which') { const a = Q.big ? b : s, o = Q.big ? s : b, w = Q.big ? F.big : F.small;
      say = `${Q.big ? tall : `The ${CN[s % 8]} tower has ${d === 1 ? '1 fewer cube' : `${d} fewer cubes`}.`} So ${A(h[a])} is ${w}.` + TK.EQ.end(F.why, `${Bb(h[a])} is ${w} than ${Bb(h[o])}.`); }
    else if (Q.kind === 'word') { const si = Q.subj, oi = 1 - si, nm = Q.names;
      const rel = d ? (h[si] > h[oi] ? F.big : F.small) : 'the same';
      const lead = d ? tall + ' ' : 'The tops are level. ';
      const who = nm && !d ? `${nm[0]} and ${nm[1]} have` : nm ? `${nm[si]} has` : '';
      say = lead + (nm ? `${who} ${A(rel)}.` : d ? `${h[si]} is ${A(rel)} than ${h[oi]}.` : `${h[si]} is ${A('the same as')} ${h[oi]}.`) +
        TK.EQ.end(d ? F.why : 'No extra cubes: the towers are the same.', nm ? `${who} ${rel}.` : d ? `${Bb(h[si])} is ${rel} than ${Bb(h[oi])}.` : `${Bb(h[si])} is the same as ${Bb(h[oi])}.`); }
    else if (Q.kind === 'eqq') {
      say = (d ? tall + ' ' : 'The tops are level. ') + (Q.dbl ? `${h[0]} and ${h[1]}: ${d ? 'not the same' : 'the same'}. A double? ${A(d ? 'No' : 'Yes')}.` : `${h[0]} and ${h[1]} ${d ? 'are not' : 'are'} equal: ${A(d ? 'No' : 'Yes')}.`) +
        TK.EQ.end(Q.dbl ? 'A double is two the same.' : d ? 'One tower has extra cubes, so they are not equal.' : 'No extra cubes: they are equal.', Q.dbl ? (d ? `${Bb(h[0])} and ${Bb(h[1])} are not a double.` : `${Bb(h[0])} and ${Bb(h[1])} are a double.`) : d ? `${Bb(h[0])} and ${Bb(h[1])} are not equal.` : `${Bb(h[0])} and ${Bb(h[1])} are equal.`); }
    else if (Q.kind === 'sign') { const c = h[0] > h[1] ? '>' : h[0] < h[1] ? '<' : '=';
      say = (d ? tall + ' ' : 'The tops are level. ') + `${h[0]} ${A(esc(c))} ${h[1]}.` + TK.EQ.end(d ? 'The taller tower is the greater number.' : 'The same number of cubes: equal.', c === '=' ? `${Bb(h[0])} is equal to ${Bb(h[1])}.` : `${Bb(h[0])} is ${c === '>' ? 'greater' : 'less'} than ${Bb(h[1])}.`); }
    else say = `The ${CN[b % 8]} tower has ${A(d)} more ${d === 1 ? 'cube' : 'cubes'}.` + TK.EQ.end(F.why, `${Bb(h[b])} is ${Bb(d)} more than ${Bb(h[s])}.`);   // tf (Tiny says ...): the difference, as the mockup
    st.push({ say, D: D2 });
    return st;
  }
  // put labels 1 … on the cubes of the towers (the tens: none, they are 10 each, when there is a tower to count on)
  function labelUp(T, from, last) { let v = 0; T.forEach(t => t.cs.forEach(c => { v++; if (v >= from) { c.l = String(v); if (v === last) c.lc = 'b'; } })); }
  // 1 more / 1 less (k more or less): count up the tower, the new cube drops on top, or the top cube lifts off
  function shiftPlan(N, k, more) {
    const K = bag(), st = [], R = more ? N + k : N - k, big = N > 10 || R > 10;
    let D = { T: tensOf(K, N, 2) }; if (!N) D.T = [tower([])]; D.T.forEach(t => { t.side = big ? 'r' : 'l'; if (!big) t.b = null; });
    labelUp(D.T, big ? 11 : 1, -1);
    st.push({ say: big ? `A ten, then count on: ${Bb(runOn(11, N))}.` : !N ? `Start with ${Bb(0)} cubes.` : `Count the tower: ${Bb(runOn(1, N))}.`, D });
    D = cl(D);
    if (more) {
      const nw = K.C(k, 2, 'new'); D.from = {};
      nw.forEach((c, i) => { let t = D.T[D.T.length - 1]; if (t.cs.length >= 10) { t = tower([], { side: 'r', b: big ? '0' : null }); D.T.push(t); } t.cs.push(c); D.from[c.id] = '@above'; });
      { const M = cl(D); M.ring = { ids: nw.map(c => c.id), c: 'g', dash: true }; if (big) M.T.forEach(t => { t.b = String(t.cs.length); });
        st.push({ say: N ? `Put ${k} more ${k === 1 ? 'cube' : 'cubes'} on top.` : `Put ${k} ${k === 1 ? 'cube' : 'cubes'} down.`, D: M }); D.from = {}; }
      labelUp(D.T, big ? 11 : 1, R); D.T.forEach(t => { t.cs.forEach(c => { if (c.s === 'new') c.lc = 'b'; }); if (big) t.b = String(t.cs.length); });
      D.ring = { ids: nw.map(c => c.id), c: 'g', dash: true }; D.plus = { id: nw[nw.length - 1].id, t: `+${k}`, c: 'g', far: big };
      st.push({ say: `${N} and ${k} more is ${A(R)}.${k === 1 ? ` ${R} is the next number.` : ''}` + TK.EQ.end(k === 1 ? '1 more is the next number when we count.' : `Count on ${k}: ${runOn(N + 1, R)}.`, `${k} more than ${Bb(N)} is ${Bb(R)}.`), D });
    } else {
      const all = D.T.flatMap(t => t.cs), off = all.slice(R);
      { const M = cl(D), mo = M.T.flatMap(t => t.cs).slice(R); M.ring = { ids: mo.map(c => c.id), c: 'r', dash: true };
        st.push({ say: `Find the top ${k === 1 ? 'cube' : k + ' cubes'}. ${k === 1 ? 'It comes' : 'They come'} off next.`, D: M }); }
      off.forEach(c => { c.s = 'off'; delete c.l; }); all.forEach(c => { delete c.lc; }); if (all[R - 1] && all[R - 1].l) all[R - 1].lc = 'b';
      if (big) D.T.forEach(t => { t.b = String(t.cs.filter(c => c.s !== 'off').length); });
      D.plus = { id: off[off.length - 1].id, t: `−${k}`, c: 'r' };
      st.push({ say: `Take ${k === 1 ? '1 cube' : k + ' cubes'} off. ${A(R)} ${R === 1 ? 'is' : 'are'} left.${k === 1 ? ` ${R} comes just before ${N}.` : ''}` +
        TK.EQ.end(k === 1 ? '1 less is the number just before.' : `Count back ${k} from ${N}.`, `${k} less than ${Bb(N)} is ${Bb(R)}.`), D });
    }
    return st;
  }
  // take away from one tower: the cubes lift off, then count what is left
  function takePlan(a, b) {
    const K = bag(), st = [], R = a - b;
    const D = { T: tensOf(K, a, 0) };
    st.push({ say: `Make ${Y(a)}.`, D });
    const D1 = cl(D), all = D1.T.flatMap(t => t.cs), off = all.slice(R);
    off.forEach(c => { c.s = 'off'; }); D1.plus = { id: off[off.length - 1].id, t: `−${b}`, c: 'r' };
    D1.T.forEach(t => { t.b = null; });
    st.push({ say: `Take away ${Y(b)}: lift ${b === 1 ? '1 cube' : b + ' cubes'} off.`, D: D1 });
    const D2 = cl(D1); D2.T.forEach(t => { t.cs = t.cs.filter(c => c.s !== 'off'); t.b = String(t.cs.length); t.side = 'r'; }); D2.T = D2.T.filter(t => t.cs.length || D2.T.length === 1); D2.plus = null;
    if (R && R <= 10) labelUp(D2.T, 1, R);
    st.push({ say: `${R ? `Count what is left: ${Bb(runOn(1, R))}.` : 'None are left.'} ${a} − ${b} = ${A(R)}.` + TK.EQ.end(`Check: ${R} + ${b} = ${a}.`, `${Bb(a)} take away ${Bb(b)} is ${Bb(R)}.`), D: D2 });
    return st;
  }
  // add two towers: join them (over 10: fill the first tower to a ten), then count on; a ten and more: count on from the ten
  function addPlan(a, b, words) {
    const K = bag(), st = [], R = a + b, dbl = a === b;
    const end = (lead) => lead + TK.EQ.end(dbl ? 'A double is two the same.' : a % 10 === 0 ? 'A ten is 10, so count on from it.' : R > 10 ? 'Make a ten first, then count on.' : `Start at ${a} and count on ${b}.`, dbl ? `Double ${Bb(a)} is ${Bb(R)}.` : `${Bb(a)} and ${Bb(b)} ${words ? 'more ' : ''}is ${Bb(R)}.`);
    if (a % 10 === 0 && a >= 10) {      // 10 and 6: a ten, then count on
      const D = { T: tensOf(K, a, 1).concat([tower(K.C(b, 0), { b: String(b) })]) };
      st.push({ say: `${a === 10 ? 'A ten' : a / 10 + ' tens'}: ${Y(a)} cubes. Then ${Y(b)} more.`, D });
      const M = cl(D); labelUp(M.T, a + 1, -1); st.push({ say: `Start at ${Bb(a)}. Count on: ${Bb(runOn(a + 1, R))}.`, D: M });
      const D1 = cl(D); labelUp(D1.T, a + 1, R);
      st.push({ say: end(`${words ? `${a} and ${b} more` : `${a} + ${b}`} is ${A(R)}.`), D: D1 });
      return st;
    }
    const D = { T: [tower(K.C(a, 0), { b: String(a) }), tower(K.C(b, 1), { b: String(b) })] };
    st.push({ say: `Make ${Y(a)} and ${Y(b)}.`, D });
    const D1 = cl(D), mv = R > 10 ? 10 - a : b, moving = D1.T[1].cs.splice(0, mv);
    D1.T[0].cs.push(...moving);
    if (R > 10) { D1.T[0].b = '10'; D1.T[0].t = { t: '1 ten', c: 'r' }; D1.T[1].b = String(R - 10); }
    else { D1.T = [D1.T[0]]; D1.T[0].b = null; }
    st.push({ say: R > 10 ? `Make a ten: move ${pl(mv, 'cube')} onto the ${a}. 10 and ${R - 10}.` : `Put the ${b} on top of the ${a}.`, D: D1 });
    const D2 = cl(D1);
    if (R > 10) { labelUp(D2.T, 11, R); D2.T[1].side = 'r'; }
    else { labelUp(D2.T, a + 1, R); D2.T[0].b = String(R); }
    st.push({ say: end(R > 10 ? `A ten, then count on: ${Bb(runOn(11, R))}. ${a} + ${b} = ${A(R)}.` : `Count on from ${a}: ${Bb(runOn(a + 1, R))}. ${a} + ${b} = ${A(R)}.`), D: D2 });
    return st;
  }
  // count one number: count up the tower; over 10 a ten (or tens) and the rest, count on
  function countPlan(N, given) {
    const K = bag(), st = [];
    const D = { T: tensOf(K, N, 0) };
    if (N <= 10) {
      D.T[0].b = null; const D1 = cl(D); labelUp(D1.T, 1, N > 1 ? -1 : N); D1.T[0].side = 'l';
      if (N > 1) { const D0 = cl(D); D0.T[0].side = 'l'; D0.T[0].cs[0].l = '1'; st.push({ say: `Start at the bottom. Say ${Bb(1)}.`, D: D0 }); }
      st.push({ say: `Count the cubes from the bottom: ${Bb(runOn(1, N))}.`, D: D1 });
      const D2 = cl(D1); labelUp(D2.T, 1, N); D2.T[0].b = String(N);
      st.push({ say: `The last number is how many: ${A(N)} cubes.` + TK.EQ.end('The last number we say tells how many.', `${Bb(N)} cubes.`), D: D2 });
      return st;
    }
    const t = Math.floor(N / 10), r = N % 10, tw = t === 1 ? 'A ten' : `${t} tens`;
    st.push({ say: `${tw}: ${given ? Y(t * 10) : Bb(Array.from({ length: t }, (_, i) => (i + 1) * 10).join(', '))}.${r ? ' The cubes stay big.' : ''}`, D });
    const D1 = cl(D); if (r) { const M = cl(D); labelUp(M.T, t * 10 + 1, -1); st.push({ say: `Count on from ${Bb(t * 10)}: ${Bb(runOn(t * 10 + 1, N))}.`, D: M }); labelUp(D1.T, t * 10 + 1, N); }
    st.push({ say: `That is ${A(N)}.` + TK.EQ.end('Count the ten as 10, then count on.', r ? `${Bb(t * 10)} and ${Bb(r)} more is ${Bb(N)}.` : `${t === 1 ? '1 ten' : t + ' tens'} is ${Bb(N)}.`), D: D1 });
    return st;
  }
  // odd or even: the cubes in pairs (2 in each column), the one left over
  function oddPlan(N, h) {
    const K = bag(), st = [], p = Math.floor(N / 2), odd = N % 2 === 1;
    const own = h.length <= 3 && h.every(v => v > 0 && v <= 10) && h.reduce((x, y) => x + y, 0) === N;
    const D = { T: own ? h.map((v, i) => tower(K.C(v, i % TCOL.length), { b: String(v) })) : tensOf(K, N, 0) };
    st.push({ say: own && h.length > 1 ? `Make ${Y(N)}: ${h.join(' and ')}.` : `Make ${Y(N)}.`, D });
    const D1 = cl(D); D1.pairs = { boxes: true }; D1.T.forEach(t => t.cs.forEach(c => { c.b = 0; }));
    st.push({ say: 'Make pairs: 2 cubes in each column.', D: D1 });
    const D2 = cl(D1), all = D2.T.flatMap(t => t.cs);
    if (odd) { const L = all[N - 1]; L.s = 'left'; D2.ring = { ids: [L.id], c: 'r' }; D2.more = { t: '1 left', c: 'r', up: true }; D2.note = { t: `${pl(p, 'pair')} and 1 left over` }; }
    else D2.note = { t: `${pl(p, 'pair')}, none left over` };
    st.push({ say: odd ? `${pl(p, 'pair')}, ${Bb('1 left over')}. ${N} is ${A('odd')}.` + TK.EQ.end('Odd: 1 cube has no partner.', `1 left over. ${Bb(N)} is odd.`)
      : `${pl(p, 'pair')}, ${Bb('none left over')}. ${N} is ${A('even')}.` + TK.EQ.end('Even: every cube has a partner.', `No cube left over. ${Bb(N)} is even.`), D: D2 });
    return st;
  }

  // read the problem: which plan, with which numbers (null: no plan)
  function readProb(P, S0) {
    let t = String(P.text || '').replace(/Feedback[\s\S]*$/, '').replace(/\s+/g, ' ');
    // the lesson's title is in the problem's text ("Subtraction - finding the difference", "Fewer, more, same"): its words
    // are not the question's
    const ttl = String(document.title || '').split(' · ')[0].trim();
    if (ttl.length > 3) t = t.replace(new RegExp('((?:\\b(?:I|We|You) Do|Know it|Practice)\\s*)' + ttl.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')), '$1 ');
    const ans = (P.ans || []).map(Number).filter(Number.isFinite), has = v => ans.some(x => Math.abs(x - v) < 1e-9), lands = v => !ans.length || has(v);
    const h0 = S0.tw.map(x => x.length), inH = v => h0.includes(v), sum = h0.reduce((a, b) => a + b, 0);
    const ok = v => Number.isInteger(v) && v >= 0 && v <= 30;
    let m;
    // problems the cubes do not fit: position, inches / cm, times, sharing, ordering, a pattern
    if (/\b(?:inch|inches|cm|centimet\w*|ruler|above|below|behind|in front|next to|position|left of|right of)\b|[×÷]|\btimes\b|groups? of|\bshare|\bdivide|\border\b|pattern|count in \d|count (?:in|by) (?:2|5|10)s|skip/i.test(t)) return null;
    // odd or even (one number)
    if (/\bodd\b|\beven\b/i.test(t)) {
      if (/\b(?:odd|even) numbers\b/i.test(t)) return null;
      m = t.match(/\bis (\d+) (?:an? )?(?:odd|even)\b/i) || t.match(/(?<![\d.])(\d+) is (?:an? )?(?:odd|even) or (?:odd|even)/i) || t.match(/(?<![\d.])(\d+),? (?:odd|even) or (?:odd|even)/i);
      if (!m) return null;
      const N = +m[1];
      if (!ok(N) || N < 2 || (ans.length && !ans.every(v => [N, Math.floor(N / 2), N % 2].includes(v)))) return null;
      return { kind: 'odd', N };
    }
    // 1 more / 1 less than N (1 to 3), comes after / before
    const shift = (k, N, more) => { const R = more ? N + k : N - k; if (k < 1 || k > 3 || !ok(N) || !ok(R) || !(inH(N) || inH(R) || sum === N || sum === R) || !lands(R)) return null; return { kind: 'shift', N, k, more, R }; };
    if ((m = t.match(/(?<![\d.])(\d+) (more|less|fewer) than (\d+)(?!\d)/i))) return shift(+m[1], +m[3], /more/i.test(m[2]));
    if ((m = t.match(/\bcomes? (?:just )?(after|before) (\d+)(?!\d)/i))) return shift(1, +m[2], /after/i.test(m[1]));
    // a sum in the problem (the frame's, else the first in the words), or "10 and 6 make"
    const cand = [];
    const ex = P.ex; if (ex && (ex.op === '+' || ex.op === '-') && !ex.miss && Number.isInteger(ex.a) && Number.isInteger(ex.b)) cand.push({ a: ex.a, op: ex.op, b: ex.b, r: ex.r });
    const re = /(?<![\d.])(\d{1,2})\s*([+−–-])\s*(\d{1,2})(?!\d|\.\d)(?:\s*=\s*(\d{1,2})(?!\d))?/g;
    while ((m = re.exec(t))) { cand.push({ a: +m[1], op: m[2] === '+' ? '+' : '-', b: +m[3], r: m[4] != null ? +m[4] : null }); re.lastIndex = m.index + m[1].length; }
    if ((m = t.match(/\bdouble (\d{1,2})(?!\d)/i)) && !/\bis it a double\b/i.test(t)) cand.push({ a: +m[1], op: '+', b: +m[1], r: null, dbl: true });
    // "6 counters. Add 1 more.": the other tower is the start
    if ((m = t.match(/\badd (\d{1,2}) more\b/i)) && h0.length === 2 && h0.includes(+m[1])) { const k = +m[1], i = h0.indexOf(k) === 1 ? 1 : h0.lastIndexOf(k); cand.push({ a: h0[1 - i], op: '+', b: k, r: null }); }
    if ((m = t.match(/\bstart at (\d{1,2})\.? count on (\d{1,2})(?!\d)(?!\s*(?:counters?|cubes?)? at a time)/i))) cand.push({ a: +m[1], op: '+', b: +m[2], r: null });
    if ((m = t.match(/(?<![\d.])(?<!between )(\d{1,2}) and (\d{1,2}) (?:more )?(?:make|makes|is|are|together)\b/i))) cand.push({ a: +m[1], op: '+', b: +m[2], r: null, words: true });
    const two = (a, b) => { const i = h0.indexOf(a); if (i < 0) return null; const j = h0.findIndex((v, k) => k !== i && v === b); return j < 0 ? null : [i, j]; };
    for (const c of cand) {
      const R = c.op === '+' ? c.a + c.b : c.a - c.b;
      if (!ok(c.a) || !ok(c.b) || c.b < 1 || R < 0 || !ok(R) || (c.r != null && c.r !== R)) continue;
      if (c.op === '+') {
        const fit = two(c.a, c.b) || (h0.length === 1 && [c.a, R].includes(h0[0]));
        if (!fit || c.a > 20 || c.b > 10 || (c.a % 10 && c.a > 10)) continue;
        return lands(R) ? { kind: 'add', a: c.a, b: c.b, R, words: !!c.words, dbl: !!c.dbl } : null;
      }
      const pr = two(c.a, c.b);
      if (pr && c.a >= c.b) return lands(R) ? { kind: 'cmp', h: h0, Q: { kind: 'diff', pair: pr }, eq: [c.a, c.b, R] } : null;
      if (inH(c.a) || (h0.length === 1 && h0[0] === R)) return lands(R) ? { kind: 'take', a: c.a, b: c.b, R } : null;
    }
    if (/\d\s*[+−–]\s*\d/.test(t)) return null;      // a sum that does not fit the towers
    // take away from one tower: "Take 2 cubes away"
    if ((m = t.match(/\btake (\d+) (?:cubes? )?(?:away|off)\b/i) || t.match(/\btake away (\d+)\b/i)) && h0.length === 1 && h0[0] >= +m[1]) { const R = h0[0] - +m[1]; return lands(R) ? { kind: 'take', a: h0[0], b: +m[1], R } : null; }
    // compare the towers
    const towersOk = h0.length >= 2 && h0.length <= 5 && h0.every(v => v >= 0 && v <= 20);
    const diffW = /how many (?:more|fewer|less)\b|how much (?:more|less|heavier|lighter|taller|shorter|longer)|\bdifference\b|how many (?:were |are )?taken away/i.test(t);
    if (diffW && towersOk) {
      let pr = null;
      if (h0.length === 2) pr = h0[0] >= h0[1] ? [0, 1] : [1, 0];
      else {      // a block diagram: the two towers whose difference is the answer (both given in the answers)
        const L = []; h0.forEach((x, i) => h0.forEach((y, j) => { if (x > y && has(x - y) && has(x) && has(y)) L.push([i, j]); }));
        const vals = new Set(L.map(p => h0[p[0]] + ',' + h0[p[1]])); if (vals.size === 1) pr = L[0];
      }
      if (!pr || h0[pr[1]] < 1) return null;
      const d = h0[pr[0]] - h0[pr[1]]; if (!lands(d)) return null;
      return { kind: 'cmp', h: h0, Q: { kind: 'diff', pair: pr, dim: h0.length > 2, away: /taken away/i.test(t), fewer: /how many (?:fewer|less)\b/i.test(t) }, eq: [h0[pr[0]], h0[pr[1]], d] };
    }
    const bigRe = /(?<![a-z])(heav(?:ier|iest)|tall(?:er|est)|long(?:er|est)|more|most|bigg(?:er|est)|great(?:er|est)|larg(?:er|est))/gi;
    const smallRe = /(?<![a-z])(light(?:er|est)|short(?:er|est)|fewe(?:r|st)|less(?!on)|least|small(?:er|est))/gi;
    const bigW = (t.match(bigRe) || []).map(x => x.toLowerCase()), smallW = (t.match(smallRe) || []).map(x => x.toLowerCase());
    // the problem's own words: "less than / greater than", "greater", "bigger"
    const numF = /greater than|less than/i.test(t) ? 'than' : /capacity/i.test(t) ? 'capacity' : /great/i.test(t) ? 'greater' : 'number';
    const fam = w => /heav|light/.test(w) ? 'mass' : /tall/.test(w) ? 'height' : /long/.test(w) ? 'length' : /short/.test(w) ? (/tall/i.test(t) || !/long/i.test(t) ? 'height' : 'length') : /bigg|great|larg|small|^big$/.test(w) || numF === 'than' && /less/.test(w) ? numF : 'count';
    const allW = bigW.concat(smallW), famOf = () => { if (numF === 'than') return 'than'; for (const f of ['mass', 'height', 'length', numF, 'count']) if (allW.some(w => fam(w) === f)) return f; return 'count'; };
    if (towersOk && (allW.length || /\bsame\b|\bequal\b|[<>]|\ba double\b|\b(?:tall|long|heavy|light|short)\?|\b(?:find|circle) the (?:tall|short|long|heavy|light) /i.test(t))) {
      let h = h0;
      if (h.length >= 3 && new Set(h).size === 2 && h.length === 3) h = [...new Set(h)];     // "Circle the bigger number: 12 17" on 12, 17, 12
      if (h.some(v => v < 1)) return null;
      const tf = /tiny says|true or false|\btrue\b.*\bfalse\b/i.test(t);
      if (/\bhow many\b/i.test(t)) return null;      // "How many marbles does Khawla have?": a count, not which is more
      const dd = Math.max(...h) - Math.min(...h); if (ans.length && !ans.every(v => h.includes(v) || v === dd)) return null;
      if (h.length === 2) {
        const pr = h[0] >= h[1] ? [0, 1] : [1, 0], d = h[pr[0]] - h[pr[1]];
        const fit = vals => !ans.length || ans.every(v => vals.includes(v));
        if (tf) return fit([h[0], h[1], d]) ? { kind: 'cmp', h, Q: { kind: 'tf', pair: pr, fam: famOf() }, eq: [h[pr[0]], h[pr[1]], d] } : null;
        if (/[<>]/.test(t) || /\bsign\b/i.test(t) && /greater than|less than|equal/i.test(t)) return fit([h[0], h[1]]) ? { kind: 'cmp', h, Q: { kind: 'sign', pair: pr }, sign: true } : null;
        // "Are the 2 groups equal?", "Is it a double?": yes or no
        const dq = /\bis it a double\b/i.test(t);
        if (dq || /\b(?:are|is) (?:the |they |it )?(?:\d+ )?(?:\w+ )?(?:equal|the same)\?/i.test(t)) return fit([h[0], h[1]]) ? { kind: 'cmp', h, Q: { kind: 'eqq', pair: pr, dbl: dq } } : null;
        const qw = t.match(/\b(?:who|which(?: \w+)?) (?:has|is|weighs|holds|have|are) (?:the )?(more|fewer|less|heavier|lighter|taller|shorter|longer|bigger|smaller|greater|tall|long|heavy|light|short)\b/i) ||
          t.match(/\bcircle the (?:\w+ )?(?:with )?(more|fewer|heavier|lighter|taller|shorter|longer|bigger|smaller|greater)\b/i) ||
          t.match(/\b(?:find|circle) the (tall|short|long|heavy|light)(?:er)? (?:tower|pencil|flower|ribbon|one|train|line|snake|stick|tree|box)\b/i);
        if (qw) {
          const w = qw[1].toLowerCase().replace(/^(tall|long|short|light)$/, '$1er').replace(/^heavy$/, 'heavier'), big = /more|heav|tall|long|bigg|great/.test(w), a = big ? pr[0] : pr[1];
          if (!d || (ans.length && !has(h[a]))) return null;
          return { kind: 'cmp', h, Q: { kind: 'which', pair: pr, big, fam: fam(w) } };
        }
        const choose = (bigW.length && smallW.length) || /circle the word/i.test(t);
        if (choose) {
          if (!d && !/same\b/i.test(t)) return null;      // "fewermoresame": the choices are glued
          // the subject: "Rami has ..." (a name with its number), else the first tower
          const nm = {}; let x; const nre = /\b([A-Z][a-z]+) has (\d+)\b/g; while ((x = nre.exec(t))) nm[x[1]] = +x[2];
          let subj = 0, names = null; const sm = t.match(/\b([A-Z][a-z]+) has (?:\.\.\.|…|_+)/);
          const keys = Object.keys(nm);
          if (keys.length === 2 && nm[keys[0]] === h[0] && nm[keys[1]] === h[1]) { names = keys; if (sm && keys.includes(sm[1])) subj = keys.indexOf(sm[1]); }
          return fit([h[0], h[1]]) ? { kind: 'cmp', h, Q: { kind: 'word', pair: pr, fam: famOf(), subj, names } } : null;
        }
        if (!d || (bigW.length && smallW.length) || !allW.length) return null;
        const big = bigW.length > 0, a = big ? pr[0] : pr[1];
        if (ans.length && !has(h[a])) return null;
        return { kind: 'cmp', h, Q: { kind: 'which', pair: pr, big, fam: famOf() } };
      }
      // 3 or more towers: the tallest / the most / the least
      const sup = allW.filter(w => /est$|most|least/.test(w));
      if (!sup.length || (bigW.some(w => /est$|most/.test(w)) && smallW.some(w => /est$|least/.test(w)))) return null;
      const big = bigW.some(w => /est$|most/.test(w)), v = big ? Math.max(...h) : Math.min(...h);
      if (h.filter(x => x === v).length !== 1 || (ans.length && !has(v))) return null;
      return { kind: 'cmp', h, Q: { kind: 'most', a: h.indexOf(v), big, fam: famOf() } };
    }
    // count: "Count the cubes", "How many cubes?"
    if ((m = t.match(/(?<![\d.])1 (?:full )?ten(?: frame)? and (\d)(?: ones?)?\b/i)) && h0.length === 2 && h0[0] === 10 && h0[1] === +m[1]) return lands(sum) ? { kind: 'add', a: 10, b: h0[1], R: sum, words: true, count: true } : null;
    if (/\bcount\b|how many (?:cubes|blocks)|how many now/i.test(t)) {
      if (h0.length === 1 && h0[0] >= 2) return lands(h0[0]) ? { kind: 'count', N: h0[0] } : null;
      if (h0.length === 2 && h0[0] % 10 === 0 && h0[0] >= 10 && h0[1] >= 1 && h0[1] <= 10 && sum <= 30) return lands(sum) ? { kind: 'add', a: h0[0], b: h0[1], R: sum, words: true, count: true } : null;
    }
    return null;
  }
  /* ---- more kinds (21 Dec): order, a count with a gap, equal groups, halves and sharing, times as many, matching, the same
     two, a ten and some more, the missing part, the mean, small rods in a long rod, the whole and its parts */
  const E0 = () => TK.EQ, WD = x => `<span class="eq-w">${x}</span>`, IS = '<span class="eq-op">=</span>';
  const and = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  // the numbers of `set` said in the words, also when they are glued ("1098" = 10, 9, 8)
  function saidIn(text, set) {
    const S = new Set(set), out = new Set();
    const cut = (s, i, acc) => { if (i === s.length) return acc; for (const L of [2, 1]) { const v = s.slice(i, i + L); if (v.length === L && S.has(+v) && String(+v) === v) { const r = cut(s, i + L, acc.concat(+v)); if (r) return r; } } return null; };
    (text.match(/\d+/g) || []).forEach(r => { const g = cut(r, 0, []); if (g) g.forEach(v => out.add(v)); });
    return out;
  }
  const EXTRA = {
    // towers in order: the first one goes to the front, then the rest
    order(h, big, w) {
      const K = bag(), n = h.length, L = h.map((v, i) => i).sort((a, b) => big ? h[b] - h[a] : h[a] - h[b]), S = L.map(i => h[i]);
      const D = { T: h.map((v, i) => tower(K.C(v, i), { b: String(v) })) };
      const D1 = cl(D), f = L[0]; D1.T = [D1.T[f]].concat(D1.T.filter((t, i) => i !== f)); D1.ring = { ids: D1.T[0].cs.map(c => c.id), c: 'g' };
      const D2 = cl(D); D2.T = L.map(i => cl(D.T[i]));
      return { st: [{ say: `Make the towers: ${h.map(Y).join(', ')}. Line up the bottoms.`, D }, { say: `Find the ${w}: ${Bb(S[0])}. Put it first.`, D: D1 },
        { say: `Then put the ${n > 3 ? 'others' : 'other 2'} in order: ${A(S.join(', '))}.` + E0().end(`Each tower is ${big ? 'lower' : 'higher'} than the one before.`, `The ${w} is first: ${Bb(S.join(', '))}.`), D: D2 }],
      eq: done => `${WD(`From the ${w}:`)}${S.map(v => E0().a(v, done)).join(WD(','))}` };
    },
    // a count with a gap: stairs of towers, each 1 more (or 1 less)
    stairs(seq, miss, tf) {
      if (seq.length > 6) {      // a long count: only the towers next to the missing one, so the cubes stay big
        const ix = miss.map(v => seq.indexOf(v)), a = Math.max(0, Math.min(...ix) - 2), b = Math.min(seq.length, Math.max(...ix) + 3); if (b - a >= 3) seq = seq.slice(a, b);
      }
      const K = bag(), up = seq[1] > seq[0], M = new Set(miss), w = up ? 'more' : 'less';
      const cubes = seq.map(v => K.C(v, 0)), mk = full => ({ T: seq.map((v, i) => M.has(v) && !full ? tower([], { b: '?' }) : tower(cl(cubes[i]).map(c => (M.has(v) ? Object.assign(c, { b: 2 }) : c)), { b: String(v) })) });
      const D = mk(false), i0 = seq.findIndex((v, i) => M.has(v)), D1 = mk(false), from = i0 > 0 ? seq[i0 - 1] : seq[i0 + 1], j = i0 > 0 ? i0 - 1 : i0 + 1;
      if (D1.T[j].cs.length) D1.ring = { ids: D1.T[j].cs.map(c => c.id), c: 'g' };
      const D2 = mk(true); D2.from = {}; D2.ring = { ids: D2.T[i0].cs.map(c => c.id), c: 'b' }; if (M.size > 1) D2.ring = { ids: seq.flatMap((v, i) => M.has(v) ? D2.T[i].cs.map(c => c.id) : []).slice(0, 0), c: 'b' };
      const known = seq.filter(v => !M.has(v)), rel = i0 > 0 ? w : up ? 'less' : 'more', ms = and(miss);
      return { st: [{ say: `Make a tower for each number: ${known.map(Y).join(', ')}. ${M.size > 1 ? 'Some are' : 'One is'} missing.`, D },
        { say: `Each tower is ${Bb('1 ' + w)} than the one before. Look at ${Bb(from)}. The missing one is 1 ${rel}.`, D: D1 },
        { say: (tf ? `${A('No')}. ${ms} ${M.size > 1 ? 'are' : 'is'} missing. Count: ${seq.join(', ')}.` : `The missing ${M.size > 1 ? 'numbers are' : 'number is'} ${A(ms)}.`) + E0().end(`When we count ${up ? 'on' : 'back'}, each number is 1 ${w}.`, `Count ${up ? 'on' : 'back'}: ${Bb(seq.join(', '))}.`), D: D2 }],
      eq: tf ? done => `${known.map(v => E0().g(v)).join(WD(','))}${WD('right?')}${E0().a('No', done)}` : done => seq.map(v => M.has(v) ? E0().a(v, done) : E0().g(v)).join(WD(',')) };
    },
    groups(h, ask, said) {
      const K = bag(), same = h.every(v => v === h[0]), n = h.length, half = ask === 'half', lo = Math.min(...h);
      const D = { T: h.map((v, i) => tower(K.C(v, i), { b: String(v) })) }, D1 = cl(D); D1.line = { j: lo, i0: 0, i1: n - 1 };
      const D2 = cl(D1), odd = h.findIndex(v => v !== lo); if (!same) { D2.ring = { ids: D2.T[odd].cs.slice(lo).map(c => c.id), c: 'r' }; }
      const sum = h.reduce((a, b) => a + b, 0), st = [{ say: `Make a tower for each group: ${h.map(Y).join(', ')}.`, D }, { say: 'Line up the bottoms. Look across the tops.', D: D1 }];
      const yes = said ? same && n === said[0] && h[0] === said[1] : same;
      let say, eq;
      if (ask === 'count') { D2.note = { t: `${n} groups of ${h[0]}`, c: 'k' }; say = `The tops are level. ${A(n)} equal groups of ${A(h[0])}.` + E0().end('Equal groups have the same number in each group.', `${Bb(n)} equal groups of ${Bb(h[0])}.`); eq = done => `${E0().a(n, done)}${WD('equal groups of')}${E0().a(h[0], done)}`; }
      else if (ask === 'halfof') { D2.note = { t: `${h[0]} and ${h[1]} make ${sum}`, c: 'k' }; say = `The tops are level, so each group is half. ${h[0]} and ${h[1]} make ${sum}. Half of ${A(sum)} is ${h[0]}.` + E0().end('2 equal groups are 2 halves.', `Half of ${Bb(sum)} is ${Bb(h[0])}.`); eq = done => `${E0().g(h[0])}${WD('is half of')}${E0().a(sum, done)}`; }
      else { const q = half ? 'halves?' : 'equal?'; say = (same ? 'The tops are level. ' : 'The tops are not level. ') + (said ? `${n} groups of ${h[0]}: ` : `The groups are ${same ? '' : 'not '}${half ? 'halves' : 'equal'}: `) + `${A(yes ? 'Yes' : 'No')}.` + E0().end(half ? 'Halves are 2 equal groups.' : 'Equal groups have the same number in each group.', same ? `Level tops. ${half ? 'They are halves' : 'Equal groups'}.` : `Not level. Not ${half ? 'halves' : 'equal'}.`);
        eq = done => `${h.map(v => E0().g(v)).join(WD(','))}${WD(q)}${E0().a(yes ? 'Yes' : 'No', done)}`; }
      st.push({ say, D: D2 }); return { st, eq };
    },
    // N shared into g equal groups (half of N: 2 groups)
    share(N, g, mode) {
      const K = bag(), q = N / g, cs = K.C(N, 0), D = { T: [tower(cl(cs), { b: String(N) })] };
      const D1 = { T: Array.from({ length: g }, (_, i) => tower(cl(cs).filter((c, k) => k % g === i).map(c => Object.assign(c, { b: g === 2 ? [4, 2][i] : i })), { b: null })) };
      const D2 = cl(D1); D2.T.forEach(t => { t.b = String(q); }); if (g > 1) D2.line = { j: q, i0: 0, i1: g - 1 };
      const dbl = mode === 'dbl', half = mode === 'half';
      return { st: [{ say: `Make ${Y(N)}.`, D }, { say: `${dbl ? 'A double is 2 the same. ' : ''}Share the cubes into ${Bb(g + ' equal towers')}, one at a time.`, D: D1 },
        { say: (dbl ? `${q} + ${q} = ${N}. The number is ${A(q)}.` : half ? `Each tower has ${q}. Half of ${N} is ${A(q)}.` : `Each tower has ${A(q)}.`) + E0().end(dbl ? 'A double is 2 the same.' : half ? 'Half is 1 of 2 equal parts.' : 'Equal towers have the same number of cubes.', dbl ? `Double ${Bb(q)} is ${Bb(N)}.` : half ? `Half of ${Bb(N)} is ${Bb(q)}.` : `${Bb(N)} in ${Bb(g)} equal groups is ${Bb(q)} each.`), D: D2 }],
      eq: dbl ? done => `${E0().a(q, done)}${E0().op('+')}${E0().a(q, done)}${IS}${E0().g(N)}` : half ? done => `${WD('Half of')}${E0().g(N)}${IS}${E0().a(q, done)}` : done => `${E0().g(N)}${E0().op('÷')}${E0().g(g)}${IS}${E0().a(q, done)}` };
    },
    // k times as many as s: k towers of s; ask 'big' (how many), 'k' (how many times)
    times(s, k, ask, tf) {
      const K = bag(), one = K.C(s, 4), big = Array.from({ length: k }, () => K.C(s, 2)), B = s * k, D = { T: [tower(cl(one), { b: String(s) })] };
      const tw = k === 2 ? 'twice' : `${k} times`;
      if (ask === 'k') {
        D.T.push(tower(big.flat().map(c => cl(c)), { b: String(B) }));
        const D1 = { T: [tower(cl(one), { b: String(s) })].concat(big.map(g => tower(cl(g), { b: String(s) }))) };
        const D2 = cl(D1); D2.T.slice(1).forEach((t, i) => { t.t = { t: String(i + 1), c: 'b' }; });
        return { st: [{ say: `Make ${Y(s)} and ${Y(B)}.`, D }, { say: `Break the ${B} into towers of ${Bb(s)}.`, D: D1 },
          { say: `Count the towers of ${s}: ${Bb(runOn(1, k))}. ${B} is ${A(k)} times as many as ${s}.` + E0().end(`${k} towers of ${s} make ${B}.`, `${Bb(B)} is ${Bb(k)} times as many as ${Bb(s)}.`), D: D2 }],
        eq: done => `${E0().g(B)}${WD('is')}${E0().a(k, done)}${WD('times as many as')}${E0().g(s)}` };
      }
      const D1 = { T: [tower(cl(one), { b: String(s) })].concat(big.map(g => tower(cl(g), { b: null }))) }, D2 = cl(D1);
      D2.T.slice(1).forEach((t, i) => { t.b = String(s * (i + 1)); });
      return { st: [{ say: `Make ${Y(s)}. This is 1 tower.`, D }, { say: `${cap(tw)} as many: make ${Bb(k + ' towers')} of ${s}.`, D: D1 },
        { say: `Count in ${s}s: ${Array.from({ length: k - 1 }, (_, i) => s * (i + 1)).join(', ')}, ${B}. ${cap(tw)} as many as ${s} is ${A(B)}${tf != null ? ` (not ${tf})` : ''}.` + E0().end(`${k} × ${s} = ${B}.`, `${cap(tw)} ${Bb(s)} is ${Bb(B)}.`), D: D2 }],
      eq: done => `${E0().g(k)}${E0().op('×')}${E0().g(s)}${IS}${E0().a(B, done)}` };
    },
    // "Can each dog have a bone?": the first tower is who, the second is what they get
    match(h) {
      const K = bag(), yes = h[1] >= h[0], d = Math.abs(h[0] - h[1]), lo = Math.min(...h), i = h[0] > h[1] ? 0 : 1;
      const D = { T: h.map((v, j) => tower(K.C(v, j ? 2 : 4), { b: String(v) })) }, D1 = cl(D); D1.line = { j: lo, i0: 0, i1: 1 };
      const D2 = cl(D1); if (d) { D2.ring = { ids: D2.T[i].cs.slice(lo).map(c => c.id), c: yes ? 'g' : 'r' }; D2.more = { t: yes ? `${d} left over` : `${d} with none`, c: yes ? 'g' : 'r', up: i === 1 }; }
      return { st: [{ say: `Make a tower for each group: ${Y(h[0])} and ${Y(h[1])}.`, D }, { say: `Match 1 to 1. ${Bb(lo)} ${lo === 1 ? 'pair matches' : 'pairs match'}.`, D: D1 },
        { say: `${d ? (yes ? `${d} left over. ` : `${d} ${d === 1 ? 'has' : 'have'} no partner. `) : 'None left over. '}Can each one have 1? ${A(yes ? 'Yes' : 'No')}.` + E0().end(yes ? 'Every one has a partner.' : `There are only ${h[1]} for ${h[0]}.`, `Match 1 to 1. ${yes ? 'Yes, enough' : 'No, not enough'}.`), D: D2 }],
      eq: done => `${E0().g(h[0])}${WD('and')}${E0().g(h[1])}${WD('1 each?')}${E0().a(yes ? 'Yes' : 'No', done)}` };
    },
    same(h, v, w) {
      const K = bag(), D = { T: h.map((x, i) => tower(K.C(x, i), { b: String(x) })) }, D1 = cl(D); D1.line = { j: v, i0: 0, i1: h.length - 1 };
      const D2 = cl(D1); D2.T.forEach(t => { if (t.cs.length !== v) t.dim = true; else t.t = { t: 'same', c: 'b' }; });
      const nm = h.map((x, i) => x === v ? CN[i % 8] : 0).filter(Boolean);
      return { st: [{ say: 'Line up the bottoms.', D }, { say: 'Look across. Which 2 tops are level?', D: D1 }, { say: `The ${nm[0]} one and the ${nm[1]} one are the same ${w}: ${A(v)} and ${A(v)}.` + E0().end('The tops are level, so they are the same.', `${Bb(v)} and ${Bb(v)} are the same.`), D: D2 }],
      eq: done => `${WD('The same:')}${E0().a(v, done)}${WD('and')}${E0().a(v, done)}` };
    },
    // 16 is 10 and 6
    ten(N) {
      const K = bag(), r = N - 10, D = { T: [tower(K.C(10, 1), { b: '10', t: { t: '1 ten', c: 'r' } })] }, D1 = cl(D), nw = K.C(r, 3);
      D1.T.push(tower(nw, { b: null })); labelUp(D1.T, 11, -1); const D2 = cl(D1); D2.T[1].b = String(r); D2.note = { t: `10 and ${r} is ${N}`, c: 'k' };
      return { st: [{ say: `Make a tower of ${Bb(10)}.`, D }, { say: `Count on to ${N}: ${Bb(runOn(11, N))}.`, D: D1 }, { say: `${N} is 10 and ${A(r)}.` + E0().end('A ten, then some more.', `${Bb(N)} is ${Bb(10)} and ${Bb(r)}.`), D: D2 }],
      eq: done => `${E0().g(N)}${IS}${E0().g(10)}${WD('and')}${E0().a(r, done)}` };
    },
    // a and ? make W
    miss(a, W0) {
      const K = bag(), r = W0 - a, two = W0 > 12, base = K.C(a, 4), nw = K.C(r, 2), put = (all, o) => two ? [all.slice(0, 10), all.slice(10)].filter(x => x.length).map(cs => tower(cs, { b: o })) : [tower(all, { b: o })];
      const D = { T: put(cl(base), null) }; D.T[D.T.length - 1].b = two ? null : String(a);
      const all = cl(base).concat(cl(nw)); all.forEach((c, i) => { if (i >= a) c.l = String(i + 1); });
      const D1 = { T: put(all, null) }, D2 = cl(D1); let v = 0; D2.T.forEach(t => t.cs.forEach(c => { v++; if (v > a) c.l = String(v - a); }));
      D2.note = { t: `${a} and ${r} make ${W0}`, c: 'k' };
      return { st: [{ say: `Make ${Y(a)}.`, D }, { say: `Count on to ${Y(W0)}: ${Bb(runOn(a + 1, W0))}.`, D: D1 }, { say: `Count the green cubes: ${Bb(runOn(1, r))}. ${a} and ${A(r)} make ${W0}.` + E0().end(`${W0} − ${a} = ${r}.`, `${Bb(a)} and ${Bb(r)} make ${Bb(W0)}.`), D: D2 }],
      eq: done => `${E0().g(a)}${E0().op('+')}${E0().a(r, done)}${IS}${E0().g(W0)}` };
    },
    // the mean: move cubes until the towers are level
    mean(h) {
      const n = h.length, S = h.reduce((a, b) => a + b, 0), q = S / n, K = bag(), D = { T: h.map((v, i) => tower(K.C(v, i), { b: String(v) })) };
      const D1 = cl(D), D1a = cl(D); D1a.line = { j: q, i0: 0, i1: n - 1 };
      const extra = []; D1.T.forEach(t => { if (t.cs.length > q) extra.push(...t.cs.splice(q)); }); const mv = extra.length; D1.T.forEach(t => { while (t.cs.length < q) t.cs.push(extra.pop()); t.b = null; });
      const D2 = cl(D1); D2.line = { j: q, i0: 0, i1: n - 1 }; D2.T.forEach(t => { t.b = String(q); });
      return { st: [{ say: `Make the towers: ${h.map(Y).join(', ')}.`, D }, { say: `Make them level: move ${pl(mv, 'cube')} from tall towers to short towers.`, D: D1 },
        { say: `The towers are level: ${Bb(q)} in each. The mean is ${A(q)}.` + E0().end(`Check: ${S} ÷ ${n} = ${q}.`, `Share them equally. The mean is ${Bb(q)}.`), D: D2 }],
      eq: done => `${WD('Mean of')}${h.map(v => E0().g(v)).join(WD(','))}${IS}${E0().a(q, done)}` };
    },
    // small rods end to end make the long rod
    train(h) {
      const K = bag(), n = h.length, w = h[0], B = n * w, D = { T: h.map((v, i) => tower(K.C(v, i % 2 ? 4 : 2), { b: null })) };
      const D1 = { T: [tower(cl(D.T).flatMap(t => t.cs), { b: null }), tower(K.C(B, 5), { b: null })] }, D2 = cl(D1);
      D2.T[0].cs.forEach((c, i) => { if ((i + 1) % w === 0) c.l = String((i + 1) / w); }); D2.T[0].side = 'l'; D2.line = { j: B, i0: 0, i1: 1 };
      return { st: [{ say: `These are the small rods. Each one is ${Bb(w)} long.`, D }, { say: 'Put them end to end, next to the long rod.', D: D1 }, { say: `They match. Count the small rods: ${Bb(runOn(1, n))}. ${A(n)} small rods make 1 long rod.` + E0().end('The ends are level, so the lengths are the same.', `${Bb(n)} small rods make 1 long rod.`), D: D2 }],
      eq: done => `${E0().a(n, done)}${WD('small rods = 1 long rod')}` };
    },
    // the whole and its 2 parts
    whole(p, q) {
      const K = bag(), N = p + q, cs = K.C(p, 4).concat(K.C(q, 2)), D = { T: [tower(cl(cs).slice(0, p), { b: String(p) }), tower(cl(cs).slice(p), { b: String(q) })] };
      const D1 = { T: [tower(cl(cs), { b: null })] }, D2 = cl(D1); D2.T[0].b = String(N); D2.ring = { ids: D2.T[0].cs.map(c => c.id), c: 'b' }; D2.more = { t: 'whole', c: 'b' };
      return { st: [{ say: `Make the parts: ${Y(p)} and ${Y(q)}.`, D }, { say: 'Put the parts together. This is all of it.', D: D1 }, { say: `The whole is ${A(N)}. The parts are ${p} and ${q}.` + E0().end('The whole is all of the parts together.', `${Bb(p)} and ${Bb(q)} make ${Bb(N)}.`), D: D2 }],
      eq: done => `${WD('Parts')}${E0().g(p)}${WD('and')}${E0().g(q)}${WD('whole')}${E0().a(N, done)}` };
    },
    // 7 and 8: a double and 1 more
    near(a, claim) {
      const K = bag(), R = 2 * a + 1, D = { T: [tower(K.C(a, 4), { b: String(a) }), tower(K.C(a + 1, 2), { b: String(a + 1) })] }, D1 = cl(D); D1.line = { j: a, i0: 0, i1: 1 };
      const D2 = cl(D1); D2.ring = { ids: [D2.T[1].cs[a].id], c: 'g' }; D2.more = { t: '1 more', c: 'g', up: true }; D2.note = { t: `${a} + ${a} = ${2 * a}, and 1 more is ${R}`, c: 'k' };
      const yes = claim == null || claim === R;
      return { st: [{ say: `Make ${Y(a)} and ${Y(a + 1)}.`, D }, { say: `Look across: ${a} and ${a} are a double. ${a} + ${a} = ${Bb(2 * a)}.`, D: D1 },
        { say: (claim == null ? `There is 1 more, so ${A(`${a} + ${a + 1}`)} is a near double.` : `1 more is ${R}. Is it ${claim}? ${A(yes ? 'Yes' : 'No')}.`) + E0().end('A near double is a double and 1 more.', `Double ${Bb(a)} and 1 more is ${Bb(R)}.`), D: D2 }],
      eq: claim == null ? done => `${WD('Near double:')}${E0().a(`${a} + ${a + 1}`, done)}` : done => `${WD('Double')}${E0().g(a)}${WD('and 1 more is')}${E0().g(claim)}${E0().a(yes ? 'Yes' : 'No', done)}` };
    },
    // measure with cubes, or count them out; ask: { said } a claim to check
    measure(N, o) {
      const st = countPlan(N, false), L = st[st.length - 1], yes = o.said == null || o.said === N, u = o.unit;
      const D0 = cl(st[0].D); D0.T.forEach(t => t.cs.forEach(c => { delete c.l; delete c.lc; }));
      if (N <= 10) st.unshift({ say: o.make ? `Get ${Y(N)} cubes. Make a tower.` : 'Make a tower with the same number of cubes.', D: D0 });
      if (o.said != null) { L.say = `It is ${N} ${u}. Is it ${o.said}? ${A(yes ? 'Yes' : 'No')}.` + E0().end('The last number we say tells how many.', `It is ${Bb(N)} ${u}.`); }
      else L.say = L.say.replace(' cubes.', ` ${u}.`);
      return { st, eq: o.said != null ? done => `${WD('Is it')}${E0().g(o.said)}${WD(u + '?')}${E0().a(yes ? 'Yes' : 'No', done)}` : o.make ? done => `${WD('Make')}${E0().g(N)}${WD('Count:')}${E0().a(N, done)}` : done => `${WD('How many ' + u + '?')}${E0().a(N, done)}` };
    },
  };
  function extraProb(P, S0) {
    let t = String(P.text || '').replace(/Feedback[\s\S]*$/, '').replace(/MMake it.*?KKnow it/, ' ').replace(/\s+/g, ' ');
    const ttl = String(document.title || '').split(' · ')[0].trim(); if (ttl.length > 3) t = t.replace(new RegExp('((?:Do|it|Practice)\\s*)' + ttl.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')), '$1 ');
    const ans = (P.ans || []).map(Number).filter(Number.isFinite), has = v => ans.includes(v), lands = v => !ans.length || has(v);
    const h = S0.tw.map(x => x.length), n = h.length, one = n === 1 ? h[0] : 0, sum = h.reduce((a, b) => a + b, 0), all = [...h].sort((a, b) => a - b), same = h.every(v => v === h[0]);
    const X = EXTRA, yn = /yes ?(?:or )?no|true(?: or)? ?false|\bis \w+ right\b/i.test(t); let m;
    if (/\b(?:above|below|behind|in front|left or right|arrow|inch|inches|number line|clock)\b/i.test(t)) return null;
    const run = n >= 3 && all.every((v, i) => !i || v === all[i - 1] + 1);
    // order
    if (n >= 3 && n <= 5 && new Set(h).size === n && !(run && h.every((v, i) => v === all[i])) && /\border\b|in order|find the (?:tallest|longest)[^]*find the shortest/i.test(t + ' ' + ttl) && !/what could|letters? [A-Z]\?/i.test(t)) {
      m = t.match(/smallest|shortest|lightest|least|lowest|fewest|greatest|tallest|longest|heaviest|biggest|largest|most/i); if (!m && !/\border\b/i.test(t)) return null;
      const w = m ? m[0].toLowerCase() : 'smallest'; if (ans.length && !ans.every(v => h.includes(v))) return null;
      return X.order(h, /great|tall|long|heav|bigg|larg|most/.test(w), w);
    }
    // a count on or back with a gap
    if (run && all[0] >= 1 && !/\bpart\b|graph|diagram/i.test(t)) {
      const back = /count(?:s|ing)? back|backward|1 less|less each/i.test(t + ' ' + ttl) || /(?<!\d)(\d+), (\d+),/.test(t) && +RegExp.$1 > +RegExp.$2;
      const D0 = (t.match(/(?<!\d)(\d{1,2}), (\d{1,2}), (\d{1,2}), ?(?!\d| ?,)/) || []).slice(1).map(Number);
      if (D0.length === 3 && Math.abs(D0[1] - D0[0]) === 1 && D0[2] - D0[1] === D0[1] - D0[0] && !/, , |, \d+ \d/.test(t.slice(0, t.indexOf(D0[2] + ',') + 6).replace(/, $/, ''))) {      // "6, 7, 8,": the next number
        const d = D0[1] - D0[0], z = D0[2] + d; if (z >= 1 && z <= 20 && lands(z)) return X.stairs(D0.concat(z), [z]);
      }
      const seq = back && !/(?<!\d)(\d+), (\d+),/.test(t) ? [...all].reverse() : back && +(t.match(/(?<!\d)(\d+), (\d+),/) || [0, 9, 1])[1] > +(t.match(/(?<!\d)(\d+), (\d+),/) || [0, 9, 1])[2] ? [...all].reverse() : all;
      const tf = yn && /count/i.test(t), S = saidIn(t.replace(/from (\d+) to \d+|\bon to \d+/i, '$1').replace(/★/g, ' '), all);
      const gone = /missing (?:rod|tower)|tower is missing|which one\?/i.test(t) && P.ans && +P.ans.find(v => h.includes(+v));
      let miss = gone ? [gone] : seq.filter(v => ans.length && !tf ? has(v) && !(S.has(v) && !t.includes('??')) : !S.has(v));
      if (!miss.length && ans.length && !tf) miss = seq.filter(has);
      if (tf && !miss.length) return null;
      if (!miss.length || miss.length >= seq.length || seq.length > 11) return null;
      return X.stairs(seq, miss, tf);
    }
    // "1 more than __ is 5"
    if ((m = t.match(/\b1 (more|less) than (?:_+ )?is (\d+)/i))) { const R = +m[2], more = /more/i.test(m[1]), N = more ? R - 1 : R + 1; if (!lands(N) || N < 1 || N > 10 || !h.includes(N)) return null;
      const z = X.stairs(more ? [N, R] : [N, R], [N]); z.st[0].say = `Make ${Y(R)}. We do not know the number before it.`.replace('before it', more ? 'that is 1 less' : 'that is 1 more'); z.st[1].say = `${R} is 1 ${more ? 'more' : 'less'}, so ${more ? 'take 1 cube off' : 'put 1 cube on'}.`; z.st[2].say = `1 ${more ? 'more' : 'less'} than ${A(N)} is ${R}.` + TK.EQ.end(`${N} and ${R} are next to each other when we count.`, `1 ${more ? 'more' : 'less'} than ${Bb(N)} is ${Bb(R)}.`); z.eq = done => `${WD(`1 ${more ? 'more' : 'less'} than`)}${E0().a(N, done)}${WD('is')}${E0().g(R)}`; return z; }
    // times as many
    if (n === 2 && !same && h[1] && h[0] && (/times (?:as|the)|twice/i.test(t + ' ' + ttl) || /scaling/i.test(ttl))) {
      const B = Math.max(...h), s = Math.min(...h), k = B / s; if (B > 24 || k > 5 || !Number.isInteger(k)) return null;
      if ((m = t.match(/twice as many as (\d+) is (\d+)/i)) && +m[1] === s) return X.times(s, k, 'big', +m[2] === B ? null : +m[2]);
      if (/is(?: ?_+)? times as|how many times/i.test(t)) return lands(k) ? X.times(s, k, 'k') : null;
      if (new RegExp(`(?:\\b${k} times|${k === 2 ? 'twice' : '#'}|${['', '', 'two', 'three', 'four', 'five'][k]} times)`, 'i').test(t)) return lands(B) || lands(k) ? X.times(s, k, 'big') : null;
      return null;
    }
    if (n === 2 && same && (m = t.match(/(\d+)[^.]*\. [^.]*\b2 times as many/i)) && +m[1] === h[0] && h[0] <= 10) return X.times(h[0], 2, 'big');
    // matching 1 to 1
    if (n === 2 && /\b(?:can|could) each\b|\bfor each\b/i.test(t) && /match/i.test(t + ' ' + ttl)) { const d = Math.abs(h[0] - h[1]); return !ans.length || has(d) || has(h[0]) || has(h[1]) ? X.match(h) : null; }
    // halves
    if (n === 2 && /half|halves/i.test(t + ' ' + ttl) && sum <= 24) {
      if (same && /half of/i.test(t) && !/are the groups|circled/i.test(t)) return lands(sum) ? X.groups(h, 'halfof') : null;
      if (same && /which shows/i.test(t)) return X.groups(h, 'half');
      return yn || /halves\?/i.test(t) ? X.groups(h, 'half') : null;
    }
    // sharing, half of, ÷
    if ((m = t.match(/share (\d+) [^.]*?(?:between|into|among) (\d+)/i)) || (m = t.match(/shares? (\d+)[^.]*into (\d+) groups/i))) { const N = +m[1], g = +m[2]; if (yn) return n > 1 ? X.groups(h, 'yn') : null; return N <= 24 && g >= 2 && g <= 6 && N % g === 0 && lands(N / g) && (sum === N || one === N) ? X.share(N, g) : null; }
    if (one && one <= 20 && one % 2 === 0 && (new RegExp(`half of ${one}\\b`, 'i').test(t) || (new RegExp(`\\b${one}\\b`).test(t) && /half as (?:tall|long|many)/i.test(t)))) return lands(one / 2) ? X.share(one, 2, 'half') : null;
    if (one && one <= 24 && (m = t.match(/(?<!\d)(\d+) ÷ (\d+) =/)) && +m[1] === one && +m[2] >= 2 && +m[2] <= 6 && one % +m[2] === 0) return lands(one / +m[2]) ? X.share(one, +m[2]) : null;
    // doubles
    if (n === 2 && same && h[0] && ((m = t.match(/doubled to make (\d+)/i)) || (m = t.match(/same number in both boxes[^=]*= (\d+)/i))) && +m[1] === sum) return lands(h[0]) ? X.share(sum, 2, 'dbl') : null;
    if (one && (m = t.match(/\bdouble (\d+)/i)) && 2 * m[1] === one && +m[1] <= 10) { const a = +m[1]; return { st: addPlan(a, a), eq: done => `${WD('Double')}${E0().g(a)}${IS}${E0().a(2 * a, done)}` }; }
    if (one && /double the height/i.test(t) && (m = t.match(/\b(\d+) cm/)) && 2 * m[1] === one && +m[1] <= 10) { const a = +m[1]; return { st: addPlan(a, a), eq: done => `${WD('Double')}${E0().g(a)}${IS}${E0().a(2 * a, done)}` }; }
    if (n === 2 && h[1] === h[0] + 1 && /near double/i.test(t + ' ' + ttl) && /circle/i.test(t)) { m = t.match(/(\d+) is double (\d+) and 1 more/i); return X.near(h[0], m ? +m[1] : null); }
    // the same two
    if (n === 3 && /\bsame\b/i.test(t) && /\b2\b|two/i.test(t)) { const v = h.find((x, i) => h.indexOf(x) !== i); if (v && !same) return X.same(h, v, /height|tall|tower/i.test(t) ? 'height' : 'length'); }
    // equal groups
    if (n >= 2 && n <= 6 && /equal|same as/i.test(t) && !/[<>]/.test(t)) {
      if (/\bis (\d+) the same as (\d+)\?|equal means/i.test(t) || /draw a picture to show/i.test(t)) return X.groups(h, 'yn');
      if (/(\d+) equal groups of (\d+)/i.test(t)) { const a = +RegExp.$1, b = +RegExp.$2; return /true|yes/i.test(t) || (n === a && h[0] === b) ? X.groups(h, /true|yes/i.test(t) ? 'yn' : 'count', [a, b]) : null; }
      if (/equal groups of/i.test(t)) return same && (!ans.length || (has(n) && has(h[0]))) ? X.groups(h, 'count') : null;
      if (/shared equally|are (?:the groups|they) equal|not equal|which picture shows|says it is equal/i.test(t)) return X.groups(h, 'yn');
    }
    // the mean
    if (n >= 2 && n <= 5 && /\bmean\b/i.test(t) && sum % n === 0 && !same) return lands(sum / n) && h.every(v => new RegExp(`(?<!\\d)${v}(?!\\d)`).test(t)) ? X.mean(h) : null;
    // small rods
    if (n >= 2 && n <= 8 && same && h[0] <= 3 && /rods?\b/i.test(t) && /count|draw|match/i.test(t)) return lands(n) ? X.train(h) : null;
    // a ten and some more
    if (n === 2 && h[0] === 10 && h[1] >= 1 && h[1] <= 10 && new RegExp(`(?<!\\d)${sum}(?!\\d)`).test(t) && /build|show|colou?r|has 10|match/i.test(t)) return X.ten(sum);
    if (one >= 20 && one % 10 === 0 && one <= 50 && /tens?\b/i.test(t) && lands(one)) { const k = one / 10, st = countPlan(one, true), L = st[1]; st.unshift({ say: `Each red tower is ${Bb('1 ten')}.`, D: cl(st[0].D) }); st[1].say = `Count the towers: ${Bb(runOn(1, k))}. That is ${k} tens.`; st[1].D.note = { t: `${k} tens`, c: 'k' }; L.D.note = { t: Array.from({ length: k }, (_, i) => (i + 1) * 10).join(', '), c: 'k' };
      return { st, eq: done => `${E0().a(k, done)}${WD('tens')}${IS}${E0().a(one, done)}` }; }
    if (n === 2 && /<, > or =/.test(t) && !/kg|graph/.test(t)) return ans.length && !ans.some(v => h.includes(v)) ? null : { kind: 'cmp', h, Q: { kind: 'sign', pair: h[0] >= h[1] ? [0, 1] : [1, 0], fam: 'number' } };
    if (n === 2 && h[0] && h[1] && !yn && !/match|double|build/i.test(t) && /\bcompare the|\b(?:tall|long|short)\b/i.test(t)) {
      if (same) return X.groups(h, 'yn');
      return { kind: 'cmp', h, Q: { kind: 'word', pair: h[0] >= h[1] ? [0, 1] : [1, 0], fam: /tall|height|tower/i.test(t) ? 'height' : /long|length|ribbon/i.test(t) ? 'length' : 'count', subj: h[0] >= h[1] ? 0 : 1, names: null } };
    }
    // a missing part: "18 and __ make 20"
    if ((m = t.match(/\band (\d{1,2}) make (\d{1,2})/i)) && !/(?<!\d)\d{1,2} and \d/.test(t) && +m[1] < +m[2] && +m[2] <= 20 && lands(m[2] - m[1])) return X.miss(+m[1], +m[2]);
    if ((m = t.match(/(?<!\d)(\d{1,2}) and (?:_+ )?make (\d{1,2})/i)) || (m = t.match(/(?<!\d)(\d{1,2}) \+ (?:_+ )?= (\d{1,2})(?!\d)/))) { const a = +m[1], w = +m[2]; if (a >= 1 && a < w && w <= 20 && (h.includes(a) || h.includes(w) || h.includes(w - a))) return lands(w - a) ? X.miss(a, w) : null; }
    // parts and whole
    if (one && /\bwhole\b/i.test(t)) { let best = null; for (let p = 1; p < one && !best; p++) { const S = [one, p, one - p]; [[0, 1, 2], [1, 0, 2], [1, 2, 0]].forEach(o => { if (new RegExp(`(?<!\\d)${o.map(i => S[i]).join('')}(?!\\d)`).test(t)) best = [p, one - p]; }); } return best && one <= 20 && lands(one) ? X.whole(...best) : null; }
    if ((m = t.match(/(\d+) cubes and (\d+) cubes\. how many/i)) && +m[1] + +m[2] === sum) return { st: addPlan(+m[1], +m[2]), eq: done => `${E0().g(+m[1])}${E0().op('+')}${E0().g(+m[2])}${IS}${E0().a(sum, done)}` };
    // add the two towers: "How many animals in all?", a sum written in a column
    if (n === 2 && h[0] && h[1] && sum <= 20 && (h[0] <= 10 || h[0] % 10 === 0) && h[1] <= 10 && (/in all|\+ = ?$|2 colou?rs|write the whole/i.test(t) || (/column/i.test(ttl) && /\+/.test(t) && !/missing/i.test(t)))) return lands(sum) ? { st: addPlan(h[0], h[1]), eq: done => `${E0().g(h[0])}${E0().op('+')}${E0().g(h[1])}${IS}${E0().a(sum, done)}` } : null;
    if (n === 2 && (/colou?r 2 parts/i.test(t) || (/column/i.test(ttl) && /missing/i.test(t))) && new RegExp(`(?<!\\d)\\d?${sum}(?!\\d)`).test(t)) return X.miss(h[0], sum);
    // "Hamad has 12. Hamad has 4 more than Khawla. How many does Khawla have?"
    if ((m = t.match(/has (\d+)\b[^.]*\. [^.]*?has (\d+) more than/i)) && +m[1] > +m[2] && +m[1] <= 20) { const a = +m[1], b = +m[2]; return lands(a - b) ? { st: takePlan(a, b), eq: done => `${E0().g(a)}${E0().op('-')}${E0().g(b)}${IS}${E0().a(a - b, done)}` } : null; }
    // 9/10 − 3/10: each cube is 1 tenth
    if (n === 2 && h[0] > h[1] && h[1] && /fraction/i.test(ttl) && (m = t.match(/(\d+)\/(\d+)[^]*?(\d+)\/(\d+)/) || t.match(/\?(\d)(\d{1,2})−(\d)(\d{1,2})=/)) && m[2] === m[4] && +m[1] === h[0] && +m[3] === h[1]) {
      const d = h[0] - h[1], q = m[2], st = cmpPlan(h, { kind: 'diff', pair: [0, 1] }); st[0].say = `Each cube is ${Bb('1/' + q)}. Make ${Y(h[0] + '/' + q)} and ${Y(h[1] + '/' + q)}.`;
      st[2].say = `The blue tower has ${d} more. ${h[0]}/${q} − ${h[1]}/${q} = ${A(d + '/' + q)}.` + E0().end(`The cubes are the same size, so take away the tops: ${h[0]} − ${h[1]} = ${d}.`, `${Bb(h[0])} take away ${Bb(h[1])} is ${Bb(d)}.`);
      return { st, eq: done => `${E0().g(h[0] + '/' + q)}${E0().op('-')}${E0().g(h[1] + '/' + q)}${IS}${E0().a(d + '/' + q, done)}` };
    }
    // measure and count
    if (one >= 1 && one <= 20 && !/\b(?:which|greatest|greater|heavier|lighter|taller|longer than|all the|as A|A holds)\b|[×÷]/i.test(t)) {
      const vol = /volume|cm³/i.test(t), u = one === 1 ? 'cube' : vol ? 'cubes' : /long|length/i.test(t) ? 'cubes long' : /tall/i.test(t) ? 'cubes tall' : 'cubes';
      if ((m = t.match(/says?:? .*?(\d+)(?: cubes)? long/i)) && yn) return X.measure(one, { said: +m[1], unit: 'cubes long' });
      if ((m = t.match(/draw (?:a |the )?(?:line |ribbon |stick |solid )?(?:with a volume of )?(\d+) (?:unit )?cubes/i)) && +m[1] === one) return X.measure(one, { make: 1, unit: 'cubes' });
      if (/how (?:tall|long|many)|find the (?:length|volume)|write the volume|each cube is 1 cm/i.test(t) && /cube|cm³/i.test(t)) return lands(one) ? X.measure(one, { unit: u }) : null;
    }
    return null;
  }
  /* ---------------- more kinds of problems (Tim, 22 Dec: every Best tool works through its own problems). Read after readProb
     says no: { kind, st, eq } or null. The numbers come from the set-up and the words; each plan must land on the answer.
       order   3 or 4 towers put in order         stairs  count on / back, the missing tower      groups  k equal groups of v, some left
       equal   are the groups equal / halves / one for each?          same2   the 2 towers that match    names  tall / short, long / short
       times   how many times as long, k times as many                split   half of N, N ÷ k           joined  k groups of v = ?
       rods    small rods that match a long rod   whole   parts and whole    fill   15 and __ make 20    mean, two unknowns, block diagram */
  function moreProb(P, S0) {
    const SM = window.AwsajSM; if (!SM) return null;
    const I = SM.info(P), q = I.low, h = S0.tw.map(x => x.length), n = h.length, E = TK.EQ, W = x => `<span class="eq-w">${x}</span>`, is = '<span class="eq-op">=</span>', K = bag();
    const Aa = I.exact ? SM.lower(I.answer) : '', first = Aa.split(/[.(:;]/)[0], nums = TK.numsIn(first), hit = v => SM.agrees(I, v), top = Math.max(...h), low = Math.min(...h), sum = h.reduce((a, b) => a + b, 0), flat = h.every(v => v === h[0]), cm = /\d ?cm\b/.test(q) ? ' cm' : '';
    const no = /^\W*(no|false|unequal)\b/.test(Aa), yes = /^\W*(yes|true|equal)\b/.test(Aa), claim = /\bsays\b|true or false|\btrue ?false\b|is .* right/.test(q), and = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
    const make = (o) => ({ T: h.map((v, i) => tower(K.C(v, i % 8), Object.assign({ b: String(v) }, o && o(i)))) }), out = (kind, eq, st) => ({ kind, eq, st }), fin = (w, e) => E.end(w, e);
    const plan2 = (D, f) => { const x = cl(D); delete x.from; f(x); return x; };
    if (!h.length || h.some(v => v > 30) || !sum) return null;

    /* a missing part: 15 and __ make 20 */
    { const m = q.match(/(?:^|\s)(\d{1,2}) and (?:_+ )?make (\d{1,2})\b/), r = m || q.match(/\band (\d{1,2}) make (\d{1,2})\b/); if (r) { const p = +r[1], w = +r[2], d = w - p; if (d < 1 || w > 30 || w % 10 || !hit(d)) return null;
      const T = tensOf(K, w, 0), all = T.flatMap(t => t.cs), D = { T: cl(T) }; all.forEach(c => { c.b = 0; }); T.forEach(t => { t.t = null; }); D.T = cl(T); D.T.forEach(t => { t.cs = t.cs.filter(c => all.findIndex(x => x.id === c.id) < p); t.b = String(t.cs.length); });
      const D1 = { T: cl(T), from: {} }; let k = 0; D1.T.forEach(t => { t.b = '10'; t.cs.forEach(c => { if (all.findIndex(x => x.id === c.id) >= p) { k++; c.b = 2; c.l = String(k); if (k === d) c.lc = 'b'; if (d < 11) D1.from[c.id] = '@above'; } }); });
      return out('fill', dn => `${m ? E.g(p) + W('and') + E.a(d, dn) : E.a(d, dn) + W('and') + E.g(p)}${W('make')}${E.g(w)}`, [{ say: `Make ${Y(p)}. We need ${Y(w)}: ${w / 10} full towers of 10.`, D }, { say: `Fill the towers to 10. Count the new cubes: ${Bb(runOn(1, d))}.`, D: D1 }, { say: `${m ? `${p} and ${A(d)}` : `${A(d)} and ${p}`} make ${w}.` + fin(`${p} + ${d} = ${w}.`, `${Bb(p)} and ${Bb(d)} make ${Bb(w)}.`), D: plan2(D1, x => { x.ring = null; x.note = { t: `${p} + ${d} = ${w}`, c: 'b' }; }) }]); } }

    /* the mean: move cubes until every tower is the same */
    if (/\bmean of\b/.test(q) && n >= 2 && n <= 5) { if (sum % n) return null; const v = sum / n; if (!hit(v)) return null; const D = make(), D1 = cl(D), sp = []; D1.T.forEach(t => { while (t.cs.length > v) sp.push(t.cs.pop()); }); D1.T.forEach(t => { while (t.cs.length < v) t.cs.push(sp.shift()); t.b = null; });
      return out('mean', dn => W('Mean of') + h.map(x => E.g(x)).join(W(',')) + is + E.a(v, dn), [{ say: `Make a tower for each number: ${h.map(Y).join(', ')}. That is ${sum} cubes.`, D }, { say: 'Move cubes from the tall towers to the short towers. Make them all the same.', D: D1 }, { say: `Each tower has ${A(v)}. ${sum} ÷ ${n} = ${A(v)}, so the mean is ${A(v)}.` + fin('The mean shares the total equally.', `Add. Then ${Bb('share equally')}.`), D: plan2(D1, x => { x.T.forEach(t => { t.b = String(v); }); x.line = { j: v, i0: 0, i1: n - 1 }; }) }]); }

    /* two unknowns: a + b = 30, a is 4 more than b */
    { const m = q.match(/([a-z]) \+ ([a-z]) = (\d+)\. ([a-z]) is (\d+) (more|less) than ([a-z])/); if (m && n === 2) { const t = +m[3], d = +m[5], s = (t - d) / 2, b = s + d, big = m[6] === 'more' ? m[4] : m[7], sm = big === m[4] ? m[7] : m[4]; if (top !== b || low !== s || !hit([t - d, s, b])) return null;
      const D = { T: [tower(K.C(b, 0), { b: big }), tower(K.C(s, 1), { b: sm })], line: { j: s, i0: 1, i1: 0 } }; D.ring = { ids: D.T[0].cs.slice(s).map(c => c.id), c: 'g' }; D.more = { t: `${d} more`, c: 'g', up: true }; const D1 = plan2(D, x => { x.T[0].cs = x.T[0].cs.slice(0, s); x.ring = x.more = null; x.note = { t: `${t} − ${d} = ${t - d}` }; }), D2 = plan2(D1, x => { x.note = null; x.T[1].b = `${sm} = ${s}`; });
      return out('two', dn => `${E.g(m[1])}${E.op('+')}${E.g(m[2])}${is}${E.g(t)}${dn ? W(`${big} = ${b}, ${sm} = ${s}`) : ''}`, [{ say: `${big} and ${sm} make ${Y(t)}. ${big} has ${Y(d)} more than ${sm}.`, D }, { say: `Take the extra ${d} away: ${t} − ${d} = ${Bb(t - d)}. Now the towers are the same.`, D: D1 }, { say: `2 equal towers: ${t - d} ÷ 2 = ${A(s)}. So ${sm} = ${A(s)}.`, D: D2 }, { say: `Put the ${d} back: ${s} + ${d} = ${A(b)}. So ${big} = ${A(b)}.` + fin(`With the extra ${d} gone, the 2 towers are the same height. So we can halve.`, `Take off the extra. ${Bb('Halve')}. Put it back.`), D: plan2(D, x => { x.T[0].b = `${big} = ${b}`; x.T[1].b = `${sm} = ${s}`; }) }]); } }

    /* k times as long / as many, twice, double */
    { const tw = /times as (?:long|many|tall|much)|\btwice\b|is double the/.test(q); if (tw && n === 2 && low > 0 && top % low === 0 && top > low && top <= 20) { const i = h[0] > h[1] ? 0 : 1, k = top / low, asksK = /is (?:_+ )?times as|is double the/.test(q), saysNo = no && claim; if (!asksK && !hit(top) || asksK && I.exact && !/double/.test(q) && !hit(k)) return null; if (claim && !no) return null; const cN = claim ? +(q.match(/ is (\d+)/) || [])[1] : 0; if (saysNo && (!cN || cN === top)) return null;
      const D = asksK ? make() : { T: h.map((v, j) => tower(K.C(j === i ? low : v, j === i ? 0 : 1), { b: j === i ? '?' : String(v) })) }, full = { T: h.map((v, j) => tower(Array.from({ length: v }, (_, c) => ({ id: j === i && c < low && !asksK ? D.T[j].cs[c].id : asksK ? D.T[j].cs[c].id : j !== i ? D.T[j].cs[c].id : 'x' + c, b: j === i ? (Math.floor(c / low) % 2 ? 4 : 0) : 1, s: '' })), { b: asksK || j !== i ? String(v) : null })) }; if (!asksK && top - low < 13) { full.from = {}; full.T[i].cs.slice(low).forEach(c => { full.from[c.id] = '@above'; }); } full.T[i].cs.forEach((c, j) => { if ((j + 1) % low === 0) c.l = String((j + 1) / low); });
      return out('times', dn => asksK ? E.g(top) + is + E.a(k, dn) + E.op('×') + E.g(low) : E.g(k) + E.op('×') + E.g(low) + is + E.a(top, dn), [{ say: asksK ? `The long one is ${Y(top)}. The short one is ${Y(low)}.` : `Start with ${Y(low)}. We need ${Y(k + (k === 2 && /twice/.test(q) ? ' times (twice)' : ' times'))} as many.`, D }, { say: asksK ? `Cut the long tower into parts of ${low}. Count the parts: ${Bb(runOn(1, k))}.` : `Make ${k} parts of ${low}.`, D: full }, { say: `${asksK ? `${top} = ${A(k)} × ${low}. It is ${A(k === 2 && /double/.test(q) ? 'double' : k + ' times')} as long.` : `${k} × ${low} = ${A(top)}.`}${saysNo ? ` ${A('No')}, it is not ${cN}.` : ''}` + fin(saysNo ? 'Times means equal parts, not add.' : `Each part is ${low}.`, `${Bb(k + ' parts')} of ${low} is ${top}.`), D: plan2(full, x => { x.T[i].b = String(top); x.more = null; x.note = { t: `${k} × ${low} = ${top}`, c: 'b' }; }) }]); } }

    /* small rods that match a long rod */
    if (/\brods?\b/.test(q) && /match/.test(q) && flat && !/circle the rod/.test(q)) { const v = h[0], k = n === 1 ? v : n, u = n === 1 ? 1 : v, tot = k * u; if (!hit(k) || tot > 12 || k < 2) return null; const nm = u === 1 ? 'small' : 'red', D = { T: [tower(K.C(tot, /purple/.test(q + Aa) ? 5 : /brown/.test(q + Aa) ? 7 : 2), { b: 'long' }), tower([], { b: nm })] }, D1 = cl(D); D1.from = {}; for (let i = 0; i < k; i++) K.C(u, u === 1 ? 4 : i % 2 ? 6 : 1).forEach((c, j) => { D1.T[1].cs.push(c); D1.from[c.id] = '@above'; if (j === u - 1) c.l = String(i + 1); });
      return out('rods', dn => E.a(k, dn) + W(`${nm} rods match 1 long rod`), [{ say: 'Look at the long rod. Start the short rods level with it.', D }, { say: `Put ${nm} rods end to end. No gaps. Count: ${Bb(runOn(1, k))}.`, D: D1 }, { say: `The ends are level. ${A(k)} ${nm} rods are as long as 1 long rod.` + fin('Same start, same end: the same length.', `${Bb(k + ' ' + nm)} rods match the long rod.`), D: plan2(D1, x => { x.line = { j: tot, i0: 0, i1: 1 }; }) }]); }

    /* put them in order */
    if (/\border\b|in order|start with the|longest to shortest|shortest to longest|smallest first|greatest first/.test(q) && n >= 3 && n <= 4 && new Set(h).size === n && !claim && !/missing|could|between/.test(q)) {
      const dn = /start with the (?:greatest|tallest|longest)|longest to shortest|greatest first|greatest to|tallest to/.test(q), ix = h.map((_, i) => i).sort((a, b) => dn ? h[b] - h[a] : h[a] - h[b]), v = ix.map(i => h[i]), len = /long|short|tall|height|length|ribbon|line|bar/.test(q), let1 = 'abcd', lt = /letters|\ba\d? ?\d* ?cm|abc\b/.test(q) || /^\W*[a-d], [a-d]/.test(Aa) || (!I.exact && /\bthen [a-d]\b/.test(SM.lower(I.how.join(' ')))), L = ix.map(i => let1[i].toUpperCase());
      if (I.exact) { const t = lt ? (Aa.match(/\b[a-d]\b/g) || []).join() : nums.join(); if (!lt && /longest|tallest|shortest/.test(q) && !nums.length) { /* colors on the slide: the towers go in order */ } else if (t !== (lt ? L.join().toLowerCase() : v.join())) return null; } else if (lt) { const m = SM.lower(I.how.join(' ')).match(/then ([a-d])\W*$/); if (m && m[1] !== L[n - 1].toLowerCase()) return null; }
      const D = make(i => ({ t: lt ? { t: let1[i].toUpperCase(), c: 'k' } : null })), D1 = plan2(D, x => { x.ring = { ids: (x.T[ix[0]].cs.length ? x.T[ix[0]].cs : []).map(c => c.id), c: 'b' }; }), D2 = plan2(D, x => { x.T = ix.map(i => x.T[i]); }), w1 = dn ? (len ? 'longest' : 'greatest') : (len ? 'shortest' : 'smallest'), w2 = dn ? (len ? 'shortest' : 'smallest') : (len ? 'longest' : 'greatest'), nm = i => lt ? L[i] : v[i] + cm, tall = t => /tall|height|tower/.test(q) ? t.replace('longest', 'tallest') : t;
      return out('order', d => v.map((x, i) => E.a(lt ? L[i] : x, d)).join(W(',')), [{ say: `Make a tower for each one: ${h.map((x, i) => (lt ? let1[i].toUpperCase() + ' ' : '') + Y(x)).join(', ')}.`, D }, { say: `The ${tall(w1)} goes first: ${A(nm(0))}.`, D: D1 }, { say: `Then the next one. The ${tall(w2)} is last: ${ix.map((_, i) => A(nm(i))).join(', ')}.` + fin(`Each tower is ${dn ? 'shorter' : 'taller'} than the one before.`, `${Bb(tall(w1).replace(/^./, c => c.toUpperCase()))} first, ${Bb(tall(w2))} last.`), D: D2 }]);
    }

    /* stairs: count on, count back, the missing tower */
    { const so = h.slice().sort((a, b) => a - b), step = n >= 3 && so.every((v, i) => !i || v === so[i - 1] + 1); if (step && !/how many squares|greater than|between green/.test(q)) {
      let miss = null, m; const list = [...q.matchAll(/(\d+)(?=\s*,)|(?<=,\s*)(\d+)/g)].map(x => +x[0]), dn = /back|1 less/.test(q) || (list.length > 1 ? list[1] < list[0] : !!(m = q.match(/(?:^|\s)(\d)(\d)\d*\s*$/)) && +m[2] < +m[1]), cN = claim ? list : null;
      if (claim) { const gone = so.filter(v => !list.includes(v)); if (!no || gone.length !== 1) return null; miss = gone; }
      else if ((m = q.match(/(\d*)\s*\?\?+\s*(\d*)/))) miss = so.filter(v => m[1].endsWith(String(v - 1)) && (!m[2] || m[2].startsWith(String(v + 1)) || I.exact));
      else if (I.exact) miss = so.filter(v => nums.includes(v));
      else if (list.length || /track/.test(q)) { const g = list.length ? list : (q.match(/\d+/g) || []).map(Number); miss = so.filter(v => !g.includes(v)); }
      if (miss && miss.length && miss.length < n && miss.every(v => hit(v))) { let win = so; if (n > 6) { const a = Math.max(so[0], miss[0] - 2), b = Math.min(so[n - 1], miss[miss.length - 1] + 2); win = so.filter(v => v >= a && v <= b); } if (win.length > 7) return null; const seq = dn ? win.slice().reverse() : win, ms = seq.filter(v => miss.includes(v));
        const D = { T: seq.map(v => ms.includes(v) ? tower([], { b: '?' }) : tower(K.C(v, 0), { b: String(v) })) }, D2 = plan2(D, x => { seq.forEach((v, i) => { if (ms.includes(v)) { x.T[i] = tower(K.C(v, 2), { b: String(v), t: { t: String(v), c: 'b' } }); } }); }), kn = seq.filter(v => !ms.includes(v)), D1 = plan2(D, x => { const i = seq.findIndex((v, j) => j && !ms.includes(v) && !ms.includes(seq[j - 1])); if (i > 0) { const b = dn ? i - 1 : i; x.ring = { ids: [x.T[b].cs[x.T[b].cs.length - 1].id], c: 'g', dash: true }; x.line = { j: Math.min(seq[i], seq[i - 1]), i0: i - 1, i1: i }; } });
        if (kn.length < 1) return null; const each = dn ? '1 cube less' : '1 more cube', who = claim ? (I.text.match(/([A-Z][a-z]+) counts/) || I.text.match(/([A-Z][a-z]+)/) || [])[1] : '';
        return out('stairs', d => seq.map(v => ms.includes(v) ? E.a(v, d) : E.g(v)).join(W(',')), [{ say: `Read the numbers we ${claim ? 'hear' : 'know'}: ${kn.map(Y).join(', ')}.`, D }, { say: `Look at the towers. Each tower has ${each}.`, D: D1 }, { say: (claim ? `${who} missed ${A(ms[0])}. Circle ${A('False')}. Count: ${seq.join(', ')}.` : `Count ${dn ? 'back' : 'on'}: ${seq.map(v => ms.includes(v) ? A(v) : v).join(', ')}.`) + fin(dn ? 'Counting back is 1 less each time.' : 'Counting on is 1 more each time.', `${Bb(seq.slice(0, 5).join(', '))}${seq.length > 5 ? ' ...' : '.'}`), D: D2 }]); } } }

    /* "1 more than __ is 5", the next tower */
    { let m; if ((m = q.match(/(?:^|\s)1 more than (?:_+ )?is (\d+)/)) && top === +m[1] && hit(top - 1)) { const st = shiftPlan(top, 1, false); st[0].say = `${Y(top)} is 1 more than our number. ` + st[0].say; return out('shift', dn => W('1 more than') + E.a(top - 1, dn) + W('is') + E.g(top), st); }
      if (/(?:^|\s)1 more\b/.test(q + ' ' + Aa) && n === 2 && h[1] === h[0] + 1 && nums.length) { const N = nums[0] === top + 1 ? top : nums[0] === top ? h[0] : null; if (N) return out('shift', dn => W('1 more than') + E.g(N) + is + E.a(N + 1, dn), shiftPlan(N, 1, true)); }
      if (/comes? next|comes after/.test(q) && n === 2 && h[0] === 10 && nums[0] === sum + 1) return out('shift', dn => W('After') + E.g(sum) + W('comes') + E.a(sum + 1, dn), shiftPlan(sum, 1, true)); }

    /* the 2 that match; tall and short */
    if (n === 3 && new Set(h).size === 2 && /\b2 (?:\w+ )?(?:towers|rods|ribbons).*(?:same|equal)/.test(q)) { const odd = h.findIndex((v, i) => h.filter(x => x === v).length === 1), pr = [0, 1, 2].filter(i => i !== odd), D = make(), len = /long|length|ribbon|rod/.test(q), w = len ? 'length' : 'height';
      return out('same', dn => W('The same') + is + E.a(`${h[pr[0]]} and ${h[pr[1]]}`, dn), [{ say: `Line up the bottoms. Count: ${h.map(Y).join(', ')}.`, D }, { say: 'Look across the top of the first tower. Which one stops at the same line?', D: plan2(D, x => { x.line = { j: h[pr[0]], i0: 0, i1: 2 }; }) }, { say: `${A(h[pr[0]])} and ${A(h[pr[1]])} are the same. The tower of ${h[odd]} is ${h[odd] > h[pr[0]] ? (len ? 'longer' : 'taller') : 'shorter'}.` + fin('The tops stop at the same line.', `They are ${Bb('the same ' + w)}.`), D: plan2(D, x => { x.line = { j: h[pr[0]], i0: 0, i1: 2 }; x.T[odd].dim = true; pr.forEach(i => { x.T[i].t = { t: 'same', c: 'b' }; }); }) }]); }
    if (n === 2 && flat && /compare the 2/.test(q) && /same/.test(Aa)) { const w = /ribbon|length/.test(q) ? 'length' : 'height', D = make(); return out('same', dn => E.a(`the same ${w}`, dn), [{ say: `Line up the bottoms. Count: ${h.map(Y).join(' and ')}.`, D }, { say: `Look across the tops. They are level. Both are ${A('the same ' + w)}.` + fin('No tower has extra cubes.', `They are ${Bb('the same ' + w)}.`), D: plan2(D, x => { x.line = { j: h[0], i0: 0, i1: 1 }; }) }]); }
    { const long = /\blong\b/.test(q) && /\bshort\b/.test(q), tall = /\btall\b/.test(q) && /\bshort\b/.test(q), sup = /tallest/.test(q) && /shortest/.test(q); if ((long || tall || sup) && n >= 2 && n <= 3 && top !== low && !/taller than|circle|sort/.test(q)) { const a = h.indexOf(top), b = h.indexOf(low), wa = sup ? 'tallest' : long ? 'long' : 'tall', wb = sup ? 'shortest' : 'short', D = make(() => ({ b: null })), D1 = plan2(D, x => { x.line = { j: low, i0: 0, i1: n - 1 }; });
      return out('names', dn => W(wa + ' and ' + wb), [{ say: 'Line up the bottoms. Then look at the tops.', D }, { say: `This one goes ${sup ? 'the ' : ''}${long ? 'further' : sup ? 'highest' : 'higher'}: it is ${sup ? 'the ' : ''}${A(wa)}.`, D: plan2(D1, x => { x.T[a].t = { t: wa, c: 'b' }; }) }, { say: `This one stops first: it is ${sup ? 'the ' : ''}${A(wb)}.` + fin('We compare from the same start.', sup ? `The ${Bb('tallest')} and the ${Bb('shortest')}.` : `One is ${Bb(wa)}. One is ${Bb(wb)}.`), D: plan2(D1, x => { x.T[a].t = { t: wa, c: 'b' }; x.T[b].t = { t: wb, c: 'b' }; }) }]); } }

    /* one for each */
    if (n === 2 && /can each|for each|can the .* each/.test(q) && low > 0) { const [p, r] = h, ok = r >= p, dw = /draw 1 (\w+) for each (\w+)/.exec(q); if (dw ? !hit(p) || p !== r : I.exact ? !(ok ? yes : no) : false) return null; const m = q.match(/can each (\w+) (?:have|sit)(?: an? (\w+))?/) || q.match(/is there a (\w+) for each (\w+)/), who = dw ? dw[2] : /is there/.test(q) ? m && m[2] : m && m[1], what = dw ? dw[1] : /is there/.test(q) ? m && m[1] : (m && m[2]) || 'seat'; if (!who) return null; const D = make(), d = Math.abs(p - r);
      const pw = x => `${x} ${x === 1 ? what : /y$/.test(what) ? what.slice(0, -1) + 'ies' : what + 's'}`, wp = x => `${x} ${x === 1 ? who : who === 'child' ? 'children' : who + 's'}`, D1 = plan2(D, x => { x.line = { j: low, i0: 0, i1: 1 }; }), D2 = plan2(D1, x => { if (d) { const t = r > p ? 1 : 0; x.ring = { ids: x.T[t].cs.slice(low).map(c => c.id), c: ok ? 'g' : 'r' }; x.more = { t: `${d} left`, c: ok ? 'g' : 'r', up: true }; } });
      return out('each', dn => dw ? E.g(p) + W(`${who}s:`) + E.a(pw(p), dn) : W(`1 ${what} for each ${who}?`) + E.a(ok ? 'Yes' : 'No', dn), [{ say: `Blue is ${Y(wp(p))}. Red is ${dw ? 'the ' + what + 's we need' : Y(pw(r))}.`, D: dw ? plan2(D, x => { x.T[1] = tower([], { b: '?' }); }) : D }, { say: `Match them: 1 ${what} for 1 ${who}, then the next.`, D: D1 }, { say: dw ? `${wp(p)} need ${A(pw(p))}.` + fin('Each one has a partner.', `${Bb('One')} for ${Bb('each')} ${who}.`) : `${ok ? (d ? `Each ${who} has one. ${pw(d)} left over.` : 'Every cube has a partner.') : `${wp(d)} ${d === 1 ? 'has' : 'have'} no ${what}.`} ${A(ok ? 'Yes' : 'No')}.` + fin(ok ? `There are enough: ${r} for ${p}.` : `${r} is less than ${p}.`, ok ? `${Bb('Yes')}, one for each.` : `${Bb('No')}, not enough.`), D: D2 }]); }

    /* equal groups? halves? shared equally? */
    if (n >= 2 && n <= 5 && low > 0 && (/\bequal(?:ly)?\b|\bhalf\b|\bhalves\b/.test(q)) && (yes || no || !I.exact) && /yes ?no|true ?false|equal or unequal|are they equal/.test(q) && !/ of (?:_+ )?$|equal parts|=/.test(q)) {
      const says = /not equal/.test(q) && claim, ok = says ? !flat : flat; if (I.exact ? ok !== yes : !flat && !/no\b|not/.test(SM.lower(I.how.join(' ')))) return null; const half = /half|halves/.test(q); if (half && n !== 2) return null; const w = /true ?false/.test(q) ? (ok ? 'True' : 'False') : /equal or unequal/.test(q) ? (ok ? 'Equal' : 'Unequal') : ok ? 'Yes' : 'No';
      const cnt0 = {}; h.forEach(v => { cnt0[v] = (cnt0[v] || 0) + 1; }); const oddI = n > 2 && !flat ? h.findIndex(v => cnt0[v] === 1) : -1, D = make(), D1 = plan2(D, x => { x.line = { j: low, i0: 0, i1: n - 1 }; }), D2 = plan2(D1, x => { if (oddI >= 0) { x.T[oddI].t = { t: 'not the same', c: 'r' }; } });
      return out('equal', dn => W(half ? 'Halves?' : 'Equal groups?') + E.a(w, dn), [{ say: `Count each group: ${h.map(Y).join(', ')}.`, D }, { say: 'Line them up. Look across the tops.', D: D1 }, { say: `${flat ? `Each group has ${h[0]}. The groups ${A('are equal')}.` : `${and([...new Set(h)].map(String))} are not the same. The groups ${A('are not equal')}.`} Circle ${A(w)}.` + fin(half ? 'Halves are 2 equal groups.' : 'Equal groups have the same number.', flat ? (half ? `${Bb(h[0])} is half of ${Bb(sum)}.` : `${Bb(n)} equal groups of ${Bb(h[0])}.`) : `${Bb('Not the same')}, so not equal.`), D: D2 }]); }
    if (n === 2 && flat && /each group is half of/.test(q) && hit(sum)) { const D = make(); return out('equal', dn => E.g(h[0]) + W('is half of') + E.a(sum, dn), [{ say: `The groups are equal: ${Y(h[0])} and ${Y(h[1])}.`, D }, { say: `Put them together. Count them all: ${Bb(sum)}.`, D: plan2(D, x => { x.T[0].cs.push(...x.T[1].cs); x.T = [x.T[0]]; x.T[0].b = String(sum); }) }, { say: `Each group is half of ${A(sum)}.` + fin(`${h[0]} + ${h[0]} = ${sum}.`, `${Bb(h[0])} is half of ${Bb(sum)}.`), D }]); }

    /* k groups of v (and some left over): how many groups? */
    { const k = h.filter(v => v === h[0]).length, left = n > k ? h[n - 1] : 0, v = h[0], ask = /equal groups of|count the (?:cookies|teams|towers)|how many cookies|find what is left|groups of \d|draw \d dots on each/.test(q); if (ask && k >= 2 && k + (left ? 1 : 0) === n && left < v && !claim && !/which|circle/.test(q)) { if (!hit(k) || (/equal groups of/.test(q) && !hit(v))) return null; const D = make(), D1 = plan2(D, x => { x.T.slice(0, k).forEach((t, i) => { t.t = { t: String(i + 1), c: 'b' }; }); });
      return out('groups', dn => E.a(k, dn) + W('groups of') + (/equal groups of/.test(q) ? E.a(v, dn) : E.g(v)), [{ say: `Look at 1 group. It has ${Y(v)}.`, D: plan2(D, x => { x.T.slice(1).forEach(t => { t.dim = true; }); }) }, { say: `Count the groups of ${v}: ${Bb(runOn(1, k))}.${left ? ` ${left} is left over.` : ''}`, D: D1 }, { say: `There are ${A(k)} groups of ${A(v)}.${left ? ` ${A(left)} left over.` : ''}` + fin(left ? `${left} is not enough for a group of ${v}.` : 'Every group has the same number.', `${Bb(k)} groups of ${Bb(v)}.`), D: plan2(D1, x => { x.note = { t: `${k} groups of ${v}`, c: 'b' }; }) }]); } }

    /* k groups of v in all: 3 × 5, count in 2s, cups that fill 2 jugs */
    { let k = 0, v = 0, m; if ((m = q.match(/^(\d+) × (\d+) =\s*$/)) && n === 1) { k = +m[1]; v = +m[2]; } else if ((m = q.match(/(\d+) cubes of (\d+) cm make (\d+)/)) && yes) { k = +m[1]; v = +m[2]; if (k * v !== +m[3]) return null; } else if ((m = q.match(/tower has (\d+) cubes\. each cube is (\d+) cm/))) { k = +m[1]; v = +m[2]; } else if ((m = q.match(/(\d+) \w+ fills? 1 \w+\. how many \w+ fill (\d+)/)) && flat && +m[1] === h[0]) { v = h[0]; k = +m[2]; } else if ((m = q.match(/count in (\d)s/)) && flat && n > 1 && sum % m[1] === 0) { v = +m[1]; k = sum / v; }
      if (k > 1 && k < 7 && v && k * v <= 30 && hit(yes ? k * v : k * v)) { const t = k * v, D = { T: Array.from({ length: k }, (_, i) => tower(K.C(v, i % 8), { b: String(v) })) }; return out('joined', dn => (yes ? E.g(k) + W('of') + E.g(v) : E.g(k) + E.op('×') + E.g(v)) + is + E.a(t, dn), [{ say: `Make 1 group of ${Y(v)}.`, D: { T: [cl(D.T[0])] } }, { say: `Make ${Y(k)} groups of ${v}.`, D }, { say: `Count in ${v}s: ${Array.from({ length: k }, (_, i) => i === k - 1 ? A(t) : (i + 1) * v).join(', ')}.${yes ? ` ${A('True')}.` : ''}` + fin(`${k} groups of ${v} is ${t}.`, `${Bb(k)} × ${Bb(v)} is ${Bb(t)}.`), D: plan2(D, x => { x.T.forEach((c, i) => { c.t = { t: String((i + 1) * v), c: i === k - 1 ? 'b' : 'k' }; }); }) }]); } }

    /* half of N, N ÷ k, the number that was doubled */
    { let N = 0, k = 2, m; if ((m = q.match(/half of (\d+)/)) && !claim) N = +m[1]; else if (/half as (?:tall|long)/.test(q) && n === 1) N = h[0]; else if ((m = q.match(/(\d+) ÷ (\d+)/)) && n === 1) { N = +m[1]; k = +m[2]; } else if (n === 2 && flat && (m = q.match(/doubled to make (\d+)|double (?:_+ )?is (\d+)|put (\d+) counters in 2 equal rows|share (\d+) \w+ between 2/))) N = +(m[1] || m[2] || m[3] || m[4]);
      if (N && N <= 20 && N % k === 0 && k >= 2 && k <= 6 && (n > 1 ? sum === N : h[0] === N) && hit(N / k)) { const v = N / k, cs = K.C(N, 0), D = { T: [tower(cs, { b: String(N) })] }, D1 = { T: Array.from({ length: k }, (_, i) => tower(cs.slice(i * v, i * v + v).map(c => Object.assign({}, c, { b: i % 2 ? 1 : 0 })), { b: null })) }, dbl = /doubl/.test(q);
        return out('split', dn => dbl ? W('Double') + E.a(v, dn) + is + E.g(N) : k === 2 ? W('Half of') + E.g(N) + is + E.a(v, dn) : E.g(N) + E.op('÷') + E.g(k) + is + E.a(v, dn), [{ say: `Make 1 tower of ${Y(N)}.`, D }, { say: `Share it into ${Y(k)} equal towers.`, D: D1 }, { say: `Each tower has ${A(v + cm)}. ${dbl ? `Double ${v} is ${N}.` : k === 2 ? `Half of ${N} is ${A(v)}.` : `${N} ÷ ${k} = ${A(v)}.`}` + fin(`${k} towers of ${v} make ${N}.`, dbl ? `Double ${Bb(v)} is ${Bb(N)}.` : k === 2 ? `Half of ${Bb(N)} is ${Bb(v)}.` : `${Bb(N)} shared by ${Bb(k)} is ${Bb(v)}.`), D: plan2(D1, x => { x.T.forEach(t => { t.b = String(v); }); x.line = { j: v, i0: 0, i1: k - 1 }; }) }]); } }
    { const m = q.match(/double (\d+) cm/) || (/double the height/.test(q) && q.match(/(\d+) cm tall/)); if (m && n === 1 && +m[1] <= 10 && h[0] === 2 * m[1] && hit(h[0])) return out('add', dn => W('Double') + E.g(m[1]) + is + E.a(h[0], dn), addPlan(+m[1], +m[1], false)); }

    /* parts and whole: "Which number is the whole? 1064" */
    if (n === 1 && /whole|greater part/.test(q)) { const t = (q.match(/\d{3,}/) || [])[0], w = h[0], ws = String(w); if (!t) return null; let pr = null; [t.startsWith(ws) ? t.slice(ws.length) : null, t.endsWith(ws) ? t.slice(0, -ws.length) : null].forEach(r => { if (r) for (let i = 1; i < r.length; i++) if (+r.slice(0, i) + +r.slice(i) === w && r[i] !== '0') pr = pr || [+r.slice(0, i), +r.slice(i)]; }); if (!pr) return null; const gp = /greater part/.test(q), nw = no && (q.match(/says (\d+) is the whole/) || [])[1]; if (!hit(gp ? Math.max(...pr) : w) || (claim && !nw)) return null;
      const D = { T: pr.map((v, i) => tower(K.C(v, i), { b: String(v), t: { t: 'part', c: 'k' } })) }, D1 = plan2(D, x => { x.T[0].cs.push(...x.T[1].cs); x.T = [x.T[0]]; x.T[0].b = ws; x.T[0].t = { t: 'whole', c: 'b' }; });
      if (gp) return out('whole', dn => W('The greater part') + is + E.a(Math.max(...pr), dn), [{ say: `${Y(w)} is the whole. The parts are ${Y(pr[0])} and ${Y(pr[1])}.`, D }, { say: 'Look across from the top of the short tower.', D: plan2(D, x => { x.line = { j: Math.min(...pr), i0: 0, i1: 1 }; }) }, { say: `${A(Math.max(...pr))} is the greater part. It has more cubes.` + fin('The whole is not a part.', `${Bb(Math.max(...pr))} is greater than ${Bb(Math.min(...pr))}.`), D: plan2(D, x => { x.ring = { ids: x.T[pr[0] > pr[1] ? 0 : 1].cs.map(c => c.id), c: 'b' }; }) }]);
      return out('whole', dn => E.g(pr[0]) + W('and') + E.g(pr[1]) + W('make') + E.a(w, dn), [{ say: `The 2 small numbers are parts: ${Y(pr[0])} and ${Y(pr[1])}.`, D }, { say: 'Put the parts together. This is the whole.', D: plan2(D1, x => { x.T[0].b = null; x.T[0].t = null; }) }, { say: `The whole is ${A(w)}.${nw ? ` ${A('No')}, ${nw} is a part.` : ''}` + fin(`${pr[0]} + ${pr[1]} = ${w}.`, `The ${Bb('whole')} is the greatest number.`), D: D1 }]); }

    /* add the 2 towers: parts, a bond, "how many in all?", 13 is 10 and 3 */
    { let p = 0, r = 0; const m = q.match(/^(\d) cubes and (\d) cubes\. how many/); if (m) { p = +m[1]; r = +m[2]; } else if (n === 2 && !claim && low > 0 && (/\+|in all|whole|bond|in total|number sentence|\bparts?\b/.test(q) || (h[0] === 10 && /draw|build|make|show|fill/.test(q))) && !/\d \+ \d|how many more/.test(q)) [p, r] = h; if (p && r && p <= 10 && r <= 10 && hit(p + r) && !/ordered|staircase/.test(q)) return out('add', dn => E.g(p) + E.op('+') + E.g(r) + is + E.a(p + r, dn), addPlan(p, r, false)); }

    /* a block diagram: read one bar, or compare two by name */
    if (/chose/.test(q) && n >= 3) { const V = ['strawberry', 'mint', 'lemon', 'vanilla', 'chocolate', 'cat', 'dog', 'fish', 'bird'], g = (q.match(/[a-z]+(?=0123)/) || [])[0] || '', L = V.filter(w => g.includes(w)).sort((a, b) => g.indexOf(a) - g.indexOf(b)), D = make(i => ({ b: L[i] ? L[i].slice(0, 6) : '' })), one = q.match(/how many children chose (?:an? )?(\w+)\./), two = q.match(/how many more chose (?:an? )?(\w+) than (?:an? )?(\w+)/), zero = /flavor 0 children/.test(q); if (L.length < n) return null; D.T.forEach((t, i) => { t.b = L.some(w => w.length > 6) ? L[i][0].toUpperCase() : L[i]; });
      if (one && L.includes(one[1]) && L.indexOf(one[1]) < n) { const i = L.indexOf(one[1]), v = h[i]; if (!v || !hit(v)) return null; return out('block', dn => W(one[1]) + is + E.a(v, dn), [{ say: `Find ${Y(one[1])}. It is block tower ${i + 1}.`, D: plan2(D, x => { x.T.forEach((t, j) => { if (j !== i) t.dim = true; }); }) }, { say: `1 block is 1 child. Count up: ${Bb(runOn(1, v))}. ${A(v)} children chose ${one[1]}.` + fin('The top of the tower tells how many.', `${Bb(v)} children chose ${one[1]}.`), D: plan2(D, x => { x.T.forEach((t, j) => { if (j !== i) t.dim = true; }); x.T[i].cs.forEach((c, j) => { c.l = String(j + 1); if (j === v - 1) c.lc = 'b'; }); }) }]); }
      if (two) { const i = L.indexOf(two[1]), j = L.indexOf(two[2]); if (i < 0 || j < 0 || i >= n || j >= n || h[i] <= h[j] || !hit(h[i] - h[j])) return null; return out('block', dn => E.g(h[i]) + E.op('-') + E.g(h[j]) + is + E.a(h[i] - h[j], dn), cmpPlan(h, { kind: 'diff', pair: [i, j], dim: true })); } return null; }

    /* count one tower: a length in cubes, tens on ten frames, "draw 5 cubes" */
    if (n === 1 && h[0] >= 2 && /how (?:tall|long) is|find the length|what number is on|how many tens\? what number|\d cubes long\. start|draw \d+ cubes on the scale/.test(q) && !/ruler|inches/.test(q) && !/yes ?no|and shorter|frames\. how many full/.test(q) && hit(h[0])) return out('count', dn => W('How many cubes?') + E.a(h[0], dn), countPlan(h[0], false));

    /* lengths in cm: the cubes stand for the centimeters; a problem whose title or unit stopped the first reading */
    if (n === 2 && (cm || !/[×÷]|times/.test(q))) { const Q2 = readProb(Object.assign({}, P, { text: I.text.replace(/0123456789\d*|\d{5,}/g, ' ').replace(/(\d)\s*cm\b/g, '$1').replace(/\bcm\b/g, ' ') }), S0); if (Q2) return { again: Q2 }; if (/^\d+ \d+$/.test(q) && /write [<>=]/.test(SM.lower(I.how.join(' ')))) return { again: { kind: 'cmp', h, Q: { kind: 'sign', pair: h[0] >= h[1] ? [0, 1] : [1, 0] }, sign: true } }; }
    return null;
  }
  /* kinds that need a set-up read from the words: number runs ("9, 8, 7, "), 2 number sentences, near doubles, between, totals */
  const twOf = L => ({ tw: L.map(v => Array.from({ length: v }, () => 0)) }), runs = (a, b) => Array.from({ length: Math.abs(b - a) + 1 }, (_, i) => a + (b < a ? -i : i));
  function runProb(P) {
    const SM = window.AwsajSM; if (!SM) return null; const I = SM.info(P), q = I.low.trim(); let m;
    if (/\bnotes? are worth\b/.test(q)) return 'no';
    if ((m = q.match(/^(?:count back(?:wards?)?[.:]? )?(\d+), (\d+), (\d+),? *\d{0,6}$/)) || (m = q.match(/^(?:count back(?:wards?)?[.:]? )?(\d+), (\d+), , (\d+)/))) {
      const L = m.slice(1).map(Number), d = L[1] - L[0], gap = /, , /.test(q); if (Math.abs(d) !== 1 || L[2] !== L[1] + (gap ? 2 : 1) * d || Math.max(...L) > 20) return null; const end = gap ? L[2] : L[2] + d; if (end < 1) return null;
      return moreProb(Object.assign({}, P, { text: `${L.join(', ')},` }), twOf(runs(L[0], end))); }
    if ((m = q.match(/count on 1 counter at a time\. (\d+), (?:(\d+), )?/)) && I.exact) { const a = +m[1], v = TK.numsIn(I.answer); if (v.length !== 2 || v[1] !== v[0] + 1 || v[0] !== +(m[2] || a) + 1) return null; return moreProb(Object.assign({}, P, { text: m[2] ? `${a}, ${m[2]},` : `track ${a}` }), twOf(runs(a, v[1]))); }
    return null;
  }
  function moreProb2(P, S0) {
    const SM = window.AwsajSM; if (!SM) return null;
    const I = SM.info(P), q = I.low, h = S0.tw.map(x => x.length), n = h.length, E = TK.EQ, W = x => `<span class="eq-w">${x}</span>`, is = '<span class="eq-op">=</span>', K = bag(), Aa = I.exact ? SM.lower(I.answer) : '', nums = TK.numsIn(Aa), hit = v => SM.agrees(I, v), sum = h.reduce((a, b) => a + b, 0), top = Math.max(...h), low = Math.min(...h);
    const no = /^\W*(no|false|not)\b/.test(Aa), yes = /^\W*(yes|true)\b/.test(Aa), tf = /true ?false|true or false/.test(q), out = (kind, eq, st) => ({ kind, eq, st }), fin = (w, e) => E.end(w, e), plan2 = (D, f) => { const x = cl(D); delete x.from; f(x); return x; };
    const mk = (L, o) => ({ T: L.map((v, i) => tower(K.C(v, i % 8), Object.assign({ b: String(v) }, o && o(i)))) }), across = D => plan2(D, x => { x.line = { j: Math.min(...x.T.map(t => t.cs.length)), i0: 0, i1: x.T.length - 1 }; }); let m;
    if (top > 30) return null;

    /* 2 number sentences: 20 − 5 and 20 − 6 */
    if (n === 2 && (m = q.match(/(\d+) ([+−-]) (\d+) (= )?(\d+) ([+−-]) (\d+)/))) { const mn = x => x.replace('-', '−'), v = (a, o, b) => o === '+' ? +a + +b : a - b, a = v(m[1], m[2], m[3]), b = v(m[5], m[6], m[7]), L = mn(`${m[1]} ${m[2]} ${m[3]}`), R = mn(`${m[5]} ${m[6]} ${m[7]}`); if (a !== h[0] || b !== h[1]) return null;
      const sg = a > b ? '>' : a < b ? '<' : '=', D = mk(h); if (I.exact ? (tf ? (yes ? a !== b : a === b) : !Aa.includes(sg)) : !m[4]) return null; const w = m[4] ? (a === b ? 'True' : 'False') : null;
      return out('sentence', dn => w ? E.g(L) + is + E.g(R) + E.a(w, dn) : E.g(L) + E.a(sg, dn) + E.g(R), [{ say: `Work out each side. ${L} = ${Y(a)}. ${R} = ${Y(b)}.`, D }, { say: 'Look across the tops.', D: across(D) }, { say: `${a === b ? 'The towers are level' : `${Math.max(a, b)} is taller`}: ${a} ${A(sg)} ${b}. ${w ? `Circle ${A(w)}.` : `So ${L} ${A(sg)} ${R}.`}` + fin(a === b ? 'Both sides have the same value.' : 'The taller tower is the greater number.', a === b ? 'The 2 sides are the same.' : `${Bb(a)} is ${a > b ? 'greater' : 'less'} than ${Bb(b)}.`), D: across(D) }]); }

    /* near doubles; double or not; is 3 the same as 3 */
    if (n === 2 && Math.abs(h[0] - h[1]) === 1 && low > 0 && /near double|double \d+ and 1 more/.test(q)) { m = q.match(/(\d+) is double (\d+) and 1 more/); if (m ? +m[2] !== low || !(m[1] == sum ? yes : no) : !new RegExp(`${h[0]} \\+ ${h[1]}`).test(Aa)) return null;
      const D = mk(h), i = h[0] > h[1] ? 0 : 1, D1 = plan2(across(D), x => { x.T[i].cs[top - 1].b = 2; }), w = m ? (yes ? 'True' : 'False') : null;
      return out('near', dn => m ? W(`Double ${low} and 1 more`) + is + E.a(sum, dn) : E.a(`${h[0]} + ${h[1]}`, dn) + W('is a near double'), [{ say: `Make ${Y(h[0])} and ${Y(h[1])}.`, D }, { say: `Look across. ${top} is ${low} and <span class="dm-g">1</span> more.`, D: D1 }, { say: `Double ${low} is ${low * 2}. 1 more is ${A(sum)}. ${m ? `Circle ${A(w)}.` : `${A(`${h[0]} + ${h[1]}`)} is a near double.`}` + fin('A near double is a double and 1 more.', `Double ${Bb(low)}, and 1 more.`), D: D1 }]); }
    if (n === 2 && low > 0 && (/double or not|circle the (?:\w+ )?(?:that (?:is|shows) a )?double/.test(q) || ((m = q.match(/is (\d+) the same as (\d+)/)) && +m[1] === h[0] && +m[2] === h[1]))) { const ok = h[0] === h[1]; if (Aa ? /\bnot\b/.test(Aa) === ok : !ok) return null; if (Aa && !hit(h[0])) return null; const D = mk(h), sm = /the same as/.test(q);
      return out('double', dn => E.g(h[0]) + W('and') + E.g(h[1]) + E.a(sm ? 'the same' : ok ? 'a double' : 'not a double', dn), [{ say: `Count each part: ${Y(h[0])} and ${Y(h[1])}.`, D }, { say: 'Look across the tops.', D: across(D) }, { say: `${ok ? `The tops are level. ${h[0]} and ${h[1]} are the same` : `${h[0]} and ${h[1]} are not the same`}: ${A(sm ? 'yes, the same' : ok ? 'a double' : 'not a double')}.` + fin(sm ? 'The tops stop at the same line.' : 'A double is two the same.', ok ? `${Bb(h[0])} and ${Bb(h[1])}: the same.` : 'Not the same, not a double.'), D: across(D) }]); }

    /* fourths: 4 equal groups */
    if (n === 4 && low > 0 && /fourths/.test(q)) { const ok = low === top; if (I.exact ? (yes || /^a\b/.test(Aa)) !== ok : ok) return null; const D = mk(h), w = ok ? 'Yes' : 'No';
      return out('equal', dn => W('Fourths?') + E.a(w, dn), [{ say: `Count each group: ${h.map(Y).join(', ')}.`, D }, { say: 'There are 4 groups. Look across the tops.', D: across(D) }, { say: ok ? `Each group has ${h[0]}. 4 equal groups are ${A('fourths')}. ${A('Yes')}.` + fin('Fourths are 4 equal groups.', `4 equal groups of ${Bb(h[0])}.`) : `The groups are not the same: ${A('not fourths')}. ${A('No')}.` + fin('Fourths are 4 equal groups.', `${Bb('Not the same')}, so not fourths.`), D: across(D) }]); }

    /* a number between 2 numbers: every answer */
    { let a, b; if ((m = q.match(/longer than (\d+) cubes and shorter than (\d+)/)) || (m = q.match(/between (\d+) and (\d+) cubes/)) || (m = q.match(/greater than (\d+)\. it is less than (\d+)/))) { a = +m[1]; b = +m[2]; } else if ((m = q.match(/missing number be\? (\d+)\?(\d+)/))) { a = Math.min(m[1], m[2]); b = Math.max(m[1], m[2]); }
      if (a && b - a > 1 && b - a < 6 && b <= 20) { const L = runs(a + 1, b - 1); if (!L.every(v => nums.includes(v))) return null; const len = /longer|long/.test(q), D = mk([a, b], () => ({})), D1 = { T: [cl(D.T[0]), ...L.map(v => tower(K.C(v, 2), { b: String(v) })), cl(D.T[1])] };
        return out('between', dn => E.g(a) + W('<') + E.a(L.join(' or '), dn) + W('<') + E.g(b), [{ say: `Make ${Y(a)} and ${Y(b)}. Our tower goes between them.`, D }, { say: `It is ${len ? 'longer' : 'more'} than ${a} and ${len ? 'shorter' : 'less'} than ${b}.`, D: plan2(D, x => { x.line = { j: a, i0: 0, i1: 1 }; }) }, { say: `${A(L.join(' or '))} ${L.length > 1 ? 'can work' : 'works'}. ${L.length > 1 ? 'Any one is right.' : ''}` + fin(`After ${a} and before ${b}.`, `Between ${Bb(a)} and ${Bb(b)}.`), D: D1 }]); } }

    /* how many in all: 3 or more parts, by name or the whole table */
    if (n >= 3 && nums.length && /in all\b|chose a \w+, a \w+ or a/.test(q) && !/chose .*\bmore\b/.test(q)) { const t = nums[nums.length - 1], N = nums.slice(0, -1); if (N.length < 2 || N.length > 3 || !N.every(v => h.includes(v)) || N.reduce((a, b) => a + b, 0) !== t || !hit(t) || t > 20) return null;
      const D = mk(N), all = D.T.flatMap(x => x.cs), D1 = { T: [tower(cl(all), { b: String(t) })] };
      return out('total', dn => N.map(v => E.g(v)).join(E.op('+')) + is + E.a(t, dn), [{ say: `Read the parts: ${N.map(Y).join(', ')}.`, D }, { say: 'Put all the parts together in 1 tower.', D: D1 }, { say: `Add: ${N[0]} + ${N[1]} = ${N[0] + N[1]}${N[2] ? `. ${N[0] + N[1]} + ${N[2]} = ${A(t)}` : ''}. ${A(t)} in all.` + fin('In all means put the parts together.', `${N.map(v => Bb(v)).join(' and ')} is ${Bb(t)}.`), D: D1 }]); }

    /* add 0; the row of 5 and 2 more */
    { let a, b; if ((m = q.match(/(\d+) \+ (\d+) =/)) && (m[1] === '0' || m[2] === '0')) { a = +m[1]; b = +m[2]; } else if ((m = q.match(/(?:^|\. )0(\d)\s?\+/)) && n === 2 && !h[0]) { a = 0; b = +m[1]; }
      if (a !== undefined && a + b > 0 && a + b <= 20 && hit(a + b)) { const t = a + b, D = mk([a, b]); return out('add', dn => E.g(a) + E.op('+') + E.g(b) + is + E.a(t, dn), [{ say: `Make ${Y(a)} and ${Y(b)}. 0 is no cubes.`, D }, { say: `Put them together. We still have ${A(t)}: ${a} + ${b} = ${A(t)}.` + fin('Adding 0 changes nothing.', `${Bb(t)} and 0 is ${Bb(t)}.`), D: { T: [tower(cl(D.T[b ? 1 : 0].cs), { b: String(t) })] } }]); }
      if ((m = q.match(/^(\d) on the top row and (\d) more\. how many/)) && hit(+m[1] + +m[2])) return out('add', dn => E.g(m[1]) + W('and') + E.g(m[2]) + is + E.a(+m[1] + +m[2], dn), addPlan(+m[1], +m[2], false)); }
    /* 6 and 0 */
    if (n === 2 && low === 0 && top > 0 && /<, > or =/.test(q) && I.exact) { const sg = h[0] > h[1] ? '>' : '<', D = mk(h); if (Aa.replace(/\s/g, '') !== `${h[0]}${sg}${h[1]}`) return null; return out('cmp', dn => E.g(h[0]) + E.a(sg, dn) + E.g(h[1]), [{ say: `Make ${Y(h[0])} and ${Y(h[1])}. 0 is no cubes.`, D }, { say: `${top} is more than none: ${h[0]} ${A(sg)} ${h[1]}.` + fin('Any cubes are more than 0.', `${Bb(h[0])} is ${sg === '>' ? 'greater' : 'less'} than ${Bb(h[1])}.`), D }]); }

    /* count one tower: "The ball is __ cubes", "How many tens?" */
    if (n === 1 && h[0] > 1 && (/^the \w+ is (?:_+ )?cubes|^1 full ten frame and \d more|count the small rods|ones tens|^\d tens? is|tens is equal to/.test(q) || (/draw \d+\. fill the first ten/.test(q) && q.includes('draw ' + h[0]))) && hit(h[0])) return out('count', dn => W('How many cubes?') + E.a(h[0], dn), countPlan(h[0], false));
    if (n === 2 && h[0] === h[1] && /^how many (?:apples|\w+)\?$/.test(q.trim()) && hit(h[0])) return out('count', dn => W('How many?') + E.a(h[0], dn), countPlan(h[0], false));
    return null;
  }
  /* 22 Dec, round 2: problems whose words are only in the "how" lines (a picture on the slide), open tasks with more than one right
     answer, fractions as cubes, "all the lengths over 10", 2 signs in 1 problem, notes, tens. Read last. */
  function moreProb3(P, S0) {
    const SM = window.AwsajSM; if (!SM) return null;
    const I = SM.info(P), q = I.low.replace(/★/g, '').trim(), hw = SM.lower((I.how || []).join(' ')), h = S0.tw.map(x => x.length), n = h.length, E = TK.EQ, W = x => `<span class="eq-w">${x}</span>`, is = '<span class="eq-op">=</span>', K = bag();
    const Aa = SM.lower(I.answer || ''), nums = TK.numsIn(Aa), hn = TK.numsIn(hw), hit = v => SM.agrees(I, v), sum = h.reduce((a, b) => a + b, 0), top = Math.max(...h), low = Math.min(...h), no = /^\W*(no|false)\b/.test(Aa), yes = /^\W*(yes|true)\b/.test(Aa), src = q.length > 3 ? q : hw, blank = q.length < 4;
    const out = (kind, eq, st) => ({ kind, eq, st }), fin = (w, e) => E.end(w, e), plan2 = (D, f) => { const x = cl(D); delete x.from; f(x); return x; }, mk = (L, o) => ({ T: L.map((v, i) => tower(K.C(v, i % 8), Object.assign({ b: String(v) }, o && o(i)))) }), and = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1], or = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' or ' + L[L.length - 1];
    const line = (D, j) => plan2(D, x => { x.line = { j, i0: 0, i1: x.T.length - 1 }; }), sig = (a, b) => a > b ? '>' : a < b ? '<' : '=', rel = (a, b) => a > b ? 'greater than' : a < b ? 'less than' : 'equal to', cu = v => v === 1 ? '1 cube' : v + ' cubes'; let m;
    const adds = (a, b) => out('add', dn => E.g(a) + W('and') + E.g(b) + is + E.a(a + b, dn), addPlan(a, b, true)), shift = (N, more) => ({ again: { kind: 'shift', N, k: 1, more, R: more ? N + 1 : N - 1 } }), diff = () => ({ again: { kind: 'cmp', h, Q: { kind: 'diff', pair: h[0] >= h[1] ? [0, 1] : [1, 0] }, eq: [top, low, top - low] } }), whichQ = (big, fam) => ({ again: { kind: 'cmp', h, Q: { kind: 'which', pair: h[0] >= h[1] ? [0, 1] : [1, 0], big, fam } } });
    if (!sum || top > 50) return null;

    /* 10 and some more */
    if (n === 2 && h[0] === 10 && h[1] > 0 && h[1] <= 10 && sum <= 20 && (/full ten frame and \d more|draw 1\d\. fill the first ten|draw counters to show 1\d/.test(q) || blank && (hn.includes(10) || /full ten/.test(hw))) && (I.exact ? hit(sum) || nums.includes(10) && nums.includes(h[1]) && q.includes(String(sum)) : blank ? hn.includes(sum) || new RegExp(`both show ${sum}`).test(hw) || new RegExp(`has 10 and ${h[1]}\\b`).test(hw) : hit(sum) || hn.includes(sum) || q.includes(`frame and ${h[1]} more`))) return adds(10, h[1]);

    /* the picture's words are only in the how lines */
    if (blank) {
      if (n === 1 && ((m = hw.match(/(?:find|say) (\d+)\.? ?1 jump (right|back)/)) || (m = hw.match(/say (\d+)\. count (on|back) 1/))) && +m[1] === h[0] && h[0] > 1) { const up = /right|on/.test(m[2]); return hn.includes(up ? h[0] + 1 : h[0] - 1) ? shift(h[0], up) : null; }
      if (n === 1 && h[0] > 1 && h[0] <= 20 && new RegExp(`touch (?:each mark: )?0(?: to |, 1, )${h[0]}\\b|count to ${h[0]}\\b|count the cubes\\. write ${h[0]}\\b|count the marks to the arrow: ${h[0]}\\b`).test(hw)) return out('count', dn => W('Count to') + E.a(h[0], dn), countPlan(h[0], false));
      if (n === 2 && /find (\d+)\. find (\d+)\. color/.test(hw) && h[1] === h[0] + 1 && hn[0] === h[0] && hn[1] === h[1]) return shift(h[0], true);
      if (n === 2 && top > low && low > 0 && ((/count the extra|with no partner|match the/.test(hw) && hn.includes(top - low)) || hw.replace(/[−–]/g, '-').includes(`${top} - ${low} = ${top - low}`))) return diff();
      if (n === 2 && top > low && low > 0 && (/which comes later|which row is longer|holds more/.test(hw)) && !no && !yes) return whichQ(true, /longer/.test(hw) ? 'length' : /holds/.test(hw) ? 'capacity' : 'greater');
      if (n === 2 && top > low && /balloon|count each tower/.test(hw) && /circle false/.test(hw)) { const D = mk(h, i => ({ b: ['balloon ', 'apple '][i] + h[i] })); if (!/balloon/.test(hw) || h[0] > h[1]) return null;
        return out('claim', dn => W('Is the balloon heavier?') + E.a('No', dn), [{ say: `The balloon balances ${Y(cu(h[0]))}. The apple balances ${Y(cu(h[1]))}.`, D }, { say: 'Line up the bottoms. Look across the tops.', D: line(D, low) }, { say: `The apple is heavier: ${h[1]} is more than ${h[0]}. ${A('False')}.` + fin('Big is not always heavy.', 'Count the cubes, not the size.'), D: line(D, low) }]); }
      if (n === 1 && h[0] > 1 && h[0] < 15 && (m = hw.match(/draw (more|fewer) than (\d+) cubes/)) && +m[2] === h[0]) return openP(h[0], m[1] === 'more', 3);
      if (n === 4 && low === top && low === 2 && /say 2, 4, 6/.test(hw)) return byK(h, 'Count by 2s');
      if (n === 2 && h[0] === h[1] && (m = hw.match(/double (\d+) is (\d+)/)) && +m[1] === h[0] && +m[2] === sum) return dbl(h[0]);
      if (n === 2 && h[0] === h[1] && new RegExp(`write ${h[0]} × 2`).test(hw)) return dbl(h[0], `${h[0]} × 2 = ${sum}`);
      if (n >= 2 && n <= 4 && (m = hw.match(/count each group\. find (\d+)/)) && h.filter(v => v === +m[1]).length === 1) return whichN(+m[1]);
      if (n === 3 && new Set(h).size === 3 && /find the fewest: ([a-c])\. then (\d+), then (\d+)/.test(hw)) { m = hw.match(/find the fewest: ([a-c])\. then (\d+), then (\d+)/); const v = h.slice().sort((a, b) => a - b); return 'abc'[h.indexOf(low)] === m[1] && +m[2] === v[1] && +m[3] === v[2] ? orderP(false, true) : null; }
      if (n === 2 && /the (?:jug|pitcher) holds (\d+) /.test(hw)) { m = hw.match(/the (?:jug|pitcher) holds (\d+) (\w+ ?\w*)/); const v = +m[1]; return top === v && low < v ? countP(v, m[2].trim()) : null; }
      if (n === 3 && /the (?:jug|pitcher) holds (\d+) /.test(hw)) { m = hw.match(/the (?:jug|pitcher) holds (\d+) (\w+)/); return h[0] === +m[1] ? countP(h[0], m[2]) : null; }
      return null;
    }
    function countP(v, w) { const D = mk([v]), D0 = plan2(D, x => { x.T[0].b = null; }), D1 = plan2(D, x => { labelUp(x.T, 1, v); }); if (v < 1) return null; return out('count', dn => W('How many ' + w + '?') + E.a(v, dn), [{ say: `Put 1 cube down for each one that goes in.`, D: D0 }, { say: `Count the cubes: ${Bb(runOn(1, v))}. It holds ${A(v + ' ' + w)}.` + fin('Stop when it is full.', `It holds ${Bb(v)}.`), D: D1 }]); }
    function dbl(v, w) { const D = mk([v, v]), t = v * 2, D1 = { T: [tower(cl(D.T.flatMap(x => x.cs)), { b: String(t) })] }; return out('double', dn => E.g(v) + E.op('+') + E.g(v) + is + E.a(t, dn), [{ say: `Make ${Y(v)}. Make the same again: ${Y(v)}.`, D }, { say: `Put them together: ${v} + ${v} = ${A(t)}.${w ? ` So ${w.replace(/\d+$/, x => A(x))}.` : ''}` + fin('A double is two the same.', `Double ${Bb(v)} is ${Bb(t)}.`), D: D1 }]); }
    function byK(L, w) { const v = L[0], D = mk(L, () => ({ b: '' })), R = L.map((_, i) => (i + 1) * v), D1 = plan2(D, x => { x.T.forEach((t, i) => { t.b = String(R[i]); }); }), t = R[R.length - 1]; return out('byk', dn => R.slice(0, -1).map(x => E.g(x)).join(W(',')) + W(',') + E.a(t, dn), [{ say: `Each tower has ${Y(v)}. Make ${L.length} towers.`, D }, { say: `${w}: ${R.slice(0, -1).join(', ')}, ${A(t)}.` + fin(`Each new tower is ${v} more.`, `${R.slice(0, -1).join(', ')}, ${Bb(t)}.`), D: D1 }]); }
    function openP(v, more, k) { const L = more ? [v + 1, v + 2, v + 3].slice(0, k) : [v - 1, v - 2, v - 3].filter(x => x > 0).slice(0, k), D = mk([v]), D1 = { T: [cl(D.T[0]), tower(K.C(L[0], 1), { b: String(L[0]) })], line: { j: Math.min(v, L[0]), i0: 0, i1: 1 } }, D2 = { T: [cl(D.T[0]), ...L.map((x, i) => tower(i ? K.C(x, 1) : cl(D1.T[1].cs), { b: String(x) }))], line: { j: v, i0: 0, i1: L.length } }, w = more ? 'more' : 'fewer';
      return out('open', dn => W(w[0].toUpperCase() + w.slice(1) + ' than') + E.g(v) + E.a(or(L), dn), [{ say: `Make ${Y(v)}. We need ${w} than ${v}.`, D }, { say: `Try ${Y(L[0])}. It is 1 ${w} than ${v}. It works.`, D: D1 }, { say: `${A(or(L))} all work.${more ? ' Any number after ' + v + ' is right.' : ' Any number before ' + v + ' is right.'}` + fin(`${more ? 'More' : 'Fewer'} means a ${more ? 'taller' : 'shorter'} tower.`, `${Bb(L[0])} is ${w} than ${Bb(v)}.`), D: D2 }]); }
    function whichN(v, nm) { const D = mk(h); if (nm === 'the red shape' && n === 2) D.T.forEach((t, j) => t.cs.forEach(c => { c.b = h[j] === v ? 1 : 0; })); const i = h.indexOf(v), o = h.filter((_, j) => j !== i); return out('which', dn => W('Which has ' + v + '?') + E.a(nm || `the ${CN[i % 8]} tower`, dn), [{ say: `Count each one: ${h.map(Y).join(', ')}.`, D: plan2(D, x => { x.T.forEach(t => t.cs.forEach((c, j) => { c.l = String(j + 1); })); }) }, { say: `The ${nm ? ['1st', '2nd', '3rd', '4th'][i] : CN[i % 8]} tower has ${A(v)}. ${o.length > 1 ? 'The others have ' + and(o) : 'The other has ' + o[0]}.${nm ? ` So it is ${A(nm)}.` : ''}` + fin('The last number we say is how many.', `This one has ${Bb(v)}.`), D: plan2(D, x => { x.ring = { ids: x.T[i].cs.map(c => c.id), c: 'b' }; }) }]); }
    function orderP(dn, let1, rank) { const ix = h.map((_, i) => i).sort((a, b) => dn ? h[b] - h[a] : h[a] - h[b]), D = mk(h, i => ({ t: let1 ? { t: 'ABCD'[i], c: 'k' } : null })), D1 = plan2(D, x => { x.ring = { ids: x.T[ix[0]].cs.map(c => c.id), c: 'b' }; }), nm = i => let1 ? 'ABCD'[i] : h[i], L = ix.map(nm), D2 = rank ? plan2(D, x => { x.T.forEach((t, i) => { t.t = { t: String(ix.indexOf(i) + 1), c: 'b' }; }); }) : plan2(D, x => { x.T = ix.map(i => x.T[i]); }), w = dn ? 'greatest' : 'smallest', w2 = dn ? 'smallest' : 'greatest';
      return out('order', d => L.map(x => E.a(x, d)).join(W(',')), [{ say: `Make a tower for each one: ${h.map((v, i) => (let1 ? 'ABCD'[i] + ' ' : '') + Y(v)).join(', ')}.`, D }, { say: `The ${w} goes first: ${A(L[0])}.`, D: D1 }, { say: rank ? `The tower of ${ix.map((i, j) => `${h[i]} is number ${A(j + 1)}`).join('. The tower of ')}. Write ${A(h.map((_, i) => ix.indexOf(i) + 1).join(', '))}.` + fin('1 is the shortest. 3 is the tallest.', `Shortest first, ${Bb('tallest')} last.`) : `Then the next one. The ${w2} is last: ${L.map(x => A(x)).join(', ')}.` + fin(`Each tower is ${dn ? 'shorter' : 'taller'} than the one before.`, `${Bb(w[0].toUpperCase() + w.slice(1))} first, ${Bb(w2)} last.`), D: D2 }]); }

    /* open tasks: draw more / fewer, a tower taller than mine */
    if ((n === 1 || /taller than my tower/.test(q)) && h[0] > 1 && h[0] < 15 && ((m = q.match(/(?:has|than) (\d+)[^.]*\. draw (more|fewer)/)) ? +m[1] === h[0] : (m = q.match(/a tower (taller) than my/)))) { const more = /more|taller/.test(m[2] || m[1]); if (more ? /taller/.test(m[1]) ? !new RegExp(`${h[0] + 1} or more`).test(Aa) : !nums.includes(h[0] + 1) : !new RegExp(`to ${h[0] - 1}\\b`).test(Aa)) return null; return openP(h[0], more, more && nums.length === 3 ? 3 : 3); }

    /* all the numbers over n */
    if (n >= 3 && (m = q.match(/(?:longer|taller|greater|more) than (\d+)/)) && /\ball\b/.test(q)) { const v = +m[1], G = h.filter(x => x > v); if (!G.length || v > 20 || top > 30) return null; if (nums.length ? nums.slice().sort().join() !== G.slice().sort().join() : false) return null; const nm = nums.length ? null : (I.answer.match(/[a-z]+/gi) || []).filter(x => x !== 'and'), cm = /\d ?cm/.test(q) ? ' cm' : ''; if (nm && nm.length !== G.length) return null;
      const D = mk(h), D1 = line(D, v), w = nm ? and(nm) : and(G.map(x => x + cm)); return out('over', dn => W('More than ' + v) + E.a(w, dn), [{ say: `Make a tower for each one: ${h.map(Y).join(', ')}.`, D }, { say: `Draw a line at ${Y(v)}. Which towers go over it?`, D: D1 }, { say: `${and(G.map(x => A(x + cm)))} go over the line.${nm ? ` That is ${A(w)}.` : ''}` + fin(`${h.includes(v) ? `${v} is not more than ${v}: it is the same.` : 'Over the line means more.'}`, `${Bb(and(G))}: more than ${Bb(v)}.`), D: plan2(D1, x => { x.T.forEach((t, i) => { if (h[i] <= v) t.dim = true; }); }) }]); }

    /* the one with no cubes */
    if (n >= 3 && /flavor 0 children chose/.test(q) && h.filter(v => !v).length === 1 && I.exact) { const D = mk(h), i = h.indexOf(0), w = Aa.replace(/[^a-z ]/g, '').trim(); return out('zero', dn => W('0 children chose') + E.a(w, dn), [{ say: `Read each column: ${h.map(Y).join(', ')}.`, D }, { say: `The ${['1st', '2nd', '3rd', '4th', '5th'][i]} one has no cubes. No cubes is 0: ${A(w)}.` + fin('0 means none.', `No blocks means ${Bb(0)}.`), D: plan2(D, x => { x.T.forEach((t, j) => { if (j !== i) t.dim = true; }); }) }]); }

    /* one is less: 8 kg, 3 kg lighter, find the total */
    if (n === 2 && (m = q.match(/is (\d+) kg\. .* is (\d+) kg lighter\. find the total/)) && +m[1] === h[0] && h[0] - m[2] === h[1] && hit(sum)) { const D = mk([h[0]]), t2 = { T: [cl(D.T[0]), tower(K.C(h[1], 1), { b: String(h[1]) })], line: { j: h[1], i0: 1, i1: 0 } }, D3 = { T: [tower([...cl(D.T[0].cs), ...cl(t2.T[1].cs)], { b: String(sum) })] };
      return out('two', dn => W('Total mass') + is + E.a(sum + ' kg', dn), [{ say: `The first bag is ${Y(h[0] + ' kg')}: 1 cube for each kilogram.`, D }, { say: `The other is ${m[2]} kg lighter: ${h[0]} − ${m[2]} = ${A(h[1])}. It is ${A(h[1] + ' kg')}.`, D: t2 }, { say: `Total means all: ${h[0]} + ${h[1]} = ${A(sum)}. ${A(sum + ' kg')} in all.` + fin('Lighter means less, so take away first.', `Take away. Then ${Bb('add')}.`), D: D3 }]); }

    /* parts of a whole as cubes: 9 tenths and 3 tenths */
    { const F = [...q.replace(/(?:^|\?)(\d)(\d)−(\d)\2=/g, '$1/$2 $3/$2').matchAll(/(\d+)\/(\d+)/g)]; if (n === 2 && top > low && low > 0 && (F.length >= 2 ? +F[0][1] === h[0] && +F[1][1] === h[1] && F[0][2] === F[1][2] : false) && /how much more|difference/.test(q)) { const d = +F[0][2], N = { 2: 'halves', 3: 'thirds', 4: 'fourths', 5: 'fifths', 6: 'sixths', 7: 'sevenths', 8: 'eighths', 9: 'ninths', 10: 'tenths', 12: 'twelfths' }[d], r = h[0] - h[1]; if (!N || !Aa.includes(`${r}/${d}`)) return null;
      const D = mk(h, i => ({ b: `${h[i]} ${N}` })), D2 = plan2(line(D, low), x => { x.ring = { ids: x.T[0].cs.slice(low).map(c => c.id), c: 'g' }; x.more = { t: `${r} more`, c: 'g', up: true }; }); return out('frac', dn => E.g(`${h[0]}/${d}`) + E.op('-') + E.g(`${h[1]}/${d}`) + is + E.a(`${r}/${d}`, dn), [{ say: `Each cube is 1 of the ${N}. Make ${Y(`${h[0]} ${N}`)} and ${Y(`${h[1]} ${N}`)}.`, D }, { say: 'Look across from the top of the short tower.', D: line(D, low) }, { say: `The tall tower has ${r} more. ${h[0]}/${d} − ${h[1]}/${d} = ${A(`${r}/${d}`)}.` + fin(`The parts are the same size, so the ${d} stays.`, `${h[0]} − ${h[1]} = ${Bb(r)}. Still ${N}.`), D: D2 }]); } }

    /* 2 signs in 1 problem */
    if (n === 2 && I.exact && /write <, > or =/.test(q)) { const M2 = [...Aa.matchAll(/(\w+) ?([<>=]) ?(\d+)/g)], v = x => { const i = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'].indexOf(x); return i < 0 ? +x : i; }; if (M2.length === 2) { const L = M2.map(x => [v(x[1]), v(x[3]), x[2], x[1]]); if (!L.every(x => x[0] <= 20 && x[1] <= 20 && sig(x[0], x[1]) === x[2]) || !L.some(x => x[0] === h[0] && x[1] === h[1])) return null;
      const D = L.map(x => mk([x[0], x[1]])), s = x => `${x[3]} ${A(esc(x[2]))} ${x[1]}`; return out('signs', dn => L.map(x => `<span style="white-space:nowrap">${E.g(x[3])}${E.a(x[2], dn)}${E.g(x[1])}</span>`).join(W('&nbsp;')), [{ say: `Make ${/\d/.test(L[0][3]) ? '' : L[0][3] + ', '}${Y(L[0][0])} and ${Y(L[0][1])}. Look across the tops.`, D: line(D[0], Math.min(L[0][0], L[0][1])) }, { say: `${L[0][0]} is ${rel(L[0][0], L[0][1])} ${L[0][1]}: ${s(L[0])}.`, D: line(D[0], Math.min(L[0][0], L[0][1])) }, { say: `Now ${Y(L[1][0])} and ${Y(L[1][1])}.`, D: D[1] }, { say: `${L[1][0]} is ${rel(L[1][0], L[1][1])} ${L[1][1]}: ${s(L[1])}.` + fin('The taller tower is the greater number.', L.map(x => `${Bb(x[0])} is ${rel(x[0], x[1])} ${Bb(x[1])}`).join('. ') + '.'), D: line(D[1], Math.min(L[1][0], L[1][1])) }]); } }

    if (n === 2 && h[0] === h[1] && (m = q.match(/show (\d+) is equal to (\d+)/)) && +m[1] === h[0] && +m[2] === h[1]) return { again: { kind: 'cmp', h, Q: { kind: 'sign', pair: [0, 1] }, sign: true } };

    /* 5 and 5 is the same as 10 (notes) */
    if (n === 3 && h[0] === h[1] && h[2] === h[0] + h[1] && /notes?/.test(q) && (no || hit(h[2]))) { const D = mk(h, i => ({ b: 'QR ' + h[i] })), D1 = { T: [tower([...cl(D.T[0].cs), ...cl(D.T[1].cs)], { b: `${h[0]} + ${h[1]}` }), cl(D.T[2])], line: { j: h[2], i0: 0, i1: 1 } }; return out('notes', dn => E.g(h[0]) + E.op('+') + E.g(h[1]) + is + E.a(h[2], dn), [{ say: `1 cube is 1 riyal. Make ${Y('QR ' + h[0])}, ${Y('QR ' + h[1])} and ${Y('QR ' + h[2])}.`, D }, { say: `Put the two ${h[0]}s together: ${h[0]} + ${h[1]} = ${A(h[2])}.`, D: D1 }, { say: `The tops are level. 2 QR ${h[0]} notes are the same as 1 QR ${A(h[2])} note.${no ? ` Not more. ${A('False')}.` : ''}` + fin('Count the riyals, not the notes.', `${Bb(h[0])} and ${Bb(h[1])} is ${Bb(h[2])}.`), D: D1 }]); }

    /* equal groups or halves: 2 towers */
    if (n === 2 && low > 0 && /halves|equal groups|is half|same number|same or different/.test(q) && !/%/.test(q)) { const ok = h[0] === h[1], hf = /hal/.test(q), w = hf ? 'halves' : 'equal groups'; if (/draw|\bk?which\b.*\b[abc]\b/.test(q) && !ok) return null; if (no ? ok : !ok) return null; if (I.exact && nums.length && !nums.every(v => h.includes(v) || v === sum)) return null; if (/^\W*[abc]\)?\W*$/.test(Aa) && !ok) return null; const D = mk(h), lt = (Aa.match(/^\W*([abc])\b/) || [])[1], wd = lt ? lt.toUpperCase() : ok ? 'Yes' : 'No', same = /same or different/.test(q);
      return out('equal', dn => W(same ? 'Equal means' : hf ? 'Halves?' : 'Equal groups?') + E.a(same ? 'the same' : wd, dn), [{ say: `Count each group: ${Y(h[0])} and ${Y(h[1])}.`, D }, { say: 'Line up the bottoms. Look across the tops.', D: line(D, low) }, { say: (ok ? `The tops are level. ${h[0]} and ${h[1]} are ${same ? A('the same') : 'the same: ' + A(w)}.` : `The tops are not level. ${h[0]} and ${h[1]} are ${A('not equal')}.`) + (lt ? ` It is picture ${A(wd)}.` : same ? '' : ` ${A(wd)}.`) + fin(hf ? 'Halves are 2 equal groups.' : 'Equal means the same number in each.', ok ? `${Bb(h[0])} and ${Bb(h[1])}: the same.` : `${Bb(h[0])} and ${Bb(h[1])}: not the same.`), D: line(D, low) }]); }
    if (n >= 3 && /not equal to the others/.test(q) && (m = Aa.match(/^\W*([a-e])\b/))) { const i = 'abcde'.indexOf(m[1]), o = h.filter((_, j) => j !== i); if (new Set(o).size !== 1 || o[0] === h[i]) return null; const D = mk(h, j => ({ t: { t: 'ABCDE'[j], c: 'k' } })); return out('odd1', dn => W('Not equal:') + E.a(m[1].toUpperCase(), dn), [{ say: `Count each group: ${h.map(Y).join(', ')}.`, D }, { say: 'Look across the tops. Find the one that does not match.', D: line(D, low) }, { say: `Group ${A(m[1].toUpperCase())} has ${h[i]}. The others have ${o[0]}.` + fin('Equal groups have the same number.', `${Bb(h[i])} is not equal to ${Bb(o[0])}.`), D: plan2(line(D, low), x => { x.ring = { ids: x.T[i].cs.map(c => c.id), c: 'b' }; }) }]); }
    if (n === 3 && low === top && /(\d) dots on each plate\. make (\d) equal groups/.test(q)) return byK(h, `${n} equal groups of ${low}`);

    /* make a number in 2 parts */
    if (n === 2 && low > 0 && ((m = q.match(/build a tower of (\d)\. use 2 colors/)) || (m = q.match(/draw (\d) dots in the 2 hoops/))) && +m[1] === sum) { const v = sum, L = runs(1, v - 1), S = L.map(a => tower([...K.C(a, 0), ...K.C(v - a, 3)], { b: `${a} and ${v - a}` })); return out('parts', dn => L.map(a => E.a(`${a} and ${v - a}`, dn)).join(W('or')), [{ say: `We need ${Y(v)}. Start with 1 and add ${v - 1}.`, D: { T: [S[0]] } }, { say: `${L.map(a => A(`${a} and ${v - a}`)).join(', ')} all make ${v}.` + fin('The parts change. The whole stays the same.', `Any one makes ${Bb(v)}.`), D: { T: S } }]); }
    if (n === 3 && (m = q.match(/color (\d+) \w+, (\d+) \w+, (\d+) \w+/)) && +m[1] === h[0] && +m[2] === h[1] && +m[3] === h[2] && hit(sum) && sum <= 20) { const D = mk(h); return out('total', dn => h.map(v => E.g(v)).join(E.op('+')) + is + E.a(sum, dn), [{ say: `Make the 3 parts: ${h.map(Y).join(', ')}.`, D }, { say: `Put them together: ${h[0]} + ${h[1]} = ${h[0] + h[1]}. ${h[0] + h[1]} + ${h[2]} = ${A(sum)}.` + fin('3 parts make 1 whole.', `${h.map(v => Bb(v)).join(', ')} make ${Bb(sum)}.`), D: { T: [tower(cl(D.T.flatMap(t => t.cs)), { b: String(sum) })] } }]); }

    /* which has 4; the missing step of the stairs; shorter or taller of 3; ranks 1, 2, 3; both ways */
    if (n === 2 && (m = q.match(/find the shape with (\d+) cubes/)) && h.filter(v => v === +m[1]).length === 1) { const w = Aa.match(/the (\w+) (?:shape|line)/); return whichN(+m[1], w ? `the ${w[1]} shape` : null); }
    if (n === 2 && h[1] === h[0] + 1 && /which tower is missing/.test(q) && hit(h[1] + 1)) return shift(h[1], true);
    if (n === 5 && /missing rod in the stairs/.test(q) && nums.length && h.includes(nums[0])) { const v = nums[0], i = h.indexOf(v), D = mk(h), D0 = plan2(D, x => { x.T[i].cs = []; x.T[i].b = '?'; }); return out('stairs', dn => h.map(x => x === v ? E.a(x, dn) : E.g(x)).join(W(',')), [{ say: `Read the stairs: ${h.map(x => x === v ? '?' : x).join(', ')}.`, D: D0 }, { say: `Each step is 1 longer. After ${v - 1} comes ${A(v)}.` + fin(`${v} is 1 more than ${v - 1}.`, `${Bb(v - 1)}, then ${Bb(v)}.`), D: plan2(D, x => { x.ring = { ids: x.T[i].cs.map(c => c.id), c: 'b' }; }) }]); }
    if (n === 4 && /build a staircase/.test(q) && h.every((v, i) => !i || v === h[i - 1] + 1)) { const D = mk(h); return out('stairs', dn => h.map(x => E.a(x, dn)).join(W(',')), [{ say: `Start with ${Y(h[0])}.`, D: { T: [cl(D.T[0])] } }, { say: `Each new tower is 1 more: ${h.slice(1).map(x => A(x)).join(', ')}.` + fin('Every step goes up by 1 cube.', `${h.map(x => Bb(x)).join(', ')}.`), D }]); }
    if (n === 3 && (m = q.match(/circle the (shorter|taller|shortest|tallest|longer) tower/)) && new Set(h).size === 3 && !I.exact) return { again: { kind: 'cmp', h, Q: { kind: 'most', a: h.indexOf(/short/.test(m[1]) ? low : top), big: !/short/.test(m[1]), fam: 'height' } } };
    if (n === 3 && /order the towers from short to tall\. write 1, 2, 3/.test(q) && new Set(h).size === 3) { const r = h.map(v => h.filter(x => x < v).length + 1); return Aa.replace(/ /g, '').startsWith(r.join()) ? orderP(false, false, true) : null; }
    if (n === 3 && /greatest first\. then smallest|both ways/.test(q) && new Set(h).size === 3) { const u = h.slice().sort((a, b) => a - b), d = u.slice().reverse(), j = L => L.join(', '); if (!Aa.includes(j(u)) || !Aa.includes(j(d))) return null; const D = mk(h), at = L => plan2(D, x => { x.T = L.map(v => x.T[h.indexOf(v)]); }); return out('order', dn => d.map(x => E.a(x, dn)).join(W(',')), [{ say: `Make a tower for each number: ${h.map(Y).join(', ')}.`, D }, { say: `Greatest first: ${d.map(x => A(x)).join(', ')}.`, D: at(d) }, { say: `Smallest first: ${u.map(x => A(x)).join(', ')}. ${u[1]} is in the middle both times.${yes ? ` ${A('True')}.` : ''}` + fin('Turn the order around. The middle stays.', `${Bb(u[1])} stays in the middle.`), D: at(u) }]); }
    if (n === 3 && /from the least to the most/.test(q) && nums.length === 3 && nums.join() === h.slice().sort((a, b) => a - b).join()) { const nm = Aa.split(',').map(x => x.replace(/\(.*?\)/g, '').trim()), r = orderP(false, false), L = r.st[2]; L.say = L.say.replace(/last: /, `last: ${nm.map(x => A(x)).join(', ')}. That is `); r.st[0].say = `Count the cups. 1 cube for each cup: ${h.map(Y).join(', ')}.`; return r; }
    if (n === 2 && (m = q.match(/how many cups fill the (\w+ \w+)/)) && hit(h[1])) { const D = mk([h[1]]), D0 = plan2(D, x => { x.T[0].cs = x.T[0].cs.slice(0, 1); x.T[0].b = null; }); return out('count', dn => W('Cups in the ' + m[1]) + E.a(h[1], dn), [{ say: 'Pour 1 cup. Put down 1 cube.', D: D0 }, { say: `Count until it is full: ${Bb(runOn(1, h[1]))}. ${A(h[1] + ' cups')}.` + fin('1 cube for each cup.', `The ${m[1]} holds ${Bb(h[1])}.`), D: plan2(D, x => { labelUp(x.T, 1, h[1]); }) }]); }
    if (n === 2 && /shorter than rashid|taller than \w+'s and shorter/.test(q)) return null;
    if (n === 3 && (m = q.match(/tower is (\d+) cm\. .* tower is (\d+) cm\. .*taller than (\w+).* shorter than/)) && nums.length) { const a = Math.min(m[1], m[2]), b = Math.max(m[1], m[2]), L = runs(a + 1, b - 1); if (!L.every(v => nums.includes(v))) return null; const D = mk([a, b]), D1 = { T: [cl(D.T[0]), ...L.map(v => tower(K.C(v, 2), { b: String(v) })), cl(D.T[1])] }; return out('between', dn => E.g(a) + W('<') + E.a(or(L), dn) + W('<') + E.g(b), [{ say: `Make ${Y(a)} and ${Y(b)}. Saad's tower goes between them.`.replace("Saad's", (q.match(/\. (\w+)'s is taller/) || [0, 'the new'])[1].replace(/^./, c => c.toUpperCase()) + "'s"), D }, { say: `Taller than ${a} and shorter than ${b}: ${A(or(L) + ' cm')}. Any one is right.` + fin(`After ${a} and before ${b}.`, `Between ${Bb(a)} and ${Bb(b)}.`), D: D1 }]); }

    /* a part cannot be bigger than the whole */
    if (n === 2 && no && (m = q.match(/(\d+) is a part\. (\d+) is a part\. the whole is (\d+)/)) && +m[1] === h[0] && +m[2] === h[1] && +m[3] !== sum && hit(sum)) { const D = mk(h), D1 = { T: [tower(cl(D.T.flatMap(t => t.cs)), { b: String(sum) })] }; return out('claim', dn => E.g(h[0]) + E.op('+') + E.g(h[1]) + is + E.a(sum, dn), [{ say: `Make the 2 parts: ${Y(h[0])} and ${Y(h[1])}.`, D }, { say: `Put the parts together. The whole is ${A(sum)}, not ${m[3]}. ${A('No')}.` + fin('A part cannot be bigger than the whole.', `${Bb(h[0])} and ${Bb(h[1])} make ${Bb(sum)}.`), D: D1 }]); }

    /* tens */
    if (n === 1 && h[0] > 9 && h[0] < 20 && /^(\d+) counters: how many full tens/.test(q)) { const D = { T: tensOf(K, h[0], 0) }, t = Math.floor(h[0] / 10), D0 = { T: [tower(cl(D.T.flatMap(x => x.cs)), { b: String(h[0]) })] }; return out('tens', dn => E.g(h[0]) + is + E.a(t + ' ten', dn) + W(`and ${h[0] % 10}`), [{ say: `Make ${Y(h[0])}.`, D: D0 }, { say: `Make a tower of 10. ${h[0] % 10} are left. ${A(t)} full ten.` + fin('A full ten has 10 ones.', `${Bb(h[0])} is ${Bb(t)} ten and ${h[0] % 10}.`), D }]); }
    if (n === 1 && h[0] % 10 === 0 && (m = q.match(/(\d) tens is equal to (\d+)[.”]/)) && +m[1] * 10 === h[0] && no && +m[2] !== h[0]) { const D = { T: tensOf(K, h[0], 0) }, k = +m[1], R = runs(1, k).map(x => x * 10), D0 = { T: [cl(D.T[0])] }; return out('tens', dn => E.g(k + ' tens') + is + E.a(h[0], dn), [{ say: `1 ten is ${Y(10)} cubes.`, D: D0 }, { say: `Make ${k} tens. Count by 10s: ${Bb(R.join(', '))}.`, D: plan2(D, x => { x.T.forEach((t, i) => { t.t = null; t.b = String(R[i]); }); }) }, { say: `${k} tens is ${A(h[0])}, not ${m[2]}. ${A('No')}.` + fin(`${m[2]} is only ${m[2]} ones.`, `${k} tens is ${Bb(h[0])}.`), D: plan2(D, x => { x.T.forEach((t, i) => { t.t = null; t.b = String(R[i]); }); }) }]); }
    if (n === 1 && h[0] === 10 && yes && /1 ten is equal to 10 ones/.test(q)) return out('count', dn => W('1 ten') + is + E.a('10 ones', dn), countPlan(10, false));
    if (n >= 2 && (m = q.match(/(\d+) is greater than (\d+), because/)) && no && h.includes(+m[1]) && h.includes(+m[2]) && +m[1] < +m[2] && +m[2] === 20) { const a = +m[1], D = { T: [...tensOf(K, a, 0), ...tensOf(K, 20, 3)] }; return out('claim', dn => E.g(20) + E.a('>', dn) + E.g(a), [{ say: `${Y(a)} is 1 ten and ${a - 10} ones.`, D: { T: cl(D.T.slice(0, 2)) } }, { say: `${Y(20)} is 2 full tens. 1 cube is missing from the ${a}.`, D }, { say: `So 20 is greater than ${a}: 20 ${A('&gt;')} ${a}. ${A('No')}.` + fin('Look at the tens first.', `2 tens is more than ${Bb('1 ten')}.`), D }]); }

    /* the even number of 2; spots the same on the other side; 50% of 20 and 50% of 40; take cubes off a scale */
    if ((m = q.match(/circle the even number\. (\d)(\d\d)\b/)) && +m[2] === sum && sum % 2 === 0 && +m[1] % 2 === 1) return { again: { kind: 'odd', N: sum } };
    if (/same spots on the other wing/.test(q) && (m = Aa.match(/double (\d+) is (\d+)/)) && +m[2] === sum && +m[1] * 2 === sum) return dbl(+m[1]);
    if (n === 2 && no && /50% of 20 is 10\. 50% of 40 is 20/.test(Aa) && h.includes(10) && h.includes(20)) { const D = mk([10, 20]); return out('claim', dn => W('The same number?') + E.a('No', dn), [{ say: `50% is half. Half of 20 is ${Y(10)}. Half of 40 is ${Y(20)}.`, D }, { say: `Look across. 20 is more than 10, so not the same number: ${A('False')}.` + fin('The same percent of a bigger group is more.', `Half of ${Bb('more')} is more.`), D: line(D, 10) }]); }
    if (n === 2 && (m = q.match(/balances (\d+) cubes\. \w+ takes away (\d+) cubes?\. which side goes down/)) && +m[1] === h[0] && h[0] - m[2] === h[1]) { const nm = (Aa.match(/the (\w+)/) || [])[1]; if (!nm || nm === 'cubes') return null; const D = mk([h[0], h[0]], i => ({ b: [`${nm} ${h[0]}`, `cubes ${h[0]}`][i] })), D1 = plan2(D, x => { x.T[1].cs.slice(h[1]).forEach(c => { c.s = 'off'; }); x.T[1].b = `cubes ${h[1]}`; }), D2 = plan2(line(D, h[1]), x => { x.T[1].cs = x.T[1].cs.slice(0, h[1]); x.T[1].b = `cubes ${h[1]}`; }); return out('scale', dn => W('Goes down:') + E.a('the ' + nm, dn), [{ say: `The ${nm} is as heavy as ${Y(cu(h[0]))}.`, D }, { say: `Take ${m[2]} cubes away: ${h[0]} − ${m[2]} = ${h[1]}.`, D: D2 }, { say: `Now the ${nm} is heavier than ${cu(h[1])}. ${A('The ' + nm)} goes down.` + fin('The heavier side goes down.', `${Bb(h[0])} is more than ${Bb(h[1])}.`), D: D2 }]); }
    if (n === 2 && /is a track|how many squares are on/.test(q)) return null;
    /* same capacity: draw the same number */
    if (n === 1 && /b holds the same as a/.test(q) && hit(h[0])) { const D = mk([h[0]], () => ({ b: `A ${h[0]}` })), D1 = { T: [cl(D.T[0]), tower(K.C(h[0], 1), { b: `B ${h[0]}` })], line: { j: h[0], i0: 0, i1: 1 } }; return out('same', dn => W('B holds') + E.a(h[0], dn), [{ say: `Count the cups for A: ${Y(h[0])}.`, D }, { say: `B holds the same. Make B level with A: ${A(h[0])} cups.` + fin('The same means the same number.', `A is ${Bb(h[0])}, B is ${Bb(h[0])}.`), D: D1 }]); }
    if (n === 2 && I.exact && /tall one always holds more/.test(q) && no && h[1] > h[0] && hit(h[1])) { const D = mk(h, i => ({ b: 'AB'[i] + ' ' + h[i] })); return out('claim', dn => W('B holds') + E.a(h[1], dn) + W(`, A holds ${h[0]}`), [{ say: `1 cube for each cup. A, the tall one, holds ${Y(h[0])}. B holds ${Y(h[1])}.`, D }, { say: `The short one holds more: ${A(h[1])} is more than ${h[0]}. ${A('False')}.` + fin('Count the cups. Do not look at the height.', `Tall does not mean ${Bb('more')}.`), D: line(D, low) }]); }
    if (n === 2 && /compare the socks/.test(q) && top > low) return whichQ(true, 'count');
    if (n === 2 && /circle the short bottle/.test(q)) return whichQ(false, 'height');
    if (n === 1 && h[0] > 1 && /how many squares are on the track/.test(q) && hn.includes(h[0])) return out('count', dn => W('How many?') + E.a(h[0], dn), countPlan(h[0], false));
    if (n === 2 && /length of a and b/.test(q) && hn.includes(h[0]) && hn.includes(h[1])) { const D = mk(h, i => ({ b: 'AB'[i] + ' ' + h[i] })), D0 = plan2(D, x => { x.T.forEach((t, i) => { t.b = 'AB'[i]; }); }), D1 = plan2(D0, x => { labelUp([x.T[0]], 1, h[0]); x.T[0].b = `A ${h[0]}`; }); return out('count', dn => W('A') + E.a(h[0], dn) + W('B') + E.a(h[1], dn), [{ say: `Count the cubes in A: ${Bb(runOn(1, h[0]))}. A is ${A(h[0])} cubes long.`, D: D1 }, { say: `Now count B: ${Bb(runOn(1, h[1]))}. B is ${A(h[1])} cubes long.` + fin('Start at the first cube. Count every one.', `A is ${Bb(h[0])}. B is ${Bb(h[1])}.`), D: plan2(D1, x => { labelUp([x.T[1]], 1, h[1]); x.T[1].b = `B ${h[1]}`; }) }]); }
    if (n === 2 && (m = q.match(/(\d+) \+ (\d+) = 20\.?[”"]/)) && no && +m[1] === h[0] && h[0] + h[1] === 20 && hit(h[1])) { const D = { T: tensOf(K, 20, 0) }; return again20(+m[1], +m[2]); }
    function again20(a, b) { const d = 20 - a, r = moreProb(Object.assign({}, P, { text: `${a} and ___ make 20`, answer: String(d), ans: [d] }), twOf([a])); if (!r || !r.st) return null; const L = r.st[2]; L.say = L.say.replace(/<(div|p|span) class="dm-why/, ` It is not ${b}. ${A('False')}.$&`); r.eq = dn => E.g(a) + E.op('+') + E.a(d, dn) + is + E.g(20); return r; }
    return null;
  }
  /* the answer word of a "Circle True or False" / "Is Ali right?" problem ends the last step when the plan did not say it */
  function verdict(P, st) {
    const SM = window.AwsajSM; if (!SM || !st) return st; const I = SM.info(P); if (!I.exact) return st; const L = st[st.length - 1], q = I.low, m = /^\W*(True|False|Yes|No)\b/.exec(I.answer); if (!m) {
      { const c = /^\W*([ABC])\W*$/.exec(I.answer), hN = st[0].D.T.map(t => t.cs.length), v = +((L.say.match(/So <[^>]*>(\d+)<\/[a-z]+> is/) || L.say.match(/(\d+)<\/[a-z]+> cubes\./) || [])[1]); if (c && /container|greater capacity/.test(q) && hN.length < 4 && hN.filter(x => x === v).length === 1 && hN[c[1].charCodeAt(0) - 65] === v) { const i = L.say.search(/<(?:div|p|span) class="dm-why/); if (i > 0) L.say = L.say.slice(0, i) + ` Circle ${A(c[1])}.` + L.say.slice(i); return st; } }
      /* "The can balances 4 cubes": 4 is the can. pearcrayon with 4 cubes A, 1 cube B: A is the pear */
      const w = (SM.lower(I.answer).match(/^\W*(?:the )?([a-z]{3,})/) || [])[1], n = (L.say.match(/So <[^>]*>(\d+)<\/[a-z]+> is/) || [])[1]; if (!w || !n) return st; const bal = [...q.matchAll(/the (\w+) balances (\d+) cubes?/g)].find(x => x[2] === n && x[1] === w), ab = q.match(/(\d+) cubes?a ?(\d+) cubes?b ([a-z]+)/), i = ab ? (ab[1] === n ? 0 : ab[2] === n ? 1 : -1) : -1;
      if (bal || (ab && ab[1] !== ab[2] && (i === 0 ? ab[3].startsWith(w) : i === 1 && ab[3].endsWith(w)))) L.say = L.say.replace(/(So <[^>]*>\d+<\/[a-z]+>) is/, `$1, the ${A(w)}, is`); return st; }
    if (new RegExp(`\\b${m[1]}\\b`, 'i').test(L.say.split(/<div|<p/)[0].replace(/<[^>]*>/g, ''))) return st;
    const i = L.say.search(/<(?:div|p|span) class="dm-why/), c = `${/true|false/i.test(m[1]) ? ' Circle' : ''} ${A(m[1])}.`; L.say = i < 0 ? L.say + c : L.say.slice(0, i) + c + L.say.slice(i); return st;
  }
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    try { ctx._P = P; } catch (e) { /* the problem as read (tests) */ }
    if (!Array.isArray(S0.tw) || !S0.tw.length) return null;
    let Q = null, M = null; const SMi = window.AwsajSM && window.AwsajSM.info(P), more = f => { try { return f(P, S0); } catch (e) { return null; } };
    // a missing number ("2 + __ = 5") or a number in ones and in tens: the plan that ends on that number
    if (/missing number|\bones tens\b/i.test(P.text || '') && S0.tw.length <= 5) { const z = more(extraProb); if (z && z.st && z.st.length >= 2 && z.st.length <= 6) return { eq: z.eq, steps: frameSteps(z.st) }; }
    M = more(runProb); if (M === 'no') { M = more(moreProb3); if (!M || M.again) return null; }
    if (SMi && !M) { const q = SMi.low; if (/tall one always holds more/.test(q)) { M = more(moreProb3); if (!M || M.again) return null; } const hv = window.AwsajSM.lower((SMi.how || []).join(' ')), cp = S0.tw.map(t => t.length); /* which holds more, with no cups counted: a tower of cubes says nothing about it */ if (/\b(?:holds?|hold) (?:more|the most)|capacity/.test(q) && !M && !/cups?\b|marbles|cubes/.test(q + hv) && !/count a: \d/.test(hv)) return null; const ca = hv.match(/count a: (\d+)\. count b: (\d+)/); if (ca && !(cp[0] === +ca[1] && cp[1] === +ca[2])) return null; if (/how many tens\? what number/.test(q) && window.AwsajTK.numsIn(hv).slice(-1)[0] !== cp.reduce((a, b) => a + b, 0)) return null; if (/length of a and b/.test(q) && cp.length < 2) return null; }
    if (!M) { Q = readProb(/the word is longer/i.test(P.text || '') ? Object.assign({}, P, { text: P.text.replace(/the word is longer/i, '') }) : P, S0); if (Q && Q.kind === 'count' && SMi && (/length of a and b/.test(SMi.low) || (!SMi.exact && !window.AwsajSM.agrees(SMi, Q.N)))) return null; }
    if (!Q && !M) { M = more(moreProb) || more(moreProb2) || more(moreProb3); if (M && M.again) { Q = M.again; M = null; } }
    // no plan yet: the second set of kinds (order, equal groups, halves, times as many, the mean ...)
    if (!Q && !M) {
      const plain = Object.assign({}, P, { text: String(P.text || '').replace(/MMake it.*?KKnow it/, ' ').replace(/ ?\bcm(?=\b|[A-Z])|cm³|centimet\w*/g, ' ') });
      if (/\balways holds?\b/i.test(P.text || '')) return null;      // "The tall one always holds more": a rule to test, not a count
      Q = (/\bcm|cm³/.test(P.text || '') ? readProb(plain, S0) : null) || extraProb(P, S0); if (!Q) return null;
      if (Q.st) return Q.st.length >= 2 && Q.st.length <= 6 ? { eq: Q.eq, steps: frameSteps(Q.st) } : null;
    }
    const E = TK.EQ, W = x => `<span class="eq-w">${x}</span>`, eqOp = '<span class="eq-op">=</span>';
    let st = null, eq = null;
    if (M) { st = M.st; eq = M.eq; const Z = st[st.length - 1].D; /* the last step has more words: a bigger picture without the note they repeat */ if (Z.note && /=/.test(Z.note.t)) Z.note = null; if (M.kind === 'fill') Z.T.forEach(t => t.cs.forEach(c => { if (c.lc !== 'b') c.l = ''; })); }
    else if (Q.kind === 'cmp') {
      st = cmpPlan(Q.h, Q.Q); const q = Q.Q, h = Q.h, F = FAM[q.fam || 'count'];
      if (q.kind === 'diff' || q.kind === 'tf') { const [a, b, r] = Q.eq; eq = done => `${E.g(a)}${E.op('-')}${E.g(b)}${eqOp}${E.a(r, done)}`; }
      else if (q.kind === 'which') { const a = q.big ? q.pair[0] : q.pair[1], o = q.big ? q.pair[1] : q.pair[0]; eq = done => `${E.a(h[a], done)}${W(`is ${q.big ? F.big : F.small} than`)}${E.g(h[o])}`; }
      else if (q.kind === 'word') { const si = q.subj, oi = 1 - si, d = h[si] - h[oi]; eq = done => `${E.g(h[si])}${W('is')}${E.a(d ? (d > 0 ? F.big : F.small) : 'the same as', done)}${d ? W('than') : ''}${E.g(h[oi])}`; }
      else if (q.kind === 'eqq') eq = done => `${E.g(h[0])}${W('and')}${E.g(h[1])}${W(q.dbl ? 'a double?' : 'equal?')}${E.a(h[0] === h[1] ? 'Yes' : 'No', done)}`;
      else if (q.kind === 'sign') eq = done => `${E.g(h[0])}${E.a(h[0] > h[1] ? '>' : h[0] < h[1] ? '<' : '=', done)}${E.g(h[1])}`;
      else if (q.kind === 'most') eq = done => `${h.map(v => E.g(v)).join(W(','))}${W(`${q.big ? F.most : F.least}:`)}${E.a(h[q.a], done)}`;
    } else if (Q.kind === 'shift') {
      st = shiftPlan(Q.N, Q.k, Q.more);
      eq = done => `${W(`${Q.k} ${Q.more ? 'more' : 'less'} than`)}${E.g(Q.N)}${eqOp}${E.a(Q.R, done)}`;
    } else if (Q.kind === 'odd') {
      st = oddPlan(Q.N, S0.tw.map(x => x.length));
      eq = done => `${W('Is')}${E.g(Q.N)}${W('odd or even?')}${E.a(Q.N % 2 ? 'odd' : 'even', done)}`;
    } else if (Q.kind === 'add') {
      st = addPlan(Q.a, Q.b, Q.words);
      eq = Q.dbl ? done => `${W('Double')}${E.g(Q.a)}${eqOp}${E.a(Q.R, done)}` : Q.words ? done => `${E.g(Q.a)}${W('and')}${E.g(Q.b)}${W('more')}${eqOp}${E.a(Q.R, done)}` : done => `${E.g(Q.a)}${E.op('+')}${E.g(Q.b)}${eqOp}${E.a(Q.R, done)}`;
    } else if (Q.kind === 'take') {
      st = takePlan(Q.a, Q.b);
      eq = done => `${E.g(Q.a)}${E.op('-')}${E.g(Q.b)}${eqOp}${E.a(Q.R, done)}`;
    } else if (Q.kind === 'count') {
      st = countPlan(Q.N, false); const N = Q.N, r = N % 10;
      eq = N > 10 && r ? done => `${E.g(N - r)}${W('and')}${E.g(r)}${W('more')}${eqOp}${E.a(N, done)}` : done => `${W('How many cubes?')}${E.a(N, done)}`;
    }
    if (!st || st.length < 2 || st.length > 6) return null;
    if (st.some(x => /NaN|undefined|null/.test(x.say))) return null;
    verdict(P, st);
    return { kind: M ? M.kind : Q.kind, eq, steps: frameSteps(st) };
  }
  // Try it: a picture made from the plan's last picture (a tap in Show me goes on from it)
  const fromDm = (s, D) => { let id = 0; s.tw = D.T.map(t => t.cs.filter(c => c.s !== 'off').map(c => ({ id: id++, b: c.s === 'left' ? 3 : c.b }))).filter((t, i, a) => t.length || a.length === 1); if (!s.tw.length) s.tw = [[]]; s.nid = id; s.col = {}; };

  const def = {
    key: 'cube', aliases: ['cubes'], title: 'Cubes', icon: '🧊', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-cube', fluid: 'both',
    titleFor: k => k === 'cubes' ? 'Cube towers' : 'Cubes',
    winW: (ctx, AW) => Math.min(AW * 0.55, Math.max(640, geo(ctx.s).W * 0.85 + 60)),
    init(cfg) {
      const raw = W2.list(cfg.towers), ans = num(cfg.answer, NaN), hide = new Set((Array.isArray(cfg.hide) ? cfg.hide : []).map(Number));
      let tw = raw.map((x, i) => { if (isQ(x)) { hide.add(i); return Number.isFinite(ans) ? clamp(Math.round(ans), 0, MAXH) : 0; } return clamp(int(x, 0), 0, MAXH); });
      if (!tw.length) { const n = int(cfg.n != null ? cfg.n : cfg.count, 0); tw = [n > 0 ? clamp(n, 1, MAXH) : 1]; }
      tw = tw.slice(0, 10); let id = 0;
      const cs = W2.list(cfg.colors).map(String), s = { tw: cs.length ? cs.slice(0, 10).map(t => t.slice(0, MAXH).split('').map(c => ({ id: id++, b: Math.max(0, 'brgyopk'.indexOf(c)) }))) : tw.map((h, i) => Array.from({ length: h }, () => ({ id: id++, b: i % TCOL.length }))), nid: 0 }; s.nid = id;
      // Try it (mockup E): every tower's count is "?" until tapped (the class counts the cubes); hq: the towers whose count is
      // the problem's answer (def.shows leaves them out until shown)
      s.rev = Object.fromEntries(Array.from({ length: 10 }, (x, i) => ['t' + i, false]));
      s.hq = [...hide];
      return s;
    },
    demo,
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.tw) || !s.tw.length) s.tw = [[]]; if (!Array.isArray(s.hq)) s.hq = []; s.nid = Math.max(s.nid || 0, ...s.tw.flat().map(c => c.id + 1), 0); },
    // the rebuild (mockup E): no Difference / Total readings under the picture (the set-ups never ask for them; a compare
    // problem's difference is its Show me); each tower's count is its "?" under the tower
    read: () => [],
    // what the model shows (tools_touch_test): a tower's cubes show its count (the class can count them), so every tower but
    // one whose count is the problem's answer (hq) until that count is shown
    shows(ctx) {
      const s = ctx.s, hq = new Set(s.hq || []), out = [];
      s.tw.forEach((t, i) => { if (!hq.has(i) || ctx.shown(tk(s, i))) out.push(String(t.length)); });
      return out;
    },
    // a tower whose count is the problem's answer (not a number it gives) shows "?" over it
    hideAnswer(cfg, A) {
      const tw = W2.list(cfg.towers); if (tw.length < 2) return cfg;
      const h = tw.map((x, i) => !isQ(x) && A.hit(int(x, -1)) ? i : -1).filter(i => i >= 0);
      if (h.length) cfg.hide = h;
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one tower a step (one tower: a few cubes a step), lit, with its count and the running total;
    // 2 towers end with the difference (the taller tower's extra cubes lit)
    steps(ctx) {
      const s = ctx.s, h = s.tw.map(t => t.length), T = h.length, out = [], cu = cs => cs.map(c => `[data-cube="${c.id}"] .cu-c`), pl = n => n === 1 ? 'cube' : 'cubes';
      if (T === 1) {
        const t = s.tw[0], per = Math.max(1, Math.ceil(t.length / 8));
        if (!t.length) return [{ say: 'There are no cubes.', hi: '[data-tower="0"] rect', run: S => { S.rev.n = true; } }];
        for (let j = 0; j < t.length; j += per) { const grp = t.slice(j, j + per), to = j + grp.length; out.push({ say: grp.length === 1 ? `${to}.` : `${grp.length} more. ${j} + ${grp.length} = ${to}.`, hi: cu(grp), run: null }); }
        out.push({ say: `There are ${t.length} ${pl(t.length)}.`, hi: '[data-tower="0"] rect', run: S => { S.rev.n = true; } });
        return out;
      }
      let tot = 0;
      s.tw.forEach((t, i) => { const was = tot; tot += t.length; out.push({ say: i ? `Tower ${i + 1}: ${t.length}. ${was} + ${t.length} = ${tot}${i === T - 1 ? ' in all' : ''}.` : `Tower 1: ${t.length} ${pl(t.length)}.`, hi: cu(t).concat(`[data-tower="${i}"] rect`), run: S => { S.rev['t' + i] = true; if (i === T - 1) S.rev.n = true; } }); });
      if (T === 2) {
        const [a, b] = h, big = a >= b ? 0 : 1, d = Math.abs(a - b);
        out.push({ say: d ? `${Math.max(a, b)} − ${Math.min(a, b)} = ${d}. Tower ${big + 1} has ${d} more.` : 'The towers are the same height. The difference is 0.', hi: d ? cu(s.tw[big].slice(Math.min(a, b))) : ['[data-tower="0"] rect', '[data-tower="1"] rect'], run: S => { S.rev.d = true; } });
      }
      return out;
    },
    // the picked tower (ctx.sel.tower), or the only tower
    pick(ctx) { const s = ctx.s, i = ctx.sel && ctx.sel.tower; return i != null && i < s.tw.length ? i : s.tw.length === 1 ? 0 : -1; },
    controls(ctx) {
      const s = ctx.s, T = s.tw.length, i = this.pick(ctx), keep = () => { ctx.sel = Object.assign({}, ctx.sel, { tower: i }); };
      const id = ctx.sel && ctx.sel.ids && ctx.sel.ids[0], f = id != null ? this.find(s, id) : null;
      return [
        { t: 'step', k: 'T', label: 'Towers', val: T, min: 1, max: 10, opt: true, inc: () => this.addTower(ctx), dec: () => this.dropTower(ctx) },
        i >= 0 ? { t: 'step', k: 'h', label: T === 1 ? 'Cubes' : `Tower ${i + 1}`, val: s.tw[i].length, html: ctx.shown(tk(s, i)) ? String(s.tw[i].length) : '?', min: 0, max: MAXH,
          inc: () => { keep(); return this.addTop(ctx, i); }, dec: () => { keep(); if (!s.tw[i].length) return false; delete s.col[s.tw[i].pop().id]; ctx.sel = { tower: i }; } } : null,
        f ? { t: 'btn', k: 'brk', label: 'Break the tower here', html: 'Break here', ic: 'brk', dis: f[1] === 0, why: 'This is the bottom cube: pick a cube higher up',
          run: () => { if (this.moveUp(ctx, id, s.tw.length) === false) return false; s.rev['t' + (s.tw.length - 1)] = true; if (s.tw.length === 2) s.rev.t0 = s.rev.t0 !== false; ctx.sel = { tower: s.tw.length - 1 }; } } : null,
        { t: 'btn', k: 'join', label: 'Join every tower into 1', ic: 'join', opt: true, dis: T < 2, why: 'There is only 1 tower', run: () => { const all = s.tw.flat(); if (all.length > MAXH) { ctx.toast(`Up to ${MAXH} cubes in a tower`); return false; } s.tw = [all]; ctx.sel = null; } },
        { t: 'btn', k: 'tidy', label: 'Take the empty towers away', ic: 'trash', opt: true, dis: T < 2 || !s.tw.some(t => !t.length), why: 'No tower is empty', run: () => { s.tw = s.tw.filter(t => t.length); if (!s.tw.length) s.tw = [[]]; ctx.sel = null; } },
      ];
    },
    setH(s, i, v) { const t = s.tw[i]; while (t.length < v) t.push({ id: s.nid++, b: t.length ? t[t.length - 1].b : i % TCOL.length }); while (t.length > v) delete s.col[t.pop().id]; },
    addTower(ctx) { const s = ctx.s; if (s.tw.length >= 10) { ctx.toast('Up to 10 towers'); return false; } s.tw.push([{ id: s.nid++, b: s.tw.length % TCOL.length }]); s.rev['t' + (s.tw.length - 1)] = true; if (s.tw.length === 2) s.rev.t0 = s.rev.t0 !== false; ctx.sel = { tower: s.tw.length - 1 }; },
    dropTower(ctx) { const s = ctx.s; if (s.tw.length < 2) { ctx.toast('Keep at least 1 tower'); return false; } s.tw.pop().forEach(c => delete s.col[c.id]); ctx.sel = null; },
    summary: ctx => { const s = ctx.s; return { towers: s.tw.map(t => t.length), total: cnt(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    colOf: (s, c) => s.col[c.id] || TCOL[c.b % TCOL.length],
    draw(ctx) {
      const { s, v } = ctx;
      // a tap in Show me leaves the steps keeping what shows: Try it goes on from the plan's picture
      if (s.dm && !(ctx.stp && ctx.stp.demo)) { fromDm(s, s.dm); delete s.dm; }
      // Show me: the plan's own picture, shaped to fill the room; the same picture is not drawn again (a glide in flight keeps
      // going), a new shape (the room changed under a glide) starts the glide again on the new picture
      if (s.dm) {
        const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, H = clamp(Math.round(DW * (rm.w > 40 && rm.h > 40 ? rm.h / rm.w : 0.6)), 420, 1300);
        ctx._dmH = H; const C = window.AwsajCount; { const D = s.dm; D.big = !!(C && s.cm && C.moving(ctx)) || !!ctx.tr && !!D.T && !D.pairs && !D.plus && !D.more && !D.ring && !D.note && !D.T.some(t => t.t || t.cs.some(c => c.s)); } const out = renderDemo(s.dm, H); if (C && s.cm && C.moving(ctx)) out.svg = out.svg.replace('</svg>', tryHits(ctx, H, C) + '</svg>');
        if (ctx._dmSvg !== out.svg || !ctx.svg()) {
          v.box.innerHTML = out.svg; ctx._dmSvg = out.svg;
        }
        size(ctx, out.W, out.H); return;
      }
      ctx._dmSvg = null;
      fitRoom(ctx);
      const G = geo(s), sel = new Set(ctx.sel && ctx.sel.ids || []), ts = ctx.sel && ctx.sel.tower;
      let g = `<rect class="w2-mat" data-mat="1" x="4" y="4" width="${G.W - 8}" height="${G.H - 8}" rx="18"/>`;
      s.tw.forEach((t, i) => {
        const x = G.tx(i);
        g += `<line class="cu-base" x1="${x - 10}" x2="${x + Q + 10}" y1="${G.base + 3}" y2="${G.base + 3}"/>`;
        t.forEach((c, j) => {
          const [cx, cy] = G.at(i, j);
          g += `<g class="cu-it${sel.has(c.id) ? ' sel' : ''}" data-cube="${c.id}"><rect class="w2-hit" x="${cx - 6}" y="${cy - 1}" width="${Q + 12}" height="${Q + 2}" rx="8"/>` +
            `<rect class="cu-c" x="${cx}" y="${cy}" width="${Q}" height="${Q}" rx="5" style="fill:${this.colOf(s, c)}"/><rect class="cu-top" x="${cx + 5}" y="${cy + 5}" width="${Q - 10}" height="9" rx="3"/><rect class="cu-side" x="${cx + Q - 11}" y="${cy + 5}" width="6" height="${Q - 10}" rx="3"/></g>`;
        });
        const n = t.length, lab = ctx.shown(tk(s, i));
        g += `<g data-tower="${i}" class="w2-q${lab ? ' on' : ''}"><rect x="${x - 6}" y="${G.base + 10}" width="${Q + 12}" height="46" rx="12"${ts === i ? ' style="stroke:var(--accent);stroke-width:5"' : ''}/>` +
          `<text x="${x + Q / 2}" y="${G.base + 34}" font-size="28" text-anchor="middle" dominant-baseline="middle" font-weight="700" class="${lab ? 'w2-ink' : 'hs-q'}">${lab ? n : '?'}</text></g>`;
      });
      // Try it (mockup E): a dashed place over each tower (tap: +1 cube); the place for a new tower shows only while a cube is
      // dragged there; two short hints on the right
      s.tw.forEach((t, i) => { if (t.length < MAXH) { const [ax, ay] = G.at(i, t.length); g += `<rect class="cu-add" data-add="${i}" x="${ax + 2}" y="${ay + 4}" width="${Q - 4}" height="${Q - 6}" rx="8"><title>Tap: 1 more cube</title></rect>`; } });
      const nx = G.tx(G.T), hy = G.base - Math.max(1, ...s.tw.map(t => t.length)) * Q;
      g += `<rect class="cu-slot cu-nw" data-new="1" x="${nx}" y="${G.base - Q * 3}" width="${Q}" height="${Q * 3}" rx="8"/>`;
      if (cnt(s) && G.T <= 6) {
        // right-aligned in the free column right of the last tower (a narrow tab keeps them in the picture)
        const hx = G.W - 12, fs = 20, y2 = Math.min(G.base - Q * 0.6, hy + Q * 2.6), T0 = (x, y, t) => `<text class="cu-hint" x="${x}" y="${y}" font-size="${fs}" text-anchor="end">${t}</text>`;
        g += T0(hx, hy + 4, 'tap ⬚:') + T0(hx, hy + 4 + fs * 1.2, '+1 cube') + T0(hx, y2, 'drag off:') + T0(hx, y2 + fs * 1.2, 'take away');
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${cnt(s)} cubes in ${s.tw.length} towers">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    find(s, id) { for (let i = 0; i < s.tw.length; i++) { const j = s.tw[i].findIndex(c => c.id === id); if (j >= 0) return [i, j]; } return null; },
    moveUp(ctx, id, to) {      // the cube and every cube above it go on top of tower `to` (to === towers: a new tower)
      const s = ctx.s, f = this.find(s, id); if (!f) return false; const [i, j] = f; if (i === to) return false;
      const stack = s.tw[i].splice(j);
      if (to >= s.tw.length) { if (s.tw.length >= 10) { s.tw[i].push(...stack); ctx.toast('Up to 10 towers'); return false; } s.tw.push(stack); }
      else { if (s.tw[to].length + stack.length > MAXH) { s.tw[i].push(...stack); ctx.toast(`Up to ${MAXH} cubes in a tower`); return false; } s.tw[to].push(...stack); }
    },
    take(ctx, ids) { const s = ctx.s; s.tw = s.tw.map(t => t.filter(c => !ids.includes(c.id))); ids.forEach(i => delete s.col[i]); },
    addTop(ctx, i) { const s = ctx.s; if (s.tw[i].length >= MAXH) { ctx.toast(`Up to ${MAXH} cubes in a tower`); return false; } s.tw[i].push({ id: s.nid++, b: s.tw[i].length ? s.tw[i][s.tw[i].length - 1].b : i % TCOL.length }); },
    parts: '[data-cube], [data-tower]',
    partLabel: (ctx, el) => el.dataset.cube ? 'A cube' : 'Tower ' + (+el.dataset.tower + 1),
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-cube]'); return c ? 'c' + c.dataset.cube : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!def.find(ctx.s, i)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    // a tap acts at once (no pop-up): a cube is picked (its tower's − / + and Break here), a count shows or hides, the dashed
    // place makes a new tower
    tap(ctx, el) {
      if (ctx.s.dm) return;          // the Show me picture is the plan's: Next / Back move it
      TK.closePops(); const s = ctx.s;
      const c = el.closest && el.closest('[data-cube]'), t = el.closest && el.closest('[data-tower]'), nw = el.closest && el.closest('[data-new]'), ad = el.closest && el.closest('[data-add]');
      if (ad) { const i = +ad.dataset.add; ctx.sel = null; return ctx.act(() => this.addTop(ctx, i)); }
      if (c) {
        const id = +c.dataset.cube, f = this.find(s, id); if (!f) return;
        ctx.sel = ctx.sel && ctx.sel.ids && ctx.sel.ids[0] === id ? null : { ids: [id], tower: f[0] }; return ctx.draw();
      }
      if (t) { const i = +t.dataset.tower, k = tk(s, i), on = ctx.shown(k); ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); return; }
      if (nw) return ctx.act(() => this.addTower(ctx));
      if (ctx.sel) { ctx.sel = null; ctx.draw(); }
    },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => { if (ctx.s.dm) return null; const c = el.closest && el.closest('[data-cube]'); return c ? { id: +c.dataset.cube } : null; },
        noRing: () => !!ctx.s.dm,
        lift: (ref, on) => { const s = ctx.s, f = this.find(s, ref.id); if (!f) return; s.tw[f[0]].slice(f[1]).forEach(c => { const el = v.box.querySelector(`[data-cube="${c.id}"]`); if (el) el.classList.toggle('sel', on); }); },
        over: (ref, p) => { const s = ctx.s, f = this.find(s, ref.id), w = where(ctx, p), n = s.tw[f[0]].length - f[1];
          v.box.querySelector('.cu-slot').classList.toggle('hi', w === s.tw.length);
          return w === -2 ? { text: n > 1 ? `Take ${n} cubes away` : 'Take it away' } : w === f[0] ? null : w === s.tw.length ? { text: 'Make a new tower', go: true } : { text: `Put ${W2.plural(n, 'cube')} on tower ${w + 1}`, go: true }; },
        drop: (ref, p) => { const s = ctx.s, f = this.find(s, ref.id), w = where(ctx, p); if (!f || w === f[0]) return ctx.draw();
          ctx.sel = null;
          if (w === -2) return ctx.act(() => this.take(ctx, s.tw[f[0]].slice(f[1]).map(c => c.id)));
          const nw = w === s.tw.length; ctx.act(() => { if (this.moveUp(ctx, ref.id, w) === false) return false; if (nw) s.rev['t' + w] = true; }); },
        // a ring round cubes joins them into 1 tower at once (where the first of them is)
        ring: ids => { const s = ctx.s; ctx.sel = null; if (ids.length < 2) { ctx.toast('Draw a ring around 2 or more cubes to join them'); return ctx.draw(); }
          ctx.act(() => {
            const ord = s.tw.flat().filter(c => ids.includes(c.id)), to = this.find(s, ord[0].id)[0];
            if (s.tw[to].filter(c => !ids.includes(c.id)).length + ord.length > MAXH) { ctx.toast(`Up to ${MAXH} cubes in a tower`); return false; }
            s.tw = s.tw.map(t => t.filter(c => !ids.includes(c.id))); s.tw[to].push(...ord); ctx.toast(`${ord.length} cubes in 1 tower`);
          }); },
        inside: r => { const s = ctx.s, G = geo(s), ids = []; s.tw.forEach((t, i) => t.forEach((c, j) => { const [x, y] = G.at(i, j), inn = W1.inRect(r, x + Q / 2, y + Q / 2); const el = v.box.querySelector(`[data-cube="${c.id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(c.id); })); return ids; },
        good: ids => ids.length > 1,
      });
    },
    cubeC(ctx, i, j) { const G = geo(ctx.s), [x, y] = G.at(i, j); return P2S(ctx, x + Q / 2, y + Q / 2); },
    newC(ctx) { const G = geo(ctx.s); return P2S(ctx, G.tx(G.T) + Q / 2, G.base - Q * 1.5); },
    addC(ctx, i) { const G = geo(ctx.s), [x, y] = G.at(i, ctx.s.tw[i].length); return P2S(ctx, x + Q / 2, y + Q / 2); },
    help: [
      { demo: 'drag', say: 'Drag a cube onto another tower. The cubes above it come too.', show: ctx => { const s = ctx.s, j = Math.max(0, s.tw[0].length - 1); return { pts: [def.cubeC(ctx, 0, j), s.tw.length > 1 ? def.cubeC(ctx, 1, s.tw[1].length) : def.newC(ctx)] }; } },
      { demo: 'tap', say: 'Tap a cube to pick it. Then use − and + under the picture, or Break here.', show: ctx => ({ tap: true, pts: [def.cubeC(ctx, 0, Math.max(0, ctx.s.tw[0].length - 1))] }) },
      { demo: 'tap', say: 'Tap the dashed box over a tower to put 1 more cube on it.', show: ctx => ({ tap: true, pts: [def.addC(ctx, 0)] }) },
      { demo: 'drag', say: 'Drag a cube off the mat to take it away.', show: ctx => { const s = ctx.s, j = Math.max(0, s.tw[0].length - 1), G = geo(s); return { pts: [def.cubeC(ctx, 0, j), P2S(ctx, G.tx(0) + Q / 2, -Q)] }; } },
      { demo: 'circle', say: 'Draw a ring around cubes to join them into 1 tower.', show: ctx => { const G = geo(ctx.s); return { pts: ellipse(ctx, G.tx(0) + Q * 1.2, G.base - Q * 1.5, Q * 2.2, Q * 1.8) }; } },
      { demo: 'field', say: 'Tap a ? to see how many cubes.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]') || elC(ctx, '[data-tower="0"]')] }) },
    ],
    tips: ['Ask "Which tower is taller? How many more?" Line the towers up at the bottom, then look at the difference.',
      'Break a tower of 10 into 6 and 4 (tap a cube, then Break here) to show a number bond; join them again with a ring.',
      'Each tower starts in its own color, so a moved cube shows where it came from.',
      'Tap the dashed box over a tower for 1 more cube; drag a cube off the mat to take it away. Drag cubes to the right of the last tower for a new tower.',
      'The gear has Towers − and +, Join every tower into 1 and Take the empty towers away.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), j = Math.max(0, ctx.s.tw[0].length - 1), [x, y] = G.at(0, j); return R2S(ctx, x, y, Q, Q); }, say: 'Tap a cube to pick it, then use − and + under the picture.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.at(0, ctx.s.tw[0].length); return R2S(ctx, x, y, Q, Q); }, say: 'Tap the dashed box to put 1 more cube on the tower.', side: 'right' },
      HELPBTN],
    geo, cnt, TCOL,
  };
  if (window.AwsajWork) window.AwsajWork.tool(def);
  TK.define(def);
})();
