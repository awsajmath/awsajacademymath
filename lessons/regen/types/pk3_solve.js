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
      { ask: 'to', k: 2, lv: 'e1000', grades: 'G3' }, { ask: 'at', lv: 'e1m', grades: 'G4' }, { ask: 'at', lv: 'e10m', grades: 'G5' }]
  }
};
