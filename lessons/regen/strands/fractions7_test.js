// Solvers for the Fractions round 7 type (r3, 18 Dec): decimal and fraction frames, fractions_frames
// (lessons/regen/strands/fractions.js, section ROUND 7). Run by the shared runner:
//   node lessons/regen/strands_test.js 60 fractions
// Each solver works the answer out from the prompt and the frame only (exact place values, no floating point).
'use strict';

const DW = { tenth: 1, tenths: 1, hundredth: 2, hundredths: 2, thousandth: 3, thousandths: 3 };
const PL = { ten: 1, tens: 1, one: 0, ones: 0, tenth: -1, tenths: -1, hundredth: -2, hundredths: -2, thousandth: -3, thousandths: -3 };
const ONES = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
const TENS = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
function wordNum(s) {
  let n = 0;
  for (const part of s.split(' ')) {
    if (part === 'hundred') { n *= 100; continue; }
    const [t, o] = part.split('-');
    if (ONES.includes(t)) n += ONES.indexOf(t);
    else if (TENS.includes(t)) n += TENS.indexOf(t) * 10 + (o ? ONES.indexOf(o) : 0);
    else throw new Error('wordNum: ' + part);
  }
  return n;
}
// exact decimals as [units, dp]
function dv(s) { s = String(s).replace(/,/g, ''); const p = s.split('.'); return [Number(p[0] + (p[1] || '')), (p[1] || '').length]; }
function dstr(u, dp) { let s = String(u).padStart(dp + 1, '0'); if (dp) s = s.slice(0, s.length - dp) + '.' + s.slice(s.length - dp); if (s.includes('.')) s = s.replace(/0+$/, '').replace(/\.$/, ''); return s; }
function addDec(list) { const dp = Math.max(...list.map((x) => x[1])); return [list.reduce((a, x) => a + x[0] * 10 ** (dp - x[1]), 0), dp]; }
const fmtInt = (n) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
const digitsOf = (s) => s.split('.')[1].split('').map(Number);

