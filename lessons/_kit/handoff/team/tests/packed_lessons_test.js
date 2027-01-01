// packed_lessons_test.js: the live site's packed lesson pages (compress_lessons.py) show the same as the repo's plain ones.
// Make two copies first:  python3 lessons/_kit/publish.py --stage PLAIN;  python3 lessons/_kit/publish.py --stage PACKED --compress
// Usage: node packed_lessons_test.js PLAIN PACKED [screenshot folder]      (PART=2 runs only part 2)
// Give PLAIN twice to see what differs from run to run by itself.
//  1. every lesson: the data read from the packed page is the same as from the plain page, both ways of reading it
//  2. one lesson per grade in the player: same data after loading, same picture on 3 slides and with the Guide, no new errors
//  3. the readers of other lessons' pages: Stations, the Short lesson, the print pack's sheet map
//  5. the web copies of the papers (sheet.html, extra.html, lessons/tests): every one opens to the same text as the plain file, and the
//     screens that read them look the same: the sheet, its key, the lesson's PDF view, the student page, Assign, the Catch-up paper,
//     an assessment on paper and on the board
//  4. load time, on a slow line with a slow computer (medians)
require('./teacher_view.js');
const fs = require('fs'), path = require('path'), http = require('http'), zlib = require('zlib'), vm = require('vm');
const { chromium } = require('playwright');
const [PLAIN, PACKED, SHOTS] = process.argv.slice(2);
if (!PACKED) { console.log('usage: node packed_lessons_test.js PLAIN PACKED [shots]'); process.exit(2); }
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const TYPES = { '.html': 'text/html', '.js': 'application/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.pdf': 'application/pdf' };
const gz = new Map();
function serve(dir) {       // gzips text, as GitHub Pages does
  return new Promise(done => { const s = http.createServer((q, r) => {
    let f = path.join(dir, decodeURIComponent(new URL(q.url, 'http://x').pathname)); if (f.endsWith('/')) f += 'index.html';
    fs.readFile(f, (e, b) => { if (e) { r.writeHead(404); return r.end(); }
      const ext = path.extname(f), h = { 'Content-Type': TYPES[ext] || 'application/octet-stream', 'Cache-Control': 'max-age=600' };
      if (/^\.(html|js|css|json|svg)$/.test(ext)) { if (!gz.has(f)) gz.set(f, zlib.gzipSync(b)); b = gz.get(f); h['Content-Encoding'] = 'gzip'; }
      r.writeHead(200, h); r.end(b); }); }).listen(0, () => done({ url: `http://localhost:${s.address().port}/`, close: () => s.close() })); });
}
const LESSONS = fs.readdirSync(path.join(PLAIN, 'lessons')).filter(s => /^(pk|k|g[1-5])-/.test(s) && fs.existsSync(path.join(PLAIN, 'lessons', s, 'index.html')));
const read = (d, s) => fs.readFileSync(path.join(d, 'lessons', s, 'index.html'), 'utf8');

