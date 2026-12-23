/* One example of our own for every IXL skill -> home/ixl_pics.json, drawn by home/ixlpics.js.
   Run: node lessons/_kit/build_ixl_pics.js   (after lessons/_kit/build_ixl_links.py changes home/ixl_links.json)
   Nothing here comes from IXL but the skill's name: IXL's terms do not allow its content to be copied.
   RULES, first match wins: [pattern on the skill's name, picture line or function (match, name, grade, N = "up to N")].
   It stops when a skill has no rule, or a line cannot be drawn. */
const fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '../..');
const PICS = require(path.join(ROOT, 'home/ixlpics.js')), X = JSON.parse(fs.readFileSync(path.join(ROOT, 'home/ixl_links.json'), 'utf8'));
const S = s => () => s, small = g => g === 'PK' || g === 'K';
const T = (t, q) => 'T ' + t + (q ? '|' + q : '');
const RULES = [].concat(require('./ixl_pics_rules_a.js')({ T, small }), require('./ixl_pics_rules_b.js')({ T, small }));
const out = {}, by = {}, miss = [], bad = [], used = new Set();
for (const g of Object.keys(X.s)) for (const [n, slug] of X.s[g]) {
  const N = +((/up to (?:\$)?([\d,]+)/.exec(n) || [])[1] || '').replace(/,/g, '') || 0, i = RULES.findIndex(r => r[0].test(n) && (!r[2] || r[2].includes(g)));
  if (i < 0) { miss.push(g + ' ' + n); continue; }
  used.add(i); const r = RULES[i][1], s = typeof r === 'function' ? r(RULES[i][0].exec(n), n, g, N) : r;
  try { const h = PICS.svg(s); if (/NaN|undefined|Infinity/.test(h)) throw Error('NaN'); } catch (e) { bad.push(g + ' ' + n + ' :: ' + s + ' :: ' + e.message); continue; }
  (by[slug] = by[slug] || []).push([X.g[g], s]);
}
for (const slug of Object.keys(by).sort()) { const c = by[slug]; out[slug] = c[0][1]; c.slice(1).forEach(([g, s]) => { if (s !== c[0][1]) out[g + '/' + slug] = s; }); }
RULES.forEach((r, i) => { if (!used.has(i)) console.log('rule never used:', r[0].source); });
if (miss.length || bad.length) { console.log(miss.length, 'with no rule:\n' + miss.join('\n')); console.log(bad.length, 'cannot be drawn:\n' + bad.join('\n')); process.exit(1); }
fs.writeFileSync(path.join(ROOT, 'home/ixl_pics.json'), JSON.stringify(out).replace(/","/g, '",\n"') + '\n');
console.log(Object.keys(out).length, 'pictures,', fs.statSync(path.join(ROOT, 'home/ixl_pics.json')).size, 'bytes');
