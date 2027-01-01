/* Kit tool: sorter. Key and set-up keys as before: { k: 'sorter', items: [numbers or words], groups: [box names], sort: 'ones' | 'even',
   answers: [box per item] }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag a card into a box (or back to the pile); tap a card to pick
   it, then tap a box (or the pile) to put it there; tap the picked card again to let it go. Under the picture: Back to the
   pile (the picked card), Next card (picks the next card in the pile). Each box shows how many cards are in it. Behind the gear: Put every card back. Reading:
   Sorted the right way (a ? until shown: showing it marks each card right or not). Show answer sorts them all; Show steps
   fills one box at a time. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { num, NS, P2S, elC, HELPBTN, size } = TK.util;
  const W = 900, CH0 = 64, PAD = 14, NAMEH = 58;
  // laid out for the room's shape (Tim, 4 Dec: the picture fills the tool area): the cards K times bigger while they fit
  // the height the room has over the 900-wide drawing (HT), the boxes as tall as that height (set in draw)
  let K = 1, CH = CH0, HT = 0;
  const RULES = { ones: [['Ones digit 0', 'Ones digit 5', 'Other ones digit'], v => { const d = Math.abs(Math.round(num(v, 0))) % 10; return d === 0 ? 0 : d === 5 ? 1 : 2; }],
    even: [['Even', 'Odd'], v => Math.abs(Math.round(num(v, 0))) % 2] };
  const cw = t => Math.round(K * Math.max(96, Math.min(250, String(t).length * 16 + 44)));
  const right = (s, i) => Array.isArray(s.answers) && s.answers[i] != null ? s.answers[i] : s.rule ? RULES[s.rule][1](s.items[i]) : -1;
  const can = s => !!s.rule || Array.isArray(s.answers) && s.answers.some(k => k >= 0);
  // flow cards into a width: [{i, x, y}], height
  function flow(s, list, x0, y0, w) {
    let x = x0, y = y0; const out = [];
    list.forEach(i => { const c = cw(s.items[i]); if (x + c > x0 + w && x > x0) { x = x0; y += CH + 10; } out.push({ i, x, y, w: c }); x += c + 10; });
    return { out, h: list.length ? y + CH - y0 : 0 };
  }
  function geo(s) {
    const pool = s.items.map((_, i) => i).filter(i => s.where[i] === -1), pf = flow(s, pool, PAD + 12, PAD + 12, W - 2 * PAD - 24);
    const ph = Math.max(CH + 24, pf.h + 24), by = PAD + ph + 18, ng = s.groups.length, bw = (W - 2 * PAD - (ng - 1) * 14) / ng;
    const boxes = s.groups.map((_, k) => { const x = PAD + k * (bw + 14), list = s.items.map((_, i) => i).filter(i => s.where[i] === k); const f = flow(s, list, x + 10, by + NAMEH + 8, bw - 20); return { x, w: bw, f }; });
    const need = Math.max(220, ...boxes.map(b => NAMEH + 16 + b.f.h + 52)), bh = Math.max(need, HT - by - PAD);
    return { pf, ph, by, bw, bh, boxes, H: by + bh + PAD, need: by + need + PAD };
  }
  /* ---------------- what is true of a card (Tim, 22 Dec: every Best tool works through its own problems, step by step)
     look(item): the card's letter, color, size, shape and number. ruleOf(group): { ask, t(card) => true | false | null, why(card) }
     for the group names the lessons use. boxOf: the box a card belongs in, from the set-up's own answers and from the rules;
     where both speak they must agree, else -1. */
  const COL = { red: '#e5484d', blue: '#3b7dd8', green: '#2fb36b', yellow: '#f5c518', orange: '#f28c28', purple: '#9b59b6', pink: '#ec7fb0', brown: '#a9713d' };
  const S2 = { triangle: [3, '3 straight sides'], square: [4, '4 sides, all the same'], rectangle: [4, '4 sides: 2 long, 2 short'], pentagon: [5, '5 sides'], hexagon: [6, '6 sides'], octagon: [8, '8 sides'],
    kite: [4, '4 sides'], trapezoid: [4, '4 sides'], parallelogram: [4, '4 sides'], rhombus: [4, '4 sides, all the same'], circle: [0, 'round, no corners'], oval: [0, 'a curved line, no corners'], semicircle: [0, 'a curved side'], star: [10, 'points'] };
  const S3 = { cube: { f: 6, v: 8, w: '6 square faces' }, 'rectangular prism': { f: 6, v: 8, w: '6 flat faces' }, sphere: { f: 0, v: 0, c: 1, w: 'round all over' }, cylinder: { f: 2, v: 0, c: 1, w: '2 flat circle faces, 1 curved side' },
    cone: { f: 1, v: 1, c: 1, w: '1 point, 1 flat circle face' }, 'square pyramid': { f: 5, v: 5, w: '5 flat faces, 1 top point' }, 'triangular pyramid': { f: 4, v: 4, w: '4 flat faces' }, 'triangular prism': { f: 5, v: 6, w: '5 flat faces' }, pyramid: { f: 5, v: 5, w: 'flat faces, 1 top point' } };
  const LIKE = { ball: 'sphere', orange: 'sphere', can: 'cylinder', tin: 'cylinder', drum: 'cylinder', dice: 'cube', box: 'rectangular prism', brick: 'rectangular prism', book: 'rectangular prism', 'party hat': 'cone', tent: 'triangular prism' };
  const REG = { square: 1, 'equilateral triangle': 1, rectangle: 0, rhombus: 0, 'isosceles triangle': 0, 'scalene triangle': 0 };
  const M30 = ['april', 'june', 'september', 'november'], M31 = ['january', 'march', 'may', 'july', 'august', 'october', 'december'];
  const LAST = { clap: 0, blink: 0, jump: 0, 'jump 1 time': 0, 'open a book': 0, 'clap 1 time': 0, 'wash hands': 0, 'brush teeth': 1, 'eat lunch': 1, sleep: 2, 'sleep at night': 2, 'school day': 2 };
  const NOTES = [1, 5, 10, 50, 100, 200, 500], lc = t => String(t).trim().toLowerCase().replace(/−/g, '-'), one = w => w.replace(/(ch|sh|x)es$/, '$1').replace(/leaves$/, 'leaf').replace(/s$/, '');
  const cap = t => t.charAt(0).toUpperCase() + t.slice(1), comma = n => { const a = String(n).split('.'); a[0] = a[0].replace(/\B(?=(\d{3})+$)/g, ','); return a.join('.').replace('-', '−'); };
  function look(it) {
    const raw = String(it).trim().replace(/\bcuboid(s?)\b/gi, 'rectangular prism$1'), m = raw.match(/^([A-H]) (\S.*)$/), c = { id: m ? m[1] : '', raw, t: lc(m ? m[2] : raw) }; let b = c.t.replace(/^(a|an|the) /, '');
    c.col = Object.keys(COL).find(k => new RegExp('^' + k + '\\b').test(b) && !(b === 'orange')) || ''; if (c.col) b = b.slice(c.col.length).trim();
    const z = b.match(/^(big|small|large)\b\s*/); if (z) { c.size = z[1]; b = b.slice(z[0].length); if (!c.col) { const k = Object.keys(COL).find(q => b === q); if (k) { c.col = k; b = ''; } } }
    c.turn = /^turned|^upside-down/.test(b); c.adj = (b.match(/^(turned|upside-down|long|right|uneven|regular|irregular|equilateral|isosceles|scalene) /) || [])[1] || ''; c.full = b; c.base = b.slice(c.adj ? c.adj.length + 1 : 0);
    c.s2 = S2[c.base] ? c.base : ''; c.s3 = S3[c.base] ? c.base : LIKE[c.base] || '';
    if (/^-?[\d,]+(\.\d+)?$/.test(c.t)) c.n = +c.t.replace(/,/g, ''); else if (/^\?\d$/.test(c.t)) c.ones = +c.t[1];
    const f = c.t.match(/^(?:(\d+) )?(\d+)\/(\d+)$/); if (f) { c.f = [+(f[1] || 0), +f[2], +f[3]]; c.n = c.f[0] + c.f[1] / c.f[2]; }
    const q = c.t.match(/^qr (\d+)$/), d = c.t.match(/^(\d+) dh$/); if (q) c.qr = +q[1]; if (d) c.dh = +d[1];
    const g = c.t.match(/^(\d+)°$/); if (g) c.deg = +g[1]; const e = c.t.match(/^(\d*)([a-z])$/); if (e) { c.k = +(e[1] || 1); c.v = e[2]; }
    return c;
  }
  const nm = c => (c.col && !c.base && !c.id ? c.t + ' one' : /^(round|square|heart|star)$/.test(c.t) && !c.s2 ? c.t + ' one' : c.id ? c.id + ' (' + c.t + ')' : c.n != null && !c.f ? comma(c.n) : /^\?\d$/.test(c.t) ? c.t : c.raw.replace('-', '−'));
  const ends = c => c.ones != null ? c.ones : Number.isInteger(c.n) ? Math.abs(c.n) % 10 : null;
  const divs = n => { for (let k = 2; k * k <= n; k++) if (n % k === 0) return [k, n / k]; return null; };
  const say3 = c => { const s = S3[c.s3]; return s ? s.w : S2[c.s2] ? S2[c.s2][1] : ''; };
  const num2 = t => { const m = String(t).replace(/−/g, '-').match(/-?\d[\d,]*(?:\.\d+)?(?: \d+\/\d+)?|\d+\/\d+/); if (!m) return null; const p = m[0].replace(/,/g, '').split(' '); const f = x => { const q = x.split('/'); return q[1] ? q[0] / q[1] : +x; }; return p.reduce((a, x) => a + f(x), 0); };
  // the rule a group's name says, or null (then only the set-up's answers can tell)
  function ruleOf(name, Q) {
    const g = lc(name).replace(/\b(?:cuboid|rectangular prism)/g, 'rectangular prism').replace(/^an? /, ''), N = num2(g), W = comma(N == null ? 0 : N); let m;
    if (/^(even|odd)$/.test(g)) { const p = g === 'even' ? 0 : 1; return { ask: 'Look at the ones digit. Even ends in 0, 2, 4, 6, 8.', key: 'ones', t: c => ends(c) == null ? null : ends(c) % 2 === p, why: c => `ends in ${ends(c)}` }; }
    if ((m = g.match(/^(?:multiple of|divides by|divisible by) (\d+)(?: and (\d+))?$/))) { const A = [+m[1]].concat(m[2] ? [+m[2]] : []); return { ask: A.length > 1 ? `Is it in the ${A[0]}s and in the ${A[1]}s?` : A[0] === 10 ? 'Does it end in 0?' : A[0] === 5 ? 'Does it end in 0 or 5?' : `Can we make it with groups of ${A[0]}, 0 left over?`, key: [5, 10].includes(A[0]) && A.length < 2 ? 'ones' : '',
      t: c => Number.isInteger(c.n) ? A.every(k => c.n % k === 0) : null, why: c => { const k = A.find(q => c.n % q) || A[0]; return A.length < 2 && k === 10 || A.length < 2 && k === 5 ? `ends in ${ends(c)}` : A.length > 1 && !(c.n % A[0]) && !(c.n % A[1]) ? `in the ${A[0]}s and in the ${A[1]}s` : c.n % k ? `${k} × ${Math.floor(c.n / k)} = ${k * Math.floor(c.n / k)}, ${c.n % k} left over` : `${k} × ${c.n / k} = ${comma(c.n)}`; } }; }
    if ((m = g.match(/^ends? in (\d)$|^ones digit (\d)$/))) { const d = +(m[1] || m[2]); return { ask: 'Look at the ones digit.', key: 'ones', t: c => ends(c) == null ? null : ends(c) === d, why: c => `ends in ${ends(c)}` }; }
    if ((m = g.match(/^rounds to ([\d,.]+)$/))) { const n = String(Q || '').replace(/,/g, '').match(/nearest (10+)\b/), st = /whole number/.test(Q || '') || /\./.test(m[1]) ? 1 : n ? +n[1] : (() => { let k = 1; while (k < N && N % (k * 10) === 0) k *= 10; return k; })();
      return { ask: st > 1 ? `Numbers from ${comma(N - st / 2)} to ${comma(N + st / 2 - 1)} round to ${W}.` : `Numbers from ${comma(N - st / 2)} up to, but not, ${comma(N + st / 2)} round to ${W}.`, sub: st > 1 ? `${comma(N - st / 2)} to ${comma(N + st / 2 - 1)}` : `${comma(N - st / 2)} up to ${comma(N + st / 2)}`, t: c => c.n == null ? null : c.n >= N - st / 2 - 1e-9 && c.n < N + st / 2 - 1e-9, why: c => c.n < N - st / 2 - 1e-9 ? `less than ${comma(N - st / 2)}` : c.n > N + st / 2 + 1e-9 ? `more than ${comma(N + st / 2)}` : Math.abs(c.n - N - st / 2) < 1e-9 ? `half way. It rounds up to ${comma(N + st)}` : Math.abs(c.n - N + st / 2) < 1e-9 ? 'half way. It rounds up' : `between ${comma(N - st / 2)} and ${comma(N + st / 2)}` }; }
    if ((m = g.match(/^between (\S+) and (\S+)$/))) { const a = +m[1], b = +m[2]; return { ask: `Is it more than ${a} and less than ${b}?`, t: c => c.n == null ? null : c.n > a && c.n < b, why: c => c.n < a ? `less than ${a}` : c.n > b ? `more than ${b}` : `more than ${a}, less than ${b}` }; }
    if (N != null && (m = g.match(/^(greater|more|longer|less|fewer|shorter) than /)) && !/\d (m|l|km|kg|cm)\b/.test(g)) { const up = /^(greater|more|longer)/.test(m[1]), feat = (g.match(/vertices|faces|sides/) || [])[0], T = g.replace(/ \(.*/, '').replace(/^\w+ than /, '').replace('-', '−');
      if (feat) return { ask: `Count the ${feat}. Is it ${up ? 'more' : 'fewer'} than ${N}?`, t: c => { const v = cnt(c, feat); return v == null ? null : up ? v > N : v < N; }, why: c => `${cnt(c, feat)} ${feat}` };
      return { ask: `Is it ${m[1]} than ${T}?`, t: c => c.n == null ? null : up ? c.n > N : c.n < N, why: c => `${c.n > N ? (m[1] === 'longer' || m[1] === 'shorter' ? 'longer' : 'more') : c.n < N ? (m[1] === 'longer' || m[1] === 'shorter' ? 'shorter' : 'less') : 'the same as'}${c.n === N ? '' : ' than'} ${T}` }; }
    if ((m = g.match(/^(\d+) or (shorter|less|more) ?(vertices)?/))) { const v = +m[1], up = m[2] === 'more', F = m[3]; return { ask: F ? `Count the ${F}.` : `Is it ${v} or ${m[2]}?`, t: c => { const x = F ? cnt(c, F) : c.n; return x == null ? null : up ? x >= v : x <= v; }, why: c => F ? `${cnt(c, F)} ${F}` : c.n > v ? `more than ${v}` : c.n === v ? `just ${v}` : `less than ${v}` }; }
    if (g === 'negative') return { ask: 'Is it less than 0? A negative number has a − sign.', t: c => c.n == null ? null : c.n < 0, why: c => c.n < 0 ? 'less than 0' : c.n === 0 ? '0 is not negative' : 'more than 0' };
    if (g === 'prime') return { ask: 'A prime has exactly 2 factors: 1 and itself.', t: c => Number.isInteger(c.n) && c.n > 0 ? c.n > 1 && !divs(c.n) : null, why: c => c.n === 1 ? 'only 1 factor' : divs(c.n) ? `${divs(c.n)[0]} × ${divs(c.n)[1]} = ${c.n}` : `only 1 × ${c.n}` };
    if (/^(square|cube) number$/.test(g)) { const p = g[0] === 's' ? 2 : 3, rt = n => Math.round(Math.pow(n, 1 / p)), pw = k => Math.pow(k, p), sh = k => Array(p).fill(k).join(' × '); return { ask: p === 2 ? 'Is it a number times itself?' : 'Is it a number times itself, times itself again?', t: c => Number.isInteger(c.n) ? pw(rt(c.n)) === c.n : null, why: c => { const k = rt(c.n); if (pw(k) === c.n) return `${sh(k)} = ${c.n}`; const lo = pw(k) > c.n ? k - 1 : k; return `between ${sh(lo)} and ${sh(lo + 1)}`; } }; }
    if (/unit fraction$/.test(g)) { const p = !/^non/.test(g); return { ask: 'Look at the top number. A unit fraction has 1 on top.', t: c => c.f ? (c.f[1] === 1) === p : null, why: c => `${c.f[1]} on top` }; }
    if ((m = g.match(/^(\d+) wholes?$/))) return { ask: 'Look at the wholes first.', t: c => c.n == null ? null : Math.floor(c.n) === +m[1], why: c => `${Math.floor(c.n)} whole${Math.floor(c.n) === 1 ? '' : 's'}` };
    if (/^(acute|obtuse|reflex|right)$/.test(g)) return { ask: 'Acute: less than 90°. Obtuse: more than 90°, less than 180°. Reflex: more than 180°.', t: c => { const d = c.deg != null ? c.deg : null; return d == null ? null : g === (d < 90 ? 'acute' : d === 90 ? 'right' : d < 180 ? 'obtuse' : d > 180 ? 'reflex' : ''); }, why: c => c.deg < 90 ? 'less than 90°' : c.deg === 90 ? 'just 90°' : c.deg < 180 ? 'between 90° and 180°' : 'more than 180°' };
    if ((m = g.match(/^(\d+)(?: in| inches)?$/))) return { ask: `Which cards say ${m[1]}?`, t: c => c.n == null ? null : c.n === +m[1], why: () => '' };
    if (g === 'we say it' && /100s/.test(Q || '')) return { ask: 'Count in 100s: 100, 200, 300. We say hundreds with 0 tens and 0 ones.', t: c => c.n == null ? null : c.n % 100 === 0 && c.n > 0, why: c => c.n % 100 ? 'not a whole hundred' : `${c.n / 100} hundreds` };
    if (/^riyals|^notes?$|^qr 1$|^qr \d+$/.test(g) || /^dirhams|^coins$|^\d+ dh$/.test(g)) { const q = /^riyals|^note/.test(g), d = /^dirhams|^coins/.test(g), v = g.match(/\d+/); return { money: q || d, ask: q || d ? 'QR is riyals: a paper note. dh is dirhams: a round coin.' : `Read each one. Does it say ${g.replace('qr', 'QR')}?`, t: c => c.qr == null && c.dh == null ? null : q ? c.qr != null : d ? c.dh != null : /^qr/.test(g) ? c.qr === +v[0] : c.dh === +v[0], yn: !q && !d, why: c => q || d ? (c.qr != null ? 'a paper note' : 'a round coin') : '' }; }
    if (g === 'real note') return { ask: 'Riyal notes are 1, 5, 10, 50, 100, 200 and 500.', t: c => c.qr == null ? null : NOTES.includes(c.qr), why: c => NOTES.includes(c.qr) ? 'a riyal note' : `there is no ${c.qr}` };
    if ((m = g.match(/^(30|31) days$/))) return { ask: '30 days: April, June, September, November. February has 28 or 29. The others have 31.', t: c => (m[1] === '30' ? M30 : M31).includes(c.t) ? true : (m[1] === '30' ? M31 : M30).includes(c.t) ? false : null, why: c => `${M30.includes(c.t) ? 30 : 31} days` };
    if (/^(seconds|minutes|hours)$/.test(g)) { const k = ['seconds', 'minutes', 'hours'].indexOf(g); return { time: 1, ask: 'Is it very short, short, or long?', t: c => c.t in LAST ? LAST[c.t] === k : null, why: c => ['very short', 'not so quick, not so long', 'a long part of the day'][LAST[c.t]] }; }
    // shapes
    const F3 = (ask, t, why) => ({ ask, t: c => c.s3 ? t(S3[c.s3], c) : null, why: c => why ? why(S3[c.s3], c) : say3(c) });
    if (/^(flat|2d|flat \(2d\)|flat shape)$/.test(g) || /^(solid|3d|solid \(3d\)|solid shape)$/.test(g)) { const fl = /^(flat|2d)/.test(g); if (g === 'flat' && /curved/.test(Q || '')) return F3('Feel the outside. Is it flat or curved?', s => !s.c); return { ask: 'Flat shapes are 2D. Solid shapes are 3D: we can hold them.', t: c => c.s2 ? fl : c.s3 ? !fl : null, why: c => c.s2 ? 'flat' : 'solid' }; }
    if (/^(has )?a? ?curved( surface)?$/.test(g) && !/side/.test(g)) { if (/straight/.test(Q || '')) return { ask: 'Is it round, or does it have straight sides?', t: c => c.s2 ? !S2[c.s2][0] : null, why: c => S2[c.s2][1] }; return F3('Does it have a curved surface?', s => !!s.c); }
    if (/^(only )?flat faces$/.test(g)) return F3('Are all the faces flat?', s => !s.c);
    if (g === 'curved sides' || g === 'straight sides') { const cu = g[0] === 'c'; return { ask: 'Look at the sides. Are they straight or curved?', t: c => c.s2 ? cu === !S2[c.s2][0] : null, why: c => S2[c.s2][1] }; }
    if (g === 'corners' || g === 'no corners') { const y = g === 'corners'; return { ask: 'Does it have corners?', t: c => c.s2 ? y === !!S2[c.s2][0] : null, why: c => S2[c.s2][0] ? `${S2[c.s2][0]} corners` : 'round, no corners' }; }
    if (g === 'rolls') return { ask: 'Does it have a curved side to roll on?', t: c => c.s3 ? !!S3[c.s3].c : c.s2 ? c.s2 === 'circle' : null, why: c => c.s2 ? (c.s2 === 'circle' ? 'round, no corners' : 'straight sides and corners') : S3[c.s3].c ? 'a curved side' : 'only flat faces' };
    if (g === 'stacks') return { ask: 'Is it flat on the top and on the bottom?', t: c => !c.s3 ? null : /prism|cube|cylinder/.test(c.s3) && c.base !== 'tent', why: c => /prism|cube|cylinder/.test(c.s3) ? 'flat top and flat bottom' : c.s3 === 'sphere' ? 'round all over' : 'a point on top' };
    if (g === 'rolls and stacks') return F3('Does it have a curved side? Is it flat on 2 ends?', (s, c) => c.s3 === 'cylinder', (s, c) => c.s3 === 'cylinder' ? 'a curved side to roll, 2 flat faces to stack' : s.w);
    if (g === 'flat face') return F3('Does it have a flat face to sit on?', s => s.f > 0);
    if (g === 'has points') return { ask: 'Does it have points?', t: c => c.base === 'star' ? true : c.s2 === 'circle' || c.s3 === 'sphere' ? false : null, why: () => '' };
    if (g === 'round all over' || g === 'rolls every way') return F3('Is it round all over?', (s, c) => c.s3 === 'sphere');
    if (g === 'has a point') return F3('Does it have a point?', (s, c) => /cone|pyramid/.test(c.s3));
    if (g === '2 flat circle faces' || g === 'circle faces') return F3('Can we see flat circle faces?', (s, c) => c.s3 === 'cylinder');
    if (/square faces|faces squares/.test(g)) return F3('Are the faces squares?', (s, c) => c.s3 === 'cube');
    if (g === 'no flat faces') return F3('Is it round all over?', (s, c) => c.s3 === 'sphere');
    if ((m = g.match(/^(even|odd) vertices$/))) return { ask: 'Count the vertices (corners).', t: c => c.s3 && c.s3 !== 'cone' ? S3[c.s3].v % 2 === (m[1] === 'odd' ? 1 : 0) : null, why: c => `${S3[c.s3].v} vertices` };
    if ((m = g.match(/^(\d+|no) (sides|faces|vertices|corners)$/))) { const v = m[1] === 'no' ? 0 : +m[1]; return { ask: `Count the ${m[2]}.`, t: c => { const x = cnt(c, m[2]); return x == null ? null : x === v; }, why: c => { const x = cnt(c, m[2]); return x ? `${x} ${m[2]}` : c.s2 ? 'round, no straight sides' : `0 ${m[2]}`; } }; }
    if (g === 'quadrilateral') return { ask: 'A quadrilateral has 4 straight sides.', t: c => c.s2 ? S2[c.s2][0] === 4 : null, why: c => `${S2[c.s2][0]} sides` };
    if (g === 'polygon') return { ask: 'A polygon is closed and has only straight sides.', t: c => c.s2 ? !!S2[c.s2][0] : null, why: c => S2[c.s2][0] ? `${S2[c.s2][0]} straight sides` : 'a curved side' };
    if (g === 'regular' || g === 'irregular') { const p = g === 'regular', k = c => c.adj === 'regular' ? 1 : /^(irregular|uneven)$/.test(c.adj) ? 0 : c.full in REG ? REG[c.full] : null; return { ask: 'Regular: all the sides are equal and all the angles are equal.', t: c => k(c) == null ? null : !!k(c) === p, why: c => k(c) ? 'equal sides, equal angles' : c.base === 'rhombus' ? 'the angles are not all equal' : 'the sides are not all equal' }; }
    if (/^formula/.test(g)) return { ask: 'A formula has an = sign.', t: c => /[a-z]/.test(c.t) ? /=/.test(c.t) : null, why: c => /=/.test(c.t) ? 'it has an = sign' : 'no = sign' };
    // a color, a size, holes, or the thing's own name
    if (COL[g]) return { attr: 'color', ask: 'Look at the color.', t: c => c.col || HUE[c.base] ? (c.col || HUE[c.base]) === g : null, why: () => '' };
    if (g === 'big' || g === 'small' || g === 'bigger' || g === 'smaller') return { attr: 'size', ask: 'Look at the size: big or small.', t: c => c.size ? c.size === g.replace(/g?er$/, '') : null, why: () => '' };
    if (g === 'round') return { attr: 'shape', ask: 'Is it round? Round has no corners.', t: c => /^round\b/.test(c.t) || c.s2 === 'circle' || (c.s2 || /^(square|heart|star|triangle)\b/.test(c.t) ? false : null), why: () => '' };
    const KB = [[/^can fly$/, FLY, 'Can it fly?'], [/^animals?$/, ANIM, 'Is it an animal?'], [/^fruit$/, FRUIT, 'Is it a fruit?'], [/^lunch set$/, LUNCH, 'Is it for lunch? Do we eat it or drink it?']].find(z => z[0].test(g)); if (KB) return { ask: KB[2], t: c => c.base in KB[1] ? !!KB[1][c.base] : null, why: () => '' };
    if (g === 'full') return { ask: 'Is it full to the top?', t: c => /^(full|half|empty)$/.test(c.t) ? c.t === 'full' : null, why: () => '' };
    const inf = INFO.find(z => z[0].test(g)); if (inf) return { ask: inf[1].replace('$', g.replace(/^part of /, '')), t: () => null, why: () => '' };
    const b = one(g.replace(/ \(.*\)$/, '').replace(/^(the )?same as (the )?/, '').replace(/ (shadow|card)$/, ''));
    if (/^\d+ holes$/.test(g)) return { attr: 'holes', ask: 'Count the holes.', t: c => /holes/.test(c.t) ? c.t === g : null, why: () => '' };
    if (S3[b] || S2[b] && !/^almost/.test(g)) return { attr: 'shape', ask: S3[b] ? `Look at the faces. A ${b}: ${S3[b].w}.` : `Look at the sides. A ${b}: ${S2[b][1]}.`, t: c => S2[b] && c.s2 ? c.s2 === b : S3[b] && c.s3 ? c.s3 === b || b === 'pyramid' && /pyramid/.test(c.s3) : (c.s2 || c.s3 || c.id && /^[a-z ]+$/.test(c.t)) ? false : null, why: say3 };
    const cc = b.match(/^(\w+) (\w+)$/); if (cc && COL[cc[1]] && S2[cc[2]]) return { attr: 'color and shape', ask: 'Look at the color and at the shape.', t: c => c.col && c.s2 ? c.col === cc[1] && c.s2 === cc[2] : null, why: () => '' };
    return { attr: 'kind', name: b, ask: 'Say the name of each one.', t: c => c.base === b || c.t === b ? true : null, why: () => '' };
  }
  // boxes only the set-up's own answers can fill: still the question to ask
  const kb = (y, n) => Object.assign(Object.fromEntries(y.split(' ').map(k => [k, 1])), Object.fromEntries(n.split(' ').map(k => [k, 0]))), FLY = kb('bird bee duck plane butterfly', 'cow dog cat fish car horse sheep'), FRUIT = kb('apple banana pear orange strawberry melon', 'car ball pencil book spoon cup teddy'), HUE = { acorn: 'brown', stick: 'brown', 'pine cone': 'brown', stone: 'gray' }, ANIM = kb('cow sheep cat dog bird duck fish horse bee butterfly rabbit', 'car ball cup spoon book pencil truck house'), LUNCH = kb('sandwich apple drink banana', 'ball pencil car book teddy sock');
  const INFO = [[/^(heavy|light)$|^heavier than/, 'Is it hard to lift?'], [/^(kilograms|grams)$/, 'Kilograms are for heavy things. Grams are for light things.'], [/^(centimeters|cm|meters|m|km)$/, 'Is it short, long or very long?'], [/^(long|short)er than 1 m$/, 'Think of a meter stick. Is it longer?'], [/1 l$/, 'Think of a big water bottle. It holds about 1 liter.'],
    [/^part of /, 'Is it in $? Then it is a part.'], [/^holds (more|less)$/, 'Which one can we put more in?'], [/^(big|small) bear$/, 'Big things are for the big bear. Small things are for the small bear.'], [/^(metric|(?:imperial|customary))$/, 'Metric: meters, grams, liters. Customary: feet, inches, pounds, ounces.'],
    [/^fruit/, 'Is it a fruit?'], [/^can fly/, 'Can it fly?'], [/exchange|^both$/, 'Look at the ones, then at the tens. Can we take away?'], [/^(small|long|tall|big) box$|fits in the box|^too big/, 'Try each one. Which box does it fit?'], [/^(full|empty|water inside)$/, 'Is there water in it? How high?'], [/^factor of/, 'Which numbers divide it with 0 left over?']];
  function cnt(c, w) { if (w === 'sides' || w === 'corners') return c.s2 && c.s2 !== 'star' ? S2[c.s2][0] : null; const s = S3[c.s3]; return !s ? null : w === 'faces' ? (s.c ? null : s.f) : c.s3 === 'cone' ? 0 : s.v; }
  const NEG = /^(not\b|no pair|does not|do not|no curved|we do not|other |odd one out|different|expression|none|neither)/;
  /* the box each card belongs in: { at: [box or -1], R: [rule or null] }. A "not ..." group takes what the other group does not. */
  function boxesOf(s, Q) {
    const C = s.items.map(look), G = s.groups, R = G.map(g => NEG.test(lc(g)) ? null : ruleOf(g, Q + ' ' + G.join(' ')));
    const given = i => { const a = Array.isArray(s.answers) ? s.answers[i] : null; if (a == null) return -1; const k = typeof a === 'number' ? a : G.findIndex(g => lc(g) === lc(a)); return k >= 0 && k < G.length ? k : -1; };
    const names = R.every(r => !r || r.name) && C.some((c, i) => R.some(r => r && r.t(c)) || given(i) >= 0), at = C.map((c, i) => {
      const t = R.map(r => r ? r.t(c) : null), y = t.map((v, k) => v === true ? k : -1).filter(k => k >= 0), a = given(i), neg = G.findIndex(g => NEG.test(lc(g)));
      let e = y.length === 1 ? y[0] : y.length > 1 ? -2 : neg >= 0 && G.length === 2 && (t[1 - neg] === false || names && a < 0) ? neg : -1;
      if (e === -2) return -1;
      if (a >= 0 && e >= 0 && a !== e) return -1;
      return a >= 0 ? a : e;
    });
    // "the same" / "different": the card that comes more than once
    const sm = G.findIndex(g => /^the same$|^matching pair$/.test(lc(g))); if (sm >= 0 && G.length === 2 && at.every((k, i) => given(i) < 0)) { const m = C.map(c => C.filter(x => x.t === c.t).length > 1); if (m.some(Boolean)) m.forEach((v, i) => { at[i] = v ? sm : 1 - sm; }); R[sm] = { ask: 'Which cards are the same?', t: () => null, why: () => '' }; }
    return { at, R, C, neg: G.findIndex(g => NEG.test(lc(g))) };
  }

  /* ---------------- the pictures on the cards: shapes, solids, coins and notes, the kit's own pictures (100 × 100 box) */
  window.AwsajSorterArt = t => art(look(t));
  // the 2nd of the 3 triangles is the slide's 2nd one, in its color
  const pics = C => { const N = {}; C.forEach(c => { const k = c.base + c.col; c.at = N[k] = k in N ? N[k] + 1 : 0; }); C.forEach(c => { c.of = N[c.base + c.col] + 1; }); return C.map(art); };
  const pt = P => P.map(p => p.join(',')).join(' '), ng = (n, r, rot) => Array.from({ length: n }, (_, i) => { const t = (rot + i * 360 / n) * Math.PI / 180; return [+(50 + r * Math.cos(t)).toFixed(1), +(50 + r * Math.sin(t)).toFixed(1)]; });
  function art(c) {
    const SL = window.AwsajSlide, own = c.s2 && SL ? SL.shapeCol(c.s2, COL[c.col], c.at, c.of) : '', st = `stroke="${INK}" stroke-width="4" stroke-linejoin="round"`, F = own || COL[c.col] || '', f = F || (c.s3 ? '#a9d4f2' : '#ffd8a8'), poly = (P, x) => `<polygon points="${pt(P)}" fill="${x || f}" ${st}/>`, L = d => `<path d="${d}" fill="none" ${st}/>`, dash = d => `<path d="${d}" fill="none" stroke="${INK}" stroke-width="2.5" stroke-dasharray="6 5"/>`, dk = x => `<g>${x}</g>`;
    if (SL && !own && !c.id && /^(circle|square|star|heart|round)$/.test(c.base)) { const b = c.base, bt = /circle|round/.test(b) ? 'button' : b + ' button'; if (SL.things().some(q => q.k === bt) && !(b === 'heart' || b === 'star') || SL.things().some(q => q.k === bt) && !SL.shapeCol(b)) return SL.art(bt, F, c.at); }      // the slide sorts buttons: the hearts are heart buttons
    if (c.qr != null) return `<rect x="4" y="22" width="92" height="56" rx="6" fill="#d8efd9" ${st}/><circle cx="50" cy="50" r="19" fill="#fff" stroke="${INK}" stroke-width="2.5"/><text x="50" y="52" font-size="${c.qr > 99 ? 19 : 25}" font-weight="800" fill="${INK}" text-anchor="middle" dominant-baseline="middle">${c.qr}</text>`;
    if (c.dh != null) return `<circle cx="50" cy="50" r="36" fill="${c.dh > 10 ? '#dfe5ea' : '#e9b872'}" ${st}/><circle cx="50" cy="50" r="28" fill="none" stroke="${INK}" stroke-width="2"/><text x="50" y="52" font-size="30" font-weight="800" fill="${INK}" text-anchor="middle" dominant-baseline="middle">${c.dh}</text>`;
    if (/ holes$/.test(c.t)) { const n = parseInt(c.t, 10); return `<circle cx="50" cy="50" r="40" fill="#ffd8a8" ${st}/>` + ng(n, 16, n === 4 ? 45 : 0).map(p => `<circle cx="${p[0]}" cy="${p[1]}" r="6" fill="#fff" stroke="${INK}" stroke-width="3"/>`).join(''); }
    const b = c.base, sa = !c.s2 && SL && (S3[b] && SL.solid(b, F, c.at) || SL.art(b, F, c.at)); if (sa) return sa;      // the slides' own drawing
    if (/^(full|half|empty)$/.test(c.t) || /^(first|second) cup$/.test(c.t)) { const h = c.t === 'full' || c.t === 'first cup' ? 52 : c.t === 'half' ? 28 : 0; return `${h ? `<rect x="26" y="${84 - h}" width="48" height="${h}" fill="#7cc4f0"/>` : ''}<path d="M24 20 V86 H76 V20" fill="none" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>`; }
    if (c.s2) {
      if (b === 'circle') return `<circle cx="50" cy="50" r="38" fill="${f}" ${st}/>`; if (b === 'oval') return `<ellipse cx="50" cy="50" rx="44" ry="27" fill="${f}" ${st}/>`; if (b === 'semicircle') return `<path d="M8 68 A42 42 0 0 1 92 68 Z" fill="${f}" ${st}/>`;
      if (b === 'star') return poly(Array.from({ length: 10 }, (_, i) => { const t = (i * 36 - 90) * Math.PI / 180, r = i % 2 ? 19 : 44; return [+(50 + r * Math.cos(t)).toFixed(1), +(54 + r * Math.sin(t)).toFixed(1)]; }), F || '#ffe08a');
      const P = { square: c.turn ? ng(4, 44, 0) : [[16, 16], [84, 16], [84, 84], [16, 84]], rectangle: [[5, 27], [95, 27], [95, 73], [5, 73]], pentagon: c.adj === 'uneven' || c.adj === 'irregular' ? [[12, 84], [8, 42], [48, 12], [92, 52], [70, 86]] : ng(5, 42, -90), hexagon: c.adj === 'irregular' ? [[10, 60], [28, 18], [60, 12], [92, 34], [72, 60], [60, 88]] : ng(6, 42, 0), octagon: ng(8, 42, 22.5),
        kite: [[50, 5], [78, 36], [50, 95], [22, 36]], trapezoid: [[28, 24], [72, 24], [95, 78], [5, 78]], parallelogram: [[28, 24], [97, 24], [72, 78], [3, 78]], rhombus: [[50, 10], [92, 50], [50, 90], [8, 50]],
        triangle: c.adj === 'right' ? [[16, 14], [16, 84], [88, 84]] : c.adj === 'upside-down' ? [[10, 20], [90, 20], [50, 88]] : c.adj === 'long' ? [[4, 74], [96, 74], [70, 30]] : c.adj === 'isosceles' ? [[50, 6], [76, 92], [24, 92]] : c.adj === 'scalene' ? [[6, 82], [94, 82], [30, 22]] : [[50, 13], [92, 85], [8, 85]] }[b]; return P ? poly(P) : '';
    }
    if (c.s3 && (S3[b] || /^(ball|can|tin|drum|dice|box|party hat)$/.test(b))) {
      const lt = '#d3eafa', dkc = '#7fb9e2', T = F ? [F, F, F] : [f, lt, dkc], sh = c.s3;
      if (sh === 'cube') return poly([[12, 34], [64, 34], [64, 88], [12, 88]], T[0]) + poly([[12, 34], [34, 12], [86, 12], [64, 34]], T[1]) + poly([[64, 34], [86, 12], [86, 66], [64, 88]], T[2]) + (b === 'dice' ? [[25, 47], [38, 61], [51, 75]].map(p => `<circle cx="${p[0]}" cy="${p[1]}" r="5" fill="${INK}"/>`).join('') : '');
      if (sh === 'rectangular prism') return poly([[4, 42], [76, 42], [76, 82], [4, 82]], T[0]) + poly([[4, 42], [22, 22], [94, 22], [76, 42]], T[1]) + poly([[76, 42], [94, 22], [94, 62], [76, 82]], T[2]);
      if (sh === 'sphere') return `<circle cx="50" cy="50" r="40" fill="${T[0]}" ${st}/><path d="M10 50 A40 13 0 0 0 90 50" fill="none" stroke="${INK}" stroke-width="3"/>` + dash('M10 50 A40 13 0 0 1 90 50');
      if (sh === 'cylinder') return `<path d="M22 22 V80 A28 11 0 0 0 78 80 V22" fill="${T[0]}" ${st}/><ellipse cx="50" cy="22" rx="28" ry="11" fill="${T[1]}" ${st}/>`;
      if (sh === 'cone') return `<path d="M50 7 L85 78 A35 13 0 0 1 15 78 Z" fill="${T[0]}" ${st}/>` + dash('M15 78 A35 13 0 0 1 85 78');
      if (/pyramid/.test(sh)) return poly([[50, 7], [10, 74], [60, 92]], T[0]) + poly([[50, 7], [60, 92], [93, 64]], T[2]) + (sh === 'triangular pyramid' ? dash('M10 74 L93 64') : dash('M10 74 L43 50 L93 64 M43 50 L50 7'));
      if (sh === 'triangular prism') return poly([[6, 84], [36, 28], [64, 84]], T[0]) + poly([[36, 28], [68, 12], [96, 68], [64, 84]], T[2]);
    }
    if (c.col && !b) return SL && (SL.oneOf(c.col) || (L => L.length ? SL.art(L[c.at % L.length].k, F) : '')(SL.things().filter(q => / ?button$/.test(q.k) && SL.name(q.c) === c.col))) || `<circle cx="50" cy="50" r="36" fill="${F}" ${st}/>`;
    const P = window.AwsajPC, k = P && (P.hasKind(b) ? b : ''); void L; void dk; return k ? P.pic(k, F || P.kindCol(k), 4, 4, 92) : '';
  }
  // a card's words on 1 or 2 lines
  const wrap = t => { t = String(t); if (t.length < 11 || !/ /.test(t) || /\d\/\d/.test(t)) return [t]; const w = t.split(' '); let best = [t], m = t.length; for (let i = 1; i < w.length; i++) { const p = [w.slice(0, i).join(' '), w.slice(i).join(' ')], l = Math.max(p[0].length, p[1].length); if (l < m) { m = l; best = p; } } return best; };
  const TW1 = t => String(t).length * 0.58;
  let DL = null;
  /* the step's picture: the pile on top (each card keeps its own slot), the boxes below in their colors. The cards are as big
     as the room allows. At the end the empty pile tells the answer. */
  function drawDm(ctx, D) {
    const s = ctx.s, C = s.items.map(look), n = C.length, G = D.G || s.groups.map(gName), rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, W = 900, H = rm.w > 40 && rm.h > 40 ? Math.max(400, Math.min(1000, W * rm.h / rm.w)) : 470, fz = rm.w > 40 ? Math.max(24, Math.min(40, 16.5 * W / rm.w)) : 25;
    const T = (x, y, t, z, col, an) => /\d\/\d/.test(t) && window.AwsajW1 ? window.AwsajW1.textSVG(x, y, t, z, 'w4-t') : `<text x="${x}" y="${y}" font-size="${z}" font-weight="800" fill="${col || INK}" text-anchor="${an || 'middle'}" dominant-baseline="middle">${TK.util.esc(t)}</text>`;
    const A = pics(C), lab = C.map(c => wrap(c.id ? c.id + ' ' + c.t : c.n != null || c.ones != null ? nm(c) : c.raw.replace('-', '−'))), pic = A.some(Boolean), num = C.every(c => c.n != null || c.ones != null || c.v), g = [];
    if (D.scale) return scaleDm(ctx, D, { W, H, T, A, lab, fz, C, G });
    const ngp = G.length, bw = (W - 20 - (ngp - 1) * 12) / ngp, tag = G.map((q, k) => { const t = D.seen ? (D.seen.includes(k) ? cap(q) : '?') : D.hid ? '?' : cap(q); return TW1(cap(q)) * fz * 1.15 > bw - 20 && t !== '?' ? wrap(t) : [t]; }), hd = fz * 1.2 * Math.max(...G.map(q => TW1(cap(q)) * fz * 1.15 > bw - 20 ? wrap(cap(q)).length : 1)) + 14, sb = D.sub ? fz + 8 : 0, ft = D.sum || D.cnt ? fz * 1.5 + 6 : 0, cntIn = k => s.items.filter((_, i) => (D.lab ? 0 : FIN[i]) === k).length;
    const FIN = D.fin || s._at || C.map((_, i) => D.at[i]); let best = null;
    for (let k = 1.7; k >= 0.6; k -= 0.05) {
      const fr = C.some(c => c.f), tz = num ? Math.max(fz, 40 * k) : pic ? fz : Math.max(fz, 30 * k), tw = Math.max(...lab.map(L => Math.max(...L.map(TW1)))) * tz + 22, lines = Math.max(...lab.map(L => L.length)), ih = pic ? 84 * k : 0, cw = Math.max(tw, ih + 16, 70), ch = (num && !pic ? tz * (fr ? 1.9 : 1) + 26 : lines * tz * 1.08 + 12) + ih;
      const per = Math.max(1, Math.floor((W - 30 + 10) / (cw + 10))), pr = Math.ceil(n / per), ph = D.at.every(q => q >= 0) && (D.res != null || D.hid != null) ? (D.ord ? fz * 3 : D.res ? fz * 1.5 + 22 : 0) : pr * (ch + 10) + 14, bper = Math.max(1, Math.floor((bw - 16 + 8) / (cw + 8))), br = Math.max(1, ...G.map((_, q) => Math.ceil(cntIn(q) / bper))), need = ph + 14 + hd + sb + br * (ch + 8) + ft + 16;
      const o = { k, tz, cw: Math.min(cw, bw - 16), ch, ih, per, ph, bper, need, pr }; if (need <= H && cw <= bw - 14) { best = o; break; } if (!best || need < best.need) best = o;
    }
    const { tz, cw, ch, ih, per, ph, bper } = best, HH = Math.max(H, best.need), by = ph ? ph + 14 : 8, bh = HH - by - 6;
    if (ph) g.push(`<rect x="6" y="5" width="${W - 12}" height="${ph - 4}" rx="16" fill="#f4f6f9" stroke="#c3ccd6" stroke-width="3"/>`);
    const all = D.at.every(k => k >= 0) || D.res, pile = C.map((_, i) => { const r = Math.floor(i / per), c = i % per, m = Math.min(per, n - r * per); return [(W - m * (cw + 10) + 10) / 2 + c * (cw + 10), 12 + r * (ch + 10)]; });
    if (!all) pile.forEach((p, i) => { if (D.at[i] >= 0) g.push(`<rect x="${p[0] + 2}" y="${p[1] + 2}" width="${cw - 4}" height="${ch - 4}" rx="12" fill="none" stroke="#c3ccd6" stroke-width="3" stroke-dasharray="8 7"/>`); });
    G.forEach((nmk, k) => { const x = 10 + k * (bw + 12), [f, e] = KF[KC[k]] || KF.y, wl = tag[k], z = Math.min(fz * 1.15, (bw - 16) / Math.max(...wl.map(TW1))); void nmk;
      g.push(`<g data-dbox="${k}"><rect data-r="1" x="${x}" y="${by}" width="${bw}" height="${bh}" rx="16" fill="#fff" stroke="${e}" stroke-width="5"/><path d="M${x + 2.5} ${by + hd} V${by + 18} q0 -15 15 -15 H${x + bw - 17.5} q15 0 15 15 V${by + hd} Z" fill="${f}"/>${wl.map((q, j) => T(x + bw / 2, by + hd / 2 + 2 + (j - (wl.length - 1) / 2) * z * 1.02, q, z, D.lab ? BLUE : '')).join('')}${D.sub && D.sub[k] ? T(x + bw / 2, by + hd + sb / 2 + 2, D.sub[k], Math.min(fz, (bw - 16) / TW1(D.sub[k])), '#5b6673') : ''}</g>`); });
    const seen = {}, now = C.map((_, i) => { const k = D.at[i]; if (k < 0) return pile[i]; const L = D.at.map((q, j) => q === k ? j : -1).filter(j => j >= 0), j = L.indexOf(i), r = Math.floor(j / bper), c = j % bper, m = Math.min(bper, L.length - r * bper), x = 10 + k * (bw + 12); void seen; return [x + (bw - m * (cw + 8) + 8) / 2 + c * (cw + 8), by + hd + sb + 8 + r * (ch + 8)]; });
    if (D.sum) Object.keys(D.sum).forEach(k => { const x = 10 + k * (bw + 12) + bw / 2, y = HH - 14 - ft / 2; g.push(`<g data-sum="${k}">${T(x, y, D.sum[k], fz * 1.35)}</g>`); });
    if (D.cnt) G.forEach((_, k) => g.push(`<g data-cnt="${k}">${T(10 + k * (bw + 12) + bw / 2, HH - 14 - ft / 2, String(D.at.filter(q => q === k).length), fz * 1.45, D.num && D.at[D.num[0]] !== k ? '#5b6673' : BLUE)}</g>`));
    if (D.res && D.at.some(k => k >= 0)) { const z = Math.min(ph * 0.6, 50, (W - 60) / TW1(D.res)); if (D.ord) g.push(`<g data-res="1">${D.ord.map((t, i) => { const w = (W - 40) / D.ord.length; return T(20 + w * (i + .5), ph / 2 + 3, t, fz * 1.3, BLUE) + (i ? T(20 + w * i, ph / 2 + 3, D.sg, fz * 1.4, BLUE) : ''); }).join('')}</g>`); else if (D.at.every(k => k >= 0)) g.push(`<g data-res="1">${T(W / 2, ph / 2 + 3, D.res, z, BLUE)}</g>`); }
    // cards that hold water, side by side: each at its true relative size (a cup is smaller than a bucket)
    const HOLDS = { spoon: .42, cup: .5, mug: .5, bottle: .62, pitcher: .78, bucket: 1, bath: 1 }, TRUE = new Set(C.map(c => c.base)).size > 1 && C.every(c => HOLDS[c.base] && !c.size);
    const RG = D.ring || [], ord = C.map((_, i) => i), dim = D.only || (RG.length && RG.length < n ? null : null);
    ord.forEach(i => { const [x, y] = now[i], c = C[i], k = D.at[i], e = k >= 0 ? (KF[KC[k]] || KF.y)[1] : '#d4a514', r = RG.includes(i), lit = (D.lit || []).includes(i), iz = c.size === 'small' ? ih * 0.62 : ih * (TRUE ? HOLDS[c.base] : 1), L = lab[i], ty = y + ch - 6 - (L.length - 0.5) * tz * 1.05, off = dim && !dim.includes(i);
      let t = L.map((q, j) => T(x + cw / 2, (pic && A[i] ? ty : y + ch / 2 + 1 - (L.length - 1) * tz * 0.53) + j * tz * 1.05, q, Math.min(tz, (cw - 10) / TW1(q)))).join('');
      if (KEYD(s) && c.n != null && !pic) { const q = L[0]; t = `<text x="${x + cw / 2}" y="${y + ch / 2 + 1}" font-size="${tz}" font-weight="800" fill="${INK}" text-anchor="middle" dominant-baseline="middle">${TK.util.esc(q.slice(0, -1))}<tspan fill="#b85a14" text-decoration="underline">${q.slice(-1)}</tspan></text>`; }
      g.push(`<g data-dc="${i}"${off ? ' opacity=".35"' : ''}><rect x="${x + 2}" y="${y + 2}" width="${cw - 4}" height="${ch - 4}" rx="12" fill="${lit ? '#fff3c4' : '#fff'}" stroke="${r ? BLUE : e}" stroke-width="${r ? 8 : 4}"/>${A[i] ? `<svg x="${x + (cw - iz) / 2}" y="${y + 6 + (ih - iz) / 2}" width="${iz}" height="${iz}" viewBox="0 0 100 100" overflow="visible">${A[i]}</svg>` : ''}${t}</g>`);
      if (D.num && D.num.includes(i)) g.push(`<g data-num="1"><circle cx="${x + cw - 14}" cy="${y + 14}" r="${fz * 0.72}" fill="${BLUE}" stroke="#fff" stroke-width="3"/>${T(x + cw - 14, y + 16, String(D.num.indexOf(i) + 1), fz, '#fff')}</g>`); });
    DL = { pile, now };
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${HH}" xmlns="${NS}" role="img" aria-label="Sorting">${g.join('')}</svg>`; NOW = ctx.v.box.querySelector('svg'); size(ctx, W, HH);
  }
  const KEYD = s => s.groups.some(g => /^(even|odd)$|multiple of (5|10)$|ends? in \d$/i.test(String(g)));
  // the balance: a beam on a post, a card on each pan; the heavier side goes down
  function scaleDm(ctx, D, o) {
    const { W, T, A, lab, fz, C, G } = o, H = Math.max(420, Math.min(o.H, 640)), cx = W / 2, py = H * 0.5, R = 290, sg = D.hi === 0 ? -1 : 1, an = D.tilt ? 9 * sg : 0, dy = D.tilt ? Math.round(R * Math.sin(9 * Math.PI / 180)) : 0, cw = 250, ih = A.some(Boolean) ? 96 : 0, tz = Math.max(fz, 34), ch = ih + tz + 24, g = [];
    g.push(`<path d="M${cx - 16} ${H - 30} L${cx - 8} ${py} H${cx + 8} L${cx + 16} ${H - 30} Z" fill="#8a93a0" stroke="${INK}" stroke-width="4"/><rect x="${cx - 110}" y="${H - 34}" width="220" height="22" rx="8" fill="#8a93a0" stroke="${INK}" stroke-width="4"/>`);
    g.push(`<g data-beam="${an}" style="transform-box:view-box;transform-origin:${cx}px ${py}px"><rect x="${cx - R}" y="${py - 9}" width="${2 * R}" height="18" rx="9" fill="#d3a06a" stroke="${INK}" stroke-width="4" transform="rotate(${an} ${cx} ${py})"/></g><circle cx="${cx}" cy="${py}" r="14" fill="${INK}"/>`);
    [0, 1].forEach(i => { const x = cx + (i ? R - 20 : 20 - R), dn = i === D.hi, d = D.tilt ? (dn ? dy : -dy) : 0, y = py + d - 14, r = (D.ring || []).includes(i), k = dn ? G.findIndex(q => /^heav/i.test(q)) : G.findIndex(q => /^li/i.test(q)), [f, e] = KF[KC[k]];
      g.push(`<g data-pan="${d}"><rect x="${x - cw / 2 - 6}" y="${y - 12}" width="${cw + 12}" height="14" rx="7" fill="#5b6673"/><g data-dc="${i}"><rect x="${x - cw / 2 + 10}" y="${y - 14 - ch}" width="${cw - 20}" height="${ch}" rx="14" fill="#fff" stroke="${r ? BLUE : '#d4a514'}" stroke-width="${r ? 8 : 5}"/>${A[i] ? `<svg x="${x - ih / 2}" y="${y - 10 - ch}" width="${ih}" height="${ih}" viewBox="0 0 100 100" overflow="visible">${A[i]}</svg>` : ''}${T(x, y - 14 - (tz + 18) / 2, lab[i].join(' '), Math.min(tz, (cw - 36) / TW1(lab[i].join(' '))))}</g></g>`);
      if ((D.lab || []).includes(i)) { const yy = dn ? y + 50 : y + 50, t = G[k]; g.push(`<g data-hl="${i}"><rect x="${x - 95}" y="${yy - 28}" width="190" height="56" rx="12" fill="${f}" stroke="${e}" stroke-width="4"/>${T(x, yy + 2, cap(t), Math.min(36, 170 / TW1(t)))}</g>`); } });
    if (D.res) g.push(`<g data-res="1">${T(cx, 30, D.res, Math.min(44, 800 / TW1(D.res)), BLUE)}</g>`);
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Scale">${g.join('')}</svg>`; NOW = ctx.v.box.querySelector('svg'); void C; size(ctx, W, H);
  }

  /* ---------------- Show me: the rule in a question, then each card is asked the question and slides to its box (its slot in
     the pile stays), then what the problem asks: the cards to circle, how many, the money, the rule, the one in the wrong box.
     Two things to weigh: they go on a balance first, the low side is heavier. No plan when a card's box is not certain, when the
     cards are not the problem's, or when the answer on the slide does not agree. */
  const SM = window.AwsajSM, KC = ['o', 'g', 'p', 'y'], KF = { o: ['#ffd8b5', '#e07a1f'], g: ['#cdeedb', '#1e8a4c'], p: ['#e6d9fb', '#7b4fd1'], y: ['#fff3c4', '#d4a514'] }, BLUE = '#1857b8', INK = '#1d2733';
  const gName = g => String(g).replace(/^not can /, 'cannot ').replace(/\b(?:cuboid|rectangular prism)(s?)\b/gi, 'rectangular prism$1');
  const span = (k, t) => `<span class="dm-${KC[k]}">${TK.util.esc(t)}</span>`;
  const and = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  if (!document.getElementById('tk-css-sorter')) { const e = document.createElement('style'); e.id = 'tk-css-sorter';
    const MINE = ['cube', 'coins', 'datatable', 'tally', 'barchart', 'ruler', 'unitmeasure', 'convert', 'scale', 'jug', 'pour', 'pourfill', 'clock', 'timeline', 'timer', 'shapes2d', 'shapes3d', 'symmetry', 'tangram', 'turns', 'angle', 'patternblocks', 'paperfold', 'walkedge', 'gridmap', 'position', 'topview'];
    // long marked words wrap instead of running under the buttons
    e.textContent = `.wyt:is(${['sorter', 'matchline', 'sortcircles'].concat(MINE).map(k => `[data-tool="${k}"]`).join()}) .wy-dm :is(.dm-y, .dm-o, .dm-g, .dm-p, .dm-a) { white-space: normal; -webkit-box-decoration-break: clone; box-decoration-break: clone; }` +
      // a narrow panel: the step's words take the full width, the buttons go in the row under them (as on the last step)
      ['sorter', 'matchline', 'patternmaker', 'ruletable', 'functionmachine', 'sortcircles', 'actionpattern', 'ordercards'].concat(MINE).map(k => { const q = `.wyt.narrow.dmstack[data-tool="${k}"] .wy-dm:has(.dm-card:not(.tr-card))`; return `${q} .dm-card { grid-column: 1 / -1; grid-row: 1; } ${q} .dm-nav { grid-column: 1; grid-row: 2; justify-self: start; } ${q} .dm-play { grid-column: 2; grid-row: 2; }`; }).join(' '); document.head.appendChild(e); }
  let KIN = [];
  const NOUN = /^(cube|sphere|cylinder|cone|rectangular prism|pyramid|triangle|square|circle|rectangle|pentagon|hexagon|quadrilateral|polygon|coin|note|apple|car|ball|pear|dog|cat|star|leaf|(?:cuboid|rectangular prism)|prime|square number|cube number|formula|expression|unit fraction|non-unit fraction)$/;
  function pred(g0) {
    let g = gName(g0).replace(/ \((?!has).*\)$/, ''); if (!/\d (L|m)$/.test(g)) g = lc(g).replace(/\b([23])d\b/, '$1D'); g = g.replace(/^(.*than )-(\d)/, '$1−$2'); const b = one(g);
    if (/^not (?!an? (part|pair)|the same)/.test(g) && b !== 'not lunch set') { const p = pred(g.slice(4)), w = p.split(' ')[0]; return w === 'is' ? 'is not' + p.slice(2) : w === 'has' ? 'does not have' + p.slice(3) : 'does not ' + p.replace(/^goes/, 'go').replace(/^(\w+?)s\b/, '$1'); }
    if (g === 'curved surface') return 'has a curved surface'; if (/^(small|big|long|tall|wide) box$/.test(b)) return 'fits in the ' + b; if (/^same as/.test(g)) return 'is the ' + g; if (/ (card|shadow)$/.test(b)) return 'matches the ' + b; if (b === 'matching pair') return 'is a matching pair'; if (b === 'no exchange') return 'needs no exchange'; if (/^exchange a/.test(b)) return 'needs an exchange'; if (b === 'animal') return 'is an animal'; if (/^we (do not )?\w+ it$/.test(g)) return g.replace(/^we (do not )?(\w+) it$/, (m, n, v) => `is ${v === 'say' ? 'a number' : 'a thing'} we ${n || ''}${v}`); if (/^rule: /.test(g)) return 'fits the ' + g; if (/^all faces squares$/.test(g)) return 'has all square faces'; if (/^flat face$/.test(g)) return 'has a flat face'; if (/^flat top/.test(g)) return 'has a ' + g; if (/^solid shape|^flat shape/.test(g)) return 'is a ' + g; if (/^formula\b/.test(g)) return 'is a ' + g; if (/^(full|empty|half)$/.test(b)) return 'is ' + b; if (/^(red|blue|green|yellow|purple|orange|pink|brown|big|small) (?!bear)[a-z]+$/.test(b)) return `is a${/^o/.test(b) ? 'n' : ''} ${b}`;
    if (/^(multiple|factor) of/.test(g)) return 'is a ' + g;
    if (/^(rolls|stacks|rounds|has|divides|does|fits|holds)\b/.test(g)) return g;
    if (/^(\d+ (sides|corners|faces|days|holes|vertices|wholes?|flat)|even vert|odd vert|curved s|only flat|flat faces|flat square|circle faces|square faces|corners|no (corners|sides|curved|flat)|straight|all faces|fewer)/.test(g)) return 'has ' + g;
    if (b === 'riyal') return 'is a note'; if (b === 'dirham') return 'is a coin';
    if (b === 'prime') return 'is prime'; if (/ bear$/.test(b)) return 'is for the ' + b; if (/^(kilo|centi)?(gram|meter)$|^(cm|m|km)$/.test(b)) return 'is measured in ' + g; if (b === 'lunch set') return g[0] === 'n' ? 'is not in the lunch set' : 'is in the lunch set'; if (/^the same as/.test(g)) return 'is the same'; if (b === 'odd one out') return 'is the odd one out'; if (NOUN.test(b) || KIN.includes(b) && !COL[b] && !/\d/.test(b)) return `is a${/^[aeo]/.test(b) ? 'n' : ''} ${b}`;
    return 'is ' + g;
  }
  const many = w => /fish$|sheep$/.test(w) ? w : /leaf$/.test(w) ? w.replace(/leaf$/, 'leaves') : /[^aeiou]y$/.test(w) ? w.replace(/y$/, 'ies') : /(sh|ch|x|s)$/.test(w) ? w + 'es' : w + 's';
  // "Circle" is what to do, not a shape, except in "the circle"
  const noVerb = t => t.replace(/(^|[^a-z ] ?|\b(?:and|then|children|students) )circle (?=(the|it|all|them|both|each|every|any|a|b|c|d|e|f|\d+|yes|no)\b)/g, '$1');
  const so = (k, g) => { const m = pred(g).match(/^(is an? |is the |is |has |)(.*)$/); return `it ${m[1]}${span(k, m[2])}`; };
  const THE = c => /\d/.test(c.raw) || c.id || M30.concat(M31).includes(c.t) || /^(a|an|the) /.test(c.t) || c.v ? cap(nm(c)) : 'The ' + nm(c);
  const isHv = G => G.length === 2 && G.some(g => /^(heavier|heavy)$/.test(lc(g))) && G.some(g => /^(lighter|light)$/.test(lc(g)));
  const WT = { suitcase: 9000, melon: 3000, brick: 2500, bucket: 900, bottle: 600, book: 500, can: 400, teddy: 200, cup: 180, hat: 100, apple: 150, spoon: 40, ball: 0, pencil: 6, 'paper clip': 1, clip: 1, leaf: 0.5, feather: 0.1, letter: 5, balloon: 3, sweet: 5 };
  function planOf(s, I) {
    const Q0 = I.low, Q = noVerb(I.low), A = noVerb(SM.lower(I.answer)), G = s.groups.map(gName), B = boxesOf(s, Q), { C, R, at } = B, n = C.length, { y, a } = SM; if (!n) return null;
    const how = noVerb(SM.lower(I.how.join(' '))), idx = C.map((_, i) => i), inG = k => idx.filter(i => at[i] === k), has = (t, w) => new RegExp('(^|[^a-z0-9])' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(e?s)?(?![a-z0-9])').test(t), near = A + ' ' + (I.exact ? '' : how);
    const D0 = { at: idx.map(() => -1), fin: at }, clone = o => JSON.parse(JSON.stringify(o)), names = L => { const u = {}, o = []; L.forEach(i => { const k = nm(C[i]); if (!u[k]) o.push(k); u[k] = (u[k] || 0) + 1; }); return o.map(k => u[k] > 1 ? `${u[k]} ${/\d/.test(k) ? '' : many(k)}` : k).map((t, j) => /^\d+ $/.test(t) ? `${o[j]} (${t.trim()} times)` : t); };
    KIN = C.map(c => c.base); if (/groups equal|same or different/.test(Q0)) return null; if (isHv(G) && n === 2) return weigh(s, I, B, G, near);
    if (G.some(g => lc(g) === 'fits') && G.length === 2) return fits(s, I, B, G, near);
    // the cards must be the problem's own: its numbers, or the thing it asks about
    const nums = TK.numsIn(I.text), cn = C.filter(c => c.n != null && !c.f && !c.id);
    const dig = I.text.replace(/[, ]/g, ''); if (cn.length === n && nums.length > 1 && !/always/.test(Q) && cn.some(c => !dig.includes(String(Math.abs(c.n))))) return null;
    if (s.rule === 'even' && n === 10 && C.every((c, i) => c.n === i)) return null;
    if (R.some(r => r && r.time)) return timed(s, I, B, G);
    const out = idx.filter(i => at[i] < 0); if (out.length && !(out.length === 1 && B.R.every(r => r && r.t(C[out[0]]) === false))) return null;
    const line = i => { const k = at[i]; if (k < 0) return `${y(nm(C[i]))}: ${B.R[0].why(C[i])}. It is in no box.`; const r = R[k] || R.find(Boolean), w = r ? r.why(C[i]) : ''; if (r && r.yn) return `${y(nm(C[i]))}: ${span(k, r.t(C[i]) ? 'yes' : 'no')}.`; return `${y(nm(C[i]))}: ${w && lc(w) !== lc(G[k]) ? w.replace(/, no corners$/, lc(G[k]) === 'no corners' ? '' : '$&') + ', so ' + so(k, G[k]) : span(k, G[k])}.`; };
    KIN = KIN.concat(C.map(c => c.t)); const sameN = G.length > 2 && R.every(r => r && /^Which cards say/.test(r.ask || '')), ask = sameN ? 'Put the same numbers together.' : (R.find(Boolean) || {}).ask, sums = R.some(r => r && r.money) && G.length === 2 && C.every(c => c.qr != null || c.dh != null) && /how much|count the money|amount|total|riyals? and|is \d+ dh/.test(Q), terms = C.every(c => c.v || c.n != null) && C.some(c => c.v) && /cubes|terms|^[a-z]$/.test(lc(G[0]));
    const st = [], cur = clone(D0), push = (say, d, mo, move) => { Object.assign(cur, d); const D = clone(cur); st.push({ say, run: S => { S.dm = clone(D); }, mo: mo || (move ? slide(move) : null) }); };
    const WHY0 = ask && !/\?/.test(ask) && !/^(Look|Say|Count|Read)/.test(ask) ? ask : 'Every card fits the label on its box.';
    const whyOf = i => { const r = R[at[i]] || R.find(Boolean), w = r && r.why(C[i]); return w && !/\?$/.test(w) ? `${C[i].id ? 'The ' + C[i].t : THE(C[i])}: ${w}.` : WHY0; };

    /* what is the rule? the boxes are full; look for what is the same in each one */
    const attr = R.map(r => r && r.attr).filter(Boolean), rq = /circle the rule|how (are|have) the shapes|how the shapes are sorted|how have the \w+ been sorted|guess my rule|what is the rule|sorted a new way|circle the label|sorted by (color|shape|size)|another way to sort/.test(Q0);
    if (rq && !/another way/.test(Q0) && !(/guess my rule/.test(Q0) && B.neg >= 0 && !has(near, attr[0] || '-') && near.includes(one(lc(G[1 - B.neg]))))) {
      const lab = /circle the label/.test(Q0), used = G.map((_, k) => k).filter(k => inG(k).length); if (at.some(k => k < 0)) return null;
      const kinds = attr.length ? attr[0] : /flat|curved/.test(G.join(' ')) ? 'curve' : '', W0 = { color: ['color'], size: ['size'], holes: ['holes'], shape: ['shape', 'name', 'kind', 'round'], kind: ['kind', 'name', 'shape'], curve: ['curved or flat', 'flat or curved', 'curved surface'] }[kinds]; if (!W0) return null; const WW = { color: 'color', size: 'size', shape: 'shape', name: 'name', kind: 'kind', holes: 'number of holes', round: 'shape' };
      const Qs = Q0.replace(/the (shapes|\w+s) (been |are )?sorted|are the shapes|have the shapes/g, ''), word = lab ? G[used[0]] : W0.find(w => Qs.includes(w) && has(near, w)) || W0.find(w => Qs.includes(w)) || W0.find(w => has(near, w)); if (!word || lab && used.length !== 1 || I.exact && I.tf !== true && !(has(near, lc(word)) || kinds === 'curve' && /flat/.test(near) && /curved/.test(near))) return null;
      const other = lab ? null : kinds !== 'color' && C.every(c => c.col) && /color/.test(Q) ? 'color' : kinds === 'color' && /shape/.test(Q) && C.every(c => c.s2) ? 'shape' : null, val = (i, w) => w === 'color' ? C[i].col : C[i].base;
      const at0 = lab ? idx.map(() => 0) : at, GG = lab ? ['?'] : G, D = { at: at0, G: GG, hid: 1 }, seen = L => [...new Set(L)];
      push(lab ? 'Look at this group. What is the same about all of them?' : 'The cards are in groups. What is the same in each group?', D, q => q.appear(els('[data-dbox], [data-dc]'), { gap: 90 }));
      if (other) { const k = used.find(z => seen(inG(z).map(i => val(i, other))).length > 1); if (k == null) return null; push(`Is it ${other}? ${cap(['first', 'second', 'third'][k] || 'one')} group: ${and(seen(inG(k).map(i => val(i, other))).slice(0, 3))}. Not the same.`, { lit: inG(k), hid: 1 }, q => q.ring(inG(k).map(cardEl))); }
      const fact = k => { const r = R[k], L = inG(k), w = kinds === 'curve' ? 'curved surface' : r && r.why(C[L[0]]); return `${used.length > 1 ? cap(['first', 'second', 'third'][k]) + ' group: all ' : 'All: '}${span(k, G[k])}${w && kinds === 'shape' && lab ? ` (${w})` : ''}.`; };
      const lk = lab ? [used[0]] : used; if (lk.length <= 3) lk.forEach(k => push(fact(k), { lit: inG(k), hid: 0, G: lab ? ['?'] : G, seen: lk.slice(0, lk.indexOf(k) + 1) }, q => q.ring(inG(k).map(cardEl))));
      const tf = I.tf; if (/true or false/.test(Q) && tf !== true) return null;
      push(`${lab ? 'The label is' : tf ? 'True. The rule is' : 'The rule is'} ${a(word)}.` + SM.end(lab ? 'Every one in the group fits the label.' : WW[word] ? `In each group, the ${WW[word]} is the same.` : 'One group is curved. The other group is only flat.', lab ? `This group is <b>${word}</b>.` : `Sorted by <b>${word}</b>.`), { lit: [], hid: 0, seen: null, G: lab ? [word] : G, res: `The ${lab ? 'label' : 'rule'}: ${word}`, lab: lab ? 1 : 0 }, q => q.fade(els('[data-res]')));
      return { kind: 'rule', eq: d => EQT(lab ? 'Label' : 'Rule', word, d), steps: st };
    }
    /* one card is in the wrong box */
    const wrong = /wrong group|circle the mistake|in the right group/.test(Q0) || /(sorted these|is \w+ (right|correct))/.test(Q) && /^no/.test(A);
    if (wrong && G.length === 2) {
      let w = -1, home = -1;
      if (B.neg >= 0 && inG(B.neg).length === 1 && !/right group/.test(Q)) { w = inG(B.neg)[0]; home = 1 - B.neg; } else { const L = idx.filter(i => has(A.replace(/square-based/, 'square'), C[i].t) || has(A, C[i].base)), M = inG(0).length === 1 ? inG(0) : inG(1).length === 1 ? inG(1) : []; w = L.length === 1 ? L[0] : L.find(i => new RegExp(C[i].t.replace('square ', 'square(-based)? ') + ' (has|does|is)').test(A)); if (w == null && M.length) w = M[0]; if (w == null || w < 0) return null; home = 1 - at[w]; }
      const all = inG(0).length === n || inG(1).length === n; if (all && !/^no/.test(A)) return null; if (n > 7) return null;
      if (all) { push(`Ask about each card. ${ask}`, { ask: 1 }, askMo); half(idx).forEach(L => push(L.map(line).join(' '), addAt(L), null, L)); push(`All ${n} are ${a(G[at[0]])}. So the answer is ${a('No')}.` + SM.end(WHY0, `All <b>${n}</b> are ${G[at[0]]}.`), { res: `All ${n}: ${G[at[0]]}` }, q => q.ring(els(`[data-dbox="${at[0]}"] rect`)).fade(els('[data-res]'))); return { kind: 'wrong', eq: d => EQT('Is it right?', 'No', d), steps: st }; }
      if (!has(near, C[w].base.split(' ').pop()) && !has(near, C[w].t) && !has(near, C[w].col || '-')) return null;
      const bad = at.slice(); bad[w] = home; const row = inG(home), GG = G.map((g, k) => B.neg === k ? '?' : g), shown = B.neg >= 0 ? G.map((g, k) => k === B.neg ? 'not in this group' : g) : G; void GG;
      push(`Look in ${span(home, G[home])}. ${ask || 'Is each one the same?'}`, { at: bad, G: shown, hid: 0 }, q => q.ring(els(`[data-dbox="${home}"] rect`)));
      if (row.length) push(row.length > 1 && new Set(row.map(i => C[i].t)).size === 1 ? `${y(names(row).join(''))}: ${(R[home] && R[home].why(C[row[0]])) || 'the same'}. They fit.` : row.map(i => { const x = R[home] ? R[home].why(C[i]) : ''; return `${y(nm(C[i]))}${x ? ': ' + x : ''}`; }).join('. ') + `. ${row.length > 1 ? 'They fit' : 'It fits'}.`, { lit: row }, q => q.ring(row.map(cardEl)));
      const x = (R[home] || R.find(Boolean)).why(C[w]);
      push(`${y(nm(C[w]))}: ${x ? x + '. ' : ''}It does not fit. Take it out.`, { lit: [], at }, null, [w]);
      push(`${/right group|is \w+ (right|correct)/.test(Q) ? `${a('No')}. ` : ''}The ${a(nm(C[w]))} is in the wrong group.` + SM.end(`It ${pred(at[w] === B.neg ? 'not ' + one(lc(G[home])) : G[at[w]])}.`.replace('is not', `is not ${/^(red|blue|big|small)/.test(lc(G[home])) ? '' : 'a '}`).replace(/  +/g, ' '), `The <b>${nm(C[w])}</b> does not fit.`), { ring: [w], res: `Wrong group: ${nm(C[w])}` }, q => q.ring([cardEl(w)]).fade(els('[data-res]')));
      return { kind: 'wrong', eq: d => EQT('Wrong group', nm(C[w]), d), steps: st };
    }
    /* riyals and dirhams, x cubes and ones: one kind at a time, with its total */
    if (sums || terms) {
      const v = c => sums ? (c.qr != null ? c.qr : c.dh) : c.v ? c.k : c.n, tot = G.map((_, k) => inG(k).reduce((t, i) => t + v(C[i]), 0)), run = L => { let t = 0; return L.map(i => t += v(C[i])); }, T = k => sums ? (R[k].t({ qr: 1 }) ? `QR ${tot[k]}` : `${tot[k]} dh`) : C[inG(k)[0]].v ? `${tot[k] === 1 ? '' : tot[k]}${C[inG(k)[0]].v}` : String(tot[k]);
      if (G.some((_, k) => !inG(k).length)) return null; const res = sums ? `${T(0)} and ${T(1)}` : `${T(0)} + ${T(1)}`, claim = I.claim && /is (\d+) dh/.test(lc(I.claim.say)); if (!tot.every(t => I.ans.includes(t) || t === 1 || TK.numsIn(near).includes(t))) return null; if (I.tf != null && !(claim && I.tf === false)) return null;
      push(sums ? 'Sort first. QR is riyals: paper notes. dh is dirhams: round coins.' : 'Put the same kind together. Letters with letters, numbers with numbers.', { ask: 1 }, askMo);
      G.forEach((g, k) => { const L = inG(k).sort((p, q) => v(C[q]) - v(C[p])), r = run(L); push(`${sums ? (k ? 'Coins' : 'Notes') : cap(g)}: ${L.length > 1 ? (sums ? r.join(', ') : L.map(i => nm(C[i])).join(' + ')) + (sums ? '. That is ' : ' = ') : ''}${span(k, T(k))}.`, Object.assign(addAt(L), { sum: Object.assign({}, cur.sum, { [k]: T(k) }) }), slide(L, k)); });
      push(`${claim ? `${a('False')}. ` : ''}${claim ? 'It is' : 'In all:'} ${a(res)}.` + SM.end(sums ? 'Riyals and dirhams are not the same. We count each kind.' : 'We can only add terms of the same kind.', sums ? `<b>${T(0)}</b>, and <b>${T(1)}</b>.` : `It is <b>${res}</b>.`), { res }, q => q.fade(els('[data-res]')));
      return { kind: sums ? 'money' : 'terms', eq: d => EQT(sums ? 'Money' : 'Expression', res, d), steps: st };
    }
    /* from smallest to greatest: wholes first, then the fractions in the same box */
    if (/order (from|the)/.test(Q)) {
      if (!C.every(c => c.f) || at.some(k => k < 0)) return null; const down = /greatest to smallest|largest to smallest/.test(Q), o = idx.slice().sort((p, q) => (C[p].n - C[q].n) * (down ? -1 : 1)), F = o.map(i => nm(C[i]));
      push(`Look at the wholes first. ${down ? 'Greatest' : 'Smallest'} goes first.`, { ask: 1 }, askMo); half(idx, 3).forEach(L => push(L.map(line).join(' '), addAt(L), null, L));
      const tw = G.map((_, k) => inG(k)).filter(L => L.length > 1); push(tw.length ? `Same wholes: compare the fractions. ${tw.map(L => { const z = L.slice().sort((p, q) => C[p].n - C[q].n); return `${y(nm(C[z[0]]))} is less than ${y(nm(C[z[1]]))}`; }).join('. ')}.` : 'Every box has 1 card. The wholes give the order.', { lit: tw.flat() }, q => q.ring(tw.flat().map(cardEl)));
      push(`In order: ${F.map(a).join(', ')}.` + SM.end('More wholes is always greater.', '<b>Wholes</b> first, then <b>fractions</b>.'), { lit: [], res: 'x'.repeat(F.length * 5), ord: F, sg: down ? '>' : '<' }, q => q.fade(els('[data-res]')));
      return { kind: 'order', eq: () => '', steps: st };
    }
    /* sort the cards one after another, then what the problem asks */
    const uniq = new Set(C.map(c => c.t)).size; let fin = null; const T = pick();
    function pick() {
      const cQ = Q.replace(/\b(?:cuboid|rectangular prism)/g, 'rectangular prism').replace(/\bleaves\b/g, 'leaf'), nA = near.replace(/\b(?:cuboid|rectangular prism)/g, 'rectangular prism'), nameIn = (t, c) => c.n != null && !c.f ? new RegExp('(^|[^-\\d.,]|[^\\d][.,])' + String(c.n).replace('.', '\\.') + '(?!\\d|\\.\\d)').test(t.replace(/−/g, '-').replace(/,(?=\d{3})/g, '')) : has(t, c.t) || !c.adj && has(t, c.base || c.t), pos = G.map((g, k) => ({ k, b: one(lc(g).replace(/ \(.*\)$/, '').replace(/^an? /, '')) }));
      let L = pos.filter(p => p.k !== B.neg && inG(p.k).length && has(cQ, p.b)); if (L.length > 1) L = L.filter(p => !L.some(o => o !== p && o.b.includes(p.b)));
      const by = G.map((_, k) => k).filter(k => { const M = inG(k), O = idx.filter(i => at[i] !== k); return M.length && M.every(i => nameIn(nA, C[i])) && !O.some(i => nameIn(I.exact ? A.replace(/\(.*?\)|\. .*/g, '') : A, C[i])); });
      if (!L.length) L = pos.filter(p => /^(even|odd) v/.test(p.b) && has(cQ, p.b.slice(0, 4).trim()) || p.b === 'solid' && /can you hold/.test(cQ) || /^(bigg|small)er$/.test(p.b) && has(cQ, p.b.slice(0, 3) === 'big' ? 'big' : 'small') || p.b.length < 6 && has(cQ, p.b === 'big' ? 'bigger' : p.b + 'er'));
      if (!L.length) L = pos.filter(p => { const m = lc(G[p.k]).match(/\((.+)\)/); return m && has(cQ, m[1]); });
      const it = idx.filter(i => nameIn(cQ, C[i])), ik = new Set(it.map(i => at[i])); if (it.length && ik.size === 1 && by.length !== 1 && !I.exact && (!L.length || at[it[0]] !== L[0].k) && at[it[0]] >= 0) L = [{ k: at[it[0]] }];
      // "the one that does not match", "the match", "which shape": the box with only 1 card
      if (L.length !== 1 && by.length !== 1 && B.neg >= 0 && G.length === 2) { const no = /(does not|doesn't) (match|belong)|different/.test(cQ), z = [B.neg, 1 - B.neg].filter(k => inG(k).length === 1 && (no || k !== B.neg) && nameIn(nA, C[inG(k)[0]])); if (z.length === 1 && (no || /the (match|one|shape|\w+ shape)\b/.test(cQ))) L = [{ k: z[0] }]; }
      return { byQ: L.length === 1 ? L[0].k : -1, byA: by.length === 1 ? by[0] : -1, both: L.length, nameIn };
    }
    const cnt0 = G.map((_, k) => inG(k).length);
    if (/how many|^count |count the|count all|complete the table|most children/.test(Q)) {
      if (/most /.test(Q)) { const m = Math.max(...cnt0), k = cnt0.indexOf(m), v = G[k]; if (cnt0.filter(x => x === m).length > 1 || !I.ans.includes(num2(v))) return null; fin = { say: `${span(k, v)} has the most cards: ${m}. The answer is ${a(v)}.`, res: v, ring: inG(k), cnt: 1, eq: ['Most', v], echo: `Most: <b>${v}</b>.` }; }
      else if (/complete the table/.test(Q) || /how many \w+\? how many/.test(Q)) { if (cnt0.some(x => !I.ans.includes(x))) return null; fin = { say: `Count each box: ${G.map((g, k) => `${g}: ${a(cnt0[k])}`).join('. ')}.`, res: G.map((g, k) => `${g}: ${cnt0[k]}`).join('   '), cnt: 1, eq: ['How many', cnt0.join(', ')], echo: 'Count each box.' }; }
      else { const k = T.byQ >= 0 ? T.byQ : cnt0.findIndex((x, j) => j !== B.neg && new RegExp('\\b' + num2(G[j]) + 's?\\b').test(Q)); if (k < 0 || !TK.numsIn(near).includes(cnt0[k])) return null; fin = { say: `Count the cards in the box ${span(k, G[k])}: ${a(cnt0[k])}.`, res: `${G[k]}: ${cnt0[k]}`, ring: inG(k), count: inG(k), cnt: 1, eq: ['How many', String(cnt0[k])], echo: `There ${cnt0[k] === 1 ? 'is' : 'are'} <b>${cnt0[k]}</b>.` }; }
    } else if (/guess my rule|what is the same about/.test(Q0)) {
      const k = B.neg === 0 ? 1 : 0; if (!near.includes(one(lc(G[k])))) return null; fin = { say: `${B.neg >= 0 && inG(B.neg).length ? `The ${names(inG(B.neg)).join(', ')} does not fit. ` : ''}The rule is: all ${a(G[k])}.`, res: `Rule: all ${G[k]}`, ring: inG(k), eq: ['Rule', 'all ' + G[k]], echo: `They are all <b>${G[k]}</b>.` };
    } else if (/another way/.test(Q0) && R.some(r => r && r.attr)) {
      const w = R.find(r => r && r.attr).attr, w1 = [w, w === 'shape' ? 'kind' : w].find(z => has(near, z)) || (/for example/.test(near) || !I.exact ? w : null); if (!w1) return null; fin = { say: `Another way to sort is by ${a(w1)}.`, res: `By ${w1}: ${G.join(', ')}`, eq: ['Sort by', w1], echo: `Sorted by <b>${w1}</b>.` };
    } else if (/is (it|this) a (lunch )?set/.test(Q0) && B.neg >= 0) {
      const X = inG(B.neg), ok = !X.length; if (ok === /^no|not a set/.test(near)) return null; fin = { say: `${X.length ? `The ${names(X).join(' and the ')} ${X.length > 1 ? 'do' : 'does'} not belong. It is ${a('not a set')}.` : `They all belong. It is ${a('a set')}.`}`, res: ok ? 'A set' : 'Not a set', ring: X, eq: ['Is it a set?', ok ? 'Yes' : 'No'], echo: ok ? 'They all <b>belong</b>.' : 'Take out what does <b>not</b> belong.' };
    } else if (/odd one out|not an apple|different color|is not (a|an) /.test(Q)) {
      const k = cnt0.indexOf(1); if (k < 0 || n < 3 || cnt0.filter(x => x === 1).length > 1) return null; const i = inG(k)[0]; if (I.exact && !has(near.replace(/(?:cuboid|rectangular prism)/g, 'rectangular prism'), C[i].base || C[i].t) && !has(near, C[i].t)) return null;
      fin = { say: `Only 1 card is ${/^(odd|not)/.test(lc(G[k])) ? 'different' : 'in ' + span(k, G[k])}: the ${a(nm(C[i]))}.`, res: `Odd one out: ${nm(C[i])}`, ring: [i], eq: ['Odd one out', nm(C[i])], echo: `The <b>${nm(C[i])}</b> is different.` };
    } else if (/true or false|true false|yes ?or ?no|yes ?no|is \w+ (right|correct)|always|\b(is|are|can|could) .*\?.*yes/.test(Q)) {
      // a claim about one card or every card: say it only when the boxes prove it
      const sy = I.claim ? lc(I.claim.say) : Q, ps = G.map((g, k) => ({ k, b: one(lc(g).replace(/ \(.*\)$/, '').replace(/^an? /, '')) })), yes = /^(yes|true)/.test(A) ? true : /^(no|false)/.test(A) ? false : /^(always|never|sometimes)/.test(A) ? null : undefined; if (yes === undefined) return null;
      let ok = null, res = ''; const i = idx.find(j => C[j].t !== '' && (has(sy, C[j].t))), k = (ps.find(p => p.k !== B.neg && has(sy, p.b)) || { k: -1 }).k;
      if (/always/.test(sy) && k >= 0) { const f = idx.find(j => at[j] !== k); ok = f == null; res = f == null ? `All are ${G[k]}` : `The ${nm(C[f])} ${pred(G[at[f]])}`; } else if (i != null && k >= 0) { ok = at[i] === k; res = `${THE(C[i])} ${pred(G[at[i]])}`; } else if (/can it stack/.test(sy) && i != null && k < 0 && ps.some(p => p.b === 'rolls and stacks')) { ok = G[at[i]] === 'rolls and stacks'; res = `${THE(C[i])} ${pred(G[at[i]])}`; } else if (/there an? qr/.test(sy) && i != null) { ok = at[i] !== B.neg; res = `${nm(C[i])} is ${ok ? '' : 'not '}a note`; } else if (i == null && /triangle/.test(sy) && /this is a/.test(sy)) { const j = idx.find(z => has(near, C[z].base) || TK.numsIn(near).includes((S2[C[z].s2] || [])[0])); if (j == null || k < 0) return null; ok = at[j] === k; res = `It is ${ok ? '' : 'not '}a ${ps[k].b}`; }
      if (ok == null || (yes == null ? !(ok && /^always/.test(A)) : ok !== yes)) return null; const w = yes == null ? 'Always' : /true/.test(Q) ? (ok ? 'True' : 'False') : ok ? 'Yes' : 'No';
      fin = { say: `${res}. The answer is ${a(w)}.`, res: `${w}. ${res}.`, ring: i != null ? [i] : [], eq: ['The answer', w], echo: `${res}.` };
    } else if (/color the \w+ shapes \w+/.test(Q) && G.every((g, k) => B.neg === k || new RegExp('color the ' + lc(g) + ' shapes').test(Q)) || /color the shapes/.test(Q) && G.every(g => new RegExp(one(lc(g)) + 's (red|blue|green|yellow)').test(Q))) {
      const W = G.map(g => (Q.match(new RegExp('color the ' + lc(g) + ' shapes (\\w+)')) || Q.match(new RegExp(one(lc(g)) + 's (red|blue|green|yellow)')) || [])[1]); if (W.some(w => !w || !near.includes(w))) return null;
      fin = { say: G.map((g, k) => `${span(k, cap(g))}: color ${a(W[k])}`).join('. ') + '.', res: G.map((g, k) => `${g}: ${W[k]}`).join('   '), eq: null, echo: G.map((g, k) => `<b>${cap(g)}</b>: ${W[k]}`).join(', ') + '.' };
    } else if (n === 1 && /unit/.test(Q) && at[0] >= 0) {
      const g = G[at[0]]; if (I.exact && !has(near, g)) return null; fin = { say: `The better unit is ${a(g)}.`, res: `${cap(nm(C[0]))}: ${g}`, eq: ['Unit', g], echo: `We measure it in <b>${g}</b>.` };
    } else if (/sort|write the letters|draw each|circle each group|match each|label|color the shapes|this bear|show the|left or right|which box|write the days|what do you notice|match the same|compare the shapes|these are|find a \w+\. find|match \w+ (object|one)|another way|find a way|fit inside each|to a box each|which \w+ is \w+\? which \w+ is \w+\?/.test(Q0) || !Q) {
       const each = G.map((g, k) => ({ g, k, L: inG(k) })).filter(x => x.L.length), w = x => x.L.every(i => C[i].id) ? x.L.map(i => C[i].id).join(', ') : and(names(x.L));
      if (I.exact) { const am = x => x.L.every(i => T.nameIn(near, C[i]) || C[i].id && new RegExp('\\b' + C[i].id.toLowerCase() + '\\b').test(A)); if (!each.some(am) && !/\b[a-h]\b/.test(A) && !each.every(x => I.ans.includes(x.L.length)) && !each.every(x => TK.numsIn(x.g).length && I.ans.includes(TK.numsIn(x.g)[0])) && !each.some(x => has(A.replace(/leaves/g, 'leaf'), one(lc(x.g).replace(/^not (an? )?/, ''))))) return null; }
      fin = { say: each.map(x => each.length > 2 ? `${cap(x.g)}: <b>${TK.util.esc(w(x))}</b>` : `${span(x.k, cap(x.g))}: ${a(w(x))}`).join('. ') + '.', res: '', eq: null, w: each[0].L[0], echo: `${THE(C[each[0].L[0]])} <b>${pred(each[0].g)}</b>.` };
    } else if (n === 1 && at[0] >= 0 && !/,/.test(C[0].t) && /\?|odd even|a dog/.test(Q0) && has(near, one(lc(G[at[0]])))) {
      const X = THE(C[0]), P1 = pred(G[at[0]]), [, v, w] = /^(is not|is|has|does not|\w+)(.*)$/.exec(P1); fin = { say: `${X} ${v}${w ? ' ' + a(w.trim()) : ''}.`, res: `${X} ${P1}`, ring: [0], eq: ['It is', G[at[0]]], echo: `${X} <b>${P1}</b>.` };
    } else {
      const k = I.exact && T.byA >= 0 ? T.byA : T.byQ >= 0 ? T.byQ : T.byA; if (k < 0) return null; const M = inG(k); let L = M;
      if (I.exact && T.byA < 0 && /[a-z]{3}|\d/.test(A) && !/^(the )?(circle )?[a-h]\b/.test(A) && !M.some(i => T.nameIn(near, C[i])) && !has(A.replace(/\bleaves\b/g, 'leaf'), one(lc(G[k]))) && !/\bthe \d(st|nd|rd|th)|in the middle/.test(A)) return null;
      if (cn.length === n && I.exact && !M.every(i => T.nameIn(A, C[i]))) return null;
      if (cn.length === n && I.exact && idx.some(i => at[i] !== k && T.nameIn(A.replace(/\(.*?\)/g, ''), C[i]))) return null;
      // "Circle the circle": the box can hold more than the one it asks for
      const one1 = M.length > 1 && !/circle all|circle the \w+s\b|all the|which (shapes|objects|numbers)|circle 2/.test(Q) ? M.filter(i => T.nameIn(Q + ' ' + near, C[i])) : []; if (one1.length && one1.length < M.length) L = one1;
      const same = L.length > 1 && !cn.length && new Set(L.map(i => C[i].s2 || C[i].s3 || C[i].base)).size === 1 && L.every(i => !C[i].id && C[i].base) && new Set(L.map(i => C[i].t)).size > 1, w = L.every(i => C[i].id) ? L.map(i => C[i].id) : same ? [`${L.length} ${many(C[L[0]].base)}`] : names(L), txt = and(w), verb = /show me/.test(Q) ? 'It is' : /\bcolor (all )?the/.test(Q) ? 'Color' : 'Circle', the = L.length === 1 && THE(C[L[0]]).startsWith('The ') && !/ and /.test(txt) ? 'the ' : '';
      fin = { say: `${/not/.test(lc(G[k])) ? '' : `Look in the box ${span(k, G[k])}. `}${verb} ${the}${w.map(a).join(L.length === 2 ? ' and ' : ', ')}.`, res: `${verb} ${the}${txt}`, ring: L, eq: [verb, txt], echo: lc(nm(C[L[0]])) === one(lc(G[k])) && L.length === 1 ? `We found the <b>${nm(C[L[0]])}</b>.` : `${/^\d+ /.test(w[0]) && L.length > 1 ? 'They' : THE(C[L[0]])} <b>${/^\d+ /.test(w[0]) && L.length > 1 ? pred(G[k]).replace(/^is an? (.*)/, (m, t) => 'are ' + many(t)).replace(/^is /, 'are ').replace(/^has/, 'have') : pred(G[k])}</b>.` };
    }
    const sub = R.map(r => r && r.sub || '').some(Boolean) ? R.map(r => r && r.sub || '') : null;
    push(ask ? (/^[A-Z][^.?:]*\?$/.test(ask) ? `Ask each card: ${ask}` : ask) : `Look at each one. Where does it go: ${G.map((g, k) => span(k, g)).join(' or ')}?`, { ask: 1, sub }, askMo);
    const S0 = idx.filter(i => at[i] >= 0).concat(out);
    if (n <= 8 && uniq > 2 && !sameN) half(S0).forEach(L => push(L.map(line).join(' '), addAt(L), null, L));
    else G.forEach((g, k) => { const L = inG(k); if (!L.length) return; if (sameN) { push(`${span(k, g)}: ${L.length} card${L.length > 1 ? 's' : ''}.`, addAt(L), null, L); return; } const r = R[k] || R.find(Boolean), u = [...new Set(L.map(i => r ? r.why(C[i]) : ''))]; push(`${and(names(L).map(y))}: ${L.length === 1 ? (u[0] ? u[0] + ', so ' + so(k, g) : span(k, g)) : `${u.length === 1 && u[0] ? u[0] + ', so they go in ' : u.length > 1 && L.length < 4 ? and(u) + ', so they go in ' : ''}${span(k, g)}`}.`, addAt(L), null, L); });
    if (st.length > 5) return null;
    push(fin.say + SM.end(fin.ring && fin.ring.length ? whyOf(fin.ring[0]) : fin.w != null && WHY0.startsWith('Every card') ? whyOf(fin.w) : WHY0, fin.echo), { res: fin.res, ring: fin.ring || [], cnt: fin.cnt || 0, num: fin.count || null }, q => { if (fin.count) q.appear(els('[data-num]'), { gap: 450 }); else if (fin.ring && fin.ring.length) q.ring(fin.ring.map(cardEl)); q.fade(els('[data-res], [data-cnt]')); });
    return { kind: fin.eq ? fin.eq[0].toLowerCase() : 'sort', eq: d => fin.eq ? EQT(fin.eq[0], fin.eq[1], d) : '', steps: st };

    function addAt(L) { const z = cur.at.slice(); L.forEach(i => { if (at[i] >= 0) z[i] = at[i]; }); return { at: z, ask: 0, lit: [] }; }
  }
  // the thing to weigh, how long it takes
  function weigh(s, I, B, G, near) {
    const { C } = B, { y, a } = SM, Q = I.low.replace(/heav\w+ and light\w*|light\w* and heav\w+/g, ''), hv = G.findIndex(g => /^heav/.test(lc(g))); let at = B.at.slice(); if (C.length !== 2) return null;
    const w = C.map(c => WT[c.base]), txt = Q + ' ' + near, nam = C.map(c => txt.includes(c.base)), inQ = C.map(c => Q.includes(c.base));
    const say = txt.match(/(\w+)(?: is| side is)? (heavier|lighter) than (?:the |an? )?(\w+)/), si = say && C.findIndex(c => c.base === say[1]), sj = say && C.findIndex(c => c.base === say[3]);
    if (at.some(k => k < 0) && say && si >= 0 && sj >= 0 && !/true|yes/.test(Q)) { at = []; at[si] = say[2] === 'heavier' ? hv : 1 - hv; at[sj] = 1 - at[si]; }
    if (at.some(k => k < 0)) { if (!w[0] || !w[1] || Math.max(...w) < 2 * Math.min(...w)) return null; at = w.map(v => v === Math.max(...w) ? hv : 1 - hv); if (!nam.some(Boolean)) return null; }
    if (at[0] === at[1] || !nam.some(Boolean) && (I.exact || !Array.isArray(s.answers)) || inQ.some(Boolean) && inQ.filter(Boolean).length === 1 && !nam.every(Boolean) && !Array.isArray(s.answers)) return null;
    const hi = at.indexOf(hv), lo = 1 - hi, N = i => nm(C[i]), wantH = /lighter|\blight\b/.test(Q.replace(/heavier lighter|heavy light/g, '')) && !/heavier|\bheavy\b/.test(Q.replace(/heavier lighter|heavy light/g, '')) ? lo : hi, claim = /true false|yes ?no|yes or no|true or false/.test(Q), wm = /the (\w+) is heavier lighter than/.exec(Q), wi = wm ? C.findIndex(c => c.base === wm[1]) : -1, ansI = wi >= 0 ? wi : claim ? hi : wantH; if (wi >= 0 && !near.includes(wi === hi ? 'heavier' : 'lighter')) return null;
    if (wi < 0 && !claim && nam.some(Boolean) && !near.includes(C[ansI].base) && !(near.trim() === '')) return null; if (wi < 0 && !claim && I.exact && I.answer.length < 30 && SM.lower(I.answer).includes(C[1 - ansI].base) && !SM.lower(I.answer).includes(C[ansI].base)) return null;
    let v = null; if (claim) { const m = lc(I.claim ? I.claim.say : Q), i = [0, 1].find(k => m.includes(C[k].base)); if (i == null || !/heavier/.test(m) || I.claim && /side is|because/.test(m) && i === hi) return null; v = i === hi; const t = /^(true|yes)/.test(SM.lower(I.answer)) ? true : /^(false|no)/.test(SM.lower(I.answer)) ? false : null; if (t !== v) return null; }
    const col = k => span(k, G[k]), big = /^heavy/.test(lc(G[hv])) ? 'heavy' : 'heavier', small = big === 'heavy' ? 'light' : 'lighter', res = claim ? `${v ? 'True' : 'False'}: the ${N(hi)} is heavier` : `${cap(N(ansI))}: ${ansI === hi ? big : small}`, cw = /yes/.test(Q) ? (v ? 'Yes' : 'No') : v ? 'True' : 'False';
    const D = (tilt, x) => S => { S.dm = Object.assign({ scale: 1, tilt, hi, at: [-1, -1] }, x); };
    return { kind: 'weigh', eq: d => EQT(claim ? 'The answer' : ansI === hi ? cap(big) : cap(small), claim ? cw : N(ansI), d), steps: [
      { say: `Put the ${y(N(0))} and the ${y(N(1))} on the scale. Watch the 2 sides.`, run: D(0), mo: q => q.move(els('[data-dc="0"]'), { dy: -120 }).move(els('[data-dc="1"]'), { dy: -120 }) },
      { say: `The ${y(N(hi))} side goes down. It is ${col(hv)}.`, run: D(1, { lab: [hi] }), mo: tiltMo },
      { say: `The ${y(N(lo))} side goes up. It is ${col(1 - hv)}.`, run: D(1, { lab: [hi, lo] }), mo: q => q.ring([cardEl(lo)]).fade(els(`[data-hl="${lo}"]`)) },
      { say: (claim ? `The ${N(hi)} is heavier. The answer is ${a(cw)}.` : wi >= 0 ? `The ${N(wi)} is ${a(wi === hi ? 'heavier' : 'lighter')}.` : `The ${ansI === hi ? big : small} one is the ${a(N(ansI))}.`) + SM.end('The heavier side goes down.', `<b>Down</b> is heavier. <b>Up</b> is lighter.`), run: D(1, { lab: [hi, lo], ring: [ansI], res }), mo: q => q.ring([cardEl(ansI)]).fade(els('[data-res]')) }] };
  }
  // "Circle all the words for the car": heavy or light, large or small, long or short, one pair at a time
  function fits(s, I, B, G, near) {
    const Q = I.low, { y, a } = SM, big = /for the (car|elephant|melon|bus|whale|house|truck)/.exec(Q), sm = /for the (paper clip|clip|butterfly|feather|leaf|ant|pencil|crayon)/.exec(Q), T = big || sm; if (!T) return null; const f = G.findIndex(g => lc(g) === 'fits'), C = B.C, st = [], at = C.map(() => -1), ring = [];
    const PR = [['heavy', 'light', 'Is it hard to lift?'], ['large', 'small', 'Does it take up a lot of space?'], ['big', 'small', 'Does it take up a lot of space?'], ['long', 'short', 'Is it long?']].map(p => [C.findIndex(c => c.t === p[0]), C.findIndex(c => c.t === p[1]), p[2]]).filter(p => p[0] >= 0 && p[1] >= 0), D = () => { const d = { at: at.slice(), ring: [] }; return S => { S.dm = JSON.parse(JSON.stringify(d)); }; };
    if (PR.length * 2 !== C.length || !PR.every(p => near.includes(C[big ? p[0] : p[1]].t) && !(I.exact && near.includes(C[big ? p[1] : p[0]].t)))) return null;
    st.push({ say: `Think of the ${y(T[1])}. Which words fit?`, run: D(), mo: askMo });
    PR.forEach(p => { const u = big ? p[0] : p[1], v = big ? p[1] : p[0]; at[u] = f; at[v] = 1 - f; ring.push(u); st.push({ say: `${p[2]} ${big ? 'Yes' : 'No'}. ${span(f, C[u].t)} fits. ${span(1 - f, C[v].t)} does not fit.`, run: D(), mo: slide([u, v]) }); });
    const W = ring.map(i => C[i].t), d = { at: at.slice(), ring, res: `Circle ${and(W)}` };
    st.push({ say: `Circle ${W.map(a).join(' and ')}.`.replace(/ and (?=.* and )/g, ', ') + SM.end(`The ${T[1]} is ${and(W)}.`, `The ${T[1]} is <b>${and(W)}</b>.`), run: S => { S.dm = JSON.parse(JSON.stringify(d)); }, mo: q => q.ring(ring.map(cardEl)).fade(els('[data-res]')) });
    return { kind: 'fits', eq: e => EQT(cap(T[1]), and(W), e), steps: st };
  }
  function timed(s, I, B, G) {
    const { C, at, R } = B, { y, a } = SM, Q = I.low, idx = C.map((_, i) => i), key = c => c.base.split(' ')[0], M = idx.filter(i => new RegExp('(\\b|time|night|day|sleep|clap|jump)' + key(C[i])).test(Q) && at[i] >= 0); if (!M.length || M.some(i => at[i] < 0)) return null;
    const near = SM.lower(I.answer + (I.exact ? '' : ' ' + I.how.join(' '))), cur = { at: idx.map(() => -1), only: M, fin: at }, st = [], P = (say, d, mo) => { Object.assign(cur, d); const D = JSON.parse(JSON.stringify(cur)); st.push({ say, run: S => { S.dm = JSON.parse(JSON.stringify(D)); }, mo }); };
    const WHY = [/wash/.test(Q) ? 'It is shorter than 1 minute.' : 'It is done as fast as we say 1, 2, 3.', 'It is longer than a count of 10. It is shorter than a lesson.', 'It takes a big part of the day.'];
    if (/circle the unit/.test(Q) && M.length === 1) { const i = M[0], k = at[i]; if (!near.includes(G[k])) return null;
      P(`How long does it take: ${y(nm(C[i]))}?`, { lit: [i] }, q => q.ring([cardEl(i)]));
      P(`Seconds are very short. Minutes are longer. Hours are very long.`, { lit: [] }, q => q.ring(els('[data-dbox] rect[data-r]')));
      P(`${y(nm(C[i]))}: ${WHY[k]}`, { lit: [i] }, q => q.ring([cardEl(i)]));
      P(`We measure it in ${a(G[k])}.` + SM.end(WHY[k], `${cap(nm(C[i]))}: <b>${G[k]}</b>.`), { at: idx.map(j => j === i ? k : -1), lit: [], ring: [i], res: G[k] }, slide([i]));
      return { kind: 'unit', eq: d => EQT('Unit', G[k], d), steps: st }; }
    const k = G.findIndex(g => new RegExp('take ' + g).test(Q)); if (k < 0) return null; const T = M.filter(i => at[i] === k); if (!T.length || !T.every(i => near.includes(key(C[i])))) return null;
    P(`Ask about each one: does it take ${span(k, G[k])}?`, { ask: 1 }, askMo); half(M).forEach(L => { const z = cur.at.slice(); L.forEach(i => { z[i] = at[i]; }); P(L.map(i => `${y(nm(C[i]))}: ${R[at[i]].why(C[i])}, so ${span(at[i], G[at[i]])}.`).join(' '), { at: z, ask: 0 }, slide(L)); });
    P(`Circle ${and(T.map(i => a(nm(C[i]))))}.` + SM.end(WHY[k], `They take <b>${G[k]}</b>.`), { ring: T, res: 'Circle ' + and(T.map(i => nm(C[i]))) }, q => q.ring(T.map(cardEl)).fade(els('[data-res]')));
    return { kind: 'unit', eq: d => EQT('Circle', and(T.map(i => nm(C[i]))), d), steps: st };
  }
  const EQT = (t, v, d) => `${TK.EQ.op(t)}${/^(Circle|Color|It is)$/.test(t) ? '' : TK.EQ.op('=')}${TK.EQ.a(v, d)}`;
  // at most 4 steps of cards: one card a step, or two
  const half = (L, m) => { const k = Math.ceil(L.length / (m || 4)), o = []; for (let i = 0; i < L.length; i += k) o.push(L.slice(i, i + k)); return o; };
  let NOW = null; const els = q => NOW ? [...NOW.querySelectorAll(q)] : [], cardEl = i => NOW && NOW.querySelector(`[data-dc="${i}"]`);
  const askMo = q => q.fade(els('[data-dbox]')).appear(els('[data-dc]'), { gap: 130 });
  const tiltMo = q => { const t = +els('[data-beam]')[0].dataset.beam; q.to(els('[data-beam]'), [{ transform: `rotate(${-t}deg)` }, { transform: 'rotate(0deg)' }], { ms: 1100 }); els('[data-pan]').forEach(p => q.to(p, [{ transform: `translateY(${-p.dataset.pan}px)` }, { transform: 'translateY(0)' }], { ms: 1100, with: true })); return q.fade(els('[data-hl]')); };
  // each card: a ring where it lies in the pile (it is asked), then it slides to its box
  function slide(L, sum) { return q => { L.forEach(i => { const e = cardEl(i), P = DL && DL.pile[i], c = DL && DL.now[i]; if (!e || !P || !c || P[0] === c[0] && P[1] === c[1]) return; const dx = P[0] - c[0], dy = P[1] - c[1]; q.to(e, [{ transform: `translate(${dx}px,${dy}px) scale(1)` }, { transform: `translate(${dx}px,${dy - 8}px) scale(1.06)`, offset: .25 }, { transform: `translate(${dx}px,${dy}px) scale(1)`, offset: .45 }, { transform: 'translate(0,0) scale(1)' }].map(k => Object.assign({ transformBox: 'fill-box', transformOrigin: 'center' }, k)), { ms: 1150 }); }); if (sum != null) q.fade(els(`[data-sum="${sum}"]`)); q.fade(els('[data-res]')); }; }

  const def = {
    key: 'sorter', title: 'Sorter', icon: '🗂', place: 'split', kit: 'Cards', headH: 0, winId: 'p-sorter', fluid: 'both',
    // the cards as big as the room's height allows: the biggest K (1 to 1.6) whose cards (all in the pile, sorted the
    // right way, or as sorted now) still fit; HT is that height
    fitRoom(ctx) {
      const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, set = k => { K = k; CH = Math.round(CH0 * k); };
      HT = 0; set(1); if (!(rm.w > 40 && rm.h > 40)) return;
      const ht = W * rm.h / rm.w, all = { where: s.items.map(() => -1) }, ok = can(s) ? { where: s.items.map((_, i) => right(s, i)) } : all, fits = k => { set(k); return geo(Object.assign({}, s, all)).need <= ht && geo(Object.assign({}, s, ok)).need <= ht && geo(s).need <= ht; };
      set([1.6, 1.5, 1.4, 1.3, 1.2, 1.1].find(fits) || 1); HT = ht;
    },
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg) {
      const rule = RULES[cfg.sort] ? cfg.sort : (!Array.isArray(cfg.groups) || !cfg.groups.length ? 'ones' : null);
      const groups = Array.isArray(cfg.groups) && cfg.groups.length ? cfg.groups.slice(0, 4).map(String) : RULES[rule][0].slice();
      const items = (Array.isArray(cfg.items) && cfg.items.length ? cfg.items : [15, 20, 35, 40, 52, 65, 70, 83]).slice(0, 16).map(x => String(x).replace(/\b(?:cuboid|rectangular prism)\b/gi, 'rectangular prism'));
      if (!rule && window.AwsajSlide) window.AwsajSlide.others(items, groups, cfg.answers);
      const s = { items, groups, answers: Array.isArray(cfg.answers) ? cfg.answers : null };
      if (!rule) s.answers = boxesOf(s, '').at;
      return { items, groups: groups.map(gName), rule, answers: rule ? null : s.answers, where: items.map(() => -1), rev: { n: true } };
    },
    // the reading: how many are sorted the right way (a "?" to show; it marks each card); how many are sorted is on the picture
    read(ctx) {
      const s = ctx.s, done = s.where.filter(x => x >= 0).length, ok = s.where.filter((x, i) => x >= 0 && right(s, i) === x).length;
      return can(s) ? [{ k: 'ok', label: 'Sorted the right way', val: `${ok} of ${done}`, big: true }] : [];
    },
    picked(ctx) { const c = ctx.sel && ctx.sel.card; return Number.isInteger(c) && c < ctx.s.items.length ? c : -1; },
    controls(ctx) {
      const s = ctx.s, i = this.picked(ctx), inBox = i >= 0 && s.where[i] >= 0, pile = s.where.map((w, j) => w < 0 ? j : -1).filter(j => j >= 0);
      return [
        { t: 'btn', k: 'pile', label: 'Back to the pile', ic: 'back', dis: !inBox, why: 'Tap a card in a box first', run: () => { ctx.sel = null; return this.move(ctx, i, -1); } },
        { t: 'btn', k: 'next', label: 'Pick the next card', html: 'Next card', ic: 'next', dis: !pile.length, why: 'Every card is sorted', noUndo: true, run: () => { const n = pile.find(j => j > i); ctx.sel = { card: n != null ? n : pile[0] }; } },
        { t: 'btn', k: 'clear', label: 'Put every card back', ic: 'reset', opt: true, dis: !s.where.some(x => x >= 0), why: 'Every card is in the pile', run: () => { s.where = s.where.map(() => -1); s.rev.ok = false; ctx.sel = null; } },
      ];
    },
    // what the model shows (tools_touch_test): every card, the box names, how many in each box, the check once shown
    shows(ctx) {
      const s = ctx.s, out = s.items.concat(s.groups);
      s.groups.forEach((_, k) => out.push(String(s.where.filter(x => x === k).length)));
      if (can(s) && ctx.shown('ok')) out.push(this.read(ctx)[0].val);
      return out;
    },
    // Show steps: up to 9 cards, one card at a time (lit, into its box, how many are in that box now); more, one box at a
    // time; then how many are in each box
    steps(ctx) {
      const s = ctx.s; if (!can(s)) return [];
      const ids = s.items.map((_, i) => i).filter(i => right(s, i) >= 0 && right(s, i) < s.groups.length), out = [], cnt = s.groups.map(() => 0);
      if (ids.length <= 9) ids.forEach(i => { const k = right(s, i); cnt[k]++; const c = cnt[k];
        out.push({ say: `${s.items[i]} goes in ${s.groups[k]}: ${c} in ${s.groups[k]}`, hi: `[data-card="${i}"]`, run: S => { S.where[i] = k; } }); });
      else { let tot = 0; s.groups.forEach((g, k) => { const box = ids.filter(i => right(s, i) === k); if (!box.length) return; const prev = tot; tot += box.length; cnt[k] = box.length;
        out.push({ say: `${g}: ${box.map(i => s.items[i]).join(', ')}. ${prev ? `${prev} + ${box.length} = ${tot}` : box.length} sorted`, hi: [`[data-box="${k}"] .w4-sbox`].concat(box.map(i => `[data-card="${i}"]`)), run: S => { box.forEach(i => { S.where[i] = k; }); } }); }); }
      return out.slice(0, 9).concat([{ say: s.groups.map((g, k) => `${g}: ${cnt[k]}`).join('. '), hi: s.groups.map((_, k) => `[data-box="${k}"] .w4-sbox`), run: S => { S.rev.ok = true; } }]);
    },
    answer(ctx, on) { const s = ctx.s; if (!can(s)) return; if (on) { s.whereBefore = s.where.slice(); s.where = s.items.map((_, i) => right(s, i)); } else if (s.whereBefore) { s.where = s.whereBefore; delete s.whereBefore; } },
    summary: ctx => { const s = ctx.s; return { items: s.items.slice(), groups: s.groups.slice(), where: s.where.slice(), right: s.items.map((_, i) => right(s, i)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    demo(ctx, P) { const s0 = JSON.parse(ctx.start || 'null'); if (!s0) return null; const p = planOf(s0, SM.info(P)); if (p) p.steps.forEach(x => { x.say = x.say.replace(/(?<=>)(?:\d+ )?\d+\/\d+(?=<)/g, f => TK.util.fracText(f)); }); return p && SM.demo(ctx, p); },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      this.fitRoom(ctx);
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || {}, chk = can(s) && ctx.shown('ok');
      const card = c => { const i = c.i, col = s.col['i' + i], st = chk && s.where[i] >= 0 && right(s, i) >= 0 ? (right(s, i) === s.where[i] ? ' ok' : ' no') : '';
        return `<g data-card="${i}"><rect class="w4-scard${sel.card === i ? ' hi' : ''}${st}" x="${c.x}" y="${c.y}" width="${c.w}" height="${CH}" rx="12"${col ? ` style="fill:${col}"` : ''}/>` +
          W4.txt(c.x + c.w / 2, c.y + CH / 2 + 1, s.items[i], W4.fitSize(s.items[i], c.w, Math.round(28 * K), 18)) + (st ? `<text class="w4-mark${st}" x="${c.x + c.w - 14}" y="${c.y + 16}" font-size="20" text-anchor="middle" dominant-baseline="middle" pointer-events="none">${st === ' ok' ? '✓' : '✗'}</text>` : '') + '</g>'; };
      let g = `<g data-box="-1"><rect class="w2-tray${sel.box === -1 ? ' hi' : ''}" x="${PAD}" y="${PAD}" width="${W - 2 * PAD}" height="${G.ph}" rx="16"/></g>`;
      if (!G.pf.out.length) g += W4.txt(W / 2, PAD + G.ph / 2, 'Every card is sorted', 24, 'w4-lab');
      s.groups.forEach((name, k) => { const b = G.boxes[k], col = s.col['b' + k];
        g += `<g data-box="${k}"><rect class="w4-sbox${sel.box === k ? ' hi' : ''}" x="${b.x}" y="${G.by}" width="${b.w}" height="${G.bh}" rx="16"${col ? ` style="stroke:${col}"` : ''}/>` +
          `<g data-bname="${k}"><rect class="w4-sname" x="${b.x + 6}" y="${G.by + 6}" width="${b.w - 12}" height="${NAMEH - 6}" rx="12"${col ? ` style="fill:${col}"` : ''}/>${W4.txt(b.x + b.w / 2, G.by + NAMEH / 2 + 3, name, W4.fitSize(name, b.w - 16, Math.round(26 * Math.min(K, 1.3)), 16))}</g>` +
          W4.txt(b.x + b.w - 18, G.by + G.bh - 22, String(s.where.filter(x => x === k).length), Math.round(30 * K), 'w4-t', 'end') + '</g>'; });
      G.pf.out.forEach(c => { g += card(c); }); G.boxes.forEach(b => b.f.out.forEach(c => { g += card(c); }));
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${G.H}" xmlns="${NS}" role="img" aria-label="Sorter">${g}</svg>`;
      size(ctx, W, G.H);
    },
    move(ctx, i, k) { const s = ctx.s; if (s.where[i] === k) return false; s.where[i] = k; s.rev.ok = false; if (s.all) { s.all = false; delete s.whereBefore; } },
    boxAt(ctx, p) { const s = ctx.s, G = geo(s); if (p[1] < G.by - 6) return -1; const k = G.boxes.findIndex(b => p[0] >= b.x - 7 && p[0] <= b.x + b.w + 7); return k < 0 ? null : k; },
    parts: '[data-card], [data-box]',
    partLabel: (ctx, el) => el.dataset.card != null ? 'Card ' + ctx.s.items[+el.dataset.card] : +el.dataset.box < 0 ? 'The pile' : 'Box ' + ctx.s.groups[+el.dataset.box],
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-card], .wyt [data-box]'); return !c ? null : c.dataset.card != null ? 'i' + c.dataset.card : c.dataset.box !== '-1' ? 'b' + c.dataset.box : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const n = +id.slice(1); if (!((id[0] === 'i' && n < ctx.s.items.length) || (id[0] === 'b' && n < ctx.s.groups.length))) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a card is picked (tap it again to let it go); a box or the pile takes the picked card
    tap(ctx, el) {
      TK.closePops();
      const c = el.closest && el.closest('[data-card]'), b = el.closest && el.closest('[data-box]');
      if (c) { const i = +c.dataset.card; ctx.sel = this.picked(ctx) === i ? null : { card: i }; return ctx.draw(); }
      if (b) {
        const i = this.picked(ctx), k = +b.dataset.box; if (i < 0) { if (k >= 0) ctx.toast('Tap a card first, then its box'); return; }
        ctx.sel = null; if (ctx.act(() => this.move(ctx, i, k)) === false) ctx.draw();
      }
    },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-card]'); return c ? { i: +c.dataset.card } : null; },
        lift: (ref, on) => { const c = v.box.querySelector(`[data-card="${ref.i}"]`); if (c) c.classList.toggle('w4-lift', on); },
        over: (ref, p) => { const k = this.boxAt(ctx, p); v.box.querySelectorAll('.w4-sbox, .w2-tray').forEach(r => r.classList.toggle('hi', +r.parentNode.dataset.box === k)); return k == null ? null : { text: k < 0 ? 'Back to the pile' : 'Into ' + ctx.s.groups[k], go: true }; },
        drop: (ref, p) => { const k = this.boxAt(ctx, p); if (k == null) return ctx.draw(); if (ctx.act(() => this.move(ctx, ref.i, k)) === false) ctx.draw(); },
        noRing: () => true,
      });
    },
    cardC(ctx, i) { const s = ctx.s, G = geo(s), all = G.pf.out.concat(...G.boxes.map(b => b.f.out)), c = all.find(q => q.i === i) || all[0]; return c ? P2S(ctx, c.x + c.w / 2, c.y + CH / 2) : P2S(ctx, W / 2, 40); },
    boxC(ctx, k) { const G = geo(ctx.s), b = G.boxes[Math.min(k, G.boxes.length - 1)]; return P2S(ctx, b.x + b.w / 2, G.by + NAMEH / 2); },
    firstPile: s => Math.max(0, s.where.indexOf(-1)),
    help: [
      { demo: 'drag', say: 'Drag a card into a box.', show: ctx => ({ pts: [def.cardC(ctx, def.firstPile(ctx.s)), def.boxC(ctx, 0)] }) },
      { demo: 'tap', say: 'Or tap a card, then tap its box.', show: ctx => ({ tap: true, pts: [def.cardC(ctx, def.firstPile(ctx.s)), def.boxC(ctx, 0)] }) },
      { demo: 'tap', say: 'Back to the pile puts the picked card back.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="pile"]')] }) },
      { demo: 'field', say: 'Tap the ? to check which cards are right.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Ask "Why does it go there?" before each card goes in a box: the sorting rule in words.',
      'Show the ? to mark each card right or not (when the problem has a rule).',
      'Show answer sorts every card; Start again puts them back.',
      'Color a box and its cards to talk about one group.'],
    coach: [
      { at: ctx => { const p = def.cardC(ctx, 0); return p && { left: p[0] - 48, top: p[1] - 32, right: p[0] + 48, bottom: p[1] + 32, width: 96, height: 64 }; }, say: 'Drag a card into a box, or tap it and then its box.', side: 'below' },
      { at: ctx => TK.util.elR(ctx, '[data-cc="next"]'), say: 'Next card picks the next card in the pile.', side: 'above' },
      HELPBTN],
    right, geo,
  };
  if (window.AwsajWork) window.AwsajWork.tool(def);   // the set-up field `work` (tk/cube.js)
