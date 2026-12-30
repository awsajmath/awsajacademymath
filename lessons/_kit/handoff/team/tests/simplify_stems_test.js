// Stems on the slide (Tim, 4 Dec, Simplify item 9; lessons/player/stems.js): "I can" under the title (the lesson's own
// line), a "Say it" strip at the bottom (the general stem + this problem's ELL frame), the problem still large and
// centered in the rest of the slide, nothing overlapping, two switches in More ("I can", "Say it"; Say it defaults on with the ELL group), remembered, pinnable; grid slides untouched.
//   node lessons/_kit/handoff/team/tests/simplify_stems_test.js PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const argv = process.argv.slice(2), si = argv.indexOf('--shots'), SHOTS = si >= 0 ? argv.splice(si, 2)[1] : '';
const PORT = +(argv[0] || 8977);
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
// [slug, slide (1-based), text from its Class echo script (blanks hidden) or '' ]
const CASES = [['pk-compare-mass', 9, 'goes down.'], ['g3-add-and-subtract-1s-10s-100s-and-1000s', 11, 'I add 2 hundreds.'],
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
      // Students say (Tim, 11 Dec): the strip shows only when the problem has an ELL sentence; no general stem. Its room is
      // kept only while it shows (Ana, 11 Dec): a slide whose sentence waits for the answer keeps its full height until then
      ok(g.layer && g.ican && (g.say || !n), `${tag} s${s}: I can and Students say shown`);
      ok(g.icanT === g.titleIcan && g.icanT.length > 3, `${tag} s${s}: the lesson's objective as I can (${g.icanT})`);
      ok(!/I know\s*because\s*\./.test(g.sayT.replace(/\s+/g, " ")), `${tag} s${s}: no general stem (${g.sayT})`);
      ok(!g.bar || g.ican.y >= g.bar.y + g.bar.h - 1, `${tag} s${s}: I can under the title bar`);
      ok((!g.say || g.say.y + g.say.h <= 900) && g.ican.y >= 0, `${tag} s${s}: inside the slide`);
      ok(g.area.y >= g.ican.y + g.ican.h - 1 && g.area.y + g.area.h <= (g.say ? g.say.y : 900 - 14) + 1, `${tag} s${s}: the fill area leaves their room ${JSON.stringify([g.area, g.ican, g.say])}`);
      if (g.ink) {
        ok(!(g.say && meets(g.ink, g.say)) && !meets(g.ink, g.ican), `${tag} s${s}: the problem does not touch the stems`);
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
      ok(!wo.ican && !wo.say, `${tag}: ?stems=0 hides them`);
      if (w.ink && wo.ink) ok(w.ink.w * w.ink.h >= 0.6 * wo.ink.w * wo.ink.h, `${tag}: the problem keeps most of its size (${Math.round(100 * w.ink.w * w.ink.h / (wo.ink.w * wo.ink.h))}%)`);
      // two switches in More: "I can" line and "Say it" strip, each on its own, remembered over a reload
      const st = () => p.evaluate(() => ({ ican: !!document.querySelector('#stemLayer:not([hidden]) .st-ican'), say: !!document.querySelector('#stemLayer:not([hidden]) .st-say') }));
      await p.click('#sbMoreBtn');
      ok(await p.$('#sbMore [data-sb=ican]') && await p.$('#sbMore [data-sb=sayit]') && !(await p.$('#sbMore [data-sb=stems]')), `${tag}: More has "I can" and "Say it" switches`);
      await p.click('#sbMore [data-sb=ican]'); await p.waitForTimeout(500);
      let s1 = await st(); ok(s1.ican && !s1.say, `${tag}: I can on, Say it off ${JSON.stringify(s1)}`);
      const g1 = await p.evaluate(eval(GEO));
      { const end = q => q.area ? Math.round(q.area.y + q.area.h) : 0;      // as far down as on the slide with no stems at all
        ok(end(g1) && end(g1) >= end(wo) - 14, `${tag}: Say it off -> the problem takes the bottom back (${end(g1)}, no stems ${end(wo)})`); }
      await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}&bar=simple#slide=${n}`); await p.waitForTimeout(2600);
      s1 = await st(); ok(s1.ican && !s1.say, `${tag}: remembered after a reload`);
      await p.click('#sbMoreBtn');
      ok(await p.$eval('#sbMore [data-sb=ican]', e => e.classList.contains('on')) && !(await p.$eval('#sbMore [data-sb=sayit]', e => e.classList.contains('on'))), `${tag}: the items show their state`);
      if (SHOTS && lay === 'aplus') await p.screenshot({ path: `${SHOTS}/09-stems-${slug.slice(0, 2)}-more-two-switches.png` });
      await p.click('#sbMore [data-sb=sayit]'); await p.waitForTimeout(500);
      s1 = await st(); ok(s1.ican && s1.say, `${tag}: Say it on too ${JSON.stringify(s1)}`);
      await p.click('#sbMoreBtn'); await p.click('#sbMore [data-sb=ican]'); await p.waitForTimeout(500);
      s1 = await st(); ok(!s1.ican && s1.say, `${tag}: I can off, Say it on ${JSON.stringify(s1)}`);
      const g2 = await p.evaluate(eval(GEO));
      ok(g2.area && g2.bar && g2.area.y <= g2.bar.y + g2.bar.h + 20, `${tag}: I can off -> the problem takes the top back`);
      // pin both onto the toolbar
      await p.click('#sbMoreBtn'); await p.click('#sbMore [data-pin=ican]'); await p.click('#sbMore [data-pin=sayit]'); await p.keyboard.press('Escape');
      const at = lay === 'aplus' ? '#apPen' : '#sbar';      // A+: pinned buttons stand on the pen rail (Tim, 22 Dec)
      await p.waitForTimeout(300); ok(await p.$(`${at} [data-sb=ican]`) && await p.$(`${at} [data-sb=sayit]`), `${tag}: both can be pinned to the toolbar`);
      await p.click(`${at} [data-sb=ican]`); await p.waitForTimeout(400);
      ok((await st()).ican, `${tag}: the pinned I can button works`);
      await p.click('#sbMoreBtn'); await p.click('#sbReset'); await p.keyboard.press('Escape');
      // Class echo (Tim, 11 Dec) starts ON for every class, whatever the groups, until the teacher sets it
      for (const [groups, want] of [[['ell', 'tier23'], true], [['tier23'], true], [[], true]]) {
        await p.evaluate(g => localStorage.setItem('awsaj_class', JSON.stringify({ grade: 'G3', groups: g })), groups);
        await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}&bar=simple&stems=auto&g=${groups.join('-') || 'none'}#slide=${n}`); await p.waitForTimeout(2600);   // a new URL each time: a full load
        const s3 = await st(); ok(s3.ican && s3.say === want, `${tag}: groups ${groups.join(',') || 'none'} -> I can on, Say it ${want ? 'on' : 'off'} ${JSON.stringify(s3)}`);
      }
      await p.click('#sbMoreBtn'); await p.click('#sbMore [data-sb=sayit]'); await p.waitForTimeout(400);       // the teacher sets it: off
      await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}&bar=simple&again=1#slide=${n}`); await p.waitForTimeout(2600);
      ok(!(await st()).say, `${tag}: the teacher's choice (off) wins after that`);
      await p.evaluate(() => localStorage.removeItem('awsaj_class'));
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
