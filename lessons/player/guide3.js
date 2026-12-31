/* Guide: SAY, ASK, LOOK FOR (Tim, 4 Dec, handoff/SPED_ELL_DECISIONS.md "Simplify" item 2, "Supports in the Guide" (option C) and
   "No writing access switch"; pictures handoff/simplify/02-guide*.png, handoff/simplify/supports/C.png).
   The guide panel, top to bottom:
     1. the best TOOL buttons (.gbest-top, one tap opens the tool; player.js bestTop builds them)
     2. SAY       one sentence the teacher says (the note's teacher words, else The Essential Point, first sentence)
        ASK       one question (a "?" sentence from Say / Watch for Say, else the slide's question; else made from the
                  slide: "What is 6,058 + 30?", "<the task> How do you know?", "What do we do first?")
        LOOK FOR  ✓ the answer (.aval, .answer, the answers slide) and / or what students say, else No writing access
                  "Correct when"; ✗ the Watch for mistake
        lessons/guide3/<slug>.json ({slug, slides: [{n, say, ask, look_for: {right, mistake}}]}, n = the 1-based slide
        number; one for every lesson) comes first: its entry for the slide wins, line by line; the lines are made from the
        lesson's own data only when the file, the slide's entry or one of its fields is missing (and on the sheet).
     3. the Guide part (always open): the sections switched to "Always show" ("Your groups: ELL · Tier 2-3 (change)"
        over the ELL / Tier 2-3 lines; groups from localStorage awsaj_class.groups, "ell", "tier23"; missing or empty = both)
     4. More help (always open): every other section of the note in four groups (see "the two parts" below).
     5. The steps on the problem (probsteps.js part 3): the card follows the step on screen, with its own ◀ ▶, dots and
        link toggle (see "the Guide panel follows the steps" below).
   Support tab (Tim, 14 Dec, option A; mockups /mnt/project-files/support-tab/mockups/): in A+ every support (ELL access,
   Tier 2-3 access, No writing access, Concrete/visual, If stuck, and support wording such as Key words, Teach 3 words
   only, Skip if overloaded) leaves the Guide and sits in the deck's pinned Support tab (#apSupport), always open, beside
   Guide; it follows the problem on screen. Without A+ (classic player) they stay sections of the two parts as before.
   player.js calls AwsajGuide3.sched() at the end of renderGuide and in applyGuidePick; the work runs one microtask later,
   after nav.js has shaped the notes into the teacher script (.tws). */
