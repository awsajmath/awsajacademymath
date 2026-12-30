// "Find all" slides: Show answer puts every answer in the box ("3, 4, 5, 6"). The box takes the whole list, the words stay inside
// it and on the slide, and hiding the answer gives the slide back exactly as it was. Reads player/show_answers.json.
//   node find_all_boxes_test.js PORT [part=1/3] [only=slug,slug]
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), fs = require('fs'), path = require('path');
const A = process.argv.slice(2), PORT = +(A.find(a => /^\d+$/.test(a)) || 8773), arg = k => (A.find(a => a.startsWith(k + '=')) || '').split('=')[1];
const LES = path.join(__dirname, '../../../..'), D = JSON.parse(fs.readFileSync(path.join(LES, 'player/show_answers.json'), 'utf8')), LIST = /\d, \d.*, |^\d+, \d+$|\d to \d/;
const only = (arg('only') || '').split(',').filter(Boolean), [part, of] = (arg('part') || '1/1').split('/').map(Number), L = [];
for (const s of fs.readdirSync(LES).sort()) {
  const f = path.join(LES, s, 'index.html'); if (!fs.existsSync(f)) continue;
  const m = /window\.LESSON\s*=\s*\{"id":\s*"([^"]+)"/.exec(fs.readFileSync(f, 'utf8')), d = m && D[m[1]]; if (!d) continue;
  const keys = Object.keys(d).filter(k => [].concat(d[k].v || d[k]).some(x => LIST.test(x))); if (keys.length && (!only.length || only.includes(s))) L.push([s, keys]);
}
let passes = 0, fails = 0; const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' })).newPage(); await p.route(/^https/, x => x.abort());
  for (const [s, keys] of L.filter((x, i) => i % of === part - 1)) {
    const got = p.waitForResponse(/show_answers\.json/, { timeout: 30000 }).catch(() => 0);
    await p.goto(`http://127.0.0.1:${PORT}/lessons/${s}/`); await got;
    await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.slides && AwsajPlayer.nav && window.AwsajMagic, null, { timeout: 30000 }); await p.waitForTimeout(500);
    const R = await p.evaluate(async keys => {
      const wait = n => new Promise(r => setTimeout(r, n)), out = [], M = AwsajMagic, S = AwsajPlayer.slides, LIST = /\d, \d.*, |^\d+, \d+$|\d to \d/;
      for (const k of keys) {
        const i = S.findIndex(x => x.querySelector('.answer') && M.slideKey(x) === k); if (i < 0) { out.push([k, 'no slide has this key']); continue; }
        AwsajPlayer.nav.go(i); await wait(500); const x = S[i], look = () => [...x.querySelectorAll('.frame, .sbox')].flatMap(e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height].map(Math.round); }).join(); let was = look(); for (let n = 0, same = 0; n < 40 && same < 4; n++) { await wait(150); const now = look(); same = now === was ? same + 1 : 0; was = now; }      // the key words' colors and the "I can" line come a moment after the slide
        const low = () => { const f = x.querySelector('.frame'); if (!f) return 0; const r = document.createRange(); r.selectNodeContents(f); return r.getBoundingClientRect().bottom; }, low0 = low();
        M.ans.toggle(); await wait(300); const sl = x.getBoundingClientRect(), T = [...x.querySelectorAll('.sbox .mg-a')].filter(e => LIST.test(e.textContent)), bad = [];
        for (const t of T) { const r = document.createRange(); r.selectNodeContents(t); const a = r.getBoundingClientRect(), c = t.parentNode.getBoundingClientRect(); if (a.left < c.left - 1 || a.right > c.right + 1) bad.push('the answers stand out of their box'); if (a.height < 9) bad.push('the answers are too small to read'); }
        const f = x.querySelector('.frame'); if (f && T.length) { const r = document.createRange(); r.selectNodeContents(f); const a = r.getBoundingClientRect(); if (a.right > sl.right - 4 || a.left < sl.left + 4 || a.bottom > Math.max(low0, sl.bottom) + 6) bad.push('the line runs off the slide'); }
        M.ans.toggle(); for (let n = 0; n < 80 && look() !== was; n++) await wait(60); if (look() !== was) bad.push('the slide did not go back as it was'); out.push([k, bad.join('; '), i + 1]);
      }
      return out; }, keys).catch(e => [['', String(e).slice(0, 120)]]);
    R.forEach(([k, bad, n]) => ok(!bad, `${s} slide ${n || ''} ${k}: ${bad}`));
  }
  await b.close(); console.log(`${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
