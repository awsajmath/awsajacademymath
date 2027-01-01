// Lesson part bar (Tim, 4 Dec, Simplify item 6, option B; lessons/player/partbar.js): in the top bar a LESSON track
// (Warm-up, I Do, We Do, You Do, Exit; Check folded into Warm-up, Learn into I Do), one dot per slide (done filled, current
// ringed, "slide k of n"), pill Assessment (Today only; Homework is a part) from lessons/papers/<slug>/parts.json
// ("coming" without a deck); it replaces Contents; the slide keeps its size; nothing cut off at 1366 px.
//   node lessons/_kit/handoff/team/tests/simplify_partbar_test.js PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
// a lesson's one data file (lessons/bundles/<slug>.z: "AWZ1", length, deflated JSON; databundles.js), changed by fn
const editBundle = async (r, fn) => {
  const zl = require('zlib'), res = await r.fetch(); if (!res.ok()) return r.fulfill({ response: res });
  const b = await res.body(), z = b.slice(0, 4).toString() === 'AWZ1';
  const j = JSON.parse((z ? zl.inflateRawSync(b.slice(8)) : b).toString('utf8')); fn(j);
  const raw = Buffer.from(JSON.stringify(j), 'utf8'), n = Buffer.alloc(4); n.writeUInt32LE(raw.length);
  return r.fulfill({ status: 200, contentType: 'application/octet-stream', body: z ? Buffer.concat([Buffer.from('AWZ1'), n, zl.deflateRawSync(raw)]) : raw });
};
const PORT = +(process.argv[2] || 8977);
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const FOLD = { Check: 'Warm-up', 'Where we are': 'Warm-up', Learn: 'I Do' };
const manifest = (slug, today) => ({ format: 'awsaj-parts/1', lesson: slug, parts: [
  { key: 'warmup', name: 'Warm-up', slides: 11, levels: { core: `lessons/papers/${slug}/warmup-core.json` } },
  { key: 'homework', name: 'Homework', slides: 9, levels: { core: `lessons/papers/${slug}/homework-core.json` } }]
  .concat(today ? [{ key: 'assessment', name: 'Assessment', today: true, slides: 5, levels: { core: `lessons/papers/${slug}/assessment-core.json` } }] : []) });

