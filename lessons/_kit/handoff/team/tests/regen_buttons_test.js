// Regenerate on the lesson problems (Tim, 5 Dec; lessons/player/regenbtns.js, regenview.js, regen_matches.json), in the
// problem's ONE corner button (probmenu.js, Tim 5 Dec, night): touching it opens Steps, Easier, Same, Harder, Practice, Feedback.
// - every matched problem (regen_matches.json) has Easier / Same / Harder in its corner button, on the slides and on the PDF view; no other problem has them;
// - Easier is not there when the engine says the problem is already the easiest kind (hide "e"); Harder likewise ("h");
// - Easier / Same / Harder show a generated problem in the big view with its version code (Same: v1, then v2), the pen draws on it;
// - Practice page: a new tab with a page of 8 problems (and its key); Feedback: the feedback dialog, about this problem;
// - the corner button covers no text, picture or answer box of its problem; every button is at least 44 x 44 px on screen;
// - a tap outside the open group closes it;
// - warm-up boxes and Check boxes have Easier / Same / Harder too (Tim, 5 Dec: "like the rest of the lesson");
// - ladders (Tim, 5 Dec: "a full ladder for every problem"): Easier x3 and Harder x3 from a problem step exactly one level each,
//   shown as "Level n of N"; the Practice page from a shown problem is centred on that level;
// - the warm-up's whole set (Tim, 5 Dec, night): Easier / Same / Harder for the whole set redraw the warm-up boxes, the
//   answers slide and the warm-up on the student sheet (which prints), labelled with the set's level, a "same" tag on a box
//   that did not change; Lesson puts it back; Print set opens the set and its key.
//   node lessons/_kit/handoff/team/tests/regen_buttons_test.js PORT [screenshot dir]
// Serve the repo root first: python3 -m http.server PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path');
// layout C (Tim, 6 Dec): in A+ the pens left the bottom bar for the pen rail; this presses the bar's button where it has one,
// else the same pen's own button (it toggles the same way)
const sbPress = id => { const b = document.querySelector(`#sbar [data-sb="${id}"]`); if (b && b.offsetWidth) return b.click();
  const k = { pen: 'pen', eraser: 'eraser', mgcolor: 'color', mganswer: 'answer' }[id]; document.querySelector(`#apTeach [data-ink="${k}"]`).click(); };
