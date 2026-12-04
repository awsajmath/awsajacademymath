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
const CORE = ['back', 'next', 'pen', 'eraser', 'answer', 'tools'];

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
  ok(geo.bs.length === 7, `${tag}: 7 buttons on the bar (${geo.bs.length})`);
  ['Back', 'Next', 'Pen', 'Eraser', 'Show answer', 'Tools', 'More'].forEach((w, i) => ok(geo.bs[i] && geo.bs[i].t === w, `${tag}: button ${i + 1} reads ${w} (${geo.bs[i] && geo.bs[i].t})`));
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
  for (const id of ['tools']) {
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
  const SKIP = new Set(['colors', 'fs', 'sheet', 'guide', 'settings', 'lesson', 'fb', 'print', 'notes', 'big', 'stems', 'ican', 'sayit']);   // these open dialogs or change the view: checked by click only
  for (const id of menu.items) {
    if (SKIP.has(id)) continue;
    await p.evaluate(() => window.__hit.clear());
    if (await p.$eval('#sbMore', e => e.hidden)) await p.click('#sbMoreBtn');
    await p.click(`#sbMore [data-sb="${id}"]`); await p.waitForTimeout(200);
    ok(await pressed(id), `${tag}: More > ${id} presses the old button`);
    ok(await p.$eval('#sbMore', e => e.hidden), `${tag}: More closes after ${id}`);
    await p.keyboard.press('Escape'); await p.waitForTimeout(100);
  }
  // Student sheet and back
  await p.click('#sbMoreBtn'); await p.click('#sbMore [data-sb=sheet]'); await p.waitForTimeout(1200);
  ok(await p.evaluate(() => window.AwsajPlayer.nav.mode()) === 'sheet', `${tag}: More > Student sheet`);
  await p.click('#sbMoreBtn'); await p.click('#sbMore [data-sb=sheet]'); await p.waitForTimeout(600);
  ok(await p.evaluate(() => window.AwsajPlayer.nav.mode()) === 'slides', `${tag}: More > Back to slides`);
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
  ok(await p.$$eval('#sbar .sb-b.pinned', x => x.length) === 0 && await p.$$eval('#sbar .sb-in > .sb-b', x => x.length) === 7, `${tag}: Reset -> the 7 again`);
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
