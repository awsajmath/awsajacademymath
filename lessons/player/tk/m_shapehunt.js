/* Kit tool: shapehunt (Shape hunt). New tool (Job 3, 13 Dec; design: Fable 5.2 brief 3). Home tool: tk/shapes3d.js (look only;
   the 3D shapes are drawn at run time by tools3d.js: window.AwsajTools3d.solid / render3, and its 2D shapes by shape2).
   What it does: real things on top (a dice, a box, a tin, a party hat, a ball ...; a plate, a clock, a pizza slice in 2D), the
   shapes with their names underneath. Match each thing to its shape, or find the things that are a cube. Tap a thing = the
   shape's outline is drawn over it (overlay), so the class sees the faces fit.
   Why it was made: 481 lesson set-ups (22 lessons) name shapehunt, and the 3D shapes tool has no real things to match.
   Set-up keys: { mode: '3d' | '2d', shapes: [names], objects: [things], overlay: true (the outlines start on), ask: shape }.
   A box takes the shape the lesson pairs it with: with a square pyramid (and no rectangular prism) it is a pyramid-shaped box;
   with a cube and a rectangular prism and "box, dice", the dice is the cube and the box the rectangular prism. A party hat is
   a cone with no base. "cuboid" shows as "rectangular prism" (US).
   Touch (Try it): drag a thing onto its shape (it snaps under the shape; a wrong drop slides back, no red). One shape (or an
   ask): tap each thing that is that shape (blue ring). Tap a thing = its shape outline shows over it (tap again: hides).
   Show me: look at the thing, draw the shape over it (the faces), the thing is a ... (blue). No Show me with no things. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f', BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0';
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const B = x => `<b>${esc(x)}</b>`;
  const lc = w => String(w == null ? '' : w).trim().toLowerCase();
  const cap = w => String(w).charAt(0).toUpperCase() + String(w).slice(1);
  const aan = w => (/^[aeiou]/i.test(w) ? 'an ' : 'a ') + w;
  const T3 = () => window.AwsajTools3d || {};
  const D2R = Math.PI / 180, YAW = -32 * D2R, PITCH = 22 * D2R;
  const US = t => String(t).replace(/\b(?:cuboid|rectangular prism)\b/gi, 'rectangular prism');
  const SW = `stroke="${INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"`;

  /* ---------------- which shape each thing is */
  const OBJ3 = { dice: 'cube', die: 'cube', ball: 'sphere', orange: 'sphere', globe: 'sphere', tin: 'cylinder', can: 'cylinder', drum: 'cylinder', 'castle tower': 'cylinder',
    'party hat': 'cone', 'ice cream cone': 'cone', 'traffic cone': 'cone', 'cereal box': 'cuboid', book: 'cuboid', brick: 'cuboid', tent: 'triangular prism' };
  const OBJ2 = { plate: 'circle', clock: 'circle', coin: 'circle', wheel: 'circle', 'pizza slice': 'triangle', sign: 'triangle', door: 'rectangle', book: 'rectangle', window: 'rectangle', 'pizza': 'circle' };
  const BOXPREF = ['cuboid', 'square pyramid', 'triangular prism', 'triangular pyramid', 'hexagonal prism', 'cube'];
  const key3 = n => { const m = T3().solid ? T3().solid(n) : null; return m ? m.key : lc(n); };
  const key2 = n => lc(n).replace(/^(regular|equilateral) /, '');
  function parse(cfg) {
    const dim = lc(cfg.mode) === '2d' ? '2d' : '3d';
    const names = (Array.isArray(cfg.shapes) ? cfg.shapes : cfg.shapes ? [cfg.shapes] : ['cube']).map(String).slice(0, 5);
    const shapes = names.map(n => ({ name: n, key: dim === '3d' ? key3(n) : key2(n) }));
    const objs = (Array.isArray(cfg.objects) ? cfg.objects : []).map(String).slice(0, 6).map(n => ({ name: n, want: -1, at: -1, kind: null }));
    const has = k => shapes.findIndex(sh => sh.key === k);
    const fit2 = k => shapes.findIndex(sh => sh.key === k || (k === 'triangle' && /triangle/.test(sh.key)) || (k === 'rectangle' && sh.key === 'square' && has('rectangle') < 0));
    objs.forEach(o => {
      const n = lc(o.name);
      if (dim === '2d') { o.kind = OBJ2[n] || 'rectangle'; o.want = fit2(o.kind); return; }
      if (n === 'box') return;
      o.kind = OBJ3[n] || 'cuboid'; o.want = has(o.kind);
    });
    // a box: the shape the lesson pairs it with (a shape no other thing has taken)
    objs.forEach(o => {
      if (dim !== '3d' || lc(o.name) !== 'box') return;
      const taken = objs.filter(x => x !== o && x.want >= 0).map(x => shapes[x.want].key);
      const k = BOXPREF.find(b => has(b) >= 0 && !taken.includes(b)) || BOXPREF.find(b => has(b) >= 0 && b !== 'cube') || 'cuboid';
      o.kind = k; o.want = has(k); if (/pyramid/.test(k)) o.name = 'tent';
    });
    let ask = cfg.ask ? shapes.findIndex(sh => sh.key === (dim === '3d' ? key3(cfg.ask) : key2(cfg.ask))) : -1;
    if (ask < 0 && shapes.length === 1 && objs.length) ask = 0;
    const ov = {}; if (cfg.overlay && objs.length) objs.forEach((o, i) => { ov[i] = true; });
    return { dim, shapes, objs, ask, ov, ovStart: !!cfg.overlay, picked: {}, lit: [], litS: [], fin: false, look: -1 };
  }

  /* ---------------- drawing: the shapes (tools3d at run time) */
  const so0 = () => ({ yaw: YAW, pitch: PITCH, fm: [], em: [], vm: [] });
  function solidAt(key, cx, cy, sz, color, o = {}) {
    const m = T3().solid ? T3().solid(key) : null; if (!m || !T3().render3) return `<rect x="${cx - sz / 3}" y="${cy - sz / 3}" width="${sz * 0.66}" height="${sz * 0.66}" fill="${color}" ${SW}/>`;
    const c0 = m.color; m.color = color || c0;
    const sc = m.sphere ? sz / (2 * 0.8 * 1.08) : sz / (2 * m.maxR * 1.06);
    const g = T3().render3(m, so0(), cx, cy, sc); m.color = c0;
    return `<g pointer-events="none"${o.op != null ? ` opacity="${o.op}"` : ''}>${g}${o.pips ? pips(m, cx, cy, sc) : ''}</g>`;
  }
  // the dots of a dice on its faces at the front (the cube turned as tools3d turns it)
  function pips(m, cx, cy, s) {
    const rot = p => { const cyw = Math.cos(YAW), syw = Math.sin(YAW), x1 = p[0] * cyw + p[2] * syw, z1 = -p[0] * syw + p[2] * cyw, cp = Math.cos(PITCH), sp = Math.sin(PITCH); return [x1, p[1] * cp - z1 * sp, p[1] * sp + z1 * cp]; };
    const R = m.V.map(rot), S = R.map(p => [cx + s * p[0], cy - s * p[1]]), PAT = [[[0.5, 0.5]], [[0.28, 0.28], [0.72, 0.72]], [[0.25, 0.25], [0.5, 0.5], [0.75, 0.75]]];
    let g = '', k = 0;
    m.F.forEach(f => {
      const ps = f.v.map(i => R[i]), c = ps.reduce((a, p) => [a[0] + p[0] / 4, a[1] + p[1] / 4, a[2] + p[2] / 4], [0, 0, 0]);
      if (c[2] < 0.05 || k > 2) return;
      const [a, b, cc, d] = f.v.map(i => S[i]), at = (u, v) => [0, 1].map(j => a[j] * (1 - u) * (1 - v) + b[j] * u * (1 - v) + cc[j] * u * v + d[j] * (1 - u) * v);
      PAT[k].forEach(([u, v]) => { const p = at(u, v); g += `<circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="${(s * 0.09).toFixed(1)}" fill="${INK}"/>`; });
      k++;
    });
    return g;
  }
  function shape2At(name, cx, cy, sz, o = {}) {
    const sh = T3().shape2 ? T3().shape2(name) : null;
    const poly = sh ? sh.poly : [[-1, -1], [1, -1], [1, 1], [-1, 1]], k = sz * 0.46;
    return `<polygon points="${poly.map(p => `${(cx + p[0] * k).toFixed(1)},${(cy + p[1] * k).toFixed(1)}`).join(' ')}" fill="${o.fill || '#cfe3f7'}" stroke="${o.stroke || INK}" stroke-width="${o.sw || 4}" stroke-linejoin="round"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''} pointer-events="none"/>`;
  }
  const SOLIDC = { cube: '#7fb3e6', cuboid: '#8fd19e', 'square pyramid': '#f6c26b', 'triangular pyramid': '#f4a6a0', 'triangular prism': '#c9a8f0', 'hexagonal prism': '#7fd3cc', cylinder: '#f7a8c8', cone: '#ffb877', sphere: '#9cc7ef' };

  /* ---------------- drawing: the real things (a box sz x sz, centre cx, cy) */
  function objSVG(o, cx, cy, sz) {
    const n = lc(o.name), x = cx - sz / 2, y = cy - sz / 2, k = sz / 100, box = (inner) => `<svg x="${x}" y="${y}" width="${sz}" height="${sz}" viewBox="0 0 100 100" overflow="visible" pointer-events="none">${inner}</svg>`;
    if (n === 'dice' || n === 'die') return solidAt('cube', cx, cy, sz * 0.92, '#ffffff', { pips: true });
    if (n === 'box') return solidAt(o.kind || 'cuboid', cx, cy, sz * 0.92, '#d9a05b');
    if (n === 'cereal box') return solidAt('cuboid', cx, cy, sz * 0.92, '#f5c518');
    if (n === 'book' && o.dim !== '2d') return solidAt('cuboid', cx, cy, sz * 0.92, '#4a90e2');
    if (n === 'brick') return solidAt('cuboid', cx, cy, sz * 0.92, '#c0504d');
    if (n === 'tent') return solidAt(o.kind || 'triangular prism', cx, cy, sz * 0.92, '#3fae5a');
    const ICON = {
      tin: `<path d="M20 22 V 82 A 30 9 0 0 0 80 82 V 22" fill="#b8c2cc" ${SW}/><path d="M20 40 H 80 V 66 H 20 Z" fill="#e53935" stroke="none"/><path d="M20 40 H 80 M20 66 H 80" stroke="${INK}" stroke-width="2"/><ellipse cx="50" cy="22" rx="30" ry="9" fill="#dfe5ea" ${SW}/>`,
      can: null,
      drum: `<path d="M16 34 V 76 A 34 10 0 0 0 84 76 V 34" fill="#e53935" ${SW}/><path d="M16 34 L 32 80 L 50 36 L 68 80 L 84 34" fill="none" stroke="#fff" stroke-width="3"/><ellipse cx="50" cy="34" rx="34" ry="10" fill="#fff4e0" ${SW}/><path d="M30 8 L 46 30 M70 8 L 54 30" stroke="#8a5a2b" stroke-width="4" stroke-linecap="round"/>`,
      'castle tower': `<path d="M24 26 V 92 H 76 V 26" fill="#cfc6b8" ${SW}/><path d="M24 26 h10 v-10 h8 v10 h8 v-10 h8 v10 h8 v-10 h10 v10" fill="#cfc6b8" ${SW}/><path d="M44 92 V 74 a 6 6 0 0 1 12 0 V 92" fill="#8a5a2b" ${SW}/><rect x="45" y="40" width="10" height="14" rx="5" fill="#3a4654"/>`,
      'party hat': `<path d="M50 8 L 78 88 Q 50 96 22 88 Z" fill="#8e5bd6" ${SW}/><path d="M38 42 L 64 50 M30 66 L 72 76" stroke="#f5c518" stroke-width="5" stroke-linecap="round"/><circle cx="50" cy="8" r="7" fill="#f5c518" ${SW}/>`,
      'ice cream cone': `<path d="M30 40 L 50 94 L 70 40 Z" fill="#e8b973" ${SW}/><path d="M36 50 L 62 62 M40 64 L 58 74 M62 50 L 38 62" stroke="#b07d3c" stroke-width="2"/><circle cx="50" cy="32" r="22" fill="#f7a8c8" ${SW}/>`,
      'traffic cone': `<path d="M50 8 L 74 84 H 26 Z" fill="#f28c28" ${SW}/><path d="M38 44 h24 l5 14 h-34z" fill="#fff"/><rect x="16" y="84" width="68" height="10" rx="3" fill="#f28c28" ${SW}/>`,
      ball: `<circle cx="50" cy="52" r="38" fill="#e53935" ${SW}/><path d="M12 52 Q 50 70 88 52" fill="none" stroke="#fff" stroke-width="6"/><path d="M50 14 Q 34 52 50 90" fill="none" stroke="#f5c518" stroke-width="5"/>`,
      orange: `<circle cx="50" cy="54" r="36" fill="#f28c28" ${SW}/><path d="M50 18 q 4 -10 14 -10" fill="none" stroke="#5a3a1a" stroke-width="4"/><path d="M54 16 q 14 -8 22 2 q -12 6 -22 -2" fill="#3fae5a" ${SW}/><circle cx="38" cy="44" r="2" fill="#c96a10"/><circle cx="60" cy="62" r="2" fill="#c96a10"/><circle cx="46" cy="70" r="2" fill="#c96a10"/>`,
      globe: `<circle cx="50" cy="50" r="38" fill="#4a90e2" ${SW}/><path d="M30 30 q 10 -6 18 4 q -4 12 -14 10 z M56 56 q 14 -4 16 10 q -10 10 -18 0 z" fill="#3fae5a"/>`,
      plate: `<circle cx="50" cy="50" r="42" fill="#fff" ${SW}/><circle cx="50" cy="50" r="28" fill="#f3f5f8" stroke="#b9c2cc" stroke-width="3"/>`,
      clock: `<circle cx="50" cy="50" r="42" fill="#fff" ${SW}/>` + Array.from({ length: 12 }, (_, i) => `<path d="M50 12 v7" stroke="${INK}" stroke-width="3" transform="rotate(${i * 30} 50 50)"/>`).join('') + `<path d="M50 50 V 26 M50 50 L 66 58" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`,
      coin: `<circle cx="50" cy="50" r="38" fill="#f5c518" ${SW}/><circle cx="50" cy="50" r="28" fill="none" stroke="#d4a514" stroke-width="3"/>`,
      'pizza slice': `<path d="M50 92 L 12 16 Q 50 2 88 16 Z" fill="#f5c518" ${SW}/><path d="M12 16 Q 50 2 88 16" fill="none" stroke="#c98a4a" stroke-width="9" stroke-linecap="round"/><circle cx="42" cy="34" r="6" fill="#e53935"/><circle cx="60" cy="40" r="6" fill="#e53935"/><circle cx="50" cy="62" r="5" fill="#e53935"/>`,
      sign: `<rect x="46" y="66" width="8" height="30" fill="#8a93a0"/><path d="M50 8 L 90 72 H 10 Z" fill="#f5c518" ${SW}/><path d="M50 30 V 52" stroke="${INK}" stroke-width="7" stroke-linecap="round"/><circle cx="50" cy="62" r="4" fill="${INK}"/>`,
      door: `<rect x="24" y="6" width="52" height="90" rx="3" fill="#a0522d" ${SW}/><circle cx="66" cy="54" r="4" fill="#f5c518"/><rect x="32" y="16" width="36" height="28" fill="none" stroke="#7a3f22" stroke-width="3"/>`,
      book: `<rect x="18" y="12" width="64" height="80" rx="4" fill="#4a90e2" ${SW}/><rect x="18" y="12" width="10" height="80" fill="#2f6fbd"/><rect x="38" y="30" width="34" height="10" rx="3" fill="#fff"/>`,
      window: `<rect x="14" y="20" width="72" height="60" fill="#dff1ff" ${SW}/><path d="M50 20 V 80 M14 50 H 86" stroke="${INK}" stroke-width="3"/>`,
      wheel: `<circle cx="50" cy="50" r="40" fill="#3a4654" ${SW}/><circle cx="50" cy="50" r="16" fill="#cfd6de" ${SW}/>`,
      pizza: `<circle cx="50" cy="50" r="42" fill="#f5c518" ${SW}/><circle cx="50" cy="50" r="42" fill="none" stroke="#c98a4a" stroke-width="7"/><circle cx="38" cy="40" r="6" fill="#e53935"/><circle cx="62" cy="58" r="6" fill="#e53935"/>`,
    };
    ICON.can = ICON.tin;
    if (ICON[n]) return box(ICON[n]);
    // a thing with no picture: its shape (or a box) in grey, with its word under it
    return o.kind && o.dim !== '2d' ? solidAt(o.kind, cx, cy, sz * 0.9, '#d5dae1') : box(`<rect x="14" y="14" width="72" height="72" rx="10" fill="#eef1f5" ${SW}/>`);
  }
  // the shape's outline over a thing (orange: the change); a party hat is a cone with no base: the cone still fits
  function overlaySVG(s, o, cx, cy, sz) {
    // one shape asked: that shape over every thing (does it fit?); else the thing's own shape
    const k = s.ask >= 0 ? s.shapes[s.ask].key : o.kind;
    if (k == null) return '';
    if (s.dim === '2d') return shape2At(k, cx, cy, sz * 0.86, { fill: 'none', stroke: C_OB, sw: 6, dash: '12 7' });
    return solidAt(k, cx, cy, sz * 0.92, '#f6a35a', { op: 0.5 });
  }

  /* ---------------- geometry */
  function geo(s) {
    const no = s.fin && s.ask < 0 && s.objs.every(o => o.at >= 0) ? 0 : s.objs.length, ns = s.shapes.length, W = Math.max(600, Math.min(980, Math.max(no * 190, ns * 270) + 60));
    const ow = no ? Math.min(160, (W - 40) / no - 18) : 0, og = no ? (W - no * ow) / (no + 1) : 0;
    const top = 16, oh = ow + 34, sy = no ? top + oh + 50 : 30;
    const sw = Math.min(no ? 230 : 260, (W - 40) / ns - 20), sg = (W - ns * sw) / (ns + 1), sh = sw + 40;
    const tray = s.objs.length && !(s.ask >= 0) ? 92 : 0;
    return { W, H: sy + sh + tray + 20, no, ns, ow, oh, top, sy, sw, sh, tray,
      obj: i => [og + i * (ow + og), top], shp: j => [sg + j * (sw + sg), sy], slot: (j, k) => [sg + j * (sw + sg) + 10 + k * 78, sy + sh + 6] };
  }

  const def = {
    key: 'shapehunt', title: 'Shape hunt', icon: '🔎', place: 'tab', kit: 'Shapes', headH: 0, winId: 'p-shapehunt', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.7, 1040),
    init(cfg) { const s = parse(cfg || {}); s.k = (cfg || {}).k; s.rev = {}; return s; },
    fix(ctx) { const s = ctx.s; s.lit = s.lit || []; s.litS = s.litS || []; s.ov = s.ov || {}; s.picked = s.picked || {}; s.rev = s.rev || {}; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    read() { return []; },
    controls(ctx) {
      const s = ctx.s;
      return [{ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const n = JSON.parse(ctx.start || 'null'); if (n) Object.keys(n).forEach(k => { if (k !== 'ink') s[k] = n[k]; }); s.all = false; } }];
    },
    shows(ctx) {
      const s = ctx.s, out = s.shapes.map(sh => US(sh.key)).concat(s.objs.map(o => o.name));
      return out;
    },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx, P) { const s0 = JSON.parse(ctx.start || 'null'), p = s0 ? plan(s0, P) : null, SM = window.AwsajSM; if (!p || !SM) return p; const d = SM.demo(ctx, Object.assign(p, { kind: s0.ask >= 0 ? 'find' : 'match' })); return d && Object.assign(d, { hidden: true }); },
    draw(ctx) {
      const s = ctx.s, G = geo(s); let g = '';
      s.objs.forEach(o => { o.dim = s.dim; });
      // the shapes, their names, the place under each for the things that match
      s.shapes.forEach((sh, j) => {
        const [x, y] = G.shp(j), cx = x + G.sw / 2, cy = y + G.sw / 2 + 4, lit = s.litS.includes(j), isA = s.fin && s.ask === j;
        g += `<g data-s="${j}"><rect class="w2-hit" x="${x}" y="${y}" width="${G.sw}" height="${G.sh + G.tray}" rx="18" fill="${lit ? C_Y : '#f7f9fb'}" stroke="${isA ? BLUE : lit ? C_YB : '#d5dae1'}" stroke-width="${isA ? 5 : 2.5}"/>` +
          (s.dim === '3d' ? solidAt(sh.key, cx, cy, G.sw * 0.82, SOLIDC[sh.key] || '#9cc7ef') : shape2At(sh.key, cx, cy, G.sw * 0.78, { fill: ['#cfe3f7', '#d9f0d3', '#fff0b8', '#fbd9cf', '#e4d9f7'][j % 5] })) +
          `<text x="${cx}" y="${y + G.sh - 10}" text-anchor="middle" font-size="${Math.min(26, G.sw / (US(sh.key).length * 0.55))}" font-weight="800" fill="${isA ? BLUE : INK}" pointer-events="none">${esc(US(sh.key))}</text>` +
          (G.tray ? `<rect x="${x + 6}" y="${y + G.sh + 2}" width="${G.sw - 12}" height="${G.tray - 10}" rx="12" fill="#fff" stroke="#c9ced6" stroke-width="2" stroke-dasharray="7 6" pointer-events="none"/>` : '') + '</g>';
      });
      // the things: on top, or small in their shape's place once matched
      const cnt = s.shapes.map(() => 0);
      s.objs.forEach((o, i) => {
        const [ox, oy] = G.obj(i), placed = o.at >= 0;
        if (placed) {
          if (G.no) g += `<rect x="${ox}" y="${oy}" width="${G.ow}" height="${G.oh}" rx="16" fill="none" stroke="#d5dae1" stroke-width="2" stroke-dasharray="7 6"/>`;
          const k = cnt[o.at]++, [sx, sy] = G.slot(o.at, k), z = 72;
          g += `<g data-o="${i}"><rect class="w2-hit" x="${sx}" y="${sy}" width="${z}" height="${z}" rx="10" fill="#fff" stroke="${s.fin ? BLUE : C_OB}" stroke-width="${s.fin ? 4 : 3}"/>${objSVG(o, sx + z / 2, sy + z / 2, z - 10)}</g>`;
          return;
        }
        const cx = ox + G.ow / 2, cy = oy + G.ow / 2, lit = s.look === i || s.lit.includes(i), pick = s.picked[i];
        // one thing and one shape: the shape is the answer, so the thing stays the given (yellow, dark name)
        const given = s.ask >= 0 && s.objs.length === 1 && (s.fin || pick), isA = !given && ((s.fin && s.ask >= 0 && o.want === s.ask) || pick);
        g += `<g data-o="${i}"><rect class="w2-hit" x="${ox}" y="${oy}" width="${G.ow}" height="${G.oh}" rx="16" fill="${lit || given ? C_Y : '#fff'}" stroke="${isA ? BLUE : lit || given ? C_YB : '#b9c2cc'}" stroke-width="${isA ? 6 : given ? 4 : 2.5}"/>` +
          objSVG(o, cx, cy, G.ow * 0.86) + (s.ov[i] ? overlaySVG(s, o, cx, cy, G.ow * 0.86) : '') +
          `<text x="${cx}" y="${oy + G.oh - 12}" text-anchor="middle" font-size="${Math.min(22, G.ow / (o.name.length * 0.55))}" font-weight="800" fill="${isA ? BLUE : INK}" pointer-events="none">${esc(o.name)}</text></g>`;
      });
      if (G.no) g += `<path d="M24 ${G.sy - 26} H ${G.W - 24}" stroke="#e5e8ec" stroke-width="3"/>`;
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Shape hunt">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    parts: '[data-o], [data-s]',
    partLabel: (ctx, el) => el.dataset.o != null ? 'A thing: ' + ctx.s.objs[+el.dataset.o].name : 'A shape',
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, q = x => el.closest && el.closest(x);
      const o = q('[data-o]'), sh = q('[data-s]');
      if (o) {
        const i = +o.dataset.o, ob = s.objs[i];
        if (ob.at >= 0) return ctx.act(() => { ob.at = -1; });
        if (s.ask >= 0) return ctx.act(() => {
          if (ob.want === s.ask) { s.picked[i] = !s.picked[i]; if (!s.picked[i]) delete s.picked[i]; s.ov[i] = !!s.picked[i] || s.ovStart; }
          else { s.ov[i] = !s.ov[i]; ctx.toast && ctx.toast(`The ${ob.name} is not ${aan(US(s.shapes[s.ask].key))}.`); }
        });
        return ctx.act(() => { s.ov[i] = !s.ov[i]; });
      }
      if (sh) { const j = +sh.dataset.s; return ctx.act(() => { const k = s.litS.indexOf(j); if (k >= 0) s.litS.splice(k, 1); else s.litS.push(j); }); }
    },
    mount(ctx) {
      if (!window.AwsajW1 || !window.AwsajW1.gestures) return;
      const near = p => { const s = ctx.s, G = geo(s); if (p[1] < G.sy - 30) return -1; return s.shapes.findIndex((_, j) => { const [x] = G.shp(j); return p[0] >= x - 10 && p[0] <= x + G.sw + 10; }); };
      window.AwsajW1.gestures(ctx, {
        grab: el => { const o = el.closest && el.closest('[data-o]'); return o ? { i: +o.dataset.o } : null; },
        over: (ref, p) => { const j = near(p); return { text: j < 0 ? '' : US(ctx.s.shapes[j].key), go: j >= 0 }; },
        drop: (ref, p) => {
          const s = ctx.s, j = near(p), ob = s.objs[ref.i];
          if (j < 0 || ob.want !== j) { if (j >= 0 && ctx.toast) ctx.toast(`Look again. Is the ${ob.name} ${aan(US(s.shapes[j].key))}?`); return ctx.draw(); }
          ctx.act(() => { if (s.ask >= 0) { s.picked[ref.i] = true; s.ov[ref.i] = true; } else ob.at = j; });
        },
        noRing: () => true,
      });
    },
    summary: ctx => { const s = ctx.s; return { dim: s.dim, shapes: s.shapes.map(x => x.key), matched: s.objs.filter(o => o.at >= 0).length, picked: Object.keys(s.picked).length }; },
    help: [{ demo: 'drag', say: 'Drag each thing onto its shape. Tap a thing to see the shape over it.', show: () => ({ pts: [] }) }],
    tips: ['Ask "How do you know the dice is a cube?" (6 square faces).', 'Hunt in the classroom: find something that is a cylinder.', 'Turn a real box to show every face.'],
    coach: [HELPBTN],
    parse, geo,
  };

  /* ---------------- Show me */
  const FACES = { cube: '6 square faces', cuboid: '6 rectangle faces', 'square pyramid': 'a square face and 4 triangle faces', 'triangular pyramid': '4 triangle faces',
    'triangular prism': '2 triangle faces and 3 rectangle faces', 'hexagonal prism': '2 hexagon faces and 6 rectangle faces', cylinder: '2 circle faces and a curved surface',
    cone: 'a circle face and a point', sphere: 'a curved surface all around', circle: '1 curved side and no corners', triangle: '3 sides and 3 corners',
    rectangle: '4 sides and 4 square corners', square: '4 equal sides', semicircle: 'a curved side and a straight side', pentagon: '5 sides', hexagon: '6 sides' };
  const facesOf = (k, obj) => k === 'cone' && /hat/.test(lc(obj)) ? 'a point and a curved surface' : FACES[k] || (/triangle/.test(k) ? FACES.triangle : 'the same faces');
  const why = (k, obj, many) => k === 'sphere' ? (many ? 'They are round all over.' : 'It is round all over.') : `${many ? 'They have' : 'It has'} ${facesOf(k, obj)}.`;
  const EQ = TK.EQ;
  const uniq = a => a.length > 1 && a.every(x => x === a[0]) ? [`${a.length} ${plural(a[0])}`] : a;
  const names = a => a.length === 1 ? `the ${a[0]}` : a.slice(0, -1).map(x => `the ${x}`).join(', ') + ` and the ${a[a.length - 1]}`;
  const plural = w => /s$/.test(w) ? w : w + 's';
  /* the problem's own question: one shape by name ("Circle the cone"), a property ("Which one rolls?"), true or false, the odd one */
  const CURVED = ['sphere', 'cylinder', 'cone', 'circle'], shN = k => US(k);
  function askOf(s, q) {
    if (s.ask >= 0 || !/circle|which|find|colou?r|draw a ring|what shape/.test(q) || /match|sort|odd one|name of each|curved|roll|stack|faces|corners|2d or 3d/.test(q)) return -1;
    const L = s.shapes.map((sh, j) => ({ j, n: [lc(sh.name), sh.key, US(sh.key)] })).filter(x => x.n.some(w => new RegExp('\\b' + w + 's?\\b').test(q.replace(/circle (?=the|all|yes|it)/g, ''))));
    return L.length === 1 ? L[0].j : -1;
  }
  // what the last step must say so that it answers the question: { t, why, echo } | null (nothing to add) | 'no' (this set-up cannot answer it)
  function tail(s, I) {
    const q = I.low, keys = [...new Set(s.objs.filter(o => o.want >= 0).map(o => s.shapes[o.want].key))], one = keys.length === 1 ? keys[0] : null, Q = x => SP('a', x), T = (t, why, echo, e) => ({ t, why, echo, e });
    if (/odd one out/.test(q)) { const c = {}; s.objs.forEach(o => { if (o.want >= 0) c[s.shapes[o.want].key] = (c[s.shapes[o.want].key] || 0) + 1; }); const od = Object.keys(c).filter(k => c[k] === 1), k = od[0]; if (od.length !== 1 || s.objs.length < 3 || !(window.AwsajSM.agrees(I, k) || window.AwsajSM.agrees(I, shN(k)))) return 'no';
      return T(`The odd one out is the ${Q(shN(k))}.`, CURVED.includes(k) ? 'It has a curved surface.' : 'It has no curved surface.', `The ${B(shN(k))} is the odd one out.`); }
    const all = s.dim === '3d' && s.ask < 0 ? keys : [];
    if (all.length > 1 && /\brolls?\b|curved surface/.test(q) && !/roll or stack/.test(q)) { const y = all.filter(k => CURVED.includes(k)); if (!y.length || y.length === all.length && all.length < 3) return null; const L = y.map(k => 'the ' + Q(shN(k))), ls = L.length > 1 ? L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1] : L[0], r = /roll/.test(q);
      return T(`${cap(ls)} ${r ? (y.length > 1 ? 'roll' : 'rolls') : (y.length > 1 ? 'have' : 'has') + ' a curved surface'}.`, r ? 'A curved surface can roll.' : 'We can feel the curved part.', r ? 'Curved surfaces roll. Flat faces do not.' : `${y.map(k => B(shN(k))).join(', ')}: curved.`); }
    if (all.length > 1 && /roll or stack/.test(q)) { const l = L => L.map(k => 'the ' + Q(shN(k))).join(' and '), r = all.filter(k => k === 'sphere'), f = all.filter(k => !CURVED.includes(k)); if (!r.length || !f.length || r.length + f.length !== all.length) return null; return T(`${cap(l(r))} rolls. ${cap(l(f))} ${f.length > 1 ? 'stack' : 'stacks'}.`, 'Curved surfaces roll. Flat faces stack.', 'Curved surfaces roll. Flat faces stack.'); }
    if (all.length > 1 && /\bstacks?\b/.test(q) && keys.includes('cube')) return T(`The ${Q('cube')} stacks.`, 'It has flat faces.', 'Flat faces stack.');
    if (all.length > 1 && /square faces/.test(q) && keys.includes('cube')) return T(`The ${Q('cube')} has square faces.`, 'All 6 faces are squares.', 'A cube has 6 square faces.');
    if (one === 'cube' && /this is a square/.test(q)) return T(`${Q('No')}. It is a ${Q('cube')}, a 3D shape.`, 'A square is flat. A cube is solid.', 'A square is flat. A cube is solid.', `A square? ${Q('No')}, a ${Q('cube')}`);
    if (one === 'cube' && /a cube is a 3d shape/.test(q)) return T(`It is solid, not flat. A cube is a 3D shape: ${Q('True')}.`, '3D shapes are solid.', 'A cube is a 3D shape.', `A cube is a 3D shape: ${Q('True')}`);
    if (one === 'cube' && /2d or 3d/.test(q)) return T(`The cube is solid: ${Q('3D')}. Its square face is flat: ${Q('2D')}.`, 'A flat shape is 2D. A solid shape is 3D.', 'Flat is 2D. Solid is 3D.', `Square: ${Q('2D')} Cube: ${Q('3D')}`);
    if (one === 'cylinder' && /circle the 3d shape/.test(q)) return T(`The can is a ${Q('cylinder')}. It is solid, so it is 3D.`, '3D shapes are solid, not flat.', 'A cylinder is a 3D shape.', `The ${Q('cylinder')} is 3D`);
    if (s.ask >= 0 && s.shapes[s.ask].key === 'sphere') {
      if (/at least 1 vertex/.test(q)) return T(`A sphere has no vertices. So the answer is ${Q('False')}.`, 'It is round all over. It has no corners.', 'A sphere has 0 vertices.', `All have a vertex: ${Q('False')}`);
      if (/how many edges/.test(q)) return T(`A sphere has ${Q('0')} edges and ${Q('0')} vertices.`, 'It is round all over.', 'A sphere has 0 edges and 0 vertices.');
      if (/roll/.test(q)) return T(`A ${Q('sphere')} rolls.`, 'It has a curved surface.', 'A sphere rolls.');
    }
    if (/which print goes/.test(q)) { if (!keys.includes('cylinder') || !keys.includes('cuboid')) return null; return T(`The can prints a ${Q('circle')}. The box prints a ${Q('rectangle')}.`, 'The print is the shape of the face.', 'The flat face makes the print.'); }
    return null;
  }
  function plan(s, P) {
    const SM = window.AwsajSM, I = SM && P && P.text ? SM.info(P) : null; if (!I) return plan0(s);
    const j = askOf(s, I.low); if (j >= 0 && s.objs.some(o => o.want === j)) s.ask = j;
    const t = tail(s, I); if (t === 'no') return null; const p = plan0(s); if (!p) return null;
    if (j >= 0) { const f = p.steps[0].run; p.steps[0].run = S => { S.ask = j; f(S); }; }
    if (t) { const L = p.steps[p.steps.length - 1], head = L.say.split('<span class="dm-whyl"')[0]; L.say = (/^It is|^The (?:tin|can) is/.test(t.t) || /(?:tin|can) prints/.test(t.t) || s.ask >= 0 ? '' : '') + (/^The (?:tin|can) (is|prints)/.test(t.t) ? '' : head + ' ') + t.t + EQ.end(t.why, t.echo);
      p.eq = d => `<span class="eq-op">${esc((t.e || t.t.replace(/\.$/, '')).replace(/<[^>]*>/g, m => /class="dm-a"/.test(m) ? '\u0001' : '\u0002')).replace(/\u0001[^\u0002]*\u0002/g, m => '</span>' + EQ.a(m.slice(1, -1), d) + '<span class="eq-op">')}</span>`; }
    return p;
  }
  function plan0(s) {
    if (!s.objs.length || !s.objs.some(o => o.want >= 0)) return null;
    // one shape (or an ask): which things are it?
    if (s.ask >= 0) {
      const k = s.shapes[s.ask].key, K = US(k), hit = s.objs.map((o, i) => i).filter(i => s.objs[i].want === s.ask);
      if (!hit.length) return null;
      const hn = hit.map(i => s.objs[i].name), first = hn[0];
      if (s.objs.length === 1) {
        return { eq: d => `<span class="eq-op">The ${esc(first)} is ${/^[aeiou]/i.test(K) ? 'an' : 'a'}</span>${EQ.a(K, d)}`, hidden: true, hint: 'Tap the thing to see the shape over it.',
          steps: [{ say: `Look at the ${esc(first)}.`, run: S => { S.look = 0; } },
            { say: `Draw the shape over it. ${esc(cap(facesOf(k, first)))}.`, run: S => { S.ov[0] = true; S.litS = [s.ask]; } },
            { say: `The ${esc(first)} is ${/^[aeiou]/i.test(K) ? 'an' : 'a'} ${SP('a', K)}.` + EQ.end(why(k, first), `The ${esc(first)} is ${B(aan(K))}.`), run: S => { S.look = -1; S.litS = []; S.picked[0] = true; S.fin = true; } }] };
      }
      const hs = uniq(hn).map(x => `the ${SP('a', x)}`), last = hn.length === 1 ? `The ${SP('a', first)} is ${aan(esc(K))}.` : `${cap(hs.length > 2 ? hs.slice(0, -1).join(', ') + ' and ' + hs[hs.length - 1] : hs.join(' and '))} are ${esc(plural(K))}.`;
      const echo = hn.length === 1 ? `The ${esc(first)} is ${B(aan(K))}.` : `${esc(cap(names(uniq(hn))))} are ${B(plural(K))}.`;
      return { eq: d => `<span class="eq-op">Which ${hn.length > 1 ? 'ones are' : 'one is'} ${esc(hn.length > 1 ? plural(K) : aan(K))}?</span>${EQ.a(uniq(hn).join(', '), d)}`, hidden: true, hint: 'Tap each thing that is the shape.',
        steps: [{ say: `Look at each thing. Find ${esc(aan(K))}: ${esc(facesOf(k, first))}.`, run: S => { S.lit = S.objs.map((_, i) => i); S.litS = [s.ask]; } },
          { say: `Draw ${esc(aan(K))} over each one. Which ones fit?`, run: S => { S.lit = []; S.objs.forEach((_, i) => { S.ov[i] = true; }); } },
          { say: last + EQ.end(why(k, first, hn.length > 1), echo), run: S => { S.litS = []; hit.forEach(i => { S.picked[i] = true; }); S.fin = true; } }] };
    }
    // several shapes: each thing to its shape
    const M = s.objs.map((o, i) => i).filter(i => s.objs[i].want >= 0), per = M.length > 3 ? 2 : 1;
    const steps = [{ say: 'Look at each thing. Find its shape.', run: S => { S.lit = S.objs.map((_, i) => i); } }];
    for (let a = 0; a < M.length; a += per) {
      const grp = M.slice(a, a + per), lastG = a + per >= M.length;
      const say = grp.map(i => { const o = s.objs[i], K = US(s.shapes[o.want].key); return lastG && i === grp[grp.length - 1] ? `The ${esc(o.name)} is ${aan(esc(K)).replace(esc(K), SP('a', K))}.` : `The ${esc(o.name)} is ${esc(aan(K))}.`; }).join(' ');
      const o0 = s.objs[M[M.length - 1]];
      steps.push({ say: say + (lastG ? EQ.end(why(s.shapes[o0.want].key, o0.name), M.map(i => `${esc(cap(s.objs[i].name))}: ${B(US(s.shapes[s.objs[i].want].key))}.`).slice(0, 3).join(' ')) : ''),
        run: S => { S.lit = []; grp.forEach(i => { S.objs[i].at = S.objs[i].want; }); if (lastG) S.fin = true; },
        // the thing goes from its place on top down to its shape
        mo: (q, svg, c) => { const G = geo(c.s); grp.forEach(i => { const el = svg.querySelector(`[data-o="${i}"]`), r = el && el.querySelector('rect'); if (!r) return; const x = +r.getAttribute('x'), y = +r.getAttribute('y'), o = G.no ? G.obj(i) : [x, 0]; q.move(el, { dx: o[0] + (G.no ? G.ow / 2 - 36 : 0) - x, dy: (G.no ? o[1] + 40 : -20) - y }); }); } });
    }
    return { eq: () => `<span class="eq-op">Match each thing to its shape.</span>`, steps, hint: 'Drag each thing onto its shape.', hidden: true };
  }

  // Try it by hand (tk/shapes2d.js): touch the things that are the shape; matching is a choice for each thing
  function handOf(p, X) {
    const s = JSON.parse(X.ctx.start || 'null'), st = p.steps, last = st[st.length - 1]; if (!s) return;
    const ask = s.ask >= 0 ? s.ask : -1, hit = s.objs.map((o, i) => i).filter(i => s.objs[i].want === ask);
    if (ask >= 0 && s.objs.length > 1 && hit.length && hit.length < s.objs.length) { const K = US(s.shapes[ask].key); last.try = X.move({ t: 'pick', one: hit.length < 2, ask: hit.length > 1 ? `Tap all the things that are ${esc(plural(K))}.` : `Tap the thing that is ${esc(aan(K))}.`, places: c => s.objs.map((o, i) => { const e = X.els(c.v.box, `[data-o="${i}"] rect`)[0], r = e && X.boxOf(e); return r && Object.assign(r, { ok: hit.includes(i), l: o.name }); }).filter(Boolean) }); }
    else if (ask < 0) { const K = s.shapes.map(z => aan(US(z.key))).filter((v, i, a) => a.indexOf(v) === i); if (K.length > 1 && K.length < 6) st.forEach(q => { const L = s.objs.filter(o => o.want >= 0 && new RegExp(`\\bThe ${o.name} is `).test(X.text(q.say))); if (L.length) q.try = { ask: L.map(o => `The ${esc(o.name)} is [[${K.join('|')}:${aan(US(s.shapes[o.want].key))}]].`).join(' ') }; }); }
  }
  if (window.AwsajTap) window.AwsajTap.wrap(def, handOf);
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { shapehunt: ['🔎 Shape hunt', c => TK.open('shapehunt', c)] });
})();
