// Independent solvers for lessons/regen/types/pk3.js. Each works the answer out from the prompt, the frame and the
// picture only: it reads the line's labels and marks, then the key picture's arrows, and checks each arrow sits at its
// number.
'use strict';

const WORDS = { zero: 0, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, eleven: 11, twelve: 12,
  thirteen: 13, fourteen: 14, fifteen: 15, sixteen: 16, seventeen: 17, eighteen: 18, nineteen: 19, twenty: 20, thirty: 30, forty: 40,
  fifty: 50, sixty: 60, seventy: 70, eighty: 80, ninety: 90 };
// the numbers in a prompt, in order: digits (1,000 style) or words to 99 (sixty-one)
function promptNums(s) {
  const out = [], re = /\d{1,3}(?:,\d{3})+|\d+|[a-z]+(?:-[a-z]+)?/g;
  let m;
  while ((m = re.exec(s))) {
    const w = m[0];
    if (/^\d/.test(w)) { out.push(+w.replace(/,/g, '')); continue; }
    const bits = w.split('-');
    if (bits.every((b) => b in WORDS)) out.push(bits.reduce((a, b) => a + WORDS[b], 0));
  }
  return out;
}
function readLine(svg) {
  const ticks = [...svg.matchAll(/<line data-tick="1" x1="([\d.]+)"/g)].map((m) => +m[1]);
  const labs = [...svg.matchAll(/<text data-lab="1" x="([\d.]+)"[^>]*>([^<]*)<\/text>/g)].map((m) => ({ x: +m[1], v: +m[2].replace(/,/g, '') }));
  return { ticks, labs };
}
// the ladder of line kinds, by what the picture shows (span, mark step, labels, start), for the scores
function rank(lo, span, t, nlab) {
  if (span === 10 && t === 5) return lo === 0 ? 0 : lo === 10 ? 1 : 3;
  if (span === 10 && t === 1) return lo < 10 ? 2 : 5;
  if (span === 100 && t === 10 && lo === 0) return nlab === 2 ? 4 : nlab === 11 ? 6 : 7;
  if (span === 50) return 8;
  if (span === 1000) return nlab === 2 ? 9 : 11;
  if (span === 100 && t === 10) return 10;
  if (span === 100 && t === 25) return 12;
  if (span === 1000000 && lo === 0) return 13;
  if (span === 10000000) return 14;
  return 15;
}

