// The Extra practice sheet's skill fit (lessons/player/xpsheet.js, lessons/regen/skillfit.js): builds
// lessons/player/xpsheet_skills.json. Per lesson: its skill signature, read from its OWN taught problems (I Do, We Do,
// You Do: their number sentences, sizes, units, fractions, clock times) and its title and I can line; how many problems
// on the lesson's skill the sheet has (Core, Support); how many problems the sheet had before that were off the skill;
// and whether the sheet is shown (6 or more on-skill problems at both levels). The sheet only: regen_matches.json is not
// changed. A lesson whose matched types cannot make its skill may get a sheet-only type (EXTRA below).
//   node lessons/regen/build_xpskills.js [--rows ROWS.json] [--out FILE.json] [--list LIST.tsv] [--only ID,ID]
//   (--only: build these lessons again and keep every other record as it is)
//   (ROWS.json: the output of python3 lessons/regen/xpskills_rows.py; without it the script runs that)
'use strict';
const fs = require('fs'), path = require('path'), cp = require('child_process');
const D = __dirname, ROOT = path.join(D, '..');
require(path.join(D, 'regen_test.js'));
const R = require(path.join(D, 'regen.js'));
require(path.join(D, 'strands_test.js'));
require(path.join(D, 'ladder.js'));
const S = require(path.join(D, 'skillfit.js'));
const XP = require(path.join(ROOT, 'player', 'xpsheet.js'));
const args = process.argv.slice(2), opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const OUT = opt('--out', path.join(ROOT, 'player', 'xpsheet_skills.json')), LIST = opt('--list', ''), ONLY = opt('--only', '').split(',').filter(Boolean);

// sheet-only types: the lesson's skill, which none of its matched types makes
const EXTRA = {
  G1_Subtract_two_2digit_across_10: [['addsub_sub2', { grade: 'G1', op: '−', tier: 0 }, 'only']],
  G1_Subtract_two_2digit_not_across_10: [['addsub_sub2', { grade: 'G1', op: '−', tier: 0 }, 'only']],
  G5_Find_a_percent_of_a_number_with_a_percent_bar: [['g6_percent', { grade: 'G5', tier: 0 }, 'only']],
  G5_Percentage_of_an_amount_multi_step: [['g6_percent', { grade: 'G5', tier: 0 }, 'only']],
  G4_Multiply_a_unit_fraction_by_an_integer: [['fractions_times_whole', { grade: 'G4' }]],
  G4_Equivalent_fractions_and_decimals: [['fractions_dec_convert', { grade: 'G4', tier: 3 }]],
  G2_Subtract_within_20_think_of_the_add_fact: [['addsub_sub', { grade: 'G2', tier: 2 }, 'only']],
  PK_1_less: [['moreless', { grade: 'K', delta: 1, dir: 'less' }], ['num_next', { grade: 'PK', form: 'circle', dir: 'before' }]]
};
// why a lesson has no sheet (checked by hand, 13 Dec): the engine has no type for the lesson's skill
const WHY = {
  G1_Hours_in_a_day: 'only the conversions of 2 to 4 days to hours fit; too few different problems',
  G1_Missing_number_problems: 'the lesson is balance sentences (3 + 5 = [] + 2); no engine type makes them',
  G1_Recognise_a_quarter: 'the shaded-fraction type makes few quarters (1/4 only); too few different problems',
  G1_Recognise_three_quarters: 'the shaded-fraction type makes few quarters; too few different problems',
  G2_Compare_units_inches_feet_yards_cm: 'the lesson compares lengths in different units; the matched types only convert',
  G2_Make_decisions: 'the lesson chooses a method for its own sentences; the matched types make other sums',
  G3_Divide_a_number_by_1_and_itself: 'no engine type divides a number by 1 or by itself',
  G3_Hundredths_as_fractions: 'the lesson is hundredths as fractions (no decimals); no engine type shades hundredths as a fraction',
  G4_Add_to_a_mixed_number: 'the lesson adds a whole number or a fraction to a mixed number; the engine adds two mixed numbers',
  G4_Subtract_from_a_mixed_number: 'the lesson subtracts a whole number or a fraction; the engine subtracts two mixed numbers',
  G4_Subtract_from_a_mixed_number_breaking_the_whole: 'the lesson breaks a whole (5 1/4 - 3/4); the engine subtracts two mixed numbers',
  G4_Multiplicative_comparison_word_problems: 'only one level of the word problems is on the skill; too few different problems',
  G4_Thousandths_as_fractions: 'the lesson is thousandths as fractions (no decimals); the engine writes them as decimals',
  G3_Halves_and_quarters_as_decimals: 'the lesson is 1/2, 1/4 and 3/4 as decimals; the matched types make tenths and hundredths',
  G5_Endofyear_investigation_projects: 'the lesson is a project with many steps across strands; the engine makes one-step problems',
  G5_Problem_solving_across_strands: 'the lesson is problems with more than 1 step across strands; the engine makes one-step problems',
  K_Count_in_10s: 'a 6-number track in 10s to 50 can only be 0 to 50 or 50 to 0; too few different problems'
};

