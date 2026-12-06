// Tools on a new problem (Tim, 6 Dec; lessons/player/tk/tk.js problemChanged / openBest, aplus.js openTool):
// - the tool the player opens AUTOMATICALLY for a new problem replaces the one it opened for the last problem
//   (auto tool windows are marked data-tk-auto="1");
// - a tool the teacher opened by CLICKING is never closed automatically: the new problem's tool opens beside it;
// - a click always ADDS a tool (and a click on an auto tool makes it the teacher's, kept at the next problem).
// Then a spot-check on a sample of lessons from every grade (PK4-G5) and the intervention pathway, on slides and the
// sheet (PDF) view: click a best tool, Next three times, count the tools left open.
//   node lessons/_kit/handoff/team/tests/tools_replace_test.js PORT          (all)
//   SPOT=only node ... PORT                                                   (only the spot-check: counts, no unit checks)
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const PORT = +(process.argv[2] || 8977), B = `http://localhost:${PORT}`;
const SHOTS = process.env.SHOTS || '';
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const Q = '?layout=aplus&bar=simple';

// open tool windows: id, auto flag; the problem's best tools; the A+ tool tabs
const state = p => p.evaluate(() => {
  const q = window.AwsajPlayer.currentProblem();
  return {
    pk: q ? (q.key || q.label) : null,
    best: ((window.AwsajAplus.bestList && window.AwsajAplus.bestList()) || []).filter(x => !x.planned).map(x => x.k),
    panels: [...document.querySelectorAll('.panel')].filter(x => x.isConnected).map(x => ({ id: x.id, auto: x.dataset.tkAuto === '1' })),
    tabs: [...document.querySelectorAll('.ap-tab[data-id^="tool:"]:not(.closing)')].map(t => t.dataset.id.slice(5)),
  };
});
const next = async p => { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(700); };
async function toBest(p, max = 16) { for (let i = 0; i < max; i++) { const s = await state(p); if (s.best.length && s.pk) return s; await next(p); } return null; }
const clickBest = async (p, n = 0) => { const b = p.locator('#guideBody .gbest-top .gbb:not(.planned)').nth(n); if (!(await b.count())) return false; if (await b.isVisible()) await b.click(); else await b.evaluate(e => e.click()); await p.waitForTimeout(900); return true; };

