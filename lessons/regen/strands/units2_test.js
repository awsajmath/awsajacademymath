// Checker for units2.js: units, changing units, adding amounts, stories.   node lessons/regen/strands/units2_test.js [runs]
// Every answer is worked out from the words with this file's own facts (sizes of things, units, what each story asks).
'use strict';
const C = (x) => Number(x).toLocaleString('en-US'), num = (s) => Number(String(s).replace(/,/g, ''));
// [family, size in the family's smallest unit]
const UN = { mm: ['l', 1], cm: ['l', 10], m: ['l', 1000], km: ['l', 1e6], g: ['m', 1], kg: ['m', 1000], mL: ['c', 1], L: ['c', 1000], second: ['t', 1], minute: ['t', 60], hour: ['t', 3600], day: ['t', 86400], week: ['t', 604800],
  month: ['y', 1], year: ['y', 12], inch: ['i', 1], foot: ['i', 12], yard: ['i', 36], ounce: ['w', 1], pound: ['w', 16], cup: ['q', 1], pint: ['q', 2], quart: ['q', 4], gallon: ['q', 16], dh: ['d', 1], QR: ['d', 100], '°C': ['T', 1] };
const u1 = (w) => ({ inches: 'inch', feet: 'foot' }[w] || (UN[w] ? w : w.replace(/s$/, '')));
function size(t, H, what) {   // "3 m 40 cm", "QR 3", "1 L"
  let s = 0, fam = null; const re = /QR ([\d,]+)|([\d,]+(?:\.\d+)?) (°C|[A-Za-z]+)/g; let m;
  while ((m = re.exec(t))) { const u = m[1] ? 'QR' : u1(m[3]), n = num(m[1] || m[2]); H.ok(!!UN[u], what + ': knows the unit ' + m[0]); if (fam) H.ok(fam === UN[u][0], what + ': the same kind of unit'); fam = UN[u][0]; s += n * UN[u][1]; if (!m[1] && /^(second|minute|hour|day|week|month|year|inch|foot|yard|ounce|pound|cup|pint|quart|gallon)$/.test(u)) H.ok((n === 1) === (m[3] === u), what + ': the unit word fits the number: ' + m[0]); }
  H.ok(fam !== null, what + ': reads ' + t); return s;
}
// real sizes, checked by hand: [least, most] in the smallest unit
const REAL = { l: { 'a pencil': [100, 200], 'an ant': [2, 12], 'a door': [1900, 2300], 'a crayon': [60, 110], 'a bus': [9000, 15000], 'an eraser': [25, 70], 'a football field': [90000, 120000], 'a spoon': [120, 220], 'a grain of rice': [4, 9], 'a classroom': [6000, 12000], 'a book': [150, 350], 'a ladybug': [4, 10], 'a car': [3500, 5500], 'a school hall': [12000, 40000] },
  m: { 'a paper clip': [0.5, 3], 'a melon': [1000, 5000], 'an apple': [100, 250], 'a bag of rice': [1000, 20000], 'a pencil': [3, 10], 'a chair': [2000, 9000], 'an egg': [40, 80], 'a child': [15000, 50000], 'a cookie': [8, 50], 'a dog': [3000, 40000], 'a banana': [90, 200], 'a full school bag': [2000, 8000] },
  c: { 'a spoon': [4, 20], 'a bucket': [5000, 20000], 'a cup': [150, 400], 'a bath': [100000, 300000], 'a can of juice': [200, 500], 'a fish tank': [10000, 200000], 'a glass': [150, 450], 'a big water bottle': [1500, 20000], 'a baby bottle': [100, 330], 'a sink': [5000, 30000] },
  i: { 'a pencil': [5, 8], 'a door': [78, 90], 'a crayon': [3, 5], 'a bed': [70, 84], 'a teacher’s desk': [40, 72], 'a spoon': [5, 9], 'a teacher': [58, 76], 'a key': [1.5, 4], 'a rug': [36, 130], 'an eraser': [1, 3] },
  w: { 'an apple': [4, 9], 'a laptop': [32, 100], 'an egg': [1.5, 3], 'a cat': [96, 240], 'a cookie': [0.5, 2], 'a melon': [32, 170], 'a child': [500, 1600], 'a banana': [3, 7] },
  t: { 'clap 5 times': [2, 8], 'write your name': [4, 30], 'eat lunch': [600, 3600], 'have a shower': [180, 900], 'brush your teeth': [100, 240], 'sleep at night': [8 * 3600, 11 * 3600], 'have a school day': [5 * 3600, 8 * 3600], 'tie your shoes': [5, 60], 'draw a picture': [300, 3600], 'do 5 star jumps': [4, 20], 'cook dinner': [1200, 7200], 'fly from Doha to London': [6 * 3600, 8 * 3600] } };
