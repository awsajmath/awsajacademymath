// Stems on the slide (Tim, 4 Dec, Simplify item 9; lessons/player/stems.js): "I can" under the title (the lesson's own
// line), a "Say it" strip at the bottom (the general stem + this problem's ELL frame), the problem still large and
// centered in the rest of the slide, nothing overlapping, More > Stems hides / shows it (remembered), grid slides untouched.
//   node lessons/_kit/handoff/team/tests/simplify_stems_test.js PORT
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv[2] || 8977);
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
// [slug, slide (1-based), its ELL frame or '' ]
const CASES = [['pk-compare-mass', 9, 'is lighter than the'], ['g3-add-and-subtract-1s-10s-100s-and-1000s', 11, 'The tens digit goes up by'],
  ['g1-add-across-a-10', 0, null], ['g5-multiply-fractions-by-fractions', 0, null], ['k-part-whole-model', 0, null]];
const GEO = `() => {
  const st = document.querySelector('#stage').getBoundingClientRect(), k = st.width / 1600;
  const r = el => { if (!el) return null; const b = el.getBoundingClientRect(); return { x: (b.left - st.left) / k, y: (b.top - st.top) / k, w: b.width / k, h: b.height / k }; };
  const sec = document.querySelector('#stage section.on'), area = sec && sec.querySelector(':scope > .fillarea'), inn = area && area.querySelector('.fillin');
  // the problem's ink: text and pictures inside the fill area
  let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  if (inn) { const add = b => { if (!b.width || !b.height) return; x0 = Math.min(x0, b.left); y0 = Math.min(y0, b.top); x1 = Math.max(x1, b.right); y1 = Math.max(y1, b.bottom); };
    const tw = document.createTreeWalker(inn, NodeFilter.SHOW_TEXT); for (let n = tw.nextNode(); n; n = tw.nextNode()) { if (!n.nodeValue.trim()) continue; const g = document.createRange(); g.selectNodeContents(n); [...g.getClientRects()].forEach(add); }
    inn.querySelectorAll('img, svg, canvas, .sbox').forEach(e => add(e.getBoundingClientRect())); }
  const ink = x1 > x0 ? { x: (x0 - st.left) / k, y: (y0 - st.top) / k, w: (x1 - x0) / k, h: (y1 - y0) / k } : null;
  const lay = document.querySelector('#stemLayer');
  return { list: !!(sec && sec.classList.contains('filllist')), sec: sec && sec.dataset.sec, grid: !!(sec && sec.querySelector('.wcell, .acell, .ccell, .ecell')), area: r(area), ink, layer: lay && !lay.hidden,
    ican: r(document.querySelector('#stemLayer .st-ican')), say: r(document.querySelector('#stemLayer .st-say')),
    icanT: (document.querySelector('#stemLayer .st-ican span') || {}).textContent || '', qT: (inn && inn.textContent) || '', sayT: (document.querySelector('#stemLayer .st-say') || {}).textContent || '',
    titleIcan: (() => { const m = String(window.LESSON.studentIntro || '').trim().split(/(?<=[.!?])\\s/)[0].match(/^\\W*in this lesson,? we (?:will|are going to) (.+?)[.!]?\\W*$/i);
      return m ? m[1].trim() : ((document.querySelector('#stage section[data-sec=Title] .ican') || {}).textContent || '').replace(/^\\s*I can\\s*/i, '').trim(); })(),
    bar: r(sec && sec.querySelector(':scope > .bar')) };
}`;
const meets = (a, b) => a && b && a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;

