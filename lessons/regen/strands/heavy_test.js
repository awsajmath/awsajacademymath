// Checker for heavier / lighter WITHOUT a balance (lessons/regen/strands/heavy.js): hv_pics (two or three pictures,
// "Circle the heavy one.") and hv_hands (a child holding one thing in each hand, "Which is heavier?").
//   node lessons/regen/strands/heavy_test.js [runs]   (runs lessons/regen/strands_test.js on this strand, plus the checks below)
// Every answer is READ FROM THE PICTURE here, never from the engine's values: each thing drawn is a
// <g data-obj="i" data-kind="melon"> group; its kind is ranked on this file's own heavy-to-light lists (Tim's K list and
// the PK lessons' things). In the hands picture the two arms (data-arm lines) say which hand is down, and each thing
// belongs to the hand on its side of the child; the list must agree with the hands (an honest picture). A big-but-light
// pair (Harder A) is read from the drawn scales: the light thing is drawn about twice as big. The circled picture must
// be the only right one, and the words must agree with the picture ("heaviest" for 3 things, "Big or heavy?" exactly
// when the bigger thing is the light one).
'use strict';

// Tim's lists, heavy to light (rank 0 is the heaviest); 'gift' is an empty box
const LIST = {
  k: ['car', 'melon', 'bucket', 'book', 'can', 'apple', 'crayon', 'clip', 'balloon'],
  pk: ['suitcase', 'melon', 'bucket', 'brick', 'stone', 'book', 'apple', 'teddy', 'key', 'gift', 'letter', 'leaf', 'feather', 'balloon']
};
const NAMES = { k: { bucket: 'bucket of water' }, pk: { bucket: 'bucket of apples', gift: 'big box' } };
const EASY = { k: 5, pk: 7 }, FAR = 3, BIG = 1.8;

function objects(svg) {
  return [...String(svg).matchAll(/<g data-obj="(\d+)" data-kind="(\w+)" data-lib="(\w+)" transform="translate\(([-\d.]+),([-\d.]+)\) scale\(([\d.]+)\)">/g)]
    .map((m) => ({ i: +m[1], kind: m[2], lib: m[3], tx: +m[4], ty: +m[5], k: +m[6] }));
}
const viewW = (svg) => +/viewBox="0 0 ([\d.]+) /.exec(svg)[1];
// real weights in kg (22 Dec audit: a stone was "heavier" than a suitcase): the right one weighs at least twice the next one
const KG = { car: 1200, suitcase: 12, melon: 6, bucket: 5, brick: 2.5, stone: 2.2, book: 0.9, can: 0.4, teddy: 0.3, apple: 0.18, key: 0.03, gift: 0.05, crayon: 0.01, letter: 0.01, clip: 0.001, leaf: 0.001, feather: 0.0005, balloon: 0.002 };
const rank = (L, kind) => LIST[L].indexOf(kind);
const nameOf = (L, kind) => 'the ' + (NAMES[L][kind] || kind);

// the things in order, ranked; the one the question asks for; the gap to the next one
function ranked(H, p, what, objs, L, light) {
  H.ok(objs.length >= 2 && objs.length <= 3 && objs.every((o, i) => o.i === i && o.lib === L), what + ': 2 or 3 things drawn, one look');
  for (let i = 1; i < objs.length; i++) H.ok(objs[i].tx > objs[i - 1].tx, what + ': the things in a row, left to right');
  const rs = objs.map((o) => rank(L, o.kind));
  H.ok(rs.every((r) => r >= 0), what + ': every thing is on the heavy-to-light list');
  H.ok(new Set(rs).size === rs.length, what + ': no two things the same');
  const order = rs.map((r, i) => i).sort((a, b) => light ? rs[b] - rs[a] : rs[a] - rs[b]);
  const best = order[0], gap = Math.abs(rs[order[1]] - rs[best]);
  H.ok(gap >= FAR, what + ': the right one is far from the next one on the list (3 places or more)');
  const kg = objs.map((o) => KG[o.kind]), others = kg.filter((x, i) => i !== best);
  H.ok(light ? others.every((x) => x >= 2 * kg[best]) : others.every((x) => kg[best] >= 2 * x), what + ': really the ' + (light ? 'lightest' : 'heaviest') + ' (real weights)');
  if (objs.length === 3) H.ok(Math.abs(rs[order[2]] - rs[order[1]]) >= 2, what + ': 3 things: the other two are 2 places apart or more');
  return { rs, best, gap };
}
// Harder A: the light one is drawn about twice as big as the heavy one
function trapOf(objs, rs) {
  if (objs.length !== 2) return false;
  const light = rs[0] > rs[1] ? 0 : 1, heavy = 1 - light;
  return objs[light].k >= objs[heavy].k * BIG;
}
function sameSize(objs) { return objs.every((o) => Math.abs(o.k - objs[0].k) < 0.01); }

