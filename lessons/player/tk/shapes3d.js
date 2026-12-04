/* Kit tool: shapes3d (3D shapes). Key and set-up keys as before: { k: 'shapes3d', shapes: ['cube', 'cylinder'] | shape: 'cube'
   (up to 8; cube cuboid 'square pyramid' 'triangular pyramid' 'triangular prism' 'hexagonal prism' cylinder cone sphere and
   their other names), show: ['faces' | 'edges' | 'vertices' (marked and counted) | 'faces2d' (the flat faces as 2D shapes) |
   'net'], hideNames: true }. Drawing and nets: tools3d.js (render3, flatFaces, fitPolys).
   Gestures: drag a shape to turn it; tap a face, edge or corner -> bubble (count them all, mark this one, show the 2D faces or
   the net, colour the shape). Header: the picked shape's faces · edges · vertices (? until shown) and its name. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, NS, P2S, HELPBTN, elC, size } = TK.util;
  const W = 900, D2R = Math.PI / 180, YAW = -32 * D2R, PITCH = 22 * D2R;
  const T3 = () => window.AwsajTools3d || {};
  const MESH = {};
  const mesh = name => { if (!(name in MESH)) MESH[name] = T3().solid ? T3().solid(name) : null; return MESH[name]; };
  // US name on screen (the solid's key stays 'cuboid'): a cuboid is a rectangular prism
  const US = t => String(t).replace(/\bcuboids\b/gi, 'rectangular prisms').replace(/\bcuboid\b/gi, 'rectangular prism');
  const all = n => Array.from({ length: n }, (_, i) => i);
  const KIND = { f: ['fm', 'nF', 'faces'], e: ['em', 'nE', 'edges'], v: ['vm', 'nV', 'vertices'] };
  const def = {
    key: 'shapes3d', title: '3D shapes', icon: '🧊', place: 'tab', kit: 'Shapes', headH: 0, winId: 'p-shapes3d',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) {
      let names = (cfg.shape && !cfg.shapes ? [cfg.shape] : Array.isArray(cfg.shapes) ? cfg.shapes : cfg.shapes ? String(cfg.shapes).split(/\s*,\s*/) : ['cube', 'square pyramid', 'cylinder']).map(x => x && typeof x === 'object' ? (x.name || x.shape) : x).filter(n => mesh(n));
      if (!names.length) names = ['cube'];
      const sh = new Set((Array.isArray(cfg.show) ? cfg.show : cfg.show ? String(cfg.show).split(/\s*,\s*/) : []).map(x => String(x).toLowerCase()));
      const sols = names.slice(0, 8).map(n => { const m = mesh(n); return { name: n, yaw: YAW, pitch: PITCH, fm: sh.has('faces') ? all(m.nF) : [], em: sh.has('edges') ? all(m.nE) : [], vm: sh.has('vertices') ? all(m.nV) : [] }; });
      return { sols, act: 0, ex: sh.has('net') ? 'net' : sh.has('faces2d') || sh.has('flat faces') ? 'faces2d' : '', hideNames: !!cfg.hideNames, rev: cfg.hideNames ? {} : { n: true } };
    },
    fix(ctx) { ctx.s.sols = ctx.s.sols.filter(so => mesh(so.name)); if (!ctx.s.sols.length) ctx.s.sols = this.init({}).sols; ctx.s.act = clamp(ctx.s.act, 0, ctx.s.sols.length - 1); },
    read(ctx) {
      const s = ctx.s, so = s.sols[s.act], m = mesh(so.name), c = m.counts, pre = s.sols.length > 1 ? (ctx.shown('n') ? US(m.key) : 'Shape ' + (s.act + 1)) + ': ' : '';
      return [{ k: 'n', label: 'Shape', val: US(so.name), small: !s.hideNames }, { k: 'f' + s.act, label: pre + 'Faces', val: c.f }, { k: 'e' + s.act, label: 'Edges', val: c.e }, { k: 'v' + s.act, label: 'Vertices', val: c.v }];
    },
    extras: ctx => W3.seg('Show', [['faces2d', '2D faces'], ['net', 'Net']].filter(x => x), ctx.s.ex, 'data-ex'),
    headClick(ctx, b) { const x = b.dataset.ex; if (x) ctx.act(() => { ctx.s.ex = ctx.s.ex === x ? '' : x; }); },
    summary: ctx => { const s = ctx.s; return { shapes: s.sols.map(so => so.name), act: s.act, ex: s.ex, marked: s.sols.map(so => [so.fm.length, so.em.length, so.vm.length]), turned: s.sols.map(so => Math.round((so.yaw - YAW) * 100) / 100), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    cells(s) {
      const n = s.sols.length, ex = !!s.ex;
      if (ex && n === 1) return { cells: [[0, 0, 400, 400]], exBox: [400, 0, 500, 400], H: 400 };
      const per = Math.min(n, 4), rows = Math.ceil(n / per), cw = W / per, ch = n > 4 ? 290 : 360, H = rows * ch;
      return { cells: s.sols.map((x, i) => [(i % per) * cw, Math.floor(i / per) * ch, cw, ch]), exBox: ex ? [0, H, W, 340] : null, H: H + (ex ? 340 : 0) };
    },
    extra(s, m, x, y, w, h) {
      const T = (tx, ty, t, fs, cls = 'w3-ink') => `<text class="${cls}" x="${tx}" y="${ty}" font-size="${fs}" text-anchor="middle" dominant-baseline="middle" font-weight="700">${esc(t)}</text>`;
      let g = `<rect class="s3-box" x="${x + 6}" y="${y + 6}" width="${w - 12}" height="${h - 12}" rx="12"/>`, fill = s.col['s' + s.act] || m.color;
      if (s.ex === 'net') {
        if (m.sphere || !m.netFn) return g + T(x + w / 2, y + 30, 'Net of a sphere', 22) + T(x + w / 2, y + h / 2, 'A sphere has no net: no flat faces.', 20, 'w3-mut');
        const polys = T3().fitPolys(m.netFn(), x + 24, y + 56, w - 48, h - 76);
        return g + T(x + w / 2, y + 30, 'Net of a ' + m.key, 22) + polys.map(pl => `<polygon class="s3-poly" points="${pl.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}" style="fill:${fill}"/>`).join('');
      }
      const fl = m.sphere ? [] : T3().flatFaces(m), cnt = {}; fl.forEach(q => { cnt[q.name] = (cnt[q.name] || 0) + 1; });
      const words = Object.keys(cnt).map(k => W3.plural(cnt[k], k)); if (/curved/.test(m.counts.f)) words.push('1 curved surface');
      g += T(x + w / 2, y + 30, 'Faces: ' + (words.join(', ') || 'none'), 20);
      if (!fl.length) return g + T(x + w / 2, y + h / 2 + 10, 'No flat faces', 22, 'w3-mut');
      const k = fl.length, per = Math.min(k, 6), cw = (w - 40) / per, rows = Math.ceil(k / per), chh = (h - 70) / rows;
      fl.forEach((q, i) => {
        const bx = x + 20 + (i % per) * cw, by = y + 52 + Math.floor(i / per) * chh, [pl] = T3().fitPolys([q.pts], bx + 8, by + 4, cw - 16, chh - 30);
        g += `<polygon class="s3-poly" points="${pl.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}" style="fill:${fill}"/>` + T(bx + cw / 2, by + chh - 12, q.name, 15, 'w3-mut');
      });
      return g;
    },
    draw(ctx) {
      const { s, v } = ctx, L = this.cells(s), sel = ctx.sel || {};
      let g = '';
      s.sols.forEach((so, i) => {
        const [x, y, w, h] = L.cells[i], m = mesh(so.name), cx = x + w / 2, cy = y + (h - 46) / 2 + 4, sc = (Math.min(w, h - 56) / 2 - 14) / m.maxR, c0 = m.color;
        m.color = s.col['s' + i] || c0;
        g += `<g data-sol="${i}"><rect class="s3-cell${i === s.act && s.sols.length > 1 ? ' act' : ''}${sel.sol === i ? ' hi' : ''}" x="${x + 4}" y="${y + 4}" width="${w - 8}" height="${h - 8}" rx="14"/>${T3().render3(m, so, cx, cy, sc)}</g>`;
        m.color = c0;
        g += `<text class="${ctx.shown('n') ? 'w3-ink' : 'w3-mut'}" x="${cx}" y="${y + h - 24}" font-size="24" text-anchor="middle" dominant-baseline="middle" font-weight="700">${esc(ctx.shown('n') ? US(m.key) : 'Shape ' + (i + 1))}</text>`;
      });
      if (L.exBox) g += this.extra(s, mesh(s.sols[s.act].name), ...L.exBox);
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${L.H}" xmlns="${NS}" role="img" aria-label="3D shapes" class="s3-svg">${g}</svg>`;
      size(ctx, W, L.H);
    },
    parts: '[data-sol]',
    partLabel: (ctx, el) => { const i = +el.dataset.sol; return ctx.shown('n') ? 'The ' + US(mesh(ctx.s.sols[i].name).key) : 'Shape ' + (i + 1); },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-sol]'); return g ? 's' + g.dataset.sol : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^s\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    solActs(ctx, i, kind, id) {
      const s = ctx.s, so = s.sols[i], m = mesh(so.name), [mk, nk, word] = KIND[kind], n = m[nk], allOn = n > 0 && so[mk].length >= n; ctx.sel = { sol: i };
      const acts = [
        { id: 'count', ic: allOn ? 'minus' : 'check', label: allOn ? 'Take the numbers away' : 'Count the ' + word, hint: allOn ? 'Clear the marks' : 'Each one gets a number', pri: !allOn, dis: !n, why: 'It has no ' + word, run: () => { so[mk] = allOn ? [] : all(n); s.act = i; if (!allOn) s.rev[kind + i] = true; } }];
      if (id != null) acts.push({ id: 'one', ic: 'tap', label: so[mk].includes(id) ? 'Unmark this one' : 'Mark this one', hint: 'Count them one at a time', run: () => { const k = so[mk].indexOf(id); if (k >= 0) so[mk].splice(k, 1); else so[mk].push(id); s.act = i; } });
      acts.push({ id: 'ex', ic: 'eye', label: s.ex === 'faces2d' ? 'Show the net' : 'Show the 2D faces', hint: s.ex === 'faces2d' ? 'The shape opened out flat' : 'The flat faces as 2D shapes', run: () => { s.ex = s.ex === 'faces2d' ? 'net' : 'faces2d'; s.act = i; } });
      acts.push(W3.colAct(() => s.col['s' + i] || null, c => this.setCol(ctx, 's' + i, c), 'Color this shape'));
      return { title: (ctx.shown('n') ? 'The ' + m.key : 'Shape ' + (i + 1)) + ': ' + (kind === 'f' ? 'a face' : kind === 'e' ? 'an edge' : 'a corner'), acts };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const g = el.closest && el.closest('[data-sol]'); if (!g) return;
      const i = +g.dataset.sol, e = el.closest('[data-e]'), vx = el.closest('[data-v]'), f = el.closest('[data-f]');
      const kind = vx ? 'v' : e ? 'e' : 'f', id = vx ? +vx.dataset.v : e ? +e.dataset.e : f ? +f.dataset.f : null;
      ctx.s.act = i; ctx.sel = { sol: i }; ctx.draw(); ctx.bubble(at, () => this.solActs(ctx, i, kind, id));
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: (el, p) => { const g = el.closest && el.closest('[data-sol]'); if (!g) return null; const i = +g.dataset.sol, so = ctx.s.sols[i]; return { i, p, yaw: so.yaw, pitch: so.pitch }; },
        move: (ref, p) => { const so = ctx.s.sols[ref.i]; so.yaw = ref.yaw + (p[0] - ref.p[0]) * 0.011; so.pitch = clamp(ref.pitch + (p[1] - ref.p[1]) * 0.011, -1.45, 1.45); ctx.s.act = ref.i; },
      });
    },
    solC(ctx, i, dx = 0) { const L = this.cells(ctx.s), c = L.cells[i]; return P2S(ctx, c[0] + c[2] / 2 + dx, c[1] + (c[3] - 46) / 2); },
    help: [
      { demo: 'drag', say: 'Drag a shape to turn it and see every side.', show: ctx => ({ pts: [def.solC(ctx, 0, -60), def.solC(ctx, 0, 60)] }) },
      { demo: 'tap', say: 'Tap a face, edge or corner to count them.', show: ctx => ({ tap: true, pts: [def.solC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap 2D faces or Net at the top to open the shape out.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-ex="net"]')] }) },
      { demo: 'field', say: 'Tap the ? at the top to check how many.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k^="f"]')] }) },
    ],
    tips: ['Turn the shape before counting: the back faces and edges show dashed and still count.',
      'Count the faces, then show the 2D faces: "What shape is each face?"',
      'Hide the names (from the problem) and ask "Which shape has 5 faces and 1 vertex on top?"'],
    coach: [{ at: ctx => { const p = def.solC(ctx, 0); return p && { left: p[0] - 50, top: p[1] - 50, right: p[0] + 50, bottom: p[1] + 50, width: 100, height: 100 }; }, say: 'Drag the shape to turn it. Tap it to count.', side: 'right' }, HELPBTN],
  };
  TK.define(def);
})();
