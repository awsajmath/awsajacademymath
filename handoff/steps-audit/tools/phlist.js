// node phlist.js in.jsonl : placeholder runs grouped by cause (a choice question, a picture with no model, no picture)
const fs = require('fs'), check = require('./checks.js');
const R = {};
fs.readFileSync(process.argv[2], 'utf8').split('\n').filter(Boolean).forEach(l => { try { const r = JSON.parse(l); if (r.q && r.vw === 1366 && r.opened) R[r.slug + ' ' + r.q] = r; } catch (e) { } });
const c = {};
Object.entries(R).forEach(([k, r]) => {
  const p = check.placeholder(r); if (!p) return;
  const t = (r.prompt + ' ' + r.steps.join(' ')).toLowerCase();
  const g = /circle|choose|which|tick|match|\byes\b|\bno\b|true|false|right\?|correct/.test(t) ? 'choice' : r.hasPic ? 'own picture, no model' : 'no picture';
  const key = g + ' / ' + p.split(',')[0];
  c[key] = (c[key] || 0) + 1;
  if (process.env.G && key.startsWith(process.env.G)) console.log(k, '|', r.prompt.slice(0, 90), '|', r.steps.join(' / ').slice(0, 120));
});
console.log(c);
