/* Mastery Practice (Tim, 23 Dec): unaided practice after Extra Practice, front and back for each type of problem. Front =
   an anchor chart (3 steps, in color) and 2 "Finish it" problems with some steps done; back = 4 "On your own" problems;
   then the Mastery exit ticket. Everything comes from lessons/<slug>/mastery.js (window.MASTERY, made by
   lessons/_kit/mastery/build.py). This file runs BEFORE player.js:
     in a lesson: it adds the slides at the end of the lesson and each problem's teacher note (its tools, Steps, supports),
       so the player, the Steps window and the Guide treat them like the lesson's other problems (keys mastery-1 ...);
     lessons/mastery/?l=<slug> (its paper; &key = the answer key) uses AwsajMastery.pages.
   The skill page (Tim, 25 Dec) comes after the last type and before the exit ticket: explanation page, practice page, then just the
   problems of every type on one page, minimal help (M.skill, _kit/mastery/skill.py).
   Every problem is numbered 1, 2, 3 ... through all the types, the same number on the slide and on the paper. */
(function () {
  'use strict';
  const M = window.MASTERY; if (!M) return;
  const A = window.AwsajMastery = { data: M };
  // (nothing of the page is changed when a lesson has no window.MASTERY)
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const PK = M.grade === 'PK';      // Pre-K: 1 Finish it and 2 On your own for each type, big, and the teacher reads the words
  const GN = PK ? 'Pre-K' : M.grade === 'K' ? 'Kindergarten' : 'Grade ' + M.grade;
  const total = M.types.length;
  // a blank line [[answer]] ([[w|answer]]: a long one); show = write the answer on it
  const blanks = (h, show) => String(h).replace(/\[\[(w\|)?(.*?)\]\]/g, (_, w, a) => `<span class="ms-ln${w ? ' w' : ''}${show ? ' f' : ''}">${show ? a : ''}</span>`);
  const words = h => blanks(String(h).replace(/___/g, '[[]]'), false);
  // the steps of a "Finish it" problem: the first ones are done and ticked
  const steps = (p, key) => `<div class="ms-ck">${p.ck.map((c, i) => { const d = i < p.done;
    return `<div class="${d ? 'd' : ''}"><i>${d ? '✓' : ''}</i><span>${d ? c.replace(/\[\[(?:w\|)?(.*?)\]\]/g, '$1') : blanks(c, key)}</span></div>`; }).join('')}</div>`;
  const cls = p => p.q ? (p.q === 'm' ? ' q m' : ' q') : '';
  let n = 0;
  M.types.forEach(t => t.finish.concat(t.own).forEach(p => { p.n = ++n; p.id = 'mastery-' + n; }));
  M.exit.forEach((p, i) => { p.n = i + 1; p.id = 'mastery-' + (++n); });
  // the skill page: its numbers start at 1 again; its keys go on after the exit ticket's, so the other problems keep theirs
  const SKILL = M.skill || [];
  { let k = 0; SKILL.forEach(t => t.own.forEach(p => { p.n = ++k; p.id = 'mastery-' + (++n); })); }
  const ALL = [].concat(...M.types.map(t => t.finish.concat(t.own)), M.exit, ...SKILL.map(t => t.own)), byId = id => ALL.find(x => x.id === id);

  // the sum of a problem, for a tool that cannot read its words (player/tk/tk.js partsOf): { t: '2/5 × 3 =', a: '1 1/5', fin: a story's last line }
  // the short answer the Steps write (Show answer has the whole line): only the sign for "1/3 ___ 8/9", only Yes or No for "Is Ali right?"
  A.sign = id => { const p = byId(id), m = p && (/^Write <, > or =\. | says /.test(p.text)) && (/ ___ /.test(p.text) ? / ([<>=]) /.exec(p.atext) : /^(Yes|No)\. /.exec(p.atext)); return p && p.short || (m ? m[1] : ''); };
  // a problem's own picture for the Steps, [before, after] (percents)
  A.fig = id => { const p = byId(id); return p && p.fig || null; };
  A.sum = id => { const p = byId(id); return p && p.sum ? { t: p.sum[0], a: p.sum[1], fin: p.sum[2] } : null; };

  /* ---------------------------------------------------------------- the paper */
  const bar = (t, s, x) => `<div class="ms-bar${x ? ' x' : ''}">${t}<span>${s}</span></div>`;
  const NAME = '<div class="ms-nd"><div>Name: <span style="width:74mm">&nbsp;</span></div><div>Date: <span style="width:34mm">&nbsp;</span></div></div>';
  // art = the question's own picture (a clock, a shape, an empty grid to draw on); key = the picture of the answer. Class wk: tools do not read their words.
  const art = (p, k) => p.art || k && p.key ? `<div class="wk ms-art${p.big ? ' big' : ''}">${k && p.key || p.art}</div>` : '';
  // a long sum on one line ("6,051,542 + 2,161,375 ="): smaller, so its last digits stay in the box (26 Dec audit). The width of
  // each sign is Andika bold's, in em; a box has 73 mm (207 pt) for the words. Sizes in pt: mastery.css. Test: mastery_paper_test.js
  const EM = c => /\d/.test(c) ? .605 : c === ',' ? .325 : c === '.' ? .347 : c === ' ' || c === '\u00a0' ? .269 : c === '_' ? .867 : /[mwMW]/.test(c) ? .9 : /[ilj'’()]/.test(c) ? .4 : .6;
  const fitted = (p, h) => {
    if (PK) return words(p.prompt);
    const size = (M.cls === 'gk' ? [30, 18, 22, 15.5] : M.cls === 'g1' ? [27, 16, 19, 14] : [24, 14, 17, 13])[(h ? 2 : 0) + (p.q ? 1 : 0)];
    // only words that stay together (a sum's signs and numbers have no-break spaces between them); tags are left as they are
    return words(String(p.prompt).replace(/<[^>]*>|[^<> ]{10,}/g, t => {
      const w = t[0] === '<' ? 0 : [...t].reduce((n, c) => n + EM(c), 0) * size;
      return w > 207 ? `<span style="font-size:${Math.floor(207 / w * 96) / 100}em">${t}</span>` : t;
    }));
  };
  const cell = (p, key, h) => `<div class="ms-c${h ? ' h' : ''}" data-q="${p.id}"><span class="ms-n">${p.n}</span><div class="bd"><div class="pr${cls(p)}">${fitted(p, h)}</div>${h ? '' : art(p, key)}` +
    (h ? steps(p, key) : key ? `<div class="ms-key"><b>${p.ans}</b><ol>${p.ck.map(c => `<li>${c.replace(/\[\[(?:w\|)?(.*?)\]\]/g, '$1')}</li>`).join('')}</ol></div>` : '') +
    '</div></div>';
  // a tall or square picture (a grid, a graph) uses the whole height of the box, so its numbers are easy to read
  const tall = s => { const v = !s ? 0 : /viewBox="[\d.-]+ [\d.-]+ ([\d.]+) ([\d.]+)"/.exec(s); return v && v[1] / v[2] < 1.5 ? ' tall' : ''; };
  const work = (p, key) => `<div class="ms-c wk${key || p.pic ? '' : tall(p.art)}"><small>${key ? 'Answer' : 'Work here'}</small>${key ? `${p.key || ''}<div class="ms-key"><b>${p.ans}</b></div>` : p.pic || p.art || ''}</div>`;
  const std = (M.std || '').replace(/ ?\([^)]*\)/g, '');
  function pages(key) {
    const N = total * 2 + 1, out = [];
    const page = (k, body, x) => out.push(`<div class="page msp ${esc(M.cls)}${key ? ' iskey' : ''}">${key ? '<div class="ms-kt">TEACHER ANSWER KEY</div>' : ''}<div class="ms-pn">${k}</div>${key || x ? '<div style="height:8mm;flex:none"></div>' : NAME}` +
      (x ? '' : `<div class="ms-tt">${esc(M.title)}<small>${GN}${std ? ' · ' + esc(std) : ''}</small></div>`) + `${body}<div class="ms-ft">Mastery Practice · ${esc(M.title)} · ${std ? 'Standard ' + esc(std) + ' · ' : ''}page ${k} of ${N}<div class="ms-cr">© 2027 Cultivating the Digital</div></div></div>`);
    M.types.forEach((t, i) => {
      page(2 * i + 1, bar('Mastery Practice', `Type ${i + 1} of ${total}, ${PK ? 'front: look at the chart, then finish it. The teacher reads the words.' : 'front: read the chart, then finish it.'}`) + `<div data-q="mchart-${i + 1}">${t.chart}</div>` + '<div class="ms-sh">Finish it<small>Some steps are done. Do the next step. Check it off ✓</small></div>' +
        `<div class="ms-pg">${t.finish.map(p => cell(p, key, true) + work(p, key)).join('')}</div>`);
      page(2 * i + 2, bar('Mastery Practice', `Type ${i + 1} of ${total}, back: on your own.${PK ? ' The teacher reads the words.' : ''}`) + '<div class="ms-sh">On your own<small>Use the same steps. Show your work.</small></div>' +
        `<div class="ms-pg own">${t.own.map(p => cell(p, key)).join('')}</div>`);
    });
    if (SKILL.length) out.push(skillPage(key));
    // the exit ticket: 2 to a page (one, on the key); only the first copy carries the problem keys
    const slip = b => `<div class="ms-half">${key ? '' : NAME}${bar('Mastery exit ticket', esc(M.title) + '. On your own.', true)}<div class="ms-pg">${M.exit.map(p => { const c = cell(p, key); return b ? c.replace(/ data-q="[^"]*"/, '') : c; }).join('')}</div>` +
      (key ? '' : '<div class="ms-self"><span><i></i>I can do this.</span><span><i></i>I need more practice.</span></div>') + '</div>';
    page(N, slip(false) + (key ? '<div style="flex:1 1 0"></div>' : `<div class="ms-cut">✂ cut here: 2 tickets on 1 page</div>${slip(true)}`), true);
    return out;
  }
  // the skill page: name, title, then each type's problems in rows. A sum to write in columns (kind col) stands in columns.
  const colSum = h => String(h).replace(/^\s*([\d,.]+)\s([+−×])\s([\d,.]+)\s=\s*$/, '<span class="msk-col"><span>$1</span> <span><b>$2</b> $3</span><i> =</i></span>');
  const cut = h => /[^ ]{24,}/.test(h.replace(/<[^>]*>/g, '')) ? h.replace(/\u00a0([+−×÷=])\u00a0/g, '\u00a0$1 ') : h;      // a long sum may go on the next line, after a sign
  function skillCell(p, t, key) {
    let h = t.kind === 'col' ? colSum(p.prompt) : words(cut(p.prompt)); const eq = /=\s*$/.test(h); if (eq) h += key ? ` <span class="ms-ln f">${p.ans}</span>` : ' <span class="ms-ln"></span>';      // the key: the answer on its line
    return `<div class="ms-c msk-c" data-q="${p.id}"><span class="ms-n">${p.n}</span><div class="bd"><div class="pr${cls(p)}">${h}</div>${art(p, key)}${key && !eq ? `<div class="ms-key"><b>${p.ans}</b></div>` : ''}</div></div>`;
  }
  function skillPage(key) {
    return `<div class="page msp msk ${esc(M.cls)}${key ? ' iskey' : ''}">${key ? '<div class="ms-kt">TEACHER ANSWER KEY</div><div style="height:8mm;flex:none"></div>' : NAME}<div class="ms-tt">${esc(M.title)}<small>${GN}${std ? ' · ' + esc(std) : ''}</small></div>` +
      bar('Mastery Practice', 'Skill page: just the problems. ' + (PK ? 'The teacher reads the words.' : 'Show your work.')) +
      SKILL.map(t => { const rows = Math.ceil(t.own.length / t.cols); return `<div class="msk-h">${esc(t.name)}</div><div class="msk-g ${t.kind}" style="grid-template-columns:repeat(${t.cols},1fr);flex:${(rows * t.h).toFixed(1)} 1 0">${t.own.map(p => skillCell(p, t, key)).join('')}</div>`; }).join('') +
      `<div class="ms-ft">Mastery Practice · ${esc(M.title)} · ${std ? 'Standard ' + esc(std) + ' · ' : ''}Skill page<div class="ms-cr">© 2027 Cultivating the Digital</div></div></div>`;
  }
  A.pages = pages;

  /* ---------------------------------------------------------------- the lesson's slides */
  const stage = document.getElementById('stage'), L = window.LESSON;
  if (!stage || !L) return;
  const J = o => esc(JSON.stringify(o));
  const li = a => '<ol>' + a.map(x => `<li>${esc(x)}</li>`).join('') + '</ol>';
  /* the paper has no school name; the small line at its foot is Tim's (24 Dec) */
  const intro = p => p.done || p.first ? 'In this problem we finish the steps.' : 'In this problem we use the steps on our own.';
  function note(p, t) {
    return `<div class="gtools" data-tools="${J(p.tools.slice(0, 1))}"></div><div class="gbest" data-src="best" data-best="${J(p.tools)}"></div>` +
      `<h4>Introduce</h4><p>${esc(intro(p))}</p><h4>Teaching point</h4><p>The same steps work for every problem of this type. The answer is ${esc(p.atext)}${/\.$/.test(p.atext) ? '' : '.'}</p><h4>How to do it</h4>${li(p.how)}` +
      `<h4>Tell students</h4><p>“Use the steps on the chart. Which step is next?”</p><h4>ELL access</h4><p>Students say: “${esc(p.say[0])} | ${esc(p.say[1])}”</p>` +
      `<h4>Tier 2-3 access</h4><p>Do the first step together: ${esc(p.how[0])} Then the student does the next step.</p>` +
      `<h4>Watch for</h4><p>Going back to old habits with no steps. Response: “Point to the step on the chart. Now do it here.”</p>` +
      `<details class="gsupport"><summary>Concrete/visual access</summary><h5>Concrete (hands-on)</h5>${li(p.make)}<h5>Visual</h5>${li(p.see)}<h5>Teacher words</h5><p>“${esc(p.say[0].replace(/ \/ /g, ' '))}”</p></details>`;
  }
  const say = p => `STUDENTS: ${intro(p)}\nSAY: “Use the steps on the chart. Which step is next?”\nDO: ${p.how.map((h, i) => `${i + 1}. ${h}`).join(' ')}`;
  const GP = L.guideProblems = L.guideProblems || {};
  const html = [], add = (h, nt, guide, it) => { html.push(h); (L.notes = L.notes || []).push(nt); (L.guideSlides = L.guideSlides || []).push(guide); (L.guideIntros = L.guideIntros || []).push(it); };
  const head = (t, s, c) => `<div class="bar" style="background:${c}"><span>${t}</span><small>${esc(s)}</small></div>`;
  const NAVY = '#14325C', ans = p => `<div class="answer" hidden>Answer: ${p.ans}</div>`,
    pict = p => p.art || p.key ? `<div class="wk ms-art">${p.art || ''}${p.key ? `<span class="ms-kp">${p.key}</span>` : ''}</div>` : '';      // Show answer changes the picture to the answer's (mastery.css)
  function problem(p, sub, t, exit, skill) {
    const own = t && !skill ? !t.finish.includes(p) : true; if (!own) p.first = true;
    const h = head(exit ? 'Mastery exit ticket' : 'Mastery Practice', sub, exit ? '#444444' : NAVY);
    const g = note(p, t);
    GP[p.id] = { label: exit ? `Mastery exit ${p.n}` : skill ? `Skill page ${p.n}` : `Mastery Practice ${p.n}`, sec: 'You Do', html: g, intro: intro(p) };
    add(own ? `<section data-sec="You Do" data-ms="${exit ? 'exit' : skill ? 'skill' : 'own'}" data-msq="${p.id}">${h}<b class="badge pb">${p.n}</b><div class="prompt${cls(p)}">${words(p.prompt)}</div>${pict(p)}${ans(p)}</section>`
      : `<section data-sec="You Do" data-ms="finish" data-msq="${p.id}">${h}<div class="ms ms-two"><div class="ms-l"><b class="badge pb">${p.n}</b><div class="prompt${cls(p)}">${words(p.prompt)}</div>${steps(p)}</div><div class="wk"><small>Work here</small>${p.pic || p.art || ''}</div></div>${ans(p)}</section>`,
      say(p), g, intro(p));
  }
  M.types.forEach((t, i) => {
    const k = `Type ${i + 1} of ${total}: ${t.name}`, h3 = [...t.chart.matchAll(/<h4><i>\d<\/i>(.*?)<\/h4>/g)].map(m => m[1]);
    const cg = `<h4>Introduce</h4><p>We read the chart first.</p><h4>Teaching point</h4><p>${esc(t.name)}: the same steps work for every problem of this type.</p><h4>How to do it</h4>${li(h3.map(x => x + ': read the words, then point to the colors in the picture.'))}<h4>Tell students</h4><p>“Point to step 1, step 2, step 3. The colors show how.”</p>`;
    GP['mchart-' + (i + 1)] = { label: 'Anchor chart ' + (i + 1), sec: 'You Do', html: cg, intro: 'We read the chart first.' };
    add(`<section data-sec="You Do" data-ms="chart" data-msc="mchart-${i + 1}">${head('Mastery Practice', k, NAVY)}<div class="ms ms-cw">${t.chart}</div></section>`,
      `STUDENTS: We read the chart first.\nSAY: “Point to step 1, step 2, step 3. The colors show how.”\nDO: ${h3.map((x, j) => `${j + 1}. ${x}.`).join(' ')}`,
      cg,
      'We read the chart first.');
    t.finish.forEach(p => problem(p, k + ' · Finish it', t));
    t.own.forEach(p => problem(p, k + ' · On your own', t));
  });
  SKILL.forEach(t => t.own.forEach(p => problem(p, 'Skill page: ' + t.name, t, false, true)));
  M.exit.forEach(p => problem(p, 'On your own', null, true));
  stage.insertAdjacentHTML('beforeend', html.join(''));
  // lessons/<slug>/#mastery opens the lesson on its Mastery part (player.js reads the slide from the address)
  const MSHEET = /^#mastery\b.*sheet/.test(location.hash);
  if (/^#mastery\b/.test(location.hash)) history.replaceState(history.state, '', (/sheet/.test(location.hash) ? '#sheet&' : '#') + 'slide=' + ([...document.querySelectorAll('#stage section')].findIndex(x => x.dataset.ms) + 1));
  // lessons/<slug>/#mastery&sheet (lessons/mastery/ sends teachers here): the paper view, at the first Mastery page
  if (MSHEET) { const t0 = Date.now(), iv = setInterval(() => { const P = window.AwsajPlayer, m = P && P.sheetMap && P.nav && P.sheetMap.find(x => x.q === 'mchart-1');
    if (m) { clearInterval(iv); setTimeout(() => P.nav.sheet(m), 400); } else if (Date.now() - t0 > 40000) clearInterval(iv); }, 200); }
  // the chart fills its slide: as big as its width and height allow, set when the slide first shows
  if (window.ResizeObserver) {
    const ro = new ResizeObserver(es => es.forEach(({ target: w }) => { const c = w.firstElementChild; if (!w.clientHeight) return;
      c.style.zoom = 1; const z = Math.min((w.clientWidth - 90) / c.offsetWidth, w.clientHeight / c.offsetHeight); c.style.zoom = z.toFixed(3); }));
    stage.querySelectorAll('.ms-cw').forEach(w => ro.observe(w));
  }
  L.masteryHtml = '../mastery/?l=' + encodeURIComponent(M.slug);
})();
