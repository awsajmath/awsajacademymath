/* Kit tool: sortcircles (Sort circles; Tim 17 Dec picked the mockup /mnt/project-files/tools-missing/1-sort-circles-before-after.png).
   Why it was made: 169 lesson set-ups named "venn" with 2 or 3 rules (or a 2 × 2 "carroll" grid) and stayed a grey coming-soon chip.
   (A venn with ONE rule still opens the Sorter: player.js SWAP.)
   Set-up as the lessons write it: { k: 'venn', rules: ['multiple of 5', 'multiple of 6'], items: [5, 6, 10, ...], type: 'venn' | 'carroll' }.
   One tool, two looks: 2 or 3 overlapping circles inside a box (the box = neither), or a 2 × 2 grid (rows = rule 1 yes / no,
   columns = rule 2 yes / no; one rule = 2 columns).
   Touch (Try it): drag a card into a place, or tap the card, then tap the place. A card that does not belong goes back and a
   hint asks the rule question ("Is 35 a multiple of 6?"). Tap a placed card to send it back to the tray.
   Show me: one part a step (rule 1 only, rule 2 only, neither, then the middle last, in blue), then a Why line and a Class echo. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0';
  const RC = [{ s: '#e07a1f', f: 'rgba(255,216,181,.45)', t: '#b85a14', n: 'orange' }, { s: '#1e8a4c', f: 'rgba(205,238,219,.5)', t: '#1b6b32', n: 'green' }, { s: '#7b4fd1', f: 'rgba(230,217,251,.45)', t: '#5e35b1', n: 'purple' }];
  const lc = w => String(w == null ? '' : w).trim().toLowerCase();
  const cap = w => String(w).charAt(0).toUpperCase() + String(w).slice(1);
  const B = x => `<b>${esc(x)}</b>`;
  const A = x => `<span class="dm-a">${esc(x)}</span>`;
  const list = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];

  /* ---------------- does an item keep a rule? true / false / null (we do not know: no check, no Show me) */
  const SHAPE = { wheel: 'circle', button: 'circle', 'jar lid': 'circle', orange: 'circle', sun: 'circle', 'round window': 'circle', sign: 'circle',
    hat: 'triangle', sail: 'triangle', roof: 'triangle', tent: 'triangle', flag: 'triangle', sandwich: 'triangle' };
  const ROLLS = { sphere: 1, ball: 1, cylinder: 1, can: 1, cone: 1, cube: 0, cuboid: 0, 'rectangular prism': 0, box: 0, 'square pyramid': 0, pyramid: 0 };
  const STACKS = { cube: 1, cuboid: 1, 'rectangular prism': 1, box: 1, cylinder: 1, can: 1, sphere: 0, ball: 0, cone: 0, pyramid: 0, 'square pyramid': 0 };     // cone, pyramid: nothing stacks on the point
  const QUAD = { '4 right angles': ['square', 'rectangle'], '4 equal sides': ['square', 'rhombus'] };
  const QUADS = ['square', 'rectangle', 'rhombus', 'parallelogram', 'trapezoid', 'kite'];
  const WORDS = ['red', 'blue', 'green', 'yellow', 'orange', 'purple', 'brown', 'big', 'small', 'turned', 'leaf', 'stone', 'apple'];
  const word = (r, it) => new RegExp('\\b' + r + '\\b').test(it);
  function keeps(rule, item) {
    const r = lc(rule), it = lc(item), n = Number(it); let m;
    if ((m = r.match(/^multiple of (\d+)$/))) return Number.isInteger(n) && n > 0 ? n % +m[1] === 0 : null;
    if ((m = r.match(/^factor of (\d+)$/))) return Number.isInteger(n) && n > 0 ? +m[1] % n === 0 : null;
    if (QUAD[r]) return QUADS.includes(it) ? QUAD[r].includes(it) : null;
    if (r === 'rolls') return it in ROLLS ? !!ROLLS[it] : null;
    if (r === 'stacks') return it in STACKS ? !!STACKS[it] : null;
    if (r === 'circle' || r === 'triangle') { if (word('circle', it) || word('square', it) || word('triangle', it)) return word(r, it); return SHAPE[it] ? SHAPE[it] === r : null; }
    if (r === 'has corners') return /circle/.test(it) ? false : /triangle|square|rectangle/.test(it) ? true : null;
    if (r === 'long sides') return /rectangle/.test(it) ? true : /square/.test(it) ? false : null;
    if (r === 'orange' && SHAPE[it]) return null;     // the fruit, not the colour
    if (WORDS.includes(r)) return word(r, it);
    return null;
  }
  const mask = (s, i) => { let m = 0; for (let k = 0; k < s.rules.length; k++) { const v = keeps(s.rules[k], s.items[i]); if (v == null) return null; if (v) m |= 1 << k; } return m; };
  const known = s => s.want.every(w => w != null);

  /* ---------------- the set-up */
  function parse(cfg) {
    const rules = (Array.isArray(cfg.rules) ? cfg.rules : []).map(String).filter(Boolean).slice(0, 3);
    const grid = lc(cfg.type) === 'carroll' && rules.length <= 2;
    const items = (Array.isArray(cfg.items) ? cfg.items : []).slice(0, 16).map(x => String(x).replace(/\b(?:cuboid|rectangular prism)\b/gi, 'rectangular prism'));
    if (!rules.length) rules.push('multiple of 2', 'multiple of 3');
    if (!items.length) [2, 3, 4, 6, 8, 9, 10, 12].forEach(x => items.push(String(x)));
    const s = { rules, items, grid, at: items.map(() => -1), sel: -1, lit: [], fin: false, rev: {} };
    s.want = items.map((_, i) => mask(s, i));
    return s;
  }

  /* ---------------- geometry: the circles (or grid) on the left, MW wide; the tray of cards in a column on the right
     (TW wide), so the picture is wide and low and stays big in the side panel. Regions are bit masks (bit k = keeps rule k). */
  const TW = 214, GAP = 10;
  let CW = 92, CH = 50, W = 900;
  const cardW = s => Math.max(92, Math.min(170, Math.max(...s.items.map(t => String(t).length)) * 13 + 30));
  function geo(s) {
    const n = s.rules.length; CW = cardW(s); CH = 50;
    if (s.grid) {
      const hw = 150, hh = 56, top = 10, cw = Math.max(250, CW * 2 + 40), ch = 172, MW = 14 + hw + 2 * cw + 6;
      W = MW + GAP + TW;
      // cell (r, c): rule 1 yes on row 0, rule 2 yes on column 0
      const cell = m => ({ r: m & 1 ? 0 : 1, c: m & 2 ? 0 : 1 });
      const box = m => { const q = cell(m); return [14 + hw + q.c * cw, top + hh + q.r * ch, cw, ch]; };
      const H = top + hh + 2 * ch + 12;
      const at = p => { const x = p[0] - 14 - hw, y = p[1] - top - hh; if (x < 0 || y < 0 || x > 2 * cw || y > 2 * ch) return p[0] > MW ? -1 : null; const c = Math.floor(x / cw), r = Math.floor(y / ch);
        return (r === 0 ? 1 : 0) | (c === 0 ? 2 : 0); };
      return { W, H, MW, tray: [MW + GAP, top, TW, H - top - 8], box, at, hw, hh, top, cw, ch };
    }
    const key = n + ':' + CW, hit = CACHE[key]; if (hit) { W = hit.W; return hit; }
    const r = n === 3 ? 165 : 190, MW = n === 3 ? 610 : 660, cx = MW / 2;
    const C = n === 2 ? [[cx - 112, 236], [cx + 112, 236]] : [[cx - 105, 206], [cx + 105, 206], [cx, 376]];
    const bottom = Math.max(...C.map(c => c[1])) + r + (n === 3 ? 44 : 36), fr = [8, 26, MW - 8, bottom - 26];
    W = MW + GAP + TW;
    const at = p => { if (p[0] < fr[0] || p[0] > fr[0] + fr[2] || p[1] < fr[1] || p[1] > fr[1] + fr[3]) return p[0] > MW ? -1 : null; let m = 0; C.forEach((c, k) => { if (Math.hypot(p[0] - c[0], p[1] - c[1]) < r - 3) m |= 1 << k; }); return m; };
    // the card spots in each region: every place a card fits all inside the region (never on a line), nearest the
    // region's middle first, no two spots overlapping
    const cand = {};
    for (let y = fr[1] + 8 + CH / 2; y + CH / 2 < fr[1] + fr[3] - 6; y += 6) for (let x = fr[0] + 8 + CW / 2; x + CW / 2 < fr[0] + fr[2] - 8; x += 6) {
      const cs = [[x - CW / 2, y - CH / 2], [x + CW / 2, y - CH / 2], [x - CW / 2, y + CH / 2], [x + CW / 2, y + CH / 2], [x, y - CH / 2], [x, y + CH / 2]].map(at);
      if (cs.some(q => q !== cs[0])) continue;
      (cand[cs[0]] = cand[cs[0]] || []).push([x, y]);
    }
    const spots = {};
    Object.keys(cand).forEach(m => { const P = cand[m], mx = P.reduce((a, q) => a + q[0], 0) / P.length, my = P.reduce((a, q) => a + q[1], 0) / P.length;
      // the outside (neither) fills from the bottom corners, away from the circles
      const d = +m === 0 ? q => Math.min(Math.hypot(q[0] - (fr[0] + fr[2]), q[1] - (fr[1] + fr[3])), Math.hypot(q[0] - fr[0], q[1] - (fr[1] + fr[3]))) : q => Math.hypot(q[0] - mx, (q[1] - my) * 2.2);
      P.sort((a, b) => d(a) - d(b)); const got = [];
      P.forEach(q => { if (got.length < 16 && got.every(g => Math.abs(g[0] - q[0]) >= CW + 6 || Math.abs(g[1] - q[1]) >= CH + 6)) got.push(q); });
      spots[m] = got; });
    const H = fr[1] + fr[3] + 8;
    return (CACHE[key] = { W, H, MW, tray: [MW + GAP, fr[1], TW, fr[3]], C, r, fr, at, spots });
  }
  const CACHE = {};
  // where each card is drawn: [x, y, w, h] (top left); the tray: cards top to bottom, 2 a row when they fit
  function places(s, G, where) {
    const out = [], cnt = {}, tray = [], [tx, ty, tw, th] = G.tray;
    s.items.forEach((_, i) => { const m = where[i]; if (m == null || m < 0) tray.push(i); });
    const per = CW * 2 + 8 <= tw - 16 ? 2 : 1, cwT = per === 2 ? CW : Math.min(CW, tw - 16), rows = Math.ceil(tray.length / per), chT = Math.min(CH, (th - 16) / Math.max(1, rows) - 6);
    s.items.forEach((_, i) => {
      const m = where[i];
      if (m == null || m < 0) { const j = tray.indexOf(i); out[i] = [tx + (tw - per * cwT - (per - 1) * 8) / 2 + (j % per) * (cwT + 8), ty + 10 + Math.floor(j / per) * (chT + 6), cwT, chT]; return; }
      const j = cnt[m] = (cnt[m] || 0) + 1;
      if (s.grid) { const [x, y, w, h] = G.box(m), pr = Math.max(1, Math.floor((w - 16) / (CW + 8))), k = j - 1;
        out[i] = [x + 12 + (k % pr) * (CW + 8), y + 14 + Math.floor(k / pr) * (CH + 8), CW, CH]; if (out[i][1] + CH > y + h) out[i][1] = y + h - CH - 4; return; }
      const P = G.spots[m] || [], q = P[(j - 1) % Math.max(1, P.length)] || [G.MW / 2, G.H - 30];
      out[i] = [q[0] - CW / 2, q[1] - CH / 2, CW, CH];
    });
    return out;
  }

  /* ---------------- words: "30 is a multiple of 5", "the cones roll", "big red is red" */
  function pred(rule, many) {
    const r = lc(rule), be = many ? 'are' : 'is';
    if (/^(multiple|factor) of/.test(r)) return many ? `${be} ${r.replace(/^(multiple|factor)/, '$1s')}` : `${be} a ${r}`;
    if (r === 'rolls' || r === 'stacks') return many ? r.replace(/s$/, '') : r;
    if (/^has /.test(r)) return many ? r.replace(/^has/, 'have') : r;
    if (/^\d|^long /.test(r)) return `${many ? 'have' : 'has'} ${r}`;
    if (['circle', 'triangle', 'leaf', 'stone', 'apple'].includes(r)) return many ? `${be} ${r === 'leaf' ? 'leaves' : r + 's'}` : `${be} a ${r}`;
    return `${be} ${r}`;
  }
  /* ---------------- words for a region */
  const rname = (s, m) => {
    const yes = s.rules.filter((_, k) => m & 1 << k), no = s.rules.filter((_, k) => !(m & 1 << k));
    if (!yes.length) return 'neither';
    return yes.join(' and ') + (no.length && s.grid ? ', not ' + no.join(', not ') : no.length ? ' only' : '');
  };
  const full = s => (1 << s.rules.length) - 1;
  const common = s => { const r = s.rules.map(lc); if (r.every(x => /^multiple of/.test(x))) return 'common multiples'; if (r.every(x => /^factor of/.test(x))) return 'common factors'; return ''; };

  /* ---------------- Show me */
  function plan(s) {
    if (!known(s) || s.items.length < 2) return null;
    const n = s.rules.length, F = full(s), steps = [];
    const where = (s.grid ? 'box' : 'part'), colourOf = m => !s.grid && n > 1 && m && (m & (m - 1)) === 0 ? RC[Math.log2(m)].n + ' ' : '';
    steps.push({ say: `Read the ${s.grid ? 'labels' : 'circles'}: ${s.rules.map(B).join(s.grid ? ' and ' : ', ')}. Look at each ${/^\d+$/.test(s.items[0]) ? 'number' : 'card'}.`, run: S => { S.lit = S.items.map((_, i) => i); } });
    // the order: one rule only (in rule order), then neither, then the bigger overlaps, the full overlap last
    // the order: one rule only (rule 1 first), then neither, then the overlaps; the full overlap (the answer) last
    const regs = [];
    for (let m = 1; m < F; m++) if (pop(m) === 1) regs.push(m);
    regs.push(0);
    for (let m = 1; m < F; m++) if (pop(m) > 1) regs.push(m);
    regs.push(F);
    const final = s.items.map((_, i) => s.want[i]);
    regs.forEach((m, k) => {
      const ids = s.items.map((_, i) => i).filter(i => s.want[i] === m), last = m === F;
      if (!ids.length && !last) return;
      // the same card twice is said once with how many ("2 red apples")
      const cnt = {}; ids.forEach(i => { cnt[s.items[i]] = (cnt[s.items[i]] || 0) + 1; });
      const names = Object.keys(cnt).map(w => cnt[w] > 1 ? `${cnt[w]} ${/s$/.test(w) ? w : w + 's'}` : w);
      let say; const many = ids.length > 1, all = n === 2 ? 'both' : 'all ' + n, gbox = ['bottom right', 'top right', 'bottom left', 'top left'][m] + ' box', they = many ? 'They go' : 'It goes', Nm = names.map((w, k) => k ? w : cap(w)), nm = Nm.map(B).join(', ');
      if (last) {
        say = ids.length ? `${names.map((w, k) => k ? A(w) : A(cap(w))).join(', ')} ${many ? 'are' : 'is'} in ${all}. ${they} in the ${s.grid ? gbox : 'middle'}.` : `Nothing is in ${all}. The ${s.grid ? gbox : 'middle'} stays empty.`;
        const why = ids.length ? `${list(Nm)} ${s.rules.map((r, k) => k ? pred(r, many).replace(/^(is|are) /, '') : pred(r, many)).join(' and ')}.` : (s.grid ? 'This box is for things that keep both rules.' : `The middle is inside ${all} circles. Nothing keeps every rule.`);
        const cm = common(s);
        const echo = ids.length ? `${list(Nm.map(B))} ${many ? 'are' : 'is'} in ${all}.` + (cm ? ` / ${many ? 'They are ' + cm : 'It is a ' + cm.replace(/s$/, '')}.` : '') : `Nothing is in ${all}.`;
        say += TK.EQ.end(why, echo);
      } else if (m === 0) say = `${nm}: ${s.rules.length > 1 ? (n === 2 ? 'no to both rules' : 'no to every rule') : pred(s.rules[0], many).replace(/^(is|are) /, '$1 not ')}. ${they} ${s.grid ? 'in the ' + gbox : 'outside the circles'}.`;
      else { const yes = s.rules.filter((_, k) => m & 1 << k); say = `${nm} ${yes.map((r, k) => k ? pred(r, many).replace(/^(is|are) /, '') : pred(r, many)).join(' and ')}${pop(m) < n && !s.grid ? ' only' : ''}${s.grid ? ', ' + s.rules.filter((_, k) => !(m & 1 << k)).map(r => { const q = pred(r, many); return /^(is|are) /.test(q) ? q.replace(/^(is|are) /, 'not ') : 'not ' + q.replace(/^(has|have) /, ''); }).join(', ') : ''}. ${they} in the ${s.grid ? gbox : colourOf(m) + (pop(m) > 1 ? 'overlap' : 'part')}.`; }
      steps.push({ say, run: S => { S.lit = ids.slice(); ids.forEach(i => { S.at[i] = m; }); if (last) { S.fin = true; S.at = final.slice(); S.lit = []; } } });
    });
    const ans = [...new Set(s.items.filter((_, i) => s.want[i] === F))];
    return { eq: d => `<span class="eq-op">In ${n === 2 || s.grid ? 'both' : 'all ' + n}</span>${TK.EQ.a(ans.length ? ans.join(', ') : 'none', d)}`, steps, hint: 'Drag each card to its place. Or tap a card, then its place.', hidden: true };
  }
  const pop = m => { let c = 0; while (m) { c += m & 1; m >>= 1; } return c; };

  /* ---------------- Show me for the problem on the slide. S.dm: { k: 'v' 2 circles | 'h' hoops side by side | 'g' 2 x 2 grid, rules, items, at: [mask, -1 = still in
     the row under the picture], hi: [ids], ans: [ids], q: id whose name is still a "?", v: ['yes' | 'no' per rule], res, n: step number } */
  const SM = window.AwsajSM; let NOW = null, POS = {}, WAS = {}, NST = null;
  const cards = ids => ids.map(i => NOW && NOW.querySelector(`[data-k="${i}"]`)).filter(Boolean), els = q => NOW ? [...NOW.querySelectorAll(q)] : [], slide = (q, ids) => ids.forEach(i => { const a = WAS[i], b = POS[i], e = cards([i])[0]; if (a && b && e) q.move(e, { dx: a[0] - b[0], dy: a[1] - b[1] }); });
  const tw = (t, z) => String(t).length * z * 0.57, TX = (x, y, t, z, c, max) => { const f = Math.min(z, max ? max / Math.max(1, tw(t, 1)) : z); return `<text x="${x}" y="${y}" font-size="${f}" font-weight="800" fill="${c || INK}" text-anchor="middle" dominant-baseline="middle">${esc(t)}</text>`; };
  const artOf = (w, at, all) => {
    // a flat shape in the slide's color: "red square", "turned square", "rectangle"
    const SL = window.AwsajSlide, m = /^(?:(red|blue|green|yellow|orange|purple|pink) |(turned) )?(circle|triangle|square|rectangle)$/.exec(lc(w)); if (m && SL) { const L = (all || []).map((q, j) => (/^(?:(?:red|blue|green|yellow|orange|purple|pink|turned) )?(\w+)$/.exec(lc(q)) || [])[1] === m[3] ? j : -1).filter(j => j >= 0), said = (all || []).map(q => (/^(\w+) \w+$/.exec(lc(q)) || [])[1]), other = !m[1] && SL.shapes().find(q => q.k === m[3] && SL.name(q.c) && !said.includes(SL.name(q.c))), col = m[1] ? SL.shapeCol(m[3], SL.PAINT[m[1]]) : other && said.some(c => SL.PAINT[c]) ? other.c : SL.shapeCol(m[3], null, Math.max(0, L.indexOf(at)), L.length); if (col) return (x, y, z) => `<g${m[2] ? ` transform="rotate(45 ${x} ${y})"` : ''}><svg x="${x - z * (m[2] ? .37 : .5)}" y="${y - z * (m[2] ? .37 : .5)}" width="${z * (m[2] ? .74 : 1)}" height="${z * (m[2] ? .74 : 1)}" viewBox="0 0 100 100">${SL.FLAT[m[3]](col)}</svg></g>`; }
    const S = window.AwsajSorterArt, T = window.AwsajThing, k = lc(w).replace(/^rectangular prism$/, 'cuboid'); if (/^(big|small) (red|blue|yellow|green)$/.test(k)) return (x, y, z) => { const [a, c] = k.split(' '); return `<circle cx="${x}" cy="${y}" r="${z * (a === 'big' ? .46 : .24)}" fill="${{ red: '#e5484d', blue: '#3b7dd8', yellow: '#f5c518', green: '#2fb36b' }[c]}" stroke="${INK}" stroke-width="4"/>`; };
    const tn = /^turned (.*)/.exec(k), g = S && S(tn ? tn[1] : k); if (tn && T) return (x, y, z) => `<g transform="rotate(45 ${x} ${y})">${T.svg(tn[1], x, y, z * .74)}</g>`; if (T && T.known(k)) return (x, y, z) => T.svg(k, x, y, z); if (!g && SHAPE[k] && T) return (x, y, z) => T.svg(SHAPE[k], x, y, z); return g ? (x, y, z) => `<svg x="${x - z / 2}" y="${y - z / 2}" width="${z}" height="${z}" viewBox="0 0 100 100">${g}</svg>` : null; };
  function drawDm(ctx, D) {
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, on = rm.w > 40 && rm.h > 40, W = 900, fz = on ? Math.max(26, Math.min(42, 17 * W / rm.w)) : 27, num = D.items.every(t => /^\d+$/.test(t)), ART = D.items.map((t, i, L) => num ? null : artOf(t, i, L)), pic = ART.some(Boolean), g = [], n = D.rules.length;
    const tray = D.at.some(m => m < 0) || D.keep, H0 = on ? Math.min(1050, W * rm.h / rm.w) : 600, th = !tray ? 0 : num ? fz * 2.2 : pic ? fz * 4.3 : fz * 2.1, low = th + fz * (num ? 8 : 9), rh = D.res && H0 - fz * 2.4 >= low ? fz * 2.4 : 0, H = Math.max(low, H0), lab = fz * 1.8, vh = H - rh - th - lab - 8, out = D.at.some(m => m === 0) || D.none, nw = D.k === 'g' || !out ? 0 : num ? 130 : 190, VW = W - nw, R = {};
    const ell = (cx, cy, rx, ry, k) => `<ellipse data-c="${k}" cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="${RC[k].f}" stroke="${RC[k].s}" stroke-width="7"/>`, lbl = (x, k, max) => { const v = D.v && D.v[k], t = D.rules[k] + (v ? ': ' + v : ''); g.push(`<g data-lab="${k}">${TX(x, lab * .5, t, fz * 1.25, RC[k].t, max)}</g>`); };
    const cy = lab + vh / 2;
    if (D.k === 'g') {
      const hw = Math.min(210, fz * 5), cw = (W - hw - 8) / 2, hh = lab, ch = (vh + lab - hh) / 2; const hd = (x, y, w, h, t, k, no) => g.push(`<g data-lab="${k}">` + `<rect x="${x + 3}" y="${y + 3}" width="${w - 6}" height="${h - 6}" rx="12" fill="${no ? '#eef1f5' : RC[k].f}" stroke="${no ? '#b9c2cc' : RC[k].s}" stroke-width="5"/>${TX(x + w / 2, y + h / 2 + 1, t, fz * 1.2, no ? INK : RC[k].t, w - 20)}</g>`);
      [1, 0].forEach((yes, c) => hd(4 + hw + c * cw, 0, cw, hh, (yes ? '' : 'not ') + D.rules[1], 1, !yes)); [1, 0].forEach((yes, r) => hd(4, hh + r * ch, hw, ch, (yes ? '' : 'not ') + D.rules[0], 0, !yes));
      for (let m = 0; m < 4; m++) { const x = 4 + hw + (m & 2 ? 0 : cw), y = hh + (m & 1 ? 0 : ch); g.push(`<rect data-box="${m}" x="${x + 3}" y="${y + 3}" width="${cw - 6}" height="${ch - 6}" rx="12" fill="#fff" stroke="#b9c2cc" stroke-width="4"/>`); R[m] = [x + cw / 2, y + ch / 2, cw - 22, ch - 18]; }
    } else if (D.k === 'h') { const w = VW / n; D.rules.forEach((r, k) => { const cx = w * (k + .5); g.push(ell(cx, cy, w / 2 - 8, vh / 2, k)); lbl(cx, k, w - 16); R[1 << k] = [cx, cy, w * .82, vh * .74]; }); }
    else { const rx = VW * .335, c1 = rx + 6, c2 = VW - rx - 6; g.push(ell(c1, cy, rx, vh / 2, 0), ell(c2, cy, rx, vh / 2, 1)); lbl(VW * .25, 0, VW * .47); lbl(VW * .75, 1, VW * .47);
      const lw = c2 - rx - rx * .12 - 14; R[1] = [6 + rx * .12 + lw / 2, cy, lw, vh * .72]; R[2] = [VW - R[1][0], cy, lw, vh * .72]; R[3] = [VW / 2, cy, (c1 + rx - c2 + rx) * .86, vh * .74]; }
    if (nw) { R[0] = [W - nw / 2, cy, nw - 8, vh * .9]; g.push(TX(W - nw / 2, lab * .5, 'no', fz * 1.15, GREY)); }
    // one card size for the whole picture: the biggest that fits every part
    const z0 = fz * 1.3, cw0 = num ? fz * 2.9 : Math.min(230, Math.max(...D.items.map(t => tw(t, fz * 1.1))) + 26), ch0 = num ? fz * 1.85 : pic ? fz * 5.2 : fz * 2, by = {}; D.at.forEach((m, i) => { if (m >= 0) (by[m] = by[m] || []).push(i); }); let sc = 1; const col = {}; if (Object.keys(by).length) sc = 9;
    Object.keys(by).forEach(m => { const k = by[m].length, [, , w, h] = R[m] || [0, 0, 100, 100]; let b = [0, 1]; for (let c = 1; c <= k; c++) { const q = Math.min(num ? 1.5 : 1.15, (w / c - 6) / cw0, (h / Math.ceil(k / c) - 6) / ch0); if (q > b[0] + .02) b = [q, c]; } col[m] = b[1]; sc = Math.min(sc, b[0]); });
    const cw = cw0 * sc, ch = ch0 * sc, card = (i, x, y, w, h) => { const t = D.q === i ? '?' : D.items[i], hi = (D.hi || []).includes(i), an = (D.ans || []).includes(i), A0 = ART[i], tz = num ? z0 * Math.min(1.45, h / (fz * 1.6)) : Math.min(fz * 1.1, h * .5), az = A0 ? Math.min(h - tz * 1.5 - 10, w - 14) : 0, useA = az > fz * .95, bare = D.q == null && ART.every(Boolean) && (w - 12) / Math.max(...D.items.map(q => tw(q, 1))) < fz * .6; POS[i] = [x, y]; // too narrow for the word: only the picture
      g.push(`<g data-k="${i}"><rect x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="12" fill="${an ? '#eaf1fc' : hi ? '#fde68a' : '#fff'}" stroke="${an ? BLUE : hi ? '#d4a514' : INK}" stroke-width="${an ? 6 : 4}"/>${bare ? A0(x, y, Math.min(w, h) - 14) : useA ? A0(x, y - tz * .72, az) : ''}${bare ? '' : TX(x, useA ? y + h / 2 - tz * .82 : y + 2, t, tz, an ? BLUE : INK, w - 12)}</g>`); };
    if (D.n !== NST) { WAS = POS; NST = D.n; } POS = {};
    Object.keys(by).forEach(m => { const [cx, y0, , h] = R[m], c = col[m], L = by[m], rows = Math.ceil(L.length / c); L.forEach((i, j) => { const r = Math.floor(j / c), inr = r === rows - 1 ? L.length - r * c : c; card(i, cx + (j % c - (inr - 1) / 2) * (cw + 7), y0 + (r - (rows - 1) / 2) * (ch + 7), cw, ch); }); void h; });
    if (tray) { const T = D.at.map((m, i) => m < 0 ? i : -1).filter(i => i >= 0), N = D.items.length, w = Math.min(cw0, (W - 10) / N - 7), y = H - rh - th / 2; g.push(`<rect x="2" y="${y - th / 2 + 2}" width="${W - 4}" height="${th - 4}" rx="14" fill="#f1f3f6"/>`); T.forEach((i, j) => card(i, W / 2 + (j - (T.length - 1) / 2) * (w + 7), y, w, th - 12)); }
    if (rh) { const z = Math.min(fz * 1.45, (W - 60) / Math.max(1, tw(D.res, 1))), bw = Math.min(W - 16, tw(D.res, z) + 56); g.push(`<g data-res="1"><rect x="${W / 2 - bw / 2}" y="${H - rh + 6}" width="${bw}" height="${rh - 14}" rx="16" fill="#fff" stroke="${BLUE}" stroke-width="5"/>${TX(W / 2, H - rh / 2 + 1, D.res, z, BLUE)}</g>`); }
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Sort circles">${g.join('')}</svg>`; NOW = ctx.v.box.querySelector('svg'); size(ctx, W, H);
  }
  const NAMES = { square: 3, rectangle: 1, rhombus: 2, parallelogram: 0, trapezoid: 0, kite: 0 }, KIND = r => /^(big|small)$/.test(r) ? 'size' : /^(red|blue|green|yellow)$/.test(r) ? 'color' : 'kind';
  function planOf(s0, I) {
    const T = I.text, Q = I.low, Ax = I.answer, near = lc(Ax + (I.exact ? '' : ' ' + I.how.join(' '))), { y, o, a, g: gr } = SM, R = s0.rules, r = R.map(lc), n = r.length, st = [], F = (1 << n) - 1, isNum = r.every(x => /^(multiple|factor) of/.test(x)), quad = r[0] === '4 right angles' && r[1] === '4 equal sides'; let items = s0.items.slice(), cur = null, k = 0; if (n < 2) return null;
    const mk = (L, wh) => L.map(it => wh === 'q' ? NAMES[lc(it)] : r.reduce((m, q, j) => { const v = keeps(q, it); return v == null || m == null ? null : v ? m | 1 << j : m; }, 0)), push = (say, d, mo) => { const D = JSON.parse(JSON.stringify(Object.assign(cur, d, { n: ++k + '|' + T.slice(0, 40) }))); st.push({ say, run: S => { S.dm = JSON.parse(JSON.stringify(D)); }, mo }); }, C = [o, gr, x => `<span class="dm-p">${esc(x)}</span>`], nm = L => { const c = {}; L.forEach(x => { c[x] = (c[x] || 0) + 1; }); return Object.keys(c).map(x => c[x] > 1 ? `${c[x]} ${/leaf$/.test(x) ? x.replace(/leaf$/, 'leaves') : /s$/.test(x) ? x : x + 's'}` : x); }, the = L => (L = nm(L), isNum ? list(L) : 'the ' + list(L));
    const fin = (l, v) => ({ kind: l, eq: d => `${TK.EQ.op(l)}${TK.EQ.op('=')}${TK.EQ.a(v, d)}`, steps: st }), end = (say, why, echo, d, mo) => push(say + SM.end(why, echo), Object.assign({ hi: [] }, d), q => { if (mo) mo(q); q.fade(els('[data-res]')); }), V = /\b(true|false|yes|no)\b/i.test(Ax) && /true|yes|\?/.test(Q) ? cap(lc(/\b(true|false|yes|no)\b/i.exec(Ax)[1])) : null;

    /* one shape: ask the two questions, then answer */
    const test = (X, hide) => {
      const m = quad ? NAMES[X] : mk([X])[0]; if (m == null) return null; cur = { k: 'v', rules: R, items: [X], at: [-1] }; if (hide) cur.q = 0; const U = hide ? 'the shape' : 'the ' + X, qs = j => quad ? `Does ${U} have ${R[j]}?` : `Does ${U} ${pred(R[j]).replace(/s$/, '')}?`, some = quad && X === 'parallelogram' && !hide, no = j => some || (quad && !hide && X === 'rectangle' && j === 1) ? 'No, not always.' : 'No.';
      push(quad && !hide ? `A rectangle has ${o('4 right angles')}. A rhombus has ${gr('4 equal sides')}. A square has both.` : `Read the 2 circles: ${o(R[0])} and ${gr(R[1])}. Look at ${U}.`, {}, q => { q.draw(els('ellipse'), { gap: 300 }); q.appear(cards([0])); });
      [0, 1].forEach(j => { const yes = !!(m & 1 << j), at = j ? m : yes ? 1 : -1, pl = ['Outside', 'In the orange part', 'In the green part', 'In the middle'][m]; push(`${qs(j)} ${yes ? `${C[j]('Yes')}.` : no(j)}${j ? ` It goes ${m ? pl.toLowerCase() : 'outside'}.` : ''}`, { v: j ? [m & 1 ? 'yes' : 'no', yes ? 'yes' : 'no'] : [yes ? 'yes' : 'no'], at: [at], hi: [0], none: j && !m ? 1 : 0 }, q => { q.ring(els(`[data-lab="${j}"]`)); slide(q, [0]); }); });
      return m;
    };
    if (quad) {
      const WRD = '(square|rectangle|rhombus|parallelogram|trapezoid|kite)', one = w => w.replace(/rhombuses$/, 'rhombus').replace(/s$/, x => /rhombus(es)?$/.test(w) ? x : ''), has = (m, Y) => Y === 'parallelogram' ? null : (m & NAMES[Y]) === NAMES[Y]; let z;
      if ((z = new RegExp('every name for this ' + WRD).exec(Q)) && z[1] !== 'trapezoid' && z[1] !== 'kite') { const X = z[1], m = NAMES[X], L = ['quadrilateral', 'parallelogram'].concat(m & 1 ? ['rectangle'] : [], m & 2 ? ['rhombus'] : [], m === 3 ? ['square'] : []); if (I.exact && L.some(w => !near.includes(w)) || ['rectangle', 'rhombus', 'square'].some(w => !L.includes(w) && near.replace(/\(.*/, '').includes(w))) return null; test(X); push(`Every one here has 4 sides, so it is a ${o('quadrilateral')}. It has 2 pairs of parallel sides, so it is a ${o('parallelogram')}.`, {}, q => q.light(cards([0]))); end(`The names are ${L.map(a).join(', ')}.`, 'A shape can have more than one name.', `It has <b>${L.length} names</b>.`, { ans: [0], res: L.length > 3 ? `${L.length} names` : L.join(', ') }, q => q.ring(cards([0]))); return fin('Names', L.length > 3 ? `all ${L.length}` : L.join(', ')); }
      if ((z = new RegExp(`(?:all|a) ${WRD}s? (?:are|is) (not )?(?:an? )?(squares?|rectangles?|rhombus(?:es)?)`).exec(Q)) && !/because it has/.test(Q)) { const X = z[1], Y = one(z[3]), m = NAMES[X], yes = has(m, Y); if (yes == null) return null; const neg = !!z[2], who = /([a-z]+) says/.exec(Q), tru = yes !== neg, ANS = who && /why/.test(Q) ? null : tru ? 'True' : 'False'; if (ANS ? I.exact && V !== ANS : tru) return null; test(X); const need = Y === 'square' ? 'both' : Y === 'rectangle' ? '4 right angles' : '4 equal sides', wn = who ? cap(who[1]) : ''; end(ANS ? `A ${Y} needs ${need}. A ${X} ${yes ? 'has' : 'does not always have'} ${need === 'both' ? 'both' : need === '4 right angles' ? 'them' : 'them'}. ${a(ANS)}.` : `A ${Y} needs ${need}. A ${X} has them. So a ${X} is a ${Y}. ${a(wn + ' is wrong')}.`, yes ? `The ${X} is inside the ${need} circle.` : `The ${X} is not in ${need === 'both' ? 'the middle' : 'that circle'}.`, yes ? `A ${X} <b>is a ${Y}</b>.` : `A ${X} is <b>not always</b> a ${Y}.`, { ans: [0], res: ANS || `A ${X} is a ${Y}` }, q => q.ring(cards([0]))); return fin(ANS ? 'True or False' : 'Is it right?', ANS || 'No'); }
      if ((z = new RegExp(`a ${WRD} is a (rectangle|rhombus) because it has`).exec(Q))) { const X = z[1], Y = z[2], w = Y === 'rhombus' ? '4 equal sides' : '4 right angles'; if (I.exact && !near.includes(w) || !has(NAMES[X], Y)) return null; test(X); end(`A ${Y} is a shape in the ${w} circle. The ${X} is in it. It has ${a(w)}.`, `${cap(Y)} means ${w}.`, `It has <b>${w}</b>.`, { ans: [0], res: w }, q => q.ring(els(`[data-lab="${Y === 'rhombus' ? 1 : 0}"]`))); return fin('Because', w); }
      if (/regular/.test(Q)) { const X = I.exact && /^irregular/.test(near) && items.map(lc).find(w => w !== 'square'); if (!X) return null; const m = test(X, 1); if (m === 3) return null; end(`Regular means equal sides and equal angles. This shape is not in the middle. It is ${a('irregular')}.`, m === 1 ? 'The sides are not all equal.' : 'The angles are not all equal.', 'It is <b>irregular</b>.', { q: null, ans: [0], res: 'irregular' }, q => q.ring(cards([0]))); return fin('It is', 'irregular'); }
      const say = /(4 right angles|4 equal sides|no right angles)/.test(Q), rt = /4 right angles/.test(Q), nr = /no right angles/.test(Q), eq4 = /4 equal sides/.test(Q), ne = /not all equal/.test(Q); let X = say && (rt || nr) && (eq4 || ne) ? ['parallelogram', 'rectangle', 'rhombus', 'square'][(rt ? 1 : 0) | (eq4 ? 2 : 0)] : null; const inA = Object.keys(NAMES).filter(w => near.split(/\(|too/)[0].includes(w));
      if (/name (of|for) the shape|circle the name|best name|so it is a/.test(Q)) { if (X && I.exact && !inA.includes(X)) return null; if (!X && I.exact && inA.length === 1) X = inA[0]; if (!X) return null; const m = test(X, 1), F0 = /so it is a square/.test(Q); if (F0 && (V !== 'False' || m === 3)) return null; if (X === 'trapezoid' || X === 'kite') return null; const D0 = { q: null, ans: [0], res: F0 ? `False: it is a ${X}` : X }; end(`${m === 0 ? 'It has 2 pairs of parallel sides' : `It has ${m === 3 ? 'both' : m === 1 ? '4 right angles only' : '4 equal sides only'}`}. It is a ${a(X)}.${F0 ? ` So the answer is ${a('False')}.` : ''}`, m === 3 ? 'A square has both.' : m === 0 ? 'A parallelogram has 2 pairs of parallel sides.' : `A square needs both. This has only one.`, `It is a <b>${X}</b>.`, D0, q => q.ring(cards([0]))); const op = I.opts.find(z1 => lc(z1.t) === X); return fin(F0 ? 'True or False' : 'Name', F0 ? 'False' : op ? `${op.id}) ${X}` : X); }
      if (!/circle all the rectangles, rhombuses and squares/.test(Q)) return null;
    }
    if (/can the (\w+) stack/.test(Q)) { const X = /can the (\w+) stack/.exec(Q)[1], m = test(X); if (m == null || V && (V === 'Yes') !== !!(m & 2)) return null; const w = m & 2 ? 'Yes' : 'No'; end(`${a(w)}, the ${X} can${m & 2 ? '' : 'not'} stack.`, m & 2 ? 'It has flat faces.' : 'It has a curved surface. It rolls off.', `The ${X} <b>${m & 2 ? 'stacks' : 'rolls'}</b>.`, { ans: [0], res: `${w}, it ${m & 2 ? 'stacks' : 'rolls'}` }, q => q.ring(cards([0]))); return fin('Can it stack?', w); }

    /* numbers: the problem's own list; only the common numbers it asks for */
    /* the same bags, none left over: the greatest number in the middle */
    if (isNum && /greatest number of/.test(Q) && r.every(q => /^factor/.test(q))) {
      const [u, v] = r.map(q => TK.numsIn(q)[0]), al = [...Array(Math.max(u, v))].map((_, i) => i + 1), cf = al.filter(x => u % x === 0 && v % x === 0), G = cf[cf.length - 1], ws = [u, v].map(x => (new RegExp(`\\b${x} ([a-z]+)`).exec(Q) || [])[1]), bag = (/greatest number of (\w+)/.exec(Q) || [])[1]; if (!ws[0] || !ws[1] || I.exact && ![G, u / G, v / G].every(x => I.ans.includes(x))) return null;
      items = al.filter(x => u % x === 0 || v % x === 0).map(String); if (items.length > 14) return null; const W = mk(items), P = f => items.map((_, i) => i).filter(f), at = m => W.map(x => m.includes(x) ? x : -1), mid = P(i => W[i] === 3), top = items.indexOf(String(G)), B1 = bag.replace(/s$/, ''); cur = { k: 'v', rules: R, items, at: at([]) };
      push(`The number of ${bag} must share ${o(u + ' ' + ws[0])} and ${gr(v + ' ' + ws[1])} with none left over. So it is a factor of both.`, {}, q => { q.draw(els('ellipse'), { gap: 300 }); q.appear(cards(P(() => 1)), { gap: 110 }); });
      [1, 2].forEach(j => { const L = P(i => W[i] === j); if (L.length) push(`Factors of ${C[j - 1](String(j === 1 ? u : v))} only: ${L.map(i => items[i]).join(', ')}.`, { at: at(j === 1 ? [1] : [1, 2]), hi: L }, q => slide(q, L)); });
      push(`Factors of both: ${cf.map(y).join(', ')}. The greatest is ${y(String(G))}.`, { at: at([1, 2, 3]), hi: mid }, q => { slide(q, mid); q.ring(cards([top])); });
      end(`${a(`${G} ${bag}`)}. Each ${B1} has ${u} ÷ ${G} = ${a(`${u / G} ${ws[0]}`)} and ${v} ÷ ${G} = ${a(`${v / G} ${ws[1]}`)}.`, `${G} is the greatest common factor of ${u} and ${v}.`, `<b>${G}</b> is the <b>greatest common factor</b>.`, { ans: [top], res: `${G} ${bag}: ${u / G} ${ws[0]}, ${v / G} ${ws[1]} each` }, q => q.ring(cards([top]))); return fin('Greatest', `${G} ${bag}`);
    }
    if (isNum) {
      const li = /:\s*((?:\d+, ?){3,}\d+)/.exec(T); if (li) items = li[1].split(/, ?/); const both = x => r.every(q => keeps(q, x)); let seg = null;
      if (I.exact) { const c = /(?:common|both):\s*([^.;·]*)/i.exec(Ax); seg = TK.numsIn((c ? c[1] : Ax.replace(/\(.*?\)/g, '').replace(/first:.*/i, ''))).map(String); }
      const lim = { two: 2, three: 3, four: 4, five: 5 }[(/first (two|three|four|five) common/.exec(Q) || [])[1]], cm = items.filter(both);
      if (/all multiples of \d+ are multiples/.test(Q)) { if (V !== 'False') return null; } else if (seg) { if (!seg.length || !seg.every(both)) return null; items = [...new Set(items.filter(x => !both(x) || seg.includes(x)).concat(seg))]; } else if (lim) items = items.filter(x => !both(x) || cm.indexOf(x) < lim); if (/even/.test(r.join())) return null; items = [...new Set(items)].sort((p, q) => p - q); if (items.length > 14) items = items.filter((x, i) => both(x) || i < 13); if (T && !/common|both|multiples|venn|divisible by/.test(Q)) return null;
    } else if (/venn/.test(Q)) return null;
    let W = mk(items); if (quad) W = mk(items, 'q'); if (W.some(m => m == null)) return null;
    if (quad) { const ks = [...new Set(items.map(lc))]; items = ks; W = mk(items, 'q'); }
    const pick = f => items.map((_, i) => i).filter(f), only = j => pick(i => W[i] === 1 << j), mid = pick(i => W[i] === F), none = pick(i => W[i] === 0), over = pick(i => pop(W[i]) > 1), nmI = L => nm(L.map(i => items[i])), hoop = !isNum && !quad && !over.length && !/roll|stack/.test(r.join()), grid = s0.grid && !quad && n === 2; if (n === 3 && !hoop) return null;
    const odd = /does not belong/.test(Q), way = /way to sort|circle the rule/.test(Q), kinds = r.map(KIND), tell = (L, t) => `${cap(nmI(L).join(', '))} ${t}`;
    // which answer does the question want?  null: this set-up does not answer it
    let last = null; const where = j => hoop ? `the ${C[j](R[j].replace(/^has /, ''))} hoop` : `the ${['orange', 'green', 'purple'][j]} part`;
    if (isNum && mid.length + 0 >= 0) {
      const M = nmI(mid), ty = /^multiple/.test(r[0]) ? 'multiple' : 'factor', cmn = `common ${ty}${M.length > 1 ? 's' : ''}`;
      if (/all multiples of \d+ are multiples/.test(Q)) { const c = only(0); if (!c.length) return null; const x = items[c[c.length - 1]]; last = { l: 'True or False', v: 'False', say: `${x} is a ${r[0]}, but not a ${r[1]}. So the answer is ${a('False')}.`, why: 'One number that breaks the rule is enough.', echo: `<b>${x}</b> breaks the rule.`, ans: [c[c.length - 1]], res: `False: ${x} breaks the rule` }; }
      else if (!mid.length) return null;
      else if (/circle a common/.test(Q)) { const t = T.replace(/.*?circle a common[^.]*\./i, ''), P0 = M.filter(x => t.includes(x)); if (P0.length !== 1) return null; last = { l: 'Common ' + ty, v: P0[0], say: `${list(M)} are in both. We can choose from the numbers on the page. Circle ${a(P0[0])}.`, why: `${P0[0]} is a ${r[0]} and a ${r[1]}.`, echo: `<b>${P0[0]}</b> is in both.`, ans: [items.indexOf(P0[0])], res: P0[0] }; }
      else { const op = I.opts.length ? I.opts.filter(z => M.includes(lc(z.t))).map(z => z.id + ')') : [], big = /greatest/.test(near) && /factor/.test(ty) && I.how.length && !T; void big; last = { l: op.length ? 'Circle' : 'In both', v: op.length ? op.join(' ') : M.join(', '), say: `${M.length > 5 ? `<b>${M.join(', ')}</b>` : M.map(a).join(', ')} ${M.length > 1 ? 'are' : 'is'} in both. ${M.length > 1 ? 'They go' : 'It goes'} in the middle.${op.length ? ` Circle ${op.join(' and ')}` : ''}`.replace(/([^.])$/, '$1.'), why: `${M.length > 1 ? 'They are' : 'It is a'} ${cmn}.`, echo: `<b>${M.slice(0, 5).join(', ')}</b>: ${cmn}.`, ans: mid, res: `Both: ${M.join(', ')}`, mv: mid }; }
    } else if (quad) { const L = pick(i => W[i] > 0); last = { l: 'Circle', v: `${L.length} kinds`, say: `Circle every shape that is inside: ${nmI(L).map(a).join(', ')}.`, why: '4 right angles or 4 equal sides.', echo: `Look at <b>angles</b> and <b>sides</b>.`, ans: L, res: list(nmI(L)) }; }
    else if (/roll|stack/.test(r.join())) {
      const ro = /shapes that roll|will roll|ball game/.test(Q), to = /tower|that stack/.test(Q), mt = /match each shape to roll or stack/.test(Q); if (!ro && !to && !mt) return null; const L = ro ? pick(i => W[i] & 1) : to ? pick(i => W[i] & 2) : pick(() => 1); if (!L.length || I.exact && !nmI(L).every(w => near.includes(w.replace('rectangular prism', 'cuboid')) || near.includes(w))) return null; const w = list(nmI(L));
      last = mt ? { l: 'Match', v: 'done', say: `Rolls: ${nmI(only(0).concat(mid)).map(a).join(', ')}. Stacks: ${nmI(only(1).concat(mid)).map(a).join(', ')}.`, why: 'Curved surfaces roll. Flat faces stack.', echo: '<b>Curved</b> rolls. <b>Flat</b> stacks.', ans: [], res: 'All matched' } : { l: ro ? 'Rolls' : 'Stacks', v: w, say: `We need a shape that ${ro ? 'rolls' : 'stacks'}. Choose ${L.length > 1 && !ro ? 'from ' : ''}${nmI(L).map(x => 'the ' + a(x)).join(' and ')}.`, why: ro ? 'A curved surface rolls.' : 'Flat faces stack.', echo: `${cap(the(L.map(i => items[i])))} <b>${(ro ? 'roll' : 'stack') + (L.length > 1 ? '' : 's')}</b>.`, ans: L, res: `${ro ? 'Rolls' : 'Stacks'}: ${w}` };
    } else if (way && grid) { const w = (/^(color|size|kind|shape)/.exec(near) || /\b(color|size|kind)\b/.exec(near) || [])[1], j = kinds.indexOf(w); if (j < 0) return null; const e = w === 'size' ? 'big and small' : `${lc(R[j])} and not ${lc(R[j])}`; last = { l: 'Sort by', v: w, say: `Look at the ${C[j](j ? 'top' : 'side')} labels: ${e}. That is sorting by ${a(w)}.`, why: `Each group has the same ${w}.`, echo: `We can sort by <b>${w}</b>.`, ans: [], res: 'Sort by ' + w, lab: j }; }
    else if (odd && hoop) { const e = only(0)[0]; if (e == null) return null; last = { l: 'Odd one', v: 'any one', say: `Each hoop has only 1 shape. So ${a('any one')} can be the odd one out.`, why: 'Each one is different in its own way.', echo: `The ${items[e]} is the <b>only ${/corner|side/.test(r[0]) ? 'one with ' + r[0].replace('has ', '') : r[0] + ' one'}</b>.`, ans: [e], res: 'Any one, with a reason' }; }
    else if (/find a set/.test(Q) && hoop) { const L = R.map((_, j) => only(j)[0]); if (L.some(i => i == null)) return null; last = { l: 'Set', v: list(R), say: `Take 1 from each hoop: ${R.map(a).join(', ')}. That is a set.`, why: 'The set has one of each color.', echo: `<b>${cap(R.join(', '))}</b>. That is our set.`, ans: L, res: 'Set: ' + R.join(', ') }; }
    else if (hoop && n === 2) { const one1 = /things that are (circles|triangles)/.exec(Q); if (one1) { const j = r.indexOf(one1[1].replace(/s$/, '')), L = only(j); if (j < 0 || !L.length || I.exact && !nmI(L).every(w => near.includes(w))) return null; last = { l: cap(one1[1]), v: list(nmI(L)), say: `Circle the ones in the ${R[j]} hoop: ${nmI(L).map(a).join(', ')}.`, why: `They have the shape of a ${R[j]}.`, echo: `<b>${cap(the(L.map(i => items[i])))}</b> are ${one1[1]}.`, ans: L, res: `${cap(one1[1])}: ${list(nmI(L))}` }; }
      else { if (I.exact && items.some(w => !near.includes(w.replace(/leaf|stone/, x => x.slice(0, 3))) )) return null; const L = [0, 1].map(j => nmI(only(j))); if (L.some(x => !x.length)) return null; last = { l: 'Sorted', v: 'all', say: `${cap(R[0])}: ${L[0].map(a).join(', ')}. ${cap(R[1])}: ${L[1].map(a).join(', ')}.`, why: 'Each hoop has one rule.', echo: `${cap(R[0])}: <b>${list(L[0])}</b>. / ${cap(R[1])}: <b>${list(L[1])}</b>.`, ans: [], res: 'All sorted' }; } }
    if (!last) return null;

    cur = { k: grid ? 'g' : hoop ? 'h' : 'v', rules: R, items, at: items.map(() => -1), none: none.length ? 1 : 0 }; const at = cur.at.slice(), AR0 = 'Look at each ' + (isNum ? 'number' : 'one');
    push(`Read the ${grid ? 'labels' : hoop ? 'hoops' : '2 circles'}: ${R.map((q, j) => C[j](q)).join(n === 2 ? ' and ' : ', ')}. ${AR0}.`, {}, q => { if (!grid) q.draw(els('ellipse'), { gap: 300 }); q.appear(cards(pick(() => 1)), { gap: 130 }); });
    const go = (L, say) => { L.forEach(i => { at[i] = W[i]; }); push(say, { at: at.slice(), hi: L }, q => slide(q, L)); }, many = L => L.length > 1;
    const groups = []; for (let j = 0; j < n; j++) if (only(j).length) groups.push([only(j), j]);
    if (grid) { [[1, 3], [0, 2]].forEach(ms => { const L = pick(i => ms.includes(W[i])); if (L.length) go(L, `${ms[0] ? `Which ${pred(R[0], true).replace(/^are (.*)/, (q, w) => 'are ' + o(w))}?` : `The others ${pred(R[0], true).replace(/^are/, 'are not')}.`} Now ask: ${lc(R[1])} or not? Put ${many(L) ? 'them' : 'it'} in the ${ms[0] ? 'top' : 'bottom'} row.`); }); }
    else { groups.forEach(([L, j]) => go(L, `${tell(L, `${pred(R[j], many(L) || /^\d+ /.test(nmI(L)[0]))}${isNum || /roll|stack/.test(r.join()) || quad ? ' only' : ''}`)}. ${many(L) ? 'They go' : 'It goes'} in ${where(j)}.`)); if (none.length && st.length < 5) go(none, `${cap(nmI(none).join(', '))}: ${n === 2 ? 'no to both rules' : 'no to every rule'}. ${many(none) ? 'They stay' : 'It stays'} outside.`); if (!last.mv && mid.length) go(mid, `${tell(mid, `${many(mid) ? 'are' : 'is'} in both`)}. ${many(mid) ? 'They go' : 'It goes'} in the middle.`); }
    if (last.mv) last.mv.forEach(i => { at[i] = W[i]; }); end(last.say, last.why, last.echo, { at: at.slice(), ans: last.ans, res: last.res }, q => { if (last.mv) slide(q, last.mv); q.ring(last.lab != null ? els(`[data-lab="${last.lab}"]`) : cards(last.ans)); });
    return fin(last.l, last.v);
  }

  /* ---------------- the tool */
  const def = {
    key: 'sortcircles', title: 'Sort circles', icon: '⭕', place: 'tab', kit: 'Cards', headH: 0, fluid: 'both', winId: 'p-sortc', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.62, 880),
    init(cfg) {
      let c = cfg || {};
      try { const el = TK.probEl && TK.probEl(), an = el && (el.querySelector('.answer') || (el.matches && el.matches('.answer') ? el : null));
        const c2 = an && def.fromProb(c, { ans: TK.numsIn(TK.textOf(an, true).replace(/^\s*Answer\s*:?/i, '')) }); if (c2) c = c2; } catch (e) { /* the set-up as written */ }
      return parse(c);
    },
    // the problem's own answers join the cards when the set-up missed them (common multiples of 5 and 6: 30 and 60, the
    // set-up's list stops at 42): only numbers that keep every rule, and only when every rule is about numbers
    fromProb(c, P) {
      const R = (c.rules || []).map(lc); if (!R.length || !R.every(r => /^(multiple|factor) of \d+$/.test(r)) || !Array.isArray(c.items)) return null;
      const have = c.items.map(String), add = [];
      [].concat(P && P.ans || []).forEach(a => String(a).replace(/(\d),(\d{3})/g, '$1$2').split(/[^\d]+/).forEach(x => { if (x && !have.includes(x) && !add.includes(x) && R.every(r => keeps(r, x))) add.push(x); }));
      if (!add.length || have.length + add.length > 16) return null;
      return Object.assign({}, c, { items: have.concat(add).sort((a, b) => a - b) });
    },
    fix(ctx) { ctx.s.rev = ctx.s.rev || {}; ctx.s.lit = ctx.s.lit || []; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    read(ctx) {
      return [];
    },
    controls(ctx) {
      const s = ctx.s;
      return [{ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const z = JSON.parse(ctx.start || 'null') || def.init(ctx.cfg || {}); Object.keys(z).forEach(k => { if (k !== 'ink') s[k] = z[k]; }); s.all = false; } }];
    },
    shows(ctx) { const s = ctx.s; return s.items.concat(s.rules); },
    steps(ctx) { const p = def.demo(ctx); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx, P) { const s0 = JSON.parse(ctx.start || 'null'); return !s0 ? null : SM && P ? SM.demo(ctx, planOf(s0, SM.info(P))) : plan(s0); },
    answer(ctx, on) { const s = ctx.s; if (!known(s)) return; s.all = !!on; },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const s = ctx.s, G = geo(s), n = s.rules.length, F = full(s), sel = s.sel;
      const where = s.all ? s.want.slice() : s.at, P = places(s, G, where);
      let g = '';
      if (s.grid) {
        const head = (x, y, w, h, t, c) => `<rect x="${x + 3}" y="${y + 3}" width="${w - 6}" height="${h - 6}" rx="12" fill="${c ? c.f : '#eef1f5'}" stroke="${c ? c.s : '#b9c2cc'}" stroke-width="2.5"/>` +
          `<text x="${x + w / 2}" y="${y + h / 2 + 9}" text-anchor="middle" font-size="${Math.min(26, (w - 16) / (String(t).length * 0.55))}" font-weight="800" fill="${c ? c.t : INK}">${esc(t)}</text>`;
        const cols = n === 2 ? [s.rules[1], 'not ' + s.rules[1]] : [s.rules[0], 'not ' + s.rules[0]];
        cols.forEach((t, c) => { g += head(14 + G.hw + c * G.cw, G.top, G.cw, G.hh, t, c === 0 ? RC[n === 2 ? 1 : 0] : null); });
        if (n === 2) [s.rules[0], 'not ' + s.rules[0]].forEach((t, r) => { g += head(14, G.top + G.hh + r * G.ch, G.hw - 6, G.ch, t, r === 0 ? RC[0] : null); });
        for (let m = 0; m <= F; m++) { const [x, y, w, h] = G.box(m), hot = sel >= 0;
          g += `<g data-rg="${m}"><rect x="${x + 3}" y="${y + 3}" width="${w - 6}" height="${h - 6}" rx="14" fill="${m === F && (s.fin || s.all) ? '#eaf1fc' : hot ? '#f3f8ff' : '#fafbfc'}" stroke="${m === F && (s.fin || s.all) ? BLUE : hot ? BLUE : '#b9c2cc'}" stroke-width="${m === F && (s.fin || s.all) ? 4 : 2.5}"${m === F && (s.fin || s.all) ? '' : ' stroke-dasharray="9 7"'}/></g>`; }
      } else {
        const fr = G.fr;
        g += `<g data-rg="0"><rect x="${fr[0]}" y="${fr[1]}" width="${fr[2]}" height="${fr[3]}" rx="18" fill="${sel >= 0 ? '#f7faff' : '#fff'}" stroke="${sel >= 0 ? BLUE : '#c3cad3'}" stroke-width="2.5"/></g>`;
        if (where.some(m => m === 0) || s.want.some(m => m === 0)) g += `<text x="${fr[0] + fr[2] - 16}" y="${fr[1] + fr[3] - 14}" text-anchor="end" font-size="18" font-weight="700" fill="${GREY}">neither</text>`;
        G.C.forEach((c, k) => { g += `<circle cx="${c[0]}" cy="${c[1]}" r="${G.r}" fill="${RC[k].f}" stroke="${RC[k].s}" stroke-width="4.5" pointer-events="none"/>`; });
        if (n >= 2 && (s.fin || s.all)) {       // the middle shaded blue when the answer shows
          const [a, b] = G.C, d = Math.hypot(b[0] - a[0], b[1] - a[1]), h = Math.sqrt(G.r * G.r - d * d / 4), mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, ux = (b[1] - a[1]) / d, uy = -(b[0] - a[0]) / d;
          if (n === 2) g += `<path d="M${mx + ux * h} ${my + uy * h} A${G.r} ${G.r} 0 0 1 ${mx - ux * h} ${my - uy * h} A${G.r} ${G.r} 0 0 1 ${mx + ux * h} ${my + uy * h}Z" fill="rgba(24,87,184,.16)" pointer-events="none"/>`;
        }
        // labels above (the third circle's below)
        G.C.forEach((c, k) => { const y = k === 2 ? c[1] + G.r + 30 : c[1] - G.r - 12, x = n === 2 ? c[0] + (k === 0 ? -30 : 30) : c[0] + (k === 0 ? -40 : k === 1 ? 40 : 0);
          g += `<text x="${x}" y="${y}" text-anchor="middle" font-size="24" font-weight="800" fill="${RC[k].t}" pointer-events="none">${esc(s.rules[k])}</text>`; });
        if (n >= 2 && (s.fin || s.all)) { const q = n === 2 ? [G.MW / 2, G.C[0][1] + G.r + 28] : [G.MW / 2, 288]; g += `<text x="${q[0]}" y="${q[1]}" text-anchor="middle" font-size="18" font-weight="800" fill="${BLUE}" pointer-events="none">${n === 2 ? 'both' : 'all 3'}</text>`; }
        // tap targets: one small invisible square per spot of the drawing (a tap anywhere picks the region under it)
        for (let y = G.fr[1]; y < G.fr[1] + G.fr[3]; y += 24) for (let x = G.fr[0]; x < G.fr[0] + G.fr[2]; x += 24) { const m = G.at([x + 12, y + 12]); if (m != null && m !== 0) g += `<rect data-rg="${m}" x="${x}" y="${y}" width="24" height="24" fill="transparent"/>`; }
      }
      // the tray
      const [tx, ty, tw, th] = G.tray, noTray = !where.some(m => m == null || m < 0) && (s.fin || s.all), VW = noTray ? G.MW + 4 : W;
      if (!noTray) g += `<g data-rg="-1"><rect x="${tx}" y="${ty}" width="${tw}" height="${th}" rx="14" fill="#f1f3f6"/></g>`;
      if (!noTray && !where.some(m => m == null || m < 0)) g += `<text x="${tx + tw / 2}" y="${ty + th / 2}" text-anchor="middle" font-size="20" fill="${GREY}">all sorted</text>`;
      s.items.forEach((t, i) => {
        const [x, y, w, h] = P[i], m = where[i], ans = (s.fin || s.all) && m === F && s.want[i] === F, lit = s.lit.includes(i);
        const fill = ans ? '#e6eef9' : lit ? '#fde68a' : m > 0 && !s.grid && (m & (m - 1)) === 0 ? RC[Math.log2(m)].f.replace(/[\d.]+\)$/, '1)') : '#fff';
        const st = sel === i ? BLUE : ans ? BLUE : lit ? '#d4a514' : m > 0 && !s.grid && (m & (m - 1)) === 0 ? RC[Math.log2(m)].s : '#9aa3ad';
        const fs = Math.min(ans ? 28 : 24, (w - 10) / (String(t).length * 0.56));
        g += `<g data-c="${i}"><rect x="${x - 3}" y="${y - 3}" width="${w + 6}" height="${h + 6}" fill="transparent"/><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="11" fill="${fill}" stroke="${st}" stroke-width="${sel === i ? 5 : ans ? 3.5 : 2.5}"/>` +
          `<text x="${x + w / 2}" y="${y + h / 2 + fs * 0.36}" text-anchor="middle" font-size="${fs}" font-weight="800" fill="${ans ? BLUE : INK}" pointer-events="none">${esc(t)}</text></g>`;
      });
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${VW} ${G.H}" xmlns="${NS}" role="img" aria-label="Sort circles">${g}</svg>`;
      size(ctx, VW, G.H);
    },
    parts: '[data-c]',
    partLabel: (ctx, el) => 'Card ' + ctx.s.items[+el.dataset.c],
    // put card i in region m: a card that does not belong goes back with a question
    put(ctx, i, m) {
      const s = ctx.s, w = s.want[i];
      if (w != null && m !== w) {
        // ask about a rule the card was put in but does not keep first ("Is 35 a multiple of 6?"), then a rule it missed
        let k = s.rules.findIndex((r, j) => (m & 1 << j) && !(w & 1 << j)); if (k < 0) k = s.rules.findIndex((r, j) => !!(m & 1 << j) !== !!(w & 1 << j));
        const pr = pred(s.rules[k], false), it = s.items[i];
        ctx.toast(/^is /.test(pr) ? `Is ${it} ${pr.slice(3)}?` : /^has /.test(pr) ? `Does ${it} have ${pr.slice(4)}?` : `Does ${it} ${pr.replace(/s$/, '')}?`);
        s.sel = -1; return ctx.draw();
      }
      return ctx.act(() => { s.at[i] = m; s.sel = -1; s.lit = []; });
    },
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, c = el.closest && el.closest('[data-c]'), r = el.closest && el.closest('[data-rg]');
      if (c) { const i = +c.dataset.c; if (s.at[i] >= 0 && !s.all) return ctx.act(() => { s.at[i] = -1; s.sel = -1; }); s.sel = s.sel === i ? -1 : i; return ctx.draw(); }
      if (r) { if (s.sel < 0) return +r.dataset.rg < 0 ? null : ctx.toast('Tap a card first, then its place'); if (+r.dataset.rg < 0) return ctx.act(() => { s.at[s.sel] = -1; s.sel = -1; }); return def.put(ctx, s.sel, +r.dataset.rg); }
    },
    mount(ctx) {
      if (!window.AwsajW1 || !window.AwsajW1.gestures) return;
      window.AwsajW1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-c]'); return c && !ctx.s.all ? { i: +c.dataset.c } : null; },
        over: (ref, p) => { const s = ctx.s, m = geo(s).at(p); return { text: m == null ? '' : m < 0 ? 'Back to the tray' : m === 0 && !s.grid ? 'neither' : rname(s, m), go: m != null }; },
        drop: (ref, p) => { const s = ctx.s, m = geo(s).at(p); if (m == null || m < 0) { if (s.at[ref.i] >= 0) return ctx.act(() => { s.at[ref.i] = -1; }); return ctx.draw(); } def.put(ctx, ref.i, m); },
        noRing: () => true,
      });
    },
    summary: ctx => { const s = ctx.s; return { rules: s.rules, at: s.at, want: s.want, done: known(s) && s.at.every((a, i) => a === s.want[i]) }; },
    help: [{ demo: 'tap', say: 'Drag a card to its place. Or tap a card, then tap the place.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['For each card ask two yes / no questions, one for each rule ("Is it a multiple of 5? Is it a multiple of 6?").', 'The middle (or the top left box) is for cards that say yes to both.', 'A card that says no to both goes outside the circles.'],
    coach: [HELPBTN],
    keeps, parse, geo, plan,
  };
  if (window.AwsajShapeShow && AwsajShapeShow.hook) AwsajShapeShow.hook(def);      // a set-up with task: the slide's own picture (tk/shapes2d.js)
/*TRY*/
  /* ---------------- Try it, one step at a time (AwsajDataTap, tk/tally.js): tap the ones that go in a circle. Dragging cards stays for a problem with no steps. */
  if (window.AwsajDataTap) window.AwsajDataTap.tool(def, c => {
    const AT = window.AwsajDataTap, { D, P, say, i, n } = c, A = D.at, B = P.at || [], m = /^(?:Now )?[Ff]ind ([^:]*): (.*)\.$/.exec(say);
    const H = w => c.all[0].split(/(?<=\.) /).find(z => z.toLowerCase().startsWith(w.toLowerCase())) || 'Find the ones that do not fit.';
    if (A && m) {
      const nw = A.map((_, j) => j).filter(j => A[j] >= 0 && !(B[j] >= 0)), left = A.map((_, j) => j).filter(j => !(B[j] >= 0)), w = AT.esc(m[1]);
      if (!nw.length) return null; if (nw.length === left.length && left.length < 2) return false;
      return { ask: `Which ${nw.length > 1 ? 'ones are' : 'one is'} ${w}? Tap ${nw.length > 1 ? 'them' : 'it'}.`, cand: left.map(j => ({ id: j, q: `[data-k="${j}"]` })), ans: nw, hint: H(m[1]), dm: Object.assign({}, P, { hi: [], ans: [] }), alt: `How many are ${w}? [[${nw.length}]]` };
    }
    if (D.it && P.it && m) {
      const old = z => P.it.find(q => q.id === z.id), nw = D.it.filter(z => { const q = old(z); return q && (q.x !== z.x || q.y !== z.y); }).map(z => z.id), done = P.it.filter(q => c.Ds.slice(0, i).some((E, k) => k && E.it && c.Ds[k - 1].it && E.it.some(z => z.id === q.id && c.Ds[k - 1].it.some(y => y.id === z.id && (y.x !== z.x || y.y !== z.y))))).map(q => q.id), left = P.it.filter(q => !done.includes(q.id)), w = AT.esc(m[1]);
      if (!nw.length) return null; if (nw.length === left.length && left.length < 2) return false;
      return { ask: `Which ${nw.length > 1 ? 'ones are' : 'one is'} ${w}? Tap ${nw.length > 1 ? 'them' : 'it'}.`, cand: left.map(q => ({ id: q.id, r: [q.x - q.R - 6, q.y - q.R - 28, 2 * q.R + 12, 2 * q.R + 34] })), ans: nw, hint: H(m[1]), alt: `How many are ${w}? [[${nw.length}]]` };
    }
    if (i === n - 1 && c.m && /^(Circle |Horizontal: )/.test(say)) return false;
    const q = AT.count(c.html) || AT.words(c.html); return q ? { ask: q } : null;
  });
/*END TRY*/
  TK.define(def);
  const open = c => TK.open('sortcircles', c);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { sortcircles: ['⭕ Sort circles', open] });
})();
