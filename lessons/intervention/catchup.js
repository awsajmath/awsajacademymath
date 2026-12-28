/* The Catch-up path on a strand page (Tim, 25 Dec 2026: "Yes, all strands"; mockup site-audit-25dec/mockups/04-catch-up-path):
   a third view beside the Short path and the Full path. Short version of each lesson, about 15 minutes: one Make it
   and See it, 3 or 4 problems, a 2 question check. Pass: go on. Not yet: open the full lesson.
   Data: catchup.json (lessons and problems). Ticks: ../player/catchstore.js (the group's, on this computer only).
   The lesson: ../player/catchup.js (#catch=<strand> on the lesson's address). The paper: catchup-paper.html.
   Loaded and drawn by pathway.js: window.AwsajCatchup.draw(box, { s, by, root, data }). An address #catch=<grade> on the strand
   page (the strand assessment's result) opens this view at that grade. */
(function () {
  'use strict';
  if (window.AwsajCatchup) return;
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const S = () => window.AwsajCatchStore;
  const NAME = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' }, SHORT = g => (g === 'PK' ? 'PK4' : g);
  const COL = { PK: ['#F2C8A0', '#1A1614'], K: ['#F6C96A', '#1A1614'], G1: ['#E86A5C', '#1A1614'], G2: ['#9AB88B', '#0F1C10'], G3: ['#7A9AC2', '#1A1614'], G4: ['#C291B8', '#1A1614'], G5: ['#8B7FC0', '#1A1614'] };
  const plural = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
  const TICK = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>';
  const lessonHref = (root, slug, strand) => root + 'lessons/' + slug + '/#slides&pw=' + encodeURIComponent(strand) + '&catch=' + encodeURIComponent(strand);
  const paperHref = (root, slug, key) => root + 'lessons/intervention/catchup-paper.html?l=' + encodeURIComponent(slug) + (key ? '&key' : '');
  const fullHref = (root, slug, strand) => root + 'lessons/' + slug + '/#slides&pw=' + encodeURIComponent(strand);
  const NEW = 'target="_blank" rel="noreferrer"';
  const count = (data, strand) => S().list(data, strand).length;

  function card(o, x, n, now) {
    const id = o.s.id, t = (o.data.lessons[x.slug] || {}).t || x.slug, st = S().state(id, x.slug), here = now && now.slug === x.slug && now.grade === x.grade;
    const C = COL[x.grade], b = (act, label, cls) => `<button type="button" class="cu-t ${cls || ''}" data-cu-mark="${act}" data-slug="${esc(x.slug)}" data-t="${esc(t)}">${label}</button>`;
    let side;
    if (here) side = `<div class="cu-act"><a class="cu-go" href="${esc(lessonHref(o.root, x.slug, id))}" ${NEW} data-cu-start="${esc(x.slug)}">${st === 'n' ? 'Try again' : 'Start'}</a>` +
      `<a class="cu-b" href="${esc(paperHref(o.root, x.slug))}" ${NEW}>Print</a><a class="cu-b" href="${esc(paperHref(o.root, x.slug, 1))}" ${NEW}>Answers</a></div>`;
    else if (st === 'p') side = `<span class="cu-ok">${TICK}Passed</span>${b('', 'Undo', 'q')}`;
    else side = st === 'n' ? '<span class="cu-not">Not yet</span>' : '<span class="cu-later">later</span>';
    const foot = here ? (st === 'n' ? `<p class="cu-ny"><b>Not yet.</b> Teach the full lesson, then try again. <a class="cu-b" href="${esc(fullHref(o.root, x.slug, id))}" ${NEW}>Open the full lesson</a></p>` : '') +
      `<p class="cu-ask"><span>Did the group pass the check?</span>${b('p', 'Passed', 'y')}${st === 'n' ? '' : b('n', 'Not yet', 'n')}</p>` : '';
    return `<li class="cu-c${here ? ' here' : ''}${st === 'p' ? ' done' : ''}" data-cu-slug="${esc(x.slug)}"><div class="cu-row"><i class="cu-g" style="background:${C[0]};color:${C[1]}">${SHORT(x.grade)}</i>` +
      `<a class="cu-n" href="${esc(lessonHref(o.root, x.slug, id))}" ${NEW} title="Open this 15 minute lesson">${n}. ${esc(t)}</a>${side}</div>${foot}</li>`;
  }

  function draw(box, o) {
    const id = o.s.id, L = S().list(o.data, id); if (!L.length) { box.innerHTML = ''; return; }
    const st = S().start(id), grades = S().ORDER.filter(g => L.some(x => x.grade === g));
    // a starting grade with no lesson here (PK in a strand that opens in K): the next grade that has one
    const from = grades.find(g => S().ORDER.indexOf(g) >= S().ORDER.indexOf(st)) || grades[0], fi = S().ORDER.indexOf(from);
    const now = S().now(o.data, id), gs = S().groups(id), g = S().group(id);
    // the count stops at the group's own grade, like the path
    const end = S().ORDER.indexOf(S().end(id)), low = L.filter(x => S().ORDER.indexOf(x.grade) < fi).length;
    const mine = L.filter(x => { const i = S().ORDER.indexOf(x.grade); return i >= fi && (end < fi || i <= end); }), done = mine.filter(x => S().state(id, x.slug) === 'p').length;
    const no = x => L.filter(y => y.grade === x.grade).indexOf(x) + 1;
    const sec = gr => { const X = L.filter(x => x.grade === gr), d = X.filter(x => S().state(id, x.slug) === 'p').length;
      return `<section class="cu-sec" data-cu-grade="${gr}"><h3><i style="background:${COL[gr][0]}"></i>${NAME[gr]}<small>${plural(X.length, 'lesson')}${d ? ' · ' + d + ' passed' : ''}</small></h3><ol class="cu-list">${X.map(x => card(o, x, no(x), now)).join('')}</ol></section>`; };
    const before = grades.filter(x => S().ORDER.indexOf(x) < fi);
    const who = gs.length > 1 ? `<label>Group <select data-cu-group>${gs.map(x => `<option value="${esc(x.id)}"${g && x.id === g.id ? ' selected' : ''}>${esc(x.name)}</option>`).join('')}</select></label>` : g ? `<span class="cu-who">Group <b>${esc(g.name)}</b></span>` : '';
    box.innerHTML = `<div class="cu-rule"><p><b>Each lesson, about 15 minutes:</b> <span>Make it and See it</span><i>›</i><span>3 or 4 problems</span><i>›</i><span>2 question check</span></p><p><b class="y">Pass?</b> Go on. <b class="n">Not yet?</b> Open the full lesson.</p></div>` +
      `<div class="cu-bar">${who}<label>Start at <select data-cu-start-grade>${grades.map(x => `<option value="${x}"${x === from ? ' selected' : ''}>${NAME[x]}</option>`).join('')}</select></label>` +
      `<span class="cu-pg"><b data-cu-done>${done} of ${mine.length}</b> passed<i class="cu-pb"><i style="width:${mine.length ? Math.round(100 * done / mine.length) : 0}%"></i></i></span>${now ? '' : `<b class="cu-all">${esc(S().after(o.data, id))}</b>`}</div>` +
      grades.filter(x => !before.includes(x)).map(sec).join('') +
      (before.length ? `<details class="cu-below"${box.__cuBelow ? ' open' : ''}><summary>Before the start: ${before.map(x => NAME[x]).join(', ')} (${plural(low, 'lesson')})</summary>${before.map(sec).join('')}</details>` : '') +
      `<p class="cu-note">Ticks are for the group, saved on this computer only. No student names. The 15 minutes is an estimate.<br>Pass: about 8 of every 10 students get both check questions right.</p>`;
    box.__cu = o; wire(box);
  }
  function wire(box) {
    if (box.__cuOn) return; box.__cuOn = true;
    const again = () => { if (box.isConnected && box.__cu) draw(box, box.__cu); };
    box.addEventListener('click', e => { const b = e.target.closest('[data-cu-mark]'); if (!b) return;
      const slug = b.dataset.slug; S().mark(box.__cu.s.id, slug, b.dataset.cuMark);
      const el = box.querySelector('.cu-c.here .cu-go') || box.querySelector(`[data-cu-slug="${slug}"] a`); if (el) el.focus({ preventScroll: true }); });
    box.addEventListener('change', e => { const x = e.target, id = box.__cu.s.id;
      if (x.matches('[data-cu-group]')) S().setGroup(id, x.value); else if (x.matches('[data-cu-start-grade]')) S().setStart(id, x.value); });
    box.addEventListener('toggle', e => { if (e.target.matches('.cu-below')) box.__cuBelow = e.target.open; }, true);
    // the strand assessment's link, on this same page
    window.addEventListener('hashchange', () => { const g = asked(); if (!g || !box.isConnected || !box.__cu) return; S().setStart(box.__cu.s.id, g);
      const v = box.closest('.pwl').querySelector('.pw-views [data-view=catch]'); if (v) v.click(); box.scrollIntoView({ block: 'start' }); });
    // a mark made in the lesson's own tab, or a group changed in My Teaching, shows here at once
    window.addEventListener('awsaj-catchup-change', again); window.addEventListener('awsaj-teaching-change', again);
    window.addEventListener('storage', e => { if (e.key === S().KEY || e.key === 'awsaj_my_teaching_v1') again(); });
  }
  // the strand assessment's link: #catch=<grade>
  const asked = () => { const m = location.hash.match(/(?:^#|&)catch=(PK|K|G[1-5])(?:&|$)/i); return m ? m[1].toUpperCase() : ''; };
  window.AwsajCatchup = { draw, count, asked, lessonHref, paperHref };
})();
