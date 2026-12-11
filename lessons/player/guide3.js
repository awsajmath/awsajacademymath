/* Guide: SAY, ASK, LOOK FOR (Tim, 4 Dec, handoff/SPED_ELL_DECISIONS.md "Simplify" item 2, "Supports in the Guide" (option C) and
   "No writing access switch"; pictures handoff/simplify/02-guide*.png, handoff/simplify/supports/C.png).
   The guide panel, top to bottom:
     1. the best TOOL buttons (.gbest-top, one tap opens the tool; player.js bestTop builds them)
     2. SAY       one sentence the teacher says (the note's teacher words, else the Point, first sentence)
        ASK       one question (a "?" sentence from Say / Watch for Say, else the slide's question; else made from the
                  slide: "What is 6,058 + 30?", "<the task> How do you know?", "What do we do first?")
        LOOK FOR  ✓ the answer (.aval, .answer, the answers slide) and / or what students say, else No writing access
                  "Correct when"; ✗ the Watch for mistake
        lessons/guide3/<slug>.json ({slug, slides: [{n, say, ask, look_for: {right, mistake}}]}, n = the 1-based slide
        number; one for every lesson) comes first: its entry for the slide wins, line by line; the lines are made from the
        lesson's own data only when the file, the slide's entry or one of its fields is missing (and on the sheet).
     3. Supports (supports(), its own component so it can be swapped): the "No writing access" one-tap switch (always on
        view PK4 to Grade 2, else when the problem has a No writing access way), "Your groups: ELL · Tier 2-3 (change)"
        and one line per chosen group. Groups: localStorage awsaj_class.groups ("ell", "tier23"; missing or empty = both);
        (change) writes the same field. Switch off: it leaves the Guide (localStorage awsajPlayer:npSwitch = "off") with a
        short note; Settings (A+ #apSet, classic #dockMenu) has "No writing access in the Guide" to bring it back.
     4. "More help" (closed when the lesson opens, then as the teacher leaves it): everything else the guide shows today.
        Nothing is moved or copied (every button stays wired): when folded, the rest is only hidden (.g3x).
   No support pills and no "Additional supports" tab (hidden in A+; the supports section shows in More help instead).
   The sliders button on the card opens a menu where a teacher pins sections to always show under the supports
   (remembered on this device: localStorage awsajPlayer:guidePins, a JSON list of keys).
   5. The steps on the problem (probsteps.js part 3): the card follows the step on screen, with its own ◀ ▶, dots and
      link toggle (see "the Guide panel follows the steps" below).
   player.js calls AwsajGuide3.sched() at the end of renderGuide and in applyGuidePick; the work runs one microtask later,
   after nav.js has shaped the notes into the teacher script (.tws). */
