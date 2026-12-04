/* Playwright check + screenshots for mockups A, A+, B and C.
   node lessons/_kit/handoff/fable/mockups/test_mockups.js            (all options, both sizes)
   node lessons/_kit/handoff/fable/mockups/test_mockups.js a2         (one option: a, a2, b or c)
   SHOTS=1 node ...   also writes the A, B, C screenshots (screens/*.jpg); A+ always writes its own (screens/a2-*.jpg)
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
  const shot = async name => { await settle(p); if (process.env.SHOTS) await jpg(p, `${o.toUpperCase()}-${W}-${name}`); };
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
  await p.evaluate(() => Mock.setLesson(0, Mock.D.lessons[0].problems.findIndex(x => x.label === 'I Do 1'))); await settle(p);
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

/* ================================================================== A+ (a2.html): calm stage with tabs */
const fs = require('fs');
// a screenshot as jpg (~80 %), at most 300 KB: lower quality, then 1 px per CSS px if it is still too big
async function jpg(p, name) {
  const file = path.join(SHOTS, name + '.jpg');
  for (const o of [{ quality: 80 }, { quality: 68 }, { quality: 80, scale: 'css' }, { quality: 62, scale: 'css' }]) {
    await p.screenshot(Object.assign({ path: file, type: 'jpeg' }, o));
    if (fs.statSync(file).size <= 300 * 1024) break;
  }
  return file;
}
OPT.a2 = { chrome: ['#hdr', '#bar', '#deck', '#stageTool.on', '#cam.on', '#penPop.on', '#toolsPop.on'] };
const A2SHOTS = [];
async function a2page(W, H, theme, hash = '#l=g4&p=0&v=slides', ctxIn) {
  const b = ctxIn ? null : await pw.chromium.launch();
  const ctx = ctxIn || await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 2, colorScheme: theme });
  const p = await ctx.newPage();
  p.errs = [];
  p.on('console', m => { if (m.type() === 'error') p.errs.push(m.text()); });
  p.on('pageerror', e => p.errs.push(e.message));
  await p.goto('file://' + path.join(DIR, 'a2.html') + hash);
  await p.waitForFunction(() => document.body.classList.contains('ready'));
  await settle(p);
  return { b, ctx, p };
}
const st = p => p.evaluate(() => ({ tabs: Mock.deck.tabs.map(t => t.id), active: Mock.deck.active, stage: Mock.deck.stage, prob: Mock.st.prob, cell: Mock.st.cell, free: Mock.st.free, view: Mock.st.view,
  deckW: document.querySelector('#deck').getBoundingClientRect().width, ins: Object.assign({}, Mock.insets),
  wins: Mock.wins.map(w => ({ k: w.k, docked: w.docked, unit: w.st.unit, n: w.st.n, shown: w.st.shown })) }));
const box = (p, sel) => p.evaluate(s => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; }, sel);
const tabSel = id => `#tabs .tab[data-id="${id}"]:not(.closing)`;
async function drag(p, from, to, steps = 12) {
  await p.mouse.move(from[0], from[1]); await p.mouse.down();
  for (let i = 1; i <= steps; i++) { await p.mouse.move(from[0] + (to[0] - from[0]) * i / steps, from[1] + (to[1] - from[1]) * i / steps); await p.waitForTimeout(16); }
  await p.mouse.up();
}
async function headDrag(p, k, to) {
  const hb = await p.evaluate(k => { const w = Mock.wins.find(x => x.k === k), r = w.el.querySelector('.tw-head').getBoundingClientRect(); return [r.left + 80, r.top + r.height / 2]; }, k);
  await drag(p, hb, to, 16); await settle(p);
}
async function noHScroll(p, label) {
  const r = await p.evaluate(() => ({ d: document.documentElement.scrollWidth - innerWidth, b: document.body.scrollWidth - innerWidth, m: document.querySelector('#main').scrollLeft + document.querySelector('#main').scrollTop }));
  ok(r.d <= 0 && r.b <= 0 && r.m === 0, `${label}: horizontal scroll ${JSON.stringify(r)}`);
}
// WCAG AA for the text of the player chrome, the deck and the tool windows (not the slide / sheet content)
async function contrast(p, label) {
  const bad = await p.evaluate(() => {
    const rgba = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return [0, 0, 0, 0]; const v = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); return [v[0], v[1], v[2], v[3] == null ? 1 : v[3]]; };
    const over = (f, b) => [0, 1, 2].map(i => f[i] * f[3] + b[i] * (1 - f[3])).concat(1);
    const lum = c => { const a = c.slice(0, 3).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * a[0] + 0.7152 * a[1] + 0.0722 * a[2]; };
    const bgOf = el => { const st = []; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const c = rgba(getComputedStyle(e).backgroundColor); if (c[3] > 0) { st.push(c); if (c[3] >= 1) break; } }
      let b = rgba(getComputedStyle(document.body).backgroundColor); if (b[3] < 1) b = [255, 255, 255, 1];
      for (let i = st.length - 1; i >= 0; i--) b = over(st[i], b); return b; };
    const out = [];
    document.querySelectorAll('#hdr *, #bar *, #deck *, #stageTool *, #cam *, #floatLayer *, .pop.on *, .modal *').forEach(el => {
      if (el.closest('svg') || el.closest('#mockSwitch')) return;
      const txt = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
      if (!/[A-Za-z0-9]/.test(txt)) return;
      const cs = getComputedStyle(el), r = el.getBoundingClientRect();
      if (!r.width || cs.visibility === 'hidden' || el.closest('[disabled],.planned,[hidden]')) return;
      let op = 1; for (let e = el; e; e = e.parentElement) { const o = +getComputedStyle(e).opacity; op *= o; }
      if (op < 0.6) return; // fading in or out
      const bg = bgOf(el), fg = rgba(cs.color); fg[3] *= op;
      const f = over(fg, bg), L1 = lum(f), L2 = lum(bg), cr = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
      const fs = parseFloat(cs.fontSize), big = fs >= 24 || (fs >= 18.66 && +cs.fontWeight >= 700);
      if (cr < (big ? 3 : 4.5)) out.push(`${(el.id || el.className || el.tagName).toString().slice(0, 24)} "${txt.slice(0, 18)}" ${cr.toFixed(2)}`);
    });
    return [...new Set(out)].slice(0, 12);
  });
  ok(!bad.length, `${label}: low contrast ${bad.join(' | ')}`);
}
async function smallButtons(p, label) {
  const small = await p.evaluate(() => [...document.querySelectorAll('button, .tab')].filter(b => { const r = b.getBoundingClientRect(); const cs = getComputedStyle(b); return r.width > 0 && cs.visibility !== 'hidden' && +cs.opacity > .1 && !b.closest('#mockSwitch,#zones') && (r.width < 44 || r.height < 44); }).map(b => (b.id || b.className || b.textContent).toString().slice(0, 20)));
  ok(!small.length, `${label}: small buttons ${small.join(' | ')}`);
  const tabs = await p.evaluate(() => [...document.querySelectorAll('#tabs .tab:not(.closing)')].filter(t => t.getBoundingClientRect().height < 56).length);
  ok(!tabs, `${label}: tabs under 56 px tall`);
}
const shotA2 = async (p, name) => { await settle(p); A2SHOTS.push(path.basename(await jpg(p, 'a2-' + name))); };

