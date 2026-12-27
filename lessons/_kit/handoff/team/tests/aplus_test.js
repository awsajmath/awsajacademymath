// A+ "Calm stage with tabs" in the real player (lessons/_kit/handoff/team/APLUS.md). The checks of the approved mockup
// (handoff/fable/mockups/test_mockups.js runA2 / featuresA2), ported to real lessons.
//   python3 -m http.server PORT   (at the repo root; pick a free port)   then
//   node lessons/_kit/handoff/team/tests/aplus_test.js PORT [--quick] [--shots] [--one-sheet-only] [--only slug,slug] [--sizes 1920x1080,1366x768] [--themes light,dark]
// Every lesson, at every size and theme (main flow): A+ is on (setting via localStorage, as ⚙ Settings would set it); the pinned
// tabs Guide / Support / Contents, the Guide shows this problem's teacher wording; ◀ ▶ through the problems (the slide's boxes
// focus one by one); ★ best tool opens at its place (tab / band / split / overlay); 🧰 a band tool and a split tool; Tidy;
// Settings (one two-column sheet, switches, classic with a confirm), the Lesson ▾ menu, every bar button an icon + a word;
// Two views, Slides | Sheet (no PDF view; Lesson ▾ → Open the PDF opens sheet.pdf; an old saved "pdf" view lands on the
// Sheet): the Sheet keeps the tabs, the stage tool and the problem in focus; dark mode toggle remembered.
// Invariants after EVERY step: the whole problem is on screen and not covered (except an overlay tool, by design), no
// horizontal page scroll, no console errors, touch targets >= 44 px (tabs >= 56 px), WCAG AA text contrast of the chrome.
// Features (g2-hundreds and g4 tenths, at 1920x1080 light and 1366x768 dark): focus a box by tapping, pen writes while focused,
// a drag lets go, ▶ through the Check boxes, Contents in the slides and the Sheet, the sheet camera (no jump at the threshold, the
// page follows the finger, tap to focus, + − page ⇟), band across views with ink per view, dock edges by dragging the title bar,
// the divider, remembered after a reload, split left / right, shadow tab (tap in, tap out to the same place and size), Tidy,
// overlay tool, at most 5 tool tabs (toast), fold / resize the deck (remembered).
// Readable drawings (tool_read; --no-readable skips): the Tools-menu tools on g2-multiples-of-10 at 1036x710 and 1366x768: the smallest
// drawing text >= 14 / 18 px and bigger with A+, not cut off, a band without scrolling, the problem's own set-up.
// Screenshots (deviceScaleFactor 1, jpg) -> lessons/_kit/handoff/team/qa/aplus/ with --shots.
// Every address asks for ?bar=full: this suite is about the A+ layout with the OLD bar, not the one bar teachers have.
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2);
const PORT = +(argv.find(a => /^\d+$/.test(a)) || 8841);
const flag = f => argv.includes(f), opt = (f, d) => { const i = argv.indexOf(f); return i >= 0 ? argv[i + 1] : d; };
const BASE = `http://127.0.0.1:${PORT}/lessons/`;
const SHOTS = flag('--shots') ? path.resolve(__dirname, '../qa/aplus') : null;
if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });
const LESSONS = (opt('--only') || [
  'pk-1-more', 'pk-bonds-to-10-2-parts', 'k-count-from-50-to-100', 'k-part-whole-model', 'k-1-more-and-1-less',
  'g1-add-by-making-10', 'g1-count-on-to-120', 'g2-hundreds', 'g2-tell-the-time-to-5-minutes', 'g3-fractions-on-a-number-line',
  'g3-understand-improper-fractions', 'g4-equivalent-fractions-and-decimals-tenths', 'g4-multiples', 'g5-add-and-subtract-decimals',
  'g5-multiply-fractions-by-fractions'].join(',')).split(',').filter(s => fs.existsSync(path.resolve(__dirname, '../../../../', s)));
const SIZES = (opt('--sizes') || '1920x1080,1366x768,1160x825').split(',').map(s => s.split('x').map(Number));
const THEMES = (opt('--themes') || 'light,dark').split(',');
const QUICK = flag('--quick');
let fails = 0, passes = 0; const failList = [];
let CUR = null;
const ok = (c, m) => { if (c) passes++; else { fails++; failList.push(m); console.log('  FAIL', m); if (process.env.CRASHSHOT && CUR) CUR.screenshot({ path: process.env.CRASHSHOT + '/ok-' + m.replace(/\W+/g, '-').slice(0, 90) + '.jpg', type: 'jpeg', quality: 60 }).catch(() => { }); } };
const shots = [];
async function shot(p, name) {
  if (!SHOTS) return;
  await p.waitForTimeout(260);
  const f = path.join(SHOTS, name + '.jpg');
  await p.screenshot({ path: f, type: 'jpeg', quality: 72 });
  shots.push(path.basename(f));
}
const settle = p => p.waitForTimeout(380);

async function open(browser, slug, W, H, theme, hash = '#slide=1') {
  const ctx = await browser.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1, colorScheme: theme });
  await ctx.addInitScript(() => { try { if (!localStorage.getItem('awsajPlayer:layout')) localStorage.setItem('awsajPlayer:layout', 'aplus'); } catch (e) { } });
  const p = await ctx.newPage(); await p.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } }); CUR = p;
  p.errs = [];
  p.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource|tracker|workers\.dev|ERR_/.test(m.text())) p.errs.push(m.text()); });
  p.on('pageerror', e => p.errs.push(String(e)));
  await p.route(/workers\.dev/, r => r.abort());
  await p.goto(BASE + slug + '/index.html?layout=aplus&bar=full' + hash);
  await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && !document.documentElement.classList.contains('aplus-boot'), null, { timeout: 15000 });
  await p.waitForTimeout(700);
  return { ctx, p };
}
const st = p => p.evaluate(() => AwsajAplus.state());

// the invariants, after every step
async function inv(p, label, o = {}) {
  const r = await p.evaluate(() => {
    const out = [], A = window.AwsajAplus, HDR = 64, BAR = 92;
    const pr = A.problemRect();
    if (!(pr.w > 20 && pr.h > 20)) out.push(`no problem on screen ${JSON.stringify(pr)}`);
    else {
      const tol = 2;
      if (pr.x < -tol || pr.y < HDR - tol || pr.x + pr.w > innerWidth + tol || pr.y + pr.h > innerHeight - BAR + tol) out.push(`problem not fully on screen ${JSON.stringify({ x: Math.round(pr.x), y: Math.round(pr.y), w: Math.round(pr.w), h: Math.round(pr.h) })}`);
      // nothing sits on the problem (an overlay tool is on it by design)
      const hit = [];
      for (let i = 0; i < 7; i++) for (let j = 0; j < 7; j++) {
        const x = pr.x + 6 + (pr.w - 12) * i / 6, y = pr.y + 6 + (pr.h - 12) * j / 6;
        if (x < 0 || y < 0 || x >= innerWidth || y >= innerHeight) continue;
        const el = document.elementFromPoint(x, y); if (!el) continue;
        const c = el.closest('.ap-ui, .panel:not(.ap-ovl), #notes, .navpop.open, #mgFb');
        if (c) hit.push((c.id || c.className || c.tagName).toString().slice(0, 30));
      }
      if (hit.length) out.push('problem covered by ' + [...new Set(hit)].join(', '));
    }
    const d = document.documentElement.scrollWidth - innerWidth, b = document.body.scrollWidth - innerWidth;
    if (d > 0 || b > 0 || scrollX) out.push(`horizontal scroll ${d}/${b}/${scrollX}`);
    // touch targets: the chrome (header, bar, deck, pop-ups, camera) and each tool window's title bar; tabs 56
    const vis = e => { const cs = getComputedStyle(e); if (cs.visibility === 'hidden' || cs.display === 'none') return false; for (let x = e; x; x = x.parentElement) { const c = getComputedStyle(x); if (+c.opacity < 0.2 || c.visibility === 'hidden') return false; } return true; };
    const small = [...document.querySelectorAll('.ap-ui button, .panel .ph button, #guide .gb button, #apSupport button, .ap-tab')].filter(e => {
      if (e.closest('.pb2')) return false;          // a tool's own controls: the tool redesign waves (APLUS.md, known gaps)
      const r = e.getBoundingClientRect(); if (!r.width || !r.height || !vis(e)) return false;
      if (e.closest('.sqfb, .pcchip, .gbpop .gbx') || e.closest('#apdeck.collapsed #apBody')) return false;
      if (r.right < 0 || r.left > innerWidth || r.bottom < 0 || r.top > innerHeight) return false;
      const sc = e.closest('#apScroll, .gb, .apdoc, .ap-pop'); if (sc) { const s = sc.getBoundingClientRect(); if (r.right <= s.left + 1 || r.left >= s.right - 1 || r.bottom <= s.top + 1 || r.top >= s.bottom - 1) return false; }
      return e.classList.contains('ap-tab') ? (r.height < 56 || r.width < 56) : (r.width < 44 - 0.5 || r.height < 44 - 0.5);
    }).map(e => (e.id || e.className || e.textContent).toString().trim().slice(0, 22));
    if (small.length) out.push('small targets ' + [...new Set(small)].slice(0, 6).join(' | '));
    return out;
  });
  r.forEach(x => ok(false, `${label}: ${x}`));
  if (r.length && process.env.CRASHSHOT) await p.screenshot({ path: process.env.CRASHSHOT + '/fail-' + label.replace(/\W+/g, '-').slice(0, 90) + '.jpg', type: 'jpeg', quality: 60 });
  if (!r.length) passes++;
  if (p.errs.length) { ok(false, `${label}: console errors ${p.errs.join(' | ').slice(0, 300)}`); p.errs.length = 0; }
}
// WCAG AA for the text of the chrome, the deck (guide included) and the pop-ups (not the slide / sheet / tool internals)
async function contrast(p, label) {
  const bad = await p.evaluate(() => {
    const rgba = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return [0, 0, 0, 0]; const v = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); return [v[0], v[1], v[2], v[3] == null ? 1 : v[3]]; };
    const over = (f, b) => [0, 1, 2].map(i => f[i] * f[3] + b[i] * (1 - f[3])).concat(1);
    const lum = c => { const a = c.slice(0, 3).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * a[0] + 0.7152 * a[1] + 0.0722 * a[2]; };
    const bgOf = el => { const st = []; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const c = rgba(getComputedStyle(e).backgroundColor); if (c[3] > 0) { st.push(c); if (c[3] >= 1) break; } }
      let b = rgba(getComputedStyle(document.body).backgroundColor); if (b[3] < 1) b = [255, 255, 255, 1];
      for (let i = st.length - 1; i >= 0; i--) b = over(st[i], b); return b; };
    const out = [];
    document.querySelectorAll('#aphdr *, #apbar *, #apdeck *, #apCam *, .ap-pop.on *, #apSet.on *, #apDrawer.on *').forEach(el => {
      if (el.closest('svg') || el.closest('.pb2') || el.closest('.appane:not(.on)')) return;
      const txt = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
      if (!/[A-Za-z0-9]/.test(txt)) return;
      const cs = getComputedStyle(el), r = el.getBoundingClientRect();
      if (!r.width || cs.visibility === 'hidden' || el.closest('[disabled],.planned,[hidden]')) return;
      let op = 1; for (let e = el; e; e = e.parentElement) op *= +getComputedStyle(e).opacity;
      if (op < 0.6) return;
      const bg = bgOf(el), fg = rgba(cs.color); fg[3] *= op;
      const f = over(fg, bg), L1 = lum(f), L2 = lum(bg), cr = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
      const fs = parseFloat(cs.fontSize), big = fs >= 24 || (fs >= 18.66 && +cs.fontWeight >= 700);
      if (cr < (big ? 3 : 4.5)) out.push(`${(el.id || el.className || el.tagName).toString().slice(0, 24)} "${txt.slice(0, 18)}" ${cr.toFixed(2)}`);
    });
    return [...new Set(out)].slice(0, 10);
  });
  ok(!bad.length, `${label}: low contrast ${bad.join(' | ')}`);
}
async function drag(p, from, to, steps = 12) {
  await p.mouse.move(from[0], from[1]); await p.mouse.down();
  for (let i = 1; i <= steps; i++) { await p.mouse.move(from[0] + (to[0] - from[0]) * i / steps, from[1] + (to[1] - from[1]) * i / steps); await p.waitForTimeout(16); }
  await p.mouse.up();
}
const box = (p, sel) => p.evaluate(s => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; }, sel);
const tabSel = id => `#apTabs .ap-tab[data-id="${id}"]:not(.closing)`;
async function openFromBox(p, k) {          // 🧰 → a tool by key; returns its panel id (or null)
  await p.click('#apAll', { timeout: 6000 }); await settle(p);
  const sel = `#apTools [data-tool*='"k":"${k}"']`;
  if (!(await p.$(sel))) { await p.click('#apAll'); return null; }
  await p.click(sel, { timeout: 6000 }); await settle(p);
  return p.evaluate(k => { const w = Object.values(AwsajAplus.W).find(x => x.k === k); return w ? w.id : null; }, k);
}
async function headDrag(p, id, to) {
  const hb = await p.evaluate(id => { const ph = document.getElementById(id).querySelector('.ph'), r = ph.getBoundingClientRect(), t = ph.querySelector('.pt').getBoundingClientRect(); return [t.width > 40 ? t.left + 20 : r.left + 5, r.top + r.height / 2]; }, id);
  await drag(p, hb, to, 16); await settle(p);
}

