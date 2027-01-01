// Today's skill first (Tim 27 Dec): in the lessons of fluency/today-<G>.json a round starts with 4 problems on the
// lesson's skill, no timer; then the time is asked; then the ladder. Every sum of every grade: lessons/_kit/check_nf_today.js;
// every set on screen: nf_today_look.js PORT all. This test plays the rounds, and looks at every 8th lesson of each grade.
//   (server from the repo root on PORT)  node lessons/_kit/handoff/team/tests/nf_today_test.js [PORT] [rounds | 1366 | 1920]   (one part only)
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const PART = process.argv[3] || '';
const { chromium } = require(PW), fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '../../../../..'), B = 'http://localhost:' + (process.argv[2] || 8123);
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const GR = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'], T = Object.fromEntries(GR.map(g => [g, JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/fluency/today-' + g + '.json'), 'utf8'))]));

/* ---- the data: 12 sets of 4 for every lesson, a short name */
global.window = {}; require(path.join(ROOT, 'lessons/player/nfcards.js')); const C = global.window.AwsajNFCards;
for (const g of GR) for (const [slug, raw] of Object.entries(T[g])) { const d = C.unpack(raw);
  ok(fs.existsSync(path.join(ROOT, 'lessons', slug)), slug + ': is a lesson'); ok(d.sets.length === 12 && d.sets.every(s => s.length === 4 && s.every(x => x[0] && String(x[1]).length)), slug + ': 12 sets of 4'); ok(d.name.split(' ').length <= 7, slug + ': a short name: ' + d.name); }

