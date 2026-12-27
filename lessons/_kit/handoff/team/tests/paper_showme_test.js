#!/usr/bin/env node
/* The Show me button on every question of an assessment's paper view (lessons/tests/view.js), Tim 23 Dec 2026.
   node paper_showme_test.js [port]            one paper of each kind: as many buttons as questions, each opens its own question on the board with its steps
   ALL=1 node paper_showme_test.js [port]      every paper: the questions found in its PDF (no clicks), about 3 minutes
   Needs a server at the root of the site (python3 -m http.server 8123) and Playwright. */
require('./teacher_view.js');
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const PORT = process.argv[2] || 8123, ROOT = path.resolve(__dirname, '../../../../..'), TESTS = path.join(ROOT, 'lessons/tests');
// paper -> how many questions it has, from the items files
const N = {};
const walk = o => { if (Array.isArray(o)) return; for (const k in o) { const v = o[k]; if (k === 'forms') for (const f of Object.values(v)) add(f); else if (v && typeof v === 'object') walk(v); } };
let dir = ''; const add = f => { if (f.paper && f.items && f.items.length) { let p = f.paper.replace(/^.*lessons\/tests\//, '').replace(/domain-(pre|post)\.pdf$/, '$1.pdf'); if (!p.includes('/')) p = dir + '/' + p; if (fs.existsSync(path.join(TESTS, p))) N[p] = f.items.length; } };
for (const d of fs.readdirSync(TESTS)) { const f = path.join(TESTS, d, 'items.json'); if (fs.existsSync(f)) { dir = d; walk(JSON.parse(fs.readFileSync(f, 'utf8'))); } }
const all = Object.keys(N).sort(), kinds = [/^domain-/, /^strand-/, /^rung-/, /^quiz-path-/, /^quiz-g/, /^pk/, /^k-/, /^g\d/].map(r => all.find(p => r.test(p))).filter(Boolean);
(async () => {
  const L = process.env.ALL ? all : kinds, b = await chromium.launch(), bad = []; let i = 0, q = 0, opened = 0;
  await Promise.all([0, 1, 2].map(async () => {
    const c = await b.newContext({ viewport: { width: 1280, height: 720 }, reducedMotion: 'reduce', serviceWorkers: 'block' }), p = await c.newPage();
    while (i < L.length) {
      const f = L[i++], url = `http://localhost:${PORT}/lessons/tests/view.html?paper=lessons/tests/${f}&mode=paper`;
      try {
        await p.goto(url, { waitUntil: 'domcontentloaded' });
        await p.waitForSelector('[data-av-pages]', { timeout: 60000 });
        const s = await p.$$eval('.av-show', B => B.map(x => +x.dataset.avShow)); q += s.length;
        if (s.length !== N[f] || s.some((n, k) => n !== k + 1)) { bad.push(`${f}: ${N[f]} questions, buttons ${s.join(',')}`); continue; }
        if (process.env.ALL) continue;
        const n = Math.ceil(s.length / 2); await p.click(`.av-show[data-av-show="${n}"]`);
        const fr = await (await p.waitForSelector('iframe.av-frame', { timeout: 20000 })).contentFrame();
        await fr.waitForSelector('.ps-layer .ps-next', { timeout: 60000 });
        const on = await fr.$eval('#stage > section.on', x => x.dataset.q);
        if (on !== 'q-' + n) bad.push(`${f}: Show me ${n} opened ${on}`); else opened++;
      } catch (e) { bad.push(`${f}: ${e.message.split('\n')[0]}`); }
    }
  }));
  await b.close(); console.log(`${L.length} papers, ${q} buttons, ${opened} opened, ${bad.length} wrong`); bad.slice(0, 40).forEach(x => console.log('  ' + x)); process.exit(bad.length ? 1 : 0);
})();