/* ------------------------------------------------------------------ main flow: every lesson, size, theme */
async function mainFlow(browser, slug, W, H, theme) {
  const label = `${slug} ${W}x${H} ${theme}`;
  const { ctx, p } = await open(browser, slug, W, H, theme);
  let last = 'start';
  const V = l => { last = l; return inv(p, `${label} ${l}`); };
  try {
    ok(await p.evaluate(() => document.documentElement.dataset.theme) === theme, `${label}: theme follows the device (${theme})`);
    let s = await st(p);
    ok(s.tabs.slice(0, 3).join() === 'guide,support,contents' && s.active === 'guide', `${label}: pinned tabs + Guide active ${JSON.stringify(s.tabs)}`);
    ok(await p.evaluate(() => { const g = document.querySelector('#guide'); return !!g && g.closest('.appane.on') && g.querySelector('#guideBody').textContent.trim().length > 20; }), `${label}: the Guide tab shows the teacher wording`);
    ok(await p.evaluate(() => document.querySelectorAll('#guide').length === 1 && !document.querySelector('body > #guide')), `${label}: one guide only, in the deck`);
    ok(/0\.22s/.test(await p.evaluate(() => getComputedStyle(document.querySelector('#apdeck')).transitionDuration)), `${label}: the deck animates 220 ms`);
    await V('start');
    const big = W === 1920 && !QUICK;
    if (SHOTS && slug === 'g2-hundreds') await shot(p, `${W}-${theme}-start`);
    // ◀ ▶ through the problems; the guide label follows; a slide's boxes are focused one by one
    const steps = QUICK ? 6 : 14;
    let sawFocus = false, sawBest = null;
    for (let i = 0; i < steps; i++) {
      await p.click('#apNext', { timeout: 6000 }); await settle(p);
      s = await st(p);
      const g = await p.evaluate(() => ({ pos: document.querySelector('#apPos span').textContent, cp: (AwsajPlayer.currentProblem() || {}).label || '', best: document.querySelectorAll('#apBest [data-tool]').length,
        focus: document.querySelector('#stage').classList.contains('ap-focus') }));
      if (g.cp) ok(g.pos === g.cp, `${label} ▶${i + 1}: bar label follows the problem (${g.pos} / ${g.cp})`);
      if (g.focus) sawFocus = true;
      if (g.best && sawBest == null) sawBest = s.slide;
      await V('▶' + (i + 1));
    }
    if (await p.evaluate(() => [...document.querySelectorAll('#stage section')].some(s => s.querySelectorAll('.wcell, .acell, .ccell, .ylist > li, .ecell').length > 1)))
      ok(sawFocus, `${label}: ▶ focused a box on a slide with several problems`);
    // the You Do pop-up: one problem big, the whole pop-up on screen, its buttons a touch size
    const yd = await p.evaluate(() => AwsajPlayer.slides.findIndex(s => s.querySelector('.ylist:not(.ans) > li') && s.querySelector('template.ypop')));
    if (yd >= 0) {
      await p.evaluate(i => AwsajPlayer.nav.go(i), yd); await settle(p);
      const li = await p.evaluate(() => { const r = document.querySelector('#stage section.on .ylist > li').getBoundingClientRect(); return [r.left + 12, r.top + r.height / 2]; });   // its left edge: a tap on its picture shows the picture big instead (Tim, 5 Dec)
      await p.mouse.click(li[0], li[1]); await settle(p);
      const pop = await p.evaluate(() => ({ open: AwsajPlayer.popOpen(), btn: [...document.querySelectorAll('#ydhead button')].map(b => Math.round(b.getBoundingClientRect().height)) }));
      ok(pop.open && pop.btn.every(h => h >= 44), `${label}: You Do pop-up open, buttons ${pop.btn}`);
      await V('you do pop-up');
      if (SHOTS && slug === 'k-part-whole-model' && W === 1366) await shot(p, `${W}-${theme}-you-do-popup`);
      await p.click('#ydhead .ypx', { timeout: 6000 }); await settle(p);
    }
    // ★ best tool: opens at its catalogue place
    if (sawBest != null) {
      await p.evaluate(i => AwsajPlayer.nav.go(i), sawBest); await settle(p);
      if (!(await p.$('#apBest [data-tool]'))) { await p.click('#apNext', { timeout: 6000 }); await settle(p); }
      const bt = await p.$('#apBest [data-tool]');
      if (bt) {
        const k = await bt.evaluate(b => JSON.parse(b.dataset.tool).k);
        await bt.click(); await settle(p);
        s = await st(p);
        const t = s.tools.find(x => x.k === k), want = await p.evaluate(k => (window.AWSAJ_TOOL_PLACES || {})[k] || 'tab', k);
        const pieces = await p.evaluate(k => !Object.values(AwsajAplus.W).some(w => w.k === k) && document.querySelectorAll('#manip > .piece').length > 0, k);
        // every tool opens as a tab in the Guide panel, except the ones that sit over the slide (Tim, 4 Dec: tab dock)
        ok(pieces || (t && (want === 'overlay' ? t.where === 'overlay' : t.where === 'tab')), `${label}: ★ ${k} opens at its place (${want === 'overlay' ? 'overlay' : 'tab'}) ${JSON.stringify(s.tools)}`);
        await V('best tool ' + k);
        if (big && slug === 'g2-hundreds') await shot(p, `${W}-${theme}-best-tool`);
      }
    }
    // 🧰: every tool opens as a tab in the Guide panel (Tim, 4 Dec: tools-frame tab dock; no band or split on the stage)
    const nl = await openFromBox(p, 'numberline');
    s = await st(p);
    const inTab = id => { const t = s.tools.find(x => x.id === id); return !!t && t.where === 'tab' && s.active === 'tool:' + id && !s.stage; };
    ok(nl && inTab(nl), `${label}: number line opens as the active tab ${JSON.stringify({ stage: s.stage, active: s.active })}`);
    await V('band');
    const bu = await openFromBox(p, 'bundles');
    s = await st(p);
    ok(bu && inTab(bu) && s.tabs.includes('tool:' + nl), `${label}: base-ten bundles opens as the active tab; the number line keeps its tab ${JSON.stringify(s.tools)}`);
    await V('split');
    if (SHOTS && slug === 'g4-equivalent-fractions-and-decimals-tenths' && theme === 'light') await shot(p, `${W}-${theme}-split`);
    // views: tabs and the stage tool stay; the problem stays whole and in focus
    ok(await p.evaluate(() => [...document.querySelectorAll('#apViews [data-v]')].map(b => b.dataset.v).join()) === 'slides,sheet', `${label}: two views, Slides | Sheet`);
    for (const v of ['sheet', 'slides']) {
      const dis = await p.evaluate(v => document.querySelector(`#apViews [data-v=${v}]`).disabled, v);
      if (dis) continue;
      await p.click(`#apViews [data-v=${v}]`); await p.waitForTimeout(v === 'slides' ? 500 : 1400);
      s = await st(p);
      // the sheet loads and focuses its problem after the switch: on a big screen under load this can take longer than 1.4 s
      for (let i = 0; v !== 'slides' && !s.sheetQ && i < 18; i++) { await p.waitForTimeout(200); s = await st(p); }
      ok(s.view === v && s.tabs.includes('tool:' + bu) && s.tabs.length >= 5, `${label}: ${v}: the tool tabs stay ${JSON.stringify({ view: s.view, stage: s.stage, tabs: s.tabs })}`);
      if (v !== 'slides') ok(!!s.sheetQ && !s.free, `${label}: ${v}: a problem in focus ${s.sheetQ}`);
      await V(v);
      if (SHOTS && slug === 'g2-hundreds' && v !== 'slides' && (W !== 1920 || theme === 'dark')) await shot(p, `${W}-${theme}-${v}`);
    }
    // Tidy: everything comes in (it shows only when a tool is out of its tab; tools open as tabs now)
    if (await p.evaluate(() => { const b = document.querySelector('#apTeach [data-tidy]'); return !!b && !b.hidden; })) { await p.click('#apTeach [data-tidy]', { timeout: 6000 }); await settle(p); }
    s = await st(p);
    ok(!s.stage && s.tools.every(t => t.where === 'tab'), `${label}: Tidy brings every tool in ${JSON.stringify(s.tools)}`);
    await V('tidy');
    await contrast(p, label);
    // the Support tab (main's simplified Guide panel may have no Additional supports tab: then there is nothing to check)
    if (await p.evaluate(sel => { const t = document.querySelector(sel); return !!t && !!t.offsetParent && t.getBoundingClientRect().width > 0; }, tabSel('support'))) {
      await p.click(tabSel('support')); await settle(p);
      ok(await p.evaluate(() => !!document.querySelector('.appane[data-id=support].on .ap-gtop')), `${label}: Support tab`);
      await V('support'); await contrast(p, label + ' support');
    }
    await p.click(tabSel('contents')); await settle(p);
    ok(await p.evaluate(() => document.querySelectorAll('.appane[data-id=contents].on .ct-p').length > 3), `${label}: Contents tab lists the problems`);
    await V('contents');
    if (!QUICK && W === 1366) {
      // dark / light toggle, remembered over a reload with the tabs
      const before = await st(p);
      // the look lives in More only (wave 3, looks.js: Light / Dark / Soft lavender; before: ⚙ Settings, menus option A)
      const other = theme === 'dark' ? 'light' : 'dark';
      await p.evaluate(() => window.AwsajBar && window.AwsajBar.open(true)); await settle(p);
      await p.click(`#sbMore [data-lk=${other}]`, { timeout: 6000 }); await settle(p);
      await p.keyboard.press('Escape'); await settle(p);
      ok(await p.evaluate(() => document.documentElement.dataset.theme) === other, `${label}: More switches the look`);
      await contrast(p, label + ' toggled');
      await p.reload(); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready); await p.waitForTimeout(900);
      const after = await st(p);
      ok(await p.evaluate(() => document.documentElement.dataset.theme) === other, `${label}: theme remembered`);
      ok(after.tabs.join() === before.tabs.join() && Math.abs(after.deckW - before.deckW) < 2, `${label}: tabs and width remembered ${before.tabs} -> ${after.tabs} (${Math.round(before.deckW)} -> ${Math.round(after.deckW)}, active ${before.active} -> ${after.active})`);
      await V('after reload');
    }
  } catch (e) { ok(false, `${label}: crashed after "${last}": ${e.message.split("\n").slice(0, 3).join(" ")}`); }
  if (process.env.CRASHSHOT) try { await p.screenshot({ path: process.env.CRASHSHOT + "/crash-" + label.replace(/\W+/g, "-") + ".jpg", type: "jpeg" }); } catch (x) { }
  await ctx.close();
}

