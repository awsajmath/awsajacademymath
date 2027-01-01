#!/usr/bin/env node
/* Number Fluency practice for the Drive copy: one PDF for each level and each skill, made by the site's own sheet maker
   (lessons/player/nfprint.js). A PDF holds 5 sheets with new sets of facts, one for each day of a week, then the answers.
   Writes <OUT>/<grade>/levels|skills/<name>.pdf and nothing in the repo. drive_export.py --papers files them (OUT = <papers>/_fluency).

   N=3 node lessons/_kit/drive_fluency.js /tmp/papers/_fluency     A PDF already made is skipped. Failures are in fail.txt. */
'use strict';
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '..', '..'), OUT = process.argv[2], N = +(process.env.N || 3);
global.window = {};
require(path.join(ROOT, 'lessons/player/nfprint.js'));
const NP = window.AwsajNFPrint, jobs = [];
const safe = s => s.replace(/[\\/:*?"<>|]/g, c => ({ '/': '⁄', ':': ' -', '?': '' }[c] ?? ' ')).replace(/\s+/g, ' ').trim();
for (const g of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) {
  const D = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/fluency', g + '.json'), 'utf8'));
  for (const l of D.levels) jobs.push([g, 'levels', `Level ${String(l.l).padStart(2, '0')} ${safe(l.name)}`, { name: 'Level ' + l.l, level: l.l, grade: g, facts: l.facts }]);
  D.skills.forEach((s, i) => { if ((s.facts || []).length) jobs.push([g, 'skills', `${String(i + 1).padStart(2, '0')} ${safe(s.name)}`, { name: s.name, grade: g, facts: s.facts }]); });
}
const T = { '.woff2': 'font/woff2', '.woff': 'font/woff', '.css': 'text/css' };
const srv = http.createServer((q, s) => fs.readFile(path.join(ROOT, decodeURIComponent(q.url.split('?')[0])), (e, b) => { s.writeHead(e ? 404 : 200, { 'content-type': T[path.extname(q.url)] || 'text/html' }); s.end(e ? '' : b); }));
srv.listen(0, async () => {
  const base = `http://127.0.0.1:${srv.address().port}/`, b = await chromium.launch(), total = jobs.length, fail = [];
  await Promise.all([...Array(N)].map(async () => {
    const c = await b.newContext(); await c.route(u => u.hostname !== '127.0.0.1', r => r.abort());
    while (jobs.length) {
      const [g, kind, name, pick] = jobs.shift(), dir = path.join(OUT, g, kind), f = path.join(dir, name + '.pdf');
      if (fs.existsSync(f)) continue;
      const p = await c.newPage();
      try {
        const t = ['across', 'pics'].find(t => NP.plan(t, [pick], {}).ok);
        if (!t) throw new Error('no sheet type fits');
        const d = NP.doc(t, [pick], { code: 4242, sets: 5, week: true, key: true, keys: 'end', fonts: base + 'lessons/_kit/fonts/' });
        await p.goto(base + 'home/none'); await p.setContent(d.html, { waitUntil: 'load' });
        await p.evaluate(async () => { await Promise.all([...document.fonts].map(f => f.load().catch(() => {}))); await document.fonts.ready; });
        fs.mkdirSync(dir, { recursive: true });
        await p.pdf({ path: f, preferCSSPageSize: true, printBackground: true });
      } catch (e) { fail.push([g, kind, name, String(e).slice(0, 160)].join('\t')); }
      await p.close();
    }
  }));
  fs.mkdirSync(OUT, { recursive: true }); fs.writeFileSync(path.join(OUT, 'fail.txt'), fail.join('\n'));
  console.log(total, 'papers,', fail.length, 'failed'); fail.slice(0, 10).forEach(x => console.log(x));
  await b.close(); srv.close();
});