(async () => {
  const b = await chromium.launch();
  for (const slug of ['pk-compare-mass', 'g3-add-and-subtract-1s-10s-100s-and-1000s', 'g5-multiply-fractions-by-fractions']) for (const lay of ['aplus', 'classic']) for (const mf of ['none', 'homework', 'today']) {
    const tag = `${slug} ${lay} ${mf}`;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    // the live site reads parts.json from the lesson's one file (databundles.js): without its parts, the read goes on to
    // the per-lesson path and the mock below
    await p.route('**/lessons/bundles/*.z', r => editBundle(r, j => { delete j['papers/parts']; }));
    await p.route('**/lessons/papers/*/parts.json', r => mf === 'none' ? r.fulfill({ status: 404, body: '' }) : r.fulfill({ contentType: 'application/json', body: JSON.stringify(manifest(slug, mf === 'today')) }));
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}&bar=simple`); await p.waitForTimeout(2800);
    const st = await p.evaluate(() => {
      const secs = window.AwsajPlayer.slides.map(s => ({ sec: s.dataset.sec, part: s.dataset.part, ms: s.dataset.ms || '', xp: /Extra Practice/i.test((s.querySelector('.bar') || {}).textContent || '') }));
      const parts = [...document.querySelectorAll('#partbar .pb-part')].map(x => ({ n: x.dataset.name, dots: x.querySelectorAll('.pb-dot').length }));
      const r = document.querySelector('#partbar').getBoundingClientRect(), hdr = document.querySelector(document.querySelector('#coachRow #partbar') ? '#coachRow' : document.documentElement.classList.contains('aplus') ? '#aphdr' : '#navbar').getBoundingClientRect();   // A+: the Coach layout's row under the top bar
      const kids = [...document.querySelectorAll('#partbar .pb-part, #partbar .pb-pill')].map(x => x.getBoundingClientRect());
      const toc = document.querySelector('#navToc'), ctab = [...document.querySelectorAll('#apTabs .ap-tab')].filter(t => /Contents/.test(t.textContent) && t.offsetParent);
      const print = document.querySelector('#coachRow #partbar') ? { left: innerWidth } : document.querySelector(document.documentElement.classList.contains('aplus') ? '#apHdrPrint' : '#navPrint').getBoundingClientRect();
      return { secs, parts, r: [r.left, r.right, r.top, r.bottom], hdr: [hdr.top, hdr.bottom], over: kids.some((a, i) => kids.some((c, j) => j > i && a.left < c.right - 1 && c.left < a.right - 1 && a.top < c.bottom && c.top < a.bottom)),
        tocShown: !!(toc && toc.offsetParent), ctab: ctab.length, printR: print.left,
        pills: [...document.querySelectorAll('#partbar .pb-pill')].map(x => ({ t: x.textContent.replace(/\s+/g, ' ').trim(), a: x.tagName === 'A', href: x.href || '' })),
        stageH: document.querySelector('#stage').getBoundingClientRect().height };
    });
    // the track: the 5 parts in order with one dot per slide (Check -> Warm-up, Learn -> I Do; no title), then Extra
    // Practice with a dot per Extra Practice slide when the lesson has them (Tim, 15 Dec)
    const want = {}; st.secs.forEach(s => { if (s.xp || s.ms) return; const k = FOLD[s.sec] || s.sec; if (['Warm-up', 'I Do', 'We Do', 'You Do', 'Exit'].includes(k)) want[k] = (want[k] || 0) + 1; });
    const nxp = st.secs.filter(s => s.xp).length; if (nxp) want['Extra Practice'] = nxp;
    // Advanced Practice (mastery.js): a dot for each type of problem (its chart) and one for its skill page
    const ms = st.secs.filter(s => s.ms).map(s => s.ms), nms = ms.filter((k, i) => k === 'chart' || (k === 'skill' && ms[i - 1] !== 'skill')).length; if (nms) want['Advanced Practice'] = nms;
    // Homework is the lesson's last part (Tim, 23 Dec), a dot for each of its sections (Facts, This year, Before)
    const nhw = new Set(st.secs.filter(s => s.sec === 'Homework').map(s => s.part)).size; if (nhw) want.Homework = nhw;
    ok(st.parts.map(x => x.n).join() === Object.keys(want).join() && Object.keys(want).join() === 'Warm-up,I Do,We Do,You Do,Exit' + (nxp ? ',Extra Practice' : '') + (nms ? ',Advanced Practice' : '') + ',Homework', `${tag}: parts ${st.parts.map(x => x.n)}`);
    ok(st.parts.every(x => x.dots === want[x.n]), `${tag}: one dot per slide ${JSON.stringify(st.parts)} vs ${JSON.stringify(want)}`);
    ok(st.r[0] >= 0 && st.r[1] <= st.printR + 1 && st.r[2] >= st.hdr[0] - 1 && st.r[3] <= st.hdr[1] + 1, `${tag}: inside the top bar (A+: the Coach row under it), before Print ${st.r}`);
    ok(!st.over, `${tag}: no part or pill overlaps another`);
    ok(!st.tocShown && st.ctab === 0, `${tag}: Contents is replaced (button ${st.tocShown}, tab ${st.ctab})`);
    // pills
    const names = st.pills.map(x => (x.t.match(/^(Homework|Practice|Assessment)/) || [])[1]);
    // no Practice deck: no grey "Practice coming" pill (Tim, 15 Dec: Extra Practice is a lesson part)
    ok(names.join() === (mf === 'today' ? 'Assessment' : ''), `${tag}: pills ${names}`);
    const pr = st.pills.find(x => /^Practice/.test(x.t));
    ok(!pr, `${tag}: no Practice coming pill`);
    if (mf === 'today') { const as = st.pills.find(x => /^Assessment/.test(x.t)) || { t: '' }; ok(/Today/.test(as.t) && /5 slides/.test(as.t), `${tag}: Assessment Today (${as.t})`); };
    ok(await p.$('#partbar .pb-paper') === null, `${tag}: no paper icons on the bar (Tim, 23 Dec: they are in Print)`);
    // dots follow the slide; a part name and a dot go there
    await p.locator('#partbar .pb-name', { hasText: /^We Do$/ }).click(); await p.waitForTimeout(400);       // by name: the label and "Yesterday's homework" come first
    const w = await p.evaluate(() => ({ cur: window.AwsajPlayer.nav.cur(), sec: window.AwsajPlayer.slides[window.AwsajPlayer.nav.cur()].dataset.sec,
      here: (document.querySelector('#partbar .pb-part.here .pb-name') || {}).textContent, badge: (document.querySelector('#partbar .pb-badge') || {}).textContent,
      ring: [...document.querySelectorAll('#partbar .pb-part.here .pb-dot')].findIndex(d => d.classList.contains('c')), filled: document.querySelectorAll('#partbar .pb-dot.f').length }));
    ok(w.sec === 'We Do' && w.here === 'We Do' && /^slide 1 of \d+$/.test(w.badge) && w.ring === 0, `${tag}: tap We Do -> its first slide, ringed, badge ${w.badge}`);
    ok(w.filled === want['Warm-up'] + want['I Do'], `${tag}: the earlier dots are filled (${w.filled})`);
    await p.click('#partbar .pb-part.here .pb-name'); await p.waitForTimeout(300);       // audit #38: the part you are in opens its slides as big numbers
    const pk = await p.evaluate(() => [...document.querySelectorAll('#pbPick button')].map(x => { const r = x.getBoundingClientRect(); return Math.min(r.width, r.height); }));
    ok(pk.length === want['We Do'] && pk.every(x => x >= 44), `${tag}: a tap on We Do again -> ${pk.length} numbers, ${Math.min(...pk)} px`);
    await p.keyboard.press('Escape'); ok(!(await p.$('#pbPick')), `${tag}: Escape closes the numbers`);
    await p.click('#partbar .pb-part.here .pb-name'); await p.click('#pbPick button:nth-child(2)'); await p.waitForTimeout(400);
    ok(await p.$eval('#partbar .pb-badge', e => e.textContent) === 'slide 2 of ' + want['We Do'], `${tag}: tap a number -> that slide, the numbers close`);
    await p.click('#sbar [data-sb=next]'); await p.waitForTimeout(300);
    ok(await p.evaluate(() => document.querySelectorAll('#partbar .pb-dot.c').length) === 1, `${tag}: Next moves the ring`);
    // the slide keeps its full size: same stage height as without the bar
    const p2 = await ctx.newPage(); await p2.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}&bar=full`); await p2.waitForTimeout(2500);
    const h0 = await p2.evaluate(() => document.querySelector('#stage').getBoundingClientRect().height); await p2.close();
    ok(Math.abs(st.stageH - h0) < 2, `${tag}: the slide keeps its size (${Math.round(st.stageH)} vs ${Math.round(h0)})`);
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 2).join(' | ')})`);
    await ctx.close();
    console.log(`${tag}: ${passes} pass, ${fails} fail so far`);
  }
  // the old layout (no simple bar): Contents stays, no part bar
  const p = await b.newPage(); await p.goto(`http://localhost:${PORT}/lessons/pk-compare-mass/index.html?layout=classic&bar=full`); await p.waitForTimeout(2000);
  ok(!(await p.$('#partbar')) && await p.$eval('#navToc', e => !!e.offsetParent), '?bar=full: Contents stays, no part bar');
  await b.close();
  console.log(`simplify_partbar: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
