/* The Intervention pathway: the static pages /lessons/intervention/ (all 8 strands) and /lessons/intervention/<strand-slug>/
   (one ladder), and the same ladder inside the home app (index.html, MaStrand calls window.AwsajPathway.mount).
   Data: pathways.json (built by build_pathways.py), clips.json (the paperclips, built by build_clips.js from the grade level
   Weekly Pacing), home/hw_index.json (HW).
   The look is the grade level pathway's (Tim, 5 Dec: "look like the grade level pathway as much as possible"): the same
   classes as the grade level lesson list (home/lessonlist.css), in order top to bottom: the strand assessment (1 Before the
   unit), then one card per grade (2 First day: rung pre-assessment), one row per lesson (Sheet, Slides, Print, Group, HW,
   Parts and the paperclip), and 3 Last day · STOP (rung post-assessment); a grade marker on the left of each grade. */
(function () {
  'use strict';
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const P = {
    dots: 'M6 6h.01M12 6h.01M18 6h.01M6 12h.01M12 12h.01M18 12h.01M6 18h.01M12 18h.01M18 18h.01', plusminus: 'M7 4v8M3 8h8M14 17h7',
    times: 'M5 5l6 6M11 5l-6 6M14 15h7M17.5 12v.01M17.5 18v.01', algebra: 'M8 21s-4-3-4-9 4-9 4-9M16 3s4 3 4 9-4 9-4 9M15 9l-6 6M9 9l6 6', bars: 'M4 6h16v4H4zM4 14h7v4H4zM13 14h7v4h-7z', ruler: 'M3 17L17 3l4 4L7 21zM7 13l2 2M10 10l2 2M13 7l2 2',
    shape: 'M12 3l9 16H3z', sheet: 'M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7zM14 2v4a2 2 0 0 0 2 2h4M10 9H8M16 13H8M16 17H8',
    print: 'M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6M7 14h10v8H7z', group: 'M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 3a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75', chart: 'M4 20V10M10 20V4M16 20v-7M2 20h20', play: 'M7 4l13 8-13 8z', home: 'M3 11l9-7 9 7M5 10v10h14V10', prev: 'M15 5l-7 7 7 7', info: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 11v5M12 8v.01', 'chevron-down': 'M6 9l6 6 6-6', 'chevrons-up-down': 'M7 15l5 5 5-5 M7 9l5-5 5 5', 'chevrons-down-up': 'M7 20l5-5 5 5 M7 4l5 5 5-5',
    clip: 'M21.44 11.05l-9.19 9.19a6 6 0 0 1-8.49-8.49l8.57-8.57A4 4 0 1 1 18 8.84l-8.59 8.57a2 2 0 0 1-2.83-2.83l8.49-8.48', parts: 'M4 5h16M4 12h16M4 19h10'
  };
  const ic = (n, s = 22) => `<svg viewBox="0 0 24 24" width="${s}" height="${s}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="${P[n] || P.dots}"/></svg>`;
  const GNAME = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' };
  const GSHORT = g => (g === 'PK' ? 'PK4' : g);
  const US = t => String(t).replace(/\b(R|r)ecognis/g, '$1ecogniz').replace(/\b(O|o)rganis/g, '$1rganiz').replace(/\b(C|c)olour/g, '$1olor').replace(/metre/g, 'meter').replace(/Metre/g, 'Meter').replace(/litre/g, 'liter').replace(/Litre/g, 'Liter');
  const plural = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
  const slugOf = p => String(p || '').replace(/\/$/, '').split('/').pop();
  const store = { get(k, d) { try { const v = localStorage.getItem(k); return v == null ? d : v; } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem(k, v); } catch (e) { } } };

  // ---- data shared by every ladder on the page
  const cache = {};
  const getJson = u => (cache[u] = cache[u] || fetch(u).then(r => (r.ok ? r.json() : null)).catch(() => null));
  const clipsOf = root => getJson(root + 'lessons/intervention/clips.json').then(d => (d && d.clips) || {});
  const hwOf = root => getJson(root + 'home/hw_index.json').then(d => (d && d.hw) || {});

  // ---- the paperclip: the lesson's outside resources from the grade level Weekly Pacing (Tim, 5 Dec). Not here: the
  // presentation, student sheet, print and extra practice (buttons on the row) and the Tools (handoff/intervention-look/TOOLS.csv)
  const TONE = { 'TEACH THE LESSON': '#1565C0', 'PUPIL PRACTICE': '#00838F', 'INSTRUCTIONAL ASSISTANT / PRE-TEACH': '#6A1B9A', EXTRA: '#6F6556', 'WHITE ROSE MATHS': '#1D6E63',
    TWINKL: '#0E7C77', 'TEACHER PD · SHORT WHITE ROSE VIDEOS': '#00838F', 'PRACTICE · IXL': '#1B7A3D', 'WORKSHEETS · MATHWORKSHEETS4KIDS': '#2E7D32', 'STANDARDS · CC + EE': '#4F473F' };
  const LABEL = { 'TEACH THE LESSON': 'White Rose · Teach the lesson', 'PUPIL PRACTICE': 'White Rose · Pupil practice', 'INSTRUCTIONAL ASSISTANT / PRE-TEACH': 'White Rose · Instructional assistant / pre-teach',
    EXTRA: 'White Rose · Extra', 'WHITE ROSE MATHS': 'White Rose · Sign in', 'TEACHER PD · SHORT WHITE ROSE VIDEOS': 'White Rose · Teacher PD, short videos', TWINKL: 'Twinkl',
    'PRACTICE · IXL': 'IXL skills', 'WORKSHEETS · MATHWORKSHEETS4KIDS': 'Worksheets · MathWorksheets4Kids (WR4K)', 'STANDARDS · CC + EE': 'Standards · CC + EE' };
  const ia = t => String(t).replace(/\bTA ANS\b/, 'INSTRUCTIONAL ASSISTANT ANSWERS').replace(/\bTA\b/g, 'INSTRUCTIONAL ASSISTANT');
  const iaTip = t => String(t).replace(/\bTA\b/g, 'Instructional assistant');
  const clipCount = c => (c ? c.secs.reduce((a, s) => a + (s.links || []).length + (s.ws ? s.ws.c.length + s.ws.p.length + s.ws.r.length : 0), 0) : 0);
  function clipHtml(c, title) {
    const sec = s => { const tone = TONE[s.h] || '#4F473F', lab = LABEL[s.h] || s.h;
      let body = '';
      if (s.links) body = `<div class="pwl-chips">${s.links.map(l => `<a class="pwl-c${/^★/.test(l.t) ? ' star' : /TWINKL/.test(l.t) ? ' fill' : ''}" href="${esc(l.u)}" target="_blank" rel="noopener noreferrer" title="${esc(iaTip(l.tip || ''))}">${esc(ia(l.t))}</a>`).join('')}</div>`;
      else if (s.chips) body = `<div class="pwl-chips">${s.chips.map(t => `<span class="pwl-c std">${esc(t)}</span>`).join('')}</div>`;
      else if (s.ws) body = [['c', 'Practise this skill'], ['p', 'Prerequisite skills'], ['r', 'Related skills']].filter(([k]) => s.ws[k].length).map(([k, lab2]) =>
        `<div class="pwl-sh" style="--tone:${tone};margin-top:8px;font-weight:600">${lab2} (${s.ws[k].length})</div>` + s.ws[k].map(([t, u, key, g]) => `<div class="pwl-ws"><a class="w" href="${esc(u)}" target="_blank" rel="noopener noreferrer">${esc(t)}${g ? `<small>${esc(GSHORT(g))}</small>` : ''}</a>${key ? `<a class="pwl-c" style="--tone:${tone}" href="${esc(key)}" target="_blank" rel="noopener noreferrer" title="Answer key">KEY</a>` : ''}</div>`).join('')).join('');
      return `<div class="pwl-sec" data-clip-sec="${esc(s.h)}" style="--tone:${tone}"><div class="pwl-sh">${esc(lab)}</div>${body}</div>`; };
    return `<div class="pwl-ph"><div><small>${esc(c.sub || 'Weekly Pacing paperclip')}</small><b>${esc(title)}</b></div><button type="button" class="pwl-x" data-pop-close aria-label="Close">×</button></div>` +
      `<div class="pwl-pb">${(c.notes || []).map(n => `<p class="pwl-note">${esc(n.replace(/ from the ▶ READY box above \([^)]*\)/, ' from its row on this page (Slides, Sheet, Print)'))}</p>`).join('')}${c.secs.map(sec).join('')}` +
      `<p class="pwl-pn">The same resources as this lesson's paperclip in the grade level Weekly Pacing (${esc(c.src || '')}). The lesson itself (Slides, Sheet, Print, extra practice) is on the row.</p></div>`;
  }

  // ---- one pop-up at a time, anchored to its button
  let pop = null, popBtn = null;
  function closePop() { if (pop) { pop.remove(); pop = null; } if (popBtn) { popBtn.setAttribute('aria-expanded', 'false'); const b = popBtn; popBtn = null; return b; } return null; }
  function openPop(b, html, cls, label) {
    closePop();
    pop = document.createElement('div'); pop.className = 'pwl-pop' + (cls ? ' ' + cls : ''); pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', label);
    pop.innerHTML = html; document.body.appendChild(pop);
    const r = b.getBoundingClientRect(), W = pop.offsetWidth, sx = window.scrollX || 0, sy = window.scrollY || 0, VW = document.documentElement.clientWidth;
    pop.style.left = Math.max(8 + sx, Math.min(r.right + sx - W, sx + VW - W - 8)) + 'px';
    const below = r.bottom + 6, H = pop.offsetHeight, VH = window.innerHeight;
    pop.style.top = (below + H > VH - 8 && r.top - H - 6 > 8 ? r.top - H - 6 + sy : below + sy) + 'px';
    popBtn = b; b.setAttribute('aria-expanded', 'true');
    const x = pop.querySelector('[data-pop-close]'); if (x) x.focus({ preventScroll: true });
  }
  let globalOn = false;
  function globalWire() {
    if (globalOn) return; globalOn = true;
    document.addEventListener('click', e => {
      if (!pop) return;
      if (e.target.closest && e.target.closest('[data-pop-close]')) { const b = closePop(); if (b) b.focus(); return; }
      if (!pop.contains(e.target) && !(popBtn && popBtn.contains(e.target))) closePop();
    });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && pop) { const b = closePop(); if (b) b.focus(); } });
  }

  // ---- Parts on the strand pages (the home app opens its own Parts dialog, home/home.js): Warm-up, Lesson, Exit ticket,
  // Homework and Practice, each opening its slides or its paper
  function partsHtml(L, root, pj, secs) {
    const paper = key => { const pt = ((pj && pj.parts) || []).find(x => x.key === key); return pt && pt.levels ? pt.levels.core || '' : ''; };
    const pl = (src, print) => root + 'lessons/paper/?src=' + encodeURIComponent(src) + (print ? '&print=sheet.html' : '');
    const slide = sec => (secs && secs[sec] ? root + L.path + '#slide=' + secs[sec] + '&slides' : '');
    const a = (label, h, pri) => (h ? `<a class="${pri ? 'pri' : ''}" href="${esc(h)}" target="_blank" rel="noreferrer" data-part-act="${label.toLowerCase()}">${label}</a>` : '<i>coming</i>');
    const wu = paper('warmup'), hw = paper('homework');
    const rows = [['warmup', 'Warm-up', wu ? 'The warm-up paper' : "The lesson's warm-up page", [a('Slides', wu ? pl(wu) : slide('Warm-up') || root + L.path + '#slides', 1), a('Print', wu ? pl(wu, 1) : root + L.path + '#print')]],
      ['lesson', 'Lesson', 'I Do, We Do, You Do', [a('Slides', root + L.path + '#slides', 1), a('Print', root + L.path + '#print')]],
      ['exit', 'Exit ticket', 'The last check, one per student', [a('Slides', slide('Exit'), 1), a('Print', root + L.path + '#print')]],
      ['homework', 'Homework', 'To take home', hw ? [a('Slides', pl(hw), 1), a('Print', pl(hw, 1))] : [a('Slides', ''), '']],
      ['practice', 'Practice', 'Extra Practice: more problems for early finishers or another day', L.extra ? [a('Slides', root + L.path + '#extra', 1), a('PDF', root + L.extra)] : [a('Slides', ''), '']]];
    return `<div class="pwl-ph"><div><small>Parts</small><b>${esc(L.title)}</b></div><button type="button" class="pwl-x" data-pop-close aria-label="Close">×</button></div><div class="pwl-pb" data-parts-list>` +
      rows.map(([k, n, sub, acts]) => `<div class="pwl-prow" data-part-row="${k}"><span><b>${n}</b><small>${sub}</small></span>${acts.join('')}</div>`).join('') + '</div>';
  }
  function openParts(b, L, root) {
    const k = slugOf(L.path);
    Promise.all([getJson(root + 'lessons/papers/' + k + '/parts.json'),
      (cache['sec:' + L.path] = cache['sec:' + L.path] || fetch(root + L.path + 'index.html').then(r => (r.ok ? r.text() : '')).then(t => { const o = {}, re = /data-sec="([^"]+)"/g; let m, i = 0; while ((m = re.exec(t))) { i++; if (!(m[1] in o)) o[m[1]] = i; } return o; }).catch(() => ({}))),
      // the extra practice PDF only when it is there (a few lessons list one that is not built yet)
      L.extra ? fetch(root + L.extra, { method: 'HEAD' }).then(r => r.ok).catch(() => false) : false])
      .then(([pj, secs, hasX]) => openPop(b, partsHtml(Object.assign({}, L, { extra: hasX ? L.extra : '' }), root, pj, secs), 'parts', 'Parts: ' + L.title));
  }

  // ---- the ladder of one strand, as HTML. ctx: {s, pw, by, AT, root, strandHref(id), parts(L)|null, clips, hw}
  function ladder(ctx) {
    const { s, pw, by, root } = ctx, A = window.AwsajAssess, T = (ctx.AT && ctx.AT.T) || {};
    if (A && A.setPrefix) A.setPrefix(root);                 // the assessment links are site-relative
    const href = x => (x.strand === s.id ? '' : ctx.strandHref(x.strand)) + '#step-' + x.step;
    const sname = id => (pw.strands.find(q => q.id === id) || {}).name || id;
    const links = (lab, l) => (l && l.length ? `<small class="pwl-bo">${lab} ${l.map(x => `<a href="${esc(href(x))}">${esc(x.title)}${x.strand !== s.id ? ` (${esc(sname(x.strand))})` : ''}</a>`).join(', ')}</small>` : '');
    const full = store.get('awsajPathway:view', 'crit') === 'full';
    const isC = st => !!(st.critical || st.connection);
    const nX = s.rungs.reduce((a, r) => a + r.steps.filter(t => t.connection).length, 0), nC = s.rungs.reduce((a, r) => a + r.steps.filter(t => t.critical).length, 0), nA = s.rungs.reduce((a, r) => a + r.steps.length, 0);
    const nLes = (r, crit) => r.steps.filter(st => !crit || isC(st)).reduce((a, st) => a + Math.max(1, st.lessons.length), 0);
    const cnt = (r, w) => `<span class="pwl-nc">${plural(nLes(r, true), w)}</span><span class="pwl-nf">${plural(nLes(r, false), w)}</span>`;
    // a lesson row: the grade level row (MA_ROW_BTNS in index.html) plus Parts and the paperclip
    const lb = (h, n, label, title, cls, data) => `<a class="ll-b${cls ? ' ' + cls : ''}" href="${esc(h)}" target="_blank" rel="noreferrer" title="${title}"${data || ''}>${ic(n, 18)}${label}</a>`;
    const row = (st, id, r) => {
      const l = by[id], many = st.lessons.length > 1;
      const meta = [st.unit ? `<i>Unit: ${esc(st.unit_name || st.unit)}</i>` : '', st.unit ? esc(st.unit) : '', esc(st.ccss)].filter(Boolean).join(' · ') +
        (st.critical ? ` <span class="pwl-tag c" title="${st.critical_from ? 'Essential pacing step (no power standards are marked for this grade)' : 'Power standard on the pacing guide'}">Critical</span>` : '') +
        (st.connection ? ` <span class="pwl-tag x" title="Not a power standard, but a critical step needs it first">Connection</span>` : '');
      const t = `<div class="t"><b>${esc(many && l ? US(l.title) : st.title)}</b><small>${meta}</small>${links('Builds on:', st.builds_on)}${links('Needed for:', st.needed_for)}</div>`;
      if (!l) return `<div class="ll-ls" data-lesson-row="${esc(id)}">${t}<span class="ll-none">${esc(US(id.replace(/_/g, ' ')))}: not built yet</span></div>`;
      const p = root + l.path, k = slugOf(l.path), c = ctx.clips[k], n = clipCount(c), hw = ctx.hw[k];
      const b = (l.sheet ? lb(p + '#sheet', 'sheet', 'Sheet', 'The student sheet, in the lesson (Sheet view)', '', ` data-sheet-lesson="${esc(l.path)}"`) : '') +
        lb(p + '#slides', 'play', 'Slides', 'The lesson slides, with pens, tools and teacher notes', 'pri', ` data-lesson="${esc(id)}" data-open-lesson="${esc(l.path)}"`) +
        lb(p + '#print', 'print', 'Print', 'Print: tick the parts you want, then print or save as PDF', '', ` data-print-lesson="${esc(l.path)}"`) +
        lb(p + 'group.html', 'group', 'Group', 'Group view: one page for the adult leading one group', '', ` data-group-view="${esc(l.path)}"`) +
        (hw ? lb(root + 'lessons/paper/?src=' + encodeURIComponent(hw), 'sheet', 'HW', "Homework: this lesson's homework paper, in the player", '', ` data-hw-lesson="${esc(l.path)}"`)
          : `<span class="ll-b ll-off" data-hw-lesson="${esc(l.path)}" aria-disabled="true" title="Homework: coming">${ic('sheet', 18)}HW · coming</span>`) +
        `<button type="button" class="ll-b" data-parts="${esc(l.path)}" data-grade="${r.grade}" aria-haspopup="dialog" title="Parts: warm-up, lesson, exit ticket, homework, practice">${ic('parts', 18)}Parts</button>` +
        (n ? `<button type="button" class="ll-b pwl-clip" data-clip="${esc(k)}" aria-haspopup="dialog" aria-expanded="false" aria-label="Paperclip: ${n} outside resources" title="Paperclip: the White Rose files, Twinkl, IXL and worksheets for this lesson (${n})">${ic('clip', 18)}<b>${n}</b></button>`
          : `<span class="ll-b pwl-clip ll-off" data-clip-none="${esc(k)}" aria-disabled="true" title="No outside resources for this lesson in the grade level Weekly Pacing yet">${ic('clip', 18)}<b>0</b></span>`);
      return `<div class="ll-ls" data-lesson-row="${esc(id)}">${t}<div class="ll-lb">${b}</div></div>`;
    };
    const step = (st, r) => `<div id="step-${esc(st.step)}" class="pw-step ${esc(st.kind)}${isC(st) ? ' crit' : ''}" data-step="${st.level}" data-kind="${esc(st.kind)}" data-critical="${st.critical ? 1 : st.connection ? 2 : 0}">${st.lessons.length ? st.lessons.map(id => row(st, id, r)).join('') : row(st, st.step, r)}</div>`;
    const stepBox = (num, kind, when, what, html) => `<div class="as-step as-${kind}"><div class="as-when"><span class="as-num">${num}</span>${esc(when)}</div>${what ? `<div class="as-what">${esc(what)}</div>` : ''}<div class="as-btns">${html || '<span class="as-none">coming</span>'}</div></div>`;
    // 1 Before the unit: the strand assessment, Form A and Form B alternating from unit to unit
    const sf = A && A.pick ? A.pick(A.strandTest(T, s.id)) : {};
    const sHtml = A && A.strandStep ? A.strandStep(T, s.id).html : '';
    const before = `<section class="ll-wk pwl-wk pwl-strand" data-before="${esc(s.id)}"><div class="rail"><b class="mono pwl-mk">Start</b><small>Before each unit</small></div><div class="ll-items">` +
      `<div class="ll-ub pwl-before pwl-strand" data-strand-test="${esc(s.id)}"><div class="k">Strand assessment · ${esc(s.name)}</div>` +
      `<div class="as-strip">${stepBox(1, 'strand', 'Before the unit', 'Strand assessment: ' + s.name, sHtml)}</div>` +
      `<p class="n">Alternate the forms from unit to unit: Form A before one unit, Form B before the next. The result tells you which grade below each student starts at.</p></div></div></section>`;
    // one card per grade: First day (rung pre-assessment), the lessons, Last day · STOP (rung post-assessment)
    const nR = s.rungs.length;
    const card = (r, i) => {
      const rt = A && A.rungTests ? A.rungTests(T, s.id, r.grade, s.name) : [], f = A && A.pick ? A.pick(rt) : {};
      const pp = A && A.prePostSteps ? A.prePostSteps(rt, 'Rung') : [{}, {}];
      const ut = A && A.unitIds ? A.unitIds(T, s.id, r.grade).map(id => A.unitTests(T, id, 'Standard')[0]).filter(Boolean) : [];
      const ck = A && A.ckBtn ? A.ckBtn('rung:' + s.id + ':' + r.grade, [{ label: 'Strand assessment', when: 'Before the unit (Form A or Form B)', href: sf.A || sf.B, kind: 'strand' },
        { label: 'Rung pre-assessment', when: 'First day', href: f.pre, kind: 'unit' }, { label: 'Rung post-assessment', when: 'Last day', href: f.post, kind: 'stop' }]) : '';
      const more = ut.length && A ? `<details class="as-more" data-more-tests="${r.grade}"><summary>More assessments: grade level rung assessments (${ut.length})</summary>` +
        ut.map(u => { const g = A.pick(u.links); return `<div class="as-mrow"><b>${esc(u.unit)}${u.name ? ' · ' + esc(u.name) : ''}</b>${A.btn('Pre-assessment', g.pre)}${A.btn('Post-assessment', g.post)}${A.keys([['Pre-assessment key', g.preKey], ['Post-assessment key', g.postKey]])}</div>`; }).join('') + '</details>' : '';
      const crit = r.steps.filter(x => x.critical).length, conn = r.steps.filter(x => x.connection).length;
      return `<section class="ll-wk pwl-wk pw-rung pwl-g${r.grade}" data-grade="${r.grade}" data-rung="${r.grade}" data-open="0"><div class="rail"><b class="mono pwl-mk">${esc(GSHORT(r.grade))}</b><small>${cnt(r, 'lesson')}</small></div><div class="ll-items">` +
        `<div class="ll-ub pwl-card pwl-g${r.grade}" data-rung-card="${r.grade}"><div class="k"><span>Grade rung ${i + 1} of ${nR} · First day to Last day</span>${ck}</div>` +
        `<button type="button" class="pw-rh" aria-expanded="false" title="Open or close this grade: its lessons"><span class="pwl-h"><span>${esc(GNAME[r.grade] || r.grade)}${r.name && r.name !== GNAME[r.grade] && r.name !== r.grade ? ':' : ''}</span>${r.name && r.name !== GNAME[r.grade] && r.name !== r.grade ? ' ' + esc(r.name) : ''}</span><span class="pw-chev">${ic('chevron-down', 24)}</span></button>` +
        `<div class="s"><b>${cnt(r, 'lesson')}</b> · ${crit} critical + ${plural(conn, 'connection')} · ${r.steps.length} in the full chain</div>` +
        `<div class="as-strip" data-rung-tests="${r.grade}">${stepBox(2, 'unit', 'First day', 'Rung pre-assessment', pp[0].html)}</div>${more}</div>` +
        `<button type="button" class="pwl-fold" data-open-rung="${r.grade}">${ic('chevrons-up-down', 20)}<span>${cnt(r, 'lesson')} <small>· open to see them, in order</small></span></button>` +
        `<div class="pw-body"><div class="pw-ls">${r.steps.map(st => step(st, r)).join('')}</div></div>` +
        `<div class="ll-ue pwl-g${r.grade}" data-rung-stop="${r.grade}"><div class="as-strip">${stepBox(3, 'stop', 'Last day · STOP', 'End of ' + (GNAME[r.grade] || r.grade) + (r.name && r.name !== GNAME[r.grade] && r.name !== r.grade ? ': ' + r.name : '') + '. Rung post-assessment', pp[1].html)}</div></div>` +
        `</div></section>`;
    };
    const when = A && A.WHEN ? `<section class="pw-when" id="pw-when"><h2>${ic('info', 20)} When to give the assessments</h2>
      <p><b>Intervention pathway</b> (this page): ${A.WHEN.intervention.map(esc).join(' ')}</p>
      <p><b>Grade level pathway</b>: ${A.WHEN.grade.map(esc).join(' ')}</p></section>` : '';
    const ctl = `<div class="pwl-ctl"><div class="pw-views" role="group" aria-label="Which steps"><button type="button" data-view="crit" aria-pressed="${!full}"><b>Critical path</b><span>${nC} power standards + ${nX} connections</span></button><button type="button" data-view="full" aria-pressed="${full}"><b>Full chain</b><span>all ${nA} steps</span></button></div>` +
      `<div class="pw-oc" role="group" aria-label="Grades"><button type="button" data-oc="1">${ic('chevrons-up-down', 18)} Open all</button><button type="button" data-oc="0">${ic('chevrons-down-up', 18)} Close all</button></div></div>`;
    return when + ctl + `<div class="ll-tl pw-ladder">${before}${s.rungs.map(card).join('')}</div>`;
  }

  // ---- the events of one ladder (el holds it)
  function wire(el, ctx) {
    globalWire();
    const s = ctx.s, OK = 'awsajPathway:open:' + s.id;
    el.classList.add('pwl'); el.dataset.view = store.get('awsajPathway:view', 'crit') === 'full' ? 'full' : 'crit';
    let openSet = []; try { openSet = JSON.parse(store.get(OK, '[]')); } catch (e) { }
    const setOpen = (li, on) => { li.dataset.open = on ? '1' : '0'; li.querySelector('.pw-rh').setAttribute('aria-expanded', on ? 'true' : 'false'); };
    const saveOpen = () => store.set(OK, JSON.stringify([...el.querySelectorAll('.pw-rung[data-open="1"]')].map(x => x.dataset.grade)));
    el.querySelectorAll('.pw-rung').forEach(li => setOpen(li, openSet.includes(li.dataset.grade)));
    if (el.__pwl) return; el.__pwl = true;
    el.addEventListener('click', e => {
      ctx = el.__pwlCtx || ctx;
      const v = e.target.closest('[data-view]');
      if (v && el.contains(v) && v.closest('.pw-views')) { const f = v.dataset.view === 'full'; el.dataset.view = f ? 'full' : 'crit';
        el.querySelectorAll('.pw-views [data-view]').forEach(x => x.setAttribute('aria-pressed', String(x === v))); store.set('awsajPathway:view', f ? 'full' : 'crit'); return; }
      const h = e.target.closest('.pw-rh, [data-open-rung]'); if (h) { const li = h.closest('.pw-rung'); setOpen(li, li.dataset.open !== '1'); saveOpen(); return; }
      const oc = e.target.closest('[data-oc]'); if (oc) { el.querySelectorAll('.pw-rung').forEach(li => setOpen(li, oc.dataset.oc === '1')); saveOpen(); return; }
      const c = e.target.closest('[data-clip]');
      if (c) { e.preventDefault(); if (popBtn === c) { closePop(); return; } const k = c.dataset.clip, cl = ctx.clips[k];
        const t = (c.closest('.ll-ls').querySelector('.t b') || {}).textContent || k; openPop(c, clipHtml(cl, t), '', 'Paperclip: ' + t); return; }
      const pb = e.target.closest('[data-parts]');
      if (pb) { e.preventDefault(); const l = Object.values(ctx.by).find(x => x.path === pb.dataset.parts); if (!l) return;
        const L = { path: l.path, sheet: l.sheet, extra: l.extra, title: US(l.title), kind: 'intervention', grade: pb.dataset.grade };
        if (popBtn === pb) { closePop(); return; }
        if (ctx.parts) { closePop(); ctx.parts(L); } else openParts(pb, L, ctx.root); }
    });
  }
  // a #step- link opens its grade and shows the step
  function goStep(el) {
    if (!/^#step-/.test(location.hash)) return; const st = document.getElementById(decodeURIComponent(location.hash.slice(1))); if (!st || !el.contains(st)) return;
    const li = st.closest('.pw-rung'); if (li && li.dataset.open !== '1') { const h = li.querySelector('.pw-rh'); if (h) h.click(); }
    if (!st.classList.contains('crit') && el.dataset.view === 'crit') { const fb = el.querySelector('.pw-views [data-view=full]'); if (fb) fb.click(); }
    setTimeout(() => st.scrollIntoView({ block: 'center' }), 50);
  }
  // mount a strand's ladder in el (the home app); returns a promise
  // drawn at once (with the paperclips and HW already loaded, or without them), then again when they arrive
  const got = {};
  function mount(el, ctx) {
    const root = ctx.root || '', key = el.__pwlKey = {};
    const draw = () => { const c = Object.assign({ root, clips: got['c' + root] || {}, hw: got['h' + root] || {}, strandHref: id => root + 'lessons/intervention/' + id + '/' }, ctx);
      el.__pwlCtx = c; el.innerHTML = ladder(c); wire(el, c); };
    const had = !!(got['c' + root] && got['h' + root]);
    draw();
    return Promise.all([clipsOf(root), hwOf(root)]).then(([clips, hw]) => {
      got['c' + root] = clips; got['h' + root] = hw;
      if (!had && el.__pwlKey === key) draw();
      goStep(el);
      return el;
    });
  }
  window.AwsajPathway = { mount, ladder, clipHtml };

  // ---- the static pages
  const main = document.getElementById('pw');
  if (!main || document.body.dataset.up == null) return;
  const body = document.body, slug = body.dataset.strand || '', up = body.dataset.up || '', ROOT = up + '../../';
  // the full-screen link (../player/fullscreen-link.js): the new tab keeps the Critical path / Full chain view and the open grades
  if (window.AwsajFullLink) window.AwsajFullLink.keepKeys([/^awsajPathway:(view|open:)/]);
  // the two pathways, always one tap apart (Tim, 30 Nov); this page is the Intervention pathway
  const sw = `<div class="pw-switch" role="group" aria-label="Pathway"><a href="${ROOT}index.html#grade" data-pathway="grade" onclick="try{localStorage.setItem('awsaj_pathway','grade')}catch(e){}"><b>Grade level pathway</b><small>Switch to: today's curriculum, grade by grade</small></a><a aria-current="page" data-pathway="intervention"><b>Intervention pathway ✓</b><small>You are viewing this pathway</small></a></div>`;
  const top = sw + `<nav class="pw-top"><a class="pw-btn" href="${ROOT}index.html">${ic('home')}Awsaj Math</a>${slug ? `<a class="pw-btn" href="${up}index.html">${ic('prev')}All strands</a>` : ''}</nav>`;
  // lessons/tests/assess.js: which assessment when, and the test files that exist (lessons/tests/index.json)
  const assess = new Promise(res => { const sc = document.createElement('script'); sc.src = ROOT + 'lessons/tests/assess.js'; sc.onload = () => res(window.AwsajAssess.load(ROOT)); sc.onerror = () => res({ T: {}, IU: {} }); document.head.appendChild(sc); });
  Promise.all([fetch(up + 'pathways.json').then(r => r.json()), fetch(ROOT + 'lessons/index.json').then(r => (r.ok ? r.json() : { lessons: [] })).catch(() => ({ lessons: [] })), assess]).then(([pw, ix, AT]) => {
    const by = {}; (ix.lessons || []).forEach(l => { by[l.id] = l; });
    const banner = `<p class="pw-banner">${ic('info')}<span><b>Give the strand assessment${slug ? '' : ' (on each strand page)'}.</b> The result tells you where to start each student.${slug ? ' <a href="#pw-when">When to give each assessment</a>' : ''}</span></p>`;
    const s = slug && pw.strands.find(x => x.id === slug);
    if (!s) {
      document.title = 'Intervention pathway';
      main.innerHTML = top + `<h1>Intervention pathway</h1>` + banner + `<div class="pw-tiles">` + pw.strands.map(x => `<a class="pw-tile" href="${up}${x.id}/" data-strand="${x.id}">${ic(x.icon, 30)}<b>${esc(x.name)}</b><span>${x.rungs.reduce((a, r) => a + r.steps.filter(t => t.critical || t.connection).length, 0)} critical · ${x.rungs.reduce((a, r) => a + r.steps.length, 0)} in the full chain</span></a>`).join('') + `</div>`;
      return;
    }
    document.title = s.name + ' · Intervention pathway';
    main.innerHTML = top + `<h1>${ic(s.icon, 32)} ${esc(s.name)}</h1><p class="pw-about">${esc(s.about)}</p>` + banner + '<div id="pwLadder"></div>';
    const lad = document.getElementById('pwLadder');
    return mount(lad, { s, pw, by, AT, root: ROOT, strandHref: id => up + id + '/' }).then(() => {
      main.dataset.view = lad.dataset.view;     // the full-screen link and older readers look at #pw
      new MutationObserver(() => { main.dataset.view = lad.dataset.view; }).observe(lad, { attributes: true, attributeFilter: ['data-view'] });
      window.addEventListener('hashchange', () => goStep(lad));
    });
  }).catch(e => { main.innerHTML = top + `<p>Could not load the pathway (${esc(e.message)}).</p>`; });
})();
