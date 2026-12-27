/* The answers slides (Warm-up answers, Check answers): Show answer also fills the drawn boxes of each problem, in red, and a second
   press takes all of it away (lessons/player/magic.js keyFill, seenFill; Tim, 26 Dec: every picture is finished after Show answer).
   - nothing is filled before Show answer
   - what is written in a box is part of the answer beside it
   - after the second press no box is filled any more
   - a problem that its picture writes too is there once (data-dup)
     python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/answer_keys_fill_test.js PORT [every=N | only=slug,..] */
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), fs = require('fs'), path = require('path');
const A = process.argv.slice(2), PORT = +(A.find(a => /^\d+$/.test(a)) || 8773), arg = k => (A.find(a => a.startsWith(k + '=')) || '').split('=')[1];
const LES = path.join(__dirname, '../../../..'), only = (arg('only') || '').split(',').filter(Boolean), every = +(arg('every') || 12);
let passes = 0, fails = 0; const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
// only lessons with a drawn space on an answers slide
const all = fs.readdirSync(LES).filter(s => { const f = path.join(LES, s, 'index.html'); if (!/^(pk|k|g\d)-/.test(s) || !fs.existsSync(f)) return false;
  return (fs.readFileSync(f, 'utf8').match(/<section\b[^>]*data-sec[\s\S]*?<\/section>/g) || []).some(x => /class="?aval/.test(x) && /data-write|data-cell="1"/.test(x)); });
const L = only.length ? only : all.filter((s, i) => i % every === 0);
(async () => {
  const b = await chromium.launch(), NEED = /\/(player|magic|nav|tools|databundles|lucide|homework)\.js/; let n = 0, filled = 0;
  await Promise.all([0, 1].map(async () => {
    const cx = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' });
    for (let s; (s = L[n++]);) {
      const p = await cx.newPage(); await p.route(/player\/.*\.js(\?|$)|pdf\.min/, r => NEED.test(r.request().url()) ? r.continue() : r.abort());
      try {
        await p.goto(`http://127.0.0.1:${PORT}/lessons/${s}/?layout=aplus&bar=simple`, { timeout: 60000, waitUntil: 'domcontentloaded' });
        await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.slides && AwsajPlayer.nav && window.AwsajMagic, null, { timeout: 30000 });
        const R = await p.evaluate(async () => {
          const M = AwsajMagic, out = []; let n = 0; const wait = t => new Promise(r => setTimeout(r, t)), flat = t => String(t).replace(/\s+/g, '').replace(/−/g, '-');
          for (let i = 0; i < AwsajPlayer.slides.length; i++) {
            const x = AwsajPlayer.slides[i], V = [...x.querySelectorAll('.aval')]; if (!V.length) continue;
            AwsajPlayer.nav.go(i); await wait(30); const on = () => [...x.querySelectorAll('[data-mg-rev="1"]')], at = `slide ${i + 1}: `;
            if (on().length) out.push(at + 'filled before Show answer');
            M.ans.toggle(); await wait(30);
            V.forEach(v => { const c = v.closest('.ccell, .acell'); if (!c) return;
              // "5 sevenths" is written 5 over 7
              const WORDS = { halves: 2, half: 2, thirds: 3, fourths: 4, fifths: 5, sixths: 6, sevenths: 7, eighths: 8, ninths: 9, tenths: 10, twelfths: 12 };
              const a = flat(v.textContent).replace(/(\d)(halves|half|thirds?|fourths?|fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?|twelfths?)/g, (m, d, w) => d + (WORDS[w] || WORDS[w + 's']) + w), own = a.replace(/[/|]/g, '');
              c.querySelectorAll('[data-mg-rev="1"]').forEach(q => { const t = flat([].concat(q._mg || []).map(m => m.textContent).join('') || q.textContent); n++; if (t && !own.includes(t.replace(/\//g, '')) && !q.hasAttribute('data-an')) out.push(at + `"${t}" is not in the answer ${a}`); });
              const d = c.querySelectorAll('[data-dup]').length; if (d > 1) out.push(at + 'both copies of a problem are hidden'); });
            M.ans.toggle(); await wait(30); if (on().length) out.push(at + 'still filled after the second press');
          }
          return { out, n };
        });
        filled += R.n; ok(!R.out.length, `${s}: ${R.out.join('; ')}`);
      } catch (e) { ok(false, `${s}: ${String(e).slice(0, 120)}`); }
      await p.close();
    }
  }));
  // You Do answers: each number in its own box (27 Dec: 1/9, 2/9, 4/9 was written 1/4, 9/9, 2/7 and a bar part held a 1)
  const cy = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' });
  for (const [s, row, want] of [['g4-order-fractions-less-than-1', 3, '1/9 2/9 4/9 7/9'], ['g4-order-fractions-less-than-1', 4, '4/5 4/7 4/9 4/11'], ['g5-compare-and-order-numerator', 4, '4/5 4/7 4/11'], ['g4-convert-improper-fractions-to-mixed-numbers', 1, ''], ['g5-1-step-function-machines', 3, '']]) {
    const p = await cy.newPage(); await p.route(/player\/.*\.js(\?|$)|pdf\.min/, r => NEED.test(r.request().url()) ? r.continue() : r.abort());
    try {
      await p.goto(`http://127.0.0.1:${PORT}/lessons/${s}/?layout=aplus&bar=simple`, { timeout: 60000, waitUntil: 'domcontentloaded' });
      await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.slides && AwsajPlayer.nav && window.AwsajMagic, null, { timeout: 30000 });
      const got = await p.evaluate(async row => {
        const i = AwsajPlayer.slides.findIndex(x => x.querySelector('.ylist.ans')); AwsajPlayer.nav.go(i); await new Promise(r => setTimeout(r, 80)); AwsajMagic.ans.toggle(); await new Promise(r => setTimeout(r, 80));
        const F = [...AwsajPlayer.slides[i].querySelectorAll('.ylist.ans > li')[row - 1].querySelectorAll('svg [data-mg-rev="1"]')].map(e => { const r = e.getBoundingClientRect(); return { t: [].concat(e._mg || []).map(m => m.textContent).join(''), x: r.x, y: r.y }; }).sort((a, b) => Math.abs(a.x - b.x) > 5 ? a.x - b.x : a.y - b.y);
        return F.map((f, k) => f.t + (k % 2 ? ' ' : '/')).join('').trim();
      }, row);
      ok(got === want, `${s} You Do answers ${row}: "${got}", wanted "${want}"`);
    } catch (e) { ok(false, `${s}: ${String(e).slice(0, 120)}`); }
    await p.close();
  }
  await b.close(); console.log(`answer_keys_fill_test: ${L.length} lessons, ${filled} boxes, ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
