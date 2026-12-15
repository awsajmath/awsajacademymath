// Paper player (lessons/paper/, handoff/assessment-player/PAPER_ITEM_FORMAT.md): an assessment or warm-up in the lesson player,
// one question per slide.  python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/paper_player_test.js PORT
//  - a unit assessment (?pdf= the paper): opens in A+ and classic, a title slide then one slide per question, every cut-out loads,
//    Contents lists "Question n", → moves through every question
//  - student view: no answer anywhere in the page or in window.LESSON (not just hidden), no Answer button, no read-aloud
//    play button (Tim, 4 Dec); cut-outs load from RAW_BASE (raw.githubusercontent.com), the site's copy if that fails
//  - key view (?pdf= the key): Show answer reveals one step per click, the last step holds the answer, then Hide
//  - the strand (Form A) and rung shapes and the generic format (the warm-up sample) open too
//  - the assessment strip on a strand page has Slides and Key slides links that open
//  - no console errors or failed requests; no "test" in the shown text
//  - S9: on a lesson's PDF (Sheet view) a top-bar problem dot stays on the PDF and focuses its problem (Learn and Extra Practice
//    open their slides); the Slides switch then opens that problem's own slide
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8982);
const BASE = `http://127.0.0.1:${PORT}/`;
const SHOTS = process.argv.slice(2).find(a => !/^\d+$/.test(a)) || '';      // a folder for the corner button screenshots
const ROOT = path.resolve(__dirname, '../../../../..');
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };

async function open(b, url) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
  const p = await ctx.newPage(); p.errs = [];
  p.on('console', m => { if (m.type() === 'error') p.errs.push(m.text()); });
  p.on('pageerror', e => p.errs.push(String(e)));
  p.on('response', r => { if (r.status() >= 400) p.errs.push(r.status() + ' ' + r.url()); });
  p.on('requestfailed', r => { if (!/fonts\.g|favicon/.test(r.url())) p.errs.push('failed ' + r.url()); });
  await p.goto(BASE + url, { waitUntil: 'load' });
  await p.waitForFunction(() => window.AwsajPaper && window.AwsajNav, null, { timeout: 15000 }).catch(() => { });
  await p.waitForTimeout(1200);
  return p;
}
const formItems = (rel, ver, form) => { const d = JSON.parse(fs.readFileSync(path.join(ROOT, rel), 'utf8')); return d.versions[ver].forms[form].items; };
const shown = p => p.evaluate(() => document.body.innerText);

