/* Show answer finishes the picture and rings the right choice (Tim, 25 Dec): lessons/player/showpic/<grade>.json, made by
   lessons/_kit/show_pics/build_show_pics.js, drawn by lessons/player/showpic.js. For each slide in those files:
   - its key still belongs to a slide of the lesson (a changed slide or picture has a new key: run the build script)
   - Show answer draws the picture, rings the right choices and crosses out the ones to cross out
   - a second press takes all of it away and gives the picture its own size back
     python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/show_pics_test.js PORT [every=N | part=1/3 | only=slug,..]
   every=N looks at one lesson in N (default 12, under a minute); part=1/3 looks at a third of all the lessons */
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), fs = require('fs'), path = require('path');
const A = process.argv.slice(2), PORT = +(A.find(a => /^\d+$/.test(a)) || 8773), arg = k => (A.find(a => a.startsWith(k + '=')) || '').split('=')[1];
const LES = path.join(__dirname, '../../../..'), DIR = path.join(LES, 'player/showpic'), D = Object.assign({}, ...fs.readdirSync(DIR).map(f => JSON.parse(fs.readFileSync(path.join(DIR, f), 'utf8'))));
const only = (arg('only') || '').split(',').filter(Boolean), [part, of] = (arg('part') || '1/1').split('/').map(Number), every = +(arg('every') || (arg('part') ? 1 : 12));
const slugs = {};
for (const s of fs.readdirSync(LES)) { const f = path.join(LES, s, 'index.html'); if (!/^(pk|k|g\d)/.test(s) || !fs.existsSync(f)) continue; const m = /window\.LESSON\s*=\s*\{"id":\s*"([^"]+)"/.exec(fs.readFileSync(f, 'utf8')); if (m && D[m[1]]) slugs[m[1]] = s; }
let passes = 0, fails = 0; const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
(async () => {
  for (const id in D) if (!slugs[id]) ok(false, `${id}: no lesson has this id`);
  const L = Object.keys(slugs).filter((id, i) => only.length ? only.includes(slugs[id]) : i % every === 0 && Math.floor(i / every) % of === part - 1), b = await chromium.launch(); let n = 0;
  const NEED = /\/(player|magic|showpic|nav|tools|databundles|lucide|homework)\.js/;
  await Promise.all([0, 1, 2].map(async () => {
    const cx = await b.newContext({ viewport: { width: 1440, height: 900 }, serviceWorkers: 'block' });
    for (let id; (id = L[n++]);) {
      const p = await cx.newPage(), s = slugs[id], errs = [];
      p.on('pageerror', e => errs.push(String(e).slice(0, 120)));
      await p.route(/player\/.*\.js(\?|$)|pdf\.min/, r => NEED.test(r.request().url()) ? r.continue() : r.abort());
      try {
        await p.goto(`http://127.0.0.1:${PORT}/lessons/${s}/?layout=aplus&bar=simple`, { timeout: 60000 });
        await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.slides && AwsajPlayer.nav && window.AwsajMagic && window.AwsajShowPic && AwsajShowPic.data(), null, { timeout: 20000 });
        const R = await p.evaluate(async d => {
          const M = AwsajMagic, P = AwsajShowPic, S = AwsajPlayer.slides, out = [], at = {}, look = x => P.pics(x).map(v => [v.getAttribute('viewBox'), v.getAttribute('style')]).join('|');
          S.forEach((x, i) => { if (!x.querySelector('.answer')) return; const k = M.slideKey(x) + '.' + P.hash(x); if (d[k]) (at[k] = at[k] || []).push(i); });
          for (const k in d) { const e = d[k]; if (!at[k]) { out.push(`${k} no slide has this key`); continue; }
            for (const i of at[k]) { AwsajPlayer.nav.go(i); await new Promise(r => setTimeout(r, 30)); const x = S[i], was = look(x), say = t => out.push(`slide ${i + 1}: ${t}`);
              M.ans.toggle();
              if (!!(e.m || (e.q || []).some(Boolean)) !== !!x.querySelector('g[data-mg="pic"]')) say('the finished picture is ' + (e.m ? 'missing' : 'there, but it has none'));
              const on = c => P.choices(x).map((q, j) => q.classList.contains(c) ? j : -1).filter(j => j >= 0);
              if ((e.p || []).some(j => !on('mg-pick').includes(j))) say(`rings ${on('mg-pick')}, should ring ${e.p}`);
              if (e.x && on('mg-out').join() !== e.x.join()) say(`crosses out ${on('mg-out')}, should cross out ${e.x}`);
              M.ans.toggle();
              if (x.querySelector('g[data-mg="pic"], .mg-pick, .mg-out, .mg-a')) say('not all hidden again');
              if (look(x) !== was) say('the picture does not get its own size back'); } }
          return out; }, D[id]);
        ok(!R.length, `${s}: ${R.join('; ')}`); ok(!errs.length, `${s}: ${errs[0]}`);
      } catch (e) { ok(false, `${s}: ${String(e).slice(0, 120)}`); }
      await p.close();
    }
  }));
  await b.close(); console.log(`show_pics_test: ${L.length} lessons, ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
