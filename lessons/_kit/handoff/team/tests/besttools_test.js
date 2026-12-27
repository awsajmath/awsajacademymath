// Best tools + support-card tools in the player (handoff/team/BESTTOOLS.md). Serves the repo itself (no server needed).
//   node lessons/_kit/handoff/team/tests/besttools_test.js [--shots DIR] [pilot-slug ...] [-- other-slug ...]
// Pilots (lessons with _gd(best=...) and support concrete/visual tools): the "★ Best tools" row is first in the guide for
// the current problem, 2-3 buttons in rank order open the right tool pre-loaded, planned chips show "coming soon" with a
// popover and a feedback hook, warm-up boxes get their own rows (the picked one pinned on top), the support card has a
// concrete and a visual tool row, top/bottom guide positions keep one guide with the row, the teacher-wording print lists
// "Best tools:" as text, no console errors. Other lessons (no best): guide, old Tools row and its buttons still work, and
// the top row falls back to "Tools". Run at 1920x1080 and 1366x768.
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const argv = process.argv.slice(2), si = argv.indexOf('--shots'), SHOTS = si >= 0 ? argv.splice(si, 2)[1] : null;
const dd = argv.indexOf('--');
const PILOTS = (dd >= 0 ? argv.slice(0, dd) : argv).length ? (dd >= 0 ? argv.slice(0, dd) : argv) : ['k-part-whole-model', 'g3-fractions-on-a-number-line', 'g5-multiply-fractions-by-fractions'];
const OTHERS = dd >= 0 ? argv.slice(dd + 1) : ['g1-add-equal-groups', 'g1-non-unit-fractions', 'g2-understand-the-denominators-of-unit-fractions', 'g3-efficient-subtraction', 'g5-scale-drawing',
  'g1-measure-in-litres', 'g1-recognise-equal-groups', 'g1-count-money-pounds-and-pence']; // enrichment lessons: no best tools by design;
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.pdf': 'application/pdf', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf' };
let fails = 0, passes = 0;
// The A+ layout is on, as teachers have it (APLUS=0: the classic layout) (lessons/_kit/handoff/team/APLUS.md): the support card lives in the 🧩 Support tab (#apSupport)
// instead of a closed card at the end of the guide; the rest of the guide (best row, boxes, Expand all) is the same.
const AP = process.env.APLUS !== '0', VIEW = AP ? '' : '?layout=classic&bar=full';
const SUP = AP ? '#apSupport .ap-sup' : '#guideBody details.gsupport';
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };

async function slideWith(pg, pred) {   // first slide index whose guide note matches pred(html) (string test in the page)
  return pg.evaluate(p => { const f = new Function('h', 'return ' + p); return (window.LESSON.guideSlides || []).findIndex(h => f(h || '')); }, pred);
}
async function go(pg, base, slug, i) {
  await pg.goto('about:blank'); await pg.goto(`${base}/lessons/${slug}/index.html${VIEW}#slide=${i + 1}`); await pg.waitForTimeout(700);
  await pg.evaluate(() => { if (!document.getElementById('guide').classList.contains('open')) window.AwsajPlayer.guide(true); });
  await pg.waitForTimeout(250);
}
const opened = pg => pg.evaluate(() => ({ panels: [...document.querySelectorAll('.panel')].map(p => p.dataset.tool || p.id), pieces: document.querySelectorAll('#manip > *').length }));

