/* Playwright check + screenshots for mockups A, B, C.
   node lessons/_kit/handoff/fable/mockups/test_mockups.js            (all options, both sizes, writes screens/*.png)
   PLAYWRIGHT=/path/to/playwright node ... if 'playwright' is not resolvable from here.
   Checks: no console errors; the whole current problem is on screen and not covered by any bar, dock, tool window,
   guide or palette (after every step); view switches and tool moves animate (150-250 ms); the decimal grid opens in
   tenths from the problem and remembers a change; the base-ten mat opens with the problem's 500; pen, magic colour and
   magic answer change the page; the close button is always on screen; menu, print checklist and feedback open. */
const path = require('path');
let pw; try { pw = require(process.env.PLAYWRIGHT || 'playwright'); } catch (e) { pw = require('/opt/node-tools/node_modules/playwright'); }
const DIR = __dirname, SHOTS = path.join(DIR, 'screens');
const SIZES = [[1920, 1080], [1366, 768]];
const OPT = {
  a: { best: '#barBest .tool-btn', chrome: ['#hdr', '#bar', '#guide:not(.hidden)', '#tray.on', '#penPop.on', '#toolsPop.on'], pen: ['[data-ink=pen]'], magic: ['[data-ink=magic]'], answer: ['[data-ink=answer]'], pointer: ['[data-ink=pointer]'], guide: '#gMore', menu: '#menuBtn', menuOpen: '#drawer.on', menuClose: '#drawerX' },
  b: { best: '#gBest .tool-btn', chrome: ['#rail', '#tabs', '#guide', '#dock.on', '#ftb', '#fly.on'], pen: ['#ftb [data-ink=pen]'], magic: ['#ftb [data-ink=magic]'], answer: ['#ftb [data-ink=answer]'], pointer: ['#ftb [data-ink=pointer]'], guide: '#gChips .pill', menu: '#lessonBtn', menuOpen: '.modal-bg', menuClose: '.modal [data-close]' },
  c: { best: '#best .tool-btn', chrome: ['#where', '#views', '#mode.on', '#best:not(.off)', '#split.on', '#wh'], pen: ['#fab', '.pi[title=Pen]'], magic: ['#fab', '.pi[title="Magic colour"]'], answer: ['#fab', '.pi[title="Magic answer"]'], pointer: ['#mode [data-ptr]'], guide: '#whMore', menu: '#where', menuOpen: '.modal-bg', menuClose: '.modal [data-close]' },
};
let fails = 0;
const ok = (c, msg) => { if (!c) { fails++; console.log('  FAIL', msg); } };

async function visible(p, o, label) {
  // the problem's screen rect vs the window and every visible piece of chrome / floating tool
  const r = await p.evaluate((chrome) => {
    const M = window.Mock, vp = M.vp.getBoundingClientRect(), pr = M.problemScreenRect();
    const P = { x: vp.left + pr.x, y: vp.top + pr.y, w: pr.w, h: pr.h };
    const hits = [];
    const els = chrome.flatMap(s => [...document.querySelectorAll(s)]).concat([...document.querySelectorAll('#floatLayer .tw')]);
    els.forEach(e => {
      const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < .05) return;
      const b = e.getBoundingClientRect(); if (!b.width || !b.height) return;
      const ix = Math.min(P.x + P.w, b.right) - Math.max(P.x, b.left), iy = Math.min(P.y + P.h, b.bottom) - Math.max(P.y, b.top);
      if (ix > 1 && iy > 1) hits.push((e.id || e.className) + ` ${Math.round(ix)}x${Math.round(iy)}`);
    });
    return { P, hits, inWin: P.x >= -1 && P.y >= -1 && P.x + P.w <= innerWidth + 1 && P.y + P.h <= innerHeight + 1 };
  }, OPT[o].chrome);
  ok(r.inWin, `${label}: problem off screen ${JSON.stringify(r.P)}`);
  ok(!r.hits.length, `${label}: problem covered by ${r.hits.join(', ')}`);
  ok(r.P.w > 280, `${label}: problem too small (${Math.round(r.P.w)} px wide)`);
}
async function closeOnScreen(p, label) {
  const bad = await p.evaluate(() => [...document.querySelectorAll('.tw [data-w=x]')].filter(b => { const r = b.getBoundingClientRect(); return r.left < 0 || r.top < 0 || r.right > innerWidth || r.bottom > innerHeight || r.width < 44; }).length);
  ok(!bad, `${label}: a tool's close button is off screen or too small`);
}
async function seq(p, sels) { for (const s of sels) { await p.click(s, { timeout: 4000 }); await p.waitForTimeout(260); } }
const settle = p => p.waitForTimeout(420);

