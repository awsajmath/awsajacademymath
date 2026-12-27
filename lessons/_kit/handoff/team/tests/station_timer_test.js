// Station timer in the lesson player (Tim, 5 Dec; SPED_ELL_DECISIONS.md "Stations timing"; lessons/player/stationtimer.js).
// The same timer as the Stations page (home/stations.js): one shared script, one state in localStorage kept by the
// round's absolute end time. Checks: start on the Stations page, the player shows the same time (within 2 s); it keeps
// running across slide, view (Slides / PDF) and page changes (the paper player, a reload); time up and round 2 with a
// fake clock; Close hides it and time up brings it back; the full-screen link's new tab (a fresh browser profile)
// carries it in the URL; the chip and its panel never overlap the slide card at 1366 x 768 and 1920 x 1080; 44 px
// targets, AA contrast, no sound, no em dashes.
//   node lessons/_kit/handoff/team/tests/station_timer_test.js PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../../../..');
const PORT = +(process.argv[2] || 8977), B = `http://localhost:${PORT}`;
const SLUG = 'g2-add-two-numbers-across-a-10';
const LESSON = `${B}/lessons/${SLUG}/index.html`;
const PAPER = `${B}/lessons/paper/?src=${encodeURIComponent(`lessons/papers/${SLUG}/homework-core.json`)}&back=${encodeURIComponent(`lessons/${SLUG}/`)}`;
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const ready = p => p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav && window.AwsajStationTimer && document.getElementById('stChip') && document.getElementById('stChip').isConnected, null, { timeout: 30000 });
const left = p => p.evaluate(() => AwsajStationTimer.state().left);
const chipSec = p => p.evaluate(() => { const t = (document.querySelector('#stChip .st-c-t') || {}).textContent || ''; const m = /^(\d+):(\d\d)$/.exec(t); return m ? +m[1] * 60 + +m[2] : null; });
const overlap = (a, b) => a && b && a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 1 && b.top < a.bottom - 1;
const rect = (p, sel) => p.evaluate(s => { const e = document.querySelector(s); if (!e || !e.getClientRects().length) return null; const r = e.getBoundingClientRect(); return { left: r.left, right: r.right, top: r.top, bottom: r.bottom, w: r.width, h: r.height }; }, sel);
// the slide card: the stage, or in the PDF view the sheet pages in view
const card = p => p.evaluate(() => {
  if (AwsajPlayer.nav.mode() === 'sheet') {
    const rs = AwsajPlayer.sheetPages().map(x => x.el.getBoundingClientRect()).filter(r => r.width && r.bottom > 0 && r.top < innerHeight);
    return rs.length ? { left: Math.min(...rs.map(r => r.left)), right: Math.max(...rs.map(r => r.right)), top: Math.max(0, Math.min(...rs.map(r => r.top))), bottom: Math.min(innerHeight, Math.max(...rs.map(r => r.bottom))) } : null;
  }
  const r = document.getElementById('stage').getBoundingClientRect(); return { left: r.left, right: r.right, top: r.top, bottom: r.bottom };
});
// WCAG contrast of an element's text on its own background
const contrast = (p, sel) => p.evaluate(s => {
  const e = document.querySelector(s); if (!e) return 0;
  const rgb = c => (c.match(/[\d.]+/g) || []).slice(0, 3).map(Number);
  const lum = c => { const [r, g, b] = rgb(c).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  let bg = 'rgb(255,255,255)'; for (let x = e; x; x = x.parentElement) { const c = getComputedStyle(x).backgroundColor; if (c && !/rgba\(0, 0, 0, 0\)|transparent/.test(c)) { bg = c; break; } }
  const a = lum(getComputedStyle(e).color), b = lum(bg); return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
}, sel);
async function newPage(ctx, errs) { const p = await ctx.newPage(); p.on('pageerror', e => errs.push(e.message)); return p; }
// a long wait: the clock jumps to 2 s before the end and then plays (playing every frame of 14 minutes takes too long)
const ff = async (p, ms) => { await p.clock.fastForward(ms - 2000); await p.clock.runFor(2000); };
// with a fake clock the page's own timers only move when the clock does
async function fakeWait(p, fn, ms) { for (let i = 0; i < (ms || 30000) / 200; i++) { if (await p.evaluate(fn).catch(() => false)) return true; await p.clock.runFor(200); } return false; }

(async () => {
  const b = await chromium.launch();
  const errs = [];

  // ---------- the shared script: one copy, loaded by the Stations page and the player
  {
    const idx = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8'), st = fs.readFileSync(path.join(ROOT, 'home/stations.js'), 'utf8');
    const src = fs.readFileSync(path.join(ROOT, 'lessons/player/stationtimer.js'), 'utf8'), pl = fs.readFileSync(path.join(ROOT, 'lessons/player/player.js'), 'utf8');
    ok(/<script src="lessons\/player\/stationtimer\.js"><\/script><script src="home\/stations\.js">/.test(idx), 'index.html loads the shared timer before home/stations.js');
    ok(/stationtimer\.js/.test(pl), 'the player loads the shared timer (player.js)');
    ok(/AwsajStationTimer/.test(st) && !/endAt|clearInterval\(tick|setT\(function \(x\)/.test(st), 'home/stations.js uses the shared timer and has no timer of its own');
    ok(/AudioContext/.test(src) && !/new Audio\(|speechSynthesis|<audio|\.mp3|\.wav/.test(src), 'the sound is made in the page (Web Audio), no sound files');
    ok(!/\u2014/.test(src) && !/\bTA\b/.test(src), 'no em dashes, no "TA"');
  }

  // ---------- real clock: start on the Stations page, the player shows the same round
  {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
    const s = await newPage(ctx, errs);
    await s.goto(`${B}/index.html#stations=lessons/${SLUG}/`); await s.waitForSelector('#maStations [data-sx-act=start]', { timeout: 30000 });
    await s.click('#maStations [data-sx-act=start]'); await s.waitForTimeout(3000);
    const sx = await s.evaluate(() => document.querySelector('[data-sx-clock]').dataset.sxClock);
    ok(sx === 'run', 'Stations page: Start runs the round ' + sx);
    const p = await newPage(ctx, errs);
    await p.goto(`${LESSON}?layout=aplus&bar=simple#slide=3`); await ready(p);
    await p.waitForFunction(() => document.getElementById('stChip').dataset.st === 'run', null, { timeout: 10000 }).catch(() => { });
    ok(await p.evaluate(() => document.getElementById('stChip').dataset.st) === 'run', 'player: the chip shows the running round without a tap');
    const [a1, a2] = [await left(s), await left(p)];
    ok(Math.abs(a1 - a2) < 2 && a2 < 13 * 60 - 2, `player: the same time left as the Stations page within 2 s (${a1.toFixed(1)} / ${a2.toFixed(1)})`);
    const stTxt = await s.evaluate(() => document.querySelector('.sx-time').textContent), cs = await chipSec(p);
    const sSec = (m => m ? +m[1] * 60 + +m[2] : -99)(/^(\d+):(\d\d)$/.exec(stTxt));
    ok(cs != null && Math.abs(cs - sSec) <= 2, `player chip shows the same time as the Stations page (${cs} s / ${stTxt})`);
    ok(await p.evaluate(() => /Round 1/.test(document.getElementById('stChip').textContent)), 'the chip says the round');
    // slide, view and page changes: still running, no drift
    await p.evaluate(() => AwsajPlayer.nav.go(8)); await p.waitForTimeout(800);
    ok(await p.evaluate(() => document.getElementById('stChip').dataset.st === 'run' && document.getElementById('stChip').isConnected), 'another slide: still running');
    await p.evaluate(() => AwsajPlayer.setMode('sheet')); await p.waitForTimeout(2500);
    ok(await p.evaluate(() => AwsajPlayer.nav.mode() === 'sheet' && document.getElementById('stChip').dataset.st === 'run' && document.getElementById('stChip').getClientRects().length > 0), 'the PDF view: still running and shown');
    await p.evaluate(() => AwsajPlayer.setMode('slides')); await p.waitForTimeout(800);
    ok(await p.evaluate(() => document.getElementById('stChip').dataset.st === 'run'), 'back to Slides: still running');
    await p.reload(); await ready(p); await p.waitForTimeout(600);
    let d = Math.abs(await left(s) - await left(p));
    ok(await p.evaluate(() => document.getElementById('stChip').dataset.st === 'run') && d < 2, `a reload: the same running round (${d.toFixed(2)} s apart)`);
    const pp = await newPage(ctx, errs);
    await pp.goto(PAPER + '&layout=aplus&bar=simple'); await ready(pp); await pp.waitForTimeout(800);
    d = Math.abs(await left(s) - await left(pp));
    ok(await pp.evaluate(() => document.getElementById('stChip').dataset.st === 'run') && d < 2, `the paper player: the same running round (${d.toFixed(2)} s apart)`);
    await pp.evaluate(() => AwsajPlayer.nav.go(3)); await pp.waitForTimeout(500);
    ok(await pp.evaluate(() => document.getElementById('stChip').dataset.st === 'run'), 'the paper player, another slide: still running');
    // pause in the player: the Stations page pauses too
    await p.click('#stChip'); await p.waitForSelector('#stPanel:not([hidden])');
    await p.click('#stPanel [data-st-act=pause]'); await p.waitForTimeout(1200);
    ok(await s.evaluate(() => document.querySelector('[data-sx-clock]').dataset.sxClock) === 'stop' && await p.evaluate(() => document.getElementById('stChip').dataset.st) === 'pause', 'Pause in the player pauses the Stations page too');
    const l1 = await left(s); await p.waitForTimeout(1500);
    ok(Math.abs(await left(s) - l1) < 0.05, 'paused: the time stands still');
    await p.click('#stPanel [data-st-act=start]'); await p.waitForTimeout(800);
    ok(await s.evaluate(() => document.querySelector('[data-sx-clock]').dataset.sxClock) === 'run', 'Start in the player runs the Stations page too');
    // the full-screen link: the toolbar's Full screen opens a new tab whose URL carries the timer
    await p.evaluate(() => { window.__o = []; window.open = (u, t) => { window.__o.push([u, t]); return null; }; });
    await p.click('#sbar [data-sb=fs], [data-pa="fs"]');   // layout C: Full screen at the foot of the pen rail
    const op = await p.evaluate(() => window.__o);
    const u = op[0] && op[0][0];
    ok(u && /[?&]stimer=3-13-0-r-\d+-\d+-[ao]/.test(u), 'the full-screen link carries the timer in the URL ' + (u || '').split('?')[1]);
    // a fresh browser profile (nothing in localStorage): the URL alone restores the running timer
    const ctx2 = await b.newContext({ viewport: { width: 1366, height: 768 } }); const n = await newPage(ctx2, errs);
    await n.goto(u); await ready(n); await n.waitForTimeout(800);
    d = Math.abs(await left(p) - await left(n));
    ok(await n.evaluate(() => document.getElementById('stChip').dataset.st === 'run') && d < 2, `the new tab shows the same running timer (${d.toFixed(2)} s apart)`);
    const c0 = await p.evaluate(() => AwsajPlayer.nav.cur());
    ok(await n.evaluate(() => AwsajPlayer.nav.cur()) === c0, 'the new tab is on the same slide too');
    await ctx2.close();
    // the plain URL (no timer shown) carries nothing
    await p.click('#stPanel [data-st-act=reset]'); await p.click('#stPanel [data-st-act=close]'); await p.waitForTimeout(400);
    ok(await p.evaluate(() => document.getElementById('stChip').dataset.st) === 'off' && await p.evaluate(() => document.getElementById('stPanel').hidden), 'Close: the timer hides (only the small Stations timer button stays)');
    ok(!/stimer=/.test(await p.evaluate(() => AwsajFullLink.url())), 'a closed timer is not in the full-screen URL');
    // More > Stations timer opens it again
    await p.click('#sbMoreBtn'); await p.waitForSelector('#sbMore:not([hidden]) [data-sb=stimer]');
    await p.click('#sbMore [data-sb=stimer]'); await p.waitForTimeout(400);
    ok(await p.evaluate(() => document.getElementById('stChip').dataset.st === 'ready' && !document.getElementById('stPanel').hidden), 'More > Stations timer opens it (ready, not running)');
    await ctx.close();
  }

  // ---------- fake clock: time up, round 2, Close and time up again, the Stations page follows
  {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
    const p = await newPage(ctx, errs);
    await p.clock.install({ time: new Date('2026-12-08T08:00:00') });
    await p.goto(`${LESSON}?layout=aplus&bar=simple#slide=3`);
    ok(await fakeWait(p, () => !!(window.AwsajPlayer && window.AwsajPlayer.nav && document.getElementById('stChip') && document.getElementById('stChip').isConnected), 60000), 'fake clock: the player loads');
    await fakeWait(p, () => !document.documentElement.classList.contains('aplus-boot') && document.getElementById('stChip').getClientRects().length > 0, 30000); await p.clock.runFor(2000);
    ok(await p.evaluate(() => document.getElementById('stChip').dataset.st) === 'off', 'off until the teacher starts it: only a small Stations timer button');
    // (the button is 38 px high in its row; what counts is where a finger works: the tap area, 44 px or more)
    const offR = await p.evaluate(() => { const e = document.getElementById('stChip'), r = e.getBoundingClientRect(), x = r.x + r.width / 2, y = r.y + r.height / 2;
      const on = (a, b) => { const h = document.elementFromPoint(a, b); return !!h && e.contains(h); }, far = (dx, dy) => { let n = 0; while (n < 60 && on(x + dx * (n + 1), y + dy * (n + 1))) n++; return n; };
      return { w: far(1, 0) + far(-1, 0) + 1, h: far(0, 1) + far(0, -1) + 1, seen: r.width }; });
    ok(offR.w >= 44 && offR.h >= 44 && offR.seen <= 52, `the Stations timer button is small, and a tap works on 44 px ${JSON.stringify(offR)}`);
    await p.click('#stChip'); await p.clock.runFor(300);
    ok(await p.evaluate(() => !document.getElementById('stPanel').hidden && /13:00/.test(document.querySelector('#stPanel .st-time').textContent)), 'a tap opens the panel: 13:00');
    const R0 = await p.evaluate(() => [...document.querySelectorAll('#stPanel .st-rot li')].map(x => x.innerText.replace(/\s+/g, ' ')));
    await p.click('#stPanel [data-st-act=setup]'); await p.clock.runFor(300);
    const P0 = await p.evaluate(() => ({ mins: [...document.querySelectorAll('#stPanel [data-st-min]')].map(x => x.textContent + (x.getAttribute('aria-pressed') === 'true' ? '*' : '')).join(), groups: [...document.querySelectorAll('#stPanel [data-st-groups]')].map(x => x.textContent + (x.getAttribute('aria-pressed') === 'true' ? '*' : '')).join(), rot: [...document.querySelectorAll('#stPanel .st-rot li')].map(x => x.innerText.replace(/\s+/g, ' ')), text: document.getElementById('stPanel').innerText }));
    ok(P0.mins === '1,3,5,10,13*,15,18,20,30,45' && P0.groups === '1,2,3*', 'Set up: minutes 1 to 45 (13), groups 1 / 2 / 3 (3) ' + P0.mins + ' ' + P0.groups);
    await p.click('#stPanel [data-st-act=done]'); await p.clock.runFor(300);
    P0.rot = R0; P0.text = await p.evaluate(() => document.getElementById('stPanel').innerText) + ' ' + P0.text;
    ok(P0.rot.length === 3 && /Group 1 Lesson/.test(P0.rot[0]) && /Group 2 Independent practice/.test(P0.rot[1]) && /Group 3 Small group instruction/.test(P0.rot[2]), 'round 1: which group goes where ' + JSON.stringify(P0.rot));
    ok(/instructional assistant/.test(P0.text) && !/\u2014|\bTA\b|\btest\b/i.test(P0.text), 'panel wording: instructional assistant, no em dashes, "TA" or "test"');
    const small = await p.evaluate(() => [...document.querySelectorAll('#stPanel button')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.height < 40 || r.width < 40); }).map(e => e.textContent.trim() || e.getAttribute('aria-label')));
    ok(!small.length, 'touch targets 40 px or more ' + small.join(', '));
    await p.click('#stPanel [data-st-act=start]'); await ff(p, 61000);
    const c1 = await chipSec(p);
    ok(c1 >= 718 && c1 <= 720, 'Start counts down (12:00 after a minute) ' + c1);
    ok((await contrast(p, '#stChip .st-c-t')) >= 4.5 && (await contrast(p, '#stPanel .st-time')) >= 4.5, 'AA contrast: the chip and the panel time');
    await p.click('#stPanel [data-st-act=hide]'); await p.clock.runFor(300);
    ok(await p.evaluate(() => document.getElementById('stPanel').hidden && document.getElementById('stChip').dataset.st === 'run'), 'Make it small: back to the chip, still running');
    await ff(p, 14 * 60000 + 1000);
    const up = await p.evaluate(() => ({ st: document.getElementById('stChip').dataset.st, t: document.getElementById('stChip').textContent, bg: getComputedStyle(document.getElementById('stChip')).backgroundColor }));
    ok(up.st === 'up' && /Time is up: rotate/.test(up.t) && /179, 38, 30/.test(up.bg), 'time up: the chip turns red, "Time is up: rotate" ' + JSON.stringify(up));
    ok((await contrast(p, '#stChip span')) >= 4.5, 'AA contrast: time up');
    await p.click('#stChip'); await p.clock.runFor(300);
    const P1 = await p.evaluate(() => ({ t: document.querySelector('#stPanel .st-time').textContent, clock: document.querySelector('#stPanel [data-st-clock]').dataset.stClock, btn: (document.querySelector('#stPanel [data-st-act=start]') || {}).textContent, rnd: document.querySelector('#stPanel .st-rot').dataset.stRound, rot: [...document.querySelectorAll('#stPanel .st-rot li')].map(x => x.innerText.replace(/\s+/g, ' ')), k: document.querySelector('#stPanel .st-k').textContent }));
    ok(P1.clock === 'up' && P1.t === 'Time is up: rotate' && P1.btn === 'Start round 2' && P1.rnd === '1', 'time up: the panel shows it and "Start round 2" ' + JSON.stringify(P1));
    ok(/Round 2/.test(P1.k) && /Group 1 Small group instruction/.test(P1.rot[0]) && /Group 2 Lesson/.test(P1.rot[1]) && /Group 3 Independent practice/.test(P1.rot[2]), 'the rotation moves to round 2: who goes where ' + JSON.stringify(P1.rot));
    // the Stations page (same device) shows round 2 too
    const s = await newPage(ctx, errs);
    await s.goto(`${B}/index.html#stations=lessons/${SLUG}/`);
    ok(await fakeWait(s, () => !!document.querySelector('#maStations [data-sx-clock]'), 60000), 'fake clock: the Stations page loads');
    const sx = await s.evaluate(() => ({ c: document.querySelector('[data-sx-clock]').dataset.sxClock, r: document.querySelector('.sx-rot').dataset.sxRound, t: document.querySelector('.sx-time').textContent }));
    ok(sx.c === 'up' && sx.r === '1' && /Time is up/.test(sx.t), 'the Stations page shows the same time up and round 2 ' + JSON.stringify(sx));
    await s.close();
    await p.click('#stPanel [data-st-act=start]'); await p.clock.runFor(2000);
    ok(await p.evaluate(() => document.getElementById('stChip').dataset.st === 'run' && /Round 2/.test(document.getElementById('stChip').textContent)), 'Start round 2 runs again');
    // Close while running: hidden; the round goes on, and time up brings the chip back
    await p.click('#stPanel [data-st-act=close]'); await p.clock.runFor(300);
    ok(await p.evaluate(() => document.getElementById('stChip').dataset.st === 'off' && AwsajStationTimer.state().run), 'Close while running: the chip hides, the round goes on');
    await ff(p, 15 * 60000);
    ok(await p.evaluate(() => document.getElementById('stChip').dataset.st === 'up' && AwsajStationTimer.state().round === 2), 'time up brings the chip back (round 3 next)');
    await p.click('#stChip'); await p.clock.runFor(300);
    await p.click('#stPanel [data-st-act=start]'); await ff(p, 15 * 60000 + 500);
    ok(await p.evaluate(() => document.getElementById('stChip').dataset.st === 'done' && /Rotation done/.test(document.getElementById('stChip').textContent) && document.querySelector('#stPanel [data-st-act=start]').disabled), 'after round 3: "Rotation done"');
    // 2 groups: 20 minutes
    await p.click('#stPanel [data-st-act=setup]'); await p.clock.runFor(300);
    await p.click('#stPanel [data-st-groups="2"]'); await p.clock.runFor(300);
    const mins2 = await p.evaluate(() => [...document.querySelectorAll('#stPanel [data-st-min]')].map(x => x.textContent + (x.getAttribute('aria-pressed') === 'true' ? '*' : '')).join());
    await p.click('#stPanel [data-st-act=done]'); await p.clock.runFor(300);
    const two = await p.evaluate(mins => ({ t: document.querySelector('#stPanel .st-time').textContent, mins, rot: [...document.querySelectorAll('#stPanel .st-rot li')].length }), mins2);
    ok(two.t === '20:00' && /20\*/.test(two.mins) && two.rot === 2, '2 groups: 20 minutes, 2 rows ' + JSON.stringify(two));
    ok(await p.evaluate(() => JSON.parse(localStorage.getItem('awsaj_stations')).groups === 2), 'the settings are the Stations page\'s (awsaj_stations)');
    await ctx.close();
  }


  // ---------- Tim, 11 Dec: names kept, Repeat, the bell and the ding, section timers, 1 group
  {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
    const p = await newPage(ctx, errs);
    // count the sounds: a stand-in AudioContext that notes each tone's pitch
    await p.addInitScript(() => {
      window.__tones = [];
      class FakeAC { constructor() { this.currentTime = 0; this.state = 'running'; this.destination = {}; }
        resume() { } createGain() { return { gain: { setValueAtTime() { }, exponentialRampToValueAtTime() { } }, connect() { } }; }
        createOscillator() { const o = { frequency: {}, connect() { }, start() { window.__tones.push(o.frequency.value); }, stop() { } }; return o; } }
      window.AudioContext = FakeAC;
    });
    await p.clock.install({ time: new Date('2026-12-09T08:00:00') });
    await p.goto(`${LESSON}?layout=aplus&bar=simple#slide=3`);
    ok(await fakeWait(p, () => !!(window.AwsajPlayer && document.getElementById('stChip') && document.getElementById('stChip').isConnected), 60000), 'new options: the player loads');
    await fakeWait(p, () => document.getElementById('stChip').getClientRects().length > 0, 30000); await p.clock.runFor(1500);
    await p.click('#stChip'); await p.clock.runFor(300);
    await p.click('#stPanel [data-st-act=setup]'); await p.clock.runFor(300);
    // names: type, Enter, kept
    await p.fill('#stPanel [data-st-name="0"]', 'Stars'); await p.press('#stPanel [data-st-name="0"]', 'Enter');
    await p.fill('#stPanel [data-st-name="2"]', 'Rainbows'); await p.press('#stPanel [data-st-name="2"]', 'Enter'); await p.clock.runFor(300);
    ok(await p.evaluate(() => JSON.stringify(JSON.parse(localStorage.getItem('awsaj_stations')).names) === '["Stars","Group 2","Rainbows"]'), 'group names are kept on this device');
    ok(await p.evaluate(() => (document.querySelector('#stPanel [data-st-sw=sound]') || {}).getAttribute('aria-checked') === 'true' && document.querySelector('#stPanel [data-st-sw=repeat]').getAttribute('aria-checked') === 'false'), 'Sound on and Repeat off by default');
    await p.click('#stPanel [data-st-min="1"]'); await p.clock.runFor(200);
    await p.click('#stPanel [data-st-sw=repeat]'); await p.clock.runFor(200);
    await p.click('#stPanel [data-st-act=test]'); await p.clock.runFor(200);
    ok(await p.evaluate(() => window.__tones.length >= 9), 'Hear the bell rings ' + await p.evaluate(() => window.__tones.length));
    await p.click('#stPanel [data-st-act=done]'); await p.clock.runFor(300);
    const rn = await p.evaluate(() => [...document.querySelectorAll('#stPanel .st-rot li b')].map(x => x.textContent));
    ok(rn.join() === 'Stars,Group 2,Rainbows', 'the run face shows the names ' + rn.join());
    await p.evaluate(() => { window.__tones = []; });
    await p.click('#stPanel [data-st-act=start]'); await p.clock.runFor(60 * 1000 + 1500);
    const r1 = await p.evaluate(() => ({ s: AwsajStationTimer.state(), chip: document.getElementById('stChip').className, n: window.__tones.length }));
    ok(r1.s.run && r1.s.round === 1 && /flash/.test(r1.chip) && r1.n >= 9, 'Repeat: round 2 starts by itself, the chip flashes "Rotate!", the bell rings ' + JSON.stringify({ run: r1.s.run, round: r1.s.round, chip: r1.chip, n: r1.n }));
    await ff(p, 12000);
    ok(await p.evaluate(() => !/flash/.test(document.getElementById('stChip').className)), 'the flash ends after 10 seconds');
    await p.clock.runFor(2 * 60 * 1000);
    ok(await p.evaluate(() => { const s = AwsajStationTimer.state(); return s.run && s.round === 0; }), 'Repeat: after the last round, round 1 again');
    // reload: no bell for a round that ended before the page opened
    await p.reload(); await fakeWait(p, () => !!(document.getElementById('stChip') && document.getElementById('stChip').isConnected), 60000); await p.clock.runFor(1500);
    ok(await p.evaluate(() => window.__tones.length === 0), 'a reload does not ring for the past');
    // section timers for 1 group, 5 minutes: Warm-up 1, I Do 2, We Do 1, You Do 1, Exit 0
    await p.evaluate(() => { const T = AwsajStationTimer; T.setOpt('repeat', false); T.setOpt('groups', 1); T.setOpt('min', 5); T.setSecs({ on: true, who: [0], list: [['Warm-up', 1], ['I Do', 2], ['We Do', 1], ['You Do', 1], ['Exit', 0]] }); T.setVis('open'); });
    await p.clock.runFor(300);
    if (await p.evaluate(() => document.getElementById('stPanel').hidden)) { await p.click('#stChip'); await p.clock.runFor(300); }
    const one = await p.evaluate(() => ({ h: document.querySelector('#stPanel .st-h b').textContent, rot: document.querySelectorAll('#stPanel .st-rot li').length, t: document.querySelector('#stPanel .st-time').textContent, bar: [...document.querySelectorAll('#stPanel .st-bar i')].length }));
    ok(one.h === 'Timer' && one.rot === 0 && one.t === '5:00' && one.bar === 4, '1 group: "Timer", no rotation, 5:00, 4 sections (0 minutes skipped) ' + JSON.stringify(one));
    await p.evaluate(() => { window.__tones = []; });
    await p.click('#stPanel [data-st-act=start]'); await p.clock.runFor(30 * 1000);
    ok(await p.evaluate(() => /Warm-up/.test(document.querySelector('#stPanel .st-sec').textContent) && /Warm-up/.test(document.getElementById('stChip').textContent)), 'section: Warm-up first (panel and chip)');
    await p.clock.runFor(31 * 1000);
    const sec2 = await p.evaluate(() => ({ t: document.querySelector('#stPanel .st-sec').textContent, now: (document.querySelector('#stPanel .st-bar i.now') || {}).textContent, n: window.__tones.length }));
    ok(/I Do (2:00|1:5\d) left/.test(sec2.t) && sec2.now === 'I Do' && sec2.n === 2, 'after 1 minute: I Do, a soft ding (2 tones, not the bell) ' + JSON.stringify(sec2));
    await p.clock.runFor(4 * 60 * 1000);
    const end = await p.evaluate(() => ({ t: document.querySelector('#stPanel .st-time').textContent, st: document.getElementById('stChip').dataset.st }));
    ok(end.t === 'Time is up' && end.st === 'done', '1 group: "Time is up" at 0 ' + JSON.stringify(end));
    // sound off: nothing rings
    await p.evaluate(() => { AwsajStationTimer.setOpt('sound', false); AwsajStationTimer.reset('open'); window.__tones = []; });
    await p.clock.runFor(300); await p.click('#stPanel [data-st-act=start]'); await p.clock.runFor(5 * 60 * 1000 + 2000);
    ok(await p.evaluate(() => window.__tones.length === 0), 'Sound off: no bell, no ding');
    const small = await p.evaluate(() => [...document.querySelectorAll('#stPanel button')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.height < 40 || r.width < 40); }).map(e => e.textContent.trim() || e.getAttribute('aria-label')));
    ok(!small.length, 'touch targets 40 px or more (run face) ' + small.join(', '));
    await p.click('#stPanel [data-st-act=setup]'); await p.clock.runFor(300);
    await p.evaluate(() => AwsajStationTimer.setOpt('groups', 3)); await p.clock.runFor(300);
    const small2 = await p.evaluate(() => [...document.querySelectorAll('#stPanel button')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.height < 40 || r.width < 40); }).map(e => e.textContent.trim() || e.getAttribute('aria-label')));
    ok(!small2.length, 'touch targets 40 px or more (Set up) ' + small2.join(', '));
    const txt = await p.evaluate(() => document.getElementById('stPanel').innerText);
    ok(!/—|\bTA\b/.test(txt), 'Set up wording: no em dashes or "TA"');
    await ctx.close();
  }

  // ---------- never over the slide card: 1366 x 768 and 1920 x 1080, the layouts, Slides and PDF, the paper player
  for (const [W, H] of [[1366, 768], [1920, 1080]]) {
    for (const [url, tag] of [[`${LESSON}?layout=aplus&bar=simple#slide=5`, 'A+'], [`${LESSON}?layout=classic&bar=full#slide=5`, 'classic'], [`${PAPER}&layout=aplus&bar=simple`, 'paper player']]) {
      const ctx = await b.newContext({ viewport: { width: W, height: H } }); const p = await newPage(ctx, errs);
      await p.goto(url); await ready(p); await p.waitForTimeout(1500);
      const T = `${W}x${H} ${tag}`;
      ok(!overlap(await rect(p, '#stChip'), await card(p)), `${T}: the Stations timer button is off the slide`);
      await p.click('#stChip'); await p.waitForTimeout(300); await p.click('#stPanel [data-st-act=start]'); await p.waitForTimeout(1200);
      const pr = await rect(p, '#stPanel'), cr = await card(p), ch = await rect(p, '#stChip');
      ok(!overlap(ch, cr), `${T}: the chip is off the slide`);
      ok(ch && ch.right <= W && ch.top >= 0 && ch.bottom <= 130, `${T}: the chip is in the top bar ${JSON.stringify(ch)}`);
      // the open panel sits beside the slide when there is room (A+: over the guide side)
      if (tag !== 'classic') ok(!overlap(pr, cr), `${T}: the open panel is off the slide ${JSON.stringify([pr && Math.round(pr.left), cr && Math.round(cr.right)])}`);
      ok(pr && pr.bottom <= H && pr.right <= W, `${T}: the open panel is on screen`);
      // the title is not covered by the chip
      const tt = await rect(p, tag === 'classic' ? '#navTitle' : '#aphdr .ttl');
      ok(!overlap(tt, ch), `${T}: the chip does not cover the title`);
      await p.click('#stPanel [data-st-act=hide]'); await p.waitForTimeout(300);
      if (tag !== 'paper player') {
        await p.evaluate(() => AwsajPlayer.setMode('sheet')); await p.waitForTimeout(2500);
        ok(!overlap(await rect(p, '#stChip'), await card(p)) && await p.evaluate(() => document.getElementById('stChip').dataset.st === 'run'), `${T}: PDF view, the chip is off the pages and running`);
      }
      await ctx.close();
    }
  }
  ok(!errs.length, 'no page errors ' + errs.slice(0, 3).join(' | '));
  await b.close();
  console.log(`station_timer: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
