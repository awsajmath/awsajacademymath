// Small pictures in big boxes (Tim, 6 Dec): on every slide with problem boxes (warm-up, check, exit, answers) and every
// one-problem slide, the problem's picture against its box. A hit: the picture covers under 45% of the box (the box's
// content area: under its badge and label) while the box has room (everything in it together covers under 75%, and the
// biggest picture is under 85% of the box's width and of its height: it could still grow).
//   node picfill_audit.js PORT [out.jsonl] [--only=regex] [--jobs=6]      (A+ layout, 1366 x 768)
// Prints the boxes checked and the hits, by kind.
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const args = process.argv.slice(2), PORT = +args[0], OUT = args.find(a => /\.jsonl$/.test(a));
const ONLY = (args.find(a => a.startsWith('--only=')) || '').slice(7), JOBS = +((args.find(a => a.startsWith('--jobs=')) || '--jobs=6').slice(7));
const ROOT = path.resolve(__dirname, '../../../../..');
const slugs = fs.readdirSync(path.join(ROOT, 'lessons')).filter(s => /^(pk|k|g\d)-/.test(s) && fs.existsSync(path.join(ROOT, 'lessons', s, 'index.html')) && (!ONLY || new RegExp(ONLY).test(s))).sort();
(async () => {
  const b = await chromium.launch(); const rows = [];
  let boxes = 0;
  const work = async () => {
    const p = await (await b.newContext({ viewport: { width: 1366, height: 768 } })).newPage();
    while (slugs.length) {
      const slug = slugs.shift();
      try {
        await p.goto(`http://127.0.0.1:${PORT}/lessons/${slug}/index.html?layout=aplus`);
        await p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav, null, { timeout: 20000 }); await p.waitForTimeout(1200);
        const n = await p.evaluate(() => window.AwsajPlayer.slides.length);
        for (let i = 0; i < n; i++) {
          const has = await p.evaluate(i => { const s = window.AwsajPlayer.slides[i]; return !!s.querySelector('svg, img') && s.dataset.sec !== 'Title'; }, i);
          if (!has) continue;
          await p.evaluate(i => window.AwsajPlayer.nav.go(i), i); await p.waitForTimeout(250);
          const r = await p.evaluate(() => {
            const sec = document.querySelector('#stage section.on'); if (!sec) return [];
            const ink = (el) => { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
              el.querySelectorAll('*').forEach(e => { if (e.closest('svg') && e.tagName.toLowerCase() !== 'svg') return; if (e.closest('.pm, .badge, .wtag, template, .answer')) return;
                const r = e.getBoundingClientRect(); if (!r.width || !r.height) return; const cs = getComputedStyle(e); if (cs.visibility === 'hidden') return;
                if (e.children.length && !/^(svg|img)$/i.test(e.tagName) && !(e.childNodes.length && [...e.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim()))) return;
                x0 = Math.min(x0, r.left); y0 = Math.min(y0, r.top); x1 = Math.max(x1, r.right); y1 = Math.max(y1, r.bottom); });
              return x1 > x0 ? (x1 - x0) * (y1 - y0) : 0; };
            const cells = [...sec.querySelectorAll('.w4grid > .wcell, .agrid > .acell, .cgrid > .ccell, .egrid > .ecell')];
            const list = cells.length ? cells.map(c => ({ c, kind: 'box', area: c.querySelector(':scope > .fillarea') || c })) : (sec.querySelector('.fillarea') && !sec.classList.contains('filllist') ? [{ c: sec, kind: 'slide', area: sec.querySelector('.fillarea') }] : []);
            return list.map(({ c, kind, area }) => {
              const pics = [...area.querySelectorAll('svg, img')].filter(e => !e.parentElement.closest('svg') && !e.closest('.pm, .badge, button, .lu')).map(e => e.getBoundingClientRect()).filter(r => r.width > 12 && r.height > 12);
              if (!pics.length) return null;
              const A = area.getBoundingClientRect(), aa = A.width * A.height; if (!aa) return null;
              const pa = pics.reduce((s, r) => s + r.width * r.height, 0), ca = ink(area), big = pics.reduce((m, r) => r.width * r.height > m.width * m.height ? r : m);
              return { kind, sec: sec.dataset.sec, pic: +(pa / aa).toFixed(3), content: +(ca / aa).toFixed(3), pw: +(big.width / A.width).toFixed(2), ph: +(big.height / A.height).toFixed(2), text: (c.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 50) };
            }).filter(Boolean);
          });
          r.forEach(x => { boxes++; if (x.pic < 0.45 && x.content < 0.75 && x.pw < 0.85 && x.ph < 0.85) rows.push(Object.assign({ slug, slide: i + 1 }, x)); });
        }
      } catch (e) { rows.push({ slug, err: String(e).slice(0, 80) }); }
    }
    await p.context().close();
  };
  await Promise.all(Array.from({ length: JOBS }, work));
  await b.close();
  const hits = rows.filter(r => !r.err), by = {};
  hits.forEach(r => { const k = r.kind + ' ' + r.sec; by[k] = (by[k] || 0) + 1; });
  console.log(`picfill: ${boxes} boxes with a picture; small picture in a box with room (picture < 45%, content < 75%, picture < 85% of width and height): ${hits.length}; errors ${rows.length - hits.length}`);
  Object.entries(by).sort((a, b) => b[1] - a[1]).forEach(([k, v]) => console.log(`  ${k}: ${v}`));
  if (OUT) fs.writeFileSync(OUT, rows.map(r => JSON.stringify(r)).join('\n') + '\n');
})();
