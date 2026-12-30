/* Homework as the lesson's last part (Tim, 23 Dec: "Once you go to homework, I don't know how to get back. Make homework
   just one more of the PDF and slide pages"). It used to open the paper player, another page.
   tools.js loads this file and ../paper/paper.js on a lesson page, before player.js. The homework's questions (Core level:
   lessons/papers/<slug>/homework-core.json, in the lesson's own file) become slides after the lesson's other slides, with
   their teacher notes, drawn by the paper player's own code so they look the same on both. The top bar (partbar.js),
   Contents and Print (nav.js), Steps (probsteps.js), Easier / Same / Harder (regenbtns.js) and the PDF view (player.js
   loadHtmlSheet: LESSON.homeworkHtml, its paper page) know them by data-sec="Homework" and the keys hw-1, hw-2 ...
   Nothing is added when a lesson has no homework. */
(function () {
  'use strict';
  if (window.AwsajHomework) return;
  const A = window.AwsajHomework = { count: 0, hide() { }, reveal() { } };
  const L = window.LESSON, stage = document.getElementById('stage');
  const slug = (decodeURIComponent(location.pathname).match(/\/lessons\/([^/]+)\/[^/]*$/) || [])[1];
  const DIR = (document.currentScript && document.currentScript.src || '').replace(/homework\.js.*$/, '');
  if (!L || !stage || !slug || !DIR) return;
  const link = document.createElement('link'); link.rel = 'stylesheet'; link.href = DIR + '../paper/paper.css'; document.head.appendChild(link);
  window.__paperEmbed = P => {
    delete window.__paperEmbed;
    // the lesson's own file only (lessons/bundles/<slug>.z), which the page needs anyway
    const read = name => { try { const t = window.awsajBundleText && window.awsajBundleText(P.site(`lessons/papers/${slug}/${name}.json`)); return t ? JSON.parse(t) : null; } catch (e) { return null; } };
    const src = `lessons/papers/${slug}/homework-core.json`, d = read('homework-core'); if (!d) return;
    try {
      const F = P.forms(d)[0]; if (!F || !F.items.length) return;
      // the quick facts at the level this class uses (the paper's page reads the same choice)
      const row = read('fluency-row'), g = String((F.generic || {}).grade || '').toUpperCase(); let flu = null;
      if (row && String(row.grade || g).toUpperCase() === g && !P.hwOffset(g, slug)) {
        const levels = Array(row.max).fill({}); levels[row.level - 1] = row.row;
        flu = P.applyFluency(F, { grade: row.grade, levels, lessons: { [slug]: row.level }, skill_info: row.swap });
      } else if (row) {                                   // moved to an easier or harder level, or the class's grade is not the row's: that level is in the whole ladder
        const x = new XMLHttpRequest(); x.open('GET', P.site(P.ladderUrl(F)), false); x.send();
        if (x.status === 200) flu = P.applyFluency(F, JSON.parse(x.responseText));
      }
      F.generic = Object.assign({}, F.generic, { teacher: Object.assign({}, (F.generic || {}).teacher, { launch: ['Say: "This is your homework. Do the quick facts first. Then do the other problems."'] }) });
      const B = P.build(d, F, false, src, null, null, flu, { pfx: 'hw', name: 'Homework', color: '#1E6B2E' });
      const n0 = stage.querySelectorAll('section').length, last = [...stage.querySelectorAll(':scope > section')].pop();
      const pad = (k, v) => { const a = L[k] = Array.isArray(L[k]) ? L[k] : []; while (a.length < n0) a.push(''); a.push(...v); };
      last.insertAdjacentHTML('afterend', B.stage.join(''));
      pad('notes', B.notes); pad('guideSlides', B.guides); pad('guideIntros', B.guides.map(() => ''));
      Object.keys(B.problems).forEach(k => { B.problems[k].sec = 'Homework'; });
      L.guideProblems = Object.assign(L.guideProblems || {}, B.problems);
      L.guide = L.guide || {}; if (!L.guide.Homework) L.guide.Homework = B.guide;
      L.homeworkHtml = B.print + '&seen=0';      // the PDF view loads the page at once: not yet seen (partbar.js calls given)
      const parts = read('parts'), hp = ((parts && parts.parts) || []).find(x => x.key === 'homework'), sup = hp && hp.levels && hp.levels.support;
      Object.assign(A, { count: B.stage.length, file: window.awsajBundleText(P.site('lessons/player/paper_matches/' + slug + '.json')) ? slug + '/homework-core' : '',   // Easier / Same / Harder: only when it has matches
         print: B.print, printKey: B.printKey, given() { if (flu) P.hwGiven(slug, flu.grade); },
        support: sup ? B.print.replace(encodeURIComponent(src), encodeURIComponent(sup)) : '' });
      addEventListener('load', () => P.afterPlayer());
      // each question as big as its slide allows (the lesson's own slides: fillSlide in player.js). A question with a drawing
      // fills the slide by itself (paper.css .pp-fig) and is only made smaller when it does not fit
      const fits = c => { const b = c.getBoundingClientRect(); return [...c.querySelectorAll('.pp-ch, .pp-pr, .pp-seq, .pp-aline > *, .pp-box, .pp-choices, .pp-circle > span, .pp-column, .pp-chs, .pp-wline')].every(x => { const r = x.getBoundingClientRect(); return !r.width || (r.left >= b.left - 1 && r.right <= b.right + 1 && r.top >= b.top - 1 && r.bottom <= b.bottom + 1); }); };
      const fit = c => {
        if (!c.offsetWidth) return;
        const words = ((c.querySelector('.pp-pr') || {}).textContent || '').trim().length;
        let z = c.querySelector('.pp-fig, .pp-fpic, .pp-pic, .pp-side') || c.matches('.pp-side') ? 1 : words > 60 ? 1.2 : words > 26 ? 1.5 : 2.2;
        c.style.zoom = z; let k = 1; c.style.removeProperty('--cf');
        if (c.querySelector('.pp-circle') && !c.querySelector('.pp-circle svg')) while (k > .4 && !fits(c)) c.style.setProperty('--cf', k = +(k - .05).toFixed(2));      // words to circle: they get smaller before the question does
        for (c.style.zoom = z; z > .5 && !fits(c); c.style.zoom = z) z = +(z - .05).toFixed(2);
      };
      const seen = new ResizeObserver(es => es.forEach(e => fit(e.target)));
      stage.querySelectorAll('section[data-sec="Homework"] .pp-card').forEach(c => seen.observe(c));
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => stage.querySelectorAll('section.on[data-sec="Homework"] .pp-card').forEach(fit));
      // Show answer in the PDF view (magic.js): on the homework page (its frame), each answer in red in its own place
      const RED = '#C62828', GP = L.guideProblems;
      const mark = el => { el.dataset.hwRev = '1'; el.style.outline = '3px solid ' + RED; el.style.outlineOffset = '2px'; el.style.borderRadius = '10px'; };
      A.reveal = (p, a) => {
        if (p.querySelector('[data-hw-rev]')) return;
        const ix = (GP[p.dataset.q] || {}).pix, ch = [...p.querySelectorAll('.pp-choices li, .pp-circle > span')], doc = p.ownerDocument;
        if (ch.length && ch[ix]) return mark(ch[ix]);
        const say = x => String(x).replace(/\s+/g, ' ').trim().toLowerCase(), same = ch.filter(c => say(c.textContent) === say(a));      // no number kept for the right choice: the one with the answer's own words
        if (same.length === 1) return mark(same[0]);
        const put = (i, t) => { const s = doc.createElement('span'); s.dataset.hwRev = '1'; s.style.cssText = 'color:' + RED + ';font-weight:700;margin:0;padding:0'; s.textContent = t; i.appendChild(s); };
        const tok = v => String(v).replace(/,/g, '').match(/[−-]?\d[.:]?|[<>=]/g) || [];
        const boxes = [...p.querySelectorAll('.pp-box')], all = [...p.querySelectorAll('.pp-box i')], t = tok(a), empty = all.every(i => !i.textContent.trim());
        // only when the answer is nothing but its digits (a word or a unit in it goes in the note below)
        if (all.length && empty && !/[a-z×÷+]/i.test(a)) {
          if (t.length === all.length) return all.forEach((i, k) => put(i, t[k]));
          if (boxes.length === 1 && t.length && t.length < all.length) return all.slice(-t.length).forEach((i, k) => put(i, t[k]));
        }
        const n = doc.createElement('div'); n.dataset.hwRev = 'note'; n.textContent = 'Answer: ' + a;
        n.style.cssText = 'position:absolute;right:3mm;top:2mm;max-width:60%;background:#fff;border:2px solid ' + RED + ';color:' + RED + ';border-radius:2mm;padding:.5mm 2mm;font:700 13pt Andika,sans-serif;z-index:5';
        if (doc.defaultView.getComputedStyle(p).position === 'static') p.style.position = 'relative';
        p.appendChild(n); place(p, n);
      };
      // the note stands where nothing is printed: the right side first, from the top down, then further left, then in smaller words
      const place = (p, n) => {
        const doc = p.ownerDocument, b = p.getBoundingClientRect(), k = b.width / (p.offsetWidth || 1) || 1, R = [], w = doc.createTreeWalker(p, 4);
        for (let x; (x = w.nextNode());) if (x.textContent.trim() && !n.contains(x)) { const r = doc.createRange(); r.selectNodeContents(x); R.push(...r.getClientRects()); }
        p.querySelectorAll('img, table, .pp-box, .pp-circle > span, svg path, svg rect, svg line, svg circle, svg ellipse, svg polygon, svg image, svg text').forEach(x => R.push(x.getBoundingClientRect()));
        const G = 3, at = [];
        for (const pt of [13, 11, 9.5]) {
          n.style.fontSize = pt + 'pt'; const r = n.getBoundingClientRect(), W = r.width, H = r.height;
          for (let x = b.right - W - 8; x >= b.left + 4; x -= 12) for (let y = b.top + 6; y + H <= b.bottom - 3; y += 6) {
            const over = R.reduce((s, q) => s + Math.max(0, Math.min(q.right, x + W + G) - Math.max(q.left, x - G)) * Math.max(0, Math.min(q.bottom, y + H + G) - Math.max(q.top, y - G)), 0);
            at.push([over, x, y, pt]); if (!over) break;
          }
          if (at.some(q => !q[0])) break;
        }
        const best = at.reduce((m, q) => (!m || q[0] < m[0] ? q : m), null); if (!best) return;
        n.style.fontSize = best[3] + 'pt'; n.style.right = 'auto'; n.style.maxWidth = 'none'; n.style.width = 'max-content'; n.style.whiteSpace = 'normal';
        n.style.left = (best[1] - b.left) / k - p.clientLeft + 'px'; n.style.top = (best[2] - b.top) / k - p.clientTop + 'px';
        if (n.offsetWidth > p.offsetWidth * .6) { n.style.width = 'auto'; n.style.maxWidth = '60%'; }
      };
      A.hide = root => root.querySelectorAll('[data-hw-rev]').forEach(x => { if (x.matches('li, .pp-circle > span')) { delete x.dataset.hwRev; x.style.outline = x.style.outlineOffset = x.style.borderRadius = ''; } else x.remove(); });
    } catch (e) { if (window.console) console.error('Homework could not be added to the lesson:', e); }
  };
})();
