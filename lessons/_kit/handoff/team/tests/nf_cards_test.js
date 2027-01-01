// The three step strategy card before a class round (Tim, 25 Dec, choice A): lessons/player/nfcards.js + stepCard in numfluency.js.
//   A: every example of every card: three steps, short words, and every sum written on it is right.
//   B: every level, PK4 to Grade 5, at three screen sizes: a round opens on the card of the level's new skill, the pictures
//      fit their boxes, the example is not a problem of the round, and Start (or Enter) starts problem 1. No page errors.
//   C: the switch in Settings turns the card off; the Class echo at the end says the card's words.
//   node lessons/_kit/handoff/team/tests/nf_cards_test.js PORT [shots folder] [board|cb|ipad]     (about 80 s, one size about 40 s)
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const PORT = +(process.argv[2] || 8977), B = `http://localhost:${PORT}`, SHOTS = process.argv[3];
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const GR = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'], DATA = {};
GR.forEach(g => { DATA[g] = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/fluency', g + '.json'), 'utf8')); });

// --- A: the math on the cards
global.window = {}; require(path.join(ROOT, 'lessons/player/nfcards.js'));
const C = window.AwsajNFCards;
const plain = h => h.replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<span class="cfr"><i>(.*?)<\/i><i>(.*?)<\/i><\/span>/g, '($1/$2)').replace(/(\d)\s*(\(\d+\/\d+\))/g, '($1+$2)').replace(/10([⁰¹²³⁴])/g, (m, s) => String(10 ** '⁰¹²³⁴'.indexOf(s))).replace(/<[^>]+>/g, '');
const val = s => { const t = s.replace(/,(?=\d{3})/g, '').replace(/(\d+)% of (\d+)/, '$1/100*$2').replace(/(\d+)%/g, '($1/100)').replace(/×/g, '*').replace(/÷/g, '/').replace(/−/g, '-').replace(/°| (cm²|cm³|(cm|g|ml|m|km|kg|tenths|ones|cubes|squares|minutes)\b)/g, '').trim(); return /^[\d.+\-*/() ]+$/.test(t) ? eval(t) : null; };
let sums = 0;
C.ids.forEach(id => C.all(id).forEach(c => {
  ok(c.steps.length === 3 && c.steps.every(s => s[0] && s[1]), `${id} ${c.q}: three steps with words and pictures`);
  ok(!/undefined|NaN|null/.test(JSON.stringify(c)), `${id} ${c.q}: no broken value`);
  ok(c.echo.split(/\s+/).filter(w => w !== '/').length <= 9, `${id}: a short echo: ${c.echo}`);
  c.steps.forEach(s => (s[1].match(/<div class="ceq">[\s\S]*?<\/div>/g) || []).forEach(e => e.split('<br>').forEach(l => { const t = plain(l), m = t.match(/^(.*?)( = | < | > )(.*)$/); if (!m || /□/.test(t)) return;
    if (/^1 \w+ = /.test(t)) return;                                   // 1 m = 100 cm
    const a = val(m[1]), b = val(m[3]); if (a == null || b == null) return ok(false, `${id}: cannot read the sum "${t}"`); sums++;
    ok(m[2] === ' = ' ? Math.abs(a - b) < 1e-9 : m[2] === ' < ' ? a < b : a > b, `${id}: "${t}" is right`); })));
}));
ok(sums > 300, `sums checked: ${sums}`);
GR.forEach(g => DATA[g].levels.forEach(L => { const nw = L.new || L.skills.find(x => !DATA[g].levels.some(M => M.l < L.l && M.skills.includes(x))); if (nw) ok(C.ids.includes(nw), `${g} level ${L.l}: a card for ${nw}`); }));

(async () => {
  const b = await chromium.launch(), errs = [];
  const open = async size => { const ctx = await b.newContext({ viewport: size, serviceWorkers: 'block' }), p = await ctx.newPage(); p.on('pageerror', e => errs.push(e.message));
    await p.route('**/numfluency.js*', r => r.fulfill({ contentType: 'text/javascript', body: fs.readFileSync(path.join(ROOT, 'lessons/player/numfluency.js'), 'utf8').replace('window.AwsajNF = { open,', 'window.__T = { SET, G: () => G, stop: stopPlay, finish, go: async (g, id, k) => { stopPlay(); picks = [{ g, k, id }]; Object.assign(SET, { round: "one", who: "class", sec: "tap", beeps3: false }); await loadV(g); startPlay("class", true); } };window.AwsajNF = { open,') }));
    await p.goto(B + '/number-fluency.html'); await p.waitForFunction(() => window.AwsajNF && window.__T); await p.evaluate(() => AwsajNF.open('set')); await p.waitForTimeout(400); return p; };
  const look = p => p.evaluate(() => { const r = document.querySelector('#nfRoot').shadowRoot, c = r.querySelector('.skd'), G = __T.G(); if (!c) return null; const bad = [];
    r.querySelectorAll('.skp').forEach((x, i) => { const e = x.firstElementChild.getBoundingClientRect(), q = x.getBoundingClientRect(); if (e.width > q.width + 1 || e.height > q.height + 1) bad.push(`picture ${i + 1} is cut`); if (q.height < 150) bad.push(`box ${i + 1} is low`); if (+x.firstElementChild.style.zoom < .75) bad.push(`picture ${i + 1} is small`); });
    r.querySelectorAll('.skw').forEach((x, i) => { if (x.scrollWidth > x.clientWidth + 1) bad.push(`words ${i + 1} run out`); });
    const s = c.getBoundingClientRect(), go = c.querySelector('[data-act=cardgo]').getBoundingClientRect(); if (c.scrollHeight > c.clientHeight + 1 || go.bottom > innerHeight || go.right > innerWidth || s.right > innerWidth) bad.push('the card is bigger than the screen');
    const h = r.querySelector('.skh'); if (h.scrollWidth > h.clientWidth + 1) bad.push('the heading is cut');
    return { id: G.cd.id, t: G.cd.t, bad, inR: G.cd.t && !/^How m|^What /.test(G.cd.t) && G.list.some(f => f.t.replace(/\s/g, '') === G.cd.t.replace(/\s/g, '')) }; });
  await Promise.all([['board', 1920, 1080], ['cb', 1366, 768], ['ipad', 1180, 820]].filter(x => !process.argv[4] || x[0] === process.argv[4]).map(async ([n, width, height]) => {
    const p = await open({ width, height });
    for (const g of GR) for (const L of DATA[g].levels) {
      const nw = L.new || L.skills.find(x => !DATA[g].levels.some(M => M.l < L.l && M.skills.includes(x)));
      await p.evaluate(([g, l]) => __T.go(g, l, 'L'), [g, L.l]); await p.waitForFunction(() => __T.G() && __T.G().list && document.querySelector('#nfRoot').shadowRoot.querySelector('.skd,.scard,.play,.stage'), null, { timeout: 8000 }); await p.waitForTimeout(60);
      const c = await look(p), w = `${n} ${g} level ${L.l}`; ok(c, `${w}: the card is there`); if (!c) continue;
      if (nw) ok(c.id === nw, `${w}: the new skill ${nw}, not ${c.id}`); ok(!c.bad.length, `${w} ${c.id}: ${c.bad.join(', ')}`); ok(!c.inR, `${w}: the example ${c.t} is not in the round`);
      if (SHOTS) { fs.mkdirSync(SHOTS, { recursive: true }); await p.screenshot({ path: path.join(SHOTS, `${n}-${g}-${String(L.l).padStart(2, '0')}.png`) }); }
    }
    // Start, Enter, the echo at the end, the switch
    if (n === 'cb') {
      const S = f => p.evaluate(f);
      await S(() => __T.go('G2', 1, 'L')); await p.waitForTimeout(300); await S(() => document.querySelector('#nfRoot').shadowRoot.querySelector('[data-act=cardgo]').click()); await p.waitForTimeout(400);
      ok(await S(() => !document.querySelector('#nfRoot').shadowRoot.querySelector('.skd') && !__T.G().card), 'Start opens problem 1');
      const e = await S(() => { __T.SET.echoEnd = true; const x = __T.G().cd.echo.replace(' / ', ' '); __T.finish(); return [x, __T.G().echo.lines[0]]; }); ok(e[0] === e[1], `the echo at the end says the card's words: ${e}`);
      // 26 Dec audit: on paper the class marks first, then the echo (it says one answer)
      const R = 'document.querySelector("#nfRoot").shadowRoot', has = q => p.evaluate(`!!${R}.querySelector('${q}')`), tap = async q => { await p.evaluate(`${R}.querySelector('${q}').click()`); await p.waitForTimeout(150); };
      ok(await has('.box') && !(await has('.echo')), 'the marking page comes before the class echo'); await tap('[data-act=showall]'); await tap('[data-act=esay]'); ok(await has('.echo'), 'Class echo opens from the marking page');
      for (let i = 0; i < 4 && await has('.echo'); i++) await tap('[data-act=enext]'); ok(!(await has('.echo')) && await has('.box.on') && !(await has('[data-act=esay]')), 'after the echo: back to the answers, still open, with Done');
      await S(() => __T.go('G2', 1, 'L')); await p.waitForTimeout(300); await p.keyboard.press('Enter'); await p.waitForTimeout(300); ok(await S(() => !__T.G().card), 'Enter starts too');
      await S(() => { __T.SET.scard = false; return __T.go('G2', 1, 'L'); }); await p.waitForTimeout(300); ok(await S(() => !__T.G().card && !document.querySelector('#nfRoot').shadowRoot.querySelector('.skd')), 'switched off: no card');
    }
  }));
  ok(!errs.length, 'page errors: ' + errs.slice(0, 3).join(' | '));
  await b.close(); console.log(`${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
