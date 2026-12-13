// node land.js samples.json out.jsonl : for each {slug,q,k,cfg,ans}: open the tool, Load, run all steps; does the end show the answer?
const { chromium } = require('playwright'); const fs = require('fs');
const S = JSON.parse(fs.readFileSync(process.argv[2])), out = fs.createWriteStream(process.argv[3]);
const by = {}; S.forEach(x => (by[x.slug] = by[x.slug] || []).push(x));
(async () => { const b = await chromium.launch();
 for (const slug of Object.keys(by)) { const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, reducedMotion: 'reduce' });
  await ctx.addInitScript(() => { try { localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); } catch (e) {} });
  const p = await ctx.newPage(); await p.route(/^https?:\/\/(?!localhost)/, r => r.fulfill({ status: 204, body: '' }));
  try { await p.goto(`http://localhost:8977/lessons/${slug}/index.html?bar=simple`, { timeout: 30000 });
   await p.waitForFunction(() => window.AwsajTK && window.AwsajAplus && window.AwsajAplus.ready, null, { timeout: 25000 }); await p.waitForTimeout(300);
   for (const it of by[slug]) {
    const r = await p.evaluate(async it => { const sleep = ms => new Promise(r => setTimeout(r, ms)), TK = window.AwsajTK, P = window.AwsajPlayer;
      P.currentProblem = () => ({ key: it.q }); window.LESSON.best = window.LESSON.best || {}; const old = window.LESSON.best[it.q];
      window.LESSON.best[it.q] = { tools: [it.cfg] };
      const def = TK.defs[it.k] || Object.values(TK.defs).find(d => (d.aliases || []).includes(it.k)); if (!def) return { err: 'nodef' };
      TK.live().forEach(c => { try { c.root.closest('.panel') && c.root.closest('.panel').querySelector('.close, [data-t="close"]'); } catch (e) {} });
      try { window.AwsajAplus.openTool(def.key); } catch (e) { return { err: 'open ' + e }; }
      await sleep(250); const c = TK.live().find(x => x.def === def && x.root.isConnected); if (!c) return { err: 'nolive' };
      c._canLoad = null; const L = c.v.bar.querySelector('[data-t="load"]'); if (L) L.click(); await sleep(120);
      const says = []; let n = 0; const st = () => c.v.bar.querySelector('[data-t="steps"]');
      while (n < 14) { const s = st(); if (!s || s.hidden || s.closest('[hidden]')) break; s.click(); await sleep(60); const t = c.v.say.textContent; if (says.includes(t) && n > 0) break; says.push(t); n++; if (!/Next step/.test(st() ? st().textContent : '')) break; }
      let shows = []; try { shows = c.def.shows ? c.def.shows(c).map(String) : []; } catch (e) {}
      if (old) window.LESSON.best[it.q] = old;
      return { n, last: says[says.length - 1] || '', says: says.slice(0, 8), shows: shows.slice(0, 30) }; }, it);
    out.write(JSON.stringify(Object.assign({}, it, r)) + '\n'); }
  } catch (e) { out.write(JSON.stringify({ slug, err: String(e).slice(0, 100) }) + '\n'); }
  await ctx.close(); }
 out.end(); await b.close(); })();
