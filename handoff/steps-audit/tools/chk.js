// node chk.js in.jsonl : hits of checks 15-19 (ALL=1: every check) per problem, latest run per slug/q/vw (V=1: list them)
const fs = require('fs'), check = require('./checks.js');
const recs = {};
fs.readFileSync(process.argv[2], 'utf8').split('\n').filter(Boolean).forEach(l => { try { const r = JSON.parse(l); if (r.q && r.vw) recs[r.slug + ' ' + r.q + ' ' + r.vw] = r; } catch (e) { } });
const cnt = {}, probs = {};
Object.entries(recs).forEach(([k, r]) => {
  if (r.vw !== 1366) return; if (process.env.FILT && !new RegExp(process.env.FILT).test(r.slug)) return;
  let h = [];
  try { h = r.opened ? check(r) : (r.hits || []); } catch (e) { h = [[0, 'check crashed: ' + e.message]]; }
  const seen = new Set();
  h.filter(x => x[0] >= 15 || x[0] === 0 || process.env.ALL).forEach(([c, d]) => {
    if (!seen.has(c)) { cnt[c] = (cnt[c] || 0) + 1; seen.add(c); }
    if (process.env.V) console.log(c, k, d);
  });
});
console.log('problems with a hit, by check:', JSON.stringify(cnt));