/*TRY*/
  /* ---------------- Try it, one step at a time (AwsajDataTap, tk/tally.js): tap the box a card goes in, tap the cards of a box, tap the heavier one.
     The free sorting stays for a problem with no steps. */
  if (window.AwsajDataTap) window.AwsajDataTap.tool(def, c => {
    if (c.s.work) { const q = window.AwsajDataTap.words(c.html); return q ? { ask: q } : null; }
    const AT = window.AwsajDataTap, { D, P, say, i, n, k: kind, s } = c; if (!D.at) return null;
    const S = AT.sents(c.html.replace(/<span class="dm-whyl[\s\S]*$/, '')), T = S.map(AT.plain), last = i === n - 1, G = (D.G || s.groups.map(gName)).map(String), M = s.items.length, all = [...Array(M).keys()], low = x => String(x).toLowerCase().trim(), Cap = t => t.charAt(0).toUpperCase() + t.slice(1), dc = L => L.map(j => ({ id: j, q: `[data-dc="${j}"]` })), box = G.map((_, k) => ({ id: k, q: `[data-dbox="${k}"]` })), clear = o => Object.assign({}, P, { lit: [], ring: [], res: null }, o || {}), ringN = (D.ring || []).filter(j => !(P.ring || []).includes(j)), nw = all.filter(j => D.at[j] >= 0 && !((P.at || [])[j] >= 0)), left = all.filter(j => !((P.at || [])[j] >= 0)), open = !D.hid && !D.seen;
    if (D.scale) {
      const h = /^(The .*? side goes (?:down|up)\. It is) (heavier|lighter)\.$/.exec(say); if (h) return { ask: `${h[1]} [[heavier|lighter:${h[2]}]].`, hint: 'Down is heavier. Up is lighter.' };
      const m = /^The (heavier|lighter) one is/.exec(say); if (m && ringN.length === 1) return { ask: `Which one is ${m[1]}? Tap it.`, cand: dc([0, 1]), ans: ringN, hint: 'Look at the 2 sides. Down is heavier.', dm: clear({ lab: [] }) };
    } else {
      const name = j => { const f = /^(\d+ )?(\d+)\/(\d+)$/.exec(String(s.items[j])); if (f) return null; const t = T.map(z => /^(.*?):/.exec(z)).filter(Boolean).map(z => z[1]), a = nw.indexOf(j); return t.length >= nw.length ? t[a] : null; };
      if (nw.length && open && G.length > 1 && G.length < 6 && !last) {
        const one = nw[0], same = nw.every(j => D.at[j] === D.at[one]), k = D.at[one], rest = left.filter(j => (D.fin || [])[j] === k), nm = name(one), f = c.m > 1;
        if (!f && nw.length > 1 && same && rest.length === nw.length && left.length > nw.length && left.length < 13) return left.length > 4 && c.ctx.v.box.getBoundingClientRect().width < 560 ? { ask: 'Look at the yellow cards. Which box do they go in? Tap the box.', cand: box, ans: [k], hint: c.all[0].split(/(?<=[.?]) /).pop(), dm: clear({ lit: nw.slice() }) } :  { ask: `Which ones go in “${Cap(G[k])}”? Tap them.`, cand: dc(left), ans: nw, hint: c.all[0].split(/(?<=[.?]) /).pop(), dm: clear() };
        if (!f) return { ask: `Look at the yellow card${nm && nm.length < 24 && !/^\d+ /.test(nm) ? `: ${AT.esc(nm)}` : ''}. Which box does it go in? Tap the box.`, cand: box, ans: [k], hint: c.all[0].split(/(?<=[.?]) /).pop(), dm: clear({ lit: [one] }) };
        const q = AT.words(c.html); if (q) return { ask: q };
        if (nw.length === 1 && nm && G.length < 5) return { ask: `${AT.esc(Cap(nm))}: which box? [[${G.map(AT.esc).join('|')}:${AT.esc(G[k])}]]`, hint: c.all[0].split(/(?<=[.?]) /).pop() };
        if (nw.length === 1 && G.length < 5 && left.length && left[0] === nw[0]) return { ask: `Look at the first card at the top. Which box? [[${G.map(AT.esc).join('|')}:${AT.esc(G[k])}]]`, hint: c.all[0].split(/(?<=[.?]) /).pop() };
        return false;
      }
      if (last && ringN.length && ringN.length < M && c.m < 2 && !/^(No|Yes)\b/.test(say)) {
        const h = /^Look in the box (.*?)\. /.exec(say), many = ringN.length > 1, ask = h ? `Look in the box ${AT.esc(h[1])}. ${many ? 'Which ones do' : 'Which one do'} we circle? Tap ${many ? 'them' : 'it'}.` : kind === 'odd one out' ? 'Which card is different? Tap it.' : kind === 'wrong' ? 'Which card is in the wrong box? Tap it.' : /^Circle /.test(say) ? `Which ${many ? 'ones' : 'one'} do we circle? Tap ${many ? 'them' : 'it'}.` : null;
        if (ask) return { ask, cand: dc(all), ans: ringN, hint: kind === 'odd one out' ? 'It does not go with the others.' : 'Read the names of the boxes.', dm: clear() };
      }
      if (last && c.m > 1 && ringN.length && ringN.length < M && /^(Look in the box .*?\. )?(Circle|Color) /.test(say)) {
        const h = (/^Look in the box .*?\. /.exec(say) || [''])[0], w = /^Color/.test(say.slice(h.length)) ? 'color' : 'circle', nm = all.map(j => String(s.items[j].say || s.items[j].label || s.items[j].t || s.items[j].name || (typeof s.items[j] === 'string' ? s.items[j] : ''))), one = ringN.length === 1 && M < 5 && nm.every((z, j) => z && z.length < 22 && nm.indexOf(z) === j);
        return one ? { ask: `${AT.esc(h)}Which one do we ${w}? [[${nm.map(AT.esc).join('|')}:${AT.esc(nm[ringN[0]])}]]`, hint: 'Read the names of the boxes.' } : { ask: `${AT.esc(h)}How many do we ${w}? [[${ringN.length}]]`, hint: 'Read the names of the boxes. Then count.' };
      }
      if (last && c.m > 0 && !/\d/.test(say) && kind === 'sort') return false;
    }
    const q = AT.count(c.html) || AT.words(c.html, (w, a) => a && G.some(g => low(g) === low(w)) && G.length < 6 ? G.map(g => low(g) === low(w) ? w : g) : null); return q ? { ask: q } : null;
  });
/*END TRY*/
  TK.define(def);
})();

