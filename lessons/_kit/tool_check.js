// The tool check (Tim, 25 Dec 2026, card "What should happen when a tool doesn't end on the problem's answer?": the tool comes off).
// Opens every tool in the Best tools row (the first three, and since 27 Dec 2026 the ones numbered after them, that come from the teacher
// notes) of the lessons that changed, plays its Show me to the end and compares it with the answer key.
// A tool that never says the answer comes off the lesson (lessons/player/toolsoff.js) and goes on the list to fix
// (handoff/tool-check/to-fix.csv). It comes back by itself when a later check finds that it ends on the answer.
//
//   node lessons/_kit/tool_check.js                 the lessons that changed since their last check, and those with a tool off
//   node lessons/_kit/tool_check.js g3-tenths ...   these lessons, every problem (do this after a change in a tool's own code)
//   node lessons/_kit/tool_check.js --changed       only say which lessons changed since their last check
//   node lessons/_kit/tool_check.js --publish       what the publish workflows run: the same check, never stops the site from
//                                                   going live, and starts no new lesson after 8 minutes
//   node lessons/_kit/tool_check.js --keep          faults found now go on the list and the tools stay on (used once, 25 Dec, for
//                                                   the faults that were there before the check)
//   node lessons/_kit/tool_check.js --fine LESSON PROBLEM TOOL    a person read it and it is right: this tool is not taken off
//                                                   while the problem, its answer and its tools stay as they are
// A tool numbered after the first three is held to more: it needs a Show me and has to end on the whole answer itself, or it leaves the row
// (Tim, 26 Dec: hide the ones that fail, mend the ones that suit, then put them back). It stays in the Tools drawer.
// Commit tool_check.json, toolsoff.js and to-fix.csv together. What counts as "says the answer": tool_judge.js.
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const { openLessons, ROOT } = require('./tool_open.js'), { judgeRow, isExtra } = require('./tool_judge.js');
const FILE = path.join(__dirname, 'tool_check.json'), OFF = path.join(ROOT, 'lessons', 'player', 'toolsoff.js'), LIST = path.join(ROOT, 'handoff', 'tool-check', 'to-fix.csv');
const MINUTES = 8;

