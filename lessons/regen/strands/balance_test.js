// Checker for the balance types (lessons/regen/strands/balance.js): which is heavier / lighter, how many cubes balance.
//   node lessons/regen/strands/balance_test.js [runs]   (runs lessons/regen/strands_test.js on this strand, plus the checks below)
// Every answer is READ FROM THE PICTURE here: each balance's beam (its lower end is the heavier side), the object on
// each pan (data-obj), the cubes in each pan or tower (counted), the "N cubes" label under a plank (it must match the
// tower). Never the engine's values. The words must agree with the picture: the sentence names the two objects on the
// balance, the frame names the object on the level balance. Pictures must be honest: a balance tips toward the heavier
// object (everyday weights, 2 or more steps apart), a count balance is level, two linked balances share one object.
'use strict';
const WT = require('./balance.js').util.WT;

// every <g ATTR="..."> ... </g> block (balanced), with its attribute value
function groups(svg, attr) {
  const s = String(svg), out = [], re = new RegExp('<g ' + attr + '="([^"]*)"', 'g');
  let m;
  while ((m = re.exec(s))) {
    let depth = 0, j = m.index;
    const r2 = /<g\b|<\/g>/g; r2.lastIndex = m.index;
    let k;
    while ((k = r2.exec(s))) { if (k[0] === '</g>') depth--; else depth++; if (depth === 0) { j = r2.lastIndex; break; } }
    out.push({ v: m[1], s: s.slice(m.index, j) });
  }
  return out;
}
// one balance (or plank): { tip, left: {obj, cubes}, right: {...}, plank, label }
function readBalance(g) {
  const pans = {};
  groups(g, 'data-pan').forEach((p) => {
    const objs = [...p.s.matchAll(/data-obj="(\w+)"/g)].map((m) => m[1]);
    pans[p.v] = { obj: objs[0] || null, nobj: objs.length, cubes: (p.s.match(/data-cube="1"/g) || []).length };
  });
  const bm = /<line data-beam="1" x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"/.exec(g);
  const plank = /data-plank="1"/.test(g);
  let tip = 'level';
  if (bm) { const y1 = +bm[2], y2 = +bm[4]; tip = y1 > y2 + 1 ? 'left' : y2 > y1 + 1 ? 'right' : 'level'; }
  const lab = /<text[^>]*data-lab="1"[^>]*>(\d+) cubes?<\/text>/.exec(g);
  return { tip, left: pans.left, right: pans.right, plank, beam: !!bm, label: lab ? +lab[1] : null };
}
function readAll(svg) {
  const lets = groups(svg, 'data-letter');
  if (lets.length) return lets.map((l) => Object.assign({ letter: l.v }, readBalance(groups(l.s, 'data-part')[0].s)));
  return groups(svg, 'data-part').filter((g) => g.v === 'balance').map((g) => readBalance(g.s));
}
// heavier first: [heavy, light] for one balance or plank
function order(H, b, what) {
  const L = b.left && b.left.obj, R = b.right && b.right.obj;
  if (b.plank) {
    H.ok(b.left.nobj === 1 && b.right.nobj === 0, what + ': an object on the plank, cubes beside it');
    H.ok(!b.beam && b.left.cubes === 0 && b.label === b.right.cubes && b.right.cubes >= 1, what + ': a level plank, its label matches the tower');
    return { n: b.right.cubes, obj: L };
  }
  H.ok(b.left && b.right && b.left.nobj === 1 && b.right.nobj === 1 && !b.left.cubes && !b.right.cubes, what + ': one object on each side');
  H.ok(b.tip !== 'level', what + ': the balance tips');
  const hv = b.tip === 'left' ? L : R, lt = b.tip === 'left' ? R : L;
  H.ok(WT[hv] - WT[lt] >= 2, what + ': honest: the heavier side is down (' + hv + ' > ' + lt + ')');
  return { pair: [hv, lt] };
}
const FORM = (p) => (p.line ? 2 : p.choices && p.choices.style === 'circle' ? 1 : 0);

