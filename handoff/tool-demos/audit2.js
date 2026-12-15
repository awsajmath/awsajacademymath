// node audit2.js slugsfile out.jsonl : every guide problem's ★ tools, with or without Steps (M18 Part B)
const { chromium } = require('playwright'); const fs = require('fs');
const slugs = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n'), out = fs.createWriteStream(process.argv[3]);
(async () => { const b = await chromium.launch();
 for (const slug of slugs) { const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage();
  await p.route(/^https?:\/\/(?!localhost)/, r => r.fulfill({ status: 204, body: '' }));
  try { await p.goto(`http://localhost:8977/lessons/${slug}/index.html?bar=simple`, { timeout: 30000 });
   await p.waitForFunction(() => window.AwsajTK && window.LESSON && window.AwsajPlayer, null, { timeout: 25000 }); await p.waitForTimeout(400);
   const r = await p.evaluate(() => { const S = window.AwsajSteps, TK = window.AwsajTK, GP = (window.LESSON || {}).guideProblems || {}, res = [];
     const stepKeys = new Set(S && S.list ? S.list().map(x => x.q) : []);
     const unesc = s => s.replace(/&quot;/g, '"').replace(/&amp;/g, '&');
     const defOf = k => TK.defs[k] || Object.values(TK.defs).find(d => (d.aliases || []).includes(k));
     for (const q of Object.keys(GP)) { const g = GP[q]; if (!g || !g.html) continue;
       const m = /class="gbest"[^>]*data-best="([^"]*)"/.exec(g.html); let tools = [], src = 'best';
       if (m) { try { tools = JSON.parse(unesc(m[1])); } catch (e) { } } else { const t = /class="gtools"[^>]*data-tools="([^"]*)"/.exec(g.html); src = t ? 'tools' : 'none'; if (t) try { tools = JSON.parse(unesc(t[1])); } catch (e) { } }
       const x = S && S._item ? S._item(q) : null; let el = x && x.el ? x.el : document.querySelector(`#sheet [data-q="${q}"], [data-q="${q}"]`);
       let text = '', ans = x ? (x.ans || '') : '';
       if (el) { const c = el.cloneNode(true); const a = c.querySelector('.answer'); if (!ans && a) ans = a.textContent; c.querySelectorAll('.answer, .badge, .ps-btn, .psb, .pm, .wtag, .kd, .ans, .np-strip, style, script').forEach(e => e.remove());
         c.querySelectorAll('.sfrac').forEach(f => { const n = f.querySelector('.fn'), d = f.querySelector('.fd'); if (n && d) f.textContent = ' ' + n.textContent.trim() + '/' + d.textContent.trim() + ' '; });
         text = c.textContent.replace(/\s+/g, ' ').trim(); }
       if (!text) text = (window.AwsajPlayer.probOf(q) || {}).text || '';
       res.push({ q, label: g.label || '', steps: stepKeys.has(q), src, text: text.slice(0, 200), ans: String(ans).replace(/^\s*answer:\s*/i, '').trim().slice(0, 80),
         tools: tools.filter(t => t && t.k).map(t => ({ t, demoData: Array.isArray(t.steps) && t.steps.length > 0, hasDef: !!defOf(t.k), defSteps: !!(defOf(t.k) || {}).steps })) }); }
     return res; });
   r.forEach(x => out.write(JSON.stringify(Object.assign({ slug }, x)) + '\n'));
  } catch (e) { out.write(JSON.stringify({ slug, err: String(e).slice(0, 120) }) + '\n'); }
  await ctx.close(); }
 out.end(); await b.close(); })();
