/* The grade page's pacing guide (Tim, 23 Dec: "one chart, three rows"; mockups /mnt/project-files/pacing-layout v3 to v5).
   MaPacing({ x }) draws what is under the poster of MaGradeLessons (index.html), which hands over its data in x:
   - Teach: one chart, 1 Domain, 2 Unit, 3 Lessons. A tap on a domain shows its units; a tap on a unit shows its lessons and
     its assessments, in calendar order, each with its date.
   - Plan the year: Quarters, Units (each opens in place), Standards (Domain, Standard, Lessons) and Assessments (Domain, Unit,
     then the required ones, the unit's and the weekly check-in quizzes on the three pacings, each named by what it tests).
   - a lesson is ONE line (Tim): week, date, name, its standards, then every button (MaPcRow). Where the chart is too narrow
     for that, PDF and Slides stay and More opens the rest under the row. pcFit() measures the chart.
   - no standard on the rows, so the name gets the room (Tim, 25 Dec); it is on the Standards tab, in More resources, on the
     lesson's slides and on its papers.
   Dates come from the site's one calendar: a lesson's from maStepDay (as My Teaching), an assessment's from
   home/home.js yearAssessments. Look: home/pacing.css. lessons/intervention/pathway.js uses the same classes and pcFit. */
(function () {
  'use strict';
  const PACES = ['Standard', 'Priority', 'Essential'];
  const M = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  const GN = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' };
  const GO = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  const plural = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
  const short = iso => { if (!iso) return ''; const a = iso.split('-').map(Number); return a[2] + ' ' + M[a[1] - 1]; };
  const span = (a, z) => (!a ? '' : a === z || !z ? short(a) : short(a) + ' to ' + short(z).replace(' ', '\u00a0'));
  const stTxt = t => String(t || '').replace(/\*/g, '').replace(/(\d) x (\d)/g, '$1 \u00d7 $2');
  const wks = w => (w[0] === w[1] ? w[0] : w[0] + '\u2013' + w[1]);

  // how much room a chart has: pc-wide = every button on the row, pc-mid = PDF, Slides and More, pc-nar = the same, stacked cells.
  // Measured on the chart itself, because the site is drawn at 90% and Aa can make the text larger
  const sizeOf = w => (w >= 1440 ? 'pc-wide' : w >= 1000 ? 'pc-mid' : 'pc-nar');
  function pcFit(el) {
    if (!el) return () => { };
    const f = () => { const w = el.offsetWidth; if (!w) return; const c = sizeOf(w); if (el.classList.contains(c)) return; el.classList.remove('pc-wide', 'pc-mid', 'pc-nar'); el.classList.add(c); };
    f(); if (!window.ResizeObserver) { addEventListener('resize', f); return () => removeEventListener('resize', f); }
    const R = new ResizeObserver(f); R.observe(el); return () => R.disconnect();
  }
  window.AwsajPcFit = pcFit;
  if (!window.React) return;
  const h = React.createElement;

  // ---------- one lesson, one line
  function MaPcRow({ gid, st, cl, wk, date, why, whyText, attrs, now, today, big: bigNow }) {
    const sup = useMaSup(), [mr, setMr] = useMaMrOpen(), [spop, setSpop] = React.useState(null), [open, setOpen] = React.useState(false), [bg, setBig] = React.useState(null), big = bg == null ? !!bigNow : bg;
    const sl = maSlugOf(cl), chain = (sup && sl && sup[sl]) || [], a = Object.assign({}, attrs || {}), cls = a.className || ''; delete a.className;
    const chips = chain.length ? h('span', { key: 'sup', className: 'll-sup', 'data-support-chain': sl }, h('small', null, 'Support'),
      chain.map(([g, s2, t]) => h('button', { key: s2, type: 'button', className: 'll-sc' + (spop && spop.s2 === s2 ? ' on' : ''), 'data-sup-grade': g, 'data-sup-lesson': s2, 'data-glance-pop': 1,
        style: { background: (MA_SUP_COL[g] || [])[0], color: (MA_SUP_COL[g] || [])[1] }, title: 'Support lesson, ' + (MA_SUP_NM[g] || g) + ': ' + (t || s2) + ' (opens its lesson row)',
        onClick: e => { const at = e.currentTarget; setSpop(v => (v && v.s2 === s2 ? null : { at, g, s2, t: t || s2 })); } }, g === 'PK' ? 'P' : g.replace('G', '')))) : null;
    const more = maMrBtn(mr, () => setMr(!mr));
    return h(React.Fragment, null,
      h('div', Object.assign({ className: 'pc-row' + (now ? ' now' : '') + (open ? ' open' : '') + (big ? ' big' : '') + (cls ? ' ' + cls : ''), 'data-pc-row': sl || '' }, a),
        h('span', { className: 'pc-w' }, wk || ''), h('span', { className: 'pc-d' }, date || ''),
        h('div', { className: 'pc-t', title: st.n + (whyText ? ' \u00b7 ' + whyText : '') }, h('b', { role: 'button', tabIndex: 0, 'data-pc-big': 1, 'aria-expanded': big, title: big ? 'Back to one line' : 'Show this lesson big', onClick: () => setBig(!big), onKeyDown: e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); setBig(!big); } } }, st.n), window.AwsajTwoDays ? window.AwsajTwoDays.Chip(h, sl) : null,
          st.g && st.g !== gid && wk ? h('span', { className: 'pc-why' }, (GN[st.g] || st.g) + ' lesson') : null, why ? h('span', { className: 'pc-why' }, why) : null, today ? h('em', { className: 'pc-nw', 'data-now-chip': 'lesson' }, 'Today') : null),
        h('div', { className: 'pc-b ll-lb ll-lb3' }, cl ? maRowGroups(cl, more, chips) : [h('span', { key: 'n', className: 'll-none' }, 'Not built yet'), h('span', { key: 'm', className: 'll-g ll-g-help' }, h('span', { className: 'll-gb' }, more, chips))]),
        h('button', { type: 'button', className: 'pc-more', 'data-pc-more': 1, 'aria-expanded': open, onClick: () => setOpen(!open) }, open ? 'Less' : 'More', h('i', { 'aria-hidden': 'true' }, '\u25be'))),
      mr ? h(MaMoreRes, { gid: st.g || gid, st, chain, sl, onClose: () => setMr(false) }) : null,
      spop ? h(MaSupPop, { at: spop.at, g: spop.g, s2: spop.s2, t: spop.t, onClose: () => setSpop(null) }) : null);
  }
  const Head = () => h('div', { className: 'pc-row pc-lh', 'aria-hidden': 'true' }, h('span', { className: 'pc-w' }, 'Week'), h('span', { className: 'pc-d' }, 'Date'), h('span', { className: 'pc-t' }, 'Lesson'),
    h('div', { className: 'pc-b ll-lb' }, h('span', { className: 'll-g ll-g-teach' }, 'Teach'), h('span', { className: 'll-g ll-g-practice' }, 'Practice'), h('span', { className: 'll-g ll-g-help' }, 'Help')));
  // ---------- one assessment: REQUIRED or SUGGESTED, its name, its day, the site's three-part button
  const Test = ({ req, title, date, forms, attrs, note, now }) => h('div', Object.assign({ className: 'pc-test' + (req ? ' req' : '') + (now ? ' now' : '') }, attrs || {}),
    h('span', { className: 'pc-tag' + (req ? '' : ' s'), 'data-aw-req': req ? 1 : 0 }, req ? 'Required' : 'Suggested'),
    h('div', { className: 'pc-tt' }, h('b', null, title), date ? h('small', null, date) : null, note ? h('small', { className: 'nt' }, note) : null),
    h('div', { className: 'pc-f', dangerouslySetInnerHTML: { __html: window.AwsajAssess && AwsajAssess.block3 ? AwsajAssess.block3(forms) : '' } }));
  const Forms = ({ forms }) => h('div', { className: 'pc-f', dangerouslySetInnerHTML: { __html: AwsajAssess.block3(forms) } });

  // ---------- the whole grade, block by block: units with their lessons, dates and assessments
  function build(x) {
    const { grade, plan, UN, T, D, A, asA, pace, YA, gpDay, daysIn, clOf } = x, now = maWn(x.wkNow), stat = w => (maWn(w[1]) < now ? 'done' : maWn(w[0]) <= now ? 'now' : 'later');
    const at = e => (e ? gpDay(e.wk, e.day) : ''), last = w => gpDay(w, Math.max(0, daysIn(w) - 1));
    const W = x.AWn;
    return plan.order.map(c => {
      const P = plan.blocks[c], u = P.u, key = u.kind === 'enrich' ? 'E' : u.dom;
      const rows = P.rows.map((r, j) => { const slot = (P.raw[j] || r).st, d = maStepDay(grade.id, pace, r.wk, slot.si, daysIn(r.wk)); return Object.assign({}, r, { j, c, iso: gpDay(r.wk, Math.max(0, d)), cl: clOf(c, r.st) }); });
      const w = rows.length ? [rows[0].wk, rows[rows.length - 1].wk] : [u.a, u.z], d0 = rows.length ? rows[0].iso : gpDay(w[0], 0);
      const exE = u.kind === 'domain' ? YA.find(e => e.key === 'exam:' + grade.id + ':' + c) || null : null, exIso = at(exE);
      const near = exE && maWn(exE.wk) <= maWn(w[1]) + 1;   // the calendar can give a domain's assessment weeks after its lessons (Grade 3 Base Ten)
      const DX = u.kind === 'domain' && A && A.domainExam && asA ? A.domainExam(D, grade.id, u.dom) : null;
      const seen = {}; plan.order.forEach(k => { const Q = plan.blocks[k]; if (Q.u.dom !== u.dom || Q.u.kind !== 'domain') return; Q.rows.forEach(r => { const s = !r.other && r.id ? (UN[r.id] || {}).strand_slug : ''; if (s && !seen[s]) seen[s] = r.id + '@' + k; }); });
      const units = (P.main || []).map((id, k) => {
        const L = rows.filter(r => !r.other && r.id === id), I = plan.unitInfo[id], U = UN[id] || {}, uw = [L[0].wk, L[L.length - 1].wk];
        const sl = U.strand_slug && seen[U.strand_slug] === id + '@' + c ? U.strand_slug : '';
        const sE = sl ? YA.filter(e => e.key === 'strand:' + sl && e.path === 'grade').map(e => ({ iso: at(e) })).sort((p, q) => Math.abs(new Date(p.iso) - new Date(L[0].iso)) - Math.abs(new Date(q.iso) - new Date(L[0].iso)))[0] : null;
        const preE = I.first.b === c ? YA.find(e => e.key === 'upre:' + id) : null, postE = I.last.b === c ? YA.find(e => e.key === 'upost:' + id) : null;
        let post = at(postE); const xb = post ? plan.blocks[I.end.b] : null, xi = xb ? at(YA.find(e => e.key === 'exam:' + grade.id + ':' + I.end.b)) : ''; if (post && xi && post >= xi && W) post = W.prevSchoolDay(xi);
        return { id, k: k + 1, name: U.name || id, rows: L, w: uw, d0: L[0].iso, d1: L[L.length - 1].iso, stat: stat(uw), n: W ? W.distinct(L.map(r => String(r.st.n).toLowerCase())).length : L.length,
          strand: sl, strandName: U.strand || sl, strandDay: sE ? sE.iso : '', pre: at(preE), hasPre: !!preE, post, hasPost: !!postE,
          from: I.first.b !== c ? I.first : null, goes: I.last.b !== c ? I.last : null, ends: I.end.b !== c && I.last.b === c ? I.end : null }; });
      const others = rows.filter(r => r.other || !(P.main || []).includes(r.id));
      // a unit too small for a heading of its own (its lessons sit in More lessons): its challenge task shows there
      // (K.MD.4 and G1.OA.2 have only one or two lessons in a year and no challenge task or family page, so no buttons)
      const small = [...new Set(others.map(r => r.id))].filter(id => id && UN[id] && !['K.MD.4', 'G1.OA.2'].includes(id) && !plan.order.some(k => (plan.blocks[k].main || []).includes(id))).map(id => ({ id, name: UN[id].name || id }));
      // the weekly quiz of a week goes with the unit that has the week's last lesson; weeks with no unit lesson, with More lessons
      const quiz = {}; if (u.kind !== 'enrich') rows.forEach(r => { const own = !r.other && (P.main || []).includes(r.id); if (own) quiz[r.wk] = r.id; else if (!quiz[r.wk]) quiz[r.wk] = 'other'; });
      return { c, P, u, key, col: maBlockCol(grade.id, c, key) || '#E9E2D3', code: u.kind === 'enrich' ? 'E' : 'D' + (P.bi + 1), name: u.n, rows, w, d0, d1: near ? exIso : rows.length ? rows[rows.length - 1].iso : last(w[1]), stat: stat([w[0], near ? exE.wk : w[1]]),
        n: W ? W.distinct(rows.map(r => String(r.st.n).toLowerCase())).length : rows.length, units, others, small, quiz, exE, exIso, DX };
    });
  }
  const STX = { done: '\u2713 Taught', now: 'This week', later: 'Later' };
  const vars = b => ({ '--c': b.col });

  function MaPacing({ x }) {
    const { grade, tab, setTab, sel, choose, A, T, WQ, pace, wkNow, AWn } = x, now = maWn(wkNow);
    const B = React.useMemo(() => build(x), [x.plan, x.YA, x.asA, pace, grade.id]);
    const fmt = iso => (iso && AWn ? AWn.nice(iso) : iso || '');
    const [usel, setUsel] = React.useState({}), [open, setOpen] = React.useState({}), [sd, setSd] = React.useState(0), [sr, setSr] = React.useState(0), [wo, setWo] = React.useState({});
    const box = React.useRef(null), [, tick] = React.useReducer(v => v + 1, 0);
    React.useEffect(() => pcFit(box.current), [tab, grade.id]);
    React.useEffect(() => { if (window.AwsajStd) AwsajStd.load().then(tick); }, []);
    React.useEffect(() => { setUsel({}); setOpen({}); setSd(0); setSr(0); setWo({}); }, [grade.id]);
    const b = B.find(q => q.c === sel) || B[0];
    // the unit shown: the one tapped, else this week's, else the first
    const defU = q => { const T0 = AWn ? AWn.today() : '', wr = q.rows.filter(r => r.wk === wkNow), t = wr.find(r => r.iso >= T0) || wr[wr.length - 1]; if (t) return !t.other && q.units.some(u => u.id === t.id) ? t.id : 'other'; const n = q.units.find(u => maWn(u.w[0]) <= now && now <= maWn(u.w[1])); return n ? n.id : q.units.length ? (q.stat === 'now' && (q.units.find(u => maWn(u.w[0]) > now) || q.units[q.units.length - 1]).id) || q.units[0].id : 'other'; };
    const uid = q => { const v = usel[q.c]; return v && (v === 'other' ? q.others.length : q.units.some(u => u.id === v)) ? v : defU(q); };
    const pickU = (c, id) => { setUsel(v => Object.assign({}, v, { [c]: id })); if (c !== sel) choose(c); };
    const show = id => setTimeout(() => { const e = id ? document.querySelector(id) : box.current; if (!e) return; const top = document.getElementById('maTop'), off = (top && /sticky|fixed/.test(getComputedStyle(top).position) ? top.getBoundingClientRect().height : 0) + 12, y = e.getBoundingClientRect().top; if (y < off || y > innerHeight * 0.55) window.scrollBy({ top: y - off, behavior: 'smooth' }); }, 60);
    const cur = B.find(q => q.c === x.cur) || B[0], toNow = () => { setUsel(v => Object.assign({}, v, { [cur.c]: null })); choose(cur.c); show(); };
    // home.js "See it in the Lessons list": open the lesson's unit so its row is on the page
    React.useEffect(() => { const f = path => { const has = q => q.rows.filter(r => r.cl && r.cl.path === path); const q = [cur].concat(B).find(z => has(z).length); if (!q) return false;
      const L = has(q), r = L.find(z => maWn(z.wk) >= now) || L[L.length - 1]; if (tab !== 'teach') setTab('teach'); pickU(q.c, !r.other && q.units.some(u => u.id === r.id) ? r.id : 'other'); return true; };
      window.__maShowLesson = f; return () => { if (window.__maShowLesson === f) window.__maShowLesson = null; }; });

    // ---------- the pieces the views share
    // "This week" on the domain, on the unit and "Today" on the lesson are one chip (Tim, 26 Dec). No lesson that day: no Today chip.
    // A week with no lesson (a slow pacing, or PK): the chip stays on the unit the week falls in
    const TODAY = AWn ? AWn.today() : '', hasNow = L => L.some(r => r.wk === wkNow), wkChip = on => (on ? h('em', { className: 'pc-nw', 'data-now-chip': 'unit' }, STX.now) : null);
    // a lesson added to this pacing after its week had passed (st.ad, lessons/_kit/pacing_priority.py): to catch up this year
    const late = r => !!(r.st.ad && r.iso && r.iso < r.st.ad), LATE = 'New on this pacing. Its week has passed: teach it on a free day',
      D2 = 'The second day of this lesson';   // st.d2, lessons/_kit/pacing_january.py
    const row = (r, o) => h(MaPcRow, Object.assign({ key: r.c + '-' + r.j, gid: grade.id, st: r.st, cl: r.cl, wk: r.wk, date: fmt(r.iso), now: r.wk === wkNow, today: !!r.iso && r.iso === TODAY, big: tab === 'teach' && r.wk === wkNow, why: late(r) ? 'Catch-up' : r.st.d2 ? 'Day 2' : r.other ? r.why : null, whyText: late(r) ? LATE : r.st.d2 ? D2 : r.other ? r.whyText : '',
      attrs: { className: r.other ? 'o' : '', 'data-lesson-row': r.j, 'data-lesson-unit': r.other ? '' : r.id, 'data-other': r.other ? r.why || '' : undefined, 'data-week': r.wk, 'data-date': r.iso, 'data-block': r.c } }, o || {}));
    const quizO = (P, wk) => (A && A.weeklyQuiz && x.asA ? A.weeklyQuiz(WQ, grade.id, P, maWn(wk)) : null);
    const quizF = (P, wk) => { const q = quizO(P, wk); return q && q.paper ? ['PDF', q.paper, q.key] : null; };
    const quizT = (P, wk) => { const q = quizO(P, wk); return (q && q.topic) || ''; };   // what it tests
    const unitF = (id, P, k) => { const ut = A ? A.unitTests(T, id, P)[0] : null, f = ut ? A.pick(ut.links) : {}; return f[k] ? [['PDF', f[k], f[k + 'Key']]] : []; };
    const strandF = (sl, f) => (f = A && sl ? A.pick(A.strandTest(T, sl)) : {}, [['Form A', f.A, f.AKey], ['Form B', f.B, f.BKey]]);
    const examF = q => (A && q.DX && q.DX.pre ? A.examForms(q.DX) : []);
    const quizRow = (q, wk) => { const f = quizF(pace, wk); return f ? h(Test, { key: 'q' + wk, title: 'Weekly check-in quiz' + (quizT(pace, wk) ? ': ' + quizT(pace, wk) : ''), date: wk + ' \u00b7 end of the week', forms: [f], now: wk === wkNow, attrs: { 'data-week-quiz': wk } }) : null; };
    const lessons = (q, L, id) => L.map((r, i) => { const end = !L[i + 1] || L[i + 1].wk !== r.wk; return h(React.Fragment, { key: i }, row(r), end && q.quiz[r.wk] === id ? quizRow(q, r.wk) : null); });
    const isLast = (q, u) => u === q.units[q.units.length - 1];
    const exam = q => (q.exE ? h(Test, { key: 'x', req: true, title: 'Domain assessment: ' + q.name, date: fmt(q.exIso), note: 'Version B is the retake', forms: examF(q), attrs: { 'data-block-stop': q.c } }) : null);
    // after the domain assessment: the strand assessment again, to show growth (optional: Tim, 16 Dec)
    const again = q => (q.exE ? [...new Set(q.units.map(u => (x.UN[u.id] || {}).strand_slug).filter(Boolean))].map(sl => { const f = strandF(sl).filter(z => z[1]); return f.length ? h(Test, { key: 'ag' + sl, title: 'Strand assessment again: ' + x.strandName(sl), date: 'after the domain assessment', note: 'to show growth \u00b7 required for Intervention groups, before the domain assessment', forms: [f[f.length - 1]], attrs: { 'data-strand-again': sl } }) : null; }) : null);
    const blockName = c => { const q = B.find(z => z.c === c); return q ? q.code + ' ' + q.name : ''; };
    const inside = (q, id) => { const u = q.units.find(z => z.id === id);
      if (!u) return h('div', { className: 'pc-in' }, h(Head), lessons(q, q.others, 'other'), q.units.length ? null : [exam(q), again(q)], moreMix(q));
      return h('div', { className: 'pc-in', 'data-unit-lessons': id },
        u.from ? h('p', { className: 'pc-note' }, 'This unit began in ' + blockName(u.from.b) + ', ' + u.from.wk + '.') : null,
        u.strand ? h(Test, { req: true, title: 'Strand assessment: ' + u.strandName, date: fmt(u.strandDay || u.d0), forms: strandF(u.strand), attrs: { 'data-strand-row': u.strand, 'data-unit-assess': id } }) : null,
        u.hasPre ? h(Test, { title: 'Unit pre-assessment: ' + u.name, date: fmt(u.pre), forms: unitF(id, pace, 'pre'), attrs: { 'data-unit-pre': id } }) : null,
        h(Head), lessons(q, u.rows, id),
        u.hasPost ? h(Test, { title: 'Unit post-assessment: ' + u.name, date: fmt(u.post), forms: unitF(id, pace, 'post'), attrs: { 'data-unit-stop': id } }) : null,
        u.goes ? h('p', { className: 'pc-note', 'data-unit-goes-on': id }, 'This unit goes on in ' + blockName(u.goes.b) + ', to ' + u.goes.wk + '. Its post-assessment is there.') : null,
        u.ends ? h('p', { className: 'pc-note' }, 'The last lesson of this unit is in ' + blockName(u.ends.b) + ', ' + u.ends.wk + '.') : null,
        isLast(q, u) ? [exam(q), again(q)] : null); };
    const uhead = (t, s, isNow, extra) => h('div', { className: 'pc-uh' }, h('b', null, t), h('span', null, s), extra || null, isNow ? h('em', null, 'This week') : null);
    const uline = u => span(u.d0, u.d1) + ' \u00b7 ' + wks(u.w) + ' \u00b7 ' + plural(u.n, 'lesson');
    const check = u => (x.ckHtml ? h('span', { className: 'pc-ck', dangerouslySetInnerHTML: { __html: x.ckHtml(u.id) } }) : null);
    // the unit's challenge task: Paper, On the board and Key in a small pop-up (home/challenge.js). In the domain's last unit the
    // pop-up also has the domain's explain pages (Tim, 25 Dec); a domain with no units of its own has a button with only those
    const exOf = q => (q && q.exE && q.DX && q.DX.explain ? { name: q.name, x: q.DX.explain } : null);
    const chal = (u, full, ex) => h('button', { key: u.id, type: 'button', className: 'pc-chal', 'data-challenge': u.id, 'data-challenge-name': u.name, 'data-challenge-explain': ex ? JSON.stringify(ex) : undefined, 'aria-haspopup': 'dialog', 'aria-expanded': 'false', title: 'Challenge: one open task for this unit. For early finishers, or the whole class at the end' }, '\u2605 Challenge' + (full ? ': ' + u.name : ''));
    // the family page: one PDF in English and Arabic to send home (Tim, 26 Dec; lessons/_kit/family/build.js), opened in
    // our PDF page (lessons/tests/view.js), which has Print and Feedback. Every unit has one, and
    // every domain, shown in the last unit of the last block of that domain. The file name comes from the id: G3.NF.1 = g3/nf-1.pdf
    const famA = (id, name, what) => { const p = id.toLowerCase().split('.'); return h('a', { key: 'fam' + id, className: 'pc-fam', 'data-family': id, href: 'lessons/tests/view.html?paper=lessons/family/' + p[0] + '/' + (p[2] ? p[1] + '-' + p[2] : 'domain-' + p[1]) + '.pdf', target: '_blank', rel: 'noreferrer',
      title: 'Family page: one page in English and Arabic to send home ' + what + '. Key words, and one easy activity to do together.' }, 'Family page' + (name ? ': ' + name : '')); };
    // PK's blocks are topics, not domains, so a domain's page goes with the last block that teaches it
    const domOf = q => (q.u.kind === 'domain' ? q.u.dom : grade.id === 'PK' && q.units.length ? q.units[0].id.split('.')[1] : '');
    const DOMN = { CC: 'Counting', OA: 'Adding and taking away', MD: 'Measurement', G: 'Shapes' };
    const famDom = q => { const d = domOf(q); return d && !B.slice(B.indexOf(q) + 1).some(z => domOf(z) === d) ? famA(grade.id + '.' + d, grade.id === 'PK' ? 'all of ' + (DOMN[d] || d) : 'whole domain', q.u.kind === 'domain' ? 'at the end of the domain ' + q.name : 'after the last unit of this topic') : null; };
    const chart = (cls, l1, c1, l2, c2, l3, c3, st) => h('div', { className: 'pc-one ' + cls, style: st }, [[l1, c1, 'do'], [l2, c2, 'un'], [l3, c3, 'le']].map(([l, c, k], i) => h('div', { key: k, className: 'pc-rw ' + k }, h('div', { className: 'pc-rl' }, h('i', null, i + 1), l), c)));
    const bar = (t, s, r) => h('div', { className: 'pc-bar' }, h('h2', null, t), h('span', null, s), r || null);
    // PK4: what each color means (index.html MA_PK_KEY)
    const kinds = grade.id === 'PK' ? h('ul', { className: 'pc-kinds', 'aria-label': 'What the colors mean' }, MA_PK_KEY.map(([k, t]) => h('li', { key: k }, h('i', { style: { background: MA_TILE_COL[k] }, 'aria-hidden': 'true' }), t))) : null;
    const nowBtn = h('button', { type: 'button', className: 'pc-now', 'data-gp-thisweek': wkNow, onClick: toNow }, 'Go to this week');
    // mixed review days: the last weeks name them as days; the ones with no date yet stand under the list (lessons/_kit/calendar_june.py)
    const MIX = /^Mixed review (\d+)$/, noun = q => (q.rows.length && q.rows.every(r => MIX.test(r.st.n || '')) ? 'review day' : 'lesson');
    // mixed review days are not lessons: "12 lessons and 4 review days" (the Home card counts lessons the same way)
    const howMany = L => { const m = L.filter(r => MIX.test(r.st.n || '')).length, n = L.length - m; return [n || !m ? plural(n, 'lesson') : '', m ? plural(m, 'review day') : ''].filter(Boolean).join(' and '); };
    const moreMix = q => { if (q.u.kind !== 'enrich') return null; const dated = q.rows.map(r => (MIX.exec(r.st.n || '') || [])[1]), L = [];
      for (let n = 1; n <= 40; n++) { const c = customLesson(grade.id, 'Mixed review ' + n); if (c && c.path && !dated.includes(String(n))) L.push([n, c.path]); }
      return L.length ? h('div', { className: 'pc-mix', 'data-more-review': L.length }, h('b', null, dated.some(Boolean) ? 'More review days' : 'Mixed review days'), h('span', null, 'No date. Use one on any support day.'),
        h('div', null, L.map(([n, p]) => h('a', { key: n, href: p, 'aria-label': 'Mixed review ' + n }, n)))) : null; };
    const domCells = h('div', { className: 'pc-cells' + (B.length > 9 ? ' many' : ''), lang: 'en' }, B.map(q => h('button', { key: q.c, type: 'button', className: 'pc-cell st-' + q.stat + (q === b ? ' on' : ''), style: vars(q), 'data-unit': q.c, 'aria-pressed': q === b, onClick: () => choose(q.c) },
      h('span', { className: 'k' }, q.code, h('em', { className: q.stat }, STX[q.stat])), h('b', null, q.name), h('small', null, h('strong', null, span(q.d0, q.d1)), ' ', wks(q.w) + ' \u00b7 ' + (q.rows.some(r => MIX.test(r.st.n || '')) ? howMany(q.rows.filter((r, i) => q.rows.findIndex(x => x.st.n === r.st.n) === i)) : plural(q.n, 'lesson'))))));
    const unitCells = (q, all) => { const id = uid(q); return h('div', { className: 'pc-cells' }, q.units.map(u => h('button', { key: u.id, type: 'button', className: 'pc-cell' + (id === u.id ? ' on' : ''), 'data-gp-unit': u.id, 'aria-pressed': id === u.id, onClick: () => pickU(q.c, u.id) },
      h('span', { className: 'n' }, u.k), wkChip(hasNow(u.rows) || (!hasNow(q.rows) && maWn(u.w[0]) <= now && now <= maWn(u.w[1]))), h('b', null, u.name), h('small', null, uline(u)))),
      all && q.others.length ? h('button', { type: 'button', className: 'pc-cell' + (id === 'other' ? ' on' : ''), 'data-gp-unit': 'other', 'aria-pressed': id === 'other', onClick: () => pickU(q.c, 'other') }, h('span', { className: 'n' }, '+'), wkChip(hasNow(q.others)), h('b', null, q.units.length ? 'More lessons' : noun(q) === 'lesson' ? 'All lessons' : 'All review days'), h('small', null, howMany(q.others) + (q.units.length ? ' \u00b7 reviews and extras' : ''))) : null,
      all && q.exE ? h('button', { type: 'button', className: 'pc-cell as', 'data-gp-exam': q.exE.key, onClick: () => { pickU(q.c, q.units.length ? q.units[q.units.length - 1].id : 'other'); show('#maLessonList [data-block-stop]'); } }, h('span', { className: 'n' }, '\u2605'), h('b', null, 'Domain assessment'), h('small', null, 'Required \u00b7 ' + fmt(q.exIso))) : null); };
    // a week with no new lesson: say so over the rows, with the day of the next lesson (audit 26 Dec)
    const noNew = () => { const all = B.flatMap(q => q.rows); if (all.some(r => r.wk === wkNow)) return null;
      const n = all.filter(r => r.iso && r.iso >= TODAY).sort((p, q) => (p.iso < q.iso ? -1 : p.iso > q.iso ? 1 : 0))[0];
      return h('div', { className: 'pc-nn', 'data-no-new': wkNow }, h('b', null, 'This week \u00b7 ' + wkNow), h('span', null, 'No new lesson. Catch up, or practice a unit that was hard.'),
        n ? h('button', { type: 'button', className: 'pc-now w', 'data-next-lesson': n.iso, onClick: () => { pickU(n.c, !n.other && B.find(q => q.c === n.c).units.some(u => u.id === n.id) ? n.id : 'other'); show('#maLessonList [data-date="' + n.iso + '"]'); } }, 'Next lesson: ' + fmt(n.iso)) : null); };
    // today's lesson under the header, so it is on the first screen of a school computer (Audit 4, SD-17); no lesson today: the next one
    const todayLine = () => { const all = B.flatMap(q => q.rows).filter(r => r.iso && r.cl).sort((p, q) => (p.iso < q.iso ? -1 : p.iso > q.iso ? 1 : 0));
      const r = all.find(z => z.iso === TODAY) || all.find(z => z.iso > TODAY); if (!r || !B.flatMap(q => q.rows).some(z => z.wk === wkNow)) return null;
      const isT = r.iso === TODAY;
      return h('div', { className: 'pc-td', 'data-today-line': r.iso }, h('em', null, isT ? 'Today' : 'Next lesson'), h('span', null, fmt(r.iso)), h('b', null, r.st.n),
        h('span', { className: 'bt' }, maRowBtns(r.cl, ['sheet', 'open']), h('button', { type: 'button', className: 'pc-now w', 'data-today-see': 1, title: 'Show this lesson in the list, with all its buttons', onClick: () => { pickU(r.c, !r.other && B.find(q => q.c === r.c).units.some(u => u.id === r.id) ? r.id : 'other'); show('#maLessonList [data-date="' + r.iso + '"]'); } }, 'All buttons'))); };
    const nUnits = B.reduce((n, q) => n + q.units.length, 0);

    // ---------- Teach
    const teach = () => { const id = uid(b), u = b.units.find(z => z.id === id), nw = u ? u.rows.some(r => r.wk === wkNow) : b.others.some(r => r.wk === wkNow);
      return h(React.Fragment, null, todayLine(), bar('The year, in order', 'Tap a domain, then a unit.', nowBtn), noNew(), kinds,
        chart('', 'Domain', domCells, 'Unit', unitCells(b, true), 'Lessons', h('div', { className: 'pc-le', id: 'maLessonList', 'data-kind': b.u.kind || '', tabIndex: -1 },
          u ? uhead(u.name, uline(u), nw, [famA(u.id, '', 'with this unit'), isLast(b, u) ? famDom(b) : null, h(React.Fragment, { key: 'ch' }, chal(u, false, isLast(b, u) ? exOf(b) : null)), h(React.Fragment, { key: 'ck' }, check(u))]) : uhead(b.units.length ? 'More lessons' : b.name, howMany(b.others) + (b.units.length ? ' \u00b7 reviews, and lessons outside these units' : ''), nw, b.small.flatMap(u => [famA(u.id, u.name, 'with this unit'), chal(u, true)]).concat(b.units.length ? [] : [famDom(b)], !b.units.length && exOf(b) ? [chal({ id: 'explain:' + b.c, name: b.name }, true, exOf(b))] : [])), inside(b, id)), vars(b))); };
    // ---------- Quarters: a unit in every quarter it is taught in
    const quarters = () => { const W = (window.PACING || {}).weekDates || {}, QL = { Q1: 'Sep to Oct', Q2: 'Nov to Dec', Q3: 'Jan to Mar', Q4: 'Apr to Jun' }, qOf = w => (W[w] || {}).q || 'Q1', Q = ['Q1', 'Q2', 'Q3', 'Q4'], inQ = (w, q) => Q.indexOf(qOf(w[0])) <= Q.indexOf(q) && Q.indexOf(q) <= Q.indexOf(qOf(w[1]));
      return h(React.Fragment, null, bar('The year in four quarters', 'Tap a unit to open its lessons. The date is its first lesson.'), kinds,
        h('div', { className: 'pc-qs' }, Q.map(k => h('section', { key: k, className: 'pc-q' + (qOf(wkNow) === k ? ' now' : ''), 'data-quarter': k }, h('h3', null, k, h('small', null, QL[k]), qOf(wkNow) === k ? h('em', null, 'Now') : null),
          B.filter(q => inQ(q.w, k)).map(q => h('div', { key: q.c, className: 'pc-qd', style: vars(q), 'data-plan-domain': q.c }, h('b', null, q.name, h('small', null, (qOf(q.w[0]) !== k ? 'continues \u00b7 ' : '') + span(q.d0, q.d1) + ' \u00b7 ' + wks(q.w))),
            q.units.filter(u => inQ(u.w, k)).map(u => h('button', { key: u.id, type: 'button', 'data-plan-unit': u.id, className: u.rows.some(r => r.wk === wkNow) ? 'now' : '', onClick: () => { setTab('teach'); pickU(q.c, u.id); show(); } }, u.name, h('span', null, short(u.d0)))),
            !q.units.length ? h('button', { type: 'button', title: 'Review and go further: open the lessons of ' + q.name + '.', onClick: () => { setTab('teach'); pickU(q.c, 'other'); show(); } }, 'Review and go further', h('span', null, wks(q.w))) : null,
            q.exE && qOf(q.exE.wk) === k ? h('div', { className: 'x' }, 'Domain assessment', h('span', null, short(q.exIso))) : null)))))); };
    // ---------- Units: every unit on one line; a tap opens its lessons in place
    const units = () => h(React.Fragment, null, bar(plural(nUnits, 'unit'), 'Tap a unit to open its lessons.', Object.values(open).some(Boolean) ? h('button', { type: 'button', className: 'pc-now w', 'data-fold-all': 'close', onClick: () => setOpen({}) }, 'Close all') : null),
      kinds, h('div', { className: 'pc-one pc-ul' }, h('div', { className: 'pc-ug h', 'aria-hidden': 'true' }, ['', 'Unit', 'Dates', 'Weeks', 'Lessons', 'Pre-assessment', 'Post-assessment', ''].map((t, i) => h('span', { key: i }, t))),
        B.flatMap(q => q.units.map(u => ({ q, u, id: u.id })).concat(q.units.length || !q.others.length ? [] : [{ q, u: null, id: 'other' }])).map(({ q, u, id }) => { const k = q.c + '|' + id, on = !!open[k], o = u || { name: q.name, d0: q.d0, d1: q.d1, w: q.w, n: q.n, rows: q.others };
          const post = !u ? '\u2013' : u.hasPost ? fmt(u.post) : u.goes ? 'in ' + (B.find(z => z.c === u.goes.b) || {}).code : isLast(q, u) && q.exE || q.exE ? 'Domain, ' + short(q.exIso) : '\u2013';
          return h('div', { key: k, className: 'pc-uu' + (on ? ' open' : ''), style: vars(q) }, h('button', { type: 'button', className: 'pc-ug', 'data-units-row': id, 'data-units-block': q.c, 'aria-expanded': on, onClick: () => setOpen(v => Object.assign({}, v, { [k]: !on })) },
            h('span', { className: 'n' }, q.code), h('span', { className: 'nm' }, h('b', null, o.name), o.rows.some(r => r.wk === wkNow) ? h('em', null, 'This week') : null), h('span', { className: 'hi' }, span(o.d0, o.d1)), h('span', null, wks(o.w)), h('span', null, o.n),
            h('span', null, u && u.hasPre ? fmt(u.pre) : u && u.from ? 'given' : '\u2013'), h('span', null, post), h('span', { className: 'ch', 'aria-hidden': 'true' }, '\u203a')), on ? inside(q, id) : null); })));
    // ---------- Standards: domain, standard, every lesson
    const CM = (window.CCSSMAP && CCSSMAP.grades && (CCSSMAP.grades[grade.id === 'PK' ? 'K' : grade.id] || CCSSMAP.grades[grade.id])) || null, SD = (window.AwsajStd && AwsajStd.data && AwsajStd.data()) || null;
    const calBySlug = React.useMemo(() => { const o = {}; B.forEach(q => q.rows.forEach(r => { const s = maSlugOf(r.cl); if (s && !o[s]) o[s] = r; })); return o; }, [B]);
    // every lesson with a standard: this year's calendar first (with its date), then the lessons not on it, nearest grade first
    const lessonsOf = code => { const re = new RegExp('^' + code.replace(/\./g, '\\.') + '(\\.?[A-Ha-h])?$'), seen = {}, mine = [], more = [];
      const D2 = SD || { by: {}, l: [] }; Object.keys(D2.by).filter(c => re.test(c)).forEach(c => D2.by[c].forEach(i => { const [s, g, t] = D2.l[i]; if (seen[s]) return; seen[s] = 1; if (calBySlug[s]) mine.push(calBySlug[s]); else more.push([s, g, t]); }));
      B.forEach(q => q.rows.forEach(r => { const s = maSlugOf(r.cl) || r.st.n; if (!seen[s] && (r.st.c || []).some(c => re.test(c))) { seen[s] = 1; mine.push(r); } }));
      mine.sort((p, q) => (p.iso < q.iso ? -1 : p.iso > q.iso ? 1 : 0)); const gi = GO.indexOf(grade.id); more.sort((p, q) => Math.abs(GO.indexOf(p[1]) - gi) - Math.abs(GO.indexOf(q[1]) - gi) || GO.indexOf(q[1]) - GO.indexOf(p[1]));
      return { mine, more }; };
    const stdList = (code, k) => { const L = lessonsOf(code); return h('div', { className: 'pc-in', key: k },
      L.mine.length ? [h('div', { key: 's', className: 'pc-sec' }, 'In this year\u2019s calendar', h('small', null, plural(L.mine.length, 'lesson') + ', with their dates')), h(Head, { key: 'h' }), L.mine.map(r => row(r, { why: null, attrs: { 'data-std-lesson-row': maSlugOf(r.cl), 'data-week': r.wk } }))] : null,
      L.more.length ? [h('div', { key: 's2', className: 'pc-sec' }, 'More lessons with this standard', h('small', null, plural(L.more.length, 'lesson') + ', not in this year\u2019s calendar')), L.more.map(([s, g, t]) => h(MaPcRow, { key: s, gid: grade.id, st: { n: t, g, c: [] }, cl: maClBySlug(s), wk: '', date: GN[g] || g, attrs: { 'data-std-lesson-row': s } }))] : null,
      !L.mine.length && !L.more.length ? h('p', { className: 'pc-note' }, 'No lesson is tagged with this standard yet.') : null); };
    const eeOf = c => { try { return ((EEM().byCC[c] || {}).ee) || []; } catch (e) { return []; } };
    const eeKey = c => 'M.EE.' + String(c).replace(/^(M\.)?EE\./, '');
    const doms = CM ? CM.domains || [] : [];
    React.useEffect(() => { if (tab !== 'std') return; const go = code => { if (!code) return; for (let i = 0; i < doms.length; i++) { const j = doms[i].rows.findIndex(r => r.c === code || code.startsWith(r.c + '.') || eeOf(r.c).some(z => eeKey(z) === eeKey(code) && /EE/.test(code))); if (j >= 0) { setSd(i); setSr(j); return; } } };
      go(window.__awsajStdGo); const f = e => go(e.detail); window.addEventListener('awsaj-std-go', f); return () => window.removeEventListener('awsaj-std-go', f); }, [tab, grade.id]);
    const standards = () => { const d = doms[Math.min(sd, doms.length - 1)]; if (!d) return h('p', { className: 'pc-note' }, 'No standards for this grade yet.'); const r = d.rows[Math.min(sr, d.rows.length - 1)], ee = eeOf(r.c), n = doms.reduce((a, q) => a + q.rows.length, 0);
      return h(React.Fragment, null, bar(n + (grade.id === 'PK' ? ' Kindergarten standards PK4 builds toward' : ' Common Core standards'), 'Tap a domain, then a standard.'),
        chart('pc-std', 'Domain', h('div', { className: 'pc-cells' }, doms.map((q, i) => h('button', { key: q.d, type: 'button', className: 'pc-cell' + (q === d ? ' on' : ''), style: { '--c': MA_TILE_COL[q.d] || '#E9E2D3' }, 'data-plan-std': q.d, 'aria-pressed': q === d, onClick: () => { setSd(i); setSr(0); } }, h('span', { className: 'k' }, q.d), h('b', null, q.name), h('small', null, plural(q.rows.length, 'standard') + ' \u00b7 ' + q.rows.filter(z => z.pw).length + ' power')))),
          'Standard', h('div', { className: 'pc-sc' }, d.rows.map((q, j) => { const L = lessonsOf(q.c); return h('button', { key: q.c, type: 'button', className: 'pc-cell' + (q === r ? ' on' : ''), 'data-std-row': q.c, 'aria-pressed': q === r, onClick: () => setSr(j) }, h('span', { className: 'cc' }, q.c), h('span', { className: 'x' }, stTxt(q.txt)), h('small', null, plural(L.mine.length + L.more.length, 'lesson') + (q.pw ? ' \u00b7 \u2605 Power' : ''))); })),
          'Lessons', h('div', { className: 'pc-le', 'data-std-open': r.c }, h('div', { className: 'pc-uh s' }, h('b', null, r.c), h('span', null, stTxt(r.txt), ee.length ? h('small', null, 'Essential Element ', ee.map(c => h('button', { key: c, type: 'button', className: 'pc-cd', 'data-std': eeKey(c), 'data-std-grade': grade.id }, String(c).replace(/^M\./, '')))) : null)), stdList(r.c, r.c)), { '--c': MA_TILE_COL[d.d] || '#E9E2D3' })); };
    // ---------- Assessments: the required ones, the unit's and the weekly check-ins on the three pacings
    const assess = () => { const id = uid(b), u = b.units.find(z => z.id === id) || b.units[0], bi = B.indexOf(b), exB = b.exE ? b : b.u.kind === 'domain' ? B.find(q => q !== b && q.u.dom === b.u.dom && q.exE) : null;
      // each type has its own color and says what it tests (Tim, 25 Dec); its three pacings side by side, because they test different lessons
      const type = (k, req, title, why, when, forms, attrs, kids) => h('section', Object.assign({ key: k, className: 'pc-ty ' + k, 'data-as-type': k }, attrs || {}),
        h('div', { className: 'pc-th' }, h('div', { className: 'tx' }, h('h4', null, title), h('p', null, why), when ? h('small', null, when) : null), forms ? h(Forms, { forms }) : null, h('span', { className: 'rq', 'data-aw-req': req ? 1 : 0 }, req ? 'Required' : 'Suggested')), kids);
      const cols = (f, n, m, l) => PACES.map(P => { const z = f(P), on = z.length, t = n && on ? n(P) : '', d = m && on ? m(P) : '', L = l && on ? l(P) : null; return h('div', { key: P, className: 'pc-ac' + (P === pace ? ' on' : ''), 'data-pace-col': P }, h('small', { className: 'pn' }, P), t ? h('b', { className: 'nm' }, t) : null, d ? h('span', { className: 'mt' }, d) : null, on ? h(Forms, { forms: z }) : h('span', { className: 'no' }, 'None'), L ? h('ul', null, L.map((v, i) => h('li', { key: i }, v))) : null); });
      const gh = h('div', { className: 'pc-ag h', 'aria-hidden': 'true' }, h('span', null), PACES.map(P => h('span', { key: P }, P)));
      const uAb = (id, k) => P => { const q = A && A.unitAbout ? A.unitAbout(T, id, P, k) : null; return q && q.n ? (q.early ? q.early + ' questions on earlier grades, then ' + q.n : plural(q.n, 'question')) + ' from ' + plural(q.lessons, 'lesson') + ' in this unit' : ''; };
      const uRow = (k, t, s, id) => h('div', { key: k, className: 'pc-ag', 'data-as-unit': k }, h('div', { className: 'pc-tt' }, h('b', null, t), s ? h('small', null, s) : null), cols(P => unitF(id, P, k), null, uAb(id, k)));
      const name = sl => { const z = SD && SD.l ? SD.l.find(v => v[0] === sl) : null; return z ? z[2] : ''; };
      const wRow = W => h('div', { key: W, className: 'pc-ag' + (W === wkNow ? ' now' : ''), 'data-as-week': W },
        h('button', { type: 'button', className: 'pc-wb', 'aria-expanded': !!wo[W], title: 'See the lessons it tests', onClick: () => setWo(Object.assign({}, wo, { [W]: !wo[W] })) }, h('b', null, 'Week ' + maWn(W)), h('i', { 'aria-hidden': 'true' }, '\u203a'), W === wkNow ? h('small', null, 'this week') : null),
        cols(P => { const f = quizF(P, W); return f ? [f] : []; }, P => quizT(P, W), P => { const q = quizO(P, W), n = q ? q.questions - q.review : 0; return q && q.questions ? plural(n, 'new question') + (q.review ? ' + ' + q.review + ' review' : '') : ''; }, wo[W] ? P => quizO(P, W).lessons.map(name).filter(Boolean) : null));
      let body; if (!u) body = h('p', { className: 'pc-note' }, b.u.kind === 'enrich' ? 'No required assessments after the last domain.' : 'No units in this block.');
      else { const wk = []; for (let w = maWn(u.w[0]); w <= maWn(u.w[1]); w++) { const W = 'W' + String(w).padStart(2, '0'); if (PACES.some(P => quizF(P, W))) wk.push(W); }
        const sl = (x.UN[u.id] || {}).strand_slug, sU = b.units.find(z => z.strand === sl) || u;
        const dx = exB && exB.DX, nS = dx ? dx.ccss.length : 0;
        body = h('div', { className: 'pc-in' },
          sl ? type('strand', true, 'Strand assessment: ' + x.strandName(sl), 'Skills from PK4 to Grade 5, 3 questions for each grade. It shows which grade level each student is ready for.', sU.strandDay ? fmt(sU.strandDay) + ', before the strand begins' : 'Before the strand is first taught', strandF(sl), { 'data-as-strand': sl }) : null,
          exB ? type('domain', true, 'Domain assessment: ' + b.name, (nS > 2 ? 'All ' + nS + ' standards' : nS === 2 ? 'Both standards' : 'The standard') + ' in this domain' + (dx && dx.items ? ', ' + dx.items + ' questions' : '') + '. It shows what students learned. Version B is the retake.', (exB.exIso ? fmt(exB.exIso) + ', at' : 'At') + ' the end of the domain', examF(exB), { 'data-as-exam': exB.c }) : null,
          type('unit', false, 'Unit assessments: ' + u.name, h(React.Fragment, null, h('b', null, 'Before'), ' shows what students already know. ', h('b', null, 'After'), ' shows what they learned in this unit.'), '', null, null, [h(React.Fragment, { key: 'h' }, gh),
            uRow('pre', 'Before', u.hasPre ? fmt(u.pre) : '', u.id), uRow('post', 'After', u.hasPost ? fmt(u.post) : 'optional: the domain assessment takes its place', u.id)]),
          type('week', false, 'Weekly quizzes', 'A short check of the new lessons at the end of each week, with a little review. Tap a week to see the lessons it tests.', '', null, null, wk.length ? [h(React.Fragment, { key: 'h' }, gh), wk.map(wRow)] : h('p', { className: 'pc-note' }, 'No weekly quizzes in this unit.'))); }
      return h(React.Fragment, null, bar('Assessments, unit by unit', 'Tap a domain, then a unit.', nowBtn), kinds,
        chart('', 'Domain', domCells, 'Unit', unitCells(b, !b.units.length), 'Assess', h('div', { className: 'pc-le', 'data-assess-unit': u ? u.id : '' }, u ? uhead(u.name, uline(u), u.rows.some(r => r.wk === wkNow), check(u)) : uhead(b.name, ''), body), vars(b))); };
    // --hc: the Help column, as wide as this grade's support chips need (one for each grade below; a domain can hold a lesson from the next grade), so the names get the rest
    return h('div', { className: 'pc', ref: box, 'data-pc-tab': tab, style: { '--hc': 121 + 26 * Math.max(0, GO.indexOf(grade.id), ...b.rows.map(r => GO.indexOf(r.st.g))) + 'px' } }, !x.asA ? h('p', { className: 'pc-note' }, 'Loading the lessons\u2026') : (({ quarters, units, std: standards, assess })[tab] || teach)(), AWn && x.asA && tab !== 'std' ? AWn.Rule(h) : null);
  }
  Object.assign(window, { MaPacing, MaPcRow });
})();
