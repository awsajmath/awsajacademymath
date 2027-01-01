/* Stems on the slide (Tim, 4 Dec, Simplify item 9; mockup handoff/simplify/09-stems.png).
   - "I can" under the slide title: the lesson's objective (its studentIntro "In this lesson we will ..."; else the Title
     slide's "I can"), small, the same place and style in every grade.
   - "Students say" strip at the bottom (Tim, 11 Dec; mockups /mnt/project-files/d0/mockups/students-say-*.png): this
     problem's sentence from the Guide's ELL access box, numbers bold blue. Its answers always show, bold blue (Tim,
     22 Dec; they were blanks until Show answer before that). In the sentence an answer is written in square brackets:
     “I know 9 − 4 = [5], so 19 − 4 = [15].” An old frame's ___ stays a blank. No general stem.
     In the PDF view the same sentence is a blue "Students say" card in the Guide panel (guide3.js).
   Both sit in one layer over the slide (#stemLayer, no taps: the pens draw through it). The slide's fill area
   (player.js fillSlide) is told to leave their room (CSS variables on the section), so the problem still fills, large
   and centered, the rest of the slide. Grid slides (warm-up, check and exit boxes) keep their whole space: no stems.
   Two switches in More (each can be pinned to the toolbar): "I can" line (on by default) and "Say it" strip (on by default
   when My class has the ELL group, else off); once a teacher sets one, it is remembered on this device (localStorage
   awsajPlayer:stemsIcan / stemsSay). Automated test browsers keep both off unless the URL asks for ?stems=1. */