(async () => {
  const b = await chromium.launch();
  for (const [slug, n, ell] of CASES) for (const lay of ['aplus', 'classic']) {
    const tag = `${slug} ${lay}`;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    const go = async (stems, slide) => { await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}&bar=simple&stems=${stems}` + (slide ? `#slide=${slide}` : '')); await p.waitForTimeout(2600); };
    // every slide that is not the title: stems where the slide has one problem area, none on grid slides
    await go(1, n || 2);
    const total = await p.evaluate(() => window.AwsajPlayer.slides.length);
    const seen = n ? [n] : [...Array(total).keys()].slice(1).map(i => i + 1);
    let checked = 0;
    for (const s of seen) {
      if (!n) { await p.evaluate(i => window.AwsajPlayer.show(i - 1), s); await p.waitForTimeout(250); }
      const g = await p.evaluate(eval(GEO)); if (g.sec === 'Title') continue;
      if (g.grid) { ok(!g.layer, `${tag} s${s}: no stems on a grid slide`); continue; }
      if (!g.area) continue;
      checked++;
      ok(g.layer && g.ican && g.say, `${tag} s${s}: I can and Say it shown`);
      ok(g.icanT === g.titleIcan && g.icanT.length > 3, `${tag} s${s}: the lesson's objective as I can (${g.icanT})`);
      ok(/I know\s*because\s*\./.test(g.sayT.replace(/\s+/g, ' ')), `${tag} s${s}: general stem (${g.sayT})`);
      ok(!g.bar || g.ican.y >= g.bar.y + g.bar.h - 1, `${tag} s${s}: I can under the title bar`);
      ok(g.say.y + g.say.h <= 900 && g.ican.y >= 0, `${tag} s${s}: inside the slide`);
      ok(g.area.y >= g.ican.y + g.ican.h - 1 && g.area.y + g.area.h <= g.say.y + 1, `${tag} s${s}: the fill area leaves their room ${JSON.stringify([g.area, g.ican, g.say])}`);
      if (g.ink) {
        ok(!meets(g.ink, g.say) && !meets(g.ink, g.ican), `${tag} s${s}: the problem does not touch the stems`);
        const cx = g.ink.x + g.ink.w / 2, ax = g.area.x + g.area.w / 2;
        ok(g.list || Math.abs(cx - ax) < g.area.w * 0.12, `${tag} s${s}: the problem is centered (${Math.round(cx)} vs ${Math.round(ax)})`);
        ok(g.ink.w >= g.area.w * 0.5 || g.ink.h >= g.area.h * 0.5, `${tag} s${s}: the problem fills the area (${Math.round(g.ink.w)}x${Math.round(g.ink.h)} of ${Math.round(g.area.w)}x${Math.round(g.area.h)})`);
      }
      { const W = t => new Set(t.toLowerCase().match(/[a-z]+/g) || []), ic = W(g.icanT), q = W(g.qT);
        const bad = [['heavier', 'lighter'], ['more', 'fewer'], ['longer', 'shorter'], ['taller', 'shorter']].some(([a, b2]) => (ic.has(a) && !ic.has(b2) && q.has(b2) && !q.has(a)) || (ic.has(b2) && !ic.has(a) && q.has(a) && !q.has(b2)));
        ok(!bad, `${tag} s${s}: I can does not contradict the question (${g.icanT} / ${g.qT.slice(0, 60)})`); }
      if (ell) ok(g.sayT.includes(ell), `${tag} s${s}: this problem's ELL frame (${g.sayT})`);
      if (!n && checked >= 8) break;
    }
    ok(checked > 0, `${tag}: at least one slide with stems (${checked})`);
    // the same slide without stems: the problem is not much smaller with them
    if (n) {
      const w = await p.evaluate(eval(GEO));
      await go(0, n); const wo = await p.evaluate(eval(GEO));
      ok(!wo.layer, `${tag}: ?stems=0 hides them`);
      if (w.ink && wo.ink) ok(w.ink.w * w.ink.h >= 0.6 * wo.ink.w * wo.ink.h, `${tag}: the problem keeps most of its size (${Math.round(100 * w.ink.w * w.ink.h / (wo.ink.w * wo.ink.h))}%)`);
      // More > Stems turns them on, remembered over a reload, and off again
      await p.click('#sbMoreBtn'); await p.click('#sbMore [data-sb=stems]'); await p.waitForTimeout(500);
      ok(await p.evaluate(() => !document.querySelector('#stemLayer').hidden), `${tag}: More > Stems shows them`);
      await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}&bar=simple#slide=${n}`); await p.waitForTimeout(2600);
      ok(await p.evaluate(() => !document.querySelector('#stemLayer').hidden), `${tag}: remembered after a reload`);
      await p.click('#sbMoreBtn'); ok(await p.$eval('#sbMore [data-sb=stems]', e => e.classList.contains('on')), `${tag}: the Stems item shows it is on`);
      await p.click('#sbMore [data-sb=stems]'); await p.waitForTimeout(500);
      ok(await p.evaluate(() => document.querySelector('#stemLayer').hidden), `${tag}: More > Stems hides them`);
      // the pen still draws through the layer
      await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}&bar=simple&stems=1#slide=${n}`); await p.waitForTimeout(2600);
      ok(await p.$eval('#stemLayer', e => getComputedStyle(e).pointerEvents === 'none'), `${tag}: taps go through the stems`);
    }
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 2).join(' | ')})`);
    await ctx.close();
    console.log(`${tag}: ${passes} pass, ${fails} fail so far`);
  }
  await b.close();
  console.log(`simplify_stems: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
