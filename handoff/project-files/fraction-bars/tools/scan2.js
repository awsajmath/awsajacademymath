// node scan2.js PORT OUT WORKERS < slugs ; TABS=1 reuses the page
const { chromium } = require('playwright'), fs = require('fs'); const [PORT, OUT, NW] = process.argv.slice(2);
const Q = fs.readFileSync(0, 'utf8').split('\n').filter(Boolean), n = Q.length;
(async () => { const b = await chromium.launch({ args: ['--blink-settings=imagesEnabled=false', '--mute-audio'] }), out = fs.createWriteStream(OUT, { flags: 'a' }), t0 = Date.now(); let bad = 0;
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' });
  await Promise.all(Array.from({ length: +NW }, async () => { let p = await ctx.newPage();
    while (Q.length) { const slug = Q.shift(); let R;
      try { await p.goto(`http://127.0.0.1:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple`, { waitUntil: 'commit', timeout: 60000 });
        await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 60000, polling: 50 });
        R = { slug, L: await p.evaluate(async () => { const o = []; for (const x of window.AwsajSteps.list()) o.push(await window.AwsajSteps._dump(x.q)); return o; }) };
      } catch (e) { bad++; R = { slug, err: String(e).slice(0, 200) }; await p.close(); p = await ctx.newPage(); }
      out.write(JSON.stringify(R) + '\n'); } }));
  await b.close(); out.end(); console.log(n, bad, (Date.now() - t0) / 1000); })();
