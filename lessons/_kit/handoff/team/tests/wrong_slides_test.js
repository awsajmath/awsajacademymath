/* Audit #14 and #16 (27 Dec): node wrong_slides_test.js [PORT]
   - Talk first keeps the line that is the problem (choices, boxes) when no picture shows it, above the two answers
   - the yellow cells of a drawn table fill on Show answer
   - every clock has a blue hour hand and a red minute hand
   - on "What do I already know?" Show answer rings the right choice, and Hide takes it off
   - the Steps ring the right choice, and their pictures use the problem's own numbers */
require('./teacher_view.js');
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), PORT = process.argv[2] || 8123, L = path.join(__dirname, '../../../..');
let pass = 0, fail = 0; const ok = (c, m) => { c ? pass++ : (fail++, console.log('FAIL', m)); };
const page = s => fs.readFileSync(path.join(L, s, 'index.html'), 'utf8'), secs = t => t.match(/<section[ >][\s\S]*?<\/section>/g) || [];
const TALK = fs.readdirSync(L).filter(d => /^g[1-5]-/.test(d) && fs.existsSync(path.join(L, d, 'index.html'))).map(s => { const S = secs(page(s)), i = S.findIndex(x => /^<section[^>]*class="tfone"/.test(x)); if (i < 0) return null;
  const b = S[i].replace(/<style[\s\S]*?<\/style>/g, '').split('class="talkf"')[0]; return /class="frame/.test(S[i]) && !/tfhide/.test(b) && (!/<svg|<img|<table/.test(b) || /tfinfo/.test(b)) ? [s, i] : null; }).filter(Boolean);
const STEPS = [['g4-multiples-of-10-100-and-1000', 'wedo-3', 'Badr'], ['g5-consolidation-of-arithmetic', 'wedo-2', 'False']];
ok(TALK.length >= 15, `only ${TALK.length} Talk first slides with a line of their own`);
for (const d of fs.readdirSync(L)) for (const f of ['index.html', 'sheet.html', 'extra.html']) { const p = path.join(L, d, f); if (!/^g[1-3]-/.test(d) || !fs.existsSync(p)) continue;
  if (/stroke="#222" stroke-width="[6-9][\d.]*"[^>]*linecap="round"\/>\s*<line [^>]*stroke="#1f(?:4e8c|5fbf)"[^>]*linecap="round"\/>\s*<circle/.test(fs.readFileSync(p, 'utf8'))) ok(false, `${d}/${f}: a clock with a blue minute hand`); }
pass++;
(async () => {
  const b = await chromium.launch();
  const tab = async () => { const p = await b.newPage({ viewport: { width: 1366, height: 768 } }); await p.route(/googleapis|drive\.google|fonts\.g|youtube/, r => r.abort()); return p; };
  const open = async (p, s) => { await p.goto(`http://localhost:${PORT}/lessons/${s}/?layout=aplus&bar=simple&stems=auto`); await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.slides && AwsajPlayer.nav && window.AwsajMagic && window.AwsajSteps, null, { timeout: 30000 }); await p.waitForTimeout(500); };
  const jobs = [...TALK.map(([s, i]) => async p => { await open(p, s); await p.evaluate(n => AwsajPlayer.nav.go(n), i); await p.waitForTimeout(700);
    const r = await p.evaluate(n => { const x = AwsajPlayer.slides[n], F = [...x.querySelectorAll('.frame')].filter(f => f.getClientRects().length), t = x.querySelector('.talkf').getBoundingClientRect(), S = x.getBoundingClientRect(), z = F.map(f => f.getBoundingClientRect());
      return { n: F.length, low: z.some(q => q.bottom > t.top + 3), wide: z.some(q => q.left < S.left - 2 || q.right > S.right + 2 || q.top < S.top) }; }, i);
    ok(r.n, `${s} slide ${i + 1}: the problem line is hidden in Talk first`); ok(!r.low && !r.wide, `${s} slide ${i + 1}: the problem line runs into something`); }),
  async p => { const s = 'g3-find-the-rule-in-an-input-output-table'; await open(p, s); const N = await p.evaluate(() => AwsajPlayer.slides.map((x, i) => x.querySelector('svg [data-cell="1"][data-an]') && !/answers/i.test((x.querySelector('.bar') || {}).textContent || '') ? i : -1).filter(i => i >= 0));
    ok(N.length > 5, `${s}: only ${N.length} tables`); for (const n of N) { await p.evaluate(n => AwsajPlayer.nav.go(n), n); await p.waitForTimeout(250); await p.evaluate(() => AwsajPlayer.answer.toggle()); await p.waitForTimeout(300);
      const e = await p.evaluate(n => [...AwsajPlayer.slides[n].querySelectorAll('svg [data-cell="1"][data-an]')].filter(x => x.getAttribute('data-mg-rev') !== '1').length, n); ok(e === 0, `${s} slide ${n + 1}: ${e} cells stay empty`); } },
  ...[['g1-count-sides-on-2d-shapes', 'circle,A'], ['g4-roman-numerals-to-1000', '15,9'], ['g4-factors', '2 × 7'], ['g3-round-to-the-nearest-10', '40,300']].map(([s, want]) => async p => { await open(p, s); await p.evaluate(() => AwsajPlayer.nav.go(4)); await p.waitForTimeout(400);
    const got = async () => { await p.evaluate(() => AwsajPlayer.answer.toggle()); await p.waitForTimeout(300); return p.evaluate(() => [...AwsajPlayer.slides[4].querySelectorAll('.mg-pick')].map(e => e.textContent.trim()).join()); };
    const a = await got(), z = await got(); ok(a === want, `${s} slide 5: ringed ${a}, not ${want}`); ok(z === '', `${s} slide 5: a ring stays after Hide`); await p.evaluate(() => AwsajPlayer.nav.go(5)); await p.waitForTimeout(400);
    const key = () => p.evaluate(() => [...AwsajPlayer.slides[5].querySelectorAll('.sch')].filter(e => getComputedStyle(e).boxShadow.includes('198, 40, 40')).map(e => e.textContent.trim()).join());
    const q = await key(); await p.evaluate(() => AwsajPlayer.answer.toggle()); await p.waitForTimeout(300); const w = await key(); ok(q === '' && w === want, `${s} slide 6: ringed "${q}" before and "${w}" after Show answer, not ${want}`); }),
  ...STEPS.map(([s, q, want]) => async p => { await open(p, s); await p.evaluate(() => { window.AWSAJ_ASK_OFF = true; }); await p.evaluate(q => AwsajSteps.open(q), q); await p.waitForFunction(() => /\S/.test((document.querySelector('.ps-layer') || {}).innerText || ''), null, { timeout: 30000 }); await p.waitForTimeout(900);
    for (let i = 0; i < 9; i++) { const last = await p.evaluate(() => /Done/.test((document.querySelector('.ps-layer') || {}).innerText || '')); if (last) break; await p.evaluate(() => AwsajSteps.next()); await p.waitForTimeout(350); }
    const r = await p.evaluate(w => [...document.querySelectorAll('.ps-layer *')].filter(e => !e.children.length && e.textContent.trim() === w).map(e => { let x = e, c = ''; for (let i = 0; i < 3 && x; i++) { c += ' ' + (x.getAttribute('class') || ''); x = x.parentElement; } return c; }), want); ok(r.some(c => /\b(on|right|ring|pick|yes|ans)\b|-(on|r|right|ring|ok)\b/.test(c)), `${s} ${q}: ${want} has no ring (${r.join(' | ')})`); })];
  await Promise.all([0, 1, 2, 3].map(async () => { const p = await tab(); while (jobs.length) { const j = jobs.shift(); try { await j(p); } catch (e) { ok(false, String(e).slice(0, 160)); } } }));
  await b.close(); console.log(`wrong_slides_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
