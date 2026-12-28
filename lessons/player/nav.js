/* Awsaj lesson player: top bar with ☰ Contents and 🖨 Print (Tim, 24 Nov).
   Load after player.js (and nav.css after player.css).
   Contents (C): every part of the lesson (Warm-up, Check, Learn, I Do, We Do, You Do, Exit ticket, Extra Practice) with its
     problems. A click goes to that slide (and picks the problem) in the slides, or to that problem on the student sheet.
     Extra Practice on the sheet opens the Extra Practice PDF.
   Print (Shift+P): Student sheet, Extra Practice (PDF, printed as they are), the sheet with my writing (sheet view), and
     Teacher wording for the lesson, for Extra Practice, or both: an A4 document built here from window.LESSON
     (student lines first, then the colored Guide D blocks, a small copy of each problem).
   Uses window.AwsajPlayer.nav (player.js) to move; without it, it reloads the page at #slide=N. */
(function () {
  'use strict';
  if (window.AwsajNav || !document.getElementById('bar')) return;
  const L = window.LESSON || {};
  const TOP = 52;
  window.AwsajNav = { top: TOP };
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const PLAYER_DIR = HERE ? HERE.slice(0, HERE.lastIndexOf('/') + 1) : '../player/';
  const $ = id => document.getElementById(id);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const nav = () => (window.AwsajPlayer || {}).nav;
  const toast = t => { const n = nav(); if (n && n.toast) n.toast(t); };

  /* ---------- the lesson's parts and problems ---------- */
  const slides = [...document.querySelectorAll('#stage section')];
  const barOf = s => ((s.querySelector('.bar span') || {}).textContent || '').trim();
  const XP0 = slides.findIndex(s => /Extra Practice/i.test(barOf(s)));
  const isXpSlide = i => XP0 >= 0 && i >= XP0 && /Extra Practice/i.test(barOf(slides[i]));
  // Mastery Practice (mastery.js): its slides and its exit ticket, after Extra Practice
  const isMsSlide = i => !!(slides[i] && slides[i].dataset.ms);
  const PROB_SEL = '.wcell, .acell, .ccell, .ylist > li, .ecell';
  const GP = L.guideProblems || {}, SMAP = L.sheetMap || [];
  // a page that is not a lesson (the paper player, lessons/paper/) names its own parts; ONE: parts with one problem per slide
  const PARTS = L.parts || [['Warm-up', 'Warm-up', 'warm'], ['Where we are', 'Where we are', 'where'], ['Check', 'Check', 'pre'], ['Learn', 'Learn', 'learn'], ['I Do', 'I Do', 'ido'],
    ['We Do', 'We Do', 'wedo'], ['You Do', 'You Do', 'youdo'], ['Exit', 'Exit ticket', 'exit']];
  const COLORS = { 'Warm-up': '#D9731A', 'Where we are': '#1F4E8C', Check: '#6A4C93', Learn: '#1E8C80', 'I Do': '#1F5FA8', 'We Do': '#2E7D32', 'You Do': '#B8860B', Exit: '#C0392B', XP: '#8E3B8E', HW: '#1E6B2E' };
  const isXpLabel = l => /^Extra Practice/i.test(l || '');
  const num = k => +((k.match(/-(\d+)$/) || [])[1] || 0);
  const cleanText = el => { if (!el) return ''; const c = el.cloneNode(true); c.querySelectorAll('.badge, .aval, .a, svg, img, .pm').forEach(x => x.remove());   // .pm = a problem's own Feedback and + buttons (probmenu.js)
    c.querySelectorAll('.sfrac').forEach(f => { const n = f.querySelector('.fn'), m = f.querySelector('.fd'), p = f.previousSibling; if (n && m) f.replaceWith((p && /\d$/.test(p.textContent) ? ' ' : '') + n.textContent.trim() + '/' + m.textContent.trim()); });   // a stacked fraction is "3/8", never "38"
    c.querySelectorAll('.wtag').forEach(x => x.after(': ')); c.querySelectorAll('div, p, li, br, small').forEach(x => x.after(' '));
    return c.textContent.replace(/\s+/g, ' ').trim(); };
  const slideText = i => { const s = slides[i]; if (!s) return ''; return cleanText(s.querySelector('.prompt, .frame, .rule')); };
  const colorOf = (name, idx) => { const s = slides[idx]; const b = s && s.querySelector('.bar'); return (b && b.style.background) || COLORS[name] || '#455'; };
  const smapOf = q => SMAP.find(m => m.q === q) || null;

  // Homework (homework.js): its slides, the lesson's last part
  const isHwSlide = i => !!(slides[i] && slides[i].dataset.sec === 'Homework');
  function build() {
    const toc = [];
    PARTS.forEach(([sec, title, pfx]) => {
      const idx = slides.map((s, i) => i).filter(i => slides[i].dataset.sec === sec && !isXpSlide(i) && !isMsSlide(i));
      const probSlide = idx.find(i => slides[i].querySelectorAll(PROB_SEL).length);
      const keys = Object.keys(GP).filter(k => k.startsWith(pfx + '-') && !isXpLabel(GP[k].label)).sort((a, b) => num(a) - num(b));
      const items = [];
      if (pfx === 'ido' || pfx === 'wedo' || (L.onePerSlide || []).includes(pfx)) {
        const n = Math.max(keys.length, idx.length);
        for (let k = 0; k < n; k++) { const key = keys[k];
          items.push({ label: key ? GP[key].label : `${sec} ${k + 1}`, key, slide: idx[k] != null ? idx[k] : idx[0], sheet: key ? smapOf(key) : null,
            text: idx[k] != null ? slideText(idx[k]) : '' }); }
      } else if (pfx !== 'learn') {
        const cells = probSlide != null ? [...slides[probSlide].querySelectorAll(PROB_SEL)] : [];
        if (keys.length) keys.forEach((key, k) => items.push({ label: GP[key].label, key, slide: probSlide != null ? probSlide : idx[0], pick: probSlide != null ? k : null,
          sheet: smapOf(key), text: cleanText(cells[k]) || String(GP[key].intro || '').replace(/<[^>]+>/g, '') }));
        else {                                         // older lessons: one note for the whole warm-up; the slide's own boxes
          const ms = SMAP.filter(m => m.q === pfx), seen = {};
          cells.forEach((c, k) => { const b = ((c.querySelector('.badge') || {}).textContent || String(k + 1)).trim();
            seen[b] = (seen[b] || 0) + 1;
            const star = pfx === 'warm' && cells.length > 4 ? (seen[b] === 1 ? ' ★' : ' ★★') : '';
            items.push({ label: `${title === 'Exit ticket' ? 'Exit' : title} ${b}${star}`, key: pfx, slide: probSlide, pick: k, sheet: ms[k] || ms[0] || null, text: cleanText(c) }); });
        }
      }
      if (!idx.length && !items.length) return;
      const first = idx.length ? idx[0] : null;
      toc.push({ sec, title, pfx, color: colorOf(sec, first), slide: first, slides: idx, items,
        sheet: (items.find(x => x.sheet) || {}).sheet || SMAP.find(m => m.q === pfx || m.q.startsWith(pfx + '-')) || null });
    });
    // Extra Practice: the problems that did not fit on the sheet (slides at the end, and the Extra Practice PDF)
    const xk = Object.keys(GP).filter(k => isXpLabel(GP[k].label)).sort((a, b) => (+(GP[a].label.match(/\d+/) || [0])[0]) - (+(GP[b].label.match(/\d+/) || [0])[0]));
    const xs = slides.map((s, i) => i).filter(isXpSlide);
    if (xk.length || xs.length || L.extra) {
      const n = Math.max(xk.length, xs.length), items = [];
      for (let k = 0; k < n; k++) { const key = xk[k];
        items.push({ label: key ? GP[key].label : `Extra Practice ${k + 1}`, key, slide: xs[k] != null ? xs[k] : xs[0], xp: true, text: xs[k] != null ? slideText(xs[k]) : '' }); }
      toc.push({ sec: 'XP', title: 'Extra Practice', pfx: 'xp', color: xs.length ? colorOf('XP', xs[0]) : COLORS.XP, slide: xs.length ? xs[0] : null, slides: xs, items, xp: true });
    }
    // Mastery Practice: one entry per problem; its place in the PDF view is known once its pages are loaded there
    const ms = slides.map((s, i) => i).filter(isMsSlide);
    if (ms.length) {
      const items = ms.map(i => { const d = slides[i].dataset, key = d.msq || d.msc;
        return { label: d.msc ? 'Anchor chart ' + key.slice(7) : (GP[key] || {}).label || key, key, slide: i, get sheet() { return smapOf(key); }, text: slideText(i) }; });
      toc.push({ sec: 'MP', title: 'Mastery Practice', pfx: 'mastery', color: colorOf('MP', ms[0]), slide: ms[0], slides: ms, items, get sheet() { return items[0].sheet; }, ms: true });
    }
    const hs = slides.map((s, i) => i).filter(isHwSlide);
    if (hs.length) {
      const items = hs.map(i => { const key = slides[i].dataset.q;
        return { label: (GP[key] || {}).label || key, key, slide: i, get sheet() { return smapOf(key); }, text: cleanText(slides[i].querySelector('.pp-pr')) }; });
      toc.push({ sec: 'HW', title: 'Homework', pfx: 'hw', color: COLORS.HW, slide: hs[0], slides: hs, items, get sheet() { return items[0].sheet; }, hw: true });
    }
    return toc;
  }
  const TOC = build();

  /* ---------- furniture ---------- */
  document.body.classList.add('hasnav');
  const LU = (n, cls) => window.AwsajIcons ? window.AwsajIcons.svg(n, { cls: 'lu' + (cls ? ' ' + cls : '') }) : '';   // Lucide (vendor/lucide.js)
  const extraUrl = L.extra || '';
  document.body.insertAdjacentHTML('beforeend', `
<div id="navbar">
  <button id="navToc" class="nb nb-toc" title="Contents: go to any part or problem (C)" aria-haspopup="true"><span class="ni">${LU('list')}</span> Contents</button>
  <div id="navWhere" aria-live="polite"></div>
  <div id="navTitle">${esc(L.title || document.title)}${L.gradeName || L.grade ? ' <small>· ' + esc(L.gradeName || L.grade) + '</small>' : ''}</div>
  <button id="navPrint" class="nb nb-print" title="Print the student sheet, Extra Practice or the teacher wording (Shift+P)" aria-haspopup="true"><span class="ni">${LU('printer')}</span> Print</button>
</div>
<div id="navTocBox" class="navpop" role="dialog" aria-label="Contents"></div>
<div id="navPrintBox" class="navpop" role="menu" aria-label="Print"></div>`);
  const tocBox = $('navTocBox'), printBox = $('navPrintBox');
  // the sheet view's own Print (with my writing) lives in this menu now
  document.body.classList.add('navprint');

  let tocView = null;                               // 'slides' | 'sheet' (the Contents' own switch; defaults to the current view)
  const mode = () => { const n = nav(); return n ? n.mode() : (document.body.classList.contains('sheetmode') ? 'sheet' : 'slides'); };
  const curSlide = () => { const n = nav(); return n ? n.cur() : 0; };

  function hereKey() {                              // the part (and problem) on screen now
    if (mode() === 'sheet') { const n = nav(), q = n && n.sheetQ && n.sheetQ(); if (!q) return {};
      const part = TOC.find(p => p.items.some(it => it.sheet === q) || (p.pfx === q.q.split('-')[0])); return { part, item: part && part.items.find(it => it.sheet === q) }; }
    const c = curSlide(); const part = TOC.find(p => p.slides.includes(c));
    const pk = slides[c] && [...slides[c].querySelectorAll(PROB_SEL)].findIndex(x => x.classList.contains('picked'));
    const item = part && (part.items.find(it => it.slide === c && (it.pick == null || it.pick === pk)) || null);
    return { part, item };
  }
  function renderToc() {
    const v = tocView || mode(), h = hereKey();
    let html = `<div class="nph"><b>${LU('list')} Contents</b><span class="seg" role="group" aria-label="Go to it in">
      <button data-v="slides" class="${v === 'slides' ? 'on' : ''}">${LU('presentation')} Slides</button><button data-v="sheet" class="${v === 'sheet' ? 'on' : ''}">${LU('file-text')} Student sheet</button></span>
      <button class="npx" data-x="1" title="Close (Esc)" aria-label="Close">${LU('x')}</button></div><div class="npb"><div class="npnote">${v === 'slides'
        ? 'Tap a part or a problem to go to its slide.' : 'Tap a part or a problem to go to it on the student sheet.' + (extraUrl ? ' Extra Practice opens its own PDF.' : '')}</div>`;
    TOC.forEach((p, pi) => {
      const can = v === 'slides' ? p.slide != null : (p.xp ? !!extraUrl : !!p.sheet || p.items.some(it => it.sheet));
      const here = h.part === p;
      html += `<div class="ntp${here ? ' here' : ''}" style="--pc:${esc(p.color)}"><button class="ntsec" data-p="${pi}" ${can ? '' : 'disabled'}>` +
        `<span class="dot"></span>${esc(p.title)}${p.xp && v === 'sheet' ? ' <small>(opens the Extra Practice PDF)</small>' : ''}${here ? ' <small class="you">◀ you are here</small>' : ''}</button>`;
      if (p.items.length) html += '<div class="ntis">' + p.items.map((it, ii) => {
        const ok = v === 'slides' ? it.slide != null : (p.xp ? !!extraUrl : !!it.sheet);
        const lab = it.label.replace(/^(Warm-up|Check|I Do|We Do|You Do|Exit|Extra Practice|Homework) /, '');
        return `<button class="nti${h.item === it ? ' here' : ''}" data-p="${pi}" data-i="${ii}" ${ok ? '' : 'disabled'} title="${esc(it.label + (it.text ? ': ' + it.text : ''))}">${esc(lab)}</button>`;
      }).join('') + '</div>';
      html += '</div>';
    });
    tocBox.innerHTML = html + '</div>';
  }
  function go(p, it) {
    const v = tocView || mode(), n = nav();
    closeAll();
    if (v === 'sheet') {
      if (p.xp) { if (extraUrl) window.open(extraUrl + '#page=1', '_blank', 'noopener'); return; }
      const m = it ? it.sheet : p.sheet; if (!m) return;
      if (n) n.sheet(m); else { location.hash = 'sheet'; location.reload(); }
      return;
    }
    const i = it ? it.slide : p.slide; if (i == null) return;
    if (n) n.go(i, it && it.pick != null ? it.pick : -1); else { location.hash = 'slide=' + (i + 1) + '&slides'; location.reload(); }
  }
  tocBox.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.x) return closeAll();
    if (b.dataset.v) { tocView = b.dataset.v; return renderToc(); }
    const p = TOC[+b.dataset.p]; if (!p) return;
    go(p, b.dataset.i != null ? p.items[+b.dataset.i] : null);
  });

  /* ---------- print ---------- */
  const hasXpWords = TOC.some(p => p.xp && p.items.some(it => it.key));
  const lsGet = (k, d) => { try { const v = localStorage.getItem('awsajPlayer:' + k); return v === null ? d : v; } catch (e) { return d; } };
  const lsSet = (k, v) => { try { localStorage.setItem('awsajPlayer:' + k, v); } catch (e) { } };
  let twLayout = lsGet('twLayout', 'cards') === 'table' ? 'table' : 'cards';
  /* Print checklist (Tim, 25 Nov): tick the parts, then "Open in new tab": ONE document with them all, to print or save
     as a PDF from that tab. Parts: Warm-up / prerequisites, Lesson (student sheet), Extra Practice, Teacher wording
     (lesson / Extra Practice; Cards or Table). Presets: Lesson only (no warm-up, no Extra Practice), Everything.
     Sources: sheet.html / extra.html (the PDFs' HTML twins); a lesson with only PDFs gets its pages as pictures. */
  const PPARTS = [['warm', 'flame', 'Warm-up / prerequisites', 'The warm-up and the "what do I already know?" check'],
    ['lesson', 'file-text', 'Lesson (student sheet)', 'I Do, We Do, You Do and the exit ticket'],
    ['extra', 'plus', 'Extra Practice', 'More problems for early finishers or another day'],
    ['twl', 'speech', 'Teacher wording: Lesson', 'Every problem, with the Concrete/visual access cards'],
    ['twx', 'speech', 'Teacher wording: Extra Practice', 'The Extra Practice problems'],
    ['cards', 'hand', 'Cards and manipulatives', 'Answer cards and the concrete/visual pages'],
    ['mats', 'list', 'Materials list', 'What to get ready, and how many'],
    ['keys', 'check', 'Answer keys', 'The answers of the student sheet and Extra Practice, in red']];
  const hasStudent = !!(L.sheet || L.sheetHtml);
  const canPart = k => k === 'warm' || k === 'lesson' ? hasStudent : k === 'extra' ? !!(extraUrl || L.extraHtml) : k === 'twx' ? hasXpWords : k === 'keys' ? keyPages().length > 0 : k === 'cards' ? !!(L.cards || L.visual || L.visualHtml || (L.tools || []).length) : true;
  // the lesson pages with an answer key view (sheetkey.js, ?key)
  const keyPages = () => [[L.sheetHtml, 'Student sheet'], [L.extraHtml, 'Extra Practice']].filter(k => k[0]);
  let pick = (() => { try { const v = JSON.parse(lsGet('printPick', 'null')); if (v && typeof v === 'object') return v; } catch (e) { } return { warm: true, lesson: true, extra: false, twl: false, twx: false }; })();
  if (pick.lesson || pick.warm) pick.warm = pick.lesson = true;   // M19: one Student sheet row (warm-up + lesson)
  delete pick.keys;                                          // off each time: 1 key is enough, and never in the students' copies by accident
  const savePick = () => now || lsSet('printPick', JSON.stringify(Object.assign({}, pick, { keys: undefined })));
  /* ---------- student pages switches (printSt): which sections and support pages go in the document ---------- */
  const ST_SEC = [['warm', 'flame', 'Warm-up', 'The warm-up and the check'], ['ido', 'eye', 'I Do', 'The teacher shows'],
    ['wedo', 'group', 'We Do', 'We solve together'], ['youdo', 'pen-line', 'You Do', 'Students work alone'], ['exit', 'circle-check', 'Exit ticket', 'The last check']];
  // the sections the student sheet really has (its sec-* bars; the slides can have more, e.g. a PK sheet with only You Do)
  let stSheetSecs = null;
  const stHas = (() => { const s = new Set(TOC.map(p => p.pfx === 'pre' ? 'warm' : p.pfx));
    return k => k === 'warm' || (stSheetSecs ? stSheetSecs.has(k) : !TOC.length || s.has(k)); })();
  (() => { const src = L.sheetHtml || (/\.html?$/i.test(L.sheet || '') ? L.sheet : ''); if (!src) return;
    fetch(src).then(r => r.ok ? r.text() : '').then(t => { const m = [...t.matchAll(/class="bar sec-(\w+)/g)].map(x => x[1]); if (!m.length) return;
      stSheetSecs = new Set(m); if (now && !stHas(now.k)) endNow(); if (printBox.classList.contains('open')) renderPrint(); }).catch(() => { }); })();
  // support versions: No-pencil answer cards (L.cards, cards.pdf), Concrete / visual pages (L.visual / L.visualHtml, when a lesson has them)
  const ST_SUP = [['nowrite', 'scissors', 'No writing access: answer cards', 'Cut-out cards to hold up instead of writing', () => !!L.cards],
    ['visual', 'shapes', 'Concrete/visual access: pages', 'Picture and hands-on versions of the problems', () => !!(L.visual || L.visualHtml)]];
  let st = (() => { try { const v = JSON.parse(lsGet('printSt', 'null')); if (v && typeof v === 'object') return v; } catch (e) { } return {}; })();
  /* The part on screen (Dec 2026): Print opened in the lesson stands that part out ("On screen now") and checks only it, so one
     tap prints it. now = { k: the part, on: { part: checked } } while the menu is about that part. It is for this one time: the
     saved choices (printPick, printSt) stay as they were. No part of the sheet on screen (the title, Learn, a lesson row's Print
     on the site): now is null and the menu is as it was left. */
  let now = null, keptPick = null;
  const SEC_K = { 'Warm-up': 'warm', Check: 'warm', 'I Do': 'ido', 'We Do': 'wedo', 'You Do': 'youdo', Exit: 'exit', XP: 'extra' };
  const partKeys = () => ST_SEC.map(r => r[0]).filter(stHas).concat(canPart('extra') ? ['extra'] : []);
  const herePart = () => (hereKey().part || {}).sec;
  function endNow() { if (now) { pick = keptPick; now = null; } }
  function startNow(atPart) {
    endNow();
    const k = atPart && canPart('lesson') ? SEC_K[herePart()] : null; if (!k || !partKeys().includes(k)) return;
    keptPick = pick; pick = { warm: true, lesson: true }; now = { k, on: { [k]: true } }; ddOpen.stu = true; rowOpen.lesson = true;
  }
  const stOnIn = (n, k) => n && (k === 'extra' || ST_SEC.some(r => r[0] === k)) ? !!n.on[k] : k === 'visual' ? st[k] === true : st[k] !== false;
  const stOn = k => stOnIn(now, k);
  function stOptsHtml() {
    const rows = [], row = (k, ic, tt, sub) => `<label class="pp-row st-row"><input type="checkbox" data-st="${k}" ${stOn(k) ? 'checked' : ''}><span class="ic">${LU(ic)}</span><span><b>${tt}</b><small>${sub}</small></span></label>`;
    if (pick.warm && canPart('warm')) rows.push(row(...ST_SEC[0]));
    if (pick.lesson && canPart('lesson')) ST_SEC.slice(1).filter(([k]) => stHas(k)).forEach(r => rows.push(row(...r)));
    if (pick.extra && canPart('extra')) rows.push(row('extra', 'plus', 'Extra Practice', 'The Extra Practice pages'));
    if (rows.length) ST_SUP.filter(r => r[4]()).forEach(r => rows.push(row(...r.slice(0, 4))));
    return rows.length ? `<div class="st-opts" role="group" aria-label="Student pages"><div class="st-h">Student pages: switch parts on or off</div>${rows.join('')}</div>` : '';
  }
  /* ---------- print: teacher wording switches (what goes into the teacher wording; remembered as 'printTw') ---------- */
  const TW_SEC = { 'Warm-up': 'warm', Check: 'warm', Learn: 'ido', 'I Do': 'ido', 'We Do': 'wedo', 'You Do': 'youdo', Exit: 'exit', XP: 'xp' };
  const TW_PARTS = [['warm', 'Warm-up'], ['ido', 'I Do'], ['wedo', 'We Do'], ['youdo', 'You Do'], ['exit', 'Exit ticket'], ['xp', 'Extra Practice']];
  const TW_TOOLS = [['toolnotes', 'Tool notes', 'The "Best tools" and "Tools" lines'], ['toolpics', 'Tool pictures', 'Pictures of the tools, where the wording has them']];
  const TW_SUPS = [['sup', 'Additional supports', 'The concrete/visual support card'], ['ell', 'ELL access', 'Language help for English learners'],
    ['tier2', 'Tier 2-3 access', 'Small-step help for Tier 2-3 and SPED'], ['visual', 'Concrete/visual access', 'The Concrete and Visual parts of the support card'],
    ['nowrite', 'No writing access', 'The no-pencil way to answer, where the wording has it']];
  const TW_KEYS = TW_PARTS.concat(TW_TOOLS, TW_SUPS).map(x => x[0]);
  let twOpt = (() => { const o = {}; TW_KEYS.forEach(k => { o[k] = true; });
    try { const v = JSON.parse(lsGet('printTw', 'null')); if (v && typeof v === 'object') TW_KEYS.forEach(k => { if (typeof v[k] === 'boolean') o[k] = v[k]; }); } catch (e) { }
    return o; })();
  const saveTw = () => lsSet('printTw', JSON.stringify(twOpt));
  function twPreset(P) { TW_KEYS.forEach(k => { twOpt[k] = P === 'all' || TW_PARTS.some(x => x[0] === k); }); saveTw(); }
  function twOptsHtml() {
    const lw = pick.twl && canPart('twl'), xw = pick.twx && canPart('twx'); if (!lw && !xw) return '';
    const has = new Set(TOC.filter(p => p.xp ? xw : lw).map(p => TW_SEC[p.sec]).filter(Boolean));
    const sw = ([k, t, sub]) => `<label class="tw-sw"><input type="checkbox" role="switch" data-tw="${k}" ${twOpt[k] ? 'checked' : ''}><span class="tw-tr" aria-hidden="true"></span><span><b>${t}</b>${sub ? `<small>${sub}</small>` : ''}</span></label>`;
    const parts = TW_PARTS.filter(([k]) => has.has(k));
    return `<div class="tw-opts" role="group" aria-label="What the teacher wording includes"><div class="tw-h">${LU('settings')} What the teacher wording includes</div>` +
      `<div class="tw-pre" role="group" aria-label="Teacher wording presets"><button data-twpre="core">${LU('check')} Core only</button><button data-twpre="all">${LU('sparkles')} Everything</button></div>` +
      (parts.length ? `<div class="tw-g"><div class="tw-gh">${LU('list')} Lesson parts</div>${parts.map(sw).join('')}</div>` : '') +
      `<div class="tw-g"><div class="tw-gh">${LU('toolbox')} Tools</div>${TW_TOOLS.map(sw).join('')}</div>` +
      `<div class="tw-g"><div class="tw-gh">${LU('puzzle')} Supports</div>${TW_SUPS.map(sw).join('')}</div></div>`;
  }
  /* Print menu (M19, Tim 11 Dec, mockup C2): two drop menus, "For students" and "For the teacher"; each row is a tick
     box with its own small drop menu (Parts, Build, Choose, Cards / Table). One "Print what is ticked" button makes ONE
     document with every ticked row (openCombined). The Student sheet row is the warm-up, the lesson and the exit ticket
     (pick.warm + pick.lesson); its Parts switch sections off. Cards and manipulatives (pick.cards): answer cards
     (no writing access) and the concrete/visual pages, printed on their own or with the rest. */
  const ddOpen = { stu: true, tea: false };
  // printable manipulatives and the materials list (manip.js, loaded when the menu first opens)
  let manipP = null; const MP = () => window.AwsajManip;
  const loadManip = () => manipP || (manipP = new Promise(res => { if (MP()) return res(MP()); const sc = document.createElement('script');
    sc.src = PLAYER_DIR + 'manip.js'; sc.onload = () => { const r = (MP() && MP().ready) || Promise.resolve(); r.then(() => { res(MP()); if (printBox.classList.contains('open')) renderPrint(); }); }; sc.onerror = () => res(null); document.head.appendChild(sc); }));
  const mpOn = id => st['mp_' + id] !== false;
  const rowOpen = {};
  // the parts of the sheet with the one on screen first and largest
  const partName = k => k === 'extra' ? 'Extra Practice' : ST_SEC.find(r => r[0] === k)[2];
  const onParts = () => partKeys().filter(k => now.on[k]);
  const nowWords = () => { const o = onParts(); return !o.length ? 'No parts checked' : o.length === partKeys().length ? 'All parts' : o.length === 1 ? 'Only ' + partName(o[0]) : o.map(partName).join(', '); };
  function nowParts() {
    const box = k => `<input type="checkbox" data-st="${k}" ${now.on[k] ? 'checked' : ''}>`, rest = partKeys().filter(k => k !== now.k);
    return `<div class="pn-h"><span>Parts of the sheet</span>${onParts().length < partKeys().length ? '<button class="pn-all" data-nowall="1">Check all parts</button>' : ''}</div>` +
      `<label class="pn-now">${box(now.k)}<span><small>On screen now</small><b>${partName(now.k)}</b></span></label>` +
      (rest.length ? `<div class="pn-g">${rest.map(k => `<label>${box(k)}<span>${partName(k)}</span></label>`).join('')}</div>` : '');
  }
  function renderPrint() {
    loadManip();
    const sheetMode = mode() === 'sheet';
    const open = (url, t) => url ? `<a class="npo" href="${esc(url)}" target="_blank" rel="noopener">${t} ${LU('external-link', 'lu-s')}</a>` : '';
    const chev = on => LU(on ? 'chevron-down' : 'chevron-right');
    const dd = (k, ic, t, sub) => `<button class="pm-dd${ddOpen[k] ? ' on' : ''}" data-dd="${k}" aria-expanded="${!!ddOpen[k]}"><span class="ic">${LU(ic)}</span><span><b>${t}</b><small>${sub}</small></span><span class="cv">${chev(ddOpen[k])}</span></button>`;
    // a row: tick box (data-k), icon, words, and its own drop menu button (data-ro) with what it opens below
    const row = (k, ic, t, sub, menu, body) => { const ok = canPart(k), on = ok && (k === 'lesson' ? pick.lesson : pick[k]);
      return `<div class="pm-row${on ? ' on' : ''}${ok ? '' : ' off'}"><label><input type="checkbox" data-k="${k}" ${on ? 'checked' : ''} ${ok ? '' : 'disabled'}><span class="ic">${LU(ic)}</span><span><b>${t}</b><small>${ok ? sub : 'Not in this lesson'}</small></span></label>` +
        (menu && ok ? `<button class="pm-ro${rowOpen[k] ? ' on' : ''}" data-ro="${k}" aria-expanded="${!!rowOpen[k]}">${menu} ${LU(rowOpen[k] ? 'chevron-up' : 'chevron-down', 'lu-s')}</button>` : '') + '</div>' +
        (menu && ok && rowOpen[k] ? `<div class="pm-sub${now && k === 'lesson' ? ' pn' : ''}">${body()}</div>` : ''); };
    const sw = (k, t) => `<label class="pm-chip"><input type="checkbox" data-st="${k}" ${stOn(k) ? 'checked' : ''}><span>${t}</span></label>`;
    const hs = POP ? '' : herePart(), onS = sec => hs === sec ? ' pn-row' : '', tag = sec => hs === sec ? '<small class="pn-tag">On screen now</small>' : '';
    let h = `<div class="nph"><b>${LU('printer')} Print</b><button class="npx" data-x="1" title="Close (Esc)" aria-label="Close">${LU('x')}</button></div><div class="npb">`;
    // Number Fluency is on the screen: its own sheets come first, the lesson's papers under them (Tim 24 Dec)
    const NF = window.AwsajNF, np = NF && NF.prints && NF.prints();
    if (np) {
      const nb = ([k, t, s]) => `<button class="pm-nfb" data-nfp="${k}">${LU('printer')}<span><b>${esc(t)}</b><small>${esc(np.days > 1 && k !== 'ans' ? 'A new page each day' : s)}</small></span></button>`;
      h += `<div class="pm-nf" role="group" aria-label="Number Fluency sheets"><div class="pm-nfh">${LU('zap')}<span><b>Number Fluency</b><small>${esc(np.title)} · new problems of the same kind</small></span></div>` +
        (np.main.length ? `<div class="pm-nfg">${np.main.map(nb).join('')}</div>` : '<div class="npnote">Loading the sheets…</div>') +
        `<div class="pm-nfo"><span>Days</span><span class="pm-nfd" role="group" aria-label="How many days">${[1, 2, 3, 4, 5, 10].map(v => `<button data-nfd="${v}" class="${v === np.days ? 'on' : ''}" aria-pressed="${v === np.days}">${v}</button>`).join('')}</span><button class="pm-nfk${np.key ? ' on' : ''}" data-nfk="1" aria-pressed="${np.key}">${LU(np.key ? 'check' : 'x', 'lu-s')} Answer key</button></div>` +
        (np.more.length ? `<button class="pm-nfm" data-dd="nf" aria-expanded="${!!ddOpen.nf}">More kinds of sheet ${LU(ddOpen.nf ? 'chevron-up' : 'chevron-down', 'lu-s')}</button>${ddOpen.nf ? `<div class="pm-nfg">${np.more.map(nb).join('')}</div>` : ''}` : '') +
        `</div><div class="pm-mh">This lesson’s papers</div>`;
    }
    // the Short lesson (short.js): when it is on, its set comes first (teaching slides, assistant pages, student sheets)
    const SH = window.AwsajShort; if (SH && (SH.on() || (SH.menu && SH.menu())) && SH.printRows) h += SH.printRows();
    h += dd('stu', 'users', 'For students', 'Sheets, practice, cards');
    if (ddOpen.stu) {
      // Extra Practice is part of the student pages (Tim, 15 Dec): on by default, a Parts switch like the sections
      const xpIn = canPart('extra');
      h += row('lesson', 'file-text', 'Student sheet <em class="pm-today">For today</em>', (window.LESSON || {}).review ? 'The 8 problems' : now ? nowWords() : xpIn ? 'Warm-up, lesson, exit ticket and Extra Practice' : 'Warm-up, lesson and exit ticket', 'Parts',
        () => now ? nowParts() : `<div class="pm-chips">${ST_SEC.filter(([k]) => stHas(k)).map(([k, , t]) => sw(k, t)).join('')}${xpIn ? sw('extra', 'Extra Practice') : ''}</div>`);
      // the builder (regenbtns.js): a new sheet from this lesson's problem types, each at its own level
      const RG = window.AwsajRegen;
      if (RG && RG.list && RG.list.length) h += `<button class="pm-build" data-build="1">${LU('sparkles')}<span><b>Build an Extra Practice sheet</b><small>When students need easier or harder</small></span>${LU('chevron-right', 'lu-s')}</button>`;
      // Mastery Practice (mastery.js): its pages open in a new tab, to print there; the answer key is at the foot of the panel
      if (L.masteryHtml) h += `<a class="pm-build${onS('MP')}" style="text-decoration:none" href="${esc(L.masteryHtml)}&amp;print" target="_blank" rel="noopener">${LU('file-text')}<span>${tag('MP')}<b>Mastery Practice</b><small>For early finishers, or another day</small></span>${LU('external-link', 'lu-s')}</a>`;
      // Homework (homework.js): the paper opens in a new tab, to print there
      const HW = window.AwsajHomework, hw = HW && HW.print;
      if (hw) h += `<a class="pm-build${onS('HW')}" style="text-decoration:none" href="${esc(hw)}" target="_blank" rel="noopener">${LU('house')}<span>${tag('HW')}<b>Homework</b><small>To send home after the lesson</small></span>${LU('external-link', 'lu-s')}</a>`;
      const mps = MP() ? MP().forLesson(L) : [];
      h += row('cards', 'hand', 'Cards and manipulatives', 'Hands-on: ' + [L.cards ? 'Answer cards' : '', mps.length ? mps.slice(0, 2).map(m => m.name.toLowerCase()).join(', ') : '', 'materials list'].filter(Boolean).join(', '), 'Choose',
        () => `<div class="pm-chips">${ST_SUP.filter(r => r[4]()).map(([k, , t]) => sw(k, k === 'nowrite' ? 'Answer cards' : 'Concrete and visual pages')).join('')}` +
          `<label class="pm-chip"><input type="checkbox" data-st="mp___list" ${mpOn('__list') ? 'checked' : ''}><span>Materials list</span></label></div>` +
          (mps.length ? `<div class="pm-mh">Manipulatives for this lesson</div><div class="pm-mps">${mps.map(m => `<label class="pm-mp"><input type="checkbox" data-st="mp_${m.id}" ${mpOn(m.id) ? 'checked' : ''}><span class="pm-mpic">${MP().page(m.id, L)}</span><b>${esc(m.name)}</b><small>${esc(m.per)}</small></label>`).join('')}</div>` : ''));
    }
    // every answer key in one place (audit #27, 26 Dec): checked = printed after the pages above; Open one = its page in a new tab
    { const HW = window.AwsajHomework, link = (u, t) => u ? `<a class="pm-chip pm-key" href="${esc(u)}" target="_blank" rel="noopener"><span>${t}</span>${LU('external-link', 'lu-s')}</a>` : '';
      h += row('keys', 'check', 'Answer keys', 'Student sheet and Extra Practice, answers in red. Print 1 copy', 'Open one',
        () => `<div class="pm-chips">${keyPages().map(([u, t]) => link(u + '?key', t)).join('')}${link(L.masteryHtml ? L.masteryHtml + '&key' : '', 'Mastery Practice')}${link(HW && HW.printKey, 'Homework')}</div>`); }
    h += dd('tea', 'user', 'For the teacher', 'Teacher wording, materials list');
    if (ddOpen.tea) {
      const lay = () => `<div class="twlay" role="group" aria-label="Teacher wording layout"><button data-l="cards" class="${twLayout === 'cards' ? 'on' : ''}"><b>${LU('layout-grid')} Cards</b><small>2 per row · portrait</small></button>` +
        `<button data-l="table" class="${twLayout === 'table' ? 'on' : ''}"><b>${LU('table-2')} Table</b><small>a row per problem · landscape</small></button></div>` + twOptsHtml(true);
      h += row('twl', 'speech', 'Teacher wording: lesson', 'Every problem, with the access cards', 'Cards / Table', lay);
      h += row('twx', 'speech', 'Teacher wording: Extra Practice', 'The Extra Practice problems', '', null);
      h += row('mats', 'list', 'Materials list', 'What to get ready: manipulatives and how many', '', null);
    }
    const n = PPARTS.filter(([k]) => pick[k] && canPart(k) && !(now && /^(warm|lesson)$/.test(k) && !onParts().length)).length;
    // only one part of the sheet and nothing else: the button says its name
    const only = now && pick.lesson && onParts().length === 1 && !PPARTS.some(([k]) => pick[k] && canPart(k) && !/^(warm|lesson)$/.test(k)) ? partName(onParts()[0]) : '';
    h += `<button class="pp-go" data-go="1" ${n ? '' : 'disabled'}>${LU('printer')} Print ${only || 'what is checked'}<small>${n ? (POP ? 'See the pages, then print or save as PDF' : 'Opens in a new tab: print or save as PDF there') : 'Check at least one row'}</small></button>`;
    h += `<div class="pp-more">Open the PDF: ${open(L.sheet, 'Student sheet')}${extraUrl ? ' · ' + open(extraUrl, 'Extra Practice') : ''}</div>`;
    // the warm-up and exit ticket as papers of their own (partbar.js finds them); the lesson's own are in the Student sheet's Parts
    if (L.warmPaper || L.exitPaper) h += `<div class="pp-more">On their own: ${[open(L.warmPaper, 'Quick facts warm-up'), open(L.exitPaper, 'Exit ticket')].filter(Boolean).join(' · ')}</div>`;
    { const HW = window.AwsajHomework; if (HW && HW.print && HW.support) h += `<div class="pp-more">Homework: ${open(HW.support, 'Support level')}</div>`; }
    if (sheetMode && document.getElementById('printBtn')) h += `<div class="npi-row"><button class="npi" data-a="marked" role="menuitem"><span class="ic">${LU('pen-line')}</span><span><b>Student sheet with my writing</b><small>What is drawn on the sheet here, printed or saved as a PDF</small></span></button></div>`;
    printBox.innerHTML = h + '</div>';
  }
  printBox.addEventListener('change', e => {
    /* student pages switches (printSt) */
    const shc = e.target.closest('input[data-shortk]'); if (shc) { window.AwsajShort.setPrint(shc.dataset.shortk, shc.checked); return renderPrint(); }
    const sc = e.target.closest('input[data-st]'); if (sc && now && partKeys().includes(sc.dataset.st)) { now.on[sc.dataset.st] = sc.checked; if (sc.checked) pick.warm = pick.lesson = true; return renderPrint(); }
    if (sc) { st[sc.dataset.st] = sc.checked; lsSet('printSt', JSON.stringify(st)); return; }
    /* teacher wording switches */ const tc = e.target.closest('input[data-tw]'); if (tc) { twOpt[tc.dataset.tw] = tc.checked; saveTw(); return; }
    const c = e.target.closest('input[data-k]'); if (!c) return;
    const k = c.dataset.k; pick[k] = c.checked; if (k === 'lesson') pick.warm = c.checked;   // the Student sheet row is the warm-up and the lesson
    savePick(); renderPrint(); });
  printBox.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    /* teacher wording presets */ if (b.dataset.twpre) { twPreset(b.dataset.twpre); return renderPrint(); }
    if (b.dataset.x) return POP ? POP.close() : closeAll();
    if (b.dataset.nfp) { closeAll(); return window.AwsajNF.print(b.dataset.nfp); }
    if (b.dataset.nfd || b.dataset.nfk) { window.AwsajNF.printSet(b.dataset.nfd ? 'days' : 'key', b.dataset.nfd); return renderPrint(); }
    if (b.dataset.shortgo) { closeAll(); return window.AwsajShort.print(b.dataset.shortgo); }
    if (b.dataset.shortset) { closeAll(); return window.AwsajShort.open(); }
    if (b.dataset.build) { closeAll(); return window.AwsajRegen && window.AwsajRegen.xpBuilder(); }
    if (b.dataset.dd) { ddOpen[b.dataset.dd] = !ddOpen[b.dataset.dd]; return renderPrint(); }
    if (b.dataset.ro) { rowOpen[b.dataset.ro] = !rowOpen[b.dataset.ro]; return renderPrint(); }
    if (b.dataset.l) { twLayout = b.dataset.l; lsSet('twLayout', twLayout); return renderPrint(); }
    if (b.dataset.nowall) { partKeys().forEach(k => { now.on[k] = true; }); pick.warm = pick.lesson = true; return renderPrint(); }
    if (b.dataset.go) { const sel = Object.assign({}, pick, { now }); closeAll(); return openCombined(sel, twLayout); }
    const a = b.dataset.a; closeAll();
    if (a === 'marked') $('printBtn').click();
  });

  /* ---------- the Print menu on its own, on the site's own page (?printpop=1, home/printpop.js; Tim 24 Dec) ----------
     A lesson row's Print opens this lesson in a frame over the lessons page: only the Print menu shows, and the document
     to print opens in the same frame, with a Back button. POP is the site page's side of it. */
  const POP = /[?&]printpop=1/.test(location.search) && window.parent !== window ? (() => { try { return window.parent.AwsajPrintPop || null; } catch (e) { return null; } })() : null;
  const popDoc = on => { const d = $('ppDoc'); if (d) d.remove(); if (POP) POP.doc(!!on); };
  if (POP) {
    document.documentElement.classList.add('printpop');
    POP.back = () => popDoc(false);
    const tabOpen = window.open.bind(window);
    // an iPad or iPhone prints the whole page and not the frame, so there the document keeps its own tab
    const ios = /iPad|iPhone/.test(navigator.userAgent) || (/Mac/.test(navigator.platform) && navigator.maxTouchPoints > 1);
    window.open = function (u, ...a) {               // every print document (here, regenbtns.js, short.js) starts as an empty new tab
      if (u || ios) return tabOpen(u, ...a);
      popDoc(true);
      const f = document.createElement('iframe'); f.id = 'ppDoc'; f.title = 'The pages to print'; document.body.appendChild(f);
      const w = f.contentWindow; w.close = () => popDoc(false);
      f.addEventListener('load', () => w.addEventListener('keydown', POP.key, true));   // after the pages are written: writing them clears the window's listeners
      return w;
    };
  }

  /* ---------- one document from the ticked parts ---------- */
  const lessonBase = () => new URL('.', location.href).href;
  // a sheet's A4 pages from its HTML twin: { css, bodyClass, level, pages: [element] } (laid out in a hidden frame)
  function loadSheetPages(src) {
    return new Promise((ok, no) => {
      const fr = document.createElement('iframe');
      fr.style.cssText = 'position:absolute;left:-10000px;top:0;width:210mm;height:297mm;border:0;visibility:hidden';
      fr.onerror = () => { fr.remove(); no(new Error('not found')); };
      fr.onload = async () => {
        try {
          const w = fr.contentWindow, d = fr.contentDocument;
          for (let i = 0; i < 100 && !w.__report && d.readyState !== 'complete'; i++) await new Promise(r => setTimeout(r, 100));
          if (/[?&]key\b/.test(src)) for (let i = 0; i < 80 && !w.AwsajKeyReady; i++) await new Promise(r => setTimeout(r, 100));   // its answers are in and fitted (sheetkey.js)
          await new Promise(r => setTimeout(r, 150));
          const pages = [...d.querySelectorAll('#pages > .page, .page')].filter((x, i, a) => a.indexOf(x) === i).map(x => x.cloneNode(true));
          // the sheet's style: inline, or the shared file it links (lessons/styles/, publish.py share_styles, Tim 14 Dec)
          const css = (await Promise.all([...d.querySelectorAll('style, link[data-shared-style]')].map(x => x.tagName === 'STYLE' ? x.textContent
            : fetch(x.href).then(r => (r.ok ? r.text() : '')).catch(() => '')))).join('\n');
          const pg = d.querySelector('#pages'); const res = { css, bodyClass: d.body.className, level: pg ? pg.dataset.level || '' : '', pages };
          fr.remove(); pages.length ? ok(res) : no(new Error('no pages'));
        } catch (e) { fr.remove(); no(e); }
      };
      fr.src = src; document.body.appendChild(fr);
    });
  }
  // the parts of a sheet page: what sits under the Warm-up / Check bars is "warm", everything else "lesson"
  function splitPage(pg, want, stOn) {
    let any = false;
    // a block that carries a part on has no bar of its own: its problems say which part it is (data-q); the Learn box goes with I Do
    const secOf = el => { const q = el.closest('[data-q]') || el.querySelector('[data-q]'), k = q ? q.dataset.q.split('-')[0] : ''; return k === 'learn' ? (stHas('ido') ? 'ido' : null) : ST_SEC.some(r => r[0] === k) ? k : null; };
    pg.querySelectorAll('.blk').forEach(blk => {
      let part = null, sk = null;
      [...blk.children].forEach(el => {
        if (el.matches('.bar')) { part = /sec-(warm|check|pre)/.test(el.className) ? 'warm' : 'lesson';
          const m = el.className.match(/sec-([a-z]+)/); sk = part === 'warm' ? 'warm' : m ? m[1] : null; }
        const p = el.matches('.ican') ? 'always' : el.matches('[data-q^="warm-"], [data-q^="pre-"]') || el.querySelector('[data-q^="warm-"], [data-q^="pre-"]') ? 'warm' : (part || 'lesson');
        if (p === 'always') return;
        const k = p === 'warm' ? 'warm' : sk || secOf(el);                     // student pages switches: a section switched off is dropped
        if (!want[p] || (k && !stOn(k))) el.style.display = 'none'; else { any = true; if (k) el.dataset.st = k; }
      });
      if (![...blk.children].some(el => el.style.display !== 'none' && !el.matches('.ican'))) blk.style.display = 'none';
    });
    return any;
  }
  async function pdfPages(url, maxW) {          // a PDF with no HTML twin: its pages as pictures
    if (!window.pdfjsLib) throw new Error('no PDF viewer');
    pdfjsLib.GlobalWorkerOptions.workerSrc = PLAYER_DIR + 'vendor/pdf.worker.min.js';
    const pdf = await pdfjsLib.getDocument(url).promise, out = [];
    for (let n = 1; n <= pdf.numPages; n++) {
      const page = await pdf.getPage(n), vp = page.getViewport({ scale: (maxW || 1654) / page.getViewport({ scale: 1 }).width });
      const c = document.createElement('canvas'); c.width = vp.width; c.height = vp.height;
      await page.render({ canvasContext: c.getContext('2d'), viewport: vp }).promise;
      out.push(c.toDataURL('image/png'));
    }
    return out;
  }
  // teacher wording CSS, scoped to its own wrapper so it does not touch the student pages (and theirs not it)
  function scopeCss(css, scope) {
    const d = document.implementation.createHTMLDocument(''), s = d.createElement('style'); s.textContent = css; d.head.appendChild(s);
    const out = [];
    [...s.sheet.cssRules].forEach(r => {
      if (r.type === 1) out.push(r.selectorText.split(',').map(x => { x = x.trim(); return /^(html|body|\*)$/.test(x) ? scope : /^(html|body)\b/.test(x) ? x.replace(/^(html|body)/, scope) : scope + ' ' + x; }).join(',') + '{' + r.style.cssText + '}');
      else if (r.type !== 6) out.push(r.cssText);          // @font-face and the like; its own @page rules are replaced below
    });
    return out.join('\n');
  }
  // a page the browser lays out taller than its paper is made smaller to fit (as in sheetkey.js), or its last problem would be cut
  async function fitPages(d) {
    await new Promise(r => setTimeout(r, 50)); if (d.body) d.body.getBoundingClientRect();   // the fonts are listed after the first layout
    if (d.fonts) await Promise.all([...d.fonts].map(f => f.load().catch(() => {})));
    // a teacher card longer than one page would leave its last lines alone on the next: a little smaller, so it stays whole
    d.querySelectorAll('.twgrid').forEach(g => [...g.querySelectorAll('.card')].forEach((c, i) => { const room = (i < 2 ? 254 : 268) * 96 / 25.4;
      g.style.alignItems = 'start'; for (let z = .97; z > .78 && c.getBoundingClientRect().height > room; z -= .03) c.style.zoom = z; g.style.alignItems = ''; }));
    d.querySelectorAll('.pbody').forEach(pb => { const bl = [...pb.querySelectorAll('.blk')], hs = bl.map(b => Math.min(parseFloat(b.style.height) || 0, pb.clientHeight));
      const tall = () => pb.scrollHeight > pb.clientHeight + 2;
      const over = () => tall() || [...pb.querySelectorAll('.row')].some(r => { const e = r.getBoundingClientRect().bottom + 3; return [...r.children].some(c => c.getBoundingClientRect().bottom > e || (!c.matches('.calcA') && Math.max(...[...c.children].map(x => x.getBoundingClientRect().bottom)) > c.getBoundingClientRect().bottom - 6)); });
      if (tall()) for (let z = .97; z > .6 && over(); z -= .03) bl.forEach((b, i) => { b.style.zoom = z; if (hs[i]) b.style.height = hs[i] / z + 'px'; }); });
  }
  async function openCombined(sel, layout) {
    const w = window.open('', '_blank');
    if (!w) { toast('Allow pop-ups for this site to open the print document.'); return; }
    w.document.write('<!doctype html><title>Preparing…</title><body style="font:20px Lexend,sans-serif;padding:40px;color:#333">Preparing the document to print…</body>');
    try { w.document.title = 'Preparing…'; } catch (e) { }
    const stOn = k => stOnIn(sel.now || null, k);              // the parts checked when Print was pressed (the menu can move on)
    const want = { warm: !!sel.warm && stOn('warm'), lesson: !!sel.lesson };
    let css = '', bodyClass = '', main = '', notes = [];
    const sheetSrc = L.sheetHtml || (/\.html?$/i.test(L.sheet || '') ? L.sheet : '');
    try {
      if (want.warm || want.lesson) {
        if (sheetSrc) {
          const S = await loadSheetPages(sheetSrc); css += S.css; bodyClass = S.bodyClass;
          const kept = S.pages.filter(pg => splitPage(pg, want, stOn));
          main += `<div id="pages" data-level="${esc(S.level)}">${kept.map(x => x.outerHTML).join('')}</div>`;
        } else if (L.sheet) {
          // pictures of the PDF pages; with the map, a page holding only warm-up / check problems is a warm-up page
          const imgs = await pdfPages(L.sheet);
          imgs.forEach((src, i) => { const on = SMAP.filter(m => m.p === i), warmOnly = on.length && on.every(m => /^(warm|pre)/.test(m.q));
            if ((warmOnly && want.warm) || (!warmOnly && want.lesson)) main += `<div class="imgpage"><img src="${src}" alt=""></div>`; });
          if (want.warm !== want.lesson) notes.push('This sheet is a PDF: pages are kept whole.');
        }
      }
      if ((sel.extra || sel.lesson) && stOn('extra') && (L.extraHtml || extraUrl)) {
        if (L.extraHtml) { const X = await loadSheetPages(L.extraHtml); if (!css.includes(X.css)) css += '\n' + X.css; bodyClass = bodyClass || X.bodyClass;
          main += `<div id="xpages" data-st="extra" data-level="${esc(X.level)}">${X.pages.map(x => x.outerHTML).join('')}</div>`; }
        else (await pdfPages(extraUrl)).forEach(src => { main += `<div class="imgpage" data-st="extra"><img src="${src}" alt=""></div>`; });
      }
      // the answer keys: the same pages with their answers, drawn by sheetkey.js in the frame
      if (sel.keys) for (const [u] of keyPages()) { const K = await loadSheetPages(u + '?key'); if (!css.includes(K.css)) css += '\n' + K.css;
        main += `<div class="kpages awkey" data-level="${esc(K.level)}">${K.pages.map(x => x.outerHTML).join('')}</div>`; }
      /* student pages switches: support versions appended at the end (only with student pages in the document) */
      /* manipulatives and the materials list (manip.js) */
      const M = (sel.cards || sel.mats) ? await loadManip() : null;
      if (M && ((sel.cards && mpOn('__list')) || sel.mats)) { css += '\n' + M.CSS; main += '<div data-st="mp___list">' + M.listPage(L, [hasStudent ? ['Student sheet', '1 per student', 'Print > For students > Student sheet'] : null, L.cards ? ['Answer cards (no writing access)', '1 set per student who needs them', 'Print > Cards and manipulatives'] : null].filter(Boolean)) + '</div>'; }
      if (M && sel.cards) { if (!css.includes('.mp-pg')) css += '\n' + M.CSS; M.forLesson(L).filter(m => mpOn(m.id)).forEach(m => { (M.pages ? M.pages(m.id, L) : [{ svg: M.page(m.id, L) }]).forEach(pg => { main += `<div class="mp-pg${pg.land ? ' mp-land' : ''}" data-st="mp_${m.id}">${pg.svg}</div>`; }); }); }
      if (sel.cards && canPart('cards')) {
        if (stOn('nowrite') && L.cards) (await pdfPages(L.cards)).forEach(src => { main += `<div class="imgpage st-nowrite"><img src="${src}" alt="No writing answer cards"></div>`; });
        if (stOn('visual') && L.visualHtml) { const V = await loadSheetPages(L.visualHtml); if (!css.includes(V.css)) css += '\n' + V.css;
          main += `<div id="vpages" class="st-visual">${V.pages.map(x => x.outerHTML).join('')}</div>`; }
        else if (stOn('visual') && L.visual) (await pdfPages(L.visual)).forEach(src => { main += `<div class="imgpage st-visual"><img src="${src}" alt="Concrete and visual pages"></div>`; });
      }
    } catch (e) { notes.push('Some student pages could not be loaded (' + e.message + ').'); }
    let tw = '';
    const which = sel.twl && sel.twx ? 'both' : sel.twl ? 'lesson' : sel.twx ? 'xp' : '';
    if (which) {
      const T = teacherParts(which, layout, { warm: !!sel.warm || !(sel.lesson || sel.extra), tw: Object.assign({}, twOpt) });
      tw = `<style>${scopeCss(T.css, '.twdoc')}\n.twdoc{page:${T.portrait ? 'twport' : 'twland'};font:${T.portrait ? '10.5pt/1.35' : '10pt/1.3'} Lexend,'Segoe UI',sans-serif;color:#111;-webkit-print-color-adjust:exact;print-color-adjust:exact}</style><div class="twdoc">${T.body}</div>`;
    }
    const head = `${L.title || ''} · ${L.gradeName || L.grade || ''}`;
    const parts = PPARTS.filter(([k]) => sel[k] && canPart(k)).map(p => p[2]).join(', ');
    const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><base href="${esc(lessonBase())}"><title>${esc(head)} · Print</title>
<style>${css}</style>
<style>
@page{size:A4;margin:0}@page twport{size:A4 portrait;margin:12mm 12mm 14mm}@page twland{size:A4 landscape;margin:10mm 10mm 12mm}
@font-face{font-family:Lexend;src:url(${PLAYER_DIR}fonts/lexend-400.woff) format('woff');font-weight:400}
@font-face{font-family:Lexend;src:url(${PLAYER_DIR}fonts/lexend-700.woff) format('woff');font-weight:700}
.imgpage{width:210mm;height:297mm;break-after:page;page-break-after:always;overflow:hidden}.imgpage img{width:100%;height:100%;object-fit:contain;display:block}
#pages .page,#xpages .page,#vpages .page,.kpages .page{break-after:page;page-break-after:always}
.twdoc{break-before:page;page-break-before:always}
#ppbar{position:sticky;top:0;z-index:9;display:flex;gap:14px;align-items:center;background:#1d1d1d;color:#fff;padding:10px 16px;font:15px Lexend,sans-serif}
#ppbar button{font:700 17px Lexend,sans-serif;background:#ffd23f;border:0;border-radius:10px;padding:9px 18px;cursor:pointer}
#ppbar small{color:#ccc}
@media screen{body{background:#666}#pages .page,#xpages .page,#vpages .page,.kpages .page,.imgpage{margin:14px auto;box-shadow:0 4px 18px rgba(0,0,0,.4);background:#fff}.twdoc{background:#fff;margin:14px auto;padding:12mm;max-width:${which && layout === 'table' ? '297mm' : '210mm'}}}
@media print{#ppbar{display:none}body{background:#fff}}
</style></head><body class="${esc(bodyClass)}"><div id="ppbar"><button onclick="print()">${LU('printer').replace('class="lu"', 'class="lu" width="20" height="20" style="vertical-align:-4px;margin-right:6px"')}Print / Save as PDF</button><span><b>${esc(head)}</b> · ${esc(parts)}</span>${notes.length ? '<small>' + esc(notes.join(' ')) + '</small>' : ''}</div>
${main}${tw}</body></html>`;
    try { w.document.open(); w.document.write(html); w.document.close(); window.AwsajDocFb && window.AwsajDocFb(w); fitPages(w.document).catch(() => {}); }
    catch (e) { toast('The print document could not open: ' + e.message); }
  }
  // a PDF prints through a hidden frame (Chrome and Edge print the PDF itself); if that is blocked, it opens in a new tab
  function printFrame(setup, what) {
    const old = $('navPrintFrame'); if (old) old.remove();
    const f = document.createElement('iframe'); f.id = 'navPrintFrame'; f.setAttribute('aria-hidden', 'true'); f.tabIndex = -1;
    f.onload = () => setTimeout(() => {
      try { f.contentWindow.focus(); f.contentWindow.print(); } catch (e) { if (what.url) window.open(what.url, '_blank', 'noopener'); }
    }, what.url ? 600 : 400);
    setup(f); document.body.appendChild(f);
    toast('Opening the print window: ' + what.name + ' …');
  }
  function printPdf(url, name) { if (!url) return; printFrame(f => { f.src = url; }, { url, name }); }
  function printWords(which, layout) {
    const html = teacherDoc(which, layout);
    printFrame(f => { f.srcdoc = html; }, { name: 'Teacher wording' });
  }

  /* ---------- a Guide D note, in parts ---------- */
  // Notes are HTML with <h4> headings (Introduce, Teaching point, How to do it, Teacher words, Students say, Tell students,
  // ELL access, Tier 2 access, Watch for ...). The player shapes them into colored blocks (.gblk.k-*); parts() reads either.
  const GKIND = [
    ['stu', /^(introduce|student line|for the class|in this (lesson|problem))/i, 'For the class'],
    ['pt', /^(teaching points?|this shows|key idea|big idea)/i, 'The Essential Point'],
    ['do', /^(how to do it|steps?|do|model it|if stuck)/i, 'Do'],
    ['say', /^(teacher words|say|students say|tell students|say it)/i, 'Say'],
    ['watch', /^(watch for|misconceptions?)/i, 'Watch for'],
    ['acc', /^(ell|tier 2|sped)/i, 'ELL access / Tier 2-3 access']];
  const GMAIN = /^(introduce|teaching point|how to do it|teacher words|watch for)$/i;
  const GSUB = { 'ell access': 'ELL access', 'tier 2 access': 'Tier 2-3 access', 'tier 2-3 access': 'Tier 2-3 access', 'sped access': 'SPED' };
  const STU_RE = /^\s*(“|")?\s*in this (lesson|problem|part)\b/i;
  const ORDER_K = ['stu', 'pt', 'do', 'say', 'watch', 'acc', 'oth'];
  const noteKind = t => { const k = GKIND.find(g => g[1].test(t.trim())); return k ? k : ['oth', null, t.trim()]; };
  const toolName = k => { const T = (window.AwsajPlayer || {}).TOOLS || {}; return T[k] ? T[k][0] : k; };
  function shapeHost(el) {                          // same blocks as player.js shapeHost (.gblk .gbh .gbl .gsub)
    const lead = [], blocks = [], tools = [], sup = [], best = []; let part = null;
    const blockOf = (kind, label) => { let b = blocks.find(x => x.kind === kind && (kind !== 'oth' || x.label === label));
      if (!b) { b = { kind, label, parts: [] }; blocks.push(b); } return b; };
    [...el.childNodes].forEach(n => {
      if (n.nodeType === 3 && !n.textContent.trim()) return;
      if (n.nodeType === 1 && n.matches('.gtools')) return tools.push(n);
      if (n.nodeType === 1 && n.matches('.gsupport')) return sup.push(n);
      if (n.nodeType === 1 && n.matches('.gbest')) return best.push(n);          // best tools: first
      if (n.nodeType === 1 && n.matches('.gnopencil')) return best.push(n);      // ✋ No-pencil way (nopencil.js places its strip)
      if (n.nodeType === 1 && n.tagName === 'H4') {
        const t = n.textContent.trim(), k = noteKind(t);
        const sub = k[0] === 'oth' || GMAIN.test(t) || k[2].toLowerCase() === t.toLowerCase() ? '' : (GSUB[t.toLowerCase()] || t);
        part = { sub, nodes: [] }; blockOf(k[0], k[2]).parts.push(part); return;
      }
      if (part) return part.nodes.push(n);
      if (STU_RE.test(n.textContent || '')) { blockOf('stu', 'For the class').parts.push({ sub: '', nodes: [n] }); return; }
      lead.push(n);
    });
    blocks.sort((a, b) => ORDER_K.indexOf(a.kind) - ORDER_K.indexOf(b.kind));
    el.textContent = '';
    best.forEach(n => el.appendChild(n));
    const add = b => {
      const d = document.createElement('div'); d.className = 'gblk k-' + b.kind;
      const h = document.createElement('div'); h.className = 'gbh'; h.textContent = b.label; d.appendChild(h);
      b.parts.forEach(pt => { const l = document.createElement('div'); l.className = 'gbl';
        if (pt.sub) { const s = document.createElement('b'); s.className = 'gsub'; s.textContent = pt.sub + ': ';
          const f = pt.nodes[0]; if (f && f.nodeType === 1 && f.tagName === 'P') f.insertBefore(s, f.firstChild); else l.appendChild(s); }
        pt.nodes.forEach(n => l.appendChild(n)); d.appendChild(l); });
      el.appendChild(d);
    };
    blocks.filter(b => b.kind === 'stu').forEach(add);
    lead.forEach(n => el.appendChild(n));
    blocks.filter(b => b.kind !== 'stu').forEach(add);
    tools.forEach(n => el.appendChild(n));
    sup.forEach(n => el.appendChild(n));
  }
  const withIntro = (html, intro) => {
    if (!intro || /<h4>\s*Introduce/i.test(html)) return html;
    const plain = html.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' '), it = String(intro).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
    return plain.includes(it) ? html : `<h4>Introduce</h4><p>${intro}</p>` + html;
  };
  function shapedBox(html, intro) {                 // raw note -> a div of .gblk blocks
    html = withIntro(html || '', intro).replace(/“([^”<]{2,300})”/g, '<b class="kw">“$1”</b>');
    const box = document.createElement('div'); box.innerHTML = html;
    box.querySelectorAll('script, button').forEach(x => x.remove());
    [box, ...box.querySelectorAll('*')].filter(e => [...e.children].some(c => c.tagName === 'H4')).forEach(shapeHost);
    return box;
  }
  // the parts of one shaped note: { stu, point, steps, say, student, watch, ell, tier2, other: [{label, html}], tools }
  function parts(host) {
    const P = { stu: [], point: [], steps: [], say: [], student: [], tell: [], watch: [], ell: [], tier2: [], other: [], tools: null, support: null, best: null };
    const inner = gbl => { const c = gbl.cloneNode(true); const s = c.querySelector('.gsub'); const sub = s ? s.textContent.replace(/:\s*$/, '').trim() : '';
      if (s) s.remove(); let h = c.innerHTML.trim(); const m = h.match(/^<p>([\s\S]*)<\/p>$/); if (m && !/<p>/.test(m[1])) h = m[1].trim(); return { sub, h }; };
    const stepsOf = h => { const box = document.createElement('div'); box.innerHTML = h;
      const lis = box.querySelectorAll('li'); if (lis.length) return [...lis].map((li, i) => li.innerHTML.replace(new RegExp('^\\s*' + (i + 1) + '[.)]\\s+'), '').trim());   // only its own number ("84. Circle" stays)
      // "1. Start at 16. 2. Jump 4 to 20. 3. ..." -> the steps: find 1., 2., 3. ... in order, so a number that ends a
      // sentence ("at 16.") stays in its step (QA 27 Nov: splitting on every "N. " dropped those numbers)
      const t = box.innerHTML, at = []; let pos = 0;
      for (let k = 1; k < 30; k++) {
        const re = new RegExp('(^|\\s)' + k + '[.)]\\s+', 'g'); re.lastIndex = pos; const m = re.exec(t); if (!m) break;
        at.push([m.index + m[1].length, m.index + m[0].length]); pos = m.index + m[0].length;
      }
      const bits = at.map((a, i) => t.slice(a[1], i + 1 < at.length ? at[i + 1][0] : t.length).trim()).filter(Boolean);
      if (at.length && t.slice(0, at[0][0]).trim()) bits.unshift(t.slice(0, at[0][0]).trim());   // a lead-in before "1."
      return bits.length > 1 ? bits : [t.replace(/^\s*1[.)]\s+/, '')]; };
    [...host.children].forEach(b => {
      if (b.matches('.gtools')) { P.tools = b; return; }
      if (b.matches('.gbest')) { if (!P.best) P.best = b; return; }      // best tools (lessons._gd(best=...))
      if (b.matches('.gsupport')) { P.support = b; return; }
      if (!b.matches('.gblk')) return;
      const kind = (b.className.match(/k-(\w+)/) || [])[1], label = ((b.querySelector('.gbh') || {}).textContent || '').trim();
      b.querySelectorAll(':scope > .gbl').forEach(g => { const { sub, h } = inner(g); if (!h) return;
        if (kind === 'stu') P.stu.push(h);
        else if (kind === 'pt') P.point.push(sub ? `<b>${esc(sub)}:</b> ${h}` : h);
        else if (kind === 'do') { if (sub) P.other.push({ label: sub, html: h }); else P.steps.push(...stepsOf(h)); }
        else if (kind === 'say') { if (/^tell students/i.test(sub)) P.tell.push(h); else if (/students/i.test(sub)) P.student.push(h); else P.say.push(h); }
        else if (kind === 'watch') P.watch.push(h);
        else if (kind === 'acc') { if (/tier|sped/i.test(sub)) P.tier2.push(/sped/i.test(sub) ? `<b>SPED:</b> ${h}` : h); else P.ell.push(h); }
        else P.other.push({ label: sub || label, html: h });
      });
    });
    return P;
  }
  const hasParts = P => P.stu.length + P.steps.length + P.say.length + P.student.length + P.tell.length + P.watch.length + P.ell.length + P.tier2.length + P.point.length > 0;
  const unq = h => h.replace(/<b class="kw">“([\s\S]*?)”<\/b>/g, '“$1”');   // the Say line is bold already
  const watchHtml = h => h.replace(/\s*Response:\s*/i, '<br><b class="rs">Say:</b> ');

  /* ---------- on screen: the guide panel as a teacher script (Tim: Option B), split Teach | Additional supports ----------
     Tim, 28 Nov ("it's become too much ... organize it for ease of use during a lesson"): each problem's card is TEACH
     first, in this order: Point (one line), Say (biggest) and Students say, Do (numbered; a long list folds under "More
     steps", remembered), Watch for, For the class; other notes stay as chips ("Expand all" opens them). Then a coloured
     strip "Additional supports:" with a chip per support the problem has (✋ No-pencil, ELL, SPED / Tier 2, Concrete,
     Visual, If stuck). The supports themselves sit in one section after it (.gsplit): in classic it is folded (open /
     closed remembered); in A+ it is hidden and the deck's "Additional supports" tab shows the focused problem's section.
     Every heading of the note is in exactly one of the two. Print (teacherDoc) is not touched: it prints everything. */
  let expandAll = lsGet('twExpand', '0') === '1';
  let moreSteps = lsGet('twMore', '0') === '1';
  let supOpen = lsGet('gSupOpen', '0') === '1';
  const SUPT = 'Additional supports';
  const isStuck = o => /^if stuck/i.test(o.label), isNP = o => /no.?pencil|no writing/i.test(o.label);
  const STEPS_SHOWN = 3;
  function scriptHtml(P) {
    let h = '';
    if (P.point.length) h += `<div class="tws-pt"><b class="tws-pl">The Essential Point:</b> ${P.point.join(' ')}</div>`;
    P.say.forEach(s => { h += `<div class="tws-line"><span class="tws-ic tws-sayic">💬</span><span class="tws-say">${unq(s)}</span></div>`; });
    // Tell students = the teacher's words to the class (final audit, 23 Dec: "Use a ruler." was shown as what students say)
    P.tell.forEach(s => { h += `<div class="tws-line"><span class="tws-ic tws-sayic">💬</span><span class="tws-st tws-tell">Tell students: <b>${unq(s)}</b></span></div>`; });
    P.student.forEach(s => { h += `<div class="tws-line"><span class="tws-ic tws-stic">🙋</span><span class="tws-st">Students say: <b>${unq(s)}</b></span></div>`; });
    const fold = P.steps.length > STEPS_SHOWN + 1;
    P.steps.forEach((s, i) => {
      if (fold && i === STEPS_SHOWN) h += `<div class="tws-more"${moreSteps ? '' : ' hidden'}>`;
      h += `<div class="tws-line"><span class="tws-ic tws-do">${i + 1}</span><span class="tws-step">${s}</span></div>`;
    });
    if (fold) h += `</div><button type="button" class="tws-moreb" aria-expanded="${moreSteps}">${moreSteps ? LU('chevron-up') + ' Fewer steps' : `${LU('chevron-down')} More steps (${P.steps.length - STEPS_SHOWN})`}</button>`;
    P.watch.forEach(w => { h += `<div class="tws-line tws-wl"><span class="tws-ic tws-wic">⚠</span><span class="tws-wt"><b class="tws-wh">Watch for:</b> ${watchHtml(w)}</span></div>`; });
    P.stu.forEach(s => { h += `<div class="tws-stu"><span class="tws-stuh">For the class</span>${s}</div>`; });
    const chips = P.other.filter(o => !isStuck(o) && !isNP(o)).map((o, i) => ({ k: 'oth' + i, cls: 'oth', label: o.label, html: o.html }));
    if (chips.length) {
      h += '<div class="tws-chips">' + chips.map(c => `<button class="tws-chip c-${c.cls || c.k}${expandAll ? ' on' : ''}" data-k="${c.k}" aria-expanded="${expandAll}">${esc(c.label)} <span class="car">${LU('chevron-down')}</span></button>`).join('') + '</div>';
      h += chips.map(c => `<div class="tws-pan c-${c.cls || c.k}" data-k="${c.k}"${expandAll ? '' : ' hidden'}><b class="tws-pl">${esc(c.label.replace(/^⚠ /, ''))}:</b> ${c.html}</div>`).join('');
    }
    return h;
  }
  // the supports of one problem, in Tim's order; Concrete / Visual are parts of the support card (.gsupport)
  function supportItems(P, host, teach) {
    const out = [], item = (k, label, html) => { const d = document.createElement('div'); d.className = 'gsi gsi-' + k; d.dataset.si = k;
      d.innerHTML = `<div class="gsih">${label}</div>` + (html || ''); return d; };
    const np = [...host.querySelectorAll('.gnopencil')].concat(teach ? [...teach.querySelectorAll('.gnopencil')] : []);
    const npo = P.other.filter(isNP);
    if (np.length || npo.length) { const d = item('np', '✋ No writing access'); np.forEach(n => d.appendChild(n)); npo.forEach(o => d.insertAdjacentHTML('beforeend', `<div class="gsit">${o.html}</div>`)); out.push(d); }
    if (P.ell.length) out.push(item('ell', 'ELL access', P.ell.map(x => `<div class="gsit">${x}</div>`).join('')));
    if (P.tier2.length) out.push(item('tier2', 'Tier 2-3 access', P.tier2.map(x => `<div class="gsit">${/^<b>SPED:/.test(x) ? x : '<b>Tier 2-3 access:</b> ' + x}</div>`).join('')));
    if (P.support) { const d = item('cv', '🧩 Concrete/visual access'); P.support.open = true; d.appendChild(P.support); out.push(d); }
    const st = P.other.filter(isStuck);
    if (st.length) out.push(item('stuck', 'If stuck', st.map(o => `<div class="gsit">${o.html}</div>`).join('')));
    return out;
  }
  // the chips of the strip: one per support
  function supportChips(items) {
    const c = [];
    items.forEach(d => {
      const k = d.dataset.si;
      if (k === 'np') c.push(['np', '✋ No writing access']); else if (k === 'ell') c.push(['ell', 'ELL access']); else if (k === 'tier2') c.push(['tier2', 'Tier 2-3 access']);
      else if (k === 'stuck') c.push(['stuck', 'If stuck']);
      else if (k === 'cv') c.push(['cv', 'Concrete/visual access']);      // one chip, the card's name (Tim, 29 Nov: the 5 names)
    });
    return c;
  }
  // the place of one support in a supports section (Concrete / Visual: its heading in the card)
  function supportTarget(root, k) {
    if (k === 'concrete' || k === 'visual') { const re = k === 'concrete' ? /concrete|hands/i : /visual|picture|draw/i;
      return [...root.querySelectorAll('.gsi-cv h5')].find(x => re.test(x.textContent)) || root.querySelector('.gsi-cv'); }
    return root.querySelector(`.gsi[data-si="${k}"]`);
  }
  function scriptGuide() {
    const gb = $('guideBody'); if (!gb) return;
    const hosts = [...gb.querySelectorAll('.gthis, .gthis *')].filter(e => !e.dataset.tws && [...e.children].some(c => c.matches('.gblk')));
    hosts.forEach(host => {
      const P = parts(host); if (!hasParts(P)) return;
      host.dataset.tws = '1';
      const keep = [...host.children].filter(c => !c.matches('.gblk, .gtools, .gsupport, .gnopencil'));   // headings (.gph, .gqh) stay on top
      const tools = P.tools;
      const d = document.createElement('div'); d.className = 'tws gteach'; d.innerHTML = scriptHtml(P);
      const items = supportItems(P, host, d);
      host.textContent = '';
      keep.forEach(n => host.appendChild(n));
      host.appendChild(d);
      if (tools) host.appendChild(tools);                                         // the same buttons, still wired to the tools
      if (!items.length) return;
      const chips = supportChips(items);
      host.dataset.sups = chips.length;
      const strip = document.createElement('div'); strip.className = 'gsupstrip'; strip.setAttribute('role', 'group'); strip.setAttribute('aria-label', SUPT + ' for this problem');
      strip.innerHTML = `<span class="gss-l">${SUPT}:</span>` + chips.map(c => `<button type="button" class="gss-c" data-si="${c[0]}" title="Open ${esc(c[1])} in ${SUPT}">${esc(c[1])}</button>`).join('');
      host.appendChild(strip);
      const sec = document.createElement('details'); sec.className = 'gsplit'; if (supOpen) sec.open = true;
      sec.innerHTML = `<summary><span class="gsp-t">${LU('puzzle')} ${SUPT}</span><span class="gsp-n" aria-label="${chips.length} supports">${chips.length}</span></summary><div class="gsup-body"></div>`;
      items.forEach(n => sec.lastElementChild.appendChild(n));
      sec.addEventListener('toggle', () => { if (sec.dataset.auto) { delete sec.dataset.auto; return; } supOpen = sec.open; lsSet('gSupOpen', supOpen ? '1' : '0'); });
      host.appendChild(sec);
    });
    if (gb.querySelector('.tws-chip') && !gb.querySelector('.tws-all')) {
      const b = document.createElement('button'); b.className = 'tws-all' + (expandAll ? ' on' : '');
      b.innerHTML = expandAll ? LU('chevron-up') + ' Close all' : LU('chevron-down') + ' Expand all'; b.title = 'Open or close every other note';
      const w = gb.querySelector('#gWhole'); if (w) w.insertAdjacentElement('afterend', b); else gb.insertBefore(b, gb.firstChild);
    }
  }
  // a chip of the strip: A+ shows the focused problem's supports in its deck tab; classic opens the section below
  function openSupport(host, k) {
    const A = window.AwsajAplus;
    if (A && A.supports) return A.supports(k, host);
    const sec = host && host.querySelector('.gsplit'); if (!sec) return;
    if (!sec.open) { sec.dataset.auto = '1'; sec.open = true; }
    const t = supportTarget(sec, k) || sec;
    t.scrollIntoView({ block: 'start', behavior: 'smooth' });
    t.classList.add('gsi-flash'); setTimeout(() => t.classList.remove('gsi-flash'), 1200);
  }
  if ($('guideBody')) {
    const gb = $('guideBody');
    new MutationObserver(() => { scriptGuide(); updateWhere(); }).observe(gb, { childList: true });
    gb.addEventListener('click', e => {
      const sc = e.target.closest('.gss-c');
      if (sc) { e.stopPropagation(); openSupport(sc.closest('[data-tws]'), sc.dataset.si); return; }
      const mb = e.target.closest('.tws-moreb');
      if (mb) { moreSteps = !moreSteps; lsSet('twMore', moreSteps ? '1' : '0');
        gb.querySelectorAll('.tws-more').forEach(m => { m.hidden = !moreSteps; });
        gb.querySelectorAll('.tws-moreb').forEach(b => { const n = b.previousElementSibling ? b.previousElementSibling.querySelectorAll('.tws-line').length : 0;
          b.setAttribute('aria-expanded', moreSteps); b.innerHTML = moreSteps ? LU('chevron-up') + ' Fewer steps' : `${LU('chevron-down')} More steps (${n})`; }); return; }
      const all = e.target.closest('.tws-all');
      if (all) { expandAll = !expandAll; lsSet('twExpand', expandAll ? '1' : '0');
        all.classList.toggle('on', expandAll); all.innerHTML = expandAll ? LU('chevron-up') + ' Close all' : LU('chevron-down') + ' Expand all';
        gb.querySelectorAll('.tws-chip').forEach(c => { c.classList.toggle('on', expandAll); c.setAttribute('aria-expanded', expandAll); });
        gb.querySelectorAll('.tws-pan').forEach(p => { p.hidden = !expandAll; }); return; }
      const c = e.target.closest('.tws-chip'); if (!c) return;
      const tws = c.closest('.tws'), pan = tws.querySelector(`.tws-pan[data-k="${c.dataset.k}"]`), on = !c.classList.contains('on');
      c.classList.toggle('on', on); c.setAttribute('aria-expanded', on); if (pan) pan.hidden = !on;
    });
    scriptGuide();
  }
  Object.assign(window.AwsajNav, { supportTarget, openSupport, SUPT });

  /* ---------- teacher wording to print (Tim: "Cards" 2 per row, portrait, or "Table" a row per problem, landscape) ---------- */
  const vocab = () => (L.vocab || L.keyWords || []).map(v => {
    const isAr = x => /[\u0600-\u06FF]/.test(x || '');
    if (Array.isArray(v)) return isAr(v[1]) ? { en: v[0], ar: v[1], tr: v[2] } : { en: v[0], m: v[1], ar: v[2], tr: v[3] };
    return v && typeof v === 'object' ? { en: v.en || v.w || v.term || v.word, m: v.m || v.meaning, ar: v.ar || v.arabic, tr: v.tr || v.translit } : { en: String(v) };
  }).filter(v => v.en);
  const toolsText = P => { if (!P.tools) return ''; let list = []; try { list = JSON.parse(P.tools.dataset.tools || '[]'); } catch (e) { }
    return list.length ? list.map(c => esc(toolName(c.k) + (c.label ? ' (' + c.label + ')' : ''))).join(' · ') : ''; };   // the tool's name first
  // the best tools in print, as text in rank order: "1. Number line · 2. Fraction bars · 3. Area model (coming soon)"
  const bestText = P => { if (!P.best || P.best.dataset.src === 'tools') return ''; let l = [], m = {};
    try { l = JSON.parse(P.best.dataset.best || '[]'); } catch (e) { } try { m = JSON.parse(P.best.dataset.meta || '{}') || {}; } catch (e) { }
    const T = (window.AwsajPlayer || {}).TOOLS || {}, off = window.AwsajPlayer && AwsajPlayer.bestOff ? AwsajPlayer.bestOff(P.best) : [];   // tools the check took off
    return l.slice(0, 3).filter((c, i) => !off.includes(i)).map((c, i) => `${i + 1}. ` + esc((T[c.k] ? T[c.k][0] : (m[c.k] && m[c.k].name) || c.k) + (c.label ? ' (' + c.label + ')' : '')) + (T[c.k] ? '' : ' (coming soon)')).join(' · '); };
  const notePartsOf = (html, intro) => { const box = shapedBox(html, intro); return parts(box); };
  // the Visual / concrete support card in print: its parts, and its tools by name
  function supportHtml(P) {
    const d = P.support; if (!d || !twOn('sup')) return '';
    const c = d.cloneNode(true); const sm = c.querySelector('summary'); if (sm) sm.remove();
    let tl = ''; c.querySelectorAll('.gtools').forEach(g => { let l = []; try { l = JSON.parse(g.dataset.tools || '[]'); } catch (e) { }
      if (l.length) tl = l.map(x => esc(x.label || toolName(x.k))).join(' · '); g.remove(); });
    c.querySelectorAll('.gstool').forEach(g => { let l = [], m = {}; try { l = JSON.parse(g.dataset.best || '[]'); } catch (e) { }   // the concrete / visual tool, as text
      try { m = JSON.parse(g.dataset.meta || '{}') || {}; } catch (e) { } const T = (window.AwsajPlayer || {}).TOOLS || {};
      const s = document.createElement('span'); s.className = 'stl tw-toolnotes';
      s.innerHTML = l.length ? ` <b>Tool:</b> ` + l.map(x => esc(x.label || (T[x.k] ? T[x.k][0] : (m[x.k] && m[x.k].name) || x.k)) + (T[x.k] ? '' : ' (coming soon)')).join(' · ') : '';
      if (twOn('toolnotes')) g.replaceWith(s); else g.remove(); });
    twMark(c);
    c.querySelectorAll('h5').forEach(h => { const b = document.createElement('b'); b.className = 'sh'; b.textContent = h.textContent + ': '; h.replaceWith(b); });
    if (!c.textContent.trim() && !c.querySelector('img, svg, canvas')) return '';
    return c.innerHTML + (tl && twOn('toolnotes') ? `<div class="tl tw-toolnotes"><b>Tools:</b> ${tl}</div>` : '');
  }
  /* teacher wording print switches (data-tw keys): the support card's sections by heading, Concrete / Visual -> tw-visual,
     "No writing" / "No pencil" -> tw-nowrite; tool pictures (img / svg / canvas) -> tw-toolpics. Off = left out. */
  const TW_NW = /no[- ]?(writing|pencil)/i;
  let twCur = null;                                  // the switches while teacherParts builds (null = everything on)
  const twOn = k => !twCur || twCur[k] !== false;
  function twMark(c) {
    let grp = null;
    [...c.childNodes].forEach(n => {
      if (n.nodeType === 1 && n.tagName === 'H5') { const t = n.textContent, k = TW_NW.test(t) ? 'nowrite' : /concrete|visual/i.test(t) ? 'visual' : '';
        grp = k ? document.createElement('div') : null; if (grp) { grp.className = 'tw-' + k; grp.dataset.twk = k; n.before(grp); } }
      if (grp) grp.appendChild(n);
    });
    c.querySelectorAll('[data-twk]').forEach(g => { if (!twOn(g.dataset.twk)) g.remove(); else delete g.dataset.twk; });
    c.querySelectorAll('img, svg, canvas').forEach(x => { if (!twOn('toolpics')) x.remove(); else x.classList.add('tw-toolpics'); });
  }
  const twOther = P => P.other.filter(o => !TW_NW.test(o.label) || twOn('nowrite')).map(o => Object.assign({}, o, { nw: TW_NW.test(o.label) }));
  // the Class echo marks (*key word*, [answer], | a new line) are for the screen: on paper the words only
  const noMarks = x => x.replace(/\*([^*<>]+)\*/g, '$1').replace(/\[([^\]<>]+)\]/g, '$1').replace(/\s+\|\s+/g, ' / ');
  const twAcc = P => (twOn('ell') ? P.ell.map(x => `<span class="tw-ell"><b>ELL access:</b> ${noMarks(x)}</span>`) : [])
    .concat(twOn('tier2') ? P.tier2.map(x => `<span class="tw-tier2"><b>Tier 2-3 access:</b> ${x}</span>`) : []);
  // one entry per problem: { label, q, P, same } (P = the note in parts; same = the label of the problem with the same note)
  function entries(p) {
    const out = [], seen = new Set(); let prev = null;
    if (p.pfx === 'learn') {
      const g = GP.learn || {}, P = notePartsOf(g.html || (L.guide || {}).Learn || '', L.studentIntro || L.student_intro || g.intro);
      return [{ label: 'Learn', q: '', P, learn: true }];
    }
    const shared = p.items.filter(it => it.key === p.pfx);         // older lessons: one note for all the warm-up boxes
    if (shared.length) out.push({ label: p.title + ' (all boxes)', q: shared.map(it => it.label.replace(/^\S+ /, '') + ': ' + it.text).join(' · '),
      P: notePartsOf(GP[p.pfx] ? GP[p.pfx].html : '', '') });
    p.items.forEach(it => {
      if (!it.key || it.key === p.pfx || seen.has(it.key) || !GP[it.key]) return; seen.add(it.key);
      const g = GP[it.key], same = prev && g.html && (GP[prev.key].html || '') === g.html ? GP[prev.key].label : '';
      out.push({ label: g.label, q: it.text, P: same ? notePartsOf('', g.intro) : notePartsOf(g.html, g.intro), same });
      prev = it;
    });
    return out;
  }
  const li = a => a.length > 1 ? '<ol>' + a.map(s => `<li>${s}</li>`).join('') + '</ol>' : a.length ? `<p>${a[0]}</p>` : '';
  function keyWordsHtml() {
    const vs = vocab(); if (!vs.length) return '';
    return '<div class="kws"><b>Key words:</b> ' + vs.map(v => `<span class="kwi"><b>${esc(v.en)}</b>` + (v.ar ? ` · <span class="ar" lang="ar" dir="rtl">${esc(v.ar)}</span>` : '') +
      (v.tr ? ` <i>(${esc(v.tr)})</i>` : '') + '</span>').join(' &nbsp;·&nbsp; ') + '</div>';
  }
  function card(e) {
    const P = e.P; let h = `<div class="card"><div class="t">${esc(e.label)}</div>`;
    if (e.q) h += `<div class="q">${esc(e.q)}</div>`;
    P.stu.forEach(s => { h += `<div class="stu">${s}</div>`; });
    if (e.learn) h += keyWordsHtml();
    if (e.same) return h + `<div class="same">Same notes as ${esc(e.same)}.</div></div>`;
    if (P.point.length) h += `<h5 class="pt">The Essential Point</h5><p>${P.point.join(' ')}</p>`;
    if (P.steps.length) h += `<h5 class="do">Do</h5>${li(P.steps)}`;
    twOther(P).forEach(o => { h += (o.nw ? '<div class="tw-nowrite">' : '') + `<h5 class="do">${esc(o.label)}</h5><p>${o.html}</p>` + (o.nw ? '</div>' : ''); });
    if (P.say.length || P.tell.length || P.student.length) h += `<h5 class="say">Say</h5><p>${P.say.concat(P.tell).map(s => `<b>${unq(s)}</b>`).join(' ')}${P.student.length ? (P.say.length || P.tell.length ? '<br>' : '') + 'Students: ' + P.student.map(unq).join(' ') : ''}</p>`;
    if (P.watch.length) h += `<h5 class="watch">Watch for</h5><p>${P.watch.map(watchHtml).join('<br>')}</p>`;
    const acc = twAcc(P); if (acc.length) h += `<h5 class="ell">Additional supports: ELL access / Tier 2-3 access</h5><p>${acc.join('<br>')}</p>`;
    const bt = twOn('toolnotes') && bestText(P); if (bt) h += `<div class="tl bt tw-toolnotes"><b>Best tools:</b> ${bt}</div>`;
    const t = twOn('toolnotes') && toolsText(P); if (t) h += `<div class="tl tw-toolnotes"><b>Tools:</b> ${t}</div>`;
    const s = supportHtml(P); if (s) h += `<div class="sup tw-sup"><h5>🧩 Concrete/visual access</h5>${s}</div>`;
    return h + '</div>';
  }
  function row(e) {
    const P = e.P;
    let c1 = `<b class="t">${esc(e.label)}</b>` + (e.q ? `<span class="q">${esc(e.q)}</span>` : '') + P.stu.map(s => `<div class="stu">${s}</div>`).join('');
    if (e.learn) c1 += keyWordsHtml();
    if (P.point.length && !e.same) c1 += `<div class="ptl"><b class="pt">The Essential Point:</b> ${P.point.join(' ')}</div>`;
    if (e.same) return `<tr><td>${c1}</td><td colspan="4" class="same">Same notes as ${esc(e.same)}.</td></tr>`;
    const tn = twOn('toolnotes');
    const c2 = li(P.steps) + twOther(P).map(o => `<p${o.nw ? ' class="tw-nowrite"' : ''}><b>${esc(o.label)}:</b> ${o.html}</p>`).join('') + (tn && bestText(P) ? `<p class="tl bt tw-toolnotes"><b>Best tools:</b> ${bestText(P)}</p>` : '') + (tn && toolsText(P) ? `<p class="tl tw-toolnotes"><b>Tools:</b> ${toolsText(P)}</p>` : '');
    const c3 = P.say.concat(P.tell).map(s => `<b>${unq(s)}</b>`).join('<br>') + (P.student.length ? `<br>Students: ${P.student.map(unq).join(' ')}` : '');
    const c4 = P.watch.map(watchHtml).join('<br>');
    const c5 = twAcc(P).join('<br>');
    const s = supportHtml(P);
    return `<tr><td>${c1}</td><td>${c2}</td><td>${c3}</td><td>${c4}</td><td>${c5}</td></tr>` + (s ? `<tr class="suprow tw-sup"><td class="suph">🧩 Concrete/visual access</td><td colspan="4" class="sup">${s}</td></tr>` : '');
  }
  function teacherDoc(which, layout, opt) { const T = teacherParts(which, layout, opt); return T.doc; }
  // the teacher wording as parts: { css, body, doc (a whole A4 document), portrait }; opt.warm === false leaves out the
  // Warm-up and Check (the print checklist's "Lesson only")
  function teacherParts(which, layout, opt) {
    which = which || 'lesson'; layout = layout === 'table' ? 'table' : 'cards'; opt = opt || {};
    twCur = opt.tw && typeof opt.tw === 'object' ? opt.tw : null;     // the print panel's switches (default: everything on)
    const parts_ = TOC.filter(p => !p.ms && !p.hw && (which === 'both' || (which === 'xp' ? p.xp : !p.xp)) && !(opt.warm === false && (p.sec === 'Warm-up' || p.sec === 'Check')) && twOn(TW_SEC[p.sec] || ''));
    const what = which === 'xp' ? 'Extra Practice' : which === 'both' ? 'Lesson and Extra Practice' : 'Lesson';
    let body = '';
    const THEAD = '<thead><tr><th>Problem</th><th class="do">Do</th><th class="say">Say</th><th class="watch">Watch for</th><th class="ell">ELL access / Tier 2-3 access</th></tr></thead>';
    [parts_.filter(p => !p.xp), parts_.filter(p => p.xp)].forEach((grp, gi) => {
      let rows = '';
      grp.forEach(p => {
        const es = entries(p); if (!es.length) return;
        const brk = gi && body ? ' brk' : '';                          // Both: Extra Practice starts on a new page
        if (layout === 'cards') body += `<h2 class="sec${brk}" data-sec="${esc(p.sec)}" style="--pc:${esc(p.color)}">${esc(p.title)}</h2><div class="twgrid">${es.map(card).join('')}</div>`;
        else rows += `<tr class="sec" data-sec="${esc(p.sec)}" style="--pc:${esc(p.color)}"><td colspan="5">${esc(p.title)}</td></tr>${es.map(row).join('')}`;
      });
      if (rows) body += `<table class="${gi && body ? 'brk' : ''}">${THEAD}<tbody>${rows}</tbody></table>`;
    });
    twCur = null;
    const font = f => `${PLAYER_DIR}fonts/${f}`;
    const head = `${L.title || ''} · ${L.gradeName || L.grade || ''}`.replace(/["\\<>]/g, '');
    const portrait = layout === 'cards';
    const css = `
@font-face{font-family:Lexend;src:url(${font('lexend-400.woff')}) format('woff');font-weight:400}
@font-face{font-family:Lexend;src:url(${font('lexend-700.woff')}) format('woff');font-weight:700}
@font-face{font-family:Andika;src:url(${font('andika-400.woff')}) format('woff');font-weight:400}
@font-face{font-family:Andika;src:url(${font('andika-700.woff')}) format('woff');font-weight:700}
@page{size:A4 ${portrait ? 'portrait' : 'landscape'};margin:${portrait ? '12mm 12mm 14mm' : '10mm 10mm 12mm'};
  @bottom-right{content:"Page " counter(page) " of " counter(pages);font:8.5pt Lexend,sans-serif;color:#555;white-space:nowrap}
  @bottom-left{content:"${head} · Teacher wording · ${what}";font:8pt Lexend,sans-serif;color:#888;white-space:nowrap}}
*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#111}
body{font:${portrait ? '10.5pt/1.35' : '10pt/1.3'} Lexend,'Segoe UI',sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.say{color:#1f5fbf}.do{color:#1e7d32}.watch{color:#c62828}.ell{color:#e65100}.pt{color:#6a1b9a}
.hd{border-bottom:2px solid #1f4e8c;padding-bottom:2.5mm;margin-bottom:3.5mm}
.hd h1{margin:0;font:700 ${portrait ? 16 : 15}pt Lexend,sans-serif;color:#1f4e8c}.hd span{font-size:9pt;color:#555}
.kws{background:#f5f7fa;border-radius:2mm;padding:1.5mm 2.5mm;margin:1.5mm 0;font-size:9.5pt}.kws .ar{font-family:'Segoe UI',Tahoma,'Noto Naskh Arabic',sans-serif;font-size:10.5pt}.kws i{color:#555}
h2.sec{font:700 11.5pt Lexend,sans-serif;color:#fff;background:var(--pc,#1f4e8c);border-radius:1.5mm;padding:1.2mm 3mm;margin:4mm 0 2.5mm;break-after:avoid}
h2.sec:first-of-type{margin-top:0}.brk{break-before:page}
.twgrid{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm}
.card{border:1.2px solid #1f4e8c;border-radius:3mm;padding:2.5mm 3.5mm;break-inside:avoid}
.card .t{font:700 11pt Lexend,sans-serif;color:#1f4e8c}.card .q{font-size:9.5pt;color:#444;margin:.5mm 0 1.5mm;font-style:italic;font-family:Andika,Lexend,sans-serif}
.stu{background:#eef4ff;border-radius:1.5mm;padding:1.2mm 2.5mm;font-weight:700;margin:1mm 0 1.5mm}
.card h5{margin:1.8mm 0 .3mm;font:700 8.5pt Lexend,sans-serif;text-transform:uppercase;letter-spacing:.04em}
.card p,.card ol{margin:0}.card ol,td ol{padding-left:5mm;margin:0}td p{margin:0 0 1mm}
.tl{font-size:9pt;color:#444;margin-top:1.5mm}.tl.bt b{color:#8a5a00}.same{color:#666;font-style:italic;font-size:9pt}b.rs{color:#c62828}
table{width:100%;border-collapse:collapse}thead{display:table-header-group}
th{font:700 9pt Lexend,sans-serif;text-transform:uppercase;text-align:left;padding:1.8mm 2mm;border-bottom:2px solid #333}
td{vertical-align:top;padding:2mm;border-bottom:1px solid #ccc}tr{break-inside:avoid}
.sup{background:#f1f8f4;border:1.2px solid #2e7d5b;border-radius:2mm;padding:1.5mm 2.5mm;margin-top:2mm;font-size:9.5pt}.card .sup h5{margin:0 0 .8mm;color:#1f6b4a}
.sup p,.sup ol{margin:0 0 1mm}.sup ol{padding-left:5mm}.sup b.sh{color:#1f6b4a}tr.suprow td{border-bottom:1px solid #ccc}td.suph{font:700 9pt Lexend,sans-serif;color:#1f6b4a;text-align:right}td.sup{border-radius:0;margin:0}
td:first-child{width:23%}td b.t{font:700 10.5pt Lexend,sans-serif;color:#1f4e8c;display:block}
td .q{font-style:italic;color:#444;font-size:9pt;font-family:Andika,Lexend,sans-serif}.ptl{font-size:9pt;margin-top:1mm}
tr.sec{break-after:avoid}tr.sec td{background:var(--pc,#1f4e8c);color:#fff;font:700 10pt Lexend,sans-serif;padding:1.3mm 2mm}
.none{font:11pt Lexend,sans-serif;color:#666;margin-top:20px}
`;
    const bodyHtml = `<div class="hd"><h1>${esc(L.title || '')}</h1><span>${esc([L.gradeName || L.grade, 'Teacher wording', what].filter(Boolean).join(' · '))}${L.ccss ? ' · ' + esc(L.ccss) : ''}</span></div>
${body || '<p class="none">No teacher wording for this part yet.</p>'}`;
    return { css, body: bodyHtml, portrait, what, head,
      doc: `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Teacher wording · ${esc(head)}</title><style>${css}</style></head><body>${bodyHtml}</body></html>` };
  }

  /* ---------- open / close, where am I ---------- */
  function closeAll() { if (POP) return; tocBox.classList.remove('open'); printBox.classList.remove('open'); $('navToc').classList.remove('on'); $('navPrint').classList.remove('on'); }
  function toggle(which, atPart = true) {
    // the new layout (A+, aplus.js) has Contents as a tab of its side deck
    if (which === 'toc' && window.AwsajAplus && window.AwsajAplus.ready) { closeAll(); window.AwsajAplus.activate('contents'); return; }
    const box = which === 'toc' ? tocBox : printBox, open = !box.classList.contains('open');
    closeAll(); if (!open) return;
    if (which === 'toc') { tocView = null; renderToc(); } else { startNow(atPart && !POP); renderPrint(); }
    box.classList.add('open'); $(which === 'toc' ? 'navToc' : 'navPrint').classList.add('on');
    const h = box.querySelector('.ntp.here'); if (h) h.scrollIntoView({ block: 'nearest' });
  }
  $('navToc').onclick = e => { e.stopPropagation(); toggle('toc'); };
  $('navPrint').onclick = e => { e.stopPropagation(); toggle('print'); };
  window.AwsajNav.closeAll = closeAll;
  // Resources (M20, Tim 11 Dec): a button next to Print with this lesson's paperclip items (resbtn.js)
  if (!window.AwsajRes) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'resbtn.js'; document.body.appendChild(sc); }
  // Number Fluency (M2, Tim 13-17 Dec): a button by Resources with quick facts for the class, one student or paper (numfluency.js)
  // after classgrade.js (tools.js loads it with the homework): the grade that teaches a borrowed lesson
  if (!window.AwsajNF) (window.AwsajClassGrade ? ['numfluency.js'] : ['classgrade.js', 'numfluency.js']).forEach(f => { const sc = document.createElement('script'); sc.async = false; sc.src = PLAYER_DIR + f; document.body.appendChild(sc); });
  // the class Progress store (progress_store.js, Tim 13 Dec): a Taught button beside Resources; it asks once at the last slide
  if (!(window.AwsajProgress && window.AwsajProgress.real)) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'progress_store.js'; document.body.appendChild(sc); }
  // the Board (M21, Tim 11 Dec): a blank whiteboard on the pen rail (board.js)
  if (!window.AwsajBoard) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'board.js'; document.body.appendChild(sc); }
  const outside = e => { if (!tocBox.contains(e.target) && !printBox.contains(e.target) && !e.target.closest('#navbar')) closeAll(); };
  document.addEventListener('pointerdown', outside, true);
  window.addEventListener('keydown', e => {
    const t = e.target; if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
    if ($('fbm') && $('fbm').classList.contains('open')) return;
    if (POP || document.querySelector('.ah')) return;   // home/printpop.js has the Escape key; Help (home/help.js) is over the page
    if (e.key === 'Escape' && (tocBox.classList.contains('open') || printBox.classList.contains('open'))) { e.stopImmediatePropagation(); e.preventDefault(); closeAll(); return; }
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.key === 'c' || e.key === 'C') { e.preventDefault(); e.stopImmediatePropagation(); toggle('toc'); }
    else if (e.key === 'P') { e.preventDefault(); e.stopImmediatePropagation(); toggle('print'); }
  }, true);
  function updateWhere() {
    const w = $('navWhere'); if (!w) return;
    const cnt = (($('count') || {}).textContent || '').trim();
    if (mode() === 'sheet') { const h = hereKey(); w.innerHTML = `<b>📄 Student sheet</b>${h.item ? ' · ' + esc(h.item.label) : ''}${cnt ? ' · ' + esc(cnt) : ''}`; return; }
    const h = hereKey(), c = curSlide();
    w.innerHTML = `<b style="color:${esc(h.part ? h.part.color : '#ddd')}">●</b> <b>${esc(h.part ? h.part.title : c === 0 ? 'Title' : '')}</b>${h.item && h.item.label ? ' · ' + esc(h.item.label) : ''} · Slide ${c + 1} / ${slides.length}`;
    if (tocBox.classList.contains('open')) renderToc();
  }
  const obs = new MutationObserver(() => requestAnimationFrame(updateWhere));
  if ($('count')) obs.observe($('count'), { childList: true, characterData: true, subtree: true });
  document.addEventListener('click', () => setTimeout(updateWhere, 60));
  document.addEventListener('keyup', () => setTimeout(updateWhere, 60));
  new MutationObserver(updateWhere).observe(document.body, { attributes: true, attributeFilter: ['class'] });
  updateWhere();
  // the stage leaves room for the top bar
  const n = nav(); if (n && n.fit) n.fit(); else window.dispatchEvent(new Event('resize'));

  // lessons/<slug>/#print (the site's READY popup: 🖨 Print) opens the print checklist
  if (/(^#|&)print\b/.test(location.hash)) setTimeout(() => { toggle('print', false); if (POP) POP.ready(); }, 400);
  // lessons/<slug>/#extra (the site's Extra Practice link) opens the lesson at its first Extra Practice slide, in the presentation
  if (/(^#|&)extra\b/.test(location.hash)) setTimeout(() => { const n = nav(); if (XP0 >= 0 && n) n.go(XP0, -1); else if (extraUrl) location.replace(extraUrl); }, 300);
  // the Extra Practice page's own problems (extra.html) for the builder's "also add" (regenbtns.js): scoped CSS + pages
  async function extraPages() {
    if (L.extraHtml) { const X = await loadSheetPages(L.extraHtml);
      return { css: `<style>${scopeCss(X.css, '.xpold')}\n.xpold .page{break-after:page;page-break-after:always}</style>`, html: `<div class="xpold ${esc(X.bodyClass)}"><div id="xpages" data-level="${esc(X.level)}">${X.pages.map(x => x.outerHTML).join('')}</div></div>` }; }
    if (extraUrl) { const imgs = await pdfPages(extraUrl);
      return { css: '<style>.xpold .imgpage{width:210mm;height:297mm;break-after:page}.xpold .imgpage img{width:100%;height:100%;object-fit:contain}</style>', html: `<div class="xpold">${imgs.map(src => `<div class="imgpage"><img src="${src}" alt=""></div>`).join('')}</div>` }; }
    return null;
  }
  Object.assign(window.AwsajNav, { loadSheetPages, pdfPages, render: () => { if (printBox.classList.contains('open')) renderPrint(); }, extraPages, extraUrl, toc: TOC, teacherDoc, teacherParts, openCombined, openContents: () => toggle('toc'), openPrint: () => toggle('print'), printPdf, printWords });
})();
