// Delete my groups (31 Dec 2026): in the set-up (step 4) and in My groups on My Teaching. It asks first with the groups' names,
// Keep them changes nothing, Yes takes every group off, and Home then shows the class with the strand assessment as its step.
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/delete_groups_test.js PORT [shots-dir]
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), PORT = process.argv[2] || 8841, SHOTS = process.argv[3], B = `http://127.0.0.1:${PORT}/`;
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
const G = (id, name, o) => Object.assign({ id, name, path: 'grade', grade: 'G3', pace: 'Priority', color: '#E86A5C', since: '2027-01-03', dom: '', marks: {}, given: {}, moved: {}, keep: {}, stop: {}, ok: {}, strand: '', start: '', follow: '' }, o);
const open = async (b, groups, w = 1440) => { const c = await b.newContext({ viewport: { width: w, height: 900 } });
  await c.addInitScript(s => { window.AWSAJ_TODAY = '2027-01-03'; if (sessionStorage.getItem('dg')) return; sessionStorage.setItem('dg', '1'); localStorage.clear(); localStorage.setItem('awsajSeen', '1'); localStorage.setItem('awsaj_my_teaching_v1', s);
    localStorage.setItem('awsaj_class', JSON.stringify({ name: 'Ms Sara', grades: ['G3'], grade: 'G3', pace: 'Priority', teach: 'grade' })); localStorage.setItem('awsaj_setup_v2', JSON.stringify({ s1: 1, s2: 1, a: 'later', s4: 1, sched: 'grade' })); }, JSON.stringify({ v: 1, name: 'Ms Sara', grades: ['G3'], groups }));
  await c.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' })); const p = await c.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(String(e)));
  await p.goto(B + 'index.html'); await p.waitForSelector('[data-act=opengroups]', { timeout: 30000 }); return p; };
const kept = p => p.evaluate(() => JSON.parse(localStorage.getItem('awsaj_my_teaching_v1')).groups.length);
const shot = (p, n) => SHOTS ? p.screenshot({ path: `${SHOTS}/${n}.png` }) : null;
(async () => { const b = await chromium.launch(), TWO = [G('a', 'Tigers', { marks: { 'x:y': ['t', '2027-01-03'] } }), G('b', 'Lions', { path: 'iv', strand: 'multiplication-division-operations', start: 'G2', follow: 'G3' })];
  await Promise.all([1440, 600].map(async w => { const p = await open(b, TWO, w);
    await p.click('[data-act=opengroups]'); await p.click('[data-act=mygroups]'); await p.waitForSelector('[data-hm2-setup="4"] [data-act=delgroups]'); await p.locator('[data-act=delgroups]').scrollIntoViewIfNeeded(); await shot(p, 'setup-' + w);
    await p.click('[data-act=delgroups]'); const q = await p.textContent('[data-hm2-del=ask] p'); ok(/^Delete Tigers and Lions\? Their 1 lesson marked Taught goes too\. This cannot be undone\./.test(q), w + ': it asks with the names: ' + q); await shot(p, 'ask-' + w);
    ok(await p.evaluate(() => { const r = document.querySelector('[data-hm2-del]').getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth; }), w + ': fits the screen');
    await p.click('[data-act=delgroupsno]'); ok(await kept(p) === 2 && await p.locator('[data-hm2-del=off]').count() === 1, w + ': Keep them changes nothing');
    await p.click('[data-act=delgroups]'); await p.click('[data-act=delgroupsyes]'); await p.waitForTimeout(700); ok(await kept(p) === 0 && await p.locator('[data-hm2-setup]').count() === 0, w + ': Yes deletes them and closes the set-up'); await shot(p, 'home-' + w);
    const read = () => p.evaluate(() => document.querySelector('#maClass').innerText.replace(/\s+/g, ' '));
    let t = await read(); ok(/no groups yet/i.test(t) && /strand assessment/i.test(t) && !/Tigers|Lions/.test(t), w + ': the class with no groups, the strand assessment first: ' + t.slice(0, 200));
    await p.reload(); await p.waitForTimeout(1800); t = await read(); ok(/Continue the set-up/.test(t) && /Lesson/.test(t) && !/Tigers|Lions/.test(t), w + ': after a reload Home shows the class, its lesson and Continue the set-up: ' + t.slice(0, 200));
    await p.click('[data-act=opengroups]').catch(() => { }); await p.waitForTimeout(600); await shot(p, 'groups-' + w); ok(!p.errs.length, w + ': no page errors ' + p.errs); await p.context().close(); }));
  const p = await open(b, TWO); await p.click('[data-nav=track]'); await p.waitForSelector('[data-mt-group]'); await p.click('button:has-text("My groups")'); await p.waitForSelector('[data-mt-dialog=setup] [data-act=delgroups]'); await p.locator('[data-act=delgroups]').scrollIntoViewIfNeeded(); await shot(p, 'mygroups');
  await p.click('[data-act=delgroups]'); await shot(p, 'mygroups-ask'); await p.click('[data-act=delgroupsyes]'); await p.waitForTimeout(600); ok(await kept(p) === 0 && await p.locator('[data-mt-start]').count() === 1 && await p.locator('[data-mt-dialog]').count() === 0, 'My Teaching: deleted, and it offers Set up my groups'); await shot(p, 'teaching');
  await p.click('[data-mt-start]'); await p.waitForSelector('[data-mt-dialog=setup]'); ok(await p.locator('[data-act=delgroups]').count() === 0, 'no groups: no delete button'); ok(!p.errs.length, 'no page errors ' + p.errs);
  await b.close(); console.log(`delete_groups_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0); })().catch(e => { console.log('CRASH', e.message); process.exit(2); });
