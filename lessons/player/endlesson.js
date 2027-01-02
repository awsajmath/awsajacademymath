/* The End of lesson card (wave 3, Team Flow; mockup ux-audit/mockups/28b-end-of-lesson.png, A and B together).
   A) After the last slide, Next (the button, → or Page Down) opens an End of lesson card on the stage.
   B) "Finish lesson" at the right end of the lesson-parts row opens the same card on any slide.
   The card: a gold "Mark as taught for <group>" + "Not yet"; three tiles: Next lesson / Homework + Extra Practice /
   Upcoming assessment; "Back to the <group> week". The Guide stays on the right.
   "Mark as taught" writes the same mark as My Teaching's Taught button (home/teaching.js Store.mark): in localStorage
   "awsaj_my_teaching_v1", group.marks[<lesson slug>] = ["t", "YYYY-MM-DD"]. Only the group's name and the mark are kept;
   nothing about students. Groups: the ones on this lesson's pathway first (a grade-level group of this lesson's grade, an
   Intervention group on this strand), then the teacher's other groups; with no groups the mark is hidden and the tiles stay.
   This replaces the old "End of the lesson · Taught for which group?" pop-up (progress_store.js); old data stays readable.
   With 2 or 3 groups, Next on the plan's last slide opens a small card instead: "Group 1 is done", Start Group 2 at slide 1.
   Loaded by coach.js once the one-top-bar layout (ly44) is up. API: window.AwsajEndLesson = { open(early), close(), mark(groupId, on) }. */
