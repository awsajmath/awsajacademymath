/* Builds the two sequence files for the lesson sequence timeline (lessons/player/seqbar.js; Tim, 5 Dec, night:
   handoff/SPED_ELL_DECISIONS.md "Lesson sequence timeline"):
     home/sequence.json               the grade level pathway: every grade PK4 to Grade 5, for each pacing (Standard,
                                      Priority, Essential), in teaching order: strand assessment, unit pre-assessment, the
                                      unit's lessons, unit post-assessment (STOP), and the CCSS assessment at the end of a domain
     home/sequence-intervention.json  the intervention pathway: each strand, strand assessment first, then each grade rung:
                                      rung pre-assessment, the rung's lessons, rung post-assessment (STOP)
   The grade level order is the home page's own (index.html: maGradePlan, the same unit cards and STOP cards as a grade's
   Lessons), so the script opens the home page in Chromium and reads it there. The intervention order is the ladder's
   (lessons/intervention/pathway.js) from lessons/intervention/pathways.json. Assessment links: lessons/tests/assess.js.
   Run (repo root): NODE_PATH=$(npm root -g) node home/build_sequence.js
   It serves the repo itself on a free local port while it runs. Re-run after the pacing, units or pathways change. */
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml', '.woff2': 'font/woff2' };

function serve() {
  return new Promise(res => {
    const srv = http.createServer((req, rsp) => {
      const p = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]).replace(/\/$/, '/index.html'));
      if (!p.startsWith(ROOT)) { rsp.writeHead(403); return rsp.end(); }
      fs.readFile(p, (e, b) => { if (e) { rsp.writeHead(404); return rsp.end(); } rsp.writeHead(200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream' }); rsp.end(b); });
    });
    srv.listen(0, '127.0.0.1', () => res(srv));
  });
}

