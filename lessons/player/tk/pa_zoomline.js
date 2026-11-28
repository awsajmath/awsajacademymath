/* Kit tool: zoomline (Zoom number line: decimals and rounding; planned tool, batch A). Set-up keys (every shape the lessons use):
     { k: 'zoomline', n, from, to, levels, round, showHalf, answer }
   n, from and to may be numbers or strings ("3.47", "8.5"); round is "1000000" ... "10", "1", "0.1", "0.01". With no from / to
   the line is the round-to-ten span around n (437, round "100" -> 0 to 1,000; 3.47 -> 3 to 4). levels = how many lines are
   open at the start (1 = only the first line; 2 = the first line and its zoom on the part holding n; up to 3). With no levels
   and no from / to, the tool opens as many lines as n needs to sit on a tick (7.45 -> 7 to 8 and 7.4 to 7.5).
   A line is split into up to 10 parts (its step is a power of ten); tapping a part zooms it into a new line of 10 parts with a
   funnel from the small part to the new line; ◀ zooms out. Rounding: the two neighbours (multiples of round) are boxed green, the
   halfway point is a dashed orange tick (shown at the start with showHalf), and "Rounds to" in the header is the answer
   (halfway rounds up). Grade rule (TOOL_SPECS 4.11): in G1-G3 the zoom stops at whole numbers unless the problem itself has
   decimals (n, from, to or round), so G3 decimal lessons still zoom into tenths.
   Gestures: tap a part = zoom in; drag the red marker = move the number (snaps to the step of that line); tap a number on a
   line -> bubble (move the marker here, zoom in after it, hide, colour); tap the marker -> bubble (change, hide, halfway,
   colour). Header: Number, Round to (choice), Halfway (?), Rounds to (?). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, PA = window.AwsajPA; if (!TK || !W1 || !PA) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const { num, fin, round, nfmt, places } = PA;
  const W = 1100, X0 = 110, X1 = 1030, Y0 = 136, GAP = 250, MAXL = 3;
  const ROUNDS = [1000000, 100000, 10000, 1000, 100, 10, 1, 0.1, 0.01];
  const p10 = e => round(10 ** e, 9);
  // a power-of-ten step that cuts a..b into 2 to 10 parts
  function stepFor(a, b) { const sp = b - a; let st = p10(Math.floor(Math.log10(sp) + 1e-9)); if (sp / st < 1.999) st = round(st / 10, 9); return st; }
  // a line from a to b; a b that is not a whole number of steps from a moves out to the next step (3 to 3.25 -> 3 to 3.3)
  const mkLine = (a, b) => { const st = stepFor(a, b); return { a: round(a, 9), b: round(a + Math.ceil((b - a) / st - 1e-6) * st, 9), st }; };
  const cnt = L => Math.max(1, Math.round((L.b - L.a) / L.st));
  const X = (L, v) => X0 + (v - L.a) / (L.b - L.a) * (X1 - X0);
  const V = (L, x) => L.a + (x - X0) / (X1 - X0) * (L.b - L.a);
  const onTick = (L, v) => Math.abs((v - L.a) / L.st - Math.round((v - L.a) / L.st)) < 1e-6;
  // the part of line L that holds v
  const partOf = (L, v) => clamp(Math.floor((v - L.a) / L.st + 1e-9), 0, cnt(L) - 1);
  const zoomOf = (L, i) => mkLine(L.a + i * L.st, L.a + (i + 1) * L.st);
  function rounding(s) {
    if (!s.r || !fin(s.n)) return null;
    const r = s.r, lo = round(Math.floor(s.n / r + 1e-9) * r, 9), hi = round(lo + r, 9), mid = round(lo + r / 2, 9);
    return { r, lo, hi, mid, to: s.n >= mid - 1e-9 ? hi : lo, half: Math.abs(s.n - mid) < 1e-9 };
  }
  // open lines until n sits on a tick (at most `max` lines)
  function openTo(s, max) {
    s.lines = s.lines.slice(0, 1);
    while (s.lines.length < max && fin(s.n)) {
      const L = s.lines[s.lines.length - 1]; if (onTick(L, s.n) && s.lines.length > 1) break;
      if (onTick(L, s.n)) break;
      if (L.st / 10 < s.minSt - 1e-12) break;
      s.lines.push(zoomOf(L, partOf(L, s.n)));
    }
  }
  function init(cfg) {
    const c = cfg || {}, G = PA.gradeN();
    let n = num(c.n); const r = c.round != null && fin(num(c.round)) && num(c.round) > 0 ? num(c.round) : null;
    let a = num(c.from), b = num(c.to);
    if (!fin(n)) n = fin(a) && fin(b) ? round((a + b) / 2, 6) : null;
    if (!(fin(a) && fin(b) && b > a)) {
      const v = fin(n) ? n : 0, R = r ? r * 10 : Number.isInteger(v) ? 10 : 1;
      a = round(Math.floor(v / R + 1e-9) * R, 9); b = round(a + R, 9);
    }
    const dec = G >= 4 || [c.n, c.from, c.to].some(x => fin(num(x)) && !Number.isInteger(round(num(x), 9))) || (r != null && r < 1);
    const s = { n, r, lines: [mkLine(a, b)], dec, minSt: dec ? 0.001 : 1, hideN: false, hideT: {}, zi: [] };
    if (!dec && s.lines[0].st < 1) s.lines[0].st = 1;
    const lv = +c.levels;
    if (lv >= 1) { const want = clamp(Math.round(lv), 1, MAXL); while (s.lines.length < want && fin(n)) { const L = s.lines[s.lines.length - 1]; if (L.st / 10 < s.minSt - 1e-12) break; s.lines.push(zoomOf(L, partOf(L, n))); } }
    else if (c.from == null && c.to == null) openTo(s, MAXL);
    s.rev = { n: true, r: true }; if (c.showHalf) s.rev.half = true;
    return s;
  }
  const ytop = k => Y0 + k * GAP;
  const def = {
    key: 'zoomline', title: 'Zoom number line', icon: '🔍', place: 'tab', kit: 'Line', headH: 0, winId: 'p-zoomline',
    winW: (ctx, AW) => Math.min(AW, 1240),
    init,
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.hideT = s.hideT || {}; if (!Array.isArray(s.lines) || !s.lines.length) s.lines = [mkLine(0, 10)]; },
    read(ctx) {
      const s = ctx.s, R = rounding(s), out = [{ k: 'n', label: 'Number', val: fin(s.n) ? nfmt(s.n) : 'none', big: !R }, { k: 'r', label: 'Round to', val: s.r ? 'nearest ' + nfmt(s.r) : 'no rounding', small: !!R }];
      if (R) out.push({ k: 'half', label: 'Halfway', val: nfmt(R.mid) }, { k: 'ans', label: 'Rounds to', val: nfmt(R.to), big: true });
      return out;
    },
    edit: {
      n: ctx => { const s = ctx.s; return { title: `Type the number${s.dec ? '' : ' (whole numbers)'}`, value: fin(s.n) ? s.n : '', dot: s.dec, bad: s.dec ? 'Up to 3 decimal places, below 10,000,000' : 'Use a whole number here',
        ok: v => { if (!(v >= 0 && v < 1e7) || places(v) > 3 || (!s.dec && !Number.isInteger(v))) return false; def.setN(s, v); } }; },
      r: ctx => { const s = ctx.s, opts = [['0', 'No rounding']].concat(ROUNDS.filter(r => r >= (s.dec ? 0.01 : 1) && r <= Math.max(10, (s.lines[0].b - s.lines[0].a) * 10)).map(r => [String(r), 'Nearest ' + nfmt(r)]));
        return { title: 'Round to the nearest', value: String(s.r || 0), choice: opts, ok: v => { s.r = +v > 0 ? +v : null; s.all = false; s.rev.ans = false; } }; },
    },
    // a new number: keep the first line if it holds n, else make a line around it; then keep the open zooms on n
    setN(s, v) {
      s.n = round(v, 6); const L0 = s.lines[0];
      if (!(v >= L0.a && v <= L0.b)) { const R = s.r ? s.r * 10 : Number.isInteger(v) ? 10 : 1, a = Math.floor(v / R + 1e-9) * R; s.lines = [mkLine(a, a + R)]; if (!s.dec && s.lines[0].st < 1) s.lines[0].st = 1; }
      const k = s.lines.length; s.lines = s.lines.slice(0, 1);
      while (s.lines.length < k) { const L = s.lines[s.lines.length - 1]; if (L.st / 10 < s.minSt - 1e-12) break; s.lines.push(zoomOf(L, partOf(L, s.n))); }
    },
    zoom(s, k, i) {
      const L = s.lines[k]; if (!L || L.st / 10 < s.minSt - 1e-12) return false;
      s.lines = s.lines.slice(0, k + 1); if (s.lines.length >= MAXL) { s.lines.shift(); k--; }
      s.lines.push(zoomOf(s.lines[k], i));
    },
    canZoom(s, k) { const L = s.lines[k]; return !!L && L.st / 10 >= s.minSt - 1e-12; },
    whyNot(s) { return s.dec ? 'This line is in thousandths: the smallest step' : 'Whole numbers only in this grade'; },
    answer(ctx, on) { const s = ctx.s; if (on) { s.eyeLines = JSON.stringify(s.lines); openTo(s, MAXL); } else if (s.eyeLines) { s.lines = JSON.parse(s.eyeLines); delete s.eyeLines; } },
    summary: ctx => { const s = ctx.s, R = rounding(s); return { n: s.n, round: s.r, lines: s.lines.map(L => [L.a, L.b, L.st]), roundsTo: R ? R.to : null, halfway: R ? R.mid : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    note(ctx) {
      const s = ctx.s, R = rounding(s); if (!R || !ctx.shown('ans')) return '';
      const n = nfmt(s.n), t = R.half ? `${n} is halfway: it rounds up to ${nfmt(R.hi)}.` : `${n} is nearer ${nfmt(R.to)} than ${nfmt(R.to === R.lo ? R.hi : R.lo)}. ${n} rounds to ${nfmt(R.to)}.`;
      return `<span class="pa-eqs"><b>${esc(t)}</b></span>`;
    },
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, R = rounding(s), nL = s.lines.length, H = ytop(nL - 1) + 130;
      let g = '<defs></defs>';
      // the funnels first (under the lines)
      for (let k = 0; k + 1 < nL; k++) {
        const L = s.lines[k], Z = s.lines[k + 1], xa = X(L, Z.a), xb = X(L, Z.b), y = ytop(k), y2 = ytop(k + 1);
        g += `<rect class="pa-ivz" x="${xa}" y="${y - 20}" width="${xb - xa}" height="40"/>`;
        g += `<polygon class="pa-funnel" points="${xa},${y + 22} ${xb},${y + 22} ${X1},${y2 - 82} ${X0},${y2 - 82}"/>`;
      }
      let deepest = -1; s.lines.forEach((L, k) => { if (fin(s.n) && s.n >= L.a - 1e-9 && s.n <= L.b + 1e-9) deepest = k; });
      s.lines.forEach((L, k) => {
        const y = ytop(k), n = cnt(L), px = (X1 - X0) / n, dp = places(L.st);
        // the parts: tap to zoom
        for (let i = 0; i < n; i++) {
          const a = round(L.a + i * L.st, 9), id = 'i' + nfmt(a) + '_' + nfmt(L.st), c = s.col[id], zd = k + 1 < nL && Math.abs(s.lines[k + 1].a - a) < 1e-9 && Math.abs(s.lines[k + 1].st * 10 - L.st) < 1e-9;
          g += `<rect class="pa-iv${sel.k === id ? ' hi' : ''}" data-iv="${k}_${i}" data-z="${zd ? 1 : 0}" x="${X(L, a) + 3}" y="${y - 44}" width="${px - 6}" height="88" rx="8"${c ? ` style="fill:${c};fill-opacity:.45"` : ''}/>`;
        }
        g += `<line class="nl-line" pointer-events="none" x1="${X0 - 18}" x2="${X1 + 18}" y1="${y}" y2="${y}"/>`;
        // tenths of each part as small ticks on the last line (a ruler's mm)
        for (let i = 0; i <= n; i++) {
          const t = round(L.a + i * L.st, 9), x = X(L, t), tk = 't' + nfmt(t), isLo = R && Math.abs(t - R.lo) < 1e-9, isHi = R && Math.abs(t - R.hi) < 1e-9, isMid = R && Math.abs(t - R.mid) < 1e-9;
          g += `<line class="nl-tick" pointer-events="none" x1="${x}" x2="${x}" y1="${y - 18}" y2="${y + 18}" stroke-width="4"/>`;
          const lab = nfmt(t, dp), hid = s.hideT[tk], fs = W1.fitSize(lab, px - 4, 34);
          let lb = '';
          if (isLo || isHi) { const bw = Math.max(72, lab.length * 18 + 28), bx = clamp(x, bw / 2 + 4, W - bw / 2 - 4); lb = `<rect class="pa-nbox" x="${bx - bw / 2}" y="${y - 76}" width="${bw}" height="50" rx="12"/>` + PA.label(bx, y - 50, lab, Math.max(fs, 26), 'pa-near', bw - 8); }
          else if (isMid && ctx.shown('half')) lb = PA.label(x, y - 50, lab, Math.max(fs, 24), 'pa-halft') + `<text x="${x}" y="${y - 96}" font-size="22" text-anchor="middle" class="pa-halft" pointer-events="none">halfway</text>`;
          else if (!hid) lb = PA.label(x, y - 50, lab, fs, 'pa-tl');
          g += `<g data-tick="${k}_${i}"><rect class="pa-hit${sel.k === tk ? ' hi' : ''}" x="${x - Math.min(px, 90) / 2}" y="${y - 84}" width="${Math.min(px, 90)}" height="40" rx="8"/>${lb}</g>`;
        }
        // halfway between ticks (450 on a 0 to 1,000 line)
        if (R && ctx.shown('half') && R.mid > L.a && R.mid < L.b) {
          const x = X(L, R.mid); g += `<line class="pa-half" x1="${x}" x2="${x}" y1="${y - 30}" y2="${y + 30}" pointer-events="none"/>`;
          if (!onTick(L, R.mid)) g += `<text x="${clamp(x, 90, W - 90)}" y="${y - 96}" font-size="24" text-anchor="middle" class="pa-halft" pointer-events="none">halfway ${esc(nfmt(R.mid))}</text>`;
        }
        // ◀ zoom out (a zoomed line)
        if (k > 0) g += `<g data-out="${k}"><circle class="pa-out" cx="${X0 - 64}" cy="${y}" r="34"/><text x="${X0 - 66}" y="${y + 2}" font-size="30" text-anchor="middle" dominant-baseline="middle" class="pa-outt">◀</text></g>`;
        // the number: a red marker on every line that holds it; its value on the deepest one
        if (fin(s.n) && s.n >= L.a - 1e-9 && s.n <= L.b + 1e-9) {
          const x = X(L, s.n), c = s.col.n, hidN = s.hideN && !ctx.shown('nmark');
          g += `<g data-pin="${k}"><rect class="pa-hit" x="${x - 32}" y="${y + 6}" width="64" height="${k === deepest ? 84 : 56}" rx="12"/><path class="pa-pin${sel.k === 'n' ? ' hi' : ''}" d="M${x} ${y + 4} L${x - 15} ${y + 30} L${x + 15} ${y + 30} Z"${c ? ` style="fill:${c}"` : ''}/>`;
          if (k === deepest) {
            const t = hidN ? '?' : nfmt(s.n), w = Math.max(80, t.length * 20 + 26), xc = clamp(x, X0 - 30 + w / 2, X1 + 30 - w / 2);
            g += hidN ? `<rect class="qbox" x="${xc - w / 2}" y="${y + 36}" width="${w}" height="54" rx="12"/><text x="${xc}" y="${y + 64}" font-size="34" text-anchor="middle" dominant-baseline="middle" class="qtxt">?</text>`
              : `<rect class="pa-pv" x="${xc - w / 2}" y="${y + 36}" width="${w}" height="54" rx="12" style="stroke:${c || 'var(--mark)'}"/>` + PA.label(xc, y + 64, t, 32, 'pa-pint', w - 12);
          }
          g += '</g>';
        }
      });
      if (!s.r && nL === 1) g += `<text x="${W / 2}" y="${H - 16}" font-size="22" text-anchor="middle" class="pa-empty" pointer-events="none">Tap a part of the line to zoom in</text>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Zoom number line">${g}</svg>`;
      v.box.querySelectorAll('[data-tick]').forEach(el => { const c = s.col[def.part(ctx, el)]; if (c) el.querySelectorAll('text').forEach(t => { t.style.fill = c; }); });
      size(ctx, W, H);
    },
    parts: '[data-iv], [data-tick], [data-pin], [data-out]',
    part(ctx, el) {
      const s = ctx.s, c = el.closest && el.closest('.wyt [data-iv], .wyt [data-tick], .wyt [data-pin]'); if (!c) return null;
      if (c.dataset.pin != null) return 'n';
      const [k, i] = (c.dataset.iv || c.dataset.tick).split('_').map(Number), L = s.lines[k]; if (!L) return null;
      const a = round(L.a + i * L.st, 9);
      return c.dataset.iv ? 'i' + nfmt(a) + '_' + nfmt(L.st) : 't' + nfmt(a);
    },
    partLabel(ctx, el) {
      const s = ctx.s;
      if (el.dataset.out) return 'Zoom out'; if (el.dataset.pin != null) return 'The number ' + (fin(s.n) ? nfmt(s.n) : '');
      const [k, i] = (el.dataset.iv || el.dataset.tick).split('_').map(Number), L = s.lines[k], a = round(L.a + i * L.st, 9);
      return el.dataset.iv ? `Part from ${nfmt(a)} to ${nfmt(round(a + L.st, 9))}: tap to zoom in` : nfmt(a);
    },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    ivBub(ctx, k, i) {
      const s = ctx.s, L = s.lines[k], a = round(L.a + i * L.st, 9), id = 'i' + nfmt(a) + '_' + nfmt(L.st), zd = k + 1 < s.lines.length && Math.abs(s.lines[k + 1].a - a) < 1e-9;
      return { title: `${nfmt(a)} to ${nfmt(round(a + L.st, 9))}`, acts: [
        zd ? { id: 'out', ic: 'back', label: 'Zoom out', hint: 'Or tap ◀ on the line below', pri: true, close: true, run: () => { s.lines = s.lines.slice(0, k + 1); } }
          : { id: 'zoom', ic: 'plus', label: 'Zoom in', hint: 'Or tap this part of the line', pri: true, dis: !def.canZoom(s, k), why: def.whyNot(s), close: true, run: () => def.zoom(s, k, i) },
        { id: 'here', ic: 'fwd', label: 'Put the number in the middle', hint: 'Or drag the red marker', close: true, run: () => def.setN(s, round(a + L.st / 2, 6)) },
        PA.colAct(() => s.col[id] || null, c => def.setCol(ctx, id, c), 'Colour this part')] };
    },
    tickBub(ctx, k, i) {
      const s = ctx.s, L = s.lines[k], t = round(L.a + i * L.st, 9), tk = 't' + nfmt(t), hid = s.hideT[tk];
      return { title: nfmt(t), acts: [
        { id: 'here', ic: 'fwd', label: 'Move the number here', hint: 'Or drag the red marker', pri: true, close: true, run: () => def.setN(s, t) },
        { id: 'zoom', ic: 'plus', label: 'Zoom in after it', hint: `Opens ${nfmt(t)} to ${nfmt(round(t + L.st, 9))}`, dis: i >= cnt(L) || !def.canZoom(s, k), why: i >= cnt(L) ? 'This is the end of the line' : def.whyNot(s), close: true, run: () => def.zoom(s, k, i) },
        hid ? { id: 'showt', ic: 'eye', label: 'Show this number', hint: 'It is hidden now', run: () => { delete s.hideT[tk]; } }
          : { id: 'hidet', ic: 'eyeoff', label: 'Hide this number', hint: 'Ask the class what it is', run: () => { s.hideT[tk] = true; } },
        PA.colAct(() => s.col[tk] || null, c => def.setCol(ctx, tk, c), 'Colour this number')] };
    },
    pinBub(ctx) {
      const s = ctx.s, R = rounding(s), hid = s.hideN && !ctx.shown('nmark');
      const acts = [
        { id: 'chg', ic: 'pencil', label: 'Change the number', hint: 'Or drag the red marker', pri: true, close: true, run: () => { setTimeout(() => { const b = ctx.v.vals.querySelector('[data-k="n"]'); if (b) b.click(); }, 0); return false; } },
        hid ? { id: 'shown', ic: 'eye', label: 'Show the number', hint: 'It shows ? now', run: () => { s.rev.nmark = true; } }
          : { id: 'hiden', ic: 'eyeoff', label: 'Hide the number (?)', hint: 'Ask: what number is it?', run: () => { s.hideN = true; s.rev.nmark = false; s.all = false; } }];
      if (R) acts.push(ctx.shown('half') ? { id: 'half', ic: 'eyeoff', label: 'Hide halfway', hint: 'The dashed orange mark', run: () => { s.rev.half = false; s.all = false; } }
        : { id: 'half', ic: 'eye', label: 'Show halfway', hint: 'Is the number before it or after it?', run: () => { s.rev.half = true; } });
      acts.push(PA.colAct(() => s.col.n || null, c => def.setCol(ctx, 'n', c), 'Colour the marker'));
      return { title: hid ? 'The number (?)' : 'The number ' + nfmt(s.n), acts };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const s = ctx.s, o = el.closest && el.closest('[data-out]');
      if (o) return ctx.act(() => { s.lines = s.lines.slice(0, +o.dataset.out); });
      const iv = el.closest && el.closest('[data-iv]');
      if (iv) {
        const [k, i] = iv.dataset.iv.split('_').map(Number);
        if (iv.dataset.z !== '1' && def.canZoom(s, k) && !at.kb) return ctx.act(() => def.zoom(s, k, i));      // a tap zooms (nothing is lost: ◀ goes back)
        ctx.sel = { k: def.part(ctx, iv) }; ctx.draw(); return ctx.bubble(at, () => def.ivBub(ctx, k, i));
      }
      const t = el.closest && el.closest('[data-tick]'); if (t) { const [k, i] = t.dataset.tick.split('_').map(Number); ctx.sel = { k: def.part(ctx, t) }; ctx.draw(); return ctx.bubble(at, () => def.tickBub(ctx, k, i)); }
      const p = el.closest && el.closest('[data-pin]');
      if (p) { if (s.hideN && !ctx.shown('nmark')) return ctx.act(() => { s.rev.nmark = true; }); ctx.sel = { k: 'n' }; ctx.draw(); return ctx.bubble(at, () => def.pinBub(ctx)); }
    },
    mount(ctx) {
      PA.drag(ctx, '[data-pin]', {
        start: el => ({ k: +el.dataset.pin, saved: false }),
        move: (st, p) => {
          const s = ctx.s, L = s.lines[st.k]; if (!L) return;
          const v = clamp(round(Math.round((V(L, p[0]) - L.a) / L.st) * L.st + L.a, 6), L.a, L.b);
          if (Math.abs(v - s.n) < 1e-9) return;
          if (!st.saved) { ctx.save(); st.saved = true; }
          s.n = v; for (let k = st.k + 1; k < s.lines.length; k++) s.lines[k] = zoomOf(s.lines[k - 1], partOf(s.lines[k - 1], v));
          ctx.draw(); ctx.toast('The number: ' + nfmt(v));
        },
        end: () => ctx.draw(),
      });
      W1.gestures(ctx, { noRing: () => true });
    },
    ivC(ctx, k, i) { const L = ctx.s.lines[clamp(k, 0, ctx.s.lines.length - 1)]; i = clamp(i, 0, cnt(L) - 1); return P2S(ctx, X(L, L.a + (i + 0.5) * L.st), ytop(ctx.s.lines.indexOf(L)) + 26); },
    pinC(ctx) { const s = ctx.s; let k = 0; s.lines.forEach((L, j) => { if (fin(s.n) && s.n >= L.a && s.n <= L.b) k = j; }); const L = s.lines[k]; return P2S(ctx, fin(s.n) ? X(L, s.n) : X0, ytop(k) + 24); },
    help: [
      { demo: 'tap', say: 'Tap a part of the line. It zooms into a new line of 10 parts.', show: ctx => ({ tap: true, pts: [def.ivC(ctx, 0, 3)] }) },
      { demo: 'drag', say: 'Drag the red marker to move the number.', show: ctx => { const a = def.pinC(ctx); return { pts: [a, [a[0] + 70, a[1]], [a[0] + 120, a[1]]] }; } },
      { demo: 'tap', say: 'Tap ◀ on a line to zoom back out.', show: ctx => ({ tap: true, pts: [ctx.s.lines.length > 1 ? P2S(ctx, X0 - 64, ytop(1)) : def.ivC(ctx, 0, 0)] }) },
      { demo: 'field', say: 'Tap Round to at the top. The two neighbours show in green.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="r"]') || elC(ctx, '.wy-f button')] }) },
      { demo: 'field', say: 'Tap the ? under Rounds to. Is the number before or after halfway?', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="ans"]') || elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Rounding: show halfway first and ask "is it before or after halfway?" before revealing Rounds to.',
      'Zoom one step at a time and say the new step: "Now each jump is one tenth."',
      'Hide the number (tap the marker) and ask the class to read it from the zoomed line.',
      '3.47 or 3.5? Zoom 3 to 4 and point at where each sits: 3.47 is before 3.5.'],
    coach: [
      { at: ctx => { const L = ctx.s.lines[0]; return R2S(ctx, X(L, L.a + L.st * 2), ytop(0) - 44, (X1 - X0) / cnt(L), 88); }, say: 'Tap a part of the line to zoom in.', side: 'below' },
      { at: ctx => { const p = def.pinC(ctx); return p ? { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 } : null; }, say: 'Drag the red marker to move the number.', side: 'below' },
      HELPBTN],
    rounding, init,
  };
  TK.define(def);
})();
