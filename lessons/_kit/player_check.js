// Does the site open? Run before each publish, so that a broken player never goes live (Tim, 27 Dec 2026).
//   node lessons/_kit/player_check.js --files     no browser, a few seconds: every script can be read by a browser, every file that a page
//                                                 needs is there, and the packed data in the pages opens
//   node lessons/_kit/player_check.js             opens 3 lessons of each grade, the home page, a paper and a homework in a real browser
//                                                 and looks at the slides, Show answer, the Guide and the homework (needs Playwright)
//   ... --root DIR     the site in another folder (the packed copy that GitHub Pages gets)
//   node lessons/_kit/player_check.js g3-tenths ...   opens these lessons
// Each fault is one line in plain words that starts with "STOPPED." and names the page. Ends with 1 when there is one.
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm'), zlib = require('zlib'), http = require('http'), { spawnSync } = require('child_process');
const A = process.argv.slice(2), at = A.indexOf('--root'), ROOT = path.resolve(at < 0 ? path.join(__dirname, '..', '..') : A.splice(at, 2)[1]);
const SOURCE = fs.existsSync(path.join(ROOT, 'lessons', 'steps-write'));      // the repo itself, not the packed copy
const FILES = A.includes('--files'), names = A.filter(a => !a.startsWith('--')), LESSONS = path.join(ROOT, 'lessons');
const read = f => fs.readFileSync(f, 'utf8'), rel = f => path.relative(ROOT, f).split(path.sep).join('/');
const faults = [], stop = (where, what, mend) => { const m = `STOPPED. ${where}: ${what}. ${mend}`.replace(/\s+/g, ' '); if (!faults.includes(m)) { faults.push(m); console.log(m); } };
const PUSH = 'Then push again. The site still shows the last good version.';
const isLesson = d => /^(?:pk|k|g[1-5])-/.test(d) && fs.existsSync(path.join(LESSONS, d, 'index.html'));
const lessons = fs.existsSync(LESSONS) ? fs.readdirSync(LESSONS).filter(isLesson).sort() : [];

// ------------------------------------------------------------------------------------------------ without a browser
// a script as a browser reads it; "" when it is fine, else what is wrong and on which line
function parse(src, name, shift) {
  try { new vm.Script(src, { filename: name, lineOffset: shift || 0 }); return ''; }
  catch (e) {
    if (/import|export|await/.test(e.message)) {                      // a module: node reads it as a file
      const f = path.join(require('os').tmpdir(), `awsaj-parse-${process.pid}.mjs`); fs.writeFileSync(f, src); const r = spawnSync(process.execPath, ['--check', f], { encoding: 'utf8' }); fs.unlinkSync(f); if (!r.status) return '';
    }
    const n = (String(e.stack).match(new RegExp(name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ':(\\d+)')) || [])[1];
    return `${e.message}${n ? ' (line ' + n + ')' : ''}`;
  }
}
const walk = (d, out = []) => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { if (/^[._]|^node_modules$/.test(e.name)) continue; const f = path.join(d, e.name); if (fs.statSync(f).isDirectory()) walk(f, out); else out.push(f); } return out; };
const missing = {};
// the data that compress_lessons.py packed into a page or a mastery.js of the live copy: "" when all of it opens, else what is wrong
function awz(t, count) {
  for (const m of t.matchAll(/__awzw?\("([^"]*)"(?:,1)?\)/g)) {
    count.packed++;
    try { const b = Buffer.from(m[1], 'base64'), r = zlib.inflateRawSync(b.subarray(4)); if (r.length !== b.readUInt32LE(0)) throw new Error('its length is wrong'); JSON.parse(r.toString('utf8')); } catch (e) { return e.message; }
  }
  return '';
}
const there = {}, exists = f => (there[f] === undefined ? (there[f] = fs.existsSync(f)) : there[f]);

