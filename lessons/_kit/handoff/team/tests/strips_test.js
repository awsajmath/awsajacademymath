// The interactive at-a-glance strips (Tim, 5 Dec, night; handoff/SPED_ELL_DECISIONS.md "Interactive at-a-glance strips and
// buttons on the problem"; job M6, handoff/m6-strips/STATUS.md).
// Grade level (index.html, MaGradeLessons): 3 domains x 3 pacings (Standard, Priority, Essential). In each:
//  - every lesson square, unit bar, dashed "other lesson" box and assessment marker is a button, >= 44 px tall, with no title
//    (no hover tooltip); hovering opens nothing; a tap opens one pop-up (one at a time), Escape and a tap outside close it
//  - a lesson square: the lesson's title, its week and dates, Teach and Parts, the row's Sheet / Slides / Print / Group / HW
//    (the same hrefs as the lesson's row in the list), Previous / Next lesson; Parts opens the home Parts dialog
//  - a unit bar: the unit's lessons (as many as the unit's rows in the list) and its assessments
//  - the assessments on the strip: Strand and Pre where a unit starts, Post where it ends, CCSS at the end of the domain;
//    each pop-up has the assessment's open / Slides / Key links, Print, and the Google Form (link, or "coming")
//  - every link and Print in every pop-up resolves (a local file on disk that the server answers 200; outside links are
//    well-formed https URLs); marker text contrast >= 4.5
// Intervention pathway (lessons/intervention/pathway.js): 3 strand pages, Critical path and Full chain: every grade rung, its
// first and last lesson squares, its Pre and Post, and the strand assessment open their pop-ups, with links that resolve;
// the lesson pop-up holds the ladder's own lesson row; Next steps through the chain; the paperclip opens from the pop-up.
// In the home app: the same strip on the Intervention pathway; a square's Parts opens the home Parts dialog.
// Sizes are CSS px (the site zooms the whole page for its text size, A- / A+).
// Wording in the strips and pop-ups: "assessment" (never "test"), no em dash.
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/strips_test.js PORT
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '../../../../..');
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841), B = `http://127.0.0.1:${PORT}/`;
const DOMAINS = [['G1', 0], ['G3', 1], ['G5', 2]];        // grade, which domain block (index among the domain buttons)
const PACES = ['Standard', 'Priority', 'Essential'];
const STRANDS = ['geometry', 'measurement', 'statistics-data'];
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };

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
    const hp = /^#parts=(.+)$/.exec(u.hash); if (hp && !fs.existsSync(path.join(ROOT, decodeURIComponent(hp[1]), 'index.html'))) bad = 'no parts lesson ' + hp[1];
    if (!bad) { const st = await head(u.origin + u.pathname); if (st !== 200) bad = 'HTTP ' + st + ' ' + u.pathname; }
  } else if (u.protocol !== 'https:' || !/^[a-z0-9.-]+\.[a-z]{2,}$/i.test(u.hostname) || /\s/.test(href)) bad = 'not a well-formed https link';
  seen.set(href, bad); return bad;
}
// the pop-up on screen: its text, links (absolute), Print files, Google Form pills, buttons
const POP = sel => { const ps = [...document.querySelectorAll(sel)].filter(e => e.isConnected && e.getClientRects().length);
  const q = ps[0]; if (!q) return { n: 0 };
  return { n: ps.length, text: q.innerText, title: (q.querySelector('.pwl-ph b') || {}).textContent || '', kicker: (q.querySelector('.pwl-ph small') || {}).textContent || '',
    links: [...q.querySelectorAll('a[href]')].map(a => a.href), prints: [...q.querySelectorAll('[data-print-pdf]')].map(b => new URL(b.dataset.printPdf, location.href).href),
    forms: q.querySelectorAll('[data-form], [data-form-coming]').length, steps: q.querySelectorAll('.as-step').length,
    teach: !!q.querySelector('[data-act=teach]'), parts: !!q.querySelector('[data-parts]'), nav: q.querySelectorAll('.gl-nav button').length,
    rowHrefs: [...q.querySelectorAll('[data-glance-row] a.ll-b')].map(a => a.getAttribute('href')), items: q.querySelectorAll('.gl-ls li').length,
    small: [...q.querySelectorAll('a, button')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.height / (parseFloat(getComputedStyle(document.documentElement).zoom) || 1) < 43.5; }).map(e => e.textContent.trim().slice(0, 20)) }; };
