// Number Fluency: the class goal with thumbs, a chime and confetti in the class drill (Ana, 30 Dec)
//   - off (the default): no goal, no thumbs on the answers and no confetti; on: 7, 8, 9 or 10 of 10
//   - after each answer the teacher taps Most got it or Not yet; the end shows the goal met, or the facts to practice
//   - the same in the boxes and in Say it, around the class; one student has no class goal; Sounds Off is silent
//   node lessons/_kit/handoff/team/tests/nf_goal_test.js PORT [folder for pictures]
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), B = `http://localhost:${+(process.argv[2] || 8977)}`, PIC = process.argv[3];
let fails = 0, passes = 0; const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch();
  const start = async (set, end) => {
    const p = await b.newPage({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: PIC ? 2 : 1 }); p.on('pageerror', e => ok(false, 'page error ' + e.message));
    await p.addInitScript(s => {
      localStorage.setItem('awsajNF:set', JSON.stringify(Object.assign({ sec: 'tap', count: 10, round: 'one', who: 'class', answer: 'paper', beeps3: false, scard: false, echoEnd: false, tfirst: false, sound: 'loud', oneBy: 1, reveal: 'big', kSay: 1, cgoal: true, goal: 8 }, s)));
      window.__tones = 0; const P = window.AudioContext && AudioContext.prototype, o = P && P.createOscillator; if (P) P.createOscillator = function () { window.__tones++; return o.call(this); };
    }, set);
    await p.goto(`${B}/lessons/g1-measure-in-centimetres/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajNF && document.getElementById('apNF'), null, { timeout: 30000 });
    p.q = sel => p.locator('#nfRoot ' + sel); p.tones = () => p.evaluate(() => { const n = window.__tones; window.__tones = 0; return n; });
    p.pic = async n => { if (PIC) await p.screenshot({ path: `${PIC}/${n}.png` }); };
    await p.evaluate(() => window.AwsajNF.open('pick')); await p.waitForTimeout(400);
    if (end === 'set') return p;
    await p.evaluate(w => window.AwsajNF.act({ act: 'play', who: w }), set.who || 'class'); await p.q('[data-act=asksec][data-v="tap"]').click(); await p.waitForSelector('#nfRoot .tstrip');
    if (end) { for (let i = 0; i < (set.count || 10); i++) await p.q('[data-act=next]').click(); await p.waitForSelector('#nfRoot .grid'); }
    return p;
  };
  const answer = async (p, good) => { await p.q('[data-act=biga]').click(); await p.q(`.bigc .gth.${good ? 'ok' : 'no'}`).click(); };
  const tests = [
    async () => {   // the goal is met
      const p = await start({}, true); await p.q('[data-act=biga]').click();
      ok(await p.q('.bigc .gth').count() === 2 && await p.q('.bigc [data-act=bign]').count() === 0, 'the two buttons take the place of Next problem');
      const fit = await p.evaluate(() => { const c = document.getElementById('nfRoot').shadowRoot.querySelector('.bigc'), C = c.getBoundingClientRect(); return [...c.querySelectorAll('.bign > *')].every(e => { const r = e.getBoundingClientRect(); return r.left >= C.left && r.right <= C.right && r.bottom <= C.bottom; }); }); ok(fit, 'the buttons fit the card');
      await p.pic('answer'); await p.tones(); await p.q('.bigc .gth.ok').click(); ok(await p.q('.cgconf i').count() >= 30, 'thumbs up: confetti'); ok(await p.tones() >= 3, 'thumbs up: the chime');
      await p.waitForTimeout(300); await p.pic('chime'); await p.waitForTimeout(700); ok(await p.q('.bigc .n').innerText() === '2', 'then problem 2'); await p.waitForTimeout(1300); ok(await p.q('.cgconf').count() === 0, 'the confetti is gone after a moment');
      await answer(p, false); ok(await p.q('.cgconf').count() === 0, 'thumbs down: no confetti'); await p.waitForTimeout(900);
      await p.q('[data-act=bigp]').click(); ok(await p.q('.gth.no.on').count() === 1, 'Back shows what was tapped'); await p.q('.bigc .gth.no').click(); await p.waitForTimeout(900); ok(await p.q('.bigc .n').innerText() === '3', 'and goes on to the next problem not marked');
      await answer(p, false); await p.waitForTimeout(900);
      for (let i = 3; i < 10; i++) { await answer(p, true); await p.waitForTimeout(900); }
      ok(/We met our goal/.test(await p.q('.cgmsg').innerText()) && /8 of 10/.test(await p.q('.cgmsg').innerText()), 'the end: the goal is met'); ok(await p.q('.cgconf i').count() >= 100, 'the end: the bigger confetti'); await p.waitForTimeout(500); await p.pic('met');
      await p.q('[data-act=cgclose]').click(); ok(/8 of 10/.test(await p.q('.cgbar').innerText()), 'the bar keeps the result'); await p.waitForTimeout(4200); ok(await p.q('.cgconf').count() === 0, 'nothing is left over the screen'); await p.close();
    },
    async () => {   // the goal is not met, in the boxes, 15 problems, with the class echo
      const p = await start({ reveal: 'box', count: 15, goal: 9, echoEnd: true }, true); ok(/14 of 15/.test(await p.q('.cgbar').innerText()), '9 of 10 is 14 of 15'); await p.pic('boxes');
      for (let i = 0; i < 15; i++) { ok(await p.q('.cgbar').innerText().then(t => t.includes('Problem ' + (i + 1) + ':')), 'the bar asks for problem ' + (i + 1)); await p.q(`.cgbar .gth.${i < 12 ? 'ok' : 'no'}`).click(); await p.waitForTimeout(800); }
      ok(/12 of 15 today/.test(await p.q('.cgmsg').innerText()) && /these 3 facts/.test(await p.q('.cgmsg').innerText()), 'the end: 3 facts to practice'); await p.waitForTimeout(1800); await p.pic('notmet');
      await p.q('[data-act=cgfacts]').click(); ok(await p.q('.mlist .fact').count() === 3, 'the 3 facts'); await p.pic('facts'); await p.q('[data-act=esay]').click(); ok(await p.q('.echo').count() === 1, 'the class echo still comes');
      for (let i = 0; i < 4 && await p.q('.echo').count(); i++) await p.q('[data-act=enext]').click(); ok(await p.q('.mlist').count() === 1, 'and goes back to the facts'); await p.close();
    },
    async () => {   // Say it, around the class; Sounds Off
      const p = await start({ answer: 'say', sound: 'off' }); for (let i = 0; i < 10; i++) { await p.q('[data-act=mark][data-m=r]').click(); if (!i) ok(await p.q('.cgconf').count() === 1, 'say it: confetti'); await p.waitForTimeout(450); }
      ok(/We met our goal/.test(await p.q('.cgmsg').innerText()), 'say it: the ending'); ok(/Goal met: 8 of 10/.test(await p.q('.res').innerText()), 'say it: the result names the goal'); ok(await p.tones() === 0, 'Sounds Off is silent'); await p.waitForTimeout(400); await p.pic('say'); await p.close();
    },
    async () => {   // off, and one student
      let p = await start({ cgoal: false }, true); await p.q('[data-act=biga]').click(); ok(await p.q('.gth').count() === 0 && await p.q('.bigc [data-act=bign]').count() === 1, 'off: as before'); await p.close();
      p = await start({ cgoal: false, answer: 'say' }); for (let i = 0; i < 10; i++) { await p.q('[data-act=mark][data-m=r]').click(); await p.waitForTimeout(420); } ok(!/goal/i.test(await p.q('.res').innerText()) && await p.q('.cgconf').count() === 0, 'off: no goal and no confetti at the end'); await p.close();
      p = await start({ who: 'one' }); for (let i = 0; i < 10; i++) { await p.q('[data-act=mark][data-m=r]').click(); await p.waitForTimeout(420); } ok(!/goal/i.test(await p.q('.res').innerText()), 'one student: no class goal'); await p.close();
    },
    async () => {   // the settings
      const p = await start({}, 'set'); await p.evaluate(() => { const r = document.getElementById('nfRoot').shadowRoot, b = document.createElement('button'); b.dataset.tab = 'set'; r.querySelector('.nf').appendChild(b); b.click(); }); await p.waitForTimeout(300);   // All settings, wherever its button is
      ok(await p.q('[data-set=goal]').count() === 4, 'four goals'); await p.q('[data-set=goal][data-v="9"]').click(); ok(await p.evaluate(() => JSON.parse(localStorage.getItem('awsajNF:set')).goal) === 9, 'the goal is kept on this device'); await p.pic('settings'); await p.close();
    }
  ];
  await Promise.all(tests.map(t => t().catch(e => ok(false, e.message.split('\n')[0]))));
  console.log(`nf_goal_test: ${passes} passed, ${fails} failed`); await b.close(); process.exit(fails ? 1 : 0);
})();
