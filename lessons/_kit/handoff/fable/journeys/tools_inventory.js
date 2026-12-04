#!/usr/bin/env node
/* Tools inventory: open every built tool with its catalogue example (tools_catalog.py EXISTING[k].example) on a plain
   lesson slide at 1366x768 (guide closed, default dock settings), measure it and save a thumbnail.
   node tools_inventory.js <catalog.json> <out dir> [lesson slug]
   catalog.json: {existing: [{key, name, example, ...}]} (python3 dump of tools_catalog.EXISTING; see TOOLS_INVENTORY.md).
   Output: <out>/inventory.json and <out>/thumbs/<key>.jpg (scaled to 360 px wide with ffmpeg when present). */
'use strict';
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const H = require('./lib');

(async () => {
  const [catF, outD, slug = 'g4-multiples'] = process.argv.slice(2);
  const cat = JSON.parse(fs.readFileSync(catF, 'utf8'));
  fs.mkdirSync(path.join(outD, 'thumbs'), { recursive: true });
  const srv = await H.serve(); const PW = require('/opt/node22/lib/node_modules/playwright');
  const b = await PW.chromium.launch(); const rows = [];
  for (const t of cat.existing) {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: 1 });
    await ctx.route(u => !/^https?:\/\/127\.0\.0\.1/.test(u.href), r => r.abort());
    const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/Failed to load/.test(m.text())) errs.push(m.text()); });
    await p.goto(`${srv.base}/lessons/${slug}/index.html#slides`); await p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav);
    await p.evaluate(() => { window.AwsajPlayer.guide(false); window.AwsajPlayer.nav.go(5); });
    await p.waitForTimeout(300);
    const t0 = Date.now();
    const ok = await p.evaluate(([k, cfg]) => { const T = window.AwsajPlayer.TOOLS[k]; if (!T) return false; T[1](cfg); return true; }, [t.key, t.example]).catch(e => 'error: ' + e.message);
    await p.waitForTimeout(700);
    const m = await p.evaluate(ex => {
      const P = [...document.querySelectorAll('body > .panel')].pop(), pcs = document.querySelectorAll('#manip > *').length;
      const dock = window.AwsajDock ? window.AwsajDock.state() : {};
      const st = document.getElementById('stage'), scale = +((st.style.transform.match(/scale\(([\d.]+)/) || [])[1] || 1);
      if (!P) return { window: false, pieces: pcs, dock, scale };
      const r = P.getBoundingClientRect(), b2 = P.querySelector('.pb2'), x = P.querySelector('.ph .x').getBoundingClientRect();
      const text = P.innerText.replace(/\s+/g, ' ');
      const vals = []; for (const k of ['n', 'value', 'digits', 'count', 'whole', 'time', 'price', 'num', 'den', 'a', 'b', 'from', 'to']) if (ex[k] != null && typeof ex[k] !== 'object') vals.push(String(ex[k]));
      const btns = [...P.querySelectorAll('.pb2 button')].filter(b => b.offsetParent);
      const below = btns.filter(b => b.getBoundingClientRect().bottom > b2.getBoundingClientRect().bottom + 2).length;
      return { window: true, pieces: pcs, dock, scale, title: P.querySelector('.pt').textContent, rect: [r.left, r.top, r.width, r.height].map(Math.round),
        inView: r.left >= 0 && r.top >= 0 && r.right <= innerWidth && r.bottom <= innerHeight - 60, docked: P.dataset.docked === '1',
        innerV: b2.scrollHeight > b2.clientHeight + 4, innerH: b2.scrollWidth > b2.clientWidth + 4, xSize: Math.round(Math.min(x.width, x.height)),
        settings: !!P.querySelector('details.tk-set'), buttons: btns.length, buttonsBelowFold: below,
        minBtn: btns.length ? Math.round(Math.min(...btns.map(b => Math.min(b.getBoundingClientRect().width, b.getBoundingClientRect().height)))) : null,
        hidden: P.querySelectorAll('.tk-hq:not(.on), .tk-q').length, valsMissing: vals.filter(v => !text.replace(/,/g, '').includes(v.replace(/,/g, ''))) };
    }, t.example || {});
    const f = path.join(outD, 'thumbs', t.key + '.jpg');
    try {
      const clip = m.window ? { x: Math.max(0, m.rect[0]), y: Math.max(0, m.rect[1]), width: Math.min(1366 - Math.max(0, m.rect[0]), m.rect[2]), height: Math.min(768 - Math.max(0, m.rect[1]), m.rect[3]) } : undefined;
      await p.screenshot({ path: f, type: 'jpeg', quality: 70, clip });
      if (H.hasFfmpeg()) { const tmp = f + '.s.jpg'; execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', f, '-vf', 'scale=360:-2', '-q:v', '5', tmp]); fs.renameSync(tmp, f); }
    } catch (e) { }
    rows.push(Object.assign({ key: t.key, name: t.name, file: t.file, grades: t.grades, variant_of: t.variant_of, example: t.example, opened: ok, ms: Date.now() - t0, errors: errs }, m));
    console.log(t.key, m.window ? `window ${m.rect} docked=${m.docked} innerV=${m.innerV} x=${m.xSize}` : `pieces ${m.pieces}`, errs.length ? 'ERR ' + errs[0] : '');
    await ctx.close();
  }
  fs.writeFileSync(path.join(outD, 'inventory.json'), JSON.stringify(rows, null, 1));
  await b.close(); srv.close();
})();
