// Opens every Best tool of a lesson in the real player, plays its Show me to the end (every part) and hands back what it said.
// Used by tool_check.js. The player runs in a headless browser from a small server on this computer; nothing outside is asked.
require('./handoff/team/tests/teacher_view.js');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..', '..');
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.pdf': 'application/pdf', '.woff2': 'font/woff2' };

function serve() {
  return new Promise(ok => {
    const s = http.createServer((q, r) => {
      const f = path.normalize(path.join(ROOT, decodeURIComponent(q.url.split('?')[0])));
      if (f !== ROOT && !f.startsWith(ROOT + path.sep)) { r.writeHead(403); return r.end(); }
      fs.readFile(f, (e, b) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(b); });
    });
    s.listen(0, '127.0.0.1', () => ok({ port: s.address().port, close: () => s.close() }));
  });
}

// runs in the page: one problem -> { q, label, text, key, mark, tools: [{ at, k, cfg, k2, parts: [[words of each step]], eq }] }
async function readProblem(q) {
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
  o.xmark = AwsajTKextra(row, q).map(c => P.extraMark(c)).join(' ');
  // unchanged since the last check: 1 its Best tools, 2 its other tools, 3 both
  const sm = window.awsajSame ? +await window.awsajSame(q, o.words, o.key, o.mark, o.label, o.xmark) : 0;
  if (sm) { o.same = sm; if (sm === 3) return o; }
  const words = h => {
    const d = document.createElement('div'); d.innerHTML = String(h || ''); d.querySelectorAll('svg, style').forEach(x => x.remove()); d.querySelectorAll('br').forEach(x => x.replaceWith(' '));
    d.querySelectorAll('.fr, .frac, .sfrac').forEach(f => { const c = [...f.children].map(x => x.textContent.trim()).filter(Boolean); if (c.length >= 2) f.textContent = ' ' + c[0] + '/' + c[c.length - 1] + ' '; });
    d.querySelectorAll('span, b, p, div').forEach(x => x.after(' '));
    return d.textContent.replace(/\s+/g, ' ').trim();
  };
  // a set-up that opens here with no steps can still get them from the player's own way in: tap it and read what opens
  const tapped = async z => {
    try {
      TK.live().forEach(c => { try { c.destroy(); } catch (e) { /* gone already */ } }); P.TOOLS[z.k][1](JSON.parse(JSON.stringify(z.cfg)));
      let c = null; for (let i = 0; i < 15 && !(c && c.dplan); i++) { await wait(40); c = TK.live()[0]; }
      if (!c || !c.dplan) return;
      const n = (c.parts || [0]).length, root = c.root; z.k2 = c.key; z.parts = [];
      for (let i = 0; i < n; i++) {
        if (i) { const b = root.querySelector(`[data-dm=part][data-i="${i}"]`); if (!b) break; b.click(); }
        const d = (TK.live().find(x => root.contains(x.root)) || c).dplan; let eq = ''; try { eq = d && typeof d.eq === 'function' ? words(d.eq(true)) : ''; } catch (e) { eq = ''; }
        z.parts.push(d ? { steps: d.steps.map(s => words(s.say)), eq } : null);
      }
      delete z.none; z.tap = 1;
    } catch (e) { /* it stays without */ } finally { try { P.closeTools(); } catch (e) { /* none open */ } }
  };
  // after the first three: the other tools of the teacher notes, numbered on in the same row (guide3.js joinTools)
  const B = P.bestParse(row, true), X = AwsajTKextra(row, q); B.list = B.list.slice(0, 3); B.at = B.at.slice(0, 3);
  X.forEach(c => { B.list.push(c); B.at.push(P.extraMark(c)); });
  for (let j = 0; j < B.list.length; j++) {
    if (sm & (/^x/.test(B.at[j]) ? 2 : 1)) continue;
    const cfg = B.list[j], z = { at: B.at[j], k: cfg.k, name: P.TOOLS[cfg.k] ? P.TOOLS[cfg.k][0] : cfg.k, cfg };
    o.tools.push(z);
    if (!P.TOOLS[cfg.k] || !TK.defs[cfg.k]) { z.none = P.TOOLS[cfg.k] ? 'another kind of tool' : 'coming soon'; continue; }
    const h = document.createElement('div'); h.style.cssText = 'width:660px;height:560px;position:fixed;left:-9999px;top:0;contain:strict'; document.body.appendChild(h);
    try {
      const t = TK.mount(cfg.k, h, JSON.parse(JSON.stringify(cfg)), {}), live = () => TK.live().find(x => h.contains(x.root)) || t, n = (live().parts || [0]).length;
      z.k2 = live().key; z.parts = [];
      for (let i = 0; i < n; i++) {
        if (i) { const b = h.querySelector(`[data-dm=part][data-i="${i}"]`); if (!b) break; b.click(); }
        const d = live().dplan; let eq = ''; try { eq = d && typeof d.eq === 'function' ? words(d.eq(true)) : ''; } catch (e) { eq = ''; }
        z.parts.push(d ? { steps: d.steps.map(s => words(s.say)), eq } : null);
      }
      if (!z.parts[0]) { z.none = 'no Show me'; delete z.parts; }
    } catch (e) { z.err = String(e).slice(0, 200); }
    TK.live().forEach(c => { try { if (h.contains(c.root)) c.destroy(); } catch (e) { /* gone already */ } }); h.remove();
    if (z.none && /^x/.test(z.at)) await tapped(z);
  }
  return o;
}

