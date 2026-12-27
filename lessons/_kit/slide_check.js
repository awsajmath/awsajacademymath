// The answer slide check (Tim, 26 Dec 2026, card "Build a check that reads every changed answer slide before publishing?": all
// grades). Opens each slide of the lessons that changed in the real player, presses Show answer, reads the finished slide and
// looks for: a number sentence that is not true, an empty box, a missing decimal point, a wrong or missing ring, code, hidden
// numbers, anything covered or cut off. How a slide is read: slide_read.js. What is a fault: slide_rules.js.
// Whether the sheet, key, Steps and tools hold the same problem is the copy check's job (check_copies.py).
//
//   node lessons/_kit/slide_check.js                 the lessons that changed since their last check
//   node lessons/_kit/slide_check.js g3-tenths ...   these lessons (do this after a change in the player's own code)
//   node lessons/_kit/slide_check.js --all           every lesson (about 4 hours on 4 cores)
//   node lessons/_kit/slide_check.js --changed       only say which lessons changed since their last check
//   ... --check         write nothing; exit 1 when there is a NEW fault (one that is not on the list and that nobody marked as fine)
//   ... --publish       as --check, but always exit 0 and start no new lesson after 12 minutes
//   ... --csv FILE      the whole list as a table
//   ... --save DIR      keep what was read, one file for each lesson;  --from DIR  judge what was kept, open nothing (--again: open the
//                       slides with a finding once more)
//   ... --workers N     lessons read at the same time (4)
//   node lessons/_kit/slide_check.js --fine LESSON SLIDE KIND    a person looked and it is right: the finding leaves the list while the
//                                                    problem and the finding stay as they are (KIND: a name from slide_rules.js KINDS)
// Commit slide_check.json with the change. Its faults are the ones already known: they never count as new.
'use strict';
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const { readLessons } = require('./slide_read.js'), { judgeLesson, KINDS } = require('./slide_rules.js');
const ROOT = path.resolve(__dirname, '..', '..'), LESSONS = path.join(ROOT, 'lessons'), FILE = path.join(__dirname, 'slide_check.json'), MINUTES = 12;