// the lessons: id -> slug, grade, title, I can (the lesson page's own data)
const meta = {};
for (const dir of fs.readdirSync(ROOT)) {
  const f = path.join(ROOT, dir, 'index.html');
  if (!fs.existsSync(f)) continue;
  const t = fs.readFileSync(f, 'utf8'), L = {};
  const re = /<script>(window\.LESSON = |Object\.assign\(window\.LESSON, )(\{.*?\})\)?;?<\/script>/g;
  let m;
  while ((m = re.exec(t))) { try { Object.assign(L, JSON.parse(m[2])); } catch (e) { } }
  if (!L.id) continue;
  const ican = ((L.notes || [])[0] || '').match(/I can[^"”]*/);
  meta[L.id] = { slug: dir, grade: L.grade || '', title: L.title || '', ican: ican ? ican[0].replace(/<[^>]+>/g, '').trim() : '' };
}
// the lesson problems
const rowsFile = opt('--rows', '');
const rows = JSON.parse(rowsFile ? fs.readFileSync(rowsFile, 'utf8') : cp.execFileSync('python3', [path.join(D, 'xpskills_rows.py')], { maxBuffer: 1 << 28 }).toString());

const data = JSON.parse(fs.readFileSync(path.join(ROOT, 'player', 'regen_matches.json'), 'utf8'));
const out = { v: 1, note: 'Built by lessons/regen/build_xpskills.js. The Extra practice sheet keeps to each lesson\'s skill (skillfit.js).', lessons: {} };
const list = [['lesson', 'grade', 'core', 'support', 'off-skill before (core+support)', 'shown', 'why not']];
let shown = 0, hidden = 0, offAll = 0;
if (ONLY.length) out.lessons = JSON.parse(fs.readFileSync(path.join(ROOT, 'player', 'xpsheet_skills.json'), 'utf8')).lessons;
for (const [id, ms] of Object.entries(data.lessons)) {
  if (ONLY.length && !ONLY.includes(id)) continue;
  if (!XP.taught(ms, 3).length) continue;
  const M = meta[id] || { slug: '', grade: '', title: '', ican: '' };
  const rr = Object.entries(rows[id] || {}).filter(([q]) => /^(ido|wedo|youdo)-/.test(q)).map(([q, r]) => Object.assign({ q }, r));
  const sig = S.signature(rr, { id, grade: M.grade, title: M.title, ican: M.ican });
  // (the same sentence features once)
  const seen = new Set(); sig.eqs = sig.eqs.filter((e) => { const k = JSON.stringify(e); if (seen.has(k)) return false; seen.add(k); return true; });
  const keep = { grade: sig.grade, eqs: sig.eqs, kinds: sig.kinds, ops: sig.ops, units: sig.units, money: sig.money, dens: sig.dens, steps: sig.steps, grans: sig.grans, dps: sig.dps, band: sig.band, neg: sig.neg, top: sig.top, share: sig.share, named: sig.named, round: sig.round };
  const fit = (p) => S.check(keep, p);
  fit.adjust = (t, P) => S.adjust(keep, t, P);
  if (EXTRA[id]) fit.extra = EXTRA[id];
  const n = {}, off = {};
  for (const level of ['core', 'support']) {
    n[level] = rr.length ? XP.plan(R, ms, data.specs, { id, level, fit }).problems.length : 0;
    // the sheet before the skill fit: its problems off the lesson's skill
    off[level] = rr.length ? XP.plan(R, ms, data.specs, { id, level }).problems.filter((p) => !fit(p).ok).length : 0;
  }
  const show = n.core >= XP.MIN && n.support >= XP.MIN;
  const why = show ? '' : !rr.length ? 'no lesson problems to read the skill from' : (WHY[id] || `only ${Math.min(n.core, n.support)} problems on the lesson's skill`);
  if (show) shown++; else hidden++;
  offAll += off.core + off.support;
  const rec = { slug: M.slug, n, off, show, sig: keep };
  if (EXTRA[id]) rec.extra = EXTRA[id];
  if (why) rec.why = why;
  out.lessons[id] = rec;
  list.push([M.slug || id, M.grade, n.core, n.support, off.core + off.support, show ? 'yes' : 'no', why]);
}
fs.writeFileSync(OUT, JSON.stringify(out));
if (LIST) fs.writeFileSync(LIST, list.map((r) => r.join('\t')).join('\n') + '\n');
console.log(`lessons ${shown + hidden}: sheet shown ${shown}, no sheet ${hidden}; off-skill problems taken off the sheets ${offAll}; wrote ${path.relative(process.cwd(), OUT)}`);
