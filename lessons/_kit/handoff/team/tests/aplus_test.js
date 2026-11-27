// A+ "Calm stage with tabs" in the real player (lessons/_kit/handoff/team/APLUS.md). The checks of the approved mockup
// (handoff/fable/mockups/test_mockups.js runA2 / featuresA2), ported to real lessons.
//   python3 -m http.server PORT   (at the repo root; pick a free port)   then
//   node lessons/_kit/handoff/team/tests/aplus_test.js PORT [--quick] [--shots] [--only slug,slug] [--sizes 1920x1080,1366x768] [--themes light,dark]
// Every lesson, at every size and theme (main flow): A+ is on (setting via localStorage, as ⚙ Settings would set it); the pinned
// tabs Guide / Support / Contents, the Guide shows this problem's teacher wording; ◀ ▶ through the problems (the slide's boxes
// focus one by one); ★ best tool opens at its place (tab / band / split / overlay); 🧰 a band tool and a split tool; Tidy;
// Sheet and PDF views keep the tabs, the stage tool and the problem in focus; dark mode toggle remembered.
// Invariants after EVERY step: the whole problem is on screen and not covered (except an overlay tool, by design), no
// horizontal page scroll, no console errors, touch targets >= 44 px (tabs >= 56 px), WCAG AA text contrast of the chrome.
// Features (g2-hundreds and g4 tenths, at 1920x1080 light and 1366x768 dark): focus a box by tapping, pen writes while focused,
// a drag lets go, ▶ through the Check boxes, Contents in the slides and the PDF, the PDF camera (no jump at the threshold, the
// page follows the finger, tap to focus, + − page ⇟), band across views with ink per view, dock edges by dragging the title bar,
// the divider, remembered after a reload, split left / right, shadow tab (tap in, tap out to the same place and size), Tidy,
// overlay tool, at most 5 tool tabs (toast), fold / resize the deck (remembered).
// Screenshots (deviceScaleFactor 1, jpg) -> lessons/_kit/handoff/team/qa/aplus/ with --shots.
'use strict';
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
  const p = await ctx.newPage(); CUR = p;
  p.errs = [];
  p.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource|tracker|workers\.dev|ERR_/.test(m.text())) p.errs.push(m.text()); });
  p.on('pageerror', e => p.errs.push(String(e)));
  await p.route(/workers\.dev/, r => r.abort());
  await p.goto(BASE + slug + '/index.html' + hash);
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
      const li = await p.evaluate(() => { const r = document.querySelector('#stage section.on .ylist > li').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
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
        ok(pieces || (t && (want === 'tab' ? t.where === 'tab' : want === 'overlay' ? t.where === 'overlay' : t.where === 'stage')), `${label}: ★ ${k} opens at its place (${want}) ${JSON.stringify(s.tools)}`);
        await V('best tool ' + k);
        if (big && slug === 'g2-hundreds') await shot(p, `${W}-${theme}-best-tool`);
      }
    }
    // 🧰: a band tool, then a split tool (the band goes into its tab, tucked)
    const nl = await openFromBox(p, 'numberline');
    s = await st(p);
    ok(nl && s.stage === nl, `${label}: number line as a band ${JSON.stringify(s.stage)}`);
    await V('band');
    const bu = await openFromBox(p, 'bundles');
    s = await st(p);
    ok(bu && s.stage === bu && s.tools.find(t => t.id === nl).tucked, `${label}: base-ten bundles as a split; number line tucked ${JSON.stringify(s.tools)}`);
    await V('split');
    if (SHOTS && slug === 'g4-equivalent-fractions-and-decimals-tenths' && theme === 'light') await shot(p, `${W}-${theme}-split`);
    // views: tabs and the stage tool stay; the problem stays whole and in focus
    for (const v of ['sheet', 'pdf', 'slides']) {
      const dis = await p.evaluate(v => document.querySelector(`#apViews [data-v=${v}]`).disabled, v);
      if (dis) continue;
      await p.click(`#apViews [data-v=${v}]`); await p.waitForTimeout(v === 'slides' ? 500 : 1400);
      s = await st(p);
      ok(s.view === v && s.stage === bu && s.tabs.length >= 5, `${label}: ${v}: tabs and split stay ${JSON.stringify({ view: s.view, stage: s.stage, tabs: s.tabs })}`);
      if (v !== 'slides') ok(!!s.sheetQ && !s.free, `${label}: ${v}: a problem in focus ${s.sheetQ}`);
      await V(v);
      if (SHOTS && slug === 'g2-hundreds' && v !== 'slides' && (W !== 1920 || theme === 'dark')) await shot(p, `${W}-${theme}-${v}`);
    }
    // Tidy: everything comes in
    await p.click('#apTeach [data-tidy]', { timeout: 6000 }); await settle(p);
    s = await st(p);
    ok(!s.stage && s.tools.every(t => t.where === 'tab'), `${label}: Tidy brings every tool in ${JSON.stringify(s.tools)}`);
    await V('tidy');
    await contrast(p, label);
    // the Support tab
    await p.click(tabSel('support')); await settle(p);
    ok(await p.evaluate(() => !!document.querySelector('.appane[data-id=support].on .ap-gtop')), `${label}: Support tab`);
    await V('support'); await contrast(p, label + ' support');
    await p.click(tabSel('contents')); await settle(p);
    ok(await p.evaluate(() => document.querySelectorAll('.appane[data-id=contents].on .ct-p').length > 3), `${label}: Contents tab lists the problems`);
    await V('contents');
    if (!QUICK && W === 1366) {
      // dark / light toggle, remembered over a reload with the tabs
      const before = await st(p);
      await p.click('#apTheme', { timeout: 6000 }); await settle(p);
      const other = theme === 'dark' ? 'light' : 'dark';
      ok(await p.evaluate(() => document.documentElement.dataset.theme) === other, `${label}: ☾/☀ switches the theme`);
      await contrast(p, label + ' toggled');
      await p.reload(); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready); await p.waitForTimeout(900);
      const after = await st(p);
      ok(await p.evaluate(() => document.documentElement.dataset.theme) === other, `${label}: theme remembered`);
      ok(after.tabs.join() === before.tabs.join() && Math.abs(after.deckW - before.deckW) < 2, `${label}: tabs and width remembered ${before.tabs} -> ${after.tabs}`);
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
    for (let i = 0; i < Math.min(4, nb); i++) {
      await p.click(`#apCam [data-cell="${i}"]`, { timeout: 6000 }); await settle(p);
      const g = await p.evaluate(() => ({ pick: AwsajPlayer.pick(), pk: (document.querySelector('#guideBody .gq.gpick .gqh') || {}).textContent || '', shown: [...document.querySelectorAll('#guideBody .gthis .gq')].filter(x => x.offsetParent).length,
        pos: document.querySelector('#apPos span').textContent, sup: (document.querySelector('.appane[data-id=support] .ap-pp') || {}).textContent }));
      ok(g.pick === i && g.shown === 1 && g.pk.replace('💬', '').trim() === g.pos && g.sup === g.pos, `${label}: Guide / Support follow box ${i + 1} ${JSON.stringify(g)}`);
      await V('box ' + (i + 1));
    }
    // tap a box on the whole slide: it is focused (frame outside, rest dimmed)
    await p.click('#apCam [data-cam=slide]', { timeout: 6000 }); await settle(p);
    ok((await st(p)).released, `${label}: ⤢ Slide lets go of the box`);
    const cell = await p.evaluate(() => { const r = AwsajPlayer.probs()[1].getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
    await p.mouse.click(cell[0], cell[1]); await settle(p);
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
    // Contents: a You Do problem on the slides, the same on the PDF
    await p.click(tabSel('contents')); await settle(p);
    const yd = await p.evaluate(() => { const t = AwsajNav.toc.findIndex(x => x.sec === 'You Do'); return t >= 0 && AwsajNav.toc[t].items.length > 2 ? t : -1; });
    if (yd >= 0) {
      await p.click(`.appane[data-id=contents] [data-cp="${yd}"][data-ci="2"]`, { timeout: 6000 }); await settle(p);
      s = await st(p);
      const lab = await p.evaluate(t => AwsajNav.toc[t].items[2].label, yd);
      ok(await p.evaluate(() => (AwsajPlayer.currentProblem() || {}).label) === lab, `${label}: Contents → ${lab}`);
      await V('contents you do');
      if (SHOTS && big) await shot(p, `${tag}-${theme}-contents`);
      await p.click('#apViews [data-v=pdf]'); await p.waitForTimeout(1600);
      s = await st(p);
      ok(s.view === 'pdf' && await p.evaluate(() => (AwsajPlayer.currentProblem() || {}).label) === lab && !s.free, `${label}: PDF keeps ${lab} in focus (${s.sheetQ})`);
      await V('pdf you do');
    } else { await p.click('#apViews [data-v=pdf]'); await p.waitForTimeout(1600); }
    // the PDF camera: under the threshold nothing moves; past it, the page lets go with no jump, then follows the finger
    const vp = await box(p, '#appdf'), mid = [vp.x + (vp.w - (await st(p)).deckW) * .5, vp.y + vp.h * .5];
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
    await p.click('#apCam [data-cam=out]', { timeout: 6000 }); await settle(p);
    if (SHOTS && big) await shot(p, `${tag}-${theme}-pdf-free`);
    // tap a problem on the free page: it is focused
    const tgt = await p.evaluate(() => { const pg = AwsajAplus.pdfPages(); const m = (AwsajPlayer.sheetMap || []).find(x => x.p === AwsajAplus.cam().pageAt().pg && x !== AwsajPlayer.nav.sheetQ()) || (AwsajPlayer.sheetMap || [])[0]; if (!m || !pg[m.p]) return null;
      const r = pg[m.p].el.getBoundingClientRect(); return { q: m.q, x: r.left + r.width * (m.l + m.r) / 2, y: r.top + r.height * (m.t + m.b) / 2 }; });
    if (tgt && tgt.x > vp.x + 90 && tgt.y > vp.y && tgt.y < vp.y + vp.h) {
      await p.mouse.click(tgt.x, tgt.y); await settle(p);
      s = await st(p);
      ok(s.sheetQ === tgt.q && !s.free, `${label}: tap a problem on the free page focuses it (${s.sheetQ} / ${tgt.q})`);
      await V('pdf tap focus');
    }
    // camera buttons
    const sc0 = await p.evaluate(() => AwsajAplus.cam().pageAt().pg);
    await p.click('#apCam [data-cam=in]', { timeout: 6000 }); await settle(p);
    ok((await st(p)).free, `${label}: ＋ zooms (free)`);
    await p.click('#apCam [data-cam=page]', { timeout: 6000 }); await settle(p);
    const pa = await p.evaluate(() => AwsajAplus.cam().pageAt());
    if (pa.n > 1) {
      const dir = pa.pg < pa.n - 1 ? 'down' : 'up';
      await p.click(`#apCam [data-cam=${dir}]`, { timeout: 6000 }); await settle(p);
      ok(await p.evaluate(() => AwsajAplus.cam().pageAt().pg) === pa.pg + (dir === 'down' ? 1 : -1), `${label}: page ${dir} from p. ${pa.pg + 1}`);
    }
    await p.click('#apCam [data-cam=focus]', { timeout: 6000 }); await settle(p);
    ok(!(await st(p)).free, `${label}: ⊙ focus again`);
    await V('pdf focus again');
    if (SHOTS && big) await shot(p, `${tag}-${theme}-pdf-focus`);
    // pen on the PDF (its own ink), then back to the slides: ink per view
    await p.click('#apTeach [data-ink=pen]', { timeout: 6000 }); await settle(p);
    const ip = await p.evaluate(() => { const r = AwsajAplus.problemRect(); return [r.x + r.w * .3, r.y + r.h * .5]; });
    await drag(p, ip, [ip[0] + 80, ip[1] + 20]);
    await p.click('#apTeach [data-ink=point]', { timeout: 6000 }); await settle(p);
    const pdfInk = await p.evaluate(() => Object.values(JSON.parse(localStorage.getItem('lesson:' + (LESSON.id || location.pathname) + ':pdfink') || '{}')).reduce((a, l) => a + l.length, 0));
    ok(pdfInk >= 1, `${label}: the pen writes on the PDF`);
    await p.click('#apViews [data-v=slides]', { timeout: 6000 }); await settle(p);
    // a band tool across views
    const nl = await openFromBox(p, 'numberline');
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
    // a split beside the problem on a laptop folds the deck to its rail by itself (the problem stays readable); Tidy: open again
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
    // ⚙ Settings: the layout switch, theme, dim slides
    await p.click('#apSetB', { timeout: 6000 }); await settle(p);
    ok(await p.evaluate(() => document.querySelectorAll('#apSet [data-th]').length === 3 && !!document.querySelector('#apSet [data-set=dim]') && document.querySelector('#apSet [data-set=aplus]').checked), `${label}: Settings: A+ switch, Theme, Dim slides`);
    await contrast(p, label + ' settings');
    await p.click('#apSet [data-x]', { timeout: 6000 }); await settle(p);
    // feedback 💬 from the bar, a tool and a problem
    await p.click('#apFbB', { timeout: 6000 }); await settle(p);
    ok(await p.evaluate(() => document.querySelector('#fbm').classList.contains('open')), `${label}: 💬 opens the feedback dialog`);
    await p.click('#fbCancel', { timeout: 6000 }); await settle(p);
    // print checklist
    await p.click('#apPrint', { timeout: 6000 }); await settle(p);
    ok(await p.evaluate(() => document.querySelector('#navPrintBox').classList.contains('open') && !!document.querySelector('#navPrintBox [data-pre]')), `${label}: 🖨 Print opens the checklist`);
    await p.keyboard.press('Escape'); await settle(p);
  } catch (e) { ok(false, `${label}: crashed after "${last}": ${e.message.split("\n").slice(0, 3).join(" ")}`); }
  if (process.env.CRASHSHOT) try { await p.screenshot({ path: process.env.CRASHSHOT + "/crash-" + label.replace(/\W+/g, "-") + ".jpg", type: "jpeg" }); } catch (x) { }
  await ctx.close();
}

