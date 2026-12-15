// The Extra practice sheet (lessons/player/xpsheet.js; Tim, 13 Dec): made-and-checked audit of the problems on the sheet
// of EVERY lesson with taught problem types (regen_matches.json: I Do, We Do, You Do; else Exit), Core and Support.
// The layout (boxes, overflow, text size) is checked in the browser by lessons/_kit/handoff/team/tests/xpsheet_test.js.
//   COUNT     the sheet has 6 to 8 problems (8 unless fewer different problems keep to the lesson's skill)
//   SKILL     every problem keeps to the lesson's skill (skillfit.js; xpsheet_skills.json, build_xpskills.js): the lesson's
//             operation and key feature, its sizes and units. A lesson with fewer than 6 such problems has no sheet
//             (it is counted, not audited)
//   ANSWER    the independent solvers (regen_test.js, strands/*_test.js) agree with the answer, boxes, steps and wording
//   DUP       no problem twice (the same question and numbers), no two problems with the same question text and answer
//   ORDER     easy to hard: stars 1, 2, 3 in order; for each type, a 1-star problem's level <= 2-star <= 3-star, and
//             Core's 3-star is never easier than its 1-star; Support never harder than Core
//   TYPE      every problem is one of the lesson's taught types (no warm-up or Check type, no Enrichment level), or the
//             lesson's sheet-only type (xpsheet_skills.json "extra"), at a level the skill fit kept
//   RANGE     numbers in the grade's range (CCSS: ladder.js GMAX / GDP), or no bigger than the lesson's own level
//   VARIETY   per type (3 or more problems) the answers are not all the same (all <, all A): no pattern to guess
//   WORDS     short plain words: the question and the story together at most 30 words, no sentence over 16 words
//   node lessons/regen/audit_xpsheet.js [--out FILE.json] [--only slug-part]
'use strict';
const fs = require('fs'), path = require('path');
const D = __dirname;
const T1 = require(path.join(D, 'regen_test.js'));
const R = require(path.join(D, 'regen.js'));
const T2 = require(path.join(D, 'strands_test.js'));
const LD = require(path.join(D, 'ladder.js'));
const XP = require(path.join(D, '..', 'player', 'xpsheet.js'));
const SF = require(path.join(D, 'skillfit.js'));
const SK = JSON.parse(fs.readFileSync(path.join(D, '..', 'player', 'xpsheet_skills.json'), 'utf8')).lessons;
const args = process.argv.slice(2), opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const OUT = opt('--out', ''), ONLY = opt('--only', '');
const data = JSON.parse(fs.readFileSync(path.join(D, '..', 'player', 'regen_matches.json'), 'utf8'));
const check = (p) => (T1.has(p.type) ? T1.checkOne(p) : T2.checkOne(p));
const strip = (s) => String(s || '').replace(/\[\]/g, '').trim();

