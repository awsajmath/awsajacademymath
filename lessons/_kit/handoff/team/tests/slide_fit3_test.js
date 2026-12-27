// Slide fit part 3 (Tim, 5 Dec, night; handoff/slide-fit-3/STATUS.md): on a fixed set of lessons, every slide at 1366 x 768
// and 1920 x 1080 ("I can" on), measured with slide_fit3_audit.js MEASURE:
// - nothing overlaps (title bar, "I can" line, badges, Steps / Regenerate buttons, prompt, picture, answer box), nothing
//   past the slide or its box, every Steps / Regenerate button inside its own problem box;
// - the picture rule on named slides: the picture fills the height beside the words or the full width under them;
// - warm-up: a picture problem that needs the width takes the full row (and is bigger for it);
// - PK4 to G2 guide: the Concrete/visual section shows only its Concrete and Visual lines; the rest is in More help.
//   node lessons/_kit/handoff/team/tests/slide_fit3_test.js PORT
// Serve the repo root first: python3 -m http.server PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const { MEASURE } = require('./slide_fit3_audit.js');
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8977);
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
// lessons measured on every slide (one per grade band, and the ones Tim named)
const LESSONS = ['g3-represent-numbers-to-1000', 'g3-represent-numbers-to-10000', 'pk-compare-length', 'k-build-and-draw-shapes',
  'g1-10-more-10-less', 'g2-flexible-partitioning-of-numbers-to-1000', 'g4-reflection-in-horizontal-and-vertical-lines', 'g5-percentages-missing-values',
  // You Do answer lists: fractions and drawings in a row (words were one stacked line per run), a long no-wrap True/False row
  'g5-add-and-subtract-simple-fractions', 'g4-follow-a-given-rule-to-extend-a-number-pattern'];
// named slides: the picture at least this share of the height (beside the words) or of the width (under them); on main
// (5 Dec) Count the candies was 0.68 of the height under the words, the bags 0.83 of the width; the dice slide meets the rule
// the bags: 0.655 since its Class echo strip shows from the start (11 Dec, a sentence with a blank); the bags sit beside
// the words, words at full size (Ana, 11 Dec)
const RULE = [['g3-represent-numbers-to-1000', 7, 0.76], ['g1-four-operations-with-mass', 9, 0.655], ['pk-compare-length', 7, 0.85]];

