// Independent solvers and bank checks for the story family (lessons/regen/types/story.js), run by regen_test.js.
// Each solver reads only the student-facing text (story, question, frame) and the picture, never p.values or p.meta.
'use strict';
const fs = require('fs'), path = require('path');

const nums = (s) => (String(s).match(/\d[\d,]*\d|\d/g) || []).map((x) => Number(x.replace(/,/g, '')));
const textOf = (p) => (p.story + ' ' + p.prompt).trim();
function lt(a, b) { for (let i = 0; i < Math.max(a.length, b.length); i++) { if ((a[i] || 0) < (b[i] || 0)) return true; if ((a[i] || 0) > (b[i] || 0)) return false; } return false; }

// words that say the amount goes up or down
const MORE = /\b(more|gets|finds|buys|brings?|loads|adds|joins?|comes?)\b/i;
const LESS = /\b(left|away|spends?|eats?|leaves?|takes|less|fewer|sells?|loses?)\b/i;

// bags of 10, boxes of 100, tens and ones, read from the words
function readGroups(text, H) {
  const size = {};
  const sing = (w) => w.toLowerCase().replace(/xes$/, 'x').replace(/s$/, '');
  // "Each bag has 10 dates." / "A box has 100 dates."
  const defs = [...text.matchAll(/\b(?:each|a|one) ([a-z]+) (?:has|holds) (10|100)\b/gi)];
  defs.forEach((m) => { size[sing(m[1])] = +m[2]; });
  const used = new Set(defs.map((m) => m.index + m[0].length - m[2].length));
  const PV = { hundred: 100, ten: 10, one: 1 };
  let n = 0, ok = true;
  const re = /\d[\d,]*/g;
  let m;
  while ((m = re.exec(text))) {
    if (used.has(m.index)) continue;
    const v = Number(m[0].replace(/,/g, '')), rest = text.slice(m.index + m[0].length);
    let w;
    if ((w = /^ ([a-z]+) of (10|100)\b/i.exec(rest))) { n += v * +w[2]; used.add(m.index + m[0].length + w[0].length - w[2].length); continue; }
    if ((w = /^ (?:full )?([a-z]+)/i.exec(rest)) && PV[sing(w[1])]) { n += v * PV[sing(w[1])]; continue; }
    if ((w = /^ (?:more|loose|extra|single)\b/i.exec(rest))) { n += v; continue; }
    if ((w = /^ ([a-z]+)/i.exec(rest)) && size[sing(w[1])]) { n += v * size[sing(w[1])]; continue; }
    ok = false;
  }
  H.ok(ok, 'story_tensones: every number in the story is read (groups, tens, ones or more)');
  return n;
}

function roundKind(n, place) {
  const below = n % place, down = n - below, a = below * 2 >= place ? down + place : down;
  const dd = Math.floor(below / (place / 10)), lead = Math.floor(n / place) % 10;
  return { a, kind: dd === 5 && lead !== 9 ? 1 : (a !== down && lead === 9 ? 2 : 0) };
}

