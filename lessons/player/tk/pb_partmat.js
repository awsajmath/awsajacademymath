/* Kit tool: partmat (Part-whole mat with counters, planned tool batch B). Set-up keys:
     whole, parts ([a, b]; any can be "?": worked out from the others, or answer / answers), kind ("counter", a picture
     kind such as "apple", or "ten": tens rods and ones for partitioning; a whole over 30 uses tens and ones too),
     start ("whole": every counter in the whole, the default; "parts": already split a and b), side (where the whole sits:
     "top", the default, "left", "right", "bottom"), hide ("part": the second part sits under a cup; "whole": the whole's
     number starts as "?"), facts (true: the four facts show), answer, label.
   The lessons use { whole, parts, start }, { whole, parts, start, hide: "part" }, { whole, parts, hide } and
   { whole, parts, kind: "ten", start } (whole 1 to 28).
   The counters stay on the mat: they only land in a circle (a drop anywhere else puts them back), and the whole's count is
   fixed (move, never add). Tens rods and ones keep the base-ten colors (pm-rod, pm-rod one; Tim, 4 Dec, style A).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag a counter into another circle; tap a counter = it moves
   (from the whole into the picked part, else the first part; from a part back to the whole); tap a circle = pick it; tap
   a "?" box = show it (again: hide it); tap the cup = lift it; tap a fact = light the circles. Under the picture: for a
   picked part its count − / + (moves counters from or back to the whole) and Cup / Lift the cup; else Make the parts and
   Slide back. Behind the gear: No facts | + − Facts. Show steps: the whole, then
   one part moved out, then the other part. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PB = window.AwsajPB; if (!TK || !W1 || !W2 || !PB) return;
  const { esc, fmt, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const FACTH = 100;
  // the mat fills its room (Tim, 4 Dec): with the whole on top (the lessons' default) the mat is wide, the whole's number
  // box beside its circle, so the circles are as big as the room allows
  const DIM = { top: [1100, 845], bottom: [1000, 910], left: [1000, 910], right: [1000, 910] };
  const GEO = {
    top: [[550, 205, 195], [250, 545, 200], [850, 545, 200]],
    bottom: [[500, 630, 180], [240, 200, 165], [760, 200, 165]],
    left: [[290, 440, 215], [760, 215, 160], [760, 650, 160]],
    right: [[710, 440, 215], [240, 215, 160], [240, 650, 160]],
  };
  const PNAME = { top: ['left part', 'right part'], bottom: ['left part', 'right part'], left: ['top part', 'bottom part'], right: ['top part', 'bottom part'] };
  const cname = (s, c) => c ? PNAME[s.side][c - 1] : 'whole';
  const sumAt = (s, c) => s.pc.filter(p => p.loc === c).reduce((a, p) => a + p.v, 0);
  /* the layout for the room (Tim, 4 Dec: the picture fills the tool area, large and centered): with the whole on top, the
     parts move out sideways or down to match the room's shape (the whole's box beside it, the parts' boxes under them or
     beside them, outside); then the mat is centered in its room. s._lay (kept off the saved state) is set in draw. */
  function layFor(s, ra) {
    const fh = s.facts ? FACTH : 0;
    if (s.side !== 'top' || !(ra > 0)) {
      const [W0, H0] = DIM[s.side], C = GEO[s.side].map(c => c.slice());
      const box = C.map(([cx, cy, R], c) => s.side === 'top' && !c ? [cx + R + 105, cy] : [cx, cy + R + 50]);
      return pad({ W: W0, BH: H0, C, box }, ra, fh);
    }
    const R = 200, D = 2 * R + 30, P = 8, BX = 190;
    let best = null;
    for (const under of [false, true]) for (let i = 0; i <= 16; i++) {
      const dy = R + 50 + (D - R - 50) * i / 16, dx = Math.sqrt(D * D - dy * dy);
      if (dx < R + 12) continue;      // a tall room (a 1920 board): the two parts stay side by side, never one on the other
      const W = (under ? Math.max(dx + R, R + BX) * 2 : (dx + R + BX) * 2) + 2 * P, BH = 2 * R + dy + 2 * P + (under ? 92 : 0);
      const k = Math.min(ra / W, 1 / (BH + fh));
      if (!best || k > best.k * 1.001) best = { k, under, dx, dy, W, BH };
    }
    const { under, dx, dy, W, BH } = best, cx = W / 2, cy = P + R;
    const C = [[cx, cy, R], [cx - dx, cy + dy, R], [cx + dx, cy + dy, R]];
    const box = [[cx + R + 105, cy], ...[1, 2].map(c => under ? [C[c][0], C[c][1] + R + 50] : [C[c][0] + (c === 1 ? -1 : 1) * (R + 20 + 85), C[c][1]])];
    return pad({ W, BH, C, box }, ra, fh);
  }
  // the room's shape: the mat centered in it (more width, or more height over and under it)
  function pad(L, ra, fh) {
    if (!(ra > 0)) return L;
    const H = L.BH + fh;
    if (L.W / H < ra) { const ox = (H * ra - L.W) / 2; L.W += 2 * ox; L.C.forEach(c => { c[0] += ox; }); L.box.forEach(b => { b[0] += ox; }); }
    else { const oy = (L.W / ra - H) / 2; L.BH += 2 * oy; L.C.forEach(c => { c[1] += oy; }); L.box.forEach(b => { b[1] += oy; }); }
    return L;
  }
  const LAY = s => s._lay || layFor(s, 0);
  const MW = s => LAY(s).W, BASEH = s => LAY(s).BH, H = s => BASEH(s) + (s.facts ? FACTH : 0);
  const CIRC = s => LAY(s).C;
  // the center of a circle's number box: under its circle (the whole on top: beside it; a wide room: the parts' too)
  const boxAt = (s, c) => LAY(s).box[c];
  const noun = (s, n) => s.kind === 'ten' ? (n === 1 ? 'piece' : 'pieces') : s.kind === 'counter' ? (n === 1 ? 'counter' : 'counters') : window.AwsajP1 ? window.AwsajP1.kindWord(s.kind, n) : (n === 1 ? s.kind : s.kind + 's');
  // where each piece sits: tens rods first, then ones / counters in rows of five, centred in its circle
  function place(s) {
    const pos = {};
    [0, 1, 2].forEach(c => {
      const [cx, cy, R] = CIRC(s)[c], ps = s.pc.filter(p => p.loc === c).sort((a, b) => b.v - a.v || a.id - b.id);
      const tens = ps.filter(p => p.v === 10), ones = ps.filter(p => p.v === 1);
      if (s.kind === 'ten') {
        const rows = Math.ceil(ones.length / 5), bw = tens.length * 30 + (ones.length ? Math.min(5, ones.length) * 26 + (tens.length ? 16 : 0) : 0), bh = Math.max(tens.length ? 120 : 0, rows * 26);
        const k = Math.min(1.7, (R * 1.45) / Math.max(1, bw), (R * 1.3) / Math.max(1, bh)), x0 = cx - bw * k / 2, y0 = cy - bh * k / 2;
        tens.forEach((p, i) => { pos[p.id] = { x: x0 + (i * 30 + 13) * k, y: y0 + 60 * k, k, ten: true }; });
        ones.forEach((p, i) => { pos[p.id] = { x: x0 + (tens.length * 30 + (tens.length ? 16 : 0) + (i % 5) * 26 + 12) * k, y: y0 + (Math.floor(i / 5) * 26 + 12) * k, k }; });
      } else {
        const n = ones.length, cols = Math.min(5, Math.max(1, n)), rows = Math.ceil(n / 5) || 1, cell = Math.min(s.dm ? 110 : 84, R * 1.0 / Math.hypot(cols / 2, rows / 2), R * 1.8 / Math.max(cols, rows));
        ones.forEach((p, i) => { pos[p.id] = { x: cx + ((i % 5) - (cols - 1) / 2) * cell, y: cy + (Math.floor(i / 5) - (rows - 1) / 2) * cell, z: cell * 0.86 }; });
      }
    });
    return pos;
  }
  /* ---------------- Show me (def.demo): the problem on its own mat, 3 steps, the answer blue in the last one.
     The words say what to find: the whole (the parts join), a part (it comes out of the whole), a way to split, the fact
     family, 3 numbers with a bond to 10, or "make 10 first". A mat whose numbers are not the problem's: no plan. */
  const CO = '#F2A154', CG = '#8CC47C', CO2 = '#F9CFA0';
  const sO = v => `<span class="dm-o">${v}</span>`, sG = v => `<span class="dm-g">${v}</span>`, sY = v => `<span class="dm-y">${v}</span>`, sA = v => `<span class="dm-a">${v}</span>`, bd = v => `<b>${v}</b>`;
  function words(t) {
    let x = String(t || '').replace(/\s+/g, ' ').trim().replace(/^(?:I|We|You) ?Do\s*/, '').replace(/^Extra Practice\s*/i, '').replace(/^(?:[A-Z][A-Z][a-z]* it\s*›?\s*)+/, '');
    const ttl = String(document.title || '').split(' · ')[0].trim().replace(/\s+/g, ' ');
    if (ttl && x.toLowerCase().startsWith(ttl.toLowerCase())) x = x.slice(ttl.length);
    return x.replace(/^[\s★☆:]+/, '').replace(/[–−]/g, '−').trim();
  }
  /* Try it, one step at a time: the student's own move on the mat (s.dm.mv, only while the step waits).
     { from, to }: a tap (or a drag) takes a counter from one circle to the other; a tap on a moved counter takes it back.
     { join }: a tap on a part sends all its counters to the whole. */
  const CW = ['whole', 'orange part', 'green part'], mvOn = ctx => !!(ctx.tr && ctx.tr.move && !ctx.tr.done && ctx.s.dm && ctx.s.dm.mv);
  const mvIn = (mv, box) => S => { S.cup = null; S.dm = Object.assign({ box: {}, ans: [], ghost: [], nf: 0, two: 0 }, S.dm, { mv }, box ? { box } : {}); };
  const tTake = (from, to, n, ask, box, col) => ({ ask, move: true, start: mvIn({ from, to }, box), check: S => { const k = sumAt(S, to); return k === n || (k ? `${k} ${k === 1 ? 'is' : 'are'} in the ${CW[to]}.` : 'Tap a counter.'); } });
  const tJoin = (ask, box) => ({ ask, move: true, start: mvIn({ join: 1 }, box), check: S => S.pc.every(p => p.loc === 0) || 'One part is left.', hint: 'Count again.' });
  const TAPB = 'Tap both parts. Put them together.';
  function mvTap(ctx, c, id) {
    const s = ctx.s, m = s.dm.mv, p = id != null ? s.pc.find(x => x.id === id) : null, at = p ? p.loc : c;
    return ctx.act(() => {
      if (m.join) { const L = at === 0 ? p && s.pc.filter(x => x.t === p.t) : s.pc.filter(x => x.loc === at); if (!L || !L.length) return false; L.forEach(x => { x.loc = at === 0 ? x.t : 0; }); return; }
      if (p) { if (p.loc === m.from) p.loc = m.to; else if (p.loc === m.to) p.loc = m.from; else return false; return; }
      if ((c !== m.from && c !== m.to) || s.kind === 'ten') return false; const L = s.pc.filter(x => x.loc === m.from); if (!L.length) return false; L[L.length - 1].loc = m.to;
    });
  }
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start), { a, b, w } = S0; let x = words(P && P.text); if (S0.note || w < 2 || a + b !== w) return null;
    const Q = TK.EQ, is = '<span class="eq-op">=</span>', big = v => Math.max(...v), ten = S0.kind === 'ten', key = ((P && P.ans) || []).map(Number).filter(Number.isFinite);
    const one = ten ? '' : S0.kind === 'counter' ? 'counters' : noun(S0, 2);
    const AT = f => S0.pc.map(f), S = [];           // S: { say, loc, box, ans, ghost, nf, col }
    const G = v => Q.g(v), A = (v, d) => Q.a(v, d), pl = Q.op('+'), mi = Q.op('-');
    const hid = 3, st0 = (o) => Object.assign({ box: {}, ans: [] }, o);
    const done = (eq, o) => {
      const steps = S.map((d, i) => ({ say: d.say, try: d.tr === undefined ? null : d.tr, run: X => { X.cup = null; if (o && o.facts) X.facts = true; X.pc.forEach((p, j) => { p.loc = d.loc[j]; }); X.dm = { box: d.box, ans: d.ans, ghost: d.ghost || [], nf: d.nf || 0, two: d.two || 0 }; },
        anim: c => morph(c, i ? S[i - 1] : null, d) }));
      return { eq, steps, hint: 'Drag a counter into a part, or tap it. Tap a ? to check.' };
    };
    const nums = (x.replace(/\b[123] (?:different )?(?:ways|parts|plates|colors|colours|groups|facts|children|car parks|parking lots|fields|hoops)\b/gi, ' ').match(/\d+/g) || []).map(Number), gl = (z, d) => z === '' || (d < 5 && [a, b, w].some(v => z.startsWith(String(v)) && gl(z.slice(String(v).length), d + 1))),
      ok = n => n === a || n === b || n === w || gl(String(n), 0), is1 = (n, v) => n != null && (n === v || (n > w && String(n).startsWith(String(v)) && String(n).length > String(v).length));   // "= 52. 3 + 2 = 5": the page's text runs an answer on
    if (/\bone more\b|\bnow\?|how many on the .* now|\+ \d+ equal to|circle all|true or false\.? the whole/i.test(x)) return null;
    /* 7 + 5 is the same as 10 + ?: make 10 first */
    /* the lesson says both parts and the whole: "5 is a part. 2 is a part. The whole is 7." (a part can be 0) */
    const wk = String((P && P.work) || ''), pw = wk.match(/(\d+) is a part\. (\d+) is a part\. The whole is (\d+)/);
    if (pw && !ten && +pw[3] === w && +pw[1] === a && +pw[2] === b) {
      const z = !a || !b, no = wk.match(/^(Yes|No)\b/), cl = (x.match(/the whole is (\d+)/i) || [])[1], who = (x.match(/\b([A-Z][a-z]+) says/) || [])[1];
      const end = no && no[1] === 'No' && cl && +cl !== w ? ` ${sA('No')}: ${cl} is only a part.` : no && no[1] === 'Yes' && z ? ` ${sA('Yes')}, 0 can be a part.` : no ? null : ''; if (end == null) return null; void who;
      S.push(st0({ tr: false, say: a ? `Count one part. ${sO(a)} is a part.` : `None here. ${sO(0)} is a part.`, loc: AT(p => p.t === 1 ? 1 : hid), box: { a } }),
        st0({ tr: false, say: b ? `Count the other part. ${sG(b)} is a part. The whole is the ?` : `None in the other part. ${sG(0)} is a part. The whole is the ?`, loc: AT(p => p.t), box: { a, b, w: '?' } }),
        st0({ tr: tJoin(`${z ? 'Tap the part. Put it in the whole.' : TAPB}<br>${a} + ${b} = [[${w}]]`), say: `Put the parts together. The whole is ${sA(w)}.${end}` + Q.end(z ? '0 means none. The whole is the same as the other part.' : 'The whole is all of it: both parts together.', `${bd(a)} and ${bd(b)} make ${bd(w)}.`), loc: AT(() => 0), box: { a, b, w }, ans: ['w'], ghost: [1, 2] }));
      return done(d => G(a) + pl + G(b) + is + A(w, d));
    }
    /* "Find the bonds to 10. Start at 10 + 0": one counter moves across each time */
    const bl = x.match(/find the bonds to (\d+)\. start at (\d+) \+ 0/i);
    if (bl && !ten && +bl[1] === w && +bl[2] === w && a === w && !b && w > 3) {
      const at = k => AT((p, i) => i < w - k ? 1 : 2); [0, 1, 2, 3].forEach(k => S.push(st0({ tr: k === 0 ? false : k < 3 ? tTake(1, 2, k, `Move ${bd(1)} counter to the green part.`) : { ask: `Move 1 each time.<br>${w - 1} + [[1]], ${w - 2} + [[2]], ${w - 3} + [[3]]`, hint: `Both parts make ${w}.` }, say: k === 0 ? `Start with ${sO(w)} and ${sG(0)}. The whole is ${sY(w)}.` : k < 3 ? `Move ${bd(1)}: ${sO(w - k)} and ${sG(k)}. Still ${w}.` : `Move ${bd(1)} again: ${sO(w - 3)} and ${sA(3)}. The missing numbers are ${sA(1)}, ${sA(2)}, ${sA(3)}.` + Q.end('One part goes down 1. The other part goes up 1. The whole stays the same.', `One part ${bd('down')}, the other part ${bd('up')}.`), loc: at(k), box: { w, a: w - k, b: k }, ans: k === 3 ? ['b'] : [] })));
      return done(d => '<span class="eq-w">Missing:</span>' + [1, 2, 3].map(k => A(k, d)).join(' '));
    }
    const mt = x.match(/(\d+) \+ (\d+) (?:=|is the same as) 10 \+/);
    if (mt && !ten && +mt[1] === a && +mt[2] === b && w > 10 && a < 10) {
      const n = 10 - a, z = w - 10, ib = S0.pc.filter(p => p.t === 2).map(p => p.id), mv = new Set(ib.slice(0, n));
      S.push(st0({ tr: false, say: `One part is ${sO(a)}. The other part is ${sG(b)}.`, loc: AT(p => p.t), box: { a, b } }),
        st0({ tr: tTake(2, 1, 10, `Make 10 in the orange part. Tap the green counters.`, { a: '?', b: '?' }), say: `Make 10 first: ${a} needs ${bd(n)} more. Move ${bd(n)}.`, loc: AT(p => mv.has(p.id) ? 1 : p.t), box: { a: 10, b: '?' } }),
        st0({ tr: { ask: `How many are in the green part now?<br>${a} + ${b} = 10 + [[${z}]]`, hint: 'Count again.' }, say: `${bd(b)} take away ${bd(n)} leaves ${sA(z)}. ${a} + ${b} is the same as 10 + ${sA(z)}.` + Q.end('The counters only moved. The total is the same.', `${bd(a)} plus ${bd(b)} is ${bd(10)} plus ${bd(z)}.`), loc: AT(p => mv.has(p.id) ? 1 : p.t), box: { a: 10, b: z }, ans: ['b'] }));
      return done(d => G(a) + pl + G(b) + is + G(10) + pl + A(z, d));
    }
    /* 9 + 1 + 5: the bond to 10 first */
    if (!ten && a === 10 && b < 10) {
      const m3 = x.match(/(\d+) \+ (\d+) \+ (\d+)/), t3 = m3 ? m3.slice(1).map(Number) : nums.length === 3 ? nums : null;
      if (t3 && t3.reduce((q, v) => q + v, 0) === w) {
        const i = [[0, 1, 2], [0, 2, 1], [1, 2, 0]].find(([p, q]) => t3[p] + t3[q] === 10); if (!i || t3[i[2]] !== b) return null;
        const p = t3[i[0]], q = t3[i[1]];
        S.push(st0({ tr: { ask: `Which two numbers make 10? [[${[...new Set([[0, 1], [0, 2], [1, 2]].map(([i, j]) => `${t3[i]} and ${t3[j]}`))].join('|')}:${t3[Math.min(i[0], i[1])]} and ${t3[Math.max(i[0], i[1])]}]]`, hint: 'Add the two numbers.' }, say: `Find the bond to 10: ${sO(p)} and ${sO(q)}.`, loc: AT(c => c.t === 1 ? 1 : hid), box: { a: `${p} + ${q}` }, two: p }),
          st0({ tr: false, say: `${p} + ${q} = ${bd(10)}. The other part is ${sG(b)}.`, loc: AT(c => c.t), box: { a: 10, b, w: '?' }, two: p }),
          st0({ tr: tJoin(`${TAPB}<br>10 + ${b} = [[${w}]]`), say: `Join them: 10 + ${b} = ${sA(w)}.` + Q.end(`${p} and ${q} make 10. 10 and ${b} more is ${w}.`, `${bd(p)}, ${bd(q)} and ${bd(b)} make ${bd(w)}.`), loc: AT(() => 0), box: { a: 10, b, w }, ans: ['w'], ghost: [1, 2], two: p }));
        return done(d => t3.map(G).join(pl) + is + A(w, d));
      }
      if (/\+ .*\+/.test(x)) return null;
    }
    /* the fact family */
    if (/fact family|\bfacts\b/i.test(x) && nums.length && nums.every(ok) && a && b) {
      S.push(st0({ tr: false, say: `The whole is ${sY(w)}. The parts are ${sO(a)} and ${sG(b)}.`, loc: AT(p => p.t), box: { w, a, b } }),
        st0({ tr: tJoin(`${TAPB}<br>${a} + ${b} = [[${w}]]`), say: `Add the parts: ${a} + ${b} = ${w}${a === b ? '.' : ` and ${b} + ${a} = ${w}.`}`, loc: AT(() => 0), box: { w, a, b }, nf: 2, ghost: [1, 2] }),
        st0({ tr: { ask: `Take a part away.<br>${w} − ${a} = [[${b}]]${a === b ? '' : `<br>${w} − ${b} = [[${a}]]`}`, hint: 'Look at the numbers again.' }, say: `Take a part away: ${w} − ${a} = ${sA(b)}${a === b ? '.' : ` and ${w} − ${b} = ${sA(a)}.`}` + Q.end('The same 3 numbers make every fact.', `${bd(w)} take away ${bd(a)} is ${bd(b)}.`), loc: AT(p => p.t), box: { w, a, b }, nf: 4 }));
      return done(d => G(a) + pl + G(b) + is + G(w), { facts: true });
    }
    /* an equation in the words with one blank that this mat fits */
    // the picture's own numbers run into the words: "whole? 1596 The whole is", "9 + 5 = 9" (the 9 is the model's)
    x = x.replace(/([.?]) (\d{2,}) (?=[A-Z\d])/g, (m, e, n) => +n > w && gl(n, 0) ? e + ' ' : m).replace(/(\d+) \+ (\d+) = (\d+)/g, (m, p, q, z) => +p === w && +z === w && (+q === a || +q === b) && a && b ? ` + ${q} = ${z}` : m);
    const two = /\b2 (?:different )?ways\b/i.test(x), eqs = [];
    [[/(\d+) \+ = (\d+)/g, m => [m[1], null, m[2], 1]], [/(?<![\d+] ?)\+ (\d+) = (\d+)/g, m => [m[1], null, m[2], 2]], [/(?<!= )(?<!\d)(\d+) = (\d+) \+(?! ?\d)/g, m => [m[2], null, m[1], 3]], [/(\d+) = \+ (\d+)/g, m => [m[2], null, m[1], 4]],
      [/(\d+) − = (\d+)/g, m => [m[2], null, m[1], 5]], [/(\d+) − (\d+)(?: =(?! ?\d)| = \d+\. |\?)/g, m => [m[2], null, m[1], 6]], [/(?<!\+ )(\d+) \+ (\d+) =(?! ?(?:\d|\+))/g, m => [m[1], m[2], null, 0]]].forEach(([re, f]) => { let m; while ((m = re.exec(x))) eqs.push(f(m).map(v => v == null ? null : +v)); });
    let ask = null, form = null, kn = null;
    if (two) eqs.length = 0;
    for (const [p, q, W, f] of eqs) {
      if (W == null) { if ((p === a && is1(q, b)) || (p === b && is1(q, a))) { ask = 'w'; form = 0; break; } }
      else if (is1(W, w) && (is1(p, a) || is1(p, b))) { ask = 'p'; form = f; kn = is1(p, a) ? 'a' : 'b'; break; }
    }
    const story = x.split(/(?<=[.?!])\s*(?=[\d+−= ]*(?:[+−=]|$))/)[0];
    if (!ask) {
      if (eqs.length) return null;
      const sn = (story.replace(/\b[123] (?:different )?(?:ways|parts|plates|colors|colours|groups|facts|children|car parks|parking lots|fields|hoops)\b/gi, ' ').match(/\d+/g) || []).map(Number).reduce((L, n) => L.concat(n !== a && n !== b && n !== w && gl(String(n), 0) ? [a, b, w].filter(v => String(n).includes(String(v))) : n), []);
      const tf = /true or false/i.test(x);
      if (!tf && sn.some(n => !ok(n))) return null;
      const inn = /\binside\b/i.test(x) && /\boutside\b/i.test(x) ? ['inside', 'outside'] : /\bon the log\b/i.test(x) && /\bin the pool\b/i.test(x) ? ['on the log', 'in the pool'] : null;
      const side = x.match(/count the .*?\b(inside|outside|on the log|in the pool)\b\. circle/i), made = x.match(/^(\d+) is (?:made of )?(\d+) and\b/i);
      if (side) { ask = 'p'; kn = /inside|log/i.test(side[1]) ? 'b' : 'a'; S.pic = 1; }
      else if (made && +made[1] === w && (+made[2] === a || +made[2] === b)) { ask = 'p'; }
      else if (/^\d+ and \d+ make\b/i.test(x)) ask = 'w';
      else if (two || /find the parts\. the whole is|\b(?:another|different) way\b|in each (?:field|hoop)|could each|put \d+ spots|2 (?:car parks|parking lots|fields|hoops)|\bin and out\b|show 2 parts|throw \d|shake and drop|counters to make|on both sides/i.test(x)) ask = 's';
      else if (/\b2 ways\b|\b2 parts\b|\b2 plates\b|\b2 colors\b|red and yellow|number bond|write the bond/i.test(x) || (inn && !sn.some(n => n !== w))) ask = 's';
      else if (/other part|missing part|other plate|other wing|plus what|draw the (?:beanbags|frogs)|do not have|are not|in the cup|how many more|hid(?:e|ing|es)|the rest|flew|fly away|\bate\b|\bleft\b|did i add|write the subtraction/i.test(x) || (inn && sn.length) || /\d+ (?:is|and) (?:\d+ )?(?:and|make)/i.test(x) && S0.cup) ask = 'p';
      else if (/in all|altogether|the whole|both plates|how many\b|\btotal\b|count .* circle the number|explain what you see|count again|count all|count them|count the legs/i.test(x) && !/find 2/i.test(x)) ask = 'w';
      else return null;
      if (ask === 'w' && sn.length && !(sn.includes(a) && sn.includes(b)) && !(sn.every(n => n === w) && /which|circle|count|explain/i.test(x))) return null;
      if (ask === 'p' && !kn) {
        kn = sn.includes(a) && !(sn.includes(b) && a !== b && S0.cup === 1) ? 'a' : sn.includes(b) ? 'b' : S0.cup || !S0.rev.b ? 'a' : null; if (!kn || (sn.length && !nums.includes(w) && !(inn || S0.cup))) return null;
        if (!sn.length && !/missing part|other part|hid|other wing|draw the|other plate|how many more/i.test(x)) return null;
      }
      if (ask === 's' && sn.length && !sn.includes(w)) return null;
      S.nm = inn;
    }
    const tA = ten ? '' : '';
    /* the whole: the parts join */
    if (ask === 'w') {
      if (!a || !b) return null;
      S.push(st0({ tr: false, say: `One part is ${sO(a)}.${tA}`, loc: AT(p => p.t === 1 ? 1 : hid), box: { a } }),
        st0({ tr: false, say: `The other part is ${sG(b)}. The whole is the ?`, loc: AT(p => p.t), box: { a, b, w: '?' } }),
        st0({ tr: tJoin(`${TAPB}<br>${a} + ${b} = [[${w}]]`), say: `Put the parts together: ${a} + ${b} = ${sA(w)}. The whole is ${sA(w)}.` + Q.end('The whole is all of it: both parts together.', `${bd(a)} and ${bd(b)} make ${bd(w)}.`), loc: AT(() => 0), box: { a, b, w }, ans: ['w'], ghost: [1, 2] }));
      return done(d => G(a) + pl + G(b) + is + A(w, d));
    }
    /* a part: it comes out of the whole */
    if (ask === 'p') {
      const k = kn === 'a' ? a : b, u = w - k, kt = kn === 'a' ? 1 : 2, uk = kn === 'a' ? 'b' : 'a', sk = kt === 1 ? sO : sG;
      const zero = !u || !k;
      S.push(st0({ tr: false, say: `The whole is ${sY(w)}.`, loc: AT(() => 0), box: { w } }),
        st0({ tr: k ? tTake(0, kt, k, ten ? `One part is ${sk(k)}. Tap the blocks to move ${bd(k)}.` : `One part is ${sk(k)}. Tap ${bd(k)} ${noun(S0, k)} to move ${k === 1 ? 'it' : 'them'}.`, { w, [kn]: k, [uk]: '?' }) : false, say: `One part is ${sk(k)}. Move ${bd(k)} out. The other part is the ?`, loc: AT(p => p.t === kt ? kt : 0), box: { w, [kn]: k, [uk]: '?' } }),
        st0({ tr: { ask: `How many are left?<br>${w} − ${k} = [[${u}]]`, hint: 'Count again.' }, say: `${zero ? (u ? 'All of them are left' : 'None are left') : 'Move what is left'}: ${w} − ${k} = ${sA(u)}. The other part is ${sA(u)}.` + Q.end(`The parts make the whole: ${k} + ${u} = ${w}.`, `${bd(k)} and ${bd(u)} make ${bd(w)}.`), loc: AT(p => p.t), box: { w, [kn]: k, [uk]: u }, ans: [uk] }));
      const E = { 1: d => G(k) + pl + A(u, d) + is + G(w), 2: d => A(u, d) + pl + G(k) + is + G(w), 3: d => G(w) + is + G(k) + pl + A(u, d), 4: d => G(w) + is + A(u, d) + pl + G(k), 5: d => G(w) + mi + A(u, d) + is + G(k), 6: d => G(w) + mi + G(k) + is + A(u, d) };
      return done(E[form] || (/left|ate|flew|fly|subtraction/i.test(x) ? E[6] : E[1]));
    }
    /* a split: one way to make the whole */
    const n1 = S.nm ? S.nm[0] : 'in one part', n2 = S.nm ? S.nm[1] : 'in the other part', ow = S.nm ? '' : 'One way: ';
    S.push(st0({ tr: false, say: `The whole is ${sY(w)}.`, loc: AT(() => 0), box: { w } }),
      st0({ tr: a ? tTake(0, 1, a, `Tap to put ${sO(a)} ${S.nm ? n1 : 'in the orange part'}.`, { w, a, b: '?' }) : false, say: a ? `${ow}${ow ? 'put' : 'Put'} ${sO(a)} ${n1}. The rest is the ?` : `None are ${n1}. The rest is the ?`, loc: AT(p => p.t === 1 ? 1 : 0), box: { w, a, b: '?' } }),
      st0({ tr: { ask: `${S.nm ? `How many ${n2}?` : 'How many are left?'}<br>${w} = ${a} + [[${b}]]`, hint: 'Count again.' }, say: `${sA(b)} ${b === 1 ? 'is' : 'are'} left: ${S.nm ? `${sA(b)} ${n2}` : 'the other part'}. ${w} is ${sA(a)} and ${sA(b)}.` + Q.end(S.nm ? `Both parts make the whole: ${a} + ${b} = ${w}.` : `The parts can change. The whole stays ${w}.`, `${bd(a)} and ${bd(b)} make ${bd(w)}.`), loc: AT(p => p.t), box: { w, a, b }, ans: ['a', 'b'] }));
    return done(d => G(w) + is + A(a, d) + pl + A(b, d));
  }
  // one step to the next: each counter glides from its old circle, a new one drops in, then the new number fades in
  function morph(ctx, d0, d1) {
    const svg = ctx.svg(), s = ctx.s; if (!svg || !Element.prototype.animate || !window.AwsajMotion) return null;
    const mq = window.AwsajMotion.seq(svg), go = (el, kf, delay, dur, ease) => { const T = delay + dur, n = kf.length - 1; mq.to(el, [Object.assign({}, kf[0], { offset: 0 })].concat(kf.map((k, i) => Object.assign({ easing: ease || 'cubic-bezier(.3,.7,.25,1)' }, k, { offset: (delay + dur * i / n) / T }))), { ms: T, with: true }); };
    const at = d => { const c = Object.assign({}, s, { pc: s.pc.map((p, i) => Object.assign({}, p, { loc: d.loc[i] })) }); c._lay = s._lay; return place(c); };
    const P0 = d0 ? at(d0) : {}, P1 = at(d1); let n = 0;
    s.pc.forEach(p => {
      const e = svg.querySelector(`[data-pc="${p.id}"]`), q = P1[p.id], o = P0[p.id]; if (!e || !q) return;
      if (!o) { go(e, [{ transform: 'translate(0px,-70px)', opacity: 0 }, { transform: 'translate(0px,0px)', opacity: 1 }], (n++) * Math.min(90, 900 / s.pc.length), 420); return; }
      const z = q.z ? o.z / q.z : (o.k || 1) / (q.k || 1); if (Math.hypot(o.x - q.x, o.y - q.y) < 1 && Math.abs(z - 1) < 0.01) return;
      go(e, [{ transform: `translate(${o.x}px,${o.y}px) scale(${z}) translate(${-q.x}px,${-q.y}px)` }, { transform: `translate(${q.x}px,${q.y}px) scale(1) translate(${-q.x}px,${-q.y}px)` }], (n++) * Math.min(90, 900 / s.pc.length), 750);
    });
    const after = n ? 500 + Math.min(900, n * 90) : 0;
    svg.querySelectorAll('.w2-q').forEach(e => { const k = e.dataset.q; if (d0 && d0.box[k] === d1.box[k] && !(d1.ans.includes(k) && !d0.ans.includes(k))) return; if (d1.box[k] == null) return; go(e, [{ opacity: 0 }, { opacity: 1 }], after, 380); n++; });
    svg.querySelectorAll('[data-fact]').forEach(e => { const i = +e.dataset.fact; if (i >= (d0 ? d0.nf || 0 : 0) && i < (d1.nf || 0)) { go(e, [{ opacity: 0, transform: 'translate(0px,14px)' }, { opacity: 1, transform: 'translate(0px,0px)' }], after + (i % 2) * 350, 380); n++; } });
    return n ? mq.play() : null;
  }
  const inCircle = (s, x, y) => { for (const c of [1, 2, 0]) { const [cx, cy, R] = CIRC(s)[c]; if ((x - cx) ** 2 + (y - cy) ** 2 <= (R + 10) ** 2) return c; } return -1; };
  const def = {
    key: 'partmat', title: 'Part-whole mat', icon: '⚪', place: 'split', kit: 'Counting', headH: 0, winId: 'p-partmat', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.5, 820),
    // the mat has room for two parts: 3 or 4 parts open the Part-whole model, which shows them all (18 Dec audit:
    // pk-bonds-to-10-3-parts lost its third part)
    redirect(c) {
      if (!Array.isArray(c.parts) || c.parts.length < 3 || !(window.AwsajTK.defs || {}).partwhole) return null;
      return { k: 'partwhole', whole: c.whole != null && c.hide !== 'whole' ? c.whole : '?', parts: c.parts.slice(0, 4), counters: true };
    },
    demo,
    // "Dalal writes 1 + 0 = 10. Find the missing number: 1 + ? = 10": the mat needs the true whole
    fromProb(cfg, P) {
      const x = String((P && P.text) || ''), ps = (cfg.parts || []).map(Number), w = +cfg.whole; if (ps.length !== 2 || !(w > 0)) return null;
      const m = x.match(/(\d+) \+ (\d+) = (\d+)\b/); if (!m || +m[1] !== ps[0] || +m[2] !== ps[1] || ps[0] + ps[1] !== w || +m[3] <= w || +m[3] > 20) return null;
      const n = ((P && P.ans) || []).map(Number).concat((String((P && P.work) || '').match(/\d+/g) || []).map(Number)).find(v => v + ps[0] === +m[3]); if (!n) return null;
      return Object.assign({}, cfg, { whole: +m[3], parts: [ps[0], n], start: 'whole' });
    },
    init(cfg) {
      const parts = Array.isArray(cfg.parts) && cfg.parts.length >= 2 ? cfg.parts.slice(0, 2) : cfg.whole != null ? [cfg.whole, 0] : [5, 1];
      const P = W1.solvePW(cfg.whole != null ? cfg.whole : '?', parts, cfg);
      let a = Math.max(0, Math.round(W1.num(P.parts[0].v))), b = Math.max(0, Math.round(W1.num(P.parts[1].v))), w = Math.round(W1.num(P.whole.v));
      if (!Number.isFinite(a)) a = 0; if (!Number.isFinite(b)) b = 0;
      if (!Number.isFinite(w) || w < 0) w = a + b;
      if (a + b !== w) { if (w >= a) b = w - a; else w = a + b; }
      let note = ''; if (w > 99) { note = 'Too big for this tool: ' + fmt(w); w = 6; a = 5; b = 1; }
      const kind = cfg.kind === 'ten' || w > 30 ? 'ten' : PB.slideKind(cfg.kind, w) || PB.kindOf(cfg.kind || 'counter');
      const pc = []; let id = 0;
      [[a, 1], [b, 2]].forEach(([n, t]) => {
        if (kind === 'ten') { for (let i = 0; i < Math.floor(n / 10); i++) pc.push({ id: id++, v: 10, t }); for (let i = 0; i < n % 10; i++) pc.push({ id: id++, v: 1, t }); }
        else for (let i = 0; i < n; i++) pc.push({ id: id++, v: 1, t });
      });
      const parted = cfg.start === 'parts';
      pc.forEach(p => { p.loc = parted ? p.t : 0; });
      const side = GEO[cfg.side] ? cfg.side : 'top';
      const s = { w, a, b, pc, kind, side, cup: cfg.hide === 'part' ? 2 : null, facts: !!cfg.facts, note,
        rev: { w: !P.whole.q && cfg.hide !== 'whole', a: !P.parts[0].q, b: !P.parts[1].q && cfg.hide !== 'part' } };
      return s;
    },
    fix(ctx) { const s = ctx.s; s.pc = s.pc || []; },
    // the mat shows the whole and each part in its box (a "?" until shown): no readings row, so the picture keeps its room
    read: () => [],
    // the sentence frame ("5 is a part ...") is gone: the boxes on the mat show the same numbers, and the mat gets the room
    note: ctx => ctx.s.note ? `<span>${esc(ctx.s.note)}</span>` : '',
    pickC(ctx) { const c = ctx.sel && ctx.sel.c; return c === 1 || c === 2 ? c : null; },
    controls(ctx) {
      const s = ctx.s, c = this.pickC(ctx), inW = sumAt(s, 0), keep = () => { ctx.sel = { c }; };
      if (c) {
        const n = sumAt(s, c), k = c === 1 ? 'a' : 'b', nm = cname(s, c), Nm = nm[0].toUpperCase() + nm.slice(1);
        return [
          { t: 'step', k: 'n', label: Nm, val: n, html: s.cup === c ? '?' : fmt(n), min: 0, max: n + inW,
            inc: () => { keep(); if (!inW) { ctx.toast('The whole is empty: slide back first'); return false; } this.move(ctx, this.take(s, 0, 1), c); },
            dec: () => { keep(); if (!n) return false; this.move(ctx, this.take(s, c, 1), 0); } },
          s.cup === c ? { t: 'btn', k: 'cup', label: 'Lift the cup', ic: 'eye', pri: true, run: () => { keep(); s.cup = null; s.rev[k] = true; } }
            : { t: 'btn', k: 'cup', label: 'Hide it under a cup', html: 'Cup', ic: 'eyeoff', run: () => { keep(); s.cup = c; s.rev[k] = false; s.all = false; } },
          { t: 'seg', k: 'facts', label: 'Facts', val: s.facts ? 1 : 0, opt: true, opts: [[0, 'No facts'], [1, '+ − Facts']], pick: v => { s.facts = !!+v; } },
        ];
      }
      return [
        { t: 'btn', k: 'make', label: `Make the parts ${s.a} and ${s.b}`, html: 'Make the parts', ic: 'split', pri: !sumAt(s, 1) && !sumAt(s, 2),
          dis: s.pc.every(p => p.loc === p.t) && s.cup == null, why: 'The parts are made', run: () => { s.pc.forEach(p => { p.loc = p.t; }); } },
        { t: 'btn', k: 'slide', label: 'Slide back', ic: 'join', dis: !sumAt(s, 1) && !sumAt(s, 2), why: 'They are all in the whole', run: () => { s.pc.forEach(p => { p.loc = 0; }); s.cup = null; } },
        { t: 'seg', k: 'facts', label: 'Facts', val: s.facts ? 1 : 0, opt: true, opts: [[0, 'No facts'], [1, '+ − Facts']], pick: v => { s.facts = !!+v; } },
      ];
    },
    // what the model shows (tools_touch_test): the whole and the parts on show (not under the cup), the facts
    shows(ctx) {
      const s = ctx.s, out = [], on = (k, c) => ctx.shown(k) && s.cup !== c;
      if (on('w', 0)) out.push(fmt(s.w)); if (on('a', 1)) out.push(fmt(sumAt(s, 1))); if (on('b', 2)) out.push(fmt(sumAt(s, 2)));
      if (s.facts) { const a = on('a', 1) ? sumAt(s, 1) : '?', b = on('b', 2) ? sumAt(s, 2) : '?', w = on('w', 0) ? s.w : '?'; out.push(`${a} + ${b} = ${w}`, `${w} − ${a} = ${b}`); }
      return out;
    },
    // a number that is the problem's answer (not one it gives) becomes a "?": the whole (hide: whole) or a part
    hideAnswer(cfg, A) {
      const q = v => v != null && !W1.isQ(v) && A.hit(W1.num(v));
      if (q(cfg.whole)) cfg.hide = 'whole';
      else if (Array.isArray(cfg.parts)) { const i = cfg.parts.findIndex(q); if (i >= 0) { if (cfg.whole == null) cfg.whole = cfg.parts.reduce((t, x) => t + W1.num(x), 0); cfg.answer = cfg.parts[i]; cfg.parts = cfg.parts.map((x, j) => j === i ? '?' : x); } }
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one circle a step, lit with its number box, its number and the running result (the whole,
    // a part moved out and what is left, the other part); a hidden whole is built from the parts instead
    steps(ctx) {
      const s = ctx.s, C = c => [`[data-c="${c}"]`, `[data-q="${c ? (c === 1 ? 'a' : 'b') : 'w'}"] rect`], A = fmt(s.a), B = fmt(s.b), Wh = fmt(s.w);
      const mv = (S, t) => { S.pc.forEach(p => { if (p.t === t) p.loc = t; }); };
      if (!s.rev.w) return [
        { say: `${A} in one part.`, hi: C(1), run: S => { S.cup = null; mv(S, 1); S.rev.a = true; } },
        { say: `${B} in the other part. ${A} + ${B} = ${Wh}.`, hi: C(2), run: S => { mv(S, 2); S.rev.b = true; } },
        { say: `The whole is ${Wh}.`, hi: C(0), run: S => { S.rev.w = true; } }];
      return [
        { say: `The whole is ${Wh}.`, hi: C(0), run: S => { S.rev.w = true; } },
        { say: `Move ${A} into one part. ${Wh} − ${A} = ${B} left.`, hi: C(1), run: S => { S.cup = null; mv(S, 1); S.rev.a = true; } },
        { say: `${B} ${s.b === 1 ? 'is' : 'are'} in the other part. ${A} + ${B} = ${Wh}.`, hi: C(2), run: S => { S.pc.forEach(p => { p.loc = p.t; }); S.rev.b = true; } },
      ];
    },
    answer(ctx, on) {
      const s = ctx.s; if (s.dm) return;       // Show me draws its own answer
      if (on) { s.ansB = JSON.stringify({ loc: s.pc.map(p => p.loc), cup: s.cup }); s.pc.forEach(p => { p.loc = p.t; }); s.cup = null; }
      else if (s.ansB) { const b = JSON.parse(s.ansB); s.pc.forEach((p, i) => { p.loc = b.loc[i]; }); s.cup = b.cup; delete s.ansB; }
    },
    summary: ctx => { const s = ctx.s; return { whole: s.w, a: sumAt(s, 1), b: sumAt(s, 2), inWhole: sumAt(s, 0), pieces: s.pc.length, kind: s.kind, side: s.side, cup: s.cup, facts: s.facts, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      // Show me: the last step's card is a little taller; the mat keeps its shape so that nothing jumps
      let ra = rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 0; if (s.dm && ra) { if (ctx._dmRa && Math.abs(ra / ctx._dmRa - 1) < 0.15) ra = ctx._dmRa; else ctx._dmRa = ra; }
      Object.defineProperty(s, '_lay', { value: layFor(s, ra), writable: true, configurable: true, enumerable: false });
      const G = CIRC(s), pos = place(s), sel = ctx.sel || {}, hh = H(s), ids = new Set(sel.ids || []), W = MW(s), BH = BASEH(s);
      const dm = s.dm || null, PF = ['', '#FDEEDC', '#E6F4DF'], PE = ['', '#D9822B', '#4E9A3E'];
      const lit = sel.fact != null ? [0, 1, 2] : sel.c != null ? [sel.c] : [];
      let g = `<rect class="w2-hit" x="0" y="0" width="${W}" height="${hh}"/>`;
      [1, 2].forEach(c => { g += `<line class="pm-ln" x1="${G[0][0]}" y1="${G[0][1]}" x2="${G[c][0]}" y2="${G[c][1]}"/>`; });
      G.forEach(([cx, cy, R], c) => { g += `<circle class="pm-c${lit.includes(c) ? ' sel' : ''}" data-c="${c}" cx="${cx}" cy="${cy}" r="${R}"${s.col['c' + c] ? ` style="fill:${esc(s.col['c' + c])}"` : dm && c ? ` style="fill:${PF[c]};stroke:${PE[c]}"` : ''}/>`; });
      g += `<text class="w2-lab" x="${G[0][0]}" y="${G[0][1] - G[0][2] + (dm ? 44 : 30)}" font-size="${dm ? 40 : 24}" text-anchor="middle">Whole</text>`;
      const mv = mvOn(ctx) ? dm.mv : null, plainW = (mv && !mv.join) || (ctx.tr && !ctx.tr.done && dm && ctx.tr.k === 0 && !!dm.box && dm.box.w != null && dm.box.a == null && dm.box.b == null);
      const seen = {}, dcol = p => { if (!dm || s.kind === 'ten') return null; if (plainW) return p.loc === 1 ? CO : p.loc === 2 ? CG : '#7F8CA0'; const i = seen[p.t] = (seen[p.t] || 0) + 1; return p.t === 2 ? CG : dm.two && i > dm.two ? CO2 : CO; };
      // the parts that joined the whole stay as pale shapes where they were
      if (dm && dm.ghost.length) { const gp = place(Object.assign({}, s, { _lay: s._lay, pc: s.pc.map(p => Object.assign({}, p, { loc: p.t })) })); s.pc.forEach(p => { const q = gp[p.id]; if (!q || p.loc === p.t) return; if (q.z) g += `<circle cx="${q.x}" cy="${q.y}" r="${q.z * 0.42}" fill="none" stroke="${PE[p.t]}" stroke-width="3" stroke-dasharray="7 6" opacity=".6"/>`; else { const k = q.k, z = p.v === 10 ? [22 * k, 110 * k] : [22 * k, 22 * k]; g += `<rect x="${q.x - z[0] / 2}" y="${q.y - z[1] / 2}" width="${z[0]}" height="${z[1]}" rx="3" fill="none" stroke="${PE[p.t]}" stroke-width="3" stroke-dasharray="7 6" opacity=".6"/>`; } }); }
      s.pc.forEach(p => {
        const dc = dcol(p), q = pos[p.id]; if (!q) return; const fill = s.col['p' + p.id] || dc;
        if (p.v === 10) { const k = q.k, x = q.x - 11 * k, y = q.y - 55 * k; let r = `<rect class="pm-rod" x="${x}" y="${y}" width="${22 * k}" height="${110 * k}" rx="3"${fill ? ` style="fill:${esc(fill)}"` : ''}/>`; for (let i = 1; i < 10; i++) r += `<line x1="${x}" x2="${x + 22 * k}" y1="${y + i * 11 * k}" y2="${y + i * 11 * k}" style="stroke:var(--b10-ten-edge)" stroke-width="1.5"/>`;
          g += `<g class="pb-it${ids.has(p.id) ? ' sel' : ''}" data-pc="${p.id}"><rect class="w2-hit" x="${x - 4}" y="${y - 4}" width="${22 * k + 8}" height="${110 * k + 8}" rx="6"/>${r}</g>`; }
        else if (s.kind === 'ten') { const k = q.k, z = 22 * k; g += `<g class="pb-it${ids.has(p.id) ? ' sel' : ''}" data-pc="${p.id}"><rect class="w2-hit" x="${q.x - z / 2 - 3}" y="${q.y - z / 2 - 3}" width="${z + 6}" height="${z + 6}" rx="5"/><rect class="pm-rod one" x="${q.x - z / 2}" y="${q.y - z / 2}" width="${z}" height="${z}" rx="3"${fill ? ` style="fill:${esc(fill)}"` : ''}/></g>`; }
        else g += `<g class="pb-it${ids.has(p.id) ? ' sel' : ''}" data-pc="${p.id}"><rect class="w2-hit" x="${q.x - q.z / 2 - 3}" y="${q.y - q.z / 2 - 3}" width="${q.z + 6}" height="${q.z + 6}" rx="10"/>${PB.item(s.kind, q.x, q.y, q.z, fill)}</g>`;
      });
      // the circles to tap in a move: a blue dashed ring
      if (mv) (mv.join ? [1, 2] : [mv.from]).forEach(c => { if (s.pc.some(p => p.loc === c)) g += `<circle class="pm-halo" cx="${G[c][0]}" cy="${G[c][1]}" r="${G[c][2] - 9}" fill="none" stroke="#1857b8" stroke-width="7" stroke-dasharray="17 12" pointer-events="none"/>`; });
      if (s.cup) { const [cx, cy, R] = G[s.cup]; g += `<g data-cup="1"><path class="pm-cup" d="M${cx - R * 0.95} ${cy + R * 0.55}Q${cx - R * 0.9} ${cy - R * 0.95} ${cx} ${cy - R * 0.98}Q${cx + R * 0.9} ${cy - R * 0.95} ${cx + R * 0.95} ${cy + R * 0.55}Z"/>` +
        `<text class="pm-cup-t" x="${cx}" y="${cy - R * 0.2}" font-size="60" text-anchor="middle" dominant-baseline="middle">?</text><text class="pm-cup-t" x="${cx}" y="${cy + R * 0.3}" font-size="24" text-anchor="middle">Tap to lift</text></g>`; }
      [['w', 0], ['a', 1], ['b', 2]].forEach(([k, c]) => { const [bx, by] = boxAt(s, c), v = c ? sumAt(s, c) : s.w;
        if (dm) { const z = dm.box[k], an = dm.ans.includes(k), q = z == null || z === '?'; if (z != null) g += `<g class="w2-q on" data-q="${k}"><rect x="${bx - 85}" y="${by - 42}" width="170" height="84" rx="12"${an ? ' style="stroke:#1857b8;fill:#fff;stroke-width:5"' : ''}/><text x="${bx}" y="${by + 1}" font-size="${String(z).length > 4 ? 44 : 60}" text-anchor="middle" dominant-baseline="middle" font-weight="700"${an ? ' style="fill:#1857b8"' : q ? ' style="fill:#B4530A"' : ''}>${esc(String(z))}</text></g>`; return; }
        g += W2.qbox(bx, by, 170, 84, k, ctx.shown(k) && s.cup !== c, fmt(v), 60); });
      if (s.facts) {
        const sh = k => ctx.shown(k) && !(s.cup && (k === 'a' ? 1 : k === 'b' ? 2 : 0) === s.cup), a = dm ? s.a : sh('a') ? sumAt(s, 1) : '?', b = dm ? s.b : sh('b') ? sumAt(s, 2) : '?', w = dm || sh('w') ? s.w : '?', F = [`${a} + ${b} = ${w}`, `${b} + ${a} = ${w}`, `${w} − ${a} = ${b}`, `${w} − ${b} = ${a}`];
        F.forEach((t, i) => { if (dm && i >= dm.nf) return; const x = W / 8 + i * W / 4; g += `<g data-fact="${i}"><rect class="w2-hit${sel.fact === i ? ' sel' : ''}" x="${x - 118}" y="${BH + 8}" width="236" height="76" rx="14"/><text class="pm-fact${sel.fact === i ? ' sel' : ''}" x="${x}" y="${BH + 48}" font-size="${W1.fitSize(t, dm ? W / 4 - 30 : 230, dm ? 66 : 40)}" text-anchor="middle" dominant-baseline="middle">${esc(t)}</text></g>`; });
      }
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${hh}" xmlns="${NS}" role="img" aria-label="Part-whole mat: the whole is ${s.w}">${g}</svg>`;
      size(ctx, W, hh);
    },
    move(ctx, ids, c) { const s = ctx.s; ids.forEach(i => { const p = s.pc.find(x => x.id === i); if (p) p.loc = c; }); if (c === s.cup) ctx.toast('It goes under the cup'); },
    take(s, from, n) {       // n counters' worth of pieces from a circle (ones first)
      const ps = s.pc.filter(p => p.loc === from).sort((a, b) => a.v - b.v || b.id - a.id); const out = []; let left = n;
      for (const p of ps) { if (left <= 0) break; if (p.v <= left) { out.push(p.id); left -= p.v; } }
      if (!out.length && ps.length) out.push(ps[0].id);
      return out;
    },
    parts: '[data-pc], [data-c], [data-cup], .w2-q, [data-fact]',
    partLabel: (ctx, el) => { if (el.dataset.cup) return 'The cup'; if (el.dataset.fact) return 'Fact ' + (+el.dataset.fact + 1); if (el.dataset.q) return 'Number box'; if (el.dataset.c != null) return 'The ' + cname(ctx.s, +el.dataset.c); const p = ctx.s.pc.find(x => x.id === +el.dataset.pc); return p && p.v === 10 ? 'A ten' : 'A counter'; },
    part(ctx, el) { const p = el.closest && el.closest('.wyt [data-pc]'); if (p) return 'p' + p.dataset.pc; const c = el.closest && el.closest('.wyt [data-c]'); return c ? 'c' + c.dataset.c : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a "?" box shows (again: hides); the cup lifts; a fact lights the circles; a counter in
    // the whole goes into the picked part (else the first part), a counter in a part goes back to the whole; a circle is
    // picked (a part's − / + and cup go under the picture)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const c = k => el.closest && el.closest(k);
      if (ctx.tr) { if (!mvOn(ctx)) return; const p = c('[data-pc]'), q = c('[data-c]'); return p ? mvTap(ctx, null, +p.dataset.pc) : q ? mvTap(ctx, +q.dataset.c) : undefined; }
      if (c('.w2-q')) { const k = c('.w2-q').dataset.q; return ctx.act(() => { if (ctx.shown(k)) { s.rev[k] = false; s.all = false; } else s.rev[k] = true; }); }
      if (c('[data-cup]')) return ctx.act(() => { const k = s.cup === 1 ? 'a' : 'b'; ctx.sel = { c: s.cup }; s.cup = null; s.rev[k] = true; });
      if (c('[data-fact]')) { const i = +c('[data-fact]').dataset.fact; ctx.sel = ctx.sel && ctx.sel.fact === i ? null : { fact: i }; return ctx.draw(); }
      if (c('[data-pc]')) {
        const i = +c('[data-pc]').dataset.pc, p = s.pc.find(x => x.id === i); if (!p) return;
        const to = p.loc ? 0 : (this.pickC(ctx) || 1);
        return ctx.act(() => { this.move(ctx, [i], to); ctx.sel = to ? { c: to } : p.loc === 0 && ctx.sel && ctx.sel.c ? ctx.sel : null; });
      }
      const ci = c('[data-c]'); if (ci) { const k = +ci.dataset.c; ctx.sel = ctx.sel && ctx.sel.c === k ? null : { c: k }; ctx.draw(); }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { if (ctx.tr && !mvOn(ctx)) return null; const p = el.closest && el.closest('[data-pc]'); return p ? { id: +p.dataset.pc } : null; },
        lift: (ref, on) => { const e = ctx.v.box.querySelector(`[data-pc="${ref.id}"]`); if (e) e.classList.toggle('sel', on); },
        over: (ref, p) => { const c = inCircle(ctx.s, p[0], p[1]); ctx.v.box.querySelectorAll('.pm-c').forEach(e => e.classList.toggle('hi', +e.dataset.c === c)); return c < 0 ? { text: 'Put it in a circle' } : { text: 'Put it in the ' + cname(ctx.s, c), go: true }; },
        drop: (ref, p) => { const c = inCircle(ctx.s, p[0], p[1]), pc = ctx.s.pc.find(x => x.id === ref.id); if (c < 0 || !pc || pc.loc === c) { if (c < 0) ctx.toast('Counters stay in a circle'); return ctx.draw(); }
          if (ctx.tr) { const m = mvOn(ctx) && ctx.s.dm.mv; if (!m || !(m.join ? c === 0 || pc.loc === 0 : c === m.from || c === m.to)) return ctx.draw(); return mvTap(ctx, null, ref.id); }
          ctx.act(() => { this.move(ctx, [ref.id], c); if (c) ctx.sel = { c }; }); },
        noRing: () => true,
      });
    },
    pcC(ctx, c) { const s = ctx.s, pos = place(s), p = s.pc.find(x => x.loc === c && s.cup !== c) || s.pc[0]; return p && pos[p.id] ? P2S(ctx, pos[p.id].x, pos[p.id].y) : null; },
    cC(ctx, c, dy = 0) { const [cx, cy, R] = CIRC(ctx.s)[c]; return P2S(ctx, cx + R * 0.6, cy + R * 0.6 + dy); },
    help: [
      { demo: 'drag', say: 'Drag a counter from the whole into a part. Or tap it.', show: ctx => ({ pts: [def.pcC(ctx, 0), def.cC(ctx, 1)] }) },
      { demo: 'tap', say: 'Tap a part, then use − and + under the mat, or hide it under a cup.', show: ctx => ({ tap: true, pts: [def.cC(ctx, 2)] }) },
      { demo: 'tap', say: 'Make the parts or Slide back with the buttons under the mat.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="make"]') || def.cC(ctx, 0)] }) },
      { demo: 'field', say: 'Tap a ? to see how many.', show: ctx => ({ tap: true, pts: [def.qC(ctx, 0)] }) },
      { demo: 'tap', say: 'The gear has + − Facts: the four facts from the mat.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    qC(ctx, c) { return P2S(ctx, ...boxAt(ctx.s, c)); },
    tips: ['"Here are 6 counters. This is the whole." Move some into each part: "5 is a part. 1 is a part. The whole is 6."',
      'Slide back and ask "Is it still 6?" Then make a different pair (4 and 2).',
      'Missing part: tap a part, then Cup. "There were 10. I see 7. How many are hiding?" Tap the cup to check.',
      '+ − Facts (in the gear) writes 5 + 1 = 6, 1 + 5 = 6, 6 − 1 = 5 and 6 − 5 = 1 from the mat; tap a fact to light the circles.'],
    coach: [
      { at: ctx => { const p = def.pcC(ctx, 0); return p ? { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 } : null; }, say: 'Tap or drag a counter into a part.', side: 'below' },
      { at: ctx => { const [cx, cy, R] = CIRC(ctx.s)[2]; return R2S(ctx, cx - R, cy - R, 2 * R, 2 * R); }, say: 'Tap a part: its − and + go under the mat.', side: 'left' },
      HELPBTN],
    place, sumAt,
  };
  TK.define(def);
})();
