// The Print screen (Ana, 28 Dec 2026; lessons/player/printscreen.js): one big screen in 3 steps, 1 Choose, 2 See the pages, 3 Print.
//   python3 -m http.server PORT   (from the repo root), then
//   node lessons/_kit/handoff/team/tests/print_builder_test.js PORT [--shots DIR] [slug ...]
// Default lessons: one PK, one G2, one G5, side by side. Per lesson: the part on screen is the one checked (highlight on), and
// everything is checked with it off; each part prints its own problems and no blank page; the key goes after each part, to the end
// or away; Short and Full teacher words; settings are kept after a reload; the bar's Show or Print; no script errors.
// Dark, iPad and phone sizes: the screen fits and scrolls inside itself.
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const argv = process.argv.slice(2), si = argv.indexOf('--shots'), SHOTS = si >= 0 ? argv.splice(si, 2)[1] : null, PORT = argv.shift();
if (!/^\d+$/.test(PORT || '')) { console.error('usage: print_builder_test.js PORT [--shots DIR] [slug ...]'); process.exit(2); }
const LESSONS = argv.length ? argv : ['pk-1-less', 'g2-add-10s-across-a-100', 'g5-miles-and-kilometres'], NAME = { warm: 'Warm-up', ido: 'I Do', wedo: 'We Do', youdo: 'You Do', exit: 'Exit' };
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };

