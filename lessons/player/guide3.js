/* Guide: SAY, ASK, LOOK FOR (Tim, 4 Dec, handoff/SPED_ELL_DECISIONS.md "Simplify" item 2; mockups handoff/simplify/02-guide*.png).
   Per slide (or the picked problem on a slide with several), the guide shows three short lines first:
     SAY       one sentence the teacher says (the note's teacher words, else the Point, first sentence)
     ASK       one question (a "?" sentence from Say / Watch for Say, else the slide's question; else made from the
               slide: "What is 6,058 + 30?", "<the task> How do you know?", "What do we do first?")
     LOOK FOR  ✓ what students say / the answer (.aval, .answer, the answers slide, No writing access "Correct when"),
               ✗ the Watch for mistake
   then one folded "More help" (closed when the lesson opens; it stays as the teacher leaves it from slide to slide) that holds everything the guide shows today: best tools,
   Whole guide, Point, Do steps, Watch for, For the class, Tools, Additional supports, the part-of-lesson notes.
   Nothing is moved or copied (every button stays wired): when folded, the rest is only hidden (.g3x).
   The sliders button on the card opens a menu where a teacher pins sections to always show under the three lines
   (remembered on this device: localStorage awsajPlayer:guidePins, a JSON list of keys).
   player.js calls AwsajGuide3.sched() at the end of renderGuide and in applyGuidePick; the work runs one microtask later,
   after nav.js has shaped the notes into the teacher script (.tws). */
