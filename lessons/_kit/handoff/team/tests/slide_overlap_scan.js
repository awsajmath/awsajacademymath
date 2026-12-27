// Slide overlap scan (Tim, 6 Dec: on K "Number bonds to 10" the I CAN line sat on the first vocab card, the content
// pushed up into the green header bar, and on We Do the prompt overlapped the I CAN line and the header bar, with the
// number badge on the I CAN chip). Every slide but the Title (Warm-up, Check, Learn, I Do, We Do, You Do, Exit, Extra
// Practice), on the slides, "I can" and "Say it" on. Each of these keeps its own room; a hit is:
//   bar     content (text, pictures, boxes) crossing the header bar
//   ican    content crossing the I can chip or its text, or the I can line crossing the bar
//   badge   content crossing the number badge, or the badge crossing the I can line
//   say     content crossing the "Say it" strip
//   prompt  a problem's prompt text crossing a picture that is not part of it
//   out     text outside the slide, or outside its own problem box (warm-up / exit / check cells)
// Each lesson is opened on the slides, and (--starts=slides,sheet) also in the PDF view and then back to the slides.
//   node slide_overlap_scan.js PORT [--every=N] [--jobs=4] [--widths=1366,1024] [--starts=slides] [--intervention=N]
//        [--only=regex] [--secs=Learn,We Do] [--out=file.jsonl] [--wait=MS] [--stems=1|0] [--stemsjs=FILE (an older stems.js, for before counts)]
//   --every=N: every Nth lesson of each grade PK4 to G5 (1 = all); --intervention=N: also every Nth lesson of each
//   intervention strand, opened as the pathway opens it (#slides&pw=strand). Exit code 1 when any hit.
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const args = process.argv.slice(2), PORT = +args[0], opt = k => (args.find(a => a.startsWith(`--${k}=`)) || '').split('=').slice(1).join('=');
const EVERY = +(opt('every') || 1), JOBS = +(opt('jobs') || 4), OUT = opt('out'), ONLY = opt('only'), IV = +(opt('intervention') || 3);
const WIDTHS = (opt('widths') || '1366,1024').split(',').map(Number), STARTS = (opt('starts') || 'slides').split(',');
const STEMS = opt('stems') || '1', STEMSJS = opt('stemsjs'), SECS = opt('secs') ? opt('secs').split(',') : null, WAIT = +(opt('wait') || 350);
const ROOT = path.resolve(__dirname, '../../../../..'), L = path.join(ROOT, 'lessons');
const lessons = [];
['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5'].forEach(g => fs.readdirSync(L).filter(s => s.startsWith(g + '-') && fs.existsSync(path.join(L, s, 'index.html')) && (!ONLY || new RegExp(ONLY).test(s))).sort()
  .forEach((s, i) => { if (!(i % EVERY)) lessons.push({ g, slug: s, hash: '' }); }));
if (IV) { const by = {}; JSON.parse(fs.readFileSync(path.join(L, 'index.json'))).lessons.forEach(l => { by[l.id] = l; });
  JSON.parse(fs.readFileSync(path.join(L, 'intervention/pathways.json'))).strands.forEach(st => {
    const ids = [...new Set([].concat(...st.rungs.map(r => [].concat(...r.steps.map(x => x.lessons || [])))))].filter(id => by[id]);
    ids.forEach((id, i) => { const slug = by[id].path.replace(/^lessons\/|\/$/g, ''); if (!(i % IV) && (!ONLY || new RegExp(ONLY).test(slug))) lessons.push({ g: 'int-' + st.id, slug, hash: '#slides&pw=' + st.id }); }); }); }
const jobs = [];
lessons.forEach(l => WIDTHS.forEach(w => STARTS.forEach(start => jobs.push(Object.assign({ w, start }, l)))));

