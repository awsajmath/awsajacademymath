// Opens every Best tool of a lesson in the real player, plays its Show me to the end (every part) and hands back what it said.
// Used by tool_check.js. The player runs in a headless browser from a small server on this computer; nothing outside is asked.
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = require('path').resolve(__dirname,'../../../..'), OVER = process.env.OVER || ROOT;   // OVER: a helper's own copy of lessons/player, read first
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.pdf': 'application/pdf', '.woff2': 'font/woff2' };

function serve() {
  return new Promise(ok => {
    const s = http.createServer((q, r) => {
      const f = path.normalize(path.join(ROOT, decodeURIComponent(q.url.split('?')[0])));
      if (f !== ROOT && !f.startsWith(ROOT + path.sep)) { r.writeHead(403); return r.end(); }
      const o = f.replace(ROOT, OVER); fs.readFile(OVER !== ROOT && fs.existsSync(o) ? o : f, (e, b) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(b); });
    });
    s.listen(0, '127.0.0.1', () => ok({ port: s.address().port, close: () => s.close() }));
  });
}

// runs in the page: one problem -> { q, label, text, key, mark, tools: [{ at, k, cfg, k2, parts: [[words of each step]], eq }] }
async function readProblem(q) { const want = window.__want[q] || (window.__want._all && (!q.startsWith('mastery') || window.__want._m[q]) ? window.__want._all : null); if (!want) return null; const SHOT = window.__shot;
  const P = AwsajPlayer, TK = AwsajTK, toc = typeof AwsajNav.toc === 'function' ? AwsajNav.toc() : AwsajNav.toc, wait = ms => new Promise(r => setTimeout(r, ms));
  const it = toc.flatMap(t => t.items).find(i => i.key === q && i.slide != null);
  if (!it) return null;
  P.nav.go(it.slide, it.pick != null ? it.pick : -1);
  let cp = null;
  for (let i = 0; i < 25; i++) { await wait(40); cp = P.currentProblem(); if (cp && cp.key === q && i > 1) break; }
  if (q.startsWith('mchart')) return null;
  const row = document.querySelector('#guideBody > .gbest-top[data-best], #guide > .gbest-top[data-best]');
  const el = TK.probEl(), key = el ? [...el.querySelectorAll('.answer, .ylist .a, .wansv')].map(x => TK.textOf(x, true)).join(' ').replace(/^\s*Answer\s*:?/i, '').trim() : '';
  const o = { q, label: it.label, at: cp && cp.key, text: TK.textOf(el), words: TK.textOf(el, false, true), key, tools: [] };
  if (!row || row.dataset.src === 'tools') return Object.assign(o, { norow: 1 });
  o.mark = P.rowMark(row.dataset.best || '');
  if (window.awsajSame && await window.awsajSame(q, o.words, o.key, o.mark, o.label)) return Object.assign(o, { same: 1 });
  const words = h => {
    const d = document.createElement('div'); d.innerHTML = String(h || ''); d.querySelectorAll('svg, style').forEach(x => x.remove()); d.querySelectorAll('br').forEach(x => x.replaceWith(' '));
    d.querySelectorAll('.fr, .frac, .sfrac').forEach(f => { const c = [...f.children].map(x => x.textContent.trim()).filter(Boolean); if (c.length >= 2) f.textContent = ' ' + c[0] + '/' + c[c.length - 1] + ' '; });
    d.querySelectorAll('span, b, p, div').forEach(x => x.after(' '));
    return d.textContent.replace(/\s+/g, ' ').trim();
  };
  const B = P.bestParse(row, true); if (window.__cand) { const have = B.list.map(c => c.k); B.list = Object.keys(TK.defs).filter(k => P.TOOLS[k] && !have.includes(k)).map(k => ({ k })); B.at = B.list.map((c, i) => i); o.have = have; } if (window.__try) { if (!window.__try[q]) return null; o.now = B.list.map(c => c); B.list = window.__try[q]; B.at = B.list.map((c, i) => i); }
  for (let j = 0; j < (window.__cand || window.__try ? B.list.length : Math.min(3, B.list.length)); j++) {
    const cfg = B.list[j], z = { at: B.at[j], k: cfg.k, name: P.TOOLS[cfg.k] ? P.TOOLS[cfg.k][0] : cfg.k, cfg };
    if (!want.includes('*') && !want.includes(cfg.k)) continue;
    o.tools.push(z);
    if (!P.TOOLS[cfg.k] || !TK.defs[cfg.k]) { z.none = P.TOOLS[cfg.k] ? 'another kind of tool' : 'coming soon'; continue; }
    const h = document.createElement('div'); h.style.cssText = 'width:660px;height:560px;position:fixed;left:-9999px;top:0;contain:strict'; if (SHOT) { h.style.cssText = 'width:760px;height:600px;position:fixed;left:0;top:0;z-index:2147483647;background:#fff;visibility:visible!important'; h.className = '__shot'; }; document.body.appendChild(h);
    try {
      const T0 = performance.now(); const t = TK.mount(cfg.k, h, JSON.parse(JSON.stringify(cfg)), {}), live = () => TK.live().find(x => h.contains(x.root)) || t, n = (live().parts || [0]).length;
      z.ms = Math.round(performance.now() - T0); z.k2 = live().key; z.parts = []; if (window.__moreQ && !o.Q) { try { o.Q = __moreQ(live()); } catch (e) { o.Q = String(e); } } z.more = !!(live().loaded && live().loaded._more || live().parts && live().parts.some(x => x.c && x.c._more));
      for (let i = 0; i < n; i++) {
        if (i) { const b = h.querySelector(`[data-dm=part][data-i="${i}"]`); if (!b) break; b.click(); }
        const d = live().dplan; let eq = ''; try { eq = d && typeof d.eq === 'function' ? words(d.eq(true)) : ''; } catch (e) { eq = ''; }
        if (SHOT && d) { for (let g = 0; g < 14; g++) { await wait(60); await window.__snap({ q, k: cfg.k, part: i, step: g + 1, of: d.steps.length }); const nx = h.querySelector('[data-dm="next"]'); if (!nx) break; nx.click(); } }
        z.parts.push(d ? { steps: d.steps.map(s => words(s.say)), eq } : null);
      }
      if (!z.parts[0]) { z.none = 'no Show me'; delete z.parts; }
    } catch (e) { z.err = String(e).slice(0, 200); }
    TK.live().forEach(c => { try { if (h.contains(c.root)) c.destroy(); } catch (e) { /* gone already */ } }); h.remove();
  }
  return o;
}

