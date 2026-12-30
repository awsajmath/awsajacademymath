// Steps on the problem, part 3: the Guide panel follows the steps (lessons/player/probsteps.js + guide3.js;
// handoff/player-requests/PROBSTEPS_SPEC.md "The Guide panel follows the steps"):
// - Next changes the Guide card's SAY / ASK / LOOK FOR, Back restores it; closing the steps brings the slide's own lines back;
// - the "Step N of M · Part P" label;
// - the card's dots: one per step, grouped by part (part colors), the current dot filled and larger, done dots filled
//   and smaller, easy to touch; a tap on a dot goes to that step (the steps on screen follow when linked);
// - the card's ◀ ▶ move the steps on screen when linked;
// - unlinked: the card moves alone, the steps stay; "Back to the step on screen" brings the card back to them;
// - the link choice is remembered after a reload (localStorage awsajPlayer:stepsLink);
// - the card works with the steps closed (its dots step through the problem's lines only);
// - engine / paper steps keep their own say; house wording (no em dash, no "test");
// - both layouts (aplus, classic).
//   node lessons/_kit/handoff/team/tests/probsteps3_test.js PORT [screenshot dir]
// Serve the repo root first: python3 -m http.server PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require('./long_steps');
const path = require('path');
const PORT = +(process.argv[2] || 8977), SHOTS = process.argv[3] || '';
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
const SLUG = 'g3-multiply-by-1-and-0';      // it has a problem of 2 parts with 4 steps
const WORDS = /—|–|\btests?\b/i;

const CARD = () => {
  const c = document.querySelector('#guideBody > .g3'); if (!c) return null;
  const t = s => { const e = c.querySelector(s); return e ? e.textContent.replace(/\s+/g, ' ').trim() : ''; };
  const dots = [...c.querySelectorAll('.g3dot')], size = d => d.querySelector('i').getBoundingClientRect().width;
  const r = c.getBoundingClientRect();
  return { step: c.dataset.step || '', stage: c.dataset.stage || '', lab: t('.g3stepl'), say: t('.g3-say p'), ask: t('.g3-ask p'), ok: t('.g3ok'), no: t('.g3no'),
    dots: dots.length, groups: [...c.querySelectorAll('.g3dg')].map(g => ({ n: g.querySelectorAll('.g3dot').length, c: getComputedStyle(g).getPropertyValue('--pc').trim() })),
    on: dots.findIndex(d => d.classList.contains('on')), done: dots.filter(d => d.classList.contains('done')).length,
    onSize: dots.filter(d => d.classList.contains('on')).map(size)[0] || 0, doneSize: dots.filter(d => d.classList.contains('done')).map(size)[0] || 0,
    onFilled: dots.filter(d => d.classList.contains('on')).every(d => getComputedStyle(d.querySelector('i')).backgroundColor !== 'rgb(255, 255, 255)'),
    doneFilled: dots.filter(d => d.classList.contains('done')).every(d => getComputedStyle(d.querySelector('i')).backgroundColor !== 'rgb(255, 255, 255)'),
    small: [...c.querySelectorAll('.g3dot, .g3sb, .g3link, .g3sync, .g3steps .g3opt')].map(b => b.getBoundingClientRect()).filter(b => b.width && Math.min(b.width, b.height) < 32).length,
    linked: (c.querySelector('.g3link') || {}).getAttribute ? c.querySelector('.g3link').getAttribute('aria-pressed') : '',
    sync: !!c.querySelector('.g3sync'), syncT: t('.g3sync'), vis: r.width > 50 && r.height > 50 && r.left >= 0 && r.right <= innerWidth + 1,
    words: c.textContent };
};
const card = p => p.evaluate(CARD);
const st = p => p.evaluate(() => window.AwsajSteps.state());
const click = (p, sel) => p.evaluate(s => { const e = document.querySelector(s); if (!e) return false; e.click(); return true; }, sel);
const tap = (p, sel) => p.locator(sel).first().click();