const read = f => { try { return fs.readFileSync(f, 'utf8'); } catch (e) { return ''; } };
const hash = t => crypto.createHash('sha1').update(t).digest('hex').slice(0, 12);
const lessons = () => fs.readdirSync(LESSONS).filter(d => /^(?:pk|k|g[1-5])-/.test(d) && fs.existsSync(path.join(LESSONS, d, 'index.html'))).sort();
const pics = {};
const picsOf = slug => { const g = slug.split('-')[0]; if (!pics[g]) pics[g] = JSON.parse(read(path.join(LESSONS, 'player', 'showpic', g + '.json')) || '{}'); return pics[g]; };
// what a lesson's slides are made of: its page without styles, and the pictures Show answer draws on it
function markOf(slug) {
  const page = read(path.join(LESSONS, slug, 'index.html')), id = (/"id"\s*:\s*"([^"]+)"/.exec(page) || [])[1];
  return hash(page.replace(/<style\b[\s\S]*?<\/style>/g, '').replace(/\s+/g, ' ') + JSON.stringify(picsOf(slug)[slug] || picsOf(slug)[id] || ''));
}
const sorted = o => Object.fromEntries(Object.entries(o).sort((a, b) => (a[0] < b[0] ? -1 : 1)));
function load() { const s = JSON.parse(read(FILE) || '{}'); return { seen: s.seen || {}, faults: s.faults || {}, fine: s.fine || {} }; }
function save(s) {      // one line for each lesson, so two people's checks merge
  const lines = o => '{\n' + Object.entries(sorted(o)).map(([k, v]) => JSON.stringify(k) + ': ' + JSON.stringify(v)).join(',\n') + '\n}';
  fs.writeFileSync(FILE, `{"seen": ${lines(s.seen)},\n"faults": ${lines(s.faults)},\n"fine": ${lines(s.fine)}}\n`);
}
// the same finding on the same problem, wherever its slide has moved to
const keyOf = f => hash([f.part, f.is, f.what, f.words].join('|'));
const csv = s => { const q = v => '"' + String(v == null ? '' : v).replace(/"/g, '""') + '"', rows = [['grade', 'lesson', 'slide', 'part', 'problem', 'fault', 'what is wrong', 'problem words']];
  for (const [slug, F] of Object.entries(sorted(s.faults))) for (const f of F) rows.push([slug.split('-')[0].toUpperCase(), slug, f.n, f.part, f.no, KINDS[f.is] || f.is, f.what, f.words]);
  return '\ufeff' + rows.map(r => r.map(q).join(',')).join('\n') + '\n'; };

async function main(A) {
  const opt = n => { const i = A.indexOf('--' + n); if (i < 0) return null; return A.splice(i, 2)[1]; }, flag = n => { const i = A.indexOf('--' + n); if (i < 0) return false; A.splice(i, 1); return true; };
  const s = load(), out = opt('csv'), keep = opt('save'), from = opt('from'), workers = +opt('workers') || 4;
  const all = flag('all'), only = flag('changed'), publish = flag('publish'), check = flag('check') || publish, fine = flag('fine'), twice = flag('again'), have = lessons();
  if (fine) {
    const [slug, n, is] = A, F = (s.faults[slug] || []).filter(f => f.n === +n && f.is === is); if (!F.length) { console.log('no such finding on the list'); return 1; }
    F.forEach(f => { (s.fine[slug] = s.fine[slug] || {})[keyOf(f)] = `${f.is}: ${f.what}`; }); s.faults[slug] = s.faults[slug].filter(f => !F.includes(f)); if (!s.faults[slug].length) delete s.faults[slug]; save(s); console.log(`${F.length} marked as fine`); return 0;
  }
  const bad = A.filter(a => !have.includes(a)); if (bad.length) { console.log('no such lesson: ' + bad.join(' ')); return 1; }
  const L = from ? have.filter(x => fs.existsSync(path.join(from, x + '.json')) && (!A.length || A.includes(x))) : A.length ? A : all ? have : have.filter(x => s.seen[x] !== markOf(x));
  if (only) { L.forEach(x => console.log(x)); return 0; }
  if (publish && L.length > 40) L.push(...L.splice(0, Math.floor(Math.random() * L.length)));      // when the time is not enough for all, another part each time
  const t0 = Date.now(), news = []; let done = 0, failed = 0;
  const got = {};
  // every slide with a finding is opened a second time, with more time to settle; only what is there twice counts
  const again = async list => {
    const S = {}; list.forEach(x => { const n = new Set(judgeLesson(got[x].slides).flatMap(f => [f.n, f.n + 1])); if (n.size) S[x] = n; });
    if (Object.keys(S).length) await readLessons(Object.keys(S), (x, r) => { if (r.fail) return; const by = new Map(r.slides.map(s => [s.n, s])); got[x].slides = got[x].slides.map(s => by.get(s.n) || s); got[x].twice = 1; if (keep || from) fs.writeFileSync(path.join(keep || from, x + '.json'), JSON.stringify(got[x])); }, { workers, slow: true, only: (x, n) => S[x].has(n) });
  };
  const one0 = (x, r) => { fs.mkdirSync(keep, { recursive: true }); fs.writeFileSync(path.join(keep, x + '.json'), JSON.stringify(r)); };
  const one = (slug, r) => {
    if (r.fail) { failed++; console.log(`${slug}: did not open. ${r.fail}`); return; }
    const known = new Set((s.faults[slug] || []).map(keyOf)), ok = s.fine[slug] || {}, F = judgeLesson(r.slides).filter(f => !ok[keyOf(f)]);
    F.filter(f => !known.has(keyOf(f))).forEach(f => { news.push([slug, f]); if (!from) console.log(`NEW ${slug} slide ${f.n} (${f.part}${f.no ? ' ' + f.no : ''}): ${KINDS[f.is]}. ${f.what}`); });
    if (F.length) s.faults[slug] = F; else delete s.faults[slug];
    s.seen[slug] = markOf(slug); if (++done % 25 === 0 && !from) console.log(`${done} of ${L.length} lessons, ${Math.round((Date.now() - t0) / 1000)} seconds`);
  };
  if (from) { L.forEach(x => { got[x] = JSON.parse(read(path.join(from, x + '.json'))); }); if (twice) await again(L.filter(x => !got[x].twice)); L.forEach(x => one(x, got[x])); }
  else if (L.length) {
    // in groups, so that --publish can stop in between with whole lessons
    for (let i = 0; i < L.length && !(publish && Date.now() - t0 > MINUTES * 60000); i += 40) {
      const G = L.slice(i, i + 40); await readLessons(G, (x, r) => { if (r.fail) one(x, r); else { got[x] = r; if (keep) one0(x, r); } }, { workers, parts: 'all', stop: publish ? () => Date.now() - t0 > MINUTES * 60000 : null });
      const ok = G.filter(x => got[x]); await again(ok); ok.forEach(x => { one(x, got[x]); delete got[x]; });
    }
  }
  for (const x of Object.keys(s.faults).concat(Object.keys(s.seen))) if (!have.includes(x)) { delete s.faults[x]; delete s.seen[x]; }
  if (!check) save(s);
  if (out) fs.writeFileSync(out, csv(s));
  const n = Object.values(s.faults).flat().length;
  console.log(`slides: ${done} of ${L.length} lessons read, ${news.length} new faults, ${n} on the list in ${Object.keys(s.faults).length} lessons${failed ? `, ${failed} lessons did not open` : ''}`);
  return check && !publish && (news.length || failed) ? 1 : 0;
}
if (require.main === module) main(process.argv.slice(2)).then(c => process.exit(c), e => { console.error(e); process.exit(1); });
module.exports = { markOf, keyOf };
