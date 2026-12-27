// databundles_test.js: one file per lesson on the live site (Tim, 13 Dec, Cloudflare file limit).
// Checks: the databundles block is the same in its 4 copies, lessons/bundles/ is up to date, and (with a server on a
// STAGED copy of the site: python3 lessons/_kit/publish.py --stage DIR; cd DIR; python3 -m http.server 8102)
// that every per-lesson path still gives the same JSON as the repo file, on a lesson page and in the print view.
// Usage: node databundles_test.js [port]
require('./teacher_view.js');
const fs = require('fs'), path = require('path'), { execSync } = require('child_process');
const ROOT = path.resolve(__dirname, '../../../../..');
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const block = f => { const s = fs.readFileSync(path.join(ROOT, f), 'utf8'), a = s.indexOf('/* databundles:start */'), b = s.indexOf('/* databundles:end */');
  return a < 0 || b < 0 ? null : s.slice(a, b); };
const src = block('lessons/player/databundles.js');
ok(src, 'databundles.js has the block');
for (const f of ['lessons/player/player.js', 'lessons/paper/paper.js', 'home/home.js']) ok(block(f) === src, `${f}: databundles block matches lessons/player/databundles.js`);
let chk = ''; try { chk = execSync('python3 lessons/_kit/publish.py --check', { cwd: ROOT }).toString(); } catch (e) { chk = String(e.stdout || ''); }
ok(/lessons\/bundles: up to date/.test(chk), 'publish.py --check: lessons/bundles up to date');
ok(/cloudflare: .* OK/.test(chk), 'publish.py --check: under the Cloudflare limit');

const PORT = process.argv[2];
(async () => {
  if (PORT) {
    const { chromium } = require('playwright');
    const b = await chromium.launch(), p = await b.newPage(), BASE = `http://localhost:${PORT}/`;
    ok((await p.goto(BASE + 'lessons/guide3/g3-what-is-area.json')).status() === 404, 'per-lesson files are not on the staged site');
    await p.goto(BASE + 'lessons/g3-what-is-area/index.html', { waitUntil: 'load' });
    const slugs = ['g3-what-is-area', 'pk-take-away', 'k-add-equal-groups', 'g1-10-more-10-less', 'g5-multiply-by-10-100-and-1000'];
    const paths = [];
    for (const s of slugs) {
      for (const k of ['parts', 'exit', 'warmup-core', 'warmup-support', 'homework-core', 'homework-support']) paths.push(`lessons/papers/${s}/${k}.json`);
      paths.push(`lessons/guide3/${s}.json`, `lessons/player/res/${s}.json`, `lessons/player/paper_matches/${s}.json`, `lessons/steps-write/${s}.json`);
    }
    const got = await p.evaluate(async ps => { const o = {}; for (const x of ps) { const r = await fetch('../../' + x); o[x] = r.ok ? await r.json() : r.status; } return o; }, paths);
    for (const x of paths) { const f = path.join(ROOT, x); const want = fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : 404;
      ok(JSON.stringify(want) === JSON.stringify(got[x]), `${x}: same JSON as the repo file`); }
    await p.goto(BASE + 'lessons/paper/?src=lessons/papers/g3-what-is-area/homework-core.json&print=sheet.html', { waitUntil: 'load' });
    await p.waitForTimeout(1500);
    ok(!/could not be opened/.test(await p.evaluate(() => document.body.innerText)), 'print view opens a lesson paper (synchronous read)');
    await b.close();
  }
  console.log(`databundles: ${pass} pass, ${fail} fail`);
  process.exit(fail ? 1 : 0);
})();
