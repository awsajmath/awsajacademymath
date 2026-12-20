// Number Fluency, Grade 3 ladder in Common Core order (Tim 20 Dec, option B: core facts first + topic of the week strip).
// Data: 18 levels named after their new skill, x and / within 10 x 10, a topic for every school week, lessons at their
// calendar level. Board round: a G3 lesson shows its level and the topic of the week strip; "Use the topic facts" makes
// the topic the pick and "Back to the ladder" returns. Print: the topic strip sits in the sheet's foot without making it taller.
//   node lessons/_kit/handoff/team/tests/nf_ccss_ladder_test.js PORT
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const PORT = +(process.argv[2] || 8977), B = `http://localhost:${PORT}`;
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };

const D = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/fluency/G3.json'), 'utf8'));
ok(D.levels.length === 18, '18 levels');
ok(D.levels[2].name === '5s and 10s: × and ÷' && D.levels[3].name === '2s, 4s and 8s: × and ÷', 'levels are named after their new skill');
const big = D.levels.flatMap(L => L.facts).filter(f => { const m = /^(\d+|□) ([×÷]) (\d+|□)(?: = (\d+))?$/.exec(f.t); if (!/[×÷]/.test(f.t)) return false; if (!m) return true;
  const [x, y, z] = [m[1], m[3], m[4] || f.a].map(v => v === '□' ? +f.a : +v); return m[2] === '×' ? x > 10 || y > 10 || z > 100 : x > 100 || y > 10 || +f.a > 10; });
ok(!big.length, 'no x or / fact past 10 x 10: ' + big.slice(0, 3).map(f => f.t).join(', '));
ok(!D.levels.flatMap(L => L.facts).some(f => /\b1[12] ×|× 1[12]\b/.test(f.t)), 'no 11s or 12s');
const wk = new Set(); (D.topics || []).forEach(t => { for (let w = t.weeks[0]; w <= t.weeks[1]; w++) wk.add(w); });
ok(wk.size === 38, 'a topic for each of the 38 weeks (' + wk.size + ')');
ok((D.topics || []).every(t => t.skills.every(id => D.skills.some(s => s.id === id))), 'every topic skill exists');
ok(D.lessons['g3-round-to-the-nearest-10'] === 1 && D.lessons['g3-multiply-by-10'] === 2 && D.lessons['g3-what-is-area'] === 10, 'lessons at their calendar level');

(async () => {
  const b = await chromium.launch(), errs = [];
  const page = async () => { const p = await (await b.newContext({ viewport: { width: 1440, height: 900 } })).newPage(); p.on('pageerror', e => errs.push(e.message)); return p; };
  const S = (p, fn) => p.evaluate(f => new Function('r', f)(document.querySelector('#nfRoot').shadowRoot), fn);
  for (const [slug, lv, topic] of [['g3-round-to-the-nearest-10', 1, 'Round to 10 and 100'], ['g3-6-times-table-and-division-facts', 5, 'Add and subtract within 1,000']]) {
    const p = await page();
    await p.goto(`${B}/lessons/${slug}/?layout=aplus&bar=simple&nf=1`, { waitUntil: 'networkidle' });
    await p.waitForFunction(() => { const r = document.querySelector('#nfRoot'); return r && r.shadowRoot && r.shadowRoot.querySelector('.nftopic'); }, null, { timeout: 15000 }).catch(() => {});
    const t = await S(p, "const t = r.querySelector('.nftopic'); return t ? t.innerText : ''");
    const head = await S(p, "return [...r.children].map(x => x.innerText || '').join(' ')");
    ok(t.includes(topic), slug + ': topic strip "' + topic + '" (got ' + t.replace(/\n/g, ' / ') + ')');
    ok(head.includes('Level ' + lv + ' of 18'), slug + ': Level ' + lv);
    await S(p, "r.querySelector('[data-act=topic]').click()"); await p.waitForTimeout(300);
    ok(await S(p, "return /Back to the ladder/.test(r.querySelector('.nftopic').innerText) && /own pick/.test([...r.children].map(x => x.innerText || '').join(' '))"), slug + ': Use the topic facts makes the topic the pick');
    await p.close();
  }
  // print: the strip in the foot (nfprint opt.topic)
  const p = await page();
  await p.goto(`${B}/lessons/player/fluency/index.json`);
  await p.addScriptTag({ url: `${B}/lessons/player/nfprint.js` });
  const r = await p.evaluate(D => {
    const NP = window.AwsajNFPrint, pick = [{ name: 'Level 5', level: 5, facts: D.levels[4].facts }];
    const one = topic => { const d = NP.doc('across', pick, { count: 30, key: true, code: 1234, topic }); const f = document.createElement('iframe'); f.style.cssText = 'width:900px;height:1300px'; document.body.appendChild(f); f.contentDocument.write(d.html); f.contentDocument.close(); return f; };
    const a = one(null), t = one({ name: 'Area facts', weeks: 'Weeks 20-22', ex: ['4 rows of 6 squares = ___ squares'] });
    const h = f => f.contentDocument.querySelector('.foot').getBoundingClientRect().height;
    return { hA: h(a), hT: h(t), tw: t.contentDocument.querySelectorAll('.foot .tw').length, nA: a.contentDocument.querySelectorAll('.foot .tw').length, dash: /—/.test(t.contentDocument.body.innerText) };
  }, D);
  ok(r.tw === 2 && r.nA === 0, 'topic strip on the sheet and its key, none without a topic');
  ok(Math.abs(r.hA - r.hT) < 1, 'the foot is no taller with the strip (' + r.hA + ' vs ' + r.hT + ')');
  ok(!r.dash, 'no em dash on the sheet');
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 3).join(' | '));
  await b.close();
  console.log(`nf_ccss_ladder: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