const solve = {
  fractions_frames(p, H) {
    const q = p.prompt, f = p.frame;
    let m;
    if (p.choices) {
      m = /^Which number has an? (\d) worth (10 times|1\/10 of) the \d in ([\d.,]+)\? Circle it\.$/.exec(q);
      H.ok(!!m, 'fractions_frames: digpick question');
      const dg = m[1], place = (s) => { s = s.replace(/,/g, ''); const i = s.indexOf(dg), pt = s.includes('.') ? s.indexOf('.') : s.length; H.ok(s.split(dg).length === 2, 'fractions_frames: digpick: the digit once in ' + s); return i < pt ? pt - i - 1 : pt - i; };
      const want = place(m[3]) + (m[2] === '10 times' ? 1 : -1);
      const ok = p.choices.items.map((x, i) => (place(x) === want ? i : -1)).filter((i) => i >= 0);
      H.ok(ok.length === 1, 'fractions_frames: digpick: exactly one right number');
      return { answer: [p.choices.items[ok[0]]], right: ok[0], score: [m[2] === '10 times' ? (m[3].includes('.') ? 1 : 0) : 2] };
    }
    if ((m = /^(\d+)\/(\d+) = \[\]\/(\d+) = \[\]$/.exec(f))) {
      const n = +m[1], d = +m[2], to = +m[3];
      H.ok(to % d === 0, 'fractions_frames: fdec: the denominator goes into ' + to);
      const N = n * to / d, dp = String(to).length - 1;
      return { answer: [String(N), dstr(N, dp)], score: [to === 10 ? 0 : to === 1000 ? 3 : d <= 5 ? 1 : 2] };
    }
    if ((m = /^(?:Partition|Break apart) (\d+)\/(\d+)(?: into tenths and hundredths)?\.$/.exec(q))) {
      const ds = m[2].length - 1, digs = m[1].padStart(ds, '0').split('');
      H.ok((f.match(/\[\]/g) || []).length === ds, 'fractions_frames: part: one box for each place');
      return { answer: digs, score: [ds === 2 ? 0 : digs.includes('0') ? 2 : 1] };
    }
    if ((m = /^(\d+)\/(\d+) = (.+) \+ \[\]\/(\d+)$/.exec(f))) {
      const N = +m[1], den = +m[2];
      H.ok(+m[4] === den, 'fractions_frames: partalt: the same denominator');
      const given = m[3].split(' + ').reduce((a, t) => { const x = /^(\d+)\/(\d+)$/.exec(t); return a + +x[1] * den / +x[2]; }, 0);
      return { answer: [String(N - given)], score: [den === 100 ? 0 : 1] };
    }
    if ((m = /^(?:Partition|Break apart) ([\d.]+) another way\. Complete\.$/.exec(q))) {
      const g = /^([\d.]+) = (.+) \+ \[\]$/.exec(f), x = dv(g[1]), giv = addDec(g[2].split(' + ').map(dv)), dp = Math.max(x[1], giv[1]);
      const r = x[0] * 10 ** (dp - x[1]) - giv[0] * 10 ** (dp - giv[1]);
      return { answer: [dstr(r, dp)], score: [x[1] === 2 ? 0 : 1] };
    }
    if (q === 'Write the sum as a decimal.') {
      const terms = f.replace(/ = \[\]$/, '').split(' + ');
      let whole = 0; const ds = [];
      const sum = addDec(terms.map((t) => { const x = /^(\d+)\/(\d+)$/.exec(t); if (!x) { whole = 1; return dv(t); } ds.push(x[2].length - 1); return [+x[1], x[2].length - 1]; }));
      const gap = ds.some((d, i) => d !== i + 1);
      return { answer: [dstr(sum[0], sum[1])], score: [whole ? 3 : gap ? 2 : ds.length === 3 ? 1 : 0] };
    }
    if (/× 1\/10/.test(f)) {
      m = /^(?:Complete the expanded form of|Write) (\d+\.\d+)/.exec(q); if (!m) { H.ok(false, 'fractions_frames: expand prompt ' + q); return { answer: [], score: [0] }; }
      const d = digitsOf(m[1]);
      H.ok((f.match(/\[\]/g) || []).length === d.length, 'fractions_frames: expand: a box for each digit');
      return { answer: d.map(String), score: [d.length === 2 ? 0 : d.includes(0) ? 2 : 1] };
    }
    if ((m = /^Write (0\.\d+) in word form\.$/.exec(q))) {
      const d = m[1].split('.')[1];
      H.ok(new RegExp('^\\[\\] ' + ['', 'tenths', 'hundredths', 'thousandths'][d.length] + '$').test(f), 'fractions_frames: toword: the place name');
      return { answer: [String(Number(d))], score: [d.length - 1] };
    }
    if ((m = /^Write the number: ([a-z-]+) and ([a-z -]+?) (tenths?|hundredths?|thousandths?)\.$/.exec(q))) {
      const w = wordNum(m[1]), n = wordNum(m[2]), dp = DW[m[3]];
      return { answer: [dstr(w * 10 ** dp + n, dp)], score: [dp - 1] };
    }
    if ((m = /^Write the number: (\d+ [a-z]+(?:, \d+ [a-z]+)*)\.$/.exec(q))) {
      const items = m[1].split(', ').map((x) => x.split(' ')), lo = Math.min(...items.map((x) => PL[x[1]]));
      const u = items.reduce((a, x) => a + +x[0] * 10 ** (PL[x[1]] - lo), 0), places = items.map((x) => PL[x[1]]);
      const hasZero = items.some((x) => x[0] === '0');
      return { answer: [dstr(u, -lo)], score: [places.includes(1) ? (lo === -3 ? 3 : 2) : hasZero ? 1 : 0] };
    }
    if (q === 'Complete.' && /^\d+\/\d+ = \[\]\/\d+/.test(f)) {
      const rows = f.split(/\s{2,}/).map((t) => /^(\d+)\/(\d+) = \[\]\/(\d+)$/.exec(t));
      H.ok(rows.every(Boolean), 'fractions_frames: th rows');
      const ans = rows.map((x) => { const v = +x[1] * +x[3] / +x[2]; H.ok(Number.isInteger(v), 'fractions_frames: th: a whole numerator'); return String(v); });
      return { answer: ans, score: [rows.some((x) => x[3] === '1000') ? 1 : 0] };
    }
    if (/^Write (each|the) (fraction|decimal|number|one|it)/.test(q) || /^Write it as a fraction\.$/.test(q)) {
      const rows = f.split(/\s{2,}/).map((t) => t.replace(/ = \[\]$/, '')), out = [];
      let maxk = 0, mixed = 0, n3 = 0;
      for (const l of rows) {
        let x;
        if ((x = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(l))) { const k = x[3].length - 1; maxk = Math.max(maxk, k); if (k === 3) n3++; if (x[1]) mixed = 1; out.push(dstr(+(x[1] || 0) * 10 ** k + +x[2], k)); }
        else if ((x = /^(?:(\d+) and )?(\d+) (tenths?|hundredths?|thousandths?)$/.exec(l))) { const k = DW[x[3]]; maxk = Math.max(maxk, k); if (k === 3) n3++; if (x[1]) { mixed = 1; H.ok(/decimal/.test(q), 'fractions_frames: a whole part only for a decimal answer'); } if (/decimal/.test(q)) out.push(dstr(+(x[1] || 0) * 10 ** k + +x[2], k)); else out.push(x[2], String(10 ** k)); }
        else if ((x = /^0\.(\d+)$/.exec(l))) { const k = x[1].length; maxk = Math.max(maxk, k); if (k === 3) n3++; out.push(String(Number(x[1])), String(10 ** k)); }
        else H.ok(false, 'fractions_frames: conv row ' + l);
      }
      return { answer: out, score: [mixed, maxk, n3] };
    }
    H.ok(false, 'fractions_frames: a known frame: ' + q + ' | ' + f);
    return { answer: [], score: [0] };
  }
};