async function run(o, W, H) {
  const label = `${o.toUpperCase()} ${W}x${H}`;
  console.log(label);
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  const errs = [];
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  p.on('pageerror', e => errs.push(e.message));
  const shot = async name => { await settle(p); await p.screenshot({ path: path.join(SHOTS, `${o.toUpperCase()}-${W}-${name}.png`) }); };
  const big = W === 1920;
  await p.goto('file://' + path.join(DIR, `${o}.html`) + '#l=g4&p=0&v=slides');
  await p.waitForFunction(() => document.body.classList.contains('ready'));
  await settle(p);
  await visible(p, o, label + ' start');
  if (big) await shot('slides');

  // best tool: the decimal grid opens in tenths, from the problem
  await p.click(OPT[o].best); await settle(p);
  let st = await p.evaluate(() => { const w = Mock.wins[0]; return w && { k: w.k, unit: w.st.unit, n: w.st.n, docked: w.docked }; });
  ok(st && st.k === 'decgrid' && st.unit === 'tenths' && st.n === 7, `${label}: decimal grid should open in tenths with 7 shaded, got ${JSON.stringify(st)}`);
  await visible(p, o, label + ' tool docked'); await closeOnScreen(p, label);
  if (big) await shot('tool-docked');

  // view switch: animated, same problem in focus
  await p.click(o === 'c' ? '.vbtn[data-v=sheet]' : '#views [data-v=sheet]');
  const dur = await p.evaluate(() => getComputedStyle(Mock.surf.sheet.host).transitionDuration);
  ok(/0\.24s|240ms/.test(dur), `${label}: view switch should animate 240 ms, got ${dur}`);
  await settle(p);
  await visible(p, o, label + ' sheet');
  await shot('sheet-tool');

  // remember: change to hundredths, close, reopen -> hundredths
  await p.click('.tw [data-act=unit][data-v=hundredths]'); await p.waitForTimeout(200);
  await p.click('.tw [data-w=x]'); await settle(p);
  await p.click(OPT[o].best); await settle(p);
  st = await p.evaluate(() => Mock.wins[0] && Mock.wins[0].st.unit);
  ok(st === 'hundredths', `${label}: the decimal grid should remember hundredths, got ${st}`);
  await p.click('.tw [data-act=unit][data-v=tenths]'); await p.waitForTimeout(200);

  // PDF + float the tool: the problem moves out of its way
  await p.click(o === 'c' ? '.vbtn[data-v=pdf]' : '#views [data-v=pdf]'); await settle(p);
  await visible(p, o, label + ' pdf');
  await p.click('.tw [data-w=dock]'); await settle(p);
  ok(await p.evaluate(() => !Mock.wins[0].docked), `${label}: tool should float after ⇱`);
  await visible(p, o, label + ' pdf floating'); await closeOnScreen(p, label + ' floating');
  if (big) await shot('pdf-floating');
  // drag by the title bar: moves, never resizes
  const before = await p.evaluate(() => { const r = document.querySelector('#floatLayer .tw').getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; });
  await p.mouse.move(before[0] + 120, before[1] + 30); await p.mouse.down();
  for (let i = 1; i <= 10; i++) { await p.mouse.move(before[0] + 120 - i * 40, before[1] + 30 - i * 3); await p.waitForTimeout(16); }
  await p.mouse.up(); await settle(p);
  const after = await p.evaluate(() => { const r = document.querySelector('#floatLayer .tw').getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; });
  ok(Math.abs(after[2] - before[2]) < 1 && Math.abs(after[3] - before[3]) < 1, `${label}: dragging changed the size ${before} -> ${after}`);
  ok(Math.abs(after[0] - before[0]) > 100, `${label}: dragging did not move the window`);
  await visible(p, o, label + ' after drag'); await closeOnScreen(p, label + ' after drag');
  // resize from the corner
  const g = await p.evaluate(() => { const r = document.querySelector('#floatLayer .tw .tw-grip').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
  await p.mouse.move(g[0], g[1]); await p.mouse.down(); await p.mouse.move(g[0] + 60, g[1] + 20, { steps: 6 }); await p.mouse.up(); await settle(p);
  const sized = await p.evaluate(() => document.querySelector('#floatLayer .tw').getBoundingClientRect().width);
  ok(sized > after[2] + 20 || after[0] + after[2] >= W - 10, `${label}: corner grip did not resize`);
  await visible(p, o, label + ' after resize');
  await p.click('.tw [data-w=dock]'); await settle(p);
  await visible(p, o, label + ' re-docked');

  // pen + magic on the sheet
  await p.click(o === 'c' ? '.vbtn[data-v=sheet]' : '#views [data-v=sheet]'); await settle(p);
  const box = await p.evaluate(() => { const M = Mock, vp = M.vp.getBoundingClientRect(), r = M.problemScreenRect(); return { x: vp.left + r.x, y: vp.top + r.y, w: r.w, h: r.h }; });
  await seq(p, OPT[o].pen); await settle(p);
  await visible(p, o, label + ' pen palette');
  const b2 = await p.evaluate(() => { const M = Mock, vp = M.vp.getBoundingClientRect(), r = M.problemScreenRect(); return { x: vp.left + r.x, y: vp.top + r.y, w: r.w, h: r.h }; });
  await p.mouse.move(b2.x + b2.w * .3, b2.y + b2.h * .8); await p.mouse.down();
  for (let i = 1; i <= 12; i++) { await p.mouse.move(b2.x + b2.w * (.3 + i * .03), b2.y + b2.h * (.8 - (i % 4) * .02)); await p.waitForTimeout(10); }
  await p.mouse.up();
  const ink = await p.evaluate(() => Mock.surf.sheet.ink.querySelectorAll('path').length);
  ok(ink >= 1, `${label}: pen stroke not drawn`);
  await seq(p, OPT[o].magic);
  // tap a picture part (an svg shape inside the current problem)
  const shape = await p.evaluate(() => {
    const S = Mock.surf.sheet, M = Mock, vp = M.vp.getBoundingClientRect(), r = M.problemScreenRect();
    const P = { l: vp.left + r.x, t: vp.top + r.y, r: vp.left + r.x + r.w, b: vp.top + r.y + r.h };
    const el = [...S.content.querySelectorAll('rect,polygon,circle')].find(e => { const b = e.getBoundingClientRect(); return b.width > 8 && b.height > 8 && b.left > P.l && b.right < P.r && b.top > P.t && b.bottom < P.b; });
    if (!el) return null; const b = el.getBoundingClientRect(); return [b.left + b.width / 2, b.top + b.height / 2];
  });
  if (shape) { await p.mouse.click(shape[0], shape[1]); await p.waitForTimeout(200); }
  const filled = await p.evaluate(() => Mock.surf.sheet.content.querySelectorAll('[data-mgfill]').length);
  ok(filled >= 1, `${label}: magic colour did not fill a shape`);
  await seq(p, OPT[o].answer);
  const ab = await p.evaluate(() => { const b = [...Mock.surf.sheet.content.querySelectorAll('.box[data-an]')].find(x => { const r = x.getBoundingClientRect(); return r.width > 10 && r.top > 0 && r.bottom < innerHeight && r.left > 0 && r.right < innerWidth; }); if (!b) return null; const r = b.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
  if (ab) await p.mouse.click(ab[0], ab[1]); else await p.mouse.click(b2.x + b2.w / 2, b2.y + b2.h / 2);
  await p.waitForTimeout(200);
  const shown = await p.evaluate(() => Mock.surf.sheet.content.querySelectorAll('[data-mgshown], .mgans').length);
  ok(shown >= 1, `${label}: magic answer did not show an answer`);
  await visible(p, o, label + ' magic');
  if (!big) await shot('pen-magic');
  await seq(p, OPT[o].pointer); await settle(p);

  // guide open: one guide, problem still whole
  await p.click(OPT[o].guide); await settle(p);
  ok(await p.evaluate(() => document.querySelectorAll('#guide, #wh').length === 1), `${label}: there should be exactly one guide`);
  await visible(p, o, label + ' guide open');
  if (big) await shot('guide-open');
  await p.click(OPT[o].guide); await settle(p);

  // G2: the base-ten mat opens with 500; next problem keeps the problem whole
  await p.evaluate(() => Mock.setLesson(0, 1)); await settle(p);
  await p.click(OPT[o].best); await settle(p);
  st = await p.evaluate(() => { const w = Mock.wins.find(w => w.k === 'base10'); return w && [w.st.h, w.st.t, w.st.o]; });
  ok(st && st[0] === 5, `${label}: base-ten mat should open with 5 hundreds, got ${st}`);
  await visible(p, o, label + ' G2 tool');
  for (let i = 0; i < 3; i++) { await p.keyboard.press('ArrowRight'); await settle(p); await visible(p, o, label + ' next ' + i); }
  await p.keyboard.press('1'); await settle(p); await visible(p, o, label + ' slides again');

  // menu, print checklist, feedback
  await p.click(OPT[o].menu); await settle(p);
  ok(await p.$(OPT[o].menuOpen) !== null, `${label}: menu did not open`);
  await p.click(OPT[o].menuClose); await settle(p);
  await p.evaluate(() => Mock.print()); await settle(p);
  await p.click('[data-pre=lesson]'); ok(await p.evaluate(() => document.querySelectorAll('[data-p]:checked').length === 1), `${label}: print preset "Lesson only"`);
  await p.click('.modal [data-close]'); await settle(p);
  await p.click('.tw [data-w=fb]'); await settle(p);
  ok(await p.evaluate(() => /Base-ten mat|Decimal grid|Number line/.test(document.querySelector('.fb-about')?.textContent || '')), `${label}: feedback should name the tool`);
  await p.click('.modal [data-close]');

  // touch targets: every visible button at least 44 px (the design aims for 56)
  const small = await p.evaluate(() => [...document.querySelectorAll('button')].filter(b => { const r = b.getBoundingClientRect(); const cs = getComputedStyle(b); return r.width > 0 && cs.visibility !== 'hidden' && +cs.opacity > .1 && !b.closest('#mockSwitch') && (r.width < 44 || r.height < 44); }).map(b => (b.id || b.className || b.textContent).slice(0, 20)));
  ok(!small.length, `${label}: small buttons ${small.join(' | ')}`);
  ok(!errs.length, `${label}: console errors ${errs.join(' | ')}`);
  await b.close();
}
(async () => {
  const only = process.argv[2];
  for (const o of ['a', 'b', 'c']) { if (only && only !== o) continue; for (const [W, H] of SIZES) await run(o, W, H); }
  console.log(fails ? `${fails} FAILED` : 'ALL PASSED');
  process.exit(fails ? 1 : 0);
})();