(async () => {
  const b = await chromium.launch();
  const errs = [];
  const open = async u => { const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: SHOTS ? 2 : 1 }); const p = await ctx.newPage(); p.on('pageerror', e => errs.push(u + ': ' + e.message)); await p.goto(B + '/' + u); await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && window.AwsajTK, null, { timeout: 30000 }); await p.waitForTimeout(1500); return p; };

  if (process.env.SPOT !== 'only') {
    const U = `lessons/g2-add-1s-across-a-10/index.html${Q}`;
    // ---- 1. Next twice: only the current problem's auto tool is open
    let p = await open(U);
    let s = await toBest(p); ok(!!s, '1: a problem with best tools');
    await clickBest(p); s = await state(p);
    const K = s.panels[0] && s.panels[0].id;
    ok(s.panels.length === 1 && !s.panels[0].auto, `1: a clicked tool is not auto ${JSON.stringify(s.panels)}`);
    await next(p); s = await state(p);
    ok(s.panels.filter(x => x.auto).length === 1 && s.panels.some(x => x.id === K), `1: Next: the new problem's tool opens beside the clicked one ${JSON.stringify(s.panels)}`);
    if (SHOTS) await p.screenshot({ path: path.join(SHOTS, 'after_1_next.png') });
    // close the clicked tool (its tab's ✕): only the auto tool is left
    await p.evaluate(K => document.querySelector(`.ap-tab[data-id="tool:${K}"] .tx`).click(), K); await p.waitForTimeout(500);
    for (let i = 1; i <= 2; i++) {
      await next(p); s = await state(p);
      const want = 'p-' + s.best[0];
      ok(s.panels.length === 1 && s.panels[0].auto && s.panels[0].id === want, `1: Next ${i}: only the current problem's auto tool (${want}) is open ${s.pk} ${JSON.stringify(s.panels)}`);
      ok(s.tabs.length === s.panels.length, `1: Next ${i}: one tool tab per open tool ${JSON.stringify(s.tabs)}`);
    }
    await p.context().close();

    // ---- 2. a clicked tool survives Next (twice), beside one auto tool
    p = await open(U); await toBest(p); await clickBest(p);
    let K2 = (await state(p)).panels[0].id;
    for (let i = 1; i <= 3; i++) {
      await next(p); s = await state(p);
      ok(s.panels.some(x => x.id === K2 && !x.auto), `2: Next ${i}: the clicked tool ${K2} is still open ${JSON.stringify(s.panels)}`);
      ok(s.panels.filter(x => x.auto).length <= 1, `2: Next ${i}: at most one auto tool ${JSON.stringify(s.panels)}`);
      ok(s.panels.length <= 2, `2: Next ${i}: no pile of tools ${JSON.stringify(s.panels)}`);
    }
    if (SHOTS) await p.screenshot({ path: path.join(SHOTS, 'after_3_next.png') });

    // ---- 3. a click adds: another best tool clicked while an auto tool is open; a click on the auto tool keeps it
    s = await state(p); const n0 = s.panels.length, autoId = (s.panels.find(x => x.auto) || {}).id;
    const ids0 = new Set(s.panels.map(x => x.id));
    const nb = await p.locator('#guideBody .gbest-top .gbb:not(.planned)').count();
    let added = false;
    for (let i = 0; i < nb && !added; i++) {
      const k = await p.locator('#guideBody .gbest-top .gbb:not(.planned)').nth(i).evaluate(e => e.dataset.k);
      if (k && ids0.has('p-' + k)) continue;
      await clickBest(p, i); s = await state(p);
      added = s.panels.length === n0 + 1;
    }
    ok(added, `3: a click adds a tool (${n0} -> ${s.panels.length}) ${JSON.stringify(s.panels)}`);
    ok(!autoId || s.panels.some(x => x.id === autoId), `3: the auto tool is still there after the click`);
    ok(s.panels.filter(x => !x.auto).length >= 2, `3: the clicked tools are not auto ${JSON.stringify(s.panels)}`);
    // the Tools menu (All tools) adds too
    await p.evaluate(() => window.AwsajAplus.openTool('ruler')); await p.waitForTimeout(600); s = await state(p);
    ok(s.panels.some(x => x.id === 'p-ruler' && !x.auto), `3: a tool from All tools adds (not auto) ${JSON.stringify(s.panels)}`);
    const keep = s.panels.filter(x => !x.auto).map(x => x.id);
    await next(p); s = await state(p);
    ok(keep.every(id => s.panels.some(x => x.id === id)), `3: every clicked tool survives Next ${JSON.stringify(s.panels)}`);
    // a click on the open auto tool (no set-up) makes it the teacher's
    const a = s.panels.find(x => x.auto);
    if (a) {
      await p.evaluate(k => window.AwsajAplus.openTool(k), a.id.slice(2)); await p.waitForTimeout(400);
      await next(p); s = await state(p);
      ok(s.panels.some(x => x.id === a.id && !x.auto), `3: an auto tool the teacher clicked is kept at the next problem ${JSON.stringify(s.panels)}`);
    }
    await p.context().close();
  }

  // ---- 4. spot-check: 2 lessons per grade (PK4-G5) + intervention lessons, slides and sheet view
  const IX = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/index.json'), 'utf8')).lessons;
  const byId = {}; IX.forEach(l => { byId[l.id] = l; });
  const sample = [];
  for (const g of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) {
    const L = IX.filter(l => l.grade === g && !l.enrichment).filter(l => fs.existsSync(path.join(ROOT, l.path, 'index.html')));
    [Math.floor(L.length / 4), Math.floor(L.length * 3 / 4)].forEach(i => L[i] && sample.push({ g, u: L[i].path }));
  }
  const PWJ = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/intervention/pathways.json'), 'utf8'));
  PWJ.strands.slice(0, 8).filter((x, i) => i % 3 === 0).forEach(st => {
    const r = st.rungs[Math.floor(st.rungs.length / 2)], step = r && r.steps.find(x => x.lessons && x.lessons.length && byId[x.lessons[0]]);
    if (step) sample.push({ g: 'INT', u: byId[step.lessons[0]].path, pw: '&pw=intervention' });
  });
  const C = { runs: 0, tested: 0, pile: 0, lost: 0, noBest: 0 };
  for (const sm of sample) {
    for (const view of ['slides', 'sheet']) {
      C.runs++;
      let p;
      try {
        p = await open(`${sm.u}index.html${Q}${sm.pw || ''}`);
        if (view === 'sheet') { await p.keyboard.press('s'); await p.waitForTimeout(1500); }
        const s0 = await toBest(p);
        if (!s0 || !(await clickBest(p))) { C.noBest++; console.log(`  ${sm.g} ${sm.u} ${view}: no best tool to click`); await p.context().close(); continue; }
        const K = (await state(p)).panels.map(x => x.id)[0];
        let maxOther = 0, lost = false, maxAuto = 0;
        for (let i = 0; i < 3; i++) {
          await next(p); const s = await state(p);
          maxOther = Math.max(maxOther, s.panels.filter(x => x.id !== K).length);
          maxAuto = Math.max(maxAuto, s.panels.filter(x => x.auto).length);
          if (!s.panels.some(x => x.id === K)) lost = true;
        }
        C.tested++; if (maxOther > 1) C.pile++; if (lost) C.lost++;
        console.log(`  ${sm.g} ${sm.u} ${view}: clicked ${K}; others open at most ${maxOther} (auto ${maxAuto})${lost ? ', CLICKED TOOL CLOSED' : ''}`);
        if (process.env.SPOT !== 'only') {
          ok(maxOther <= 1 && maxAuto <= 1, `4: ${sm.u} ${view}: tools do not pile up (${maxOther})`);
          ok(!lost, `4: ${sm.u} ${view}: the clicked tool is never closed`);
        }
      } catch (e) { ok(false, `4: ${sm.u} ${view}: crashed ${String(e.message).split('\n')[0]}`); }
      if (p) await p.context().close();
    }
  }
  console.log(`spot-check: ${sample.length} lessons (PK4-G5 + ${sample.filter(x => x.g === 'INT').length} intervention) x slides/sheet = ${C.runs} runs; ` +
    `${C.tested} tested, ${C.noBest} with no best tool; tools piled up (more than one beside the clicked one) in ${C.pile}; clicked tool closed in ${C.lost}`);
  ok(!errs.length, 'no page errors ' + errs.slice(0, 3).join(' | '));
  await b.close();
  console.log(`tools_replace_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
