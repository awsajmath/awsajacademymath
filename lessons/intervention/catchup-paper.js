/* The Catch-up path's student paper and its answer key (catchup-paper.html). Each problem is a window on the lesson's own sheet
   (sheet.html, or extra.html for Extra Practice): the sheet is laid out as it prints, the window shows one problem's box,
   with its new number in the blue circle. The 3 or 4 problems first, then the 2 question check on its own page, so the check
   can be given alone. window.__done = true when the paper is ready (checks). */
(function () {
  'use strict';
  const q = new URLSearchParams(location.search), SLUG = (q.get('l') || '').replace(/[^a-z0-9-]/gi, ''), KEY = q.has('key');
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const $ = s => document.querySelector(s), MM = 96 / 25.4, W = 190 * MM, GAP = 3 * MM, AK = KEY ? 9.5 * MM : 0;
  const fail = t => { $('#msg').textContent = t; window.__done = true; window.__fail = t; };
  const src = c => '../' + SLUG + '/' + (c[0] === 'X' ? 'extra' : 'sheet') + '.html';

  // the sheet in a frame, only this problem's page, at the top left corner: the same place on the screen and on paper
  function frame(item, host) {
    return new Promise(res => {
      const f = document.createElement('iframe'); f.title = 'Problem ' + item.n; f.scrolling = 'no'; f.tabIndex = -1; f.style.width = '210mm'; f.style.height = '340mm'; host.appendChild(f);
      f.onload = async () => { const d = f.contentDocument, c = d && d.querySelector('[data-q="' + item.key + '"]'); if (!c) return res(null);
        const pg = c.closest('.page') || d.body, st = d.createElement('style');
        st.textContent = 'html,body{margin:0!important;padding:0!important;background:#fff!important;overflow:hidden!important}.page{display:none!important}.page.cu1{display:block!important;position:absolute!important;left:0!important;top:0!important;margin:0!important;box-shadow:none!important}' +
          '.page::after{content:none!important}.cu1{visibility:hidden}.cu1 .cu2{visibility:visible;border-color:transparent!important}.cu2 .stars{display:none!important}' +
          '.cu2 .num{width:9mm!important;height:9mm!important;line-height:9mm!important;font-size:14pt!important;background:#1F4E8C!important;color:#fff!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}';
        d.head.appendChild(st); pg.classList.add('cu1'); c.classList.add('cu2');
        const ns = c.querySelectorAll('.num'); if (ns.length === 1) ns[0].textContent = item.n;
        try { await d.fonts.ready; } catch (e) { } await new Promise(r => setTimeout(r, 30));
        numberFirst(d, c); roomFor(d, c);
        const r = c.getBoundingClientRect(); let ans = ''; try { ans = (JSON.parse((d.getElementById('aw-key') || {}).textContent || '{}').q || {})[item.key] || ''; } catch (e) { }
        const ink = inkEnd(d, c), h = Math.max(r.height, ink + 1 * MM);                                     // a full box can run a little past its own edge
        res(Object.assign(item, { f, x: r.left, y: r.top, w: r.width, h, end: Math.min(h, ink + 6 * MM), ans: typeof ans === 'string' ? ans : [].concat(ans).join(', ') })); };
      f.onerror = () => res(null); f.src = src(item.code);
    });
  }
  // a column work box keeps its number in a corner made for the sheet's small circle: the words move over for this paper's big one
  function numberFirst(d, c) {
    const n = c.querySelector('.cband > .num'), b = n && n.parentElement; if (!n || d.defaultView.getComputedStyle(n).position !== 'absolute') return;
    b.style.setProperty('box-sizing', 'border-box', 'important'); b.style.setProperty('min-height', '10.4mm', 'important'); b.style.setProperty('padding-left', '12.5mm', 'important');
    n.style.setProperty('left', '1.5mm', 'important'); n.style.setProperty('top', '.7mm', 'important');
  }
  // a drawing taller than its place on the sheet runs into the words above and below it: this paper has room, so the box grows
  function roomFor(d, c) {
    for (let i = 0; i < 4; i++) { let more = 0;
      c.querySelectorAll('.vis').forEach(v => [...v.children].forEach(g => { if (g.tagName.toLowerCase() === 'svg') more = Math.max(more, g.getBoundingClientRect().height + 2 * MM - v.getBoundingClientRect().height); }));
      if (more < 1) return;
      const h = c.getBoundingClientRect().height + more; c.style.cssText += `;align-self:flex-start!important;flex-shrink:0!important;height:${h}px!important;max-height:none!important`; }
  }
  // where a box's drawing and words end: the sheet stretches its boxes to fill a page, so there can be empty room below
  function inkEnd(d, c) {
    const top = c.getBoundingClientRect().top, w = d.defaultView; let y = 0;
    c.querySelectorAll('*').forEach(e => { if (e.closest('svg') && e.tagName.toLowerCase() !== 'svg') return; const s = w.getComputedStyle(e), r = e.getBoundingClientRect(); if (!r.height) return;
      const seen = /^(svg|img|canvas)$/i.test(e.tagName) || parseFloat(s.borderBottomWidth) > 0 || !/^rgba\(0, 0, 0, 0\)$|transparent/.test(s.backgroundColor) || s.backgroundImage !== 'none' || [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
      if (seen) y = Math.max(y, r.bottom - top); });
    return y;
  }
  // rows: two half boxes side by side, a full box alone; the order stays
  function rows(L) { const R = []; L.forEach(x => { const last = R[R.length - 1]; if (x.w < W * .6 && last && last.length === 1 && last[0].w < W * .6) last.push(x); else R.push([x]); }); return R; }
  const hOf = r => Math.max(...r.map(x => x.h));
  // as many pages as the problems need: one page at 72% of the sheet's size or bigger, else two pages
  function pages(R, room) {
    const kOf = L => Math.min(1.12, (room - L.length * (GAP + AK)) / L.reduce((a, r) => a + hOf(r), 0));
    if (R.length < 2 || kOf(R) >= .72) return [{ R, k: Math.min(1, kOf(R)) }];
    const it = R.flat(), full = it.map(x => x.h); it.forEach(x => { x.h = x.end; });                  // without the empty room: one page?
    if (kOf(R) >= .72) return [{ R, k: Math.min(1, kOf(R)) }];
    it.forEach((x, i) => { x.h = full[i]; });
    let best = null; for (let i = 1; i < R.length; i++) { const k = Math.min(kOf(R.slice(0, i)), kOf(R.slice(i))); if (!best || k > best.k + .001) best = { i, k }; }
    return [R.slice(0, best.i), R.slice(best.i)].map(x => ({ R: x, k: Math.min(1, kOf(x)) }));
  }
  function place(pg, L) {
    const box = pg.querySelector('.its'); let y = 0;
    L.R.forEach(r => { const h = hOf(r) * L.k, tot = r.length > 1 ? W : r[0].w * L.k; let x = r.length > 1 ? 0 : (W - tot) / 2;
      r.forEach(it => { const k = Math.min(L.k, r.length > 1 ? (W - GAP) / 2 / it.w : 1), wd = r.length > 1 ? (W - GAP) / 2 : it.w * L.k;
        const e = it.host; e.style.cssText = `left:${x}px;top:${y}px;width:${wd}px;height:${h}px;visibility:visible`; e.dataset.n = it.n;
        it.f.style.transform = `translate(${(wd - it.w * k) / 2 - it.x * k}px,${-it.y * k}px) scale(${k})`;
        if (KEY) { const a = document.createElement('div'); a.className = 'ak'; a.style.cssText = `left:${x}px;top:${y + h + 1 * MM}px;width:${wd}px`; a.textContent = it.ans || 'See the lesson slide.'; if (it.ans.length > 60) a.style.fontSize = '8.5pt'; else if (it.ans.length > 34) a.style.fontSize = '10pt'; box.appendChild(a); }
        x += wd + GAP; });
      y += h + GAP + AK; });
    box.style.height = y + 'px';
  }
  (async function () {
    const C = await fetch('catchup.json').then(r => (r.ok ? r.json() : null)).catch(() => null), l = C && C.lessons[SLUG];
    if (!l) return fail('This lesson is not on the Catch-up path.');
    document.title = 'Catch-up: ' + l.t + (KEY ? ' (answer key)' : '');
    const me = 'catchup-paper.html?l=' + SLUG;
    $('#bar').innerHTML = `<b>Catch-up: ${esc(l.t)}</b><button type="button">Print or save as PDF</button><a class="${KEY ? '' : 'on'}" href="${me}">Student paper</a><a class="${KEY ? 'on' : ''}" href="${me}&key">Answer key</a>`;
    $('#bar button').onclick = () => window.print();
    const out = $('#out');
    const page = (sec, cls, note) => { const p = document.createElement('div'); p.className = 'pg' + (KEY ? ' key' : ''); p.innerHTML = `<div class="hd">${KEY ? 'TEACHER ANSWER KEY' : '<span>Name:</span><span>Date:</span>'}</div><h1>${esc(l.t)}</h1><h2 class="${cls}">${sec}</h2>${note || ''}<div class="its"></div><div class="ft"><span>Catch-up path</span><span></span></div>`; out.appendChild(p); return p; };
    const get = L => L.map((x, i) => { const host = document.createElement('div'); host.className = 'it'; return { code: x[0], key: x[1], n: i + 1, host }; });
    const P4 = get(l.p), C2 = get(l.two ? [['E1', 'exit-0'], ['E1', 'exit-1']] : l.c);   // two: one exit slide with 2 questions
    // a page first (a frame that is moved in the document loads again), then its windows
    const first = page(l.p.length + ' problems', '', ''), chk = page('2 question check', 'c', '');
    const missing = [];
    const fill = async (pg, L) => { const box = pg.querySelector('.its'); L.forEach(it => box.appendChild(it.host)); const got = await Promise.all(L.map(it => frame(it, it.host))); L.forEach((it, i) => { if (!got[i]) { it.host.remove(); missing.push(it); } }); return got.filter(Boolean); };
    const [A, B] = await Promise.all([fill(first, P4), fill(chk, C2)]);
    // PK4 sheets have no We Do: that problem is done on the board
    const mis = P4.filter(x => missing.includes(x));
    if (mis.length) { const w = document.createElement('div'); w.innerHTML = mis.map(x => `<div class="wb"><i>${x.n}</i><span>Do problem ${x.n} together on the board.</span></div>`).join(''); first.insertBefore(w, first.querySelector('.its')); }
    if (C2.some(x => missing.includes(x)) || !A.length) return fail('A problem of this paper was not found. Please use the lesson sheet.');
    const room = pg => pg.getBoundingClientRect().height - (pg.querySelector('.its').getBoundingClientRect().top - pg.getBoundingClientRect().top) - 10 * MM;
    const LP = pages(rows(A), room(first));
    if (LP.length > 1) {                                       // the second page of problems: its windows load again there
      const two = page(l.p.length + ' problems, page 2', '', ''); out.insertBefore(two, chk); const mv = LP[1].R.flat(), sizes = LP[1].k;
      mv.forEach(it => { it.f.remove(); it.host.remove(); }); await fill(two, mv); LP[1].k = sizes; place(two, LP[1]);
    }
    place(first, LP[0]);
    const LC = pages(rows(B), room(chk)); if (LC.length > 1) { const L = rows(B); LC.length = 1; LC[0] = { R: L, k: (room(chk) - L.length * (GAP + AK)) / L.reduce((a, r) => a + hOf(r), 0) }; }
    place(chk, LC[0]);
    const pp = out.querySelectorAll('.pg'); pp.forEach((p, i) => { p.querySelector('.ft span + span').textContent = 'Page ' + (i + 1) + ' of ' + pp.length; });
    $('#msg').remove(); window.__info = { pages: pp.length, k: LP.map(x => +x.k.toFixed(2)), kc: +LC[0].k.toFixed(2), noAns: KEY ? A.concat(B).filter(x => !x.ans).map(x => x.key) : [], board: mis.length }; window.__done = true;
  })().catch(e => fail('The paper could not be made: ' + e.message));
})();
