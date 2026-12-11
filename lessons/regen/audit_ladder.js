// Made-and-checked audit of every problem with Regenerate buttons (Tim, 5 Dec: "Regenerate: made and checked for each
// problem" and "Easier / Harder: a full ladder for every problem"). Report first; handoff/regen-check/AUDIT.md lists the
// counts and the causes.
//
// For every covered lesson problem (lessons/player/regen_matches.json: lesson problems, Checks and warm-ups) it makes
// Same, Easier and Harder (2 codes each) and the Practice page from each of them, and checks:
//   GEN       the problem is made at all
//   ANSWER    the independent solvers (regen_test.js, strands/*_test.js) agree with the answer, the boxes, the steps and
//             the wording checks of the test suites
//   TYPE      Easier / Harder keep the problem type (a Prerequisite or Enrichment level is labelled and may change it)
//   MODEL     Easier / Harder keep the model: blocks stay blocks, counters stay counters (same exception)
//   RANGE     Easier / Harder stay in the grade's number range (CCSS: G3 to 1,000; or the lesson problem's own size when the
//             lesson goes further), unless the level is labelled Enrichment
//   STEP      Easier / Harder are exactly one level from Same: no skipped level, no repeated level
//   PICTURE   pictures print full size: at least 90% of the drawn size in a practice-page cell (300 wide; a page with a
//             picture over 330 wide has one column, 684 wide, so no wider than 760), never a thin strip (over 10 times
//             as wide as it is tall)
//   MISTAKE   every "common mistake" in the key is a real mistake for that number: not the right answer itself, the
//             same size, "places swapped" really swaps two digits, "missed one" is one less ...
//   PRACTICE  the printed Practice page from a shown problem (Same, Easier or Harder) is centred on THAT problem's level
//             and model: at least half its problems at the shown level, every one within one level and the same type
//   LADDER    (ladder data only) at least 2 levels below and 2 above every problem, labels on Prerequisite and
//             Enrichment levels, and every level of the ladder can be made and printed at its own level
// Without ladder data in regen_matches.json (before this round) the player's old behaviour is audited: Easier / Harder
// from Regen.generate levels, the Practice page from the lesson problem's own params, level "mixed".
//
//   node lessons/regen/audit_ladder.js [regen_matches.json] [--out DIR] [--limit N] [--deep]
//     --out DIR   writes DIR/AUDIT-data.json and DIR/hits.csv (default: prints the counts only)
//     --deep      also makes and prints a practice page at every level of every ladder (slow)
'use strict';
const fs = require('fs'), path = require('path');
const D = __dirname;
const T1 = require(path.join(D, 'regen_test.js'));          // CPV and family solvers (loads types/)
const R = require(path.join(D, 'regen.js'));
const T2 = require(path.join(D, 'strands_test.js'));        // strand solvers (loads strands/)
const LD = require(path.join(D, 'ladder.js'));

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const SRC = args.find((a, i) => !a.startsWith('--') && (i === 0 || !args[i - 1].startsWith('--'))) || path.join(D, '..', 'player', 'regen_matches.json');
const OUT = opt('--out', ''), LIMIT = +opt('--limit', 0), DEEP = args.includes('--deep');
const data = JSON.parse(fs.readFileSync(SRC, 'utf8'));
const SPECS = data.specs || [];

const check = (p) => (T1.has(p.type) ? T1.checkOne(p) : T2.checkOne(p));
// a formLadder type (the answer-style ladder: choices, boxes, a line) keeps its model when only the answer form changes
const modelOf = (p) => { const s = LD.modelOf(p); return R.TYPES[p.type] && R.TYPES[p.type].formLadder ? s.split('+')[0] : s; };