/* ------------------------------------------------------------------ features (the mockup's featuresA2) */
async function features(browser, slug, W, H, theme) {
  const label = `features ${slug} ${W}x${H} ${theme}`;
  console.log(label);
  const big = W === 1920;
  const { ctx, p } = await open(browser, slug, W, H, theme, '#slide=2');
  let last = 'start';
  const V = l => { last = l; return inv(p, `${label} ${l}`); };
  const tag = big ? '1920' : '1366';
  try {
    // --- slide focus: the warm-up's boxes; the guide, support and ★ follow the box
    const nb = await p.evaluate(() => AwsajPlayer.probs().length);
    ok(nb >= 2, `${label}: the warm-up slide has boxes (${nb})`);
    // the Guide shows SAY / ASK / LOOK FOR and folds each box's note under More help (guide3.js): open it to see them
    await p.evaluate(() => { if (window.AwsajGuide3) window.AwsajGuide3.more(true); });
    for (let i = 0; i < Math.min(4, nb); i++) {
      await p.evaluate(i => AwsajAplus.focusBox(i), i); await settle(p);   // the camera column is gone (Tim, 6 Dec)
      const g = await p.evaluate(() => ({ pick: AwsajPlayer.pick(), pk: (document.querySelector('#guideBody .gq.gpick .gqh') || {}).textContent || '', shown: [...document.querySelectorAll('#guideBody .gthis .gq')].filter(x => x.offsetParent).length,
        pos: document.querySelector('#apPos span').textContent, sup: (document.querySelector('.appane[data-id=support] .ap-pp') || {}).textContent }));
      ok(g.pick === i && g.shown === 1 && g.pk.replace('💬', '').trim() === g.pos && g.sup === g.pos, `${label}: Guide / Support follow box ${i + 1} ${JSON.stringify(g)}`);
      await V('box ' + (i + 1));
    }
    // tap a box on the whole slide: it is focused (frame outside, rest dimmed)
    await p.click('#apPen [data-pa=focus]', { timeout: 6000 }); await settle(p);
    ok((await st(p)).released, `${label}: the rail's Focus lets go of the box`);
    const cell = await p.evaluate(() => { const r = AwsajPlayer.probs()[1].getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
    await p.mouse.click(cell[0], cell[1]); await settle(p);
    // the tap also opens the box in the big view (Tim, 5 Dec): it is open; close it, the box stays focused underneath
    ok(await p.evaluate(() => AwsajPlayer.popOpen()), `${label}: tap a box opens it in the big view`);
    await p.evaluate(() => AwsajPlayer.closePop()); await settle(p);
    let s = await st(p);
    ok(s.pick === 1 && !s.released, `${label}: tap a box focuses it (${s.pick})`);
    const fr = await p.evaluate(() => AwsajAplus.problemRect().w);
    ok(fr > 400, `${label}: the focused box fills the stage (${Math.round(fr)} px)`);
    ok(await p.evaluate(() => document.querySelector('#apHole').classList.contains('on')), `${label}: frame + dim around the focused box`);
    await V('slide focus');
    if (SHOTS) await shot(p, `${tag}-${theme}-slide-focus`);
    // pen while focused; a drag (pointer) lets go; the ink stays
    await p.click('#apTeach [data-ink=pen]', { timeout: 6000 }); await settle(p);
    ok(await p.evaluate(() => document.querySelector('#apPen').classList.contains('on') && document.querySelectorAll('#apPen .ap-sw').length >= 4), `${label}: pen colours pop up`);
    await V('pen on');
    const pr = await p.evaluate(() => { const r = AwsajAplus.problemRect(); return { x: r.x, y: r.y, w: r.w, h: r.h }; });
    const ink0 = await p.evaluate(() => JSON.parse(localStorage.getItem('lesson:' + (LESSON.id || location.pathname) + ':ink') || '{}'));
    await drag(p, [pr.x + pr.w * .3, pr.y + pr.h * .5], [pr.x + pr.w * .6, pr.y + pr.h * .6]);
    const ink1 = await p.evaluate(() => JSON.parse(localStorage.getItem('lesson:' + (LESSON.id || location.pathname) + ':ink') || '{}'));
    const n = o => Object.values(o).reduce((a, l) => a + (l || []).length, 0);
    ok(n(ink1) === n(ink0) + 1 && (await st(p)).pick === 1, `${label}: pen writes while focused`);
    await p.click('#apTeach [data-ink=point]', { timeout: 6000 }); await settle(p);
    await drag(p, [pr.x + pr.w / 2, pr.y + pr.h / 2], [pr.x + pr.w / 2 + 120, pr.y + pr.h / 2]); await settle(p);
    s = await st(p);
    ok(s.released, `${label}: a drag lets go: whole slide`);
    await V('whole slide');
    if (SHOTS && big) await shot(p, `${tag}-${theme}-slide-whole`);
    // ▶ steps through the boxes of the Check slide (or the next slide with boxes), then on
    const chk = await p.evaluate(() => { const ss = AwsajPlayer.slides; for (let i = 2; i < ss.length; i++) if (ss[i].querySelectorAll('.wcell, .acell, .ccell, .ylist > li, .ecell').length > 1 && !/answer/i.test(ss[i].textContent.slice(0, 200))) return i; return -1; });
    if (chk > 0) {
      await p.evaluate(i => AwsajPlayer.nav.go(i - 1), chk); await settle(p);
      let k = 0;
      for (let i = 0; i < 6; i++) { await p.click('#apNext', { timeout: 6000 }); await settle(p); s = await st(p); if (s.slide === chk) { ok(s.pick === k, `${label}: ▶ focuses box ${k + 1} of slide ${chk + 1} (${s.pick})`); k++; await V('box step ' + k); } else if (k) break; }
    }
    // Contents: a You Do problem on the slides, the same on the Sheet
    await p.click(tabSel('contents')); await settle(p);
    const yd = await p.evaluate(() => { const t = AwsajNav.toc.findIndex(x => x.sec === 'You Do'); return t >= 0 && AwsajNav.toc[t].items.length > 2 ? t : -1; });
    if (yd >= 0) {
      await p.click(`.appane[data-id=contents] [data-cp="${yd}"][data-ci="2"]`, { timeout: 6000 }); await settle(p);
      s = await st(p);
      const lab = await p.evaluate(t => AwsajNav.toc[t].items[2].label, yd);
      ok(await p.evaluate(() => (AwsajPlayer.currentProblem() || {}).label) === lab, `${label}: Contents → ${lab}`);
      await V('contents you do');
      if (SHOTS && big) await shot(p, `${tag}-${theme}-contents`);
      await p.click('#apViews [data-v=sheet]'); await p.waitForTimeout(1600);
      s = await st(p);
      ok(s.view === 'sheet' && await p.evaluate(() => (AwsajPlayer.currentProblem() || {}).label) === lab && !s.free, `${label}: Sheet keeps ${lab} in focus (${s.sheetQ})`);
      await V('sheet you do');
    } else { await p.click('#apViews [data-v=sheet]'); await p.waitForTimeout(1600); }
    // the sheet camera: under the threshold nothing moves; past it, the page lets go with no jump, then follows the finger
    const vp = await box(p, '#sheet'), mid = [vp.x + (vp.w - (await st(p)).deckW) * .5, vp.y + vp.h * .5];
    const R = () => p.evaluate(() => { const r = AwsajAplus.problemRect(); return [r.x, r.y]; });
    const r0 = await R();
    await p.mouse.move(mid[0], mid[1]); await p.mouse.down();
    await p.mouse.move(mid[0] + 4, mid[1]); await p.waitForTimeout(40);
    const r1 = await R();
    ok(Math.abs(r1[0] - r0[0]) < 1 && !(await st(p)).free, `${label}: under the threshold nothing moves`);
    await p.mouse.move(mid[0] + 9, mid[1]); await p.waitForTimeout(40);
    const r2 = await R();
    ok((await st(p)).free && Math.abs(r2[0] - r0[0]) <= 3 && Math.abs(r2[1] - r0[1]) <= 3, `${label}: let go at the threshold without a jump ${r0} -> ${r2}`);
    await p.mouse.move(mid[0] + 30, mid[1]); await p.waitForTimeout(40);
    const r3 = await R();
    ok(Math.abs(r3[0] - r2[0] - 21) <= 3, `${label}: then the page follows the finger (${(r3[0] - r2[0]).toFixed(1)} of 21)`);
    for (let i = 1; i <= 6; i++) { await p.mouse.move(mid[0] + 30 - i * 25, mid[1] - i * 20); await p.waitForTimeout(16); }
    await p.mouse.up(); await settle(p);
    await p.click('#apPen [data-pa=zout]', { timeout: 6000 }); await settle(p);
    if (SHOTS && big) await shot(p, `${tag}-${theme}-sheet-free`);
    // tap a problem on the free page: it is focused
    const tgt = await p.evaluate(() => { const pg = AwsajPlayer.sheetPages(); const m = (AwsajPlayer.sheetMap || []).find(x => x.p === AwsajAplus.cam().pageAt().pg && x !== AwsajPlayer.nav.sheetQ()) || (AwsajPlayer.sheetMap || [])[0]; if (!m || !pg[m.p]) return null;
      const r = pg[m.p].el.getBoundingClientRect(); return { q: m.q, x: r.left + r.width * (m.l + m.r) / 2, y: r.top + r.height * (m.t + m.b) / 2 }; });
    if (tgt && tgt.x > vp.x + 90 && tgt.y > vp.y && tgt.y < vp.y + vp.h) {
      await p.mouse.click(tgt.x, tgt.y); await settle(p);
      s = await st(p);
      ok(s.sheetQ === tgt.q && !s.free, `${label}: tap a problem on the free page focuses it (${s.sheetQ} / ${tgt.q})`);
      await V('sheet tap focus');
    }
    // camera buttons
    const sc0 = await p.evaluate(() => AwsajAplus.cam().pageAt().pg);
    // the pen rail's ＋ keeps the problem focused; Focus toggles: the whole page, then the problem again
    await p.click('#apPen [data-pa=zin]', { timeout: 6000 }); await settle(p);
    ok(!(await st(p)).free, `${label}: ＋ zooms, the problem stays focused`);
    await p.click('#apPen [data-pa=focus]', { timeout: 6000 }); await settle(p);
    ok((await st(p)).free, `${label}: Focus: the whole page`);
    await p.click('#apPen [data-pa=focus]', { timeout: 6000 }); await settle(p);
    ok(!(await st(p)).free, `${label}: ⊙ focus again`);
    await V('sheet focus again');
    if (SHOTS && big) await shot(p, `${tag}-${theme}-sheet-focus`);
    // pen on the sheet (its own ink), then back to the slides: ink per view
    await p.click('#apTeach [data-ink=pen]', { timeout: 6000 }); await settle(p);
    const ip = await p.evaluate(() => { const r = AwsajAplus.problemRect(); return [r.x + r.w * .3, r.y + r.h * .5]; });
    await drag(p, ip, [ip[0] + 80, ip[1] + 20]);
    await p.click('#apTeach [data-ink=point]', { timeout: 6000 }); await settle(p);
    const shInk = await p.evaluate(() => Object.values(JSON.parse(localStorage.getItem('lesson:' + (LESSON.id || location.pathname) + ':sheet') || '{}')).reduce((a, l) => a + (l || []).length, 0));
    ok(shInk >= 1, `${label}: the pen writes on the sheet`);
    await p.click('#apViews [data-v=slides]', { timeout: 6000 }); await settle(p);
    // a band tool across views
    const nl = await openFromBox(p, 'numberline');
    await p.evaluate(id => AwsajAplus.toStage(id), nl); await settle(p);   // tools open as tabs (Tim, 4 Dec); move it out to the stage (⤢)
    ok(nl && (await st(p)).stage === nl, `${label}: number line band`);
    await V('band');
    if (SHOTS && big) await shot(p, `${tag}-${theme}-band`);
    await p.click('#apViews [data-v=sheet]'); await p.waitForTimeout(1200);
    ok((await st(p)).stage === nl, `${label}: band stays on the sheet`);
    await V('sheet with band');
    if (SHOTS) await shot(p, `${tag}-${theme}-sheet-band`);
    await p.click('#apViews [data-v=slides]', { timeout: 6000 }); await settle(p);
    // drag the title bar to the top edge: a band at the top; the divider resizes it; remembered after a reload
    const mb = await p.evaluate(() => ({ x: 0, y: 64, w: innerWidth, h: innerHeight - 156 }));
    await headDrag(p, nl, [mb.x + 300, mb.y + 30]);
    ok(await p.evaluate(id => AwsajAplus.S.stage === id && document.querySelector('#apStage').classList.contains('e-top'), nl), `${label}: number line docked at the top`);
    await V('band top');
    const st0 = await box(p, '#apStage'), eg = await box(p, '#apStage .st-edge');
    await drag(p, [eg.x + eg.w / 2, eg.y + eg.h / 2], [eg.x + eg.w / 2, eg.y + eg.h / 2 + 50]); await settle(p);
    const st1 = await box(p, '#apStage');
    ok(st1.h > st0.h + 30, `${label}: the divider resizes the band ${st0.h} -> ${st1.h}`);
    await V('band resized');
    if (SHOTS && big) await shot(p, `${tag}-${theme}-band-top`);
    await p.reload(); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready); await p.waitForTimeout(1200);
    const st2 = await box(p, '#apStage');
    ok(await p.evaluate(() => { const w = Object.values(AwsajAplus.W).find(x => x.k === 'numberline'); return !!w && AwsajAplus.S.stage === w.id && document.querySelector('#apStage').classList.contains('e-top'); }) && Math.abs(st2.h - st1.h) < 4,
      `${label}: top band + size remembered after a reload (${st1.h} / ${st2.h})`);
    await V('after reload');
    // base-ten bundles: a split at the right; drag to the left
    const bu = await openFromBox(p, 'bundles');
    await p.evaluate(id => AwsajAplus.toStage(id), bu); await settle(p);   // tools open as tabs (Tim, 4 Dec); move it out to the stage (⤢)
    ok(await p.evaluate(id => AwsajAplus.S.stage === id && document.querySelector('#apStage').classList.contains('e-right'), bu), `${label}: base-ten bundles split right`);
    await V('split right');
    if (SHOTS && big) await shot(p, `${tag}-${theme}-split`);
    await headDrag(p, bu, [mb.x + 130, mb.y + mb.h / 2]);
    ok(await p.evaluate(id => AwsajAplus.S.stage === id && document.querySelector('#apStage').classList.contains('e-left'), bu), `${label}: bundles moved to a left split`);
    await V('split left');
    // shadow tab: the number line (tucked) → tap = out to its band; float it (⇱), move it; tap = in; tap = out, same place
    await p.click(tabSel('tool:' + nl)); await settle(p);
    s = await st(p);
    ok(s.stage === nl, `${label}: tap the ↗ tab: number line back to its band`);
    await p.click(`#${nl} .ph .ap-fl`, { timeout: 6000 }); await settle(p);
    s = await st(p);
    ok(s.tools.find(t => t.id === nl).where === 'float' && await p.evaluate(id => document.querySelector(`#apTabs .ap-tab[data-id="tool:${id}"]`).classList.contains('shadow'), nl), `${label}: ⇱ floats it, shadow tab`);
    await headDrag(p, nl, [mb.x + 420, mb.y + 200]);
    await V('floating');
    const fl = await box(p, '#' + nl);
    if (SHOTS && big) await shot(p, `${tag}-${theme}-shadow-tab`);
    await p.click(tabSel('tool:' + nl)); await settle(p);
    s = await st(p);
    ok(s.tools.find(t => t.id === nl).where === 'tab' && s.active === 'tool:' + nl, `${label}: tap the shadow tab: in its tab`);
    await V('in tab');
    await p.click(tabSel('tool:' + nl)); await settle(p);
    const fl2 = await box(p, '#' + nl);
    ok(fl2 && Math.abs(fl2.x - fl.x) < 4 && Math.abs(fl2.y - fl.y) < 4 && Math.abs(fl2.w - fl.w) < 6, `${label}: tap again: same place and size ${JSON.stringify(fl)} ${JSON.stringify(fl2)}`);
    await V('floating again');
    // Tidy
    await p.click('#apTeach [data-tidy]', { timeout: 6000 }); await settle(p);
    s = await st(p);
    ok(!s.stage && s.tools.every(t => t.where === 'tab') && s.tools.filter(t => t.tucked).length >= 2, `${label}: Tidy brings everything in ${JSON.stringify(s.tools)}`);
    await V('tidy');
    if (SHOTS && big) await shot(p, `${tag}-${theme}-tidy`);
    await p.click(tabSel('tool:' + bu)); await settle(p);
    ok(await p.evaluate(id => AwsajAplus.S.stage === id && document.querySelector('#apStage').classList.contains('e-left'), bu), `${label}: a tidied tab goes back out where it was`);
    await V('back out');
    // an overlay tool (the ruler) lies on the problem
    const ru = await openFromBox(p, 'ruler');
    s = await st(p);
    ok(ru && s.tools.find(t => t.id === ru).where === 'overlay', `${label}: ruler on the problem`);
    if (SHOTS && !big) await shot(p, `${tag}-${theme}-overlay`);
    await p.click(`#${ru} .ph .x`, { timeout: 6000 }); await settle(p);
    ok(!(await st(p)).tools.some(t => t.id === ru), `${label}: ruler closes`);
    // at most 5 tool tabs: the 6th closes the one used longest ago
    for (const k of ['clock', 'decimalgrid', 'pvchart', 'fractionbar', 'money']) { await openFromBox(p, k); }
    s = await st(p);
    const tools = s.tabs.filter(t => t.startsWith('tool:'));
    ok(tools.length === 5 && s.tabs.slice(0, 3).join() === 'guide,support,contents', `${label}: 5 tool tabs at most ${JSON.stringify(s.tabs)}`);
    ok(await p.evaluate(() => /closed/.test(document.querySelector('#toast').textContent)), `${label}: a toast says which tool closed`);
    await V('cap');
    if (SHOTS && big) await shot(p, `${tag}-${theme}-five-tools`);
    // a split beside the problem on a laptop folds the deck to its rail by itself (the problem stays readable); Tidy: open again.
    // Tools open as tabs (Tim, 4 Dec: tools-frame tab dock): show the Guide tab, then put a fresh split on the stage (the
    // place value chart, ⤢). (A tap on a tab unfolds the deck, so the tab comes first.)
    await p.click(tabSel('guide')); await settle(p);
    await p.evaluate(() => { const w = Object.values(AwsajAplus.W).find(x => x.k === 'pvchart'); if (w) AwsajAplus.toStage(w.id); }); await settle(p);
    s = await st(p);
    const split = s.stage && await p.evaluate(() => document.querySelector('#apStage').classList.contains('split'));
    if (split && W <= 1366) ok(s.autoFold && Math.abs(s.deckW - 76) < 2, `${label}: a split on a laptop folds the deck (${s.deckW})`);
    if (split && W >= 1920) ok(!s.autoFold, `${label}: a split on the board keeps the deck open`);
    await p.click('#apTeach [data-tidy]', { timeout: 6000 }); await settle(p);
    s = await st(p);
    ok(!s.autoFold && s.deckW > 300, `${label}: Tidy: the deck is open again (${s.deckW})`);
    await V('tidy all');
    // fold to a rail, open, resize by the edge (remembered)
    await p.click('#apCollapse', { timeout: 6000 }); await settle(p);
    s = await st(p);
    ok(Math.abs(s.deckW - 76) < 2, `${label}: folded deck is a 76 px rail (${s.deckW})`);
    await V('rail');
    await p.click('#apCollapse', { timeout: 6000 }); await settle(p);
    const w0 = (await st(p)).deckW, e0 = await box(p, '#apEdge');
    await drag(p, [e0.x + e0.w / 2, e0.y + e0.h / 2], [e0.x + e0.w / 2 - 80, e0.y + e0.h / 2]); await settle(p);
    s = await st(p);
    ok(Math.abs(s.deckW - w0 - 80) < 8 || s.deckW > w0 + 20, `${label}: deck resized ${w0} -> ${s.deckW}`);
    await V('deck resized');
    // ⚙ Settings: ONE two-column sheet (menus option A): theme and pen size here only, 56 px switches, actions are buttons,
    // fits the screen without scrolling; the layout switch is a quiet button in the foot, with a confirm
    await p.click('#apSetB', { timeout: 6000 }); await settle(p);
    const sh = await p.evaluate(() => {
      const box = document.querySelector('#apSet .box'), r = box.getBoundingClientRect(), cols = [...box.querySelectorAll('.cols > div')].map(c => c.getBoundingClientRect());
      const sw = [...box.querySelectorAll('[role=switch]')].map(e => { const q = e.getBoundingClientRect(); return [q.width, q.height]; });
      return { th: box.querySelectorAll('[data-th], [data-lk]').length, lookNote: /More/.test((box.querySelector('.sec') || {}).textContent || ''), psz: box.querySelectorAll('[data-psz]').length, whole: !!box.querySelector('[role=switch][data-set=whole]'),
        boxes: box.querySelectorAll('input[type=checkbox]').length, reset: !!box.querySelector('button[data-act=resetplaces]'), classic: !!box.querySelector('.sh-f [data-act=classic]'),
        fits: r.top >= 0 && r.bottom <= innerHeight && box.scrollHeight <= box.clientHeight + 1, twoCols: cols.length === 2 && cols[0].right <= cols[1].left && Math.abs(cols[0].top - cols[1].top) < 2,
        sw, hdrTheme: document.querySelectorAll('#aphdr [data-th], #apTheme, #aphdr [data-lk]').length, penPop: document.querySelectorAll('#apPen [data-sz]').length,
        more: (window.AwsajBar && window.AwsajBar.open(true), [document.querySelectorAll('#sbMore [data-lk]').length, document.querySelectorAll('#sbMore [data-lks]').length]) };
    });
    await p.evaluate(() => window.AwsajBar && window.AwsajBar.open(false));
    // the look moved to More (wave 3): Settings points there; More has Light / Dark / Soft lavender and the Slides choice
    ok(sh.th === 0 && sh.lookNote && sh.more[0] === 3 && sh.more[1] === 2 && sh.psz === 3 && sh.whole && !sh.boxes && sh.reset && sh.classic, `${label}: Settings: pen size, switches, reset is a button, classic in the foot; the look in More ${JSON.stringify(sh)}`);
    ok(sh.fits && sh.twoCols, `${label}: Settings: two columns, fits the screen without scrolling ${JSON.stringify({ fits: sh.fits, two: sh.twoCols })}`);
    ok(sh.sw.length >= 1 && sh.sw.every(([w, h]) => w >= 56 && h >= 56), `${label}: Settings switches >= 56 px ${JSON.stringify(sh.sw)}`);
    ok(!sh.hdrTheme && !sh.penPop, `${label}: theme and pen size in one place each`);
    await contrast(p, label + ' settings');
    // a switch flips and is remembered; the classic player asks first (Cancel keeps A+)
    await p.click('#apSet [data-set=whole]'); await settle(p);
    ok(await p.evaluate(() => document.querySelector('#apSet [data-set=whole]').getAttribute('aria-checked') === 'true' && localStorage.getItem('awsajPlayer:aplus:wholePage') === 'true'), `${label}: Show the whole page switch remembered`);
    await p.click('#apSet [data-set=whole]'); await settle(p);
    await p.click('#apSet [data-act=classic]'); await settle(p);
    ok(await p.evaluate(() => !!document.querySelector('#apSet [data-act=toclassic]') && /classic/i.test(document.querySelector('#apSet .sh-f').textContent)), `${label}: Use the classic player asks first`);
    await p.click('#apSet [data-act=keep]'); await settle(p);
    ok(await p.evaluate(() => document.documentElement.classList.contains('aplus') && !!document.querySelector('#apSet.on [data-act=classic]')), `${label}: Cancel keeps A+`);
    await p.click('#apSet .sh-h [data-x]', { timeout: 6000 }); await settle(p);
    // Lesson ▾: ONE grouped menu (no ≡, no deck ▾, no ⊟ in the deck), Contents once, every row an icon and a word
    await p.click('#apLesson', { timeout: 6000 }); await settle(p);
    const lm = await p.evaluate(() => {
      const m = document.querySelector('#apLessonMenu.on'); if (!m) return null;
      const rows = [...m.querySelectorAll('[data-cmd]')].filter(b => b.getClientRects().length);   // rows on view (the Guide's option C hides Additional supports)
      return { groups: [...m.querySelectorAll('h6')].map(h => h.textContent), contents: rows.filter(b => /Contents/.test(b.textContent)).length,
        noIcon: rows.filter(b => !b.querySelector('svg.ap-ic') || !/[A-Za-z]/.test(b.textContent)).length, small: rows.filter(b => { const r = b.getBoundingClientRect(); return r.height < 56 - 0.5; }).length, smallRows: rows.filter(b => b.getBoundingClientRect().height < 56 - 0.5).map(b => b.dataset.cmd + ' ' + Math.round(b.getBoundingClientRect().height)),
        old: document.querySelectorAll('#apMenu, #apDrawer, #apMore, #apMoreMenu, #apTwo').length, onScreen: (r => r.bottom <= innerHeight && r.right <= innerWidth && r.left >= 0)(m.getBoundingClientRect()),
        hdr: [...document.querySelectorAll('#aphdr button')].filter(b => !b.hidden).map(b => b.textContent.trim()) };
    });
    ok(!!lm && ['This slide', 'Side deck', 'Tools', 'Whole lesson'].every(g => lm.groups.includes(g)), `${label}: Lesson ▾ groups ${JSON.stringify(lm && lm.groups)}`);
    ok(!!lm && lm.contents === 1 && !lm.old && !lm.noIcon && !lm.small && lm.onScreen, `${label}: Lesson ▾: Contents once, no old menus, icon + word rows >= 56 px, on screen ${JSON.stringify(lm)}`);
    await contrast(p, label + ' lesson menu');
    await p.click('#apLessonMenu [data-cmd="go:contents"]'); await settle(p);
    ok((await st(p)).active === 'contents', `${label}: Lesson ▾ → Contents opens the tab`);
    await p.click('#apLesson'); await settle(p);
    await p.click('#apLessonMenu [data-cmd=settings]'); await settle(p);
    ok(await p.evaluate(() => document.querySelector('#apSet').classList.contains('on')), `${label}: Lesson ▾ → Settings`);
    await p.click('#apSet .sh-h [data-x]'); await settle(p);
    // every bar button: a line icon and a word; 🪄 Color and ✨ Reveal look different; captions >= 13 px
    const bb = await p.evaluate(() => {
      const btns = [...document.querySelectorAll('#apbar button')].filter(b => !b.hidden && b.getBoundingClientRect().width && !/^ap(Prev|Next)$/.test(b.id));   // ◀ ▶ frame the problem's name
      const cap = [...document.querySelectorAll('#apbar .ap-cl > i')].map(i => parseFloat(getComputedStyle(i).fontSize));
      const c = document.querySelector('#apTeach [data-ink=color]'), a = document.querySelector('#apTeach [data-ink=answer]');
      return { bad: btns.filter(b => !b.querySelector('svg.ap-ic') || !/[A-Za-z]{2}/.test(b.textContent) || /[\u{1F300}-\u{1FAFF}\u2600-\u27BF]/u.test(b.textContent)).map(b => b.id || b.dataset.ink || b.textContent.trim().slice(0, 12)),
        cap, magic: [c.textContent.trim(), a.textContent.trim(), c.querySelector('path').getAttribute('d') !== a.querySelector('path').getAttribute('d'), getComputedStyle(c.querySelector('svg')).color !== getComputedStyle(a.querySelector('svg')).color] };
    });
    ok(!bb.bad.length, `${label}: every bar button has an icon and a word (${bb.bad.join(', ')})`);
    ok(bb.cap.length >= 3 && bb.cap.every(f => f >= 13), `${label}: bar captions >= 13 px ${JSON.stringify(bb.cap)}`);
    ok(bb.magic[0] === 'Color' && bb.magic[1] === 'Reveal' && bb.magic[2] && bb.magic[3], `${label}: Magic colour and Magic answer labelled and different ${JSON.stringify(bb.magic)}`);
    // feedback 💬 from the bar, a tool and a problem
    await p.click('#apFbB', { timeout: 6000 }); await settle(p);
    ok(await p.evaluate(() => document.querySelector('#fbm').classList.contains('open')), `${label}: 💬 opens the feedback dialog`);
    await p.click('#fbCancel', { timeout: 6000 }); await settle(p);
    // print checklist
    await p.click('#apLesson', { timeout: 6000 }); await settle(p);
    await p.click('#apLessonMenu [data-cmd=print]', { timeout: 6000 }); await settle(p);
    ok(await p.evaluate(() => document.querySelector('#navPrintBox').classList.contains('open') && !!document.querySelector('#navPrintBox [data-pre]')), `${label}: 🖨 Print opens the checklist`);
    await p.keyboard.press('Escape'); await settle(p);
  } catch (e) { ok(false, `${label}: crashed after "${last}": ${e.message.split("\n").slice(0, 3).join(" ")}`); }
  if (process.env.CRASHSHOT) try { await p.screenshot({ path: process.env.CRASHSHOT + "/crash-" + label.replace(/\W+/g, "-") + ".jpg", type: "jpeg" }); } catch (x) { }
  await ctx.close();
}

/* ------------------------------------------------------------------ the gaps closed after the trial build (APLUS.md "Closed")
   1. the kit tools (lessons/player/tk, ⚙ New tools on) in every place: tab, band, split, floating; never scaled, fit their box,
      pop out + resize (the number line widens), shadow tab in / out to the same size, any edge, dark mode, the old tools when off;
      opening a tool in a tab never shrinks the lesson
   2. an overlay tool turns (⟳ handle), remembered, double tap straight, gone in a tab
   3. the Sheet: 💬 by each problem (opens the note about it), ✨ magic answer and 🪄 magic colour, Undo
   4. two tabs at once: side by side (wide screens) or one above the other (1160), swap, off */
async function gaps(browser, slug, W, H, theme) {
  const label = `gaps ${slug} ${W}x${H} ${theme}`;
  const { ctx, p } = await open(browser, slug, W, H, theme, '#slide=3');
  let last = 'open';
  const V = async (step, o) => { last = step; await inv(p, `${label} ${step}`, o); };
  const tkOf = id => p.evaluate(id => { const el = document.getElementById(id); if (!el) return null; const host = el.parentElement.getBoundingClientRect(), r = el.getBoundingClientRect(), root = el.querySelector('.wyt');
    const rr = root && root.getBoundingClientRect(), pb = el.querySelector('.pb2');
    return { tk: !!(root && el._tk), zoom: pb ? pb.style.zoom || '' : '', inHost: r.left >= host.left - 2 && r.right <= host.right + 2 && r.top >= host.top - 2 && r.bottom <= host.bottom + 2,
      rootIn: !!rr && rr.right <= r.right + 2 && rr.bottom <= r.bottom + 2, w: r.width, h: r.height, x: r.left, y: r.top, par: el.parentElement.className, rz: (() => { const z = el.querySelector('.wyrz'); return !!z && getComputedStyle(z).display !== 'none'; })() }; }, id);
  try {
    await p.evaluate(() => { localStorage.removeItem('awsajPlayer:newTools'); localStorage.setItem('awsajPlayer:toolTips', '0'); });   // no first-time tips over the handles
    ok(await p.evaluate(t => document.documentElement.dataset.tkTheme === (t === 'dark' ? 'dark' : 'light'), theme), `${label}: the kit tools follow the A+ theme`);
    // --- 1. a tab tool: the kit's ten frame, in its tab; the lesson keeps its size
    const s0 = (await st(p)).slideT.s;
    await p.evaluate(() => AwsajAplus.openTool({ k: 'tenframe' })); await settle(p);
    let t = await tkOf('p-tenframe'), s = await st(p);
    ok(t && t.tk && /appane-tool/.test(t.par) && t.inHost && t.rootIn && !t.zoom && !t.rz, `${label}: ten frame is the kit tool, fitted in its tab ${JSON.stringify(t)}`);
    ok(Math.abs(s.slideT.s - s0) < 0.002, `${label}: a tool in a tab does not shrink the lesson (${s0} -> ${s.slideT.s})`);
    await V('kit tab');
    if (W === 1366) await shot(p, `${W}-${theme}-kit-tab`);
    // a band: the kit number line, as wide as the stage
    await p.evaluate(() => AwsajAplus.openTool({ k: 'numberline' })); await settle(p); await p.waitForTimeout(300);
    const nl = await p.evaluate(() => (Object.values(AwsajAplus.W).find(w => w.k === 'numberline') || {}).id);
    await p.evaluate(id => AwsajAplus.toStage(id), nl); await settle(p);   // tools open as tabs (Tim, 4 Dec); move it out to the stage (⤢) await p.waitForTimeout(300);
    t = await tkOf(nl); s = await st(p);
    const fr = await p.evaluate(() => AwsajAplus.freeRect());
    ok(t && t.tk && s.stage === nl && t.inHost && !t.zoom && t.w > fr.w * 0.9, `${label}: number line: kit tool in a band as wide as the stage ${JSON.stringify(t)}`);
    await V('kit band');
    // redock to every edge (the same tool, never scaled)
    for (const e of ['top', 'left', 'right', 'bottom']) {
      await p.evaluate(([id, e]) => AwsajAplus.toStage(id, e), [nl, e]); await settle(p);
      t = await tkOf(nl);
      ok(t && t.tk && t.inHost && !t.zoom && await p.evaluate(e => document.querySelector('#apStage').classList.contains('e-' + e), e), `${label}: number line docked ${e} ${JSON.stringify(t)}`);
      await V('kit edge ' + e);
    }
    if (W === 1920) await shot(p, `${W}-${theme}-kit-band`);
    // pop out: a floating kit window with its ⇲ handle; the handle makes it wider (the number line can be widened)
    await p.evaluate(id => AwsajAplus.popOut(id), nl); await settle(p); await p.waitForTimeout(250);
    t = await tkOf(nl);
    ok(t && t.tk && t.rz && !t.zoom, `${label}: number line floats with its resize handle ${JSON.stringify(t)}`);
    const hz = await p.evaluate(id => { const r = document.getElementById(id).querySelector('.wyrz').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }, nl);
    const w0 = t.w;
    await p.evaluate(id => { const el = document.getElementById(id); el.style.left = '20px'; el.style.width = '520px'; }, nl); await settle(p);
    const hz2 = await p.evaluate(id => { const r = document.getElementById(id).querySelector('.wyrz').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }, nl);
    await drag(p, hz2, [hz2[0] + 260, hz2[1]]); await settle(p);
    const t2 = await tkOf(nl);
    ok(t2.w > 520 + 200 && !t2.zoom, `${label}: the floating number line widens by its handle (520 -> ${Math.round(t2.w)}; was ${Math.round(w0)})`);
    void hz;
    await V('kit float');
    // shadow tab: in, then out again at the same place and size
    await p.click(tabSel('tool:' + nl)); await settle(p);
    t = await tkOf(nl);
    ok(t && /appane-tool/.test(t.par) && t.inHost && !t.rz, `${label}: shadow tab brings the kit number line into its tab`);
    await p.click(tabSel('tool:' + nl)); await settle(p); await p.waitForTimeout(200);
    const t3 = await tkOf(nl);
    ok(t3 && Math.abs(t3.w - t2.w) < 6 && Math.abs(t3.x - t2.x) < 6 && t3.rz, `${label}: tapped again it floats at the same place and size (${Math.round(t2.w)} / ${Math.round(t3.w)})`);
    await V('kit shadow out');
    await p.click('#apbar [data-tidy]'); await settle(p);
    // a split: the kit place value chart beside the problem
    await p.evaluate(() => AwsajAplus.openTool({ k: 'pvchart' })); await settle(p); await p.waitForTimeout(250);
    const pv = await p.evaluate(() => (Object.values(AwsajAplus.W).find(w => w.k === 'pvchart') || {}).id);
    await p.evaluate(id => AwsajAplus.toStage(id), pv); await settle(p);   // tools open as tabs (Tim, 4 Dec); move it out to the stage (⤢) await p.waitForTimeout(250);
    t = await tkOf(pv);
    ok(t && t.tk && /st-in/.test(t.par) && t.inHost && t.rootIn && !t.zoom, `${label}: place value chart: kit tool in a split ${JSON.stringify(t)}`);
    await V('kit split');
    await p.click('#apbar [data-tidy]'); await settle(p);
    // ⚙ New tools off: the old tool opens (and on again)
    await p.evaluate(() => { AwsajTK.setBeta(false); document.querySelectorAll('.panel').forEach(x => x.remove()); }); await settle(p);
    await p.evaluate(() => AwsajAplus.openTool({ k: 'numberline' })); await settle(p);
    ok(await p.evaluate(() => { const w = Object.values(AwsajAplus.W).find(x => x.k === 'numberline'); return !!w && w.el.isConnected && !w.el.querySelector('.wyt'); }), `${label}: New tools off: the old number line opens`);
    await p.evaluate(() => { AwsajTK.setBeta(true); document.querySelectorAll('.panel').forEach(x => x.remove()); }); await settle(p);
    await V('kit closed');

    // --- 2. overlay tools turn
    await p.evaluate(() => AwsajAplus.openTool({ k: 'ruler' })); await settle(p);
    const ru = await p.evaluate(() => (Object.values(AwsajAplus.W).find(w => w.k === 'ruler') || {}).id);
    ok(ru && await p.evaluate(id => AwsajAplus.W[id].where === 'overlay' && getComputedStyle(document.getElementById(id).querySelector('.ap-rot')).display !== 'none', ru), `${label}: ruler on the problem with a ⟳ handle`);
    const rh = await p.evaluate(id => { const el = document.getElementById(id), r = el.getBoundingClientRect(), h = el.querySelector('.ap-rot').getBoundingClientRect(); return { c: [r.left + r.width / 2, r.top + r.height / 2], h: [h.left + h.width / 2, h.top + h.height / 2] }; }, ru);
    // turn by about 30 degrees round the centre
    const ang = Math.atan2(rh.h[1] - rh.c[1], rh.h[0] - rh.c[0]) + Math.PI / 6, rad = Math.hypot(rh.h[0] - rh.c[0], rh.h[1] - rh.c[1]);
    await drag(p, rh.h, [Math.max(5, Math.min(W - 5, rh.c[0] + rad * Math.cos(ang))), Math.max(70, Math.min(H - 95, rh.c[1] + rad * Math.sin(ang)))], 14); await settle(p);
    const rot = await p.evaluate(id => parseFloat(document.getElementById(id).querySelector('.pb2').style.rotate) || 0, ru);
    ok(Math.abs(rot) >= 10 && rot % 5 === 0, `${label}: the ruler turned to ${rot}° (snaps to 5°)`);
    ok(await p.evaluate(() => (+localStorage.getItem('awsajPlayer:aplus:rot:ruler') || 0) !== 0), `${label}: its turn is remembered`);
    await V('overlay turned', { overlay: true });
    if (W === 1366) await shot(p, `${W}-${theme}-overlay-turned`);
    await p.evaluate(id => document.getElementById(id).querySelector('.ap-rot').dispatchEvent(new MouseEvent('dblclick', { bubbles: true })), ru); await settle(p);
    ok(await p.evaluate(id => (parseFloat(document.getElementById(id).querySelector('.pb2').style.rotate) || 0) === 0, ru), `${label}: double tap sets it straight`);
    await p.evaluate(id => AwsajAplus.toTab(id), ru); await settle(p);
    ok(await p.evaluate(id => !document.getElementById(id).querySelector('.pb2').style.rotate, ru), `${label}: in its tab it is not turned`);
    await p.evaluate(() => document.querySelectorAll('.panel').forEach(x => x.remove())); await settle(p);

    // --- 4. two tabs at once
    await p.evaluate(() => { AwsajAplus.openTool({ k: 'tenframe' }); }); await settle(p);
    await p.evaluate(() => { AwsajAplus.openTool({ k: 'clock' }); }); await settle(p);
    const twoBtn = async () => { await p.click('#apLesson'); await p.click('#apLessonMenu [data-cmd="two"]'); await settle(p); };
    await twoBtn(); await p.waitForTimeout(250);
    let two = await p.evaluate(() => { const on = [...document.querySelectorAll('#apBody .appane.on')].sort((a, b) => a.classList.contains('p2') - b.classList.contains('p2')), r = on.map(x => x.getBoundingClientRect());
      return { n: on.length, ids: on.map(x => x.dataset.id), side: r.length === 2 && r[0].right <= r[1].left + 1 && Math.abs(r[0].top - r[1].top) < 2, stack: r.length === 2 && r[0].bottom <= r[1].top + 1,
        w: r.map(x => Math.round(x.width)), second: !!document.querySelector('#apTabs .ap-tab.second'), pressed: AwsajAplus.S.two ? 'true' : 'false' }; });
    const wide = W - 560 >= 720;
    ok(two.n === 2 && two.second && two.pressed === 'true' && (wide ? two.side : two.stack), `${label}: two tabs ${wide ? 'side by side' : 'one above the other'} ${JSON.stringify(two)}`);
    ok(!wide || two.w.every(x => x >= 340), `${label}: each of the two tabs is wide enough ${JSON.stringify(two.w)}`);
    const tools2 = await p.evaluate(() => [...document.querySelectorAll('#apBody .appane.on .panel')].map(el => { const h = el.parentElement.getBoundingClientRect(), r = el.getBoundingClientRect(); return r.width > 100 && r.right <= h.right + 2 && r.bottom <= h.bottom + 2; }));
    ok(tools2.length >= 1 && tools2.every(Boolean), `${label}: the tools fit their half ${JSON.stringify(tools2)}`);
    await V('two tabs');
    await shot(p, `${W}-${theme}-two-tabs`);
    // a tap on the second tab swaps them; Guide goes into the first
    const act0 = (await st(p)).active, sec = two.ids.find(x => x !== act0);
    await p.click(tabSel(sec)); await settle(p);
    let s2 = await st(p);
    ok(s2.active === sec && await p.evaluate(() => document.querySelectorAll('#apBody .appane.on').length === 2), `${label}: tapping the second tab swaps the two`);
    await p.click(tabSel('guide')); await settle(p);
    ok(await p.evaluate(() => [...document.querySelectorAll('#apBody .appane.on')].map(x => x.dataset.id).includes('guide') && document.querySelectorAll('#apBody .appane.on').length === 2), `${label}: Guide beside a tool`);
    await V('two tabs guide');
    await twoBtn();
    ok(await p.evaluate(() => document.querySelectorAll('#apBody .appane.on').length === 1 && !document.querySelector('#apBody.two')), `${label}: ⊟ again: one tab`);
    await p.evaluate(() => document.querySelectorAll('.panel').forEach(x => x.remove())); await settle(p);

    // --- 3. the Sheet (the one sheet view): 💬 by each problem, magic answer, magic colour, undo
    if (await p.evaluate(() => !!((window.LESSON || {}).sheetHtml))) {
      await p.click('#apViews [data-v="sheet"]'); await p.waitForTimeout(2600);
      const fb = await p.evaluate(() => { const ids = new Set((AwsajPlayer.sheetMap || []).filter(m => AwsajPlayer.sheetPages()[m.p]).map(m => m.p + '|' + m.q)); return { want: ids.size, got: new Set([...document.querySelectorAll('#sheet .spage .sqfb')].map(x => x.dataset.id)).size }; });
      ok(fb.want > 0 && fb.got >= fb.want, `${label}: Sheet 💬 by every problem ${JSON.stringify(fb)}`);
      const q0 = await p.evaluate(() => { const b = [...document.querySelectorAll('#sheet .spage .sqfb')].find(x => { const r = x.getBoundingClientRect(); return r.width && r.top > 70 && r.bottom < innerHeight - 100 && r.left > 0 && r.right < innerWidth - 80; }); if (!b) return null; const r = b.getBoundingClientRect(); return { q: b.dataset.q, x: r.left + r.width / 2, y: r.top + r.height / 2 }; });
      if (q0) {
        await p.mouse.click(q0.x, q0.y); await settle(p);
        ok(await p.evaluate(() => document.getElementById('fbm').classList.contains('open')), `${label}: Sheet 💬 opens the note about its problem`);
        await p.evaluate(() => document.getElementById('fbm').classList.remove('open'));
      } else ok(false, `${label}: no Sheet 💬 on screen`);
      // a box with an answer and a picture part
      const tg = await p.evaluate(() => {
        const P = AwsajPlayer, pages = P.sheetPages(), out = {};
        for (let i = 0; i < pages.length && !(out.ans && out.col); i++) {
          const sp = pages[i], fr = sp && sp.el.querySelector('iframe.hframe'), d = fr && fr.contentDocument; if (!d) continue;
          for (const prob of d.querySelectorAll('[data-q]')) {
            const R = AwsajMagic.solve(prob, AwsajMagic.sheetAns(prob), true), bx = R.boxes.find(x => R.vals.get(x));
            const at = el => { const r = el.getBoundingClientRect(); return { i, q: prob.dataset.q, fx: (r.left + r.width / 2) / fr.offsetWidth, fy: (r.top + r.height / 2) / fr.offsetHeight }; };
            if (!out.ans && bx) out.ans = Object.assign(at(bx), { v: R.vals.get(bx) });
            const sh = [...prob.querySelectorAll('svg polygon, svg circle')].find(x => { const r = x.getBoundingClientRect(); return r.width > 30 && r.height > 30; });
            if (!out.col && sh) out.col = at(sh);
          }
        }
        return out;
      });
      const tapAt = async g => {
        await p.evaluate(g => { const m = (AwsajPlayer.sheetMap || []).find(x => x.q === g.q && x.p === g.i); if (m) AwsajPlayer.focusSheet(m); }, g); await p.waitForTimeout(900);
        const pt = await p.evaluate(g => { const fr = AwsajPlayer.sheetPages()[g.i].el.querySelector('iframe.hframe'), r = fr.getBoundingClientRect(); return [r.left + g.fx * r.width, r.top + g.fy * r.height]; }, g);
        await p.mouse.click(pt[0], pt[1]); await p.waitForTimeout(400);
      };
      const marks = () => p.evaluate(() => { const o = { n: 0, txt: [], fills: [] };
        AwsajPlayer.sheetPages().forEach(sp => { const d = sp.el.querySelector('iframe.hframe') && sp.el.querySelector('iframe.hframe').contentDocument; if (!d) return;
          o.txt.push(...[...d.querySelectorAll('.mg-a')].map(x => x.textContent)); o.fills.push(...[...d.querySelectorAll('[data-mg-c]')].map(x => x.getAttribute('data-mg-c'))); });
        o.n = o.txt.length + o.fills.length; return o; });
      if (tg.ans) {
        await p.click('#apTeach [data-ink="answer"]'); await p.waitForTimeout(500);
        await tapAt(tg.ans);
        const m = await marks();
        ok(m.txt.includes(String(tg.ans.v)), `${label}: Sheet ✨ magic answer shows ${tg.ans.v} ${JSON.stringify(m)}`);
        await V('sheet magic answer', { overlay: true });
        if (W === 1920 || W === 1160) await shot(p, `${W}-${theme}-sheet-magic`);
        await p.click('#apUndo'); await p.waitForTimeout(300);
        ok((await marks()).txt.length === 0, `${label}: Undo takes the magic answer back`);
      } else ok(false, `${label}: no sheet box with an answer`);
      if (tg.col) {
        await p.click('#apTeach [data-ink="color"]'); await p.waitForTimeout(500);
        const c = await p.evaluate(() => AwsajMagic.color());
        await tapAt(tg.col);
        const m = await marks();
        ok(m.fills.map(x => (x || '').toLowerCase()).includes(c.toLowerCase()), `${label}: Sheet 🪄 magic colour fills the part ${c} ${JSON.stringify(m)}`);
        await p.click('#apTeach [data-ink="color"]'); await p.waitForTimeout(200);
      }
      await p.click('#apTeach [data-ink="point"]'); await settle(p);
      await V('sheet after magic');
    }
  } catch (e) { ok(false, `${label}: crashed after "${last}": ${e.message.split('\n').slice(0, 3).join(' ')}`); }
  await ctx.close();
}

/* ------------------------------------------------------------------ one sheet (Tim, 28 Nov: "we don't need sheet and pdf view")
   Two views, Slides | Sheet; Lesson ▾ → Whole lesson → Open the PDF opens sheet.pdf in a new tab; Print still opens the
   checklist with its link to the PDF; an old saved "pdf" view (and #view=pdf) lands on the Sheet; a lesson with no
   sheet.html (the page is served without LESSON.sheetHtml) shows its PDF in the Sheet view, pens on, magic pens off + a note.
   Screenshots of the switch -> lessons/_kit/handoff/team/qa/one_sheet/ with --shots. */
const ONE_SHOTS = SHOTS ? path.resolve(__dirname, '../qa/one_sheet') : null;
async function oneSheet(browser, slug, W, H, theme) {
  const label = `one-sheet ${slug} ${W}x${H} ${theme}`;
  let { ctx, p } = await open(browser, slug, W, H, theme);
  let last = 'open';
  const V = async (step, o) => { last = step; await inv(p, `${label} ${step}`, o); };
  try {
    const views = await p.evaluate(() => [...document.querySelectorAll('#apViews button')].map(b => b.dataset.v + ':' + b.textContent.trim()));
    ok(views.join() === 'slides:Slides,sheet:Sheet', `${label}: the switch is Slides | Sheet ${JSON.stringify(views)}`);
    ok(await p.evaluate(() => !document.getElementById('appdf') && !document.querySelector('[data-v=pdf]')), `${label}: no PDF view`);
    if (ONE_SHOTS && W === 1366) { fs.mkdirSync(ONE_SHOTS, { recursive: true }); await p.waitForTimeout(260); await p.screenshot({ path: path.join(ONE_SHOTS, `aplus-${theme}-${W}-slides.png`) }); }
    await p.click('#apViews [data-v=sheet]'); await p.waitForTimeout(1800);
    let s = await st(p);
    ok(s.view === 'sheet' && !!s.sheetQ && await p.evaluate(() => document.querySelectorAll('#sheet .spage iframe.hframe').length > 0), `${label}: Sheet = the interactive sheet (sheet.html) ${s.sheetQ}`);
    ok(await p.evaluate(() => !document.querySelector('#apTeach .ap-mgc').disabled && !document.getElementById('apPdfNote').classList.contains('on')), `${label}: magic pens on the Sheet`);
    await V('sheet');
    if (ONE_SHOTS && W === 1366) { await p.waitForTimeout(260); await p.screenshot({ path: path.join(ONE_SHOTS, `aplus-${theme}-${W}-sheet.png`) }); }
    // the S key goes back and forth between the two views
    await p.keyboard.press('s'); await p.waitForTimeout(900);
    ok((await st(p)).view === 'slides', `${label}: S → Slides`);
    await p.keyboard.press('s'); await p.waitForTimeout(1400);
    ok((await st(p)).view === 'sheet', `${label}: S → Sheet`);
    // Lesson ▾ → Whole lesson → Open the PDF: sheet.pdf in a new tab
    await p.click('#apLesson'); await settle(p);
    const row = await p.evaluate(() => { const b = document.querySelector('#apLessonMenu [data-cmd=pdf]'); if (!b) return null; let h = b.previousElementSibling; while (h && h.tagName !== 'H6') h = h.previousElementSibling; return { t: b.textContent, grp: h && h.textContent }; });
    ok(row && /^Open the PDF/.test(row.t) && row.grp === 'Whole lesson', `${label}: Lesson ▾ → Whole lesson → Open the PDF ${JSON.stringify(row)}`);
    if (ONE_SHOTS && W === 1366) { await p.waitForTimeout(200); await p.screenshot({ path: path.join(ONE_SHOTS, `aplus-${theme}-${W}-lesson-menu.png`) }); }
    // (headless Chromium downloads a PDF instead of showing it: the tab opens; window.open is watched for its address)
    await p.evaluate(() => { window.__opened = []; const o = window.open; window.open = function (u, ...r) { window.__opened.push(new URL(u, location.href).href); return o.call(window, u, ...r); }; });
    const tabP = ctx.waitForEvent('page', { timeout: 8000 }).catch(() => null);
    await p.click('#apLessonMenu [data-cmd=pdf]');
    const tab = await tabP, opened = await p.evaluate(() => window.__opened);
    ok(!!tab && opened.length === 1 && /\/sheet\.pdf$/.test(opened[0]), `${label}: Open the PDF opens sheet.pdf in a new tab ${JSON.stringify(opened)}`);
    if (tab) await tab.close(); await settle(p);
    // Print: the print checklist, with the real PDF one tap away
    await p.click('#apLesson'); await settle(p);
    await p.click('#apLessonMenu [data-cmd=print]'); await p.waitForTimeout(500);
    const pr = await p.evaluate(() => { const b = document.getElementById('navPrintBox'), a = b && [...b.querySelectorAll('.pp-more a')].find(x => /sheet\.pdf$/.test(x.href)); return { open: !!b && b.classList.contains('open'), pdf: a ? a.href : null, txt: (b && b.querySelector('.pp-more') || {}).textContent }; });
    ok(pr.open && pr.pdf && /^Open the PDF/.test(pr.txt), `${label}: Print opens the checklist with Open the PDF → sheet.pdf ${JSON.stringify(pr)}`);
    await p.keyboard.press('Escape'); await settle(p);
    const lid = await p.evaluate(() => LESSON.id || location.pathname);
    await ctx.close();

    // an old saved "pdf" view (from the three-view switch) lands on the Sheet
    ctx = await browser.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1, colorScheme: theme });
    await ctx.addInitScript(lid => { try {
      if (sessionStorage.getItem('seeded')) return; sessionStorage.setItem('seeded', '1');
      localStorage.setItem('awsajPlayer:layout', 'aplus');
      localStorage.setItem('lesson:' + lid + ':mode', JSON.stringify('pdf'));
      localStorage.setItem('awsajPlayer:aplus:deck:' + lid, JSON.stringify({ view: 'pdf', active: 'guide' }));
    } catch (e) { } }, lid);
    p = await ctx.newPage(); await p.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } }); CUR = p; p.errs = [];
    p.on('pageerror', e => p.errs.push(String(e)));
    await p.route(/workers\.dev/, r => r.abort());
    await p.goto(BASE + slug + '/index.html?layout=aplus&bar=full');
    await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && !document.documentElement.classList.contains('aplus-boot'), null, { timeout: 15000 });
    await p.waitForTimeout(1800);
    s = await st(p);
    ok(s.view === 'sheet' && await p.evaluate(() => document.body.classList.contains('ap-v-sheet') && document.body.classList.contains('sheetmode') && document.querySelector('#apViews [data-v=sheet]').classList.contains('on')), `${label}: a saved "pdf" view opens on the Sheet (${s.view})`);
    ok(!p.errs.length, `${label}: no errors with a saved "pdf" view ${p.errs.slice(0, 2)}`);
    await V('saved pdf → sheet');
    // #view=pdf (an old deep link) lands on the Sheet too
    await p.evaluate(() => { try { Object.keys(localStorage).filter(k => /:mode$|aplus:deck:/.test(k)).forEach(k => localStorage.removeItem(k)); } catch (e) { } });
    await p.goto(BASE + slug + '/index.html?layout=aplus&bar=full#view=pdf'); await p.reload();
    await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && !document.documentElement.classList.contains('aplus-boot'), null, { timeout: 15000 });
    await p.waitForTimeout(1500);
    ok((await st(p)).view === 'sheet', `${label}: #view=pdf opens the Sheet`);
    await ctx.close();

    // a lesson with no sheet.html, only its sheet PDF: the PDF in the Sheet view, pens on, magic pens off, a note
    ({ ctx, p } = await (async () => {
      const c = await browser.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1, colorScheme: theme });
      await c.addInitScript(() => { try { localStorage.setItem('awsajPlayer:layout', 'aplus'); } catch (e) { } });
      const pg = await c.newPage(); await pg.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } }); CUR = pg; pg.errs = [];
      pg.on('pageerror', e => pg.errs.push(String(e)));
      await pg.route(/workers\.dev/, r => r.abort());
      await pg.route(new RegExp(slug + '/index\\.html'), async r => { const res = await r.fetch(); const b = (await res.text()).replace(/"sheetHtml":\s*"sheet\.html",?\s*/, ''); r.fulfill({ response: res, body: b }); });
      await pg.route(new RegExp(slug + '/sheet\\.html'), r => r.fulfill({ status: 404, body: 'gone' }));
      await pg.goto(BASE + slug + '/index.html?layout=aplus&bar=full#slide=1');
      await pg.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && !document.documentElement.classList.contains('aplus-boot'), null, { timeout: 15000 });
      await pg.waitForTimeout(700);
      return { ctx: c, p: pg };
    })());
    ok(await p.evaluate(() => !LESSON.sheetHtml && /\.pdf$/.test(LESSON.sheet)), `${label}: fallback lesson has only sheet.pdf`);
    await p.click('#apViews [data-v=sheet]');
    await p.waitForFunction(() => document.querySelectorAll('#sheet .spage canvas.sink').length > 0, null, { timeout: 15000 }).catch(() => { });
    await p.waitForTimeout(1500);
    const fb = await p.evaluate(() => ({ view: AwsajAplus.view(), pdfPages: document.querySelectorAll('#sheet .spage:not(.hpage) canvas').length, html: document.querySelectorAll('#sheet iframe.hframe').length,
      mg: [...document.querySelectorAll('#apTeach .ap-mgc, #apTeach .ap-mga')].map(b => b.disabled), note: (() => { const n = document.getElementById('apPdfNote'); return n.classList.contains('on') && getComputedStyle(n).display !== 'none' ? n.textContent : ''; })() }));
    ok(fb.view === 'sheet' && fb.pdfPages >= 2 && !fb.html, `${label}: fallback: the PDF's pages in the Sheet view ${JSON.stringify(fb)}`);
    // S13 (Tim, 10 Dec): Magic color stays on for pen shapes; Magic answer is off
    ok(fb.mg.length === 2 && !fb.mg[0] && fb.mg[1] && /PDF only/.test(fb.note), `${label}: fallback: Magic answer off, Magic color on, with a note ${JSON.stringify(fb)}`);
    await p.keyboard.press('Shift+M'); await p.waitForTimeout(200);
    ok(await p.evaluate(() => !AwsajMagic.mode()), `${label}: fallback: Shift+M does not turn Magic answer on`);
    // the pen still writes on the PDF page
    await p.click('#apTeach [data-ink=pen]'); await settle(p);
    const ip = await p.evaluate(() => { const r = AwsajAplus.problemRect(); return [r.x + r.w * .3, r.y + r.h * .5]; });
    await drag(p, ip, [ip[0] + 80, ip[1] + 20]);
    await p.click('#apTeach [data-ink=point]'); await settle(p);
    const n = await p.evaluate(() => Object.values(JSON.parse(localStorage.getItem('lesson:' + (LESSON.id || location.pathname) + ':sheet') || '{}')).reduce((a, l) => a + (l || []).length, 0));
    ok(n >= 1, `${label}: fallback: the pen writes on the PDF page`);
    ok(!p.errs.length, `${label}: fallback: no errors ${p.errs.slice(0, 2)}`);
    if (ONE_SHOTS && W === 1366) { await p.waitForTimeout(260); await p.screenshot({ path: path.join(ONE_SHOTS, `aplus-${theme}-${W}-pdf-only-fallback.png`) }); }
    await p.click('#apViews [data-v=slides]'); await p.waitForTimeout(700);
    ok(await p.evaluate(() => !document.querySelector('#apTeach .ap-mgc').disabled && !document.getElementById('apPdfNote').classList.contains('on')), `${label}: fallback: magic pens back on the slides`);
  } catch (e) { ok(false, `${label}: crashed after "${last}": ${e.message.split('\n').slice(0, 3).join(' ')}`); }
  await ctx.close();
}

