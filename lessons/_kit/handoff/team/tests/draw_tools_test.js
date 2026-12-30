/* Draw tools (Tim, 5 Dec, night; handoff/draw-tools/STATUS.md): the pen rail, Magic color, the bottom bar's Tools, Magic
   color and Show answer buttons.
     python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/draw_tools_test.js PORT
   - pen rail (A+; Tim, 6 Dec, layout C; one-top-bar layout "ly44", 19 Dec): a narrow rail at the left, under the
     lesson-parts bar and clear of the slide, a word under every icon: Pointer, Pen, Magic pen, Zoom + −, Focus, Undo, Redo;
     no page navigation. Under the slide and the Guide one slim bottom bar: Back, the count, Next, Clear, Show answer, all
     with words; Slides | PDF and More sit in the top bar; the unit strip is a pop-up, not an always-visible strip.
     The Pen and the Magic pen carry their colour dot; tapped again each opens its flyout: the colours, the SAME Size and
     Transparency sliders, Eraser and Clear; a stroke takes the size and transparency; both remembered
   - Clear acts at once (no pop-up); Undo brings back a Clear and an eraser drag (ink and Magic marks); Redo does them again
   - Magic color flyout: its direction line, a Transparency slider under it
   - Magic color fills: an answer box, a whole word, a number, a picture part (at half transparency), a choice card,
     a round answer bubble, on the slides, the PDF view, the You Do pop-up (a picture shown big), the Steps view and the
     Regenerate pop-up; the same colour again clears it; Clear and the Eraser clear it
   - bottom bar: no Tools button (it is in More, and opens the tools menu); Magic color on the bar on a lesson, a homework
     paper, a warm-up paper and the PDF view
   - Show answer: on every slide and sheet page with an answer; a paper's student view opens its key view with the answer
   - Clear: nothing left after Clear on the slide, a box or picture shown big, the Steps pop-up, a PDF view page and the
     PDF view's Regenerate pop-up */
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require('./long_steps');
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8982);
const BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));

async function open(b, url, opt) {
  const ctx = await b.newContext(Object.assign({ viewport: { width: 1366, height: 768 } }, opt || {}));
  const p = await ctx.newPage(); p.errs = [];
  p.dialogs = 0; p.on('dialog', d => { p.dialogs++; d.accept().catch(() => { }); });   // Clear never asks (Tim, 6 Dec): counted
  p.on('pageerror', e => p.errs.push(String(e)));
  const [u, h] = url.split('#'), lay = /[?&]layout=/.test(u) ? 'bar=simple' : 'layout=aplus&bar=simple';
  await p.goto(BASE + u + (u.includes('?') ? '&' : '?') + lay + (h ? '#' + h : ''), { waitUntil: 'load' });
  await p.waitForFunction(() => window.AwsajPlayer && window.AwsajMagic && window.AwsajBar && window.AwsajBar.ready, null, { timeout: 20000 }).catch(() => { });
  await wait(1500);
  return p;
}
// the middle of an element (in the page or, for the sheet, inside its page frame)
const mid = (p, sel) => p.evaluate(s => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); return r.width ? [r.left + r.width / 2, r.top + r.height / 2] : null; }, sel);
// the middle of a word in a root's text (not in a picture)
const wordAt = (p, root, w) => p.evaluate(([root, w]) => {
  const R = document.querySelector(root); if (!R) return null;
  const tw = document.createTreeWalker(R, NodeFilter.SHOW_TEXT);
  while (tw.nextNode()) {
    const n = tw.currentNode, re = new RegExp('(^|[^A-Za-z0-9])(' + w + ')(?![A-Za-z0-9])'), m = re.exec(n.data);
    if (!m || n.parentNode.closest('svg, button, .mg-a')) continue;
    const k = m.index + m[1].length, r = document.createRange(); r.setStart(n, k); r.setEnd(n, k + m[2].length);
    const b = r.getBoundingClientRect(), x = b.left + Math.min(b.width / 2, 6 + b.width / 4), y = b.top + b.height / 2;
    const top = b.width && b.top > 0 && b.bottom < innerHeight - 100 && document.elementFromPoint(x, y);   // really on top (not under a bar)
    if (top && (top === n.parentNode || n.parentNode.contains(top) || top.contains(n.parentNode))) return [x, y];
  }
  return null;
}, [root, w]);
// the rail's Colour flyout open (its colours, sizes and sliders)
// the flyout of the pen in use (the Magic pen's while Magic color is on): its colours, the Size and Transparency sliders, Eraser, Clear
const fly = async (p, w) => { await p.evaluate(w => window.AwsajAplus.fly(w || (window.AwsajMagic.mode() === 'color' ? 'magic' : 'pen')), w || null); await wait(200); };
// layout C: in A+ the pens left the bottom bar for the rail; this presses the bar's button where it has one, else the same
// pen's own button (it toggles the same way)
const sbPress = id => { const b = document.querySelector(`#sbar [data-sb="${id}"]`); if (b && b.offsetWidth) return b.click();
  const k = { pen: 'pen', eraser: 'eraser', mgcolor: 'color', mganswer: 'answer' }[id]; document.querySelector(`#apTeach [data-ink="${k}"]`).click(); };
const tap = async (p, pt) => { await p.mouse.click(pt[0], pt[1]); await wait(250); };
const marks = (p, root) => p.evaluate(r => { const R = document.querySelector(r) || document; return {
  bg: R.querySelectorAll('[data-mg-bg]').length, tx: [...R.querySelectorAll('.mg-tx')].map(s => s.dataset.mgTx + ':' + s.textContent),
  fill: [...R.querySelectorAll('[data-mg-fill], [data-mg="cell"]')].map(s => +(s.getAttribute('data-mg-a') || s.getAttribute('fill-opacity') || 1)) }; }, root);

