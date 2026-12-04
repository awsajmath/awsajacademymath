// base-ten style mockups (Tim, 4 Dec): 3 looks for the rods and cubes, in the tab at 1366 x 768, on 27 + 15 (Check A).
// Mockup only: each look is extra CSS (and one gradient) added to the page; the player is not changed.
//   python3 -m http.server PORT (repo root)   then   node handoff/tools-frame/mockups/base10-style.js PORT
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const PORT = process.argv[2] || 8790, OUT = 'handoff/tools-frame/';
const CFG = { k: 'base10', a: 27, b: 15, op: '+' };
const S = {
  // a: the slide's own look: bright yellow tens, red ones, clear dark unit lines, flat colors
  a: `.wyt .b10-p.k1 .b10-b{fill:#ffd21f;stroke:#7a5c00;stroke-width:2.5}.wyt .b10-p.k1 .b10-gl{stroke:#7a5c00;stroke-width:2}
      .wyt .b10-p.k0 .b10-b{fill:#e8352e;stroke:#6e1210;stroke-width:2.5}.wyt .b10-p.k2 .b10-b,.wyt .b10-p.k3 .b10-b{fill:#3d8be0;stroke:#123e6e}
      .wyt .b10-p.k2 .b10-gl,.wyt .b10-p.k3 .b10-gl{stroke:#123e6e;stroke-width:1.6}.wyt .b10-shade.t{opacity:.3}.wyt .b10-shade.s{opacity:.28}`,
  // b: soft 3D: each face shaded with a light-to-dark gradient, rounded unit lines, a soft shadow under each block
  b: `.wyt .b10-p .b10-b.front{fill:url(#b10g)}.wyt .b10-p .b10-b{fill:#f0c878;stroke:#8a5a1a;stroke-width:2}
      .wyt .b10-p.k0 .b10-b.front{fill:url(#b10r)}.wyt .b10-p.k0 .b10-b{fill:#e98a6a;stroke:#7a2e14}
      .wyt .b10-gl{stroke:#a87a3a;stroke-width:1.5}.wyt .b10-p{filter:drop-shadow(2px 4px 3px rgba(0,0,0,.25))}
      .wyt .b10-shade.t{opacity:.5}.wyt .b10-shade.s{opacity:.3}`,
  // c: place-value colors matching the place-value chart columns (ones green, tens blue), pale fill and bold outline:
  // light on ink, clear when printed in gray
  c: `.wyt .b10-p.k1 .b10-b{fill:#cfe3ff;stroke:#1d5fbf;stroke-width:3.5}.wyt .b10-p.k1 .b10-gl{stroke:#1d5fbf;stroke-width:2.5}
      .wyt .b10-p.k0 .b10-b{fill:#d4f2d8;stroke:#1f8a3a;stroke-width:3.5}.wyt .b10-shade.t{opacity:.55}.wyt .b10-shade.s{opacity:.12}`,
};
const DEFS = `<svg width="0" height="0" style="position:absolute"><defs>
  <linearGradient id="b10g" x1="0" x2="1"><stop offset="0" stop-color="#fbe3a8"/><stop offset=".55" stop-color="#f0c878"/><stop offset="1" stop-color="#d7a24e"/></linearGradient>
  <linearGradient id="b10r" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6b49c"/><stop offset="1" stop-color="#d9603e"/></linearGradient></defs></svg>`;
(async () => {
  const b = await chromium.launch();
  for (const v of process.argv[3] ? process.argv[3].split(',') : Object.keys(S)) {
    const c = await b.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: 2 });
    await c.addInitScript(() => { try { localStorage.clear(); localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); } catch (e) { } });
    const p = await c.newPage(); p.on('pageerror', e => console.log(v, 'error', String(e)));
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await p.goto(`http://127.0.0.1:${PORT}/lessons/g3-6-times-table-and-division-facts/index.html#slide=4`);
    await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready); await p.waitForTimeout(500);
    await p.evaluate(() => { const r = [...document.querySelectorAll('#apCam button')].find(x => x.textContent.trim() === 'A'); if (r) r.click(); });
    await p.waitForTimeout(400);
    await p.evaluate(cfg => { const L = window.LESSON; const pk = (window.AwsajPlayer.currentProblem() || {}).key; L.best = L.best || {}; L.best[pk] = { tools: [cfg] }; window.AwsajAplus.openTool('base10'); }, CFG);
    await p.waitForTimeout(800);
    await p.evaluate(() => { const x = window.AwsajTK.live().find(t => t.def.key === 'base10'); x._canLoad = null; x.load(); });
    await p.waitForTimeout(2400);            // the 'loaded' note fades first
    if (v !== '0' && v !== 'now') await p.evaluate(([css, defs]) => { const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st); document.body.insertAdjacentHTML('beforeend', defs); }, [S[v], DEFS]);
    await p.waitForTimeout(300);
    const m = await p.evaluate(() => { const x = window.AwsajTK.live().find(t => t.def.key === 'base10'), q = s => [...x.v.box.querySelectorAll(s)].map(e => e.getBoundingClientRect()).filter(r => r.width);
      const g = q('.b10-p.k1')[0], f = r => r ? Math.round(r.width) + 'x' + Math.round(r.height) : '-'; return 'rod ' + f(g) + ' cube ' + f(q('.b10-p.k0 .b10-b.front')[0]) + ' room ' + f(x.v.host.getBoundingClientRect()); });
    console.log(v, m);
    await p.screenshot({ path: v === '0' || v === 'now' ? '/tmp/claude-0/s/864713263633/scratchpad/b10-style-' + v + '.png' : `${OUT}base10-style-${v}.png` }); await c.close();
  }
  await b.close();
})();