const solve = {
  bal_heavy(p, H) {
    const what = 'bal_heavy', bs = readAll(p.picture), heavy = /heavi/.test(p.prompt) || FORM(p) === 1;
    let ranked; // objects heaviest first
    if (bs.every((b) => b.plank)) {
      H.ok(bs.length === (FORM(p) === 2 ? 3 : 2), what + ': two planks (three for Harder)');
      const r = bs.map((b) => order(H, b, what)).sort((a, b) => b.n - a.n);
      H.ok(new Set(r.map((x) => x.n)).size === r.length && r.every((x, i) => !i || r[i - 1].n - x.n >= 2), what + ': the cube numbers differ by 2 or more');
      H.ok(r.every((x, i) => !i || WT[r[i - 1].obj] >= WT[x.obj]), what + ': honest: more cubes for the heavier object (never for a lighter one)');
      ranked = r.map((x) => x.obj);
    } else if (bs.length === 2) {
      H.ok(FORM(p) === 2, what + ': two balances only on the writing line');
      const a = order(H, bs[0], what).pair, b = order(H, bs[1], what).pair;
      const shared = a.filter((x) => b.includes(x));
      H.ok(shared.length === 1, what + ': the two balances share one object (the link)');
      ranked = a[1] === b[0] ? [a[0], a[1], b[1]] : b[1] === a[0] ? [b[0], b[1], a[1]] : null;
      H.ok(!!ranked, what + ': the two balances make one order');
      ranked = ranked || a;
    } else {
      H.ok(bs.length === 1, what + ': one balance');
      ranked = order(H, bs[0], what).pair;
    }
    const f = FORM(p), score = [f];
    if (f === 2) {
      H.ok(/^Which is the (heaviest|lightest)\? Write it\.$/.test(p.prompt), what + ': Harder asks for the heaviest or lightest');
      const want = /heaviest/.test(p.prompt) ? ranked[0] : ranked[ranked.length - 1], most = /heaviest/.test(p.prompt) ? 'heaviest' : 'lightest';
      const ways = [want, 'the ' + want, 'The ' + want + ' is the ' + most + '.'];
      return { answer: [want], value: (s) => ways.includes(s), score };
    }
    if (f === 1) {
      const c = p.choices, x = /^The (\w+) is$/.exec(c.pre || ''), y = /^than the (\w+)\.$/.exec(c.post || '');
      H.ok(x && y && c.items.join() === 'heavier,lighter', what + ': a printed sentence with heavier / lighter');
      H.ok(x && y && ranked.includes(x[1]) && ranked.includes(y[1]) && x[1] !== y[1], what + ': the sentence names the two objects on the balance');
      const w = x && ranked.indexOf(x[1]) < ranked.indexOf(y[1]) ? 'heavier' : 'lighter';
      return { answer: [w], right: c.items.indexOf(w), score };
    }
    const lighter = /lighter/.test(p.prompt);
    H.ok(/\b(heavier|lighter)\b/.test(p.prompt), what + ': Easier asks for the heavier or lighter one');
    const want = 'the ' + (lighter ? ranked[1] : ranked[0]);
    const items = p.choices.items;
    H.ok(items.length === 3 && items[2] === 'the same' && items.includes('the ' + ranked[0]) && items.includes('the ' + ranked[1]), what + ': the two objects, then "the same"');
    const i = items.indexOf(want);
    return { answer: ['ABC'[i]], right: i, score };
  },
  bal_count(p, H) {
    const what = 'bal_count', bs = readAll(p.picture);
    H.ok(bs.length === 1, what + ': one balance');
    const b = bs[0], sides = [b.left, b.right];
    H.ok(b.tip === 'level', what + ': the balance is level');
    const cs = sides.find((x) => x && x.cubes > 0), os = sides.find((x) => x && x.obj);
    H.ok(!!cs && !!os && cs !== os && os.cubes === 0 && cs.nobj === 0, what + ': an object on one side, cubes on the other');
    H.ok(b.label == null, what + ': no cube label (it would give the answer)');
    const n = cs ? cs.cubes : 0;
    if (/balances \[\] cubes/.test(p.frame)) H.ok(p.frame === 'The ' + os.obj + ' balances [] cubes.', what + ': the frame names the object');
    if (p.choices) {
      const i = p.choices.items.indexOf(String(n));
      H.ok(p.choices.items.length === 3 && i >= 0, what + ': 3 numbers to circle, one right');
      return { answer: [String(n)], right: i, score: [n] };
    }
    return { answer: [String(n)], score: [n] };
  }
};

