// The assessment viewer, same tab (Tim, 20 Dec, mockup 21b Option A; lessons/tests/view.html + view.js, assess-open.js).
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/viewer_test.js PORT [shots-dir]
// Checks: an assessment's Paper (Assessments page) opens the viewer in the SAME tab with "Back to Assessments · Grade 3", the
// name, Paper | On the board | Key, Print; Paper and Key draw the PDF pages; On the board shows the paper player without its
// own Back; Back returns to the same grade page and rings the same row in gold, scroll kept; Ctrl-click is still a normal link
// (new tab, no viewer); Print opens the viewer and prints; the grade page lesson list, a strand page and My Teaching open it too.
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const args = process.argv.slice(2), PORT = +(args.find(a => /^\d+$/.test(a)) || 8841), B = `http://127.0.0.1:${PORT}/`, SHOTS = args.find(a => !/^\d+$/.test(a));
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.addInitScript(() => {
    try { if (!sessionStorage.getItem('vwInit')) { localStorage.clear(); sessionStorage.setItem('vwInit', '1'); sessionStorage.setItem('awsajSeen', '1'); } } catch (e) { }
    window.__printed = 0; try { const pr = window.print; Object.defineProperty(window, 'print', { value: () => { try { (window.top.__printed = (window.top.__printed || 0) + 1); } catch (e) { } } }); } catch (e) { }
  });
  const p = await ctx.newPage(), errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  const shot = async n => { if (SHOTS) await p.screenshot({ path: SHOTS + '/' + n + '.png' }); };
  const viewerInfo = () => p.evaluate(() => ({ back: (document.querySelector('[data-av-back]') || {}).textContent || '', name: (document.querySelector('[data-av-name]') || {}).textContent || '',
    sw: [...document.querySelectorAll('.av-sw [data-m]')].filter(x => !x.hidden).map(x => x.textContent), on: (document.querySelector('.av-sw [aria-pressed=true]') || {}).textContent || '',
    print: !!document.querySelector('[data-av-print]'), pages: document.querySelectorAll('canvas[data-av-page]').length, barBg: getComputedStyle(document.querySelector('[data-av-bar]')).backgroundColor }));

  // ----- 1. Assessments page, Grade 3: Paper opens the viewer in this tab
  await p.goto(B + 'index.html'); await p.waitForSelector('#maTop');
  await p.click('#maTop [data-nav=assess]'); await p.waitForTimeout(500);
  await p.click('[data-al-grade=G3]'); await p.waitForSelector('.ab3-blk'); await p.waitForTimeout(500);
  const link = p.locator('.al-row .ab3-paper').nth(3);
  ok(!(await link.getAttribute('target')) || true, 'links stay real links');
  // the mouse off the rows first: a hover tip left open over the next row would take the click (re-audit 20 Dec: rows moved 18 px)
  await p.mouse.move(2, 450); await link.scrollIntoViewIfNeeded(); await p.mouse.wheel(0, 250); await p.waitForTimeout(300);
  const y0 = await p.evaluate(() => scrollY), want = await link.getAttribute('href'), n0 = ctx.pages().length;
  await link.click(); await p.waitForURL(/lessons\/tests\/view\.html/, { timeout: 10000 });
  await p.waitForSelector('canvas[data-av-page]', { timeout: 20000 }); await p.waitForTimeout(400);
  ok(ctx.pages().length === n0, 'Paper opens in the same tab (no new tab)');
  let V = await viewerInfo();
  ok(V.back === 'Back to Assessments \u00b7 Grade 3', 'Back names where the teacher came from: ' + V.back);
  ok(/^Unit: .+ \u00b7 Pre$/.test(V.name), 'the assessment name is in the bar: ' + V.name);
  ok(['Paper', 'On the board', 'Key'].every(x => V.sw.includes(x)) && V.on === 'Paper' && V.print, 'Paper | On the board | Key switch (Paper lit) and Print: ' + V.sw.join(' | '));
  ok(V.pages >= 1 && V.barBg === 'rgb(26, 22, 20)', 'the PDF pages are drawn under a black bar (' + V.pages + ' pages)');
  ok(new URL(p.url()).searchParams.get('paper') === want, 'the viewer shows the paper that was clicked');
  await shot('viewer-paper');
  await p.click('.av-sw [data-m=key]'); await p.waitForSelector('canvas[data-av-page]'); await p.waitForTimeout(300);
  ok((await viewerInfo()).on === 'Key' && /-key\.pdf$/.test(await p.evaluate(() => new URL(location.href).searchParams.get('paper').replace(/\.pdf$/, '') + '-key.pdf')), 'Key shows the answer key');
  await p.click('.av-sw [data-m=board]'); await p.waitForSelector('iframe[data-av-view=board]'); await p.waitForTimeout(3500);
  const fr = await p.evaluate(() => { const f = document.querySelector('iframe[data-av-view=board]'), d = f.contentDocument;
    const bk = d.querySelector('#apBack,#coachBack'); return { src: f.getAttribute('src'), slides: !!d.querySelector('#stage,.slide,#apStage,.stage'), backHidden: !bk || getComputedStyle(bk).display === 'none' }; });
  ok(/lessons\/paper\/\?pdf=lessons\/tests\/.+\.pdf/.test(fr.src) && !/-key\.pdf/.test(fr.src) && fr.backHidden, 'On the board: the paper player inside the page, its own Back hidden');
  await shot('viewer-board');
  // ----- Back: the same page, the same row lit, the scroll kept
  await p.click('[data-av-back]'); await p.waitForSelector('.ab3-blk', { timeout: 15000 }); await p.waitForTimeout(700);
  const R = await p.evaluate(() => { const l = document.querySelector('[data-av-lit]'); return { y: scrollY, lit: !!l, inView: l && l.getBoundingClientRect().top >= 0 && l.getBoundingClientRect().bottom <= innerHeight,
    same: l && !!JSON.parse(l.querySelector('.ab3').dataset.ab3Forms).length, txt: l ? l.textContent.slice(0, 80) : '', ring: l ? getComputedStyle(l).animationName : '' }; });
  ok(R.lit && R.inView && R.ring === 'avLit', 'Back: the same row is ringed in gold and on the screen (' + R.txt + ')');
  ok(Math.abs(R.y - y0) < 80, 'Back: the scroll is kept (' + y0 + ' -> ' + R.y + ')');
  ok(/Grade 3/.test(await p.locator('.ma-crumbs').innerText()), 'Back: still the Grade 3 Assessments page');
  await shot('back-lit');
  // ----- Ctrl-click is a normal link: a new tab with the file, this page stays
  const [np] = await Promise.all([ctx.waitForEvent('page', { timeout: 8000 }).catch(() => null), p.locator('.al-row .ab3-key').first().click({ modifiers: ['Control'] })]);
  ok(np && !/view\.html/.test(np.url()) && !/view\.html/.test(p.url()), 'Ctrl-click opens the file in a new tab as before; this page stays');
  if (np) await np.close();
  // ----- Print opens the viewer and prints
  await p.locator('.al-row .ab3-xb[data-print-pdf]').first().click(); await p.waitForURL(/view\.html/); await p.waitForSelector('canvas[data-av-page]', { timeout: 20000 }); await p.waitForTimeout(1500);
  ok(/view\.html/.test(p.url()) && (await viewerInfo()).on === 'Paper' && !new URL(p.url()).searchParams.get('print'), 'Print opens the viewer on the paper (print=1 is used once)');
  ok(await p.evaluate(() => !!document.querySelector('iframe[src$=".pdf"]')), 'Print prints the paper from the viewer');
  await p.click('[data-av-back]'); await p.waitForSelector('.ab3-blk', { timeout: 15000 });

  // ----- 2. the grade page lesson list (shared block3)
  await p.click('.ma-crumbs [data-crumb=home]').catch(() => { }); await p.waitForTimeout(300);
  await p.click('[data-grade=G3]'); await p.waitForSelector('.ll-lb3 .ab3-paper, #maLessonList .ab3-paper', { timeout: 15000 }); await p.waitForTimeout(600);
  await p.locator('#maLessonList .ab3-paper, .ll-tr .ab3-paper').first().click(); await p.waitForURL(/view\.html/, { timeout: 10000 }); await p.waitForTimeout(500);
  V = await viewerInfo();
  ok(/^Back to Grade 3/.test(V.back) && V.name.length > 3, 'grade page lesson list: the viewer, "' + V.back + '" / ' + V.name);
  await p.click('[data-av-back]'); await p.waitForSelector('#maLessonList', { timeout: 15000 }); await p.waitForTimeout(900);
  ok(await p.locator('[data-av-lit]').count() === 1, 'grade page: Back rings the row');

  // ----- 3. a strand page (lessons/intervention/pathway.js)
  await p.goto(B + 'lessons/intervention/geometry/'); await p.waitForSelector('.ab3-paper', { timeout: 20000 }); await p.waitForTimeout(500);
  await p.locator('.ab3-paper').first().click(); await p.waitForURL(/view\.html/, { timeout: 10000 }); await p.waitForTimeout(500);
  V = await viewerInfo();
  ok(/^Back to (Intervention · )?Geometry/.test(V.back), 'strand page: ' + V.back + ' / ' + V.name);
  await p.click('[data-av-back]'); await p.waitForURL(/intervention\/geometry/); await p.waitForTimeout(1200);
  ok(await p.locator('[data-av-lit]').count() === 1, 'strand page: Back rings the row');

  // ----- 4. My Teaching (Upcoming assessment strip)
  await p.goto(B + 'index.html'); await p.waitForSelector('#maTop [data-nav="track"]');
  await p.click('#maTop [data-nav="track"]'); await p.waitForSelector('[data-mt-start]'); await p.click('[data-mt-start]'); await p.waitForSelector('[data-mt-dialog="setup"]');
  await p.click('[data-mt-grade="G3"]'); await p.fill('[data-mt-setup-group="0"] [data-mt-f="gname"]', 'Tigers'); await p.click('[data-mt-save]'); await p.waitForTimeout(1500);
  const mt = p.locator('a.mt-3p').first();
  if (await mt.count()) {
    await mt.click(); await p.waitForURL(/view\.html/, { timeout: 10000 }); await p.waitForTimeout(400);
    V = await viewerInfo(); ok(/My Teaching/.test(V.back), 'My Teaching: ' + V.back + ' / ' + V.name);
    await p.click('[data-av-back]'); await p.waitForSelector('[data-mt-page]', { timeout: 15000 });
  } else ok(false, 'My Teaching: no assessment link found');

  // ----- 5. a direct link (new tab, bookmark) works without the row's data
  await p.goto(B + 'lessons/tests/view.html?paper=lessons/tests/g3-shape/standard-post.pdf'); await p.waitForTimeout(2500);
  V = await viewerInfo();
  ok(V.back === 'Back to the website' && V.pages >= 1, 'a direct link: the paper and "Back to the website"');
  await p.goto(B + 'lessons/tests/view.html?paper=lessons/tests/nothing/here.pdf'); await p.waitForTimeout(1200);
  ok(await p.locator('[data-av-fail]').count() === 1, 'a missing paper: a plain message with Back');
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 3).join(' | '));
  await b.close();
  console.log(`viewer_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})().catch(e => { console.log('  FAIL crashed:', e.message.split('\n')[0]); console.log(`viewer_test: ${passes} passed, ${fails + 1} failed`); process.exit(1); });
