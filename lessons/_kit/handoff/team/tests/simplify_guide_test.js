// Guide: SAY, ASK, LOOK FOR first, then the Guide part and More help, both always open; an "Always show" switch on every
// section moves it up and back, remembered (Tim, 4 Dec, handoff/SPED_ELL_DECISIONS.md "Simplify" 2; Tim, 11 Dec, M5 V1;
// lessons/player/guide3.js). Checks, in classic and A+:
//   - the best tool buttons at the very top, then the three lines, on a PK4 slide (pk-compare-mass, slide 9) and a G3 slide
//     (g3-add-and-subtract-1s-10s-100s-and-1000s, slide 11)
//   - the Guide part and More help are both always open (no More help button, no pin menu): Point, steps, Whole guide show
//   - a section's "Always show" switch moves it up into the Guide part and back, and it is still up after a reload
//     (localStorage awsajPlayer:guideShow:<key>); the old settings (guidePins, npSwitch, cvGuide) are moved into it
//   - on a slide with several problems, picking another problem changes the lines
//   - supports: no support pills, no A+ "Additional supports" tab; "Your groups" with (change) writing awsaj_class.groups
//     (other fields kept, "awsaj-class" event, a Class setup link); ELL access and Tier 2-3 access up by default;
//     No writing access in More help by default, Settings and its switch move it
//   - a hand-made lessons/guide3/<slug>.json (served by the test, nothing is written there) wins for its slide
//   node lessons/_kit/handoff/team/tests/simplify_guide_test.js [PORT]
// Serves the repo root itself when no PORT is given.
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
// a lesson's one data file (lessons/bundles/<slug>.z: "AWZ1", length, deflated JSON; databundles.js), changed by fn
const editBundle = async (r, fn) => {
  const zl = require('zlib'), res = await r.fetch(); if (!res.ok()) return r.fulfill({ response: res });
  const b = await res.body(), z = b.slice(0, 4).toString() === 'AWZ1';
  const j = JSON.parse((z ? zl.inflateRawSync(b.slice(8)) : b).toString('utf8')); fn(j);
  const raw = Buffer.from(JSON.stringify(j), 'utf8'), n = Buffer.alloc(4); n.writeUInt32LE(raw.length);
  return r.fulfill({ status: 200, contentType: 'application/octet-stream', body: z ? Buffer.concat([Buffer.from('AWZ1'), n, zl.deflateRawSync(raw)]) : raw });
};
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
  await pg.goto(`${base}/lessons/${slug}/index.html?layout=${ap ? 'aplus&bar=simple' : 'classic&bar=full'}#slide=${slide}`); await pg.waitForTimeout(1200);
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
    parts: vis(document.querySelector('#guide .g3ph-guide')) && vis(document.querySelector('#guide .g3ph-more')), moreBtn: !!document.querySelector('#guide .g3more, #guide .g3opt, #guide .g3menu'),
    pointVis: [...document.querySelectorAll('#guideBody .tws-pt')].some(vis), stepVis: [...document.querySelectorAll('#guideBody .tws-step')].some(vis),
    watchVis: [...document.querySelectorAll('#guideBody .tws-wl')].some(vis),
    upKeys: [...document.querySelectorAll('#guideBody .g3up .g3sec')].filter(vis).map(e => e.dataset.sec), moreKeys: [...document.querySelectorAll('#guideBody .g3mh .g3sec')].filter(vis).map(e => e.dataset.sec),
    wholeVis: vis(document.getElementById('gWhole')), partVis: [...document.querySelectorAll('#guideBody .gpart')].some(vis),
    bestVis: !!top && vis(top) && !!top.querySelector('.gbb'), order: !!card && (top ? top.nextElementSibling === card && !!top.previousElementSibling && top.previousElementSibling.matches('.g3besth') : true),
    pills: [...document.querySelectorAll('#guide .gsupstrip, #guide .gss-c, #guide .gbnp')].some(vis),
    supTab: vis(document.querySelector('.ap-tab[data-id="support"]')),
    np: vis(document.querySelector('#guide .g3up .g3sec-np')), npMore: vis(document.querySelector('#guide .g3mh .g3sec-np')),
    groups: t('#guide .g3grp'), ell: vis(document.querySelector('#guide .g3up .g3sec-ell')) || vis(document.querySelector('#guide .g3-ss')),  /* D0-2: the ELL line is the Class echo card when the strip is off */ tier: vis(document.querySelector('#guide .g3up .g3sec-tier2')),
    supAfterCard: !!card && !!card.nextElementSibling && card.nextElementSibling.matches('.g3up'),
    teach: !!card && card.classList.contains('g3teach'), oldParts: !!gb.querySelector('.g3up, .g3mh'), sw: [...document.querySelectorAll('#guide .g3as')].filter(b => b.dataset.sec !== 'best').length };
})()`;

async function run(b, base, ap) {
  const L = ap ? 'A+' : 'classic';
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
  const HAND = { slug: 'pk-compare-mass', slides: [{ n: 5, say: 'Hand say line.', ask: 'Hand ask line?', look_for: { right: 'Hand right.', mistake: 'Hand mistake.' } }] };
  // pk-compare-mass: a test file with slide 5 only (the made lines are checked on slides 9 and 2); G3: the real lessons/guide3 file
  // the live site reads the Guide lines from the lesson's one file (databundles.js): without its guide3 part, the read
  // goes on to the per-lesson path and the mock below
  await ctx.route(/\/lessons\/bundles\/pk-compare-mass\.z/, r => editBundle(r, j => { delete j.guide3; }));
  await ctx.route(/\/lessons\/guide3\/pk-compare-mass\.json/, r => r.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(HAND) }));
  const pg = await ctx.newPage(); await pg.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } }); pg.errs = [];
  pg.on('pageerror', e => pg.errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) pg.errs.push(m.text()); });
  try {
    await pg.goto(`${base}/lessons/pk-compare-mass/index.html`);
    await pg.evaluate(() => { Object.keys(localStorage).filter(k => /^awsajPlayer:(guideShow|guidePins|npSwitch|cvGuide)/.test(k)).forEach(k => localStorage.removeItem(k)); localStorage.setItem('awsaj_class', JSON.stringify({ grade: 'PK4', pace: 3 })); });
    for (const [slug, slide] of CASES) {
      const tag = `${L} ${slug} slide ${slide}`;
      await load(pg, base, slug, slide, ap);
      const s = await pg.evaluate(STATE);
      ok(s.say && s.sayVis, `${tag}: SAY shows (${s.say})`);
      ok(s.ask && s.askVis && /\?/.test(s.ask), `${tag}: ASK shows a question (${s.ask})`);
      ok(s.ok && s.no && s.lookVis, `${tag}: LOOK FOR shows the right answer and the mistake (${s.ok} | ${s.no})`);
      ok(!WORDS.test(s.say + s.ask + s.ok + s.no), `${tag}: wording (no em dash, "test", "TA")`);
      if (/^g3-/.test(slug)) { const J = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons', 'guide3', slug + '.json'), 'utf8')).slides.find(x => x.n === slide), T1 = t => String(t).replace(/[“”"\s]+/g, ' ').trim(); ok(J && T1(s.say).includes(T1(J.say)) && T1(s.ask).includes(T1(J.ask)), `${tag}: the lines come from lessons/guide3/${slug}.json (${s.say} | ${s.ask})`); }
      if (ap) {                                     // A+ (Tim, 15 Dec): Best tools, (More tools), Materials, one Teach it box
        const A = await pg.evaluate(() => { const gb = document.getElementById('guideBody'), top = gb.querySelector(':scope > .gbest-top'), c = gb.querySelector(':scope > .g3');
          return { best: !!top && !!top.querySelector('.gbb') && !!c && !!(top.compareDocumentPosition(c) & 4), pt: [...c.querySelectorAll('.tws-pt, .g3t-point')].some(e => e.getBoundingClientRect().height > 0),
            st: [...c.querySelectorAll('.tws-step, .g3stepsec')].some(e => e.getBoundingClientRect().height > 0), w: [...c.querySelectorAll('.tws-wl, .g3t-watch, .g3fix')].length > 0 || !!c.querySelector('.g3no') }; });
        ok(A.best, `${tag}: Best tools at the very top, then Teach it`);
        ok(await pg.evaluate(() => !document.querySelector('#guide .gbest-top .gbb') || ![...document.querySelectorAll('#guide .g3moretools')].some(e => e.getBoundingClientRect().height > 0)), `${tag}: one Best tools box, no second one`);   // Tim, 22 Dec
        ok(s.teach && !s.oldParts && !s.sw && !s.moreBtn, `${tag}: one Teach it box, always open, no switches (${s.sw})`);
        ok(A.pt && A.st && A.w, `${tag}: Teach it holds Point, Steps and Look for / Watch for`);
        ok(!s.pills, `${tag}: no support pills`);
        continue;
      }
      ok(s.bestVis && s.order, `${tag}: Best tools (its heading and switch) at the very top, then the three lines`);
      ok(s.supAfterCard && /ELL/.test(s.groups) && /Tier 2-3/.test(s.groups) && s.ell && s.tier, `${tag}: the Guide part under LOOK FOR: Your groups ELL and Tier 2-3, ELL access and Tier 2-3 access (${s.groups})`);
      ok(!s.pills && !s.supTab, `${tag}: no support pills and no Additional supports tab`);
      if (/^pk-/.test(slug)) ok(!s.np && s.npMore, `${tag}: No writing access is in More help by default (PK4)`);
      ok(s.parts && !s.moreBtn, `${tag}: the Guide part and More help are both open, with no More help button and no pin menu`);
      ok(JSON.stringify(s.upKeys) === '["ell","tier2"]' || JSON.stringify(s.upKeys) === '["ell","tier2","cv"]', `${tag}: by default the Guide part holds ELL access and Tier 2-3 access (PK4 to G2 also Concrete/visual) (${s.upKeys})`);
      const o = s;
      ok(o.pointVis && o.wholeVis && o.stepVis && !o.partVis, `${tag}: More help shows the whole note (Point, steps, Whole guide); the old boxes are hidden`);
      ok(!o.moreKeys.some(k => o.upKeys.includes(k)) && o.moreKeys.includes('point') && o.moreKeys.includes('watch'), `${tag}: each section is in one part only (${o.upKeys} | ${o.moreKeys})`);
      // More help holds all of the original Guide D wording of the slide, as the guide showed it (nothing changed)
      const all = await pg.evaluate(() => { const vis = e => e.getBoundingClientRect().height > 0, al = x => (x || '').toLowerCase().replace(/[^a-z0-9]/g, '');
        const th = document.querySelector('#guideBody .gthis'), host = th.querySelector('.gq.gpick') || th;
        const want = [...document.querySelectorAll('#guideBody .g3sec .tws-pt, #guideBody .g3sec .tws-say, #guideBody .g3sec .tws-st, #guideBody .g3sec .tws-step, #guideBody .g3sec .tws-wt, #guideBody .g3sec .tws-stu, #guideBody .g3sec .gsit, #guideBody .g3sec .gtools')].filter(e => !e.closest('.g3hid'));
        const left = [...document.querySelectorAll('#guideBody .gthis .tws-pt, #guideBody .gthis .tws-step, #guideBody .gthis .tws-wt, #guideBody .gthis .gsit')].length;
        return { n: want.length, left, hidden: want.filter(e => !vis(e)).map(e => e.className + ': ' + al(e.textContent).slice(0, 30)) }; });
      ok(all.n >= 5 && !all.hidden.length && !all.left, `${tag}: the two parts show all the original wording (Point, Say, Students say, Steps, Watch for, For the class, Tools, ELL, Tier 2-3) (${all.n} parts, hidden: ${all.hidden}, left in the old box: ${all.left})`);
      const dup = await pg.evaluate(() => { const best = [...document.querySelectorAll('#guide .gbest-top .gbb')].map(b => b.textContent.toLowerCase().replace(/[^a-z]/g, ''));
        return [...document.querySelectorAll('#guideBody .g3sec-tools .gtb')].filter(b => b.getBoundingClientRect().height > 0).map(b => b.textContent.toLowerCase().replace(/[^a-z]/g, '')).filter(t => best.includes(t)); });
      ok(!dup.length, `${tag}: Tools lists no tool that is in Best tools (${dup})`);
    }
    const [slug, slide] = CASES[0];
    if (!ap) {                                     // the switches, groups and More help are the classic player's only (A+: Teach it)
    // Always show: Point and Watch for move up with their switches; still up after a reload; back down from the Guide part
    await load(pg, base, slug, slide, ap);
    await pg.click('#guide .g3mh .g3sec-point .g3as'); await pg.waitForTimeout(200);
    await pg.click('#guide .g3mh .g3sec-watch .g3as'); await pg.waitForTimeout(200);
    let p = await pg.evaluate(STATE);
    ok(p.upKeys.includes('point') && p.upKeys.includes('watch') && !p.moreKeys.includes('point') && !p.moreKeys.includes('watch') && p.moreKeys.includes('steps'), `${L}: switched on, Point and Watch for move up into the Guide part (${p.upKeys} | ${p.moreKeys})`);
    ok(await pg.evaluate(() => [...document.querySelectorAll('#guide .g3up .g3sec-point .g3as, #guide .g3up .g3sec-watch .g3as')].every(b => b.getAttribute('aria-checked') === 'true' && /Always show/.test(b.textContent))), `${L}: their switches show (on) in the Guide part`);
    ok(await pg.evaluate(() => /Point/.test((document.querySelector('#guide .g3mh .g3c-teach .g3above') || {}).textContent || '') && /Watch for/.test((document.querySelector('#guide .g3mh .g3c-check .g3above') || {}).textContent || '')), `${L}: their groups say "In Guide above: ..."`);
    ok(await pg.evaluate(() => localStorage.getItem('awsajPlayer:guideShow:point') === 'on' && localStorage.getItem('awsajPlayer:guideShow:watch') === 'on'), `${L}: saved in awsajPlayer:guideShow:point / :watch`);
    await pg.reload(); await load(pg, base, slug, slide, ap);
    p = await pg.evaluate(STATE);
    ok(p.upKeys.includes('point') && p.upKeys.includes('watch') && p.moreKeys.includes('steps'), `${L}: still up after a reload (${p.upKeys})`);
    ok(await pg.evaluate(() => { const c = document.querySelector('#guide .g3'), pt = [...document.querySelectorAll('#guideBody .tws-pt')].find(x => x.getBoundingClientRect().height > 0);
      return !!(c && pt && (c.compareDocumentPosition(pt) & Node.DOCUMENT_POSITION_FOLLOWING)); }), `${L}: sections switched on sit under the lines`);
    await pg.click('#guide .g3up .g3sec-point .g3as'); await pg.waitForTimeout(200);
    p = await pg.evaluate(STATE);
    ok(!p.upKeys.includes('point') && p.moreKeys.includes('point') && await pg.evaluate(() => localStorage.getItem('awsajPlayer:guideShow:point') === 'off'), `${L}: switched off in the Guide part, Point goes back to More help (saved)`);
    ok(await pg.evaluate(() => document.activeElement && document.activeElement.matches('.g3as[data-sec="point"]')), `${L}: the switch keeps the keyboard focus after the move`);
    // the old settings move into the new ones, once (guidePins, npSwitch, cvGuide)
    await pg.evaluate(() => { Object.keys(localStorage).filter(k => /^awsajPlayer:guideShow/.test(k)).forEach(k => localStorage.removeItem(k));
      localStorage.setItem('awsajPlayer:guidePins', JSON.stringify(['students', 'steps'])); localStorage.setItem('awsajPlayer:npSwitch', 'on'); localStorage.setItem('awsajPlayer:cvGuide', 'off'); });
    await pg.reload(); await load(pg, base, slug, slide, ap);
    const mg = await pg.evaluate(() => ({ st: localStorage.getItem('awsajPlayer:guideShow:students'), sp: localStorage.getItem('awsajPlayer:guideShow:steps'), np: localStorage.getItem('awsajPlayer:guideShow:np'), cv: localStorage.getItem('awsajPlayer:guideShow:cv'),
      old: ['awsajPlayer:guidePins', 'awsajPlayer:npSwitch', 'awsajPlayer:cvGuide'].filter(k => localStorage.getItem(k) != null) }));
    p = await pg.evaluate(STATE);
    ok(mg.st === 'on' && mg.sp === 'on' && mg.np === 'on' && mg.cv === 'off' && !mg.old.length, `${L}: the old settings are moved into the new ones (${JSON.stringify(mg)})`);
    ok(p.upKeys.includes('students') && p.upKeys.includes('steps') && p.upKeys.includes('np') && !p.upKeys.includes('cv'), `${L}: and the Guide part follows them (${p.upKeys})`);
    await pg.evaluate(() => Object.keys(localStorage).filter(k => /^awsajPlayer:guideShow:/.test(k)).forEach(k => localStorage.removeItem(k)));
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
    // No writing access: in More help by default; Settings moves it up; its switch moves it back
    ok(!(await pg.evaluate(STATE)).np, `${L}: No writing access is not in the Guide part by default (in More help)`);
    if (ap) { await pg.click('#apSetB'); await pg.waitForTimeout(300); }
    else { await pg.click('#dockCfg'); await pg.waitForTimeout(300); }
    const set = ap ? '#apSet [data-g3np]' : '#dockMenu [data-g3np]';
    ok(await pg.evaluate(shown(set)), `${L}: Settings has an "Always show" row for No writing access`);
    ok(await pg.evaluate(ap => document.querySelectorAll(ap ? '#apSet [data-g3sec]' : '#dockMenu [data-g3sec]').length, ap) === (ap ? 13 : 12), `${L}: Settings has one "Always show" row per section (A+ 13; classic 12, its Best tools always show)`);
    await pg.click(set); await pg.waitForTimeout(250);
    if (ap) await pg.click('#apSet [data-x]').catch(() => { }); else await pg.mouse.click(400, 400);
    await pg.waitForTimeout(200);
    ok((await pg.evaluate(STATE)).np && await pg.evaluate(() => localStorage.getItem('awsajPlayer:guideShow:np')) === 'on', `${L}: Settings moves it up into the Guide part (saved)`);
    await pg.reload(); await load(pg, base, slug, slide, ap);
    ok((await pg.evaluate(STATE)).np, `${L}: still on after a reload`);
    await pg.click('#guide .g3up .g3sec-np .g3as'); await pg.waitForTimeout(250);
    g = await pg.evaluate(STATE);
    ok(!g.np && g.npMore, `${L}: its switch off: it goes back to More help`);
    ok(await pg.evaluate(() => localStorage.getItem('awsajPlayer:guideShow:np')) === 'off', `${L}: switch off is saved`);
    if (ap) { await pg.click('#apSetB'); await pg.waitForTimeout(300); }
    ok(await pg.evaluate(ap => { const b = document.querySelector(ap ? '#apSet [data-g3np]' : '#dockMenu [data-g3np]'); return b && (b.type === 'checkbox' ? !b.checked : b.getAttribute('aria-checked') === 'false'); }, ap), `${L}: Settings follows the switch`);
    if (ap) { await pg.click('#apSet [data-x]').catch(() => { }); await pg.waitForTimeout(200); }
    } else await load(pg, base, slug, slide, ap);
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
    ok(ap ? c.teach : !c.upKeys.includes('steps') && c.parts, `${L}: the parts stay as set after the pick (${c.upKeys})`);
    ok(!pg.errs.length, `${L}: no console errors ${pg.errs.slice(0, 2)}`);
  } catch (e) { ok(false, `${L}: crashed ${String(e.message).split('\n')[0]}`); }
  finally { await ctx.close(); }
}

// re-audit 23 Dec (S09 A "Show it once per lesson"): the lesson's "For the class" line (LESSON.studentIntro) shows once, on the
// first slide where it appears (the lesson box on the title slide), not again in This problem on that slide or on the Learn slide
async function introOnce(b, base) {
  for (const slug of ['g3-find-the-rule-in-an-input-output-table', 'k-count-in-5s']) {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const pg = await ctx.newPage(); await pg.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } }); await pg.route(/workers\.dev/, r => r.abort());
    try {
      await pg.goto(`${base}/lessons/${slug}/index.html?layout=aplus&bar=simple#slides`); await pg.waitForTimeout(4000);
      const count = () => pg.evaluate(() => { const si = (window.LESSON.studentIntro || '').trim().slice(0, 40), g = document.querySelector('#guide');
        return [...g.querySelectorAll('*')].filter(e => e.offsetParent && (e.textContent || '').includes(si) && ![...e.children].some(c => (c.textContent || '').includes(si))).length; });
      const n = await pg.evaluate(() => window.AwsajPlayer.slides.length), seen = [];
      for (let i = 0; i < n; i++) { await pg.evaluate(i => window.AwsajPlayer.nav.go(i), i); await pg.waitForTimeout(350); const c = await count(); if (c) seen.push(i + ':' + c); }
      ok(seen.length === 1 && seen[0] === '0:1', `${slug}: For the class line once per lesson (slide:copies ${seen.join(' ')})`);
      await pg.evaluate(() => window.AwsajPlayer.nav.go(0)); await pg.waitForTimeout(400);
      ok(!(await pg.evaluate(() => [...document.querySelectorAll('#guide .gthis')].some(e => e.offsetParent && !(e.textContent || '').replace(/This problem/, '').trim()))), `${slug}: no empty This problem block on the title slide`);
    } catch (e) { ok(false, `${slug}: intro once crashed ${String(e.message).split('\n')[0]}`); }
    finally { await ctx.close(); }
  }
}

(async () => {
  const S = await serve(), b = await chromium.launch();
  await run(b, S.base, false);
  await run(b, S.base, true);
  await introOnce(b, S.base);
  await b.close(); S.close();
  console.log(`simplify_guide: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
