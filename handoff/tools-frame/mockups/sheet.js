// screenshot sheet of the converted tools: each opened as a tab in the Guide panel at 1366 x 768, loaded with its problem
// from tools_touch_test.js (TOOLS, PROB); saves one picture of the panel per tool into OUT_DIR
//   python3 -m http.server PORT (repo root)   then   node handoff/tools-frame/mockups/sheet.js PORT OUT_DIR
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs');
const src = fs.readFileSync('lessons/_kit/handoff/team/tests/tools_touch_test.js', 'utf8');
const grab = name => { const i = src.indexOf(`const ${name} = `), o = src.indexOf(name === 'TOOLS' ? '[' : '{', i); let d = 0, j = o; for (; j < src.length; j++) { const c = src[j]; if ('[{'.includes(c)) d++; else if (']}'.includes(c) && !--d) break; } return eval('(' + src.slice(o, j + 1) + ')'); };
const TOOLS = process.env.TOOLS ? process.env.TOOLS.split(',') : grab('TOOLS'), PROB = grab('PROB');
const [PORT, OUT] = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch();
  for (const k of TOOLS) {
    const c = await b.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: 1 });
    await c.addInitScript(() => { try { localStorage.clear(); localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); } catch (e) { } });
    const p = await c.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e.stack || e)));
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    try {
      await p.goto(`http://127.0.0.1:${PORT}/lessons/g3-6-times-table-and-division-facts/index.html#slide=4`);
      await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready); await p.waitForTimeout(400);
      await p.evaluate(() => { const r = [...document.querySelectorAll('#apCam button')].find(x => x.textContent.trim() === 'A'); if (r) r.click(); });
      await p.waitForTimeout(300);
      await p.evaluate(([k, cfg]) => { const L = window.LESSON, pk = (window.AwsajPlayer.currentProblem() || {}).key; L.best = L.best || {}; if (cfg) L.best[pk] = { tools: [cfg] }; window.AwsajAplus.openTool(k); }, [k, PROB[k]]);
      await p.waitForTimeout(800);
      if (PROB[k]) await p.evaluate(k => { const x = window.AwsajTK.live().find(t => t.def.key === k || (t.def.aliases || []).includes(k)); if (x) { x._canLoad = null; x.load(); } }, k);
      await p.waitForTimeout(2400);
      const r = await p.evaluate(() => { const e = document.querySelector('.appane-tool.ap-host') || document.querySelector('.appane-tool'); const q = (e && e.closest('[class*="appane"]:not(.appane-tool)')) || e; const b = (e || document.body).getBoundingClientRect(); return { x: b.left, y: Math.max(0, b.top - 60), width: b.width, height: b.height + 60 }; });
      const over = await p.evaluate(k => (window.AWSAJ_TOOL_PLACES || {})[k] === 'overlay', k);   // ruler, angle: over the slide
      await p.screenshot(over ? { path: `${OUT}/${k}.png` } : { path: `${OUT}/${k}.png`, clip: r });
      console.log(k, errs.length ? 'ERR ' + errs.join(' | ').slice(0, 900) : 'ok');
    } catch (e) { console.log(k, 'FAILED', String(e).slice(0, 120)); }
    await c.close();
  }
  await b.close();
})();