/* ------------------------------------------------------------------ readable drawings (tool_read): the tools a teacher
   opens from the Tools menu on g2-multiples-of-10 (I Do 2, "16 × 10 with ten frames"). At 1036 x 710 every tool's smallest
   drawing text is >= 14 px (>= 18 px at 1366 x 768) and grows with A+; the drawing is not cut off at the sides; a band tool
   (number line, bar model) shows its whole drawing without scrolling; the tool opens with the problem's own set-up. */
const READ_TOOLS = ['numberline', 'barmodel', 'multchart', 'tenframe', 'partwhole', 'countingstick', 'bundles', 'hundred', 'pvchart'];
async function readable(browser, W, H, theme) {
  const slug = 'g2-multiples-of-10', min = W >= 1300 ? 18 : W >= 1100 ? 16 : 14, label = `readable ${W}x${H} ${theme}`;
  if (!fs.existsSync(path.resolve(__dirname, '../../../../', slug))) return;
  for (const k of READ_TOOLS) {
    const { ctx, p } = await open(browser, slug, W, H, theme, '#slide=9');
    try {
      await p.evaluate(() => { try { localStorage.setItem('awsajPlayer:toolTips', '0'); } catch (e) { } });
      await p.evaluate(k => AwsajAplus.openTool({ k }), k); await settle(p); await p.waitForTimeout(500);
      const m = () => p.evaluate(k => {
        const el = [...document.querySelectorAll('.panel.wyp')].find(x => x._tk && x._tk.def.key === k), t = el && el._tk; if (!t) return null;
        const svg = t.svg(), sc = svg && svg.getScreenCTM() ? svg.getScreenCTM().a : 0, pr = el.getBoundingClientRect(), sr = svg.getBoundingClientRect(), main = t.root.querySelector('.wy-main');
        const px = [...svg.querySelectorAll('text')].filter(x => x.textContent.trim() && x.getBBox().width > 0).map(x => parseFloat(getComputedStyle(x).fontSize) * sc);
        return { z: t.z, cfg: t.cfg, min: px.length ? Math.min(...px) : null, n: px.length, inSide: sr.left >= pr.left - 1 && sr.right <= pr.right + 1, scroll: main.scrollHeight > main.clientHeight + 1, place: t.def.place };
      }, k);
      const a = await m();
      if (!ok(!!a, `${label} ${k}: opens from the Tools menu`)) continue;
      if (a.n) ok(a.min >= min - 0.05, `${label} ${k}: smallest drawing text ${a.min.toFixed(1)} px >= ${min}`);
      ok(a.inSide, `${label} ${k}: the drawing is not cut off at the sides`);
      if (a.place === 'band') ok(!a.scroll, `${label} ${k}: the band shows the whole drawing without scrolling`);
      if (k === 'bundles') ok(a.cfg.tens === 16, `${label} ${k}: opens with the problem's set-up (16 tens) ${JSON.stringify(a.cfg)}`);
      if (k === 'hundred') ok(a.cfg.multiples === 10, `${label} ${k}: a lesson about multiples of 10 shades the multiples of 10 ${JSON.stringify(a.cfg)}`);
      // A+ (Bigger writing): the drawing's text grows too
      await p.evaluate(k => { const el = [...document.querySelectorAll('.panel.wyp')].find(x => x._tk && x._tk.def.key === k); el._tk.setZoom(el._tk.z + 0.15); }, k);
      await p.waitForTimeout(450);
      const b = await m();
      if (a.n && b.n) ok(b.min > a.min + 0.5, `${label} ${k}: A+ makes the drawing's text bigger (${a.min.toFixed(1)} -> ${b.min.toFixed(1)} px)`);
      await p.evaluate(k => { const el = [...document.querySelectorAll('.panel.wyp')].find(x => x._tk && x._tk.def.key === k); el._tk.setZoom(1); }, k);
      await inv(p, `${label} ${k}`);
      if (W === 1036) await shot(p, `readable-${k}-${W}x${H}-${theme}`);
    } catch (e) { ok(false, `${label} ${k}: ${e.message.split('\n')[0]}`); }
    await ctx.close();
  }
}

