// Test days (Tim, 17 Dec): strand placement test, unit pre and unit post each take their own day in the calendar; the weekly
// quiz shares the week's last lesson day; tests are not lesson days. Lessons move later; the enrichment weeks absorb it.
// Runs in the site page (needs PACING, maGradePlan, AwsajAssess); returns, per grade, the new weeks' step lists per pacing.
//   node lessons/_kit/testdays/run.js [--write]   (run.js loads this in a headless page)
async function testDaysPlan() {
  const d = await AwsajAssess.load(''), IU = d.IU, UN = IU.units, WD = PACING.weekDates, TR = ['standard', 'priority', 'essential'];
  const days = wk => (WD[wk] || {}).days || 0, clean = st => { const o = Object.assign({}, st); delete o.wk; delete o.si; return o; };
  const isMap = st => st.f === 'map', isExam = st => st.f === 'exam' || /^domain exam/i.test(st.n || '');
  const out = {}, log = [];
  for (const g of ['K', 'G1', 'G2', 'G3', 'G4', 'G5']) {
    const pg = PACING.grades[g], LU = (IU.lesson_unit || {})[g] || {}, weeks = pg.weeks.map(w => w.wk);
    const tl = {};          // per pacing: [{st, tag}] in teaching order (MAP left out: it keeps its week)
    for (const tr of TR) {
      const plan = maGradePlan(pg, tr, LU, UN), at = {};
      // the domain's strand tests: the first row of each strand's first unit in the domain (as the Lessons tab)
      const firstS = {};
      plan.order.forEach(b => { const B = plan.blocks[b]; if (B.u.kind !== 'domain') return;
        B.rows.forEach((r, j) => { const sl = !r.other && r.id ? (UN[r.id] || {}).strand_slug : ''; const k = B.u.dom + '|' + sl;
          if (sl && !(k in firstS)) firstS[k] = b + '|' + j; }); });
      plan.order.forEach(b => { const B = plan.blocks[b], raw = B.raw;
        B.rows.forEach((r, j) => { const slot = raw[j].st.wk + ':' + raw[j].st.si, e = at[slot] = { st: clean(r.st), tag: B.u.kind === 'domain' ? B.u.dom : 'E', pre: [], post: [] };
          if (B.u.kind !== 'domain' || r.other || !r.id) return;
          const I = plan.unitInfo[r.id], sl = (UN[r.id] || {}).strand_slug, nm = (UN[r.id] || {}).name || r.id;
          if (sl && firstS[B.u.dom + '|' + sl] === b + '|' + j) e.pre.push({ f: 'test', k: 'strand', n: 'Strand placement assessment · ' + ((UN[r.id] || {}).strand || sl), d: B.u.dom, sl, u: r.id });
          if (I.first.b === b && I.first.j === j) e.pre.push({ f: 'test', k: 'upre', n: 'Unit pre-assessment · ' + nm, d: B.u.dom, u: r.id });
          if (I.end.b === b && I.end.j === j) e.post.push({ f: 'test', k: 'upost', n: 'Unit post-assessment · ' + nm, d: B.u.dom, u: r.id }); }); });
      const L = [];
      pg.weeks.forEach(w => (((w.t || {})[tr] || {}).st || []).forEach((st, si) => { if (isMap(st)) return;
        const e = at[w.wk + ':' + si];
        if (!e) { L.push({ st, tag: isExam(st) ? st.d : null, wk0: w.wk }); return; }
        e.pre.forEach(t => L.push({ st: t, tag: e.tag })); L.push({ st: e.st, tag: e.tag, wk0: w.wk }); e.post.forEach(t => L.push({ st: t, tag: e.tag })); }));
      let last = 'E'; L.forEach(x => { if (x.tag == null) x.tag = last; else last = x.tag; });   // a step outside every block goes with the one before it
      tl[tr] = L;
    }
    // Standard: poured into school days in order; MAP keeps its days
    const cap = wk => days(wk) - (((pg.weeks.find(w => w.wk === wk).t || {}).standard || {}).st || []).filter(isMap).length;
    const slots = []; weeks.forEach(wk => { for (let i = 0; i < Math.max(0, cap(wk)); i++) slots.push(wk); });
    // a lesson never moves earlier than its week today (so no week gets more lessons than before); a test takes the
    // day(s) right before the lesson it opens, or right after the one it closes
    const S = tl.standard, first = {}; slots.forEach((wk, i) => { if (!(wk in first)) first[wk] = i; });
    const sIx = new Array(S.length).fill(-1); let p = 0;
    for (let i = 0; i < S.length;) {
      let j = i; while (j < S.length && S[j].st.f === 'test' && S[j].st.k !== 'upost') j++;      // pre tests, then their lesson
      if (j >= S.length) { for (let k = i; k < S.length; k++) sIx[k] = p++; break; }
      const want = S[j].wk0 && first[S[j].wk0] != null ? first[S[j].wk0] : p, at = Math.max(p + (j - i), want);
      for (let k = i; k < j; k++) sIx[k] = at - (j - k);
      sIx[j] = at; p = at + 1; i = j + 1;
      while (i < S.length && S[i].st.f === 'test' && S[i].st.k === 'upost') sIx[i++] = p++;
    }
    const put = { standard: sIx.map(i => slots[i] || null) };
    const dropped = S.filter((x, i) => !slots[sIx[i]]);
    dropped.forEach(x => log.push(g + ' standard: no day left for ' + (x.st.n || '') + ' [' + x.tag + (x.st.rv ? ', review' : '') + (x.st.e != null ? ', enrichment' : '') + ']'));
    // each block's day range on Standard: Priority and Essential spread their own steps evenly over it
    const range = {}, exSlot = {}; S.forEach((x, k) => { const i = sIx[k]; if (!slots[i]) return; if (isExam(x.st)) { exSlot[x.st.d] = i; return; } const r = range[x.tag] = range[x.tag] || [i, i]; r[0] = Math.min(r[0], i); r[1] = Math.max(r[1], i); });
    const nSlots = slots.length;
    for (const tr of ['priority', 'essential']) {
      const P = tl[tr], seg = {}; P.forEach((x, i) => (seg[x.tag] = seg[x.tag] || []).push(i));
      put[tr] = new Array(P.length).fill(null);
      P.forEach((x, i) => { if (isExam(x.st) && exSlot[x.st.d] != null) put[tr][i] = slots[exSlot[x.st.d]]; });
      Object.keys(seg).forEach(tag => { const ix = seg[tag].filter(i => !(isExam(P[i].st) && exSlot[P[i].st.d] != null)), r = range[tag] || [nSlots - 1, nSlots - 1], n = ix.length, span = r[1] - r[0] + 1;
        if (n > span) log.push(g + ' ' + tr + ' ' + tag + ': ' + n + ' steps in ' + span + ' days, packed');
        ix.forEach((i, k) => { const s = n > span ? Math.min(nSlots - 1, r[0] + k) : r[0] + (n === 1 ? 0 : Math.round(k * (span - 1) / (n - 1)));
          put[tr][i] = slots[s] || null; }); });
      P.forEach((x, i) => { if (!put[tr][i]) log.push(g + ' ' + tr + ': no day left for ' + (x.st.n || '')); });
    }
    // the new week lists (MAP steps stay in their week, first)
    const W = pg.weeks.map(w => { const o = { wk: w.wk, t: {} };
      TR.forEach(tr => { const t0 = (w.t || {})[tr]; if (!t0) return; o.t[tr] = { st: (t0.st || []).filter(isMap) }; });
      return o; });
    const byWk = Object.fromEntries(W.map(w => [w.wk, w]));
    TR.forEach(tr => tl[tr].forEach((x, i) => { const wk = put[tr][i]; if (wk && byWk[wk].t[tr]) byWk[wk].t[tr].st.push(x.st); }));
    W.forEach(w => TR.forEach(tr => { const t = w.t[tr]; if (!t) return; const n = t.st.length;
      t.sup = tr === 'standard' ? 0 : Math.max(0, days(w.wk) - n); }));
    out[g] = { weeks: W, std_end: slots[Math.min(Math.max(...sIx), slots.length - 1)], lessons: S.filter(x => !x.st.f || x.st.f === 'committee').length, tests: S.filter(x => x.st.f === 'test').length,
      dropped: dropped.length, exams: Object.fromEntries(Object.entries(exSlot).map(([k, i]) => [k, slots[i]])), ranges: Object.fromEntries(Object.entries(range).map(([k, r]) => [k, slots[r[0]] + '-' + slots[r[1]]])) };
  }
  return { out, log };
}
