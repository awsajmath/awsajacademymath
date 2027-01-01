// Print over Number Fluency starts with its own sheets, and odd / even give nothing away (Tim 24 Dec)
//   node lessons/_kit/handoff/team/tests/nf_printmenu_test.js PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), B = `http://localhost:${+(process.argv[2] || 8977)}`;
let fails = 0, passes = 0; const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const turns = a => a.slice(1).every((x, i) => x !== a[i]);   // odd, even, odd, even ...
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 1500, height: 900 }, serviceWorkers: 'block' }), p = await c.newPage();
  p.on('pageerror', e => ok(false, 'page error ' + e.message));
  await p.addInitScript(() => { if (window !== top || localStorage.getItem('awsajNF:set')) return; localStorage.setItem('awsajNF:set', JSON.stringify({ sec: 'tap', count: 10, round: 'four', who: 'class', answer: 'paper', scard: false, echoEnd: false, sound: 'off', oneBy: 1, reveal: 'box' }));
    sessionStorage.setItem('awsajNF:picks:g2-multiplication-equal-groups', JSON.stringify([{ g: 'G2', k: 'S', id: 'G2-x-oddeven' }, { g: 'G2', k: 'S', id: 'G2-c-dbl' }])); });
  await p.goto(`${B}/lessons/g2-multiplication-equal-groups/index.html?layout=aplus&bar=simple`);
  await p.waitForFunction(() => window.AwsajNF && document.querySelector('#apHdrPrint')); await p.waitForTimeout(1500);
  const first = async () => { await p.waitForSelector('#navPrintBox .pz-list > *'); return p.evaluate(() => { const e = document.querySelector('#navPrintBox .pz-list').firstElementChild; return e.className; }); };
  await p.click('#apHdrPrint'); ok(!/pm-nf/.test(await first()), 'in the lesson, Print has the lesson papers only'); await p.keyboard.press('Escape');
  await p.evaluate(() => window.AwsajNF.open('pick')); await p.waitForTimeout(500);
  await p.evaluate(() => window.AwsajNF.act({ act: 'play', who: 'class' })); await p.locator('#nfRoot [data-act=asksec][data-v="20"]').click(); await p.waitForTimeout(4500);
  await p.click('#apHdrPrint'); await p.waitForSelector('[data-nfp]');
  ok(/pm-nf/.test(await first()), 'in Number Fluency, its sheets come first');
  ok(await p.locator('#navPrintBox .t-sheet').count() === 1, 'the lesson papers are still under them');
  await p.click('[data-nfd="3"]'); ok(await p.evaluate(() => AwsajNF.prints().days === 3), 'days'); await p.click('[data-nfd="1"]');
  await p.click('[data-nfk]'); ok(await p.evaluate(() => !AwsajNF.prints().key), 'answer key off'); await p.click('[data-nfk]');
  const kinds = await p.evaluate(() => { const n = AwsajNF.prints(); return [...n.main, ...n.more].map(x => x[0]); }); ok(kinds.length > 4, 'more kinds of sheet');
  await p.click('[data-act=nfmore]');
  for (const k of kinds) { if (!await p.locator('#navPrintBox.open').count()) await p.click('#apHdrPrint');
    const [q] = await Promise.all([c.waitForEvent('page'), p.click(`[data-nfp=${k}]`)]); await q.waitForSelector('.sheet, .paper', { timeout: 8000, state: 'attached' }).catch(() => ok(false, k + ': no page')); passes++; await q.close(); }
  ok(await p.locator('#nfRoot .fb').count() === 4, 'the round keeps its place');
  // boxes
  ok(await p.evaluate(() => ['odd', 'even'].map(a => (AwsajNF.factHTML({ t: 'Is 5 odd or even? □', a }, false).match(/<i>/g) || []).length).join() === '4,4'), 'odd and even both have 4 boxes');
  ok(await p.evaluate(() => { const w = ['odd', 'even'].map(a => /min-width:[\d.]+mm/.exec(AwsajNFPrint.K.box(a))[0]); return w[0] === w[1]; }), 'printed boxes are the same size');
  // order: over many sheets and rounds the answers do not take turns
  const r = await p.evaluate(async () => { const D = await AwsajNF.loadV('G2'), f = D.skills.find(s => s.id === 'G2-x-oddeven').facts, P = [{ name: 'Odd or even', level: 0, grade: 'G2', facts: f }], out = { board: [], bad: [] };
    for (let i = 0; i < 30; i++) out.board.push(AwsajNF.facts([{ g: 'G2', k: 'S', id: 'G2-x-oddeven' }], 10).map(x => x.a));
    out.sheets = {}; for (const t of ['across', 'sprint', 'eight', 'ladder20', 'hwhalf']) { out.sheets[t] = []; for (let s = 0; s < 12; s++) { const d = new DOMParser().parseFromString(AwsajNFPrint.doc(t, P, { count: 'fit', timer: 0, key: false, keys: 'none', sets: 1, code: 2000 + s, fresh: true, mix: true, fonts: '' }).html, 'text/html'); out.sheets[t].push([...d.body.textContent.matchAll(/Is (\d+) odd or even/g)].map(m => m[1] % 2)); } }
    const one = m => AwsajNFPrint.doc('across', P, { count: 'fit', timer: 0, key: false, keys: 'none', sets: 1, code: 2001, mix: m, fonts: '' }).html; out.old = one(false) === one(undefined) && one(false) !== one(true);
    out.instr = /Write odd or even in each box/.test(one(true)); return out; });
  ok(r.board.filter(turns).length <= 2, 'board rounds: ' + r.board.filter(turns).length + ' of 30 take turns');
  for (const t in r.sheets) ok(r.sheets[t][0].length > 5 && r.sheets[t].filter(turns).length <= 1, t + ' sheets: ' + r.sheets[t].filter(turns).length + ' of 12 take turns, ' + r.sheets[t][0].length + ' problems');
  ok(r.old, 'a sheet printed before keeps its order'); ok(r.instr, 'the line says what to write');
  // the code on a new sheet rebuilds the same problems for Mark with the class
  const [q] = await Promise.all([c.waitForEvent('page'), p.evaluate(() => AwsajNF.print('across'))]); await q.waitForTimeout(700);
  const sheet = await q.evaluate(() => ({ code: (document.body.textContent.match(/NF-\d{4}-[0-9A-Z]+/) || [])[0], t: [...document.querySelectorAll('.sheet:not(.key)')][0].querySelector('.c .h').textContent, n: document.querySelectorAll('.sheet:not(.key) .c').length, all: [...document.querySelectorAll('.sheet:not(.key) .c')].map(x => x.textContent.replace(/\s/g, '')) }));
  const p2 = await c.newPage(); await p2.goto(`${B}/lessons/g2-multiplication-equal-groups/index.html?layout=aplus&bar=simple&nf=mark&c=${sheet.code}`); await p2.waitForTimeout(5000);
  const txt = await p2.evaluate(() => (document.querySelector('#nfRoot') && document.querySelector('#nfRoot').shadowRoot ? document.querySelector('#nfRoot').shadowRoot : document.querySelector('#nfRoot')).innerHTML);
  console.log('  sheet', sheet.code, sheet.n, sheet.all.slice(0, 4).join(' | ')); if (process.env.SHOT) await p2.screenshot({ path: process.env.SHOT });
  ok(sheet.code && txt.includes(sheet.code), 'the code opens the sheet to mark');
  await b.close(); console.log(`${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
