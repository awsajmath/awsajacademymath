// Print builder (Tim, 29 Nov): the print panel's on/off switches for the teacher wording (lesson parts, tools, the 5
// supports, presets Core only / Everything) and the student pages (sections, Extra Practice, No writing answer cards,
// Concrete/visual pages); each makes ONE document in a new tab. The 5 support names in the guide.
//   python3 -m http.server PORT   (from the repo root), then
//   node lessons/_kit/handoff/team/tests/print_builder_test.js PORT [--shots DIR] [slug ...]
// Default lessons: one PK, one G2, one G5. Per lesson at 1366x768 light: every switch removes its part from the new-tab
// document when off and keeps it when on; the presets set the switches and the document; the choices are remembered;
// the 5 names are in the guide; no console errors. Dark: the panel fits, scrolls inside itself, 56 px targets, no errors.
// --shots DIR writes the panel (light, dark) and one generated document at deviceScaleFactor 2.
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const argv = process.argv.slice(2), si = argv.indexOf('--shots'), SHOTS = si >= 0 ? argv.splice(si, 2)[1] : null;
const PORT = argv.shift();
if (!/^\d+$/.test(PORT || '')) { console.error('usage: print_builder_test.js PORT [--shots DIR] [slug ...]'); process.exit(2); }
const BASE = `http://localhost:${PORT}/lessons/`;
const LESSONS = argv.length ? argv : ['pk-1-less', 'g2-add-10s-across-a-100', 'g5-miles-and-kilometres'];
// the Support tab's own words for two of them (Tim, 14 Dec: the supports have a tab of their own)
const GUIDE = { 'Additional supports': 'Support', 'Concrete/visual access': 'Concrete/visual' };
const NAMES = ['Additional supports', 'ELL access', 'Tier 2-3 access', 'Concrete/visual access', 'No writing access'];
// teacher wording switch -> what it controls in the document
const TW_SEC = { warm: ['Warm-up', 'Check'], ido: ['Learn', 'I Do'], wedo: ['We Do'], youdo: ['You Do'], exit: ['Exit'], xp: ['XP'] };
const TW_CLS = { toolnotes: '.tw-toolnotes', toolpics: '.tw-toolpics', sup: '.tw-sup', ell: '.tw-ell', tier2: '.tw-tier2', visual: '.tw-visual', nowrite: '.tw-nowrite' };
const NO_SOURCE = new Set(['toolpics', 'nowrite']);   // switches with no content in the teacher wording yet (see results/print-builder.md)
let pass = 0, fail = 0; const fails = [];
const ok = (c, msg) => { if (c) pass++; else { fail++; fails.push(msg); console.log('  FAIL ' + msg); } };
if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });

async function lessonPage(b, slug, theme, dsf) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: dsf || 1, colorScheme: theme });
  const errs = [];
  ctx.on('page', pg => { pg.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); pg.on('pageerror', e => errs.push(String(e))); });
  const p = await ctx.newPage();
  await p.goto(BASE + slug + '/index.html');
  await p.waitForFunction(() => window.AwsajNav && window.AwsajNav.openPrint, null, { timeout: 20000 });
  await p.evaluate(() => { try { Object.keys(localStorage).filter(k => /^awsajPlayer:print/.test(k)).forEach(k => localStorage.removeItem(k)); } catch (e) { } });
  await p.reload(); await p.waitForFunction(() => window.AwsajNav && window.AwsajNav.openPrint, null, { timeout: 20000 });
  await p.waitForTimeout(600);
  return { ctx, p, errs };
}
const openPanel = async p => { await p.evaluate(() => { if (!document.getElementById('navPrintBox').classList.contains('open')) window.AwsajNav.openPrint(); }); await p.waitForSelector('#navPrintBox.open'); await expandAll(p); };
// the print menu (M19): both drop menus and every row's own drop menu open, so every switch is on screen
const expandAll = async p => { for (let i = 0; i < 8; i++) { const b = p.locator('#navPrintBox [data-dd][aria-expanded="false"], #navPrintBox [data-ro][aria-expanded="false"]').first();
  if (!(await b.count())) break; await b.evaluate(el => el.click()); await p.waitForTimeout(60); } };
