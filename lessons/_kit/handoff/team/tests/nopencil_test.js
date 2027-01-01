// ✋ No-pencil way (handoff/team/NOPENCIL.md) in the player, A+ and classic, at 1366x768 and 1920x1080.
//   python3 -m http.server PORT   (from the repo root), then
//   node lessons/_kit/handoff/team/tests/nopencil_test.js PORT [--shots DIR] [pk-slug ...]
// Default lessons: every PK lesson with a cards.pdf (at least 10). Per lesson and setting: every problem with a No-pencil
// way has its "✋ No-pencil way" strip in the guide (before the support card when there is one); the ✋ button opens the
// tap-to-answer board; the right tile / zone / drag shows ✓ and a wrong one does not; build opens its tool pre-loaded;
// say and adult-checked points show the frame and the adult ✓; cards.pdf exists and holds every card the lesson needs;
// no console errors. --shots DIR writes the screenshots (guide strip, the board in 4 modes, a cards page).
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const ROOT = path.resolve(__dirname, '../../../../..');
const argv = process.argv.slice(2), si = argv.indexOf('--shots'), SHOTS = si >= 0 ? argv.splice(si, 2)[1] : null;
const PORT = argv.shift();
if (!/^\d+$/.test(PORT || '')) { console.error('usage: nopencil_test.js PORT [--shots DIR] [slug ...]'); process.exit(2); }
const BASE = `http://localhost:${PORT}/lessons/`;
const ALL = fs.readdirSync(path.join(ROOT, 'lessons')).filter(s => s.startsWith('pk-') && fs.existsSync(path.join(ROOT, 'lessons', s, 'cards.pdf'))).sort();
const LESSONS = argv.length ? argv : ALL;
let pass = 0, fail = 0; const fails = [];
const ok = (c, msg) => { if (c) pass++; else { fail++; fails.push(msg); console.log('  FAIL ' + msg); } };
if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });
const shot = async (pg, name) => { if (SHOTS) await pg.screenshot({ path: path.join(SHOTS, name + '.png') }); };
const shotsDone = new Set();

// the cards a lesson needs (same rule as nopencil_cards.needs) and what its cards.pdf says
function cardWords(NP) {
  const w = new Set();
  const all = [];
  Object.values(NP).forEach(e => { all.push(e); (e.steps || []).forEach(t => all.push(t)); });
  all.forEach(e => {
    if (e.card === 'number' || e.card === 'fingers') (e.choices || []).forEach(c => w.add(typeof c === 'number' && c > 20 ? String(c) + '/9' : String(c)));  // above 20: its own card (PK, K) or digit cards 0-9 (G1, G2)
    if (e.card === 'yesno') { w.add('yes'); w.add('no'); }
    if (e.card === 'samediff') { w.add('same'); w.add('different'); }
    if (e.card === 'morefewer') { w.add('more'); w.add('fewer'); }
    if (e.card === 'word' || e.card === 'picture') (e.choices || []).forEach(c => w.add(String(c)));
  });
  return [...w];
}
function pdfText(file) {
  return execFileSync('python3', ['-c', 'import sys,pypdf;r=pypdf.PdfReader(sys.argv[1]);print(len(r.pages));print("\\n".join(p.extract_text() for p in r.pages))', file]).toString();
}

