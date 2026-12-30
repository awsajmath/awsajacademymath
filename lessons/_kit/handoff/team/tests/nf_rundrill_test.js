// Number Fluency, Run a drill step by step and the home page (Tim 19 Dec; mockups ux-audit 43 A, 47 A, 47b, 48).
// In a lesson (one per grade PK4-G5): the panel's Play box has "Start with today's choices" and "Choose step by step";
// the flow goes 1 Which facts, 2 Which drill, 3 How long (six tiles + 3 s), 4 How many, Ready; By kind of maths shows
// 8 groups, By grade and level a ladder; picking a skill while the tray holds only today's mix starts from an empty
// tray; Four boxes and Chain change How many; the gold Start plays. Home page: grade and level are kept on the
// device, the doors open the same panel, nothing about students is saved (only awsajNF:* keys are written).
//   node lessons/_kit/handoff/team/tests/nf_rundrill_test.js PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const PORT = +(process.argv[2] || 8977), B = `http://localhost:${PORT}`;
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };

(async () => {
  const b = await chromium.launch();
  const errs = [];
  const ctxOf = async () => { const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage(); p.on('pageerror', e => errs.push(p.url() + ': ' + e.message)); return p; };
  const S = (p, fn, arg) => p.evaluate(([f, a]) => { const r = document.querySelector('#nfRoot').shadowRoot; return new Function('r', 'a', f)(r, a); }, [fn, arg]);
  const click = async (p, sel) => { const n = await S(p, 'const e = r.querySelector(a); if (e) e.click(); return !!e;', sel); await p.waitForTimeout(350); return n; };
  const txt = p => S(p, 'return r.querySelector(".nf").innerText;');
  const lessons = {};
  for (const g of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) {
    const D = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/fluency', g + '.json'), 'utf8'));
    const slug = Object.keys(D.lessons || {}).find(s => fs.existsSync(path.join(ROOT, 'lessons', s, 'index.html')));
    if (slug) lessons[g] = slug;
  }
  for (const [g, slug] of Object.entries(lessons)) {
    const p = await ctxOf();
    await p.goto(`${B}/lessons/${slug}/index.html?layout=aplus&bar=simple&nf=1`);
    await p.waitForFunction(() => { const h = document.querySelector('#nfRoot'); return h && h.shadowRoot.querySelector('.mixrow'); }, null, { timeout: 30000 }).catch(() => {});
    const t0 = await txt(p).catch(() => '');
    ok(/Start with today’s choices/.test(t0) && /Choose step by step/.test(t0), g + ': Play box has today’s choices and step by step');
    ok(/Whole class/.test(t0) && /One student/.test(t0) && /Settings/.test(t0), g + ': Whole class, One student, Settings are still there');
    await click(p, '[data-act=rdopen]');
    let t = await txt(p);
    ok(/Which facts\?/.test(t) && /STEP 1 OF 4/i.test(t), g + ': step 1 Which facts');
    ok(['Which facts', 'Which drill', 'How long', 'How many'].every(w => t.includes(w)), g + ': four dots in order');
    ok(await S(p, 'return r.querySelectorAll(".rdtoday").length') === 1, g + ': today’s choices on step 1');
    await click(p, '[data-act=rdsub][data-v=kind]'); await p.waitForFunction(() => document.querySelector('#nfRoot').shadowRoot.querySelectorAll('.rdkind').length >= 8, null, { timeout: 20000 }).catch(() => { }); await p.waitForTimeout(400);
    ok(await S(p, 'return r.querySelectorAll(".rdkind").length') === 8, g + ': By kind of maths has 8 groups');
    await click(p, '.rdkind[data-v=count]');
    const before = await S(p, 'return r.querySelectorAll(".rdchip").length');
    await click(p, '[data-act=rtog]');
    const chips = await S(p, 'return [...r.querySelectorAll(".rdchip")].map(c => c.innerText.trim())');
    ok(before === 1 && chips.length === 1 && !/Level/.test(chips[0]), g + ': a picked skill starts from an empty tray (' + chips.join(' | ') + ')');
    await click(p, '[data-act=rdback]'); await click(p, '[data-act=rdback]');
    await click(p, '[data-act=rdsub][data-v=grade]');
    const bars = await S(p, 'return r.querySelectorAll(".rdbar").length');
    ok(bars >= 10, g + ': ladder shows the levels (' + bars + ')');
    await click(p, '.rdbar');
    ok(await click(p, '.rdwhole'), g + ': Use the whole level mix');
    const n2 = await S(p, 'return r.querySelectorAll(".rdchip").length');
    ok(n2 === 2, g + ': the tray holds the skill and the level (' + n2 + ')');
    await click(p, '[data-act=rdnext]'); t = await txt(p);
    const kid = g === 'PK' || g === 'K';   // Tim 20 Dec: PK4 and K have Say it first and no Chain round
    ok(/Which drill\?/.test(t) && /One at a time/.test(t) && /Four boxes/.test(t) && (kid ? /Say it, around the class/.test(t) && /Not for PK4\/K: Chain/.test(t) && !(await S(p, 'return !!r.querySelector("[data-act=rddrill][data-v=chain]")')) : /Chain/.test(t)) && /One student/.test(t), g + ': step 2 Which drill');
    await click(p, '[data-act=rdnext]');
    ok(await S(p, 'return r.querySelectorAll(".rdsix .rdtile").length') === 8 && !(await S(p, 'return r.querySelector(".rdsix .on")')) && await S(p, 'return r.querySelector("[data-act=rdnext]").disabled'), g + ': step 3 has eight time tiles, none chosen');
    ok(/Also/.test(await txt(p)), g + ': 3 s under Also');
    await click(p, '[data-act=rdsec][data-v="10"]');
    ok(/1 min 40 s/.test(await S(p, 'return r.querySelector(".rdclock").innerText')), g + ': the clock follows the time');
    await click(p, '[data-act=rdgo][data-s="2"]'); await click(p, '[data-act=rddrill][data-v=four]'); await click(p, '[data-act=rdgo][data-s="4"]');
    ok(/2 sets of 4/.test(await txt(p)), g + ': Four boxes: 2 sets of 4');
    if (!kid) { await click(p, '[data-act=rdgo][data-s="2"]'); await click(p, '[data-act=rddrill][data-v=chain]'); await click(p, '[data-act=rdgo][data-s="4"]');
      ok(/3 chains of 8 steps/.test(await txt(p)), g + ': Chain: 3 chains of 5, 8 or 10'); }
    await click(p, '[data-act=rdgo][data-s="2"]'); await click(p, '[data-act=rddrill][data-v=paper]'); await click(p, '[data-act=rdgo][data-s="4"]');
    await click(p, '[data-act=rdn][data-v="15"]'); await click(p, '[data-act=rdnext]');
    t = await txt(p);
    ok(/READY/i.test(t) && /One at a time/.test(t) && /10 seconds/.test(t) && /15 problems/.test(t) && /minutes/.test(t), g + ': Ready says the whole drill');
    const set = await p.evaluate(() => JSON.parse(localStorage.getItem('awsajNF:set') || '{}'));
    ok(set.sec === 10 && set.count === 15 && set.round === 'one', g + ': choices kept on this device');
    await click(p, '[data-act=rdstart]'); await p.waitForTimeout(1200);
    ok(await S(p, 'return r.querySelector(".nf").classList.contains("full")'), g + ': Start plays');
    await click(p, '[data-act=stop]');
    // back to the defaults for the next grade
    await p.evaluate(() => { localStorage.removeItem('awsajNF:set'); });
    await p.context().close();
  }
  // home page
  const p = await ctxOf();
  await p.goto(`${B}/number-fluency.html`);
  await p.waitForSelector('.door', { timeout: 30000 });
  ok(await p.$$eval('.door', d => d.length) === 3, 'home: three doors');
  ok(/Older fluency programs/.test(await p.innerText('body')) && /In every lesson/i.test(await p.innerText('body')), 'home: older programs band and lesson strip');
  await p.click('.gp[data-g=G4]'); await p.waitForTimeout(600); await p.click('.lad button[data-l="9"]'); await p.waitForTimeout(300);
  ok(JSON.stringify(await p.evaluate(() => JSON.parse(localStorage.getItem('awsajNF:home')))) === '{"g":"G4","l":9}', 'home: grade and level kept on this device');
  await p.reload(); await p.waitForSelector('.door');
  ok(/Play Level 9/.test(await p.innerText('body')) && /Grade 4/.test(await p.innerText('body')), 'home: grade and level come back');
  await p.click('[data-do=steps]'); await p.waitForTimeout(1200);
  const ht = await txt(p);
  ok(/Which facts\?/.test(ht) && /Grade 4, Level 9/.test(ht), 'home: Run a drill opens at the chosen level');
  await p.keyboard.press('Escape'); await p.waitForTimeout(500);
  await p.click('[data-do=rec]'); await p.waitForTimeout(800);
  ok(/Recording paper/.test(await txt(p)), 'home: Recording paper opens the print panel');
  await p.keyboard.press('Escape'); await p.waitForTimeout(500);
  await p.fill('#markC', 'NF-0000-XXXX'); await p.click('.mark button'); await p.waitForTimeout(800);
  ok(/code/i.test(await txt(p)), 'home: Mark a sheet opens with the code');
  await p.keyboard.press('Escape'); await p.waitForTimeout(500);
  await p.click('[data-do=playlv]'); await p.waitForTimeout(1500);
  ok(await S(p, 'return r.querySelector(".nf").classList.contains("full")'), 'home: Play level starts the drill');
  const keys = await p.evaluate(() => Object.keys(localStorage));
  ok(keys.every(k => /^awsajNF:/.test(k) || k === 'awsajPlayer:tour'), 'home: only Number Fluency settings are saved (' + keys.join(', ') + ')');
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 3).join(' | '));
  console.log(`nf_rundrill: ${passes} passed, ${fails} failed`);
  await b.close();
  process.exit(fails ? 1 : 0);
})();