function everyLesson() {
  const win = { fetch: () => { } }, box = vm.createContext({ window: win, atob, TextDecoder, Uint8Array, Uint16Array, URL, Promise, JSON, Object, String, Response: function () { }, location: { href: 'http://x/' } });
  vm.runInContext(fs.readFileSync(path.join(PACKED, 'lessons/player/databundles.js'), 'utf8'), box);
  const run = h => { const w = { __awz: win.__awz }; for (const m of h.matchAll(/<script>((?:window\.LESSON = |Object\.assign\(window\.LESSON).*)<\/script>/g)) vm.runInNewContext(m[1], { window: w, __awz: win.__awz }); return JSON.stringify(w.LESSON); };
  let bad = [], packed = 0, slides = 0;
  for (const s of LESSONS) {
    const a = read(PLAIN, s), b = read(PACKED, s), want = run(a);
    if (/__awz\("/.test(b)) packed++; if (/__awzw\("/.test(b)) slides++;
    const rest = h => h.replace(/<script src="\.\.\/player\/databundles\.js\?v=2"><\/script>(?:\n(?=<script>window))?/, '').replace(/<script>(window\.LESSON = |Object\.assign\(window\.LESSON).*<\/script>/g, '');
    if (run(b) !== want || JSON.stringify(win.awsajLessonOf(b)) !== want || JSON.stringify(win.awsajLessonOf(a)) !== want || rest(a) !== rest(win.awsajPageOf(b)) || win.awsajPageOf(a) !== a) bad.push(s);
  }
  ok(!bad.length, `${bad.length} lessons differ, e.g. ${bad.slice(0, 3)}`); ok(packed === LESSONS.length, `${packed} of ${LESSONS.length} lessons are packed`); ok(slides === LESSONS.length, `${slides} of ${LESSONS.length} lessons have packed slides`);
  console.log(`1. ${LESSONS.length} lessons read, ${packed} packed, ${bad.length} different`);
}

async function open(b, url, wait = 2500) {
  const c = await b.newContext({ viewport: { width: 1600, height: 900 }, serviceWorkers: 'block' }), p = await c.newPage(), errs = [];
  await p.route(/^https?:\/\/(?!localhost)/, r => r.abort());
  await p.addInitScript(() => Object.defineProperty(navigator, 'webdriver', { get: () => false }));
  await p.clock.setFixedTime(new Date('2027-01-05T09:00:00'));       // the lesson clocks stand still
  p.on('pageerror', e => errs.push(String(e.message)));
  await p.goto(url, { waitUntil: 'load' }); await p.waitForTimeout(wait);
  return { c, p, errs };
}

// pixels that differ clearly: more than 40 of 255 from every pixel within 2 px on the other picture. (Two loads of the SAME
// page differ a little too: text edges by a shade, and Focus zooms to a place 1 px left or right.)
async function pixels(p, x, y) {
  return p.evaluate(async ims => { const d = [];
    for (const s of ims) { const i = new Image(); i.src = 'data:image/png;base64,' + s; await i.decode(); const c = document.createElement('canvas'); c.width = i.width; c.height = i.height;
      const g = c.getContext('2d'); g.drawImage(i, 0, 0); d.push(g.getImageData(0, 0, c.width, c.height).data); }
    const W = 1600, [a, c] = d, far = (i, j) => Math.max(Math.abs(a[i] - c[j]), Math.abs(a[i + 1] - c[j + 1]), Math.abs(a[i + 2] - c[j + 2])) > 40;
    let n = 0;
    for (let i = 0; i < a.length; i += 4) { if (!far(i, i)) continue; let near = false;
      for (let y = -2; y <= 2 && !near; y++) for (let x = -2; x <= 2 && !near; x++) { const j = i + (y * W + x) * 4; if (j >= 0 && j < c.length && !far(i, j)) near = true; }
      if (!near) n++; }
    return n; }, [x.toString('base64'), y.toString('base64')]);
}

async function player(b, A, B) {
  const cmp = await b.newPage(), noPort = s => String(s).replace(/localhost:\d+/g, 'site');
  const pick = ['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5'].map(g => { const l = LESSONS.filter(s => s.startsWith(g + '-')); return l[Math.floor(l.length / 2)]; });      // ONLY=slug,slug: these lessons only
  if (process.env.ONLY) pick.splice(0, 9, ...process.env.ONLY.split(','));
  const Q = '/index.html?layout=aplus&bar=simple';
  // two loads of the SAME page can differ (Focus settles a little differently; the lesson parts bar is sometimes wider), so
  // a lesson whose pictures differ is loaded again, up to 8 times: a real difference is there every time
  const one = async s => { for (let i = 1; ; i++) { const bad = await look(s); if (!bad.length || i === 8) { ok(!bad.length, `${s}: ${bad.join('; ')}`); return; } } };
  const look = async s => { const bad = [], ok = (c, m) => { if (!c) bad.push(m); };
    const two = await Promise.all([A, B].map(u => open(b, u + 'lessons/' + s + Q)));
    const data = await Promise.all(two.map(t => t.p.evaluate(() => JSON.stringify(window.LESSON))));
    ok(data[0] && noPort(data[0]) === noPort(data[1]), s + ': window.LESSON after loading');
    ok(two[0].errs.join() === two[1].errs.join(), `${s}: errors ${two[1].errs}`);
    const shot = async (tag) => { const im = [];
      for (const t of two) { let x = null; for (let j = 0; j < 12; j++) { const y = await t.p.screenshot({ animations: 'disabled' }); if (x && x.equals(y)) break; x = y; await t.p.waitForTimeout(250); } im.push(x); }      // still: two pictures in a row are the same
      const n = im[0].equals(im[1]) ? 0 : await pixels(cmp, im[0], im[1]), same = n <= 20;      // (Focus can stop part of a pixel away: a few points on the edge of one line)
      ok(same, `${s}: ${tag} looks different (${n})`);
      if (SHOTS && (tag === 'guide' || !same)) { fs.mkdirSync(SHOTS, { recursive: true }); im.forEach((x, i) => fs.writeFileSync(path.join(SHOTS, `${s}-${tag}-${i ? 'packed' : 'plain'}.png`), x)); } };
    await shot('first');
    for (const n of [5, 10]) { for (const t of two) { for (let i = 0; i < 5; i++) { await t.p.keyboard.press('ArrowRight'); await t.p.waitForTimeout(120); } } await two[0].p.waitForTimeout(900); await shot('slide' + n); }
    for (const t of two) await t.p.evaluate(() => { const g = [...document.querySelectorAll('button')].find(x => /^\s*(Guide|Teacher guide)\s*$/i.test(x.textContent) && x.offsetParent); if (g) g.click(); });
    await two[0].p.waitForTimeout(1200); await shot('guide');
    const txt = await Promise.all(two.map(t => t.p.evaluate(() => document.body.innerText)));
    let k = 0; while (k < txt[0].length && txt[0][k] === txt[1][k]) k++;
    ok(txt[0] === txt[1], `${s}: words on the page: "${txt[0].slice(k - 30, k + 40)}" / "${txt[1].slice(k - 30, k + 40)}"`);
    for (const t of two) await t.c.close();
    return bad;
  };
  for (let i = 0; i < pick.length; i += 3) await Promise.all(pick.slice(i, i + 3).map(one));
  console.log('2. player: ' + pick.join(', '));
}

async function readers(b, A, B) {
  const s = 'g3-what-is-area', out = [];
  for (const u of [A, B]) {
    const t = await open(b, u + 'index.html#stations=lessons/' + s + '/', 4000);
    const st = await t.p.evaluate(() => document.body.innerText); await t.c.close();
    const l = await open(b, u + 'lessons/' + s + '/index.html?layout=aplus&bar=simple');
    const sh = await l.p.evaluate(async slug => { const S = window.AwsajShort, k = S ? Object.keys(S) : [], f = S && (S.loadLesson || (S._ && S._.loadLesson));
      const h = await (await fetch('../' + slug + '/index.html')).text(), L = window.awsajLessonOf(h);
      return { api: k.join(), load: !!f, title: L && L.title, gp: Object.keys((L && L.guideProblems) || {}).length, map: ((L && L.sheetMap) || []).length }; }, s);
    // the Short lesson from the Lesson menu
    const short = await l.p.evaluate(async () => { const S = window.AwsajShort; if (S && S.open) { S.open(); await new Promise(r => setTimeout(r, 3500)); } return document.body.innerText; });
    out.push({ st, sh: JSON.stringify(sh), short, errs: l.errs.join() }); await l.c.close();
  }
  console.log('3. readers: ' + out[1].sh + `; Stations ${out[1].st.length} letters, Short lesson ${out[1].short.length} letters`);
  ok(/small group/i.test(out[1].st), 'Stations opened'); ok(out[0].st === out[1].st, 'Stations: same words');
  ok(out[0].sh === out[1].sh, 'lesson read from its page'); ok(/"map":[1-9]/.test(out[1].sh), 'sheet map found');
  out.forEach(o => { o.short = o.short.split('\n').map(x => x.trim()).filter(Boolean).sort().join('\n'); });      // the ? and Feedback buttons come in either order, whichever file loads first
  let q = 0; while (q < out[0].short.length && out[0].short[q] === out[1].short[q]) q++;
  ok(out[0].short === out[1].short, `Short lesson: same words: "${out[0].short.slice(q - 60, q + 80)}" / "${out[1].short.slice(q - 60, q + 80)}"`); ok(out[0].errs === out[1].errs, 'errors: ' + out[1].errs);
}

function everyPaper() {
  const win = { fetch: () => { } }, box = vm.createContext({ window: win, atob, TextDecoder, Uint8Array, Uint16Array, URL, Promise, JSON, Object, String, Response: function () { }, location: { href: 'http://x/' } });
  vm.runInContext(fs.readFileSync(path.join(PACKED, 'lessons/player/databundles.js'), 'utf8'), box);
  const walk = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]);
  const F = LESSONS.flatMap(s => ['sheet.html', 'extra.html'].map(x => path.join(PLAIN, 'lessons', s, x))).filter(f => fs.existsSync(f)).concat(walk(path.join(PLAIN, 'lessons/tests')).filter(f => f.endsWith('.html')));
  const bad = []; let packed = 0;
  for (const f of F) { const r = path.relative(PLAIN, f), a = fs.readFileSync(f, 'utf8'), b = fs.readFileSync(path.join(PACKED, r), 'utf8'), m = /src="([^"]*databundles\.js)\?v=3"/.exec(b); if (m) packed++;
    if (win.awsajPageOf(b) !== a || win.awsajPageOf(a) !== a || (m && !fs.existsSync(path.join(PACKED, path.dirname(r), m[1])))) bad.push(r); }
  ok(!bad.length, `${bad.length} papers differ, e.g. ${bad.slice(0, 3)}`); ok(packed > 2700, `only ${packed} papers are packed`);
  console.log(`5. ${F.length} papers read, ${packed} packed, ${bad.length} different`);
}

