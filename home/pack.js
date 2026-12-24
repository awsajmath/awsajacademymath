/* Elementary Math: "Print today's pack" / "Print this week's pack" (home page Today card).
   window.AwsajPack = { parts, getParts(), setParts(ids), build(lessons, parts, opts), mountPicker(el, onChange) }

   build() makes ONE PDF in the browser (pdf-lib, vendored in home/vendor/, loaded only when building) and opens it
   in a new tab as a Blob URL. Lessons: [{ path, sheet, extra, title }] with paths as in CUSTOM_LESSONS
   ("lessons/<slug>/", resolved against the page). For each lesson, in order: Warm-up, Sheet, Exit ticket, Homework,
   Extra Practice (only the parts asked for).
   Where each part comes from:
     Warm-up        lessons/<slug>/warmup.pdf if it exists, else the sheet's warm-up page(s) (the sheet map in the
                    lesson's index.html says which pages hold only warm-up / check problems)
     Sheet          sheet.pdf without the warm-up page(s); without Exit ticket ticked, the exit ticket is covered
     Exit ticket    with Sheet ticked: left in place on the sheet; without it: cut out of the sheet onto its own
                    page, under the sheet's Name / Date header
     Homework       lessons/<slug>/homework.pdf if it exists (no lesson has one yet)
     Extra Practice extra.pdf (from the lesson entry, or lessons/<slug>/extra.pdf)
   Anything missing is listed in result.message (and shown as a note on the home page). */