(async () => {
  if (LESSONS.length < 10) console.log(`  note: only ${LESSONS.length} lessons with cards.pdf`);
  // cards.pdf: once per lesson
  for (const slug of LESSONS) {
    const f = path.join(ROOT, 'lessons', slug, 'cards.pdf');
    ok(fs.existsSync(f) && fs.statSync(f).size > 2000, `${slug}: cards.pdf exists`);
  }
  const b = await chromium.launch();
  for (const [w, h] of [[1366, 768], [1920, 1080]]) for (const layout of ['aplus', 'classic']) {
    const vp = `${w}x${h} ${layout}`;
    console.log(`== ${vp}`);
    for (const slug of LESSONS) {
      const ctx = await b.newContext({ viewport: { width: w, height: h } }), pg = await ctx.newPage();
      const errs = [];
      pg.on('pageerror', e => errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/favicon|ERR_|Failed to load resource|tracker|feedback/i.test(m.text())) errs.push(m.text()); });
      await pg.goto(`${BASE}${slug}/index.html?layout=${layout}&bar=${layout === 'aplus' ? 'simple' : 'full'}`, { waitUntil: 'load' });
      await pg.waitForFunction(() => window.AwsajNopencil && window.AwsajNav && window.AwsajNav.toc && (!document.documentElement.classList.contains('aplus') || (window.AwsajAplus && window.AwsajAplus.ready !== false)), null, { timeout: 15000 }).catch(() => { });
      await pg.waitForTimeout(600);
      const NP = (await pg.evaluate(() => window.AwsajNopencil && window.AwsajNopencil.NP)) || {};
      const keys = Object.keys(NP);
      ok(keys.length >= 10, `${vp} ${slug}: ${keys.length} problems have a No-pencil way`);
      if (w === 1366) {          // cards.pdf holds every needed card (checked once per lesson)
        if (layout === 'aplus') {
          // the lesson's own cards.pdf holds every card it needs, with no reference to the master set (Tim, 4 Dec)
          const t = pdfText(path.join(ROOT, 'lessons', slug, 'cards.pdf')).toLowerCase();
          ok(!/master set|master\.html/.test(t), `${slug}: cards.pdf does not point to the master set`);
          const miss = cardWords(NP).filter(x => !x.split('/').some(y => new RegExp('(^|\\s)' + y.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(\\s|$)').test(t)));
          ok(!miss.length, `${slug}: cards.pdf has every needed card (missing: ${miss.join(', ')})`);
        }
      }
      // guide strips: every problem, on its own slide, with the guide open
      await pg.evaluate(() => { const P = window.AwsajPlayer; if (!document.documentElement.classList.contains('aplus')) P.guide(true); });
      const noStrip = [], badPlace = [];
      for (const k of keys) {
        const r = await pg.evaluate(async k => {
          const N = window.AwsajPlayer.nav; let it = null;
          window.AwsajNav.toc.forEach(pt => pt.items.forEach(x => { if (!it && x.key === k) it = x; }));
          if (!it) return { none: 'no toc item' };
          N.go(it.slide, it.pick != null ? it.pick : -1);
          if (window.AwsajPlayer.guideOpen && !window.AwsajPlayer.guideOpen()) window.AwsajPlayer.guide(true);
          for (let i = 0; i < 25; i++) { await new Promise(r => setTimeout(r, 120)); if (document.querySelector(`.np-strip[data-key="${k}"]`)) break; }      // the Guide fills in after the slide
          const s = [...document.querySelectorAll(`.np-strip[data-key="${k}"]`)].find(x => x.offsetParent !== null) || document.querySelector(`.np-strip[data-key="${k}"]`);
          if (!s) return { none: 'no strip' };
          const sup = s.parentElement && [...s.parentElement.children].find(c => c.matches('details.gsupport'));
          return { ok: true, before: !sup || !!(s.compareDocumentPosition(sup) & Node.DOCUMENT_POSITION_FOLLOWING), hasCw: /Correct when/.test(s.textContent), hasBoard: !!s.querySelector('.np-board') };
        }, k);
        if (!r.ok) noStrip.push(`${k} (${r.none})`); else if (!r.before || !r.hasCw || !r.hasBoard) badPlace.push(k);
      }
      ok(!noStrip.length, `${vp} ${slug}: every problem has a guide strip (missing: ${noStrip.join(', ')})`);
      ok(!badPlace.length, `${vp} ${slug}: strips sit before the support card with Correct when + On the board (${badPlace.join(', ')})`);
      if (!shotsDone.has('strip') && layout === 'aplus' && w === 1366) {
        const k = keys.find(k => k.startsWith('wedo')) || keys[0];
        await pg.evaluate(k => { let it = null; window.AwsajNav.toc.forEach(pt => pt.items.forEach(x => { if (!it && x.key === k) it = x; })); window.AwsajPlayer.nav.go(it.slide, it.pick != null ? it.pick : -1); }, k);
        await pg.waitForTimeout(300);
        await pg.evaluate(k => { const s = document.querySelector(`.np-strip[data-key="${k}"]`); if (s) s.scrollIntoView({ block: 'center' }); }, k);
        await pg.waitForTimeout(200); await shot(pg, 'guide_strip_aplus'); shotsDone.add('strip');
      }
      // the board: ✋ on each problem's slide
      const res = { right: 0, wrong: 0, build: 0, adult: 0, drag: 0 }, bad = [];
      for (const k of keys) {
        const e = NP[k];
        await pg.evaluate(k => { window.AwsajNopencil.close(); document.querySelectorAll('.panel').forEach(p => p.remove()); const b = document.getElementById('npBanner'); if (b) b.remove();
          let it = null; window.AwsajNav.toc.forEach(pt => pt.items.forEach(x => { if (!it && x.key === k) it = x; })); window.AwsajPlayer.nav.go(it.slide, it.pick != null ? it.pick : -1); }, k);
        await pg.waitForTimeout(80);
        // the one bar (A+): ✋ No writing access is in the More menu; the classic layout has its own button
        const btn = layout === 'aplus' ? '#sbMore [data-mi="np"] .sb-mb' : '#npBtn';
        if (layout === 'aplus' && await pg.evaluate(() => { const m = document.querySelector('#sbMore'); return !m || m.hidden; })) await pg.click('#sbMoreBtn');
        const vis = await pg.evaluate(s => { const b = document.querySelector(s); return !!b && !b.hidden && !b.disabled && b.getClientRects().length > 0; }, btn);
        if (!vis) { bad.push(`${k}: no visible ✋`); continue; }
        await pg.click(btn);
        await pg.waitForTimeout(60);
        if (e.mode === 'build') {
          const r = await pg.evaluate(cfg => { const p = document.querySelector(`.panel[data-tool="${cfg.k}"]`); const t = p && p._tool && (p._tool.cfg || p._tool);
            const same = t && Object.keys(cfg).every(x => JSON.stringify(cfg[x]) === JSON.stringify(t[x]));
            return { panel: !!p, same: !!same, banner: !!document.getElementById('npBanner') }; }, e.tool);
          if (r.panel && r.same && r.banner) res.build++; else bad.push(`${k}: build tool ${e.tool && e.tool.k} panel ${r.panel} preloaded ${r.same} banner ${r.banner}`);
          if (!shotsDone.has('build') && w === 1366) { await pg.waitForTimeout(250); await shot(pg, `board_build_${layout}`); shotsDone.add('build'); }
          continue;
        }
        // several problems on one slide: its tab
        const tab = await pg.$(`#npOv .np-tab[data-k="${k}"]`); if (tab) { await tab.click(); await pg.waitForTimeout(60); }
        const open = await pg.evaluate(() => !!document.getElementById('npOv'));
        if (!open) { bad.push(`${k}: board did not open`); continue; }
        const okShown = () => pg.evaluate(() => !!document.querySelector('#npOv .np-ok.show'));
        const reopen = async () => { await pg.evaluate(k => window.AwsajNopencil.open(k), k); await pg.waitForTimeout(60); };
        if (e.mode === 'match' || e.mode === 'sort') {
          // a wrong place first (no ✓), then each card to its place (✓)
          const wrong = await pg.evaluate(() => { const c = document.querySelector('#npOv .np-card'); const t = c && c._t;
            const pl = t && [...document.querySelectorAll('#npOv .np-place')].find(p => p.dataset.v.toLowerCase() !== String(t.to).toLowerCase()); if (!pl) return null;
            c.click(); pl.click(); return !c.classList.contains('np-in'); });
          const allIn = await pg.evaluate(async () => { for (const c of [...document.querySelectorAll('#npOv .np-card')]) { const pl = [...document.querySelectorAll('#npOv .np-place')].find(p => p.dataset.v.toLowerCase() === String(c._t.to).toLowerCase()); if (c.classList.contains('np-sel')) c.click(); c.click(); pl.click(); } return [...document.querySelectorAll('#npOv .np-card')].every(c => c.classList.contains('np-in')); });
          // one real drag too
          const sh = await okShown();
          if ((wrong === null || wrong) && allIn && sh) res.drag++; else bad.push(`${k}: ${e.mode} wrong-held ${wrong} all-in ${allIn} ✓ ${sh}`);
          if (!shotsDone.has('drag') && w === 1366) {
            await reopen(); const c = await pg.$('#npOv .np-card'), t = await pg.evaluate(() => { const c = document.querySelector('#npOv .np-card'); return String(c._t.to).toLowerCase(); });
            const pl = await pg.evaluateHandle(t => [...document.querySelectorAll('#npOv .np-place')].find(p => p.dataset.v.toLowerCase() === t), t);
            const a = await c.boundingBox(), z = await pl.asElement().boundingBox();
            await pg.mouse.move(a.x + a.width / 2, a.y + a.height / 2); await pg.mouse.down(); await pg.mouse.move(a.x + 30, a.y + 30, { steps: 4 });
            await pg.mouse.move(z.x + z.width / 2, z.y + z.height / 2, { steps: 8 }); await pg.mouse.up(); await pg.waitForTimeout(80);
            ok(await pg.evaluate(() => !!document.querySelector('#npOv .np-card.np-in')), `${vp} ${slug} ${k}: a real drag puts the card in its place`);
            await shot(pg, `board_${e.mode}_${layout}`); shotsDone.add('drag');
          }
          continue;
        }
        const zones = await pg.$$('#npOv .np-zone'), tiles = await pg.$$('#npOv .np-tile');
        if (e.mode === 'say' || (e.mode === 'point' && !zones.length && !tiles.length)) {
          const r = await pg.evaluate(() => { const y = document.querySelector('#npOv .np-yes'); if (!y) return false; y.click(); return true; });
          if (r && await okShown()) res.adult++; else bad.push(`${k}: ${e.mode} adult ✓`);
          if (!shotsDone.has('say') && e.mode === 'say' && w === 1366) { await reopen(); await shot(pg, `board_say_${layout}`); shotsDone.add('say'); }
          continue;
        }
        // tiles or zones: a wrong one shows no ✓, the right one does
        if (tiles.length && e.steps) {          // several blanks: a wrong tile, then each step's right tile in turn
          const wrongT = await pg.$(`#npOv .np-tile:not([data-v="${e.steps[0].answer}"])`);
          if (wrongT) { await wrongT.click(); await pg.waitForTimeout(40); if (await okShown()) bad.push(`${k}: wrong step tile shows ✓`); else res.wrong++; }
          let fine = true;
          for (let j = 0; j < e.steps.length; j++) {
            if (await okShown()) { fine = false; bad.push(`${k}: ✓ before step ${j + 1}`); break; }
            const st = await pg.$(`#npOv .np-sbtn[data-j="${j}"]`); if (st) { await st.click(); await pg.waitForTimeout(40); }
            const r = await pg.$(`#npOv .np-tile[data-v="${e.steps[j].answer}"]`);
            if (!r) { fine = false; bad.push(`${k}: no tile for step ${j + 1} (${e.steps[j].answer})`); break; }
            await r.click(); await pg.waitForTimeout(j < e.steps.length - 1 ? 850 : 80);   // the board moves to the next blank after 0.7 s
          }
          if (fine && await okShown()) res.right++; else if (fine) bad.push(`${k}: all steps right shows no ✓`);
          if (!shotsDone.has('steps') && w === 1366) { await pg.waitForTimeout(250); await shot(pg, `board_steps_${layout}`); shotsDone.add('steps'); }
        } else if (tiles.length && e.answers) {   // several right tiles: ✓ only when all are found
          const wrongT = await pg.evaluate(a => { const t = [...document.querySelectorAll('#npOv .np-tile')].find(x => !a.some(y => String(y).toLowerCase() === x.dataset.v.toLowerCase())); if (t) t.click(); return !!t; }, e.answers);
          await pg.waitForTimeout(40);
          if (wrongT) { if (await okShown()) bad.push(`${k}: wrong tile shows ✓`); else res.wrong++; }
          await reopen();
          let early = false;
          for (let j = 0; j < e.answers.length; j++) {
            await pg.click(`#npOv .np-tile[data-v="${e.answers[j]}"]`); await pg.waitForTimeout(40);
            if (j < e.answers.length - 1 && await okShown()) early = true;
          }
          if (!early && await okShown()) res.right++; else bad.push(`${k}: answers ✓ early ${early}`);
          if (!shotsDone.has('answers') && w === 1366) { await pg.waitForTimeout(250); await shot(pg, `board_answers_${layout}`); shotsDone.add('answers'); }
        } else if (tiles.length) {
          const wrongT = await pg.$(`#npOv .np-tile:not([data-v="${e.answer}"])`), rightT = await pg.$(`#npOv .np-tile[data-v="${e.answer}"]`);
          if (!rightT) { bad.push(`${k}: no tile for ${e.answer}`); continue; }
          const box = await rightT.boundingBox(); if (box.width < 90 || box.height < 90) bad.push(`${k}: tile ${Math.round(box.width)}x${Math.round(box.height)} < 90`);
          if (wrongT) { await wrongT.click(); await pg.waitForTimeout(40); if (await okShown()) bad.push(`${k}: wrong tile shows ✓`); else res.wrong++; }
          if (!shotsDone.has('tiles') && w === 1366) { await rightT.click(); await pg.waitForTimeout(250); await shot(pg, `board_${e.mode}_${layout}`); shotsDone.add('tiles'); await reopen(); }
          else { await reopen(); }
          await pg.click(`#npOv .np-tile[data-v="${e.answer}"]`); await pg.waitForTimeout(40);
          if (await okShown()) res.right++; else bad.push(`${k}: right tile shows no ✓`);
        } else {
          await pg.waitForTimeout(80);
          const z = await pg.$$('#npOv .np-zone');
          const good = await pg.$('#npOv .np-zone[data-ok="1"]'), wr = await pg.$('#npOv .np-zone[data-ok="0"]');
          if (!good) { bad.push(`${k}: no zone for ${e.at}`); continue; }
          const box = await good.boundingBox(); if (box.width < 90 || box.height < 90) bad.push(`${k}: zone < 90 px`);
          if (wr) { await wr.click({ force: true }); await pg.waitForTimeout(40); if (await okShown()) bad.push(`${k}: wrong zone shows ✓`); else res.wrong++; }
          await reopen(); await pg.waitForTimeout(80);
          const all = await pg.$$('#npOv .np-zone[data-ok="1"]');      // "the 2 red socks": the ✓ comes with the last one
          for (const [j, q] of all.entries()) { await q.click({ force: true }); await pg.waitForTimeout(40); if (j < all.length - 1 && await okShown()) bad.push(`${k}: ✓ after ${j + 1} of ${all.length}`); }
          if (await okShown()) res.right++; else bad.push(`${k}: right zone shows no ✓ (${z.length} zones)`);
          if (!shotsDone.has('zones') && w === 1366) { await pg.waitForTimeout(200); await shot(pg, `board_point_${layout}`); shotsDone.add('zones'); }
        }
      }
      await pg.evaluate(() => window.AwsajNopencil.close());
      ok(!bad.length, `${vp} ${slug}: board (${bad.slice(0, 4).join(' | ')}${bad.length > 4 ? ' ...' : ''})`);
      ok(!errs.length, `${vp} ${slug}: no console errors (${errs.slice(0, 2).join(' | ')})`);
      console.log(`  ${slug}: ${keys.length} problems · right ✓ ${res.right} · wrong no ✓ ${res.wrong} · drag ${res.drag} · build ${res.build} · adult ✓ ${res.adult}`);
      await ctx.close();
    }
  }
  await b.close();
  if (SHOTS) {           // a cards page
    const slug = LESSONS[0];
    try { execFileSync('pdftoppm', ['-r', '60', '-png', '-f', '1', '-l', '1', path.join(ROOT, 'lessons', slug, 'cards.pdf'), path.join(SHOTS, 'cards_' + slug)]); } catch (e) { console.log('  (no pdftoppm for the cards shot)'); }
  }
  console.log(`\n${pass} passed, ${fail} failed`);
  if (fail) { console.log(fails.join('\n')); process.exit(1); }
})();