async function papers(b, A, B) {
  const cmp = await b.newPage(), T = 'lessons/tests/' + fs.readdirSync(path.join(PLAIN, 'lessons/tests')).find(d => /^g3-/.test(d) && fs.existsSync(path.join(PLAIN, 'lessons/tests', d, 'standard-pre.html'))) + '/standard-pre';
  const key = T.replace('lessons/tests/', ''), P = '?layout=aplus&bar=simple', G = ['k-compare-any-two-numbers', 'g3-what-is-area', 'g5-miles-and-kilometres'].filter(s => LESSONS.includes(s));
  const view = async p => { await p.evaluate(() => { const x = [...document.querySelectorAll('button')].find(e => /^\s*PDF\s*$/.test(e.textContent) && e.offsetParent); if (x) x.click(); }); await p.waitForFunction(() => document.querySelectorAll('iframe.hframe').length > 1, null, { timeout: 20000 }); await p.waitForTimeout(2500); };
  const assign = async p => { await p.evaluate(() => { const x = document.createElement('button'); x.dataset.assignLesson = 'lessons/g3-what-is-area/'; document.body.append(x); window.__ab = x; }); await p.evaluate(async () => { if (!window.AwsajAssign) await new Promise(ok => { const s = document.createElement('script'); s.src = new URL('/lessons/student/assign.js', location.origin).href; s.onload = ok; document.head.append(s); }); window.__ab.click(); }); await p.waitForFunction(() => /\d problems/.test((document.querySelector('.asg') || {}).innerText || ''), null, { timeout: 15000 }); };
  const jobs = [...G.flatMap(s => [['sheet ' + s, `lessons/${s}/sheet.html`], ['sheet key ' + s, `lessons/${s}/sheet.html?key`], ['extra ' + s, `lessons/${s}/extra.html`], ['PDF view ' + s, `lessons/${s}/index.html${P}`, view]]),
    ['student page, lesson', 'lessons/student/index.html?l=g3-what-is-area&p=youdo,exit'], ['student page, assessment', 'lessons/student/index.html?t=' + key], ['Catch-up paper', 'lessons/intervention/catchup-paper.html?l=g3-what-is-area'],
    ['assessment page', T + '.html'], ['assessment on paper', `lessons/tests/view.html?paper=${T}.pdf&mode=paper&name=Test`], ['assessment on the board', `lessons/tests/view.html?paper=${T}.pdf&mode=board&name=Test`],
    ['Assign on a strand page', 'lessons/intervention/index.html', assign], ['Assign on the home page', 'index.html', assign]];
  const one = async ([name, url, act]) => { let why = '';
    for (let i = 0; i < 3; i++) { why = ''; const two = await Promise.all([A, B].map(u => open(b, u + url, 3500)));
      try { if (act) await Promise.all(two.map(t => act(t.p)));
        const txt = await Promise.all(two.map(t => t.p.evaluate(async () => { const all = d => d.body.innerText + [...d.querySelectorAll('iframe')].map(f => { try { return all(f.contentDocument); } catch (e) { return ''; } }).join('|'); return all(document); })));
        const dom = await Promise.all(two.map(t => t.p.evaluate(() => document.querySelectorAll('*').length + ' ' + [...document.querySelectorAll('[data-q]')].map(x => { const r = x.getBoundingClientRect(); return [x.dataset.q, Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)]; }).join(' '))));
        const im = await Promise.all(two.map(t => t.p.screenshot({ animations: 'disabled' }))), n = im[0].equals(im[1]) ? 0 : await pixels(cmp, im[0], im[1]);
        if (txt[0].length < 40) why += ` nothing on the page (${txt[0].length} letters);`; if (txt[0] !== txt[1]) why += ' other words;'; if (!act && !/view|student/.test(url) && dom[0] !== dom[1]) why += ' other boxes or places;'; if (n > 20) why += ` looks different (${n});`; if (two[0].errs.join() !== two[1].errs.join()) why += ' errors: ' + two[1].errs + ';';
        if (SHOTS) { fs.mkdirSync(SHOTS, { recursive: true }); im.forEach((x, k) => fs.writeFileSync(path.join(SHOTS, `paper-${name.replace(/\W+/g, '-')}-${k ? 'packed' : 'plain'}.png`), x)); }
      } catch (e) { why = ' ' + String(e.message).split('\n')[0]; }
      for (const t of two) await t.c.close(); if (!why) break; }
    ok(!why, name + ':' + why); console.log((why ? '   no   ' : '   same ') + name); };
  for (let i = 0; i < jobs.length; i += 3) await Promise.all(jobs.slice(i, i + 3).map(one));
}

