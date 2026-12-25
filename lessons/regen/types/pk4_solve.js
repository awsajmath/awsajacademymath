// Independent solvers for lessons/regen/types/pk4.js. Each works the answer out from the prompt, the frame and the
// picture only: the circles of the part-whole model (a number or an answer slot), the lettered choices, the sum.
'use strict';

const PLACE = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands', 'millions'];
const isPV = (x) => x > 0 && /^[1-9]0*$/.test(String(x));
function pvParts(n) { const s = String(n), out = []; for (let i = 0; i < s.length; i++) if (s[i] !== '0') out.push(+s[i] * Math.pow(10, s.length - 1 - i)); return out; }
function placeOf(n, d) { const s = String(n), i = s.indexOf(String(d)); return i < 0 || s.indexOf(String(d), i + 1) >= 0 ? -1 : s.length - 1 - i; }
function roundTo(n, p) { return Math.floor(n / p + 0.5) * p; }

module.exports = {
  solve: {
    pv_pwm(p, H) {
      H.ok(p.prompt === 'Complete the part-whole model.' && p.frame === '', 'pv_pwm: the question; the boxes are in the picture');
      // each circle: <g data-part="whole|partN"><circle .../>(<text>v</text>)?</g>, then a slot after an empty one
      const circ = [...p.picture.matchAll(/<g data-part="(whole|part\d)"><circle cx="([\d.]+)" cy="([\d.]+)"[^>]*\/>(?:<text[^>]*>([^<]*)<\/text>)?<\/g>(<foreignObject data-slot="(\d+)")?/g)]
        .map((m) => ({ name: m[1], v: m[4] == null ? null : H.num(m[4]), slot: m[5] ? +m[6] : -1 }));
      const whole = circ.find((c) => c.name === 'whole'), parts = circ.filter((c) => c.name !== 'whole');
      H.ok(!!whole && parts.length >= 2 && parts.length <= 5, 'pv_pwm: a whole and 2 to 5 parts');
      H.ok(circ.every((c) => (c.v == null) === (c.slot >= 0)), 'pv_pwm: an answer slot in each empty circle, and only there');
      const slots = circ.filter((c) => c.slot >= 0);
      H.ok(slots.length >= 1 && slots.length === p.meta.slots && slots.every((c, i) => c.slot === i), 'pv_pwm: the slots in order');
      let ans, w, all;
      if (whole.v == null) {
        H.ok(slots.length === 1, 'pv_pwm: the whole is the only box');
        w = parts.reduce((a, c) => a + c.v, 0); ans = [w]; all = parts.map((c) => c.v);
      } else {
        w = whole.v;
        const given = parts.filter((c) => c.v != null).map((c) => c.v), left = w - given.reduce((a, b) => a + b, 0);
        H.ok(left > 0, 'pv_pwm: something is left for the empty parts');
        if (slots.length === 1) ans = [left];
        else {
          ans = pvParts(left);
          H.ok(ans.length === slots.length, 'pv_pwm: one place value part for each empty circle');
          // the empty parts are the place values after the given ones (biggest first, left to right)
          H.ok(given.every((g) => ans.every((a) => a < g)), 'pv_pwm: the given parts come first');
        }
        all = parts.map((c) => (c.v == null ? ans[slots.indexOf(c)] : c.v));
      }
      H.ok(all.every((x) => x > 0) && all.reduce((a, b) => a + b, 0) === w, 'pv_pwm: the parts make the whole');
      const nonPV = all.filter((x) => !isPV(x)).length;
      if (nonPV === 0 && w >= 20) H.ok(all.slice().sort((x, y) => y - x).join() === pvParts(w).join(), 'pv_pwm: the place value parts');
      const D = String(w).length, rank = w <= 10 ? 0 : w < 20 ? 1 : D, zeros = (String(w).slice(1).match(/0/g) || []).length;
      const allEmpty = whole.v != null && parts.every((c) => c.v == null);
      const mixed = nonPV === 0 && (all.some((x, i) => i > 0 && x > all[i - 1]) || (slots.length === 1 && whole.v != null && parts[parts.length - 1].v != null));
      // every part empty: more 0 places is harder (257, 507; 204,539, 204,039); else 2 parts (540), 3 parts, then mixed order,
      // an empty part that is not the last, or 2 parts moved (352 is 200, 140 and 12)
      const extra = allEmpty ? Math.min(2, zeros) : nonPV >= 2 || mixed ? 2 : D === 3 && !zeros ? 1 : 0;
      return { answer: ans.map(H.fmt), score: [rank, extra] };
    },

    pv_pick(p, H) {
      const it = p.choices.items.map(H.num);
      H.ok(it.length >= 3 && it.length <= 4 && new Set(it).size === it.length, 'pv_pick: 3 or 4 different numbers');
      let correct, D = String(Math.max(...it)).length, extra = 0, m;
      if ((m = /^(?:Which number rounds to|Circle the number that rounds to|Which rounds to) ([\d,]+) \(nearest ([\d,]+)\)/.exec(p.prompt))) {
        const T = H.num(m[1]), pl = H.num(m[2]);
        correct = it.map((x, i) => (roundTo(x, pl) === T ? i : -1)).filter((i) => i >= 0);
        H.ok(it.every((x) => String(x).length === String(T).length), 'pv_pick: the numbers are the size of the target');
        const atEdge = (x) => Math.abs(x - (T - pl / 2)) <= pl / 100 || Math.abs(x - (T + pl / 2)) <= pl / 100;
        extra = (it.some((x, i) => i !== correct[0] && atEdge(x)) ? 1 : 0) + (atEdge(it[correct[0]]) ? 1 : 0);
      } else if ((m = /^Find the number with an? (\d) in the ([a-z ]+) place\. Circle\.$/.exec(p.prompt))) {
        const d = +m[1], k = PLACE.indexOf(m[2]);
        H.ok(k >= 0 && it.every((x) => placeOf(x, d) >= 0), 'pv_pick: the digit once in each number');
        correct = it.map((x, i) => (placeOf(x, d) === k ? i : -1)).filter((i) => i >= 0);
        // the top place tier: one wrong number is a digit shorter (the digit counted from the left)
        extra = new Set(it.map((x) => String(x).length)).size > 1 ? 1 : 0;
      } else {
        m = /^Which number has an? (\d) worth (10 times|1\/10 of|one tenth of) the \1 in ([\d,]+)\? Circle it\.$/.exec(p.prompt);
        const l = /^Look at the (\d) in ([\d,]+)\. Which number has an? \1 worth (10 times as much|1\/10 as much|one tenth as much)\? Circle\.$/.exec(p.prompt);
        H.ok(!!(m || l), 'pv_pick: the question');
        const d = +(m ? m[1] : l[1]), base = H.num(m ? m[3] : l[2]), up = /10 times/.test(m ? m[2] : l[3]);
        const bv = d * Math.pow(10, placeOf(base, d)), want = up ? bv * 10 : bv / 10;
        H.ok(placeOf(base, d) >= 0 && it.every((x) => placeOf(x, d) >= 0), 'pv_pick: the digit once in each number');
        correct = it.map((x, i) => (d * Math.pow(10, placeOf(x, d)) === want ? i : -1)).filter((i) => i >= 0);
      }
      return { answer: [p.choices.letters[correct[0]] || ''], correct, score: [D, it.length, extra] };
    },

    pv_ways(p, H) {
      const lines = p.frame.split('\n'), out = [];
      H.ok(/^((?:Partition|Break (?:it |them )?apart) (\d+) in (\d) ways|Find (\d) ways to (?:partition|break (?:it |them )?apart) (\d+)|Exchange 1 ten for 10 ones\. Complete)\.$/.test(p.prompt), 'pv_ways: the question');
      let n = null;
      for (const ln of lines) {
        const a = /^(\d+) = (\d+) \+ \[\]$/.exec(ln), b = /^(\d+) = (\d+) tens? and \[\] ones?$/.exec(ln), m = a || b;
        H.ok(!!m, 'pv_ways: each line is a way to break apart with one box');
        if (!m) return { answer: [''], score: [0] };
        if (n == null) n = +m[1];
        H.ok(+m[1] === n, 'pv_ways: the same number on each line');
        const part = a ? +a[2] : 10 * +b[2];
        out.push(n - part);
      }
      H.ok(out.every((x, i) => x > 0 && (i === 0 || x === out[i - 1] + 10)) && out[0] < 20, 'pv_ways: one more ten moves to the ones each line');
      const pm = /(\d+)/.exec(p.prompt.replace(/ in \d ways| \d ways to/, ''));
      if (!/Exchange/.test(p.prompt)) H.ok(pm && +pm[1] === n && new RegExp('(in|Find) ' + lines.length + ' ways').test(p.prompt), 'pv_ways: the prompt names the number and the ways');
      return { answer: out.map(String), score: [n] };
    },
    pv_half(p, H) {
      const m = /^(?:Half of ([\d,]+)|([\d,]+) ÷ 2) = \[\]$/.exec(p.frame);
      H.ok(!!m && (p.prompt === 'Complete.' || p.prompt === 'Find half.'), 'pv_half: the sum');
      const n = H.num(m[1] || m[2]);
      H.ok(n % 2 === 0 && (n < 10 || /^[1-9]0+$/.test(String(n))), 'pv_half: an even number to 8, or 1 to 9 tens, hundreds ...');
      const k = String(n).length - 1, lead = Number(String(n)[0]);
      // the rank of pk4.js: even 2k, odd 2k + 1.5
      return { answer: [H.fmt(n / 2)], score: [n < 10 ? 0 : lead % 2 === 1 && lead > 1 ? 2 * k + 1.5 : 2 * k] };
    }
  },
  PARAMS: {
    pv_pwm: [{ ask: 'whole' }, { ask: 'parts', grades: 'G2 G3 G4' }, { ask: 'parts', blank: 1, grades: 'G2 G3 G4' }, { ask: 'parts', blank: 1, z: 1, grades: 'G2' }, { ask: 'parts', blank: 2, grades: 'G3' },
      { ask: 'flex', grades: 'G2 G3 G4' }, { ask: 'whole', num: 19, grades: 'K' }, { ask: 'whole', num: 275, grades: 'G2' }, { ask: 'parts', num: 257, grades: 'G2' },
      { ask: 'parts', blank: 1, num: 425, grades: 'G2' }, { ask: 'parts', blank: 2, num: 735, grades: 'G3' },
      { ask: 'parts', blank: 'all', tid: 'D6', grades: 'G4' }, { ask: 'flex', num: 674000, grades: 'G4' }, { ask: 'whole', grades: 'G2 G3' }, { ask: 'parts', blank: 1, num: 425, grades: 'G2 G3' }],
    pv_pick: [{ ask: 'times' }, { ask: 'times', k: 3 }, { ask: 'times', q: 'look' }, { ask: 'tenth' }, { ask: 'tenth', q: 'words', k: 3 }, { ask: 'place' },
      { ask: 'round' }, { ask: 'round', edge: 1 }, { ask: 'round', edge: 2, num: 40000 }, { ask: 'times', k: 3, num: 8240 }, { ask: 'place', num: 834492 }, { ask: 'round', q: 'circle', edge: 1, num: 300000 }, { ask: 'round', q: 'short', k: 3, num: 500000, grades: 'G5' }],
    pv_ways: [{ say: 'part' }, { say: 'find', ways: 3 }, { say: 'exch', form: 'tens', grades: 'G2' }, { say: 'part', num: 45 }, { say: 'part', start: 1, num: 63 }],
    pv_half: [{}, { q: 'half' }, { q: 'find' }, { num: 1000, grades: 'G3 G4 G5' }, { q: 'half', num: 10 }, { num: 500 }, { q: 'find', num: 10000, grades: 'G3 G4 G5' }, { num: 1000000, grades: 'G4 G5' }]
  }
};
