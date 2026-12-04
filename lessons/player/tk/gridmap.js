/* Kit tool: gridmap (Grid map moves; key coordgrid = the same tool as a coordinate grid). Set-up keys as before:
   { k: 'gridmap', size | cols, rows, start: [x, y], face: 'up' | 'right' ..., mode: 'arrows' | 'turns', coords: true (points on
   the lines, x and y axes), char: 'bot' | 'arrow' | 'teddy' | 'car' | ... | 'none', items: [[x, y, 'star']], goal: [x, y],
   route: '5 left, 2 down', hide: true (the moves and where it ends up are ? until shown), hidePos: true (where it ends up
   is ?), toPlot: [[x, y]], plot: true, obstacles } and { k: 'coordgrid', xmax, ymax, points: [[2, 1, 'X']], plot: true (the
   points are hidden: plot them) }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a square (or point) = the character goes there, one square
   at a time (its path is drawn; with Turns it turns to face each way first); drag the character square by square; with no
   character (coordinates), tap a point = plot it (tap it again = take it away). Under the picture: the moves, where it is
   and the route (each a "?" to show when hidden); Moves: Back 1 move; Turns: Forward 1, Turn left, Turn right. Behind the
   gear: Moves | Turns, Follow the route, Back to the start (Back 1 move with Turns); with no character: Show the points,
   Take every point away. Show steps: the route one part at a time (or the points to plot, one at a time). */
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
    key: 'gridmap', aliases: ['coordgrid'], title: 'Grid map', icon: '🗺', place: 'split', kit: 'Shapes', headH: 0, winId: 'p-gridmap', fluid: 'both',
    // a grid: in a tab its controls go beside it (the grid drawn bigger), under a wide grid
    ctrlAt: ctx => ctx.s.C > ctx.s.R * 1.4 ? 'under' : 'side',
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
        goal: pairs(cfg.goal)[0] || null, obst: pairs(cfg.obstacles), route: cfg.route ? (Array.isArray(cfg.route) ? cfg.route.join(', ') : String(cfg.route)) : '', plotted: [],
        rev: Object.assign({ s: true, r: !cfg.hideRoute }, cfg.hide ? {} : cfg.hidePos ? { m: true } : { m: true, p: true }) };
    },
    noChar: s => s.char === 'none',
    posText: s => s.coords ? `(${s.x}, ${s.y})` : `${s.x + 1} across, ${s.y + 1} up`,
    read(ctx) {
      const s = ctx.s, out = [];
      if (this.noChar(s)) return [];      // the plotted points are labeled on the picture
      out.push({ k: 'm', label: 'Moves', val: moveText(s.log) || 'none yet', big: true });
      out.push({ k: 'p', label: s.coords ? 'Position' : 'Square', val: this.posText(s) });
      if (s.route) out.push({ k: 'r', label: 'Route', val: s.route, small: true });
      return out;
    },
    // what the model shows (tools_touch_test): the axis numbers, the readings on show, the plotted points
    shows(ctx) {
      const s = ctx.s, out = [];
      if (s.coords) { for (let i = 0; i <= s.C; i++) out.push(String(i)); for (let j = 1; j <= s.R; j++) out.push(String(j)); }
      if (!this.noChar(s)) { if (ctx.shown('m')) out.push(moveText(s.log) || 'none yet'); if (ctx.shown('p')) out.push(this.posText(s)); if (s.route && ctx.shown('r')) out.push(s.route); }
      s.plotted.forEach(p => out.push(`(${p[0]}, ${p[1]})`));
      return out;
    },
    // where the character ends up is the problem's answer (not a number it gives): its position is a "?" until shown
    hideAnswer(cfg, A) { if (cfg.char !== 'none' && cfg.char !== false && A.vals.some(v => A.hit(v))) cfg.hidePos = true; return cfg; },
    controls(ctx) {
      const s = ctx.s;
      if (this.noChar(s)) return [
        s.hidden.length ? { t: 'btn', k: 'pts', label: ctx.shown('pts') ? 'Hide the points' : 'Show the points', ic: ctx.shown('pts') ? 'eyeoff' : 'eye', opt: true, run: () => { const on = ctx.shown('pts'); s.rev.pts = !on; if (on) s.all = false; } } : null,
        { t: 'btn', k: 'clear', label: 'Take every point away', ic: 'trash', opt: true, dis: !s.plotted.length, why: 'No points are plotted', run: () => { s.plotted = []; } },
      ];
      const turns = s.mode === 'turns', none = !s.log.length;
      return [
        turns ? { t: 'btn', k: 'f', label: 'Forward 1', ic: 'next', pri: true, run: () => this.step(ctx, 'f') } : null,
        turns ? { t: 'btn', k: 'L', label: 'Turn left', ic: 'undo', run: () => this.step(ctx, 'L') } : null,
        turns ? { t: 'btn', k: 'R', label: 'Turn right', ic: 'fwd', run: () => this.step(ctx, 'R') } : null,
        { t: 'btn', k: 'back', label: 'Back 1 move', ic: 'back', opt: turns, dis: none, why: 'No moves yet', run: () => this.back(s) },
        { t: 'seg', k: 'mode', label: 'Moves or turns', val: s.mode, opt: true, opts: [['arrows', 'Moves'], ['turns', 'Turns']], pick: v => { s.mode = v; s.log = []; s.trail = [[s.x, s.y]]; } },
        s.route ? { t: 'btn', k: 'route', label: 'Follow the route', ic: 'route', opt: true, run: () => { this.home(s); (T2().parseRoute ? T2().parseRoute(s.route) : []).forEach(m => this.move(s, m)); } } : null,
        { t: 'btn', k: 'home', label: 'Back to the start', ic: 'undo', opt: true, dis: none && s.x === s.st[0] && s.y === s.st[1] && s.h === s.h0, why: 'It is at the start', run: () => this.home(s) },
      ];
    },
    // take the last move back: walk the moves again from the start, all but the last
    back(s) { const log = s.log.slice(0, -1); this.home(s); log.forEach(m => this.move(s, m === 'back' ? 'b' : m)); },
    // Show steps: the route one square at a time (the character and its square lit, where it is now), or a part at a
    // time on a long route; the last says where it ends up. With no character, each point to plot, lit
    steps(ctx) {
      const s = ctx.s, cell = (x, y) => `[data-cell="${x}_${y}"]`;
      if (this.noChar(s)) return s.hidden.slice(0, 10).map(p => ({ say: `Plot (${p[0]}, ${p[1]}): ${p[0]} across, then ${p[1]} up`, hi: cell(p[0], p[1]), run: S => { if (!S.plotted.some(q => q[0] === p[0] && q[1] === p[1])) S.plotted.push([p[0], p[1]]); } }));
      let list = s.route && T2().parseRoute ? T2().parseRoute(s.route) : [];
      if (!list.length && s.goal) { const S = JSON.parse(JSON.stringify(s)); this.home(S); this.goTo(S, s.goal[0], s.goal[1]); list = S.log.map(m => m === 'back' ? 'b' : m); }
      if (!list.length) return [];
      const grp = []; list.forEach(m => { const l = grp[grp.length - 1]; if (l && l[0] === m) l[1]++; else grp.push([m, 1]); });
      const say = (m, n) => m === 'L' ? (n > 1 ? `Turn left ${n} times` : 'Turn left') : m === 'R' ? (n > 1 ? `Turn right ${n} times` : 'Turn right') : m === 'f' ? `${n} forward` : m === 'b' ? `${n} back` : `${n} ${m}`;
      // the parts: each square (a short route), else each run of one move, else the first 9 runs and the rest together
      let parts;
      if (list.length <= 10) { parts = []; grp.forEach(([m, n]) => { for (let k = 1; k <= n; k++) parts.push({ moves: [[m, 1]], say: say(m, k) }); }); }
      else if (grp.length <= 10) parts = grp.map(([m, n]) => ({ moves: [[m, n]], say: say(m, n) }));
      else parts = grp.slice(0, 9).map(([m, n]) => ({ moves: [[m, n]], say: say(m, n) })).concat([{ moves: grp.slice(9), say: grp.slice(9).map(([a, b]) => say(a, b)).join(', ') }]);
      const S0 = JSON.parse(JSON.stringify(s)); this.home(S0);
      return parts.map((p, i) => {
        p.moves.forEach(([a, b]) => { for (let k = 0; k < b; k++) this.move(S0, a); });
        const at = this.posText(S0), x = S0.x, y = S0.y, last = i === parts.length - 1;
        return { say: `${p.say}: ${s.coords ? 'at ' : ''}${at}${last ? `. It ends at ${at}` : ''}`, hi: ['[data-char]', cell(x, y)],
          run: S => { if (!i) this.home(S); p.moves.forEach(([a, b]) => { for (let k = 0; k < b; k++) this.move(S, a); }); if (last) { S.rev.m = true; S.rev.p = true; } } };
      });
    },
    home(s) { s.x = s.st[0]; s.y = s.st[1]; s.h = s.h0; s.log = []; s.trail = [s.st.slice()]; },
    summary: ctx => { const s = ctx.s; return { mode: s.mode, coords: s.coords, cols: s.C, rows: s.R, start: s.st, at: [s.x, s.y], face: WORD[s.h], moves: moveText(s.log), log: s.log.slice(), items: s.items.length, hidden: s.hidden.length, plotted: s.plotted.slice(), goal: s.goal, atGoal: !!(s.goal && s.goal[0] === s.x && s.goal[1] === s.y), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // the grid fills its room (Tim, 4 Dec): its squares stretch a little (up to 1.2 times taller or wider) to the room's
    // shape (s._ra, set in draw), then the grid is centered; qx / qy: a square's width / height, q: the smaller
    geo(s) {
      const q0 = Math.floor(Math.min(110, 700 / s.C, 560 / s.R)), bx = s.coords ? 50 : 6, by = s.coords ? 48 : 6, ex = s.coords ? 46 : 6, ey = s.coords ? 42 : 6, ra = s._ra || 0;
      let qx = q0, qy = q0;
      if (ra > 0) { const f = (q0 * s.C + bx + ex) / ra - by - ey; qy = Math.max(q0 / 1.2, Math.min(q0 * 1.2, f / s.R)); }
      const gw = qx * s.C, gh = qy * s.R; let W = gw + bx + ex, H = gh + by + ey, ox = 0, oy = 0;
      if (ra > 0) { if (W / H < ra) { ox = (H * ra - W) / 2; W = H * ra; } else { oy = (W / ra - H) / 2; H = W / ra; } }
      return { q: Math.min(qx, qy), qx, qy, W, H, bx: bx + ox, by: by + oy, gw, gh };
    },
    at(s, G, x, y) { return s.coords ? [G.bx + x * G.qx, G.by + (s.R - y) * G.qy] : [G.bx + (x + 0.5) * G.qx, G.by + (s.R - 1 - y + 0.5) * G.qy]; },
    cellAt(s, G, p) { return s.coords ? [Math.round((p[0] - G.bx) / G.qx), s.R - Math.round((p[1] - G.by) / G.qy)] : [Math.floor((p[0] - G.bx) / G.qx), s.R - 1 - Math.floor((p[1] - G.by) / G.qy)]; },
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
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      Object.defineProperty(ctx.s, '_ra', { value: rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 0, writable: true, configurable: true, enumerable: false });
      const { s, v } = ctx, G = this.geo(s), sel = ctx.sel || {};
      let g = '', labs = '';
      if (s.coords) {
        g += `<rect class="gm-paper" x="${G.bx}" y="${G.by}" width="${G.gw}" height="${G.gh}"/>`;
        for (let i = 0; i <= s.C; i++) g += `<line class="gm-ln" x1="${G.bx + i * G.qx}" y1="${G.by}" x2="${G.bx + i * G.qx}" y2="${G.by + G.gh}"/>`;
        for (let j = 0; j <= s.R; j++) g += `<line class="gm-ln" x1="${G.bx}" y1="${G.by + j * G.qy}" x2="${G.bx + G.gw}" y2="${G.by + j * G.qy}"/>`;
        g += W3.arrow(G.bx, G.by + G.gh, G.bx + G.gw + 40, G.by + G.gh, { head: 18, w: 5, cls: 'gm-ax x' }) + W3.arrow(G.bx, G.by + G.gh, G.bx, G.by - 36, { head: 18, w: 5, cls: 'gm-ax y' });
        g += `<text class="gm-axx" x="${G.bx + G.gw + 40}" y="${G.by + G.gh + 30}" font-size="28" text-anchor="middle">x</text><text class="gm-axy" x="${G.bx + 26}" y="${G.by - 18}" font-size="28" text-anchor="middle" dominant-baseline="middle">y</text>`;
        const fs = clamp(G.q * 0.42, 15, 24);
        // the axis numbers: drawn last, over the character, with a halo (Tim, 4 Dec: the turtle on (3, 0) hid the 3)
        for (let i = 0; i <= s.C; i++) labs += `<text class="gm-axx gm-num" x="${G.bx + i * G.qx}" y="${G.by + G.gh + 24}" font-size="${fs}" text-anchor="middle" dominant-baseline="middle">${i}</text>`;
        for (let j = 1; j <= s.R; j++) labs += `<text class="gm-axy gm-num" x="${G.bx - 16}" y="${G.by + (s.R - j) * G.qy}" font-size="${fs}" text-anchor="end" dominant-baseline="middle">${j}</text>`;
        for (let i = 0; i <= s.C; i++) for (let j = 0; j <= s.R; j++) { const [cx, cy] = this.at(s, G, i, j), c = s.col['c' + i + '_' + j]; g += `<g data-cell="${i}_${j}"><circle class="gm-pt${sel.cell === i + '_' + j ? ' hi' : ''}" cx="${cx}" cy="${cy}" r="${Math.min(22, G.q * 0.42)}"${c ? ` style="fill:${c};fill-opacity:.6"` : ''}/></g>`; }
      } else {
        for (let i = 0; i < s.C; i++) for (let j = 0; j < s.R; j++) { const [cx, cy] = this.at(s, G, i, j), c = s.col['c' + i + '_' + j]; g += `<g data-cell="${i}_${j}"><rect class="gm-sq${(i + j) % 2 ? ' b' : ''}${sel.cell === i + '_' + j ? ' hi' : ''}" x="${cx - G.qx / 2}" y="${cy - G.qy / 2}" width="${G.qx}" height="${G.qy}"${c ? ` style="fill:${c}"` : ''}/></g>`; }
        g += `<rect class="gm-edge" x="${G.bx}" y="${G.by}" width="${G.gw}" height="${G.gh}"/>`;
      }
      if (!this.noChar(s)) { const [sx, sy] = this.at(s, G, s.st[0], s.st[1]), r = G.q * 0.46; g += s.coords ? `<circle class="gm-start" cx="${sx}" cy="${sy}" r="${r * 0.7}"/>` : `<rect class="gm-start" x="${sx - r}" y="${sy - r}" width="${2 * r}" height="${2 * r}" rx="8"/><text class="gm-st" x="${sx}" y="${sy + r - 12}" font-size="${clamp(G.q * 0.2, 12, 18)}" text-anchor="middle">Start</text>`; }
      s.obst.forEach(o => { if (!this.inside(s, o[0], o[1])) return; const [ox, oy] = this.at(s, G, o[0], o[1]), r = G.q * 0.42; g += `<rect class="gm-rock" x="${ox - r}" y="${oy - r}" width="${2 * r}" height="${2 * r}" rx="8"/>`; });
      s.items.forEach(it => { g += this.item(s, G, it); });
      s.hidden.forEach(it => { if (ctx.shown('pts') || s.plotted.some(p => p[0] === it[0] && p[1] === it[1])) g += this.item(s, G, it, 'gm-found'); });
      s.plotted.forEach(p => { const [cx, cy] = this.at(s, G, p[0], p[1]); g += `<circle class="gm-plot" cx="${cx}" cy="${cy}" r="10"/><text class="gm-lab" x="${cx + 12}" y="${cy + 26}" font-size="18">(${p[0]}, ${p[1]})</text>`; });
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
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${s.coords ? 'Coordinate grid' : 'Grid map'}">${g}${labs}</svg>`;
      size(ctx, G.W, G.H);
    },
    // one move on a state: a direction ('up' ...), 'f' / 'b' (forward / back), 'L' / 'R' (a quarter turn); false = blocked
    move(s, m) {
      if (m === 'L' || m === 'R') { s.h = (s.h + (m === 'R' ? 1 : 3)) % 4; s.log.push(m); return true; }
      const d = m === 'f' ? s.h : m === 'b' ? (s.h + 2) % 4 : WORD.indexOf(m); if (d < 0) return false;
      const nx = s.x + VEC[d][0], ny = s.y + VEC[d][1];
      if (this.blocked(s, nx, ny)) return false;
      if (s.mode === 'arrows' && m !== 'f' && m !== 'b') s.h = d;
      s.x = nx; s.y = ny; s.log.push(s.mode === 'turns' ? (m === 'b' ? 'back' : 'f') : WORD[d]); s.trail.push([nx, ny]);
      return true;
    },
    // one move from a button or a tap (says why when it cannot go; says when it reaches the goal)
    step(ctx, m) {
      const s = ctx.s;
      if (!this.move(s, m)) { ctx.toast('That way is off the map or blocked'); return false; }
      if (s.goal && s.goal[0] === s.x && s.goal[1] === s.y && m !== 'L' && m !== 'R') ctx.toast('You reached the goal!');
    },
    // walk towards (x, y): arrows: across then up / down; turns: turn to face each way, then forward
    goTo(s, x, y) {
      let guard = 60;
      while ((s.x !== x || s.y !== y) && guard-- > 0) {
        const d = s.x !== x ? (x > s.x ? 1 : 3) : (y > s.y ? 0 : 2);
        if (s.mode === 'turns') { while (s.h !== d && guard-- > 0) this.move(s, ((d - s.h + 4) % 4) === 3 ? 'L' : 'R'); if (!this.move(s, 'f')) break; }
        else if (!this.move(s, WORD[d])) break;
      }
    },
    parts: '[data-cell], [data-char]',
    partLabel: (ctx, el) => { if (el.dataset.char) return 'The character'; const [x, y] = el.dataset.cell.split('_'); return ctx.s.coords ? `Point (${x}, ${y})` : `Square ${+x + 1} across, ${+y + 1} up`; },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-cell], .wyt [data-char]'); return !g ? null : g.dataset.char ? 'char' : 'c' + g.dataset.cell; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(c\d+_\d+|char)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): with a character, a square (or point) = go there; with none, a point = plot it (or
    // take it away)
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, ch = el.closest && el.closest('[data-char]'), c = el.closest && el.closest('[data-cell]');
      if (ch) { ctx.sel = ctx.sel && ctx.sel.char ? null : { char: true }; return ctx.draw(); }
      if (!c) return;
      const [x, y] = c.dataset.cell.split('_').map(Number);
      if (this.noChar(s)) {
        const pi = s.plotted.findIndex(p => p[0] === x && p[1] === y);
        return ctx.act(() => {
          if (pi >= 0) { s.plotted.splice(pi, 1); return; }
          s.plotted.push([x, y]); const h = s.hidden.find(p => p[0] === x && p[1] === y); if (h) ctx.toast(h[2] ? 'You found ' + h[2] : 'You found a point');
        });
      }
      if (s.x === x && s.y === y) return;
      if (this.blocked(s, x, y)) return ctx.toast('That square is blocked');
      ctx.act(() => {
        const n = s.log.length; this.goTo(s, x, y);
        if (s.log.length === n) { ctx.toast('That way is off the map or blocked'); return false; }
        if (s.x !== x || s.y !== y) ctx.toast('It cannot go all the way there');
        else if (s.goal && s.goal[0] === x && s.goal[1] === y) ctx.toast('You reached the goal!');
      });
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: el => !this.noChar(ctx.s) && el.closest && el.closest('[data-char]') ? { c: 1 } : null,
        move: (ref, p) => { const s = ctx.s, G = this.geo(s), [x, y] = this.cellAt(s, G, p); if ((x !== s.x || y !== s.y) && this.inside(s, x, y) && Math.abs(x - s.x) + Math.abs(y - s.y) === 1) this.goTo(s, x, y); ctx.sel = { char: true }; },
        end: () => { ctx.sel = null; const s = ctx.s; if (s.goal && s.goal[0] === s.x && s.goal[1] === s.y) ctx.toast('You reached the goal!'); },
      });
    },
    cellC(ctx, x, y) { const s = ctx.s; return P2S(ctx, ...this.at(s, this.geo(s), x, y)); },
    help: [
      { demo: 'tap', say: 'Tap a square. The character goes there, one square at a time, and its path is drawn.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, Math.min(ctx.s.C - 1, 2), Math.min(ctx.s.R - 1, 1))] }) },
      { demo: 'drag', say: 'Or drag the character one square at a time.', show: ctx => { const s = ctx.s, nx = s.x + 1 <= (s.coords ? s.C : s.C - 1) ? s.x + 1 : s.x - 1; return { pts: [def.cellC(ctx, s.x, s.y), def.cellC(ctx, nx, s.y)] }; } },
      { demo: 'field', say: 'Tap a ? under the map to see the moves or where it is.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button') || def.cellC(ctx, 0, 0)] }) },
      { demo: 'tap', say: 'The gear has Moves or Turns, Follow the route and Back to the start.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Ask students to say the moves before they tap: "3 right, 2 up". The moves under the map check them.',
      'Turns (in the gear): the character turns on its square (left or right) and moves forward the way it faces.',
      'Coordinates: across (x) first, then up (y). With no character, tap a point to plot it.'],
    coach: [{ at: ctx => { const p = def.cellC(ctx, ctx.s.x, ctx.s.y); return p && { left: p[0] - 34, top: p[1] - 34, right: p[0] + 34, bottom: p[1] + 34, width: 68, height: 68 }; }, say: 'Tap a square to go there, or drag the character.', side: 'right' }, HELPBTN],
    moveText,
  };
  TK.define(def);
})();
