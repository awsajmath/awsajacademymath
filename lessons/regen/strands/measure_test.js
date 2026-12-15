// Checker for the Measurement strand, round 1 (lessons/regen/strands/measure.js), and the mean.
//   node lessons/regen/strands/measure_test.js [runs]     (runs lessons/regen/strands_test.js on this strand, plus the checks below)
// Every answer is worked out here on its own from the student-facing words (prompt, frame, choices), with this file's own
// unit facts, never from the engine's values. A writing line (p.line) is checked way by way: each right way the key lists
// is read back by this file's own reader and must mean the answer; a choice card must have exactly one right choice.
'use strict';

// ---------------------------------------------------------- this checker's own facts and readers
const PER = {          // how many of the small unit in 1 of the big unit
  'minute>second': 60, 'hour>minute': 60, 'day>hour': 24, 'week>day': 7, 'year>month': 12, 'year>week': 52, 'year>day': 365,
  'cm>mm': 10, 'm>cm': 100, 'm>mm': 1000, 'km>m': 1000, 'kg>g': 1000, 'L>mL': 1000, 'QR>dh': 100,
  'foot>inch': 12, 'yard>foot': 3, 'yard>inch': 36, 'pound>ounce': 16, 'gallon>quart': 4, 'gallon>pint': 8, 'quart>pint': 2, 'pint>cup': 2, 'quart>cup': 4
};
const WORD = { seconds: 'second', minutes: 'minute', hours: 'hour', days: 'day', weeks: 'week', months: 'month', years: 'year',
  millimeters: 'mm', centimeters: 'cm', meters: 'm', kilometers: 'km', grams: 'g', kilograms: 'kg', milliliters: 'mL', liters: 'L',
  riyals: 'QR', dirhams: 'dh', riyal: 'QR', dirham: 'dh', inches: 'inch', feet: 'foot' };
