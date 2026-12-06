// Bottom bar gone: its remaining buttons at the foot of the right panel. Mockups A, B, C on a slide and on the PDF view
// (deviceScaleFactor 2). node mock_bm.js PORT outDir
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const [port, outDir] = process.argv.slice(2);
const CSS = `
#sbar,#sbMore{display:none!important}
.mfoot{position:absolute;left:0;right:0;bottom:0;z-index:6;background:var(--c-tabbar,#f4f6fa);border-top:2px solid var(--c-line,#d5dce6);padding:8px 10px;box-sizing:border-box;font:600 13px/1.1 system-ui,sans-serif;color:#1d3557}
.mfoot button{display:inline-flex;align-items:center;justify-content:center;gap:6px;border:1.5px solid #c9d3e0;background:#fff;border-radius:10px;color:#1d3557;font:inherit;cursor:pointer;padding:0 10px;min-height:44px}
.mfoot button svg{width:20px;height:20px}
.mfoot button.go{background:#1d5fbf;border-color:#1d5fbf;color:#fff}
.mfoot button.ans{background:#2e7d32;border-color:#2e7d32;color:#fff}
.mfoot .seg{display:inline-flex;border:1.5px solid #c9d3e0;border-radius:10px;overflow:hidden}.mfoot .seg button{border:0;border-radius:0;min-width:48px}.mfoot .seg button.on{background:#ffd43b;color:#222}
.mfoot .cnt{font-size:12px;text-align:center;line-height:1.15;color:#334}
.mA{display:flex;align-items:center;gap:6px;justify-content:space-between}.mA button{min-width:44px;padding:0}.mA .seg button{padding:0 8px}
.mB{display:grid;grid-template-columns:1fr 1.2fr 1fr;gap:6px}.mB .r2{grid-column:1/-1;display:grid;grid-template-columns:repeat(4,1fr);gap:6px}.mB button{flex-direction:column;gap:2px;padding:4px 2px;font-size:12px}
.mB .nav{flex-direction:row;font-size:15px}
.mC{padding:0}.mC .handle{display:flex;align-items:center;gap:6px;padding:8px 10px}.mC .handle .sp{flex:1}
.mC .drawer{border-bottom:1.5px solid #d5dce6;padding:10px;display:grid;grid-template-columns:repeat(3,1fr);gap:6px;background:#fff}
.mC .drawer button{flex-direction:column;gap:2px;font-size:12px;padding:4px 2px}.mC .drawer .seqmini{grid-column:1/-1;font-size:12px;color:#334;padding:6px 4px;border:1.5px dashed #c9d3e0;border-radius:10px;text-align:center}
.mocklbl{position:fixed;left:96px;top:136px;z-index:9999;background:#fff3c4;border:1.5px solid #e0b600;border-radius:10px;padding:8px 12px;font:600 14px system-ui,sans-serif;color:#3a2e00;max-width:520px}`;
(async () => {
  const b = await chromium.launch();
  for (const v of ['A', 'B', 'C']) for (const view of ['slide', 'pdf']) {
    const p = await (await b.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: 2 })).newPage();
    await p.goto(`http://127.0.0.1:${port}/lessons/g3-understand-the-whole/index.html?bar=simple&layout=aplus`);
    await p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav && window.AwsajAplus && window.AwsajAplus.ready && document.getElementById('sbar')); await p.waitForTimeout(1800);
    await p.evaluate(() => window.AwsajPlayer.nav.go(5)); await p.waitForTimeout(800);
    if (view === 'pdf') { await p.evaluate(() => window.AwsajPlayer.setMode('sheet')); await p.waitForTimeout(3000); }
    await p.evaluate(([v, css, view]) => {
      const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
      const I = n => window.AwsajIcons && window.AwsajIcons.has(n) ? window.AwsajIcons.svg(n, { cls: 'lu' }) : '';
      const cs = getComputedStyle(document.documentElement), hdr = parseFloat(cs.getPropertyValue('--ap-hdr')) || 64;
      const seq = document.getElementById('seqbar');
      if (v === 'C' && seq) seq.style.display = 'none';
      window.AwsajAplus.frame(hdr, 0); const sb = v === 'C' || !seq ? 0 : (seq.offsetHeight || 44); document.getElementById('apdeck').style.bottom = sb + 'px';
      const deck = document.getElementById('apdeck'), body = document.getElementById('apBody');
      const f = document.createElement('div'); f.className = 'mfoot m' + v; deck.appendChild(f);
      const seg = `<span class="seg"><button class="${view === 'slide' ? 'on' : ''}">Slides</button><button class="${view === 'pdf' ? 'on' : ''}">PDF</button></span>`;
      const cnt = view === 'pdf' ? 'Student sheet<br>page 1 of 6' : 'I Do 2<br>slide 6 of 24';
      if (v === 'A') f.innerHTML = `<button title="Full screen">${I('maximize')}</button>${seg}<button title="Back">${I('chevron-left')}</button><span class="cnt">${cnt}</span><button class="go" title="Next">${I('chevron-right')}</button><button class="ans" title="Show answer">${I('eye')}</button><button title="More"><b style="font-size:20px;line-height:1">⋯</b></button>`;
      if (v === 'B') f.innerHTML = `<button class="nav">${I('chevron-left')}Back</button><span class="cnt" style="align-self:center">${cnt}</span><button class="nav go">Next${I('chevron-right')}</button>
        <div class="r2">${seg.replace('class="seg"', 'class="seg" style="justify-content:stretch"')}<button class="ans">${I('eye')}Show answer</button><button>${I('maximize')}Full screen</button><button><b style="font-size:20px;line-height:1">⋯</b>More</button></div>`;
      if (v === 'C') f.innerHTML = `<div class="drawer">${seg.replace('class="seg"', 'class="seg" style="grid-column:1/-1"')}<button class="ans">${I('eye')}Show answer</button><button>${I('maximize')}Full screen</button><button>${I('printer')}Print</button>
        <button>${I('plus')}Extra Practice</button><button>${I('hand')}No writing access</button><button>${I('notepad-text')}Teacher notes</button><button>${I('settings')}Settings</button><button>${I('message-square')}Feedback</button><button>${I('menu')}Lesson menu</button>
        <div class="seqmini">Lesson sequence: Unit: Fractions · lesson 3 of 12 (the timeline moves here)</div></div>
        <div class="handle"><button>${I('chevron-left')}</button><span class="cnt">${cnt}</span><button class="go">${I('chevron-right')}</button><span class="sp"></span><button aria-expanded="true">${I('chevron-down')}Tools</button></div>`;
      body.style.bottom = f.offsetHeight + 'px';
      const lbl = document.createElement('div'); lbl.className = 'mocklbl';
      lbl.textContent = { A: 'Mockup A: one compact icon row pinned at the panel foot (labels on hover and long press). The sequence timeline stays as the thin strip at the very bottom.',
        B: 'Mockup B: a 2-row grid of labelled buttons at the panel foot: Back, where you are, Next; then Slides/PDF, Show answer, Full screen, More. The sequence timeline stays as the thin strip.',
        C: 'Mockup C: Back, where you are and Next always at the foot; a "Tools" drawer (shown open) holds the rest, and the sequence timeline moves into it (no strip at the bottom).' }[v];
      document.body.appendChild(lbl);
    }, [v, CSS, view]);
    await p.waitForTimeout(900);
    await p.screenshot({ path: `${outDir}/bottommenu-${v}${view === 'pdf' ? '-pdf' : ''}.png` });
    await p.context().close();
  }
  await b.close();
})();