const G7 = { fdec: ['G4', 'G5'], part: ['G3', 'G4'], partalt: ['G3', 'G4'], sumdec: ['G4', 'G5'], expand: ['G4', 'G5'], toword: ['G5'], fromword: ['G5'], pvnum: ['G3', 'G4', 'G5'], th: ['G3', 'G4'], conv: ['G3', 'G4', 'G5'], digpick: ['G5'] };
const N7 = { fdec: 4, part: 3, partalt: 2, sumdec: 4, expand: 3, toword: 3, fromword: 3, pvnum: 4, th: 2, conv: 4, digpick: 3 };
const params = {
  fractions_frames: Object.keys(G7).map((k) => ({ form: k, grades: G7[k] }))
    .concat([{ form: 'fdec', ask: 'write' }, { form: 'fdec', ask: 'make', tier: 3 }, { form: 'partalt', dec: 1 }, { form: 'expand', ask: 'write' }, { form: 'th', rows: 1 },
      { form: 'conv', kind: 'd2f' }, { form: 'conv', kind: 'w2d' }, { form: 'conv', kind: 'w2f' }, { form: 'conv', rows: 1, tier: 3 }, { form: 'digpick', nch: 2 }].map((x) => Object.assign(x, { grades: G7[x.form].slice(-1) })))
    .concat([].concat(...Object.keys(G7).map((k) => Array.from({ length: N7[k] }, (x, i) => ({ form: k, tier: i, grades: G7[k].slice(-1) })))))
    // every conversion kind at every tier, with the 2-row hint the lessons use (the ladder walks all tiers)
    .concat([].concat(...['f2d', 'd2f', 'w2d', 'w2f'].map((kind) => [0, 1, 2, 3].map((tier) => ({ form: 'conv', kind, rows: 2, tier, grades: ['G3', 'G5'] })))))
};
const pages = [[[{ type: 'fractions_frames', params: { grade: 'G4', form: 'part' } }, { type: 'fractions_frames', params: { grade: 'G5', form: 'digpick' } }], { count: 6, level: 'mixed' }]];

module.exports = { strand: 'fractions7', solve: require('./fractions_test.js').withWords(solve), params, pages };
