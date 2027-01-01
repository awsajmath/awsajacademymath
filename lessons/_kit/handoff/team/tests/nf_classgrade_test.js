// The class's grade and the picture facts (audit 25 Dec, build steps 4 and 5).
//   A: a lesson the calendar borrows from another grade's folder (classgrade.js) opens the class's own fluency ladder, and
//      its homework has that grade's facts and name; a lesson two grades teach follows the grade page last used; on the
//      Intervention pathway it is the lesson's own grade.
//   B: the clock, money and fraction facts in One at a time, Four boxes and One student: the words are as big as a number
//      fact's, inside their card, beside or under the picture and never over it.
//   node lessons/_kit/handoff/team/tests/nf_classgrade_test.js PORT [shots folder]
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const PORT = +(process.argv[2] || 8977), B = `http://localhost:${PORT}`, SHOTS = process.argv[3];
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const GN = { PK: 'PK4', K: 'Kindergarten' }, gname = g => GN[g] || 'Grade ' + g.slice(1);

(async () => {
  const b = await chromium.launch(), errs = [];
  const page = async (size, keep) => {
    const ctx = await b.newContext({ viewport: size, serviceWorkers: 'block' });
    await ctx.addInitScript(k => { if (!sessionStorage.t) { sessionStorage.t = 1; Object.keys(k).forEach(x => localStorage.setItem(x, k[x])); } }, keep || {});
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(p.url() + ': ' + e.message)); return p;
  };
  const S = (p, fn, a) => p.evaluate(([f, a]) => new Function('r', 'a', f)(document.querySelector('#nfRoot').shadowRoot, a), [fn, a]);
  const click = async (p, sel) => { const n = await S(p, 'const e = r.querySelector(a); if (e) e.click(); return !!e;', sel); await p.waitForTimeout(350); return n; };

  // --- A: the class's grade
  const ladder = {}, L = g => ladder[g] || (ladder[g] = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/fluency', g + '.json'), 'utf8')));
  const shared = 'g1-count-in-2s-5s-and-10s';
  for (const [slug, keep, g] of [['g2-the-8-times-table', {}, 'G3'], ['g1-the-5-and-10-times-tables', {}, 'G3'], ['g2-the-8-times-table', { awsaj_pathway: 'intervention' }, 'G2'],
    [shared, { awsaj_route: '{"g":"G2"}' }, 'G2'], [shared, { awsaj_route: '{"g":"G1"}' }, 'G1'], [shared, {}, 'G1'], ['g3-round-to-the-nearest-10', { awsaj_route: '{"g":"G5"}' }, 'G3']]) {
    const who = slug + ' ' + JSON.stringify(keep), lv = L(g).lessons[slug];
    ok(lv, `${who}: on the ${g} ladder`);
    const p = await page({ width: 1440, height: 900 }, keep);
    await p.goto(`${B}/lessons/${slug}/index.html?layout=aplus&bar=simple&nf=1`);
    await p.waitForFunction(() => { const h = document.querySelector('#nfRoot'); return h && h.shadowRoot.querySelector('.mixrow'); }, null, { timeout: 30000 }).catch(() => {});
    const t = await S(p, 'return r.querySelector(".nf").innerText').catch(() => '');
    ok(t.includes(`${gname(g)} · Level ${lv} of `), `${who}: the panel is ${gname(g)} Level ${lv}`);
    const inLesson = await p.evaluate(() => [...document.querySelectorAll('#stage section')].filter(s => /^\s*Homework/.test(s.innerText)).length);
    ok(inLesson > 5, `${who}: the homework is in the lesson (${inLesson})`);
    await p.goto(`${B}/lessons/paper/index.html?print=sheet.html&nosw=1&src=/lessons/papers/${slug}/homework-core.json`);
    await p.waitForFunction(() => /Facts/.test(document.body.innerText), null, { timeout: 15000 }).catch(() => {});
    const h = await p.evaluate(() => document.body.innerText);
    ok(h.includes(gname(g) + ' · Core') && h.includes(`level ${lv} of `), `${who}: homework says ${gname(g)}, level ${lv} (${(h.match(/level \d+ of/) || [])[0]}, ${(h.match(/(PK4|Kindergarten|Grade \d) · Core/) || [])[0]})`);
    await p.context().close();
  }

  // a student's link carries the class's grade
  { const p = await page({ width: 1366, height: 768 }, { awsaj_route: '{"g":"G2"}' }); await p.goto(`${B}/lessons/student/?l=${shared}&p=exit`); await p.waitForFunction(() => window.AwsajClassGrade, null, { timeout: 15000 });
    const u = await p.evaluate(l => AwsajParts.link({ l, p: ['fluency', 'hw'] }), shared); ok(/&cg=G2$/.test(u), 'the link says Grade 2: ' + u);
    const q = await page({ width: 1366, height: 768 }); await q.goto(`${B}/lessons/student/?${u.split('?')[1]}`); await q.waitForFunction(() => window.__ready, null, { timeout: 40000 }).catch(() => {});
    ok(await q.evaluate(s => window.__ready && AwsajClassGrade(s), shared) === 'G2', "the student's page uses Grade 2"); await p.context().close(); await q.context().close(); }

  // --- B: the picture facts, on the class board and a Chromebook
  const pic = []; for (const g of ['G1', 'G2', 'G3', 'G4']) L(g).skills.forEach(s => { if (s.facts.some(f => f.g)) pic.push([g, s.id]); });
  ok(pic.length === 8, 'eight picture skills (' + pic.length + ')');
  for (const [w, hgt] of [[1920, 1080], [1366, 768]]) for (const [g, id] of pic) for (const [round, who] of [['one', 'class'], ['four', 'class'], ['one', 'one']]) {
    const at = `${w} ${id} ${who === 'one' ? 'one student' : round}`, p = await page({ width: w, height: hgt });
    await p.route('**/numfluency.js*', r => { const s = fs.readFileSync(path.join(ROOT, 'lessons/player/numfluency.js'), 'utf8');
      r.fulfill({ contentType: 'text/javascript', body: s.replace('window.AwsajNF = { open,', 'window.__T = { set: (g, id, o) => { picks = [{ g, k: "S", id }]; Object.assign(SET, o); render(); }, fin: () => finish() };\n  window.AwsajNF = { open,') }); });
    await p.goto(`${B}/number-fluency.html`); await p.waitForFunction(() => window.__T && window.AwsajNF, null, { timeout: 15000 });
    await p.evaluate(async ([g]) => { await AwsajNF.loadV(g); await AwsajNF.open('set'); }, [g]); await p.waitForTimeout(400);
    await p.evaluate(([g, id, round, who]) => __T.set(g, id, { round, who, sec: 'tap' }), [g, id, round, who]); await p.waitForTimeout(250);
    await click(p, `[data-act=play][data-who=${who}]`); await click(p, '[data-act=asksec][data-v=tap]'); await click(p, '[data-act=cardgo]');
    await p.waitForFunction(() => [...document.querySelector('#nfRoot').shadowRoot.querySelectorAll('.fgq')].some(e => e.offsetWidth), null, { timeout: 9000 }).catch(() => {});
    const look = () => S(p, `const R = e => { const b = e.getBoundingClientRect(); return { x: b.left, y: b.top, X: b.right, Y: b.bottom, w: b.width }; };
      return [...r.querySelectorAll('.fgq')].filter(e => e.offsetWidth).map(e => { const pic = e.previousElementSibling, q = R(e), i = R(pic.querySelector('svg') || pic), c = getComputedStyle(e);
        return { t: e.innerText, fs: parseFloat(c.fontSize), pos: c.position, up: parseFloat(getComputedStyle(e.parentElement).fontSize), q, i,
          over: Math.min(q.X, i.X) - Math.max(q.x, i.x) > 2 && Math.min(q.Y, i.Y) - Math.max(q.y, i.y) > 10,
          off: q.x < 0 || q.X > innerWidth || q.Y > innerHeight || i.y < 0 || i.X > innerWidth || i.w < 24 }; });`);
    const judge = (a, k) => { ok(a.length >= (round === 'four' && k === 'problem' ? 4 : 1), `${at}: the ${k} shows (${a.length})`);
      const bad = a.filter(x => x.pos !== 'static' || x.fs < x.up * .55 || x.over || x.off); ok(!bad.length, `${at}, ${k}: words beside the picture (${JSON.stringify(bad[0])})`); };
    judge(await look(), 'problem');
    if (SHOTS) await p.screenshot({ path: `${SHOTS}/${w}-${id}-${who}-${round}.png` });
    if (round === 'one' && who === 'class') { await p.evaluate(() => __T.fin()); await p.waitForTimeout(500);
      for (let i = 0; i < 6 && await click(p, '[data-act=enext]'); i++); await click(p, '[data-act=showall]');
      const m = (await look()).map(x => Object.assign(x, { off: false })); if (m.length) judge(m, 'answers');
      if (SHOTS) await p.screenshot({ path: `${SHOTS}/${w}-${id}-answers.png` }); }
    await p.context().close();
  }
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 3).join(' | '));
  await b.close();
  console.log(`nf_classgrade: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
