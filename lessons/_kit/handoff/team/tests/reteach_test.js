#!/usr/bin/env node
/* The reteach page (lessons/reteach/) made for every question of an assessment, Tim 27 Dec 2026.
   node reteach_test.js [port]                     one paper of each kind, and the buttons: tap, key, new problems, on the board
   ALL=1 [PART=1/4] node reteach_test.js [port]    papers that hold every different question once (4 parts side by side)
   Run it on the packed copy too, the one that is published (publish.py --stage DIR --compress): it leaves some files out.
   PAPERS=quiz-g3-standard/w06.pdf,... SHOTS=dir   only these papers; pictures of their pages
   WORDS=file                                      writes each question's words and steps there, to read
   For each question: its Show me gave the picture and steps, 2 different new problems, everything inside its box, words big enough.
   Needs a server at the root of the site (python3 -m http.server 8123) and Playwright. */
require('./teacher_view.js');
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const PORT = process.argv[2] || 8123, ROOT = path.resolve(__dirname, '../../../../..'), TESTS = path.join(ROOT, 'lessons/tests');
const papers = {};   // paper -> its questions' entries, as text
for (const d of fs.readdirSync(TESTS)) {
  const f = path.join(TESTS, d, 'items.json'), h = path.join(TESTS, 'help', d + '.json');
  if (/^strand-/.test(d) || !fs.existsSync(f) || !fs.existsSync(h)) continue;
  const D = JSON.parse(fs.readFileSync(f, 'utf8')), H = JSON.parse(fs.readFileSync(h, 'utf8'));
  for (const V of Object.values(D.versions || {})) for (const [k, F] of Object.entries(V.forms || {})) {
    const p = d + '/' + String(F.paper || '').split('/').pop().replace(/^domain-/, ''); if (!/\.pdf$/.test(p)) continue;
    papers[p] = (k === 'pre' && D.part1 && D.part1.items || []).concat(F.items || []).map(q => q.prompt + '|' + q.answer + '|' + JSON.stringify(H[q.id] || q.id));
  }
}
const names = Object.keys(papers).sort();
const kinds = [/^domain-/, /^rung-/, /^quiz-path-/, /^quiz-g/, /^quiz-k/, /^pk/, /^k-/, /^g\d/].map(r => names.find(p => r.test(p))).filter(Boolean);
let L = process.env.PAPERS ? process.env.PAPERS.split(',') : kinds;
if (process.env.ALL) {
  const seen = new Set();
  L = [...names].sort((a, b) => papers[b].length - papers[a].length).filter(p => { const n = papers[p].filter(q => !seen.has(q)); papers[p].forEach(q => seen.add(q)); return n.length; });
}
if (process.env.PART) { const [a, n] = process.env.PART.split('/').map(Number); L = L.filter((_, i) => i % n === a - 1); }

function look() {   // runs in the page
  const S = window.AwsajReteach, out = { n: S.on.size, bad: [], small: [], ask: S.qs.map(q => q.n + ' | ' + q.prompt + ' | ' + (q.ask || '').replace(/<[^>]*>/g, '') + ' | ' + (q.steps || []).join(' / ')) };
  const plain = h => { const d = document.createElement('div'); d.innerHTML = h; return d.textContent + (d.querySelector('svg') || {}).outerHTML; };
  if (S.qs.length !== S.on.size) out.bad.push('the page has ' + S.qs.length + ' of ' + S.on.size + ' questions');
  for (const q of S.qs) {
    const say = m => out.bad.push(q.n + ': ' + m), B = document.querySelector(`.rt-b[data-n="${q.n}"]`);
    if (!B) { say('not on the page'); continue; }
    if (!q.live) say('no Show me');
    if (!(q.steps || []).length) say('no steps');
    if (q.new.length !== 2) say(q.new.length + ' new problems');
    else if (plain(q.new[0](true)) === plain(q.new[1](true)) && plain(q.new[0](false)) === plain(q.new[1](false))) say('the 2 new problems are the same');
    const dec = h => { const d = document.createElement('div'); d.innerHTML = h.replace(/</g, ' <'); d.querySelectorAll('style').forEach(e => e.remove()); return (d.textContent.match(/.{0,20}\d\.\d.{0,9}/) || [''])[0]; };   // decimals are new in Grade 4: not on a page whose question has none
    const hasDec = q.new.map(f => dec(f(false))).find(Boolean);
    if (hasDec && !/\d\.\d|decimal|tenth|hundredth/i.test([q.prompt, q.less, (q.steps || []).join(' '), q.cell.replace(/<[^>]*>/g, ' ')].join(' '))) say('decimals in the new problems, none in the question: ' + hasDec);
    const pic = B.querySelector('.rt-look .rt-fit>.in');   // a finished picture has nothing still waiting to come in
    if (pic && [...pic.querySelectorAll('*')].some(e => e.tagName !== 'rect' && getComputedStyle(e).opacity < 0.05 && e.textContent.trim())) say('a part of the picture is not showing');
    if (pic && /^(\s*Part \d+:\s*)+$/.test(pic.textContent) && !pic.querySelector('svg,img')) say('part names with no picture');
    const zoom = B.getBoundingClientRect().width / B.offsetWidth;
    for (const x of B.querySelectorAll('.rt-look>div,.rt-c')) {
      const o = x.getBoundingClientRect();
      for (const e of x.querySelectorAll('.rt-pr,.rt-q,.rt-st li,.rt-fit>.in,.rt-wp,.rt-al')) {
        const y = e.getBoundingClientRect();
        if (y.width && (y.bottom > o.bottom + 2 || y.right > o.right + 2)) { say('goes over its box: ' + x.className + ' ' + e.className); break; }
      }
      const w = x.querySelector('.rt-q,.rt-pr'), g = x.querySelector('.rt-fit>.in');
      if (w && g && w.getBoundingClientRect().height && w.getBoundingClientRect().bottom > g.getBoundingClientRect().top + 3) say('picture over the words');
      if (!x.matches('.rt-c')) continue;
      let m = 99, t = '';   // the smallest words of a new problem, in px on the printed page (13 px is about 10 point)
      x.querySelectorAll('.rt-fit *').forEach(e => {
        if (![...e.childNodes].some(n => n.nodeType === 3 && n.data.trim())) return;
        const z = parseFloat(getComputedStyle(e).fontSize), c = e.closest('svg') && e.getScreenCTM && e.getScreenCTM();
        const px = c ? z * Math.hypot(c.a, c.b) / zoom : z * (+x.querySelector('.in').dataset.k || 1);
        if (px < m) { m = px; t = e.textContent.slice(0, 20); }
      });
      if (m < 10) out.small.push(q.n + ': ' + m.toFixed(1) + 'px "' + t + '" new=' + JSON.stringify(q.h.new));
    }
  }
  return out;
}

