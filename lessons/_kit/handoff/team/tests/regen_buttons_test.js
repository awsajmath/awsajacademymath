// Regenerate on the lesson problems (Tim, 5 Dec; lessons/player/regenbtns.js, regenview.js, regen_matches.json), in the
// problem's ONE corner button (probmenu.js, Tim 5 Dec, night): touching it opens Steps, Easier, Same, Harder, Practice, Feedback.
// - every matched problem (regen_matches.json) has Easier / Same / Harder in its corner button, on the slides and on the PDF view; no other problem has them;
// - Easier is not there when the engine says the problem is already the easiest kind (hide "e"); Harder likewise ("h");
// - Easier / Same / Harder show a generated problem in the big view with its version code (Same: v1, then v2), the pen draws on it;
// - Practice page: a new tab with a page of 8 problems (and its key); Feedback: the feedback dialog, about this problem;
// - the corner button covers no text, picture or answer box of its problem; every button is at least 44 x 44 px on screen;
// - a tap outside the open group closes it.
//   node lessons/_kit/handoff/team/tests/regen_buttons_test.js PORT [screenshot dir]
// Serve the repo root first: python3 -m http.server PORT
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path');
const PORT = +(process.argv[2] || 8977), SHOTS = process.argv[3] || '';
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const CASES = [['g2-compare-numbers-to-1000', 'g2'], ['g3-round-to-the-nearest-10', 'g3']];
const wait = ms => new Promise(r => setTimeout(r, ms));

// in the page: every visible cluster on the slide shown (or the sheet): size, and what it covers (its own check, not the module's)
const MEASURE = sel => {
  const CONTENT = 'img, svg, canvas, .sbox, .jbox, .kd, td, th, .sfrac, input';
  const rects = (host, skipEl) => {
    const out = [], add = r => { if (r.width > 1 && r.height > 1) out.push(r); };
    const doc = host.ownerDocument, tw = doc.createTreeWalker(host, NodeFilter.SHOW_TEXT);
    const skip = e => e.closest('.pm, template, .answer, style, script, .fillwork');
    for (let n = tw.nextNode(); n; n = tw.nextNode()) { if (!n.nodeValue.trim()) continue; const p = n.parentElement; if (!p || skip(p) || p.closest('svg')) continue;
      const rg = doc.createRange(); rg.selectNodeContents(n); [...rg.getClientRects()].forEach(add); }
    host.querySelectorAll(CONTENT).forEach(e => { if (skip(e) || (e.tagName.toLowerCase() === 'svg' && e.parentElement.closest('svg'))) return; add(e.getBoundingClientRect()); });
    return out;
  };
  return [...document.querySelectorAll(sel)].filter(c => c.offsetParent).map(c => {
    const btns = [...c.querySelectorAll(':scope > .pm-b')].filter(b => getComputedStyle(b).display !== 'none' && b.offsetParent);
    const sizes = btns.map(b => { const r = b.getBoundingClientRect(); return Math.min(r.width, r.height); });
    let list;
    if (c.classList.contains('pm-sheet')) {
      const pg = c.closest('.spage') || [...document.querySelectorAll('#sheet .spage')].find(p => p.parentElement === c.parentElement && [...p.ownerDocument.querySelectorAll('x')]);
      const pages = [...document.querySelectorAll('#sheet .spage')];
      list = [];
      pages.forEach(p => { const f = p.querySelector('iframe.hframe'), d = f && f.contentDocument; if (!d) return;
        const h = [...d.querySelectorAll('[data-q]')].find(x => x.dataset.q === c.dataset.q); if (!h) return;
        const fr = f.getBoundingClientRect(), k = fr.width / f.offsetWidth;
        rects(h).forEach(r => list.push({ left: fr.left + r.left * k, right: fr.left + r.right * k, top: fr.top + r.top * k, bottom: fr.top + r.bottom * k })); });
    } else list = rects(c.parentElement);
    const hit = btns.map(b => b.getBoundingClientRect()).reduce((n, a) => n + list.filter(r => a.left < r.right && a.right > r.left && a.top < r.bottom && a.bottom > r.top).length, 0);
    const items = (c.dataset.items || '').split(' ');
    return { q: c.dataset.q, min: Math.round(Math.min(...sizes) * 10) / 10, n: btns.length, hit, easier: items.includes('easier'), harder: items.includes('harder'), same: items.includes('same') };
  });
};