// ---------------------------------------------------------------- the key's common mistakes make sense
const NUMV = (s) => Number(String(s).replace(/,/g, ''));
function digitsOf(s) { return String(s).replace(/[^\d]/g, ''); }
function mistakeHits(p) {
  const out = [], m = String(p.key.mistake || '');
  if (!m.trim()) return p.choices && p.choices.style === 'rows' ? [] : ['no common mistake in the key'];
  const ans = String(p.answer).replace(/ \(circled\)$/, '');
  const numeric = /^[\d,]+(\.\d+)?$/.test(ans);
  // "X = reason" items, X a number
  const items = [...m.matchAll(/(?:^|[.;] |^\d+: False\. )([\d,]+(?:\.\d+)?) = ([^.;]+)/g)].map((x) => ({ x: x[1], why: x[2] }));
  for (const it of items) {
    const X = NUMV(it.x);
    if (numeric && it.x.replace(/,/g, '') === ans.replace(/,/g, '') && !p.choices) out.push(`"${it.x} = ${it.why}" is the right answer`);
    if (/places swapped|digits swapped/.test(it.why) && numeric) {
      const a = digitsOf(ans), b = digitsOf(it.x);
      if (a.length !== b.length || a.split('').sort().join('') !== b.split('').sort().join('') || a === b)
        out.push(`"${it.x} = ${it.why}" does not swap two digits of ${ans}`);
    }
    if (/^missed one$/.test(it.why) && numeric && X !== NUMV(ans) - 1) out.push(`"${it.x} = missed one" is not ${ans} - 1`);
    if (/^counted one twice$/.test(it.why) && numeric && X !== NUMV(ans) + 1) out.push(`"${it.x} = counted one twice" is not ${ans} + 1`);
    if (numeric && NUMV(ans) > 0 && X > 0 && (X / NUMV(ans) > 1000 || NUMV(ans) / X > 1000) && !/move|place|zero|point|multiplied \d+ by|the digit, not|jumps as 1s|on the end/.test(it.why))
      out.push(`"${it.x} = ${it.why}" is far from ${ans}`);
  }
  const once = /^Counting one twice gives ([\d,]+)\.$/.exec(m);
  if (once && numeric && NUMV(once[1]) !== NUMV(ans) + 1) out.push(`"${m}" for ${ans}`);
  return out;
}

// ---------------------------------------------------------------- pictures full size
function pictureHits(p) {
  const out = [];
  const pics = [p.picture || ''].concat((p.choices && p.choices.items) || []).filter((x) => /<svg/.test(x));
  pics.forEach((svg) => {
    const m = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(svg); if (!m) return;
    const w = +m[1], h = +m[2];
    // a printed practice-page cell is about 300 wide; a page with a wider picture (over 330: a number line, a long track)
    // has one column, 3 to a page, about 684 wide (regenview.js pageHTML; Tim, 6 Dec: number lines print full size).
    // A picture must print at 90% of its drawn size or more; one over 10 times as wide as it is tall is a thin strip
    const cell = w > 330 ? 684 : 300;
    if (w > cell / 0.9) out.push(`a ${Math.round(w)} x ${Math.round(h)} picture prints at ${Math.round(100 * cell / w)}% of its size on a practice page`);
    else if (w / h > 10) out.push(`a ${Math.round(w)} x ${Math.round(h)} picture (${(w / h).toFixed(1)} times as wide as tall) prints as a thin strip`);
  });
  return out;
}

// ---------------------------------------------------------------- one covered problem
const hits = [], counts = {}, perMatch = [];
const LEVELS = ['same', 'easier', 'harder'];
function hit(m, level, code, detail) {
  hits.push({ lesson: m.lesson, part: m.part, n: m.n, type: m.type, grade: m.params.grade, level, check: code, detail: String(detail).replace(/\s+/g, ' ').slice(0, 300) });
  counts[code] = (counts[code] || 0) + 1;
  m.bad.add(code);
}
const sig = (p) => R.signature(p);
function practiceCheck(m, label, pg, want) {
  // want: { type, tier (or null), at, levels? } the shown problem's level
  const n = pg.problems.length;
  let at = 0, near = true, typeOk = true;
  pg.problems.forEach((q) => {
    if (q.type !== want.type) typeOk = false;
    const lv = want.levels ? q.ladderLevel : null;
    if (want.levels) { if (lv === want.at) at++; else if (Math.abs(lv - want.at) > 1) near = false; }
    else { if (q.tier === want.tier) at++; else if (Math.abs(q.tier - want.tier) > 1) near = false; }
  });
  if (!typeOk) hit(m, label, 'PRACTICE', 'a problem on the page is another type');
  if (at * 2 < n || !near) hit(m, label, 'PRACTICE', `${at} of ${n} problems at the shown level${near ? '' : ', some more than one level away'} (shown tier ${want.tier}, page tiers ${pg.problems.map((q) => q.tier).join(' ')})`);
  if (!want.levels) {
    const mm = pg.problems.filter((q) => modelOf(q) !== want.model).length;
    if (mm) hit(m, label, 'PRACTICE', `${mm} problems on the page are drawn another way (${want.model})`);
  }
}

