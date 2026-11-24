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
  function renderPrint() {
    const sheetMode = mode() === 'sheet';
    const item = (act, icon, title, sub, extra) => `<div class="npi-row"><button class="npi" data-a="${act}" role="menuitem"><span class="ic">${icon}</span><span><b>${title}</b><small>${sub}</small></span></button>${extra || ''}</div>`;
    const open = url => url ? `<a class="npo" href="${esc(url)}" target="_blank" rel="noopener" title="Open the PDF in a new tab">Open ↗</a>` : '';
    let h = `<div class="nph"><b>🖨 Print</b><button class="npx" data-x="1" title="Close (Esc)">✕</button></div><div class="npb">`;
    h += '<div class="nps">For students</div>';
    h += L.sheet ? item('sheet', '📄', 'Student sheet', 'The lesson sheet, ready to hand out', open(L.sheet)) : '';
    h += extraUrl ? item('extra', '➕', 'Extra Practice', 'More problems for early finishers or another day', open(extraUrl)) : '';
    if (sheetMode && document.getElementById('printBtn')) h += item('marked', '✏️', 'Student sheet with my writing', 'What is drawn on the sheet here, printed or saved as a PDF');
    h += '<div class="nps">For teachers (small groups)</div>';
    h += item('tw-lesson', '🗣', 'Teacher wording: Lesson', 'What to say for every problem, Warm-up to Exit ticket');
    if (hasXpWords) { h += item('tw-xp', '🗣', 'Teacher wording: Extra Practice', 'What to say for the Extra Practice problems');
      h += item('tw-both', '🗣', 'Teacher wording: Both', 'The lesson, then Extra Practice'); }
    printBox.innerHTML = h + '</div>';
  }
  printBox.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.x) return closeAll();
    const a = b.dataset.a; closeAll();
    if (a === 'sheet') printPdf(L.sheet, 'Student sheet');
    else if (a === 'extra') printPdf(extraUrl, 'Extra Practice');
    else if (a === 'marked') $('printBtn').click();
    else if (a && a.startsWith('tw-')) printWords(a.slice(3));
  });
  // a PDF prints through a hidden frame (Chrome and Edge print the PDF itself); if that is blocked, it opens in a new tab
  function printFrame(setup, what) {
    const old = $('navPrintFrame'); if (old) old.remove();
    const f = document.createElement('iframe'); f.id = 'navPrintFrame'; f.setAttribute('aria-hidden', 'true'); f.tabIndex = -1;
    f.onload = () => setTimeout(() => {
      try { f.contentWindow.focus(); f.contentWindow.print(); } catch (e) { if (what.url) window.open(what.url, '_blank', 'noopener'); }
    }, what.url ? 600 : 250);
    setup(f); document.body.appendChild(f);
    toast('Opening the print window: ' + what.name + ' …');
  }
  function printPdf(url, name) { if (!url) return; printFrame(f => { f.src = url; }, { url, name }); }
  function printWords(which) {
    const html = teacherDoc(which);
    printFrame(f => { f.srcdoc = html; }, { name: 'Teacher wording' });
  }

  /* ---------- teacher wording (an A4 document from window.LESSON) ---------- */
  // same colored blocks as the Guide D panel: For the class, Point, Do, Say, Watch for, ELL / Tier 2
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
  function shapeHost(el) {
    const lead = [], blocks = [], tools = []; let part = null;
    const blockOf = (kind, label) => { let b = blocks.find(x => x.kind === kind && (kind !== 'oth' || x.label === label));
      if (!b) { b = { kind, label, parts: [] }; blocks.push(b); } return b; };
    [...el.childNodes].forEach(n => {
      if (n.nodeType === 3 && !n.textContent.trim()) return;
      if (n.nodeType === 1 && n.matches('.gtools')) return tools.push(n);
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
      const d = document.createElement('div'); d.className = 'blk k-' + b.kind;
      const h = document.createElement('div'); h.className = 'bh'; h.textContent = b.label; d.appendChild(h);
      b.parts.forEach(pt => { const l = document.createElement('div'); l.className = 'bl';
        if (pt.sub) { const s = document.createElement('b'); s.className = 'sub'; s.textContent = pt.sub + ': ';
          const f = pt.nodes[0]; if (f && f.nodeType === 1 && f.tagName === 'P') f.insertBefore(s, f.firstChild); else l.appendChild(s); }
        pt.nodes.forEach(n => l.appendChild(n)); d.appendChild(l); });
      el.appendChild(d);
    };
    blocks.filter(b => b.kind === 'stu').forEach(add);
    lead.forEach(n => el.appendChild(n));
    blocks.filter(b => b.kind !== 'stu').forEach(add);
    tools.forEach(t => { let list = []; try { list = JSON.parse(t.dataset.tools || '[]'); } catch (e) { }
      if (!list.length) return; const d = document.createElement('div'); d.className = 'tools';
      d.innerHTML = '<b>Tools:</b> ' + list.map(c => esc(c.label || toolName(c.k))).join(' · '); el.appendChild(d); });
  }
  function shape(html, intro) {
    if (intro && !/<h4>\s*Introduce/i.test(html)) {
      const plain = html.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' '), it = String(intro).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
      if (!plain.includes(it)) html = `<h4>Introduce</h4><p>${intro}</p>` + html;
    }
    html = html.replace(/“([^”<]{2,300})”/g, '<b class="kw">“$1”</b>');
    const box = document.createElement('div'); box.innerHTML = html;
    box.querySelectorAll('script, button').forEach(x => x.remove());
    [box, ...box.querySelectorAll('*')].filter(e => [...e.children].some(c => c.tagName === 'H4')).forEach(shapeHost);
    return box.innerHTML;
  }
  const vocab = () => (L.vocab || L.keyWords || []).map(v => {
    const isAr = x => /[؀-ۿ]/.test(x || '');
    if (Array.isArray(v)) return isAr(v[1]) ? { en: v[0], ar: v[1], tr: v[2] } : { en: v[0], m: v[1], ar: v[2], tr: v[3] };
    return v && typeof v === 'object' ? { en: v.en || v.w || v.term || v.word, m: v.m || v.meaning, ar: v.ar || v.arabic, tr: v.tr || v.translit } : { en: String(v) };
  }).filter(v => v.en);
  const G = L.guide || {};
  function problemCard(it, prev) {
    const g = it.key && GP[it.key]; if (!g) return '';
    const q = it.text ? `<div class="q"><span>Problem</span> ${esc(it.text)}</div>` : '';
    // the same note as the problem before (warm-up boxes): print it once
    const same = prev && GP[prev.key] && (GP[prev.key].html || '') === (g.html || '') && g.html;
    const note = same ? (g.intro ? shape(`<h4>Introduce</h4><p>${g.intro}</p>`) : '') + `<div class="same">Same notes as ${esc(GP[prev.key].label)}.</div>` : shape(g.html || '', g.intro);
    return `<div class="prob"><div class="ph">${esc(g.label)}</div>${q}${note}</div>`;
  }
  function partHtml(p) {
    let body = '';
    if (p.pfx === 'learn') {
      const si = L.studentIntro || L.student_intro || (GP.learn && GP.learn.intro) || '', vs = vocab();
      if (si) body += `<div class="blk k-stu"><div class="bh">For the class</div><div class="bl"><p>${si}</p></div></div>`;
      if (vs.length) body += '<div class="blk k-kw"><div class="bh">Key words</div><table class="kwt">' + vs.map(v =>
        `<tr><td class="en">${esc(v.en)}</td><td class="ar" lang="ar" dir="rtl">${esc(v.ar || '')}</td><td class="tr">${esc(v.tr || '')}</td><td class="m">${esc(v.m || '')}</td></tr>`).join('') + '</table></div>';
      if (GP.learn && GP.learn.html) body += shape(GP.learn.html);
      else if (G.Learn) body += shape(G.Learn);
    } else {
      const general = p.pfx === 'warm' && GP.warm ? GP.warm.html : '';
      const secNote = !p.xp && G[p.sec] ? G[p.sec] : '';
      if (secNote) body += `<div class="secnote"><div class="sn">This part of the lesson</div>${shape(secNote)}</div>`;
      else if (general) body += `<div class="secnote"><div class="sn">This part of the lesson</div>${shape(general)}</div>`;
      // older lessons have one note for all the warm-up boxes: list the boxes once, under that note
      const shared = p.items.filter(it => it.key === p.pfx);
      if (shared.length) body += '<div class="prob"><div class="ph">Problems</div><ol class="plist">' +
        shared.map(it => `<li><b>${esc(it.label.replace(/^\S+ /, ''))}</b> ${esc(it.text)}</li>`).join('') + '</ol></div>';
      const seen = new Set();
      let prev = null; p.items.forEach(it => { if (!it.key || it.key === p.pfx || seen.has(it.key)) return; seen.add(it.key); body += problemCard(it, prev); prev = it; });
    }
    if (!body) return '';
    return `<section class="part" style="--pc:${esc(p.color)}"><h2>${esc(p.title)}</h2>${body}</section>`;
  }
  function teacherDoc(which) {
    which = which || 'lesson';
    const parts = TOC.filter(p => which === 'both' || (which === 'xp' ? p.xp : !p.xp));
    const what = which === 'xp' ? 'Extra Practice' : which === 'both' ? 'Lesson and Extra Practice' : 'Lesson';
    const body = parts.map(partHtml).filter(Boolean).join('');
    const font = f => `${PLAYER_DIR}fonts/${f}`;
    const head = `${esc(L.title || '')} · ${esc(L.gradeName || L.grade || '')}`;
    return `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Teacher wording · ${head}</title><style>
@font-face{font-family:Lexend;src:url(${font('lexend-400.woff')}) format('woff');font-weight:400}
@font-face{font-family:Lexend;src:url(${font('lexend-700.woff')}) format('woff');font-weight:700}
@font-face{font-family:Andika;src:url(${font('andika-400.woff')}) format('woff');font-weight:400}
@font-face{font-family:Andika;src:url(${font('andika-700.woff')}) format('woff');font-weight:700}
@page{size:A4;margin:13mm 13mm 15mm;@bottom-right{content:"Page " counter(page) " of " counter(pages);font:9pt Lexend,sans-serif;color:#555;white-space:nowrap;width:30mm}
  @bottom-left{content:"${head.replace(/["\\]/g, '')} · Teacher wording";font:8pt Lexend,sans-serif;color:#888;white-space:nowrap;width:150mm}}
*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#111}
body{font:10.5pt/1.38 Andika,'Segoe UI',sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
header{border-bottom:2.5px solid #1F4E8C;padding:0 0 6px;margin:0 0 8px}
header h1{font:700 17pt Lexend,sans-serif;margin:0;color:#14325a}header .sub{font:9.5pt Lexend,sans-serif;color:#555;margin-top:2px}
header .what{display:inline-block;font:700 9pt Lexend,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#fff;background:#1F4E8C;border-radius:4px;padding:2px 8px;margin-bottom:5px}
.part{break-before:page}.part:first-of-type{break-before:auto}
h2{font:700 13pt Lexend,sans-serif;color:#fff;background:var(--pc,#1F4E8C);border-radius:6px;padding:5px 12px;margin:0 0 8px;break-after:avoid}
.secnote{border:1.5px dashed #b8c2cf;border-radius:8px;padding:5px 9px;margin:0 0 9px}
.secnote .sn{font:700 8.5pt Lexend,sans-serif;letter-spacing:.07em;text-transform:uppercase;color:#5a6b80}
.secnote h4{font:700 9pt Lexend,sans-serif;margin:5px 0 1px;color:#334}.secnote p{margin:0 0 3px}
.prob{border-left:5px solid var(--pc,#1F4E8C);padding:2px 0 2px 10px;margin:0 0 10px;break-inside:avoid}
.prob .ph{font:700 11.5pt Lexend,sans-serif;color:#111;margin:0 0 3px}
.q{font-size:9.5pt;color:#333;background:#f4f4f4;border-radius:5px;padding:3px 8px;margin:0 0 5px}.q span{font:700 7.5pt Lexend,sans-serif;letter-spacing:.07em;text-transform:uppercase;color:#777;margin-right:4px}
.blk{border-radius:6px;padding:3px 9px 4px;margin:4px 0;border-left:4px solid var(--gk,#5a6b80);background:var(--gs,#f3f5f8);break-inside:avoid}
.blk .bh{font:700 8.5pt Lexend,sans-serif;letter-spacing:.07em;text-transform:uppercase;color:var(--gk,#5a6b80);margin:0 0 1px}
.blk .bl p{margin:0 0 2px}.blk ol,.blk ul{margin:1px 0 1px 18px;padding:0}.blk li{margin:1px 0}.blk ol{list-style:none;margin-left:2px}
.blk .sub{font:700 8.5pt Lexend,sans-serif;color:var(--gk,#5a6b80)}
.k-stu{--gk:#1F4E8C;--gs:#fff;border:1.8px solid #1F4E8C;border-left-width:5px;font-size:11.5pt}.k-stu .bl p{font-weight:700;color:#14325a}
.k-pt{--gk:#6A3FA0;--gs:#f3edfb}.k-do{--gk:#2E7D32;--gs:#ebf6ec}.k-say{--gk:#1F5FA8;--gs:#e7f0fb}
.k-watch{--gk:#c62828;--gs:#fdeceb}.k-acc{--gk:#b35300;--gs:#fff1e1}.k-kw{--gk:#0f766e;--gs:#e8f6f4}
b.kw{color:#0d2f5c}.tools{font-size:9.5pt;color:#333;margin:3px 0 0}.tools b{font-family:Lexend,sans-serif}
.kwt{border-collapse:collapse;width:100%;margin:2px 0}.kwt td{padding:2px 6px;border-bottom:1px solid #cfe5e1;vertical-align:top}
.kwt .en{font-weight:700;white-space:nowrap}.kwt .ar{font:12pt 'Segoe UI',Tahoma,'Noto Naskh Arabic',sans-serif;white-space:nowrap}.kwt .tr{font-style:italic;color:#444;white-space:nowrap}.kwt .m{color:#333}
.plist{list-style:none;margin:0;padding:0;columns:2;column-gap:14px;font-size:9.5pt}.plist li{break-inside:avoid;margin:0 0 2px}.plist b{font-family:Lexend,sans-serif;margin-right:4px}
.same{font-size:9pt;color:#666;font-style:italic;margin:2px 0 0}
.none{font:11pt Lexend,sans-serif;color:#666;margin-top:20px}
</style></head><body><header><div class="what">Teacher wording · ${esc(what)}</div><h1>${esc(L.title || '')}</h1>
<div class="sub">${esc([L.gradeName || L.grade, L.wrm, L.ccss].filter(Boolean).join(' · '))}</div></header>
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
