// Print for this drill (Tim 23 Dec): the sheets beside every step of Run a drill, and on the pause bar
//   - the drill's own answer sheet, its practice page when its facts have one, Mixed / By section / Single skill
//   - packets for 1 to 10 days: a page for each day, Monday to Friday for 5, the answer keys at the end
//   - no problem twice side by side on any day; the code on a page rebuilds that very page in Mark a sheet
//   node lessons/_kit/handoff/team/tests/nf_drillsheets_test.js PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), B = `http://localhost:${+(process.argv[2] || 8977)}`;
let fails = 0, passes = 0; const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch();
  const start = async (set, lesson, size) => {
    const x = await b.newContext({ viewport: size || { width: 1766, height: 830 } }), p = await x.newPage(); p.on('pageerror', e => ok(false, 'page error ' + e.message));
    await p.addInitScript(s => { window.print = () => { }; if (!localStorage.getItem('awsajNF:set')) localStorage.setItem('awsajNF:set', JSON.stringify(Object.assign({ sec: 7, count: 10, round: 'one', who: 'class', answer: 'paper', beeps3: false, scard: false, echoEnd: false, sound: 'off', oneBy: 1, tfirst: false }, s))); }, set || {});
    await p.goto(`${B}/lessons/${lesson || 'g1-measure-in-centimetres'}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajNF && document.getElementById('apNF'), null, { timeout: 30000 }); await p.waitForTimeout(800);
    p.q = s => p.locator('#nfRoot ' + s); p.step = n => p.q(`[data-act=rdgo][data-s="${n}"]`).first().click();
    p.run = async () => { await p.evaluate(() => window.AwsajNF.open('run')); await p.q('.rdside iframe[srcdoc]').first().waitFor({ state: 'attached' }); };
    p.names = () => p.q('.sh > b').allInnerTexts();
    // press Print on one sheet: what the new tab holds
    p.sheets = async i => { const [w] = await Promise.all([x.waitForEvent('page'), p.q('.sh > .b').nth(i).click()]); await w.waitForSelector('.paper, .sheet', { timeout: 15000 }); await w.waitForTimeout(200);
      const r = await w.evaluate(() => [...document.querySelectorAll('.paper, .sheet')].map(e => ({ t: e.innerText.replace(/\s+/g, ' '), key: e.classList.contains('key'), cells: [...e.querySelectorAll('.c')].map(c => c.innerText.replace(/\s+/g, ' ')) }))); await w.close(); return r; };
    return p;
  };
  const tests = [
    async () => {   // every step, every sheet
      const p = await start(); await p.run();
      for (const n of [1, 2, 3, 4]) { await p.step(n); await p.waitForTimeout(300); ok((await p.names()).join() === 'Recording paper,Mixed,By section,Single skill', 'step ' + n + ' shows the four sheets: ' + await p.names());
        const f = await p.evaluate(() => { const r = document.getElementById('nfRoot').shadowRoot, s = r.querySelector('.rdside').getBoundingClientRect(); return [...r.querySelectorAll('.sh > .b')].every(e => { const q = e.getBoundingClientRect(); return q.bottom <= s.bottom && q.right <= s.right; }); }); ok(f, 'step ' + n + ': every Print button in view'); }
      await p.step(3); await p.q('[data-act=rdsec][data-v="7"]').click(); await p.step(4); await p.q('[data-act=rdnext]').click(); await p.waitForTimeout(300); ok(await p.q('.sh').count() === 4 && await p.q('.rdstart').isVisible(), 'Ready: the sheets and Start');
      ok(/recording paper/i.test((await p.sheets(0))[0].t), 'Recording paper prints');
      const m = await p.sheets(1); ok(m.length === 2 && !m[0].key && m[1].key, 'Mixed: a page and its key');
      const s = await p.sheets(2); ok(/Sections/.test(s[0].t), 'By section prints'); const e = await p.sheets(3); ok(e.length === 8 && e.filter(x => x.key).length === 4, 'Single skill: a page and a key for each of 4 skills ' + e.length);
      await p.q('[data-act=shkey]').click(); await p.waitForTimeout(200); ok((await p.sheets(1)).length === 1, 'no key when Answer key is off'); await p.context().close();
    },
    async () => {   // packets
      const p = await start(); await p.run(); await p.q('[data-act=shdays][data-v="5"]').click(); await p.waitForTimeout(300);
      const m = await p.sheets(1), D = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']; ok(m.length === 10 && D.every((d, i) => m[i].t.includes(d) && !m[i].key && m[i + 5].t.includes(d) && m[i + 5].key), '5 days: Monday to Friday, then the keys');
      const twice = m.slice(0, 5).reduce((n, x) => n + x.cells.filter((c, i) => i && c.replace(/^\d+ /, '') === x.cells[i - 1].replace(/^\d+ /, '')).length, 0); ok(m[0].cells.length > 10 && twice === 0, 'no problem twice side by side: ' + twice + ' of ' + m[0].cells.length);
      const e = await p.sheets(3); ok(e.length === 40 && e.slice(0, 4).every(x => x.t.includes('Monday')) && e.slice(4, 8).every(x => x.t.includes('Tuesday')) && e.slice(20).every(x => x.key), 'Single skill: every skill of Monday, then of Tuesday, the keys last');
      await p.q('[data-act=shdays][data-v="3"]').click(); await p.waitForTimeout(300); const t = await p.sheets(1); ok(t.length === 6 && /Day 2/.test(t[1].t), '3 days: Day 1 to Day 3');
      // the code of day 4 in Mark a sheet
      await p.q('[data-act=shdays][data-v="5"]').click(); await p.waitForTimeout(300); const w = await p.sheets(1), code = /Code (NF-[\w-]+)/.exec(w[3].t)[1]; ok(/-4$/.test(code), 'day 4 has its own code ' + code);
      await p.goto(`${B}/lessons/g1-measure-in-centimetres/index.html?layout=aplus&bar=simple&nf=mark&c=${code}`); await p.waitForFunction(() => { const r = document.getElementById('nfRoot'); return r && r.shadowRoot && /\d+ of \d+|\d [+−]/.test(r.shadowRoot.textContent); }, null, { timeout: 30000 }); await p.waitForTimeout(500);
      await p.q('[data-act=mstart]').click(); await p.waitForTimeout(800); 
      const norm = c => c.replace(/^\d+ /, '').replace(/[\s□=]/g, ''), day = w[3].cells.map(norm); let hit = 0;
      for (let i = 0; i < 6; i++) { const t = await p.evaluate(() => document.getElementById('nfRoot').shadowRoot.querySelector('.nf').innerText.replace(/\s+/g, ' ')), q = (/of \d+ (\d+ .*?) Students check/.exec(t) || [])[1] || t; if (norm(q) === day[i]) hit++; else console.log('   ', i + 1, norm(q), day[i]); await p.keyboard.press('ArrowRight'); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(150); }
      ok(hit === 6, `the board shows the page of day 4 (${hit} of 6)`); await p.context().close();
    },
    async () => {   // the other drills, a small screen
      const p = await start({ round: 'four' }, 'g4-factors', { width: 1366, height: 768 }); await p.run(); ok((await p.names())[0] === 'Answer sheet' && (await p.names()).includes('Mixed') || (await p.names()).includes('Practice sheet'), 'Four boxes: ' + await p.names());
      ok(/four/i.test((await p.sheets(0))[0].t), 'the four-box answer sheet prints'); await p.step(2); await p.q('[data-act=rddrill][data-v=chain]').click(); await p.waitForTimeout(500); ok(/chain/i.test((await p.sheets(0))[0].t), 'the chain answer sheet prints');
      await p.q('[data-act=rddrill][data-v=one]').click(); await p.waitForTimeout(300); ok(!(await p.names()).includes('Recording paper'), 'One student needs no recording paper'); await p.context().close();
      const s = await start({}, null, { width: 1280, height: 680 }); await s.run(); await s.step(4); await s.q('[data-act=rdnext]').click(); await s.waitForTimeout(300);
      ok(await s.evaluate(() => { const r = document.getElementById('nfRoot').shadowRoot, q = r.querySelector('.rdstart').getBoundingClientRect(), f = r.querySelector('.rdfoot').getBoundingClientRect(); return q.bottom <= f.top; }), 'a small screen: Start in view without scrolling');
      await s.context().close();
    },
    async () => {   // paused in a round; K
      const p = await start(); await p.evaluate(() => window.AwsajNF.open('pick')); await p.waitForTimeout(400); await p.evaluate(() => window.AwsajNF.act({ act: 'play', who: 'class' })); await p.locator('#nfRoot [data-act=asksec][data-v="7"]').click(); await p.waitForSelector('#nfRoot .bigf'); const f = await p.q('.bigf').innerText();
      await p.q('button.left').click(); await p.q('[data-act=adjsh]').click(); await p.q('.shover iframe[srcdoc]').first().waitFor({ state: 'attached' }); ok(await p.q('.shover .sh').count() === 4, 'Sheets on the pause bar'); ok((await p.sheets(1)).length === 2, 'they print while the round waits');
      ok(await p.q('.adj').count() === 1, 'still paused after a print'); await p.q('[data-act=adjsh]').click(); ok(await p.q('.shover').count() === 0, 'Sheets again closes them'); await p.q('.adj .go').click(); ok(await p.q('.adj').count() === 0 && await p.q('.bigf').innerText() === f, 'the round goes on with the same problem'); await p.context().close();
      const k = await start({}, 'k-1-less'); await k.run(); await k.step(2); ok(await k.q('.sh').count() >= 2, 'Kindergarten: ' + await k.names()); ok((await k.sheets((await k.names()).length - 1)).length >= 1, 'a Kindergarten sheet prints'); await k.context().close();
    },
    async () => {   // Practice a skill: print it or run it as a drill
      const p = await start({ round: 'four' }); await p.evaluate(() => window.AwsajNF.open('pick')); await p.q('.prs iframe[srcdoc]').first().waitFor({ state: 'attached' }); ok(/Practice a skill/.test(await p.q('.fnav').innerText()), 'the tab is named Practice a skill');
      ok(await p.q('.prs .sh').count() === 4 && await p.q('[data-act=rdrun]').count() === 4, 'print it, or run it: 4 sheets and 4 drills'); ok(await p.q('[data-act=rdrun]').last().evaluate(e => { const c = e.closest('.card').getBoundingClientRect(); return e.getBoundingClientRect().bottom <= c.bottom + 1; }), 'the drills are in view');
      ok((await p.sheets(1)).length === 2, 'Mixed prints from here'); const rec = await p.evaluate(() => JSON.parse(localStorage.getItem('awsajNF:sheets') || '{}').recent || []); ok(rec.length === 1 && /Mixed/.test(rec[0].title) && /^NF-/.test(rec[0].code), 'the print is kept in My sheets, Recently printed');
      await p.q('[data-act=rdrun][data-v=chain]').click(); await p.waitForTimeout(300); ok(await p.q('.rdstart').isVisible() && /Chain/i.test(await p.q('.rdsent').innerText()), 'Chain: ready to start ' + await p.q('.rdsent').innerText());
      for (const [k, n] of [['eight', 'Eight-up'], ['ladder20', 'Ladder of 20'], ['nod', 'Number of the Day']]) { await p.evaluate(() => window.AwsajNF.open('pick')); await p.q(`[data-act=pstyle][data-v=${k}]`).click(); await p.q('.ptile.on').waitFor(); ok((await p.q('.ptile.on').innerText()).includes(n), n + ' opens ready to print'); } await p.evaluate(() => window.AwsajNF.open('pick')); await p.q('.pick [data-act=unpick]').click(); await p.waitForTimeout(200); { const t = await p.q('.pra').innerText(); ok(await p.q('.prs').count() === 0 && /(Check|Pick|Tap|Choose) /.test(t), 'nothing picked: it says what to do ' + t.slice(0, 200)); }; await p.context().close();
    },
    async () => {   // what, why and when: every drill, every style of paper
      const p = await start(); await p.run(); await p.step(2); const card = async (b, n) => { await b.click(); const t = await p.q('.gdlg').innerText(); ok(['What it is', 'Why use it', 'When to use it'].every(x => t.includes(x)) && !/undefined|null/.test(t), n + ': the card says what, why and when'); return t; };
      for (const v of ['d_paper', 'd_four', 'd_chain', 'd_one', 'ans', 'across', 'sections', 'each']) { const t = await card(p.q(`.gq[data-v=${v}]`).first(), v); await p.keyboard.press('Escape'); ok(await p.q('.gdlg').count() === 0 && await p.evaluate(() => window.AwsajNF.isOpen()), v + ': Esc closes the card only'); if (v === 'd_chain') ok(/8, then × 2 is 16/.test(t), 'the chain example'); }
      await p.evaluate(() => window.AwsajNF.open('print')); await p.q('.ptile').first().waitFor(); const n = await p.q('.ptile').count(); ok(n >= 12 && await p.q('.ptiles .gq').count() === n, 'every page type has a ? ' + n);
      for (let i = 0; i < n; i++) { await card(p.q('.ptiles .gq').nth(i), 'page ' + i); await p.q('[data-act=guidex]').click(); } ok(await p.q('.ptile.on').count() === 1, 'reading about a page does not choose it');
      await p.q('[data-psub=rec]').first().click(); await p.waitForTimeout(300); const m = await p.q('.recs .gq').count(); ok(m === 4, 'the answer sheets too ' + m); for (let i = 0; i < m; i++) { await card(p.q('.recs .gq').nth(i), 'answer sheet ' + i); await p.q('.gov').click({ position: { x: 8, y: 8 } }); } ok(await p.q('.gdlg').count() === 0, 'a tap outside closes it'); await p.context().close();
    },
  ];
  await Promise.all(tests.map(t => t().catch(e => ok(false, String(e.message).split('\n')[0] + ' ' + (e.stack.match(/test\.js:\d+/) || ''))))); await b.close();
  console.log(`nf_drillsheets: ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
