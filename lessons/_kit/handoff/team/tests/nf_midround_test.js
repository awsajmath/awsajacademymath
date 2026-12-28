// Number Fluency: change a round while it runs (Tim 23 Dec)
//   - a tap on the page, on the seconds or on the "7 seconds" words pauses and opens the settings; the page again goes on
//   - new seconds, Easier / Harder and the number of problems work at once and keep the problems already done
//   - Easier / Harder also work without a pause, in every drill; the Magic pen colors and does not pause
//   - the pen marks of one problem are gone on the next, in the round and on the big answer cards
//   node lessons/_kit/handoff/team/tests/nf_midround_test.js PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), B = `http://localhost:${+(process.argv[2] || 8977)}`;
let fails = 0, passes = 0; const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch();
  const start = async (set, picks) => {
    const p = await b.newPage({ viewport: { width: 1366, height: 768 } }); p.on('pageerror', e => ok(false, 'page error ' + e.message));
    await p.addInitScript(([s, k]) => { localStorage.setItem('awsajNF:set', JSON.stringify(Object.assign({ sec: 7, count: 10, round: 'one', who: 'class', answer: 'paper', beeps3: false, scard: false, echoEnd: false, sound: 'off', reveal: 'big', kSay: 1, tfirst: false }, s))); if (k) sessionStorage.setItem('awsajNF:picks:g1-measure-in-centimetres', JSON.stringify(k)); }, [set, picks]);
    await p.goto(`${B}/lessons/g1-measure-in-centimetres/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajNF && document.getElementById('apNF'), null, { timeout: 30000 });
    await p.evaluate(() => window.AwsajNF.open('pick')); await p.waitForTimeout(500);
    await p.evaluate(w => window.AwsajNF.act({ act: 'play', who: w }), set.who || 'class'); await p.locator(`#nfRoot [data-act=asksec][data-v="${set.sec || 7}"]`).click(); await p.waitForSelector('#nfRoot .tstrip');
    p.q = sel => p.locator('#nfRoot ' + sel); p.lv = () => p.q('.lvb b').innerText(); p.at = () => p.evaluate(() => [...document.getElementById('nfRoot').shadowRoot.querySelectorAll('.steps .n')].findIndex(x => x.classList.contains('now')));
    p.secs = () => p.q('#nfLeft').innerText(); p.fact = () => p.q('.bigf').innerText(); return p;
  };
  const tests = [
    async () => {   // whole class, one at a time
      const p = await start({});
      for (const [w, s] of [['the page', '.pc'], ['the seconds', 'button.left'], ['the words', 'button.meta'], ['the bar', '.tbar']]) {
        await p.q(s).click(s === '.pc' ? { position: { x: 300, y: 60 } } : {}); ok(await p.q('.adj').count() === 1, `a tap on ${w} opens the settings`);
        const t = await p.secs(); await p.waitForTimeout(1200); ok(await p.secs() === t, `${w}: the clock stands still`);
        await p.q('.pc').click({ position: { x: 300, y: 60 } }); ok(await p.q('.adj').count() === 0, `${w}: a tap on the page goes on`);
      }
      await p.q('.pc').click({ position: { x: 300, y: 60 } }); const f0 = await p.fact();
      const fs = await p.evaluate(() => { const r = document.getElementById('nfRoot').shadowRoot, a = r.querySelector('.adj').getBoundingClientRect(), q = r.querySelector('.bigf').getBoundingClientRect(), e = r.querySelector('.adj'); return { gap: a.top - q.bottom, over: e.scrollWidth - e.clientWidth, right: innerWidth - a.right }; });
      ok(fs.gap > -30 && fs.over <= 0 && fs.right >= 0, 'the settings leave the problem in view and fit ' + JSON.stringify(fs));
      await p.q('[data-act=adjsec][data-v="15"]').click(); ok(await p.fact() === f0 && await p.secs() === '15 s', 'new seconds: the same problem, its whole new time');
      const l0 = await p.lv(); await p.q('.adj [data-act=lvstep][data-d="1"]').click();
      ok(+(await p.lv()).split(' ')[1] === +l0.split(' ')[1] + 1 && await p.q('.adj').count() === 1, 'Harder goes one level up and stays paused');
      await p.q('[data-act=adjn][data-v="20"]').click(); ok(await p.q('.steps .n').count() === 20, '20 problems');
      await p.q('[data-act=adjn][data-v="10"]').click(); ok(await p.q('.steps .n').count() === 10, '10 problems again');
      await p.q('.adj .go').click(); await p.waitForTimeout(1300); ok(parseInt(await p.secs()) < 15, 'Go on starts the clock');
      const l1 = await p.lv(), at = await p.at(); await p.q('.tstrip [data-act=lvstep][data-d="-1"]').click(); ok(await p.lv() === l0 && l1 !== l0 && await p.at() === at && await p.q('.adj').count() === 0, 'Easier without a pause, on the same problem number');
      await p.q('[data-p=magic]').click(); await p.q('.pc').click({ position: { x: 300, y: 60 } }); ok(await p.q('.adj').count() === 0, 'Magic does not pause'); await p.close();
    },
    async () => {   // the paused bar with a long skill name: nothing lies over anything else at any common width (28 Dec), in the Google Site too (its pencil takes 88 px)
      const D = require('../../../../player/fluency/G5.json'), sk = D.skills.find(s => /^Divide with unit fractions \(/.test(s.name));
      const p = await start({}, [{ g: 'G5', k: 'S', id: sk.id }]); await p.q('button.left').click();
      for (const infr of [false, true]) for (const [w, h] of [[1024, 700], [1180, 720], [1280, 720], [1366, 768], [1528, 880], [1707, 960], [1920, 1080]]) { await p.setViewportSize({ width: w, height: h });
        const bad = await p.evaluate(v => { const s = document.getElementById('nfRoot').shadowRoot, a = s.querySelector('.adj'), A = a.getBoundingClientRect(), out = []; s.querySelector('.nf').classList.toggle('infr', v);
          const E = [...a.querySelectorAll('.b,.now,.al,.go')].filter(e => e.getClientRects().length).map(e => [e.innerText, e.getBoundingClientRect()]);
          E.forEach(([t, r], i) => { if (r.right > A.right || r.bottom > A.bottom || r.left < A.left || r.top < A.top) out.push(t + ' is outside'); E.slice(i + 1).forEach(([u, z]) => { if (r.left < z.right - 1 && z.left < r.right - 1 && r.top < z.bottom - 1 && z.top < r.bottom - 1) out.push(t + ' over ' + u); }); });
          const n = a.querySelector('.now'); if (n.getClientRects().length && n.scrollWidth > n.clientWidth + 1) out.push('the name leaves its box'); return out; }, infr);
        ok(!bad.length, `${w} wide${infr ? ' in the Google Site' : ''}: ` + bad.slice(0, 3).join(', ')); }
      ok(await p.q('.note').isHidden(), 'the beep note does not peek out from under the bar'); await p.close();
    },
    async () => {   // the pen
      const p = await start({ sec: 'tap' }), ink = () => p.evaluate(() => window.AwsajNFPens.state().ink);
      const line = async () => { await p.mouse.move(500, 350); await p.mouse.down(); await p.mouse.move(700, 380, { steps: 4 }); await p.mouse.up(); await p.waitForTimeout(80); };
      const tap = async s => { const r = await p.q(s).boundingBox(); await p.mouse.click(r.x + r.width / 2, r.y + r.height / 2); await p.waitForTimeout(100); };   // through the pen's own layer, as a hand does
      await p.q('[data-p=pen]').click(); await line(); ok(await ink() === 1, 'the pen draws'); await tap('button.left'); ok(await p.q('.adj').count() === 1 && await ink() === 1, 'the seconds work with the pen on, and the ink stays');
      await tap('.adj .go'); await tap('[data-act=next]'); ok(await ink() === 0, 'the next problem is clean');
      await line(); await tap('.tstrip [data-act=lvstep][data-d="1"]'); await p.waitForTimeout(100); ok(await ink() === 0, 'a harder problem is clean');
      for (let i = 0; i < 9; i++) await tap('[data-act=next]'); await p.waitForTimeout(100);
      ok(await p.q('.bigc').count() === 1 && (await p.q('.bigc > .n').innerText()) === '1', 'the answers open at problem 1, big on the screen'); await line(); ok(await ink() === 1, 'the pen draws on an answer card'); await tap('[data-act=biga]'); await p.waitForTimeout(100); ok(await ink() === 1, 'its answer keeps the ink');
      await tap('[data-act=bign]'); await p.waitForTimeout(100); ok(await ink() === 0, 'the next answer card is clean');
      for (let i = 1; i < 10; i++) { await tap('[data-act=biga]'); await tap('[data-act=bign]'); } ok(await p.q('.bigc').count() === 0 && await p.q('.box.on').count() === 10, 'after the last answer: all the boxes'); await p.close();
    },
    async () => {   // one student: the marks stay, a missed problem still comes back
      const p = await start({ who: 'one' }); await p.q('[data-m=r]').click(); await p.waitForTimeout(450); await p.q('[data-m=w]').click(); await p.waitForTimeout(450);
      await p.q('.tstrip [data-act=lvstep][data-d="1"]').click(); ok(await p.at() >= 2 && await p.q('.steps .done').count() === 1 && await p.q('.steps .miss').count() === 1 && await p.q('.steps .back').count() === 1, 'marks kept');
      await p.q('.pc').click({ position: { x: 300, y: 60 } }); ok(await p.q('.adj').count() === 1, 'one student: paused'); await p.keyboard.press('Enter'); ok(await p.q('.adj').count() === 0, 'Enter goes on'); await p.close();
    },
    async () => {   // four boxes and chain
      let p = await start({ round: 'four' }); await p.q('button.left').click(); ok(await p.q('.adj').count() === 1 && await p.q('[data-act=adjn]').count() === 0, 'four: settings');
      await p.q('[data-act=adjsec][data-v="10"]').click(); const l = await p.lv(), t = await p.q('.grid').innerText(); await p.q('.adj [data-act=lvstep][data-d="1"]').click(); ok(await p.lv() !== l && await p.q('.grid').innerText() !== t, 'four: harder');
      await p.keyboard.press(' '); ok(await p.q('.adj').count() === 0 && parseInt(await p.secs()) >= 39, 'four: 40 seconds for the set, Space goes on'); await p.close();
      p = await start({ round: 'chain' }); await p.q('.pc').click({ position: { x: 300, y: 60 } }); ok(await p.q('.adj').count() === 1, 'chain: settings'); const c = await p.lv(); await p.q('.adj [data-act=lvstep][data-d="-1"]').click(); ok(await p.lv() !== c, 'chain: easier'); await p.q('.adj .go').click(); ok(await p.q('.adj').count() === 0, 'chain: goes on'); await p.close();
    },
    async () => {   // the ends of the ladder, and one skill
      let p = await start({}, [{ g: 'G1', k: 'L', id: 18 }]); await p.q('.tstrip [data-d="1"]').click(); ok((await p.q('.top .ttl b').innerText()).includes('Grade 2 · Level 1'), 'after the last level comes the next grade'); await p.close();
      p = await start({}, [{ g: 'PK', k: 'L', id: 1 }]); ok(await p.q('.tstrip [data-d="-1"]').isDisabled(), 'nothing under the first level of PK4'); await p.close();
      p = await start({}, [{ g: 'G2', k: 'S', id: 'G2-x-clock' }]); const n = await p.q('.top .ttl b').innerText(); await p.q('.tstrip [data-d="-1"]').click(); const m = await p.q('.top .ttl b').innerText(); ok(m !== n && /time/i.test(m), 'an easier clock skill: ' + n + ' -> ' + m); await p.close();
    }];
  await Promise.all(tests.map(t => t().catch(e => ok(false, String(e.message).slice(0, 300)))));
  await b.close(); console.log(`nf_midround: ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