const solve = {
  hv_pics(p, H) {
    const what = 'hv_pics', pic = p.picture, objs = objects(pic), L = objs.length && objs[0].lib === 'k' ? 'k' : 'pk';
    H.ok((L === 'k') === (p.grade === 'K'), what + ': the K drawings in K, the PK drawings in PK');
    const m = /^(Big or heavy\? )?Circle the (heavy|light|heaviest|lightest) one\.$/.exec(p.prompt);
    H.ok(!!m, what + ': the lesson\'s words');
    const light = !!m && /^light/.test(m[2]), n = objs.length;
    const { rs, best, gap } = ranked(H, p, what, objs, L, light);
    H.ok(!!m && /est$/.test(m[2]) === (n === 3), what + ': "heaviest" for 3 things, "heavy" for 2');
    const trap = trapOf(objs, rs);
    H.ok(!!m && !!m[1] === trap, what + ': "Big or heavy?" exactly when the light one is drawn bigger');
    if (!trap) H.ok(sameSize(objs), what + ': no size trap: every thing at the same size');
    // the choices: the letters by the pictures (K boxes, the PK spring lesson's circled letters), else the things themselves
    const letters = [...pic.matchAll(/<text[^>]*>([A-C])<\/text>/g)].map((x) => x[1]), ch = p.choices;
    H.ok(ch && ch.style === 'picture' && ch.items.length === n, what + ': circle the picture: one choice per thing drawn');
    if (letters.length) H.ok(letters.join('') === 'ABC'.slice(0, n) && ch.items.join('') === letters.join(''), what + ': the letters by the pictures are the choices');
    else ch.items.forEach((it, i) => H.ok(it === nameOf(L, objs[i].kind) + ' (' + (n === 3 ? ['left', 'middle', 'right'] : ['left', 'right'])[i] + ')', what + ': each choice names its picture and where it is'));
    if (L === 'k') H.ok(letters.length === n && !/data-letter/.test(pic), what + ': K: the letters under the boxes');
    const lv = n === 3 || trap ? 2 : gap >= EASY[L] ? 0 : 1;
    return { answer: [ch.items[best]], right: best, score: [lv] };
  },
  hv_hands(p, H) {
    const what = 'hv_hands', pic = p.picture, objs = objects(pic), ch = p.choices;
    H.ok(objs.every((o) => o.lib === 'pk'), what + ': the PK drawings');
    const arms = [...pic.matchAll(/<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"[^>]*data-arm="(left|right)"/g)].map((x) => ({ side: x[5], x: +x[3], y: +x[4] }));
    if (!arms.length) {
      // Harder B: 3 things in a row, no hands
      const m = /^Circle the (heaviest|lightest)\.$/.exec(p.prompt);
      H.ok(!!m && objs.length === 3, what + ': no hands: 3 things, "Circle the heaviest."');
      const light = !!m && m[1] === 'lightest', { best } = ranked(H, p, what, objs, 'pk', light);
      H.ok(sameSize(objs) && !/data-arrow/.test(pic), what + ': 3 things: the same size, no arrow');
      ch.items.forEach((it, i) => H.ok(it === nameOf('pk', objs[i].kind) + ' (' + ['left', 'middle', 'right'][i] + ')', what + ': each choice names its picture and where it is'));
      return { answer: [ch.items[best]], right: best, score: [2] };
    }
    const m = /^(Big or heavy\? )?Which is (heavier|lighter)\?$/.exec(p.prompt);
    H.ok(!!m, what + ': the lesson\'s words');
    const light = !!m && m[2] === 'lighter';
    H.ok(arms.length === 2 && arms[0].side === 'left' && arms[1].side === 'right' && arms[0].x < arms[1].x, what + ': two arms, left and right');
    const down = arms[0].y > arms[1].y ? 0 : 1;
    H.ok(Math.abs(arms[0].y - arms[1].y) >= 30, what + ': one hand is clearly down');
    // each thing hangs from the hand on its side of the child
    const mid = viewW(pic) / 2;
    H.ok(objs.length === 2 && objs[0].tx < mid && objs[1].tx + 0 > mid - 1, what + ': one thing in each hand');
    const hand = objs.map((o) => (o.tx < mid ? 0 : 1));
    H.ok(hand[0] === 0 && hand[1] === 1, what + ': the first thing in the left hand, the second in the right');
    // an honest picture: the hand that is down holds the thing that is heavier on the list
    const rs = objs.map((o) => rank('pk', o.kind));
    H.ok(rs.every((r) => r >= 0) && rs[down] < rs[1 - down] && rs[1 - down] - rs[down] >= FAR, what + ': the heavy thing (on the list) pulls its hand down');
    const right = light ? 1 - down : down;
    const trap = objs[1 - down].k >= objs[down].k * BIG;
    H.ok(!!m && !!m[1] === trap, what + ': "Big or heavy?" exactly when the big thing is in the hand that is up');
    if (!trap) H.ok(sameSize(objs), what + ': no size trap: both things at the same size');
    const ar = /<g data-arrow="1"><line x1="([-\d.]+)"/.exec(pic);
    if (ar) H.ok(down === 0 ? +ar[1] < arms[0].x : +ar[1] > arms[1].x, what + ': the red arrow is beside the hand that is down');
    H.ok(ch && ch.style === 'picture' && ch.items.length === 2, what + ': circle the picture');
    ch.items.forEach((it, i) => H.ok(it === nameOf('pk', objs[i].kind) + ' (' + ['left', 'right'][i] + ')', what + ': each choice names its picture and its side'));
    const lv = trap ? 2 : ar ? 0 : 1;
    return { answer: [ch.items[right]], right, score: [lv] };
  }
};

const params = {
  hv_pics: [{ look: 'k', ask: 'heavy', grades: ['K'] }, { look: 'k', ask: 'light', grades: ['K'] }, { look: 'pk', ask: 'heavy', grades: ['PK'] },
    { look: 'pkab', ask: 'heavy', grades: ['PK'] }, { look: 'pk', ask: 'light', grades: ['PK'] }],
  hv_hands: [{ ask: 'heavier' }, { ask: 'lighter' }]
};
const pages = [
  [[{ type: 'hv_pics', params: { grade: 'K', look: 'k', ask: 'heavy' } }], { count: 6, level: 'mixed' }],
  [[{ type: 'hv_hands', params: { grade: 'PK', ask: 'heavier' } }, { type: 'hv_pics', params: { grade: 'PK', look: 'pk', ask: 'heavy' } }], { count: 6, level: 'mixed' }]
];

// Tim's ladder: Harder mixes big-but-light and 3 things; Easier keeps the hands' red arrow, Same drops it
function extra(H, runs) {
  const R = H.R, kinds = (t, P) => { const s = new Set(); for (let i = 1; i <= 40; i++) s.add(R.generate(t, P, 'harder', i).meta.kind); return [...s].sort().join(' '); };
  H.ok(kinds('hv_pics', { grade: 'K', look: 'k', ask: 'heavy' }) === 'three trap', 'hv_pics: Harder mixes big-but-light and 3 things');
  H.ok(kinds('hv_hands', { grade: 'PK', ask: 'heavier' }) === 'three trap', 'hv_hands: Harder mixes big-but-light and 3 things');
  for (let s = 1; s <= Math.max(5, runs / 6); s++) {
    const e = R.generate('hv_hands', { grade: 'PK', ask: 'heavier' }, 'easier', s), sm = R.generate('hv_hands', { grade: 'PK', ask: 'heavier' }, 'same', s);
    H.ok(/data-arrow="1"/.test(e.picture) && !/data-arrow/.test(sm.picture), 'hv_hands: Easier keeps the red arrow, Same drops it');
    const gap = (q) => { const o = objects(q.picture).map((x) => rank('pk', x.kind)); return Math.abs(o[0] - o[1]); };
    H.ok(gap(e) >= EASY.pk && gap(sm) >= FAR && gap(sm) < EASY.pk, 'hv_hands: Easier a very far pair, Same a closer one');
    for (const lv of ['easier', 'same', 'harder']) {
      const k = R.generate('hv_pics', { grade: 'K', look: 'k' }, lv, s), pk = R.generate('hv_pics', { grade: 'PK', look: 'pk' }, lv, s);
      H.ok(!/<text/.test(pk.picture), 'PK: no words or letters in the picture');
      H.ok(/data-key="1"/.test(k.meta.keyPicture) && !/data-key/.test(k.picture) && k.meta.keyPicture.lastIndexOf('</svg>') === k.meta.keyPicture.length - 6 &&
        k.meta.keyPicture.indexOf('data-key') > k.meta.keyPicture.lastIndexOf('</g>'), 'the key loops the right picture, on top; the student picture has no loop');
      H.ok(lv === 'harder' || k.prompt === 'Circle the heavy one.', 'Easier and Same keep the lesson\'s own words');
    }
  }
}

module.exports = { strand: 'heavy', strandId: 'measurement', solve, params, pages, extra, storyNoName: true };

if (require.main === module) {
  const cp = require('child_process'), path = require('path');
  const r = cp.spawnSync('node', [path.join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'heavy'], { stdio: 'inherit' });
  process.exit(r.status);
}