// in the page: the hits on the slide that is showing
const CHECK = () => {
  const sec = document.querySelector('#stage section.on'); if (!sec) return null;
  const stage = document.getElementById('stage'), k = stage.getBoundingClientRect().width / 1600 || 1, T = 2 * k;   // 2 slide px
  const R = r => ({ l: r.left, t: r.top, r: r.right, b: r.bottom });
  // a text line's box is the font's whole content area (Lexend: about 1.25 em, room over the capitals and under the
  // descenders); the letters are inside its middle: 15 % off the top and the bottom
  const RT = r => ({ l: r.left, t: r.top + r.height * 0.15, r: r.right, b: r.bottom - r.height * 0.15 });
  const cross = (a, b) => Math.min(a.r, b.r) - Math.max(a.l, b.l) > T && Math.min(a.b, b.b) - Math.max(a.t, b.t) > T;
  const shown = e => e && e.getClientRects().length && (!e.checkVisibility || e.checkVisibility({ opacityProperty: true, visibilityProperty: true }));
  const textRects = el => { const out = []; const g = document.createRange(); g.selectNodeContents(el); [...g.getClientRects()].forEach(r => { if (r.width > 1 && r.height > 1) out.push(RT(r)); }); return out; };
  const bar = sec.querySelector(':scope > .bar'), barR = bar && shown(bar) ? R(bar.getBoundingClientRect()) : null;
  const layer = document.getElementById('stemLayer'), lay = layer && !layer.hidden;
  const ic = lay && layer.querySelector('.st-ican'), icM = [];
  if (ic) [...ic.children].forEach(e => { if (e.tagName === 'SPAN') icM.push(...textRects(e)); else icM.push(R(e.getBoundingClientRect())); });
  const say = lay && layer.querySelector('.st-say'), sayR = say ? R(say.getBoundingClientRect()) : null;
  const badges = [...sec.querySelectorAll(':scope > .badge')].filter(shown).map(e => R(e.getBoundingClientRect()));
  const SKIP = '.bar, .badge, style, script, template, .pm, .psb, .rgb, .ps-layer, .enrbadge, svg *, .answer:not(.show), [hidden]';
  // content: every text line and every picture / box of the slide
  const items = [];
  const tw = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT);
  for (let n = tw.nextNode(); n; n = tw.nextNode()) { const pe = n.parentElement; if (!n.nodeValue.trim() || !pe || pe.closest(SKIP) || !shown(pe)) continue;
    const g = document.createRange(); g.selectNodeContents(n); [...g.getClientRects()].forEach(r => { if (r.width > 1 && r.height > 1) items.push({ k: 'text', r: RT(r), e: pe, s: n.nodeValue.trim().slice(0, 28) }); }); }
  sec.querySelectorAll('img, svg, canvas').forEach(e => { if ((e.tagName === 'svg' && e.parentElement.closest('svg')) || e.closest(SKIP) || !shown(e)) return; const r = e.getBoundingClientRect(); if (r.width > 2 && r.height > 2) items.push({ k: 'pic', r: R(r), e, s: e.tagName.toLowerCase() + '.' + (e.getAttribute('class') || '') }); });
  const hits = [], add = (kind, what) => { hits.push(kind + ': ' + what); };
  items.forEach(it => {
    if (barR && cross(it.r, barR)) add('bar', it.s);
    if (icM.some(m => cross(it.r, m))) add('ican', it.s);
    if (badges.some(b => cross(it.r, b))) add('badge', it.s);
    if (sayR && cross(it.r, sayR)) add('say', it.s);
  });
  if (barR && icM.some(m => cross(m, barR))) add('ican', 'the I can line on the bar');
  badges.forEach(b => { if (icM.some(m => cross(b, m))) add('badge', 'the badge on the I can line'); });
  // the prompt's words on a picture that is not inside the prompt
  const pics = items.filter(i => i.k === 'pic');
  items.filter(i => i.k === 'text' && i.e.closest('.prompt, .ctxt, .etxt, .wtxt, .atxt, .lead, .ptxt')).forEach(t => {
    const pr = t.e.closest('.prompt, .ctxt, .etxt, .wtxt, .atxt, .lead, .ptxt');
    pics.forEach(p => { if (!pr.contains(p.e) && !p.e.contains(t.e) && cross(t.r, p.r)) add('prompt', t.s + ' on ' + p.s); }); });
  // text outside the slide or outside its own problem box
  const S = R(sec.getBoundingClientRect());
  items.filter(i => i.k === 'text').forEach(t => {
    const O = 6 * k, out = (r, B) => r.l < B.l - O || r.r > B.r + O || r.t < B.t - O || r.b > B.b + O;     // 6 slide px
    if (out(t.r, S)) return add('out', t.s + ' past the slide');
    const cell = t.e.closest('.wcell, .ecell, .acell, .ccell'); if (cell && out(t.r, R(cell.getBoundingClientRect()))) add('out', t.s + ' past its box');
  });
  return { sec: sec.dataset.sec, title: ((bar && bar.textContent) || '').trim().slice(0, 30), hits: [...new Set(hits)] };
};
(async () => {
  const b = await chromium.launch(); const rows = []; let slides = 0, errs = 0; const byKind = {}, bySec = {}, byG = {};
  const work = async () => {
    while (jobs.length) { const j = jobs.shift();
      const ctx = await b.newContext({ viewport: { width: j.w, height: 768 } }), p = await ctx.newPage();
      if (STEMSJS) await p.route(/\/player\/stems\.js(\?.*)?$/, r => r.fulfill({ path: STEMSJS, contentType: 'application/javascript' }));
      try {
        const hash = j.start === 'sheet' ? (j.hash ? j.hash.replace('#slides', '#sheet') : '#sheet') : j.hash;
        await p.goto(`http://127.0.0.1:${PORT}/lessons/${j.slug}/index.html?bar=simple&stems=${STEMS}&layout=aplus${hash}`);
        await p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav && window.AwsajStems, null, { timeout: 20000 }); await p.waitForTimeout(900);
        if (j.start === 'sheet') { await p.evaluate(() => window.AwsajPlayer.nav.mode() === 'sheet' || window.AwsajPlayer.setMode('sheet')); await p.waitForTimeout(400); await p.evaluate(() => window.AwsajPlayer.setMode('slides')); await p.waitForTimeout(500); }
        const idx = await p.evaluate(S => window.AwsajPlayer.slides.map((s, i) => s.dataset.sec !== 'Title' && (!S || S.includes(s.dataset.sec)) ? i : -1).filter(i => i >= 0), SECS);
        for (const i of idx) {
          // the first slide after the page opens waits longer: the fill runs again once the fonts are in (a moment)
          await p.evaluate(i => window.AwsajPlayer.nav.go(i), i); await p.waitForTimeout(i === idx[0] ? Math.max(WAIT, 2000) : WAIT);
          const r = await p.evaluate(CHECK); if (!r) continue; slides++;
          if (r.hits.length) { rows.push(Object.assign({ slide: i + 1 }, j, r));
            const kinds = new Set(r.hits.map(h => h.split(':')[0])); kinds.forEach(x => { byKind[x] = (byKind[x] || 0) + 1; });
            bySec[r.sec] = (bySec[r.sec] || 0) + 1; byG[j.g + ' ' + j.w] = (byG[j.g + ' ' + j.w] || 0) + 1; }
        }
      } catch (e) { errs++; rows.push(Object.assign({ err: String(e).slice(0, 80) }, j)); }
      await ctx.close();
    }
  };
  await Promise.all(Array.from({ length: JOBS }, work));
  await b.close();
  const hits = rows.filter(r => !r.err);
  console.log(`slide_overlap_scan: ${slides} slides; slides with a hit ${hits.length}; load errors ${errs}`);
  console.log('  by kind (slides): ' + JSON.stringify(byKind));
  console.log('  by slide type: ' + JSON.stringify(bySec));
  Object.entries(byG).sort().forEach(([k, v]) => console.log(`  ${k}: ${v}`));
  if (OUT) fs.writeFileSync(OUT, rows.map(r => JSON.stringify(r)).join('\n') + '\n');
  process.exit(hits.length || errs ? 1 : 0);
})();
