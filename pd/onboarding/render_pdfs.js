// The onboarding guides as PDFs, from guides.html?print=<key>. Run a server at the repo root, then:
//   node pd/onboarding/render_pdfs.js http://127.0.0.1:8811/        (needs Playwright)
const { chromium } = require('playwright'); const path = require('path');
const base = process.argv[2] || 'http://127.0.0.1:8811/';
const OUT = { groups: 'guide-1-maintaining-groups', units: 'guide-2-moving-through-units', assess: 'guide-3-when-to-give-assessments', all: 'onboarding-guides-all' };
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ serviceWorkers: 'block' }), p = await c.newPage();
  await p.addInitScript(() => { window.print = () => { }; });
  for (const k in OUT) {
    await p.goto(base + 'guides.html?print=' + k, { waitUntil: 'networkidle' });
    await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; }))); });
    await p.pdf({ path: path.join(__dirname, OUT[k] + '.pdf'), preferCSSPageSize: true, printBackground: true });
  }
  await b.close();
})();