/* The sorter's `work` kinds (AwsajWork, tk/cube.js):
     shapes   { of: [shape names], ask: 'sides' | 'vertices' | 'both' | 'name' | 'which' | 'claim' | 'draw', target, who, only }   count the sides
              of each shape one by one, then it goes in its box; shapes: triangle, square, rectangle, kite, parallelogram, quadrilateral,
              pentagon, house, pentagon2, hexagon, hexagon2, L, octagon, circle, open, arch, sector
     boxes    { items: [[picture or words, box number, why], ...], boxes: [names], ask, fin, why, echo, ans, eq }   the problem's own cards
     corners  { }   the corners of a right triangle sorted into right angle | not */
(function () {
  'use strict';
  const K = window.AwsajWork; if (!K) return;
  const { add, INK, BLUE, GREEN, GREY, y, o, g, a, end, range, W, E, ands, cap, count, txt, T, box, line, ring, wide, fit } = K;
  const an = t => (/^[aeiou]/.test(t) ? 'an ' : 'a ') + t, mk = t => t.replace(/\[(.*?)\]/g, (m, x) => a(x));
  const reg = (n, r0) => range(n, i => { const t = (r0 + i * 360 / n) * Math.PI / 180; return [50 * Math.cos(t), 50 * Math.sin(t)]; });
  const P = { triangle: [[-46, 40], [0, -44], [46, 40]], square: [[-40, -40], [40, -40], [40, 40], [-40, 40]], rectangle: [[-50, -28], [50, -28], [50, 28], [-50, 28]], kite: [[0, -50], [32, -14], [0, 50], [-32, -14]], parallelogram: [[-22, -34], [50, -34], [22, 34], [-50, 34]], quadrilateral: [[-46, -30], [32, -46], [48, 30], [-32, 44]], pentagon: reg(5, -90), house: [[-38, -8], [0, -46], [38, -8], [38, 44], [-38, 44]], pentagon2: [[-16, -46], [48, -34], [36, 36], [-32, 42], [-48, -6]], hexagon: reg(6, 0), hexagon2: [[-28, -40], [30, -36], [50, 4], [18, 42], [-32, 32], [-50, -4]], L: [[-44, -46], [-2, -46], [-2, 0], [46, 0], [46, 44], [-44, 44]], octagon: reg(8, 22.5) };
  const NM = { 3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 8: 'octagon' }, CU = { circle: 'It has a curved side', arch: 'The top is curved', sector: 'One side is curved', open: 'It has a gap, so it is not closed' };
  const PATH = { circle: 'M44 0A44 44 0 1 1 -44 0A44 44 0 1 1 44 0Z', arch: 'M-40 46V-4Q-20 -46 0 -46T40 -4V46Z', sector: 'M-38 40Q-56 -26 10 -46L50 40Z', open: 'M22 -46L46 40H-44V-40' };
  const COL = ['#cfe0f5', '#ffe0c2', '#dccff2', '#d3ecc8', '#fff0a8', '#d2efe9'], sG = (n, z, c) => `<path transform="scale(${z / 100})" d="${PATH[n] || 'M' + P[n].map(p => p.map(v => v.toFixed(1)).join(' ')).join('L') + 'Z'}" fill="${n === 'open' ? 'none' : c}" stroke="${INK}" stroke-width="${440 / z}" stroke-linejoin="round" stroke-linecap="round"/>`;
  const sd = n => P[n] ? P[n].length : 0;
  add('shapes', w => {
    const S = w.of, n = S.length, A = w.ask, one = n === 1, tg = w.target, nm = i => one ? 'the shape' : 'ABCDEF'[i], st = [], need = tg ? { triangle: 3, quadrilateral: 4, square: 4, rectangle: 4, pentagon: 5, hexagon: 6, polygon: 0 }[tg] : 0;
    const special = t => t === 'square' || t === 'rectangle', yes = t => tg === 'polygon' ? !!P[t] : tg === 'closed' ? t !== 'open' : special(tg) ? t === tg : sd(t) === need, neg = /^not/.test(w.want || '');
    const why = t => CU[t] ? CU[t] : `${sd(t)} straight sides`; let boxes, bi, eq, ans = null;
    if (A === 'which' || A === 'claim' || A === 'draw') { boxes = [tg === 'polygon' ? 'polygon' : tg === 'closed' ? 'closed' : special(tg) ? tg : `${tg}: ${need} sides`, `not a ${tg}`.replace('a closed', 'closed')]; bi = t => yes(t) ? 0 : 1; }
    else { const B = w.boxes || (A === 'name' || S.some(special) ? (S.some(special) ? ['triangle', 'square', 'rectangle', 'pentagon', 'hexagon'] : ['3', '4', '5', '6'].map(k => `${k} sides: ${NM[k]}`)) : [...new Set([3, 4, 5, 6, sd(S[0])])].sort((p, q) => p - q).map(k => `${k} ${A === 'vertices' ? 'vertices' : 'sides'}`)); boxes = B; bi = t => { const k = sd(t); return B.findIndex(b => b === t || b.startsWith(k + ' ') || b === NM[k]); }; }
    const at0 = S.map(() => -1), all = S.map(bi), cn = t => sd(t);
    if (one) { const t = S[0], k = sd(t), V = A === 'vertices';
      st.push({ say: A === 'claim' ? `${w.who} says this is a ${y(tg)}. A ${tg} has ${need} straight sides. Look at each side.` : V ? `Here is the ${y(w.word || NM[k])}. A vertex is a corner. Count the vertices.` : `Here is the shape. A side is ${tg === 'polygon' ? 'one line of the outside' : 'a straight line'}. Count each side once.`, d: { at: at0 } });
      if (k) st.push({ say: V ? `Put a dot on each vertex: ${o(count(0, k))}.` : `Go around the shape: ${o(count(0, k))}.`, d: { at: at0, s: !V, v: V } }); else st.push({ say: `${o(CU[t])}. The other sides are straight.`, d: { at: at0, bad: 1 } });
      if (A === 'both') st.push({ say: `Now the vertices. 2 sides meet at each one: ${g(count(0, k))}.`, d: { at: at0, s: 1, v: 1 } });
      const nn = special(t) ? t : NM[k], f = A === 'claim' ? `${why(t)}, so it is not a ${tg}: ${a(w.no || 'False')}.` : A === 'why' ? '' : V ? `It has ${a(`${k} vertices`)}.` : A === 'both' ? `${a(`${k} sides`)} and ${a(`${k} vertices`)}. It is ${an(NM[k])}.` : A === 'sides' ? `It has ${a(`${k} sides`)}. It is ${an(NM[k])}.` : `${special(t) ? (t === 'square' ? '4 sides, all the same' : '4 sides: 2 long, 2 short') : `${a(k)} straight sides`}. It is ${/^[aeiou]/.test(nn) ? 'an' : 'a'} ${a(nn)}.`;
      st.push({ say: f + end(A === 'claim' ? `A ${tg} is closed and has only straight sides.`.replace('A triangle is closed and has only', 'A triangle has 3') : V ? 'A vertex is where 2 sides meet.' : special(t) && A === 'name' ? (t === 'square' ? 'All 4 sides are the same length.' : 'A square has 4 sides the same.') : 'The number of sides gives the name.', A === 'claim' ? `This is <b>not</b> a ${tg}.` : V ? `${cap(an(w.word || NM[k]))} has <b>${k} vertices</b>.` : `${/^[aeiou]/.test(nn) ? 'An' : 'A'} <b>${nn}</b> has <b>${k} sides</b>.`), d: { at: all, s: !V && !!k, v: V || A === 'both', bad: !k, ok: 1 } });
      eq = A === 'claim' ? d => `${W(`Is it a ${tg}?`)}${E.a('No', d)}` : A === 'name' ? d => `${W('It is a')}${E.a(nn, d)}` : d => `${W('It has')}${E.a(`${k} ${V ? 'vertices' : 'sides'}`, d)}`; ans = A === 'claim' ? null : A === 'name' ? nn : null; }
    else { const rl = tg === 'polygon' ? 'A polygon is closed and has only straight sides' : tg === 'closed' ? 'Closed means the sides all join up. No gap' : tg === 'square' ? 'A square has 4 sides, all the same' : tg === 'rectangle' ? 'A rectangle has 2 long sides and 2 short sides' : need ? `A ${tg} has ${need} straight sides` : 'Count the sides of each shape';
      st.push({ say: `${rl}. Look at each shape.`, d: { at: at0 } }, { say: `Count the sides: ${S.map((t, i) => `${nm(i)} ${o(CU[t] ? (t === 'open' ? 'open' : 'curved') : sd(t))}`).join(', ')}.`, d: { at: at0, n: 1 } });
      if (A === 'name') { S.forEach((t, i) => { if (i < n - 1) st.push({ say: `${nm(i)}: ${special(t) ? '4 sides, all the same' : `${sd(t)} sides`}. ${nm(i)} is a ${a(special(t) ? t : NM[sd(t)])}.`, d: { at: all.map((v, j) => j <= i ? v : -1), n: 1 } }); }); const L = S[n - 1]; st.push({ say: `${nm(n - 1)}: ${sd(L)} sides. ${nm(n - 1)} is a ${a(NM[sd(L)])}.` + end('Count the sides to find the name.', ands(S.map((t, i) => `<b>${nm(i)}</b> ${special(t) ? t : NM[sd(t)]}`)) + '.'), d: { at: all, n: 1, ok: 1 } }); eq = d => S.map((t, i) => `${W(nm(i))}${E.a(special(t) ? t : NM[sd(t)], d)}`).join(' '); }
      else { const Y = S.map((t, i) => yes(t) ? nm(i) : '').filter(Boolean), Z = S.map((t, i) => yes(t) ? '' : nm(i)).filter(Boolean), why2 = S.map((t, i) => yes(t) ? '' : `${nm(i)}: ${CU[t] ? CU[t].toLowerCase() : special(tg) && sd(t) === 4 ? 'the sides are not right' : `${sd(t)} sides`}`).filter(Boolean);
        if (Z.length) st.push({ say: `Not a ${tg}: ${ands(Z)}. ${cap(why2.slice(0, 2).join('. '))}.`.replace('Not a closed', 'Not closed'), d: { at: all.map(v => v === 1 ? 1 : -1), n: 1 } }); const R = neg ? Z : Y;
        st.push({ say: A === 'claim' ? `${ands(Y)} all have ${need} straight sides. ${w.who} is not right: ${a('False')}.` + end('A shape can look different. The number of sides counts.', `<b>${ands(Y)}</b> are all ${tg}s.`) : A === 'draw' ? `${neg ? 'We want a shape that is not' : 'These are'} ${neg ? `a ${tg}` : `${tg}s`}: ${a(ands(R))}. Draw ${w.k > 1 ? `${w.k} of them` : 'one like that'}${w.both ? `, then ${w.k} like ${ands(Z)}` : ''}. This is one way.` + end(w.why || (neg ? `It does not have ${need} sides.` : rl + '.'), neg ? `My shape is <b>not</b> a ${tg}.` : `My shape is a <b>${tg}</b>.`) : `${a(ands(Y))} ${Y.length > 1 ? 'are' : 'is'} ${tg === 'closed' ? 'closed' : Y.length > 1 ? tg + 's' : `a ${tg}`}.` + end(rl + '.', `<b>${ands(Y)}</b> ${tg === 'closed' ? 'is closed' : Y.length > 1 ? `are ${tg}s` : `is a ${tg}`}.`), d: { at: all, n: 1, ok: 1, r: neg ? 1 : 0 } });
        eq = A === 'claim' ? d => `${W(`Only ${nm(0)}?`)}${E.a('False', d)}` : d => `${W(neg ? `Not a ${tg}:` : `${cap(tg)}:`)}${E.a(ands(R), d)}`; ans = A === 'draw' ? null : A === 'claim' ? 'False' : Y; } }
    return { ans, eq, steps: st, pic(d, X, H) {
      const out = [], nb = boxes.length, bw = 960 / nb, bh = Math.max(150, H * (one ? .36 : .42)), by = H - bh / 2 - 12, top = H - bh - 24, fs = Math.min(...boxes.map(b => fit(b.split(': ')[0], bw - 24, 46)));
      boxes.forEach((b, i) => { const x = 20 + bw * (i + .5), hot = d.ok && (one ? all[0] === i : A === 'name' ? all.includes(i) : i === (d.r || 0)); out.push(box('b' + i + (hot ? 'h' : ''), x, by, bw - 12, bh, { f: '#fffdf2', c: hot ? BLUE : '#d4a514', w: hot ? 8 : 4, rx: 16 })); b.split(': ').forEach((t, k) => out.push(T(`bn${i}${k}`, x, by - bh / 2 + 34 + k * 42, t, Math.min(k ? fit(t, bw - 20, 40) : fs, 46), INK, { in: 'fade' }))); });
      const lh = boxes.some(b => /: /.test(b)) ? 100 : 60, zs = one ? Math.min(top - (A === 'both' || A === 'vertices' ? 120 : 90), 330) : Math.min(150, 940 / n - 26, top - 90), zb = one ? Math.min(bh - lh - 18, bw - 60) : 0;
      S.forEach((t, i) => { const k = d.at[i], inb = k >= 0; let x, yy, z; if (one) { const X0 = inb && !d.ok; void X0; x = 500; yy = top / 2 + 4; z = zs; } else if (!inb) { x = 500 + (i - (n - 1) / 2) * (940 / n); yy = top * .43; z = zs; } else { const M = all.map((v, j) => v === k ? j : -1).filter(j => j >= 0), c = M.indexOf(i), cw = Math.min((bw - 30) / M.length, 150); x = 20 + bw * (k + .5) + (c - (M.length - 1) / 2) * cw; z = Math.min(cw - 14, bh - lh - 56); yy = by - bh / 2 + lh + z / 2 + 4; }
        const G0 = sG(t, 100, COL[i % 6]); out.push({ id: 's' + i, x, y: yy, k: z / 100, g: G0, in: 'pop' });
        if (one && inb) out.push({ id: 'cp', x: 20 + bw * (k + .5), y: by - bh / 2 + lh + zb / 2 + 2, k: zb / 100, g: G0, in: 'drop' });
        if (one && P[t]) { const Q = P[t].map(p => [x + p[0] * z / 100, yy + p[1] * z / 100]), m = Q.length; range(m, j => { const p = Q[j], q = Q[(j + 1) % m]; if (d.s) { out.push(line('e' + j, p[0], p[1], q[0], q[1], d.v ? '#e08a2c' : '#e0701a', 11)); const mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2, nx = q[1] - p[1], ny = p[0] - q[0], L0 = Math.hypot(nx, ny); if (!d.v) out.push(T('en' + j, mx + nx / L0 * 36, my + ny / L0 * 36, String(j + 1), 44, '#b85a14')); } if (d.v) { out.push({ id: 'v' + j, x: p[0], y: p[1], g: `<circle r="13" fill="${GREEN}" stroke="#fff" stroke-width="3"/>`, in: 'pop' }); const l = Math.hypot(p[0] - x, p[1] - yy); out.push(T('vn' + j, p[0] + (p[0] - x) / l * 38, p[1] + (p[1] - yy) / l * 34, String(j + 1), 44, GREEN)); } }); }
        if (one && d.bad) out.push({ id: 'cv', x: x + (t === 'sector' ? -z * .3 : 0), y: yy - (t === 'arch' ? z * .1 : z * .0), g: `<path transform="scale(${z / 100})" d="${t === 'arch' ? 'M-40 6Q-20 -36 0 -36T40 6' : 'M-8 40Q-26 -26 40 -46'}" fill="none" stroke="#c0392b" stroke-width="5" stroke-linecap="round"/>`, in: 'draw' }, T('cl', t === 'arch' ? x + z * .62 + 60 : x - z * .5 - 110, yy - z * .2, 'curved', 50, '#c0392b'));
        if (!one) { const nx = nm(i); if (!inb) { out.push(T('l' + i, x, yy + z / 2 + 34, nx + (d.n ? `: ${CU[t] ? (t === 'open' ? 'open' : 'curved') : sd(t)}` : ''), Math.min(48, 940 / n / 4.6), INK, { id: 'l' + i + (d.n || '') })); } else out.push(T('l' + i, x, yy + z / 2 + 28, nx, 44, d.ok && k === (d.r || 0) ? BLUE : INK, { id: 'l' + i + (d.n || '') })); } });
      return out; } };
  });

  add('boxes', w => {
    const I = w.items, B = w.boxes, n = I.length, q = s => s.replace(/^the /, ''), st = [{ say: w.ask.replace(/\[(.*?)\]/g, (m, x) => y(x)), d: { n: 0 } }]; void q;
    const grp = n <= 4 ? I.map((x, i) => [i]) : I.reduce((L, x, i) => { if (i && I[i - 1][1] === x[1]) L[L.length - 1].push(i); else L.push([i]); return L; }, []); let c = 0;
    grp.forEach(G => { c += G.length; const same = G.every(i => I[i][1] === I[G[0]][1]); st.push({ say: G.length > 1 ? `${I[G[0]][2]}: ${G.map(i => o(w.names ? w.names[i] : I[i][0].replace(/^word /, ''))).join(', ')}. They go in ${o(B[I[G[0]][1]])}.` : G.map(i => `${I[i][2]}. It goes in ${(i % 2 ? g : o)(B[I[i][1]])}.`).join(' '), d: { n: c } }); void same; });
    st.push({ say: mk(w.fin) + end(w.why, w.echo), d: { n, ok: 1 } });
    return { ans: w.ans || null, eq: d => `${W(w.eq[0])}${E.a(w.eq[1], d)}`, steps: st, pic(d, X, H) {
      const out = [], nb = B.length, bw = 960 / nb, word = I.every(x => /^word /.test(x[0])), per = n > 6 ? 5 : n, rw = Math.ceil(n / per), top = H * (rw > 1 ? .4 : .38), bh = H - top - 20, by = top + bh / 2 + 8, z = Math.min(word ? 190 : 170, 920 / per - 20, (top - 30) / rw / (word ? .62 : 1.28)), hot = w.hot;
      B.forEach((b, k) => { const x = 20 + bw * (k + .5), h = d.ok && hot === k; out.push(box('b' + k + (h ? 'h' : ''), x, by, bw - 14, bh, { f: '#fffdf2', c: h ? BLUE : '#d4a514', w: h ? 8 : 4, rx: 16 }), T('bn' + k, x, by - bh / 2 + 36, b, Math.min(...B.map(t => fit(t, bw - 30, 48))), h ? BLUE : INK, { in: 'fade' })); });
      I.forEach(([t, k], i) => { const inb = i < d.n; let x, yy, zz = z; if (!inb) { const m = Math.min(per, n - Math.floor(i / per) * per); x = 500 + (i % per - (m - 1) / 2) * 940 / per; yy = 14 + (Math.floor(i / per) + .5) * (top - 14) / rw; } else { const M = I.map((v, j) => v[1] === k ? j : -1).filter(j => j >= 0), ff = word ? .66 : 1.42, pc = range(M.length, q => q + 1).reduce((b, q) => { const v = q => Math.min((bw - 30) / q - 12, (bh - 76) / Math.ceil(M.length / q) / ff); return v(q) > v(b) + 1 ? q : b; }, 1), j = M.indexOf(i), r = Math.floor(j / pc), rs = Math.ceil(M.length / pc), m = Math.min(pc, M.length - r * pc); zz = Math.min(z, (bw - 30) / pc - 12, (bh - 76) / rs / (word ? .66 : 1.42)); x = 20 + bw * (k + .5) + (j % pc - (m - 1) / 2) * (bw - 30) / pc; yy = by - bh / 2 + 68 + (r + .5) * (bh - 76) / rs; }
        const lb = w.names ? w.names[i] : word ? '' : t; out.push({ id: 'i' + i, x, y: yy, k: zz / 100, in: 'pop', g: `<g transform="translate(0 ${lb ? -12 : 0})">${K.pic(t, 100)}</g>` + (lb ? `<g transform="translate(0 54)">${txt(lb, fit(lb, 130, 27))}</g>` : '') }); });
      return out; } };
  });

  add('corners', () => ({ ans: 1, eq: d => `${W('Right angles:')}${E.a(1, d)}`, steps: [{ say: `The triangle has ${y('3 corners')}. A right angle is a square corner. Try a square card in each one.`, d: { n: 0 } }, { say: `The square card fits this corner. It goes in ${o('right angle')}.`, d: { n: 1 } }, { say: `The card does not fit here. The corner is smaller. It goes in ${g('not')}.`, d: { n: 2 } }, { say: `The last corner is smaller too. There is ${a(1)} right angle.` + end('Only 1 corner fits the square card.', 'It has <b>1 right angle</b>.'), d: { n: 3, ok: 1 } }], pic(d, X, H) {
    const out = [], th = H * .52, A = [[330, 30], [330, th - 20], [690, th - 20]], sq = 60, bh = H * .4, by = H - bh / 2 - 12; out.push({ id: 't', x: 0, y: 0, g: `<path d="M${A.map(p => p.join(' ')).join('L')}Z" fill="#cfe0f5" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/>`, in: 'fade' });
    const O = [1, 0, 2], dir = i => { const p = A[i], [q, r] = [A[(i + 1) % 3], A[(i + 2) % 3]].map(z => { const l = Math.hypot(z[0] - p[0], z[1] - p[1]); return [(z[0] - p[0]) / l, (z[1] - p[1]) / l]; }); return [q, r]; };
    ['right angle', 'not'].forEach((b, k) => out.push(box('b' + k + (d.ok && !k ? 'h' : ''), 260 + k * 480, by, 460, bh, { f: '#fffdf2', c: d.ok && !k ? BLUE : '#d4a514', w: d.ok && !k ? 8 : 4, rx: 16 }), T('bn' + k, 260 + k * 480, by - bh / 2 + 36, b, 48, INK, { in: 'fade' })));
    O.forEach((i, j) => { const [q, r] = dir(i), sc = 92, g0 = `<path d="M${q[0] * sc} ${q[1] * sc}L0 0L${r[0] * sc} ${r[1] * sc}" fill="none" stroke="${j ? GREEN : '#e0701a'}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>`; const inb = j < d.n; out.push({ id: 'c' + j, x: inb ? (j ? 610 + (j - 1) * 230 - (j === 2 ? -60 : 0) : 220) : A[i][0], y: inb ? by + (j === 1 ? -10 : 50) : A[i][1], g: g0, in: 'pop' }); if (d.n === j + 1 || j === 0 && !d.n && 0) out.push({ id: 'k' + j, x: A[i][0], y: A[i][1], g: `<path d="M0 0L${(i === 2 ? q : i === 1 ? [0, -1] : [0, 1]).map(v => v * sq).join(' ')}" stroke="none"/><rect x="${i === 2 ? -sq : 0}" y="${i ? -sq : 0}" width="${sq}" height="${sq}" fill="#fff3c4" fill-opacity=".75" stroke="${j ? '#c0392b' : GREEN}" stroke-width="5"/>`, in: 'pop' }); });
    return out; } }));
  window.AwsajWork.shape = sG;
})();