(function () {
  'use strict';
  if (window.AwsajStems) return;
  const root = document.documentElement, LSK = 'awsajPlayer:stems';
  // two switches (Tim, 4 Dec): "I can" and "Say it". ?stems=1 / ?stems=0 sets both (tests).
  // I can: on by default. Say it: on by default when My class has the ELL group (awsaj_class.groups has "ell"), else off,
  // until the teacher sets it; then the teacher's choice is remembered. Automated browsers: both off unless ?stems=1.
  const LSI = 'awsajPlayer:stemsIcan', LSS = 'awsajPlayer:studentsSay';     // Students say: its own key (the old Say it choice does not carry over)
  const lsGet = k => { try { return localStorage.getItem(k); } catch (e) { return null; } };
  const lsSet = (k, v) => { try { localStorage.setItem(k, v); } catch (e) { } };
  const Q = (location.search.match(/[?&]stems=(\w+)/) || [])[1];
  const WD = navigator.webdriver && Q !== 'auto';     // ?stems=auto: the teacher defaults, choices cleared (tests)
  (() => { const q = Q;
    if (q === 'auto') { try { localStorage.removeItem(LSI); localStorage.removeItem(LSS); localStorage.removeItem(LSK); } catch (e) { } return; }
    if (q) { const v = q === '0' || q === 'off' ? 'off' : 'on'; lsSet(LSI, v); lsSet(LSS, v); }
    const old = lsGet(LSK); if (old && !lsGet(LSI)) lsSet(LSI, old); })();          // the one switch before: keeps its I can choice
  let icanOn = (() => { const v = lsGet(LSI); return v ? v === 'on' : !WD; })();
  // Class echo is a button now (Tim, 14 Dec: "having the banner there the whole time is too much"): the 4th chip in the
  // Guide's Best tools row shows the strip for THIS problem; moving to another problem hides it again. The old always-on
  // strip stays as a More switch ("Class echo always on"), off by default; its own key, so the old default does not carry over.
  const LSA = 'awsajPlayer:echoAlways';
  let sayOn = (() => { const v = lsGet(LSA); return v ? v === 'on' : false; })();     // always on (More switch)
  if (/[?&]stems=(1|on)\b/.test(location.search)) sayOn = true;                          // tests that ask for the strip keep it
  let echoAt = '';                                                                     // the problem the Class echo button opened
  let on = icanOn || sayOn || !WD;     // the stem layer is ready for the Class echo button (test browsers: only when asked)
  const S = window.AwsajStems = { on: () => on, ican: () => icanOn, say: () => sayOn };
  const L = window.LESSON || {};
  const CELLS = '.w4grid > .wcell, .agrid > .acell, .cgrid > .ccell, .egrid > .ecell';
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  // ___ (any run of 2+ underscores) -> a blank to say aloud
  const GEN = 'I know ___ because ___.';
  const GEO = { gap: 8, ican: 46, sayH: 88, sayB: 14, frH: 16 };      // sayH: room for a two-line Students say script      // slide px (1600 x 900)

  // the lesson's objective (studentIntro: "In this lesson we will find the heavier one and the lighter one." -> "find the
  // heavier one and the lighter one"), so it never contradicts a slide (the Title slide's line can name one side only:
  // "I can find the heavier one." over "Which is lighter?"); else the Title slide's "I can"
  function ican() {
    const si = String(L.studentIntro || L.student_intro || '').replace(/<\/?[a-z][^>]*>/gi, '').trim().split(/(?<=[.!?])\s(?=[^a-z])/)[0];      // "use a.m. and p.m. We say ...": a.m. ends no sentence
    const m = si.match(/^\W*in this lesson,? we (?:will|are going to) (.+?)[.!]?\s*$/i);      // the last sign stays: "+ and =", "<, > and =", "(÷ 2)"
    if (m) return m[1].trim().replace(/\b([ap]\.m)$/, '$1.');
    const t = document.querySelector('#stage section[data-sec="Title"] .ican');
    let s = (t && t.textContent.trim()) || L.ican || L.iCan || '';
    return s.replace(/^\s*I can\s*/i, '').trim();
  }
  // this slide's ELL frame: the quoted line with a blank in the "ELL access" part of its Guide note
  function ellStem(i, pick) {
    const raw = (L.guideSlides || [])[i] || ''; if (!raw) return '';
    const box = document.createElement('div'); box.innerHTML = raw;
    const qs = box.querySelectorAll('.gq'); const host = qs.length ? (qs[Math.max(0, pick)] || qs[0]) : box;
    const out = [];
    [...host.querySelectorAll('h4, h5, .gsub, b, strong')].filter(h => /^\s*ell/i.test(h.textContent)).forEach(h => {
      let n = h.tagName === 'H4' || h.tagName === 'H5' ? h.nextElementSibling : h.parentElement;
      for (let k = 0; n && k < 3 && !/^H[45]$/.test(n.tagName); k++, n = n.nextElementSibling) out.push(n.textContent);
    });
    return sayOf(out.join(' '));
  }
  // the Students say sentence in an ELL line: the first quote with a blank or an [answer], else the first quote
  function sayOf(txt) {
    const quotes = [...String(txt || '').matchAll(/[“"]([^”"]{3,300})[”"]/g)].map(m => m[1].trim().replace(/\s+/g, ' ')).filter(q => q !== GEN);
    return quotes.find(x => /_{2,}|\[[^\]]+\]/.test(x)) || quotes[0] || '';
  }
  // the sentence as HTML: numbers bold blue; [answer] bold blue; ___ a blank. '' when there is no sentence
  // Tim, 22 Dec: "I want the answer to always be shown on the echo", so every Class echo (ELL box, strip, PDF banner) comes
  // filled in. false = blanks until Show answer or Next, as from 11 to 22 Dec
  const ALWAYS = true;
  // a fraction is stacked, as on the slides (27 Dec: "5 2/3" on one line can be read as 52/3); a whole number
  // stays on the same line as its fraction. The slash stays in the text, unseen, so copied or read-aloud words are still 2/3
  const stack = (n, d) => `<span class="st-fr"><span class="fn">${n}</span><span class="st-sl">/</span><span class="fd">${d}</span></span>`;
  const FR = /(^|[^\d/.,])(?:(\d{1,4})(\s))?(\d{1,4})\/(\d{1,4})(?![\d/])/g;
  const PART = '(?:\\[\\d{1,4}\\]|\\d{1,4}|_{2,})', PARTFR = new RegExp(`^(${PART})\\/(${PART})$`);      // 1/[4], [30]/100, ___/4: one part is the answer
  const SPLIT = new RegExp(`((?<![\\d/.,])${PART}\\/${PART}(?![\\d/])|\\[[^\\]]+\\]|_{2,}|\\s*\\|\\s*|\\s+\\/\\s+|\\*[^*]+\\*)`);
  function sayHtml(q, shown) {
    if (!q) return '';
    shown = shown || ALWAYS;
    if (!shown && !/_{2,}|\[[^\]]+\]/.test(q)) return '';
    q = q.replace(/\s+/g, ' ');
    const B = n => `<span class="st-n">${n}</span>`, plain = t => esc(t).replace(/\d+(?:[.,]\d+)*/g, B);
    const cutFr = (t, f, one) => { let out = '', at = 0; for (const m of t.matchAll(FR)) { out += f(t.slice(at, m.index) + m[1]) + (m[2] ? `<span class="st-mx">${one(m[2])} ` : '') + one(stack(m[4], m[5])) + (m[2] ? '</span>' : ''); at = m.index + m[0].length; } return out + f(t.slice(at)); };
    const num = t => cutFr(t, plain, B), ans = t => cutFr(t, esc, x => x);
    // a script has two lines, the idea and then the answer, split by " | "; " / " splits a line into short echo chunks
    // (the teacher says a chunk, the class echoes it); *word* is the key word, in bold
    return q.split(SPLIT).map(part => {
      const p2 = PARTFR.exec(part);
      if (p2) { const one = x => /^_/.test(x) || (x[0] === '[' && !shown) ? '<span class="st-blank"></span>' : `<span class="st-n${x[0] === '[' ? ' st-ans' : ''}">${x.replace(/[[\]]/g, '')}</span>`; return `<span class="st-n">${stack(one(p2[1]), one(p2[2]))}</span>`; }
      if (/^\s*\|\s*$/.test(part)) return '<br>';
      if (/^\s+\/\s+$/.test(part)) return '<span class="st-cut"></span>';     // " / ": the next echo chunk (Tim: short chunks the class can echo)
      if (/^\*[^*]+\*$/.test(part)) return `<b class="st-key">${num(part.slice(1, -1))}</b>`;
      if (/^_{2,}$/.test(part)) return '<span class="st-blank"></span>';
      const m = part.match(/^\[([^\]]+)\]$/);
      if (m) return shown ? `<span class="st-n st-ans">${ans(m[1])}</span>` : '<span class="st-blank"></span>';
      return num(part);
    }).join('');
  }
  const ansOn = () => { try { const A = P && P.answer; return !!(A && A.has && A.has() && A.shown()); } catch (e) { return false; } };
  // Next fills the answers in first (Tim, 11 Dec: "until show answer OR until you click through to the next problem"):
  // the first Next on a problem whose script still has blanks reveals them; the next Next moves on. Off while ALWAYS is
  // true: nothing is hidden, so Next moves on at once
  let revealedAt = '';
  const where = () => { try { const m = P.nav.mode(); if (m === 'sheet') { const q = P.nav.sheetQ(); return 'sheet:' + (q ? q.q : ''); } return 'slide:' + cur() + ':' + (P.pick ? P.pick() : ''); } catch (e) { return ''; } };
  // a warm-up box shows its answer in the box itself (warmans.js .wshow), so Show answer there fills that box's script
  const boxOn = () => { try { if (P.nav.mode() !== 'slides') return false; const c = P.slides[cur()].querySelectorAll('.wcell')[Math.max(0, P.pick ? P.pick() : 0)]; return !!c && c.classList.contains('wshow'); } catch (e) { return false; } };
  const ansShown = () => ansOn() || boxOn() || (revealedAt && revealedAt === where());
  const echoOn = () => sayOn || (!!echoAt && echoAt === where());     // the strip shows: always on, or opened for this problem

  let layer, P;
  const cur = () => { try { return P.nav.cur(); } catch (e) { return 0; } };
  const secOn = () => (P && P.slides && P.slides[cur()]) || document.querySelector('#stage section.on');
  const usable = sec => sec && !/^(Title|Where we are)$/.test(sec.dataset.sec) && !sec.querySelector(CELLS) && document.body.classList.contains('fill');
  // the title bar's bottom (slide px); a hidden slide is shown for a moment, unseen, to measure it (as player.js does)
  function barBottom(sec) {
    const bar = sec.querySelector(':scope > .bar'); if (!bar) return 20;
    if (bar.offsetHeight) return bar.offsetTop + bar.offsetHeight;
    const css = sec.style.cssText;
    sec.style.cssText = css + ';display:block!important;visibility:hidden!important';
    const v = bar.offsetTop + bar.offsetHeight; sec.style.cssText = css;
    if (v) return v;
    // the whole stage is hidden (the lesson opened in the PDF view): no layout to measure, so read the bar's own CSS
    // (Tim, 6 Dec: on "Explore length" the I can line then sat on the first vocab card, its room reserved for a 20 px bar)
    const cb = getComputedStyle(bar), cs = getComputedStyle(sec);
    return (parseFloat(cs.paddingTop) || 0) + (parseFloat(cb.marginTop) || 0) + (parseFloat(cb.height) || 0) || 20;
  }
  // the Class echo strip's room at the bottom: only while the strip shows on the slide. A sentence with no blank shows
  // once the answer is shown, so until then the problem keeps that height (the G1 mass bags shrank to 0.66 of the width
  // under an empty band); draw() sets it again when the strip comes or goes, and the slide is filled again
  // the strip's height: a line with a stacked fraction is taller
  const sayH = sh => GEO.sayH + (sh ? String(sh).split('<br>').filter(l => l.includes('st-fr')).length * GEO.frH : 0);
  const botFor = sh => (sh ? GEO.sayB + sayH(sh === true ? '' : sh) + 12 : 14) + 'px';
  const sayNow = i => { const raw = (L.guideSlides || [])[i] || ''; if (!raw) return false;
    const n = (raw.match(/class="gq\b/g) || []).length;
    for (let k = 0; k < Math.max(1, n); k++) if (sayHtml(ellStem(i, k), false)) return true;
    return false; };
  // the Mastery Practice slides fill the slide (anchor chart, work space): no "I can" line there, it sat on the chart's title
  // the homework's quick facts and problems from before are not today's goal: no line there (Audit 3, E17)
  const icanFor = sec => icanOn && !(sec && (sec.dataset.ms || /^(Facts|Before)$/.test(sec.dataset.part || '')));
  const topFor = (bb, sec) => (icanFor(sec) ? bb + GEO.gap + GEO.ican + 8 : bb + 14) + 'px';
  // every slide that takes stems leaves their room (set before it is filled, so the fill counts it)
  function reserve() {
    (P.slides || []).forEach((sec, i) => {
      const u = on && usable(sec);
      sec.classList.toggle('st', !!u);
      if (!u) { sec.style.removeProperty('--st-top'); sec.style.removeProperty('--st-bot'); return; }
      const bb = barBottom(sec);
      sec.style.setProperty('--st-top', topFor(bb, sec));     // off: the fill's own top / bottom
      sec.style.setProperty('--st-bot', botFor((sayOn || (echoAt && echoAt.startsWith('slide:' + i + ':'))) && sayNow(i)));
    });
  }
  // PDF view (Tim, 11 Dec): a large Students say banner for the focused problem (the yellow frame), over the PDF area,
  // on the half away from that problem so it never covers it
  let banner;
  function drawBanner(mode) {
    if (!banner) { banner = document.createElement('div'); banner.id = 'stemBanner'; banner.setAttribute('aria-live', 'polite'); banner.hidden = true; document.body.appendChild(banner); }
    const q = mode === 'sheet' && echoOn() ? sheetStem() : '', sh = q ? sayHtml(q, ansShown()) : '';
    const sheet = document.getElementById('sheet');
    if (!sh || !sheet || !sheet.offsetHeight) { banner.hidden = true; return; }
    const a = sheet.getBoundingClientRect(), g = document.getElementById('guide'), gr = g && g.offsetWidth ? g.getBoundingClientRect() : null;
    const right = gr && gr.left > a.left + 200 ? Math.min(a.right, gr.left) : a.right;
    const f = document.querySelector('.sfocus'), fr = f && f.getBoundingClientRect();
    const top = !!fr && (fr.top + fr.bottom) / 2 > (a.top + a.bottom) / 2;     // the problem is low: the banner goes up
    banner.className = /<br>/.test(sh) ? 'sb-two' : '';
    // clear of the pens (Full screen is the last one) and above the English and Arabic buttons (wordproblem.js)
    const left = Math.max(a.left, 76), wp = document.querySelector('.wp-pdf.wp-dock'), end = wp ? wp.getBoundingClientRect().top - 8 : a.bottom - 12;
    banner.style.cssText = `left:${Math.round(left + 16)}px;width:${Math.round(right - left - 32)}px;` + (top ? `top:${Math.round(a.top + 12)}px` : `bottom:${Math.round(innerHeight - end)}px`);
    banner.innerHTML = `<b>Class echo</b><span class="st-own">${sh}</span>`;
    banner.hidden = false;
  }
  S.banner = () => drawBanner(P && P.nav ? P.nav.mode() : 'slides');
  // change the class only when it differs: classList.remove always writes the attribute, and the slides' class observer
  // would then call draw again, for ever
  const setHas = (x, v) => { if (x && x.classList.contains('st-has') !== v) x.classList.toggle('st-has', v); };
  function draw() {
    if (!layer) return;
    chip();
    const sec = secOn(), mode = P && P.nav ? P.nav.mode() : 'slides';
    drawBanner(mode);
    (P.slides || []).forEach(x => x !== sec && setHas(x, false));
    if (!on || mode !== 'slides' || !usable(sec)) { layer.hidden = true; if (sec) setHas(sec, false); return; }
    const bb = barBottom(sec);
    // the room is the line's own: if it was set aside for another bar height (measured while the slides were hidden),
    // set it again from the bar as drawn and fill the slide again, so the content starts below the line
    if (sec.classList.contains('st') && sec.style.getPropertyValue('--st-top') !== topFor(bb, sec)) { sec.style.setProperty('--st-top', topFor(bb, sec)); try { P.show(cur()); } catch (e) { } }
    const side = sec.querySelector(':scope > .badge.pb') ? 110 : 50;
    const ic = ican(), st = ellStem(cur(), P.pick ? P.pick() : -1), sh = sayHtml(st, ansShown());
    const sayV = echoOn();
    if (sec.classList.contains('st') && sec.style.getPropertyValue('--st-bot') !== botFor(sayV && sh)) {
      sec.style.setProperty('--st-bot', botFor(sayV && sh)); try { P.refit(); } catch (e) { } }
    // the strip carries the answer: the green answer banner stays off this slide, so nothing covers the problem
    setHas(sec, !!(sayV && sh));
    layer.hidden = false;
    // the strip ends before the slide's Feedback and + buttons (22 px each on screen at any zoom), so it never hides them
    layer.innerHTML = (ic && icanFor(sec) ? `<div class="st-ican" style="top:${bb + GEO.gap}px;left:${side}px;right:50px;height:${GEO.ican}px"><b>I can</b><span>${esc(ic)}</span></div>` : '') +
      (sayV && sh ? `<div class="st-say${/<br>/.test(sh) ? ' st-two' : ''}" style="bottom:${sayBottom(sec)}px;left:50px;right:max(50px, calc(60px * var(--pm-slide-u, 0)));height:${sayH(sh)}px"><b>Class echo</b><span class="st-own">${sh}</span></div>` : '');
  }
  // the green answer banner (Show answer) sits at the foot of the slide: the strip then goes just above it
  function sayBottom(sec) {
    const a = ansShown() && sec && [...sec.querySelectorAll('.answer')].find(e => !e.hidden && e.offsetHeight);
    if (!a) return GEO.sayB;
    const st = document.getElementById('stage').getBoundingClientRect(), k = st.width / 1600 || 1, r = a.getBoundingClientRect();
    return Math.max(GEO.sayB, Math.round(900 - (r.top - st.top) / k + 8));
  }
  // the focused problem's script in the PDF view: its note in guideProblems (the same note the Guide shows there)
  function sheetStem() {
    try { const q = P.nav.sheetQ(), gp = q && (L.guideProblems || {})[q.q]; if (!gp || !gp.html) return '';
      const box = document.createElement('div'); box.innerHTML = gp.html;
      const h = [...box.querySelectorAll('h4')].find(x => /^\s*ell/i.test(x.textContent));
      return h && h.nextElementSibling ? sayOf(h.nextElementSibling.textContent) : ''; } catch (e) { return ''; }
  }
  const curStem = () => { const m = P && P.nav ? P.nav.mode() : 'slides'; return m === 'sheet' ? sheetStem() : ellStem(cur(), P.pick ? P.pick() : -1); };
  const hidden = () => { if (ALWAYS) return false; const q = curStem(); return !!q && /\[[^\]]+\]/.test(q) && !ansShown(); };
  function reveal() { revealedAt = where(); draw(); if (window.AwsajGuide3 && window.AwsajGuide3.sched) window.AwsajGuide3.sched(); }
  function refill() { reserve(); try { P.show(cur()); } catch (e) { } draw(); }
  function set(which, v) {
    if (which === 'ican') { icanOn = !!v; lsSet(LSI, icanOn ? 'on' : 'off'); } else { sayOn = !!v; lsSet(LSA, sayOn ? 'on' : 'off'); if (!sayOn) echoAt = ''; }
    on = icanOn || sayOn || !WD;
    root.classList.toggle('stems', on); refill();
    if (P && P.nav) P.nav.toast(which === 'ican' ? (icanOn ? '"I can" is on the slides.' : '"I can" is off.') : (sayOn ? 'Class echo is always on.' : 'Class echo: tap it in Best tools.'));
  }
  // the Class echo button: the 4th chip of the Guide's Best tools row (Tim, 14 Dec: "always the 4th tool"); it comes after
  // the problem's tools (at most 3), so it is 4th when the row is full. Only on problems that have a script.
  const ICON = '<svg class="gbe-i" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8"/><path d="M8 13h5"/></svg>';
  const hasScript = () => { try { return !!curStem(); } catch (e) { return false; } };
  // the numbers after the best tools: Class echo, then the problem's other tools (.g3xt, guide3.js joinTools)
  function numTools(row) {
    let n = row.querySelectorAll('.gbb:not(.gbecho):not(.g3xt)').length;
    row.querySelectorAll('.gbecho, .g3xt').forEach(b => { const num = b.querySelector('.gbn'); n++; if (num && num.textContent !== String(n)) num.textContent = n; });
  }
  function chip() {
    const top = document.querySelector('#guide > .gbest-top, #guideBody > .gbest-top');
    document.querySelectorAll('.gbecho').forEach(b => { if (!top || !top.contains(b)) b.remove(); });
    if (!top) return;
    const row = top.querySelector('.gbrow'); if (!row) return;
    let b = row.querySelector('.gbecho');
    if (!hasScript()) { if (b) b.remove(); numTools(row); return; }
    if (!b) {
      b = document.createElement('button'); b.type = 'button'; b.className = 'gbb gbecho';
      b.title = 'Class echo: the teacher says it, the class echoes it. Tap to show or hide it for this problem.';
      b.innerHTML = '<span class="gbn"></span>' + ICON + '<span class="gbt">Class echo</span>';
      b.onclick = e => { e.stopPropagation(); toggleEcho(); };
      const np = row.querySelector('.g3xt, .gbnp'); np ? row.insertBefore(b, np) : row.appendChild(b);
    }
    numTools(row);
    const v = echoOn();
    if (b.classList.contains('on') !== v) b.classList.toggle('on', v);
    if (b.getAttribute('aria-pressed') !== String(v)) b.setAttribute('aria-pressed', String(v));
  }
  function toggleEcho() {
    if (echoOn()) { if (sayOn) { set('say', false); } echoAt = ''; }
    else echoAt = where();
    try { P.refit(); } catch (e) { }
    draw(); if (window.AwsajGuide3 && window.AwsajGuide3.sched) window.AwsajGuide3.sched();
  }
  Object.assign(S, { set, chip, numTools, toggleEcho, echoOn: () => echoOn(), hasScript, toggleIcan: () => set('ican', !icanOn), toggleSay: () => set('say', !sayOn), draw, sayOf, sayHtml, ansShown, reveal, sheetStem });

  let tries = 0;
  (function wait() {
    P = window.AwsajPlayer;
    if (!(P && P.nav && P.slides && document.getElementById('stage')) && tries++ < 200) return setTimeout(wait, 50);
    if (!P || !P.nav) return;
    root.classList.toggle('stems', on);
    layer = document.createElement('div'); layer.id = 'stemLayer'; layer.setAttribute('aria-live', 'polite'); layer.hidden = true;
    document.getElementById('stage').appendChild(layer);
    if (on) refill(); else draw();
    // Next (button, arrow keys, Page Down) first fills in the answers of a script with blanks (only when ALWAYS is false)
    const wantsReveal = () => { if (!echoOn()) return false; const m = P.nav.mode();
      if (m === 'sheet' ? !(banner && !banner.hidden) : !(document.querySelector('#stemLayer:not([hidden]) .st-say'))) return false; return hidden(); };
    const step0 = P.step;
    if (step0) P.step = d => { if (d > 0 && wantsReveal()) return reveal(); return step0(d); };
    window.addEventListener('keydown', e => {
      if (!['ArrowRight', 'ArrowDown', 'PageDown'].includes(e.key) || e.altKey || e.ctrlKey || e.metaKey) return;
      if (e.target && e.target.closest && e.target.closest('input, textarea, select, [contenteditable]')) return;
      if (wantsReveal()) { e.preventDefault(); e.stopImmediatePropagation(); reveal(); }
    }, true);
    document.addEventListener('click', e => { if (e.target.closest && e.target.closest('#next') && wantsReveal()) { e.preventDefault(); e.stopImmediatePropagation(); reveal(); } }, true);
    window.addEventListener('resize', () => draw());
    (document.getElementById('sheet') || document).addEventListener('scroll', () => drawBanner(P.nav.mode()), { passive: true, capture: true });
    // a new slide or a new picked problem: draw again
    const mo = new MutationObserver(() => draw());
    P.slides.forEach(s => mo.observe(s, { attributes: true, attributeFilter: ['class'] }));
    document.addEventListener('click', () => setTimeout(draw, 30), true);
    document.addEventListener('keyup', () => setTimeout(draw, 30));
    // More > Stems (simplebar.js)
    const add = () => { if (!window.AwsajBar) return;
      window.AwsajBar.add({ id: 'ican', g: 'Lesson', label: '"I can" line', ic: 'notepad-text', title: '"I can" under the slide title: show or hide', run: () => S.toggleIcan(), active: () => icanOn, avail: () => true });
      window.AwsajBar.add({ id: 'sayit', g: 'Lesson', label: 'Class echo always on', ic: 'message-square', title: 'Class echo on every problem without tapping its Best tools button', run: () => S.toggleSay(), active: () => sayOn, avail: () => true }); };
    if (window.AwsajBar) add(); else setTimeout(add, 1500);
  })();
})();
