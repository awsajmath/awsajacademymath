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
  const STACKS = { cube: 1, cuboid: 1, 'rectangular prism': 1, box: 1, cylinder: 1, can: 1, sphere: 0, ball: 0 };     // cone, pyramid: no fixed answer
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
    const items = (Array.isArray(cfg.items) ? cfg.items : []).slice(0, 16).map(x => String(x).replace(/\bcuboid\b/gi, 'rectangular prism'));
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

  /* ---------------- the tool */
  const def = {
    key: 'sortcircles', title: 'Sort circles', icon: '⭕', place: 'tab', kit: 'Cards', headH: 0, winId: 'p-sortc', ctrlAt: 'under',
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
    demo(ctx) { const s0 = JSON.parse(ctx.start || 'null'); return s0 ? plan(s0) : null; },
    answer(ctx, on) { const s = ctx.s; if (!known(s)) return; s.all = !!on; },
    draw(ctx) {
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
  TK.define(def);
  const open = c => TK.open('sortcircles', c);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { sortcircles: ['⭕ Sort circles', open] });
})();