function checkFiles() {
  const count = { scripts: 0, pages: 0, packed: 0 };
  const js = [path.join(ROOT, 'home'), path.join(ROOT, 'awsaj'), path.join(ROOT, 'pd'), path.join(ROOT, 'tracker'), ...['player', 'paper', 'tests', 'mastery', 'family', 'sheet', 'cards', 'student', 'intervention', 'challenge', 'reteach', 'regen', 'materials', 'pd'].map(d => path.join(LESSONS, d))]
    .filter(d => fs.existsSync(d)).flatMap(d => walk(d)).filter(f => f.endsWith('.js') && !/_test\.js$|[\\/]test[\\/]/.test(f));
  if (exists(path.join(ROOT, 'sw.js'))) js.push(path.join(ROOT, 'sw.js'));
  lessons.forEach(s => { const f = path.join(LESSONS, s, 'mastery.js'); if (exists(f)) js.push(f); });
  for (const f of js) {
    count.scripts++; const t = read(f), e = parse(t, rel(f)), z = e || SOURCE || !/mastery\.js$/.test(f) ? '' : awz(t, count);
    if (e) stop(`The script ${rel(f)} is broken, so pages that use it do not open`, e, 'Mend that line. ' + PUSH);
    if (z) stop(`The script ${rel(f)}`, `its packed data can not be opened: ${z}`, 'Look at lessons/_kit/compress_lessons.py. ' + PUSH);
  }
  // files that the player's own scripts ask for by name
  for (const f of js.filter(f => /[\\/]player[\\/][^\\/]+\.js$/.test(f))) for (const m of read(f).matchAll(/(?:PLAYER_DIR|\bDIR|\bPLAYER) ?\+ ?'((?:\.\.\/)?[\w./-]+\.(?:js|css))(?:\?[^']*)?'/g)) {
    const t = path.join(path.dirname(f), m[1]), u = path.join(LESSONS, 'player', m[1]);
    if (!exists(t) && !exists(u)) stop(`The script ${rel(f)}`, `it needs the file ${rel(u)}, which is not there`, 'Put the file back (or commit it). ' + PUSH);
  }
  const pages = [...fs.readdirSync(ROOT).filter(f => f.endsWith('.html')).map(f => path.join(ROOT, f)), path.join(LESSONS, 'paper', 'index.html'), ...lessons.map(s => path.join(LESSONS, s, 'index.html'))].filter(exists);
  for (const f of pages) {
    const t = read(f), page = rel(f), lesson = /^lessons\/(?:pk|k|g\d)-/.test(page); count.pages++;
    if (!/<\/html>/i.test(t.slice(-6000))) stop(`The page ${page}`, 'its end is missing, so it was cut off', 'Take the last good copy of the file (git log). ' + PUSH);
    const bare = t.replace(/<script\b[^>]*>[\s\S]*?<\/script>/g, m => m.slice(0, m.indexOf('>') + 1));
    for (const m of bare.matchAll(/<(?:script|link|img)\b[^>]*?\b(?:src|href)="([^"]+)"/g)) {
      const u = m[1].replace(/&amp;/g, '&').split(/[?#]/)[0]; if (!u || /^(?:[a-z]+:|\/\/|\{|\$)/i.test(u)) continue;
      const q = u.startsWith('/') ? path.join(ROOT, u) : path.join(path.dirname(f), decodeURIComponent(u));
      if (!exists(q) && !/^\/awsajacademymath\//.test(u)) (missing[rel(q)] = missing[rel(q)] || []).push(page);
    }
    let sections = (t.match(/<section\b/g) || []).length, data = /window\.LESSON\s*=/.test(t);
    for (const m of t.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/g)) {
      if (/\bsrc=/.test(m[1]) || !m[2].trim()) continue;
      const type = (/type="([^"]*)"/.exec(m[1]) || [])[1] || '', id = (/id="([^"]*)"/.exec(m[1]) || [])[1] || '', line = t.slice(0, m.index).split('\n').length - 1;
      if (/^(?:|text\/javascript|module)$/.test(type) && id !== '__data' && !/^\s*H4sI/.test(m[2])) {
        const e = parse(m[2], page, line); if (e) stop(`${lesson ? 'The lesson' : 'The page'} ${page} does not open`, e, 'Mend that line. ' + PUSH);
      } else if (id === '__data' || /^\s*H4sI/.test(m[2])) {
        count.packed++; try { JSON.parse(zlib.gunzipSync(Buffer.from(m[2].trim(), 'base64')).toString('utf8')); } catch (e) { stop(`The page ${page}`, `its packed data (${id || 'data'}) can not be opened: ${e.message}`, 'Pack it again. ' + PUSH); }
      } else if (/json/.test(type)) { try { JSON.parse(m[2]); } catch (e) { stop(`The page ${page}`, `its data (${id}) can not be read: ${e.message}`, 'Mend it. ' + PUSH); } }
    }
    const z = lesson && !SOURCE ? awz(t, count) : ''; if (z) stop(`The lesson ${page}`, `its packed data can not be opened: ${z}`, 'Look at lessons/_kit/compress_lessons.py. ' + PUSH);
    if (lesson && SOURCE && (!sections || !data)) stop(`The lesson ${page}`, !sections ? 'it has no slides' : 'its data is missing', 'Take the last good copy of the file (git log). ' + PUSH);
  }
  // the live copy's student sheets, Extra Practice and assessment pages are packed too
  if (!SOURCE) for (const f of [...lessons.flatMap(s => ['sheet.html', 'extra.html'].map(x => path.join(LESSONS, s, x))).filter(exists), ...walk(path.join(LESSONS, 'tests')).filter(f => f.endsWith('.html'))]) {
    const z = awz(read(f), count); if (z) stop(`The page ${rel(f)}`, `its packed data can not be opened: ${z}`, 'Look at lessons/_kit/compress_lessons.py. ' + PUSH);
  }
  for (const [f, P] of Object.entries(missing)) stop(P.length > 1 ? `${P.length} pages (for example ${P[0]})` : `The page ${P[0]}`, `${P.length > 1 ? 'they need' : 'it needs'} the file ${f}, which is not there`, 'Put the file back (or commit it). ' + PUSH);
  const B = path.join(LESSONS, 'bundles');
  if (fs.existsSync(B)) for (const f of fs.readdirSync(B).filter(f => f.endsWith('.z'))) {
    count.packed++; const b = fs.readFileSync(path.join(B, f));
    try { if (b.toString('latin1', 0, 4) !== 'AWZ1') throw new Error('it is not a packed file'); const r = zlib.inflateRawSync(b.subarray(8)); if (r.length !== b.readUInt32LE(4)) throw new Error('its length is wrong'); JSON.parse(r.toString('utf8')); }
    catch (e) { stop(`The packed file lessons/bundles/${f} can not be opened`, e.message, 'Run python3 lessons/_kit/publish.py --write and commit lessons/bundles. ' + PUSH); }
  }
  // the lists that the home page reads, and the papers, Steps and test help that go into the packed files
  const papers = path.join(LESSONS, 'papers');
  for (const f of [path.join(ROOT, 'home'), ...['player', 'intervention', 'exit-corrections', 'steps-write', 'guide3', 'player/res', 'player/paper_matches', 'tests/help'].map(d => path.join(LESSONS, d)), ...(fs.existsSync(papers) ? fs.readdirSync(papers).map(d => path.join(papers, d)) : [])].filter(d => fs.existsSync(d) && fs.statSync(d).isDirectory()).flatMap(d => fs.readdirSync(d).filter(x => x.endsWith('.json')).map(x => path.join(d, x))))
    try { JSON.parse(read(f)); } catch (e) { stop(`The list ${rel(f)} can not be read`, e.message, 'Mend it. ' + PUSH); }
  console.log(`files: ${count.scripts} scripts, ${count.pages} pages and ${count.packed} packed files read, ${faults.length} broken`);
}