const unitOf = (w) => { w = String(w).trim(); if (WORD[w]) return WORD[w]; const s = w.replace(/s$/, ''); return PER[s + '>second'] || Object.keys(PER).some((k) => k.split('>').includes(s)) ? s : w; };
function rel(a, b) { if (PER[a + '>' + b]) return { big: a, small: b, f: PER[a + '>' + b] }; if (PER[b + '>' + a]) return { big: b, small: a, f: PER[b + '>' + a] }; return null; }
const num = (s) => Number(String(s).replace(/,/g, ''));
const band = (n) => (n <= 5 ? 0 : n <= 10 ? 1 : n <= 20 ? 2 : n <= 99 ? 3 : 2 + String(Math.floor(n)).length);
const comma = (n) => Number(n).toLocaleString('en-US', { maximumFractionDigits: 6 });
const FORM = { abc: 0, box: 1, line: 2 };
function formOf(p) { return p.choices ? 'abc' : p.line ? 'line' : 'box'; }
// "QR 3 and 7 dh" -> 307 (dh); "QR 4" -> 400
function money(s) {
  let m = /^QR ([\d,]+) and (\d+) dh$/.exec(s.trim()); if (m) return num(m[1]) * 100 + +m[2];
  m = /^QR ([\d,]+)\.(\d\d)$/.exec(s.trim()); if (m) return num(m[1]) * 100 + +m[2];
  m = /^([\d,]+) riyals? and (\d+) dirhams?$/.exec(s.trim()); if (m) return num(m[1]) * 100 + +m[2];
  m = /^([\d,]+) dh$/.exec(s.trim()); if (m) return num(m[1]);
  m = /^QR ([\d,]+)$/.exec(s.trim()); if (m) return num(m[1]) * 100;
  return NaN;
}
const isStdMoney = (s) => { const m = /^QR ([\d,]+) and (\d+) dh$/.exec(s); return !!m && +m[2] < 100 && !/^0\d/.test(m[2]); };
// an amount in two units ("7 weeks and 3 days", "4 kg 750 g", "4.75 kg", "QR 7 and 18 dh") -> [value in the small unit, a, b, big, small]
function twoUnits(s) {
  s = s.trim();
  if (/^QR|riyal|dh$/.test(s)) { const v = money(s), m = /^QR ([\d,]+) and (\d+) dh$/.exec(s); return [v, m ? num(m[1]) : null, m ? +m[2] : null, 'QR', 'dh']; }
  let m = /^([\d,]+) (\w+)(?: and)? ([\d,]+) (\w+)$/.exec(s);
  if (m) { const B = unitOf(m[2]), S = unitOf(m[4]), r = rel(B, S); if (!r || r.big !== B) return [NaN]; return [num(m[1]) * r.f + num(m[3]), num(m[1]), num(m[3]), B, S]; }
  m = /^([\d,]+\.\d+) (\w+)$/.exec(s);
  if (m) { const B = unitOf(m[2]); const sm = Object.keys(PER).map((k) => k.split('>')).find((k) => k[0] === B); if (!sm) return [NaN]; return [Math.round(num(m[1]) * PER[B + '>' + sm[1]]), null, null, B, sm[1]]; }
  return [NaN];
}
// a 12-hour or 24-hour time, in figures or words -> minutes after midnight
function hm12(h, m, p) { if (h < 1 || h > 12 || m < 0 || m > 59) return NaN; return ((h % 12) + (p === 'pm' ? 12 : 0)) * 60 + m; }
function timeOf(s) {
  s = s.trim().replace(/\./g, '').replace(/\bpm\b/, 'pm').replace(/\bam\b/, 'am');
  let m = /^(\d{2}):(\d{2})$/.exec(s); if (m) return +m[1] < 24 && +m[2] < 60 ? +m[1] * 60 + +m[2] : NaN;
  m = /^(\d{1,2}):(\d{2}) (am|pm)$/.exec(s); if (m) return hm12(+m[1], +m[2], m[3]);
  m = /^(\d{1,2}) o'clock (am|pm)$/.exec(s); if (m) return hm12(+m[1], 0, m[2]);
  const next = (w) => (w === 'midnight' ? 24 * 60 : w === 'noon' ? 12 * 60 : NaN);
  m = /^(quarter|half|\d+ minutes) past (\d{1,2}) (am|pm)$/.exec(s);
  if (m) return hm12(+m[2], m[1] === 'quarter' ? 15 : m[1] === 'half' ? 30 : parseInt(m[1], 10), m[3]);
  m = /^(quarter|\d+ minutes) to (?:(\d{1,2}) (am|pm)|(midnight|noon))$/.exec(s);
  if (m) { const d = m[1] === 'quarter' ? 15 : parseInt(m[1], 10), at = m[4] ? next(m[4]) : hm12(+m[2], 0, m[3]); return (at - d + 1440) % 1440; }
  return NaN;
}
// exactly one choice means the answer (and it is written the usual way); returns its index
function oneRight(H, p, good, what) {
  const hits = p.choices.items.map((x, i) => (good(x) ? i : -1)).filter((i) => i >= 0);
  H.ok(hits.length === 1, what + ': exactly one choice is right');
  return hits[0];
}
const L = (i) => 'ABCD'[i];