(async () => {
  const b = await chromium.launch();
  const ITEMS = formItems('lessons/tests/g5-operations-and-algebra/items.json', 'standard', 'pre');
  const N = ITEMS.length;

  for (const layout of ['aplus', 'classic']) {
    const L = `unit assessment, student view (${layout})`;
    const p = await open(b, `lessons/paper/?pdf=lessons/tests/g5-operations-and-algebra/standard-pre.pdf&layout=${layout}`);
    ok(layout !== 'aplus' || await p.evaluate(() => document.documentElement.classList.contains('aplus')), `${L}: A+ layout is on`);
    const info = await p.evaluate(() => ({ slides: document.querySelectorAll('#stage section').length, q: document.querySelectorAll('#stage section[data-sec="Question"]').length,
      title: document.title, toc: ((window.AwsajNav || {}).toc || []).map(pt => pt.items.map(i => i.label)).flat() }));
    ok(info.slides === N + 1 && info.q === N, `${L}: title slide + ${N} question slides ${JSON.stringify(info)}`);
    ok(info.toc.length === N && info.toc[0] === 'Question 1', `${L}: Contents lists the questions ${JSON.stringify(info.toc)}`);
    ok(/Algebra: Pre-assessment/.test(info.title), `${L}: page title ${info.title}`);
    // every key-only value and field name is absent from the page and from window.LESSON
    const html = await p.evaluate(() => document.documentElement.innerHTML + JSON.stringify(window.LESSON));
    ok(!/answer_full|paper_answer|"accept"|pp-kd|pp-kp|pp-add|data-an|class="answer/.test(html), `${L}: no key fields in the page`);
    const leaks = ITEMS.map(it => it.answer_full).filter(a => a && a.length > 4 && html.includes(a));
    ok(!leaks.length, `${L}: no full answer text in the page ${JSON.stringify(leaks)}`);
    ok(await p.evaluate(() => !document.querySelector('#stage .answer')), `${L}: no answer element`);
    // move through every question with → (classic: next button; A+: arrow key)
    const seen = [];
    for (let i = 0; i < N; i++) {
      await p.keyboard.press('ArrowRight'); await p.waitForTimeout(250);
      seen.push(await p.evaluate(() => { const s = document.querySelector('#stage section.on'), im = s && s.querySelector('img');
        return { q: s && s.dataset.q, img: im ? im.complete && im.naturalWidth > 0 : !!s.querySelector('.pp-card .pp-fig svg, .pp-card .pp-aline'),
          ans: (() => { const a = document.getElementById('ansBtn'), h = document.getElementById('apHdrAns'); return (a && a.style.display !== 'none') || (h && !h.hidden); })(),
          say: document.querySelectorAll('.pp-say, [aria-label*="aloud" i]').length, raw: !im || !/\/paper\//.test(im.getAttribute('src')) || /^https:\/\/raw\.githubusercontent\.com\/timjmills\/awsajacademymath\/main\/lessons\/tests\//.test(im.dataset.raw || '') }; }));
    }
    ok(seen.map(s => s.q).join() === ITEMS.map((_, i) => 'q-' + (i + 1)).join(), `${L}: → goes through every question ${JSON.stringify(seen.map(s => s.q))}`);
    ok(seen.every(s => s.img), `${L}: every question shows its drawing or cut-out`);
    ok(seen.every(s => !s.ans), `${L}: no Answer button on any question`);
    ok(seen.every(s => !s.say), `${L}: no read-aloud play button at all (Tim, 4 Dec)`);
    ok(seen.every(s => s.raw), `${L}: cut-outs load from RAW_BASE (GitHub)`);
    ok(!/\btests?\b/i.test(await shown(p)), `${L}: no "test" in the shown text`);
    ok(!p.errs.length, `${L}: no console errors ${JSON.stringify(p.errs.slice(0, 5))}`);
    await p.context().close();
  }

  { // key view (DESIGN_RULES 4b): Show steps one at a time (Next, Back, Start over, "Step k of n"); Show answer = the final answer only
    const L = 'unit assessment, key view';
    const p = await open(b, 'lessons/paper/?pdf=lessons/tests/g5-operations-and-algebra/standard-pre-key.pdf&layout=aplus');
    ok(await p.evaluate(() => window.AwsajPaper.key && document.querySelectorAll('#stage .pp-kp').length), `${L}: the key view has Show steps`);
    await p.keyboard.press('ArrowRight'); await p.waitForTimeout(200);
    for (const [i, it] of ITEMS.entries()) {
      const S = '#stage section.on';
      const st0 = await p.evaluate(S => { const kp = document.querySelector(S + ' .pp-kp'); return kp ? { n: +kp.dataset.n, on: kp.querySelectorAll('.pp-step.pp-on').length, of: kp.querySelector('.pp-of').textContent,
        done: document.querySelector(S).classList.contains('pp-done'), ans: document.querySelector(S + ' .pp-ans').hidden } : null; }, S);
      ok(st0 && st0.n >= 1 && st0.on === 0 && st0.of === `Step 0 of ${st0.n}` && !st0.done && st0.ans, `${L} Q${it.n}: nothing shown at first ${JSON.stringify(st0)}`);
      const seen = [];
      for (let c = 0; c < st0.n; c++) { await p.click(S + ' .pp-kb [data-step="next"]'); await p.waitForTimeout(80);
        seen.push(await p.evaluate(S => { const kp = document.querySelector(S + ' .pp-kp'); return [kp.querySelectorAll('.pp-step.pp-on').length, kp.querySelectorAll('.pp-step.pp-now').length, kp.querySelector('.pp-of').textContent, document.querySelector(S).classList.contains('pp-done')]; }, S)); }
      ok(seen.every((x, k) => x[0] === k + 1 && x[1] === 1 && x[2] === `Step ${k + 1} of ${st0.n}` && x[3] === (k === st0.n - 1)), `${L} Q${it.n}: one step per Next, one current step, done only at the last ${JSON.stringify(seen)}`);
      if (st0.n > 1) { await p.click(S + ' .pp-kb [data-step="back"]'); await p.waitForTimeout(80);
        ok(await p.evaluate(S => document.querySelectorAll(S + ' .pp-step.pp-on').length, S) === st0.n - 1, `${L} Q${it.n}: Back a step`); }
      await p.click(S + ' .pp-kb [data-step="start"]'); await p.waitForTimeout(80);
      ok(await p.evaluate(S => document.querySelectorAll(S + ' .pp-step.pp-on').length === 0 && !document.querySelector(S).classList.contains('pp-done'), S), `${L} Q${it.n}: Start over`);
      await p.click('#apHdrAns'); await p.waitForTimeout(120);
      const a = await p.evaluate(S => ({ shown: !document.querySelector(S + ' .pp-ans').hidden, t: document.querySelector(S + ' .pp-ans').textContent.replace(/\s+/g, ''), steps: document.querySelectorAll(S + ' .pp-step.pp-on').length }), S);
      const want = String(it.paper_answer || it.answer).replace(/\s+/g, '');
      ok(a.shown && a.t.includes(want) && a.steps === 0, `${L} Q${it.n}: Show answer gives only the final answer ${JSON.stringify(a)} / ${want}`);
      await p.click('#apHdrAns'); await p.waitForTimeout(80);
      if (i < N - 1) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(150); }
    }
    ok(!p.errs.length, `${L}: no console errors ${JSON.stringify(p.errs.slice(0, 5))}`);
    await p.context().close();
  }
  { // the warm-up sample: the picture acts with the step, in the step's color
    const p = await open(b, 'lessons/paper/?src=lessons/paper/samples/g2-warmup-core.json&view=key&layout=aplus#slide=8');
    const S = '#stage section.on';
    await p.click(S + ' .pp-kb [data-step="next"]'); await p.click(S + ' .pp-kb [data-step="next"]'); await p.waitForTimeout(100);
    const r = await p.evaluate(S => ({ lit: document.querySelectorAll(S + ' .pp-fig .pp-lit:not(.pp-lit-old)').length, add: getComputedStyle(document.querySelector(S + ' .pp-add')).opacity,
      say: [...document.querySelectorAll('.pp-gsay')].map(x => x.textContent).find(t => /5 tens/.test(t)) || '' }), S);
    ok(r.lit === 5 && r.add === '0' && /5 tens/.test(r.say), `warm-up key: step 2 lights the 5 tens, the Guide's Say line follows ${JSON.stringify(r)}`);
    await p.click(S + ' .pp-kb [data-step="next"]'); await p.waitForTimeout(500);
    ok(await p.evaluate(S => getComputedStyle(document.querySelector(S + ' .pp-add')).opacity === '1', S), 'warm-up key: step 3 shows the added ten');
    ok(!p.errs.length, `warm-up key: no console errors ${JSON.stringify(p.errs.slice(0, 5))}`);
    await p.context().close();
  }

  // the other shapes: strand Form A (sections), a rung, the generic format (warm-up sample) in both views
  for (const [url, L, n] of [['lessons/paper/?pdf=lessons/tests/strand-counting-place-value/A.pdf', 'strand Form A', null],
    ['lessons/paper/?pdf=lessons/tests/rung-counting-place-value-g1/rung-post-key.pdf', 'rung post key', null],
    ['lessons/paper/?src=lessons/paper/samples/g2-warmup-core.json', 'warm-up sample, student', 10],
    ['lessons/paper/?src=lessons/paper/samples/g2-warmup-core.json&view=key', 'warm-up sample, key', 10]]) {
    const p = await open(b, url + '&layout=aplus');
    const r = await p.evaluate(() => ({ q: document.querySelectorAll('#stage section[data-sec="Question"]').length, key: document.querySelectorAll('#stage .pp-kp').length,
      kd: document.querySelectorAll('.pp-kd, .pp-add, [data-an]').length, fail: !!document.querySelector('.pp-fail') }));
    ok(!r.fail && r.q > 0 && (n == null || r.q === n), `${L}: opens with its questions ${JSON.stringify(r)}`);
    const isKey = /key/.test(url);
    ok(isKey ? r.key === r.q : r.key === 0 && r.kd === 0, `${L}: answers only in the key view ${JSON.stringify(r)}`);
    ok(!/\btests?\b/i.test(await shown(p)), `${L}: no "test" in the shown text`);
    ok(!p.errs.length, `${L}: no console errors ${JSON.stringify(p.errs.slice(0, 5))}`);
    await p.context().close();
  }
  // weekly quizzes (Tim, 4 Dec, "File limit"): one awsaj-paper/1 JSON each, no HTML/PDF/PNG; slides, key and print from it
  { const dir = path.join(ROOT, 'lessons/tests');
    const qd = fs.readdirSync(dir).filter(x => /^quiz-cpv-/.test(x) && x !== 'quiz-cpv-list');
    const left = qd.flatMap(x => { const f = []; const walk = d => fs.readdirSync(d).forEach(n => { const q = path.join(d, n);
      if (fs.statSync(q).isDirectory()) walk(q); else if (/\.(html|pdf|png)$/i.test(n)) f.push(q); }); walk(path.join(dir, x)); return f; });
    ok(qd.length > 10 && !left.length, `weekly quizzes: no HTML, PDF or PNG in ${qd.length} quiz folders ${JSON.stringify(left.slice(0, 3))}`);
    const js = qd.flatMap(x => fs.readdirSync(path.join(dir, x)).filter(n => /-w\d+\.json$/.test(n)).map(n => `lessons/tests/${x}/${n}`));
    ok(js.length >= 200 && js.every(f => JSON.parse(fs.readFileSync(path.join(ROOT, f), 'utf8')).format === 'awsaj-paper/1'), `weekly quizzes: ${js.length} awsaj-paper/1 files`);
    const list = fs.readFileSync(path.join(dir, 'quiz-cpv-list/index.html'), 'utf8');
    ok(/href="\.\.\/\.\.\/paper\/\?src=lessons\/tests\/quiz-cpv-[^"]+\.json"/.test(list) && !/\.pdf"/.test(list), 'weekly quiz list: opens the paper player, no PDF links');
    const Q = 'lessons/paper/?src=lessons/tests/quiz-cpv-g2-place-value/standard-w01.json';
    const Nq = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/tests/quiz-cpv-g2-place-value/standard-w01.json'), 'utf8')).sections.reduce((a, s) => a + s.items.length, 0);
    for (const key of [false, true]) {
      const L = `weekly quiz ${key ? 'key' : 'student'} slides`;
      const p = await open(b, Q + (key ? '&view=key' : '') + '&layout=aplus');
      const r = await p.evaluate(() => ({ q: document.querySelectorAll('#stage section[data-sec="Question"]').length, boxes: document.querySelectorAll('#stage .pp-box i').length,
        kd: [...document.querySelectorAll('#stage .pp-kd')].map(x => x.textContent).join(''), figs: document.querySelectorAll('#stage .pp-fig svg').length,
        sheet: LESSON.sheetHtml || '', lesson: JSON.stringify(LESSON) }));
      ok(r.q === Nq && r.boxes > 5 && r.figs >= Nq - 1, `${L}: ${Nq} questions with their drawings and joined boxes ${JSON.stringify({ q: r.q, b: r.boxes, f: r.figs })}`);
      ok(key ? /^3+7+/.test(r.kd.replace(/[^\d]/g, '')) || r.kd.length > 5 : r.kd === '' && !/box_answers|"answer"/.test(r.lesson), `${L}: answers only in the key view`);
      ok(/print=sheet\.html$/.test(r.sheet) && (/view=key/.test(r.sheet) === key), `${L}: the Sheet view is the printable ${key ? 'key' : 'paper'} built here`);
      if (key) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(300);
        for (let i = 0; i < 6; i++) await p.click('#stage section.on [data-step="next"]', { timeout: 800 }).catch(() => { });
        ok(await p.evaluate(() => { const S = document.querySelector('#stage section.on'); return S.classList.contains('pp-done') && getComputedStyle(S.querySelector('.pp-kd')).visibility === 'visible'; }), `${L}: the last step fills the boxes`); }
      ok(!p.errs.length, `${L}: no console errors ${JSON.stringify(p.errs.slice(0, 5))}`);
      await p.context().close();
    }
    for (const key of [false, true]) {
      const L = `weekly quiz print ${key ? 'key' : 'paper'}`;
      const ctx = await b.newContext({ viewport: { width: 1000, height: 1200 } }); const p = await ctx.newPage(); const errs = [];
      p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
      await p.goto(BASE + Q + (key ? '&view=key' : '') + '&print=sheet.html'); await p.waitForFunction(() => window.__report, null, { timeout: 10000 }).catch(() => { });
      const r = await p.evaluate(() => { const pg = [...document.querySelectorAll('.page')];
        return { pages: pg.length, cards: document.querySelectorAll('.page .pp-card').length, red: [...document.querySelectorAll('.pp-kd')].filter(x => getComputedStyle(x).visibility === 'visible' && x.textContent).length,
          notes: document.querySelectorAll('.knote').length, over: pg.some(x => { const b = x.querySelector('.pbody'); return b.scrollHeight > b.clientHeight + 2; }),
          size: pg.every(x => Math.abs(x.getBoundingClientRect().width - 210 * 96 / 25.4) < 2 && Math.abs(x.getBoundingClientRect().height - 279 * 96 / 25.4) < 2),
          joined: [...document.querySelectorAll('.pp-box')].every(bx => /flex/.test(getComputedStyle(bx).display) && bx.querySelectorAll('i').length >= 1), css: /@page/.test([...document.querySelectorAll('style')].map(s => s.textContent).join('')) }; });
      ok(r.pages >= 1 && r.pages <= 2 && r.cards === Nq && !r.over && r.size, `${L}: ${Nq} questions on ${r.pages} page(s) of 210 x 279 mm (A4 and Letter), nothing cut off ${JSON.stringify(r)}`);
      ok(r.joined && r.css, `${L}: joined digit boxes and print CSS`);
      ok(key ? r.red > 5 && r.notes === Nq : r.red === 0 && r.notes === 0, `${L}: ${key ? 'red answers on the key' : 'no answers on the paper'} ${JSON.stringify(r)}`);
      ok(!/\btests?\b/i.test(await p.evaluate(() => document.body.innerText)), `${L}: no "test" in the shown text`);
      ok(!errs.length, `${L}: no console errors ${JSON.stringify(errs.slice(0, 5))}`);
      await ctx.close();
    }
  }
  { // the one shared clock (Tim, 4 Dec): lessons/paper/clock.js is the same file as lessons/_kit/clock.js (not on the live site),
    // and every clock in a paper is drawn with it (hour hand blue, minute hand red), on slides and in print, at 4.5 cm or more
    ok(fs.readFileSync(path.join(ROOT, 'lessons/paper/clock.js'), 'utf8') === fs.readFileSync(path.join(ROOT, 'lessons/_kit/clock.js'), 'utf8'), 'clock.js: the paper player copy is the same as lessons/_kit/clock.js');
    const C = 'lessons/paper/?src=lessons/papers/g2-tell-the-time-to-the-minute/homework-core.json';  // warmups-all G2 paper: a "What time is it?" clock (one since the Base Ten first re-render, 15 Dec)
    const p = await open(b, C + '&layout=aplus');
    const r = await p.evaluate(() => { const s = [...document.querySelectorAll('#stage section')].find(x => /What time is it\?/.test(x.textContent));
      return s ? { n: s.querySelectorAll('svg.aclock').length, old: s.querySelectorAll('svg:not(.aclock) circle[r="62"]').length, blue: !!s.querySelector('svg.aclock line[stroke="#1565C0"]'), red: !!s.querySelector('svg.aclock line[stroke="#D32F2F"]') } : null; });
    ok(r && r.n === 1 && r.old === 0 && r.blue && r.red, `slides: the clocks are the shared clock ${JSON.stringify(r)}`);
    await p.context().close();
    const ctx = await b.newContext({ viewport: { width: 1000, height: 1200 } }), q = await ctx.newPage();
    await q.goto(BASE + C + '&print=sheet.html'); await q.waitForFunction(() => window.__report, null, { timeout: 10000 }).catch(() => { });
    const w = await q.evaluate(() => [...document.querySelectorAll('.page svg.aclock')].map(x => Math.round(x.getBoundingClientRect().width * 25.4 / 96)));
    ok(w.length >= 1 && w.every(x => x >= 45), `print: clocks at 4.5 cm or more ${JSON.stringify(w)} mm`);
    await ctx.close();
  }
  { // small grids, graphs and charts (Tim, 4 Dec, mockup C, question left): question and boxes left, drawing right at
    // the card's height; x axis blue, y axis red; coordinate boxes blue (x across) and red (y up); labels big, not touching
    const G = 'lessons/paper/?src=lessons/paper/samples/g5-grids-and-charts.json';
    for (const key of [false, true]) {
      const p = await open(b, G + (key ? '&view=key' : '') + '&layout=aplus');
      await p.keyboard.press('ArrowRight'); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(700);
      const r = await p.evaluate(() => { const S = document.querySelector('#stage section.on'), c = S.querySelector('.pp-card.pp-side'); if (!c) return null;
        const f = c.querySelector('.pp-fig').getBoundingClientRect(), q = c.querySelector('.pp-ch').getBoundingClientRect(), a = c.querySelector('.pp-aline').getBoundingClientRect(), cr = c.getBoundingClientRect();
        const ax = [...c.querySelectorAll('.pp-fig line')].map(l => l.getAttribute('stroke'));
        const L = [...c.querySelectorAll('text.pp-axl')].filter(t => /^\d+$/.test(t.textContent.trim())).map(t => { const b = t.getBoundingClientRect(), k = 0.22 * b.height;      // the glyphs, not the line box
          return { left: b.left, right: b.right, top: b.top + k, bottom: b.bottom - k, height: b.height }; });
        const touch = L.some((x, i) => L.some((y, j) => j > i && x.left < y.right - 1 && y.left < x.right - 1 && x.top < y.bottom - 1 && y.top < x.bottom - 1));
        const d = c.querySelector('.pp-box i'), dpx = parseFloat(getComputedStyle(d).fontSize) * document.getElementById('stage').getBoundingClientRect().width / 1600;
        return { left: q.right <= f.left + 2 && a.right <= f.left + 2, tall: f.height > 0.7 * cr.height, blue: ax.includes('#1565C0'), red: ax.includes('#D32F2F'),
          x: !!c.querySelector('.pp-x .pp-box') && /x across/.test(c.textContent), y: !!c.querySelector('.pp-y .pp-box') && /y up/.test(c.textContent),
          oneLine: c.querySelector('.pp-x').getBoundingClientRect().top === c.querySelector('.pp-y').getBoundingClientRect().top, touch,
          big: Math.min(...L.map(x => x.height)) >= 0.75 * dpx || key }; });
      ok(r && r.left && r.tall && r.blue && r.red && r.x && r.y && r.oneLine && !r.touch && r.big, `grid card ${key ? 'key' : 'student'} slide: question left, grid right and tall, x blue / y red, boxes "x across" / "y up" on one line, labels big and apart ${JSON.stringify(r)}`);
      if (!key) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(500);
        ok(await p.evaluate(() => !!document.querySelector('#stage section.on .pp-card.pp-side')), 'a tally chart card is laid out question-left too'); }
      ok(!p.errs.length, `grid card: no console errors ${JSON.stringify(p.errs.slice(0, 3))}`);
      await p.context().close();
    }
    { // a long addition (both numbers 3 digits or more, Grade 2 up, not a quick fact): a column problem (Tim, 4 Dec)
      const p = await open(b, G + '&view=key&layout=aplus');
      for (let i = 0; i < 4; i++) await p.keyboard.press('ArrowRight'); await p.waitForTimeout(600);
      for (let i = 0; i < 6; i++) await p.click('#stage section.on [data-step="next"]', { timeout: 800 }).catch(() => { });
      const r = await p.evaluate(() => { const c = document.querySelector('#stage section.on .pp-column'); if (!c) return null;
        const head = [...c.querySelectorAll('.pp-chead i')].map(x => x.textContent).join(' '), rows = [...c.querySelectorAll('.pp-crow:not(.pp-chead):not(.pp-cans)')].map(r => r.textContent.replace(/\s/g, ''));
        const ans = [...c.querySelectorAll('.pp-cans .pp-box i')], cols = [...c.querySelectorAll('.pp-chead i')];
        const lined = ans.every((a, i) => Math.abs((a.getBoundingClientRect().left + a.getBoundingClientRect().right) / 2 - (cols[i].getBoundingClientRect().left + cols[i].getBoundingClientRect().right) / 2) < 6);
        return { head, rows, n: ans.length, key: ans.map(a => a.textContent).join(''), lined, prompt: c.closest('.pp-card').querySelector('.pp-pr').textContent }; });
      ok(r && r.head === 'Th H T O' && r.rows.join('|') === '4527|+1386' && r.n === 4 && r.key === '5913' && r.lined && r.prompt === 'Add.',
        `a long addition is a column problem: headings, the numbers in their columns, the answer spaces under the columns (key 5913) ${JSON.stringify(r)}`);
      await p.context().close();
    }
    const ctx = await b.newContext({ viewport: { width: 1000, height: 1200 } }), q = await ctx.newPage();
    await q.goto(BASE + G + '&print=sheet.html'); await q.waitForFunction(() => window.__report, null, { timeout: 10000 }).catch(() => { });
    const pr = await q.evaluate(() => ({ side: document.querySelectorAll('.page .pp-card.pp-side').length, pages: document.querySelectorAll('.page').length,
      xy: !!document.querySelector('.page .pp-x') && !!document.querySelector('.page .pp-y'), col: !!document.querySelector('.page .pp-column') }));
    ok(pr.side === 2 && pr.pages <= 2 && pr.xy && pr.col, `grid card print: question-left cards, coordinate boxes, the column problem ${JSON.stringify(pr)}`);
    await ctx.close();
  }
  { // the text step (Tim, 4 Dec): a paper that needs 2 pages at full text size fits one with its text a little smaller
    const ctx = await b.newContext({ viewport: { width: 1000, height: 1300 } }), p = await ctx.newPage();
    await p.goto(BASE + 'lessons/paper/?src=lessons/papers/g1-block-diagrams/homework-core.json&print=sheet.html');
    await p.waitForFunction(() => window.__done, null, { timeout: 15000 }).catch(() => { });
    const r = await p.evaluate(() => ({ pages: document.querySelectorAll('.page').length, text: (window.__fit || [{}])[0].text, pt: parseFloat(getComputedStyle(document.querySelector('.pp-pr')).fontSize) * 72 / 96 }));
    ok(r.pages === 1 && r.text < 1 && r.text >= 0.85 && r.pt >= 11, `text step: one page with the text at ${r.text} (${r.pt.toFixed(1)} pt) ${JSON.stringify(r)}`);
    await ctx.close();
  }
  { // the fluency level switch (Tim, 4 Dec): Easier / Same / Harder change the fluency row only, one level a press,
    // remembered (localStorage, per grade and class), Same back to the lesson's level; the print view follows
    const U = 'lessons/paper/?src=lessons/paper/samples/g2-warmup-fluency.json';
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await ctx.newPage(), errs = [];
    p.on('pageerror', e => errs.push(String(e)));
    const read = () => p.evaluate(() => { const qs = [...document.querySelectorAll('#stage section[data-sec="Question"]')];
      return { lv: +(document.querySelector('.pp-flu') || {}).dataset.level, row: qs.slice(0, 6).map(s => s.querySelector('.pp-pr').textContent).join('|'), rest: qs.slice(6).map(s => s.querySelector('.pp-pr').textContent).join('|') }; });
    await p.goto(BASE + U + '&layout=aplus'); await p.waitForTimeout(2500); const a = await read();
    await p.click('.pp-flu [data-flu="1"]'); await p.waitForTimeout(2500); await p.click('.pp-flu [data-flu="1"]'); await p.waitForTimeout(2500); const c = await read();
    ok(c.lv === a.lv + 2 && c.row !== a.row && c.rest === a.rest, `fluency switch: Harder twice moves 2 levels and changes the fluency row only ${JSON.stringify([a.lv, c.lv])}`);
    await p.click('.pp-flu [data-flu="0"]'); await p.waitForTimeout(2500); const d = await read();
    ok(d.lv === a.lv && d.row === a.row, 'fluency switch: Same goes back to the lesson\'s level');
    await p.click('.pp-flu [data-flu="-1"]'); await p.waitForTimeout(2500);
    await p.goto(BASE + U + '&print=sheet.html'); await p.waitForFunction(() => window.__report, null, { timeout: 10000 }).catch(() => { });
    const pr = await p.evaluate(() => ({ lv: +document.querySelector('.ptools .pp-flu').dataset.level, pages: document.querySelectorAll('.page').length, flu: !!document.querySelector('.page .pp-flu') }));
    ok(pr.lv === a.lv - 1 && pr.pages === 1 && !pr.flu, `fluency switch: remembered in the print view (one level easier), the buttons not on the paper ${JSON.stringify(pr)}`);
    // a landed paper (no paper.fluency): the grade's ladder lessons/papers/fluency/<grade>.json and its lessons map; the switch
    // on each fluency-row slide too, staying on that slide; Support keeps the Support pool
    const lad = await p.evaluate(B => fetch(B + 'lessons/papers/fluency/G2.json').then(r => r.ok ? r.json() : null).catch(() => null), BASE);
    if (lad) {
      await p.evaluate(() => localStorage.clear());
      await p.goto(BASE + 'lessons/paper/?src=lessons/papers/g2-compare-numbers-to-1000/warmup-support.json&back=lessons/g2-compare-numbers-to-1000/'); await p.waitForTimeout(2500);
      const s0 = await p.evaluate(() => ({ lv: +document.querySelector('.pp-flu').dataset.level, n: document.querySelectorAll('#stage .pp-flu-s').length }));
      await p.keyboard.press('ArrowRight'); await p.waitForTimeout(600);
      await p.click('#stage section.on .pp-flu-s [data-flu="1"]'); await p.waitForTimeout(2500);
      const s1 = await p.evaluate(() => ({ lv: +document.querySelector('.pp-flu').dataset.level, sec: document.querySelector('#stage section.on').dataset.sec, q1: document.querySelector('#stage section[data-sec="Question"] .pp-pr').textContent }));
      const pool = lad.levels[s0.lv].items_support.map(it => it.prompt);
      ok(s0.lv === lad.lessons['g2-compare-numbers-to-1000'] && s0.n === 4 && s1.lv === s0.lv + 1 && s1.sec === 'Question' && pool.includes(s1.q1),
        `fluency switch on a landed paper: the ladder's level, on each fluency slide, stays on the slide, Support pool ${JSON.stringify([s0, s1])}`);
      await p.click('#stage section.on .pp-flu-s [data-flu="0"]'); await p.waitForTimeout(2000);
    } else console.log('  (no lessons/papers/fluency/G2.json here yet: landed-paper fluency check skipped)');
    ok(!errs.length, `fluency switch: no errors ${JSON.stringify(errs.slice(0, 3))}`);
    await ctx.close();
  }
  { // homework (Tim, 4 Dec, decision 7): the answers upside down in a strip at the bottom of the student paper, not on the key
    const H = 'lessons/paper/?src=lessons/papers/g2-tell-the-time-to-the-minute/homework-core.json&print=sheet.html';
    const d = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/papers/g2-tell-the-time-to-the-minute/homework-core.json'), 'utf8'));
    const N = d.sections.reduce((a, s) => a + s.items.length, 0);
    for (const key of [false, true]) {
      const ctx = await b.newContext({ viewport: { width: 1000, height: 1200 } }), p = await ctx.newPage();
      await p.goto(BASE + H + (key ? '&view=key' : '')); await p.waitForFunction(() => window.__report, null, { timeout: 10000 }).catch(() => { });
      const r = await p.evaluate(() => { const s = document.querySelector('.pans'); if (!s) return null; const pg = s.closest('.page'), all = [...document.querySelectorAll('.page')];
        return { n: s.querySelectorAll('span').length, text: s.textContent, rot: getComputedStyle(s.firstElementChild).transform, last: pg === all[all.length - 1],
          inside: s.getBoundingClientRect().bottom <= pg.querySelector('.pbody').getBoundingClientRect().bottom + 1 }; });
      if (key) ok(r === null, 'homework key: no upside-down strip (the key has the answers in red)');
      else ok(r && r.n === N && /^matrix\(-1/.test(r.rot) && r.last && r.inside && /11: 9:36/.test(r.text) && /9: 2nd/.test(r.text),
        `homework paper: an upside-down answer strip with all ${N} answers (circle answers as the number to circle), inside the last page ${JSON.stringify(r)}`);
      await ctx.close();
    }
  }
  { // a paper with no question list says so (no blank player)
    const p = await open(b, 'lessons/paper/?pdf=lessons/tests/g1-place-value/pre.pdf');
    ok(await p.evaluate(() => !!document.querySelector('.pp-fail')), 'a paper with no question list: a clear message');
    await p.context().close();
  }

  { // the assessment strip links
    const L = 'strand page strip';
    const p = await open(b, 'lessons/intervention/counting-place-value/');
    await p.waitForSelector('.as-sl', { timeout: 10000 }).catch(() => { });
    const ls = await p.evaluate(() => [...document.querySelectorAll('.as-sl')].map(a => ({ t: a.textContent, h: a.href })));
    ok(ls.some(x => x.t === 'Slides') && ls.some(x => x.t === 'Key slides'), `${L}: Slides and Key slides links (${ls.length})`);
    ok(ls.every(x => /\/lessons\/paper\/\?pdf=lessons\/tests\/[^&]+\.pdf$/.test(x.h)), `${L}: every link opens the paper player`);
    ok(await p.evaluate(() => [...document.querySelectorAll('.as-sl')].filter(a => a.offsetParent).every(a => a.getBoundingClientRect().height >= 44)), `${L}: links are at least 44 px tall`);
    const one = ls.find(x => /rung-pre\.pdf$/.test(x.h));
    await p.context().close();
    if (one) { const q = await open(b, one.h.replace(BASE, '') + '&layout=aplus');
      ok(await q.evaluate(() => document.querySelectorAll('#stage section[data-sec="Question"]').length > 0), `${L}: a rung Slides link opens its questions`);
      ok(!q.errs.length, `${L}: no console errors ${JSON.stringify(q.errs.slice(0, 5))}`); await q.context().close(); }
  }

  { // fraction answers (Tim, 5 Dec, night, papers-fix): G3 "Understand the whole" homework Core, item 9 "5/8 + [ ] = 1"
    // is a fraction slot IN the sum (top box, bar, bottom box, its bar on 5/8's bar) and no second answer box; item 10
    // (a fraction answer box) is vertical on the slide and on paper; the key writes 3/8 into the slot
    const H = 'lessons/paper/?src=lessons/papers/g3-understand-the-whole/homework-core.json';
    const d = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/papers/g3-understand-the-whole/homework-core.json'), 'utf8'));
    const it9 = d.sections.flatMap(s => s.items).find(x => x.n === 9);
    ok(it9 && it9.inline_answer && /data-qf="1"/.test(it9.svg) && !/<rect\b[^>]*\bdata-q="/.test(it9.svg), 'homework item 9: a fraction slot in the picture (data-qf), no single box, inline_answer');
    for (const key of [false, true]) {
      const ctx = await b.newContext({ viewport: { width: 1000, height: 1200 } }), p = await ctx.newPage();
      await p.goto(BASE + H + (key ? '&view=key' : '') + '&print=sheet.html'); await p.waitForFunction(() => window.__done, null, { timeout: 15000 }).catch(() => { });
      const r = await p.evaluate(() => {
        const c = document.querySelector('[data-q="q-9"]'), c10 = document.querySelector('[data-q="q-10"]');
        const g = c && c.querySelector('g[data-qf]'), n = g && g.querySelector('[data-qp="n"]'), dd = g && g.querySelector('[data-qp="d"]'), bar = g && g.querySelector('[data-qb]');
        const fr = c && c.querySelector('g[data-fr] line'), R = e => e.getBoundingClientRect();
        const fb = c10 && c10.querySelector('.pp-fbox'), bx = fb ? [...fb.querySelectorAll('.pp-box')].map(R) : [];
        return { ansBoxes: c ? c.querySelectorAll('.pp-aline, .pp-box').length : -1, slot: !!(n && dd && bar), stacked: n && dd ? R(n).bottom <= R(bar).top + 1 && R(dd).top >= R(bar).bottom - 1 : false,
          level: fr && bar ? Math.abs((R(fr).top + R(fr).bottom) / 2 - (R(bar).top + R(bar).bottom) / 2) : 99, boxH: n ? R(n).height * 25.4 / 96 : 0,
          key: c ? [...c.querySelectorAll('text.pp-kd')].map(t => t.textContent + ':' + getComputedStyle(t).visibility) : [],
          vert10: bx.length === 2 && bx[1].top >= bx[0].bottom, pages: document.querySelectorAll('.page').length };
      });
      const L = `homework item 9, ${key ? 'key' : 'paper'}`;
      ok(r.ansBoxes === 0 && r.slot && r.stacked, `${L}: the fraction slot in the sum, no separate answer box ${JSON.stringify(r)}`);
      ok(r.level < 3, `${L}: the slot's bar lines up with 5/8's bar (${r.level} px)`);
      ok(r.boxH >= (key ? 5.5 : 6.9), `${L}: the slot's boxes are big enough ${key ? "to read (the key: 6 mm)" : "to write in"} (${r.boxH.toFixed(1)} mm)`);
      ok(key ? r.key.join() === '3:visible,8:visible' : !r.key.length, `${L}: ${key ? 'the key writes 3 over 8 in the slot' : 'no answer in the student paper'} ${JSON.stringify(r.key)}`);
      ok(r.vert10, `${L.replace('item 9', 'item 10')}: the fraction answer box is vertical (top box over bottom box)`);
      ok(r.pages === 1, `${L}: one page (${r.pages})`);
      await ctx.close();
    }
    const p = await open(b, H + '&layout=aplus');
    const s = await p.evaluate(() => { const S = document.querySelectorAll('#stage section[data-sec="Question"]'), s9 = S[8], s10 = S[9];
      const bx = [...s10.querySelectorAll('.pp-fbox .pp-box')].map(e => e.getBoundingClientRect());
      return { n9: s9.querySelectorAll('.pp-aline').length, slot: !!s9.querySelector('.pp-fig g[data-qf]'), v10: bx.length === 2 && bx[1].top >= bx[0].bottom - 1 }; });
    ok(s.n9 === 0 && s.slot, `homework slides: item 9 shows the slot in its picture and no second answer box ${JSON.stringify(s)}`);
    ok(s.v10, 'homework slides: item 10\'s fraction answer box is vertical');
    ok(!p.errs.length, `homework slides: no console errors ${JSON.stringify(p.errs.slice(0, 5))}`);
    await p.context().close();
    // the quick facts fill their rows: no row of the Facts grid ends short of the grid's right edge
    const q = await (await b.newContext({ viewport: { width: 1000, height: 1200 } })).newPage();
    await q.goto(BASE + H + '&print=sheet.html'); await q.waitForFunction(() => window.__done, null, { timeout: 15000 }).catch(() => { });
    const holes = await q.evaluate(() => { const g = document.querySelector('.grid.gf'); if (!g) return -1; const gr = g.getBoundingClientRect(), rows = {};
      [...g.children].forEach(c => { const r = c.getBoundingClientRect(); (rows[Math.round(r.top)] = rows[Math.round(r.top)] || []).push(r.right); });
      return Object.values(rows).filter(rw => gr.right - Math.max(...rw) > 15).length; });
    ok(holes === 0, `homework print: the Facts rows are full (rows with an empty cell: ${holes})`);
    await q.context().close();
  }
  { // a warm-up paper: Show answer on each question's slide shows that question's answer (student view too)
    const p = await open(b, 'lessons/paper/?src=lessons/papers/g3-understand-the-whole/warmup-core.json&layout=aplus');
    const r = await p.evaluate(async () => { const S = [...document.querySelectorAll('#stage section[data-sec="Question"]')];
      return { n: S.length, withAns: S.filter(s => s.querySelector('.answer.pp-wans')).length, hidden: S.every(s => !s.querySelector('.answer') || s.querySelector('.answer').hidden) }; });
    ok(r.n > 0 && r.withAns === r.n && r.hidden, `warm-up paper: every question slide has its own answer, hidden until Show answer ${JSON.stringify(r)}`);
    await p.keyboard.press('ArrowRight'); await p.waitForTimeout(300); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(400);
    const shown = await p.evaluate(() => { const b = document.getElementById('ansBtn'); if (!b || getComputedStyle(b).display === 'none') return 'no button'; b.click();
      const s = document.querySelector('#stage section.on'), a = s && s.querySelector('.answer'); return a && !a.hidden ? a.textContent.replace(/\s+/g, ' ').trim() : 'hidden'; });
    ok(/^Answer/.test(shown), `warm-up paper: Show answer on question 1 shows its answer on that slide (${shown})`);
    await p.context().close();
  }
  { // the optional extra page (Tim, 6 Dec): a paper that cannot fit one page moves its last questions to "Page 2: extra
    // (optional)", with its own score and key; the main paper is one page and says nothing about the questions moved
    const X = 'lessons/papers/k-part-whole-model/homework-core.json', d = JSON.parse(fs.readFileSync(path.join(ROOT, X), 'utf8'));
    const xs = d.sections.filter(s => s.extra).flatMap(s => s.items), ms = d.sections.filter(s => !s.extra).flatMap(s => s.items.filter(it => it.n));
    ok(xs.length >= 1 && d.sections[d.sections.length - 1].extra, `extra page: ${X} has its last question(s) marked extra (${xs.length})`);
    const q = await (await b.newContext({ viewport: { width: 900, height: 1200 } })).newPage();
    for (const key of [false, true]) {
      await q.goto(BASE + 'lessons/paper/?src=' + X + (key ? '&view=key' : '') + '&print=sheet.html'); await q.waitForFunction(() => window.__done, null, { timeout: 20000 }).catch(() => { });
      const r = await q.evaluate(() => { const pg = [...document.querySelectorAll('.page')], xp = document.querySelector('.page.pextra'), m = pg.filter(x => x !== xp);
        const sc = x => (x.querySelector('.hsc') || {}).textContent || '', nums = x => [...x.querySelectorAll('.pp-card .pp-n, .pp-card .pp-num')].map(e => e.textContent.trim());
        return { rep: window.__report, main: m.length, last: pg[pg.length - 1] === xp, mainScore: m.map(sc).join('|'), xScore: xp ? sc(xp) : '', xTitle: xp ? xp.querySelector('.ttl').textContent : '',
          xFoot: xp ? xp.querySelector('.pn').textContent : '', mainNums: m.flatMap(nums), xNums: xp ? nums(xp) : [], over: xp ? xp.querySelector('.pbody').scrollHeight > xp.querySelector('.pbody').clientHeight + 2 : true,
          mainText: m.map(x => x.innerText).join(' '), red: xp ? xp.querySelectorAll('.pp-key, .knote, .pp-kv, [class*="key"]').length : 0 }; });
      const tag = key ? 'extra page (key)' : 'extra page';
      ok(r.rep && r.rep.pages === 1 && r.rep.extra === 1 && r.main === 1 && r.last, `${tag}: the paper is one page, then its extra page ${JSON.stringify(r.rep)}`);
      ok(new RegExp('/\\s*' + ms.length + '$').test(r.mainScore.trim()), `${tag}: the main paper's score counts its own ${ms.length} questions (${r.mainScore})`);
      ok(new RegExp('/\\s*' + xs.length + '$').test(r.xScore.trim()), `${tag}: the extra page has its own score out of ${xs.length} (${r.xScore})`);
      ok(/Page 2: extra \(optional\)/.test(r.xTitle) && r.xFoot === '2' && (!key || /ANSWER KEY/.test(r.xTitle)), `${tag}: labelled "Page 2: extra (optional)", its page number 2 alone in the kid circle (${r.xTitle} / ${r.xFoot})`);
      ok(!r.over, `${tag}: the extra page's questions fit on it`);
      ok(!/extra|optional/i.test(r.mainText), `${tag}: the main paper says nothing about an extra page`);
    }
    await q.context().close();
    const p = await open(b, 'lessons/paper/?src=' + X);
    const t = await p.evaluate(() => [document.querySelector('#stage section[data-sec="Title"] .ican').textContent, [...document.querySelectorAll('#stage section[data-sec="Question"] .bar small')].map(s => s.textContent)]);
    ok(t[0].startsWith(ms.length + ' questions') && /extra page \(optional\)/.test(t[0]), `extra page, slides: the title counts the paper's questions and names the extra page (${t[0]})`);
    ok(t[1].slice(-xs.length).every(s => /extra page \(optional\)/.test(s)) && t[1][0].endsWith('1 of ' + ms.length), `extra page, slides: its questions come last, marked extra (${t[1].slice(-2)})`);
    await p.context().close();
  }
  { // one corner button per question (probmenu.js, Tim 5 Dec, night): slides view and PDF view
    const H = 'lessons/paper/?src=lessons/papers/g3-understand-the-whole/homework-core.json&layout=aplus';
    const p = await open(b, H);
    await p.waitForFunction(() => window.AwsajProbMenu && window.AwsajSteps && window.AwsajSteps.ready && window.AwsajRegen && window.AwsajRegen.ready, null, { timeout: 20000 }).catch(() => { });
    await p.waitForTimeout(800);
    const L = await p.evaluate(() => { const S = [...document.querySelectorAll('#stage section[data-sec="Question"]')];
      return { n: S.length, one: S.every(s => s.querySelectorAll(':scope > .pm').length === 1), list: window.AwsajProbMenu.list().filter(m => m.kind === 'slide') }; });
    ok(L.n > 0 && L.one, `paper slides: every question has one corner button (${L.n} questions)`);
    ok(L.list.every(m => m.items.includes('steps') && m.items.includes('feedback')), `paper slides: every corner button has Steps and Feedback ${JSON.stringify(L.list.map(m => m.q + ':' + m.items.join('/')))}`);
    ok(L.list.some(m => m.items.includes('same')), 'paper slides: questions the engine can make again have Easier / Same / Harder');
    await p.evaluate(() => window.AwsajPlayer.nav.go(9)); await p.waitForTimeout(1200);
    const sel = '#stage section.on .pm';
    const c0 = await p.evaluate(s => { const c = document.querySelector(s), b = c.querySelector('.pm-b').getBoundingClientRect(), card = c.parentElement.querySelector('.pp-card, .pp-body > *');
      const r = card ? card.getBoundingClientRect() : null; const hit = r && b.left < r.right && b.right > r.left && b.top < r.bottom && b.bottom > r.top && false;
      return { open: c.classList.contains('open'), min: Math.min(b.width, b.height), q: c.dataset.q }; }, sel);
    ok(!c0.open && c0.min >= 20 && c0.min <= 24 && c0.q === 'q-9', `paper slides: question 9's corner + button, closed, about 22 px (Tim, 10 Dec, S2) ${JSON.stringify(c0)}`);
    await p.click(sel + ' > .pm-b'); await p.waitForTimeout(300);
    if (SHOTS) await p.screenshot({ path: path.join(SHOTS, 'corner-open-paper-slide.png') });
    await p.click(sel + ' [data-pm="steps"]');
    const st = await p.waitForFunction(() => window.AwsajSteps.state().open && window.AwsajSteps.state(), null, { timeout: 9000 }).then(h => h.jsonValue(), () => ({}));
    ok(st.open && st.problem === 'q-9' && st.total >= 1, `paper slides: Steps from the corner button plays question 9's own steps ${JSON.stringify(st)}`);
    await p.evaluate(() => window.AwsajSteps.close()); await p.waitForTimeout(300);
    // the PDF view: the same corner button, Same shows a new version over the sheet
    await p.evaluate(() => window.AwsajPlayer.setMode('sheet'));
    await p.waitForFunction(() => document.querySelectorAll('#sheet .pm').length > 0, null, { timeout: 15000 }).catch(() => { }); await p.waitForTimeout(2500);
    const sh = await p.evaluate(() => { const m = window.AwsajProbMenu.list().filter(x => x.kind === 'sheet' && document.querySelector(`#sheet .pm[data-q="${x.q}"]`));
      return { n: m.length, steps: m.filter(x => x.items.includes('steps')).length, q9: (m.find(x => x.q === 'q-9') || {}).items, small: [...document.querySelectorAll('#sheet .pm > .pm-b')].filter(b => { const r = b.getBoundingClientRect(); return r.width && Math.min(r.width, r.height) < 6; }).length }; });
    ok(sh.n >= 14 && sh.steps === sh.n && !sh.small, `paper PDF view: a corner pair on every question, with Steps, sized with the page (Tim, 10 Dec, S2) ${JSON.stringify(sh)}`);
    const ss = '#sheet .pm[data-q="q-9"]';
    await p.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), ss); await p.waitForTimeout(800);
    await p.click(ss + ' > .pm-b'); await p.waitForTimeout(300);
    if (SHOTS) await p.screenshot({ path: path.join(SHOTS, 'corner-open-paper-pdf.png') });
    await p.click(ss + ' [data-pm="same"]');
    const rg = await p.waitForFunction(() => { const o = document.getElementById('rgpop'); return o && !o.hidden && (document.querySelector('#rgpop .rg-code') || {}).textContent; }, null, { timeout: 15000 }).then(h => h.jsonValue(), () => '');
    ok(/^v\d+$/.test(rg), `paper PDF view: Same from the corner button shows a new version over the sheet (${rg})`);
    if (SHOTS) await p.screenshot({ path: path.join(SHOTS, 'regen-from-paper-pdf.png') });
    await p.keyboard.press('Escape'); await p.waitForTimeout(300);
    ok(!p.errs.length, `paper corner buttons: no console errors ${JSON.stringify(p.errs.slice(0, 5))}`);
    await p.context().close();
  }

  // S9 (Tim, 10 Dec): on the PDF (Sheet view), a top-bar problem dot stays on the PDF and focuses its problem; Learn (no
  // problem on the PDF) and a We Do that is Extra Practice open their slide; the Slides switch opens the problem's own slide
  {
    const L = 'S9 top bar on the PDF';
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
    const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(String(e)));
    await p.goto(BASE + 'lessons/g3-6-times-table-and-division-facts/index.html?layout=aplus&bar=simple', { waitUntil: 'load' });
    await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && document.querySelector('#partbar .pb-dot') && document.querySelector('#sbView [data-v="pdf"]'), null, { timeout: 20000 }).catch(() => { });
    const st = () => p.evaluate(() => { const N = window.AwsajPlayer.nav, q = N.sheetQ(); return { mode: N.mode(), q: q && q.q, slide: N.cur(), sheetView: document.body.classList.contains('ap-v-sheet') }; });
    const toPdf = async () => { if ((await st()).mode !== 'sheet') { await p.click('#sbView [data-v="pdf"]'); await p.waitForTimeout(1500); } };
    const badge = i => p.evaluate(i => { const s = window.AwsajPlayer.slides[i]; return s.dataset.sec + ' ' + ((s.querySelector('.badge') || {}).textContent || '').trim(); }, i);
    // You Do 1 (its own slide, index 12) and You Do 3 (index 14): on the PDF as youdo-0 and youdo-6
    for (const [dot, q] of [[12, 'youdo-0'], [14, 'youdo-6']]) {
      await toPdf();
      await p.click(`#partbar .pb-dot[data-go="${dot}"]`); await p.waitForTimeout(1200);
      const a = await st();
      ok(a.mode === 'sheet' && a.sheetView && a.q === q, `${L}: the dot of slide ${dot} stays on the PDF with ${q} in focus ${JSON.stringify(a)}`);
      ok(await p.evaluate(() => !!document.querySelector('#sheet .sfocus')), `${L}: the problem's focus frame is drawn on the PDF`);
      ok(await p.evaluate(d => !!document.querySelector(`#partbar .pb-dot.c[data-go="${d}"]`), dot), `${L}: the clicked dot ${dot} is the current dot`);
      await p.click('#sbView [data-v="slides"]'); await p.waitForTimeout(1200);
      const s = await st();
      ok(s.mode === 'slides' && s.slide === dot, `${L}: the Slides switch opens the dot's own slide ${dot} ${JSON.stringify(s)} ${await badge(s.slide)}`);
    }
    // the problem in focus with no dot clicked (Next on the PDF): the Slides switch opens its own one-problem slide
    await toPdf();
    await p.evaluate(() => { const m = window.AwsajPlayer.sheetMap.find(x => x.q === 'youdo-3'); window.AwsajPlayer.nav.sheet(m); }); await p.waitForTimeout(1000);
    await p.click('#sbView [data-v="slides"]'); await p.waitForTimeout(1200);
    const y2 = await st();
    ok(y2.mode === 'slides' && (await badge(y2.slide)) === 'You Do 2', `${L}: You Do 2 in focus on the PDF, Slides opens the You Do 2 slide ${JSON.stringify(y2)}`);
    // no problem on the PDF: Learn (index 5) and We Do 4, an Extra Practice problem (index 11), open their slides
    for (const dot of [5, 11]) {
      await toPdf();
      await p.click(`#partbar .pb-dot[data-go="${dot}"]`); await p.waitForTimeout(1200);
      const a = await st();
      ok(a.mode === 'slides' && a.slide === dot, `${L}: the dot of slide ${dot} (not on the PDF) opens its slide ${JSON.stringify(a)}`);
    }
    // the Warm-up answers slide (index 2): its problems are on the PDF, so it stays there
    await toPdf();
    await p.click('#partbar .pb-dot[data-go="2"]'); await p.waitForTimeout(1200);
    const w = await st();
    ok(w.mode === 'sheet' && w.q === 'warm-0', `${L}: Warm-up answers stays on the PDF at Warm-up 1 ${JSON.stringify(w)}`);
    ok(!errs.length, `${L}: no page errors ${JSON.stringify(errs.slice(0, 5))}`);
    await ctx.close();
  }

  await b.close();
  console.log(`paper_player_test:${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
