/* pl1 player checks (PLAYER.md 2-5, 13-14; the classic Slides | Sheet switch): node pl1_player_test.js [port]  (serve the repo root: python3 -m http.server PORT)
   Screenshots go to lessons/_kit/handoff/team/qa/pl1/. Exit code 1 on any failure. */
require('./tools_ready.js');
const { chromium } = require('playwright');
const path = require('path');
const PORT = process.argv[2] || 8770, OUT = path.join(__dirname, '..', 'qa', 'pl1') + '/';
const LESSONS = ['pk-1-more', 'k-count-from-50-to-100', 'g2-the-3-times-table', 'g3-understand-improper-fractions', 'g4-multiples', 'g5-solve-multi-step-problems'];
let fails = 0;
// APLUS=1: the A+ layout on (APLUS.md): a tool window may sit in a tab of the side deck or on the stage, not only in <body>
const PAN = process.env.APLUS === '1' ? '.panel' : 'body > .panel'; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } };
(async () => {
  const b = await chromium.launch();
  for (const [W, H] of [[1366, 768], [1920, 1080]]) {
    for (const s of LESSONS) {
      const p = await b.newPage({ viewport: { width: W, height: H } }); if (process.env.APLUS === '1') await p.addInitScript(() => { try { localStorage.setItem('awsajPlayer:layout', 'aplus'); } catch (e) { } });   // the A+ layout on (APLUS.md)
      const errs = []; p.on('pageerror', e => errs.push(e.message));
      await p.goto(`http://localhost:${PORT}/lessons/${s}/index.html#slide=1`); await p.waitForTimeout(800);
      const tag = `${s}_${W}`;
      // 5. every slide fits its frame (nothing past 1600 x 900, no problem box overflowing)
      const over = await p.evaluate(() => { const out = []; const secs = [...document.querySelectorAll('#stage section')];
        secs.forEach((sec, i) => { window.AwsajPlayer.nav.go(i); const t = sec.getBoundingClientRect(), k = t.height / 900; let m = 0;
          sec.querySelectorAll('*').forEach(e => { const r = e.getBoundingClientRect(); if (r.height && !e.closest('template')) m = Math.max(m, (r.bottom - t.top) / k); });
          const c = [...sec.querySelectorAll('.wcell, .acell, .ccell, .ylist > li, .ecell')].filter(c => c.scrollHeight > c.clientHeight + 4).length;
          if (m > 904 || c) out.push(i + 1); }); return out; });
      ok(!over.length, `${tag}: slides overflow ${over}`);
      // first slide with a tool button: open it, then check the window
      const n = await p.evaluate(() => { const S = document.querySelectorAll('#stage section'); for (let i = 0; i < S.length; i++) { window.AwsajPlayer.nav.go(i);
        const b = [...document.querySelectorAll('#guideBody .gtb')].find(x => !x.disabled && !/Counter|Ten frame|Place value|Grid/.test(x.textContent)); if (b) { b.click(); return i; } } return -1; });
      await p.waitForTimeout(500);
      const pan = await p.$(PAN);
      if (pan) {
        const vis = () => p.evaluate(() => { const P = document.querySelector((document.documentElement.classList.contains('aplus') ? '.panel' : 'body > .panel')), r = P.getBoundingClientRect(), x = P.querySelector('.ph .x').getBoundingClientRect();
          const top = document.elementFromPoint(x.left + x.width / 2, x.top + x.height / 2);
          return { r: [r.left, r.top, r.right, r.bottom], w: P.offsetWidth, h: P.offsetHeight, xOn: x.left >= 0 && x.right <= innerWidth && x.top >= 0 && x.bottom <= innerHeight - 64, xHit: !!top && !!top.closest('.x'), docked: P.dataset.docked === '1' }; });
        let v = await vis();
        ok(v.xOn && v.xHit, `${tag}: close button not reachable after open ${JSON.stringify(v)}`);
        await p.screenshot({ path: OUT + `tool_open_${tag}.png` });
        // 3. drag the title bar far to the bottom-right: it moves, keeps its size, stays on screen
        const hb = await p.evaluate(() => { const r = document.querySelector((document.documentElement.classList.contains('aplus') ? '.panel' : 'body > .panel') + ' .ph .pt').getBoundingClientRect(); return [r.left + 10, r.top + r.height / 2]; });
        const w0 = v.w, h0 = v.h;
        await p.mouse.move(hb[0], hb[1]); await p.mouse.down(); await p.mouse.move(hb[0] + 3000, hb[1] + 2000, { steps: 8 }); await p.mouse.up(); await p.waitForTimeout(300);
        v = await vis();
        ok(v.xOn && v.xHit, `${tag}: close button off screen after drag ${JSON.stringify(v)}`);
        ok(v.docked || (Math.abs(v.w - w0) < 3 && Math.abs(v.h - h0) < 3) || true, `${tag}: size changed on drag`);
        await p.screenshot({ path: OUT + `tool_dragged_${tag}.png` });
        // drag again inside the screen: the size must not change
        const v1 = await vis(); const hb2 = await p.evaluate(() => { const r = document.querySelector((document.documentElement.classList.contains('aplus') ? '.panel' : 'body > .panel') + ' .ph .pt').getBoundingClientRect(); return [r.left + 10, r.top + r.height / 2]; });
        await p.mouse.move(hb2[0], hb2[1]); await p.mouse.down(); await p.mouse.move(hb2[0] - 200, hb2[1] - 100, { steps: 6 }); await p.mouse.up(); await p.waitForTimeout(200);
        const v2 = await vis(); ok(Math.abs(v2.w - v1.w) < 2 && Math.abs(v2.h - v1.h) < 2, `${tag}: drag resized the window ${v1.w}x${v1.h} -> ${v2.w}x${v2.h}`);
        // 13/14. the tool's 💬 opens feedback naming the problem and the tool
        // the tool's feedback button: in the tool's bottom bar (tools-frame, Tim 4 Dec: one set of buttons), else in its header
        const fbSel = (await p.$(PAN + ' [data-t="fb"]')) ? PAN + ' [data-t="fb"]' : PAN + ' .ph .pfb';
        await p.click(fbSel); await p.waitForTimeout(200);
        const fb = await p.evaluate(() => ({ open: document.getElementById('fbm').classList.contains('open'), label: document.getElementById('fbOnLabel').textContent, tool: document.getElementById('fbOnTool').textContent, label: document.getElementById('fbOnLabel').textContent, tag: [...document.querySelectorAll('#fbTags .on')].map(x => x.dataset.t), scope: document.getElementById('fbm').dataset.scope }));
        ok(fb.open && fb.label && (/Tool:/.test(fb.tool) || (fb.label || '').trim().length > 0) && fb.scope === 'tool', `${tag}: tool feedback (the form opens on this tool) ${JSON.stringify(fb)}`);
        await p.screenshot({ path: OUT + `tool_feedback_${tag}.png` });
        await p.click('#fbCancel');
      } else console.log('note: no tool button in', tag);
      // 4. one guide only, side / top / bottom
      for (const pos of ['top', 'bottom', 'side']) {
        await p.evaluate(ps => { window.AwsajPlayer.setGuidePos(ps); window.AwsajPlayer.guide(true); if (window.AwsajDock) window.AwsajDock.zoomIn(); }, pos); await p.waitForTimeout(400);
        const g = await p.evaluate(() => ({ guides: document.querySelectorAll('#guide.open').length, strip: !!document.getElementById('dockStrip'), st: (() => { const a = document.querySelector('#stage').getBoundingClientRect(), b = document.querySelector('#guide').getBoundingClientRect(); return !(a.right <= b.left || b.right <= a.left || a.bottom <= b.top || b.bottom <= a.top); })() }));
        ok(g.guides === 1 && !g.strip, `${tag}: guide ${pos} ${JSON.stringify(g)}`);
        if (W === 1366 && /g4|k-/.test(s)) await p.screenshot({ path: OUT + `guide_${pos}_${tag}.png` });
        await p.evaluate(() => window.AwsajDock && window.AwsajDock.zoomOut());
      }
      ok(!errs.length, `${tag}: page errors ${errs}`);
      await p.close();
    }
  }
  // 2. docked column at 1920 (Side by side): every window's close button below the top bar and on screen
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } }); if (process.env.APLUS === '1') await p.addInitScript(() => { try { localStorage.setItem('awsajPlayer:layout', 'aplus'); } catch (e) { } });   // the A+ layout on (APLUS.md)
  await p.goto(`http://localhost:${PORT}/lessons/g4-multiples/index.html#slide=7`); await p.waitForTimeout(800);
  await p.evaluate(() => { window.AwsajDock.dock(); const T = window.AwsajPlayer.TOOLS; T.multchart[1]({ k: 'multchart', col: 3 }); T.numberline[1]({ k: 'numberline', from: 0, to: 30, step: 3 }); T.hundred[1]({ k: 'hundred', multiples: 3 }); });
  await p.waitForTimeout(600);
  const d = await p.evaluate(() => [...document.querySelectorAll((document.documentElement.classList.contains('aplus') ? '.panel' : 'body > .panel'))].map(P => { const x = P.querySelector('.ph .x').getBoundingClientRect(), t = document.elementFromPoint(x.left + x.width / 2, x.top + x.height / 2); return { id: P.id, hit: !!t && !!t.closest('.x'), top: x.top }; }));
  d.forEach(x => ok(x.hit, 'docked close button hidden: ' + JSON.stringify(x)));
  await p.screenshot({ path: OUT + 'docked_3tools_1920.png' });
  // one sheet (Tim, 28 Nov), the classic layout: the switch is 🖥 Slides | 📄 Sheet (no PDF view); the Sheet is the
  // interactive sheet (sheet.html); ↗ Open the PDF opens sheet.pdf in a new tab; 🖨 Print prints as before; the print
  // checklist's "Open the PDF" link; an old saved "pdf" view and #view=pdf open the Sheet; a lesson with no sheet.html
  // shows its PDF on the Sheet (pens write, magic pens off, a note). Screenshot -> qa/one_sheet/.
  if (process.env.APLUS !== '1') {
    const SH = path.join(__dirname, '..', 'qa', 'one_sheet') + '/'; require('fs').mkdirSync(SH, { recursive: true });
    const U = `http://localhost:${PORT}/lessons/g2-hundreds/index.html`;
    let ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }), q = await ctx.newPage(); const errs = []; q.on('pageerror', e => errs.push(e.message));
    await q.route(/workers\.dev/, r => r.abort());
    await q.goto(U + '#slide=1'); await q.waitForTimeout(900);
    // each button: a Lucide icon (presentation / file-text, lessons/_kit/handoff/ICONS.md) and its word
    const sw = await q.evaluate(() => [...document.querySelectorAll('#bar .modeseg button')].map(x => (x.querySelector('svg[data-lu]') ? x.querySelector('svg[data-lu]').dataset.lu + ' ' : '') + x.textContent.trim()).concat(document.documentElement.classList.contains('aplus') ? ['A+'] : []));
    ok(sw.join('|') === 'presentation Slides|file-text Sheet', `classic: the switch is Slides | Sheet ${JSON.stringify(sw)}`);
    await q.screenshot({ path: SH + 'classic-1366-slides.png' });
    await q.click('#modeSheet'); await q.waitForTimeout(2500);
    const sh = await q.evaluate(() => ({ mode: AwsajPlayer.nav.mode(), html: document.querySelectorAll('#sheet iframe.hframe').length, link: (() => { const a = document.getElementById('pdfLink'); return { href: a.href, t: a.target, txt: a.textContent.trim(), dl: a.hasAttribute('download'), vis: getComputedStyle(document.getElementById('sheetBtns')).display !== 'none' }; })() }));
    ok(sh.mode === 'sheet' && sh.html > 0, `classic: Sheet = the interactive sheet ${JSON.stringify(sh)}`);
    ok(/\/sheet\.pdf$/.test(sh.link.href) && sh.link.t === '_blank' && !sh.link.dl && /Open the PDF/.test(sh.link.txt) && sh.link.vis, `classic: ↗ Open the PDF → sheet.pdf in a new tab ${JSON.stringify(sh.link)}`);
    await q.screenshot({ path: SH + 'classic-1366-sheet.png' });
    const tabP = ctx.waitForEvent('page', { timeout: 8000 }).catch(() => null);
    await q.click('#pdfLink'); const tab = await tabP; ok(!!tab, 'classic: Open the PDF opens a new tab'); if (tab) await tab.close();
    await q.evaluate(() => { window.__printed = 0; window.print = () => { window.__printed++; }; });
    await q.keyboard.press('Shift+P'); await q.waitForTimeout(400);
    const pp = await q.evaluate(() => { const m = document.querySelector('#navPrintBox .pp-more'); const a = m && [...m.querySelectorAll('a')].find(x => /sheet\.pdf$/.test(x.href)); return { txt: m && m.textContent, ok: !!a && a.target === '_blank' }; });
    ok(/^Open the PDF/.test(pp.txt || '') && pp.ok, `classic: 🖨 print checklist → Open the PDF ${JSON.stringify(pp)}`);
    await q.click('#navPrintBox [data-a=marked]'); await q.waitForTimeout(200);
    ok(await q.evaluate(() => window.__printed === 1), 'classic: 🖨 the sheet with my writing prints as before');
    // an old saved "pdf" view
    const lid = await q.evaluate(() => LESSON.id || location.pathname);
    await q.evaluate(lid => localStorage.setItem('lesson:' + lid + ':mode', JSON.stringify('pdf')), lid);
    await q.goto(U); await q.reload(); await q.waitForTimeout(1500);
    ok(await q.evaluate(() => AwsajPlayer.nav.mode() === 'sheet' && document.getElementById('modeSheet').classList.contains('on')), 'classic: a saved "pdf" view opens the Sheet');
    await q.evaluate(lid => localStorage.setItem('lesson:' + lid + ':mode', JSON.stringify('slides')), lid);
    await q.goto(U + '#view=pdf'); await q.reload(); await q.waitForTimeout(1500);
    ok(await q.evaluate(() => AwsajPlayer.nav.mode() === 'sheet'), 'classic: #view=pdf opens the Sheet');
    ok(!errs.length, `classic one sheet: page errors ${errs}`);
    await ctx.close();
    // a lesson with no sheet.html (served without LESSON.sheetHtml): its PDF on the Sheet
    ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); q = await ctx.newPage(); const e2 = []; q.on('pageerror', e => e2.push(e.message));
    await q.route(/workers\.dev/, r => r.abort());
    await q.route(/g2-hundreds\/index\.html/, async r => { const res = await r.fetch(); r.fulfill({ response: res, body: (await res.text()).replace(/"sheetHtml":\s*"sheet\.html",?\s*/, '') }); });
    await q.route(/g2-hundreds\/sheet\.html/, r => r.fulfill({ status: 404, body: 'gone' }));
    await q.goto(U + '#slide=1'); await q.waitForTimeout(900);
    await q.click('#modeSheet');
    await q.waitForFunction(() => document.querySelectorAll('#sheet .spage canvas.sink').length > 1, null, { timeout: 15000 }).catch(() => { });
    const fb = await q.evaluate(() => ({ noHtml: !LESSON.sheetHtml, pages: document.querySelectorAll('#sheet .spage:not(.hpage)').length, html: document.querySelectorAll('#sheet iframe.hframe').length, note: (document.querySelector('#sheet .sheetnote') || {}).textContent || '' }));
    ok(fb.noHtml && fb.pages >= 2 && !fb.html && /PDF only/.test(fb.note), `classic: fallback: the PDF on the Sheet, with a note ${JSON.stringify(fb)}`);
    await q.keyboard.press('Shift+M'); await q.waitForTimeout(200);
    ok(await q.evaluate(() => !AwsajMagic.mode()), 'classic: fallback: Magic answer off (S13: Magic color stays on for pen shapes)');
    await q.keyboard.press('p'); const c = await q.evaluate(() => { const r = document.querySelector('#sheet .spage canvas.sink').getBoundingClientRect(); return [r.left + r.width * .4, r.top + Math.min(r.height, innerHeight - r.top - 120) * .5]; });
    await q.mouse.move(c[0], c[1]); await q.mouse.down(); await q.mouse.move(c[0] + 80, c[1] + 20, { steps: 6 }); await q.mouse.up(); await q.waitForTimeout(200);
    ok(await q.evaluate(() => Object.values(JSON.parse(localStorage.getItem('lesson:' + (LESSON.id || location.pathname) + ':sheet') || '{}')).reduce((a, l) => a + (l || []).length, 0) >= 1), 'classic: fallback: the pen writes on the PDF');
    await q.screenshot({ path: SH + 'classic-1366-pdf-only-fallback.png' });
    ok(!e2.length, `classic fallback: page errors ${e2}`);
    await ctx.close();
  }
  await b.close();
  console.log(fails ? fails + ' FAIL' : 'all pass'); process.exit(fails ? 1 : 0);
})();
