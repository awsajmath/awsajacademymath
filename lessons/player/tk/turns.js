/* Kit tool: turns and directions. Key and set-up keys as before: { k: 'turns', start: 'up' | 'right' | 'north' | 90 ..., turn: 'quarter' |
   'half' | 'three-quarter' | 'full' | 1-8, dir: 'clockwise' | 'counterclockwise' | 'anticlockwise', end: true (already turned),
   hide: true (the turn's name is ? until shown; with end, only the start shows until then), around: [4 things: up, right, down, left], char: 'arrow' | 'bot' | 'teddy' ...,
   ways: 'clockwise' (no counterclockwise), anti }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap the picture = a quarter turn clockwise; tap a dot on the circle
   = turn clockwise to face it; drag the picture round = turn it (it settles on a quarter turn). Under the picture: Show the
   turn (when the problem has one), Quarter turn clockwise, Quarter turn counterclockwise; with hide, the turn's name (a ?).
   Behind the gear: Half turn, Back to the start, Start facing up | right | down | left. Show steps: where it starts, then one
   quarter turn a step, the dot it faces lit, then the turn's name. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { esc, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const RT = 205;
  // the drawing just big enough for the ring, its dots and the things around it (no wide empty margin)
  function geo(s) {
    let px = RT + 40, py = RT + 40; const I = (window.AwsajTools2 || {}).ICON || {};
    (s.around || []).forEach((w, i) => { if (!w) return; const pic = !!I[String(w).toLowerCase()], hw = pic ? 40 : Math.max(100, w.length * 21 + 30) / 2, hh = pic ? 40 : 29;
      if (i % 2) px = Math.max(px, RT + 66 + hw + 4); else py = Math.max(py, RT + 66 + hh + 4); });
    return { W: 2 * px, H: 2 * py, CX: px, CY: py };
  }
  const DIRS = ['up', 'right', 'down', 'left'];
  const T2 = () => W4.T2();
  const pt = (G, deg, r) => [G.CX + r * Math.sin(deg * Math.PI / 180), G.CY - r * Math.cos(deg * Math.PI / 180)];
  const head = s => ((Math.round(s.ang / 90) % 4) + 4) % 4;
  const word = (s, h) => { const a = s.around[h]; return a ? 'the ' + a : DIRS[h]; };
  const way = (s, cw) => cw ? 'clockwise' : (s.anti ? 'anticlockwise' : 'counterclockwise');
  const tName = q => (T2().turnName ? T2().turnName(q) : q + ' quarter turns');
  const turnTxt = s => s.last ? (s.last.q ? tName(s.last.q) + ' ' + way(s, s.last.cw) : 'no turn') : 'no turn yet';
  // the problem's turn is done (the picture faces where the turn ends)
  const endAng = s => s.start * 90 + (s.cw ? 1 : -1) * s.q * 90;
  /* DM-BEGIN */
  /* ---------------- Show me (Tim, 22 Dec: every Best tool works through its own problems, step by step, animated)
     One big dial: the gray arrow is the start, the blue arrow turns, each quarter it passes is colored and counted (1, 2, 3, 4).
     The four sides are N E S W, north ... west, a clock's numbers, or up right down left: the problem's own words.
       where  start and turn given: which way it faces      name  start and end given: the size (and the way) of the turn
       deg    quarter turns x 90 degrees                    same  two turns from one start that end in the same place
       seq    one turn, then another                        fact  2 quarter turns make a half turn ...
     Shared with the Angle maker (window.AwsajTurnsDM). null when the words ask something a dial does not show. */
  const SM = window.AwsajSM, PC = { o: ['#ffd8b5', '#e07a1f'], g: ['#cdeedb', '#1e8a4c'], p: ['#e6d9fb', '#7b4fd1'], b: ['#dbe8fb', '#1857b8'], y: ['#fde68a', '#d4a514'] };
  const QN = ['', 'quarter turn', 'half turn', 'three-quarter turn', 'full turn'], QW = { quarter: 1, half: 2, 'three-quarter': 3, full: 4 };
  const SETS = [['N', 'E', 'S', 'W'], ['north', 'east', 'south', 'west'], ['12', '3', '6', '9'], ['up', 'right', 'down', 'left']];
  const m4 = n => ((n % 4) + 4) % 4, an = w => 'a ' + w;
  // the problem's words with no lesson title in front
  function noTitle(I, P) { const l = SM.clean((P || {}).title || (window.LESSON || {}).title || ''); return l && I.text.startsWith(l) ? SM.clean(I.text.slice(l.length)).replace(/^[★☆\s]+/, '') : I.text; }
  function planDM(s, I, P) {
    if (!I) return null;
    const { y, o, g, a } = SM, T = noTitle(I, P), Q = SM.lower(T), ANS = I.exact ? SM.lower(I.answer) : '', H = SM.lower(I.how.join(' ')), src = (ANS || H) + ' ', EQ = TK.EQ;
    const clock = /minute hand/.test(Q), set = clock ? 2 : /\b(north|east|south|west)\b/.test(Q) ? 1 : /\bN ?E ?S ?W|faces? [NESW]\b|from N to/.test(T) ? 0 : 3, W = SETS[set];
    if (s && s.around.some(x => /^\d+$/.test(x)) && !clock) return null;                          // clock reading: the Clock tool's job
    if (/route|squares?\b(?! corner)|half past|quarter (past|to) |how many squares|estimate|acute|obtuse|hands\.|protractor|perpendicular|triangle must|slot|fits the space|house/.test(Q)) return null;
    const noun = (Q.match(/\b(arrow|pencil|lollipop|car|flag|triangle|token|shape|minute hand|counter|bus)\b/) || [])[1] || 'arrow', who = (T.match(/(?:^|\. |\d\. )([A-Z][a-z]+) (?:faces|makes|turns)\b/) || [])[1], me = /\bi face/.test(Q);
    const nm = me ? 'I' : who && !/^(The|It|After|Each)$/.test(who) ? who : 'The ' + noun, is = me ? 'face' : clock ? 'points to' : who ? 'faces' : 'points', it = me ? 'I' : nm.startsWith('The ') ? 'It' : who;
    const endAt = d => (set > 2 ? `It points ${W[m4(d)]}` : `It ends at ${W[m4(d)]}`);
    const show = (d, set2) => W[m4(d)] + '', at = v => W.findIndex(x => x.toLowerCase() === String(v).toLowerCase());
    const dirW = set === 0 ? '[nesw]' : set === 2 ? '(?:12|3|6|9)' : W.join('|');
    let st = -1, en = -1, m;
    if ((m = Q.match(new RegExp(`from (${dirW}) to (${dirW})\\b`)))) { st = at(m[1]); en = at(m[2]); }
    if (st < 0 && (m = Q.match(new RegExp(`(?:faces?|facing|points|pointing) (${dirW})\\b`)))) st = at(m[1]);
    if (en < 0 && (m = Q.match(new RegExp(`(?:to face|ends pointing) (${dirW})\\b`)))) en = at(m[1]);
    // the turns the words name, in order: size and way; else the set-up's
    const tt = [...Q.matchAll(/(three-quarter|quarter|half|full)[ -]turns?(?: (clockwise|counterclockwise|left|right|to the left|to the right))?|turns? (\d+)°(?: (clockwise|counterclockwise))?|turns (right|left)\b/g)].map(z => ({ q: z[1] ? QW[z[1]] : z[3] ? +z[3] / 90 : 1, cw: !/counter|left/.test(z[2] || z[4] || z[5] || ''), way: z[2] || z[4] || z[5] || '' })).filter(z => z.q % 1 === 0 && z.q <= 4);
    const way = cw => cw ? 'clockwise' : 'counterclockwise', whyW = 'Clockwise is the way clock hands go.', D = z => ({ set, st: 0, q: 0, cw: true, noun: clock ? 'hand' : 'arrow', ...z });
    const cnt = q => Array.from({ length: q }, (_, i) => i + 1).join(', '), eqA = (l, v) => d => `<span class="eq-op">${esc(l)}</span><span class="eq-op">=</span>${EQ.a(v, d)}`;
    const first = (z, more) => ({ say: `${nm} ${/^(up|down|left|right)$/.test(W[z]) && !who ? 'points' : is} ${y(show(z))} at the start.${!who && !clock && noun !== 'arrow' ? ` The blue arrow shows its top.` : ''}${more || ''}`, D: D({ st: z }), mo: 'start' });
    const says = /says|true or false|true false|yes ?no|is \w+ right/.test(Q), V = ok => { const r = src.match(/(?:^|circle |\W)(true|false|yes|no|always)\b/); if (!r) return ''; if (/true|yes|always/.test(r[1]) !== ok) return null; return ` ${r[1][0].toUpperCase() + r[1].slice(1)}.`; };
    const okW = w => new RegExp(`(^|[^a-z0-9-])${w}\\b`, 'i').test(src);
    const cnQ = s && s.q ? s.q : 0, cs = s ? s.start : -1;

    /* which way does the arrow point? */
    if (s && !s.q && /point (up or down|left or right)|which arrow points|arrow points (up|down|left|right)\? circle/.test(Q)) {
      const w = W[m4(cs)], let1 = (src.match(/circle ([a-d])\b/) || [])[1]; if (/which arrow/.test(Q) ? !Q.includes(w) || !let1 : !okW(w)) return null;
      return { kind: 'points', eq: eqA('The arrow points', w), steps: [{ say: 'Look at the arrow. Find its point: the sharp end.', D: D({ st: cs, plain: 1 }), mo: 'start' }, { say: `The point is at the ${a(w)}.${let1 ? ` Circle ${let1.toUpperCase()}.` : ''}`.replace('at the ' + a('up'), 'at the top. It points ' + a('up')).replace('at the ' + a('down'), 'at the bottom. It points ' + a('down')) + SM.end('An arrow shows the way with its point.', `The arrow points <b>${w}</b>.`), D: D({ st: cs, plain: 1, lit: cs }), mo: 'lit' }] };
    }
    /* right angles in turns; quarter turns make a ... turn */
    const mk = Q.match(/(\d) quarter turns (?:left )?(?:make|= (?!\d))/), ra = /right angles? did|full turn is right angles?/.test(Q);
    if (ra) {
      const L = /did/.test(Q) ? tt.slice(0, 2) : [{ q: 1 }, { q: 3 }], n = L.reduce((t, z) => t + z.q, 0); if (L.length < 2 || !/did/.test(Q) && n !== 4 || ANS && !TK.numsIn(ANS).includes(n)) return null;
      return { kind: 'right angles', eq: eqA(/did/.test(Q) ? 'Right angles' : 'A full turn', /did/.test(Q) ? n : `${n} right angles`), steps: [first(0), { say: `Turn 1 quarter. That is ${o('1 right angle')}: a square corner.`, D: D({ q: 1, sq: 1 }), mo: 'turn' }, { say: /did/.test(Q) ? `Then ${an(QN[L[1].q])}: ${g(L[1].q + ' more right angles')}.` : `Go on, all the way round. Count the right angles: ${cnt(4)}.`, D: D({ q: n, from: 1, sq: 1 }), mo: 'turn' },
        { say: /did/.test(Q) ? `1 + ${L[1].q} = ${a(n + ' right angles')}.` + SM.end('Each quarter turn is 1 right angle.', `<b>${n}</b> quarter turns: <b>${n}</b> right angles.`) : `A quarter turn is ${a('1 right angle')}. A full turn is ${a('4 right angles')}.` + SM.end('Each quarter turn is 1 right angle.', 'A full turn is <b>4</b> right angles.'), D: D({ q: n, from: n, sq: 1 }), mo: 'light' }] };
    }
    if (mk || /4 quarter turns make 1 full turn/.test(Q)) {
      const n = +(mk || [0, 4])[1], cw = !/left/.test(Q), real = QN[n]; if (!real) return null; const list = /for each one/.test(Q), cl = (Q.match(/make (?:a|1) (half|full|quarter|three-quarter)/) || [])[1];
      if (list) { if (!/true\. true\. false/.test(ANS)) return null; return { kind: 'true or false', eq: eqA('Answers', 'True, True, False'), steps: [first(0), { say: `Turn 2 quarters. That is ${o('a half turn')}, not three-quarters.`, D: D({ q: 2 }), mo: 'turn' }, { say: `Turn 2 more. 4 quarters make ${g('1 full turn')}. It faces the same way as at the start.`, D: D({ q: 4, from: 2 }), mo: 'turn' }, { say: `The answers are ${a('True, True, False')}.` + SM.end('4 quarters go all the way round. 2 quarters go halfway.', '<b>4</b> quarter turns make a <b>full</b> turn.'), D: D({ q: 4, from: 4 }), mo: 'light' }] }; }
      const v = says || cl ? V(cl === real.split(' ')[0]) : ''; if (v == null || !cl && !okW(real.split(' ')[0])) return null;
      return { kind: 'quarters make', eq: eqA(`${n} quarter turns`, real), steps: [first(0), { say: `Turn 1 quarter${cw ? '' : ' left'}: ${o('1')}.`, D: D({ q: 1, cw }), mo: 'turn' }, { say: `Turn ${n - 1} more. Count the quarters: ${cnt(n)}.`, D: D({ q: n, from: 1, cw }), mo: 'turn' }, { say: `${n} quarter turns make ${a(an(real))}.${v}` + SM.end(n === 4 ? 'It goes all the way round to the start.' : 'It faces the opposite way now.', `<b>${n}</b> quarters: ${an(real)}.`), D: D({ q: n, from: n, cw, lit: m4(cw ? n : -n) }), mo: 'lit' }] };
    }
    /* two turns, one start: do they end the same? */
    const same = /same (place|way|as)/.test(Q) && !/face the same way|starts? (is|at)/.test(Q);
    if (same) {
      let A1 = tt[0] && { ...tt[0] }, B1 = null; if (!A1) return null;
      if (/another turn that ends the same|circle the turn that is the same|find another/.test(Q)) B1 = tt.slice(1).find(z => m4(z.cw ? z.q : -z.q) === m4(A1.cw ? A1.q : -A1.q) && !(z.q === A1.q && z.cw === A1.cw));
      else if (/right turn|left turn|turn right|turn left/.test(Q)) return s ? wayPlan() : null; else { B1 = tt[1] && { ...tt[1] }; if (B1 && !A1.way && !B1.way && /yes|true/.test(ANS)) B1.cw = m4(A1.q) === m4(B1.q); }
      if (!B1) return null; const cs2 = st >= 0 ? st : cs >= 0 ? cs : 0, e1 = cs2 + (A1.cw ? 1 : -1) * A1.q, e2 = cs2 + (B1.cw ? 1 : -1) * B1.q, ok = m4(e1) === m4(e2), pick = !says && !/do they end/.test(Q); let v = pick ? '' : V(ok); if (v == null) return null;
      if (pick && !(okW(QN[B1.q].split(' ')[0]) && okW(way(B1.cw)))) return null;
      const n1 = `${an(QN[A1.q])} ${way(A1.cw)}`, n2 = `${an(QN[B1.q])} ${way(B1.cw)}`;
      return { kind: 'same end', eq: eqA(pick ? 'The same turn' : 'The same place?', pick ? QN[B1.q] + ' ' + way(B1.cw) : ok ? 'Yes' : 'No'), steps: [first(cs2), { say: `Turn 1: ${o(an(QN[A1.q]))} ${way(A1.cw)}. ${endAt(e1)}.`, D: D({ st: cs2, q: A1.q, cw: A1.cw, c: 'o' }), mo: 'turn' }, { say: `Go back to the start. Turn 2: ${g(an(QN[B1.q]))} ${way(B1.cw)}. ${endAt(e2)}.`, D: D({ st: cs2, q: B1.q, cw: B1.cw, c: 'g', gh: m4(e1) }), mo: 'turn' },
        { say: `${ok ? (set > 2 ? 'Both point' : 'Both end at') : 'They end at 2 places:'} ${a(ok ? show(e1) : show(e1) + ' and ' + show(e2))}.${pick ? ` The same turn is ${a(n2)}.` : ''}${v}` + SM.end(A1.q === 2 ? 'Half way round is the opposite side, both ways.' : `${A1.q} quarter${A1.q > 1 ? 's' : ''} one way and ${B1.q} the other way: ${A1.cw === B1.cw ? 'compare the ends.' : `${A1.q} + ${B1.q} = ${A1.q + B1.q}.`}`, ok ? 'Different turns. The <b>same</b> end.' : 'Different turns. Different ends.'), D: D({ st: cs2, q: B1.q, cw: B1.cw, from: B1.q, c: 'g', gh: m4(e1), lit: m4(e1) }), mo: 'lit' }] };
    }
    if (/full turn ends where it started/.test(Q)) return { kind: 'full turn', eq: eqA('A full turn', 'back to the start'), steps: [first(cs >= 0 ? cs : 0), { say: `Turn all the way round. Count the quarters: ${cnt(4)}.`, D: D({ st: Math.max(0, cs), q: 4 }), mo: 'turn' }, { say: `It is back at the start. ${a('True')}.` + SM.end('4 quarter turns go all the way round.', 'A <b>full</b> turn ends at the start.'), D: D({ st: Math.max(0, cs), q: 4, from: 4, lit: Math.max(0, cs) }), mo: 'lit' }] };
    /* degrees */
    const degQ = /how many degrees|degrees (are )?in|= degrees|size of a right angle|= °|is °|is degrees|add to °|around a point/.test(Q) && !/which way/.test(Q);
    const two = /a quarter turn = ° a half turn = °|full turn is °. half a pie/.test(Q), tf3 = /2 right angles = 180.*full turn = 300.*3 quarter turns = 270/.test(Q);
    if (two || tf3) {
      const pie = /pie/.test(Q), n = tf3 || pie ? 4 : 2, k = pie ? ' of the circle' : ' turn', res = tf3 ? 'True, False, True' : pie ? '360°, 180°, 90°' : '90°, 180°'; if (!ANS || tf3 && !/true, false, true/.test(ANS)) return null;
      const L = [first(0), { say: `Turn 1 quarter. It is a square corner: ${o('90°')}.`, D: D({ q: 1, sq: 1, d90: 1 }), mo: 'turn' }, { say: `Turn 1 more: 90 + 90 = ${n === 2 ? a('180°') : g('180°')}. That is ${pie ? 'half' : 'a half'}${k}.`, D: D({ q: 2, from: 1, sq: 1, d90: 1 }), mo: 'turn' }];
      if (n === 4) L.push({ say: `3 quarters are 270°. 4 quarters are ${g('360°')}: ${pie ? 'the whole circle' : 'a full turn'}.`, D: D({ q: 4, from: 2, sq: 1, d90: 1 }), mo: 'turn' });
      L.push({ say: `The answers are ${a(res)}.${tf3 ? ' A full turn is 360°, not 300°.' : ''}` + SM.end('Each quarter is 90 degrees.', '<b>90</b>, <b>180</b>, <b>270</b>, <b>360</b>.'), D: D({ q: n, from: n, sq: 1, d90: 1 }), mo: 'light' });
      return { kind: 'degrees', eq: eqA('Answers', res), steps: L };
    }
    if (degQ) {
      let q = 0; const S = st >= 0 ? st : 0; if (st >= 0 && en >= 0) q = m4(en - st) || 4; else if (/how many degrees does \w+ turn in all/.test(Q)) return seqPlan(true); else q = tt.length ? tt[0].q : /right angle/.test(Q) ? 1 : /straight line/.test(Q) ? 2 : /around a point|full turn/.test(Q) ? 4 : 0;
      if (/half a pie|a quarter turn = ° a half turn/.test(Q) || !q || !TK.numsIn(src).includes(q * 90) && !SM.agrees(I, q * 90)) return null;
      const w = /right angle/.test(Q) && !tt.length ? 'A right angle' : /straight line/.test(Q) ? 'A straight line' : /around a point/.test(Q) ? 'All the way round' : 'A ' + QN[q];
      return { kind: 'degrees', eq: eqA(w, q * 90 + '°'), steps: [first(S), { say: q > 1 ? `Turn to ${set === 3 ? 'the end' : y(show(S + q))}. Count the quarter turns: ${o(cnt(q))}.` : `Turn ${o('1 quarter')}. It makes a square corner.`, D: D({ st: S, q, sq: 1 }), mo: 'turn' }, { say: `Each quarter turn is 90°.${q > 1 ? ` ${Array(q).fill(90).join(' + ')} =` : ' So the turn is'} ${a(q * 90 + '°')}.` + SM.end(`${q} quarter turn${q > 1 ? 's' : ''}: ${q} × 90 = ${q * 90}.`, `${w} is <b>${q * 90}</b> degrees.`), D: D({ st: S, q, from: q, sq: 1, d90: 1 }), mo: 'light' }] };
    }
    function seqPlan(deg) {
      const S = st >= 0 ? st : 0, [A1, B1] = tt; if (!A1 || !B1) return null; const e1 = S + (A1.cw ? 1 : -1) * A1.q, e2 = e1 + (B1.cw ? 1 : -1) * B1.q, n = A1.q + B1.q; if (A1.cw !== B1.cw) return null;
      if (deg ? !I.ans.includes(n * 90) || !QN[n] : !okW(show(e2).toLowerCase())) return null;
      return { kind: 'two turns', eq: eqA(deg ? `${A1.q * 90} + ${B1.q * 90}` : 'It faces', deg ? n * 90 + '°' : show(e2)), steps: [first(S), { say: `Turn 1: ${o(an(QN[A1.q]))}${A1.way ? ' ' + A1.way : ''}.${deg ? ` That is ${A1.q * 90}°.` : ` ${it} ${is} ${show(e1)}.`}`, D: D({ st: S, q: A1.q, cw: A1.cw, c: 'o' }), mo: 'turn' }, { say: `Turn 2: start from there. ${g(QN[B1.q][0].toUpperCase() + QN[B1.q].slice(1))}${deg ? `: ${B1.q * 90}°` : ''}.`, D: D({ st: S, q: n, from: A1.q, cw: A1.cw, c: 'o', c2: A1.q }), mo: 'turn' },
        { say: deg ? `${A1.q * 90}° + ${B1.q * 90}° = ${a(n * 90 + '°')}. That is ${a(an(QN[n]))}.` + SM.end(`${n} quarter turns: ${n} × 90 = ${n * 90}.`, `In all, <b>${n * 90}</b> degrees.`) : `Now ${it === 'It' ? 'it' : it} ${is} ${a(show(e2))}.` + SM.end('The second turn starts where the first turn ends.', `First ${show(e1)}. Then <b>${show(e2)}</b>.`), D: D({ st: S, q: n, from: n, cw: A1.cw, c: 'o', c2: A1.q, lit: m4(e2) }), mo: 'lit' }] };
    }
    if (tt.length > 1 && /then/.test(Q) && /which way|where/.test(Q)) return seqPlan(false);
    /* where does it face after the turn? */
    const optT = /circle the (same )?turn\b|which turn is|circle the (size|direction)|what turn|circle quarter|which way did|complete the sentence|write the size|size and direction|circle the way|turns? is it|quarter,? half or full|is it a (quarter|turn)/.test(Q);
    const where = !optT && /which way does|which way do i|where .* faces? now|circle where|where \w+ faces|draw the .* after|circle the (arrow|token) after|draw the end arrow|arrow after|circle all the turns/.test(Q);
    if (where) {
      const S = st >= 0 ? st : cs, t = tt[0] || (cnQ ? { q: cnQ, cw: s.cw, way: '' } : null); if (S < 0 || !t) return null; const e = S + (t.cw ? 1 : -1) * t.q, ew = show(e);
      if (/circle all the turns/.test(Q)) { const z = I.opts.map(x => { const w = SM.lower(x.t).match(/(three-quarter|quarter|half|full) turn ?(clockwise|counterclockwise)?/); return w && { id: x.id, q: QW[w[1]], cw: w[2] !== 'counterclockwise' }; }).filter(Boolean), en2 = at((Q.match(/arrow pointing (up|down|left|right)/) || [])[1]), hit = z.filter(x => m4(S + (x.cw ? 1 : -1) * x.q) === en2), miss = z.find(x => !hit.includes(x));
        if (hit.length !== 2 || hit[0].q !== hit[1].q || !hit.every(x => new RegExp(`\\b${x.id}\\)`).test(ANS))) return null;
        return { kind: 'same end', eq: eqA('Circle', hit.map(x => x.id + ')').join(' and ')), steps: [first(S), { say: `Turn ${hit[0].id}): ${o(an(QN[hit[0].q]))} ${way(hit[0].cw)}. It points ${W[en2]}.`, D: D({ st: S, q: hit[0].q, cw: hit[0].cw }), mo: 'turn' }, { say: `Turn ${hit[1].id}): ${g(an(QN[hit[1].q]))} ${way(hit[1].cw)}. It points ${W[en2]} too.`, D: D({ st: S, q: hit[1].q, cw: hit[1].cw, c: 'g' }), mo: 'turn' }, miss ? { say: `Turn ${miss.id}): ${an(QN[miss.q])}. It points ${W[m4(S + (miss.cw ? 1 : -1) * miss.q)]}. That is not ${W[en2]}.`, D: D({ st: S, q: miss.q, cw: miss.cw }), mo: 'turn' } : null, { say: `Circle ${a(hit.map(x => x.id + ')').join(' and '))}.` + SM.end('Half way round is the opposite side, both ways.', 'Up to down: a <b>half</b> turn.'), D: D({ st: S, q: hit[0].q, cw: hit[0].cw, from: hit[0].q, lit: en2 }), mo: 'lit' }].filter(Boolean) }; }
      const okE = okW(ew) || set === 3 && okW({ up: 'up', right: 'right', down: 'down', left: 'left' }[ew]) || /^[a-d]\W*$/.test(ANS.trim()) || !ANS && (/circle [a-d]\b|clockwise from|other way/.test(H)) || set === 0 && okW({ N: 'north', E: 'east', S: 'south', W: 'west' }[ew]); if (!okE) return null;
      const lt = (src.match(/^\W*([a-d])\b(?!\))/) || (!ANS && H.match(/circle ([a-d])\b/)) || [])[1], lp = (src.match(/^\W*([a-d])\) /) || [])[1];
      return { kind: 'where', eq: eqA(set === 3 ? 'It points' : 'It faces', ew), steps: [first(S), { say: `Make ${o(an(QN[t.q]))}${t.way ? ` ${way(t.cw)}` : ''}. Count the quarters: ${cnt(t.q)}.${t.way && !t.cw ? ' Counterclockwise is the other way from clock hands.' : t.way ? ' Clockwise is the way clock hands go.' : ''}`, D: D({ st: S, q: t.q, cw: t.cw }), mo: 'turn' },
        { say: `Now ${it === 'It' ? 'it' : it} ${me ? 'face' : set === 3 ? 'points' : is} ${a(ew)}.${lt || lp ? ` Circle ${(lt || lp).toUpperCase()}.` : ''}` + SM.end(t.q === 2 ? 'A half turn faces the opposite way.' : t.q === 4 ? 'A full turn ends where it started.' : t.q === 1 ? 'A quarter turn is 1 of 4 equal parts of the way round.' : 'Three-quarters is 3 of the 4 parts.', `Start: ${show(S)}. End: <b>${ew}</b>.`), D: D({ st: S, q: t.q, cw: t.cw, from: t.q, lit: m4(e) }), mo: 'lit' }] };
    }
    /* a pattern of turns: the next shape */
    if (/next/.test(Q) && !/each time/.test(Q.replace(/makes a turn (counter)?clockwise each time/, ''))) {
      const e = ['up', 'right', 'down', 'left'].findIndex(w => new RegExp(`(point\\w*|next is) ${w}\\b`).test(src)); const S = s && m4(e - (s.cw ? 1 : -1) * s.q); if (e < 0 || !s || !s.q) { if (!/circle the turn|complete the sentence/.test(Q)) return null; } else
      return { kind: 'next in the pattern', eq: eqA('Next', W[e]), steps: [{ say: `The rule is ${o(an(QN[s.q]))}${s.q === 2 ? '' : ' ' + way(s.cw)} each time. The last arrow points ${y(W[S])}.`, D: D({ st: S }), mo: 'start' }, { say: 'Turn it 1 more time.', D: D({ st: S, q: s.q, cw: s.cw }), mo: 'turn' }, { say: `The next arrow points ${a(W[e])}.` + SM.end('We use the same turn each time.', `Next: <b>${W[e]}</b>.`), D: D({ st: S, q: s.q, cw: s.cw, from: s.q, lit: e }), mo: 'lit' }] };
    }
    /* name the turn: from its start and its end */
    function wayPlan() {
      const S = st >= 0 ? st : cs; let q = 0, cw = true, wg = '';
      if (st >= 0 && en >= 0) { const d = m4(en - st) || 4, cc = s ? s.cw : !/counterclockwise/.test(src.replace(/\([^)]*\)/g, '')) || /(^|[^r])clockwise/.test(src) && !/counterclockwise/.test(src); cw = cc; q = cw ? d : m4(-d) || 4; }
      else if (s && s.q) { q = s.q; cw = s.cw; } else { const z = src.match(/(three-quarter|quarter|half|full)/), w = src.match(/counterclockwise|clockwise/); if (!z) return null; q = QW[z[1]]; cw = !w || w[0] === 'clockwise'; }
      if (S < 0 && st < 0) { if (cs < 0 && !s) return namedFrom(0, q, cw); }
      return namedFrom(Math.max(0, S), q, cw); void wg;
    }
    function namedFrom(S, q, cw) {
      const sz = QN[q].split(' ')[0], askW = /clockwise|turn (left|right)|turnleft|direction|which way|circle the way|size and dir/.test(Q + (/way:/.test(H) ? ' direction' : '')) && q !== 2 || /direction/.test(Q) || q === 2 && /half turn (counter)?clockwise/.test(Q) && /clockwise/.test(src), lr = /turn leftturn right|turn right|right turn|left turn/.test(Q) && !/which/.test(Q);
      let v = ''; const c1 = I.claim && SM.lower(I.claim.say).match(/(three-quarter|quarter|half|full) turn (clockwise|counterclockwise)?/);
      const both = /circle who is right/.test(Q); if (both) { if (!/both/.test(ANS)) return null; }
      else if (c1) { v = V(QW[c1[1]] === q && (!c1[2] || (c1[2] === 'clockwise') === cw)); if (v == null) return null; }
      else if (/true false|yes no/.test(Q)) { v = V(true); if (v == null) return null; }
      // plain: no answer is written, so the start and the end say it
      const plain = !ANS && !/quarter|half|full|clockwise/.test(H) && (st >= 0 && en >= 0 || s && s.q === q), onlyW = askW && !plain && !new RegExp(`\\b${sz}\\b`).test(src) && !c1;
      if (/which turn is/.test(Q) && !new RegExp('which turn is ' + way(cw)).test(Q)) return null;
      if (!plain && !both && !c1 && !lr && !/which turn is/.test(Q) && !(okW(sz) || onlyW && okW(way(cw)))) return null; if (!plain && askW && !lr && !c1 && /clockwise/.test(src) && !okW(way(cw)) && !(/or three-quarter/.test(src))) return null;
      const e = S + (cw ? 1 : -1) * q, sideN = cw ? 'right' : 'left', res = onlyW ? way(cw) : lr && /turn leftturn right/.test(Q) ? 'turn ' + sideN : an(QN[q]) + (askW && q < 4 ? ' ' + way(cw) : ''); if (lr && /turn leftturn right/.test(Q) && !okW(sideN)) return null;
      const lp = (src.match(/^\W*([a-d])\) /) || [])[1] || (/which turn is/.test(Q) && ((src.match(/circle ([a-d])\b/) || [])[1] || '').toUpperCase()) || '', each = /each time/.test(Q);
      return { kind: 'name the turn', eq: eqA('The turn', res.replace(/^a /, '')), steps: [first(S), { say: `At the end ${it === 'It' ? 'it' : it} ${is} ${y(show(e))}.${q === 4 ? ' It went all the way round.' : ''}`, D: D({ st: S, end: m4(e) }), mo: 'end' }, { say: `Turn from the start to the end. Count the quarters: ${o(cnt(q))}.${askW ? (cw ? ' It goes the way clock hands go.' : ' It goes the other way from clock hands.') : ''}`, D: D({ st: S, q, cw, end: m4(e) }), mo: 'turn' },
        { say: `It is ${a(res)}${each ? ' each time' : ''}.${lr && !/leftturn/.test(Q) ? ` ${cw ? 'Clockwise is a right turn' : 'Counterclockwise is a left turn'} for an arrow that points up.` : ''}${both ? ` Three-quarters the other way ends in the same place. So ${a('both')} are right.` : ''}${lp ? ` Circle ${lp}${/[A-D]/.test(lp) ? '' : ')'}.` : ''}${v}` + SM.end(onlyW || askW && q !== 2 ? whyW : q === 2 ? 'A half turn ends on the opposite side.' : q === 4 ? '4 quarters go all the way round.' : `It goes past ${q} of the 4 equal parts.`, `${q === 1 ? '<b>1</b> quarter' : `<b>${q}</b> quarters`}: ${an(QN[q])}.`), D: D({ st: S, q, cw, from: q, end: m4(e), lit: m4(e) }), mo: 'lit' }] };
    }
    if (optT || I.claim && /did a (quarter|half|full|three-quarter) turn/.test(Q) || /each time|makes a turn|is the same as a quarter turn/.test(Q) || clock) { if (!s && st < 0 && !optT) return null; return wayPlan(); }
    return null;
  }
  /* the dial */
  const DW = 640, DH = 400, DX = 320, DY = 200, DR = 148;
  const dp = (deg, r) => [DX + r * Math.sin(deg * Math.PI / 180), DY - r * Math.cos(deg * Math.PI / 180)], dt = (x, y, t, fs, f, at = '') => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${fs}" font-weight="800" fill="${f || '#1d2733'}" text-anchor="middle" dominant-baseline="central"${at}>${esc(String(t))}</text>`;
  const arrowG = (deg, c, id, hand) => `<g data-ar="${id}" transform="rotate(${deg} ${DX} ${DY})">${hand ? `<line x1="${DX}" y1="${DY + 16}" x2="${DX}" y2="${DY - 118}" stroke="${c}" stroke-width="13" stroke-linecap="round"/>` : `<path d="M${DX - 11} ${DY + 44} V${DY - 62} H${DX - 32} L${DX} ${DY - 122} L${DX + 32} ${DY - 62} H${DX + 11} V${DY + 44} Z" fill="${c}" stroke="#fff" stroke-width="3"/>`}</g>`;
  function drawDM(ctx, D) {
    const W = SETS[D.set], sg = D.cw ? 1 : -1, s0 = D.st * 90; let g = `<circle cx="${DX}" cy="${DY}" r="${DR}" fill="#fff" stroke="#1d2733" stroke-width="5"/>`;
    for (let k = 0; k < D.q; k++) { const a0 = s0 + sg * k * 90, p = r => (z => z.map(n => n.toFixed(1)).join(' '))(dp(a0, r)), z = r => (x => x.map(n => n.toFixed(1)).join(' '))(dp(a0 + sg * 90, r)), c = D.c2 && k >= D.c2 ? 'g' : D.c || 'o', f = sg > 0 ? 1 : 0, r = DR - 3;
      g += `<path data-q="${k}" d="M${p(r / 2)} A${r / 2} ${r / 2} 0 0 ${f} ${z(r / 2)}" fill="none" stroke="${PC[c][0]}" stroke-width="${r}"/><path data-qe="${k}" d="M${p(r)} A${r} ${r} 0 0 ${f} ${z(r)}" fill="none" stroke="${PC[c][1]}" stroke-width="7"/>`; }
    for (let k = 0; k < (D.set === 2 ? 12 : 4); k++) { const a1 = dp(k * (D.set === 2 ? 30 : 90), DR), b1 = dp(k * (D.set === 2 ? 30 : 90), DR - 14); g += `<line x1="${a1[0]}" y1="${a1[1]}" x2="${b1[0]}" y2="${b1[1]}" stroke="#1d2733" stroke-width="5"/>`; }
    W.forEach((w, i) => { const wd = Math.max(50, w.length * 19 + 24), p = dp(i * 90, DR + (i % 2 ? 14 + wd / 2 : 27)), on = D.lit === i, st = D.st === i && !D.plain; g += `<g data-lb="${i}">${on || st ? `<rect x="${(p[0] - wd / 2).toFixed(1)}" y="${(p[1] - 22).toFixed(1)}" width="${wd}" height="44" rx="11" fill="${on ? '#fff' : PC.y[0]}" stroke="${on ? '#1857b8' : PC.y[1]}" stroke-width="${on ? 5 : 3}"/>` : ''}${dt(p[0], p[1] + 1, w, 34, on ? '#1857b8' : '')}</g>`; });
    const hand = D.noun === 'hand', now = s0 + sg * D.q * 90;
    if (D.q || D.end != null) g += arrowG(s0, '#b4bdc7', 's', hand); if (D.gh != null) g += arrowG(D.gh * 90, PC.o[1], 'g1', hand); if (D.end != null && !D.q) g += arrowG(D.end * 90, '#1857b8', 'e', hand); if (D.q || D.end == null) g += arrowG(now, '#1857b8', 'n', hand);
    for (let k = 0; k < D.q; k++) { const p = dp(s0 + sg * (k * 90 + 45), 100); if (D.sq) { const u = dp(s0 + sg * k * 90, 30), v = dp(s0 + sg * (k + 1) * 90, 30), w = dp(s0 + sg * (k * 90 + 45), 30 * Math.SQRT2); g += `<path data-qs="${k}" d="M${u} L${w} L${v}" fill="none" stroke="#1d2733" stroke-width="4"/>`; }
      g += `<g data-qn="${k}"><circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="${D.d90 ? 29 : 23}" fill="#fff" stroke="${PC[D.c2 && k >= D.c2 ? 'g' : D.c || 'o'][1]}" stroke-width="4"/>${dt(p[0], p[1] + 1, D.d90 ? '90°' : k + 1, D.d90 ? 26 : 32)}</g>`; }
    g += `<circle cx="${DX}" cy="${DY}" r="9" fill="#1d2733"/>`;
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${DW} ${DH}" xmlns="${NS}" role="img" aria-label="Turns">${g}</svg>`; size(ctx, DW, DH);
  }
  function moveDM(x) {
    return (q, svg) => {
      const D = x.D, $ = z => [...svg.querySelectorAll(z)], org = `${DX}px ${DY}px`;
      if (x.mo === 'turn') { const f = D.from || 0, sg = D.cw ? 1 : -1;
        for (let k = f; k < D.q; k++) { const e = $('[data-ar="n"]'), now = (D.st * 90) + sg * D.q * 90, a0 = D.st * 90 + sg * k * 90, ms = 850;
          // one turning motion a quarter; the arrow waits at each quarter while its number comes in
          q.draw($(`[data-q="${k}"]`), { ms }); q.draw($(`[data-qe="${k}"]`), { with: true, ms }); if (k === f) { const n = D.q - f, step = ms + 300, tot = n * step, kf = []; for (let i = 0; i < n; i++) for (let j = 0; j <= 6; j++) kf.push({ offset: Math.min(1, (i * step + ms * j / 6) / tot), transform: `rotate(${(a0 + sg * 90 * (i + j / 6)).toFixed(1)}deg)`, transformOrigin: org, easing: 'linear' }); kf.push({ offset: 1, transform: `rotate(${now}deg)`, transformOrigin: org }); jobsTo(q, e, kf, tot); }
          q.fade($(`[data-qn="${k}"], [data-qs="${k}"]`), { ms: 300 }); } }
      else if (x.mo === 'start') q.move($('[data-ar="n"] > *'), { dy: 90, ms: 700 });
      else if (x.mo === 'end') q.fade($('[data-ar="e"]'), { ms: 700 });
      else if (x.mo === 'lit') q.ring($(`[data-lb="${D.lit}"] text`), { gap: 1000, pad: 9 });
      else if (x.mo === 'light') q.to($('[data-q]'), [{ opacity: 1 }, { opacity: 0.25 }, { opacity: 1 }, { opacity: 0.25 }, { opacity: 1 }], { ms: 1100 });
      return q;
    };
  }
  // the arrow's whole turn runs beside the quarters' own moves: it starts with the first one and takes no time in the line
  function jobsTo(q, e, kf, ms) { e.forEach(z => { q.to([z], null, { with: true, ms: 1, kf: n => { const an1 = n.animate(kf, { duration: ms, fill: 'backwards' }); setTimeout(() => { const M = z.ownerSVGElement && z.ownerSVGElement._mo; if (M) M.anims.push(an1); }, 0); return [{}, {}]; } }); }); }
  window.AwsajTurnsDM = { planOf: (s, I, P) => planDM(s, I, P), draw: drawDM, move: moveDM };
  function demo(ctx, P) {
    if (!ctx.start || !SM) return null;
    const S0 = JSON.parse(ctx.start); let p = null; try { p = planDM(S0, SM.info(P), P || {}); } catch (e) { console.warn('turns steps', e); p = null; }
    return p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map(x => ({ say: x.say, run: S => { S.dm = x.D; }, mo: moveDM(x) })) });
  }
  /* DM-END */
  const def = {
    demo,
    key: 'turns', title: 'Turns', icon: '↻', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-turns',
    winW: (ctx, AW) => Math.min(AW * 0.55, 640),
    init(cfg) {
      const t = T2(), start = t.dirOf ? t.dirOf(cfg.start, 0) : 0, q = t.quarters ? t.quarters(cfg.turn) : 0, cw = !/counter|anti|ccw|left/i.test(String(cfg.dir || ''));
      const s = { start, ang: start * 90, last: null, q, cw, ghost: true, hide: !!cfg.hide, char: String(cfg.char || 'arrow'), around: Array.isArray(cfg.around) ? cfg.around.slice(0, 4).map(x => x ? String(x) : '') : [],
        anti: /anti/i.test(String(cfg.dir || '')) || !!cfg.anti, ccw: cfg.ways !== 'clockwise' && cfg.ways !== false, rev: {} };
      while (s.around.length < 4) s.around.push('');
      // end: the turn already done; with hide the turn is the answer, so only the start shows until the last step or Show
      // answer (tool audit 18 Dec: the end arrow and arc gave the quarter turn away)
      if (q && cfg.end && !s.hide) { s.last = { q, cw, from: s.ang }; s.ang += (cw ? 1 : -1) * q * 90; }
      if (!s.hide) s.rev.t = true;
      return s;
    },
    // where it starts, where it faces and the turn (its arrow) are on the picture: the turn's name is a reading only when
    // the problem hides it (a ? to show)
    read(ctx) { const s = ctx.s, v = !s.last && s.q ? tName(s.q) + ' ' + way(s, s.cw) : turnTxt(s); return s.hide ? [{ k: 't', label: 'The turn', val: v, html: `<span style="color:var(--dm-blue)">${esc(v)}</span>` }] : []; },
    // a problem with a turn has an answer (where it faces after the turn, or the turn's name)
    hasAnswer: ctx => !!ctx.s.q,
    controls(ctx) {
      const s = ctx.s;
      return [
        s.q ? { t: 'btn', k: 'play', label: 'Show the turn', ic: 'play', pri: true, run: () => { s.ang = s.start * 90; s.last = null; return def.turn(ctx, s.q, s.cw); } } : null,
        { t: 'btn', k: 'cw', label: 'Quarter turn clockwise', html: '¼ turn ↻', run: () => def.turn(ctx, 1, true) },
        s.ccw ? { t: 'btn', k: 'ccw', label: 'Quarter turn ' + way(s, false), html: '¼ turn ↺', run: () => def.turn(ctx, 1, false) } : null,
        { t: 'btn', k: 'half', label: 'Half turn', ic: 'reset', opt: true, run: () => def.turn(ctx, 2, true) },
        { t: 'btn', k: 'back', label: 'Back to the start', ic: 'undo', opt: true, dis: s.ang === s.start * 90 && !s.last, why: 'It is at the start', run: () => { s.ang = s.start * 90; s.last = null; } },
        { t: 'seg', k: 'start', label: 'Start facing', val: s.start, opt: true, opts: DIRS.map((d, i) => [i, s.around[i] ? esc(s.around[i]) : d]), pick: v => { s.start = +v; s.ang = s.start * 90; s.last = null; } },
      ];
    },
    // what the model shows (tools_touch_test): where it started, where it faces, the turn's name when shown
    shows(ctx) { const s = ctx.s, out = [word(s, s.start), word(s, head(s))]; if (s.last && ctx.shown('t')) out.push(turnTxt(s)); return out; },
    // Show steps (Tim, 4 Dec): where it starts (its dot lit), then one quarter turn a step, the dot it now faces lit with the
    // turns so far ("2 quarter turns: it faces the board"); the last step names the turn
    steps(ctx) {
      const s = ctx.s; if (!s.q) return [];
      const dot = h => `[data-mark="${((h % 4) + 4) % 4}"] .w4-tdot`, nm = `a ${tName(s.q)} ${way(s, s.cw)}`, d = s.cw ? 1 : -1, out = [];
      const done = s.ang === endAng(s) && s.last;
      out.push({ say: `It ${done ? 'started' : 'starts'} facing ${word(s, s.start)}`, run: S => { S.ghost = true; if (!done) { S.ang = S.start * 90; S.last = null; } }, hi: dot(s.start) });
      for (let k = 1; k <= Math.min(s.q, 8); k++) {
        const kk = k, h = s.start + d * k, last = k === Math.min(s.q, 8);
        out.push({ say: `${k === 1 ? `1 quarter turn ${way(s, s.cw)}` : `${k} quarter turns`}: it faces ${word(s, ((h % 4) + 4) % 4)}${last ? `. That is ${nm}` : ''}`,
          run: S => { S.ghost = true; S.last = { q: last ? S.q : kk, cw: S.cw, from: S.start * 90 }; S.ang = last ? endAng(S) : S.start * 90 + d * kk * 90; if (last) S.rev.t = true; }, hi: dot(h) });
      }
      return out;
    },
    summary: ctx => { const s = ctx.s; return { start: s.start, ang: s.ang, faces: DIRS[head(s)], last: s.last ? { q: s.last.q, cw: s.last.cw } : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    charG(ctx, G, ang, ghost) {
      const s = ctx.s, f = T2().charSVG, sz = s.char === 'arrow' ? 130 : 220, c = ghost ? '#9aa5b1' : s.col.c || undefined;
      return `<g class="${ghost ? 'w4-ghost' : 'w4-char'} w2-pic"${ghost ? '' : ' data-char="1"'} transform="translate(${G.CX} ${G.CY}) rotate(${ang})">${ghost ? '' : '<circle class="w2-hit" r="130"/>'}${f ? f(s.char, sz, c) : ''}</g>`;
    },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDM(ctx, ctx.s.dm);
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || {}, an = ctx._anim;
      let g = `<circle class="w4-ring" cx="${G.CX}" cy="${G.CY}" r="${RT}"/>`;
      for (let i = 0; i < 4; i++) { const [x, y] = pt(G, i * 90, RT); g += `<g data-mark="${i}"><circle class="w2-hit" cx="${x}" cy="${y}" r="36"/><circle class="w4-tdot${sel.mark === i ? ' hi' : ''}" cx="${x}" cy="${y}" r="16"/></g>`; }
      s.around.forEach((w, i) => {
        if (!w) return; const [x, y] = pt(G, i * 90, RT + 66), k = w.toLowerCase(), I = (T2().ICON || {});
        if (I[k]) { g += W2.pic(k, W2.COLN[W2.KIND_COL[k] || 'red'], x - 40, y - 40, 80); return; }
        const wd = Math.max(100, w.length * 21 + 30); g += `<rect class="w4-keybox" x="${x - wd / 2}" y="${y - 29}" width="${wd}" height="58" rx="12"/>` + W4.txt(x, y, w, 34);
      });
      if (s.last && s.last.q && !an) { const a0 = s.last.from, a1 = a0 + (s.last.cw ? 1 : -1) * s.last.q * 90;
        g += W4.arcArrow(G.CX, G.CY, 160, a0 + (s.last.cw ? 6 : -6), a1, { cls: s.last.cw ? '' : 'neg', w: 9 }); }
      if (s.ghost) g += this.charG(ctx, G, s.start * 90, true);
      g += this.charG(ctx, G, an ? an.from : s.ang, false);
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="It faces ${esc(word(s, head(s)))}">${g}</svg>`;
      size(ctx, G.W, G.H);
      if (an) { const c = v.box.querySelector('[data-char]'), t0 = performance.now(), dur = an.ms;
        const step = t => { const k = Math.min(1, (t - t0) / dur), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; if (!c.isConnected) return; c.setAttribute('transform', `translate(${G.CX} ${G.CY}) rotate(${an.from + (an.to - an.from) * e})`); if (k < 1) requestAnimationFrame(step); else { ctx._anim = null; ctx.draw(); } };
        requestAnimationFrame(step); }
    },
    turn(ctx, q, cw) {
      const s = ctx.s, from = s.ang; if (!cw && !s.ccw) { ctx.toast('This problem turns clockwise only'); return false; }
      s.ang += (cw ? 1 : -1) * q * 90; s.last = { q, cw, from }; if (s.hide) s.rev.t = false;
      ctx._anim = { from, to: s.ang, ms: 350 + q * 200 };
    },
    parts: '[data-char], [data-mark]',
    partLabel: (ctx, el) => el.dataset.char ? 'The picture' : 'The dot ' + DIRS[+el.dataset.mark],
    part(ctx, el) { return el.closest && el.closest('.wyt [data-char]') ? 'c' : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (id !== 'c') return; if (c) ctx.s.col.c = c; else delete ctx.s.col.c; },
    // a tap acts at once (no pop-up): the picture makes a quarter turn clockwise; a dot: turn clockwise to face it
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const m = el.closest && el.closest('[data-mark]'), c = el.closest && el.closest('[data-char]');
      if (m) { const i = +m.dataset.mark, d = ((i - head(s)) % 4 + 4) % 4; if (!d) { ctx.toast('It faces ' + word(s, i) + ' now'); return; } return ctx.act(() => this.turn(ctx, d, true)); }
      if (c) return ctx.act(() => this.turn(ctx, 1, true));
    },
    mount(ctx) {
      const A = p => { const G = geo(ctx.s); return Math.atan2(p[0] - G.CX, G.CY - p[1]) * 180 / Math.PI; };
      W1.gestures(ctx, {
        // the picture, or anywhere on its ring (a big target on the board), turns it
        grab: el => el.closest && (el.closest('[data-char]') || (el.classList && el.classList.contains('w4-ring'))) ? { a0: ctx.s.ang, acc: 0 } : null,
        over: (ref, p) => { const a = A(p), G = geo(ctx.s); if (ref.prev == null) ref.prev = a; let da = a - ref.prev; if (da > 180) da -= 360; if (da < -180) da += 360; ref.prev = a; ref.acc += da;
          const c = ctx.v.box.querySelector('[data-char]'); if (c) c.setAttribute('transform', `translate(${G.CX} ${G.CY}) rotate(${ref.a0 + ref.acc})`);
          const q = Math.round(ref.acc / 90); return q ? { text: tName(Math.abs(q)) + ' ' + way(ctx.s, q > 0), go: true } : { text: 'Turn it round' }; },
        drop: ref => { const q = Math.round(ref.acc / 90); if (!q) return ctx.draw(); ctx.act(() => { const s = ctx.s; if (q < 0 && !s.ccw) { ctx.toast('This problem turns clockwise only'); return false; } s.ang = ref.a0 + q * 90; s.last = { q: Math.abs(q), cw: q > 0, from: ref.a0 }; if (s.hide) s.rev.t = false; }); },
        noRing: () => true,
      });
    },
    markC(ctx, i) { const G = geo(ctx.s), [x, y] = pt(G, i * 90, RT); return P2S(ctx, x, y); },
    charC(ctx, deg = 0, r = 80) { const G = geo(ctx.s), [x, y] = pt(G, ctx.s.ang + deg, r); return P2S(ctx, x, y); },
    help: [
      { demo: 'drag', say: 'Drag the picture round. It stops on a quarter turn.', show: ctx => ({ pts: [def.charC(ctx, 0), def.charC(ctx, 45), def.charC(ctx, 90)] }) },
      { demo: 'tap', say: 'Tap a dot on the circle to turn clockwise and face it.', show: ctx => ({ tap: true, pts: [def.markC(ctx, (head(ctx.s) + 1) % 4)] }) },
      { demo: 'tap', say: 'Tap the picture for a quarter turn clockwise. The buttons under it turn it either way.', show: ctx => { const G = geo(ctx.s); return { tap: true, pts: [P2S(ctx, G.CX, G.CY), elC(ctx, '[data-cc="cw"]')] }; } },
      { demo: 'field', say: 'Say the turn. Tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="t"]')] }) },
    ],
    tips: ['Ask "Which way will it face after a quarter turn clockwise?" before turning.',
      'The gray picture shows where it started; the blue arrow shows the turn (purple the other way).',
      'Put things around the circle (around) to say "It faces the door".',
      'Hide the turn name so students name the turn from the start and end.',
      'The gear has Half turn, Back to the start and where it starts facing.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.CX - 90, G.CY - 150, 180, 240); }, say: 'Tap or drag the picture to turn it.', side: 'right' },
      { at: ctx => { const p = def.markC(ctx, 1); return { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Tap a dot to turn and face it.', side: 'right' },
      HELPBTN],
    head,
  };
  TK.define(def);
})();
