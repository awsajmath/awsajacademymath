/* Guided strand assessment (Tim, 25 Dec 2026): one student, one question at a time, for all 8 strands, Forms A and B.
   The teacher taps Right or Not yet; the page picks the next grade, stops at the right time and shows the starting grade
   and the first lesson of the Short path there.

   The stop rule (Tim, 25 Dec; the same as lessons/_kit/tests/placement.py): a grade is missed with 0 or 1 of 3 right.
   Stop after 2 missed grades in a row and start at the first of the two. If only Grade 5 is missed, start at Grade 5.

   NOTHING about the student is saved or sent: the answers live in `marks` on this page only, and are gone when it closes.

   The questions are the paper's own (strand-<slug>/<form>.html, drawn in a frame), the answers are the printed key's
   (<form>-key.html), the read aloud lines are items.json's. So a corrected paper is corrected here too. */
(function () {
  'use strict';
  const G = [['PK', 'PK4', 'PK4', '#FAE7D2'], ['K', 'K', 'Kindergarten', '#FFF1C9'], ['G1', '1', 'Grade 1', '#FADBD5'], ['G2', '2', 'Grade 2', '#DDE8D3'],
    ['G3', '3', 'Grade 3', '#D5E1EF'], ['G4', '4', 'Grade 4', '#ECD7E7'], ['G5', '5', 'Grade 5', '#DCD7EE']];
  const STRANDS = { 'counting-place-value': 'Counting and Place Value', 'addition-subtraction': 'Addition and Subtraction', 'multiplication-division-operations': 'Multiplication and Division',
    'fractions-decimals-percentages': 'Fractions, Decimals and Percentages', measurement: 'Measurement', geometry: 'Geometry', 'statistics-data': 'Statistics and Data', 'operations-algebra': 'Operations and Algebra' };
  const PER = 3, PASS = 2;
  const el = document.getElementById('gs'), q = new URLSearchParams(location.search);
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const frac = t => esc(t).replace(/(^|[^\d/])(\d+)\/(\d+)(?![\d/])/g, '$1<span class="gs-fr"><i>$2</i><i>$3</i></span>');
  const strand = STRANDS[q.get('strand')] ? q.get('strand') : '';
  let form = q.get('form') === 'B' ? 'B' : 'A', marks = [], items = [], answers = {}, frame = null, pathways = null;

  // ---------- the rule: marks (true / false, in question order) -> where the student is
  function state(m) {
    const right = [];
    for (let g = 0; g * PER < m.length; g++) { const a = m.slice(g * PER, g * PER + PER); right.push({ n: a.filter(Boolean).length, given: a.length, done: a.length === PER }); }
    const miss = g => right[g] && right[g].done && right[g].n < PASS;
    let start = null;
    for (let g = 1; g < G.length && start === null; g++) if (miss(g - 1) && miss(g)) start = g - 1;
    const over = start !== null || m.length >= G.length * PER;
    if (over && start === null && miss(G.length - 1)) start = G.length - 1;
    return { right, over, start, grade: Math.min(G.length - 1, Math.floor(m.length / PER)), slips: G.map((x, g) => g).filter(g => miss(g) && right[g + 1] && right[g + 1].done && !miss(g + 1)) };
  }

  const top = btn => `<header class="gs-top"><b>Strand assessment · ${esc(STRANDS[strand])} · Form ${form}</b><span>One student. Nothing is saved.</span>${btn}</header>`;
  const strandHref = '../../intervention/' + strand + '/';

  function intro() {
    marks = []; el.className = 'gs';
    el.innerHTML = top(`<a class="gs-btn" href="${strandHref}">✕ Close</a>`) + `<section class="gs-page"><h1>Give the strand assessment, one question at a time</h1>
      <ol class="gs-steps"><li><i>1</i><b>Read it aloud</b>Sit with one student. Read the yellow box.</li><li><i>2</i><b>The student answers</b>They point, say it, or write it on a whiteboard or paper.</li>
      <li><i>3</i><b>Tap Right or Not yet</b>The page picks the next question and stops at the right time.</li></ol>
      <div class="gs-forms"><div class="gs-seg" role="group" aria-label="Which form">${['A', 'B'].map(f => `<button type="button" data-form="${f}" aria-pressed="${f === form}">Form ${f}</button>`).join('')}</div>
      <button type="button" class="gs-btn pri" data-start>Start with PK4 ›</button></div>
      <p class="gs-fine">Every student starts at PK4. It stops after 2 missed grades in a row (0 or 1 right of 3).<br>Form A: before the strand is first taught. Form B: the retest at the end of the domain.</p></section>`;
  }

  function tiles(s, end) {
    return `<ol class="gs-tiles">${G.map((x, g) => { const r = s.right[g], now = !end && g === s.grade;
      const t = end ? (r && r.done ? `<small class="${r.n < PASS ? 'no' : 'ok'}">${r.n} of 3<span> · ${r.n < PASS ? 'missed' : 'passed'}</span></small>` : `<small>${r ? 'not finished' : 'not asked'}</small>`)
        : `<small>${now ? 'Now: ' + (marks.length % PER + 1) + ' of 3' : ''}</small>`;
      return `<li style="--t:${x[3]}" class="${end ? (r ? 'seen' : 'off') + (s.start === g ? ' start' : '') : now ? 'now' : g < s.grade ? 'seen' : ''}"${now ? ' aria-current="step"' : ''}><b>${x[1]}</b>${t}</li>`; }).join('')}</ol>`;
  }

  // ---------- one question
  function ask() {
    const s = state(marks); if (s.over) return done();
    const n = marks.length, it = items[n];
    if (!el.classList.contains('ask')) {
      el.className = 'gs ask';
      el.innerHTML = top('<button type="button" class="gs-btn" data-stop>✕ Stop</button>') + '<div data-tiles></div><div class="gs-card" data-card></div><div class="gs-bar"><div class="gs-say" aria-live="polite"></div>' +
        '<button type="button" class="gs-btn gs-back" data-back>‹ Back</button><button type="button" class="gs-big yes" data-mark="1">✓ Right</button><button type="button" class="gs-big" data-mark="0">Not yet</button></div>';
      frame = document.createElement('iframe'); frame.title = 'The question'; frame.tabIndex = -1; frame.src = '../strand-' + strand + '/' + form + '.html';
      frame.addEventListener('load', () => { frame.ready = true; draw(); }); el.querySelector('[data-card]').appendChild(frame);
    }
    el.querySelector('[data-tiles]').innerHTML = tiles(s);
    const say = /^Say: "([\s\S]*?)"(?= (?:Point|Read)|$)/.exec(it.read_aloud || ''), line = say ? say[1] : it.read_aloud || it.prompt;
    el.querySelector('.gs-say').innerHTML = `<p><b>Read aloud:</b> “${frac(line)}”</p><button type="button" class="gs-ans" data-ans aria-expanded="false"><b>Right answer:</b> <u>tap to see</u></button>`;
    el.querySelector('[data-back]').disabled = !n;
    draw();
  }
  // the paper's own question box, as big as the card allows: the words on top, the picture and answer boxes under them
  function draw() {
    if (!frame || !frame.ready || !el.classList.contains('ask')) return;
    const d = frame.contentDocument, cell = d.querySelectorAll('.cell[data-q]')[marks.length]; if (!cell) return;
    if (!d.getElementById('gq-css')) { const c = d.createElement('style'); c.id = 'gq-css';
      c.textContent = 'html,body{overflow:hidden!important;background:#fff!important;margin:0!important}#pages{visibility:hidden!important;position:absolute!important;left:0;top:0}#gq{position:fixed;inset:0;background:#fff;z-index:9;padding:16px 24px;display:flex;flex-direction:column}' +
        '#gq .qh{display:flex;gap:16px;align-items:center;flex:none;margin:0;font-size:32px;line-height:1.25}#gq .qh .ccss{display:none}#gq .qh .num{flex:none;width:52px;height:52px;font:700 27px/52px Lexend,sans-serif;margin:0;background:#1F4E8C;color:#fff}#gq .qh .prompt{font-family:Lexend,Andika,sans-serif;font-weight:700;font-size:inherit}' +
        '#gq .fit{flex:1;min-height:0;position:relative;margin-top:8px}#gq .side{display:flex;gap:34px;align-items:center;justify-content:center;width:max-content}#gq .side .vis{flex:none}#gq .side svg{max-width:none!important}#gq .side p{margin:6px 0}#gq .side .choices{display:flex;flex-direction:column;gap:10px}#gq .cq{text-align:center;margin:0}#gq .mleft{width:100%;text-align:center}#gq .in{position:absolute;left:0;top:0;transform-origin:0 0;border:0!important}@media(max-width:700px){#gq{padding:10px}#gq .qh{font-size:22px;gap:10px}#gq .qh .num{width:40px;height:40px;line-height:40px;font-size:21px}}'; d.head.appendChild(c); }
    const w = cell.offsetWidth, old = d.getElementById('gq'); if (old) old.remove();
    const box = d.createElement('div'); box.id = 'gq'; box.innerHTML = '<div class="fit"></div>';
    const c = cell.cloneNode(true); let head = c.querySelector('.qh');
    if (!head) {                                                   // a calculation box (.calcA): its number and words are in a band over the working grid
      head = d.createElement('div'); head.className = 'qh'; const pr = c.querySelector('.cpr') || d.createElement('span'); pr.className = 'prompt'; head.append(c.querySelector('.num'), pr); c.classList.remove('calcA'); }
    c.querySelectorAll('.ccss,.cgrid,.mgrid').forEach(x => x.remove());                 // the student works on paper, not on the screen
    c.classList.remove('mstep'); box.prepend(head); c.classList.add('in'); c.style.width = w + 'px'; c.style.height = 'auto'; c.querySelectorAll('.gapb').forEach(x => x.remove());
    const fit = box.querySelector('.fit'); fit.appendChild(c); d.body.appendChild(box);
    // the drawn part of the box, and how big it can be; a tall picture may be bigger with the answer boxes beside it
    const area = () => {
      const o = c.getBoundingClientRect(), R = [...c.querySelectorAll('svg,img,.ch,.box,.sfrac,.drawbox,p,table')].filter(x => !x.parentElement.closest('svg')).map(x => {
        if (x.tagName !== 'P') return x.getBoundingClientRect(); const r = d.createRange(); r.selectNodeContents(x); return r.getBoundingClientRect(); }).filter(r => r.width && r.height);
      if (!R.length) return null;
      const x = Math.min(...R.map(r => r.left)) - o.left - 4, y = Math.min(...R.map(r => r.top)) - o.top - 4, W = Math.max(...R.map(r => r.right)) - o.left + 4 - x, H = Math.max(...R.map(r => r.bottom)) - o.top + 4 - y;
      return { x, y, W, H, k: Math.min(fit.clientWidth / W, fit.clientHeight / H, 2.4) };
    };
    let A = area(); if (!A) return;
    const vis = c.querySelector('.vis'), rest = vis ? [...vis.parentElement.children].filter(x => x !== vis && x.textContent.trim() + x.querySelectorAll('.box').length) : [];
    if (vis && rest.length && A.k < 1.7) {
      const side = d.createElement('div'); side.className = 'side'; vis.parentElement.appendChild(side); const st = d.createElement('div'); side.append(vis, st); st.append(...rest);
      const B = area(); if (B && B.k > A.k * 1.15) A = B; else { side.replaceWith(vis, ...rest); A = area(); }
    }
    c.style.transform = `translate(${(fit.clientWidth - A.W * A.k) / 2 - A.x * A.k}px,${(fit.clientHeight - A.H * A.k) / 2 - A.y * A.k}px) scale(${A.k})`;
  }

  // ---------- the end: the starting grade and the first lesson there
  function done(stopped) {
    const s = state(marks), g = s.start === null ? null : G[s.start], early = stopped && !s.over;
    el.className = 'gs'; frame = null;
    const place = g ? `<small>Start at</small><b>${g[2]}</b>` : early ? '<small>Stopped early</small><b>No grade yet</b>' : '<small>Passed</small><b>Grade 5</b>';
    const why = g ? (s.start === G.length - 1 ? 'Only Grade 5 was missed at the end, so start at Grade 5.' : `${g[2]} and ${G[s.start + 1][2]} were both missed, so start at the first of the two.`)
      : early ? 'The assessment needs 2 missed grades in a row to show a starting grade. Go on with the next question, or finish another day with a new start.' : 'The student did not miss 2 grades in a row. This strand does not need an Intervention starting grade.';
    el.innerHTML = top(`<a class="gs-btn" href="${strandHref}">✕ Close</a>`) + `<section class="gs-page" data-end><div class="gs-res" style="--t:${g ? g[3] : '#F1EDE4'}"><div class="gs-place" data-place="${g ? g[0] : ''}">${place}</div><div class="gs-why"><p>${esc(why)}</p><div data-lesson></div>${g ? catchUp(g) : ''}</div></div>` +
      tiles(s, true) + `<div class="gs-note">${s.slips.length ? `<p><b>Look again:</b> ${s.slips.map(i => G[i][2]).join(' and ')} ${s.slips.length > 1 ? 'were' : 'was'} missed, but the next grade was passed. It may be a slip.</p>` : ''}<p><b>This is a guide.</b> Ask if the student can access grade level work. Think about class dynamics too.</p>` +
      `<p><b>Nothing is saved.</b> ${g ? 'Write the starting grade on your own list before you go on.' : 'The marks are gone when you close this page.'}</p></div>` +
      `<div class="gs-row">${early ? '<button type="button" class="gs-btn pri" data-go>Go on ›</button>' : ''}<button type="button" class="gs-btn${early ? '' : ' pri'}" data-next>Next student ›</button>${marks.length ? '<button type="button" class="gs-btn" data-back>‹ Change the last answer</button>' : ''}</div></section>`;
    window.scrollTo(0, 0);
    if (g) lessonAt(g).then(h => { const b = el.querySelector('[data-end] [data-lesson]'); if (b) b.innerHTML = h; });
  }
  // the Catch-up path from the starting grade (../../intervention/catchup.js reads #catch=<grade> and sets the GROUP's start; nothing about the student)
  const catchUp = g => `<h2>Little time? Use the Catch-up path</h2><div class="gs-row"><a class="gs-btn" data-catch target="_blank" rel="noreferrer" href="${strandHref}#catch=${g[0]}">Catch-up from ${esc(g[2])}</a></div>` +
    `<p class="gs-sm">Short version of each lesson, about 15 minutes. For 1 or 2 grades behind. It sets your group to start at ${esc(g[2])}.</p>`;
  function lessonAt(g) {
    pathways = pathways || fetch('../../intervention/pathways.json').then(r => r.json());
    return pathways.then(p => {
      const r = p.strands.find(x => x.id === strand).rungs.find(x => x.grade === g[0]), st = r && (r.steps.find(x => x.short && x.built) || r.steps.find(x => x.built));
      if (!st) return '';
      return `<h2>First lesson on the Short path</h2><span class="gs-les">${frac(st.title)}</span><div class="gs-row"><a class="gs-btn pri" target="_blank" rel="noreferrer" href="../../${esc(st.step)}/#slides">Open the lesson</a><a class="gs-btn" target="_blank" rel="noreferrer" href="${strandHref}#step-${esc(st.step)}">See the ${esc(g[2])} lessons</a></div>`;
    }).catch(() => { pathways = null; return `<a class="gs-btn" href="${strandHref}">Open the strand page</a>`; });
  }

  const text = a => { a.querySelectorAll('.sfrac').forEach(x => { x.textContent = (/\d$/.test((x.previousSibling || {}).textContent || '') ? ' ' : '') + x.querySelector('.fn').textContent + '/' + x.querySelector('.fd').textContent; }); return a.textContent.trim(); };
  function load() {
    const base = '../strand-' + strand + '/', f = form, get = (u, t) => fetch(base + u).then(r => { if (!r.ok) throw new Error(u); return r[t](); });
    return Promise.all([get('items.json', 'json'), get(f + '-key.html', 'text')]).then(([j, k]) => {
      if (f !== form) return;
      items = j.forms[f].sections.reduce((a, s) => a.concat(s.items), []); answers = {};
      new DOMParser().parseFromString(k, 'text/html').querySelectorAll('table.kt tr').forEach(r => { const n = r.querySelector('td.n'), a = r.querySelector('td.ans'); if (n && a) answers[+n.textContent] = text(a); });
    });
  }

  el.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return; const d = b.dataset;
    if (d.form) { form = d.form; history.replaceState(null, '', '?strand=' + strand + '&form=' + form); intro(); el.querySelector(`[data-form="${form}"]`).focus(); }
    else if ('start' in d) { b.disabled = true; load().then(ask, () => { b.disabled = false; b.insertAdjacentHTML('afterend', '<p class="gs-fine" role="alert">The questions did not load. Check the internet and try again.</p>'); }); }
    else if (d.mark) { if (Date.now() - (ask.t || 0) < 350) return; ask.t = Date.now(); marks.push(d.mark === '1'); ask(); }       // a double tap marks one question only
    else if ('back' in d) { marks.pop(); ask(); }
    else if ('stop' in d) done(true);
    else if ('go' in d) ask();
    else if ('next' in d) intro();
    else if ('ans' in d) { const on = b.getAttribute('aria-expanded') !== 'true'; b.setAttribute('aria-expanded', on); b.innerHTML = '<b>Right answer:</b> ' + (on ? `<strong>${frac(answers[marks.length + 1] || items[marks.length].answer)}</strong> <u>hide</u>` : '<u>tap to see</u>'); }
  });
  window.addEventListener('resize', draw);
  if (window.ResizeObserver) new ResizeObserver(draw).observe(el);
  window.AwsajGuided = { state };
  if (strand) { document.title = 'Strand assessment · ' + STRANDS[strand]; intro(); }
  else el.innerHTML = `<section class="gs-page"><h1>Guided strand assessment</h1><p>Choose a strand.</p><div class="gs-row">${Object.keys(STRANDS).map(s => `<a class="gs-btn" href="?strand=${s}&amp;form=A">${esc(STRANDS[s])}</a>`).join('')}</div></section>`;
})();
