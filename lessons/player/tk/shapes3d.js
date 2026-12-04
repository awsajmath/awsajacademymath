/* Kit tool: shapes3d (3D shapes). Key and set-up keys as before: { k: 'shapes3d', shapes: ['cube', 'cylinder'] | shape: 'cube'
   (up to 8; cube cuboid 'square pyramid' 'triangular pyramid' 'triangular prism' 'hexagonal prism' cylinder cone sphere and
   their other names), show: ['faces' | 'edges' | 'vertices' (marked and counted) | 'faces2d' (the flat faces as 2D shapes) |
   'net'], hideNames: true, ask: 'faces' | 'edges' | 'vertices' (what Show steps counts) }. Drawing and nets: tools3d.js.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag a shape to turn it; tap a face, edge or corner = mark it
   (a number on it: count them one at a time; tap it again = unmark it); tap a shape's name = show or hide the names.
   Under the picture: the picked shape's Faces · Edges · Vertices (each a "?" to show). Behind the gear: Faces, Edges,
   Vertices (count them all: a number on each, and the count shows; again = take the numbers away), Open it out
   (No | 2D faces | Net), Hide the names / Show the names, Turn it back, Clear the marks. Show steps: one face (or edge,
   or vertex) marked and lit a step with the count so far, turning the shape right round for the back, then how many. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  const D2R = Math.PI / 180, YAW = -32 * D2R, PITCH = 22 * D2R;
  const T3 = () => window.AwsajTools3d || {};
  const MESH = {};
  const mesh = name => { if (!(name in MESH)) MESH[name] = T3().solid ? T3().solid(name) : null; return MESH[name]; };
  // US name on screen (the solid's key stays 'cuboid'): a cuboid is a rectangular prism
  const US = t => String(t).replace(/\bcuboids\b/gi, 'rectangular prisms').replace(/\bcuboid\b/gi, 'rectangular prism');
  const all = n => Array.from({ length: n }, (_, i) => i);
  const KIND = { f: ['fm', 'nF', 'faces', 'Faces'], e: ['em', 'nE', 'edges', 'Edges'], v: ['vm', 'nV', 'vertices', 'Vertices'] };
  const ASK = { faces: 'f', face: 'f', f: 'f', edges: 'e', edge: 'e', e: 'e', vertices: 'v', vertex: 'v', corners: 'v', v: 'v' };
  const namesOf = cfg => (cfg.shape && !cfg.shapes ? [cfg.shape] : Array.isArray(cfg.shapes) ? cfg.shapes : cfg.shapes ? String(cfg.shapes).split(/\s*,\s*/) : []).map(x => x && typeof x === 'object' ? (x.name || x.shape) : x).filter(n => mesh(n));
  /* how big a shape draws in a w x h box (cell units per model unit): as big as it is wide all the way round (turning it
     left or right never changes its size) and as tall as it stands at the start, so it fills its cell; the sphere and
     solids that would turn past the cell keep to their whole radius */
  const fitR = {};
  function scaleIn(m, w, h) {
    if (!(m.key in fitR)) {
      let rx = 0, ry = 0; const cp = Math.cos(PITCH), sp = Math.sin(PITCH);
      (m.sphere ? [] : m.V).forEach(p => { rx = Math.max(rx, Math.hypot(p[0], p[2])); for (let a = 0; a < 24; a++) { const t = a * Math.PI / 12, z1 = -p[0] * Math.sin(t) + p[2] * Math.cos(t); ry = Math.max(ry, Math.abs(p[1] * cp - z1 * sp)); } });
      fitR[m.key] = m.sphere ? [m.maxR, m.maxR] : [Math.max(rx, m.maxR * 0.75), Math.max(ry, m.maxR * 0.75)];
    }
    const [rx, ry] = fitR[m.key]; return Math.min((w / 2 - 6) / rx, (h / 2 - 6) / ry);
  }
  const def = {
    key: 'shapes3d', title: '3D shapes', icon: '🧊', place: 'tab', kit: 'Shapes', headH: 0, fluid: 'both',
    // one shape on its own stands tall (the controls beside it); several in a row or a net: the controls under them
    ctrlAt: ctx => ctx.s.sols.length === 1 && !ctx.s.ex ? 'side' : 'under', winId: 'p-shapes3d',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) {
      let names = namesOf(cfg); if (!cfg.shape && !cfg.shapes) names = ['cube', 'square pyramid', 'cylinder'].filter(n => mesh(n));
      if (!names.length) names = ['cube'];
      const sh = new Set((Array.isArray(cfg.show) ? cfg.show : cfg.show ? String(cfg.show).split(/\s*,\s*/) : []).map(x => String(x).toLowerCase()));
      const sols = names.slice(0, 8).map(n => { const m = mesh(n); return { name: n, yaw: YAW, pitch: PITCH, fm: sh.has('faces') ? all(m.nF) : [], em: sh.has('edges') ? all(m.nE) : [], vm: sh.has('vertices') ? all(m.nV) : [] }; });
      return { sols, act: 0, ex: sh.has('net') ? 'net' : sh.has('faces2d') || sh.has('flat faces') ? 'faces2d' : '', hideNames: !!cfg.hideNames, ask: ASK[String(cfg.ask || '').toLowerCase()] || '', rev: cfg.hideNames ? {} : { n: true } };
    },
    fix(ctx) { ctx.s.sols = ctx.s.sols.filter(so => mesh(so.name)); if (!ctx.s.sols.length) ctx.s.sols = this.init({}).sols; ctx.s.act = clamp(ctx.s.act, 0, ctx.s.sols.length - 1); ctx.s.ask = ctx.s.ask || ''; },
    // the picked shape's counts: each a "?" to show (its name is on the picture)
    read(ctx) {
      const s = ctx.s, so = s.sols[s.act], m = mesh(so.name), c = m.counts, pre = s.sols.length > 1 ? (ctx.shown('n') ? US(m.key) : 'Shape ' + (s.act + 1)) + ': ' : '';
      return [{ k: 'f' + s.act, label: pre + 'Faces', val: c.f }, { k: 'e' + s.act, label: 'Edges', val: c.e }, { k: 'v' + s.act, label: 'Vertices', val: c.v }];
    },
    controls(ctx) {
      const s = ctx.s, i = s.act, so = s.sols[i], m = mesh(so.name), turned = so.yaw !== YAW || so.pitch !== PITCH, any = s.sols.some(x => x.fm.length || x.em.length || x.vm.length);
      const cnt = kind => { const [mk, nk, word, Word] = KIND[kind], n = m[nk], on = n > 0 && so[mk].length >= n;
        return { t: 'btn', k: 'c' + kind, label: on ? `Take the numbers off the ${word}` : `Count the ${word}`, html: Word, ic: 'check', on, opt: true, dis: !n, why: `It has no ${word}`,
          run: () => { so[mk] = on ? [] : all(n); if (!on) s.rev[kind + i] = true; } }; };
      return [cnt('f'), cnt('e'), cnt('v'),
        { t: 'seg', k: 'ex', label: 'Open it out', val: s.ex, opt: true, opts: [['', 'No'], ['faces2d', '2D faces'], ['net', 'Net']], pick: v => { s.ex = v; } },
        ctx.shown('n') ? { t: 'btn', k: 'names', label: 'Hide the names', ic: 'eyeoff', opt: true, run: () => { s.rev.n = false; s.all = false; } }
          : { t: 'btn', k: 'names', label: 'Show the names', ic: 'eye', opt: true, run: () => { s.rev.n = true; } },
        { t: 'btn', k: 'front', label: 'Turn it back', ic: 'undo', opt: true, dis: !turned, why: 'It has not been turned', run: () => { so.yaw = YAW; so.pitch = PITCH; } },
        { t: 'btn', k: 'clear', label: 'Clear the marks', ic: 'trash', opt: true, dis: !any, why: 'Nothing is marked', run: () => { s.sols.forEach(x => { x.fm = []; x.em = []; x.vm = []; }); } },
      ];
    },
    // what the model shows (tools_touch_test): the names on show, the picked shape's counts on show, the numbers on the
    // marks, the 2D faces' words
    shows(ctx) {
      const s = ctx.s, out = [], so = s.sols[s.act], m = mesh(so.name);
      if (ctx.shown('n')) s.sols.forEach(x => out.push(US(mesh(x.name).key)));
      ['f', 'e', 'v'].forEach(k => { if (ctx.shown(k + s.act)) out.push(m.counts[k]); });
      s.sols.forEach(x => [x.fm, x.em, x.vm].forEach(a => a.forEach((_, j) => out.push(String(j + 1)))));
      if (s.ex === 'faces2d') out.push(this.faceWords(m));
      return out;
    },
    // a count that is the problem's answer (not a number it gives): its marks are not put on at Load (the count stays "?"),
    // and Show steps counts that
    hideAnswer(cfg, A) {
      const ms = namesOf(cfg).map(mesh); if (!ms.length) return cfg;
      const drop = { f: ['faces', 'faces2d', 'flat faces', 'net'], e: ['edges'], v: ['vertices'] }, hit = k => ms.some(m => A.hit(num(String(m.counts[k]).split(' ')[0])));
      let show = (Array.isArray(cfg.show) ? cfg.show : cfg.show ? String(cfg.show).split(/\s*,\s*/) : []).map(x => String(x).toLowerCase());
      ['f', 'e', 'v'].forEach(k => { if (hit(k)) { show = show.filter(x => !drop[k].includes(x)); if (!cfg.ask) cfg.ask = KIND[k][2]; } });
      cfg.show = show; return cfg;
    },
    faceWords(m) {
      const fl = m.sphere ? [] : T3().flatFaces(m), cnt = {}; fl.forEach(q => { cnt[q.name] = (cnt[q.name] || 0) + 1; });
      const words = Object.keys(cnt).map(k => W3.plural(cnt[k], k)); if (/curved/.test(m.counts.f)) words.push('1 curved surface');
      return 'Faces: ' + (words.join(', ') || 'none');
    },
    // Show steps (Tim, 4 Dec): one face (edge, vertex) marked and lit a step with the count so far ("Face 3: 3 faces so
    // far"); the faces at the front first, then the shape turned right round (from the back and below) for the others; more
    // than 9: two or more a step. Only what is asked (or every count that is a "?"), then the name when it is hidden
    steps(ctx) {
      const s = ctx.s, i = s.act, so = s.sols[i], m = mesh(so.name), L = [];
      const ks = s.ask ? [s.ask] : ['f', 'e', 'v'].filter(k => !ctx.shown(k + i));
      const cell = `[data-sol="${i}"]`;
      // the faces drawn at the front now (the picture on screen is this state)
      const front = new Set([...ctx.v.box.querySelectorAll(`${cell} polygon[data-f], ${cell} circle[data-f]`)].map(e => +e.dataset.f));
      const turn = S => { const x = S.sols[i]; x.yaw = so.yaw + Math.PI; x.pitch = -so.pitch; };
      const unturn = S => { const x = S.sols[i]; x.yaw = so.yaw; x.pitch = so.pitch; };
      // an edge's hit line is see-through: a copy of it, drawn, is what lights
      const edgeHi = ids => c => ids.map(id => { const e = c.v.box.querySelector(`${cell} line[data-e="${id}"]`); if (!e) return null;
        const q = e.cloneNode(); ['data-e', 'stroke-opacity', 'pointer-events'].forEach(a => q.removeAttribute(a)); q.setAttribute('stroke-width', '7'); q.setAttribute('pointer-events', 'none'); e.parentNode.appendChild(q); return q; }).filter(Boolean);
      ks.forEach(k => {
        const [mk, nk, word] = KIND[k], n = m[nk], one = word.replace(/ices$/, 'ex').replace(/s$/, ''), c = String(m.counts[k]);
        const done = /^\d+$/.test(c) ? `It has ${c} ${n === 1 ? one : word}` : `${KIND[k][3]}: ${c}`;
        if (!n) { L.push({ say: `It has no ${word}`, run: S => { S.rev[k + i] = true; } }); return; }
        let ids = all(n);
        if (k === 'f') ids = ids.filter(x => front.has(x)).concat(ids.filter(x => !front.has(x)));
        const per = Math.ceil(n / Math.max(3, Math.floor(9 / ks.length))), nf = k === 'f' ? ids.filter(x => front.has(x)).length : n;
        const cuts = []; [[0, nf], [nf, n]].forEach(([p0, p1]) => { for (let a = p0; a < p1; a += per) cuts.push([a, Math.min(p1, a + per)]); });
        cuts.forEach(([a, b]) => {
          const grp = ids.slice(a, b), last = b === n, back = k === 'f' && a >= nf && nf > 0;
          const O1 = one[0].toUpperCase() + one.slice(1), Ws = word[0].toUpperCase() + word.slice(1);
          const what = b - a === 1 ? `${O1} ${b}` : `${Ws} ${a + 1} to ${b}`;
          L.push({ say: `${back && a === nf ? 'Turn it round. ' : ''}${what}: ${b} ${b === 1 ? one : word}${last ? `. ${done}` : ' so far'}`,
            run: S => { S.sols[i][mk] = ids.slice(0, b); if (back) turn(S); else unturn(S); if (last) S.rev[k + i] = true; },
            hi: k === 'e' ? edgeHi(grp) : grp.map(x => `${cell} [data-${k}="${x}"]`) });
        });
      });
      if (!ctx.shown('n')) L.push({ say: `It is a ${US(m.key)}`, run: S => { S.rev.n = true; }, hi: `[data-name="${i}"] text` });
      return L.slice(-10);
    },
    summary: ctx => { const s = ctx.s; return { shapes: s.sols.map(so => so.name), act: s.act, ex: s.ex, marked: s.sols.map(so => [so.fm.length, so.em.length, so.vm.length]), turned: s.sols.map(so => Math.round((so.yaw - YAW) * 100) / 100), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // a cell per shape, about as wide as it is tall (no wide empty margins); the 2D faces or the net beside one shape, or
    // under several
    // (one shape on its own: its cell the room's shape, so it draws as big as the room allows)
    cells(s, rm) {
      const n = s.sols.length, ex = !!s.ex;
      if (ex && n === 1) return { cells: [[0, 0, 400, 400]], exBox: [400, 0, 500, 400], W: 900, H: 400 };
      if (n === 1 && rm && rm.w > 40 && rm.h > 40) { const ra = rm.w / rm.h, W = ra >= 1 ? Math.round(370 * ra) : 340, H = ra >= 1 ? 370 : Math.round(Math.min(340 / ra, 640)); return { cells: [[0, 0, W, H]], exBox: null, W, H }; }
      const per = Math.min(n, 4), rows = Math.ceil(n / per), cw = n > 4 ? 260 : n > 1 ? 300 : 340, ch = n > 4 ? 300 : n > 1 ? 340 : 370, H = rows * ch, W = Math.max(per * cw, ex ? 600 : 0), x0 = (W - per * cw) / 2;
      return { cells: s.sols.map((x, i) => [x0 + (i % per) * cw, Math.floor(i / per) * ch, cw, ch]), exBox: ex ? [0, H, W, 340] : null, W, H: H + (ex ? 340 : 0) };
    },
    extra(s, m, x, y, w, h) {
      const T = (tx, ty, t, fs, cls = 'w3-ink') => `<text class="${cls}" x="${tx}" y="${ty}" font-size="${fs}" text-anchor="middle" dominant-baseline="middle" font-weight="700">${esc(t)}</text>`;
      let g = `<rect class="s3-box" x="${x + 6}" y="${y + 6}" width="${w - 12}" height="${h - 12}" rx="12"/>`, fill = s.col['s' + s.act] || m.color;
      if (s.ex === 'net') {
        if (m.sphere || !m.netFn) return g + T(x + w / 2, y + 30, 'Net of a sphere', 22) + T(x + w / 2, y + h / 2, 'A sphere has no net: no flat faces.', 20, 'w3-mut');
        const polys = T3().fitPolys(m.netFn(), x + 24, y + 56, w - 48, h - 76);
        return g + T(x + w / 2, y + 30, 'Net of a ' + US(m.key), 22) + polys.map(pl => `<polygon class="s3-poly" points="${pl.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}" style="fill:${fill}"/>`).join('');
      }
      const fl = m.sphere ? [] : T3().flatFaces(m);
      g += T(x + w / 2, y + 30, this.faceWords(m), 20);
      if (!fl.length) return g + T(x + w / 2, y + h / 2 + 10, 'No flat faces', 22, 'w3-mut');
      const k = fl.length, per = Math.min(k, 6), cw = (w - 40) / per, rows = Math.ceil(k / per), chh = (h - 70) / rows;
      fl.forEach((q, i) => {
        const bx = x + 20 + (i % per) * cw, by = y + 52 + Math.floor(i / per) * chh, [pl] = T3().fitPolys([q.pts], bx + 8, by + 4, cw - 16, chh - 30);
        g += `<polygon class="s3-poly" points="${pl.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}" style="fill:${fill}"/>` + T(bx + cw / 2, by + chh - 12, q.name, 16, 'w3-mut');
      });
      return g;
    },
    draw(ctx) {
      const { s, v } = ctx, L = this.cells(s, ctx.room ? ctx.room() : null), sel = ctx.sel || {};
      Object.defineProperty(s, '_L', { value: L, writable: true, configurable: true, enumerable: false });
      let g = '';
      s.sols.forEach((so, i) => {
        const [x, y, w, h] = L.cells[i], m = mesh(so.name), cx = x + w / 2, cy = y + (h - 46) / 2 + 4, sc = scaleIn(m, w - 8, h - 54), c0 = m.color;
        m.color = s.col['s' + i] || c0;
        g += `<g data-sol="${i}"><rect class="s3-cell${i === s.act && s.sols.length > 1 ? ' act' : ''}${sel.sol === i ? ' hi' : ''}" x="${x + 4}" y="${y + 4}" width="${w - 8}" height="${h - 8}" rx="14"/>${T3().render3(m, so, cx, cy, sc)}</g>`;
        m.color = c0;
        const on = ctx.shown('n');
        g += `<g data-name="${i}"><rect class="w3-hit" x="${x + 10}" y="${y + h - 50}" width="${w - 20}" height="46" rx="10"/><text class="${on ? 'w3-ink' : 'w3-mut'}" x="${cx}" y="${y + h - 26}" font-size="26" text-anchor="middle" dominant-baseline="middle" font-weight="700" pointer-events="none">${esc(on ? US(m.key) : 'Shape ' + (i + 1))}</text></g>`;
      });
      if (L.exBox) g += this.extra(s, mesh(s.sols[s.act].name), ...L.exBox);
      v.box.innerHTML = `<svg viewBox="0 0 ${L.W} ${L.H}" xmlns="${NS}" role="img" aria-label="3D shapes" class="s3-svg">${g}</svg>`;
      size(ctx, L.W, L.H);
    },
    parts: '[data-sol], [data-name]',
    partLabel: (ctx, el) => { const i = +(el.dataset.sol != null ? el.dataset.sol : el.dataset.name); return el.dataset.name != null ? 'The name' : ctx.shown('n') ? 'The ' + US(mesh(ctx.s.sols[i].name).key) : 'Shape ' + (i + 1); },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-sol]'); return g ? 's' + g.dataset.sol : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^s\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a face, edge or corner is marked (or unmarked), and its shape is picked; a name shows
    // or hides the names
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const nm = el.closest && el.closest('[data-name]');
      if (nm) { const on = ctx.shown('n'); return ctx.act(() => { s.rev.n = !on; if (on) s.all = false; s.act = +nm.dataset.name; }); }
      const g = el.closest && el.closest('[data-sol]'); if (!g) return;
      const i = +g.dataset.sol, so = s.sols[i], e = el.closest('[data-e]'), vx = el.closest('[data-v]'), f = el.closest('[data-f]');
      const kind = vx ? 'v' : e ? 'e' : f ? 'f' : null, id = vx ? +vx.dataset.v : e ? +e.dataset.e : f ? +f.dataset.f : null;
      if (!kind) { s.act = i; ctx.sel = { sol: i }; return ctx.draw(); }
      ctx.act(() => { const a = so[KIND[kind][0]], j = a.indexOf(id); if (j >= 0) a.splice(j, 1); else a.push(id); s.act = i; ctx.sel = { sol: i }; });
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: (el, p) => { const g = el.closest && el.closest('[data-sol]'); if (!g) return null; const i = +g.dataset.sol, so = ctx.s.sols[i]; return { i, p, yaw: so.yaw, pitch: so.pitch }; },
        move: (ref, p) => { const so = ctx.s.sols[ref.i]; so.yaw = ref.yaw + (p[0] - ref.p[0]) * 0.011; so.pitch = clamp(ref.pitch + (p[1] - ref.p[1]) * 0.011, -1.45, 1.45); ctx.s.act = ref.i; },
      });
    },
    solC(ctx, i, dx = 0) { const L = ctx.s._L || this.cells(ctx.s), c = L.cells[i]; return P2S(ctx, c[0] + c[2] / 2 + dx, c[1] + (c[3] - 46) / 2); },
    help: [
      { demo: 'drag', say: 'Drag a shape to turn it and see every side.', show: ctx => ({ pts: [def.solC(ctx, 0, -60), def.solC(ctx, 0, 60)] }) },
      { demo: 'tap', say: 'Tap a face, edge or corner to mark it with a number. Count them one at a time.', show: ctx => ({ tap: true, pts: [def.solC(ctx, 0)] }) },
      { demo: 'field', say: 'Tap a ? under the picture to check how many.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k^="f"]')] }) },
      { demo: 'tap', say: 'The gear counts them all (Faces, Edges, Vertices) and opens the shape out: its 2D faces or its net.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Turn the shape before counting: the back faces and edges show dashed and still count.',
      'Count the faces, then open it out (the gear) to see the 2D faces: "What shape is each face?"',
      'Hide the names (the gear) and ask "Which shape has 5 faces and 1 vertex on top?"'],
    coach: [{ at: ctx => { const p = def.solC(ctx, 0); return p && { left: p[0] - 50, top: p[1] - 50, right: p[0] + 50, bottom: p[1] + 50, width: 100, height: 100 }; }, say: 'Drag the shape to turn it. Tap a face to mark it.', side: 'right' }, HELPBTN],
  };
  TK.define(def);
})();