(async () => {
  const browser = await chromium.launch();
  if (flag('--one-sheet-only')) {
    for (const [W, H] of SIZES) for (const t of THEMES) { console.log(`one sheet ${W}x${H} ${t}`); await oneSheet(browser, opt('--one-sheet') || 'g2-hundreds', W, H, t); }
    await browser.close(); console.log(`${passes} passed, ${fails} failed`); if (fails) console.log(failList.slice(0, 40).join('\n')); process.exit(fails ? 1 : 0);
  }
  if (flag('--gaps-only')) {
    for (const [W, H] of SIZES) for (const t of THEMES) { console.log(`gaps ${W}x${H} ${t}`); await gaps(browser, opt('--gaps') || 'g2-hundreds', W, H, t); }
    await browser.close(); console.log(`${passes} passed, ${fails} failed`); if (fails) console.log(failList.slice(0, 40).join('\n')); process.exit(fails ? 1 : 0);
  }
  const t0 = Date.now();
  const feat = (opt('--features') || 'g2-hundreds,g4-equivalent-fractions-and-decimals-tenths').split(',').filter(s => LESSONS.includes(s) || opt('--features'));
  if (!flag('--no-main')) for (const slug of LESSONS) for (const [W, H] of SIZES) for (const t of THEMES) {
    console.log(`${slug} ${W}x${H} ${t}`);
    await mainFlow(browser, slug, W, H, t);
  }
  const FS = [[1920, 1080, 'light'], [1366, 768, 'dark'], [1160, 825, 'light']].filter(f => SIZES.some(s => s[0] === f[0]));
  if (!flag('--no-features')) for (const slug of feat) for (const [W, H, t] of FS) await features(browser, slug, W, H, t);
  if (!flag('--no-readable')) for (const [W, H, t] of [[1036, 710, 'light'], [1366, 768, 'dark']]) { console.log(`readable ${W}x${H} ${t}`); await readable(browser, W, H, t); }
  if (!flag('--no-gaps')) for (const [W, H] of SIZES) for (const t of THEMES) { console.log(`gaps ${W}x${H} ${t}`); await gaps(browser, opt('--gaps') || 'g2-hundreds', W, H, t); }
  if (!flag('--no-one-sheet')) for (const [W, H] of SIZES) for (const t of THEMES) { console.log(`one sheet ${W}x${H} ${t}`); await oneSheet(browser, opt('--one-sheet') || 'g2-hundreds', W, H, t); }
  await browser.close();
  if (SHOTS) console.log('screenshots: ' + shots.length + ' in ' + SHOTS);
  console.log(`${passes} passed, ${fails} failed (${Math.round((Date.now() - t0) / 1000)} s)`);
  if (fails) { const c = {}; failList.forEach(f => { const k = f.replace(/^[^:]*: /, '').replace(/[\d.]+/g, '#').slice(0, 70); c[k] = (c[k] || 0) + 1; }); console.log('by kind:', JSON.stringify(c, null, 1)); }
  process.exit(fails ? 1 : 0);
})();
