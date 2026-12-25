// The tool check (Tim, 25 Dec 2026, card "What should happen when a tool doesn't end on the problem's answer?": the tool comes off).
// Opens every Best tool of the lessons that changed, plays its Show me to the end and compares it with the answer key.
// A tool that never says the answer comes off the lesson (lessons/player/toolsoff.js) and goes on the list to fix
// (handoff/tool-check/to-fix.csv). It comes back by itself when a later check finds that it ends on the answer.
//
//   node lessons/_kit/tool_check.js                 the lessons that changed since their last check, and those with a tool off
//   node lessons/_kit/tool_check.js g3-tenths ...   these lessons
//   node lessons/_kit/tool_check.js --changed       only say which lessons would be checked
//   node lessons/_kit/tool_check.js --publish       what the publish workflows run: the same check, never stops the site from
//                                                   going live, and starts no new lesson after 8 minutes
//   node lessons/_kit/tool_check.js --keep          faults found now go on the list and the tools stay on (used once, 25 Dec, for
//                                                   the faults that were there before the check)
//   node lessons/_kit/tool_check.js --fine LESSON PROBLEM TOOL    a person read it and it is right: this tool is not taken off
//                                                   while the problem, its answer and its tools stay as they are
// Commit tool_check.json, toolsoff.js and to-fix.csv together. What counts as "says the answer": tool_judge.js.
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const { openLessons, ROOT } = require('./tool_open.js'), { judge } = require('./tool_judge.js');
const FILE = path.join(__dirname, 'tool_check.json'), OFF = path.join(ROOT, 'lessons', 'player', 'toolsoff.js'), LIST = path.join(ROOT, 'handoff', 'tool-check', 'to-fix.csv');
const MINUTES = 8;

const read = f => { try { return fs.readFileSync(f, 'utf8'); } catch (e) { return ''; } };
const hash = t => crypto.createHash('sha1').update(t).digest('hex').slice(0, 12);
const lessons = () => fs.readdirSync(path.join(ROOT, 'lessons')).filter(d => /^(?:pk|k|g[1-5])-/.test(d) && fs.existsSync(path.join(ROOT, 'lessons', d, 'index.html'))).sort();
// what a lesson's problems, answers and tools are made of (not the page's own script and style lines, which change on every page at once)
function lessonMark(slug) {
  const d = path.join(ROOT, 'lessons', slug), papers = path.join(ROOT, 'lessons', 'papers', slug);
  const page = read(path.join(d, 'index.html')).replace(/<script\b[^>]*\bsrc=[^>]*><\/script>|<link\b[^>]*>|<meta\b[^>]*>/g, '').replace(/\s+/g, ' ');
  return hash([page, read(path.join(d, 'mastery.js')), read(path.join(ROOT, 'lessons', 'steps-write', slug + '.json')),
    ...(fs.existsSync(papers) ? fs.readdirSync(papers).filter(f => /^homework/.test(f)).sort().map(f => read(path.join(papers, f))) : [])].join('\n'));
}
const probMark = p => hash([p.words, p.key || p.said, p.mark].join('\n'));

