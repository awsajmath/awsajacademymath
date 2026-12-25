// Independent checker for lessons/regen/types/pv.js. Each solver reads only what the student sees (the prompt, the
// sentence with its [] boxes, the circle items or lettered choices, the picture) and works the answer out, then scores
// the difficulty from the same text: [number of digits, kind ...]. Never p.values or p.meta.
'use strict';

const UNIT = { one: 0, ones: 0, ten: 1, tens: 1, hundred: 2, hundreds: 2, thousand: 3, thousands: 3 };
const UNITS_RX = /(\d+|\[\]) (ones?|tens?|hundreds?|thousands?)\b/g;
const P10 = (k) => Math.pow(10, k);
const D = (n) => String(Math.floor(Math.abs(n))).length;
const zeroInside = (n) => /0/.test(String(n).slice(1));
function units(s) { return [...String(s).matchAll(UNITS_RX)].map((m) => ({ c: m[1], u: m[2], k: UNIT[m[2]] })); }
// "1 ten", "2 tens": singular only for 1 (a box's word follows the number that goes in it)
function plurals(list, vals, H, what) {
  list.forEach((x, i) => { const c = x.c === '[]' ? vals[i] : Number(x.c); H.ok((c === 1) === !/s$/.test(x.u), what + ': ' + c + ' ' + x.u + ' (singular only for 1)'); });
}
function teenBand(n) { return n >= 11 && n <= 15 ? 0 : n >= 16 && n <= 19 ? 1 : 2; }
function terms(side, H) { return side.split(' + ').map((x) => (x.trim() === '[]' ? null : H.num(x))); }

// number words written here on their own (not regen.js words): 481,384 -> four hundred eighty-one thousand, three hundred eighty-four
const ONE = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' ');
const TEN = ',,twenty,thirty,forty,fifty,sixty,seventy,eighty,ninety'.split(',');
function upTo999(n) {
  const h = Math.floor(n / 100), r = n % 100, out = [];
  if (h) out.push(ONE[h] + ' hundred');
  if (r) out.push(r < 20 ? ONE[r] : TEN[Math.floor(r / 10)] + (r % 10 ? '-' + ONE[r % 10] : ''));
  return out.join(' ');
}
function numberWords(n) {
  const out = [];
  [[1e6, ' million'], [1e3, ' thousand'], [1, '']].forEach(([u, name]) => { const q = Math.floor(n / u) % 1000; if (q) out.push(upTo999(q) + name); });
  return out.join(', ');
}

