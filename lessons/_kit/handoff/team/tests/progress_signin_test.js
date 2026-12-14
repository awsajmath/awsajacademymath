// The Progress sign-in and database save (Tim, 14 Dec): first name + last initial (one letter) + class + 4-digit PIN.
//   node -r <route preload> lessons/_kit/handoff/team/tests/progress_signin_test.js PORT   (Node 22+)
// The tracker's routes (tracker/progress.js) run here in the test, on a stand-in database, behind the real guard.
//  - not signed in: "Saved on this computer only" + Sign in to save
//  - the last initial box keeps one letter ("M." becomes "M"); the PIN box keeps 4 digits
//  - a new name asks for the PIN again, then greets "Hello, Tim"; groups already on the computer are all saved and listed
//  - a mark is sent to the database; a second computer signs in and sees the same groups and marks
//  - a wrong PIN says so and shows "Forgot your PIN?"; the admin resets it; the next PIN typed twice becomes theirs
//  - sign out clears the computer
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW); const path = require('path'), url = require('url');
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841), B = `http://127.0.0.1:${PORT}/`;
const T = path.join(__dirname, '../../../../../tracker/');
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
(async () => {
  const { handleProgress } = await import(url.pathToFileURL(T + 'progress.js')), { refuseStudentFields } = await import(url.pathToFileURL(T + 'student_guard.js'));
  const env = { DB: require(T + 'test/d1_fake.cjs').fakeD1() }; let refusedByGuard = 0;
  const api = async r => { const q = r.request(), mk = () => new Request(q.url(), { method: q.method(), headers: q.headers(), body: q.postData() || undefined });
    let res = q.method() === 'OPTIONS' ? null : await refuseStudentFields(mk()); if (res) refusedByGuard++; else res = await handleProgress(mk(), env);
    const h = {}; res.headers.forEach((v, k) => h[k] = v); h['access-control-allow-origin'] = '*';
    r.fulfill({ status: res.status, headers: h, body: await res.text() }); };
  const b = await chromium.launch(); const errs = [];
  const open = async () => { const ctx = await b.newContext({ viewport: { width: 1366, height: 950 } }); await ctx.route('https://awsaj-math-tracker-api.tjm-my-worker.workers.dev/api/progress/**', api);
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(String(e))); await p.goto(B + 'index.html#progress'); await p.waitForSelector('[data-pg-page]'); await p.waitForTimeout(1500); return p; };
  const fill = async (p, o) => { for (const k of Object.keys(o)) { await p.fill(`[data-pg-si=${k}]`, ''); await p.locator(`[data-pg-si=${k}]`).pressSequentially(o[k]); } };
  const store = p => p.evaluate(() => JSON.parse(localStorage.getItem('awsaj_class_progress_v1') || 'null'));
  // ---- computer 1: a group made before signing in
  const p = await open();
  await p.evaluate(() => { const P = AwsajProgress; const c = P.addClass('Tigers', { grade: 'G3' }); P.mark(c, 'g3-understand-the-whole', true); }); await p.waitForTimeout(300);
  ok(/Saved on this computer only/.test(await p.textContent('.pg-sign')), 'not signed in: saved on this computer only');
  await p.click('[data-pg-signin]'); await p.waitForSelector('[data-pg-signbox]');
  await fill(p, { first: 'Tim', initial: 'M.', klass: '5T', pin: '48219' });
  ok(await p.inputValue('[data-pg-si=initial]') === 'M', 'the last initial keeps one letter: "M." becomes "M"');
  await fill(p, { initial: 'mi' }); ok(await p.inputValue('[data-pg-si=initial]') === 'M', 'a second letter is not taken');
  ok(await p.inputValue('[data-pg-si=pin]') === '4821', 'the PIN keeps 4 digits');
  await p.click('[data-pg-si-go]'); await p.waitForSelector('[data-pg-si-new=new]');
  ok(true, 'a new name asks for the PIN again');
  await fill(p, { again: '4800' }); await p.click('[data-pg-si-go]'); await p.waitForSelector('[data-pg-si-err]');
  ok(/not the same/.test(await p.textContent('[data-pg-si-err]')), 'two different PINs: it says so');
  await fill(p, { again: '4821' }); await p.click('[data-pg-si-go]'); await p.waitForSelector('[data-pg-savedbox]');
  ok(/Hello, Tim/.test(await p.textContent('[data-pg-savedbox]')) && /Tigers/.test(await p.textContent('[data-pg-savedbox]')), 'the groups on this computer are saved and listed');
  await p.click('[data-pg-savedbox] .pri'); await p.waitForTimeout(1500);
  ok(/^Hello, Tim/.test((await p.textContent('[data-pg-hello]')).trim()), 'the page says Hello, Tim');
  ok(!/5T/.test(await p.textContent('[data-pg-hello]')), 'the greeting does not show the class');
  ok(/Saved/.test(await p.textContent('[data-pg-sync]')), 'it says Saved');
  // ---- computer 2: the same sign-in
  const q = await open();
  ok(await q.locator('[data-pg-empty]').count() === 1, 'computer 2 starts empty');
  await q.click('[data-pg-signin]'); await fill(q, { first: 'tim', initial: 'm', klass: '5t', pin: '1111' }); await q.click('[data-pg-si-go]'); await q.waitForSelector('[data-pg-si-err]');
  ok(/not right/.test(await q.textContent('[data-pg-si-err]')) && /Forgot your PIN/.test(await q.textContent('[data-pg-signbox]')), 'a wrong PIN says so and shows Forgot your PIN?');
  await fill(q, { pin: '4821' }); await q.click('[data-pg-si-go]'); await q.waitForSelector('[data-pg-hello]'); await q.waitForTimeout(500);
  let s = await store(q);
  ok(s.classes.length === 1 && s.classes[0].name === 'Tigers' && s.marks[s.classes[0].id]['g3-understand-the-whole'], 'computer 2 has the same group and its mark');
  ok(await q.locator('[data-pg-savedbox]').count() === 0, 'nothing was on computer 2, so no saved box');
  await q.evaluate(() => { const P = AwsajProgress; P.mark(P.current(), 'g3-count-the-whole', true); P.addClass('Blue group', {}); }); await q.waitForTimeout(1800);
  await p.evaluate(() => AwsajProgress.sync.pull()); await p.waitForTimeout(800);
  s = await store(p);
  ok(s.classes.length === 2 && s.marks[s.classes[0].id]['g3-count-the-whole'], 'computer 1 gets the new mark and the new group');
  // both change at once: nothing is lost
  await p.evaluate(() => { const P = AwsajProgress; P.mark(P.classes()[0].id, 'g3-a', true); }); await q.evaluate(() => { const P = AwsajProgress; P.mark(P.classes()[0].id, 'g3-b', true); });
  await p.waitForTimeout(2500); await p.evaluate(() => AwsajProgress.sync.pull()); await q.evaluate(() => AwsajProgress.sync.pull()); await p.waitForTimeout(1500);
  const a = await store(p), c = await store(q), id = a.classes[0].id;
  ok(a.marks[id]['g3-a'] && a.marks[id]['g3-b'] && c.marks[id]['g3-a'] && c.marks[id]['g3-b'], 'two computers mark at the same time: both marks stay on both');
  // ---- admin: reset a PIN
  const r = await open(); await r.click('[data-pg-signin]'); await fill(r, { first: 'Sara', initial: 'A', klass: '3B', pin: '1234' }); await r.click('[data-pg-si-go]'); await r.waitForSelector('[data-pg-si-new]');
  await fill(r, { again: '1234' }); await r.click('[data-pg-si-go]'); await r.waitForSelector('[data-pg-hello]'); await r.waitForTimeout(1500);
  ok((await store(r)).classes[0].name === '3B', 'a new teacher with no groups gets a first group named after their class');
  ok(await r.locator('[data-pg-admin]').count() === 0, 'Sara does not see Teacher sign-ins');
  await p.click('[data-pg-admin]'); await p.waitForSelector('[data-pg-teacher]');
  ok(await p.locator('[data-pg-teacher]').count() === 2, 'the admin sees 2 sign-ins');
  await p.click('[data-pg-reset="sara|a|3b"]'); await p.waitForSelector('.pg-reset'); ok(true, 'Reset PIN pressed for Sara A');
  await p.click('[data-pg-adminbox] .pg-bt .pri');
  await r.evaluate(() => AwsajProgress.sync.pull()); await r.waitForSelector('[data-pg-signin]');
  ok((await store(r)).classes.length === 1, 'after the reset Sara is signed out but her group is still on her computer');
  await r.click('[data-pg-signin]'); await fill(r, { first: 'Sara', initial: 'A', klass: '3B', pin: '7777' }); await r.click('[data-pg-si-go]'); await r.waitForSelector('[data-pg-si-new=reset]');
  await fill(r, { again: '7777' }); await r.click('[data-pg-si-go]'); await r.waitForSelector('[data-pg-hello]'); await r.waitForTimeout(600);
  ok((await store(r)).classes.length === 1, 'the new PIN is hers and her group is not doubled');
  // ---- sign out
  await q.click('[data-pg-signout]'); await q.waitForSelector('[data-pg-empty]');
  ok((await store(q)) === null, 'sign out clears the computer');
  ok(refusedByGuard === 0, 'the student-data guard refused nothing (' + refusedByGuard + ')');
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 2).join(' | '));
  await b.close(); console.log(`progress_signin_test: ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})().catch(e => { console.log('CRASH', e); process.exit(1); });