async function pilot(pg, base, slug, vp) {
  try { await pilot0(pg, base, slug, vp); } catch (e) { ok(false, `${slug} ${vp}: crashed ${String(e.message).split('\n')[0]}`); }
}
async function pilot0(pg, base, slug, vp) {
  const errs = []; pg.removeAllListeners('pageerror'); pg.removeAllListeners('console');
  pg.on('pageerror', e => errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) errs.push(m.text()); });
  await go(pg, base, slug, 0);
  // 1. a one-problem slide (I Do 1) with a best row: pinned first in the guide
  const i1 = await slideWith(pg, `h.includes('class="gbest"') && !h.includes('class="gq"')`);
  ok(i1 >= 0, `${slug}: a one-problem slide with best tools`);
  await go(pg, base, slug, i1);
  let r = await pg.evaluate(() => { const gb = document.getElementById('guideBody'), t = gb.firstElementChild;
    return { top: t && t.classList.contains('gbest-top'), head: t && t.querySelector('.gbh2') ? t.querySelector('.gbh2').textContent : [...gb.children].map(c => c.className).join(','), n: t ? t.querySelectorAll('.gbb').length : 0,
      nums: t ? [...t.querySelectorAll('.gbn')].map(x => x.textContent).join('') : '', keys: t ? [...t.querySelectorAll('.gbb')].map(b => b.dataset.k) : [],
      planned: t ? t.querySelectorAll('.gbb.planned').length : 0, h: t ? t.getBoundingClientRect().height : 0,
      btnH: t && t.querySelector('.gbb') ? t.querySelector('.gbb').getBoundingClientRect().height : 0,
      want: JSON.parse((t && t.dataset.best) || '[]').map(c => c.k), oldTools: gb.querySelectorAll('.gtools .gtb').length,
      rows: gb.querySelectorAll('.gbest').length, guides: [...document.querySelectorAll('#guide')].filter(g => { const b = g.getBoundingClientRect(); return getComputedStyle(g).display !== 'none' && b.width > 50 && b.height > 50; }).length }; });
  ok(r.top, `${slug} ${vp}: best row is the first thing in the guide`);
  ok(/Best tools/.test(r.head || ''), `${slug}: heading "★ Best tools" (${r.head})`);
  ok(r.n >= 2 && r.n <= 3, `${slug}: 2-3 buttons (${r.n})`);
  ok(r.nums === '123'.slice(0, r.n), `${slug}: buttons numbered in rank order (${r.nums})`);
  ok(JSON.stringify(r.keys) === JSON.stringify(r.want.slice(0, 3)), `${slug}: buttons in the def's rank order ${r.keys} vs ${r.want}`);
  ok(r.btnH >= 56, `${slug}: touch target >= 56 px (${r.btnH})`);
  ok(r.oldTools >= 1, `${slug}: the old Tools row is still there`);
  ok(r.rows === 1, `${slug}: one best row on a one-problem slide (${r.rows})`);
  ok(r.guides === 1, `${slug}: exactly one guide`);
  // 2. click the first built tool: it opens (a panel with its key, or pieces on the slide)
  const bi = await pg.evaluate(() => [...document.querySelectorAll('#guideBody > .gbest-top .gbb')].findIndex(b => !b.classList.contains('planned')));
  ok(bi >= 0, `${slug}: a built tool in the best row`);
  if (bi >= 0) {
    const k = r.keys[bi], before = await opened(pg);
    await pg.locator('#guideBody > .gbest-top .gbb').nth(bi).click(); await pg.waitForTimeout(400);
    const after = await opened(pg);
    ok(after.panels.includes(k) || after.pieces > before.pieces || after.panels.length > before.panels.length, `${slug}: ${k} opened (${JSON.stringify(after)})`);
    const cfg = await pg.evaluate(i => JSON.parse(document.querySelector('#guideBody > .gbest-top').dataset.best)[i], bi);
    const ctx = await pg.evaluate(k => { const p = [...document.querySelectorAll('.panel')].find(p => p.dataset.tool === k); return p && p._tool ? p._tool.cfg : null; }, k);
    if (ctx) ok(JSON.stringify(ctx) === JSON.stringify(cfg), `${slug}: ${k} opened with this problem's values`);
    if (SHOTS) await pg.screenshot({ path: path.join(SHOTS, `${slug}_${vp}_best.png`) });
    await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => p.remove()));
  }
  // 3. planned chip: greyed "coming soon", popover with the purpose, feedback hook
  // a slide whose planned tool is still planned (a key the player does not register yet: built tools leave the "coming soon" chips)
  const pi = await slideWith(pg, `h.includes('data-meta') && !h.includes('class="gq"') && [...h.matchAll(/data-meta=[^>]*?&quot;([a-z0-9]+)&quot;: \\{&quot;name/g)].some(m => !window.AwsajPlayer.TOOLS[m[1]])`);
  // once every planned tool a lesson names has been built, it has no "coming soon" chip left to test
  const anyPlanned = await pg.evaluate(() => (window.LESSON.guideSlides || []).some(h => (h || '').includes('data-meta') && !(h || '').includes('class="gq"') && [...(h || '').matchAll(/data-meta=[^>]*?&quot;([a-z0-9]+)&quot;: \{&quot;name/g)].some(m => !window.AwsajPlayer.TOOLS[m[1]])));
  ok(pi >= 0 || !anyPlanned, `${slug}: a slide with a planned tool${anyPlanned ? '' : ' (none left: all built)'}`);
  if (pi >= 0) {
    await go(pg, base, slug, pi);
    await pg.evaluate(() => { if (!document.querySelector('#guideBody > .gbest-top .gbb.planned')) document.querySelectorAll('#guideBody details.gsupport').forEach(d => d.open = true); });
    if (AP && !(await pg.locator('#guideBody .gbb.planned').filter({ visible: true }).count())) { await pg.evaluate(() => window.AwsajAplus.activate('support')); await pg.waitForTimeout(300); }
    const chip = AP ? pg.locator('#guideBody .gbb.planned, #apSupport .gbb.planned').filter({ visible: true }).first() : pg.locator('#guideBody .gbb.planned').first();
    ok(await chip.count() === 1, `${slug}: a planned chip (best row or support card)`);
    if (await chip.count()) {
      const t = await chip.evaluate(b => ({ s: (b.querySelector('.gbs') || {}).textContent, title: b.title, bg: getComputedStyle(b).backgroundColor }));
      ok(t.s === 'coming soon' && /Coming soon: /.test(t.title), `${slug}: chip says coming soon, tooltip has the purpose`);
      await chip.click(); await pg.waitForTimeout(200);
      const pop = await pg.evaluate(() => { const p = document.querySelector('#guideBody .gbpop, #apSupport .gbpop'); return p ? p.textContent : ''; });
      ok(/coming soon/.test(pop) && pop.length > 40, `${slug}: popover with the tool's purpose`);
      await pg.locator('#guideBody .gbpop .gbfb, #apSupport .gbpop .gbfb').filter({ visible: true }).first().click(); await pg.waitForTimeout(250);
      const fb = await pg.evaluate(() => ({ open: document.getElementById('fbm').classList.contains('open'), tool: document.getElementById('fbOnTool').textContent,
        tag: [...document.querySelectorAll('#fbTags button.on')].map(b => b.dataset.t) }));
      ok(fb.open && /planned, not built yet/.test(fb.tool) && (fb.tag.includes('Need a feature') || fb.tag.includes('Tool problem')), `${slug}: 💬 opens feedback on the planned tool (${fb.tool})`);
      if (SHOTS) await pg.screenshot({ path: path.join(SHOTS, `${slug}_${vp}_planned.png`) });
      await pg.evaluate(() => document.getElementById('fbm').classList.remove('open'));
    }
  }
  // 4. support card: a concrete and a visual tool row, buttons open tools
  await go(pg, base, slug, i1);
  if (AP) { await pg.evaluate(() => window.AwsajAplus.activate('support')); await pg.waitForTimeout(300); }
  r = await pg.evaluate(S => { const d = document.querySelector(S); if (!d) return null; d.open = true; const sp = d.closest('.gsplit'); if (sp) sp.open = true;   // classic: the card is in the folded Additional supports section
    return { roles: [...d.querySelectorAll('.gstool')].map(g => g.dataset.role + ':' + g.querySelectorAll('.gbb').length + ':' + g.querySelector('.gbh2').textContent) }; }, SUP);
  ok(r && r.roles.some(x => /^concrete:[12]:/.test(x)) && r.roles.some(x => /^visual:[12]:/.test(x)), `${slug}: support card has concrete + visual tool rows (${r && r.roles})`);
  const sb = pg.locator(SUP + ' .gstool .gbb:not(.planned)').first();
  if (await sb.count()) { await pg.evaluate(() => { document.getElementById('manip').innerHTML = ''; }); const before = await opened(pg); await sb.click(); await pg.waitForTimeout(400); const after = await opened(pg);
    ok(after.panels.length > before.panels.length || after.pieces > before.pieces, `${slug}: support tool opens`);
    if (SHOTS) await pg.screenshot({ path: path.join(SHOTS, `${slug}_${vp}_support.png`) });
    await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => p.remove())); }
  if (AP) { await pg.evaluate(() => window.AwsajAplus.activate('guide')); await pg.waitForTimeout(200); }
  // 5. warm-up slide (4 boxes): each box its own row; the picked box pinned on top with its label
  const wi = await slideWith(pg, `(h.match(/class="gbest"/g) || []).length >= 2 && h.includes('Warm-up 1')`);
  ok(wi >= 0, `${slug}: warm-up slide with a best row per box`);
  if (wi >= 0) {
    await go(pg, base, slug, wi);
    r = await pg.evaluate(() => ({ inline: document.querySelectorAll('#guideBody .gq .gbest').length, top: !!document.querySelector('#guideBody > .gbest-top') }));
    ok(r.inline >= 2, `${slug}: inline rows in the warm-up boxes (${r.inline})`);
    await pg.keyboard.press('ArrowRight'); await pg.waitForTimeout(300);
    r = await pg.evaluate(() => { const t = document.querySelector('#guideBody > .gbest-top'); const pk = document.querySelector('#guideBody .gq.gpick');
      return { top: !!t, head: t ? t.querySelector('.gbh2').textContent : '', pick: pk ? ((pk.querySelector('.gqh') || {}).textContent || '').replace('💬', '').trim() : '' }; });   // the heading's 💬 button is not part of the label
    ok(!r.pick || (r.top && r.head.includes(r.pick)), `${slug}: the picked box's row on top (${r.head} / ${r.pick})`);
  }
  // 6. guide at the top and at the bottom: still one guide, the row still first
  for (const pos of ['top', 'bottom']) {
    await go(pg, base, slug, i1);
    await pg.evaluate(p => window.AwsajPlayer.setGuidePos(p), pos); await pg.waitForTimeout(300);
    r = await pg.evaluate(() => { const gb = document.getElementById('guideBody'), t = document.querySelector('#guide > .gbest-top, #guideBody > .gbest-top'), b = t && t.getBoundingClientRect();
      return { first: !!t && (t.parentElement === gb ? gb.firstElementChild === t : t.nextElementSibling === gb), whole: !!t && t.querySelectorAll('.gbb').length >= 2 && [...t.querySelectorAll('.gbb')].every(x => { const r = x.getBoundingClientRect(); return r.bottom <= b.bottom + 1 && r.top >= b.top - 1; }), vis: !!b && b.top >= 0 && b.bottom <= innerHeight + 1 && b.height > 30, guides: [...document.querySelectorAll('#guide')].filter(g => { const b = g.getBoundingClientRect(); return getComputedStyle(g).display !== 'none' && b.width > 50 && b.height > 50; }).length }; });
    ok(r.first && r.whole && r.vis && r.guides === 1, `${slug} ${vp}: guide ${pos}: one guide, best row first, whole and on screen (${JSON.stringify(r)})`);
    if (SHOTS) await pg.screenshot({ path: path.join(SHOTS, `${slug}_${vp}_guide-${pos}.png`) });
  }
  await pg.evaluate(() => window.AwsajPlayer.setGuidePos('side'));
  // 7. Expand all still works
  await go(pg, base, slug, i1);
  const ea = pg.locator('#guideBody .tws-all');
  if (await ea.count()) { await ea.click(); await pg.waitForTimeout(150);
    ok(await pg.evaluate(() => [...document.querySelectorAll('#guideBody .tws-pan')].every(p => !p.hidden)), `${slug}: Expand all opens the chips`);
    await ea.click(); }
  // 8. teacher wording print: best tools listed as text, support tools named
  const doc = await pg.evaluate(() => window.AwsajNav && window.AwsajNav.teacherDoc ? window.AwsajNav.teacherDoc('lesson', 'cards') : '');
  ok(/Best tools:<\/b> 1\. /.test(doc), `${slug}: print lists "Best tools: 1. ..."`);
  ok(/<b>Tool:<\/b> /.test(doc), `${slug}: print names the support card's tools`);
  ok(!/class="gbb/.test(doc), `${slug}: no buttons in print`);
  // 9. sheet view: the focused problem's row on top
  await go(pg, base, slug, 0);
  await pg.keyboard.press('s'); await pg.waitForTimeout(1500);
  await pg.keyboard.press('ArrowRight'); await pg.waitForTimeout(400);
  r = await pg.evaluate(() => { const t = document.querySelector('#guideBody > .gbest-top'); return { mode: document.body.className, top: !!t, head: t ? t.querySelector('.gbh2').textContent : '' }; });
  ok(r.top, `${slug}: sheet view problem has a tools row on top (${r.head})`);
  ok(!errs.length, `${slug} ${vp}: no console errors ${errs.slice(0, 3).join(' | ')}`);
}

