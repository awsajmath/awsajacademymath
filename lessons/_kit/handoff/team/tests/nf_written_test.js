// Written methods in Number Fluency (Tim 25 Dec): where it shows, the board step by step, the paper and its key
//   node lessons/_kit/handoff/team/tests/nf_written_test.js PORT      (the math of every week: lessons/_kit/check_nfwritten.js)
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), B = `http://localhost:${+(process.argv[2] || 8977)}`;
let fails = 0, passes = 0; const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch();
  const home = async (g, day, w = 1500, h = 900) => { const c = await b.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block' }), p = await c.newPage(); p.on('pageerror', e => ok(false, g + ' page error ' + e.message));
    await p.addInitScript(([g, day]) => { localStorage.setItem('awsajNF:home', JSON.stringify({ g, l: 9 })); window.AWSAJ_TODAY = day; }, [g, day]);
    await p.goto(B + '/number-fluency.html'); await p.waitForSelector('[data-do=rec]'); return { c, p }; };
  const digits = p => p.evaluate(() => [...document.getElementById('nfRoot').shadowRoot.querySelectorAll('.wmbd .wmr.hr .wmd:not(.cut)')].map(x => x.textContent).join(''));
  await Promise.all([
    ...['PK', 'K', 'G1', 'G2'].map(async g => { const { c, p } = await home(g, '2027-01-05'); ok(await p.locator('[data-do=written]').count() === 0, g + ': no Written methods'); await c.close(); }),
    ...[['G3', 1500, 900], ['G4', 1920, 1080], ['G5', 1180, 700]].map(async ([g, w, h]) => {
      const { c, p } = await home(g, '2027-01-05', w, h), R = s => p.locator('#nfRoot ' + s);
      await p.click('[data-do=written]'); await R('.wmcard').first().waitFor(); ok(await R('.wmcard').count() === 3, g + ': 3 problems');
      ok(await p.evaluate(() => [...document.getElementById('nfRoot').shadowRoot.querySelectorAll('.wmcard')].every(x => x.scrollWidth <= x.clientWidth)), g + ': the cards fit');
      const [q] = await Promise.all([c.waitForEvent('page'), R('[data-act=wm-print]').click()]); await q.waitForSelector('.sheet.key');
      const paper = await q.evaluate(() => ({ n: document.querySelectorAll('.sheet').length, blue: document.querySelectorAll('.sheet:not(.key) .wmw').length, eq: [...document.querySelectorAll('.eq')].map(x => x.textContent), out: [...document.querySelectorAll('.cd')].filter(x => { const r = x.getBoundingClientRect(), k = x.querySelector('.wm').getBoundingClientRect(); return k.left < r.left || k.right > r.right || k.bottom > r.bottom || k.top < r.top + 40; }).length }));
      ok(paper.n === 2 && !paper.blue && !paper.out, g + ': one page and its key, no answers on page 1, all inside ' + JSON.stringify(paper));
      const pdf = (await q.pdf({ preferCSSPageSize: true })).toString('latin1'); ok((pdf.match(/\/Type\s*\/Page[^s]/g) || []).length === 2, g + ': 2 printed pages'); await q.close();
      await R('[data-act=wm-go].rdgo').click(); await R('.wmbd').waitFor(); await p.waitForTimeout(400);
      ok(await R('.nfp').isVisible(), g + ': the pens are there'); ok(await R('#nfBar').count() === 0, g + ': no timer');
      for (let i = 0; i < 3; i++) {
        ok(await R('.wmbd .wmw').count() === 0, g + ' ' + (i + 1) + ': starts with no answer');
        let steps = 0; while (!/Answer/.test(await R('.wmcap .kick').textContent()) && steps++ < 40) { await p.keyboard.press('Space');
          const f = await p.evaluate(() => { const s = document.getElementById('nfRoot').shadowRoot, a = s.querySelector('.wmbd .wm').getBoundingClientRect(), b = s.querySelector('.wmbd .pc').getBoundingClientRect(), n = s.querySelector('.wmbd .n').getBoundingClientRect(), t = s.querySelector('.wmcap'); return a.left >= n.right && a.right <= b.right && a.bottom <= b.bottom && a.top >= b.top && t.scrollHeight <= t.clientHeight + 1; }); if (!f) { ok(false, `${g} ${i + 1} step ${steps}: does not fit`); break; } }
        const eq = await R('.wmcap p').textContent(); ok(paper.eq[i] + '.' === eq, `${g}: board "${eq}" and paper "${paper.eq[i]}"`);
        ok(await digits(p) === eq.split('= ')[1].replace(/\D/g, ''), g + ': the grid shows the answer');
        await p.keyboard.press('ArrowLeft'); ok(!/Answer/.test(await R('.wmcap .kick').textContent()), g + ': Back'); await R('[data-act=wm-ans]').click(); await R('[data-act=wm-next]').click();
      }
      ok(await R('.wmcard').count() === 3, g + ': Finish goes back to the page');
      await R('.wmcard').nth(1).click(); ok(/2 of 3/.test(await R('.top small').textContent()), g + ': a card opens its problem'); await p.keyboard.press('Escape'); ok(await R('.wmcard').count() === 3, g + ': Esc');
      await c.close(); }),
    (async () => { const { c, p } = await home('G3', '2026-09-08'), R = s => p.locator('#nfRoot ' + s); await p.click('[data-do=written]'); await R('.wml').first().waitFor();
      ok(await R('.wmcard').count() === 0 && await R('[data-act=wm-print]').isDisabled(), 'Week 1: nothing before the lessons'); ok(/Comes up in Week 3/.test(await R('.wml').first().textContent()), 'says when');
      await R('[data-act=wm-had]').first().click(); ok(await R('.wmcard').count() === 3, '“We had this lesson” adds it'); await R('[data-act=wm-had]').first().click(); ok(await R('.wmcard').count() === 0, 'Undo'); await c.close(); })(),
    (async () => { const c = await b.newContext({ viewport: { width: 1500, height: 900 }, serviceWorkers: 'block' }), p = await c.newPage(); p.on('pageerror', e => ok(false, 'lesson page error ' + e.message));
      await p.addInitScript(() => { window.AWSAJ_TODAY = '2027-01-05'; });
      await p.goto(`${B}/lessons/g3-multiply-by-10/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajNF && document.querySelector('#apNF')); await p.evaluate(() => AwsajNF.open('mix').then(() => AwsajNF.act({ act: 'mix' })));
      const R = s => p.locator('#nfRoot ' + s); await R('.big[data-psub=written]').click(); await R('.wmcard').first().waitFor(); await R('.wmcard').first().click(); await R('.wmbd').waitFor(); await p.keyboard.press('ArrowRight'); ok(/Step 1/.test(await R('.wmcap .kick').textContent()), 'in a lesson: the board'); await p.evaluate(() => AwsajNF.close()); await p.evaluate(() => AwsajNF.open('print')); await p.waitForTimeout(500); ok(await R('.wmbd').count() === 0, 'closing ends the round'); await c.close(); })(),
  ]);
  await b.close(); console.log(`${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
