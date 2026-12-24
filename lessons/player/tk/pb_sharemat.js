/* Kit tool: sharemat (Share and group: deal one by one, planned tool batch B). One tool for PK-3. Set-up keys:
     total (alias n; "?" = find the whole: the pile is a bag, deal from it and count), groups (plates, share and fair
     modes), each (alias size; group mode), mode ("share", the default; "group" or "groups"; "fair"), pairs (true: each
     share in one row, so the rows can be matched in pairs), start ([6, 4]: an uneven share to make fair), item (alias kind:
     "counter", the default; "sweet" is a counter; a picture kind such as "apple"), plate ("plate", "child", "box", "hoop"),
     answer, label.
   The lessons use { total, groups, mode: "share" } (+ answer, pairs, item, plate), { total, each, mode: "group" },
   { total, mode: "fair", pairs } (2 plates) and { mode: "fair", start, total, groups, item }; total 0 to 60 or "?",
   groups 1 to 37. Up to 100 objects and 40 plates.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Taps act at once: tap the pile (or the bag) = deal one to the
   next plate (group: make a group; fair: is it fair?); tap a plate = put one there; tap an object in the pile = deal it,
   on a plate = put it back in the pile; tap "+ New group" = make a group. Drag an object to a plate, a hoop or back to the
   pile; group: ring some = make them a group. The numbers ("12 to share, 4 plates") are written over the pile; the share
   ("Each", "Groups", "Total") is the "?" reading. Under the picture: share: Deal one, One to each; group: Make a group,
   Make all the groups; fair: Is it fair?, Even them out. Behind the gear: Mode (Share, Group, Fair), Total − / +,
   Plates (or In each group) − / +, Deal them all, Put them all back. Show steps: one round lit a step (or one group, or
   one move) with the count so far; the last step gives the share. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PB = window.AwsajPB; if (!TK || !W1 || !W2 || !PB) return;
  const { esc, clamp, int, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  const W0 = 1100, MAXT = 100, MAXG = 40;
  const PLN = { plate: ['plate', 'plates', 'Plates'], child: ['child', 'children', 'Children'], box: ['box', 'boxes', 'Boxes'], hoop: ['hoop', 'hoops', 'Hoops'] };
  const at = (s, c) => s.it.filter(x => x.loc === c);
  const pileN = s => at(s, -1).length;
  const nC = s => s.mode === 'group' ? s.hoops : s.G;
  const counts = s => Array.from({ length: nC(s) }, (_, i) => at(s, i).length);
  const onPlates = s => s.it.filter(x => x.loc >= 0).length;
  const gNum = () => W2.gradeNum(TK.util.grade());
  // are all m things, in rows of per, inside the oval plate (pw wide, ph + 8 high)?
  function inOval(m, per, z, pad, pw, ph) {
    const R = z * .42, rx = pw / 2 - R, ry = ph / 2 + 4 - R;
    for (let i = 0; i < m; i++) { const x = (i % per - (per - 1) / 2) * (z + 6), y = pad / 2 + z / 2 + Math.floor(i / per) * (z + 6) - ph / 2; if ((x / rx) ** 2 + (y / ry) ** 2 > 1) return false; }
    return true;
  }
  // the drawing is W wide: 1100, or narrower when that draws it bigger in its room (fluid 'both', chosen in draw)
  function geo(s) {
    const W = s._w || W0, pl = s._pl, kid = s.plate === 'child' ? 26 : 0;
    const pn = s.mode === 'build' ? 0 : pileN(s), pz = pn <= 12 ? 64 : pn <= 20 ? 52 : pn <= 50 ? 40 : 30, pcols = Math.floor((W - 60) / (pz + 8)), prow = Math.max(1, Math.ceil(pn / pcols));
    const pileH = pl && !pn ? 6 + kid : s.mode === 'build' ? 170 : !pn && s.mode === 'fair' ? 90 : Math.max(120, prow * (pz + 8) + 64);
    const n = nC(s) + (s.mode === 'group' && !pl ? 1 : 0), rowsMode = s.pairs || s.mode === 'fair' && s.G <= 4;
    const c0 = rowsMode ? 1 : n <= 4 ? Math.max(1, n) : n <= 6 ? 3 : n <= 12 ? 4 : n <= 24 ? 6 : 8, cols = s._cols ? clamp(s._cols, 1, c0) : c0, rows = Math.ceil(n / cols);
    const m = Math.max(1, ...counts(s), s.mode === 'group' ? s.E : Math.ceil((s.mode === 'build' ? 5 * s.G : s.T) / Math.max(1, s.G)));
    const pw = (W - 40) / cols - 20;
    let z, per, ph, pad = 40;
    if (rowsMode) { per = Math.max(1, m); z = clamp((pw - 150) / per - 6, 18, 80); ph = z + (pl ? 24 : 40); }
    else { per = Math.min(5, m); const r = Math.ceil(m / per); z = clamp(Math.min((pw - 30) / per - 6, 72), 16, 72); ph = Math.max(r * (z + 6) + pad, 70);
      // an oval plate is narrow at its top and bottom: a taller plate, then smaller things, until the corner ones are on it
      if (s.plate !== 'box') while (!inOval(m, per, z, pad, pw, ph) && z > 16) { if (pad < 76) pad += 6; else z = Math.max(16, z - 2); ph = Math.max(r * (z + 6) + pad, 70); }
    }
    const lab = pl && rowsMode ? 6 : 36, cells = []; let y = pileH + 14;
    for (let i = 0; i < n; i++) { const c = i % cols, r = Math.floor(i / cols); cells.push({ x: 20 + c * (pw + 20) + 10, y: y + r * (ph + lab + 8 + kid), w: pw, h: ph }); }
    const H = y + rows * (ph + lab + 8 + kid) + 4;
    return { pz, pcols, pileH, cells, z, per, pad, rowsMode, H };
  }
  function posOf(s, Gm) {
    const pos = {};
    at(s, -1).forEach((x, i) => { pos[x.id] = { x: 30 + (i % Gm.pcols) * (Gm.pz + 8) + Gm.pz / 2, y: 60 + Math.floor(i / Gm.pcols) * (Gm.pz + 8) + Gm.pz / 2, z: Gm.pz }; });
    for (let c = 0; c < nC(s); c++) {
      const cell = Gm.cells[c], xs = at(s, c), x0 = cell.x + (Gm.rowsMode ? 120 : (cell.w - Math.min(Gm.per, Math.max(xs.length, 1)) * (Gm.z + 6)) / 2) + Gm.z / 2 + 3;
      xs.forEach((x, i) => { const col = Gm.rowsMode ? i : i % Gm.per, row = Gm.rowsMode ? 0 : Math.floor(i / Gm.per); pos[x.id] = { x: x0 + col * (Gm.z + 6), y: cell.y + (s._pl && Gm.rowsMode ? 12 : Gm.pad / 2) + Gm.z / 2 + row * (Gm.z + 6), z: Gm.z }; });
    }
    return pos;
  }
  /* ---------------- Show me (22 Dec): the problem's own things go from the pile: share one at a time, make groups, make pairs
     (odd or even), count each group (equal or not). The moves: AwsajMotion.seq, from where each thing was the step before */
  const sp = (k, x) => `<span class="dm-${k}">${x}</span>`, bb = x => `<b>${x}</b>`, small = h => `<span style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap;font-size:.8em">${h}</span>`;
  const ONE = { children: 'child', cookies: 'cookie', cherries: 'cherry', sheep: 'sheep', candies: 'candy', riyals: 'riyal', slices: 'slice', dates: 'date', cakes: 'cake', 'apple halves': 'half' };
  const MANY = { child: 'children', sheep: 'sheep', strawberry: 'strawberries', cherry: 'cherries', candy: 'candies', half: 'halves' };
  function nameOf(cfg) { const k = String(cfg.item || cfg.kind || 'counter').toLowerCase().replace(/^red cubes$/, 'red cube').replace(/^ten rods$|^ten$/, 'ten').replace(/^flat$|^hundreds$/, 'hundred').replace(/^thousands$/, 'thousand').replace(/^sweets?$/, 'counter'), one = ONE[k] || (/s$/.test(k) ? k.slice(0, -1) : k); return [one, MANY[one] || one + 's']; }
  const pick = at => { const m = String(at || '').trim().match(/^(yes|no|true|false)\b/i); return m ? m[1].toLowerCase() : null; };
  function demoSM(ctx, P) { const p = demoSM0(ctx, P); return p || !window.AwsajArr || !ctx.start || def.redirect(ctx.cfg || {}, P) ? p : window.AwsajArr.more(P, { look: 'plates', G: JSON.parse(ctx.start).G }); }
  // Try it: the student's own taps on the tool's plates or its box (tap below); S.T.m: what has the blue dashes
  const HAND = (m, ask, check, k) => ({ move: true, ask, start: S => { S.T0 = m; S.Tk = k; }, check });
  function demoSM0(ctx, P) {
    if (!ctx.start || def.redirect(ctx.cfg || {}, P)) return null; const cfg = ctx.cfg || {}, S0 = JSON.parse(ctx.start), ARR = window.AwsajArr, W = ARR ? ARR.words(P || {}) : { t: '', at: '' }, t = W.t, E = TK.EQ, V = ARR ? ARR.vals(P || {}) : [];
    const [one, many] = nameOf(cfg), nm = n => `${n} ${n === 1 ? one : many}`, PL = PLN[S0.plate], pl = n => `${n} ${S0.mode === 'share' || S0.mode === 'fair' ? (S0.plate === 'hoop' ? (n === 1 ? 'group' : 'groups') : n === 1 ? PL[0] : PL[1]) : n === 1 ? 'group' : 'groups'}`, p1 = S0.plate === 'hoop' ? 'group' : PL[0];
    const go = (a, eq, kind) => ({ kind, eq, steps: a.map((x, i) => ({ say: x.say, run: x.run || (() => {}), try: x.try, anim: c => def.moves(c, i, x.mv) })) }), T = S0.T, G = S0.G, U = { ten: 10, hundred: 100, thousand: 1000 }[one] || 0;
    if (S0.mode === 'fair') {
      const c = counts(S0), same = c.every(x => x === c[0]); if (!S0.it.length || c.some(x => !x || x > 12) || /sets of|shows? (?:fourths|thirds|halves)|draw 1 more|\bodd\b|output/i.test(t)) return null;
      const say = pick(W.at), tf = /true[\s|]*false/i.test(t), verd = tf ? (same ? 'True' : 'False') : same ? 'Yes' : 'No'; if (say && say !== verd.toLowerCase()) return null;
      const F = c.filter((x, i) => c.indexOf(x) === i), odd = F.length === 2 ? F.map(v => [v, c.filter(x => x === v).length]).sort((a, b) => a[1] - b[1])[0] : null, wd = /halves|half/i.test(t) ? 'halves' : /fourth/i.test(t) ? 'fourths' : /fair/i.test(t) ? 'fair' : 'equal', who = /not (?:equal|the same)/i.test(t) && !/yes\W*no|\bis \w+ right/i.test(t), un = /circle equal or unequal/i.test(t), hue = i => c[i] === (odd ? odd[0] : Math.max(...c)) ? '#FFD8B5' : '#CDEFDB';
      const L = [{ say: `Count each ${p1}.`, mv: 'count' }, same ? { say: `${c.join(', ')}.<br>Every ${p1} has ${bb(c[0])}.`, try: { ask: `${c.join(', ')}.<br>Is every ${p1} the same? [[Yes|No:Yes]]` } } : { say: `${c.join(', ')}.<br>${c.length === 2 ? `${bb(c[0])} and ${bb(c[1])} are not the same.` : odd && odd[1] === 1 ? `One ${p1} has ${sp('o', odd[0])}. The others have ${sp('g', F.find(x => x !== odd[0]))}.` : 'They are not all the same.'}`, try: { ask: `${c.join(', ')}.<br>Is every ${p1} the same? [[Yes|No:${same ? 'Yes' : 'No'}]]` }, run: S => { c.forEach((_, i) => { S.col['g' + i] = hue(i); }); }, mv: 'light' }];
      const res = same ? (wd === 'equal' ? 'equal' : wd) : un ? 'unequal' : `not ${wd}`;
      const fix = !same && c.length === 2 && (c[0] + c[1]) % 2 === 0 && /equal is/i.test(t);
      L.push({ say: `${who && odd ? `The ${p1} with ${sp('a', odd[0])} is not the same.` : `${un ? '' : `${sp('a', verd)}. `}The groups are ${un ? sp('a', res) : res}.`}` + (fix ? `<br>Equal is ${sp('a', T / 2)} in each group.` : '') + E.end(same ? `Every ${p1} has the same number.` : wd === 'halves' ? 'Halves are 2 equal groups.' : wd === 'fourths' ? 'Fourths are 4 equal groups.' : 'The numbers are not all the same.', wd === 'halves' ? `Halves are ${bb(2)} equal groups.` : wd === 'fourths' ? `Fourths are ${bb(4)} equal groups.` : wd === 'fair' ? 'Fair means the same for everyone.' : 'Equal groups have the same number.'), run: fix ? S => { while (def.evenOne(S)); S.col = {}; } : undefined, mv: 'light' });
      return go(L, d => who && odd ? small(`<b>not the same:</b>${E.a(odd[0], d)}`) : un ? small(`<b>equal or unequal?</b>${E.a(res, d)}`) : small(`<b>${wd}?</b>${E.a(verd, d)}`), 'fair');
    }
    if (!(T >= 1) || S0.mode === 'build') return null;
    if (S0.pairs) {
      if (!/odd|even|partner|pair/i.test(t) && !/odd|even|partner/i.test(W.at) || /count in 2s/i.test(t) || T < 2 || G !== 2) return null;
      const k = Math.floor(T / 2), o = T % 2, r = o ? 'odd' : 'even', many1 = many;
      return go([{ say: `${sp('y', nm(T))}.<br>Put them in pairs.`, mv: 'in' }, { say: `Make 1 pair. Each one has a partner.`, run: S => { def.round(S); } }, ...(k > 1 ? [{ say: `Make more pairs: ${k > 6 ? `2, 4, 6 … ${2 * k}` : Array.from({ length: k }, (_, i) => 2 * i + 2).join(', ')}.<br>${bb(k)} pairs.${o ? '' : ' None left over.'}`, try: HAND('pile', 'Make more pairs. Tap the box: 1 goes in at a time.', S => pileN(S) < (T % 2 ? 2 : 1) && counts(S).every(n => n === k || o && n === k + 1) ? true : `${pileN(S)} left in the box. Make more pairs.`), run: S => { while (def.dealOne(S)); } }] : []),
        { say: `${o ? `1 ${one} has no partner.` : `Every ${one} has a partner.`}<br>${T} is ${sp('a', r)}.` + E.end(o ? 'An odd number has 1 left over.' : 'An even number has none left over.', o ? `${bb(T)} is odd: ${bb(1)} left over.` : `${bb(T)} is even: none left over.`), mv: o ? 'pile' : 'light' }], d => small(`${E.g(T)}<b>is</b>${E.a(r, d)}`), 'pairs');
    }
    if (S0.mode === 'group') {
      const e = S0.E, n = Math.floor(T / e), l = T % e; if (e < 1 || n < 1 || /empty seats|round up/i.test(t) || V.length && !V.some(x => x === n || x === T)) return null;
      const half = one === 'half', ask = d => /÷/.test(t) || +TK.util.grade().replace(/\D/g, '') >= 2 ? `${E.g(T)}${E.op('/')}${E.g(e)}<span class="eq-op">=</span>${E.a(l ? `${n} r ${l}` : n, d)}` : small(`${E.g(T)}<b>in groups of</b>${E.g(e)}${E.a(n, d)}`);
      return go([{ say: `${sp('y', nm(T))}.<br>${half ? 'Every 2 halves make 1 whole.' : `Make groups of ${sp('y', e)}.`}`, mv: 'in' }, { say: `Take ${bb(e)}. That is ${half ? '1 whole' : '1 group'}.`, run: S => { def.makeGroup(S); } }, ...(n > 1 ? [{ say: `Keep making groups of ${e}: ${n > 6 ? `${e}, ${2 * e}, ${3 * e} … ${n * e}` : Array.from({ length: n }, (_, i) => (i + 1) * e).join(', ')}.<br>${l ? `${bb(l)} left. Not enough for a group.` : 'None left.'}`, try: HAND('pile', `Keep making groups of ${e}. Tap the box.`, S => S.hoops && counts(S).every(x => x === e) && pileN(S) < e ? true : counts(S).some(x => x !== e) ? `Put ${e} in each group.` : `${pileN(S)} left. Make more groups of ${e}.`), run: S => { while (def.makeGroup(S)); } }] : []),
        { say: `Count the groups: ${sp('a', half ? `${n} wholes` : `${n} ${n === 1 ? 'group' : 'groups'}`)}${l ? `, ${sp('a', `${l} left over`)}` : ''}.` + E.end(`${n} × ${e}${l ? ` + ${l}` : ''} = ${T}`, `${n === 1 ? `${bb(1)} group` : `${bb(n)} groups`} of ${bb(e)} ${n === 1 ? 'makes' : 'make'} ${bb(n * e)}.`), run: S => { S.rev.n = true; S.rev.r = true; }, mv: 'plates' }], ask, 'group');
    }
    if (S0.mode === 'share') {
      const e = Math.floor(T / G), l = T % G; if (e < 1 || /are the groups equal|equal groups?\. *$|circle the equal|if they are equal|draw 3 dates|1\/[2-9]|which has more/i.test(t) || V.length && !U && !V.some(x => x === e || x === T)) return null;
      const big = U && new RegExp('(?<![\\d,])' + String((T * U).toLocaleString('en-US')).replace(/,/g, ',?') + '(?![\\d,])').test(t.replace(/(\d),(?=\d{3})/g, '$1,')), ask = d => big ? small(`${E.g((T * U).toLocaleString('en-US'))}${E.op('/')}${E.g(G)}<span class="eq-op">=</span>${E.a((e * U).toLocaleString('en-US'), d)}`) : /÷/.test(t) || +TK.util.grade().replace(/\D/g, '') >= 2 ? `${E.g(T)}${E.op('/')}${E.g(G)}<span class="eq-op">=</span>${E.a(l ? `${e} r ${l}` : e, d)}` : small(`${E.g(T)}<b>shared by</b>${E.g(G)}${E.a(e, d)}`);
      if (U && !big && V.length && !V.includes(e)) return null;
      const L = [{ say: `${big ? `${(T * U).toLocaleString('en-US')} is ` : ''}${sp('y', nm(T))}. ${sp('y', pl(G))}.<br>Share ${T === 1 ? 'it' : 'them'} equally.`, run: S => { if (U) S.it.forEach(x => { S.col['o' + x.id] = { 10: '#F2C230', 100: '#2E9E4F', 1000: '#2F6FD0' }[U]; }); }, mv: 'in' }];
      const on1 = p1 === 'child' ? 'with' : p1 === 'plate' ? 'on' : 'in', EACH = k => S => { const c = counts(S); return c.every(x => x === k) ? true : c.every(x => x === k - 1) ? `Tap each ${p1}.` : `Has every ${p1} got ${k}?`; };
      if (e > 1) L.push({ say: `Put ${bb(1)} ${one} ${on1} each ${p1}.`, try: G <= 10 ? HAND('plate', `Put 1 ${one} ${on1} each ${p1}. Tap each ${p1}.`, EACH(1), 1) : undefined, run: S => { def.round(S); } });
      if (e > 2) L.push({ say: `Again: 1 more for each ${p1}.`, try: G <= 10 ? HAND('plate', `Again: 1 more for each ${p1}. Tap each ${p1}.`, EACH(2), 2) : undefined, run: S => { def.round(S); } });
      L.push({ say: `${e > 1 ? 'Go on until you cannot share any more.' : `Put 1 ${one} ${p1 === 'child' ? 'with' : p1 === 'plate' ? 'on' : 'in'} each ${p1}.`}<br>Each ${p1} has ${sp('a', nm(e))}${l ? `, ${sp('a', `${l} left over`)}` : ''}.${big ? ` ${nm(e)} = ${sp('a', (e * U).toLocaleString('en-US'))}.` : ''}` + E.end(`Every ${p1} has the same number.`, `${bb(T)} shared by ${bb(G)} is ${bb(e)} each.`), run: S => { while (def.dealOne(S)); S.rev.e = true; S.rev.r = true; } });
      return go(L, ask, 'share');
    }
    return null;
  }

  const def = {
    // merged into Share and group (equalgroups.js, tool audit merge, Tim 11 Dec): a plain share or group of counters opens
    // there; pictures, pairs and Fair keep this tool until the new one has them
    redirect(c, P) {
      // 1/3 of [15] = 5: the whole comes from its equal parts, on plates (Share and group has that plan)
      const wh = String(c.total != null ? c.total : c.n).trim() === '?' && (window.AwsajArr ? window.AwsajArr.words(P || {}).t : '').match(/1\/(\d+) of \[[^\]]*\] = (\d+)/);
      if (wh && +wh[1] === +c.groups && wh[1] * wh[2] <= 60) return { k: 'equalgroups', total: wh[1] * wh[2], groups: +wh[1], each: +wh[2] };
      const it = String(c.item || c.kind || 'counter'), mode = c.mode === 'groups' ? 'group' : c.mode || 'share', t = c.total != null ? c.total : c.n;
      if (c.pairs || c.start || mode === 'fair' || !['counter', 'counters', 'sweet', 'sweets'].includes(it) || (c.plate && c.plate !== 'plate')) return null;
      const T = +t, G = +c.groups, E = +(c.each != null ? c.each : c.size);
      if (!(T >= 1 && T <= 120)) return null;
      if (mode === 'share' && G >= 1 && G <= 20) return { k: 'equalgroups', total: T, groups: G, each: '?', answer: c.answer };
      if (mode === 'group' && E >= 1) return { k: 'equalgroups', total: T, each: E, groups: '?', answer: c.answer };
      return null;
    },
    key: 'sharemat', title: 'Share and group', icon: '🍽️', place: 'split', kit: 'Counting', headH: 0, winId: 'p-sharemat', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.58, 1000),
    init(cfg) {
      let mode = String(cfg.mode || 'share').toLowerCase(); if (mode === 'groups') mode = 'group'; if (!['share', 'group', 'fair'].includes(mode)) mode = 'share';
      const tv = cfg.total != null ? cfg.total : cfg.n, start = Array.isArray(cfg.start) ? cfg.start.map(x => clamp(int(x, 0), 0, MAXT)) : null;
      let T = tv == null ? (start ? start.reduce((a, b) => a + b, 0) : 8) : int(tv, NaN), note = '';
      const q = String(tv).trim() === '?';
      if (q) mode = mode === 'share' ? 'build' : mode;
      if (!q && (!Number.isFinite(T) || T < 0)) T = 8;
      if (T > MAXT) { note = 'Too big for this tool: ' + T; T = 12; }
      let G = clamp(int(cfg.groups, start ? start.length : 2), 1, MAXG); if (int(cfg.groups, 0) > MAXG) note = `${cfg.groups} plates: showing ${MAXG}`;
      const E = clamp(int(cfg.each != null ? cfg.each : cfg.size, 2), 1, MAXT);
      const plate = PLN[cfg.plate] ? cfg.plate : mode === 'group' ? 'hoop' : 'plate';
      const s = { mode, T: q ? 0 : T, G, E, hoops: 0, kind: PB.kindOf(cfg.item || cfg.kind), plate, pairs: !!cfg.pairs, turn: 0, note, it: [], nid: 0,
        ans: cfg.answer != null && Number.isFinite(+cfg.answer) ? +cfg.answer : null, rev: {} };
      if (mode === 'fair') {
        const st = start && start.length ? start.slice(0, MAXG) : [Math.ceil(T * 0.7), T - Math.ceil(T * 0.7)];
        s.G = Math.max(st.length, cfg.groups ? G : st.length);
        st.forEach((n, c) => { for (let i = 0; i < n && s.it.length < MAXT; i++) s.it.push({ id: s.nid++, loc: c }); });
        while (s.it.length < T) s.it.push({ id: s.nid++, loc: -1 });
        s.T = s.it.length;
      } else if (mode !== 'build') for (let i = 0; i < s.T; i++) s.it.push({ id: s.nid++, loc: -1 });
      return s;
    },
    fix(ctx) { const s = ctx.s; s.it = s.it || []; s.nid = Math.max(s.nid || 0, ...s.it.map(x => x.id + 1), 0); },
    // the given numbers are written over the pile: only the share is a reading (a "?" until tapped), and what is left over
    read(ctx) {
      const s = ctx.s, P = PLN[s.plate], T = s.mode === 'build' ? onPlates(s) : s.T;
      if (s.mode === 'group') { const out = [{ k: 'n', label: 'Groups', val: String(s.ans != null ? s.ans : Math.floor(T / s.E)), big: true }]; if (T % s.E) out.push({ k: 'r', label: 'Left over', val: String(T % s.E), small: true }); return out; }
      if (s.mode === 'build') return [{ k: 'T', label: 'Total', val: String(s.ans != null ? s.ans * s.G : T), big: true }];
      const out = [{ k: 'e', label: 'Each', val: String(s.ans != null ? s.ans : Math.floor(T / s.G)), big: true }];
      if (T % s.G) out.push({ k: 'r', label: 'Left over', val: String(T % s.G), small: true });
      void P; return out;
    },
    // the words over the pile: the numbers the problem gives
    head(s) {
      if (s._pl && s.pairs) return `${s.T} in all`;
      const P = PLN[s.plate];
      if (s.mode === 'group') return `${s.T} in all, groups of ${s.E}`;
      if (s.mode === 'build') return `${s.G} ${s.G === 1 ? P[0] : P[1]}${s.ans != null ? `, ${s.ans} each` : ''}`;
      return `${s.T} to share, ${s.G} ${s.G === 1 ? P[0] : P[1]}`;
    },
    // what the model shows (tools_touch_test): the numbers over the pile, the pile, each plate's count, the readings and words
    shows(ctx) {
      const s = ctx.s, out = [], nums = t => (String(t).replace(/<[^>]+>/g, ' ').match(/\d+/g) || []);
      out.push(...nums(this.head(s)));
      if (s.mode !== 'build') out.push(String(pileN(s)));
      counts(s).forEach(n => out.push(String(n)));
      this.read(ctx).forEach(r => { if (ctx.shown(r.k)) out.push(r.val); });
      out.push(...nums(this.note(ctx)));
      return out;
    },
    // a total that is the problem's answer: the pile becomes a bag ("?"), dealt from and counted
    hideAnswer(cfg, A) {
      const m = String(cfg.mode || 'share').toLowerCase(), tv = cfg.total != null ? cfg.total : cfg.n;
      if (m === 'share' && !cfg.pairs && tv != null && A.hit(tv)) { const g = int(cfg.groups, 2); delete cfg.n; cfg.total = '?'; if (cfg.answer == null || A.hit(cfg.answer)) cfg.answer = Math.round(int(tv, 0) / Math.max(1, g)); }
      return cfg;
    },
    setT(s, v) { s.it = []; s.nid = 0; s.T = v; for (let i = 0; i < v; i++) s.it.push({ id: s.nid++, loc: -1 }); s.hoops = 0; s.turn = 0; s.ans = null; s.col = {}; s.rev = {}; s.all = false; },
    setG(s, v) { s.G = v; s.it.forEach(x => { if (x.loc >= v) x.loc = -1; }); s.turn = 0; s.ans = null; s.rev = {}; s.all = false; },
    setE(s, v) { s.E = v; s.it.forEach(x => { x.loc = -1; }); s.hoops = 0; s.ans = null; s.rev = {}; s.all = false; },
    setMode(s, m) {
      if (m === s.mode || (m === 'share' && s.mode === 'build')) return false;
      const T = s.mode === 'build' ? onPlates(s) || 12 : s.T || 12; s.mode = m; s.plate = m === 'group' ? 'hoop' : s.plate === 'hoop' ? 'plate' : s.plate;
      this.setT(s, T); if (m === 'fair') { const a = Math.ceil(T * 0.7); s.G = 2; s.it.forEach((x, i) => { x.loc = i < a ? 0 : 1; }); }
    },
    note(ctx) {
      if (ctx.mode === 'show' && ctx.dplan) return '';
      const s = ctx.s, c = counts(s), T = s.mode === 'build' ? onPlates(s) : s.T, left = pileN(s), P = PLN[s.plate], eq = c.length && c.every(x => x === c[0]);
      let t; const v = (k, x) => ctx.shown(k) ? x : '?';     // the answer in the words only once its reading shows
      if (s.mode === 'group') t = left >= s.E || (!s.hoops) ? `${s.hoops} ${s.hoops === 1 ? 'group' : 'groups'} of ${s.E} so far. ${left} left.` : `${T} makes <b>${v('n', s.hoops)}</b> groups of ${s.E}` + (left ? `, ${left} left over.` : '.') + (gNum() >= 3 ? ` ${T} ÷ ${s.E} = ${v('n', s.hoops)}` : '');
      else if (s.mode === 'fair') t = eq ? `Fair: <b>${v('e', c[0])}</b> each` + (left ? `, ${left} left over.` : '.') : `Not fair yet: ${c.join(' and ')}.`;
      else if (s.mode === 'build') t = `${s.G} ${P[1]}, <b>${eq ? c[0] : '?'}</b> each. Count them all: how many?`;
      else if (left < s.G && eq) t = `${T} shared between ${s.G} is <b>${v('e', c[0])}</b> each` + (left ? `, <b>${left}</b> left over.` : '.') + (gNum() >= 3 && !left ? ` ${T} ÷ ${s.G} = ${v('e', c[0])}` : '');
      else t = `Dealt ${onPlates(s)}. ${left} left in the pile.`;
      return (s.note ? `<span>${esc(s.note)}</span> ` : '') + `<span class="pb-words">${t}</span>`;
    },
    demo: demoSM,
    // a step's moves: what left the pile slides to its plate; 'in' the pile comes in, 'count' a ring round each thing in turn
    moves(ctx, i, how) {
      const M = window.AwsajMotion, svg = ctx.svg(), A = (ctx._smAt || {})[i], B = (ctx._smAt || {})[i + 1]; if (!M || !svg) return null; const q = M.seq(svg), s = ctx.s, el = x => svg.querySelector(`[data-it="${x.id}"]`);
      if (how === 'in') { q.appear(s.it.map(el), { gap: Math.min(160, 1800 / s.it.length) }); return q.play(); }
      if (how === 'count') { q.ring(s.it.slice().sort((a, b) => a.loc - b.loc).map(el), { gap: Math.min(320, 4500 / s.it.length) }); return q.play(); }
      const mv = A && B ? s.it.filter(x => A.L[x.id] != null && A.L[x.id] !== x.loc) : [], nth = {}, L = [];
      mv.forEach(x => { nth[x.loc] = (nth[x.loc] || 0) + 1; L.push([s.mode === 'group' ? x.loc * 1000 + nth[x.loc] : nth[x.loc] * 1000 + x.loc, x]); }); L.sort((u, v) => u[0] - v[0]);
      const gap = Math.min(320, 5500 / Math.max(1, L.length));
      L.forEach(([, x], k) => { const a = A.P[x.id], b = B.P[x.id], ms = k * gap + 560, off = { transform: `translate(${(a.x - b.x).toFixed(1)}px,${(a.y - b.y).toFixed(1)}px)` }; q.to(el(x), [Object.assign({ offset: 0 }, off), Object.assign({ offset: k * gap / ms }, off), { transform: 'translate(0,0)', offset: 1 }], { ms, with: k > 0 }); });
      if (!L.length) { if (how === 'pile') q.ring(at(s, -1).map(el)); else q.light([...svg.querySelectorAll('.pb-plate:not(.hoopz)')]); }
      return q.play();
    },
    // moves (on the state, so Show steps can use them)
    dealOne(s) {
      if (s.mode === 'build') { if (s.it.length >= MAXT) return false; s.it.push({ id: s.nid++, loc: s.turn }); s.turn = (s.turn + 1) % s.G; return true; }
      const p = at(s, -1); if (!p.length) return false;
      if (s.turn === 0 && p.length < s.G && s.mode === 'share') return false;
      const x = p[p.length - 1]; s.it.splice(s.it.indexOf(x), 1); x.loc = s.turn; s.it.push(x); s.turn = (s.turn + 1) % s.G; return true;
    },
    round(s) { const k = s.G - s.turn; let n = 0; for (let i = 0; i < k; i++) if (this.dealOne(s)) n++; return n > 0; },
    makeGroup(s) { const p = at(s, -1); if (p.length < s.E) return false; const h = s.hoops++; p.slice(-s.E).forEach(x => { s.it.splice(s.it.indexOf(x), 1); x.loc = h; s.it.push(x); }); return true; },
    // fair: one from the biggest share to the smallest (false when it is fair)
    evenOne(s) { const c = counts(s), hi = c.indexOf(Math.max(...c)), lo = c.indexOf(Math.min(...c)); if (c[hi] - c[lo] < 2) return false; this.moveTo(s, [at(s, hi).pop().id], lo); return true; },
    moveTo(s, ids, c) {
      if (s.mode === 'group' && c === s.hoops) s.hoops++;
      ids.forEach(i => { const x = s.it.find(o => o.id === i); if (!x) return; s.it.splice(s.it.indexOf(x), 1); x.loc = c; s.it.push(x); });
      if (s.mode === 'build') s.it = s.it.filter(x => x.loc >= 0);
      if (s.mode === 'group') this.tidy(s);
    },
    tidy(s) { const used = [...new Set(s.it.filter(x => x.loc >= 0).map(x => x.loc))].sort((a, b) => a - b); const map = {}; used.forEach((h, i) => { map[h] = i; }); s.it.forEach(x => { if (x.loc >= 0) x.loc = map[x.loc]; }); s.hoops = used.length; },
    fairMsg(s) { const c = counts(s); return c.every(x => x === c[0]) ? `Yes, it is fair: ${c[0]} each` : `Not fair: ${c.join(', ')}`; },
    controls(ctx) {
      const s = ctx.s, n = pileN(s), P = PLN[s.plate], out = [];
      if (s.mode === 'group') out.push(
        { t: 'btn', k: 'grp', label: `Make a group of ${s.E}`, html: 'Make a group', ic: 'join', pri: true, dis: n < s.E, why: n ? `Only ${n} left: not enough for a group` : 'The pile is empty', run: () => this.makeGroup(s) },
        { t: 'btn', k: 'grps', label: 'Make all the groups', html: 'All the groups', ic: 'fwd', dis: n < s.E, why: 'Not enough for a group', run: () => { while (this.makeGroup(s)); } });
      else if (s.mode === 'fair') out.push(
        { t: 'btn', k: 'fair', label: 'Is it fair?', ic: 'check', pri: true, noUndo: true, run: () => { ctx.toast(this.fairMsg(s)); } },
        { t: 'btn', k: 'even', label: 'Even them out', html: 'Move one', ic: 'split', dis: !counts(s).some(x => x - Math.min(...counts(s)) >= 2), why: 'It is as fair as it can be', run: () => this.evenOne(s) });
      else {
        const build = s.mode === 'build', stuck = !build && s.turn === 0 && n < s.G;
        out.push(
          { t: 'btn', k: 'one', label: 'Deal one', ic: 'plus', pri: true, dis: !build && (!n || stuck), why: !n ? 'The pile is empty' : `Not enough for one each: ${n} left over`, run: () => this.dealOne(s) },
          { t: 'btn', k: 'round', label: 'One to each', ic: 'fwd', dis: !build && (n < s.G - s.turn || stuck), why: 'Not enough for one each', run: () => this.round(s) },
          build ? { t: 'btn', k: 'empty', label: 'Empty the plates', ic: 'reset', opt: true, dis: !onPlates(s), why: 'The plates are empty', run: () => { s.it = []; s.turn = 0; } }
            : { t: 'btn', k: 'all', label: 'Deal them all', ic: 'jump', opt: true, dis: !n || stuck, why: 'Nothing more to deal', run: () => { while (this.dealOne(s)); } });
      }
      out.push({ t: 'seg', k: 'mode', label: 'Mode', val: s.mode === 'build' ? 'share' : s.mode, opt: true, opts: [['share', 'Share'], ['group', 'Group'], ['fair', 'Fair']], pick: v => this.setMode(s, v) });
      if (s.mode !== 'build') out.push({ t: 'step', k: 'T', label: 'Total', val: s.T, min: 0, max: MAXT, opt: true, inc: () => this.setT(s, s.T + 1), dec: () => this.setT(s, s.T - 1) });
      if (s.mode === 'group') out.push({ t: 'step', k: 'E', label: 'In each group', val: s.E, min: 1, max: MAXT, opt: true, inc: () => this.setE(s, s.E + 1), dec: () => this.setE(s, s.E - 1) });
      else out.push({ t: 'step', k: 'G', label: P[2], val: s.G, min: 1, max: MAXG, opt: true, inc: () => this.setG(s, s.G + 1), dec: () => this.setG(s, s.G - 1) });
      if (s.mode !== 'build') out.push({ t: 'btn', k: 'back', label: 'Put them all back', ic: 'reset', opt: true, dis: !onPlates(s), why: 'They are all in the pile', run: () => { s.it.forEach(x => { x.loc = -1; }); s.hoops = 0; s.turn = 0; } });
      return out;
    },
    // Show steps (Tim, 4 Dec): one round (or group, or move) a step, the ones just dealt lit, with the count so far ("2 each,
    // 6 given out"); the last step gives the answer. At most 10 steps (the last one deals the rest)
    steps(ctx) {
      const s = JSON.parse(JSON.stringify(ctx.s)), out = [], P = PLN[s.plate];
      const lit = f => c => c.s.it.filter(f).map(x => `[data-it="${x.id}"] > :not(.w2-hit)`);
      const lastN = n => lit((x, i, a) => x.loc >= 0 && a.filter(o => o.loc >= 0).indexOf(x) >= a.filter(o => o.loc >= 0).length - n);
      if (s.mode === 'group') {
        const h0 = s.hoops, k = Math.floor(pileN(s) / s.E), n = Math.min(k, 9);
        const fin = `${s.T} makes ${h0 + k} groups of ${s.E}` + (s.T % s.E ? `, ${s.T % s.E} left over` : '');
        for (let i = 1; i <= n; i++) { const h = h0 + i - 1, last = i === n;
          out.push({ say: `Group ${h + 1}: ${s.E}. ${h + 1} × ${s.E} = ${(h + 1) * s.E}${last ? '. ' + fin : ''}`, run: S => { if (last) { while (this.makeGroup(S)); S.rev.n = true; } else this.makeGroup(S); }, hi: last && k > n ? lit(x => x.loc >= h) : lit(x => x.loc === h) }); }
        if (!n) out.push({ say: fin, run: S => { S.rev.n = true; } });
        return out;
      }
      if (s.mode === 'fair') {
        let i = 0; while (i < 9 && this.evenOne(s)) { i++; out.push({ say: `Move one to the smallest share: ${counts(s).join(' and ')}`, run: S => { this.evenOne(S); }, hi: lastN(1) }); }
        while (this.evenOne(s));
        const c = counts(s); out.push({ say: c.every(x => x === c[0]) ? `Fair: ${c[0]} each` : `As fair as it can be: ${c.join(', ')}`, run: S => { while (this.evenOne(S)); S.rev.e = true; }, hi: '.pb-plate' });
        return out;
      }
      if (s.mode === 'build') {
        const e = s.ans != null ? s.ans : 3, have = s.it.length, need = Math.max(0, Math.ceil((e * s.G - have) / s.G)), n = Math.min(need, 9);
        const fin = `${s.G} ${P[1]} of ${e}: ${e * s.G} in all`;
        for (let i = 1; i <= n; i++) { const last = i === n, k = Math.floor(have / s.G) + i;
          out.push({ say: `One to each ${P[0]}: ${k} each. ${s.G} × ${k} = ${s.G * k}${last ? '. ' + fin : ''}`, run: S => { if (last) { while (S.it.length < e * S.G && this.dealOne(S)); S.rev.T = true; } else this.round(S); }, hi: lastN(s.G) }); }
        if (!n) out.push({ say: fin, run: S => { S.rev.T = true; } });
        return out;
      }
      const e = Math.floor(s.T / s.G), done = Math.min(...counts(s)), rounds = Math.max(0, e - done), n = Math.min(rounds, 9);
      const fin = `${s.T} shared between ${s.G} is ${e} each` + (s.T % s.G ? `, ${s.T % s.G} left over` : '');
      for (let i = 1; i <= n; i++) { const last = i === n, k = done + i;
        out.push({ say: `One to each ${P[0]}: ${k} each. ${s.G} × ${k} = ${s.G * k} given out${last ? '. ' + fin : ''}`, run: S => { if (last) { while (this.dealOne(S)); S.rev.e = true; S.rev.r = true; } else this.round(S); }, hi: last && rounds > n ? lastN(s.G * (rounds - n + 1)) : lastN(s.G) }); }
      if (!n) out.push({ say: fin, run: S => { while (this.dealOne(S)); S.rev.e = true; S.rev.r = true; }, hi: '.pb-plate' });
      return out;
    },
    answer(ctx, on) {
      const s = ctx.s; if (ctx.mode === 'show' && ctx.dplan) return;      // the plan's own last picture
      if (on) {
        s.ansB = JSON.stringify({ it: s.it, hoops: s.hoops, turn: s.turn, nid: s.nid });
        if (s.mode === 'group') { s.it.forEach(x => { x.loc = -1; }); s.hoops = 0; while (this.makeGroup(s)); }
        else if (s.mode === 'fair') { const each = Math.floor(s.it.length / s.G); s.it.forEach((x, i) => { x.loc = i < each * s.G ? i % s.G : -1; }); }
        else if (s.mode === 'build') { if (s.ans != null && !onPlates(s)) for (let i = 0; i < s.ans * s.G; i++) this.dealOne(s); }
        else { s.it.forEach(x => { x.loc = -1; }); s.turn = 0; while (this.dealOne(s)); }
      } else if (s.ansB) { const b = JSON.parse(s.ansB); s.it = b.it; s.hoops = b.hoops; s.turn = b.turn; s.nid = b.nid; delete s.ansB; }
    },
    summary: ctx => { const s = ctx.s; return { mode: s.mode, total: s.mode === 'build' ? onPlates(s) : s.T, pile: s.mode === 'build' ? null : pileN(s), plates: counts(s), G: s.G, E: s.E, hoops: s.hoops, plate: s.plate, kind: s.kind, pairs: s.pairs, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      if ((ctx.s.D || ctx.tr) && window.AwsajArr && window.AwsajArr.draw(ctx, 'Equal groups on plates')) return;
      const s = ctx.s, rm = ctx.room(), plan = !!((ctx.mode === 'show' || ctx.tr && ctx.tr.move) && ctx.dplan && ctx.stp && ctx.stp.demo); let best = null;
      Object.defineProperty(s, '_pl', { value: plan, writable: true, configurable: true, enumerable: false });
      const setW = w => Object.defineProperty(s, '_w', { value: w, writable: true, configurable: true, enumerable: false });
      const setC = c => Object.defineProperty(s, '_cols', { value: c, writable: true, configurable: true, enumerable: false });
      // the width and the plates in a row that draw the biggest picture in this room (a tall room: plates one under another)
      [0, 4, 3, 2, 1].forEach(c => [1100, 1000, 900, 800, 720, 640, 560].forEach(w => { setW(w); setC(c); const sc = rm.w > 40 && rm.h > 40 ? Math.min(rm.w / w, rm.h / geo(s).H) : w === 1100 && !c ? 1 : 0; if (!best || sc > best.sc * 1.02) best = { w, c, sc }; }));
      setW(best.w); setC(best.c);
      const W = best.w, Gm = geo(s), pos = posOf(s, Gm); if (ctx.stp && ctx.stp.demo) (ctx._smAt = ctx._smAt || {})[ctx.stp.i] = { P: pos, L: s.it.reduce((o, x) => { o[x.id] = x.loc; return o; }, {}) };
      const sel = ctx.sel || {}, ids = new Set(sel.ids || []), P = PLN[s.plate];
      let g = `<rect class="w2-hit" x="0" y="0" width="${W}" height="${Gm.H}"/>`;
      if (!plan || pileN(s)) g += `<rect class="pb-pile${sel.pile ? ' hi' : ''}" data-pile="1" x="10" y="10" width="${W - 20}" height="${Gm.pileH - 10}" rx="18"/>`;
      if (s.mode === 'build') g += `<g pointer-events="none"><path class="pm-cup" d="M${W / 2 - 80} 140Q${W / 2 - 110} 60 ${W / 2 - 40} 50L${W / 2 + 40} 50Q${W / 2 + 110} 60 ${W / 2 + 80} 140Z"/><text class="pm-cup-t" x="${W / 2}" y="104" font-size="28" text-anchor="middle">Bag</text></g>` +
        `<text class="w2-lab" x="30" y="44" font-size="30" font-weight="700" pointer-events="none">${esc(this.head(s))}</text><text class="w2-lab" x="${W - 30}" y="44" font-size="26" text-anchor="end" pointer-events="none">Tap the bag to deal</text>`;
      else if (!plan || pileN(s)) g += `<text class="w2-lab" x="30" y="44" font-size="30" font-weight="700" pointer-events="none">${esc(this.head(s))}</text><text class="w2-lab" x="${W - 30}" y="44" font-size="28" text-anchor="end" pointer-events="none">${pileN(s) ? 'Pile: ' + pileN(s) : W < 760 ? '' : 'The pile is empty'}</text>`;
      for (let c = 0; c < nC(s) + (s.mode === 'group' && !plan ? 1 : 0); c++) {
        const cell = Gm.cells[c], neu = s.mode === 'group' && c === s.hoops, cx = cell.x + cell.w / 2, fill = s.col['g' + c];
        const shape = s.plate === 'box' || Gm.rowsMode ? `<rect class="pb-plate box${s.plate === 'hoop' ? ' hoop' : ''}${neu ? ' hoopz' : ''}${sel.plate === c ? ' hi' : ''}" data-plate="${c}" x="${cell.x}" y="${cell.y}" width="${cell.w}" height="${cell.h}" rx="${Gm.rowsMode ? 24 : 10}"${fill ? ` style="${s.plate === 'hoop' ? 'stroke' : 'fill'}:${esc(fill)}"` : ''}/>`
          : `<ellipse class="pb-plate${s.plate === 'hoop' ? ' hoop' : ''}${neu ? ' hoopz' : ''}${sel.plate === c ? ' hi' : ''}" data-plate="${c}" cx="${cx}" cy="${cell.y + cell.h / 2}" rx="${cell.w / 2}" ry="${cell.h / 2 + 4}"${fill ? ` style="${s.plate === 'hoop' ? 'stroke' : 'fill'}:${esc(fill)}"` : ''}/>`;
        g += shape;
        if (s.plate === 'child' && !neu) g += Gm.rowsMode ? `<circle class="pb-head" cx="${cell.x + 80}" cy="${cell.y + cell.h / 2}" r="20"/>` : `<circle class="pb-head" cx="${cx}" cy="${cell.y - 2}" r="16"/>`;
        if (neu) g += `<text class="w2-lab" x="${cx}" y="${cell.y + cell.h / 2}" font-size="24" text-anchor="middle" dominant-baseline="middle">+ New group</text>`;
        else if (!plan || at(s, c).length) g += `<text class="pb-cnt" x="${Gm.rowsMode ? cell.x + 36 : cx}" y="${Gm.rowsMode ? cell.y + cell.h / 2 : cell.y + cell.h + (plan ? 26 : 22)}" font-size="${plan ? 42 : 32}" text-anchor="middle" dominant-baseline="middle">${at(s, c).length}</text>`;
      }
      s.it.forEach(x => { const q = pos[x.id]; if (!q) return; g += `<g class="pb-it${ids.has(x.id) ? ' sel' : ''}" data-it="${x.id}"><rect class="w2-hit" x="${q.x - q.z / 2 - 3}" y="${q.y - q.z / 2 - 3}" width="${q.z + 6}" height="${q.z + 6}" rx="8"/>${PB.item(s.kind, q.x, q.y, q.z, s.col['o' + x.id])}</g>`; });
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${Gm.H}" xmlns="${NS}" role="img" aria-label="Share and group: ${s.T} on ${nC(s)} ${esc(P[1])}">${g}</svg>`;
      if (s.T0 && ctx.tr && ctx.tr.move && !ctx.tr.done) { ctx.svg().setAttribute('data-try', s.T0); if (s.T0 === 'plate') ctx.svg().insertAdjacentHTML('beforeend', Gm.cells.slice(0, nC(s)).map((q, i) => `<rect data-plate="${i}" x="${q.x - 6}" y="${q.y - 14}" width="${q.w + 12}" height="${q.h + 60}" fill="transparent" style="cursor:pointer"/>`).join('')); const v = s.T0 === 'pile' ? (pileN(s) ? '.pb-pile' : '') : pileN(s) ? '.pb-plate' : ''; if (v) ctx.v.box.querySelectorAll(v).forEach(e => { e.style.stroke = '#1857b8'; e.style.strokeWidth = 6; e.style.strokeDasharray = '13 9'; }); }
      size(ctx, W, Gm.H);
    },
    parts: '[data-it], [data-plate], [data-pile]',
    partLabel: (ctx, el) => el.dataset.pile ? 'The pile' : el.dataset.plate != null ? PLN[ctx.s.plate][0] + ' ' + (+el.dataset.plate + 1) : 'An object',
    part(ctx, el) { const o = el.closest && el.closest('.wyt [data-it]'); if (o) return 'o' + o.dataset.it; const p = el.closest && el.closest('.wyt [data-plate]'); return p ? 'g' + p.dataset.plate : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): the pile deals one (group: makes a group; fair: is it fair?), a plate takes one, an
    // object in the pile is dealt, an object on a plate goes back to the pile
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, c = k => el.closest && el.closest(k), n = pileN(s);
      // Try it, "tap each plate": a tap on a plate (or on what is on it) puts 1 there; a plate that has enough gives 1 back
      if (s.T0 === 'plate' && ctx.tr && ctx.tr.move) {
        const o = c('[data-it]') && s.it.find(x => x.id === +c('[data-it]').dataset.it), p = c('[data-plate]') ? +c('[data-plate]').dataset.plate : o ? o.loc : -1; if (p < 0) return;
        const on = at(s, p); ctx.sel = null; return ctx.act(() => on.length >= s.Tk ? this.moveTo(s, [on[on.length - 1].id], -1) : n ? this.moveTo(s, [at(s, -1).pop().id], p) : false);
      }
      if (c('[data-it]')) {
        const i = +c('[data-it]').dataset.it, x = s.it.find(o => o.id === i); if (!x) return;
        ctx.sel = null;
        if (x.loc >= 0) return ctx.act(() => this.moveTo(s, [i], -1));
        if (s.mode === 'group') { const last = s.hoops - 1, to = last >= 0 && at(s, last).length < s.E ? last : s.hoops; return ctx.act(() => this.moveTo(s, [i], to)); }
        return ctx.act(() => { this.moveTo(s, [i], s.turn); s.turn = (s.turn + 1) % s.G; });
      }
      if (c('[data-plate]')) {
        const p = +c('[data-plate]').dataset.plate; ctx.sel = { plate: p };
        if (s.mode === 'group' && p === s.hoops) { if (n < s.E) return ctx.toast(n ? `Only ${n} left: not enough for a group` : 'The pile is empty'); return ctx.act(() => this.makeGroup(s)); }
        if (s.mode === 'build') return ctx.act(() => { if (s.it.length >= MAXT) return false; s.it.push({ id: s.nid++, loc: p }); });
        if (!n) return ctx.toast('The pile is empty');
        return ctx.act(() => this.moveTo(s, [at(s, -1).pop().id], p));
      }
      if (c('[data-pile]')) {
        ctx.sel = null;
        if (s.mode === 'fair') return ctx.toast(this.fairMsg(s));
        if (s.mode === 'group') { if (n < s.E) return ctx.toast(n ? `Only ${n} left: not enough for a group` : 'The pile is empty'); return ctx.act(() => this.makeGroup(s)); }
        if (s.mode === 'share' && (!n || (s.turn === 0 && n < s.G))) return ctx.toast(n ? `Not enough for one each: ${n} left over` : 'The pile is empty');
        return ctx.act(() => this.dealOne(s));
      }
    },
    mount(ctx) {
      const where = p => { const s = ctx.s, Gm = geo(s); if (p[1] < Gm.pileH) return -1; for (let c = 0; c < Gm.cells.length; c++) { const q = Gm.cells[c]; if (p[0] >= q.x - 10 && p[0] <= q.x + q.w + 10 && p[1] >= q.y - 20 && p[1] <= q.y + q.h + 40) return c; } return null; };
      W1.gestures(ctx, {
        grab: el => { const o = el.closest && el.closest('[data-it]'); return o ? { id: +o.dataset.it } : null; },
        lift: (ref, on) => { const e = ctx.v.box.querySelector(`[data-it="${ref.id}"]`); if (e) e.classList.toggle('sel', on); },
        over: (ref, p) => { const w = where(p), s = ctx.s; ctx.v.box.querySelectorAll('.pb-plate').forEach(e => e.classList.toggle('hi', +e.dataset.plate === w)); ctx.v.box.querySelector('.pb-pile').classList.toggle('hi', w === -1);
          return w == null ? null : w === -1 ? { text: s.mode === 'build' ? 'Back in the bag' : 'Back to the pile', go: true } : { text: s.mode === 'group' && w === s.hoops ? 'Start a new group' : 'Put it here', go: true }; },
        drop: (ref, p) => { const w = where(p), x = ctx.s.it.find(o => o.id === ref.id); if (w == null || !x || x.loc === w) return ctx.draw(); ctx.act(() => { this.moveTo(ctx.s, [ref.id], w); }); },
        // group mode: a ring is the one obvious action (make them a group); no ring in the other modes
        noRing: () => ctx.s.mode !== 'group',
        ring: ids => { ctx.sel = null; if (ctx.s.mode !== 'group' || !ids.length) return ctx.draw(); ctx.act(() => { this.moveTo(ctx.s, ids, ctx.s.hoops); }); },
        inside: r => { const s = ctx.s, pos = posOf(s, geo(s)), ids = []; s.it.forEach(x => { const q = pos[x.id], inn = q && W1.inRect(r, q.x, q.y), el = ctx.v.box.querySelector(`[data-it="${x.id}"]`); if (el) el.classList.toggle('sel', !!inn); if (inn) ids.push(x.id); }); return ids; },
        good: ids => ctx.s.mode !== 'group' || ids.length === ctx.s.E,
      });
    },
    itC(ctx, loc) { const s = ctx.s, pos = posOf(s, geo(s)), x = s.it.find(o => o.loc === loc) || s.it[0]; return x ? P2S(ctx, pos[x.id].x, pos[x.id].y) : null; },
    plateC(ctx, c) { const q = geo(ctx.s).cells[c] || geo(ctx.s).cells[0]; return q ? P2S(ctx, q.x + q.w - 30, q.y + q.h / 2) : null; },
    pileC(ctx) { return P2S(ctx, (ctx.s._w || W0) - 60, 60); },
    help: [
      { demo: 'tap', say: 'Tap the pile to deal one, one for each plate in turn.', show: ctx => ({ tap: true, pts: [def.pileC(ctx)] }) },
      { demo: 'drag', say: 'Drag one onto a plate, or back to the pile.', show: ctx => ({ pts: [def.itC(ctx, -1) || def.pileC(ctx), def.plateC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap a plate to put one there. Tap one on a plate to put it back.', show: ctx => ({ tap: true, pts: [def.plateC(ctx, 0)] }) },
      { demo: 'step', say: 'Use Deal one and One to each under the picture.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc][data-cb]') || def.pileC(ctx)] }) },
      { demo: 'tap', say: 'The gear has Share, Group and Fair, the total and the plates.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Deal one by one: "one for you, one for you". The shares are always equal; a remainder too small for one each is left over.',
      'Ask "Is it fair?" Then count one plate: "12 shared between 4 is 3 each."',
      'Group: make a group of the number in each, until none are left; count the groups. Or draw a ring around some.',
      'Fair: move one at a time from the biggest share to the smallest until every plate has the same.'],
    coach: [
      { at: ctx => R2S(ctx, 10, 10, 300, 120), say: 'Tap the pile to deal one at a time.', side: 'below' },
      { at: ctx => { const p = def.plateC(ctx, 0); return p ? { left: p[0] - 60, top: p[1] - 40, right: p[0] + 20, bottom: p[1] + 40, width: 80, height: 80 } : null; }, say: 'Drag one onto a plate, or tap a plate.', side: 'below' },
      HELPBTN],
    geo, counts,
  };
  TK.define(def);
})();