const solve = {
  story_moreless(p, H) {
    const t = textOf(p), ns = nums(t);
    H.ok(ns.length === 2, 'story_moreless: the story gives the start number and the change');
    const n = ns[0], d = ns[1], more = MORE.test(t), less = LESS.test(t);
    H.ok(/^10*$/.test(String(d)), 'story_moreless: the change is 1, 10 or 100');
    H.ok(more !== less, 'story_moreless: the words say more or less, not both');
    if (p.picture) H.ok(H.readBlocks(p.picture) === n, 'story_moreless: the picture shows the start number');
    const a = more ? n + d : n - d, dig = Math.floor(n / d) % 10, cross = more ? dig === 9 : dig === 0;
    return { answer: [H.fmt(a)], score: [H.digits(n), cross ? 1 : 0, n] };
  },
  story_compare(p, H) {
    const m = /^([\d,]+) \[\] ([\d,]+)$/.exec(p.frame), a = H.num(m[1]), b = H.num(m[2]);
    const sn = nums(p.story);
    H.ok(sn.length === 2 && sn[0] === a && sn[1] === b, 'story_compare: the story gives both numbers, in the order of the frame');
    H.ok(p.prompt === 'Write <, > or =.', 'story_compare: the question asks for the sign');
    H.ok(!/[<>=]/.test(p.story), 'story_compare: no sign in the story');
    const sa = String(a), sb = String(b);
    let pre = 0; if (sa.length === sb.length) while (sa[pre] === sb[pre]) pre++;
    return { answer: [a > b ? '>' : a < b ? '<' : '='], score: [Math.max(H.digits(a), H.digits(b)), sa.length === sb.length ? 1 : 0, pre] };
  },
  story_tensones(p, H) {
    const n = readGroups(textOf(p), H);
    H.ok(H.readBlocks(p.picture) === n, 'story_tensones: the blocks show the story number');
    return { answer: [H.fmt(n)], score: [H.digits(n), H.innerZero(n) ? 1 : 0, n] };
  },
  story_round(p, H) {
    const t = textOf(p), pm = /nearest ([\d,]+)\.$/.exec(p.prompt);
    H.ok(!!pm, 'story_round: the question names the place');
    const place = H.num(pm[1]), ns = nums(t.replace(/nearest [\d,]+\.$/, ''));
    H.ok(ns.length === 1, 'story_round: the story gives one number to round');
    const n = ns[0], r = roundKind(n, place);
    return { answer: [H.fmt(r.a)], score: [H.digits(n), r.kind] };
  }
};

const PARAMS = { story_moreless: [{}], story_compare: [{}], story_tensones: [{}], story_round: [{}] };

// ---------------------------------------------------------- every bank item
const RANGE = { PK: 10, K: 20, G1: 120, G2: 1000, G3: 10000, G4: 1000000, G5: 10000000 };
const UK = /—|–|\btest\b|\bTA\b|colour|favourite|centre|metre|litre|kilometre|grey|behaviour|neighbour|organis|realis|recognis|practise|travell|jewellery|\bmum\b|\bmaths\b|programme|cheque|theatre|aluminium|pyjama|tyre|storey|\bplough\b/i;
const SETTINGS = /Souq Waqif|Corniche|dhow|Katara|desert camp|camel|dates?\b|riyals?\b|school library|Aspire Park|National Day|falcon|Museum of Islamic Art|beach|soccer|library/i;

