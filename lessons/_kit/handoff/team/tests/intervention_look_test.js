// The Intervention pathway in the grade level look (Tim, 5 Dec; handoff/intervention-look/PLAN.md; lessons/intervention/pathway.js).
// On 3 strand pages (geometry, measurement, operations-algebra), all grades open, Full chain:
//  - order top to bottom: the strand assessment (1 Before the unit) first, then one card per grade from PK4 to Grade 5,
//    each with 2 First day (rung pre-assessment), its lessons in chain order, then 3 Last day · STOP (rung post-assessment)
//  - a grade marker on the left of each grade; every lesson row has the grade's colour as its side bar and a tinted card
//  - every lesson row: the grade level row (Tim 16 Dec): PDF (when the lesson has one), Slides, Print, Fluency (lessons with a fluency level), Group, HW, Extra Practice, Answer key,
//    More resources (the big panel under the row); no Parts
//  - every button is clicked: every link it opens resolves (local files exist on disk and answer 200 from the server;
//    outside links are well-formed https URLs); every paperclip opens its pop-up, and every link in them is
//    checked the same way; the paperclips hold no presentation / student sheet / print / extra practice and no Tools;
//    the agent's picks (lessons not in the Weekly Pacing) keep their links with no "check" tag; Parts links to the home app's Parts
//    dialog for the lesson (index.html#parts=...), and the link is opened for 3 lessons per strand
//  - a real click on Slides opens the lesson in a new tab; Critical path hides the non-critical steps; Close all folds
//  - wording: no em dash, "instructional assistant" (never "TA"), "assessment" (never "test")
// In the home app (index.html), the same ladder in the Intervention pathway, and its Parts button opens the home Parts dialog.
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/intervention_look_test.js PORT
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '../../../../..');
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841), B = `http://127.0.0.1:${PORT}/`;
const STRANDS = ['geometry', 'measurement', 'operations-algebra'];
const GO = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };

// a link: local -> the file on disk (and the paper player's src / pdf too); outside -> a well-formed https URL
const head = u => new Promise(res => { const r = http.request(u, { method: 'HEAD' }, x => { res(x.statusCode); x.resume(); }); r.on('error', () => res(0)); r.end(); });
const seen = new Map();
async function linkOk(href) {
  if (seen.has(href)) return seen.get(href);
  let u; try { u = new URL(href); } catch (e) { seen.set(href, 'bad url'); return 'bad url'; }
  let bad = '';
  if (u.host === `127.0.0.1:${PORT}`) {
    const f = path.join(ROOT, decodeURIComponent(u.pathname)), file = u.pathname.endsWith('/') ? path.join(f, 'index.html') : f;
    if (!fs.existsSync(file)) bad = 'no file ' + u.pathname;
    for (const k of ['src', 'pdf']) { const v = u.searchParams.get(k); if (v && !fs.existsSync(path.join(ROOT, v))) bad = 'no ' + k + ' ' + v; }
    if (!bad) { const st = await head(u.origin + u.pathname); if (st !== 200) bad = 'HTTP ' + st + ' ' + u.pathname; }
  } else if (u.protocol !== 'https:' || !/^[a-z0-9.-]+\.[a-z]{2,}$/i.test(u.hostname) || /\s/.test(href)) bad = 'not a well-formed https link';
  seen.set(href, bad); return bad;
}

