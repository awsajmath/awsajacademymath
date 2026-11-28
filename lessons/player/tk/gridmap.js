/* Kit tool: gridmap (Grid map moves; key coordgrid = the same tool as a coordinate grid). Set-up keys as before:
   { k: 'gridmap', size | cols, rows, start: [x, y], face: 'up' | 'right' ..., mode: 'arrows' | 'turns', coords: true (points on
   the lines, x and y axes), char: 'bot' | 'arrow' | 'teddy' | 'car' | ... | 'none', items: [[x, y, 'star']], goal: [x, y],
   route: '5 left, 2 down', hide: true (moves ? until shown), toPlot: [[x, y]], plot: true, obstacles }
   and { k: 'coordgrid', xmax, ymax, points: [[2, 1, 'X']], plot: true (the points are hidden: plot them) }.
   Gestures: drag the character square by square (its path is drawn); tap a square -> bubble (go here, put a star, colour);
   tap the character -> bubble (the 4 moves, or forward / turn left / turn right); coordinates with no character: tap a point
   -> bubble (plot it, colour). Header: the moves (the answer), where it is, the route; Moves | Turns. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, int, num, NS, P2S, HELPBTN, elC, size, svgPt, grade } = TK.util;
  const T2 = () => window.AwsajTools2 || {};
  const VEC = [[0, 1], [1, 0], [0, -1], [-1, 0]], WORD = ['up', 'right', 'down', 'left'];
  const pairs = v => (T2().pairs ? T2().pairs(v) : []);
  function moveText(log) {
    const out = []; log.forEach(m => { const l = out[out.length - 1]; if (l && l[0] === m) l[1]++; else out.push([m, 1]); });
    return out.map(([m, n]) => m === 'L' ? (n > 1 ? n + ' turns left' : 'turn left') : m === 'R' ? (n > 1 ? n + ' turns right' : 'turn right') : m === 'f' ? n + ' forward' : n + ' ' + m).join(', ');
  }
  const def = {
    key: 'gridmap', aliases: ['coordgrid'], title: 'Grid map', icon: '🗺', place: 'split', kit: 'Shapes', headH: 0, winId: 'p-gridmap',
    winW: (ctx, AW) => Math.min(AW * 0.6, 860),
    init(cfg, ctx) {
      if (ctx.key === 'coordgrid') { const g = cfg; cfg = Object.assign({ coords: true, char: 'none', cols: g.xmax != null ? g.xmax : (g.size || 10), rows: g.ymax != null ? g.ymax : (g.size || 10), items: g.points }, g); }
      const coords = cfg.coords != null ? !!cfg.coords : /^G[3-9]/.test(String(ctx.grade || grade() || ''));
      const n = int(cfg.size, coords ? 8 : 5), C = clamp(int(cfg.cols, n), 1, 15), R = clamp(int(cfg.rows, n), 1, 15);
      const s0 = pairs(cfg.start)[0] || [0, 0], mx = coords ? C : C - 1, my = coords ? R : R - 1, st = [clamp(Math.round(s0[0]), 0, mx), clamp(Math.round(s0[1]), 0, my)];
      const items = pairs(cfg.items || cfg.points), tp = pairs(cfg.toPlot), fd = T2().dirOf ? T2().dirOf(cfg.face, coords ? 1 : 0) : 0;
      const char = cfg.char === false || cfg.char === 'none' ? 'none' : String(cfg.char || 'bot');
      return { coords, C, R, char, mode: cfg.mode === 'arrows' || cfg.mode === 'turns' ? cfg.mode : (coords ? 'arrows' : 'turns'), st, x: st[0], y: st[1], h: fd, h0: fd, log: [], trail: [st.slice()],
        items: cfg.plot ? [] : items.map(p => [p[0], p[1], p[2] == null ? '' : String(p[2])]), hidden: (cfg.plot ? items.concat(tp) : tp).map(p => [p[0], p[1], p[2] == null ? '' : String(p[2])]),
        goal: pairs(cfg.goal)[0] || null, obst: pairs(cfg.obstacles), route: cfg.route ? (Array.isArray(cfg.route) ? cfg.route.join(', ') : String(cfg.route)) : '', plotted: [], stars: [],
        rev: Object.assign({ s: true, r: !cfg.hideRoute }, cfg.hide ? {} : { m: true, p: true }) };
    },
    noChar: s => s.char === 'none',
    read(ctx) {
      const s = ctx.s, out = [];
      if (this.noChar(s)) return s.coords ? [{ k: 'pl', label: 'Plotted', val: s.plotted.length ? s.plotted.map(p => `(${p[0]}, ${p[1]})`).join(' ') : 'none yet' }] : [];
      out.push({ k: 'm', label: 'Moves', val: moveText(s.log) || 'none yet', big: true });
      if (s.coords) out.push({ k: 'p', label: 'Position', val: `(${s.x}, ${s.y})` });
      if (s.route) out.push({ k: 'r', label: 'Route', val: s.route, small: true });
      return out;
    },
    extras: ctx => ctx.s.char === 'none' ? '' : W3.seg('Moves or turns', [['arrows', 'Moves'], ['turns', 'Turns']], ctx.s.mode) + (ctx.s.route ? `<button type="button" class="wy-tb" data-route="1" title="Follow the route" aria-label="Follow the route">${TK.util.icon('play')}<span>Route</span><span>Route</span></button>` : ''),
    headClick(ctx, b) {
      const s = ctx.s;
      if (b.dataset.m && b.dataset.m !== s.mode) ctx.act(() => { s.mode = b.dataset.m; s.log = []; s.trail = [[s.x, s.y]]; });
      if (b.dataset.route) ctx.act(() => { this.home(s); (T2().parseRoute ? T2().parseRoute(s.route) : []).forEach(m => this.step(ctx, m, true)); });
    },
    home(s) { s.x = s.st[0]; s.y = s.st[1]; s.h = s.h0; s.log = []; s.trail = [s.st.slice()]; },
    summary: ctx => { const s = ctx.s; return { mode: s.mode, coords: s.coords, cols: s.C, rows: s.R, start: s.st, at: [s.x, s.y], face: WORD[s.h], moves: moveText(s.log), log: s.log.slice(), items: s.items.length, hidden: s.hidden.length, plotted: s.plotted.slice(), stars: s.stars.slice(), goal: s.goal, atGoal: !!(s.goal && s.goal[0] === s.x && s.goal[1] === s.y), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    geo(s) { const q = Math.floor(Math.min(100, 680 / s.C, 520 / s.R)), pad = s.coords ? 70 : 20, gw = q * s.C, gh = q * s.R, W = Math.max(860, gw + pad * 2 + 20), bx = (W - gw) / 2 + (s.coords ? 10 : 0), by = s.coords ? 56 : 20; return { q, W, H: gh + (s.coords ? 110 : 40), bx, by, gw, gh }; },
    at(s, G, x, y) { return s.coords ? [G.bx + x * G.q, G.by + (s.R - y) * G.q] : [G.bx + (x + 0.5) * G.q, G.by + (s.R - 1 - y + 0.5) * G.q]; },
    cellAt(s, G, p) { return s.coords ? [Math.round((p[0] - G.bx) / G.q), s.R - Math.round((p[1] - G.by) / G.q)] : [Math.floor((p[0] - G.bx) / G.q), s.R - 1 - Math.floor((p[1] - G.by) / G.q)]; },
    inside: (s, x, y) => s.coords ? x >= 0 && y >= 0 && x <= s.C && y <= s.R : x >= 0 && y >= 0 && x < s.C && y < s.R,
    blocked(s, x, y) { return !this.inside(s, x, y) || s.obst.some(o => o[0] === x && o[1] === y); },
    item(s, G, it, cls = '') {
      const [cx, cy] = this.at(s, G, it[0], it[1]), lab = it[2], z = G.q * 0.72, pic = lab && T2().PIC ? T2().PIC(lab) : null;
      if (pic) return `<svg class="w2-pic ${cls}" x="${cx - z / 2}" y="${cy - z / 2}" width="${z}" height="${z}" viewBox="0 0 100 100">${pic()}</svg>`;
      if (s.coords) return `<path class="gm-x ${cls}" d="M${cx - 10} ${cy - 10} L${cx + 10} ${cy + 10} M${cx + 10} ${cy - 10} L${cx - 10} ${cy + 10}"/>` + (lab ? `<text class="gm-lab" x="${cx + 14}" y="${cy - 18}" font-size="24">${esc(lab)}</text>` : '');
      if (lab && lab.length > 2) return `<rect class="gm-card" x="${cx - G.q * 0.47}" y="${cy - 20}" width="${G.q * 0.94}" height="40" rx="8"/><text class="gm-ct" x="${cx}" y="${cy + 1}" font-size="${Math.min(20, G.q * 0.94 / lab.length * 1.6)}" text-anchor="middle" dominant-baseline="middle">${esc(lab)}</text>`;
      return `<circle class="gm-ctr" cx="${cx}" cy="${cy}" r="${G.q * 0.24}"/>` + (lab ? `<text class="gm-ct w" x="${cx}" y="${cy + 1}" font-size="${Math.min(24, G.q * 0.3)}" text-anchor="middle" dominant-baseline="middle">${esc(lab)}</text>` : '');
    },
    draw(ctx) {
      const { s, v } = ctx, G = this.geo(s), sel = ctx.sel || {};
      let g = '';
      if (s.coords) {
        g += `<rect class="gm-paper" x="${G.bx}" y="${G.by}" width="${G.gw}" height="${G.gh}"/>`;
        for (let i = 0; i <= s.C; i++) g += `<line class="gm-ln" x1="${G.bx + i * G.q}" y1="${G.by}" x2="${G.bx + i * G.q}" y2="${G.by + G.gh}"/>`;
        for (let j = 0; j <= s.R; j++) g += `<line class="gm-ln" x1="${G.bx}" y1="${G.by + j * G.q}" x2="${G.bx + G.gw}" y2="${G.by + j * G.q}"/>`;
        g += W3.arrow(G.bx, G.by + G.gh, G.bx + G.gw + 40, G.by + G.gh, { head: 18, w: 5, cls: 'gm-ax x' }) + W3.arrow(G.bx, G.by + G.gh, G.bx, G.by - 36, { head: 18, w: 5, cls: 'gm-ax y' });
        g += `<text class="gm-axx" x="${G.bx + G.gw + 40}" y="${G.by + G.gh + 30}" font-size="28" text-anchor="middle">x</text><text class="gm-axy" x="${G.bx + 26}" y="${G.by - 18}" font-size="28" text-anchor="middle" dominant-baseline="middle">y</text>`;
        const fs = clamp(G.q * 0.42, 15, 24);
        for (let i = 0; i <= s.C; i++) g += `<text class="gm-axx" x="${G.bx + i * G.q}" y="${G.by + G.gh + 24}" font-size="${fs}" text-anchor="middle" dominant-baseline="middle">${i}</text>`;
        for (let j = 1; j <= s.R; j++) g += `<text class="gm-axy" x="${G.bx - 16}" y="${G.by + (s.R - j) * G.q}" font-size="${fs}" text-anchor="end" dominant-baseline="middle">${j}</text>`;
        for (let i = 0; i <= s.C; i++) for (let j = 0; j <= s.R; j++) { const [cx, cy] = this.at(s, G, i, j), c = s.col['c' + i + '_' + j]; g += `<g data-cell="${i}_${j}"><circle class="gm-pt${sel.cell === i + '_' + j ? ' hi' : ''}" cx="${cx}" cy="${cy}" r="${Math.min(22, G.q * 0.42)}"${c ? ` style="fill:${c};fill-opacity:.6"` : ''}/></g>`; }
      } else {
        for (let i = 0; i < s.C; i++) for (let j = 0; j < s.R; j++) { const [cx, cy] = this.at(s, G, i, j), c = s.col['c' + i + '_' + j]; g += `<g data-cell="${i}_${j}"><rect class="gm-sq${(i + j) % 2 ? ' b' : ''}${sel.cell === i + '_' + j ? ' hi' : ''}" x="${cx - G.q / 2}" y="${cy - G.q / 2}" width="${G.q}" height="${G.q}"${c ? ` style="fill:${c}"` : ''}/></g>`; }
        g += `<rect class="gm-edge" x="${G.bx}" y="${G.by}" width="${G.gw}" height="${G.gh}"/>`;
      }
      if (!this.noChar(s)) { const [sx, sy] = this.at(s, G, s.st[0], s.st[1]), r = G.q * 0.46; g += s.coords ? `<circle class="gm-start" cx="${sx}" cy="${sy}" r="${r * 0.7}"/>` : `<rect class="gm-start" x="${sx - r}" y="${sy - r}" width="${2 * r}" height="${2 * r}" rx="8"/><text class="gm-st" x="${sx}" y="${sy + r - 12}" font-size="${clamp(G.q * 0.2, 12, 18)}" text-anchor="middle">Start</text>`; }
      s.obst.forEach(o => { if (!this.inside(s, o[0], o[1])) return; const [ox, oy] = this.at(s, G, o[0], o[1]), r = G.q * 0.42; g += `<rect class="gm-rock" x="${ox - r}" y="${oy - r}" width="${2 * r}" height="${2 * r}" rx="8"/>`; });
      s.items.forEach(it => { g += this.item(s, G, it); });
      s.hidden.forEach(it => { if (ctx.shown('pts') || s.plotted.some(p => p[0] === it[0] && p[1] === it[1])) g += this.item(s, G, it, 'gm-found'); });
      s.plotted.forEach(p => { const [cx, cy] = this.at(s, G, p[0], p[1]); g += `<circle class="gm-plot" cx="${cx}" cy="${cy}" r="10"/><text class="gm-lab" x="${cx + 12}" y="${cy + 26}" font-size="18">(${p[0]}, ${p[1]})</text>`; });
      s.stars.forEach(p => { const [cx, cy] = this.at(s, G, p[0], p[1]), z = G.q * 0.6; g += `<svg class="w2-pic" x="${cx - z / 2}" y="${cy - z / 2}" width="${z}" height="${z}" viewBox="0 0 100 100">${(T2().ICON || {}).star ? T2().ICON.star('#f5c518') : ''}</svg>`; });
      if (s.goal) { const [gx, gy] = this.at(s, G, s.goal[0], s.goal[1]); g += `<circle class="gm-goal" cx="${gx}" cy="${gy}" r="${G.q * 0.4}"/>` + this.item(s, G, [s.goal[0], s.goal[1], s.goal[2] || 'star']); }
      if (s.trail.length > 1) {
        const pts = s.trail.map(p => this.at(s, G, p[0], p[1]));
        g += `<polyline class="gm-trail" points="${pts.map(p => p.join(',')).join(' ')}"/>`;
        const a = pts[pts.length - 2], b = pts[pts.length - 1]; if (a[0] !== b[0] || a[1] !== b[1]) { const d = Math.hypot(b[0] - a[0], b[1] - a[1]), k = Math.max(0, d - G.q * 0.3) / d; g += W3.arrow(a[0], a[1], a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, { head: 16, w: 4, cls: 'gm-step' }); }
      }
      if (!this.noChar(s)) {
        const [cx, cy] = this.at(s, G, s.x, s.y), body = T2().charSVG ? T2().charSVG(s.char, G.q * (s.coords ? 0.85 : 0.78), s.col.char) : '';
        g += `<g data-char="1" transform="translate(${cx} ${cy}) rotate(${['circle', 'square', 'triangle', 'heart'].includes(s.char) ? 0 : s.h * 90})"><circle class="w3-hit${sel.char ? ' sel' : ''}" r="${G.q * 0.48}"/>${body}</g>`;
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${s.coords ? 'Coordinate grid' : 'Grid map'}">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    // one move: a direction ('up' ...), 'f' / 'b' (forward / back), 'L' / 'R' (a quarter turn)
    step(ctx, m, quiet) {
      const s = ctx.s;
      if (m === 'L' || m === 'R') { s.h = (s.h + (m === 'R' ? 1 : 3)) % 4; s.log.push(m); return; }
      const d = m === 'f' ? s.h : m === 'b' ? (s.h + 2) % 4 : WORD.indexOf(m); if (d < 0) return false;
      const nx = s.x + VEC[d][0], ny = s.y + VEC[d][1];
      if (this.blocked(s, nx, ny)) { if (!quiet) ctx.toast('That way is off the map or blocked'); return false; }
      if (s.mode === 'arrows' && m !== 'f' && m !== 'b') s.h = d;
      s.x = nx; s.y = ny; s.log.push(s.mode === 'turns' ? (m === 'b' ? 'back' : 'f') : WORD[d]); s.trail.push([nx, ny]);
      if (s.goal && s.goal[0] === nx && s.goal[1] === ny) ctx.toast('You reached the goal!');
    },
    // walk towards (x, y): arrows: across then up / down; turns: turn to face each way, then forward
    goTo(ctx, x, y) {
      const s = ctx.s; let guard = 60;
      while ((s.x !== x || s.y !== y) && guard-- > 0) {
        const d = s.x !== x ? (x > s.x ? 1 : 3) : (y > s.y ? 0 : 2);
        if (s.mode === 'turns') { while (s.h !== d && guard-- > 0) this.step(ctx, ((d - s.h + 4) % 4) === 3 ? 'L' : 'R'); if (this.step(ctx, 'f', true) === false) break; }
        else if (this.step(ctx, WORD[d], true) === false) break;
      }
    },
    parts: '[data-cell], [data-char]',
    partLabel: (ctx, el) => { if (el.dataset.char) return 'The character'; const [x, y] = el.dataset.cell.split('_'); return ctx.s.coords ? `Point (${x}, ${y})` : `Square ${+x + 1} across, ${+y + 1} up`; },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-cell], .wyt [data-char]'); return !g ? null : g.dataset.char ? 'char' : 'c' + g.dataset.cell; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(c\d+_\d+|char)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    cellActs(ctx, x, y) {
      const s = ctx.s, id = 'c' + x + '_' + y, here = s.x === x && s.y === y; ctx.sel = { cell: x + '_' + y };
      if (this.noChar(s)) {
        const pi = s.plotted.findIndex(p => p[0] === x && p[1] === y);
        return { title: s.coords ? `(${x}, ${y})` : 'This square', acts: [
          pi < 0 ? { id: 'plot', ic: 'plus', label: 'Plot this point', hint: `x is ${x}, y is ${y}`, pri: true, run: () => { s.plotted.push([x, y]); const h = s.hidden.find(p => p[0] === x && p[1] === y); if (h) ctx.toast(h[2] ? 'You found ' + h[2] : 'You found a point'); } }
            : { id: 'plot', ic: 'minus', label: 'Take the point away', hint: 'Plot it again later', run: () => { s.plotted.splice(pi, 1); } },
          { id: 'show', ic: 'eye', label: ctx.shown('pts') ? 'Hide the points' : 'Show the points', hint: 'The points to plot', dis: !s.hidden.length, why: 'No points to find', run: () => { s.rev.pts = !ctx.shown('pts'); if (!s.rev.pts) s.all = false; } },
          W3.colAct(() => s.col[id] || null, c => this.setCol(ctx, id, c), 'Colour this point')] };
      }
      const st = s.stars.findIndex(p => p[0] === x && p[1] === y);
      return { title: s.coords ? `(${x}, ${y})` : 'This square', acts: [
        { id: 'go', ic: 'next', label: 'Go here', hint: 'Or drag the character here', pri: !here, dis: here || this.blocked(s, x, y), why: here ? 'It is here' : 'That square is blocked', run: () => this.goTo(ctx, x, y) },
        st < 0 ? { id: 'star', ic: 'plus', label: 'Put a star here', hint: 'A place to go', run: () => { s.stars.push([x, y]); } } : { id: 'star', ic: 'minus', label: 'Take the star away', hint: 'The star goes', run: () => { s.stars.splice(st, 1); } },
        W3.colAct(() => s.col[id] || null, c => this.setCol(ctx, id, c), s.coords ? 'Colour this point' : 'Colour this square')] };
    },
    charActs(ctx) {
      const s = ctx.s; ctx.sel = { char: true };
      if (s.mode === 'turns') return { title: 'Facing ' + WORD[s.h], acts: [
        { id: 'f', ic: 'next', label: 'Forward 1', hint: 'Or drag it one square', pri: true, run: () => this.step(ctx, 'f') },
        { id: 'L', ic: 'undo', label: 'Turn left', hint: 'A quarter turn, counterclockwise', run: () => this.step(ctx, 'L') },
        { id: 'R', ic: 'fwd', label: 'Turn right', hint: 'A quarter turn, clockwise', run: () => this.step(ctx, 'R') },
        W3.colAct(() => s.col.char || null, c => this.setCol(ctx, 'char', c), 'Colour the character')] };
      return { title: s.coords ? `At (${s.x}, ${s.y})` : 'Move 1 square', acts: [['up', 'up'], ['right', 'next'], ['down', 'down'], ['left', 'back']].map(([w, ic], i) => ({ id: w, ic: ['plus', 'fwd', 'minus', 'back'][i], label: '1 ' + w, hint: 'Or drag it ' + w, pri: !i, dis: this.blocked(s, s.x + VEC[i][0], s.y + VEC[i][1]), why: 'That way is off the map or blocked', run: () => this.step(ctx, w) })) };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const ch = el.closest && el.closest('[data-char]'), c = el.closest && el.closest('[data-cell]');
      if (ch) { ctx.sel = { char: true }; ctx.draw(); return ctx.bubble(at, () => this.charActs(ctx)); }
      if (c) { const [x, y] = c.dataset.cell.split('_').map(Number); ctx.sel = { cell: c.dataset.cell }; ctx.draw(); return ctx.bubble(at, () => this.cellActs(ctx, x, y)); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: el => !this.noChar(ctx.s) && el.closest && el.closest('[data-char]') ? { c: 1 } : null,
        move: (ref, p) => { const s = ctx.s, G = this.geo(s), [x, y] = this.cellAt(s, G, p); if ((x !== s.x || y !== s.y) && this.inside(s, x, y) && Math.abs(x - s.x) + Math.abs(y - s.y) === 1) this.goTo(ctx, x, y); ctx.sel = { char: true }; },
        end: () => { ctx.sel = null; },
      });
    },
    cellC(ctx, x, y) { const s = ctx.s; return P2S(ctx, ...this.at(s, this.geo(s), x, y)); },
    help: [
      { demo: 'drag', say: 'Drag the character one square at a time. Its path is drawn.', show: ctx => { const s = ctx.s, nx = s.x + 1 <= (s.coords ? s.C : s.C - 1) ? s.x + 1 : s.x - 1; return { pts: [def.cellC(ctx, s.x, s.y), def.cellC(ctx, nx, s.y)] }; } },
      { demo: 'tap', say: 'Tap a square to go there, put a star or colour it.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, Math.min(ctx.s.C - 1, 2), Math.min(ctx.s.R - 1, 1))] }) },
      { demo: 'tap', say: 'Tap the character for one move, or to turn.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, ctx.s.x, ctx.s.y)] }) },
      { demo: 'field', say: 'Tap the moves at the top to show or hide them.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button') || def.cellC(ctx, 0, 0)] }) },
    ],
    tips: ['Ask students to say the moves before they drag: "3 right, 2 up". The moves at the top check them.',
      'Turns: the character turns on its square (left or right) and moves forward the way it faces.',
      'Coordinates: across (x) first, then up (y). With no character, tap a point to plot it.'],
    coach: [{ at: ctx => { const p = def.cellC(ctx, ctx.s.x, ctx.s.y); return p && { left: p[0] - 34, top: p[1] - 34, right: p[0] + 34, bottom: p[1] + 34, width: 68, height: 68 }; }, say: 'Drag the character, or tap a square.', side: 'right' }, HELPBTN],
    moveText,
  };
  TK.define(def);
})();
