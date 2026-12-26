/* The assessment viewer (Tim, 20 Dec, mockup 21b Option A "Stays on this page"). Every assessment (strand assessments, unit
   pre/post, weekly quizzes, domain assessments, step checks, pathway quizzes) opens here in the same tab: assess-open.js sends
   each assessment link and Print here.
     lessons/tests/view.html?paper=lessons/tests/<folder>/<form>.pdf&mode=paper|board|key|keyboard&name=...&from=...&back=<url>
       b=1 / kb=1   the paper / key has board slides (the paper player); when missing, assess.js is asked
       q=<number>   with mode=board or keyboard: open at that question with its steps showing
       print=1      print the paper (or the key) as soon as it is ready
   Paper and Key: the PDF's pages, drawn with pdf.js (the reader the lesson player uses for its PDF view).
   On the board / Key on the board: the paper player (lessons/paper/?pdf=...), one question per slide, inside the page; its own
   Back is hidden (the bar here has Back). Back: to the page the teacher came from, the same row lit (assess-open.js).
   Show me (Tim, 23 Dec, "Show me button on each question"): every question on the paper has a Show me button on its top edge; it
   opens the board at that question with its steps, pictures and tools. On the board each question has the same button
   (lessons/paper/ &help=ask). Nothing helps until it is pressed, and the buttons are on the screen only, never in print.
   Family pages and challenge tasks (Tim, 26 Dec: "new pdf pages have the feedback button"): ?paper=lessons/family/... or
   lessons/challenge/... open here too, in their own tab: the same bar with the name, Print and Feedback, and only the buttons
   the paper has (a family page has no key; a challenge task has Paper and Key). Back closes the tab.
   The Feedback pill is lessons/player/sitefb.js (view.html).
   Files: assessments are paper PDFs <name>.pdf with their key <name>-key.pdf, and a question list (items.json) for the board. */
