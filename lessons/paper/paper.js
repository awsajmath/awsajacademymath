/* Paper player (Tim, 4 Dec): any paper a teacher goes over on the board (unit, rung and strand assessments, short
   pre-assessments, weekly quizzes, warm-ups, homework, review lesson sheets) opens in the lesson player, one question
   per slide, with the same options as lesson problems. This file is only an adapter: it reads the paper's items
   (handoff/assessment-player/PAPER_ITEM_FORMAT.md), writes the slides and window.LESSON in the lesson format, then
   loads the lesson player (player.js, nav.js; A+ is the default layout as in every lesson).
     lessons/paper/?pdf=lessons/tests/g5-algebra/standard-pre.pdf        the paper (items.json in the same folder)
     lessons/paper/?pdf=lessons/tests/g5-algebra/standard-pre-key.pdf    its key (the key view)
     lessons/paper/?src=<file.json>&form=standard/pre[&view=key]
   Student view: no answer is ever written into the page or window.LESSON (only fields the format marks for all are
   copied). Key view: the Answer button shows the answer one step at a time (Show answer), then hides it.
   Read-aloud: a play button only with a recorded reading (item.audio) or a natural (neural) browser voice; otherwise
   no speaker icon (DESIGN_RULES 6). Nothing is stored or sent, apart from what the lesson player itself keeps. */
