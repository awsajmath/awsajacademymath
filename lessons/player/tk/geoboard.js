/* Kit tool: geoboard (Geoboard: stretch bands between pegs). New key (planned in tools_catalog.py, built here).
   Set-up keys: { k: 'geoboard', size, shapes: [[[x, y], ...], ...], show: ["sides","vertices","area","perimeter","angles"], copy, label }.
   size = pegs per side (3 to 11; 5 when not given; grows to fit the shapes). A shape is a list of pegs [column, row], counted
   from the TOP-LEFT peg (row 0 is the top row), so [[2,0],[4,1],[3,4],[1,4],[0,1]] is an upright pentagon; any polygon works
   (the G1 plus shape and 4-point star are hand-set lists of 12 and 8 pegs). Several shapes = several bands, each its own colour.
   show picks the readings under the picture (each "?" until tapped; sides and vertices when not given). copy: true draws the
   shapes on a small board beside an empty one ("Copy this").
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap pegs one after another to stretch a band (tap its first peg
   to close it, tap the last peg again to let go of it); tap a corner of a band = pick it, then tap a peg = move the corner
   there (tap it again = let go); tap a band = pick it (its counts show under the picture); tap the board = let go. Drag from
   a peg to another peg to stretch a side; drag a corner to another peg to move it. Under the picture: Count the sides and
   Squares (area and perimeter) for the band; while stretching a band: Close and Back (take back the last peg); with a
   corner picked: Take out (the corner) and New band (start one here). Behind the gear: Pegs on each side − / +, Take the
   band off, Throw this band away (while stretching), Clear (all the bands). Show steps: count the sides, the corners, then
   the squares inside and the side lengths when they are asked. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PC = window.AwsajPC; if (!TK || !W1 || !W2 || !PC) return;
  const { clamp, int, esc, NS, P2S, R2S, elC, HELPBTN, size, fracHTML, fmt } = TK.util;
  const G = 100, PAD = 50, MINN = 3, MAXN = 11;
  const PAL = ['#1E88E5', '#E53935', '#43A047', '#FB8C00', '#D81B60', '#8E44AD'];
  const PALN = { '#1E88E5': 'blue', '#E53935': 'red', '#43A047': 'green', '#FB8C00': 'orange', '#D81B60': 'pink', '#8E44AD': 'purple', '#FDD835': 'yellow' };
  const SHOWS = ['sides', 'vertices', 'area', 'perimeter', 'angles'];
  const same = (a, b) => a && b && a[0] === b[0] && a[1] === b[1];
  // the corners of a closed band: repeated pegs and pegs in the middle of a straight side do not count
  function corners(pts) {
    let p = pts.filter((q, i) => !same(q, pts[(i + 1) % pts.length]));
    for (let k = 0; k < 3 && p.length > 2; k++) p = p.filter((q, i) => { const a = p[(i + p.length - 1) % p.length], b = p[(i + 1) % p.length]; return (b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]) !== 0 || ((q[0] - a[0]) * (b[0] - q[0]) + (q[1] - a[1]) * (b[1] - q[1])) < 0; });
    return p;
  }
  const rightAt = (p, i) => { const a = p[(i + p.length - 1) % p.length], q = p[i], b = p[(i + 1) % p.length]; return (a[0] - q[0]) * (b[0] - q[0]) + (a[1] - q[1]) * (b[1] - q[1]) === 0; };
  const len = (a, b) => Math.hypot(b[0] - a[0], b[1] - a[1]);
  function crosses(p) { for (let i = 0; i < p.length; i++) for (let j = i + 2; j < p.length; j++) { if (i === 0 && j === p.length - 1) continue; if (PC.segX(p[i], p[(i + 1) % p.length], p[j], p[(j + 1) % p.length])) return true; } return false; }
  function counts(b) {
    const p = corners(b.pts), n = p.length;
    if (n < 3) return { sides: n, vertices: n, area: 0, perimeter: 0, angles: 0, cross: false, whole: true };
    const per = p.reduce((s, q, i) => s + len(q, p[(i + 1) % n]), 0);
    return { sides: n, vertices: n, area: Math.abs(PC.area(p)), perimeter: per, whole: Math.abs(per - Math.round(per)) < 1e-6, angles: p.filter((q, i) => rightAt(p, i)).length, cross: crosses(p) };
  }
  const areaHTML = a => { const w = Math.floor(a + 1e-9), h = a - w > 0.25; return (w || !h ? fmt(w) : '') + (h ? (w ? ' ' : '') + fracHTML(1, 2) : ''); };
  const areaTxt = a => { const w = Math.floor(a + 1e-9), h = a - w > 0.25; return (w || !h ? String(w) : '') + (h ? (w ? ' and ' : '') + 'a half' : ''); };
  const colName = (ctx, b) => PALN[String(ctx.s.col['b' + b.id] || b.c).toUpperCase()] || 'coloured';
  const def = {
    key: 'geoboard', title: 'Geoboard', icon: '📌', place: 'split', kit: 'Shapes', headH: 0, winId: 'p-geoboard',
    winW: (ctx, AW) => Math.min(AW * 0.56, ctx.s.copy ? 1080 : 880),
    init(cfg) {
      const sh = (Array.isArray(cfg.shapes) ? cfg.shapes : Array.isArray(cfg.shape) ? [cfg.shape] : []).filter(Array.isArray)
        .map(p => p.filter(q => Array.isArray(q) && q.length >= 2).map(q => [Math.max(0, int(q[0], 0)), Math.max(0, int(q[1], 0))])).filter(p => p.length >= 2);
      const far = sh.reduce((m, p) => Math.max(m, ...p.map(q => Math.max(q[0], q[1]) + 1)), 0);
      const n = clamp(Math.max(int(cfg.size, 5), far), MINN, MAXN);
      const bands = sh.map(p => p.map(q => [Math.min(q[0], n - 1), Math.min(q[1], n - 1)])).map((pts, i) => ({ id: i, pts, c: PAL[i % PAL.length] }));
      const show = (Array.isArray(cfg.show) ? cfg.show : typeof cfg.show === 'string' ? [cfg.show] : []).map(x => String(x).toLowerCase()).map(x => x === 'corners' ? 'vertices' : x === 'right angles' ? 'angles' : x).filter(x => SHOWS.includes(x));
      const copy = cfg.copy === true && bands.length > 0;
      return { n, bands: copy ? [] : bands, model: copy ? bands : [], copy, nid: bands.length, cur: copy || !bands.length ? null : 0, dr: null,
        show: show.length ? show : ['sides', 'vertices'], lab: {}, ar: {} };
    },
    fix(ctx) { const s = ctx.s; s.bands = s.bands || []; s.model = s.model || []; s.lab = s.lab || {}; s.ar = s.ar || {}; s.show = s.show || ['sides', 'vertices']; },
    band: (s, id) => s.bands.find(b => b.id === id) || null,
    curBand(s) { return this.band(s, s.cur) || s.bands[0] || null; },
    read(ctx) {
      const s = ctx.s, b = this.curBand(s), c = b ? counts(b) : { sides: 0, vertices: 0, area: 0, perimeter: 0, angles: 0, whole: true };
      const L = { sides: 'Sides', vertices: 'Vertices', area: 'Area (squares)', perimeter: 'Perimeter (units)', angles: 'Right angles' };
      return s.show.map(k => {
        if (k === 'area') return { k, label: L[k], val: areaTxt(c.area), html: areaHTML(c.area) };
        if (k === 'perimeter') return { k, label: L[k], val: c.whole ? String(Math.round(c.perimeter)) : 'about ' + fmt(Math.round(c.perimeter * 10) / 10) };
        return { k, label: L[k], val: String(c[k]) };
      });
    },
    resize(ctx, v) { const s = ctx.s; if (!Number.isInteger(v) || v < MINN || v > MAXN) return false; if (s.bands.concat(s.model).some(b => b.pts.some(q => q[0] >= v || q[1] >= v)) || (s.dr && s.dr.some(q => q[0] >= v || q[1] >= v))) return false; s.n = v; },
    note(ctx) {
      const s = ctx.s, b = this.curBand(s);
      if (ctx.sel && ctx.sel.peg) return 'Tap a peg to move the corner there.';
      if (s.dr) return s.dr.length >= 3 ? 'Tap the first peg to close the shape.' : 'Tap the next peg.';
      if (!b) return s.copy ? 'Copy the shape: tap pegs to stretch a band.' : 'Tap pegs to stretch a band.';
      const c = counts(b);
      return (s.bands.length > 1 ? `Counting the ${esc(colName(ctx, b))} band.` : '') + (c.cross ? ' <b class="pc-warn">Sides cross</b>' : '');
    },
    summary(ctx) { const s = ctx.s; return { n: s.n, bands: s.bands.map(b => Object.assign({ pts: b.pts }, counts(b))), draft: s.dr, copy: s.copy, cur: s.cur, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    W: s => s.copy ? 2 * ((s.n - 1) * G + 2 * PAD) + 40 : (s.n - 1) * G + 2 * PAD,
    X0: s => s.copy ? (s.n - 1) * G + 2 * PAD + 40 : 0,
    pegXY(s, q, x0) { return [(x0 == null ? this.X0(s) : x0) + PAD + q[0] * G, PAD + q[1] * G]; },
    bandSVG(ctx, b, x0, live) {
      const s = ctx.s, P = b.pts.map(q => this.pegXY(s, q, x0)), c = s.col['b' + b.id] || b.c, cur = live && this.curBand(s) === b, sel = ctx.sel && ctx.sel.band === b.id;
      const cn = corners(b.pts), cp = cn.map(q => this.pegXY(s, q, x0)), cnt = counts(b), all = !!s.all;
      let g = '';
      if (live && (s.ar[b.id] || (all && s.show.includes('area'))) && cn.length >= 3) {
        const id = (ctx._gid = ctx._gid || 'gb' + Math.random().toString(36).slice(2, 8)) + 'c' + b.id;
        let cells = '';
        for (let x = 0; x < s.n - 1; x++) for (let y = 0; y < s.n - 1; y++) cells += `<rect x="${x0 + PAD + x * G}" y="${PAD + y * G}" width="${G}" height="${G}"/>`;
        g += `<clipPath id="${id}"><polygon points="${PC.pstr(cp)}"/></clipPath><g class="gb-cells" clip-path="url(#${id})" style="stroke:${c}">${cells}</g>`;
      }
      g += `<polygon class="gb-band${cur ? ' cur' : ''}${sel ? ' sel' : ''}" points="${PC.pstr(P)}" style="stroke:${c};fill:${c}"${live ? ` data-band="${b.id}"` : ''}/>`;
      if (live) g += `<polygon class="gb-hit" points="${PC.pstr(P)}" data-band="${b.id}"/>`;
      // each side, unseen until Show steps lights it (data-side: band-side)
      if (live && cp.length >= 3) cp.forEach((p, i) => { const q = cp[(i + 1) % cp.length]; g += `<line class="gb-sd" data-side="${b.id}-${i}" x1="${p[0]}" y1="${p[1]}" x2="${q[0]}" y2="${q[1]}" stroke="none" pointer-events="none"/>`; });
      if (live && cn.length >= 3 && (s.lab[b.id] || s.ar[b.id] || all)) {
        const cx = cp.reduce((a, p) => a + p[0], 0) / cp.length, cy = cp.reduce((a, p) => a + p[1], 0) / cp.length, ccw = PC.area(cp) > 0 ? 1 : -1;
        cp.forEach((p, i) => { const q = cp[(i + 1) % cp.length], mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2, L = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1;
          let nx = (q[1] - p[1]) / L * ccw, ny = -(q[0] - p[0]) / L * ccw; if ((mx + nx * 10 - cx) ** 2 + (my + ny * 10 - cy) ** 2 < (mx - cx) ** 2 + (my - cy) ** 2) { nx = -nx; ny = -ny; }
          const lx = mx + nx * 28, ly = my + ny * 28, t = s.ar[b.id] || (all && s.show.includes('perimeter')) ? (Math.abs(L / G - Math.round(L / G)) < 1e-6 ? String(Math.round(L / G)) : '') : String(i + 1);
          if (t) g += `<g class="gb-lab"><circle cx="${lx}" cy="${ly}" r="21" style="stroke:${c}"/><text x="${lx}" y="${ly + 1}" font-size="26" text-anchor="middle" dominant-baseline="middle">${t}</text></g>`; });
      }
      if (live && cn.length >= 3 && (s.show.includes('angles') || all)) cn.forEach((q, i) => { if (!rightAt(cn, i)) return;
        const a = cn[(i + cn.length - 1) % cn.length], bb = cn[(i + 1) % cn.length], p = this.pegXY(s, q, x0), u = [(a[0] - q[0]) / len(a, q), (a[1] - q[1]) / len(a, q)], w = [(bb[0] - q[0]) / len(bb, q), (bb[1] - q[1]) / len(bb, q)], r = 22;
        g += `<path class="gb-ra" d="M${p[0] + u[0] * r} ${p[1] + u[1] * r} L${p[0] + (u[0] + w[0]) * r} ${p[1] + (u[1] + w[1]) * r} L${p[0] + w[0] * r} ${p[1] + w[1] * r}"/>`; });
      void cnt; return g;
    },
    draw(ctx) {
      const { s, v } = ctx, W = this.W(s), H = (s.n - 1) * G + 2 * PAD, x0 = this.X0(s);
      let g = '';
      if (s.copy) {
        g += `<rect class="gb-board model" x="4" y="4" width="${x0 - 44}" height="${H - 8}" rx="24"/><text class="w2-lab" x="${(x0 - 40) / 2}" y="${H - 18}" font-size="22" text-anchor="middle">Copy this</text>`;
        s.model.forEach(b => { g += this.bandSVG(ctx, b, 0, false); });
        for (let x = 0; x < s.n; x++) for (let y = 0; y < s.n; y++) { const p = this.pegXY(s, [x, y], 0); g += `<circle class="gb-peg" cx="${p[0]}" cy="${p[1]}" r="11"/>`; }
      }
      g += `<rect class="gb-board${ctx.sel && ctx.sel.board ? ' hi' : ''}" data-board="1" x="${x0 + 4}" y="4" width="${W - x0 - 8}" height="${H - 8}" rx="24"/>`;
      s.bands.forEach(b => { g += this.bandSVG(ctx, b, x0, true); });
      if (s.dr && s.dr.length) {
        const P = s.dr.map(q => this.pegXY(s, q, x0));
        g += `<polyline class="gb-draft" points="${PC.pstr(P)}"/>`;
        if (s.dr.length >= 3) g += `<circle class="gb-first" cx="${P[0][0]}" cy="${P[0][1]}" r="26"/>`;
      }
      const cb = this.curBand(s), pk = ctx.sel && ctx.sel.peg;
      for (let x = 0; x < s.n; x++) for (let y = 0; y < s.n; y++) {
        const p = this.pegXY(s, [x, y], x0), corner = cb && corners(cb.pts).some(q => q[0] === x && q[1] === y), last = s.dr && same(s.dr[s.dr.length - 1], [x, y]);
        const isMv = pk === x + ',' + y;
        g += `<g data-peg="${x},${y}"><circle class="gb-phit${ctx.sel && ctx.sel.peg === x + ',' + y ? ' sel' : ''}" cx="${p[0]}" cy="${p[1]}" r="40"/>` +
          `<circle class="gb-peg${corner ? ' corner' : ''}${last || isMv ? ' last' : ''}" cx="${p[0]}" cy="${p[1]}" r="${corner || last || isMv ? 18 : 14}"${corner ? ` style="stroke:${s.col['b' + cb.id] || cb.c}"` : ''}/></g>`;
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Geoboard ${s.n} by ${s.n} pegs, ${s.bands.length} bands">${g}</svg>`;
      size(ctx, W, H);
    },
    pegAt(s, p) { const x0 = this.X0(s), x = Math.round((p[0] - x0 - PAD) / G), y = Math.round((p[1] - PAD) / G); if (x < 0 || y < 0 || x >= s.n || y >= s.n) return null; const c = this.pegXY(s, [x, y]); return Math.hypot(c[0] - p[0], c[1] - p[1]) <= G * 0.5 ? [x, y] : null; },
    vertexAt(s, q) { const order = [s.cur].concat(s.bands.map(b => b.id)); for (const id of order) { const b = this.band(s, id); if (!b) continue; const i = b.pts.findIndex(p => same(p, q)); if (i >= 0) return { b: b.id, i }; } return null; },
    newBand(ctx, pts) { const s = ctx.s, id = s.nid++; s.bands.push({ id, pts, c: PAL[s.bands.length % PAL.length] }); s.cur = id; return id; },
    closeDraft(ctx) {
      const s = ctx.s; if (!s.dr || s.dr.length < 3) { ctx.toast('A shape needs at least 3 pegs'); return false; }
      const id = this.newBand(ctx, s.dr); s.dr = null; const c = counts(this.band(s, id));
      ctx.toast(c.cross ? 'Sides cross: is it still a shape?' : `A shape with ${c.sides} sides`);
    },
    addPeg(ctx, q) { const s = ctx.s; if (!s.dr) s.dr = [q]; else if (!same(s.dr[s.dr.length - 1], q)) s.dr.push(q); else return false; },
    moveCorner(ctx, ref, q) { const s = ctx.s, b = this.band(s, ref.b); if (!b || !q) return false; if (same(b.pts[ref.i], q)) return false; b.pts[ref.i] = q; s.cur = b.id; },
    takeCorner(ctx, ref) { const s = ctx.s, b = this.band(s, ref.b); if (!b || b.pts.length <= 3) return false; b.pts.splice(ref.i, 1); },
    takeBand(ctx, id) { const s = ctx.s; s.bands = s.bands.filter(b => b.id !== id); delete s.col['b' + id]; delete s.lab[id]; delete s.ar[id]; if (s.cur === id) s.cur = s.bands.length ? s.bands[0].id : null; },
    parts: '[data-band], [data-peg]',
    partLabel(ctx, el) { if (el.dataset.peg) { const [x, y] = el.dataset.peg.split(','); return `Peg ${+x + 1} across, ${+y + 1} down`; } const b = this.band(ctx.s, +el.dataset.band); return b ? `The ${colName(ctx, b)} band, ${counts(b).sides} sides` : 'A band'; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-band]'); return c ? 'b' + c.dataset.band : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^b\d+$/.test(id) || !this.band(ctx.s, +id.slice(1))) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // the picked corner (ctx.sel.peg): its place in a band, found again (the band may have changed)
    pickedCorner(ctx) { const p = ctx.sel && ctx.sel.peg; if (!p) return null; const q = p.split(',').map(Number), r = this.vertexAt(ctx.s, q); return r ? { q, ref: r } : null; },
    controls(ctx) {
      const s = ctx.s, b = this.curBand(s), pc = this.pickedCorner(ctx), id = b ? b.id : -1;
      const vis = s.dr ? [
        { t: 'btn', k: 'close', label: 'Close the shape', html: 'Close', ic: 'check', pri: true, dis: s.dr.length < 3, why: 'A shape needs at least 3 pegs', run: () => this.closeDraft(ctx) },
        { t: 'btn', k: 'back', label: 'Take back the last peg', html: 'Back', ic: 'undo', run: () => { s.dr.pop(); if (!s.dr.length) s.dr = null; } },
      ] : pc ? [
        { t: 'btn', k: 'takec', label: 'Take this corner out', html: 'Take out', ic: 'minus', dis: this.band(s, pc.ref.b).pts.length <= 3, why: 'A shape needs at least 3 corners',
          run: () => { this.takeCorner(ctx, pc.ref); ctx.sel = null; } },
        { t: 'btn', k: 'start', label: 'Start a new band here', html: 'New band', ic: 'plus', run: () => { s.dr = [pc.q]; ctx.sel = null; } },
      ] : !b ? [] : [
        { t: 'btn', k: 'count', label: s.lab[id] ? 'Hide the side numbers' : 'Count the sides', html: 'Count sides', ic: 'tap', on: !!s.lab[id], dis: !b, why: 'Stretch a band first',
          run: () => { s.cur = id; s.lab[id] = !s.lab[id]; if (s.lab[id]) { s.rev.sides = true; s.rev.vertices = true; } } },
        { t: 'btn', k: 'area', label: s.ar[id] ? 'Hide the squares' : 'Area and perimeter: the squares inside and each side\'s length', html: 'Squares', ic: 'split', on: !!s.ar[id], dis: !b, why: 'Stretch a band first',
          run: () => { s.cur = id; s.ar[id] = !s.ar[id]; if (s.ar[id]) ['area', 'perimeter'].forEach(k => { if (!s.show.includes(k)) s.show.push(k); }); } },
      ];
      return vis.concat([
        { t: 'step', k: 'size', label: 'Pegs on each side', val: s.n, min: MINN, max: MAXN, opt: true,
          inc: () => this.resize(ctx, s.n + 1), dec: () => { if (this.resize(ctx, s.n - 1) === false) { ctx.toast('A band is in the way'); return false; } } },
        s.dr ? { t: 'btn', k: 'drop', label: 'Throw this band away', ic: 'trash', opt: true, run: () => { s.dr = null; } } : null,
        { t: 'btn', k: 'take', label: 'Take the band off', ic: 'minus', opt: true, dis: !b, why: 'There are no bands', run: () => { this.takeBand(ctx, id); ctx.sel = null; } },
        { t: 'btn', k: 'clear', label: 'Clear', ic: 'trash', opt: true, dis: !s.bands.length && !s.dr, why: 'The board is empty',
          run: () => { s.bands = []; s.dr = null; s.col = {}; s.lab = {}; s.ar = {}; s.cur = null; ctx.sel = null; } },
      ]);
    },
    // what the model shows (tools_touch_test): the readings on show, the numbers on the band's sides, the board's size
    shows(ctx) {
      const s = ctx.s, out = [String(s.n)];
      def.read(ctx).forEach(r => { if (ctx.shown(r.k)) out.push(r.val); });
      s.bands.forEach(b => { const n = corners(b.pts).length; if (n < 3) return;
        if (s.ar[b.id] || (s.all && s.show.includes('perimeter'))) corners(b.pts).forEach((p, i, a) => { const L = len(p, a[(i + 1) % n]); if (Math.abs(L - Math.round(L)) < 1e-6) out.push(String(Math.round(L))); });
        else if (s.lab[b.id] || s.all) for (let i = 1; i <= n; i++) out.push(String(i)); });
      return out;
    },
    // a count that is the problem's answer: its reading is there (a "?"), so Show answer shows it
    hideAnswer(cfg, A) {
      const sh = (Array.isArray(cfg.shapes) ? cfg.shapes : Array.isArray(cfg.shape) ? [cfg.shape] : []).filter(p => Array.isArray(p) && p.length >= 3 && p.every(Array.isArray));
      if (!sh.length || cfg.copy === true) return cfg;
      const c = counts({ pts: sh[0].map(q => [int(q[0], 0), int(q[1], 0)]) }), show = (Array.isArray(cfg.show) ? cfg.show : cfg.show ? [cfg.show] : []).slice();
      const add = k => { if (!show.includes(k)) show.push(k); };
      if (A.hit(c.sides)) { add('sides'); if (!show.includes('vertices') && !cfg.show) add('vertices'); }
      if (A.hit(c.area)) add('area'); if (c.whole && A.hit(Math.round(c.perimeter))) add('perimeter'); if (c.angles && A.hit(c.angles)) add('angles');
      if (show.length) cfg.show = show;
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one side a step (lit, numbered, the count so far), then the corners, then the squares inside,
    // the right angles and the side lengths when they are asked; the last step is the answer
    steps(ctx) {
      const s = ctx.s, b = this.curBand(s); if (!b) return [];
      const c = counts(b), id = b.id; if (c.sides < 3) return [];
      const cn = corners(b.pts), out = [], per = c.sides > 7 ? 2 : 1, SD = i => `[data-side="${id}-${i}"]`, pl = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
      for (let i = 0; i < c.sides; i += per) {
        const is = Array.from({ length: Math.min(per, c.sides - i) }, (_, k) => i + k), to = i + is.length;
        out.push({ say: to === 1 ? 'Side 1.' : `${is.length > 1 ? `Sides ${i + 1} and ${to}` : `Side ${to}`}. ${pl(to, 'side')} ${to === c.sides ? 'in all' : 'so far'}.`, hi: is.map(SD), run: S => { S.cur = id; S.lab[id] = true; if (to === c.sides) S.rev.sides = true; } });
      }
      out.push({ say: `${pl(c.vertices, 'corner')}. ${pl(c.sides, 'side')} and ${pl(c.vertices, 'corner')}.`, hi: cn.map(q => `[data-peg="${q[0]},${q[1]}"] .gb-peg`), run: S => { S.rev.vertices = true; } });
      if (s.show.includes('angles')) out.push({ say: c.angles ? `${pl(c.angles, 'right angle')}.` : 'There are no right angles.', hi: c.angles ? '.gb-ra' : cn.map(q => `[data-peg="${q[0]},${q[1]}"] .gb-peg`), run: S => { S.rev.angles = true; } });
      if (s.show.includes('area')) out.push({ say: `Count the squares inside: ${areaTxt(c.area)}.`, hi: '.gb-cells', run: S => { S.ar[id] = true; S.lab[id] = false; S.rev.area = true; } });
      if (s.show.includes('perimeter')) {
        const ls = cn.map((q, i) => len(q, cn[(i + 1) % cn.length]));
        out.push({ say: c.whole ? `${ls.map(l => Math.round(l)).join(' + ')} = ${Math.round(c.perimeter)}. The perimeter is ${Math.round(c.perimeter)} units.` : 'Some sides slant: they are longer than 1 unit each.', hi: cn.map((q, i) => SD(i)), run: S => { S.ar[id] = true; S.lab[id] = false; S.rev.perimeter = true; } });
      }
      return out;
    },
    // a tap acts at once (no pop-up): pegs stretch a band; a corner is picked, then a peg moves it there; a band is picked
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, pg = el.closest && el.closest('[data-peg]'), bd = el.closest && el.closest('[data-band]');
      if (pg) {
        const q = pg.dataset.peg.split(',').map(Number), pc = this.pickedCorner(ctx);
        if (s.dr) {
          if (s.dr.length >= 3 && same(s.dr[0], q)) return ctx.act(() => this.closeDraft(ctx));
          if (same(s.dr[s.dr.length - 1], q)) return ctx.act(() => { s.dr.pop(); if (!s.dr.length) s.dr = null; });
          return ctx.act(() => this.addPeg(ctx, q));
        }
        if (pc) { if (same(pc.q, q)) { ctx.sel = null; return ctx.draw(); } ctx.sel = null; return ctx.act(() => this.moveCorner(ctx, pc.ref, q)); }
        const r = this.vertexAt(s, q);
        if (r) { s.cur = r.b; ctx.sel = { peg: q.join(',') }; return ctx.draw(); }
        ctx.sel = null; return ctx.act(() => this.addPeg(ctx, q));
      }
      if (bd) { const id = +bd.dataset.band; s.cur = id; ctx.sel = ctx.sel && ctx.sel.band === id ? null : { band: id }; return ctx.draw(); }
      if (ctx.sel) { ctx.sel = null; ctx.draw(); }
    },
    mount(ctx) {
      const { v } = ctx;
      const pre = (a, b) => { const svg = ctx.svg(); if (!svg) return; let l = svg.querySelector('.gb-pre'); if (!l) { l = document.createElementNS(NS, 'line'); l.setAttribute('class', 'gb-pre'); svg.appendChild(l); }
        l.setAttribute('x1', a[0]); l.setAttribute('y1', a[1]); l.setAttribute('x2', b[0]); l.setAttribute('y2', b[1]); };
      W1.gestures(ctx, {
        grab: el => { const pg = el.closest && el.closest('[data-peg]'); if (!pg) return null; const q = pg.dataset.peg.split(',').map(Number), s = ctx.s;
          if (s.dr && same(s.dr[s.dr.length - 1], q)) return { peg: q }; const r = this.vertexAt(s, q); return r ? { v: r, q } : { peg: q }; },
        over: (ref, p) => { const s = ctx.s, q = this.pegAt(s, p), from = this.pegXY(s, ref.v ? ref.q : ref.peg); pre(from, q ? this.pegXY(s, q) : p);
          v.box.querySelectorAll('.gb-phit.tgt').forEach(e => e.classList.remove('tgt'));
          if (q) { const e = v.box.querySelector(`[data-peg="${q.join(',')}"] .gb-phit`); if (e) e.classList.add('tgt'); }
          return q && !same(q, ref.v ? ref.q : ref.peg) ? { text: ref.v ? 'Move the corner here' : 'Stretch the band here', go: true } : { text: ref.v ? 'Drop it on a peg' : 'Stretch to a peg' }; },
        drop: (ref, p) => { const s = ctx.s, q = this.pegAt(s, p); if (!q) return ctx.draw();
          if (ref.v) return ctx.act(() => this.moveCorner(ctx, ref.v, q));
          if (same(q, ref.peg)) return ctx.draw();
          ctx.act(() => { if (s.dr && same(s.dr[s.dr.length - 1], ref.peg)) { if (s.dr.length >= 3 && same(s.dr[0], q)) return this.closeDraft(ctx); s.dr.push(q); } else s.dr = [ref.peg, q]; }); },
        noRing: () => true,
      });
    },
    pegC(ctx, q) { return P2S(ctx, ...this.pegXY(ctx.s, q)); },
    firstCorner(ctx) { const b = this.curBand(ctx.s); return b ? b.pts[0] : [1, 1]; },
    sideC(ctx) { const b = this.curBand(ctx.s); if (!b) return this.pegC(ctx, [0, 0]); const p = this.pegXY(ctx.s, b.pts[0]), q = this.pegXY(ctx.s, b.pts[1]); return P2S(ctx, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2); },
    help: [
      { demo: 'tap', say: 'Tap pegs one after another to stretch a band.', show: ctx => ({ pts: [def.pegC(ctx, [0, ctx.s.n - 1]), def.pegC(ctx, [2, ctx.s.n - 1]), def.pegC(ctx, [2, ctx.s.n - 3])] }) },
      { demo: 'tap', say: 'Tap the first peg again to close the shape.', show: ctx => ({ tap: true, pts: [def.pegC(ctx, [0, ctx.s.n - 1])] }) },
      { demo: 'drag', say: 'Drag a corner to another peg. Watch the shape change.', show: ctx => { const q = def.firstCorner(ctx); return { pts: [def.pegC(ctx, q), def.pegC(ctx, [Math.min(ctx.s.n - 1, q[0] + 1), q[1]])] }; } },
      { demo: 'tap', say: 'Tap a corner, then tap another peg: the corner moves there.', show: ctx => { const q = def.firstCorner(ctx); return { tap: true, pts: [def.pegC(ctx, q), def.pegC(ctx, [Math.min(ctx.s.n - 1, q[0] + 1), q[1]])] }; } },
      { demo: 'tap', say: 'Tap Count sides under the picture to number each side.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="count"]')] }) },
      { demo: 'field', say: 'Tap the ? to see how many sides.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['"Make a square, 3 pegs by 3 pegs." Then ask how many sides; Count sides numbers them.',
      'Counting pegs is not the side length: 4 pegs in a row make a side 3 units long. Squares shows the area and each side\'s length.',
      'Move one corner: is it still a square? A turned square is still a square.',
      'Several bands: each has its own color. The readings count the band you tapped last.',
      'The gear has Pegs on each side, Take the band off and Clear.'],
    coach: [
      { at: ctx => R2S(ctx, PAD - 40, PAD - 40 + (ctx.s.n - 1) * G, 80, 80), say: 'Tap pegs one after another to stretch a band.', side: 'right' },
      { at: ctx => { const b = def.curBand(ctx.s); if (!b) return null; const p = def.pegXY(ctx.s, b.pts[0]); return R2S(ctx, p[0] - 40, p[1] - 40, 80, 80); }, say: 'Drag a corner to another peg.', side: 'right' },
      HELPBTN],
    counts, corners,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    geoboard: ['📌 Geoboard', c => TK.open('geoboard', c)],
  });
})();
