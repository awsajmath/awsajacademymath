// Guide, option C (Tim, 4 Dec; handoff/SPED_ELL_DECISIONS.md "Simplify" 2 and "Supports in the Guide"; lessons/player/guide3.js):
// the best tool buttons at the very top, then SAY / ASK / LOOK FOR, then Supports (the No writing access switch, "Your groups"
// and one line per group), then "More help" holding ALL the original Guide D wording of the slide, unchanged. No support
// pills and no "Additional supports" tab. Every part can be pinned to show while More help is folded. Print still prints
// every section of every note.
//   node lessons/_kit/handoff/team/tests/guide_tabs_test.js [PORT] [--shots DIR] [slug ...]
// Serves the repo root itself when no PORT is given.
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const argv = process.argv.slice(2), si = argv.indexOf('--shots');
const SHOTS = si >= 0 ? argv.splice(si, 2)[1] : path.join(ROOT, 'lessons/_kit/handoff/team/qa/guide_tabs');
const PORT = /^\d+$/.test(argv[0] || '') ? +argv.shift() : 0;
const SLUGS = argv.length ? argv : ['pk-1-more', 'k-part-whole-model', 'g1-add-across-a-10', 'g2-add-1s-across-a-10', 'g3-fractions-on-a-number-line',
  'g4-3d-shapes', 'g5-multiply-fractions-by-fractions', 'g5-1-step-function-machines'];
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.pdf': 'application/pdf', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2' };
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const SUPPORT_H = /^(ell|tier 2|sped|if stuck|no.?pencil|no writing)/i;

// in the page: the original note of the slide (or of box `pick`), as sections { h, where, snip }
const SECTIONS = `(i, pick) => {
  const raw = (window.LESSON.guideSlides || [])[i] || '', box = document.createElement('div'); box.innerHTML = raw;
  let host = box; const qs = box.querySelectorAll('.gq'); if (qs.length && pick != null) host = qs[pick] || box;
  const al = s => (s || '').toLowerCase().replace(/[^a-z0-9]/g, '');
  const out = []; let cur = null;
  [...host.children].forEach(n => {
    if (n.tagName === 'H4') { cur = { h: n.textContent.trim(), t: '' }; out.push(cur); return; }
    if (n.matches('.gsupport')) { cur = null; let c = null;
      [...n.children].forEach(m => { if (m.tagName === 'H5') { c = { h: 'card: ' + m.textContent.trim(), t: '' }; out.push(c); } else if (c && !m.matches('.gstool, .gtools')) c.t += ' ' + m.textContent; }); return; }
    if (n.matches('.gnopencil')) { out.push({ h: 'No-pencil way', t: n.textContent }); cur = null; return; }
    if (cur && !n.matches('.gtools, .gbest, .gqh')) cur.t += ' ' + n.textContent;
  });
  return out.map(s => ({ h: s.h, snip: al(s.t.split(/Response:/i)[0]).replace(/^1(?=[a-z])/, '').slice(0, 24) })).filter(s => s.snip.length >= 4);
}`;

async function serve() {
  if (PORT) return { base: `http://localhost:${PORT}`, close: () => { } };
  const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0].split('#')[0]));
    fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });
  await new Promise(res => srv.listen(0, res));
  return { base: `http://localhost:${srv.address().port}`, close: () => srv.close() };
}
async function open(b, base, slug, ap, vp, theme) {
  const ctx = await b.newContext({ viewport: vp });
  await ctx.addInitScript(([ap, theme]) => { try { localStorage.setItem('awsajPlayer:layout', ap ? 'aplus' : 'classic');
    if (theme) localStorage.setItem('awsajPlayer:aplus:theme', JSON.stringify(theme)); } catch (e) { } }, [ap, theme]);
  const pg = await ctx.newPage(); pg.errs = [];
  pg.on('pageerror', e => pg.errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) pg.errs.push(m.text()); });
  await pg.goto(`${base}/lessons/${slug}/index.html#slide=1`); await pg.waitForTimeout(1200);
  if (ap) await pg.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready, null, { timeout: 8000 }).catch(() => { });
  await pg.evaluate(() => { if (!document.getElementById('guide').classList.contains('open')) window.AwsajPlayer.guide(true); });
  // the guide shows SAY, ASK, LOOK FOR first and folds the rest under More help (guide3.js): open it to check the whole note
  await pg.waitForFunction(() => window.AwsajGuide3, null, { timeout: 5000 }).catch(() => { });
  await pg.evaluate(() => { if (window.AwsajGuide3) window.AwsajGuide3.more(true); });
  await pg.waitForTimeout(300);
  return { ctx, pg };
}
const goto = async (pg, i, pick) => { await pg.evaluate(([i, p]) => window.AwsajPlayer.nav.go(i, p), [i, pick == null ? -1 : pick]); await pg.waitForTimeout(450); };
const opened = pg => pg.evaluate(() => document.querySelectorAll('.panel, .ap-tool, #manip > *').length);

