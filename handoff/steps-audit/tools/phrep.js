// node phrep.js a.jsonl [b.jsonl] : placeholder runs (check 20) by type and by grade (latest run per slug/q, 1366 wide)
const fs = require('fs'), check = require('./checks.js');
const load = f => { const R = {}; fs.readFileSync(f, 'utf8').split('\n').filter(Boolean).forEach(l => { try { const r = JSON.parse(l); if (r.q && r.vw === 1366 && r.opened) R[r.slug + ' ' + r.q] = r; } catch (e) { } }); return R; };
const grade = s => s.split('-')[0].toUpperCase();
const count = R => { const ty = {}, gr = {}; let n = 0, all = 0;
  Object.entries(R).forEach(([k, r]) => { all++; if (!check.placeholder(r)) return; n++; const t = check.typeOf(r), g = grade(r.slug || k);
    ty[t] = (ty[t] || 0) + 1; gr[g] = (gr[g] || 0) + 1; if (process.env.V) console.log(g, t, k, check.placeholder(r)); });
  return { n, all, ty, gr }; };
const A = count(load(process.argv[2])), B = process.argv[3] ? count(load(process.argv[3])) : null;
const keys = o => Object.keys(o).sort();
console.log(`| | ${B ? 'before | after' : 'runs'} |\n|---|---|${B ? '---|' : ''}`);
console.log(`| all runs | ${A.n} of ${A.all}${B ? ` | ${B.n} of ${B.all}` : ''} |`);
console.log('\nBy type:\n');
console.log(`| Type | ${B ? 'Before | After' : 'Runs'} |\n|---|---|${B ? '---|' : ''}`);
[...new Set(keys(A.ty).concat(B ? keys(B.ty) : []))].sort((a, b) => (A.ty[b] || 0) - (A.ty[a] || 0)).forEach(t => console.log(`| ${t} | ${A.ty[t] || 0}${B ? ` | ${B.ty[t] || 0}` : ''} |`));
console.log('\nBy grade:\n');
console.log(`| Grade | ${B ? 'Before | After' : 'Runs'} |\n|---|---|${B ? '---|' : ''}`);
['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'].forEach(g => console.log(`| ${g} | ${A.gr[g] || 0}${B ? ` | ${B.gr[g] || 0}` : ''} |`));
