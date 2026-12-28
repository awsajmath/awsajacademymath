/* Lesson part bar (Tim, 4 Dec, Simplify item 6, option B: handoff/simplify/06-part-bar-B-chosen.png).
   In the top bar: a LESSON track with Warm-up, I Do, We Do, You Do, Exit and one dot per slide (done = filled,
   current = ringed, "slide 2 of 4" on the current part; Check is folded into Warm-up and Learn into I Do), then separate
   pills Homework, Practice, Assessment (Assessment only when one is due today, marked "Today"), each opening its own
   deck in the paper player. It replaces the Contents list. The slide keeps its full size (the bar lives in the top bar).
   Decks: LESSON.partsNav when the page sets it, else lessons/papers/<slug>/parts.json (format awsaj-parts/1, agreed with
   the paper player, handoff/assessment-player/PAPER_ITEM_FORMAT.md). A part with no deck shows as "coming".
   Tim, 25 Dec ("label the core", choice 1): the parts sit in labeled groups. Full lesson: If you have time (Warm-up), Core for
   everyone (I Do, We Do, You Do, Exit), Then pick one (More practice = Extra Practice, On my own = Mastery), Homework. First in the row:
   Whole class (every slide), 2 groups, 3 groups (the Group lesson, short.js). With groups on, the core is what the teacher teaches
   and the parts outside the plan are gray with a dashed frame; a tap opens them, and Next goes back to the plan. A part shows about how many minutes it takes; the part you are in shows its dots.
   Part of the simple layout: on with the simple toolbar (simplebar.js, html.sb). */