(function () {
  'use strict';
  const HERE = (document.currentScript && document.currentScript.src) || location.href;
  const DIR = HERE.slice(0, HERE.lastIndexOf('/') + 1);              // .../lessons/paper/
  const ROOT = new URL('../../', DIR).href;                           // the site root
  const PLAYER = new URL('../player/', DIR).href;
  const Q = new URLSearchParams(location.search);
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const site = p => (!p ? '' : /^https?:/.test(p) ? p : ROOT + String(p).replace(/^\/+/, ''));
  const rel = p => String(p || '').replace(/^\/+/, '').replace(/^lessons\/tests\//, '');
  // shown text: "assessment", never "test" (Tim, 30 Nov); the data's form names say "Pre-test"
  const words = t => String(t || '').replace(/\bPre-tests?\b/g, 'Pre-assessment').replace(/\bPost-tests?\b/g, 'Post-assessment')
    .replace(/\btests\b/g, 'assessments').replace(/\btest\b/g, 'assessment').replace(/\bTests\b/g, 'Assessments').replace(/\bTest\b/g, 'Assessment');
  const GNAME = { PK: 'PK4', K: 'Kindergarten' };
  const gname = g => { g = String(g || '').toUpperCase(); return GNAME[g] || (/^G\d$/.test(g) ? 'Grade ' + g.slice(1) : g); };
  const KEY = /-key\.pdf$/i;

  /* ---------------------------------------------------------------- 1. read the paper */
  function fail(msg) {
    document.title = 'Paper player';
    document.body.innerHTML = `<main class="pp-fail"><h1>This paper could not be opened</h1><p>${esc(msg)}</p><p><a href="${esc(ROOT)}">Back to the website</a></p></main>`;
  }
  async function getJSON(u) { const r = await fetch(u, { cache: 'no-cache' }); if (!r.ok) throw new Error('not found: ' + u.replace(ROOT, '')); return r.json(); }

  // every form in a file: [{id, name, version, paper, key, items:[{...item, section}]}]
  function forms(d) {
    const out = [];
    if (d.format === 'awsaj-paper/1' || (d.paper && typeof d.paper === 'object' && !d.forms && (d.items || d.sections))) {
      const p = d.paper || {}, items = [];
      (d.sections || [{ items: d.items || [] }]).forEach(s => (s.items || []).forEach(it => items.push(Object.assign({}, it, { _sec: s.title || '', _col: s.color || '' }))));
      out.push({ id: '', name: p.title || '', paper: p.pdf || '', key: p.key_pdf || '', items, generic: p });
      return out;
    }
    if (d.versions) Object.keys(d.versions).forEach(v => { const V = d.versions[v] || {};
      Object.keys(V.forms || {}).forEach(f => { const F = V.forms[f];
        out.push({ id: v + '/' + f, name: F.name, version: V.name, paper: F.paper, key: F.key, minutes: F.minutes, items: (F.items || []).map(x => Object.assign({}, x)) }); }); });
    if (d.forms && !d.versions) Object.keys(d.forms).forEach(f => { const F = d.forms[f] || {}, items = [], secs = F.sections || [{ items: F.items || [] }];
      secs.forEach(s => (s.items || []).forEach(it => items.push(Object.assign({}, it, { _sec: secs.length > 1 ? s.title || '' : '' }))));
      const paper = F.paper || (d.paper && typeof d.paper === 'object' ? d.paper[f] : '') || '';
      out.push({ id: f, name: F.name || 'Form ' + f, paper, key: F.key || (paper ? paper.replace(/\.pdf$/i, '-key.pdf') : ''), items }); });
    return out;
  }
  // a paper's kind and names, for the title slide and the default teacher wording
  function about(d, F, isKey) {
    const g = F.generic;
    if (g) return { kind: g.kind || 'paper', title: words(g.title || 'Paper'), sub: words(g.subtitle || ''), grade: g.grade || '', minutes: g.minutes, teacher: g.teacher || {} };
    const form = words(F.name || ''), kind = /weekly/i.test(d.about || '') || d.kind === 'quiz' ? 'weekly-quiz' : 'assessment';
    if (d.forms && !d.versions) return { kind, title: words(d.strand || d.name || '') + ' strand assessment', sub: form, grade: '', teacher: {} };
    const title = words((d.name || d.unit || 'Assessment') + (form ? ': ' + form : ''));
    const sub = [d.kind === 'rung' ? 'Intervention rung' : d.unit, words(F.version || ''), F.minutes ? F.minutes + ' minutes' : ''].filter(Boolean).join(' · ');
    return { kind, title, sub, grade: d.grade || '', minutes: F.minutes, teacher: {} };
  }

  /* ---------------------------------------------------------------- 1b. the paper's own question, laid out for the slide
     The cut-outs are portrait cards, small on a 16:9 slide. When the paper has its HTML twin (standard-pre.html, A.html,
     rung-pre.html), each question is rebuilt from it in the paper's order: its drawings (.vis, drawn as big as the room
     allows), its answer lines (.ans, with the joined digit box) and its choices to circle. The paper's answers (data-an)
     only give the number of digit spaces in the student view; the key view writes them in red, shown on the last step.
     No twin, or a different number of questions: the cut-out picture. */
  async function paperCells(F, n, isKey) {
    const h = String(F.paper || '').replace(/\.pdf$/i, '.html');
    if (!/\.html$/.test(h)) return null;
    let txt; try { const r = await fetch(site(/^lessons\//.test(h) ? h : 'lessons/tests/' + h), { cache: 'no-cache' }); if (!r.ok) return null; txt = await r.text(); } catch (e) { return null; }
    const doc = new DOMParser().parseFromString(txt, 'text/html');
    const cells = [...doc.querySelectorAll('.cell[data-q]')];
    if (cells.length !== n) return null;
    const numOf = c => { const x = c.querySelector('.qh .num, .num'); return x ? x.textContent.trim() : ''; };
    return cells.map(c => {
      const parts = [];
      c.querySelectorAll('.vis, .ans, .choices').forEach(el => {
        if (el.parentElement.closest('.vis, .ans, .choices')) return;
        if (el.matches('.vis')) [...el.querySelectorAll('svg')].filter(sv => !sv.parentElement.closest('svg')).forEach(sv => {
          const vb = (sv.getAttribute('viewBox') || '').split(/[\s,]+/).map(Number);
          sv.removeAttribute('style'); sv.querySelectorAll('[data-an]').forEach(x => x.removeAttribute('data-an'));
          if (vb.length === 4 && vb[2] > 0) { sv.setAttribute('width', vb[2]); sv.setAttribute('height', vb[3]); }
          else { const w = +sv.getAttribute('width'), hh = +sv.getAttribute('height'); if (!(w > 0 && hh > 0)) return; sv.setAttribute('viewBox', `0 0 ${w} ${hh}`); }
          parts.push({ t: 'fig', h: sv.outerHTML });
        });
        else if (el.matches('.ans')) {
          const cl = el.cloneNode(true);
          cl.querySelectorAll('.box').forEach(b => {
            const an = (b.getAttribute('data-an') || '').trim(), dg = isDigits(an) ? an.replace(/,/g, '').length : 0;
            const t = doc.createElement('span'); t.innerHTML = dg ? digitBox(dg, isKey ? an : null, true) : wideBox(isKey ? an : null);
            b.replaceWith(...t.childNodes);
          });
          cl.querySelectorAll('svg').forEach(x => x.remove());
          cl.querySelectorAll('*').forEach(x => { x.removeAttribute('style'); x.removeAttribute('data-an'); });
          parts.push({ t: 'ans', h: cl.innerHTML });
        } else parts.push({ t: 'chs', list: [...el.querySelectorAll('.ch')].map(x => x.textContent.trim()) });
      });
      return { num: numOf(c), parts };
    });
  }

  /* ---------------------------------------------------------------- 2. one item -> the fields a view may show */
  // student view: ONLY the fields the format marks "all" (never answer, paper_answer, answer_full, steps, mistakes,
  // accept, picture_alt); key view adds them
  function pickItem(it, isKey) {
    const ra = it.read_aloud || it.help || '';
    const o = { id: it.id, n: it.n, prompt: plain(it.prompt), image: it.image || '', svg: it.svg || '', kind: it.kind || '',
      choices: Array.isArray(it.choices) ? it.choices.slice() : [], boxes: it.boxes || 0, answer_line: it.answer_line || '',
      read_aloud: ra, audio: it.audio || '', ccss: it.ccss || [], source_lesson: it.source_lesson || null,
      teacher: it.teacher || {}, supports: it.supports || {}, nowrite: it.nowrite || null, sec: it._sec || '', col: it._col || '' };
    if (typeof o.source_lesson === 'string') o.source_lesson = { title: o.source_lesson.replace(/-/g, ' '), url: '/lessons/' + o.source_lesson + '/' };
    // a drawing's key-only parts (class "pp-add": the ten that is added on a step) are left out of the student view
    if (!isKey && o.svg) o.svg = o.svg.replace(/<[a-z]+\b[^>]*\bclass="[^"]*\bpp-add\b[^"]*"[^>]*?(\/>|>[^<]*<\/[a-z]+>)/gi, '');
    if (isKey) Object.assign(o, { answer: it.answer, paper_answer: it.paper_answer, answer_full: it.answer_full, steps: it.steps, mistakes: it.mistakes,
      picture_alt: it.picture_alt || (typeof it.picture === 'string' ? it.picture : '') });
    return o;
  }
  // a choice may be words, marked-up words or a drawing (the warm-up builder writes <span> and <svg> choices)
  const plain = x => String(x == null ? '' : x).replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').trim();
  const isSvg = x => /^\s*<svg[\s>]/i.test(String(x || ''));
  const chFace = x => (isSvg(x) ? `<span class="pp-chsvg">${x}</span>` : esc(plain(x)));
  // the right choice: an index (warm-up builder) or the choice's words
  const rightIx = o => typeof o.answer === 'number' ? o.answer : o.choices.findIndex(c => plain(c).toLowerCase() === String(o.answer).toLowerCase());
  // the key's steps: the builder's own steps, else the parts of answer_full (no invented working), then the answer
  function stepsOf(o) {
    const ans = String(o.paper_answer != null && o.paper_answer !== '' ? o.paper_answer : o.answer == null ? '' : o.answer).trim();
    if (Array.isArray(o.steps) && o.steps.length) return o.steps.slice();
    const out = [];
    if (o.choices.length) {
      const i = rightIx(o), M = o.mistakes || {}, circle = o.kind === 'circle';
      if (typeof M === 'string') out.push({ do: 'Watch for', change: M });
      else o.choices.forEach((c, j) => { const w = plain(c); if (j !== i && M[w]) out.push({ do: (circle ? w : String.fromCharCode(65 + j) + ', ' + w) + ' is a mistake', change: M[w] }); });
      const face = i >= 0 && !isSvg(o.choices[i]) ? plain(o.choices[i]) : String(o.paper_answer || o.answer);
      out.push(i >= 0 ? `Answer: ${circle ? face : String.fromCharCode(65 + i) + ', ' + face}` : `Answer: ${o.answer}`);
      return out;
    }
    let parts = String(o.answer_full || '').split(/\s+·\s+/).map(s => s.trim()).filter(Boolean);
    if (parts.length === 1) {
      let m = parts[0].match(/^(.+?)\s*\((.+)\)$/);
      if (m) parts = [m[2].charAt(0).toUpperCase() + m[2].slice(1), m[1]];
      else if (ans && parts[0].indexOf(ans + '. ') === 0 && parts[0].length > ans.length + 2) parts = [parts[0].slice(ans.length + 2), ans];
    }
    out.push(...parts);
    const last = out[out.length - 1] || '';
    if (ans && !/answer/i.test(last) && last !== ans) out.push(ans);
    if (out.length) out[out.length - 1] = /answer/i.test(out[out.length - 1]) ? out[out.length - 1] : 'Answer: ' + out[out.length - 1];
    return out;
  }

  /* ---------------------------------------------------------------- 3. drawing */
  // the joined answer box (DESIGN_RULES 1, Option 2): one box, dashed dividers, one space per digit; keys in red
  function digitBox(n, digits, hide) {
    const d = digits == null ? [] : String(digits).replace(/,/g, '').split('');
    n = Math.max(n || d.length || 1, d.length);
    let h = '<span class="pp-box">';
    for (let i = 0; i < n; i++) { const c = d[d.length - n + i] || ''; h += `<i>${hide && c ? `<span class="pp-kd">${esc(c)}</span>` : esc(c)}</i>`; }
    return h + '</span>';
  }
  // a box for a word or expression answer (no digit spaces)
  const wideBox = t => `<span class="pp-box pp-wbox"><i>${t ? `<span class="pp-kd">${esc(t)}</span>` : ''}</i></span>`;
  const isDigits = s => /^\d[\d,]*$/.test(String(s || '').trim());
  // a question card drawn from the item (items with no cut-out): number, words, the focus picture, the answer room.
  // Key view only (o.answer is there): the right choice and the box digits are written in, shown at the last step.
  function card(o) {
    const key = o.answer != null, ri = key ? rightIx(o) : -2;
    const right = (c, j) => key && (j === ri || (j == null && plain(c).toLowerCase() === String(o.answer).toLowerCase())) ? ' class="pp-right"' : '';
    const kd = key && isDigits(o.paper_answer || o.answer) ? String(o.paper_answer || o.answer) : null;
    let ans = '', cls = '';
    if (o.parts) {                                      // the paper's own question: drawings, answer lines, choices, in order
      const body = o.parts.map(pt => pt.t === 'fig' ? `<div class="pp-fig vis">${pt.h}</div>` : pt.t === 'ans' ? `<div class="pp-aline">${pt.h}</div>`
        : `<div class="pp-circle pp-chs">${pt.list.map(c => `<span${right(c)}>${esc(c)}</span>`).join('')}</div>`).join('');
      const figs = o.parts.filter(pt => pt.t === 'fig').length;
      return `<div class="pp-card pp-wide pp-f${Math.min(figs, 3)}${o.parts.some(pt => pt.t !== 'fig') ? '' : ' pp-noans'}"><div class="pp-ch"><span class="pp-n">${esc(o.n)}</span><span class="pp-pr">${esc(o.prompt)}</span></div>` +
        body + (!o.parts.some(pt => pt.t !== 'fig') && kd ? `<div class="pp-aline pp-konly">${digitBox(0, kd, true)}</div>` : '') + '</div>';
    }
    if (o.kind === 'circle') { ans = `<div class="pp-circle">${o.choices.map((c, j) => `<span${right(c, j)}>${chFace(c)}</span>`).join('')}</div>`; cls = ' pp-hascircle'; }
    else if (o.choices.length) { ans = `<ol class="pp-choices">${o.choices.map((c, j) => `<li${right(c, j)}><b>${String.fromCharCode(65 + j)}</b>${chFace(c)}</li>`).join('')}</ol>`; cls = ' pp-haschoices'; }
    else if (o.answer_line) ans = `<div class="pp-aline">${esc(o.answer_line).replace(/_{3,}/, digitBox(o.boxes, kd, true))}</div>`;
    else ans = `<div class="pp-aline">${digitBox(o.boxes, kd, true)}</div>`;
    return `<div class="pp-card${cls}"><div class="pp-ch"><span class="pp-n">${esc(o.n)}</span><span class="pp-pr">${esc(o.prompt)}</span></div>` +
      (o.svg ? `<div class="pp-fig vis">${o.svg}</div>` : '') + ans + '</div>';
  }
  /* key view (DESIGN_RULES 4b): Show steps teaches one step at a time, in one fixed numbered column whose room is kept
     from the start (nothing moves); each step says what we do in a few words, with the number change beside it, and
     acts on the picture in the step's color (data: step.light = selectors in the drawing). Earlier steps are dimmed, the
     current one is marked. Next step, Back a step, Start over, "Step 2 of 4". The answer fills the box on the last step.
     Show answer (the player's Answer button) is separate: only the final answer. */
  const SCOL = ['#1F5FA8', '#C0392B', '#2E7D32', '#8E3B8E', '#B8600B', '#0F7C7A'];
  const stepObj = (x, i) => {
    const o = typeof x === 'object' && x ? x : { do: String(x) };
    let what = String(o.do || o.text || ''), chg = String(o.change || '');
    if (!chg) { const m = what.match(/^Answer:\s*(.+)$/); if (m) { what = 'The answer'; chg = m[1]; } }
    return { what, chg, say: o.say || '', light: list(o.light), color: o.color || SCOL[i % SCOL.length] };
  };
  function keyBlock(o) {
    const st = stepsOf(o).map(stepObj);
    if (!st.length) return '';
    const raw = String(o.paper_answer != null && o.paper_answer !== '' ? o.paper_answer : o.answer || '');
    const fin = isDigits(raw) ? digitBox(0, raw) : `<b>${esc(raw)}</b>`;
    return `<div class="pp-kp" data-n="${st.length}" data-k="0" data-steps="${esc(JSON.stringify(st))}"><div class="pp-kh"><b>Show steps</b><span class="pp-of">Step 0 of ${st.length}</span></div>` +
      `<ol class="pp-steps">${st.map((x, i) => `<li class="pp-step" style="--sc:${x.color}"><span class="pp-sn">${i + 1}</span><span class="pp-sw">${esc(x.what)}</span>${x.chg ? `<span class="pp-sc">${esc(x.chg)}</span>` : ''}</li>`).join('')}</ol>` +
      `<div class="pp-kb"><button type="button" data-step="back">Back a step</button><button type="button" data-step="next" class="pp-go">Next step</button><button type="button" data-step="start">Start over</button></div>` +
      `<div class="answer pp-ans" hidden><span>Answer</span> ${fin}</div></div>`;
  }
  // the student line of a read-aloud ("Say: \"...\" Point to the picture." -> the quoted words)
  const sayLine = o => { const m = String(o.read_aloud).match(/"([^"]+)"/); return m ? m[1] : o.prompt; };

  /* ---------------------------------------------------------------- 4. teacher wording (the lesson guide's format) */
  const KIND = {
    assessment: { name: 'assessment', col: '#1E8C80',
      launch: ['Say: "I will read every question. You can point, say or write. Try your best. It is OK not to know yet."'],
      routine: ['Read each question aloud. Point to the picture. Wait.', 'One question at a time. No teaching during the assessment.'],
      access: 'Point, say or write: every answer counts. The adult may write what the student says or shows.',
      going_over: 'Go over the answers after the assessment, never during it. Show answer shows one step at a time.',
      next: ['Mark each question, then enter the paper in the Google Form ("Teacher entered paper copy").', 'A question most of the class missed: reteach its lesson (If stuck, in that question\'s wording).'],
      stuck: 'Say: "Try your best. You can point." Do not teach now; note it.' },
    'weekly-quiz': { name: 'weekly quiz', col: '#1E8C80' },
    preskills: { name: 'short pre-assessment', col: '#1E8C80' },
    'pre-assessment': { name: 'short pre-assessment', col: '#1E8C80' },
    'warm-up': { name: 'warm-up', col: '#D9731A',
      launch: ['Say: "Warm-up time. Quick facts first, then the bigger problems."'],
      routine: ['Students work on the paper. Walk round; note who is stuck.', 'Then go over each problem on the board.'],
      access: 'Point, say or write. A student who cannot write yet points or says; the adult writes it.',
      going_over: 'Go over each problem with Show answer, one step at a time. Students check their own box.',
      next: ['A problem most students missed: reteach it with its lesson (If stuck) before today\'s lesson.'],
      stuck: 'Say or show the first step. Reteach with its lesson if it is still hard.' },
    homework: { name: 'homework', col: '#6A4C93' },
    review: { name: 'review lesson sheet', col: '#2E7D32' }
  };
  ['weekly-quiz', 'preskills', 'pre-assessment'].forEach(k => { KIND[k] = Object.assign({}, KIND.assessment, KIND[k]); });
  ['homework', 'review'].forEach(k => { KIND[k] = Object.assign({}, KIND['warm-up'], KIND[k]); });
  const kindOf = k => KIND[k] || KIND.assessment;
  const list = a => (Array.isArray(a) ? a : a ? [a] : []);
  const ul = a => list(a).length ? '<ul>' + list(a).map(x => `<li>${esc(x)}</li>`).join('') + '</ul>' : '';
  function lessonLink(o) {
    const s = o.source_lesson; if (!s || !s.url) return '';
    return `<a href="${esc(site(s.url))}" target="_blank" rel="noopener">${esc(s.title || 'the lesson')}</a>${s.problem ? ' (' + esc(s.problem) + ')' : ''}`;
  }
  function guideFor(o, K, isKey, label) {
    const T = o.teacher || {}, S = o.supports || {};
    let h = `<div class="gq"><div class="gqh">${esc(label)}</div>`;
    h += `<h4>Introduce</h4><p>${esc(T.introduce || 'In this question: ' + o.prompt)}</p>`;
    h += `<h4>Teacher words</h4><p${isKey ? ` class="pp-gsay" data-id="${esc(o.id)}"` : ''}>${esc(T.say || o.read_aloud || 'Say: "' + o.prompt + '"')}</p>`;
    h += `<h4>ELL access</h4><p>${esc(T.ell || 'Point to the picture as you read. Students may point, say or write the answer.')}</p>`;
    h += `<h4>Tier 2-3 access</h4><p>${esc(T.tier2 || 'Read it again, slowly. Cover the other questions on the paper so only this one shows.')}</p>`;
    const ll = lessonLink(o);
    h += `<h4>If stuck</h4><p>${esc(T.if_stuck || K.stuck)}${ll ? ' Reteach: ' + ll + '.' : ''}</p>`;
    if (isKey) {
      if (o.picture_alt) h += `<h4>The picture</h4><p>${esc(o.picture_alt)}</p>`;
      h += `<h4>Going over it</h4><ol>${stepsOf(o).map(stepObj).map(x => `<li>${esc(x.what)}${x.chg ? ': ' + esc(x.chg) : ''}</li>`).join('')}</ol>`;
    }
    // Concrete/visual access: the picture way from the start, and the hands-on way (the lesson's support card)
    const vis = list(S.visual).length ? list(S.visual) : ['Point to each part of the picture as you read the question.', 'Students point to the picture to show their thinking.'];
    const con = list(S.concrete).length ? list(S.concrete) : ['Build the numbers in the question with counters or base-ten blocks, then answer.'];
    const tools = Array.isArray(S.tools) && S.tools.length ? `<div class="gtools" data-tools="${esc(JSON.stringify(S.tools))}"></div>` : '';
    h += `<details class="gsupport"><summary>Concrete/visual access</summary>${tools}<h5>Visual</h5><ol>${vis.map(x => `<li>${esc(x)}</li>`).join('')}</ol>` +
      `<h5>Concrete (hands-on)</h5><ol>${con.map(x => `<li>${esc(x)}</li>`).join('')}</ol>${ll ? `<h5>The lesson</h5><p>${ll}: its picture and hands-on ways.</p>` : ''}</details>`;
    // No writing access: point or say, always adult-checked (no key on the board, so nothing gives an answer away)
    const nw = o.nowrite || {}, mode = nw.mode === 'say' || (!nw.mode && o.answer_line && !o.choices.length) ? 'say' : 'point';
    const np = { mode, prompt: nw.prompt || (mode === 'say' ? 'Say your answer.' : o.choices.length ? 'Point to your answer.' : 'Point to the picture, or say your answer.'),
      correct_when: isKey ? 'The student points to, says or writes: ' + String(o.paper_answer || o.answer || '') : 'The student points to or says an answer. Write down what they show; mark it with the key later.' };
    if (mode === 'say' && o.answer_line) np.frame = o.answer_line;
    h += `<div class="gnopencil" data-np="${esc(JSON.stringify(np))}"></div>`;
    return h + '</div>';
  }

  /* ---------------------------------------------------------------- 5. build the lesson */
  function build(d, F, isKey, srcPath, cells) {
    const A = about(d, F, isKey), K = kindOf(A.kind), col = K.col;
    const T = Object.assign({}, K, A.teacher || {});
    const items = F.items.map(it => pickItem(it, isKey));
    const multi = new Set(items.map(o => o.sec)).size > 1;
    const label = o => (multi && o.sec ? o.sec + ' · ' : '') + 'Question ' + o.n;
    const stage = [], notes = [], GS = [], GI = [], GP = {};
    const grade = A.grade || (d.grades && d.grades.length === 1 ? d.grades[0] : '');
    // title slide
    stage.push(`<section data-sec="Title"><div class="titlebox long" style="background:${col}">${esc(A.title)}</div>` +
      `<div class="ican">${esc(items.length + ' questions' + (A.minutes ? ' · about ' + A.minutes + ' minutes' : ''))}</div>` +
      `<div class="pp-view ${isKey ? 'pp-vkey' : ''}">${isKey ? 'Key: for the teacher' : 'Student view: no answers'}</div>` +
      `<div class="meta">${esc([gname(grade), A.sub].filter(Boolean).join(' · '))}</div></section>`);
    const launch = `<h4>Introduce</h4><p>${esc('This ' + K.name + ' has ' + items.length + ' questions.')}</p><h4>Teacher words</h4>${ul(T.launch)}<h4>The routine</h4>${ul(T.routine)}` +
      `<h4>No writing access</h4><p>${esc(T.access)}</p>` + (isKey ? `<h4>Going over the answers</h4><p>${esc(T.going_over)}</p><h4>What to do next</h4>${ul(T.next)}` : '');
    notes.push(list(T.launch).concat(list(T.routine)).map(esc).join('<br>'));
    GS.push(''); GI.push('');
    items.forEach((o, i) => {
      // the paper's own number (a strand paper numbers on across its grade sections)
      const pc = cells && cells[i];
      if (pc) { if (pc.num) o.n = pc.num; if (pc.parts.length) o.parts = pc.parts; }
      const k = 'q-' + (i + 1), lab = label(o), c = o.col || col;
      const vis = o.parts || !o.image ? card(o) : o.image ? `<div class="pp-pic vis"><img src="${esc(site(o.image))}" alt="${esc('Question ' + o.n + ': ' + o.prompt)}"></div>` : card(o);
      const say = `<button type="button" class="pp-say" hidden title="Read the question aloud" aria-label="Read the question aloud" data-say="${esc(sayLine(o))}"${o.audio ? ` data-audio="${esc(site(o.audio))}"` : ''}></button>`;
      stage.push(`<section data-sec="Question" data-q="${k}" data-id="${esc(o.id)}" class="pp-q${isKey ? ' pp-haskey' : ''}"><div class="bar" style="background:${c}"><span>${esc(lab)}</span><small>${esc(A.title)} · ${i + 1} of ${items.length}</small></div>` +
        say + `<div class="pp-body">${vis}${isKey ? keyBlock(o) : ''}</div></section>`);
      const g = guideFor(o, T, isKey, lab);
      GS.push(g); GI.push(''); GP[k] = { label: lab, sec: 'Question', html: g, intro: o.prompt };
      notes.push(esc(o.read_aloud || o.prompt));
    });
    const L = {
      id: 'paper:' + srcPath + ':' + (F.id || '') + (isKey ? ':key' : ''), grade, gradeName: gname(grade), title: A.title + (isKey ? ' (key)' : ''),
      wrm: A.sub, ccss: '', enrichment: false, tools: ['counters', 'numberline', 'hundred'], notes,
      guide: { Title: launch }, guideSlides: GS, guideIntros: GI, guideProblems: GP,
      guideSrc: (isKey ? 'Key' : 'Student view') + ' · ' + esc(A.title),
      parts: [['Question', 'Questions', 'q']], onePerSlide: ['q'], paper: { kind: A.kind, key: isKey },
      studentIntro: ''
    };
    const sh = site(isKey ? F.key || F.paper : F.paper); if (sh) L.sheet = sh;
    // the page, written the way a lesson page is: the slides, window.LESSON, then the player's scripts in order (tools.js
    // adds its own scripts with document.write, so they must be parsed, not inserted)
    const P = f => esc(PLAYER + f);
    return '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
      `<title>${esc(L.title)}</title>` + ['player.css', 'tools.css', 'tools3d.css', 'toolscol.css', 'nav.css'].map(f => `<link rel="stylesheet" href="${P(f)}">`).join('') +
      `<link rel="stylesheet" href="${esc(DIR + 'paper.css')}"></head><body class="paperplayer ${isKey ? 'pp-keyview' : 'pp-studentview'}">` +
      `<div id="wrap"><div id="stage">${stage.join('')}<div id="paper"></div><div id="manip"></div><canvas id="ink" width="1600" height="900"></canvas></div></div>` +
      `<script>window.LESSON = ${JSON.stringify(L).replace(/</g, '\\u003c')};<\/script>` +
      ['vendor/pdf.min.js', 'tools.js', 'tools3d.js', 'toolscol.js', 'player.js', 'nav.js'].map(f => `<script src="${P(f)}"><\/script>`).join('') +
      `<script src="${esc(DIR + 'paper.js')}" data-after="1"><\/script></body></html>`;
  }

  /* ---------------------------------------------------------------- 7. key view: Show steps and Show answer */
  function keyView() {
    const sec = el => el.closest('section');
    const done = S => { const kp = S.querySelector('.pp-kp'), a = S.querySelector('.pp-ans');
      S.classList.toggle('pp-done', !!kp && (+kp.dataset.k === +kp.dataset.n || (a && !a.hidden))); };
    function go(S, k) {
      const kp = S.querySelector('.pp-kp'); if (!kp) return;
      const st = JSON.parse(kp.dataset.steps || '[]'), n = st.length; k = Math.max(0, Math.min(n, k)); kp.dataset.k = k;
      kp.querySelectorAll('.pp-step').forEach((li, i) => { li.classList.toggle('pp-seen', i < k - 1); li.classList.toggle('pp-now', i === k - 1); li.classList.toggle('pp-on', i < k); });
      kp.querySelector('.pp-of').textContent = `Step ${k} of ${n}`;
      kp.querySelector('[data-step="next"]').disabled = k >= n; kp.querySelector('[data-step="back"]').disabled = k <= 0;
      // the picture: each step's parts light up in the step's color; earlier steps' parts stay, softer
      S.querySelectorAll('.pp-lit').forEach(x => { x.classList.remove('pp-lit', 'pp-lit-old'); x.style.removeProperty('--lc'); });
      st.slice(0, k).forEach((x, i) => (x.light || []).forEach(q => { try { S.querySelectorAll('.pp-fig ' + q).forEach(el => { el.classList.add('pp-lit'); el.classList.toggle('pp-lit-old', i < k - 1); el.style.setProperty('--lc', x.color); }); } catch (e) { } }));
      // the Guide's Say line follows the step
      const cur = st[k - 1], id = S.dataset.id;
      document.querySelectorAll('.pp-gsay').forEach(p => { if (p.dataset.id !== id) return; if (!p.dataset.orig) p.dataset.orig = p.textContent;
        p.textContent = cur ? (cur.say || `Say: "${cur.what}${cur.chg ? ': ' + cur.chg : ''}."`) : p.dataset.orig; });
      done(S);
    }
    document.addEventListener('click', e => {
      const b = e.target.closest && e.target.closest('.pp-kb [data-step]'); if (!b) return;
      e.stopPropagation(); const S = sec(b), kp = S.querySelector('.pp-kp'), k = +kp.dataset.k;
      go(S, b.dataset.step === 'next' ? k + 1 : b.dataset.step === 'back' ? k - 1 : 0);
    }, true);
    document.querySelectorAll('#stage .pp-kp').forEach(kp => go(sec(kp), 0));
    // Show answer (the player's Answer button): only the final answer; the slide changing hides it again
    const mo = new MutationObserver(ms => ms.forEach(m => done(sec(m.target))));
    document.querySelectorAll('#stage .pp-ans').forEach(a => mo.observe(a, { attributes: true, attributeFilter: ['hidden'] }));
    window.AwsajPaper.step = (k, S) => go(S || document.querySelector('#stage section.on'), k);
  }

  /* ---------------------------------------------------------------- 8. read-aloud: a quality voice, or no speaker icon */
  let voice = null;
  const GOOD = /\b(natural|neural|premium|enhanced)\b/i;
  function findVoice() {
    const S = window.speechSynthesis; if (!S || !S.getVoices) return null;
    return S.getVoices().find(v => /^en(-|_|$)/i.test(v.lang) && GOOD.test(v.name)) || null;
  }
  function readAloud() {
    const show = () => document.querySelectorAll('.pp-say').forEach(b => { b.hidden = !(b.dataset.audio || voice); });
    voice = findVoice(); show();
    if (window.speechSynthesis && 'onvoiceschanged' in window.speechSynthesis) window.speechSynthesis.addEventListener('voiceschanged', () => { voice = findVoice(); show(); });
    document.addEventListener('click', e => {
      const b = e.target.closest && e.target.closest('.pp-say'); if (!b) return;
      e.stopPropagation();
      if (b.dataset.audio) { new Audio(b.dataset.audio).play().catch(() => { }); return; }
      if (!voice) return;
      const S = window.speechSynthesis; S.cancel();
      const u = new SpeechSynthesisUtterance(b.dataset.say || ''); u.voice = voice; u.lang = voice.lang; u.rate = 0.85; S.speak(u);
    }, true);
  }

  /* ---------------------------------------------------------------- go */
  // second run, at the end of the written page: the player is loaded
  if (document.currentScript && document.currentScript.dataset.after) {
    const L = window.LESSON || {};
    window.AwsajPaper = { key: !!(L.paper && L.paper.key), items: (L.guideSlides || []).length - 1 };
    if (L.paper && L.paper.key) keyView();
    readAloud();
    return;
  }
  (async function main() {
    const pdf = Q.get('pdf'), view = Q.get('view');
    let src = Q.get('src'), form = Q.get('form') || '', isKey = view === 'key';
    if (!src && !pdf) return fail('No paper was named. Open it from the assessment strip ("Slides").');
    if (!src) src = pdf.replace(/[^/]*$/, '') + 'items.json';
    if (/^(https?:)?\/\//i.test(src) || /\.\./.test(src)) return fail('Only papers on this website can be opened.');
    let d; try { d = await getJSON(site(src)); } catch (e) { return fail('The paper\'s questions were not found (' + e.message + ').'); }
    const all = forms(d);
    let F = null;
    if (pdf) {
      const want = rel(pdf);
      F = all.find(f => rel(f.paper) === want) || all.find(f => rel(f.key) === want);
      if (F && rel(F.key) === want && rel(F.paper) !== want) isKey = true;
      if (!F && KEY.test(want)) { F = all.find(f => rel(f.paper) === want.replace(KEY, '.pdf')); if (F) isKey = true; }
    } else F = all.find(f => f.id === form) || (all.length === 1 ? all[0] : null);
    if (!F) return fail('This paper has no question list yet, so it cannot be shown as slides. Open the PDF instead.');
    if (!F.items.length) return fail('This paper has no questions yet.');
    const cells = F.generic ? null : await paperCells(F, F.items.length, isKey);
    const html = build(d, F, isKey, src.replace(/^\/+/, ''), cells);
    document.open(); document.write(html); document.close();
  })();
})();
