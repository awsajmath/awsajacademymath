// Independent solvers for the SORTING family (lessons/regen/types/sort.js), run by regen_test.js.
// Each works the group out from the prompt and the numbers in the frame only, never from p.values or p.meta.
'use strict';

const PLACES = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands', 'millions'];
const CAP = { K: 50, G1: 120, G2: 1000, G3: 10000, G4: 1000000, G5: 10000000 };

function frameNums(p, H) {
  const nums = p.frame.split(/\s{2,}/).map(H.num);
  H.ok(nums.length >= 4 && nums.length <= 6 && nums.every((x) => Number.isInteger(x) && x >= 0), p.type + ': 4 to 6 whole numbers in the frame');
  H.ok(new Set(nums).size === nums.length, p.type + ': the numbers in the frame are all different');
  H.ok(nums.every((x) => x <= CAP[p.grade]), p.type + ': numbers in the range for the grade');
  return nums;
}
// a count in s: the plainest steps first (10s, 2s, 5s, 100s, 50s, 3s); a near miss (1 off a count in 5s or 10s, 10 or
// less off a count in 50s or 100s); then the biggest number shown
function stepScore(s, nums) {
  const rank = { 10: 0, 2: 1, 5: 2, 100: 3, 50: 4, 3: 5 }[s], thr = s >= 50 ? 10 : s === 5 || s === 10 ? 1 : 0;
  const near = nums.some((x) => x % s !== 0 && Math.min(x % s, s - (x % s)) <= thr) ? 1 : 0;
  return [rank, near, Math.max(...nums)];
}
function group(p, H, nums, fits, said) {
  const ans = nums.filter(fits).sort((a, b) => a - b);
  H.ok(ans.length === said, p.type + ': the prompt says how many numbers fit');
  H.ok(ans.length >= 2 && ans.length < nums.length, p.type + ': some numbers fit and some do not');
  return ans.map(H.fmt);
}

