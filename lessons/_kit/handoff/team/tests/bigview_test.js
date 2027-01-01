// The big view of a problem box and the PDF view's tap (Tim, 6 Dec):
// - a warm-up (or check) box shown big: the box keeps its shape and wraps its content (no thin strip with the problem
//   spilling out), the problem fills most of the view, nothing sticks out of the box, the topic label is inside the box,
//   and its corner button is SMALL (44 px or less on screen) in the box's top-right corner; that button works (Steps
//   from it plays the box's steps);
// - the PDF view: a tap on any problem of page 1 focuses it and zooms in to it, the first problem too (it is the one
//   already focused when the view opens on its slide).
//   node bigview_test.js PORT     (serve the repo root first: python3 -m http.server PORT)
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv[2] || 8977), BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const LESSONS = ['g2-measure-in-metres-and-centimetres', 'g1-minutes-in-an-hour', 'g3-understand-the-whole', 'g5-multiply-fractions-by-fractions'];

async function load(p, url, si) {
  await p.goto(BASE + url); await p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav, null, { timeout: 20000 });
  await p.waitForTimeout(1800);
  if (si != null) { await p.evaluate(i => window.AwsajPlayer.nav.go(i), si); await p.waitForTimeout(800); }
}
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1366, height: 768 } })).newPage(); await p.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } }); const errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  for (const slug of LESSONS) {
    await load(p, `lessons/${slug}/index.html?layout=aplus`);
    const wi = await p.evaluate(() => window.AwsajPlayer.slides.findIndex(s => s.dataset.sec === 'Warm-up' && s.querySelectorAll('.w4grid .wcell').length > 1));
    ok(wi >= 0, `${slug}: has a warm-up slide with boxes`); if (wi < 0) continue;
    await p.evaluate(i => window.AwsajPlayer.nav.go(i), wi); await p.waitForTimeout(1200);
    const n = await p.evaluate(() => document.querySelectorAll('#stage section.on .w4grid .wcell').length);
    for (let k = 0; k < n; k++) {
      if (k === 0) { const bb = await (await p.$('#stage section.on .w4grid .wcell .badge')).boundingBox(); await p.mouse.click(bb.x + bb.width + 30, bb.y + 8); }
      else await p.click('#ydhead .ypf');
      await p.waitForTimeout(700);
      const r = await p.evaluate(() => {
        const pop = document.getElementById('ydpop'); if (!pop || pop.hidden) return null;
        const box = pop.querySelector('.ypb').getBoundingClientRect(), c = pop.querySelector('.ypi .ypgrid > *'), cr = c.getBoundingClientRect();
        const out = [...c.querySelectorAll('*')].filter(x => !x.closest('.pm')).map(x => x.getBoundingClientRect()).filter(q => q.width && q.height && (q.bottom > cr.bottom + 2 || q.top < cr.top - 2 || q.right > cr.right + 2 || q.left < cr.left - 2)).length;
        const tag = c.querySelector(':scope > .wtag'), tr = tag && tag.getBoundingClientRect();
        const m = pop.querySelector('.pm-pop > .pm-b'), mr = m && m.getBoundingClientRect();
        return { t: document.querySelector('#ydhead .ypt').textContent, ratio: +(cr.height / cr.width).toFixed(3), fill: +(cr.width * cr.height / (box.width * box.height)).toFixed(2), out,
          tagIn: !tr || (tr.top > cr.top + 3 && tr.bottom < cr.bottom && tr.right < cr.right), copiedMenu: c.querySelectorAll('.pm').length,
          menu: mr ? { w: Math.round(mr.width), h: Math.round(mr.height), inCorner: mr.right <= cr.right + 1 && mr.top >= cr.top - 1 && mr.right > cr.right - 70 && mr.top < cr.top + 70 } : null };
      });
      const tag = `${slug} warm-up box ${k + 1}`;
      ok(r && r.t === `Warm-up ${k + 1} of ${n}`, `${tag}: the big view opens on it (${r && r.t})`); if (!r) continue;
      ok(r.fill >= 0.6, `${tag}: the problem fills the big view (${r.fill} of it)`);
      ok(r.ratio > 0.25, `${tag}: the box keeps its shape, not a thin strip (height/width ${r.ratio})`);
      ok(r.out === 0, `${tag}: nothing sticks out of the box (${r.out})`);
      ok(r.tagIn, `${tag}: the topic label is inside the box, not on its border`);
      ok(r.copiedMenu === 0, `${tag}: the slide's corner button is not copied into the big view`);
      ok(!r.menu || (r.menu.w <= 26 && r.menu.h <= 26 && r.menu.w >= 18 && r.menu.inCorner), `${tag}: its corner + button is small (22 px), in the box's top-right corner ${JSON.stringify(r.menu)}`);
    }
    // the big view's corner button works: Steps from it plays the box's steps on the slide
    const hasSteps = await p.evaluate(() => !!document.querySelector('#ydpop .pm-pop [data-pm="steps"]'));
    if (hasSteps) {
      await p.click('#ydpop .pm-pop > .pm-b'); await p.waitForTimeout(250);
      const open = await p.evaluate(() => { const g = document.querySelector('#ydpop .pm-pop.open > .pm-g'); return !!g && g.getBoundingClientRect().width > 0; });
      ok(open, `${slug}: the big view's corner button opens its buttons`);
      await p.click('#ydpop .pm-pop [data-pm="steps"]');
      const st = await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.state().open && window.AwsajSteps.state(), null, { timeout: 8000 }).then(h => h.jsonValue(), () => ({}));
      ok(st.open && st.total >= 1, `${slug}: Steps from the big view's corner button plays the box's steps ${JSON.stringify({ open: st.open, total: st.total })}`);
      await p.evaluate(() => window.AwsajSteps.close()); await p.waitForTimeout(300);
    }
    await p.keyboard.press('Escape'); await p.waitForTimeout(200);
  }
  // the PDF view: a tap on each problem of page 1 focuses it and zooms in (from the whole page, opened on its slide)
  for (const [url, si] of [['lessons/g3-understand-the-whole/index.html?layout=aplus', 1], ['lessons/paper/?src=lessons/papers/g3-understand-the-whole/homework-core.json&layout=aplus', 1]]) {
    await load(p, url, si); await p.evaluate(() => window.AwsajPlayer.setMode('sheet')); await p.waitForTimeout(3000);
    const qs = await p.evaluate(() => { const d = document.querySelector('#sheet iframe.hframe').contentDocument; return [...d.querySelectorAll('.page')[0].querySelectorAll('[data-q]')].filter(e => !e.parentElement.closest('[data-q]')).map(e => e.dataset.q); });
    ok(qs.length >= 3, `${url}: PDF view page 1 has problems (${qs.length})`);
    let tested = 0;
    for (const q of qs.slice(0, 8)) {
      await load(p, url, si); await p.evaluate(() => window.AwsajPlayer.setMode('sheet')); await p.waitForTimeout(2800);
      const cam = () => p.evaluate(() => { const c = document.querySelector('#sheet .ap-cam') || document.querySelector('#sheet > div'), m = getComputedStyle(c).transform.match(/matrix\(([^,]+)/); return m ? +m[1] : 1; });
      const pt = await p.evaluate(qq => { const f = document.querySelector('#sheet iframe.hframe'), fr = f.getBoundingClientRect(), e = f.contentDocument.querySelector(`[data-q="${qq}"]`), r = e.getBoundingClientRect(), k = fr.width / f.offsetWidth;
        const x = fr.left + (r.left + r.width * 0.3) * k, y = fr.top + (r.top + Math.min(r.height * 0.5, 25)) * k, sr = document.getElementById('sheet').getBoundingClientRect();
        return { x, y, vis: y > sr.top + 5 && y < sr.bottom - 5 && x > sr.left + 5 && x < sr.right - 5 }; }, q);
      if (!pt.vis) continue;
      const s0 = await cam(); await p.mouse.click(pt.x, pt.y); await p.waitForTimeout(1000);
      const s1 = await cam(), f = await p.evaluate(() => (document.querySelector('.sfocus') || { dataset: {} }).dataset.q || null);
      ok(f === q && s1 > s0 * 1.3, `${url} PDF view: a tap on ${q} focuses it and zooms in (focus ${f}, scale ${s0.toFixed(2)} -> ${s1.toFixed(2)})`);
      tested++;
    }
    ok(tested >= 3 && tested >= Math.min(qs.length, 8) - 2, `${url}: PDF view taps tested on ${tested} problems, the first included`);
  }
  // Focus toggles: a press focuses (shown pressed), a second press goes back to the normal view
  {
    await load(p, `lessons/${LESSONS[0]}/index.html?layout=aplus`);
    const wi = await p.evaluate(() => window.AwsajPlayer.slides.findIndex(s => s.dataset.sec === 'Warm-up' && s.querySelectorAll('.w4grid .wcell').length > 1));
    await p.evaluate(i => window.AwsajPlayer.nav.go(i), wi); await p.waitForTimeout(1200);
    const st = () => p.evaluate(() => ({ foc: document.getElementById('stage').classList.contains('ap-focus'), pr: (document.querySelector('#apPen [data-pa="focus"]') || {}).getAttribute ? document.querySelector('#apPen [data-pa="focus"]').getAttribute('aria-pressed') : null }));
    await p.evaluate(() => window.AwsajAplus.focusBox(1)); await p.waitForTimeout(900); const a = await st();   // the box (the camera column is gone, Tim 6 Dec)
    ok(a.foc && a.pr === 'true', `slides: Focus box 2 focuses it and shows pressed ${JSON.stringify(a)}`);
    await p.click('#apPen [data-pa="focus"]'); await p.waitForTimeout(900); const b2 = await st();   // the pen rail's Focus
    ok(!b2.foc && b2.pr === 'false', `slides: a second press goes back to the whole slide ${JSON.stringify(b2)}`);
    for (const how of ['button', 'tap']) {
      await load(p, 'lessons/g3-understand-the-whole/index.html?layout=aplus', 1); await p.evaluate(() => window.AwsajPlayer.setMode('sheet')); await p.waitForTimeout(3000);
      const cam = () => p.evaluate(() => { const c = document.querySelector('#sheet .ap-cam') || document.querySelector('#sheet > div'), m = getComputedStyle(c).transform.match(/matrix\(([^,]+)/);
        const f = document.querySelector('#apPen [data-pa="focus"]'); return { s: m ? +m[1] : 1, pr: f && f.getAttribute('aria-pressed') }; });
      const s0 = await cam();
      if (how === 'button') await p.click('#apPen [data-pa="focus"]');
      else { const pt = await p.evaluate(() => { const f = document.querySelector('#sheet iframe.hframe'), fr = f.getBoundingClientRect(), e = [...f.contentDocument.querySelectorAll('[data-q]')][1], r = e.getBoundingClientRect(), k = fr.width / f.offsetWidth;
          return { x: fr.left + (r.left + r.width * 0.3) * k, y: fr.top + (r.top + Math.min(r.height * 0.5, 25)) * k }; }); await p.mouse.click(pt.x, pt.y); }
      await p.waitForTimeout(1100); const s1 = await cam();
      ok(s1.s > s0.s * 1.3 && s1.pr === 'true' && s0.pr === 'false', `PDF view (${how}): focuses the problem and the Focus button shows pressed (${s0.s.toFixed(2)} ${s0.pr} -> ${s1.s.toFixed(2)} ${s1.pr})`);
      await p.click('#apPen [data-pa="focus"]'); await p.waitForTimeout(1100); const s2 = await cam();
      ok(Math.abs(s2.s - s0.s) < 0.05 && s2.pr === 'false', `PDF view (${how}): a second press on Focus goes back to the whole page (${s2.s.toFixed(2)} ${s2.pr})`);
      await p.click('#apPen [data-pa="focus"]'); await p.waitForTimeout(1100); const s3 = await cam();
      ok(s3.s > s0.s * 1.3 && s3.pr === 'true', `PDF view (${how}): a third press focuses again (${s3.s.toFixed(2)})`);
    }
  }
  // the PDF view's focus frame matches the problem's box (within 3 px), down the page and after a zoom-in and a
  // sideways scroll (Tim, 6 Dec: K Homework Q6's frame sat ~30 px low, over the next section's bar)
  {
    await load(p, 'lessons/paper/?src=lessons/papers/k-subtraction-finding-the-difference/homework-core.json&layout=aplus');
    await p.evaluate(() => window.AwsajPlayer.setMode('sheet')); await p.waitForTimeout(3500);
    const off = () => p.evaluate(() => { const f = document.querySelector('.sfocus'); if (!f) return null; const q = f.dataset.q, fr = f.getBoundingClientRect();
      const ifr = [...document.querySelectorAll('#sheet iframe.hframe')].find(x => x.contentDocument && x.contentDocument.querySelector(`[data-q="${q}"]`)); if (!ifr) return null;
      const ir = ifr.getBoundingClientRect(), k = ir.width / ifr.offsetWidth, e = ifr.contentDocument.querySelector(`[data-q="${q}"]`).getBoundingClientRect(), pad = 7 * fr.width / (f.offsetWidth || fr.width);
      return Math.max(Math.abs(fr.left + pad - ir.left - e.left * k), Math.abs(fr.top + pad - ir.top - e.top * k), Math.abs(fr.right - pad - ir.left - e.right * k), Math.abs(fr.bottom - pad - ir.top - e.bottom * k)); });
    const qs = await p.evaluate(() => window.AwsajPlayer.sheetMap.map(m => m.q));
    let worst = 0;
    for (const q of qs) { await p.evaluate(q => window.AwsajPlayer.focusSheet(window.AwsajPlayer.sheetMap.find(m => m.q === q)), q); await p.waitForTimeout(120); worst = Math.max(worst, (await off()) ?? 99); }
    ok(qs.length >= 6 && worst <= 3, `PDF view: the focus frame matches each problem's box (${qs.length} problems, worst ${worst.toFixed(1)} px)`);
    await p.evaluate(q => window.AwsajPlayer.focusSheet(window.AwsajPlayer.sheetMap.find(m => m.q === q)), qs[5]); await p.waitForTimeout(300);
    await p.click('#apCam [data-cam="in"], [data-pa="zin"]'); await p.waitForTimeout(450); await p.click('#apCam [data-cam="in"], [data-pa="zin"]'); await p.waitForTimeout(450);
    const sb = await (await p.$('#sheet')).boundingBox(); await p.mouse.move(sb.x + sb.width / 2, sb.y + sb.height / 2); await p.mouse.wheel(300, 0); await p.waitForTimeout(800);
    const o = await off();
    ok(o != null && o <= 3, `PDF view: after a zoom-in and a sideways scroll the frame still matches Q6's box (${o && o.toFixed(1)} px)`);
  }
  // the Guide never shows an empty box under Supports (since M5: under the Guide part) (Tim, 6 Dec: G1 Homework sheet, Facts Q4 at Step 3 of 3 showed an
  // empty "This problem" box with a stray "(" once the Concrete/visual card had moved up)
  {
    await load(p, 'lessons/paper/?src=lessons/papers/g1-find-a-half/homework-core.json&layout=aplus');
    await p.evaluate(() => window.AwsajPlayer.setMode('sheet')); await p.waitForTimeout(3500);
    // M5: the Guide part (.g3up, the sections switched on) sits right over More help (.g3mh, its four group boxes);
    // count empty boxes between them, inside the Guide part, and among More help's groups
    const empties = async () => p.evaluate(() => { const gb = document.getElementById('guideBody'), s = gb && gb.querySelector(':scope > .g3up'); let n = 0;
      const empty = e => { const r = e.getBoundingClientRect(); return r.height > 12 && getComputedStyle(e).display !== 'none' && (e.innerText || '').replace(/\s+/g, '').length <= 2; };
      // A+ (Tim, 15 Dec): one Teach it box: no empty box in it
      const t = gb && gb.querySelector(':scope > .g3teach'); if (!s && t) { t.querySelectorAll(':scope > *, .g3secb, .g3tsub').forEach(e => { if (empty(e)) n++; }); return n; }
      if (!s) return -1;
      for (let e = s.nextElementSibling; e && !e.matches('.g3mh'); e = e.nextElementSibling) if (empty(e)) n++;
      s.querySelectorAll(':scope > *, .g3secb').forEach(e => { if (empty(e)) n++; });
      const m = gb.querySelector(':scope > .g3mh'); if (m) m.querySelectorAll(':scope > .g3grpbox, .g3secb').forEach(e => { if (empty(e)) n++; });
      return n; });
    let bad = 0, seen = 0;
    for (const qi of [0, 3, 8]) {
      await p.evaluate(i => window.AwsajPlayer.focusSheet(window.AwsajPlayer.sheetMap[i]), qi); await p.waitForTimeout(500);
      for (let st = 0; st <= 3; st++) { const e = await empties(); if (e >= 0) seen++; if (e > 0) bad++; await p.click('#guide .g3snext').catch(() => {}); await p.waitForTimeout(250); }
    }
    ok(seen > 0 && bad === 0, `Guide: no empty box in Teach it (A+), or between the Guide part and More help and in their groups, at every step of 3 sheet problems (${bad} of ${seen} views had one)`);
  }
  ok(!errs.length, `no page errors (${errs.slice(0, 3).join(' | ')})`);
  await b.close();
  console.log(`bigview: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
