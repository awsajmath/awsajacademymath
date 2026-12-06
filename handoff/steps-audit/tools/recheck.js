// node recheck.js IN.jsonl OUT.jsonl [sample.txt] : the hits again with the current checks.js (1366 records); 1920 fit hits kept
const fs = require('fs');
const check = require('./checks.js');
const [IN, OUT, SAMP] = process.argv.slice(2);
const samp = SAMP ? new Set(fs.readFileSync(SAMP, 'utf8').split('\n').filter(Boolean)) : null;
const seen = new Map();
for (const l of fs.readFileSync(IN, 'utf8').split('\n')) {
  if (!l) continue; let r; try { r = JSON.parse(l); } catch (e) { continue; }
  if (r.lessonDone || r.timing || !r.slug) continue;
  if (samp && !samp.has(r.slug)) continue;
  if (r.vw === 1366 && r.opened) r.hits = check(r);
  seen.set(r.slug + ' ' + r.q + ' ' + r.vw, r);   // a lesson run again: the last run counts
}
fs.writeFileSync(OUT, [...seen.values()].map(r => JSON.stringify(r)).join('\n') + '\n');
console.log('records', seen.size);
