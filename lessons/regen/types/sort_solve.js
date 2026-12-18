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
function group(p, H, nums, fits, said) {
  const ans = nums.filter(fits).sort((a, b) => a - b);
  H.ok(ans.length === said, p.type + ': the prompt says how many numbers fit');
  H.ok(ans.length >= 2 && ans.length < nums.length, p.type + ': some numbers fit and some do not');
  return ans.map(H.fmt);
}

module.exports = {
  solve: {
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
    sort_place: [{}]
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