async function other(pg, base, slug, vp) { try { await other0(pg, base, slug, vp); } catch (e) { ok(false, `${slug} ${vp}: crashed ${String(e.message).split("\n")[0]}`); } }
async function other0(pg, base, slug, vp) {
  const errs = []; pg.removeAllListeners('pageerror'); pg.removeAllListeners('console');
  pg.on('pageerror', e => errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) errs.push(m.text()); });
  if (!fs.existsSync(path.join(ROOT, 'lessons', slug, 'index.html'))) { console.log('  skip (not built)', slug); return; }
  await go(pg, base, slug, 0);
  const j = await slideWith(pg, `h.includes('class="gtools"') && !h.includes('class="gq"')`);
  if (j >= 0) await go(pg, base, slug, j);
  const r = await pg.evaluate(() => { const gb = document.getElementById('guideBody'), t = gb.firstElementChild;
    return { tools: gb.querySelectorAll('.gtools .gtb:not(:disabled)').length, top: t && t.classList.contains('gbest-top'), head: t && t.querySelector('.gbh2') ? t.querySelector('.gbh2').textContent : '',
      guides: [...document.querySelectorAll('#guide')].filter(g => { const b = g.getBoundingClientRect(); return getComputedStyle(g).display !== 'none' && b.width > 50 && b.height > 50; }).length }; });
  ok(r.guides === 1, `${slug} ${vp}: one guide`);
  if (j >= 0) {
    ok(r.tools >= 1, `${slug}: old Tools buttons present (${r.tools})`);
    ok(r.top && r.head === 'Tools', `${slug}: falls back to a "Tools" row on top (${r.head})`);
    const before = await opened(pg); await pg.locator('#guideBody .gtools .gtb:not(:disabled)').filter(AP ? { visible: true } : {}).first().click(); await pg.waitForTimeout(400);
    const after = await opened(pg); ok(after.panels.length > before.panels.length || after.pieces > before.pieces, `${slug}: an old Tools button still opens its tool`);
  }
  ok(!errs.length, `${slug} ${vp}: no console errors ${errs.slice(0, 3).join(' | ')}`);
}

