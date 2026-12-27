/* Kit tool: fingers (Fingers on two hands, 0 to 10). Key and set-up keys as before: { k: 'fingers', n: 0-10, hide: true (the number is ?),
   flash: seconds }. The hands are OUR counting hands, drawn only by HANDS.hand(n, {tone, side}) from tk/hands.js (a copy of
   handoff/mockups/hands/hands.js, the source of truth; never draw hands any other way). Palm toward you, as a child holds up
   their own hands: the left hand (side 'L') on the left, the right hand (side 'R') on the right. Each hand shows a fixed pose,
   0 to 5 fingers up (1 index, 2 adds middle, 3 adds ring, 4 adds little, 5 open hand), so the count fills the left hand first,
   then the right hand. Both hands are one child's hands, so they share one skin tone (Skin, behind the gear; brown by default).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a hand = 1 more finger on that hand (after 5 it goes back to
   a fist, 0). Under the picture: Fingers − / + (1 less / 1 more, in counting order; a "?" when hidden), Flash (the hands show
   for a few seconds, then hide). Behind the gear: "5 and 2" On | Off (the note under the picture), Skin Light | Brown |
   Dark brown, Flash seconds − / +, Hide how many / Show how many, Every finger up, Every finger down.
   Show steps: a number on each raised finger, counting on: the left hand 1, 2, 3 ... (a full hand is 5), then the right hand 6, 7 ...
   State: s.up (10 true / false, left hand index ... thumb, then right hand index ... thumb; kept as a run from each hand's index). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W2 = window.AwsajW2, HANDS = window.HANDS; if (!TK || !W2 || !HANDS) return;
  const { clamp, int, num, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  // the view is just the two hands (each 120 x 160, as hands.js draws them) with a small gap: they draw as big as the room allows
  const HW = 120, HH = 160, GAP = 14, W = HW * 2 + GAP, H = HH, HX = [0, HW + GAP];
  const N = s => s.up.filter(Boolean).length;
  const cntH = (s, h) => s.up.slice(h * 5, h * 5 + 5).filter(Boolean).length;
  const setH = (s, h, c) => { for (let i = 0; i < 5; i++) s.up[h * 5 + i] = i < c; };
  const setN = (s, n) => { n = clamp(n, 0, 10); setH(s, 0, Math.min(n, 5)); setH(s, 1, Math.max(0, n - 5)); };
  const TONES = [['light', 'Light'], ['brown', 'Brown'], ['dark', 'Dark brown']];
  // where each raised finger's pad is in a left hand (side 'L') drawn by hands.js, for poses 1 to 5, in counting order
  // (index, middle, ring, little, thumb); a right hand is its mirror image. Used only to place the Show steps numbers.
  const TIP = { 1: [[39.7, 22.1]], 2: [[34, 22.7], [59.5, 16.4]], 3: [[32.1, 23.8], [58.1, 16.3], [82.6, 23.2]],
    4: [[26.2, 24], [51.2, 16.4], [75.1, 22.7], [94, 37.9]], 5: [[32, 24.5], [58.6, 16.4], [84.1, 23], [104, 38.9], [14, 67]] };
  // the count numbers (Show steps): the first s.cnt fingers that are up, in counting order
  const cntOf = (s, k) => { if (!s.cnt || !s.up[k]) return 0; const n = s.up.slice(0, k + 1).filter(Boolean).length; return n <= s.cnt ? n : 0; };
  // Show me: s.bd = { finger 0-9: [number, colour] } (a number on a raised finger, in its part's colour), s.hb = { hand: [text, colour] }
  const FC = { o: '#e07a1f', g: '#1e8a4c', p: '#7b4fd1', a: '#1857b8', '': '#1f2a37' };
  const badge2 = (x, y, n, c, k) => `<g data-bd="${k}" pointer-events="none"><circle cx="${x}" cy="${y}" r="9.5" fill="${FC[c] || FC['']}" stroke="#fff" stroke-width="1.5"/>${n ? `<text x="${x}" y="${y + 0.5}" font-size="12" font-weight="800" fill="#fff" text-anchor="middle" dominant-baseline="central">${n}</text>` : ''}</g>`;
  function anim(ctx) {
    const M = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'), a = ctx._fg0, b = ctx._fg1; if (!M || !svg || !a || !b) return null; const q = M.seq(svg);
    const hs = [0, 1].filter(h => a.up.slice(h * 5, h * 5 + 5).join() !== b.up.slice(h * 5, h * 5 + 5).join()); if (hs.length) q.fade(hs.map(h => svg.querySelector(`[data-hand="${h}"]`)), { gap: 500 });
    const nw = Object.keys(b.bd).filter(k => JSON.stringify(a.bd[k]) !== JSON.stringify(b.bd[k])).sort((x, y) => (b.bd[x][0] || +x) - (b.bd[y][0] || +y)); if (nw.length) q.appear(nw.map(k => svg.querySelector(`[data-bd="${k}"]`)), { gap: 480 });
    const lb = Object.keys(b.hb).filter(k => JSON.stringify(a.hb[k]) !== JSON.stringify(b.hb[k])); if (lb.length) q.fade(lb.map(k => svg.querySelector(`[data-hb="${k}"]`)), { gap: 400 });
    return q.play();
  }
  function plan(C, J) {
    const st = [], go = C.goer(st, anim), SP = C.SP, k = J.kind, up = C.upto, bl = x => SP('a', x), F = n => `${n} finger${n === 1 ? '' : 's'}`;
    const hands = (l, r) => S => { S.up = new Array(10).fill(false); setH(S, 0, l); setH(S, 1, r); }, put = (S, n) => { S.up = new Array(10).fill(false); setN(S, n); }, clr = S => { S.bd = {}; S.hb = {}; S.cnt = 0; };
    const num = (S, a, b, c, n0) => { let q = 0; for (let i = 0; i < 10; i++) if (S.up[i]) { if (q >= a && q < b) S.bd[i] = [n0 == null ? 0 : q - n0 + 1, c]; q++; } };
    const h2 = (S, l, r, c1, c2) => { S.hb = {}; if (l != null) S.hb[0] = [l, c1]; if (r != null) S.hb[1] = [r, c2]; };
    if (k === 'count') { const n = J.n; if (n === 0) { go('Look at the fingers. Is any finger up?', S => { clr(S); put(S, 0); }); go(`No fingers are up. That is ${bl('0')}. We say zero.`); return st; } if (n < 1 || n > 10) return null; if (J.give) { go(`We need ${SP('o', n)}.`, S => { clr(S); put(S, 0); }); go(`Put up 1 at a time: ${up(1, n, 1)}.`, S => { put(S, n); num(S, 0, n, 'o', 0); }); go(`Stop at ${n}. That is ${bl(n)}.`); return st; }
      if (n <= 5) { go('Look at the fingers that are up.', S => { clr(S); put(S, n); }); go(`Count: ${up(1, n, 1)}.`, S => num(S, 0, n, 'o', 0)); go(`There ${n === 1 ? 'is' : 'are'} ${bl(n)}.`); }
      else { go(`1 full hand is ${SP('o', 5)}.`, S => { clr(S); put(S, n); h2(S, 5, null, 'o'); }); go(`Count on: ${up(6, n, 1)}.`, S => num(S, 5, n, 'g', 0)); go(`5 and ${n - 5} make ${bl(n)}.`, S => h2(S, 5, n - 5, 'o', 'g')); } return st; }
    if (k === 'sum' || k === 'double') { let { a, b, r, op } = J; if (k === 'double') { b = a; op = '+'; } const so = k === 'double' ? `So double ${a} is ${bl(r)}.` : C.so(J); if (Math.max(a, r) > 10) return null;
      if (J.role === 'a') { if (op === '+') [a, b] = [b, a]; else { if (r < 1) return null; go(`${F(r)} ${r === 1 ? 'is' : 'are'} left.`, S => { clr(S); put(S, r); num(S, 0, r, 'o'); }); go(`Put the ${SP('g', b)} back up.`, S => { put(S, a); num(S, r, a, 'g'); }); go(`${r} and ${b} make ${bl(a)}.<br>${so}`); return st; } }
      if (op === '-') { if (a < 1) return null; go(`Put up ${SP('y', a)}.`, S => { clr(S); put(S, a); }); go(J.role === 'b' ? `Put some down. Leave ${SP('y', r)}.` : `Put ${SP('g', b)} down.`, S => put(S, r)); go(J.role === 'b' ? `${bl(b)} went down.<br>${so}` : `${r ? `Count what is left: ${up(1, r, 1, 1)}.` : 'No fingers are up.'}<br>${so}`, S => num(S, 0, r, 'o', 0)); return st; }
      if (J.role !== 'r' && k === 'sum') { if (a < 1) return null; go(`Put up ${SP('o', a)}.`, S => { clr(S); put(S, a); num(S, 0, a, 'o'); }); if (!b) { go(`That is all ${SP('y', r)}. No more to put up: ${SP('a', 0)}.<br>${so}`); return st; } go(`Put up more to make ${SP('y', r)}.`, S => { put(S, r); num(S, a, r, 'g'); }); go(`Count the green: ${up(1, b, 1, 1)}.<br>${so}`, S => num(S, a, r, 'g', a)); return st; }
      if (a < 1 || r < 1) return null; const two = a <= 5 && b <= 5 && b > 0;
      go(`Put up ${SP('o', a)}.`, S => { clr(S); if (two) hands(a, 0)(S); else put(S, a); num(S, 0, a, 'o'); if (two) h2(S, a, null, 'o'); }); go(k === 'double' ? `Double: the same on the other hand. Put up ${SP('g', b)}.` : `Put up ${SP('g', b)} more.`, S => { if (two) hands(a, b)(S); else put(S, r); num(S, a, r, 'g'); if (two) h2(S, a, b, 'o', 'g'); }); go(`${b ? `Count on from ${a}: ${up(a + 1, r, 1, 1)}.` : `0 more is still ${bl(r)}.`}<br>${so}`, S => num(S, a, r, 'g', 0)); return st; }
    if (k === 'part' || k === 'bond') { const w = J.w, p = k === 'part' ? J.p : J.a, o = w - p; if (w < 1 || w > 10) return null; go(`The whole is ${SP('y', w)}.`, S => { clr(S); put(S, w); }); go(`One part ${k === 'part' ? 'is' : 'can be'} ${SP(k === 'part' ? 'o' : 'a', p)}.`, S => num(S, 0, p, 'o', 0)); go(`Count the other part: ${o ? up(1, o, 1, 1) : bl(0)}.<br>${p} and ${bl(o)} make ${w}.`, S => num(S, p, w, 'g', p)); return st; }
    if (k === 'one' || k === 'nb' || k === 'inv') { const n = J.n, w = k === 'one' ? J.w : (k === 'nb' ? J.dir > 0 : !J.up) ? 'more' : 'less'; if (n < 1 || n > 10 || (w !== 'less' && n > 9)) return null; go(`Put up ${SP('y', n)}.`, S => { clr(S); put(S, n); }); if (w !== 'more') { go('1 less: put 1 down.', S => put(S, n - 1)); if (w === 'both') go(`1 less than ${n} is ${bl(n - 1)}.`); } if (w !== 'less') go(w === 'both' ? `Back to ${n}. 1 more: put 1 up.` : '1 more: put 1 up.', S => { clr(S); put(S, n + 1); num(S, n, n + 1, 'g'); });
      go(k === 'nb' ? `${bl(J.r)} comes ${J.dir > 0 ? 'after' : 'before'} ${n}.` : k === 'inv' ? `The number is ${bl(J.r)}.` : `1 ${w === 'less' ? 'less' : 'more'} than ${n} is ${bl(w === 'less' ? n - 1 : n + 1)}.`, S => num(S, 0, w === 'less' ? n - 1 : n + 1, 'o', 0)); return st; }
    if (k === 'seq') { const { v, d } = J, i0 = J.hid.indexOf(true); if (Math.abs(d) !== 1 || i0 < 1 || J.hid.slice(i0).some(x => !x) || Math.max(...v) > 10 || Math.min(...v) < 0) return null; const p = v[i0 - 1], L = v[v.length - 1]; go(`Put up ${SP('y', p)}.`, S => { clr(S); put(S, p); }); go(d > 0 ? 'Each time put 1 more up.' : 'Each time put 1 down.', S => put(S, L)); go(`Count ${d > 0 ? 'on' : 'back'}: ${p}, ${v.slice(i0).map(bl).join(', ')}.`, S => num(S, 0, L, 'o', 0)); return st; }
    // counting in 5s: full hands (up to 10 on one child's 2 hands)
    if ((k === 'times' && J.m === 5 && J.role === 'r' || k === 'groups' && J.m === 5 || k === 'skip' && J.d === 5) && (k === 'skip' ? (J.n = J.last) : J.k * 5) <= 10) { const g = k === 'skip' ? J.last / 5 : J.k; go(`1 hand is ${SP('o', 5)}.`, S => { clr(S); hands(5, 0)(S); h2(S, 5, null, 'o'); }); go(`Put up ${g} ${g === 1 ? 'hand' : 'hands'}.`, S => { hands(5, g > 1 ? 5 : 0)(S); }); go(`Count in 5s: ${up(5, g * 5, 5, 1)}.`, S => h2(S, 5, g > 1 ? 10 : null, 'o', 'a')); return st; }
    if (k === 'more' && Math.max(J.a, J.b) <= 5 && J.a !== J.b) { const { a, b, r } = J; go(`Put up ${SP('o', a)} and ${SP('g', b)}.`, S => { clr(S); hands(a, b)(S); h2(S, a, b, 'o', 'g'); }); go(`${Math.max(a, b)} has ${Math.abs(a - b)} more.`, S => { num(S, 0, a, 'o', 0); num(S, a, a + b, 'g', a); }); go(`So ${bl(J.sg ? a : r)} is ${J.sg ? (J.sg === '<' ? 'less' : 'greater') : J.lo ? 'less' : 'greater'}${J.sg ? ` than ${b}` : ''}.`); return st; }
    if (k === 'share' && !J.grp && J.k === 2 && J.r <= 5 && J.r >= 1 && J.role === 'r') { const { w, r } = J; go(`Put up ${SP('y', w)}.`, S => { clr(S); put(S, w); }); go(`${J.dq ? 'Double' : J.unit === 'half' ? 'Half' : 'Shared by 2'} means the same on each hand.`, S => hands(r, r)(S)); go(`Each hand has ${bl(r)}.`, S => h2(S, r, r, 'a', 'a')); return st; }
    return null;
  }
  const badge = (x, y, n) => `<g data-fn="${n}" pointer-events="none"><circle cx="${x}" cy="${y}" r="9" fill="#1f2a37" stroke="#fff" stroke-width="1.5"/><text x="${x}" y="${y + 0.5}" font-size="11" font-weight="700" fill="#fff" text-anchor="middle" dominant-baseline="middle">${n}</text></g>`;
  function hand(ctx, h) {
    const s = ctx.s, c = cntH(s, h), x0 = HX[h], side = h ? 'R' : 'L';
    let g = `<g class="fg-hand" data-hand="${h}"><rect class="w2-hit" x="${x0}" y="0" width="${HW}" height="${HH}" rx="12"/>` +
      HANDS.hand(c, { tone: s.tone, side, attrs: `x="${x0}" y="0" width="${HW}" height="${HH}" pointer-events="none"` });
    (TIP[c] || []).forEach(([tx, ty], i) => { const n = cntOf(s, h * 5 + i); if (n) g += badge(x0 + (h ? HW - tx : tx), ty + 3, n); const b = s.bd && s.bd[h * 5 + i]; if (b) g += badge2(x0 + (h ? HW - tx : tx), ty + 3, b[0], b[1], h * 5 + i); });
    if (s.hb && s.hb[h]) g += `<g data-hb="${h}" pointer-events="none"><rect x="${x0 + HW / 2 - 17}" y="98" width="34" height="30" rx="8" fill="#fff" stroke="${FC[s.hb[h][1]]}" stroke-width="3"/><text x="${x0 + HW / 2}" y="113.5" font-size="22" font-weight="800" fill="${FC[s.hb[h][1]]}" text-anchor="middle" dominant-baseline="central">${s.hb[h][0]}</text></g>`;
    return g + '</g>';
  }
  /* Try it: tap a hand to put 1 finger up (or down, when the step takes some away), or touch each finger to count it. Check
     looks at how many fingers are up */
  function moveOf(C) {
    const F = n => `${n} ${n === 1 ? 'finger is' : 'fingers are'} up.`;
    return (A, B, say, i, last, raw) => {
      if (last) return null; const U0 = A ? A.up : new Array(10).fill(false), n0 = U0.filter(Boolean).length, n1 = B.up.filter(Boolean).length, c2 = (u, h) => u.slice(h * 5, h * 5 + 5).filter(Boolean).length;
      const set = (S, m) => { S.up = U0.slice(); S.bd = A ? JSON.parse(JSON.stringify(A.bd || {})) : {}; S.hb = {}; S.cnt = 0; S.cm = m; };
      if (n0 !== n1 && /\bput\b/i.test(say)) { const up = n1 > n0, two = /same on the other hand/i.test(say);
        return { w: up ? A ? 3 : 2 : 4, task: { move: true, ask: C.doSay(raw) + (up ? ' Tap a hand.' : ' Tap a hand to put 1 down.'), start: S => { const h0 = [c2(U0, 0), c2(U0, 1)]; set(S, { t: up ? 'up' : 'dn', h0, on: [0, 1].filter(h => up ? h0[h] < 5 && !(two && h0[h] > h0[1 - h]) : h0[h] > 0) }); if (!up) S.bd = {}; },
          check: S => { const n = N(S); if (two && c2(S.up, 0) !== c2(S.up, 1)) return 'The 2 hands are not the same.'; return n === n1 || (n === n0 ? up ? 'Tap a hand to put 1 finger up.' : 'Tap a hand to put 1 finger down.' : F(n)); } } }; }
      const nw = Object.keys(B.bd || {}).filter(k => B.bd[k][0] && !((A && A.bd[k]) || [])[0]).map(Number).sort((a, b) => a - b); if (!A || !nw.length || n0 !== n1) return null; const L = nw.map(k => B.bd[k][0]), f = n1 > 5 && nw[0] === 5 ? 5 : 0;
      return { w: 3, task: { move: true, ask: f ? 'Start at 5. Touch each finger. Count on.' : 'Touch each finger. Count.', start: S => { set(S, { t: 'num', ids: nw, L: L.map((x, j) => f + j + 1), c: B.bd[nw[0]][1] }); }, check: S => S.cm.ids.every(k => (S.bd[k] || [])[0]) || 'Touch the fingers with no number.' } };
    };
  }
  function overOf(ctx, C) {
    const s = ctx.s, m = s.cm; let g = '';
    // a tap on the hand counts its next finger, so a small fingertip is easy to touch
    if (m.t === 'num') [0, 1].forEach(h => { const k = m.ids.find(z => Math.floor(z / 5) === h && !(s.bd[z] || [])[0]); if (k != null) g += C.hit('f' + k, HX[h] + 2, 2, HW - 4, HH - 4, { bare: 1, r: 12, l: 'Count the next finger' }); });
    if (m.t === 'num') [0, 1].forEach(h => (TIP[cntH(s, h)] || []).forEach(([tx, ty], i) => { const k = h * 5 + i; if (!m.ids.includes(k) || (s.bd[k] || [])[0]) return; g += C.hit('f' + k, HX[h] + (h ? HW - tx : tx) - 12, ty - 11, 24, 30, { r: 12, l: 'Count this finger' }).replace('stroke-width="5" stroke-dasharray="13 9"', 'stroke-width="1.8" stroke-dasharray="4.5 3"'); }));
    else m.on.forEach(h => { const c = cntH(s, h), full = m.t === 'up' ? c >= 5 : c <= 0; g += C.hit('h' + h, HX[h] + 2, 2, HW - 4, HH - 4, { r: 12, back: full, bare: full, l: m.t === 'up' ? 'Put 1 finger up' : 'Put 1 finger down' }).replace('stroke-width="5" stroke-dasharray="13 9"', 'stroke-width="1.8" stroke-dasharray="5 3.5"').replace('.1)', '.04)'); });
    C.taps(ctx, a => { const k = +a.slice(1); if (a[0] === 'f') { s.bd[k] = [m.L[m.ids.filter(z => (s.bd[z] || [])[0]).length], m.c]; return; } const c = cntH(s, k), z = m.h0[k]; setH(s, k, m.t === 'up' ? (c >= 5 ? z : c + 1) : (c <= 0 ? z : c - 1)); if (m.t === 'up') Object.keys(s.bd).forEach(q => { if (!s.up[q]) delete s.bd[q]; }); });
    return g;
  }
  const handName = h => h ? 'The right hand' : 'The left hand';
  const def = {
    demo(ctx, P) { const C = window.AwsajCount; if (!C) return null; const S0 = ctx.start ? JSON.parse(ctx.start) : ctx.s; for (const J of C.jobs(P, { n: N(S0) })) { const st = plan(C, J); if (st) C.own(st, moveOf(C)); if (st) return C.plan(J, st, { hint: J.kind === 'count' ? 'Touch each finger once. Count.' : 'Now you try. Tap the hands.' }); } return null; },
    // the problem's first number on the hands (never the answer): 7 - 3 opens with 7 up, 4 + 3 with 4 up
    fromProb(c, P) { const C = window.AwsajCount, J = C && C.jobs(P)[0], v = J && C.given(J); return !v || J.kind === 'count' || J.kind === 'tens' || v.a > 10 || v.a < 0 || int(c.n, -1) === v.a ? null : { n: v.a, flash: c.flash }; },
    key: 'fingers', title: 'Fingers', icon: '✋', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-fingers',
    winW: (ctx, AW) => Math.min(AW * 0.5, 640),
    init(cfg) { const s = { up: new Array(10).fill(false), five: true, tone: 'brown', flash: clamp(num(cfg.flash, 2), 0.5, 10), cnt: 0 }; setN(s, int(cfg.n, 3)); s.rev = cfg.hide ? {} : { n: true }; return s; },
    // an older saved state: each hand keeps how many fingers it had up, drawn as that hand's pose
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.up)) s.up = new Array(10).fill(false); const a = cntH(s, 0), b = cntH(s, 1); setH(s, 0, a); setH(s, 1, b); s.cnt = s.cnt || 0; if (!HANDS.TONES[s.tone]) s.tone = 'brown'; },
    // how many is the Fingers − / + value (a "?" until shown): no readings row, so the picture keeps its room
    read: () => [],
    note(ctx) { if (ctx.mode === 'show') return ''; const s = ctx.s, n = N(s), l = cntH(s, 0); return s.five && ctx.shown('n') && n > 5 && l === 5 ? `<span class="w2-big">5 and ${n - 5}</span>` : ''; },
    controls(ctx) {
      const s = ctx.s, n = N(s), on = ctx.shown('n');
      const set = d => () => { const m = n + d; if (m < 0 || m > 10) { ctx.toast(m < 0 ? 'Every finger is down' : 'Every finger is up'); return false; } s.cnt = 0; setN(s, m); };
      return [
        { t: 'step', k: 'n', label: 'Fingers', val: n, html: on ? String(n) : '?', min: 0, max: 10, inc: set(1), dec: set(-1) },
        { t: 'btn', k: 'flash', label: `Flash: show the hands for ${s.flash} seconds`, html: 'Flash', ic: 'eye', noUndo: true, run: () => this.flash(ctx) },
        { t: 'seg', k: 'five', label: 'Say "5 and 2"', val: s.five ? 1 : 0, opt: true, opts: [[1, 'On'], [0, 'Off']], pick: v => { s.five = !!+v; } },
        { t: 'seg', k: 'tone', label: 'Skin', val: s.tone, opt: true, opts: TONES, pick: v => { s.tone = HANDS.TONES[v] ? v : 'brown'; } },
        { t: 'step', k: 'fl', label: 'Flash seconds', val: s.flash, min: 1, max: 10, opt: true, inc: () => { s.flash = clamp(Math.floor(s.flash) + 1, 1, 10); }, dec: () => { s.flash = clamp(Math.ceil(s.flash) - 1, 1, 10); } },
        on ? { t: 'btn', k: 'hide', label: 'Hide how many (?)', ic: 'eyeoff', opt: true, run: () => { s.rev.n = false; s.all = false; } }
          : { t: 'btn', k: 'hide', label: 'Show how many', ic: 'eye', opt: true, run: () => { s.rev.n = true; } },
        { t: 'btn', k: 'up', label: 'Every finger up', ic: 'plus', opt: true, dis: n === 10, why: 'Every finger is up', run: () => { s.cnt = 0; setN(s, 10); } },
        { t: 'btn', k: 'dn', label: 'Every finger down', ic: 'minus', opt: true, dis: n === 0, why: 'Every finger is down', run: () => { s.cnt = 0; setN(s, 0); } },
      ];
    },
    // what the model shows (tools_touch_test): how many (when shown), the "5 and 2" note, the count numbers on the fingers
    shows(ctx) {
      const s = ctx.s, n = N(s), out = []; if (ctx.cov) return out;
      if (ctx.shown('n')) { out.push(String(n)); if (s.five && n > 5 && cntH(s, 0) === 5) out.push(`5 and ${n - 5}`); }
      for (let k = 0; k < 10; k++) { const c = cntOf(s, k); if (c) out.push(String(c)); }
      return out;
    },
    // how many fingers is the problem's answer (not a number it gives): it is a "?" until shown
    hideAnswer(cfg, A) { const n = int(cfg.n, 3); if (A.hit(n)) cfg.hide = true; return cfg; },
    // Show steps: each raised finger lit as it is counted (its number on it), the left hand first; a full left hand is
    // one step (5), then count on with the right hand; the last step is how many
    steps(ctx) {
      const s = ctx.s, n = N(s), l = cntH(s, 0), pl = k => `${k} ${k === 1 ? 'finger' : 'fingers'}`;
      if (!n) return [{ say: 'Both hands are fists: 0 fingers', hi: '[data-hand] > .w2-hit', run: S => { S.rev.n = true; } }];
      const out = []; let k0 = 0;
      if (l === 5 && n > 5) { out.push({ say: 'The left hand is a full hand: 5', hi: '[data-hand="0"] > .w2-hit', run: S => { S.cnt = 5; } }); k0 = 5; }
      for (let k = k0 + 1; k <= n; k++) out.push({ say: k === 1 ? '1 finger' : `${k - 1} + 1 = ${pl(k)}`, hi: `[data-fn="${k}"]`, run: S => { S.cnt = k; } });
      out.push({ say: n > 5 && l === 5 ? `5 and ${n - 5} make ${n}: ${pl(n)}` : `There are ${pl(n)}`, hi: '[data-hand] > .w2-hit', run: S => { S.cnt = n; S.rev.n = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { n: N(s), up: s.up.map(x => x ? 1 : 0).join(''), left: cntH(s, 0), right: cntH(s, 1), tone: s.tone, covered: !!ctx.cov, ink: s.ink.length }; },
    draw(ctx) {
      const { v } = ctx;
      const C = window.AwsajCount, tm = C && C.moving(ctx); if (!tm && !(ctx.mode === 'show' && ctx.stp && ctx.stp.demo)) { delete ctx.s.cm; delete ctx.s.bd; delete ctx.s.hb; ctx._fg0 = ctx._fg1 = null; }
      else { const k = { up: ctx.s.up.map(x => x ? 1 : 0), bd: Object.assign({}, ctx.s.bd), hb: Object.assign({}, ctx.s.hb) }, j = JSON.stringify(k); if (!ctx._fg1 || ctx._fg1.j !== j) { ctx._fg0 = ctx._fg1; ctx._fg1 = Object.assign(k, { j }); } }
      let g = hand(ctx, 0) + hand(ctx, 1);
      if (ctx.cov) g += `<g data-cover="1"><rect class="w2-cover" x="2" y="2" width="${W - 4}" height="${H - 4}" rx="12"/><text class="w2-cover-t" x="${W / 2}" y="70" font-size="20" text-anchor="middle" dominant-baseline="middle">How many fingers?</text><text class="w2-cover-t" x="${W / 2}" y="98" font-size="12" text-anchor="middle" dominant-baseline="middle">Tap to see them again</text></g>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Two hands: the left hand shows ${cntH(ctx.s, 0)}, the right hand shows ${cntH(ctx.s, 1)}">${g}${tm ? overOf(ctx, C) : ''}</svg>`;
      size(ctx, W, H);
    },
    flash(ctx) { clearTimeout(ctx._fl); ctx.cov = false; ctx.draw(); ctx._fl = setTimeout(() => { if (!ctx.root.isConnected) return; ctx.cov = true; ctx.draw(); }, ctx.s.flash * 1000); ctx.toast(`Look! The hands hide in ${ctx.s.flash} seconds`); },
    onReset(ctx) { ctx.cov = false; clearTimeout(ctx._fl); },
    parts: '[data-hand]',
    partLabel: (ctx, el) => { const h = +el.dataset.hand, c = cntH(ctx.s, h); return `${handName(h)}, ${c} ${c === 1 ? 'finger' : 'fingers'} up. Tap for 1 more`; },
    // a tap acts at once (no pop-up): that hand shows 1 more finger; after 5 it goes back to a fist (0)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      if (ctx.cov) { ctx.cov = false; clearTimeout(ctx._fl); return ctx.draw(); }
      const h = el.closest && el.closest('[data-hand]'); if (!h) return;
      const k = +h.dataset.hand, c = (cntH(s, k) + 1) % 6;
      return ctx.act(() => { setH(s, k, c); s.cnt = 0; });
    },
    mount(ctx) { window.AwsajW1.gestures(ctx, { noRing: () => true }); },
    handC: (ctx, h) => P2S(ctx, HX[h] + HW / 2, HH * 0.6),
    help: [
      { demo: 'tap', say: 'Tap a hand for 1 more finger on that hand. After 5 it goes back to a fist.', show: ctx => ({ tap: true, pts: [def.handC(ctx, 0)] }) },
      { demo: 'step', say: 'Use Fingers − and + under the hands for 1 less or 1 more finger. The left hand fills first.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="n"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'Tap Flash: the hands show, then hide. How many fingers?', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="flash"]')] }) },
    ],
    tips: ['Flash the hands and ask "How many fingers? How did you know so fast?"',
      'A full hand is 5: "5 and 2 make 7". The note under the hands says it.',
      'Tap the right hand to show 5 and 1, 5 and 2 ... Ask "How many fingers are down?" to talk about bonds to 10.',
      'Change the skin tone behind the gear (Skin).'],
    coach: [
      { at: ctx => R2S(ctx, HX[0], 0, HW, HH), say: 'Tap a hand for 1 more finger. After 5 it is a fist again.', side: 'right' },
      HELPBTN],
    N, setN,
  };
  TK.define(def);
})();
