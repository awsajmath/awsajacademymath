/* Awsaj lesson player: 2D shapes, 3D shapes and volume tools. They open already set up for a problem.
   Adds to window.LESSON_TOOLS_EXTRA = { key: [buttonLabel, fn(cfg)] } (works loaded before or after tools.js; before player.js).
   With no cfg (or a click Event from the Tools menu) each tool opens with defaults and its own settings section.
   Values a student should find are orange dashed boxes: tap to show. See lessons/_kit/TOOLS_SPEC.md for the cfg fields. */
(function () {
  'use strict';
  const FONT = 'font-family="Andika, sans-serif"';
  const INK = '#1d2a3a', GREEN = '#1E7B34', ORANGE = '#E07B00', BLUE = '#2f6fbd', RED = '#d62839', GOLD = '#ffd23f';
  const FILLS = ['#cfe3f7', '#d9f0d3', '#fff0b8', '#fbd9cf', '#e4d9f7', '#d4f0ee', '#f7d9ea', '#e9e4d4'];
  const D2R = Math.PI / 180;
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const fin = v => typeof v === 'number' && isFinite(v);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const r1 = v => Math.round(v * 10) / 10;
  function num(v) {
    if (typeof v === 'number') return v;
    if (typeof v !== 'string') return NaN;
    const s = v.replace(/[,\s]+/g, '').replace(/(ml|l|cm³|cm|m)$/i, '');
    return /^-?\d*\.?\d+$/.test(s) ? parseFloat(s) : NaN;
  }
  const fmtN = v => fin(v) ? v.toLocaleString('en-US', { maximumFractionDigits: 2 }) : String(v);
  const T = (x, y, s, size = 26, fill = INK, anchor = 'middle', weight = 700) =>
    `<text x="${r1(x)}" y="${r1(y)}" font-size="${size}" font-weight="${weight}" fill="${fill}" text-anchor="${anchor}" dominant-baseline="central" pointer-events="none" ${FONT}>${esc(s)}</text>`;
  const svgOpen = (w, h) => `<svg class="t3-svg" viewBox="0 0 ${w} ${Math.round(h)}" width="${w}" height="${Math.round(h)}" xmlns="http://www.w3.org/2000/svg">`;
  const P2 = pts => pts.map(p => r1(p[0]) + ',' + r1(p[1])).join(' ');
  const shown = (st, key) => !!(st.all || (st.rev && st.rev[key]));
  // a "?" box in the SVG that shows its value on tap
  function qbox(st, key, cx, cy, value, size = 24) {
    const on = shown(st, key), v = String(value), w = Math.max(size * 1.9, v.length * size * 0.6 + 24), h = size * 1.55;
    return `<g data-q="${key}"><rect x="${r1(cx - w / 2)}" y="${r1(cy - h / 2)}" width="${r1(w)}" height="${r1(h)}" rx="8" fill="#fff" stroke="${on ? GREEN : ORANGE}" stroke-width="3" stroke-dasharray="${on ? 'none' : '8 5'}"/>${T(cx, cy, on ? v : '?', size, on ? GREEN : ORANGE)}</g>`;
  }
  // the same in HTML (readouts under the picture)
  function hq(st, key, value) {
    const on = shown(st, key);
    return `<span class="t3-hq${on ? ' on' : ''}" data-q="${key}">${esc(on ? value : '?')}</span>`;
  }
  const badge = (x, y, n, col = INK, r = 14) => `<g pointer-events="none"><circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="#fff" stroke="${col}" stroke-width="2.5"/>${T(x, y + 1, String(n), r * 1.2, col)}</g>`;
  // a cfg from the guide is a plain object; a click from a toolbar button passes an Event
  function norm(cfg) {
    if (!cfg || typeof cfg !== 'object' || Array.isArray(cfg) || typeof cfg.preventDefault === 'function' || cfg.nodeType) return {};
    try { return JSON.parse(JSON.stringify(cfg)); } catch (e) { return {}; }
  }
  const listOf = v => Array.isArray(v) ? v : (typeof v === 'string' && v.trim() ? v.split(',').map(s => s.trim()).filter(Boolean) : []);
  const showSet = v => new Set(listOf(v).map(s => String(s).toLowerCase().trim()));

  /* ---------- panel frame, buttons, settings ---------- */
  function frame(b, summary) {
    b.classList.add('t3');
    b.innerHTML = '<div class="t3-view"></div><div class="t3-out"></div><div class="t3-btns"></div><details class="t3-set"><summary>' + esc(summary) + '</summary><div class="t3-row"></div></details>';
    const q = s => b.querySelector(s);
    return { b, view: q('.t3-view'), out: q('.t3-out'), btns: q('.t3-btns'), set: q('.t3-set'), row: q('.t3-row') };
  }
  function btn(box, label, fn) {
    const x = document.createElement('button'); x.type = 'button'; x.textContent = label;
    x.addEventListener('click', fn); box.appendChild(x); return x;
  }
  const mark = (b, on) => { b.classList.toggle('on', !!on); };
  const pv = s => { s = String(s).trim(); if (s === '') return undefined; if (s === '?') return '?'; const n = Number(s.replace(/,/g, '')); return isNaN(n) ? s : n; };
  // f: {l: label, t: 'num'|'list'|'text'|'sel'|'chk', o: [[value, text]], get, set}
  function fields(row, list, redraw) {
    row.innerHTML = '';
    list.forEach(f => {
      const lab = document.createElement('label'); lab.appendChild(document.createTextNode(f.l + ' '));
      let inp;
      if (f.t === 'sel') {
        inp = document.createElement('select');
        f.o.forEach(o => { const op = document.createElement('option'); op.value = o[0]; op.textContent = o[1]; inp.appendChild(op); });
        const v = f.get(); inp.value = v == null ? '' : v;
      } else {
        inp = document.createElement('input');
        if (f.t === 'chk') { inp.type = 'checkbox'; inp.checked = !!f.get(); }
        else { inp.type = 'text'; const v = f.get(); inp.value = f.t === 'list' ? (Array.isArray(v) ? v.join(', ') : '') : (v == null ? '' : v); inp.size = f.t === 'list' ? 26 : f.t === 'text' ? 9 : 4; }
      }
      inp.addEventListener('change', () => {
        let v;
        if (f.t === 'chk') v = inp.checked;
        else if (f.t === 'sel' || f.t === 'text') v = inp.value;
        else if (f.t === 'list') v = inp.value.split(',').map(s => s.trim()).filter(s => s !== '');
        else v = pv(inp.value);
        f.set(v); redraw(true);
      });
      lab.appendChild(inp); row.appendChild(lab);
    });
  }
  function tapHQ(el, st, redraw) {
    el.addEventListener('click', e => { const s = e.target.closest && e.target.closest('[data-q]'); if (!s) return; const k = s.getAttribute('data-q'); st.rev[k] = !st.rev[k]; redraw(); });
  }
  function showAll(box, st, redraw) {
    const x = btn(box, 'Show answers', () => { st.all = !st.all; if (!st.all) st.rev = {}; x.textContent = st.all ? 'Hide answers' : 'Show answers'; redraw(); });
    return x;
  }
  // drag inside a view: start(e) returns a drag object or null; move(d, dx, dy) in SVG units
  function dragger(view, start, move) {
    let d = null;
    view.addEventListener('pointerdown', e => {
      const svg = view.querySelector('svg'); if (!svg) return;
      const s = start(e); if (!s) return;
      const r = svg.getBoundingClientRect(), vb = svg.viewBox && svg.viewBox.baseVal;
      d = { x: e.clientX, y: e.clientY, moved: false, s, k: (vb && r.width) ? vb.width / r.width : 1 };
      try { view.setPointerCapture && view.setPointerCapture(e.pointerId); } catch (er) { /* jsdom */ }
      e.preventDefault();
    });
    view.addEventListener('pointermove', e => {
      if (!d) return;
      const dx = (e.clientX - d.x) * d.k, dy = (e.clientY - d.y) * d.k;
      if (!d.moved && Math.hypot(dx, dy) < 6) return;
      d.moved = true; move(d.s, dx, dy);
    });
    const up = () => { if (d && d.moved) view.dragEnd = Date.now(); d = null; };
    view.addEventListener('pointerup', up); view.addEventListener('pointercancel', up);
  }
  const justDragged = v => Date.now() - (v.dragEnd || 0) < 350;
  const toggleIn = (arr, x) => { const i = arr.indexOf(x); if (i >= 0) arr.splice(i, 1); else arr.push(x); };

  // open (or replace) a tool panel; with no cfg a second press closes it, like the other tools
  function open(id, title, cfg, build, x, y) {
    const AP = window.AwsajPlayer; if (!AP || !AP.panel) return;
    const given = norm(cfg), has = Object.keys(given).length > 0, old = document.getElementById(id);
    let pos = null;
    if (old) { if (!has) { old.remove(); return; } pos = [old.style.left, old.style.top]; old.remove(); }
    const t = given.label ? String(given.label) : title;
    AP.panel(id, esc(t), b => build(b, given, !has), x, y);
    const p = document.getElementById(id);
    if (p && pos) { p.style.left = pos[0]; p.style.top = pos[1]; }
  }

  /* ========== 1. 2D shapes ========== */
  const regPts = (n, start) => Array.from({ length: n }, (x, k) => { const a = (start + k * 360 / n) * D2R; return [Math.sin(a), -Math.cos(a)]; });
  const arcPts = (cx, cy, rx, ry, a0, a1, n) => Array.from({ length: n + 1 }, (x, k) => { const a = (a0 + (a1 - a0) * k / n) * D2R; return [cx + rx * Math.cos(a), cy + ry * Math.sin(a)]; });
  const ALIAS2 = {
    trapezoid: 'trapezium', ellipse: 'oval', oblong: 'rectangle', diamond: 'rhombus', 'semi circle': 'semicircle',
    'right angled triangle': 'right triangle', 'right angle triangle': 'right triangle', 'right-angled triangle': 'right triangle',
    'equilateral': 'equilateral triangle', 'isosceles': 'isosceles triangle', 'regular pentagon': 'pentagon', 'regular hexagon': 'hexagon', 'regular octagon': 'octagon',
  };
  const SHAPE2_KEYS = ['circle', 'oval', 'semicircle', 'triangle', 'right triangle', 'equilateral triangle', 'isosceles triangle', 'square', 'rectangle',
    'rhombus', 'parallelogram', 'trapezium', 'kite', 'pentagon', 'hexagon', 'octagon'];
  const key2 = s => { s = String(s || '').toLowerCase().replace(/[-_]/g, ' ').replace(/\s+/g, ' ').trim(); return ALIAS2[s] || ALIAS2[s.replace(/s$/, '')] || (SHAPE2_KEYS.includes(s.replace(/s$/, '')) ? s.replace(/s$/, '') : s); };
  const stretch = (pts, kx) => pts.map(p => [p[0] * kx, p[1]]);
  // lines of symmetry of a polygon: try each line through the centre and a vertex or a side's middle
  function symAxes(pts) {
    const n = pts.length, c = [pts.reduce((s, p) => s + p[0], 0) / n, pts.reduce((s, p) => s + p[1], 0) / n], out = [];
    const cand = [];
    pts.forEach((p, i) => { const q = pts[(i + 1) % n]; cand.push(p, [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]); });
    cand.forEach(p => {
      const dx = p[0] - c[0], dy = p[1] - c[1]; if (Math.hypot(dx, dy) < 1e-9) return;
      const a = ((Math.atan2(dy, dx) / D2R) % 180 + 180) % 180;
      if (out.some(o => Math.abs(o.a - a) < 0.5 || Math.abs(Math.abs(o.a - a) - 180) < 0.5)) return;
      const ux = Math.cos(a * D2R), uy = Math.sin(a * D2R);
      const ok = pts.every(q => {
        const vx = q[0] - c[0], vy = q[1] - c[1], t = vx * ux + vy * uy, rx = c[0] + 2 * t * ux - vx, ry = c[1] + 2 * t * uy - vy;
        return pts.some(r => Math.hypot(r[0] - rx, r[1] - ry) < 1e-3);
      });
      if (ok) out.push({ p: c, a });
    });
    return out;
  }
  // a shape in its own units: outline, sides (point lists), vertices, symmetry lines; centred, half-size 1
  function shape2(spec) {
    const o = (spec && typeof spec === 'object') ? spec : { name: spec };
    const name = String(o.name || o.shape || '').trim(), k = key2(name), reg = o.regular;
    let poly = null, curve = null, sides, verts, axes, many = false;
    const P = {
      square: [[-1, -1], [1, -1], [1, 1], [-1, 1]],
      rectangle: [[-1.6, -1], [1.6, -1], [1.6, 1], [-1.6, 1]],
      'right triangle': [[-1, -0.9], [-1, 0.9], [1.2, 0.9]],
      'equilateral triangle': regPts(3, 0),
      'isosceles triangle': [[0, -1.25], [0.75, 1], [-0.75, 1]],
      triangle: reg === false ? [[-1, 0.8], [1.2, 0.8], [-0.2, -1]] : regPts(3, 0),
      pentagon: reg === false ? [[-1, -0.1], [0, -1.1], [1, -0.1], [1, 1], [-1, 1]] : regPts(5, 0),
      hexagon: reg === false ? stretch(regPts(6, 30), 1.5) : regPts(6, 30),
      octagon: reg === false ? stretch(regPts(8, 22.5), 1.45) : regPts(8, 22.5),
      rhombus: [[0, -1.2], [0.8, 0], [0, 1.2], [-0.8, 0]],
      trapezium: [[-0.6, -0.8], [0.6, -0.8], [1.25, 0.8], [-1.25, 0.8]],
      kite: [[0, -1], [0.7, -0.35], [0, 1.35], [-0.7, -0.35]],
      parallelogram: [[-0.6, -0.8], [1.45, -0.8], [0.6, 0.8], [-1.45, 0.8]],
    };
    if (P[k]) poly = P[k].map(p => p.slice());
    else if (k === 'circle' || k === 'oval') {
      curve = k; const rx = k === 'oval' ? 1.4 : 1, ry = k === 'oval' ? 0.9 : 1;
      poly = arcPts(0, 0, rx, ry, -90, 270, 72); sides = [poly]; verts = [];
      axes = (k === 'circle' ? [0, 45, 90, 135] : [0, 90]).map(a => ({ p: [0, 0], a })); many = k === 'circle';
    } else if (k === 'semicircle') {
      curve = k; const arc = arcPts(0, 0.4, 1.3, 1.3, 180, 360, 40);
      poly = arc; sides = [arc, [arc[arc.length - 1], arc[0]]]; verts = [arc[0], arc[arc.length - 1]]; axes = [{ p: [0, 0], a: 90 }];
    } else return null;
    if (!curve) { sides = poly.map((p, i) => [p, poly[(i + 1) % poly.length]]); verts = poly; }
    // centre on the box around it and scale to half-size 1
    const xs = poly.map(p => p[0]), ys = poly.map(p => p[1]);
    const cx = (Math.min(...xs) + Math.max(...xs)) / 2, cy = (Math.min(...ys) + Math.max(...ys)) / 2;
    const s = 1 / Math.max((Math.max(...xs) - Math.min(...xs)) / 2, (Math.max(...ys) - Math.min(...ys)) / 2);
    const tf = p => [(p[0] - cx) * s, (p[1] - cy) * s];
    poly = poly.map(tf); sides = sides.map(sd => sd.map(tf)); verts = verts.map(tf);
    if (curve) axes = axes.map(x => ({ p: tf(x.p), a: x.a })); else axes = symAxes(poly);
    const nv = verts.length;
    let right = 0;
    if (!curve) poly.forEach((v, i) => {
      const a = poly[(i + nv - 1) % nv], b = poly[(i + 1) % nv], ux = a[0] - v[0], uy = a[1] - v[1], wx = b[0] - v[0], wy = b[1] - v[1];
      if (Math.abs((ux * wx + uy * wy) / (Math.hypot(ux, uy) * Math.hypot(wx, wy))) < 0.017) right++;
    });
    const info = curve === 'semicircle' ? { sides: '2 (1 curved)', verts: '2', sym: '1' }
      : curve ? { sides: '1 curved side', verts: '0', sym: many ? 'many' : String(axes.length) }
        : { sides: String(nv), verts: String(nv), sym: String(axes.length), angles: String(nv), right: String(right) };
    return { key: k, name: name || k, poly, sides, verts, axes, many, curve, info, rot0: num(o.rotate) || 0 };
  }

  function shapes2d(b, cfg, fresh) {
    const f = frame(b, 'Change shapes');
    const st = Object.assign({ shapes: ['square', 'rectangle', 'triangle', 'circle'] }, cfg, { rev: {} });
    if (cfg.shape && !cfg.shapes) st.shapes = [cfg.shape];
    const W = 900;
    let shapes = [], sel = -1, H = 400, R = 90, CW = 225, opt = {};
    const setup = () => {
      st.rev = {}; sel = -1;
      let list = listOf(st.shapes).map(shape2).filter(Boolean);
      if (!list.length) list = ['square', 'triangle', 'circle'].map(shape2);
      list = list.slice(0, 8);
      const n = list.length, per = n <= 4 ? n : Math.ceil(n / 2), rows = Math.ceil(n / per), cw = W / per;
      R = Math.min(92, cw * 0.31);
      const rowH = 2 * R * 1.18 + 96;
      H = rows * rowH + 10; CW = cw;
      shapes = list.map((s, i) => Object.assign(s, {
        cx: cw * ((i % per) + 0.5), cy: 34 + Math.floor(i / per) * rowH + R * 1.18, rot: s.rot0, sm: [], vm: [], fill: FILLS[i % FILLS.length],
      }));
      const sh = showSet(st.show);
      opt = { sides: sh.has('sides'), verts: sh.has('vertices') || sh.has('vertex'), sym: sh.has('symmetry') || sh.has('lines of symmetry'), ang: sh.has('angles') || sh.has('right angles') };
      shapes.forEach(s => { if (opt.sides) s.sm = s.sides.map((x, j) => j); if (opt.verts) s.vm = s.verts.map((x, j) => j); });
    };
    const world = s => { const c = Math.cos(s.rot * D2R), sn = Math.sin(s.rot * D2R); return p => [s.cx + R * (p[0] * c - p[1] * sn), s.cy + R * (p[0] * sn + p[1] * c)]; };
    const out = (s, p, d) => { const dx = p[0] - s.cx, dy = p[1] - s.cy, L = Math.hypot(dx, dy) || 1; return [p[0] + dx / L * d, p[1] + dy / L * d]; };
    const label = (s, i) => (st.hideNames && !shown(st, 'n' + i)) ? 'Shape ' + (i + 1) : s.name;
    function draw(reset) {
      if (reset) setup();
      let g = '';
      shapes.forEach((s, i) => {
        const w = world(s), poly = s.poly.map(w);
        let h = `<g data-s="${i}">`;
        if (sel === i) h += `<polygon points="${P2(poly)}" fill="none" stroke="#8fc1ff" stroke-width="16" stroke-linejoin="round" opacity="0.7"/>`;
        h += `<polygon class="t3-body" points="${P2(poly)}" fill="${s.fill}" stroke="none"/>`;
        if (opt.ang && !s.curve) {
          const n = poly.length;
          poly.forEach((v, j) => {
            const a = poly[(j + n - 1) % n], c = poly[(j + 1) % n], r = R * 0.24;
            const u1 = [a[0] - v[0], a[1] - v[1]], u2 = [c[0] - v[0], c[1] - v[1]], l1 = Math.hypot(...u1), l2 = Math.hypot(...u2);
            const e1 = [u1[0] / l1, u1[1] / l1], e2 = [u2[0] / l2, u2[1] / l2];
            if (Math.abs(e1[0] * e2[0] + e1[1] * e2[1]) < 0.017) {
              const q = r * 0.75;
              h += `<path d="M${r1(v[0] + e1[0] * q)} ${r1(v[1] + e1[1] * q)} L${r1(v[0] + (e1[0] + e2[0]) * q)} ${r1(v[1] + (e1[1] + e2[1]) * q)} L${r1(v[0] + e2[0] * q)} ${r1(v[1] + e2[1] * q)}" fill="none" stroke="${ORANGE}" stroke-width="3" pointer-events="none"/>`;
            } else {
              const a1 = Math.atan2(e1[1], e1[0]); let dA = Math.atan2(e2[1], e2[0]) - a1;
              while (dA > Math.PI) dA -= 2 * Math.PI; while (dA <= -Math.PI) dA += 2 * Math.PI;
              const pts = Array.from({ length: 13 }, (x, k) => [v[0] + r * Math.cos(a1 + dA * k / 12), v[1] + r * Math.sin(a1 + dA * k / 12)]);
              h += `<path d="M${r1(v[0])} ${r1(v[1])} L${pts.map(p => r1(p[0]) + ' ' + r1(p[1])).join(' L')} Z" fill="#ffcf99" fill-opacity="0.7" stroke="${ORANGE}" stroke-width="2.5" pointer-events="none"/>`;
            }
          });
        }
        if (opt.sym) s.axes.forEach(ax => {
          const ca = Math.cos(ax.a * D2R), sa = Math.sin(ax.a * D2R), ext = Math.max(...s.poly.map(q => Math.abs((q[0] - ax.p[0]) * ca + (q[1] - ax.p[1]) * sa)));
          const p = w(ax.p), a = (ax.a + s.rot) * D2R, L = R * (ext + 0.18), dx = Math.cos(a) * L, dy = Math.sin(a) * L;
          h += `<line x1="${r1(p[0] - dx)}" y1="${r1(p[1] - dy)}" x2="${r1(p[0] + dx)}" y2="${r1(p[1] + dy)}" stroke="${RED}" stroke-width="3.5" stroke-dasharray="12 8" pointer-events="none"/>`;
        });
        // sides: thick when tapped, numbered in tap order
        s.sides.forEach((sd, j) => {
          const pts = sd.map(w), on = s.sm.includes(j);
          h += `<polyline points="${P2(pts)}" fill="none" stroke="${on ? BLUE : INK}" stroke-width="${on ? 8 : 4}" stroke-linecap="round" stroke-linejoin="round" pointer-events="none"/>`;
          h += `<polyline data-side="${j}" points="${P2(pts)}" fill="none" stroke="#000" stroke-opacity="0" stroke-width="24" stroke-linecap="round" pointer-events="stroke"/>`;
        });
        s.sides.forEach((sd, j) => {
          const k = s.sm.indexOf(j); if (k < 0) return;
          const pts = sd.map(w), m = pts.length === 2 ? [(pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2] : pts[Math.floor(pts.length / (s.curve === 'semicircle' ? 2 : 8))];
          const q = out(s, m, 24); h += badge(q[0], q[1], k + 1, BLUE);
        });
        s.verts.forEach((v0, j) => {
          const v = w(v0), k = s.vm.indexOf(j);
          if (k >= 0) { h += `<circle cx="${r1(v[0])}" cy="${r1(v[1])}" r="9" fill="${RED}" stroke="#fff" stroke-width="2" pointer-events="none"/>`; const q = out(s, v, 30); h += badge(q[0], q[1], k + 1, RED); }
          h += `<circle data-v="${j}" cx="${r1(v[0])}" cy="${r1(v[1])}" r="17" fill="#000" fill-opacity="0"/>`;
        });
        const by = Math.max(...poly.map(p => p[1])) + (s.sm.length || s.vm.length ? 64 : 36), fs = clamp((CW - 16) / (s.name.length * 0.56), 15, 24);
        h += st.hideNames ? qbox(st, 'n' + i, s.cx, by, s.name, Math.min(22, fs)) : T(s.cx, by, s.name, fs, sel === i ? BLUE : INK);
        g += h + '</g>';
      });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      // readouts: the right counts in tap-to-show boxes, and how many the class has tapped so far
      f.out.innerHTML = shapes.map((s, i) => {
        const x = s.info, tap = (n, w) => n ? ` <small>(tapped ${n})</small>` : '';
        let h = `<div class="t3-line"><b>${esc(label(s, i))}:</b> Sides ${hq(st, 's' + i, x.sides)}${tap(s.sm.length)} Vertices ${hq(st, 'v' + i, x.verts)}${tap(s.vm.length)}`;
        if (opt.sym) h += ` Lines of symmetry ${hq(st, 'y' + i, x.sym)}`;
        if (opt.ang && x.angles) h += ` Angles ${hq(st, 'a' + i, x.angles)} Right angles ${hq(st, 'r' + i, x.right)}`;
        return h + '</div>';
      }).join('');
      [[bS, opt.sides], [bV, opt.verts], [bY, opt.sym], [bA, opt.ang]].forEach(p => mark(p[0], p[1]));
    }
    const v = f.view;
    dragger(v, e => {
      const g = e.target.closest && e.target.closest('[data-s]'); if (!g) return null;
      const i = +g.getAttribute('data-s'); return { i, x: shapes[i].cx, y: shapes[i].cy };
    }, (d, dx, dy) => { const s = shapes[d.i]; s.cx = clamp(d.x + dx, 20, W - 20); s.cy = clamp(d.y + dy, 20, H - 20); sel = d.i; draw(); });
    v.addEventListener('click', e => {
      if (justDragged(v)) return;
      const t = e.target, q = t.closest && t.closest('[data-q]');
      if (q) { const k = q.getAttribute('data-q'); st.rev[k] = !st.rev[k]; draw(); return; }
      const g = t.closest && t.closest('[data-s]');
      if (!g) { sel = -1; draw(); return; }
      const i = +g.getAttribute('data-s'), s = shapes[i], sd = t.closest('[data-side]'), vx = t.closest('[data-v]');
      if (vx) toggleIn(s.vm, +vx.getAttribute('data-v')); else if (sd) toggleIn(s.sm, +sd.getAttribute('data-side'));
      sel = i; draw();
    });
    tapHQ(f.out, st, () => draw());
    const bS = btn(f.btns, 'Sides', () => { opt.sides = !opt.sides; shapes.forEach(s => { s.sm = opt.sides ? s.sides.map((x, j) => j) : []; }); draw(); });
    const bV = btn(f.btns, 'Vertices', () => { opt.verts = !opt.verts; shapes.forEach(s => { s.vm = opt.verts ? s.verts.map((x, j) => j) : []; }); draw(); });
    const bY = btn(f.btns, 'Lines of symmetry', () => { opt.sym = !opt.sym; draw(); });
    const bA = btn(f.btns, 'Angles', () => { opt.ang = !opt.ang; draw(); });
    btn(f.btns, 'Turn 45°', () => { shapes.forEach((s, i) => { if (sel < 0 || sel === i) s.rot = (s.rot + 45) % 360; }); draw(); });
    btn(f.btns, 'Clear marks', () => { opt.sides = opt.verts = false; shapes.forEach(s => { s.sm = []; s.vm = []; }); draw(); });
    btn(f.btns, 'Start again', () => draw(true));
    showAll(f.btns, st, () => draw());
    const names = () => listOf(st.shapes).map(x => (x && typeof x === 'object') ? (x.name || x.shape) : x);
    const flds = () => fields(f.row, [
      { l: 'Shapes', t: 'list', get: names, set: x => { st.shapes = x; } },
      { l: 'Add', t: 'sel', o: [['', 'choose a shape']].concat(SHAPE2_KEYS.map(k => [k, k === 'trapezium' ? 'trapezoid' : k])), get: () => '', set: x => { if (x) st.shapes = names().concat([x]); } },
      { l: 'Hide names', t: 'chk', get: () => !!st.hideNames, set: x => { st.hideNames = x; } },
    ], r => { draw(r); flds(); });
    flds(); setup(); draw(); if (fresh) f.set.open = true;
  }

  /* ========== 2. 3D shapes ========== */
  const sub3 = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
  const dot3 = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const cross3 = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const unit3 = a => { const L = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / L, a[1] / L, a[2] / L]; };
  const avg3 = ps => { const n = ps.length || 1; return [ps.reduce((s, p) => s + p[0], 0) / n, ps.reduce((s, p) => s + p[1], 0) / n, ps.reduce((s, p) => s + p[2], 0) / n]; };
  function newell(ps) {
    let x = 0, y = 0, z = 0;
    for (let i = 0; i < ps.length; i++) { const a = ps[i], b = ps[(i + 1) % ps.length]; x += (a[1] - b[1]) * (a[2] + b[2]); y += (a[2] - b[2]) * (a[0] + b[0]); z += (a[0] - b[0]) * (a[1] + b[1]); }
    return unit3([x, y, z]);
  }
  function rot3(p, yaw, pitch) {
    const cy = Math.cos(yaw), sy = Math.sin(yaw), x1 = p[0] * cy + p[2] * sy, z1 = -p[0] * sy + p[2] * cy;
    const cp = Math.cos(pitch), sp = Math.sin(pitch);
    return [x1, p[1] * cp - z1 * sp, p[1] * sp + z1 * cp];
  }
  // a solid with flat faces: every face, edge and vertex is its own
  function polyM(V, F) {
    const E = [], seen = new Map();
    F.forEach(f => f.forEach((a, j) => { const b = f[(j + 1) % f.length], k = Math.min(a, b) + '-' + Math.max(a, b); if (!seen.has(k)) { seen.set(k, 1); E.push({ v: [a, b], id: E.length }); } }));
    return { V, F: F.map((v, i) => ({ v, id: i, flat: true })), E, P: V.map((x, i) => i), nF: F.length, nE: E.length, nV: V.length };
  }
  function boxM(a, b, c) {
    const V = []; for (let i = 0; i < 8; i++) V.push([(i & 1 ? 0.5 : -0.5) * a, (i & 2 ? 0.5 : -0.5) * b, (i & 4 ? 0.5 : -0.5) * c]);
    return polyM(V, [[0, 2, 6, 4], [1, 5, 7, 3], [0, 4, 5, 1], [2, 3, 7, 6], [0, 1, 3, 2], [4, 6, 7, 5]]);
  }
  function prismM(base, h, axis) {  // base: 2D points; axis 'x' (lying) or 'y' (standing)
    const n = base.length, V = [];
    [-h / 2, h / 2].forEach(t => base.forEach(p => V.push(axis === 'x' ? [t, p[0], p[1]] : [p[0], t, p[1]])));
    const F = [base.map((x, k) => k), base.map((x, k) => n + k)];
    for (let k = 0; k < n; k++) F.push([k, (k + 1) % n, n + (k + 1) % n, n + k]);
    return polyM(V, F);
  }
  function pyramidM(base, y0, apex) {
    const n = base.length, V = base.map(p => [p[0], y0, p[1]]).concat([apex]);
    const F = [base.map((x, k) => k)]; for (let k = 0; k < n; k++) F.push([k, (k + 1) % n, n]);
    return polyM(V, F);
  }
  const ring = (n, r, a0 = 0) => Array.from({ length: n }, (x, k) => { const a = (a0 + k * 360 / n) * D2R; return [r * Math.cos(a), r * Math.sin(a)]; });
  const NC = 36;
  function cylinderM(r, h) {
    const c = ring(NC, r), V = c.map(p => [p[0], h / 2, p[1]]).concat(c.map(p => [p[0], -h / 2, p[1]]));
    const F = [{ v: c.map((x, k) => k), id: 0, flat: true }, { v: c.map((x, k) => NC + k), id: 1, flat: true }];
    const E = [];
    for (let k = 0; k < NC; k++) { const k1 = (k + 1) % NC; F.push({ v: [k, k1, NC + k1, NC + k], id: 2, flat: false }); E.push({ v: [k, k1], id: 0 }, { v: [NC + k, NC + k1], id: 1 }); }
    return { V, F, E, P: [], nF: 3, nE: 2, nV: 0 };
  }
  function coneM(r, h) {
    const c = ring(NC, r), y0 = -h * 0.43, V = c.map(p => [p[0], y0, p[1]]).concat([[0, y0 + h, 0]]);
    const F = [{ v: c.map((x, k) => k), id: 0, flat: true }], E = [];
    for (let k = 0; k < NC; k++) { const k1 = (k + 1) % NC; F.push({ v: [k, k1, NC], id: 1, flat: false }); E.push({ v: [k, k1], id: 0 }); }
    return { V, F, E, P: [NC], nF: 2, nE: 1, nV: 1 };
  }
  // nets: lists of 2D polygons (y down)
  const rectP = (x, y, w, h) => [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];
  const circP = (cx, cy, r) => ring(48, r).map(p => [cx + p[0], cy + p[1]]);
  const S3 = Math.sqrt(3);
  const SOLIDS = {
    cube: { color: '#7fb3e6', make: () => boxM(1.2, 1.2, 1.2), net: () => [[1, 0], [0, 1], [1, 1], [2, 1], [3, 1], [1, 2]].map(p => rectP(p[0], p[1], 1, 1)) },
    cuboid: {
      color: '#8fd19e', make: () => boxM(1.7, 1, 0.8),
      net: () => { const L = 1.7, H = 1, D = 0.8; return [rectP(D, 0, L, D), rectP(D, D, L, H), rectP(D, D + H, L, D), rectP(D, 2 * D + H, L, H), rectP(0, D, D, H), rectP(D + L, D, D, H)]; },
    },
    'square pyramid': {
      color: '#f6c26b', make: () => pyramidM([[-0.65, -0.65], [0.65, -0.65], [0.65, 0.65], [-0.65, 0.65]], -0.5, [0, 0.75, 0]),
      net: () => { const a = 1.3, s = Math.hypot(1.25, 0.65); return [rectP(0, 0, a, a), [[0, 0], [a, 0], [a / 2, -s]], [[0, a], [a, a], [a / 2, a + s]], [[0, 0], [0, a], [-s, a / 2]], [[a, 0], [a, a], [a + s, a / 2]]]; },
    },
    'triangular pyramid': {
      color: '#f4a6a0', make: () => { const e = 1.4, R = e / S3, H = e * Math.sqrt(2 / 3); return pyramidM(ring(3, R, 60), -H / 4, [0, 0.75 * H, 0]); },
      net: () => { const e = 1, A = [0, 0], B = [2 * e, 0], C = [e, -S3 * e], m1 = [e, 0], m2 = [1.5 * e, -S3 * e / 2], m3 = [0.5 * e, -S3 * e / 2]; return [[A, m1, m3], [m1, B, m2], [m3, m2, C], [m1, m2, m3]]; },
    },
    'triangular prism': {
      color: '#c9a8f0', make: () => prismM(ring(3, 0.6, 90).map(p => [p[1], p[0]]), 1.7, 'x'),
      net: () => { const t = 0.6 * S3, L = 1.7, h = t * S3 / 2; return [rectP(0, 0, t, L), rectP(t, 0, t, L), rectP(2 * t, 0, t, L), [[t, 0], [2 * t, 0], [1.5 * t, -h]], [[t, L], [2 * t, L], [1.5 * t, L + h]]]; },
    },
    'hexagonal prism': {
      color: '#7fd3cc', make: () => prismM(ring(6, 0.6), 1.3, 'y'),
      net: () => { const e = 0.6, H = 1.3, ap = e * S3 / 2, out = []; for (let k = 0; k < 6; k++) out.push(rectP(k * e, 0, e, H)); const hx = (cx, cy) => ring(6, e).map(p => [cx + p[0], cy + p[1]]); out.push(hx(1.5 * e, -ap), hx(1.5 * e, H + ap)); return out; },
    },
    cylinder: {
      color: '#f7a8c8', make: () => cylinderM(0.6, 1.4), counts: { f: '3 (2 flat faces, 1 curved surface)', e: '2 curved edges', v: '0' },
      net: () => { const r = 0.6, h = 1.4, w = 2 * Math.PI * r; return [rectP(0, 0, w, h), circP(w / 2, -r, r), circP(w / 2, h + r, r)]; },
    },
    cone: {
      color: '#ffb877', make: () => coneM(0.7, 1.4), counts: { f: '2 (1 flat face, 1 curved surface)', e: '1 curved edge', v: '1 (the apex)' },
      net: () => { const r = 0.7, l = Math.hypot(1.4, 0.7), th = 360 * r / l, n = 40, sec = [[0, 0]]; for (let k = 0; k <= n; k++) { const a = (90 - th / 2 + th * k / n) * D2R; sec.push([l * Math.cos(a), l * Math.sin(a)]); } return [sec, circP(0, l + r, r)]; },
    },
    sphere: { color: '#9cc7ef', sphere: true, counts: { f: '1 curved surface', e: '0', v: '0' } },
  };
  const ALIAS3 = {
    'square based pyramid': 'square pyramid', pyramid: 'square pyramid', 'square-based pyramid': 'square pyramid', tetrahedron: 'triangular pyramid',
    'triangle based pyramid': 'triangular pyramid', 'triangular based pyramid': 'triangular pyramid', prism: 'triangular prism', 'triangle prism': 'triangular prism',
    'hexagon prism': 'hexagonal prism', ball: 'sphere', box: 'cuboid', 'rectangular prism': 'cuboid',
  };
  const key3 = s => { s = String(s || '').toLowerCase().replace(/[-_]/g, ' ').replace(/\s+/g, ' ').trim(); if (SOLIDS[s]) return s; if (ALIAS3[s]) return ALIAS3[s]; const t = s.replace(/s$/, ''); return SOLIDS[t] ? t : (ALIAS3[t] || null); };
  function solid(spec) {
    const name = String((spec && typeof spec === 'object') ? (spec.name || spec.shape || '') : spec || '').trim(), k = key3(name);
    if (!k) return null;
    const D = SOLIDS[k], m = D.sphere ? { V: [], F: [], E: [], P: [], nF: 1, nE: 0, nV: 0 } : D.make();
    m.key = k; m.name = name; m.color = D.color; m.sphere = !!D.sphere; m.netFn = D.net;
    m.counts = D.counts || { f: String(m.nF), e: String(m.nE), v: String(m.nV) };
    // which faces meet at each edge and each corner
    m.adj = new Map(); m.vf = m.V.map(() => []);
    m.F.forEach((f, fi) => f.v.forEach((a, j) => {
      const b = f.v[(j + 1) % f.v.length], kk = Math.min(a, b) + '-' + Math.max(a, b);
      if (!m.adj.has(kk)) m.adj.set(kk, []); m.adj.get(kk).push(fi); m.vf[a].push(fi);
    }));
    m.maxR = m.sphere ? 0.8 : Math.max(...m.V.map(p => Math.hypot(p[0], p[1], p[2])));
    return m;
  }
  const LIGHT = unit3([-0.35, 0.6, 0.75]);
  function shade(hex, n) {
    const k = 0.62 + 0.45 * Math.max(0, dot3(n, LIGHT)), c = parseInt(hex.slice(1), 16);
    return '#' + [c >> 16, (c >> 8) & 255, c & 255].map(x => clamp(Math.round(x * k), 0, 255).toString(16).padStart(2, '0')).join('');
  }
  // one solid, turned to (yaw, pitch), drawn at cx, cy
  function render3(m, so, cx, cy, s) {
    let g = '';
    const fm = so.fm, em = so.em, vm = so.vm;
    if (m.sphere) {
      const r = s * 0.8, on = fm.includes(0);
      g += `<defs><radialGradient id="t3sg" cx="0.35" cy="0.3" r="0.75"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="${m.color}"/></radialGradient></defs>`;
      g += `<circle data-f="0" cx="${r1(cx)}" cy="${r1(cy)}" r="${r1(r)}" fill="${on ? GOLD : 'url(#t3sg)'}" stroke="${INK}" stroke-width="3.5"/>`;
      [t => [Math.cos(t), 0, Math.sin(t)], t => [Math.cos(t), Math.sin(t), 0]].forEach(fn => {
        const pts = Array.from({ length: 61 }, (x, k) => rot3(fn(k / 60 * 2 * Math.PI).map(c => c * 0.8), so.yaw, so.pitch));
        for (let k = 0; k < 60; k++) {
          const a = pts[k], b = pts[k + 1], front = a[2] + b[2] > 0;
          g += `<line x1="${r1(cx + s * a[0])}" y1="${r1(cy - s * a[1])}" x2="${r1(cx + s * b[0])}" y2="${r1(cy - s * b[1])}" stroke="#4a5a6a" stroke-width="${front ? 1.8 : 1.2}" ${front ? '' : 'stroke-dasharray="4 5"'} opacity="${front ? 0.55 : 0.35}" pointer-events="none"/>`;
        }
      });
      if (on) g += badge(cx, cy, 1, INK);
      return g;
    }
    const R = m.V.map(p => rot3(p, so.yaw, so.pitch)), S = R.map(p => [cx + s * p[0], cy - s * p[1]]), cen = avg3(R);
    const fi = m.F.map(f => {
      const ps = f.v.map(k => R[k]), c = avg3(ps); let n = newell(ps);
      if (dot3(n, sub3(c, cen)) < 0) n = n.map(x => -x);
      return { n, c, front: n[2] > 1e-4 };
    });
    const segFront = (a, b) => (m.adj.get(Math.min(a, b) + '-' + Math.max(a, b)) || []).some(x => fi[x].front);
    const line = (a, b, col, w, dash, extra = '') => `<line x1="${r1(S[a][0])}" y1="${r1(S[a][1])}" x2="${r1(S[b][0])}" y2="${r1(S[b][1])}" stroke="${col}" stroke-width="${w}" stroke-linecap="round" ${dash ? 'stroke-dasharray="7 6"' : ''} ${extra}/>`;
    m.F.forEach((f, i) => {
      if (!fi[i].front) return;
      const col = fm.includes(f.id) ? GOLD : shade(m.color, fi[i].n);
      g += `<polygon data-f="${f.id}" points="${P2(f.v.map(k => S[k]))}" fill="${col}" stroke="${f.flat ? 'none' : col}" stroke-width="${f.flat ? 0 : 1.2}" stroke-linejoin="round"/>`;
    });
    // marked faces at the back show faintly through, so a turned solid keeps its count
    m.F.forEach((f, i) => { if (!fi[i].front && fm.includes(f.id)) g += `<polygon points="${P2(f.v.map(k => S[k]))}" fill="${GOLD}" fill-opacity="0.3" stroke="none" pointer-events="none"/>`; });
    m.E.forEach(e => { if (!segFront(e.v[0], e.v[1])) g += line(e.v[0], e.v[1], em.includes(e.id) ? RED : '#4a5566', em.includes(e.id) ? 4.5 : 2.2, true, 'pointer-events="none"'); });
    // outline of a curved surface where it turns away
    m.adj.forEach((fs, kk) => {
      if (fs.length !== 2 || m.F[fs[0]].flat || m.F[fs[1]].flat || fi[fs[0]].front === fi[fs[1]].front) return;
      const ab = kk.split('-').map(Number); g += line(ab[0], ab[1], INK, 3.5, false, 'pointer-events="none"');
    });
    m.E.forEach(e => { if (segFront(e.v[0], e.v[1])) g += line(e.v[0], e.v[1], em.includes(e.id) ? RED : INK, em.includes(e.id) ? 7 : 3.5, false, 'pointer-events="none"'); });
    m.E.forEach(e => { g += line(e.v[0], e.v[1], '#000', segFront(e.v[0], e.v[1]) ? 20 : 13, false, `data-e="${e.id}" stroke-opacity="0" pointer-events="stroke"`); });
    // numbers: faces at their middle, edges at the part nearest the viewer, vertices beside the dot
    const away = (p, d) => { const dx = p[0] - cx, dy = p[1] - cy, L = Math.hypot(dx, dy) || 1; return [p[0] + dx / L * d, p[1] + dy / L * d]; };
    fm.forEach((id, n) => {
      const all = m.F.map((f, i) => i).filter(i => m.F[i].id === id), fr = all.filter(i => fi[i].front), use = fr.length ? fr : all;
      const c = avg3(use.map(i => fi[i].c)); g += badge(cx + s * c[0], cy - s * c[1], n + 1, fr.length ? INK : '#999', 12);
    });
    em.forEach((id, n) => {
      const segs = m.E.filter(e => e.id === id); if (!segs.length) return;
      const e = segs.reduce((a, b) => (R[a.v[0]][2] + R[a.v[1]][2] >= R[b.v[0]][2] + R[b.v[1]][2] ? a : b));
      const p = away([(S[e.v[0]][0] + S[e.v[1]][0]) / 2, (S[e.v[0]][1] + S[e.v[1]][1]) / 2], 18);
      g += badge(p[0], p[1], n + 1, segFront(e.v[0], e.v[1]) ? RED : '#c98', 11);
    });
    m.P.forEach((vi, j) => {
      const front = m.vf[vi].some(x => fi[x].front), k = vm.indexOf(j), p = S[vi];
      if (k >= 0) { g += `<circle cx="${r1(p[0])}" cy="${r1(p[1])}" r="${front ? 9 : 7}" fill="${RED}" fill-opacity="${front ? 1 : 0.55}" stroke="#fff" stroke-width="2" pointer-events="none"/>`; const q = away(p, 24); g += badge(q[0], q[1], k + 1, front ? RED : '#c98', 11); }
      g += `<circle data-v="${j}" cx="${r1(p[0])}" cy="${r1(p[1])}" r="${front ? 16 : 12}" fill="#000" fill-opacity="0"/>`;
    });
    return g;
  }
  // the flat faces of a solid as 2D shapes, each in its own plane
  function flatFaces(m) {
    const out = [];
    m.F.forEach(f => {
      if (!f.flat) return;
      const ps = f.v.map(k => m.V[k]), n = newell(ps), u = unit3(sub3(ps[1], ps[0])), w = unit3(cross3(n, u));
      let p2 = ps.map(p => { const d = sub3(p, ps[0]); return [dot3(d, u), dot3(d, w)]; });
      if (p2.reduce((s, p) => s + p[1], 0) > 0) p2 = p2.map(p => [p[0], -p[1]]);
      const k = p2.length, L = p2.map((p, i) => Math.hypot(p2[(i + 1) % k][0] - p[0], p2[(i + 1) % k][1] - p[1]));
      let name = k === 3 ? 'triangle' : k === 6 ? 'hexagon' : k > 12 ? 'circle' : k === 4 ? (Math.abs(L[0] - L[1]) < 1e-6 ? 'square' : 'rectangle') : k + ' sides';
      out.push({ pts: p2, name });
    });
    const order = ['square', 'rectangle', 'triangle', 'hexagon', 'circle'];
    return out.sort((a, b) => order.indexOf(a.name) - order.indexOf(b.name));
  }
  const plural = (n, w) => n + ' ' + (n === 1 ? w : w + 's');
  // fit 2D polygons (already laid out) into a box
  function fitPolys(polys, x, y, w, h) {
    const all = [].concat(...polys), xs = all.map(p => p[0]), ys = all.map(p => p[1]);
    const x0 = Math.min(...xs), y0 = Math.min(...ys), bw = Math.max(...xs) - x0 || 1, bh = Math.max(...ys) - y0 || 1, k = Math.min(w / bw, h / bh, 140);
    const ox = x + (w - bw * k) / 2, oy = y + (h - bh * k) / 2;
    return polys.map(pl => pl.map(p => [ox + (p[0] - x0) * k, oy + (p[1] - y0) * k]));
  }

  function shapes3d(b, cfg, fresh) {
    const f = frame(b, 'Change shapes');
    const st = Object.assign({ shapes: ['cube', 'square pyramid', 'cylinder'] }, cfg, { rev: {} });
    if (cfg.shape && !cfg.shapes) st.shapes = [cfg.shape];
    const W = 900, YAW = -32 * D2R, PITCH = 22 * D2R;
    let sols = [], act = 0, opt = {}, geo = [];
    const setup = () => {
      st.rev = {}; act = 0;
      let list = listOf(st.shapes).map(solid).filter(Boolean);
      if (!list.length) list = ['cube'].map(solid);
      sols = list.slice(0, 8).map(m => ({ m, yaw: YAW, pitch: PITCH, fm: [], em: [], vm: [] }));
      const sh = showSet(st.show);
      opt = { faces2d: sh.has('faces2d') || sh.has('flat faces'), net: sh.has('net') };
      sols.forEach(so => {
        if (sh.has('faces')) so.fm = allIds(so.m.nF);
        if (sh.has('edges')) so.em = allIds(so.m.nE);
        if (sh.has('vertices')) so.vm = allIds(so.m.nV);
      });
    };
    const allIds = n => Array.from({ length: n }, (x, i) => i);
    const label = (so, i) => (st.hideNames && !shown(st, 'n' + i)) ? 'Shape ' + (i + 1) : String(so.m.name).replace(/\b(?:cuboid|rectangular prism)\b/gi, 'rectangular prism');
    function extra(m, x, y, w, h) {
      let g = `<rect x="${x + 6}" y="${y + 6}" width="${w - 12}" height="${h - 12}" rx="12" fill="#fafbfd" stroke="#ccd" stroke-width="2"/>`;
      const title = (s) => T(x + w / 2, y + 30, s, 22);
      if (opt.net) {
        if (m.sphere) return g + title('Net of a sphere') + T(x + w / 2, y + h / 2 - 14, 'A sphere has no net.', 22, '#555', 'middle', 400) + T(x + w / 2, y + h / 2 + 18, 'It has no flat faces.', 22, '#555', 'middle', 400);
        const polys = fitPolys(m.netFn(), x + 24, y + 56, w - 48, h - 76);
        g += title('Net of a ' + m.name);
        polys.forEach((pl, i) => { g += `<polygon points="${P2(pl)}" fill="${pl.length > 20 && i === 0 && m.key === 'cone' ? '#ffd7a8' : shade(m.color, [0, 0, 1])}" fill-opacity="0.75" stroke="${INK}" stroke-width="2.5" stroke-linejoin="round"/>`; });
        return g;
      }
      // flat faces as 2D shapes, laid out in rows at true relative size
      const fl = m.sphere ? [] : flatFaces(m), curved = m.counts.f.includes('curved');
      const cnt = {}; fl.forEach(x => { cnt[x.name] = (cnt[x.name] || 0) + 1; });
      const words = Object.keys(cnt).map(k => plural(cnt[k], k));
      if (curved) words.push('1 curved surface');
      g += title('Faces: ' + (words.join(', ') || 'none'));
      if (!fl.length) return g + T(x + w / 2, y + h / 2 + 10, 'No flat faces', 22, '#555', 'middle', 400);
      const bb = fl.map(q => { const xs = q.pts.map(p => p[0]), ys = q.pts.map(p => p[1]); return { x0: Math.min(...xs), y0: Math.min(...ys), w: Math.max(...xs) - Math.min(...xs), h: Math.max(...ys) - Math.min(...ys) }; });
      const AW = w - 40, AH = h - 80, gap = 16, lab = 24;
      const flow = k => { const rows = []; let row = [], rw = 0; bb.forEach((q, i) => { const iw = q.w * k; if (row.length && rw + gap + iw > AW) { rows.push(row); row = []; rw = 0; } rw += (row.length ? gap : 0) + iw; row.push(i); }); if (row.length) rows.push(row); return rows; };
      let lo = 1, hi = 160;
      for (let it = 0; it < 30; it++) { const k = (lo + hi) / 2, rows = flow(k), th = rows.reduce((s, r) => s + Math.max(...r.map(i => bb[i].h * k)) + lab + 8, 0); if (th <= AH) lo = k; else hi = k; }
      const k = lo, rows = flow(k);
      let yy = y + 56 + (AH - rows.reduce((s, r) => s + Math.max(...r.map(i => bb[i].h * k)) + lab + 8, 0)) / 2;
      rows.forEach(r => {
        const rh = Math.max(...r.map(i => bb[i].h * k)), rw = r.reduce((s, i) => s + bb[i].w * k, 0) + gap * (r.length - 1);
        let xx = x + 20 + (AW - rw) / 2;
        r.forEach(i => {
          const q = bb[i], pts = fl[i].pts.map(p => [xx + (p[0] - q.x0) * k, yy + (rh - q.h * k) / 2 + (p[1] - q.y0) * k]);
          g += `<polygon points="${P2(pts)}" fill="${shade(m.color, [0, 0, 1])}" fill-opacity="0.8" stroke="${INK}" stroke-width="2.5"/>` + T(xx + q.w * k / 2, yy + rh + lab / 2 + 2, fl[i].name, 16, '#444', 'middle', 400);
          xx += q.w * k + gap;
        });
        yy += rh + lab + 8;
      });
      return g;
    }
    function draw(reset) {
      if (reset) setup();
      const n = sols.length, ex = opt.net || opt.faces2d;
      let cells, exBox = null, H;
      if (ex && n === 1) { cells = [[0, 0, 400, 400]]; exBox = [400, 0, 500, 400]; H = 400; }
      else {
        const per = Math.min(n, 4), rows = Math.ceil(n / per), cw = W / per, ch = n > 4 ? 290 : 360;
        cells = sols.map((x, i) => [(i % per) * cw, Math.floor(i / per) * ch, cw, ch]); H = rows * ch;
        if (ex) { exBox = [0, H, W, 340]; H += 340; }
      }
      geo = cells;
      let g = '';
      sols.forEach((so, i) => {
        const [x, y, w, h] = cells[i], cx = x + w / 2, cy = y + (h - 46) / 2 + 4, s = (Math.min(w, h - 56) / 2 - 14) / so.m.maxR;
        g += `<g data-sol="${i}"><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#fff" fill-opacity="0"/>` + render3(so.m, so, cx, cy, s);
        const ny = y + h - 24, nm = String(so.m.name).replace(/\b(?:cuboid|rectangular prism)\b/gi, 'rectangular prism');
        g += st.hideNames ? qbox(st, 'n' + i, cx, ny, nm, 22) : T(cx, ny, nm, 24, n > 1 && i === act ? BLUE : INK);
        g += '</g>';
      });
      if (exBox) g += extra(sols[act].m, ...exBox);
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      f.out.innerHTML = sols.map((so, i) => {
        const c = so.m.counts, t = [];
        if (so.fm.length) t.push(plural(so.fm.length, so.m.sphere ? 'surface' : 'face'));
        if (so.em.length) t.push(plural(so.em.length, 'edge'));
        if (so.vm.length) t.push(so.vm.length + (so.vm.length === 1 ? ' vertex' : ' vertices'));
        return `<div class="t3-line"><b>${esc(label(so, i))}:</b> Faces ${hq(st, 'f' + i, c.f)} Edges ${hq(st, 'e' + i, c.e)} Vertices ${hq(st, 'v' + i, c.v)}${t.length ? ' <small>(marked ' + t.join(', ') + ')</small>' : ''}</div>`;
      }).join('');
      mark(bF, opt.faces2d); mark(bN, opt.net);
    }
    const v = f.view;
    dragger(v, e => {
      const g = e.target.closest && e.target.closest('[data-sol]'); if (!g || (e.target.closest('[data-q]'))) return null;
      const i = +g.getAttribute('data-sol'); return { i, yaw: sols[i].yaw, pitch: sols[i].pitch };
    }, (d, dx, dy) => { const so = sols[d.i]; so.yaw = d.yaw + dx * 0.011; so.pitch = clamp(d.pitch + dy * 0.011, -1.45, 1.45); act = d.i; draw(); });
    v.addEventListener('click', e => {
      if (justDragged(v)) return;
      const t = e.target, q = t.closest && t.closest('[data-q]');
      if (q) { const k = q.getAttribute('data-q'); st.rev[k] = !st.rev[k]; draw(); return; }
      const g = t.closest && t.closest('[data-sol]'); if (!g) return;
      const i = +g.getAttribute('data-sol'), so = sols[i];
      const vx = t.closest('[data-v]'), ed = t.closest('[data-e]'), fc = t.closest('[data-f]');
      if (vx) toggleIn(so.vm, +vx.getAttribute('data-v'));
      else if (ed) toggleIn(so.em, +ed.getAttribute('data-e'));
      else if (fc) toggleIn(so.fm, +fc.getAttribute('data-f'));
      act = i; draw();
    });
    tapHQ(f.out, st, () => draw());
    const bF = btn(f.btns, 'Faces', () => { opt.faces2d = !opt.faces2d; if (opt.faces2d) opt.net = false; draw(); });
    const bN = btn(f.btns, 'Net', () => { opt.net = !opt.net; if (opt.net) opt.faces2d = false; draw(); });
    const all = (k, n) => { const on = sols.some(so => so[k].length < so.m[n]); sols.forEach(so => { so[k] = on ? allIds(so.m[n]) : []; }); draw(); };
    btn(f.btns, 'Shade faces', () => all('fm', 'nF'));
    btn(f.btns, 'Mark edges', () => all('em', 'nE'));
    btn(f.btns, 'Dot vertices', () => all('vm', 'nV'));
    btn(f.btns, 'Clear', () => { sols.forEach(so => { so.fm = []; so.em = []; so.vm = []; }); draw(); });
    btn(f.btns, '◀ Turn', () => { sols.forEach(so => { so.yaw -= 30 * D2R; }); draw(); });
    btn(f.btns, 'Turn ▶', () => { sols.forEach(so => { so.yaw += 30 * D2R; }); draw(); });
    btn(f.btns, 'Tip ▲', () => { sols.forEach(so => { so.pitch = clamp(so.pitch + 30 * D2R, -1.45, 1.45); }); draw(); });
    btn(f.btns, 'Tip ▼', () => { sols.forEach(so => { so.pitch = clamp(so.pitch - 30 * D2R, -1.45, 1.45); }); draw(); });
    btn(f.btns, 'Reset view', () => { sols.forEach(so => { so.yaw = YAW; so.pitch = PITCH; }); draw(); });
    showAll(f.btns, st, () => draw());
    const names = () => listOf(st.shapes).map(x => (x && typeof x === 'object') ? (x.name || x.shape) : x);
    const flds = () => fields(f.row, [
      { l: 'Shapes', t: 'list', get: names, set: x => { st.shapes = x; } },
      { l: 'Add', t: 'sel', o: [['', 'choose a shape']].concat(Object.keys(SOLIDS).map(k => [k, k])), get: () => '', set: x => { if (x) st.shapes = names().concat([x]); } },
      { l: 'Hide names', t: 'chk', get: () => !!st.hideNames, set: x => { st.hideNames = x; } },
    ], r => { draw(r); flds(); });
    flds(); setup(); draw(); if (fresh) f.set.open = true;
  }

  /* ========== 3. Volume explorer ========== */
  const LAYER = ['#7fb3e6', '#8fd19e', '#f6d06b', '#f4a6a0', '#c9a8f0', '#7fd3cc', '#f7a8c8', '#ffb877', '#a9c4e8', '#c3e09a'];
  const tint = (hex, k) => { const c = parseInt(hex.slice(1), 16); return '#' + [c >> 16, (c >> 8) & 255, c & 255].map(x => clamp(Math.round(x * k), 0, 255).toString(16).padStart(2, '0')).join(''); };
  function volume(b, cfg, fresh) {
    const f = frame(b, 'Change numbers');
    const st = Object.assign({}, cfg, { rev: {} });
    if (fresh) Object.assign(st, { l: 4, w: 3, h: 2, layers: true });
    const W = 900, DEF = { l: 4, w: 3, h: 2 }, KEYS = ['l', 'w', 'h'], WORD = { l: 'length', w: 'width', h: 'height' };
    let d = {}, unk = {}, built = 0, turn = 0, cap = null, boxOn = true;
    const setup = () => {
      st.rev = {}; unk = {};
      const nq = KEYS.filter(k => isQ(st[k])).length, V = num(st.volume);
      const known = KEYS.filter(k => !isQ(st[k]) && fin(num(st[k]))).map(k => num(st[k]));
      let qi = 0;
      KEYS.forEach(k => {
        let v;
        if (isQ(st[k])) {
          unk[k] = true; v = Array.isArray(st.answers) ? num(st.answers[qi]) : NaN;
          if (!fin(v) && nq === 1 && st.answer != null) v = num(st.answer);
          if (!fin(v) && nq === 1 && fin(V) && known.length === 2) v = V / (known[0] * known[1]);
          qi++;
        } else v = num(st[k]);
        d[k] = clamp(Math.round(fin(v) && v > 0 ? v : DEF[k]), 1, 10);
      });
      built = st.layers ? clamp(Math.round(num(st.built)) || 1, 0, d.h) : d.h;
      boxOn = !(st.capacity != null && st.l == null && st.w == null && st.h == null);
      cap = null;
      const c = st.capacity;
      if (c != null && c !== '') {
        const o = typeof c === 'object' ? c : { ml: c };
        const u = o.l != null ? 'l' : o.L != null ? 'L' : o.mL != null ? 'mL' : 'ml', a = num(o[u]);
        const big = /^l$/i.test(u), amt = fin(a) && a >= 0 ? a : (big ? 1 : 250);
        let max = num(o.max);
        if (!fin(max) || max < amt) max = (big ? [1, 2, 3, 4, 5, 10, 20] : [100, 200, 250, 500, 1000, 2000, 5000]).find(x => x >= amt) || Math.ceil(amt);
        const ST = { 100: [20, 10], 200: [50, 10], 250: [50, 10], 500: [100, 50], 1000: [100, 50], 2000: [500, 100], 5000: [1000, 500] };
        let major = num(o.step), minor;
        if (big) { if (!fin(major)) major = max <= 5 ? 1 : max <= 10 ? 2 : 5; minor = major / 2; }
        else { const t = ST[max] || [max / 5, max / 10]; if (!fin(major)) major = t[0]; minor = Math.min(major, t[1]); }
        cap = { u, amt, max, major, minor };
      }
    };
    const vu = () => { const u = st.unit == null || st.unit === '' ? 'cm³' : String(st.unit); return /³$/.test(u) ? { lin: u.replace(/³$/, ''), vol: u } : { lin: '', vol: u }; };
    const volTxt = n => { const u = vu().vol; return u === 'cubes' ? plural(n, 'cube') : fmtN(n) + ' ' + u; };
    const linTxt = n => vu().lin ? n + ' ' + vu().lin : String(n);
    function cuboid(x0, y0, aw, ah) {
      const L = turn % 2 ? d.w : d.l, D = turn % 2 ? d.l : d.w, H = d.h, kx = turn % 2 ? 'w' : 'l', kz = turn % 2 ? 'l' : 'w';
      const c30 = 0.866, s = Math.min(52, (aw - 150) / ((L + D) * c30), (ah - 100) / (H + (L + D) * 0.5));
      const bw = (L + D) * c30 * s, bh = H * s + (L + D) * 0.5 * s;
      const ox = x0 + (aw - bw) / 2 + D * c30 * s + 20, oy = y0 + (ah - bh) / 2 + H * s - 10;
      const P = (x, y, z) => [ox + (x - z) * c30 * s, oy + (x + z) * 0.5 * s - y * s];
      const poly = (pts, fill) => `<polygon points="${P2(pts)}" fill="${fill}" stroke="${INK}" stroke-width="1.6" stroke-linejoin="round"/>`;
      let g = '';
      // the full box as a dashed outline while it is being built
      if (built < H) {
        const e = [[[0, built, D], [0, H, D]], [[L, built, D], [L, H, D]], [[L, built, 0], [L, H, 0]], [[0, H, 0], [L, H, 0]], [[L, H, 0], [L, H, D]], [[L, H, D], [0, H, D]], [[0, H, D], [0, H, 0]]];
        if (built === 0) e.push([[0, 0, D], [L, 0, D]], [[L, 0, D], [L, 0, 0]]);
        e.forEach(q => { const a = P(...q[0]), b2 = P(...q[1]); g += `<line x1="${r1(a[0])}" y1="${r1(a[1])}" x2="${r1(b2[0])}" y2="${r1(b2[1])}" stroke="#8a96a6" stroke-width="2.5" stroke-dasharray="8 6"/>`; });
      }
      const cubes = [];
      for (let k = 0; k < built; k++) for (let i = 0; i < L; i++) for (let j = 0; j < D; j++) cubes.push([i, k, j]);
      cubes.sort((a, b2) => (a[0] + a[1] + a[2]) - (b2[0] + b2[1] + b2[2]));
      cubes.forEach(([i, k, j]) => {
        const col = st.layers ? LAYER[k % LAYER.length] : LAYER[0];
        if (k === built - 1) g += poly([P(i, k + 1, j), P(i + 1, k + 1, j), P(i + 1, k + 1, j + 1), P(i, k + 1, j + 1)], tint(col, 1.12));
        if (i === L - 1) g += poly([P(i + 1, k, j), P(i + 1, k + 1, j), P(i + 1, k + 1, j + 1), P(i + 1, k, j + 1)], tint(col, 0.78));
        if (j === D - 1) g += poly([P(i, k, j + 1), P(i + 1, k, j + 1), P(i + 1, k + 1, j + 1), P(i, k + 1, j + 1)], tint(col, 0.93));
      });
      // edge labels: the number with its word
      const lab = (k, px, py, anchorX) => {
        const val = linTxt(d[k]);
        return (unk[k] ? qbox(st, 'd' + k, px, py, val, 24) : T(px, py, val, 26)) + T(px, py + 26, WORD[k], 18, '#555', 'middle', 400);
      };
      const a = P(0, 0, D), b2 = P(L, 0, D), c = P(L, 0, 0), top = P(0, H, D);
      g += lab(kx, (a[0] + b2[0]) / 2 - 22, (a[1] + b2[1]) / 2 + 34);
      g += lab(kz, (b2[0] + c[0]) / 2 + 30, (b2[1] + c[1]) / 2 + 30);
      g += lab('h', a[0] - 56, (a[1] + top[1]) / 2 - 10);
      return g;
    }
    function jug(x0, y0, aw, ah) {
      const c = cap, bx = x0 + aw / 2 - 30, bw = 130, top = y0 + 50, bot = y0 + ah - 60, ih = bot - top - 10;
      const yOf = v => bot - v / c.max * ih;
      let g = c.amt > 0 ? `<path d="M${bx} ${r1(yOf(c.amt))} H${bx + bw} V${bot} Q${bx + bw} ${bot + 10} ${bx + bw - 10} ${bot + 10} H${bx + 10} Q${bx} ${bot + 10} ${bx} ${bot} Z" fill="#8ecbf0" fill-opacity="0.85"/>` : '';
      g += `<path d="M${bx - 8} ${top - 8} L${bx} ${top} L${bx} ${bot} Q${bx} ${bot + 10} ${bx + 10} ${bot + 10} L${bx + bw - 10} ${bot + 10} Q${bx + bw} ${bot + 10} ${bx + bw} ${bot} L${bx + bw} ${top}" fill="none" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/>`;
      const nT = Math.round(c.max / c.minor);
      for (let t = 0; t <= nT; t++) {
        const v = t * c.minor, y = yOf(v), maj = Math.abs(v / c.major - Math.round(v / c.major)) < 1e-6;
        g += `<line x1="${bx}" y1="${r1(y)}" x2="${bx + (maj ? 34 : 18)}" y2="${r1(y)}" stroke="${INK}" stroke-width="${maj ? 3 : 2}"/>`;
        if (maj) g += T(bx - 10, y, fmtN(+v.toFixed(3)) + ' ' + c.u, 18, INK, 'end', 700);
      }
      g += T(bx + bw / 2, bot + 34, 'Reading: tap below', 16, '#666', 'middle', 400);
      if (st.cm3ml) g += T(bx + bw / 2, top - 26, '1 cm³ = 1 ml', 20, BLUE);
      return g;
    }
    function draw(reset) {
      if (reset) setup();
      const Hh = 430;
      let g = '';
      if (boxOn) g += cuboid(0, 0, cap ? 600 : W, Hh);
      if (cap) g += jug(boxOn ? 600 : 300, 0, 300, Hh);
      f.view.innerHTML = svgOpen(W, Hh) + g + '</svg>';
      const lw = d.l * d.w, n = lw * built, V = lw * d.h, dim = k => unk[k] ? hq(st, 'd' + k, String(d[k])) : '<b>' + d[k] + '</b>';
      let o = '';
      if (boxOn) {
        o += `<div class="t3-line">Cubes: ${hq(st, 'n', String(n))} <small>(${built} of ${d.h} ${d.h === 1 ? 'layer' : 'layers'} built)</small></div>`;
        o += `<div class="t3-line">length × width × height = ${dim('l')} × ${dim('w')} × ${dim('h')} = ${hq(st, 'lwh', fmtN(V))}</div>`;
        o += `<div class="t3-line">cubes in one layer × layers = ${hq(st, 'lay1', String(lw))} × <b>${built}</b> = ${hq(st, 'lay', String(n))}</div>`;
        o += `<div class="t3-line">Volume: ${hq(st, 'v', volTxt(V))}</div>`;
        if (st.cm3ml && vu().vol === 'cm³') o += `<div class="t3-line"><small>1 cm³ = 1 ml, so ${fmtN(V)} cm³ =</small> ${hq(st, 'ml', fmtN(V) + ' ml')}</div>`;
      }
      if (cap) o += `<div class="t3-line">Capacity reading: ${hq(st, 'cap', fmtN(+cap.amt.toFixed(3)) + ' ' + cap.u)}</div>`;
      f.out.innerHTML = o;
      boxBtns.forEach(x => { x.style.display = boxOn ? '' : 'none'; });
      capBtns.forEach(x => { x.style.display = cap ? '' : 'none'; });
    }
    f.view.addEventListener('click', e => { const q = e.target.closest && e.target.closest('[data-q]'); if (!q) return; const k = q.getAttribute('data-q'); st.rev[k] = !st.rev[k]; draw(); });
    tapHQ(f.out, st, () => draw());
    const boxBtns = [], capBtns = [];
    const B = (l, fn, list) => { const x = btn(f.btns, l, fn); list.push(x); return x; };
    B('Add a layer', () => { if (built < d.h) { built++; draw(); } }, boxBtns);
    B('Remove a layer', () => { if (built > 0) { built--; draw(); } }, boxBtns);
    B('Build all', () => { built = d.h; draw(); }, boxBtns);
    const dimBtn = (k, dv) => () => {
      const full = built === d.h; d[k] = clamp(d[k] + dv, 1, 10); st[k] = d[k]; unk[k] = false;
      if (k === 'h') built = full && !st.layers ? d.h : Math.min(built, d.h);
      st.rev = {}; draw();
    };
    KEYS.forEach(k => { B(WORD[k][0].toUpperCase() + WORD[k].slice(1) + ' −', dimBtn(k, -1), boxBtns); B(WORD[k][0].toUpperCase() + WORD[k].slice(1) + ' +', dimBtn(k, 1), boxBtns); });
    B('◀ Turn', () => { turn = (turn + 3) % 4; draw(); }, boxBtns);
    B('Turn ▶', () => { turn = (turn + 1) % 4; draw(); }, boxBtns);
    B('Pour out', () => { if (!cap) return; cap.amt = Math.max(0, +(cap.amt - cap.minor).toFixed(3)); st.rev.cap = false; draw(); }, capBtns);
    B('Pour in', () => { if (!cap) return; cap.amt = Math.min(cap.max, +(cap.amt + cap.minor).toFixed(3)); st.rev.cap = false; draw(); }, capBtns);
    showAll(f.btns, st, () => draw());
    const capGet = () => { const c = st.capacity; if (c == null) return ''; return typeof c === 'object' ? (c.ml != null ? c.ml : '') : c; };
    fields(f.row, [
      { l: 'Length', t: 'num', get: () => st.l, set: x => { st.l = x; } },
      { l: 'Width', t: 'num', get: () => st.w, set: x => { st.w = x; } },
      { l: 'Height', t: 'num', get: () => st.h, set: x => { st.h = x; } },
      { l: 'Unit', t: 'sel', o: [['cm³', 'cm³'], ['cubes', 'cubes'], ['m³', 'm³']], get: () => st.unit || 'cm³', set: x => { st.unit = x; } },
      { l: 'Build layer by layer', t: 'chk', get: () => !!st.layers, set: x => { st.layers = x; } },
      { l: 'Capacity (ml)', t: 'num', get: capGet, set: x => { if (x == null || x === '') delete st.capacity; else st.capacity = { ml: x }; } },
      { l: '1 cm³ = 1 ml', t: 'chk', get: () => !!st.cm3ml, set: x => { st.cm3ml = x; } },
    ], draw);
    setup(); draw(); if (fresh) f.set.open = true;
  }

  const X = window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    // the kit 2D shapes (lessons/player/tk/shapes2d.js) unless ⚙ "New tools (beta)" is off
    shapes2d: ['⬠ 2D shapes', c => (window.AwsajTK && window.AwsajTK.wants('shapes2d')) ? window.AwsajTK.open('shapes2d', c) : open('p-shapes2d', '2D shapes: tap sides and vertices, drag to move', c, shapes2d, 90, 60)],
    shapes3d: ['🧊 3D shapes', c => (window.AwsajTK && window.AwsajTK.wants('shapes3d')) ? window.AwsajTK.open('shapes3d', c) : open('p-shapes3d', '3D shapes: drag to turn, tap faces, edges and vertices', c, shapes3d, 100, 60)],
    // the kit volume (lessons/player/tk/volume.js) unless ⚙ "New tools (beta)" is off
    volume: ['📦 Volume explorer', c => (window.AwsajTK && window.AwsajTK.wants('volume')) ? window.AwsajTK.open('volume', c) : open('p-volume', 'Volume explorer', c, volume, 110, 60)],
  });
  // for testing: the shape data behind the tools
  window.AwsajTools3d = { shape2, solid, render3, flatFaces, fitPolys, SOLIDS, keys: ['shapes2d', 'shapes3d', 'volume'], extra: X };   // render3 / flatFaces / fitPolys: the kit 3D shapes (tk/shapes3d.js)
})();
