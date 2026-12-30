// Checker for the strand plug-ins (node lessons/regen/strands_test.js [runs] [strand]).
// Loads regen.js, then every lessons/regen/strands/<strand>.js, then every
// lessons/regen/strands/<strand>_test.js solver module. Each solver works out the
// answer on its own from the student text and the picture, never from the engine's
// values. This runner adds the shared checks (boxes, leaks, steps, wording,
// Easier < Same < Harder, same code same problem, examples, practice pages).
// The plug-in contract is in handoff/regen-strands/README.md.
'use strict';
const fs = require('fs');
const path = require('path');
const R = require('./regen.js');
const RUNS = +(process.argv[2] || 60);
const ONLY = process.argv[3] || '';
const CPV = new Set(Object.keys(R.TYPES));
const DIR = path.join(__dirname, 'strands');

let pass = 0, fail = 0;
const fails = {};
// SINK: when another script (lessons/regen/audit_ladder.js) checks one problem with checkOne(p), the failed checks go here
let SINK = null;
function ok(cond, what) {
  if (SINK) { if (!cond) SINK.push(what); return !!cond; }
  if (cond) { pass++; return true; }
  fail++; fails[what] = (fails[what] || 0) + 1;
  if (fails[what] <= 3) console.log('FAIL', what);
  return false;
}

// ---------------------------------------------------------- helpers for solver modules
const num = (s) => Number(String(s).replace(/,/g, ''));
const digits = (n) => String(Math.floor(Math.abs(n))).length;
function fmt(n) { return Number(n).toLocaleString('en-US', { maximumFractionDigits: 6 }); }
function svgTexts(svg) { return [...String(svg).matchAll(/<text[^>]*>([^<]*)<\/text>/g)].map((m) => m[1]); }
function countFill(svg, re) { return (String(svg).match(re) || []).length; }
function readBlocks(svg) {
  if (/place value counters/.test(svg)) {
    const cols = [...svg.matchAll(/<text[^>]*>(M|HTh|TTh|Th|H|T|O)<\/text>/g)].map((m) => m[1]);
    const place = { O: 0, T: 1, H: 2, Th: 3, TTh: 4, HTh: 5, M: 6 };
    const colors = ['#e04a3a', '#f2b705', '#3f9b3a', '#2f6fbd', '#8e44ad', '#d35400', '#16a085'];
    let n = 0;
    cols.forEach((c) => { const k = place[c]; n += countFill(svg, new RegExp('<circle[^>]*fill="' + colors[k] + '"', 'g')) * Math.pow(10, k); });
    return n;
  }
  const flats = countFill(svg, /<rect[^>]*fill="#8cc63f"/g), rods = countFill(svg, /<rect[^>]*fill="#f2c300"/g), cubes = countFill(svg, /<rect[^>]*fill="#d62828"/g);
  return flats * 100 + rods * 10 + cubes;
}
function countObjects(svg) {
  return countFill(svg, /<circle[^>]*fill="#e04a3a"/g) + countFill(svg, /<rect[^>]*fill="#2f6fbd"/g) +
    countFill(svg, /<polygon[^>]*fill="#f2b705"/g) + countFill(svg, /<circle[^>]*fill="#3f9b3a"/g);
}
// the SVG inside one <g data-part="NAME"> ... </g> group (strands mark picture parts this way)
function part(svg, name) {
  const s = String(svg), i = s.indexOf('<g data-part="' + name + '"');
  if (i < 0) return '';
  let depth = 0, j = i;
  const re = /<g\b|<\/g>/g; re.lastIndex = i;
  let m;
  while ((m = re.exec(s))) { if (m[0] === '</g>') depth--; else depth++; if (depth === 0) { j = re.lastIndex; break; } }
  return s.slice(i, j);
}
function lt(a, b) { for (let i = 0; i < Math.max(a.length, b.length); i++) { if ((a[i] || 0) < (b[i] || 0)) return true; if ((a[i] || 0) > (b[i] || 0)) return false; } return false; }
const H = { ok, num, digits, fmt, svgTexts, countFill, readBlocks, countObjects, part, lt, R };

// ---------------------------------------------------------- load the strands
const files = fs.existsSync(DIR) ? fs.readdirSync(DIR).sort() : [];
const strandFiles = files.filter((f) => /\.js$/.test(f) && !/_test\.js$/.test(f));
const owner = {};
for (const f of strandFiles) {
  const before = new Set(Object.keys(R.TYPES));
  require(path.join(DIR, f));
  for (const t of Object.keys(R.TYPES)) if (!before.has(t)) owner[t] = f.replace(/\.js$/, '');
}
const solvers = {};
for (const f of files.filter((f) => /_test\.js$/.test(f))) {
  const mod = require(path.join(DIR, f));
  const strand = mod.strand || f.replace(/_test\.js$/, '');
  solvers[strand] = mod;
}

