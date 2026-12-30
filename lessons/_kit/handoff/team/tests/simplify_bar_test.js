// Simple toolbar (Tim, 4 Dec, Simplify item 3; lessons/player/simplebar.js): 7 big labeled buttons (Back, Next, Pen,
// Eraser, Show answer, Tools, More) over both layouts (A+ and classic); More is one grouped menu (Writing, Lesson, Other)
// whose every item presses the old button; pins go on the bar and stay after a reload; Reset puts back the 7; nothing is
// cut off at 1366 px; the keyboard shortcuts still work.
// The A+ player now opens in the one-top-bar layout ("ly44", design review 44a, Tim 19 Dec; lessons/player/coach.js). There
// the same buttons live in named places, each with its word: the bottom bar (Back, the count, Next, Clear, Show answer, and
// the pins), the pen rail (Pointer, Pen, Highlight, Magic, Board, zoom, Undo, Redo, Full screen; Eraser in the Pen's flyout), the top
// bar (Back to..., VIEW Slides | PDF | Both, TOOLS Number Fluency, Resources, Print, How this works, More; Magic answer in
// More). Each check below says what it protects and checks it on that layout (W3 Fixes, 20 Dec); classic keeps the 7.
//   node lessons/_kit/handoff/team/tests/simplify_bar_test.js PORT [slug ...]
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const argv = process.argv.slice(2);
const PORT = /^\d+$/.test(argv[0] || '') ? +argv.shift() : 8977;
const SLUGS = argv.length ? argv : ['pk-compare-mass', 'g3-add-and-subtract-1s-10s-100s-and-1000s', 'g5-multiply-fractions-by-fractions'];
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const CORE = ['back', 'next', 'pen', 'eraser', 'mgcolor', 'mganswer', 'answer'];