module.exports = {
  solve: {
    sort_count(p, H) {
      const pr = p.prompt, nums = p.frame.split(/\s{2,}/).map(H.num);
      H.ok(nums.length >= 5 && nums.length <= 6 && new Set(nums).size === nums.length && nums.every((x) => Number.isInteger(x) && x >= 0), 'sort_count: 5 or 6 different whole numbers');
      let m, fits, said, back = false, score;
      if ((m = /^Write the (\d+) multiples of (\d+), smallest first\.$/.exec(pr))) { const s = +m[2]; said = +m[1]; fits = (x) => x % s === 0; score = stepScore(s, nums); }
      else if ((m = /^(?:Write the (\d+) numbers you say when you count in (\d+)s from 0|(?:We|[A-Z][a-z]+) counts? in (\d+)s from 0\. Write the (\d+) numbers (?:we say|[A-Z][a-z]+ says)), smallest first\.$/.exec(pr))) {
        const s = +(m[2] || m[3]); said = +(m[1] || m[4]); fits = (x) => x % s === 0; score = stepScore(s, nums);
      } else if ((m = /^(?:We|[A-Z][a-z]+) counts? (forwards? from (\d+)|up from (\d+) to (\d+)|back from (\d+) to (\d+))\. Write the (\d+) numbers (?:we say|([A-Z][a-z]+) says)(, smallest first| in the order (?:we say them|\8 says them))\.$/.exec(pr.replace(', in the order', ' in the order')))) {
        said = +m[7];
        if (m[2]) { const lo = +m[2]; fits = (x) => x > lo && x <= (lo < 10 ? 10 : lo < 20 ? 20 : lo < 50 ? 50 : 100); H.ok(nums.every((x) => x <= 100), 'sort_count: forward to 100 at most'); H.ok(nums.every((x) => fits(x) || x < lo), 'sort_count: no number past the end of the count'); }
        else if (m[3]) { const lo = +m[3], hi = +m[4]; H.ok(lo < hi, 'sort_count: up from a smaller number'); fits = (x) => x > lo && x < hi; H.ok(!nums.includes(lo) && !nums.includes(hi), 'sort_count: the ends are not in the frame'); }
        else { const hi = +m[5], lo = +m[6]; H.ok(lo < hi, 'sort_count: back to a smaller number'); fits = (x) => x > lo && x < hi; back = true; H.ok(!nums.includes(lo) && !nums.includes(hi), 'sort_count: the ends are not in the frame'); }
        H.ok(back === / in the order /.test(pr), 'sort_count: counting back is written in the order said');
        const end = m[2] ? (+m[2] < 10 ? 10 : +m[2] < 20 ? 20 : +m[2] < 50 ? 50 : 100) : Math.max(+(m[4] || 0), +(m[5] || 0));
        score = [end <= 10 ? 0 : end <= 20 ? 1 : end <= 50 ? 2 : 3, nums.some((x) => !fits(x) && String(x).length === 2 && fits(+(String(x)[1] + String(x)[0]))) ? 1 : 0];
      } else { H.ok(false, 'sort_count: a prompt the solver knows: ' + pr); return { answer: [''], score: [0] }; }
      let ans = nums.filter(fits).sort((a, b) => a - b);
      if (back) ans.reverse();
      H.ok(ans.length === said && ans.length >= 2 && ans.length < nums.length, 'sort_count: the prompt says how many fit; some do not');
      return { answer: ans.map(H.fmt), score };
    },
    sort_compare(p, H) {
      const m = /^Write the (\d+) numbers (greater|less) than ([\d,]+), smallest first\.$/.exec(p.prompt);
      H.ok(!!m, 'sort_compare: prompt reads "Write the n numbers greater/less than N, smallest first."');
      const N = H.num(m[3]), gt = m[2] === 'greater', nums = frameNums(p, H);
      const answer = group(p, H, nums, (x) => (gt ? x > N : x < N), +m[1]);
      const near = nums.some((x) => Math.abs(x - N) <= 1) ? 1 : 0;
      const s = String(N), same = s.length > 1 && nums.every((x) => String(x).length === s.length && String(x)[0] === s[0]) ? 1 : 0;
      return { answer, score: [H.digits(N), near, same] };
    },
    sort_round(p, H) {
      const m = /^Write the (\d+) numbers that round to ([\d,]+) \(nearest ([\d,]+)\), smallest first\.$/.exec(p.prompt);
      H.ok(!!m, 'sort_round: prompt reads "Write the n numbers that round to T (nearest p), smallest first."');
      const T = H.num(m[2]), pl = H.num(m[3]), nums = frameNums(p, H);
      const rnd = (x) => { const below = x % pl; return x - below + (2 * below >= pl ? pl : 0); };
      H.ok(T % pl === 0, 'sort_round: the target is a multiple of the place');
      H.ok(nums.every((x) => String(x).length === String(T).length), 'sort_round: every number has as many digits as the target');
      const answer = group(p, H, nums, (x) => rnd(x) === T, +m[1]);
      const edge = nums.some((x) => Math.abs(x - (T - pl / 2)) <= pl / 10 || Math.abs(x - (T + pl / 2)) <= pl / 10) ? 1 : 0;
      return { answer, score: [H.digits(T), edge] };
    },
    sort_place(p, H) {
      const m = /^Write the (\d+) numbers with an? (\d) (?:in the ([a-z ]+) place|worth ([\d,]+)), smallest first\.$/.exec(p.prompt);
      H.ok(!!m, 'sort_place: prompt reads "Write the n numbers with a d in the ... place / worth v, smallest first."');
      const d = +m[2];
      let k;
      if (m[3]) k = PLACES.indexOf(m[3]);
      else { const v = H.num(m[4]), q = v / d; k = String(q).length - 1; H.ok(/^10*$/.test(String(q)), 'sort_place: the worth is the digit times a power of 10'); }
      H.ok(k >= 0, 'sort_place: a known place');
      H.ok((d === 8) === /with an /.test(p.prompt), 'sort_place: "an 8", "a 3"');
      const nums = frameNums(p, H), dig = (x) => Math.floor(x / Math.pow(10, k)) % 10;
      const answer = group(p, H, nums, (x) => dig(x) === d, +m[1]);
      const swap = nums.some((x) => dig(x) !== d && String(x).includes(String(d))) ? 1 : 0;
      return { answer, score: [Math.max(...nums.map(H.digits)), swap, m[4] ? 1 : 0] };
    }
  },
  PARAMS: {
    sort_compare: [{ dir: 'greater' }, { dir: 'less' }],
    sort_round: [{ place: 10 }, { place: 100 }, { place: 1000, grades: 'G4 G5' }, { place: 10000, grades: 'G4 G5' }],
    sort_place: [{}],
    sort_count: [{ kind: 'step', who: 'you', grades: 'G1' }, { kind: 'step', who: 'we', grades: 'G2' }, { kind: 'step', who: 'name', grades: 'G2' }, { kind: 'step', q: 'mult', grades: 'K G3' },
      { kind: 'from', who: 'name', grades: 'K' }, { kind: 'range', who: 'name', grades: 'K' }, { kind: 'range', dir: 'back', who: 'name', grades: 'K' }]
  },
  // the demo entries are real lesson problems: Original (Regen.build) must give the lesson's own answer
  extra(H, R) {
    const want = {
      'sort_compare G2': '499, 504, 540', 'sort_compare G4': '51,000, 55,000', 'sort_compare G5': '2,500,001, 3,000,000', 'sort_compare K': '2, 7',
      'sort_round G4 10': '645, 648, 653', 'sort_round G4 100': '5,380, 5,425, 5,430', 'sort_round G4 10000': '85,000, 91,500',
      'sort_round G5 1000': '37,500, 38,050, 38,499',
      'sort_place G4 2': '295, 1,207, 8,216', 'sort_place G4 4': '70,503, 71,035', 'sort_place G5 4': '41,230, 142,300'
    };
    for (const t of ['sort_compare', 'sort_round', 'sort_place']) {
      for (const d of R.TYPES[t].demo) {
        const p = R.build(t, d.params, d.values), s = module.exports.solve[t](p, H);
        const key = t + ' ' + d.params.grade + (t === 'sort_round' ? ' ' + d.params.place : t === 'sort_place' ? ' ' + d.values.place : '');
        H.ok(s.answer.join(', ') === p.answer && p.answer === want[key], t + ' demo: Original gives the lesson answer (' + key + ')');
      }
    }
  }
};