function auditOld(m) {
  const P = m.params, core = LD.core(m.type, P);
  for (const code of ['v1', 'v2']) {
    let s; try { s = R.generate(m.type, P, 'same', code); } catch (e) { hit(m, 'same', 'GEN', e.message); return; }
    const model = modelOf(s), Q = Object.assign({}, P, { tier: s.tier });
    const shown = { same: s };
    check(s).forEach((x) => hit(m, 'same', 'ANSWER', x));
    if (!m.hide.includes('e') && R.canEasier(s)) shown.easier = R.generate(m.type, Q, 'easier', code);
    if (!m.hide.includes('h') && R.canHarder(s)) shown.harder = R.generate(m.type, Q, 'harder', code);
    for (const lv of ['easier', 'harder']) {
      const p = shown[lv]; if (!p) continue;
      check(p).forEach((x) => hit(m, lv, 'ANSWER', x));
      if (modelOf(p) !== model) hit(m, lv, 'MODEL', `${model} -> ${modelOf(p)}`);
      if (!LD.within(p, P.grade, s)) hit(m, lv, 'RANGE', `${LD.measure(p).max} (dp ${LD.measure(p).dp}) is past ${P.grade}'s range: "${(p.prompt + ' ' + p.frame).slice(0, 80)}"`);
      const ci = core.tiers.indexOf(p.tier), want = core.at + (lv === 'easier' ? -1 : 1);
      if (ci < 0) { /* another model: counted under MODEL */ } else if (ci !== want) hit(m, lv, 'STEP', `tier ${s.tier} -> ${p.tier}: ${Math.abs(ci - core.at)} levels`);
    }
    for (const lv of LEVELS) { const p = shown[lv]; if (!p) continue;
      pictureHits(p).forEach((x) => hit(m, lv, 'PICTURE', x)); mistakeHits(p).forEach((x) => hit(m, lv, 'MISTAKE', x)); }
    if (code === 'v1') {
      // the old player: Practice is always the lesson problem's own params, level mixed, whatever problem is shown
      let pg; try { pg = R.practicePage([{ type: m.type, params: P }], { count: 8, level: 'mixed' }, 'v1'); } catch (e) { hit(m, 'practice', 'GEN', e.message); continue; }
      pg.problems.forEach((q) => { check(q).forEach((x) => hit(m, 'practice', 'ANSWER', x)); pictureHits(q).forEach((x) => hit(m, 'practice', 'PICTURE', x)); mistakeHits(q).forEach((x) => hit(m, 'practice', 'MISTAKE', x)); });
      for (const lv of LEVELS) { const p = shown[lv]; if (p) practiceCheck(m, 'practice-' + lv, pg, { type: p.type, tier: p.tier, model }); }
    }
  }
}