(async () => {
  const b = await chromium.launch();
  for (const S of STRANDS) {
    const L = S;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
    await ctx.addInitScript(() => { try { if (!sessionStorage.getItem('ilInit')) { localStorage.clear(); sessionStorage.setItem('ilInit', '1'); } } catch (e) { } });
    const p = await ctx.newPage(), errs = [];
    p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errs.push(m.text()); });
    await p.goto(B + `lessons/intervention/${S}/`); await p.waitForSelector('.pw-rung [data-mr-btn]', { state: 'attached', timeout: 20000 }); await p.waitForTimeout(300);
    // Critical path is the default: the non-critical steps are hidden
    const crit = await p.evaluate(() => [...document.querySelectorAll('.pw-step:not(.crit)')].every(e => getComputedStyle(e).display === 'none'));
    ok(crit, `${L}: Critical path hides the non-critical steps`);
    await p.click('[data-view=full]'); await p.click('[data-oc="1"]'); await p.waitForTimeout(200);
    // order and structure
    const st = await p.evaluate(() => {
      const tl = document.querySelector('.pw-ladder'), secs = [...tl.children];
      const pw = { first: secs[0] && secs[0].dataset.before !== undefined, grades: secs.slice(1).map(x => x.dataset.grade) };
      pw.cards = secs.slice(1).map(sec => { const it = sec.querySelector('.ll-items'), kids = [...it.children].map(k => k.classList.contains('pwl-card') ? 'card' : k.classList.contains('pwl-fold') ? 'fold' : k.classList.contains('pw-body') ? 'body' : k.classList.contains('pwl-review') ? 'review' : k.classList.contains('ll-ue') ? 'stop' : '?');
        const rows = [...sec.querySelectorAll('.pw-body .ll-ls')], u = getComputedStyle(sec.querySelector('.pwl-card')).getPropertyValue('--u').trim();
        const bar = rows.map(r => getComputedStyle(r).borderLeftColor), tint = getComputedStyle(sec.querySelector('.pwl-card')).backgroundColor;
        const steps = [...sec.querySelectorAll('[data-step]')].map(x => +x.dataset.step);
        return { g: sec.dataset.grade, kids: kids.join(','), mk: (sec.querySelector('.rail .pwl-mk') || {}).textContent, pre: /First day/i.test(sec.querySelector('.pwl-card .as-unit .as-when').textContent),
          stop: /Last day · STOP/i.test(sec.querySelector('.ll-ue .as-stop .as-when').textContent), n: rows.length, bars: new Set(bar).size, tint, u, steps };
      });
      // 13 Dec (v4): the start is the Strand placement test, once per strand, Form A or Form B
      pw.strand = /Once per strand/i.test(secs[0].querySelector('.as-strand .as-when').textContent) && /Strand assessment/.test(secs[0].textContent) && /Form A/.test(secs[0].textContent) && /Form B/.test(secs[0].textContent);
      return pw;
    });
    ok(st.first && st.strand, `${L}: the Strand assessment (once per strand, Form A and Form B) comes first`);
    ok(st.grades.length >= 4 && st.grades.every((g, i) => !i || GO.indexOf(g) > GO.indexOf(st.grades[i - 1])), `${L}: one card per grade, low to high (${st.grades.join(' ')})`);
    ok(st.cards.every(c => /^card,fold,body,(review,)?stop$/.test(c.kids) && c.pre && c.stop), `${L}: each grade: First day card, its lessons, then (13 Dec, v4: the review day card) Last day · STOP ${JSON.stringify(st.cards.map(c => c.kids))}`);
    ok(st.cards.every(c => c.mk && c.mk.trim() === (c.g === 'PK' ? 'PK4' : c.g)), `${L}: a grade marker on the left of each grade`);
    ok(st.cards.every(c => c.n > 0 && c.bars === 1 && c.u && !/rgba\(0, 0, 0, 0\)/.test(c.tint)), `${L}: every lesson row has its grade's side bar; the grade cards are tinted`);
    ok(st.cards.every(c => c.steps.every((n, i) => !i || n > c.steps[i - 1])), `${L}: lessons in chain order`);
    // every row's buttons
    const rows = await p.evaluate(() => [...document.querySelectorAll('.pw-body .ll-ls')].map(r => ({ id: r.dataset.lessonRow, none: !!r.querySelector('.ll-none'),
      btns: [...r.querySelectorAll('.ll-lb .ll-gb > *:not(.awp-t):not(.ll-sup)')].map(x => (x.dataset.mrBtn !== undefined) ? 'More' : x.textContent.trim().replace(/ · coming$/, '')),
      bo: [...r.querySelectorAll('.pwl-bo a')].map(a => a.href) })));
    const built = rows.filter(r => !r.none);
    ok(built.length > 10, `${L}: ${built.length} lesson rows`);
    // Tim 17-18 Dec: Answer key (with the PDF) and the daily Fluency chip (on lessons with a fluency level, home/nf_index.json)
    // 19 Dec (mockup 07 B): TEACH (PDF, Slides, Fluency) · PRACTICE (Print, HW, Extra Practice, Answer key) · HELP (Group, More resources)
    const want = btns => { const pdf = btns[0] === 'PDF', x = btns.filter(t => t !== 'PDF' && t !== 'Answer key' && t !== 'Fluency');
      return x.join(',') === 'Slides,Print,HW,Extra Practice,Group,More' && (pdf === btns.includes('Answer key')) && (!btns.includes('Fluency') || btns[btns.indexOf('Slides') + 1] === 'Fluency'); };
    const badRows = built.filter(r => !want(r.btns));
    ok(!badRows.length, `${L}: every row has PDF, Slides, Fluency | Print, HW, Extra Practice, Answer key | Group, More resources, in that order (${badRows.slice(0, 2).map(r => r.id + ':' + r.btns.join('|')).join('; ')})`);
    // click every link button: a capturing listener records where it goes (and stops the new tab), then the link is checked
    await p.evaluate(() => { window.__went = []; window.__goCap = e => { const a = e.target.closest('a'); if (a && a.closest('.pw-ladder')) { window.__went.push(a.href); e.preventDefault(); } }; document.addEventListener('click', window.__goCap, true); });
    const nA = await p.evaluate(() => { const as = [...document.querySelectorAll('.pw-ladder a')]; as.forEach(a => a.click()); return as.length; });
    const went = await p.evaluate(() => window.__went);
    ok(went.length === nA && nA > built.length * 4, `${L}: every link on the ladder clicked (${went.length} of ${nA})`);
    const badL = []; for (const h of went) { if (/#step-/.test(h) && new URL(h).pathname === new URL(p.url()).pathname) continue; const e = await linkOk(h); if (e) badL.push(h + ' ' + e); }
    ok(!badL.length, `${L}: every row and assessment link opens (${badL.length} bad: ${badL.slice(0, 3).join('; ')})`);
    const steps = await p.evaluate(() => [...document.querySelectorAll('.pwl-bo a')].map(a => a.getAttribute('href')));
    const badSteps = []; for (const h of steps) { const [pth, id] = h.split('#'); if (!pth) { if (!(await p.evaluate(i => !!document.getElementById(i), id))) badSteps.push(h); } else { const sl = pth.replace(/^\.\.\//, '').replace(/\/$/, ''); const pj = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/intervention/pathways.json'), 'utf8')); const s2 = pj.strands.find(x => x.id === sl); if (!s2 || !s2.rungs.some(r => r.steps.some(x => 'step-' + x.step === id))) badSteps.push(h); } }
    ok(!badSteps.length, `${L}: every "Builds on" / "Needed for" link goes to a real step (${badSteps.slice(0, 3).join(', ')})`);
    // every paperclip: opens, its links resolve, nothing that is on the row, no Tools
    const clips = await p.evaluate(() => [...document.querySelectorAll('.pw-body [data-mr-btn]')].map(c => c.dataset.mrBtn));
    const clipBad = [], clipForbidden = []; let clipLinks = 0, opened = 0;
    for (const k of clips) {
      await p.click(`.pw-body [data-mr-btn="${k}"]`);
      const R = await p.evaluate(() => { const P = document.querySelector('.ll-mrp'); return P ? { links: [...P.querySelectorAll('a')].map(a => [a.textContent.trim(), a.href]), secs: [...P.querySelectorAll('[data-clip-sec]')].map(s => s.dataset.clipSec), txt: P.innerText } : null; });
      if (R) opened++;
      if (R) for (const [t, h] of R.links) { clipLinks++; const e = await linkOk(h); if (e) clipBad.push(k + ' ' + t + ' ' + e); if (/^(Presentation|Student sheet|Print)/i.test(t) || /#slides|#print|sheet\.pdf$|extra\.pdf$|toytheater|polypad|mathlearningcenter|mathsbot|didax|digital-tools/.test(h)) clipForbidden.push(k + ' ' + t); }
      if (R && (R.secs.some(s => /TOOLS/.test(s)) || /\u2014/.test(R.txt) || /\bTA\b/.test(R.txt))) clipForbidden.push(k + ' section/wording');
      await p.click(`.pw-body [data-mr-btn="${k}"]`);
    }
    ok(clips.length > 0 && opened === clips.length, `${L}: every More resources panel opens (${opened} of ${clips.length})`);
    ok(!clipBad.length, `${L}: every More resources link is well-formed and opens (${clipLinks} links; ${clipBad.slice(0, 3).join('; ')})`);
    // the agent's picks (lessons not in the Weekly Pacing, Tim round 2) keep their links, with no "check" tag, button or
    // explanation on the clip or in its pop-up (Tim, 6 Dec: "get rid of the check buttons/explanations on the paperclips")
    const CJ = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/intervention/clips.json'), 'utf8')).clips;
    const PK = JSON.parse(fs.readFileSync(path.join(ROOT, 'handoff/intervention-look/picked_clips.json'), 'utf8'));
    ok(Object.values(CJ).every(c => !c.pick), `${L}: clips.json has no "check" marks`);
    const pk = await p.evaluate(() => [...document.querySelectorAll('.pw-body [data-mr-btn]')].map(c => ({ k: c.dataset.mrBtn, mark: c.dataset.clipPick !== undefined || !!c.querySelector('.pwl-check') || /check/i.test(c.title + ' ' + c.getAttribute('aria-label') + ' ' + c.textContent) })));
    const pkBad = pk.filter(x => x.mark);
    ok(!pkBad.length, `${L}: no paperclip button has a "check" tag (${pkBad.slice(0, 3).map(x => x.k).join(', ')})`);
    const pk1 = pk.find(x => PK[x.k]);
    ok(pk1, `${L}: a picked lesson is on this strand`);
    if (pk1) { await p.click(`.pw-body [data-mr-btn="${pk1.k}"]`);
      const R = await p.evaluate(() => { const P = document.querySelector('.ll-mrp'); return P ? { mark: !!P.querySelector('[data-pick-check], .pwl-check, .pwl-pick, details'), txt: P.innerText, links: P.querySelectorAll('a').length } : null; });
      ok(R && !R.mark && !/Picked by agent|check these links|Why these links/i.test(R.txt) && R.links > 0, `${L}: a picked paperclip keeps its links, with no check tag or explanation (${pk1.k})`);
      await p.click(`.pw-body [data-mr-btn="${pk1.k}"]`); }
    ok((await p.evaluate(() => document.querySelectorAll('.pw-body .ll-ls [data-mr-btn]').length)) === built.length, `${L}: every lesson has More resources`);
    ok(!clipForbidden.length, `${L}: no presentation, student sheet, print, extra practice or Tools in the paperclips; no em dash, no "TA" (${clipForbidden.slice(0, 3).join('; ')})`);
    // no Parts button (Tim 16 Dec: the pathway rows are the grade level rows)
    ok(!(await p.evaluate(() => document.querySelectorAll('.pw-body [data-parts]').length)), `${L}: no Parts button on the rows`);
    // the Checklist chip of each grade, and More assessments
    // wave 2 (20 Dec): the papers are the shared three-part button (a.ab3-p) in place of the old a.as-b buttons
    const ck = await p.evaluate(() => { const strand = !!document.querySelector('[data-before] a.as-b, [data-before] a.ab3-p');
      return [...document.querySelectorAll('.pw-rung')].map(r => [!!r.querySelector('.pwl-card .k .as-ck'), strand || !!r.querySelector('.pwl-card .as-strip a.as-b, .ll-ue a.as-b, .pwl-card .as-strip a.ab3-p, .ll-ue a.ab3-p')]); });
    ok(ck.every(([has, any]) => has === any) && ck.some(([h]) => h), `${L}: a Checklist chip on every grade card that has an assessment (${ck.filter(x => x[0]).length} of ${ck.length})`);
    await p.click('.pwl-card .k .as-ck'); await p.waitForTimeout(100);
    ok(await p.evaluate(() => !!document.querySelector('.as-pop')), `${L}: the Checklist opens`);
    await p.keyboard.press('Escape');
    // a real click on Slides: a new tab on the lesson (the capturing listener is gone after a reload)
    await p.reload(); await p.waitForSelector('.pw-rung [data-mr-btn]', { state: 'attached' }); await p.click('[data-oc="1"]'); await p.waitForTimeout(200);
    const a = await p.$('.pw-body [data-open-lesson]'), want2 = await a.getAttribute('href');
    const [tab] = await Promise.all([ctx.waitForEvent('page'), a.click()]);
    await tab.waitForLoadState('domcontentloaded').catch(() => { });
    ok(new URL(tab.url()).pathname === new URL(want2, p.url()).pathname, `${L}: Slides opens the lesson in a new tab (${new URL(tab.url()).pathname})`);
    await tab.close();
    // Close all folds every grade; the fold bar opens one
    await p.click('[data-oc="0"]'); await p.waitForTimeout(100);
    ok(await p.evaluate(() => [...document.querySelectorAll('.pw-rung')].every(r => r.dataset.open === '0' && getComputedStyle(r.querySelector('.pw-body')).display === 'none' && getComputedStyle(r.querySelector('.pwl-fold')).display !== 'none')), `${L}: Close all folds the lessons, the fold bar shows`);
    await p.click('.pw-rung .pwl-fold'); await p.waitForTimeout(100);
    ok(await p.evaluate(() => document.querySelector('.pw-rung').dataset.open === '1'), `${L}: the fold bar opens its grade`);
    // wording and targets
    const txt = await p.evaluate(() => document.getElementById('pw').innerText);
    ok(!/\u2014/.test(txt) && !/\bTA\b|teaching assistant/i.test(txt) && !/\btests?\b|pre-test|post-test/i.test(txt), `${L}: wording: no em dash, no "TA", no "test"`);
    ok(await p.evaluate(() => [...document.querySelectorAll('.pw-ladder .ll-b, .pw-ladder .as-b, .pw-rh, .pwl-fold')].filter(e => e.offsetParent).every(e => e.getBoundingClientRect().height >= 44)), `${L}: buttons at least 44 px tall`);
    ok(!errs.length, `${L}: no page errors ${JSON.stringify(errs.slice(0, 3))}`);
    await ctx.close();
  }
  // the home app: the same ladder in the Intervention pathway
  {
    const L = 'home app';
    const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
    const p = await ctx.newPage(), errs = [];
    p.on('pageerror', e => errs.push(String(e)));
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await p.goto(B + 'index.html'); await p.waitForSelector('#maTop', { timeout: 30000 });
    await p.click('[data-nav=home]').catch(() => { }); await p.waitForTimeout(300);
    await p.click('[data-pathway=intervention]'); await p.waitForSelector('#maStrands [data-strand]');
    await p.click('#maStrands [data-strand=geometry]'); await p.waitForSelector('#maStrand .pw-rung [data-mr-btn]', { state: 'attached', timeout: 20000 });
    const h = await p.evaluate(() => ({ before: !!document.querySelector('#maStrand [data-before]'), cards: document.querySelectorAll('#maStrand .pwl-card').length, rows: document.querySelectorAll('#maStrand .pw-body .ll-ls').length, clips: document.querySelectorAll('#maStrand [data-mr-btn]').length }));
    ok(h.before && h.cards >= 4 && h.rows > 10 && h.clips > 0, `${L}: the strand's ladder in the grade level look ${JSON.stringify(h)}`);
    await p.click('#maStrand [data-pw-step=G1]');   // wave 2 (20 Dec): step 2 picks the grade whose screen shows
    await p.click('#maStrand .pw-rung[data-grade=G1] .pw-rh');
    await p.click('#maStrand .pw-rung[data-grade=G1] [data-mr-btn]'); await p.waitForTimeout(100);
    ok(await p.evaluate(() => !!document.querySelector('#maStrand .ll-mrp [data-clip-sec]')), `${L}: More resources opens its panel under the row`);
    ok(!errs.length, `${L}: no page errors ${JSON.stringify(errs.slice(0, 3))}`);
    await ctx.close();
  }
  // the WR4K (MathWorksheets4Kids) sheets: the same page previews as the grade level More resources panel (was the Weekly Pacing paperclip) (Tim: "the preview of the
  // WR4K pages should be maintained as they functioned in the paperclips on the pacing page"). One lesson, both paperclips:
  // the same lists, sheets, thumbnails, notes, tags, KEY links and "show all"; hovering a sheet opens the same big preview
  // (here Drive is off line, so the thumbnail says PDF and the preview gives the sign-in note, as the pacing does).
  {
    const L = 'WR4K preview', K = 'g4-compare-and-order-numbers-to-100000', GR = 'G4', TITLE = 'Compare and order numbers to 100,000', STRAND = 'counting-place-value';
    const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
    await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 404, body: '' }));
    const errs = [];
    // sizes in CSS px (the home app is zoomed to 90% on some screens)
    const ZK = 'const d = document.createElement("div"); d.style.cssText = "position:fixed;width:100px;height:0"; document.body.appendChild(d); const k = d.getBoundingClientRect().width / 100 || 1; d.remove();';
    const sheets = (P, sel) => P.evaluate(([s, zk]) => { const R = document.querySelector(s); if (!R) return null; const k = new Function(zk + ' return k;')();
      return [...R.querySelectorAll('.ws-list')].map(l => ({ k: l.dataset.wsList, head: l.querySelector('.ws-lh').textContent, color: getComputedStyle(l.querySelector('.ws-lh')).color,
        cards: [...l.querySelectorAll('.ws-card')].map(c => ({ id: c.dataset.wsSheet, txt: c.querySelector('.ws-tx').textContent, href: c.querySelector('.ws-a').href, key: (c.querySelector('.ws-key') || {}).href || '',
          th: c.querySelector('.ws-th').innerHTML.replace(/ loading="lazy"/, ''), shown: !!c.offsetParent, w: Math.round(c.querySelector('.ws-th').getBoundingClientRect().width / k) })),
        more: (l.querySelector('[data-ws-more]') || {}).textContent || '' })); }, [sel, ZK]);
    const preview = async (P, sel) => { await P.hover(sel); await P.waitForTimeout(400);
      return P.evaluate(zk => { const v = document.querySelector('.ws-big'); if (!v) return null; const r = v.getBoundingClientRect(), cs = getComputedStyle(v), k = new Function(zk + ' return k;')();
        return { id: v.dataset.wsPreview, txt: v.innerText.trim(), img: (v.querySelector('img') || {}).src || '', w: Math.round(r.width / k), fixed: cs.position === 'fixed', pe: cs.pointerEvents, z: cs.zIndex, inView: r.left >= 0 && r.right <= innerWidth }; }, ZK); };
    // the grade level Lessons tab (Tim 16 Dec: the Weekly Pacing tab is gone): the lesson row's More resources panel, its MW4K lists
    const pp = await ctx.newPage(); pp.on('pageerror', e => errs.push('lessons ' + e));
    await pp.addInitScript(g => { if (!sessionStorage.getItem('wrInit')) { localStorage.setItem('awsaj_grade_sub_' + g, JSON.stringify('pick')); localStorage.setItem('awsaj_route', JSON.stringify({ g })); sessionStorage.setItem('wrInit', '1'); sessionStorage.setItem('awsajSeen', '1'); /* not a new visit: home.js opens a new visit on Today */ } }, GR);
    await pp.goto(B + 'index.html'); await pp.waitForSelector('#maTop', { timeout: 30000 }); await pp.waitForSelector('.ll-tiles [data-unit]', { timeout: 30000 }); await pp.waitForTimeout(800);
    const findRow = t => pp.evaluate(t => { const r = [...document.querySelectorAll('.ll-ls')].find(x => (x.querySelector('.t b') || {}).textContent === t); if (!r) return false; r.querySelector('[data-more-res]').setAttribute('data-wr-test', '1'); return true; }, t);
    let found = await findRow(TITLE);
    for (const u of await pp.$$eval('.ll-tiles [data-unit]', L => L.map(x => x.dataset.unit))) { if (found) break; await pp.click(`.ll-tiles [data-unit="${u}"]`); await pp.waitForTimeout(700); found = await findRow(TITLE); }
    ok(found, `${L}: the Lessons tab has the row of "${TITLE}"`);
    let A = null, PA = null;
    const byK = x => x && x.sort((p1, p2) => 'cpr'.indexOf(p1.k) - 'cpr'.indexOf(p2.k));
    if (found) { await pp.click('[data-wr-test]'); await pp.waitForTimeout(800);
      A = byK(await sheets(pp, '.ll-mrp')); PA = A && A[0] && await preview(pp, `.ll-mrp .ws-card[data-ws-sheet="${A[0].cards[0].id}"]`);
      if (process.env.WR_SHOTS) await pp.screenshot({ path: process.env.WR_SHOTS + '/pacing.png' }); }
    // the Intervention pathway (its strand page): the same lesson's paperclip
    const ip = await ctx.newPage(); ip.on('pageerror', e => errs.push('intervention ' + e));
    await ip.goto(B + 'lessons/intervention/' + STRAND + '/'); await ip.waitForSelector('.pw-rung [data-mr-btn]', { state: 'attached', timeout: 20000 });
    await ip.click('[data-view=full]'); await ip.click('[data-oc="1"]'); await ip.waitForTimeout(200);
    await ip.click(`.pw-body [data-mr-btn="${K}"]`); await ip.waitForTimeout(600);
    const I = byK(await sheets(ip, '.ll-mrp')), PI = I && I[0] && await preview(ip, `.ll-mrp .ws-card[data-ws-sheet="${I[0].cards[0].id}"]`);
    if (process.env.WR_SHOTS) await ip.screenshot({ path: process.env.WR_SHOTS + '/intervention.png' });
    const n = x => (x || []).reduce((a, l) => a + l.cards.length, 0);
    ok(A && I && n(I) > 4 && n(I) === n(A), `${L}: the intervention paperclip lists the same sheets (${n(I)} and ${n(A)} on the pacing)`);
    ok(A && I && JSON.stringify(I) === JSON.stringify(A), `${L}: the same lists, thumbnails, notes, tags, KEY links and "show all" as the pacing paperclip`);
    ok(I && I.some(l => l.cards.some(c => !c.shown)) && I.every(l => l.cards.every(c => c.w === 46 || !c.shown)), `${L}: page thumbnails, and the first few of each list with "show all"`);
    ok(PI && PA && PI.id === I[0].cards[0].id && PI.fixed && PI.pe === 'none' && PI.inView && PI.w === PA.w && PI.txt === PA.txt && PI.img === PA.img && PI.z === PA.z,
      `${L}: hovering a sheet opens the same page preview as on the pacing ${JSON.stringify([PI, PA])}`);
    ok(PI && /Sign in to the school Google account/.test(PI.txt), `${L}: the preview gives the sign-in note when Drive will not show the page`);
    // "show all" opens the rest of a list, as on the pacing
    const more = await ip.$('.ll-mrp [data-ws-more]');
    if (more) { await more.click(); await ip.waitForTimeout(100); }
    ok(more && await ip.evaluate(() => { const l = document.querySelector('.ll-mrp [data-ws-more]').closest('.ws-list'); return [...l.querySelectorAll('.ws-card')].every(c => c.offsetParent) && /show fewer/.test(l.querySelector('[data-ws-more]').textContent); }), `${L}: "show all" opens the whole list`);
    // the preview goes when the paperclip closes
    await ip.hover(`.ll-mrp .ws-card[data-ws-sheet="${I[0].cards[0].id}"]`); await ip.waitForTimeout(200); await ip.click(`.pw-body [data-mr-btn="${K}"]`); await ip.waitForTimeout(100);
    ok(await ip.evaluate(() => !document.querySelector('.ws-big') && !document.querySelector('.ll-mrp')), `${L}: closing More resources takes the preview away`);
    ok(!errs.length, `${L}: no page errors ${JSON.stringify(errs.slice(0, 3))}`);
    await ctx.close();
  }
  await b.close();
  console.log(`intervention_look_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