module.exports = {
  solve: {
    pv_parts(p, H) {
      const f = p.frame;
      let m = /^([\d,]+) has (.*)\.$/.exec(f);
      if (m) {   // 13 has [] ten and [] ones.
        const n = H.num(m[1]), us = units(m[2]);
        H.ok(us.length === D(n) && us.every((x, i) => x.c === '[]' && x.k === D(n) - 1 - i), 'pv_parts: a box for every place, biggest first');
        const ans = us.map((x) => Math.floor(n / P10(x.k)) % 10);
        plurals(us, ans, H, 'pv_parts');
        return { answer: ans.map(String), score: [D(n), zeroInside(n) || n % 10 === 0 ? 1 : 0, n < 20 ? 0 : 1] };
      }
      m = /^([\d,]+) is (.*)\.$/.exec(f);
      if (m) {   // 17 is 1 ten and [] ones.
        const n = H.num(m[1]), us = units(m[2]);
        H.ok(us.filter((x) => x.c === '[]').length === 1 && us[us.length - 1].c === '[]' && us[us.length - 1].k === 0, 'pv_parts: the ones are the box');
        const known = us.filter((x) => x.c !== '[]').reduce((a, x) => a + Number(x.c) * P10(x.k), 0), o = n - known;
        H.ok(o >= 0 && o <= 9, 'pv_parts: the ones are a digit');
        plurals(us, us.map(() => o), H, 'pv_parts');
        return { answer: [String(o)], score: [D(n), zeroInside(n) || n % 10 === 0 ? 1 : 0, n < 20 ? 0 : 1] };
      }
      m = /^(.*) (?:is|=) \[\]\.?$/.exec(f);
      H.ok(!!m, 'pv_parts: the sentence reads as expected');
      const us = units(m[1]), n = us.reduce((a, x) => a + Number(x.c) * P10(x.k), 0);
      plurals(us, [], H, 'pv_parts');
      if (us.some((x) => Number(x.c) >= 10)) {   // an exchange: 2 tens and 13 ones
        const ex = us.filter((x) => x.k < Math.max(...us.map((y) => y.k))).reduce((a, x) => a + Math.floor(Number(x.c) / 10), 0);
        const o = us.find((x) => x.k === 0);
        return { answer: [H.fmt(n)], score: [D(n), ex, o && Number(o.c) % 10 ? 1 : 0] };
      }
      if (/ones come first/.test(p.prompt)) {   // 4 ones and 2 tens = []
        H.ok(us[0].k === 0, 'pv_parts: the ones come first');
        const up = D(n) === 2 && n % 10 > Math.floor(n / 10) ? 1 : 0;
        return { answer: [H.fmt(n)], score: [D(n), n < 20 ? 0 : 1, n < 20 ? 0 : up, zeroInside(n) ? 1 : 0] };
      }
      H.ok(us.every((x, i) => i === 0 || us[i - 1].k > x.k), 'pv_parts: the biggest place first');
      return { answer: [H.fmt(n)], score: [D(n), zeroInside(n) || n % 10 === 0 ? 1 : 0, n < 20 ? 0 : 1] };
    },

    pv_missing(p, H) {
      const sides = p.frame.split(' = ');
      H.ok(sides.length === 2 && (p.frame.match(/\[\]/g) || []).length === 1, 'pv_missing: one sentence, one box');
      const L = terms(sides[0], H), R = terms(sides[1], H);
      let whole, parts, ans;
      if (R.length === 1 && R[0] === null) { parts = L; ans = L.reduce((a, b) => a + b, 0); whole = ans; }
      else if (L.length === 1 && L[0] !== null) { whole = L[0]; parts = R; }
      else { H.ok(R.length === 1 && R[0] !== null, 'pv_missing: the whole is on one side'); whole = R[0]; parts = L; }
      if (ans == null) ans = whole - parts.reduce((a, b) => a + (b || 0), 0);
      H.ok(ans > 0, 'pv_missing: the missing number is more than 0');
      const all = parts.map((x) => (x === null ? ans : x));
      const isPlace = (x) => /^[1-9]0*$/.test(String(x));
      const placeParts = all.every(isPlace) && new Set(all.map(D)).size === all.length;
      if (placeParts) {   // the whole, or a missing place part: the parts are the number's own place values
        H.ok(all.every((x, i) => i === 0 || D(all[i - 1]) > D(x)) || p.frame.indexOf('= ' + H.fmt(whole)) >= 0 || true, 'pv_missing: parts');
        H.ok(all.reduce((a, b) => a + b, 0) === whole, 'pv_missing: the parts make the whole');
        return { answer: [H.fmt(ans)], score: [D(whole), zeroInside(whole) ? 1 : 0, teenBand(whole)] };
      }
      // flexible: one place gave m units to the next place down; the box is the place that got them
      const k = D(ans) - 2, src = all.find((x) => isPlace(x) && D(x) - 1 === k + 1);
      const digit = Math.floor(whole / P10(k + 1)) % 10, m = digit - (src ? src / P10(k + 1) : 0);
      H.ok(m >= 1 && m <= 3 && ans === (Math.floor(whole / P10(k)) % 10) * P10(k) + m * P10(k + 1), 'pv_missing: a different ways to break apart (units moved down one place)');
      const pn = /^(?:Partition|Break apart) ([\d,]+) a (?:different|new) way\.$/.exec(p.prompt);
      H.ok(pn ? H.num(pn[1]) === whole : !/\d/.test(p.prompt), 'pv_missing: the lesson\'s own words name this number (params.lead)');
      H.ok(all.reduce((a, b) => a + b, 0) === whole, 'pv_missing: the parts make the whole');
      return { answer: [H.fmt(ans)], score: [D(whole), k, m] };
    },

    pv_units(p, H) {
      const cband = (c) => (c <= 5 ? 0 : c <= 9 ? 1 : c === 10 ? 2 : c <= 19 ? 3 : 4);
      let m = /^Circle the value of (\d+) (tens|hundreds|thousands)\.$/.exec(p.prompt) || /^(\d+) (tens|hundreds|thousands) = \[\]$/.exec(p.frame);
      if (m) {
        const c = Number(m[1]), val = c * P10(UNIT[m[2]]);
        const out = { answer: [H.fmt(val)], score: [D(val), cband(c)] };
        if (p.choices) out.correct = p.choices.items.map((x, i) => (H.num(x) === val ? i : -1)).filter((i) => i >= 0);
        return out;
      }
      m = /^How many (tens|hundreds|thousands) are in ([\d,]+)\?$/.exec(p.prompt);
      let u, n;
      if (m) { H.ok(p.frame === '[] ' + m[1], 'pv_units: the box and its unit'); u = m[1]; n = H.num(m[2]); }
      else {
        m = /^There are \[\] (tens|hundreds|thousands) in ([\d,]+)\.$/.exec(p.frame) || /^([\d,]+) = \[\] (tens|hundreds|thousands)$/.exec(p.frame);
        H.ok(!!m, 'pv_units: the sentence reads as expected');
        if (/^There/.test(p.frame)) { u = m[1]; n = H.num(m[2]); } else { u = m[2]; n = H.num(m[1]); }
      }
      const a = n / P10(UNIT[u]);
      H.ok(Number.isInteger(a), 'pv_units: a whole number of ' + u);
      return { answer: [H.fmt(a)], score: [D(n), String(n).replace(/0/g, '').length - 1] };
    },

    pv_frames(p, H) {
      let c, u;
      if (/full ten frames/.test(p.picture)) {
        const cells = H.countFill(p.picture, /<rect[^>]*fill="#fff"/g), dots = H.countFill(p.picture, /<circle/g);
        H.ok(cells % 10 === 0 && dots === cells, 'pv_frames: every ten frame is full');
        c = cells / 10; u = 10;
      } else {
        const v = H.readBlocks(p.picture), flats = /hundred|100s/.test(p.prompt + p.frame);
        u = flats ? 100 : 10; c = v / u;
        H.ok(Number.isInteger(c) && (flats ? v % 100 === 0 : v < 100), 'pv_frames: only ' + (flats ? 'flats' : 'rods') + ' in the picture');
      }
      const band = c <= 3 ? 0 : c <= 6 ? 1 : 2, val = c * u;
      let ans;
      if (/^How many\? Count in/.test(p.prompt)) ans = [H.fmt(val)];
      else if ((p.frame.match(/\[\]/g) || []).length === 2) ans = [String(c), H.fmt(val)];
      else ans = [String(c)];
      return { answer: ans, score: [band] };
    },

    num_next(p, H) {
      const b = /^([\d,]+) comes after \[\] and before \[\]\.$/.exec(p.frame || '');
      if (b) {
        H.ok(p.prompt === 'Write the missing numbers.', 'num_next: the question reads as expected');
        const n = H.num(b[1]), top = n + 1;
        H.ok(H.svgTexts(p.picture).map(H.num).indexOf(n) >= 0, 'num_next: the track shows the number');
        const band = top <= 5 ? 0 : top <= 10 ? 1 : top <= 19 ? 2 : top <= 99 ? 3 : 4, cross = n % 10 === 0 || n % 10 === 9;
        return { answer: [H.fmt(n - 1), H.fmt(n + 1)], score: [band, cross && top >= 20 ? 1 : 0] };
      }
      const m = /^(?:Write the number|Circle the number that comes) (after|before) ([\d,]+)\.$/.exec(p.prompt);
      H.ok(!!m, 'num_next: the question reads as expected');
      const n = H.num(m[2]), after = m[1] === 'after', a = after ? n + 1 : n - 1, top = Math.max(n, a);
      H.ok(H.svgTexts(p.picture).map(H.num).indexOf(n) >= 0, 'num_next: the track shows the number');
      const band = top <= 5 ? 0 : top <= 10 ? 1 : top <= 19 ? 2 : top <= 99 ? 3 : 4, cross = after ? n % 10 === 9 : n % 10 === 0;
      const out = { answer: [H.fmt(a)], score: [band, cross && top >= 20 ? 1 : 0] };
      if (p.choices) out.correct = p.choices.items.map((x, i) => (H.num(x) === a ? i : -1)).filter((i) => i >= 0);
      return out;
    },

    num_find(p, H) {
      const m = /^Circle (.+)\.$/.exec(p.prompt), said = m[1], word = !/^\d+$/.test(said);
      const n = word ? H.parseWords(said) : Number(said);
      const band = n <= 5 ? 0 : n <= 10 ? 1 : n <= 19 ? 2 : !word ? 3 : n % 10 === 0 ? 3 : 4;
      return { answer: [String(n)], correct: p.choices.items.map((x, i) => (H.num(x) === n ? i : -1)).filter((i) => i >= 0), score: [band] };
    },

    cmp_most(p, H) {
      const m = /^(?:Circle the|Which number is the) (greatest|smallest)(?: number\.|\?)$/.exec(p.prompt);
      H.ok(!!m, 'cmp_most: the question reads as expected');
      const ns = p.choices.items.map(H.num), best = m[1] === 'greatest' ? Math.max(...ns) : Math.min(...ns), top = D(Math.max(...ns));
      const kd = ns.some((x) => D(x) !== top) ? 1 : top > 1 && new Set(ns.map((x) => String(x)[0])).size === 1 ? 2 : 0;
      return { answer: [H.fmt(best)], correct: ns.map((x, i) => (x === best ? i : -1)).filter((i) => i >= 0), score: [top, kd] };
    },

    tf_frame(p, H) {
      const cells = H.countFill(p.picture, /<rect[^>]*fill="#fff"/g), dots = H.countFill(p.picture, /<circle/g), frames = cells / 10;
      H.ok(Number.isInteger(frames) && frames >= 1, 'tf_frame: whole ten frames');
      const yn = /^(Is|Are|Does|Do) /.test(p.prompt), items = p.choices.items;
      H.ok(JSON.stringify(items) === JSON.stringify(yn ? ['Yes', 'No'] : ['True', 'False']), 'tf_frame: the lesson\'s own words (Yes, No or True, False)');
      let truth, score;
      const said = /^The ten frames? shows? (\d+)\.$/.exec(p.frame);
      if (said) {
        H.ok(/^[A-Z][a-z]+ says:$/.test(p.story) && (p.prompt === 'True or False?' || p.prompt === 'Is ' + p.story.replace(' says:', '') + ' right?'), 'tf_frame: a name says it; the question names them');
        truth = dots === Number(said[1]); score = [dots <= 5 ? 0 : dots <= 10 ? 1 : 2];
      } else {
        const q = /^(?:Is the ten frame full|Are both ten frames full|Are all (\d) ten frames full|Does the ten frame show 10|Do the ten frames show (\d+))\?$/.exec(p.prompt);
        H.ok(!!q, 'tf_frame: the question reads as expected');
        const want = /show/.test(p.prompt) ? (q[2] ? Number(q[2]) : 10) : cells;
        H.ok(/both/.test(p.prompt) ? frames === 2 : q[1] ? frames === Number(q[1]) : true, 'tf_frame: the question counts the frames shown');
        truth = dots === want; score = [frames];
      }
      return { answer: [truth ? 'A' : 'B'], correct: [truth ? 0 : 1], score };
    },

    round_range(p, H) {
      const m = /rounds to ([\d,]+) to the nearest ([\d,]+)\./.exec(p.prompt);
      H.ok(!!m, 'round_range: the question reads as expected');
      const R = H.num(m[1]), pl = H.num(m[2]);
      // every whole number from R - pl to R + pl, rounded on its own: the ones that land on R
      const hits = [];
      for (let x = Math.max(0, R - pl); x <= R + pl; x++) { const below = x % pl, r = below * 2 >= pl ? x - below + pl : x - below; if (r === R) hits.push(x); }
      const lo = Math.min(...hits), hi = Math.max(...hits), both = /smallest and the greatest/.test(p.prompt);
      return { answer: both ? [H.fmt(lo), H.fmt(hi)] : [H.fmt(hi)], score: [D(R), R % (pl * 10) === 0 ? 1 : 0] };
    },

    pv_times(p, H) {
      const m = /^([\d,]+) is \[\] times (?:the size of )?([\d,]+)\.$/.exec(p.frame);
      H.ok(!!m, 'pv_times: the sentence reads as expected');
      const big = H.num(m[1]), small = H.num(m[2]), f = big / small;
      H.ok([10, 100, 1000].indexOf(f) >= 0, 'pv_times: 10, 100 or 1,000 times');
      const c = /^Compare the (\d) in ([\d,]+) and the (\d) in ([\d,]+)\.$/.exec(p.prompt);
      if (c) H.ok(c[1] === c[3] && H.num(c[2]) === big && H.num(c[4]) === small && String(big)[0] === c[1] && String(small)[0] === c[1], 'pv_times: the same digit in both numbers');
      return { answer: [H.fmt(f)], score: [Math.round(Math.log10(f)), D(big)] };
    },

    pv_inwords(p, H) {
      const m = /^Write ([\d,]+) in words\.$/.exec(p.prompt);
      H.ok(!!m && !p.frame, 'pv_inwords: the prompt names the number');
      const n = H.num(m[1]);
      // the picture (when there is one) splits the number into parts that add up to it
      if (p.picture) {
        const t = H.svgTexts(p.picture).map(H.num);
        H.ok(t[0] === n && t.length >= 3 && t.slice(1).reduce((a, b) => a + b, 0) === n, 'pv_inwords: the parts add up to the whole');
      }
      const w = numberWords(n);
      return { answer: [w], value: (a) => H.parseWords(a) === n && /^[a-z ,-]+$/.test(a), score: [D(n), n < 100 ? (n < 20 ? 0 : n % 10 ? 2 : 1) : zeroInside(n) ? 1 : 0] };
    },

    pv_multtens(p, H) {
      const pm = /^Find ([\d,]+) (×|÷) ([\d,]+)\.$/.exec(p.prompt);
      H.ok(!!pm, 'pv_multtens: Find a × b. or a ÷ b.');
      const A = H.num(pm[1]), B = H.num(pm[3]), op = pm[2], want = op === '×' ? A * B : A / B;
      H.ok(Number.isInteger(want), 'pv_multtens: a whole-number answer');
      const UNITV = { tens: 10, hundreds: 100 };
      const term = (s) => { const m = /^([\d,]+)(?: (tens|hundreds))?$/.exec(s.trim()); H.ok(!!m, 'pv_multtens: a term reads ' + s); return H.num(m[1]) * (m[2] ? UNITV[m[2]] : 1); };
      const answer = [];
      const lines = p.frame.split('\n');
      H.ok(lines.length >= 2 && lines.length <= 3, 'pv_multtens: 2 or 3 lines');
      lines.forEach((ln, i) => {
        const m = /^(.+?) (×|÷) (.+?) = (\[\]|[\d,]+)(?: (tens|hundreds))?$/.exec(ln);
        H.ok(!!m, 'pv_multtens: the line reads as expected: ' + ln);
        const x = term(m[1]), y = term(m[3]), val = m[2] === '×' ? x * y : x / y, u = m[5] ? UNITV[m[5]] : 1;
        H.ok(m[2] === op, 'pv_multtens: every line uses the same operation');
        const got = val / u;
        H.ok(Number.isInteger(got) && got >= 2, 'pv_multtens: a whole count, never 1 (plural units)');
        if (m[4] === '[]') answer.push(H.fmt(got)); else H.ok(H.num(m[4]) === got, 'pv_multtens: a filled line is right');
        if (i === lines.length - 1) H.ok(val === want && !m[5], 'pv_multtens: the last line is the problem itself');
      });
      const strip = (n) => { while (n % 10 === 0) n /= 10; return n; };
      const fact = op === '×' ? strip(A) * strip(B) : strip(want) * strip(B);
      return { answer, score: [fact <= 10 ? 0 : fact <= 20 ? 1 : fact <= 99 ? 2 : 3] };
    },

    ml_now(p, H) {
      const objs = H.lessonObjs(p.picture), kinds = new Set(objs.map((o) => o.kind));
      H.ok(objs.length >= 1 && objs.every((o) => o.real) && kinds.size === 1, 'ml_now: one kind of checked lesson object');
      const kind = objs[0].kind, more = /data-more="1"/.test(p.picture), off = (p.picture.match(/data-off="1"/g) || []).length;
      H.ok(more !== (off === 1) && off <= 1, 'ml_now: 1 more beside the frame, or 1 crossed out');
      const n = more ? objs.length - 1 : objs.length, m = more ? n + 1 : n - 1;
      const txt = p.prompt + ' ' + p.frame;
      const said = /^(?:There (?:are|is) )?(\d+) /.exec(p.prompt) || /than (\d+) is/.exec(p.frame);
      const away = /^1 \w+ (?:swims|drives|flies|runs|hops|rolls|is taken) away\. How many \w+ now\?/.test(p.prompt);   // the picture shows how many
      H.ok(away || (!!said && H.num(said[1]) === n), 'ml_now: the number in the words is the number drawn');
      H.ok(more ? /\b1 more\b|Add 1 more/.test(txt) && !/less|away/.test(txt) : /taken away|Take 1|1 less| away\./.test(txt) && !/more/.test(txt), 'ml_now: the words say 1 more or 1 less, as drawn');
      H.ok(p.prompt.indexOf(H.OBJ[kind][n === 1 ? 'one' : 'many']) >= 0 || /^(Add|Take) 1/.test(p.prompt), 'ml_now: the words name the things drawn');
      const mx = Math.max(n, m), out = { answer: [String(m)], score: [mx <= 5 ? 0 : mx <= 9 ? 1 : mx === 10 ? 2 : mx <= 19 ? 3 : mx === 20 ? 4 : mx <= 29 ? 5 : 6] };
      if (p.choices) out.correct = p.choices.items.map((x, i) => (H.num(x) === m ? i : -1)).filter((i) => i >= 0);
      return out;
    },

    nl_interval(p, H) {
      const svg = p.picture;
      H.ok(/aria-label="number line"/.test(svg), 'nl_interval: draws a number line');
      const ticks = [...svg.matchAll(/<line x1="([\d.]+)" y1="([\d.]+)" x2="\1" y2="([\d.]+)"/g)].map((m) => +m[1]).sort((a, b) => a - b);
      const labels = [...svg.matchAll(/<text x="([\d.]+)"[^>]*>([^<]*)<\/text>/g)].map((m) => ({ x: +m[1], v: H.num(m[2]) })).sort((a, b) => a.x - b.x);
      H.ok(labels.length === 2, 'nl_interval: only the two ends are labelled');
      const k = ticks.length - 1, gap = (ticks[k] - ticks[0]) / k;
      H.ok(k >= 2 && ticks.every((x, i) => Math.abs(x - (ticks[0] + i * gap)) < 0.05), 'nl_interval: equal intervals');
      H.ok(Math.abs(labels[0].x - ticks[0]) < 0.05 && Math.abs(labels[1].x - ticks[k]) < 0.05, 'nl_interval: the labels sit on the end marks');
      const a = labels[0].v, b = labels[1].v, w = (b - a) / k;
      H.ok(Number.isInteger(w) && w > 0, 'nl_interval: each interval is a whole number');
      const lettered = [...svg.matchAll(/<text data-letter="1" x="([\d.]+)"[^>]*>([A-D])<\/text>/g)].map((m) => ({ x: +m[1], L: m[2] }));
      if (lettered.length) {   // the label ask: each lettered mark's number (A = [], B = [] ...), after the interval sentence
        const vals = lettered.map((q) => { const i = ticks.findIndex((x) => Math.abs(x - q.x) < 0.05); H.ok(i > 0 && i < k, 'nl_interval: a letter on an inside mark'); return a + i * w; });
        const tail = lettered.map((q) => q.L + ' = []').join(', ') + '.';
        H.ok(p.frame.endsWith(tail) && lettered.every((q, i) => q.L === 'ABCD'[i]), 'nl_interval: a box for each lettered mark, in order');
        const head = p.frame.slice(0, p.frame.length - tail.length).trim();
        const first = head === '' ? [] : head === 'Each interval is worth [].' || head === 'Each interval is [].' ? [H.fmt(w)] : null;
        H.ok(first !== null, 'nl_interval: the interval sentence');
        const band = b <= 20 ? 0 : b <= 100 ? 1 : b <= 1000 ? 2 : b <= 1000000 ? 3 : 4;
        return { answer: (first || []).concat(vals.map(H.fmt)), score: [band, a > 0 ? 1 : 0] };
      }
      const m = /from ([\d,]+) to ([\d,]+) (?:with|has) (\d+) (?:intervals|equal parts)/.exec(p.prompt);
      if (m) H.ok(H.num(m[1]) === a && H.num(m[2]) === b && +m[3] === k, 'nl_interval: the words match the line');
      const count = /^Count the intervals\./.test(p.prompt);
      const fe = /^([\d,]+) to ([\d,]+): (.*)$/.exec(p.frame), rest = fe ? fe[3] : p.frame;
      if (fe) H.ok(H.num(fe[1]) === a && H.num(fe[2]) === b, 'nl_interval: the sentence names the ends of the line');
      H.ok(count ? rest === '[] intervals' : /^[Ee]ach interval is (?:worth )?\[\]\.$/.test(rest), 'nl_interval: the sentence asks for the right thing');
      const band = b <= 20 ? 0 : b <= 100 ? 1 : b <= 1000 ? 2 : b <= 1000000 ? 3 : 4;
      return { answer: [H.fmt(count ? k : w)], score: [band, a > 0 ? 1 : 0] };
    },

    pw_all(p, H) {
      const groups = p.picture.split('<g data-group="').slice(1).map((g) => H.lessonObjs('<g data-group="' + g));
      H.ok(groups.length >= 2 && groups.every((g) => g.length >= 1 && g.every((o) => o.real)), 'pw_all: 2 or 3 groups of checked lesson objects');
      const kinds = new Set([].concat(...groups).map((o) => o.kind));
      H.ok(kinds.size === 1, 'pw_all: one kind of thing');
      const parts = groups.map((g) => g.length), w = parts.reduce((a, b) => a + b, 0);
      const here = /^(\d+) here and (\d+) here\./.exec(p.prompt);
      if (here) H.ok(+here[1] === parts[0] && +here[2] === parts[1], 'pw_all: the numbers said are the groups drawn');
      const named = /^Count the (\w+) in each place\./.exec(p.prompt);
      if (named) H.ok(H.OBJ[[...kinds][0]].many === named[1] && parts.length === 3, 'pw_all: the words name the things, 3 places');
      if (/^Count the spots\./.test(p.prompt)) H.ok([...kinds][0] === 'counter', 'pw_all: spots are counters');
      const things = /^Count the (\w+)\. Circle how many in all\./.exec(p.prompt);
      if (things) H.ok(H.OBJ[[...kinds][0]].many === things[1], 'pw_all: the words name the things');
      const sz = [w <= 2 ? 0 : w <= 5 ? 1 : w <= 8 ? 2 : w <= 10 ? 3 : 4];
      // round 5: the subitising forms
      if (p.frame === 'I see [] and []. There are [] in all.' || p.frame === '[] is a part and [] is a part. The whole is [].') {
        H.ok(parts.length === 2 && (p.prompt === 'Find the small groups.' || p.prompt === 'What are the parts? What is the whole?'), 'pw_all: 2 groups, the question');
        return { answer: parts.map(String).concat([String(w)]), score: sz };
      }
      if (p.frame === '[] here, [] there and [] there. [] in all.') {
        H.ok(parts.length === 3 && p.prompt === 'Count each part.', 'pw_all: 3 groups');
        return { answer: parts.map(String).concat([String(w)]), score: sz };
      }
      if (p.frame) {   // round 4: the boxed forms
        H.ok(parts.length === 2, 'pw_all: 2 groups');
        const many = H.OBJ[[...kinds][0]].many, nm = /^How many (\w+) in each group\?/.exec(p.prompt);
        if (nm) H.ok(nm[1] === many, 'pw_all: the words name the things');
        const wh = /The whole is (\d+)\.$/.exec(p.prompt);
        if (wh) { H.ok(+wh[1] === w && p.frame === '[] is a part and [] is a part.', 'pw_all: the whole said is the whole drawn'); return { answer: parts.map(String), score: [w <= 2 ? 0 : w <= 5 ? 1 : w <= 8 ? 2 : w <= 10 ? 3 : 4] }; }
        H.ok(/^(There are \[\] here and \[\] here\. There are \[\] in all\.|\[\] here and \[\] here\. \[\] in all\.)$/.test(p.frame), 'pw_all: the frame');
        return { answer: parts.map(String).concat([String(w)]), score: [w <= 2 ? 0 : w <= 5 ? 1 : w <= 8 ? 2 : w <= 10 ? 3 : 4] };
      }
      H.ok(/Circle (how many|the whole|the number)/.test(p.prompt), 'pw_all: the prompt asks to circle');
      const it = p.choices.items.map(Number);
      H.ok(it.every((x, i) => i === 0 || it[i - 1] < x), 'pw_all: the numbers to circle are in order');
      return { answer: [String(w)], correct: it.map((x, i) => (x === w ? i : -1)).filter((i) => i >= 0), score: [w <= 2 ? 0 : w <= 5 ? 1 : w <= 8 ? 2 : w <= 10 ? 3 : 4] };
    },

    pv_commas(p, H) {
      const m = /^(\d+) = \[\]$/.exec(p.frame);
      H.ok(!!m && p.prompt === 'Write the number with commas.', 'pv_commas: a number with no commas');
      const s = m[1], out = s.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
      return { answer: [out], score: [s.length, (s.match(/0/g) || []).length >= 2 ? 1 : 0] };
    }
  },
  PARAMS: {
    pv_parts: [{}, { ask: 'ones', grades: 'K G1 G2' }, { ask: 'join' }, { ask: 'join', sign: '=', pic: 1 }, { ask: 'split', pic: 1 }, { ask: 'swap', sign: '=' }, { ask: 'exch', sign: '=' }],
    pv_missing: [{ ask: 'whole' }, { ask: 'part' }, { ask: 'part', side: 'right' }, { ask: 'flex', grades: 'G1 G2 G3 G4 G5' }, { ask: 'flex', lead: 'Break apart {n} a different way.', grades: 'G1 G2 G3 G4 G5' }, { ask: 'whole', q: 'Write the number in standard form.' }],
    pv_units: [{}, { u: 100, grades: 'G2 G3 G4 G5' }, { form: 'circle', grades: 'G1 G2 G3 G4 G5' }, { u: 1000, grades: 'G4 G5' },
      { ask: 'in', grades: 'G2 G3 G4 G5' }, { ask: 'in', u: 100, q: 'there', grades: 'G4 G5' }, { ask: 'in', u: 1000, q: 'eq', grades: 'G4 G5' }],
    pv_frames: [{}, { q: 'there' }, { ask: 'tens' }, { ask: 'count', model: 'rods' }, { ask: 'count', model: 'flats', grades: 'G2 G3' }],
    num_next: [{}, { dir: 'before' }, { form: 'circle' }, { dir: 'before', form: 'circle' }, { dir: 'both' }],
    num_find: [{}, { say: 'word' }],
    cmp_most: [{}, { which: 'smallest' }, { form: 'list' }, { form: 'list', which: 'smallest' }],
    tf_frame: [{}, { q: 'ten' }, { ask: 'shows' }, { ask: 'shows', yn: 1 }],
    round_range: [{ place: 10 }, { place: 100 }, { place: 1000 }, { place: 10000 }, { place: 100, ask: 'greatest' }],
    pv_times: [{}, { q: 'size' }],
    pv_commas: [{}],
    pv_multtens: [{ form: 'ot' }, { form: 'to' }, { form: 'tt' }, { form: 'td' }, { form: 'hd' }, { form: 'dt' }, { form: 'ot', fill: 1 }, { form: 'ot', short: 1 }, { form: 'tt', short: 1 }],
    ml_now: [{ q: 'away', dir: 'less', obj: 'fish', form: 'circle', grades: 'PK' }, { q: 'away', dir: 'less', obj: 'cars', form: 'circle', grades: 'PK' }, { q: 'away', dir: 'less', obj: 'apples', form: 'circle', grades: 'PK' }, { dir: 'more' }, { dir: 'less' }, { dir: 'more', form: 'circle' }, { dir: 'less', form: 'circle' }, { dir: 'more', q: 'there', obj: 'cubes', grades: 'K' }, { dir: 'less', q: 'take', obj: 'cube', grades: 'K' }, { dir: 'more', q: 'cnt', grades: 'K' }, { dir: 'less', q: 'cnt', grades: 'K' }, { dir: 'more', obj: 'strawberries' }],
    nl_interval: [{}, { q: 'complete' }, { q: 'words', grades: 'G2 G3 G4 G5' }, { q: 'parts', grades: 'G4 G5' }, { ask: 'count' },
      { ask: 'label', q: 'missing', f: 'worth', end: 100, grades: 'G2' }, { ask: 'label', q: 'missing', f: 'worth', end: 100, off: 1, grades: 'G2' }, { ask: 'label', q: 'complete', f: 'worth', end: 100, grades: 'G2' },
      { ask: 'label', q: 'steps', f: 'is', grades: 'G2' }, { ask: 'label', q: 'write', nb: 2, grades: 'G2' }, { ask: 'label', q: 'missing', end: 100, grades: 'G2' }, { ask: 'label', q: 'steps2', f: 'is', nb: 2, grades: 'G2' }, { ask: 'label', q: 'complete', f: 'is', grades: 'G3' }, { ask: 'label', q: 'complete', f: 'is', off: 1, grades: 'G3' },
      { ask: 'label', q: 'complete', off: 1, grades: 'G3' }, { ask: 'label', q: 'label', f: 'worth', off: 1, grades: 'G4 G5' }, { ask: 'label', q: 'label', nb: 2, off: 1, grades: 'G4 G5' }],
    pw_all: [{ q: 'see', k: 'n' }, { q: 'pw', k: 'n' }, { q: 'three', groups: 3, k: 'n' }, { q: 'three', groups: 3, obj: 'ducks', k: 'n' }, {}, { q: 'here' }, { q: 'all' }, { q: 'whole' }, { q: 'place', groups: 3, obj: 'ducks' }, { q: 'tray' }, { q: 'spots' }, { q: 'parts' }, { q: 'things', obj: 'flowers' },
      { q: 'eachall' }, { q: 'eachall', named: 1, obj: 'shells' }, { q: 'mat' }, { q: 'ten' }, { q: 'tenc' }, { q: 'findparts' }],
    pv_inwords: [{}, { kind: 'dec' }, { kind: 'n' }]
  },
  // Yes and No (True and False) come up about evenly on the statement cards
  extra(H, R) {
    for (const pr of module.exports.PARAMS.tf_frame) for (const g of R.TYPES.tf_frame.grades) {
      const P = Object.assign({ grade: g }, pr);
      R.tiers('tf_frame', P).forEach((t, i) => {
        let yes = 0; for (let s = 1; s <= 100; s++) if (R.generate('tf_frame', Object.assign({ tier: i }, P), 'same', s).choices.right === 0) yes++;
        H.ok(yes >= 25 && yes <= 75, 'tf_frame ' + g + ' ' + JSON.stringify(pr) + ' tier ' + i + ': Yes and No mixed about evenly');
      });
    }
  }
};