(function () {
  'use strict';
  if (window.AwsajGuide3) return;
  const P = window.AwsajPlayer || {}, $ = id => document.getElementById(id);
  const KEY = 'awsajPlayer:guidePins';
  // [key, menu name, small line]
  const PINS = [
    ['point', 'Point', 'The key idea'],
    ['say', 'Teacher words', 'The Say lines'],
    ['steps', 'Steps', 'How to do it (Do)'],
    ['watch', 'Watch for', 'The common mistake and what to say'],
    ['students', 'Students say', 'What students say'],
    ['ell', 'ELL access', 'The ELL frames, as in Guide D'],
    ['tier2', 'Tier 2-3 access', 'As in Guide D'],
    ['stu', 'For the class', 'The line to read to the class'],
    ['tools', 'Tools', 'The Tools row'],
    ['sups', 'Concrete/visual, If stuck', 'The other supports for this problem'],
    ['part', 'This part of the lesson', 'Notes for the whole part']];
  const SLIDERS = '<svg class="lu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="21" x2="14" y1="4" y2="4"/><line x1="10" x2="3" y1="4" y2="4"/><line x1="21" x2="12" y1="12" y2="12"/><line x1="8" x2="3" y1="12" y2="12"/><line x1="21" x2="16" y1="20" y2="20"/><line x1="12" x2="3" y1="20" y2="20"/><line x1="14" x2="14" y1="2" y2="6"/><line x1="8" x2="8" y1="10" y2="14"/><line x1="16" x2="16" y1="18" y2="22"/></svg>';
  const pins = () => { try { const v = JSON.parse(localStorage.getItem(KEY) || '[]'); return Array.isArray(v) ? v.filter(k => PINS.some(p => p[0] === k)) : []; } catch (e) { return []; } };
  const setPins = v => { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) { } };
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  // text of an element; a fraction (.sfrac: .fn over .fd) reads "4/7"
  const txt = el => { if (!el) return ''; let e = el;
    if (e.querySelector && e.querySelector('.sfrac')) { e = el.cloneNode(true);
      e.querySelectorAll('.sfrac').forEach(f => { const n = f.querySelector('.fn'), d = f.querySelector('.fd'); if (n && d) f.textContent = ' ' + n.textContent.trim() + '/' + d.textContent.trim() + ' '; }); }
    return e.textContent.replace(/\s+/g, ' ').replace(/\s+([,.;:?!)])/g, '$1').replace(/\(\s+/g, '(').trim(); };
  // house wording: no em dashes, never "test" (the word in a note: "check")
  const tidy = s => String(s || '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/[★☆]+\s*/g, '').replace(/\s*[—–]\s*/g, ', ').replace(/\bTest\b/g, 'Check').replace(/\btest\b/g, 'check').replace(/\s+/g, ' ').trim();
  // a line's html: its fractions (4/7, the mixed number 3 3/4 as 3 beside 3/4) stacked like the slide (Tim, 10 Dec)
  const frHtml = s => esc(s).replace(/(^|[^\d/.,])(\d+)\s*\/\s*(\d+)(?![\d/])/g, (m, a, n, d) => `${a}<span class="g3fr" aria-label="${n}/${d}"><span class="g3fn">${n}</span><span class="g3fd">${d}</span></span>`);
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
  // Materials line per problem (Tim, 11 Dec: "Materials: 10 counters, 1 ten frame"): lessons/_kit/materials/problems/<slug>.json
  // (materials_problems.py, from the M9 lists), keyed like M9's sources: "Warm-up 2", "I Do (slide 7)"
  let MATS = {};
  if (SLUG && window.fetch) fetch('../_kit/materials/problems/' + encodeURIComponent(SLUG) + '.json', { cache: 'no-cache' })
    .then(r => r.ok ? r.json() : null).then(j => { if (j && j.problems) { MATS = j.problems; sched(); } }).catch(() => { });
  // a slide's key: its problem's heading when it has several ("Warm-up 2"), else "I Do (slide 7)"
  function matKey(i, k) {
    const sl = (P.slides || [])[i]; if (!sl) return '';
    const heads = [...String(((window.LESSON || {}).guideSlides || [])[i] || '').matchAll(/class="gqh">([^<]*)</g)].map(m => m[1].trim());
    return heads.length ? heads[Math.max(0, k)] || '' : (sl.dataset.sec || 'lesson') + ' (slide ' + (i + 1) + ')';
  }
  function matOf(h, label) {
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
    const D = { point: '', say: [], student: [], steps: [], watch: [], stu: '' };
    if (host.querySelector('.tws')) {
      D.point = own(host, '.tws-pt').map(e => txt(e).replace(/^Point:\s*/i, '')).join(' ');
      D.say = own(host, '.tws-say').map(txt);
      D.student = own(host, '.tws-st').map(e => txt(e).replace(/^Students say:\s*/i, ''));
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
        else if (k === 'say') (/students/i.test(sub) ? D.student : D.say).push(t);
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
    const w = c.cloneNode(true); w.querySelectorAll('svg, canvas, img, figure, .vis, .pic, .pvis').forEach(x => x.remove());
    w.querySelectorAll('.jbox, .kd.ans, .box').forEach(x => { x.textContent = ' □ '; });
    w.querySelectorAll('div, p, li, br').forEach(x => x.after(' '));
    const wt = txt(w).replace(/[−–]/g, '-'), EX = '\\d[\\d,.]*\\s*(?:[+\\-×÷x*]\\s*\\d[\\d,.]*\\s*)+';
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
  const TASK_RE = /^(circle|count|find|write|draw|complete|read|trace|match|colou?r|show|make|order|compare|fill|label|measure|sort|shade|tick|point|tap|use|work|solve|add|subtract|share|put|choose|mark|split|estimate|partition|round|calculate|double|halve|take|build|look|name|say|tell|move|cross|join|group|check|fold|cut|roll|spin|hold|place|give)\b/i;
  function correctWhen(host) {
    for (const n of host.querySelectorAll('.gnopencil[data-np]')) { try { const o = JSON.parse(n.dataset.np); if (o && o.correct_when) return String(o.correct_when); } catch (e) { } }
    const cw = host.querySelector('.np-cw'); return cw ? txt(cw).replace(/^Correct when:\s*/i, '') : '';
  }

  /* ---------- the three lines ---------- */
  function lines(h, made) {           // made: the lines made from the lesson's data only (no guide3 file), for the coverage counts
    const D = noteParts(h.host), S = slideBits(h.multi ? h.k : -1);
    const L = { say: '', ask: '', askFrom: '', ok: '', ok2: '', okFrom: '', no: '' };
    // SAY: the teacher words (a sentence that is not a question), else the Point, first sentence
    const sayS = D.say.flatMap(sentences).filter(s => !isQ(s));
    L.say = sayS[0] || sentences(D.point)[0] || '';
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
    const H = !made && slideMode() && N().cur ? HAND[N().cur() + 1] : null;       // the guide3 entry for this slide
    if (H) { const lf = H.look_for || {};
      if (H.say) L.say = H.say; if (H.ask) { L.ask = H.ask; L.askFrom = 'hand'; }
      if (lf.right) { L.ok = lf.right; L.ok2 = ''; L.okFrom = 'hand'; } if (lf.mistake) L.no = lf.mistake; L.hand = true; }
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
  const linked = () => LS.get(LINK_K, 'on') !== 'off';
  const SG = { q: null, info: null, k: -1, stage: -1, cache: {} };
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
    if (q !== SG.q) { SG.q = q; SG.k = -1; SG.info = null; }
    const A = stepsApi(), s = A ? A.state() : { open: false };
    SG.stage = s && s.open && s.problem === q ? s.step - 1 : -1;
    if (!q) return;
    if (q in SG.cache) { SG.info = SG.cache[q] || null; return; }
    SG.cache[q] = null;
    A.guide(q).then(d => { SG.cache[q] = d || false; if (SG.q === q) { SG.info = d || null; sched(); } }, () => { SG.cache[q] = false; });
  }
  window.addEventListener('probsteps:step', e => {
    const d = e.detail || {};
    if (d.problem !== SG.q) { SG.q = d.problem; SG.k = -1; SG.info = SG.cache[d.problem] || null; }
    SG.stage = d.step - 1;
    if (linked()) SG.k = d.step - 1;              // linked: the panel follows the steps on screen
    if (!(d.problem in SG.cache)) stepsSync();
    sched();
  });
  window.addEventListener('probsteps:close', () => { SG.stage = -1; SG.k = -1; sched(); });     // the slide's own lines again
  window.addEventListener('probsteps:ready', () => sched());
  // the panel's own move: linked and the steps open on this problem, the steps move too (and their event moves the panel)
  function panelGo(k) {
    const I = SG.info; if (!I) return;
    k = Math.max(-1, Math.min(I.total - 1, k));
    const A = stepsApi();
    if (linked() && SG.stage >= 0 && A && k >= 0) { A.go(k + 1); return; }
    SG.k = k; render();
  }
  function setLinked(on) {
    LS.set(LINK_K, on ? null : 'off');
    if (on && SG.stage >= 0) SG.k = SG.stage;      // linking again: the panel joins the step on screen
    render();
  }
  function stepBar() {
    const I = SG.info; if (!I || !I.steps || !I.steps.length) return '';
    const k = SG.k, lk = linked(), M = I.total;
    let dots = '', g = -1;
    I.steps.forEach((st, i) => {
      if (st.part - 1 !== g) { if (g >= 0) dots += '</span>'; g = st.part - 1; dots += `<span class="g3dg" data-part="${st.part}" style="--pc:${I.colors[g] || '#1565C0'}">`; }
      const cls = i === k ? ' on' : i < k ? ' done' : '';
      dots += `<button type="button" class="g3dot${cls}" data-k="${i}" aria-label="Step ${i + 1} of ${M}${I.parts > 1 ? ', ' + esc(I.names[g]) : ''}"${i === k ? ' aria-current="step"' : ''}><i aria-hidden="true"></i></button>`;
    });
    dots += '</span>';
    const prevOff = k < 0 || (k === 0 && lk && SG.stage >= 0), nextOff = k >= M - 1;
    let h = `<div class="g3steps${lk ? '' : ' g3unl'}" role="group" aria-label="Steps of this problem in the Guide">` +
      `<button type="button" class="g3sb g3sprev" aria-label="Guide: back a step"${prevOff ? ' disabled' : ''}>${ico('chevron-left')}</button>` +
      `<div class="g3dots">${dots}</div>` +
      `<button type="button" class="g3sb g3snext" aria-label="Guide: next step"${nextOff ? ' disabled' : ''}>${ico('chevron-right')}</button>` +
      `<span class="g3sof">${k >= 0 ? `Step ${k + 1} of ${M}` : `${M} steps`}</span>` +
      `<button type="button" class="g3link" aria-pressed="${lk}" aria-label="${lk ? 'Linked: the Guide and the steps on screen move together. Tap to unlink' : 'Unlinked: the Guide moves on its own. Tap to link'}" title="${lk ? 'Linked: the Guide and the steps move together' : 'Unlinked: the Guide moves on its own'}">${ico(lk ? 'link' : 'unlink')}</button><!--opt--></div>`;
    if (!lk && SG.stage >= 0 && SG.k !== SG.stage) h += `<button type="button" class="g3sync">Back to the step on screen <b>(Step ${SG.stage + 1})</b></button>`;
    return h;
  }
  function wireBar(card) {
    const bar = card.querySelector('.g3steps'); if (!bar) return;
    bar.querySelector('.g3sprev').onclick = e => { e.stopPropagation(); panelGo(SG.k - 1); };
    bar.querySelector('.g3snext').onclick = e => { e.stopPropagation(); panelGo(SG.k + 1); };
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
  function stepLines(L) {
    const I = SG.info, st = I && SG.k >= 0 ? I.steps[SG.k] : null; if (!st) return L;
    const lab = `Step ${SG.k + 1} of ${I.total}` + (I.parts > 1 ? ` · ${I.names[st.part - 1] || 'Part ' + st.part}` : '');
    if (!st.say && !st.ask && !st.look) return Object.assign({}, L, { stepLab: lab });
    const lk = st.look || {}, lastLook = I.steps.map(x => !!x.look).lastIndexOf(true) === SG.k;   // the slide's mistake: on the last LOOK FOR without its own
    const R = { say: tidy(st.say), ask: tidy(st.ask), askFrom: 'step', ok: tidy(lk.right), ok2: '', okFrom: 'step', no: tidy(lk.mistake || (st.look && lastLook ? L.no : '')), stepLab: lab, step: true };
    R.say = unq(R.say); R.ask = unq(R.ask);
    return R;
  }

  /* ---------- fold: everything but the card (and the pinned sections) is hidden ---------- */
  let moreOpen = false, menuOpen = false, lastWhere = '';     // More help: closed on each page load, then as the teacher leaves it
  function pinnedEls(gb, h, on) {
    const host = h ? h.host : gb, set = [];
    const add = l => l.forEach(x => set.push(x));
    const inHost = sel => host ? own(host, sel) : [];
    add(document.querySelectorAll('#guide > .gbest-top, #guideBody > .gbest-top'));      // the best tool buttons: always at the top
    if (on.includes('point')) add(inHost('.tws-pt, .gblk.k-pt'));
    if (on.includes('say')) add(inHost('.tws-line, .gblk.k-say').filter(x => x.matches('.gblk') || x.querySelector('.tws-say')));
    if (on.includes('students')) add(inHost('.tws-line, .gblk.k-say').filter(x => x.matches('.gblk') || x.querySelector('.tws-st')));
    // ELL / Tier 2-3 access: the original items in the supports section (nav.js .gsi), or the plain ELL / Tier 2 block
    const acc = k => host ? [...host.querySelectorAll('.gsi-' + k)].filter(x => !host.matches('.gq') || x.closest('.gq') === host) : [];
    if (on.includes('ell')) { const l = acc('ell'); add(l.length ? l : inHost('.gblk.k-acc')); }
    if (on.includes('tier2')) { const l = acc('tier2'); add(l.length ? l : inHost('.gblk.k-acc')); }
    if (on.includes('steps')) add(inHost('.tws-line, .tws-more, .tws-moreb, .gblk.k-do').filter(x => !x.matches('.tws-line') || (x.querySelector('.tws-do') && !x.closest('.tws-more'))));
    if (on.includes('watch')) add(inHost('.tws-wl, .gblk.k-watch'));
    if (on.includes('stu')) { add(inHost('.tws-stu, .gblk.k-stu')); add(gb.querySelectorAll(':scope > .glesson')); }
    if (on.includes('tools')) add(inHost('.gtools'));
    if (on.includes('sups')) add(inHost('.gsupstrip, .gsplit').filter(x => !x.parentElement.closest('.gsplit')));
    if (on.includes('part')) add(gb.querySelectorAll('.gpart'));
    if (cvOn()) add(cvCards(host));                                        // PK4 to G2: Concrete/visual access always shows
    return set;
  }
  function fold(gb, h, on) {
    document.querySelectorAll('#guide .g3x').forEach(x => x.classList.remove('g3x'));
    // a supports section (nav.js details.gsplit) opens when More help is open (all of the original wording shows) or it
    // holds a pinned part; the teacher's own open / closed choice is not saved for these (dataset.auto)
    const openSplit = d => { if (!d.open) { d.dataset.auto = '1'; d.open = true; } };
    if (moreOpen && h) { h.host.querySelectorAll('details.gsplit').forEach(openSplit); return; }
    if (!h) return;
    const keep = pinnedEls(gb, h, on);
    keep.forEach(k => { const d = k.closest('details.gsplit'); if (d && d !== k) openSplit(d); });
    const walk = el => [...el.children].forEach(c => {
      if (c.matches('.g3, .g3sup, .g3more') || keep.includes(c)) return;
      if (keep.some(k => c.contains(k))) return walk(c);
      c.classList.add('g3x');
    });
    walk(gb);
    document.querySelectorAll('#guide > .gbest-top').forEach(x => { if (!keep.includes(x)) x.classList.add('g3x'); });
  }
  /* ---------- Supports (option C): No writing access switch, Your groups, one line per group ----------
     Its own component: supports(h) -> an element (or null), wired; swap it for another design without touching the rest. */
  const GROUPS = [['ell', 'ELL', 'ELL access'], ['tier23', 'Tier 2-3', 'Tier 2-3 access']];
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
  window.addEventListener('storage', e => { if (e.key === 'awsaj_class' || e.key === 'awsajPlayer:npSwitch' || e.key === KEY) sched(); });
  // Tim, 5 Dec (night): No writing access lives under More help; Settings turns it on as the default (shown with each problem)
  const npOn = () => LS.get('awsajPlayer:npSwitch', 'off') === 'on';
  const EARLY = /^(PK|PK4|K|G1|G2)$/i.test(String((window.LESSON || {}).grade || ''));
  let groupPick = false, npNote = 0, cvNote = 0;
  /* PK4, K, G1, G2 (Tim, 5 Dec): the Concrete/visual access directions (the support card: Concrete (hands-on), Visual and
     their tools) show with each problem, not under More help. The teacher can close them (✕ on the card, remembered on this
     device); Settings brings them back. G3 to G5: as before (under More help). */
  const CV_KEY = 'awsajPlayer:cvGuide';
  let cvFull = false;                                                     // the full card (tools, Teacher words) open
  const cvOn = () => EARLY && LS.get(CV_KEY, 'on') !== 'off';
  const cvCards = host => host ? [...host.querySelectorAll('details.gsupport')].filter(x => !host.matches('.gq') || x.closest('.gq') === host) : [];
  function setCv(on) { LS.set(CV_KEY, on ? null : 'off'); clearTimeout(cvNote); cvNote = 0; syncSettings(); render(); }
  // the card moves up under Supports (so it shows without scrolling); a hidden mark keeps its place in the note, and
  // every render puts it back first
  function cvRestore() {
    document.querySelectorAll('#guide .g3cvx').forEach(x => x.remove());
    document.querySelectorAll('#guide .g3cv').forEach(x => { x.classList.remove('g3cv'); if (x._g3ph && x._g3ph.isConnected) x._g3ph.replaceWith(x); x._g3ph = null; });
    document.querySelectorAll('#guide .g3cvph, #guide .g3cvfb').forEach(x => x.remove());
    document.querySelectorAll('#guide .g3cvshort').forEach(x => x.classList.remove('g3cvshort'));
  }
  function cvDecorate(gb, h) {
    if (!cvOn() || !h || moreOpen) return;
    let at = gb.querySelector(':scope > .g3sup') || gb.querySelector(':scope > .g3');
    cvCards(h.host).forEach(d => {
      d.classList.add('g3cv'); if (!d.open) d.open = true;
      if (at) { const ph = document.createElement('span'); ph.className = 'g3cvph'; ph.hidden = true; d.before(ph); d._g3ph = ph; at.after(d); at = d; }
      const sm = d.querySelector(':scope > summary'); if (!sm) return;
      const x = document.createElement('button'); x.type = 'button'; x.className = 'g3cvx';
      x.setAttribute('aria-label', 'Close Concrete/visual access (Settings brings it back)'); x.title = 'Close (Settings brings it back)'; x.textContent = '✕';
      x.onclick = e => { e.preventDefault(); e.stopPropagation(); LS.set(CV_KEY, 'off'); syncSettings(); cvNote = setTimeout(() => { cvNote = 0; render(); }, 5000); render(); };
      sm.appendChild(x);
      // only its Concrete and Visual lines (Tim, 5 Dec, night), so the card fits without scrolling; the tools and Teacher
      // words are one tap away ("Full card"; the choice holds while the lesson is open)
      let keepOn = false;
      [...d.children].forEach(c => {
        if (c === sm || c.matches('.g3cvfb')) return;
        if (c.tagName === 'H5') keepOn = /^\s*(concrete|visual)\b/i.test(c.textContent);
        c.classList.toggle('g3cvmore', !keepOn || c.matches('.gtools, .gstool'));
      });
      if (!d.querySelector('.g3cvmore')) return;
      d.classList.toggle('g3cvshort', !cvFull);
      const fb = document.createElement('button'); fb.type = 'button'; fb.className = 'g3cvfb';
      fb.setAttribute('aria-expanded', String(cvFull)); fb.textContent = cvFull ? 'Show less' : 'Full card'; fb.title = cvFull ? 'Only the Concrete and Visual lines' : 'The whole card: its tools and Teacher words';
      fb.onclick = e => { e.preventDefault(); e.stopPropagation(); cvFull = !cvFull; render(); };
      d.appendChild(fb);
    });
  }
  function supLines(h, k) {             // the problem's ELL or Tier 2-3 line (nav.js .gsi items, or plain .gblk.k-acc)
    const sel = k === 'ell' ? '.gsi-ell .gsit' : '.gsi-tier2 .gsit';
    let items = h ? [...h.host.querySelectorAll(sel)].map(e => e.innerHTML) : [];
    if (!items.length && h) items = own(h.host, '.gblk.k-acc .gbl').filter(g => (k === 'ell') === !/tier|sped/i.test(txt(g.querySelector('.gsub')))).map(g => { const c = g.cloneNode(true); c.querySelectorAll('.gsub').forEach(x => x.remove()); return c.innerHTML; });
    return items.map(x => x.replace(/^\s*<b>Tier 2-3 access:<\/b>\s*/, '').trim()).filter(Boolean);
  }
  let ssShown = '';                     // the Students say sentence shown in the card (its ELL line then leaves Supports)
  function supports(h) {
    const host = h && h.host, hasNp = !!(host && host.querySelector('.gnopencil, .np-strip, .gsi-np'));
    const gs = groups(), npShow = (npOn() || moreOpen) && (EARLY || hasNp), npIs = npOn();
    const lines = gs.map(g => [g, supLines(h, g)]).filter(x => x[1].length && !(x[0] === 'ell' && ssShown));
    // the ELL line moved into the Class echo card: the block stays for its groups line and (change)
    if (!npShow && !lines.length && !npNote && !cvNote && !groupPick && !(ssShown && gs.includes('ell'))) return null;
    const el = document.createElement('div'); el.className = 'g3sup';
    let html = '<div class="g3sh">Supports</div>';
    // the switch is "Always show": on = it shows with every problem; off = it waits under More help
    if (npShow) html += `<div class="g3np${npIs ? '' : ' g3np-off'}"><span class="g3np-i" aria-hidden="true">✋</span><span class="g3np-t"><b>No writing access</b><small>Students point or use answer cards. ${npIs ? 'Pinned: shows with every problem' : 'Under More help. Pin it to show it with every problem'}</small></span>` +
      `<button type="button" class="g3sw" role="switch" aria-checked="${npIs}" aria-label="No writing access, pin: ${npIs ? 'pinned. Tap to put it under More help' : 'not pinned. Tap to show it with every problem'}" title="${npIs ? 'Pinned: shows with every problem. Tap to unpin' : 'Pin: show with every problem'}"><span class="g3pin" aria-hidden="true">📌</span><span class="g3pin-t">${npIs ? 'Pinned' : 'Pin'}</span></button></div>`;
    else if (npNote) html += '<p class="g3npnote" role="status">No writing access is off. It is still under More help; Settings brings it back.</p>';
    if (cvNote) html += '<p class="g3npnote" role="status">Concrete/visual access is closed. It is still under More help; Settings brings it back.</p>';
    const names = gs.map(g => GROUPS.find(G => G[0] === g)[1]);
    html += `<div class="g3grp">Your groups: <b>${esc(names.join(' · '))}</b> <button type="button" class="g3chg" aria-expanded="${groupPick}">(change)</button></div>`;
    if (groupPick) html += '<div class="g3gpick" role="group" aria-label="Your groups">' + GROUPS.map(G => `<label class="g3mi"><input type="checkbox" data-grp="${G[0]}"${gs.includes(G[0]) ? ' checked' : ''}><span><b>${G[2]}</b></span></label>`).join('') +
      '<p class="g3gh">None ticked shows both. Saved on this device.</p><button type="button" class="g3mdone">Done</button>' +
      '<a class="g3setup" href="../../index.html#setup">Class setup</a></div>';
    lines.forEach(([g, items]) => { const G = GROUPS.find(x => x[0] === g);
      html += `<div class="g3gl g3gl-${g}"><span class="g3gk">${G[1]}</span><span class="g3gt">${items[0]}</span></div>`; });
    el.innerHTML = html;
    const sw = el.querySelector('.g3sw');
    if (sw) sw.onclick = () => { if (!npOn()) { setNp(true); return; } LS.set('awsajPlayer:npSwitch', null); syncSettings(); npNote = setTimeout(() => { npNote = 0; render(); }, 5000); render(); };
    el.querySelector('.g3chg').onclick = e => { e.stopPropagation(); groupPick = !groupPick; render(); };
    el.querySelectorAll('[data-grp]').forEach(i => i.onchange = () => {
      setGroups([...el.querySelectorAll('[data-grp]:checked')].map(x => x.dataset.grp)); render(); });
    const d = el.querySelector('.g3gpick .g3mdone'); if (d) d.onclick = () => { groupPick = false; render(); };
    return el;
  }
  // Settings: "No writing access in the Guide" (A+ #apSet sheet, classic ⚙ #dockMenu): brings the switch back
  function setNp(on) { LS.set('awsajPlayer:npSwitch', on ? 'on' : null); clearTimeout(npNote); npNote = 0; syncSettings(); render(); }
  function syncSettings() {
    const on = npOn();
    document.querySelectorAll('[data-g3np]').forEach(b => { if (b.type === 'checkbox') b.checked = on; else { b.setAttribute('aria-checked', on); b.classList.toggle('on', on); } });
    const cv = cvOn();
    document.querySelectorAll('[data-g3cv]').forEach(b => { if (b.type === 'checkbox') b.checked = cv; else { b.setAttribute('aria-checked', cv); b.classList.toggle('on', cv); } });
  }
  function injectSettings() {
    const ap = document.querySelector('#apSet .cols > div');
    if (ap && !document.querySelector('#apSet [data-g3np]')) {
      const sec = document.createElement('div'); sec.className = 'sec g3set';
      sec.innerHTML = '<h4>Guide</h4><div class="ap-sw-row"><span><b>No writing access in the Guide</b><small>On: shows with each problem, under LOOK FOR. Off: under More help.</small></span>' +
        '<button type="button" class="ap-tg" role="switch" data-g3np aria-checked="false" aria-label="No writing access in the Guide"></button></div>';
      sec.querySelector('[data-g3np]').onclick = e => { e.stopPropagation(); setNp(!npOn()); };
      if (EARLY) { sec.insertAdjacentHTML('beforeend', '<div class="ap-sw-row"><span><b>Concrete/visual access in the Guide</b><small>With each problem (PK4 to G2). Off: under More help.</small></span>' +
        '<button type="button" class="ap-tg" role="switch" data-g3cv aria-checked="false" aria-label="Concrete/visual access in the Guide"></button></div>');
        sec.querySelector('[data-g3cv]').onclick = e => { e.stopPropagation(); setCv(!cvOn()); }; }
      ap.appendChild(sec);
    }
    const dm = document.getElementById('dockMenu');
    if (dm && !dm.querySelector('[data-g3np]')) {
      dm.insertAdjacentHTML('beforeend', '<div class="dmg">Guide:</div><label class="dmz"><input type="checkbox" data-g3np> ✋ No writing access in the Guide (the one-tap switch)</label>');
      dm.querySelector('[data-g3np]').onchange = e => setNp(e.target.checked);
      if (EARLY) { dm.insertAdjacentHTML('beforeend', '<label class="dmz"><input type="checkbox" data-g3cv> 🧩 Concrete/visual access in the Guide, with each problem</label>');
        dm.querySelector('[data-g3cv]').onchange = e => setCv(e.target.checked); }
    }
    syncSettings();
  }
  new MutationObserver(() => { if ((document.querySelector('#apSet .cols') && !document.querySelector('#apSet [data-g3np]')) || (document.getElementById('dockMenu') && !document.querySelector('#dockMenu [data-g3np]'))) injectSettings(); })
    .observe(document.body, { childList: true, subtree: true });
  // A+: no "Additional supports" tab (Tim, 4 Dec, option C): if it was the open tab, the deck shows the Guide
  function noSupTab() {
    const t = document.querySelector('.ap-tab[data-id="support"].on'), A = window.AwsajAplus;
    if (t && A && A.activate) A.activate('guide');
  }
  function moreLine(gb, h) {
    const bits = [];
    if (document.querySelector('#guide .gbest-top')) bits.push('Best tools');
    if (h && own(h.host, '.tws-step, .gblk.k-do').length) bits.push('Steps');
    if (h && h.host.querySelector('.gsplit, .gsupport, .gblk.k-acc') && !(cvOn() && cvCards(h.host).length)) bits.push('Concrete/visual');
    if (h && !npOn() && (EARLY || h.host.querySelector('.gnopencil, .np-strip, .gsi-np'))) bits.push('No writing access');
    if (gb.querySelector('.gpart')) bits.push('This part');
    bits.push('Whole guide');
    return bits.join(' · ');
  }
  function menuHtml(on) {
    return `<div class="g3menu" role="group" aria-label="Always show"><div class="g3mh">Always show under the three lines</div>` +
      PINS.map(([k, n, s]) => `<label class="g3mi"><input type="checkbox" data-pin="${k}"${on.includes(k) ? ' checked' : ''}><span><b>${esc(n)}</b>${s ? `<small>${esc(s)}</small>` : ''}</span></label>`).join('') +
      `<button type="button" class="g3mdone">Done</button></div>`;
  }

  function target(gb) {
    if (/back to this slide/i.test(txt($('gWhole')))) return null;
    const sl = slideMode() && N().cur ? (P.slides || [])[N().cur()] : null;
    return sl && sl.dataset.sec === 'Title' ? null : hostOf(gb);           // the title slide: the lesson snapshot as before
  }
  function render() {
    const gb = $('guideBody'), guide = $('guide'); if (!gb || !guide) return;
    try { noSupTab(); } catch (e) { }
    try { cvRestore(); } catch (e) { }
    gb.querySelectorAll(':scope > .g3, :scope > .g3sup, :scope > .g3more').forEach(x => x.remove());
    document.querySelectorAll('#guide .g3x').forEach(x => x.classList.remove('g3x'));
    gb.classList.remove('g3on', 'g3fold'); guide.classList.remove('g3act');
    const h = target(gb), L0 = h && lines(h);
    if (h) stepsSync(); else { SG.q = null; SG.info = null; SG.k = -1; }
    const L = L0 && stepLines(L0), bar = L ? stepBar() : '';
    // the whole guide, the title slide, a note with nothing to show in the three lines: the guide as before
    if (!L || !(L.say || L.ask || L.ok || L.no || bar) || !guide.classList.contains('open')) return;
    gb.classList.add('g3on'); guide.classList.add('g3act');
    const where = (N().cur ? N().cur() : '') + ':' + (P.pick ? P.pick() : '') + ':' + (N().mode ? N().mode() : '');
    if (where !== lastWhere) { lastWhere = where; gb.scrollTop = 0; }       // a new slide or problem: the lines from the top
    const on = pins();
    const card = document.createElement('div'); card.className = 'g3';
    const label = h.multi ? txt(h.host.querySelector('.gqh')).replace(/💬/g, '').trim() : '';
    // the options button sits in the first box's corner; on a slide with several problems the picked one is named there
    const lab = label ? `<span class="g3lab">${esc(label)}</span>` : '';
    const opt = `<button type="button" class="g3opt" aria-expanded="${menuOpen}" aria-label="Guide options: choose what always shows" title="Options: choose what always shows">${SLIDERS}</button>`;
    // with the steps' row on top, the options button ends that row (not over the first box)
    let html = bar ? bar.replace('<!--opt-->', opt) : opt;
    if (menuOpen) html += menuHtml(on);
    if (bar && L.stepLab) html += `<div class="g3stepl" aria-live="polite">${esc(L.stepLab)}</div>`;
    let first = true; const tag = n => { const t = `<span class="g3k">${n}</span>` + (first ? lab : ''); first = false; return t; };
    // the problem's materials first, so they are out before the teacher starts it
    const mat = matOf(h, label);
    if (mat) html += `<p class="g3mat"><b>Materials:</b> ${esc(mat)}</p>`;
    if (L.say) html += `<div class="g3l g3-say">${tag('Say')}<p>“${frHtml(sayDec(L.say))}”</p></div>`;
    if (L.ask) html += `<div class="g3l g3-ask">${tag('Ask')}<p>“${frHtml(L.ask)}”</p></div>`;
    if (L.ok || L.no) html += `<div class="g3l g3-look">${tag('Look for')}` +
      (L.ok ? `<p class="g3ok"><span class="g3i" aria-label="right">✓</span>${frHtml(L.ok)}</p>` : '') +
      (L.ok2 ? `<p class="g3ok g3ok2"><span class="g3i" aria-label="right">✓</span>${frHtml(L.ok2)}</p>` : '') +
      (L.no ? `<p class="g3no"><span class="g3i" aria-label="mistake">✗</span>${frHtml(L.no)}</p>` : '') + '</div>';
    // Students say (Tim, 11 Dec): in the PDF view the problem's ELL sentence sits here (on slides it is the strip,
    // stems.js), numbers bold blue; its answers stay blanks until Show answer. The ELL line under Supports then goes.
    ssShown = '';
    const SS = window.AwsajStems;
    // Class echo (Tim, 11 Dec): it is on the slide (strip) or over the PDF (banner) by default; turned off in Settings,
    // it comes here instead, with a little switch to put it back on the slides
    if (SS && SS.sayOf && SS.say && !SS.say()) {
      const q = SS.sayOf((supLines(h, 'ell')[0] || '').replace(/<[^>]+>/g, '')), shown = SS.ansShown(), sh = SS.sayHtml(q, shown);
      if (q) { ssShown = q;
        html += `<div class="g3l g3-ss">${tag('Class echo')}` + (sh ? `<p>${sh}</p>` : '') +
          (!shown ? `<small>${sh ? 'Answers fill in with Show answer.' : 'Shows with Show answer.'}</small>` : '') +
          `<button type="button" class="g3-ss-sw" role="switch" aria-checked="false" onclick="window.AwsajStems.toggleSay()"><i></i>Show on the slides</button></div>`; }
    }
    card.innerHTML = html; card.dataset.askFrom = L.askFrom; card.dataset.okFrom = L.okFrom;
    if (bar) { card.classList.add('g3hasst'); card.dataset.step = SG.k >= 0 ? String(SG.k + 1) : ''; card.dataset.stage = SG.stage >= 0 ? String(SG.stage + 1) : ''; card.classList.toggle('g3onstep', !!L.step); }
    const more = document.createElement('button'); more.type = 'button'; more.className = 'g3more'; more.setAttribute('aria-expanded', moreOpen);
    more.innerHTML = `<span class="g3mt">${moreOpen ? 'Less help' : 'More help'}<span class="g3car" aria-hidden="true">${moreOpen ? '▾' : '▸'}</span></span><small>${esc(moreLine(gb, h))}</small>`;
    const top = gb.querySelector(':scope > .gbest-top');                    // the best tool buttons stay at the very top
    gb.insertBefore(card, top ? top.nextSibling : gb.firstChild);
    const sup = supports(h); let last = card; if (sup) { card.after(sup); last = sup; }
    if (moreOpen) last.after(more); else gb.appendChild(more);
    fold(gb, h, on); gb.classList.toggle('g3fold', !moreOpen); cvDecorate(gb, h);
    // the fold kept a path open to the Concrete/visual card, which has now moved up under Supports: a box on that path
    // with nothing else left to show folds too (Tim, 6 Dec: an empty "This problem" box with a stray "(" under Supports)
    gb.querySelectorAll('.g3cvph').forEach(ph => { for (let a = ph.parentElement; a && a !== gb; a = a.parentElement) {
      if ([...a.children].every(c => c.classList.contains('g3x') || c.hidden || c.matches('.g3cvph'))) a.classList.add('g3x'); else break; } });
    card.querySelector('.g3opt').onclick = e => { e.stopPropagation(); menuOpen = !menuOpen; render(); };
    wireBar(card);
    card.querySelectorAll('.g3menu input').forEach(i => i.onchange = () => {
      const v = pins().filter(k => k !== i.dataset.pin); if (i.checked) v.push(i.dataset.pin);
      setPins(PINS.map(p => p[0]).filter(k => v.includes(k))); render(); });
    const done = card.querySelector('.g3mdone'); if (done) done.onclick = () => { menuOpen = false; render(); };
    more.onclick = () => { moreOpen = !moreOpen; render(); if (!moreOpen) gb.scrollTop = 0; };
  }
  let queued = false;
  function sched() { if (queued) return; queued = true; Promise.resolve().then(() => { queued = false; try { render(); } catch (e) { console.warn('guide3', e); } }); }
  // the guide moved (side, top, bottom) or the window changed: the best tools strip may have moved above the card
  window.addEventListener('resize', () => { const gb = $('guideBody'), c = gb && gb.querySelector(':scope > .g3'), t = gb && gb.querySelector(':scope > .gbest-top');
    if (gb && gb.classList.contains('g3on') && (!c || (t ? c.previousElementSibling !== t : c !== gb.firstElementChild))) sched(); });
  // nav.js shapes a note into the teacher script after the guide is drawn (and No writing access strips come later):
  // new parts of the note are folded too
  const LATE = '.tws, .gsupstrip, .gsplit, .gthis, .gq, .gpart, .gbest-top, .gtools, .glesson';
  if ($('guide')) new MutationObserver(recs => {
    if (recs.some(r => [...r.addedNodes].some(n => n.nodeType === 1 && n.matches(LATE) && !n.closest('.g3')))) sched();
  }).observe($('guide'), { childList: true, subtree: true });
  document.addEventListener('click', e => {
    if (menuOpen && !e.target.closest('.g3menu, .g3opt')) { menuOpen = false; sched(); }
    if (groupPick && !e.target.closest('.g3gpick, .g3chg')) { groupPick = false; sched(); } });
  window.AwsajGuide3 = { sched, render, lines: made => { const gb = $('guideBody'), h = gb && target(gb); return h ? lines(h, made) : null; }, handReady: () => handDone, pins, setPins, KEY, groups, setGroups, npOn, setNp, cvOn, setCv, CV_KEY, hand: () => HAND,
    more: v => { moreOpen = v === undefined ? !moreOpen : !!v; render(); },
    steps: () => ({ q: SG.q, k: SG.k + 1, stage: SG.stage + 1, linked: linked(), total: SG.info ? SG.info.total : 0 }), stepGo: k => panelGo(k - 1), setLinked, LINK_K };
  sched();
})();
