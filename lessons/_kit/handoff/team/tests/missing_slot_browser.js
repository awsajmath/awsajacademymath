// M13 missing-slot browser scan (Tim, 10 Dec, option B): in a sequence with a missing number, the answer box sits on the
// SAME line as the last given number before it (and the first number after it), and nothing runs past its card.
// For every answer box whose neighbouring text is a sequence ("3, 6, 9, [box]", "35, [box], 45"):
//   sameLine: the box's vertical range holds the middle of the last digit before it (and of the first digit after it),
//   and the box sits next to that number (at most 1.3 x its digit height away: "sameLineButApart" counts the rest);
//   overflow: the box or its line past the card (slides: the problem box or slide; papers: the .pp-card) by more than 1 px.
// Targets (any mix):
//   --slides=slug,slug      lesson slides (lessons/<slug>/index.html?layout=aplus&bar=simple, 1366 x 768), every slide
//                           with such a box; --slides=K: every K lesson
//   --papers=file,file      printed papers (lessons/paper/?src=<file>&print=sheet.html); a file may be a glob-free folder
//                           ending in / (every .json in it) or a list file prefixed with @
//   --pslides=file,file     the paper player's question slides for these papers
//   node missing_slot_browser.js PORT [--slides=..] [--papers=..] [--pslides=..] [--out=hits.jsonl] [--jobs=4]
// Serve the repo root first: python3 -m http.server PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const args = process.argv.slice(2);
const PORT = +(args.find(a => /^\d+$/.test(a)) || 8977);
const opt = (k, d) => { const a = args.find(x => x.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const ROOT = path.resolve(__dirname, '../../../../..');
const JOBS = +opt('jobs', 4), OUT = opt('out', '');
const BASE = `http://localhost:${PORT}/`;
const list = v => !v ? [] : v.split(',').flatMap(x => x.startsWith('@') ? fs.readFileSync(x.slice(1), 'utf8').split(/\s+/).filter(Boolean)
  : x.endsWith('/') ? fs.readdirSync(path.join(ROOT, x)).filter(f => f.endsWith('.json') && f !== 'parts.json').sort().map(f => x + f) : [x]);
let slides = list(opt('slides', ''));
if (slides.length === 1 && slides[0] === 'K') slides = fs.readdirSync(path.join(ROOT, 'lessons')).filter(d => /^k-/.test(d) && fs.existsSync(path.join(ROOT, 'lessons', d, 'index.html'))).sort();
const papers = list(opt('papers', '')), pslides = list(opt('pslides', ''));

// in the page: every answer box in a sequence under root, measured (cardSel: the box's card)
const MEASURE = ({ root, boxSel, cardSel, lineSel }) => {
  const NUMEND = /(\d[\d.]*(?:,\d{3})*)\s*,\s*$/, NUMSTART = /^\s*,\s*(\d)/;
  const out = [];
  const R = r => ({ t: r.top, b: r.bottom, l: r.left, r: r.right });
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1; };
  // the text right before / after the box in reading order, inside its card (skipping other boxes' contents)
  const texts = card => { const tw = document.createTreeWalker(card, NodeFilter.SHOW_TEXT), a = [];
    for (let n = tw.nextNode(); n; n = tw.nextNode()) { if (n.parentElement.closest('svg, style, script, .pp-kd, .kd, .pp-box, .jbox, .pp-n, .badge, .knote, .pans, .aval')) continue; a.push(n); } return a; };
  const rangeRect = (n, i, j) => { const rg = document.createRange(); rg.setStart(n, i); rg.setEnd(n, j); const rs = [...rg.getClientRects()].filter(r => r.width > 0.5); return rs[rs.length - 1]; };
  document.querySelectorAll(root).forEach(scope => scope.querySelectorAll(boxSel).forEach(bx => {
    if (!vis(bx) || bx.closest('svg') || bx.parentElement.closest(boxSel)) return;
    const card = bx.closest(cardSel) || scope;
    // the numbers before and after it: in the box's own line block (its words, not the answer card under it)
    // (slides: the box's own line block; papers: the card, as the old papers printed the numbers and the box in 2 blocks)
    const T = texts(bx.parentElement.closest(lineSel || 'div, p, li, td') || card);
    const pos = n => n.compareDocumentPosition(bx);
    const before = T.filter(n => pos(n) & Node.DOCUMENT_POSITION_FOLLOWING), after = T.filter(n => pos(n) & Node.DOCUMENT_POSITION_PRECEDING);
    // the text between this box and the box before it (", " between two boxes): the number further back counts
    let bt = '', bn = null; for (let k = before.length - 1; k >= 0; k--) { const v = before[k].nodeValue; if (!v.trim() && !bt) continue; bt = v + bt; bn = bn || before[k]; if (/\d/.test(v) || /[A-Za-z:=?]/.test(v)) break; }
    // a line break written in the problem (<br>, a new paragraph) ends the sequence: the next line is not its neighbour
    const brBetween = (x, y) => { const rg = document.createRange(); rg.setStartAfter(x); rg.setEndBefore(y); return !!rg.cloneContents().querySelector('br, p, div'); };
    let at = ''; for (const n of after) { if (brBetween(bx, n)) break; at += n.nodeValue; if (/\d/.test(at) || /[A-Za-z=?]/.test(at)) break; }
    const isBox = x => x && x.nodeType === 1 && x.matches(boxSel);
    const prevBox = isBox(bx.previousSibling && bx.previousSibling.previousSibling) && /^\s*,\s*$/.test((bx.previousSibling || {}).nodeValue || '');
    const mb = NUMEND.exec(bt), ma = NUMSTART.exec(at);
    if (!mb && !(ma && (prevBox || /\d\s*,\s*$/.test(bt)))) return;      // not a sequence
    if (!mb && !ma) return;
    const B = bx.getBoundingClientRect(), C = card.getBoundingClientRect();
    const hit = { text: (card.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 80), box: R(B) };
    // the last digit before the box
    if (mb) { for (let k = before.length - 1; k >= 0; k--) { const v = before[k].nodeValue, m = /\d(?=[^\d]*$)/.exec(v);
      if (m) { const r = rangeRect(before[k], m.index, m.index + 1); if (r) { hit.num = R(r); hit.sameLine = (r.top + r.bottom) / 2 >= B.top - 1 && (r.top + r.bottom) / 2 <= B.bottom + 1 && r.right <= B.left + 2;
        // next to it: no more than about one digit's height between the number's comma and the box (the K facts printed
        // the box at the far end of the row, on the same line but apart)
        hit.gap = Math.round(B.left - r.right); hit.apart = hit.gap > 1.3 * (r.bottom - r.top); } break; } } }
    if (ma) { for (const n of after) { if (brBetween(bx, n)) break; const m = /\d/.exec(n.nodeValue);
      if (m) { const r = rangeRect(n, m.index, m.index + 1); if (r) { hit.next = R(r); hit.sameLineAfter = (r.top + r.bottom) / 2 >= B.top - 1 && (r.top + r.bottom) / 2 <= B.bottom + 1 && r.left >= B.right - 2;
        hit.gapAfter = Math.round(r.left - B.right); const between = n.nodeValue.slice(0, m.index); hit.spaceBeforeComma = /^\s+,/.test(between); } break; } } }
    hit.ok = ((hit.sameLine !== false) && (hit.sameLineAfter !== false) && hit.sameLine !== undefined || (hit.sameLine === undefined && hit.sameLineAfter === true)) && !hit.apart;
    hit.overflow = B.right > C.right + 1 || B.bottom > C.bottom + 1 || B.left < C.left - 1 || card.scrollWidth > card.clientWidth + 1;
    out.push(hit);
  }));
  return out;
};

const results = [];
async function runSlides(ctx, slug) {
  const p = await ctx.newPage();
  try {
    await p.goto(BASE + `lessons/${slug}/index.html?layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded', timeout: 60000 });
    await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.slides && AwsajPlayer.slides.length && AwsajPlayer.nav, null, { timeout: 30000 });
    await p.waitForTimeout(500);
    const idx = await p.evaluate(() => AwsajPlayer.slides.map((s, i) => [...s.querySelectorAll('.jbox, .sbox')].some(b => {
      const pv = b.previousSibling, nx = b.nextSibling, t = (pv && pv.nodeType === 3 ? pv.nodeValue : '') , u = (nx && nx.nodeType === 3 ? nx.nodeValue : '');
      return /\d\s*,\s*$/.test(t) || (/^\s*,\s*\d/.test(u) && /,\s*$/.test(t)) || (b.parentElement.classList.contains('seqglue')); }) ? i : -1).filter(i => i >= 0));
    for (const i of idx) {
      await p.evaluate(i => AwsajPlayer.nav.go(i), i); await p.waitForTimeout(450);
      const hs = await p.evaluate(MEASURE, { root: '#stage section.on', boxSel: '.jbox, .sbox', cardSel: '.wcell, .ccell, .ecell, .acell, .cell, li, section' });
      // only the slide on show (sections not shown measure 0 and are skipped by vis())
      hs.forEach(h => results.push(Object.assign({ form: 'slide', target: slug, slide: i + 1 }, h)));
    }
  } catch (e) { results.push({ form: 'slide', target: slug, error: String(e).slice(0, 200) }); }
  await p.close();
}
async function runPaper(ctx, src) {
  const p = await ctx.newPage();
  try {
    await p.goto(BASE + `lessons/paper/?src=${encodeURIComponent(src)}&print=sheet.html`, { waitUntil: 'domcontentloaded', timeout: 60000 });
    await p.waitForFunction(() => window.__done, null, { timeout: 60000 });
    const rep = await p.evaluate(() => window.__report);
    const hs = await p.evaluate(MEASURE, { root: '#pages', boxSel: '.pp-box', cardSel: '.pp-card', lineSel: '.pp-card' });
    hs.forEach(h => results.push(Object.assign({ form: 'paper', target: src, pages: rep.pages, extra: rep.extra }, h)));
    results.push({ form: 'paper-page', target: src, pages: rep.pages, extra: rep.extra });
  } catch (e) { results.push({ form: 'paper', target: src, error: String(e).slice(0, 200) }); }
  await p.close();
}
async function runPSlides(ctx, src) {
  const p = await ctx.newPage();
  try {
    await p.goto(BASE + `lessons/paper/?src=${encodeURIComponent(src)}&layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded', timeout: 60000 });
    await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.slides && AwsajPlayer.slides.length && AwsajPlayer.nav, null, { timeout: 30000 });
    await p.waitForTimeout(500);
    const idx = await p.evaluate(() => AwsajPlayer.slides.map((s, i) => /\d\s*,\s*/.test(s.textContent) && s.querySelector('.pp-box') ? i : -1).filter(i => i >= 0));
    for (const i of idx) {
      await p.evaluate(i => AwsajPlayer.nav.go(i), i); await p.waitForTimeout(350);
      const hs = await p.evaluate(MEASURE, { root: '#stage section.on', boxSel: '.pp-box', cardSel: '.pp-card', lineSel: '.pp-card' });
      hs.forEach(h => results.push(Object.assign({ form: 'paper-slide', target: src, slide: i + 1 }, h)));
    }
  } catch (e) { results.push({ form: 'paper-slide', target: src, error: String(e).slice(0, 200) }); }
  await p.close();
}

(async () => {
  const b = await chromium.launch();
  const jobs = [...slides.map(s => ['s', s]), ...papers.map(s => ['p', s]), ...pslides.map(s => ['q', s])];
  let k = 0;
  const worker = async () => { const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
    while (k < jobs.length) { const [t, s] = jobs[k++]; if (t === 's') await runSlides(ctx, s); else if (t === 'p') await runPaper(ctx, s); else await runPSlides(ctx, s); }
    await ctx.close(); };
  await Promise.all([...Array(Math.min(JOBS, jobs.length || 1))].map(worker));
  await b.close();
  if (OUT) fs.writeFileSync(OUT, results.map(r => JSON.stringify(r)).join('\n') + '\n');
  const S = {};
  results.forEach(r => { if (r.form === 'paper-page') { const s = S['paper pages'] = S['paper pages'] || { papers: 0, onePage: 0, morePages: 0 }; s.papers++; r.pages > 1 ? s.morePages++ : s.onePage++; return; }
    const s = S[r.form] = S[r.form] || { boxes: 0, sameLine: 0, offLine: 0, overflow: 0, spaceBeforeComma: 0, errors: 0 };
    if (r.error) { s.errors++; return; }
    s.boxes++; r.ok ? s.sameLine++ : s.offLine++; if (r.apart && r.sameLine) s.sameLineButApart = (s.sameLineButApart || 0) + 1; if (r.overflow) s.overflow++; if (r.spaceBeforeComma) s.spaceBeforeComma++; });
  console.log(JSON.stringify(S, null, 1));
})();
