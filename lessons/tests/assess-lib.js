/* The Assessments page, sorted by pathway (Tim, 16 Dec 2026; mockups handoff/assess-page/).
   One page per grade (Standard, Priority, Essential tabs; each domain in teaching order: strand assessment before each strand's first
   unit (Tim, 17 Dec), unit assessments, weekly quizzes, the domain assessment Versions A and B at the end) and one page per Intervention strand (strand assessment, then each
   grade step: step check Before, pathway quizzes, After A, After B). Reads the same files as assess.js (AwsajAssess.load):
   only assessments listed there are shown, so rebuilt files appear by themselves.
   Use: AwsajAssessLib.home(el, {onGrade, onStrand}), .grade(el, gradeId), .strand(el, slug). */
(function () {
  'use strict';
  const A = () => window.AwsajAssess;
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const GR = [['PK', 'PK4', 'PK4', '#F2C8A0', '#1A1614'], ['K', 'K', 'Kindergarten', '#F6C96A', '#1A1614'], ['G1', '1', 'Grade 1', '#E86A5C', '#FFF7F3'],
    ['G2', '2', 'Grade 2', '#9AB88B', '#0F1C10'], ['G3', '3', 'Grade 3', '#7A9AC2', '#F3F7FB'], ['G4', '4', 'Grade 4', '#C291B8', '#FBF5FA'], ['G5', '5', 'Grade 5', '#8B7FC0', '#F5F3FB']];
  const ST = [['counting-place-value', 'Counting and Place Value', '#7A9AC2', '#D5E1EF'], ['addition-subtraction', 'Addition and Subtraction', '#F2C8A0', '#FAE7D2'],
    ['multiplication-division-operations', 'Multiplication and Division', '#8B7FC0', '#DCD7EE'], ['fractions-decimals-percentages', 'Fractions, Decimals and Percentages', '#F6C96A', '#FFF1C9'],
    ['measurement', 'Measurement', '#9AB88B', '#DDE8D3'], ['geometry', 'Geometry', '#E86A5C', '#FADBD5'], ['statistics-data', 'Statistics and Data', '#7FBFB4', '#D6ECE8'],
    ['operations-algebra', 'Operations and Algebra', '#C291B8', '#ECD7E7']];
  const DOM = { CC: ['Counting & Cardinality', '#F6C96A'], OA: ['Operations & Algebraic Thinking', '#F2A99F'], NBT: ['Number & Operations in Base Ten', '#B9D2AE'],
    NF: ['Number & Operations: Fractions', '#DDB9D6'], MD: ['Measurement & Data', '#AFC4E0'], G: ['Geometry', '#C4BCE6'] };
  const PACE = [['standard', 'Standard'], ['priority', 'Priority'], ['essential', 'Essential']];
  const wn = w => { const m = /(\d+)/.exec(String(w || '')); return m ? +m[1] : 0; };
  const W2 = n => 'W' + String(n).padStart(2, '0');
  const gname = g => (GR.find(x => x[0] === g) || [])[2] || g;
  const plural = (n, a) => n + ' ' + a + (n === 1 ? '' : 's');
  // re-audit 20 Dec (R03): the one rule line, the same on every page (home/when.js)
  const rule = () => (window.AwsajWhen ? '<div class="al-rule">' + window.AwsajWhen.ruleHtml() + '</div>' : '');

  // the assessments of one grade and pacing, grouped by domain block in teaching order
  function gradeData(d, g, pace) {
    const T = d.T || {}, W = d.W || {}, D = d.D || {}, AA = A();
    const exams = ((D.exams) || []).filter(e => e.grade === g).sort((a, b) => wn(a.pre_week) - wn(b.pre_week));
    const blocks = exams.map(e => ({ dom: String(e.domain).toUpperCase(), name: (DOM[String(e.domain).toUpperCase()] || [e.name])[0], bid: (e.blocks && e.blocks[0] && e.blocks[0].id) || '', weeks: (e.blocks && e.blocks[0] && e.blocks[0].weeks) || '',
      start: wn(e.pre_week), exam: AA.domainExam(D, g, e.domain), items: e.items || 0, units: [], quizzes: [] }));
    const units = (((T.unit_tests || {}).units) || []).filter(u => u.grade === g && u.versions && u.versions[pace]);
    const other = [];
    units.forEach(u => {
      const v = u.versions[pace], f = v.files || {}, dom = String(u.unit.split('.')[1] || '').toUpperCase();
      const sl = (((d.IU || {}).units || {})[u.unit] || {}).strand_slug;
      const row = { name: u.name, strand: sl, week: wn(v.test_week), pre: f.pre && f.pre.paper, preKey: f.pre && f.pre.key, post: f.post && f.post.paper, postKey: f.post && f.post.key,
        nPre: f.pre && f.pre.items ? f.pre.items + ((u.part1 || {}).items || 0) : 0, nPost: (f.post && f.post.items) || 0 };   // the pre also has Part 1, on earlier grades
      const b = blocks.find(x => x.dom === dom);
      (b ? b.units : other).push(row);
    });
    // weekly quizzes: a "Week 1 quiz" starts a domain block; the group goes to the domain that has begun by its first week
    const qs = ((W.quizzes) || []).filter(q => q.kind === 'grade' && q.grade === g && q.pacing === pace).sort((a, b) => a.week - b.week);
    const groups = [];
    qs.forEach(q => { if (!groups.length || /^week 1 /i.test(q.title || '')) groups.push([]); groups[groups.length - 1].push(q); });
    const loose = [];
    groups.forEach(G => { const w = G[0].week; let b = null; blocks.forEach(x => { if (x.start <= w) b = x; }); (b ? b.quizzes : loose).push(...G); });
    if (!blocks.length) {             // PK4 has no domain exams: one block for the year, units and quizzes in week order
      blocks.push({ dom: '', name: gname(g) + ' units, in teaching order', weeks: '', exam: null, units: other.splice(0), quizzes: loose.splice(0) });
    }
    if (other.length || loose.length) blocks.push({ dom: '', name: 'More units', weeks: '', exam: null, units: other, quizzes: loose });
    blocks.forEach(b => { b.units.sort((x, y) => x.week - y.week); b.strands = b.exam ? [...new Set(b.units.map(u => u.strand).filter(Boolean))] : []; });
    return blocks;
  }

  const rel = h => (h ? String(h).replace(/^(?!lessons\/)/, 'lessons/tests/') : '');
  const tag = (cls, t) => `<span class="al-tag ${cls}">${esc(t)}</span>`;
  function quizChips(list) {
    const AA = A();
    return list.map(q => { const p = rel((q.files || {}).paper), k = rel((q.files || {}).key);
      return `<details class="al-q"><summary><em>${esc((q.title || '').replace(/ quiz$/i, ''))}</em>${q.topic ? `<span>${esc(q.topic)}</span>` : ''}${q.kind === 'grade' ? `<small>${W2(q.week)}</small>` : ''}</summary>` +
        `<div class="al-qb">${AA.block3([['One form', p, k]])}<span class="al-qs">${esc(q.subtitle || '')}${q.questions ? ' · ' + plural(q.questions, 'question') : ''}</span></div></details>`; }).join('');
  }

  // the day of each domain assessment is My Teaching's own (home/calendar.js): Grade 3 Base Ten is in January, long after its lessons.
  // { wk: 'W16', day: 'Sun 10 Jan' } for a grade's domain at a pacing; null until the calendar is loaded
  function examDay(g, pace, b) {
    const C = window.AWSAJ_CAL, W = window.AwsajWhen; if (!C || !W || !b) return null;
    const k = pace.charAt(0).toUpperCase() + pace.slice(1), B = ((C.grades || {})[g + '|' + k] || []).find(x => x.id === 'd:' + b), d = B && B.t && W.schoolDays()[B.t.exam];
    return d ? { wk: W2(W.wn(W.weekOf(d))), day: W.nice(d) } : null;
  }
  let calP = null;
  const cal = () => calP || (calP = new Promise(res => { if (window.AWSAJ_CAL) return res(); const s = document.createElement('script'); s.src = 'home/calendar.js'; s.onload = s.onerror = () => res(); document.head.appendChild(s); }));

  function gradeHtml(d, g, pace) {
    const AA = A(), blocks = gradeData(d, g, pace);
    const counts = PACE.map(([p, lab]) => { const B = gradeData(d, g, p), ex = B.filter(b => b.exam).length, u = B.reduce((n, b) => n + b.units.length, 0), q = B.reduce((n, b) => n + b.quizzes.length, 0);
      return `<button type="button" class="al-pace${p === pace ? ' al-on' : ''}" data-al-pace="${p}"><b>${lab}</b><span>${ex ? plural(ex, 'domain assessment') + ' · ' : ''}${plural(u, 'unit')} · ${plural(q, 'weekly quiz').replace('quizs', 'quizzes')}</span></button>`; }).join('');
    let h = rule() + `<div class="al-lbl">${esc(gname(g).toUpperCase())} · PACING</div><div class="al-seg">${counts}</div>` +
      AA.namesKey();
    blocks.forEach(b => {
      const col = (DOM[b.dom] || [0, '#E5DED1'])[1], e = b.exam;
      h += `<section class="al-blk"><div class="al-bh" style="background:${col}"><span class="al-bt">${esc(b.name)}</span><span class="al-bw">${esc(String(b.weeks).replace('-', ' to '))}</span></div>`;
      const shown = {};
      b.units.forEach(u => {
        if (b.exam && u.strand && !shown[u.strand]) { shown[u.strand] = 1; const f = AA.placement(d.T || {}, u.strand), nm = (ST.find(x => x[0] === u.strand) || [u.strand, u.strand])[1];
          h += `<div class="al-row al-c-violet"><span class="al-wk"></span><div class="al-main"><div class="al-head">${AA.chip('strand')}<span class="al-rt">Strand assessment: ${esc(nm)}</span><span class="al-rs">Start of the unit below · Form A or Form B</span></div>` +
            `${AA.block3([['Form A', f.A, f.AKey], ['Form B', f.B, f.BKey]])}</div></div>`; }
        h += `<div class="al-row al-c-blue"><span class="al-wk">${u.week ? W2(u.week) : ''}</span><div class="al-main"><div class="al-head">${AA.chip('unit')}<span class="al-rt">Unit: ${esc(u.name)}</span><span class="al-rs">Pre on the unit's first day${u.nPre ? ' (' + plural(u.nPre, 'question') + ')' : ''} · post on its last day${u.nPost ? ' (' + plural(u.nPost, 'question') + ')' : ''}</span></div>` +
          `${AA.block3([['Pre', rel(u.pre), rel(u.preKey)], ['Post', rel(u.post), rel(u.postKey)]])}</div></div>`;
      });
      if (b.quizzes.length) h += `<div class="al-row al-c-teal"><span class="al-wk"></span><div class="al-main"><div class="al-head">${AA.chip('quiz')}<span class="al-rt al-rq">Weekly quizzes</span><span class="al-rs">One each week · tap a quiz</span></div><div class="al-qw">${quizChips(b.quizzes)}</div></div></div>`;
      const xd = e ? examDay(g, pace, b.bid) : null;
      if (e && (e.pre || e.post)) h += `<div class="al-row al-c-red"><span class="al-wk">${esc(xd ? xd.wk : e.postWeek || '')}</span><div class="al-main"><div class="al-head">${AA.chip('domain')}<span class="al-rt">Domain assessment: ${esc(b.name)}</span><span class="al-rs">${xd ? xd.day : 'End of the domain'} · Version A for everyone, Version B to retake${b.items ? ' · ' + plural(b.items, 'question') : ''}</span></div>${AA.block3(AA.examForms(e))}</div></div>`;
      h += '</section>';
    });
    return h + ctBlock(ctRow(esc(gname(g)) + ' file', 'Both pathways, with or without groups', xl('Download', CT(g))));
  }

  function strandHtml(d, slug) {
    const AA = A(), T = d.T || {}, W = d.W || {}, s = ST.find(x => x[0] === slug) || [slug, slug, '#E5DED1', '#F1EDE4'];
    const f = AA.placement(T, slug);
    let h = rule() + AA.namesKey() + `<section class="al-blk al-place"><div class="al-bh"><span class="al-bt">Strand assessment</span><span class="al-bw">Before the strand is first taught · it shows which step each student starts on</span></div>` +
      `<div class="al-row al-c-violet"><span class="al-wk"></span><div class="al-main"><div class="al-head">${AA.chip('strand')}<span class="al-rt">Strand assessment: ${esc(s[1])}</span><span class="al-rs">Form A or Form B</span></div>${AA.block3([['Form A', f.A, f.AKey], ['Form B', f.B, f.BKey]])}</div></div></section>`;
    GR.forEach(([g]) => {
      const parts = AA.stepChecks(T, slug, g), pq = AA.pathQuizzes(W, slug, g);
      if (!parts.length && !pq.length) return;
      h += `<section class="al-blk"><div class="al-bh" style="background:${s[3]}"><span class="al-bt">${esc(gname(g))} step</span><span class="al-bw">Exit: 80% overall and every key skill</span></div>`;
      // the three-part block on every assessment row (Tim, 19 Dec, 15c + 15d Design 3): the switch, then Paper | On the board | Key
      const row = (cls, chip, title, sub, forms) => `<div class="al-row ${cls}"><span class="al-wk"></span><div class="al-main"><div class="al-head">${chip}<span class="al-rt al-rq">${title}</span>${sub ? `<span class="al-rs">${sub}</span>` : ''}</div>${AA.block3(forms)}</div></div>`;
      parts.forEach(p => { const nm = parts.length > 1 ? ' · ' + p.name : '';
        h += row('al-c-green', AA.chip('step'), esc(gname(g)) + ' step check: Before' + esc(nm), 'First day', [['Before', p.before, p.beforeKey]]); });
      if (pq.length) h += `<div class="al-row al-c-teal"><span class="al-wk"></span><div class="al-main"><div class="al-head">${AA.chip('quiz', 'PATHWAY QUIZ')}<span class="al-rt al-rq">Weekly quizzes</span><span class="al-rs">On each review day · tap a quiz</span></div><div class="al-qw">${quizChips(pq.map(q => ({ kind: 'pathway', title: q.title, subtitle: q.sub, topic: q.topic, questions: q.questions, files: { paper: q.paper, key: q.key } })))}</div></div></div>`;
      parts.forEach(p => { const nm = parts.length > 1 ? ' · ' + p.name : '';
        h += row('al-c-green', AA.chip('step'), esc(gname(g)) + ' step check: After' + esc(nm), p.afterB ? 'Last day · After A for everyone · After B for missed skills only' : 'Last day · After A',
          [['After A', p.afterA, p.afterAKey], ['After B', p.afterB, p.afterBKey]]); });
      h += '</section>';
    });
    // Tim, 25 Dec ("Both tests"): what an Intervention group takes at the end of a domain
    h += `<section class="al-blk al-place" data-al-end><div class="al-bh"><span class="al-bt">End of the domain: two tests</span><span class="al-bw">Both are required for Intervention groups</span></div>` +
      `<div class="al-row al-c-violet"><span class="al-wk"></span><div class="al-main"><div class="al-head">${AA.chip('strand', 'STRAND RETEST')}<span class="al-rt">1. Strand retest: ${esc(s[1])}</span><span class="al-rs">Form B · the school day before the domain assessment</span></div>${AA.block3([['Form B', f.B, f.BKey]])}</div></div>` +
      `<div class="al-row al-c-red"><span class="al-wk"></span><div class="al-main"><div class="al-head">${AA.chip('domain')}<span class="al-rt">2. Domain assessment of the grade</span><span class="al-rs">The last school day of the domain · open your grade's page to print it</span></div></div></div></section>`;
    return h + ctBlock(ctRow('Intervention only', 'Every strand and step, PK4 to Grade 5', xl('Download', CT('intervention')))) + trackerStrand(slug);
  }

  function homeHtml(d) {
    const T = d.T || {}, W = d.W || {};
    let h = rule() + A().namesKey() + `<div class="al-lbl al-sec">GRADE LEVEL PATHWAY · ONE PAGE PER GRADE</div><div class="al-cards">`;
    GR.forEach(([g, l, n, c, t]) => { const B = gradeData(d, g, 'standard'), ex = B.filter(b => b.exam).length, u = B.reduce((m, b) => m + b.units.length, 0), q = B.reduce((m, b) => m + b.quizzes.length, 0);
      h += `<button type="button" class="al-gc" data-al-grade="${g}" style="background:${c};color:#1A1614"><span class="al-gn">${esc(l)}</span><span class="al-gnm">${esc(n)}</span><span class="al-gsm">${ex ? plural(ex, 'domain assessment') + ' · ' : ''}${plural(u, 'unit assessment')} · ${q} weekly quizzes</span></button>`; });
    h += `<div class="al-gc al-gnote"><span class="al-gnm">Each grade page</span><span class="al-gsm">has three tabs: Standard, Priority and Essential. Pick the one your class or group follows.</span></div></div>`;
    h += `<div class="al-lbl al-sec">INTERVENTION PATHWAY · ONE PAGE PER STRAND</div><div class="al-cards">`;
    ST.forEach(([s, n, c]) => { const R = (((T.rung_tests || {}).rungs) || []).filter(r => r.strand === s), gs = GR.map(x => x[0]).filter(g => R.some(r => r.grade === g));
      const q = ((W.quizzes) || []).filter(x => x.kind === 'pathway' && x.strand === s).length;
      h += `<button type="button" class="al-sc" data-al-strand="${s}" style="border-left-color:${c}"><span class="al-gnm">${esc(n)}</span><span class="al-gsm">Strand assessment · ${plural(gs.length, 'step')}${gs.length ? ' (' + gname(gs[0]) + ' to ' + gname(gs[gs.length - 1]) + ')' : ''} · ${q} pathway quizzes</span></button>`; });
    return h + '</div>' + trackerHtml();
  }

  // Skills tracker (Tim 17 Dec): per-student record of skills done on my own, from the assessments. Paper books (CCSS, EE) and
  // blank Excel workbooks the teacher keeps; nothing is saved on the site. Files: lessons/tests/skills-tracker/ (lessons/_kit/tracker/).
  const TK = 'lessons/tests/skills-tracker/';
  const xl = (label, f) => `<a class="as-b" href="${esc(A().url ? A().url(TK + f) : TK + f)}" download>${esc(label)}</a>`;
  // Class tracker (Ana, 28 Dec 2026): one Excel file per class, scores + standards + groups; and one for Intervention only (build_class.py).
  const CT = k => 'class-tracker-' + k.toLowerCase() + '.xlsx';
  const ctRow = (title, sub, btns) => `<div class="al-row al-c-green">${tag('al-green', 'EXCEL')}<span class="al-rt">${title}</span><span class="al-rs">${sub}</span><span class="al-bs">${btns}</span></div>`;
  const ctBlock = rows => `<section class="al-blk" data-al-class><div class="al-bh" style="background:#DDE8D3"><span class="al-bt">Class tracker</span><span class="al-bw">Scores, standards and groups in one file · keep it on your computer, nothing is saved here</span></div>${rows}</section>`;
  function classHome() {
    return `<div class="al-lbl al-sec">CLASS TRACKER · ONE EXCEL FILE FOR YOUR CLASS, ALL YEAR</div>` + ctBlock(
      ctRow('Pick your grade', 'Both pathways, with or without groups', GR.map(([g, l]) => xl(l, CT(g)).replace('<a ', `<a aria-label="Class tracker, ${gname(g)}" `)).join('')) +
      ctRow('Intervention only', 'Every strand and step, PK4 to Grade 5', xl('Download', CT('intervention'))));
  }
  function trackerHtml() {
    const AA = A();
    return classHome() + `<div class="al-lbl al-sec">SKILLS TRACKER · ONE PER STUDENT · WHICH SKILLS THEY DO ON THEIR OWN</div>` +
      `<section class="al-blk"><div class="al-bh" style="background:#FFF4DC"><span class="al-bt">Skills I can do on my own</span><span class="al-bw">One page per strand, PK4 to Grade 5 · mark it from the codes on every assessment</span></div>` +
      `<div class="al-row al-c-violet">${tag('al-violet', 'PAPER')}<span class="al-rt">CCSS book (PK4 to Grade 5)</span><span class="al-rs">3 dated checks + On my own date</span><span class="al-bs">${AA.btn('Open', TK + 'ccss-tracker.pdf')}${AA.printBtn('Print', TK + 'ccss-tracker.pdf')}</span></div>` +
      `<div class="al-row al-c-violet">${tag('al-violet', 'PAPER')}<span class="al-rt">EE book (Essential Elements, K to Grade 5)</span><span class="al-rs">Same layout with EE codes</span><span class="al-bs">${AA.btn('Open', TK + 'ee-tracker.pdf')}${AA.printBtn('Print', TK + 'ee-tracker.pdf')}</span></div>` +
      `<div class="al-row al-c-green">${tag('al-green', 'EXCEL')}<span class="al-rt">Class sheet</span><span class="al-rs">Standards only, no scores · CCSS and EE tabs + Summary</span><span class="al-bs">${xl('Download', 'skills-tracker-class.xlsx')}</span></div>` +
      `<div class="al-row al-c-green">${tag('al-green', 'EXCEL')}<span class="al-rt">One tab per student</span><span class="al-rs">Like the paper sheet, with dates + Summary</span><span class="al-bs">${xl('CCSS', 'skills-tracker-students-ccss.xlsx')}${xl('EE', 'skills-tracker-students-ee.xlsx')}</span></div></section>`;
  }
  function trackerStrand(slug) {
    const AA = A();
    return `<section class="al-blk"><div class="al-bh" style="background:#FFF4DC"><span class="al-bt">Skills tracker for this strand</span><span class="al-bw">One per student · which skills they do on their own</span></div>` +
      `<div class="al-row al-c-violet">${tag('al-violet', 'PAPER')}<span class="al-rt">CCSS sheet</span><span class="al-rs">PK4 to Grade 5</span><span class="al-bs">${AA.btn('Open', TK + 'ccss-' + slug + '.pdf')}${AA.printBtn('Print', TK + 'ccss-' + slug + '.pdf')}</span></div>` +
      `<div class="al-row al-c-violet">${tag('al-violet', 'PAPER')}<span class="al-rt">EE sheet</span><span class="al-rs">Essential Elements, K to Grade 5</span><span class="al-bs">${AA.btn('Open', TK + 'ee-' + slug + '.pdf')}${AA.printBtn('Print', TK + 'ee-' + slug + '.pdf')}</span></div></section>`;
  }

  const PK = 'awsaj_assess_pace';
  const getPace = () => { try { const p = localStorage.getItem(PK); return PACE.some(x => x[0] === p) ? p : 'standard'; } catch (e) { return 'standard'; } };
  const loading = el => { el.innerHTML = '<p class="al-load">Loading the assessments…</p>'; };
  function grade(el, g) {
    loading(el);
    Promise.all([A().load(''), cal()]).then(([d]) => {
      const draw = () => { el.innerHTML = gradeHtml(d, g, getPace()); };
      draw();
      el.onclick = e => { const b = e.target.closest('[data-al-pace]'); if (!b) return; try { localStorage.setItem(PK, b.dataset.alPace); } catch (er) { } draw(); };
    });
  }
  function strand(el, slug) { loading(el); A().load('').then(d => { el.innerHTML = strandHtml(d, slug); }); }
  function home(el, on) {
    loading(el);
    A().load('').then(d => {
      el.innerHTML = homeHtml(d);
      el.onclick = e => { const g = e.target.closest('[data-al-grade]'), s = e.target.closest('[data-al-strand]');
        if (g && on && on.onGrade) on.onGrade(g.dataset.alGrade); if (s && on && on.onStrand) on.onStrand(s.dataset.alStrand); };
    });
  }
  window.AwsajAssessLib = { home, grade, strand, STRANDS: ST, GRADES: GR };
})();
