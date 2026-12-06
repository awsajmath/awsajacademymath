// Mockups of the lesson sequence dots, drawn on the real lesson screen (A+ layout, simple bar, part bar).
// Run: python3 -m http.server 8881 (repo root), then NODE_PATH=$(npm root -g) node handoff/sequence-dots/mock.js 8881
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8881;
const URL = `http://localhost:${PORT}/lessons/g2-partition-a-rectangle-into-rows-and-columns-of-squares/index.html?layout=aplus&bar=simple`;
const OUT = __dirname;

// Unit "Shape" (Grade 2), lesson 4 of 9, then the next unit. k: s = strand assessment, pre, l = lesson, post
const SEQ = [
  { k: 's', t: 'Strand assessment Form A', u: 'Shape' }, { k: 'pre', t: 'Unit pre-assessment', u: 'Shape' },
  { k: 'l', t: 'Sort 2D shapes', u: 'Shape', d: 1 }, { k: 'l', t: 'Count sides on 2D shapes', u: 'Shape', d: 1 },
  { k: 'l', t: 'Equal and unequal parts', u: 'Shape', d: 1 }, { k: 'l', t: 'Partition a rectangle into rows and columns of squares', u: 'Shape', now: 1 },
  { k: 'l', t: 'Understand the whole', u: 'Shape' }, { k: 'l', t: 'Halves and quarters', u: 'Shape' },
  { k: 'l', t: 'Thirds', u: 'Shape' }, { k: 'l', t: 'Compose shapes', u: 'Shape' }, { k: 'l', t: 'Shape problems', u: 'Shape' },
  { k: 'post', t: 'Unit post-assessment · STOP', u: 'Shape' },
  { k: 'pre', t: 'Unit pre-assessment', u: 'Fractions', n: 1 }, { k: 'l', t: 'Unit fractions', u: 'Fractions', n: 1 },
  { k: 'l', t: 'Non-unit fractions', u: 'Fractions', n: 1 }, { k: 'l', t: 'Fractions of a set', u: 'Fractions', n: 1 }];

const CSS = `
.sq{font-family:Lexend,'Segoe UI',system-ui,sans-serif;color:#1b1b1f}
.sq-row{display:flex;align-items:center;gap:10px;background:#fff;box-sizing:border-box}
.sq-track{display:flex;align-items:center;gap:5px;flex-wrap:nowrap}
.sq-unit{display:flex;align-items:center;gap:5px;padding:4px 10px;border-radius:999px;background:#eef6ec}
.sq-unit.n{background:#e8f0fb}
.sq-ul{font:700 12px/1 Lexend,sans-serif;color:#2E7D32;white-space:nowrap;margin-right:2px}
.sq-unit.n .sq-ul{color:#1F5FA8}
.sq-d{width:12px;height:12px;border-radius:50%;border:2px solid #2E7D32;background:#fff;box-sizing:border-box;flex:none}
.sq-d.f{background:#2E7D32}
.sq-d.c{width:17px;height:17px;background:#2E7D32;box-shadow:0 0 0 2px #fff,0 0 0 4px #2E7D32}
.sq-unit.n .sq-d{border-color:#1F5FA8}
.sq-a{width:12px;height:12px;transform:rotate(45deg);border-radius:2px;flex:none;margin:0 2px}
.sq-a.s{background:#6B4FBB}.sq-a.pre{background:#2E7D32}.sq-a.post{background:#C0392B}
.sq-unit.n .sq-a.pre{background:#1F5FA8}
.sq-btn{display:inline-flex;align-items:center;gap:6px;height:40px;padding:0 12px;border-radius:12px;border:2px solid #d4d6dc;background:#fff;font:700 13px Lexend,sans-serif;color:#1b1b1f;white-space:nowrap;box-sizing:border-box}
.sq-btn small{display:block;font:500 11px system-ui,sans-serif;color:#666}
.sq-btn.next{background:#1F5FA8;border-color:#1F5FA8;color:#fff}.sq-btn.next small{color:#dfe9f7}
.sq-lab{writing-mode:vertical-rl;transform:rotate(180deg);font:800 9px/1 system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#fff;background:#2E7D32;align-self:stretch;display:flex;align-items:center;justify-content:center;padding:0 4px;border-radius:0 8px 8px 0}
.sq-tip{position:fixed;z-index:99999;background:#1b1b1f;color:#fff;border-radius:10px;padding:8px 12px;font:13px/1.4 Lexend,sans-serif;box-shadow:0 6px 16px #0004;max-width:260px}
.sq-tip b{color:#ffd54f;display:block}
.sq-tip:after{content:'';position:absolute;left:var(--ax,20px);top:-7px;border:7px solid transparent;border-top:0;border-bottom-color:#1b1b1f}
.sq-tip.up:after{top:auto;bottom:-7px;border-bottom:0;border-top:7px solid #1b1b1f}
.sq-gap{width:2px;height:22px;border-left:2px dashed #b8b2a6;margin:0 3px;flex:none}
.sq-key{display:flex;gap:14px;font:12px Lexend,sans-serif;color:#555;align-items:center}
.sq-key span{display:inline-flex;align-items:center;gap:5px}
.sq-chip{display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 12px;border-radius:999px;border:2px solid #2E7D32;background:#eef6ec;color:#1b5e20;font:700 13px Lexend,sans-serif;white-space:nowrap}
.sq-panel{position:fixed;z-index:9999;background:#fff;border:1px solid #d4d6dc;border-radius:14px;box-shadow:0 10px 30px #0003;padding:12px 14px;font:13px Lexend,sans-serif;width:330px}
.sq-panel h4{margin:0 0 8px;font:800 14px Lexend,sans-serif}
.sq-li{display:flex;align-items:center;gap:10px;padding:5px 6px;border-radius:8px}
.sq-li.now{background:#eef6ec;font-weight:700}
.sq-li.dim{color:#888}
.sq-li .sq-d,.sq-li .sq-a{margin-left:2px}
.sq-sep{border-top:2px dashed #b8b2a6;margin:8px 0 6px;padding-top:6px;color:#1F5FA8;font-weight:800}
`;