function load() { const s = JSON.parse(read(FILE) || '{}'); return { seen: s.seen || {}, faults: s.faults || {}, fine: s.fine || {} }; }
const sorted = o => Object.fromEntries(Object.entries(o).sort((a, b) => (a[0] < b[0] ? -1 : 1)));
function save(s) {
  // one line for each lesson, so two people's checks merge
  const lines = o => '{\n' + Object.entries(sorted(o)).map(([k, v]) => JSON.stringify(k) + ': ' + JSON.stringify(v)).join(',\n') + '\n}';
  fs.writeFileSync(FILE, `{"seen": ${lines(s.seen)},\n"faults": ${lines(s.faults)},\n"fine": ${lines(s.fine)}}\n`);
  writeOff(s);
  const q = v => '"' + String(v == null ? '' : v).replace(/"/g, '""') + '"', rows = [['now', 'fault', 'lesson', 'problem', 'tool', 'what is wrong', 'problem words', 'answer', 'the tool ends on']];
  const NOW = { off: 'off the lesson', on: 'still on the lesson' }, KIND = { off: 'does not end on the answer', word: 'right sum, but no yes / no / true / false', read: 'read it: a script cannot tell' };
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
  const was = s.faults[slug] || [], fine = s.fine[slug] || {}, out = [], n = { tools: 0, fits: 0, none: 0, off: 0, word: 0, read: 0, on: 0 };
  for (const p of problems) {
    const mark = probMark(p);
    for (const t of p.tools) {
      n.tools++; const r = judge(p, t); if (r.is === 'fits' || r.is === 'none') { n[r.is]++; continue; }
      if (fine[p.q + '|' + t.k] === mark) { n.fits++; continue; }
      const old = was.find(f => f.q === p.q && f.k === t.k && f.at === t.at && f.pm === mark), last = t.parts[t.parts.length - 1].steps;
      const off = r.is === 'off' && !(old ? !old.off : keep);
      n[r.is === 'off' && !off ? 'on' : r.is]++;
      out.push(Object.assign({ q: p.q, label: p.label, k: t.k, name: t.name, at: t.at, mark: p.mark, pm: mark, is: r.is, why: r.why }, off ? { off: 1 } : {},
        { words: (p.words || '').slice(0, 220), key: (p.key || p.said || '').slice(0, 160), end: last[last.length - 1].split(/Why\?|Class echo/)[0].trim().slice(-160) }));
    }
  }
  return { out, n };
}
const changed = s => lessons().filter(l => s.seen[l] !== lessonMark(l) || (s.faults[l] || []).some(f => f.off));

async function main(a) {
  const s = load(), flag = f => a.includes(f), names = a.filter(x => !x.startsWith('--'));
  if (flag('--fine')) {
    const [slug, q, k] = names, f = (s.faults[slug] || []).filter(x => (x.q === q || x.label === q) && (x.k === k || x.name === k));
    if (!f.length) { console.log('not on the list:', ...names); return 1; }
    s.fine[slug] = s.fine[slug] || {}; f.forEach(x => { s.fine[slug][x.q + '|' + x.k] = x.pm; }); s.faults[slug] = s.faults[slug].filter(x => !f.includes(x)); if (!s.faults[slug].length) delete s.faults[slug];
    save(s); console.log('taken off the list:', ...names); return 0;
  }
  const todo = names.length ? names : changed(s);
  if (flag('--changed')) { console.log(todo.join('\n')); return 0; }
  const t0 = Date.now(), sum = {}, fail = [], back = [], gone = []; let done = 0;
  await openLessons(todo, (slug, r) => {
    done++;
    // a page that does not open says nothing about its tools: its last result stays, and it is checked again next time
    if (r.fail || !r.problems.length) { fail.push(slug); console.log('NOT CHECKED', slug, r.fail || 'no problems found'); return; }
    const { out, n } = faultsOf(s, slug, r.problems, flag('--keep')), id = f => f.q + '|' + f.k + '|' + f.at, had = (s.faults[slug] || []).filter(f => f.off);
    had.filter(f => !out.some(g => g.off && id(g) === id(f))).forEach(f => back.push([slug, f])); out.filter(g => g.off && !had.some(f => id(f) === id(g))).forEach(f => gone.push([slug, f]));
    if (out.length) s.faults[slug] = out; else delete s.faults[slug];
    s.seen[slug] = lessonMark(slug); for (const k in n) sum[k] = (sum[k] || 0) + n[k];
    if (!flag('--publish') && done % 20 === 0) save(s);
  }, { stop: () => flag('--publish') && Date.now() - t0 > MINUTES * 60000 });
  if (flag('--publish')) writeOff(s); else save(s);
  const L = [`Tool check: ${done - fail.length} of ${todo.length} lessons, ${sum.tools || 0} tools.`, `${sum.fits || 0} end on the answer. ${sum.none || 0} have no Show me.`,
    `${sum.off || 0} are off their lesson. ${(sum.on || 0) + (sum.word || 0) + (sum.read || 0)} are on the list and stay on the lesson.`];
  gone.forEach(([l, f]) => L.push(`OFF   ${l}, ${f.label}: ${f.name} (${f.why})`)); back.forEach(([l, f]) => L.push(`BACK  ${l}, ${f.label}: ${f.name}`));
  if (todo.length > done) L.push(`${todo.length - done} lessons were not checked in time.`); if (fail.length) L.push('Did not open: ' + fail.join(', '));
  console.log(L.join('\n')); if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, L.map(x => '- ' + x).join('\n') + '\n');
  return fail.length && !flag('--publish') ? 1 : 0;
}
module.exports = { faultsOf, load, save, lessonMark };
if (require.main === module) main(process.argv.slice(2)).then(c => process.exit(c), e => { console.error(e); process.exit(1); });