module.exports = {
  solve: {
    nl_draw(p, H) {
      const { ticks, labs } = readLine(p.picture);
      H.ok(labs.length >= 2 && ticks.length >= 3, 'nl_draw: a line with marks and labels');
      const a = labs[0], b = labs[labs.length - 1], per = (b.v - a.v) / (b.x - a.x), val = (x) => a.v + (x - a.x) * per;
      labs.forEach((l) => H.ok(Math.abs(val(l.x) - l.v) < 1e-6 * Math.max(1, b.v), 'nl_draw: the labels are evenly spaced'));
      const tv = ticks.map(val), t = Math.round(tv[1] - tv[0]);
      H.ok(tv.every((v, i) => Math.abs(v - (tv[0] + i * t)) < 1e-6 * Math.max(1, b.v)), 'nl_draw: equal marks');
      const lo = a.v, hi = b.v;
      H.ok(Math.round(tv[0]) === lo && Math.round(tv[tv.length - 1]) === hi, 'nl_draw: the ends are labelled');
      const nums = promptNums(p.prompt);
      H.ok(nums.length >= 1 && nums.length <= 3 && nums.every((v) => v > lo && v < hi), 'nl_draw: 1 to 3 numbers on the line');
      // the key picture's arrows point at the numbers asked
      const kp = p.meta.keyPicture, arrows = [...kp.matchAll(/<g data-arrow="1"><line x1="([\d.]+)"/g)].map((m) => val(+m[1]));
      H.ok(arrows.length === nums.length && nums.every((v, i) => Math.abs(arrows[i] - v) < 0.002 * (hi - lo)), 'nl_draw: the key arrows sit at the numbers');
      H.ok(!/data-arrow/.test(p.picture), 'nl_draw: the student line has no arrows');
      const onMark = (v) => Math.abs((v - lo) / t - Math.round((v - lo) / t)) < 1e-9;
      if (/^Draw (?:an arrow|arrows) to show (?!where .* go\.)/.test(p.prompt)) H.ok(nums.every(onMark), 'nl_draw: "show" numbers sit on marks');
      if (/estimate|Estimate/.test(p.prompt)) H.ok(nums.every((v) => !labs.some((l) => l.v === v)), 'nl_draw: estimate numbers are not labels');
      const score = [rank(lo, hi - lo, t, labs.length)];
      if (p.frame) {
        let ans;
        if (/is between \[\] and \[\]\.$/.test(p.frame)) { const f = Math.floor(nums[0] / 10) * 10; ans = [H.fmt(f), H.fmt(f + 10)]; }
        else if (/^Halfway is \[\]\.$/.test(p.frame)) ans = [H.fmt((lo + hi) / 2)];
        else { H.ok(/^Each (mark|interval) is worth \[\]\.$/.test(p.frame), 'nl_draw: the frame'); ans = [H.fmt(t)]; }
        return { answer: ans, score };
      }
      const spot = (v) => {
        if (onMark(v)) { const n = Math.round((v - lo) / t), s = n % 100 >= 11 && n % 100 <= 13 ? 'th' : ['th', 'st', 'nd', 'rd'][n % 10] || 'th'; return H.fmt(v) + ': the ' + n + s + ' mark after ' + H.fmt(lo); }
        const x = lo + Math.floor((v - lo) / t) * t, y = x + t;
        if (2 * v === x + y) return H.fmt(v) + ': halfway between ' + H.fmt(x) + ' and ' + H.fmt(y);
        return H.fmt(v) + ': between ' + H.fmt(x) + ' and ' + H.fmt(y) + ', closer to ' + H.fmt(2 * v < x + y ? x : y);
      };
      const key = nums.map(spot).join(' · ');
      return { answer: [], key, score };
    },

    pk_circlen(p, H) {
      const objs = H.lessonObjs(p.picture), m = objs.length, kinds = new Set(objs.map((o) => o.kind));
      H.ok(m >= 3 && objs.every((o) => o.real) && kinds.size === 1, 'pk_circlen: one kind of checked lesson object');
      const many = H.OBJ[objs[0].kind].many, mm = /^Circle (\d+) (\w+)\./.exec(p.prompt), n = +mm[1];
      H.ok(mm[2] === (n === 1 ? H.OBJ[objs[0].kind].one : many) && n < m, 'pk_circlen: the words name the things; fewer to circle than drawn');
      const keyed = (p.meta.keyPicture.match(/<circle data-key="1"/g) || []).length;
      H.ok(keyed === n, 'pk_circlen: the key circles the number asked');
      const score = [n <= 2 ? 0 : n <= 4 ? 1 : n <= 6 ? 2 : 3];
      if (p.frame === '[] are not circled.') { H.ok(new RegExp('How many ' + many + ' are not circled\\?$').test(p.prompt), 'pk_circlen: the question'); return { answer: [String(m - n)], score }; }
      H.ok(p.frame === 'The last number I said was ___.', 'pk_circlen: the sentence');
      const nn = n === 1 ? H.OBJ[objs[0].kind].one : many;
      return { answer: [], key: n + ' ' + nn + ' circled; the last number said is ' + n, score };
    },

    pk_wordpair(p, H) {
      const m = /^([a-z-]+) = \[\], ([a-z-]+) = \[\]\.$/.exec(p.frame);
      H.ok(!!m && p.prompt === 'Write the numeral for each word.', 'pk_wordpair: 2 words, a box each');
      const a = H.parseWords(m[1]), b = H.parseWords(m[2]);
      H.ok(a !== b, 'pk_wordpair: 2 different numbers');
      const mx = Math.max(a, b);
      return { answer: [String(a), String(b)], score: [mx <= 5 ? 0 : mx <= 10 ? 1 : 2] };
    },

    ml_missing(p, H) {
      const sent = [...p.frame.matchAll(/([\d,]+) (more|less) than \[\] is ([\d,]+)\./g)];
      let ans, g, dl;
      if (sent.length) {
        ans = sent.map((x) => { dl = H.num(x[1]); const v = H.num(x[3]); return x[2] === 'more' ? v - dl : v + dl; });
        g = H.num(sent[0][3]);
      } else {
        const m = /^(\w+) says: “([\d,]+) (more|less) than my number is ([\d,]+)\.” What is \1’s number\?$/.exec(p.prompt);
        H.ok(!!m && p.frame === m[1] + '’s number is [].', 'pk_missing: the name and the sentence');
        dl = H.num(m[2]); g = H.num(m[4]); ans = [m[3] === 'more' ? g - dl : g + dl];
      }
      H.ok(ans.every((x) => x >= 0), 'ml_missing: whole numbers');
      const w = /what number is ([\d,]+)\?$/.exec(p.prompt);
      if (w) H.ok(H.num(w[1]) === g, 'ml_missing: the question names the number');
      const sz = g <= 5 ? 0 : g <= 10 ? 1 : g <= 20 ? 2 : g <= 99 ? 3 : String(g).length + 2;
      const cross = ans.some((a, i) => Math.floor(a / (10 * dl)) !== Math.floor(H.num(sent.length ? sent[i][3] : String(g)) / (10 * dl))) ? 1 : 0;
      return { answer: ans.map(H.fmt), score: [sz, cross] };
    },

    rd_between(p, H) {
      const m = /^([\d,]+) is between ([\d,]+) and \[\]\.$/.exec(p.frame), u = /^Find the next multiple of ([\d,]+)\.$/.exec(p.prompt);
      H.ok(!!m && !!u, 'rd_between: the sentence and the unit');
      const n = H.num(m[1]), a = H.num(m[2]), un = H.num(u[1]);
      H.ok(a % un === 0 && a < n && n < a + un, 'rd_between: the multiple before the number');
      return { answer: [H.fmt(a + un)], score: [String(un).length, String(n).length, n] };
    },

    ml_plus(p, H) {
      const eqs = [...p.frame.matchAll(/([\d,]+) \+ ([\d,]+) = \[\]/g)];
      H.ok(eqs.length >= 1 && eqs.length <= 2, 'ml_plus: 1 or 2 sums');
      const ans = eqs.map((e) => H.num(e[1]) + H.num(e[2]));
      eqs.forEach((e) => H.ok(/^[1-9]0*$/.test(String(H.num(e[2]))), 'ml_plus: adds a digit times 10, 100 ...'));
      const t = /^Add ([\d,]+) to ([\d,]+)\. Then add ([\d,]+) to ([\d,]+)\.$/.exec(p.prompt);
      if (t) H.ok(H.num(t[1]) === H.num(eqs[0][2]) && H.num(t[3]) === H.num(eqs[1][2]) && t[2] === eqs[0][1] && t[4] === eqs[1][1], 'ml_plus: the words match the sums');
      const f = /^Find ([\d,]+) \+ ([\d,]+)\.$/.exec(p.prompt);
      if (f) H.ok(f[1] === eqs[0][1] && f[2] === eqs[0][2], 'ml_plus: the words match the sum');
      const n = H.num(eqs[0][1]), d = H.num(eqs[0][2]), k = String(d).length - 1, cross = Math.floor(n / Math.pow(10, k)) % 10 + d / Math.pow(10, k) >= 10 ? 1 : 0;
      return { answer: ans.map(H.fmt), score: [String(n).length, cross] };
    }
  },
  PARAMS: {
    nl_draw: [{ ask: 'est', lv: 'e20', grades: 'K' }, { ask: 'to', lv: 'e50', grades: 'K' }, { ask: 'to', lv: 'e50', frame: 'halfway', grades: 'K' },
      { ask: 'showgo', k: 2, lv: 'e50', grades: 'K' }, { ask: 'show', k: 2, lv: 'm100', grades: 'G1' }, { ask: 'show', k: 3, lv: 'm100', grades: 'G1' },
      { ask: 'show', k: 2, words: 'all', lv: 'm1s', grades: 'G1' }, { ask: 'show', k: 3, lv: 'm1s', grades: 'G1' }, { ask: 'show', words: 'all', frame: 'between', lv: 'm1s', grades: 'G1' },
      { ask: 'est', k: 3, words: 'last', lv: 'e100', grades: 'G1' }, { ask: 'est', k: 3, words: 'mid', lv: 'e100', grades: 'G1' }, { ask: 'est', k: 3, lv: 'e100', grades: 'G1' },
      { ask: 'est', lv: 'e100', grades: 'G1' },
      { ask: 'showwhere', k: 2, frame: 'worth', lv: 'm100', grades: 'G2' }, { ask: 'showwhere', k: 3, frame: 'worth', lv: 'm5', grades: 'G2' },
      { ask: 'where', k: 3, lv: 'e100b', grades: 'G2' }, { ask: 'estwhere', lv: 'e100b', grades: 'G2' }, { ask: 'to', lv: 'm1000', grades: 'G2 G3' }, { ask: 'to', lv: 'm400', grades: 'G2' },
      { ask: 'go', k: 3, lv: 'e1000h', grades: 'G2' }, { ask: 'where', k: 3, lv: 'e1000', grades: 'G2' }, { ask: 'where', k: 3, lv: 'e1000h', grades: 'G2' }, { ask: 'where', lv: 'e1000', grades: 'G2' },
      { ask: 'to', k: 2, lv: 'e1000', grades: 'G3' }, { ask: 'at', lv: 'e1m', grades: 'G4' }, { ask: 'at', lv: 'e10m', grades: 'G5' }],
    pk_circlen: [{ q: 'last', obj: 'balls' }, { q: 'not', obj: 'apples' }, { q: 'last' }],
    pk_wordpair: [{}],
    ml_missing: [{ grades: 'K G1' }, { q: 'say', grades: 'K G1' }, { q: 'say', dir: 'less', grades: 'K G1' }, { dir: 'both', grades: 'K G1' }, { q: 'what', delta: 10, grades: 'G2' }],
    rd_between: [{ grades: 'G3 G4 G5' }, { num: 2478, a: 2000, grades: 'G3 G4 G5' }, { num: 270, a: 200, grades: 'G3 G4 G5' }, { num: 73, a: 70, grades: 'G3' }],
    ml_plus: [{ q: 'find' }, { q: 'find', m: 3, cross: 1 }, { q: 'two' }, { q: 'then', m: 3 }]
  }
};