function dots(seq, opts = {}) {
  let html = '', cur = null;
  seq.forEach((s, i) => {
    if (s.u !== cur) { if (cur) html += '</span>' + (opts.gap ? '<i class="sq-gap"></i>' : '');
      cur = s.u; html += `<span class="sq-unit${s.n ? ' n' : ''}"><span class="sq-ul">${opts.unitLab === false ? '' : (s.n ? 'Next: ' : 'Unit: ') + s.u}</span>`; }
    const id = `sqi${i}`;
    html += s.k === 'l' ? `<i id="${id}" class="sq-d${s.d ? ' f' : ''}${s.now ? ' c' : ''}"></i>` : `<i id="${id}" class="sq-a ${s.k}"></i>`;
  });
  return html + '</span>';
}

(async () => {
  const b = await chromium.launch();
  const shots = [];
  for (const v of ['A', 'B', 'C', 'D']) {
    const p = await b.newPage({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: 2 });
    await p.goto(URL); await p.waitForTimeout(3500);
    await p.evaluate(() => window.AwsajPlayer && AwsajPlayer.nav.go(9)); await p.waitForTimeout(1500);
    await p.addStyleTag({ content: CSS });
    await p.evaluate(({ v, SEQ, dotsSrc }) => {
      const dots = eval('(' + dotsSrc + ')');
      const add = (html, css) => { const d = document.createElement('div'); d.className = 'sq'; d.innerHTML = html; if (css) d.style.cssText = css; document.body.appendChild(d); return d; };
      const tip = (id, html, up, ax) => { const t = document.getElementById(id).getBoundingClientRect();
        const d = add(`<div class="sq-tip${up ? ' up' : ''}" style="--ax:${ax || 20}px">${html}</div>`).firstChild;
        const w = 250; d.style.left = (t.left + t.width / 2 - (ax || 20) - 7) + 'px';
        if (up) { d.style.top = (t.top - 12) + 'px'; d.style.transform = 'translateY(-100%)'; } else d.style.top = (t.bottom + 10) + 'px'; };
      const shift = (px, sel) => sel.forEach(s => document.querySelectorAll(s).forEach(e => { e.style.transform = `translateY(${px}px)`; }));
      const next = '<span class="sq-btn next">Next lesson ›<small>Understand the whole</small></span>';
      const prev = '<span class="sq-btn">‹ Prev<small>Equal and unequal parts</small></span>';
      if (v === 'A') {        // a row above the part bar
        shift(52, ['#coachRow', '#wrap', '#apZones']);
        add(`<div class="sq-row" style="height:52px;padding:0 10px 0 0;border-bottom:1px solid #e3e5ea"><span class="sq-lab">Sequence</span>${prev}
          <div class="sq-track" style="flex:1;justify-content:center">${dots(SEQ, { gap: 1 })}</div>${next}</div>`, 'position:fixed;left:0;right:0;top:64px;z-index:9000');
        tip('sqi6', '<b>Lesson 5 of 9 · next</b>Understand the whole<br>Unit: Shape · 2.G.A.3', false, 24);
      }
      if (v === 'B') {        // a thin timeline under the bottom bar
        shift(-50, ['#sbBar', '.sb-bar', '#simplebar', '#apDock', '#dock']);
        const bars = [...document.querySelectorAll('body > *')].filter(e => { const r = e.getBoundingClientRect(); return r.top > 660 && r.height > 40 && r.width > 900; });
        bars.forEach(e => { e.style.transform = 'translateY(-50px)'; });
        add(`<div class="sq-row" style="height:50px;padding:0 10px;border-top:1px solid #e3e5ea;gap:8px"><span class="sq-btn" style="height:34px;padding:0 10px">‹</span>
          <div class="sq-track" style="flex:1;gap:8px">${dots([{ k: 'pre', t: '', u: 'Place value' }, { k: 'l', u: 'Place value', d: 1 }, { k: 'l', u: 'Place value', d: 1 }, { k: 'l', u: 'Place value', d: 1 }, { k: 'post', u: 'Place value' }].concat(SEQ, [{ k: 'post', u: 'Fractions', n: 1 }, { k: 'l', u: 'Length', n: 1 }, { k: 'l', u: 'Length', n: 1 }]), { gap: 0 })}</div>
          <span class="sq-btn next" style="height:34px;padding:0 10px">›</span></div>`, 'position:fixed;left:0;right:0;bottom:0;z-index:9000');
        tip('sqi16', '<b>Unit post-assessment · STOP</b>End of Unit: Shape. Give it before the next unit.', true, 24);
      }
      if (v === 'C') {        // in the title bar: Prev / Next beside the title, this unit's dots under it
        const t = document.querySelector('#aphdr .ttl'); const tb = t.getBoundingClientRect();
        add(`<div style="display:flex;align-items:center;justify-content:center;gap:10px;height:64px;background:#fff">
          <span class="sq-btn" style="height:36px">‹ Prev</span>
          <div style="text-align:center"><div style="font:700 19px Lexend,sans-serif">Partition a rectangle into rows and columns of squares</div>
          <div class="sq-track" style="justify-content:center;margin-top:4px;gap:4px"><span class="sq-chip" style="height:22px;font-size:11px;padding:0 8px">Shape · Lesson 4 of 9</span>${dots(SEQ.slice(1, 12), { unitLab: false }).replace('sq-unit', 'sq-unit" style="padding:2px 6px')}<span style="font:12px Lexend;color:#777">then Fractions ›</span></div></div>
          <span class="sq-btn next" style="height:36px">Next ›</span></div>`, `position:fixed;top:0;left:${tb.left - 40}px;width:${tb.width + 120}px;z-index:9000`);
        tip('sqi3', '<b>Lesson 3 of 9 · done</b>Equal and unequal parts<br>2.G.A.3', false, 20);
      }
      if (v === 'D') {        // a chip in the top bar opens a sequence list, like the Guide
        const t = document.querySelector('#aphdr .ttl'); const tb = t.getBoundingClientRect();
        add(`<div style="display:flex;align-items:center;gap:8px;height:64px;background:#fff">
          <span class="sq-btn" style="height:40px">‹ Prev</span><span class="sq-chip">Shape · Lesson 4 of 9 ▾</span>
          <div style="font:700 17px Lexend,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:330px">Partition a rectangle into rows and…</div>
          <span class="sq-btn next" style="height:40px">Next ›</span></div>`, `position:fixed;top:0;left:${tb.left - 60}px;width:${tb.width + 60}px;z-index:9000`);
        const li = s => `<div class="sq-li${s.now ? ' now' : ''}${s.d ? ' dim' : ''}">${s.k === 'l' ? `<i class="sq-d${s.d ? ' f' : ''}${s.now ? ' c' : ''}"></i>` : `<i class="sq-a ${s.k}"></i>`}<span${s.k === 'post' ? ' style="color:#C0392B;font-weight:800"' : ''}>${s.t}</span></div>`;
        add(`<div class="sq-panel" style="left:${tb.left - 10}px;top:62px"><h4>Grade level pathway · Grade 2</h4>
          ${SEQ.filter(s => !s.n).map(li).join('')}<div class="sq-sep">Next unit: Fractions</div>${SEQ.filter(s => s.n).slice(0, 3).map(li).join('').replace(/#2E7D32/g, '#1F5FA8')}</div>`);
      }
    }, { v, SEQ, dotsSrc: dots.toString() });
    await p.waitForTimeout(300);
    const f = `${OUT}/mock-${v}.png`; await p.screenshot({ path: f }); shots.push(f); await p.close();
  }
  await b.close(); console.log(shots.join('\n'));
})();
