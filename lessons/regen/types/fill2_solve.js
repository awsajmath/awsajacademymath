// Independent solvers for lessons/regen/types/fill2.js (fl_arrows, fl_bundles, fl_fifties, fl_hidden, fl_addc), run by
// lessons/regen/regen_test.js. Each works the answer out from the prompt, the story, the frame and the picture only.
'use strict';
const num = (s) => Number(String(s).replace(/,/g, ''));
const fmt = (n) => Number(n).toLocaleString('en-US');
const digits = (n) => String(Math.round(n)).length;
const lead = (n) => +String(Math.round(n))[0];

const solve = {
  fl_arrows(p, H) {
    const pic = p.picture;
    const ticks = [...pic.matchAll(/data-tick="([\d.]+)"/g)].map((m) => +m[1]);
    const labs = [...pic.matchAll(/<text data-label="([\d.]+)"[^>]*>([\d,]+)<\/text>/g)].map((m) => ({ x: +m[1], v: num(m[2]) }));
    const arrows = [...pic.matchAll(/data-arrow="([\d.]+)"/g)].map((m) => +m[1]);
    H.ok(ticks.length >= 3 && labs.length >= 2 && arrows.length >= 1, 'fl_arrows: a number line with labels and arrows');
    const L0 = labs[0], L1 = labs[1], per = (L1.v - L0.v) / (L1.x - L0.x), val = (x) => L0.v + (x - L0.x) * per;
    H.ok(labs.every((l) => Math.abs(val(l.x) - l.v) < 1e-6), 'fl_arrows: the labels fit one even scale');
    const gaps = ticks.slice(1).map((x, i) => x - ticks[i]);
    H.ok(gaps.every((g) => Math.abs(g - gaps[0]) < 1e-6), 'fl_arrows: equal intervals');
    const iv = Math.round(gaps[0] * per), first = val(ticks[0]), last = val(ticks[ticks.length - 1]);
    const est = p.prompt === 'Estimate the numbers the arrows point to.';
    const vals = arrows.map((x) => val(x));
    vals.forEach((v, i) => {
      const k = (arrows[i] - ticks[0]) / gaps[0];
      H.ok(est ? Math.abs(k - Math.floor(k) - 0.5) < 1e-6 : Math.abs(k - Math.round(k)) < 1e-6, 'fl_arrows: ' + (est ? 'each arrow is halfway between 2 marks' : 'each arrow is on a mark'));
      H.ok(Math.abs(v - Math.round(v)) < 1e-6, 'fl_arrows: whole numbers');
    });
    const known = ['Write the number.', 'Write the number at the arrow.', 'Estimate the numbers the arrows point to.', '1. Complete. 2. Write the number.'];
    H.ok(known.indexOf(p.prompt) >= 0 || /^(\w+) draws an arrow on the number line\. What is \1\u2019s number\?$/.test(p.prompt), 'fl_arrows: a known question');
    if (!est) H.ok(arrows.length === 1, 'fl_arrows: one arrow');
    let answer = vals.map((v) => fmt(Math.round(v)));
    if (p.prompt === '1. Complete. 2. Write the number.') { H.ok(/Each interval is/.test(pic), 'fl_arrows: the interval sentence'); answer = [fmt(iv)].concat(answer); }
    return { answer, score: [first !== 0 ? 1 : 0, lead(iv) !== 1 ? 1 : 0, digits(iv)] };
  },
  fl_bundles(p, H) {
    const pic = p.picture;
    let tens, ones;
    if (/^Count the straws/.test(p.prompt)) {
      const bundles = [...pic.matchAll(/<g data-part="bundle">(.*?)<\/g>/g)];
      H.ok(bundles.every((b) => (b[1].match(/<rect /g) || []).length === 11), 'fl_bundles: each bundle has 10 straws and a band');
      tens = bundles.length; ones = (pic.match(/data-straw/g) || []).length;
    } else if (p.prompt === 'Count the groups of ten. Count the ones.') {
      const groups = [...pic.matchAll(/<g data-part="group">(.*?)<\/g>/g)];
      H.ok(groups.every((g) => (g[1].match(/<circle /g) || []).length === 10), 'fl_bundles: each group has 10');
      tens = groups.length; ones = (pic.match(/data-one/g) || []).length;
    } else {
      H.ok(p.prompt === 'Circle groups of ten. Count.', 'fl_bundles: a known question');
      const all = (pic.match(/data-one/g) || []).length; tens = Math.floor(all / 10); ones = all % 10;
    }
    const tot = 10 * tens + ones;
    H.ok(tens >= 1, 'fl_bundles: at least 1 ten');
    let answer;
    if (p.frame === '[] groups of 10\n[] straws') { H.ok(ones === 0, 'fl_bundles: only bundles'); answer = [String(tens), fmt(tot)]; }
    else if (p.frame === '[] straws') answer = [fmt(tot)];
    else { H.ok(p.frame === '[] tens and [] ones\n[] in all', 'fl_bundles: the frame'); answer = [String(tens), String(ones), fmt(tot)]; }
    return { answer, score: [tens <= 2 ? 0 : tens <= 5 ? 1 : tens <= 10 ? 2 : 3] };
  },
  fl_fifties(p, H) {
    const coins = (p.picture.match(/data-coin="50"/g) || []).length, boxes = (p.picture.match(/data-box="50"/g) || []).length;
    let m;
    if (p.prompt === 'How much money?') H.ok(coins >= 2 && boxes === 0 && p.frame === '[] dirhams', 'fl_fifties: 50 dh coins');
    else {
      m = /^Each box has 50 (\w+)\. Count in 50s\. How many (\w+)\?$/.exec(p.prompt);
      H.ok(!!m && m[1] === m[2] && boxes >= 2 && coins === 0, 'fl_fifties: boxes of 50');
      const f = p.frame.split(', ');
      H.ok(p.frame === 'There are [] ' + m[1] + '.' || (f[f.length - 1] === '[] ' + m[1] && f.slice(0, -1).every((x, i) => num(x) === 50 * (i + 1)) && f.length === boxes), 'fl_fifties: the frame');
    }
    const n = coins + boxes;
    return { answer: [fmt(50 * n)], score: [n <= 4 ? 0 : n <= 7 ? 1 : n <= 12 ? 2 : 3] };
  },
  fl_hidden(p, H) {
    let m = /^The number is (\d+)\. Some pieces are hidden\. Find the hidden pieces\.$/.exec(p.prompt), n, have;
    const cnt = (re) => (p.picture.match(re) || []).length;
    if (m) { n = +m[1]; have = [cnt(/data-part="flat"/g), cnt(/data-part="rod"/g), cnt(/data-part="cube"/g)]; }
    else if ((m = /^(\w+) wants to make (\d+)\. \1 has these counters\. What counters are missing\?$/.exec(p.prompt))) { n = +m[2]; have = [cnt(/data-v="100"/g), cnt(/data-v="10"/g), cnt(/data-v="1"/g)]; }
    else {
      m = /^(\w+) wants to make (\d+)\. \1 has (\d+) hundreds?, (\d+) tens? and (\d+) ones?\. What counters are missing\?$/.exec(p.prompt);
      H.ok(!!m, 'fl_hidden: a known question'); n = +m[2]; have = [+m[3], +m[4], +m[5]];
    }
    H.ok(p.frame === '[] hundreds\n[] tens\n[] ones', 'fl_hidden: the frame');
    const d = [Math.floor(n / 100), Math.floor(n / 10) % 10, n % 10], miss = d.map((x, i) => x - have[i]);
    H.ok(n >= 100 && n <= 999 && miss.every((x) => x >= 0), 'fl_hidden: each place has enough');
    return { answer: miss.map(String), score: [n >= 500 ? 1 : 0, miss.indexOf(0) >= 0 ? 1 : 0] };
  },
  fl_addc(p, H) {
    const m = /^Add (\d) counters to the (ones|tens|hundreds|thousands|ten thousands|hundred thousands)\. What is the number now\?$/.exec(p.prompt);
    H.ok(!!m, 'fl_addc: the question');
    const cols = [...p.picture.matchAll(/<g data-col="(\d)">(.*?)<\/g>/g)].map((g) => (g[2].match(/<circle /g) || []).length);
    H.ok(cols.length === 4 || cols.length === 6, 'fl_addc: a 4 or 6 column chart');
    H.ok(cols.length === 4 ? /Th<\/text>/.test(p.picture) : /Thousands<\/text>/.test(p.picture) && />Ones<\/text>/.test(p.picture), 'fl_addc: the column names');
    const place = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands'].indexOf(m[2]);
    H.ok(place < cols.length, 'fl_addc: the column is in the chart');
    const n = cols.reduce((s, c) => s * 10 + c, 0), add = +m[1], col = cols[cols.length - 1 - place];
    return { answer: [fmt(n + add * Math.pow(10, place))], score: [cols.length, col + add > 9 ? 1 : 0, col === 0 ? 1 : 0] };
  },
  fl_rods(p, H) {
    const rods = [...p.picture.matchAll(/<g data-part="rod">(.*?)<\/g>/g)];
    H.ok(rods.every((g) => (g[1].match(/<line /g) || []).length === 9), 'fl_rods: each rod is a ten');
    const T = rods.length, h = Math.floor(T / 10), left = T % 10;
    let answer;
    if (p.prompt === '10 tens make 100. Count the tens. How many groups of 100?') {
      H.ok(p.frame === 'There are [] tens.\n[] tens = [] groups of 100' && left === 0 && h >= 2, 'fl_rods: whole hundreds');
      return { answer: [T, T, h].map(String), score: [h <= 3 ? 0 : h <= 6 ? 1 : 2] };
    }
    if (p.prompt === 'Count the tens. How many groups of 100 can you make?') { H.ok(p.frame === '[] tens\n[] ' + (h === 1 ? 'group' : 'groups') + ' of 100 and [] tens left', 'fl_rods: the frame'); answer = [T, h, left]; }
    else { H.ok(p.prompt === 'Count the tens. Make groups of 100. Complete.' && p.frame === '[] ' + (h === 1 ? 'hundred' : 'hundreds') + '\n[] tens left', 'fl_rods: the question and frame'); answer = [h, left]; }
    H.ok(h >= 1 && left >= 1, 'fl_rods: at least 1 hundred and some tens left');
    return { answer: answer.map(String), score: [T <= 13 ? 0 : T <= 19 ? 1 : T <= 29 ? 2 : 3] };
  },
  fl_blocks(p, H) {
    const cnt = (re) => (p.picture.match(re) || []).length;
    if (p.prompt === 'What is the number?') {
      const s = [cnt(/data-part="flat"/g), cnt(/data-part="rod"/g), cnt(/data-part="cube"/g)], n = 100 * s[0] + 10 * s[1] + s[2];
      return { answer: [String(n)], score: [(s[1] > 9 ? 1 : 0) + (s[2] > 9 ? 1 : 0)] };
    }
    H.ok(p.prompt === 'What is the number? Complete the part-whole model.', 'fl_blocks: a known question');
    const d = [0, 1, 2].map((i) => { const seg = p.picture.split('data-col="' + i + '"')[1].split('data-col=')[0].split('data-part="whole"')[0]; return (seg.match(/data-v="(\d+)"/g) || []).map((x) => +x.match(/\d+/)[0]); });
    H.ok(d[0].every((x) => x === 100) && d[1].every((x) => x === 10) && d[2].every((x) => x === 1), 'fl_blocks: counters in their columns');
    H.ok(/data-part="whole"/.test(p.picture) && /data-part="part3"/.test(p.picture) && slotsN(p.picture) === 4, 'fl_blocks: a part-whole model with 4 boxes');
    const parts = [100 * d[0].length, 10 * d[1].length, d[2].length], n = parts[0] + parts[1] + parts[2];
    return { answer: [n].concat(parts).map(String), score: [n >= 500 ? 1 : 0, Math.max(d[0].length, d[1].length, d[2].length) > 5 ? 1 : 0] };
  },
  pk_fitwords(p, H) {
    H.ok(p.prompt === 'Circle the words that fit.', 'pk_fitwords: the question');
    const W = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty'];
    const val = (x) => { let m; if ((m = /^1 ten and (\d) ones?$/.exec(x))) return 10 + +m[1]; if (/^\d+$/.test(x)) return +x; const i = W.indexOf(x.toLowerCase()); H.ok(i >= 0, 'pk_fitwords: a number word'); return i; };
    const m = /^(.+)[ \n]is ___ (.+)\.$/.exec(p.frame);
    H.ok(!!m, 'pk_fitwords: the sentence');
    const a = val(m[1]), b = val(m[2]), rel = a === b ? 'equal to' : a > b ? 'greater than' : 'less than';
    return { answer: rel, correct: [p.choices.items.indexOf(rel)], score: [/ten and/.test(m[1]) ? 2 : Math.max(a, b) > 10 ? 1 : 0] };
  }
};
const slotsN = (pic) => (pic.match(/data-slot="/g) || []).length;

function extra(H, R) {
  for (const t of Object.keys(solve)) {
    const demo = R.TYPES[t].demo || [];
    H.ok(demo.length >= 1, t + ': has demo entries from real lesson problems');
    for (const d of demo) {
      const p = R.build(t, d.params, d.values), s = solve[t](p, H);
      H.ok(JSON.stringify([].concat(s.answer)) === JSON.stringify(p.answer.split(', ')) && !!d.src, t + ' demo ' + d.label + ': answer is correct, names its lesson');
    }
  }
}

module.exports = {
  solve, extra,
  PARAMS: {
    fl_arrows: [{ q: 'write', tier: 1 }, { q: 'est', arrows: 3, labels: 'mid', tier: 1, grades: 'G2 G3' }, { q: 'est', arrows: 2, labels: 'mid', tier: 2, grades: 'G3' },
      { q: 'iv', tier: 2, grades: 'G2' }, { q: 'at', tier: 2, grades: 'G4' }, { q: 'name', tier: 2, grades: 'K' }],
    fl_bundles: [{ form: 'bundles', tier: 1 }, { form: 'count', tier: 2, grades: 'G1' }, { form: 'apples', tier: 1, grades: 'K' }, { form: 'loose', tier: 1, grades: 'K' }],
    fl_fifties: [{ form: 'box', tier: 1 }, { form: 'box', frame: 'list', tier: 1 }, { form: 'coins', tier: 2 }],
    fl_hidden: [{ form: 'blocks', tier: 1, grades: 'G2' }, { form: 'counters', tier: 1, grades: 'G3' }, { form: 'text', tier: 1, grades: 'G3' }],
    fl_addc: [{ tier: 1 }, { tier: 2 }],
    fl_rods: [{ form: 'how', tier: 1 }, { form: 'make', tier: 1 }, { form: 'ten', tier: 1 }],
    fl_blocks: [{ form: 'blocks', tier: 1 }, { form: 'pwm', tier: 1 }],
    pk_fitwords: [{ tier: 1 }]
  }
};
