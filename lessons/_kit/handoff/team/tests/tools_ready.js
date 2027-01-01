/* A lesson's tools come after the lesson is ready (lessons/player/tk/later.js), so a test that uses them (window.AwsajTK, AwsajPlayer.TOOLS) waits
   for them: require('./tools_ready.js') as the first line of the test makes page.goto and page.reload end when the tools are here.
   AWSAJ_EARLY=1 leaves that out. tools_later_test.js tests the time before they are here. */
'use strict';
if (process.env.AWSAJ_EARLY !== '1') {
  const wait = async page => { try { await page.evaluate(() => window.AwsajToolsReady && Promise.race([window.AwsajToolsReady, new Promise(ok => setTimeout(ok, 20000))])); } catch (e) { /* the page went on to another one */ } };
  const page = p => { if (p.__ready) return p; p.__ready = true;
    ['goto', 'reload'].forEach(k => { const f = p[k].bind(p); p[k] = async (...a) => { const r = await f(...a); await wait(p); return r; }; }); return p; };
  const context = c => { if (c.__ready) return c; c.__ready = true; const f = c.newPage.bind(c); c.newPage = async () => page(await f()); c.on('page', page); return c; };
  const browser = b => { if (b.__ready) return b; b.__ready = true;
    const n = b.newContext.bind(b); b.newContext = async o => context(await n(o)); const f = b.newPage.bind(b); b.newPage = async o => page(await f(o)); return b; };
  const seen = new Set();
  [process.env.PW, '/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].filter(Boolean).forEach(w => {
    let m; try { m = require(w); } catch (e) { return; }
    if (seen.has(m.chromium)) return; seen.add(m.chromium);
    const l = m.chromium.launch.bind(m.chromium); m.chromium.launch = async o => browser(await l(o));
  });
}
