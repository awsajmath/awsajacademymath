// Runs the site's browser tests (lessons/_kit/handoff/team/tests/*_test.js) with one command and says which pass (Audit 3.0, 29 Dec 2026).
// Each test asks for the site on a port of its own: this starts a small server on every one of them. The tests write pictures into
// lessons/_kit/handoff/team/qa: they are put back as they were at the end, so that they do not get into a commit.
//   node lessons/_kit/run_tests.js                    all of them (about 2 hours on 4 cores)
//   node lessons/_kit/run_tests.js short_view help    these (a part of the name is enough)
//   ... --workers N    tests at the same time (2; more makes slow tests fail);  --minutes N  the longest a test may take (10)
//   ... --logs DIR     what each test said, one file each;  --again DIR  only those that did not pass in the run with these logs
// Ends with 1 when a test did not pass.
'use strict';
const fs = require('fs'), path = require('path'), os = require('os'), http = require('http'), { spawn, spawnSync } = require('child_process');
const ROOT = path.resolve(__dirname, '..', '..'), DIR = path.join(__dirname, 'handoff', 'team', 'tests'), QA = 'lessons/_kit/handoff/team/qa', ANY = 8977;
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.pdf': 'application/pdf', '.woff2': 'font/woff2', '.mp3': 'audio/mpeg' };
const answer = (q, r) => { let f = path.normalize(path.join(ROOT, decodeURIComponent(q.url.split('?')[0]))); if (!f.startsWith(ROOT)) { r.writeHead(403); return r.end(); }
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) { if (!q.url.split('?')[0].endsWith('/')) { r.writeHead(301, { Location: q.url.replace(/(\?|$)/, '/$1') }); return r.end(); } f = path.join(f, 'index.html'); }
  fs.readFile(f, (e, b) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(b); }); };
// the port a test asks for when it is given none, and what to give it when it has none
const portOf = f => { const t = fs.readFileSync(path.join(DIR, f), 'utf8'), m = /process\.argv\[2\][^;\n]{0,30}?(\d{4})/.exec(t) || /\|\| ?'?([789]\d{3})\b/.exec(t) || /(?:localhost|127\.0\.0\.1):(\d{4})/.exec(t); return m ? +m[1] : 0; };
const NEEDS = f => { const t = fs.readFileSync(path.join(DIR, f), 'utf8'); if (/PORT = argv\.shift\(\)|PORT = args\.find\(a => \/\^\\d\+\$\/\.test\(a\)\),/.test(t)) return String(ANY); return !portOf(f) && /process\.argv\[2\]/.test(t) && /(?:PORT|BASE|\bB|URL|SITE|U) ?= ?[^;\n]*process\.argv\[2\]/.test(t) ? (/(?:BASE|\bB|URL|SITE|U) ?= ?\(?process\.argv\[2\]/.test(t) ? `http://127.0.0.1:${ANY}/` : String(ANY)) : ''; };

(async () => {
  const A = process.argv.slice(2), opt = (n, d) => { const i = A.indexOf('--' + n); return i < 0 ? d : A.splice(i, 2)[1]; }, workers = +opt('workers', 2), minutes = +opt('minutes', 10), again = opt('again', ''), logs = opt('logs', again || fs.mkdtempSync(path.join(os.tmpdir(), 'site-tests-')));
  fs.mkdirSync(logs, { recursive: true }); let T = fs.readdirSync(DIR).filter(f => f.endsWith('_test.js')).sort();
  if (again) { const old = JSON.parse(fs.readFileSync(path.join(again, 'result.json'), 'utf8')); T = T.filter(f => !old[f] || old[f].is !== 'pass'); }
  if (A.length) T = T.filter(f => A.some(a => f.includes(a.replace(/(?:_test)?(?:\.js)?$/, '')))); if (!T.length) { console.log('no test has that name'); process.exit(1); }
  const clean = !spawnSync('git', ['status', '--porcelain', '--', QA], { cwd: ROOT, encoding: 'utf8' }).stdout.trim();
  const S = [...new Set([ANY, ...T.map(portOf).filter(Boolean)])].map(p => http.createServer(answer).listen(p).on('error', e => console.log(`port ${p}: ${e.message}`)));
  const got = {}, Q = T.slice(), t0 = Date.now();
  await Promise.all(Array.from({ length: workers }, async () => { while (Q.length) {
    const f = Q.shift(), a = NEEDS(f), out = fs.openSync(path.join(logs, f + '.txt'), 'w'), t1 = Date.now();
    got[f] = await new Promise(ok => { const c = spawn(process.execPath, [path.join(DIR, f), ...(a ? [a] : [])], { cwd: ROOT, stdio: ['ignore', out, out], detached: true });
      const t = setTimeout(() => { try { process.kill(-c.pid, 'SIGKILL'); } catch (e) { /* ended just now */ } ok('time'); }, minutes * 60000); c.on('close', n => { clearTimeout(t); ok(n ? 'fail' : 'pass'); }); });
    fs.closeSync(out); const s = Math.round((Date.now() - t1) / 1000), L = fs.readFileSync(path.join(logs, f + '.txt'), 'utf8').trim().split('\n'), bad = L.filter(x => /FAIL|Error:|✗|not ok/.test(x));
    got[f] = { is: got[f], s, bad: bad.length }; console.log(`${{ pass: 'pass', fail: 'FAIL', time: 'TIME' }[got[f].is]} ${f} (${s} seconds)${got[f].is === 'pass' ? '' : ': ' + (bad[0] || L[L.length - 1] || '').trim().slice(0, 160)}`);
    fs.writeFileSync(path.join(logs, 'result.json'), JSON.stringify(Object.assign(again ? JSON.parse(fs.readFileSync(path.join(logs, 'result.json'), 'utf8')) : {}, got), null, 1));
  } }));
  S.forEach(s => { s.close(); s.closeAllConnections(); });
  if (clean) { spawnSync('git', ['checkout', '--', QA], { cwd: ROOT }); spawnSync('git', ['clean', '-fdq', '--', QA], { cwd: ROOT }); } else console.log(`${QA} had changes before the run: look at it before you commit`);
  const n = k => Object.values(got).filter(g => g.is === k).length;
  console.log(`${T.length} tests: ${n('pass')} pass, ${n('fail')} fail, ${n('time')} took longer than ${minutes} minutes (${Math.round((Date.now() - t0) / 60000)} minutes). Logs: ${logs}`); process.exit(n('pass') === T.length ? 0 : 1);
})();
