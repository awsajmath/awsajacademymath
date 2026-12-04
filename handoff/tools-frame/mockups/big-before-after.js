// before / after shot of base-ten (and array) on a real tens-and-ones problem; prints the drawn size of a rod and a cube
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const [port, out, tool, L, sl] = process.argv.slice(2);
  const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: 2 });
  await c.addInitScript(() => { try { localStorage.clear(); localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); } catch (e) { } });
  const p = await c.newPage(); p.on('pageerror', e => console.log('ERR', String(e)));
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await p.goto(`http://127.0.0.1:${port}/lessons/${L}/index.html#slide=${sl}`);
  await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready); await p.waitForTimeout(500);
  await p.evaluate(() => { const b = [...document.querySelectorAll('#apCam button')].find(x => x.textContent.trim() === 'A'); if (b) b.click(); }); await p.waitForTimeout(400);
  await p.evaluate(k => window.AwsajAplus.openTool(k), tool); await p.waitForTimeout(800);
  await p.evaluate(k => { const x = window.AwsajTK.live().find(t => t.def.key === k); x._canLoad = null; x.load(); }, tool); await p.waitForTimeout(2600);
  const m = await p.evaluate(k => { const x = window.AwsajTK.live().find(t => t.def.key === k), q = s => [...x.v.box.querySelectorAll(s)].map(e => e.getBoundingClientRect()).filter(r => r.width);
    const rod = q('.b10-p.k1 .b10-b')[0], cube = q('.b10-p.k0 .b10-b')[0], dot = q('.ar-dot')[0], pic = x.v.pic.getBoundingClientRect(), host = x.v.host.getBoundingClientRect();
    const f = r => r ? Math.round(r.width) + 'x' + Math.round(r.height) : '-';
    return `rod ${f(rod)} cube ${f(cube)} dot ${f(dot)} picture ${f(pic)} room ${f(host)} side ${x.root.classList.contains('wy-side')}`; }, tool);
  console.log(out, m);
  await p.screenshot({ path: out }); await b.close();
})();