(async () => {
  const b = await chromium.launch();
  const LES = 'lessons/g3-convert-improper-fractions-to-mixed-numbers/index.html';

  /* ---------------- 1. the pen rail (Tim, 6 Dec, layout C) */
  {
    const T = 'pen rail';
    const p = await open(b, LES + '#slide=11');
    await p.evaluate(() => { localStorage.removeItem('awsajPlayer:penW'); localStorage.removeItem('awsajPlayer:penT'); });
    await p.click('#apPen [data-rk=pen]'); await wait(400);
    ok(await p.evaluate(() => window.AwsajPlayer.tool() === 'pen' && document.querySelector('#apPen .ap-fly').hidden), `${T}: the rail's Pen turns the pen on (its flyout stays shut)`);
    const rail = await p.evaluate(() => { const r = document.getElementById('apPen'), b = r.getBoundingClientRect(), st = document.getElementById('stage').getBoundingClientRect();
      return { l: b.left, r: b.right, t: b.top, bt: b.bottom, stL: st.left, keys: [...r.querySelectorAll(':scope > button:not(.ap-opt)')].map(x => x.dataset.rk || x.dataset.pa),
        dots: [...r.querySelectorAll(':scope > [data-rk=pen] .mini, :scope > [data-rk=color] .mini')].length, nav: r.querySelectorAll('[data-pa=up], [data-pa=down], [data-pa=page]').length,
        bottomBar: !!document.querySelector('.ap-pop#apPen, #apPen.ap-pop'),
        out: [...r.querySelectorAll(':scope > button:not(.ap-opt)')].filter(x => { const q = x.getBoundingClientRect(); return q.bottom > b.bottom + 1 || q.top < b.top - 1; }).length }; });
    // ly44 (19 Dec): the rail is 72 px so every icon has its word under it (it was 48 px of icons only)
    const railW = await p.evaluate(() => { const parts = document.getElementById('coachRow'), bot = document.getElementById('lyBot');
      return { pb: parts ? parts.getBoundingClientRect().bottom : 0, bb: bot ? bot.getBoundingClientRect().top : innerHeight,
        words: [...document.querySelectorAll('#apPen > button:not(.ap-opt)')].filter(x => x.offsetWidth).map(x => (getComputedStyle(x, '::after').content || '').replace(/^"|"$/g, '').replace(/^none$/, '')) }; });
    ok(rail.l === 0 && rail.r <= 80 && rail.t >= railW.pb - 1 && rail.bt <= railW.bb + 1, `${T}: a narrow rail (80 px or less) at the left, between the lesson-parts bar and the bottom bar (${rail.l}..${rail.r}, ${rail.t}..${rail.bt})`);
    ok(railW.words.length >= 10 && railW.words.every(w => w.length > 1), `${T}: a word under every rail icon (${railW.words.join(',')})`);
    ok(rail.stL >= rail.r, `${T}: the slide is clear of the rail (slide left ${Math.round(rail.stL)})`);
    ok(rail.keys.join() === 'point,pen,hl,color,board,zin,zout,focus,undo,redo,fs' && !rail.nav, `${T}: Pointer, Pen, Highlight, Magic pen, Board (M21), Zoom + −, Focus, Undo, Redo, Full screen (lower left); no page navigation (${rail.keys})`);
    ok(rail.dots === 2, `${T}: the Pen and the Magic pen carry their colour dot`);
    ok(!rail.bottomBar && rail.out === 0, `${T}: no pen bar at the bottom; every button on screen (${rail.out} off)`);
    // ly44 (19 Dec, design 44a): the buttons are one slim bottom bar under the slide and the Guide (they were an icon row at
    // the foot of the right panel): one row, at the foot of the screen, clear of the slide, the rail and the Guide
    const foot = await p.evaluate(() => { const bot = document.getElementById('lyBot'), R = e => e.getBoundingClientRect(), r = R(bot);
      const vis = [...bot.querySelectorAll('#sbar .sb-in > [data-sb], #sbar .sb-in > #sbCount, #lyUnit')].filter(x => x.offsetWidth && !x.hidden);
      const bs = vis.map(x => { const q = R(x); return { id: x.dataset.sb || x.id, l: q.left, r: q.right, t: q.top, b: q.bottom, w: (x.querySelector('.sb-w, .ly-ut small, b') || x).textContent.trim() }; });
      const over = el => { const q = R(el); return bs.some(b => b.l < q.right - 1 && q.left < b.r - 1 && b.t < q.bottom - 1 && q.top < b.b - 1); };
      return { inBot: bs.every(b => b.t >= r.top - 1 && b.b <= r.bottom + 1), top: r.top, bt: r.bottom, h: r.height, row: bs.every(b => Math.abs((b.t + b.b) / 2 - (r.top + r.bottom) / 2) < 8),
        ids: bs.filter(b => b.id !== 'lyUnit').map(b => b.id), order: bs.every((b, i) => !i || b.l >= bs[i - 1].r - 0.5), words: bs.filter(b => b.id !== 'sbCount').map(b => b.w),
        clear: !over(document.getElementById('stage')) && !over(document.getElementById('apPen')) && !over(document.getElementById('apdeck')),
        view: [...document.querySelectorAll('#aphdr [data-lv]')].filter(x => x.offsetWidth).map(x => x.dataset.lv), more: !!document.querySelector('#aphdr #sbMoreBtn'),
        strip: (() => { const q = document.getElementById('seqbar'); return !q || !q.offsetWidth || !!q.closest('#lyUnitPop'); })(),
        bar: getComputedStyle(document.documentElement).getPropertyValue('--ap-bar').trim() }; });
    ok(foot.inBot && foot.row && foot.order && foot.clear && Math.abs(foot.bt - 768) < 2 && foot.h <= 60, `${T}: the buttons are one row in the bottom bar, at the foot of the screen, clear of the slide, the rail and the Guide (${JSON.stringify(foot)})`);
    ok(foot.ids.join() === 'back,sbCount,next,clear,answer' && foot.words.join() === 'Back,Next,Clear,Show answer' && foot.view.join() === 'slides,pdf,both' && foot.more,
      `${T}: Back, the count, Next, Clear (S12, Tim 10 Dec: the word Clear), Show answer, each with its word; Slides | PDF | Both and More in the top bar (${foot.ids} / ${foot.words} / ${foot.view} / More ${foot.more})`);
    ok(parseFloat(foot.bar) <= 60 && foot.strip, `${T}: a slim bottom bar (--ap-bar ${foot.bar}, 60 px or less); the unit strip is not always on screen (it opens from Unit)`);
    // the two flyouts: the same sliders, laid out the same way
    const flyOf = w => p.evaluate(w => { window.AwsajAplus.fly(w); const pop = document.querySelector('#apPen .ap-fly'), b = pop.getBoundingClientRect();
      const sl = [...pop.querySelectorAll('.ap-sl')].map(l => { const i = l.querySelector('input'); return [l.querySelector('span').textContent, i.min, i.max, i.step, Math.round(i.getBoundingClientRect().width)].join(':'); });
      const order = [...pop.children].map(c => c.matches('.ap-fh') ? 'head' : c.matches('.ap-fsw') ? 'colours' : c.matches('.ap-sls') ? 'sliders' : c.matches('.ap-frow') ? 'tools' : c.matches('.hint') ? 'hint' : c.matches('[data-fbm]') ? 'fb' : '?');
      return { open: !pop.hidden, l: b.left, r: b.right, sl, order, cols: [...pop.querySelectorAll('[data-col], [data-mgc]')].map(s => (s.dataset.col || s.dataset.mgc).toUpperCase()),
        tools: [...pop.querySelectorAll('.ap-frow [data-pa]')].map(x => x.dataset.pa), w: Math.round((pop.querySelector('.ap-sw') || pop).getBoundingClientRect().width) }; }, w);
    const pf = await flyOf('pen'), mf = await flyOf('magic');
    const mgc = await p.evaluate(() => [...document.querySelectorAll('#mgPal [data-mgc]')].map(b => b.dataset.mgc.toUpperCase()));
    ok(pf.cols.join() === ['#111111', ...mgc].join() && mgc.length >= 6 && mf.cols.join() === mgc.join(), `${T}: Pen: black and the Magic palette; Magic pen: the Magic palette (${pf.cols} / ${mf.cols})`);
    ok(pf.open && pf.l >= 48 && pf.r <= 1366 && pf.w <= 44, `${T}: the flyout opens beside the rail (${pf.l}..${pf.r}, swatch ${pf.w} px)`);
    ok(pf.order.slice(0, 4).join() === 'head,colours,sliders,tools' && mf.order.slice(0, 4).join() === 'head,colours,sliders,tools', `${T}: colours, then the sliders, then Eraser and Clear, in both (${pf.order} / ${mf.order})`);
    ok(pf.sl.length === 2 && pf.sl.join() === mf.sl.join() && /^Size:/.test(pf.sl[0]) && /^Transparency:0:90:5/.test(pf.sl[1]), `${T}: the same two sliders, Size and Transparency, same range (${pf.sl} / ${mf.sl})`);
    ok(pf.tools.join() === 'eraser,clear' && mf.tools.join() === 'eraser,clear', `${T}: Eraser and Clear in both flyouts`);
    await p.evaluate(() => window.AwsajAplus.fly(null));
    // the tab beside the pen that is on opens its flyout; a tap again closes it (Tim, 23 Dec: the Pen itself turns the pen off)
    await p.click('#apPen .ap-opt'); await wait(200);
    ok(await p.evaluate(() => !document.querySelector('#apPen .ap-fly').hidden && document.querySelector('#apPen .ap-fh').textContent === 'Pen'), `${T}: the Pen's tab opens its flyout`);
    await p.click('#apPen .ap-opt'); await wait(200);
    ok(await p.evaluate(() => document.querySelector('#apPen .ap-fly').hidden && window.AwsajPlayer.tool() === 'pen'), `${T}: again: the flyout closes, the pen stays on`);
    // the size and the transparency (input events, as a finger would), then the colour (the flyout closes), then a stroke
    await p.click('#apPen .ap-opt'); await wait(200);
    await p.evaluate(() => { const set = (k, v) => { const r = document.querySelector(`#apPen [data-sl=${k}]`); r.value = v; r.dispatchEvent(new Event('input', { bubbles: true })); }; set('w', 14); set('t', 50); }); await wait(100);
    await p.click('#apPen [data-col="#FB8C00"]'); await wait(150);
    ok(await p.evaluate(() => document.querySelector('#apPen .ap-fly').hidden && document.querySelector('#apPen [data-rk=pen] .mini').style.background.replace(/\s/g, '') === 'rgb(251,140,0)'), `${T}: a colour picked: the flyout closes, the Pen's dot shows it`);
    const ir = await p.evaluate(() => { const r = document.getElementById('ink').getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; });
    await p.mouse.move(ir[0] + ir[2] * 0.3, ir[1] + ir[3] * 0.75); await p.mouse.down();
    await p.mouse.move(ir[0] + ir[2] * 0.5, ir[1] + ir[3] * 0.78, { steps: 8 }); await p.mouse.up(); await wait(200);
    const st = await p.evaluate(() => { const k = Object.keys(localStorage).find(x => /:ink$/.test(x) && localStorage.getItem(x).includes('FB8C00')); const s = k ? Object.values(JSON.parse(localStorage.getItem(k))).flat().pop() : null; return s ? { c: s.c, w: s.w, a: s.a } : null; });
    ok(st && st.c === '#FB8C00' && st.w === 14 && st.a === 0.5, `${T}: the stroke has the size and transparency (${JSON.stringify(st)})`);
    const px = await p.evaluate(() => { const c = document.getElementById('ink'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let mx = 0; for (let i = 3; i < d.length; i += 4) mx = Math.max(mx, d[i]); return mx; });
    ok(px > 90 && px < 160, `${T}: the stroke is see-through on the canvas (alpha ${px})`);
    // Undo / Redo of the stroke; the eraser (in the Pen's flyout); Undo brings the erased stroke back
    const inkN = () => p.evaluate(() => { const k = Object.keys(localStorage).find(x => /:ink$/.test(x)); return k ? Object.values(JSON.parse(localStorage.getItem(k))).flat().length : 0; });
    const n0 = await inkN();
    await p.click('#apPen [data-pa=undo]'); await wait(150); const n1 = await inkN();
    await p.click('#apPen [data-pa=redo]'); await wait(150); const n2 = await inkN();
    ok(n1 === n0 - 1 && n2 === n0, `${T}: Undo takes the stroke back, Redo draws it again (${n0}, ${n1}, ${n2})`);
    await p.click('#apPen .ap-opt'); await wait(200); await p.click('#apPen .ap-fly [data-pa=eraser]'); await wait(200);
    ok(await p.evaluate(() => window.AwsajPlayer.tool() === 'eraser' && document.querySelector('#apPen .ap-fly').hidden && document.querySelector('#apPen [data-rk=pen]').classList.contains('on')), `${T}: the flyout's Eraser turns the eraser on (the Pen stays lit)`);
    await p.mouse.move(ir[0] + ir[2] * 0.4, ir[1] + ir[3] * 0.70); await p.mouse.down(); await p.mouse.move(ir[0] + ir[2] * 0.4, ir[1] + ir[3] * 0.82, { steps: 6 }); await p.mouse.up(); await wait(200);
    const n3 = await inkN();
    await p.click('#apPen [data-pa=undo]'); await wait(150); const n4 = await inkN();
    ok(n3 === n0 - 1 && n4 === n0, `${T}: the eraser rubs out the stroke it touches; Undo brings it back (${n3}, ${n4})`);
    await p.click('#apPen [data-rk=pen]'); await wait(200);
    ok(await p.evaluate(() => window.AwsajPlayer.tool() === 'pen'), `${T}: the Pen again: back to drawing`);
    // Clear in the flyout: at once, no pop-up; Undo brings it back
    await p.click('#apPen .ap-opt'); await wait(200); await p.click('#apPen .ap-fly [data-pa=clear]'); await wait(250);
    const n5 = await inkN(); await p.click('#apPen [data-pa=undo]'); await wait(200); const n6 = await inkN();
    ok(n5 === 0 && n6 === n0 && !p.dialogs, `${T}: the flyout's Clear empties the slide at once, no pop-up; Undo brings it back (${n5}, ${n6}, ${p.dialogs})`);
    // Zoom + − (about the middle) and Focus (a toggle) on the rail; the old camera column at the left is gone
    ok(await p.evaluate(() => { const c = document.getElementById('apCam'); return !c || getComputedStyle(c).display === 'none'; }), `${T}: no camera column at the left`);
    await p.evaluate(() => { const P = window.AwsajPlayer; P.show(P.slides.findIndex(x => x.querySelectorAll('.wcell, .ccell, .acell').length > 1)); }); await wait(900);
    const sw = () => p.evaluate(() => ({ w: document.getElementById('stage').getBoundingClientRect().width, f: document.getElementById('stage').classList.contains('ap-focus') }));
    const z0 = await sw(); await p.click('#apPen [data-pa=zin]'); await wait(500); const z1 = await sw();
    await p.click('#apPen [data-pa=zout]'); await wait(500); const z2 = await sw();
    ok(z1.w > z0.w * 1.15 && Math.abs(z2.w - z0.w) < 3, `${T}: Zoom + and − (${Math.round(z0.w)}, ${Math.round(z1.w)}, ${Math.round(z2.w)})`);
    await p.click('#apPen [data-pa=focus]'); await wait(700); const f1 = await sw();
    await p.click('#apPen [data-pa=focus]'); await wait(700); const f2 = await sw();
    ok(f1.f !== f2.f && f1.w !== f2.w, `${T}: Focus zooms to the problem, again: the whole slide (${JSON.stringify([f1, f2])})`);
    await p.evaluate(() => window.AwsajAplus.setView('sheet')); await wait(3000);
    const cam = () => p.evaluate(() => { const C = window.AwsajAplus.cam(); return !C.free && !C.overview; });
    const s0 = await cam(); await p.click('#apPen [data-pa=focus]'); await wait(700); const s1 = await cam(); await p.click('#apPen [data-pa=focus]'); await wait(700); const s2 = await cam();
    ok(s1 !== s0 && s2 === s0, `${T}: PDF view: Focus toggles (${s0}, ${s1}, ${s2})`);
    const pl = await p.evaluate(() => { const r = document.querySelector('#sheet .spage').getBoundingClientRect(); return r.left; });
    ok(pl >= 48, `${T}: PDF view: the page is clear of the rail (${Math.round(pl)})`);
    await p.reload(); await p.waitForFunction(() => window.AwsajBar && window.AwsajBar.ready, null, { timeout: 20000 }); await wait(1500);
    const kept = await p.evaluate(() => { window.AwsajAplus.fly('pen'); return [+document.querySelector('#apPen [data-sl=w]').value, +document.querySelector('#apPen [data-sl=t]').value]; });
    ok(kept.join() === '14,50', `${T}: size and transparency remembered on the device (${kept})`);
    // the Guide folded to its rail: the slide gets the room; the buttons stay on screen in the bottom bar, clear of the slide; More still there
    await p.evaluate(() => window.AwsajAplus.fly(null));
    await p.evaluate(() => window.AwsajAplus.setView('slides')); await wait(1200);   // the PDF view above is remembered: back to the slides
    const w0 = await p.evaluate(() => document.getElementById('stage').getBoundingClientRect().width);
    await p.click('#apCollapse'); await wait(700);
    const fold = await p.evaluate(() => { const g = document.getElementById('stage').getBoundingClientRect(), d = document.getElementById('apdeck').getBoundingClientRect();
      const bs = [...document.querySelectorAll('#lyBot #sbar .sb-in > [data-sb]')].filter(x => x.offsetWidth).map(x => x.getBoundingClientRect());
      return { n: bs.length, on: bs.every(b => b.left >= 0 && b.right <= innerWidth && b.bottom <= innerHeight), clear: bs.every(b => b.top >= g.bottom - 1 || b.left >= g.right || b.right <= g.left), w: Math.round(g.width), deck: Math.round(d.width), more: !!document.querySelector('#sbMoreBtn').offsetWidth }; });
    ok(fold.n >= 4 && fold.on && fold.clear && fold.more && fold.w > w0 + 50 && fold.deck <= 100, `${T}: the Guide folded: the slide grows (${Math.round(w0)} -> ${fold.w}), the buttons stay in the bottom bar, clear of the slide, More still there (${JSON.stringify(fold)})`);
    await p.click('#apCollapse'); await wait(500);
    // classic layout: the same seven colours on its bar and in More's Color and size
    const c = await open(b, LES + '?layout=classic');
    ok(await c.evaluate(() => document.querySelectorAll('#bar .sw').length === 7 && document.querySelectorAll('#penpal .pc').length === 7 && !!document.querySelector('#penpal [data-p=redo]')), `${T}: classic bar and touch palette have the 7 colours and Redo`);
    ok(!p.errs.length && !c.errs.length, `${T}: no page errors ${p.errs.concat(c.errs).join(' | ')}`);
    await p.context().close(); await c.context().close();
  }

  /* ---------------- 2. Magic color on a slide: the bar, a box, a word, a number, a picture part */
  {
    const T = 'Magic color (slide)';
    const p = await open(b, 'lessons/g1-find-three-quarters/index.html#slide=8');
    await p.evaluate(() => { localStorage.removeItem('awsajPlayer:magicT'); localStorage.setItem('awsajPlayer:magicColor', '#E53935'); });
    await p.evaluate(sbPress, 'mgcolor'); await wait(400); await fly(p);
    const bar = await p.evaluate(() => { const pop = document.querySelector('#apPen .ap-fly'), h = pop.querySelector('.hint'), s = pop.querySelector('[data-sl=mt]');
      return { text: h && h.textContent, under: !!(h && s) && h.getBoundingClientRect().top > s.getBoundingClientRect().bottom - 2, sw: pop.querySelectorAll('[data-mgc]').length, lab: (s && s.closest('label').textContent) || '' }; });
    ok(bar.text === 'Tap part of a picture, a number, a box or a word to color it in.', `${T}: the direction line (${bar.text})`);
    ok(bar.under && /Transparency/.test(bar.lab), `${T}: a Transparency slider, the direction line under the sliders`);
    ok(bar.sw === 6, `${T}: 6 colours (${bar.sw})`);
    await p.evaluate(() => window.AwsajAplus.fly(null)); await wait(200);          // the flyout closes again
    const S = '#stage section.on';
    // an answer box: fill, then the same colour clears it
    let pt = await mid(p, S + ' .sbox'); await tap(p, pt);
    let m = await marks(p, S);
    ok(m.bg === 1, `${T}: an answer box is filled (${JSON.stringify(m)})`);
    const bgc = await p.evaluate(s => getComputedStyle(document.querySelector(s + ' [data-mg-bg]')).backgroundColor, S);
    ok(/229, 57, 53/.test(bgc), `${T}: in the chosen colour (${bgc})`);
    await tap(p, pt); m = await marks(p, S);
    ok(m.bg === 0, `${T}: the same colour again clears it`);
    await tap(p, pt);
    // a word: the whole word
    pt = await wordAt(p, S, 'three'); await tap(p, pt);
    m = await marks(p, S);
    ok(m.tx.some(t => /^word:three\b/.test(t)), `${T}: a word is highlighted whole (${m.tx})`);
    // a number
    await fly(p); await p.click('#apPen [data-mgc="#1E88E5"]'); await wait(150);
    pt = await wordAt(p, S + ' .frame, ' + S, '8'); await tap(p, pt);
    m = await marks(p, S);
    ok(m.tx.some(t => /^num:\d+$/.test(t)), `${T}: a number's digits are coloured (${m.tx})`);
    // a picture part at half transparency
    await fly(p, 'magic'); await p.evaluate(() => { const r = document.querySelector('#apPen [data-sl=mt]'); r.value = 50; r.dispatchEvent(new Event('input', { bubbles: true })); });
    await fly(p); await p.click('#apPen [data-mgc="#43A047"]'); await wait(150);
    pt = await p.evaluate(s => { const c = [...document.querySelectorAll(s + ' svg circle')].find(c => c.getBoundingClientRect().width > 30); const r = c.getBoundingClientRect(); return [r.left + r.width * 0.2, r.top + r.height * 0.5]; }, S);
    await tap(p, pt); m = await marks(p, S);
    ok(m.fill.length === 1 && m.fill[0] === 0.5, `${T}: a picture part at half transparency (${JSON.stringify(m.fill)})`);
    ok(await p.evaluate(() => localStorage.getItem('awsajPlayer:magicT') === '50'), `${T}: the transparency is remembered`);
    // the Eraser rubs out a mark it passes over
    const boxPt = await mid(p, S + ' [data-mg-bg]');
    await p.evaluate(sbPress, 'eraser'); await wait(300);
    await p.mouse.move(boxPt[0] - 8, boxPt[1]); await p.mouse.down(); await p.mouse.move(boxPt[0] + 8, boxPt[1], { steps: 4 }); await p.mouse.up(); await wait(200);
    m = await marks(p, S);
    ok(m.bg === 0 && m.tx.length === 2, `${T}: the Eraser rubs out the box's colour only (${JSON.stringify(m)})`);
    // Clear wipes the rest
    await p.evaluate(() => document.getElementById('clear').click()); await wait(300);
    m = await marks(p, S);
    ok(!m.bg && !m.tx.length && !m.fill.length, `${T}: Clear wipes every Magic color mark (${JSON.stringify(m)})`);
    ok(await p.evaluate(s => !/mg-tx/.test(document.querySelector(s).innerHTML) && document.querySelector(s).textContent.includes('Find three fourths of 8'), S), `${T}: the words are back as they were`);
    ok(!p.errs.length, `${T}: no page errors ${p.errs.join(' | ')}`);
    await p.context().close();
  }

  /* ---------------- 3. choice cards and answer bubbles; the Picture pop-up (You Do shown big); the Steps view */
  {
    const T = 'Magic color (choices, pop-ups)';
    const p = await open(b, 'lessons/g2-compare-numbers-to-1000/index.html');
    await p.evaluate(sbPress, 'mgcolor'); await wait(300);
    // a slide with choice cards
    await p.evaluate(() => { const S = window.AwsajPlayer.slides; window.AwsajPlayer.show(S.findIndex(s => s.querySelector('.choices .ch, .sch'))); }); await wait(500);
    const ch = await p.evaluate(() => { const c = document.querySelector('#stage section.on .choices .ch, #stage section.on .sch'); const r = c.getBoundingClientRect(); return [r.left + 4, r.top + 4]; });
    await tap(p, ch);
    ok((await marks(p, '#stage section.on')).bg === 1, `${T}: a choice card is filled`);
    // the Picture pop-up: a You Do problem with a picture, shown big
    await p.evaluate(() => { const S = window.AwsajPlayer.slides; const i = S.findIndex(s => s.dataset.sec === 'You Do' && s.querySelector('.ylist > li svg, .ycell svg, .acell svg')); window.AwsajPlayer.show(i); }); await wait(400);
    await p.evaluate(sbPress, 'mgcolor'); await wait(200);
    await p.evaluate(() => { window.AwsajPlayer.setPick(0); document.getElementById('pkBig').click(); }); await wait(800);
    const popOpen = await p.evaluate(() => { const y = document.getElementById('ydpop'); return !!y && !y.hidden; });
    ok(popOpen, `${T}: the problem opens big`);
    await p.evaluate(sbPress, 'mgcolor'); await wait(200);
    if (popOpen) {
      const sh = await p.evaluate(() => { const ss = [...document.querySelectorAll('#ydpop svg rect, #ydpop svg circle')].map(x => [x, x.getBoundingClientRect()]).filter(([, r]) => r.width > 16 && r.height > 16); ss.sort((a, b) => a[1].width * a[1].height - b[1].width * b[1].height); const r = ss[0][1]; return [r.left + r.width / 2, r.top + r.height / 2]; });
      await tap(p, sh);
      const m = await marks(p, '#ydpop');
      ok(m.fill.length >= 1, `${T}: Picture pop-up: a picture part is filled (${JSON.stringify(m)})`);
      const bx = await p.evaluate(() => { const e = [...document.querySelectorAll('#ydpop .sbox, #ydpop .box, #ydpop .mg-blank')].find(e => e.getBoundingClientRect().width); if (!e) return null; const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
      const w = bx || await wordAt(p, '#ydpop', '[A-Za-z]{4,}');
      await tap(p, w);
      const m2 = await marks(p, '#ydpop');
      ok(m2.bg + m2.tx.length >= 1, `${T}: Picture pop-up: ${bx ? 'an answer box' : 'a word'} is colored (${JSON.stringify(m2)})`);
    }
    await p.keyboard.press('Escape'); await wait(300);
    // the Steps view (pop-up from the slide)
    const q = await p.evaluate(() => (window.AwsajSteps.list().find(x => x.kind === 'slide') || {}).q);
    await p.evaluate(q => window.AwsajSteps.open(q, { mode: 'popup' }), q); await wait(900);
    for (let k = 0; k < 2; k++) { const nx = await p.$('.ps-layer .ps-next'); if (nx) { await nx.click().catch(() => { }); await wait(400); } }
    await p.evaluate(sbPress, 'mgcolor'); await wait(300);
    if (!(await p.evaluate(() => window.AwsajMagic.mode() === 'color'))) { await p.evaluate(sbPress, 'mgcolor'); await wait(300); }
    const L = '.ps-layer';
    const part = await p.evaluate(L => { const ss = [...document.querySelectorAll(L + ' .ps-parts svg rect, ' + L + ' .ps-parts svg circle')].map(x => [x, x.getBoundingClientRect()]).filter(([, r]) => r.width > 16 && r.height > 16 && r.top > 0 && r.bottom < innerHeight - 100);
      if (!ss.length) return null; ss.sort((a, b) => a[1].width * a[1].height - b[1].width * b[1].height); const r = ss[0][1]; return [r.left + 3, r.top + r.height / 2]; }, L);
    ok(!!part, `${T}: Steps: a picture part to color`);
    if (part) { await tap(p, part); ok((await marks(p, L)).fill.length >= 1, `${T}: Steps: a picture part is filled`); }
    const wd = await wordAt(p, L + ' .ps-scroll', '[A-Za-z]{4,}');
    const at = pt => p.evaluate(([x, y]) => { const e = document.elementFromPoint(x, y); return e ? e.tagName + '.' + (typeof e.className === 'string' ? e.className : '') + ' ' + (e.textContent || '').slice(0, 30) : 'none'; }, pt);
    if (wd) { const where = await at(wd); await tap(p, wd); const m = await marks(p, L); ok(m.tx.some(t => /^word:/.test(t)), `${T}: Steps: a word is highlighted (${where}: ${JSON.stringify(m)})`); } else ok(false, `${T}: Steps: a word to highlight`);
    // a box: an HTML box of the step, else a box (cell) of its table or picture
    const before = await marks(p, L);
    const sbx = await p.evaluate(L => { const e = [...document.querySelectorAll(L + ' .ps-scroll .box, ' + L + ' .ps-scroll .sbox, ' + L + ' .ps-scroll svg rect')].map(x => [x, x.getBoundingClientRect()]).filter(([x, r]) => r.width > 40 && r.height > 40 && r.top > 60 && r.bottom < innerHeight - 160 && !x.hasAttribute('data-mg-fill') && !x.closest('[data-mg]') && ![...document.querySelectorAll('g[data-mgk="part"]')].some(g => g._base === x));   // not a Magic mark, not one already colored (S13: a part fill)
      if (!e.length) return null; const r = e[e.length - 1][1]; return [r.left + 6, r.top + 6]; }, L);
    if (sbx) { await tap(p, sbx); const a = await marks(p, L); ok(a.bg + a.fill.length > before.bg + before.fill.length, `${T}: Steps: a box is filled (${JSON.stringify(a)})`); } else ok(false, `${T}: Steps: a box to fill`);
    await p.evaluate(() => document.getElementById('clear').click()); await wait(300);
    const mc = await marks(p, L);
    ok(!mc.bg && !mc.tx.length && !mc.fill.length, `${T}: Steps: Clear wipes the step's colors (${JSON.stringify(mc)})`);
    // Magic answer in the Steps view: the problem's answer under its words, then hidden again
    await p.evaluate(sbPress, 'mganswer'); await wait(300);
    await p.evaluate(L => { const s = document.querySelector(L + ' .ps-scroll'); if (s) s.scrollTop = 0; }, L); await wait(200);
    const qw = await wordAt(p, L + ' .ps-q', '[A-Za-z]{4,}') || await wordAt(p, L + ' .ps-scroll', '[A-Za-z]{4,}');
    if (qw) {
      await tap(p, qw);
      const nt = await p.evaluate(L => (document.querySelector(L + ' [data-mg=note]') || {}).textContent || '', L);
      ok(/^Answer: \S/.test(nt), `${T}: Steps: Magic answer shows the answer (${nt}) at ${await at(qw)} mode ${await p.evaluate(() => window.AwsajMagic.mode())}`);
      const qwid = await p.evaluate(L => { const q = document.querySelector(L + ' .ps-qt'); return q ? Math.round(q.getBoundingClientRect().width) : 999; }, L);
      ok(qwid > 300, `${T}: Steps: the problem's words keep their width (${qwid} px)`);
      await tap(p, qw);
      ok(await p.evaluate(L => !document.querySelector(L + ' [data-mg=note]'), L), `${T}: Steps: tapped again, it hides`);
    } else ok(false, `${T}: Steps: the problem's words`);
    // the Steps pop-up ends above the tool bar (the bar never covers the step)
    const cover = await p.evaluate(() => { const a = document.getElementById('apPen'), s = document.querySelector('#pspop .ps-layer'); return !a || !a.classList.contains('on') ? 0 : Math.max(0, a.getBoundingClientRect().right - s.getBoundingClientRect().left); });
    ok(cover <= 0, `${T}: Steps: the pen rail does not cover the step (${cover} px)`);
    await p.evaluate(() => window.AwsajSteps.close()); await wait(300);
    ok(!p.errs.length, `${T}: no page errors ${p.errs.join(' | ')}`);
    await p.context().close();
  }

  /* ---------------- 4. the PDF view (a sheet page) and the Regenerate pop-up over it */
  {
    const T = 'Magic color (PDF view)';
    const p = await open(b, 'lessons/g2-compare-numbers-to-1000/index.html');
    await p.evaluate(() => window.AwsajPlayer.setMode('sheet')); await wait(3500);
    await p.evaluate(sbPress, 'mgcolor'); await wait(300);
    const pt = await p.evaluate(() => {
      for (const pg of document.querySelectorAll('#sheet .spage')) {
        const fr = pg.querySelector('iframe.hframe'); if (!fr || !fr.contentDocument) continue;
        const e = [...fr.contentDocument.querySelectorAll('.box')].find(x => x.getBoundingClientRect().width); if (!e) continue;
        e.scrollIntoView({ block: 'center' });
        const r = e.getBoundingClientRect(), f = fr.getBoundingClientRect(), k = f.width / fr.offsetWidth;
        return [f.left + (r.left + r.width / 2) * k, f.top + (r.top + r.height / 2) * k];
      }
      return null;
    });
    if (pt) {
      await wait(300);
      const pt2 = await p.evaluate(() => { for (const pg of document.querySelectorAll('#sheet .spage')) { const fr = pg.querySelector('iframe.hframe'); const e = fr && fr.contentDocument && [...fr.contentDocument.querySelectorAll('.box')].find(x => x.getBoundingClientRect().width); if (!e) continue; const r = e.getBoundingClientRect(), f = fr.getBoundingClientRect(), k = f.width / fr.offsetWidth; const y = f.top + (r.top + r.height / 2) * k; if (y > 0 && y < innerHeight - 100) return [f.left + (r.left + r.width / 2) * k, y]; } return null; });
      await tap(p, pt2 || pt);
      const n = await p.evaluate(() => [...document.querySelectorAll('#sheet iframe.hframe')].reduce((s, f) => s + (f.contentDocument ? f.contentDocument.querySelectorAll('[data-mg-bg]').length : 0), 0));
      ok(n === 1, `${T}: an answer box on the sheet is filled (${n})`);
    } else ok(false, `${T}: a sheet answer box`);
    // Regenerate over the PDF view: its card takes Magic color
    // (Same is in the problem's corner button, probmenu.js; before it, the .rgb buttons)
    await p.waitForFunction(() => document.querySelectorAll('.pm.pm-sheet[data-items~="same"], #sheet .rgb').length > 0, null, { timeout: 15000 }).catch(() => { });
    const sq = await p.evaluate(() => { const c = document.querySelector('.pm.pm-sheet[data-items~="same"]') || document.querySelector('#sheet .rgb'); return c && c.dataset.q; });
    if (sq) {
      await p.evaluate(q => { const m = (window.AwsajPlayer.sheetMap || []).find(x => x.q === q); if (m) window.AwsajPlayer.nav.sheet(m); }, sq); await wait(1500);
      const pm = `.pm.pm-sheet[data-q="${sq}"]`;
      if (await p.$(pm)) {
        if (!(await p.$(pm + '.open'))) { await p.click(pm + ' > .pm-b'); await wait(300); }
        await p.click(`${pm} [data-pm="same"]`); await wait(2500);
      } else {
        const ss = `#sheet .rgb[data-q="${sq}"]`;
        if (await p.$(ss + '.rgb-fold')) { await p.click(ss + ' .rgb-more'); await wait(250); }
        await p.click(`${ss} [data-rg="same"]`); await wait(2500);
      }
      if (!(await p.evaluate(() => window.AwsajMagic.mode() === 'color'))) { await p.evaluate(sbPress, 'mgcolor'); await wait(300); }
      const tgt = await p.evaluate(() => { const i = document.querySelector('#rgpop .rgp-i'); const e = [...i.querySelectorAll('.rg-jb, .rg-dc, .rg-ch, svg rect, svg circle')].find(x => x.getBoundingClientRect().width > 10);
        const r = (e || i).getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
      await tap(p, tgt);
      const m = await marks(p, '#rgpop');
      ok(m.bg + m.tx.length + m.fill.length >= 1, `${T}: the Regenerate pop-up's problem takes Magic color (${JSON.stringify(m)})`);
      await p.evaluate(() => document.getElementById('clear').click()); await wait(300);
      const m2 = await marks(p, '#rgpop');
      ok(!m2.bg && !m2.tx.length && !m2.fill.length, `${T}: Clear wipes it`);
    } else ok(false, `${T}: a Regenerate button on the sheet`);
    ok(!p.errs.length, `${T}: no page errors ${p.errs.join(' | ')}`);
    await p.context().close();
  }

  /* ---------------- 5. paper choices and answer bubbles (a homework paper, key view) */
  {
    const T = 'Magic color (paper choices)';
    const p = await open(b, 'lessons/paper/?src=lessons/papers/g1-10-more-10-less/homework-core.json&view=key');
    const has = await p.evaluate(() => { const S = window.AwsajPlayer.slides; const i = S.findIndex(s => s.querySelector('.pp-choices li b, .pp-circle > span')); if (i >= 0) window.AwsajPlayer.show(i); return i; });
    await wait(500);
    if (has >= 0) {
      await p.evaluate(sbPress, 'mgcolor'); await wait(300);
      const bub = await p.evaluate(() => { const e = document.querySelector('#stage section.on .pp-choices li b') || document.querySelector('#stage section.on .pp-circle > span'); const r = e.getBoundingClientRect(); return [r.left + 3, r.top + r.height / 2]; });
      await tap(p, bub);
      const m = await marks(p, '#stage section.on');
      ok(m.bg + m.tx.length === 1, `${T}: an answer bubble or choice is colored (${JSON.stringify(m)})`);
    } else ok(false, `${T}: a paper with choices`);
    ok(!p.errs.length, `${T}: no page errors ${p.errs.join(' | ')}`);
    await p.context().close();
  }

  /* ---------------- 6. the bottom bar: no Tools; Tools in More opens the tools menu; Magic color on every page type */
  const PAGES = [['lesson', LES + '#slide=11'], ['homework paper', 'lessons/paper/?src=lessons/papers/g2-tell-the-time-to-the-minute/homework-core.json'],
    ['warm-up paper', 'lessons/paper/?src=lessons/papers/g2-tell-the-time-to-the-minute/warmup-core.json'], ['PDF view', LES]];
  for (const [name, url] of PAGES) {
    const T = 'bottom bar (' + name + ')';
    const p = await open(b, url);
    if (name === 'PDF view') { await p.evaluate(() => window.AwsajPlayer.setMode('sheet')); await wait(2000); }
    const bar = await p.evaluate(() => ({ tools: !!document.querySelector('#sbar .sb-in > [data-sb=tools]'), mg: (b => !!b && !b.disabled && !b.hidden && b.offsetWidth > 0)(document.querySelector('#sbar [data-sb=mgcolor]') || document.querySelector('#apPen [data-rk=color]')) }));
    ok(!bar.tools, `${T}: no Tools button on the bar`);
    ok(bar.mg, `${T}: Magic color on the bar (A+: on the pen rail)`);
    await p.click('#sbMoreBtn'); await wait(300);
    const it = await p.$('#sbMore [data-sb=tools]:not([disabled])');
    ok(!!it, `${T}: Tools is in More`);
    if (it) {
      await it.click(); await wait(600);
      const menu = await p.evaluate(() => { const a = document.getElementById('apTools'), m = document.getElementById('more'); return (!!a && a.classList.contains('on') && getComputedStyle(a).opacity > 0.5 && a.querySelectorAll('[data-tool]').length > 0) || (!!m && m.classList.contains('open')); });
      ok(menu, `${T}: Tools opens the tools menu`);
    }
    ok(!p.errs.length, `${T}: no page errors ${p.errs.join(' | ')}`);
    await p.context().close();
  }

  /* ---------------- 7. Show answer */
  {
    const T = 'Show answer';
    for (const les of [LES, 'lessons/g2-compare-numbers-to-1000/index.html']) {
      const p = await open(b, les);
      const n = await p.evaluate(() => window.AwsajPlayer.slides.length);
      let withKey = 0, off = 0, works = 0, bad = [];
      for (let i = 0; i < n; i++) {
        await p.evaluate(i => window.AwsajPlayer.show(i), i); await wait(200);
        const s = await p.evaluate(() => { const M = window.AwsajMagic, sec = document.querySelector('#stage section.on');
          if (/answers/i.test((sec.querySelector('.bar span') || {}).textContent || '')) return { key: false };
          const cells = [...sec.querySelectorAll('.wcell, .acell, .ccell, .ylist > li, .ecell')], probs = cells.length ? cells : [sec];
          const key = !!sec.querySelector('.answer') || probs.some(pr => { try { return !!M.slideAns({ kind: 'slide' }, pr); } catch (e) { return false; } });
          const bt = document.querySelector('#sbar [data-sb=answer]'); return { key, off: !bt || bt.disabled || bt.hidden }; });
        if (!s.key) continue;
        withKey++; if (s.off) { off++; bad.push(i + 1); continue; }
        await p.click('#sbar [data-sb=answer]'); await wait(250);
        const shown = await p.evaluate(() => { const sec = document.querySelector('#stage section.on'), a = sec.querySelector('.answer');
          if (sec.dataset.wans) return sec.querySelectorAll('.wcell.wshow').length === sec.querySelectorAll('.wcell').length;   // a Warm-up slide (warmans.js): every box's answer
          return (a && !a.hidden) || !!sec.querySelector('[data-mg-rev="1"]') || sec.getAttribute('data-mg-rev') === '1'; });
        const word = await p.$eval('#sbar [data-sb=answer]', e => e.textContent);
        if (shown && /Hide answer/.test(word)) works++; else bad.push('works:' + (i + 1));
        await p.click('#sbar [data-sb=answer]'); await wait(200);
      }
      ok(withKey > 5 && off === 0, `${T}: ${les}: on every slide with an answer (${withKey} slides, off on ${off}: ${bad})`);
      ok(works === withKey, `${T}: ${les}: it shows the answer and says Hide answer (${works} of ${withKey}) ${bad}`);
      // the PDF view: each sheet page with an answer
      await p.evaluate(() => window.AwsajPlayer.setMode('sheet')); await wait(3000);
      const pages = await p.evaluate(() => document.querySelectorAll('#sheet .spage').length);
      let pk = 0, poff = 0, pw = 0;
      for (let i = 0; i < pages; i++) {
        await p.evaluate(i => { const m = (window.AwsajPlayer.sheetMap || []).find(x => x.p === i); if (m) window.AwsajPlayer.nav.sheet(m); else document.querySelectorAll('#sheet .spage')[i].scrollIntoView({ block: 'start' }); }, i); await wait(1200);
        const s = await p.evaluate(i => { const fr = document.querySelectorAll('#sheet .spage')[i].querySelector('iframe.hframe'); if (!fr || !fr.contentDocument) return { key: false };
          const key = [...fr.contentDocument.querySelectorAll('[data-q]')].some(q => { try { return !!window.AwsajMagic.sheetAns(q); } catch (e) { return false; } });
          const bt = document.querySelector('#sbar [data-sb=answer]'); return { key, off: !bt || bt.disabled || bt.hidden }; }, i);
        if (!s.key) continue; pk++; if (s.off) { poff++; continue; }
        await p.click('#sbar [data-sb=answer]'); await wait(300);
        const look = () => p.evaluate(i => { const d = document.querySelectorAll('#sheet .spage')[i].querySelector('iframe.hframe').contentDocument; return d.querySelectorAll('[data-mg-on], .mg-circ, [data-mg=note], .mg-note, [data-mg-rev]').length; }, i);
        let n2 = await look(); for (let n = 0; n < 12 && !n2; n++) { await wait(250); n2 = await look(); }      // a long homework page takes a moment
        if (n2 > 0) pw++;
        await p.click('#sbar [data-sb=answer]'); await wait(200);
      }
      ok(pk > 0 && poff === 0 && pw === pk, `${T}: ${les}: PDF view pages with an answer show it (${pk} pages, off on ${poff}, shown on ${pw})`);
      ok(!p.errs.length, `${T}: ${les}: no page errors ${p.errs.join(' | ')}`);
      await p.context().close();
    }
    // a homework paper's student view: Show answer opens the key view at the question, the answer shown
    const p = await open(b, 'lessons/paper/?src=lessons/papers/g2-tell-the-time-to-the-minute/homework-core.json');
    ok(await p.evaluate(() => !document.documentElement.innerHTML.includes('pp-kp')), `${T}: homework student view holds no answers`);
    await p.evaluate(() => window.AwsajPlayer.show(3)); await wait(400);
    ok(await p.$eval('#sbar [data-sb=answer]', e => !e.disabled && !e.hidden), `${T}: homework student view: Show answer is on`);
    await Promise.all([p.waitForNavigation({ timeout: 15000 }).catch(() => { }), p.click('#sbar [data-sb=answer]')]);
    await p.waitForFunction(() => window.AwsajMagic && window.AwsajPlayer && window.AwsajPlayer.answer, null, { timeout: 20000 }).catch(() => { }); await wait(2500);
    const kv = await p.evaluate(() => ({ key: /view=key/.test(location.search), cur: window.AwsajPlayer.nav.cur(), shown: window.AwsajPlayer.answer.shown(), reveal: /reveal=/.test(location.search) }));
    ok(kv.key && kv.cur === 3 && kv.shown && !kv.reveal, `${T}: it opens the key view at the same question with the answer shown (${JSON.stringify(kv)})`);
    // an assessment's student view stays without answers
    const a = await open(b, 'lessons/paper/?pdf=lessons/tests/g5-operations-and-algebra/standard-pre.pdf');
    await a.evaluate(() => window.AwsajPlayer.show(2)); await wait(300);
    ok(await a.$eval('#sbar [data-sb=answer]', e => e.disabled || e.hidden), `${T}: an assessment's student view has no Show answer`);
    ok(!p.errs.length && !a.errs.length, `${T}: no page errors ${p.errs.concat(a.errs).join(' | ')}`);
    await p.context().close(); await a.context().close();
  }

  /* ---------------- 8. Clear erases every pen stroke (Tim, 6 Dec: green strokes stayed after Clear): the slide, the Check
     box shown big, a picture shown big, the Steps pop-up, a PDF view page and the PDF view's Regenerate pop-up. The pen
     bar's Clear (the trash icon) is used where the pen bar is open; it is the same button as the toolbar's Clear. */
  {
    const T = 'Clear';
    const inkPx = p => p.evaluate(() => { let n = 0; document.querySelectorAll('canvas').forEach(cv => { if (cv.closest('[hidden]')) return; try { const d = cv.getContext('2d').getImageData(0, 0, cv.width, cv.height).data; for (let k = 3; k < d.length; k += 4) if (d[k]) n++; } catch (e) { } }); return n; });
    const penOn = async p => { if ((await p.evaluate(() => window.AwsajPlayer.tool())) !== 'pen') { await p.evaluate(sbPress, 'pen'); await wait(400); } };
    const scribble = async (p, sel) => { const g = await mid(p, sel); if (!g) return false;
      await p.mouse.move(g[0] - 80, g[1]); await p.mouse.down(); for (let k = 0; k <= 10; k++) await p.mouse.move(g[0] - 80 + k * 16, g[1] + (k % 2) * 20); await p.mouse.up(); await wait(300); return true; };
    // the Pen's flyout's Clear (the clear basket) where the rail is, else the toolbar's Clear (the same button)
    const clearNow = async p => { if (await p.$('#apPen [data-rk=pen]')) { await fly(p, 'pen'); await p.click('#apPen [data-clear]'); } else await p.evaluate(() => document.getElementById('clear').click()); await wait(500); };
    const check = async (p, where, sel) => {
      await penOn(p);
      const drew = await scribble(p, sel), n0 = await inkPx(p);
      ok(drew && n0 > 200, `${T} (${where}): the pen draws (${n0} px of ink)`);
      await clearNow(p);
      const n1 = await inkPx(p);
      ok(n1 === 0 && !p.dialogs, `${T} (${where}): nothing is left after Clear, at once, no pop-up (${n1} px, ${p.dialogs} pop-ups)`);
    };
    const p = await open(b, 'lessons/g1-calculate-with-money/index.html');
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 15000 }).catch(() => { });
    await p.evaluate(() => { const S = window.AwsajPlayer.slides; window.AwsajPlayer.show(S.findIndex(s => s.dataset.sec === 'Check' && s.querySelector('.ccell'))); }); await wait(800);
    await check(p, 'the slide', '#stage section.on .cgrid');
    // the Check box shown big ("How much money?"), with the pointer: a tap on the box
    await p.evaluate(sbPress, 'pen'); await wait(300);
    if ((await p.evaluate(() => window.AwsajPlayer.tool())) === 'pen') { await p.keyboard.press('Escape'); await wait(300); }
    await tap(p, await mid(p, '#stage section.on .ccell .ctxt'));
    ok(await p.evaluate(() => !document.getElementById('ydpop').hidden), `${T}: the Check box opens big`);
    await check(p, 'the Check box shown big', '#ydpop');
    await p.keyboard.press('Escape'); await wait(400);
    // a picture shown big
    if ((await p.evaluate(() => window.AwsajPlayer.tool())) === 'pen') { await p.evaluate(sbPress, 'pen'); await wait(300); }
    if ((await p.evaluate(() => window.AwsajPlayer.tool())) === 'pen') { await p.keyboard.press('Escape'); await wait(300); }
    await tap(p, await mid(p, '#stage section.on .ccell .cvis svg'));
    ok(await p.evaluate(() => !document.getElementById('ydpop').hidden && document.getElementById('ydpop').classList.contains('yppic')), `${T}: the picture opens big`);
    await check(p, 'a picture shown big', '#ydpop');
    await p.keyboard.press('Escape'); await wait(400);
    // the Steps pop-up of this Check problem
    const q = await p.evaluate(() => { const sec = document.querySelector('#stage section.on'); const x = window.AwsajSteps.list().find(x => sec.querySelector('[data-q="' + x.q + '"]')); return x && x.q; });
    if (q) { await p.evaluate(q => window.AwsajSteps.open(q, { mode: 'popup' }), q); await wait(1200); await check(p, 'the Steps pop-up', '#pspop .ps-layer'); await p.keyboard.press('Escape'); await wait(500); }
    else ok(false, `${T}: a Check problem with Steps`);
    ok(!p.errs.length, `${T}: no page errors ${p.errs.join(' | ')}`);
    await p.context().close();
    // the PDF view: a sheet page, and the Regenerate pop-up over it
    const s = await open(b, 'lessons/g2-compare-numbers-to-1000/index.html');
    await s.waitForFunction(() => window.AwsajRegen && window.AwsajRegen.ready, null, { timeout: 20000 }).catch(() => { });
    await s.evaluate(() => window.AwsajPlayer.setMode('sheet')); await wait(3000);
    const sq = await s.evaluate(() => { const c = document.querySelector('.pm.pm-sheet[data-items~="same"]'); return c && c.dataset.q; });
    if (sq) await s.evaluate(q => { const m = (window.AwsajPlayer.sheetMap || []).find(x => x.q === q); if (m) window.AwsajPlayer.nav.sheet(m); }, sq);
    await wait(1500);
    const pg = await s.evaluate(() => { const v = [...document.querySelectorAll('#sheet .spage')].findIndex(x => { const r = x.getBoundingClientRect(); return r.top < innerHeight / 2 && r.bottom > innerHeight / 2; }); if (v >= 0) document.querySelectorAll('#sheet .spage')[v].id = 'dtPage'; return v; });
    await check(s, 'a PDF view page', '#dtPage');
    if (sq) {
      await s.evaluate(q => document.querySelector(`.pm.pm-sheet[data-q="${q}"] [data-pm="same"]`).click(), sq); await wait(2500);
      ok(await s.evaluate(() => !document.getElementById('rgpop').hidden), `${T}: the PDF view's Regenerate pop-up opens`);
      await check(s, "the PDF view's Regenerate pop-up", '#rgpop');
    } else ok(false, `${T}: a Regenerate menu on the sheet`);
    ok(!s.errs.length, `${T}: no page errors ${s.errs.join(' | ')}`);
    await s.context().close();
  }

  /* ---------------- 9. Show answer toggles (Tim, 6 Dec): a press shows the answer (the button pressed, "Hide answer", its
     tip "Hide the answer"), a second press hides it; another slide or page and back: hidden again. A lesson slide, a
     warm-up paper, a homework key view, the PDF view and a Check box shown big; a lesson Warm-up shows every box's answer, then hides them (its boxes' corner Answer: one box). */
  {
    const T = 'Show answer toggles';
    const st = p => p.evaluate(() => { const bt = document.querySelector('#sbar [data-sb=answer]'), a = window.AwsajPlayer.answer;
      return { shown: !!(a && a.shown()), word: bt.textContent.trim(), pressed: bt.getAttribute('aria-pressed') === 'true' && bt.classList.contains('on'), tip: bt.title }; });
    const press = async p => { await p.click('#sbar [data-sb=answer]'); await wait(400); return st(p); };
    const away = async p => {
      if (await p.evaluate(() => window.AwsajPlayer.nav.mode() === 'sheet')) {
        await p.evaluate(() => { const M = window.AwsajPlayer.sheetMap, m = M[3]; window.AwsajPlayer.nav.sheet(M.find(x => x.p !== m.p)); }); await wait(1500);
        await p.evaluate(() => window.AwsajPlayer.nav.sheet(window.AwsajPlayer.sheetMap[3])); await wait(1500);
      } else {
        const c = await p.evaluate(() => { const P = window.AwsajPlayer, c = P.slides.indexOf(document.querySelector('#stage section.on')); P.show(c + 1); return c; }); await wait(600);
        await p.evaluate(c => window.AwsajPlayer.show(c), c); await wait(600);
      }
      return st(p);
    };
    const PLACES = [
      ['a lesson slide', 'lessons/g2-compare-numbers-to-1000/index.html', p => p.evaluate(() => window.AwsajPlayer.show(window.AwsajPlayer.slides.findIndex(s => s.dataset.sec === 'We Do')))],
      ['a warm-up paper', 'lessons/paper/?src=lessons/papers/g3-understand-the-whole/warmup-core.json', async p => { await p.keyboard.press('ArrowRight'); await wait(300); await p.keyboard.press('ArrowRight'); await wait(400); }],
      ['a homework key view', 'lessons/paper/?src=lessons/papers/g3-understand-the-whole/homework-core.json&view=key', p => p.evaluate(() => window.AwsajPlayer.show(2))],
      ['the PDF view', 'lessons/g2-compare-numbers-to-1000/index.html', async p => { await p.evaluate(() => window.AwsajPlayer.setMode('sheet')); await wait(3000); await p.evaluate(() => window.AwsajPlayer.nav.sheet(window.AwsajPlayer.sheetMap[3])); await wait(1500); }],
      ['a Check box shown big', 'lessons/g1-calculate-with-money/index.html', async p => { await p.evaluate(() => window.AwsajPlayer.show(window.AwsajPlayer.slides.findIndex(s => s.dataset.sec === 'Check' && s.querySelector('.ccell')))); await wait(800);
        await tap(p, await mid(p, '#stage section.on .ccell .ctxt')); await wait(500); }]];
    for (const [where, url, prep] of PLACES) {
      const p = await open(b, url); await prep(p); await wait(400);
      const s0 = await st(p), s1 = await press(p), s2 = await press(p);
      ok(!s0.shown && !s0.pressed && s0.word === 'Show answer', `${T} (${where}): starts hidden ${JSON.stringify(s0)}`);
      ok(s1.shown && s1.pressed && s1.word === 'Hide answer' && /^Hide the answer/.test(s1.tip), `${T} (${where}): a press shows it, the button pressed and "Hide answer" ${JSON.stringify(s1)}`);
      ok(!s2.shown && !s2.pressed && s2.word === 'Show answer' && /^Show the answer/.test(s2.tip), `${T} (${where}): a second press hides it ${JSON.stringify(s2)}`);
      if (where !== 'a Check box shown big') {
        await press(p); const s3 = await away(p);
        ok(!s3.shown && !s3.pressed, `${T} (${where}): another ${where === 'the PDF view' ? 'page' : 'slide'} and back: hidden again ${JSON.stringify(s3)}`);
      }
      ok(!p.errs.length, `${T} (${where}): no page errors ${p.errs.join(' | ')}`);
      await p.context().close();
    }
    // a lesson Warm-up: every box's answer, then all hidden; a box's corner button (Answer) shows just that box
    const w = await open(b, 'lessons/g2-compare-numbers-to-1000/index.html');
    await w.evaluate(() => window.AwsajPlayer.show(window.AwsajPlayer.slides.findIndex(s => s.dataset.sec === 'Warm-up' && s.querySelector('.wcell')))); await wait(800);
    const n = await w.evaluate(() => window.AwsajWarmAns.state().length), seq = [];
    for (let k = 0; k < 2; k++) { const s = await press(w); seq.push(s.word + (s.pressed ? '*' : '') + ':' + (await w.evaluate(() => window.AwsajWarmAns.state().filter(Boolean).length))); }
    ok(n > 1 && seq.join() === `Hide answer*:${n},Show answer:0`, `${T} (a lesson Warm-up): every box's answer, then all hidden (${seq})`);
    await w.evaluate(() => window.AwsajWarmAns.show(1)); await wait(300);
    const one = await st(w);
    ok(one.pressed && one.word === 'Hide answer' && (await w.evaluate(() => window.AwsajWarmAns.state().filter(Boolean).length)) === 1, `${T} (a lesson Warm-up): one box's answer (its corner button) shows on the bar as Hide answer ${JSON.stringify(one)}`);
    await press(w);
    ok((await w.evaluate(() => window.AwsajWarmAns.state().filter(Boolean).length)) === 0, `${T} (a lesson Warm-up): Hide answer then hides it`);
    await w.context().close();
  }

  await b.close();
  console.log(`draw_tools_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