(function () {
  'use strict';
  if (window.AwsajEndLesson) return;
  const root = document.documentElement;
  const L = window.LESSON || {};
  const $ = s => document.querySelector(s);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const KEY = 'awsaj_my_teaching_v1';
  const HERE = (document.currentScript && document.currentScript.src) || '';   // lessons/player/endlesson.js: the site is two folders up
  const ICO = {
    check: '<path d="M20 6 9 17l-5-5"/>', flag: '<path d="M4 22V4a1 1 0 0 1 .4-.8A6 6 0 0 1 8 2c3 0 5 2 7.33 2q2 0 3.67-.67a1 1 0 0 1 1 .8V15a1 1 0 0 1-.4.8A6 6 0 0 1 16 17c-3 0-5-2-8-2a6 6 0 0 0-4 1.33"/>',
    play: '<polygon points="6 3 20 12 6 21 6 3"/>', home: '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    plus: '<path d="M5 12h14"/><path d="M12 5v14"/>', clip: '<path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/>',
    left: '<path d="m15 18-6-6 6-6"/>', right: '<path d="m9 18 6-6-6-6"/>', x: '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>'
  };
  const svg = n => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICO[n]}</svg>`;
  const slug = (location.pathname.match(/\/lessons\/([a-z0-9][a-z0-9-]*)\/(?:index\.html)?$/) || [])[1] || '';
  const pad = n => (n < 10 ? '0' : '') + n;
  function today() { if (/^\d{4}-\d\d-\d\d$/.test(window.AWSAJ_TODAY || '')) return window.AWSAJ_TODAY; const d = new Date(); return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }

  /* ---------------------------------------------------------------- My Teaching's store (the same shape teaching.js writes) */
  function read() { try { const o = JSON.parse(localStorage.getItem(KEY) || 'null'); return o && typeof o === 'object' && Array.isArray(o.groups) ? o : null; } catch (e) { return null; } }
  function groups() { const o = read(); return o ? o.groups.filter(g => g && g.id && g.name) : []; }
  // a lesson the calendar repeats this week (PK4, 5 to 7 January 2027) has its own mark, "<slug>.W15": the first time does not tick it
  function keyOf(g) {
    const W = window.AwsajWhen, C = window.AWSAJ_CAL; if (!g || g.path === 'iv' || !W || !C) return slug;
    const k = slug + '.' + W.weekOf(today()); return ((C.lk || {})[g.grade] || []).includes(k) ? k : slug;
  }
  function taught(g) { const m = g && g.marks && g.marks[keyOf(g)]; return !!(m && m[0] === 't'); }
  function mark(id, on) {
    const o = read(); if (!o || !slug) return false;
    const g = o.groups.find(x => x && x.id === id); if (!g) return false;
    if (!g.marks || typeof g.marks !== 'object') g.marks = {};
    const k = keyOf(g); if (on) g.marks[k] = ['t', today()]; else delete g.marks[k];
    try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) { return false; }
    try { window.dispatchEvent(new Event('awsaj-teaching-change')); } catch (e) { }
    return true;
  }
  // the groups on this lesson's pathway first: a grade-level group of this lesson's grade, an Intervention group on this strand
  function ordered() {
    const S = window.AwsajSeq, Q = S && S.seq ? S.seq() : null, x = Q && Q.items[Q.cur] ? Q.items[Q.cur].it : null;
    const grade = (x && x.g) || String(L.grade || '').toUpperCase(), strand = Q && Q.kind === 'intervention' ? Q.strand : '';
    const on = g => (g.path === 'iv' ? !!strand && g.strand === strand : !!grade && g.grade === grade);
    const gs = groups();
    return gs.filter(on).concat(gs.filter(g => !on(g))).map(g => Object.assign({}, g, { here: on(g) }));
  }

  /* ---------------------------------------------------------------- what comes next (the pathway, seqbar.js) */
  function seqNext() {
    const S = window.AwsajSeq, Q = S && S.seq ? S.seq() : null; if (!Q) return {};
    let lesson = null, test = null;
    for (let j = Q.cur + 1; j < Q.items.length && (!lesson || !test); j++) {
      const it = Q.items[j].it;
      if (it.k === 'l' && !lesson) lesson = j;
      else if (it.k !== 'l' && !test && it.k !== 'quiz') test = j;
    }
    const words = j => { if (j == null || !S.tip) return null; const d = document.createElement('div'); d.innerHTML = S.tip(j);
      const b = d.querySelector('b'), t = d.querySelector('.t'), sm = d.querySelector('small');
      return { j, head: b ? b.textContent.replace(/\s*·\s*(next|done)$/, '') : '', name: t ? t.textContent : '', sub: sm ? sm.textContent : '', w: Q.items[j].it.w, review: Q.items[j].it.y === 'Review' }; };
    return { lesson: words(lesson), test: words(test) };
  }
  const wkName = w => (w ? 'Week ' + parseInt(String(w).slice(1), 10) : '');
  // re-audit 20 Dec: the next lesson's place and the upcoming assessment on the ONE school calendar (home/when.js), for the grade's
  // pacing (the picked group's, when it is a grade-level group of this grade, with its given / skipped / moved days)
  function calNext(gp) {
    const W = window.AwsajWhen, S = window.AwsajSeq, w = S && S.where ? S.where() : null, out = {}; if (!W || !w || !w.cal) return out;
    const nx = seqNext(); if (nx.lesson && S.placeOf) { const c = S.placeOf(nx.lesson.j); if (c && c.wk && !(nx.lesson.review && c.off > 1)) { out.day = (c.date < today() ? 'planned for ' : '') + W.nice(c.date); out.lesson = W.lessonLine({ wk: c.wk, i: c.i, n: c.n }); } }
    const G = w.cal.grade, grp = gp && gp.path !== 'iv' && gp.grade === G ? gp : W.groupFor(G);
    const all = W.calTests(G, grp && grp.pace ? grp.pace : w.cal.pace, grp, today());
    out.test = W.upcoming(all, today(), grp && grp.since);
    return out;
  }

  /* ---------------------------------------------------------------- the card */
  let card = null, pick = null, early = false;
  function slideInfo() {
    const sl = [...document.querySelectorAll('#stage section')], i = sl.findIndex(x => x.classList.contains('on'));
    return { i, n: sl.length };
  }
  function title() { const t = $('#aphdr .ttl b'); return (t && t.textContent.trim()) || L.title || document.title.replace(/\s*[·|-]\s*(?:Awsaj|Elementary Math).*$/i, ''); }
  function place() {
    if (!card) return;
    const r = (s, k, d) => { const e = $(s); if (!e) return d; const b = e.getBoundingClientRect(); return b.width || b.height ? b[k] : d; };
    const top = r('#coachRow', 'bottom', 110), left = r('#apPen', 'right', 72), bot = r('#lyBot', 'top', innerHeight - 56);
    let right = r('#apdeck', 'left', innerWidth); if (right - left < 520) right = innerWidth;
    Object.assign(card.style, { top: top + 'px', left: left + 'px', width: Math.max(320, right - left) + 'px', height: Math.max(300, bot - top) + 'px' });
  }
  // Homework: the lesson's last part (homework.js), else the pill that opens its paper
  const hwBtn = () => [...document.querySelectorAll('#partbar .pb-name')].find(b => /^homework$/i.test(b.textContent.trim())) || $('#partbar .pk-homework');
  function render() {
    const gs = ordered(), si = slideInfo(), nx = seqNext(), S = window.AwsajSeq, w = S && S.where ? S.where() : null;
    if (!pick || !gs.some(g => g.id === pick)) pick = (gs.find(g => g.here && !taught(g)) || gs.find(g => g.here) || gs[0] || {}).id || null;
    const g = gs.find(x => x.id === pick), done = taught(g);
    // re-audit 20 Dec (R01): "Grade 3 · Week 15 · lesson 38 of 40 · Operations and Algebra, lesson 2 of 4" (seqbar.js where().line, home/when.js)
    const meta = [w && w.grade, w && w.line ? w.line : [w && w.week, w && w.n ? 'lesson ' + w.n + ' of ' + w.N : ''].filter(Boolean).join(' · '), si.n ? (early ? 'stopped at slide ' + (si.i + 1) + ' of ' + si.n : si.n + ' of ' + si.n + ' slides') : ''].filter(Boolean).join(' · ');
    const chips = gs.length > 1 ? `<div class="fe-gs" role="radiogroup" aria-label="Which group">${gs.map(x => `<button type="button" role="radio" aria-checked="${x.id === pick}" data-fe-g="${esc(x.id)}" class="${x.id === pick ? 'on' : ''}"><i style="background:${esc(/^#[0-9A-Fa-f]{6}$/.test(x.color || '') ? x.color : '#888')}"></i>${esc(x.name)}${taught(x) ? ' ✓' : ''}</button>`).join('')}</div>` : '';
    const markRow = g ? `<div class="fe-mark">
        ${done ? `<button type="button" class="fe-gold on" data-fe="unmark" aria-pressed="true" title="Taught. Tap to undo">${svg('check')}<span>Taught for ${esc(g.name)}</span></button><button type="button" class="fe-not" data-fe="unmark">Undo</button>`
               : `<button type="button" class="fe-gold" data-fe="mark">${svg('check')}<span>Mark as taught for ${esc(g.name)}</span></button><button type="button" class="fe-not" data-fe="close">Not yet</button>`}
      </div><div class="fe-who">${chips}<p class="fe-note" title="Only the group name and the mark are kept, in this browser">Shows as <b>✓ Taught</b> on My Teaching.</p></div>` : '';
    const xpB = $('#partbar .pb-name.xp, #partbar [data-part="xp"]') || [...document.querySelectorAll('#partbar .pb-name')].find(b => /extra practice/i.test(b.getAttribute('aria-label')));
    const hw = hwBtn();
    const tile = (cls, ic, kick, head, sub, btns, more) => `<div class="fe-t ${cls}"><div class="fe-tk">${svg(ic)}${kick}</div><b>${more && more.tag ? more.tag + ' ' : ''}${esc(head)}</b><small>${esc(sub)}</small>${more && more.where ? more.where : ''}<div class="fe-tb">${btns}</div></div>`;
    const cal = calNext(g), W = window.AwsajWhen;
    // the next lesson first, on a row of its own (audit #30, 26 Dec): its real day, and Review on a review day
    const les = nx.lesson, when = les ? [cal.day, cal.lesson || [les.head, W && !les.review ? '' : wkName(les.w)].filter(Boolean).join(' · ')].filter(Boolean).join(' · ') : '';
    const next = les ? `<button type="button" class="fe-next" data-fe="go" data-j="${les.j}"><span><small>Next lesson${when ? ' · ' + esc(when) : ''}</small><b>${les.review ? '<em>Review</em> ' : ''}${esc(les.name)}</b></span><i>Open ${svg('right')}</i></button>`
      : '<p class="fe-note fe-last">This is the last lesson of this pathway.</p>';
    const tiles = [
      tile('hw', 'clip', 'Homework · Extra Practice', hw ? 'Homework sheet' : 'Extra Practice', [hw ? (hw.textContent.match(/\d+\s*slides?/) || [''])[0] : '', xpB ? 'Extra Practice slides in this lesson' : ''].filter(Boolean).join(' · ') || 'For students who need more practice',
        (hw ? `<button type="button" class="pp" data-fe="hw">Homework</button>` : '') + (xpB ? `<button type="button" data-fe="xp">Extra Practice</button>` : '') + `<button type="button" data-fe="print">Print</button>`),
      // R02: the upcoming assessment from the same calendar and rule as My Teaching (REQUIRED / SUGGESTED, its domain and unit)
      cal.test ? tile('ua', 'flag', 'Upcoming assessment', cal.test.name, [W.nice(cal.test.date), W.weekWord(cal.test.date)].filter(Boolean).join(' · '), nx.test ? `<button type="button" class="ky" data-fe="go" data-j="${nx.test.j}">Open ${svg('right')}</button>` : '',
        { tag: W.tagHtml(!!cal.test.req), where: W.whereHtml(cal.test.where) })
      : nx.test ? tile('ua', 'flag', 'Upcoming assessment', nx.test.name || nx.test.head, [nx.test.head !== nx.test.name ? nx.test.head : '', W ? '' : wkName(nx.test.w)].filter(Boolean).join(' · '), `<button type="button" class="ky" data-fe="go" data-j="${nx.test.j}">Open ${svg('right')}</button>`)
        : tile('ua', 'flag', 'Upcoming assessment', 'None coming up here', 'The pathway has no assessment after this lesson.', '')
    ].join('');
    const backTo = g ? 'Back to the ' + g.name + ' week' : 'Back to ' + (($('#apBack .bl') || {}).textContent || 'Back to the website').replace(/^Back to /, '');
    card.innerHTML = `<div class="fe-in" role="dialog" aria-modal="false" aria-labelledby="feH">
      <button type="button" class="fe-x" data-fe="close" title="Close: back to the slide (Esc)">${svg('x')}<span>Close</span></button>
      <div class="fe-hd"><div class="fe-k">End of lesson · ${esc(title())}</div><h2 id="feH"><span class="fe-ck">${svg('check')}</span>Lesson <em>done.</em></h2><div class="fe-meta">${esc(meta)}</div></div>
      ${next}
      ${markRow}
      <div class="fe-ts"><div class="fe-t tm" hidden></div>${tiles}</div>
      <button type="button" class="fe-back" data-fe="back">${svg('left')}<span>${esc(backTo)}</span></button>
    </div>`;
    corrections(nx.lesson);
    place();
  }
  // "Exit ticket corrections" (Tim, 26 Dec; exitcorrections.js): a gold card, only on a lesson whose exit ticket has its reteach page
  function corrections(les) {
    const M = window.AwsajExitFix, w = card.querySelector('.fe-t.tm'); if (!M || !w) return;
    M.load().then(d => { if (!d || !w.isConnected) return; w.hidden = false;
      w.innerHTML = `<div class="fe-tk">${svg('check')}Exit ticket corrections</div><b>5-minute reteach</b><small>Common wrong answers, and what to do tomorrow</small><div class="fe-tb"><button type="button">Open ${svg('right')}</button></div>`;
      w.querySelector('button').onclick = () => M.open({ next: les ? les.name : '', go: les ? () => { const S = window.AwsajSeq; if (S && S.go) S.go(les.j); } : null }); });
  }
  function shell() {
    if (!card) {
      card = document.createElement('div'); card.id = 'flEnd'; card.className = 'fl-end ap-ui';
      card.addEventListener('click', onClick);
      document.body.appendChild(card);
    }
    const B = window.AwsajBar; if (B && B.open) B.open(false);
    card.hidden = false; root.classList.add('fl-endon');
  }
  function open(isEarly) {
    if (window.AwsajCatch && window.AwsajCatch.on && window.AwsajCatch.finish) return window.AwsajCatch.finish();   // the Catch-up lesson has its own card
    early = !!isEarly; shell(); render();
    const f = card.querySelector('.fe-gold, .fe-back'); if (f) f.focus({ preventScroll: true });
    syncFin();
  }
  /* The end of a group's turn (2 or 3 groups, short.js; second audit, 26 Dec): Next on the plan's last slide opens a small card.
     It names the group, says what the group does now, and starts the next group at slide 1 with the clock at 0. */
  const groupEnd = () => { const S = window.AwsajShort; return !!(S && S.atEnd && S.atEnd() && !(window.AwsajCatch && window.AwsajCatch.on)); };
  function openGroup() {
    const S = window.AwsajShort, t = S.turnInfo(); shell(); S.turnOver();
    card.innerHTML = `<div class="fe-in fe-grp" role="dialog" aria-modal="false" aria-labelledby="feH">
      <button type="button" class="fe-x" data-fe="close" title="Close: back to the slide (Esc)">${svg('x')}<span>Close</span></button>
      <div class="fe-hd"><div class="fe-k">${t.n} groups · ${esc(title())}</div><h2 id="feH"><span class="fe-ck">${svg('check')}</span>${esc(t.name)} <em>is done.</em></h2></div>
      <p class="fe-gsay">${esc(t.say).replace('\n', '<br>')}</p>
      <div class="fe-mark">${t.next ? `<button type="button" class="fe-gold" data-fe="gnext"><span>Start ${esc(t.next)} at slide 1</span>${svg('right')}</button><button type="button" class="fe-not" data-fe="gfin">Finish the lesson</button>`
        : `<button type="button" class="fe-gold" data-fe="gfin"><span>Finish the lesson</span>${svg('right')}</button><button type="button" class="fe-not" data-fe="gagain">Start again at slide 1</button>`}</div>
    </div>`;
    place(); card.querySelector('.fe-gold').focus({ preventScroll: true }); syncFin();
  }
  function close() { if (card) card.hidden = true; root.classList.remove('fl-endon'); syncFin(); }
  const isOpen = () => !!(card && !card.hidden);
  function onClick(e) {
    const gb = e.target.closest('[data-fe-g]'); if (gb) { pick = gb.dataset.feG; return render(); }
    const b = e.target.closest('[data-fe]'); if (!b) return;
    const a = b.dataset.fe;
    if (a === 'close') return close();
    if (a === 'gnext' || a === 'gagain') { close(); return window.AwsajShort.nextTurn(a === 'gagain'); }
    if (a === 'gfin') return open(false);
    if (a === 'mark' || a === 'unmark') { if (pick) mark(pick, a === 'mark'); return render(); }
    if (a === 'go') { const S = window.AwsajSeq; if (S && S.go) S.go(+b.dataset.j); return; }
    if (a === 'hw') { const h = hwBtn(); close(); if (h) h.click(); return; }
    if (a === 'xp') { const x = [...document.querySelectorAll('#partbar .pb-name')].find(y => /extra practice/i.test(y.getAttribute('aria-label'))); close(); if (x) x.click(); return; }
    if (a === 'print') { const p = $('#apHdrPrint'); close(); if (p) p.click(); return; }
    if (a === 'back') {
      if (pick) { try { localStorage.setItem('awsaj_route', JSON.stringify({ p: 'track' })); sessionStorage.setItem('awsajBack', '1'); } catch (er) { }
        location.href = new URL('../../index.html', HERE || location.href).href;
        return; }
      const bk = $('#apBack'); if (bk) bk.click(); return;
    }
  }

  /* ---------------------------------------------------------------- Finish lesson (B) and Next on the last slide (A) */
  let fin = null;
  function addFinish() {
    const row = $('#coachRow'), pb = $('#coachRow #partbar'); if (!row || !pb) return false;
    if ($('#flFin')) return true;
    fin = document.createElement('button'); fin.type = 'button'; fin.id = 'flFin'; fin.className = 'fl-fin';
    fin.innerHTML = `${svg('flag')}<span>Finish<span class="fl-fw"> lesson</span></span>`;   // a narrow screen: "Finish" (flow.css)
    fin.title = 'Finish lesson: mark it taught for a group, then the next lesson, homework or the upcoming assessment. Any slide, any time';
    fin.setAttribute('aria-haspopup', 'dialog'); fin.setAttribute('aria-expanded', 'false');
    fin.onclick = () => (isOpen() ? close() : open(!onLast()));
    pb.after(fin);
    dispatchEvent(new Event('resize'));
    return true;
  }
  function syncFin() { if (fin) { fin.classList.toggle('on', isOpen()); fin.setAttribute('aria-expanded', String(isOpen())); } }
  function onLast() { const s = slideInfo(); return s.n > 1 && s.i === s.n - 1; }
  function sig() { const s = slideInfo(); let cp = ''; try { const P = window.AwsajPlayer, c = P && P.currentProblem && P.currentProblem(); cp = c ? c.key || c.label || '' : ''; } catch (e) { } return s.i + '|' + cp; }
  // yesterday's homework (hwcheck.js) is not a lesson that ends: Next on its last question goes back to today's lesson
  const finish = () => { const H = window.AwsajHwCheck; if (H && H.on) H.click(); else open(false); };
  function watchNext(before) { const g = groupEnd(); if (!g && !onLast()) return; setTimeout(() => { if ((g ? groupEnd() : onLast()) && sig() === before && !isOpen()) { if (g) openGroup(); else finish(); } }, 260); }
  const busy = () => { const N = window.AwsajNF; return !!(N && N.isOpen && N.isOpen() && !(N.isAway && N.isAway())); };
  document.addEventListener('click', e => {
    const n = e.target.closest && e.target.closest('#lyBot [data-sb="next"], #apNext'); if (!n || busy() || isOpen()) return;
    watchNext(sig());
  }, true);
  document.addEventListener('keydown', e => {
    const t = e.target; if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
    if (window.AwsajExitFix && window.AwsajExitFix.isOpen()) return;
    if (isOpen()) { if (e.key === 'Escape') { close(); e.preventDefault(); e.stopPropagation(); } return; }
    if ((e.key === 'ArrowRight' || e.key === 'PageDown') && !e.ctrlKey && !e.metaKey && !e.altKey && !busy()) watchNext(sig());
  }, true);
  addEventListener('resize', place);
  // a slide change (Back, a part dot) while the card is open closes it: the teacher went back to teaching
  let lastI = -2;
  setInterval(() => { const s = slideInfo(); if (isOpen() && lastI !== -2 && s.i !== lastI) close(); lastI = s.i; }, 300);

  window.AwsajEndLesson = { open, close, isOpen, mark, groups: ordered };
  let tries = 0;
  (function wait() {
    if (!addFinish() && tries++ < 100) return setTimeout(wait, 150);
  })();
})();
