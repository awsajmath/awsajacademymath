/* Kit tool: zoomline (Zoom number line: decimals and rounding; planned tool, batch A). Set-up keys (every shape the lessons use):
     { k: 'zoomline', n, from, to, levels, round, showHalf, answer }
   n, from and to may be numbers or strings ("3.47", "8.5"); round is "1000000" ... "10", "1", "0.1", "0.01". With no from / to
   the line is the round-to-ten span around n (437, round "100" -> 0 to 1,000; 3.47 -> 3 to 4). levels = how many lines are
   open at the start (1 = only the first line; 2 = the first line and its zoom on the part holding n; up to 3). With no levels
   and no from / to, the tool opens as many lines as n needs to sit on a tick (7.45 -> 7 to 8 and 7.4 to 7.5).
   A line is split into up to 10 parts (its step is a power of ten); tapping a part zooms it into a new line of 10 parts with a
   funnel from the small part to the new line; ◀ zooms out. Rounding: the two neighbors (multiples of round) are boxed green, the
   halfway point is a dashed orange tick (shown at the start with showHalf), and "Rounds to" under the picture is the answer
   (halfway rounds up). Grade rule (TOOL_SPECS 4.11): in G1-G3 the zoom stops at whole numbers unless the problem itself has
   decimals (n, from, to or round), so G3 decimal lessons still zoom into tenths.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a part = zoom in (tap the zoomed part again, or ◀, = zoom
   back out); tap a number on a line = the marker moves there; drag the red marker = move the number (snaps to the step of
   that line); tap a hidden number (?) = it shows. Under the picture: Number − / + (one step of the deepest line), Round to
   − / + and, when rounding, "Halfway" and "Rounds to" (each a ? until shown). Behind the gear: Hide the number (?), Zoom out
   to one line. Set-up key hideN: true starts with the number as a "?". Show steps: the two neighbors, halfway, then which
   way it rounds (or the step of the zoomed line, then the number). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, PA = window.AwsajPA; if (!TK || !W1 || !PA) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const { num, fin, round, nfmt, places } = PA;
  const W = 1100, X0 = 110, X1 = 1030, Y0 = 112, GAP = 196, MAXL = 3;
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
  /* the rounding place when the set-up gives none (tool audit 18 Dec: "round 9,515 to the nearest 1,000" on 9,000 to 10,000
     with showHalf said Round to: none and drew no halfway): the problem's "nearest 1,000" / "nearest hundred", else, for a
     rounding set-up (showHalf, or a problem that says round), a line from one multiple of a power of ten to the next
     (9,000 to 10,000 -> 1,000) */
  const PLACE = { ten: 10, tens: 10, hundred: 100, hundreds: 100, thousand: 1000, thousands: 1000, 'ten thousand': 10000, 'hundred thousand': 100000,
    million: 1000000, one: 1, ones: 1, whole: 1, 'whole number': 1, tenth: 0.1, tenths: 0.1, hundredth: 0.01, hundredths: 0.01 };
  function inferRound(c, a, b) {
    let t = '';
    try { const P = window.AwsajPlayer, pr = P && P.currentProblem ? P.currentProblem() : null; t = pr ? [pr.text, pr.label].filter(Boolean).join(' ') : ''; } catch (e) { t = ''; }
    const m = /\bround/i.test(t) && t.match(/nearest\s+(\d[\d,]*(?:\.\d+)?|ten thousand|hundred thousand|whole number|[a-z]+)/i);
    const pl = m ? (/^\d/.test(m[1]) ? num(m[1]) : PLACE[m[1].toLowerCase()]) : null;
    if (fin(pl) && pl > 0 && ROUNDS.some(r => Math.abs(r - pl) < 1e-9)) return pl;
    if (!(c.showHalf || /\bround/i.test(t)) || !(fin(a) && fin(b) && b > a)) return null;
    const sp = round(b - a, 9), e = Math.log10(sp);
    if (Math.abs(e - Math.round(e)) > 1e-9 || !ROUNDS.some(r => Math.abs(r - sp) < 1e-9)) return null;
    return Math.abs(a / sp - Math.round(a / sp)) < 1e-6 ? sp : null;
  }
  function init(cfg) {
    const c = cfg || {}, G = PA.gradeN();
    let n = num(c.n), a = num(c.from), b = num(c.to);
    const r = c.round != null && fin(num(c.round)) && num(c.round) > 0 ? num(c.round) : inferRound(c, a, b);
    if (!fin(n)) n = fin(a) && fin(b) ? round((a + b) / 2, 6) : null;
    if (!(fin(a) && fin(b) && b > a)) {
      const v = fin(n) ? n : 0, R = r ? r * 10 : Number.isInteger(v) ? 10 : 1;
      a = round(Math.floor(v / R + 1e-9) * R, 9); b = round(a + R, 9);
    }
    const dec = G >= 4 || [c.n, c.from, c.to].some(x => fin(num(x)) && !Number.isInteger(round(num(x), 9))) || (r != null && r < 1);
    const s = { n, r, lines: [mkLine(a, b)], dec, minSt: dec ? 0.001 : 1, hideN: !!c.hideN && fin(n), hideT: {}, zi: [] };
    if (!dec && s.lines[0].st < 1) s.lines[0].st = 1;
    const lv = +c.levels;
    if (lv >= 1) { const want = clamp(Math.round(lv), 1, MAXL); while (s.lines.length < want && fin(n)) { const L = s.lines[s.lines.length - 1]; if (L.st / 10 < s.minSt - 1e-12) break; s.lines.push(zoomOf(L, partOf(L, n))); } }
    else if (c.from == null && c.to == null) openTo(s, MAXL);
    s.rev = { n: true, r: true }; if (c.showHalf) s.rev.half = true;
    return s;
  }
  const ytop = k => Y0 + k * GAP;
  const def = {
    key: 'zoomline', title: 'Zoom number line', icon: '🔍', place: 'tab', kit: 'Line', ctrlAt: 'under', headH: 0, winId: 'p-zoomline',
    winW: (ctx, AW) => Math.min(AW, 1240),
    init,
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.hideT = s.hideT || {}; if (!Array.isArray(s.lines) || !s.lines.length) s.lines = [mkLine(0, 10)]; },
    // the number is on the picture and Round to is a stepper: the readings are only the "?"s, Halfway and Rounds to
    read(ctx) { const R = rounding(ctx.s); return R ? [{ k: 'half', label: 'Halfway', val: nfmt(R.mid) }, { k: 'ans', label: 'Rounds to', val: nfmt(R.to), big: true }] : []; },
    rList(s) { return [0].concat(ROUNDS.filter(r => r >= (s.dec ? 0.01 : 1) && r <= Math.max(10, (s.lines[0].b - s.lines[0].a) * 10)).reverse()); },
    deep(s) { let k = 0; s.lines.forEach((L, j) => { if (fin(s.n) && s.n >= L.a - 1e-9 && s.n <= L.b + 1e-9) k = j; }); return s.lines[k]; },
    controls(ctx) {
      const s = ctx.s, hid = s.hideN && !ctx.shown('nmark'), RL = this.rList(s), ri = Math.max(0, RL.findIndex(r => Math.abs(r - (s.r || 0)) < 1e-12));
      const setR = i => { s.r = RL[i] || null; s.all = false; s.rev.ans = false; s.rev.half = false; };
      const st = fin(s.n) ? this.deep(s).st : 1;
      return [
        fin(s.n) && !hid ? { t: 'step', k: 'n', label: 'Number', val: s.n, html: esc(nfmt(s.n)), min: 0, max: 9999999,
          inc: () => { def.setN(s, round(s.n + st, 6)); }, dec: () => { if (s.n - st < -1e-9) return false; def.setN(s, round(Math.max(0, s.n - st), 6)); } } : null,
        { t: 'step', k: 'r', label: 'Round to', val: ri, html: s.r ? nfmt(s.r) : 'none', min: 0, max: RL.length - 1, inc: () => setR(ri + 1), dec: () => setR(ri - 1) },
        fin(s.n) ? (s.hideN ? { t: 'btn', k: 'hn', label: 'Show the number', ic: 'eye', opt: true, run: () => { s.hideN = false; s.rev.nmark = true; } }
          : { t: 'btn', k: 'hn', label: 'Hide the number (?)', ic: 'eyeoff', opt: true, run: () => { s.hideN = true; s.rev.nmark = false; s.all = false; } }) : null,
        { t: 'btn', k: 'out', label: 'Zoom out to one line', ic: 'back', opt: true, dis: s.lines.length < 2, why: 'There is one line', run: () => { s.lines = s.lines.slice(0, 1); } },
      ];
    },
    // what the model shows (tools_touch_test): the number (unless hidden), Round to, the first line's ends, the readings once shown
    shows(ctx) {
      const s = ctx.s, R = rounding(s), L = s.lines[0], out = [nfmt(L.a), nfmt(L.b)];
      if (fin(s.n) && !(s.hideN && !ctx.shown('nmark'))) out.push(nfmt(s.n));
      if (s.r) out.push(nfmt(s.r));
      if (R && ctx.shown('half')) out.push(nfmt(R.mid)); if (R && ctx.shown('ans')) out.push(nfmt(R.to));
      return out;
    },
    // the number itself is the answer (not one the problem gives): it starts as a "?"
    hideAnswer(cfg, A) { if (cfg.n != null && A.hit(num(cfg.n))) cfg.hideN = true; return cfg; },
    // Show steps: rounding = the neighbors, halfway, which way; a hidden number = the step of the zoomed line, then the number
    // (Tim, 4 Dec) each step lights its part: the part between the two neighbors, the halfway mark, then the number's marker
    steps(ctx) {
      const s = ctx.s, R = rounding(s), n = fin(s.n) ? nfmt(s.n) : '';
      // the part of a line that runs from a to a + st (the line with that step)
      const ivOf = (S, a, st) => { const k = S.lines.findIndex(L => Math.abs(L.st - st) < 1e-9 && a >= L.a - 1e-9 && a < L.b - 1e-9); return k < 0 ? [] : [`[data-iv="${k}_${partOf(S.lines[k], a + st / 2)}"]`]; };
      if (R) return [
        { say: `${n} is between ${nfmt(R.lo)} and ${nfmt(R.hi)}.`, run: X => { openTo(X, MAXL); }, hi: c => ivOf(c.s, R.lo, R.r).concat('.pa-nbox') },
        { say: `Halfway between them is ${nfmt(R.mid)}.`, run: X => { X.rev.half = true; }, hi: '.pa-half' },
        { say: R.half ? `${n} is halfway, so it rounds up to ${nfmt(R.hi)}.` : `${n} is ${R.to === R.hi ? 'more' : 'less'} than ${nfmt(R.mid)}, so it rounds ${R.to === R.hi ? 'up' : 'down'} to ${nfmt(R.to)}.`, run: X => { X.rev.ans = true; X.rev.nmark = true; }, hi: '[data-pin] .pa-pin' }];
      if (s.hideN && fin(s.n)) { const L = this.deep(s); return [
        { say: `Each step on this line is ${nfmt(L.st)}.`, run: X => { void X; }, hi: c => { const k = c.s.lines.indexOf(this.deep(c.s)); return [`[data-iv="${k}_0"]`]; } },
        { say: `Count on from ${nfmt(L.a)}: the number is ${n}.`, run: X => { X.rev.nmark = true; }, hi: '[data-pin] .pa-pin' }]; }
      return [];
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
      if (ctx.stp) return '';   // the steps say it
      const s = ctx.s, R = rounding(s); if (!R || !ctx.shown('ans')) return '';
      const n = nfmt(s.n), t = R.half ? `${n} is halfway: it rounds up to ${nfmt(R.hi)}.` : `${n} is nearer ${nfmt(R.to)} than ${nfmt(R.to === R.lo ? R.hi : R.lo)}. ${n} rounds to ${nfmt(R.to)}.`;
      return `<span class="pa-eqs"><b>${esc(t)}</b></span>`;
    },
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, R = rounding(s), nL = s.lines.length, H = ytop(nL - 1) + (!s.r && nL === 1 ? 136 : 100);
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
        // the two neighbors' green boxes: a number written under one (9,100 beside the 9,000 box) is left out, so none overlap
        const boxes = R ? [R.lo, R.hi].filter(t => t >= L.a - 1e-9 && t <= L.b + 1e-9).map(t => { const lab = nfmt(t, dp), bw = Math.max(72, lab.length * 18 + 28), bx = clamp(X(L, t), bw / 2 + 4, W - bw / 2 - 4); return [bx - bw / 2, bx + bw / 2]; }) : [];
        const under = (x, lab, fs) => { const hw = lab.length * fs * 0.3 + 4; return boxes.some(([l, r]) => x + hw > l && x - hw < r); };
        // tenths of each part as small ticks on the last line (a ruler's mm)
        for (let i = 0; i <= n; i++) {
          const t = round(L.a + i * L.st, 9), x = X(L, t), tk = 't' + nfmt(t), isLo = R && Math.abs(t - R.lo) < 1e-9, isHi = R && Math.abs(t - R.hi) < 1e-9, isMid = R && Math.abs(t - R.mid) < 1e-9;
          g += `<line class="nl-tick" pointer-events="none" x1="${x}" x2="${x}" y1="${y - 18}" y2="${y + 18}" stroke-width="4"/>`;
          const lab = nfmt(t, dp), hid = s.hideT[tk], fs = W1.fitSize(lab, px - 4, 34);
          let lb = '';
          if (isLo || isHi) { const bw = Math.max(72, lab.length * 18 + 28), bx = clamp(x, bw / 2 + 4, W - bw / 2 - 4); lb = `<rect class="pa-nbox" x="${bx - bw / 2}" y="${y - 76}" width="${bw}" height="50" rx="12"/>` + PA.label(bx, y - 50, lab, Math.max(fs, 26), 'pa-near', bw - 8); }
          else if (isMid && ctx.shown('half')) lb = PA.label(x, y - 50, lab, Math.max(fs, 24), 'pa-halft') + `<text x="${x}" y="${y - 96}" font-size="22" text-anchor="middle" class="pa-halft" pointer-events="none">halfway</text>`;
          else if (!hid && !under(x, lab, fs)) lb = PA.label(x, y - 50, lab, fs, 'pa-tl');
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
    // a tap acts at once (no pop-up): a part zooms in (the zoomed part zooms back out); a number on a line = the marker
    // moves there; a hidden number (?) shows
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, o = el.closest && el.closest('[data-out]');
      if (o) return ctx.act(() => { s.lines = s.lines.slice(0, +o.dataset.out); });
      const iv = el.closest && el.closest('[data-iv]');
      if (iv) {
        const [k, i] = iv.dataset.iv.split('_').map(Number);
        if (iv.dataset.z === '1') return ctx.act(() => { s.lines = s.lines.slice(0, k + 1); });
        if (!def.canZoom(s, k)) return ctx.toast(def.whyNot(s));
        return ctx.act(() => def.zoom(s, k, i));
      }
      const t = el.closest && el.closest('[data-tick]');
      if (t) { const [k, i] = t.dataset.tick.split('_').map(Number), L = s.lines[k]; if (!L) return; const v = round(L.a + i * L.st, 9), tk = 't' + nfmt(v);
        if (s.hideT[tk]) return ctx.act(() => { delete s.hideT[tk]; });
        if (s.hideN && !ctx.shown('nmark')) return ctx.toast('Tap the ? to see the number first');
        if (fin(s.n) && Math.abs(v - s.n) < 1e-9) return;
        return ctx.act(() => def.setN(s, v)); }
      const p = el.closest && el.closest('[data-pin]');
      if (p) { if (s.hideN && !ctx.shown('nmark')) return ctx.act(() => { s.rev.nmark = true; }); ctx.sel = { k: 'n' }; ctx.draw(); }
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
      { demo: 'drag', say: 'Drag the red marker to move the number, or tap a number on a line.', show: ctx => { const a = def.pinC(ctx); return { pts: [a, [a[0] + 70, a[1]], [a[0] + 120, a[1]]] }; } },
      { demo: 'tap', say: 'Tap ◀ on a line to zoom back out.', show: ctx => ({ tap: true, pts: [ctx.s.lines.length > 1 ? P2S(ctx, X0 - 64, ytop(1)) : def.ivC(ctx, 0, 0)] }) },
      { demo: 'step', say: 'Use Round to − and + under the line. The two neighbors show in green.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="r"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap the ? under Rounds to. Is the number before or after halfway?', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="ans"]') || elC(ctx, '[data-cc="r"][data-cd="1"]')] }) },
    ],
    tips: ['Rounding: show Halfway first and ask "is it before or after halfway?" before showing Rounds to.',
      'Zoom one step at a time and say the new step: "Now each jump is one tenth."',
      'Hide the number (the gear) and ask the class to read it from the zoomed line.',
      '3.47 or 3.5? Zoom 3 to 4 and point at where each sits: 3.47 is before 3.5.'],
    rounding, init,
  };
  TK.define(def);
})();