async function checkLinks(L, P) {
  const bad = [];
  for (const h of [...P.links, ...P.prints]) { const b = await linkOk(h); if (b) bad.push(h.replace(B, '') + ': ' + b); }
  ok(!bad.length, `${L}: every link in the pop-up resolves (${bad.slice(0, 3).join('; ')})`);
  ok(!/\btests?\b/i.test(P.text) && !/—/.test(P.text), `${L}: wording ("assessment", no em dash)`);
}
const CONTRAST = sel => {
  const rgb = s => (s.match(/[\d.]+/g) || []).slice(0, 3).map(Number), lum = a => { const [r, g, b] = a.map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const cr = (f, bg) => { const a = lum(rgb(f)), d = lum(rgb(bg)); return (Math.max(a, d) + 0.05) / (Math.min(a, d) + 0.05); };
  return [...document.querySelectorAll(sel)].map(e => [e.textContent.trim(), +cr(getComputedStyle(e).color, getComputedStyle(e).backgroundColor).toFixed(2)]).filter(x => x[1] < 4.5);
};

async function gradeLevel(b) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
  await ctx.addInitScript(() => { try { if (!sessionStorage.getItem('stInit')) { localStorage.clear(); sessionStorage.setItem('stInit', '1'); } } catch (e) { } window.print = () => { window.__printed = (window.__printed || 0) + 1; }; });
  const p = await ctx.newPage(), errs = [];
  p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errs.push(m.text()); });
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await p.goto(B + 'index.html'); await p.waitForSelector('#maTop', { timeout: 30000 });
  await p.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; });
  const tapEl = async sel => { await p.evaluate(s => { const e = document.querySelector(s); e.scrollIntoView({ block: 'center' }); }, sel); await p.click(sel); await p.waitForTimeout(120); };
  const pop = () => p.evaluate(POP, '[data-glance-popup]');
  for (const [g, di] of DOMAINS) {
    await p.click('[data-nav=home]').catch(() => { }); await p.waitForTimeout(150);
    await p.click(`#maTiles [data-tile=${g}]`); await p.waitForSelector('#maUnits [data-unit]');
    const blk = (await p.evaluate(() => [...document.querySelectorAll('#maUnits [data-unit]')].map(e => e.dataset.unit)))[di];
    await p.click(`#maUnits [data-unit="${blk}"]`);
    await p.waitForFunction(() => !/Loading the lessons/.test(document.querySelector('#maLessonList').textContent), null, { timeout: 15000 });
    for (const pace of PACES) {
      await p.click(`#maLessonList [data-pace-btn="${pace}"]`); await p.waitForTimeout(150);
      const L = `${g} D${blk} ${pace}`;
      const S = await p.evaluate(() => { const m = document.querySelector('.ll-map'); if (!m) return null;
        const bt = [...m.querySelectorAll('.ll-grid button')];
        return { n: m.querySelectorAll('.ll-tick').length, rows: [...document.querySelectorAll('#maLessonList [data-lesson-row]')].map(r => ({ title: r.querySelector('.t b').textContent, unit: r.dataset.lessonUnit || '', hrefs: [...r.querySelectorAll('a.ll-b')].map(a => a.getAttribute('href')) })),
          units: [...m.querySelectorAll('[data-glance-unit]')].map(e => e.dataset.glanceUnit), others: [...m.querySelectorAll('[data-glance-other]')].map(e => e.dataset.glanceOther),
          marks: [...m.querySelectorAll('[data-glance-assess]')].map(e => e.dataset.glanceAssess), cards: [...document.querySelectorAll('#maLessonList [data-unit-card][data-unit-start="1"]')].map(e => e.dataset.unitCard),
          stops: [...document.querySelectorAll('#maLessonList [data-unit-stop]')].map(e => e.dataset.unitStop), ccss: !!document.querySelector('#maLessonList [data-block-stop] a.as-b'),
          all: bt.length, notBtn: bt.filter(e => e.tagName !== 'BUTTON').length, titled: bt.filter(e => e.title).length, small: bt.filter(e => e.getBoundingClientRect().height / (parseFloat(getComputedStyle(document.documentElement).zoom) || 1) < 43.5).length }; });
      if (!S) { ok(false, `${L}: no at-a-glance strip`); continue; }
      ok(S.n === S.rows.length && S.n > 0, `${L}: one square per lesson (${S.n} squares, ${S.rows.length} rows)`);
      ok(!S.titled, `${L}: no hover tooltips on the strip (${S.titled} with a title)`);
      ok(!S.small, `${L}: strip targets >= 44 px tall (${S.small} smaller)`);
      // the assessments in place: a Pre (and Strand) for each unit that starts here, a Post for each that ends here, CCSS
      const pre = S.marks.filter(x => x.startsWith('pre:')).map(x => x.slice(4)), post = S.marks.filter(x => x.startsWith('post:')).map(x => x.slice(5));
      ok(S.cards.every(u => pre.includes(u)) && pre.length === S.cards.length, `${L}: a Pre marker for each unit that starts here (${pre.join(',')} / ${S.cards.join(',')})`);
      ok(S.stops.every(u => post.includes(u)) && post.length === S.stops.length, `${L}: a Post marker for each unit that ends here (${post.join(',')} / ${S.stops.join(',')})`);
      ok(S.ccss === S.marks.some(x => x.startsWith('ccss:')), `${L}: a CCSS marker when the domain has its CCSS assessment`);
      const lo = await p.evaluate(CONTRAST, '.ll-map .ll-am, .ll-map .ll-bar');
      ok(!lo.length, `${L}: marker and bar text contrast >= 4.5 (${JSON.stringify(lo.slice(0, 2))})`);
      // hover opens nothing
      await p.hover('.ll-map .ll-tick'); await p.waitForTimeout(150);
      ok((await pop()).n === 0, `${L}: hovering a square opens nothing`);
      // a lesson square (the middle one): its pop-up, the same buttons as its row
      const j = Math.floor(S.n / 2), R = S.rows[j];
      await tapEl(`.ll-map [data-glance-lesson="${j}"]`);
      let P = await pop();
      ok(P.n === 1 && P.title === R.title, `${L}: lesson square opens its lesson (${P.title} / ${R.title})`);
      ok(/W\d\d/.test(P.text) && P.teach && P.parts && P.nav === 2, `${L}: lesson pop-up has its week, Teach, Parts, Previous / Next`);
      ok(JSON.stringify(P.rowHrefs) === JSON.stringify(R.hrefs), `${L}: lesson pop-up buttons are the row's (${P.rowHrefs.length} / ${R.hrefs.length})`);
      ok(!P.small.length, `${L}: pop-up targets >= 44 px (${P.small.slice(0, 3).join(', ')})`);
      await checkLinks(L + ' lesson', P);
      if (j < S.n - 1) { await p.click('[data-glance-popup] [data-glance-step="1"]'); await p.waitForTimeout(120); P = await pop(); ok(P.n === 1 && P.title === S.rows[j + 1].title, `${L}: Next lesson shows lesson ${j + 2}`); }
      await p.keyboard.press('Escape'); await p.waitForTimeout(80);
      ok((await pop()).n === 0, `${L}: Escape closes the pop-up`);
      // Parts from the pop-up opens the home Parts dialog (first pacing of each domain)
      if (pace === 'Standard' && P.parts) {
        await tapEl(`.ll-map [data-glance-lesson="${j}"]`); await p.click('[data-glance-popup] [data-parts]');
        const dlg = await p.waitForSelector('#maParts [data-part-row]', { timeout: 8000 }).then(() => true).catch(() => false);
        ok(dlg, `${L}: Parts in the pop-up opens the Parts dialog`);
        ok((await pop()).n === 0, `${L}: the pop-up closes when Parts opens`);
        await p.click('#maParts [data-close]').catch(() => { }); await p.waitForTimeout(150);
      }
      // an other lesson box
      if (S.others.length) { const o = S.others[0];
        await tapEl(`.ll-map [data-glance-other="${o}"]`); P = await pop();
        ok(P.n === 1 && /Other lesson/.test(P.kicker) && P.title === S.rows[+o].title, `${L}: other lesson box opens its lesson (${P.kicker})`);
        await checkLinks(L + ' other', P); }
      // each unit bar
      for (const u of S.units) {
        await tapEl(`.ll-map [data-glance-unit="${u}"]`); P = await pop();
        const nu = S.rows.filter(r => r.unit === u).length;
        ok(P.n === 1 && /^Unit: /.test(P.title) && P.items === nu, `${L}: unit ${u} pop-up lists its ${nu} lessons (${P.items})`);
        ok(P.steps >= (S.cards.includes(u) ? 2 : 0) + (S.stops.includes(u) ? 1 : 0), `${L}: unit ${u} pop-up has its assessments (${P.steps})`);
        await checkLinks(L + ' unit ' + u, P);
      }
      // one at a time: a second tap on another square replaces the pop-up
      await tapEl(`.ll-map [data-glance-lesson="0"]`); await tapEl(`.ll-map [data-glance-lesson="${S.n - 1}"]`);
      P = await pop(); ok(P.n === 1 && P.title === S.rows[S.n - 1].title, `${L}: one pop-up at a time`);
      // a tap outside closes it
      await p.mouse.click(5, 300); await p.waitForTimeout(100); ok((await pop()).n === 0, `${L}: a tap outside closes the pop-up`);
      // every assessment marker
      for (const m of S.marks) {
        await tapEl(`.ll-map [data-glance-assess="${m}"]`); P = await pop();
        const kind = m.split(':')[0];
        ok(P.n === 1 && P.steps === 1, `${L}: ${m} opens its assessment`);
        if (kind !== 'ccss') ok(P.forms >= 1 || /coming/.test(P.text), `${L}: ${m} pop-up has the Google Form (or coming)`);
        if (kind === 'pre' || kind === 'post') ok(P.prints.length >= 1 || /coming/.test(P.text), `${L}: ${m} pop-up has Print`);
        await checkLinks(L + ' ' + m, P);
      }
      await p.keyboard.press('Escape');
      // Print prints the paper (a hidden frame) and leaves the page where it is
      if (pace === 'Standard') { const pm = S.marks.find(x => x.startsWith('pre:'));
        if (pm) { await tapEl(`.ll-map [data-glance-assess="${pm}"]`); const pr = await p.$('[data-glance-popup] [data-print-pdf]');
          if (pr) { const u0 = p.url(); await pr.click(); await p.waitForTimeout(400);
            ok(p.url() === u0 && await p.evaluate(() => !!document.querySelector('iframe[src$=".pdf"]')), `${L}: Print loads the paper in a hidden frame`); }
          await p.keyboard.press('Escape'); } }
    }
  }
  ok(!errs.length, `grade level: no page errors (${errs.slice(0, 2).join(' | ').slice(0, 300)})`);
  await ctx.close();
}

