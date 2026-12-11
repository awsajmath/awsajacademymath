// Guide: SAY, ASK, LOOK FOR first, the rest folded under "More help", pins remembered (Tim, 4 Dec, handoff/SPED_ELL_DECISIONS.md
// "Simplify" 2; lessons/player/guide3.js). Checks, in classic and A+:
//   - the best tool buttons at the very top, then the three lines, on a PK4 slide (pk-compare-mass, slide 9) and a G3 slide
//     (g3-add-and-subtract-1s-10s-100s-and-1000s, slide 11)
//   - More help is folded: the rest of the guide (Point, steps, Whole guide, part notes) is hidden until it is opened
//   - a pin (Options menu) shows its section under the lines, and it is still pinned after a reload (localStorage)
//   - on a slide with several problems, picking another problem changes the lines
//   - supports (option C, Tim 4 Dec): no support pills, no A+ "Additional supports" tab; the No writing access switch
//     (PK4: on view); "Your groups" with (change) writing awsaj_class.groups (other fields kept, "awsaj-class" event,
//     a Class setup link); one line per group;
//     the switch off hides it with a note and is remembered; Settings brings it back
//   - a hand-made lessons/guide3/<slug>.json (served by the test, nothing is written there) wins for its slide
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
  const gb = document.getElementById('guideBody'), card = gb.querySelector(':scope > .g3'), top = gb.querySelector(':scope > .gbest-top');
  return { say: t('#guide .g3-say p'), ask: t('#guide .g3-ask p'), ok: t('#guide .g3ok'), no: t('#guide .g3no'),
    sayVis: vis(document.querySelector('#guide .g3-say')), askVis: vis(document.querySelector('#guide .g3-ask')), lookVis: vis(document.querySelector('#guide .g3-look')),
    moreVis: vis(document.querySelector('#guide .g3more')), moreOpen: document.querySelector('#guide .g3more') ? document.querySelector('#guide .g3more').getAttribute('aria-expanded') : null,
    pointVis: [...document.querySelectorAll('#guideBody .tws-pt')].some(vis), stepVis: [...document.querySelectorAll('#guideBody .tws-step')].some(vis),
    watchVis: [...document.querySelectorAll('#guideBody .tws-wl')].some(vis),
    wholeVis: vis(document.getElementById('gWhole')), partVis: [...document.querySelectorAll('#guideBody .gpart')].some(vis),
    bestVis: !!top && vis(top) && !!top.querySelector('.gbb'), order: !!card && (top ? gb.firstElementChild === top && top.nextElementSibling === card : gb.firstElementChild === card),
    pills: [...document.querySelectorAll('#guide .gsupstrip, #guide .gss-c, #guide .gbnp')].some(vis),
    supTab: vis(document.querySelector('.ap-tab[data-id="support"]')),
    np: vis(document.querySelector('#guide .g3np .g3sw[aria-checked="true"]')), note: t('#guide .g3npnote'),
    groups: t('#guide .g3grp'), ell: vis(document.querySelector('#guide .g3gl-ell')) || vis(document.querySelector('#guide .g3-ss')),
    // D0-2: the ELL line is the Class echo card when the strip is off
    tier: vis(document.querySelector('#guide .g3gl-tier23')),
    supAfterCard: !!card && !!card.nextElementSibling && card.nextElementSibling.matches('.g3sup') };
})()`;

async function run(b, base, ap) {
  const L = ap ? 'A+' : 'classic';
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
  const HAND = { slug: 'pk-compare-mass', slides: [{ n: 5, say: 'Hand say line.', ask: 'Hand ask line?', look_for: { right: 'Hand right.', mistake: 'Hand mistake.' } }] };
  // pk-compare-mass: a test file with slide 5 only (the made lines are checked on slides 9 and 2); G3: the real lessons/guide3 file
  await ctx.route(/\/lessons\/guide3\/pk-compare-mass\.json/, r => r.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(HAND) }));
  const pg = await ctx.newPage(); pg.errs = [];
  pg.on('pageerror', e => pg.errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) pg.errs.push(m.text()); });
  try {
    await pg.goto(`${base}/lessons/pk-compare-mass/index.html`);
    await pg.evaluate(() => { ['awsajPlayer:guidePins', 'awsajPlayer:npSwitch'].forEach(k => localStorage.removeItem(k)); localStorage.setItem('awsaj_class', JSON.stringify({ grade: 'PK4', pace: 3 })); });
    for (const [slug, slide] of CASES) {
      const tag = `${L} ${slug} slide ${slide}`;
      await load(pg, base, slug, slide, ap);
      const s = await pg.evaluate(STATE);
      ok(s.say && s.sayVis, `${tag}: SAY shows (${s.say})`);
      ok(s.ask && s.askVis && /\?/.test(s.ask), `${tag}: ASK shows a question (${s.ask})`);
      ok(s.ok && s.no && s.lookVis, `${tag}: LOOK FOR shows the right answer and the mistake (${s.ok} | ${s.no})`);
      ok(!WORDS.test(s.say + s.ask + s.ok + s.no), `${tag}: wording (no em dash, "test", "TA")`);
      if (/^g3-/.test(slug)) ok(/add tens to 6,058/.test(s.say) && /5 tens \+ 5 tens/.test(s.ask), `${tag}: the lines come from lessons/guide3/${slug}.json (${s.say} | ${s.ask})`);
      ok(s.bestVis && s.order, `${tag}: the best tool buttons at the very top, then the three lines`);
      ok(s.supAfterCard && /ELL/.test(s.groups) && /Tier 2-3/.test(s.groups) && s.ell && s.tier, `${tag}: supports under LOOK FOR: Your groups ELL and Tier 2-3, one line each (${s.groups})`);
      ok(!s.pills && !s.supTab, `${tag}: no support pills and no Additional supports tab`);
      if (/^pk-/.test(slug)) ok(!s.np, `${tag}: No writing access is under More help by default (PK4)`);
      ok(s.moreVis && s.moreOpen === 'false', `${tag}: More help is there and closed`);
      ok(!s.pointVis && !s.stepVis && !s.wholeVis && !s.partVis, `${tag}: the rest is folded (${JSON.stringify(s)})`);
      await pg.click('#guide .g3more'); await pg.waitForTimeout(250);
      const o = await pg.evaluate(STATE);
      ok(o.moreOpen === 'true' && o.pointVis && o.wholeVis && o.stepVis, `${tag}: More help opens the whole note (Point, steps, Whole guide)`);
      // More help holds all of the original Guide D wording of the slide, as the guide showed it (nothing changed)
      const all = await pg.evaluate(() => { const vis = e => e.getBoundingClientRect().height > 0, al = x => (x || '').toLowerCase().replace(/[^a-z0-9]/g, '');
        const th = document.querySelector('#guideBody .gthis'), host = th.querySelector('.gq.gpick') || th;
        const want = [...host.querySelectorAll('.tws-pt, .tws-say, .tws-st, .tws-step, .tws-wt, .tws-stu, .gsi-ell .gsit, .gsi-tier2 .gsit, .gtools')].filter(e => !e.closest('.gsupport'));
        return { n: want.length, hidden: want.filter(e => !vis(e)).map(e => e.className + ': ' + al(e.textContent).slice(0, 30)), split: [...host.querySelectorAll('details.gsplit')].every(d => d.open && vis(d)) }; });
      ok(all.n >= 5 && !all.hidden.length && all.split, `${tag}: More help shows all the original wording (Point, Say, Students say, Steps, Watch for, For the class, Tools, ELL, Tier 2-3) (${all.n} parts, hidden: ${all.hidden})`);
      await pg.click('#guide .g3more'); await pg.waitForTimeout(200);
      ok(!(await pg.evaluate(STATE)).pointVis, `${tag}: More help closes again`);
    }
    const [slug, slide] = CASES[0];
    // pin: Options -> Point and Watch for; still pinned after a reload
    await load(pg, base, slug, slide, ap);
    await pg.click('#guide .g3opt'); await pg.waitForTimeout(200);
    ok(await pg.evaluate(shown('#guide .g3menu')), `${L}: the options menu opens`);
    await pg.click('#guide .g3menu input[data-pin="point"]'); await pg.waitForTimeout(150);
    await pg.click('#guide .g3menu input[data-pin="watch"]'); await pg.waitForTimeout(150);
    await pg.click('#guide .g3mdone'); await pg.waitForTimeout(150);
    let p = await pg.evaluate(STATE);
    ok(p.pointVis && p.watchVis && !p.stepVis && p.moreOpen === 'false', `${L}: pinned Point and Watch for show, the rest stays folded`);
    ok(JSON.stringify(await pg.evaluate(() => JSON.parse(localStorage.getItem('awsajPlayer:guidePins')))) === '["point","watch"]', `${L}: pins saved in awsajPlayer:guidePins`);
    await pg.reload(); await load(pg, base, slug, slide, ap);
    p = await pg.evaluate(STATE);
    ok(p.pointVis && p.watchVis && !p.stepVis, `${L}: pins kept after a reload (${JSON.stringify(p)})`);
    ok(await pg.evaluate(() => { const c = document.querySelector('#guide .g3'), pt = [...document.querySelectorAll('#guideBody .tws-pt')].find(x => x.getBoundingClientRect().height > 0);
      return !!(c && pt && (c.compareDocumentPosition(pt) & Node.DOCUMENT_POSITION_FOLLOWING)); }), `${L}: pinned sections sit under the lines`);
    // pin ELL and Tier 2-3 access: the original items show under the lines, folded
    await pg.evaluate(() => { localStorage.setItem('awsajPlayer:guidePins', JSON.stringify(['ell', 'tier2', 'students'])); window.AwsajGuide3.render(); }); await pg.waitForTimeout(200);
    const acc = await pg.evaluate(() => { const vis = e => !!e && e.getBoundingClientRect().height > 0;
      return { ell: [...document.querySelectorAll('#guideBody .gsi-ell')].some(vis), tier: [...document.querySelectorAll('#guideBody .gsi-tier2')].some(vis),
        st: [...document.querySelectorAll('#guideBody .tws-st')].some(vis), step: [...document.querySelectorAll('#guideBody .tws-step')].some(vis) }; });
    ok(acc.ell && acc.tier && acc.st && !acc.step, `${L}: pinned ELL access, Tier 2-3 access and Students say show (original wording), steps stay folded (${JSON.stringify(acc)})`);
    await pg.evaluate(() => localStorage.removeItem('awsajPlayer:guidePins'));
    // groups: (change) -> only ELL; awsaj_class keeps its other fields; only the ELL line shows
    await load(pg, base, slug, slide, ap);
    await pg.evaluate(() => { window.__clsEv = 0; window.addEventListener('awsaj-class', () => window.__clsEv++); });
    await pg.click('#guide .g3chg'); await pg.waitForTimeout(150);
    ok(await pg.evaluate(() => { const a = document.querySelector('#guide .g3gpick a.g3setup'); return !!a && /\.\.\/\.\.\/index\.html#setup$/.test(a.getAttribute('href')); }), `${L}: the picker links to Class setup (../../index.html#setup)`);
    await pg.click('#guide .g3gpick input[data-grp="tier23"]'); await pg.waitForTimeout(150);
    ok(await pg.evaluate(() => window.__clsEv) >= 1, `${L}: (change) sends the "awsaj-class" event`);
    let g = await pg.evaluate(STATE), cls = await pg.evaluate(() => JSON.parse(localStorage.getItem('awsaj_class')));
    ok(JSON.stringify(cls.groups) === '["ell"]' && cls.grade === 'PK4' && cls.pace === 3, `${L}: (change) writes awsaj_class.groups and keeps the rest (${JSON.stringify(cls)})`);
    ok(g.ell && !g.tier && /ELL/.test(g.groups) && !/Tier/.test(g.groups), `${L}: only the ELL line with groups = ELL (${g.groups})`);
    await pg.evaluate(() => localStorage.setItem('awsaj_class', JSON.stringify({ grade: 'PK4', pace: 3, groups: [] })));
    await pg.reload(); await load(pg, base, slug, slide, ap);
    g = await pg.evaluate(STATE);
    ok(g.ell && g.tier, `${L}: empty groups show both lines`);
    // No writing access (Tim, 5 Dec night): under More help by default; Settings turns it on as the default; the switch turns it off
    ok(!(await pg.evaluate(STATE)).np, `${L}: No writing access is not on view by default (under More help)`);
    if (ap) { await pg.click('#apSetB'); await pg.waitForTimeout(300); }
    else { await pg.click('#dockCfg'); await pg.waitForTimeout(300); }
    const set = ap ? '#apSet [data-g3np]' : '#dockMenu [data-g3np]';
    ok(await pg.evaluate(shown(set)), `${L}: Settings has "No writing access in the Guide"`);
    await pg.click(set); await pg.waitForTimeout(250);
    if (ap) await pg.click('#apSet [data-x]').catch(() => { }); else await pg.mouse.click(400, 400);
    await pg.waitForTimeout(200);
    ok((await pg.evaluate(STATE)).np && await pg.evaluate(() => localStorage.getItem('awsajPlayer:npSwitch')) === 'on', `${L}: Settings turns it on as the default (saved)`);
    await pg.reload(); await load(pg, base, slug, slide, ap);
    ok((await pg.evaluate(STATE)).np, `${L}: still on after a reload`);
    await pg.click('#guide .g3sw'); await pg.waitForTimeout(250);
    g = await pg.evaluate(STATE);
    ok(!g.np && /No writing access is off\. It is still under More help; Settings brings it back\./.test(g.note), `${L}: switch off: it goes back under More help with a note (${g.note})`);
    ok(await pg.evaluate(() => localStorage.getItem('awsajPlayer:npSwitch')) === null, `${L}: switch off is saved (awsajPlayer:npSwitch cleared)`);
    await pg.waitForTimeout(5600);
    ok(!(await pg.evaluate(STATE)).note, `${L}: the note goes after about 5 s`);
    // hand-made lines (lessons/guide3/pk-compare-mass.json, slide 5) win over the made ones
    await pg.evaluate(() => window.AwsajPlayer.nav.go(4)); await pg.waitForTimeout(400);
    g = await pg.evaluate(STATE);
    ok(g.say === '“Hand say line.”' && g.ask === '“Hand ask line?”' && /Hand right\./.test(g.ok) && /Hand mistake\./.test(g.no), `${L}: the hand-made file wins for its slide (${g.say} | ${g.ask} | ${g.ok} | ${g.no})`);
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
