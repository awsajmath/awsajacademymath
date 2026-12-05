// how much of its picture area each tool's drawing fills (Tim: the picture fills the tool area, large and centered).
// Each tool opened as a tab, loaded with its problem (tools_touch_test.js PROB), at 1366 x 768. Prints, per tool, the
// drawn content's box over the picture area: width %, height %, area %; lowest area first.
//   python3 -m http.server PORT (repo root)   then   node handoff/tools-frame/mockups/fill.js PORT
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs');
const src = fs.readFileSync('lessons/_kit/handoff/team/tests/tools_touch_test.js', 'utf8');
const grab = name => { const i = src.indexOf(`const ${name} = `), o = src.indexOf(name === 'TOOLS' ? '[' : '{', i); let d = 0, j = o; for (; j < src.length; j++) { const c = src[j]; if ('[{'.includes(c)) d++; else if (']}'.includes(c) && !--d) break; } return eval('(' + src.slice(o, j + 1) + ')'); };
const TOOLS = process.env.TOOLS ? process.env.TOOLS.split(',') : grab('TOOLS'), PROB = grab('PROB');
const PORT = process.argv[2];
(async () => {
  const b = await chromium.launch(), rows = [];
  for (const k of TOOLS) {
    const c = await b.newContext({ viewport: { width: 1366, height: 768 } });
    await c.addInitScript(() => { try { localStorage.clear(); localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); } catch (e) { } });
    const p = await c.newPage();
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    try {
      await p.goto(`http://127.0.0.1:${PORT}/lessons/g3-6-times-table-and-division-facts/index.html#slide=4`);
      await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready); await p.waitForTimeout(300);
      await p.evaluate(() => { const r = [...document.querySelectorAll('#apCam button')].find(x => x.textContent.trim() === 'A'); if (r) r.click(); });
      await p.waitForTimeout(250);
      await p.evaluate(([k, cfg]) => { const L = window.LESSON, pk = (window.AwsajPlayer.currentProblem() || {}).key; L.best = L.best || {}; if (cfg) L.best[pk] = { tools: [cfg] }; window.AwsajAplus.openTool(k); }, [k, PROB[k]]);
      await p.waitForTimeout(700);
      if (PROB[k]) await p.evaluate(k => { const x = window.AwsajTK.live().find(t => t.def.key === k || (t.def.aliases || []).includes(k)); if (x) { x._canLoad = null; x.load(); } }, k);
      await p.waitForTimeout(2200);
      const m = await p.evaluate(k => {
        const x = window.AwsajTK.live().find(t => t.def.key === k || (t.def.aliases || []).includes(k)); if (!x) return null;
        const area = x.v.host.getBoundingClientRect(), svg = x.v.box.querySelector('svg');
        let L = 1e9, T = 1e9, R = -1e9, B = -1e9;
        // the drawn content: every visible shape and text (not invisible hit areas or the plain background mat)
        x.v.box.querySelectorAll('svg *:not(g):not(defs):not(defs *):not(title), .wy-svg > :not(svg)').forEach(e => {
          const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) return;
          if (/hit/.test(e.getAttribute('class') || '') || (cs.fill === 'transparent' || cs.fill === 'rgba(0, 0, 0, 0)') && (cs.stroke === 'none' || !e.matches('path,line,polyline,polygon,rect,circle,ellipse')) && e.tagName !== 'text') return;
          const r = e.getBoundingClientRect(); if (r.width < 1 && r.height < 1) return;
          if (r.width >= area.width * 0.98 && r.height >= area.height * 0.98) return;     // a full-size backdrop
          L = Math.min(L, r.left); T = Math.min(T, r.top); R = Math.max(R, r.right); B = Math.max(B, r.bottom);
        });
        if (R < L) return null;
        const w = (Math.min(R, area.right) - Math.max(L, area.left)) / area.width, h = (Math.min(B, area.bottom) - Math.max(T, area.top)) / area.height;
        return { w: Math.round(w * 100), h: Math.round(h * 100), a: Math.round(w * h * 100), room: Math.round(area.width) + 'x' + Math.round(area.height), side: x.root.classList.contains('wy-side') };
      }, k);
      if (m) rows.push([k, m]); else console.log(k, 'no measure');
    } catch (e) { console.log(k, 'FAILED', String(e).slice(0, 100)); }
    await c.close();
  }
  rows.sort((a, b) => a[1].a - b[1].a).forEach(([k, m]) => console.log(`${k.padEnd(18)} area ${String(m.a).padStart(3)}%  w ${String(m.w).padStart(3)}%  h ${String(m.h).padStart(3)}%  room ${m.room}${m.side ? ' (controls beside)' : ''}`));
  await b.close();
})();