// the main flow, at both sizes and in both themes
async function runA2(W, H, theme) {
  const label = `A+ ${W}x${H} ${theme}`;
  console.log(label);
  const { b, ctx, p } = await a2page(W, H, theme);
  const V = l => visible(p, 'a2', `${label} ${l}`);
  ok(await p.evaluate(() => document.documentElement.dataset.theme) === theme, `${label}: theme should follow the device (${theme})`);
  await V('start');
  // guide tab: teacher wording
  let s = await st(p);
  ok(s.tabs.slice(0, 3).join() === 'guide,support,contents' && s.active === 'guide', `${label}: pinned tabs + Guide active ${JSON.stringify(s.tabs)}`);
  ok(await p.evaluate(() => { const g = document.querySelector('.pane[data-id=guide].on .g-say'); return !!g && g.textContent.length > 10; }), `${label}: the Guide shows the Say line`);
  const dur = await p.evaluate(() => getComputedStyle(document.querySelector('#deck')).transitionDuration);
  ok(/0\.22s/.test(dur), `${label}: the deck should animate 220 ms, got ${dur}`);
  if (W === 1920 && theme === 'light') await shotA2(p, '1920-light-guide');
  // support tab
  await p.click(tabSel('support')); await settle(p);
  ok(await p.evaluate(() => !!document.querySelector('.pane[data-id=support].on .support')), `${label}: Support tab shows the support card`);
  // tool 1: the decimal grid opens in its tab, in tenths from the problem
  await p.click('#barBest .tool-btn'); await settle(p);
  s = await st(p);
  const dg = s.wins.find(w => w.k === 'decgrid');
  ok(s.active === 'tool:decgrid' && dg && dg.docked && dg.unit === 'tenths' && dg.n === 7 && !s.stage, `${label}: decimal grid in its tab, tenths, 7 ${JSON.stringify(s)}`);
  ok(await p.evaluate(() => { const c = document.querySelector('.pane[data-id="tool:decgrid"].on .tw-ctl'), b = document.querySelector('.pane[data-id="tool:decgrid"].on .tw-body'); return c && b && c.getBoundingClientRect().top < b.getBoundingClientRect().top; }), `${label}: tenths/hundredths toggle at the top`);
  await p.click('.pane[data-id="tool:decgrid"] [data-act=unit][data-v=hundredths]'); await p.waitForTimeout(150);
  await p.click(tabSel('tool:decgrid') + ' .tx'); await settle(p);
  ok(!(await st(p)).tabs.includes('tool:decgrid'), `${label}: ✕ closes the tool tab`);
  await p.click('#barBest .tool-btn'); await settle(p);
  ok((await st(p)).wins.find(w => w.k === 'decgrid').unit === 'hundredths', `${label}: decimal grid remembers hundredths`);
  await p.click('.pane[data-id="tool:decgrid"] [data-act=unit][data-v=tenths]'); await p.waitForTimeout(150);
  // tool 2: the number line opens as a band under the problem
  await p.click('#barBest .tool-btn:nth-child(2)'); await settle(p);
  s = await st(p);
  ok(s.stage === 'numberline' && await p.evaluate(() => !!document.querySelector('#stageTool.on.e-bottom .tw[data-k=numberline]')), `${label}: number line as a band at the bottom`);
  await V('band');
  // tool 3: the base-ten mat takes a split; the number line goes back into its tab (shadow memory kept)
  await p.click('#allTools'); await settle(p);
  await p.click('#toolsPop [data-tool*=\'"base10"\']'); await settle(p);
  s = await st(p);
  ok(s.stage === 'base10' && s.tabs.filter(t => t.startsWith('tool:')).length === 3, `${label}: base-ten mat split, 3 tool tabs ${JSON.stringify(s.tabs)}`);
  const ex = await p.evaluate(() => { const w = Mock.wins.find(x => x.k === 'base10'); return { v: w.st.h * 100 + w.st.t * 10 + w.st.o, src: w.el.querySelector('.tw-src').textContent }; });
  ok(ex.v > 0 && /Example to start/.test(ex.src) && !/From the problem: 0/.test(ex.src), `${label}: base-ten mat from the toolbox opens on a labelled example ${JSON.stringify(ex)}`);
  ok(await p.evaluate(() => document.querySelector('#tabs .tab[data-id="tool:numberline"]').classList.contains('tucked')), `${label}: number line tucked (↗)`);
  await V('split');
  if (W === 1366 && theme === 'light') await shotA2(p, '1366-light-tabs');
  // switch tabs
  await p.click(tabSel('guide')); await settle(p);
  await p.click(tabSel('tool:decgrid')); await settle(p);
  ok(await p.evaluate(() => Mock.deck.active === 'tool:decgrid' && document.querySelector('.pane[data-id="tool:decgrid"]').classList.contains('on') && document.querySelectorAll('.pane[data-id="tool:decgrid"] .tw-body rect').length >= 10), `${label}: switch to the decimal grid tab`);
  if (W === 1920 && theme === 'dark') await shotA2(p, '1920-dark-tools');
  // tucked number line: one tap sends it back out to its band (and the base-ten mat goes into its tab)
  await p.click(tabSel('tool:numberline')); await settle(p);
  s = await st(p);
  ok(s.stage === 'numberline', `${label}: tap ↗ tab: number line back to its band, got ${s.stage}`);
  await V('band again');
  // pop out (⇱) + drag back onto the deck = re-tab
  await p.click('#stageTool .tw [data-w=dock]'); await settle(p);
  s = await st(p);
  ok(s.wins.find(w => w.k === 'numberline').docked === false && !s.stage, `${label}: number line floats after ⇱`);
  ok(await p.evaluate(() => document.querySelector('#tabs .tab[data-id="tool:numberline"]').classList.contains('shadow')), `${label}: floating tool leaves a shadow tab`);
  await V('floating'); await closeOnScreen(p, label + ' floating');
  const tb = await box(p, '#tabbar');
  await headDrag(p, 'numberline', [tb.x + tb.w / 2, tb.y + 30]);
  s = await st(p);
  ok(s.wins.find(w => w.k === 'numberline').docked === true && s.active === 'tool:numberline' && !s.stage, `${label}: dragged onto the deck = back in its tab ${JSON.stringify(s.wins)}`);
  await V('re-tabbed');
  // collapse to a rail, expand
  await p.click('#collapseBtn'); await settle(p);
  s = await st(p);
  ok(Math.abs(s.deckW - 76) < 2 && s.ins.right === 76, `${label}: folded deck is a 76 px rail, got ${s.deckW}`);
  await V('collapsed');
  await p.click('#collapseBtn'); await settle(p);
  // resize the deck by its edge
  const w0 = (await st(p)).deckW, e0 = await box(p, '#deckEdge');
  await drag(p, [e0.x + e0.w / 2, e0.y + e0.h / 2], [e0.x + e0.w / 2 - 120, e0.y + e0.h / 2]); await settle(p);
  s = await st(p);
  ok(Math.abs(s.deckW - w0 - 120) < 6 && Math.abs(s.ins.right - s.deckW) < 2, `${label}: deck resized ${w0} -> ${s.deckW}`);
  await V('resized');
  // problem change: open tools reload with the new problem's values, with a note
  await p.click(tabSel('tool:decgrid')); await settle(p);
  await p.keyboard.press('ArrowRight'); await settle(p);
  s = await st(p);
  ok(s.wins.find(w => w.k === 'decgrid').n === 3, `${label}: decimal grid reloads with 0.3 on We Do 1`);
  ok(await p.evaluate(() => /We Do 1/.test((document.querySelector('.tw[data-k=decgrid] .tw-note') || {}).textContent || '')), `${label}: "updated to We Do 1" note`);
  ok(await p.evaluate(() => /We Do 1/.test(document.querySelector('.pane[data-id=guide] .g-top').textContent)), `${label}: the Guide follows the problem`);
  await V('next problem');
  // views: tabs and the stage tool stay; the problem stays whole
  await p.click(tabSel('tool:numberline')); await settle(p);
  await p.click(tabSel('tool:numberline') + ' .tpl'); await settle(p); // ⤢: bigger, back to its band
  for (const v of ['sheet', 'pdf', 'slides']) {
    await p.click(`#views [data-v=${v}]`); await settle(p);
    s = await st(p);
    ok(s.view === v && s.stage === 'numberline' && s.tabs.length >= 6, `${label}: ${v}: tabs and band stay ${JSON.stringify(s)}`);
    await V(v);
    if (v === 'sheet' && W === 1366 && theme === 'dark') await shotA2(p, '1366-dark-sheet');
  }
  await noHScroll(p, label); await contrast(p, label); await smallButtons(p, label);
  const cover = await p.evaluate(() => {
    const m = document.querySelector('#mockSwitch').getBoundingClientRect(), hit = r => r.width && Math.min(m.right, r.right) - Math.max(m.left, r.left) > 0 && Math.min(m.bottom, r.bottom) - Math.max(m.top, r.top) > 0;
    return [...document.querySelectorAll('#hdr .ttl, button, .tab')].filter(e => !e.closest('#mockSwitch') && hit(e.getBoundingClientRect())).map(e => e.id || e.className);
  });
  ok(!cover.length, `${label}: the mockup switcher covers ${cover.join(', ')}`);
  const cut = await p.evaluate(() => [...document.querySelectorAll('#tabs .tab:not(.closing)')].filter(t => {
    const r = t.getBoundingClientRect(), i = t.querySelector('.ti').getBoundingClientRect(), n = t.querySelector('.tn'), nr = n.getBoundingClientRect();
    const box = t.parentNode.getBoundingClientRect();
    if (r.right <= box.left || r.left >= box.right) return false; // scrolled out of view: listed under ▾
    return i.left < r.left - 1 || i.right > r.right + 1 || nr.left < r.left - 1 || (n.scrollWidth > n.clientWidth + 1 && getComputedStyle(n).textOverflow !== 'ellipsis');
  }).map(t => t.dataset.id));
  ok(!cut.length, `${label}: tab icons / names cut ${cut.join(', ')}`);
  // dark mode toggle: remembered over a reload, with the tabs and the width
  const before = await st(p);
  await p.click('#themeBtn'); await settle(p);
  const other = theme === 'dark' ? 'light' : 'dark';
  ok(await p.evaluate(() => document.documentElement.dataset.theme) === other, `${label}: ☾/☀ switches the theme`);
  await contrast(p, label + ' toggled');
  await p.reload(); await p.waitForFunction(() => document.body.classList.contains('ready')); await settle(p);
  const after = await st(p);
  ok(await p.evaluate(() => document.documentElement.dataset.theme) === other, `${label}: theme remembered`);
  ok(after.tabs.join() === before.tabs.join() && Math.abs(after.deckW - before.deckW) < 2 && after.stage === before.stage, `${label}: tabs / width / stage remembered ${before.tabs} ${before.deckW} -> ${after.tabs} ${after.deckW}`);
  await V('after reload');
  await p.click('#themeBtn'); await settle(p);
  // Settings has the theme + dim slides
  await p.click('#menuBtn'); await settle(p); await p.click('#drawer [data-cmd=settings]'); await settle(p);
  ok(await p.evaluate(() => document.querySelectorAll('.modal [data-th]').length === 3 && !!document.querySelector('.modal [data-dim]')), `${label}: Settings has Theme and Dim slides`);
  await p.click('.modal [data-close]'); await settle(p);
  ok(!p.errs.length, `${label}: console errors ${p.errs.join(' | ')}`);
  await b.close();
}