const read = f => { try { return fs.readFileSync(f, 'utf8'); } catch (e) { return ''; } };
const hash = t => crypto.createHash('sha1').update(t).digest('hex').slice(0, 12);
const lessons = () => fs.readdirSync(path.join(ROOT, 'lessons')).filter(d => /^(?:pk|k|g[1-5])-/.test(d) && fs.existsSync(path.join(ROOT, 'lessons', d, 'index.html'))).sort();
// the words, answers and Best tools of a page: no styles, tags, teacher words or Talk first (a new look for every page is not a new problem)
const best = t => (t.match(/data-(?:best|tools)=(?:\\"[^"]*\\"|"[^"]*"|'[^']*')/g) || []).join(' ') + ' ';
const bare = t => t.replace(/<style\b[\s\S]*?<\/style>|<div class="talkf">[\s\S]*?<div class="tfs">[\s\S]*?<\/div><\/div>/g, ' ').replace(/<script\b[\s\S]*?<\/script>/g, best).replace(/<[a-zA-Z/!][^>]*>/g, best).replace(/\s+/g, ' ');
// what a lesson's problems, answers and tools are made of
function lessonMark(slug) {
  const d = path.join(ROOT, 'lessons', slug), papers = path.join(ROOT, 'lessons', 'papers', slug);
  return hash([bare(read(path.join(d, 'index.html'))), bare(read(path.join(d, 'mastery.js'))), read(path.join(ROOT, 'lessons', 'steps-write', slug + '.json')),
    ...(fs.existsSync(papers) ? fs.readdirSync(papers).filter(f => /^homework/.test(f)).sort().map(f => read(path.join(papers, f))) : [])].join('\n'));
}
const probMark = p => hash([p.words, p.key || p.said, p.mark].join('\n')), moreMark = p => hash([p.words, p.key || p.said, p.xmark].join('\n'));

function load() { const s = JSON.parse(read(FILE) || '{}'); return { seen: s.seen || {}, probs: s.probs || {}, faults: s.faults || {}, fine: s.fine || {} }; }
const sorted = o => Object.fromEntries(Object.entries(o).sort((a, b) => (a[0] < b[0] ? -1 : 1)));
function save(s) {
  // one line for each lesson, so two people's checks merge
  const lines = o => '{\n' + Object.entries(sorted(o)).map(([k, v]) => JSON.stringify(k) + ': ' + JSON.stringify(v)).join(',\n') + '\n}';
  fs.writeFileSync(FILE, `{"seen": ${lines(s.seen)},\n"probs": ${lines(s.probs)},\n"faults": ${lines(s.faults)},\n"fine": ${lines(s.fine)}}\n`);
  writeOff(s);
  const q = v => '"' + String(v == null ? '' : v).replace(/"/g, '""') + '"', rows = [['now', 'fault', 'lesson', 'problem', 'tool', 'what is wrong', 'problem words', 'answer', 'the tool ends on']];
  const NOW = { off: 'off the lesson', on: 'still on the lesson' }, KIND = { off: 'does not end on the answer', part: 'does one part, the other tools do the rest', word: 'right sum, but no yes / no / true / false', read: 'read it: a script cannot tell', none: 'no Show me' };
  for (const [slug, F] of Object.entries(sorted(s.faults))) for (const f of F) rows.push([NOW[f.off ? 'off' : 'on'], KIND[f.is], slug, f.label || f.q, f.name, f.why, f.words, f.key, f.end]);
  rows.splice(1, rows.length, ...rows.slice(1).sort((a, b) => (a[0] === b[0] ? 0 : a[0] === NOW.off ? -1 : 1) || Object.values(KIND).indexOf(a[1]) - Object.values(KIND).indexOf(b[1])));
  fs.mkdirSync(path.dirname(LIST), { recursive: true }); fs.writeFileSync(LIST, '\ufeff' + rows.map(r => r.map(q).join(',')).join('\n') + '\n');
}
function writeOff(s) {
  const o = {};
  for (const [slug, F] of Object.entries(sorted(s.faults))) for (const f of F) if (f.off) { const l = o[slug] = o[slug] || {}, a = l[f.mark] = l[f.mark] || []; if (!a.includes(f.at)) a.push(f.at); }
  fs.writeFileSync(OFF, '// Best tools taken off by the tool check. Written by lessons/_kit/tool_check.js: do not edit by hand.\nwindow.AwsajToolsOff = {' +
    Object.entries(o).map(([k, v]) => '\n' + JSON.stringify(k) + ': ' + JSON.stringify(v)).join(',') + '\n};\n');
}

// one lesson's result -> its faults; a fault that was on the list for the same problem, answer and tools stays as it was
function faultsOf(s, slug, problems, keep) {
  const was = s.faults[slug] || [], fine = s.fine[slug] || {}, out = [], n = { tools: 0, fits: 0, none: 0, off: 0, part: 0, word: 0, read: 0, on: 0, same: 0 };
  for (const p of problems) {
    const sm = p.same === true ? 3 : p.same || 0;      // 1 the Best tools were not played again, 2 the tools after them, 3 neither
    // (found by its words, answer and tools: a problem that moved to another place in the lesson takes its faults along)
    const mark = probMark(p), here = f => (f.pm ? f.pm === mark : f.q === p.q);
    was.filter(f => here(f) && sm & (isExtra(f) ? 2 : 1)).forEach(f => { if (!out.some(o => o.q === p.q && o.at === f.at && o.k === f.k)) out.push(Object.assign({}, f, { q: p.q, label: p.label || f.label })); n.on++; }); if (sm === 3) { n.same++; continue; }
    const R = judgeRow(p);
    for (const [i, t] of p.tools.entries()) {
      n.tools++; const r = R[i], x = isExtra(t); if (r.is === 'fits' || (r.is === 'none' && !x)) { n[r.is]++; continue; }
      if (r.is !== 'copy' && Object.keys(fine).some(z => fine[z] === mark && z.endsWith('|' + t.k))) { n.fits++; continue; }
      const old = was.find(f => f.k === t.k && f.at === t.at && f.pm === mark), last = ((t.parts || []).filter(Boolean).pop() || { steps: [''] }).steps;
      const off = x || (r.is === 'off' && !(old ? !old.off : keep));
      n[off ? 'off' : r.is === 'off' ? 'on' : r.is]++;
      out.push(Object.assign({ q: p.q, label: p.label, k: t.k, name: t.name, at: t.at, mark: p.mark, pm: mark, is: r.is, why: r.why }, off ? { off: 1 } : {},
        { words: (p.words || '').slice(0, 220), key: (p.key || p.said || '').slice(0, 160), end: last[last.length - 1].split(/Why\?|Class echo/)[0].trim().slice(-160) }));
    }
  }
  return { out, n };
}
const probsOf = L => Object.fromEntries(L.filter(p => p.tools.length || p.same).map(p => [p.q, probMark(p).slice(0, 8) + (p.xmark ? ' ' + moreMark(p).slice(0, 8) : '')]));
const changed = (s, off) => lessons().filter(l => s.seen[l] !== lessonMark(l) || (off && (s.faults[l] || []).some(f => f.off && !isExtra(f))));      // (a tool after the first three is tried again when its problem changes or its lesson is named: there are thousands)

async function main(a) {
  const s = load(), flag = f => a.includes(f), names = a.filter(x => !x.startsWith('--'));
  if (flag('--fine')) {
    const [slug, q, k] = names, f = (s.faults[slug] || []).filter(x => (x.q === q || x.label === q) && (x.k === k || x.name === k));
    if (!f.length) { console.log('not on the list:', ...names); return 1; }
    s.fine[slug] = s.fine[slug] || {}; f.forEach(x => { s.fine[slug][x.q + '|' + x.k] = x.pm; }); s.faults[slug] = s.faults[slug].filter(x => !f.includes(x)); if (!s.faults[slug].length) delete s.faults[slug];
    save(s); console.log('taken off the list:', ...names); return 0;
  }
  const todo = names.length ? names : changed(s, !flag('--publish') && !flag('--changed'));
  if (flag('--changed')) { console.log(todo.join('\n')); return 0; }
  const t0 = Date.now(), sum = {}, fail = [], back = [], gone = []; let done = 0;
  await openLessons(todo, (slug, r) => {
    done++;
    // a page that does not open says nothing about its tools: its last result stays, and it is checked again next time
    if (r.fail || !r.problems.length) { fail.push(slug); console.log('NOT CHECKED', slug, r.fail || 'no problems found'); return; }
    const { out, n } = faultsOf(s, slug, r.problems, flag('--keep')), id = f => f.q + '|' + f.k + '|' + f.at, had = (s.faults[slug] || []).filter(f => f.off);
    had.filter(f => !out.some(g => g.off && id(g) === id(f))).forEach(f => back.push([slug, f])); out.filter(g => g.off && !had.some(f => id(f) === id(g))).forEach(f => gone.push([slug, f]));
    if (out.length) s.faults[slug] = out; else delete s.faults[slug];
    s.seen[slug] = lessonMark(slug); s.probs[slug] = probsOf(r.problems); for (const k in n) sum[k] = (sum[k] || 0) + n[k];
    if (!flag('--publish') && done % 20 === 0) save(s);
  }, {
    // in a changed lesson only the problems that changed are played, and those with a Best tool off; a lesson you name is played whole
    same: names.length ? null : (slug, p) => {
      const seen = Object.values(s.probs[slug] || {}), b = probMark(p).slice(0, 8), x = b + ' ' + moreMark(p).slice(0, 8), gone = (s.faults[slug] || []).some(f => f.pm === probMark(p) && f.off && !isExtra(f));
      return (seen.some(m => m.split(' ')[0] === b) && !gone ? 1 : 0) + (!p.xmark || seen.includes(x) ? 2 : 0); },
    stop: () => flag('--publish') && Date.now() - t0 > MINUTES * 60000 });
  if (flag('--publish')) writeOff(s); else save(s);
  const L = [`Tool check: ${done - fail.length} of ${todo.length} lessons, ${sum.tools || 0} tools.${sum.same ? ` ${sum.same} problems are unchanged and were not played again.` : ''}`, `${sum.fits || 0} end on the answer. ${sum.none || 0} have no Show me.`,
    `${sum.off || 0} are off their lesson. ${(sum.on || 0) + (sum.part || 0) + (sum.word || 0) + (sum.read || 0)} are on the list and stay on the lesson.`];
  gone.forEach(([l, f]) => L.push(`OFF   ${l}, ${f.label}: ${f.name} (${f.why})`)); back.forEach(([l, f]) => L.push(`BACK  ${l}, ${f.label}: ${f.name}`));
  if (todo.length > done) L.push(`${todo.length - done} lessons were not checked in time.`); if (fail.length) L.push('Did not open: ' + fail.join(', '));
  console.log(L.join('\n')); if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, L.map(x => '- ' + x).join('\n') + '\n');
  return fail.length && !flag('--publish') ? 1 : 0;
}
module.exports = { faultsOf, load, save, lessonMark, probsOf };
if (require.main === module) main(process.argv.slice(2)).then(c => process.exit(c), e => { console.error(e); process.exit(1); });