// ly44: every button in its named place with its word; big, on screen, none overlapping (on the screen, not in page order:
// the bottom bar is laid out with CSS order), no word cut off (Back to... and Unit shorten with "..." on purpose)
async function lyLayout(p, tag) {
  const L = await p.evaluate(() => {
    const vis = e => { const r = e.getBoundingClientRect(), cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' && !e.hidden; };
    const box = e => { const r = e.getBoundingClientRect(); return { l: r.left, r: r.right, t: r.top, b: r.bottom, bw: r.width, bh: r.height }; };
    const word = e => (e.dataset.w || (e.querySelector('.sb-w, .bl, .ly-bw, span') || e).textContent || e.textContent).trim().replace(/\s+/g, ' ');
    const bot = [...document.querySelectorAll('#lyBot #sbar .sb-in > .sb-b')].filter(vis), rail = [...document.querySelectorAll('#apPen > button')].filter(vis);
    const top = [...document.querySelectorAll('#aphdr button, #aphdr a[href]')].filter(vis).filter(e => !e.closest('.ly-view') || e.matches('[data-lv]'));
    const all = [...top, ...document.querySelectorAll('#coachRow button'), ...document.querySelectorAll('#lyBot button'), ...rail].filter(vis);
    const ov = []; for (let i = 0; i < all.length; i++) for (let j = i + 1; j < all.length; j++) { const a = all[i], c = all[j]; if (a.contains(c) || c.contains(a)) continue;
      const A = box(a), C = box(c); if (A.l < C.r - 1 && C.l < A.r - 1 && A.t < C.b - 1 && C.t < A.b - 1) ov.push((a.id || a.dataset.sb || a.dataset.rk || a.dataset.pa || a.className) + '/' + (c.id || c.dataset.sb || c.dataset.rk || c.dataset.pa || c.className)); }
    return { bot: bot.map(e => ({ id: e.dataset.sb, w: word(e), ...box(e) })), rail: rail.map(e => ({ id: e.dataset.rk || e.dataset.pa, w: e.dataset.w || '', ...box(e) })),
      top: top.map(e => ({ id: e.id || e.dataset.lv || e.dataset.sw || '', w: word(e), ...box(e) })), count: (document.querySelector('#lyBot #sbCount') || {}).textContent || '',
      ov, out: all.filter(e => { const r = e.getBoundingClientRect(); return r.left < -0.5 || r.right > innerWidth + 0.5 || r.top < -0.5 || r.bottom > innerHeight + 0.5; }).map(e => e.id || e.className),
      clip: all.filter(e => e.scrollWidth > e.clientWidth + 2 && !/^(apBack|lyUnit)$/.test(e.id)).map(e => (e.id || e.dataset.sb || e.className) + ' ' + e.scrollWidth + '>' + e.clientWidth) };
  });
  // the bottom bar: Back, the count, Next, Clear (S12, Tim 10 Dec: the word Clear), Show answer, in that order on screen
  ok(L.bot.map(x => x.id).join() === 'back,next,clear,answer' && L.bot.every((x, i) => !i || x.l >= L.bot[i - 1].r - 0.5), `${tag}: the bottom bar reads Back, Next, Clear, Show answer, left to right (${L.bot.map(x => x.id)})`);
  ['Back', 'Next', 'Clear', 'Show answer'].forEach((w, i) => ok(L.bot[i] && L.bot[i].w === w, `${tag}: bottom bar button ${i + 1} reads ${w} (${L.bot[i] && L.bot[i].w})`));
  ok(/Slide \d+ of \d+/.test(L.count), `${tag}: the count between Back and Next (${L.count.replace(/\s+/g, ' ')})`);
  // the rail: the pens (Pen, Magic color), Board, zoom, Undo, Redo and Full screen, each with its word under it
  ok(L.rail.map(x => x.w).join() === 'Pointer,Pen,Highlight,Magic,Board,In,Out,Focus,Undo,Redo,Full screen', `${tag}: the rail reads Pointer, Pen, Highlight, Magic, Board, In, Out, Focus, Undo, Redo, Full screen (${L.rail.map(x => x.w)})`);
  // the top bar: Back to..., VIEW Slides | PDF | Both, TOOLS Number Fluency, Resources, Print, How this works, More; every button has a word
  ok(L.top.map(x => x.id).join() === 'apBack,lesson,nf,slides,pdf,both,apRes,apHdrPrint,apHl,lyHow,sbMoreBtn', `${tag}: top bar: Back, the VIEW switch (Slides | PDF | Both), the Lesson | Number Fluency switch (wave 3 puts it after Back), Resources, Print, the little highlight button (Ana, 28 Dec), How this works, More (${L.top.map(x => x.id)})`);
  ok(L.top.every(x => x.w.length > 1 || x.id === 'apHl') && /^Back to /.test(L.top[0].w), `${tag}: every top-bar button has a word; Back names its target (${L.top.map(x => x.w).join(' | ')})`);
  // big: the teaching buttons (bottom bar and rail) 44 px or more each way (the site's touch size; the old simple bar was
  // 48 px tall). The top bar's buttons are built 38-40 px tall in a 64 px bar (design 44a): kept at 38 px or more
  const small = [...L.bot, ...L.rail].filter(x => x.bh < 44 || x.bw < 44), smallTop = L.top.filter(x => x.bh < 38 || x.bw < 44);
  ok(!small.length, `${tag}: big (44 px+): the bottom bar and the rail (${small.map(x => x.id + ' ' + Math.round(x.bw) + 'x' + Math.round(x.bh)).join(', ') || 'all'})`);
  ok(!smallTop.length, `${tag}: the top bar's buttons 38 px+ tall, 44 px+ wide (${smallTop.map(x => x.id + ' ' + Math.round(x.bw) + 'x' + Math.round(x.bh)).join(', ') || 'all'})`);
  ok(!L.out.length, `${tag}: every button inside 1366 x 768 (${L.out.join(', ') || 'all'})`);
  ok(!L.ov.length, `${tag}: no two buttons overlap on the screen (${L.ov.join(', ') || 'none'})`);
  ok(!L.clip.length, `${tag}: nothing cut off: no button word clipped (${L.clip.join(', ') || 'none'})`);
}

async function lesson(b, slug, layout) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
  const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  const url = `http://localhost:${PORT}/lessons/${slug}/index.html?layout=${layout}&bar=simple`;
  await p.goto(url); await p.waitForFunction(() => window.AwsajBar && window.AwsajBar.ready && document.querySelector('#sbar .sb-b'), null, { timeout: 20000 });
  await p.waitForTimeout(800);
  const tag = `${slug} ${layout}`;
  const ly = await p.evaluate(() => document.documentElement.classList.contains('ly44'));
  const S = ly ? { pen: '#apPen [data-rk=pen]', point: '#apPen [data-rk=point]', mgcolor: '#apPen [data-rk=color]', fs: '#apPen [data-pa=fs]', pdf: '#aphdr [data-lv=pdf]', slides: '#aphdr [data-lv=slides]', view: '#aphdr .ly-view' }
    : { pen: '#sbar [data-sb=pen]', mgcolor: '#sbar [data-sb=mgcolor]', fs: '#sbar [data-sb=fs]', pdf: '#sbView [data-v=pdf]', slides: '#sbView [data-v=slides]', view: '#sbView' };
  if (layout === 'aplus') ok(ly, `${tag}: the A+ player opens in the one-top-bar layout (ly44)`);
  if (ly) await lyLayout(p, tag);
  // the 7 buttons: there, labeled, big, inside 1366 px, not overlapping; the old bar hidden
  const geo = await p.evaluate(() => {
    const bs = [...document.querySelectorAll('#sbar .sb-in > .sb-b:not([hidden])')].map(x => { const r = x.getBoundingClientRect(); return { id: x.dataset.sb || x.id, w: r.width, h: r.height, l: r.left, r: r.right, t: x.textContent.trim() }; });
    const old = document.querySelector(document.documentElement.classList.contains('aplus') ? '#apbar' : '#bar');
    return { bs, n0: document.querySelectorAll('#sbar .sb-in > .sb-b:not([hidden])').length, oldVis: old ? getComputedStyle(old).visibility : 'none', sw: document.querySelector('#sbar .sb-in').scrollWidth, cw: document.querySelector('#sbar').clientWidth };
  });
  if (!ly) {
    ok(geo.bs.length === 10, `${tag}: 10 buttons on the bar (Clear on the bar, S12) (${geo.bs.length})`);
    ok(await p.$$eval('#sbar #sbView [data-v]', x => x.map(b => b.textContent.trim()).join()) === 'Slides,PDF', `${tag}: the Slides | PDF switch is on the bar`);
    ['Full screen', 'Back', 'Next', 'Pen', 'Eraser', 'Magic color', 'Magic answer', 'Clear', 'Show answer', 'More'].forEach((w, i) => ok(geo.bs[i] && geo.bs[i].t === w, `${tag}: button ${i + 1} reads ${w} (${geo.bs[i] && geo.bs[i].t})`));
    ok(geo.bs.every(x => x.h >= 48 && x.l >= 0 && x.r <= 1366), `${tag}: big (48 px+) and inside 1366 px`);
    ok(geo.bs.every((x, i) => i === 0 || x.l >= geo.bs[i - 1].r - 0.5), `${tag}: no two buttons overlap`);
    ok(geo.sw <= geo.cw, `${tag}: nothing cut off`);
  }
  ok(geo.oldVis === 'hidden', `${tag}: the old bar is hidden (${geo.oldVis})`);
  // A+ top bar (old simple layout): Back, the title and Print only (the rest is in More). ly44: lyLayout checks its groups
  if (layout === 'aplus' && !ly) {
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
  if (!ly) for (const k of ['pen', 'eraser']) {
    await p.click(`#sbar [data-sb=${k}]`); await p.waitForTimeout(200);
    ok(await tool() === k && await p.$eval(`#sbar [data-sb=${k}]`, e => e.classList.contains('on')), `${tag}: ${k} on`);
    await p.click(`#sbar [data-sb=${k}]`); await p.waitForTimeout(200);
    ok(await tool() === 'point', `${tag}: ${k} tapped again -> pointer`);
  }
  else {
    // ly44: the rail's Pen turns the pen on and lights up; its tab opens its flyout (colours, size, Eraser, Clear);
    // the rail's Pointer goes back to the pointer. The Eraser is in the Pen's flyout; the Pointer ends it too
    await p.click(S.pen); await p.waitForTimeout(200);
    ok(await tool() === 'pen' && await p.$eval(S.pen, e => e.classList.contains('on')), `${tag}: pen on (the rail's Pen)`);
    await p.click('#apPen .ap-opt'); await p.waitForTimeout(200);
    ok(await p.evaluate(() => { const f = document.querySelector('#apPen .ap-fly'); return !!f && !f.hidden && !!f.querySelector('[data-pa=eraser]'); }), `${tag}: the Pen's tab opens its flyout, with the Eraser`);
    await p.click('#apPen .ap-fly [data-pa=eraser]'); await p.waitForTimeout(200);
    ok(await tool() === 'eraser' && await p.$eval(S.pen, e => e.classList.contains('on')), `${tag}: eraser on (from the Pen's flyout; the Pen stays lit)`);
    await p.click(S.point); await p.waitForTimeout(200);
    ok(await tool() === 'point' && await p.$eval(S.point, e => e.classList.contains('on')), `${tag}: the rail's Pointer -> pointer`);
    await p.click(S.pen); await p.waitForTimeout(150); await p.click(S.pen); await p.waitForTimeout(200);
    ok(await tool() === 'point', `${tag}: the Pen tapped again turns it off (Tim, 23 Dec)`);
  }
  // the keys still work and the bar (ly44: the rail) follows them
  await p.keyboard.press('p'); await p.waitForTimeout(250);
  ok(await p.$eval(S.pen, e => e.classList.contains('on')), `${tag}: P key -> Pen lights up`);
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
  // Tools is in More now (Tim, 5 Dec, night): Magic answer is the bar's own button to check here (ly44: it is in More as
  // "mgans", checked with every More item below)
  for (const id of (ly ? [] : ['mganswer'])) {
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
  if (ly) ok(menu.items.includes('mgans'), `${tag}: Magic answer is in More`);
  const SKIP = new Set(['colors', 'fs', 'sheet', 'guide', 'settings', 'lesson', 'fb', 'print', 'notes', 'big', 'stems', 'ican', 'sayit', 'regen']);   // (Full screen, Slides and PDF are on the bar now)   // these open dialogs or change the view: checked by click only
  // items added later with their own action and no old button (AwsajBar.add run: Board, M21; Stations timer): what they open
  const RUN = { group: { did: () => window.AwsajShort.on() || !!document.querySelector('#shStart, .sh-start'), undo: () => window.AwsajShort.setOn(false), what: 'starts the Group lesson' },
    tour: { did: () => { const t = document.getElementById('flTour'); return !!t && !t.hidden; }, undo: () => window.AwsajTour.stop(), what: 'starts the tour' },
    board: { did: () => !!(window.AwsajBoard && window.AwsajBoard.isOpen()), undo: () => window.AwsajBoard.close(), what: 'opens the blank board' },
    stimer: { did: () => { const T = window.AwsajStationTimer, P = document.getElementById('stPanel'); return !!T && T.state().shown && !!P && !P.hidden; },
      undo: () => { const c = document.querySelector('#stPanel [data-st-act=close]'); if (c) c.click(); else window.AwsajStationTimer.setVis('closed'); }, what: 'opens the Stations timer' } };
  const at = await p.evaluate(() => window.AwsajPlayer.nav.cur());
  for (const id of menu.items) {
    if (SKIP.has(id)) continue;
    if (await p.evaluate(i => { const N = window.AwsajPlayer.nav; if (N.cur() === i) return false; N.go(i); return true; }, at)) await p.waitForTimeout(400);      // the Group lesson goes to its first slide: back to this problem
    await p.evaluate(() => window.__hit.clear());
    if (await p.$eval('#sbMore', e => e.hidden)) await p.click('#sbMoreBtn');
    await p.click(`#sbMore [data-sb="${id}"]`); await p.waitForTimeout(200);
    if (RUN[id] && !(await p.evaluate(id => !!window.AwsajBar.el(id), id))) {
      ok(await p.evaluate(`(${RUN[id].did})()`), `${tag}: More > ${id} ${RUN[id].what}`);
      ok(await p.$eval('#sbMore', e => e.hidden), `${tag}: More closes after ${id}`);
      await p.evaluate(`(${RUN[id].undo})()`); await p.keyboard.press('Escape'); await p.waitForTimeout(200);
      ok(!(await p.evaluate(`(${RUN[id].did})()`)), `${tag}: ${id} closes again`);
      continue;
    }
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
  ok(!(await p.$('#sbMore [data-sb=mgcolor]')), `${tag}: Magic color is on the ${ly ? 'rail' : 'bar'}, not in More`);
  ok(!(await p.evaluate(() => /mg-color/.test(document.body.className))), `${tag}: Magic color is not the active tool on open`);
  await p.click(S.mgcolor); await p.waitForTimeout(300);
  ok(await p.evaluate(() => /mg-color/.test(document.body.className)) && await p.$eval(S.mgcolor, e => e.classList.contains('on')), `${tag}: Magic color turns on from the ${ly ? 'rail' : 'bar'}`);
  if (await p.evaluate(() => window.AwsajPlayer.probs().length > 1)) {
    const c = await p.evaluate(() => { const r = window.AwsajPlayer.probs()[0].getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
    await p.mouse.click(c[0], c[1]); await p.waitForTimeout(400);
    ok(!(await p.evaluate(() => window.AwsajPlayer.popOpen())), `${tag}: with Magic color on, a tap does not open the big view`);
  }
  if (await p.evaluate(() => /mg-color/.test(document.body.className))) { await p.evaluate(() => window.AwsajAplus && window.AwsajAplus.fly && window.AwsajAplus.fly(null)); await p.click(ly ? S.point : S.mgcolor); await p.waitForTimeout(300); }
  ok(!(await p.evaluate(() => /mg-color/.test(document.body.className))), `${tag}: Magic color off again`);
  // Slides | PDF (Tim, 5 Dec): the sheet's pages in the player, no new tab; the switch shows which is on
  const tabs0 = p.context().pages().length;
  await p.click(S.pdf); await p.waitForTimeout(1500);
  ok(await p.evaluate(() => window.AwsajPlayer.nav.mode()) === 'sheet' && p.context().pages().length === tabs0, `${tag}: PDF -> the sheet in the player (no new tab)`);
  ok(await p.$eval(S.pdf, e => e.classList.contains('on')) && await p.evaluate(() => { const s = document.getElementById('sheet'); return !!s && s.getClientRects().length > 0 && s.querySelectorAll('.spage, .page, canvas').length > 0; }), `${tag}: the PDF pages show in the stage`);
  ok(await p.$eval(S.view, e => !!e.offsetWidth) && await p.$eval(S.fs, e => !!e.offsetWidth), `${tag}: the switch and Full screen stay on screen in the PDF view`);
  await p.click(S.slides); await p.waitForTimeout(600);
  ok(await p.evaluate(() => window.AwsajPlayer.nav.mode()) === 'slides', `${tag}: Slides -> back to the slides`);
  ok(!(await p.$('#sbMore [data-sb=sheet]')) && !(await p.$('#sbMore [data-sb=fs]')) && !(await p.$('#sbMore [data-sb=pdf]')), `${tag}: Full screen, Slides and PDF are not in More`);
  // Full screen: the lesson in a NEW tab, which asks for one tap to go full screen
  await p.evaluate(() => { window.__opened = []; window.open = (u, t) => { window.__opened.push([u, t]); return null; }; });
  await p.click(S.fs);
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
  const pinned = await p.evaluate(() => ({ ids: [...document.querySelectorAll('#sbar .sb-b.pinned, #apPen > [data-sb]')].map(x => x.dataset.sb), sw: document.querySelector('#sbar .sb-in').scrollWidth, cw: document.querySelector('#sbar').clientWidth,
    r: Math.max(...[...document.querySelectorAll('#sbar .sb-b')].map(x => x.getBoundingClientRect().right)) }));
  ok(pinned.ids.join() === (ly ? 'xp' : 'hl,undo,xp'), `${tag}: 3 pins kept after reload (${pinned.ids})`);
  if (!ly) ok(pinned.sw <= pinned.cw && pinned.r <= 1366, `${tag}: with 3 pins nothing is cut off at 1366 px`);
  else ok(await p.evaluate(() => { const bs = [...document.querySelectorAll('#lyBot .sb-b, #lyBot #sbCount, #lyBot #lyUnit, #lyBot #coachBarF')].filter(x => x.offsetWidth).map(x => x.getBoundingClientRect());
    return bs.every(b => b.left >= 0 && b.right <= innerWidth + 0.5) && bs.every((a, i) => bs.every((c, j) => i === j || !(a.left < c.right - 1 && c.left < a.right - 1))); }),
    `${tag}: with 3 pins nothing is cut off or overlapping in the bottom bar at 1366 px`);
  await p.evaluate(() => window.__hit = new Set()); await p.evaluate(() => document.addEventListener('click', e => window.__hit.add(e.target), true));
  await p.click(ly ? '#apPen [data-rk=hl]' : '#sbar [data-sb=hl]'); await p.waitForTimeout(200);
  ok(await tool() === 'hl', `${tag}: pinned Highlight works`);
  await p.click('#sbMoreBtn'); await p.click('#sbReset'); await p.keyboard.press('Escape'); await p.waitForTimeout(200);
  // Reset puts back the buttons the bar had at the start (classic: the 10 since Clear joined the bar, S12; ly44: Back, Next, Clear, Show answer)
  const nNow = await p.$$eval('#sbar .sb-in > .sb-b:not([hidden])', x => x.length);
  ok(await p.$$eval('#sbar .sb-b.pinned, #apPen > [data-sb]', x => x.length) === 0 && nNow === geo.n0 && nNow === (ly ? 4 : 10), `${tag}: Reset -> the ${geo.n0} again (${nNow})`);
  ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 2).join(' | ')})`);
  await ctx.close();
}

(async () => {
  const b = await chromium.launch();
  for (const slug of SLUGS) for (const lay of ['aplus', 'classic']) {
    try { await lesson(b, slug, lay); } catch (e) { fails++; console.log('  FAIL', slug, lay, e.message.split('\n')[0]); }
    console.log(`${slug} ${lay}: ${passes} pass, ${fails} fail so far`);
  }
  // the old bar is still there when the address asks for it
  const p = await b.newPage(); await p.goto(`http://localhost:${PORT}/lessons/${SLUGS[0]}/index.html?layout=classic&bar=full`); await p.waitForTimeout(1500);
  ok(!(await p.$('#sbar')) && await p.$eval('#bar', e => getComputedStyle(e).visibility) === 'visible', '?bar=full keeps the old bar');
  await b.close();
  console.log(`simplify_bar: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
