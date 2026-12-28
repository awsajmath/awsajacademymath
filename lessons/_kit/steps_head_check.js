// The Steps show the whole problem at the top (Ana, 28 Dec 2026: "the problem should still be shown as reference").
// Opens the Steps of every problem of the lessons in the real player and compares the top of the window with the problem on the slide:
//   words    a number, a sign or a word of the number sentence or story drawn on the slide is not at the top
//   picture  a picture or a table of the problem is neither at the top nor in the picture of a step
//   answer   the picture at the top is the finished one, or has a mark of Show answer
//   fit      the top is cut off, or leaves the steps less than 45% of the window
//
//   python3 -m http.server 8977                          in the repo root first
//   node lessons/_kit/steps_head_check.js                every lesson: words, picture, answer, without opening the Steps
//   node lessons/_kit/steps_head_check.js g5-multiply-fractions-by-integers ...    these lessons (after a change in them or in probsteps.js)
//   node lessons/_kit/steps_head_check.js g4-two-way-tables:ido-0,wedo-1 ...            these problems of a lesson
//   ... --open           press through every step too, and look at the fit (slow: name the lessons)
//   ... --port N  --workers N  --size 1024x768  --out FILE (one line for each lesson; a second run goes on where it stopped)
// Exit 1 when there is a fault.
'use strict';
require('./handoff/team/tests/teacher_view.js');
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const A = process.argv.slice(2), opt = (n, d) => { const i = A.indexOf('--' + n); return i < 0 ? d : A.splice(i, 2)[1]; };
const OPEN = A.includes('--open'); if (OPEN) A.splice(A.indexOf('--open'), 1);
const PORT = opt('port', 8977), W = +opt('workers', 4), [VW, VH] = opt('size', '1366x768').split('x').map(Number), OUT = opt('out', '');
const DIR = path.resolve(__dirname, '..');
const all = fs.readdirSync(DIR).filter(s => /^(pk|k|g[1-5])-/.test(s) && fs.existsSync(path.join(DIR, s, 'index.html'))).sort();
const REC = []; if (OUT && fs.existsSync(OUT)) fs.readFileSync(OUT, 'utf8').split('\n').filter(Boolean).forEach(l => REC.push(JSON.parse(l)));
const had = new Set(REC.map(r => r.slug));
const ONLY = {}; A.forEach((a, i) => { const [s, q] = a.split(':'); A[i] = s; if (q) ONLY[s] = q.split(','); });
const bad = A.filter(s => !all.includes(s)); if (bad.length) { console.error('No such lesson: ' + bad.join(', ')); process.exit(2); }
const Q = (A.length ? A : all).filter(s => !had.has(s));

