// L5 scope scan: every lesson problem, opened once (step 1 only, no stepping), engine state read headless.
// node scan.js ROOT PORT OUT.jsonl [workers] [slug regex]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [ROOT, PORT, OUT, NW, FILT] = process.argv.slice(2);
const slugs = fs.readdirSync(path.join(ROOT, 'lessons')).filter(s => /^(k|g[1-5])-/.test(s) && fs.existsSync(path.join(ROOT, 'lessons', s, 'index.html')))
  .filter(s => !FILT || new RegExp(FILT).test(s)).sort().filter((s, i) => !process.env.SAMPLE || i % +process.env.SAMPLE === 0);
const done = new Set(); try { fs.readFileSync(OUT, 'utf8').split('\n').filter(Boolean).forEach(l => { try { const r = JSON.parse(l); if (r.lessonDone) done.add(r.slug); } catch (e) { } }); } catch (e) { }
const queue = slugs.filter(s => !done.has(s));
const out = fs.createWriteStream(OUT, { flags: 'a' });
console.log('lessons', slugs.length, 'to do', queue.length);

const PAGE = async () => {
  const A = window.AwsajSteps, GP = (window.LESSON || {}).guideProblems || {};
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const probs = Object.keys(GP).filter(k => /^(warm|pre|ido|wedo|youdo|exit|check)-\d+$/.test(k));
  const list = A.list().map(x => x.q);
  const hidden = A.hidden ? A.hidden() : {}, words = A.words ? A.words() : {}, picBad = A.picBad ? A.picBad() : {}, bars = A.bars ? A.bars() : {};
  const cardKind = q => {
    const btn = [...document.querySelectorAll('[data-q]')].find(c => c.dataset.q === q);
    const host = btn ? (btn.closest('.wcell, .ccell, .ecell, li, section') || btn) : null;
    const hp = host ? host.querySelector('.wvis svg, .pvis svg, .cvis svg, .evis svg, .vis svg, .wvis img, .pvis img, .cvis img, .evis img') : null;
    if (!hp) return '';
    if (hp.tagName.toLowerCase() === 'img') return 'image';
    const T = [...hp.querySelectorAll('text')].map(t => t.textContent.trim()), L = [...hp.querySelectorAll('line')], g = (e, k) => +e.getAttribute(k) || 0;
    const shapes = hp.querySelectorAll('rect, circle, ellipse, polygon, path').length;
    if (hp.querySelector('circle') && T.includes('12') && T.includes('6')) return 'clock';
    const longH = L.some(l => Math.abs(g(l, 'y1') - g(l, 'y2')) < 1 && Math.abs(g(l, 'x2') - g(l, 'x1')) > 100);
    if (longH && T.filter(t => /^-?[\d,.]+$/.test(t)).length >= 3) return 'number line';
    if (!shapes && L.length) return 'lines';
    if (hp.querySelector('rect') && L.length && shapes <= 2) return 'grid or bar';
    if (shapes >= 2 && [...hp.querySelectorAll('rect')].length === shapes) return 'cells or blocks';
    return 'objects';
  };
  const recs = [];
  for (const q of probs) {
    const g = GP[q] || {};
    const r = { q, label: String(g.label || ''), has: list.includes(q), hidden: q in hidden ? String(hidden[q]).slice(0, 80) : null, words: words[q] || null, picBad: picBad[q] ? 1 : 0, bar: bars[q] ? 1 : 0, card: cardKind(q),
      visual: (() => { const h = String(g.html || ''), m = /<h5>Visual<\/h5>([\s\S]*?)(<div class="gstool|<h5>|<\/details>)/.exec(h); return m ? m[1].replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 200) : ''; })(), sec: String(g.sec || '') };
    if (r.has && !window.__NOOPEN) {
      try {
        const ok = await Promise.race([A.open(q), wait(8000).then(() => false)]);
        if (ok) { const s = A.state(); Object.assign(r, { src: s.source, vis: s.visual, goal: s.goal, why: s.why, M: s.total, parts: s.parts, steps: (s.steps || []).map(t => String(t).slice(0, 220)) });
          const qt = document.querySelector('.ps-layer .ps-q'); r.prompt = qt ? qt.textContent.trim().slice(0, 300) : ''; }
        else r.openFail = 1;
        A.close(); await wait(20);
      } catch (e) { r.err = String(e).slice(0, 120); try { A.close(); } catch (e2) { } }
    }
    recs.push(r);
  }
  if (window.__NOOPEN) { const t0 = Date.now(); while (!A.pruned && Date.now() - t0 < 90000 && A.hidden) await wait(200); }
  const H2 = A.hidden ? A.hidden() : {}, W2 = A.words ? A.words() : {}, P2 = A.picBad ? A.picBad() : {}, B2 = A.bars ? A.bars() : {}, RB = A.rebuilt ? A.rebuilt() : {};
  recs.forEach(r => { r.hidden = r.q in H2 ? String(H2[r.q]).slice(0, 80) : null; r.words = W2[r.q] || null; r.picBad = P2[r.q] ? 1 : 0; r.bar = B2[r.q] ? 1 : 0; r.rebuilt = RB[r.q] ? 1 : 0; });
  recs.pruned = !!A.pruned;
  return recs;
};

(async () => {
  const b = await chromium.launch();
  const work = async () => {
    while (queue.length) {
      const slug = queue.shift(); const t0 = Date.now();
      const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage();
      let recs = [];
      try {
        await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html`, { timeout: 60000 });
        await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 45000 }); await p.waitForTimeout(400);
        if (process.env.NOOPEN) await p.evaluate(() => window.__NOOPEN = 1);
        recs = await p.evaluate(PAGE);
        recs.forEach(r => r.slug = slug);
      } catch (e) { recs = [{ slug, err: String(e).slice(0, 200) }]; }
      await ctx.close();
      recs.forEach(r => out.write(JSON.stringify(r) + '\n'));
      out.write(JSON.stringify({ slug, lessonDone: true, ms: Date.now() - t0 }) + '\n');
      process.stdout.write(`${slug} ${recs.length} ${Date.now() - t0}ms\n`);
    }
  };
  await Promise.all(Array.from({ length: +(NW || 4) }, work));
  await b.close(); out.end();
})();
