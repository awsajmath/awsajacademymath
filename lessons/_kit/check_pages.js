// Opens lessons one after the other as a teacher sees them, for the checks that need the real player (new_numbers_check.js,
// tool_place_check.js). Each lesson gets a fresh page; a lesson that breaks is tried a second time.
'use strict';
require('./handoff/team/tests/teacher_view.js');
const fs = require('fs'), path = require('path'), { serve, ROOT } = require('./tool_open.js');
const lessons = () => fs.readdirSync(path.join(ROOT, 'lessons')).filter(d => /^(?:pk|k|g[1-5])-/.test(d) && fs.existsSync(path.join(ROOT, 'lessons', d, 'index.html'))).sort();

// ready: runs in the page, true when the check can start; job(slug, page) -> the faults of that lesson, [{ key, ... }], key: the problem.
// A lesson with a fault is opened once more on a fresh page: only what is there both times counts (a slow computer is no fault).
// say(slug, faults) as each lesson is done. -> [[lesson, why it could not be checked]]
async function openPages(slugs, { workers = 4, ready, seconds = 120, say = () => 0 }, job) {
  const { chromium } = require('playwright'), srv = await serve(), b = await chromium.launch(), Q = slugs.slice(), fail = [];
  const visit = async slug => {
    const x = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' }); let t;
    try {
      const p = await x.newPage(); p.setDefaultTimeout(45000); await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
      return await Promise.race([(async () => { await p.goto(`http://127.0.0.1:${srv.port}/lessons/${slug}/index.html?layout=aplus&bar=simple&stems=auto`, { waitUntil: 'load' });
        await p.waitForFunction(ready); return await job(slug, p) || []; })(), new Promise((_, no) => { t = setTimeout(() => no(new Error(`nothing for ${seconds} seconds`)), seconds * 1000); })]);
    } finally { clearTimeout(t); await x.close().catch(() => 0); }
  };
  const one = async () => {
    while (Q.length) {
      const slug = Q.shift(); let first = null, why = '';
      for (let go = 0; go < 3; go++) {
        try { const L = await visit(slug); why = ''; if (!L.length) { first = []; break; } if (first) { first = first.filter(f => L.some(g => g.key === f.key)); break; } first = L; }
        catch (e) { why = String(e.message || e).split('\n')[0].slice(0, 160); }
      }
      if (why && !first) fail.push([slug, why]); else say(slug, first);
    }
  };
  await Promise.all(Array.from({ length: Math.min(workers, slugs.length) }, one)); await b.close(); srv.close(); return fail;
}
module.exports = { openPages, lessons, ROOT };