const setBox = async (p, sel, on) => { const c = p.locator(sel); if (await c.count() && (await c.isChecked()) !== on) { await c.evaluate(el => el.click()); await p.waitForTimeout(60); await expandAll(p); } };
const has = async (p, sel) => (await p.locator(sel).count()) > 0;
// open the one document; return counts of the markers in it
async function gen(ctx, p, keepOpen) {
  const [doc] = await Promise.all([ctx.waitForEvent('page', { timeout: 20000 }), p.locator('#navPrintBox [data-go]').evaluate(el => el.click())]);
  await doc.waitForSelector('#ppbar', { timeout: 90000 });
  const r = await doc.evaluate(([TW_SEC, TW_CLS]) => {
    const c = s => document.querySelectorAll(s).length, out = { sec: {}, cls: {}, st: {} };
    Object.entries(TW_SEC).forEach(([k, ss]) => { out.sec[k] = ss.reduce((n, s) => n + c(`.twdoc [data-sec="${s}"]`), 0); });
    Object.entries(TW_CLS).forEach(([k, s]) => { out.cls[k] = c('.twdoc ' + s); });
    ['warm', 'ido', 'wedo', 'youdo', 'exit', 'extra'].forEach(k => { out.st[k] = c(`[data-st="${k}"]`); });
    document.querySelectorAll('[data-st^="mp_"]').forEach(e => { out.st[e.dataset.st] = (out.st[e.dataset.st] || 0) + 1; });
    out.st.nowrite = c('.st-nowrite'); out.st.visual = c('.st-visual'); out.tw = c('.twdoc');
    return out;
  }, [TW_SEC, TW_CLS]);
  await openPanel(p);
  if (keepOpen) return { r, doc };
  await doc.close(); return r;
}

