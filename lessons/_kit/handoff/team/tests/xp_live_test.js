// S03 A (Tim, 23 Dec): the Extra Practice button is live for every lesson that has Extra Practice and opens the lesson at its
// first Extra Practice slide (lessons/<slug>/#extra). home/xp_index.json is made from the lesson folders
// (lessons/_kit/build_xp_index.py, publish.py --write); a lesson missing from a stale list is checked in its folder.
// S11 A (Tim, 23 Dec): the footer "feedback inbox (Tim only)" link shows only when this browser is signed in as Tim
// (localStorage awsaj_trk, the sign-in lessons/feedback.html saves).
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/xp_live_test.js PORT
'use strict';
require('./teacher_view.js');
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const PORT = process.argv[2] || '8741', BASE = `http://127.0.0.1:${PORT}/`;
const ROOT = path.resolve(__dirname, '../../../../..');
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const LESSON = 'lessons/g3-find-the-rule-in-an-input-output-table/';   // one of the 18 lessons PR 139 added (slide 25 of 29)
const SEL = `[data-xp-lesson="${LESSON}"]`;

async function grade3(b, stale) {
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  if (stale) await ctx.route('**/home/xp_index.json', r => r.fulfill({ contentType: 'application/json',
    body: JSON.stringify({ xp: JSON.parse(fs.readFileSync(path.join(ROOT, 'home/xp_index.json'), 'utf8')).xp.filter(s => !LESSON.includes(s)) }) }));
  const p = await ctx.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message));
  await p.goto(BASE + 'index.html'); await p.waitForTimeout(2500);
  await p.locator('button:has-text("Grade 3")').first().click();
  await p.waitForSelector(SEL, { timeout: 20000 }); await p.waitForSelector(`a${SEL}`, { timeout: 10000 }).catch(() => {});
  return p;
}

(async () => {
  // the list is made from the folders: up to date, and every lesson folder with extra.html / extra.pdf is on it
  let fresh = true; try { execFileSync('python3', [path.join(ROOT, 'lessons/_kit/build_xp_index.py'), '--check']); } catch (e) { fresh = false; }
  ok(fresh, 'home/xp_index.json is up to date with the lesson folders (run lessons/_kit/build_xp_index.py)');
  const xp = new Set(JSON.parse(fs.readFileSync(path.join(ROOT, 'home/xp_index.json'), 'utf8')).xp);
  const dirs = fs.readdirSync(path.join(ROOT, 'lessons')).filter(s => fs.existsSync(path.join(ROOT, 'lessons', s, 'index.html')) &&
    (fs.existsSync(path.join(ROOT, 'lessons', s, 'extra.html')) || fs.existsSync(path.join(ROOT, 'lessons', s, 'extra.pdf'))));
  const missing = dirs.filter(s => !xp.has(s));
  ok(dirs.length > 900 && !missing.length, `every lesson with Extra Practice is on the list (${dirs.length}; missing ${missing.slice(0, 5)})`);

  const b = await chromium.launch();
  // every lesson the site lists: none says "coming" while its folder has Extra Practice
  let p = await grade3(b, false);
  const r = await p.evaluate(async () => {
    const paths = new Set(Object.values(CUSTOM_LESSONS).map(v => v && v.path).filter(x => x && !/mixed-review/.test(x)));      // a mixed review day has no Extra Practice of its own, and no button for it
    const res = await Promise.all([...paths].map(x => maXpHas(x).then(on => [x, on])));
    return { n: res.length, off: res.filter(x => !x[1]).map(x => x[0]) };
  });
  ok(r.n > 900 && !r.off.length, `no lesson shows "Extra Practice · coming" (${r.n} lessons; coming: ${r.off.slice(0, 5)})`);
  const a = await p.$eval(SEL, e => ({ tag: e.tagName, href: e.getAttribute('href'), txt: e.textContent.trim() }));
  ok(a.tag === 'A' && a.href === LESSON + '#extra' && /^Extra( Practice)?$/.test(a.txt), 'Grade 3 row: Extra Practice is live and opens ' + LESSON + '#extra ' + JSON.stringify(a));
  ok(!p.errs.length, 'errors ' + p.errs);
  await p.context().close();

  // a stale list: the button checks the lesson folder and still turns live
  p = await grade3(b, true);
  const s = await p.$eval(SEL, e => e.tagName + ' ' + e.getAttribute('href'));
  ok(s === 'A ' + LESSON + '#extra', 'a lesson missing from a stale list is checked in its folder and turns live: ' + s);
  await p.context().close();

  // #extra opens the lesson at its first Extra Practice slide
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  p = await ctx.newPage(); await p.goto(BASE + LESSON + '#extra'); await p.waitForTimeout(3500);
  const at = await p.evaluate(() => { const s = [...document.querySelectorAll('#stage section')], i = s.findIndex(x => x.getBoundingClientRect().width > 0 && getComputedStyle(x).display !== 'none');
    return { i: i + 1, n: s.length, bar: ((s[i] && s[i].querySelector('.bar')) || {}).textContent || '' }; });
  ok(at.i === 25 && /Extra Practice/.test(at.bar), `#extra opens the lesson at its first Extra Practice slide (slide ${at.i} of ${at.n})`);
  await ctx.close();

  // S11: the footer inbox link shows only for Tim's sign-in, and goes when the sign-in is removed in another tab
  for (const [who, trk, want] of [['not signed in', null, false], ['another teacher', { token: 't', teacher: { id: 4 } }, false], ['Tim', { token: 't', teacher: { id: 1 } }, true]]) {
    const c = await b.newContext({ viewport: { width: 1440, height: 900 } });
    await c.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    if (trk) await c.addInitScript(v => { if (!sessionStorage.getItem('xpt')) { sessionStorage.setItem('xpt', '1'); localStorage.setItem('awsaj_trk', v); } }, JSON.stringify(trk));
    const q = await c.newPage(); await q.goto(BASE + 'index.html'); await q.waitForTimeout(1500);
    const v = await q.evaluate(() => { const e = document.getElementById('fbInbox'); return !!e && !e.hidden && e.offsetHeight > 0; });
    ok(v === want, `footer "feedback inbox (Tim only)": ${want ? 'shown' : 'hidden'} when ${who}`);
    if (want) {
      const q2 = await c.newPage(); await q2.goto(BASE + 'index.html'); await q2.evaluate(() => localStorage.removeItem('awsaj_trk')); await q.waitForTimeout(400);
      ok(await q.evaluate(() => document.getElementById('fbInbox').hidden), 'the link goes when Tim signs out in another tab');
    }
    await c.close();
  }
  await b.close();
  console.log(`xp_live_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})().catch(e => { console.log('CRASH', e.message); process.exit(2); });