function auditLadder(m, lad) {
  const L = LD.levels(m.type, m.params, lad, SPECS), lv = L.levels, at = L.at;
  m.nLevels = lv.length; m.below = at; m.above = lv.length - 1 - at;
  if (at < 2) hit(m, 'ladder', 'LADDER', `only ${at} levels below`);
  if (lv.length - 1 - at < 2) hit(m, 'ladder', 'LADDER', `only ${lv.length - 1 - at} levels above`);
  lv.forEach((x, j) => { if ((x.kind === 'pre' || x.kind === 'enr') && !/^(Prerequisite|Enrichment): \S/.test(x.label)) hit(m, 'ladder', 'LADDER', `level ${j + 1} (${x.kind}) has no label`); });
  for (let j = 1; j < lv.length; j++) {
    const a = lv[j - 1], b = lv[j];
    if (a.type === b.type && JSON.stringify(a.params) === JSON.stringify(b.params)) hit(m, 'ladder', 'STEP', `levels ${j} and ${j + 1} are the same level`);
  }
  const sameP = (() => { try { return LD.problem(lv[at], 'v1'); } catch (e) { return null; } })();
  if (!sameP) { hit(m, 'same', 'GEN', 'Same not made'); return; }
  const model = modelOf(sameP);
  // the lesson's own size: its level's biggest problem (3 versions); a lesson that goes past the grade's range (WRM Year 4
  // rounds 4-digit numbers in Grade 3) keeps that size
  const own = ['v1', 'v2', 'v3'].map((c) => { try { return LD.problem(lv[at], c); } catch (e) { return sameP; } })
    .reduce((a, b) => { const x = LD.measure(a), y = LD.measure(b); return y.max > x.max || (y.max === x.max && y.dp > x.dp) ? b : a; });
  const look = DEEP ? lv.map((x, j) => j) : [...new Set([at - 2, at - 1, at, at + 1, at + 2, 0, lv.length - 1])].filter((j) => j >= 0 && j < lv.length);
  for (const j of look) {
    const x = lv[j], name = j === at ? 'same' : j === at - 1 ? 'easier' : j === at + 1 ? 'harder' : 'level ' + (j + 1);
    for (const code of j === at || Math.abs(j - at) === 1 ? ['v1', 'v2'] : ['v1']) {
      let p; try { p = LD.problem(x, code); } catch (e) { hit(m, name, 'GEN', `${x.type}: ${e.message}`); continue; }
      check(p).forEach((y) => hit(m, name, 'ANSWER', y));
      pictureHits(p).forEach((y) => hit(m, name, 'PICTURE', y)); mistakeHits(p).forEach((y) => hit(m, name, 'MISTAKE', y));
      if (x.kind === 'core') {
        if (p.type !== m.type) hit(m, name, 'TYPE', p.type);
        if (modelOf(p) !== model) hit(m, name, 'MODEL', `${model} -> ${modelOf(p)}`);
        if (!LD.within(p, m.params.grade, own) && !/^Enrichment/.test(x.label)) hit(m, name, 'RANGE', `${LD.measure(p).max} is past ${m.params.grade}'s range, not labelled`);
      } else if (x.grade !== 'G6' && !LD.within(p, x.grade, own)) hit(m, name, 'RANGE', `${x.kind} level ${x.type} ${LD.measure(p).max} is past ${x.grade}'s range`);
    }
    if (j === at || Math.abs(j - at) === 1 || DEEP || j === 0 || j === lv.length - 1) {
      let pg; try { pg = LD.page(lv, j, { count: 8 }, 'v1'); } catch (e) { hit(m, 'practice-' + name, 'GEN', e.message); continue; }
      pg.problems.forEach((q) => { check(q).forEach((y) => hit(m, 'practice-' + name, 'ANSWER', y)); pictureHits(q).forEach((y) => hit(m, 'practice-' + name, 'PICTURE', y)); });
      practiceCheck(m, 'practice-' + name, pg, { type: x.type, tier: x.params.tier, at: j, levels: true });
    }
  }
}

const t0 = Date.now();
let k = 0;
for (const [lesson, list] of Object.entries(data.lessons)) for (const e of list) {
  if (LIMIT && k >= LIMIT) break;
  k++;
  const [part, n, type, params, hide, lad] = e;
  const m = { lesson, part, n, type, params, hide: hide || '', bad: new Set() };
  try { if (lad) auditLadder(m, lad); else auditOld(m); } catch (err) { hit(m, 'all', 'GEN', err.message); }
  perMatch.push({ lesson, part, n, type, grade: params.grade, bad: [...m.bad], levels: m.nLevels || 0, below: m.below, above: m.above });
}
const byCode = {}, byType = {};
perMatch.forEach((x) => { x.bad.forEach((c) => { byCode[c] = (byCode[c] || 0) + 1; }); if (x.bad.length) { const t = byType[x.type] = byType[x.type] || {}; x.bad.forEach((c) => { t[c] = (t[c] || 0) + 1; }); } });
const clean = perMatch.filter((x) => !x.bad.length).length;
const lad = perMatch.filter((x) => x.levels);
const summary = {
  source: path.relative(process.cwd(), SRC), mode: lad.length ? 'ladder' : 'old player', problems: perMatch.length, clean, withHits: perMatch.length - clean,
  problemsByCheck: byCode, hitsByCheck: counts, seconds: Math.round((Date.now() - t0) / 1000)
};
if (lad.length) {
  summary.ladder = { problems: lad.length, levelsMin: Math.min(...lad.map((x) => x.levels)), levelsMax: Math.max(...lad.map((x) => x.levels)),
    levelsMean: +(lad.reduce((a, x) => a + x.levels, 0) / lad.length).toFixed(1),
    below2: lad.filter((x) => x.below >= 2).length, above2: lad.filter((x) => x.above >= 2).length };
}
console.log(JSON.stringify(summary, null, 1));
if (OUT) {
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, 'AUDIT-data.json'), JSON.stringify({ summary, byType, perMatch: perMatch.filter((x) => x.bad.length) }, null, 1));
  const csv = ['lesson,part,n,type,grade,level,check,detail'].concat(hits.map((h) => [h.lesson, h.part, h.n, h.type, h.grade, h.level, h.check, '"' + h.detail.replace(/"/g, '""') + '"'].join(',')));
  fs.writeFileSync(path.join(OUT, 'hits.csv'), csv.join('\n') + '\n');
}
