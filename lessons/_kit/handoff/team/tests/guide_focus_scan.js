// Whole-curriculum scan for two Guide / PDF view bugs (Tim, 6 Dec), on lessons' sheets and the papers (homework, warm-up,
// exit, practice) in the PDF (sheet) view, every grade PK4 to G5:
// 1. empty Supports box: on each problem, at each Guide step, any visible box between Supports and More help whose
//    visible text is 2 characters or fewer (an empty card) is a hit;
// 2. focus frame: the yellow frame within 3 px of its problem's box (HTML sheets), on each problem, and after a zoom-in
//    and a sideways scroll on one problem per sheet.
//   node guide_focus_scan.js PORT [--every=N] [--jobs=4] [--q=10] [--out=file.jsonl]
//   --every=N: every Nth lesson of each grade (1 = all); each picked lesson's sheet and its papers are scanned.
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const args = process.argv.slice(2), PORT = +args[0], opt = k => (args.find(a => a.startsWith(`--${k}=`)) || '').split('=')[1];
const EVERY = +(opt('every') || 6), JOBS = +(opt('jobs') || 4), QMAX = +(opt('q') || 10), OUT = opt('out');
const ROOT = path.resolve(__dirname, '../../../../..'), L = path.join(ROOT, 'lessons');
const grades = ['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5'];
const jobs = [];
grades.forEach(g => {
  const ls = fs.readdirSync(L).filter(s => s.startsWith(g + '-') && fs.existsSync(path.join(L, s, 'index.html'))).sort();
  ls.forEach((s, i) => {
    if (i % EVERY) return;
    jobs.push({ g, kind: 'lesson', url: `lessons/${s}/index.html?layout=aplus` });
    const pd = path.join(L, 'papers', s);
    if (fs.existsSync(pd)) fs.readdirSync(pd).filter(f => /^(homework|warmup|exit|practice)[-\w]*\.json$/.test(f)).forEach((f, k) => {
      if (/-core\.json$|^exit|^practice/.test(f) || k === 0) jobs.push({ g, kind: f.replace(/[-.].*/, ''), url: `lessons/paper/?src=lessons/papers/${s}/${f}&layout=aplus` });
    });
  });
});
const EMPTY = () => { const gb = document.getElementById('guideBody'), s = gb && gb.querySelector(':scope > .g3sup'); if (!s) return 0; let n = 0;
  for (let e = s.nextElementSibling; e && !e.matches('.g3more'); e = e.nextElementSibling) { const r = e.getBoundingClientRect();
    if (r.height > 12 && getComputedStyle(e).display !== 'none' && (e.innerText || '').replace(/\s+/g, '').length <= 2) n++; }
  s.querySelectorAll(':scope > *').forEach(e => { const r = e.getBoundingClientRect(); if (r.height > 12 && getComputedStyle(e).display !== 'none' && (e.innerText || '').replace(/\s+/g, '').length <= 2 && !e.querySelector('input, button, svg')) n++; });
  return n; };
const OFF = () => { const f = document.querySelector('.sfocus'); if (!f) return null; const q = f.dataset.q, fr = f.getBoundingClientRect();
  const ifr = [...document.querySelectorAll('#sheet iframe.hframe')].find(x => x.contentDocument && x.contentDocument.querySelector(`[data-q="${q}"]`)); if (!ifr || !ifr.offsetWidth) return null;
  const ir = ifr.getBoundingClientRect(), k = ir.width / ifr.offsetWidth, e = ifr.contentDocument.querySelector(`[data-q="${q}"]`).getBoundingClientRect(), pad = 7 * fr.width / (f.offsetWidth || fr.width);
  if (!e.width || !e.height) return null;
  return Math.max(Math.abs(fr.left + pad - ir.left - e.left * k), Math.abs(fr.top + pad - ir.top - e.top * k), Math.abs(fr.right - pad - ir.left - e.right * k), Math.abs(fr.bottom - pad - ir.top - e.bottom * k)); };
(async () => {
  const b = await chromium.launch(); const rows = []; let views = 0, frames = 0, sheets = 0, errs = 0;
  const work = async () => {
    const p = await (await b.newContext({ viewport: { width: 1366, height: 768 } })).newPage();
    while (jobs.length) { const j = jobs.shift();
      try {
        await p.goto(`http://127.0.0.1:${PORT}/${j.url}`);
        await p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav, null, { timeout: 20000 }); await p.waitForTimeout(700);
        await p.evaluate(() => window.AwsajPlayer.setMode('sheet')); await p.waitForTimeout(2500);
        const n = await p.evaluate(() => (window.AwsajPlayer.sheetMap || []).length); if (!n) continue; sheets++;
        for (let i = 0; i < Math.min(n, QMAX); i++) {
          await p.evaluate(i => window.AwsajPlayer.focusSheet(window.AwsajPlayer.sheetMap[i]), i); await p.waitForTimeout(220);
          const o = await p.evaluate(OFF); if (o != null) { frames++; if (o > 3) rows.push(Object.assign({ bug: 'frame', q: i, off: +o.toFixed(1) }, j)); }
          for (let st = 0; st < 4; st++) { views++; const e = await p.evaluate(EMPTY); if (e) { rows.push(Object.assign({ bug: 'empty', q: i, step: st }, j)); break; }
            const nx = await p.$('#guide .g3snext:not([disabled])'); if (!nx) break; await nx.click(); await p.waitForTimeout(160); }
        }
        // one problem after a zoom-in and a sideways scroll
        await p.evaluate(i => window.AwsajPlayer.focusSheet(window.AwsajPlayer.sheetMap[i]), Math.min(n - 1, 5)); await p.waitForTimeout(300);
        if (await p.$('#apCam [data-cam="in"]')) { await p.click('#apCam [data-cam="in"]'); await p.waitForTimeout(350); await p.click('#apCam [data-cam="in"]'); await p.waitForTimeout(350);
          const sb = await (await p.$('#sheet')).boundingBox(); await p.mouse.move(sb.x + sb.width / 2, sb.y + sb.height / 2); await p.mouse.wheel(300, 0); await p.waitForTimeout(600);
          const o = await p.evaluate(OFF); if (o != null) { frames++; if (o > 3) rows.push(Object.assign({ bug: 'frame-zoom', off: +o.toFixed(1) }, j)); } }
      } catch (e) { errs++; }
    }
    await p.context().close();
  };
  await Promise.all(Array.from({ length: JOBS }, work));
  await b.close();
  const by = (bug) => { const o = {}; rows.filter(r => r.bug.startsWith(bug)).forEach(r => { const k = r.g + ' ' + r.kind; o[k] = (o[k] || 0) + 1; }); return JSON.stringify(o); };
  console.log(`guide_focus_scan: ${sheets} sheets, ${views} Guide views, ${frames} frames checked; empty Supports boxes ${rows.filter(r => r.bug === 'empty').length} ${by('empty')}; frames off by more than 3 px ${rows.filter(r => r.bug.startsWith('frame')).length} ${by('frame')}; load errors ${errs}`);
  if (OUT) fs.writeFileSync(OUT, rows.map(r => JSON.stringify(r)).join('\n') + '\n');
  process.exit(0);
})();