// ------------------------------------------------------------------------------------------------ in a browser
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.pdf': 'application/pdf', '.woff2': 'font/woff2' };
const serve = () => new Promise(ok => { const s = http.createServer((q, r) => { let f = path.normalize(path.join(ROOT, decodeURIComponent(q.url.split('?')[0]))); if (f.endsWith(path.sep)) f += 'index.html';
  if (!f.startsWith(ROOT)) { r.writeHead(403); return r.end(); } fs.readFile(f, (e, b) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(b); }); });
  s.listen(0, '127.0.0.1', () => ok({ port: s.address().port, close: () => s.close() })); });

// the first lesson, one in the middle and the last of each grade
function some() {
  const G = {}; lessons.filter(s => !/mixed-review/.test(s)).forEach(s => (G[s.split('-')[0]] = G[s.split('-')[0]] || []).push(s));
  return Object.values(G).flatMap(L => [...new Set([L[0], L[L.length >> 1], L[L.length - 1]])]);
}

// runs in the page: is each part of a lesson there, and do Show answer and the Guide work?
async function lookAt(sections) {
  const P = window.AwsajPlayer, bad = [], wait = ms => new Promise(r => setTimeout(r, ms)), S = P.slides, name = i => { const b = S[i].querySelector('.bar span'), n = S[i].querySelector('.badge.pb'); return `slide ${i + 1} (${(b && b.textContent.trim()) || S[i].dataset.sec}${n ? ' ' + n.textContent.trim() : ''})`; };
  if (S.length < sections) bad.push(`it shows ${S.length} slides, the page has ${sections}`);
  const until = async f => { for (let i = 0; i < 60; i++) { try { if (f()) return true; } catch (e) { /* not yet */ } await wait(50); } return false; };
  for (const part of ['I Do', 'We Do', 'You Do', 'Exit', 'Homework']) {
    const i = S.findIndex(s => s.dataset.sec === part && !('ms' in s.dataset) && s.querySelector('.badge')); if (i < 0) { if (part === 'Homework' ? window.__wantsHomework : part === 'You Do') bad.push(`it has no ${part} slide`); continue; }
    P.nav.go(i, -1);
    if (!await until(() => P.nav.cur() === i)) { bad.push(`${name(i)} does not open`); continue; }
    if (!await until(() => P.answer.has())) { bad.push(`${name(i)} has no Show answer`); continue; }
    if (!P.answer.shown()) P.answer.toggle();
    if (!await until(() => P.answer.shown())) bad.push(`Show answer does nothing on ${name(i)}`);
  }
  const i = S.findIndex(s => s.dataset.sec === 'You Do' && s.querySelector('.badge')); if (i >= 0) P.nav.go(i, -1);
  P.guide(true);
  if (!await until(() => { const g = document.querySelector('#guideBody') || document.querySelector('#guide'); return g && g.textContent.trim().length > 40; })) bad.push('its Guide is empty');
  return bad;
}

