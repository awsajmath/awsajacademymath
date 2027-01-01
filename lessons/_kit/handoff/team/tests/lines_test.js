/* The Rule, the Say it line and the meanings on every "Let's learn" slide and in every key word box of the PDF view (hearit.js, lines/):
   each has its English and Arabic button, the buttons cover no words, and the slide and the box stay as they were.
   Run from the repo root with a server on PORT: node lessons/_kit/handoff/team/tests/lines_test.js PORT [part/parts | slug,slug]   (about 2 s a lesson)
   Then the taps, in the real player, on one lesson (part 1 or a named lesson). */
require('./teacher_view.js');
const fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const R = path.resolve(__dirname, '../../../../..') + '/lessons/', PORT = process.argv[2], A = process.argv[3] || '1/1';
const all = fs.readdirSync(R).filter(s => /^(pk|k|g\d)-/.test(s) && fs.existsSync(R + s + '/index.html') && /data-sec="Learn"/.test(fs.readFileSync(R + s + '/index.html', 'utf8')));
const m = /^(\d+)\/(\d+)$/.exec(A), S = m ? all.filter((_, k) => k % m[2] === m[1] - 1) : A.split(',');
let bad = 0; const ok = (c, t) => { if (!c) bad++; console.log((c ? 'ok   ' : 'FAIL ') + t); };
// how many words lie under the buttons
const HITS = () => {
  window.rc = e => e.getBoundingClientRect(); window.hits = (bs, root, skip) => { let n = 0; const D = root.ownerDocument, w = D.createTreeWalker(root, 4);
        for (let x = w.nextNode(); x; x = w.nextNode()) { if (!x.data.trim() || x.parentElement.closest(skip)) continue; const g = D.createRange(); g.selectNodeContents(x); for (const r of g.getClientRects()) if (r.width > 1) for (const q of bs) { const a = rc(q); if (r.right > a.left + 1 && r.left < a.right - 1 && r.bottom - r.height * .2 > a.top && r.top + r.height * .2 < a.bottom) n++; } } return n; };
};
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 1366, height: 900 }, serviceWorkers: 'block' }), p = await c.newPage(), q = await c.newPage(), T = { slides: 0, lines: 0, sheets: 0, sheetLines: 0, small: 0, none: 0 };
  await c.addInitScript(() => { speechSynthesis.getVoices = () => [{ name: 'Google US English', lang: 'en-US' }]; });
  await p.addInitScript(() => { window.AwsajWordProblem = { voice: () => 1 }; });
  // the slide in the real player; the sheet's page on a page with only hearit.js
  await p.route('**/__lines.html', r => { const s = r.request().url().split('/').slice(-2)[0];
    r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>@font-face{font-family:Lexend;src:url(/lessons/player/fonts/lexend-latin-700-normal.woff);font-weight:700}</style><body style="margin:0"><b style="font-family:Lexend">x</b><div><div id="stage"></div></div><script>window.LESSON={}</script><script src="/lessons/player/hearit.js"></script></body>' }); });
  for (const s of S) {
    await q.goto(`http://localhost:${PORT}/lessons/${s}/index.html?layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
    await q.waitForFunction(() => window.AwsajHear && window.AwsajPlayer && AwsajPlayer.nav); await q.evaluate(HITS);
    const o = await q.evaluate(async () => {
      const wait = t => new Promise(r => setTimeout(r, t)), S = [...document.querySelectorAll('#stage section')], out = { sl: 0, no: [], grow: 0, over: 0, ch: 0 };
      await AwsajHear.ready; await document.fonts.ready;
      for (const sec of S.filter(x => x.dataset.sec === 'Learn')) {
        AwsajPlayer.nav.go(S.indexOf(sec)); await wait(700); const ps = [...sec.querySelectorAll('.hear-l')], k = rc(sec).height / 900;
        sec.querySelectorAll('.rule,.say').forEach(l => { if (l.querySelectorAll('.hear-l .hear-b:not([hidden])').length === 2) out.sl++; else if (l.textContent.trim()) out.no.push(l.textContent.trim().slice(0, 50)); });
        sec.querySelectorAll('.chip').forEach(c => { const x = c.querySelector('.hear-b[data-hear="ar"]'); if (x && x._line) out.ch++; else if (c.textContent.includes('=')) out.no.push(c.textContent.trim().slice(0, 50)); });
        ps.forEach(x => { const a = rc(x), z = rc(sec); if (a.bottom > z.bottom - 4 * k || a.right > z.right - 4 * k || a.left < z.left + 4 * k) out.grow++; }); out.over += hits(ps, sec, '.hear-l');
        out.small = Math.min(out.small || 99, ...ps.map(x => rc(x).height / rc(sec).height * 100));
      }
      return out;
    }); T.least = Math.min(T.least || 99, o.small || 99);
    if (fs.existsSync(R + s + '/sheet.html')) {
      await p.goto(`http://localhost:${PORT}/lessons/${s}/__lines.html`); await p.evaluate(HITS);
      Object.assign(o, await p.evaluate(async s => {
      const wait = t => new Promise(r => setTimeout(r, t)), out = {}; await AwsajHear.ready; await document.fonts.ready;
      const h = document.createElement('div'), f = document.createElement('iframe'); h.className = 'hpage'; h.style.cssText = 'position:absolute;left:0;top:0;width:794px;height:1121px;overflow:hidden'; f.className = 'hframe'; f.style.cssText = 'width:794px;height:1121px;border:0;position:absolute;left:0;top:0';
      f.src = `/lessons/${s}/sheet.html`; h.append(f); document.body.append(h); await new Promise(r => f.addEventListener('load', r)); const w = f.contentWindow, d = f.contentDocument;
      for (let t = 0; t < 100 && !w.__report; t++) await wait(20); await d.fonts.ready; await wait(100);
      const redo = () => { const q = h.querySelector('.hear-pg'); if (q) q.remove(); d.querySelectorAll('.hk,.hkl').forEach(c => c.classList.remove('hk', 'hkl')); }, box = d.querySelector('[data-q="learn"] .words'); if (!box) return out;
      redo(); const H = box.offsetHeight; h.append(document.createElement('i')); for (let t = 0; t < 60 && !h.querySelector('.hear-pg'); t++) await wait(30);
      const L = [...box.querySelectorAll('.rule,.stem')], ps = [...h.querySelectorAll('.hear-ln')]; out.sh = L.length; out.got = ps.length; out.small = ps.filter(x => !x.classList.contains('hear-s0')).length + box.querySelectorAll('.hkl').length;
      out.pover = hits(ps, box, '.none') + ps.filter(x => rc(x).right > rc(box).right + 1).length; out.pgrow = box.offsetHeight - H;
      const z = rc(d.querySelector('[data-q="learn"]')); out.pover += ps.filter(x => { const a = rc(x); return a.right > z.right - 36 && a.bottom > z.bottom - 36; }).length;      // the feedback button's corner
      out.bad = [...h.querySelectorAll('.hear-p .hear-b')].filter(x => !Array.isArray(x._line) || x._line.length < 5).length; return out;
      }, s));
    }
    T.slides++; T.lines += o.sl + o.ch; if (o.sh !== undefined) { T.sheets++; T.sheetLines += o.got; T.small += o.small; T.none += o.sh - o.got; }
    const w = []; if (o.no.length) w.push('no button: ' + o.no.join(' | ')); if (o.grow) w.push(o.grow + ' off the slide'); if (o.over) w.push('buttons on words, slide ' + o.over); if (o.sh > o.got) w.push(`PDF view ${o.got} of ${o.sh} lines`); if (o.bad) w.push('PDF view buttons with no line ' + o.bad); if (o.pover) w.push('buttons on words, PDF view ' + o.pover); if (o.pgrow > 0) w.push('box taller ' + o.pgrow);
    if (w.length) ok(false, s + ': ' + w.join('; '));
  }
  console.log(JSON.stringify(T)); ok(T.lines > 0, `${S.length} lessons looked at`);
  // the taps, in the real player
  if (!m || +m[1] === 1) {
    const t = await c.newPage(), s = m ? 'g3-one-step-multiplication-and-division-word-problems' : S[0], w = n => t.waitForTimeout(n), bar = () => t.locator('.hear-bar').count();
    await t.addInitScript(() => { window._sp = []; window._pl = []; window.SpeechSynthesisUtterance = function (x) { this.text = x; }; speechSynthesis.speak = u => { _sp.push(u.text); setTimeout(() => u.onend && u.onend(), 40); };
      HTMLMediaElement.prototype.play = function () { _pl.push(/^blob/.test(this.src) ? 'line' : this.src.split('/').pop().slice(0, 2)); setTimeout(() => this.onended && this.onended(), 40); return Promise.resolve(); }; });
    const bins = []; t.on('request', r => { if (/lines\/.*\.bin/.test(r.url())) bins.push(r.url()); });
    await t.goto(`http://localhost:${PORT}/lessons/${s}/index.html?layout=aplus&bar=simple`); await t.waitForFunction(() => window.AwsajHear && window.AwsajPlayer && AwsajPlayer.nav); await t.evaluate(() => AwsajHear.ready);
    await t.evaluate(() => AwsajPlayer.nav.go([...document.querySelectorAll('#stage section')].findIndex(x => x.dataset.sec === 'Learn'))); await w(900);
    ok(!bins.length, 'no sound is loaded before the first tap');
    const on = 'section.on ', log = () => t.evaluate(() => { const r = [_pl.join(), _sp.length]; _pl = []; _sp = []; return r; });
    await t.click(on + '.chip .hear-b[data-hear="en"]'); await w(500); let r = await log(); ok(r[0] === 'en' && r[1] > 0 && !await bar(), 'English word: the word, then what it means, no bar');
    await t.click(on + '.chip .hear-b[data-hear="ar"]'); await w(600); r = await log(); ok(r[0] === 'ar,line' && !r[1] && await bar() === 1, 'Arabic word: the word, then what it means, the words in the bar');
    const over = await t.evaluate(() => { const a = document.querySelector('.hear-bar').getBoundingClientRect(); return [...document.querySelectorAll('section.on .chip,section.on .rule,section.on .say')].filter(x => x.getBoundingClientRect().top < a.bottom - 6).length; }); ok(!over, 'the bar covers the title only');
    await t.click('.hear-bar button'); ok(!await bar(), 'the X closes the bar');
    await t.click(on + '.say .hear-b[data-line="en"]'); await w(300); r = await log(); ok(!r[0] && r[1] > 0, 'Say it in English');
    await t.click(on + '.rule .hear-b[data-line="ar"]'); await w(400); r = await log(); ok(r[0] === 'line' && await bar() === 1 && bins.length === new Set(bins).size, 'the Rule in Arabic, no pack is loaded twice');
    await t.evaluate(() => AwsajPlayer.setMode('sheet')); await w(1500); ok(!await bar(), 'another view: the bar goes');
    await t.evaluate(() => AwsajPlayer.nav.sheet(AwsajPlayer.sheetMap.find(x => x.q === 'learn'))); await w(1500);
    await t.locator('.hear-ln .hear-b[data-line="ar"]').first().evaluate(x => x.click()); await w(400); r = await log(); ok(r[0] === 'line' && await bar() === 1, 'PDF view: the Rule in Arabic');
    await t.emulateMedia({ media: 'print' }); ok(!await t.locator('.hear-bar').isVisible() && !await t.locator('.hear-ln').first().isVisible(), 'nothing of it prints');
  }
  await b.close(); process.exit(bad ? 1 : 0);
})();