(async () => {
  const b = await chromium.launch();
  for (const lay of ['aplus', 'classic']) {
    const tag = `${SLUG} ${lay}`;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }).then(async c => (await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; }), c))   /* Write it steps only: Make it / See it have their own test (cpa_test.js) */; const p = await ctx.newPage(); await p.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } }); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    const load = async () => {
      await p.goto(`http://localhost:${PORT}/lessons/${SLUG}/index.html?layout=${lay}&bar=simple`);
      await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready && window.AwsajGuide3, null, { timeout: 25000 }); await wait(500);
      await p.evaluate(() => { if (!document.getElementById('guide').classList.contains('open')) window.AwsajPlayer.guide(true); }); await wait(400);
    };
    await load();
    // a multi-part problem, and the sources' own say lines
    const found = await p.evaluate(async () => { const A = window.AwsajSteps, out = { multi: null, own: 0, sources: {} };
      for (const it of A.list()) { const g = await A.guide(it.q); if (!g) continue;
        out.sources[g.source] = (out.sources[g.source] || 0) + 1;
        if ((g.source === 'engine' || g.source === 'paper') && g.steps.some(s => s.own)) out.own++;
        if (!out.multi && g.parts > 1 && g.total >= 3) out.multi = { q: it.q, total: g.total, parts: g.parts, steps: g.steps }; }
      return out; });
    ok(!!found.multi, `${tag}: a multi-part problem with 3 or more steps (${JSON.stringify(found.sources)})`);
    if (found.sources.engine || found.sources.paper) ok(found.own > 0, `${tag}: engine / paper steps keep their own say (${found.own} problems)`);
    const every = found.multi ? found.multi.steps : [];
    ok(every.every(s => s.say) && every.filter(s => s.first).every(s => s.ask) && every.some(s => s.look), `${tag}: SAY on every step, ASK at the start of each part, a LOOK FOR (${JSON.stringify(every.map(s => [s.part, !!s.say, !!s.ask, !!s.look]))})`);
    if (!found.multi) { await ctx.close(); continue; }
    const { q, total: M, parts: NP } = found.multi;

    /* ---------------- the card with the steps closed: its dots step through the lines only */
    // to the problem's slide (open goes there), then the steps closed
    await p.evaluate(q => window.AwsajSteps.open(q), q);
    await p.waitForFunction(() => window.AwsajSteps.state().open, null, { timeout: 9000 }); await wait(400);
    await p.evaluate(() => window.AwsajSteps.close()); await wait(500);
    await p.waitForFunction(() => document.querySelector('#guideBody > .g3 .g3steps'), null, { timeout: 8000 }).catch(() => { });
    let c = await card(p);
    const slide = c;
    ok(c && c.dots === M && !c.step && c.on < 0, `${tag}: steps closed: the card has ${M} dots, none current, the slide's lines (${c && c.dots} dots, on ${c && c.on})`);
    await tap(p, '#guideBody > .g3 .g3snext'); await wait(250);
    c = await card(p); let s = await st(p);
    ok(c.step === '1' && !s.open && c.say && c.say !== slide.say && /^Step 1 of \d+ · Part 1$/.test(c.lab), `${tag}: steps closed: the card's ▶ shows step 1's lines, the steps stay closed (${c.lab} | ${c.say} | open ${s.open})`);
    await tap(p, `#guideBody > .g3 .g3dot[data-k="${M - 1}"]`); await wait(250);
    c = await card(p); s = await st(p);
    ok(c.step === String(M) && !s.open && c.done === M - 1, `${tag}: steps closed: a dot goes to its step's lines (step ${c.step}, ${c.done} done, open ${s.open})`);
    for (let i = 0; i < M; i++) { await tap(p, '#guideBody > .g3 .g3sprev'); await wait(150); }
    c = await card(p);
    ok(!c.step && c.say === slide.say, `${tag}: steps closed: ◀ from step 1 brings back the slide's lines (${c.say})`);

    /* ---------------- linked (the default): Next / Back on the steps move the card */
    ok(c.linked === 'true', `${tag}: linked by default (${c.linked})`);
    await p.evaluate(q => window.AwsajSteps.open(q), q);
    await p.waitForFunction(() => window.AwsajSteps.state().open, null, { timeout: 9000 }); await wait(500);
    c = await card(p);
    const s1 = c;
    ok(c.step === '1' && c.stage === '1' && /^(?:.+ · )?step 1 of \d+ · Part 1$/i.test(c.lab) && c.say && c.ask, `${tag}: the steps open on step 1: the card shows step 1 (${c.lab} | ${c.say} | ${c.ask})`);
    if (SHOTS && lay === 'aplus') await p.screenshot({ path: path.join(SHOTS, '10-guide-follows-step1.png') });
    await click(p, '.ps-layer .ps-next'); await wait(350);
    c = await card(p); s = await st(p);
    const s2 = c;
    ok(c.step === '2' && s.step === 2 && c.say !== s1.say, `${tag}: Next on the steps changes the card's text (${s1.say} -> ${c.say})`);
    ok(new RegExp(`^(?:.+ · )?step 2 of \\d+ · Part ${every[1].part}$`, "i").test(c.lab), `${tag}: the label "Step N of M · Part P" (${c.lab})`);
    if (SHOTS && lay === 'aplus') await p.screenshot({ path: path.join(SHOTS, '10-guide-follows-step2.png') });
    await click(p, '.ps-layer .ps-back'); await wait(350);
    c = await card(p);
    ok(c.step === '1' && c.say === s1.say && c.ask === s1.ask && c.ok === s1.ok, `${tag}: Back on the steps restores the card's text (${c.say})`);

    /* ---------------- the dots */
    ok(c.dots === M && c.groups.length === NP && c.groups.reduce((a, g) => a + g.n, 0) === M, `${tag}: one dot per step, grouped by part (${JSON.stringify(c.groups)})`);
    ok(new Set(c.groups.map(g => g.c)).size === NP, `${tag}: each part's dots in its own color (${c.groups.map(g => g.c).join(' ')})`);
    const gap = await p.evaluate(() => { const g = [...document.querySelectorAll('#guideBody > .g3 .g3dg')]; if (g.length < 2) return 0;
      const a = g[0].querySelectorAll('.g3dot'), d = g[1].querySelector('.g3dot'), last = a[a.length - 1].getBoundingClientRect(), nx = d.getBoundingClientRect();
      const inner = a.length > 1 ? a[1].getBoundingClientRect().left - a[0].getBoundingClientRect().left : 28;
      return Math.round(nx.left - last.left - inner); });
    ok(gap >= 6 || NP < 2, `${tag}: a gap between the parts' dots (${gap} px more than between dots)`);
    ok(!c.small, `${tag}: the card's dots, arrows and link are easy to touch (32 px or more: the Guide is drawn at 80%) (${c.small} smaller)`);
    // tap the last dot: the steps on screen follow (linked)
    await tap(p, `#guideBody > .g3 .g3dot[data-k="${M - 1}"]`); await wait(400);
    c = await card(p); s = await st(p);
    ok(c.step === String(M) && s.step === M && c.on === M - 1 && c.done === M - 1, `${tag}: a tap on a dot goes to that step and the steps follow (card ${c.step}, steps ${s.step}, ${c.done} done)`);
    ok(c.onFilled && c.doneFilled && c.onSize > c.doneSize + 4, `${tag}: the current dot filled and larger, done dots filled and smaller (${c.onSize} / ${c.doneSize} px)`);
    if (SHOTS && lay === 'aplus') await p.screenshot({ path: path.join(SHOTS, '10-guide-follows-step3.png') });
    // the card's ◀ moves the steps (linked)
    await tap(p, '#guideBody > .g3 .g3sprev'); await wait(400);
    c = await card(p); s = await st(p);
    ok(c.step === String(M - 1) && s.step === M - 1, `${tag}: the card's ◀ moves the steps on screen too (card ${c.step}, steps ${s.step})`);
    await tap(p, '#guideBody > .g3 .g3snext'); await wait(400);
    s = await st(p);
    ok(s.step === M, `${tag}: the card's ▶ moves the steps on screen too (steps ${s.step})`);
    ok(!WORDS.test(c.words), `${tag}: the card's wording (no em dash, no "test")`);

    /* ---------------- closing the steps: the slide's own lines */
    await click(p, '.ps-layer .ps-x'); await wait(400);
    c = await card(p);
    ok(!c.step && c.say === slide.say && c.ask === slide.ask && !c.lab, `${tag}: closing the steps brings back the slide's lines (${c.say})`);

    /* ---------------- unlinked: each moves on its own */
    await p.evaluate(q => window.AwsajSteps.open(q), q);
    await p.waitForFunction(() => window.AwsajSteps.state().open, null, { timeout: 9000 }); await wait(500);
    await tap(p, '#guideBody > .g3 .g3link'); await wait(250);
    c = await card(p);
    const ls = await p.evaluate(() => localStorage.getItem('awsajPlayer:stepsLink'));
    ok(c.linked === 'false' && ls === 'off', `${tag}: the chain button unlinks (${c.linked}, saved ${ls})`);
    await tap(p, '#guideBody > .g3 .g3snext'); await wait(350);
    c = await card(p); s = await st(p);
    ok(c.step === '2' && s.step === 1, `${tag}: unlinked: the card's ▶ moves the card only (card ${c.step}, steps ${s.step})`);
    ok(c.sync && /back to the step on screen/i.test(c.syncT), `${tag}: unlinked: "Back to the step on screen" shows (${c.syncT})`);
    await click(p, '.ps-layer .ps-next'); await wait(250); await click(p, '.ps-layer .ps-next'); await wait(350);
    c = await card(p); s = await st(p);
    ok(s.step === 3 && c.step === '2', `${tag}: unlinked: Next on the steps leaves the card where it is (card ${c.step}, steps ${s.step})`);
    await tap(p, `#guideBody > .g3 .g3dot[data-k="0"]`); await wait(300);
    c = await card(p); s = await st(p);
    ok(c.step === '1' && s.step === 3, `${tag}: unlinked: a dot moves the card only (card ${c.step}, steps ${s.step})`);
    if (SHOTS && lay === 'aplus') await p.screenshot({ path: path.join(SHOTS, '10-guide-unlinked.png') });
    await tap(p, '#guideBody > .g3 .g3sync'); await wait(300);
    c = await card(p);
    ok(c.step === '3' && !c.sync, `${tag}: "Back to the step on screen" brings the card to the steps' step (${c.step})`);
    await click(p, '.ps-layer .ps-x'); await wait(300);

    /* ---------------- the choice is remembered */
    await load();
    const g = await p.evaluate(() => window.AwsajGuide3.steps().linked);
    await p.evaluate(q => window.AwsajSteps.open(q), q);
    await p.waitForFunction(() => window.AwsajSteps.state().open, null, { timeout: 9000 }); await wait(500);
    c = await card(p);
    ok(g === false && c.linked === 'false' && c.step === '', `${tag}: unlinked after a reload (linked ${g}, button ${c.linked}, the card stays on the slide's lines: step "${c.step}")`);
    await tap(p, '#guideBody > .g3 .g3link'); await wait(250);
    c = await card(p);
    const ls2 = await p.evaluate(() => localStorage.getItem('awsajPlayer:stepsLink'));
    ok(c.linked === 'true' && ls2 == null && c.step === '1', `${tag}: linking again joins the step on screen (step ${c.step}, saved ${ls2})`);
    await click(p, '.ps-layer .ps-x'); await wait(300);
    /* ---------------- engine / paper steps keep their own say (a G3 lesson with Regenerate matches and a paper item) */
    const G3 = 'g3-add-two-4-digit-numbers-one-exchange';
    await p.goto(`http://localhost:${PORT}/lessons/${G3}/index.html?layout=${lay}&bar=simple`);
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready && window.AwsajGuide3, null, { timeout: 25000 }); await wait(500);
    await p.evaluate(() => { if (!document.getElementById('guide').classList.contains('open')) window.AwsajPlayer.guide(true); }); await wait(300);
    const eng = await p.evaluate(async () => { const A = window.AwsajSteps, out = { srcs: {} };
      for (const it of A.list()) { const g = await A.guide(it.q); if (!g) continue; out.srcs[g.source] = (out.srcs[g.source] || 0) + 1;
        if (!out.q && (g.source === 'engine' || g.source === 'paper') && g.steps[0].own && g.steps[0].say) { out.q = it.q; out.say = g.steps[0].say; out.src = g.source; } }
      return out; });
    ok(!!eng.q, `${G3} ${lay}: an engine or paper problem whose steps carry their own say (${JSON.stringify(eng.srcs)})`);
    if (eng.q) {
      await p.evaluate(q => window.AwsajSteps.open(q), eng.q);
      await p.waitForFunction(() => window.AwsajSteps.state().open, null, { timeout: 9000 }); await wait(500);
      c = await card(p);
      const bare = x => String(x || '').replace(/[“”"]/g, '').replace(/\s+/g, ' ').trim();
      ok(c && c.step === '1' && bare(c.say) === bare(eng.say), `${G3} ${lay}: the ${eng.src} step's own say is the card's SAY (${c && c.say} / ${eng.say})`);
      await p.evaluate(() => window.AwsajSteps.close()); await wait(300);
    }
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 3).join(' | ')})`);
    await ctx.close();
  }
  await b.close();
  console.log(`probsteps3_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
