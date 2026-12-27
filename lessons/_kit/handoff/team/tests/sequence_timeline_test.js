// The lesson sequence timeline (Tim, 5 Dec, night; lessons/player/seqbar.js, home/sequence.json,
// home/sequence-intervention.json): a thin row at the very bottom of the lesson screen, under the tool bar, centred, with
// this lesson at the centre; ‹ › go to the previous / next lesson or assessment; tooltips; assessments as diamonds; the
// intervention pathway runs through the rungs grade to grade; it works on slides, the Sheet view and the paper player;
// Settings turns it off; the classic player has no row.
//   node lessons/_kit/handoff/team/tests/sequence_timeline_test.js PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const PORT = +(process.argv[2] || 8977), B = `http://localhost:${PORT}`;
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const Q = '?layout=aplus&bar=simple';
// the Unit button of the bottom bar opens the timeline
const openUnit = async p => { if (await p.evaluate(() => { const e = document.getElementById('lyUnitPop'); return !!e && e.hidden; })) { await p.click('[aria-controls=lyUnitPop], #lyUnit, .ly-unit'); await p.waitForTimeout(500); } };
const ready = p => p.waitForFunction(() => window.AwsajSeq && window.AwsajSeq.ready, null, { timeout: 30000 });
const G = JSON.parse(fs.readFileSync(path.join(ROOT, 'home/sequence.json'), 'utf8'));
const I = JSON.parse(fs.readFileSync(path.join(ROOT, 'home/sequence-intervention.json'), 'utf8'));