// a page that hangs (a script that never ends) must be a fault, not a check that waits for ever
const inTime = (s, job) => { let t; return Promise.race([job, new Promise((_, no) => { t = setTimeout(() => no(new Error(`it hangs: nothing for ${s} seconds`)), s * 1000); })]).finally(() => clearTimeout(t)); };

// has the lesson a homework in its packed file? (a packed file that does not open is named by --files)
const homework = s => { try { return /papers\/homework-core/.test(zlib.inflateRawSync(fs.readFileSync(path.join(LESSONS, 'bundles', s + '.z')).subarray(8)).toString('utf8')); } catch (e) { return false; } };

async function checkBrowser() {
  let chromium; try { ({ chromium } = require('playwright')); } catch (e) { console.log('STOPPED. The lessons could not be opened to check them: the browser is not installed. Run the publish again (Actions, "Re-run all jobs"). The site still shows the last good version.'); process.exit(1); }
  let b; try { b = await chromium.launch(); } catch (e) { return stop('The lessons could not be opened to check them', 'the browser does not start: ' + String(e.message || e).replace(/[╔╗╚╝═║]/g, ' ').trim().slice(0, 200), 'Run the publish again (Actions, "Re-run all jobs"). The site still shows the last good version.'); }
  const srv = await serve(), site = `http://127.0.0.1:${srv.port}/`, t0 = Date.now(), L = names.length ? names : some(), jobs = [];
  const mend = f => `Open it on your computer to see it${f ? '' : ' (node lessons/_kit/player_check.js opens it too)'}, and mend what your change did. ` + PUSH;
  // one page: errors in its scripts and missing files are faults; then test() says what else is wrong. A fault counts when it is there twice.
  const open = (what, url, ready, test, arg) => jobs.push(async () => {
    let bad = [];
    for (let go = 0; go < 2; go++) {
      bad = []; const x = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
      await x.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false, configurable: true }); try { localStorage.setItem('awsajPlayer:tour', 'done'); } catch (e) { /* no storage */ } });
      const p = await x.newPage(); p.setDefaultTimeout(30000);
      p.on('pageerror', e => bad.push('a script stopped with the error "' + String(e.message || e).slice(0, 140) + '"' + ((String(e.stack).match(/\/((?:lessons|home)\/[\w./-]+\.js):(\d+)/) || []).slice(1).reduce((s, v, k) => s + (k ? ', line ' : ' in ') + v, ''))));
      p.on('response', r => { const u = r.url(); if (r.status() === 404 && u.startsWith(site) && /\.(?:js|css|z)(?:\?|$)/.test(u)) bad.push('the file ' + u.slice(site.length).split('?')[0] + ' is not there'); });
      try {
        await p.route(/^https?:\/\/(?!127\.0\.0\.1|localhost)/, r => r.abort());
        await inTime(90, (async () => {
          await p.goto(site + url, { waitUntil: 'load' });
          const ok = await p.waitForFunction(ready, null, { timeout: go ? 40000 : 20000 }).then(() => 1, () => 0);
          if (!ok) bad.unshift('it does not open: it stays empty or never gets ready'); else { await p.waitForTimeout(300); bad.push(...await p.evaluate(test, arg)); }
        })());
      } catch (e) { bad.push('it does not open: ' + String(e).split('\n')[0].slice(0, 160)); }
      await inTime(20, x.close()).catch(() => 0); if (!bad.length) break;
    }
    [...new Set(bad)].slice(0, 4).forEach(w => stop(what, w, mend(what.startsWith('The home'))));
  });
  for (const s of L) {
    const t = read(path.join(LESSONS, s, 'index.html')), n = (t.match(/<section\b[^>]*data-sec=/g) || []).length;
    const title = (/<title>([^<]*)/.exec(t) || [])[1] || s, hw = homework(s);
    open(`The lesson "${title}" (lessons/${s}/)`, `lessons/${s}/index.html`, () => window.AwsajPlayer && AwsajPlayer.slides && AwsajPlayer.slides.length && AwsajPlayer.nav && AwsajPlayer.answer && window.AwsajMagic && document.readyState === 'complete',
      `(${lookAt})(${n})`.replace('window.__wantsHomework', String(hw)));
  }
  if (!names.length) {
    const s = lessons.find(x => /^g3-/.test(x) && fs.existsSync(path.join(LESSONS, x, 'sheet.html')));
    open('The home page (index.html)', 'index.html', () => document.readyState === 'complete' && document.querySelectorAll('button[data-tile]').length > 6, async () => {
      const wait = f => new Promise(ok => { let n = 0; const t = setInterval(() => { if (f() || ++n > 100) { clearInterval(t); ok(f()); } }, 50); });
      document.querySelector('button[data-tile="G3"]').click();
      return await wait(() => /Grade 3/.test((document.querySelector('h1') || {}).textContent) && document.querySelectorAll('a[href*="lessons/g3-"]').length > 5) ? [] : ['Grade 3 does not open: it shows no lessons'];
    });
    open(`The student sheet of ${s} (lessons/${s}/sheet.html)`, `lessons/${s}/sheet.html`, () => document.readyState === 'complete', () => (document.querySelectorAll('[data-q]').length ? [] : ['it shows no problems']));
    const h = ['lessons/papers/' + s + '/homework-core.json'];
    h.forEach(f => open(`The homework of ${s} (${f})`, 'lessons/paper/index.html?src=' + f, () => document.readyState === 'complete' && (document.querySelector('.pp-fail') || document.querySelectorAll('.badge, .pp-no, .pp-pr').length > 3), () => (document.querySelector('.pp-fail') ? ['it says "' + document.querySelector('.pp-fail').innerText.replace(/\s+/g, ' ').slice(0, 120) + '"'] : [])));
  }
  await Promise.all(Array.from({ length: 4 }, async () => { while (jobs.length) await jobs.shift()(); }));
  await b.close(); srv.close();
  console.log(`opened: ${L.length} lessons${names.length ? '' : ', the home page, a sheet and a homework'} in ${Math.round((Date.now() - t0) / 1000)} seconds, ${faults.length} faults`);
}

(async () => {
  const grades = new Set(lessons.map(s => s.split('-')[0]));                 // a folder without lessons is not "nothing wrong"
  for (const s of names) if (!lessons.includes(s)) stop(`The lesson ${s}`, 'there is no lesson with this name', 'Look at the name.');
  if (grades.size < 7) stop('The lessons', `only ${grades.size} of the 7 grades have lessons in ${path.join(ROOT, 'lessons')}`, 'Put the folders back (or commit them). ' + PUSH);
  if (faults.length) return process.exit(1);
  if (FILES) checkFiles(); else await checkBrowser(); process.exit(faults.length ? 1 : 0);
})().catch(e => { console.error(e); stop('The check "does the site open" could not finish', String(e.message || e).slice(0, 200), 'Look at the log above and mend it. ' + PUSH); process.exit(1); });