(function () {
  'use strict';
  if (window.AwsajParts) return;
  const root = document.documentElement;
  const A = window.AwsajParts = {};
  const L = window.LESSON || {};
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  // Lucide (vendor/lucide.js); the two it lacks are here (lucide-static, ISC)
  const OWN = { copy: '<rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>',
    'square-check': '<rect width="18" height="18" x="3" y="3" rx="2"/><path d="m9 12 2 2 4-4"/>' };
  const icon = n => window.AwsajIcons && window.AwsajIcons.has(n) ? window.AwsajIcons.svg(n, { cls: 'lu' })
    : `<svg class="lu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${OWN[n] || ''}</svg>`;
  const PARTS = ['Warm-up', 'I Do', 'We Do', 'You Do', 'Exit'];
  const FOLD = { 'Check': 'Warm-up', 'Where we are': 'Warm-up', 'Learn': 'I Do', 'Exit ticket': 'Exit' };   // Where we are (M15) sits between the warm-up and the check
  const COL = { 'Warm-up': '#D9731A', 'I Do': '#1F5FA8', 'We Do': '#2E7D32', 'You Do': '#C0392B', 'Exit': '#4A4F5A', 'Homework': '#1E6B2E' };
  // (parts.json may also list the exit ticket, key "exit": a paper icon on the Exit part, like the warm-up)
  const PILLS = [['homework', 'Homework', 'house'], ['practice', 'Practice', 'copy'], ['assessment', 'Assessment', 'square-check']];
  const slug = (location.pathname.match(/\/lessons\/([^/]+)\/[^/]*$/) || [])[1] || '';
  const siteRoot = new URL('../../', location.href);

  let P, el, decks = null;
  // the lesson's slides, part by part (the title has no dot). Extra Practice is the last part, with a dot per slide
  // (Tim, 15 Dec: its slides were hidden after the exit ticket, and the "Practice: coming" pill did not open them)
  function plan() {
    const out = PARTS.concat(['Extra Practice', 'Mastery Practice', 'Homework']).map(n => ({ name: n, idx: [], col: COL[n] || '#C0392B', hw: n === 'Homework', xp: n === 'Extra Practice', ms: n === 'Mastery Practice' }));
    (P.slides || []).forEach((s, i) => {
      let sec = FOLD[s.dataset.sec] || s.dataset.sec;
      if (/Extra Practice/i.test((s.querySelector('.bar') || {}).textContent || '')) sec = 'Extra Practice';
      if (s.dataset.ms) sec = 'Mastery Practice';
      const part = out.find(p => p.name === sec); if (!part) return;
      part.idx.push(i); if (part.hw) return;
      const bar = s.querySelector('.bar'); if (bar && part.idx.length === 1) { const c = getComputedStyle(bar).backgroundColor; if (c && !/rgba\(0, 0, 0, 0\)|transparent/.test(c)) part.col = c; }
    });
    return out.filter(p => p.idx.length);
  }
  // the dots a part shows: one per slide; Mastery Practice (mastery.js) has about 20 slides, so one per chart (each type of
  // problem) and one for its exit ticket. A dot stands for the slides up to the next dot.
  function dotsOf(p) {
    const S = P.slides || [];
    // Homework (homework.js): one dot for each group of questions on its paper (Facts, This year, Before)
    if (p.hw) { const g = i => S[i].dataset.part || '', at = p.idx.filter((i, k) => !k || g(i) !== g(p.idx[k - 1]));
      return at.map((i, k) => ({ i, to: k + 1 < at.length ? at[k + 1] - 1 : p.idx[p.idx.length - 1], name: g(i) || 'questions' })); }
    if (!p.ms) return p.idx.map((i, k) => ({ i, to: i, name: 'slide ' + (k + 1) }));
    const kind = i => S[i].dataset.ms, at = p.idx.filter((i, k) => kind(i) === 'chart' || (/^(exit|skill)$/.test(kind(i)) && (!k || kind(p.idx[k - 1]) !== kind(i))));      // the skill page and the exit ticket: 1 dot each
    return at.map((i, k) => ({ i, to: k + 1 < at.length ? at[k + 1] - 1 : p.idx[p.idx.length - 1], name: kind(i) === 'exit' ? 'exit ticket' : kind(i) === 'skill' ? 'skill page' : 'type ' + at.slice(0, k + 1).filter(x => kind(x) === 'chart').length }));
  }
  // the PDF (sheet) view follows too (Tim, 6 Dec): a sheet problem's dot is the dot of its slide (the lesson's problem map,
  // AwsajNav.toc: each problem's slide and its place on the sheet; else its data-q key)
  function slideOfSheet(m) {
    if (!m) return -1;
    const toc = (window.AwsajNav && window.AwsajNav.toc) || [], items = [].concat(...toc.map(pt => pt.items || []));
    const it = items.find(x => x.sheet === m) || items.find(x => x.key && x.key === m.q) || items.find(x => x.key && m.q && m.q.startsWith(x.key + '-'));
    return it && it.slide != null ? it.slide : -1;
  }
  // S9 (Tim, 10 Dec): every top-bar dot whose problem is on the PDF stays on the PDF. The problem map (AwsajNav.toc) points
  // a part's problems at ONE slide (You Do 1, 2, 3 at the You Do slide that shows all three), so the one-problem slides
  // (You Do 1, You Do 2 ...) and the answers slides (Warm-up answers, Check answers) found nothing and went to the slides.
  // Now: the toc item of the slide itself; else the slide's first problem number (its badge) matched to the item with that
  // number in the same part ("You Do 1", "Check 5"). A slide with no problem on the PDF (Learn, a We Do that is Extra
  // Practice) still opens on the slides (Tim, 10 Dec, decision a).
  function sheetOfSlide(i) {
    const toc = (window.AwsajNav && window.AwsajNav.toc) || [], items = [].concat(...toc.map(pt => pt.items || []));
    const it = items.find(x => x.slide === i && x.sheet); if (it) return it.sheet;
    // an Extra Practice slide: its problem on the Extra Practice pages that follow the sheet (player.js loadHtmlSheet)
    const xi = items.find(x => x.xp && x.slide === i && x.key);
    if (xi) return (P.sheetMap || []).find(m => m.xp && m.q === xi.key) || null;
    const s = (P.slides || [])[i], pt = toc.find(p => !p.xp && !p.ms && (p.slides || []).includes(i));
    const b = s && pt && s.querySelector('.badge'), n = b && (b.textContent || '').trim();
    if (!n || !/^\d+$/.test(n)) return null;
    const hit = pt.items.find(x => x.sheet && !/^Extra Practice/i.test(x.label || '') && ((x.label || '').match(/(\d+)\D*$/) || [])[1] === n);
    return hit ? hit.sheet : null;
  }
  const sheetMode = () => { try { return P.nav.mode() === 'sheet'; } catch (e) { return false; } };
  // the dot the teacher picked on the PDF stays ringed while its problem is in focus (You Do 1 is its own slide's dot,
  // not the dot of the You Do slide that shows all three)
  let picked = null;
  const cur = () => { try { if (!sheetMode()) return P.nav.cur(); const q = P.nav.sheetQ(); return picked && picked.m === q ? picked.i : slideOfSheet(q); } catch (e) { return -1; } };
  // writing on a problem (pen or highlighter, on the slide or on the sheet) marks its dot and every dot before it done;
  // just focusing a problem does not (the dots before it fill, as on the slides). Kept for this visit (sessionStorage).
  const WK = 'awsajParts:written:' + (location.pathname || '');
  let written = (() => { try { return +(sessionStorage.getItem(WK) || -1); } catch (e) { return -1; } })();
  function noteWritten(i) { if (i < 0 || i <= written) return; written = i; try { sessionStorage.setItem(WK, String(i)); } catch (e) { } render(); }
  function sheetSpot(x, y) {           // the sheet problem under a screen point (the player's problem map)
    const pages = (P.sheetPages && P.sheetPages()) || [], map = P.sheetMap || [];
    for (let i = 0; i < pages.length; i++) {
      const r = pages[i].el.getBoundingClientRect(); if (!r.height || y < r.top || y > r.bottom || x < r.left || x > r.right) continue;
      const ty = (y - r.top) / r.height, tx = (x - r.left) / r.width;
      return map.find(m => m.p === i && ty >= m.t && ty <= m.b && tx >= m.l && tx <= m.r) || null;
    }
    return null;
  }

  // decks: LESSON.partsNav (set by the page) or parts.json
  function loadDecks() {
    if (Array.isArray(L.partsNav)) { decks = L.partsNav.filter(d => d && d.key !== 'lesson'); return Promise.resolve(); }
    // only a lesson page (lessons/<slug>/ with a Title slide) has a parts.json; the paper player (lessons/paper/) and
    // other pages that load the player do not: no request (a 404 is a console error there)
    if (!slug || L.review || /^papers?$/.test(slug) || !document.querySelector('#stage section[data-sec="Title"]')) { decks = []; return Promise.resolve(); }
    return fetch(new URL('lessons/papers/' + slug + '/parts.json', siteRoot).href, { cache: 'no-cache' })
      .then(r => r.ok ? r.json() : null).catch(() => null).then(j => {
        const parts = j && Array.isArray(j.parts) ? j.parts : [];
        const back = 'lessons/' + slug + '/';
        const url = p => { const src = p.url || (p.levels && (p.levels.core || p.levels.support || Object.values(p.levels)[0])); if (!src) return '';
          return p.url ? new URL(p.url, siteRoot).href : new URL('lessons/paper/?src=' + encodeURIComponent(src) + '&back=' + encodeURIComponent(back), siteRoot).href; };
        decks = parts.filter(p => p && p.key && p.key !== 'warmup' && p.key !== 'exit').map(p => ({ key: p.key, name: p.name, url: url(p), slides: p.slides, today: !!p.today }));
        const w = parts.find(p => p && p.key === 'warmup'); L.warmPaper = w ? url(w) : '';   // Print lists these two (nav.js); no icons on the bar (Tim, 23 Dec)
        const x = parts.find(p => p && p.key === 'exit'); L.exitPaper = x ? url(x) : '';
        L.partsNav = [{ key: 'lesson', name: 'Lesson', url: back, current: true }].concat(decks.map(d => Object.assign({ current: false }, d)));
      });
  }

  // about how many minutes a part of the full lesson takes (the Group lesson's minutes come from short.js)
  function minutesOf(p) {
    const S = P.slides || [], all = p.idx.map(i => S[i]);
    if (p.name === 'Warm-up') return all.some(s => s.dataset.sec === 'Check') ? 14 : 8;
    if (p.name === 'I Do') return 2 * all.length;
    if (p.name === 'We Do') return Math.round(all.length * 7 / 3);
    if (p.name === 'You Do') { const n = Math.min(3, all.filter(s => !s.querySelector('.ylist') && !/answers/i.test((s.querySelector('.bar') || {}).textContent || '')).length || 1); return Math.round(4 + 2.5 * (n - 1)); }
    return p.name === 'Exit' ? 3 : 0;
  }
  // the same for the lesson clock (coach.js): { 'I Do': 6, ... }, the parts this lesson has
  const minutes = () => { const o = {}; if (P) plan().forEach(p => { const m = minutesOf(p); if (m) o[p.name] = m; }); return o; };
  // what the bar shows: those minutes, or the teacher's own from the clock's Plan ('' = a part switched off there)
  function shownMin(p) { const C = window.AwsajCoach, q = C && C.ready && !(window.AwsajCatch && window.AwsajCatch.on) && C.plan().find(x => x.name === p.name); return q ? (q.on ? q.min : '') : minutesOf(p); }
  const NAMES = { 'Extra Practice': ['More practice', 'Extra'], 'Mastery Practice': ['On my own', 'Mastery'], 'Homework': ['Homework', 'send home'] };
  function partHtml(p, c, min, open, keep) {
    const last = p.idx[p.idx.length - 1], at = p.idx.indexOf(c), here = at >= 0, done = (c >= 0 && c > last) || written >= last;
    if (here && p.hw && window.AwsajHomework && window.AwsajHomework.given) window.AwsajHomework.given();      // the facts level this homework was shown at (paper.js hwGiven)
    const nm = NAMES[p.name] || [p.name, ''], sub = min ? min + ' min' : min === '' ? 'not today' : nm[1];
    return `<div class="pb-part${here || open ? ' here' : ''}${done ? ' done' : ''}" data-part="${p.idx.join(' ')}" data-name="${esc(p.name)}" title="${here && p.idx.length > 1 ? 'Tap to pick a slide' : 'Go to ' + esc(p.name) + (min ? ', about ' + min + ' minutes' : '')}" style="--pc:${esc(p.col)}"><div class="pb-top">` +
      `<button type="button" class="pb-name" data-go="${p.idx[0]}" aria-label="${esc(nm[0] === p.name ? p.name : nm[0] + ': ' + p.name)}${here ? `, ${at + 1} of ${p.idx.length}` : ''}"${here && p.idx.length > 1 ? ' aria-haspopup="dialog" aria-expanded="false"' : ''}>${esc(nm[0])}</button>` +
      (here ? `<span class="pb-badge">${p.ms ? '' : 'slide '}${at + 1} of ${p.idx.length}</span>` : '') + '</div>' +
      (sub ? `<span class="pb-sub">${done && min ? icon('check') : ''}${esc(sub)}</span>` : '') + '<div class="pb-dots" aria-hidden="true">' +
      dotsOf(p).map(({ i, to, name }) => { const on = c >= i && c <= to; return `<span class="pb-dot${to < c || to <= written ? ' f' : ''}${on ? ' c' : ''}${keep && !keep.has(i) ? ' out' : ''}" data-go="${i}" data-n="${esc(name)}"></span>`; }).join('') +
      '</div></div>';
  }
  const group = (cls, l1, l2, body) => body ? `<div class="pb-grp ${cls}" role="group" aria-label="${esc(l1 + ' ' + l2)}">${l1 ? `<span class="pb-chip"><span>${l1}</span><span>${l2}</span></span>` : ''}${body}</div>` : '';
  function render() {
    if (!el) return;
    const H = window.AwsajHwCheck, hwOnly = !!(H && H.on), c = cur(), parts = plan().filter(p => !hwOnly || p.hw);      // hwcheck.js: yesterday's homework, its frame shows the homework only
    const SH = window.AwsajShort, short = !hwOnly && !!(SH && SH.on());
    let h = `<div class="pb-track" role="navigation" aria-label="Lesson parts">`;
    if (window.AwsajCatch && window.AwsajCatch.on && window.AwsajCatch.bar) h += window.AwsajCatch.bar();   // the Catch-up lesson (catchup.js)
    else if (hwOnly) h += H.button() + parts.map(p => partHtml(p, c, 0, true)).join('');
    else {
      // Whole class = every slide; 2 groups, 3 groups = the Group lesson
      const n = short ? SH.groups() : 1, gb = (k, w, t) => `<button type="button" class="pb-gb${n === k ? ' on' : ''}" data-groups="${k}" aria-pressed="${n === k}" title="${t}">${w}</button>`;
      if (SH && SH.keep().length > 1) h += `<div class="pb-grp g-set" role="group" aria-label="Who you teach">${gb(1, 'Whole class', 'Whole class: every slide')}${gb(2, '2 groups', '2 groups: 20 minutes with each group')}${gb(3, '3 groups', '3 groups: 13 minutes with each group')}</div>`;
      if (H && !short) h += H.button();
      const core = ['I Do', 'We Do', 'You Do', 'Exit'];
      if (!short) {
        const g = f => parts.filter(f).map(p => partHtml(p, c, shownMin(p))).join('');
        const T = window.AwsajTwoDays, you = parts.find(p => p.name === 'You Do'), stop = T && T.has() && you ? T.flag(you.idx[0]) : '';   // a long lesson: "Day 2 starts" (twodays.js)
        h += group('g-time', 'If you', 'have time', g(p => p.name === 'Warm-up')) + group('g-core', 'Core', 'everyone', g(p => core.includes(p.name) && p.name !== 'You Do' && p.name !== 'Exit') + stop + g(p => p.name === 'You Do' || p.name === 'Exit')) +
          group('g-pick', 'Then', 'pick one', g(p => p.xp || p.ms)) + group('g-home', '', '', g(p => p.hw));
      } else {
        // every part stays: the ones outside the plan are gray, with a dashed frame, and open with a tap (Tim, 25 Dec)
        const keep = new Set(SH.keep()), segs = SH.segs(), inPlan = p => p.idx.some(i => keep.has(i));
        const minOf = p => segs.filter(s => s.idx.length && p.idx.includes(s.idx[s.idx.length - 1])).reduce((a, s) => a + s.min, 0);
        const g = f => parts.filter(f).map(p => partHtml(p, c, minOf(p), false, keep)).join('');
        h += group('g-time out', 'If you', 'have time', g(p => p.name === 'Warm-up' && !inPlan(p))) + group('g-core', 'Core', segs.reduce((a, s) => a + s.min, 0) + ' min', g(inPlan)) +
          group('g-alone out', 'Working', 'alone', g(p => !inPlan(p) && (p.xp || p.ms || core.includes(p.name)))) + group('g-home out', '', '', g(p => p.hw && !inPlan(p))) +
          `<button type="button" class="pb-act" data-who="1" aria-haspopup="dialog">Who&nbsp;does what</button>`;
      }
    }
    h += '</div><div class="pb-pills">';
    PILLS.forEach(([k, name, ic]) => {
      const d = (decks || []).find(x => x.key === k);
      if (k === 'assessment' && !(d && d.today)) return;     // only when one is due today
      if (k === 'homework' && (window.LESSON || {}).review) return;   // a mixed review day has no homework of its own
      if (k === 'homework' && parts.some(p => p.hw)) return;  // Homework is a part of the lesson (Tim, 23 Dec: "I don't know how to get back")
      if (k === 'practice' && !(d && d.url)) return;         // no Practice deck yet: no grey "coming" pill (Extra Practice is a lesson part)
      const sub = d && d.url ? (k === 'assessment' ? '<b class="pb-today">Today</b> · ' : '') + (d.slides ? d.slides + ' slides' : 'open') : (decks === null ? '...' : 'coming');
      h += d && d.url
        ? `<a class="pb-pill pk-${k}" href="${esc(d.url)}" title="Open the ${esc(name)} deck">${icon(ic)}<span class="pb-pt"><b>${esc(name)}</b><small>${sub}</small></span>${icon('chevron-right')}</a>`
        : `<span class="pb-pill pk-${k} soon" title="${esc(name)}: coming soon">${icon(ic)}<span class="pb-pt"><b>${esc(name)}</b><small>${sub}</small></span></span>`;
    });
    el.innerHTML = h + '</div>';
    if (window.AwsajFitParts) window.AwsajFitParts();
  }
  // The dots are too small to tap (audit #38, 26 Dec): in the part you are in they only show where you are. A tap on that
  // part opens its slides as big numbers under the bar; the numbers are made from the dots, so every bar has them (the Group
  // lesson, the Catch-up lesson, yesterday's homework).
  let pick = null;
  function openPick(pt) {
    const dots = pt ? [...pt.querySelectorAll('.pb-dot')] : [], was = pick; if (was) { was.remove(); pick = null; el.querySelectorAll('.pb-name[aria-expanded]').forEach(b => b.setAttribute('aria-expanded', 'false')); }
    if (dots.length < 2 || (was && was.dataset.name === pt.dataset.name)) return;
    const nm = pt.querySelector('.pb-name'), bd = (pt.querySelector('.pb-badge') || {}).textContent || '';
    pick = document.createElement('div'); pick.id = 'pbPick'; pick.className = 'ap-ui'; pick.dataset.name = pt.dataset.name; pick.setAttribute('role', 'dialog'); pick.setAttribute('aria-label', pt.dataset.name + ': go to a slide');
    pick.style.setProperty('--pc', pt.style.getPropertyValue('--pc') || '#1A1614');
    pick.innerHTML = `<b>${esc(nm ? nm.textContent : pt.dataset.name)}${bd ? ` <span>${esc(bd)}</span>` : ''}</b><div>` + dots.map((d, k) => { const w = d.getAttribute('data-n') || '', word = w && !/^(slide|type) /.test(w), on = d.classList.contains('c');
      return `<button type="button" class="${on ? 'c' : d.classList.contains('f') ? 'f' : ''}${d.classList.contains('out') ? ' out' : ''}${word ? ' w' : ''}" data-go="${d.dataset.go}" aria-label="${esc(pt.dataset.name + ' ' + (w || 'slide ' + (k + 1)))}"${on ? ' aria-current="step"' : ''}>${word ? esc(w[0].toUpperCase() + w.slice(1)) : k + 1}</button>`; }).join('') + '</div>';
    document.body.appendChild(pick);
    const q = pt.getBoundingClientRect(); pick.style.top = q.bottom + 8 + 'px'; pick.style.left = Math.max(8, Math.min(q.left - 6, innerWidth - pick.offsetWidth - 14)) + 'px';
    if (nm) nm.setAttribute('aria-expanded', 'true');
    pick.addEventListener('click', e => { const b = e.target.closest('[data-go]'); if (b) { openPick(null); go(+b.dataset.go); } });
    (pick.querySelector('.c') || pick.querySelector('button')).focus({ preventScroll: true });
  }
  document.addEventListener('pointerdown', e => { if (pick && !pick.contains(e.target) && !e.target.closest('#partbar .pb-part.here')) openPick(null); }, true);
  document.addEventListener('keydown', e => { if (!pick) return; if (e.key === 'Escape') { e.stopPropagation(); const n = el.querySelector('.pb-part.here .pb-name'); openPick(null); if (n) n.focus(); } else if (!/^(Tab|Enter| |Shift)$/.test(e.key)) openPick(null); }, true);

  // a click anywhere on a part (its name or its empty space, Tim 6 Dec) goes to its first slide; in the PDF view, to the
  // part's first problem on the sheet (its first slide that has one). A dot goes to its own slide or problem.
  // Show or Print (home/grouppop.js): the Group lesson, Extra Practice, Advanced Practice and Homework ask first. The part you are
  // already in does not, and neither does a teacher who chose Show in the Print settings
  const ASK = { 'Extra Practice': 'extra', 'Mastery Practice': 'ms', 'Advanced Practice': 'ms', Homework: 'hw' };
  function ask(at, title, rows) {
    const A = window.AwsajShowPrint, N = window.AwsajNav;
    A.open(at, { title, rows: rows.map(r => ({ name: r.name, note: r.note, show: r.show, print: () => N.openPrint({ only: r.only }) })) });
  }
  function onClick(e) {
    if (e.target.closest('a')) return;                       // the Paper link opens its deck
    if (e.target.closest('.pb-hwy, .pb-hwback')) return void window.AwsajHwCheck.click();
    const S = window.AwsajShort, gb = e.target.closest('[data-groups]');
    const can = e.isTrusted && window.AwsajShowPrint && window.AwsajNav;
    if (gb && S && can && +gb.dataset.groups > 1 && !gb.classList.contains('on')) { const n = +gb.dataset.groups;
      return void ask(gb, n + ' groups', [{ only: 'g' + n, show: () => S.start(n) }]); }
    if (gb && S) return void (gb.dataset.groups === '1' ? S.setOn(false) : S.start(+gb.dataset.groups));
    if (e.target.closest('[data-who]') && S) return void S.who(e.target.closest('[data-who]'));
    const two = e.target.closest('[data-two-go]'), pt = two ? el.querySelector('.pb-part[data-name="You Do"]') : e.target.closest('.pb-part');   // "Day 2 starts" = You Do
    const g = e.target.closest('.pb-dot'); if (!g && !pt) return;
    if (!g && !two && e.isTrusted && pt.classList.contains('here') && pt.querySelector('.pb-dot.c') && pt.querySelectorAll('.pb-dot').length > 1) return void openPick(pt);
    openPick(null);
    if (can && !g && !two && ASK[pt.dataset.name] && !pt.classList.contains('here')) { const i = +pt.dataset.part.split(' ')[0];
      return void ask(pt, pt.dataset.name, [{ only: ASK[pt.dataset.name], show: () => go(i) }]); }
    let i = g ? +g.dataset.go : +pt.dataset.part.split(' ')[0];
    if (!g && sheetMode()) { const k = pt.dataset.part.split(' ').map(Number).find(x => sheetOfSlide(x)); if (k != null) i = k; }
    go(i);
  }
  function go(i) {
    // the PDF view: the problem is focused on the sheet and zoomed in to, like a tap on the problem; a slide with no
    // problem on the sheet opens on the slides
    const m = sheetMode() && sheetOfSlide(i);
    picked = m ? { i, m } : null;
    try { if (m) { P.nav.sheet(m); const A = window.AwsajAplus; if (A && A.refocus) setTimeout(() => A.refocus(), 60); } else P.nav.go(i); } catch (x) { }
    setTimeout(render, 30);
  }

  let tries = 0;
  (function wait() {
    P = window.AwsajPlayer;
    const ap = root.classList.contains('aplus');
    const host = ap ? document.getElementById('aphdr') : document.getElementById('navbar');
    const ready = P && P.nav && P.slides && window.AwsajBar && window.AwsajBar.ready !== undefined && host && (!ap || (window.AwsajAplus && window.AwsajAplus.ready));
    if (!ready && tries++ < 300) return setTimeout(wait, 50);
    if (!(window.AwsajBar && window.AwsajBar.on) || !host) return;    // the old layout: Contents stays
    root.classList.add('pbar');
    el = document.createElement('div'); el.id = 'partbar';
    // after the title, before Print
    const before = ap ? document.getElementById('apHdrAns') || document.getElementById('apHdrPrint') : document.getElementById('navTitle');
    if (ap) host.insertBefore(el, before); else host.insertBefore(el, before);
    el.addEventListener('click', onClick);
    if (!window.AwsajShowPrint && siteRoot) { const sc = document.createElement('script'); sc.src = new URL('home/grouppop.js', siteRoot).href; document.body.appendChild(sc); }
    render();
    loadDecks().then(render);
    // yesterday's homework: its button before Warm-up, and its own row when it is open (hwcheck.js)
    if (window.LESSON && !L.paper && !window.AwsajHwCheck) { const at = [...document.scripts].map(x => x.src).find(x => /\/player\/partbar\.js/.test(x)) || '', dir = at.replace(/partbar\.js.*$/, '');
      if (dir) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = dir + 'hwcheck.css'; document.head.appendChild(l); const sc = document.createElement('script'); sc.src = dir + 'hwcheck.js'; document.body.appendChild(sc); } }
    const mo = new MutationObserver(() => render());
    P.slides.forEach(s => mo.observe(s, { attributes: true, attributeFilter: ['class'] }));
    new MutationObserver(() => render()).observe(document.body, { attributes: true, attributeFilter: ['class'] });
    addEventListener('resize', () => render());
    // the sheet's focused problem moves: the dots follow
    const sh = document.getElementById('sheet');
    if (sh) new MutationObserver(recs => { if (recs.some(r => [...r.addedNodes].some(n => n.nodeType === 1 && n.classList.contains('sfocus')))) render(); }).observe(sh, { childList: true, subtree: true });
    // writing: a pen or highlighter stroke on the slide or the sheet
    let down = null;
    addEventListener('pointerdown', e => { const t = P.tool && P.tool(); down = (t === 'pen' || t === 'hl') && e.target.closest && e.target.closest('#stage, #sheet') ? { x: e.clientX, y: e.clientY } : null; }, true);
    addEventListener('pointerup', e => { if (!down) return; const d = down; down = null;
      if (sheetMode()) noteWritten(slideOfSheet(sheetSpot(d.x, d.y) || P.nav.sheetQ())); else noteWritten(P.nav.cur()); }, true);
  })();
  Object.assign(A, { render, decks: () => decks, plan: () => (P ? plan() : []), minutes, cur: () => (P ? cur() : -1), written: () => written,
    pickedSlide: q => (picked && q && picked.m === q ? picked.i : -1) });
})();
