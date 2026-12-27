// The "show" values of _kit/ido_exit/<slug>.json (what Show answer writes in the spaces of a new I Do problem) put into
// player/show_answers.json, under the key of the slide (its words). node _kit/ido_exit_show.js [PORT] [slug ...]
// (a server on the repository's root must be running)
require('./handoff/team/tests/teacher_view.js');
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [PORT = '8123', ...only] = process.argv.slice(2), D = path.join(__dirname, 'ido_exit'), F = path.join(__dirname, '../player/show_answers.json');
(async () => {
  const jobs = fs.readdirSync(D).map(f => [f.slice(0, -5), JSON.parse(fs.readFileSync(path.join(D, f)))])
    .filter(([s, d]) => (!only.length || only.includes(s)) && Object.values(d.new || {}).some(x => x.show !== undefined));
  const out = [], b = await chromium.launch();
  await Promise.all([0, 1, 2, 3].map(async w => { const p = await (await b.newContext({ serviceWorkers: 'block' })).newPage();
    for (const [s, d] of jobs.filter((_, i) => i % 4 === w)) {
      await p.goto(`http://localhost:${PORT}/lessons/${s}/?layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.AwsajMagic && AwsajMagic.slideKey && document.querySelector('#stage section'));
      for (const [q, it] of Object.entries(d.new)) if (it.show !== undefined) {
        const key = await p.evaluate(n => { const x = [...document.querySelectorAll('#stage>section[data-sec="I Do"]')].find(e => (e.querySelector('.badge.pb') || {}).textContent == n); return x && AwsajMagic.slideKey(x); }, +q.split('-')[1] + 1);
        key ? out.push([d.id, key, it.show]) : console.log('no slide', s, q);
      } } }));
  await b.close(); const a = JSON.parse(fs.readFileSync(F)); let n = 0;
  for (const [id, k, v] of out) { a[id] = a[id] || {}; if (JSON.stringify(a[id][k]) !== JSON.stringify(v)) { a[id][k] = v; n++; } }
  fs.writeFileSync(F, JSON.stringify(a) + (fs.readFileSync(F, 'utf8').endsWith('\n') ? '\n' : '')); console.log(jobs.length, 'lessons,', out.length, 'slides,', n, 'changed');
})();