async function lesson(b, slug) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: SHOTS ? 2 : 1 }); ctx.setDefaultTimeout(30000);
  await ctx.route(/^https?:\/\/(?!localhost)/, r => r.fulfill({ status: 204, body: '' }));
  const p = await ctx.newPage(), errs = [], url = `http://localhost:${PORT}/lessons/${slug}/?layout=aplus&bar=simple#slides`; p.on('pageerror', e => errs.push(e.message));
  const load = async () => { await p.goto('about:blank'); await p.goto(url); await p.waitForSelector('#apHl'); await p.waitForSelector('#partbar .pb-part'); await p.waitForFunction(() => window.AwsajShowPrint); await p.waitForTimeout(600); };
  const ready = () => p.waitForFunction(() => /\d page|Check something/.test((document.querySelector('.pz-print small') || {}).textContent || ''));
  const open = async () => { await p.click('#apHdrPrint'); await ready(); }, tap = async s => { await p.click(s); await ready(); }, close = () => p.keyboard.press('Escape');
  // the pages in the preview: what each one is, its problems, and if anything is on it
  const st = () => p.evaluate(() => { const f = document.querySelector('.pz-doc'), P = f ? [...f.contentDocument.querySelectorAll('.pzp')] : []; return { on: [...document.querySelectorAll('.pz [data-pick].on')].map(x => x.dataset.pick).join(), small: document.querySelector('.pz-print small').textContent,
    tag: [...document.querySelectorAll('.pz-tag')].map(x => x.closest('[data-pick]').dataset.pick).join(), pages: P.map(x => ({ l: x.dataset.label, key: x.dataset.key != null, of: x.dataset.key, blank: x.innerText.trim().length < 25 && !x.querySelector('svg,img,canvas'), q: [...x.querySelectorAll('[data-q]')].map(y => y.dataset.q) })), th: (document.querySelector('.pz-ths') || { contentDocument: { querySelectorAll: () => [] } }).contentDocument.querySelectorAll('.th').length }; });
  await load();
  const parts = await p.evaluate(() => AwsajParts.plan().filter(x => x.idx.length).map(x => x.name)), at = n => p.evaluate(n => AwsajPlayer.nav.go(AwsajParts.plan().find(x => x.name === n).idx[0]), n);
  let all = null;
  for (const k of ['wedo', 'youdo', 'exit', 'ido']) {
    if (!parts.includes(NAME[k])) continue;
    await at(NAME[k]); await open(); const s = await st();
    if (!(await p.$(`[data-pick=${k}]`))) { ok(new RegExp(NAME[k] + ' is only on the slides').test(await p.innerText('.pz-list')) && /youdo/.test(s.on), `${slug}: ${NAME[k]} is not on the sheet, and the screen says so`); await close(); continue; }
    if (k === 'wedo' && SHOTS) await p.screenshot({ path: `${SHOTS}/print-${slug}.png` });
    ok(s.on === k && s.tag === k, `${slug}: ${NAME[k]} on screen is the part checked (${s.on}, ${s.tag})`);
    ok(s.pages.length > 0 && !s.pages.some(x => x.blank), `${slug}: ${NAME[k]} has pages and none is blank (${s.pages.length})`);
    ok(s.pages.some(x => x.key) && s.small === `${s.pages.length} pages, with the key` && s.th === s.pages.length, `${slug}: ${NAME[k]} with its key, the count is right (${s.small}, ${s.th} small pages)`);
    if (k === 'wedo') {
      await tap('[data-sw=key]'); const n = await st(); ok(!n.pages.some(x => x.key) && n.pages.length > 0, `${slug}: Answer key off takes the key out`); await tap('[data-sw=key]');
      await tap('[data-pick=sheet]'); all = await st(); const q = new Set(all.pages.flatMap(x => x.q)); ok(q.size === 0 || s.pages.flatMap(x => x.q).every(x => q.has(x)), `${slug}: the lesson has the We Do problems`);
      ok(s.pages.length < all.pages.length, `${slug}: one part is fewer pages than the lesson (${s.pages.length} of ${all.pages.length})`);
      const hw = await p.$('.t-hw:not([disabled])'); if (hw) { await tap('.t-hw'); const e = (await st()).pages.map(x => +x.key).join(''); ok(/01+0+1+$/.test(e), `${slug}: the key comes after each part (${e})`);
        await tap('[data-seg=keyAt][data-v=end]'); const z = (await st()).pages.map(x => +x.key).join(''); ok(/^0+1+$/.test(z) && z.length === e.length, `${slug}: or all at the end (${z})`); await tap('[data-seg=keyAt][data-v=each]'); }
      await tap('.pz-more'); await tap('[data-pick=sheet]'); if (hw) await tap('.t-hw'); await tap('[data-pick=twl]');
      const words = () => p.evaluate(() => document.querySelector('.pz-doc').contentDocument.body.innerText.length), a = await words(); await tap('[data-seg=words][data-v=full]'); const f = await words(); ok(a > 200 && f > a, `${slug}: teacher words, Short and Full (${a}, ${f})`); await tap('[data-seg=words][data-v=short]');
    }
    await close();
  }
  // each tile alone, with pages
  for (const k of ['slides', 'extra', 'ms', 'hw']) { await p.evaluate(k => AwsajNav.openPrint({ only: k }), k); await ready(); const s = await st(); if (await p.$(`.t-${k}[disabled]`)) { await close(); continue; } ok(s.on === k && s.pages.length > 0 && !s.pages.some(x => x.blank), `${slug}: only ${k} (${s.on}, ${s.pages.length} pages)`); await close(); }
  // highlight off: the whole lesson; kept after a reload
  ok(await p.getAttribute('#apHl', 'aria-pressed') === 'true', `${slug}: highlight starts on`); await p.click('#apHl'); await load(); ok(await p.getAttribute('#apHl', 'aria-pressed') === 'false', `${slug}: highlight off is remembered`);
  await at('We Do'); await open(); const w = await st(); ok(/youdo/.test(w.on) && /,/.test(w.on), `${slug}: highlight off checks the whole lesson (${w.on})`);
  // settings
  await p.click('[data-act=set]'); await p.click('[data-sw=hl]'); await p.click('[data-seg=key][data-v=none]'); await p.click('[data-seg=press][data-v=show]'); await p.click('[data-act=set]'); await close();
  ok(await p.getAttribute('#apHl', 'aria-pressed') === 'true', `${slug}: the setting and the button are one`); await open(); ok(!(await st()).pages.some(x => x.key), `${slug}: Answer key None is kept`); await close();
  // the bar: Show or Print
  if (parts.includes('Homework')) {
    const B = '.pb-part[data-name="Homework"] .pb-name', sec = () => p.evaluate(() => AwsajPlayer.slides[AwsajPlayer.nav.cur()].dataset.sec);
    await at('We Do'); await p.click(B); await p.waitForTimeout(200); ok(!(await p.$('#gpPop')) && await sec() === 'Homework', `${slug}: setting Show: no question`);
    await p.evaluate(() => AwsajPrintSet.put({ press: 'ask' })); await at('We Do'); await p.click(B); ok(await p.locator('#gpPop .gp-b').count() === 2 && await sec() !== 'Homework', `${slug}: Homework asks Show or Print`);
    await p.click('#gpPop .gp-s'); await p.waitForTimeout(200); ok(await sec() === 'Homework', `${slug}: Show goes to it`);
    await at('We Do'); await p.click(B); await p.click('#gpPop .gp-p'); await ready(); ok((await st()).on === 'hw', `${slug}: Print checks only Homework`); await close();
  }
  // print goes to the pages, not the lesson
  await p.evaluate(() => AwsajNav.openPrint({ only: 'sheet' })); await ready(); await p.evaluate(() => { window.print = () => { window.__p = 'lesson'; }; document.querySelector('.pz-doc').contentWindow.print = () => { window.__p = 'pages'; }; document.querySelector('.pz-print').click(); }); ok(await p.evaluate(() => window.__p) === 'pages', `${slug}: Print prints the pages`);
  // sizes and Dark
  for (const [w, h, dark] of [[1366, 768, 1], [1024, 768, 0], [414, 820, 0]]) {
    await p.setViewportSize({ width: w, height: h }); await p.evaluate(d => { document.documentElement.dataset.look = d ? 'dark' : ''; }, dark); await p.waitForTimeout(250);
    const g = await p.evaluate(() => { const B = document.getElementById('navPrintBox'), r = B.getBoundingClientRect(), P = B.querySelector('.pz-print'); P.scrollIntoView({ block: 'nearest' }); const q = P.getBoundingClientRect(), c = getComputedStyle(B.querySelector('.pz-2 h3')); return { in: r.left >= -1 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1, side: B.scrollWidth <= B.clientWidth + 1, print: q.top >= r.top && q.bottom <= r.bottom + 1 && q.right <= innerWidth, small: [...B.querySelectorAll('.pz-t,.pz-s,.pz-print')].filter(e => e.offsetHeight && e.getBoundingClientRect().height < 40).length, col: c.color }; });
    ok(g.in && g.side && g.print && !g.small, `${slug} ${w}x${h}${dark ? ' dark' : ''}: fits, Print can be reached, big buttons ${JSON.stringify(g)}`);
    if (SHOTS) await p.screenshot({ path: `${SHOTS}/print-${slug}-${w}${dark ? '-dark' : ''}.png` });
  }
  ok(!errs.length, `${slug}: no script errors: ${errs.join(' | ').slice(0, 300)}`); await ctx.close();
}
(async () => { const t = Date.now(), b = await chromium.launch(); await Promise.all(LESSONS.map(s => lesson(b, s).catch(e => ok(false, s + ': ' + e.message.slice(0, 300))))); await b.close(); console.log(`print_builder_test: ${pass} passed, ${fail} failed (${Math.round((Date.now() - t) / 1000)} s)`); process.exit(fail ? 1 : 0); })();