// tool placements, docking, shadow tabs, Tidy, the cap of 5, Contents, slide focus, the page camera
async function featuresA2(W, H, theme) {
  const label = `A+ features ${W}x${H} ${theme}`;
  console.log(label);
  const big = W === 1920;
  const { b, ctx, p } = await a2page(W, H, theme, '#l=g2&p=0&v=slides');
  const V = l => visible(p, 'a2', `${label} ${l}`);
  const idx = lab => p.evaluate(l => Mock.L().problems.findIndex(x => x.label === l), lab);

  // --- the Guide, Support and ★ tools follow the focused box: all 4 warm-up boxes
  for (let i = 0; i < 4; i++) {
    await p.evaluate(i => Mock.focusCell(i), i); await settle(p);
    const g = await p.evaluate(() => {
      const c = Mock.P().cells[Mock.st.cell], want = c.guide.say || c.guide.point || '';
      return { want, say: document.querySelector('.pane[data-id=guide] .g-say').textContent, lab: document.querySelector('.pane[data-id=guide] .g-top .pp').textContent, label: c.label,
        best: JSON.parse(document.querySelector('#barBest [data-tool]').dataset.tool).k, cb: c.best[0].k, sup: document.querySelector('.pane[data-id=support] .g-top .pp').textContent };
    });
    ok(g.say.includes(g.want) && g.lab === g.label && g.sup === g.label && g.best === g.cb, `${label}: Guide follows warm-up box ${i + 1} ${JSON.stringify(g)}`);
  }
  await p.evaluate(() => Mock.focusCell(null)); await settle(p);
  // --- slide focus: the 4-box warm-up
  const cell = await p.evaluate(() => { const S = Mock.surf.slides, c = S.cells[1], T = S.T, vp = Mock.vp.getBoundingClientRect(); return [vp.left + T.x + (c.x + c.w / 2) * T.s, vp.top + T.y + (c.y + c.h / 2) * T.s]; });
  await p.mouse.click(cell[0], cell[1]); await settle(p);
  let s = await st(p);
  ok(s.cell === 1, `${label}: tap a warm-up box focuses it, got ${s.cell}`);
  const fr = await p.evaluate(() => { const r = Mock.problemScreenRect(); return r.w; });
  ok(fr > 500, `${label}: focused box fills the stage (${Math.round(fr)} px)`);
  ok(await p.evaluate(() => !Mock.surf.slides.spot.classList.contains('off')), `${label}: frame around the focused box`);
  await V('slide focus');
  // pen in focus mode writes on the slide; the ink stays when the camera lets go
  await p.click('[data-ink=pen]'); await settle(p);
  const pr = await p.evaluate(() => { const r = Mock.problemScreenRect(), vp = Mock.vp.getBoundingClientRect(); return { x: vp.left + r.x, y: vp.top + r.y, w: r.w, h: r.h }; });
  await drag(p, [pr.x + pr.w * .3, pr.y + pr.h * .5], [pr.x + pr.w * .6, pr.y + pr.h * .6]);
  ok(await p.evaluate(() => Mock.surf.slides.ink.querySelectorAll('path').length) === 1 && (await st(p)).cell === 1, `${label}: pen writes while focused`);
  await p.click('[data-ink=pointer]'); await settle(p);
  if (big) await shotA2(p, '1920-slide-focus');
  // drag: back to the whole slide, smoothly
  await drag(p, [pr.x + pr.w / 2, pr.y + pr.h / 2], [pr.x + pr.w / 2 + 120, pr.y + pr.h / 2]); await settle(p);
  s = await st(p);
  ok(s.cell === null, `${label}: a drag lets go: whole slide`);
  ok(await p.evaluate(() => Mock.surf.slides.ink.querySelectorAll('path').length) === 1, `${label}: ink kept on the whole slide`);
  await V('whole slide');
  if (big) await shotA2(p, '1920-slide-whole');
  // ◀ ▶ step through the 3 boxes of the Check slide, then on
  await p.evaluate(i => Mock.go(i), await idx('Check')); await settle(p);
  for (let i = 0; i < 3; i++) { await p.click('#next'); await settle(p); ok((await st(p)).cell === i, `${label}: ▶ focuses Check box ${i + 1}`); await V('check box ' + i); }
  await p.click('#next'); await settle(p);
  s = await st(p);
  ok(s.prob === await idx('I Do 1') && s.cell === null, `${label}: ▶ after the last box goes to I Do 1`);

  // --- Contents: You Do 3 on the slides, same on the PDF, then Exit on the PDF
  await p.click(tabSel('contents')); await settle(p);
  const yd = await idx('You Do'), ex = await idx('Exit');
  await p.click(`.pane[data-id=contents] [data-cgo="0:${yd}:2"]`); await settle(p);
  s = await st(p);
  ok(s.prob === yd && s.cell === 2, `${label}: Contents → You Do 3 ${JSON.stringify([s.prob, s.cell])}`);
  ok(await p.evaluate(() => /p\. \d/.test(document.querySelector('.pane[data-id=contents] [data-cgo].on .ct-w').textContent)), `${label}: Contents shows the page`);
  await V('contents you do 3');
  if (big) await shotA2(p, '1920-contents');
  await p.click('#views [data-v=pdf]'); await settle(p);
  s = await st(p);
  ok(s.prob === yd && s.cell === 2 && !s.free, `${label}: PDF keeps You Do 3 in focus`);
  await V('pdf you do 3');
  await p.click(`.pane[data-id=contents] [data-cgo="0:${ex}:"]`); await settle(p);
  ok((await st(p)).prob === ex, `${label}: Contents → Exit on the PDF`);
  await V('pdf exit');

  // --- the PDF camera: pan, focus, let go by dragging (no jump), pan more, tap to focus another problem
  await p.evaluate(() => Mock.go(0)); await settle(p);
  const vpb = await box(p, '#vp'), mid = [vpb.x + vpb.w * .45, vpb.y + vpb.h * .5];
  await drag(p, mid, [mid[0] - 140, mid[1] - 90]); await settle(p);
  ok((await st(p)).free, `${label}: drag on the PDF: free`);
  await p.evaluate(i => Mock.go(i), await idx('Check')); await settle(p); // "problem 2/3": focus it
  s = await st(p);
  ok(!s.free && s.prob === await idx('Check'), `${label}: focus Check`);
  await V('pdf focus');
  if (big) await shotA2(p, '1920-pdf-focus');
  const R = () => p.evaluate(() => { const r = Mock.problemScreenRect(); return [r.x, r.y]; });
  const r0 = await R();
  await p.mouse.move(mid[0], mid[1]); await p.mouse.down();
  await p.mouse.move(mid[0] + 4, mid[1]); await p.waitForTimeout(30);
  const r1 = await R();
  ok(Math.abs(r1[0] - r0[0]) < 1 && !(await st(p)).free, `${label}: under the threshold nothing moves`);
  await p.mouse.move(mid[0] + 9, mid[1]); await p.waitForTimeout(30);
  const r2 = await R();
  ok((await st(p)).free && Math.abs(r2[0] - r0[0]) <= 3 && Math.abs(r2[1] - r0[1]) <= 3, `${label}: release at the threshold without a jump ${r0} -> ${r2}`);
  await p.mouse.move(mid[0] + 30, mid[1]); await p.waitForTimeout(30);
  const r3 = await R();
  ok(Math.abs(r3[0] - r2[0] - 21) <= 3, `${label}: then the page follows the finger (${(r3[0] - r2[0]).toFixed(1)} of 21)`);
  for (let i = 1; i <= 8; i++) { await p.mouse.move(mid[0] + 30 - i * 25, mid[1] - i * 20); await p.waitForTimeout(16); }
  await p.mouse.up(); await settle(p);
  await p.click('#cam [data-cam=out]'); await settle(p);
  await p.click('#cam [data-cam=out]'); await settle(p);
  if (big) await shotA2(p, '1920-pdf-free');
  // tap problem 5 (We Do 1) where it is now: it is focused
  const target = await idx('We Do 1');
  let pt5 = await p.evaluate(i => { const S = Mock.surf.pdf, r = S.rects[i], T = S.T, vp = Mock.vp.getBoundingClientRect(); return [vp.left + T.x + (r.x + r.w / 2) * T.s, vp.top + T.y + (r.y + r.h / 2) * T.s]; }, target);
  if (!(pt5[0] > vpb.x + 100 && pt5[0] < vpb.x + vpb.w - 600 && pt5[1] > vpb.y + 20 && pt5[1] < vpb.y + vpb.h - 20)) {
    await p.evaluate(i => { const S = Mock.surf.pdf, r = S.rects[i]; Mock.wholePage(); }, target);
    await p.evaluate(i => { const r = Mock.surf.pdf.rects[i], pg = Math.floor((r.y + r.h / 2) / 1150.5), now = Mock.pageInfo().pg; if (pg !== now) Mock.pageBy(pg - now); }, target); await settle(p);
    pt5 = await p.evaluate(i => { const S = Mock.surf.pdf, r = S.rects[i], T = S.T, vp = Mock.vp.getBoundingClientRect(); return [vp.left + T.x + (r.x + r.w / 2) * T.s, vp.top + T.y + (r.y + r.h / 2) * T.s]; }, target);
  }
  await p.mouse.click(pt5[0], pt5[1]); await settle(p);
  s = await st(p);
  ok(s.prob === target && !s.free, `${label}: tap We Do 1 on the free page focuses it ${JSON.stringify([s.prob, s.free])}`);
  await V('pdf tap focus');
  // the camera buttons; a drag in the middle of a focus animation takes over
  const s0 = await p.evaluate(() => Mock.surf.pdf.T.s);
  await p.click('#cam [data-cam=in]'); await settle(p);
  ok(await p.evaluate(() => Mock.surf.pdf.T.s) > s0 * 1.2, `${label}: ＋ zooms in`);
  const pg0 = await p.evaluate(() => Mock.pageInfo().pg);
  await p.click('#cam [data-cam=page]'); await settle(p);
  await p.click('#cam [data-cam=down]'); await settle(p);
  ok(await p.evaluate(() => Mock.pageInfo().pg) === Math.min(pg0 + 1, await p.evaluate(() => Mock.pageInfo().n - 1)), `${label}: page down`);
  await p.click('#cam [data-cam=focus]'); await p.waitForTimeout(70);
  await drag(p, mid, [mid[0] + 60, mid[1] + 40], 6); await settle(p);
  ok((await st(p)).free, `${label}: a drag during the focus animation takes over`);
  await p.click('#cam [data-cam=focus]'); await settle(p);
  await V('focus again');

  // --- a band tool across views: slides → PDF (zoom, page, pan) → slides; ink kept per view
  await p.click('#views [data-v=slides]'); await settle(p);
  await p.evaluate(i => Mock.go(i), await idx('We Do 2')); await settle(p);
  await p.click('#barBest .tool-btn'); await settle(p); // number line (band)
  ok((await st(p)).stage === 'numberline', `${label}: number line band on We Do 2`);
  if (big) await shotA2(p, '1920-band');
  await p.click('[data-ink=pen]');
  let q = await p.evaluate(() => { const r = Mock.problemScreenRect(), vp = Mock.vp.getBoundingClientRect(); return { x: vp.left + r.x, y: vp.top + r.y, w: r.w, h: r.h }; });
  await drag(p, [q.x + q.w * .2, q.y + q.h * .8], [q.x + q.w * .5, q.y + q.h * .85]);
  const slideInk = await p.evaluate(() => Mock.surf.slides.ink.querySelectorAll('path').length);
  await p.click('[data-ink=pointer]');
  await p.click('#views [data-v=pdf]'); await settle(p);
  await V('pdf with band');
  await p.click('#cam [data-cam=in]'); await settle(p);
  await p.click('#cam [data-cam=page]'); await settle(p);
  await p.click('#cam [data-cam=down]'); await settle(p);
  await drag(p, mid, [mid[0] - 60, mid[1] - 60]); await settle(p);
  await p.click('[data-ink=pen]');
  const ip = await p.evaluate(() => { const r = Mock.surf.pdf.content.getBoundingClientRect(), vp = Mock.vp.getBoundingClientRect(); return [Math.max(r.left, vp.left + 90) + 30, Math.max(r.top, vp.top) + 50]; });
  await drag(p, ip, [ip[0] + 80, ip[1] + 20]);
  await p.click('[data-ink=pointer]');
  const pdfInk = await p.evaluate(() => Mock.surf.pdf.ink.querySelectorAll('path').length);
  ok(pdfInk >= 1, `${label}: pen writes on the PDF`);
  if (!big) await shotA2(p, '1366-pdf-view');
  await p.click('#views [data-v=slides]'); await settle(p);
  s = await st(p);
  ok(s.stage === 'numberline' && await p.evaluate(() => Mock.surf.slides.ink.querySelectorAll('path').length) === slideInk && await p.evaluate(() => Mock.surf.pdf.ink.querySelectorAll('path').length) === pdfInk, `${label}: back on slides: band stays, ink kept per view`);
  await V('slides again');

  // --- dock edges: number line bottom → top, resize, remembered after a reload
  const mb = await box(p, '#main');
  await headDrag(p, 'numberline', [mb.x + 300, mb.y + 30]);
  s = await st(p);
  ok(s.stage === 'numberline' && await p.evaluate(() => document.querySelector('#stageTool').classList.contains('e-top')), `${label}: number line docked at the top ${JSON.stringify(s.stage)}`);
  await V('numberline top');
  const st0 = await box(p, '#stageTool'), eg = await box(p, '#stageTool .st-edge');
  await drag(p, [eg.x + eg.w / 2, eg.y + eg.h / 2], [eg.x + eg.w / 2, eg.y + eg.h / 2 + 50]); await settle(p);
  const st1 = await box(p, '#stageTool');
  ok(st1.h > st0.h + 30, `${label}: divider resizes the band ${st0.h} -> ${st1.h}`);
  await V('band resized');
  if (big) await shotA2(p, '1920-numberline-top');
  await p.reload(); await p.waitForFunction(() => document.body.classList.contains('ready')); await settle(p);
  const st2 = await box(p, '#stageTool');
  ok(await p.evaluate(() => Mock.deck.stage === 'numberline' && document.querySelector('#stageTool').classList.contains('e-top')) && Math.abs(st2.h - st1.h) < 3, `${label}: top band + size remembered after reload (${st1.h} / ${st2.h})`);
  await V('after reload');
  // base-ten mat: split right → left
  await p.click('#allTools'); await settle(p);
  await p.click('#toolsPop [data-tool*=\'"base10"\']'); await settle(p);
  ok(await p.evaluate(() => Mock.deck.stage === 'base10' && document.querySelector('#stageTool').classList.contains('e-right')), `${label}: base-ten mat split right`);
  await V('split right');
  if (big) await shotA2(p, '1920-split');
  await headDrag(p, 'base10', [mb.x + 120, mb.y + mb.h / 2]);
  ok(await p.evaluate(() => Mock.deck.stage === 'base10' && document.querySelector('#stageTool').classList.contains('e-left')), `${label}: base-ten mat moved to a left split`);
  await V('split left');

  // --- shadow tab: pop out the number line, move + resize, tap = in (values kept), tap = out (same place, size)
  await p.click(tabSel('tool:numberline')); await settle(p); // ↗: back out to its band
  await p.click('#stageTool .tw[data-k=numberline] [data-act=next]'); await p.waitForTimeout(100);
  await p.click('#stageTool .tw[data-k=numberline] [data-w=dock]'); await settle(p);
  await headDrag(p, 'numberline', [mb.x + 520, mb.y + 160]);
  const gp = await p.evaluate(() => { const r = document.querySelector('#floatLayer .tw[data-k=numberline] .tw-grip').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
  await drag(p, gp, [gp[0] + 70, gp[1] + 30], 6); await settle(p);
  const fl = await box(p, '#floatLayer .tw[data-k=numberline]');
  ok(fl && await p.evaluate(() => document.querySelector('#tabs .tab[data-id="tool:numberline"]').classList.contains('shadow')), `${label}: floating number line has a shadow tab`);
  await V('floating number line');
  if (big) await shotA2(p, '1920-shadow-tab');
  await p.click(tabSel('tool:numberline')); await settle(p);
  s = await st(p);
  const nl = s.wins.find(w => w.k === 'numberline');
  ok(nl.docked && nl.shown === 1 && s.active === 'tool:numberline' && await p.evaluate(() => document.querySelector('.pane[data-id="tool:numberline"]').classList.contains('on')), `${label}: tap shadow tab: in the tab, values kept ${JSON.stringify(nl)}`);
  await p.click(tabSel('tool:numberline')); await settle(p);
  const fl2 = await box(p, '#floatLayer .tw[data-k=numberline]');
  ok(fl2 && Math.abs(fl2.x - fl.x) < 3 && Math.abs(fl2.y - fl.y) < 3 && Math.abs(fl2.w - fl.w) < 3 && Math.abs(fl2.h - fl.h) < 3, `${label}: tap again: same place and size ${JSON.stringify(fl)} ${JSON.stringify(fl2)}`);
  await V('floating again');

  // --- Tidy: the floating number line, the base-ten split and a floating Guide all come in at once
  await drag(p, await p.evaluate(() => { const r = document.querySelector('#tabs .tab[data-id=guide]').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }), [mb.x + 500, mb.y + 400]); await settle(p);
  ok(await p.evaluate(() => !!document.querySelector('.dkf[data-id=guide]')), `${label}: Guide dragged out floats`);
  await V('guide floating');
  await p.click('#tabbar [data-tidy]'); await settle(p);
  s = await st(p);
  ok(!s.stage && s.wins.every(w => w.docked) && await p.evaluate(() => !document.querySelector('.dkf') && Mock.deck.tabs.every(t => !t.floating)), `${label}: Tidy brings everything in ${JSON.stringify(s)}`);
  ok(await p.evaluate(() => document.querySelectorAll('#tabs .tab.tucked').length) >= 3, `${label}: tidied tabs show ↗`);
  await V('tidy');
  if (big) await shotA2(p, '1920-tidy');
  await p.click(tabSel('tool:base10')); await settle(p);
  ok(await p.evaluate(() => Mock.deck.stage === 'base10' && document.querySelector('#stageTool').classList.contains('e-left')), `${label}: a tidied tab goes back out where it was`);
  await V('back out');

  // --- the ruler: a see-through layer on the problem; moves, turns, closes
  await p.click('#allTools'); await settle(p);
  await p.click('#toolsPop [data-tool*=\'"ruler"\']'); await settle(p);
  ok(await p.evaluate(() => Mock.deck.stage === 'ruler' && document.querySelector('#ruler').classList.contains('on')), `${label}: ruler on the problem`);
  const rl0 = await box(p, '#ruler');
  await drag(p, [rl0.x + rl0.w * .4, rl0.y + rl0.h / 2], [rl0.x + rl0.w * .4 - 80, rl0.y + rl0.h / 2 - 60]); await settle(p);
  const rl1 = await box(p, '#ruler');
  ok(Math.abs(rl1.x - rl0.x + 80) < 4 && Math.abs(rl1.y - rl0.y + 60) < 4, `${label}: ruler moves`);
  const rot = await p.evaluate(() => { const r = document.querySelector('#ruler [data-rl=rot]').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
  await drag(p, rot, [rot[0] - 40, rot[1] + 160]); await settle(p);
  ok(Math.abs(await p.evaluate(() => parseFloat(document.querySelector('#ruler').style.transform.replace(/[^-\d.]/g, '')))) > 10, `${label}: ruler turns`);
  if (!big) await shotA2(p, '1366-overlay');
  await p.click('#ruler [data-rl=x]'); await settle(p);
  ok(await p.evaluate(() => !Mock.wins.some(w => w.k === 'ruler') && !document.querySelector('#ruler').classList.contains('on')), `${label}: ruler closes`);

  // --- at most 5 tool tabs: the 6th closes the one used longest ago, never a pinned tab
  for (const k of ['decgrid', 'pvchart', 'bundles', 'clock']) { await p.evaluate(k => Mock.openTool({ k }), k); await p.waitForTimeout(120); }
  await settle(p);
  s = await st(p);
  const tools = s.tabs.filter(t => t.startsWith('tool:'));
  ok(tools.length === 5 && s.tabs.slice(0, 3).join() === 'guide,support,contents', `${label}: 5 tool tabs at most ${JSON.stringify(s.tabs)}`);
  ok(await p.evaluate(() => /closed/.test(document.querySelector('#toast').textContent)), `${label}: toast says which tool closed`);
  await V('cap');
  await noHScroll(p, label); await contrast(p, label); await smallButtons(p, label);
  ok(!p.errs.length, `${label}: console errors ${p.errs.join(' | ')}`);
  await b.close();
}

(async () => {
  const only = process.argv[2];
  for (const o of ['a', 'b', 'c']) { if (only && only !== o) continue; for (const [W, H] of SIZES) await run(o, W, H); }
  if (!only || only === 'a2') {
    for (const [W, H] of SIZES) for (const t of ['light', 'dark']) await runA2(W, H, t);
    await featuresA2(1920, 1080, 'light');
    await featuresA2(1366, 768, 'dark');
    console.log('A+ screenshots: ' + A2SHOTS.map(f => `${f} ${Math.round(fs.statSync(path.join(SHOTS, f)).size / 1024)} KB`).join(', '));
  }
  console.log(fails ? `${fails} FAILED` : 'ALL PASSED');
  process.exit(fails ? 1 : 0);
})();