(async () => {
  const srv = await serve(), port = srv.address().port;
  const b = await chromium.launch(); const p = await b.newPage();
  p.on('pageerror', e => console.error('page error:', e.message));
  await p.goto(`http://127.0.0.1:${port}/index.html`);
  await p.waitForFunction(() => typeof maGradePlan === 'function' && typeof maBlockExam === 'function' && window.AwsajAssess && typeof customLesson === 'function', null, { timeout: 60000 });

  /* ---------------------------------------------------------------- grade level */
  const grade = await p.evaluate(async () => {
    const a = await AwsajAssess.load(''), A = AwsajAssess, T = a.T, IU = a.IU, UN = IU.units || {};
    const GN = { PK: 'PK4', K: 'Kindergarten' }, gname = g => GN[g] || 'Grade ' + g.replace(/^G/, '');
    const L = [], LI = {};                       // the lesson table: [path, title, standards]
    const lessonIx = (path, t, c) => { const k = path || ('-' + t); if (!(k in LI)) { LI[k] = L.length; L.push([path || '', t, (c || []).join(', ')]); } return LI[k]; };
    const out = { paces: {} };
    for (const pace of ['Standard', 'Priority', 'Essential']) {
      const items = [], pills = [];
      for (const gid of Object.keys(PAC.grades)) {
        const pg = PAC.grades[gid]; if (!pg) continue;
        const LU = (IU.lesson_unit || {})[gid] || {};
        const plan = maGradePlan(pg, pace.toLowerCase(), LU, UN);
        const strandSeen = {}, strandGiven = {};
        // the strand assessment comes before the strand's first lesson, an early start or an extra lesson too, as the calendar has it
        const strandTest = (id, wk, p) => { if (strandGiven[id]) return; strandGiven[id] = 1; const sl = (UN[id] || {}).strand_slug, sf = sl ? A.pick(A.strandTest(T, sl)) : {}, form = sl ? ((strandSeen[sl] = (strandSeen[sl] || 0) + 1) % 2 ? 'A' : 'B') : 'A';
          items.push({ k: 's', p, g: gid, u: id, w: wk, f: form, sn: sl ? ((UN[id] || {}).strand || sl) : '', h: sf[form] || sf.A || sf.B || '' }); };
        let pill = -1, pillKey = null;
        const open = [];                         // units started and not ended yet
        const startPill = (key, label, kind, unit) => { if (key === pillKey && pill >= 0) return; pillKey = key; pill = pills.length; pills.push({ t: label, k: kind, g: gid, u: unit || undefined }); };
        plan.order.forEach(bk => {
          const B = plan.blocks[bk], u = B.u;
          // the domain's CCSS assessment (as on the grade's Lessons: index.html maBlockExam). A domain taught in two blocks
          // has it once, in the block where its exam week falls (Grades 3 to 5 Operations and Algebra: after part 2)
          const ex = maBlockExam(pg, u);
          B.rows.forEach((r, j) => {
            const st = r.st, I = r.id && u.kind !== 'enrich' ? plan.unitInfo[r.id] : null, nm = r.id ? ((UN[r.id] || {}).name || r.id) : '';
            const inUnit = u.kind !== 'enrich' && r.id && I && (!r.other || r.finish);
            // where the row sits: its unit, the open unit it falls in, or the block's other lessons
            if (u.kind === 'enrich') startPill('E:' + gid, 'Enrichment', 'enrich');
            else if (inUnit) startPill('U:' + gid + ':' + r.id, 'Unit: ' + nm, 'unit', r.id);
            else if (open.length) { const id = open[open.length - 1]; startPill('U:' + gid + ':' + id, 'Unit: ' + ((UN[id] || {}).name || id), 'unit', id); }
            else startPill('O:' + gid + ':' + bk, 'Other lessons', 'other');
            // a unit's first day: strand assessment (Form A, then B for the strand's next unit), unit pre-assessment
            if (inUnit && !r.other && I.first.b === bk && I.first.j === j) {
              open.push(r.id);
              const ut = A.unitTests(T, r.id, pace)[0], f = ut ? A.pick(ut.links) : {};
              strandTest(r.id, r.wk, pill);
              items.push({ k: 'pre', p: pill, g: gid, u: r.id, w: r.wk, h: f.pre || '' });
            }
            if (!inUnit && r.id && u.kind !== 'enrich' && plan.unitInfo[r.id] && UN[r.id]) strandTest(r.id, r.wk, pill);
            const cl = customLesson(st.g || gid, st.n, st.b == null ? undefined : st.b, st.s, st.wk);
            const it = { k: 'l', p: pill, g: gid, w: r.wk, l: lessonIx(cl && cl.path, st.n, st.c) };
            if (r.id && u.kind !== 'enrich') it.u = r.id;
            if (r.other || u.kind === 'enrich') { it.o = 1; if (r.why) it.y = r.why; }
            if (inUnit) delete it.o;
            if (st.g && st.g !== gid) it.og = st.g;
            if (!st.d2) items.push(it);      // the second day of a lesson: the timeline has the lesson once
            // a unit's last day: the post-assessment (STOP)
            if (I && I.end.b === bk && I.end.j === j) {
              const ut = A.unitTests(T, r.id, pace)[0], f = ut ? A.pick(ut.links) : {};
              items.push({ k: 'post', p: pill, g: gid, u: r.id, w: r.wk, h: f.post || '' });
              const oi = open.indexOf(r.id); if (oi >= 0) open.splice(oi, 1);
            }
          });
          // our own domain assessment for the end of the domain (Audit 4.0: the marks opened the old 2025 Drive papers)
          const dx = ex && A.domainExam(a.D || {}, gid, u.dom);
          if (ex && B.rows.length) items.push({ k: 'x', p: pill, g: gid, w: ex.wk, h: (dx && dx.post) || 'https://drive.google.com/file/d/' + ex.exam.t[1] + '/view', dn: (DOMAINS[u.dom] || {}).name || ex.exam.n });
        });
      }
      out.paces[pace] = { items, pills };
    }
    const units = {};
    Object.keys(UN).forEach(id => { units[id] = UN[id].name || id; });
    out.L = L; out.units = units;
    out.weeks = Object.fromEntries(Object.entries(PAC.weekDates || {}).map(([k, v]) => [k, [v.start, v.end]]));
    return out;
  });

  /* ---------------------------------------------------------------- intervention */
  const inter = await p.evaluate(async () => {
    const a = await AwsajAssess.load(''), A = AwsajAssess, T = a.T;
    const pw = await (await fetch('lessons/intervention/pathways.json')).json();
    const ix = await (await fetch('lessons/index.json')).json();
    const by = {}; ix.lessons.forEach(l => { by[l.id] = l; });
    const US = t => String(t).replace(/\b(R|r)ecognis/g, '$1ecogniz').replace(/\b(O|o)rganis/g, '$1rganiz').replace(/\b(C|c)olour/g, '$1olor').replace(/metre/g, 'meter').replace(/Metre/g, 'Meter').replace(/litre/g, 'liter').replace(/Litre/g, 'Liter');
    const L = [], LI = {};
    const lessonIx = (path, t, c) => { const k = path || ('-' + t); if (!(k in LI)) { LI[k] = L.length; L.push([path || '', t, c || '']); } return LI[k]; };
    const strands = {};
    pw.strands.forEach(s => {
      const items = [], pills = [], sf = A.pick(A.strandTest(T, s.id));
      pills.push({ t: 'Start', k: 'start' });
      items.push({ k: 's', p: 0, h: sf.A || sf.B || '', hb: sf.B || '', sn: s.name });
      s.rungs.forEach((r, i) => {
        const f = A.pick(A.rungTests(T, s.id, r.grade, s.name)), pi = pills.length;
        pills.push({ t: r.name && !/^(PK4|Kindergarten|Grade \d)$/.test(r.name) && r.name !== r.grade ? r.name : '', k: 'rung', g: r.grade, i: i + 1, n: s.rungs.length });
        items.push({ k: 'pre', p: pi, g: r.grade, h: f.pre || '' });
        r.steps.forEach(st => {
          const crit = !st.short ? 0 : st.critical ? 1 : 2;      // on the Short path (2: not a power standard)
          (st.lessons.length ? st.lessons : [null]).forEach(id => {
            const l = id && by[id], many = st.lessons.length > 1;
            const it = { k: 'l', p: pi, g: r.grade, l: lessonIx(l ? l.path : '', many && l ? US(l.title) : st.title, st.ccss) };
            if (crit) it.c = crit;
            if (st.unit_name || st.unit) it.un = st.unit_name || st.unit;
            items.push(it);
          });
        });
        items.push({ k: 'post', p: pi, g: r.grade, h: f.post || '' });
      });
      strands[s.id] = { name: s.name, items, pills };
    });
    return { L, strands };
  });

  await b.close(); srv.close();
  // an assessment file that is on the site: pp = 1 when the paper player can open it (items.json beside it), so the
  // timeline goes on in the player; a file that is not there yet keeps no link ("coming")
  const mark = it => { ['h', 'hb'].forEach(k => {
    if (!it[k] || /^https?:/.test(it[k])) return;
    if (!fs.existsSync(path.join(ROOT, it[k]))) { delete it[k]; return; }
    if (k === 'h' && fs.existsSync(path.join(ROOT, path.dirname(it[k]), 'items.json'))) it.pp = 1; }); };
  Object.values(grade.paces).forEach(x => x.items.forEach(mark));
  Object.values(inter.strands).forEach(s => s.items.forEach(mark));
  const day = new Date().toISOString().slice(0, 10);
  const head = { about: 'The lesson sequence timeline (lessons/player/seqbar.js). Built by home/build_sequence.js; do not edit by hand.', built: day };
  fs.writeFileSync(path.join(ROOT, 'home/sequence.json'), JSON.stringify(Object.assign({}, head, grade)));
  fs.writeFileSync(path.join(ROOT, 'home/sequence-intervention.json'), JSON.stringify(Object.assign({}, head, inter)));
  const n = Object.values(grade.paces).map(x => x.items.length).join('/'), ni = Object.values(inter.strands).reduce((a, s) => a + s.items.length, 0);
  console.log(`home/sequence.json: ${grade.L.length} lessons, items per pacing ${n}; home/sequence-intervention.json: ${Object.keys(inter.strands).length} strands, ${ni} items`);
})().catch(e => { console.error(e); process.exit(1); });
