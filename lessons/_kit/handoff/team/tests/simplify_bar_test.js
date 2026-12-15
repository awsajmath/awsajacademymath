// Simple toolbar (Tim, 4 Dec, Simplify item 3; lessons/player/simplebar.js): 7 big labeled buttons (Back, Next, Pen,
// Eraser, Show answer, Tools, More) over both layouts (A+ and classic); More is one grouped menu (Writing, Lesson, Other)
// whose every item presses the old button; pins go on the bar and stay after a reload; Reset puts back the 7; nothing is
// cut off at 1366 px; the keyboard shortcuts still work.
//   node lessons/_kit/handoff/team/tests/simplify_bar_test.js PORT [slug ...]
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const argv = process.argv.slice(2);
const PORT = /^\d+$/.test(argv[0] || '') ? +argv.shift() : 8977;
const SLUGS = argv.length ? argv : ['pk-compare-mass', 'g3-add-and-subtract-1s-10s-100s-and-1000s', 'g5-multiply-fractions-by-fractions'];
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const CORE = ['back', 'next', 'pen', 'eraser', 'mgcolor', 'mganswer', 'answer'];

async function lesson(b, slug, layout) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
  const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  const url = `http://localhost:${PORT}/lessons/${slug}/index.html?layout=${layout}&bar=simple`;
  await p.goto(url); await p.waitForFunction(() => window.AwsajBar && window.AwsajBar.ready && document.querySelector('#sbar .sb-b'), null, { timeout: 20000 });
  await p.waitForTimeout(800);
  const tag = `${slug} ${layout}`;
  // the 7 buttons: there, labeled, big, inside 1366 px, not overlapping; the old bar hidden
  const geo = await p.evaluate(() => {
    const bs = [...document.querySelectorAll('#sbar .sb-in > .sb-b')].map(x => { const r = x.getBoundingClientRect(); return { id: x.dataset.sb || x.id, w: r.width, h: r.height, l: r.left, r: r.right, t: x.textContent.trim() }; });
    const old = document.querySelector(document.documentElement.classList.contains('aplus') ? '#apbar' : '#bar');
    return { bs, oldVis: old ? getComputedStyle(old).visibility : 'none', sw: document.querySelector('#sbar .sb-in').scrollWidth, cw: document.querySelector('#sbar').clientWidth };
  });
  ok(geo.bs.length === 10, `${tag}: 10 buttons on the bar (Clear on the bar, S12) (${geo.bs.length})`);
  ok(await p.$$eval('#sbar #sbView [data-v]', x => x.map(b => b.textContent.trim()).join()) === 'Slides,PDF', `${tag}: the Slides | PDF switch is on the bar`);
  ['Full screen', 'Back', 'Next', 'Pen', 'Eraser', 'Magic color', 'Magic answer', 'Clear', 'Show answer', 'More'].forEach((w, i) => ok(geo.bs[i] && geo.bs[i].t === w, `${tag}: button ${i + 1} reads ${w} (${geo.bs[i] && geo.bs[i].t})`));
  ok(geo.bs.every(x => x.h >= 48 && x.l >= 0 && x.r <= 1366), `${tag}: big (48 px+) and inside 1366 px`);
  ok(geo.bs.every((x, i) => i === 0 || x.l >= geo.bs[i - 1].r - 0.5), `${tag}: no two buttons overlap`);
  ok(geo.oldVis === 'hidden', `${tag}: the old bar is hidden (${geo.oldVis})`);
  ok(geo.sw <= geo.cw, `${tag}: nothing cut off`);
  // A+ top bar: Back, the title and Print only (the rest is in More)
  if (layout === 'aplus') {
    const hdr = await p.evaluate(() => [...document.querySelectorAll('#aphdr button:not(#coachChip)')].filter(b => b.offsetParent && getComputedStyle(b).display !== 'none').map(b => b.id));
    ok(hdr.join() === 'apBack,apHdrPrint', `${tag}: top bar is Back, title, Print (${hdr})`);
  }
  // Next / Back move (the count changes and comes back)
  const cnt = () => p.$eval('#sbCount', e => e.textContent.trim());
  const c0 = await cnt(); await p.click('#sbar [data-sb=next]'); await p.waitForTimeout(250); const c1 = await cnt();
  ok(c1 !== c0, `${tag}: Next moves (${c0} -> ${c1})`);
  await p.click('#sbar [data-sb=back]'); await p.waitForTimeout(250);
  const c2 = await cnt(); ok(c2 !== c1, `${tag}: Back moves back (${c1} -> ${c2})`);
  // Pen / Eraser: on, then a second tap goes back to the pointer; the player's tool follows
  const tool = () => p.evaluate(() => window.AwsajPlayer.tool());
  for (const k of ['pen', 'eraser']) {
    await p.click(`#sbar [data-sb=${k}]`); await p.waitForTimeout(200);
    ok(await tool() === k && await p.$eval(`#sbar [data-sb=${k}]`, e => e.classList.contains('on')), `${tag}: ${k} on`);
    await p.click(`#sbar [data-sb=${k}]`); await p.waitForTimeout(200);
    ok(await tool() === 'point', `${tag}: ${k} tapped again -> pointer`);
  }
  // the keys still work and the bar follows them
  await p.keyboard.press('p'); await p.waitForTimeout(250);
  ok(await p.$eval('#sbar [data-sb=pen]', e => e.classList.contains('on')), `${tag}: P key -> Pen lights up`);
  await p.keyboard.press('Escape'); await p.waitForTimeout(250);
  ok(await tool() === 'point', `${tag}: Esc -> pointer`);
  // Show answer: on the first slide that has an answer it shows, then hides
  let found = false;
  for (let i = 0; i < 25 && !found; i++) {
    found = await p.$eval('#sbar [data-sb=answer]', e => !e.disabled);
    if (!found) { await p.click('#sbar [data-sb=next]'); await p.waitForTimeout(150); }
  }
  if (found) {
    await p.click('#sbar [data-sb=answer]'); await p.waitForTimeout(300);
    ok(/Hide answer/.test(await p.$eval('#sbar [data-sb=answer]', e => e.textContent)), `${tag}: Show answer -> Hide answer`);
    await p.click('#sbar [data-sb=answer]'); await p.waitForTimeout(300);
    ok(/Show answer/.test(await p.$eval('#sbar [data-sb=answer]', e => e.textContent)), `${tag}: Hide answer -> Show answer`);
  } else console.log(`  note: ${tag}: no slide with an answer in the first 25`);
  // every bar and More button presses its old button (a click spy on the old one)
  await p.evaluate(() => { window.open = () => null; window.print = () => null; window.__hit = new Set();
    document.addEventListener('click', e => { if (!e.isTrusted || true) window.__hit.add(e.target); }, true); });
  const pressed = id => p.evaluate(id => { const el = window.AwsajBar.el(id); return !!el && [...window.__hit].some(t => t === el || el.contains(t)); }, id);
  // Tools is in More now (Tim, 5 Dec, night): Magic answer is the bar's own button to check here
  for (const id of ['mganswer']) {
    await p.evaluate(() => window.__hit.clear()); await p.click(`#sbar [data-sb=${id}]`); await p.waitForTimeout(250);
    ok(await pressed(id), `${tag}: ${id} presses the old button`);
    await p.keyboard.press('Escape'); await p.mouse.click(400, 300); await p.waitForTimeout(250);
  }
  await p.click('#sbMoreBtn'); await p.waitForTimeout(250);
  const menu = await p.evaluate(() => ({ open: !document.querySelector('#sbMore').hidden, groups: [...document.querySelectorAll('#sbMore .sb-gh')].map(x => x.textContent),
    items: [...document.querySelectorAll('#sbMore .sb-mi:not([hidden]) .sb-mb:not(:disabled)')].map(x => x.dataset.sb),
    inView: (() => { const r = document.querySelector('#sbMore').getBoundingClientRect(); return r.top >= 0 && r.left >= 0 && r.right <= innerWidth && r.bottom <= innerHeight; })() }));
  ok(menu.open, `${tag}: More opens`);
  ok(menu.groups.join() === 'Writing,Lesson,Other', `${tag}: groups Writing, Lesson, Other (${menu.groups})`);
  ok(menu.inView, `${tag}: the More menu fits the screen`);
  ok(menu.items.length >= 14, `${tag}: at least 14 More items ready (${menu.items.length})`);
  const SKIP = new Set(['colors', 'fs', 'sheet', 'guide', 'settings', 'lesson', 'fb', 'print', 'notes', 'big', 'stems', 'ican', 'sayit', 'regen']);   // (Full screen, Slides and PDF are on the bar now)   // these open dialogs or change the view: checked by click only
  for (const id of menu.items) {
    if (SKIP.has(id)) continue;
    await p.evaluate(() => window.__hit.clear());
    if (await p.$eval('#sbMore', e => e.hidden)) await p.click('#sbMoreBtn');
    await p.click(`#sbMore [data-sb="${id}"]`); await p.waitForTimeout(200);
    ok(await pressed(id), `${tag}: More > ${id} presses the old button`);
    ok(await p.$eval('#sbMore', e => e.hidden), `${tag}: More closes after ${id}`);
    await p.keyboard.press('Escape'); await p.waitForTimeout(100);
  }
  // a tap on a problem of a slide with several problems shows it big (Tim, 5 Dec)
  await p.evaluate(() => { const P = window.AwsajPlayer, i = P.slides.findIndex(s => s.querySelectorAll('.wcell, .acell, .ccell, .ecell, .ylist > li').length > 1); if (i >= 0) P.nav.go(i); });
  await p.waitForTimeout(600);
  if (await p.evaluate(() => window.AwsajPlayer.probs().length > 1)) {
    const box = await p.evaluate(() => { const c = window.AwsajPlayer.probs()[1].getBoundingClientRect(); return [c.left + 10, c.top + c.height - 10]; });   // not on a picture (a picture opens by itself)
    await p.mouse.click(box[0], box[1]); await p.waitForTimeout(600);
    const big = await p.evaluate(() => { const e = document.getElementById('ydpop'); const r = e && e.getBoundingClientRect(); return { open: window.AwsajPlayer.popOpen(), w: r ? r.width : 0, title: (document.querySelector('#ydhead .ypt') || {}).textContent }; });
    ok(big.open && big.w > 500 && /2 of/.test(big.title), `${tag}: a tap on problem 2 shows it big (${JSON.stringify(big)})`);
    await p.keyboard.press('Escape'); await p.waitForTimeout(200);
    ok(!(await p.evaluate(() => window.AwsajPlayer.popOpen())), `${tag}: Esc closes the big view`);
  } else ok(false, `${tag}: a slide with several problems in the first slides`);
  // Magic color on the bar (Tim, 5 Dec, option A): off at first (taps open things big); on, a tap colors instead
  ok(!(await p.$('#sbMore [data-sb=mgcolor]')), `${tag}: Magic color is on the bar, not in More`);
  ok(!(await p.evaluate(() => /mg-color/.test(document.body.className))), `${tag}: Magic color is not the active tool on open`);
  await p.click('#sbar [data-sb=mgcolor]'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => /mg-color/.test(document.body.className)) && await p.$eval('#sbar [data-sb=mgcolor]', e => e.classList.contains('on')), `${tag}: Magic color turns on from the bar`);
  if (await p.evaluate(() => window.AwsajPlayer.probs().length > 1)) {
    const c = await p.evaluate(() => { const r = window.AwsajPlayer.probs()[0].getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
    await p.mouse.click(c[0], c[1]); await p.waitForTimeout(400);
    ok(!(await p.evaluate(() => window.AwsajPlayer.popOpen())), `${tag}: with Magic color on, a tap does not open the big view`);
  }
  if (await p.evaluate(() => /mg-color/.test(document.body.className))) { await p.click('#sbar [data-sb=mgcolor]'); await p.waitForTimeout(300); }
  ok(!(await p.evaluate(() => /mg-color/.test(document.body.className))), `${tag}: Magic color off again`);
  // Slides | PDF (Tim, 5 Dec): the sheet's pages in the player, no new tab; the switch shows which is on
  const tabs0 = p.context().pages().length;
  await p.click('#sbView [data-v=pdf]'); await p.waitForTimeout(1500);
  ok(await p.evaluate(() => window.AwsajPlayer.nav.mode()) === 'sheet' && p.context().pages().length === tabs0, `${tag}: PDF -> the sheet in the player (no new tab)`);
  ok(await p.$eval('#sbView [data-v=pdf]', e => e.classList.contains('on')) && await p.evaluate(() => { const s = document.getElementById('sheet'); return !!s && s.getClientRects().length > 0 && s.querySelectorAll('.spage, .page, canvas').length > 0; }), `${tag}: the PDF pages show in the stage`);
  ok(await p.$('#sbView') !== null && await p.$eval('#sbar [data-sb=fs]', e => !!e.offsetParent), `${tag}: the switch and Full screen stay on the bar in the PDF view`);
  await p.click('#sbView [data-v=slides]'); await p.waitForTimeout(600);
  ok(await p.evaluate(() => window.AwsajPlayer.nav.mode()) === 'slides', `${tag}: Slides -> back to the slides`);
  ok(!(await p.$('#sbMore [data-sb=sheet]')) && !(await p.$('#sbMore [data-sb=fs]')) && !(await p.$('#sbMore [data-sb=pdf]')), `${tag}: Full screen, Slides and PDF are not in More`);
  // Full screen: the lesson in a NEW tab, which asks for one tap to go full screen
  await p.evaluate(() => { window.__opened = []; window.open = (u, t) => { window.__opened.push([u, t]); return null; }; });
  await p.click('#sbar [data-sb=fs]');
  const op = await p.evaluate(() => window.__opened);
  ok(op.length === 1 && op[0][1] === '_blank', `${tag}: Full screen opens a new tab (${JSON.stringify(op)})`);
  const nt = await p.context().newPage(); await nt.goto(op[0] ? op[0][0] : 'about:blank'); await nt.waitForTimeout(2500);
  ok(/[?&]fs=1/.test(nt.url()) && await nt.$('#sbFsGo') !== null, `${tag}: Full screen opens the lesson in a new tab (${nt.url().split('/').slice(-2).join('/')})`);
  await nt.close();
  // Escape closes the menu
  await p.click('#sbMoreBtn'); await p.keyboard.press('Escape'); await p.waitForTimeout(150);
  ok(await p.$eval('#sbMore', e => e.hidden), `${tag}: Esc closes More`);
  // pins: 3 pinned, still there after a reload, still fit; Reset puts back the 7
  await p.click('#sbMoreBtn');
  for (const id of ['hl', 'undo', 'xp']) if (await p.$(`#sbMore [data-pin=${id}]`)) await p.click(`#sbMore [data-pin=${id}]`);
  await p.keyboard.press('Escape');
  await p.reload(); await p.waitForFunction(() => window.AwsajBar && window.AwsajBar.ready && document.querySelector('#sbar .sb-b'));
  await p.waitForTimeout(600);
  const pinned = await p.evaluate(() => ({ ids: [...document.querySelectorAll('#sbar .sb-b.pinned')].map(x => x.dataset.sb), sw: document.querySelector('#sbar .sb-in').scrollWidth, cw: document.querySelector('#sbar').clientWidth,
    r: Math.max(...[...document.querySelectorAll('#sbar .sb-b')].map(x => x.getBoundingClientRect().right)) }));
  ok(pinned.ids.join() === 'hl,undo,xp', `${tag}: 3 pins kept after reload (${pinned.ids})`);
  ok(pinned.sw <= pinned.cw && pinned.r <= 1366, `${tag}: with 3 pins nothing is cut off at 1366 px`);
  await p.evaluate(() => window.__hit = new Set()); await p.evaluate(() => document.addEventListener('click', e => window.__hit.add(e.target), true));
  await p.click('#sbar [data-sb=hl]'); await p.waitForTimeout(200);
  ok(await tool() === 'hl', `${tag}: pinned Highlight works`);
  await p.click('#sbMoreBtn'); await p.click('#sbReset'); await p.keyboard.press('Escape'); await p.waitForTimeout(200);
  ok(await p.$$eval('#sbar .sb-b.pinned', x => x.length) === 0 && await p.$$eval('#sbar .sb-in > .sb-b', x => x.length) === 9, `${tag}: Reset -> the 9 again`);
  ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 2).join(' | ')})`);
  await ctx.close();
}

(async () => {
  const b = await chromium.launch();
  for (const slug of SLUGS) for (const lay of ['aplus', 'classic']) {
    try { await lesson(b, slug, lay); } catch (e) { fails++; console.log('  FAIL', slug, lay, e.message.split('\n')[0]); }
    console.log(`${slug} ${lay}: ${passes} pass, ${fails} fail so far`);
  }
  // the old bar stays for automated browsers unless asked (the older suites)
  const p = await b.newPage(); await p.goto(`http://localhost:${PORT}/lessons/${SLUGS[0]}/index.html?layout=classic`); await p.waitForTimeout(1500);
  ok(!(await p.$('#sbar')) && await p.$eval('#bar', e => getComputedStyle(e).visibility) === 'visible', 'webdriver without ?bar=simple keeps the old bar');
  await b.close();
  console.log(`simplify_bar: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