const srv = http.createServer((q, s) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0].split('#')[0]));
  if (!f.startsWith(ROOT)) { s.writeHead(403); return s.end(); }
  fs.readFile(f, (e, d) => { if (e) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); s.end(d); }); });
srv.listen(0, async () => {
  const base = 'http://127.0.0.1:' + srv.address().port;
  if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });
  const b = await chromium.launch();
  for (const [w, h] of [[1920, 1080], [1366, 768]]) {
    const vp = `${w}x${h}`, ctx = await b.newContext({ viewport: { width: w, height: h } }), pg = await ctx.newPage(); await pg.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } }); if (process.env.APLUS !== '0') await ctx.addInitScript(() => { try { localStorage.setItem('awsajPlayer:layout', 'aplus'); Object.keys(localStorage).filter(k => k.startsWith('awsajPlayer:aplus:deck:')).forEach(k => localStorage.removeItem(k)); } catch (e) { } });   // the A+ layout on (APLUS.md); each visit starts with a fresh deck (A+ remembers a lesson's open tools)
    for (const s of PILOTS) { console.log(vp, 'pilot', s); await pilot(pg, base, s, vp); }
    for (const s of OTHERS) { console.log(vp, 'other', s); await other(pg, base, s, vp); }
    await ctx.close();
  }
  await b.close(); srv.close();
  console.log(`\n${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
});
