/* Which assessment, when, and the links to the files that exist (shared by the home page, index.html, and the
   Intervention strand pages, lessons/intervention/pathway.js).
   Reads lessons/tests/index.json (written by the test renderers: strand_tests, unit_tests, units and any entry with
   kind "rung") and lessons/intervention/intervention_units.json (site unit -> Strand Map units and their strand).
   Only files listed in the index are linked: nothing is hard-coded, so tests built later appear by themselves.
   Every href is site-relative (from the repository root); a page under lessons/ adds its own prefix. */
(function () {
  'use strict';
  const T0 = 'lessons/tests/';
  const VER = { standard: 'Standard', normal: 'Standard', priority: 'Priority', essential: 'Essential', intervention: 'Essential' };
  const VORDER = ['standard', 'normal', 'priority', 'essential', 'intervention'];
  const GNAME = { PK: 'PK4', K: 'Kindergarten' };
  const gname = g => GNAME[g] || 'Grade ' + String(g).replace(/^G/, '');
  const href = p => (/^(lessons\/|https?:)/.test(p) ? p : T0 + p);
  const normG = g => { g = String(g == null ? '' : g).toUpperCase().replace(/^GRADE\s*/, ''); return g === 'PK4' ? 'PK' : /^\d$/.test(g) ? 'G' + g : g; };
  const WORD = { pre: 'Pre-assessment', post: 'Post-assessment', paper: '', key: 'key', A: 'Form A', B: 'Form B' };   // Tim, 30 Nov: "assessment", never "test"

  // every PDF in a files object, labeled from its keys: {pre: {paper, key}} or {pre, pre_key, post, post_key}
  function links(files, base) {
    const out = [];
    (function walk(o, path) {
      if (typeof o === 'string') {
        if (!/\.pdf$/i.test(o) || /_html$/.test(path[path.length - 1] || '')) return;
        const lab = path.join('_').split('_').map(w => (w in WORD ? WORD[w] : w)).filter(Boolean).join(' ').replace(/^key$/, 'Key');
        out.push({ label: lab.charAt(0).toUpperCase() + lab.slice(1), href: href((base || '') + o) });
      } else if (o && typeof o === 'object') for (const k of Object.keys(o)) walk(o[k], path.concat(k));
    })(files, []);
    return out;
  }

  let P = null;
  function load(root) {
    root = root || '';
    if (!P) P = Promise.all([
      fetch(root + T0 + 'index.json').then(r => (r.ok ? r.json() : {})).catch(() => ({})),
      fetch(root + 'lessons/intervention/intervention_units.json').then(r => (r.ok ? r.json() : {})).catch(() => ({})),
      fetch(root + T0 + 'forms-manifest.json').then(r => (r.ok ? r.json() : {})).catch(() => ({})),
      fetch(root + T0 + 'weekly-quizzes.json').then(r => (r.ok ? r.json() : {})).catch(() => ({})),
      fetch(root + T0 + 'domain-exams.json').then(r => (r.ok ? r.json() : {})).catch(() => ({})),
      fetch(root + T0 + 'minimal/minimal.json').then(r => (r.ok ? r.json() : {})).catch(() => ({}))
    ]).then(([T, IU, F, W, D, M]) => { D.minimal = M.tests || []; paperDirs([T, W, D]); ROOT = root; return { T, IU, F, W, D }; });
    return P;
  }
  let ROOT = '';

  /* ---------- the rebuilt assessments (Tim, 13 Dec, mockups handoff/mockups/decisions v4 and assess-wiring 1-7)
     Weekly quiz: one PDF per week (weekly-quizzes.json; grade level per grade, pacing and week; pathway per strand, grade
     and review-day week). Domain exam: pre on day 1 of the domain, post at its end (domain-exams.json). Strand placement test:
     the strand test (Form A or B), once per strand. Step check: a rung's Before (rung-pre), After A (rung-post) and After B
     (rung-postb, only for students who missed After A); Grades 4 and 5 of Fractions also have the Decimals and Percents
     check (strand id decimals-percents). Every href is site-relative. */
  const sRel = h => (h ? href(String(h).replace(/^lessons\/tests\//, '')) : '');
  const keyOfPdf = h => (h ? String(h).replace(/\.pdf$/i, '-key.pdf') : '');
  // the grade level weekly quiz of one grade, pacing and week (number), or null
  function weeklyQuiz(W, grade, pacing, week) {
    const g = normG(grade), p = String(pacing || '').toLowerCase();
    const q = ((W && W.quizzes) || []).find(x => x.kind === 'grade' && normG(x.grade) === g && x.pacing === p && +x.week === +week);
    return q ? quizOut(q) : null;
  }
  // the pathway review-day quizzes of one strand and grade, in week order
  function pathQuizzes(W, strand, grade) {
    const g = normG(grade);
    return ((W && W.quizzes) || []).filter(x => x.kind === 'pathway' && x.strand === strand && normG(x.grade) === g).sort((a, b) => a.week - b.week).map(quizOut);
  }
  const quizOut = q => ({ week: +q.week, title: q.title || 'Week ' + q.week + ' quiz', sub: q.subtitle || '', topic: q.topic || '', paper: sRel((q.files || {}).paper), key: sRel((q.files || {}).key || keyOfPdf((q.files || {}).paper)),
    ccss: (q.ccss || []).filter((c, i, a) => a.findIndex(y => y.toUpperCase() === c.toUpperCase()) === i), lessons: q.lessons || [], questions: q.questions || 0, review: q.review || 0 });
  // the CCSS domain exam of one grade and domain (CC, OA, NBT, NF, MD, G), or null
  function domainExam(D, grade, dom) {
    const g = normG(grade), e = ((D && D.exams) || []).find(x => normG(x.grade) === g && String(x.domain).toUpperCase() === String(dom || '').toUpperCase());
    if (!e) return null;
    const f = e.files || {}, m = (((D.minimal || []).find(x => x.slug === e.slug)) || {}).files || {};   // m: the minimal help one (Tim, 25 Dec)
    return { min: m.pre ? { A: sRel(m.pre), AKey: sRel(m.pre_key), B: sRel(m.post), BKey: sRel(m.post_key) } : null, name: e.name, slug: e.slug, pre: sRel(f.pre), preKey: sRel(f.pre_key), post: sRel(f.post), postKey: sRel(f.post_key), explain: f.explain ? { A: sRel(f.explain.pre), AKey: sRel(f.explain.pre_key), B: sRel(f.explain.post), BKey: sRel(f.explain.post_key) } : null, ccss: e.standards_covered || e.standards_taught || [], minutes: e.minutes || 0, items: e.items || 0, preWeek: e.pre_week, postWeek: e.post_week };
  }
  // the placement check of a strand: {A, AKey, B, BKey}
  const placement = (T, slug) => pick(strandTest(T, slug));
  // a rung's step checks: [{part, slug, name, before, beforeKey, afterA, afterAKey, afterB, afterBKey, items}] (one, or two for
  // Fractions at Grades 4 and 5: Part 1 Fractions, Part 2 Decimals and Percents)
  const PART2 = { 'fractions-decimals-percentages': 'decimals-percents' };
  function stepChecks(T, slug, grade) {
    const g = normG(grade), R = ((T.rung_tests || {}).rungs || []), out = [];
    [slug, PART2[slug]].filter(Boolean).forEach(sl => {
      const o = R.find(x => (x.strand_slug || x.strand) === sl && normG(x.grade) === g); if (!o) return;
      const f = o.files || {}, P = k => sRel((f[k] || {}).paper), K = k => sRel((f[k] || {}).key);
      out.push({ slug: sl, name: o.part || o.strand_name || sl, before: P('pre'), beforeKey: K('pre'), afterA: P('post'), afterAKey: K('post'), afterB: P('post_B'), afterBKey: K('post_B'), items: o.items ? sRel(o.items) : '' });
    });
    return out;
  }
  // the CCSS codes of one paper (from the items.json beside it): Promise<[code]>, [] when there is no list
  const CC = {};
  function ccssOf(paper, items) {
    if (!paper) return Promise.resolve([]);
    const src = items || paper.replace(/[^/]*$/, 'items.json');
    if (!(src in CC)) CC[src] = fetch(ROOT + src).then(r => (r.ok ? r.json() : null)).catch(() => null);
    const want = paper.replace(/^lessons\/tests\//, '');
    return CC[src].then(d => {
      if (!d) return [];
      let hit = null;
      (function walk(o) { if (hit || !o || typeof o !== 'object') return; if (Array.isArray(o)) { o.forEach(walk); return; }
        if (typeof o.paper === 'string' && o.paper.replace(/^lessons\/tests\//, '') === want && Array.isArray(o.items)) { hit = o; return; }
        Object.keys(o).forEach(k => walk(o[k])); })(d.versions || d);
      const L = []; ((hit && hit.items) || []).forEach(it => (it.ccss || []).forEach(c => { if (!L.some(y => y.toUpperCase() === c.toUpperCase())) L.push(c); }));
      return L.sort();
    });
  }

  // the strand test: Form A (pre), Form B (post) and their keys
  function strandTest(T, slug) {
    const s = ((T.strand_tests || {}).strands || []).find(x => x.slug === slug);
    if (!s) return [];
    const f = s.files || {}, L = [];
    if (f.A) L.push({ label: 'Form A', href: href(f.A) });
    if (f.A_key) L.push({ label: 'Form A key', href: href(f.A_key) });
    if (f.B) L.push({ label: 'Form B', href: href(f.B) });
    if (f.B_key) L.push({ label: 'Form B key', href: href(f.B_key) });
    return L;
  }

  // the Strand Map unit ids of one strand and grade
  function unitIds(T, slug, grade) { return (((T.strand_tests || {}).units || {})[slug] || {})[grade] || []; }

  // what a unit's assessment asks on one pacing: {n: questions on the unit, lessons: how many lessons they come from, early: questions on earlier grades (Before only)}, or null
  function unitAbout(T, id, pacing, k) {
    const e = ((T.unit_tests || {}).units || []).find(u => u.unit === id), v = e && e.versions && e.versions[String(pacing || '').toLowerCase()], f = v && (v.files || {})[k];
    return f ? { n: f.items || 0, lessons: (v.lessons || []).length, early: k === 'pre' ? (e.part1 || {}).items || 0 : 0 } : null;
  }

  // a unit's lesson tests: [{version, label, links}] (every version, or only `only`)
  function unitTests(T, id, only) {
    const e = ((T.unit_tests || {}).units || []).find(u => u.unit === id), out = [];
    if (e && e.versions) {
      for (const v of VORDER) if (e.versions[v] && (!only || VER[v] === only)) {
        const L = links(e.versions[v].files || {}); if (L.length) out.push({ version: VER[v], links: L });
      }
    } else if (e && e.files) {
      for (const v of VORDER) if (e.files[v] && (!only || VER[v] === only)) {
        const L = [{ label: 'Assessment', href: href(e.files[v]) }]; if (e.files[v + '_key']) L.push({ label: 'Key', href: href(e.files[v + '_key']) });
        out.push({ version: VER[v], links: L });
      }
    }
    if (!out.length) {                              // the pilot's place value tests (pre, post and keys)
      const p = (T.units || []).find(u => u.unit === id);
      if (p && (!only || only === 'Standard')) { const L = links(p.files || {}); if (L.length) out.push({ version: 'Standard', links: L }); }
    }
    return out.map(x => Object.assign(x, { unit: id, name: (e || (T.units || []).find(u => u.unit === id) || {}).name || '' }));
  }

  // the Intervention rung tests of one strand and grade: any index entry with kind "rung"
  function rungTests(T, slug, grade, name) {
    const found = [], g = normG(grade), nm = String(name || '').toLowerCase();
    (function walk(o) {
      if (Array.isArray(o)) { o.forEach(walk); return; }
      if (!o || typeof o !== 'object') return;
      if (o.kind === 'rung') {
        const sl = String(o.strand_slug || o.slug || o.strand || o.id || o.dir || '').toLowerCase();
        const okS = sl === slug || (nm && sl === nm) || sl.indexOf('rung-' + slug + '-') === 0 || sl.indexOf(slug) >= 0;
        const og = normG(o.grade || o.rung || (sl.match(/-(pk|k|g?\d)\/?$/) || [])[1]);
        if (okS && og === g) { found.push(o); return; }
      }
      for (const k of Object.keys(o)) if (o[k] && typeof o[k] === 'object') walk(o[k]);
    })(T);
    const L = [];
    for (const o of found) L.push(...links(o.files || o, ''));
    return L;
  }

  // the site's unit (grade, unit key in the pacing data) -> Strand Map units with their strand
  function siteUnits(IU, grade, b) {
    const ids = ((IU.site_units || {})[grade] || {})[b] || [];
    return ids.map(id => Object.assign({ unit: id }, (IU.units || {})[id] || {}));
  }

  // Tim, 13 Dec: the rebuilt types. The strand assessment before every unit is gone: the placement check is given once per strand.
  const WHEN = {
    grade: ['Start of each strand\'s first unit in a domain: the strand assessment (Form A or Form B). The unit pre-assessment on the unit\'s first day (day 2 when the strand assessment is on day 1), in the version that matches the pacing (Standard, Priority or Essential).',
            'End of each week: the weekly quiz. Last day of the unit: the unit post-assessment. End of the domain: the domain assessment, Version A for everyone and Version B to retake.'],
    intervention: ['Once per strand, at the start: the strand assessment (Form A or Form B). It shows the grade where each student starts.',
                   'Each grade: the step check Before on the first day, a weekly quiz on each review day, After A on the last day, and After B only for students who missed After A.',
                   'End of the domain, both required: the strand retest (Form B), then the grade level domain assessment.']
  };

  /* ---------- one look for every assessment on the site (Tim, 30 Nov: layout E with F's checklist) ----------
     A strip of steps in teaching order (Before the unit: strand assessment, violet; First day: pre-assessment, teal;
     Last day · STOP: post-assessment and the CCSS assessment, red), a Keys menu instead of key chips, and a Checklist
     pop-up whose ticks are kept on this device only (no names, no records). Used by index.html and pathway.js. */
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  let PREFIX = '';                                        // a page under lessons/ sets it (../../) so site-relative links work
  const url = h => (/^https?:/.test(h) ? h : PREFIX + h);
  // a files list -> {pre, preKey, post, postKey, A, AKey, B, BKey, one, oneKey}
  function pick(L) {
    const o = {};
    (L || []).forEach(l => { const t = l.label.toLowerCase(), k = / key$|^key$/.test(t);
      const w = /^pre/.test(t) ? 'pre' : /^post/.test(t) ? 'post' : /^form a/.test(t) ? 'A' : /^form b/.test(t) ? 'B' : 'one';
      o[w + (k ? 'Key' : '')] = l.href; });
    return o;
  }
  /* Slides (Tim, 4 Dec): every paper with a question list (items.json in its folder, as index.json says) also opens in
     the lesson player, one question per slide (lessons/paper/). The paper's pill gets "Slides" (student view, no
     answers) and its key's pill gets "Key slides" (Show answer, step by step). */
  const DIRS = new Set();
  function paperDirs(T) {
    (function walk(o) {
      if (Array.isArray(o)) { o.forEach(walk); return; }
      if (!o || typeof o !== 'object') return;
      for (const k of Object.keys(o)) { const v = o[k];
        if (k === 'items' && typeof v === 'string' && /(^|\/)items\.json$/.test(v)) DIRS.add(v.replace(/^lessons\/tests\//, '').replace(/items\.json$/, ''));
        else if (v && typeof v === 'object') walk(v); }
    })(T);
  }
  // the player link for one paper PDF, or '' (the first pilot's pre.pdf / post.pdf have no question list; a domain assessment's have, its explain page has not)
  function slidesHref(h) {
    const m = /^lessons\/tests\/(.+\/)([^/]+\.pdf)$/i.exec(h || '');
    return m && DIRS.has(m[1]) && !/^explain-/i.test(m[2]) && (/^domain-/.test(m[1]) || !/^(pre|post)(-key)?\.pdf$/i.test(m[2])) ? 'lessons/paper/?pdf=' + encodeURIComponent(h).replace(/%2F/g, '/') : '';
  }
  const slidesBtn = (h, isKey) => { const s = slidesHref(h); return s ? `<a class="as-b as-sl" href="${esc(url(s))}" target="_blank" rel="noreferrer" title="${isKey ? 'Go over the key one question at a time (Show answer, step by step)' : 'Show the questions one at a time, with no answers'}">${isKey ? 'Key slides' : 'Slides'}</a>` : ''; };
  const btn = (label, h, cls) => h ? `<a class="as-b${cls ? ' ' + cls : ''}" href="${esc(url(h))}" target="_blank" rel="noreferrer">${esc(label)}</a>` + slidesBtn(h, /as-key/.test(cls || '')) : '';
  // keys show right on the cell as outline pills (Tim, 30 Nov: the Keys menu was hidden behind the cell)
  const keys = list => list.filter(x => x[1]).map(([l, h]) => btn(l, h, 'as-key')).join('');
  function ckDone(key) { try { return JSON.parse(localStorage.getItem('awsajAssess:ck:' + key) || '[]'); } catch (e) { return []; } }
  function ckBtn(key, items) {
    items = items.filter(x => x.href || x.note);
    if (!items.length) return '';
    const d = ckDone(key), n = items.filter(x => d.includes(x.label)).length;
    return `<button type="button" class="as-ck" data-ck="${esc(key)}" data-ck-items="${esc(JSON.stringify(items))}" aria-haspopup="dialog" aria-expanded="false">Checklist <b>${n}/${items.length}</b></button>`;
  }
  // steps: [{kind: 'strand'|'unit'|'stop', when, what, html}]; ck: {key, items: [{label, href}]}
  function strip(steps, ck, attrs) {
    steps = steps.filter(Boolean);
    if (!steps.length) return '';
    return `<div class="as-strip"${attrs || ''}>` + steps.map((s, i) => `<div class="as-step as-${s.kind}"><div class="as-when"><span class="as-num">${i + 1}</span>${esc(s.when)}</div>` +
      (s.what ? `<div class="as-what">${esc(s.what)}</div>` : '') + `<div class="as-btns">${s.html || '<span class="as-none">coming</span>'}</div></div>`).join('') +
      (ck ? `<div class="as-ckwrap">${ckBtn(ck.key, ck.items)}</div>` : '') + '</div>';
  }
  // the strand assessment panel (violet), once at the top of a strand
  function strandPanel(T, slug, name, note) {
    const f = pick(strandTest(T, slug));
    return `<section class="as-spanel" data-strand-assessment="${esc(slug)}"><h3>Strand assessment: ${esc(name)}</h3><p>${note || 'Give it <b>before each unit</b> of this strand. It shows where each student starts.'}</p>` +
      `<div class="as-btns">${(f.A || f.B) ? btn('Form A', f.A, 'as-v') + btn('Form B', f.B, 'as-v') + keys([['Form A key', f.AKey], ['Form B key', f.BKey]]) : '<span class="as-none">coming</span>'}</div></section>`;
  }
  const strandStep = (T, slug, when) => { const f = pick(strandTest(T, slug));
    return { kind: 'strand', when: when || 'Before the unit', what: 'Strand assessment', html: (f.A || f.B) ? btn('Form A', f.A, 'as-v') + btn('Form B', f.B, 'as-v') + keys([['Form A key', f.AKey], ['Form B key', f.BKey]]) : '' }; };
  const prePostSteps = (L, what, ccss) => { const f = pick(L);
    return [{ kind: 'unit', when: 'First day', what: 'Pre-assessment', html: f.pre ? btn(what + ' pre-assessment', f.pre) + keys([['Key', f.preKey]]) : '' },
      { kind: 'stop', when: 'Last day · STOP', what: 'Before the next unit', html: (f.post ? btn(what + ' post-assessment', f.post) + keys([['Key', f.postKey]]) : '') + (ccss || '') }]; };
  /* Print and Google Form on the at-a-glance pop-ups (Tim, 5 Dec: assessments on the strips, "open, print, Google Form").
     Print prints the paper without leaving the page (a hidden frame), or opens it when the browser will not.
     The Google Form: the forms-manifest.json entry for this assessment; its live link once the manifest has one
     (url), else "Google Form: coming". */
  const printBtn = (label, h) => h ? `<button type="button" class="as-b as-key as-print" data-print-pdf="${esc(url(h))}">${esc(label)}</button>` : '';
  function printPdf(u) {
    const f = document.createElement('iframe'); f.style.cssText = 'position:fixed;right:0;bottom:0;width:1px;height:1px;border:0;opacity:0'; f.src = u;
    f.onload = () => { try { f.contentWindow.focus(); f.contentWindow.print(); } catch (e) { window.open(u, '_blank'); } setTimeout(() => f.remove(), 60000); };
    document.body.appendChild(f);
  }
  // q: {type: 'unit'|'rung'|'strand', unit, strand (name), grade, which (A|B)}
  function formOf(F, q) {
    return ((F && F.forms) || []).find(f => f.type === q.type && (!q.unit || f.unit === q.unit) && (!q.strand || String(f.strand || '').toLowerCase() === String(q.strand).toLowerCase()) &&
      (!q.grade || f.grade === q.grade) && (!q.which || f.which === q.which)) || null;
  }
  const formBtn = (f, label) => { const u = f && (f.url || f.form_url);
    return u ? `<a class="as-b as-form" href="${esc(u)}" target="_blank" rel="noreferrer" data-form="${esc(f.form)}">${esc(label || 'Google Form')}</a>`
      : `<span class="as-b as-off" data-form-coming="${esc(f ? f.form : '')}">${esc(label || 'Google Form')}: coming</span>`; };
  const ccssBtn = (h, label) => h ? `<a class="as-b as-r" href="${esc(h)}" target="_blank" rel="noreferrer">${esc(label || 'CCSS assessment')}</a>` : '';

  // the checklist pop-up: anchored to its button (the site is shown inside a Google Site frame, so never fixed or centered)
  let pop = null, popBtn = null;
  function closePop() { if (pop) { pop.remove(); pop = null; } if (popBtn) { popBtn.setAttribute('aria-expanded', 'false'); popBtn = null; } }
  function openPop(b) {
    closePop();
    let items = []; try { items = JSON.parse(b.dataset.ckItems || '[]'); } catch (e) { }
    const key = b.dataset.ck, done = ckDone(key);
    pop = document.createElement('div'); pop.className = 'as-pop'; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', 'Assessment checklist');
    pop.innerHTML = `<b class="as-ph">Assess this unit</b>` + items.map((x, i) => `<label class="as-pi as-${esc(x.kind || 'unit')}"><input type="checkbox" data-i="${i}"${done.includes(x.label) ? ' checked' : ''}><span>${esc(x.label)}${x.when ? `<small>${esc(x.when)}</small>` : ''}</span>` +
      (x.href ? `<a href="${esc(url(x.href))}" target="_blank" rel="noreferrer">Open</a>` : '') + '</label>').join('') + '<p class="as-pn">Check marks are saved on this device only.</p>';
    document.body.appendChild(pop);
    // the website zooms its page (html 90%, A- / A+ on the body): our px are zoomed, the button's rect is not
    const z = (parseFloat(getComputedStyle(document.documentElement).zoom) || 1) * (parseFloat(getComputedStyle(document.body).zoom) || 1);
    const r = b.getBoundingClientRect(), W = pop.offsetWidth, sx = window.scrollX || 0, sy = window.scrollY || 0;
    pop.style.left = Math.max(8, Math.min((r.left + sx) / z, (sx + window.innerWidth) / z - W - 24)) + 'px';
    pop.style.top = (r.bottom + sy) / z + 6 + 'px';
    popBtn = b; b.setAttribute('aria-expanded', 'true');
    pop.addEventListener('change', e => {
      const c = e.target.closest('input[data-i]'); if (!c) return;
      const it = items[+c.dataset.i], d = ckDone(key).filter(x => x !== it.label); if (c.checked) d.push(it.label);
      try { localStorage.setItem('awsajAssess:ck:' + key, JSON.stringify(d)); } catch (er) { }
      document.querySelectorAll('.as-ck[data-ck="' + (window.CSS && CSS.escape ? CSS.escape(key) : key) + '"] b').forEach(x => { x.textContent = items.filter(y => d.includes(y.label)).length + '/' + items.length; });
    });
    const f = pop.querySelector('input'); if (f) f.focus({ preventScroll: true });
  }
  document.addEventListener('click', e => {
    const b = e.target.closest && e.target.closest('.as-ck');
    if (b) { e.preventDefault(); if (popBtn === b) closePop(); else openPop(b); return; }
    if (pop && !pop.contains(e.target)) closePop();
    const k = e.target.closest && e.target.closest('.as-keys');   // one Keys menu open at a time
    document.querySelectorAll('.as-keys[open]').forEach(d => { if (d !== k) d.open = false; });
  });
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-print-pdf]'); if (b) { e.preventDefault(); printPdf(b.dataset.printPdf); } });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && pop) { const b = popBtn; closePop(); if (b) b.focus(); } });
  // the stylesheet beside this script
  (function css() {
    const me = document.currentScript || [...document.scripts].find(x => /tests\/assess\.js/.test(x.src));
    if (!me || document.querySelector('link[data-assess-css]')) return;
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = me.src.replace(/assess\.js(\?.*)?$/, 'assess.css'); l.dataset.assessCss = '1'; document.head.appendChild(l);
    const o = document.createElement('script'); o.src = me.src.replace(/assess\.js(\?.*)?$/, 'assess-open.js'); document.head.appendChild(o);   // assessments open in the viewer, same tab (Tim, 20 Dec, 21b A)
  })();

  /* ---------- one name per assessment (Tim, 19 Dec, mockup 05 B): a coloured chip with a black hover tip (gold title),
     and one "Assessment names" key card. Teacher words: "Strand assessment", never "strand test" or "placement test". */
  const NAMES = {
    strand: ['Strand assessment', 'STRAND ASSESSMENT', "First day of a strand's first unit. Form A or Form B.", 'Use the score to place each student on the right step. Intervention groups take Form B again at the end of the domain.'],
    unit: ['Unit pre/post', 'UNIT PRE/POST', "Pre on the unit's first day, post on its last day.", 'Reteach the gaps, then see the growth.'],
    quiz: ['Weekly quiz', 'WEEKLY QUIZ', 'End of each week, 4 questions.', 'Catch gaps early.'],
    domain: ['Domain assessment', 'DOMAIN ASSESSMENT', 'End of the domain. Version A for everyone, Version B to retake.', 'See what each student kept from the domain.'],
    step: ['Step check', 'STEP CHECK', 'Before and after each Intervention step.', 'Move up a step, or repeat it.']
  };
  const chip = (kind, label) => { const n = NAMES[kind] || NAMES.unit;
    return `<span class="an-chip an-${kind in NAMES ? kind : 'unit'}" tabindex="0" data-an="${esc(kind)}">${esc(label || n[1])}<span class="an-tip" role="tooltip"><b>${esc(n[0])}</b>` +
      `<span><i>When:</i> ${esc(n[2])}</span><span><i>Then:</i> ${esc(n[3])}</span></span></span>` + reqTag(kind); };
  // re-audit 20 Dec (R02, home/when.js): REQUIRED = the strand assessment (before its strand is first taught, often day 1 of a domain) and the domain assessment (its end);
  // the rest are SUGGESTED. The tag follows every assessment name chip (grade page rows, Assessments pages, strand pages)
  const reqTag = kind => (window.AwsajWhen && (kind in NAMES) ? ' ' + window.AwsajWhen.tagHtml(window.AwsajWhen.isReq(kind)) : '');
  const namesKey = () => `<details class="an-key"><summary>? Assessment names</summary><div class="an-card"><h3>Assessment names</h3>` +
    Object.keys(NAMES).map(k => `<div class="an-kr">${chip(k)}<span><b>When:</b> ${esc(NAMES[k][2])} <b>Then:</b> ${esc(NAMES[k][3])}</span></div>`).join('') + '</div></details>';

  /* ---------- the three-part "Poster block" button (Tim, 19 Dec, mockups 15c and 15d Design 3): one squared block with a thick
     ink outline and a hard shadow, in three EQUAL parts: green PRINT Paper, black SHOW On the board, purple CHECK Key. A fixed
     width Form switch (Form A | B, Pre | Post, Version A | B) sits before it, so the three parts line up on every row; a row
     with one form leaves that space empty. Extras after the block: Print (no new tab) and Key on the board (key slides).
     forms: [[label, paper, key, explain page, minimal help], ...] (1 or 2; empty papers are dropped; the last two only
     for a domain assessment, each {paper, key}: see examForms; they follow the Version switch). Used by assess-lib.js (Assessments page) and
     index.html (assessment rows in the grade page lesson list). */
  const IC3 = {
    paper: '<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"><path d="M6 4l14 8-14 8z"/></svg>',
    board: '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M12 16v4M8 20h8"/></svg>',
    key: '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="7.5" cy="12" r="3.5"/><path d="M11 12h10M17 12v3M20 12v2"/></svg>'
  };
  function part3(kind, word, label, h, title) {
    const inner = `<small>${esc(word)}</small><b>${IC3[kind]}${esc(label)}</b>`;
    return h ? `<a class="ab3-p ab3-${kind}" href="${esc(url(h))}" target="_blank" rel="noreferrer" title="${esc(title)}" data-ab3-part="${kind}">${inner}</a>`
      : `<span class="ab3-p ab3-${kind} ab3-off" aria-disabled="true" title="${esc(label)}: not ready yet" data-ab3-part="${kind}">${inner}</span>`;
  }
  function block3Inner(f) {
    const sl = slidesHref(f[1]), ks = slidesHref(f[2]), AS = window.AwsajAssign, at = AS && AS.testOf(f[1]), as = at && AS.on(at);   // Assign: lessons/student/assign.js
    // The guided strand assessment (lessons/tests/guided/) has no button: Tim uses the paper (25 Dec). The page is kept.
    return `<span class="ab3-blk${as ? ' ab3-4' : ''}">${part3('paper', 'Print', 'Paper', f[1], 'The paper (PDF) to print for each student')}` +
      `${part3('board', 'Show', 'On the board', sl, 'The questions on the board, one at a time, no answers')}${part3('key', 'Check', 'Key', f[2], 'The answer key (PDF)')}${as ? `<button type="button" class="ab3-p ab3-assign" data-assign-test="${esc(at)}" title="Assign: send it to Seesaw or Google Classroom"><small>Send</small><b>Assign</b></button>` : ''}</span>` +
      `<span class="ab3-x">${f[1] ? `<button type="button" class="ab3-xb" data-print-pdf="${esc(url(f[1]))}" title="Print the paper without leaving the page">Print</button>` : ''}` +
      `${ks ? `<a class="ab3-xb ab3-ks" href="${esc(url(ks))}" target="_blank" rel="noreferrer" title="Go over the key one question at a time (Show answer, step by step)">Key on the board</a>` : ''}${explainBtns(f[3])}</span>` + minimalBtns(f[0], f[4]);
  }
  // a domain test's optional explain page (Tim, 25 Dec): its own page with its own marks, never in the score. x = {paper, key}
  function explainBtns(x) {
    if (!x || !x.paper) return '';
    const b = (href, label, tip) => (href ? `<a class="ab3-xb ab3-ex" href="${esc(url(href))}" target="_blank" rel="noreferrer" title="${tip}">${label}</a>` : '');
    return b(x.paper, 'Optional: explain page', 'One question to explain, on its own page. It is not part of the score') + b(x.key, 'Explain key', 'The answer and the marking (2, 1, 0)');
  }
  // a domain test's minimal help paper (Tim, 25 Dec): only the problems, with room to work; its own line under the block. x = {paper, key}
  function minimalBtns(name, x) {
    if (!x || !x.paper) return '';
    return `<span class="ab3-min" data-ab3-min><b>Minimal help</b><a href="${esc(url(x.paper))}" target="_blank" rel="noreferrer" title="${esc(name)} with only the problems and room to work (PDF)" data-min-part="paper">${IC3.paper}Paper</a>` +
      (x.key ? `<a class="k" href="${esc(url(x.key))}" target="_blank" rel="noreferrer" title="The answer key of this minimal help paper (PDF)" data-min-part="key">${IC3.key}Key</a>` : '') + '</span>';
  }
  // the two forms of a domain test for block3: [name, paper, key, explain page, minimal help]
  function examForms(e) {
    const x = (e && e.explain) || {}, m = (e && e.min) || {};
    return e && (e.pre || e.post) ? [['Version A', e.pre, e.preKey, { paper: x.A, key: x.AKey }, { paper: m.A, key: m.AKey }], ['Version B', e.post, e.postKey, { paper: x.B, key: x.BKey }, { paper: m.B, key: m.BKey }]] : [];
  }
  function block3(forms, attrs) {
    forms = (forms || []).filter(f => f && f[1]);
    if (!forms.length) return `<div class="ab3"${attrs || ''}><span class="ab3-sw"></span><span class="as-none">not built yet</span></div>`;
    const sw = forms.length > 1 ? `<span class="ab3-sw" role="group" aria-label="Which form">${forms.map((f, i) => `<button type="button" class="ab3-f" data-ab3-i="${i}" aria-pressed="${i ? 'false' : 'true'}">${esc(f[0])}</button>`).join('')}</span>`
      : `<span class="ab3-sw ab3-one"></span>`;
    return `<div class="ab3" data-ab3-forms="${esc(JSON.stringify(forms))}"${attrs || ''}>${sw}<span class="ab3-in">${block3Inner(forms[0])}</span></div>`;
  }
  document.addEventListener('click', e => {
    const b = e.target.closest && e.target.closest('.ab3-f'); if (!b) return;
    const w = b.closest('.ab3'); let F = []; try { F = JSON.parse(w.dataset.ab3Forms || '[]'); } catch (er) { }
    const f = F[+b.dataset.ab3I]; if (!f) return;
    w.querySelectorAll('.ab3-f').forEach(x => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
    w.querySelector('.ab3-in').innerHTML = block3Inner(f);
  });

  window.AwsajAssess = { load, weeklyQuiz, pathQuizzes, domainExam, placement, stepChecks, ccssOf, strandTest, unitIds, unitTests, rungTests, siteUnits, links, gname, WHEN,
    pick, url, strip, unitAbout, NAMES, chip, namesKey, block3, examForms, strandPanel, strandStep, prePostSteps, ccssBtn, keys, btn, ckBtn, slidesHref, printBtn, printPdf, formOf, formBtn, setPrefix: p => { PREFIX = p || ''; } };
})();
