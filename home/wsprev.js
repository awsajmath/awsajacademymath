/* The MathWorksheets4Kids (WR4K / MW4K) sheets of a paperclip, with their page previews: one shared piece used by the grade
   level Weekly Pacing paperclip (index.html, WsSection) and the Intervention pathway paperclip (lessons/intervention/pathway.js),
   so both look and work the same (Tim, 5 Dec: "the preview of the WR4K pages should be maintained as they functioned in the
   paperclips on the pacing page").
   Each sheet: a page thumbnail (the Google Drive thumbnail of the PDF, "PDF" when it cannot load), its title, the note on how
   it fits, its grade, the ACTIVITY / LOOSE FIT tags and its answer KEY. Hover a sheet: a big preview of its first page beside
   it ("Preview not available. Sign in to the school Google account to see it." when Drive will not show it). Click: the PDF
   opens in Google Drive in a new tab. Three lists (practice this skill, prerequisite skills, related skills), each showing
   the first few with "show all N".
   The look is in home/lessonlist.css (.ws-*). Styles taken from the Weekly Pacing's own inline styles.
   A sheet is {i: Drive file id, t: title, g: grade, k: answer key Drive id, n: note, c: code ("a" activity, "w" loose fit)}.
   AwsajWs.sheet(e, S) makes one from the site's worksheet data (window.WORKSHEETS: S = its .s, e = an index or [index,
   code, note]) or from an older Intervention clips.json entry ([title, link, key link, grade]). */
