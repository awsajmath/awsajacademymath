// Text size mockups for the right tabs panel (A, B, C), screenshots of the real panel at deviceScaleFactor 2
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const [port, outDir] = process.argv.slice(2);
const CSS = `
#apTabbar .tsz{display:flex;align-items:center;gap:4px;margin:0 4px;flex:none}
#apTabbar .tsz button{min-width:44px;height:44px;border-radius:10px;border:1.5px solid #c9d3e0;background:#fff;color:#1d3557;font:700 18px/1 system-ui,sans-serif;cursor:pointer}
#apTabbar .tsz button.big{font-size:22px}
#apTabbar .tsz .dots{display:flex;gap:3px;margin:0 2px}#apTabbar .tsz .dots i{width:6px;height:6px;border-radius:50%;background:#c9d3e0}#apTabbar .tsz .dots i.on{background:#1d3557}
.tsz-pop{position:fixed;z-index:9999;background:#fff;border:1.5px solid #c9d3e0;border-radius:14px;box-shadow:0 8px 24px rgba(0,0,0,.18);padding:14px 16px;width:260px;font:600 15px system-ui,sans-serif;color:#1d3557}
.tsz-pop .row{display:flex;align-items:center;gap:10px}.tsz-pop input{flex:1}.tsz-pop small{display:block;margin-top:8px;color:#5a6b80;font-weight:500}
.mocklbl{position:fixed;left:12px;bottom:132px;z-index:9999;background:#fff3c4;border:1.5px solid #e0b600;border-radius:10px;padding:8px 12px;font:600 15px system-ui,sans-serif;color:#3a2e00;max-width:560px}`;
(async () => {
  const b = await chromium.launch();
  for (const v of ['A', 'B', 'C']) {
    const p = await (await b.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: 2 })).newPage();
    await p.goto(`http://127.0.0.1:${port}/lessons/g2-measure-in-metres-and-centimetres/index.html?layout=aplus`);
    await p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav); await p.waitForTimeout(2000);
    await p.evaluate(() => window.AwsajPlayer.nav.go(1)); await p.waitForTimeout(1500);
    await p.evaluate(([v, css]) => {
      const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
      const bar = document.getElementById('apTabbar'), col = document.getElementById('apCollapse'), body = document.getElementById('apBody');
      const box = document.createElement('div'); box.className = 'tsz';
      if (v === 'B') box.innerHTML = '<button title="Text size" style="background:#e8eef7">Aa</button>';
      else box.innerHTML = '<button title="Text smaller">A−</button><span class="dots"><i class="on"></i><i class="on"></i><i class="on"></i><i></i><i></i></span><button class="big" title="Text bigger">A+</button>';
      bar.insertBefore(box, col);
      const bw = body.clientWidth; [...body.children].forEach(c => { if (c.offsetWidth) { c.style.zoom = '1.25'; c.style.width = (bw / 1.25) + 'px'; c.style.maxWidth = (bw / 1.25) + 'px'; } });                       // the panel's text at step 3 of 5 (1.25x)
      const lbl = document.createElement('div'); lbl.className = 'mocklbl';
      lbl.textContent = { A: 'Mockup A: A− and A+ in the panel header. 5 steps (1x, 1.12x, 1.25x, 1.4x, 1.6x), remembered on this device. Shown at step 3.',
        B: 'Mockup B: one "Aa" button opens a small slider for the panel text. Remembered on this device. Shown at 125%.',
        C: 'Mockup C: A− and A+ scale the panel AND the slide and paper text together. Shown at step 3. The slide boxes already fill their space, so bigger slide text crowds them (see boxes 2 and 3).' }[v];
      document.body.appendChild(lbl);
      if (v === 'B') { const r = box.querySelector('button').getBoundingClientRect(), pop = document.createElement('div'); pop.className = 'tsz-pop';
        pop.innerHTML = '<div class="row"><span style="font-size:13px">A</span><input type="range" min="100" max="160" step="5" value="125"><span style="font-size:22px">A</span><b>125%</b></div><small>Text size of this panel</small>';
        pop.style.top = (r.bottom + 6) + 'px'; pop.style.left = Math.max(8, r.right - 260) + 'px'; document.body.appendChild(pop); }
      if (v === 'C') document.querySelectorAll('#stage section.on .fillin').forEach(e => { e.style.zoom = (parseFloat(e.style.zoom || 1) * 1.12).toFixed(3); });
    }, [v, CSS]);
    await p.waitForTimeout(500);
    await p.screenshot({ path: `${outDir}/textsize-${v}.png` });
    await p.context().close();
  }
  await b.close();
})();
