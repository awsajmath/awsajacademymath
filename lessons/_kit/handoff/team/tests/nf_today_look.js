// Today's skill first: every lesson's card, its 4 problems and one shown answer, checked for size and put on picture sheets.
//   (server from the repo root on PORT)  node lessons/_kit/handoff/team/tests/nf_today_look.js PORT GRADE OUTDIR [1366 | 1920] [part of a lesson name ...]
// One page is opened and each lesson's problems are put in it (AwsajNF.today), so a whole grade takes about a minute.
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '../../../../..');
const [port, g, out, size, ...names] = process.argv.slice(2), big = size === '1920', vp = big ? { width: 1920, height: 1080 } : { width: 1366, height: 768 };
const T = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/fluency/today-' + g + '.json'), 'utf8')), HOST = { PK: 'pk-1-more', K: 'k-1-more', G1: 'g1-bonds-to-10', G2: 'g2-add-and-subtract-1s', G3: 'g3-multiply-by-10', G4: 'g4-multiply-by-10', G5: 'g5-add-and-subtract-decimals' };
let L = Object.keys(T).filter(s => !names.length || names.some(n => s.includes(n))), bad = 0;
const inMap = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/fluency/' + g + '.json'), 'utf8')).lessons, host = inMap[HOST[g]] && fs.existsSync(path.join(ROOT, 'lessons', HOST[g])) ? HOST[g] : Object.keys(inMap)[0];
(async () => {
  fs.mkdirSync(out, { recursive: true }); const b = await chromium.launch(), shots = {}; let n = 0;
  await Promise.all([0, 1].map(async () => {
    const p = await b.newPage({ viewport: vp }); p.on('pageerror', e => { bad++; console.log('FAIL page error', e.message); });
    await p.addInitScript(r => { localStorage.setItem('awsaj_route', JSON.stringify({ g: r })); localStorage.setItem('awsajNF:set', JSON.stringify({ sec: 7, count: 10, round: 'one', who: 'class', answer: 'paper', beeps3: false, scard: true, echoEnd: false, sound: 'off', oneBy: 1, kSay: 1 })); }, g);
    await p.goto(`http://localhost:${port}/lessons/${host}/index.html?layout=aplus&bar=simple&stems=auto`); await p.waitForFunction(() => window.AwsajNF && document.getElementById('apNF'), null, { timeout: 30000 });
    await p.evaluate(() => AwsajNF.open('mix')); const q = s => p.locator('#nfRoot ' + s); await q('.fdw, .playbox').first().waitFor(); await p.waitForTimeout(500);
    const snap = async s => { (shots[s] = shots[s] || []).push((await p.screenshot({ type: 'jpeg', quality: 70, clip: { x: big ? 90 : 60, y: 130, width: vp.width - (big ? 90 : 60), height: vp.height - 130 } })).toString('base64')); };
    while (n < L.length) {
      const s = L[n++], F = m => { bad++; console.log('FAIL', s + ' ' + vp.width + ':', m); };
      try {
        await p.evaluate(async d => { await AwsajNF.today(d); AwsajNF.act({ act: 'play', who: 'class' }); }, T[s]); await q('.skd, .bigf').first().waitFor({ timeout: 6000 });
        if (await q('.skd').count()) {
          const c = await p.evaluate(() => { const r = document.querySelector('#nfRoot').shadowRoot; return [...r.querySelectorAll('.skh,.skw,.ski,.sky,.go')].filter(e => { const x = e.getBoundingClientRect(); return x.left < -1 || x.right > innerWidth + 1 || x.bottom > innerHeight + 1; }).map(e => e.innerText.slice(0, 40)).concat([...r.querySelectorAll('.skw,.skh')].filter(e => e.scrollWidth > e.clientWidth + 1).map(e => 'wide ' + e.innerText)).concat([...r.querySelectorAll('.skc')].filter(k => { const z = k.getBoundingClientRect(); return [...k.querySelectorAll('.cpic,.ceq')].some(e => { const x = e.getBoundingClientRect(); return x.left < z.left - 1 || x.right > z.right + 1 || x.bottom > z.bottom + 1; }); }).map(k => 'picture or sum outside its box: ' + k.innerText.slice(0, 50))); });
          if (c.length) F('card: ' + c.join(' | ')); await snap(s); await q('[data-act=cardgo]').click();
        } else F('no card');
        for (let k = 0; k < 4; k++) {
          const fits = await p.evaluate(() => { const r = document.querySelector('#nfRoot').shadowRoot, R = x => r.querySelector(x).getBoundingClientRect(), f = R('.bigf'), n = R('.s84'), z = R('.pc'), e = r.querySelector('.bigf'), w = document.createRange(); w.selectNodeContents(e); const c = w.getBoundingClientRect(); return c.left >= z.left && c.right <= z.right && c.top >= z.top && c.bottom <= z.bottom && !(c.left < n.right && c.top + (r.querySelector('.fpc') ? 0 : .3 * parseFloat(getComputedStyle(e).fontSize)) < n.bottom) && parseFloat(getComputedStyle(e).fontSize) >= 44; });
          if (!fits) F('problem ' + (k + 1) + ' does not fit, touches the number, or is small'); await snap(s); await q('[data-act=next]').click();
        }
      } catch (e) { F(e.message.split('\n')[0]); }
    }
    await p.close();
  }));
  const v = await b.newPage({ viewport: { width: 1900, height: 1200 } }); let k = 0;   // 8 lessons on a sheet
  for (let i = 0; i < L.length; i += 8) { await v.setContent('<body style="margin:0;background:#fff;font:700 15px sans-serif">' + L.slice(i, i + 8).map(s => `<div style="padding:3px 6px">${s}  (${T[s].name})</div><div style="display:flex;gap:4px;padding:0 4px">${(shots[s] || []).map(x => `<img style="width:374px" src="data:image/jpeg;base64,${x}">`).join('')}</div>`).join('') + '</body>'); await v.screenshot({ path: path.join(out, g + '-' + String(++k).padStart(2, '0') + '.jpg'), type: 'jpeg', quality: 80, fullPage: true }); }
  console.log(`${g} ${vp.width}: ${L.length} lessons, ${bad} faults, ${k} sheets in ${out}`); await b.close(); process.exit(bad ? 1 : 0);
})();