(function () {
  'use strict';
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const fileUrl = id => `https://drive.google.com/file/d/${id}/view`;
  const thumbUrl = (id, w) => `https://drive.google.com/thumbnail?id=${id}&sz=w${w}`;
  const NOTE = 'Preview not available. Sign in to the school Google account to see it.';
  const LISTS = [['c', 'PRACTICE THIS SKILL', '#2E7D32', 4], ['p', 'PREREQUISITE SKILLS', '#6A1B9A', 3], ['r', 'RELATED SKILLS', '#B26A00', 3]];
  const idOf = u => (/\/d\/([^/?#]+)/.exec(String(u || '')) || [])[1] || '';

  function sheet(e, S) {
    if (e && !Array.isArray(e) && typeof e === 'object') return e;
    if (Array.isArray(e) && typeof e[0] === 'string') return { i: idOf(e[1]), t: e[0], g: e[3] || '', k: idOf(e[2]), n: '', c: '' };
    const idx = typeof e === 'number' ? e : e[0], s = (S || [])[idx];
    if (!s) return null;
    const out = { i: s[0], t: s[1], g: s[2] || '', k: s[3] || '', n: '', c: '' };
    if (typeof e !== 'number') { out.c = e[1] || ''; out.n = e[2] || ''; }
    return out;
  }

  // grid: the big picture tile of the More resources panel (Tim 16 Dec), with its name under it (Tim 23 Dec)
  function card(x, grid) {
    const tag = (t, bg) => `<span class="ws-tag" style="background:${bg}">${t}</span>`;
    const tags = `${String(x.c).includes('a') ? tag('ACTIVITY', '#8A7F6D') : ''}${String(x.c).includes('w') ? tag('LOOSE FIT', '#B07A1A') : ''}`;
    const key = x.k ? `<a class="ws-key" href="${esc(fileUrl(x.k))}" target="_blank" rel="noopener noreferrer" title="Answer key" aria-label="Answer key: ${esc(x.t)}">KEY</a>` : '';
    if (grid) return `<div class="ws-card ws-tile" data-ws-sheet="${esc(x.i)}" data-ws-name="${esc(x.t)}"${x.n ? ` data-ws-note="${esc(x.n)}"` : ''}>` +
      `<a class="ws-a" href="${esc(fileUrl(x.i))}" target="_blank" rel="noopener noreferrer" aria-label="${esc(x.t)}">` +
      `<span class="ws-th"><img src="${esc(thumbUrl(x.i, 700))}" alt="" loading="lazy" referrerpolicy="no-referrer" data-ws-thumb></span>` +
      `<span class="ws-tb">${x.g ? `<span class="ws-g" data-ws-g="${esc(x.g)}">${esc(x.g)}</span>` : ''}${tags}</span><span class="ws-tn">${esc(x.t)}</span></a>${key}</div>`;
    return `<div class="ws-card" data-ws-sheet="${esc(x.i)}">` +
      `<a class="ws-a" href="${esc(fileUrl(x.i))}" target="_blank" rel="noopener noreferrer" title="${esc(x.t)}">` +
      `<span class="ws-th"><img src="${esc(thumbUrl(x.i, 120))}" alt="" loading="lazy" referrerpolicy="no-referrer" data-ws-thumb></span>` +
      `<span class="ws-tx">${esc(x.t)}${x.n ? `<span class="ws-nt">${esc(x.n)}</span>` : ''}${x.g ? `<span class="ws-g">${esc(x.g)}</span>` : ''}` +
      `${tags}</span></a>` + key + `</div>`;
  }

  // the three lists of one lesson; e: {c, p, r}, each a list of sheets (any form sheet() reads); o.grid: big picture tiles,
  // 4 across, the first 4 of each list shown (the More resources panel)
  // the hand-picked top-up for lessons with fewer than 3 sheets (Tim 16 Dec: related first, then prerequisite):
  // home/ws_extra.json {slug: {r: [sheet], p: [sheet]}} (lessons/_kit/build_ws_extra.js), added when o.slug is given
  const ME = (document.currentScript && document.currentScript.src) || '';
  let XT = null; fetch(ME.replace(/home\/wsprev\.js.*$/, '') + 'home/ws_extra.json').then(r => (r.ok ? r.json() : {})).catch(() => ({})).then(d => { XT = d; });
  const extra = slug => (XT && slug && XT[slug]) || null;
  function lists(e, S, o) {
    const grid = !!(o && o.grid), xt = extra(o && o.slug);
    if (!e && !xt) return '';
    const L0 = k => (((e || {})[k]) || []).map(x => sheet(x, S)).filter(Boolean);
    const L = k => { const a = L0(k), b = ((xt || {})[k] || []).filter(y => !a.some(x => x.t === y.t)); return a.concat(b); };
    const c = L('c'), p = L('p'), r = L('r');
    let h = !c.length ? `<div class="ws-none">No worksheet practices this exact skill yet${r.length || p.length ? ', try the related or prerequisite sheets.' : '.'}</div>` : '';
    LISTS.forEach(([k, label, tone, start]) => {
      const xs = k === 'c' ? c : k === 'p' ? p : r;
      if (!xs.length) return;
      const n0 = grid ? 4 : start;
      h += `<div class="ws-list${grid ? ' ws-grid' : ''}" data-ws-list="${k}" data-ws-all="0"><div class="ws-lh" style="color:${tone}">${label} (${xs.length})</div>` +
        (grid ? '<div class="ws-gr">' : '') + xs.map((x, i) => (i < n0 ? card(x, grid) : card(x, grid).replace(/class="ws-card( ws-tile)?"/, 'class="ws-card$1 ws-more"'))).join('') + (grid ? '</div>' : '') +
        (xs.length > n0 ? `<button type="button" class="ws-all" data-ws-more="${xs.length}">show all ${xs.length}</button>` : '') + `</div>`;
    });
    return h;
  }

  // ---- the hover preview: placed like the Weekly Pacing's panels (index.html resPanelStyle and resFit), 320 wide
  const zoomK = () => { const d = document.createElement('div'); d.style.cssText = 'position:fixed;left:0;top:0;width:100px;height:0;visibility:hidden;pointer-events:none';
    document.body.appendChild(d); const k = d.getBoundingClientRect().width / 100 || 1; d.remove(); return k; };
  function place(el, anchor) {
    const k = zoomK(), r = anchor.getBoundingClientRect(), GAP = 12, M = 8, VW = window.innerWidth, VH = window.innerHeight, W = 320, minH = 300;
    const Wv = Math.min(W * k, VW - 2 * M);
    let left = r.right + GAP;
    if (left + Wv > VW - M) { const flipped = r.left - Wv - GAP; left = flipped >= M ? flipped : Math.max(M, VW - Wv - M); }
    const H = Math.min(minH * k, VH - 2 * M);
    let top = r.top - 4; if (top + H > VH - M) top = VH - H - M; top = Math.max(M, top);
    Object.assign(el.style, { left: left / k + 'px', top: top / k + 'px', width: Wv / k + 'px', maxHeight: Math.min(VH * 0.8, 640 * k, VH - 2 * M) / k + 'px' });
  }
  function fit(el) {
    if (!el || !el.isConnected) return;
    const k = zoomK(), M = 8, VW = window.innerWidth, VH = window.innerHeight, b = el.getBoundingClientRect();
    let dx = 0, dy = 0;
    if (b.right > VW - M) dx = VW - M - b.right; if (b.left + dx < M) dx = M - b.left;
    if (b.bottom > VH - M) dy = VH - M - b.bottom; if (b.top + dy < M) dy = M - b.top;
    if (dx) el.style.left = parseFloat(el.style.left) + dx / k + 'px';
    if (dy) el.style.top = parseFloat(el.style.top) + dy / k + 'px';
  }
  let big = null, bigRow = null;
  function hide() { if (big) big.remove(); big = null; bigRow = null; }
  function show(row) {
    if (bigRow === row) return; hide();
    const id = row.dataset.wsSheet; bigRow = row;
    big = document.createElement('div'); big.className = 'ws-big'; big.setAttribute('data-ws-preview', id);
    const nm = row.dataset.wsName ? `<div class="ws-bn"><b>${esc(row.dataset.wsName)}</b>${row.dataset.wsNote ? `<small>${esc(row.dataset.wsNote)}</small>` : ''}</div>` : '';
    big.innerHTML = nm + `<img src="${esc(thumbUrl(id, 700))}" alt="" referrerpolicy="no-referrer">`;
    if (nm) big.classList.add('named');
    document.body.appendChild(big); place(big, row); fit(big);
    const img = big.querySelector('img'), me = big;
    img.addEventListener('load', () => fit(me));
    img.addEventListener('error', () => { if (me.isConnected) { img.outerHTML = `<div class="ws-bad">${NOTE}</div>`; fit(me); } });
  }
  let globalOn = false;
  function globalWire() {
    if (globalOn) return; globalOn = true;
    // the preview goes when the pointer leaves its sheet, or the sheet is gone (the paperclip closed)
    document.addEventListener('mouseover', e => { if (bigRow && (!bigRow.isConnected || !bigRow.contains(e.target))) hide(); }, true);
    document.addEventListener('keydown', e => { if (e.key === 'Escape') hide(); }, true);
    document.addEventListener('pointerdown', () => { if (bigRow && !bigRow.isConnected) hide(); }, true);
    window.addEventListener('scroll', () => { if (big && bigRow) { if (!bigRow.isConnected) hide(); else { place(big, bigRow); fit(big); } } }, true);
  }
  // the events of one block of lists (idempotent)
  function wire(el) {
    if (!el || el.__ws) return; el.__ws = true; globalWire();
    el.addEventListener('mouseover', e => { const row = e.target.closest && e.target.closest('.ws-card'); if (row && el.contains(row)) show(row); });
    el.addEventListener('mouseleave', hide);
    el.addEventListener('click', e => {
      const b = e.target.closest && e.target.closest('[data-ws-more]'); if (!b || !el.contains(b)) return;
      e.preventDefault(); e.stopPropagation();
      const l = b.closest('.ws-list'), all = l.dataset.wsAll !== '1'; l.dataset.wsAll = all ? '1' : '0';
      b.textContent = all ? 'show fewer' : 'show all ' + b.dataset.wsMore;
      setTimeout(() => document.querySelectorAll('[data-respanel]').forEach(fit), 90);
    });
    // a thumbnail that will not load: "PDF"
    el.addEventListener('error', e => { const t = e.target; if (t && t.matches && t.matches('img[data-ws-thumb]')) t.parentNode.innerHTML = '<span class="ws-pdf">PDF</span>'; }, true);
  }

  window.AwsajWs = { sheet, card, lists, wire, fileUrl, thumbUrl, NOTE, hide, extra };
})();