// the guide in option C: what is on view, and all of the slide's text in the guide (More help open)
const G3 = `() => {
  const al = s => (s || '').toLowerCase().replace(/[^a-z0-9]/g, '');
  const gb = document.getElementById('guideBody'), vis = e => !!e && e.getClientRects().length > 0 && getComputedStyle(e).display !== 'none' && getComputedStyle(e).visibility !== 'hidden';
  const card = gb.querySelector(':scope > .g3'), sup = gb.querySelector(':scope > .g3sup'), more = gb.querySelector(':scope > .g3more, .g3more');
  const top = document.querySelector('#guide .gbest-top');
  const kids = [...gb.children].filter(vis).map(e => e.className.split(' ')[0]);
  const th = gb.querySelector('.gthis'), host = th && (th.querySelector('.gq.gpick') || (th.querySelectorAll('.gq').length > 1 ? null : (th.querySelector('.gq') || th)));
  const vtext = gb.innerText;                     // innerText: only what is on view (display:none parts are left out)
  const tab = [...document.querySelectorAll('.ap-tab')].find(t => /Additional/.test(t.textContent));
  return { card: !!card && vis(card), say: !!(card && card.querySelector('.g3-say')), ask: !!(card && card.querySelector('.g3-ask')), look: !!(card && card.querySelector('.g3-look')),
    sup: !!sup && vis(sup), grp: sup ? (sup.querySelector('.g3grp') || {}).textContent || '' : '', ell: !!(sup && sup.querySelector('.g3gl-ell')) || !!document.querySelector('#guide .g3-ss'),  /* D0-2: the ELL line is the Class echo card when the strip is off */ tier: !!(sup && sup.querySelector('.g3gl-tier23')),
    np: !!(sup && sup.querySelector('.g3sw[aria-checked="true"]')), moreShown: vis(more), moreText: more ? more.textContent : '',
    topFirst: !top || !vis(top) || (card && (top.compareDocumentPosition(card) & 4) !== 0),
    cardBeforeSup: !sup || (card && (card.compareDocumentPosition(sup) & 4) !== 0),
    pills: [...document.querySelectorAll('#guideBody .gss-c, #guideBody .gsupstrip')].filter(vis).length, supTab: !!(tab && vis(tab)),
    hostShown: vis(host), all: al((host || gb).textContent) + al(gb.textContent), vis: al(vtext), kids };
}`;

