/* Show answer fills every empty space (Tim, 23 Dec): lessons/player/show_answers.json holds the checked values of the part-whole
   circles, table boxes, fraction boxes and blanks of each slide with an answer line, {lesson id: {slide key: [values] or
   {v: [values], at: {shape number: value}}}} (magic.js fillLine). For each slide of the list:
   - its key still belongs to a slide (the key is made from the slide's words and answer: a changed problem needs a new entry,
     AwsajMagic.slideKey(section) gives it) and it has as many values as the slide has spaces
   - Show answer fills every space that has a value, in red, and a second press takes all of them away
     python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/show_answers_test.js PORT [every=N | part=1/2]
   every=N looks at one lesson in N (default 12); every=1 at all 636 (two parts side by side, about 5 minutes each) */
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), fs = require('fs'), path = require('path');
const A = process.argv.slice(2), PORT = +(A.find(a => /^\d+$/.test(a)) || 8773), arg = k => (A.find(a => a.startsWith(k + '=')) || '').split('=')[1];
const LES = path.join(__dirname, '../../../..'), D = JSON.parse(fs.readFileSync(path.join(LES, 'player/show_answers.json'), 'utf8'));
const only = (arg('only') || '').split(',').filter(Boolean), [part, of] = (arg('part') || '1/1').split('/').map(Number), every = +(arg('every') || (arg('part') ? 1 : 12));
const slugs = {};
for (const s of fs.readdirSync(LES)) { const f = path.join(LES, s, 'index.html'); if (!fs.existsSync(f)) continue; const m = /window\.LESSON\s*=\s*\{"id":\s*"([^"]+)"/.exec(fs.readFileSync(f, 'utf8')); if (m && D[m[1]]) slugs[m[1]] = s; }
let passes = 0, fails = 0; const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
(async () => {
  for (const id in D) if (!slugs[id]) ok(false, `${id}: no lesson has this id`);
  const L = Object.keys(slugs).filter((id, i) => only.length ? only.includes(slugs[id]) : i % every === 0 && Math.floor(i / every) % of === part - 1), b = await chromium.launch(); let n = 0;
  const NEED = /\/(player|magic|nav|tools|databundles|lucide|homework)\.js/;
  await Promise.all([0, 1].map(async () => {
    const cx = await b.newContext({ viewport: { width: 1440, height: 900 }, serviceWorkers: 'block' });
    for (let id; (id = L[n++]);) {
      const p = await cx.newPage(), s = slugs[id]; const errs = [];
      p.on('pageerror', e => errs.push(String(e).slice(0, 120)));
      await p.route(/player\/.*\.js(\?|$)|pdf\.min/, r => NEED.test(r.request().url()) ? r.continue() : r.abort());
      try {
        const w = p.waitForResponse(/show_answers\.json/, { timeout: 30000 }).catch(() => 0);
        await p.goto(`http://127.0.0.1:${PORT}/lessons/${s}/?layout=aplus&bar=simple`, { timeout: 60000 }); await w;
        await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.slides && AwsajPlayer.nav && window.AwsajMagic, null, { timeout: 20000 }); await p.waitForTimeout(60);
        const R = await p.evaluate(async d => { const M = AwsajMagic, S = AwsajPlayer.slides, out = [], at = {}; S.forEach((x, i) => { const k = M.slideKey(x); if (x.querySelector('.answer') && d[k]) (at[k] = at[k] || []).push(i); });
          const filled = x => M.slotsIn(x).concat(M.shapesIn(x)).filter((e, i, a) => a.indexOf(e) === i && e.hasAttribute('data-mg-rev'));
          for (const k in d) { const v = Array.isArray(d[k]) ? d[k] : d[k].v, more = Object.keys(d[k].at || {}).length, want = v.filter(x => x !== '').length + more; if (!at[k]) { out.push([k, 'no slide has this key']); continue; }
            for (const i of at[k]) { AwsajPlayer.nav.go(i); await new Promise(r => setTimeout(r, 30)); const x = S[i], n = M.slotsIn(x).length; if (n !== v.length) { out.push([k, `slide ${i + 1}: ${v.length} values, ${n} spaces`]); continue; }
              M.ans.toggle(); const f = filled(x); if (f.length !== want) out.push([k, `slide ${i + 1}: ${f.length} filled, ${want} values`]); M.ans.toggle(); if (filled(x).length || x.querySelector('.mg-a')) out.push([k, `slide ${i + 1}: not all hidden again`]); } }
          return out; }, D[id]);
        ok(!R.length, `${s}: ${R.map(r => r.join(' ')).join('; ')}`); ok(!errs.length, `${s}: ${errs[0]}`);
      } catch (e) { ok(false, `${s}: ${String(e).slice(0, 120)}`); }
      await p.close();
    }
  }));
  await b.close(); console.log(`show_answers_test: ${L.length} lessons, ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
