/* HTML report for a journeys run: index.html beside results.json (steps, intents, checks, screenshots, timings, taps).
   node report.js <run dir>   rebuilds it from results.json. */
'use strict';
const fs = require('fs');
const path = require('path');
const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

function summary(R) {
  const S = { passes: R.passes.length, passOk: 0, steps: 0, stepsFail: 0, skips: 0, warns: 0, byCheck: {} };
  R.passes.forEach(p => { if (p.steps.every(s => s.ok)) S.passOk++; p.steps.forEach(s => { S.steps++; if (!s.ok) S.stepsFail++; if (s.skip) S.skips++;
    s.checks.filter(c => !c.ok).forEach(c => { if (c.level === 'warn') S.warns++; const k = c.level + ' ' + c.id; S.byCheck[k] = (S.byCheck[k] || 0) + 1; }); }); });
  return S;
}

function write(out, R) {
  const S = summary(R);
  const rows = Object.entries(S.byCheck).sort((a, b) => b[1] - a[1]).map(([k, n]) => `<tr><td>${esc(k)}</td><td>${n}</td></tr>`).join('');
  let h = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Teacher journeys report</title>
<style>:root{--bg:#fff;--fg:#1d1d1f;--mut:#666;--ok:#1b7f3b;--bad:#c0392b;--warn:#b26a00;--line:#ddd;--card:#f6f7f9}
@media (prefers-color-scheme:dark){:root{--bg:#141416;--fg:#eee;--mut:#aaa;--line:#333;--card:#1e1f22}}
body{background:var(--bg);color:var(--fg);font:14px/1.45 system-ui,sans-serif;margin:0 auto;max-width:1200px;padding:16px}
h1{font-size:22px}h2{font-size:17px;margin:28px 0 6px}table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid var(--line);padding:4px 6px;text-align:left;vertical-align:top}
.ok{color:var(--ok)}.bad{color:var(--bad);font-weight:600}.warn{color:var(--warn)}.mut{color:var(--mut)}.skip{color:var(--mut);font-style:italic}
details{background:var(--card);border-radius:8px;padding:6px 10px;margin:8px 0}summary{cursor:pointer;font-weight:600}
.vid{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:10px;align-items:start}.vid video{width:100%;border-radius:6px;background:#000}.chap{max-height:420px;overflow:auto;margin:0;padding-left:22px;font-size:12px}
@media (max-width:800px){.vid{grid-template-columns:1fr}}
img{max-width:360px;border:1px solid var(--line);border-radius:4px}.nar{white-space:pre-wrap;color:var(--mut)}code{font-size:12px}</style></head><body>
<h1>Teacher journeys report</h1><p class="mut">${esc(R.started)} → ${esc(R.finished || '')} · screenshots: ${esc(R.shots)}</p>
<p><b>${S.passOk}/${S.passes}</b> passes with no failing step · <b>${S.steps - S.stepsFail}/${S.steps}</b> steps OK · ${S.skips} skipped (not built yet / no data) · ${S.warns} warnings</p>
<table><tr><th>Check that did not hold</th><th>times</th></tr>${rows || '<tr><td colspan=2>none</td></tr>'}</table>`;
  R.passes.forEach(p => {
    const bad = p.steps.filter(s => !s.ok).length;
    h += `<details ${bad ? 'open' : ''}><summary><span class="${bad ? 'bad' : 'ok'}">${bad ? '✗' : '✓'}</span> ${esc(p.journey)} · ${esc(p.pass)} · ${esc(p.lesson)} · ${esc(p.config)} — ${p.steps.length} steps, ${bad} failing, ${p.taps} taps, ${Math.round((p.ms || 0) / 1000)} s</summary>`;
    if (p.narrative) h += `<p class="nar">${esc(p.narrative)}</p>`;
    const vid = 'v-' + (p.journey + p.pass + p.config).replace(/[^\w-]/g, '_');
    if (p.video) h += `<div class="vid"><video controls preload="metadata" src="${esc(p.video)}" id="${vid}">${p.vtt ? `<track kind="captions" label="Teacher" srclang="en" src="${esc(p.vtt)}" default>` : ''}</video>
<ol class="chap">${p.steps.map(s => `<li><a href="#" data-v="${vid}" data-t="${s.vt || 0}" class="${s.ok ? '' : 'bad'}">${(s.vt || 0).toFixed(0)}s · ${esc((s.part ? s.part + ' · ' : '') + s.intent.slice(0, 90))}</a></li>`).join('')}</ol></div>`;
    h += `<p class="mut">Features: ${esc(JSON.stringify(p.features || {}))}</p><table><tr><th>#</th><th>Teacher intent / what happened</th><th>taps</th><th>ms (ready)</th><th>checks</th><th>shot</th></tr>`;
    p.steps.forEach(s => {
      const cs = s.checks.filter(c => !c.ok).map(c => `<div class="${c.level === 'warn' ? 'warn' : 'bad'}">${esc(c.level)} ${esc(c.id)}: ${esc(c.msg)}</div>`).join('');
      const pf = s.perf || {};
      h += `<tr><td>${s.i}</td><td>${esc(s.intent)}${s.skip ? `<div class="skip">SKIP: ${esc(s.skip)}</div>` : ''}${s.notes.map(n => `<div class="mut">${esc(n)}</div>`).join('')}</td><td>${s.taps}</td><td>${s.ms} (${s.readyMs || 0})<div class="mut">CLS ${pf.cls || 0} · long ${pf.longMs || 0} ms</div></td><td>${cs || '<span class="ok">ok</span>'}</td><td>${s.shot ? `<a href="${esc(s.shot)}"><img loading="lazy" src="${esc(s.shot)}" alt="step ${s.i}"></a>` : ''}${s.extraShot ? `<br><a href="${esc(s.extraShot)}">print tab</a>` : ''}</td></tr>`;
    });
    h += '</table></details>';
  });
  h += `<script>document.addEventListener('click',e=>{const a=e.target.closest('a[data-v]');if(!a)return;e.preventDefault();const v=document.getElementById(a.dataset.v);if(v){v.currentTime=+a.dataset.t;v.play();}});</script>`;
  fs.writeFileSync(path.join(out, 'index.html'), h + '</body></html>');
  fs.writeFileSync(path.join(out, 'summary.json'), JSON.stringify(S, null, 1));
}
module.exports = { write, summary };
if (require.main === module) { const d = path.resolve(process.argv[2] || '.'); write(d, JSON.parse(fs.readFileSync(path.join(d, 'results.json'), 'utf8'))); console.log('wrote', path.join(d, 'index.html')); }