(function () {
  'use strict';
  if (window.AwsajGuide3) return;
  const P = window.AwsajPlayer || {}, $ = id => document.getElementById(id);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  // text of an element; a fraction (.sfrac: .fn over .fd; on a paper's slides .frac: i over u) reads "4/7"
  const txt = el => { if (!el) return ''; let e = el;
    if (e.querySelector && e.querySelector('.sfrac, .frac')) { e = el.cloneNode(true);
      e.querySelectorAll('.sfrac, .frac').forEach(f => { const n = f.querySelector('.fn, i'), d = f.querySelector('.fd, u'); if (n && d) f.textContent = ' ' + n.textContent.trim() + '/' + d.textContent.trim() + ' '; }); }
    return e.textContent.replace(/\s+/g, ' ').replace(/\s+([,.;:?!)])/g, '$1').replace(/\(\s+/g, '(').trim(); };
  // house wording: no em dashes, never "test" (the word in a note: "check")
  const tidy = s => String(s || '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/\b(start (?:at|with|from)) [★☆]+/gi, '$1 the star').replace(/[★☆]+\s*/g, '').replace(/\s*[—–]\s*/g, ', ').replace(/\bTest\b/g, 'Check').replace(/\btest\b/g, 'check').replace(/\s+/g, ' ').trim();
  // a line's html: its fractions (4/7, the mixed number 3 3/4 as 3 beside 3/4) stacked like the slide (Tim, 10 Dec)
  const frHtml = s => esc(s).replace(/(^|[^\d/.,])(\d+)\s*\/\s*(\d+)(?![\d/])/g, (m, a, n, d) => `${a}<span class="g3fr" aria-label="${n}/${d}"><span class="g3fn">${n}</span><span class="g3fd">${d}</span></span>`).replace(/(\d+) (<span class="g3fr"[^>]*><span class="g3fn">\d+<\/span><span class="g3fd">\d+<\/span><\/span>)/g, '<span class="st-mx">$1 $2</span>');      // 5 2/3 stays on one line
  // SAY is spoken: a decimal is read with its place value (4.62 "4 and 62 hundredths", 0.6 "6 tenths"); money as written
  const PLACE = ['', 'tenth', 'hundredth', 'thousandth'];
  const sayDec = s => String(s || '').replace(/(^|[^\d.,])((?:QR|AED|Dh|dh|\$|£|€)\s*)?(\d+)\.(\d{1,3})(?!\d|[.,]\d|\s*(?:dirhams?|fils|dh|AED|QR)\b)/g, (m, a, cur, w, f) => {
    if (cur) return m;
    const n = +f, u = PLACE[f.length] + (n === 1 ? '' : 's');
    return a + (+w ? `${w} and ${n} ${u}` : `${n} ${u}`); });
  const unq = s => String(s || '').trim().replace(/^[“"]+|[”"]+$/g, '').trim();
  // sentences: split after . ! ? (not inside 2.5 or 6,058), keeping quoted parts whole enough for one line
  const sentences = s => String(s || '').replace(/[“”"]/g, ' ').replace(/\s+/g, ' ').trim()
    .split(/(?<=[.!?])\s+(?=[A-Z0-9(¿])/).map(x => x.trim()).filter(x => x.length > 1);
  const isQ = s => /\?\s*$/.test(s);
  const LS = { get: (k, d) => { try { const v = localStorage.getItem(k); return v == null ? d : v; } catch (e) { return d; } },
    set: (k, v) => { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { } } };

  /* ---------- the written lines: lessons/guide3/<slug>.json (written elsewhere; only read here) ---------- */
  // only real lesson folders have guide lines (not the paper player, tools or other pages under lessons/)
  const SLUG = [(location.pathname.match(/\/lessons\/([^/]+)\/[^/]*$/) || [])[1], (window.LESSON || {}).id].filter(x => /^(pk|k|g[1-5])-/.test(x || ''))[0] || '';
  let HAND = {}, handDone = !window.fetch;
  if (SLUG && window.fetch) fetch('../guide3/' + encodeURIComponent(SLUG) + '.json', { cache: 'no-cache' })
    .then(r => r.ok ? r.json() : null).then(j => {
      if (!j || !Array.isArray(j.slides)) return;
      j.slides.forEach(e => { if (e && +e.n > 0) HAND[+e.n] = e; }); sched();
    }).catch(() => { }).then(() => { handDone = true; });
  // Materials line per problem (Tim, 11 Dec: "Materials: 10 counters, 1 ten frame"): lessons/materials/problems/<grade>.json
  // (materials_problems.py; one file per grade, as lessons/_kit is not published), keyed by lesson, then like M9's
  // sources: "Warm-up 2", "I Do (slide 7)"
  let MATS = {};
  if (SLUG && window.fetch) fetch('../materials/problems/' + encodeURIComponent(SLUG.split('-')[0]) + '.json')
    .then(r => r.ok ? r.json() : null).then(j => { const e = j && j.lessons && j.lessons[SLUG]; if (e && e.problems) { MATS = e.problems; sched(); } }).catch(() => { });
  // a slide's key: its problem's heading when it has several ("Warm-up 2"), else "I Do (slide 7)"
  function matKey(i, k) {
    const sl = (P.slides || [])[i]; if (!sl) return '';
    const heads = [...String(((window.LESSON || {}).guideSlides || [])[i] || '').matchAll(/class="gqh">([^<]*)</g)].map(m => m[1].trim());
    return heads.length ? heads[Math.max(0, k)] || '' : (sl.dataset.sec || 'lesson') + ' (slide ' + (i + 1) + ')';
  }
  function matOf(h, label) {
    const NN = window.AwsajNewNums; if (NN && NN.changedHere && slideMode() && (NN.changedHere() || label && NN.changed().some(q => ((window.LESSON.guideProblems || {})[q] || {}).label === label))) return '';   // new numbers: the lesson's counts do not fit
    if (label && MATS[label]) return MATS[label];
    if (slideMode()) return N().cur ? MATS[matKey(N().cur(), -1)] || '' : '';
    // the PDF view (coordinator for Tim, 11 Dec): the focused problem's slide from the lesson's problem map (nav.js toc),
    // and its place among that slide's problems
    const q = N().sheetQ && N().sheetQ(); if (!q) return '';
    const items = [].concat(...(((window.AwsajNav || {}).toc) || []).map(pt => pt.items || []));
    const it = items.find(x => x.sheet === q) || items.find(x => x.key && x.key === q.q); if (!it || it.slide == null) return '';
    if (MATS[it.label]) return MATS[it.label];
    return MATS[matKey(it.slide, items.filter(x => x.slide === it.slide).indexOf(it))] || '';
  }

  /* ---------- the picked problem's note, read from the guide (nav.js teacher script, or plain .gblk blocks) ---------- */
  function hostOf(gb) {
    const th = gb.querySelector('.gthis'); if (!th) return null;
    const qs = [...th.querySelectorAll('.gq')];
    if (qs.length > 1) { const p = th.querySelector('.gq.gpick'); return { th, host: p || qs[0], k: p ? qs.indexOf(p) : 0, multi: true, picked: !!p }; }
    return { th, host: qs[0] || th, k: -1, multi: false, picked: true };
  }
  const own = (host, sel) => [...host.querySelectorAll(sel)].filter(x => !x.closest('.gsplit, .gsupport, .gpart, .g3') && (!host.matches('.gq') || x.closest('.gq') === host));
  function noteParts(host) {
    const D = { point: '', say: [], tell: [], student: [], steps: [], watch: [], stu: '' };
    if (host.querySelector('.tws')) {
      D.point = own(host, '.tws-pt').map(e => txt(e).replace(/^(The Essential )?Point:\s*/i, '')).join(' ');
      D.say = own(host, '.tws-say').map(txt);
      D.tell = own(host, '.tws-tell').map(e => txt(e).replace(/^Tell students:\s*/i, ''));
      D.student = own(host, '.tws-st:not(.tws-tell)').map(e => txt(e).replace(/^Students say:\s*/i, ''));
      D.steps = own(host, '.tws-step').map(txt);
      D.watch = own(host, '.tws-wt').map(e => { const t = txt(e).replace(/^Watch for:\s*/i, ''), m = t.split(/\s*\bSay:\s*/);
        return { mis: m[0].trim(), say: (m[1] || '').trim() }; });
      D.stu = own(host, '.tws-stu').map(e => txt(e).replace(/^For the class\s*/i, '')).join(' ');
      return D;
    }
    own(host, '.gblk').forEach(b => {
      const k = (b.className.match(/k-(\w+)/) || [])[1];
      b.querySelectorAll(':scope > .gbl').forEach(g => {
        const sub = txt(g.querySelector('.gsub')).replace(/:\s*$/, ''), c = g.cloneNode(true); c.querySelectorAll('.gsub').forEach(x => x.remove());
        const t = txt(c), lis = [...c.querySelectorAll('li')].map(txt);
        if (k === 'pt') D.point += (D.point ? ' ' : '') + t;
        else if (k === 'say') (/^tell students/i.test(sub) ? D.tell : /students/i.test(sub) ? D.student : D.say).push(t);
        else if (k === 'do' && !sub) D.steps.push(...(lis.length ? lis : [t]));
        else if (k === 'watch') (lis.length ? lis : [t]).forEach(w => { const m = w.split(/\s*(?:Response:|\bSay:)\s*/i);
          if (m.length > 1) D.watch.push({ mis: m[0].trim(), say: m.slice(1).join(' ').trim() });
          else { const i = w.indexOf('“'); D.watch.push(i > 0 ? { mis: w.slice(0, i).replace(/:\s*$/, '').trim(), say: w.slice(i) } : { mis: w, say: '' }); } });
        else if (k === 'stu') D.stu += (D.stu ? ' ' : '') + t;
      });
    });
    return D;
  }

  /* ---------- the slide side: the question text and the answer ---------- */
  const N = () => P.nav || {};
  const slideMode = () => !N().mode || N().mode() === 'slides';
  function slideBits(k) {
    const out = { q: '', task: '', expr: '', ans: '' };
    let cp = null; try { cp = P.currentProblem && P.currentProblem(); } catch (e) { }
    if (cp && cp.text) out.q = cp.text;
    if (!slideMode()) return out;
    const cur = N().cur ? N().cur() : -1, sl = (P.slides || [])[cur]; if (!sl) return out;
    const ps = P.probs ? P.probs() : [], cell = k >= 0 ? ps[k] : null, scope = cell || sl;
    const c = scope.cloneNode(true); c.querySelectorAll('.answer, .aval, .badge, .wtag, .bar, style, script, template, .enrbadge').forEach(x => x.remove());
    const all = txt(c);
    if (!out.q || (cell && !all.includes(out.q.slice(0, 12)))) out.q = all;
    const pr = c.querySelector('.prompt, .wtxt, .q, h2, h3, .qtext, .ctxt, .etxt');
    out.task = sentences(txt(pr) || all)[0] || '';
    if (!TASK_RE.test(out.task.replace(/^[★☆\s]+/, ''))) out.task = '';     // a task to turn into a question starts with a doing word
    // the number sentences come from the words only: a picture's labels (an area model's 30, 1, 10, 2) read as text made
    // "What is 31 x 12. x 30110231 x 12?" (S4, Tim 10 Dec)
    // and the answer boxes' digits; each part of the slide is read apart ("31 × 12." then the boxes, never "12.300")
    const w = c.cloneNode(true); w.querySelectorAll('svg, canvas, img, figure, .vis, .pic, .pvis, .ymini, .ylist .a, li > .a').forEach(x => x.remove());
    w.querySelectorAll('.jbox, .kd.ans, .box').forEach(x => { x.textContent = ' □ '; });
    w.querySelectorAll('div, p, li, br').forEach(x => x.after(' '));
    const wt = txt(w).replace(/[−–]/g, '-'), NB = '\\d[\\d,.]*(?:\\/\\d+|\\s+\\d+\\/\\d+)?', EX = '(?<![\\d/])' + NB + '\\s*(?:[+\\-×÷x*]\\s*' + NB + '\\s*)+';      // 3 2/5 - 1 is one sum, never "5 - 1"
    out.exprs = (wt.match(new RegExp(EX + '(?==)', 'g')) || wt.match(new RegExp(EX + '(?=[.?:](?:\\s|$))', 'g')) || []).map(e => e.trim().replace(/\s*([+\-×÷x*])\s*/g, ' $1 '));
    out.expr = out.exprs[0] || '';
    // the answer: the box's .aval, the slide's .answer ("Answer: a · b"), the answers slide that follows
    const av = [...scope.querySelectorAll('.aval, .ylist.ans .a')].map(txt).filter(Boolean);
    if (av.length) out.ans = av.map(a => a.replace(/^=\s*/, '')).join(' · ');
    if (!out.ans) { const a = sl.querySelector('.answer'); if (a) { let t = txt(a).replace(/^answers?\s*:?\s*/i, '');
      t = t.replace(/^=\s*/, ''); const bits = t.split(/\s+·\s+/); if (k >= 0 && bits.length === ps.length) t = bits[k] || t; out.ans = t; } }
    if (!out.ans && k >= 0) { const nx = (P.slides || [])[cur + 1], cs = nx ? [...nx.querySelectorAll('.acell, .wcell, .ccell, .ecell')] : [];
      if (cs.length === ps.length && cs[k]) out.ans = [...cs[k].querySelectorAll('.aval')].map(a => txt(a).replace(/^=\s*/, '')).join(' · '); }
    return out;
  }
  const TASK_RE = /^(circle|count|find|write|draw|complete|read|trace|match|colou?r|show|make|order|compare|fill|label|measure|sort|shade|tick|point|tap|use|work|solve|add|subtract|share|put|choose|mark|split|estimate|(?:partition|break (?:it |them )?apart)|round|calculate|double|halve|take|build|look|name|say|tell|move|cross|join|group|check|fold|cut|roll|spin|hold|place|give)\b/i;
  function correctWhen(host) {
    for (const n of host.querySelectorAll('.gnopencil[data-np]')) { try { const o = JSON.parse(n.dataset.np); if (o && o.correct_when) return String(o.correct_when); } catch (e) { } }
    const cw = host.querySelector('.np-cw'); return cw ? txt(cw).replace(/^Correct when:\s*/i, '') : '';
  }

  /* ---------- a slide with several problems, one picked (final audit, 23 Dec) ----------
     The written lines are one set for the whole slide ("What comes after 20 when we count in 10s?", "5: 30 · 6: ... · 7: 16",
     "Box 4: says 14"), so with Check 7 on screen the Guide asked Check 5's question. Now the picked problem gets its own part:
     its answer and its mistake by their number, and the question only when it fits this problem best; else the lines made from
     this problem's own note (already in L) stay. SAY is for the whole slide ("Let's check each box together.") and stays. */
  const STOP = new Set('what which many much how the are you does did have has can with from this that there they number answer when where'.split(' '));
  const bagOf = t => { const o = String(t || '').toLowerCase().replace(/(\d),(?=\d{3})/g, '$1');
    return new Set([...(o.match(/\d+(?:\.\d+)?/g) || []), ...(o.match(/[a-z]{3,}/g) || []).filter(w => !STOP.has(w)).map(w => w.replace(/s$/, ''))]); };
  const EXPR = /\d[\d,.]*(?:\s*[+\-−–×÷x*]\s*\d[\d,.]*)+/g, exOf = t => (String(t || '').match(EXPR) || []).map(e => e.replace(/[−–]/g, '-').replace(/[x*]/g, '×').replace(/[\s,]|[.,]$/g, ''));
  // the one problem the question is about, -1 when none or more than one fits best. The same sum counts most, then its numbers, then its words
  function askOwner(ask, cells) {
    const A = [...bagOf(ask)], E = exOf(ask); if (!A.length || cells.length < 2) return -1;
    const sc = cells.map(c0 => { const c = c0.cloneNode(true); c.querySelectorAll('.answer, .aval, .kd, .badge, style, script').forEach(x => x.remove());
      const t = txt(c), B = bagOf(t), X = exOf(t);
      return A.reduce((n, w) => n + (B.has(w) ? (/\d/.test(w) ? 2 : 1) : 0), 0) + (E.some(e => X.includes(e)) ? 6 : 0); });
    const m = Math.max(...sc); return m >= 2 && sc.filter(x => x === m).length === 1 ? sc.indexOf(m) : -1;
  }
  function mineOnly(L, H, k, D) {
    const cell = (P.probs ? P.probs() : [])[k], num = cell ? (txt(cell.querySelector('.badge, .num')).match(/\d+/) || [])[0] || String(k + 1) : String(k + 1);
    const lf = H.look_for || {}, part = String(lf.right || '').split(/\s+·\s+(?=(?:Box |Problem )?\d+:\s)/i).find(x => new RegExp('^(?:Box |Problem )?' + num + ':\\s', 'i').test(x));
    if (H.say) L.say = H.say;
    // this slide's question, else the one written for the same problems on the answers slide (or the slide before it)
    const cells = P.probs ? P.probs() : [], cur = N().cur(), sec = i => ((P.slides || [])[i] || { dataset: {} }).dataset.sec;
    const near = [cur + 1, cur - 1].filter(i => sec(i) === sec(cur) && P.slides[i].querySelectorAll('.badge').length === P.slides[cur].querySelectorAll('.badge').length).map(i => HAND[i + 1]);
    const mine = [H, ...near].find(e => e && e.ask && askOwner(e.ask, cells) === k);
    if (mine) { L.ask = mine.ask; L.askFrom = 'hand'; }
    L.ask = L.ask.replace(/(\d) - (?=\d)/g, '$1 − ');
    if (part) { L.ok = part.replace(/^[^:]*:\s*/, ''); L.ok2 = ''; L.okFrom = 'hand'; }
    else if (!L.ok && lf.right) { L.ok = lf.right; L.okFrom = 'hand'; }
    const m = String(lf.mistake || '').match(/^(?:Box |Problem |For )?(\d+)(?: stars?)?[:,]\s*(.+)$/i);
    if (m && m[1] === num && !/star/i.test(lf.mistake.slice(0, 14))) L.no = m[2].charAt(0).toUpperCase() + m[2].slice(1);
    else if (!m && !L.no && lf.mistake) L.no = lf.mistake;
    L.hand = true;
  }

  // a problem with new numbers in the slide (newnums.js): its own lines; a slide with several problems and none picked: the
  // list of answers with the new ones in place ("5: 40 · 6: 54 · 7: 3")
  function newNums(L, h) {
    const NN = window.AwsajNewNums; if (!NN || !NN.line || !slideMode() || !N().cur || !NN.changed().length) return;
    const x = NN.line(h.multi && h.picked ? h.k : -1, h.multi); if (!x) return;
    if (!x.parts) { Object.assign(L, x, { ok2: '', askFrom: 'hand', okFrom: 'hand', hand: true }); return; }
    L.ask = x.ask; L.no = x.no; L.ok2 = '';
    const bits = String(L.ok || '').split(/\s+·\s+/), cells = P.probs ? P.probs() : [];
    x.parts.forEach(y => { const j = bits.findIndex(b => new RegExp('^(?:Box |Problem )?' + y.n + ':\\s').test(b)), c = cells.findIndex(e => txt(e.querySelector('.badge')) === y.n);
      if (j >= 0) bits[j] = bits[j].replace(/:\s.*$/, ': ' + y.ok); else if (bits.length === cells.length && c >= 0) bits[c] = y.ok; });
    L.ok = bits.join(' · ');
  }

  /* ---------- the three lines ---------- */
  const CHECKING = /^(mark your (own )?work|check your answers|check each box|let.s check (our|your|each)|(?:tick|check(?: off)?) each answer you got)/i;
  const NO_FILL = /^(guesses without looking at the picture|answers without counting or checking|skips a step: read, circle, draw, write, solve)\.?$/i, ASK_FILL = /^what (is (the|your) answer( to problem \d+)?|do (you|we) do first)\?$/i;
  const answersSlide = sl => /\banswers\b/i.test(txt(sl.querySelector('.bar > span, .bar, h1, h2'))) || !!sl.querySelector('.acell, .ylist .a');
  function lines(h, made) {           // made: the lines made from the lesson's data only (no guide3 file), for the coverage counts
    const D = noteParts(h.host), S = slideBits(h.multi ? h.k : -1);
    const L = { say: '', ask: '', askFrom: '', ok: '', ok2: '', okFrom: '', no: '' };
    // an assessment's words: Say: "Complete." Point to the picture. Read the answer line: "3/4 is blank groups of 1/4". What is read
    // aloud is all of the question and its answer line; the rest is for the teacher
    let read = false; D.say = D.say.map(x => { const m = /^\s*Say:\s*["“](.*?)["”](?=\s+(?:Point|Read|Do not|The child|Record)\b|\.?\s*$)(.*)$/.exec(x); if (!m) return x; read = true; const l = /\bRead the answer line: ["“]([^"“”]*)["”]/.exec(m[2]); return m[1] + (l ? ' ' + (/[.?!]$/.test(m[1]) ? '' : '. ') + l[1].replace(/\s+([.,])/g, '$1').replace(/[.\s]*$/, '.').replace(/^[a-z]/, c => c.toUpperCase()) : ''); });
    // SAY: the teacher words (a sentence that is not a question), else The Essential Point, first sentence
    const sayS = D.say.flatMap(sentences).filter(s => !isQ(s)); if (read && sayS.length) sayS[0] = sayS.join(' ');
    // no teacher words: what the note tells students; on a problem they do alone never the Point ("15 groups of 0 = 0." is the answer)
    const sl0 = slideMode() && N().cur ? (P.slides || [])[N().cur()] : null, alone = !!sl0 && /^(You Do|Exit|Extra|Homework)/.test(sl0.dataset.sec || '') && !answersSlide(sl0);
    L.say = sayS[0] || D.tell.filter(s => s.length < 110)[0] || D.tell.flatMap(sentences)[0] || (alone ? 'Now try this one on your own.' : sentences(D.point)[0]) || '';
    // ASK: a question in the teacher words, the Watch for Say, the slide's question
    const qs = [...D.say, ...D.watch.map(w => w.say)].flatMap(sentences).filter(isQ);
    const sq = sentences(S.q).filter(isQ);
    if (qs.length) { L.ask = qs.slice(0, 2).join(' '); if (qs.length > 1 && L.ask.length > 70) L.ask = qs[0]; L.askFrom = 'note'; }
    else if (sq.length) { L.ask = sq[0]; L.askFrom = 'slide'; }
    else if (S.expr) { L.ask = `What is ${S.expr}? How do you know?`; L.askFrom = 'made'; }
    else if (S.task && /\.\s*$/.test(S.task) && S.task.length < 70) {      // "Count the dots." -> "How many dots? ...", "Circle the big ball." -> "Which is the big ball?"
      const t = S.task.replace(/\.\s*$/, ''), c = t.match(/^Count the (.+)$/i), w = t.match(/^(?:Circle|Point to|Find|Color|Colour|Tap) the (.+)$/i);
      L.ask = c ? `How many ${c[1]}? How do you know?` : w ? `Which is the ${w[1]}? How do you know?` : `${S.task} How do you know?`; L.askFrom = 'made'; }
    else if (D.steps.length) { L.ask = 'What do we do first?'; L.askFrom = 'steps'; }
    else if (L.say) { L.ask = 'How do you know?'; L.askFrom = 'made'; }
    // LOOK FOR: what students say, else the answer; and the Watch for mistake
    // a Students say with a blank ("___ groups of 3 ...") is a sentence frame, not the answer: the answer comes first then
    const stu = D.student.map(x => unq(x.split(/\s*\bRehearse:/i)[0]).replace(/[”"]+$/, '')).filter(Boolean), full = stu.find(x => !/__/.test(x));
    if (S.ans) { const bits = S.ans.split(/\s+·\s+/);        // "6,088 · 6,108" with 2 sums on the slide: "6,058 + 30 = 6,088 · ..."
      L.ok = S.exprs && S.exprs.length > 1 && bits.length === S.exprs.length && !/=/.test(S.ans) ? S.exprs.map((e, i) => `${e} = ${bits[i]}`).join(' · ') : S.ans; L.okFrom = 'answer';
      if (full && full.length < 90) L.ok2 = '“' + full + '”'; }                  // and the words students say, under it
    else if (full) { L.ok = '“' + full + '”'; L.okFrom = 'students'; }
    else { const cw = correctWhen(h.host); if (cw) { L.ok = cw; L.okFrom = 'np'; } else if (stu.length) { L.ok = '“' + stu[0] + '”'; L.okFrom = 'frame'; } }
    L.no = sentences((D.watch.find(w => w.mis) || {}).mis || '')[0] || '';
    let H = !made && slideMode() && N().cur ? HAND[N().cur() + 1] : null;       // the guide3 entry for this slide
    if (H && alone && CHECKING.test(H.say || '')) H = null;                   // lines of the answers slide on a problem not done yet
    if (H) {                                                                  // a line that says nothing gives way to the note's own
      const lf = Object.assign({}, H.look_for); H = Object.assign({}, H, { look_for: lf });
      // a line written for another problem ("3: agrees with Bilal", "Which one is the line in problem 1?") on a slide with one problem
      const nb = !h.multi && sl0 && sl0.querySelectorAll('.badge').length === 1 ? (txt(sl0.querySelector('.badge')).match(/\d+/) || [])[0] : '';
      const other = x => { const m = /^(?:box |problem )?(\d+): (?!\d)|\b(?:in|for|to) (?:box |problem )?(\d+)(?=[:,?]|$)|\bproblem (\d+)\b/i.exec(x || ''), k = m && (m[1] || (/problem|box/i.test(m[0]) ? m[2] : '') || m[3]); return !!nb && !!k && k !== nb; };
      if (L.no && (NO_FILL.test(lf.mistake || '') || other(lf.mistake))) lf.mistake = '';
      if (L.askFrom && other(H.ask)) H.ask = '';
      // the slide has more boxes than the line names ("QR 8" for QR 8; QR 0.08; QR 7.92): the slide's whole answer
      if (lf.right && !h.multi && L.okFrom === 'answer' && L.ok.length > lf.right.length + 1 && L.ok.startsWith(lf.right) && /^\s*[;·,]/.test(L.ok.slice(lf.right.length))) lf.right = '';
      if (/^(note|slide|made)$/.test(L.askFrom) && ASK_FILL.test(H.ask || '')) H.ask = '';
    }
    if (sl0 && answersSlide(sl0) && L.askFrom === 'steps' && h.multi) { L.ask = 'What did you get? How do you know?'; L.askFrom = 'made'; }
    if (H && h.multi && h.picked) mineOnly(L, H, h.k, D);
    else if (H) { const lf = H.look_for || {};
      if (H.say) L.say = H.say; if (H.ask) { L.ask = H.ask; L.askFrom = 'hand'; }
      if (lf.right) { L.ok = lf.right; L.ok2 = ''; L.okFrom = 'hand'; } if (lf.mistake) L.no = lf.mistake; L.hand = true; }
    newNums(L, h);
    ['say', 'ask', 'ok', 'ok2', 'no'].forEach(k => { L[k] = tidy(L[k]); });
    const bare = x => x.replace(/[“”"]/g, '').replace(/\s+/g, ' ').trim().toLowerCase();
    if (L.ok2 && bare(L.ok2).includes(bare(L.ok))) { L.ok = L.ok2; L.ok2 = ''; }      // one ✓ when one line holds the other
    if (L.ok2 && bare(L.ok).includes(bare(L.ok2))) L.ok2 = '';
    L.say = unq(L.say); L.ask = unq(L.ask);
    return L;
  }

  /* ---------- the Guide panel follows the steps (probsteps.js part 3; PROBSTEPS_SPEC "The Guide panel follows the steps")
     When the steps on the problem show step N, the card shows step N's SAY / ASK / LOOK FOR (AwsajSteps.guide(q): the
     step's own lines, else the defaults made there) with "Step N of M · Part P"; a step with none keeps the slide's lines;
     closing the steps brings the slide's own lines back. The card has its own ◀ ▶ and a row of dots, one per step, grouped
     by part (part colors); the current dot filled and larger, done dots filled and smaller; a tap on a dot goes to that step.
     A chain button links the panel and the steps on screen (both ways; the default, remembered on this device: localStorage
     awsajPlayer:stepsLink = "off" when unlinked); unlinked, each moves on its own and "Back to the step on screen" brings
     the panel back to it. With the steps closed, the panel's dots step through the problem's lines only. */
  const LINK_K = 'awsajPlayer:stepsLink';
  // the short view has no step arrows, so it always goes with the steps on screen
  const linked = () => isMust() || LS.get(LINK_K, 'on') !== 'off';
  const SG = { q: null, info: null, k: -1, stage: -1, live: null, cache: {} };   // live: the step on screen (Make it, See it, Write it, Know it)
  const ICN = { link: '<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>',
    unlink: '<path d="m18.84 12.25 1.72-1.71h-.02a5.004 5.004 0 0 0-.12-7.07 5.006 5.006 0 0 0-6.95 0l-1.72 1.71"/><path d="m5.17 11.75-1.71 1.71a5.004 5.004 0 0 0 .12 7.07 5.006 5.006 0 0 0 6.95 0l1.71-1.71"/><line x1="8" x2="8" y1="2" y2="5"/><line x1="2" x2="5" y1="8" y2="8"/><line x1="16" x2="16" y1="19" y2="22"/><line x1="19" x2="22" y1="16" y2="16"/>',
    'chevron-left': '<path d="m15 18-6-6 6-6"/>', 'chevron-right': '<path d="m9 18 6-6-6-6"/>' };
  // Lucide (vendor/lucide.js; link and unlink are not there: their inner markup from lucide-static, ISC)
  const ico = n => { const I = window.AwsajIcons; if (I && I.has && I.has(n)) return I.svg(n, { cls: 'lu' });
    return `<svg class="lu" data-lu="${n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICN[n] || ''}</svg>`; };
  const stepsApi = () => window.AwsajSteps || null;
  function stepsQ() {
    const A = stepsApi(); if (!A || !A.current) return null;
    try { const s = A.state(); return s && s.open ? s.problem : A.current(); } catch (e) { return null; }
  }
  // the problem's step lines (loaded once per problem; the engine works in a worker)
  function stepsSync() {
    const q = stepsQ();
    if (q !== SG.q) { SG.q = q; SG.k = -1; SG.info = null; SG.live = null; }
    const A = stepsApi(), s = A ? A.state() : { open: false };
    SG.stage = s && s.open && s.problem === q && (s.stage || 'write') === 'write' ? s.step - 1 : -1;
    if (!q) return;
    if (q in SG.cache) { SG.info = SG.cache[q] || null; return; }
    SG.cache[q] = null;
    A.guide(q).then(d => { SG.cache[q] = d || false; if (SG.q === q) { SG.info = d || null; sched(); } }, () => { SG.cache[q] = false; });
  }
  window.addEventListener('probsteps:step', e => {
    const d = e.detail || {};
    if (d.problem !== SG.q) { SG.q = d.problem; SG.k = -1; SG.info = SG.cache[d.problem] || null; }
    // the problem's lines (SG.info) are the Write it steps; Make it, See it and Know it take theirs from the step on screen
    const w = !d.stage || d.stage === 'write'; SG.live = d.of ? d : null;
    SG.stage = w ? d.step - 1 : -1;
    if (linked()) SG.k = SG.stage;              // linked: the panel follows the steps on screen
    if (!(d.problem in SG.cache)) stepsSync();
    sched();
  });
  window.addEventListener('probsteps:close', () => { SG.stage = -1; SG.k = -1; SG.live = null; sched(); });     // the slide's own lines again
  window.addEventListener('probsteps:ready', () => sched());
  // linked, with the steps open: the step on screen
  const walk = () => linked() && SG.live && SG.live.problem === SG.q && stepsApi() && stepsApi().goAt ? SG.live : null;
  const STG = { make: ['Make it', '#2E7D32'], see: ['See it', '#6A1B9A'], write: ['Write it', '#1565C0'], know: ['Know it', '#A66F00'] };
  // the panel's own move: linked and the steps open on this problem, the steps move too (and their event moves the panel)
  function panelGo(k) {
    const I = SG.info, W = walk(); if (W) { const n = W.at - W.stAt + k + 1; if (n >= 1 && n <= W.of) stepsApi().goAt(n); return; }   // over the stages too
    if (!I) return;
    k = Math.max(-1, Math.min(I.total - 1, k));
    const A = stepsApi();
    if (linked() && SG.stage >= 0 && A && k >= 0) { A.go(k + 1); return; }
    SG.k = k; render();
  }
  function setLinked(on) {
    LS.set(LINK_K, on ? null : 'off');
    if (on && (SG.stage >= 0 || SG.live)) SG.k = SG.stage;      // linking again: the panel joins the step on screen
    render();
  }
  function stepBar() {
    const I = SG.info; if (!I || !I.steps || !I.steps.length) return '';
    const W = walk(), k = W ? W.stAt - 1 : SG.k, lk = linked(), M = W ? W.stOf : I.total, sg = W && STG[W.stage];
    let dots = '', g = -1;
    (W && W.stage !== 'write' ? Array.from({ length: M }, () => ({ part: 1 })) : I.steps).forEach((st, i) => {
      if (st.part - 1 !== g) { if (g >= 0) dots += '</span>'; g = st.part - 1; dots += `<span class="g3dg" data-part="${st.part}" style="--pc:${(W && W.stage !== 'write' && sg[1]) || I.colors[g] || '#1565C0'}">`; }
      const cls = i === k ? ' on' : i < k ? ' done' : '';
      dots += `<button type="button" class="g3dot${cls}" data-k="${i}" aria-label="${sg ? sg[0] + ', step' : 'Step'} ${i + 1} of ${M}${I.parts > 1 && (!W || W.stage === 'write') ? ', ' + esc(I.names[g]) : ''}"${i === k ? ' aria-current="step"' : ''}><i aria-hidden="true"></i></button>`;
    });
    dots += '</span>';
    const prevOff = W ? W.at <= 1 : k < 0, nextOff = W ? W.at >= W.of : k >= M - 1;
    let h = `<div class="g3steps${lk ? '' : ' g3unl'}" role="group" aria-label="Steps of this problem in the Guide">` +
      `<button type="button" class="g3sb g3sprev" aria-label="Guide: back a step"${prevOff ? ' disabled' : ''}>${ico('chevron-left')}</button>` +
      `<div class="g3dots">${dots}</div>` +
      `<button type="button" class="g3sb g3snext" aria-label="Guide: next step"${nextOff ? ' disabled' : ''}>${ico('chevron-right')}</button>` +
      `<span class="g3sof">${sg ? `${sg[0]}: ${k + 1} of ${M}` : k >= 0 ? `Step ${k + 1} of ${M}` : `${M} on screen`}</span>` +
      `<button type="button" class="g3link" aria-pressed="${lk}" aria-label="${lk ? 'Linked: the Guide and the steps on screen move together. Tap to unlink' : 'Unlinked: the Guide moves on its own. Tap to link'}" title="${lk ? 'Linked: the Guide and the steps move together' : 'Unlinked: the Guide moves on its own'}">${ico(lk ? 'link' : 'unlink')}</button><!--opt--></div>`;
    if (!lk && SG.stage >= 0 && SG.k !== SG.stage) h += `<button type="button" class="g3sync">Back to the step on screen <b>(Step ${SG.stage + 1})</b></button>`;
    return h;
  }
  function wireBar(card) {
    const bar = card.querySelector('.g3steps'); if (!bar) return;
    bar.querySelector('.g3sprev').onclick = e => { e.stopPropagation(); panelGo((walk() ? walk().stAt - 1 : SG.k) - 1); };
    bar.querySelector('.g3snext').onclick = e => { e.stopPropagation(); panelGo((walk() ? walk().stAt - 1 : SG.k) + 1); };
    bar.querySelectorAll('.g3dot').forEach(b => b.onclick = e => { e.stopPropagation(); panelGo(+b.dataset.k); });
    bar.querySelector('.g3link').onclick = e => { e.stopPropagation(); setLinked(!linked()); };
    const sy = card.querySelector('.g3sync'); if (sy) sy.onclick = e => { e.stopPropagation(); SG.k = SG.stage; render(); };
    // "Step N of M" only when it fits (the dots are the main cue); then the dots may wrap
    const fitBar = () => { if (!bar.isConnected) return; bar.classList.remove('g3nof', 'g3wrap');
      if (bar.scrollWidth > bar.clientWidth + 1) { bar.classList.add('g3nof'); if (bar.scrollWidth > bar.clientWidth + 1) bar.classList.add('g3wrap'); } };
    fitBar(); requestAnimationFrame(fitBar);
    // the panel's text size (aplus "Aa") or its width changed: fit the bar again
    if (window.ResizeObserver) { let w0 = 0; const ro = new ResizeObserver(() => { if (!bar.isConnected) { ro.disconnect(); return; } const w = (bar.parentElement || bar).clientWidth; if (w !== w0) { w0 = w; fitBar(); } }); ro.observe(bar.parentElement || bar); }
  }
  // step k's lines over the slide's lines: SAY, ASK (start of a part), LOOK FOR (once per part); none: the slide's lines
  // a question for a Make it or See it step, from what the step does
  const ASKS = [[/\bexchange/i, 'What do we exchange? Does the total change?'], [/not the same size|same size/i, 'Are the parts the same size?'], [/equal groups|same number in each|in each (group|row|box|plate|bag)/i, 'Is there the same number in each group?'],
    [/\b(take away|cross out|takes? off)\b/i, 'How many do we take away?'], [/\bcount\b/i, 'How many do you count?'], [/\bjump/i, 'Where do we start? Which way do we jump?'], [/\b(shade|color)\b/i, 'What does the shaded part show?'],
    [/\b(add|put (them|it) together|join)\b/i, 'Will we have more or less?'], [/\b(multiply|divide|subtract)\b/i, (t, m) => `Why do we ${m[0].toLowerCase()}?`], [/\b(look|read|find)\b/i, 'What do you see?']];
  const askEq = t => { const m = /((?:[\d$][\d,.\/$]*(?: \d+\/\d+)?\s*[+−×÷-]\s*)+[\d$][\d,.\/$]*(?: \d+\/\d+)?)\s*=\s*\?/.exec(t); const f = m ? null : /(\d+\/\d+|[A-Za-z ]+)\s*=\s*\?/.exec(t); return m ? `What is ${m[1].trim()}?` : f && /\//.test(f[1]) ? `What is ${f[1]} equal to?` : 'What number goes in place of the question mark?'; };
  // the step count: the one the Steps window shows (its cards can hold two steps), so the Guide and the window never disagree
  const stepNo = W => { const A = stepsApi(), c = A && A.card && A.card(); return c ? `step ${c.at} of ${c.of}` : `step ${W.at} of ${W.of}`; };
  function liveLines(W, L) {
    const t = String(W.ask || W.text || '').replace(/\u00a0/g, ' ').trim(), sg = STG[W.stage], lab = `${sg[0]} · ${stepNo(W)}`;
    const R = { ask: '', askFrom: 'step', ok: '', ok2: '', okFrom: 'step', no: '', stepLab: lab, step: true };
    if (W.stage === 'know') return Object.assign(R, { say: 'Say it with me.', ask: 'How do you know?', ok: tidy(W.why || '') });
    if (W.own) return Object.assign(R, { say: 'Think first. Then tell a partner.', ask: tidy(t) });   // a question written for this step: the class talks before the answer shows
    let a = ''; if (W.ask) a = askEq(t); else for (const [re, q] of ASKS) { const m = /\bnot (it |them )?count\b/i.test(t) && /count/.test(re) ? null : re.exec(t); if (m) { a = typeof q === 'string' ? q : q(t, m); break; } }
    return Object.assign(R, { say: tidy(t), ask: a || (W.stage === 'make' ? 'What does this show in our problem?' : 'How does the picture help us?') });
  }
  function stepLines(L) {
    const W = walk(); if (W && (W.stage !== 'write' || W.ask)) return liveLines(W, L);   // an asked step: the answer waits here too
    const I = SG.info; let st = I && SG.k >= 0 ? I.steps[SG.k] : null; if (!st) return L;
    const lab = (W ? `Write it · ${stepNo(W)}` : `Step ${SG.k + 1} of ${I.total}`) + (I.parts > 1 ? ` · ${I.names[st.part - 1] || 'Part ' + st.part}` : '');
    // on the walk the ✓ (the part's answer) waits for the last step of its part
    const nx = I.steps[SG.k + 1], endP = !nx || nx.part !== st.part;
    if (W) { const f = I.steps.find(x => x.part === st.part) || {}, r = (st.look || {}).right || '', fr = (f.look || {}).right || '';
      st = Object.assign({}, st, { look: Object.assign({}, st.look, { right: endP ? r || fr : /\d/.test(r) ? '' : r }) }); }
    if (!st.say && !st.ask && !st.look) return Object.assign({}, L, { stepLab: lab });
    const lk = st.look || {}, lastLook = I.steps.map(x => !!x.look).lastIndexOf(true) === SG.k;   // the slide's mistake: on the last LOOK FOR without its own
    const R = { say: tidy(st.say), ask: tidy(st.ask), askFrom: 'step', ok: tidy(lk.right), ok2: '', okFrom: 'step', no: tidy(lk.mistake || (st.look && lastLook ? L.no : '')), stepLab: lab, step: true };
    R.say = unq(R.say); R.ask = unq(R.ask);
    return R;
  }


  /* ---------- the two parts: "Guide" and "More help", both always open (Tim, 11 Dec, M5 option V1;
     pictures /mnt/project-files/m-jobs/m5-mockups/round2/v1.png and v1-switched.png)
     Every section of the note has a heading with a small worded "Always show" switch. On: the section sits in the Guide
     part, under SAY / ASK / LOOK FOR, with its switch (on) so it can be turned off there. Off: it sits in its group in
     More help. More help has four tinted groups (Teach it, Watch and check, Access, Class and tools); a group names the
     sections moved up ("In Guide above: ..."). The lines of "This part of the lesson" join Watch for, If stuck and For the
     class with small "This part" / "This problem" tags; Tools lists only tools not in Best tools; a section with nothing
     for this problem is left out. The nodes of the note are moved (not copied: every button stays wired) and put back
     before each render (UNDO). One setting per section, per device: localStorage awsajPlayer:guideShow:<key> = on / off
     (missing = the default). */
  const GRP = [['teach', 'Teach it'], ['check', 'Watch and check'], ['access', 'Access'], ['cls', 'Class and tools']];
  // [key, name, group]
  const SECS = [
    ['best', 'Best tools', 'cls'],
    ['point', 'The Essential Point', 'teach'], ['say', 'Teacher words', 'teach'], ['steps', 'Steps', 'teach'], ['students', 'Students say', 'teach'],
    ['watch', 'Watch for', 'check'], ['stuck', 'If stuck', 'check'],
    ['ell', 'ELL access', 'access'], ['tier2', 'Tier 2-3 access', 'access'], ['np', 'No writing access', 'access'], ['cv', 'Concrete/visual', 'access'],
    ['stu', 'For the class', 'cls'], ['tools', 'Tools', 'cls']];
  const SEC = k => SECS.find(s => s[0] === k);
  // the supports: in A+ they go to the Support tab (supHost), not the Guide
  const SUPK = ['ell', 'tier2', 'np', 'cv', 'stuck'];
  const supHost = () => document.querySelector('#apSupport .doc');
  const inSup = k => SUPK.includes(k) && !!supHost();
  // the order in the Guide part (Best tools is above the card)
  const UP_ORDER = ['ell', 'tier2', 'np', 'cv', 'point', 'say', 'steps', 'students', 'watch', 'stuck', 'stu', 'tools'];
  // the order in More help, by group
  const MORE_ORDER = { teach: ['point', 'say', 'steps', 'students'], check: ['watch', 'stuck'], access: ['ell', 'tier2', 'np', 'cv'], cls: ['stu', 'tools', 'best'] };
  const SHOW_K = 'awsajPlayer:guideShow:', MIG_K = 'awsajPlayer:guideShowFrom';
  const EARLY = /^(PK|PK4|K|G1|G2)$/i.test(String((window.LESSON || {}).grade || ''));
  // the defaults match what showed before: Best tools, the ELL and Tier 2-3 lines (Supports); PK4 to G2 Concrete/visual
  const DEF = { best: true, ell: true, tier2: true, cv: EARLY };
  // Best tools is always in the Guide, at its top (Tim 14 Dec: "it should always stay at the top of the guide"): no switch
  const showOn = k => { if (k === 'best') return true; const v = LS.get(SHOW_K + k, null); return v === 'on' ? true : v === 'off' ? false : !!DEF[k]; };
  // the old settings (awsajPlayer:guidePins, awsajPlayer:npSwitch, awsajPlayer:cvGuide) move into the new ones, once
  (function migrate() {
    if (LS.get(MIG_K, null)) return;
    const OLD = 'awsajPlayer:guidePins';
    let pins = []; try { const v = JSON.parse(LS.get(OLD, '[]')); if (Array.isArray(v)) pins = v; } catch (e) { }
    if (LS.get('awsajPlayer:cvGuide', null) === 'off') LS.set(SHOW_K + 'cv', 'off');
    if (LS.get('awsajPlayer:npSwitch', null) === 'on') LS.set(SHOW_K + 'np', 'on');
    pins.forEach(k => { if (k === 'sups') { LS.set(SHOW_K + 'cv', 'on'); LS.set(SHOW_K + 'stuck', 'on'); }
      else if (SEC(k)) LS.set(SHOW_K + k, 'on'); });
    [OLD, 'awsajPlayer:npSwitch', 'awsajPlayer:cvGuide'].forEach(k => LS.set(k, null));
    LS.set(MIG_K, '2');
  })();

  /* ---------- moving the note's nodes into the sections, and back ---------- */
  let UNDO = [], mo = null;
  function restore() { const u = UNDO; UNDO = []; for (let i = u.length - 1; i >= 0; i--) { try { u[i](); } catch (e) { } } }
  function mv(node, to) {
    if (!node || !to) return;
    if (node.parentNode) { const ph = document.createComment('g3'); node.before(ph); UNDO.push(() => { if (ph.parentNode) ph.replaceWith(node); else node.remove(); }); }
    to.appendChild(node);
  }
  function addCls(el, c) { if (!el || el.classList.contains(c)) return; el.classList.add(c); UNDO.push(() => el.classList.remove(c)); }
  function unhide(el) { if (!el || !el.hidden) return; el.hidden = false; UNDO.push(() => { el.hidden = true; }); }

  /* ---------- what each section holds for this problem: { key: [{ els, tag, unhide }] } ---------- */
  const PROB = 'This problem', PART = 'This part';
  function collect(gb, h) {
    const C = {}; SECS.forEach(s => { C[s[0]] = []; });
    const add = (k, els, tag, o) => { els = els.filter(Boolean); if (els.length) C[k].push(Object.assign({ els, tag }, o || {})); };
    const isNp = c => c.matches('.gnopencil, .np-strip');
    function card(d, tag) {                       // the Concrete/visual support card, part by part (its h5 headings)
      let k = 'cv', cur = null;
      [...d.children].forEach(c => {
        if (c.tagName === 'SUMMARY') return;
        if (c.matches('.gtools, .gstool')) return add('tools', [c], tag);
        if (isNp(c)) return add('np', [c], tag);
        if (c.tagName === 'H5') {
          const t = txt(c); k = /teacher words/i.test(t) ? 'say' : /more ideas|if stuck/i.test(t) ? 'stuck' : 'cv';
          cur = { els: [c], tag, hideHead: k !== 'cv' }; C[k].push(cur); return;
        }
        if (cur) cur.els.push(c); else add('cv', [c], tag);
      });
    }
    function blk(b, tag) {                        // a block of plain notes (.gblk .gbh .gbl .gsub)
      const kind = (b.className.match(/\bk-(\w+)/) || [])[1], label = txt(b.querySelector(':scope > .gbh'));
      [...b.children].forEach(g => {
        if (g.matches('.gbh')) return;
        const sub = txt(g.querySelector('.gsub')).replace(/:\s*$/, '');
        let k = 'stu', t = tag, o = {};
        if (kind === 'stu') k = 'stu';
        else if (kind === 'pt') k = 'point';
        else if (kind === 'do') { if (/^if stuck/i.test(sub)) { k = 'stuck'; o.hideSub = true; } else if (/no.?pencil|no writing/i.test(sub)) k = 'np'; else k = 'steps'; }
        else if (kind === 'say') k = /students/i.test(sub) ? 'students' : 'say';
        else if (kind === 'watch') k = 'watch';
        else if (kind === 'acc') k = /tier|sped/i.test(sub) ? 'tier2' : 'ell';
        else if (/key words|teach \d+ words/i.test(label)) { k = 'ell'; t = label; }      // support wording (Tim, 14 Dec): with ELL
        else if (/skip if overloaded/i.test(label)) { k = 'tier2'; t = label; }            // and with Tier 2-3
        else { k = 'stu'; t = label || tag; }           // other notes (Partner talk, Teaching route, ...): For the class, named
        add(k, [g], t, o);
      });
    }
    function tws(c, tag) {                         // nav.js teacher script
      [...c.children].forEach(x => {
        if (x.matches('.tws-chips')) return;
        if (x.matches('.tws-pt')) return add('point', [x], tag);
        if (x.matches('.tws-more, .tws-moreb')) return add('steps', [x], tag);
        if (x.matches('.tws-stu')) return add('stu', [x], tag);
        if (x.matches('.tws-pan')) return add('stu', [x], tag, { unhide: true });
        if (x.matches('.tws-line')) {
          const k = x.querySelector('.tws-say, .tws-tell') ? 'say' : x.querySelector('.tws-st') ? 'students' : x.querySelector('.tws-do') ? 'steps' : x.matches('.tws-wl') ? 'watch' : 'stu';
          return add(k, [x], tag);
        }
        if (txt(x)) add('stu', [x], tag);
      });
    }
    function gsi(g, tag) {                         // one item of the supports section (nav.js .gsi)
      const k = g.dataset.si;
      [...g.children].forEach(c => {
        if (c.matches('.gsih')) return;
        if (isNp(c)) return add('np', [c], tag);
        if (c.matches('details.gsupport')) return card(c, tag);
        if (k === 'ell' || k === 'tier2' || k === 'np' || k === 'stuck') return add(k, [c], tag, { pre: k === 'tier2' });
        if (k === 'cv') return add('cv', [c], tag);
        add('stu', [c], tag);
      });
    }
    function note(host, tag) {
      [...host.children].forEach(c => {
        if (c.matches('.gph, .gqh, .gsupstrip, .gbest, .gq, script, style, template')) return;
        if (c.matches('.tws')) return tws(c, tag);
        if (c.matches('details.gsplit')) return c.querySelectorAll(':scope > .gsup-body > .gsi').forEach(g => gsi(g, tag));
        if (c.matches('.gtools')) return add('tools', [c], tag);
        if (c.matches('details.gsupport')) return card(c, tag);
        if (isNp(c)) return add('np', [c], tag);
        if (c.matches('.gblk')) return blk(c, tag);
        if (txt(c)) add('stu', [c], tag);
      });
    }
    if (h) note(h.host, PROB);
    gb.querySelectorAll(':scope > .glesson').forEach(l => [...l.children].forEach(c => c.matches('.gblk') ? blk(c, 'The lesson') : add('stu', [c], 'The lesson')));
    gb.querySelectorAll(':scope > .gpart').forEach(p => {
      const g = txt(p.querySelector(':scope > .gph')), tag = /^this part/i.test(g) ? PART : g || PART;
      note(p, tag);
    });
    return C;
  }
  const norm = s => String(s || '').toLowerCase().replace(/[^a-z0-9]/g, '');
  const bestTop = () => document.querySelector('#guide > .gbest-top, #guideBody > .gbest-top');
  // a tool's name without the small line that tells two of the same tool apart (player.js TELL)
  const toolName = b => { if (!b.querySelector('.gbtell')) return txt(b); const c = b.cloneNode(true); c.querySelectorAll('.gbtell').forEach(x => x.remove()); return txt(c); };
  const bestNames = () => { const t = bestTop(); return t ? [...t.querySelectorAll('.gbb:not(.gbecho):not(.g3xt)')].map(b => toolName(b.querySelector('.gbt') || b).replace(/^\d+\s*/, '')).filter(Boolean) : []; };

  /* ---------- Your groups (ELL, Tier 2-3): which group lines go up with "Always show" ---------- */
  const GROUPS = [['ell', 'ELL', 'ELL access'], ['tier23', 'Tier 2-3', 'Tier 2-3 access']];
  const GRP_OF = { ell: 'ell', tier2: 'tier23' };
  function groups() {
    let c = null; try { c = JSON.parse(LS.get('awsaj_class', 'null')); } catch (e) { }
    const g = c && Array.isArray(c.groups) ? c.groups.filter(x => GROUPS.some(G => G[0] === x)) : [];
    return g.length ? g : GROUPS.map(G => G[0]);
  }
  function setGroups(list) {
    let c = null; try { c = JSON.parse(LS.get('awsaj_class', 'null')); } catch (e) { }
    if (!c || typeof c !== 'object' || Array.isArray(c)) c = {};
    c.groups = list; LS.set('awsaj_class', JSON.stringify(c));             // only .groups changes; every other field stays
    try { window.dispatchEvent(new Event('awsaj-class')); } catch (e) { }
  }
  // Show answer turned on or off (button, A key): the Students say card fills in or goes back to blanks
  let ssOn = null, ssAns = null;           // set on the first check, so a first click (the groups picker) does not redraw the card
  const ssCheck = () => setTimeout(() => { const S = window.AwsajStems, a = !!(S && S.ansShown && S.ansShown()), o = !!(S && S.say && S.say()); if (ssOn === null) { ssOn = o; ssAns = a; return; } if (a !== ssAns || o !== ssOn) { const so = o !== ssOn; ssAns = a; ssOn = o; if (so || ssShown || a) sched(); } }, 60);
  document.addEventListener('click', ssCheck, true); document.addEventListener('keyup', ssCheck);
  window.addEventListener('awsaj-class', () => sched());                   // Class setup (home page) or another tab changed it
  window.addEventListener('storage', e => { if (e.key === 'awsaj_class' || String(e.key || '').startsWith(SHOW_K)) { syncSettings(); sched(); } });
  // a section is up (in the Guide part) when its switch is on; ELL / Tier 2-3 also need their group chosen
  const isUp = k => showOn(k) && (!GRP_OF[k] || groups().includes(GRP_OF[k]));
  let groupPick = false;
  function setShow(k, on) {
    if (!SEC(k)) return;
    LS.set(SHOW_K + k, on ? 'on' : 'off');
    if (on && GRP_OF[k] && !groups().includes(GRP_OF[k])) { setGroups(groups().concat(GRP_OF[k])); }
    syncSettings(); render();
  }
  const npOn = () => showOn('np'), setNp = on => setShow('np', on);
  const cvOn = () => showOn('cv'), setCv = on => setShow('cv', on);

  // the worded switch in a section heading (no tooltip; its words and aria-label say what it does)
  const swHtml = (k, on) => `<button type="button" class="g3as" role="switch" data-sec="${k}" aria-checked="${on}" aria-label="Always show ${esc(SEC(k)[1])} in the Guide"><span class="g3as-t">Always show</span><span class="g3as-k" aria-hidden="true"></span></button>`;
  function secEl(k, up, tagsOn) {
    const s = document.createElement('div'); s.className = `g3sec g3sec-${k} g3c-${SEC(k)[2]}`; s.dataset.sec = k;
    const g = GRP.find(x => x[0] === SEC(k)[2]);
    s.innerHTML = `<div class="g3sech"><span class="g3secn" role="heading" aria-level="4">${up && k !== 'best' ? '<i class="g3dot2" aria-hidden="true"></i>' : ''}${esc(SEC(k)[1])}</span>` +
      (up && k !== 'best' ? `<span class="g3gtag">${esc(g[1])}</span>` : '') + (k === 'best' ? '' : swHtml(k, up)) + '</div><div class="g3secb"></div>';
    return s;
  }
  // The ELL box shows the Class echo script the way the strip does (Tim, 22 Dec: the box printed the raw script, "I draw [4]
  // worms"): the key idea line, then the answer line, answers always filled in, bold blue. The note's own line stays in the
  // page (hidden), so stems.js and the Teacher words still read it. null: a line with no script (a teacher tip)
  function echoLine(e) {
    const SS = window.AwsajStems; if (!SS || !SS.sayOf || !SS.sayHtml) return null;
    const m = txt(e).match(/^(?:ELL access:?\s*)?(?:Students say|Frame):\s*[“"]([^”"]+)[”"]\s*([\s\S]*)$/); if (!m) return null;
    const [idea, ans] = SS.sayHtml(m[1], true).split('<br>'), c = document.createElement('div'); c.className = 'g3echo';
    c.innerHTML = `<b class="g3echo-k">Class echo</b><p>${idea}</p>` + (ans ? `<p>${ans}</p>` : '') +
      (m[2].trim() ? `<p class="g3echo-t"><b>Teacher:</b> ${esc(m[2].trim())}</p>` : '');
    return c;
  }
  // put a section's items in its body; false when it has nothing to show
  function fill(k, body, items, best) {
    const seenT = new Set();                       // nothing listed twice: a line the section already holds is left out
    const bare = e => { const c = e.cloneNode(true); if (c.querySelectorAll) c.querySelectorAll('.tws-stuh, .tws-pl, .tws-wh, .gsub, .gtl').forEach(x => x.remove()); return txt(c); };
    items = items.filter(it => { const t = norm(it.els.map(bare).join(' ')); if (t.length > 8 && seenT.has(t)) return false; seenT.add(t); return true; });
    const tagsOn = items.some(it => it.tag !== PROB);
    let wrap = null, wt = null;
    items.forEach(it => {
      if (!wrap || it.tag !== wt) { wrap = document.createElement('div'); wrap.className = 'g3it'; wt = it.tag;
        if (tagsOn) wrap.innerHTML = `<span class="g3tag">${esc(it.tag)}</span>`; body.appendChild(wrap); }
      it.els.forEach(e => {
        mv(e, wrap);
        if (it.unhide) unhide(e);
        if (it.hideHead && e.tagName === 'H5') addCls(e, 'g3hid');
        if (it.hideSub) e.querySelectorAll('.gsub').forEach(x => addCls(x, 'g3hid'));
        if (k === 'ell') { const c = echoLine(e); if (c) { addCls(e, 'g3hid'); wrap.appendChild(c); } }
        if (it.pre) { const b = e.querySelector(':scope > b:first-child'); if (b && /^tier 2-3 access:?$/i.test(txt(b))) addCls(b, 'g3hid'); }
      });
    });
    if (k === 'tools') {                           // only tools that are not in Best tools, each once
      const seen = new Set(best.concat(P.offNow ? P.offNow().map(o => o.name) : []).map(norm)), dup = [];      // (a tool the check took off does not come back here)
      // a tool the check took off leaves the row too (player.js extraOff; it stays in the Tools drawer); the check itself sees every set-up of a tool
      body.querySelectorAll('.gtb, .gbb').forEach(b => { let n = norm(toolName(b));
        if (P.extraOff && P.extraOff(b._cfg)) { addCls(b, 'g3hid'); return; }
        if (window.AWSAJ_ALL_TOOLS && b._cfg && !best.some(x => norm(x) === n)) n += JSON.stringify(b._cfg);
        if (seen.has(n)) { addCls(b, 'g3hid'); const nm = txt(b).replace(/^[^A-Za-z0-9]+/, ''); if (best.some(x => norm(x) === n) && !dup.includes(nm)) dup.push(nm); } else seen.add(n); });
      body.querySelectorAll('.gtools, .gstool').forEach(g => { if (![...g.querySelectorAll('.gtb, .gbb')].some(b => !b.classList.contains('g3hid'))) addCls(g, 'g3hid'); });
      const live = [...body.querySelectorAll('.gtb, .gbb')].filter(b => !b.closest('.g3hid'));
      if (!live.length) return false;
      if (dup.length) body.insertAdjacentHTML('beforeend', `<p class="g3note">${esc(dup.join(', '))} ${dup.length > 1 ? 'are' : 'is'} in Best tools.</p>`);
      return true;
    }
    if (k === 'np') return items.length > 0;
    return items.some(it => it.els.some(e => txt(e) || (e.querySelector && e.querySelector('button, img, svg, ol, ul'))));
  }
  // a line of the Guide as plain words: its tags out and its codes read, so "65 &gt; 25" is "65 > 25" (sayHtml writes the codes again)
  const plain = x => { const t = document.createElement('textarea'); t.innerHTML = String(x || '').replace(/<[^>]+>/g, ''); return t.value; };
  function supLines(h, k) {             // the problem's ELL or Tier 2-3 line (nav.js .gsi items, or plain .gblk.k-acc)
    const sel = k === 'ell' ? '.gsi-ell .gsit' : '.gsi-tier2 .gsit';
    let items = h ? [...h.host.querySelectorAll(sel)].map(e => e.innerHTML) : [];
    if (!items.length && h) items = own(h.host, '.gblk.k-acc .gbl').filter(g => (k === 'ell') === !/tier|sped/i.test(txt(g.querySelector('.gsub')))).map(g => { const c = g.cloneNode(true); c.querySelectorAll('.gsub').forEach(x => x.remove()); return c.innerHTML; });
    return items.map(x => x.replace(/^\s*<b>Tier 2-3 access:<\/b>\s*/, '').trim()).filter(Boolean);
  }
  let ssShown = '';                     // the Class echo sentence shown in the card (M5: the ELL access section keeps the note's own
                                        // ELL line, so the two parts still hold all the Guide D wording; before M5 the Supports line left)
  // Best tools in More help (switched off): the same buttons, each tap is the top row's button
  function bestCopy(body) {
    const t = bestTop(); if (!t) return false;
    const row = document.createElement('div'); row.className = 'gbrow g3bestc';
    [...t.querySelectorAll('.gbb')].forEach(b => { const c = b.cloneNode(true); c.removeAttribute('id'); c.removeAttribute('title');
      c.onclick = e => { e.preventDefault(); e.stopPropagation(); b.click(); }; row.appendChild(c); });
    if (!row.children.length) return false;
    body.appendChild(row); return true;
  }

  function target(gb) {
    if (/back to this slide/i.test(txt($('gWhole')))) return null;
    const sl = slideMode() && N().cur ? (P.slides || [])[N().cur()] : null;
    return sl && sl.dataset.sec === 'Title' ? null : hostOf(gb);           // the title slide: the lesson snapshot as before
  }

  /* ---------- A+: one Teach it box (Tim, 15 Dec; mockups /mnt/project-files/teach-it/mockups/, option B) ----------
     Guide, top to bottom: Best tools (with the tools that are not in it after Class echo), then Teach it, always open and with
     no switches: This problem + The Essential Point, Say (+ Teacher words, Students say), Ask, Steps, Look for · Watch for (a Watch for
     mistake that repeats the Look for mistake shows once, its Say under the ✗), Class echo. Class and tools is split up:
     This problem goes to Teach it, Tools to the Best tools row, Prerequisite check to Support (Access, Ready check), the lesson's
     notes (Teaching route, Student sheet, ...) to This lesson under Teach it. No wording is left out. */
  const PRE = /prerequisite/i;
  const words = t => norm2(t).split(' ').filter(w => w.length > 1);
  const norm2 = t => String(t || '').toLowerCase().replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim();
  // the same mistake: every word of the shorter one is in the longer one ("Saying True (3 sides)" / "Saying True because it has 3 sides")
  const sameMis = (a, b) => { const A = words(a), B = words(b); if (!A.length || !B.length) return false;
    const [S, Lg] = A.length <= B.length ? [A, new Set(B)] : [B, new Set(A)]; return S.every(w => Lg.has(w)); };
  function sub(name, cls) { const d = document.createElement('div'); d.className = 'g3tsub' + (cls ? ' ' + cls : '');
    d.innerHTML = `<small class="g3tsh">${esc(name)}</small><div class="g3secb"></div>`; return d; }
  // the other tools as buttons after Class echo, numbered on; each tap is the tool's own button (kept, hidden, in `more`)
  function joinTools(top, more) {
    const row = top.querySelector('.gbrow'); if (!row) return false;
    const src = [...more.querySelectorAll('.gtb, .gbb')].filter(b => !b.closest('.g3hid')); if (!src.length) return false;
    const np = row.querySelector('.gbnp');
    src.forEach(b => {
      const c = document.createElement('button'), role = (b.closest('.gstool') || { dataset: {} }).dataset.role, off = b.classList.contains('planned');
      const name = b.querySelector('.gbt') || b, copy = name.cloneNode(true); copy.querySelectorAll('.gbsub, .gbn, .gbs').forEach(x => x.remove());
      const hand = role ? (role === 'visual' ? ['👁', 'Visual tool'] : ['✋', 'Concrete tool']) : null;
      c.type = 'button'; c.className = 'g3own gbb g3xt' + (off ? ' planned' : ''); if (b.dataset.k) c.dataset.k = b.dataset.k; c._cfg = b._cfg;
      c.innerHTML = '<span class="gbn"></span>' + (hand ? `<span class="g3xh" role="img" aria-label="${hand[1]}">${hand[0]}</span>` : '') + `<span class="gbt">${esc(txt(copy))}</span>` + (off ? '<span class="gbs">coming soon</span>' : '');
      if (b.title) c.title = b.title;
      c.onclick = e => { e.preventDefault(); e.stopPropagation();
        const old = top.querySelector('.gbpop'); if (old) { old.remove(); if (off && old.dataset.k === c.dataset.k) return; }
        b.click(); const pop = more.querySelector('.gbpop'); if (pop) top.appendChild(pop); };       // "coming soon" note: under the row
      np ? row.insertBefore(c, np) : row.appendChild(c);
    });
    const S = window.AwsajStems; if (S && S.numTools) S.numTools(row);
    return true;
  }
  function teachFill(card, C, best, top, bestUp, L) {
    const q = x => card.querySelector(x);
    // This problem (from For the class) and The Essential Point
    const idea = q('.g3idea'), probStu = C.stu.filter(it => it.tag === PROB);
    [['This problem', probStu, 'stu'], ['The Essential Point', C.point, 'point']].forEach(([n, items, k]) => {
      const d = sub(n, 'g3t-' + k); if (fill(k, d.lastChild, items, best)) idea.appendChild(d); });
    if (!idea.children.length) idea.remove();
    // Say + Teacher words + Students say (one box, Say big on top)
    let say = q('.g3-say');
    // on the exit ticket the teacher words hold the answer: they are for after the tickets are in
    const sl = slideMode() && N().cur ? (P.slides || [])[N().cur()] : null, exit = !!sl && sl.dataset.sec === 'Exit' && !answersSlide(sl);
    // a support card often repeats the note's own teacher words: the same line shows once (23 Dec)
    const said = new Set([txt(say && say.querySelector(':scope > p')).replace(/\s+/g, ' ').trim()].filter(Boolean)), once = C.say.filter(it => {
      const t = it.els.filter(e => e.tagName !== 'H5').map(txt).join(' ').replace(/\s+/g, ' ').replace(/^[^\w“"]*(?:tell students:\s*)?/i, '').trim(); if (!t) return true;   // (without the 💬 or "Tell students:")
      if (said.has(t)) return false; said.add(t); return true; });
    [[exit ? 'After the exit ticket' : 'Teacher words', once, 'say'], ['Students say', C.students, 'students']].forEach(([n, items, k]) => {
      if (!items.length) return;
      if (!say) { say = document.createElement('div'); say.className = 'g3l g3-say'; say.innerHTML = '<span class="g3k">Say</span>'; idea.isConnected ? idea.after(say) : q('.g3th').after(say); }
      const d = sub(n, 'g3t-' + k); if (fill(k, d.lastChild, items, best)) say.appendChild(d); });
    // Steps: the step bar and the note's steps
    const ss = q('.g3stepsec');
    if (!fill('steps', ss.querySelector(':scope > .g3secb'), C.steps, best)) ss.querySelector(':scope > .g3secb').remove();
    else if (ss.querySelector('.g3steps')) {   // the dots count the steps on screen, the list is what the teacher does: two counts, so the list has its own name (audit 09-01)
      const w = document.createElement('small'); w.className = 'g3tsh g3doh'; w.textContent = 'What you do'; ss.querySelector(':scope > .g3secb').before(w); }
    if (!ss.querySelector('.g3steps, .g3secb')) ss.remove();
    // Look for · Watch for
    const look = q('.g3-look'), no = L.no || '';
    let fix = '';
    const watch = C.watch.map(it => {
      if (it.tag !== PROB || !no) return it;
      const els = it.els.filter(e => { const wt = e.querySelector && e.querySelector('.tws-wt'); if (!wt) return true;
        const c = wt.cloneNode(true); c.querySelectorAll('.tws-wh').forEach(x => x.remove());
        const parts = c.innerHTML.split(/<br\s*\/?>/i), mis = parts[0].replace(/<[^>]+>/g, ' ');
        if (!sameMis(mis, no)) return true;
        const rest = parts.slice(1).join(' ').replace(/<b class="rs">Say:<\/b>\s*/i, '').trim();
        if (rest) fix += `<p class="g3fix"><b>Say:</b> ${rest}</p>`;
        mv(e, document.createElement('div'));        // shown once: its mistake is the ✗ line (put back on the next render)
        return false; });
      return els.length ? Object.assign({}, it, { els }) : null; }).filter(Boolean);
    if (fix) { const n = look.querySelector('.g3no'); (n || look.lastElementChild).insertAdjacentHTML('afterend', fix); }
    const hasLook = !!look.querySelector('.g3ok, .g3no');
    if (watch.length) { const d = sub('Watch for', 'g3t-watch'); if (fill('watch', d.lastChild, watch, best)) { look.appendChild(d); if (!hasLook) d.querySelector('.g3tsh').remove(); } }
    const k = look.querySelector('.g3k');
    if (k) k.textContent = hasLook && look.querySelector('.g3tsub, .g3fix') ? 'Look for · Watch for' : hasLook ? 'Look for' : 'Watch for';
    if (!look.querySelector('.g3ok, .g3no, .g3tsub, .g3fix')) look.remove();
    // Tools not in Best tools join the Best tools row (one box only, Tim 22 Dec); with no row on top they keep a box of their own
    const more = document.createElement('div'); more.className = 'g3own g3moretools';
    more.innerHTML = '<b class="g3mth">More tools:</b><div class="g3secb"></div>';
    const okT = fill('tools', more.lastChild, C.tools, best), okB = !bestUp && bestCopy(more.lastChild);
    if (okT || okB) { more.firstChild.textContent = okB && !okT ? 'Best tools:' : top ? 'More tools:' : 'Tools:'; card.before(more); }
    if (okT && bestUp && joinTools(top, more)) more.classList.add('g3joined');
    // This lesson (Tim, 15 Dec): the part's notes (Teaching route, Student sheet, Partner talk, ...) under Teach it
    const les = C.stu.filter(it => it.tag !== PROB && !PRE.test(it.tag));
    if (les.length) { const b = document.createElement('div'); b.className = 'g3own g3grpbox g3c-cls g3lesson'; b.setAttribute('role', 'group'); b.setAttribute('aria-label', 'This lesson');
      b.innerHTML = '<div class="g3gh2" role="heading" aria-level="3">This lesson</div><div class="g3sec g3sec-stu g3c-cls"><div class="g3secb"></div></div>';
      if (fill('stu', b.querySelector('.g3secb'), les, best)) card.after(b); }
  }
  /* ---------- the Support tab (A+): Your groups, then each support for the problem on screen, no switches ---------- */
  const SUP_ORDER = ['ell', 'tier2', 'np', 'cv', 'stuck'];
  function supHead(label) {
    const d = document.createElement('div'); d.className = 'g3own g3suph';
    d.innerHTML = `<span class="g3pn" role="heading" aria-level="3">Support</span><small>Always open</small>` + (label ? `<span class="g3sup-lab">${esc(label)}</span>` : '') +
      `<button type="button" class="g3supfb" title="Feedback on the Support tab: tell us what is wrong or what you need"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"/></svg>Feedback</button>`;
    // Feedback on the Support tab (Tim 18 Dec: every new panel has feedback): the player's Feedback box, part "Support"
    d.querySelector('.g3supfb').onclick = e => { e.stopPropagation(); const P = window.AwsajPlayer; if (P && P.feedback) P.feedback({ part: 'Support' + (label ? ' · ' + label : '') }); };
    return d;
  }
  function supBadge(n) {
    const t = document.querySelector('.ap-tab[data-id="support"]'); if (!t) return;
    let b = t.querySelector('.tbadge'); if (!b) { b = document.createElement('span'); b.className = 'tbadge'; b.setAttribute('aria-hidden', 'true'); t.appendChild(b); }
    b.textContent = n || ''; b.hidden = !n; t.classList.toggle('has-sup', !!n);
    t.setAttribute('aria-label', 'Support' + (n ? `: ${n} for this problem` : ''));
  }
  function supEmpty(h) {
    const SUP = supHost(); if (!SUP) return;
    SUP.innerHTML = ''; SUP.appendChild(supHead(''));
    SUP.insertAdjacentHTML('beforeend', `<p class="g3sup-none">${h ? 'This slide has no supports.' : 'Go to a problem (tap it, or use the arrows) to see its supports.'}</p>`);
    supBadge(0);
  }
  // mat: the problem's Materials line, only here, right above Concrete/visual (Tim, 27 Dec: "put just in the support", "above concrete")
  function supFill(SUP, C, best, label, mat) {
    // Tim, 15 Dec: shaded groups like the Guide's (green Access, purple This lesson); Concrete/visual first; no Your groups
    // line (ELL and Tier 2-3 both always show here); Prerequisite check and the lesson's notes come from For the class
    SUP.innerHTML = ''; SUP.appendChild(supHead(label));
    let n = 0;
    const box = (g, name) => { const b = document.createElement('div'); b.className = `g3grpbox g3c-${g} g3supgrp`; b.setAttribute('role', 'group'); b.setAttribute('aria-label', name);
      b.innerHTML = `<div class="g3gh2" role="heading" aria-level="4">${esc(name)}</div>`; return b; };
    const sec = (k, name, g) => { const s = document.createElement('div'); s.className = `g3sec g3sec-${k} g3c-${g} g3supsec`; s.dataset.sec = k;
      s.innerHTML = `<div class="g3sech"><span class="g3secn" role="heading" aria-level="5">${esc(name)}</span></div><div class="g3secb"></div>`; return s; };
    const pre = C.stu.filter(it => it.tag !== PROB && PRE.test(it.tag));
    const acc = box('access', 'Access');
    if (mat) acc.insertAdjacentHTML('beforeend', `<p class="g3mat"><b>Materials:</b> ${esc(mat)}</p>`);
    [['cv', 'Concrete/visual', C.cv], ['pre', 'Ready check (prerequisite)', pre], ['ell', 'ELL access', C.ell], ['tier2', 'Tier 2-3 access', C.tier2],
      ['np', 'No writing access', C.np], ['stuck', 'If stuck', C.stuck]].forEach(([k, name, items]) => {
      const s = sec(k, name, 'access'); if (fill(k === 'pre' ? 'stu' : k, s.lastChild, items, best)) { acc.appendChild(s); n++; } });
    if (acc.children.length > 1) SUP.appendChild(acc);
    if (!n && !mat) SUP.insertAdjacentHTML('beforeend', '<p class="g3sup-none">This problem has no supports yet.</p>');
    if (window.AwsajTensFirst) window.AwsajTensFirst.add(SUP);      // "Say the tens first", at the top of ELL access (tensfirst.js)
    supBadge(n);
  }
  /* ---------- A+: Must say | Full guide (Tim, 25 Dec; mockup /mnt/project-files/site-audit-25dec/mockups/09-guide-must-say.png)
     Must say (the first view for every teacher): Show me, Class echo, Best tools, Say, Ask, Look for, the Class echo words and one common mistake, about 60 words at most without the echo, so it
     fits with no scrolling. Full guide: everything as before (nothing is taken out). The choice is remembered on this
     device: localStorage awsajPlayer:guideView = "full"; missing = Must say. Slides + PDF (Both) keeps its own small Guide. */
  const VIEW_K = 'awsajPlayer:guideView', MUST_MAX = 60;
  const isMust = () => !!supHost() && LS.get(VIEW_K, '') !== 'full';
  function setView(v) {
    LS.set(VIEW_K, v === 'full' ? 'full' : null);
    if (isMust() && (SG.stage >= 0 || SG.live)) SG.k = SG.stage;           // back to the short view: on the step on screen
    lastWhere = ''; render();
  }
  const count = t => (String(t || '').match(/[^\s·]+/g) || []).filter(w => /[\p{L}\p{N}]/u.test(w)).length;
  // whole sentences only, as many as fit in n words (always the first one)
  function firstOf(t, n) {
    const S = String(t || '').split(/(?<=[.!?])\s+(?=[A-Z0-9“"(])/); let o = S[0] || '';
    for (let i = 1; i < S.length && count(o + ' ' + S[i]) <= n; i++) o += ' ' + S[i];
    return o;
  }
  // the note's words for the slide's mistake: "Writing 4 (counted bottles)" goes with "Writes 4 L, counting the bottles" (half
  // of its numbers and words or more); a different mistake is left out, so the words always answer the mistake above them
  const VERB = /^(writ|say|circl|pick|draw|put|giv|the|and|for|they|not|too)$/;
  const stems = t => new Set((String(t || '').toLowerCase().replace(/(\d),(?=\d{3})/g, '$1').match(/\d+(?:[./]\d+)?|[a-z]{3,}/g) || [])
    .map(w => /\d/.test(w) ? w : w.replace(/(ing|ed|es|s|e)$/, '')).filter(w => !VERB.test(w)));
  const fits = (mis, no) => { if (sameMis(mis, no)) return true; const A = [...stems(mis)], B = stems(no); return A.length > 0 && A.filter(w => B.has(w)).length * 2 >= A.length; };
  // the short view's lines: the same Say, Ask and Look for as the full guide; the mistake with what to say to it
  function mustLines(L, h) {
    const W = noteParts(h.host).watch.filter(w => w.mis), M = { say: L.say, ask: L.ask, ok: L.ok, no: L.no, fix: '', echo: mustEcho(h) };
    if (M.echo.length) M.ok = lookShort(M.ok, M.echo);
    const w = M.no ? W.find(x => x.say && fits(x.mis, M.no)) : L.step ? null : W[0];
    if (w) { if (!M.no) M.no = tidy(w.mis); M.fix = unq(tidy(w.say)); }
    const sl = slideMode() && N().cur ? (P.slides || [])[N().cur()] : null;
    const total = () => ['say', 'ask', 'ok', 'no', 'fix'].reduce((n, k) => n + count(M[k]), 0);
    // too long to read while teaching: the later sentences wait in Full guide, the longest line first
    for (const n of [20, 14, 9, 1]) for (const k of ['say', 'fix', 'no', 'ask', 'ok']) if (total() > MUST_MAX && count(M[k]) > n && !(k === 'ok' && / · /.test(M[k]))) M[k] = firstOf(M[k], n);   // (a list of answers stays whole)
    // an answers slide with long answers: they are on the slide
    if (total() > MUST_MAX && sl && answersSlide(sl)) M.ok = 'The answers are on this slide. Tap Show answer.';
    M.words = total(); return M;
  }
  // Class echo in the short view (Tim, 26 Dec: its words always show, with the answer, right after Look for): the script the
  // button puts on the board (stems.js), key idea line then answer line
  function mustEcho(h) {
    const SS = window.AwsajStems, q = SS && SS.sayOf && SS.sayHtml ? SS.sayOf(plain(supLines(h, 'ell')[0])) : '';
    return q ? SS.sayHtml(q, true).split('<br>').filter(Boolean) : [];
  }
  // Look for beside the echo: the sentences the echo already says are left out ("4 bags of 5. ... Sara has 20 dates." is
  // "Sara has 20 dates."), only from a line of 3 sentences or more whose last one
  // holds every answer of the echo; else the line stays whole (its parts are answers to check too). Yes and No stay
  function lookShort(ok, echo) {
    const S = String(ok || '').replace(/[“”]/g, '').split(/(?<=[.!?])\s+(?=[A-Z0-9])/); if (S.length < 3 || / · /.test(ok)) return ok;
    const d = document.createElement('div'); d.innerHTML = echo.join(' '); const said = stems(d.textContent.replace(/(\d)([a-z])/gi, '$1 $2')), last = S[S.length - 1], L1 = stems(last);
    const an = [...d.querySelectorAll('.st-ans')].flatMap(x => [...stems(x.textContent)]);
    if (!an.length || !an.every(a => L1.has(a))) return ok;
    const keep = S.filter((t, i) => { const W = [...stems(t)]; return i === S.length - 1 || /^(yes|no|true|false)\b/i.test(t) || W.filter(w => said.has(w)).length < W.length * .6; });
    return keep.length < S.length ? keep.join(' ') : ok;
  }
  function mustCard(L, h, lab) {
    const M = mustLines(L, h), bareSay = x => String(x || '').replace(/^Say:\s*["“'](.*)["”']\.?$/, '$1'), d = document.createElement('div'); d.className = 'g3own g3must'; if (M.say) M.say = bareSay(M.say);      // an assessment's words come as Say: "...", under the word Say already
    d.dataset.words = M.words;
    let first = true; const box = (c, name, body) => { const t = `<div class="g3l g3m-${c}"><span class="g3k">${name}</span>${first ? lab : ''}${body}</div>`; first = false; return t; };
    d.innerHTML = (L.stepLab ? `<div class="g3stepl" aria-live="polite">${esc(L.stepLab)}</div>` : '') +
      (M.say ? box('say', 'Say', `<p>“${frHtml(sayDec(M.say))}”</p>`) : '') +
      (M.ask ? box('ask', 'Ask', `<p>“${frHtml(M.ask)}”</p>`) : '') +
      (M.ok ? box('ok', 'Look for', `<p><span class="g3i" aria-label="right">✓</span>${frHtml(M.ok)}</p>`) : '') +
      (M.echo.length ? box('echo', 'Class echo', M.echo.map(x => `<p>${x}</p>`).join('')) : '') +
      (M.no ? box('no', 'Common mistake', `<p><span class="g3i" aria-label="mistake">✗</span>${frHtml(M.no)}</p>` + (M.fix ? `<p class="g3mfix"><b>Say:</b> “${frHtml(sayDec(M.fix))}”</p>` : '')) : '');
    return d;
  }
  /* The top of Must say (Tim, 26 Dec; mockups /mnt/project-files/must-say-tools/ and show-me/, choices A and B): two big buttons,
     Show me (gold) and Class echo (blue: it is not a tool), then Best tools as small buttons. Each one is a copy: a tap is a
     tap on the real button (the problem's Show me behind its +, probmenu.js; the full guide's Best tools row, player.js and
     stems.js). The real ones come and change later, so the copies follow them. Tools not built yet wait in Full guide. */
  let mustMO = null, mustIO = null, paneMO = null, mustFill = null;
  const PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>';
  // the Show me of the problem on screen (none when a slide has several problems and none is picked)
  function showMe() {
    const A = stepsApi(); let q = null; try { q = A && A.current && A.current(); } catch (e) { }
    return q ? document.querySelector(`.pm[data-q="${window.CSS.escape(q)}"] [data-pm="steps"]`) : null;
  }
  const stepsOpen = () => { try { return !!stepsApi().state().open; } catch (e) { return false; } };
  // while this Show me is in sight, the slide's own copy is hidden (probmenu.css); Guide closed: it is behind the + again
  const showSeen = v => { if (document.documentElement.classList.contains('g3-showme') !== v) document.documentElement.classList.toggle('g3-showme', v); };
  function mustTop(must, top) {
    if (mustMO) mustMO.disconnect(); if (mustIO) mustIO.disconnect(); mustMO = null;
    const two = document.createElement('div'), box = document.createElement('div'), row = document.createElement('div');
    two.className = 'g3m2'; box.className = 'g3mt'; row.className = 'g3mtr'; box.setAttribute('role', 'group'); box.setAttribute('aria-label', 'Best tools');
    box.innerHTML = '<div class="g3mth2"><i aria-hidden="true">★</i>Best tools</div>'; box.appendChild(row);
    must.prepend(two, box);
    // in sight: on the screen (not folded away) and on the Guide tab (the other tabs hide its pane, class "on")
    let near = false; const see = () => { const b = two.querySelector('.g3show'); showSeen(!!b && near && getComputedStyle(b).visibility === 'visible'); };
    mustIO = new IntersectionObserver(E => { near = E[E.length - 1].isIntersecting; see(); });
    const pane = must.closest('.appane');
    const put = (el, html, src) => {
      if (el._was === html) return; el._was = html;
      const at = [...el.children].indexOf(document.activeElement); el.innerHTML = html;
      [...el.children].forEach((c, i) => { c.onclick = e => { e.stopPropagation(); src()[i].click(); }; });
      if (at >= 0 && el.children[at]) el.children[at].focus({ preventScroll: true });
    };
    mustFill = () => {
      if (!must.isConnected) return;
      const all = top ? [...top.querySelectorAll('.gbb:not(.planned)')] : [], echo = all.find(b => b.classList.contains('gbecho')), tools = all.filter(b => b !== echo), sm = showMe(), open = !!sm && stepsOpen();
      const big = [sm && { click: () => { const A = stepsApi(); if (stepsOpen()) A.close(); else { const b = showMe(); if (b) b.click(); } } }, echo].filter(Boolean);
      put(two, (sm ? `<button type="button" class="g3show" aria-pressed="${open}" title="${esc(open ? 'Close Show me' : sm.title)}">${PLAY}<span>Show me</span></button>` : '') +
        (echo ? `<button type="button" class="g3echob" aria-pressed="${echo.getAttribute('aria-pressed') === 'true'}" title="${esc(echo.title)}">${(echo.querySelector('svg') || {}).outerHTML || ''}<span>Class echo</span></button>` : ''), () => big);
      put(row, tools.map((b, i) => { const n = (b.querySelector('.gbt') || b).cloneNode(true); const tell = txt(n.querySelector('.gbtell')); n.querySelectorAll('.gbsub').forEach(x => x.remove());
        const t = txt(n).trim(), ic = (/^[^\p{L}\p{N}]+/u.exec(t) || [''])[0];        // its little picture, then its name
        return `<button type="button" class="g3mtb" title="${esc(b.title || 'Open it with this problem')}"><span class="g3mtn">${i + 1}</span>${ic ? `<span class="g3mti" aria-hidden="true">${esc(ic)}</span>` : ''}<span>${esc(t.slice(ic.length).trim())}${tell ? `<small class="g3tell">${esc(tell)}</small>` : ''}</span></button>`; }).join(''), () => tools);
      row.dataset.n = tools.length;          // equal buttons that fill their rows (guide3.css; Tim, 26 Dec: "2x2, not one by itself")
      two.hidden = !big.length; box.hidden = !tools.length;
      // too long for the screen: a little closer together, so nothing scrolls away
      must.classList.remove('tight'); let sc = must.parentElement; while (sc && !/auto|scroll/.test(getComputedStyle(sc).overflowY)) sc = sc.parentElement;
      if (sc && sc.clientHeight && sc.scrollHeight > sc.clientHeight + 1) must.classList.add('tight');
      mustIO.disconnect(); const sb = two.querySelector('.g3show'); if (sb) mustIO.observe(sb); else showSeen(false);
    };
    mustFill();
    if (paneMO) paneMO.disconnect(); if (pane) { paneMO = new MutationObserver(() => requestAnimationFrame(see)); paneMO.observe(pane, { attributes: true, attributeFilter: ['class', 'style'] }); }
    if (top) { mustMO = new MutationObserver(mustFill); mustMO.observe(top, { childList: true, subtree: true, attributes: true, attributeFilter: ['class', 'aria-pressed'] }); }
    [300, 1200, 3000].forEach(t => { const f = mustFill; setTimeout(() => { if (f === mustFill) f(); }, t); });      // a sheet's Show me is made after its page
  }
  ['probsteps:ready', 'probsteps:step', 'probsteps:close'].forEach(n => window.addEventListener(n, () => setTimeout(() => { if (mustFill) mustFill(); }, 0)));
  document.addEventListener('click', e => { if (e.target.closest && e.target.closest('#lyFullG')) LS.set(VIEW_K, 'full'); }, true);   // "Open the full Guide" (Slides + PDF): on Full guide
  function viewBar(fb) {
    const d = document.createElement('div'), m = isMust(); d.className = 'g3own g3view';
    d.innerHTML = '<div class="g3vseg" role="group" aria-label="How much of the Guide to show">' +
      [['must', 'Must say', m], ['full', 'Full guide', !m]].map(([v, n, on]) => `<button type="button" data-view="${v}" aria-pressed="${on}">${n}</button>`).join('') + '</div>';
    d.querySelectorAll('[data-view]').forEach(b => b.onclick = e => { e.stopPropagation(); const v = b.dataset.view; if ((v === 'must') === isMust()) return;
      setView(v); const nb = document.querySelector(`#guide .g3view [data-view="${v}"]`); if (nb) nb.focus({ preventScroll: true }); });
    if (fb) { const c = fb.cloneNode(true); c.onclick = fb.onclick; d.appendChild(c); }        // Feedback stays in reach in the short view
    return d;
  }
  let lastWhere = '';
  const shapeTries = new WeakMap();
  // The card is built again on every step, and the panel is short for a moment: without this it jumps up (Tim, 24 Dec).
  // On the same problem the step arrows stay where they were on the screen, else (no arrows in view) the panel keeps its scroll.
  let held = null;
  const barTop = gb => { const b = gb.querySelector('.g3steps'); if (!b) return null;
    const r = b.getBoundingClientRect(), g = gb.getBoundingClientRect(); return r.height && r.bottom > g.top && r.top < g.bottom ? r.top - g.top : null; };
  function render() {
    const gb = $('guideBody'); if (!gb) return;
    const was = held || { top: gb.scrollTop, bar: barTop(gb), where: lastWhere }; held = null;
    draw();
    if (!gb.querySelector(':scope > .g3')) { if (gb.querySelector('.gblk')) held = was; return; }      // not shaped yet: the next draw puts it back
    if (was.where !== lastWhere) return;
    gb.scrollTop = was.top;
    const b = was.bar === null ? null : gb.querySelector('.g3steps');
    if (b) { const k = gb.offsetHeight ? gb.getBoundingClientRect().height / gb.offsetHeight || 1 : 1;       // the page zoom
      gb.scrollTop += (b.getBoundingClientRect().top - gb.getBoundingClientRect().top - was.bar) / k; }
  }
  function draw() {
    const gb = $('guideBody'), guide = $('guide'); if (!gb || !guide) return;
    const fk = document.activeElement && document.activeElement.closest && document.activeElement.closest('#guide .g3as') ? document.activeElement.dataset.sec : '';
    restore();
    document.querySelectorAll('#guide .g3own').forEach(x => x.remove());
    gb.querySelectorAll(':scope > .g3').forEach(x => x.remove());
    document.querySelectorAll('#guide .g3x').forEach(x => x.classList.remove('g3x'));
    gb.classList.remove('g3on', 'g3fold'); guide.classList.remove('g3act', 'g3mustv');
    const h = target(gb);
    // nav.js has not shaped this note into its teacher script yet (it runs on its own observer): let it, then come back,
    // so the sections get the shaped parts (a few tries, then the plain blocks are used)
    if (h && window.AwsajNav && !h.host.dataset.tws && (shapeTries.get(h.host) || 0) < 4 &&
      [...h.host.children].some(c => c.matches('.gblk.k-pt, .gblk.k-say, .gblk.k-watch, .gblk.k-acc, .gblk.k-stu, .gblk.k-do'))) {
      shapeTries.set(h.host, (shapeTries.get(h.host) || 0) + 1);
      const d = document.createElement('i'); d.hidden = true; gb.appendChild(d); d.remove();       // nav.js watches the guide's children
      setTimeout(sched, 40); if (mo) mo.takeRecords(); return;
    }
    const L0 = h && lines(h);
    if (h) stepsSync(); else { SG.q = null; SG.info = null; SG.k = -1; }
    const L = L0 && stepLines(L0), bar = L ? stepBar() : '';
    // the whole guide, the title slide, a note with nothing to show in the three lines: the guide as before
    if (!L || !(L.say || L.ask || L.ok || L.no || bar) || !guide.classList.contains('open')) { supEmpty(h); if (mo) mo.takeRecords(); return; }
    gb.classList.add('g3on'); guide.classList.add('g3act');
    const where = (N().cur ? N().cur() : '') + ':' + (P.pick ? P.pick() : '') + ':' + (N().mode ? N().mode() : '') + ':' + (SG.q || '');
    if (where !== lastWhere) { lastWhere = where; gb.scrollTop = 0; }       // a new slide or problem: the lines from the top
    const card = document.createElement('div'); card.className = 'g3';
    // while the steps play, the problem they are for (it may not be the one picked on the slide)
    const lp = h.multi && L.stepLab && SG.live && ((window.LESSON || {}).guideProblems || {})[SG.live.problem];
    const label = lp && lp.label ? lp.label : h.multi ? txt(h.host.querySelector('.gqh')).replace(/💬/g, '').trim() : '';
    // on a slide with several problems the picked one is named in the first box
    const lab = label ? `<span class="g3lab">${esc(label)}</span>` : '';
    const AP = !!supHost();                         // A+: the card is the one Teach it box (Tim, 15 Dec)
    const barH = (bar ? bar.replace('<!--opt-->', '') : '') + (bar && L.stepLab ? `<div class="g3stepl" aria-live="polite">${esc(L.stepLab)}</div>` : '');
    let html = AP ? '<div class="g3gh2 g3th" role="heading" aria-level="3">Teach it</div><div class="g3idea"></div>' : barH;
    let first = true; const tag = n => { const t = `<span class="g3k">${n}</span>` + (first ? lab : ''); first = false; return t; };
    // the problem's materials first, so they are out before the teacher starts it (A+: in the Support tab only, supFill)
    const mat = matOf(h, label), matH = mat ? `<p class="g3mat"><b>Materials:</b> ${esc(mat)}</p>` : '';
    if (!AP) html += matH;
    if (L.say) html += `<div class="g3l g3-say">${tag('Say')}<p>“${frHtml(sayDec(L.say))}”</p></div>`;
    if (L.ask) html += `<div class="g3l g3-ask">${tag('Ask')}<p>“${frHtml(L.ask)}”</p></div>`;
    if (AP) html += `<div class="g3sec g3c-teach g3stepsec"><div class="g3sech"><span class="g3secn" role="heading" aria-level="4">Steps</span></div>${barH}<div class="g3secb"></div></div>`;
    if (L.ok || L.no || AP) html += `<div class="g3l g3-look">${tag('Look for')}` +
      (L.ok ? `<p class="g3ok"><span class="g3i" aria-label="right">✓</span>${frHtml(L.ok)}</p>` : '') +
      (L.ok2 ? `<p class="g3ok g3ok2"><span class="g3i" aria-label="right">✓</span>${frHtml(L.ok2)}</p>` : '') +
      (L.no ? `<p class="g3no"><span class="g3i" aria-label="mistake">✗</span>${frHtml(L.no)}</p>` : '') + '</div>';
    // Students say (Tim, 11 Dec): in the PDF view the problem's ELL sentence sits here (on slides it is the strip,
    // stems.js), numbers bold blue; its answers stay blanks until Show answer.
    ssShown = '';
    const SS = window.AwsajStems;
    // Class echo (Tim, 11 Dec): it is on the slide (strip) or over the PDF (banner) by default; turned off in Settings,
    // it comes here instead, with a little switch to put it back on the slides
    if (SS && SS.sayOf && SS.say && !SS.say()) {
      const q = SS.sayOf(plain(supLines(h, 'ell')[0])), shown = SS.ansShown(), sh = SS.sayHtml(q, shown);
      if (q) { ssShown = q;
        html += `<div class="g3l g3-ss">${tag('Class echo')}` + (sh ? `<p>${sh}</p>` : '') +
          `<button type="button" class="g3-ss-sw" role="switch" aria-checked="false" onclick="window.AwsajStems.toggleSay()"><i></i>Show on the slides</button></div>`; }
    }
    if (AP) card.classList.add('g3teach', 'g3grpbox', 'g3c-teach');
    card.innerHTML = html; card.dataset.askFrom = L.askFrom; card.dataset.okFrom = L.okFrom;
    if (bar) { card.classList.add('g3hasst'); card.dataset.step = SG.k >= 0 ? String(SG.k + 1) : ''; card.dataset.stage = SG.stage >= 0 ? String(SG.stage + 1) : ''; card.classList.toggle('g3onstep', !!L.step); }

    // what each section holds; the rest of the note is hidden (everything of it is in a section)
    const C = collect(gb, h), best = bestNames(), top = bestTop();
    const head = (cls, name) => { const d = document.createElement('div'); d.className = 'g3own g3ph ' + cls;
      d.innerHTML = `<span class="g3pn" role="heading" aria-level="3">${name}</span><small>Always open</small>`; return d; };
    const gHead = head('g3ph-guide', 'Guide');
    // 💬 Feedback on this problem: the note's own button (player.js fbGuideMarks) sits on a heading that is hidden now,
    // so the Guide heading carries one that clicks it
    const fb0 = h.host.querySelector('.gqfb') || h.th.querySelector('.gqfb');
    if (fb0) { const fb = document.createElement('button'); fb.type = 'button'; fb.className = 'gqfb g3fb'; fb.innerHTML = fb0.innerHTML;
      fb.title = fb0.title; fb.setAttribute('aria-label', fb0.getAttribute('aria-label') || 'Feedback');
      fb.onclick = e => { e.stopPropagation(); fb0.click(); }; gHead.appendChild(fb); }
    // Best tools: up = its heading over the top row; off = the row waits in Class and tools
    const bestUp = showOn('best') && !!top;
    if (top && !bestUp) addCls(top, 'g3x');
    if (top) top.before(gHead); else gb.insertBefore(gHead, gb.firstChild);
    if (bestUp) { const bh = secEl('best', true); bh.classList.add('g3own', 'g3besth'); bh.querySelector('.g3secb').remove(); top.before(bh); addCls(top, 'g3bestb'); }
    if (top && top.parentElement === gb) top.after(card); else if (gHead.parentElement === gb) gHead.after(card); else gb.insertBefore(card, gb.firstChild);
    const SUP = supHost();
    // the Tell students line that is the SAY already shows once (put back on the next render)
    C.say = C.say.map(it => { const els = it.els.filter(e => { const x = e.querySelector && e.querySelector('.tws-tell'), hide = x && norm2(txt(x)).replace(/^tell students /, '') === norm2(L.say);
      if (hide) mv(e, document.createElement('div')); return !hide; }); return els.length ? Object.assign({}, it, { els }) : null; }).filter(Boolean);
    if (AP) {        // the short view beside the full one: the class on #guide shows one or the other
      gHead.before(viewBar(gHead.querySelector('.g3fb'))); gHead.before(mustCard(L, h, lab)); guide.classList.toggle('g3mustv', isMust());
    }
    const always = () => { try { if (bestUp && window.AwsajAlways) window.AwsajAlways.join(top); } catch (e) { console.error(e); } };      // Column method and Area model are always there (tk/always.js)
    if (AP) { teachFill(card, C, best, top, bestUp, L); always(); mustTop(document.querySelector('#guide .g3must'), top); supFill(SUP, C, best, label, mat); finish(gb, card, top, guide, SUP, fk); return; }
    always();
    // the Guide part: Your groups, then each section switched on
    const up = document.createElement('div'); up.className = 'g3own g3up';
    const has = {};
    const gs = groups();
    if (!SUP && (C.ell.length || C.tier2.length || (ssShown && gs.includes('ell')))) {   // a Class echo card (an ELL sentence) keeps Your groups on view
      const names = gs.map(g => GROUPS.find(G => G[0] === g)[1]);
      let gh = `<div class="g3grp">Your groups: <b>${esc(names.join(' · '))}</b> <button type="button" class="g3chg" aria-expanded="${groupPick}">(change)</button></div>`;
      if (groupPick) gh += '<div class="g3gpick" role="group" aria-label="Your groups">' + GROUPS.map(G => `<label class="g3mi"><input type="checkbox" data-grp="${G[0]}"${gs.includes(G[0]) ? ' checked' : ''}><span><b>${G[2]}</b></span></label>`).join('') +
        '<p class="g3gh">None checked shows both. Saved on this device.</p><button type="button" class="g3mdone">Done</button>' +
        '<a class="g3setup" href="../../index.html#setup">Class setup</a></div>';
      up.innerHTML = gh;
    }
    UP_ORDER.forEach(k => { if (!isUp(k) || inSup(k)) return; const s = secEl(k, true);
      if (fill(k, s.querySelector('.g3secb'), C[k], best)) { up.appendChild(s); has[k] = 'up'; } });
    up.insertAdjacentHTML('beforeend', '<p class="g3hint">Turn on Always show in any section below to move it up here.</p>');
    card.after(up);
    // More help: the four groups, each section switched off; the group names the ones moved up
    const more = document.createElement('div'); more.className = 'g3own g3mh';
    more.appendChild(head('g3ph-more', 'More help'));
    GRP.forEach(([g, gname]) => {
      const box = document.createElement('div'); box.className = `g3grpbox g3c-${g}`; box.setAttribute('role', 'group'); box.setAttribute('aria-label', gname);
      box.innerHTML = `<div class="g3gh2" role="heading" aria-level="4">${esc(gname)}</div>`;
      let n = 0; const above = [];
      MORE_ORDER[g].forEach(k => {
        if (inSup(k)) return;
        if (has[k] === 'up' || (k === 'best' && bestUp)) { above.push(SEC(k)[1]); return; }
        const s = secEl(k, false), b = s.querySelector('.g3secb');
        const ok = k === 'best' ? (!bestUp && bestCopy(b)) : fill(k, b, C[k], best);
        if (ok) { box.appendChild(s); n++; }
      });
      if (above.length) box.insertAdjacentHTML('beforeend', `<p class="g3above">In Guide above: ${esc(above.join(', '))}</p>`);
      if (n || above.length) more.appendChild(box);
    });
    up.after(more);
    if (SUP) supFill(SUP, C, best, label, mat);
    finish(gb, card, top, guide, SUP || up, fk);
  }
  function finish(gb, card, top, guide, gw, fk) {
    // the rest of the note (its headings, pills, the emptied boxes) is hidden; Whole guide stays
    [...gb.children].forEach(c => { if (c === card || c.classList.contains('g3own') || c.id === 'gWhole' || c === top || c.matches('.gbest-top')) return; c.classList.add('g3x'); });
    wireBar(card);
    guide.querySelectorAll('.g3as').forEach(b => b.onclick = e => { e.stopPropagation(); const k = b.dataset.sec; setShow(k, b.getAttribute('aria-checked') !== 'true');
      const nb = document.querySelector(`#guide .g3as[data-sec="${k}"]`); if (nb) nb.focus({ preventScroll: true }); });
    const chg = gw.querySelector('.g3chg'); if (chg) chg.onclick = e => { e.stopPropagation(); groupPick = !groupPick; render(); };
    gw.querySelectorAll('[data-grp]').forEach(i => i.onchange = () => { setGroups([...gw.querySelectorAll('[data-grp]:checked')].map(x => x.dataset.grp)); render(); });
    const dn = gw.querySelector('.g3gpick .g3mdone'); if (dn) dn.onclick = () => { groupPick = false; render(); };
    if (fk) { const nb = document.querySelector(`#guide .g3as[data-sec="${fk}"]`); if (nb) nb.focus({ preventScroll: true }); }
    if (mo) mo.takeRecords();                      // our own moves are not "late parts of the note"
  }
  // Settings: one "Always show" row per section (A+ #apSet sheet, classic ⚙ #dockMenu)
  function syncSettings() {
    document.querySelectorAll('[data-g3sec]').forEach(b => { const on = showOn(b.dataset.g3sec);
      if (b.type === 'checkbox') b.checked = on; else { b.setAttribute('aria-checked', on); b.classList.toggle('on', on); } });
  }
  function injectSettings() {
    // A+ Settings: no Guide switches left (Teach it always shows everything; Best tools always at the top, Tim 14 Dec)
    const dm = document.getElementById('dockMenu');
    if (dm && !dm.querySelector('[data-g3sec]')) {
      dm.insertAdjacentHTML('beforeend', '<div class="dmg">Guide, always show:</div>' +
        SECS.filter(([k]) => k !== 'best').map(([k, n]) => `<label class="dmz"><input type="checkbox" data-g3sec="${k}"${k === 'np' ? ' data-g3np' : k === 'cv' ? ' data-g3cv' : ''}> ${esc(n)}</label>`).join(''));
      dm.querySelectorAll('[data-g3sec]').forEach(i => i.onchange = e => setShow(i.dataset.g3sec, e.target.checked));
    }
    syncSettings();
  }
  new MutationObserver(() => { if ((document.querySelector('#apSet .cols') && !document.querySelector('#apSet [data-g3sec]')) || (document.getElementById('dockMenu') && !document.querySelector('#dockMenu [data-g3sec]'))) injectSettings(); })
    .observe(document.body, { childList: true, subtree: true });
  // seqbar.js: the Where we are lines follow the Intervention strand (n: the 1-based slide, f changes its entry)
  window.awsajGuide3Line = (n, f) => { let t = 0; (function go() { if (!handDone && t++ < 100) return setTimeout(go, 100); if (HAND[n]) { f(HAND[n]); sched(); } })(); };
  let queued = false;
  function sched() { if (queued) return; queued = true; Promise.resolve().then(() => { queued = false; try { render(); } catch (e) { console.warn('guide3', e); } }); }
  // the guide moved (side, top, bottom) or the window changed: the best tools strip may have moved away from its heading
  window.addEventListener('resize', () => { const gb = $('guideBody'), c = gb && gb.querySelector(':scope > .g3'), t = bestTop(), bh = document.querySelector('#guide .g3besth');
    if (gb && gb.classList.contains('g3on') && (!c || (t && bh && t.previousElementSibling !== bh) || (t && !bh && !t.classList.contains('g3x')))) sched(); });
  // nav.js shapes a note into the teacher script after the guide is drawn (and No writing access strips come later):
  // new parts of the note go into their sections too
  const LATE = '.tws, .gsupstrip, .gsplit, .gthis, .gq, .gpart, .gbest-top, .gtools, .glesson, .np-strip';
  if ($('guide')) { mo = new MutationObserver(recs => {
    if (recs.some(r => [...r.addedNodes].some(n => n.nodeType === 1 && n.matches(LATE) && !n.closest('.g3, .g3own')))) sched();
  }); mo.observe($('guide'), { childList: true, subtree: true }); }
  document.addEventListener('click', e => {
    if (groupPick && !e.target.closest('.g3gpick, .g3chg')) { groupPick = false; sched(); } });
  window.AwsajGuide3 = { forget: q => { delete SG.cache[q]; if (SG.q === q) { SG.q = null; SG.info = null; SG.k = -1; } }, sched, render, lines: made => { const gb = $('guideBody'), h = gb && target(gb); return h ? lines(h, made) : null; }, handReady: () => handDone,
    SECS: SECS.map(s => s.slice()), SHOW_K, VIEW_K, view: () => isMust() ? 'must' : 'full', setView, show: showOn, setShow, up: isUp, pins: () => SECS.map(s => s[0]).filter(showOn),
    groups, setGroups, npOn, setNp, cvOn, setCv, hand: () => HAND,
    more: () => { render(); },                    // More help is always open (kept for older callers)
    steps: () => ({ q: SG.q, k: SG.k + 1, stage: SG.stage + 1, linked: linked(), total: SG.info ? SG.info.total : 0 }), stepGo: k => panelGo(k - 1), setLinked, LINK_K };
  sched();
})();