const hits = [], byType = {}, counts = {};
const typeRow = (t) => byType[t] || (byType[t] = { type: t, lessons: new Set(), problems: 0, bad: {} });
function hit(lesson, level, p, code, detail) {
  hits.push({ lesson, level, n: p ? p.number : 0, type: p ? p.type : '', check: code, detail: String(detail).replace(/\s+/g, ' ').slice(0, 240) });
  counts[code] = (counts[code] || 0) + 1;
  if (p) { const r = typeRow(p.type); r.bad[code] = (r.bad[code] || 0) + 1; }
}
let lessons = 0, sheets = 0, problems = 0, noSheet = 0;
for (const [id, ms] of Object.entries(data.lessons)) {
  if (ONLY && id.toLowerCase().indexOf(ONLY.toLowerCase().replace(/-/g, '_')) < 0) continue;
  const groups = XP.taught(ms, 3);
  if (!groups.length) continue;
  lessons++;
  const rec = SK[id];
  if (!rec) { hit(id, 'core', null, 'SKILL', 'no skill record in xpsheet_skills.json (run build_xpskills.js)'); continue; }
  if (!rec.show) { noSheet++; continue; }
  const fit = (p) => SF.check(rec.sig, p); fit.adjust = (t, P) => SF.adjust(rec.sig, t, P); if (rec.extra) fit.extra = rec.extra;
  const lv = {}, fcache = {};
  for (const level of ['core', 'support']) {
    let pl;
    try { pl = XP.plan(R, ms, data.specs, { id, level, fit }); } catch (e) { hit(id, level, null, 'COUNT', 'the plan threw: ' + e.message); continue; }
    sheets++; lv[level] = pl;
    if (pl.problems.length < XP.MIN || pl.problems.length > 8) hit(id, level, null, 'COUNT', `${pl.problems.length} problems, not 6 to 8`);
    const seen = new Map(), seenQ = new Map();
    let lastStar = 0;
    pl.problems.forEach((p) => {
      problems++;
      const tr = typeRow(p.type); tr.lessons.add(id); tr.problems++;
      check(p).forEach((x) => hit(id, level, p, 'ANSWER', x));
      const sf = fit(p); if (!sf.ok) hit(id, level, p, 'SKILL', `${sf.why}: "${SF.problemText(p).slice(0, 90)}"`);
      const s = R.signature(p);
      if (seen.has(s)) hit(id, level, p, 'DUP', `the same problem as ${seen.get(s)}`); seen.set(s, p.number);
      const q = [p.story, p.prompt, p.frame, p.picture, p.choices ? JSON.stringify(p.choices.items) : ''].join('|');
      if (seenQ.has(q)) hit(id, level, p, 'DUP', `looks the same as ${seenQ.get(q)}`); seenQ.set(q, p.number);
      if (p.stars < lastStar) hit(id, level, p, 'ORDER', `${p.stars} stars after ${lastStar}`); lastStar = p.stars;
      const g = pl.groups[p.group];
      if (!g || g.type !== p.type) hit(id, level, p, 'TYPE', `${p.type} is not the taught type ${g && g.type}`);
      const L = XP.fitLevelsOf(R, g, data.specs, fit, fcache), x = L.Ld.levels[p.levelIndex];
      if (!x || x.kind !== 'core' || (/^Enrichment/.test(x.label || '') && p.levelIndex !== L.at)) hit(id, level, p, 'TYPE', `level ${p.levelIndex} is ${x && x.kind} ${x && x.label}`);
      // the grade's range, or the lesson's own level's size
      let own = null; try { own = R.generate(g.type, L.Ld.levels[L.at].params, 'same', 'v1'); } catch (e) { }
      // (the planner's one exception: a not-right "Is it right?" sentence may show its mistake with one more decimal place)
      const wrong = /^check_/.test(p.type) && p.choices && p.choices.right === 1, m = LD.measure(p), ro = LD.rangeOf(g.params.grade), mo = own ? LD.measure(own) : { max: -1, dp: -1 };
      const okWrong = wrong && m.max <= Math.max(ro.max, mo.max) && m.dp <= Math.max(ro.dp, mo.dp) + 1;
      if (!okWrong && !LD.within(p, g.params.grade, own)) hit(id, level, p, 'RANGE', `${LD.measure(p).max} (dp ${LD.measure(p).dp}) past ${g.params.grade}: "${(p.prompt + ' ' + strip(p.frame)).slice(0, 90)}"`);
      const words = (String(p.story || '') + ' ' + String(p.prompt || '')).trim().split(/\s+/).filter(Boolean);
      const longest = Math.max(0, ...String((p.story || '') + ' ' + (p.prompt || '')).split(/[.?!:]\s/).map((t) => t.trim().split(/\s+/).filter(Boolean).length));
      if (!(p.meta && p.meta.wp) && (words.length > 30 || longest > 16)) hit(id, level, p, 'WORDS', `${words.length} words, longest sentence ${longest}: "${(p.story + ' ' + p.prompt).trim().slice(0, 120)}"`);
    });
    // per type: the level never goes down as the stars go up; the answers are not all the same (no pattern to guess)
    pl.groups.forEach((g, gi) => {
      const ps = pl.problems.filter((p) => p.group === gi);
      if (ps.length >= 3 && new Set(ps.map((p) => String(p.answer).replace(/ \(circled\)$/, ''))).size === 1) hit(id, level, ps[0], 'VARIETY', `all ${ps.length} ${g.type} answers are ${ps[0].answer}`);
      for (let i = 1; i < ps.length; i++) if (ps[i].levelIndex < ps[i - 1].levelIndex) hit(id, level, ps[i], 'ORDER', `level ${ps[i].levelIndex} after ${ps[i - 1].levelIndex} (${ps[i - 1].stars} -> ${ps[i].stars} stars)`);
    });
  }
  // Support is never harder than Core: per type, its average level is not above Core's
  if (lv.core && lv.support) lv.core.groups.forEach((g, gi) => {
    const avg = (pl) => { const ps = pl.problems.filter((p) => p.group === gi); return ps.length ? ps.reduce((a, p) => a + p.levelIndex, 0) / ps.length : 0; };
    if (avg(lv.support) > avg(lv.core) + 1e-9) hit(id, 'support', lv.support.problems.find((p) => p.group === gi), 'ORDER', `Support's average level ${avg(lv.support).toFixed(2)} is above Core's ${avg(lv.core).toFixed(2)}`);
  });
}
console.log(`Extra practice sheet audit: ${lessons} lessons (${noSheet} with no sheet: fewer than 6 problems on the lesson's skill), ${sheets} sheets, ${problems} problems, ${Object.keys(byType).length} types`);
const codes = ['COUNT', 'SKILL', 'ANSWER', 'DUP', 'ORDER', 'TYPE', 'RANGE', 'WORDS', 'VARIETY'];
console.log(codes.map((c) => `${c} ${counts[c] || 0}`).join('  '));
const badTypes = Object.values(byType).filter((r) => Object.keys(r.bad).length);
badTypes.sort((a, b) => a.type < b.type ? -1 : 1).forEach((r) => console.log('  ' + r.type.padEnd(28) + ' ' + Object.entries(r.bad).map(([k, v]) => k + ' ' + v).join(', ')));
const ex = {}; hits.forEach((h) => { const k = h.type + '|' + h.check; if (!ex[k]) { ex[k] = 1; console.log('   e.g.', h.lesson, h.level, '#' + h.n, h.type, h.check, h.detail); } });
if (OUT) fs.writeFileSync(OUT, JSON.stringify({ lessons, sheets, problems, counts, types: Object.values(byType).map((r) => ({ type: r.type, lessons: r.lessons.size, problems: r.problems, bad: r.bad })), hits }, null, 1));
process.exitCode = hits.length ? 1 : 0;