const PORT = +(process.argv[2] || 8977), SHOTS = process.argv[3] || '';
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const CASES = [['g2-compare-numbers-to-1000', 'g2'], ['g3-6-times-table-and-division-facts', 'g3']];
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
    if (process.env.ONLY && process.env.ONLY !== g + '-' + lay) continue;   // ONLY=g3-classic runs one of the four alone
    const tag = `${slug} ${lay}`;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}&bar=simple`);
    await p.waitForFunction(() => window.AwsajRegen && window.AwsajRegen.ready, null, { timeout: 15000 }); await wait(1500);
    const info = await p.evaluate(async () => {
      const d = await (await fetch('../player/regen_matches.json')).json(), ms = d.lessons[window.LESSON.id] || [];
      const QK = { warm: 'warm', prereq: 'pre', ido: 'ido', wedo: 'wedo', youdo: 'youdo', exit: 'exit' };
      const S = window.AwsajPlayer.slides, cl = [...document.querySelectorAll('#stage .pm')].filter(c => !/^hw-/.test(c.dataset.q)).filter(c =>   // the homework slides (hw-) are matched on their own
          / same /.test(' ' + c.dataset.items + ' '));
      return { want: ms.map(m => ({ q: QK[m[0]] + '-' + m[1], hide: m[4] || '' })), have: cl.map(c => c.dataset.q),
        slides: [...new Set(cl.map(c => S.indexOf(c.closest('section'))))],
        onAnswers: [...document.querySelectorAll('#stage .pm')].filter(c => (c.closest('section').querySelector('.aval, .ylist.ans') || /Title|Learn/.test(c.closest('section').dataset.sec)) && (c.dataset.items || '') !== 'feedback').length,   // only Feedback there (Options everywhere, Tim 6 Dec)
        warm: cl.filter(c => /^warm-/.test(c.dataset.q) && c.closest('.w4grid > .wcell')).length, warmWant: ms.filter(m => m[0] === 'warm').length,
        pre: cl.filter(c => /^pre-/.test(c.dataset.q) && c.closest('.cgrid > .ccell')).length, ladders: ms.filter(m => m[5] && m[5].c).length };
    });
    ok(info.want.length > 0, `${tag}: the lesson has matched problems (${info.want.length})`);
    ok(info.have.length === info.want.length && info.want.every(w => info.have.includes(w.q)), `${tag}: every matched problem has Easier / Same / Harder in its corner button, and only those (${info.have.length} of ${info.want.length}: ${info.have.join(' ')})`);
    ok(info.onAnswers === 0, `${tag}: answer slides and the title: a corner button with Feedback only (${info.onAnswers})`);
    ok(info.warmWant > 0 && info.warm === info.warmWant, `${tag}: the warm-up boxes have Easier / Same / Harder in their corner button (${info.warm} of ${info.warmWant})`);
    if (g === 'g2') ok(info.pre > 0, `${tag}: the Check boxes have Easier / Same / Harder in their corner button (${info.pre})`);
    ok(info.ladders === info.want.length, `${tag}: every matched problem has its ladder (${info.ladders} of ${info.want.length})`);
    // every slide with buttons: size, Easier / Harder rules, nothing covered
    let n = 0, small = [], cover = [], rules = [];
    for (const si of info.slides) {
      await p.evaluate(i => window.AwsajPlayer.nav.go(i), si); await wait(1300);
      const m = await p.evaluate(MEASURE, '#stage section.on .pm');
      m.filter(c => c.same).forEach(c => { n++;
        if (c.min < 20 || c.min > 26) small.push(c.q + ' ' + c.min);
        if (c.hit) cover.push(c.q + ' ' + c.hit);
        const w = info.want.find(x => x.q === c.q) || { hide: '' };
        if (c.easier === w.hide.includes('e') || c.harder === w.hide.includes('h')) rules.push(c.q);
      });
    }
    ok(n === info.want.length, `${tag}: every corner button measured on its slide (${n})`);
    ok(!small.length, `${tag}: every corner button is about 22 px on screen (Tim, 10 Dec, S2) (${small.join(', ')})`);
    ok(!cover.length, `${tag}: no corner button covers its problem's text, picture or answer box (${cover.join(', ')})`);
    ok(!rules.length, `${tag}: Easier only where the engine can make an easier problem, Harder likewise (${rules.join(', ')})`);
    if (SHOTS && g === 'g2') { await p.evaluate(() => window.AwsajPlayer.nav.go(3)); await wait(1300); await p.screenshot({ path: path.join(SHOTS, `7-regen-buttons-g2-slide-${lay}.png`) }); }

    // Easier (or Same, where there is no Easier) -> the big view with its code; Same -> v2; Harder
    // (a problem that newnums.js covers changes in the slide itself, with no big view: new_nums_test.js)
    const inSlide = await p.evaluate(() => window.AwsajRegen.list.filter(m => window.AwsajNewNums && m.slide && window.AwsajNewNums.can(m)).map(m => m.q)), big = info.want.filter(w => !inSlide.includes(w.q));
    const first = big.find(w => !w.hide.includes('e')) || big[0] || info.want[0];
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
    await p.evaluate(sbPress, 'pen'); await wait(300);
    const pr = await p.evaluate(() => { const r = document.getElementById('ydpop').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
    await p.mouse.move(pr[0] - 50, pr[1]); await p.mouse.down(); await p.mouse.move(pr[0] + 50, pr[1] + 20, { steps: 8 }); await p.mouse.up(); await wait(300);
    const ink = await p.evaluate(() => { try { return Object.keys(JSON.parse(localStorage.getItem('lesson:' + window.LESSON.id + ':ink') || '{}')); } catch (e) { return []; } });
    ok(ink.some(k => /:y2000$/.test(k)), `${tag}: the pen draws on the generated problem, with its own ink (${ink})`);
    await p.evaluate(sbPress, 'pen'); await wait(200);
    await p.click('#ydhead .rgb-head [data-rg="same"]'); await wait(1200);
    v = await p.evaluate(() => ({ code: (document.querySelector('#ydpop .rgv .rg-code') || {}).textContent, lvl: (document.querySelector('#ydpop .rgv') || { dataset: {} }).dataset.level }));
    ok(v.code === 'v2' && v.lvl === 'same', `${tag}: Same in the big view: a new version, v2 (${JSON.stringify(v)})`);
    await p.keyboard.press('Escape'); await wait(300);
    ok(!(await p.evaluate(() => window.AwsajPlayer.popOpen())), `${tag}: Esc closes the generated problem`);
    // the ladder: Easier x3 then (from the lesson's level) Harder x3, one level each, "Level n of N"; Practice at the shown level
    {
      // a problem with 3 or more levels below and above (an I Do or We Do problem first)
      const lqs = await p.evaluate(qs => Promise.all(qs.map(q => window.AwsajRegen.ladder(q).then(L => ({ q, ok: L && L.at >= 3 && L.levels.length - 1 - L.at >= 3 })))), info.want.map(w => w.q));
      const lq = big.find(w => /^(ido|wedo)-/.test(w.q) && lqs.find(x => x.q === w.q).ok) || big.find(w => lqs.find(x => x.q === w.q).ok) || first;
      const ls = await p.evaluate(q => window.AwsajPlayer.slides.indexOf(document.querySelector(`#stage .pm[data-q="${q}"]`).closest('section')), lq.q);
      await p.evaluate(i => window.AwsajPlayer.nav.go(i), ls); await wait(1000);
      const L = await p.evaluate(q => window.AwsajRegen.ladder(q), lq.q);
      ok(L && L.at >= 2 && L.levels.length - 1 - L.at >= 2, `${tag}: ${lq.q} has 2 or more levels below and above (${L && L.at + 1} of ${L && L.levels.length})`);
      const lsel = `#stage section.on .pm[data-q="${lq.q}"]`, lvl = () => p.evaluate(() => { const c = document.querySelector('#ydpop .rgv'); return c ? { j: +c.dataset.ladderLevel, n: +c.dataset.ladderCount, bar: c.querySelector('.rg-bar').textContent } : null; });
      const walk = async k => { const seen = []; await press(lsel, k); await wait(1500); seen.push(await lvl());
        for (let i = 0; i < 2; i++) { await p.click(`#ydhead .rgb-head [data-rg="${k}"]`); await wait(1200); seen.push(await lvl()); } return seen; };
      const down = await walk('easier');
      ok(down.every((x, i) => x && x.j === L.at + 1 - (i + 1)) && down.every(x => new RegExp('Level ' + x.j + ' of ' + x.n).test(x.bar)), `${tag}: Easier x3 steps down one level at a time, "Level n of N" (${down.map(x => x && x.j).join(' ')}; lesson level ${L.at + 1})`);
      ok(/Prerequisite|Level/.test(down[2].bar), `${tag}: the level's name shows (${down[2].bar.slice(0, 90)})`);
      await p.keyboard.press('Escape'); await wait(300);
      const up = await walk('harder');
      ok(up.every((x, i) => x && x.j === L.at + 1 + (i + 1)), `${tag}: Harder x3 steps up one level at a time (${up.map(x => x && x.j).join(' ')})`);
      if (SHOTS && g === 'g2' && lay === 'aplus') await p.screenshot({ path: path.join(SHOTS, 'ladder-harder3-g2.png') });
      // Practice from the problem shown: a page centred on THAT level
      const tab2 = ctx.waitForEvent('page', { timeout: 15000 });
      await p.click('#ydhead .rgb-head [data-rg="practice"]');
      const np2 = await tab2; await np2.waitForFunction(() => document.querySelectorAll('.rg-page').length >= 2, null, { timeout: 15000 }); await wait(800);
      const pl = await np2.evaluate(() => ({ lv: +document.getElementById('pages').dataset.ladderLevel, tag: document.querySelector('.rg-lvl').textContent, n: [...document.querySelectorAll('.rg-page')].filter(x => !x.querySelector('.rg-keytag')).reduce((a, x) => a + x.querySelectorAll('.rg-pc2').length, 0) }));
      ok(pl.lv === up[2].j && pl.tag === 'Level ' + up[2].j + ' of ' + up[2].n && pl.n === 8, `${tag}: Practice from the shown problem is centred on its level (${JSON.stringify(pl)}, shown ${up[2].j})`);
      await np2.close();
      await p.keyboard.press('Escape'); await wait(300);
    }
    // the warm-up: its boxes' buttons and the whole set
    {
      const ws = await p.evaluate(() => window.AwsajPlayer.slides.findIndex(s => s.dataset.sec === 'Warm-up' && s.querySelector('.w4grid .pm')));
      ok(ws >= 0, `${tag}: the warm-up slide has problem buttons`);
      await p.evaluate(i => window.AwsajPlayer.nav.go(i), ws); await wait(1200);
      const wm = (await p.evaluate(MEASURE, '#stage section.on .w4grid .pm')).filter(c => c.same);
      ok(wm.length === info.warmWant && wm.every(c => c.min >= 20 && c.min <= 26 && !c.hit), `${tag}: warm-up buttons: about 22 px (S2), cover nothing (${wm.map(c => c.q + ':' + c.min + '/' + c.hit).join(' ')})`);
      // the whole set: one gear button in the warm-up's header (Tim, 6 Dec, final design); it opens the set's buttons
      const gear = await p.evaluate(() => { const b = document.querySelector('#stage section.on .bar .rgw > .rgw-gear'); const r = b && b.getBoundingClientRect(); return b ? { min: Math.min(r.width, r.height), hidden: document.querySelector('#stage section.on .rgw-menu').hidden } : null; });
      ok(gear && gear.min >= 44 && gear.hidden, `${tag}: the warm-up header has the whole-set gear button, its menu closed (${JSON.stringify(gear)})`);
      await p.click('#stage section.on .rgw > .rgw-gear'); await wait(1500);
      const bar = await p.evaluate(() => { const g = document.querySelector('#stage section.on .rgw'); return g && { n: g.querySelectorAll('[data-ws]').length, min: Math.min(...[...g.querySelectorAll('.rgb-b')].map(b => Math.min(b.getBoundingClientRect().width, b.getBoundingClientRect().height))), t: g.querySelector('.rgw-lvl').textContent, ln: g.querySelector('.rgw-ln').textContent }; });
      ok(bar && bar.n === 5 && bar.min >= 44 && bar.t === 'Lesson set' && /^Level \d+ of \d+$/.test(bar.ln), `${tag}: the gear opens Easier, Same, Harder, Print, Lesson and "Level n of N" (${JSON.stringify(bar)})`);
      if (SHOTS && g === 'g3' && lay === 'aplus') await p.screenshot({ path: path.join(SHOTS, 'warmup-buttons-g3.png') });
      const before = await p.evaluate(() => [...document.querySelectorAll('#stage section.on .w4grid > .wcell')].map(c => c.innerText));
      await p.click('#stage section.on .rgw [data-ws="harder"]'); await wait(2500);
      const lv0 = bar.ln;
      const st = await p.evaluate(() => ({ s: window.AwsajRegen.warm.state(), ln: document.querySelector('#stage section.on .rgw-ln').textContent, t: document.querySelector('#stage section.on .rgw-lvl').textContent, boxes: document.querySelectorAll('#stage section.on .w4grid > .wcell.rgw-new .rgw-p').length,
        ans: [...window.AwsajPlayer.slides].filter(s => s.querySelector('.w4ans')).map(s => s.querySelectorAll('.rgw-p').length)[0] || 0,
        cells: document.querySelectorAll('#stage section.on .w4grid > .wcell').length, tags: document.querySelectorAll('#stage section.on .w4grid > .wcell > .rgw-same').length,
        sheetTags: document.querySelectorAll('#sheet .rgw-ssame').length }));
      ok(st.s.made && st.s.k === 1 && st.s.cur.length + st.s.inSlide.length > 0 && st.boxes === st.s.cur.length && /^Harder set: each problem 1 level up/.test(st.t), `${tag}: whole set Harder: every warm-up problem one level up, on the slide (${st.boxes}, "${st.t}")`);
      ok(+st.ln.split(' ')[1] === +lv0.split(' ')[1] + 1, `${tag}: whole set Harder: the set's level goes up one (${lv0} -> ${st.ln})`);
      ok(st.ans === st.s.cur.length, `${tag}: whole set Harder: the answers slide shows the new key (${st.ans})`);
      const changed = st.s.cur.concat(st.s.inSlide).filter(c => !c.same).length;      // inSlide: new numbers in the lesson's own box (new_nums_test.js)
      ok(st.tags === st.cells - changed, `${tag}: whole set Harder: a "same" tag on each box that did not change (${st.tags} tags, ${st.cells} boxes, ${changed} changed)`);
      const L0 = await p.evaluate(qs => Promise.all(qs.map(q => window.AwsajRegen.ladder(q))), st.s.cur.map(c => c.q));
      ok(st.s.cur.every((c, i) => c.level === L0[i].at + 2), `${tag}: whole set Harder: each problem is one level above its own (${st.s.cur.map((c, i) => c.level + '/' + (L0[i].at + 1)).join(' ')})`);
      if (SHOTS && g === 'g3' && lay === 'aplus') await p.screenshot({ path: path.join(SHOTS, 'warmup-set-harder-g3.png') });
      // a box made again on its own shows in the set
      await p.keyboard.press('Escape'); await wait(300);
      if (st.s.cur.length) {
      const wq = st.s.cur[0].q;
      await press(`#stage section.on .pm[data-q="${wq}"]`, 'same'); await wait(1500); await p.keyboard.press('Escape'); await wait(500);
      const one = await p.evaluate(q => ({ code: window.AwsajRegen.warm.state().cur.find(c => c.q === q).code, box: (document.querySelector(`#stage section.on .pm[data-q="${q}"]`).closest('.wcell').querySelector('.rgw-p') || { dataset: {} }).dataset.code }), wq);
      ok(/^v\d+$/.test(one.code) && one.box === one.code, `${tag}: a warm-up box made again on its own shows in the set (${JSON.stringify(one)})`);
      // its corner button's Practice: a whole page of that type at the level the box shows now (Tim, 6 Dec)
      const tab4 = ctx.waitForEvent('page', { timeout: 15000 });
      await press(`#stage section.on .pm[data-q="${wq}"]`, 'practice');
      const np4 = await tab4; await np4.waitForFunction(() => document.querySelectorAll('.rg-page').length >= 2, null, { timeout: 15000 }); await wait(600);
      const lv4 = await np4.evaluate(() => +document.getElementById('pages').dataset.ladderLevel), want4 = await p.evaluate(q => window.AwsajRegen.warm.state().cur.find(c => c.q === q).level, wq);
      ok(lv4 === want4, `${tag}: Practice from a changed warm-up box is at the level it shows (${lv4}, shown ${want4})`);
      await np4.close();
      }
      // the student sheet: the set over the sheet's warm-up, labelled, and it prints
      await p.evaluate(() => window.AwsajPlayer.setMode('sheet'));
      await p.waitForFunction(() => document.querySelectorAll('#sheet .rgw-sheet').length > 0, null, { timeout: 15000 }).catch(() => { }); await wait(2000);
      const sw = await p.evaluate(() => ({ n: document.querySelectorAll('#sheet .rgw-sheet').length, lbl: (document.querySelector('#sheet .rgw-slbl') || {}).textContent || '', same: document.querySelectorAll('#sheet .rgw-ssame').length }));
      ok(sw.n === st.s.cur.length + st.s.inSlide.length && /^Warm-up: Harder set/.test(sw.lbl), `${tag}: the student sheet shows the set, labelled (${JSON.stringify(sw)})`);
      ok(sw.same === st.tags, `${tag}: the student sheet has the same "same" tags (${sw.same} of ${st.tags})`);
      if (SHOTS && g === 'g3' && lay === 'aplus') { await p.evaluate(() => { const m = (window.AwsajPlayer.sheetMap || []).find(x => x.q === 'warm-0'); if (m) window.AwsajPlayer.nav.sheet(m); }); await wait(1500); await p.screenshot({ path: path.join(SHOTS, 'warmup-set-sheet-g3.png') }); }
      await p.emulateMedia({ media: 'print' });
      ok(await p.evaluate(() => [...document.querySelectorAll('#sheet .rgw-sheet, #sheet .rgw-slbl')].every(e => getComputedStyle(e).display !== 'none') && [...document.querySelectorAll('.rgw')].every(e => getComputedStyle(e).display === 'none')), `${tag}: the set on the sheet prints (its bar does not)`);
      await p.emulateMedia({ media: 'screen' });
      await p.evaluate(() => window.AwsajPlayer.setMode('slides')); await wait(800);
      await p.evaluate(i => window.AwsajPlayer.nav.go(i), ws); await wait(800);
      // Print set: the set and its key, labelled
      const tab3 = ctx.waitForEvent('page', { timeout: 15000 });
      await p.evaluate(() => window.AwsajRegen.warm.open(true)); await wait(400);
      await p.click('#stage section.on .rgw [data-ws="print"]');
      const np3 = await tab3; await np3.waitForFunction(() => document.querySelectorAll('#pages .rg-page').length === 2, null, { timeout: 15000 }); await wait(800);
      const ps = await np3.evaluate(() => ({ n: document.querySelectorAll('#pages .rg-page')[0].querySelectorAll('.rg-pc2').length, key: !!document.querySelectorAll('#pages .rg-page')[1].querySelector('.rg-keytag'), name: document.getElementById('pages').dataset.set, words: document.body.innerText }));
      ok(ps.n === 4 && ps.key && /Harder set|made again/.test(ps.name), `${tag}: Print set: the 4 problems and the key, labelled (${ps.n}, ${ps.name})`);
      ok(!/\btest\b|\u2014/i.test(ps.words), `${tag}: the warm-up page says no "test" and has no long dashes`);
      // "Fill the page": the set first, then more like it, with a matching key
      await np3.click('.rgpp-ch[data-ch="pagesFill"]'); await wait(800);
      const pf = await np3.evaluate(() => { const f = document.getElementById('pagesFill'), pg = f.querySelectorAll('.rg-page');
        return { shown: !f.hidden && document.getElementById('pages').hidden, n: pg[0].querySelectorAll('.rg-pc2').length, k: pg[1].querySelectorAll('.rg-pc2').length, key: !!pg[1].querySelector('.rg-keytag') }; });
      ok(pf.shown && pf.n > 4 && pf.k === pf.n && pf.key, `${tag}: Print set "Fill the page": the set, then more like it, and a matching key (${JSON.stringify(pf)})`);
      if (SHOTS && g === 'g3' && lay === 'aplus') await np3.screenshot({ path: path.join(SHOTS, 'warmup-set-print-g3.png') });
      await np3.close();
      if (await p.evaluate(() => document.querySelector('#stage section.on .rgw-menu').hidden)) { await p.click('#stage section.on .rgw > .rgw-gear'); await wait(400); }
      await p.click('#stage section.on .rgw [data-ws="reset"]'); await wait(800);
      const back = await p.evaluate(() => ({ t: document.querySelector('#stage section.on .rgw-lvl').textContent, left: document.querySelectorAll('.rgw-p').length, txt: [...document.querySelectorAll('#stage section.on .w4grid > .wcell')].map(c => c.innerText) }));
      ok(back.t === 'Lesson set' && back.left === 0 && JSON.stringify(back.txt) === JSON.stringify(before), `${tag}: Lesson puts the lesson's own warm-up back (${back.t}, ${back.left})`);
      await p.evaluate(i => window.AwsajPlayer.nav.go(i), si); await wait(800);
    }
    const hq = big.find(w => !w.hide.includes('h'));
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
    const np = await tab; await np.waitForFunction(() => document.querySelectorAll('.rg-page').length >= 2, null, { timeout: 15000 }); await wait(1200);
    const pp = await np.evaluate(() => ({ n: [...document.querySelectorAll('.rg-page')].filter(x => !x.querySelector('.rg-keytag')).reduce((a, x) => a + x.querySelectorAll('.rg-pc2').length, 0), key: !!document.querySelector('.rg-page .rg-keytag'), print: !!document.querySelector('.rgpp-bar button'), words: document.body.innerText }));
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
    v = await p.evaluate(s => { const c = document.querySelector(s); return { open: c.classList.contains('open'), keys: [...c.querySelectorAll('.pm-g > [data-pm]')].filter(b => b.offsetWidth).map(b => b.dataset.pm), min: Math.min(...[...c.querySelectorAll('.pm-g > [data-pm]')].filter(b => b.offsetWidth).map(b => { const r = b.getBoundingClientRect(); return Math.min(r.width, r.height); })) }; }, sel);
    ok(v.open && v.keys.includes('same') && v.keys.includes('practice') && !v.keys.includes('print') && !v.keys.includes('feedback') && v.min >= 44, `${tag}: the corner + opens its group of buttons, each 44 px or more; Feedback is the bubble beside it, not in the group (S2) (${JSON.stringify(v)})`);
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
    const sh = (await p.evaluate(MEASURE, '#sheet .pm')).filter(c => c.same && !/^hw-/.test(c.q));
    const onSheet = await p.evaluate(want => { const m = window.AwsajPlayer.sheetMap || []; return want.filter(w => m.some(x => x.q === w.q)).length; }, info.want);
    ok(sh.length > 0 && sh.length === onSheet, `${tag}: PDF view: Easier / Same / Harder in the corner button of each matched sheet problem (${sh.length} of ${onSheet})`);
    ok(sh.every(c => c.min >= 6), `${tag}: PDF view: corner buttons drawn, sized with the page (S2: 6 px or more) (${sh.map(c => c.min).join(',')})`);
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
      await p.evaluate(sbPress, 'pen'); await wait(300);
      const r = await p.evaluate(() => { const c = document.querySelector('#rgpop .rgp-ink').getBoundingClientRect(); return [c.left + c.width / 2, c.top + c.height / 2]; });
      await p.mouse.move(r[0] - 40, r[1]); await p.mouse.down(); await p.mouse.move(r[0] + 40, r[1] + 10, { steps: 6 }); await p.mouse.up(); await wait(200);
      ok(await p.evaluate(() => { const c = document.querySelector('#rgpop .rgp-ink'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; for (let i = 3; i < d.length; i += 4) if (d[i]) return true; return false; }), `${tag}: PDF view: the pen draws on the generated problem`);
      await p.evaluate(sbPress, 'pen'); await wait(200);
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