(function () {
  'use strict';
  const SCRIPT_SRC = (document.currentScript && document.currentScript.src) || new URL('home/pack.js', document.baseURI).href;
  const VENDOR_URL = new URL('vendor/pdf-lib.min.js', SCRIPT_SRC).href;
  const KEY = 'awsajPack:parts';

  const PARTS = [
    { id: 'warmup', label: 'Warm-up', sub: 'The warm-up paper (or the sheet\'s warm-up page)' },
    { id: 'sheet', label: 'Sheet', sub: 'I Do, We Do, You Do' },
    { id: 'exit', label: 'Exit ticket', sub: 'The last check' },
    { id: 'homework', label: 'Homework', sub: 'Practice to take home (Core; Support too for a Tier 2-3 class)' },
    { id: 'extra', label: 'Extra Practice', sub: 'More problems for early finishers or another day' }
  ];
  const IDS = PARTS.map(p => p.id);
  const DEFAULT = ['warmup', 'sheet', 'exit', 'homework'];   // Homework: where the lesson has a homework paper (coordinator, 4 Dec)
  const labelOf = id => (PARTS.find(p => p.id === id) || {}).label || id;

  function getParts() {
    try { const v = JSON.parse(localStorage.getItem(KEY)); if (Array.isArray(v)) return IDS.filter(id => v.includes(id)); } catch (e) { }
    return DEFAULT.slice();
  }
  function setParts(ids) {
    const v = IDS.filter(id => (ids || []).includes(id));
    try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) { }
    return v;
  }

  /* ---------- loading ---------- */
  let libP = null;
  function loadLib() {
    if (window.PDFLib && window.PDFLib.PDFDocument) return Promise.resolve(window.PDFLib);
    if (libP) return libP;
    libP = new Promise((ok, no) => {
      const s = document.createElement('script'); s.src = VENDOR_URL; s.async = true;
      s.onload = () => window.PDFLib ? ok(window.PDFLib) : no(new Error('the PDF tool did not load'));
      s.onerror = () => { libP = null; no(new Error('the PDF tool could not be loaded')); };
      document.head.appendChild(s);
    });
    return libP;
  }
  const abs = u => new URL(u, document.baseURI).href;
  const dirOf = L => abs(L.path ? (/\/$/.test(L.path) ? L.path : L.path + '/') : (L.sheet || '').replace(/[^/]*$/, ''));
  async function getBytes(url) {          // null when the file is not there (404 on GitHub Pages)
    try { const r = await fetch(url, { cache: 'no-cache' }); if (!r.ok) return null;
      const b = new Uint8Array(await r.arrayBuffer());
      return b.length > 4 && b[0] === 0x25 && b[1] === 0x50 && b[2] === 0x44 && b[3] === 0x46 ? b : null;   // "%PDF"
    } catch (e) { return null; }
  }
  async function getSheetMap(dir) {       // the lesson player's sheet map: [{ q, p, t, b, l, r }] (page index, fractions from the top)
    try { const r = await fetch(dir + 'index.html'); if (!r.ok) return null;
      const L = window.awsajLessonOf && window.awsajLessonOf(await r.text()); return (L && L.sheetMap) || null;
    } catch (e) { return null; }
  }

  /* ---------- papers built in the player (lessons/papers/<slug>/parts.json, PAPER_ITEM_FORMAT.md): homework, warm-up ----------
     The paper player's print view (lessons/paper/?src=<json>&print=sheet.html) is loaded in a hidden frame; each of its
     pages (inline SVG and text, one style block) is drawn to a canvas through an SVG image, with its fonts inlined, and
     added to the pack as an image page of the same size (210 x 279 mm). */
  async function getPartsJson(dir) {          // the lesson's parts.json, or null
    try { const slug = dir.replace(/\/$/, '').split('/').pop(); const r = await fetch(abs('lessons/papers/' + slug + '/parts.json')); return r.ok ? await r.json() : null; } catch (e) { return null; }
  }
  const paperSrc = (pj, key, level) => { const pt = ((pj && pj.parts) || []).find(x => x.key === key); return pt && pt.levels ? pt.levels[level] || '' : ''; };
  const dataUrlCache = {};
  async function dataUrl(url) {
    if (!dataUrlCache[url]) dataUrlCache[url] = fetch(url).then(r => r.ok ? r.blob() : null).then(b => b ? new Promise(ok => { const f = new FileReader(); f.onload = () => ok(f.result); f.readAsDataURL(b); }) : '').catch(() => '');
    return dataUrlCache[url];
  }
  async function paperPages(src) {        // [{ png: Uint8Array, w, h }] in CSS px, or null
    const fr = document.createElement('iframe');
    fr.setAttribute('aria-hidden', 'true'); fr.tabIndex = -1;
    fr.style.cssText = 'position:fixed;left:-10000px;top:0;width:900px;height:1200px;border:0;visibility:hidden';
    fr.src = abs('lessons/paper/?src=' + encodeURIComponent(src) + '&print=sheet.html');
    document.body.appendChild(fr);
    try {
      await new Promise((ok, no) => { fr.onload = ok; setTimeout(() => no(new Error('the paper did not load')), 20000); });
      const d = fr.contentDocument; let last = -1, same = 0;
      for (let i = 0; i < 100 && same < 4; i++) { await new Promise(r => setTimeout(r, 150)); const n = d.querySelectorAll('.page').length; same = n && n === last ? same + 1 : 0; last = n; }
      try { await d.fonts.ready; } catch (e) { }
      const pages = [...d.querySelectorAll('.page')]; if (!pages.length) return null;
      let css = [...d.querySelectorAll('style')].map(x => x.textContent).join('\n');
      const urls = [...new Set((css.match(/url\(([^)]+)\)/g) || []).map(u => u.slice(4, -1).replace(/^['"]|['"]$/g, '')))].filter(u => !/^data:/.test(u));
      for (const u of urls) { const du = await dataUrl(new URL(u, d.baseURI).href); css = css.split(u).join(du); }
      const out = [];
      for (const pg of pages) {
        const r = pg.getBoundingClientRect(), w = Math.round(r.width), h = Math.round(r.height), k = 2.5;
        const cl = pg.cloneNode(true); cl.style.margin = '0'; cl.style.boxShadow = 'none';
        const html = new XMLSerializer().serializeToString(cl);
        const svg = '<svg xmlns="http://www.w3.org/2000/svg" width="' + w + '" height="' + h + '"><foreignObject x="0" y="0" width="100%" height="100%">' +
          '<div xmlns="http://www.w3.org/1999/xhtml" class="pprint" style="width:' + w + 'px;height:' + h + 'px;background:#fff"><style>' + css.replace(/[<&]/g, c => (c === '<' ? '\\3c ' : '&amp;')) + '</style>' + html + '</div></foreignObject></svg>';
        const img = new Image();
        await new Promise((ok, no) => { img.onload = ok; img.onerror = () => no(new Error('a paper page could not be drawn')); img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg); });
        const cv = document.createElement('canvas'); cv.width = w * k; cv.height = h * k;
        const g = cv.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, cv.width, cv.height); g.drawImage(img, 0, 0, cv.width, cv.height);
        const blob = await new Promise(ok => cv.toBlob(ok, 'image/png'));
        out.push({ png: new Uint8Array(await blob.arrayBuffer()), w, h });
      }
      return out;
    } finally { fr.remove(); }
  }

  /* ---------- the sheet's pages by part ---------- */
  const sec = q => String(q).replace(/-.*/, '');
  const isWarm = q => /^(warm|pre)/.test(sec(q));
  function sheetLayout(map, nPages) {
    const by = {}; (map || []).forEach(m => { (by[m.p] = by[m.p] || []).push(m); });
    const warm = [], body = []; let exit = null;
    for (let p = 0; p < nPages; p++) {
      const on = by[p] || [];
      const ex = on.filter(m => sec(m.q) === 'exit');
      if (on.length && on.every(m => isWarm(m.q))) { warm.push(p); continue; }
      if (ex.length && !exit) {
        const minT = Math.min(...ex.map(m => m.t)), maxB = Math.max(...ex.map(m => m.b));
        const above = on.filter(m => sec(m.q) !== 'exit' && m.b <= minT + 0.001);
        const prevB = above.length ? Math.max(...above.map(m => m.b)) : 0;
        const firstT = Math.min(...on.map(m => m.t));
        exit = { page: p, top: Math.max(prevB + 0.004, minT - 0.042), bottom: Math.min(0.962, maxB + 0.035),
          cut: prevB ? prevB + 0.0012 : null, header: Math.max(0.06, firstT - 0.012), only: !above.length && on.every(m => sec(m.q) === 'exit') };
        if (exit.only) continue;          // a page with only the exit ticket is not part of the Sheet
      }
      body.push(p);
    }
    return { warm, body, exit };
  }

  /* ---------- build ---------- */
  function openTab() {
    let w = null;
    try { w = window.open('', '_blank'); } catch (e) { }
    if (w) try { w.document.write('<!doctype html><title>Preparing the pack</title><body style="font:20px Lexend,system-ui,sans-serif;padding:40px;color:#333">Preparing the pack to print…</body>'); } catch (e) { }
    return w;
  }
  function note(msg) {                     // a short note on the page (parts that are not available)
    if (!msg) return;
    let n = document.getElementById('awsajPackNote');
    if (!n) { n = document.createElement('div'); n.id = 'awsajPackNote'; n.setAttribute('role', 'status');
      n.style.cssText = 'position:fixed;left:50%;bottom:20px;transform:translateX(-50%);max-width:min(560px,92vw);background:#222;color:#fff;font:14px/1.4 Lexend,system-ui,sans-serif;padding:12px 40px 12px 16px;border-radius:10px;box-shadow:0 6px 24px rgba(0,0,0,.35);z-index:99999;white-space:pre-line';
      const x = document.createElement('button'); x.textContent = '×'; x.setAttribute('aria-label', 'Close');
      x.style.cssText = 'position:absolute;right:8px;top:6px;background:none;border:0;color:#fff;font-size:22px;cursor:pointer';
      x.onclick = () => n.remove(); n.appendChild(x); n.appendChild(document.createElement('span')); document.body.appendChild(n); }
    n.lastChild.textContent = msg;
    clearTimeout(note.t); note.t = setTimeout(() => n.remove(), 12000);
  }

  async function build(lessons, parts, opts) {
    opts = opts || {};
    lessons = (Array.isArray(lessons) ? lessons : [lessons]).filter(Boolean);
    parts = IDS.filter(id => (parts || getParts()).includes(id));
    const tab = opts.open === false ? null : openTab();      // opened now, before any await, so pop-up blockers allow it
    const missing = [];
    const miss = (L, part, why) => missing.push({ lesson: L.title || L.path || '', part: labelOf(part), why });
    try {
      if (!lessons.length) throw new Error('There is no lesson to print.');
      if (!parts.length) throw new Error('Pick at least one part to print.');
      const { PDFDocument, rgb } = await loadLib();
      const out = await PDFDocument.create();
      out.setTitle(lessons.length > 1 ? 'Week pack' : 'Lesson pack: ' + (lessons[0].title || ''));
      out.setCreator('Elementary Math');
      const addPages = async (src, idx) => { const ps = await out.copyPages(src, idx); ps.forEach(p => out.addPage(p)); return ps; };

      for (const L of lessons) {
        const dir = dirOf(L);
        const need = k => parts.includes(k);
        const [sheetB, map, warmB, homeB, pj, extraB] = await Promise.all([
          need('warmup') || need('sheet') || need('exit') ? getBytes(L.sheet ? abs(L.sheet) : dir + 'sheet.pdf') : null,
          need('warmup') || need('sheet') || need('exit') ? getSheetMap(dir) : null,
          need('warmup') ? getBytes(dir + 'warmup.pdf') : null,
          need('homework') ? getBytes(dir + 'homework.pdf') : null,
          need('homework') || need('warmup') ? getPartsJson(dir) : null,
          need('extra') ? getBytes(L.extra ? abs(L.extra) : dir + 'extra.pdf') : null]);
        const sheet = sheetB ? await PDFDocument.load(sheetB) : null;
        const n = sheet ? sheet.getPageCount() : 0;
        const lay = sheet && map ? sheetLayout(map, n) : null;

        // Warm-up
        if (need('warmup')) {
          const wsrc = ['core'].concat(opts.support ? ['support'] : []).map(lv => paperSrc(pj, 'warmup', lv)).filter(Boolean);
          let wdone = false;
          if (warmB) { const d = await PDFDocument.load(warmB); await addPages(d, d.getPageIndices()); wdone = true; }
          else for (const src of wsrc) {          // the warm-up paper (papers-in-player), as Parts shows it
            const pgs = await paperPages(src).catch(() => null); if (!pgs) continue;
            for (const x of pgs) { const im = await out.embedPng(x.png), W = x.w * 0.75, H = x.h * 0.75; out.addPage([W, H]).drawImage(im, { x: 0, y: 0, width: W, height: H }); }
            wdone = true;
          }
          if (wdone) { }
          else if (lay && lay.warm.length) await addPages(sheet, lay.warm);
          else miss(L, 'warmup', sheet ? 'the sheet has no separate warm-up page' : 'no sheet PDF');
        }
        // Sheet (I Do, We Do, You Do)
        if (need('sheet')) {
          if (!sheet) miss(L, 'sheet', 'no sheet PDF');
          else if (!lay) await addPages(sheet, sheet.getPageIndices());   // no map: the whole sheet as it is
          else {
            const ps = await addPages(sheet, lay.body);
            const e = lay.exit;
            if (e && !need('exit') && !e.only && e.cut != null) {   // cover the exit ticket (and its cut line)
              const k = lay.body.indexOf(e.page);
              if (k >= 0) { const pg = ps[k], { width: W, height: H } = pg.getSize();
                pg.drawRectangle({ x: 0, y: H * (1 - 0.962), width: W, height: H * (0.962 - e.cut), color: rgb(1, 1, 1) }); }
            }
          }
        }
        // Exit ticket
        if (need('exit')) {
          const e = lay && lay.exit;
          if (!sheet) miss(L, 'exit', 'no sheet PDF');
          else if (!e) miss(L, 'exit', lay ? 'no exit ticket on the sheet' : 'the sheet map could not be read');
          else if (need('sheet') && !e.only) { /* already on the sheet's last page */ }
          else if (e.only) await addPages(sheet, [e.page]);
          else {
            const src = sheet.getPage(e.page), { width: W, height: H } = src.getSize();
            const head = await out.embedPage(src, { left: 0, right: W, top: H, bottom: H * (1 - e.header) });
            const body = await out.embedPage(src, { left: 0, right: W, top: H * (1 - e.top), bottom: H * (1 - e.bottom) });
            const pg = out.addPage([W, H]);
            const hh = H * e.header, bh = H * (e.bottom - e.top);
            pg.drawPage(head, { x: 0, y: H - hh, width: W, height: hh });
            pg.drawPage(body, { x: 0, y: H - hh - 4 - bh, width: W, height: bh });
          }
        }
        // Homework
        if (need('homework')) {
          const levels = ['core'].concat(opts.support ? ['support'] : []), srcs = levels.map(lv => paperSrc(pj, 'homework', lv)).filter(Boolean);
          if (homeB) { const d = await PDFDocument.load(homeB); await addPages(d, d.getPageIndices()); }
          else if (srcs.length) {
            for (const src of srcs) {
              const pgs = await paperPages(src).catch(() => null);
              if (!pgs) { miss(L, 'homework', 'the homework paper could not be drawn'); continue; }
              for (const x of pgs) { const im = await out.embedPng(x.png), W = x.w * 0.75, H = x.h * 0.75; out.addPage([W, H]).drawImage(im, { x: 0, y: 0, width: W, height: H }); }
            }
          }
          else miss(L, 'homework', 'no homework paper yet');
        }
        // Extra Practice
        if (need('extra')) {
          if (extraB) { const d = await PDFDocument.load(extraB); await addPages(d, d.getPageIndices()); }
          else miss(L, 'extra', 'this lesson has no Extra Practice');
        }
      }

      const pageCount = out.getPageCount();
      const message = missing.length ? 'Not in the pack:\n' + missing.map(m => (lessons.length > 1 ? m.lesson + ': ' : '') + m.part + ' (' + m.why + ')').join('\n') : '';
      if (!pageCount) throw new Error(message || 'Nothing to print.');
      const bytes = await out.save();
      const url = URL.createObjectURL(new Blob([bytes], { type: 'application/pdf' }));
      if (tab) { try { tab.location.href = url; } catch (e) { window.open(url, '_blank'); } }
      else if (opts.open !== false) {                       // pop-ups blocked: download it
        const a = document.createElement('a'); a.href = url; a.download = (lessons.length > 1 ? 'week-pack' : 'lesson-pack') + '.pdf';
        document.body.appendChild(a); a.click(); a.remove();
      }
      if (message && opts.note !== false) note(message);
      return { url, bytes, pageCount, missing, message };
    } catch (err) {
      if (tab) try { tab.close(); } catch (e) { }
      const message = 'The pack could not be made: ' + (err && err.message || err);
      if (opts.note !== false) note(message);
      return { url: null, bytes: null, pageCount: 0, missing, message, error: err };
    }
  }

  /* ---------- a small picker (checkboxes) for the Today card: remembered, changeable right there ---------- */
  function mountPicker(el, onChange) {
    if (!el) return;
    const sel = getParts();
    el.innerHTML = PARTS.map(p => `<label class="pack-part" title="${p.sub}"><input type="checkbox" value="${p.id}"${sel.includes(p.id) ? ' checked' : ''}> ${p.label}</label>`).join('');
    el.onchange = () => { const v = setParts([...el.querySelectorAll('input:checked')].map(i => i.value)); if (onChange) onChange(v); };
  }

  window.AwsajPack = { parts: PARTS, getParts, setParts, build, mountPicker, hasPaper: async (path, key) => !!paperSrc(await getPartsJson(dirOf({ path })), key, 'core'), _sheetLayout: sheetLayout, _paperPages: paperPages };
})();
