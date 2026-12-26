// Prints a lesson's pages for the curriculum hub backup, so it can be taught with the site down (hub_backup.py, hub_merge.py).
//   python3 -m http.server PORT (repo root)   then   node lessons/_kit/hub_render.js PORT OUTDIR slug [slug ...]
// OUTDIR/<slug>/parts/: s-NN.jpg (the lesson's slides, answers slides with their answers showing), and one PDF for each paper and key.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [port, out, ...slugs] = process.argv.slice(2), B = `http://127.0.0.1:${port}/lessons/`, ROOT = path.resolve(__dirname, '../..');
const SKIP = /^(Extra Practice|Mastery|Homework)/i;        // these slides repeat the papers, which are printed in full
const has = f => fs.existsSync(path.join(ROOT, 'lessons', f));

async function papers(b, s, dir) {
  const jobs = [];
  if (has(`${s}/sheet.html`)) jobs.push(['sheet-key', `${s}/sheet.html?key`]);
  if (has(`${s}/extra.html`)) jobs.push(['extra-key', `${s}/extra.html?key`]);
  if (has(`${s}/mastery.js`)) jobs.push(['mastery', `mastery/?l=${s}`], ['mastery-key', `mastery/?l=${s}&key`]);
  for (const k of ['warmup-core', 'warmup-support', 'homework-core', 'homework-support', 'exit']) {
    if (!has(`papers/${s}/${k}.json`)) continue;
    const u = `paper/?src=lessons/papers/${s}/${k}.json&print=sheet.html`;
    jobs.push([k, u], [k + '-key', u + '&view=key']);
  }
  await Promise.all(jobs.map(async ([n, u]) => {
    const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
    await p.goto(B + u);
    if (/^(sheet|extra)-key$/.test(n)) await p.waitForFunction(() => /ANSWER KEY/i.test(document.body.innerText), null, { timeout: 30000 });
    else await p.waitForFunction(() => window.__report, null, { timeout: 30000 });
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.pdf({ path: `${dir}/${n}.pdf`, preferCSSPageSize: true, printBackground: true });
    await p.close();
  }));
}

async function slides(b, s, dir) {
  const p = await b.newPage({ viewport: { width: 1920, height: 1150 } });
  await p.goto(`${B}${s}/?layout=aplus&bar=simple#slides`);
  await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.slides && window.AwsajNav && AwsajNav.teacherDoc && window.AwsajWarmAns, null, { timeout: 30000 });
  await p.waitForTimeout(1500);
  const secs = await p.evaluate(() => AwsajPlayer.slides.map(x => { const c = x.cloneNode(true); c.querySelectorAll('style').forEach(e => e.remove()); return c.textContent.trim(); }));
  await p.addStyleTag({ content: '#stage .pm,#stage .pfb,#stage [class*="fbbtn"],#stage button[title*="eedback"]{visibility:hidden!important}' });
  let n = 0;
  for (let i = 0; i < secs.length; i++) {
    if (SKIP.test(secs[i])) continue;
    await p.evaluate(k => {
      const P = AwsajPlayer; P.show(k);
      if (/answers/i.test(P.slides[k].innerText.trim().split('\n')[0]) && P.answer.has() && !P.answer.shown()) P.answer.toggle();
    }, i);
    await p.waitForTimeout(150);
    await p.locator('#stage').screenshot({ path: `${dir}/s-${String(n++).padStart(2, '0')}.jpg`, type: 'jpeg', quality: 80 });
  }
  const g = await p.evaluate(() => AwsajNav.teacherDoc('all')); await p.close();
  const q = await b.newPage(); await q.setContent(g); await q.evaluate(() => document.fonts.ready);
  await q.pdf({ path: `${dir}/guide.pdf`, preferCSSPageSize: true, printBackground: true }); await q.close();
  return n;
}

(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const s of slugs) {
    const dir = path.join(out, s, 'parts'); fs.mkdirSync(dir, { recursive: true });
    try { const [, n] = await Promise.all([papers(b, s, dir), slides(b, s, dir)]); console.log('ok  ', s, n, 'slides'); }
    catch (e) { bad++; console.log('FAIL', s, e.message.split('\n')[0]); }
  }
  await b.close(); process.exit(bad ? 1 : 0);
})();
