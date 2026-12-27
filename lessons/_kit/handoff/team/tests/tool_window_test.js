// The larger tool window (Tim, 25 Dec, look B). A tool opens beside the slide; its ⤢ button gives it the room of the slide,
// with the problem in one line on top.
//   NODE_PATH=$(npm root -g) node tool_window_test.js [port]
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8000;
const CASES = [
  ['g4-divide-by-10-100-and-1000', 'ido-1', /slider/i], ['g1-compare-number-sentences', 'wedo-3', /equation balance/i],
  ['g2-calculate-perimeter', 'youdo-3', /walk the edge/i], ['g2-spot-the-pattern', 'wedo-1', /rule table/i],
  ['g2-solve-problems-with-time', 'exit-0', /time line/i], ['g1-10s-on-the-number-line-to-100', 'wedo-0', /stick/i],
  // the other tools (Tim, 25 Dec: every tool can pop out)
  ['g1-compare-mass', 'wedo-1', /ten frame/i], ['g2-add-money-us-dollars-cents', 'ido-0', /money/i], ['g1-recognise-a-half', 'ido-0', /fraction circles/i],
  ['g3-convert-to-the-24-hour-clock', 'ido-0', /clock/i], ['g1-make-patterns-with-2d-and-3d-shapes', 'ido-0', /pattern maker/i], ['g1-lines-of-symmetry-on-shapes', 'wedo-1', /geoboard/i]];
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch(), jobs = CASES.flatMap(c => [[1366, 768], [1280, 640]].map(v => [c, v]));
  await Promise.all([1, 2, 3].map(async () => {
    while (jobs.length) {
      const [[L, key, rx], [w, h]] = jobs.shift(), T = `${L} ${key} ${w}x${h}: `;
      const c = await b.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block', reducedMotion: 'reduce' }), p = await c.newPage(), er = [];
      p.on('pageerror', e => er.push(String(e).slice(0, 120)));
      await p.goto(`http://127.0.0.1:${PORT}/lessons/${L}/index.html?layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
      await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready && window.AwsajSteps && AwsajSteps.ready && window.AwsajTK, null, { timeout: 60000 }); await p.waitForTimeout(500);
      await p.evaluate(k => { const N = AwsajNav.toc, t = typeof N === 'function' ? N() : N, it = t.flatMap(x => x.items).find(x => x.key === k); AwsajPlayer.nav.go(it.slide, it.pick != null ? it.pick : 0); }, key); await p.waitForTimeout(400);
      const name = await p.evaluate(s => { const r = new RegExp(s, 'i'), e = [...document.querySelectorAll('.gbest-top .gbb')].find(x => r.test(x.textContent)); if (e) e.click(); return !!e; }, rx.source); ok(name, T + 'the tool is in the Best tools row'); await p.waitForTimeout(700);
      const look = () => p.evaluate(() => {
        const V = e => { if (!e) return null; const r = e.getBoundingClientRect(); return r.width && r.height ? { l: r.left, t: r.top, r: r.right, b: r.bottom, w: r.width, h: r.height } : null; }, t = AwsajTK.live().pop(), root = t && t.root, q = s => root && root.querySelector(s);
        return { wide: document.documentElement.classList.contains('ap-tw'), line: (document.querySelector('#apTwLine .tw-t') || {}).textContent || '', L: V(document.querySelector('#apTwLine')), root: V(root), pic: V(q('.wy-pic')), dm: V(q('.wy-dm')), next: V(q('.dm-next')), play: V(q('.dm-play')), W: innerWidth, H: innerHeight };
      });
      let s = await look(); const sl0 = await p.evaluate(() => { const r = document.querySelector('#stage').getBoundingClientRect(); return r.width * r.height; });
      ok(!s.wide && !s.L && s.root && sl0 > w * h * .15, T + 'the tool opens beside the slide');
      await p.evaluate(() => { const x = [...document.querySelectorAll('.tpl')].find(e => !e.hidden && e.getBoundingClientRect().width); x.click(); }); await p.waitForTimeout(700); s = await look();
      ok(s.wide && s.L, T + 'the tool takes the room of the slide'); ok(s.line.trim().length > 5, T + 'the problem is in the line on top');
      ok(s.pic && s.dm && s.dm.w * s.dm.h && s.pic.r <= s.dm.l + 1, T + 'the picture is beside the step words');
      ok(s.L && s.root && s.root.t >= s.L.b - 1, T + 'the line does not cover the tool');
      ok(s.next && s.next.b <= s.root.b + 1 && s.play && s.play.b <= s.root.b + 1 && s.play.h >= 40, T + 'Next step and Play steps are in sight');
      ok(s.root && s.root.r <= s.W + 1 && s.root.b <= s.H, T + 'the tool is inside the screen');
      // Try it works at the same size
      await p.evaluate(() => { const r = AwsajTK.live().pop().root, x = [...r.querySelectorAll('.wy-mode button')].find(e => /try/i.test(e.textContent)); if (x) x.click(); }); await p.waitForTimeout(400);
      const out = await p.evaluate(() => { const r = AwsajTK.live().pop().root, R = r.getBoundingClientRect(); return [...r.querySelectorAll('button,input')].filter(e => { const g = e.getBoundingClientRect(); return g.width && getComputedStyle(e).visibility !== 'hidden' && (g.bottom > R.bottom + 2 || g.right > R.right + 2); }).map(e => e.className || e.textContent); });
      ok(!out.length, T + 'Try it keeps its buttons in sight: ' + out.slice(0, 3));
      // back to the slide: the slide has its room again, the tool stays in its tab
      await p.evaluate(() => { const x = document.querySelector('#apTwLine .tw-x'); if (x) x.click(); }); await p.waitForTimeout(400); s = await look();
      ok(!s.wide && !s.L, T + 'Back to the slide gives the slide its room'); ok(s.root && s.root.w > 100, T + 'the tool is still open beside it');
      const sl = await p.evaluate(() => { const r = document.querySelector('#stage').getBoundingClientRect(); return r.width * r.height; }); ok(sl > w * h * .15, T + 'the slide is in sight again');
      ok(!er.length, T + 'no page error ' + er[0]); await c.close();
    }
  }));
  await b.close(); console.log(`tool_window_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