function extra(H, R) {
  const { ok } = H, story = require('./story.js'), dir = path.join(__dirname, '..', 'banks');
  const NAMES = R.kit.NAMES, nameRe = new RegExp('\\b(' + NAMES.join('|') + ')\\b');
  for (const type of Object.keys(PARAMS)) {
    const what = 'story bank ' + type, bank = JSON.parse(fs.readFileSync(path.join(dir, type + '.json'), 'utf8')), def = R.TYPES[type];
    ok(!!def, what + ': type is registered');
    if (!def) continue;
    ok(bank.type === type && def.base === bank.base && !!R.TYPES[bank.base], what + ': names its base type');
    ok(bank.items.length >= 12 && bank.items.length <= 15, what + ': 12 to 15 items');
    ok(new Set(bank.items.map((it) => it.id)).size === bank.items.length, what + ': ids are all different');
    ok(new Set(bank.items.map((it) => it.text)).size === bank.items.length, what + ': stories are all different');
    const scores = {};
    for (const it of bank.items) {
      const w = what + ' ' + it.id;
      ok(def.grades.indexOf(it.grade) >= 0 && [0, 1, 2].indexOf(it.band) >= 0, w + ': grade listed, band 0 to 2');
      // the base type's own build gives the bank's answer
      const b = R.build(bank.base, Object.assign({ grade: it.grade }, it.params || {}), it.values);
      ok(b.answer === it.answer, w + ': the base build gives the answer');
      // the story problem: same answer, and the independent solver works it out from the text
      const p = R.build(type, { grade: it.grade }, { id: it.id });
      const s = solve[type](p, H);
      ok(p.answer === it.answer && s.answer.join(', ') === it.answer, w + ': the solver gets the answer from the text');
      ok(p.steps.length === b.steps.length && JSON.stringify(p.boxes) === JSON.stringify(b.boxes) && p.picture === b.picture, w + ': same steps, boxes and picture as the base');
      (scores[it.grade] = scores[it.grade] || []).push({ band: it.band, score: s.score, id: it.id });
      // the text holds every number of the base problem, and not the answer
      const tn = nums(it.text), bn = nums(b.prompt + ' ' + b.frame);
      ok(bn.every((x) => tn.indexOf(x) >= 0), w + ': the text holds all the numbers needed');
      if (/^[<>=]$/.test(it.answer)) ok(!/[<>=]/.test(story.splitText(it.text).story), w + ': the text does not give the answer');
      else ok(tn.indexOf(H.num(it.answer)) < 0, w + ': the text does not give the answer');
      ok(Math.max(...tn, /^[<>=]$/.test(it.answer) ? 0 : H.num(it.answer)) <= RANGE[it.grade], w + ': numbers within the grade range');
      // wording
      ok(!UK.test(it.text), w + ': US spelling, no em dashes, no banned words');
      ok(nameRe.test(it.text), w + ': a Qatar name from the list');
      ok(SETTINGS.test(it.text) || /stickers|pages|pencils|crayons|shells|flags|balls|number|students/.test(it.text), w + ': a Qatar or school setting');
      ok(/\?$|\.$/.test(it.text) && it.text.match(/[^.?!]+[.?!]+/g).every((x) => x.trim().split(/\s+/).length <= 12), w + ': short sentences (12 words or fewer)');
    }
    // bands: each grade has bands 0, 1 and 2 (Same has at least 3 stories); a higher band is strictly harder
    for (const g of Object.keys(scores)) {
      const L = scores[g];
      ok([0, 1, 2].every((bd) => L.some((x) => x.band === bd)) && L.filter((x) => x.band === 1).length >= 3, what + ' ' + g + ': bands 0, 1, 2; Same has 3 or more stories');
      for (const x of L) for (const y of L) if (x.band < y.band) ok(lt(x.score, y.score), what + ' ' + g + ': band ' + x.band + ' is easier than band ' + y.band + ' (' + x.id + ', ' + y.id + ')');
      // a practice page can hold every story of the grade once (the nearest band lends a story when one runs out)
      for (const level of ['mixed', 'easier', 'harder']) for (let seed = 1; seed <= 5; seed++) {
        const count = Math.min(8, L.length), pg = R.practicePage([{ type, params: { grade: g } }], { count, level }, seed);
        ok(new Set(pg.problems.map((p) => R.signature(p))).size === count, what + ' ' + g + ': a practice page of ' + count + ' has no repeats');
        pg.problems.forEach((p) => ok(solve[type](p, H).answer.join(', ') === p.answer, what + ' ' + g + ': practice answers are right'));
      }
    }
    // demo entries are real bank items
    for (const d of def.demo || []) {
      const p = R.build(type, d.params, d.values);
      ok(p.answer && bank.items.some((it) => it.id === d.values.id && it.grade === d.params.grade), what + ': demo ' + d.label + ' is a bank story');
    }
  }
  // the browser copy is in sync with the JSON files
  const bb = require(path.join(dir, 'build_banks.js'));
  const js = fs.existsSync(path.join(dir, 'banks.js')) ? fs.readFileSync(path.join(dir, 'banks.js'), 'utf8') : '';
  ok(js === bb.render(), 'story banks: banks.js is in sync with the JSON (run node lessons/regen/banks/build_banks.js)');
}

module.exports = { solve, PARAMS, extra };
