// Number Fluency: only choices that work (second audit, 26 Dec: 26-08-03, 05, 06, 08, 09, 10).   node nf_choices_test.js PORT
//  - Chain is offered on every level where the board can make three chains, and on no other; a saved Chain never ends on an empty screen
//  - PK4 and K: the page shows the drill that starts
//  - Say it and One student start with the answer hidden
//  - every problem number of a round fits in the top bar, with 10, 20 and 30 problems, on a small laptop
//  - "Type a code" on Print takes the whole code and brings the same sheet back; a wrong code says so
//  - on the Number Fluency page the Help and Feedback buttons of the page are not over the panel; Help explains the screen that is open
require('./teacher_view.js');
const { chromium } = require('playwright'), B = `http://127.0.0.1:${process.argv[2] || 8000}/`;
let good = 0, bad = 0; const ok = (c, m) => { if (c) good++; else { bad++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch(), errs = [], S = 'document.querySelector("#nfRoot").shadowRoot';
  const open = async (g, l, set) => { const c = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' }); await c.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await c.addInitScript(([g, l, set]) => { sessionStorage.setItem('awsajSeen', '1'); localStorage.setItem('awsajNF:home', JSON.stringify({ g, l })); if (set) localStorage.setItem('awsajNF:set', JSON.stringify(set)); }, [g, l, set]);
    const p = await c.newPage(); p.setDefaultTimeout(15000); p.on('pageerror', e => errs.push(String(e).slice(0, 160))); await p.goto(B + 'number-fluency.html'); await p.waitForFunction(() => window.AwsajNF && document.querySelector('[data-drill]')); if (!/^P?K$/.test(g)) await p.waitForFunction(() => window.AwsajNFPrint && window.AwsajNFPrint.ready); await p.waitForTimeout(300); return p; };
  const has = (p, q) => p.evaluate(`[...${S}.querySelectorAll(${JSON.stringify(q)})].some(e => e.getClientRects().length)`), tap = async (p, q) => { await p.evaluate(`${S}.querySelector(${JSON.stringify(q)}).click()`); await p.waitForTimeout(250); }, text = p => p.evaluate(`${S}.querySelector('.nf').innerText`);
  const jobs = {
    async chain() {
      const p = await open('G5', 1, { round: 'chain', csteps: 10, oneBy: 1 });
      const R = await p.evaluate(async () => { const out = []; for (const g of ['G1', 'G2', 'G3', 'G4', 'G5']) { const D = await AwsajNF.loadV(g); for (const L of D.levels) { AwsajNF.home(g, L.l); out.push([g, L.l, AwsajNF.state().chain, [5, 8, 10].some(n => AwsajNFPrint.plan('chains', [{ facts: L.facts }], { steps: n }).ok)]); } } return out; });
      ok(R.length === 90, 'levels ' + R.length); R.forEach(([g, l, a, w]) => ok(a === w, `${g} level ${l}: Chain ${a ? 'is' : 'is not'} offered`)); ok(R.some(x => x[2]) && R.some(x => !x[2]), 'some levels have a chain, some do not');
      const no = R.filter(x => !x[2]), yes = R.filter(x => x[2]); console.log('  no chain:', no.map(x => x[0] + '.' + x[1]).join(' '));
      for (const [g, l] of [no[0], no[no.length - 1], ...yes.filter((x, i) => i % 6 === 0), ...yes.filter(x => x[0] === 'G4' || x[0] === 'G5')]) {
        const q = await open(g, l, { round: 'chain', csteps: 10, sec: 'tap', beeps3: false, scard: false, oneBy: 1, who: 'class' }), w = `${g} level ${l}`, off = no.some(x => x[0] === g && x[1] === l);
        ok(await q.evaluate(() => !!document.querySelector('[data-drill=chain]')) === !off, w + ': the page ' + (off ? 'has no' : 'has') + ' Chain');
        await q.evaluate(() => AwsajNF.open('mix').then(() => AwsajNF.act({ act: 'play', who: 'class' }))); await q.waitForFunction(`${S}.querySelector('[data-act=asksec]')`); await tap(q, '[data-act=asksec][data-v=tap]'); await q.waitForFunction(`${S}.querySelector('.bigf,.cbig')`).catch(() => 0);
        ok(off ? await has(q, '.bigf') : await has(q, '.cbig'), `${w}: ${off ? 'a round starts' : 'a chain starts'}`); ok(!/no whole-number steps/.test(await text(q)), w + ': no empty screen'); await q.context().close();
      }
      // Grade 5 level 15 has few steps for a chain: every one of 12 rounds must start (it was about half of them, 28 Dec)
      const t = await open('G5', 15, { round: 'chain', csteps: 10, sec: 'tap', beeps3: false, scard: false, oneBy: 1, who: 'class' }); await t.evaluate(() => AwsajNF.loadV('G5')); let empty = 0;
      for (let i = 0; i < 12; i++) { await t.evaluate(() => AwsajNF.open('mix').then(() => AwsajNF.act({ act: 'play', who: 'class' }))); await t.waitForFunction(`${S}.querySelector('[data-act=asksec]')`); await tap(t, '[data-act=asksec][data-v=tap]'); await t.waitForFunction(`${S}.querySelector('.cbig,.csay')`); if (/no whole-number steps/.test(await text(t))) empty++; await t.evaluate(() => AwsajNF.close()); }
      ok(!empty, `G5 level 15: 12 chain rounds start (${empty} were empty)`); await t.context().close();
      const d = await open(no[0][0], no[0][1]); await d.evaluate(() => AwsajNF.open('run')); await d.waitForTimeout(400); await tap(d, '[data-act=rdnext]'); ok(!(await has(d, '[data-v=chain]')) && /Not for these skills: Chain/.test(await text(d)), 'Run a drill: no Chain, and it says why'); await d.context().close(); await p.context().close();
    },
    async kids() {
      for (const g of ['PK', 'K']) { const p = await open(g, 3); ok(await p.evaluate(() => document.querySelector('[data-drill].on').dataset.drill) === 'say', g + ': the page shows Say it'); ok(!(await p.$('[data-drill=chain]')), g + ': no Chain');
        await p.click('[data-drill=four]'); await p.waitForTimeout(200); ok(await p.evaluate(() => document.querySelector('[data-drill].on').dataset.drill) === 'four', g + ': the first tap on Four boxes stays'); await p.context().close(); }
    },
    async answer() {
      for (const [g, who] of [['K', 'class'], ['G2', 'one']]) { const p = await open(g, 3, who === 'one' ? { oneBy: 1, scard: false, beeps3: false } : { oneBy: 1, scard: false, beeps3: false, answer: 'say', kSay: 1 });
        await p.evaluate(w => AwsajNF.open('mix').then(() => AwsajNF.act({ act: 'play', who: w })), who); await p.waitForFunction(`${S}.querySelector('[data-act=asksec]')`); await tap(p, '[data-act=asksec][data-v=tap]'); await p.waitForFunction(`${S}.querySelector('[data-act=hideans]')`);
        const t = () => p.evaluate(`${S}.querySelector('[data-act=hideans]').innerText`); ok(/•••/.test(await t()) && /tap to show/.test(await t()), `${g} ${who}: the answer starts hidden`); await tap(p, '[data-act=hideans]'); ok(!/•••/.test(await t()), `${g} ${who}: one tap shows it`); await p.context().close(); }
    },
    async dots() {
      for (const w of [1280, 1366, 1920]) for (const n of [10, 20, 30]) { const p = await open('K', 3, { oneBy: 1, scard: false, beeps3: false, answer: 'say', kSay: 1, count: n }); await p.setViewportSize({ width: w, height: 768 });
        await p.evaluate(() => AwsajNF.open('mix').then(() => AwsajNF.act({ act: 'play', who: 'class' }))); await p.waitForFunction(`${S}.querySelector('[data-act=asksec]')`); await tap(p, '[data-act=asksec][data-v=tap]'); await p.waitForFunction(`${S}.querySelector('[data-act=hideans]')`);
        const cut = await p.evaluate(`(() => { const s = ${S}.querySelector('.steps'), b = s.getBoundingClientRect(), N = [...s.querySelectorAll('.n')]; return [N.length, N.filter(e => { const r = e.getBoundingClientRect(); return r.right > b.right + 1 || r.bottom > b.bottom + 1 || r.top < b.top - 1; }).length]; })()`);
        ok(cut[0] === n && !cut[1], `${w} wide, ${n} problems: ${cut[0]} numbers, ${cut[1]} cut off`); await p.context().close(); }
    },
    async code() {
      const p = await open('G3', 8), more = async () => { if (!await has(p, '.pcodechip')) await tap(p, '[data-act=more]'); await p.waitForFunction(`${S}.querySelector('.pcodechip')`); }, chip = async () => { await more(); return p.evaluate(`${S}.querySelector('.pcodechip').innerText`); }, type = async v => { await more(); await p.locator('.pcode').click(); await p.keyboard.type(v); await p.keyboard.press('Enter'); await p.waitForTimeout(700); };
      await p.evaluate(() => AwsajNF.open('pick')); await p.waitForFunction(`${S}.querySelector('[data-act=more]')`); await tap(p, '[data-act=more]'); await p.waitForFunction(`${S}.querySelector('.pcodechip')`); await p.waitForTimeout(500); const c = await chip(); ok(/^NF-\d{4}-\w{5,}/.test(c), 'a full code: ' + c);
      await tap(p, '[data-act=pnew]'); ok(await chip() !== c, 'New problems: another code'); await type(c); ok(await chip() === c, 'the whole code brings the sheet back');
      await type('NF-1234-WRONG'); ok(/Not found/.test(await p.evaluate(`${S}.querySelector('.pcode').placeholder`)) && await chip() === c, 'a wrong code says Not found'); await type('4821'); ok(/^NF-4821-/.test(await chip()), 'four numbers still work'); await p.context().close();
    },
    async help() {
      const p = await open('G3', 8), here = () => p.evaluate(() => new Promise(r => AwsajHelp.words(() => r(AwsajHelp.here()[0])))), pill = () => p.evaluate(() => ['awHelpBtn', 'sfbBtn'].some(i => { const e = document.getElementById(i); return e && e.getClientRects().length; }));
      ok(await pill() && await here() === 'nf', 'the page itself: the Help button, and Help for the page');
      const go = async (id, act, w) => { await act(); await p.waitForTimeout(700); ok(await here() === id, `${w}: Help is about ${await here()}`); ok(!(await pill()), w + ': nothing over the panel'); ok(await has(p, '[data-act=help]'), w + ': Help is at the top');
        const fits = await p.evaluate(`[...${S}.querySelectorAll('.top .b,.fnav .b')].every(e => { const r = e.getBoundingClientRect(); return !r.width || (r.right <= innerWidth + 1 && r.left >= 0 && e.scrollWidth <= e.clientWidth + 2); })`); ok(fits, w + ': the top buttons fit');
        await tap(p, '[data-act=help]'); await p.waitForTimeout(400); await p.click('.ah-big'); await p.waitForTimeout(400); for (let i = 0; i < 9; i++) { const s = await p.evaluate(() => { const b = document.querySelector('.ah-run'); return b && [b.dataset.found, b.querySelector('.ah-t b').textContent, /Done/.test(b.querySelector('[data-ah=next]').textContent)]; }); if (!s) break; ok(s[0] === '1', `${w}: "${s[1]}" lights a part`); await p.click('[data-ah=next]'); await p.waitForTimeout(250); if (s[2]) break; } };
      await go('nf-sheets', () => p.evaluate(() => AwsajNF.open('pick')), 'Practice a skill'); await go('nf-rec', () => tap(p, '[data-tab=print]'), 'Recording paper'); await go('nf-written', () => tap(p, '[data-psub=written]'), 'Written methods');
      await go('nf-round', () => tap(p, '[data-act=wm-go]'), 'Written methods on the board'); await tap(p, '[data-act=wm-stop]'); await go('nf-run', async () => { await tap(p, '[data-tab=pick]'); await p.waitForTimeout(700); await tap(p, '[data-act=rdopen]'); }, 'The drill, step by step'); await go('nf-panel', () => tap(p, '[data-tab=mix]'), 'The mix');
      await go('nf-round', async () => { await p.evaluate(() => AwsajNF.act({ act: 'play', who: 'class' })); await p.waitForTimeout(500); await tap(p, '[data-act=asksec][data-v=tap]'); await p.waitForTimeout(500); if (await has(p, '[data-act=cardgo]')) await tap(p, '[data-act=cardgo]'); await p.waitForTimeout(3600); }, 'A round'); await p.context().close();
    }
  };
  const want = process.argv[3] ? process.argv[3].split(',') : Object.keys(jobs);
  await Promise.all(want.map(k => jobs[k]().catch(e => ok(false, k + ': ' + String(e.message).split('\n').slice(0, 2).join(' ')))));
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 3).join(' | ')); await b.close(); console.log(`nf_choices: ${good} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
})();
