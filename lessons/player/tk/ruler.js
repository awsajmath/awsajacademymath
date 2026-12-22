/* Kit tool: ruler (Ruler). Key and set-up keys as before: { k: 'ruler', unit: 'in' | 'cm', length (the ruler: up to 12 in or
   30 cm), start, end (where the object starts and ends on the ruler), object ('pencil' | 'crayon' | 'ribbon' | 'stick'),
   mm: true (cm with mm marks), marks: 1 | 2 | 4 | 8 (inch marks) }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Taps act at once: tap the ruler = put a pin on the
   nearest mark (it shows the number there); tap a pin = take it away; tap the object = line it up at 0. Drags stay: drag
   the ruler; drag the object; drag the white circle at the object's end (its length, snapped to the marks). The object's
   length (the answer, stacked fractions) is the "?" reading. Under the picture: Line up 0, Start at 2. Behind the gear:
   Unit (inches, cm), Ruler − / +, Marks, Length − / + (one mark at a time), Take the pins away. Show me: the problem in steps (planOf). Show steps: where the
   object starts, where it ends, then its length. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, num, int, NS, P2S, HELPBTN, elC, size, svgPt } = TK.util;
  const H = 340, RY = 200, OY = 92, OH = 72, RX0 = 60;
  const OBJC = { pencil: '#f5c518', crayon: '#3b7dd8', ribbon: '#e5484d', stick: '#b07a46' };
  function objSVG(k, x, y, w, h, c) {
    const tip = Math.min(40, w / 3);
    if (k === 'crayon') return `<path class="ru-o" d="M${x} ${y + h / 2} l${Math.min(26, w / 4)} ${-h * 0.35} h${w - Math.min(26, w / 4)} v${h * 0.7} h${-(w - Math.min(26, w / 4))} z" style="fill:${c}"/>`;
    if (k === 'ribbon') return `<rect class="ru-o" x="${x}" y="${y + h * 0.15}" width="${w}" height="${h * 0.7}" style="fill:${c}"/>`;
    if (k === 'stick') return `<rect class="ru-o" x="${x}" y="${y + h * 0.2}" width="${w}" height="${h * 0.6}" rx="${h * 0.3}" style="fill:${c}"/>`;
    return `<path class="ru-o" d="M${x} ${y + h / 2} l${tip} ${-h / 2} h${w - tip} v${h} h${-(w - tip)} z" style="fill:${c}"/><path class="ru-lead" d="M${x} ${y + h / 2} l${Math.min(14, w / 8)} ${-h * 0.17} v${h * 0.34} z"/>`;
  }
  const P = s => Math.min(s.cm ? 90 : 140, 880 / s.len);          // drawing units per cm / inch (the ruler fills the width)
  const WOf = s => RX0 + s.len * P(s) + 60;                          // the drawing is as wide as the ruler (no empty margin)
  const D = s => s.cm ? (s.mm ? 10 : 2) : s.sub;                      // marks per unit
  const val = (s, x) => (x - s.rx) / P(s);                            // a point on the ruler, in units
  const snapU = (s, v) => Math.round(v * D(s)) / D(s);
  const uWord = (s, v) => s.cm ? 'cm' : (Math.abs(v - 1) < 1e-9 ? 'inch' : 'inches');
  // a length written for the board and the steps: 4 1/2 (mixed, lowest terms)
  const ftx = (s, v) => { const { w, n, d } = W3.parts(v, D(s)); return n ? (w ? `${w} ${n}/${d}` : `${n}/${d}`) : String(w); };
  const MARKS_IN = [[1, 'Whole'], [2, 'Halves'], [4, 'Quarters'], [8, 'Eighths']];
  /* ---------------- Show me (Tim, 22 Dec: works through the problem's own object, step by step, animated)
     One big ruler from 0. Kinds: read (from 0; not from 0: count the spaces, then end − start; to the nearest; halves and
     quarters; cm and mm; a claim about it), many (A, B, C on 1 ruler: read each one, then compare or order), draw (a line of
     a length), mm (cm to mm and back: count in 10s), foot (12 inches), both (inches above, centimeters below), join (add or
     take away lengths). No plan when the words ask for something a ruler does not show. */
  const SM = window.AwsajSM, CO = { o: ['#ffd8b5', '#e07a1f'], g: ['#cdeedb', '#1e8a4c'], p: ['#e6d9fb', '#7b4fd1'], y: ['#fde68a', '#d4a514'], b: ['#dbe8fb', '#1857b8'], w: ['#fff', '#7b8896'] }, INK = '#1d2733';
  const R3 = x => Math.round(x * 1000) / 1000, spn = c => h => `<span class="dm-${c}">${h}</span>`, uN = (u, v) => u === 'in' ? (v === 1 ? 'inch' : 'inches') : 'cm';
  const fH = (v, d, u) => u === 'in' && v % 1 ? W3.fracH(v, d, uN(u, v)) : `${R3(v)} ${uN(u, v)}`;
  const cnt = (n, k) => { const L = []; for (let i = 1; i <= n; i++) L.push(i * k); return L.length > (k > 1 ? 4 : 6) ? `${L.slice(0, 3).join(', ')} ... ${L[L.length - 1]}` : L.join(', '); };
  const EQW = t => `<span class="eq-op">${esc(t)}</span>`, EQH = (l, r, d, html) => `${EQW(l)}${TK.EQ.op('=')}${d && html ? `<span class="eq-a">${r}</span>` : TK.EQ.a(r, d)}`;
  function planOf(s, I) {
    const { y, o, g, a } = SM, Q = ` ${SM.lower(I.text.replace(/([a-z])([A-KM-Z])/g, '$1 $2').replace(/(?<=[a-zL.\d])([a-f])\) ?(?=\S)/g, ' ; $1) '))} `, A = SM.lower(I.answer), how = SM.lower(I.how.join(' ; ')).replace(/(\d)\.(?=\d)/g, '$1 . '), all = I.exact ? A : A + ' ; ' + how;
    if (!/equal intervals/.test(Q) && /best unit|better unit|best estimate|about how long|circle the unit|cm or m\?|tool to|^(?!.*measure each).*line plot|perimeter|(?<!t)angle|triangle|segment|\bray\b|line through|circle the line|name the|day \d|week|year|units? from|units of length\.|each unit|which one is straight|is metric|imperial units?\.|(?:all the|exactly) (?:imperial|metric)|your (book|desk)|marks to|how many marks|common length|in all\.|exactly|a pencil:|kg|missing side|grade|children|coordinates|(?<!radius.*|number line.*)×|a pencil is about/.test(Q) && !/\bcomplete\. 1 foot/.test(Q)) return null;
    const u = s.cm ? 'cm' : 'in', d = D(s), st = R3(val(s, s.ox)), len = R3(s.olen), en = R3(st + len), P1 = 'Measure from the start to the end.';
    const obj = (Q.match(/\b(paintbrush|glue stick|pencil|crayon|ribbon|eraser|key|spoon|marker|straw|brush|tower|strip|line|bar|stick)\b/) || [])[1] || s.object, shape = /pencil/.test(obj) ? 'pencil' : /crayon/.test(obj) ? 'crayon' : obj === 'line' ? 'line' : /ribbon|strip|bar|tower/.test(obj) ? 'ribbon' : 'stick';
    const inA = v => new RegExp(`(^|[^\\d.,/])${v}(?![\\d/]|[.,]\\d)`).test(all), Lf = m => Math.min(Math.max(s.len, Math.ceil(m)), Math.max(4, Math.ceil(m - 1e-6) + 1)), W1 = v => `${R3(v)} ${uN(u, v)}`;
    const TF = /true or false|true ?false|yes ?no|\bright\?/.test(Q), verdict = ok => /yes ?no|\bright\?/.test(Q) ? (ok ? 'Yes' : 'No') : ok ? 'True' : 'False', okA = ok => { const m = /\b(true|false|yes|no)\b/.exec(all); return !!m && /true|yes/.test(m[1]) === ok; };
    const ms = t => [...t.matchAll(/(?<![\d.,/])(\d+(?:\.\d+)?) ?(cm|mm|inches|inch|in|m|foot|feet)(?![a-z])/g)].map(m => ({ n: +m[1], u: m[2], i: m.index }));
    // the kinds that use the numbers in the words
    { const m = /add (\d+) (mm|cm) and (\d+) (mm|cm)/.exec(Q); if (m && s.cm) return ops(` ${m[1]} ${m[2]} + ${m[3]} ${m[4]} `); }
    { const z = less() || pieces() || marks() || rect() || two(); if (z) return z; }
    if (/= cm \d+ cm = m cm/.test(Q) || /= mm \d+ cm = m cm/.test(Q)) return null;
    const eqm = /(\d+) (cm|mm) = (cm|mm)( ?(?:and )?mm)?(?! ?\+)/.exec(Q) || /(?:write|how many mm make) (\d+) (cm)( in mm)?/.exec(Q);
    if (/(\d+) (cm|mm) ?[+-] ?(\d+) (cm|mm)/.test(Q) && s.cm) return ops();
    if (/radius is|diameter is/.test(Q) && s.cm) return circle();
    if (/foot/.test(Q) && !s.cm) return foot();
    if (/in inches and in|≈|is about (cm|inches)(?! long)|bigger number|number bigger/.test(Q)) return both();
    if (/\bdraw a line \d/.test(Q)) { const c = draw(); if (c) return c; }
    const many = labels(); if (many) return many;
    if (!/\d{6,}|012345|01234/.test(Q) || eqm && !/find the length/.test(Q)) { const c = conv(); if (c || eqm) return c; } else if (/number line|how many millimeters are in 1 /.test(Q)) return conv();
    if (/\bdraw a line\b/.test(Q)) return draw();
    if (/how long|length|how tall|measure the|mark the arrow|where does|the line is|(line|strip|ribbon|pencil|crayon|stick|straw|spoon|eraser) (does|is|to|starts)|number is at|pencil is cm/.test(Q)) return read();
    return null;

    function base(x) { return Object.assign({ u, d, L: Lf(en), objs: [{ a: st, b: en, k: shape }] }, x); }
    function read() {
      const mmQ = s.cm && s.mm, fr = R3(len % 1), W = Math.floor(len + 1e-9), near = /nearest (cm|centimeter|inch(?! ?\d))/.test(Q.replace(/nearest (half|quarter) inch/g, '')) || /about (cm|\d+ (cm|inch))/.test(Q) && fr > 0, S = [], from0 = st === 0;
      const cap = obj[0].toUpperCase() + obj.slice(1);
      let ansT, ansH, chk;
      if (near && fr) { const r = Math.round(len); ansT = `about ${W1(r)}`; chk = inA(r); }
      else if (s.cm && fr) { const mm = Math.round(len * 10); if (!s.mm && !mmQ) return null; const inMM = !/ mm = |cm and mm|cm mm = mm/.test(Q) && (/^\s*\d+ mm/.test(A) || /(is|line is) mm|in millimeters|\d mm long/.test(Q)) && !/\bcm\b/.test(A); ansT = inMM ? `${mm} mm` : `${W} cm ${/cm and mm/.test(Q) ? 'and ' : ''}${mm % 10} mm`; chk = inA(mm) || inA(W) && inA(mm % 10); }
      else if (/(?<!and )in millimeters|mm mm| mm $/.test(Q) && !/centimeters and millimeters.* cm /.test(Q) && s.cm) { ansT = `${len * 10} mm`; chk = inA(len * 10); }
      else if (!s.cm && fr) { ansH = fH(len, d, u); ansT = ftx(s, len) + ' inches'; const p = W3.parts(len, d); chk = I.exact ? new RegExp(`${p.w || ''} ?(${p.n}/${p.d}|${p.n * 2}/${p.d * 2})`).test(A) : inA(p.w) || new RegExp(`${p.w}${p.n}${p.d}`).test(how); }
      else { ansT = W1(len); chk = inA(len) || !from0 && inA(en); }
      if (!chk && (I.exact || /\d/.test(how))) return null;
      // a claim: the number somebody says
      let ver = '', cl = null, tail = ''; if (TF || I.claim) { const Q1 = Q.replace(/\d{5,} ?(cm|mm|in(?:ches)?)?/g, ' '), gt = /my (\w+) is longest\. it goes to (\d+)/.exec(Q1); if (gt) { const z = /the (\w+) is (\d+) cm/.exec(all); if (!z || +z[2] <= len) return null; tail = ` The ${z[1]} is ${z[2]} cm, so the ${z[1]} is longer.`; } const m = gt ? { n: +gt[2], u: u } : ms((Q1.match(/says?[:,]? ?.*/) || [Q1])[0])[0]; if (!m) return null; cl = m.u === 'mm' ? m.n / 10 : m.n; if (/cm and (\d) mm/.test(Q)) cl += +/cm and (\d) mm/.exec(Q)[1] / 10; const v = near ? Math.round(len) : len, ok = Math.abs(cl - v) < 1e-6; if (!okA(ok)) return null; ver = ok ? 'Yes' : 'No'; ver = verdict(ok); }
      const mmMode = / mm$/.test(ansT) && !/cm/.test(ansT), ed = v => s.cm ? R3(v) : v % 1 ? W3.fracH(v, d, '') : v, aa = ansH ? spn('a')(ansH) : a(ansT);
      S.push({ say: from0 ? `The ${obj} starts at ${y('0')}. Good. We start at 0.` : `The ${obj} starts at ${y(st % 1 ? `${Math.round(st * 10)} mm` : String(st))}, not at 0.`, D: base({ ga: 1 }) });
      if (near && fr) {
        const lo = Math.floor(en), hi = lo + 1; S.push({ say: `Look at the end. It is between ${o(String(lo))} and ${g(String(hi))}.`, D: base({ ga: !from0, gb: 1, near: [lo, hi] }) }); const r = en - lo < 0.5 ? lo : hi;
        S.push({ say: `It is closer to ${a(String(r))}.${from0 ? '' : ` ${r} − ${st} = ${r - st}.`} The ${obj} is ${aa} long.${ver ? ` ${a(ver)}.` : ''}` + SM.end('The nearest number is the one with the smaller gap.', `The ${obj} is <b>${ansT}</b>.`), D: base({ ga: !from0, gb: 1, near: [lo, hi], pick: r, ans: ansT }) });
      } else {
        S.push({ say: `Count the spaces${from0 ? '' : `, not the marks`}: ${o(mmMode ? cnt(W, 10) + (W ? ' mm' : '') : cnt(W, 1))}.`.replace(': <span class="dm-o"></span>', ''), D: base({ ga: !from0, blk: { n: W, k: mmMode ? 10 : 1 } }) });
        if (fr) S.push({ say: s.cm ? `Count the small spaces ${W ? 'that are left' : ''}: ${g(`${Math.round(fr * 10)} mm`)}. Each small space is 1 mm.` : (() => { const p = W3.parts(fr, d); return `The end is after ${W}. Each inch is cut into ${d} equal parts. Count ${p.d === d ? p.n : Math.round(fr * d)} more: ${spn('g')(W3.fracH(fr, d, 'inch'))}.`; })(), D: base({ ga: !from0, gb: 1, blk: { n: W, k: mmMode ? 10 : 1, r: fr } }) });
        const sum = !from0 && !(fr && s.cm) ? `${ed(en)} − ${st} = ${spn('a')(ed(len))}. ` : mmMode && fr ? `${W * 10} + ${Math.round(fr * 10)} = ${a(String(Math.round(len * 10)))}. ` : from0 && !fr ? `It ends at ${mmMode ? `${len} cm` : ed(len)}. ` : '';
        S.push({ say: `${sum}The ${obj} is ${aa} long.${ver ? ` ${cl !== len ? `Not ${/mm/.test(ansT) && !/cm/.test(ansT) ? `${R3(cl * 10)} mm` : W1(cl)}.${tail} ` : ''}${a(ver)}.` : ''}${/cm mm = mm/.test(Q) && fr ? ` ${W * 10} + ${Math.round(fr * 10)} = ${a(`${Math.round(len * 10)} mm`)}.` : ''}` + SM.end(from0 ? 'It starts at 0, so the end tells the length.' : 'We count the spaces from start to end.', `The ${obj} is <b>${ansH || ansT}</b> long.`), D: base({ ga: !from0, gb: 1, blk: { n: W, k: mmMode ? 10 : 1, r: fr }, ans: ansT }) });
      }
      return { kind: from0 ? 'read' : 'not from 0', eq: dn => ver ? `${EQW((/T|F/.test(ver) ? z => z.replace('Is it', 'It is').replace('?', ':') : z => z)(`Is it ${cl % 1 ? `${Math.round(cl * 10)} mm` : / mm$/.test(ansT) && !/cm/.test(ansT) ? `${cl * 10} mm` : W1(cl)}?`))}${TK.EQ.a(ver, dn)}` : EQH(cap, ansH || ansT, dn, ansH), steps: S };
    }
    // A, B and C: their lengths are the data in the slide's picture (kept in the answer), or in the words
    function labels() {
      let L = []; const t = I.answer.replace(/(\d) (\d)\/(\d)/g, (z, w, n, q) => String(+w + n / q)), U = m => /^mm/.test(m || '') ? 0.1 : 1;
      if (/abc|\bab\b|ab\d|a b|measure both|arrow|each object|a \(green\)/.test(Q.replace(/\s+/g, ' ')) && !/how much longer/.test(Q)) {
        const re = /(?:^|[\s·;,(.])([A-C])(?: (?!is longer)(?:[a-z]+ )?)?(?::| =| is)? ?(\d+(?:\.\d+)?)(?: (cm|mm|in|inches)\b)?(?: and (\d+) mm)?/g; let m; while ((m = re.exec(t))) if (!L.some(x => x.n === m[1])) L.push({ n: m[1], v: R3(m[2] * U(m[3]) + (m[4] ? m[4] / 10 : 0)), w: m[4] ? `${m[2]} cm and ${m[4]} mm` : m[3] === 'mm' ? `${m[2]} mm` : '' });
        if (!L.length && /measure both|which line|which ribbon/.test(Q)) { const M = ms(/measure both/.test(Q) ? Q.replace(/\d{5,} ?cm/g, ' ') : A).filter(x => x.u === 'cm').slice(0, 2); if (M.length === 2) { const big = /circle|which/.test(Q) && /^\s*b\b/.test(A); if (/measure both/.test(Q)) L = M.map((x, i) => ({ n: 'AB'[i], v: x.n, w: '' })); else if (big && M[0].n > M[1].n) L = [{ n: 'A', v: M[1].n, w: '' }, { n: 'B', v: M[0].n, w: '' }]; } }
      } else if (/(write <, > or =|which is longer\? circle|circle the longer)\D* (\d+) (cm|mm) ?(\d+) (cm|mm) ?$/.test(Q.replace(/ ;/g, '')) && s.cm) { L = ms(Q).map(x => ({ n: `${x.n} ${x.u}`, v: x.u === 'mm' ? x.n / 10 : x.n, w: `${x.n} ${x.u}`, self: 1 }));
      } else if (/order the|which is longer|longest\./.test(Q) || /longer than \d+ cm/.test(Q) && /circle all/.test(Q)) {
        const uu = s.cm ? 'cm' : 'inch'; const M = ms(Q.replace(/longer than \d+ cm/, '')).filter(x => x.u.startsWith(uu) || x.u === 'inches' && !s.cm); if (M.length < 2 || ms(Q).some(x => /^(m|foot|feet|mm)$/.test(x.u))) return null; L = M.map(x => ({ n: W1(x.n), v: x.n, w: '', self: 1 }));
      } else return null;
      L.sort((p, q) => p.self ? 0 : p.n < q.n ? -1 : 1); const mx = Math.max(...L.map(x => x.v)); if (L.length < 1 || L.length > 4 || mx > (s.cm ? 30 : 12) || !L.length || L.length === 1 && !/arrow/.test(Q)) return null;
      const lab = x => x.w || (!s.cm && x.v % 1 ? `${ftx(s, x.v)} inches` : W1(x.v)), hl = x => !s.cm && x.v % 1 ? fH(x.v, d, u) : lab(x), Dn = x => Object.assign({ u, d: L.some(z => z.v % 1) ? (s.cm ? 10 : d) : d, L: Lf(mx) }, x), O = (k, xs) => (xs || L).map((x, i) => ({ a: 0, b: x.v, k: 'ribbon', n: x.self ? '' : x.n, t: x.self ? x.n : L.indexOf(x) < k ? lab(x) : '', c: 'ogpy'[L.indexOf(x)] })), S = [];
      const sg = /[<>=]/.test(Q) && /<, >/.test(Q), ord = /order/.test(Q), self = L[0].self, abt = /nearest/.test(Q) ? 'about ' : '';
      S.push({ say: self ? 'Draw each length on 1 ruler. Start each one at 0.' : /arrow/.test(Q) ? `The ruler starts at ${y('0')}. Follow each length to its end.` : `Each one starts at ${y('0')}. So look at where it ends.`, D: Dn({ objs: O(0), ga: 1 }) });
      if (!self) L.forEach((x, i) => S.push({ say: `${x.n} ends at ${s.cm || !(x.v % 1) ? R3(x.v) : W3.fracH(x.v, d, '')}. So ${x.n} is ${abt}${spn(sg || ord ? 'ogpy'[i] : 'a')(hl(x))}.${x.w && /mm/.test(x.w) && x.v % 1 ? ' Each small space is 1 mm.' : ''}`, D: Dn({ objs: O(i + 1), at: i }) }));
      let fin = '', res = L.map(x => `${x.n}: ${lab(x)}`).join(', '), win = null, objs = O(L.length), why = 'Each one starts at 0, so the end tells the length.', echo = 'Start at <b>0</b>. Read the <b>end</b>.', num = 0;
      if (sg) { const op = L[0].v > L[1].v ? '>' : L[0].v < L[1].v ? '<' : '='; if (I.exact && !A.includes(op)) return null; fin = `${R3(L[0].v)} ${op} ${R3(L[1].v)}. So ${a(`${lab(L[0])} ${op} ${lab(L[1])}`)}.`; res = `${lab(L[0])} ${op} ${lab(L[1])}`; win = [L[0].v > L[1].v ? 0 : 1]; echo = `<b>${lab(L[0])}</b> is ${op === '>' ? 'longer' : 'shorter'} than <b>${lab(L[1])}</b>.`; why = 'The longer one ends farther along.'; }
      else if (ord) { const down = /longest\. |with the longest|greatest/.test(Q), X = L.slice().sort((p, q) => down ? q.v - p.v : p.v - q.v); res = X.map(x => x.n).join(', '); objs = O(L.length, X); num = 1; fin = `Put them in order. ${down ? 'Longest' : 'Shortest'} first: ${a(res)}.`; why = 'The shorter one ends sooner.'; echo = `<b>${X[0].n}</b> comes first.`; }
      else if (/longer than (\d+)/.test(Q) && self) return null;
      else if (/longer|longest/.test(Q)) { const X = L.filter(x => x.v === mx); if (X.length > 1) return null; win = [L.indexOf(X[0])]; fin = `${a(X[0].n)} goes ${L.length > 2 ? 'farthest' : 'farther'}. ${a(X[0].n)} is ${L.length > 2 ? 'the longest' : 'longer'}.`; res = X[0].n; if (!new RegExp(`\\b${X[0].n.toLowerCase()}\\b`).test(all)) return null; why = L.length > 2 ? 'All start at 0. The longest one ends last.' : 'Both start at 0. The longer one ends last.'; echo = `<b>${X[0].n}</b> is ${L.length > 2 ? 'the longest' : 'longer'}.`; }
      if (fin) S.push({ say: fin + SM.end(why, echo), D: Dn({ objs, win, num, was: num ? L.map(x => x.n) : null }) }); else S[S.length - 1].say += SM.end(why, echo);
      return { kind: 'many', eq: dn => fin ? `${EQW(sg ? 'A and B' : ord ? 'In order' : 'Longer')}${TK.EQ.op(':')}${TK.EQ.a(res, dn)}` : EQW(`Read ${L.length > 2 ? 'A, B and C' : L.length > 1 ? 'A and B' : 'A'}`), steps: S };
    }
    function draw() {
      const v = len; if (!s.cm && !Number.isInteger(v) || st) return null; const mm = Math.round(v * 10), W = Math.floor(v + 1e-9), t = Q.match(/draw a line (\d+) (cm|mm)/); if (!t || (t[2] === 'mm' ? +t[1] !== mm : +t[1] !== W)) return null;
      const w = t[2] === 'mm' ? `${mm} mm` : mm % 10 ? `${W} cm and ${mm % 10} mm` : `${v} cm`, B = (e, x) => Object.assign({ u, d, L: Lf(v), objs: e ? [{ a: 0, b: e, k: 'line' }] : [] }, x);
      return { kind: 'draw', eq: () => `${EQW('Draw')}${TK.EQ.g(w)}`, steps: [
        { say: `We want ${y(w)}.${t[2] === 'mm' ? ` 10 mm = 1 cm, so find ${g(mm % 10 ? `${W} cm and ${mm % 10} mm` : `${W} cm`)}.` : ''} Put a dot at ${o('0')}.`, D: B(0, { dot: [0] }) },
        { say: `Find ${W}${mm % 10 ? `, then count ${mm % 10} small marks` : ''} on the ruler. Put a dot there.`, D: B(0, { dot: [0, v], blk: { n: W, k: t[2] === 'mm' ? 10 : 1, r: R3(v % 1) } }) },
        { say: `Join the dots. The line is ${a(w)} long.` + SM.end('The line goes from 0 to the length we want.', `Start at <b>0</b>. Stop at <b>${w}</b>.`), D: B(v, { dot: [0, v], ans: w }) }] };
    }
    function conv() {
      if (!s.cm) return null; const m = /is (\d+) (mm) the same/.exec(Q) || eqm || /find (\d+) (cm|mm) in/.exec(Q) || /make (\d+) (cm)/.exec(Q) || /is (\d+) (mm) the same/.exec(Q) || (TF ? /()(?<!\d )\b(\d+) cm (\d+) mm = \d+ mm/.exec(Q) : null) || /^ (?:.*\D)?(\d+) (cm|mm) (?:long|= cm)/.exec(Q); let n = 0, un = 'cm', two = false;
      if (/how many (mm|millimeters) are in 1 cent/.test(Q) || /1 cm = mm/.test(Q)) n = 1; else if (!m) return null; else if (m[1] === '') { n = m[2] * 10 + +m[3]; un = 'mm'; two = true; } else { n = +m[1]; un = m[2]; two = /mm = cm ?(and )?mm|the same length/.test(Q); }
      const mm = un === 'mm' ? n : n * 10, cm = mm / 10, W = Math.floor(cm); if (!n || cm > 15 || cm > s.len) return null; const r = mm % 10; if (r && !two && un === 'mm' && !/true/.test(Q)) return null;
      const up = un === 'cm', ansT = up ? `${mm} mm` : r ? `${W} cm ${/cm and mm/.test(Q) ? 'and ' : ''}${r} mm` : `${W} cm`; if (I.exact || /\d/.test(how) ? up ? !inA(mm) : !inA(W) : 0) return null;
      const more = /which is longer|circle the longer|longer (length|animal)/.test(Q), B = x => Object.assign({ u, d: 10, L: Lf(cm), objs: [{ a: 0, b: cm, k: 'line' }] }, x);
      let cl = ''; if (TF) { const k = /(\d+) mm (?:=|the same length as) (\d+) cm(?: and)?(?: (\d+) mm)?/.exec(Q) || (z => z && [0, z[3], z[1], z[2]])(/(\d+) cm(?: (\d+) mm)? = (\d+) mm/.exec(Q)); if (!k) return null; const ok = +k[1] === k[2] * 10 + +(k[3] || 0); if (!okA(ok)) return null; cl = ` ${a(verdict(ok))}.`; }
      let cmp = ''; if (more) { const z = ms(Q).filter(x => /^(cm|mm)$/.test(x.u) && !(x.u === un && x.n === n)).map(x => ({ v: x.u === 'mm' ? x.n : x.n * 10, t: `${x.n} ${x.u}` }))[0]; if (!z || z.v === mm) return null; const big = z.v > mm ? z.t : `${n} ${un}`; cmp = ` ${mm} mm ${mm > z.v ? '>' : '<'} ${z.v} mm. So ${a(big)} is longer.`; }
      return { kind: 'cm and mm', eq: dn => `${TK.EQ.g(`${n} ${un}`)}${TK.EQ.op('=')}${TK.EQ.a(ansT, dn)}`, steps: n === 1 ? [
        { say: `This line is ${o('1 cm')}. Look inside it.`, D: B({ L: 1, ga: 1 }) }, { say: `Count the small spaces: ${g('1, 2, 3 ... 10')}. Each one is 1 mm.`, D: B({ L: 1, tiny: 1 }) }, { say: `1 cm = ${a('10 mm')}.` + SM.end('10 small spaces make 1 cm.', '<b>1</b> cm is <b>10</b> mm.'), D: B({ L: 1, tiny: 1, ans: '10 mm' }) }] : [
        { say: `Find ${y(`${n} ${un}`)} on the ruler. 1 cm = 10 mm.`, D: B({ ga: 1 }) },
        { say: up ? `Count each cm as 10 mm: ${o(cnt(W, 10))}.` : `Count in 10s: ${o(cnt(W, 10))}. That is ${o(W + ' cm')}.`, D: B({ blk: { n: W, k: 10 } }) },
        r ? { say: `Then ${g(r + ' mm')} more.`, D: B({ blk: { n: W, k: 10, r: r / 10 } }) } : null,
        { say: `${up ? `${n} × 10 = ${a(String(mm))}. ` : r ? '' : `${mm} ÷ 10 = ${a(String(W))}. `}So ${n} ${un} = ${a(ansT)}.${cmp}${cl}` + SM.end('1 cm is 10 mm.', `<b>${n} ${un}</b> is <b>${ansT}</b>.`), D: B({ blk: { n: W, k: 10, r: r / 10 }, ans: ansT }) }].filter(Boolean) };
    }
    function foot() {
      if (!inA(12) && !/foot/.test(all) || /door|feet (long|tall)|2 feet/.test(Q)) return null; const back = /12 inches (is the|long)/.test(Q), B = x => Object.assign({ u, d: 1, L: 12, objs: [{ a: 0, b: 12, k: 'ribbon' }] }, x), r = back ? '1 foot' : '12 inches';
      return { kind: 'foot', eq: dn => `${TK.EQ.g(back ? '12 inches' : '1 foot')}${TK.EQ.op('=')}${TK.EQ.a(r, dn)}`, steps: [{ say: back ? `This is ${y('12 inches')} long. Start at 0.` : `This ruler is ${y('1 foot')} long. Start at 0.`, D: B({ ga: 1 }) }, { say: `Count the inches: ${o(cnt(12, 1))}.`, D: B({ blk: { n: 12, k: 1 } }) }, { say: `${back ? '12 inches' : '1 foot'} = ${a(r)}.` + SM.end('There are 12 equal inches in 1 foot.', '<b>1</b> foot is <b>12</b> inches.'), D: B({ blk: { n: 12, k: 1 }, ans: r }) }] };
    }
    function both() {
      const toIn = s.cm, inch = toIn ? len / 2.5 : len; if (st || !Number.isInteger(R3(inch)) || inch > 12) return null; const cm = toIn ? len : /≈|is about/.test(Q) ? inch * 2.5 : Math.round(inch * 2.54), bg = /bigger/.test(Q), uL = Math.ceil(inch) + 1;
      if (!bg && I.exact && !(inA(toIn ? inch : cm) || inA(cm))) return null; const B = x => Object.assign({ u: 'in', d: 1, L: uL, objs: [{ a: 0, b: inch, k: shape === 'line' ? 'ribbon' : shape }] }, x), nm = obj === 'ribbon' || /≈|is about/.test(Q) ? 'bar' : obj, it = /\bbook\b/.test(Q) ? 'book' : nm;
      const S1 = { say: `Read the inches on top. The ${it} is ${toIn ? a(`${inch} inches`) : o(`${inch} inches`)}.`, D: B({ blk: { n: inch, k: 1 } }) }, S2 = c2 => ({ say: `Now read the centimeters below. It is about ${toIn ? y(`${cm} cm`) : c2(`${cm} cm`)}.`, D: B({ blk: toIn ? null : { n: inch, k: 1 }, cm2: cm }) });
      const L = toIn ? [Object.assign(S2(y), { say: `Find ${y(`${cm} cm`)} on the centimeter ruler.` }), Object.assign(S1, { say: `Look up at the inches. Count: ${o(cnt(inch, 1))}.`, D: B({ blk: { n: inch, k: 1 }, cm2: cm }) })] : [{ say: `Start at ${y('0')}.${/≈|is about/.test(Q) ? ' 1 inch is about 2.5 cm.' : ` The same ${it} can have 2 numbers.`}`, D: B({ ga: 1 }) }, S1, S2(g)];
      if (bg) L.push({ say: `${cm} is more than ${inch}. The ${/inches and in centimeters/.test(Q) ? '' : 'number of '}${a('centimeters')} ${/inches and in centimeters/.test(Q) ? 'give the bigger number' : 'is bigger'}.` + SM.end('Centimeters are smaller, so we need more of them.', 'Smaller unit, <b>bigger</b> number.'), D: B({ blk: { n: inch, k: 1 }, cm2: cm, ans: `${inch} in, about ${cm} cm` }) });
      else L.push({ say: `So ${toIn ? `${cm} cm is about ${a(`${inch} inches`)}` : `it is ${a(`${inch} inches`)}, or about ${a(`${cm} cm`)}`}.` + SM.end('Centimeters are smaller, so we need more of them.', `<b>${inch}</b> inches is about <b>${cm}</b> cm.`), D: B({ blk: { n: inch, k: 1 }, cm2: cm, ans: `${inch} in, about ${cm} cm` }) });
      return { kind: 'both units', eq: dn => bg ? `${EQW('Bigger number')}${TK.EQ.op(':')}${TK.EQ.a('centimeters', dn)}` : toIn ? `${TK.EQ.g(`${cm} cm`)}${TK.EQ.op('≈')}${TK.EQ.a(`${inch} inches`, dn)}` : /≈|is about/.test(Q) ? `${TK.EQ.g(`${inch} inches`)}${TK.EQ.op('≈')}${TK.EQ.a(`${cm} cm`, dn)}` : `${EQW('Length')}${TK.EQ.op('=')}${TK.EQ.a(`${inch} in, about ${cm} cm`, dn)}`, steps: L };
    }
    function ops(Qx) {
      const m = /(\d+(?:\.\d+)?) (cm|mm) ?([+-]) ?(\d+(?:\.\d+)?) (cm|mm)(?: = (\d+) (cm|mm))?/.exec(Qx || Q), c = (n, k) => k === 'mm' ? n / 10 : +n, x = c(m[1], m[2]), z = c(m[4], m[5]), add = m[3] === '+', r = R3(add ? x + z : x - z); if (/true false.*true false/.test(Q) || Math.max(x, r) > 15 || r <= 0 || !inA(r)) return null;
      let v = ''; if (TF) { const k = /= (\d+) (cm|mm)/.exec(Q); if (!k) return null; const ok = c(k[1], k[2]) === r; if (!okA(ok)) return null; v = ` ${a(verdict(ok))}.`; }
      const B = w => Object.assign({ u, d: 10, L: Lf(Math.max(x, r)) }, w), ch = [[m[1], m[2], x], [m[4], m[5], z]].filter(t => t[1] === 'mm').map(t => `${t[0]} mm = ${g(`${t[2]} cm`)}`), A1 = { a: 0, b: x, k: 'ribbon', c: 'o', t: `${x} cm` }, t2 = add ? { a: x, b: r, k: 'ribbon', c: 'g', t: `${z} cm`, row: 0 } : { a: r, b: x, k: 'ribbon', c: 'g', t: `− ${z} cm`, cut: 1 };
      return { kind: 'join', eq: dn => `${TK.EQ.g(`${m[1]} ${m[2]}`)}${TK.EQ.op(add ? '+' : '−')}${TK.EQ.g(`${m[4]} ${m[5]}`)}${TK.EQ.op('=')}${TK.EQ.a(`${r} cm`, dn)}`, steps: [
        ch.length ? { say: `Use the same unit. 10 mm = 1 cm, so ${ch.join(' and ')}.`, D: B({ objs: [], blk: { n: [x, z][m[2] === 'mm' ? 0 : 1], k: 10 } }) } : null, { say: `Put ${o(`${x} cm`)} on the ruler. Start at 0.`, D: B({ objs: [A1], ga: 1 }) },
        { say: add ? `Put ${g(`${z} cm`)} next to it. Start where the first one ends.` : `Cut off ${g(`${z} cm`)} from the end.`, D: B({ objs: add ? [A1, t2] : [A1, t2] }) }, { say: `It ends at ${r}. ${x} ${add ? '+' : '−'} ${z} = ${a(String(r))}. It is ${a(`${r} cm`)}.${v}` + SM.end('We changed to the same unit first.', `<b>${x}</b> ${add ? 'plus' : 'minus'} <b>${z}</b> is <b>${r}</b>.`), D: B({ objs: [A1, t2], gv: r, ans: `${r} cm` }) }].filter(Boolean) };
    }
    // one line is some mm shorter than another
    function less() {
      const m = /line: (\d+) cm and (\d+) mm\. \w+(?:'s)? line is (\d+) mm (shorter|longer)/.exec(Q); if (!m || !s.cm) return null; const x = +m[1] * 10 + +m[2], k = +m[3], sh = m[4] === 'shorter', r = sh ? x - k : x + k, w = `${Math.floor(r / 10)} cm and ${r % 10} mm`; if (!inA(r) || r > 140) return null;
      const B = z => Object.assign({ u, d: 10, L: Lf(Math.max(x, r) / 10) }, z), A1 = e => ({ a: 0, b: e / 10, k: 'ribbon', c: 'o', t: `${e} mm` }), A2 = sh ? { a: r / 10, b: x / 10, k: 'ribbon', c: 'g', cut: 1 } : { a: x / 10, b: r / 10, k: 'ribbon', c: 'g', row: 0 };
      return { kind: 'join', eq: dn => `${TK.EQ.g(`${x} mm`)}${TK.EQ.op(sh ? '−' : '+')}${TK.EQ.g(`${k} mm`)}${TK.EQ.op('=')}${TK.EQ.a(`${r} mm`, dn)}`, steps: [{ say: `Start with ${y(`${m[1]} cm and ${m[2]} mm`)}. 1 cm = 10 mm, so that is ${o(`${x} mm`)}.`, D: B({ objs: [A1(x)], ga: 1 }) }, { say: `${sh ? 'Cut off' : 'Put on'} ${g(`${k} mm`)} ${sh ? 'from' : 'at'} the end.`, D: B({ objs: [A1(sh ? r : x), A2].map((q, i) => i || !sh ? q : Object.assign(q, { t: '?' })) }) },
        { say: `${x} ${sh ? '−' : '+'} ${k} = ${a(String(r))}. ${r} mm is ${a(w)}.` + SM.end('We changed to the same unit first.', `<b>${r}</b> mm is <b>${w}</b>.`), D: B({ objs: [A1(sh ? r : x), A2], gv: r / 10, ans: `${r} mm` }) }] };
    }
    // a ribbon cut into equal pieces
    function pieces() {
      const m = /(\d+) cm ribbon is cut into pieces\. each piece is (\d+) cm/.exec(Q); if (!m || !s.cm) return null; const t = +m[1], k = +m[2], n = t / k; if (!Number.isInteger(n) || n > 10 || t > 30 || !inA(n)) return null;
      const B = z => Object.assign({ u, d: 1, L: t }, z), P = c => Array.from({ length: c }, (_, i) => ({ a: i * k, b: (i + 1) * k, k: 'ribbon', c: i % 2 ? 'g' : 'o', t: c === 1 ? `${k} cm` : String(i + 1), row: 0 }));
      return { kind: 'pieces', eq: dn => `${TK.EQ.g(t)}${TK.EQ.op('÷')}${TK.EQ.g(k)}${TK.EQ.op('=')}${TK.EQ.a(`${n} pieces`, dn)}`, steps: [{ say: `The ribbon is ${y(`${t} cm`)} long. It starts at 0 and ends at ${t}.`, D: B({ objs: [{ a: 0, b: t, k: 'ribbon', t: `${t} cm` }], ga: 1 }) }, { say: `Cut ${o('1 piece')}. It is ${o(`${k} cm`)} long.`, D: B({ objs: P(1), ga: 1 }) }, { say: `Keep cutting every ${k} cm: ${g(Array.from({ length: n }, (_, i) => (i + 1) * k).join(', '))}.`, D: B({ objs: P(n), pcs: 1 }) },
        { say: `Count the pieces: ${cnt(n, 1)}. ${t} ÷ ${k} = ${a(`${n} pieces`)}.` + SM.end(`${n} groups of ${k} make ${t}.`, `${t} divided by ${k} is <b>${n}</b>.`), D: B({ objs: P(n), win: P(n).map((_, i) => i) }) }] };
    }
    // equal intervals: the marks between the ends are 1 fewer
    function marks() {
      const m = /(?:into|want) (\d+) equal intervals/.exec(Q); if (!m || !/how many marks|i drew marks/.test(Q)) return null; const n = +m[1]; if (n < 2 || n > 10 || !inA(n - 1)) return null; const B = z => Object.assign({ nl: n, objs: [], L: 1 }, z);
      return { kind: 'marks', eq: dn => `${TK.EQ.g(n)}${TK.EQ.op('−')}${TK.EQ.g(1)}${TK.EQ.op('=')}${TK.EQ.a(`${n - 1} marks`, dn)}`, steps: [{ say: `The line goes from ${y('0')} to ${y('1')}. We want ${o(`${n} equal intervals`)}.`, D: B({}) }, { say: `An interval is a space. Make ${n} equal spaces: ${o(cnt(n, 1))}.`, D: B({ sp: 1 }) }, { say: 'Draw a mark where 2 spaces meet.', D: B({ sp: 1, mk: 1 }) },
        { say: `Count the marks between 0 and 1: ${cnt(n - 1, 1)}. We draw ${a(`${n - 1} mark${n > 2 ? 's' : ''}`)}.` + SM.end('0 and 1 have marks already, so we need 1 fewer mark than spaces.', `<b>${n}</b> spaces, <b>${n - 1}</b> marks.`), D: B({ sp: 1, mk: 2 }) }] };
    }
    function rect() {
      const m = /draw a rectangle (\d+) cm long and (\d+) cm wide/.exec(Q); if (!m || !s.cm) return null; const w = +m[1], h = +m[2]; if (w > 10 || h > 4 || h >= w) return null; const B = z => Object.assign({ u, d: 10, L: Math.max(w + 2, h * 3), objs: [], rect: [w, h] }, z);
      return { kind: 'draw', eq: () => `${EQW('Draw')}${TK.EQ.g(`${w} cm by ${h} cm`)}`, steps: [{ say: `Put the ruler down. Draw a line from 0 to ${w}. It is ${o(`${w} cm`)} long.`, D: B({ rs: 1 }) }, { say: `Turn the ruler. At each end, draw a line ${g(`${h} cm`)} up. Make square corners.`, D: B({ rs: 2 }) }, { say: `Join the 2 tops. The top is ${w} cm too. The rectangle is ${a(`${w} cm by ${h} cm`)}.` + SM.end('Opposite sides of a rectangle are equal.', `<b>${w}</b> cm long and <b>${h}</b> cm wide.`), D: B({ rs: 3 }) }] };
    }
    // 2 lines in different units: which is longer, and how much
    function two() {
      const m = /line a is (\d+) (cm|mm) long\. line b is (\d+) (cm|mm) long\. which line is longer\? how much longer/.exec(Q); if (!m || !s.cm) return null; const c = (n, k) => k === 'mm' ? +n : n * 10, p = c(m[1], m[2]), q = c(m[3], m[4]), mx = Math.max(p, q), df = Math.abs(p - q), w = p > q ? 'A' : 'B'; if (!df || !inA(df) || mx > 150) return null;
      const B = z => Object.assign({ u, d: 10, L: Lf(mx / 10) }, z), O = (n, v, t, k) => ({ a: 0, b: v / 10, k: 'ribbon', n, t, c: k }), ob = z => [O('A', p, z ? `${p} mm` : `${m[1]} ${m[2]}`, 'o'), O('B', q, z ? `${q} mm` : `${m[3]} ${m[4]}`, 'g')];
      return { kind: 'many', eq: dn => `${EQW('Longer')}${TK.EQ.op(':')}${TK.EQ.a(`${w}, by ${df} mm`, dn)}`, steps: [{ say: `Draw both lines on 1 ruler. A is ${o(`${m[1]} ${m[2]}`)}. B is ${g(`${m[3]} ${m[4]}`)}.`, D: B({ objs: ob(0), ga: 1 }) }, { say: `Use the same unit. 1 cm = 10 mm, so ${m[2] === 'cm' ? `A is ${o(`${p} mm`)}` : `B is ${g(`${q} mm`)}`}.`, D: B({ objs: ob(1), at: m[2] === 'cm' ? 0 : 1 }) }, { say: `${a(`Line ${w}`)} is longer. ${mx} − ${mx - df} = ${df}, so it is ${a(`${df} mm`)} longer.` + SM.end('With the same unit, we can subtract.', `Line <b>${w}</b> is <b>${df}</b> mm longer.`), D: B({ objs: ob(1), win: [w === 'A' ? 0 : 1] }) }] };
    }
    function circle() {
      const m = /(radius|diameter) is (\d+) cm/.exec(Q); if (!m) return null; const n = +m[2], rad = m[1] === 'radius', r = rad ? 2 * n : n / 2; if (!inA(r) && I.exact || Math.max(n, r) > 18) return null; const dia = Math.max(n, r), h = dia / 2, B = w => Object.assign({ u, d: 2, L: Lf(dia) }, w), half = i => ({ a: i * h, b: (i + 1) * h, k: 'ribbon', c: i ? 'g' : 'o', t: `${h} cm`, row: 0 });
      return { kind: 'circle', eq: dn => `${EQW(rad ? 'Diameter' : 'Radius')}${TK.EQ.op('=')}${TK.EQ.a(`${r} cm`, dn)}`, steps: rad ? [{ say: `1 radius is ${y(`${n} cm`)}. It goes from the center to the edge.`, D: B({ objs: [half(0)], ga: 1 }) }, { say: `The diameter goes all the way across. That is ${g('2 radii')}.`, D: B({ objs: [half(0), half(1)] }) }, { say: `2 × ${n} = ${a(String(r))}. The diameter is ${a(`${r} cm`)}.` + SM.end('The diameter is 2 times the radius.', `2 times <b>${n}</b> is <b>${r}</b>.`), D: B({ objs: [half(0), half(1)], gv: r, ans: `${r} cm` }) }]
        : [{ say: `The diameter is ${y(`${n} cm`)}. It goes all the way across.`, D: B({ objs: [{ a: 0, b: n, k: 'ribbon', c: 'o', t: `${n} cm` }], ga: 1 }) }, { say: 'Cut it into 2 equal parts at the center.', D: B({ objs: [half(0), half(1)].map(x => Object.assign(x, { t: '?' })) }) }, { say: `${n} ÷ 2 = ${a(String(r))}. The radius is ${a(`${r} cm`)}.` + SM.end('The radius is half of the diameter.', `Half of <b>${n}</b> is <b>${r}</b>.`), D: B({ objs: [half(0), half(1)].map(x => Object.assign({}, x, { t: `${h} cm` })), gv: r, ans: `${r} cm` }) }] };
    }
  }
  const tx = (t, x, yy, fs, c, an, dt) => `<text x="${x.toFixed(1)}" y="${(yy + 1).toFixed(1)}" font-size="${fs.toFixed(1)}" font-weight="800" fill="${c || INK}" text-anchor="${an || 'middle'}" dominant-baseline="middle"${dt || ''}>${esc(t)}</text>`;
  const fit = (t, w, m) => Math.max(14, Math.min(m, w / (String(t).length * 0.58 + 0.3)));
  function drawDm(ctx, Z) {
    if (Z.nl) { const n = Z.nl, W = 520 / n, x = i => 40 + i * W; let g = ''; if (Z.sp) for (let i = 0; i < n; i++) g += `<g data-bk="${i}"><rect x="${x(i)}" y="70" width="${W}" height="60" fill="${i % 2 ? '#ffe9d3' : CO.o[0]}" stroke="none"/>${tx(String(i + 1), x(i) + W / 2, 100, 36)}</g>`; g += `<line x1="40" y1="140" x2="560" y2="140" stroke="${INK}" stroke-width="7"/>`; [0, n].forEach(i => { g += `<line x1="${x(i)}" y1="108" x2="${x(i)}" y2="172" stroke="${INK}" stroke-width="7"/>${tx(i ? '1' : '0', x(i), 202, 40)}`; });
      if (Z.mk) for (let i = 1; i < n; i++) g += `<g data-mk="${i}"><line x1="${x(i)}" y1="62" x2="${x(i)}" y2="172" stroke="${CO.b[1]}" stroke-width="7"/></g>${Z.mk > 1 ? `<g data-mn="${i}"><circle cx="${x(i)}" cy="38" r="22" fill="${CO.b[0]}" stroke="${CO.b[1]}" stroke-width="4"/>${tx(String(i), x(i), 38, 28, CO.b[1])}</g>` : ''}`;
      ctx.v.box.innerHTML = `<svg viewBox="0 0 600 236" xmlns="${NS}" role="img" aria-label="Number line">${g}</svg>`; size(ctx, 600, 236); return; }
    const X0 = 26, p = 548 / Z.L, X = v => X0 + v * p, multi = Z.objs.length > 1 && !Z.objs.some(q => q.row === 0 || q.cut), oh = multi ? (Z.objs.length > 3 ? 40 : 46) : 72; let g = '', yy = 6;
    Z.objs.forEach((q, i) => {
      const x = X(q.a), w = Math.max(3, (q.b - q.a) * p), y0 = multi ? yy + i * (oh + 10) : yy, c = CO[q.c || (q.k === 'ribbon' || q.k === 'stick' ? 'p' : 'o')], win = Z.win && Z.win.includes(i), T = q.t, tw = T ? T.length * 17 + 16 : 0;
      g += `<g data-ob="${i}"${q.cut ? ' data-cutoff="1"' : ''}>`;
      if (q.k === 'line') g += `<line x1="${x}" y1="${y0 + oh - 12}" x2="${x + w}" y2="${y0 + oh - 12}" stroke="#1857b8" stroke-width="10"/><circle cx="${x}" cy="${y0 + oh - 12}" r="9" fill="#1857b8"/><circle cx="${x + w}" cy="${y0 + oh - 12}" r="9" fill="#1857b8"/>`;
      else if (q.k === 'pencil' || q.k === 'crayon') g += `<g transform="translate(${(2 * x + w).toFixed(1)} 0) scale(-1 1)">${objSVG(q.k, x, y0, w, oh, OBJC[q.k])}</g>`;
      else g += `<rect x="${x.toFixed(1)}" y="${y0}" width="${w.toFixed(1)}" height="${oh}" rx="${q.k === 'stick' ? 12 : 4}" fill="${q.cut ? '#fff' : c[0]}" stroke="${win ? CO.b[1] : c[1]}" stroke-width="${win ? 7 : 4}"${q.cut ? ' stroke-dasharray="9 7"' : ''}/>`;
      if (q.n) g += `<circle cx="${x + 24}" cy="${y0 + oh / 2}" r="17" fill="#fff" stroke="${INK}" stroke-width="3"/>${tx(q.n, x + 24, y0 + oh / 2, 24)}`;
      if (T) { const ins = w > tw + (q.n ? 46 : 0); g += multi && !ins ? tx(T, x + w + 10 + (x + w + 10 + tw > 594 ? -w : 0), y0 + oh / 2, 26, Z.at === i || win ? CO.b[1] : INK, 'start', ` data-ol="${i}"`) : tx(T, x + w / 2 + (q.n ? 18 : 0), y0 + oh / 2, multi ? 27 : fit(T, w - 6, 34), Z.at === i || win ? CO.b[1] : INK, 'middle', ` data-ol="${i}"`); }
      g += '</g>';
    });
    if (Z.rect) { const [w, h] = Z.rect, H = h * p, y1 = 12 + H, l = (a1, b1, a2, b2, c, k) => `<line data-rs="${k}" x1="${a1}" y1="${b1}" x2="${a2}" y2="${b2}" stroke="${c}" stroke-width="9" stroke-linecap="round"/>`; if (Z.rs > 2) g += `<rect data-rf="1" x="${X(0)}" y="12" width="${w * p}" height="${H}" fill="${CO.b[0]}"/>`; if (Z.rs > 1) g += l(X(0), y1, X(0), 12, CO.g[1], 2) + l(X(w), y1, X(w), 12, CO.g[1], 2) + tx(`${h} cm`, X(w) + 12, 12 + H / 2, 28, '#176b3b', 'start'); if (Z.rs > 2) g += l(X(0), 12, X(w), 12, CO.b[1], 3) + tx(`${w} cm`, X(w / 2), 40, 28, CO.b[1]); g += l(X(0), y1, X(w), y1, CO.o[1], 1) + tx(`${w} cm`, X(w / 2), y1 - 24, 28, INK); yy = y1 + 10; }
    yy += Z.objs.length ? (multi ? Z.objs.length * (oh + 10) : oh + 10) : Z.dot ? 74 : 0;
    const top = yy, a0 = Z.objs[0] ? Z.objs[0].a : 0;
    if (Z.tiny) { for (let i = 0; i < 10; i++) g += `<g data-bk="${i}"><rect x="${X(i / 10)}" y="${yy}" width="${p / 10}" height="50" fill="${CO.g[0]}" stroke="${CO.g[1]}" stroke-width="2"/>${tx(String(i + 1), X((i + 0.5) / 10), yy + 25, 30)}</g>`; yy += 56; }
    else if (Z.blk) { const { n, k, r } = Z.blk, e = a0 + n; for (let i = 0; i < n; i++) g += `<g data-bk="${i}"><rect x="${X(a0 + i).toFixed(1)}" y="${yy}" width="${p.toFixed(1)}" height="54" rx="4" fill="${i % 2 ? '#ffe9d3' : CO.o[0]}" stroke="${CO.o[1]}" stroke-width="3"/>${tx(String((i + 1) * k), X(a0 + i + 0.5), yy + 27, fit(String((i + 1) * k), p - 4, 34))}</g>`;
      if (r) { const w = r * p, cx = X(e + r / 2), t = Z.u === 'cm' ? `${Math.round(r * 10)} mm` : null; g += `<g data-bk="r"><rect x="${X(e).toFixed(1)}" y="${yy}" width="${w.toFixed(1)}" height="54" rx="3" fill="${CO.g[0]}" stroke="${CO.g[1]}" stroke-width="3"/>`; if (Z.u === 'cm') for (let i = 1; i < Math.round(r * 10); i++) g += `<line x1="${X(e + i / 10)}" y1="${yy + 36}" x2="${X(e + i / 10)}" y2="${yy + 54}" stroke="${CO.g[1]}" stroke-width="2"/>`; if (t) g += w > 74 ? tx(t, cx, yy + 22, 25) : tx(t, X(e + r) + 8, yy + 27, 27, '#176b3b', 'start'); else { const q = W3.parts(r, Z.d); g += w > 34 ? W3.mixed(cx, yy + 27, 0, q.n, q.d, 20, 'ru-dmf') : tx(`${q.n}/${q.d}`, X(e + r) + 8, yy + 27, 28, '#176b3b', 'start'); } g += '</g>'; }
      yy += 60; }
    const R = (y0, L, q, d, un, last, k) => { let h = `<g data-rl="${k}"><rect x="6" y="${y0}" width="588" height="86" rx="8" fill="#fff6d6" stroke="#8a6d1a" stroke-width="3"/>`; const px = 548 / Z.L * q, dd = px / d < 4.2 ? (px > 24 ? 2 : 1) : d;
      for (let i = 0; i <= Math.floor(L * dd + 1e-6); i++) { const x = X0 + i * px / dd, wh = i % dd === 0, hf = !wh && (2 * i) % dd === 0; h += `<line x1="${x.toFixed(1)}" y1="${y0}" x2="${x.toFixed(1)}" y2="${y0 + (wh ? 34 : hf ? 25 : 15)}" stroke="${INK}" stroke-width="${wh ? 4 : 2}"/>`; const v = i / dd; if (wh && (px > 22 || v % 5 === 0)) h += tx(String(v), x, y0 + 56, Math.min(32, Math.max(18, px * 0.62)), INK, 'middle', ` data-rn="${v}"`); }
      return h + tx(un, 588, y0 + 77, 16, '#5b4a12', 'end') + '</g>'; };
    const ry = yy + 2; g += R(ry, Z.L, 1, Z.d, Z.u === 'cm' ? 'cm' : 'inches', 0, 0); yy = ry + 92;
    if (Z.cm2) { g += R(yy, Math.floor(Z.L * 2.54), 1 / 2.54, 2, 'cm', 0, 1); yy += 92; }
    const gl = (v, k, c, t) => { const x = X(v); g += `<g data-gl="${k}"><line x1="${x}" y1="${top - 8 < 0 ? 0 : 0}" x2="${x}" y2="${ry + 34}" stroke="${c}" stroke-width="5" stroke-dasharray="10 6"/>${v % 1 ? '' : `<circle cx="${x}" cy="${ry + 57}" r="21" fill="none" stroke="${c}" stroke-width="5"/>`}</g>`; };
    if (Z.ga) gl(a0, 'a', '#d4a514'); const e0 = Z.objs[0]; if (Z.gb && e0) { if (e0.b % 1) g += `<g data-gl="b"><line x1="${X(e0.b)}" y1="0" x2="${X(e0.b)}" y2="${ry + 36}" stroke="#c62828" stroke-width="5" stroke-dasharray="10 6"/></g>`; else gl(e0.b, 'b', '#1857b8'); } if (Z.gv) gl(Z.gv, 'b', '#1857b8'); if (Z.at != null && Z.objs[Z.at]) { const v = Z.objs[Z.at].b; if (v % 1) g += `<g data-gl="b"><line x1="${X(v)}" y1="${6 + Z.at * (oh + 10)}" x2="${X(v)}" y2="${ry + 36}" stroke="#1857b8" stroke-width="5" stroke-dasharray="10 6"/></g>`; else { g += `<g data-gl="b"><line x1="${X(v)}" y1="${6 + Z.at * (oh + 10)}" x2="${X(v)}" y2="${ry + 34}" stroke="#1857b8" stroke-width="5" stroke-dasharray="10 6"/><circle cx="${X(v)}" cy="${ry + 57}" r="21" fill="none" stroke="#1857b8" stroke-width="5"/></g>`; } }
    if (Z.cm2) { const x = X0 + Z.cm2 * p / 2.54; g += `<g data-gl="c"><line x1="${x}" y1="${ry + 86}" x2="${x}" y2="${ry + 126}" stroke="#1e8a4c" stroke-width="5"/><circle cx="${x}" cy="${ry + 149}" r="19" fill="none" stroke="#1e8a4c" stroke-width="5"/></g>`; }
    if (Z.near) Z.near.forEach((v, i) => { const pk = Z.pick === v; g += `<g data-nr="${i}"><circle cx="${X(v)}" cy="${ry + 57}" r="22" fill="none" stroke="${pk ? CO.b[1] : i ? CO.g[1] : CO.o[1]}" stroke-width="${pk ? 8 : 5}"/></g>`; });
    if (Z.dot) Z.dot.forEach((v, i) => { if (!Z.objs.length) g += `<circle data-dot="${i}" cx="${X(v)}" cy="58" r="9" fill="#1857b8"/>`; });
    if (Z.num) Z.objs.forEach((q, i) => { const y0 = 6 + i * (oh + 10) + oh / 2; g += `<g data-num="${i}"><circle cx="${X(q.b) + 30 > 578 ? X(q.b) - 28 : X(q.b) + 30}" cy="${y0}" r="19" fill="${CO.b[0]}" stroke="${CO.b[1]}" stroke-width="4"/>${tx(String(i + 1), X(q.b) + 30 > 578 ? X(q.b) - 28 : X(q.b) + 30, y0, 26, CO.b[1])}</g>`; });
    // the answer stands on the object itself, so the picture keeps its size on the last step
    if (Z.ans && !multi && Z.objs[0] && !Z.objs[0].t) { const q = Z.objs[0], x = X(q.a), w = (q.b - q.a) * p, fs = 32, tw = Z.ans.length * fs * 0.56 + 30, ln = q.k === 'line', ins = tw < w - 30 && !ln, cx = Math.min(596 - tw / 2, Math.max(4 + tw / 2, ins || ln ? x + w / 2 : x + w + 12 + tw / 2 > 596 ? x + w / 2 : x + w + 12 + tw / 2)), cy = ln ? 25 : 38; g += `<g data-ans="1"><rect x="${cx - tw / 2}" y="${cy - 21}" width="${tw}" height="42" rx="9" fill="#fff" stroke="${CO.b[1]}" stroke-width="4"/>${tx(Z.ans, cx, cy, fs, CO.b[1])}</g>`; }
    const HH = Math.max(210, yy + 4); ctx.v.box.innerHTML = `<svg viewBox="0 0 600 ${HH}" xmlns="${NS}" role="img" aria-label="Ruler">${g}</svg>`; size(ctx, 600, HH);
  }
  // the object slides to its start, the units drop in one by one and are counted, the end line comes down
  function moveDm(Z, i0) {
    return (q, svg) => {
      const A = t => [...svg.querySelectorAll(t)];
      if (Z.nl) { if (Z.mk > 1) q.appear(A('[data-mn]'), { gap: 450 }); else if (Z.mk) q.appear(A('[data-mk]'), { gap: 450 }); else if (Z.sp) q.appear(A('[data-bk]'), { gap: 450 }); else q.fade(A('line'), { ms: 500 }); return q; }
      if (Z.rs) return q.draw(A(`[data-rs="${Z.rs}"]`), { ms: 1100 });
      if (Z.pcs) return q.appear(A('[data-ob]'), { gap: 450 });
      if (Z.was) { const n = Z.objs.length, oh = n > 3 ? 40 : 46; Z.objs.forEach((o1, i) => q.to(svg.querySelector(`[data-ob="${i}"]`), [{ transform: `translate(0px,${(Z.was.indexOf(o1.t && !o1.n ? o1.t : o1.n) - i) * (oh + 10)}px)` }, { transform: 'translate(0px,0px)' }], { ms: 1100, with: i > 0 })); q.appear(A('[data-num]')); return q; }
      if (Z.ans && !Z.near) { const b = A('[data-gl="b"]'); if (Z.dot) q.grow(A('[data-ob]'), { ms: 1400 }); else if (b.length) q.fade(b, { ms: 500 }); q.fade(A('[data-ans]')); return q; }
      if (Z.near) { if (Z.pick != null) q.ring(A('[data-nr] circle').filter((_, i) => Z.near[i] === Z.pick), { gap: 900 }).fade(A('[data-ans]')); else q.fade(A('[data-gl="b"]'), { ms: 500 }).appear(A('[data-nr]'), { gap: 500 }); return q; }
      if (Z.win) { q.light(Z.win.map(i => svg.querySelector(`[data-ob="${i}"] rect`))); return q; }
      if (Z.at != null) { q.fade(A('[data-gl="b"]'), { ms: 700 }).fade(A(`[data-ol="${Z.at}"]`)); return q; }
      if (Z.cm2) { q.appear(A('[data-rl="1"]')).fade(A('[data-gl="c"]')); if (Z.blk && i0 && i0.cm2) q.appear(A('[data-bk]'), { gap: 300 }); return q; }
      if (Z.blk || Z.tiny) { const r = svg.querySelector('[data-bk="r"]'); if (r) { if (!Z.dot) q.grow(r, { ms: 700 }); else q.appear(A('[data-bk]'), { gap: 280 }); q.fade(A('[data-gl="b"]')); } else q.appear(A('[data-bk]'), { gap: Math.min(420, 3800 / A('[data-bk]').length) }); if (Z.dot) q.appear(A('[data-dot="1"]')); return q; }
      const c = A('[data-cutoff]'); if (c.length) { q.move(c, { dy: 0, dx: 0, ms: 1 }).draw(A('[data-cutoff] rect'), { ms: 900 }); return q; }
      if (Z.objs.length > 1 && Z.objs[1].row === 0) { q.move(A('[data-ob="1"]'), { dx: 260, ms: 900 }); return q; }
      if (Z.dot) return q.appear(A('[data-dot]'));
      q.move(A('[data-ob]'), { dx: 60, gap: 250, ms: 700 }).fade(A('[data-gl="a"]')); return q;
    };
  }
  function demo(ctx, Pb) {
    if (!ctx.start || !SM) return null; const s = JSON.parse(ctx.start); let p = null; try { p = planOf(s, SM.info(Pb)); } catch (e) { p = null; }
    return p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map((x, i) => ({ say: x.say, run: S => { S.dm = x.D; }, mo: moveDm(x.D, i ? p.steps[i - 1].D : null) })) });
  }
  const def = {
    demo,
    key: 'ruler', title: 'Ruler', icon: '📏', place: 'overlay', kit: 'Line', ctrlAt: 'under', headH: 0, winId: 'p-ruler',
    winW: (ctx, AW) => Math.min(AW * 0.62, 960),
    init(cfg) {
      const cm = /^c/i.test(cfg.unit || ''), len = clamp(int(cfg.length, cm ? 30 : 12), 2, cm ? 30 : 12);
      const s = { cm, len, mm: !!cfg.mm, sub: cm ? 2 : [1, 2, 4, 8].includes(int(cfg.marks, 4)) ? int(cfg.marks, 4) : 4, object: OBJC[cfg.object] ? cfg.object : 'pencil', pins: [] };
      const a = Number.isFinite(num(cfg.start)) ? num(cfg.start) : 0, z = Number.isFinite(num(cfg.end)) ? num(cfg.end) : Math.min(len - 1, cm ? 9 : 5);
      s.rx = RX0; s.ox = s.rx + clamp(a, 0, len) * P(s); s.olen = clamp(z - a, 1 / D(s), len);
      return s;
    },
    // the numbers on the ruler are on the picture: only the length is a reading (a "?" until tapped)
    read(ctx) { const s = ctx.s; return [{ k: 'l', label: 'Length', val: W3.fracT(s.olen, D(s), uWord(s, s.olen)), html: W3.fracH(s.olen, D(s), uWord(s, s.olen)), big: true }]; },
    // what the model shows (tools_touch_test): the ruler's numbers, the pins' numbers, the length once shown
    shows(ctx) {
      const s = ctx.s, out = [];
      for (let k = 0; k <= s.len; k++) out.push(String(k));
      s.pins.forEach(u => out.push(ftx(s, u)));
      if (ctx.shown('l')) out.push(ftx(s, s.olen));
      return out;
    },
    reset(s, o) { Object.assign(s, o); s.len = clamp(s.len, 2, s.cm ? 30 : 12); s.rx = RX0; s.ox = RX0; s.olen = Math.min(s.olen, s.len); s.pins = []; s.rev = {}; s.all = false; },
    start: s => snapU(s, val(s, s.ox)),
    controls(ctx) {
      const s = ctx.s, a = val(s, s.ox), lined = Math.abs(a) < 1e-6, two = Math.min(2, s.len - s.olen), at2 = Math.abs(a - two) < 1e-6;
      return [
        { t: 'btn', k: 'zero', label: 'Line up 0 with the ' + s.object, html: 'Line up 0', ic: 'tap', pri: !lined, dis: lined, why: 'It starts at 0 already', run: () => { s.rx = s.ox; } },
        { t: 'btn', k: 'two', label: 'Start it at ' + ftx(s, two), html: 'Start at ' + ftx(s, two), ic: 'next', dis: at2 || two <= 0, why: two <= 0 ? 'It is as long as the ruler' : 'It starts there already', run: () => { s.ox = s.rx + two * P(s); } },
        { t: 'seg', k: 'unit', label: 'Unit', val: s.cm ? 'cm' : 'in', opt: true, opts: [['in', 'inches'], ['cm', 'cm']], pick: v => { const cm = v === 'cm'; this.reset(s, { cm, len: cm ? 15 : 12, sub: cm ? 2 : 4, olen: cm ? 8 : 5 }); } },
        { t: 'step', k: 'len', label: 'Ruler', val: s.len, min: 2, max: s.cm ? 30 : 12, opt: true, inc: () => this.reset(s, { len: s.len + 1 }), dec: () => this.reset(s, { len: s.len - 1 }) },
        s.cm ? { t: 'seg', k: 'sub', label: 'Marks', val: s.mm ? 'mm' : 'half', opt: true, opts: [['half', 'Half cm'], ['mm', 'mm']], pick: v => { s.mm = v === 'mm'; } }
          : { t: 'seg', k: 'sub', label: 'Marks', val: s.sub, opt: true, opts: MARKS_IN, pick: v => { s.sub = +v; s.olen = Math.max(1 / s.sub, snapU(s, s.olen)); s.pins = s.pins.map(u => snapU(s, u)); } },
        { t: 'step', k: 'olen', label: 'Length', val: s.olen, html: ctx.shown('l') ? W3.fracH(s.olen, D(s)) : '?', min: 1 / D(s), max: s.len, opt: true,
          inc: () => { s.olen = Math.min(s.len, snapU(s, s.olen + 1 / D(s))); }, dec: () => { s.olen = Math.max(1 / D(s), snapU(s, s.olen - 1 / D(s))); } },
        { t: 'btn', k: 'pins', label: 'Take the pins away', ic: 'trash', opt: true, dis: !s.pins.length, why: 'There are no pins', run: () => { s.pins = []; } },
      ];
    },
    // the object's length in units along the ruler, from where it starts: [from, to] (the last one may be part of a unit)
    pieces(s) { const a = this.start(s), b = snapU(s, a + s.olen), out = []; for (let u = a; u < b - 1e-9 && out.length < 40;) { const z = Math.min(b, snapU(s, u + 1)); out.push([u, z]); u = z; } return out; },
    // Show steps (Tim, 4 Dec): where it starts (lit), then one unit a step (a few a step on a long one), lit on the ruler,
    // with the length so far; the last step: where it ends and its length
    steps(ctx) {
      const s = ctx.s, a = this.start(s), b = snapU(s, a + s.olen), u = s.cm ? 'cm' : 'inches', o = s.object, PC = this.pieces(s), out = [];
      const pin = (S, v) => { if (!S.pins.some(x => Math.abs(x - v) < 1e-9) && S.pins.length < 6) S.pins.push(v); };
      const uw = v => s.cm ? 'cm' : Math.abs(v - 1) < 1e-9 ? 'inch' : 'inches';
      out.push({ say: Math.abs(a) < 1e-9 ? `The ${o} starts at 0.` : `The ${o} starts at ${ftx(s, a)}, not 0.`, hi: '[data-guide="a"]', run: S => pin(S, a) });
      const per = Math.max(1, Math.ceil(PC.length / 7));
      let so = 0;
      for (let j = 0; j < PC.length; j += per) {
        const grp = PC.slice(j, j + per), add = snapU(s, grp.reduce((t, q) => t + q[1] - q[0], 0)), was = so; so = snapU(s, so + add);
        out.push({ say: j ? `${ftx(s, add)} more. ${ftx(s, was)} + ${ftx(s, add)} = ${ftx(s, so)} ${uw(so)}.` : `${ftx(s, add)} ${uw(add)}.`, hi: grp.map((q, k) => `[data-unit="${j + k}"]`), run: null });
      }
      out.push({ say: `It ends at ${ftx(s, b)}. The ${o} is ${ftx(s, s.olen)} ${u} long.`, hi: '[data-guide="b"]', run: S => { pin(S, b); S.rev.l = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s, a = val(s, s.ox); return { unit: s.cm ? 'cm' : 'in', len: s.len, marks: D(s), length: Math.round(s.olen * 1000) / 1000, start: Math.round(a * 1000) / 1000, end: Math.round((a + s.olen) * 1000) / 1000, pins: s.pins.slice(), object: s.object, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx, sel = ctx.sel || {}, W = WOf(s), p = P(s), n = s.len * D(s), RW = s.len * p + 40, ex = s.ox + s.olen * p;
      let g = `<g data-obj="1"${sel.obj ? ' class="sel"' : ''}><rect class="w3-hit" x="${s.ox - 8}" y="${OY - 10}" width="${s.olen * p + 16}" height="${OH + 20}" rx="10"/>${objSVG(s.object, s.ox, OY, s.olen * p, OH, s.col.obj || OBJC[s.object])}</g>`;
      g += `<line class="ru-guide" data-guide="a" x1="${s.ox}" y1="${OY - 14}" x2="${s.ox}" y2="${RY + 54}"/><line class="ru-guide" data-guide="b" x1="${ex}" y1="${OY - 14}" x2="${ex}" y2="${RY + 54}"/>`;
      g += `<g data-end="1"><rect class="w3-hit" x="${ex - 26}" y="${OY - 26}" width="52" height="${OH + 52}" rx="12"/><circle class="w3-grip${sel.end ? ' hi' : ''}" cx="${ex}" cy="${OY - 30}" r="18"/></g>`;
      g += `<g data-ruler="1"><rect class="ru-body${sel.ruler != null ? ' hi' : ''}" x="${s.rx - 20}" y="${RY}" width="${RW}" height="120" rx="8"${s.col.ruler ? ` style="fill:${s.col.ruler}"` : ''}/>`;
      for (let k = 0; k <= n; k++) {
        const x = s.rx + k * p / D(s), d = D(s), whole = k % d === 0, half = !whole && (2 * k) % d === 0, q = !whole && !half && (4 * k) % d === 0;
        const h = whole ? 44 : half ? (s.cm && s.mm ? 30 : 32) : q ? 24 : 15;
        g += `<line class="ru-tick" x1="${x}" y1="${RY}" x2="${x}" y2="${RY + h}" stroke-width="${whole ? 3.2 : 2}"/>`;
        if (whole) g += `<text class="ru-num" x="${x}" y="${RY + 70}" font-size="${p < 34 ? 22 : p < 60 ? 28 : 34}" text-anchor="middle" dominant-baseline="middle">${k / d}</text>`;
      }
      g += `<text class="ru-unit" x="${s.rx + s.len * p / 2}" y="${RY + 102}" font-size="22" text-anchor="middle" dominant-baseline="middle">${s.cm ? 'centimeters' : 'inches'}</text></g>`;
      // each unit of the object's length on the ruler, unseen until Show steps lights it (data-unit)
      this.pieces(s).forEach((q, j) => { g += `<rect data-unit="${j}" x="${s.rx + q[0] * p}" y="${RY + 2}" width="${(q[1] - q[0]) * p}" height="46" rx="4" fill="none" stroke="none" pointer-events="none"/>`; });
      s.pins.forEach((u, i) => {
        const x = s.rx + u * p, c = s.col['p' + i];
        g += `<g data-pin="${i}"><path class="ru-pin" d="M${x} ${RY - 4} l-12 -22 h24 z"${c ? ` style="fill:${c}"` : ''}/>` + this.lab(s, x, RY - 52, u, 'ru-pinlab') + '</g>';
      });
      if (sel.ruler != null) g += `<line class="ru-read" x1="${s.rx + sel.ruler * p}" y1="${RY - 6}" x2="${s.rx + sel.ruler * p}" y2="${RY + 50}"/>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Ruler">${g}</svg>`;
      size(ctx, W, H);
    },
    lab(s, x, y, u, cls) { const pr = W3.parts(u, D(s)); return `<rect class="ru-lb" x="${x - 34}" y="${y - 30}" width="68" height="60" rx="10"/>` + W3.mixed(x, y, pr.w, pr.n, pr.d, 18, cls); },
    near(ctx, at) { const s = ctx.s, svg = ctx.svg(); if (!svg) return 0; const p = svgPt(svg, { clientX: at.left + at.width / 2, clientY: at.top + at.height / 2 }); return clamp(snapU(s, val(s, p[0])), 0, s.len); },
    parts: '[data-ruler], [data-obj], [data-end], [data-pin]',
    partLabel: (ctx, el) => el.dataset.ruler ? 'The ruler' : el.dataset.obj ? 'The ' + ctx.s.object : el.dataset.end ? 'The end of the ' + ctx.s.object : 'A pin',
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-ruler], .wyt [data-obj], .wyt [data-pin]'); return !g ? null : g.dataset.ruler ? 'ruler' : g.dataset.obj ? 'obj' : 'p' + g.dataset.pin; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(ruler|obj|p\d+)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): the ruler gets a pin on the nearest mark, a pin goes, the object lines up at 0
    tap(ctx, el, at) {
      TK.closePops();
      const s = ctx.s, r = el.closest && el.closest('[data-ruler]'), o = el.closest && el.closest('[data-obj], [data-end]'), pn = el.closest && el.closest('[data-pin]');
      ctx.sel = null;
      if (pn) { const i = +pn.dataset.pin; return ctx.act(() => { s.pins.splice(i, 1); }); }
      if (r) {
        const u = this.near(ctx, at), has = s.pins.findIndex(x => Math.abs(x - u) < 1e-9);
        if (has >= 0) return ctx.act(() => { s.pins.splice(has, 1); });
        if (s.pins.length >= 6) return ctx.toast('Up to 6 pins: tap a pin to take it away');
        ctx.act(() => { s.pins.push(u); }); return ctx.toast(`At ${ftx(s, u)} ${uWord(s, u)}`);
      }
      if (o) { if (Math.abs(val(s, s.ox)) < 1e-6) return ctx.toast('It starts at 0 already'); return ctx.act(() => { s.rx = s.ox; }); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: (el, p) => { const s = ctx.s; const e = el.closest && el.closest('[data-end]'); if (e) return { k: 'end' }; const o = el.closest && el.closest('[data-obj]'); if (o) return { k: 'obj', dx: p[0] - s.ox }; const r = el.closest && el.closest('[data-ruler]'); return r ? { k: 'rul', dx: p[0] - s.rx } : null; },
        move: (ref, p) => { const s = ctx.s, W = WOf(s); if (ref.k === 'end') { s.olen = clamp(snapU(s, (p[0] - s.ox) / P(s)), 1 / D(s), s.len); ctx.sel = { end: true }; } else if (ref.k === 'obj') s.ox = clamp(p[0] - ref.dx, 0, W - 20 - s.olen * P(s)); else s.rx = clamp(p[0] - ref.dx, 40 - s.len * P(s), W - 60); },
        end: ref => { const s = ctx.s; if (ref.k === 'obj') s.ox = s.rx + snapU(s, val(s, s.ox)) * P(s); if (ref.k === 'rul') s.rx = s.ox - snapU(s, val(s, s.ox)) * P(s); ctx.sel = null; },
      });
    },
    endC(ctx) { const s = ctx.s; return P2S(ctx, s.ox + s.olen * P(s), OY - 30); },
    rulerC(ctx, u) { const s = ctx.s; return P2S(ctx, s.rx + u * P(s), RY + 30); },
    help: [
      { demo: 'drag', say: 'Drag the ruler so 0 lines up with the end of the object.', show: ctx => ({ pts: [def.rulerC(ctx, 3), def.rulerC(ctx, 4)] }) },
      { demo: 'drag', say: 'Drag the white circle to make the object longer or shorter.', show: ctx => { const a = def.endC(ctx); return { pts: [a, [a[0] + 60, a[1]], [a[0] - 30, a[1]]] }; } },
      { demo: 'tap', say: 'Tap the ruler to put a pin on a mark and read it. Tap a pin to take it away.', show: ctx => ({ tap: true, pts: [def.rulerC(ctx, 2)] }) },
      { demo: 'tap', say: 'Line up 0 and Start at 2 are under the picture.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="zero"]') || def.rulerC(ctx, 0)] }) },
      { demo: 'tap', say: 'The gear has inches or cm, the ruler, the marks and the length.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Ask "Where does it start? Where does it end?" Line up 0 first; then try Start at 2 and count on.',
      'Inches: pick halves or quarters (behind the gear) to match the lesson; the length reads as a stacked fraction.',
      'Put pins on the two ends (tap the ruler) to show the start and the end numbers.'],
    coach: [{ at: ctx => { const p = def.endC(ctx); return p && { left: p[0] - 28, top: p[1] - 28, right: p[0] + 28, bottom: p[1] + 28, width: 56, height: 56 }; }, say: 'Drag the white circle to change the length.', side: 'right' },
      { at: ctx => { const p = def.rulerC(ctx, 1); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the ruler, or tap it to put a pin.', side: 'below' }, HELPBTN],
  };
  TK.define(def);
})();
