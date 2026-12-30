/* The Catch-up path on a strand page (Tim, 25 Dec 2026: "Yes, all strands"): a third view beside the Short path and the Full path.
   Short version of each lesson, about 15 minutes: one Make it and See it, 3 or 4 problems, a 2 question check.
   Ana, 30 Dec 2026: it looks like the other two paths. The chart, its rows and its step checks are pathway.js's own (.cat marks what
   this view shows); this file adds what only Catch-up has: Passed and Not yet on a lesson, the step check that moves the group to the
   next grade, the group and its count, and PDF and Slides that open the 15 minute lesson.
   Data: catchup.json (lessons and problems). Marks: ../player/catchstore.js (the group's, on this computer only).
   The lesson: ../player/catchup.js (#catch=<strand> on the lesson's address). The paper: catchup-paper.html.
   Loaded and drawn by pathway.js: window.AwsajCatchup.draw(box, { s, by, root, data, open(grade) }). An address #catch=<grade> on the
   strand page (the strand assessment's result) opens this view at that grade. */
(function () {
  'use strict';
  if (window.AwsajCatchup) return;
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const S = () => window.AwsajCatchStore;
  const NAME = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' };
  const lessonHref = (root, slug, strand) => root + 'lessons/' + slug + '/#slides&pw=' + encodeURIComponent(strand) + '&catch=' + encodeURIComponent(strand);
  const paperHref = (root, slug, key) => root + 'lessons/intervention/catchup-paper.html?l=' + encodeURIComponent(slug) + (key ? '&key' : '');
  const fullHref = (root, slug, strand) => root + 'lessons/' + slug + '/#slides&pw=' + encodeURIComponent(strand);
  const count = (data, strand) => S().list(data, strand).length;
  const pageOf = box => box.closest('.pwl');

  // PDF and Slides on a Catch-up lesson: the 15 minute paper and lesson in this view, the full lesson's in the other two
  function links(el, on) {
    const box = el.querySelector('[data-cu]'), o = box && box.__cu; if (!o) return;
    el.querySelectorAll('.pc-iv.cat').forEach(row => { const a = row.querySelector('[data-cu-ask]'); if (!a) return; const slug = a.dataset.cuAsk;
      [['[data-sheet-lesson]', paperHref(o.root, slug), 'The 15 minute lesson’s paper: the problems and the 2 question check. The answer key is on it too'],
        ['[data-open-lesson]', lessonHref(o.root, slug, o.s.id), 'The 15 minute lesson: Make it and See it, 3 or 4 problems, a 2 question check']].forEach(([q, h, t]) => {
        const b = row.querySelector(q); if (!b) return; if (!b.__full) b.__full = [b.getAttribute('href'), b.getAttribute('title')];
        const to = on ? [h, t] : b.__full; if (b.getAttribute('href') !== to[0]) { b.setAttribute('href', to[0]); b.setAttribute('title', to[1]); } }); });
  }

  const mk = (kind, v, label, cls, at) => `<button type="button" class="cu-t ${cls}" data-cu-${kind}="${v}" data-at="${esc(at)}">${label}</button>`;
  function draw(box, o) {
    box.__cu = o; const el = pageOf(box), id = o.s.id, L = S().list(o.data, id); if (!L.length || !el) { box.innerHTML = ''; return; }
    const O = S().ORDER, fi = Math.max(0, O.indexOf(S().start(id))), end = O.indexOf(S().end(id)), gs = S().groups(id), g = S().group(id), now = S().now(o.data, id);
    // the count is of the group's own path: from its starting grade to its own grade
    const mine = L.filter(x => { const i = O.indexOf(x.grade); return i >= fi && (end < fi || i <= end); }), done = mine.filter(x => S().state(id, x.slug) === 'p').length;
    const who = gs.length > 1 ? `<label>Group <select data-cu-group>${gs.map(x => `<option value="${esc(x.id)}"${g && x.id === g.id ? ' selected' : ''}>${esc(x.name)}</option>`).join('')}</select></label>` : g ? `<span class="cu-who">Group <b>${esc(g.name)}</b></span>` : '';
    box.innerHTML = who + `<span class="cu-pg"><b data-cu-done>${done} of ${mine.length}</b> passed<i class="cu-pb"><i style="width:${mine.length ? Math.round(100 * done / mine.length) : 0}%"></i></i></span>` + (now ? '' : `<b class="cu-all">${esc(S().after(o.data, id))}</b>`);
    // each lesson: did the group pass its 2 question check?
    el.querySelectorAll('[data-cu-ask]').forEach(a => { const slug = a.dataset.cuAsk, st = S().state(id, slug);
      a.innerHTML = st === 'p' ? `<span class="cu-ok">✓ Passed</span>` + mk('mark', '', 'Undo', 'q', slug)
        : (st === 'n' ? `<a class="cu-t n" href="${esc(fullHref(o.root, slug, id))}" target="_blank" rel="noreferrer" title="Not yet: teach the full lesson, then try the short one again" data-cu-full>Not yet: open the full lesson</a>` : '') +
          mk('mark', 'p', 'Passed', 'y', slug) + (st === 'n' ? '' : mk('mark', 'n', 'Not yet', 'n', slug)); });
    // each grade: the step check After A. Passed opens the next grade
    el.querySelectorAll('[data-cu-step]').forEach(a => { const gr = a.dataset.cuStep, st = S().check(id, gr);
      a.innerHTML = st === 'p' ? `<span class="cu-ok">✓ The group passed the ${NAME[gr]} step check</span>` + mk('check', '', 'Undo', 'q', gr)
        : `<b>${st === 'n' ? 'Not yet. Teach the missed key skills again, then give After B.' : 'Did the group pass the step check?'}</b>` + mk('check', 'p', 'Passed', 'y', gr) + (st === 'n' ? '' : mk('check', 'n', 'Not yet', 'n', gr)); });
    el.querySelectorAll('[data-cu-tick]').forEach(t => { t.hidden = S().check(id, t.dataset.cuTick) !== 'p'; });
    wire(box);
  }

  function say(el, from, to) {
    const m = el.querySelector('[data-cu-msg]'); if (!m) return;
    m.innerHTML = from ? `<span><b>${NAME[from]} step check passed.</b> ${to ? 'You are now on ' + NAME[to] + '.' : 'This was the last grade of this path.'}</span>${to ? `<button type="button" class="cu-t" data-cu-go="${from}">Back to ${NAME[from]}</button>` : ''}` : '';
    m.hidden = !from;
  }
  function wire(box) {
    if (box.__cuOn) return; box.__cuOn = true;
    const el = pageOf(box), live = () => box.isConnected && box.__cu, again = () => { if (live()) draw(box, box.__cu); }, top = () => el.querySelector('.pc-bar').scrollIntoView({ block: 'start' });
    const go = g => { box.__cu.open(g); top(); const b = el.querySelector(`[data-pw-step="${el.dataset.grade}"]`); if (b) b.focus({ preventScroll: true }); };
    const next = g => { const G = [...new Set(S().list(box.__cu.data, box.__cu.s.id).map(x => x.grade))]; return G[G.indexOf(g) + 1] || ''; };
    const onClick = e => {
      if (!box.isConnected) { el.removeEventListener('click', onClick); return; } if (!box.__cu) return;     // the page was drawn again: the new box has its own
      const id = box.__cu.s.id, m = e.target.closest('[data-cu-mark]'), c = e.target.closest('[data-cu-check]'), to = e.target.closest('[data-cu-go]');
      if (to) { say(el, ''); go(to.dataset.cuGo); }
      else if (m) { const slug = m.dataset.at; S().mark(id, slug, m.dataset.cuMark); const b = el.querySelector(`[data-cu-ask="${slug}"] .cu-t`); if (b) b.focus({ preventScroll: true }); }
      else if (c) { const gr = c.dataset.at, v = c.dataset.cuCheck, g = S().group(id), N = window.AwsajNext; S().setCheck(id, gr, v); say(el, '');
        // the group's next step card hears it too
        if (g && N && N.act && v !== 'n') N.act(g, { key: 'post:' + id + ':' + gr }, v === 'p' ? 'ckpass' : 'ckundo');
        if (v === 'p') { const n = next(gr); say(el, gr, n); if (n) go(n); else el.querySelector('[data-cu-msg]').scrollIntoView({ block: 'center' }); }
        else { const b = el.querySelector(`[data-cu-step="${gr}"] .cu-t`); if (b) b.focus({ preventScroll: true }); } } };
    el.addEventListener('click', onClick);
    box.addEventListener('change', e => { if (!e.target.matches('[data-cu-group]')) return; const o = box.__cu, id = o.s.id; S().setGroup(id, e.target.value); say(el, '');
      const n = S().now(o.data, id); o.open((n || {}).grade || S().start(id)); });
    // the strand assessment's link, on this same page
    window.addEventListener('hashchange', () => { const g = asked(); if (!g || !live()) return; S().setStart(box.__cu.s.id, g);
      const v = el.querySelector('.pw-views [data-view=catch]'); if (v) v.click(); go(g); });
    // a mark made in the lesson's own tab, or a group changed in My Teaching, shows here at once
    window.addEventListener('awsaj-catchup-change', again); window.addEventListener('awsaj-teaching-change', again);
    window.addEventListener('storage', e => { if (e.key === S().KEY || e.key === 'awsaj_my_teaching_v1') again(); });
  }
  // the strand assessment's link: #catch=<grade>
  const asked = () => { const m = location.hash.match(/(?:^#|&)catch=(PK|K|G[1-5])(?:&|$)/i); return m ? m[1].toUpperCase() : ''; };
  window.AwsajCatchup = { draw, links, count, asked, lessonHref, paperHref };
})();
