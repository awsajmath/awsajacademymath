// Paper player (lessons/paper/, handoff/assessment-player/PAPER_ITEM_FORMAT.md): an assessment or warm-up in the lesson player,
// one question per slide.  python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/paper_player_test.js PORT
//  - a unit assessment (?pdf= the paper): opens in A+ and classic, a title slide then one slide per question, every cut-out loads,
//    Contents lists "Question n", → moves through every question
//  - student view: no answer anywhere in the page or in window.LESSON (not just hidden), no Answer button, no speaker icon
//    (no quality voice in the test browser)
//  - key view (?pdf= the key): Show answer reveals one step per click, the last step holds the answer, then Hide
//  - the strand (Form A) and rung shapes and the generic format (the warm-up sample) open too
//  - the assessment strip on a strand page has Slides and Key slides links that open
//  - no console errors or failed requests; no "test" in the shown text
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8982);
const BASE = `http://127.0.0.1:${PORT}/`;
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
  const ITEMS = formItems('lessons/tests/g5-algebra/items.json', 'standard', 'pre');
  const N = ITEMS.length;

  for (const layout of ['aplus', 'classic']) {
    const L = `unit assessment, student view (${layout})`;
    const p = await open(b, `lessons/paper/?pdf=lessons/tests/g5-algebra/standard-pre.pdf&layout=${layout}`);
    ok(layout !== 'aplus' || await p.evaluate(() => document.documentElement.classList.contains('aplus')), `${L}: A+ layout is on`);
    const info = await p.evaluate(() => ({ slides: document.querySelectorAll('#stage section').length, q: document.querySelectorAll('#stage section[data-sec="Question"]').length,
      title: document.title, toc: ((window.AwsajNav || {}).toc || []).map(pt => pt.items.map(i => i.label)).flat() }));
    ok(info.slides === N + 1 && info.q === N, `${L}: title slide + ${N} question slides ${JSON.stringify(info)}`);
    ok(info.toc.length === N && info.toc[0] === 'Question 1', `${L}: Contents lists the questions ${JSON.stringify(info.toc)}`);
    ok(/Algebra: Pre-assessment/.test(info.title), `${L}: page title ${info.title}`);
    // every key-only value and field name is absent from the page and from window.LESSON
    const html = await p.evaluate(() => document.documentElement.innerHTML + JSON.stringify(window.LESSON));
    ok(!/answer_full|paper_answer|"accept"|pp-kd|class="answer/.test(html), `${L}: no key fields in the page`);
    const leaks = ITEMS.map(it => it.answer_full).filter(a => a && a.length > 4 && html.includes(a));
    ok(!leaks.length, `${L}: no full answer text in the page ${JSON.stringify(leaks)}`);
    ok(await p.evaluate(() => !document.querySelector('#stage .answer')), `${L}: no answer element`);
    // move through every question with → (classic: next button; A+: arrow key)
    const seen = [];
    for (let i = 0; i < N; i++) {
      await p.keyboard.press('ArrowRight'); await p.waitForTimeout(250);
      seen.push(await p.evaluate(() => { const s = document.querySelector('#stage section.on'), im = s && s.querySelector('img');
        return { q: s && s.dataset.q, img: im ? im.complete && im.naturalWidth > 0 : false,
          ans: (() => { const a = document.getElementById('ansBtn'), h = document.getElementById('apHdrAns'); return (a && a.style.display !== 'none') || (h && !h.hidden); })(),
          say: [...document.querySelectorAll('.pp-say')].some(x => !x.hidden) }; }));
    }
    ok(seen.map(s => s.q).join() === ITEMS.map((_, i) => 'q-' + (i + 1)).join(), `${L}: → goes through every question ${JSON.stringify(seen.map(s => s.q))}`);
    ok(seen.every(s => s.img), `${L}: every cut-out picture loads`);
    ok(seen.every(s => !s.ans), `${L}: no Answer button on any question`);
    ok(seen.every(s => !s.say), `${L}: no speaker icon without a quality voice`);
    ok(!/\btests?\b/i.test(await shown(p)), `${L}: no "test" in the shown text`);
    ok(!p.errs.length, `${L}: no console errors ${JSON.stringify(p.errs.slice(0, 5))}`);
    await p.context().close();
  }

  { // key view: Show answer, one step at a time
    const L = 'unit assessment, key view';
    const p = await open(b, 'lessons/paper/?pdf=lessons/tests/g5-algebra/standard-pre-key.pdf&layout=aplus');
    ok(await p.evaluate(() => window.AwsajPaper.key && document.querySelectorAll('#stage .pp-key').length), `${L}: the key view has answers`);
    for (const [i, it] of ITEMS.entries()) {
      await p.evaluate(k => window.AwsajPlayer && window.AwsajPlayer.show ? window.AwsajPlayer.show(k) : null, i + 1).catch(() => { });
      if (!(await p.evaluate(k => document.querySelectorAll('#stage section')[k].classList.contains('on'), i + 1))) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(200); }
      const st = await p.evaluate(() => { const a = document.querySelector('#stage section.on .answer'); return a ? { hidden: a.hidden, n: a.querySelectorAll('.pp-step').length } : null; });
      ok(st && st.hidden && st.n >= 1, `${L} Q${it.n}: answer hidden at first ${JSON.stringify(st)}`);
      const counts = [];
      for (let c = 0; c < st.n; c++) { await p.click('#apHdrAns'); await p.waitForTimeout(120);
        counts.push(await p.evaluate(() => document.querySelectorAll('#stage section.on .pp-step.pp-on').length)); }
      ok(counts.join() === Array.from({ length: st.n }, (_, k) => k + 1).join(), `${L} Q${it.n}: one more step per click ${counts}`);
      const fin = await p.evaluate(() => document.querySelector('#stage section.on .pp-final').textContent.replace(/\s+/g, ''));
      const want = String(it.paper_answer || it.answer).replace(/\s+/g, '');
      ok(fin.includes(want) || /Answer/.test(fin), `${L} Q${it.n}: the last step gives the answer (${fin} / ${want})`);
      ok(/Hide/.test(await p.evaluate(() => document.getElementById('apHdrAns').textContent)), `${L} Q${it.n}: then the button says Hide`);
      await p.click('#apHdrAns'); await p.waitForTimeout(120);
      ok(await p.evaluate(() => document.querySelector('#stage section.on .answer').hidden), `${L} Q${it.n}: Hide hides it`);
      if (i < N - 1) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(150); }
    }
    ok(!p.errs.length, `${L}: no console errors ${JSON.stringify(p.errs.slice(0, 5))}`);
    await p.context().close();
  }

  // the other shapes: strand Form A (sections), a rung, the generic format (warm-up sample) in both views
  for (const [url, L, n] of [['lessons/paper/?pdf=lessons/tests/strand-counting-place-value/A.pdf', 'strand Form A', null],
    ['lessons/paper/?pdf=lessons/tests/rung-counting-place-value-g1/rung-post-key.pdf', 'rung post key', null],
    ['lessons/paper/?src=lessons/paper/samples/g2-warmup-core.json', 'warm-up sample, student', 10],
    ['lessons/paper/?src=lessons/paper/samples/g2-warmup-core.json&view=key', 'warm-up sample, key', 10]]) {
    const p = await open(b, url + '&layout=aplus');
    const r = await p.evaluate(() => ({ q: document.querySelectorAll('#stage section[data-sec="Question"]').length, key: document.querySelectorAll('#stage .pp-key').length,
      kd: document.querySelectorAll('.pp-kd').length, fail: !!document.querySelector('.pp-fail') }));
    ok(!r.fail && r.q > 0 && (n == null || r.q === n), `${L}: opens with its questions ${JSON.stringify(r)}`);
    const isKey = /key/.test(url);
    ok(isKey ? r.key === r.q : r.key === 0 && r.kd === 0, `${L}: answers only in the key view ${JSON.stringify(r)}`);
    ok(!/\btests?\b/i.test(await shown(p)), `${L}: no "test" in the shown text`);
    ok(!p.errs.length, `${L}: no console errors ${JSON.stringify(p.errs.slice(0, 5))}`);
    await p.context().close();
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

  await b.close();
  console.log(`paper_player_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