// the expected neighbours, from the data: the next / previous item that has a page
function expectGrade(slug, d) {
  const it = G.paces.Standard.items, i = it.findIndex(x => x.k === 'l' && !x.o && x.g === 'G2' && G.L[x.l][0] === 'lessons/' + slug + '/');
  for (let j = i + d; j >= 0 && j < it.length; j += d) { const x = it[j]; if (x.k === 'l' ? G.L[x.l][0] : x.h) return x; }
  return null;
}
const geom = (p, sel) => p.evaluate(s => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); return { l: r.left, r: r.right, t: r.top, b: r.bottom, w: r.width, h: r.height, cx: r.left + r.width / 2, d: getComputedStyle(e).display }; }, sel);

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
  const errs = [];
  const page = async u => { const p = await ctx.newPage(); p.on('pageerror', e => errs.push(u + ': ' + e.message)); await p.goto(B + '/' + u); await ready(p); await p.waitForTimeout(1500); return p; };

  // ---- data
  ok(G.L.length > 500 && ['Standard', 'Priority', 'Essential'].every(k => G.paces[k] && G.paces[k].items.length > 500), 'home/sequence.json: every grade in each pacing');
  ok(Object.keys(I.strands).length === 8 && Object.values(I.strands).every(s => s.items[0].k === 's' && s.items.some(x => x.k === 'pre') && s.items.some(x => x.k === 'post')), 'home/sequence-intervention.json: 8 strands, strand assessment first, rung pre and post');

  for (const [w, h] of [[1366, 768], [1920, 1080]]) {
    await ctx.pages().forEach(x => x.close());
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(e.message)); await p.setViewportSize({ width: w, height: h });
    await p.goto(`${B}/lessons/g2-turns-and-angles/index.html${Q}&pw=grade`); await ready(p); await p.waitForTimeout(1800);
    const tag = `${w}x${h}`;
    // ---- in the lesson screen teachers see, the row is in the Unit pop-up: the Unit button in the bottom bar opens it
    ok(!(await geom(p, '#seqbar')) || (await geom(p, '#seqbar')).h === 0, `${tag}: the row is put away until Unit is tapped`);
    await openUnit(p);
    const pop = await geom(p, '#lyUnitPop'), row = await geom(p, '#seqbar'), vp = await geom(p, '#seqbar .sq-vp'), cur = await geom(p, '#seqbar .sq-i[aria-current]');
    const pv = await geom(p, '#seqbar .sq-nav.pv'), nx = await geom(p, '#seqbar .sq-nav.nx');
    ok(pop && pop.l >= 0 && pop.r <= w && pop.b <= h && row && row.d === 'flex' && row.h >= 40 && row.l >= pop.l - 1 && row.r <= pop.r + 1, `${tag}: Unit opens the row, all of it on the screen ${JSON.stringify([pop, row])}`);
    ok(cur && vp && Math.abs(cur.cx - vp.cx) <= 3, `${tag}: this lesson is at the centre of the row (${cur && cur.cx} / ${vp && vp.cx})`);
    ok(pv && nx && vp.l - pv.r >= 0 && vp.l - pv.r <= 12 && nx.l - vp.r >= 0 && nx.l - vp.r <= 12, `${tag}: ‹ and › right beside the strip`);
    const kinds = await p.evaluate(() => ['s', 'pre', 'post', 'x', 'l'].map(k => document.querySelectorAll(`#seqbar .sq-i[data-k="${k}"]`).length));
    ok(kinds.every(n => n > 0), `${tag}: lessons and all the assessments are there (strand, pre, post, CCSS) ${kinds}`);
    ok(await p.evaluate(() => [...document.querySelectorAll('#seqbar .sq-ul')].some(e => e.textContent === 'Unit: Shape') && document.querySelector('#seqbar .sq-u.now .sq-ul').textContent === 'Unit: Shape'), `${tag}: units in pills ("Unit: Shape" the current one)`);
    ok(await p.evaluate(() => { const c = +document.querySelector('#seqbar [aria-current]').dataset.j; return [...document.querySelectorAll('#seqbar .sq-d')].every(d => (+d.dataset.j < c) === d.classList.contains('f') || d.classList.contains('nb')); }), `${tag}: lessons before this one are filled (done), the rest open`);
    ok(await p.evaluate(() => document.querySelectorAll('#seqbar .sq-u.next, #seqbar .sq-u.ng').length > 0 && document.querySelectorAll('#seqbar .sq-gr').length > 0), `${tag}: units after this one and the next grade in new colours, grade markers`);
    if (w !== 1366) continue;

    // ---- tooltips: a lesson, an assessment
    await p.hover('#seqbar .sq-i[aria-current] ~ .sq-i[data-k="l"]'); await p.waitForTimeout(200);
    let t = await p.evaluate(() => { const e = document.getElementById('sqTip'); return e && !e.hidden ? { txt: e.textContent, b: e.getBoundingClientRect().bottom, t: document.getElementById('seqbar').getBoundingClientRect().top } : null; });
    ok(t && /Lesson \d+ of \d+/.test(t.txt) && /Unit: Shape/.test(t.txt) && /2\.G\.A\.\d/.test(t.txt) && t.b <= t.t, `tooltip on a lesson: name, Lesson n of N, unit, standard, above the row ${JSON.stringify(t)}`);
    await p.hover('#seqbar .sq-i[aria-current] ~ .sq-i[data-k="post"]'); await p.waitForTimeout(200);
    t = await p.evaluate(() => { const e = document.getElementById('sqTip'); return e && !e.hidden ? e.textContent : ''; });
    ok(/Unit post-assessment · STOP/.test(t) && /Last day/.test(t) && /Unit: Shape/.test(t), 'tooltip on an assessment: what and when ' + t);
    await p.mouse.move(5, 5); await p.waitForTimeout(100);
    ok(await p.evaluate(() => document.getElementById('sqTip').hidden), 'the tooltip goes when the mouse leaves');
    // focus: the tooltip too, and ← → move along the marks without changing the slide
    const slide0 = await p.evaluate(() => AwsajPlayer.nav.cur());
    await p.focus('#seqbar .sq-i[aria-current]'); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(150);
    t = await p.evaluate(() => ({ tip: !document.getElementById('sqTip').hidden, f: document.activeElement.dataset.j, c: document.querySelector('#seqbar [aria-current]').dataset.j, s: AwsajPlayer.nav.cur() }));
    ok(t.tip && +t.f === +t.c + 1 && t.s === slide0, 'keys: focus shows the tooltip, → moves to the next mark, the slide stays ' + JSON.stringify(t));
    await p.keyboard.press('Escape');

    // ---- ‹ ›: the previous and next lesson
    const nx1 = expectGrade('g2-turns-and-angles', 1), pv1 = expectGrade('g2-turns-and-angles', -1);
    const pvHref = await p.evaluate(() => AwsajSeq.href(AwsajSeq.prev()));
    ok(pv1 && new URL(pvHref).pathname === '/' + G.L[pv1.l][0], `‹ goes to the previous lesson (${pvHref})`);
    await Promise.all([p.waitForURL(/g2-make-3d-shapes|sq=/, { timeout: 15000 }), p.click('#seqbar .sq-nav.nx')]);
    ok(nx1 && new URL(p.url()).pathname === '/' + G.L[nx1.l][0], `› goes to the next lesson (${p.url()})`);
    await ready(p); await p.waitForTimeout(800);
    ok(await p.evaluate(() => /make-3d-shapes/.test(location.pathname) && AwsajSeq.seq().kind === 'grade' && document.querySelector('#seqbar [aria-current]') !== null), 'the next lesson has the timeline, still the grade level pathway, centred on it');
    // a click on a dot goes there
    const dot = await p.evaluate(() => { const c = +document.querySelector('#seqbar [aria-current]').dataset.j; return `#seqbar .sq-i[data-j="${c - 1}"]`; });
    await openUnit(p); await Promise.all([p.waitForURL(/turns-and-angles/, { timeout: 15000 }), p.click(dot)]);
    ok(new URL(p.url()).pathname.includes('turns-and-angles'), 'a click on a dot goes to that lesson');
    await p.close();
  }

  // ---- a unit's end: STOP next; › goes to the post-assessment in the paper player, and the timeline goes on there
  let p = await page(`lessons/g2-draw-polygons/index.html${Q}&pw=grade`);
  const n = await p.evaluate(() => { const q = AwsajSeq.seq(), j = AwsajSeq.next(); return { k: q.items[j].it.k, h: AwsajSeq.href(j) }; });
  ok(n.k === 'post' && /lessons\/paper\/\?pdf=lessons\/tests\/g2-shape\/standard-post\.pdf/.test(n.h), 'the last lesson of a unit: › is the unit post-assessment (STOP) ' + JSON.stringify(n));
  await openUnit(p); await Promise.all([p.waitForURL(/lessons\/paper\//, { timeout: 15000 }), p.click('#seqbar .sq-nav.nx')]); await ready(p); await p.waitForTimeout(1500);
  let s = await p.evaluate(() => { const c = document.querySelector('#seqbar [aria-current]'); return { k: c && c.dataset.k, cx: c && c.getBoundingClientRect().left + c.getBoundingClientRect().width / 2 }; });
  ok(s.k === 'post' && Math.abs(s.cx - 683) <= 3, 'the post-assessment in the paper player: the timeline is centred on its diamond ' + JSON.stringify(s));
  ok(await p.evaluate(() => { const q = AwsajSeq.seq(), j = AwsajSeq.next(), pj = AwsajSeq.prev(); return j > q.cur && q.items[pj].it.k === 'l'; }), 'from the post-assessment, › goes on past the unit and ‹ back to its last lesson');
  await p.close();

  // ---- the Sheet view and a homework paper in the player
  p = await page(`lessons/g2-turns-and-angles/index.html${Q}&pw=grade#sheet`);
  s = { row: await geom(p, '#seqbar'), sheet: await geom(p, '#sheet'), sb: await geom(p, '#sbar'), mode: await p.evaluate(() => AwsajPlayer.nav.mode()) };
  ok(s.mode === 'sheet' && s.row.d === 'flex' && s.sheet.b <= s.row.t + 1 && Math.abs(s.sb.b - s.row.t) <= 1, 'the Sheet view: the row under the tool bar, the sheet above ' + JSON.stringify(s));
  await p.close();
  p = await page(`lessons/paper/${Q}&src=lessons/papers/g2-turns-and-angles/homework-core.json&back=lessons/g2-turns-and-angles/`);
  s = await p.evaluate(() => { const q = AwsajSeq.seq(); return q && { k: q.kind, path: q.items[q.cur].it.l != null ? document.querySelector('#seqbar [aria-current]').getAttribute('href') : '' }; });
  ok(s && s.k === 'grade' && /g2-turns-and-angles\//.test(s.path), 'a homework paper in the player: the timeline is on its lesson ' + JSON.stringify(s));
  await p.close();

  // ---- the intervention pathway: from a strand (?pw=<strand>), through the rungs grade to grade
  p = await page(`lessons/k-sort-3-d-shapes/index.html${Q}#slides&pw=geometry`);
  s = await p.evaluate(() => { const q = AwsajSeq.seq(), nj = AwsajSeq.next(), x = q.items[nj].it, after = q.items.slice(nj + 1).find(y => y.it.k !== 'l');
    return { kind: q.kind, strand: q.strand, first: q.items[0].it.k, next: x.k, nextG: x.g, after: after && after.it.k, afterG: after && after.it.g,
      now: document.querySelector('#seqbar .sq-u.now .sq-ul').textContent, nextPill: (document.querySelector('#seqbar .sq-u.now ~ .sq-u.next .sq-ul') || {}).textContent,
      href: AwsajSeq.href(nj), tipPre: '' }; });
  ok(s.kind === 'intervention' && s.strand === 'geometry' && s.first === 's', 'intervention: the strand, the strand assessment first ' + JSON.stringify(s));
  ok(s.now === 'Rung: K' && s.nextPill === 'Rung: Grade 1' && s.next === 'post' && s.nextG === 'K' && s.after === 'pre' && s.afterG === 'G1', 'intervention: the K rung ends (rung post, STOP), then the Grade 1 rung (rung pre) in a new colour ' + JSON.stringify(s));
  const preJ = await p.evaluate(() => { const q = AwsajSeq.seq(); return q.items.findIndex((y, j) => j > q.cur && y.it.k === 'pre'); });
  t = await p.evaluate(j => { const el = document.querySelector(`#seqbar .sq-i[data-j="${j}"]`); el.focus(); const e = document.getElementById('sqTip'); return e.textContent; }, preJ);
  ok(/Rung pre-assessment/.test(t) && /Grade 1 rung/.test(t), 'intervention tooltip on the rung pre-assessment ' + t);
  const g1 = await p.evaluate(() => { const q = AwsajSeq.seq(); const j = q.items.findIndex((y, j) => j > q.cur && y.it.k === 'l' && y.it.g === 'G1'); return AwsajSeq.href(j); });
  await p.goto(g1); await ready(p); await p.waitForTimeout(1200);
  s = await p.evaluate(() => ({ kind: AwsajSeq.seq().kind, now: document.querySelector('#seqbar .sq-u.now .sq-ul').textContent, past: [...document.querySelectorAll('#seqbar .sq-u.past .sq-ul')].map(e => e.textContent) }));
  ok(s.kind === 'intervention' && s.now === 'Rung: Grade 1' && s.past.includes('Rung: K'), 'intervention: the Grade 1 lesson goes on in the same strand, the K rung done ' + JSON.stringify(s));
  await p.close();
  // the stored choice: the home page's Intervention pathway, no ?pw
  p = await ctx.newPage(); p.on('pageerror', e => errs.push(e.message));
  await p.goto(B + '/index.html'); await p.evaluate(() => { localStorage.setItem('awsaj_pathway', 'intervention'); localStorage.setItem('awsajSeq:strand', 'geometry'); });
  await p.goto(`${B}/lessons/k-sort-3-d-shapes/index.html${Q}`); await ready(p);
  ok(await p.evaluate(() => AwsajSeq.seq().kind === 'intervention' && AwsajSeq.seq().strand === 'geometry'), 'no ?pw: the pathway the home page keeps (intervention, the last strand)');
  await p.evaluate(() => { localStorage.setItem('awsaj_pathway', 'grade'); localStorage.removeItem('awsajSeq:strand'); });
  await p.goto(`${B}/lessons/k-sort-3-d-shapes/index.html${Q}`); await ready(p);
  ok(await p.evaluate(() => AwsajSeq.seq().kind === 'grade'), 'no ?pw: grade level by default');
  // the ladder's lesson links carry the strand
  await p.goto(B + '/lessons/intervention/geometry/'); await p.waitForSelector('.pw-body [data-open-lesson]', { state: 'attached', timeout: 20000 });
  ok(await p.evaluate(() => [...document.querySelectorAll('.pw-body [data-open-lesson]')].every(a => /#slides&pw=geometry$/.test(a.getAttribute('href')))), 'the intervention ladder opens lessons with #slides&pw=<strand>');
  await p.close();

  // ---- Settings: off hides the row and gives the room back; on by default
  p = await page(`lessons/g2-turns-and-angles/index.html${Q}&pw=grade`);
  const bar0 = await p.evaluate(() => parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--ap-bar')));
  await p.click('#sbar [data-sb=settings]').catch(() => p.evaluate(() => document.getElementById('apSetB').click()));
  await p.waitForSelector('#apSet [data-sqset]', { timeout: 5000 });
  ok(await p.evaluate(() => document.querySelector('#apSet [data-sqset]').getAttribute('aria-checked') === 'true'), 'Settings: "Lesson sequence timeline", on by default');
  await p.click('#apSet [data-sqset]'); await p.waitForTimeout(300);
  s = await p.evaluate(() => ({ on: document.documentElement.classList.contains('sq-on'), d: getComputedStyle(document.getElementById('seqbar')).display, bar: parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--ap-bar')), sb: document.getElementById('sbar').getBoundingClientRect().bottom }));
  ok(!s.on && s.d === 'none' && s.bar === bar0 - 44 && Math.abs(s.sb - 768) <= 1, 'Settings off: no row, the tool bar back at the bottom ' + JSON.stringify(s));
  await p.reload(); await ready(p); await p.waitForTimeout(800);
  ok(await p.evaluate(() => !document.documentElement.classList.contains('sq-on')), 'off is remembered');
  await p.evaluate(() => AwsajSeq.set(true)); await p.waitForTimeout(200);
  ok(await p.evaluate(() => document.documentElement.classList.contains('sq-on')), 'and on again');
  await p.close();

  // ---- the classic player: no row
  p = await ctx.newPage(); await p.goto(`${B}/lessons/g2-turns-and-angles/index.html?layout=classic`); await p.waitForTimeout(2500);
  ok(await p.evaluate(() => !document.documentElement.classList.contains('sq-on') && !document.getElementById('seqbar')), 'the classic player: no row');
  await p.evaluate(() => localStorage.setItem('awsajPlayer:layout', 'aplus')); await p.close();

  ok(!errs.length, 'no page errors ' + errs.join(' | '));
  await b.close();
  console.log(`\nsequence_timeline_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
