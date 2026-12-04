// Per grade and pacing, on the lesson list (core blocks, not enrichment), with the site's rule as it is (NOW) and with a
// proposed fix (FIX: a review copy, st.rv, is never a unit lesson; it stays in its own slot, labeled Review, and does not
// count toward a unit's home block). Counted:
//   rv_in_run   review copies pulled into a unit's run of lessons
//   rev_before  a review shown in the same week after a harder new lesson that needs it
//   homes2      units "at home" in 2 or more blocks (their lessons are gathered in each)
//   other_in    other-strand lessons shown inside a unit's run
//   week_order  weeks whose order differs from the pacing data
// Read only: the site is not changed.
const fs = require('fs'), R = '/home/user/awsajacademymath/';
const html = fs.readFileSync(process.argv[2], 'utf8');
const norm = html.match(/const maNorm = [^\n]*/)[0];
const plan = html.slice(html.indexOf('/*LL_PLAN_START*/'), html.indexOf('/*LL_PLAN_END*/'));
const FIXED = process.argv[4] ? plan : plan
  .replace('const raw = maBlockSteps(pg, b, tr).map((st, i) => ({ st, i, id: x.kind === "enrich" ? "" : (LU[maNorm(st.n)] || "") }));',
           'const raw = maBlockSteps(pg, b, tr).map((st, i) => ({ st, i, id: x.kind === "enrich" ? "" : (LU[maNorm(st.n)] || ""), rv: !!st.rv }));')
  .replace('raw.forEach(r => { if (r.id) cnt[r.id] = (cnt[r.id] || 0) + 1; });', 'raw.forEach(r => { if (r.id && !r.rv) cnt[r.id] = (cnt[r.id] || 0) + 1; });')
  .replace('B.raw.forEach(r => { if (r.id && (homes[r.id] || []).includes(b) && !main.includes(r.id)) main.push(r.id); });',
           'B.raw.forEach(r => { if (r.id && !r.rv && (homes[r.id] || []).includes(b) && !main.includes(r.id)) main.push(r.id); });')
  .replace('const queue = main.flatMap(id => B.raw.filter(r => r.id === id));', 'const queue = main.flatMap(id => B.raw.filter(r => r.id === id && !r.rv));')
  .replace('if (!(r.id && main.includes(r.id))) return Object.assign({}, r, { wk, other: true });', 'if (!(r.id && main.includes(r.id)) || r.rv) return Object.assign({}, r, { wk, other: true });');

const mk = src => new Function(norm + '\n' + src + '\nreturn { maGradePlan, maNorm };')();
const NOW = mk(plan), FIX = mk(FIXED);
const P = JSON.parse(require('zlib').gunzipSync(Buffer.from(html.match(/<script id="__data"[^>]*>([\s\S]*?)<\/script>/)[1].trim(), 'base64')).toString()).PACING;
const IU = JSON.parse(fs.readFileSync(R + 'lessons/intervention/intervention_units.json', 'utf8'));
const PRE = JSON.parse(fs.readFileSync(R + 'lessons/_kit/strands/prereq.json', 'utf8')).steps;
const byT = {}; PRE.forEach(s => (byT[NOW.maNorm(s.title)] = byT[NOW.maNorm(s.title)] || []).push(s.step));
const req = {}; PRE.forEach(s => req[s.step] = s.requires || []);
const anc = {}; const A = s => { if (anc[s]) return anc[s]; const o = new Set(); anc[s] = o; (req[s] || []).forEach(r => { o.add(r); A(r).forEach(x => o.add(x)); }); return o; };
const needs = (hard, easy) => (byT[NOW.maNorm(hard)] || []).some(a => (byT[NOW.maNorm(easy)] || []).some(b => A(a).has(b)));
function count(api, g, tr) {
  const pl = api.maGradePlan(P.grades[g], tr, IU.lesson_unit[g] || {}, IU.units);
  const c = { rv_in_run: 0, rev_before: 0, homes2: 0, other_in: 0, week_order: 0 };
  const homeBlocks = {};
  for (const b of pl.order) {
    const B = pl.blocks[b]; if (B.u.kind === 'enrich') continue;
    B.main.forEach(id => (homeBlocks[id] = homeBlocks[id] || new Set()).add(b));
    const rows = B.rows, runs = {};
    rows.forEach((r, j) => { if (!r.other && r.id) { runs[r.id] = runs[r.id] || [j, j]; runs[r.id][1] = j; } });
    rows.forEach((r, j) => {
      if (!r.other && r.st.rv) c.rv_in_run++;
      if (r.st.rv && rows.slice(0, j).some(h => !h.st.rv && h.wk === r.wk && needs(h.st.n, r.st.n))) c.rev_before++;
      if (r.other) { const host = Object.entries(runs).find(([, [a, z]]) => a < j && j < z);
        if (host && r.id && (IU.units[r.id] || {}).strand !== (IU.units[host[0]] || {}).strand) c.other_in++; }
    });
    const byW = {}; rows.forEach((r, i) => (byW[r.wk] = byW[r.wk] || []).push(B.raw[i].st.n === r.st.n));
    c.week_order += Object.values(byW).filter(l => l.includes(false)).length;
  }
  c.homes2 = Object.values(homeBlocks).filter(s => s.size > 1).length;
  return c;
}
const out = {};
for (const g of Object.keys(P.grades)) for (const tr of ['standard', 'priority', 'essential'])
  out[g + ' ' + tr] = { now: count(NOW, g, tr), fix: count(FIX, g, tr) };
fs.writeFileSync(process.argv[3], JSON.stringify(out, null, 1));
console.log('grade pacing | NOW rv_in_run rev_before homes2 other_in week_order | FIX same');
for (const [k, v] of Object.entries(out)) console.log(k.padEnd(14), '|', Object.values(v.now).join(' '), '|', Object.values(v.fix).join(' '));
