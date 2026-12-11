// Independent solver and frame checker for the word-problem bank (lessons/regen/types/wp.js; L1, Tim 11 Dec), run by
// regen_test.js. Tim's "never wrong" rule for frames: every frame is checked once here, and every problem made from it.
// The solver reads only the student text (story and question) and the frame's structured fields (its template, schema,
// unknown and unit): it finds the frame whose template matches the text, reads the two numbers into the template's
// places, and works the unknown out with its own formulas. It never reads p.values or p.meta for the answer, and it does
// not guess the operation from key words.
// Frame checks: 12 frames per schema per grade (5 easy, 5 medium, 2 hard); the text has exactly the two known numbers;
// the question names the unit; sentences of 8 words or fewer; US spelling, no em dashes, no banned words; a Qatar or
// school setting; "riyals" in stories and never "QR"; names from wp_style.json (a boy and a girl); every draw of every
// frame recomputes and stays in the grade's range.
'use strict';
const fs = require('fs'), path = require('path');
const DIR = path.join(__dirname, '..', 'banks');
const STYLE = JSON.parse(fs.readFileSync(path.join(DIR, 'wp_style.json'), 'utf8'));
const TYPES = Object.keys(STYLE.schemas);
const BANK = {};
for (const t of TYPES) BANK[t] = JSON.parse(fs.readFileSync(path.join(DIR, t + '.json'), 'utf8'));

const UK = /—|–|colour|favourite|centre|metre|litre|kilometre|grey|behaviour|neighbour|organis|realis|recognis|practise|travell|jewellery|\bmum\b|\bmaths\b|programme|cheque|theatre|aluminium|pyjama|tyre|storey/i;
const BANNED = new RegExp('\\b(' + STYLE.banned.filter((w) => w !== 'TA').join('|') + ')\\b', 'i');
const NUM = '(\\d{1,3}(?:,\\d{3})*(?:\\.\\d)?)';
const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const words = (s) => s.trim().split(/\s+/).length;
const sentences = (t) => String(t).replace(/([.?!])\s+/g, '$1\u0001').split('\u0001').map((x) => x.trim()).filter(Boolean);
const tenths = (s) => Math.round(Number(String(s).replace(/,/g, '')) * 10);
function fmt(n10, dec) {   // n10 is in tenths
  const v = n10 / 10, s = dec && n10 % 10 ? v.toFixed(1) : String(Math.round(v));
  const [w, f] = s.split('.');
  return w.replace(/\B(?=(\d{3})+(?!\d))/g, ',') + (f ? '.' + f : '');
}
// the template as a regular expression: names and numbers are the captures, in order
function rx(fr) {
  const keys = [];
  const src = esc(fr.text).replace(/\\\{([A-Za-z])\\\}/g, (m, k) => { keys.push(k); return k === 'A' || k === 'B' ? '([A-Z][a-z]+)' : NUM; });
  return { re: new RegExp('^' + src + '$'), keys };
}
const RX = {};
for (const t of TYPES) RX[t] = BANK[t].frames.map((fr) => Object.assign({ fr }, rx(fr)));
// the frame a problem's text comes from, with the values read from the text
function read(type, grade, text) {
  const hits = RX[type].filter((x) => x.fr.grade === grade && x.re.test(text));
  if (hits.length !== 1) return { n: hits.length };
  const m = hits[0].re.exec(text), got = {};
  hits[0].keys.forEach((k, i) => { got[k] = k === 'A' || k === 'B' ? m[i + 1] : tenths(m[i + 1]); });
  return { n: 1, fr: hits[0].fr, got };
}
// the formulas, written here on their own: the unknown from the two numbers the text gives (all in tenths)
function work(type, uk, g) {
  const mul = (x, y) => x * y / 10, div = (x, y) => x * 10 / y;   // tenths times tenths, tenths over tenths
  switch (type + '/' + uk) {
    case 'wp_puttogether/result': return { ans: g.a + g.b, all: [g.a, g.b, g.a + g.b] };
    case 'wp_puttogether/part': return { ans: g.w - g.a, all: [g.a, g.w - g.a, g.w] };
    case 'wp_takeaway/result': return { ans: g.a - g.b, all: [g.a, g.b, g.a - g.b] };
    case 'wp_takeaway/change': return { ans: g.a - g.r, all: [g.a, g.a - g.r, g.r] };
    case 'wp_takeaway/start': return { ans: g.b + g.r, all: [g.b + g.r, g.b, g.r] };
    case 'wp_compare/difference': return { ans: g.a - g.b, all: [g.a, g.b, g.a - g.b] };
    case 'wp_compare/bigger': return { ans: g.b + g.d, all: [g.b + g.d, g.b, g.d] };
    case 'wp_compare/smaller': return { ans: g.a - g.d, all: [g.a, g.a - g.d, g.d] };
    case 'wp_equalgroups/product': return { ans: mul(g.g, g.e), all: [g.g, g.e, mul(g.g, g.e)] };
    case 'wp_equalgroups/share': return { ans: div(g.t, g.g), all: [g.g, div(g.t, g.g), g.t] };
    case 'wp_equalgroups/groups': return { ans: div(g.t, g.e), all: [div(g.t, g.e), g.e, g.t] };
    case 'wp_timesmany/product': return { ans: mul(g.k, g.e), all: [g.k, g.e, mul(g.k, g.e)] };
    case 'wp_timesmany/one': return { ans: div(g.t, g.k), all: [g.k, div(g.t, g.k), g.t] };
    case 'wp_timesmany/times': return { ans: div(g.t, g.e), all: [div(g.t, g.e), g.e, g.t] };
  }
  throw new Error('no formula for ' + type + '/' + uk);
}
const ANS_VAR = (type, uk) => STYLE.schemas[type].unknowns[uk];
const svgTexts = (svg) => [...String(svg).matchAll(/<text[^>]*>([^<]*)<\/text>/g)].map((m) => m[1]);