// only(slug) -> [q]: just these problems (default: all)
// lessons -> each(slug, { problems, errors } or { fail }) as they are done; stop() true ends early
// why(slug, text): each part a tool could not work (tool_fix.js --why)
// same(slug, { q, label, words, key, said, mark, xmark }): this problem was checked before and is unchanged. 1: its Best tools are not played again,
// 2: the other tools of its row are not, 3 or true: none is
async function openLessons(slugs, each, opt = {}) {
  const { chromium } = require('playwright'), srv = await serve(), b = await chromium.launch(), Q = slugs.slice();
  const one = async () => {
    while (Q.length && !(opt.stop && opt.stop())) {
      const slug = Q.shift(); let res = null;
      for (let go = 0; go < 2 && !(res && !res.fail); go++) {
        const x = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block', reducedMotion: 'reduce' }), errors = [];
        try {
          const p = await x.newPage(); p.setDefaultTimeout(60000); p.on('pageerror', e => errors.push(String(e).slice(0, 160)));
          await p.addInitScript(() => { window.AWSAJ_ASK_OFF = window.AWSAJ_ALL_TOOLS = true;
            window.AwsajTKextra = row => { try { AwsajGuide3.render(); } catch (e) { /* no notes */ } return [...row.querySelectorAll('.g3xt:not(.g3al)')].map(b => b._cfg).filter(Boolean); }; });
          if (opt.why) {
            p.on('console', m => { if (m.text().startsWith('WHY ')) opt.why(slug, m.text().slice(4)); });
            await p.route(/\/tk\/tk\.js/, r => r.fulfill({ contentType: 'text/javascript', body: fs.readFileSync(path.join(ROOT, 'lessons/player/tk/tk.js'), 'utf8').replace("      if (!r) return null;\n      o.c", `      if (!r) { const T = (o.set || []).concat([as, raw, {}]).map(c => { const q = planIn(ctx, o, Object.assign({ k: ctx.key }, c)); return q ? [planHas(q.p, o) ? '' : 'a number is missing', o.own || planTrue(q.p) ? '' : 'a sum is false', planForm(q.p, o) ? '' : 'a decimal in a fraction part', planShows(q.p, o) ? '' : 'another sum'].filter(Boolean).join(', ') + ': ' + planText(q.p).slice(0, 300) : 'no plan'; }); console.log('WHY ' + probKey() + ' ' + ctx.key + ' part "' + o.x + '" needs ' + o.n.concat(o.v) + '\\n      ' + [...new Set(T)].join('\\n      ')); return null; }\n      o.c`) }));
          }
          await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
          // parts of the player that have no say in a tool, and take a third of the time
          await p.route(/\/player\/(?:coach|simplebar|panelfb|tips|stationtimer|partbar|seqbar|looks|framefix|fullscreen-link)\.js/, r => r.fulfill({ status: 200, contentType: 'text/javascript', body: '' }));
          await p.addInitScript(() => { document.addEventListener('DOMContentLoaded', () => { const s = document.createElement('style'); s.textContent = 'body, body *{visibility:hidden!important}'; document.head.appendChild(s); }); });
          await p.goto(`http://127.0.0.1:${srv.port}/lessons/${slug}/index.html?layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
          await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready);
          // the tools' files load when the first tool opens
          await p.evaluate(async () => {
            try { AwsajPlayer.guide(true); } catch (e) { /* open already */ }
            for (let i = 0, was = 0, same = 0; i < 300 && same < 8; i++) {
              const n = window.AwsajTK ? Object.keys(AwsajTK.defs).length : 0; same = n > 60 && n === was ? same + 1 : 0; was = n;
              if (i % 40 === 20 && !same) { const g = document.querySelector('.gbest-top[data-best] .gbb'); if (g) g.click(); }
              await new Promise(r => setTimeout(r, 100));
            }
            if (window.AwsajToolsLoad) await window.AwsajToolsLoad();      // a lesson's tools come after the lesson (player/tk/later.js)
            try { AwsajPlayer.closeTools(); } catch (e) { /* none open */ }
          });
          const keys = await p.evaluate(() => [...new Set((typeof AwsajNav.toc === 'function' ? AwsajNav.toc() : AwsajNav.toc).flatMap(t => t.items).filter(i => i.key && i.slide != null).map(i => i.key))]);
          const problems = [], says = (() => { try { return JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons', 'steps-write', slug + '.json'), 'utf8')); } catch (e) { return {}; } })();
          if (opt.same) await p.exposeFunction('awsajSame', (q, words, key, mark, label, xmark) => { const s = opt.same(slug, { q, label, words, key, said: (says[q] && says[q].answer) || '', mark, xmark }); return s === true ? 3 : +s || 0; });
          for (const q of opt.only ? keys.filter(k => opt.only(slug).includes(k)) : keys) { const r = await p.evaluate(readProblem, q); if (!r) continue; r.said = (says[q] && says[q].answer) || ''; problems.push(r); }
          res = { problems, errors };
        } catch (e) { res = { fail: String(e).slice(0, 200), errors }; }
        await x.close().catch(() => { /* closed already */ });
      }
      await each(slug, res);
    }
  };
  await Promise.all(Array.from({ length: Math.min(opt.workers || 8, slugs.length) }, one));
  await b.close(); srv.close();
}
module.exports = { openLessons, serve, ROOT };
