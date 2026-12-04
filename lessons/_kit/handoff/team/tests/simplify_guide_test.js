// Guide: SAY, ASK, LOOK FOR first, the rest folded under "More help", pins remembered (Tim, 4 Dec, handoff/SPED_ELL_DECISIONS.md
// "Simplify" 2; lessons/player/guide3.js). Checks, in classic and A+:
//   - the three lines show on a PK4 slide (pk-compare-mass, slide 9) and a G3 slide (g3-add-and-subtract-1s-10s-100s-and-1000s, slide 11)
//   - More help is folded: the rest of the guide (Point, steps, Whole guide, part notes) is hidden until it is opened
//   - a pin (Options menu) shows its section under the lines, and it is still pinned after a reload (localStorage)
//   - on a slide with several problems, picking another problem changes the lines
//   node lessons/_kit/handoff/team/tests/simplify_guide_test.js [PORT]
// Serves the repo root itself when no PORT is given.
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const argv = process.argv.slice(2);
const PORT = /^\d+$/.test(argv[0] || '') ? +argv.shift() : 0;
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.pdf': 'application/pdf', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2' };
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const CASES = [['pk-compare-mass', 9], ['g3-add-and-subtract-1s-10s-100s-and-1000s', 11]];
const WORDS = /—|\btest\b|\bTA\b/i;

async function serve() {
  if (PORT) return { base: `http://localhost:${PORT}`, close: () => { } };
  const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0].split('#')[0]));
    fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });
  await new Promise(res => srv.listen(0, res));
  return { base: `http://localhost:${srv.address().port}`, close: () => srv.close() };
}
async function load(pg, base, slug, slide, ap) {
  pg.errs = pg.errs || [];
  await pg.goto(`${base}/lessons/${slug}/index.html?layout=${ap ? 'aplus' : 'classic'}#slide=${slide}`); await pg.waitForTimeout(1200);
  if (ap) await pg.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready, null, { timeout: 8000 }).catch(() => { });
  await pg.waitForFunction(() => window.AwsajGuide3, null, { timeout: 8000 }).catch(() => { });
  await pg.evaluate(() => { if (!document.getElementById('guide').classList.contains('open')) window.AwsajPlayer.guide(true); });
  await pg.waitForTimeout(400);
}
const shown = sel => `(() => { const e = document.querySelector(${JSON.stringify(sel)}); if (!e) return false; const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; })()`;
const STATE = `(() => {
  const vis = e => { if (!e) return false; const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const t = s => { const e = document.querySelector(s); return e ? e.textContent.replace(/\\s+/g, ' ').trim() : ''; };
  return { say: t('#guide .g3-say p'), ask: t('#guide .g3-ask p'), ok: t('#guide .g3ok'), no: t('#guide .g3no'),
    sayVis: vis(document.querySelector('#guide .g3-say')), askVis: vis(document.querySelector('#guide .g3-ask')), lookVis: vis(document.querySelector('#guide .g3-look')),
    moreVis: vis(document.querySelector('#guide .g3more')), moreOpen: (document.querySelector('#guide .g3more') || {}).getAttribute ? document.querySelector('#guide .g3more').getAttribute('aria-expanded') : null,
    pointVis: [...document.querySelectorAll('#guideBody .tws-pt')].some(vis), stepVis: [...document.querySelectorAll('#guideBody .tws-step')].some(vis),
    wholeVis: vis(document.getElementById('gWhole')), partVis: [...document.querySelectorAll('#guideBody .gpart')].some(vis),
    bestVis: [...document.querySelectorAll('#guide .gbest-top')].some(vis), firstIsCard: !!(document.getElementById('guideBody').firstElementChild || {}).matches && document.getElementById('guideBody').firstElementChild.matches('.g3') };
})()`;