(async () => {
  const b = await chromium.launch(), bad = [], small = []; let i = 0, qs = 0;
  await Promise.all([0, 1].map(async () => {
    const c = await b.newContext({ viewport: { width: 1366, height: 768 }, reducedMotion: 'reduce', serviceWorkers: 'block' });
    await c.addInitScript(() => Object.defineProperty(navigator, 'webdriver', { get: () => false }));   // the player as teachers see it: in a test browser it opens its old look
    while (i < L.length) {
      const f = L[i++], p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
      try {
        const all = Array.from({ length: papers[f].length }, (_, k) => k + 1).join(',');
        await p.goto(`http://localhost:${PORT}/lessons/reteach/?paper=lessons/tests/${f}&q=${all}`);
        await p.waitForFunction(() => document.body.dataset.ready, null, { timeout: 60000 });
        const r = await p.evaluate(look);
        qs += r.n; r.bad.forEach(m => bad.push(f + ' ' + m)); r.small.forEach(m => small.push(f + ' ' + m)); errs.forEach(m => bad.push(f + ' error: ' + m));
        if (process.env.WORDS) fs.appendFileSync(process.env.WORDS, r.ask.map(m => f + ' ' + m + '\n').join(''));
        if (process.env.SHOTS) {
          await p.setViewportSize({ width: 1366, height: 1300 });
          for (const [k, w] of (await p.$$('.rt-w')).entries()) await w.screenshot({ path: path.join(process.env.SHOTS, f.replace(/\W+/g, '-') + '-' + (k + 1) + '.png') });
        }
      } catch (e) { bad.push(f + ' ' + e.message.split('\n')[0]); }
      await p.close();
    }
    await c.close();
  }));
  if (!process.env.ALL && !process.env.PAPERS) {   // the buttons
    const p = await b.newPage({ viewport: { width: 1366, height: 768 }, reducedMotion: 'reduce' }), ok = (t, m) => t || bad.push('buttons: ' + m); let was = 0;
    const view = f => `http://localhost:${PORT}/lessons/tests/view.html?paper=lessons/tests/${f}&mode=paper`;
    const done = async f => { await f.waitForFunction(n => +document.body.dataset.ready > n, was, { timeout: 60000 }); was++; };
    await p.goto(view('domain-g3-oa/pre.pdf'));
    await p.click('.av-sw [data-m=reteach]'); const f = await (await p.waitForSelector('[data-av-view=reteach]')).contentFrame();
    await done(f); ok(!(await f.$('.rt-w')), 'a page before a question is tapped');
    await f.click('.rt-qs [data-n="4"]'); await done(f); ok((await f.$$('.rt-c')).length === 2, 'question 4 has 2 new problems');
    const t0 = await f.textContent('.rt-new'); await f.click('[data-a=new]'); await done(f); ok(await f.textContent('.rt-new') !== t0, 'New problems gives others');
    ok(!(await f.$('.rt-t em')), 'student page says Answer key'); await f.click('[data-a=key]'); await done(f); ok(await f.$('.rt-t em'), 'Answer key');
    await f.click('[data-show="4"]'); const s = await (await f.waitForSelector('.rt-bm iframe')).contentFrame();
    await s.waitForFunction(() => window.AwsajSteps && (window.AwsajSteps.state() || {}).open, null, { timeout: 40000 });
    ok((await s.evaluate(() => window.AwsajSteps.state().problem)) === 'q-4', 'Show me opens question 4');
    await f.click('[data-b=n]'); ok(await f.isVisible('.rt-one .rt-c'), 'new problem on the board');
    await f.click('[data-b=a]'); ok(/Hide/.test(await f.textContent('[data-b=a]')), 'Show answer');
    await p.keyboard.press('Escape'); ok(!(await f.$('.rt-bd')), 'Escape closes the board');
    await p.goto(view('strand-counting-place-value/A.pdf')); ok(!(await p.isVisible('.av-sw [data-m=reteach]')), 'a strand assessment shows Reteach');
  }
  await b.close();
  small.forEach(m => console.log('small words:', m)); bad.forEach(m => console.log('FAIL', m));
  console.log(`${L.length} papers, ${qs} questions, ${bad.length} failed, ${small.length} with small words`); process.exit(bad.length ? 1 : 0);
})();
