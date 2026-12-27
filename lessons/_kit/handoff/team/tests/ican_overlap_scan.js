// The "I can" line on Learn slides must keep its own space (Tim, 6 Dec: on PK4 "Explore length" the green I CAN chip and
// its text sat on top of the first vocab card). For each Learn slide that shows the I can line (stems.js), on the slides,
// any slide content (text, pictures, boxes) whose box crosses the I can chip or its text is a hit; content in the fill
// area that starts above the I can line's bottom is a hit too. Each lesson is opened twice: on the slides, and in the
// PDF view and then back to the slides (Tim's case: the room was measured while the slides were hidden, for a 20 px bar).
//   node ican_overlap_scan.js PORT [--every=N] [--jobs=3] [--widths=1366,1024] [--layouts=aplus,classic]
//        [--intervention=N] [--only=regex] [--out=file.jsonl] [--starts=slides,sheet]
//   --every=N: every Nth lesson of each grade PK4 to G5 (1 = all); --intervention=N: also every Nth lesson of each
//   intervention strand, opened as the pathway opens it (#slides&pw=strand). Defaults: --every=1 --intervention=3.
// Counts: "overlaps" = content crossing the I can chip or its text (must be 0); "in band" = slide content (inside the
// fill area) whose top is above the I can line's bottom, i.e. content that does not start below the line (must be 0).
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const args = process.argv.slice(2), PORT = +args[0], opt = k => (args.find(a => a.startsWith(`--${k}=`)) || '').split('=').slice(1).join('=');
const EVERY = +(opt('every') || 1), JOBS = +(opt('jobs') || 3), OUT = opt('out'), ONLY = opt('only'), IV = +(opt('intervention') || 3);
const WIDTHS = (opt('widths') || '1366,1024').split(',').map(Number), LAYOUTS = (opt('layouts') || 'aplus').split(','),
  STARTS = (opt('starts') || 'slides,sheet').split(',');
const ROOT = path.resolve(__dirname, '../../../../..'), L = path.join(ROOT, 'lessons');
const lessons = [];
['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5'].forEach(g => fs.readdirSync(L).filter(s => s.startsWith(g + '-') && fs.existsSync(path.join(L, s, 'index.html')) && (!ONLY || new RegExp(ONLY).test(s))).sort()
  .forEach((s, i) => { if (!(i % EVERY)) lessons.push({ g, slug: s, hash: '' }); }));
if (IV) { const by = {}; JSON.parse(fs.readFileSync(path.join(L, 'index.json'))).lessons.forEach(l => { by[l.id] = l; });
  JSON.parse(fs.readFileSync(path.join(L, 'intervention/pathways.json'))).strands.forEach(st => {
    const ids = [...new Set([].concat(...st.rungs.map(r => [].concat(...r.steps.map(x => x.lessons || [])))))].filter(id => by[id]);
    ids.forEach((id, i) => { if (!(i % IV)) lessons.push({ g: 'int-' + st.id, slug: by[id].path.replace(/^lessons\/|\/$/g, ''), hash: '#slides&pw=' + st.id }); }); }); }
