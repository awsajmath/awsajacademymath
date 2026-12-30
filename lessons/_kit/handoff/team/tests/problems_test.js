/* Word problems in English and Arabic (lessons/player/wordproblem.js, lessons/_kit/hearit/problems.py).
   node lessons/_kit/handoff/team/tests/problems_test.js [port] [slug,slug | 1/4]      (needs a server at the repo root; 1/4 = the first of four parts, to run side by side)
   Every problem with Arabic has its two buttons; the Arabic words fit on the slide, under the title bar and clear of the
   buttons; the sound is the problem's own; English is read one sentence at a time; the PDF view has the buttons too. */
require('./teacher_view.js');
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..'), PORT = +process.argv[2] || 8811, ONE = process.argv[3], SHOTS = process.env.SHOTS;
const IX = JSON.parse(fs.readFileSync(ROOT + '/lessons/player/wordproblems/index.json')), PT = /^(\d+)\/(\d+)$/.exec(ONE || ''), L = PT ? IX.filter((x, i) => i % PT[2] === PT[1] - 1) : ONE ? ONE.split(',') : IX;
let bad = 0, good = 0; const ok = (c, m) => { if (c) good++; else { bad++; console.log('FAIL ' + m); } };
const FAKE = () => {
  const V = [{ name: undefined, lang: undefined }, { name: 'Microsoft David - English (United States)', lang: 'en-US' }]; window.said = []; window.played = [];
  window.SpeechSynthesisUtterance = function (t) { this.text = t; };
  Object.defineProperty(window, 'speechSynthesis', { value: { getVoices: () => V, cancel() { }, addEventListener() { }, speak(u) { said.push(u.rate + ' ' + u.text); setTimeout(() => u.onend(), 20); } } });
  HTMLMediaElement.prototype.play = function () { played.push(this.src); return Promise.resolve(); };
};
async function lesson(p, slug) {
  const D = JSON.parse(fs.readFileSync(`${ROOT}/lessons/papers/${slug}/arabic.json`)), size = fs.statSync(`${ROOT}/lessons/player/wordproblems/${slug}.bin`).size;
  ok(Object.values(D).reduce((a, r) => a + r[2], 0) === size, slug + ': the sound file has every sound');
  await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajWordProblem); await p.evaluate(() => AwsajWordProblem.ready); await p.waitForTimeout(500);
  const S = await p.evaluate(() => [...document.querySelectorAll('#stage > section, #stage section[data-sec]')].map((s, i) => [i, (s.querySelector('.bar .wp-b') || { dataset: {} }).dataset.t]).filter(x => x[1]));
  ok(Object.keys(D).every(k => S.some(x => x[1] === k)), `${slug}: every problem has buttons (${S.length} slides)`);
  for (const [i, t] of S) {
    const r = await p.evaluate(async ([i, t]) => {
      const w = ms => new Promise(r => setTimeout(r, ms)), P = AwsajPlayer, s = [...document.querySelectorAll('#stage section[data-sec]')][i]; P.show(P.slides.indexOf(s)); await w(500);
      const sk = [...document.querySelectorAll('button')].find(b => b.textContent.trim() === 'Skip'); if (sk) sk.click();
      const cut = () => { const out = [], bs = [...s.querySelectorAll('.wp-b')].filter(b => !b.hidden).map(b => b.getBoundingClientRect()), box = s.getBoundingClientRect(), bar = s.querySelector('.bar').getBoundingClientRect();
        const hit = (q, n) => { if (q.width < 2 || q.height < 2) return; if (bs.some(b => q.left < b.right - 1 && q.right > b.left + 1 && q.top < b.bottom - 1 && q.bottom > b.top + 1)) out.push('under a button: ' + n); if (q.bottom > box.bottom + 1 || q.left < box.left - 1 || q.right > box.right + 1) out.push('off the slide: ' + n); if (q.top < bar.bottom - 2) out.push('over the title bar: ' + n); };
        const hit2 = e => { const q = e.getBoundingClientRect(); if (q.width && bs.some(b => q.left < b.right && q.right > b.left)) out.push('in the title bar, on: ' + e.textContent.slice(0, 20)); };
        const a = s.querySelector('.fillarea') || s, tw = document.createTreeWalker(a, NodeFilter.SHOW_TEXT);
        for (let n = tw.nextNode(); n; n = tw.nextNode()) { const e = n.parentElement; if (!n.nodeValue.trim() || e.closest('.pm,.wp-bs,.bar,.badge,style,script,template,.answer,#kwLayer') || getComputedStyle(e).visibility === 'hidden') continue; const g = document.createRange(); g.selectNodeContents(n); [...g.getClientRects()].forEach(q => hit(q, n.nodeValue.trim().slice(0, 20))); }
        s.querySelectorAll('.bar > :not(.wp-bs)').forEach(e => hit2(e)); s.querySelectorAll('.bar > *').forEach(e => { if (e.offsetWidth && e.getBoundingClientRect().right > bar.right + 1) out.push('out of the title bar: ' + e.textContent.slice(0, 20)); });
        bs.length && s.querySelectorAll('.wp-b i').forEach(e => { if (!/^(none|normal)$/.test(getComputedStyle(e, '::after').content)) out.push('extra words on a button'); });
        a.querySelectorAll('svg rect,svg circle,svg image,svg path,img,.jbox,.sbox').forEach(e => { if (!e.closest('.wp-bs,.pm,.answer')) hit(e.getBoundingClientRect(), e.tagName); }); return [...new Set(out)]; };
      const o = { a: cut() }, [en, ar] = s.querySelectorAll('.wp-b'); said.length = played.length = 0;
      en.click(); for (let n = 0; n < 20 && (await w(250), en.classList.contains('on')); n++); o.said = said.slice(); if (ar.hidden) { o.claim = 1; return o; } ar.click(); await w(400); for (let n = 0; n < 20 && !played.length; n++) await w(250);      // the lesson's sounds load at the first tap
      o.b = cut(); o.ar = (s.querySelector('.wp-ar') || {}).textContent; o.px = s.querySelector('.wp-ar') ? parseFloat(getComputedStyle(s.querySelector('.wp-ar')).fontSize) * s.getBoundingClientRect().width / s.offsetWidth : 0; o.played = played.length; o.on = P.slides.indexOf(s) === P.slides.findIndex(x => x.classList.contains('on')); return o;
    }, [i, t]);
    if (SHOTS) await p.screenshot({ path: `${SHOTS}/${slug}-${i}.png` });
    // what someone says ("Is Omar right?"): no Arabic yet, so the English button alone
    if (!D[t]) { const n = `${slug} slide ${i + 1}`; ok(r.claim, `${n}: no Arabic button`); ok(!r.a.length, `${n}: English alone, ${r.a.slice(0, 3).join('; ')}`); ok(r.said.length && r.said.every(x => x.startsWith('0.75 ')), `${n}: English ${JSON.stringify(r.said)}`); continue; }
    ok(!r.claim, `${slug} slide ${i + 1}: an Arabic button`); if (r.claim) continue;
    const again = await p.evaluate(async i => { const s = [...document.querySelectorAll('#stage section[data-sec]')][i]; const b = s.querySelectorAll('.wp-b')[1], w = () => new Promise(r => setTimeout(r, 300)), gone = () => !s.querySelector('.wp-ar') && !s.querySelector('.wp-b.on'), x = s.querySelector('.wp-x'), q = x.getBoundingClientRect(); x.click(); await w(); const one = gone() && Math.min(q.width, q.height) >= 28; b.click(); await w(); const back = !!s.querySelector('.wp-ar'); b.click(); await w(); return one && back && gone(); }, i);
    const n = `${slug} slide ${i + 1}`;
    ok(!r.a.length, `${n}: before, ${r.a.slice(0, 3).join('; ')}`); ok(!r.b.length, `${n}: with Arabic, ${r.b.slice(0, 3).join('; ')}`);
    ok(r.ar === D[t][0] && r.played === 1 && r.on, `${n}: Arabic words and sound (${r.played})`); ok(r.px >= 20, `${n}: Arabic is ${Math.round(r.px)} px`);
    ok(r.said.length >= Math.min(2, (t.match(/[.?!](?=\s|$)/g) || [1]).length) && r.said.every(x => x.startsWith('0.75 ') && !/★|QR|\d (cm|m|mL|L|g|dh)\b|\d \d|\d \. \d/.test(x.slice(5))), `${n}: English sentence by sentence: ${JSON.stringify(r.said)}`); ok(again, `${n}: the X and a second tap close the Arabic`);
  }
  // the PDF view: go to each problem on the sheet; its pair of buttons is there, and the Arabic is its own
  await p.evaluate(() => AwsajPlayer.setMode('sheet')); await p.waitForFunction(() => document.querySelector('.hpage iframe.hframe'), null, { timeout: 15000 }).catch(() => { }); await p.waitForTimeout(1200);
  const pdf = await p.evaluate(async D => { const w = ms => new Promise(r => setTimeout(r, ms)), P = AwsajPlayer, got = {}, bad = [], ks = Object.keys(D).sort((a, b) => b.length - a.length), hosts = [...document.querySelectorAll('.hpage iframe.hframe')].flatMap(f => [...f.contentDocument.querySelectorAll('[data-q]')]);
    const none = P.sheetMap.find(m => /^mastery-|^pre-/.test(m.q));
    for (const h of hosts) { const c = h.cloneNode(true); c.querySelectorAll('svg,style,script').forEach(x => x.remove()); const bare = x => x.replace(/[★\s]+/g, ''), t = ks.find(k => bare(c.textContent).includes(bare(k))), m = P.sheetMap.find(x => x.q === h.dataset.q); if (!t || !m) continue;
      P.nav.sheet(m); await w(900); const b = document.querySelector('.wp-pdf .wp-b[data-wp="ar"]'); if (!b || b.dataset.t !== t) { bad.push(m.q + ' no buttons'); continue; }
      played.length = 0; b.click(); await w(300); const z = document.querySelector('.wp-pdf'), s = z.querySelector('.wp-ar');
      if (!s || s.textContent !== D[t][0] || played.length !== 1) bad.push(m.q + ' Arabic');
      // magnified, with the Arabic open and closed: the bar is on the screen and covers no part of the problem
      if (!Object.keys(got).length || h.dataset.q === 'youdo-2') { const F = document.querySelector('[data-pa="focus"]'); F.click(); await w(1200);
        for (const k of ['open', 'closed']) { const q = document.querySelector('.wp-pdf').getBoundingClientRect(), y = document.querySelector('.sfocus').getBoundingClientRect(); if (q.top < y.bottom - 2 || q.bottom > innerHeight || q.left < 0) bad.push(`${m.q} magnified, ${k}: bar ${Math.round(q.top)} problem to ${Math.round(y.bottom)}`); if (y.width < 480 && y.height < 400) bad.push(m.q + ' not magnified'); if (k === 'open') { document.querySelector('.wp-pdf .wp-x').click(); if (document.querySelector('.wp-pdf .wp-ar, .wp-pdf .wp-x')) bad.push(m.q + ' X does not close'); await w(1000); } }
        F.isConnected ? F.click() : document.querySelector('[data-pa="focus"]').click(); await w(700); }
      got[t] = 1; }
    if (none) { P.nav.sheet(none); await w(900); if (document.querySelector('.wp-pdf')) bad.push('buttons on a problem with no Arabic'); }
    return { n: Object.keys(got).length, bad }; }, D);
  if (SHOTS) await p.screenshot({ path: `${SHOTS}/${slug}-pdf.png` });
  ok(!pdf.bad.length, `${slug}: PDF view ${JSON.stringify(pdf)}`); console.log(`${slug}: ${S.length} slides, ${pdf.n} of ${Object.keys(D).length} problems in the PDF view`);
}
(async () => {
  const b = await chromium.launch(), Q = L.slice();
  await Promise.all([0, 1, 2].map(async () => { const p = await (await b.newContext({ viewport: { width: 1500, height: 860 } })).newPage(); await p.addInitScript(FAKE); p.on('pageerror', e => ok(false, 'page error ' + e.message));
    while (Q.length) { const s = Q.shift(); try { await lesson(p, s); } catch (e) { ok(false, s + ' ' + e.message.split('\n')[0]); } } }));
  await b.close(); console.log(`problems_test: ${good} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
})();
