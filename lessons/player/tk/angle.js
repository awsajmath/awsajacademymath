/* Kit tool: angle (Angle maker; key protractor = the same tool with the protractor on). Set-up keys as before:
   { k: 'angle', deg: 60, hideDeg: true (every degree is ? until shown), hide: ['deg' | 'a' | 'b'] (only those are ?),
   split: 45 (2 angles: a + b), parts: [a, b] (the same), protractor: true, label }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag the white circle on the arm to turn it (1 degree on the
   protractor, else 5); drag the split arm; drag the circle on the base to turn the whole angle. Tap a "?" = show it; tap the
   angle (or one of its 2 parts) = show or hide its degrees; tap a white circle = pick that arm (its − / + under the
   picture). Under the picture: Angle − / +, Part a − / + (split), Turn it − / + (the base arm picked), Protractor, Right
   angle check. Behind the gear: Split into 2 angles / Make one angle, Hide the degrees / Show the degrees. The kind of
   angle (acute, right ...) is a "?" under the picture. Show steps: measure (or add / take away the parts), then the kind.
   job: the pictures of tk/turns.js (order, onto, facts, lines, angles, house ...): { k: 'angle', job: 'order', items: [{ l: 'A', deg: 130 }], from: 'small' }.
   The protractor reads both ways: outer scale from the left, inner scale from the right, as on a real protractor and the slides; a tick every degree. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { clamp, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  // tight round the arms and the protractor: the angle draws as big as its room allows
  const CX = 390, CY = 380, RAY = 320, R1 = 300, D2R = Math.PI / 180;
  const type = d => d === 90 ? 'right angle' : d < 90 ? 'acute angle' : d < 180 ? 'obtuse angle' : d === 180 ? 'straight angle' : d < 360 ? 'reflex angle' : 'full turn';
  const KIND = d => d === 90 ? 'It fits the square corner: a right angle' : d < 90 ? 'Smaller than a right angle: an acute angle' : d < 180 ? 'Bigger than a right angle: an obtuse angle' : d === 180 ? 'A straight line: a straight angle' : d < 360 ? 'More than a straight line: a reflex angle' : 'All the way around: a full turn';
  const HK = { deg: 'd', d: 'd', a: 'a', b: 'b', type: 't', t: 't' };
  /* DM-BEGIN */
  /* ---------------- Show me (Tim, 22 Dec: every Best tool works through its own problems, step by step, animated)
     The plan comes from the problem's words; the picture is one vertex with thick arms (fan), a protractor, a square corner:
       measure  the 0 line on one arm, the scale that starts at 0 on that arm (the other scale turns gray), count up to the other arm
       draw     the same scale, a dot at the number, the arm
       name     a square corner (or a straight line) laid on the angle: acute, right, obtuse, reflex; a list of angles on cards
       sum      the whole (90, 180, 360 or a given angle), the known parts, what is left; parts to add; equal parts; a triangle's
                corners on a straight line; crossing lines; a pie chart's sectors
       turn     90 degrees a quarter turn; compass, clock and arrow problems use the picture of the Turns tool
     null when the words ask something else or the result is not the problem's answer. */
  const SM = window.AwsajSM;
  const PC = { o: ['#ffd8b5', '#e07a1f'], g: ['#cdeedb', '#1e8a4c'], p: ['#e6d9fb', '#7b4fd1'], b: ['#dbe8fb', '#1857b8'], y: ['#fde68a', '#d4a514'], w: ['#fff', '#7b8896'] };
  const INK = '#1d2733', CS = ['o', 'g', 'p', 'y'];
  const kind = d => d < 90 ? 'acute' : d === 90 ? 'right' : d < 180 ? 'obtuse' : d === 180 ? 'straight' : 'reflex';
  const an = w => (/^[aeiou]/.test(w) ? 'an ' : 'a ') + w, cap = t => t[0].toUpperCase() + t.slice(1);
  const eqT = (t, v, op) => d => `<span class="eq-op">${TK.util.esc(t)}</span><span class="eq-op">${op || '='}</span>${TK.EQ.a(v, d)}`;
  const NO = { no: 1 };
  // the verdict of a claim, when the answer has one: it must be the answer's own (else no plan)
  function verdict(I, ok) {
    const a = I.answer || '', m = a.match(/(?:^|circle |^\W+)(true|false|yes|no)\b/i); if (!m) return '';
    if (/true|yes/i.test(m[1]) !== ok) throw NO;
    return ' ' + cap(m[1].toLowerCase()) + '.';
  }
  // the words up to the first worked line; protractor scales taken out
  function label(I) {
    let t = I.text.replace(/\d{14,}/g, ' ').replace(/[“"][^”"]*[”"]/g, m => /=|\b(is|about) (about )?\d/.test(m) ? ' ' : m).replace(/90°180°360°.*$/, '').replace(/\s*−\s*=\s*$/, '');
    const c = t.search(/\s[a-z?]? ?= ?|\d+°? ?[+−÷×] ?|\s°? ?[−+] |\bTrue False\b|\bYes ?No\b|\sa\) /); if (c > 0) t = t.slice(0, c);
    return t;
  }
  const degs = t => (t.match(/\d+(?:\.\d+)?(?=°)/g) || []).map(Number);

  function planOf(s, I, P) {
    if (!I) return null;
    { const l = SM.clean(P.title || (window.LESSON || {}).title || ''); if (l && I.text.startsWith(l)) { const t = SM.clean(I.text.slice(l.length)).replace(/^[★☆\s]+/, ''); I = { ...I, text: t, low: SM.lower(t) }; } }
    const { y, o, g, a } = SM, Q = I.low.replace(/\d{14,}/g, ' '), title = SM.lower(P.title || (window.LESSON || {}).title || ''), A = I.ans, ANS = I.exact ? SM.lower(I.answer) : '', H = SM.lower(I.how.join(' ')), L = label(I), LL = L.toLowerCase(), K0 = degs(L);
    const dg = n => `${n}°`, cg = { o, g, p: x => `<span class="dm-p">${x}</span>`, y, b: a }, has = n => SM.agrees(I, n), all = degs(I.text.replace(/\d{14,}/g, ' '));
    const fan = (steps, k, eq) => ({ kind: k, eq, steps });
    const said = I.claim ? SM.lower(I.claim.say) : (Q.match(/says[^.]*? (\d+)°/) || [''])[0], cl = said && degs(said.replace(/ (?=°)/g, ''));

    /* turns: the Turns tool's picture */
    if (/minute hand|faces?\b|facing|clockwise|the arrow|quarter turns make|after a full turn|size of the turn|direction of the turn|a quarter turn = ° a half|full turn = 300|full turn is °. half a pie/.test(Q)) {
      const X = window.AwsajTurnsDM; const p = X && X.planOf(null, I, P); return p ? { ...p, steps: p.steps.map(x => ({ say: x.say, D: { turn: x.D }, mo: x.mo })) } : null;
    }
    /* how many right angles a shape has */
    if (/how many right angles|count the right angles|has right angles|has\s+right angles/.test(Q)) {
      const sh = /rectangle/.test(Q) ? 'rectangle' : /square/.test(Q.replace(/square corner/g, '')) ? 'square' : /triangle/.test(Q) ? 'triangle' : /shape have/.test(Q) && /2 bottom/.test(ANS) ? 'house' : '';
      const n = { rectangle: 4, square: 4, triangle: 1, house: 2 }[sh]; if (!n || !has(n)) return null;
      const D = { shape: sh, n: 0 };
      return fan([{ say: `Look at each corner of the ${sh === 'house' ? 'shape' : sh}. A right angle is a square corner.`, D, mo: ['shape'] },
        { say: `Put a square corner in 1 corner. It fits: ${y('1')}.`, D: { ...D, n: 1 }, mo: ['tick'] },
        { say: n === 1 ? 'Check the other 2 corners. They are smaller. They do not fit.' : `Check the other corners. ${n === 2 ? 'The next one fits. The other 3 are wider.' : 'They all fit.'}`, D: { ...D, n, no: 1 }, mo: ['tick'] },
        { say: `Count: ${a(n + (n > 1 ? ' right angles' : ' right angle'))}.` + SM.end('A right angle fits a square corner.', `It has <b>${n}</b> right angle${n > 1 ? 's' : ''}.`), D: { ...D, n, no: 1, ans: 1 }, mo: ['light'] }], 'count corners', eqT('Right angles', n));
    }
    /* degrees of a turn or a named angle: quarters of 90 */
    {
      const q = /three.quarter turn|3 quarter/.test(Q) && !/true/i.test(Q) ? 3 : /half turn|straight (line|angle) is|1 straight line|a straight line =|on a straight line add to|straight line are|half a pie/.test(Q) && !/quarter/.test(Q) ? 2 : /quarter turn|right angle (is|=)|size of a right angle|right angle = °?/.test(Q) && !/half|acute|obtuse|how many/.test(Q) ? 1 : /full turn|around a point =|go around a point\. circle the fact|angles in the square/.test(Q) && !/triangle|300|sets|half|same/.test(Q) && !/pie/.test(Q) ? 4 : 0;
      const val = q * 90;
      if (q && !cl.length && has(val) && (K0.filter(x => ![90, 180, 270, 360].includes(x)).length === 0 || /circle the size of a/.test(Q)) && !/how many right|true false/.test(Q)) {
        const nm = { 1: /right angle/.test(Q) ? 'A right angle' : 'A quarter turn', 2: /straight/.test(Q) ? 'A straight line' : 'A half turn', 3: 'A three-quarter turn', 4: /in the square/.test(Q) ? 'The 4 angles of a square' : /point/.test(Q) ? 'Around a point' : 'A full turn' }[q], S = [];
        const D = n => ({ span: q > 2 || q === 1 ? 360 : 180, rays: [0].concat(Array.from({ length: n }, (_, i) => (i + 1) * 90)).filter((x, i, l) => x < 360 && l.indexOf(x) === i), sec: Array.from({ length: n }, (_, i) => ({ a: i * 90, b: i * 90 + 90, c: 'ogpy'[i], t: '90°' })), sq: 1 });
        if (q === 1) { const full = { span: 360, rays: [0, 90, 180, 270], sq: 1, sec: [], whole: [0, 360, '360°'] };
          S.push({ say: `A full turn is ${y('360°')}.`, D: full, mo: ['whole'] }, { say: 'Cut it in 4 equal parts. 1 part is a quarter turn.', D: { ...full, sec: [{ a: 0, b: 90, c: 'o', t: '?' }] }, mo: ['rays', 'sec:0'] },
            { say: `360 ÷ 4 = ${a('90°')}.` + SM.end('4 × 90 = 360.', `${nm} is <b>90</b> degrees.`), D: { ...full, sec: [{ a: 0, b: 90, c: 'b', t: '90°' }] }, mo: ['lab:0'] });
        } else { for (let n = 1; n <= q; n++) S.push({ say: n === 1 ? `Start with 1 square corner: ${o('90°')}.` : n === q ? `Put on the last one: ${Array(q).fill('90').join(' + ')} = ${a(val + '°')}.` + SM.end(`${q} square corners make ${nm.toLowerCase()}.`.replace('make around a point', 'fit around a point'), `${nm} is <b>${val}</b> degrees.`) : `Put on 1 more: ${Array(n).fill('90').join(' + ')} = ${n * 90}°.`, D: { ...D(n), whole: n === q ? [0, val, val + '°'] : null }, mo: ['ray:' + n, 'sec:' + (n - 1)].concat(n === q ? ['whole'] : []) }); }
        return fan(S, 'degrees', eqT(nm, val + '°'));
      }
    }
    /* protractor: a wrong scale */
    const PD = (d, fl, st) => ({ span: 180, flip: fl, pro: { sc: fl ? 'out' : 'in' }, rays: [0], ...st, deg: d }), scN = fl => fl ? 'outer' : 'inner', hot = t => t.replace(/(\d+)(?=$|, then)/, m => o(m)).replace(/then (\d) more/, (m, n) => `then ${o(n + ' more')}`), cnt = d => { const t = d - d % 10, l = t <= 30 ? Array.from({ length: t / 10 + 1 }, (_, i) => i * 10).join(', ') : `0, 10, 20 ... ${t}`; return d % 10 ? `${l}, then ${d % 10} more` : l; };
    const fl = /right end|left arm/.test(Q + ' ' + H), d = s.deg, isPro = s.pro || /protractor/.test(Q) || /\d{14,}/.test(I.text);
    const want = Q.match(/(?:wants a|draw an? (?:angle of |angle of about )?|draw 3 angles of )\s?(\d+)°/);
    if (isPro && want && /wrong|is omar right/.test(Q)) {
      const w = +want[1], b = 180 - w, who = (I.text.match(/([A-Z][a-z]+) wants/) || [])[1]; if (!who || w === 90) return null;
      return fan([
        { say: `${who} wants ${y(w + '°')}. Is this angle ${w}°? Put the 0 line on the bottom arm.`, D: PD(b, false, { rays: [0, b], pro: { sc: '' } }), mo: ['pro'] },
        { say: `Find the scale that starts at 0 on this arm: the ${scN(false)} numbers.`, D: PD(b, false, { rays: [0, b], cnt: 0 }), mo: ['cnt'] },
        { say: `Count up this scale: ${cnt(b)}. It is ${o(b + '°')}, not ${w}°.`, D: PD(b, false, { rays: [0, b], cnt: b, sec: [{ a: 0, b, c: 'o', t: b + '°' }] }), mo: ['cnt'] },
        { say: `${w}° is on this scale here. ${who} read ${a('the wrong scale')}.${verdict(I, false)}` + SM.end(`${w}° is ${an(kind(w))} angle. It must be ${w < 90 ? 'less' : 'more'} than 90°.`, 'Start at <b>0</b> on the arm.'), D: PD(b, false, { rays: [0, b], cnt: w, dot: w, sec: [{ a: 0, b: w, c: 'b', t: w + '°' }] }), mo: ['cnt', 'dot'] }], 'wrong scale', eqT(`${w}° angle?`, 'No'));
    }
    /* draw an angle of a given size */
    if (want && !/triangle/.test(Q) && +want[1] <= 180 && (isPro || /draw/.test(Q)) && !/is it acute|estimate/.test(Q)) {
      const w = +want[1], cm = Q.match(/line (\d+) cm/), cm2 = Q.match(/line (\d+) cm long(?!.*\1 cm long.*\1)/) && (Q.match(/new line (\d+) cm/) || [])[1], ab = /about/.test(want[0]);
      const base = { flip: fl, vdot: 1, len: cm ? cm[1] + ' cm' : '' };
      if (w === 180) return null;
      return fan([
        { say: `Draw 1 arm${cm ? `: ${y(cm[1] + ' cm')}` : ''}. The dot is the vertex: the corner of the angle.`, D: { span: 180, rays: [0], ...base }, mo: ['ray:0'] },
        { say: `Put the center on the vertex. Put the ${y('0')} line on the arm.`, D: PD(w, fl, { ...base, cnt: 0 }), mo: ['pro'] },
        { say: `Start at 0 on the arm. Count up the ${scN(fl)} scale: ${hot(cnt(w))}. Make a mark at ${ab ? 'about ' : ''}${w}.`, D: PD(w, fl, { ...base, cnt: w, dot: w }), mo: ['cnt', 'dot'] },
        { say: `Take the protractor off. Join the vertex and the mark${cm2 ? `: ${y(cm2 + ' cm')}` : ''}. The angle is ${/which tool/.test(Q) ? w + '°' : a(w + '°')}.${/which tool/.test(Q) ? ` We use ${a('a protractor')}. Circle b).` : ''}` + SM.end(w === 90 ? 'It is a right angle. It fits a square corner.' : `It is ${an(kind(w))} angle: ${w < 90 ? 'less' : 'more'} than 90°.`, `Start at <b>0</b>. Count to <b>${w}</b>.`), D: { span: 180, ...base, len2: cm2 ? cm2 + ' cm' : '', rays: [0, w], dot: w, sec: [{ a: 0, b: w, c: 'b', t: w + '°' }] }, mo: ['ray:1', 'sec:0'] }], 'draw', /which tool/.test(Q) ? eqT('The tool', 'a protractor') : d0 => `<span class="eq-op">Draw</span>${TK.EQ.g(w + '°')}`);
    }
    /* measure with a protractor */
    if ((/measure (the|an) angle|read the (angle|protractor)|measures? an acute|measure it|the angle is °/.test(Q) || isPro && cl.length === 1 && /this angle|the angle is|it is/.test(said)) && d < 180 && !/triangle|pie|sector/.test(Q) && has(d)) {
      const wr = cl.length ? cl[0] : 0, ok = wr === d; if (wr && !ok && wr !== 180 - d) return null;
      const near = /nearest 5/.test(Q), v = wr ? verdict(I, ok) : '';
      return fan([
        { say: `Put the center on the vertex. Put the ${y('0')} line on this arm.`, D: PD(d, fl, { rays: [0, d], pro: { sc: '' } }), mo: ['pro'] },
        { say: `Which scale has 0 on this arm? The ${y(scN(fl))} numbers. Use only these.`, D: PD(d, fl, { rays: [0, d], cnt: 0 }), mo: ['cnt'] },
        { say: `Count up from 0 to the other arm: ${hot(cnt(d))}.`, D: PD(d, fl, { rays: [0, d], cnt: d, sec: [{ a: 0, b: d, c: 'o', t: '?' }] }), mo: ['cnt'] },
        { say: `The angle is ${a(d + '°')}${near ? ', to the nearest 5°' : ''}.${wr && !ok ? ` ${I.claim ? I.claim.who : (I.text.match(/([A-Z][a-z]+) says/) || ['', 'The other answer'])[1]} read the wrong scale.` : ''}${v}` + SM.end(d === 90 ? 'It fits a square corner, so it is 90°.' : `It is ${an(kind(d))} angle, so it is ${d < 90 ? 'less' : 'more'} than 90°.`, `The angle is <b>${d}</b> degrees.`), D: PD(d, fl, { rays: [0, d], cnt: d, sec: [{ a: 0, b: d, c: 'b', t: d + '°' }] }), mo: ['lab:0'] }], 'measure', eqT('The angle', d + '°'));
    }
    { const m2 = Q.match(/2 angles marked ([a-z]) add to (\d+)°/); if (m2) {
      const S0 = +m2[2], h = S0 / 2, f = 180 - h, n = m2[1], z = n === 'a' ? 'b' : 'a'; if (h % 1 || !has(h) || !has(f)) return null;
      const C = (t0, t1, c0) => ({ cross: h, sec: [{ c: c0 || 'y', t: t0 }, { c: t1 === z ? 'w' : 'b', t: t1 }, { c: c0 || 'y', t: t0 }, { c: 'w', t: '' }] });
      return fan([{ say: `The 2 angles ${y(n)} face each other. They are equal.`, D: C(n, z), mo: ['rays', 'sec:0', 'sec:2'] }, { say: `Together they are ${y(S0 + '°')}. ${S0} ÷ 2 = ${o(h + '°')}. So ${n} = ${h}°.`, D: C(dg(h), z, 'o'), mo: ['lab:0', 'lab:2'] }, { say: `${n} and ${z} make a straight line: 180 − ${h} = ${f}. So ${a(`${n} = ${h}°, ${z} = ${f}°`)}.` + SM.end('Vertical angles are equal.', 'Facing: equal. Next to: add to <b>180</b>.'), D: C(dg(h), dg(f), 'o'), mo: ['sec:1'] }], 'crossing lines', eqT(`${n}, ${z}`, `${h}°, ${f}°`));
    } }
    /* crossing lines */
    if (/vertically opposite|vertical|opposite angles|(angle|is) opposite \d/.test(title + Q) && !/triangle|parallelogram|quadrilateral/.test(Q + (/(angle|is) opposite \d/.test(Q) ? '' : title)) || /^\D*\d+°[a-z]{2,3}\s*$/.test(L) && /find [a-z](,| and)/.test(Q)) {
      const k = K0[0]; if (k && (K0.length === 1 || /opposite \d+°/.test(Q)) && !/straight line/.test(Q)) {
        const nm = (L.match(/°\s*([a-z]{2,3})\s*$/) || ['', ''])[1].split(''), f = 180 - k, one = !nm.length, X = [k, f, k, f], ask = one ? [2] : nm.map((_, i) => i + 1).filter(i => new RegExp(`\\b${nm[i - 1]}\\b`).test(Q.split('find')[1] || ''));
        if (!ask.length || ask.some(i => !has(X[i]))) return null;
        const lb = i => one ? '?' : nm[i - 1] || '', C = vis => ({ cross: k, sec: X.map((v, i) => ({ c: !i ? 'y' : vis.includes(i) ? (i === 2 ? 'g' : 'o') : 'w', t: !i ? dg(k) : vis.includes(i) ? dg(v) : lb(i) })) }), S = [{ say: `2 lines cross. We know ${y(dg(k))}.`, D: C([]), mo: ['rays', 'sec:0'] }];
        const sh = [], nx = [1, 3].filter(i => ask.includes(i));
        if (nx.length) { S.push({ say: `${lb(1) || lb(3)} and ${k}° make a straight line. 180 − ${k} = ${ask.length === 1 ? a(dg(f)) : o(dg(f))}.`, D: C([ask.includes(1) ? 1 : 3]), mo: ['sec:' + (ask.includes(1) ? 1 : 3)] }); sh.push(ask.includes(1) ? 1 : 3); }
        if (ask.includes(2)) { sh.push(2); S.push({ say: `${one ? 'The angle across' : lb(2)} faces ${k}°. Angles that face each other are equal: ${one ? '' : lb(2) + ' = '}${g(dg(k))}.`, D: C(sh.slice()), mo: ['sec:2'] }); }
        if (nx.length > 1) { sh.push(3); S.push({ say: `${lb(3)} faces ${lb(1)}. They are equal: ${lb(3)} = ${o(dg(f))}.`, D: C(sh.slice()), mo: ['sec:3'] }); }
        const res = one ? dg(k) : ask.map(i => `${lb(i)} = ${X[i]}°`).join(', '), rs2 = ask.map(i => X[i] + '°').join(', ');
        S.push({ say: `${one ? 'The angle is ' : ''}${a(res)}.` + SM.end('Vertical angles are equal.', one ? `It is also <b>${k}</b> degrees.` : 'Facing: equal. Next to: add to <b>180</b>.'), D: { ...C(sh), ans: 1 }, mo: ['light'] });
        return fan(S, 'crossing lines', eqT(one ? 'Opposite angle' : ask.map(lb).join(', '), one ? res : rs2));
      }
    }
    /* a triangle with an outside angle: 2 facts */
    if (/missing angles/.test(title) && /[a-z]/.test(L)) {
      const m = L.match(/(?:(\d+)°)?\s*(bc|ba)(\d+)°/); if (m) {
        const ext = +m[3], cr = m[2] === 'ba', v1 = cr ? ext : 180 - ext, k = m[1] ? +m[1] : 90, v2 = 180 - v1 - k, n1 = cr ? 'a' : 'b', n2 = cr ? 'b' : 'c', only1 = !/find c|then find b|c = °/.test(Q) || /which fact|says: “b/.test(Q);
        const T = o1 => ({ tri: [k, v1, v2], ext: cr ? 'x' : 'l', el: dg(ext), tl: [dg(k), n1, n2], tc: ['y', 'w', 'w'], ...o1 });
        if (cr && !/vertical|opposite/.test(I.answer + H) || !has(v1) || !only1 && !has(v2)) return null;
        let ver = ''; if (cl.length || /says/.test(Q)) { if (/says: “b/.test(Q)) return null; ver = verdict(I, cl[0] === v2); }
        const S = [{ say: `Look at ${n1} first. It is ${cr ? 'across from' : 'next to'} ${y(dg(ext))}.`, D: T({}), mo: ['shape'] },
          { say: cr ? `${n1} faces ${ext}°. Vertical angles are equal: ${n1} = ${only1 ? a(dg(v1)) : o(dg(v1))}.` : `They make a straight line. 180 − ${ext} = ${only1 ? a(dg(v1)) : o(dg(v1))}. So ${n1} = ${v1}°.`, D: T({ tl: [dg(k), dg(v1), n2], tc: ['y', only1 ? 'b' : 'o', 'w'] }), mo: ['tri:1'] }];
        if (only1) S[1].say = `Use this fact: angles on a straight line add to 180°. 180 − ${ext} = ${a(dg(v1))}.${/which fact/.test(Q) ? ` ${a('Circle a).')}` : /says/.test(Q) ? ` The number is right. The reason is wrong. ${a('False')}.` : ''}` + SM.end(`${ext} + ${v1} = 180.`, `Next to each other: add to <b>180</b>.`);
        else S.push({ say: `Now the triangle. Its 3 angles add to 180°. We know ${k}° and ${v1}°: ${k} + ${v1} = ${g(k + v1 + '°')}.`, D: T({ tl: [dg(k), dg(v1), n2], tc: ['g', 'g', 'w'] }), mo: ['tri:0', 'tri:1'] },
          { say: `180 − ${k + v1} = ${v2}. So ${n1} = ${a(dg(v1))} and ${n2} = ${a(dg(v2))}.${ver}` + SM.end(`${k} + ${v1} + ${v2} = 180.`, `The 3 angles make <b>180</b> degrees.`), D: T({ tl: [dg(k), dg(v1), dg(v2)], tc: ['g', 'g', 'b'] }), mo: ['tri:2'] });
        return fan(S, 'triangle, 2 facts', eqT(only1 ? n1 : `${n1}, ${n2}`, only1 ? dg(v1) : `${v1}°, ${v2}°`));
      }
    }
    /* a triangle: 2 angles known */
    if (/triangle/.test(Q) && !/regular|equilateral|obtuse angles|how many|pentagon|draw first/.test(Q)) {
      const u = all.filter(x => x < 180), iso = /both base angles/.test(Q); let A1 = u[0], B1 = iso ? u[0] : u[1]; const bcm = (Q.match(/(\d+) cm/) || [])[1];
      if (A1 && B1) {
        const C1 = 180 - A1 - B1, sum = A1 + B1;
        if (C1 <= 0) { if (I.tf !== false) return null;
          return fan([{ say: `The first angle is ${o(dg(A1))}.`, D: { span: 180, rays: [0, A1], sec: [{ a: 0, b: A1, c: 'o', t: dg(A1) }] }, mo: ['ray:1', 'sec:0'] },
            { say: `Add ${g(dg(B1))}: ${A1} + ${B1} = ${sum}°.`, D: { span: 360, rays: [0, A1, sum], sec: [{ a: 0, b: A1, c: 'o', t: dg(A1) }, { a: A1, b: sum, c: 'g', t: dg(B1) }] }, mo: ['sec:1'] },
            { say: `A triangle's 3 angles make a straight line: 180°. ${sum}° is too big. ${a('False')}.` + SM.end(`${sum} is more than 180, and there is no room for angle 3.`, '3 angles make <b>180</b> degrees.'), D: { span: 360, rays: [0, A1, sum], dash: 180, sec: [{ a: 0, b: A1, c: 'o', t: dg(A1) }, { a: A1, b: sum, c: 'g', t: dg(B1) }] }, mo: ['dash'] }], 'triangle', eqT(`${A1} + ${B1}`, sum + '°'));
        }
        const drawIt = /\bdraw|accurate/.test(Q), third = !drawIt || /3rd angle|top angle/.test(Q);
        if (third && !has(C1) && !(C1 === d)) return null; if (!third && !/base/.test(Q)) return null;
        const base = { tri: [A1, B1, C1], tl: [dg(A1), dg(B1), '?'], tc: ['o', 'g', 'w'], bl: bcm ? bcm + ' cm' : '' }, W0 = /triangle's|3rd angle: (\d+)/.test(Q);
        const S = drawIt && !W0 ? [{ say: `Draw the base${bcm ? `: ${y(bcm + ' cm')}` : ''}.`, D: { ...base, part: 1 }, mo: ['shape'] },
          { say: `Measure ${o(dg(A1))} at one end and ${g(dg(B1))} at the other end. Draw the arms.`, D: { ...base, part: 2 }, mo: ['tri:0', 'tri:1', 'arms'] }] : [{ say: `We know 2 angles: ${o(dg(A1))} and ${g(dg(B1))}.`, D: base, mo: ['shape', 'tri:0', 'tri:1'] }];
        if (!third) { S.push({ say: `The arms meet at the ${a('3rd corner')}.` + SM.end(`Check it: 180 − ${A1} − ${B1} = ${C1}°.`, 'Base first. Then the <b>2 angles</b>.'), D: { ...base, tl: [dg(A1), dg(B1), dg(C1)], tc: ['o', 'g', 'b'] }, mo: ['tri:2'] }); return fan(S, 'draw a triangle', d0 => `<span class="eq-op">Draw the triangle</span>`); }
        const ln = { span: 180, rays: [0, A1, sum, 180], sec: [{ a: 0, b: A1, c: 'o', t: dg(A1) }, { a: A1, b: sum, c: 'g', t: dg(B1) }, { a: sum, b: 180, c: 'w', t: '?' }], whole: [0, 180, '180°'] };
        S.push({ say: 'Put the 3 corners together. They make a straight line: 180°.', D: ln, mo: ['sec:0', 'sec:1', 'sec:2', 'whole'] },
          { say: `Add the 2 we know: ${o(A1)} + ${g(B1)} = ${sum}.`, D: ln, mo: ['light:0', 'light:1'] },
          { say: `180 − ${sum} = ${a(dg(C1))}.${W0 && !/says/.test(Q) ? ` The 3rd angle must be ${C1}°.` : ''}` + SM.end(`${A1} + ${B1} + ${C1} = 180.`, `The 3rd angle is <b>${C1}</b> degrees.`), D: { ...ln, sec: ln.sec.slice(0, 2).concat({ a: sum, b: 180, c: 'b', t: dg(C1) }) }, mo: ['lab:2'] });
        return fan(S, 'triangle', eqT(`180 − ${A1} − ${B1}`, dg(C1)));
      }
    }
    /* a pie chart */
    if (/pie|sector/.test(Q)) {
      const its = [...I.text.matchAll(/([a-z]+) (\d+)°/g)].map(m => [m[1], +m[2]]), sum = its.reduce((t, x) => t + x[1], 0);
      if (its.length > 1 && its.length < 5 && sum === 360) {
        let at = 0; const sec = its.map((x, i) => ({ a: at, b: (at += x[1]), c: CS[i], t: x[0] + ' ' + x[1] + '°' })), rs = n => [0].concat(sec.slice(0, n).map(x => x.b % 360)).filter((x, i, l) => l.indexOf(x) === i);
        return fan(sec.map((x, i) => ({ say: i === sec.length - 1 ? `The part that is left is ${its[i][0]}: ${a(its[i][1] + '°')}.` + SM.end(its.map(z => z[1]).join(' + ') + ' = 360.', 'All the parts make <b>360</b> degrees.') : `${i ? `Start where ${its[i - 1][0]} ends` : 'Start at the first line'}. Measure ${cg[x.c](x.t)}.`, D: { span: 360, pie: 1, rays: rs(i + 1), sec: sec.slice(0, i + 1) }, mo: ['sec:' + i, 'ray:last'] })), 'pie chart', () => `<span class="eq-op">Draw the pie chart</span>`);
      }
      const m = Q.match(/(\d+) out of (\d+)/), m2 = Q.match(/(\d+) people .*?(\d+) chose/), n = m ? +m[1] : m2 ? +m2[2] : 0, t = m ? +m[2] : m2 ? +m2[1] : 0;
      if (n && t && 360 % t === 0 && has(n * 360 / t)) { const e = 360 / t, r = n * e, v = cl.length ? verdict(I, cl[0] === r) : '';
        return fan([{ say: `The whole circle is ${y('360°')}. It is for ${t} people.`, D: { span: 360, pie: 1, rays: [0], sec: [], whole: [0, 360, '360°'] }, mo: ['whole'] },
          { say: `1 person: 360 ÷ ${t} = ${o(e + '°')}.`, D: { span: 360, pie: 1, rays: [0, e], sec: [{ a: 0, b: e, c: 'o', t: e + '°' }], whole: [0, 360, '360°'] }, mo: ['sec:0'] },
          { say: `${n} people: ${n} × ${e} = ${a(r + '°')}.${v}` + SM.end(`Each person gets the same angle: ${e}°.`, `The sector is <b>${r}</b> degrees.`), D: { span: 360, pie: 1, rays: [0, r], sec: [{ a: 0, b: r, c: 'b', t: r + '°' }], whole: [0, 360, '360°'] }, mo: ['sec:0', 'ray:1'] }], 'pie chart', eqT(`${n} × ${e}°`, r + '°')); }
      return null;
    }
    if (/angles in a triangle (sum|add)|triangle's angles add/.test(Q) && !K0.length && has(180)) {
      const B = { tri: [50, 60, 70], tl: ['1', '2', '3'], tc: ['o', 'g', 'p'] }, ln = { span: 180, rays: [0, 50, 110, 180], sec: [{ a: 0, b: 50, c: 'o', t: '1' }, { a: 50, b: 110, c: 'g', t: '2' }, { a: 110, b: 180, c: 'p', t: '3' }] };
      return fan([{ say: 'Take any triangle. It has 3 corners: 1, 2, 3.', D: B, mo: ['shape'] }, { say: 'Tear off the 3 corners. Put them together at 1 point.', D: ln, mo: ['sec:0', 'sec:1', 'sec:2'] }, { say: `They make a straight line: ${a('180°')}.` + SM.end('A straight line is 90 + 90 = 180 degrees.', "A triangle's angles make <b>180</b> degrees."), D: { ...ln, whole: [0, 180, '180°'] }, mo: ['whole'] }], 'triangle sum', eqT('3 angles', '180°'));
    }
    if (/triangle can have 2 obtuse/.test(Q)) return I.tf !== false ? null : fan([{ say: `An obtuse angle is more than 90°. Take ${o('100°')}.`, D: { span: 180, rays: [0, 100], sec: [{ a: 0, b: 100, c: 'o', t: '100°' }] }, mo: ['ray:1', 'sec:0'] }, { say: `Add 1 more obtuse angle: ${g('100°')}. 100 + 100 = 200°.`, D: { span: 360, rays: [0, 100, 200], sec: [{ a: 0, b: 100, c: 'o', t: '100°' }, { a: 100, b: 200, c: 'g', t: '100°' }] }, mo: ['sec:1'] }, { say: `A triangle's 3 angles make a straight line: 180°. 2 obtuse angles are more. ${a('False')}.` + SM.end('90 + 90 is 180 already. No room for angle 3.', '3 angles make <b>180</b> degrees.'), D: { span: 360, rays: [0, 100, 200], dash: 180, dl: '180°', sec: [{ a: 0, b: 100, c: 'o', t: '100°' }, { a: 100, b: 200, c: 'g', t: '100°' }] }, mo: ['dash'] }], 'triangle', eqT('2 obtuse angles', 'too big'));
    if (/360° turn is the same as a 300/.test(Q)) return fan([{ say: `Turn all the way around: ${y('360°')}. That is a full turn.`, D: { span: 360, rays: [0], sec: [], whole: [0, 360, '360°'] }, mo: ['whole'] }, { say: `Turn 300°. It stops ${o('before')} the start.`, D: { span: 360, rays: [0, 300], sec: [{ a: 0, b: 300, c: 'o', t: '300°' }], whole: [0, 360, '360°'] }, mo: ['sec:0', 'ray:1'] }, { say: `360 − 300 = ${a('60°')} is left. The turns are not the same.${verdict(I, false)}` + SM.end('A full turn is 360 degrees.', '<b>300</b> degrees is not a full turn.'), D: { span: 360, rays: [0, 300], sec: [{ a: 0, b: 300, c: 'o', t: '300°' }, { a: 300, b: 360, c: 'b', t: '60°' }], whole: [0, 360, '360°'] }, mo: ['sec:1'] }], 'around a point', eqT('360 − 300', '60°'));
    if (/count the rays/.test(Q) && has(3)) { const R = n => ({ span: 180, rays: [0, 40, 80].slice(0, n), sec: [], nums: n }); return fan([{ say: 'A ray starts at a point and goes on 1 way. Start at O.', D: R(0), mo: [] }, { say: `Count each ray from O: ${o('1, 2, 3')}.`, D: R(3), mo: ['rays'] }, { say: `There are ${a('3 rays')}.` + SM.end('Each ray starts at O.', '<b>3</b> rays from 1 point.'), D: { ...R(3), ans: 1 }, mo: [] }], 'count rays', eqT('Rays', 3)); }
    if (/what do you draw first/.test(Q) && all.length > 1 && /base/.test(ANS)) { const [p1, p2] = all, cmx = (Q.match(/(\d+) cm/) || [])[1], B = { tri: [p1, p2, 180 - p1 - p2], tl: [dg(p1), dg(p2), ''], tc: ['o', 'g', 'w'], bl: cmx + ' cm' }; return fan([{ say: `The angles ${o(dg(p1))} and ${g(dg(p2))} sit at the 2 ends of the base.`, D: B, mo: ['shape', 'tri:0', 'tri:1'] }, { say: `So we need the ends first. Draw ${y(cmx + ' cm')}.`, D: { ...B, part: 1 }, mo: ['shape'] }, { say: 'Now the 2 angles fit on the ends.', D: { ...B, part: 2 }, mo: ['tri:0', 'tri:1', 'arms'] }, { say: `First draw ${a('the ' + cmx + ' cm base')}. Circle b).` + SM.end('An angle needs an arm to start from.', 'First the <b>base</b>. Then the angles.'), D: B, mo: ['tri:2'] }], 'draw a triangle', eqT('First', 'the base')); }
    if (/1 horizontal line and 1 vertical/.test(Q)) return fan([{ say: `Draw a line straight across: ${o('horizontal')}.`, D: { span: 360, lines: 1 }, mo: ['ray:0'] }, { say: `Draw a line straight up and down: ${a('vertical')}.` + SM.end('They meet at a square corner.', '<b>Horizontal</b>: across. <b>Vertical</b>: up and down.'), D: { span: 360, lines: 2, cor: 0 }, mo: ['ray:1'] }], 'lines', () => '<span class="eq-op">Across, then up and down</span>');
    /* 1 part of a known whole: the 2 numbers are in the question, or the line halves a right angle */
    {
      const rest = (T, k, nm, more, why) => { const x = T - k, m = [{ a: 0, b: k, c: 'o', t: dg(k) }], B = { span: T, whole: [0, T, dg(T)], rays: [0, k, T] };
        return fan([{ say: `The whole angle is ${y(dg(T))}: ${T === 90 ? 'a right angle' : 'a straight line'}.`, D: { ...B, rays: [0, T], sec: [] }, mo: ['rays', 'whole'] }, { say: `We know ${o(dg(k))}. Find the other part.`, D: { ...B, sec: m.concat({ a: k, b: T, c: 'w', t: nm || '?' }) }, mo: ['sec:0', 'ray:1'] },
          { say: `Take the known part away: ${T} − ${k} = ${a(dg(x))}.${more || ''}` + SM.end(why || `${k} + ${x} = ${T}.`, `Whole minus known: <b>${x}</b> degrees.`), D: { ...B, sec: m.concat({ a: k, b: T, c: 'b', t: dg(x) }) }, mo: ['sec:1'] }], T === 90 ? 'right angle' : 'straight line', eqT(`${T}° − ${k}°`, dg(x))); };
      let m = Q.match(/^angles on a straight line: (\d+)° and \?/); if (m && has(180 - m[1])) return rest(180, +m[1]);
      if (cl.length === 1 && (m = Q.match(/\b(90|180) [−-] (\d+)(?: =|\s*$)/)) && K0.includes(+m[2]) && has(m[1] - m[2]) && cl[0] !== m[1] - m[2] && /^(no|false)/.test(ANS)) return rest(+m[1], +m[2], '', ` It is not ${cl[0]}°.${verdict(I, false)}`);
      if (/missing angles/.test(title) && s.deg === 180 && s.split && K0.includes(s.split) && has(180 - s.split) && !/find [ac]\b/.test(Q) && /find b\b/.test(Q)) return rest(180, s.split, 'b', ` So b = ${180 - s.split}°.`);
      if (d === 90 && (s.split === 45 || s.pro) && has(45) && !cl.length && (/right angle in half/.test(Q) || /half/.test(H) && /circle the size/.test(Q))) { const B = { span: 90, whole: [0, 90, '90°'], rays: [0, 45, 90] }, S2 = (c, t) => [{ a: 0, b: 45, c, t }, { a: 45, b: 90, c, t }];
        return fan([{ say: `The whole corner is ${y('90°')}: a right angle.`, D: { ...B, rays: [0, 90], sec: [] }, mo: ['rays', 'whole'] }, { say: 'The line cuts it into 2 equal parts.', D: { ...B, sec: S2('o', '?') }, mo: ['ray:1', 'sec:0', 'sec:1'] }, { say: `90 ÷ 2 = ${a('45°')}. So a = 45°.` + SM.end('45 + 45 = 90.', 'Half of 90 is <b>45</b>.'), D: { ...B, sec: S2('b', '45°') }, mo: ['lab:*'] }], 'equal parts', eqT('90° ÷ 2', '45°')); }
      /* which sets of angles go around a point: add each set */
      if (/circle all the sets of angles/.test(Q)) {
        const sets = []; let cur = []; for (const z of I.text.split(/a point\. ?/i).pop().matchAll(/(\d+)°(,)?/g)) { cur.push(+z[1]); if (!z[2]) { sets.push(cur); cur = []; } }
        const sum = l => l.reduce((t, z) => t + z, 0), good = sets.filter(l => sum(l) === 360), bad = sets.filter(l => sum(l) !== 360), nm = l => l.map(dg).join(', '); if (good.length < 2 || !bad.length || sets.length > 5 || !good.every(l => has(l[0]))) return null;
        const P1 = l => { let at = 0; const sec = l.map((k, i) => ({ a: at, b: (at += k), c: 'ogp'[i], t: dg(k) })); return { span: 360, rays: [0].concat(sec.map(x => x.b)).filter(x => x < 360), sec, whole: null }; }, add = l => `${l.join(' + ')} = ${sum(l)}`;
        return fan([{ say: `All the way around a point is ${y('360°')}. Add each set.`, D: { span: 360, rays: [0], sec: [], whole: [0, 360, '360°'] }, mo: ['whole'] }, { say: `${add(good[0])}. It goes all the way around.`, D: { ...P1(good[0]), whole: [0, 360, '360°'] }, mo: ['sec:0', 'sec:1', 'sec:2'] }, { say: `${add(bad[0])}. There is a gap. It does not fit.`, D: P1(bad[0]), mo: ['sec:0', 'sec:1', 'sec:2'] },
          { say: `${good.slice(1).map(add).join('. ')}. ${good.length > 2 ? 'They fit' : 'It fits'} too. Circle ${good.map(l => a(nm(l))).join(' and ')}.` + SM.end('The angles around a point make a full turn.', 'Around a point: <b>360</b> degrees.'), D: { ...P1(good[good.length - 1]), whole: [0, 360, '360°'] }, mo: ['sec:0', 'sec:1', 'sec:2', 'whole'] }], 'around a point', eqT('Each set', '360°'));
      }
    }
    /* sums: the whole, the known parts, what is left */
    const sm = sumPlan(s, I, { Q, title, L, K0, H, has, cg, fan, dg, cl, verdict, d }); if (sm) return sm;
    /* estimate */
    if (/estimate|about/.test(Q + (title.includes('estimate') ? ' estimate' : '')) && !/draw|circle all|acute, obtuse/.test(Q) && d <= 360 && (has(d) || I.tf === false)) return estPlan(d, I, { Q, cg, fan, dg, cl });
    /* names */
    return namePlan(s, I, { Q, title, L, all, cg, fan, dg, d, H, ANS, has });
  }

  function sumPlan(s, I, X) {
    const { Q, title, L, K0, H, has, cg, fan, dg, cl, d } = X, { y, o, g, a } = SM;
    if (/this angle is about|triangle|acute|obtuse|estimate|perpendicular|how many|count|draw|circle the fact|the fact you use|circle all|regular|sets of/.test(Q.replace(/equilateral triangles?/g, '')) && !/fact you use/.test(Q)) return null;
    const un = (Q.match(/find (?:angle |the size of angle )?([a-z])\b(?! )?/) || Q.match(/size of angle ([a-z])\b/) || Q.match(/angle ([a-z]) is/) || [])[1] || (/marked c/.test(Q) ? 'c' : /[^a-z]a\d+°|\d°a\b/.test(L) ? 'a' : /\bb\b/.test(L.replace(/find.*/i, '')) ? 'b' : (L.match(/([a-z])\s*$/) || [])[1]) || '?';
    const nm = un === '?' ? 'The missing angle' : un, sy = un;
    const wh = Q.match(/whole angle is (\d+)°/), addW = /find the whole|total turn|in all/.test(Q);
    const tw = T => T === 180 ? 'a straight line' : T === 90 ? 'a right angle' : T === 360 ? 'a full turn' : 'the whole angle';
    const mk = (T, ks) => { let at = 0; const sec = ks.map((k, i) => ({ a: at, b: (at += k), c: CS[i], t: dg(k), sq: k === 90 })); return { sec, at, D: (n, last) => { const S = sec.slice(0, n).concat(last || []); return { span: T, rays: [0].concat(sec.map(x => x.b), T < 360 ? [T] : []).filter((x, i, l) => x < 360 && l.indexOf(x) === i), sec: S, whole: [0, T, dg(T)] }; } }; };
    // 2 or 3 parts to add
    const meet = /a square and 2 equilateral triangles meet at a point/.test(Q);
    if (addW || !meet && /2 equilateral triangles|3 equilateral triangles/.test(Q)) {
      const ks = /equilateral/.test(Q) ? [60, 60] : (/turns? (\d+)°/.test(Q) ? K0.slice(0, 2) : K0), sum = ks.reduce((x, z) => x + z, 0); if (ks.length < 2 || ks.length > 3 || !has(sum)) return null;
      let at = 0; const sec = ks.map((k, i) => ({ a: at, b: (at += k), c: CS[i], t: dg(k) })), D = n => ({ span: sum, rays: [0].concat(sec.slice(0, n).map(x => x.b)), sec: sec.slice(0, n) });
      return fan(sec.map((x, i) => ({ say: i ? `Put the next part on: ${cg[x.c](x.t)}. It starts where the last one ends.` : `Start with the first part: ${o(x.t)}.${/equilateral/.test(Q) ? ' Each corner of an equilateral triangle is 60°.' : ''}`, D: D(i + 1), mo: ['ray:' + (i + 1), 'sec:' + i] })).concat({ say: `Add the parts: ${ks.join(' + ')} = ${a(dg(sum))}.` + SM.end('The parts do not overlap. They make the whole.', `The whole angle is <b>${sum}</b> degrees.`), D: { ...D(ks.length), whole: [0, sum, dg(sum)] }, mo: ['whole'] }), 'add parts', eqT(ks.join(' + '), dg(sum)));
    }
    // equal parts
    const line = /straight line/.test(Q + title), pt = /around a point/.test(title + Q), eq = Q.match(/the (\d) angles are equal/), times = Q.match(/(?:is|are) (\d) times/), half = /in half/.test(Q) || /diagonal/.test(H + SM.lower(I.answer)) || /^(?:.*\s)?90 ÷ 2/.test(Q);
    if (eq || times || half) {
      const T = half ? 90 : pt && !line ? 360 : 180, n = half ? 2 : eq ? +eq[1] : +times[1] + 1, v = T / n; if (v % 1 || !has(v)) return null;
      const sec = (c, t) => Array.from({ length: n }, (_, i) => ({ a: i * v, b: i * v + v, c: times ? (i ? 'g' : 'o') : c, t })), rays = Array.from({ length: n + 1 }, (_, i) => i * v).filter(x => x < 360), B = { span: T, whole: [0, T, dg(T)], rays };
      const big = v * (n - 1), ab = times && Q.match(/\b([a-z]) is \d times ([a-z])\b/), okc = cl.length ? verdict(I, cl[0] === v) : '';
      return fan([{ say: `The whole is ${y(dg(T))}: ${tw(T)}.`, D: { ...B, rays: T < 360 ? [0, T] : [0], sec: [] }, mo: ['whole'] },
        { say: times ? `One angle is ${o('1 part')}. The other is ${g(times[1] + ' parts')}. That is ${n} equal parts.` : half ? 'The line cuts it into 2 equal parts.' : `The ${n} angles are equal: ${n} equal parts.`, D: { ...B, sec: sec('o', times ? '' : '?') }, mo: ['sec:0', 'sec:*'] },
        { say: `${T} ÷ ${n} = ${times ? o(dg(v)) : a(dg(v))}.${times ? ` And ${times[1]} × ${v} = ${g(dg(big))}. The angles are ${a(ab ? `${ab[2]} = ${v}°, ${ab[1]} = ${big}°` : `${v}° and ${big}°`)}.` : ''}${okc}` + SM.end(times ? `${v} + ${big} = ${T}.` : `${n} × ${v} = ${T}.`, times ? `1 part is <b>${v}</b> degrees.` : `Each part is <b>${v}</b> degrees.`), D: { ...B, sec: sec('b', dg(v)) }, mo: ['lab:*'] }], 'equal parts', eqT(`${T} ÷ ${n}`, dg(v)));
    }
    // two equal angles after a known one
    if (/2 angles marked c are equal/.test(Q) && K0[0]) { const k = K0[0], r = 360 - k, v = r / 2; if (!has(v)) return null; const m = mk(360, [k]), rays = [0, k, k + v];
      return fan([{ say: `All the way around is ${y('360°')}.`, D: m.D(0), mo: ['whole'] }, { say: `We know ${o(dg(k))}. 360 − ${k} = ${r}° is left.`, D: m.D(1), mo: ['sec:0'] },
        { say: `2 equal angles share ${r}°. ${r} ÷ 2 = ${a(dg(v))}.` + SM.end(`${k} + ${v} + ${v} = 360.`, `Each angle is <b>${v}</b> degrees.`), D: { ...m.D(1, [{ a: k, b: k + v, c: 'b', t: dg(v) }, { a: k + v, b: 360, c: 'b', t: dg(v) }]), rays }, mo: ['sec:1', 'sec:2'] }], 'around a point', eqT(`(360 − ${k}) ÷ 2`, dg(v))); }
    // reflex from the small angle; 360 = the 4 corners of a quadrilateral
    const refl = Q.match(/small angle is (\d+)°/), quad = /parallelogram|quadrilateral/.test(Q + title) && !/vertical|(angle|is) opposite \d/.test(Q);
    const one1 = Q.match(/one (?:part )?is (\d+)°/) || Q.match(/^(\d+)° and [a-z] are on/);
    let ks = meet ? [90, 60, 60] : /circle the fact you use/.test(Q) ? K0.slice(0, 1) : one1 ? [+one1[1]] : refl ? [+refl[1]] : K0.slice(), T = 0;
    if (meet) T = 360;
    else if (wh) { T = +wh[1]; ks = ks.filter(x => x !== T); }
    else if (refl || quad) T = 360;
    else if (/missing angle/.test(Q) && /^\D*\d+°\s*\?/.test(L) && ks.length > 1 || /^\D*(\d+°)?\s*\?.*\d+°[\s−=]*$/.test(L) && ks.length > 1 && /missing/.test(Q)) T = ks.pop();
    else if (/right angle is split|the right angle is 90/.test(Q)) T = 90;
    else { const m = I.text.match(/(\d+)°? [+−] °? ?=? ?(?:= )?(\d+)?°?/); const eqm = Q.match(/(\d+)° \+ ° = (\d+)°/), sb = Q.match(/^\W*(180|90|360)°? ?[−-] ?(\d+)°? ?=/); if (eqm) { T = +eqm[2]; ks = [+eqm[1]]; } else if (sb) { T = +sb[1]; ks = [+sb[2]]; } void m; }
    if (quad && /exactly 3 right/.test(Q)) ks = [90, 90, 90];
    { const z = Q.match(/^\W*180° [−-] (\d+)° [−-] (\d+)° =/); if (z) { T = 180; ks = [+z[1], +z[2]]; } }
    if (/are on a straight line/.test(Q) && !T) T = 180;
    if (!ks.length || ks.length > 4) return null;
    let sum = ks.reduce((x, z) => x + z, 0);
    if (!T) {
      const c = line && !/right angle/.test(Q) ? [180] : pt ? [360] : [90, 180, 360];
      T = c.find(t => t > sum && has(t - sum)) || 0;
      if (!T) { T = c.find(t => t > sum + 90 && has(t - sum - 90)) || 0; if (T) { ks = [90].concat(ks); sum += 90; } }
      if (!T) return null;
    }
    const x = T - sum; if (x <= 0 || !has(x) && x !== d - s.split && x !== s.split) return null;
    if (/not next to|not at the same point/.test(SM.lower(I.answer))) return null;
    let v = ''; if (/says/.test(Q)) { const c = Q.match(/is (?:[a-z] is )?(\d+)°/) || Q.match(/= (\d+)°\.?["”]?/); const cv = quad ? null : (cl[cl.length - 1] || (c && +c[1])); if (quad) v = verdict(I, false); else { if (!cv) return null; v = verdict(I, cv === x) || (cv !== x ? ` Not ${cv}°.` : ''); } }
    const m = mk(T, ks), q90 = ks[0] === 90 && !K0.includes(90), S = [{ say: refl ? `The small angle and the reflex angle make a full turn: ${y('360°')}.` : quad ? `The 4 angles of a quadrilateral add to ${y('360°')}. They fit around a point.` : `The whole angle is ${y(dg(T))}${[90, 180, 360].includes(T) ? ': ' + tw(T) : ''}.`, D: m.D(0), mo: ['rays', 'whole'] }];
    const lst = ks.map((k, i) => cg[CS[i]](dg(k)));
    S.push({ say: `We know ${lst.length > 2 ? lst.slice(0, -1).join(', ') + ' and ' + lst[lst.length - 1] : lst.join(' and ')}.${q90 ? ' The small square means 90°.' : ''}${ks.length > 1 ? ` ${ks.join(' + ')} = ${sum}.` : ''}`, D: m.D(ks.length, [{ a: m.at, b: T, c: 'w', t: sy }]), mo: ks.map((_, i) => 'sec:' + i) });
    const fact = /circle the fact|fact you use/.test(Q);
    S.push({ say: `Take the known part away: ${T} − ${sum} = ${a(dg(x))}.${un !== '?' && x !== 0 ? ` So ${un} = ${x}°.` : ''}${quad && /exactly 3/.test(Q) ? ' That is right angle number 4.' : ''}${v}${fact ? ` The fact is ${a(dg(T))}.` : ''}` + SM.end(`${ks.join(' + ')} + ${x} = ${T}.`, `Whole minus known: <b>${x}</b> degrees.`), D: m.D(ks.length, [{ a: m.at, b: T, c: 'b', t: dg(x) }]), mo: ['sec:' + ks.length] });
    void nm; void H;
    return fan(S, T === 360 ? (quad ? 'quadrilateral' : 'around a point') : T === 180 ? 'straight line' : T === 90 ? 'right angle' : 'whole angle', eqT(`${T}° − ${sum}°`, dg(x)));
  }

  function estPlan(d, I, X) {
    const { Q, fan, dg, cl } = X, { y, o, g, a } = SM, opt = I.opts.map(z => TK.numsIn(z.t)[0]).filter(z => z), span = d > 180 ? 360 : 180;
    const lo = d < 90 ? 0 : d < 180 ? 90 : d < 270 ? 180 : 270, hi = lo + 90, mid = lo + 45, R = [0, d], same = d === mid;
    if (d % 90 === 0) return null;
    let v = ''; if (I.claim || /says/.test(Q)) { if (!cl.length) return null; v = verdict(I, Math.abs(cl[0] - d) <= 10) || ` It is not about ${cl[0]}°.`; }
    const w1 = d < 90 ? 'smaller than a square corner. It is less than 90°' : d < 180 ? 'wider than a square corner. It is more than 90°' : 'more than a straight line. It is more than 180°';
    const near = Math.abs(d - mid) <= 12, where = same ? 'The arm is on this line.' : d < mid ? `The arm is ${near ? 'a little ' : ''}before this line: between ${lo}° and ${mid}°.` : `The arm is ${near ? 'a little ' : ''}past this line: between ${mid}° and ${hi}°.`;
    const sec = c => [{ a: 0, b: d, c, t: c === 'b' ? dg(d) : '?' }];
    return fan([{ say: `Look at the angle. It is ${w1}.`, D: { span, rays: R, cor: d < 180, dash: d > 180 ? 180 : null, dl: d > 180 ? '180°' : '', sec: sec('o') }, mo: [d > 180 ? 'dash' : 'cor'] },
      { say: `Think of the middle: halfway from ${lo}° to ${hi}° is ${y(dg(mid))}. ${where}`, D: { span, rays: R, dash: mid, dl: dg(mid), lims: [lo, hi].filter(z => z), sec: sec('o') }, mo: ['dash'] },
      { say: `${opt.length ? `Only 1 answer fits: ${a(dg(d))}.` : `It is about ${a(dg(d))}.`}${v}` + SM.end(`It is ${an(kind(d))} angle, between ${lo}° and ${hi}°.`, `It is about <b>${d}</b> degrees.`), D: { span, rays: R, lims: [lo, hi].filter(z => z), sec: sec('b') }, mo: ['lab:0'] }], 'estimate', eqT('About', dg(d)));
  }

  function namePlan(s, I, X) {
    const { Q, title, L, all, fan, dg, d, H, ANS, has } = X, { y, o, g, a } = SM;
    /* perpendicular lines */
    if (/perpendicular/.test(Q) && d === 90) {
      const gap = /do not meet/.test(Q), dr = /draw/.test(Q) && !/box/.test(Q), par = /parallel/.test(Q); if (/box|draw 2 parallel/.test(Q) || par && !/b\)? ?:? ?perp/.test(ANS) && !dr) return null;
      if (/circle the perpendicular/.test(Q) && !/^[a-f]\b/.test(ANS)) return null;
      const let1 = /circle the perpendicular/.test(Q) ? I.answer.trim()[0].toUpperCase() : '', v = gap ? verdict(I, false) : '';
      return fan([dr ? { say: 'Start with the line.', D: { span: 360, lines: 1 }, mo: ['rays'] } : { say: gap ? 'These lines stop before they meet.' : `Look at the 2 lines${let1 ? ' in ' + let1 : ''}.`, D: { span: 360, lines: gap ? 'gap' : 2 }, mo: ['rays'] },
        gap ? { say: 'Make the lines longer. Now they meet.', D: { span: 360, lines: 2 }, mo: ['ray:1'] } : null,
        { say: dr ? 'Put a square corner on the line. Draw along its side.' : 'Put a square corner where they meet. Does it fit?', D: { span: 360, lines: 2, cor: 1 }, mo: ['cor'].concat(dr ? ['ray:1'] : []) },
        { say: `It fits: 90°. The lines are ${a('perpendicular')}.${let1 ? ` Circle ${let1}.` : ''}${v}` + SM.end('Perpendicular lines meet at a right angle.', '<b>90</b> degrees: perpendicular.'), D: { span: 360, lines: 2, cor: 1, sec: [{ a: 0, b: 90, c: 'b', t: '90°', sq: 1 }] }, mo: ['sec:0'] }].filter(Boolean), 'perpendicular', eqT('The lines', 'perpendicular'));
    }
    /* a list of angles: each on a card with a square corner */
    const li = all.filter((x, i, l) => l.indexOf(x) === i && x > 0 && x < 360), tgt = Q.match(/\b(acute|obtuse|reflex)\b/), ask3 = /circle acute, (right|obtuse)|acute, obtuse or right|sort the angles|circle the name of each|is acute\. true/.test(Q);
    const gt = /greater than 90° and less than 180/.test(Q);
    if (/draw an acute angle, a right angle and an obtuse/.test(Q)) li.splice(0, 9, 45, 90, 135);
    if (gt || li.length > 1 && li.length < 5 && /which|circle the (acute|obtuse)/.test(Q) && !/says|triangle|=/.test(Q) || (ask3 || /draw an acute/.test(Q)) && li.length > 1) {
      const dr3 = /draw an acute/.test(Q), one = !ask3 && !dr3 && (gt ? 'obtuse' : tgt ? tgt[1] : ''), ns = gt ? all.filter(x => ![180].includes(x)).slice(2) : li; const V = (gt ? [...new Set(I.opts.map(z => degs(z.t)[0]).filter(Boolean))] : ns); if (V.length < 2 || V.length > 4) return null;
      const hit = one && V.filter(x => kind(x) === one); if (one && (hit.length !== 1 || !has(hit[0]))) return null; if (!one && !ask3 && !dr3) return null;
      if (!one && ANS && !/true/.test(ANS) && !V.every(x => new RegExp(kind(x)).test(ANS))) return null;
      const order = ['acute', 'right', 'obtuse', 'reflex'].filter(k => V.some(x => kind(x) === k)), ord = one ? order.filter(k => k !== one).concat(one) : order, C = n => ({ cards: V.map(x => ({ d: x, n: ord.slice(0, n).includes(kind(x)) ? kind(x) : '', on: one && n >= ord.length && kind(x) === one })) });
      const W = { acute: 'less than 90°', right: 'exactly 90°', obtuse: 'more than 90°, less than 180°', reflex: 'more than 180°' };
      const tf = /true false/.test(Q) ? [...I.text.matchAll(/(\d+)° is (acute|less than 90°|a right angle|obtuse|greater than 90°)\. True/g)].map(m => { const k = kind(+m[1]); return /acute|less/.test(m[2]) ? k === 'acute' : /right/.test(m[2]) ? k === 'right' : k === 'obtuse'; }) : null;
      const res = one ? dg(hit[0]) : tf ? tf.map(z => z ? 'True' : 'False').join(', ') : V.map(x => kind(x)).join(', ');
      if (tf && tf.length !== V.length || tf && res.toLowerCase() !== (ANS.match(/true|false/g) || []).join(', ')) return null;
      return fan([{ say: dr3 ? `Draw 3 angles. Compare each one with a square corner: ${y('90°')}.` : `Compare each angle with a square corner: ${y('90°')}.`, D: C(0), mo: ['cards'] }].concat(ord.map((k, i) => ({ say: `${W[k][0].toUpperCase() + W[k].slice(1)}: ${one && i === ord.length - 1 ? a(k) : o(k)}. ${V.filter(x => kind(x) === k).map(dg).join(' and ')}.${i === ord.length - 1 ? `${one ? ` Circle ${a(res)}.` : tf ? ` The answers are ${a(res)}.` : ''}` + SM.end('A right angle is 90°. We compare with 90.', `${cap(k)}: <b>${W[k]}</b>.`) : ''}`, D: C(i + 1), mo: ['name:' + k] }))), 'name a list', eqT(one ? cap(one) : 'The names', res));
    }
    /* one angle and a square corner */
    if (d >= 360 || /draw 2 (?!acute|right)|rays|rhombus|pentagon|regular|sum|parallelogram|quadrilateral|vertical|(?:angle|is) opposite \d|triangle|horizontal|which tool/.test(Q)) return null;
    let D1 = d; const inT = all.filter(x => x < 360 && x !== 90 || (x === 90 && !/right angle \(90/.test(Q)));
    const isR = /is this (not )?a right angle|not a right angle|circle all the right angles|which (is the|angle is a) right angle|which angle is a quarter/.test(Q) || /is not a right angle/.test(Q);
    const bigger = /bigger than 90|(greater|bigger) than a right|greater than or|less than or greater|bigger or smaller/.test(Q), nameQ = /acute|obtuse|right obtuse|reflex|right angle/.test(Q);
    if (!isR && !bigger && !nameQ) return null;
    if (/true false|says/.test(Q) && !isR && !/smaller, it would be|angle x is acute/.test(Q)) return null;
    if (/abcd? |label each|name each/.test(Q) && /label each|name each/.test(Q)) return null;
    const deg3 = Q.match(/(\d+)° smaller, it would be a right/); if (deg3) D1 = 90 + +deg3[1];
    const k = kind(D1), known = inT.includes(D1) && !deg3 ? dg(D1) : '', mult = /circle all|which .*angle|which one|circle the obtuse angle|circle the acute angle/.test(Q), src = ANS || H, lt = mult ? (ANS ? (ANS.match(/\b[a-f]\b(?=[ (,.]|$)/g) || []) : (H.match(/circle ([a-f])\b/) || []).slice(1)).map(z => z.toUpperCase()).filter((z, i, l) => l.indexOf(z) === i && (z !== 'A' || /^\W*a\b(?! )|^a (and|\()|circle a\b/.test(ANS || H) || /^a$/.test(ANS))) : [];
    if (mult && !lt.length) return null;
    // the name asked for must be this angle's name
    if (mult) { const w = /obtuse|bigger than 90|greater than a right/.test(Q) ? 'obtuse' : /acute|less than a right|smaller than/.test(Q) ? 'acute' : 'right'; if (k !== w) return null; }
    const cmp = k === 'right' ? 'It fits' : k === 'acute' ? 'The angle is smaller than the corner' : k === 'obtuse' ? 'The angle is wider than the corner' : 'The angle goes past a straight line';
    let res = isR ? (k === 'right' ? 'a right angle' : 'not a right angle') : k + ' angle', fin = '', eq = eqT('The angle', k);
    const both = /angle x is acute and angle y is obtuse/.test(Q);
    if (mult) { fin = `This is ${a((isR ? 'a right' : an(k)) + ' angle')}. ${lt.length > 1 ? 'Check each angle the same way: ' : ''}Circle ${a(lt.join(' and '))}.`; eq = eqT(cap(isR ? 'right' : k), lt.join(', ')); }
    else if (isR) { const claimR = !/not a right/.test(Q), v = /says/.test(Q) ? verdict(I, claimR === (k === 'right')) : verdict(I, k === 'right'); fin = `It is ${a(res)}.${v && /says/.test(Q) ? (/no/i.test(v) && k === 'right' ? ` ${(I.text.match(/([A-Z][a-z]+) says/) || ['', 'The claim'])[1]} is ${a('not right')}. A turned corner still fits.` : v) : v || (/\b(yes|no)\b/.test(H) ? (k === 'right' ? ' Yes.' : ' No.') : '')}`; eq = eqT('Right angle?', k === 'right' ? 'Yes' : 'No'); }
    else if (bigger) { const w = /bigger or/.test(Q) ? ['smaller', 'bigger'] : ['less than', 'greater than'], r = D1 < 90 ? w[0] : w[1]; if (!SM.lower(I.answer || H).includes(r.split(' ')[0])) return null; fin = `${/bigger or/.test(Q) ? dg(D1) : 'It'} is ${a(r)}${/than/.test(r) ? ' a right angle' : ''}.`; eq = eqT('The angle', r); }
    else { if (!SM.agrees(I, k) && !(I.how.length && H.includes(k))) return null; fin = both ? `Both angles are ${a('obtuse')}.${verdict(I, false)}` : `It is ${a(an(k) + ' angle')}.${/^is /.test(Q.trim()) && /angle acute\?/.test(Q) ? ' Yes.' : ''}`; }
    if (k === 'straight') return null;
    const span = D1 > 180 ? 360 : D1 <= 90 ? 100 : 180, tl = lt.length ? lt[0] : '', B = { span: span === 100 ? 180 : span, rays: [0, D1], tag: tl }, sec1 = c => D1 > 90 && k === 'obtuse' ? [{ a: 0, b: 90, c: 'y', t: '90°' }, { a: 90, b: D1, c, t: '' }] : k === 'reflex' ? [{ a: 0, b: 180, c: 'y', t: '180°' }, { a: 180, b: D1, c, t: '' }] : [{ a: 0, b: D1, c, t: known || (k === 'right' ? '90°' : ''), sq: k === 'right' }];
    const S = [{ say: deg3 ? `Start with a right angle: ${y('90°')}. The angle is ${deg3[1]}° more: ${o(dg(D1))}.` : `${tl ? `Look at angle ${tl}.` : 'Look at the angle.'}${known ? ` It is ${y(known)}.` : ''} ${k === 'reflex' ? 'Trace the marked side.' : 'Is it like a square corner?'}`, D: { ...B, top: known, sec: k === 'reflex' ? [{ a: 0, b: D1, c: 'o', t: '' }] : [] }, mo: ['arm'].concat(k === 'reflex' ? ['sec:0'] : []) },
      { say: k === 'reflex' ? `Half way around is a straight line: ${y('180°')}.` : `Put a square corner on it. A right angle is ${y('90°')}.`, D: { ...B, top: known, cor: k !== 'reflex', dash: k === 'reflex' ? 180 : null, sec: k === 'reflex' ? [{ a: 0, b: 180, c: 'y', t: '180°' }] : [] }, mo: k === 'reflex' ? ['dash', 'sec:0'] : ['cor'] },
      { say: `${cmp}${k === 'right' ? ': 90°' : k === 'reflex' ? ': more than 180°' : ''}.${known && k !== 'right' ? ` ${D1} is ${D1 < 90 ? 'less' : 'more'} than ${k === 'reflex' ? 180 : 90}.` : ''}`, D: { ...B, top: known, cor: k !== 'reflex', dash: k === 'reflex' ? 180 : null, sec: sec1(k === 'acute' ? 'o' : 'g') }, mo: k === 'right' ? ['light:0'] : ['sec:' + (k === 'acute' ? 0 : 1)] },
      { say: fin + SM.end({ acute: 'Acute angles are less than 90°.', right: 'A right angle can be turned any way. The corner still fits.', obtuse: 'Obtuse angles are more than 90° and less than 180°.', reflex: 'Reflex angles are more than 180°.' }[k], { acute: 'Acute: <b>less</b> than a right angle.', right: 'It <b>fits</b>: a right angle.', obtuse: 'Obtuse: <b>more</b> than a right angle.', reflex: 'Reflex: <b>more</b> than a straight line.' }[k]), D: { ...B, top: known, sec: [{ a: 0, b: D1, c: 'b', t: known, sq: k === 'right' }], foot: isR && k !== 'right' ? 'not right' : k, footH: 1 }, mo: ['foot'] }];
    S.forEach(x => { x.D.footH = 1; });
    return fan(S, isR ? 'right angle?' : 'name', eq);
  }

  /* the step's picture */
  const tx = (x, y, t, fs, o = {}) => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${fs}" font-weight="${o.w || 800}" fill="${o.f || INK}" text-anchor="${o.an || 'middle'}" dominant-baseline="central"${o.h ? ' stroke="#fff" stroke-width="6" paint-order="stroke" stroke-linejoin="round"' : ''}${o.at || ''}>${TK.util.esc(t)}</text>`;
  // the drawing's frame: where the vertex is, how long the arms are
  function frame(D) {
    if (D.shape || D.cards || D.tri || D.cross) return { W: 640, H: D.cards ? 300 : 340, cx: 320, cy: 170, R: 170 };
    if (D.span > 180) return { W: 560, H: 392 + (D.footH ? 54 : 0), cx: 280, cy: 200, R: 172, s: 128 };
    const f = D.footH ? 54 : 0;
    return { W: 700, H: 368 + f, cx: 350, cy: 336, R: 316, s: D.pro || D.cnt != null ? 140 : 190 };
  }
  function drawDm(ctx, D) {
    if (D.turn) { const X = window.AwsajTurnsDM; return X && X.draw(ctx, D.turn); }
    const F = frame(D), { cx, cy, R } = F, sg = D.flip ? -1 : 1, pt = (a, r) => [cx + sg * r * Math.cos(a * D2R), cy - r * Math.sin(a * D2R)], ps = (a, r) => pt(a, r).map(n => n.toFixed(1)).join(' ');
    const arc = (a0, a1, r) => { const f = D.flip ? 1 : 0; if (a1 - a0 >= 359.9) return `M${ps(a0, r)} A${r} ${r} 0 1 ${f} ${ps(a0 + 180, r)} A${r} ${r} 0 1 ${f} ${ps(a0 + 359.9, r)}`; return `M${ps(a0, r)} A${r} ${r} 0 ${a1 - a0 > 180 ? 1 : 0} ${f} ${ps(a1, r)}`; };
    let g = '', top = '';
    // a sector: a fat arc, so it can sweep round when it is drawn
    const sector = (a0, a1, r, c, i, w0 = 0) => `<path data-s="${i}" d="${arc(a0, a1, (r + w0) / 2)}" fill="none" stroke="${PC[c][0]}" stroke-width="${r - w0}"/><path data-se="${i}" d="${arc(a0, a1, r)}" fill="none" stroke="${PC[c][1]}" stroke-width="4"/>`;
    const lab = (a0, a1, r, t, c, i) => { if (!t) return ''; const w = a1 - a0, long = t.length > 5, fs = long ? 25 : 36, q = long && D.pie ? r * 0.62 : w < 24 ? r + 34 : w < 50 ? r * 0.72 : r * 0.58, [x, y] = pt((a0 + a1) / 2, q); return tx(x, y, t, w < 34 && w >= 24 ? 30 : fs, { f: c === 'b' ? '#1857b8' : INK, h: 1, at: ` data-sl="${i}"` }); };
    if (D.cards) {
      const n = D.cards.length, w = F.W / n; D.cards.forEach((c, i) => { const x = w * i + w / 2, big = c.d > 180, y = big ? 150 : 206, q = Math.min(96, w * 0.41), p = (a, r) => [x + r * Math.cos(a * D2R), y - r * Math.sin(a * D2R)], P = (a, r) => p(a, r).map(z => z.toFixed(1)).join(' '), k = c.n && { acute: 'o', right: 'y', obtuse: 'g', reflex: 'p' }[c.n];
        g += `<g data-card="${i}">${c.on ? `<rect x="${x - w / 2 + 6}" y="6" width="${w - 12}" height="288" rx="16" fill="#fff" stroke="#1857b8" stroke-width="5"/>` : ''}${k ? `<path d="M${x} ${y} L${P(0, 46)} A46 46 0 ${big ? 1 : 0} 0 ${P(c.d, 46)} Z" fill="${PC[k][0]}" stroke="${PC[k][1]}" stroke-width="3"/>` : ''}<path d="M${P(90, 74)} L${x} ${y}" stroke="#7b8896" stroke-width="3" stroke-dasharray="7 6"/><path d="M${P(0, q)} L${x} ${y} L${P(c.d, q)}" fill="none" stroke="${INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>${tx(x, 40, c.d + '°', 40)}</g>`;
        if (c.n) g += `<g data-nm="${c.n}">${tx(x, 262, c.n, n > 3 ? 32 : 38, { f: c.on ? '#1857b8' : INK })}</g>`; });
    } else if (D.shape) {
      const SH = { rectangle: [[120, 60], [520, 60], [520, 280], [120, 280]], square: [[200, 50], [440, 50], [440, 290], [200, 290]], triangle: [[180, 290], [480, 290], [180, 60]], house: [[210, 300], [430, 300], [430, 150], [320, 40], [210, 150]] }[D.shape], q = 44;
      g += `<path data-shape="1" d="M${SH.map(p => p.join(' ')).join(' L')} Z" fill="#fff8e6" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/>`;
      SH.slice(0, D.n).forEach((p, i) => { const n = SH.length, u = z => { const L = Math.hypot(z[0] - p[0], z[1] - p[1]); return [(z[0] - p[0]) / L * q, (z[1] - p[1]) / L * q]; }, e = u(SH[(i + 1) % n]), f = u(SH[(i + n - 1) % n]), bx = p[0] + (p[0] < 320 ? -40 : 40), by = p[1] + (p[1] < 170 && D.shape !== 'house' ? 14 : -14);
        g += `<g data-tick="${i}"><path d="M${p[0]} ${p[1]} l${e} l${f[0]} ${f[1]} L${p[0] + f[0]} ${p[1] + f[1]} Z" fill="${PC[D.ans ? 'b' : 'o'][0]}" stroke="${PC[D.ans ? 'b' : 'o'][1]}" stroke-width="5"/>${tx(bx, by, i + 1, 38, { f: D.ans ? '#1857b8' : INK })}</g>`; });
      g += `<path d="M${SH.map(p => p.join(' ')).join(' L')} Z" fill="none" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/>`;
    } else if (D.cross) {
      const k = D.cross, B = [0, k, 180, 180 + k], q = 96; D.sec.forEach((x, i) => { const a1 = i === 3 ? 360 : B[i + 1]; g += sector(B[i], a1, q, x.c, i); const [lx, ly] = pt((B[i] + a1) / 2, a1 - B[i] < 50 ? 150 : 62); top += tx(lx, ly, x.t, 34, { f: D.ans && i ? '#1857b8' : INK, h: 1, at: ` data-sl="${i}"` }); });
      [[0, 180], [k, 180 + k]].forEach(([p, z], i) => { const r = Math.min(300, i ? 158 / Math.sin(k * D2R) : 300); g += `<line data-r="${i}" x1="${pt(p, r)[0]}" y1="${pt(p, r)[1]}" x2="${pt(z, r)[0]}" y2="${pt(z, r)[1]}" stroke="${INK}" stroke-width="7" stroke-linecap="round"/>`; });
    } else if (D.tri) {
      // [left, right, top] angles; ext: the base goes on past the right corner (l), or both sides cross there (x)
      const [a0, b0, c0] = D.tri, sn = x => Math.sin(x * D2R), hh = sn(a0) * sn(b0) / sn(c0), topX = Math.cos(a0 * D2R) * sn(b0) / sn(c0), eW = D.ext ? 130 : 0, x0 = Math.min(0, topX), x1 = Math.max(1, topX), S = Math.min((F.W - 90 - eW) / (x1 - x0), 230 / hh), ox = (F.W - eW - S * (x1 - x0)) / 2 - S * x0, oy = D.ext === 'x' ? 268 : 288, V = [[ox, oy], [ox + S, oy], [ox + S * topX, oy - S * hh]], q = Math.min(62, S * 0.3);
      const an2 = [[0, a0], [180 - b0, 180], [180 + a0, 360 - b0]], at = (p, a, r) => [p[0] + r * Math.cos(a * D2R), p[1] - r * Math.sin(a * D2R)], wd = (p, a, b, r, c, i) => { const m = at(p, a, r), z = at(p, b, r); return `<path data-t="${i}" d="M${p[0].toFixed(1)} ${p[1].toFixed(1)} L${m.map(n => n.toFixed(1)).join(' ')} A${r} ${r} 0 0 0 ${z.map(n => n.toFixed(1)).join(' ')} Z" fill="${PC[c][0]}" stroke="${PC[c][1]}" stroke-width="4"/>`; };
      const n = D.part || 9; if (n > 1) an2.forEach((w, i) => { if (n === 2 && i === 2) return; g += wd(V[i], w[0], w[1], q, D.tc[i], i); const [lx, ly] = at(V[i], (w[0] + w[1]) / 2, q + (w[1] - w[0] < 45 ? 44 : 30)); top += tx(lx, ly, D.tl[i], 32, { f: D.tc[i] === 'b' ? '#1857b8' : INK, h: 1, at: ` data-tl="${i}"` }); });
      const ln = (p, z, id) => `<line data-side="${id}" x1="${p[0].toFixed(1)}" y1="${p[1].toFixed(1)}" x2="${z[0].toFixed(1)}" y2="${z[1].toFixed(1)}" stroke="${INK}" stroke-width="7" stroke-linecap="round"/>`;
      if (D.ext) { const E = V[1]; if (D.ext === 'l') { g += wd(E, 0, 180 - b0, q, 'y', 'e'); const [lx, ly] = at(E, (180 - b0) / 2, q + 34); top += tx(lx, ly, D.el, 32, { h: 1 }); g += ln(E, [E[0] + 120, E[1]], 'e'); } else { g += wd(E, 360 - b0, 360, q, 'y', 'e'); const [lx, ly] = at(E, 360 - b0 / 2, q + 34); top += tx(lx, ly, D.el, 32, { h: 1 }); g += ln(E, [E[0] + 120, E[1]], 'e') + ln(E, at(E, 360 - b0, 62), 'e2'); } }
      g += ln(V[0], V[1], 0); if (n > 1) g += n === 2 ? ln(V[0], [V[0][0] + (V[2][0] - V[0][0]) * 0.86, V[0][1] + (V[2][1] - V[0][1]) * 0.86], 1) + ln(V[1], [V[1][0] + (V[2][0] - V[1][0]) * 0.86, V[1][1] + (V[2][1] - V[1][1]) * 0.86], 2) : ln(V[0], V[2], 1) + ln(V[1], V[2], 2);
      if (D.bl) top += tx((V[0][0] + V[1][0]) / 2, oy + 30, D.bl, 30);
    } else {
      const q = F.s, sec = D.sec || [], P0 = D.pro;
      if (P0) { const R1 = 288; g += `<g data-pro="1"><path d="M${ps(180, R1)} A${R1} ${R1} 0 0 ${D.flip ? 0 : 1} ${ps(0, R1)} L${pt(0, R1)[0]} ${cy + 16} L${pt(180, R1)[0]} ${cy + 16} Z" fill="#f4f8fd" stroke="#5a6b7d" stroke-width="3"/>`;
        for (let k = 0; k <= 180; k++) { const l = k % 10 ? k % 5 ? 9 : 14 : 20, a = pt(k, R1), b = pt(k, R1 - l); g += `<line x1="${a[0].toFixed(1)}" y1="${a[1].toFixed(1)}" x2="${b[0].toFixed(1)}" y2="${b[1].toFixed(1)}" stroke="#5a6b7d" stroke-width="${k % 10 ? 1.4 : 2.6}"/>`; }
        g += '</g>';
        // the outer scale starts at 0 on the left, the inner at 0 on the right (a real protractor, and the slides'); k is counted from this problem's arm
        let nums = '', pills = ''; for (let k = 0; k <= 180; k += 10) { const inn = D.flip ? 180 - k : k, out = 180 - inn, si = P0.sc === 'in', so = P0.sc === 'out', yk = k === 0 || k === 180 ? 8 : 0;
          const one = (v, r, on, id) => { const p = pt(k, r), hit = on && D.cnt != null && v <= D.cnt; if (hit) pills += `<circle data-n="${v}" cx="${p[0].toFixed(1)}" cy="${(p[1] - yk).toFixed(1)}" r="${id === 'i' ? 17 : 19}" fill="${v === D.cnt ? '#fff' : PC.o[0]}" stroke="${v === D.cnt ? '#1857b8' : PC.o[1]}" stroke-width="${v === D.cnt ? 4 : 2.5}"/>`;
            nums += tx(p[0], p[1] - yk, v, on ? (id === 'i' ? 19 : 21) : (P0.sc ? 15 : 18), { w: on ? 800 : 600, f: on ? (hit && v === D.cnt ? '#1857b8' : INK) : P0.sc ? '#98a4b1' : '#44515f' }); };
          one(inn, 206, si, 'i'); one(out, 248, so, 'o'); }
        top += `<g data-pro="2">${pills}${nums}</g>`; }
      if (D.cor) { const c = 150; g += `<path data-cor="1" d="M${cx} ${cy} L${ps(0, c)} L${ps(45, c * Math.SQRT2)} L${ps(90, c)} Z" fill="#fff3c4" stroke="#d4a514" stroke-width="5" stroke-linejoin="round"/>`; }
      sec.forEach((x, i) => { g += sector(x.a, x.b, q, x.c, i); if (x.sq || (D.sq && x.b - x.a === 90)) { const m = x.a, e = 34; g += `<path data-sq="${i}" d="M${ps(m, e)} L${ps(m + 45, e * Math.SQRT2)} L${ps(m + 90, e)}" fill="none" stroke="${INK}" stroke-width="4"/>`; } top += lab(x.a, x.b, q, x.t, x.c, i); });
      if (D.whole) { const [w0, w1, t] = D.whole, r = q + 26, rs = (D.rays || []).filter(k => k > w0 + 4 && k < w1 - 4), mid = (w0 + w1) / 2, off = k => Math.min(...rs.map(z => Math.abs(z - k)), 99), am = [w1 >= 360 ? 135 : mid].concat(Array.from({ length: 14 }, (_, i) => mid + (i % 2 ? -1 : 1) * 5 * (1 + (i >> 1)))).filter(k => k > w0 + 8 && k < w1 - 8).find((k, i, l) => off(k) >= Math.min(17, Math.max(...l.map(off)))) || mid, [lx, ly] = pt(am, r + 34); g += `<path data-w="1" d="${arc(w0 + 1, w1 - 1, r)}" fill="none" stroke="#d4a514" stroke-width="7" stroke-linecap="round"/>`; top += `<g data-wl="1"><rect x="${lx - 46}" y="${ly - 24}" width="92" height="48" rx="12" fill="${PC.y[0]}" stroke="${PC.y[1]}" stroke-width="3"/>${tx(lx, ly + 1, t, 32)}</g>`; }
      (D.lims || []).forEach(k => { const p = pt(k, R - 14); g += `<line x1="${cx}" y1="${cy}" x2="${p[0].toFixed(1)}" y2="${p[1].toFixed(1)}" stroke="#7b8896" stroke-width="3" stroke-dasharray="9 8"/>`; if (k < 180) { const z = pt(k + (k === 90 ? 7 : 0), R - 16); top += tx(z[0], z[1], k + '°', 26, { f: '#44515f', h: 1 }); } else if (k !== 360) { const z = pt(k + (k === 180 ? -7 : 8), R - 26); top += tx(z[0], z[1], k + '°', 26, { f: '#44515f', h: 1 }); } });
      if (D.dash != null) { const p = pt(D.dash, R - 14); g += `<line data-dash="1" x1="${cx}" y1="${cy}" x2="${p[0].toFixed(1)}" y2="${p[1].toFixed(1)}" stroke="#d4a514" stroke-width="6" stroke-dasharray="14 10"/>`; if (D.dl) { const z = pt(D.dash + (D.dash < 90 ? 5 : -5), R - 24); top += tx(z[0], z[1], D.dl, 30, { h: 1, at: ' data-dl="1"' }); } }
      if (D.lines) { const seg = (p, z, i) => `<line data-r="${i}" x1="${pt(p[0], p[1])[0]}" y1="${pt(p[0], p[1])[1]}" x2="${pt(z[0], z[1])[0]}" y2="${pt(z[0], z[1])[1]}" stroke="${INK}" stroke-width="8" stroke-linecap="round"/>`; g += seg([180, 200], [0, 250], 0); if (D.lines === 'gap') g += seg([90, 175], [90, 60], 1); else if (D.lines > 1) g += seg([90, 180], [270, 150], 1); }
      if (D.pie) g += `<circle cx="${cx}" cy="${cy}" r="${q}" fill="none" stroke="${INK}" stroke-width="4"/>`;
      const RL = D.pie ? q : R; (D.rays || []).forEach((k, i) => { const p = pt(k, RL); g += `<line data-r="${i}" data-deg="${k}" x1="${cx}" y1="${cy}" x2="${p[0].toFixed(1)}" y2="${p[1].toFixed(1)}" stroke="${INK}" stroke-width="7" stroke-linecap="round"/>`; });
      if (D.dot != null) { const p = pt(D.dot, 300); top += `<circle data-dot="1" cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="10" fill="#1857b8"/>`; }
      if (D.nums) D.rays.forEach((k, i) => { const z = pt(k + 7, 250); top += tx(z[0], z[1], i + 1, 40, { f: D.ans ? '#1857b8' : INK, h: 1 }); });
      if (D.nums != null) top += tx(cx - 34, cy - 10, 'O', 36);
      if ((D.rays || []).length || D.vdot || D.nums === 0) top += `<circle cx="${cx}" cy="${cy}" r="9" fill="${D.vdot ? '#c8261d' : INK}"/>`;
      if (D.len && !D.pro) top += tx(pt(0, 210)[0], cy - 26, D.len, 28, { h: 1 }); if (D.len2) { const z = pt(D.rays[1] + 15, 236); top += tx(z[0], z[1], D.len2, 28, { h: 1 }); }
      if (D.tag) top += tx(pt(180, 60)[0], cy - 70 - (D.rays[1] > 100 ? -100 : 0) - (D.rays[1] > 100 ? 100 : 0), D.tag, 44, { f: '#1857b8' });
      if (D.top && !sec.some(x => x.t === D.top)) { const z = pt(D.rays[1] + (D.rays[1] > 150 ? -9 : 9), D.span > 180 ? 140 : 250); top += tx(z[0], z[1], D.top, 34, { h: 1 }); }
      if (D.foot) { const w = D.foot.length * 24 + 50, y = F.H - 28; top += `<g data-foot="1"><rect x="${cx - w / 2}" y="${y - 25}" width="${w}" height="50" rx="12" fill="#fff" stroke="#1857b8" stroke-width="4"/>${tx(cx, y + 1, D.foot, 36, { f: '#1857b8' })}</g>`; }
    }
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${F.W} ${F.H}" xmlns="${NS}" role="img" aria-label="Angle">${g}${top}</svg>`;
    size(ctx, F.W, F.H);
  }
  // a step's moves, in order (names in the plan's mo list)
  function moveDm(x) {
    const D = x.D; if (D.turn) return typeof x.mo === 'function' ? x.mo : (window.AwsajTurnsDM || {}).move && window.AwsajTurnsDM.move({ D: D.turn, mo: x.mo });
    return (q, svg) => {
      const $ = z => [...svg.querySelectorAll(z)], F = frame(D), org = `${F.cx}px ${F.cy}px`;
      (x.mo || []).forEach(m => {
        const [k, v] = m.split(':'), S = v === '*' ? '' : `="${v}"`;
        if (k === 'arm') { const e = $('[data-r="1"]'), d = D.rays[1], n = Math.max(8, Math.round(d / 12)); q.to(e, Array.from({ length: n + 1 }, (_, i) => ({ transform: `rotate(${((D.flip ? -1 : 1) * d * (1 - i / n)).toFixed(1)}deg)`, transformOrigin: org })), { ms: 900 + d * 4 }); }
        else if (k === 'sec') { const p = $(`[data-s${S}]`); if (!p.length) return; const sw = D.sec ? D.sec[v === '*' ? 0 : +v] : null, ms = 500 + Math.min(1100, (sw && sw.b ? sw.b - sw.a : 90) * 7); q.draw(p, { ms, gap: 0 }); q.draw($(`[data-se${S}]`), { with: true, ms, gap: 0 }); q.fade($(`[data-sl${S}], [data-sq${S}]`)); }
        else if (k === 'lab') { q.fade($(`[data-s${S}], [data-se${S}]`), { ms: 300 }); q.fade($(`[data-sl${S}]`), { ms: 500 }); }
        else if (k === 'light') q.to(v != null ? $(`[data-s="${v}"]`) : $('[data-s], [data-tick] path'), [{ opacity: 1 }, { opacity: 0.25 }, { opacity: 1 }, { opacity: 0.25 }, { opacity: 1 }], { ms: 1100 });
        else if (k === 'whole') { q.draw($('[data-w]'), { ms: 1100 }); q.fade($('[data-wl]')); }
        else if (k === 'rays') q.draw($('[data-r]'), { gap: 250 });
        else if (k === 'ray') q.draw($(v === 'last' ? '[data-r]' : `[data-r="${v}"]`).slice(-1), { ms: 600 });
        else if (k === 'cor') q.move($('[data-cor]'), { dx: 150, dy: -90, ms: 1000 });
        else if (k === 'dash') { q.fade($('[data-dash]'), { ms: 600 }); q.fade($('[data-dl]')); }
        else if (k === 'pro') q.to($('[data-pro]'), [{ transform: 'translateY(-120px)', opacity: 0 }, { transform: 'translateY(-120px)', opacity: 1, offset: 0.15 }, { transform: 'none', opacity: 1 }], { ms: 1300 });
        else if (k === 'cnt') { const n = $('[data-n]').sort((a, b) => a.dataset.n - b.dataset.n), ms = Math.min(3600, 500 + n.length * 260), p = $('[data-s="0"]'); q.appear(n, { gap: n.length > 1 ? (ms - 260) / (n.length - 1) : 0 }); if (n.length === 1) q.ring(n); if (p.length) { q.draw(p, { with: n.length > 1, ms }); q.draw($('[data-se="0"]'), { with: true, ms }); q.fade($('[data-sl="0"]')); } }
        else if (k === 'dot') q.appear($('[data-dot]'));
        else if (k === 'shape') { q.draw($('[data-side], [data-shape]'), { ms: 700, gap: 200 }); q.fade($('[data-t], [data-tl]')); }
        else if (k === 'arms') q.draw($('[data-side="1"], [data-side="2"]'), { ms: 800 });
        else if (k === 'tri') { q.fade($(`[data-t="${v}"]`), { ms: 500 }); q.fade($(`[data-tl="${v}"]`), { ms: 300 }); if (D.part !== 2) q.to($(`[data-t="${v}"]`), [{ opacity: 1 }, { opacity: 0.3 }, { opacity: 1 }], { ms: 600 }); }
        else if (k === 'tick') q.appear($('[data-tick]').slice(D.n > 1 ? 1 : 0), { gap: 550 });
        else if (k === 'cards') q.appear($('[data-card]'), { gap: 300 });
        else if (k === 'name') q.appear($(`[data-nm="${v}"]`), { gap: 400 });
        else if (k === 'foot') q.fade($('[data-foot]'), { ms: 600 });
      });
      return q;
    };
  }
  function demo(ctx, P) {
    if (!ctx.start || !SM) return null;
    const S0 = JSON.parse(ctx.start); let p = null; try { p = planOf(S0, SM.info(P), P || {}); } catch (e) { if (e !== NO) console.warn('angle steps', e); p = null; }
    return p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map(x => ({ say: x.say, run: S => { S.dm = x.D; }, mo: moveDm(x) })) });
  }
  /* DM-END */
  /* a longer last step makes the room smaller: the kit draws again in that new room at once, and the motion with it */
  function keepMo(ctx) { const t = performance.now(), m = ctx._mo; if (ctx._anim) ctx._mo = [ctx._anim, t, ctx.stepI]; else if (m && t - m[1] < 250 && m[2] === ctx.stepI) { try { if (ctx.hop && ctx.hop.stop) ctx.hop.stop(); } catch (e) { /* */ } ctx._anim = m[0]; } }
  const def = {
    demo,
    key: 'angle', aliases: ['protractor'], title: 'Angle maker', icon: '∠', place: 'tab', kit: 'Dial', ctrlAt: 'under', headH: 0, winId: 'p-angle', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg, ctx) {
      const deg = clamp(Math.round(num(cfg.deg)) || 60, 1, 360);
      const sp = cfg.split != null ? num(cfg.split) : Array.isArray(cfg.parts) ? num(cfg.parts[0]) : NaN;
      const hide = cfg.hideDeg ? ['d', 'a', 'b'] : (Array.isArray(cfg.hide) ? cfg.hide : cfg.hide ? String(cfg.hide).split(/[\s,]+/) : []).map(x => HK[x]).filter(Boolean);
      const rev = {}; ['d', 'a', 'b'].forEach(k => { if (!hide.includes(k)) rev[k] = true; });
      return { deg, split: Number.isFinite(sp) && deg > 1 ? clamp(Math.round(sp), 1, deg - 1) : null, pro: cfg.protractor != null ? !!cfg.protractor : ctx.key === 'protractor', base: 0, chk: false, rev };
    },
    // the degrees are on the picture (a "?" until shown): the one reading is the kind of angle, a "?" to say first
    read: ctx => [{ k: 't', label: 'It is a', val: type(ctx.s.deg), small: true }],
    setDeg(s, d) { s.deg = clamp(d, 1, 360); if (s.split != null) s.split = s.deg > 1 ? clamp(s.split, 1, s.deg - 1) : null; },
    controls(ctx) {
      const s = ctx.s, st = s.pro ? 1 : 5, g = (ctx.sel || {}).grip, keep = k => () => { ctx.sel = k ? { grip: k } : null; };
      const on = ctx.shown(s.split == null ? 'd' : 'a') || ctx.shown('d');
      return [
        { t: 'step', k: 'deg', label: 'Angle', val: s.deg, html: ctx.shown('d') ? s.deg + '°' : '?', min: 1, max: 360,
          inc: () => { keep(g)(); this.setDeg(s, s.deg + st); }, dec: () => { keep(g)(); if (s.deg - st < 1) { ctx.toast('The angle cannot be smaller'); return false; } this.setDeg(s, s.deg - st); } },
        s.split != null ? { t: 'step', k: 'part', label: 'Part a', val: s.split, html: ctx.shown('a') ? s.split + '°' : '?', min: 1, max: s.deg - 1,
          inc: () => { keep('split')(); s.split = clamp(s.split + st, 1, s.deg - 1); }, dec: () => { keep('split')(); s.split = clamp(s.split - st, 1, s.deg - 1); } } : null,
        g === 'base' ? { t: 'step', k: 'base', label: 'Turn it', val: s.base, html: s.base + '°',
          inc: () => { keep('base')(); s.base = (s.base + st) % 360; }, dec: () => { keep('base')(); s.base = (s.base - st + 360) % 360; } } : null,
        { t: 'btn', k: 'pro', label: 'Protractor', ic: 'mark', on: s.pro, run: () => { s.pro = !s.pro; } },
        { t: 'btn', k: 'chk', label: 'Right angle check', html: 'Right angle?', ic: 'check', on: s.chk, opt: s.split != null,
          run: () => { s.chk = !s.chk; if (s.chk) ctx.toast(s.deg === 90 ? 'It fits the corner: a right angle' : s.deg < 90 ? 'Smaller than the corner: acute' : 'Bigger than the corner'); } },
        { t: 'btn', k: 'sp', label: s.split == null ? 'Split into 2 angles' : 'Make one angle', ic: s.split == null ? 'split' : 'join', opt: true, dis: s.deg < 2, why: 'The angle is too small to split',
          run: () => { s.split = s.split == null ? Math.max(1, Math.round(s.deg / 2)) : null; ctx.sel = null; } },
        on ? { t: 'btn', k: 'hd', label: 'Hide the degrees', ic: 'eyeoff', opt: true, run: () => { ['d', 'a', 'b'].forEach(k => { s.rev[k] = false; }); s.all = false; } }
          : { t: 'btn', k: 'hd', label: 'Show the degrees', ic: 'eye', opt: true, run: () => { ['d', 'a', 'b'].forEach(k => { s.rev[k] = true; }); } },
      ];
    },
    // what the model shows (tools_touch_test): the degrees on show (the protractor's scale is a ruler, not the model)
    shows(ctx) {
      const s = ctx.s, out = [];
      if (ctx.shown('d')) out.push(s.deg + '°');
      if (s.split != null) { if (ctx.shown('a')) out.push(s.split + '°'); if (ctx.shown('b')) out.push((s.deg - s.split) + '°'); }
      if (ctx.shown('t')) out.push(type(s.deg));
      return out;
    },
    // the degrees that are the problem's answer (not a number it gives) become a "?"
    hideAnswer(cfg, A) {
      const d = num(cfg.deg), sp = cfg.split != null ? num(cfg.split) : Array.isArray(cfg.parts) ? num(cfg.parts[0]) : NaN, h = [];
      if (Number.isFinite(d) && A.hit(d)) h.push('d');
      if (Number.isFinite(sp)) { if (A.hit(sp)) h.push('a'); if (Number.isFinite(d) && A.hit(d - sp)) h.push('b'); }
      if (h.length) cfg.hide = [].concat(cfg.hide || [], h);
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one part a step, lit, with its degrees and the running result (the whole, part a, 90° − 28° =
    // 62° for part b); one angle: the protractor on the base arm, then the arm read; the kind last when it is asked
    steps(ctx) {
      const s = ctx.s, L = [], hid = k => !ctx.shown(k), D = s.deg, sp = s.split, SA = k => `[data-ang="${k}"] .an-sec`, R = k => `[data-ray="${k}"]`;
      if (sp != null) {
        const B = D - sp, both = [SA('a'), SA('b')];
        if (hid('a') && hid('b')) {
          L.push({ say: `The whole angle is ${D}°.`, hi: both, run: S => { S.pro = true; S.rev.d = true; } });
          L.push({ say: `Part a is ${sp}°. ${D}° − ${sp}° = ${B}° left.`, hi: SA('a'), run: S => { S.pro = true; S.rev.a = true; } });
          L.push({ say: `Part b is ${B}°.`, hi: SA('b'), run: S => { S.rev.b = true; } });
        } else if (hid('b') || hid('a')) {
          const [kn, kq, vn, vq] = hid('b') ? ['a', 'b', sp, B] : ['b', 'a', B, sp];
          L.push({ say: `The whole angle is ${D}°.`, hi: both, run: S => { S.rev.d = true; } });
          L.push({ say: `Part ${kn} is ${vn}°. ${D}° − ${vn}° = ${vq}° left.`, hi: SA(kn), run: S => { S.rev[kn] = true; } });
          L.push({ say: `Part ${kq} is ${vq}°.`, hi: SA(kq), run: S => { S.rev[kq] = true; } });
        } else if (hid('d')) {
          L.push({ say: `Part a is ${sp}°.`, hi: SA('a'), run: null });
          L.push({ say: `Part b is ${B}°. ${sp}° + ${B}° = ${D}°.`, hi: SA('b'), run: S => { S.rev.d = true; } });
          L.push({ say: `The whole angle is ${D}°.`, hi: both, run: S => { S.rev.d = true; } });
        }
      } else if (hid('d')) {
        L.push({ say: 'Put the protractor on. Its 0 line goes on the base arm.', hi: R('base'), run: S => { S.pro = true; S.base = 0; } });
        L.push({ say: `Count from 0 to the arm: ${D}°.`, hi: R('arm'), run: S => { S.rev.d = true; } });
        L.push({ say: `The angle is ${D}°.`, hi: SA('d'), run: S => { S.rev.d = true; } });
      }
      if (hid('t')) L.push({ say: KIND(D) + '.', hi: sp != null ? [SA('a'), SA('b')] : SA('d'), run: S => { if (D <= 180) S.chk = true; S.rev.t = true; } });
      if (!L.length) L.push({ say: `The angle is ${D}°.`, hi: sp != null ? [SA('a'), SA('b')] : SA('d'), run: null });
      return L;
    },
    summary: ctx => { const s = ctx.s; return { deg: s.deg, split: s.split, pro: s.pro, base: s.base, type: type(s.deg), check: s.chk, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    pt: (s, a, r) => [CX + r * Math.cos(-(a + s.base) * D2R), CY + r * Math.sin(-(a + s.base) * D2R)],
    sector(s, a0, a1, r, cls, c, attrs = '') {
      const [x0, y0] = this.pt(s, a0, r), [x1, y1] = this.pt(s, a1, r), big = a1 - a0 > 180 ? 1 : 0;
      return `<path class="${cls}" d="M${CX} ${CY} L${x0.toFixed(1)} ${y0.toFixed(1)} A${r} ${r} 0 ${big} 0 ${x1.toFixed(1)} ${y1.toFixed(1)} Z"${c ? ` style="fill:${c};stroke:${c}"` : ''}${attrs}/>`;
    },
    draw(ctx) {
      keepMo(ctx);
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx, sel = ctx.sel || {}, PS = { 'an-out': ' style="fill:var(--muted);font-weight:600"', 'an-in': ' style="fill:var(--ink);font-weight:800"' }, T = (x, y, t, fs, cls) => `<text class="${cls}"${PS[cls] || ''} x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${fs}" text-anchor="middle" dominant-baseline="middle">${t}</text>`;
      let g = '';
      if (s.pro) {
        // the scale's numbers are at least 17 px on screen at normal size and grow with A+ (tool audit: small text): in a small
        // room they are drawn bigger, and only every 20 or 30 degrees so they never touch
        const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, B0 = ctx._frz || this.box(s, rm), kPx = rm.w > 0 ? Math.min(rm.w / B0.w, rm.h > 40 ? rm.h / B0.h : rm.w / B0.w) : 0.8;
        const want = 17 * (ctx.z || 1), fi = clamp(want / kPx, 16, 60), fo = clamp(fi * 1.15, 20, 66);
        const every = fi <= 21 ? 10 : fi <= 42 ? 20 : 30, ro = R1 - 28 - fo * 0.55, ri = R1 - 36 - fo * 1.1 - fi * 0.6;
        const [lx, ly] = this.pt(s, 180, R1 + 16), [rx, ry] = this.pt(s, 0, R1 + 16);
        g += `<path class="an-pro" d="M${lx} ${ly} A${R1 + 16} ${R1 + 16} 0 0 1 ${rx} ${ry} Z"/>`;
        for (let k = 0; k <= 180; k++) {
          const l = k % 10 === 0 ? 26 : k % 5 === 0 ? 18 : 10, [x1, y1] = this.pt(s, k, R1), [x2, y2] = this.pt(s, k, R1 - l);
          g += `<line class="an-tick" x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke-width="${k % 10 ? 1.4 : 2.4}"/>`;
          if (k % every === 0) { const ko = k === 0 ? 184 : k === 180 ? -4 : 180 - k, ki = k === 0 ? -4.9 : k === 180 ? 184.9 : k, [ox, oy] = this.pt(s, ko, ro), [ix, iy] = this.pt(s, ki, ri); g += T(ox, oy, k, Math.round(fo), 'an-out') + T(ix, iy, k, Math.round(fi), 'an-in'); }
        }
      }
      const cA = s.col.arc, sp = s.split;
      // a reflex angle (more than 180°): the big side is shaded wider, a dashed straight line shows 180° and an arrow goes
      // round the big side from the base arm to the arm, so 190° never reads as 170° (audit 18 Dec)
      const RFX = sp == null && s.deg > 180 && s.deg < 360;
      if (RFX) {
        const [sx, sy] = this.pt(s, 180, RAY * 0.85), AR = 150, a0 = 6, a1 = s.deg - 6, [p0x, p0y] = this.pt(s, a0, AR), [p1x, p1y] = this.pt(s, a1, AR);
        const [h1x, h1y] = this.pt(s, a1 - 8, AR - 14), [h2x, h2y] = this.pt(s, a1 - 8, AR + 14), ac = cA || 'var(--w3-arc)';
        g += `<line x1="${CX}" y1="${CY}" x2="${sx.toFixed(1)}" y2="${sy.toFixed(1)}" style="stroke:var(--muted);stroke-width:4;stroke-dasharray:12 9;pointer-events:none"/>`;
        g += `<g style="pointer-events:none"><path d="M${p0x.toFixed(1)} ${p0y.toFixed(1)} A${AR} ${AR} 0 ${a1 - a0 > 180 ? 1 : 0} 0 ${p1x.toFixed(1)} ${p1y.toFixed(1)}" style="fill:none;stroke:${ac};stroke-width:5;stroke-linecap:round"/>` +
          `<path d="M${h1x.toFixed(1)} ${h1y.toFixed(1)} L${p1x.toFixed(1)} ${p1y.toFixed(1)} L${h2x.toFixed(1)} ${h2y.toFixed(1)}" style="fill:none;stroke:${ac};stroke-width:5;stroke-linecap:round;stroke-linejoin:round"/></g>`;
      }
      if (sp == null) g += `<g data-ang="d">${this.sector(s, 0, s.deg, s.deg === 90 ? 0.01 : RFX ? 120 : 90, 'an-sec' + (sel.ang ? ' hi' : ''), cA, RFX && !cA ? ' style="fill-opacity:.32"' : '')}${this.sector(s, 0, s.deg, RFX ? 200 : 150, 'w3-hit', null)}</g>`;
      else g += `<g data-ang="a">${this.sector(s, 0, sp, 90, 'an-sec a' + (sel.ang ? ' hi' : ''), s.col.a)}${this.sector(s, 0, sp, 150, 'w3-hit', null)}</g><g data-ang="b">${this.sector(s, sp, s.deg, 118, 'an-sec b' + (sel.ang ? ' hi' : ''), s.col.b)}${this.sector(s, sp, s.deg, 150, 'w3-hit', null)}</g>`;
      if (s.deg === 90 && sp == null) { const [ax, ay] = this.pt(s, 0, 44), [bx, by] = this.pt(s, 90, 44), [qx, qy] = this.pt(s, 45, 44 * Math.SQRT2); g += `<path class="an-sq" d="M${ax} ${ay} L${qx} ${qy} L${bx} ${by}"${cA ? ` style="stroke:${cA}"` : ''}/>`; }
      if (s.chk) { const [ax, ay] = this.pt(s, 0, 70), [bx, by] = this.pt(s, 90, 70), [qx, qy] = this.pt(s, 45, 70 * Math.SQRT2); g += `<path class="an-chk" d="M${CX} ${CY} L${ax} ${ay} L${qx} ${qy} L${bx} ${by} Z"/>`; }
      // the degrees on the angle: a "?" box until shown (tap it)
      const lab = (a0, a1, r, txt, k) => {
        const [x, y] = this.pt(s, (a0 + a1) / 2, r);
        return ctx.shown(k) ? T(x, y, txt, 30, 'an-lab') : `<g data-q="${k}"><rect class="qbox" x="${(x - 28).toFixed(1)}" y="${(y - 28).toFixed(1)}" width="56" height="56" rx="12"/>${T(x, y + 2, '?', 38, 'qtxt')}</g>`;
      };
      if (sp == null && RFX) {
        // the label sits in the big side; with the protractor on, below the straight line (off the scale)
        const am = s.pro ? Math.max(215, (180 + s.deg) / 2) : s.deg / 2, ar = s.pro ? 200 : 205;
        g += lab(am, am, ar, s.deg + '°', 'd');
        if (ctx.shown('d')) { const [mx, my] = this.pt(s, am, ar); g += T(mx, my + 36, 'more than 180°', 22, 'an-lab'); }
      } else if (sp == null) g += lab(0, s.deg, s.pro ? 125 : s.deg < 40 ? 200 : 140, s.deg + '°', 'd'); else g += lab(0, sp, 62, sp + '°', 'a') + lab(sp, s.deg, 165, (s.deg - sp) + '°', 'b');
      const LB = (ctx._frz || this.box(s, ctx.room ? ctx.room() : null)).lb; ctx._lb = LB;
      const ray = (a, k, cls) => { const [x, y] = this.pt(s, a, k === 'base' ? LB : RAY), c = s.col['r' + k]; return `<line class="an-ray ${cls}" data-ray="${k}" x1="${CX}" y1="${CY}" x2="${x.toFixed(1)}" y2="${y.toFixed(1)}"${c ? ` style="stroke:${c}"` : ''}/><g data-grip="${k}"><circle class="w3-hit" cx="${x}" cy="${y}" r="34"/><circle class="w3-grip${sel.grip === k ? ' hi' : ''}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="22"/></g>`; };
      g += ray(0, 'base', '') + ray(s.deg, 'arm', '') + (sp != null ? ray(sp, 'split', 'sp') : '') + `<circle class="an-pin" cx="${CX}" cy="${CY}" r="9"/>`;
      // the view: just the quarter turns the angle (and the protractor) cover, so the angle draws as big as its room allows
      // (Tim, 4 Dec: the picture fills the tool area); kept still while an arm is dragged
      const B = ctx._frz || this.box(s, ctx.room ? ctx.room() : null);
      v.box.innerHTML = `<svg viewBox="${B.x} ${B.y} ${B.w} ${B.h}" xmlns="${NS}" role="img" aria-label="Angle ${ctx.shown('d') ? s.deg + ' degrees' : ''}">${g}</svg>`;
      size(ctx, B.w, B.h);
    },
    // the box round the quarter turns (of radius RAY and its grips) that the angle, and the protractor, reach. In a room
    // wider than that, a level base arm is drawn a little longer, at most 1.4 times (a much longer arm can read as a bigger angle; the angle is the same whatever its arms' length), so the angle
    // fills the room's width; lb = the base arm's length
    box(s, rm) {
      const R = RAY + 30, q = new Set(), span = (a0, a1) => { for (let k = Math.floor(a0 / 90); k * 90 < a1; k++) q.add(((k % 4) + 4) % 4); };
      span(s.base, s.base + s.deg); if (s.pro) span(s.base, s.base + 180);
      let x0 = CX - 30, x1 = CX + 30, y0 = CY - 30, y1 = CY + 30;
      q.forEach(k => { if (k === 0 || k === 3) x1 = CX + R; if (k === 1 || k === 2) x0 = CX - R; if (k === 0 || k === 1) y0 = CY - R; if (k === 2 || k === 3) y1 = CY + R; });
      let lb = RAY;
      const c = Math.cos(s.base * D2R);
      if (rm && rm.w > 40 && rm.h > 40 && Math.abs(c) > 0.97) {
        const want = rm.w / rm.h * (y1 - y0), grow = want - (x1 - x0);
        if (grow > 0) { lb = Math.min(RAY * 1.4, RAY + grow); if (c > 0) x1 = Math.max(x1, CX + lb * c + 30); else x0 = Math.min(x0, CX + lb * c - 30); }
      }
      return { x: x0, y: y0, w: x1 - x0, h: y1 - y0, lb };
    },
    angAt(s, p) { let a = Math.atan2(CY - p[1], p[0] - CX) / D2R - s.base; while (a < 0) a += 360; while (a >= 360) a -= 360; return a; },
    turnTo(ctx, k, p) {
      const s = ctx.s, st = s.pro ? 1 : 5, a = Math.round(this.angAt(s, p) / st) * st;
      if (k === 'arm') this.setDeg(s, a || 360);
      else if (k === 'split') { if (s.deg > 1) s.split = clamp(a, 1, s.deg - 1); }
      else s.base = ((s.base + a) % 360 + 360) % 360;
    },
    parts: '[data-ang], [data-grip], [data-q]',
    partLabel: (ctx, el) => el.dataset.grip ? ({ arm: 'The turning arm', base: 'The base arm', split: 'The split arm' })[el.dataset.grip] : el.dataset.q ? 'The degrees, hidden' : 'The angle',
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-grip], .wyt [data-ang]'); if (!g) return null; if (g.dataset.grip) return 'r' + g.dataset.grip; return ctx.s.split == null ? 'arc' : g.dataset.ang; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(arc|a|b|rarm|rbase|rsplit)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a "?" shows; the angle (or a part) shows or hides its degrees; a white circle picks
    // that arm (its − / + under the picture)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]'), gp = el.closest && el.closest('[data-grip]'), an = el.closest && el.closest('[data-ang]');
      if (q) return ctx.act(() => { s.rev[q.dataset.q] = true; });
      if (gp) { const k = gp.dataset.grip; ctx.sel = (ctx.sel || {}).grip === k ? null : { grip: k }; return ctx.draw(); }
      if (an) { const k = an.dataset.ang, on = ctx.shown(k); return ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: el => { const g = el.closest && el.closest('[data-grip]'); ctx._frz = null; return g ? { k: g.dataset.grip } : null; },
        move: (ref, p) => { if (!ctx._frz) ctx._frz = this.box(ctx.s, ctx.room()); if (ref.k === 'base' && ref.a0 == null) { ref.a0 = this.angAt(ctx.s, p); ref.b0 = ctx.s.base; } if (ref.k === 'base') { const d = Math.atan2(CY - p[1], p[0] - CX) / D2R - ref.a0 - ref.b0; ctx.s.base = ((Math.round(ref.b0 + d) % 360) + 360) % 360; } else this.turnTo(ctx, ref.k, p); ctx.sel = { grip: ref.k }; },
        end: ref => { ctx.sel = { grip: ref.k }; ctx._frz = null; },
      });
    },
    gripC(ctx, k) { const s = ctx.s, a = k === 'arm' ? s.deg : k === 'split' ? s.split : 0; return P2S(ctx, ...this.pt(s, a, k === 'base' ? ctx._lb || RAY : RAY)); },
    help: [
      { demo: 'drag', say: 'Drag the white circle on the arm to open or close the angle.', show: ctx => { const s = ctx.s; return { pts: [def.gripC(ctx, 'arm'), P2S(ctx, ...def.pt(s, Math.min(170, s.deg + 40), RAY)), P2S(ctx, ...def.pt(s, Math.max(10, s.deg - 30), RAY))] }; } },
      { demo: 'step', say: 'Or use Angle − and + under the picture.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="deg"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'Tap the angle to show or hide its degrees. Tap a ? to see it.', show: ctx => ({ tap: true, pts: [P2S(ctx, ...def.pt(ctx.s, ctx.s.deg / 2, 110))] }) },
      { demo: 'tap', say: 'Tap Protractor to measure the angle.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="pro"]')] }) },
      { demo: 'tap', say: 'The gear has Split into 2 angles and Hide the degrees.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Estimate first: "Is it more or less than a right angle?" Use Right angle check before measuring.',
      'On the protractor, start at 0 on the base arm: the inner numbers count from the right, the outer numbers from the left.',
      'Split into 2 angles (in the gear) to add or find a missing part: a + b is the whole angle.'],
    coach: [{ at: ctx => { const p = def.gripC(ctx, 'arm'); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the white circle to turn the arm.', side: 'right' },
      { at: ctx => { const e = ctx.v.vals.querySelector('[data-ck="deg"]'); return e && e.getBoundingClientRect(); }, say: 'Angle − and + turn the arm too.', side: 'above' }, HELPBTN],
    type,
  };
  if (window.AwsajJobs) window.AwsajJobs.wrap(def);
  function handOf(p, X) {
    const st = p.steps, n = st.length, last = st[n - 1], L = X.text(last.say);
    // the middle is the question; an answer that says it again is only read
    if (p.kind === 'estimate') st.forEach((q, i) => { const m = X.text(q.say).match(/^Think of the middle: halfway from (\d+)° to (\d+)° is (\d+)°\. (.*)$/); if (!m) return; const on = /on this line/.test(m[4]); q.try = { ask: `Think of the middle. Halfway from ${m[1]}° to ${m[2]}° is [[${m[3]}]]°.${on ? ' The arm is on this line.' : ''}` }; if (on && i === n - 2 && new RegExp(`about ${m[3]}°`).test(L)) last.try = false; });
    // the letters in order: touch the angles
    { const m = L.match(/^Write the (smallest|greatest) first: ([A-F](?:, [A-F])+)/); if (m && p.kind === 'order angles') { const O = m[2].split(', '); last.try = X.move({ t: 'order', round: 1, ask: `Tap the letters in order. Start with the ${m[1]} angle.`, hint: `Start with the ${m[1]} angle.`, places: c => { const T = X.els(c.v.box, 'svg text').filter(e => !e.closest('[data-tt]')); return O.map((l, k) => { const e = T.find(z => z.textContent.trim() === l), r = e && X.boxOf(e); return r && X.grow(r, 6, { ok: k, l }); }).filter(Boolean).sort((a, b) => a.y - b.y || a.x - b.x); } }); } }
  }
  if (window.AwsajTap) window.AwsajTap.wrap(def, (p, X) => { const T = window.AwsajTurnsDM; if (T && T.hand) T.hand(p, X); handOf(p, X); });      // Try it by hand (tk/shapes2d.js)
  TK.define(def);
})();