const jobs = [];
lessons.forEach(l => LAYOUTS.forEach(layout => WIDTHS.forEach(w => STARTS.forEach(start => jobs.push(Object.assign({ layout, w, start }, l))))));
// in the page: the I can chip and text boxes, and every content box of the slide that crosses them
const CHECK = () => {
  const sec = document.querySelector('#stage section.on'), ic = document.querySelector('#stemLayer .st-ican');
  if (!sec || !ic || ic.closest('[hidden]') || !ic.getBoundingClientRect().height) return null;
  const marks = [...ic.children].map(e => { const r = e.getBoundingClientRect(); if (e.tagName === 'SPAN') { const g = document.createRange(); g.selectNodeContents(e); const q = [...g.getClientRects()];
    if (q.length) return { l: Math.min(...q.map(x => x.left)), t: Math.min(...q.map(x => x.top)), r: Math.max(...q.map(x => x.right)), b: Math.max(...q.map(x => x.bottom)) }; } return { l: r.left, t: r.top, r: r.right, b: r.bottom }; });
  const icb = Math.max(...marks.map(m => m.b));
  const hits = [], fa = sec.querySelector(':scope > .fillarea');
  let band = 0;
  const add = (r, what) => { if (r.width < 1 || r.height < 1) return;
    if (fa && r.top < icb - 1) band++;
    const m = marks.find(m => r.left < m.r - 1 && r.right > m.l + 1 && r.top < m.b - 1 && r.bottom > m.t + 1);
    if (m) hits.push({ what, over: +(Math.min(r.bottom, m.b) - Math.max(r.top, m.t)).toFixed(1) }); };
  const scope = fa || sec;
  const tw = document.createTreeWalker(scope, NodeFilter.SHOW_TEXT);
  for (let n = tw.nextNode(); n; n = tw.nextNode()) { if (!n.nodeValue.trim() || n.parentElement.closest('svg, style, script, .bar')) continue;
    const g = document.createRange(); g.selectNodeContents(n); [...g.getClientRects()].forEach(r => add(r, 'text: ' + n.nodeValue.trim().slice(0, 30))); }
  scope.querySelectorAll('img, svg, .sbox, .jbox, .vocab, .vw, .frame, table').forEach(e => { if (e.tagName === 'svg' && e.parentElement.closest('svg')) return; if (e.closest('.bar')) return;
    const cs = getComputedStyle(e); if (cs.visibility === 'hidden' || cs.display === 'none') return; add(e.getBoundingClientRect(), e.tagName.toLowerCase() + '.' + (e.getAttribute('class') || '')); });
  return { hits: hits.slice(0, 4), n: hits.length, band, icb: Math.round(icb) };
};
(async () => {
  const b = await chromium.launch(); const rows = []; let slides = 0, errs = 0, ivSlides = 0, ivHits = 0, bandN = 0;
  const work = async () => {
    while (jobs.length) { const j = jobs.shift();
      const ctx = await b.newContext({ viewport: { width: j.w, height: 768 } }), p = await ctx.newPage();
      try {
        // start "sheet": the lesson opens in the PDF view (as a teacher's last view is remembered) and then goes to the slides
        const hash = j.start === 'sheet' ? (j.hash ? j.hash.replace('#slides', '#sheet') : '#sheet') : j.hash;
        await p.goto(`http://127.0.0.1:${PORT}/lessons/${j.slug}/index.html?bar=simple&stems=1&layout=${j.layout}${hash}`);
        await p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav && window.AwsajStems, null, { timeout: 20000 }); await p.waitForTimeout(900);
        if (j.start === 'sheet') { await p.evaluate(() => window.AwsajPlayer.nav.mode() === 'sheet' || window.AwsajPlayer.setMode('sheet')); await p.waitForTimeout(400); await p.evaluate(() => window.AwsajPlayer.setMode('slides')); await p.waitForTimeout(500); }
        const idx = await p.evaluate(() => window.AwsajPlayer.slides.map((s, i) => s.dataset.sec === 'Learn' ? i : -1).filter(i => i >= 0));
        for (const i of idx) {
          await p.evaluate(i => window.AwsajPlayer.nav.go(i), i); await p.waitForTimeout(700);
          const r = await p.evaluate(CHECK); if (!r) continue; slides++; if (j.hash) ivSlides++;
          if (r.band) bandN++;
          if (r.n || r.band) { rows.push(Object.assign({ slide: i + 1 }, j, r)); if (j.hash && r.n) ivHits++; }
        }
      } catch (e) { errs++; rows.push(Object.assign({ err: String(e).slice(0, 80) }, j)); }
      await ctx.close();
    }
  };
  await Promise.all(Array.from({ length: JOBS }, work));
  await b.close();
  const hits = rows.filter(r => !r.err && r.n), by = {};
  hits.forEach(r => { const k = `${r.g} ${r.layout} ${r.w} start=${r.start}`; by[k] = (by[k] || 0) + 1; });
  console.log(`ican_overlap_scan: ${slides} Learn slides with the I can line; overlaps ${hits.length}; content in the I can band ${bandN}; load errors ${errs}`);
  Object.entries(by).sort().forEach(([k, v]) => console.log(`  ${k}: ${v}`));
  if (IV) console.log(`  intervention (#slides&pw=): ${ivSlides} slides, ${ivHits} overlaps`);
  if (OUT) fs.writeFileSync(OUT, rows.map(r => JSON.stringify(r)).join('\n') + '\n');
  process.exit(hits.length || bandN || errs ? 1 : 0);
})();
