/* M20 (Tim 11 Dec, option A): the player's Resources button (next to Print) opens the same items as the paperclip on
   the pacing page. This builds lessons/player/res/<slug>.json (one small file per lesson) from the pacing page's own data and helpers, so both
   show the same files:
     White Rose step files (RESOURCES: teach, pupil practice, assistant pre-teach), Teacher PD videos (cpdForLesson),
     MW4K sheets (WORKSHEETS, this skill + prerequisites), IXL (ixlForLesson), a Twinkl search and the standards.
   The lesson is found from its LESSON.wrm ("WRM Year 2 · Autumn Block 2 · Step 6"); custom lessons with no WRM step
   fall back to the pacing page's title match (resForEnrich).
   usage: (python3 -m http.server 8811 from the repo root) node lessons/_kit/build_lesson_res.js [port]
   Re-run after index.html's data changes. */
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..', '..'), PORT = process.argv[2] || 8811;

function lessons() {
  const out = [];
  for (const slug of fs.readdirSync(path.join(ROOT, 'lessons')).sort()) {
    const f = path.join(ROOT, 'lessons', slug, 'index.html');
    if (!fs.existsSync(f)) continue;
    const s = fs.readFileSync(f, 'utf8');
    const m = s.match(/LESSON\s*=\s*\{"id":/); if (!m) continue;
    const get = k => { const r = s.match(new RegExp('"' + k + '":\\s*"([^"]*)"')); return r ? r[1] : ''; };
    out.push({ slug, grade: get('grade'), title: get('title'), wrm: get('wrm'), ccss: get('ccss') });
  }
  return out;
}

(async () => {
  const L = lessons();
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(`http://localhost:${PORT}/index.html`, { waitUntil: 'networkidle' }); await p.waitForTimeout(3000);
  const res = await p.evaluate(L => {
    const R = window.RESOURCES, WS = window.WORKSHEETS || { s: [] }, STD = (window.PACING || {}).std || {}, CS = (window.CURRICULUM || {}).standards || {};
    const yearToGrade = {}; Object.entries(R).forEach(([g, v]) => { yearToGrade[v.yn] = g; });
    const drive = id => `https://drive.google.com/file/d/${id}/view`;
    const blockKey = (gid, season, n) => {
      const bs = (R[gid] || {}).b || {};
      return Object.keys(bs).find(k => new RegExp(season + '[^0-9]*Block ' + n + '\\b', 'i').test(bs[k].n));
    };
    const out = {};
    for (const l of L) {
      const e = { t: l.title };
      let hit = null;
      const m = l.wrm.match(/WRM (Year \d|Reception) · (Autumn|Spring|Summer) Block (\d+) · Step (\d+)/);
      if (m) { const g = yearToGrade[m[1]], bk = g && blockKey(g, m[2], m[3]); if (bk) hit = resFor(g, bk, m[4]); }
      if (!hit) { const xs = resForEnrich(l.grade, l.title); hit = xs && xs[0]; }
      if (hit) {
        e.wr = hit.files.map(f => ({ g: f.g, l: f.l, n: f.n, u: f.u || drive(f.id), s: f.k === 'guide' ? 1 : 0 }));
        e.wrb = hit.grade.yn + ' · ' + hit.block.n.replace(/^\d+\s*/, '') + (hit.stepNo ? ' · Step ' + hit.stepNo : '');
        try { e.pd = cpdForLesson(hit.grade.yn, hit.block.n, l.title).map(c => ({ l: c.l, u: c.u, n: c.tip })); } catch (x) { e.pd = []; }
        const unit = hit.block.n.replace(/^.*? - /, '');
        const w = wsFind(hit.gid, unit, l.title) || wsFind(l.grade, unit, l.title);
        if (w) {
          const one = x => { const i = typeof x === 'number' ? x : x[0], s = WS.s[i]; return s ? { n: s[1], u: drive(s[0]), g: s[2] } : null; };
          e.ws = { c: (w.c || []).map(one).filter(Boolean), p: (w.p || []).map(one).filter(Boolean) };
        }
      }
      try { e.ixl = ixlForLesson(l.grade, l.title).map(x => ({ n: x.n, u: x.u })); } catch (x) { e.ixl = []; }
      const q = l.title.replace(/\((?:US|UK)[^)]*\)/g, '').trim();
      e.tw = 'https://www.twinkl.com/search?q=' + encodeURIComponent(q);
      e.std = l.ccss.split(/,\s*/).filter(Boolean).map(c => ({ c, t: STD[c] || CS[c] || '' }));
      out[l.slug] = e;
    }
    return out;
  }, L);
  await b.close();
  const n = Object.keys(res).length, wr = Object.values(res).filter(e => e.wr && e.wr.length).length;
  const dir = path.join(ROOT, 'lessons/player/res'); fs.mkdirSync(dir, { recursive: true });
  for (const f of fs.readdirSync(dir)) if (f.endsWith('.json')) fs.unlinkSync(path.join(dir, f));
  // the lesson's own files (12 Dec, area model division): a lesson that ships an answer key (answers.pdf) lists its
  // student sheet, answer key, Extra Practice and warm-up / homework papers in the Resources box ("own"); links are
  // relative to the lesson page (lessons/<slug>/)
  for (const [slug, e] of Object.entries(res)) {
    const has = f => fs.existsSync(path.join(ROOT, 'lessons', slug, f)), pap = f => fs.existsSync(path.join(ROOT, 'lessons/papers', slug, f));
    if (!has('answers.pdf')) continue;
    const paper = k => `../paper/?src=lessons/papers/${slug}/${k}-core.json&back=lessons/${slug}/`;
    e.own = [has('sheet.pdf') && { l: 'Sheet', n: 'Student sheet (PDF)', u: 'sheet.pdf' }, { l: 'Answers', n: 'Answer key: sheet and Extra Practice, every answer filled in (PDF)', u: 'answers.pdf', s: 1 },
      has('extra.pdf') && { l: 'Extra', n: 'Extra Practice (PDF)', u: 'extra.pdf' },
      pap('warmup-core.json') && { l: 'Warm-up', n: 'Warm-up paper (slides, key and print)', u: paper('warmup') },
      pap('homework-core.json') && { l: 'Homework', n: 'Homework paper (slides, key and print)', u: paper('homework') }].filter(Boolean);
  }
  for (const [slug, e] of Object.entries(res)) fs.writeFileSync(path.join(dir, slug + '.json'), JSON.stringify(e));
  console.log(`${n} lessons, ${wr} with White Rose files`);
})();