/* ---- the round */
(async () => {
  const b = await chromium.launch(), errs = [];
  const open = async (slug, set, vp, g) => {
    const p = await b.newPage({ viewport: vp || { width: 1366, height: 768 } }); p.on('pageerror', e => errs.push(slug + ' ' + e.message));
    await p.addInitScript(([s, g]) => { localStorage.setItem('awsaj_route', JSON.stringify({ g })); if (!localStorage.getItem('awsajNF:set')) localStorage.setItem('awsajNF:set', JSON.stringify(Object.assign({ sec: 7, count: 10, round: 'one', who: 'class', answer: 'paper', beeps3: false, scard: true, echoEnd: false, sound: 'off', oneBy: 1, reveal: 'box', kSay: 1 }, s))); }, [set || {}, g || 'G1']);
    await p.goto(`${B}/lessons/${slug}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajNF && document.getElementById('apNF'), null, { timeout: 30000 });
    await p.evaluate(() => AwsajNF.open('mix')); p.q = s => p.locator('#nfRoot ' + s); await p.q('.fdw, .playbox').first().waitFor(); return p;
  };
  const play = (p, who) => p.evaluate(w => AwsajNF.act({ act: 'play', who: w }), who || 'class');
  const fact = p => p.q('.sk').innerText();
  // cut or covered words of a card
  const cut = p => p.evaluate(() => { const r = document.querySelector('#nfRoot').shadowRoot; return [...r.querySelectorAll('.skh,.skw,.ski,.sky,.go,.tqa h2,.tqa p,.tqb')].filter(e => { const x = e.getBoundingClientRect(); return x.left < -1 || x.right > innerWidth + 1 || x.bottom > innerHeight + 1 || x.top < -1; }).map(e => e.className + ':' + e.innerText.slice(0, 40)).concat([...r.querySelectorAll('.skw,.skq')].filter(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline').map(e => 'wide ' + e.innerText)); });
  if (!PART || PART === 'rounds') {
  { // whole class, one at a time
    const p = await open('g1-add-by-making-10');
    ok(/Make 10 to add/.test(await p.q('.nftd').innerText()) && /no timer/i.test(await p.q('.nftd').innerText()), 'the panel names today’s skill');
    await play(p); await p.q('.skd').waitFor(); ok(!(await p.q('.tqa').count()), 'no time asked before today’s skill'); await p.q('[data-act=cardgo]').click();
    for (let i = 0; i < 4; i++) {
      ok(/Today’s skill: Make 10 to add/.test(await fact(p)), 'problem ' + (i + 1) + ' is today’s skill'); ok(!(await p.q('#nfBar').count()) && await p.q('#nfLeft').innerText() === 'No timer', 'problem ' + (i + 1) + ' has no timer');
      if (i === 1) { await p.q('.top [data-act=pause]').click(); ok(await p.q('.adj').count() === 1 && !(await p.q('[data-act=adjsec]').count()) && !(await p.q('[data-act=lvstep]').count()), 'paused: no seconds and no Easier in today’s skill'); await p.q('.adj .go').click(); }
      await p.q('[data-act=next]').click();
    }
    ok(/How long/.test(await p.q('.tqa h2').innerText()) && /6 from the ladder/.test(await p.q('.tqa p').innerText()) && await p.q('.tqb').count() === 8, 'the time is asked before the ladder');
    await p.q('[data-act=asksec][data-v="30"]').click(); ok(!/Today/.test(await fact(p)) && /^(30|29) s/.test(await p.q('#nfLeft').innerText()), 'problem 5 is the ladder, with the time');
    const t1 = await p.q('.bigf').innerText(); await p.q('.tstrip [data-act=lvstep][data-d="1"]').click(); ok(await p.q('.steps .n').count() === 10 && t1, 'Harder works in the ladder part');
    await p.q('.top [data-act=pause]').click(); await p.q('[data-act=adjsec][data-v=tap]').click(); await p.q('.adj .go').click(); for (let i = 0; i < 6; i++) await p.q('[data-act=next]').click();
    ok(await p.q('.box').count() === 10, '10 answers to mark'); await p.q('[data-act=again]').click(); await p.q('.skd').waitFor(); ok(!(await p.q('.tqa').count()), 'again: today’s skill first'); await p.keyboard.press('Escape');
    // switched off, or a skill of the teacher's own: as before
    await p.evaluate(() => { AwsajNF.open('set'); }); await p.waitForTimeout(300); await p.q('[data-tg=tfirst]').first().click(); await play(p); await p.q('.tqa').waitFor(); ok(!(await p.q('.nftd').count()), 'off: the time first, as before'); await p.close();
  }
  { const p = await open('g1-add-by-making-10'); await p.evaluate(() => AwsajNF.act({ act: 'topic', id: 'G1-w-b100' })); await p.waitForTimeout(400); await play(p); await p.q('.tqa').waitFor(); ok(true, 'own skills: as before'); await p.close(); }
  { // four boxes
    const p = await open('g1-subtract-across-10', { round: 'four' }); await play(p); await p.q('.skd').waitFor(); await p.q('[data-act=cardgo]').click(); await p.q('.fb').first().waitFor(); ok(!(await p.q('#nfBar').count()) && !(await p.q('.lvb').count()), 'four boxes: set 1 has no timer');
    await p.q('.fb').first().click(); ok(await p.q('.fb.on').count() === 1, 'four boxes: a tap shows the answer'); await p.q('[data-act=fnext]').click(); await p.q('.tqa').waitFor(); await p.q('[data-act=asksec][data-v="20"]').click(); ok(await p.q('#nfBar').count() === 1 && /Set 2 of 2/.test(await p.q('.top').innerText()), 'four boxes: set 2 is timed'); await p.close(); }
  { const p = await open('g1-add-by-making-10', { round: 'chain' }); ok(!(await p.q('.nftd').count()), 'chain: no change'); await play(p); await p.q('.tqa').waitFor(); await p.close(); }
  { // one student: a wrong one comes back, without a timer
    const p = await open('g1-bonds-to-10'); await play(p, 'one'); await p.q('.thumbs').waitFor(); await p.q('[data-m=r]').first().click(); await p.waitForTimeout(450); await p.q('[data-m=r]').first().click(); await p.waitForTimeout(450); await p.q('[data-m=w]').first().click(); await p.waitForTimeout(450); await p.q('[data-m=r]').first().click(); await p.q('.tqa').waitFor();
    await p.q('[data-act=asksec][data-v="30"]').click(); ok(await p.q('#nfBar').count() === 1, 'one student: the ladder is timed'); await p.q('[data-m=r]').first().click(); await p.waitForTimeout(450); ok(await p.q('.again').count() === 1 && !(await p.q('#nfBar').count()), 'one student: today’s problem comes back with no timer'); await p.close(); }
  { // step by step: a time that was picked is not asked again
    const p = await open('g1-add-by-making-10', { beeps3: true }); await p.evaluate(() => AwsajNF.act({ act: 'rdopen', s: 3 })); await p.q('.rd8').waitFor(); await p.q('[data-act=rdsec][data-v="15"]').click(); await p.q('[data-act=rdgo][data-s="4"]').first().click(); await p.q('[data-act=rdnext]').click(); ok(/first 4/i.test(await p.q('.rdready').innerText()), 'step by step: Ready says it'); await p.q('[data-act=rdstart]').click(); await p.q('[data-act=cardgo]').click();
    ok(await p.q('.bigf').count() === 1, 'no count down before today’s skill'); for (let i = 0; i < 4; i++) await p.q('[data-act=next]').click(); ok(!(await p.q('.tqb').count()) && /15 seconds/.test(await p.q('.tqa').innerText()), 'step by step: only Start'); await p.q('[data-act=ledgo]').click(); await p.q('.count').waitFor(); await p.q('#nfBar').waitFor(); await p.close(); }
  { // a lesson with no quick question (a map lesson): as before
    for (const s of ['pk-explore-mapping']) { const p = await open(s, {}, null, 'PK'); ok(!(await p.q('.nftd').count()), s + ': no change'); await play(p); await p.q('.tqa').waitFor(); await p.close(); } }
  }
  // every 8th lesson: Today, its card and problems fit at both sizes
  const L = GR.flatMap(g => Object.keys(T[g]).filter((x, i) => i % 8 === 3 && x.startsWith(g.toLowerCase() + '-')).map(x => [x, g]));
  for (const vp of [{ width: 1366, height: 768 }, { width: 1920, height: 1080 }]) if (!PART || +PART === vp.width) for (let i = 0; i < L.length; i += 3) await Promise.all(L.slice(i, i + 3).map(async ([s, g]) => {
    const p = await open(s, {}, vp, g), w = s + ' ' + vp.width; if (!(await p.q('.nftd').count())) { ok(false, w + ': no today\u2019s skill'); return p.close(); }
    await p.evaluate(() => AwsajNF.act({ act: 'done' })).catch(() => {}); await p.evaluate(() => AwsajNF.open('door')); await p.q('.fdgo').waitFor();
    ok(await p.q('.fdgo').evaluate(x => x.getBoundingClientRect().bottom <= x.closest('.fdl').getBoundingClientRect().bottom), w + ' Today: the Start button is in view');
    await play(p); await p.q('.skd').waitFor(); ok(await p.q('.steps').evaluate(x => x.scrollWidth <= x.clientWidth + 1), w + ' every problem number shows at the top');
    const c = await cut(p); ok(!c.length, w + ' card: ' + c.join(' | ')); await p.q('[data-act=cardgo]').click();
    for (let k = 0; k < 4; k++) { ok(await p.evaluate(() => { const r = document.querySelector('#nfRoot').shadowRoot, f = r.querySelector('.bigf').getBoundingClientRect(), t = r.querySelector('.sk').getBoundingClientRect(), n = r.querySelector('.s84').getBoundingClientRect(), z = r.querySelector('.pc').getBoundingClientRect(); return f.left >= z.left && f.right <= z.right && f.top >= z.top && f.bottom <= z.bottom && t.left >= n.right - 1 && t.right <= z.right; }), w + ': problem ' + (k + 1) + ' fits'); await p.q('[data-act=next]').click(); }
    await p.q('.tqa').waitFor(); const c2 = await cut(p); ok(!c2.length, w + ' time: ' + c2.join(' | ')); await p.close();
  }));
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 5).join(' | ')); console.log(`nf_today: ${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