(function () {
  'use strict';
  const Q = new URLSearchParams(location.search);
  const HERE = (document.currentScript && document.currentScript.src) || location.href;
  const ROOT = new URL('../../', HERE).href;
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const site = p => new URL(String(p || '').replace(/^\/+/, ''), ROOT).href;
  let paper = String(Q.get('paper') || '').replace(/^\/+/, '');
  if (/-key\.pdf$/i.test(paper)) paper = paper.replace(/-key\.pdf$/i, '.pdf');
  const ok = /^lessons\/(tests|family|challenge)\/[^?#]+\.pdf$/i.test(paper) && paper.indexOf('..') < 0;
  const key = paper.replace(/\.pdf$/i, '-key.pdf');
  let back = Q.get('back') || '';
  try { const b = new URL(back, location.href); back = back && b.origin === location.origin ? b.href : ''; } catch (e) { back = ''; }
  const from = Q.get('from') || (back ? 'where you were' : 'the website');
  // the name: given by the row, else read from the file name ("g3-geometry/standard-pre.pdf" -> "G3 geometry · Standard pre")
  const fileName = p => p.replace(/^lessons\/(tests|family|challenge)\//, '').replace(/\.pdf$/i, '').split('/').map(s => s.replace(/[-_]+/g, ' ')).join(' \u00b7 ').replace(/^./, c => c.toUpperCase());
  const KIND = (/^lessons\/(family|challenge)\//.exec(paper) || [])[1] || '';   // '' = an assessment
  const name = Q.get('name') || (ok ? fileName(paper) : 'Assessment');
  let mode = /^(paper|board|key|keyboard|reteach)$/.test(Q.get('mode') || '') ? Q.get('mode') : 'paper';
  const noBoard = !!KIND;   // a challenge task's board is its own button in the Challenge pop-up
  const has = { paper: ok, key: false, board: Q.get('b') === '1', keyboard: Q.get('kb') === '1', reteach: ok && !KIND && !/\/(strand|diagnostic|minimal|guided)/.test(paper) };
  const pass = ['layout', 'bar'].filter(k => Q.get(k)).map(k => '&' + k + '=' + encodeURIComponent(Q.get(k))).join('');

  const IC = {
    back: '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>',
    paper: '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"><path d="M6 4l14 8-14 8z"/></svg>',
    board: '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M12 16v4M8 20h8"/></svg>',
    key: '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="7.5" cy="12" r="3.5"/><path d="M11 12h10M17 12v3M20 12v2"/></svg>',
    reteach: '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 2.5-5.8"/><path d="M4 4v5h5"/></svg>',
    print: '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9V3h12v6M6 18H4v-7h16v7h-2"/><rect x="6" y="14" width="12" height="7"/></svg>'
  };
  const CSS = `
  html,body{margin:0;height:100%;background:#F6EEDC;color:#1A1614;font-family:Archivo,system-ui,sans-serif}
  .av-bar{position:sticky;top:0;z-index:5;display:flex;align-items:center;gap:14px;background:#1A1614;color:#fff;padding:9px 16px;min-height:52px;box-sizing:border-box;border-bottom:3px solid #F6C96A}
  .av-back{all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:6px;background:#fff;color:#1A1614;border:3px solid #F6C96A;border-radius:8px;padding:6px 13px 6px 9px;font-weight:800;font-size:15px;box-shadow:3px 3px 0 #F6C96A;line-height:1.15;max-width:min(430px,42vw)}
  .av-back svg{flex:0 0 auto}.av-back:hover{background:#FFF4DC}.av-back:focus-visible,.av-sw button:focus-visible,.av-pr:focus-visible{outline:3px solid #7FB2FF;outline-offset:2px}
  .av-nm{flex:1;min-width:0;display:flex;flex-direction:column;line-height:1.15}
  .av-nm small{font:600 12px/1.2 "JetBrains Mono",ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase;color:#F6C96A}
  .av-nm b{font-weight:800;font-size:17px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .av-sw{display:inline-flex;border:2px solid #fff;border-radius:8px;overflow:hidden;flex:0 0 auto}
  .av-play #awHelpBtn,.av-play #sfbBtn{display:none!important}
  .av-sw[hidden],.av-sw button[hidden]{display:none!important}
  .av-sw button{all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:6px;padding:7px 13px;font-weight:700;font-size:14px;color:#fff;background:#1A1614;white-space:nowrap}
  .av-sw button+button{border-left:2px solid #fff}
  .av-sw button[aria-pressed=true]{background:#F6C96A;color:#1A1614}
  .av-sw button[data-m=paper] svg{color:#5FBF63}.av-sw button[data-m=key] svg,.av-sw button[data-m=keyboard] svg{color:#B9A4F2}
  .av-sw button[aria-pressed=true] svg{color:#1A1614}
  .av-sw button:disabled{cursor:default;opacity:.4}
  .av-pr{all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:6px;border:2px solid #fff;border-radius:8px;padding:7px 13px;font-weight:700;font-size:14px;flex:0 0 auto}
  .av-pr:hover,.av-sw button:not([aria-pressed=true]):not(:disabled):hover{background:#3A332F}
  .av-main{position:relative;height:calc(100vh - 52px)}
  .av-pdf{height:100%;overflow:auto;box-sizing:border-box;padding:22px 16px 40px;display:flex;flex-direction:column;align-items:center;gap:18px}
  .av-pdf canvas{background:#fff;border:3px solid #1A1614;box-shadow:6px 6px 0 #1A1614;max-width:100%;height:auto}
  .av-pg{position:relative;max-width:100%;flex:0 0 auto}.av-pg canvas{display:block}
  .av-show{all:unset;cursor:pointer;position:absolute;transform:translate(-100%,-50%);display:inline-flex;align-items:center;gap:6px;background:#1F4E8C;color:#fff;border:2px solid #fff;border-radius:999px;padding:4px 13px 4px 10px;font-weight:800;font-size:14px;line-height:1.2;white-space:nowrap;box-shadow:0 0 0 2px #1F4E8C}
  .av-show:hover{background:#163A69}.av-show:focus-visible{outline:3px solid #F6C96A;outline-offset:3px}
  .av-show svg{width:11px;height:11px;fill:currentColor}
  .av-kick{align-self:stretch;max-width:880px;margin:0 auto;width:100%;font:600 12px/1.3 "JetBrains Mono",ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;color:#5A4F47}
  .av-kick b{color:#1A1614}
  .av-frame{border:0;width:100%;height:100%;display:block;background:#fff}
  .av-msg{max-width:620px;margin:60px auto;background:#fff;border:3px solid #1A1614;box-shadow:6px 6px 0 #1A1614;padding:22px 26px;font-size:17px;line-height:1.45}
  .av-msg h1{margin:0 0 8px;font-size:22px}
  .av-msg a{color:#1F4E8C;font-weight:700}
  @media (max-width:900px){.av-bar{flex-wrap:wrap}.av-nm{order:3;flex-basis:100%}}
  @media print{.av-bar{display:none}}`;

  const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
  document.title = name + ' \u00b7 Elementary Math';
  const LAB = { paper: 'Paper', board: 'On the board', key: 'Key', keyboard: 'Key on the board', reteach: 'Reteach' };
  const TIPS = { paper: 'Paper: the paper to print for each student (PDF)', board: 'On the board: the questions one at a time, with no answers',
    key: 'Key: the answer key (PDF)', keyboard: 'Key on the board: go over the key one question at a time (Show answer, step by step)', reteach: 'Reteach: tap the questions most students missed and get a short page. You can skip it' };
  const KICK = { paper: 'Paper \u00b7 print one for each student', board: 'On the board \u00b7 one question at a time, no answers', key: 'Answer key', keyboard: 'Key on the board', reteach: 'Reteach page' };
  if (KIND) { KICK.paper = KIND === 'family' ? 'Family page \u00b7 one for each student to take home' : 'Paper \u00b7 the student page'; TIPS.paper = 'Paper: the student page to print (PDF)'; TIPS.key = 'Key: the answer guide for the teacher (PDF)'; }
  document.body.innerHTML = `<header class="av-bar" data-av-bar>
      <button type="button" class="av-back" data-av-back title="${KIND ? 'Close this page' : 'Back: to ' + esc(from) + ', the same row'}">${IC.back}<span>${KIND ? 'Close' : 'Back to ' + esc(from)}</span></button>
      <div class="av-nm"><small>${KIND === 'family' ? 'Family page' : KIND ? 'Challenge task' : 'Assessment'}</small><b data-av-name>${esc(name)}</b></div>
      <span class="av-sw" role="group" aria-label="Paper, on the board, or key">${['paper', 'board', 'key', 'keyboard', 'reteach'].map(m => `<button type="button" data-m="${m}" aria-pressed="false" title="${esc(TIPS[m])}"${m === 'keyboard' || m === 'reteach' ? ' hidden' : ''}>${IC[m === 'keyboard' ? 'board' : m]}${LAB[m]}</button>`).join('')}</span>
      <button type="button" class="av-pr" data-av-print title="Print: the paper (or the key, when the key is showing)">${IC.print}Print</button>
    </header><main class="av-main" data-av-main></main>`;
  const main = document.querySelector('[data-av-main]');

  function goBack() {
    if (KIND && !back) { window.close(); setTimeout(() => { location.href = ROOT + 'index.html'; }, 300); return; }   // its own tab: close it, else the website
    try { sessionStorage.setItem('awsajViewBack', '1'); } catch (e) { }
    let same = false; try { same = !!document.referrer && document.referrer.split('#')[0] === back.split('#')[0] && history.length > 1; } catch (e) { }
    if (back && same) history.back();
    else location.href = back || ROOT + 'index.html';
  }
  document.querySelector('[data-av-back]').onclick = goBack;
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !document.fullscreenElement && e.target === document.body) goBack(); });

  function printPdf(u) {
    const f = document.createElement('iframe'); f.style.cssText = 'position:fixed;right:0;bottom:0;width:1px;height:1px;border:0;opacity:0'; f.src = u;
    f.onload = () => { try { f.contentWindow.focus(); f.contentWindow.print(); } catch (e) { window.open(u, '_blank'); } setTimeout(() => f.remove(), 60000); };
    document.body.appendChild(f);
  }
  document.querySelector('[data-av-print]').onclick = () => {
    const rt = mode === 'reteach' && document.querySelector('[data-av-view=reteach]');
    if (rt && rt.contentWindow.AwsajReteach && rt.contentWindow.AwsajReteach.on.size) { rt.contentWindow.focus(); return rt.contentWindow.print(); }   // the page made there
    printPdf(site(mode === 'key' || mode === 'keyboard' ? (has.key ? key : paper) : paper));
  };

  function fail(msg) {
    main.innerHTML = `<div class="av-msg" data-av-fail><h1>This assessment could not be opened</h1><p>${esc(msg)}</p><p><button type="button" class="av-back" data-av-back2>${IC.back}<span>Back to ${esc(from)}</span></button></p></div>`;
    main.querySelector('[data-av-back2]').onclick = goBack;
  }

  // the Show me buttons of one page. A question's number is small type at the left edge of its box: in the left column, or beside
  // the last one in the right column. Numbers run on through the paper, so each page looks for the next one. Checked on all 1,527
  // papers (lessons/_kit/handoff/team/tests/paper_showme_test.js): every question found, never two places for one number.
  async function showButtons(pg, v0, page, n) {
    const T = (await pg.getTextContent()).items, X = i => i.transform[4], Y = i => i.transform[5], found = [];
    const nums = T.filter(i => /^\d{1,3}$/.test(i.str.trim()) && i.transform[0] >= 9 && i.transform[0] <= 13.5);
    for (let last = null; ;) {
      const h = nums.filter(i => +i.str.trim() === n && (X(i) > 40 && X(i) < 48 ? !last || Y(i) < Y(last) - 20
        : last && X(last) < 48 && X(i) > 281 && X(i) < 327 && Math.abs(Y(i) - Y(last)) < 22)).sort((a, b) => X(a) - X(b));
      if (!h.length) break;
      last = h[0]; found.push({ n: n++, x: X(last), y: Y(last), right: X(last) > 100 });
    }
    found.forEach((f, i) => {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'av-show'; b.dataset.avShow = f.n;
      const half = found[i + 1] && found[i + 1].right, edge = half ? found[i + 1].x - 26 : v0.width - 40;
      b.style.left = (edge / v0.width * 100) + '%'; b.style.top = ((v0.height - f.y - 23) / v0.height * 100) + '%';
      b.title = 'Show me: question ' + f.n + ' step by step, with pictures and tools'; b.setAttribute('aria-label', 'Show me question ' + f.n);
      b.innerHTML = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 1l9 5-9 5z"/></svg>Show me';
      b.onclick = () => { openQ = f.n; show(mode === 'key' ? 'keyboard' : 'board'); };
      page.appendChild(b);
    });
    return n;
  }
  let openQ = +Q.get('q') || 0;   // the question the board opens at, its steps showing

  let job = 0;
  async function showPdf(rel) {
    const my = ++job;
    main.innerHTML = `<div class="av-pdf" data-av-view="pdf"><div class="av-kick"><b>${esc(KICK[mode])}</b></div></div>`;
    const box = main.firstChild;
    if (!window.pdfjsLib) { box.insertAdjacentHTML('beforeend', `<div class="av-msg">The PDF reader could not load. <a href="${esc(site(rel))}">Open the PDF</a></div>`); return; }
    try {
      pdfjsLib.GlobalWorkerOptions.workerSrc = new URL('../player/vendor/pdf.worker.min.js', HERE).href;
      const pdf = await pdfjsLib.getDocument(site(rel)).promise;
      const W = Math.min(880, box.clientWidth - 40), dpr = Math.min(2, window.devicePixelRatio || 1);
      let nextQ = 1;
      for (let i = 1; i <= pdf.numPages; i++) {
        if (my !== job) return;
        const pg = await pdf.getPage(i), v0 = pg.getViewport({ scale: 1 }), s = W / v0.width, v = pg.getViewport({ scale: s * dpr });
        const c = document.createElement('canvas'); c.width = Math.round(v.width); c.height = Math.round(v.height);
        c.style.width = Math.round(v.width / dpr) + 'px';
        const page = document.createElement('div'); page.className = 'av-pg'; c.setAttribute('aria-label', 'Page ' + i + ' of ' + pdf.numPages); c.dataset.avPage = i;
        page.appendChild(c); box.appendChild(page);
        await pg.render({ canvasContext: c.getContext('2d'), viewport: v }).promise;
        if (has[mode === 'key' ? 'keyboard' : 'board']) try { nextQ = await showButtons(pg, v0, page, nextQ); } catch (e) { }
      }
      box.dataset.avPages = pdf.numPages;
    } catch (e) {
      if (my === job) box.insertAdjacentHTML('beforeend', `<div class="av-msg">This PDF could not be shown here. <a href="${esc(site(rel))}">Open the PDF</a></div>`);
    }
  }
  function showBoard(rel) {
    ++job;
    const at = '&help=ask' + (openQ ? '&q=' + openQ + '&show=1' : ''); openQ = 0;
    main.innerHTML = `<iframe class="av-frame" data-av-view="board" title="${esc(KICK[mode])}" allow="fullscreen" allowfullscreen src="${esc(ROOT + 'lessons/paper/?pdf=' + encodeURIComponent(rel).replace(/%2F/g, '/') + at + pass)}"></iframe>`;
    const f = main.firstChild;
    // the paper player's own Back is hidden: Back is in this bar (and goes to the page the teacher came from)
    f.addEventListener('load', () => {
      try {
        if (!/\/lessons\/paper\/(index\.html)?$/.test(f.contentWindow.location.pathname)) { goBack(); return; }   // its menu's "Back to the website"
        const d = f.contentDocument, s = d.createElement('style');
        s.textContent = '#apBack,#coachBack,.pp-fail a[href]{display:none!important}'; d.head.appendChild(s);
        const w = f.contentWindow; if (w.AwsajAplus) w.AwsajAplus.goBack = goBack;
      } catch (e) { }
    });
  }
  // the reteach page (lessons/reteach/): the questions tapped stay while this page is open, nowhere else
  function showReteach() {
    ++job;
    main.innerHTML = `<iframe class="av-frame" data-av-view="reteach" title="Reteach page" src="${esc(ROOT + 'lessons/reteach/?paper=' + encodeURIComponent(paper).replace(/%2F/g, '/') + (Q.get('rq') ? '&q=' + encodeURIComponent(Q.get('rq')) : ''))}"></iframe>`;
  }
  function show(m) {
    if (!has[m]) m = 'paper';
    mode = m;
    document.body.classList.toggle('av-play', m === 'board' || m === 'keyboard');   // the player has its own Help and Feedback: these two would cover its Show answer (the reteach page sets it too)
    document.querySelectorAll('.av-sw [data-m]').forEach(b => b.setAttribute('aria-pressed', b.dataset.m === m ? 'true' : 'false'));
    const u = new URL(location.href); u.searchParams.set('mode', m); u.searchParams.delete('print'); u.searchParams.delete('q'); history.replaceState(history.state, '', u.href);
    if (m === 'paper') showPdf(paper); else if (m === 'key') showPdf(key); else if (m === 'board') showBoard(paper); else if (m === 'reteach') showReteach(); else showBoard(key);
  }
  document.querySelector('.av-sw').addEventListener('click', e => { const b = e.target.closest('[data-m]'); if (b && !b.disabled && b.dataset.m !== mode) show(b.dataset.m); });
  function marks() {
    document.querySelectorAll('.av-sw [data-m]').forEach(b => { const m = b.dataset.m; b.disabled = !has[m]; if (m === 'keyboard' || m === 'reteach') b.hidden = !has[m]; if (!has[m]) b.title = LAB[m] + ': not ready yet'; if (KIND && !has[m]) b.hidden = true; });
    if (KIND && !has.key) document.querySelector('.av-sw').hidden = true;
  }

  if (!ok) { marks(); fail('The link does not name a paper.'); return; }
  const head = u => fetch(site(u), { method: 'HEAD', cache: 'no-cache' }).then(r => r.ok).catch(() => false);
  const askBoard = !noBoard && (Q.get('b') == null) ? new Promise(res => {   // opened straight from a link (new tab, bookmark): ask assess.js which papers have slides
    const sc = document.createElement('script'); sc.src = ROOT + 'lessons/tests/assess.js';
    sc.onload = () => { try { window.AwsajAssess.load(ROOT).then(() => { has.board = !!window.AwsajAssess.slidesHref(paper); has.keyboard = !!window.AwsajAssess.slidesHref(key); res(); }, res); } catch (e) { res(); } };
    sc.onerror = () => res(); document.head.appendChild(sc);
  }) : Promise.resolve();
  Promise.all([head(paper), head(key), askBoard]).then(([p, k]) => {
    has.paper = p; has.key = k; if (!k) has.keyboard = false;
    marks();
    if (!p) { fail('The paper is not on the website yet.'); return; }
    show(mode);
    if (Q.get('print') === '1') document.querySelector('[data-av-print]').click();
  });
  // a family page's own name, from the list its builder writes
  if (KIND === 'family' && !Q.get('name')) fetch(ROOT + 'lessons/family/index.json').then(r => r.json()).then(F => {
    const f = Object.values(F).find(x => 'lessons/family/' + x[0] === paper); if (!f) return;
    document.querySelector('[data-av-name]').textContent = f[1]; document.title = f[1] + ' \u00b7 Family page \u00b7 Elementary Math'; }).catch(() => { });
  window.AwsajView = { show, goBack, has };
})();