const READ = async ([qs, OPEN]) => {
  const S = window.AwsajSteps, T = S._headTok, out = [], tick = () => new Promise(r => setTimeout(r, 0));
  const NOT = '.ps-layer, .ps-btn, .talkf, .answer, .aval, .wansv, .ican, .stems, .say, .np-strip, .lead, .bar, .badge, .pp-n, .pm, .nnb, .rgb, .psb, .mg-a, button, template, .ms-kp, .ms-key, .ms-ck, .ms-aid, [data-mg]';
  const left = (X, B) => { const c = {}; B.forEach(x => { c[x] = (c[x] || 0) + 1; }); return X.filter(x => !(c[x]-- > 0)); };
  const find = node => [...node.querySelectorAll('svg, img, table')].filter(v => { const c = v.closest(NOT), o = v.parentElement && v.parentElement.closest('svg, table'); return !(c && c !== node && node.contains(c)) && !(o && node.contains(o)) && v.style.display !== 'none'; });
  for (const q of qs) {
    let r = { q }; try {
      if (!OPEN) {
        const node = S._node(q), H = await S._head(q), qt = T(H.text), tops = H.pics.flatMap(p => p.tok).concat(qt), of = f => find(node).filter(f);
        const L = of(S._isLine).map(S._picTok), O = of(v => !S._isLine(v)), text = H.text.slice(0, 160);
        out.push({ q, text, lines: L.length, pics: O.length, was: L.filter(x => S._adds(x, qt)).map(x => left(x, qt)).map(x => x.join(' ').slice(0, 120)), words: L.filter(x => S._adds(x, tops)).map(x => left(x, tops)).map(x => x.join(' ').slice(0, 120)),
          none_: O.filter(v => !H.pics.some(p => p.el === v || p.el.outerHTML === v.outerHTML) && left(S._picTok(v), qt).length).length, key: H.pics.filter(p => p.el.closest('.ms-kp, .ms-aid, .answer')).length, table: O.filter(v => v.tagName === 'TABLE').length }); continue;
      }
      if (!await S.open(q)) { out.push({ q, none: true }); continue; }
      await tick(); const box = document.querySelector('.ps-layer'), Qe = box.querySelector('.ps-q'), node = S._node(q), qt = T(Qe.querySelector('.ps-qt').textContent);
      const pics = find(node);
      const ex = S.state().source === 'example', shown = () => [...Qe.querySelectorAll('.ps-qh:not([hidden]) .ps-hp')], fits = [];
      const fit = () => { const b = box.getBoundingClientRect(), h = box.querySelector('.ps-head').getBoundingClientRect(), s = box.querySelector('.ps-scroll').getBoundingClientRect(), n = box.querySelector('.ps-stepnav').getBoundingClientRect();
        const cut = [...Qe.querySelectorAll('.ps-qt, .ps-qh:not([hidden]) > *')].some(e => { const x = e.getBoundingClientRect(); return x.right > b.right + 1 || x.left < b.left - 1 || Qe.closest('.ps-head') && x.bottom > h.bottom + 2 && x.bottom > s.top + 2; });   // the long Steps have the problem in the part that scrolls
        return { cut, room: !Qe.closest('.ps-head') ? 1 : +(((n.top || s.bottom) - s.top) / b.height).toFixed(2), top: Math.round(h.height) }; };
      const lines = pics.filter(S._isLine).map(S._picTok), other = pics.filter(v => !S._isLine(v)).map(S._picTok);
      const first = shown().length; fits.push(fit());
      for (let i = 0; i < 25 && S.state().open; i++) { const s = S.state(); if (s.short && s.short.at === s.short.of && !s.ask) break; S.next(); if (!S.state().open) break; fits.push(fit()); }
      if (!S.state().open) await S.open(q);
      const Q2 = (document.querySelector('.ps-layer') || box).querySelector('.ps-q'), hp = [...Q2.querySelectorAll('.ps-qh .ps-hp')], tops = hp.flatMap(S._picTok).concat(T(Q2.querySelector('.ps-qt').textContent));
      const lost = X => left(X, qt), gone = X => left(X, tops);
      Object.assign(r, { ex, text: Q2.querySelector('.ps-qt').textContent.trim().slice(0, 160), lines: lines.length, pics: other.length, first, later: shown().length,
        was: ex ? [] : lines.filter(x => S._adds(x, qt)).map(lost).map(x => x.join(' ').slice(0, 120)), words: ex ? [] : lines.filter(x => S._adds(x, tops)).map(gone).map(x => x.join(' ').slice(0, 120)),
        none_: ex ? 0 : Math.max(0, other.length - Q2.querySelectorAll('.ps-qh-pic').length), key: Q2.querySelectorAll('.ms-kp, [data-mg], .answer').length,
        cut: fits.some(f => f.cut), room: Math.min(...fits.map(f => f.room)), top: Math.max(...fits.map(f => f.top)) });
      S.close();
    } catch (e) { r.err = String(e).slice(0, 160); try { S.close(); } catch (x) { } }
    out.push(r);
  }
  return out;
};
(async () => {
  const b = await chromium.launch(), t0 = Date.now(); let n = 0;
  await Promise.all(Array.from({ length: W }, async () => {
    const ctx = () => b.newContext({ viewport: { width: VW, height: VH }, serviceWorkers: 'block', reducedMotion: 'reduce' }); let c = await ctx();   // one for each worker: the player's files are read once
    while (Q.length) { const slug = Q.shift(); let rec = null;
    for (let go = 0; go < 2 && !rec; go++) { let p = null;
      try { p = await c.newPage();
        await p.goto(`http://127.0.0.1:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
        await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready && window.AwsajSteps && AwsajSteps.ready && window.AwsajCPATypes, null, { timeout: 60000 });
        rec = { slug, qs: await p.evaluate(READ, await p.evaluate(() => AwsajSteps.list().map(x => x.q)).then(l => [l.filter(q => !ONLY[slug] || ONLY[slug].includes(q)), OPEN])) };
      } catch (e) { if (go) rec = { slug, err: String(e).slice(0, 200), qs: [] }; await c.close(); c = await ctx(); p = null; } if (p) await p.close(); }
    REC.push(rec); if (OUT) fs.appendFileSync(OUT, JSON.stringify(rec) + '\n'); if (++n % 25 === 0) console.error(n, 'lessons', Math.round((Date.now() - t0) / 1000) + ' s'); } }));
  await b.close(); let f = 0, k = 0; const say = (s, q, t) => { f++; console.log(`FAULT ${s} ${q}: ${t}`); };
  REC.forEach(r => { if (r.err) say(r.slug, '-', 'did not open: ' + r.err); r.qs.forEach(x => { if (x.none) return; k++; if (x.err) return say(r.slug, x.q, x.err);
    x.words.forEach(w => say(r.slug, x.q, 'words not at the top: ' + w)); if (x.none_) say(r.slug, x.q, 'picture: ' + x.none_ + ' not at the top'); if (x.key) say(r.slug, x.q, 'answer: a finished picture at the top');
    if (x.cut) say(r.slug, x.q, 'fit: the top is cut off'); else if (x.room < .45) say(r.slug, x.q, `fit: the steps have ${Math.round(x.room * 100)}% of the window`); }); });
  console.log(`${REC.length} lessons, ${k} problems with Steps, ${f} faults. The words alone would leave out a number sentence or a story in ${REC.reduce((a, r) => a + r.qs.filter(x => (x.was || []).length).length, 0)}.`);
  process.exit(f ? 1 : 0);
})();
