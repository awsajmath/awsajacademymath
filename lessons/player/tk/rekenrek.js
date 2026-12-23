/* Kit tool: rekenrek (Rekenrek). Key and set-up keys as before: { k: 'rekenrek', beads: 20 | 100 (2 or 10 rows of 10),
   show: 40 (beads on the left, filling rows from the top) }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a bead = slide it and every bead before it to the left (or
   back to the right), the real rekenrek move; drag along a row = slide as many as you like; tap a row's number box (left
   end) = show or hide how many are on the left in that row. Under the picture: "Beads on the left" (a ? until shown) and
   Clear. Behind the gear: Beads 20 | 100, Slide 5 more. Show steps: the 5 red, then the white, of each row lit in turn with the count so far. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { clamp, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  // the rails are as long as 10 beads and a slide's room (no wide empty frame); the rows spread out to fill a taller room
  // (fluid: s._rh is the row height draw picks for the room's shape)
  const X0 = 66;
  const geo = s => {
    const big = s.rows.length > 2, r = !big ? 33 : s.rows.length < 5 ? 28 : 19, D = 2 * r + 2, X1 = X0 + 10 * D + 10 + Math.round(1.6 * D), W = X1 + 36;
    const rh = s._rh || (big ? 46 : 88); return { r, D, rh, X1, W, H: 30 + s.rows.length * rh };
  };
  const bx = (G, j, c) => j < c ? X0 + G.r + j * G.D + (j >= 5 ? 10 : 0) : G.X1 - G.r - (9 - j) * G.D - (j < 5 ? 10 : 0);
  const fill = (nr, n) => Array.from({ length: nr }, (_, i) => clamp(n - i * 10, 0, 10));
  const total = s => s.rows.reduce((a, b) => a + b, 0);
  /* Show me: beads slide. mk: { 'row:bead': [colour, number] } rings a bead in its part's colour and gives it its number;
     rl: { row: [text, colour] } the number in a row's box. Two numbers go on 2 rows, so the first row can be made 10. */
  const RC = { o: '#e07a1f', g: '#1e8a4c', p: '#7b4fd1', a: '#1857b8' };
  function anim(ctx) {
    const M = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'), a = ctx._rk0, b = ctx._rk1; if (!M || !svg || !a || !b || a.rows.length !== b.rows.length) return null;
    const G = geo(ctx.s), q = M.seq(svg), up = [], dn = [];
    b.rows.forEach((c, i) => { const c0 = a.rows[i]; for (let j = Math.min(c, c0); j < Math.max(c, c0); j++) (c > c0 ? up : dn).push([i, j, bx(G, j, c0) - bx(G, j, c)]); });
    up.concat(dn).forEach(([i, j, dx], k) => q.move(svg.querySelector(`[data-bead="${i}:${j}"]`), { dx, dy: 0, with: k > 0, ms: 800 }));
    const nw = Object.keys(b.mk).filter(k => JSON.stringify(a.mk[k]) !== JSON.stringify(b.mk[k])), num = nw.filter(k => b.mk[k][1]).sort((x, y) => b.mk[x][1] - b.mk[y][1]), rg = nw.filter(k => !b.mk[k][1]);
    if (rg.length) q.fade(rg.map(k => svg.querySelector(`[data-mk="${k}"]`)), { gap: Math.min(90, 900 / rg.length) });
    if (num.length) q.appear(num.map(k => svg.querySelector(`[data-mk="${k}"]`)), { gap: Math.min(480, 4800 / num.length) });
    const lb = Object.keys(b.rl).filter(k => JSON.stringify(a.rl[k]) !== JSON.stringify(b.rl[k])); if (lb.length) q.fade(lb.map(k => svg.querySelector(`[data-rl="${k}"]`)), { gap: Math.min(500, 3500 / lb.length) });
    return q.play();
  }
  function plan(C, J) {
    const st = [], go = C.goer(st, anim), SP = C.SP, k = J.kind, up = C.upto;
    const nr = n => n <= 20 ? 2 : 10, set = (n, f) => S => { S.rows = f ? f(nr(n)) : fill(nr(n), n); S.mk = {}; S.rl = {}; }, pos = i => `${Math.floor(i / 10)}:${i % 10}`;
    const mark = (S, a, b, c, n0) => { for (let i = a; i < b; i++) S.mk[pos(i)] = [c, n0 == null ? 0 : i - n0 + 1]; }, rowm = (S, r, a, b, c, n0) => { for (let j = a; j < b; j++) S.mk[r + ':' + j] = [c, n0 == null ? 0 : n0 + j - a]; };
    const B = n => `${n} bead${n === 1 ? '' : 's'}`, bl = x => SP('a', x), are = n => n === 1 ? 'is' : 'are';
    if (k === 'count' || k === 'tens') { const n = J.n; if (n < 1 || n > 100) return null;
      if (J.give) { go(`We need ${SP('o', n)}.`, S => { set(0)(S); if (n > 20) S.rows = fill(10, 0); }); go(`Slide ${B(n)}. Count: ${n <= 20 ? up(1, n, 1) : up(10, Math.floor(n / 10) * 10, 10)}.`, S => { S.rows = fill(nr(n), n); if (n <= 20) mark(S, 0, n, 'o', 0); }); go(`Stop at ${n}. There ${are(n)} ${bl(n)}.`); return st; }
      if (n <= 5) { go('Look at the red beads on the left.', set(n)); go(`Count: ${up(1, n, 1)}.`, S => mark(S, 0, n, 'o', 0)); go(`There ${are(n)} ${bl(n)}.`); }
      else if (n <= 10) { go(`The red beads are ${SP('o', 5)}.`, S => { set(n)(S); mark(S, 0, 5, 'o'); }); go(`Count on the white: ${up(6, n, 1)}.`, S => mark(S, 5, n, 'g', 0)); go(`5 and ${n - 5} make ${bl(n)}.`); }
      else if (n <= 20) { go(`The top row is ${SP('o', 10)}.`, S => { set(n)(S); S.rl[0] = [10, 'o']; mark(S, 0, 10, 'o'); }); go(`Count on: ${up(11, n, 1)}.`, S => { mark(S, 10, n, 'g', 0); S.rl[1] = [n - 10, 'g']; }); go(`10 and ${n - 10} make ${bl(n)}.`); }
      else { const t = Math.floor(n / 10), o = n % 10; go('Each full row is 10.', set(n)); go(`Count the tens: ${up(10, t * 10, 10)}.`, S => { for (let i = 0; i < t; i++) S.rl[i] = [(i + 1) * 10, 'o']; }); if (o) go(`Count on the ones: ${up(t * 10 + 1, n, 1)}.`, S => { rowm(S, t, 0, o, 'g', t * 10 + 1); S.rl[t] = [n, 'g']; }); go(`${t} tens${o ? ` and ${o} ${o === 1 ? 'one' : 'ones'}` : ''} make ${bl(n)}.`); }
      return st; }
    if (k === 'sum') { let { a, b, r, op } = J; const so = C.so(J); if (Math.max(a, r) > 100) return null;
      if (J.role === 'a') { if (op === '+') [a, b] = [b, a]; else { if (r < 1) return null; go(`${B(r)} ${are(r)} left.`, S => { S.rows = fill(nr(a), r); S.mk = {}; S.rl = {}; mark(S, 0, r, 'o'); }); go(`Slide back the ${SP('g', b)}.`, S => { S.rows = fill(nr(a), a); mark(S, r, a, 'g'); }); go(`${r} and ${b} make ${bl(a)}.<br>${so}`); return st; } }
      if (op === '-') { if (a < 1) return null; const t = a % 10 || 10; go(`Slide ${SP('y', a)} to the left.`, set(a));
        if (J.role === 'b') { go(`Slide some back. Leave ${SP('y', r)}.`, S => { S.rows = fill(nr(a), r); mark(S, r, a, 'g'); }); go(`Count the beads that went back: ${b <= 10 ? up(1, b, 1, 1) : bl(b)}.<br>${so}`, S => { if (b <= 10) mark(S, r, a, 'g', r); }); return st; }
        if (a > 10 && b > t && t < 10 && b <= 10) { go(`${b} is ${SP('o', t)} and ${SP('g', b - t)}. Slide back ${SP('o', t)}. Now there are ${a - t}.`, S => { S.rows = fill(nr(a), a - t); mark(S, a - t, a, 'o'); }); go(`Slide back ${SP('g', b - t)} more.`, S => { S.rows = fill(nr(a), r); mark(S, r, a - t, 'g'); }); }
        else go(`Slide back ${SP('g', b)}.`, S => { S.rows = fill(nr(a), r); mark(S, r, a, 'g'); });
        go(`${r ? `${bl(r)} ${are(r)} left.` : 'No beads are left.'}<br>${so}`, S => { if (r && r <= 10) mark(S, 0, r, 'a', 0); }); return st; }
      if (J.role !== 'r') { if (a < 1) return null; go(`Slide ${SP('o', a)}.`, S => { S.rows = fill(nr(r), a); S.mk = {}; S.rl = {}; mark(S, 0, a, 'o'); }); go(`Slide more to make ${SP('y', r)}.`, S => { S.rows = fill(nr(r), r); mark(S, a, r, 'g'); });
        if (b > 10 && a % 10 === 0 && b % 10 === 0) go(`Count the green rows: ${up(10, b, 10, 1)}.<br>${so}`, S => { for (let i = a / 10; i < r / 10; i++) S.rl[i] = [i * 10 + 10 - a, 'g']; }); else go(`Count the green: ${b <= 10 ? up(1, b, 1, 1) : bl(b)}.<br>${so}`, S => { if (b <= 10) mark(S, a, r, 'g', a); }); return st; }
      if (a < 1 || r < 1) return null;
      if (a < 10 && b <= 10 && r > 10) { const f = 10 - a, e = b - f; go(`Slide ${SP('o', a)} on top.`, S => { S.rows = [a, 0]; S.mk = {}; S.rl = { 0: [a, 'o'] }; rowm(S, 0, 0, a, 'o'); }); go(`Slide ${SP('g', b)} below.`, S => { S.rows = [a, b]; rowm(S, 1, 0, b, 'g'); S.rl[1] = [b, 'g']; });
        go(`${SP('o', a)} needs ${SP('p', f)} more to make 10. Split ${b} into ${SP('p', f)} and ${SP('g', e)}.`, S => rowm(S, 1, e, b, 'p')); go(`Slide ${SP('p', f)} more on top. Slide ${SP('p', f)} back below.`, S => { S.rows = [10, e]; for (let j = e; j < b; j++) delete S.mk['1:' + j]; rowm(S, 0, a, 10, 'p'); S.rl = { 0: [10, 'o'], 1: [e, 'g'] }; }); go(`10 and ${SP('g', e)} make ${bl(r)}.<br>${so}`); return st; }
      go(`Slide ${SP('o', a)}.`, S => { S.rows = fill(nr(r), a); S.mk = {}; S.rl = {}; mark(S, 0, a, 'o'); }); go(`Slide ${SP('g', b)} more.`, S => { S.rows = fill(nr(r), r); mark(S, a, r, 'g'); });
      go(`${b <= 10 && b > 0 ? `Count on from ${a}: ${up(a + 1, r, 1, 1)}.` : `${a} and ${b} make ${bl(r)}.`}<br>${so}`, S => { if (b <= 10) mark(S, a, r, 'g', 0); }); return st; }
    if (k === 'add3') { const { n, r } = J; if (r > 20 || n.some(x => x < 1)) return null; const p = [[0, 1], [1, 2], [0, 2]].find(([i, j]) => n[i] + n[j] === 10) || [0, 1], z = n[3 - p[0] - p[1]], x = n[p[0]], y = n[p[1]], t = x + y; go(`Slide ${SP('o', x)}.`, S => { S.rows = fill(2, x); S.mk = {}; S.rl = {}; mark(S, 0, x, 'o'); }); go(`Add ${SP('g', y)} first. ${x} + ${y} = ${t}.`, S => { S.rows = fill(2, t); mark(S, x, t, 'g'); }); go(`Slide ${SP('p', z)} more.`, S => { S.rows = fill(2, r); mark(S, t, r, 'p'); }); go(`${t} and ${z} make ${bl(r)}.`); return st; }
    if (k === 'double') { const { a, r } = J; if (a < 1 || a > 10) return null; go(`Slide ${SP('o', a)} on top.`, S => { S.rows = [a, 0]; S.mk = {}; S.rl = { 0: [a, 'o'] }; rowm(S, 0, 0, a, 'o'); }); go(`Double means the same again. Slide ${SP('g', a)} below.`, S => { S.rows = [a, a]; rowm(S, 1, 0, a, 'g'); S.rl[1] = [a, 'g']; }); go(`${a} + ${a} = ${bl(r)}.`); return st; }
    if (k === 'one' || k === 'nb' || k === 'inv' || k === 'mid') { const n = J.n, w = k === 'one' ? J.w : k === 'mid' ? 'more' : (k === 'nb' ? J.dir > 0 : !J.up) ? 'more' : 'less', T = w === 'less' ? n : n + 1; if (n < 1 || T > 100) return null; go(`Slide ${SP('y', n)}.`, S => { S.rows = fill(nr(T), n); S.mk = {}; S.rl = {}; });
      if (w !== 'more') { go('1 less: slide 1 back.', S => { S.rows = fill(nr(T), n - 1); mark(S, n - 1, n, 'g'); }); if (w === 'both') go(`1 less than ${n} is ${bl(n - 1)}.`); }
      if (w !== 'less') go(w === 'both' ? `Back to ${n}. 1 more: slide 1 more.` : '1 more: slide 1 more.', S => { S.mk = {}; S.rows = fill(nr(T), n + 1); mark(S, n, n + 1, 'g'); });
      go(k === 'nb' ? `${bl(J.r)} comes ${J.dir > 0 ? 'after' : 'before'} ${n}.` : k === 'inv' ? `The number is ${bl(J.r)}.` : k === 'mid' ? `${bl(n + 1)} is between ${n} and ${n + 2}.` : `1 ${w === 'less' ? 'less' : 'more'} than ${n} is ${bl(w === 'less' ? n - 1 : n + 1)}.`); return st; }
    if (k === 'part' || k === 'bond') { const w = J.w, p = k === 'part' ? J.p : J.a, o = w - p; if (w < 1 || w > 100 || p < 0) return null; go(`The whole is ${SP('y', w)}.`, set(w)); go(k === 'part' ? `One part is ${SP('o', p)}.` : `One part can be ${bl(p)}.`, S => mark(S, 0, p, 'o')); go(`The other part is ${bl(o)}.<br>${p} and ${o} make ${w}.`, S => mark(S, p, w, 'g', o <= 10 ? p : null)); return st; }
    if (k === 'seq') { const { v, d } = J; let h = J.hid.slice(), i0 = h.indexOf(true); if (h.every(Boolean)) { h = h.map((x, i) => i > 0); i0 = 1; } const i1 = h.lastIndexOf(true), L = v[i1], T = Math.max(...v); if (T > 100 || Math.min(...v) < 0 || i0 < 1 || h.slice(i0, i1 + 1).some(x => !x) || ![1, 5, 10].includes(Math.abs(d))) return null; const p = v[i0 - 1], m = Math.abs(d);
      go(`Slide ${SP('y', p)}.`, S => { S.rows = fill(nr(T), p); S.mk = {}; S.rl = {}; }); go(d > 0 ? `Each time slide ${m} more.` : `Each time slide ${m} back.`, S => { S.rows = fill(nr(T), L); mark(S, Math.min(p, L), Math.max(p, L), 'g'); }); go(`Count ${d > 0 ? 'on' : 'back'}: ${p}, ${v.slice(i0, i1 + 1).map(bl).join(', ')}.`, S => { if (d === 1) mark(S, p, L, 'g', 0); }); return st; }
    if (k === 'even') { const n = J.n, t = Math.ceil(n / 2), b = n - t; if (n < 1 || n > 20) return null; go(`Slide ${SP('y', n)}.`, S => { S.rows = fill(2, n); S.mk = {}; S.rl = {}; }); go('Make 2 rows, 1 to 1.', S => { S.rows = [t, b]; S.mk = {}; rowm(S, 0, 0, b, 'g'); rowm(S, 1, 0, b, 'g'); if (t > b) rowm(S, 0, b, t, 'o'); }); go(n % 2 ? `1 bead has no partner. So ${n} is ${bl('odd')}.` : `Every bead has a partner. So ${n} is ${bl('even')}.`); return st; }
    if (k === 'more') { const { a, b, r } = J; if (Math.max(a, b) > 10 || a === b || Math.min(a, b) < 1) return null; const m = Math.min(a, b), h = a > b ? 0 : 1; go(`Slide ${SP('o', a)} on top. Slide ${SP('g', b)} below.`, S => { S.rows = [a, b]; S.mk = {}; S.rl = { 0: [a, 'o'], 1: [b, 'g'] }; rowm(S, 0, 0, a, 'o'); rowm(S, 1, 0, b, 'g'); }); go(`${Math.max(a, b)} has ${Math.abs(a - b)} more.`, S => rowm(S, h, m, Math.max(a, b), 'a')); go(J.sg ? `So ${a} is ${bl(J.sg === '<' ? 'less' : 'greater')} than ${b}.` : `So ${bl(r)} is ${J.lo ? 'less' : 'greater'}.`); return st; }
    if (k === 'share' && !J.grp && J.k === 2 && J.w <= 20 && J.r >= 1) { const { w, r } = J; if (J.role === 'w') return null; go(`Slide ${SP('y', w)}.`, S => { S.rows = fill(2, w); S.mk = {}; S.rl = {}; }); go(`${J.dq ? 'Double' : J.unit === 'half' ? 'Half' : 'Shared by 2'} means 2 equal rows.`, S => { S.rows = [r, r]; rowm(S, 0, 0, r, 'o'); rowm(S, 1, 0, r, 'g'); }); go(`Each row has ${bl(r)}.`, S => { S.rl = { 0: [r, 'a'], 1: [r, 'a'] }; }); return st; }
    // equal groups: a group is a row
    if (/^(times|skip|groups)$/.test(k) || k === 'share' && J.grp) { const m = k === 'skip' ? J.d : k === 'share' ? J.k : J.m, n = k === 'skip' ? J.last : k === 'share' ? J.w : k === 'groups' ? J.n : J.r, g = n / m; if (!Number.isInteger(g) || g < 1 || g > 10 || m < 1 || m > 10 || (k === 'times' && J.role !== 'r')) return null; if (k === 'skip') J.n = n;
      const R = c => { const q = Array.from({ length: Math.max(2, g) }, () => 0); for (let i = 0; i < c; i++) q[i] = m; return q; }; go(`Slide 1 row of ${SP('o', m)}.`, S => { S.rows = R(1); S.mk = {}; S.rl = {}; }); go(k === 'share' ? `Slide rows of ${m} to make ${SP('y', n)}.` : `Make ${SP('g', g)} ${g === 1 ? 'row' : 'rows'} of ${SP('o', m)}.`, S => { S.rows = R(g); });
      go(k === 'share' ? `Count the rows: ${up(1, g, 1, 1)}.` : k === 'groups' ? `There are ${bl(g)} groups of ${bl(m)}.` : `Count in ${m}s: ${up(m, n, m, 1)}.`, S => { for (let i = 0; i < g; i++) S.rl[i] = [k === 'share' || k === 'groups' ? i + 1 : (i + 1) * m, i === g - 1 ? 'a' : 'g']; }); return st; }
    return null;
  }
  /* Try it: the student slides the beads (tap a bead: it goes with every bead before it; or drag), or touches the beads to
     count them. The next bead to touch has the blue dashed ring; Check looks at how many are on the left */
  const cp = x => JSON.parse(JSON.stringify(x)), sumR = r => r.reduce((a, b) => a + b, 0);
  function moveOf(C) {
    return (A, B, say, i, last, raw) => {
      if (last) return null; const R0 = A ? A.rows : B.rows.map(() => 0), n0 = sumR(R0), n1 = sumR(B.rows), pick = (S, m) => { S.rows = R0.slice(); S.mk = A ? cp(A.mk || {}) : {}; S.rl = A ? cp(A.rl || {}) : {}; S.cm = m; };
      const own = /on top|below|\brows?\b/i.test(say) && B.rows.length === 2 || /\brows? of\b/i.test(say), nw = Object.keys(B.mk || {}).filter(k => B.mk[k][1] && !((A && A.mk[k]) || [])[1]);
      if (/\bslide\b/i.test(say) && R0.join() !== B.rows.join() && Math.abs(n1 - n0) <= 100) {
        const up = n1 > n0, cl = own || n1 === n0, ask = C.doSay(raw).replace(/Now there are \d+\.?/, '').trim() + ' Tap or drag a bead.';
        return { w: n1 === n0 ? 5 : n1 < n0 ? 4 : A ? 3 : 2, task: { move: true, ask, start: S => pick(S, { t: 'slide', up, n0, goal: B.rows.slice(), dir: cl ? B.rows.map((x, j) => Math.sign(x - (R0[j] || 0))) : null }),
          check: S => { const t = sumR(S.rows); if (cl ? S.rows.join() === B.rows.join() : t === n1) return true; if (t === n0 && S.rows.join() === R0.join()) return 'Tap a bead to slide it.';
            if (cl) { const r = S.rows.findIndex((x, j) => x !== B.rows[j]); return S.rows.length === 2 ? `${r ? 'Bottom' : 'Top'} row: ${S.rows[r]} on the left.` : `Look at row ${r + 1}. It has ${S.rows[r]}.`; }
            return !A || /\bto make\b|\bleave\b/i.test(say) ? `Now ${t} ${t === 1 ? 'is' : 'are'} on the left.` : t > n0 === up ? `You slid ${Math.abs(t - n0)}.` : 'Go the other way.'; } } }; }
      if (nw.length && nw.length <= 10 && A && R0.join() === B.rows.join()) { const L = nw.map(k => B.mk[k][1]).sort((a, b) => a - b); if (L.some((x, j) => j && x !== L[j - 1] + 1)) return null; const f = L[0] - 1, c = B.mk[nw[0]][0];
        return { w: 3, task: { move: true, ask: f ? `Start at ${f}. Touch each bead. Count on.` : 'Touch each bead. Count.', start: S => pick(S, { t: 'num', ids: nw, L: L.map((x, j) => f + j + 1), c }), check: S => S.cm.ids.every(k => (S.mk[k] || [])[1]) || 'Touch the beads with no number.' } }; }
      const rl = Object.keys(B.rl || {}).filter(k => !((A && A.rl) || {})[k]).map(Number);
      if (A && rl.length > 1 && R0.join() === B.rows.join()) return { w: 3, task: { move: true, ask: `Touch each full row. Count${B.rl[rl[0]][0] > 1 ? ` in ${B.rl[rl[0]][0]}s` : ''}.`, start: S => pick(S, { t: 'row', ids: rl, L: rl.map(k => B.rl[k][0]) }), check: S => S.cm.ids.every(k => S.rl[k]) || 'Touch the next full row.' } };
      const on = say.match(/^Count on(?: the (?:white|ones))?:/i); if (on) { const k = Object.keys(B.mk).length - Object.keys((A && A.mk) || {}).length, z = n1 > 20 ? n1 % 10 : k; return { w: 0, ask: { ask: `How many more beads? [[${z}]]` } }; }
      return null;
    };
  }
  const def = {
    demo(ctx, P) { const C = window.AwsajCount; if (!C) return null; const S0 = ctx.start ? JSON.parse(ctx.start) : ctx.s; for (const J of C.jobs(P, { n: total(S0) })) { const st = plan(C, J); if (st) C.own(st, moveOf(C)); if (st) return C.plan(J, st, { hint: J.kind === 'count' ? 'Touch each bead once. Count.' : 'Now you try. Slide the beads.' }); } return null; },
    // the problem's own first number on the left (the answer stays off the beads)
    fromProb(c, P) { const C = window.AwsajCount, J = C && C.jobs(P)[0], v = J && C.given(J); if (!v || J.kind === 'count' || J.kind === 'tens' || !(v.a >= 0) || v.a > 100) return null; const top = J.kind === 'sum' ? Math.max(J.a, J.r) : v.a; if (+c.show === v.a && (+c.beads >= 100) === (top > 20)) return null; return { beads: top > 20 ? 100 : 20, show: v.a }; },
    key: 'rekenrek', title: 'Rekenrek', icon: '🧮', place: 'band', kit: 'Counting', ctrlAt: 'under', headH: 0, winId: 'p-rekenrek', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) { const nr = num(cfg.beads) >= 100 ? 10 : 2; return { rows: fill(nr, clamp(Math.round(num(cfg.show)) || 0, 0, nr * 10)) }; },
    read: ctx => [{ k: 'n', label: 'Beads on the left', val: String(total(ctx.s)), big: true }],
    controls(ctx) {
      const s = ctx.s, n = total(s), big = s.rows.length > 2;
      return [
        { t: 'btn', k: 'clear', label: 'Clear', ic: 'reset', dis: !n, why: 'Every bead is on the right', run: () => { s.rows = s.rows.map(() => 0); } },
        { t: 'seg', k: 'b', label: 'Beads', val: big ? 100 : 20, opt: true, opts: [[20, '20'], [100, '100']], pick: v => { const nr = +v === 100 ? 10 : 2; s.rows = fill(nr, Math.min(total(s), nr * 10)); s.col = {}; Object.keys(s.rev).forEach(k => { if (/^r\d/.test(k)) delete s.rev[k]; }); } },
        { t: 'btn', k: 'five', label: 'Slide 5 more', ic: 'next', opt: true, dis: n >= s.rows.length * 10, why: 'Every bead is on the left', run: () => { s.rows = fill(s.rows.length, Math.min(n + 5, s.rows.length * 10)); } },
      ];
    },
    // what the model shows (tools_touch_test): the beads (20 or 100), a row's count or the total once shown
    shows(ctx) { const s = ctx.s, out = [String(s.rows.length * 10)]; s.rows.forEach((c, i) => { if (ctx.shown('r' + i)) out.push(String(c)); }); if (ctx.shown('n')) out.push(String(total(s))); return out; },
    // Show steps (Tim, 4 Dec): one part lit a step with the count so far. Up to 2 rows in use: each 5 red, then the white
    // ones ("10 + 3 = 13"); more rows: one row a step ("20 + 10 = 30")
    steps(ctx) {
      const s = ctx.s, n = total(s), used = s.rows.map((c, i) => [c, i]).filter(x => x[0]);
      if (!n) return [];
      const units = [];
      if (used.length <= 2) used.forEach(([c, i]) => { units.push([i, 0, Math.min(5, c), 'red']); if (c > 5) units.push([i, 5, c, 'white']); });
      else used.forEach(([c, i]) => units.push([i, 0, c, '']));
      let a = 0;
      return units.map(([i, j0, j1, cw], k) => {
        const m = j1 - j0, b = a, last = k === units.length - 1; a += m;
        const what = cw ? `Row ${i + 1}: ${m} ${cw}` : `Row ${i + 1}: ${m}`, beads = []; for (let j = j0; j < j1; j++) beads.push(`[data-bead="${i}:${j}"]`);
        return { say: `${what}. ${b ? `${b} + ${m} = ${a}` : a}${last ? `. ${n} beads on the left` : ''}`, run: X => { if (j1 === s.rows[i]) X.rev['r' + i] = true; if (last) X.rev.n = true; }, hi: beads };
      });
    },
    summary: ctx => ({ rows: ctx.s.rows.slice(), total: total(ctx.s), beads: ctx.s.rows.length * 10, coloured: Object.keys(ctx.s.col).length, ink: ctx.s.ink.length }),
    draw(ctx) {
      const C = window.AwsajCount, tm = C && C.moving(ctx) ? ctx.s.cm : null, show = tm || ctx.mode === 'show' && ctx.stp && ctx.stp.demo; if (!show) { delete ctx.s.cm; delete ctx.s.mk; delete ctx.s.rl; ctx._rk0 = ctx._rk1 = null; }
      else { const k = { rows: ctx.s.rows.slice(), mk: Object.assign({}, ctx.s.mk), rl: Object.assign({}, ctx.s.rl) }, j = JSON.stringify(k); if (!ctx._rk1 || ctx._rk1.j !== j) { ctx._rk0 = ctx._rk1; ctx._rk1 = Object.assign(k, { j }); } }
      const MK = ctx.s.mk || {}, RL = ctx.s.rl || {};
      const { s, v } = ctx, sel = ctx.sel || {}, rm = ctx.room(), big = s.rows.length > 2;
      Object.defineProperty(s, '_rh', { value: 0, writable: true, configurable: true, enumerable: false });
      const G0 = geo(s), Ht = rm.w > 40 && rm.h > 40 ? G0.W * rm.h / rm.w : 0;
      s._rh = Ht ? clamp(Math.floor((Ht - 30) / s.rows.length), Math.round(G0.r * (big ? 2.15 : 2.6)), Math.round(G0.r * (big ? 3 : 6))) : G0.rh;
      const G = geo(s), W = G.W, X1 = G.X1;
      let g = `<rect class="rk-frame" x="${X0 - 60}" y="6" width="${X1 - X0 + 90}" height="${G.H - 12}" rx="14"/>`;
      s.rows.forEach((c, i) => {
        const y = 15 + i * G.rh + G.rh / 2, col = s.col['r' + i], on = ctx.shown('r' + i);
        g += `<line class="rk-rail" x1="${X0 - 4}" y1="${y}" x2="${X1 + 20}" y2="${y}"/>`;
        if (show) { const l = RL[i]; g += `<rect x="${X0 - 58}" y="${y - G.r}" width="52" height="${2 * G.r}" rx="10" fill="#fff" stroke="#8b8272" stroke-width="2"/>`; if (l) g += `<text data-rl="${i}" x="${X0 - 32}" y="${y + 1}" font-size="${Math.min(G.r * 1.25, String(l[0]).length > 2 ? 24 : 40)}" font-weight="800" fill="${RC[l[1]] || '#1d2733'}" text-anchor="middle" dominant-baseline="central">${l[0]}</text>`; }
        else g += `<g data-row="${i}"><rect class="w3-hit${sel.row === i ? ' sel' : ''}" x="${X0 - 58}" y="${y - G.rh / 2 + 2}" width="52" height="${G.rh - 4}" rx="10"/><text class="${on ? 'w3-mut' : 'qtxt'}" x="${X0 - 32}" y="${y + 1}" font-size="${Math.min(G.r * 1.2, G.rh * 0.56)}" text-anchor="middle" dominant-baseline="middle">${on ? c : '?'}</text></g>`;
        for (let j = 0; j < 10; j++) g += `<circle class="rk-b ${j < 5 ? 'r' : 'w'}" data-bead="${i}:${j}" cx="${bx(G, j, c)}" cy="${y}" r="${G.r}"${j < 5 && col ? ` style="fill:${col}"` : ''}/>`;
        for (let j = 0; j < 10; j++) { const m = MK[i + ':' + j]; if (!m) continue; const x = bx(G, j, c), r = G.r; g += `<g data-mk="${i}:${j}" pointer-events="none"><circle cx="${x}" cy="${y}" r="${r - r * 0.13}" fill="none" stroke="${RC[m[0]]}" stroke-width="${r * 0.26}"/>` + (m[1] ? `<circle cx="${x}" cy="${y}" r="${r * 0.66}" fill="#fff"/><text x="${x}" y="${y + 1}" font-size="${r * (m[1] > 9 ? 0.82 : 1)}" font-weight="800" fill="#1d2733" text-anchor="middle" dominant-baseline="central">${m[1]}</text>` : '') + '</g>'; }
      });
      if (tm) {
        const ring = (x, y) => `<circle cx="${x}" cy="${y}" r="${G.r + 5}" ${C.HALO.replace('stroke-width="5"', 'stroke-width="4"')} pointer-events="none"/>`;
        s.rows.forEach((c, i) => { const y = 15 + i * G.rh + G.rh / 2;
          if (tm.t === 'slide') for (let j = 0; j < 10; j++) g += `<rect data-bead="${i}:${j}" x="${bx(G, j, c) - G.D / 2}" y="${y - G.rh / 2}" width="${G.D}" height="${G.rh}" fill="transparent" style="cursor:pointer"/>`;
          if (tm.t === 'row' && tm.ids.includes(i) && !RL[i]) g += C.hit('r' + i, X0 - 8, y - G.rh / 2 + 2, 10 * G.D + 26, G.rh - 4, { r: 16, l: 'Count this row' }); });
        if (tm.t === 'slide' && tm.dir) tm.dir.forEach((d, i) => { const c = s.rows[i], y = 15 + i * G.rh + G.rh / 2; if (d > 0 && c < 10) g += ring(bx(G, c, c), y); if (d < 0 && c > 0) g += ring(bx(G, c - 1, c), y); });
        else if (tm.t === 'slide') { const n = total(s); if (tm.up || n > tm.n0) { const i = s.rows.findIndex(c => c < 10); if (i >= 0) g += ring(bx(G, s.rows[i], s.rows[i]), 15 + i * G.rh + G.rh / 2); } else { let i = s.rows.length - 1; while (i > 0 && !s.rows[i]) i--; if (s.rows[i]) g += ring(bx(G, s.rows[i] - 1, s.rows[i]), 15 + i * G.rh + G.rh / 2); } }
        // a tap anywhere on the row counts its next bead, so small beads are easy to touch
        if (tm.t === 'num') s.rows.forEach((c, i) => { const k = tm.ids.find(z => +z.split(':')[0] === i && !(MK[z] || [])[1]); if (k) g += C.hit('b' + k, X0 - 8, 15 + i * G.rh, 10 * G.D + 40, G.rh, { bare: 1, l: 'Count the next bead' }); });
        if (tm.t === 'num') tm.ids.forEach(k => { if ((MK[k] || [])[1]) return; const [i, j] = k.split(':').map(Number), x = bx(G, j, s.rows[i]), y = 15 + i * G.rh + G.rh / 2; g += C.hit('b' + k, x - G.D / 2, y - G.D / 2, G.D, G.D, { r: G.D / 2, l: 'Count this bead' }); });
        if (tm.t === 'slide') C.taps(ctx, Object.assign(() => false, { free: 1 })); else C.taps(ctx, a => { const k = a.slice(1); if (a[0] === 'r') { s.rl[k] = [tm.L[tm.ids.filter(z => s.rl[z]).length], 'g']; return; } s.mk[k] = [tm.c, tm.L[tm.ids.filter(z => (s.mk[z] || [])[1]).length]]; });
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${G.H}" xmlns="${NS}" role="img" aria-label="Rekenrek, ${total(s)} on the left">${g}</svg>`;
      size(ctx, W, G.H);
    },
    parts: '[data-row]',
    partLabel: (ctx, el) => el.dataset.row != null ? `Row ${+el.dataset.row + 1}: ${ctx.s.rows[+el.dataset.row]} on the left` : 'Bead ' + (+el.dataset.bead.split(':')[1] + 1),
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-row], .wyt [data-bead]'); if (!g) return null; return 'r' + (g.dataset.row != null ? g.dataset.row : g.dataset.bead.split(':')[0]); },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^r\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    slide(ctx, i, j) { const s = ctx.s; s.rows[i] = j >= s.rows[i] ? j + 1 : j; },
    // a tap acts at once (no pop-up): a bead slides (with every bead before it); a row's number box shows or hides its count
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const b = el.closest && el.closest('[data-bead]'), r = el.closest && el.closest('[data-row]');
      if (b) { const [i, j] = b.dataset.bead.split(':').map(Number); return ctx.act(() => this.slide(ctx, i, j)); }
      if (r) { const i = +r.dataset.row, k = 'r' + i, on = ctx.shown(k); ctx.sel = { row: i }; return ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: el => { const b = el.closest && el.closest('[data-bead]'); return b ? { i: +b.dataset.bead.split(':')[0] } : null; },
        move: (ref, p) => { const G = geo(ctx.s); let n = 0; for (let j = 0; j < 10; j++) if (p[0] > X0 + G.r + j * G.D + (j >= 5 ? 10 : 0) - G.r * 0.2) n = j + 1; ctx.s.rows[ref.i] = clamp(n, 0, 10); },
      });
    },
    beadC(ctx, i, j) { const s = ctx.s, G = geo(s); return P2S(ctx, bx(G, j, s.rows[i]), 15 + i * G.rh + G.rh / 2); },
    help: [
      { demo: 'tap', say: 'Tap a bead. It slides left with every bead before it.', show: ctx => ({ tap: true, pts: [def.beadC(ctx, 0, 4)] }) },
      { demo: 'drag', say: 'Drag along a row to slide as many beads as you like.', show: ctx => { const a = def.beadC(ctx, 0, 0), G = geo(ctx.s); return { pts: [a, P2S(ctx, X0 + 7 * G.D, 15 + G.rh / 2)] }; } },
      { demo: 'tap', say: 'Tap the ? at the left of a row to see how many are on the left in that row.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-row="0"]')] }) },
      { demo: 'field', say: 'Tap the ? under Beads on the left to check how many.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Flash it: slide some beads, keep the total hidden, and ask "How many? How do you know?" (5 red and 2 white is 7).',
      'One push: slide 5 at once (tap the 5th bead) so students see 5 without counting.',
      '100 beads (the gear): each row is 10; slide whole rows to count in tens.'],
    total,
  };
  (TK.again || (d => { (TK.againQ = TK.againQ || []).push(d); }))(def);      // a problem no plan reads, read once more as the sum it asks for (pvchart.js)
  TK.define(def);
})();