async function lesson(b, base, slug, ap, vp, shot) {
  const tag = `${slug} ${ap ? 'A+' : 'classic'} ${vp.width}`;
  const { ctx, pg } = await open(b, base, slug, ap, vp, shot && shot.theme);
  try {
    const n = await pg.evaluate(() => (window.LESSON.guideSlides || []).length);
    // a slide whose note (one problem or box 1) has an ELL / Tier 2 part
    const cand = await pg.evaluate(() => (window.LESSON.guideSlides || []).map((h, i) => [i, h || '']).filter(([i, h]) => /<h4>/.test(h) && /<h4>\s*(ELL|Tier 2|SPED)/i.test(h)).map(([i, h]) => [i, /class="gq"/.test(h)]));
    ok(cand.length > 0, `${tag}: a slide with ELL / Tier 2 notes (${n} slides)`);
    if (!cand.length) return;
    const one = cand.find(c => !c[1]) || cand[0], multi = cand.find(c => c[1]);
    await pg.evaluate(() => { window.AwsajGuide3.setPins([]); window.AwsajGuide3.setGroups([]); window.AwsajGuide3.more(false); });
    await goto(pg, one[0], one[1] ? 0 : null);
    if (ap) ok(await pg.evaluate(() => window.AwsajAplus.state().active === 'guide'), `${tag}: the Guide tab is the default`);
    let A = await pg.evaluate(`(${G3})()`);
    // top to bottom: best tools, SAY / ASK / LOOK FOR, Supports, More help (folded)
    ok(A.card && A.say && A.ask && A.look, `${tag}: SAY, ASK and LOOK FOR are on view (${A.say}/${A.ask}/${A.look})`);
    ok(A.topFirst, `${tag}: the best tool buttons are above the three lines`);
    ok(A.sup && A.cardBeforeSup, `${tag}: Supports under the three lines`);
    ok(/Your groups/.test(A.grp) && A.ell && A.tier, `${tag}: "Your groups" with an ELL line and a Tier 2-3 line (${A.grp.trim()})`);
    ok(!A.np, `${tag}: No writing access is under More help by default (Tim, 5 Dec)`);
    if (/^(pk|k|g1|g2)-/.test(slug)) ok(/No writing access/.test(A.moreText), `${tag}: More help lists No writing access (${A.moreText.trim().slice(0, 60)})`);
    ok(A.moreShown && /More help/.test(A.moreText), `${tag}: "More help" (${A.moreText.trim().slice(0, 40)})`);
    ok(!A.hostShown, `${tag}: the rest of the note is folded under More help`);
    ok(A.pills === 0, `${tag}: no support pills (${A.pills})`);
    if (ap) ok(!A.supTab, `${tag}: no "Additional supports" tab`);
    if (shot) await pg.screenshot({ path: path.join(SHOTS, `${ap ? 'aplus_' + shot.theme : 'classic_light'}_${vp.width}_guide.png`) });
    // More help holds ALL the original wording of the slide, unchanged
    await pg.evaluate(() => window.AwsajGuide3.more(true)); await pg.waitForTimeout(300);
    A = await pg.evaluate(`(${G3})()`);
    const pick = await pg.evaluate(() => { const th = document.querySelector('#guideBody .gthis'), q = th && [...th.querySelectorAll('.gq')]; const p = q && q.findIndex(x => x.classList.contains('gpick')); return p >= 0 ? p : null; });
    const secs = await pg.evaluate(`(${SECTIONS})(${one[0]}, ${pick})`);
    ok(secs.length >= 4, `${tag}: the note has sections (${secs.length})`);
    const lost = secs.filter(s => !A.vis.includes(s.snip));
    ok(!lost.length, `${tag}: More help shows every part of the note (missing: ${lost.map(s => s.h).join(', ')})`);
    ok(A.hostShown, `${tag}: More help open -> the note is on view`);
    if (shot) await pg.screenshot({ path: path.join(SHOTS, `${ap ? 'aplus_' + shot.theme : 'classic_light'}_${vp.width}_more.png`) });
    // pins: Point and Steps show while More help is folded; remembered
    await pg.evaluate(() => { window.AwsajGuide3.setPins(['point', 'steps']); window.AwsajGuide3.more(false); }); await pg.waitForTimeout(300);
    const pinned = await pg.evaluate(() => { const vis = e => e.getClientRects().length > 0 && getComputedStyle(e).display !== 'none';
      const host = document.querySelector('#guideBody .gthis');
      const pt = [...(host || document).querySelectorAll('.tws-pt, .gblk.k-pt')].some(vis), st = [...(host || document).querySelectorAll('.tws-step, .tws-do, .gblk.k-do')].some(vis);
      const ell = [...(host || document).querySelectorAll('.gblk.k-acc, .tws-acc')].some(vis);
      return { pt, st, ell, has: { pt: !!(host && host.querySelector('.tws-pt, .gblk.k-pt')), st: !!(host && host.querySelector('.tws-step, .tws-do, .gblk.k-do')) }, saved: localStorage.getItem('awsajPlayer:guidePins') }; });
    if (pinned.has.pt) ok(pinned.pt, `${tag}: a pinned Point shows with More help folded`);
    if (pinned.has.st) ok(pinned.st, `${tag}: pinned Steps show with More help folded`);
    ok(/point/.test(pinned.saved || '') && /steps/.test(pinned.saved || ''), `${tag}: pins remembered (${pinned.saved})`);
    if (shot) await pg.screenshot({ path: path.join(SHOTS, `${ap ? 'aplus_' + shot.theme : 'classic_light'}_${vp.width}_pinned.png`) });
    await pg.evaluate(() => window.AwsajGuide3.setPins([]));
    // groups: ELL only -> only the ELL line
    await pg.evaluate(() => window.AwsajGuide3.setGroups(['ell'])); await pg.waitForTimeout(250);
    A = await pg.evaluate(`(${G3})()`);
    ok(A.ell && !A.tier && /ELL/.test(A.grp), `${tag}: groups ELL only -> only the ELL line`);
    await pg.evaluate(() => window.AwsajGuide3.setGroups([]));
    // a best tool opens from the top row
    const bsel = '.gbest-top .gbb:not(.planned)';
    if (await pg.locator(bsel).count()) { const b0 = await opened(pg); await pg.locator(bsel).first().click(); await pg.waitForTimeout(500);
      ok(await opened(pg) > b0, `${tag}: a best tool opens from the top row`);
      await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => p.remove())); }
    // several problems: the box name follows the picked problem
    if (multi) {
      await goto(pg, multi[0], 0); const l0 = await pg.evaluate(() => (document.querySelector('#guideBody .g3 .g3lab') || {}).textContent || '');
      await goto(pg, multi[0], 1); const l1 = await pg.evaluate(() => (document.querySelector('#guideBody .g3 .g3lab') || {}).textContent || '');
      ok(l0 && l1 && l0 !== l1, `${tag}: the three lines name the picked box (${l0} -> ${l1})`);
      await goto(pg, one[0], one[1] ? 0 : null);
    }
    // print: every section of the note, in full
    const doc = await pg.evaluate(() => window.AwsajNav.teacherDoc('lesson', 'cards'));
    const pal = doc.replace(/<[^>]+>/g, ' ').replace(/&[a-z]+;|&#\d+;/g, ' ').toLowerCase().replace(/[^a-z0-9]/g, '');
    const missing = secs.filter(s => !pal.includes(s.snip)).map(s => s.h);
    ok(!missing.length, `${tag}: print has every section (missing ${missing})`);
    ok(!/gsupstrip|gsplit|gss-c/.test(doc), `${tag}: print is not grouped (no strip / section)`);
    ok(!pg.errs.length, `${tag}: no console errors ${pg.errs.slice(0, 2)}`);
  } catch (e) { ok(false, `${tag}: crashed ${String(e.message).split('\n')[0]}`); }
  finally { await ctx.close(); }
}

(async () => {
  fs.mkdirSync(SHOTS, { recursive: true });
  const S = await serve(), b = await chromium.launch();
  for (const slug of SLUGS) {
    const shot = slug === 'g3-fractions-on-a-number-line';
    for (const w of [1160, 1366, 1920]) await lesson(b, S.base, slug, true, { width: w, height: w === 1920 ? 1080 : 768 }, shot && w === 1366 ? { theme: 'light' } : null);
    await lesson(b, S.base, slug, false, { width: 1366, height: 768 }, shot ? { theme: 'light' } : null);
    if (shot) await lesson(b, S.base, slug, true, { width: 1366, height: 768 }, { theme: 'dark' });
    console.log(`${slug}: done (${passes} pass, ${fails} fail so far)`);
  }
  await b.close(); S.close();
  console.log(`guide_tabs: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