(async () => {
  const b = await chromium.launch();
  for (const [slug, g] of CASES) for (const lay of ['aplus', 'classic']) {
    const tag = `${slug} ${lay}`;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}&bar=simple`);
    await p.waitForFunction(() => window.AwsajRegen && window.AwsajRegen.ready, null, { timeout: 15000 }); await wait(1500);
    const info = await p.evaluate(async () => {
      const d = await (await fetch('../player/regen_matches.json')).json(), ms = d.lessons[window.LESSON.id] || [];
      const QK = { prereq: 'pre', ido: 'ido', wedo: 'wedo', youdo: 'youdo', exit: 'exit' };
      const S = window.AwsajPlayer.slides, cl = [...document.querySelectorAll('#stage .pm')].filter(c => / same /.test(' ' + c.dataset.items + ' '));
      return { want: ms.map(m => ({ q: QK[m[0]] + '-' + m[1], hide: m[4] || '' })), have: cl.map(c => c.dataset.q),
        slides: [...new Set(cl.map(c => S.indexOf(c.closest('section'))))],
        onAnswers: [...document.querySelectorAll('#stage .pm')].filter(c => c.closest('section').querySelector('.aval, .ylist.ans') || /Title|Learn/.test(c.closest('section').dataset.sec)).length + cl.filter(c => /Warm-up/.test(c.closest('section').dataset.sec)).length };
    });
    ok(info.want.length > 0, `${tag}: the lesson has matched problems (${info.want.length})`);
    ok(info.have.length === info.want.length && info.want.every(w => info.have.includes(w.q)), `${tag}: every matched problem has Easier / Same / Harder in its corner button, and only those (${info.have.length} of ${info.want.length}: ${info.have.join(' ')})`);
    ok(info.onAnswers === 0, `${tag}: no corner button on answer slides or the title, no Regenerate on the warm-up (${info.onAnswers})`);
    // every slide with buttons: size, Easier / Harder rules, nothing covered
    let n = 0, small = [], cover = [], rules = [];
    for (const si of info.slides) {
      await p.evaluate(i => window.AwsajPlayer.nav.go(i), si); await wait(1300);
      const m = await p.evaluate(MEASURE, '#stage section.on .pm');
      m.filter(c => c.same).forEach(c => { n++;
        if (c.min < 44) small.push(c.q + ' ' + c.min);
        if (c.hit) cover.push(c.q + ' ' + c.hit);
        const w = info.want.find(x => x.q === c.q) || { hide: '' };
        if (c.easier === w.hide.includes('e') || c.harder === w.hide.includes('h')) rules.push(c.q);
      });
    }
    ok(n === info.want.length, `${tag}: every corner button measured on its slide (${n})`);
    ok(!small.length, `${tag}: every button is at least 44 x 44 px on screen (${small.join(', ')})`);
    ok(!cover.length, `${tag}: no corner button covers its problem's text, picture or answer box (${cover.join(', ')})`);
    ok(!rules.length, `${tag}: Easier only where the engine can make an easier problem, Harder likewise (${rules.join(', ')})`);
    if (g === 'g3') ok(info.want.some(w => w.hide.includes('e')), `${tag}: the lesson has problems with no Easier (checked above)`);
    if (SHOTS && g === 'g2') { await p.evaluate(() => window.AwsajPlayer.nav.go(3)); await wait(1300); await p.screenshot({ path: path.join(SHOTS, `7-regen-buttons-g2-slide-${lay}.png`) }); }

    // Easier (or Same, where there is no Easier) -> the big view with its code; Same -> v2; Harder
    const first = info.want.find(w => !w.hide.includes('e')) || info.want[0];
    const si = await p.evaluate(q => { const c = document.querySelector(`#stage .pm[data-q="${q}"]`); return window.AwsajPlayer.slides.indexOf(c.closest('section')); }, first.q);
    await p.evaluate(i => window.AwsajPlayer.nav.go(i), si); await wait(1200);
    const sel = `#stage section.on .pm[data-q="${first.q}"]`;
    // the corner button opens the group; the group's button does it (and the group closes)
    const press = async (s, k) => { if (!(await p.$(s + '.open'))) { await p.click(s + ' > .pm-b'); await wait(250); } await p.click(`${s} [data-pm="${k}"]`); };
    await press(sel, 'easier'); await wait(2500);
    let v = await p.evaluate(() => ({ open: window.AwsajPlayer.popOpen(), t: (document.querySelector('#ydhead .ypt') || {}).textContent, card: !!document.querySelector('#ydpop .rgv .rg-prompt'), code: (document.querySelector('#ydpop .rgv .rg-code') || {}).textContent,
      lvl: (document.querySelector('#ydpop .rgv') || { dataset: {} }).dataset.level, w: (document.querySelector('#ydpop .rgv') || { getBoundingClientRect: () => ({ width: 0 }) }).getBoundingClientRect().width,
      head: [...document.querySelectorAll('#ydhead .rgb-head .rgb-b')].map(b => Math.round(Math.min(b.getBoundingClientRect().width, b.getBoundingClientRect().height))) }));
    ok(v.open && v.card && v.lvl === 'easier' && v.code === 'v1' && /Easier · v1/.test(v.t), `${tag}: Easier shows an easier problem in the big view with its code (${JSON.stringify(v)})`);
    ok(v.w > 500, `${tag}: the generated problem is shown big (${Math.round(v.w)} px wide)`);
    ok(v.head.length && v.head.every(x => x >= 44), `${tag}: the big view's own buttons are 44 px or more (${v.head})`);
    if (SHOTS && g === 'g2' && lay === 'aplus') await p.screenshot({ path: path.join(SHOTS, '7-regen-easier-open-g2.png') });
    // the pen draws on it, with its own ink
    await p.click('#sbar [data-sb=pen]'); await wait(300);
    const pr = await p.evaluate(() => { const r = document.getElementById('ydpop').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
    await p.mouse.move(pr[0] - 50, pr[1]); await p.mouse.down(); await p.mouse.move(pr[0] + 50, pr[1] + 20, { steps: 8 }); await p.mouse.up(); await wait(300);
    const ink = await p.evaluate(() => { try { return Object.keys(JSON.parse(localStorage.getItem('lesson:' + window.LESSON.id + ':ink') || '{}')); } catch (e) { return []; } });
    ok(ink.some(k => /:y2000$/.test(k)), `${tag}: the pen draws on the generated problem, with its own ink (${ink})`);
    await p.click('#sbar [data-sb=pen]'); await wait(200);
    await p.click('#ydhead .rgb-head [data-rg="same"]'); await wait(1200);
    v = await p.evaluate(() => ({ code: (document.querySelector('#ydpop .rgv .rg-code') || {}).textContent, lvl: (document.querySelector('#ydpop .rgv') || { dataset: {} }).dataset.level }));
    ok(v.code === 'v2' && v.lvl === 'same', `${tag}: Same in the big view: a new version, v2 (${JSON.stringify(v)})`);
    await p.keyboard.press('Escape'); await wait(300);
    ok(!(await p.evaluate(() => window.AwsajPlayer.popOpen())), `${tag}: Esc closes the generated problem`);
    const hq = info.want.find(w => !w.hide.includes('h'));
    if (hq) {
      const hs = await p.evaluate(q => window.AwsajPlayer.slides.indexOf(document.querySelector(`#stage .pm[data-q="${q}"]`).closest('section')), hq.q);
      await p.evaluate(i => window.AwsajPlayer.nav.go(i), hs); await wait(1000);
      await press(`#stage section.on .pm[data-q="${hq.q}"]`, 'harder'); await wait(1200);
      v = await p.evaluate(() => ({ open: window.AwsajPlayer.popOpen(), lvl: (document.querySelector('#ydpop .rgv') || { dataset: {} }).dataset.level, code: (document.querySelector('#ydpop .rgv .rg-code') || {}).textContent }));
      ok(v.open && v.lvl === 'harder' && /^v\d+$/.test(v.code), `${tag}: Harder shows a harder problem (${JSON.stringify(v)})`);
      await p.keyboard.press('Escape'); await wait(200);
      await p.evaluate(i => window.AwsajPlayer.nav.go(i), si); await wait(1000);
    }
    // Practice page: a new tab, 8 problems and a key
    const tab = ctx.waitForEvent('page', { timeout: 15000 });
    await press(sel, 'practice');
    const np = await tab; await np.waitForFunction(() => document.querySelectorAll('.rg-page').length === 2, null, { timeout: 15000 }); await wait(1200);
    const pp = await np.evaluate(() => ({ n: document.querySelectorAll('.rg-page')[0].querySelectorAll('.rg-pc2').length, key: !!document.querySelectorAll('.rg-page')[1].querySelector('.rg-keytag'), print: !!document.querySelector('.rgpp-bar button'), words: document.body.innerText }));
    ok(pp.n === 8 && pp.key && pp.print, `${tag}: Practice page opens with 8 problems, a key and Print (${pp.n})`);
    ok(!/\btest\b|\u2014/i.test(pp.words), `${tag}: the practice page says no "test" and has no long dashes`);
    if (SHOTS && g === 'g2' && lay === 'aplus') await np.screenshot({ path: path.join(SHOTS, '7-regen-practice-g2.png') });
    await np.close();
    // Feedback: the dialog, about this problem
    await press(sel, 'feedback'); await wait(500);
    v = await p.evaluate(() => ({ open: document.getElementById('fbm').classList.contains('open'), on: (document.getElementById('fbOnLabel') || {}).textContent, scope: document.getElementById('fbm').dataset.scope }));
    ok(v.open && v.scope === 'problem' && v.on.length > 0, `${tag}: Feedback opens the dialog about this problem (${JSON.stringify(v)})`);
    await p.click('#fbCancel'); await wait(200);
    // one corner button: closed, the group opens on a touch (Steps first where the problem has steps), its buttons
    // are 44 px or more, and a tap outside closes it
    ok(await p.evaluate(s => !document.querySelector(s).classList.contains('open') && getComputedStyle(document.querySelector(s + ' > .pm-g')).display === 'none', sel), `${tag}: the corner button starts closed`);
    await p.click(sel + ' > .pm-b'); await wait(300);
    v = await p.evaluate(s => { const c = document.querySelector(s); return { open: c.classList.contains('open'), keys: [...c.querySelectorAll('.pm-g > [data-pm]')].map(b => b.dataset.pm), min: Math.min(...[...c.querySelectorAll('.pm-g > [data-pm]')].map(b => { const r = b.getBoundingClientRect(); return Math.min(r.width, r.height); })) }; }, sel);
    ok(v.open && v.keys.includes('same') && v.keys.includes('feedback') && v.min >= 44, `${tag}: the corner button opens its group of buttons, each 44 px or more (${JSON.stringify(v)})`);
    if (SHOTS && g === 'g2' && lay === 'aplus') await p.screenshot({ path: path.join(SHOTS, '7-corner-open-g2-slide.png') });
    const out = await p.evaluate(() => { const r = document.querySelector('#stage section.on .bar').getBoundingClientRect(); return [r.left + 20, r.top + r.height / 2]; });
    await p.mouse.click(out[0], out[1]); await wait(300);
    ok(await p.evaluate(s => !document.querySelector(s).classList.contains('open'), sel), `${tag}: a tap outside closes the group`);
    // More > Problem buttons hides them (remembered), and shows them again
    await p.evaluate(() => window.AwsajRegen.set(false)); await wait(300);
    v = await p.evaluate(() => ({ shown: [...document.querySelectorAll('#stage section.on .pm')].filter(c => getComputedStyle(c).display !== 'none').length, ls: localStorage.getItem('awsajPlayer:regenBtns') }));
    ok(v.shown === 0 && v.ls === 'off', `${tag}: Problem buttons off hides them and is remembered (${JSON.stringify(v)})`);
    const item = await p.evaluate(() => { document.getElementById('sbMoreBtn') && document.getElementById('sbMoreBtn').click(); const t = document.body.innerText.includes('Problem buttons'); return t; });
    ok(item, `${tag}: More has the "Problem buttons" item`);
    await p.keyboard.press('Escape');
    await p.evaluate(() => window.AwsajRegen.set(true)); await wait(300);
    // print: hidden
    await p.emulateMedia({ media: 'print' });
    ok(await p.evaluate(() => [...document.querySelectorAll('.pm')].every(c => getComputedStyle(c).display === 'none')), `${tag}: the buttons do not print`);
    await p.emulateMedia({ media: 'screen' });

    // the PDF view
    await p.evaluate(() => window.AwsajPlayer.setMode('sheet'));
    await p.waitForFunction(() => document.querySelectorAll('#sheet .pm').length > 0, null, { timeout: 15000 }).catch(() => { }); await wait(2500);
    const sh = (await p.evaluate(MEASURE, '#sheet .pm')).filter(c => c.same);
    const onSheet = await p.evaluate(want => { const m = window.AwsajPlayer.sheetMap || []; return want.filter(w => m.some(x => x.q === w.q)).length; }, info.want);
    ok(sh.length > 0 && sh.length === onSheet, `${tag}: PDF view: Easier / Same / Harder in the corner button of each matched sheet problem (${sh.length} of ${onSheet})`);
    ok(sh.every(c => c.min >= 44), `${tag}: PDF view: buttons 44 px or more (${sh.map(c => c.min).join(',')})`);
    ok(sh.every(c => !c.hit), `${tag}: PDF view: no corner button covers its problem (${sh.filter(c => c.hit).map(c => c.q + ' ' + c.hit).join(', ')})`);
    if (SHOTS && g === 'g2') {
      await p.evaluate(() => { const m = (window.AwsajPlayer.sheetMap || []).find(x => x.q === 'pre-0'); if (m) window.AwsajPlayer.nav.sheet(m); }); await wait(1800);
      await p.screenshot({ path: path.join(SHOTS, `7-regen-buttons-g2-pdf-${lay}.png`) });
    }
    const sq = sh[0] && sh[0].q;
    if (sq) {
      await p.evaluate(q => { const m = (window.AwsajPlayer.sheetMap || []).find(x => x.q === q); if (m) window.AwsajPlayer.nav.sheet(m); }, sq); await wait(1500);
      const ss = `#sheet .pm[data-q="${sq}"]`;
      await press(ss, 'same'); await wait(2500);
      v = await p.evaluate(() => { const o = document.getElementById('rgpop'); return { open: !!o && !o.hidden, code: (document.querySelector('#rgpop .rg-code') || {}).textContent, lvl: (document.querySelector('#rgpop .rgv') || { dataset: {} }).dataset.level }; });
      ok(v.open && v.lvl === 'same' && /^v\d+$/.test(v.code), `${tag}: PDF view: Same shows a new version over the sheet with its code (${JSON.stringify(v)})`);
      await p.click('#sbar [data-sb=pen]'); await wait(300);
      const r = await p.evaluate(() => { const c = document.querySelector('#rgpop .rgp-ink').getBoundingClientRect(); return [c.left + c.width / 2, c.top + c.height / 2]; });
      await p.mouse.move(r[0] - 40, r[1]); await p.mouse.down(); await p.mouse.move(r[0] + 40, r[1] + 10, { steps: 6 }); await p.mouse.up(); await wait(200);
      ok(await p.evaluate(() => { const c = document.querySelector('#rgpop .rgp-ink'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; for (let i = 3; i < d.length; i += 4) if (d[i]) return true; return false; }), `${tag}: PDF view: the pen draws on the generated problem`);
      await p.click('#sbar [data-sb=pen]'); await wait(200);
      await p.keyboard.press('Escape'); await wait(300);
      ok(await p.evaluate(() => document.getElementById('rgpop').hidden), `${tag}: PDF view: Esc closes it`);
    }
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 2).join(' | ')})`);
    await ctx.close();
    console.log(`${tag}: ${passes} pass, ${fails} fail so far`);
  }
  await b.close();
  console.log(`regen_buttons: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
