/* Standards index for the clickable CCSS and EE codes (Tim 16 Dec, thread "Make standards and IXL links work in More resources").
   Builds home/std_index.json: every lesson's CCSS codes (its LESSON.ccss, plus home/lesson_tags.json additions) and its EE
   codes (the school EE map, window.EEMAP in index.html, through the lesson's CCSS codes; plus the hand-picked "nearest" EE
   in home/lesson_tags.json for lessons the map has no EE for), and for each code the lessons tagged with it.
     {cc: {code: text}, ee: {code: text}, l: [[slug, grade, title]], t: {slug: [cc codes, ee codes, nearest ee codes, 1 when no EE is close]},
      by: {code: [lesson index]}}
   Also lessons/player/standards.json, {slug: the standard on its slides and papers}.
   home/stdpop.js reads it (the pop-up list under a code). The Standards page counts come from it too.
   usage: (python3 -m http.server 8811 from the repo root) node lessons/_kit/build_std_index.js [port]
   Re-run after a lesson's CCSS, home/lesson_tags.json or the EE map changes. */
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..', '..'), PORT = process.argv[2] || 8811;
const GO = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];

function lessons() {
  const out = [];
  for (const slug of fs.readdirSync(path.join(ROOT, 'lessons')).sort()) {
    const f = path.join(ROOT, 'lessons', slug, 'index.html');
    if (!fs.existsSync(f)) continue;
    const s = fs.readFileSync(f, 'utf8');
    if (!/LESSON\s*=\s*\{"id":/.test(s)) continue;
    const get = k => { const r = s.match(new RegExp('"' + k + '":\\s*"([^"]*)"')); return r ? r[1] : ''; };
    const cc = get('ccss').replace(/\([^)]*\)/g, ' ').split(/[,;\s]+/).map(x => x.trim()).filter(x => /^[K1-8]\.[A-Z]+\./.test(x));
    out.push({ slug, grade: get('grade'), title: get('title'), cc });
  }
  return out;
}

(async () => {
  const L = lessons();
  const tagsF = path.join(ROOT, 'home', 'lesson_tags.json');
  const extra = fs.existsSync(tagsF) ? JSON.parse(fs.readFileSync(tagsF, 'utf8')).t || {} : {};
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(`http://localhost:${PORT}/index.html`, { waitUntil: 'networkidle' }); await p.waitForTimeout(2500);
  const M = await p.evaluate(() => ({ E: window.EEMAP || {}, STD: (window.PACING || {}).std || {}, CS: (window.CURRICULUM || {}).standards || {} }));
  await b.close();
  const byCC = M.E.byCC || {}, EE = M.E.ee || {};
  const out = { cc: {}, ee: {}, l: [], t: {}, by: {} };
  const add = (code, i) => { (out.by[code] = out.by[code] || []); if (!out.by[code].includes(i)) out.by[code].push(i); };
  L.sort((a, c) => GO.indexOf(a.grade) - GO.indexOf(c.grade) || a.title.localeCompare(c.title));
  L.forEach((l, i) => {
    const x = extra[l.slug] || {};
    const cc = [...new Set(l.cc.concat(x.cc || []))];
    const ee = [...new Set([].concat(...cc.map(c => (byCC[c] || {}).ee || [])))];
    const near = (x.ee || []).filter(e => !ee.includes(e));
    out.l.push([l.slug, l.grade, l.title]);
    out.t[l.slug] = [cc, ee, near].concat(!ee.length && !near.length && x.noee ? [1] : []);
    cc.forEach(c => { add(c, i); out.cc[c] = M.STD[c] || M.CS[c] || ''; });
    ee.concat(near).forEach(e => { add(e, i); out.ee[e] = (EE[e] || {}).txt || ''; });
  });
  fs.writeFileSync(path.join(ROOT, 'home', 'std_index.json'), JSON.stringify(out));
  // lessons/player/standards.json: each lesson's standard as its slides and papers show it (lessons/player/standard.js, lessons/paper/
  // paper.js); "~" = the lesson has no US standard of its own, this is the nearest one (home/lesson_tags.json)
  const std = {}; L.forEach(l => { const own = [...new Set(l.cc)], near = ((extra[l.slug] || {}).cc || []).filter(c => !/^pk-/.test(l.slug) || /^(K|1)\./.test(c));   // a Pre-K slide shows no Grade 2 or later code
    if (own.length) std[l.slug] = own.join(', '); else if (near.length) std[l.slug] = '~' + near.join(', '); });
  fs.writeFileSync(path.join(ROOT, 'lessons', 'player', 'standards.json'), JSON.stringify(std));
  const n = k => Object.values(out.t).filter(k).length;
  console.log('lessons', L.length, '| with CCSS', n(t => t[0].length), '| with EE from the map', n(t => t[1].length), '| with a nearest EE only', n(t => !t[1].length && t[2].length),
    '| no EE', n(t => !t[1].length && !t[2].length), '| codes', Object.keys(out.by).length);
})();