function solveOne(type, p, H) {
  const text = (p.story + ' ' + p.prompt).trim(), r = read(type, p.grade, text);
  H.ok(r.n === 1, type + ': the text matches exactly one frame of its grade');
  if (r.n !== 1) return { answer: ['?'], score: [9] };
  const fr = r.fr, dec = !!fr.dec, w = work(type, fr.unknown, r.got), what = type + ' ' + fr.id;
  // the numbers: the answer is a whole number of groups or times, and every number is 2 or more
  H.ok(w.all.every((x) => Number.isInteger(x) && x >= (dec ? 1 : 20)), what + ': every number is a whole number of tenths (2 or more when whole)');
  if (!dec) H.ok(w.all.every((x) => x % 10 === 0), what + ': whole numbers only');
  H.ok(new Set(w.all).size === 3, what + ': the three numbers are all different (the answer is not on the page)');
  const range = STYLE.range[fr.grade], easy = STYLE.range_easy[fr.grade];
  H.ok(Math.max(...w.all) <= range * 10, what + ': numbers within the grade (' + range + ')');
  if (easy && fr.band < 2) H.ok(Math.max(...w.all) <= easy * 10, what + ': easy and medium within ' + easy);
  // the words
  const nm = [r.got.A, r.got.B].filter(Boolean);
  nm.forEach((n) => H.ok(STYLE.boys.includes(n) || STYLE.girls.includes(n), what + ': a name from the list'));
  if (nm.length === 2) H.ok(nm[0] !== nm[1] && STYLE.boys.includes(nm[0]) !== STYLE.boys.includes(nm[1]), what + ': a boy and a girl');
  H.ok(p.prompt.includes(fr.unit) && /\?$/.test(p.prompt), what + ': the question names the unit');
  H.ok(p.frame === '[] ' + fr.unit, what + ': the answer box carries the unit');
  H.ok(sentences(text).every((s) => words(s) <= STYLE.max_words), what + ': sentences of ' + STYLE.max_words + ' words or fewer');
  // the card: rows, vocabulary line, bar
  const wp = p.meta && p.meta.wp;
  H.ok(!!wp && wp.rows === (fr.band >= 2 ? 'faded' : 'full'), what + ': full rows on easy and medium, faded on hard');
  H.ok(!!wp && /^[A-Z][^:]*: [^.]+\.( [A-Z][^.]+\.)?$/.test(wp.vocab) && words(wp.vocab) <= STYLE.max_words, what + ': a short vocabulary line');
  const known = (fr.text.match(/\{[a-z]\}/g) || []).map((m) => fmt(r.got[m[1]], dec && !/[gk]/.test(m[1])));
  if (p.grade === 'K') {
    const objs = (String(p.picture).match(/data-obj="/g) || []).length;
    const g = r.got, want = { 'wp_puttogether/result': () => g.a + g.b, 'wp_puttogether/part': () => fr.band === 2 ? g.a + g.w : g.w,
      'wp_takeaway/result': () => g.a, 'wp_takeaway/change': () => g.a + g.r, 'wp_takeaway/start': () => g.r + g.b }[type + '/' + fr.unknown]();
    H.ok(objs * 10 === want && (String(p.picture).match(/data-obj="([a-z]+)"/) || [])[1] === fr.obj, what + ': K picture: the right objects, the right count');
  } else {
    // the bar: each known number is a label ("4 times" for Times as many), an Equal groups count is the number of groups
    const tx = svgTexts(p.picture), toks = tx.join(' ').split(/\s+/), keys = (fr.text.match(/\{[a-z]\}/g) || []).map((m) => m[1]);
    const groups = (String(p.picture).match(/fill="#d6ecd0"/g) || []).length;
    H.ok(keys.every((k, i) => k === 'g' ? (r.got.g <= 100 ? groups * 10 === r.got.g : tx.includes('...')) : toks.includes(known[i])) && tx.some((x) => /^\?/.test(x)),
      what + ': the bar shows the two numbers and the ?');
    H.ok(!tx.includes(fmt(w.ans, dec && !/[gk]/.test(ANS_VAR(type, fr.unknown)))), what + ': the bar does not show the answer');
  }
  return { answer: [fmt(w.ans, dec && !/[gk]/.test(ANS_VAR(type, fr.unknown)))], score: [fr.band], frame: fr.id };
}

const solve = {}, PARAMS = {};
for (const t of TYPES) { solve[t] = (p, H) => solveOne(t, p, H); PARAMS[t] = [{}]; }

function extra(H, R) {
  const { ok } = H, objects = require(path.join(__dirname, '..', 'pictures', 'objects.js'));
  const setting = new RegExp('\\b(' + STYLE.settings.concat(STYLE.things).map(esc).join('|') + ')', 'i');
  let frames = 0, draws = 0;
  for (const type of TYPES) {
    const bank = BANK[type], def = R.TYPES[type], S = STYLE.schemas[type];
    ok(!!def && bank.type === type && bank.schema === S.schema, 'wp ' + type + ': registered, names its schema');
    ok(JSON.stringify(def.grades) === JSON.stringify(S.grades), 'wp ' + type + ': grades ' + S.grades.join(' '));
    ok(new Set(bank.frames.map((f) => f.id)).size === bank.frames.length, 'wp ' + type + ': frame ids are all different');
    for (const g of S.grades) {
      const L = bank.frames.filter((f) => f.grade === g), n = (b) => L.filter((f) => f.band === b).length;
      ok(L.length === 12 && n(0) === 5 && n(1) === 5 && n(2) === 2, 'wp ' + type + ' ' + g + ': 12 frames, 5 easy, 5 medium, 2 hard');
      ok(new Set(L.map((f) => f.text)).size === L.length, 'wp ' + type + ' ' + g + ': stories are all different');
    }
    for (const fr of bank.frames) {
      frames++;
      const w = 'wp frame ' + fr.id, ansVar = S.unknowns[fr.unknown];
      ok(!!ansVar && S.grades.includes(fr.grade) && [0, 1, 2].includes(fr.band), w + ': schema unknown, grade and band');
      const keys = (fr.text.match(/\{[a-z]\}/g) || []).map((m) => m[1]).sort();
      ok(JSON.stringify(keys) === JSON.stringify(S.vars.filter((v) => v !== ansVar).sort()), w + ': the text has exactly the two known numbers');
      ok(!/\{[^ABa-z]\}/.test(fr.text), w + ': only {A} and {B} for names');
      const sent = sentences(fr.text), q = sent[sent.length - 1];
      ok(/\?$/.test(q) && q.includes(fr.unit) && !/\{[a-z]\}/.test(q), w + ': the question names the unit and has no number');
      ok(sent.every((s) => words(s) <= STYLE.max_words), w + ': sentences of ' + STYLE.max_words + ' words or fewer');
      ok(!UK.test(fr.text + ' ' + (fr.vocab || '')) && !BANNED.test(fr.text + ' ' + (fr.vocab || '')) && !/\bTA\b/.test(fr.text), w + ': US spelling, no em dashes, no banned words');
      ok(!/\bQR\b/.test(fr.text) && !/dirham/i.test(fr.text), w + ': money in stories is riyals (QR only beside prices)');
      ok(setting.test(fr.text), w + ': a Qatar or school setting');
      ok(!/\b(was|were|had|did|gave|ate|went|got|bought)\b/i.test(fr.text), w + ': present tense');
      if (fr.grade === 'K') ok(!!fr.obj && !!objects[fr.obj], w + ': K frames name a picture object');
      // every draw: the engine makes it, the solver recomputes it from the text
      for (let seed = 1; seed <= 25; seed++) {
        let p = null;
        try { p = R.generate(type, { grade: fr.grade, frame: fr.id, tier: fr.band }, 'same', seed); } catch (e) { ok(false, w + ': the engine draws numbers (' + e.message + ')'); break; }
        draws++;
        const s = solveOne(type, p, H);
        ok(s.frame === fr.id && s.answer[0] === p.answer, w + ': the answer recomputes from the text');
      }
    }
    // a practice page of 8 never repeats a story (the nearest band lends one) and every answer is right
    for (const g of S.grades) for (const level of ['mixed', 'easier', 'harder']) for (let seed = 1; seed <= 4; seed++) {
      const pg = R.practicePage([{ type, params: { grade: g } }], { count: 8, level }, seed);
      const ids = pg.problems.map((p) => solveOne(type, p, H).frame);
      ok(new Set(ids).size === 8, 'wp ' + type + ' ' + g + ' ' + level + ': a practice page of 8 uses 8 different frames');
      pg.problems.forEach((p) => ok(solveOne(type, p, H).answer[0] === p.answer, 'wp ' + type + ' ' + g + ': practice answers are right'));
    }
    // Same keeps the lesson problem's own unknown when its band has it
    for (const fr of bank.frames.filter((f) => f.band === 1)) {
      const p = R.generate(type, { grade: fr.grade, unknown: fr.unknown }, 'same', 3);
      ok(solveOne(type, p, H) && BANK[type].frames.find((f) => f.id === p.meta.id).unknown === fr.unknown, 'wp ' + type + ': Same keeps the unknown');
    }
    for (const d of def.demo || []) ok(!!R.build(type, d.params, d.values).answer, 'wp ' + type + ': demo ' + d.label);
  }
  ok(frames === 276, 'wp: 276 frames in all (23 grade-schema cells x 12)');
  // the browser copy is in sync with the JSON files
  const bb = require(path.join(DIR, 'build_wp_banks.js'));
  const js = fs.existsSync(path.join(DIR, 'wp_banks.js')) ? fs.readFileSync(path.join(DIR, 'wp_banks.js'), 'utf8') : '';
  ok(js === bb.render(), 'wp banks: wp_banks.js is in sync with the JSON (run node lessons/regen/banks/build_wp_banks.js)');
  extra.counts = { frames, draws };
}

module.exports = { solve, PARAMS, extra, read, work, STYLE, BANK };
