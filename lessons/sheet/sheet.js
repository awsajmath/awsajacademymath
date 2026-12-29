/* A MathWorksheets4Kids (MW4K) sheet in the lesson player, with the player's pens, Magic pen, zoom, board and tools
   (Tim, 23 Dec: the sheet fills the screen, "Back to the lesson" returns to the same slide).

   lessons/sheet/?id=<Drive file id>&t=<title>&g=<grade>&from=<lesson slug>

   The sheet is NEVER saved on this site: MW4K's terms (mathworksheets4kids.com/terms.php) do not allow it. Its PDF is read
   into this page only, and goes when the page closes. Where it comes from is SOURCES below, tried in order; when none can
   give it, the start screen lets the teacher open the sheet in Drive, download it and pick the file.

   Once the PDF is here the page is written again as a lesson page whose student sheet is that PDF (the same way
   lessons/paper/paper.js does it), so player.js loadSheet draws its pages and binds the pens to them. */
(function () {
  'use strict';
  const Q = new URLSearchParams(location.search);
  const id = (Q.get('id') || '').replace(/[^\w-]/g, ''), from = (Q.get('from') || '').replace(/[^\w-]/g, '');
  const title = (Q.get('t') || 'Practice sheet').replace(/^.*? · \d+\s+/, ''), grade = (Q.get('g') || '').replace(/[^\w]/g, '');
  const PLAYER = new URL('../player/', location.href).href;
  const HERE = new URL('./', location.href).href;
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const driveUrl = id ? `https://drive.google.com/file/d/${id}/view` : '';
  const backUrl = from ? new URL('../' + from + '/index.html', location.href).href : new URL('../../index.html', location.href).href;

  // The site's Google key (Tim, 23 Dec). It is a browser key, so it is meant to be seen: in Google Cloud it is limited to
  // this site's addresses and to the Google Drive API. It reads only files shared "Anyone with the link: Viewer".
  // Empty: the start screen (download the sheet, pick the file) is used.
  const DRIVE_KEY = 'AIzaSyDHtTGuCDUST7AB7sCmKNhdk9S9xG3NqCM';
  // each: async id => ArrayBuffer, or null when it cannot give the sheet
  const SOURCES = [
    async i => {
      if (!DRIVE_KEY || !i) return null;
      const r = await fetch(`https://www.googleapis.com/drive/v3/files/${i}?alt=media&supportsAllDrives=true&key=${DRIVE_KEY}`);
      return r.ok ? r.arrayBuffer() : null;
    }
  ];
  const isPdf = b => { const u = new Uint8Array(b, 0, Math.min(1024, b.byteLength)); return String.fromCharCode.apply(null, u).includes('%PDF-'); };

  /* ---------- before the sheet opens ---------- */
  function start(msg) {
    const m = document.getElementById('mwStart');
    m.innerHTML = `<h1>${esc(title)}</h1><p>Open this sheet here to use the pens, the Magic pen and the tools on it.</p>` +
      (msg ? `<p class="bad" role="alert">${esc(msg)}</p>` : '') +
      `<ol>${driveUrl ? `<li><span class="n">1</span><a class="b" href="${driveUrl}" target="_blank" rel="noopener noreferrer">Open it in Drive and download it</a></li>` : ''}` +
      `<li><span class="n">${driveUrl ? 2 : 1}</span><button type="button" class="b main" id="mwPick">Choose the downloaded sheet</button></li></ol>` +
      `<a class="b" href="${esc(backUrl)}">${from ? 'Back to the lesson' : 'Back to the website'}</a><input type="file" id="mwFile" accept="application/pdf,.pdf" hidden>`;
    const f = document.getElementById('mwFile');
    document.getElementById('mwPick').onclick = () => f.click();
    f.onchange = () => take(f.files[0]);
    m.ondragover = e => { e.preventDefault(); m.classList.add('drop'); };
    m.ondragleave = () => m.classList.remove('drop');
    m.ondrop = e => { e.preventDefault(); m.classList.remove('drop'); take(e.dataTransfer.files[0]); };
  }
  async function take(file) {
    if (!file) return;
    const b = await file.arrayBuffer();
    if (!isPdf(b)) { start('That file is not a PDF. Choose the sheet you downloaded from Drive.'); return; }
    show(b);
  }

  /* ---------- a quick start ----------
     The player has about 170 small files, and they load one another in a line. While the sheet comes from Drive they are all
     asked for at once (files.js), and page 1 shows as soon as it is here: a picture over the page until the player is ready. */
  function ready() {
    const root = new URL('../../', location.href).href, W = PLAYER + 'vendor/pdf.worker.min.js';
    // what draws page 1 comes first, then all the rest together
    const heads = ['player.css', 'tools.css', 'tools3d.css', 'toolscol.css', 'nav.css'].map(f => fetch(PLAYER + f).then(r => r.text()).catch(() => ''));   // the page's own styles: with them here, the new page shows at once
    let came; const here = new Promise(ok => { came = ok; });   // all of them are here: writing the new page before that would stop them half way
    const all = () => { ['tools', 'steps', 'keys'].forEach(f => fetch(root + 'home/mw4k_' + f + '.json').catch(() => { }));   // the numbers' own data, for the browser's store
      came(Promise.all((window.AwsajSheetFiles || []).map(f => new Promise(ok => { const l = document.createElement('link'); l.rel = 'preload'; l.as = /\.css$/.test(f) ? 'style' : 'script'; l.href = root + f; l.onload = l.onerror = ok; document.head.append(l); })))); };
    const lib = new Promise((ok, no) => { const s = document.createElement('script'); s.src = PLAYER + 'vendor/pdf.min.js'; s.onload = () => ok(window.pdfjsLib); s.onerror = no; document.head.append(s); });
    const both = Promise.all([lib, fetch(W).then(r => { if (!r.ok) throw Error('no worker'); return r.blob(); })]).then(([J, b]) => { J.GlobalWorkerOptions.workerSrc = URL.createObjectURL(b); return J; }); both.then(all, all); return { lib: both, css: Promise.all([here, ...heads]) };
  }
  const COVER = img => `<div id="mwCover" style="position:fixed;inset:0;z-index:99999;background:#E9E6DE;font:700 17px 'Segoe UI',sans-serif;color:#1A1614"><div style="position:absolute;left:0;right:0;top:0;height:52px;background:#fff;display:flex;align-items:center;gap:14px;padding:0 16px"><a href="${esc(backUrl)}" style="color:#1A1614;border:2px solid #1A1614;border-radius:9px;padding:7px 13px;text-decoration:none">‹ ${from ? 'Back to the lesson' : 'Back to the website'}</a><span style="flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(title)}</span><span role="status" style="color:#0D47A1">Getting the pens and tools ready…</span></div><div style="position:absolute;left:12px;right:12px;top:64px;bottom:12px;text-align:center">${img}</div></div>`;
  const CIMG = 'max-width:100%;max-height:100%;background:#fff;box-shadow:0 2px 12px #0003';
  async function cover(buf, lib) {
    const J = await lib;
    const pdf = await J.getDocument({ data: buf.slice(0) }).promise, page = await pdf.getPage(1), v = page.getViewport({ scale: 1 }), vp = page.getViewport({ scale: 1240 / v.width });
    const c = document.createElement('canvas'); c.width = Math.round(vp.width); c.height = Math.round(vp.height);
    await page.render({ canvasContext: c.getContext('2d'), viewport: vp }).promise;
    document.body.insertAdjacentHTML('beforeend', COVER('')); c.style.cssText = CIMG; document.querySelector('#mwCover > div:last-child').append(c);   // on the screen now; the picture below is for the next page
    const url = await new Promise(ok => c.toBlob(b => ok(b ? URL.createObjectURL(b) : ''), 'image/jpeg', 0.9)); pdf.destroy();
    return url ? `<img src="${url}" alt="Page 1" style="${CIMG}">` : '';
  }

  /* ---------- &print=1 (Print in the Show or Print pop-up, home/grouppop.js): the sheet and the print window, nothing else ---------- */
  function printIt(buf) {
    const url = URL.createObjectURL(new Blob([buf], { type: 'application/pdf' }));
    if (/iPad|iPhone/.test(navigator.userAgent) || (/Mac/.test(navigator.platform) && navigator.maxTouchPoints > 1)) return location.replace(url);   // there a PDF in a frame can't print
    document.body.innerHTML = '<iframe id="mwPrint" title="The sheet to print" style="position:fixed;inset:0;width:100%;height:100%;border:0"></iframe>';
    const f = document.getElementById('mwPrint'); f.onload = () => setTimeout(() => { try { f.contentWindow.focus(); f.contentWindow.print(); } catch (e) { } }, 500); f.src = url;
  }

  /* ---------- the sheet in the player ---------- */
  function show(buf, img) {
    if (Q.has('print')) return printIt(buf);
    const L = {
      id: 'sheet_' + (id || title.replace(/\W+/g, '_')), mwSheet: 1, grade, gradeName: grade ? grade.replace(/^G(\d)$/, 'Grade $1') : '', title,
      tools: [], notes: [''], guide: {}, guideSlides: [], partsNav: [], sheet: URL.createObjectURL(new Blob([buf], { type: 'application/pdf' }))
    };
    const P = f => esc(PLAYER + f);
    const page = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
      `<title>${esc(title)}</title>` + ['player.css', 'tools.css', 'tools3d.css', 'toolscol.css', 'nav.css'].map(f => `<link rel="stylesheet" href="${P(f)}">`).join('') +
      `<link rel="stylesheet" href="${esc(HERE + 'sheet.css')}"></head><body class="mwsheet">${img ? COVER(img) : ''}` +
      `<div id="wrap"><div id="stage"><section data-sec="Title"><div class="titlebox" style="background:#1F4E8C">${esc(title)}</div></section>` +
      '<div id="paper"></div><div id="manip"></div><canvas id="ink" width="1600" height="900"></canvas></div></div>' +
      `<script>window.LESSON = ${JSON.stringify(L).replace(/</g, '\\u003c')};<\/script>` +
      ['vendor/pdf.min.js', 'tools.js', 'tools3d.js', 'toolscol.js', 'player.js', 'nav.js'].map(f => `<script src="${P(f)}"><\/script>`).join('') +
      `<script src="${esc(HERE + 'sheet.js')}" data-after="1"><\/script></body></html>`;
    history.replaceState(null, '', location.pathname + location.search + '#sheet');   // the player opens on its sheet view
    document.open(); document.write(page); document.close();
  }

  /* ---------- the bar over the open sheet ---------- */
  function after() {
    const P = window.AwsajPlayer; if (!P) return;
    const bar = document.createElement('div'); bar.id = 'mwBar';
    bar.innerHTML = `<a class="b back" href="${esc(backUrl)}">‹ ${from ? 'Back to the lesson' : 'Back to the website'}</a><span class="lab">MW4K<br>SHEET</span><span class="t">${esc(title)}</span>` +
      '<span class="pg" role="group" aria-label="Pages"></span><span class="sp"></span>';
    const list = document.createElement('div'); list.id = 'mwList'; list.hidden = true;
    document.body.append(bar, list);
    const pg = bar.querySelector('.pg'), pages = () => P.sheetPages().filter(Boolean);
    const A = () => window.AwsajAplus || {};
    const at = () => (A().sheetAt ? A().sheetAt() : 0);
    let opened = false;
    let n = 0, on = -1;
    const place = () => {
      const h = document.getElementById('aphdr'), pb = document.getElementById('partbar');
      const top = h ? h.getBoundingClientRect().top : 0;
      const stage = document.getElementById('sheet').getBoundingClientRect().top;
      const H = 48; bar.style.height = H + 'px'; bar.style.top = Math.max(top, stage - H) + 'px'; list.style.top = Math.max(top, stage - H) + H + 6 + 'px';
      const ps = pages();
      if (ps.length !== n) { n = ps.length; on = -1; pg.innerHTML = ps.map((p, i) => `<button type="button" class="b" data-p="${i}">${n > 6 ? i + 1 : 'Page ' + (i + 1)}</button>`).join(''); }
      // the Tools tab first: this sheet has no Guide of its own
      if (!opened && n && A().activate) { opened = true; A().activate('tools'); }
      const a = at();
      const N = window.AwsajSheetNav;
      // the foot of the player names the problem and the page, not a slide (the player writes its own words there again as it runs)
      document.querySelectorAll('#lyBot .sb-pos, #apPos').forEach(e => { const w = `<span>${N && N.name() ? esc(N.name()) : 'MW4K sheet'}</span><small>Page ${a + 1} of ${n || 1}</small>`; if (e.innerHTML !== w) e.innerHTML = w; });
      // with numbered problems on the sheet the big Back and Next go from problem to problem (steps.js)
      if (N) document.querySelectorAll('#lyBot [data-sb=next] .sb-w').forEach(e => { if (e.textContent !== N.next()) e.textContent = N.next(); });
      if (a !== on) { on = a; pg.querySelectorAll('.b').forEach((b, i) => { b.classList.toggle('on', i === a); if (i === a) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current'); }); }
    };
    setInterval(place, 250); place();
    // the picture of page 1 goes when the real page is drawn and the side tabs are there (or after 20 s, whatever happens)
    const cv = document.getElementById('mwCover'); if (cv) { const t0 = Date.now(), w = setInterval(() => { const c = document.querySelector('.spage canvas'); if (n && c && c.offsetWidth > 100 && document.querySelector('.ap-tab') || Date.now() - t0 > 20000) { clearInterval(w); setTimeout(() => cv.remove(), 150); } }, 60); }
    pg.onclick = e => { const b = e.target.closest('[data-p]'); if (b) { go(+b.dataset.p); if (window.AwsajSheetNav) window.AwsajSheetNav.page(+b.dataset.p); } };
    function go(i) { if (A().sheetPage) A().sheetPage(Math.max(0, Math.min(n - 1, i))); }
    let tapped = 0;
    const turn = d => { if (window.AwsajSheetNav) { window.AwsajSheetNav.step(d); place(); } else go(at() + d); };
    // Back, Next and the left and right keys go from problem to problem (from page to page on a sheet with no numbered problems); Page Up and Page Down turn the pages; Print asks: clean or with the writing
    document.addEventListener('click', e => {
      const t = e.target.closest && e.target.closest('#lyBot [data-sb=next], #sbar [data-sb=next], #apNext, #lyBot [data-sb=back], #sbar [data-sb=back], #apPrev, #apHdrPrint'); if (!t) return;
      e.preventDefault(); e.stopImmediatePropagation();
      // the bar presses apNext as the finger lifts (simplebar.js quickTap); the click that follows is the same tap
      if (!e.isTrusted) tapped = Date.now(); else if (t.dataset.sb && Date.now() - tapped < 600) return;
      if (t.id === 'apHdrPrint') printMenu(t); else turn(t.id === 'apNext' || t.dataset.sb === 'next' ? 1 : -1);
    }, true);
    window.addEventListener('keydown', e => {
      const t = e.target; if (e.ctrlKey || e.metaKey || e.altKey || (t && (/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) || t.isContentEditable || (t.closest && t.closest('#apdeck, .appane'))))) return;
      const d = { ArrowRight: 1, PageDown: 1, ArrowLeft: -1, PageUp: -1 }[e.key]; if (!d) return;
      e.preventDefault(); e.stopImmediatePropagation(); if (/^Arrow/.test(e.key)) turn(d); else go(at() + d);
    }, true);
    // steps for each problem (steps.js, home/mw4k_steps.json: a sample of sheets; the numbers of every page for every other sheet: types.js, home/mw4k_p1); a problem's tools then open with its numbers
    let best = [], stepsOn = false;
    const add = f => { const s = document.createElement('script'); s.src = HERE + f; s.async = false; document.head.append(s); return s; }; add('types.js'); add('ownsteps.js'); add('../player/tk/always.js');   // always.js: Column method and Area model on every problem they fit
    const st = add('steps.js');
    st.onload = async () => { while (!(A().activate && pages().length && document.getElementById('guide'))) await new Promise(r => setTimeout(r, 100));
      stepsOn = opened = true; stepsOn = await window.AwsajSheetSteps(id, new URL('../../home/mw4k_steps.json', HERE), { page: at, best: () => best });
      if (!stepsOn) { A().activate('tools'); if (best.length && A().setSheetBest) A().setSheetBest(best); } };
    // the sheet's best tools, first in the Tools tab (home/mw4k_tools.json, made by lessons/_kit/build_mw4k_tools.js)
    fetch(new URL('../../home/mw4k_tools.json', HERE)).then(r => r.ok ? r.json() : null).catch(() => null).then(d => {
      const list = d && (d.s[id] || []).map(i => d.t[i]); if (!list || !list.length) return;
      best = list; let k = 0; const set = () => { if (stepsOn) return; if (A().setSheetBest) A().setSheetBest(list); else if (++k < 100) setTimeout(set, 100); }; set();
    });
    // the answer key opens in its own tab, so the class does not see it here
    fetch(new URL('../../home/mw4k_keys.json', HERE)).then(r => r.ok ? r.json() : {}).catch(() => ({})).then(k => { if (k[id]) bar.insertAdjacentHTML('beforeend', `<a class="b" style="order:2" href="https://drive.google.com/file/d/${esc(k[id])}/view" target="_blank" rel="noopener noreferrer">Answer key</a>`); });
    /* Print (Tim, 23 Dec): the clean sheet for students, or the sheet with the writing on it. Each page is drawn again from
       the PDF at print size, so nothing of the player is on the paper. */
    const menu = document.createElement('div'); menu.id = 'mwPrintMenu'; menu.hidden = true; menu.setAttribute('role', 'dialog'); menu.setAttribute('aria-label', 'Print this sheet');
    menu.innerHTML = '<h2>Print this sheet</h2><button type="button" data-ink="0"><b>Clean sheet</b><span>All pages, no writing. For students.</span></button><button type="button" data-ink="1"><b>With my writing</b><span>All pages, with the pen and Magic pen marks.</span></button><p role="status"></p>';
    document.body.append(menu);
    const say = t => { menu.querySelector('p').textContent = t; };
    function printMenu(btn) { const r = btn.getBoundingClientRect(); menu.style.top = r.bottom + 8 + 'px'; menu.style.right = Math.max(8, innerWidth - r.right) + 'px'; say(''); menu.hidden = !menu.hidden; }
    document.addEventListener('pointerdown', e => { if (!menu.hidden && !menu.contains(e.target) && !e.target.closest('#apHdrPrint')) menu.hidden = true; }, true);
    document.addEventListener('keydown', e => { if (e.key === 'Escape') menu.hidden = true; });
    let busy = false;
    menu.onclick = async e => {
      const b = e.target.closest('[data-ink]'); if (!b || busy) return;
      busy = true; say('Getting the pages ready…');
      try { await printSheet(b.dataset.ink === '1'); menu.hidden = true; } catch (x) { say('The sheet could not be printed. Try again.'); }
      busy = false;
    };
    async function printSheet(ink) {
      const old = document.getElementById('mwPrint'); if (old) old.remove();
      const out = document.createElement('div'); out.id = 'mwPrint';
      const pdf = await window.pdfjsLib.getDocument(window.LESSON.sheet).promise, ps = pages();
      for (let i = 1; i <= pdf.numPages; i++) {
        const page = await pdf.getPage(i), vp = page.getViewport({ scale: 1700 / page.getViewport({ scale: 1 }).width });
        const c = document.createElement('canvas'); c.width = Math.round(vp.width); c.height = Math.round(vp.height);
        const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height);
        await page.render({ canvasContext: x, viewport: vp }).promise;
        if (ink && ps[i - 1]) x.drawImage(ps[i - 1].cv, 0, 0, c.width, c.height);
        const im = new Image(); im.alt = 'Page ' + i; im.src = c.toDataURL('image/png'); await im.decode();
        const d = document.createElement('div'); d.append(im); out.append(d);
      }
      pdf.destroy(); document.body.append(out);
      window.print();
    }
    if (from) fetch(PLAYER + 'res/' + from + '.json').then(r => r.ok ? r.json() : null).catch(() => null).then(d => {
      const ws = (d && d.ws) || {}, all = [['c', 'THIS SKILL'], ['r', 'RELATED SKILLS'], ['p', 'SKILLS BEFORE THIS ONE']].filter(([k]) => (ws[k] || []).length), c = all.reduce((a, [k]) => a + ws[k].length, 0);
      if (c < 2) return;
      const b = document.createElement('button'); b.type = 'button'; b.className = 'b all'; b.textContent = `All ${c} sheets ▾`; b.setAttribute('aria-expanded', 'false'); bar.append(b);
      list.innerHTML = all.map(([k, t]) => `<small>${t}</small>` + ws[k].map(s => { const i = (/\/d\/([^/]+)/.exec(s.u) || [])[1] || '';
        return `<a class="${i === id ? 'on' : ''}" href="${esc(link(i, s.n, s.g, from))}">${esc(s.n)}</a>`; }).join('')).join('');
      const set = o => { list.hidden = !o; b.setAttribute('aria-expanded', String(o)); };
      b.onclick = () => set(list.hidden);
      document.addEventListener('pointerdown', e => { if (!list.hidden && !list.contains(e.target) && e.target !== b) set(false); }, true);
      document.addEventListener('keydown', e => { if (e.key === 'Escape') set(false); });
    });
  }
  const link = (i, t, g, f) => HERE + '?' + new URLSearchParams({ id: i, t: t || '', g: g || '', from: f || '' });

  if (document.currentScript && document.currentScript.dataset.after) { after(); return; }
  document.title = title;
  (async () => {
    if (DRIVE_KEY && id) document.getElementById('mwStart').innerHTML = `<h1>${esc(title)}</h1><p>Opening the sheet…</p>`;
    const go = DRIVE_KEY && id ? ready() : null; if (go) go.lib.catch(() => { });
    const most = (p, ms) => Promise.race([p.catch(() => ''), new Promise(ok => setTimeout(ok, ms, ''))]);
    for (const s of SOURCES) { try { const b = await s(id); if (b && isPdf(b)) {
      if (Q.has('print')) return printIt(b);
      const img = await most(cover(b, go.lib), 6000); if (img) await most(go.css, 8000);
      return show(b, img);
    } } catch (e) { } }
    start(DRIVE_KEY && id ? 'The sheet did not open from Drive. You can still open it this way:' : '');
  })();
})();