async function intervention(b) {
  for (const S of STRANDS) {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
    await ctx.addInitScript(() => { try { if (!sessionStorage.getItem('stInit')) { localStorage.clear(); sessionStorage.setItem('stInit', '1'); } } catch (e) { } });
    await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    const p = await ctx.newPage(), errs = [];
    p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errs.push(m.text()); });
    await p.goto(B + `lessons/intervention/${S}/`); await p.waitForSelector('[data-pw-glance]', { timeout: 20000 }); await p.waitForSelector('.pw-rung [data-clip]', { state: 'attached', timeout: 20000 });
    await p.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; });
    const pop = () => p.evaluate(POP, '.gl-pop');
    // (a tap on the square whose pop-up is open closes it, so start each tap with none open)
    const tapEl = async sel => { if (await p.$('.gl-pop')) { await p.keyboard.press('Escape'); await p.waitForTimeout(60); } await p.evaluate(s => { const e = document.querySelector(s); e.scrollIntoView({ block: 'center' }); }, sel); await p.click(sel); await p.waitForTimeout(120); };
    for (const view of ['crit', 'full']) {
      await p.click(`.pw-views [data-view=${view}]`); await p.waitForTimeout(100);
      const L = `${S} ${view}`, sel = `.pwg-${view}`;
      const G = await p.evaluate(sel => { const m = document.querySelector(sel); const vis = e => !!e.getClientRects().length;
        const other = document.querySelector(sel === '.pwg-crit' ? '.pwg-full' : '.pwg-crit');
        const bt = [...m.querySelectorAll('button')];
        return { shown: vis(m), otherHidden: !vis(other), rungs: [...m.querySelectorAll('[data-glance-rung]')].map(e => e.dataset.glanceRung),
          sq: [...m.querySelectorAll('[data-glance-row]')].map(r => [...r.querySelectorAll('[data-glance-lesson]')].map(e => [e.dataset.glanceLesson, e.dataset.glanceStep])),
          titled: bt.filter(e => e.title).length, small: bt.filter(e => e.getBoundingClientRect().height / (parseFloat(getComputedStyle(document.documentElement).zoom) || 1) < 43.5).length,
          ladder: [...document.querySelectorAll('.pw-rung')].map(r => [...r.querySelectorAll('.pw-step')].filter(x => sel === '.pwg-full' || x.classList.contains('crit')).reduce((a, x) => a + x.querySelectorAll('.ll-ls').length, 0)) }; }, sel);
      ok(G.shown && G.otherHidden, `${L}: the strip follows the Critical path / Full chain switch`);
      ok(JSON.stringify(G.sq.map(x => x.length)) === JSON.stringify(G.ladder), `${L}: one square per lesson row of the ladder (${G.sq.map(x => x.length)} / ${G.ladder})`);
      ok(!G.titled && !G.small, `${L}: no hover tooltips, targets >= 44 px (${G.titled} titled, ${G.small} small)`);
      // the strand assessment
      await tapEl(`${sel} [data-glance-assess="strand"]`); let P = await pop();
      ok(P.n === 1 && P.steps === 1 && /Form A/.test(P.text) && P.prints.length >= 1 && P.forms >= 1, `${L}: strand assessment pop-up (open, Print, Google Form)`);
      await checkLinks(L + ' strand', P);
      for (let i = 0; i < G.rungs.length; i++) {
        const r = G.rungs[i];
        await tapEl(`${sel} [data-glance-rung="${r}"]`); P = await pop();
        ok(P.n === 1 && P.items === Math.max(1, G.sq[i].length) && P.steps === 2, `${L} ${r}: rung pop-up lists its ${G.sq[i].length} lessons and both assessments (${P.items}, ${P.steps})`);
        await checkLinks(`${L} ${r} rung`, P);
        for (const k of ['pre', 'post']) { await tapEl(`${sel} [data-glance-assess="${k}:${r}"]`); P = await pop();
          ok(P.n === 1 && P.steps === 1 && (P.forms >= 1 || /coming/.test(P.text)), `${L} ${r}: ${k} pop-up (open, Print, Google Form or coming)`);
          await checkLinks(`${L} ${r} ${k}`, P); }
        const ls = G.sq[i];
        for (const n of [...new Set([0, ls.length - 1])].filter(n => n >= 0 && ls.length)) {
          const [id, st] = ls[n];
          await tapEl(`${sel} [data-glance-row="${r}"] [data-glance-n="${n}"]`); P = await pop();
          ok(P.n === 1 && new RegExp('lesson ' + (n + 1) + ' of ' + ls.length).test(P.kicker), `${L} ${r}: lesson ${n + 1} pop-up (${P.kicker})`);
          const row = await p.evaluate(([id]) => { const q = document.querySelector('.gl-pop .ll-ls'); return q ? { id: q.dataset.lessonRow, slides: !!q.querySelector('[data-open-lesson]') || !!q.querySelector('.ll-none') } : null; }, [id]);
          ok(row && row.id === id && row.slides, `${L} ${r}: the lesson pop-up holds its ladder row (${row && row.id} / ${id})`);
          await checkLinks(`${L} ${r} lesson ${n + 1}`, P);
          if (n === 0 && ls.length > 1) { await p.click('.gl-pop .gl-nav button:last-child'); await p.waitForTimeout(100); P = await pop();
            ok(P.n === 1 && / lesson 2 of /.test(P.kicker), `${L} ${r}: Next lesson steps along the chain`); }
        }
      }
      await p.keyboard.press('Escape'); await p.waitForTimeout(60); ok((await pop()).n === 0, `${L}: Escape closes the pop-up`);
    }
    // the paperclip from a lesson pop-up (one pop-up at a time: the paperclip replaces it)
    await tapEl('.pwg-full [data-glance-lesson]');
    const clip = await p.$('.gl-pop [data-clip]');
    if (clip) { await clip.click(); await p.waitForTimeout(150);
      const c = await p.evaluate(() => ({ pops: document.querySelectorAll('.pwl-pop').length, clip: !!document.querySelector('.pwl-pop [data-clip-sec]') }));
      ok(c.pops === 1 && c.clip, `${S}: the paperclip opens from the lesson pop-up, alone (${JSON.stringify(c)})`); }
    await p.mouse.click(5, 400); await p.waitForTimeout(80); ok(!(await p.$('.pwl-pop')), `${S}: a tap outside closes it`);
    ok(!errs.length, `${S}: no page errors (${errs.slice(0, 2).join(' | ').slice(0, 300)})`);
    await ctx.close();
  }
  // the home app: the same strip; Parts in a lesson pop-up opens the home Parts dialog
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
  const p = await ctx.newPage(), errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await p.goto(B + 'index.html'); await p.waitForSelector('#maTop', { timeout: 30000 });
  await p.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; });
  await p.click('[data-pathway=intervention]'); await p.waitForSelector('#maStrands [data-strand]');
  await p.click('#maStrands [data-strand=geometry]'); await p.waitForSelector('#maStrand [data-pw-glance]', { timeout: 20000 }); await p.waitForTimeout(500);
  await p.evaluate(() => document.querySelector('#maStrand .pwg-crit [data-glance-lesson]').scrollIntoView({ block: 'center' }));
  await p.click('#maStrand .pwg-crit [data-glance-lesson]'); await p.waitForTimeout(150);
  const P = await p.evaluate(POP, '.gl-pop');
  ok(P.n === 1 && P.parts, 'home app: a square opens its lesson pop-up with Parts');
  const r = await p.evaluate(() => { const q = document.querySelector('.gl-pop'), b = document.querySelector('#maStrand .pwg-crit [data-glance-lesson]').getBoundingClientRect(), t = q.getBoundingClientRect(); return { dy: Math.round(t.top - b.bottom), dx: Math.round(t.left - b.left) }; });
  ok(Math.abs(r.dy - 6) <= 2 || r.dy < 0, `home app: the pop-up sits by its square (zoomed page) ${JSON.stringify(r)}`);
  await p.click('.gl-pop [data-parts]'); const dlg = await p.waitForSelector('#maParts [data-part-row]', { timeout: 8000 }).then(() => true).catch(() => false);
  ok(dlg && !(await p.$('.gl-pop')), 'home app: Parts opens the home Parts dialog, the pop-up closes');
  ok(!errs.length, `home app: no page errors (${errs.join(' | ').slice(0, 300)})`);
  await ctx.close();
}

(async () => {
  const b = await chromium.launch();
  try { await gradeLevel(b); await intervention(b); }
  catch (e) { ok(false, 'crashed: ' + (e.stack || e)); }
  await b.close();
  console.log(`\nstrips_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
