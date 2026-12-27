// Tim's player requests (5 Dec; lessons/player/player.js, simplebar.js, aplus.js):
// - a tap on a picture shows the picture big (the pen draws on it, with its own ink); a tap elsewhere in a problem box
//   shows the whole problem big; Esc, Close or a tap outside closes the picture;
// - opening the pen menu does not move or resize the slide (the stage's rect is the same before and after).
//   node lessons/_kit/handoff/team/tests/player_requests_test.js PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
// layout C (Tim, 6 Dec): in A+ the pens left the bottom bar for the pen rail; this presses the bar's button where it has one,
// else the same pen's own button (it toggles the same way)
const sbPress = id => { const b = document.querySelector(`#sbar [data-sb="${id}"]`); if (b && b.offsetWidth) return b.click();
  const k = { pen: 'pen', eraser: 'eraser', mgcolor: 'color', mganswer: 'answer' }[id]; document.querySelector(`#apTeach [data-ink="${k}"]`).click(); };
const PORT = +(process.argv[2] || 8977);
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const CASES = [['g1-the-5-times-table', 2], ['pk-compare-mass', 2], ['g3-add-and-subtract-1s-10s-100s-and-1000s', 2]];
const rect = (p, s) => p.evaluate(s => { const r = document.querySelector(s).getBoundingClientRect(); return [r.left, r.top, r.width, r.height].map(v => Math.round(v * 10) / 10).join(','); }, s);

(async () => {
  const b = await chromium.launch();
  for (const [slug, n] of CASES) for (const lay of ['aplus', 'classic']) {
    const tag = `${slug} ${lay}`;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}&bar=simple#slide=${n}`); await p.waitForTimeout(2800);
    // the pen menu: no layout shift
    const s0 = await rect(p, '#stage');
    await p.evaluate(sbPress, 'pen'); await p.waitForTimeout(700);
    const s1 = await rect(p, '#stage');
    ok(s0 === s1, `${tag}: the pen menu does not move or resize the slide (${s0} -> ${s1})`);
    if (lay === 'aplus') ok(await p.evaluate(() => { const e = document.getElementById('apPen'); return !!e && e.classList.contains('on'); }), `${tag}: the pen menu is open`);
    await p.click('#sbMoreBtn'); await p.waitForTimeout(400);
    ok(await rect(p, '#stage') === s0, `${tag}: the More menu (colors and sizes) does not move the slide`);
    await p.keyboard.press('Escape'); await p.evaluate(sbPress, 'pen'); await p.waitForTimeout(500);
    ok(await rect(p, '#stage') === s0, `${tag}: back to the pointer: the slide is where it was`);
    // a picture in a box: the picture big
    const pic = await p.evaluate(() => { const s = document.querySelector('#stage section.on');
      const e = [...s.querySelectorAll('.wcell img, .wcell svg, .ccell img, .ccell svg, .ecell img, .ecell svg, .acell img, .acell svg')].find(x => { if (x.parentElement.closest('svg') || x.closest('.bar,.badge,.lu,button')) return false; const r = x.getBoundingClientRect(); return r.width > 18 && r.height > 18; });
      if (!e) return null; const r = e.getBoundingClientRect(), c = e.closest('.wcell, .ccell, .ecell, .acell').getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2, w: r.width, cell: [c.left + 8, c.top + c.height - 8] }; });
    if (pic) {
      await p.mouse.click(pic.x, pic.y); await p.waitForTimeout(600);
      const v = await p.evaluate(() => ({ open: window.AwsajPlayer.popOpen(), t: (document.querySelector('#ydhead .ypt') || {}).textContent, w: (document.querySelector('#ydpop .yppicbox') || { getBoundingClientRect: () => ({ width: 0 }) }).getBoundingClientRect().width }));
      ok(v.open && v.t === 'Picture' && v.w > pic.w * 2, `${tag}: a tap on a picture shows it big (${Math.round(pic.w)} -> ${Math.round(v.w)} px)`);
      // the pen draws on it, and the slide's own ink is not touched
      await p.evaluate(sbPress, 'pen'); await p.waitForTimeout(300);
      const pr = await p.evaluate(() => { const r = document.getElementById('ydpop').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
      await p.mouse.move(pr[0] - 60, pr[1]); await p.mouse.down(); await p.mouse.move(pr[0] + 60, pr[1] + 30, { steps: 8 }); await p.mouse.up(); await p.waitForTimeout(300);
      const ink = await p.evaluate(() => { try { const k = Object.keys(JSON.parse(localStorage.getItem('lesson:' + window.LESSON.id + ':ink') || '{}')); return k; } catch (e) { return []; } });
      ok(ink.some(k => /:y10\d\d/.test(k)), `${tag}: the pen draws on the picture, with its own ink (${ink})`);
      await p.evaluate(sbPress, 'pen'); await p.waitForTimeout(200);
      await p.keyboard.press('Escape'); await p.waitForTimeout(300);
      ok(!(await p.evaluate(() => window.AwsajPlayer.popOpen())), `${tag}: Esc closes the picture`);
      // a tap outside closes it
      const again = await p.evaluate(() => { const s = document.querySelector('#stage section.on');
        const e = [...s.querySelectorAll('.wcell img, .wcell svg, .ccell img, .ccell svg, .ecell img, .ecell svg, .acell img, .acell svg')].find(x => { if (x.parentElement.closest('svg') || x.closest('.bar,.badge,.lu,button')) return false; const r = x.getBoundingClientRect(); return r.width > 18 && r.height > 18; });
        const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
      await p.mouse.click(again[0], again[1]); await p.waitForTimeout(500);
      const st = await p.evaluate(() => { const r = document.getElementById('stage').getBoundingClientRect(), q = document.getElementById('ydpop').getBoundingClientRect(); return { inside: [q.left + 4, q.top + 4], outside: r.left > 12 ? [r.left - 6, r.top + r.height / 2] : null }; });
      if (st.outside) { await p.mouse.click(st.outside[0], st.outside[1]); await p.waitForTimeout(300); ok(!(await p.evaluate(() => window.AwsajPlayer.popOpen())), `${tag}: a tap outside closes the picture`); }
      else await p.keyboard.press('Escape');
      await p.keyboard.press('Escape'); await p.waitForTimeout(200);
      // a tap elsewhere in the box: the whole problem big
      const cellNow = await p.evaluate(() => { const c = window.AwsajPlayer.probs()[Math.max(0, window.AwsajPlayer.pick())].getBoundingClientRect(); return [c.left + 8, c.top + c.height - 8]; });
      await p.mouse.click(cellNow[0], cellNow[1]); await p.waitForTimeout(600);
      const pb = await p.evaluate(() => ({ open: window.AwsajPlayer.popOpen(), t: (document.querySelector('#ydhead .ypt') || {}).textContent }));
      ok(pb.open && /\d+ of \d+/.test(pb.t), `${tag}: a tap elsewhere in the box shows the problem big (${pb.t})`);
      await p.keyboard.press('Escape');
    } else console.log(`  note: ${tag}: no picture in a box on slide ${n}`);
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 2).join(' | ')})`);
    await ctx.close();
    console.log(`${tag}: ${passes} pass, ${fails} fail so far`);
  }
  await b.close();
  console.log(`player_requests: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