// ---------------------------------------------------------- solvers: { answer, score, right? , accept? }
const solve = {
  measure_convert(p, H) {
    const lines = (p.frame || '').split('\n');
    let rows = lines.map((x) => /^(QR )?([\d,.]+)(?: (\w+))? = (QR )?\[\](?: (\w+))?$/.exec(x));
    if (rows.length === 1 && !rows[0]) {
      // "[] seconds" under "Find the seconds in 3 minutes." / "How many seconds are in 3 minutes?" / "Convert 3 minutes to seconds."
      let q = /^(?:Find the (\w+) in|How many (\w+)(?: are)? in|Write how many (\w+) are in|Convert|Change) ([\d,.]+) (\w+)(?: to (\w+))?[.?]$/.exec(p.prompt);
      const u = /^\[\] (\w+)$/.exec(p.frame);
      if (q) q = [q[4], q[5]];
      else { q = /^How many (\w+) make QR ([\d,]+)\?$/.exec(p.prompt); if (q) q = [q[2], 'QR']; }
      H.ok(!!(q && u), 'measure_convert: reads the question');
      rows = [q[1] === 'QR' ? [null, 'QR ', q[0], null, null, u[1]] : [null, null, q[0], q[1], null, u[1]]];
    }
    H.ok(rows.every(Boolean), 'measure_convert: every line reads "amount = [] unit"');
    let dp = 0, sz = 0;
    const ans = rows.map((m) => {
      const from = m[1] ? 'QR' : unitOf(m[3]), to = m[4] ? 'QR' : unitOf(m[5]), r = rel(from, to), x = num(m[2]);
      H.ok(!!r, 'measure_convert: the units belong together');
      const bigN = from === r.big ? x : x / r.f, a = from === r.big ? x * r.f : x / r.f;
      H.ok(Math.abs(a * 1000 - Math.round(a * 1000)) < 1e-6 && a > 0, 'measure_convert: an exact answer');
      const d = (String(bigN).split('.')[1] || '').length; dp = Math.max(dp, d); sz = Math.max(sz, band(Math.floor(bigN)));
      H.ok(Number.isInteger(+(from === r.big ? a : x).toFixed(6)), 'measure_convert: whole small units');
      return comma(+a.toFixed(6));
    });
    if (/^Convert \d/.test(p.prompt)) H.ok(/ to (\w+)\.$/.test(p.prompt) && unitOf(/ to (\w+)\.$/.exec(p.prompt)[1]) === (rows[0][4] ? 'QR' : unitOf(rows[0][5])), 'measure_convert: the question names the frame\'s unit');
    return { answer: ans, score: [dp, sz] };
  },
  measure_join(p, H) {
    const src = /=/.test(p.frame) ? p.frame.split(' = ')[0] : p.prompt.split('. How many')[0];
    const m = /^QR ([\d,]+) and (\d+) dh$/.exec(src) || /^([\d,]+) (\w+)(?: and)? ([\d,]+) (\w+)$/.exec(src);
    H.ok(!!m, 'measure_join: reads the two amounts');
    let a, b, f, small;
    if (m.length === 3) { a = num(m[1]); b = +m[2]; f = 100; small = 'dh'; } else {
      const r = rel(unitOf(m[2]), unitOf(m[4])); H.ok(!!r && r.big === unitOf(m[2]), 'measure_join: big unit first'); a = num(m[1]); b = num(m[3]); f = r.f; small = r.small;
    }
    H.ok(b > 1 && b < f, 'measure_join: the small part is less than 1 big unit');
    const u = /\[\] (\w+)$/.exec(p.frame); H.ok(u && unitOf(u[1]) === small, 'measure_join: the answer is in the small unit');
    const zero = f >= 100 && b < f / 10 ? 1 : 0;
    return { answer: [comma(a * f + b)], score: [a >= 10 ? 3 : zero ? 2 : a >= 4 ? 1 : 0] };
  },
  measure_split(p, H) {
    const q = /(?:equal to|Write|Convert|Change|are in) ([\d,]+) (\w+)[ ?.]/.exec(p.prompt) || /^([\d,]+) (\w+) = /.exec(p.frame);
    H.ok(!!q, 'measure_split: reads the amount');
    const n = num(q[1]), S = unitOf(q[2]);
    const r = Object.keys(PER).map((k) => k.split('>')).filter((k) => k[1] === S).map((k) => rel(k[0], k[1]));
    // the big unit: from the frame, the words or the choices
    const txt = p.frame + ' ' + p.prompt + ' ' + (p.choices ? p.choices.items.join(' ') : '');
    const pr = r.find((x) => new RegExp('\\b(' + x.big + '|' + Object.keys(WORD).filter((w) => WORD[w] === x.big).join('|') + '|' + x.big + 's)\\b').test(txt.replace(q[0], '')));
    H.ok(!!pr, 'measure_split: finds the big unit');
    const a = Math.floor(n / pr.f), b = n % pr.f, size = a >= 10 ? 2 : a >= 4 ? 1 : 0, form = formOf(p);
    H.ok(a >= 2 && b >= 2, 'measure_split: both parts are 2 or more');
    const out = { score: [size, FORM[form]] };
    if (form === 'abc') {
      out.right = oneRight(H, p, (x) => { const t = twoUnits(x); return t[0] === n && t[2] < pr.f; }, 'measure_split');
      p.choices.items.forEach((x, i) => { if (i !== out.right) H.ok(twoUnits(x)[0] !== n, 'measure_split: no wrong choice is the same amount'); });
      out.answer = [L(out.right)];
    } else if (form === 'line') {
      out.accept = p.line.accept; out.value = (x) => { const t = twoUnits(x); return t[0] === n && (t[2] == null || t[2] < pr.f); };
      out.answer = [p.line.accept[0]];
      H.ok(twoUnits(p.line.accept[0])[1] === a && twoUnits(p.line.accept[0])[2] === b, 'measure_split: the usual way comes first');
    } else {
      const fr = pr.big === 'QR' ? /= QR \[\] and \[\] dh$/ : new RegExp('= \\[\\] \\w+( and)? \\[\\] \\w+$');
      H.ok(fr.test(p.frame), 'measure_split: the frame prints the units');
      out.answer = [String(a), String(b)];
    }
    return out;
  },
  measure_money(p, H) {
    const form = formOf(p), all = p.prompt + ' ' + p.frame;
    let v, size;
    const ch = /costs (QR [\d,]+ and \d+ dh)\. You pay with QR (\d+)\./.exec(p.prompt);
    if (ch) {
      const price = money(ch[1]), pay = +ch[2] * 100; v = pay - price;
      H.ok(v > 100 && price % 100 > 0, 'measure_money: the change is more than QR 1');
      size = pay >= 2000 ? 2 : price % 10 ? 1 : 0;
    } else {
      const m = /(QR [\d,]+ and \d+ dh) ([+−]) (QR [\d,]+ and \d+ dh)/.exec(all);
      H.ok(!!m, 'measure_money: reads the sum');
      const a = money(m[1]), b = money(m[3]), add = m[2] === '+';
      v = add ? a + b : a - b;
      H.ok(isStdMoney(m[1]) && isStdMoney(m[3]) && v > 0, 'measure_money: amounts written the usual way');
      const x = add ? a % 100 + b % 100 >= 100 : a % 100 < b % 100, d5 = a % 10 || b % 10;
      size = x && Math.max(a, b) >= 1000 ? 3 : x ? 2 : d5 ? 1 : 0;
    }
    H.ok(v % 100 !== 0, 'measure_money: an answer with dirhams');
    const right = 'QR ' + comma(Math.floor(v / 100)) + ' and ' + (v % 100) + ' dh', out = { score: [size, FORM[form]] };
    if (form === 'abc') {
      out.right = oneRight(H, p, (x) => x === right, 'measure_money');
      p.choices.items.forEach((x, i) => { if (i !== out.right) H.ok(money(x) !== v, 'measure_money: no wrong choice is the same amount'); });
      out.answer = [L(out.right)];
    } else if (form === 'line') { out.accept = p.line.accept; out.value = (x) => money(x) === v; out.answer = [right]; }
    else { H.ok(/QR \[\] and \[\] dh$/.test(p.frame), 'measure_money: the frame prints QR and dh'); out.answer = [String(Math.floor(v / 100)), String(v % 100)]; }
    return out;
  },
  measure_time24(p, H) {
    const form = formOf(p);
    let q = /^(?:Write|Which is) (\d{1,2}:\d{2} [ap]\.m\.)(?: on the 24-hour clock\.|\? Circle one\.)$/.exec(p.prompt), t, out;
    if (q) {
      t = timeOf(q[1]); H.ok(!isNaN(t), 'measure_time24: reads the 12-hour time');
      const h = Math.floor(t / 60), m = t % 60, right = String(h).padStart(2, '0') + ':' + String(m).padStart(2, '0');
      out = { score: [h % 12 === 0 ? 2 : h >= 12 ? 1 : 0, FORM[form]] };
      if (form === 'abc') { out.right = oneRight(H, p, (x) => x === right, 'measure_time24'); out.answer = [L(out.right)]; }
      else if (form === 'line') { out.accept = p.line.accept; out.value = (x) => /^\d\d:\d\d$/.test(x) && timeOf(x) === t; out.answer = [right]; }
      else { H.ok(p.frame === '[]:[]', 'measure_time24: 4 digits in 2 boxes'); out.answer = right.split(':'); }
      return out;
    }
    q = /^(?:Write|Which is the same as) (\d{2}:\d{2})(?: as a 12-hour time\.|\? Circle one\.)$/.exec(p.prompt);
    H.ok(!!q, 'measure_time24: reads the question');
    t = timeOf(q[1]);
    const h = Math.floor(t / 60), m = t % 60, h12 = h % 12 || 12, pm = h >= 12 ? 'p.m.' : 'a.m.', right = h12 + ':' + String(m).padStart(2, '0') + ' ' + pm;
    out = { score: [h % 12 === 0 ? 2 : h >= 12 ? 1 : 0, FORM[form]] };
    if (form === 'abc') { out.right = oneRight(H, p, (x) => x === right, 'measure_time24'); p.choices.items.forEach((x, i) => { if (i !== out.right) H.ok(timeOf(x) !== t, 'measure_time24: no wrong choice is the same time'); }); out.answer = [L(out.right)]; }
    else if (form === 'line') { out.accept = p.line.accept; out.value = (x) => timeOf(x) === t; out.answer = [right]; }
    else { H.ok(p.frame === '[]:[] ' + pm, 'measure_time24: the frame prints a.m. or p.m.'); out.answer = [String(h12), String(m).padStart(2, '0')]; }
    return out;
  },
  measure_perimeter(p, H) {
    const cls = (x) => (x <= 5 ? 0 : x <= 9 ? 1 : x <= 15 ? 2 : 3);
    const SIDES = { triangle: 3, square: 4, pentagon: 5, hexagon: 6, octagon: 8 };
    let m = /^A rectangle is (\d+) (\w+) long and (\d+) \2 wide\. Find the perimeter\.$/.exec(p.prompt);
    if (m) { H.ok(+m[1] > +m[3], 'measure_perimeter: longer than wide'); return { answer: [String(2 * (+m[1] + +m[3]))], score: [cls(+m[1])] }; }
    m = /^A rectangle has a perimeter of (\d+) (\w+)\. The length is (\d+) \2\. Find the width\.$/.exec(p.prompt);
    if (m) { const w = (+m[1] - 2 * +m[3]) / 2; H.ok(Number.isInteger(w) && w > 0 && w < +m[3], 'measure_perimeter: a whole width, less than the length'); return { answer: [String(w)], score: [cls(+m[3])] }; }
    m = /^A (?:regular )?(\w+) has (\d+) equal sides\. Each side is (\d+) (\w+)\. Find the perimeter\.$/.exec(p.prompt);
    if (m) { H.ok(SIDES[m[1]] === +m[2], 'measure_perimeter: the shape has that many sides'); return { answer: [String(+m[2] * +m[3])], score: [cls(+m[3])] }; }
    m = /^A (?:regular )?(\w+) has a perimeter of (\d+) (\w+)\. Find the length of 1 side\.$/.exec(p.prompt);
    H.ok(!!m && !!SIDES[m[1]], 'measure_perimeter: reads the question');
    const s = +m[2] / SIDES[m[1]]; H.ok(Number.isInteger(s), 'measure_perimeter: a whole side');
    return { answer: [String(s)], score: [cls(s)] };
  },
  measure_compare(p, H) {
    H.ok(/^(?:Compare\. )?Write <, > or =\.$/.test(p.prompt), 'measure_compare: the question');
    const sides = p.frame.split(' [] ');
    H.ok(sides.length === 2, 'measure_compare: two amounts and a box');
    const qd = sides.map((x) => /^QR (\d+) and (\d+) dh$/.exec(x));
    if (qd[0] && qd[1]) {
      const a = money(sides[0]), b = money(sides[1]), ra = +qd[0][1], rb = +qd[1][1], da = +qd[0][2], db = +qd[1][2];
      H.ok(da < 100 && db < 100, 'measure_compare: dirhams under 100');
      const trap = ra === rb && (da * 10 === db || db * 10 === da);
      return { answer: [a < b ? '<' : a > b ? '>' : '='], score: [ra !== rb ? 2 : trap ? 1 : 0] };
    }
    const am = sides.map((x) => /^([\d,]+) (\w+)$/.exec(x));
    H.ok(am[0] && am[1], 'measure_compare: reads the amounts');
    const ua = unitOf(am[0][2]), ub = unitOf(am[1][2]), x = num(am[0][1]), y = num(am[1][1]);
    // the singular and plural agree with the number
    H.ok(am.every((m) => (num(m[1]) === 1) === !/(s|feet)$/.test(m[2]) || /^(mm|cm|m|km|g|kg|mL|L)$/.test(m[2])), 'measure_compare: unit words agree with the numbers');
    if (ua === ub) return { answer: [x < y ? '<' : x > y ? '>' : '='], score: [Math.max(x, y) <= 10 ? 0 : 1] };
    const r = rel(ua, ub); H.ok(!!r, 'measure_compare: the units belong together');
    const A = ua === r.big ? x * r.f : x, B = ub === r.big ? y * r.f : y, bigN = ua === r.big ? x : y, smN = ua === r.big ? y : x;
    // s3: close amounts (within one big unit, not equal); s2: far apart
    const close = Math.abs(smN - bigN * r.f) > 0 && Math.abs(smN - bigN * r.f) < r.f;
    return { answer: [A < B ? '<' : A > B ? '>' : '='], score: [close ? 3 : 2] };
  },
  stats_mean(p, H) {
    let m = /^The mean of (\d+) numbers is (\d+)\. What is (?:the total of the \1 numbers|their total)\?$/.exec(p.prompt);
    if (m) return { answer: [String(+m[1] * +m[2])], score: [+m[1], band(+m[2])] };
    m = /^Find the mean of ([\d, ]+) and (\d+)\.$/.exec(p.prompt);
    H.ok(!!m, 'stats_mean: reads the numbers');
    const xs = m[1].split(', ').map(Number).concat(+m[2]), s = xs.reduce((a, b) => a + b, 0);
    H.ok(s % xs.length === 0, 'stats_mean: a whole-number mean');
    return { answer: [String(s / xs.length)], score: [xs.length, band(Math.max(...xs))] };
  }
};

