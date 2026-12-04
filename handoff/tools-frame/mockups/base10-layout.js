// Mockups for a bigger base-ten layout in the Guide-panel tab (coordinator for Tim, 4 Dec). Mockup only: the player is not
// changed; each variant is arranged in the page by this script. Real lesson, slide 4 (Check A picked), base-ten blocks
// with 27 + 15 (the coordinator's example), 1366 x 768.
//   python3 -m http.server PORT (repo root)   then   node handoff/tools-frame/mockups/base10-layout.js PORT
//   a: the two rows side by side (27 | + | 15), the written column under them: a wide picture for a wide, short tab
//   b: ⤢ on the tab: the tool takes the stage beside a narrow slide (an existing move, shown here for comparison)
//   c: the panel opens to half the screen for base-ten and the tool's buttons stand in a column beside the mat
const PW = ['/opt/node22/lib/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), path = require('path');
const PORT = +(process.argv[2] || 8765), OUT = path.resolve(__dirname, '..');
const CFG = { k: 'base10', a: 27, b: 15, op: '+' };
(async () => {
  const b = await chromium.launch();
  for (const v of ['a', 'b', 'c']) {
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
    await p.waitForTimeout(600);
    if (v === 'a') {
      // the two rows side by side: two one-row mats (the real drawing of 27 and of 15) with + between them, the written
      // column under them, all in the tool's picture box
      await p.evaluate(() => {
        const x = window.AwsajTK.live().find(t => t.def.key === 'base10'), host = document.createElement('div'); host.style.cssText = 'position:fixed;left:-3000px;top:0;width:900px;height:600px'; document.body.appendChild(host);
        const one = n => { const h = document.createElement('div'); h.style.cssText = 'position:absolute;inset:0'; host.appendChild(h); const t = window.AwsajTK.mount('base10', h, { k: 'base10', a: n, op: 'show', cols: ['T', 'O'] }, { problem: 'mock' + n, store: 'mock' + n }); return h.querySelector('.wy-svg svg'); };
        const A = one(27), B = one(15), vb = s => s.getAttribute('viewBox').split(' ').map(Number);
        const [, , wa, ha] = vb(A), [, , wb, hb] = vb(B), gap = 90, W = wa + gap + wb, H = Math.max(ha, hb) + 150;
        const wr = `<g transform="translate(${W / 2 - 150},${Math.max(ha, hb) + 10})"><rect x="0" y="0" width="300" height="130" rx="18" fill="var(--win2)" stroke="var(--line)" stroke-width="2"/>` +
          `<text x="40" y="52" font-size="40" font-weight="700" fill="var(--ink)" font-family="Lexend, sans-serif">  2 7</text><text x="40" y="104" font-size="40" font-weight="700" fill="var(--ink)" font-family="Lexend, sans-serif">+ 1 5</text>` +
          `<text x="170" y="80" font-size="22" fill="var(--muted)" font-family="Lexend, sans-serif">written</text></g>`;
        const svg = `<svg viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg"><g>${A.innerHTML}</g><text x="${wa + gap / 2}" y="${ha / 2 + 20}" font-size="64" font-weight="700" text-anchor="middle" fill="var(--ink)">+</text><g transform="translate(${wa + gap},0)">${B.innerHTML}</g>${wr}</svg>`;
        x.v.box.innerHTML = svg; window.AwsajTK.util.size(x, W, H);
      });
    }
    if (v === 'b') {
      await p.evaluate(() => { const t = document.querySelector('.aptab.on .tpl, [role="tab"][aria-selected="true"] .tpl') || [...document.querySelectorAll('.tpl')].pop(); if (t) t.click(); });
      await p.waitForTimeout(900);
    }
    if (v === 'c') {
      // half the screen for the panel; the buttons beside the mat (the frame's side column, used today only at A+)
      await p.evaluate(() => { const A = window.AwsajAplus; A.S.width = Math.round(innerWidth * 0.5); window.dispatchEvent(new Event('resize')); });
      await p.waitForTimeout(700);
      // the side column is the frame's own A+ layout: a hair over normal size lets the frame choose it when it draws the mat bigger
      await p.evaluate(() => { const x = window.AwsajTK.live().find(t => t.def.key === 'base10'); x.setZoom(1.01); });
      await p.waitForTimeout(400);
    }
    await p.waitForTimeout(2000);
    await p.screenshot({ path: path.join(OUT, `base10-layout-${v}.png`) });
    await c.close();
  }
  await b.close();
})();