async function lessonLight(b, slug) {
  console.log(slug);
  const { ctx, p, errs } = await lessonPage(b, slug, 'light');
  // the 5 names in the guide (A+ side deck and its Additional supports tab)
  const text = await p.evaluate(() => document.body.innerText + ' ' + [...document.querySelectorAll('[title],[aria-label]')].map(e => e.title || e.getAttribute('aria-label')).join(' '));
  // step through the slides with the Additional supports tab open (each support shows for the problem in focus)
  let guideTxt = '';
  await p.evaluate(() => window.AwsajAplus && window.AwsajAplus.activate('support'));
  for (let i = 0; i < 45 && !NAMES.every(n => (text + guideTxt).includes(n)); i++) {
    await p.mouse.click(5, 400).catch(() => { }); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(250);
    await p.evaluate(() => window.AwsajAplus && window.AwsajAplus.activate('support'));
    guideTxt += await p.evaluate(() => document.body.innerText);
  }
  // No writing access shows in the guide only where the lesson has a no-pencil way (PK to G2 today; none in G5)
  const hasNP = /nopencil|No writing access/i.test(fs.readFileSync(path.join(ROOT, 'lessons', slug, 'index.html'), 'utf8'));
  NAMES.filter(n => hasNP || n !== 'No writing access').forEach(n => { const w = GUIDE[n] || n; ok((text + guideTxt).toLowerCase().includes(w.toLowerCase()), `${slug}: "${w}" in the guide`); });
  ok(!/Visual \/ concrete support|No-pencil way|ELL \/ Tier 2\b/.test(guideTxt), `${slug}: no old support labels in the guide`);

  await openPanel(p);
  for (const k of ['warm', 'lesson', 'twl']) await setBox(p, `#navPrintBox input[data-k="${k}"]`, true);
  await setBox(p, '#navPrintBox input[data-k="extra"]', true);
  await setBox(p, '#navPrintBox input[data-k="cards"]', true);   // M19: answer cards and the concrete/visual pages are their own row
  await p.locator('#navPrintBox [data-twpre="all"]').evaluate(el => el.click()); await p.waitForTimeout(100); await expandAll(p);
  const twKeys = await p.$$eval('#navPrintBox input[data-tw]', a => a.map(x => x.dataset.tw));
  const stKeys = await p.$$eval('#navPrintBox input[data-st]', a => a.map(x => x.dataset.st));
  ok(['sup', 'ell', 'tier2', 'visual', 'nowrite', 'toolnotes', 'toolpics'].every(k => twKeys.includes(k)), `${slug}: teacher wording has the tool and 5 support switches (${twKeys})`);
  ok(stKeys.includes('warm'), `${slug}: student pages switches (${stKeys})`);
  const panelTxt = await p.locator('#navPrintBox').innerText();
  NAMES.forEach(n => ok(panelTxt.includes(n), `${slug}: panel says "${n}"`));
  for (const k of stKeys.filter(k => k === 'nowrite' || k === 'visual')) await setBox(p, `#navPrintBox input[data-st="${k}"]`, true);
  const base = await gen(ctx, p);
  ok(base.tw === 1, `${slug}: teacher wording in the document`);

  // teacher wording switches, one at a time
  for (const k of twKeys) {
    const sel = `#navPrintBox input[data-tw="${k}"]`, isSec = !!TW_SEC[k];
    const on = isSec ? base.sec[k] : base.cls[k];
    if (!NO_SOURCE.has(k)) ok(on > 0, `${slug}: tw ${k} kept when on (${on})`);
    await setBox(p, sel, false);
    const r = await gen(ctx, p);
    ok((isSec ? r.sec[k] : r.cls[k]) === 0, `${slug}: tw ${k} removed when off`);
    // the support card (sup) holds the Concrete/visual parts and some tool lines, so those go with it
    const others = k === 'sup' ? ['ell', 'tier2'] : k === 'visual' || k === 'toolnotes' ? ['ell', 'tier2'] : Object.keys(TW_CLS).filter(x => x !== k);
    if (!isSec) ok(others.every(x => r.cls[x] === base.cls[x]), `${slug}: tw ${k} off leaves the other supports`);
    await setBox(p, sel, true);
  }
  // student pages switches, one at a time
  for (const k of stKeys) {
    const sel = `#navPrintBox input[data-st="${k}"]`;
    ok(base.st[k] > 0, `${slug}: st ${k} kept when on (${base.st[k]})`);
    await setBox(p, sel, false);
    const r = await gen(ctx, p);
    ok(!r.st[k], `${slug}: st ${k} removed when off`);
    await setBox(p, sel, true);
  }
  // presets
  await p.locator('#navPrintBox [data-twpre="core"]').evaluate(el => el.click()); await p.waitForTimeout(100); await expandAll(p);
  const coreState = await p.$$eval('#navPrintBox input[data-tw]', a => Object.fromEntries(a.map(x => [x.dataset.tw, x.checked])));
  ok(Object.entries(coreState).every(([k, v]) => v === !!TW_SEC[k]), `${slug}: Core only = lesson parts on, tools and supports off`);
  const core = await gen(ctx, p);
  ok(Object.values(core.cls).every(n => n === 0), `${slug}: Core only document has no tools or supports`);
  ok(Object.keys(TW_SEC).every(k => core.sec[k] === base.sec[k]), `${slug}: Core only document keeps the lesson parts`);
  // remembered after a reload
  await p.reload(); await p.waitForFunction(() => window.AwsajNav && window.AwsajNav.openPrint); await p.waitForTimeout(400); await openPanel(p);
  ok(!(await p.locator('#navPrintBox input[data-tw="ell"]').isChecked()) && (await p.locator('#navPrintBox input[data-tw="ido"]').count() === 0 || await p.locator('#navPrintBox input[data-tw="ido"]').isChecked()), `${slug}: choices remembered after reload`);
  await p.locator('#navPrintBox [data-twpre="all"]').evaluate(el => el.click()); await p.waitForTimeout(100); await expandAll(p);
  ok(await p.$$eval('#navPrintBox input[data-tw]', a => a.every(x => x.checked)), `${slug}: Everything turns every switch on`);
  const all = await gen(ctx, p);
  ok(Object.keys(TW_CLS).every(k => all.cls[k] === base.cls[k]), `${slug}: Everything document has every support again`);
  ok(!errs.length, `${slug}: console errors ${errs.join(' | ').slice(0, 300)}`);
  await ctx.close();
}