(function () {
  'use strict';
  if (window.AwsajGuide3) return;
  const P = window.AwsajPlayer || {}, $ = id => document.getElementById(id);
  const KEY = 'awsajPlayer:guidePins';
  // [key, menu name, small line]
  const PINS = [
    ['best', 'Best tools', 'The tool buttons for this problem'],
    ['point', 'Point', 'The key idea'],
    ['say', 'Teacher words', 'Say and Students say lines'],
    ['steps', 'Steps', 'How to do it (Do)'],
    ['watch', 'Watch for', 'The common mistake and what to say'],
    ['stu', 'For the class', 'The line to read to the class'],
    ['tools', 'Tools', 'The Tools row'],
    ['ell', 'ELL access', 'Sentence frames'],
    ['tier2', 'Tier 2-3 access', ''],
    ['sups', 'Additional supports', 'The strip of support buttons'],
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
  const unq = s => String(s || '').trim().replace(/^[“"]+|[”"]+$/g, '').trim();
  // sentences: split after . ! ? (not inside 2.5 or 6,058), keeping quoted parts whole enough for one line
  const sentences = s => String(s || '').replace(/[“”"]/g, ' ').replace(/\s+/g, ' ').trim()
    .split(/(?<=[.!?])\s+(?=[A-Z0-9(¿])/).map(x => x.trim()).filter(x => x.length > 1);
  const isQ = s => /\?\s*$/.test(s);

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
    out.exprs = (all.replace(/[−–]/g, '-').match(/\d[\d,.]*\s*(?:[+\-×÷x*]\s*\d[\d,.]*\s*)+(?==)/g) || []).map(e => e.trim().replace(/\s*([+\-×÷x*])\s*/g, ' $1 '));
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
  function lines(h) {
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
    ['say', 'ask', 'ok', 'ok2', 'no'].forEach(k => { L[k] = tidy(L[k]); });
    if (L.ok2 && L.ok2.replace(/[“”]/g, '').includes(L.ok)) { L.ok = L.ok2; L.ok2 = ''; }
    L.say = unq(L.say); L.ask = unq(L.ask);
    return L;
  }

  /* ---------- fold: everything but the card (and the pinned sections) is hidden ---------- */
  let moreOpen = false, menuOpen = false;     // More help: closed on each page load, then as the teacher leaves it
  function pinnedEls(gb, h, on) {
    const host = h ? h.host : gb, set = [];
    const add = l => l.forEach(x => set.push(x));
    const inHost = sel => host ? own(host, sel) : [];
    if (on.includes('best')) add(document.querySelectorAll('#guide > .gbest-top, #guideBody > .gbest-top'));
    if (on.includes('point')) add(inHost('.tws-pt, .gblk.k-pt'));
    if (on.includes('say')) add(inHost('.tws-line, .gblk.k-say').filter(x => x.matches('.gblk') || x.querySelector('.tws-say, .tws-st')));
    if (on.includes('steps')) add(inHost('.tws-line, .tws-more, .tws-moreb, .gblk.k-do').filter(x => !x.matches('.tws-line') || (x.querySelector('.tws-do') && !x.closest('.tws-more'))));
    if (on.includes('watch')) add(inHost('.tws-wl, .gblk.k-watch'));
    if (on.includes('stu')) { add(inHost('.tws-stu, .gblk.k-stu')); add(gb.querySelectorAll(':scope > .glesson')); }
    if (on.includes('tools')) add(inHost('.gtools'));
    if (on.includes('sups')) add(inHost('.gsupstrip, .gsplit').filter(x => !x.parentElement.closest('.gsplit')));
    if (on.includes('part')) add(gb.querySelectorAll('.gpart'));
    return set;
  }
  function fold(gb, h, on) {
    document.querySelectorAll('#guide .g3x').forEach(x => x.classList.remove('g3x'));
    if (moreOpen || !h) return;
    const keep = pinnedEls(gb, h, on);
    const walk = el => [...el.children].forEach(c => {
      if (c.matches('.g3, .g3more') || keep.includes(c)) return;
      if (keep.some(k => c.contains(k))) return walk(c);
      c.classList.add('g3x');
    });
    walk(gb);
    document.querySelectorAll('#guide > .gbest-top').forEach(x => { if (!keep.includes(x)) x.classList.add('g3x'); });
  }
  // ELL / Tier 2-3 access text (in the folded supports section, or the A+ Additional supports tab): a copy under the lines
  function pinText(h, on) {
    const out = [];
    [['ell', 'ELL access'], ['tier2', 'Tier 2-3 access']].forEach(([k, name]) => {
      if (!on.includes(k) || !h) return;
      let items = [...h.host.querySelectorAll(`.gsi-${k} .gsit`)].map(e => e.innerHTML);
      if (!items.length) items = own(h.host, '.gblk.k-acc .gbl').filter(g => (k === 'ell') === !/tier|sped/i.test(txt(g.querySelector('.gsub')))).map(g => g.innerHTML);
      items = items.map(x => x.replace(/^<b>Tier 2-3 access:<\/b>\s*/, ''));
      if (items.length) out.push(`<div class="g3pin g3pin-${k}"><span class="g3k">${name}</span>${items.map(x => `<div class="g3pt">${x}</div>`).join('')}</div>`);
    });
    return out.join('');
  }
  function moreLine(gb, h) {
    const bits = [];
    if (document.querySelector('#guide .gbest-top')) bits.push('Best tools');
    if (h && own(h.host, '.tws-step, .gblk.k-do').length) bits.push('Steps');
    if (h && own(h.host, '.gsupstrip, .gblk.k-acc').length) bits.push('Supports');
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
    gb.querySelectorAll(':scope > .g3, :scope > .g3more').forEach(x => x.remove());
    document.querySelectorAll('#guide .g3x').forEach(x => x.classList.remove('g3x'));
    gb.classList.remove('g3on', 'g3fold');
    const h = target(gb), L = h && lines(h);
    // the whole guide, the title slide, a note with nothing to show in the three lines: the guide as before
    if (!L || !(L.say || L.ask || L.ok || L.no) || !guide.classList.contains('open')) return;
    gb.classList.add('g3on');
    const on = pins();
    const card = document.createElement('div'); card.className = 'g3';
    const label = h.multi ? txt(h.host.querySelector('.gqh')).replace(/💬/g, '').trim() : '';
    let html = `<div class="g3h"><span class="g3lab">${esc(label || (slideMode() ? 'This slide' : 'This problem'))}</span>` +
      `<button type="button" class="g3opt" aria-expanded="${menuOpen}" aria-label="Guide options: choose what always shows" title="Choose what always shows">${SLIDERS}<span>Options</span></button></div>`;
    if (menuOpen) html += menuHtml(on);
    if (L.say) html += `<div class="g3l g3-say"><span class="g3k">Say</span><p>“${esc(L.say)}”</p></div>`;
    if (L.ask) html += `<div class="g3l g3-ask"><span class="g3k">Ask</span><p>“${esc(L.ask)}”</p></div>`;
    if (L.ok || L.no) html += `<div class="g3l g3-look"><span class="g3k">Look for</span>` +
      (L.ok ? `<p class="g3ok"><span class="g3i" aria-label="right">✓</span>${esc(L.ok)}</p>` : '') +
      (L.ok2 ? `<p class="g3ok g3ok2"><span class="g3i" aria-label="right">✓</span>${esc(L.ok2)}</p>` : '') +
      (L.no ? `<p class="g3no"><span class="g3i" aria-label="mistake">✗</span>${esc(L.no)}</p>` : '') + '</div>';
    html += pinText(h, on);
    card.innerHTML = html; card.dataset.askFrom = L.askFrom; card.dataset.okFrom = L.okFrom;
    const more = document.createElement('button'); more.type = 'button'; more.className = 'g3more'; more.setAttribute('aria-expanded', moreOpen);
    more.innerHTML = `<span class="g3mt">${moreOpen ? 'Less help' : 'More help'}<span class="g3car" aria-hidden="true">${moreOpen ? '▾' : '▸'}</span></span><small>${esc(moreLine(gb, h))}</small>`;
    gb.insertBefore(card, gb.firstChild);
    if (moreOpen) card.after(more); else gb.appendChild(more);
    fold(gb, h, on); gb.classList.toggle('g3fold', !moreOpen);
    card.querySelector('.g3opt').onclick = e => { e.stopPropagation(); menuOpen = !menuOpen; render(); };
    card.querySelectorAll('.g3menu input').forEach(i => i.onchange = () => {
      const v = pins().filter(k => k !== i.dataset.pin); if (i.checked) v.push(i.dataset.pin);
      setPins(PINS.map(p => p[0]).filter(k => v.includes(k))); render(); });
    const done = card.querySelector('.g3mdone'); if (done) done.onclick = () => { menuOpen = false; render(); };
    more.onclick = () => { moreOpen = !moreOpen; render(); if (!moreOpen) gb.scrollTop = 0; };
  }
  let queued = false;
  function sched() { if (queued) return; queued = true; Promise.resolve().then(() => { queued = false; try { render(); } catch (e) { console.warn('guide3', e); } }); }
  // the guide moved (side, top, bottom) or the window changed: the best tools strip may have moved above the card
  window.addEventListener('resize', () => { const gb = $('guideBody'); if (gb && gb.classList.contains('g3on') && gb.firstElementChild && !gb.firstElementChild.matches('.g3')) sched(); });
  // nav.js shapes a note into the teacher script after the guide is drawn (and No writing access strips come later):
  // new parts of the note are folded too
  const LATE = '.tws, .gsupstrip, .gsplit, .gthis, .gq, .gpart, .gbest-top, .gtools, .glesson';
  if ($('guide')) new MutationObserver(recs => {
    if (recs.some(r => [...r.addedNodes].some(n => n.nodeType === 1 && n.matches(LATE) && !n.closest('.g3')))) sched();
  }).observe($('guide'), { childList: true, subtree: true });
  document.addEventListener('click', e => { if (menuOpen && !e.target.closest('.g3menu, .g3opt')) { menuOpen = false; sched(); } });
  window.AwsajGuide3 = { sched, render, lines: () => { const gb = $('guideBody'), h = gb && target(gb); return h ? lines(h) : null; }, pins, setPins, KEY,
    more: v => { moreOpen = v === undefined ? !moreOpen : !!v; render(); } };
  sched();
})();
