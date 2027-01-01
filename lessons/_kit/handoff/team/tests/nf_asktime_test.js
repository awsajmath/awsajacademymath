// Every fluency round asks for its time first, with no default (Tim, 25 Dec: "ask each time", choice A, 5 to 30 seconds or No timer).
//   (server from the repo root on PORT)  node lessons/_kit/handoff/team/tests/nf_asktime_test.js [PORT]
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), B = 'http://localhost:' + (process.argv[2] || 8123);
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
(async () => {
  const b = await chromium.launch(), errs = [];
  await Promise.all([['board', 1920, 1080], ['cb', 1366, 768], ['ipad', 1180, 820], ['small', 1024, 600]].map(async ([n, width, height]) => {
    const ctx = await b.newContext({ viewport: { width, height }, serviceWorkers: 'block' }), p = await ctx.newPage(); p.on('pageerror', e => errs.push(n + ' ' + e.message));
    const q = s => p.locator('#nfRoot ' + s), set = o => p.evaluate(o => { const s = JSON.parse(localStorage.getItem('awsajNF:set') || '{}'); localStorage.setItem('awsajNF:set', JSON.stringify(Object.assign(s, { sound: 'off', beeps3: false, scard: true }, o))); }, o);
    const open = async (o, g) => { await p.goto(B + '/number-fluency.html'); await set(o); await p.goto(B + '/number-fluency.html'); await p.waitForFunction(() => window.AwsajNF); await p.evaluate(() => AwsajNF.open('set')); await p.waitForTimeout(400); };
    for (const [round, who] of [['one', 'class'], ['four', 'class'], ['chain', 'class'], ['one', 'one']]) {
      const w = `${n} ${round} ${who}`; await open({ round, who, count: 10 });
      ok(!(await q('[data-set=sec]').count()), w + ': Settings has no time to set');
      await q('[data-act=play]').first().click(); await q('.tqa').waitFor();
      ok((await q('.tqb b').allInnerTexts()).join() === '5 s,7 s,10 s,12 s,15 s,20 s,30 s,No timer', w + ': the times');
      ok(await q('.tqb i').count() === 1 && !(await q('.tqb.on').count()), w + ': one suggested, none chosen');
      ok(await p.evaluate(() => { const r = document.querySelector('#nfRoot').shadowRoot; return [...r.querySelectorAll('.tqa h2,.tqa p,.tqb,.tqb *')].every(e => { const x = e.getBoundingClientRect(); return x.left >= 0 && x.right <= innerWidth && x.top >= 0 && x.bottom <= innerHeight && e.scrollWidth <= e.clientWidth + 1 || getComputedStyle(e).display === 'inline'; }); }), w + ': all in view');
      ok(!(await q('[data-act=pause]').count()), w + ': no Pause yet');
      await q('[data-act=asksec][data-v="30"]').click(); await p.waitForTimeout(500);
      if ((round === 'one' || round === 'four') && who === 'class') { ok(await q('.skd,.scard').count() === 1, w + ': the strategy card comes next'); await q('[data-act=cardgo]').click(); }
      await q('.tstrip').waitFor(); const s = await q('#nfLeft').innerText(); ok(round === 'four' ? /^(121|120|119) s/.test(s) : /^(31|30|29) s/.test(s), w + ': the round runs at the time: ' + s);
      if (round === 'one') { await q('.top [data-act=pause]').click(); ok((await q('[data-act=adjsec]').allInnerTexts()).join() === '3,5,7,10,12,15,20,30,No timer', w + ': all times when paused'); await q('[data-act=adjsec][data-v="12"]').click(); ok(/^12 s/.test(await q('#nfLeft').innerText()), w + ': changed during the round'); }
      await q('[data-act=stop]').click(); await p.waitForTimeout(200);
      await p.evaluate(w => AwsajNF.act({ act: 'play', who: w }), who); await q('.tqa').waitFor(); ok(true, w + ': the next round asks again');
      await p.keyboard.press('Escape'); await p.waitForTimeout(200); ok(!(await q('.tqa').count()), w + ': Escape leaves');
    }
    // step by step: a time picked in step 3 is not asked twice; Start without a time asks
    await open({ round: 'one', who: 'class' });
    await p.evaluate(() => AwsajNF.act({ act: 'rdopen', s: 3 })); await q('.rd8').waitFor();
    ok(await q('[data-act=rdnext]').isDisabled(), n + ' steps: Next waits for a time'); await q('[data-act=rdsec][data-v="15"]').click(); ok(!(await q('[data-act=rdnext]').isDisabled()), n + ' steps: Next after a time');
    await q('[data-act=rdgo][data-s="4"]').first().click(); await q('[data-act=rdnext]').click(); await q('[data-act=rdstart]').click(); await q('.skd,.scard').waitFor(); ok(!(await q('.tqa').count()), n + ' steps: not asked twice');
    await q('[data-act=stop]').click(); await p.evaluate(() => AwsajNF.act({ act: 'rdrun', v: 'paper' })); await q('[data-act=rdstart]').click(); await q('.tqa').waitFor(); ok(true, n + ' steps: Start without a time asks');
    await ctx.close();
  }));
  ok(!errs.length, 'no page errors: ' + errs.join(' | ')); console.log(`nf_asktime: ${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