const params = {
  bal_heavy: [
    { style: 'pka', q: 'Circle the heavier one.', grades: ['PK'] }, { style: 'pka', ask: 'lighter', q: 'Which is lighter?', grades: ['PK'] },
    { style: 'pkb', q: 'Find the heavier object.', grades: ['PK'] }, { style: 'pkb', ask: 'lighter', q: 'Circle the lighter object.', grades: ['PK'] },
    { style: 'k', q: 'Circle the heavier one.', grades: ['K', 'G1'] }, { style: 'k', ask: 'lighter', q: 'Circle the lighter object.', grades: ['K', 'G1'] },
    { style: 'k', q: 'Circle the word.', grades: ['K'] },
    { style: 'plank', q: 'Circle the heavier one.', grades: ['K'] }, { style: 'plank', ask: 'lighter', q: 'Circle the lighter one.', grades: ['K'] }
  ],
  bal_count: [
    { style: 'pkb', q: 'Count the cubes. The scale is balanced.', grades: ['PK'] }, { style: 'pkb', circ: 1, q: 'Count the cubes. Circle the number.', grades: ['PK'] },
    { style: 'k', fr: 'cubes', q: 'The scale is level. Count the cubes.', grades: ['K'] }, { style: 'k', fr: 'balances', q: 'Count the cubes.', grades: ['G1'] },
    { style: 'plank', fr: 'cubes', q: 'Count the cubes.', grades: ['K'] }
  ]
};
const pages = [
  [[{ type: 'bal_heavy', params: { grade: 'K', style: 'k', q: 'Circle the heavier one.' } }, { type: 'bal_count', params: { grade: 'K', style: 'k' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'bal_heavy', params: { grade: 'PK', style: 'pkb', q: 'Circle the heavier object.' } }], { count: 6, level: 'mixed' }]
];

// each lesson's own look: the stand color, the beam, the cube color
function extra(H, runs) {
  const R = H.R;
  for (let s = 1; s <= Math.max(5, runs / 6); s++) for (const lv of ['easier', 'same', 'harder']) {
    const k = R.generate('bal_heavy', { grade: 'K', style: 'k' }, lv, s).picture;
    H.ok(/fill="#9aa3ad"/.test(k) && /stroke-width="7"/.test(k), 'bal_heavy k: the K balance (blue-gray stand)');
    const a = R.generate('bal_heavy', { grade: 'PK', style: 'pka' }, lv, s).picture;
    H.ok(/fill="#888"/.test(a) && /data-beam="1"[^>]*stroke-width="6"/.test(a), 'bal_heavy pka: the PK balance (dark gray stand, thin beam)');
    const pl = R.generate('bal_heavy', { grade: 'K', style: 'plank' }, lv, s).picture;
    H.ok(/fill="#c98b4a"/.test(pl) && !/data-beam/.test(pl) && /fill="#e04f4f"/.test(pl), 'bal_heavy plank: the brown plank and its cube color');
    const c = R.generate('bal_count', { grade: 'PK', style: 'pkb' }, lv, s);
    H.ok(/fill="#888"/.test(c.picture) && /data-beam="1"[^>]*stroke-width="7"/.test(c.picture), 'bal_count pkb: the PK spring balance');
    // Same and Easier: one balance; Harder: two (or three planks)
    const n = readAll(R.generate('bal_heavy', { grade: 'G1', style: 'k' }, lv, s).picture).length;
    H.ok(n === (lv === 'harder' ? 2 : 1), 'bal_heavy: two balances only on Harder');
  }
}

module.exports = { strand: 'balance', strandId: 'measurement', solve, params, pages, extra, storyNoName: true, readAll };

if (require.main === module) {
  const cp = require('child_process'), path = require('path');
  const r = cp.spawnSync('node', [path.join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'balance'], { stdio: 'inherit' });
  process.exit(r.status);
}