async function open(b, slug, w, h) {
  const ctx = await b.newContext({ viewport: { width: w, height: h } }); const p = await ctx.newPage(); await p.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } }); const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?stems=auto`);
  await p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav && window.AwsajPlayer.slides, null, { timeout: 30000 });
  await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 20000 }).catch(() => { });
  await wait(700);
  return { ctx, p, errs };
}
async function measure(p, i) {
  await p.evaluate(i => window.AwsajPlayer.show(i), i); await wait(250);
  let m = await p.evaluate(MEASURE, 0.85);
  if (m.hits.length) { await wait(700); m = await p.evaluate(MEASURE, 0.85); }
  return m;
}

(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[1366, 768], [1920, 1080]]) for (const slug of LESSONS) {
    const { ctx, p, errs } = await open(b, slug, w, h);
    const n = await p.evaluate(() => window.AwsajPlayer.slides.length);
    const bad = { overlap: [], 'past box': [], 'past slide': [], 'button outside': [] };
    for (let i = 0; i < n; i++) {
      const m = await measure(p, i); if (m.sec === 'Title') continue;
      m.hits.filter(x => bad[x.check]).forEach(x => bad[x.check].push(`slide ${i + 1} ${x.where}: ${x.a}${x.b ? ' / ' + x.b : ''}`));
    }
    Object.keys(bad).forEach(k => ok(!bad[k].length, `${slug} ${w}: ${k} (${bad[k].length}) ${bad[k].slice(0, 3).join('; ')}`));
    ok(!errs.length, `${slug} ${w}: no page errors (${errs.slice(0, 2).join(' | ')})`);
    await ctx.close();
  }
  // the picture rule on named slides
  for (const [slug, s, k] of RULE) for (const [w, h] of [[1366, 768], [1920, 1080]]) {
    const { ctx, p } = await open(b, slug, w, h);
    const m = await measure(p, s - 1), r = m.rules.find(x => x.where === 'slide');
    ok(r && Math.max(r.fh, r.fw) >= k - 0.005, `${slug} slide ${s} ${w}: the picture fills ${k} of the height beside the words or of the width under them (${JSON.stringify(r)})`);
    await ctx.close();
  }
  // warm-up: the shapes problem (box 3, a wide picture) takes the full row and is bigger there; since S2 (10 Dec) the
  // boxes have no right button column, so the picture in its own 2 x 2 box can already be bigger than the full row made
  // it (61,730 slide px², 10 Dec): then it keeps its box
  {
    const { ctx, p } = await open(b, 'g1-add-two-2-digit-numbers-across-a-10', 1366, 768);
    await p.evaluate(() => window.AwsajPlayer.show(1)); await wait(900);
    const r = await p.evaluate(() => { const g = document.querySelector('section.on .w4grid'), c = [...g.children];
      const st = document.getElementById('stage').getBoundingClientRect(), sec = document.querySelector('section.on').getBoundingClientRect();
      const k = st.width / 1600 || 1, sv = [...c[2].querySelectorAll('.wvis svg, .wvis img, .pvis svg, .pvis img')].find(e => !e.parentElement.closest('svg')), q = sv && sv.getBoundingClientRect();
      return { rows: g.classList.contains('fillrows'), full: c.map(x => x.classList.contains('fillrow')), inside: c.every(x => x.getBoundingClientRect().bottom <= sec.bottom + 1), area: q ? Math.round(q.width * q.height / k / k) : 0 }; });
    ok((r.rows && r.full[2]) || r.area >= 61000, `warm-up: the picture problem takes the full row, or is bigger in its own box (${JSON.stringify(r)})`);
    ok(r.inside, 'warm-up: every box stays on the slide');
    const m = await p.evaluate(MEASURE, 0.85);
    ok(!m.hits.some(x => x.check !== 'picture'), `warm-up full rows: nothing overlaps (${JSON.stringify(m.hits.filter(x => x.check !== 'picture')).slice(0, 200)})`);
    await ctx.close();
  }
  // PK4 to G2: the Concrete/visual section shows its Concrete and Visual lines only; the tools and Teacher words are in More help
  // (M5: the Guide panel has sections with "Always show" switches; Concrete/visual is on, in the Guide part, for PK4 to G2;
  // the old card and its "Full card" button are gone)
  for (const slug of ['pk-compare-amounts', 'g2-flexible-partitioning-of-numbers-to-1000']) {
    const { ctx, p } = await open(b, slug, 1366, 768);
    await p.evaluate(() => { if (window.AwsajPlayer.guide) window.AwsajPlayer.guide(true); window.AwsajPlayer.show(1); }); await wait(900);
    const a = await p.evaluate(() => { const vis = e => !!(e.offsetWidth || e.offsetHeight);
      const d = document.querySelector('#guide .g3up .g3sec-cv'); if (!d || !vis(d)) return null;
      const h5 = [...d.querySelectorAll('h5')].filter(vis).map(e => e.textContent.trim());
      const mh = document.querySelector('#guide .g3mh'), inMh = k => !!(mh && [...mh.querySelectorAll('.g3sec-' + k)].some(vis));
      return { h5, tools: [...d.querySelectorAll('.gtools, .gstool, .gtb')].filter(vis).length, say: /teacher words/i.test(d.innerText), mhTools: inMh('tools'), mhSay: inMh('say') }; });
    ok(a && a.h5.length >= 1 && a.h5.every(t => /^(Concrete|Visual)/i.test(t)) && a.tools === 0 && !a.say, `${slug}: the Concrete/visual section in the Guide shows only Concrete and Visual (${JSON.stringify(a)})`);
    ok(a && a.mhTools && a.mhSay, `${slug}: the rest (Tools, Teacher words) is in More help (${JSON.stringify(a)})`);
    await ctx.close();
  }
  await b.close();
  console.log(`slide_fit3: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