// a line answer is not on the page (the shared runner checks the boxes and choices)
const leak = {};

// ---------------------------------------------------------- what to sweep
const params = {
  measure_convert: [
    { pairs: [['min', 's']], ask: 'convert' }, { pairs: [['s', 'min']], ask: 'convert' }, { pairs: [['h', 'min']], ask: 'find' }, { pairs: [['day', 'h']], ask: 'complete' },
    { pairs: [['week', 'day']], ask: 'complete', grades: ['G2', 'G3', 'G4'] }, { pairs: [['year', 'month']], ask: 'complete', grades: ['G3', 'G4'] }, { pairs: [['h', 'day']], ask: 'find', grades: ['G2', 'G3', 'G4'] },
    { pairs: [['h', 'min']], ask: 'howmany', grades: ['G1', 'G2'] }, { pairs: [['m', 'cm']], ask: 'convert', grades: ['G2', 'G3', 'G4', 'G5'] }, { pairs: [['cm', 'mm']], ask: 'bare', grades: ['G2', 'G4', 'G5'] },
    { pairs: [['kg', 'g']], ask: 'bare', grades: ['G4', 'G5'] }, { pairs: [['mm', 'm']], ask: 'convert', grades: ['G4', 'G5'] }, { pairs: [['L', 'mL']], ask: 'change', grades: ['G4', 'G5'] },
    { pairs: [['km', 'm'], ['m', 'km']], ask: 'bare', grades: ['G4', 'G5'] }, { pairs: [['kg', 'g'], ['L', 'mL'], ['g', 'kg']], ask: 'bare', grades: ['G5'] }, { pairs: [['m', 'cm']], fr: 'unit', ask: 'convert', grades: ['G4'] },
    { pairs: [['m', 'cm']], ask: 'arein', grades: ['G2'] }, { pairs: [['cm', 'mm']], ask: 'writehow', grades: ['G2'] }, { pairs: [['QR', 'dh']], ask: 'make', grades: ['G3'] },
    { pairs: [['QR', 'dh']], ask: 'none', grades: ['G3'] }, { pairs: [['inch', 'ft']], ask: 'units', grades: ['G5'] }, { pairs: [['ft', 'yd']], ask: 'units', grades: ['G5'] },
    { pairs: [['ft', 'inch']], ask: 'complete', grades: ['G2', 'G4'] }
  ],
  measure_join: [{ pair: ['min', 's'], ask: 'change' }, { pair: ['h', 'min'], ask: 'howmany', grades: ['G1', 'G2', 'G3'] }, { pair: ['QR', 'dh'], ask: 'convert', grades: ['G2', 'G3'] },
    { pair: ['QR', 'dh'], ask: 'tounit', grades: ['G2', 'G3'] }, { pair: ['kg', 'g'], and: false, grades: ['G4', 'G5'] }, { pair: ['L', 'mL'], and: false, grades: ['G4', 'G5'] },
    { pair: ['week', 'day'], ask: 'convert', grades: ['G3', 'G4'] }, { pair: ['m', 'cm'], grades: ['G2', 'G4'] }],
  measure_split: [{ pair: ['QR', 'dh'], ask: 'bare' }, { pair: ['week', 'day'], ask: 'howmany' }, { pair: ['min', 's'], ask: 'change' }, { pair: ['kg', 'g'], ask: 'write', and: false, grades: ['G4', 'G5'] },
    { pair: ['cm', 'mm'], ask: 'convert', grades: ['G2', 'G4'] }, { pair: ['m', 'cm'], ask: 'convert', and: false, grades: ['G4', 'G5'] }],
  measure_money: [{ op: '+' }, { op: '+', ask: 'short' }, { op: '−' }, { op: '−', ask: 'short' }, { op: 'change' }],
  measure_time24: [{ dir: 'to24' }, { dir: 'from24' }, { dir: 'to24', k: 'am', af: 'box' }, { dir: 'from24', k: 'twelve', af: 'box' }],
  measure_perimeter: [{ kind: 'rect' }, { kind: 'regular' }, { kind: 'side' }, { kind: 'width' }, { kind: 'rect', unit: 'm' }],
  measure_compare: [{ pair: ['m', 'cm'], grades: ['G1', 'G2', 'G3'] }, { pair: ['cm', 'cm'], grades: ['K', 'G1'] }, { pair: ['cm', 'mm'], grades: ['G2'] }, { pair: ['min', 's'], ask: 'compare', grades: ['G2', 'G3'] },
    { pair: ['week', 'day'], grades: ['G2', 'G3'] }, { pair: ['h', 'day'], ask: 'compare', grades: ['G2'] }, { pair: ['lb', 'oz'], ask: 'compare', grades: ['G5'] }, { pair: ['gal', 'pt'], ask: 'compare', grades: ['G5'] },
    { pair: ['ft', 'inch'], ask: 'compare', grades: ['G4', 'G5'] }, { pair: ['cup', 'cup'], grades: ['K'] }, { money: true, grades: ['G3'] }, { pair: ['kg', 'g'], grades: ['G4', 'G5'] }],
  stats_mean: [{ kind: 'mean' }, { kind: 'total' }, { kind: 'total', ask: 'their' }, { kind: 'mean', fr: 'bare' }]
};
const pages = [
  [[{ type: 'measure_convert', params: { grade: 'G3', pairs: [['min', 's']], ask: 'convert' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'measure_money', params: { grade: 'G2', op: '+' } }, { type: 'measure_split', params: { grade: 'G2', pair: ['QR', 'dh'] } }], { count: 8, layout: 'sections' }],
  [[{ type: 'measure_time24', params: { grade: 'G3', dir: 'from24' } }], { count: 6, level: 'mixed' }]
];

// ---------------------------------------------------------- strand checks the shared runner calls (extra)
function extra(H, RUNS) {
  const R = H.R;
  // Easier / Same / Harder of a ladder type keep the numbers' size and change only the answer form, one step each
  for (const [t, P] of [['measure_split', { grade: 'G2', pair: ['QR', 'dh'] }], ['measure_money', { grade: 'G3', op: '−' }], ['measure_time24', { grade: 'G3', dir: 'to24' }]]) {
    const list = R.tiers(t, P);
    for (let i = 0; i < list.length; i++) if (list[i].af === 'box') {
      const Q = Object.assign({}, P, { tier: i }), e = R.generate(t, Q, 'easier', 'v3'), h = R.generate(t, Q, 'harder', 'v3');
      H.ok(list[e.tier].af === 'abc' && list[h.tier].af === 'line' && e.tier === i - 1 && h.tier === i + 1, t + ': Easier is lettered choices, Harder a writing line');
    }
  }
  // the ladder (ladder.js core) keeps all three answer forms of the lesson's own kind
  const LD = require('../ladder.js');
  const c = LD.core('measure_time24', { grade: 'G3', dir: 'to24', k: 'pm', af: 'box', tier: 4 });
  H.ok(c.tiers.join() === '3,4,5' && c.at === 1, 'measure_time24: the ladder core is choices, boxes, line (' + c.tiers.join() + ')');
  void RUNS;
}

module.exports = { strand: 'measure', strandId: 'measurement', solve, params, pages, leak, extra, readers: { money, twoUnits, timeOf } };

if (require.main === module) {
  const cp = require('child_process'), path = require('path');
  const r = cp.spawnSync('node', [path.join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'measure'], { stdio: 'inherit' });
  process.exit(r.status);
}
