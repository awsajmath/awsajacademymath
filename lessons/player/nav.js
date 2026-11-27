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
  const PROB_SEL = '.wcell, .acell, .ccell, .ylist > li, .ecell';
  const GP = L.guideProblems || {}, SMAP = L.sheetMap || [];
  const PARTS = [['Warm-up', 'Warm-up', 'warm'], ['Check', 'Check', 'pre'], ['Learn', 'Learn', 'learn'], ['I Do', 'I Do', 'ido'],
    ['We Do', 'We Do', 'wedo'], ['You Do', 'You Do', 'youdo'], ['Exit', 'Exit ticket', 'exit']];
  const COLORS = { 'Warm-up': '#D9731A', Check: '#6A4C93', Learn: '#1E8C80', 'I Do': '#1F5FA8', 'We Do': '#2E7D32', 'You Do': '#B8860B', Exit: '#C0392B', XP: '#8E3B8E' };
  const isXpLabel = l => /^Extra Practice/i.test(l || '');
  const num = k => +((k.match(/-(\d+)$/) || [])[1] || 0);
  const cleanText = el => { if (!el) return ''; const c = el.cloneNode(true); c.querySelectorAll('.badge, .aval, .a, svg, img').forEach(x => x.remove());
    c.querySelectorAll('.wtag').forEach(x => x.after(': ')); c.querySelectorAll('div, p, li, br, small').forEach(x => x.after(' '));
    return c.textContent.replace(/\s+/g, ' ').trim(); };
  const slideText = i => { const s = slides[i]; if (!s) return ''; return cleanText(s.querySelector('.prompt, .frame, .rule')); };
  const colorOf = (name, idx) => { const s = slides[idx]; const b = s && s.querySelector('.bar'); return (b && b.style.background) || COLORS[name] || '#455'; };
  const smapOf = q => SMAP.find(m => m.q === q) || null;

  function build() {
    const toc = [];
    PARTS.forEach(([sec, title, pfx]) => {
      const idx = slides.map((s, i) => i).filter(i => slides[i].dataset.sec === sec && !isXpSlide(i));
      const probSlide = idx.find(i => slides[i].querySelectorAll(PROB_SEL).length);
      const keys = Object.keys(GP).filter(k => k.startsWith(pfx + '-') && !isXpLabel(GP[k].label)).sort((a, b) => num(a) - num(b));
      const items = [];
      if (pfx === 'ido' || pfx === 'wedo') {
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
    return toc;
  }
  const TOC = build();

  /* ---------- furniture ---------- */
  document.body.classList.add('hasnav');
  const extraUrl = L.extra || '';
  document.body.insertAdjacentHTML('beforeend', `
<div id="navbar">
  <button id="navToc" class="nb nb-toc" title="Contents: go to any part or problem (C)" aria-haspopup="true"><span class="ni">☰</span> Contents</button>
  <div id="navWhere" aria-live="polite"></div>
  <div id="navTitle">${esc(L.title || document.title)}${L.gradeName || L.grade ? ' <small>· ' + esc(L.gradeName || L.grade) + '</small>' : ''}</div>
  <button id="navPrint" class="nb nb-print" title="Print the student sheet, Extra Practice or the teacher wording (Shift+P)" aria-haspopup="true"><span class="ni">🖨</span> Print</button>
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
    let html = `<div class="nph"><b>☰ Contents</b><span class="seg" role="group" aria-label="Go to it in">
      <button data-v="slides" class="${v === 'slides' ? 'on' : ''}">🖥 Slides</button><button data-v="sheet" class="${v === 'sheet' ? 'on' : ''}">📄 Student sheet</button></span>
      <button class="npx" data-x="1" title="Close (Esc)">✕</button></div><div class="npb"><div class="npnote">${v === 'slides'
        ? 'Tap a part or a problem to go to its slide.' : 'Tap a part or a problem to go to it on the student sheet.' + (extraUrl ? ' Extra Practice opens its own PDF.' : '')}</div>`;
    TOC.forEach((p, pi) => {
      const can = v === 'slides' ? p.slide != null : (p.xp ? !!extraUrl : !!p.sheet || p.items.some(it => it.sheet));
      const here = h.part === p;
      html += `<div class="ntp${here ? ' here' : ''}" style="--pc:${esc(p.color)}"><button class="ntsec" data-p="${pi}" ${can ? '' : 'disabled'}>` +
        `<span class="dot"></span>${esc(p.title)}${p.xp && v === 'sheet' ? ' <small>(opens the Extra Practice PDF)</small>' : ''}${here ? ' <small class="you">◀ you are here</small>' : ''}</button>`;
      if (p.items.length) html += '<div class="ntis">' + p.items.map((it, ii) => {
        const ok = v === 'slides' ? it.slide != null : (p.xp ? !!extraUrl : !!it.sheet);
        const lab = it.label.replace(/^(Warm-up|Check|I Do|We Do|You Do|Exit|Extra Practice) /, '');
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
  function renderPrint() {
    const sheetMode = mode() === 'sheet';
    const item = (act, icon, title, sub, extra) => `<div class="npi-row"><button class="npi" data-a="${act}" role="menuitem"><span class="ic">${icon}</span><span><b>${title}</b><small>${sub}</small></span></button>${extra || ''}</div>`;
    const open = url => url ? `<a class="npo" href="${esc(url)}" target="_blank" rel="noopener" title="Open the PDF in a new tab">Open ↗</a>` : '';
    let h = `<div class="nph"><b>🖨 Print</b><button class="npx" data-x="1" title="Close (Esc)">✕</button></div><div class="npb">`;
    h += '<div class="nps">For students</div>';
    h += L.sheet ? item('sheet', '📄', 'Student sheet', 'The lesson sheet, ready to hand out', open(L.sheet)) : '';
    h += extraUrl ? item('extra', '➕', 'Extra Practice', 'More problems for early finishers or another day', open(extraUrl)) : '';
    if (sheetMode && document.getElementById('printBtn')) h += item('marked', '✏️', 'Student sheet with my writing', 'What is drawn on the sheet here, printed or saved as a PDF');
    h += `<div class="nps">Teacher wording (small groups)</div>
      <div class="twlay" role="group" aria-label="Layout"><button data-l="cards" class="${twLayout === 'cards' ? 'on' : ''}"><b>▦ Cards</b><small>2 per row · portrait</small></button>` +
      `<button data-l="table" class="${twLayout === 'table' ? 'on' : ''}"><b>☰ Table</b><small>a row per problem · landscape</small></button></div>`;
    h += item('tw-lesson', '🗣', 'Teacher wording: Lesson', 'Every problem, Warm-up to Exit ticket');
    if (hasXpWords) { h += item('tw-xp', '🗣', 'Teacher wording: Extra Practice', 'The Extra Practice problems');
      h += item('tw-both', '🗣', 'Teacher wording: Both', 'The lesson, then Extra Practice'); }
    printBox.innerHTML = h + '</div>';
  }
  printBox.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.x) return closeAll();
    if (b.dataset.l) { twLayout = b.dataset.l; lsSet('twLayout', twLayout); return renderPrint(); }
    const a = b.dataset.a; closeAll();
    if (a === 'sheet') printPdf(L.sheet, 'Student sheet');
    else if (a === 'extra') printPdf(extraUrl, 'Extra Practice');
    else if (a === 'marked') $('printBtn').click();
    else if (a && a.startsWith('tw-')) printWords(a.slice(3), twLayout);
  });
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
    ['pt', /^(teaching points?|this shows|key idea|big idea)/i, 'Point'],
    ['do', /^(how to do it|steps?|do|model it|if stuck)/i, 'Do'],
    ['say', /^(teacher words|say|students say|tell students|say it)/i, 'Say'],
    ['watch', /^(watch for|misconceptions?)/i, 'Watch for'],
    ['acc', /^(ell|tier 2|sped)/i, 'ELL / Tier 2']];
  const GMAIN = /^(introduce|teaching point|how to do it|teacher words|watch for)$/i;
  const GSUB = { 'ell access': 'ELL', 'tier 2 access': 'Tier 2', 'sped access': 'SPED' };
  const STU_RE = /^\s*(“|")?\s*in this (lesson|problem|part)\b/i;
  const ORDER_K = ['stu', 'pt', 'do', 'say', 'watch', 'acc', 'oth'];
  const noteKind = t => { const k = GKIND.find(g => g[1].test(t.trim())); return k ? k : ['oth', null, t.trim()]; };
  const toolName = k => { const T = (window.AwsajPlayer || {}).TOOLS || {}; return T[k] ? T[k][0] : k; };
  function shapeHost(el) {                          // same blocks as player.js shapeHost (.gblk .gbh .gbl .gsub)
    const lead = [], blocks = [], tools = [], sup = []; let part = null;
    const blockOf = (kind, label) => { let b = blocks.find(x => x.kind === kind && (kind !== 'oth' || x.label === label));
      if (!b) { b = { kind, label, parts: [] }; blocks.push(b); } return b; };
    [...el.childNodes].forEach(n => {
      if (n.nodeType === 3 && !n.textContent.trim()) return;
      if (n.nodeType === 1 && n.matches('.gtools')) return tools.push(n);
      if (n.nodeType === 1 && n.matches('.gsupport')) return sup.push(n);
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
    const P = { stu: [], point: [], steps: [], say: [], student: [], watch: [], ell: [], tier2: [], other: [], tools: null, support: null };
    const inner = gbl => { const c = gbl.cloneNode(true); const s = c.querySelector('.gsub'); const sub = s ? s.textContent.replace(/:\s*$/, '').trim() : '';
      if (s) s.remove(); let h = c.innerHTML.trim(); const m = h.match(/^<p>([\s\S]*)<\/p>$/); if (m && !/<p>/.test(m[1])) h = m[1].trim(); return { sub, h }; };
    const stepsOf = h => { const box = document.createElement('div'); box.innerHTML = h;
      const lis = box.querySelectorAll('li'); if (lis.length) return [...lis].map(li => li.innerHTML.replace(/^\s*\d+[.)]\s*/, '').trim());
      const t = box.innerHTML, bits = t.split(/(?:^|\s)\d+[.)]\s+/).map(x => x.trim()).filter(Boolean);
      return bits.length > 1 ? bits : [t]; };
    [...host.children].forEach(b => {
      if (b.matches('.gtools')) { P.tools = b; return; }
      if (b.matches('.gsupport')) { P.support = b; return; }
      if (!b.matches('.gblk')) return;
      const kind = (b.className.match(/k-(\w+)/) || [])[1], label = ((b.querySelector('.gbh') || {}).textContent || '').trim();
      b.querySelectorAll(':scope > .gbl').forEach(g => { const { sub, h } = inner(g); if (!h) return;
        if (kind === 'stu') P.stu.push(h);
        else if (kind === 'pt') P.point.push(sub ? `<b>${esc(sub)}:</b> ${h}` : h);
        else if (kind === 'do') { if (sub) P.other.push({ label: sub, html: h }); else P.steps.push(...stepsOf(h)); }
        else if (kind === 'say') { if (/students/i.test(sub)) P.student.push(h); else P.say.push(h); }
        else if (kind === 'watch') P.watch.push(h);
        else if (kind === 'acc') { if (/tier|sped/i.test(sub)) P.tier2.push(/sped/i.test(sub) ? `<b>SPED:</b> ${h}` : h); else P.ell.push(h); }
        else P.other.push({ label: sub || label, html: h });
      });
    });
    return P;
  }
  const hasParts = P => P.stu.length + P.steps.length + P.say.length + P.student.length + P.watch.length + P.ell.length + P.tier2.length + P.point.length > 0;
  const unq = h => h.replace(/<b class="kw">“([\s\S]*?)”<\/b>/g, '“$1”');   // the Say line is bold already
  const watchHtml = h => h.replace(/\s*Response:\s*/i, '<br><b class="rs">Say:</b> ');

  /* ---------- on screen: the guide panel as a teacher script (Tim: Option B) ---------- */
  // Student line first, the Do steps numbered, the Say line biggest, "Students say", then chips (Watch for, ELL, Tier 2,
  // Point ...) that open on a tap; "Expand all" opens every chip (remembered in this browser).
  let expandAll = lsGet('twExpand', '0') === '1';
  const CHIPS = [['watch', '⚠ Watch for'], ['ell', 'ELL'], ['tier2', 'Tier 2'], ['point', 'Point']];
  function scriptHtml(P) {
    let h = '';
    P.stu.forEach(s => { h += `<div class="tws-stu">${s}</div>`; });
    P.steps.forEach((s, i) => { h += `<div class="tws-line"><span class="tws-ic tws-do">${i + 1}</span><span class="tws-step">${s}</span></div>`; });
    P.say.forEach(s => { h += `<div class="tws-line"><span class="tws-ic tws-sayic">💬</span><span class="tws-say">${unq(s)}</span></div>`; });
    P.student.forEach(s => { h += `<div class="tws-line"><span class="tws-ic tws-stic">🙋</span><span class="tws-st">Students say: <b>${unq(s)}</b></span></div>`; });
    const chips = CHIPS.filter(c => P[c[0]].length).map(c => ({ k: c[0], label: c[1], html: P[c[0]].map(c[0] === 'watch' ? watchHtml : x => x).join('<br>') }))
      .concat(P.other.map((o, i) => ({ k: 'oth' + i, cls: 'oth', label: o.label, html: o.html })));
    if (chips.length) {
      h += '<div class="tws-chips">' + chips.map(c => `<button class="tws-chip c-${c.cls || c.k}${expandAll ? ' on' : ''}" data-k="${c.k}" aria-expanded="${expandAll}">${esc(c.label)} <span class="car">▾</span></button>`).join('') + '</div>';
      h += chips.map(c => `<div class="tws-pan c-${c.cls || c.k}" data-k="${c.k}"${expandAll ? '' : ' hidden'}><b class="tws-pl">${esc(c.label.replace(/^⚠ /, ''))}:</b> ${c.html}</div>`).join('');
    }
    return h;
  }
  function scriptGuide() {
    const gb = $('guideBody'); if (!gb) return;
    const hosts = [...gb.querySelectorAll('.gthis, .gthis *')].filter(e => !e.dataset.tws && [...e.children].some(c => c.matches('.gblk')));
    hosts.forEach(host => {
      const P = parts(host); if (!hasParts(P) || (!P.steps.length && !P.say.length && !P.student.length)) return;
      host.dataset.tws = '1';
      const keep = [...host.children].filter(c => !c.matches('.gblk, .gtools, .gsupport'));   // headings (.gph, .gqh) stay on top
      const tools = P.tools, sup = P.support;
      host.textContent = '';
      keep.forEach(n => host.appendChild(n));
      const d = document.createElement('div'); d.className = 'tws'; d.innerHTML = scriptHtml(P); host.appendChild(d);
      if (tools) host.appendChild(tools);                                         // the same buttons, still wired to the tools
      if (sup) host.appendChild(sup);                                             // Visual / concrete support card (closed until tapped)
    });
    if (gb.querySelector('[data-tws]') && !gb.querySelector('.tws-all')) {
      const b = document.createElement('button'); b.className = 'tws-all' + (expandAll ? ' on' : '');
      b.textContent = expandAll ? '▴ Close all' : '▾ Expand all'; b.title = 'Open or close every Watch for, ELL, Tier 2 and Point note';
      const w = gb.querySelector('#gWhole'); if (w) w.insertAdjacentElement('afterend', b); else gb.insertBefore(b, gb.firstChild);
    }
  }
  if ($('guideBody')) {
    const gb = $('guideBody');
    new MutationObserver(() => { scriptGuide(); updateWhere(); }).observe(gb, { childList: true });
    gb.addEventListener('click', e => {
      const all = e.target.closest('.tws-all');
      if (all) { expandAll = !expandAll; lsSet('twExpand', expandAll ? '1' : '0');
        all.classList.toggle('on', expandAll); all.textContent = expandAll ? '▴ Close all' : '▾ Expand all';
        gb.querySelectorAll('.tws-chip').forEach(c => { c.classList.toggle('on', expandAll); c.setAttribute('aria-expanded', expandAll); });
        gb.querySelectorAll('.tws-pan').forEach(p => { p.hidden = !expandAll; }); return; }
      const c = e.target.closest('.tws-chip'); if (!c) return;
      const tws = c.closest('.tws'), pan = tws.querySelector(`.tws-pan[data-k="${c.dataset.k}"]`), on = !c.classList.contains('on');
      c.classList.toggle('on', on); c.setAttribute('aria-expanded', on); if (pan) pan.hidden = !on;
    });
    scriptGuide();
  }

  /* ---------- teacher wording to print (Tim: "Cards" 2 per row, portrait, or "Table" a row per problem, landscape) ---------- */
  const vocab = () => (L.vocab || L.keyWords || []).map(v => {
    const isAr = x => /[\u0600-\u06FF]/.test(x || '');
    if (Array.isArray(v)) return isAr(v[1]) ? { en: v[0], ar: v[1], tr: v[2] } : { en: v[0], m: v[1], ar: v[2], tr: v[3] };
    return v && typeof v === 'object' ? { en: v.en || v.w || v.term || v.word, m: v.m || v.meaning, ar: v.ar || v.arabic, tr: v.tr || v.translit } : { en: String(v) };
  }).filter(v => v.en);
  const toolsText = P => { if (!P.tools) return ''; let list = []; try { list = JSON.parse(P.tools.dataset.tools || '[]'); } catch (e) { }
    return list.length ? list.map(c => esc(c.label || toolName(c.k))).join(' · ') : ''; };
  const notePartsOf = (html, intro) => { const box = shapedBox(html, intro); return parts(box); };
  // the Visual / concrete support card in print: its parts, and its tools by name
  function supportHtml(P) {
    const d = P.support; if (!d) return '';
    const c = d.cloneNode(true); const sm = c.querySelector('summary'); if (sm) sm.remove();
    let tl = ''; c.querySelectorAll('.gtools').forEach(g => { let l = []; try { l = JSON.parse(g.dataset.tools || '[]'); } catch (e) { }
      if (l.length) tl = l.map(x => esc(x.label || toolName(x.k))).join(' · '); g.remove(); });
    c.querySelectorAll('h5').forEach(h => { const b = document.createElement('b'); b.className = 'sh'; b.textContent = h.textContent + ': '; h.replaceWith(b); });
    return c.innerHTML + (tl ? `<div class="tl"><b>Tools:</b> ${tl}</div>` : '');
  }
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
    if (P.point.length) h += `<h5 class="pt">Point</h5><p>${P.point.join(' ')}</p>`;
    if (P.steps.length) h += `<h5 class="do">Do</h5>${li(P.steps)}`;
    P.other.forEach(o => { h += `<h5 class="do">${esc(o.label)}</h5><p>${o.html}</p>`; });
    if (P.say.length || P.student.length) h += `<h5 class="say">Say</h5><p>${P.say.map(s => `<b>${unq(s)}</b>`).join(' ')}${P.student.length ? (P.say.length ? '<br>' : '') + 'Students: ' + P.student.map(unq).join(' ') : ''}</p>`;
    if (P.watch.length) h += `<h5 class="watch">Watch for</h5><p>${P.watch.map(watchHtml).join('<br>')}</p>`;
    if (P.ell.length || P.tier2.length) h += `<h5 class="ell">ELL / Tier 2</h5><p>${P.ell.map(x => '<b>ELL:</b> ' + x).concat(P.tier2.map(x => '<b>Tier 2:</b> ' + x)).join('<br>')}</p>`;
    const t = toolsText(P); if (t) h += `<div class="tl"><b>Tools:</b> ${t}</div>`;
    const s = supportHtml(P); if (s) h += `<div class="sup"><h5>🧩 Visual / concrete support</h5>${s}</div>`;
    return h + '</div>';
  }
  function row(e) {
    const P = e.P;
    let c1 = `<b class="t">${esc(e.label)}</b>` + (e.q ? `<span class="q">${esc(e.q)}</span>` : '') + P.stu.map(s => `<div class="stu">${s}</div>`).join('');
    if (e.learn) c1 += keyWordsHtml();
    if (P.point.length && !e.same) c1 += `<div class="ptl"><b class="pt">Point:</b> ${P.point.join(' ')}</div>`;
    if (e.same) return `<tr><td>${c1}</td><td colspan="4" class="same">Same notes as ${esc(e.same)}.</td></tr>`;
    const c2 = li(P.steps) + P.other.map(o => `<p><b>${esc(o.label)}:</b> ${o.html}</p>`).join('') + (toolsText(P) ? `<p class="tl"><b>Tools:</b> ${toolsText(P)}</p>` : '');
    const c3 = P.say.map(s => `<b>${unq(s)}</b>`).join('<br>') + (P.student.length ? `<br>Students: ${P.student.map(unq).join(' ')}` : '');
    const c4 = P.watch.map(watchHtml).join('<br>');
    const c5 = P.ell.map(x => '<b>ELL:</b> ' + x).concat(P.tier2.map(x => '<b>Tier 2:</b> ' + x)).join('<br>');
    const s = supportHtml(P);
    return `<tr><td>${c1}</td><td>${c2}</td><td>${c3}</td><td>${c4}</td><td>${c5}</td></tr>` + (s ? `<tr class="suprow"><td class="suph">🧩 Visual / concrete support</td><td colspan="4" class="sup">${s}</td></tr>` : '');
  }
  function teacherDoc(which, layout) {
    which = which || 'lesson'; layout = layout === 'table' ? 'table' : 'cards';
    const parts_ = TOC.filter(p => which === 'both' || (which === 'xp' ? p.xp : !p.xp));
    const what = which === 'xp' ? 'Extra Practice' : which === 'both' ? 'Lesson and Extra Practice' : 'Lesson';
    let body = '';
    const THEAD = '<thead><tr><th>Problem</th><th class="do">Do</th><th class="say">Say</th><th class="watch">Watch for</th><th class="ell">ELL / Tier 2</th></tr></thead>';
    [parts_.filter(p => !p.xp), parts_.filter(p => p.xp)].forEach((grp, gi) => {
      let rows = '';
      grp.forEach(p => {
        const es = entries(p); if (!es.length) return;
        const brk = gi && body ? ' brk' : '';                          // Both: Extra Practice starts on a new page
        if (layout === 'cards') body += `<h2 class="sec${brk}" style="--pc:${esc(p.color)}">${esc(p.title)}</h2><div class="grid">${es.map(card).join('')}</div>`;
        else rows += `<tr class="sec" style="--pc:${esc(p.color)}"><td colspan="5">${esc(p.title)}</td></tr>${es.map(row).join('')}`;
      });
      if (rows) body += `<table class="${gi && body ? 'brk' : ''}">${THEAD}<tbody>${rows}</tbody></table>`;
    });
    const font = f => `${PLAYER_DIR}fonts/${f}`;
    const head = `${L.title || ''} · ${L.gradeName || L.grade || ''}`.replace(/["\\<>]/g, '');
    const portrait = layout === 'cards';
    return `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Teacher wording · ${esc(head)}</title><style>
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
.grid{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm}
.card{border:1.2px solid #1f4e8c;border-radius:3mm;padding:2.5mm 3.5mm;break-inside:avoid}
.card .t{font:700 11pt Lexend,sans-serif;color:#1f4e8c}.card .q{font-size:9.5pt;color:#444;margin:.5mm 0 1.5mm;font-style:italic;font-family:Andika,Lexend,sans-serif}
.stu{background:#eef4ff;border-radius:1.5mm;padding:1.2mm 2.5mm;font-weight:700;margin:1mm 0 1.5mm}
.card h5{margin:1.8mm 0 .3mm;font:700 8.5pt Lexend,sans-serif;text-transform:uppercase;letter-spacing:.04em}
.card p,.card ol{margin:0}.card ol,td ol{padding-left:5mm;margin:0}td p{margin:0 0 1mm}
.tl{font-size:9pt;color:#444;margin-top:1.5mm}.same{color:#666;font-style:italic;font-size:9pt}b.rs{color:#c62828}
table{width:100%;border-collapse:collapse}thead{display:table-header-group}
th{font:700 9pt Lexend,sans-serif;text-transform:uppercase;text-align:left;padding:1.8mm 2mm;border-bottom:2px solid #333}
td{vertical-align:top;padding:2mm;border-bottom:1px solid #ccc}tr{break-inside:avoid}
.sup{background:#f1f8f4;border:1.2px solid #2e7d5b;border-radius:2mm;padding:1.5mm 2.5mm;margin-top:2mm;font-size:9.5pt}.card .sup h5{margin:0 0 .8mm;color:#1f6b4a}
.sup p,.sup ol{margin:0 0 1mm}.sup ol{padding-left:5mm}.sup b.sh{color:#1f6b4a}tr.suprow td{border-bottom:1px solid #ccc}td.suph{font:700 9pt Lexend,sans-serif;color:#1f6b4a;text-align:right}td.sup{border-radius:0;margin:0}
td:first-child{width:23%}td b.t{font:700 10.5pt Lexend,sans-serif;color:#1f4e8c;display:block}
td .q{font-style:italic;color:#444;font-size:9pt;font-family:Andika,Lexend,sans-serif}.ptl{font-size:9pt;margin-top:1mm}
tr.sec td{background:var(--pc,#1f4e8c);color:#fff;font:700 10pt Lexend,sans-serif;padding:1.3mm 2mm}
.none{font:11pt Lexend,sans-serif;color:#666;margin-top:20px}
</style></head><body><div class="hd"><h1>${esc(L.title || '')}</h1><span>${esc([L.gradeName || L.grade, 'Teacher wording', what].filter(Boolean).join(' · '))}${L.ccss ? ' · ' + esc(L.ccss) : ''}</span></div>
${body || '<p class="none">No teacher wording for this part yet.</p>'}</body></html>`;
  }

  /* ---------- open / close, where am I ---------- */
  function closeAll() { tocBox.classList.remove('open'); printBox.classList.remove('open'); $('navToc').classList.remove('on'); $('navPrint').classList.remove('on'); }
  function toggle(which) {
    const box = which === 'toc' ? tocBox : printBox, open = !box.classList.contains('open');
    closeAll(); if (!open) return;
    if (which === 'toc') { tocView = null; renderToc(); } else renderPrint();
    box.classList.add('open'); $(which === 'toc' ? 'navToc' : 'navPrint').classList.add('on');
    const h = box.querySelector('.ntp.here'); if (h) h.scrollIntoView({ block: 'nearest' });
  }
  $('navToc').onclick = e => { e.stopPropagation(); toggle('toc'); };
  $('navPrint').onclick = e => { e.stopPropagation(); toggle('print'); };
  const outside = e => { if (!tocBox.contains(e.target) && !printBox.contains(e.target) && !e.target.closest('#navbar')) closeAll(); };
  document.addEventListener('pointerdown', outside, true);
  window.addEventListener('keydown', e => {
    const t = e.target; if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
    if ($('fbm') && $('fbm').classList.contains('open')) return;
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

  Object.assign(window.AwsajNav, { toc: TOC, teacherDoc, openContents: () => toggle('toc'), openPrint: () => toggle('print'), printPdf, printWords });
})();