// lessons -> each(slug, { problems, errors } or { fail }) as they are done; stop() true ends early
// why(slug, text): each part a tool could not work (tool_fix.js --why)
// same(slug, { q, label, words, key, said, mark }) true: this problem was checked before and is unchanged, its tools are not played again
async function openLessons(slugs, each, opt = {}) {
  const { chromium } = require('playwright'), srv = await serve(), b = await chromium.launch(), Q = slugs.slice();
  const one = async () => {
    while (Q.length && !(opt.stop && opt.stop())) {
      const slug = Q.shift(); let res = null;
      for (let go = 0; go < 2 && !(res && !res.fail); go++) {
        const x = await b.newContext({ deviceScaleFactor: opt.scale || 1, viewport: { width: 1366, height: 768 }, serviceWorkers: 'block', reducedMotion: 'reduce' }), errors = [];
        try {
          const p = await x.newPage(); p.setDefaultTimeout(60000); p.on('pageerror', e => errors.push(String(e).slice(0, 160)));
          await p.addInitScript(`window.AWSAJ_ASK_OFF = true; window.__minD = ${process.env.FAST ? 15 : 60};`);
          if (opt.why) {
            p.on('console', m => { if (m.text().startsWith('WHY ')) opt.why(slug, m.text().slice(4)); });
            await p.route(/\/tk\/tk\.js/, r => r.fulfill({ contentType: 'text/javascript', body: fs.readFileSync(path.join(OVER, 'lessons/player/tk/tk.js'), 'utf8').replace("      if (!r) return null;\n      o.c", `      if (!r) { const T = (o.set || []).concat([as, raw, {}]).map(c => { const q = planIn(ctx, o, Object.assign({ k: ctx.key }, c)); return q ? [planHas(q.p, o) ? '' : 'a number is missing', o.own || planTrue(q.p) ? '' : 'a sum is false', planForm(q.p, o) ? '' : 'a decimal in a fraction part', planShows(q.p, o) ? '' : 'another sum'].filter(Boolean).join(', ') + ': ' + planText(q.p).slice(0, 300) : 'no plan'; }); console.log('WHY ' + probKey() + ' ' + ctx.key + ' part "' + o.x + '" needs ' + o.n.concat(o.v) + '\\n      ' + [...new Set(T)].join('\\n      ')); return null; }\n      o.c`) }));
          }
          await p.route(/\/tk\/tk\.js/, r => r.fulfill({ contentType: 'text/javascript', body: fs.readFileSync(path.join(OVER, 'lessons/player/tk/tk.js'), 'utf8').replace('  const moreQ =', '  window.__moreQ = ctx => moreQ(ctx, probEl());\n  const moreQ =') }));
          await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
          if (process.env.FAST) await p.route(/\/tk\/(?:shapes3d|jug|scale|m_[a-z_]+|matchline|mixedfrac|multchart|numbertrack|numcards|objects|ordercards[a-z_]*|paperfold|patternblocks|patternmaker|pb_arrowcards|pb_partmat|pb_sharemat|picturegraph[a-z_]*|piegraph|placescene|position|quadgrid|roman|ruler|ruletable|sortcircles|sorter|symmetry[a-z_]*|tally|tangram[a-z_]*|tenframe|thermometer[a-z_]*|timeline|timer|turns|unitmeasure|uscoins|volume|walkedge|lineplot|barmodel[a-z_]*|storymat|rekenrek|clock[a-z_]*|geoboard[a-z_]*)\.js/, r => r.fulfill({ status: 200, contentType: 'text/javascript', body: '' }));
          // parts of the player that have no say in a tool, and take a third of the time
          await p.route(/\/player\/(?:guide3|coach|simplebar|panelfb|tips|stationtimer|partbar|seqbar|looks|framefix|fullscreen-link)\.js/, r => r.fulfill({ status: 200, contentType: 'text/javascript', body: '' }));
          await p.addInitScript(() => { document.addEventListener('DOMContentLoaded', () => { const s = document.createElement('style'); s.textContent = 'body, body *{visibility:hidden!important} .__shot, .__shot *{visibility:visible!important}'; document.head.appendChild(s); }); });
          await p.goto(`http://127.0.0.1:${srv.port}/lessons/${slug}/index.html?layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
          const t1 = Date.now(); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready); const t2 = Date.now();
          // the tools' files load when the first tool opens
          await p.evaluate(async () => {
            try { AwsajPlayer.guide(true); } catch (e) { /* open already */ }
            for (let i = 0, was = 0, same = 0; i < 300 && same < 8; i++) {
              const n = window.AwsajTK ? Object.keys(AwsajTK.defs).length : 0; same = n > (window.__minD || 60) && n === was ? same + 1 : 0; was = n;
              if (i % 40 === 20 && !same) { const g = document.querySelector('.gbest-top[data-best] .gbb'); if (g) g.click(); }
              await new Promise(r => setTimeout(r, 100));
            }
            if (window.AwsajToolsLoad) await window.AwsajToolsLoad();      // a lesson's tools come after the lesson (player/tk/later.js)
            try { AwsajPlayer.closeTools(); } catch (e) { /* none open */ }
          });
          await p.evaluate(w => { window.__want = w; }, opt.want[slug]);
          if (opt.trys) await p.evaluate(t => { window.__try = t; }, opt.trys[slug]); if (process.env.CAND) await p.evaluate(() => { window.__cand = 1; }); if (opt.shot) { await p.exposeFunction('__snap', async i => { await opt.shot(slug, i, await p.screenshot({ type: 'jpeg', quality: 80, clip: { x: 0, y: 0, width: 760, height: 600 } })); }); await p.evaluate(() => { window.__shot = 1; }); }
          if (process.env.TIME) console.log(slug, 'ready', t2 - t1, 'tools', Date.now() - t2);
          const keys = await p.evaluate(() => [...new Set((typeof AwsajNav.toc === 'function' ? AwsajNav.toc() : AwsajNav.toc).flatMap(t => t.items).filter(i => i.key && i.slide != null).map(i => i.key))]);
          const problems = [], says = (() => { try { return JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons', 'steps-write', slug + '.json'), 'utf8')); } catch (e) { return {}; } })();
          if (opt.same) await p.exposeFunction('awsajSame', (q, words, key, mark, label) => !!opt.same(slug, { q, label, words, key, said: (says[q] && says[q].answer) || '', mark }));
          for (const q of keys) { const r = await p.evaluate(readProblem, q); if (!r) continue; r.said = (says[q] && says[q].answer) || ''; problems.push(r); }
          res = { problems, errors };
        } catch (e) { res = { fail: String(e).slice(0, 200), errors }; }
        await x.close().catch(() => {});
      }
      await each(slug, res);
    }
  };
  await Promise.all(Array.from({ length: Math.min(opt.workers || 8, slugs.length) }, one));
  await b.close(); srv.close();
}
module.exports = { openLessons, ROOT };