const BOX_CM = { PK: 2.0, K: 2.0, G1: 1.5, G2: 1.5, G3: 1.2, G4: 1.2, G5: 1.2 };
const BANNED = /\btest\b|\bTA\b|—|colour|favourite|centre|metre|litre|grey|behaviour|neighbour/i;

function checkProblem(mod, p, what) {
  const s = mod.solve[p.type](p, H);
  const strip = (a) => String(a).replace(/[,.]/g, '');
  if (p.line) ok(s.answer.length === 1 && s.answer[0] === p.answerParts[0], what + ': answer is correct');
  // (a circled word may carry points, "a.m.": a choice's parts are compared without them too)
  else ok(JSON.stringify(s.answer.map(strip)) === JSON.stringify(p.choices ? p.answerParts.map(strip) : p.answerParts), what + ': answer is correct');
  // a choice card (A True / B False, circle one): no digit boxes; the solver's own right choice must be the card's
  if (p.choices && p.choices.boxes) {   // a row to circle AND answer boxes (regen.js choices.boxes): both are checked
    ok(s.right === p.choices.right, what + ': exactly the one right choice');
    ok(p.boxes.length > 0 && p.boxes.length === p.answerParts.length && p.boxes.every((b, i) => b.n === p.answerParts[i].length), what + ': answerDigits matches boxes');
  } else if (p.choices) {
    ok(p.boxes.length === 0 && p.answerDigits.length === 0, what + ': a choice card has no digit boxes');
    if (p.choices.style !== 'rows') ok(s.right === p.choices.right, what + ': exactly the one right choice');
  } else if (p.line) {
    // a writing line (regen.js lineAnswer): no boxes; the key lists every right way, and the solver reads each one back
    ok(p.boxes.length === 0 && p.answerDigits.length === 0 && p.line.accept.length >= 1 && p.line.accept[0] === p.answer, what + ': a line answer has no boxes and starts with the usual way');
    ok(new Set(p.line.accept).size === p.line.accept.length && p.key.answer === p.line.accept.join(' or '), what + ': the key lists every right way once');
    ok(typeof s.value === 'function' && p.line.accept.every((a) => s.value(a)), what + ': every way the key lists is right');
  } else if (p.meta && p.meta.check === 'teacher') {
    // a drawing (clock_match Harder: draw the hands): no boxes, nothing the app can mark; the key is a finished picture
    // (meta.keyPicture) the teacher checks the drawing against, and the solver reads that picture on its own (s.key)
    ok(p.boxes.length === 0 && p.answerParts.length === 0 && !!p.meta.keyPicture && typeof s.key === 'string' && s.key === p.answer, what + ': a drawing has a key picture the solver reads');
  } else ok(p.answerDigits.length === p.boxes.length && p.boxes.length === p.answerParts.length, what + ': answerDigits matches boxes');
  // joined boxes: one space per digit, commas between spaces, decimal circles only for a point
  if (!p.choices && !p.line) p.answerParts.forEach((pt, i) => {
    const shown = String(s.answer[i] || ''), b = p.boxes[i];
    if (b.symbol) { ok(b.n === 1 && /^[<>=]$/.test(pt), what + ': symbol box'); return; }
    // an optional empty box: a part of spaces only, blank in the key too (meta.emptyOk; e.g. a G5 factor-pair row not needed)
    if (/^ +$/.test(pt)) { ok(!!(p.meta && p.meta.emptyOk) && b.n === pt.length && !b.commas.length && !b.point && shown === pt, what + ': an empty box only where the type allows it'); return; }
    ok(/^\d+$/.test(pt) && b.n === pt.length, what + ': box has one space per digit');
    ok((shown.match(/,/g) || []).length === b.commas.length, what + ': commas sit between the spaces');
    ok(!!b.point === shown.includes('.'), what + ': decimal circles only for a decimal');
    if (b.point) ok(b.pointAt === shown.replace(/,/g, '').indexOf('.') - 1, what + ': the point sits in the right place');
  });
  ok(p.boxSize === BOX_CM[p.grade], what + ': box size for the grade');
  // no answer on the student page
  const text = R.studentText(p);
  if (p.choices) { /* the choices are on the page by design (regen.js leaks); the solver proves exactly one is right */ }
  else if (mod.leak && mod.leak[p.type] && p.line) ok(!mod.leak[p.type](p, text, H), what + ': answer not on the student page');
  else if (p.line) ok(!p.line.accept.some((a) => text.replace(/\s+/g, ' ').toLowerCase().indexOf(a.toLowerCase()) >= 0), what + ': answer not on the student page');
  else if (mod.leak && mod.leak[p.type]) ok(!mod.leak[p.type](p, text, H), what + ': answer not on the student page');
  else if (p.boxes.some((b) => b.symbol)) ok(!/[<>=]/.test(p.frame), what + ': answer not on the student page');
  else if (p.leak === 'joined') ok(text.replace(/\s+/g, ' ').indexOf(p.answer) < 0, what + ': answer not on the student page');
  else {
    const toks = (text.match(/\d[\d,.]*\d|\d/g) || []).map((x) => x.replace(/,/g, ''));
    ok(!s.answer.some((a) => toks.includes(String(a).replace(/,/g, ''))), what + ': answer not on the student page');
  }
  // steps: 2 to 6 short steps with teacher words; the last one gives the answer
  ok(p.steps.length >= 2 && p.steps.length <= 6, what + ': 2 to 6 steps');
  ok(p.steps.every((st) => st.text && st.text.split(' ').length <= 12 && st.say && st.change != null), what + ': each step is short, with teacher words');
  const lastAns = p.choices && p.choices.style === 'list' ? p.choices.items[p.choices.right] : p.meta && p.meta.check === 'teacher' ? s.key : s.answer[s.answer.length - 1];
  ok(String(p.steps[p.steps.length - 1].change).indexOf(lastAns) >= 0, what + ': the last step fills the answer');
  // wording
  const visible = [p.prompt, p.story, p.frame, p.key.mistake, ...p.steps.map((x) => x.text + ' ' + x.say + ' ' + x.change)].join(' ');
  ok(!BANNED.test(visible), what + ': US spelling, no em dashes, no banned words');
  ok(!/<svg/.test(p.prompt + p.frame), what + ': text has no markup');
  // Tim, 4 Dec: an addition or subtraction with big numbers (4,527 + 1,386) is written as a column problem
  // in grades that have the column method (G2 and up), never as one long line to work out
  const lng = /^([\d,]+) (\+|−) ([\d,]+) = \[\]$/.exec(p.frame || '');
  // (adding ones, tens or hundreds to a big number, 2,999 + 5, 5,524 + 70 or 8,639 + 700, is mental math and stays on one line)
  if (lng && ['G2', 'G3', 'G4', 'G5'].indexOf(p.grade) >= 0) {
    const a = +lng[1].replace(/,/g, ''), b = +lng[3].replace(/,/g, '');
    const one = (x) => String(x).replace(/0/g, '').length === 1;
    ok(!(Math.max(a, b) >= 1000 && Math.min(a, b) >= 100 && !one(Math.min(a, b))), what + ': a big addition or subtraction is a column problem, not a long line');
  }
  // audit (Dec 22), multiplication and division: the mistake is really wrong, its line ends once, and 1 of a thing is singular
  if (/^(multdiv_|g6_)/.test(p.type)) {
    const mk = String(p.key.mistake || ''), mn = /^([\d,]+(?:\.\d+)?)(?::| =) /.exec(mk);
    if (mn && !p.choices) ok(!((s.answer.length === 1 || p.type === 'multdiv_usefactors') && s.answer[s.answer.length - 1] === mn[1]), what + ': the mistake is not the right answer');
    ok(!/[^.]\.\.(?!\.)/.test(mk), what + ': the mistake line ends with one full stop');
    ok(!/(?:^|[^\d,.×÷+−=] )1 (?:groups|pairs|boxes|bags|packs|trays|people|sticks|eggs|bottles|pencils|cookies|cupcakes|plates|rows|hundreds|thousands)\b/.test(visible), what + ': 1 of a thing is singular');
  }
  if (p.story && !mod.storyNoName) ok(R.kit.NAMES.concat(R.kit.MISTAKE_NAMES, mod.names || []).some((n) => p.story.indexOf(n) >= 0), what + ': story uses a checked Qatar name');
  return s;
}