// what a story asks, by its words: [pattern, (numbers of the story) => answer]
const n1 = (q) => q;
const ASK = [
  [/and juice are [\d,]+ g\. Find the mass of the juice/, (q) => q[1] - q[0]],
  [/half full\..*capacity|capacity.*half full/i, (q) => 2 * q[0]], [/quarter full.*capacity/i, (q) => 4 * q[0]],
  [/walks (\d+) m to school\. Then .* home|goes \d+ km to the museum\. Then it goes \d+ km back/, (q) => q[0] + q[1]],
  [/has 1 L of .*?(\d+) (?:cups|equal cups)\. Each cup is (\d+) mL|1 L of water.*drinks (\d+) cups/, (q) => 1000 - q[1] * q[2]],
  [/holds (\d+) L.*Each cup holds.*number of cups/, (q) => q[0] * 1000 / q[1]],
  [/mass of (\d+) kg\. .* uses|has (\d+) kg of rice\. .* uses/, (q) => q[0] * 1000 - q[1]], [/has (\d+) L of .* (?:drinks|pours out) (\d+) mL\./, (q) => q[0] * 1000 - q[1]],
  [/minutes each day\. Find the total minutes in|Find the mass of \d+ (?:apples|packages)|Find the cost of|swims \d+ lengths|runs \d+ laps|A box holds \d+ bags|\d+ times as long/, (q) => q.filter((x) => x !== 1 || q.length === 2)[0] * q.filter((x) => x !== 1 || q.length === 2)[1]],
  [/\d+ cups fill 1 (?:bottle|pitcher|bucket)\. How many cups fill \d+|holds \d+ mL\. Count \d+ spoons/, (q) => q[0] * q[q.length - 1]],
  [/costs \d+ dirhams\. How many (\d+) dh coins/, (q) => q[0] / q[1]],
  [/(?:how much (?:longer|shorter|taller|heavier)|the difference|how much (?:water|rice|juice)? ?is left|how much is left|How many grams are left|How long is it now|distance between|How far (?:does|he))/i, (q) => Math.max(...q) - Math.min(...q)],
  [/\d+ (?:cm|inches) (?:shorter)\. Find the length|gets \d+ °C colder/, (q) => q[0] - q[1]], [/\d+ (?:cm|inches) longer\. Find the length|gets \d+ °C warmer/, (q) => q[0] + q[1]],
  
  [/total|altogether|in all|sum of|gets \d+ riyals more|They join the towers/i, (q) => q[0] + q[1]]
];
const solve = {
  ms_best(p, H) {
    const w = 'ms_best', it = p.choices.items; let m, k;
    H.ok(new Set(it).size === it.length, w + ': different choices');
    if ((m = /^It takes about (\d+) ___ to (.+)\. Circle the unit\.$/.exec(p.prompt))) { const R = REAL.t[m[2]], good = it.map((x) => { const s = +m[1] * UN[u1(x)][1]; return s >= R[0] && s <= R[1]; }); H.ok(good.filter(Boolean).length === 1, w + ': one unit fits: ' + p.prompt); return { answer: [it[good.indexOf(true)]], right: good.indexOf(true), score: [it.length] }; }
    if ((m = /^Circle the best unit for the (length|height|mass|capacity) of (.+)\.$/.exec(p.prompt))) {
      // the best unit: the thing is between 1 and 1,000 of it, and no bigger unit of the row does that better (a classroom: m, not cm)
      const fams = { length: ['l', 'i'], height: ['l', 'i'], mass: ['m', 'w'], capacity: ['c', 'q'] }[m[1]], us = it.map(u1), f = fams.find((q) => us.filter((x) => UN[x][0] === q).length && REAL[q][m[2]]), R = REAL[f][m[2]];
      const ok = us.map((x) => (UN[x][0] === f && R[1] / UN[x][1] >= 1 && R[0] / UN[x][1] >= 0.45 ? UN[x][1] : 0)), best = Math.max(...ok), i = ok.indexOf(best);
      H.ok(best > 0, w + ': a unit fits ' + m[2]); return { answer: [it[i]], right: i, score: [it.length] };
    }
    m = /^Circle the best estimate for the (?:length|height|mass|capacity) of (.+)\.$/.exec(p.prompt) || /^About how long does it take to (.+)\? Circle\.$/.exec(p.prompt); H.ok(!!m, w + ': reads the question');
    const f = UN[u1(it[0].split(' ')[1])][0], R = REAL[f][m[1]], good = it.map((x) => { const [a, u] = x.split(' '); const s = num(a) * UN[u1(u)][1]; H.ok(UN[u1(u)][0] === f, w + ': one kind of unit'); return s >= R[0] && s <= R[1]; });
    H.ok(good.filter(Boolean).length === 1, w + ': exactly one estimate fits: ' + m[1] + ' ' + it); return { answer: [it[good.indexOf(true)]], right: good.indexOf(true), score: [it.length] };
  },
  ms_claim(p, H) {
    const w = 'ms_claim', bg = (x) => UN[/QR/.test(x) ? 'QR' : u1(x.split(' ')[1])][1], eq = (t) => { const [a, b] = t.split(' = '), m = /^(.+) ([+−]) (.+)$/.exec(a); return (m ? size(m[1], H, w) + (m[2] === '+' ? 1 : -1) * size(m[3], H, w) : size(a, H, w)) === size(b, H, w); }, bigN = (t) => Math.min(...t.split(' = ').map((x) => num(/[\d,]+/.exec(x)[0]))), cl = (n) => (n <= 2 ? 0 : n <= 5 ? 1 : n <= 9 ? 2 : 3);
    if (p.choices.style === 'rows' && / [+−] /.test(p.choices.rows[0].text)) return { answer: p.choices.rows.map((x) => (eq(x.text) ? 'True' : 'False')), score: [Math.max(...p.choices.rows.map((x) => { const q = x.text.split(' = ')[0].split(/ [+−] /).sort((c, d) => bg(d) - bg(c))[0], v = num(/[\d,]+/.exec(q)[0]); return v <= 3 ? 0 : v <= 5 ? 1 : v <= 9 ? 2 : 3; }))] };
    if (p.choices.style === 'rows') { const a = p.choices.rows.map((x) => (eq(x.text) ? 'True' : 'False')); p.choices.rows.forEach((x, i) => H.ok(p.choices.items[x.right] === a[i], w + ': the right word')); return { answer: a, score: [Math.max(...p.choices.rows.map((x) => { const s = x.text.split(' = '), big = s.sort((c, d) => UN[/QR/.test(d) ? 'QR' : u1(d.split(' ')[1])][1] - UN[/QR/.test(c) ? 'QR' : u1(c.split(' ')[1])][1])[0]; return cl(num(/[\d,]+/.exec(big)[0])); }))] }; }
    const t = /“(.+)\.”/.exec(p.prompt)[1], ok = eq(t), i = p.choices.items.indexOf(ok ? 'True' : 'False'), n = cl(num(/[\d,]+/.exec(t.split(' = ').sort((c, d) => bg(d) - bg(c))[0])[0]));
    if (p.choices.boxes) { const m = /^(.+) = \[\] (.+)$/.exec(p.frame); return { answer: [C(size(m[1], H, w) / UN[u1(m[2])][1])], right: i, score: [n] }; }
    return { answer: [p.choices.items[i]], right: i, score: [n] };
  },
  ms_circle(p, H) {
    const w = 'ms_circle', it = p.choices.items, v = it.map((x) => size(x, H, w)), less = /shorter|lighter|smaller|shortest|lightest|smallest|coldest/.test(p.prompt), b = less ? Math.min(...v) : Math.max(...v), i = v.indexOf(b);
    H.ok(v.filter((x) => x === b).length === 1, w + ': one right amount'); let sc = Math.max(...it.map((x) => num(/[\d,]+/.exec(x)[0]))), us = new Set(it.map((x) => x.replace(/[\d,]+ ?/, '')));
    if (us.size > 1 && new Set(it.map((x) => u1(x.split(' ').pop()))).size > 1 || /QR/.test(it.join())) { const big = it.map((x, k) => [UN[/QR/.test(x) ? 'QR' : u1(x.split(' ')[1])][1], num(/[\d,]+/.exec(x)[0])]).sort((a, c) => c[0] - a[0])[0][1]; sc = big; } else sc = sc <= 10 ? 0 : sc <= 49 ? 1 : sc <= 99 ? 2 : 3;
    if (p.choices.boxes) { const m = /^(.+) = \[\] (.+)$/.exec(p.frame); return { answer: [C(size(m[1], H, w) / UN[u1(m[2])][1])], right: i, score: [sc] }; }
    return { answer: [it[i]], right: i, score: [sc] };
  },
  ms_ord(p, H) {
    const w = 'ms_ord', down = /Start with the (longest|heaviest|greatest|latest|tallest)|from (longest|greatest|heaviest|largest)/.test(p.prompt), a = p.story.split(' · '), v = a.map((x) => size(x, H, w)), s = v.map((x, i) => i).sort((x, y) => (down ? v[y] - v[x] : v[x] - v[y])), t = s.map((i) => a[i]);
    H.ok(new Set(v).size === 3, w + ': 3 different amounts'); const big = a.map((x) => [UN[u1(x.split(' ')[1])][1], num(x.split(' ')[0])]).sort((x, y) => y[0] - x[0])[0][1];
    if (p.choices) { const h = p.choices.items.map((x, i) => (x === t.join(', ') ? i : -1)).filter((i) => i >= 0); H.ok(h.length === 1, w + ': one right order'); return { answer: ['ABC'[h[0]]], right: h[0], score: [big] }; }
    const M = Math.max(...v.map((x, i) => num(a[i].split(' ')[0]))); return { answer: t.map((x) => x.split(' ')[0]), score: [M <= 9 ? 0 : M <= 49 ? 1 : M <= 99 ? 2 : 3] };
  },
  ms_sum(p, H) {
    const w = 'ms_sum', sg = /−|Subtract|difference/.test(p.prompt + p.frame) ? -1 : 1, last = (l) => { const m = /\[\] ([A-Za-z]+)(?: \[\] ([A-Za-z]+))?$/.exec(l); return m; };
    const val = (l) => { const m = /^(.*?) ([+−]) (.*?) = /.exec(l); return m ? size(m[1], H, w) + (m[2] === '+' ? 1 : -1) * size(m[3], H, w) : size(/^(.*?) = /.exec(l)[1], H, w); };
    const pr = p.prompt; let tot = null, m, sc;
    if ((m = /^(?:Add|Find the total of) (.+?) and (.+?)\./.exec(pr))) tot = size(m[1], H, w) + size(m[2], H, w);
    else if ((m = /^Subtract (.+?) from (.+?)\./.exec(pr))) tot = size(m[2], H, w) - size(m[1], H, w);
    else if ((m = /^Find the difference between (.+?) and (.+?)\./.exec(pr))) tot = Math.abs(size(m[2], H, w) - size(m[1], H, w));
    else if ((m = /(?:Find|same as) (.+?) − (.+?)[.?](?: |$)/.exec(pr))) tot = size(m[1], H, w) - size(m[2], H, w);
    else if (!/cut off/.test(pr) && (m = /^[^.]*? (?:is|has) ([^.]*?)(?: long| of [a-z]+| in all)?\. [^.]*? (?:is|has|uses|drinks|cuts off) ([^.]*?)(?: long| is cut off)?\./.exec(pr))) tot = size(m[1], H, w) + (/total/.test(pr) ? 1 : -1) * size(m[2], H, w);
    if ((m = /is 1 m long\. (\d+) cm is cut off/.exec(pr))) tot = 1000 - 10 * m[1];
    const nums = (pr + ' ' + p.frame).match(/[\d,]+/g).map(num);
    if (!/\d+ (?:L|kg|m|h) \d+ (?:mL|g|cm|min)/.test(pr + ' ' + p.frame) && /(?:^|\D)1,?000 m[Lg]|1 (?:L|kg|m) /.test(pr + p.frame) && /−/.test(pr + p.frame) || /1 L|1 m long/.test(pr) && tot !== null && tot < 1000 && /1 L|1 m/.test(pr) && !/ \d+ m?L \d/.test(pr)) { const b = nums.find((x) => x > 1 && x !== 1000 && !(x === 100 && /cm/.test(pr + p.frame))); sc = b % 100 === 0 && b >= 100 ? 0 : b % 10 === 0 && b < 100 && /cm/.test(pr + p.frame) ? 0 : /cm/.test(pr + p.frame) ? (b % 5 ? 2 : 1) : b % 50 === 0 ? 1 : 2; }
    if (p.choices) { const h = p.choices.items.map((x, i) => (size(x, H, w) === tot ? i : -1)).filter((i) => i >= 0); H.ok(h.length === 1, w + ': one right choice'); return { answer: ['ABC'[h[0]]], right: h[0], score: [sc != null ? sc : Math.max(...nums.filter((x) => x < 10))] }; }
    const lines = p.frame.replace(/= QR \[\]/, '= [] QR').split('\n'), ans = [];
    lines.forEach((l) => {
      const o = last(l), T = / = /.test(l) ? val(l) : tot; H.ok(T > 0 && !!o, w + ': reads ' + l); const s1 = UN[u1(o[1])][1];
      if (tot !== null && lines.length === 1) H.ok(T === tot, w + ': the words and the calculation agree');
      if (o[2]) { const s2 = UN[u1(o[2])][1]; ans.push(Math.floor(T / s1), (T % s1) / s2); } else ans.push(T / s1);
    });
    H.ok(ans.every((x) => Number.isInteger(x) && x > 0), w + ': whole answers');
    if (sc == null) { const two = /\d+ (L|kg|m|h) \d+/.test(pr + p.frame) || lines.length > 1 || new Set((p.frame.match(/\b(mm|cm|m|mL|L|g|kg)\b/g) || [])).size > 1; if (two) sc = Math.max(...(pr + ' ' + p.frame).match(/[\d,]+(?= (?:cm|L|kg|m)\b)/g).map(num).filter((x) => x < 20)); else { const M = Math.max(...nums); sc = M; } }
    return { answer: ans.map(C), score: [sc] };
  },
  ms_story(p, H) {
    const w = 'ms_story', q = (p.prompt.replace(/\b1 (?:apple|notebook|bucket|bottle|pitcher|spoon)\b/g, 'one').match(/\d[\d,]*/g) || []).map(num), a = ASK.find((x) => x[0].test(p.prompt)); H.ok(!!a, w + ': knows what the story asks: ' + p.prompt); if (!a) return { answer: [], score: [0] };
    const A = a[1](q.length ? q : [0]); H.ok(Number.isInteger(A) && A > 0, w + ': a whole answer: ' + p.prompt);
    const m = /^([\d,]+) ([+−×]) ([\d,]+) = \[\]/.exec(p.frame); if (m) H.ok((m[2] === '+' ? num(m[1]) + num(m[3]) : m[2] === '×' ? num(m[1]) * num(m[3]) : num(m[1]) - num(m[3])) === A, w + ': the calculation fits the story');
    if (p.picture) { const r = [...p.picture.matchAll(/<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"/g)].map((x) => +x[3]), t = [...p.picture.matchAll(/font-weight="700"[^>]*>([^<]+)</g)].map((x) => x[1]); H.ok(r.length === 3 && Math.abs(r[0] - r[1] - r[2]) < 0.5 && t.filter((x) => x === '?').length === 1, w + ': 2 bars, a gap and one ?'); const full = t.map((x) => (x === '?' ? A : num(x))); H.ok(full[0] === full[1] + full[2] && Math.abs(r[1] / r[0] - full[1] / full[0]) < 0.01, w + ': the bars fit the story'); }
    const n = (p.frame.match(/\[\]/g) || []).length, sum = q.reduce((x, y) => x + y, 0);
    if (n === 4) return { answer: [C(A), C(A), Math.floor(A / 100), A % 100], score: [sum] };
    if (n === 3) { const W = /km$|kg$|L$/.test(p.frame) ? 1000 : 100; return { answer: [C(A), C(A), String(A / W)], score: [sum] }; }
    return { answer: [C(A)], score: [sum] };
  },
  ms_rate(p, H) {
    const w = 'ms_rate', F = { 'inches cm': 2.5, 'kg lb': 2.2, 'miles km': 1.6, 'cm inches': 1 / 2.5, 'km miles': 1 / 1.6 }, m = /^([\d.,]+) (\w+) is about \[\] (\w+)$/.exec(p.frame), f = F[m[2] + ' ' + m[3]]; H.ok(!!f, w + ': knows the units');
    const a = Math.round(num(m[1]) * f * 100) / 100, n = f < 1 ? a : num(m[1]); H.ok(/≈/.test(p.prompt), w + ': the fact is given'); const five = /5 miles ≈ 8 km/.test(p.prompt);
    return { answer: [String(a)], score: [five ? (n <= 20 ? 0 : n <= 40 ? 1 : 2) : n <= 4 ? 0 : n <= 10 ? 1 : 2] };
  }
};
const params = {
  ms_best: [].concat(...['len', 'mass', 'cap', 'clen', 'cmass', 'time'].map((k) => [{ k, ask: 'unit', grades: ['G2'] }, { k, ask: 'est', grades: ['G4'] }])).filter((x) => !(['mass', 'cap', 'clen', 'cmass'].includes(x.k) && false)),
  ms_claim: [{ pairs: [['m', 'cm']] }, { pairs: [['cm', 'mm']], ask: 'mixed' }, { pairs: [['h', 'min'], ['min', 's']], ask: 'one', box: 1 }, { pairs: [['kg', 'g'], ['km', 'm']], ask: 'rows' }, { pairs: [['week', 'day'], ['day', 'h'], ['h', 'min']], ask: 'rows' }, { pairs: [['m', 'cm']], ask: 'mixed' }, { pairs: [['cm', 'mm'], ['m', 'cm']], ask: 'sums', nolevel: 1 }, { pairs: [['cm', 'mm']], ask: 'one' }, { pairs: [['qt', 'pt']] }, { pairs: [['QR', 'dh']], box: 1 }].map((x) => Object.assign({ grades: ['G2', 'G4'] }, x)),
  ms_circle: [{ pair: ['m', 'cm'] }, { pair: ['cm', 'mm'], box: 1 }, { pair: ['h', 'min'], of: 'time' }, { pair: ['kg', 'g'], say: 'heavier', of: 'mass', box: 1 }, { u: 'cm', say: 'longest' }, { u: 'cm', say: 'shorter', n: 2 }, { u: 'C', say: 'coldest', of: 'temperature' }, { pair: ['QR', 'dh'], say: 'greater', of: 'value' }],
  ms_ord: [{ u: 'cm' }, { u: 'cm', down: 1 }, { pair: ['m', 'cm'] }, { pair: ['cm', 'mm'], down: 1 }],
  ms_sum: [{ u: 'QR' }, { u: 'QR', small: 1 }, { u: 'QR', small: 1, op: '−' }, { u: 'dh', small: 1, ten: 1 }, { u: 'dh' }, { u: 'cm' }, { u: 'cm', op: '−', col: 1 }, { u: 'g', round: 100 }, { u: 'mL', round: 50, op: '−' }, { u: 'g', round: 100, op: '−', q: 'Find the difference between {a} g and {b} g.' }, { kind: 'whole' }, { kind: 'whole', w: 100, pair: ['m', 'cm'] }, { kind: 'whole', fr: 'abc', q: 'Which is the same as 1 L − {b} mL? Circle it.' }, { kind: 'two' }, { kind: 'two', fr: 'steps' }, { kind: 'two', op: '−', fr: 'line', pair: ['kg', 'g'] }, { kind: 'two', op: '−', fr: 'steps' }, { kind: 'mix' }, { kind: 'mix', op: '−' }, { kind: 'mix', fr: 'one' }, { kind: 'two', pair: ['kg', 'g'], q: 'A book is {A} kg {a} g. A bag is {B} kg {b} g. Find the total mass.', fr: 'abc' }],
  ms_story: [{ grades: ['G2'] }, { grades: ['G2'], q: 'The red ribbon is {a} cm. The blue ribbon is {b} cm. Find how much longer the red ribbon is.', v: { a: 45, b: 28 }, e: 'a-b', bar: ['red', 'blue'], f: '? = [] cm' }, { grades: ['G2'], q: 'The rope is {a} inches. The string is {b} inches shorter. Find the length of the string.', v: { a: 40, b: 12 }, e: 'a-b', bar: ['rope', 'string', 'find'], u: 'inch' }, { grades: ['G4'], q: '1 apple has a mass of {a} g. Find the mass of {n} apples.', v: { a: 150, n: 4 }, e: 'n*a', u: 'g' }, { grades: ['G4'], q: 'The glass is half full. {a} mL is inside. Estimate the capacity.', v: { a: 200 }, e: 'half', u: 'mL' }],
  ms_rate: [{ k: 'inch' }, { k: 'inch', back: 1 }, { k: 'kg' }, { k: 'mile' }, { k: 'm58' }, { k: 'm58', back: 1 }]
};
module.exports = { strand: 'units2', strandId: 'measurement', solve, params, storyNoName: true };
if (require.main === module) process.exit(require('child_process').spawnSync('node', [require('path').join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'units2'], { stdio: 'inherit' }).status);