async function speed(b, A, B) {
  const s = 'g3-what-is-area', T = [[], []], KB = [0, 0];
  for (let r = 0; r < 5; r++) for (const i of r % 2 ? [1, 0] : [0, 1]) {
    const c = await b.newContext({ viewport: { width: 1600, height: 900 }, serviceWorkers: 'block' }), p = await c.newPage(), cdp = await c.newCDPSession(p);
    await p.route(/^https?:\/\/(?!localhost)/, x => x.abort());
    await cdp.send('Network.enable'); let n = 0; cdp.on('Network.loadingFinished', e => { n += e.encodedDataLength; });
    await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 60, downloadThroughput: 10e6 / 8, uploadThroughput: 5e6 / 8 });
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
    await p.goto([A, B][i] + 'lessons/' + s + '/index.html?layout=aplus&bar=simple', { waitUntil: 'load' });
    T[i].push(await p.evaluate(() => { const t = performance.getEntriesByType('navigation')[0]; return [t.domContentLoadedEventEnd, t.loadEventEnd]; })); KB[i] = n / 1000; await c.close();
  }
  const med = (a, k) => Math.round(a.map(x => x[k]).sort((x, y) => x - y)[2]);
  console.log(`4. load, 10 Mbps and a 4 times slower computer: plain ready ${med(T[0], 0)} ms, done ${med(T[0], 1)} ms, ${KB[0].toFixed(0)} KB; packed ready ${med(T[1], 0)} ms, done ${med(T[1], 1)} ms, ${KB[1].toFixed(0)} KB`);
  ok(med(T[1], 0) <= med(T[0], 0) * 1.1, 'packed page is ready no later (10% allowed)');
}

(async () => {
  const run = n => !process.env.PART || process.env.PART.includes(n);
  if (run('1')) everyLesson(); if (run('5')) everyPaper();
  const A = await serve(PLAIN), B = await serve(PACKED), b = await chromium.launch();
  try { if (run('2')) await player(b, A.url, B.url); if (run('3')) await readers(b, A.url, B.url); if (run('5')) await papers(b, A.url, B.url); if (run('4')) await speed(b, A.url, B.url); }
  finally { await b.close(); A.close(); B.close(); }
  console.log(`${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