// used by audit_ladder.js: the failed checks of one strand problem
module.exports = { checkOne(p) { const mod = Object.values(solvers).find((m) => m.solve && m.solve[p.type]); SINK = []; try { if (!mod) SINK.push('no solver'); else checkProblem(mod, p, p.type); } catch (e) { SINK.push('solver threw: ' + e.message); } const out = SINK; SINK = null; return out; },
  has: (t) => Object.values(solvers).some((m) => m.solve && m.solve[t]) };
if (require.main === module) {
const t0 = Date.now();
let problems = 0;
const noStep = [];
const strandTypes = Object.keys(R.TYPES).filter((t) => !CPV.has(t));
for (const type of strandTypes) {
  const strand = owner[type];
  if (ONLY && strand !== ONLY) continue;
  const mod = Object.values(solvers).find((m) => m.solve && m.solve[type]);
  if (!ok(!!mod, type + ': has a solver in a strands/*_test.js module')) continue;
  const def = R.TYPES[type];
  for (const grade of def.grades) {
    for (const params of (mod.params && mod.params[type]) || [{}]) {
      if (params.grades && params.grades.indexOf(grade) < 0) continue;
      const P = Object.assign({ grade }, params); delete P.grades;
      const what = type + ' ' + grade + ' ' + JSON.stringify(params);
      let s;
      try { s = R.generate(type, P, 'same', 1); } catch (e) { ok(false, what + ': generates (' + e.message + ')'); continue; }
      const lvE = R.levelTier(type, P, 'easier'), lvH = R.levelTier(type, P, 'harder');
      const canE = lvE.index < lvE.same, canH = lvH.index > lvH.same;
      ok(R.canEasier(type, P) === (lvE.same > 0), what + ': canEasier(type, params) matches the tiers');
      ok(R.canHarder(type, P) === (lvH.same < R.tiers(type, P).length - 1), what + ': canHarder(type, params) matches the tiers');
      if (!canE || !canH) noStep.push(what + (canE ? '' : ' (no Easier)') + (canH ? '' : ' (no Harder)'));
      for (let seed = 1; seed <= RUNS; seed++) {
        const e = R.generate(type, P, 'easier', seed), sm = R.generate(type, P, 'same', seed), h = R.generate(type, P, 'harder', seed);
        problems += 3;
        for (const q of [e, sm, h]) {
          ok(R.canEasier(q) === (q.tier > 0) && R.canHarder(q) === (q.tier < R.tiers(type, P).length - 1), what + ': canEasier and canHarder on the problem');
          if (q.meta && q.meta.answerText) ok(q.answer === String(q.meta.answerText) && q.key.answer === q.answer, what + ': answer and key use meta.answerText');
        }
        const se = checkProblem(mod, e, what), ss = checkProblem(mod, sm, what), sh = checkProblem(mod, h, what);
        if (seed <= 5) ok(JSON.stringify(R.generate(type, P, 'same', 'v' + seed)) === JSON.stringify(sm), what + ': same code, same problem');
        // at the lowest (highest) tier there is no Easier (Harder) step: the player hides that button
        if (canE) ok(lt(se.score, ss.score), what + ': easier is easier than same');
        if (canH) ok(lt(ss.score, sh.score), what + ': harder is harder than same');
      }
      const sigs = new Set(); for (let seed = 1; seed <= 20; seed++) sigs.add(R.signature(R.generate(type, P, 'same', seed)));
      ok(sigs.size >= 3, what + ': codes give new problems');
      const ex = R.example(type, P, 7);
      ok(ex.example && ex.steps.length >= 2 && ex.type === type, what + ': example twin');
      checkProblem(mod, ex, what + ' example');
    }
  }
  // the lesson's own problems (def.demo) rebuild and solve
  (def.demo || []).forEach((d, i) => {
    const p = R.build(type, d.params, d.values);
    checkProblem(mod, p, type + ' original ' + i);
  });
}

// practice pages from each solver module
for (const [strand, mod] of Object.entries(solvers)) {
  if (ONLY && strand !== ONLY) continue;
  for (const [items, opts] of mod.pages || []) for (let seed = 1; seed <= Math.max(5, RUNS / 4); seed++) {
    const pg = R.practicePage(items, opts, seed), what = 'practice ' + items.map((i) => i.type).join('+');
    ok(pg.problems.length === opts.count && pg.key.length === opts.count, what + ': count');
    const sigs = pg.problems.map((p) => R.signature(p));
    ok(new Set(sigs).size === sigs.length, what + ': no duplicate problems');
    ok(pg.problems.every((p, i) => pg.key[i].answer === p.answer), what + ': key matches page');
    pg.problems.forEach((p) => { problems++; checkProblem(mod, p, what); });
    ok(JSON.stringify(R.practicePage(items, opts, 'v' + seed)) === JSON.stringify(pg), what + ': same code, same page');
  }
  if (mod.extra) mod.extra(H, RUNS);
}

// speed
if (strandTypes.length) {
  const t1 = Date.now(), ty = strandTypes[0], g = R.TYPES[ty].grades[R.TYPES[ty].grades.length - 1];
  for (let i = 0; i < 200; i++) R.generate(ty, { grade: g }, 'harder', i);
  ok((Date.now() - t1) / 200 < 50, 'speed: under 50 ms a problem');
}

const byStrand = {};
strandTypes.forEach((t) => { (byStrand[owner[t]] = byStrand[owner[t]] || []).push(t); });
console.log('strands: ' + Object.entries(byStrand).map(([k, v]) => k + ' (' + v.length + ' types)').join(', '));
console.log(`${problems} problems, ${pass} checks passed, ${fail} failed (${((Date.now() - t0) / 1000).toFixed(1)} s)`);
if (noStep.length) console.log('lesson tiers with no Easier or Harder step (button hidden): ' + noStep.join('; '));
for (const k in fails) console.log('  ' + fails[k] + ' x ' + k);
process.exit(fail ? 1 : 0);
}