async function lessonDark(b, slug, theme, shots) {
  const { ctx, p, errs } = await lessonPage(b, slug, theme, shots ? 2 : 1);
  await openPanel(p);
  for (const k of ['warm', 'lesson', 'extra', 'twl']) await setBox(p, `#navPrintBox input[data-k="${k}"]`, true);
  const g = await p.evaluate(() => {
    const box = document.getElementById('navPrintBox'), r = box.getBoundingClientRect(), sc = [box, ...box.querySelectorAll('*')].find(e => e.scrollHeight > e.clientHeight + 2 && /auto|scroll/.test(getComputedStyle(e).overflowY));
    const small = [...box.querySelectorAll('label.tw-sw, label.pm-chip, .pm-row, .tw-pre button')].filter(e => e.getBoundingClientRect().height < 56).length;
    const cs = getComputedStyle(box.querySelector('.tw-sw b') || box);
    return { bottom: r.bottom, sc: !!sc, small, n: box.querySelectorAll('[data-tw],[data-st]').length, color: cs.color, bg: getComputedStyle(box.querySelector('.tw-sw') || box).backgroundColor };
  });
  ok(g.bottom <= 768 && g.sc, `${slug} ${theme}: panel fits 1366x768 and scrolls inside (bottom ${Math.round(g.bottom)})`);
  ok(g.n > 5 && g.small === 0, `${slug} ${theme}: switches are 56 px touch targets (${g.small} small)`);
  ok(g.color !== g.bg, `${slug} ${theme}: switch text readable (${g.color} on ${g.bg})`);
  if (shots && SHOTS) {
    await p.locator('#navPrintBox').screenshot({ path: path.join(SHOTS, `panel_${theme}.png`) });
    await p.locator('#navPrintBox .tw-opts').scrollIntoViewIfNeeded();
    await p.locator('#navPrintBox').screenshot({ path: path.join(SHOTS, `panel_${theme}_switches.png`) });
    if (theme === 'light') {
      await p.locator('#navPrintBox [data-twpre="core"]').evaluate(el => el.click()); await p.waitForTimeout(100); await expandAll(p);
      const { doc } = await gen(ctx, p, true);
      await doc.setViewportSize({ width: 1366, height: 768 }); await doc.waitForTimeout(500);
      await doc.screenshot({ path: path.join(SHOTS, 'document_top.png') });
      await doc.locator('.twdoc').scrollIntoViewIfNeeded(); await doc.waitForTimeout(200);
      await doc.screenshot({ path: path.join(SHOTS, 'document_teacher_wording_core.png') });
      await doc.close();
    }
  }
  ok(!errs.length, `${slug} ${theme}: console errors ${errs.join(' | ').slice(0, 300)}`);
  await ctx.close();
}

(async () => {
  const t0 = Date.now(), b = await chromium.launch();
  for (const s of LESSONS) await lessonLight(b, s);
  for (const s of LESSONS) await lessonDark(b, s, 'dark', SHOTS && s === LESSONS[1]);
  if (SHOTS) await lessonDark(b, LESSONS[1], 'light', true);
  await b.close();
  console.log(`${pass} passed, ${fail} failed (${Math.round((Date.now() - t0) / 1000)} s)`);
  process.exit(fail ? 1 : 0);
})();