(async () => {
  const browser = await chromium.launch();
  const t0 = Date.now();
  const feat = (opt('--features') || 'g2-hundreds,g4-equivalent-fractions-and-decimals-tenths').split(',').filter(s => LESSONS.includes(s) || opt('--features'));
  if (!flag('--no-main')) for (const slug of LESSONS) for (const [W, H] of SIZES) for (const t of THEMES) {
    console.log(`${slug} ${W}x${H} ${t}`);
    await mainFlow(browser, slug, W, H, t);
  }
  const FS = [[1920, 1080, 'light'], [1366, 768, 'dark'], [1160, 825, 'light']].filter(f => SIZES.some(s => s[0] === f[0]));
  if (!flag('--no-features')) for (const slug of feat) for (const [W, H, t] of FS) await features(browser, slug, W, H, t);
  await browser.close();
  if (SHOTS) console.log('screenshots: ' + shots.length + ' in ' + SHOTS);
  console.log(`${passes} passed, ${fails} failed (${Math.round((Date.now() - t0) / 1000)} s)`);
  if (fails) { const c = {}; failList.forEach(f => { const k = f.replace(/^[^:]*: /, '').replace(/[\d.]+/g, '#').slice(0, 70); c[k] = (c[k] || 0) + 1; }); console.log('by kind:', JSON.stringify(c, null, 1)); }
  process.exit(fails ? 1 : 0);
})();