async function run(b, base, ap) {
  const L = ap ? 'A+' : 'classic';
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
  const pg = await ctx.newPage(); pg.errs = [];
  pg.on('pageerror', e => pg.errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) pg.errs.push(m.text()); });
  try {
    await pg.goto(`${base}/lessons/pk-compare-mass/index.html`); await pg.evaluate(() => localStorage.removeItem('awsajPlayer:guidePins'));
    for (const [slug, slide] of CASES) {
      const tag = `${L} ${slug} slide ${slide}`;
      await load(pg, base, slug, slide, ap);
      const s = await pg.evaluate(STATE);
      ok(s.say && s.sayVis, `${tag}: SAY shows (${s.say})`);
      ok(s.ask && s.askVis && /\?/.test(s.ask), `${tag}: ASK shows a question (${s.ask})`);
      ok(s.ok && s.no && s.lookVis, `${tag}: LOOK FOR shows the right answer and the mistake (${s.ok} | ${s.no})`);
      ok(!WORDS.test(s.say + s.ask + s.ok + s.no), `${tag}: wording (no em dash, "test", "TA")`);
      ok(s.firstIsCard, `${tag}: the three lines come first in the guide`);
      ok(s.moreVis && s.moreOpen === 'false', `${tag}: More help is there and closed`);
      ok(!s.pointVis && !s.stepVis && !s.wholeVis && !s.partVis && !s.bestVis, `${tag}: the rest is folded (${JSON.stringify(s)})`);
      await pg.click('#guide .g3more'); await pg.waitForTimeout(250);
      const o = await pg.evaluate(STATE);
      ok(o.moreOpen === 'true' && o.pointVis && o.wholeVis && o.bestVis, `${tag}: More help opens the whole note (Point, Whole guide, best tools)`);
      await pg.click('#guide .g3more'); await pg.waitForTimeout(200);
      ok(!(await pg.evaluate(STATE)).pointVis, `${tag}: More help closes again`);
    }
    // pin: Options -> Best tools and Point; still pinned after a reload
    const [slug, slide] = CASES[0];
    await load(pg, base, slug, slide, ap);
    await pg.click('#guide .g3opt'); await pg.waitForTimeout(200);
    ok(await pg.evaluate(shown('#guide .g3menu')), `${L}: the options menu opens`);
    await pg.click('#guide .g3menu input[data-pin="best"]'); await pg.waitForTimeout(150);
    await pg.click('#guide .g3menu input[data-pin="point"]'); await pg.waitForTimeout(150);
    await pg.click('#guide .g3mdone'); await pg.waitForTimeout(150);
    let p = await pg.evaluate(STATE);
    ok(p.bestVis && p.pointVis && !p.stepVis && p.moreOpen === 'false', `${L}: pinned Best tools and Point show, the rest stays folded`);
    ok(JSON.stringify(await pg.evaluate(() => JSON.parse(localStorage.getItem('awsajPlayer:guidePins')))) === '["best","point"]', `${L}: pins saved in awsajPlayer:guidePins`);
    await pg.reload(); await load(pg, base, slug, slide, ap);
    p = await pg.evaluate(STATE);
    ok(p.bestVis && p.pointVis && !p.stepVis, `${L}: pins kept after a reload (${JSON.stringify(p)})`);
    const bestTop = await pg.evaluate(() => { const c = document.querySelector('#guide .g3'), bt = document.querySelector('#guide .gbest-top');
      return !!(c && bt && (c.compareDocumentPosition(bt) & Node.DOCUMENT_POSITION_FOLLOWING)); });
    ok(bestTop, `${L}: pinned sections sit under the three lines`);
    const tl = await pg.evaluate(() => { const b = document.querySelector('#guide .gbest-top .gbb'); return b ? b.dataset.k : ''; });
    ok(!!tl, `${L}: a pinned best tool button is there (${tl})`);
    await pg.evaluate(() => localStorage.removeItem('awsajPlayer:guidePins'));
    // several problems on a slide (pk-compare-mass slide 2, Warm-up): picking another one changes the lines
    await load(pg, base, slug, 2, ap);
    await pg.evaluate(() => window.AwsajPlayer.nav.go(1, 0)); await pg.waitForTimeout(400);
    const a = await pg.evaluate(STATE), la = await pg.evaluate(() => (document.querySelector('#guide .g3lab') || {}).textContent);
    await pg.evaluate(() => window.AwsajPlayer.setPick(2)); await pg.waitForTimeout(400);
    const c = await pg.evaluate(STATE), lc = await pg.evaluate(() => (document.querySelector('#guide .g3lab') || {}).textContent);
    ok(a.say && c.say && (a.say !== c.say || a.ask !== c.ask) && la !== lc, `${L}: picking problem 3 changes the lines (${la}: ${a.ask} -> ${lc}: ${c.ask})`);
    ok(/3/.test(lc || ''), `${L}: the card names the picked problem (${lc})`);
    ok(c.moreOpen === 'false' && !c.stepVis, `${L}: still folded after the pick`);
    ok(!pg.errs.length, `${L}: no console errors ${pg.errs.slice(0, 2)}`);
  } catch (e) { ok(false, `${L}: crashed ${String(e.message).split('\n')[0]}`); }
  finally { await ctx.close(); }
}

(async () => {
  const S = await serve(), b = await chromium.launch();
  await run(b, S.base, false);
  await run(b, S.base, true);
  await b.close(); S.close();
  console.log(`simplify_guide: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
