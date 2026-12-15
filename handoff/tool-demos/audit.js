// node audit.js slugsfile out.jsonl : every problem's best tools, flagged (M18 audit)
const { chromium } = require('playwright'); const fs = require('fs');
const slugs = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n'), out = fs.createWriteStream(process.argv[3]);
(async () => { const b = await chromium.launch();
 for (const slug of slugs) { const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage();
  try { await p.goto(`http://localhost:8977/lessons/${slug}/index.html?bar=simple`, { timeout: 30000 });
   await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready && window.AwsajTK, null, { timeout: 25000 });
   const r = await p.evaluate(() => { const S = window.AwsajSteps, TK = window.AwsajTK, GP = (window.LESSON || {}).guideProblems || {}, res = [];
     const unesc = s => s.replace(/&quot;/g, '"').replace(/&amp;/g, '&');
     for (const it of S.list()) { const x = S._item(it.q), g = GP[it.q]; if (!x || !g || !g.html) continue;
       const m = /class="gbest"[^>]*data-best="([^"]*)"/.exec(g.html); if (!m) continue; let tools = [];
       try { tools = JSON.parse(unesc(m[1])); } catch (e) { continue; }
       const el = x.el.cloneNode(true); el.querySelectorAll('.answer, .badge, .ps-btn, .psb, .pm, .wtag, .kd, .ans, .np-strip').forEach(e => e.remove());
       el.querySelectorAll('.sfrac').forEach(f => { const n = f.querySelector('.fn'), d = f.querySelector('.fd'); if (n && d) f.textContent = ' ' + n.textContent.trim() + '/' + d.textContent.trim() + ' '; });
       const text = el.textContent.replace(/\s+/g, ' ').trim(), ans = (x.ans || '').replace(/^\s*answer:\s*/i, '');
       res.push({ q: it.q, text: text.slice(0, 160), ans: ans.slice(0, 80), tools: tools.map(t => ({ t, demoData: Array.isArray(t.steps) && t.steps.length > 0, hasDef: !!(TK.defs[t.k] || Object.values(TK.defs).find(d => (d.aliases || []).includes(t.k))), defSteps: !!((TK.defs[t.k] || Object.values(TK.defs).find(d => (d.aliases || []).includes(t.k)) || {}).steps) })) }); }
     return res; });
   r.forEach(x => out.write(JSON.stringify(Object.assign({ slug }, x)) + '\n'));
  } catch (e) { out.write(JSON.stringify({ slug, err: String(e).slice(0, 120) }) + '\n'); }
  await ctx.close(); }
 out.end(); await b.close(); })();
