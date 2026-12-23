/* MW4K top-up (Tim 16 Dec, thread "Make standards and IXL links work in More resources", Q6: related first, then
   prerequisite; Tim 23 Dec: 5 or more on every lesson, each with tools and steps): every lesson with fewer than 5 such
   MathWorksheets4Kids sheets gets more, to 5 at least:
     1 Related: the "practise this skill" sheets of other lessons that share a CCSS code and a title word with it
       (home/std_index.json), nearest grade first;
     2 Prerequisite: the "practise this skill" sheets of its support lessons (home/support_chains.json), nearest grade first.
   Writes home/ws_extra.json {slug: {r: [sheet], p: [sheet]}}, sheet = {i: Drive id, t: title, g: grade, k: key id, n: note};
   home/wsprev.js adds them to the lesson's lists (AwsajWs.lists(e, S, {slug})) in the More resources panel.
   usage: (python3 -m http.server 8811 from the repo root) node lessons/_kit/build_ws_extra.js [port]
   Also writes home/std_counts.json {code: [lessons, IXL skills, MW4K sheets]} for the Standards page.
   Run after lessons/_kit/build_std_index.js and lessons/_kit/build_ixl_links.py. */
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..', '..'), PORT = process.argv[2] || 8811, MIN = 5;
// only sheets whose problems open with tools and steps count (Tim 23 Dec)
const OK = new Set(fs.readFileSync(path.join(__dirname, 'mw4k_p1.jsonl'), 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l)).filter(o => [o.p].concat((o.more || []).map(m => m.p)).some(p => p && p.length)).map(o => o.id));
const GO = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
const STOP = new Set('a an the and of to in on with by for from up numbers number using use within solve problems problem'.split(' '));
const tok = t => new Set((String(t).toLowerCase().match(/[a-z0-9]+/g) || []).filter(w => !STOP.has(w) && !/^\d+$/.test(w)).map(w => w.replace(/s$/, '')));
(async () => {
  const STD = JSON.parse(fs.readFileSync(path.join(ROOT, 'home', 'std_index.json'), 'utf8'));
  const SUP = JSON.parse(fs.readFileSync(path.join(ROOT, 'home', 'support_chains.json'), 'utf8'));
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(`http://localhost:${PORT}/index.html`, { waitUntil: 'networkidle' }); await p.waitForTimeout(2500);
  // each lesson's sheets as the panel finds them today (index.html wsFind, the same call as MaMoreRes)
  const W = await p.evaluate(L => { const S = WORKSHEETS.s, one = x => { const s = window.AwsajWs.sheet(x, S); return s ? { i: s.i, t: s.t, g: s.g, k: s.k } : null; }, o = {};
    for (const [slug, g, t] of L) { let w = null; try { w = wsFind(g, '', t); } catch (e) { }
      o[slug] = { c: ((w && w.c) || []).map(one).filter(Boolean), p: ((w && w.p) || []).map(one).filter(Boolean), r: ((w && w.r) || []).map(one).filter(Boolean) }; }
    return o; }, STD.l);
  await b.close();
  // the hand picks (lessons/_kit/mw4k_topup.json: {slug: {r: [WORKSHEETS index], p: [...]}}, picked by hand 16 Dec: same idea
  // only, never a shared word alone)
  const PK = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons', '_kit', 'mw4k_topup.json'), 'utf8'));
  const SH = await (async () => { const b2 = await chromium.launch(), p2 = await b2.newPage(); await p2.goto(`http://localhost:${PORT}/index.html`, { waitUntil: 'networkidle' }); await p2.waitForTimeout(2000);
    const r = await p2.evaluate(() => WORKSHEETS.s.map(s => ({ i: s[0], t: s[1], g: s[2] || '', k: s[3] || '' }))); await b2.close(); return r; })();
  const out = {}; let n0 = 0, n1 = 0, still = 0;
  for (const [s] of STD.l) {
    const w = W[s], all = new Set([...w.c, ...w.p, ...w.r].map(x => x.t)), have = new Set([...w.c, ...w.p, ...w.r].filter(x => OK.has(x.i)).map(x => x.t)); if (have.size >= MIN) continue; n0++;
    const x = PK[s] || {}, e = {};
    ['r', 'p'].forEach(k => { const l = (x[k] || []).map(i => SH[i]).filter(y => y && !all.has(y.t)); l.forEach(y => { all.add(y.t); if (OK.has(y.i)) have.add(y.t); }); if (l.length) e[k] = l; });
    if (e.r || e.p) { out[s] = e; n1++; }
    if (have.size < MIN) still++;
  }
  fs.writeFileSync(path.join(ROOT, 'home', 'ws_extra.json'), JSON.stringify(out));
  // the Standards page counts (Q7): for each CCSS / EE code, its lessons, the IXL skills on them (this skill) and their MW4K sheets
  const X = JSON.parse(fs.readFileSync(path.join(ROOT, 'home', 'ixl_links.json'), 'utf8')).l, cnt = {};
  for (const [code, ids] of Object.entries(STD.by)) {
    const ix = new Set(), ws = new Set();
    ids.forEach(i => { const s = STD.l[i][0]; ((X[s] || {}).c || []).forEach(([g, n]) => ix.add(g + n));
      const w = W[s], e = out[s] || {}; [...w.c, ...w.p, ...w.r, ...(e.r || []), ...(e.p || [])].forEach(x => ws.add(x.t)); });
    cnt[code] = [ids.length, ix.size, ws.size];
  }
  fs.writeFileSync(path.join(ROOT, 'home', 'std_counts.json'), JSON.stringify(cnt));
  console.log('lessons under', MIN, 'sheets:', n0, '| topped up:', n1, '| still under', MIN + ':', still); process.exit(still ? 1 : 0);
})();
