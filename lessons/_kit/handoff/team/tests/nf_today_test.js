// Today's skill first (Tim 27 Dec, "Grade 1 adding first"): in the lessons of fluency/today-G1.json a round starts with
// 4 problems on the lesson's skill, no timer; then the time is asked; then the ladder.
//   (server from the repo root on PORT)  node lessons/_kit/handoff/team/tests/nf_today_test.js [PORT] [rounds | 1366 | 1920]   (one part only)
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const PART = process.argv[3] || '';
const { chromium } = require(PW), fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '../../../../..'), B = 'http://localhost:' + (process.argv[2] || 8123);
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const T = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/fluency/today-G1.json'), 'utf8'));

/* ---- the data: every answer worked out again, no exit ticket problem, a card for every set */
const val = s => { const p = s.trim().split(' '); let v = +p[0]; for (let i = 1; i < p.length; i += 2) v = p[i] === '+' ? v + +p[i + 1] : v - +p[i + 1]; return v; };
function right(t, a) {
  let m;
  if (/^[<>=]$/.test(a)) { const [l, r] = t.split('□').map(val); return a === (l < r ? '<' : l > r ? '>' : '='); }
  if (!/^\d+$/.test(a)) return false;
  if ((m = /^Double (\d+)$/.exec(t))) return +a === 2 * m[1];
  if ((m = /^Half of (\d+)$/.exec(t))) return 2 * a === +m[1];
  if ((m = /^(\d+) is □ more than (\d+)$/.exec(t))) return +a === m[1] - m[2] && +a > 0;
  if ((m = /^(\d+) (more|less) than (\d+)$/.exec(t))) return +a === (m[2] === 'more' ? +m[3] + +m[1] : m[3] - m[1]);
  if (t.includes('□')) { const [l, r] = t.replace('□', a).split('='); return val(l) === val(r); }
  return /^\d+( [+−] \d+)+$/.test(t) && val(t) === +a;
}
global.window = {}; require(path.join(ROOT, 'lessons/player/nfcards.js')); const C = global.window.AwsajNFCards;
for (const [slug, d] of Object.entries(T)) {
  const h = fs.readFileSync(path.join(ROOT, 'lessons', slug, 'index.html'), 'utf8').match(/<section data-sec="Exit[\s\S]*?<\/section>/)[0].replace(/<style[\s\S]*?<\/style>/g, '').replace(/<[^>]+>/g, ' ').replace(/&minus;/g, '−').split('Answer:')[0].replace(/\s+/g, ' ').replace(/(\d) (?=\d)/g, '$1');
  const exit = new Set(h.match(/\d+ [+−] \d+(?: [+−] \d+)*/g) || []);
  ok(d.sets.length === 12 && d.sets.every(s => s.length === 4 && new Set(s.map(x => x[0])).size === 4), slug + ': 12 sets of 4');
  ok(d.name.split(' ').length <= 6, slug + ': a short name');
  d.sets.forEach(s => {
    s.forEach(([t, a]) => { ok(right(t, a), `${slug}: ${t} -> ${a}`); (t.replace('□', a).match(/\d+ [+−] \d+(?: [+−] \d+)*/g) || []).forEach(e => ok(!exit.has(e), `${slug}: ${e} is in the exit ticket`)); });
    const c = C.way(d.card, s.map(x => ({ t: x[0] }))); ok(c && c.steps.length === 3 && !/undefined|NaN/.test(JSON.stringify(c)), slug + ': a card'); if (c) ok(c.echo.split(' / ').every(x => x.split(' ').length <= 7), slug + ': short echo');
  });
  d.card.slice(1).forEach(a => { const t = C.way([d.card[0], a], []).t; ok(![...exit].some(e => t.includes(e)), slug + ': card example is in the exit ticket'); });
}

/* ---- the round */
(async () => {
  const b = await chromium.launch(), errs = [];
  const open = async (slug, set, vp) => {
    const p = await b.newPage({ viewport: vp || { width: 1366, height: 768 } }); p.on('pageerror', e => errs.push(slug + ' ' + e.message));
    await p.addInitScript(s => { localStorage.setItem('awsaj_route', '{"g":"G1"}'); if (!localStorage.getItem('awsajNF:set')) localStorage.setItem('awsajNF:set', JSON.stringify(Object.assign({ sec: 7, count: 10, round: 'one', who: 'class', answer: 'paper', beeps3: false, scard: true, echoEnd: false, sound: 'off', oneBy: 1, reveal: 'box', kSay: 1 }, s))); }, set || {});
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
    const p = await open('g1-subtract-across-10', { round: 'four' }); await play(p); await p.q('.fb').first().waitFor(); ok(!(await p.q('#nfBar').count()) && !(await p.q('.lvb').count()), 'four boxes: set 1 has no timer');
    await p.q('.fb').first().click(); ok(await p.q('.fb.on').count() === 1, 'four boxes: a tap shows the answer'); await p.q('[data-act=fnext]').click(); await p.q('.tqa').waitFor(); await p.q('[data-act=asksec][data-v="20"]').click(); ok(await p.q('#nfBar').count() === 1 && /Set 2 of 2/.test(await p.q('.top').innerText()), 'four boxes: set 2 is timed'); await p.close(); }
  { const p = await open('g1-add-by-making-10', { round: 'chain' }); ok(!(await p.q('.nftd').count()), 'chain: no change'); await play(p); await p.q('.tqa').waitFor(); await p.close(); }
  { // one student: a wrong one comes back, without a timer
    const p = await open('g1-bonds-to-10'); await play(p, 'one'); await p.q('.thumbs').waitFor(); await p.q('[data-m=r]').first().click(); await p.waitForTimeout(450); await p.q('[data-m=r]').first().click(); await p.waitForTimeout(450); await p.q('[data-m=w]').first().click(); await p.waitForTimeout(450); await p.q('[data-m=r]').first().click(); await p.q('.tqa').waitFor();
    await p.q('[data-act=asksec][data-v="30"]').click(); ok(await p.q('#nfBar').count() === 1, 'one student: the ladder is timed'); await p.q('[data-m=r]').first().click(); await p.waitForTimeout(450); ok(await p.q('.again').count() === 1 && !(await p.q('#nfBar').count()), 'one student: today’s problem comes back with no timer'); await p.close(); }
  { // step by step: a time that was picked is not asked again
    const p = await open('g1-add-by-making-10', { beeps3: true }); await p.evaluate(() => AwsajNF.act({ act: 'rdopen', s: 3 })); await p.q('.rd8').waitFor(); await p.q('[data-act=rdsec][data-v="15"]').click(); await p.q('[data-act=rdgo][data-s="4"]').first().click(); await p.q('[data-act=rdnext]').click(); ok(/first 4/i.test(await p.q('.rdready').innerText()), 'step by step: Ready says it'); await p.q('[data-act=rdstart]').click(); await p.q('[data-act=cardgo]').click();
    ok(await p.q('.bigf').count() === 1, 'no count down before today’s skill'); for (let i = 0; i < 4; i++) await p.q('[data-act=next]').click(); ok(!(await p.q('.tqb').count()) && /15 seconds/.test(await p.q('.tqa').innerText()), 'step by step: only Start'); await p.q('[data-act=ledgo]').click(); await p.q('.count').waitFor(); await p.q('#nfBar').waitFor(); await p.close(); }
  { // other lessons and grades: as before
    for (const s of ['g1-measure-in-centimetres', 'g3-multiply-by-10', 'g1-divide-by-5']) { const p = await open(s); ok(!(await p.q('.nftd').count()), s + ': no change'); await play(p); await p.q('.tqa').waitFor(); await p.close(); } }
  }
  // every lesson: its card and problems fit at both sizes
  const L = Object.keys(T);   // the 2 K lessons are borrowed: Grade 1 is the class here (awsaj_route)
  for (const vp of [{ width: 1366, height: 768 }, { width: 1920, height: 1080 }]) if (!PART || +PART === vp.width) for (let i = 0; i < L.length; i += 3) await Promise.all(L.slice(i, i + 3).map(async s => {
    const p = await open(s, {}, vp), w = s + ' ' + vp.width; if (!(await p.q('.nftd').count())) { ok(/^g1-subtract-two-2-digit-numbers-across/.test(s), w + ': not found'); return p.close(); }   // taught in Grade 2
    await p.evaluate(() => AwsajNF.act({ act: 'done' })).catch(() => {}); await p.evaluate(() => AwsajNF.open('door')); await p.q('.fdgo').waitFor();
    ok(await p.q('.fdgo').evaluate(x => x.getBoundingClientRect().bottom <= x.closest('.fdl').getBoundingClientRect().bottom), w + ' Today: the Start button is in view');
    await play(p); await p.q('.skd').waitFor(); ok(await p.q('.steps').evaluate(x => x.scrollWidth <= x.clientWidth + 1), w + ' every problem number shows at the top');
    const c = await cut(p); ok(!c.length, w + ' card: ' + c.join(' | ')); await p.q('[data-act=cardgo]').click();
    for (let k = 0; k < 4; k++) { ok(await p.evaluate(() => { const r = document.querySelector('#nfRoot').shadowRoot, f = r.querySelector('.bigf').getBoundingClientRect(), t = r.querySelector('.sk').getBoundingClientRect(), n = r.querySelector('.s84').getBoundingClientRect(), z = r.querySelector('.pc').getBoundingClientRect(); return f.left >= z.left && f.right <= z.right && f.top >= z.top && f.bottom <= z.bottom && t.left >= n.right - 1 && t.right <= z.right; }), w + ': problem ' + (k + 1) + ' fits'); await p.q('[data-act=next]').click(); }
    await p.q('.tqa').waitFor(); const c2 = await cut(p); ok(!c2.length, w + ' time: ' + c2.join(' | ')); await p.close();
  }));
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 5).join(' | ')); console.log(`nf_today: ${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
