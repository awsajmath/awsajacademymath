/* Assign (Tim, 23 Dec): the chosen parts of a lesson, or a whole assessment, as problem cards. Two users:
     assign.js   (the teacher's Assign panel): one PDF of the chosen parts, for Seesaw;
     index.html  (the student page): one problem at a time to write on, then the same PDF with the student's writing.
   Every card comes from the papers the site already has, with no answers: sheet.html and extra.html (drawn from their PDFs, the
   html only says where each card is), Advanced Practice and Homework (they have no PDF, so their page is drawn from its html).
   Only cards ([data-q]) are taken, so nothing round them, such as Homework's answer strip, can reach a student.
   Number Fluency (24 Dec): fluency.js makes the sheets; they are cut here, a few rows or one problem at a time.
   AwsajParts.load({ l: slug, p: ['youdo', ...] } or { t: 'folder/form' } or { f, x, n, d, day }) -> { title, items }; pdf(set, ink) -> Blob. */
(function () {
  'use strict';
  if (window.AwsajParts) return;
  const HERE = document.currentScript.src.replace(/parts\.js.*$/, ''), ROOT = new URL('../../', HERE).href;
  const PARTS = [   // key, name, color (the lesson player's), the card keys it takes
    ['fluency', 'Daily fluency', '#6A3FA0', /^$/],
    ['warm', 'Warm-up', '#D9731A', /^(warm|pre)-/], ['ido', 'I Do and We Do', '#1F5FA8', /^(learn|ido|wedo)\b/], ['youdo', 'You Do', '#C0392B', /^youdo-/],
    ['exit', 'Exit ticket', '#4A4F5A', /^exit-/], ['extra', 'Extra Practice', '#C0392B', /./], ['mastery', 'Advanced Practice', '#14325C', /./], ['hw', 'Homework', '#1E6B2E', /./]];
  const LESSON = /^(pk|k|g[1-5])-[a-z0-9-]+$/, TEST = /^[a-z0-9-]+\/(?!.*key$)[A-Za-z0-9-]+$/;
  const once = {}, script = src => once[src] || (once[src] = new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = () => { delete once[src]; no(new Error('Could not load ' + src)); }; document.head.append(s); }));
  // the grade that teaches the lesson (a calendar can borrow it from another grade's folder): its daily facts and homework
  const grades = script(ROOT + 'lessons/player/classgrade.js').catch(() => 0), cg = s => (window.AwsajClassGrade && (window.AWSAJ_BORROWED || {})[s] ? '&cg=' + window.AwsajClassGrade(s) : '');
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = Math.round(w); c.height = Math.round(h); return c; };

  /* ---- a paper, opened out of sight */
  async function open(url, text) {   // text: the page's HTML, for one the site keeps packed
    const f = document.createElement('iframe'); f.setAttribute('aria-hidden', 'true'); f.tabIndex = -1;
    f.style.cssText = 'position:fixed;left:-3000px;top:0;width:1000px;height:1400px;border:0;visibility:hidden';
    const loaded = new Promise(r => { f.onload = r; }); if (text) f.srcdoc = text.replace(/<head[^>]*>/i, m => `${m}<base href="${url}">`); else f.src = url; document.body.append(f); await loaded;
    const d = f.contentDocument;
    for (let i = 0; i < 100 && !(d.querySelector('.page [data-q]') && (!/lessons\/(paper|mastery)\//.test(url) || f.contentWindow.__done || f.contentWindow.__report)); i++) await wait(100);
    if (d.fonts) await d.fonts.ready;
    if (!d.querySelector('.page [data-q]')) { f.remove(); throw new Error('This part could not be opened.'); }
    return f;
  }
  const text64 = b => new Promise((ok, no) => { const r = new FileReader(); r.onload = () => ok(r.result); r.onerror = no; r.readAsDataURL(b); });
  const dataUrl = u => once['d' + u] || (once['d' + u] = fetch(u).then(r => { if (!r.ok) throw new Error(u); return r.blob(); }).then(text64));
  // the paper's own styles, with every font and picture inside them (a drawn page may not load anything). Read as written:
  // the browser's own copy (cssRules) loses "font: ... var(--x)"
  async function inline(css, base) {
    for (const m of [...css.matchAll(/@import\s+(?:url\()?["']?([^"');]+)["']?\)?[^;]*;/g)]) { const u = new URL(m[1], base).href; css = css.split(m[0]).join(await inline(await fetch(u).then(r => r.text()), u)); }
    const urls = new Set([...css.matchAll(/url\(\s*(["']?)([^"')]+)\1\s*\)/g)].map(m => m[0]));
    for (const t of urls) { const u = t.replace(/^url\(\s*["']?|["']?\s*\)$/g, ''); if (!/^(data:|#)/.test(u)) try { css = css.split(t).join(`url("${await dataUrl(new URL(u, base).href)}")`); } catch (e) { } }
    return css;
  }
  async function styles(d) {
    const out = []; for (const e of d.querySelectorAll('style, link[rel~=stylesheet]')) out.push(await inline(e.href ? await fetch(e.href).then(r => r.text()) : e.textContent, e.href || d.baseURI));
    return out.join('\n');
  }
  async function drawHtml(page, scale, css) {
    const r = page.getBoundingClientRect(), d = page.ownerDocument, c = page.cloneNode(true), X = 'http://www.w3.org/1999/xhtml';
    c.style.margin = '0'; c.style.boxShadow = 'none';
    for (const im of c.querySelectorAll('img[src]')) if (!/^data:/.test(im.getAttribute('src'))) im.src = await dataUrl(new URL(im.getAttribute('src'), d.baseURI).href);
    const b = document.implementation.createHTMLDocument('').createElement('body'); b.className = d.body.className; b.style.margin = '0'; b.append(c);
    const xml = new XMLSerializer().serializeToString(b);
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${r.width * scale}" height="${r.height * scale}" viewBox="0 0 ${r.width} ${r.height}"><foreignObject width="100%" height="100%"><html xmlns="${X}"><head><style>${css.replace(/&/g, '&amp;').replace(/</g, '&lt;')}</style></head>${xml}</html></foreignObject></svg>`;
    const im = new Image(); im.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg); await im.decode();
    const o = canvas(r.width * scale, r.height * scale), g = o.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, o.width, o.height);
    g.drawImage(im, 0, 0);
    if (/^((?!chrome|android).)*safari/i.test(navigator.userAgent)) { await wait(150); g.drawImage(im, 0, 0); }   // Safari: the fonts are only there the second time
    return o;
  }
  async function pdfOf(url) {
    await script(HERE + '../player/vendor/pdf.min.js');
    window.pdfjsLib.GlobalWorkerOptions.workerSrc = new URL('../player/vendor/pdf.worker.min.js', HERE).href;
    return window.pdfjsLib.getDocument(url).promise;
  }

  /* ---- one paper's cards. pick(card key) -> its part, or null */
  async function cards(html, pdfUrl, pick, text) {
    const out = [], pdf = pdfUrl ? await pdfOf(pdfUrl) : null;
    async function pdfPage(i, s) { const p = await pdf.getPage(i + 1), v = p.getViewport({ scale: s * 96 / 72 }), c = canvas(v.width, v.height); await p.render({ canvasContext: c.getContext('2d'), viewport: v }).promise; return c; }
    if (!html) {                                        // a paper with only a PDF: each page is one card
      for (let i = 1; i <= pdf.numPages; i++) { const v = (await pdf.getPage(i)).getViewport({ scale: 96 / 72 }); out.push({ part: pick(''), pg: i - 1, x: 0, y: 0, w: v.width, h: v.height, pw: v.width, whole: true, page: s => pdfPage(i - 1, s) }); }
      return out;
    }
    const f = await open(html, text);
    const d = f.contentDocument, pages = [...d.querySelectorAll('.page')].filter(p => p.querySelector('[data-q]')), all = [...d.querySelectorAll('.page')];
    if (pdf && pdf.numPages !== all.length) throw new Error('The sheet and its PDF do not match.');
    let css; const memo = {};
    pages.forEach(pg => {
      const i = all.indexOf(pg), P = pg.getBoundingClientRect();
      const page = s => memo[i + ':' + s] || (memo[i + ':' + s] = pdf ? pdfPage(i, s) : (css = css || styles(d)).then(t => drawHtml(pg, s, t)));
      pg.querySelectorAll('[data-q]').forEach(el => {
        const part = pick(el.dataset.q); if (!part || el.parentElement.closest('[data-q]')) return;
        const R = el.getBoundingClientRect(), wk = el.nextElementSibling, W = wk && wk.matches('.wk') ? wk.getBoundingClientRect() : R;   // Mastery: the work space beside its problem
        const x = Math.min(R.left, W.left) - P.left - 2, y = Math.min(R.top, W.top) - P.top - 2;
        if (R.width > 4) out.push({ part, q: el.dataset.q, pg: i, x, y, w: Math.max(R.right, W.right) - P.left + 2 - x, h: Math.max(R.bottom, W.bottom) - P.top + 2 - y, pw: P.width, page });
      });
    });
    return out;
  }
  /* ---- a Number Fluency page, cut for the screen: sel = one card for each of these (a problem, a card, a chain); else bands of
     whole rows, about half as tall as they are wide, so a Chromebook shows them large. full: the PDF keeps the sheet as it prints */
  async function sheets(html, part, sel, full, half) {
    const f = document.createElement('iframe'); f.setAttribute('aria-hidden', 'true'); f.tabIndex = -1; f.style.cssText = 'position:fixed;left:-3000px;top:0;width:1000px;height:1400px;border:0;visibility:hidden';
    const loaded = new Promise(r => { f.onload = r; }); f.srcdoc = html; document.body.append(f); await loaded;
    const d = f.contentDocument; await Promise.all([...d.fonts].map(x => x.load().catch(() => 0))); await d.fonts.ready;
    let css; const out = [];
    [...d.querySelectorAll('.sheet')].forEach((pg, i) => {
      const P = pg.getBoundingClientRect(), memo = {}, page = s => memo[s] || (memo[s] = (css = css || styles(d)).then(t => drawHtml(pg, s, t))), from = half ? pg.querySelector('.half') : pg, tall = P.width * .47;
      const put = (x, y, r, b) => out.push({ part, q: 'nf', pg: i, x: x - P.left - 3, y: y - P.top - 3, w: r - x + 6, h: b - y + 6, pw: P.width, ph: P.height, page, full, keep: half ? from.getBoundingClientRect().bottom - P.top : 0 });
      if (sel) return from.querySelectorAll(sel).forEach(e => { const R = e.getBoundingClientRect(), k = sel === '.c' ? 5 : 0; put(R.left + k, R.top + k, R.right - k, R.bottom - k); });   // a problem: without its neighbors' lines
      const at = []; (function walk(e) { const R = e.getBoundingClientRect(); if (!R.width || !R.height || e.matches('.top, .head, .foot, .adult') || (e.matches('.instr') && /^Cut/.test(e.textContent))) return; if (e !== from && (R.height <= tall || !e.children.length || e.matches('.c, .card, .nbpan, .nbfams'))) at.push(R); else [...e.children].forEach(walk); })(from);
      const rows = []; at.sort((a, b) => a.top - b.top).forEach(R => { const l = rows[rows.length - 1]; if (l && R.top < l.b - 3) l.b = Math.max(l.b, R.bottom); else rows.push({ t: R.top, b: R.bottom }); });
      const x = Math.min(...at.map(R => R.left)), r = Math.max(...at.map(R => R.right)), bands = [];
      rows.forEach(w => { const l = bands[bands.length - 1]; if (l && (w.b - l.t <= tall || l.b - l.t < 130)) l.b = w.b; else bands.push({ t: w.t, b: w.b }); });
      bands.slice(1).forEach((b, k) => { if (b.b - b.t < 60) { bands[k].b = b.b; b.no = 1; } }); bands.filter(b => !b.no).forEach(b => put(x, b.t + 3, r, b.b));   // not the line above the first band
    });
    return out;
  }
  const nf = () => (window.AwsajPartsNF ? Promise.resolve() : script(HERE + 'fluency.js')).then(() => window.AwsajPartsNF);
  const drawCard = async (it, s) => { const pg = await it.page(s), c = canvas(it.w * s, it.h * s); const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height); g.drawImage(pg, -it.x * s, -it.y * s); return c; };

  // the paper's title, without its small print (grade, school, pacing); an assessment keeps its version
  const titleOf = h => { const D = new DOMParser().parseFromString(h, 'text/html'), t = D.querySelector('.title'), q = D.querySelector('.qtitle h1'); if (q) return [q, D.querySelector('.qsub')].map(e => (e ? e.textContent.split('·')[0].trim() : '')).filter(Boolean).join(': '); if (!t) return ''; const v = t.querySelector('.frm'), f = v ? ', ' + v.textContent.trim() : ''; t.querySelectorAll('small, .gchip, .trk').forEach(x => x.remove()); return t.textContent.replace(/\s+/g, ' ').trim() + f; };

  async function load(req) {
    const items = []; let title = '', word = '';
    if (req.f) {
      const B = await (await nf()).build(req, req.key); title = B.title; word = B.word;
      for (let i = 0; i < B.days.length; i++) {
        if (req.day && +req.day !== i + 1) continue;
        const a = await sheets(B.days[i], { key: 'd' + (i + 1), name: B.days.length > 1 ? 'Day ' + (i + 1) : 'Number Fluency', color: '#1F4E8C' }, B.sel, true, B.half); a.forEach(it => { it.pg += i * 100; }); items.push(...a);
      }
    } else if (req.t) {
      if (!TEST.test(req.t)) throw new Error('This link is not complete. Ask your teacher for a new one.');
      const u = ROOT + 'lessons/tests/' + req.t, quiz = /^quiz-/.test(req.t); await script(ROOT + 'lessons/player/databundles.js');   // the assessments' pages are packed on the site
      const res = await fetch(u + '.html'), h = res.ok ? await res.text() : '', cut = /data-q=/.test(h);
      title = titleOf(h) || 'Assessment';
      if (/^minimal\//.test(req.t)) { const M = await fetch(ROOT + 'lessons/tests/minimal/forms.json').then(r => (r.ok ? r.json() : {})).catch(() => ({})); title = (((M.forms || {})[req.t.split('/')[1]]) || {}).title || title; }   // these papers are only PDFs
      const part = { key: 'test', name: 'Assessment', color: '#1F4E8C' };
      items.push(...await cards(cut ? u + '.html' : '', u + '.pdf', () => part, quiz ? h : ''));
    } else {
      const S = req.l, want = PARTS.filter(p => (req.p || []).includes(p[0]));
      if (!LESSON.test(S || '') || !want.length) throw new Error('This link is not complete. Ask your teacher for a new one.');
      await grades;
      const L = ROOT + 'lessons/', of = p => ({ key: p[0], name: p[1], color: p[2] });
      await script(ROOT + 'lessons/player/databundles.js');   // the sheets are packed on the site
      const h = await fetch(L + S + '/sheet.html').then(r => r.text()); title = titleOf(h);
      const sh = want.filter(p => /^(warm|ido|youdo|exit)$/.test(p[0])), has = k => want.find(p => p[0] === k);
      const jobs = [];
      if (has('fluency')) jobs.push(nf().then(N => N.daily(S)).then(D => (D ? sheets(D.html, of(has('fluency')), D.sel) : [])));
      if (sh.length) { const pt = sh.map(p => [p[3], of(p)]); jobs.push(cards(L + S + '/sheet.html', L + S + '/sheet.pdf', q => (pt.find(x => x[0].test(q)) || [])[1])); }
      const one = (k, url, pdf) => { const p = has(k); if (p) { const o = of(p); jobs.push(cards(url, pdf, () => o)); } };
      one('extra', L + S + '/extra.html', L + S + '/extra.pdf');
      one('mastery', L + 'mastery/?l=' + S);
      one('hw', L + 'paper/?src=' + encodeURIComponent('lessons/papers/' + S + '/homework-core.json') + '&print=sheet.html&seen=0' + cg(S));
      (await Promise.all(jobs)).forEach(a => items.push(...a));
    }
    items.forEach((it, i) => { it.id = it.part.key + ':' + (it.q || it.pg) + ':' + i; it.draw = s => drawCard(it, s); });
    if (!items.length) throw new Error('There are no problems in this part yet.');
    return { title, items, word };
  }

  /* ---- the PDF: A4 pages, a name line, a color bar for each part, every card at its real size and place */
  const W = 794, H = 1123, M = 44, S = 2;
  // ink(ctx, item): draws the student's writing on a card, in the card's own units
  async function pdf(set, ink, onPage) {
    const rows = []; let last;
    set.items.forEach(it => { if (last && last.part === it.part && last.page === it.page && last.pg === it.pg && (it.full || it.y < last.b - 8) && !it.whole) { last.its.push(it); last.t = Math.min(last.t, it.y); last.b = Math.max(last.b, it.y + it.h); } else rows.push(last = { part: it.part, page: it.page, pg: it.pg, its: [it], t: it.y, b: it.y + it.h, whole: it.whole, full: it.full }); });
    const out = []; let c, g, y, part;
    const flush = async () => { if (c) out.push(await new Promise(r => c.toBlob(r, 'image/jpeg', .9))); };
    const fresh = async bare => { await flush(); c = canvas(W * S, H * S); g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height); g.scale(S, S); y = bare ? 0 : M; };
    const bar = p => { g.fillStyle = p.color; g.fillRect(M, y, W - 2 * M, 34); g.fillStyle = '#fff'; g.font = '700 19px Lexend, Arial, sans-serif'; g.textBaseline = 'middle'; g.fillText(p.name, M + 12, y + 18); y += 42; };
    for (const r of rows) {
      const it0 = r.its[0], h = r.b - r.t;
      if (r.whole) { await fresh(true); const k = Math.min(W / it0.w, H / it0.h); g.save(); g.scale(k, k); g.drawImage(await it0.draw(S), 0, 0, it0.w, it0.h); if (ink) ink(g, it0); g.restore(); continue; }
      if (r.full) {   // a Number Fluency sheet keeps its own page; the half-page homework prints two copies, a student needs one
        await fresh(true); const k = W / it0.pw, p = await it0.page(S), hh = it0.keep || it0.ph; g.drawImage(p, 0, 0, p.width, hh * S, 0, 0, W, hh * k);
        if (ink) for (const it of r.its) { g.save(); g.scale(k, k); g.translate(it.x, it.y); ink(g, it); g.restore(); }
        if (onPage) onPage(out.length + 1); continue;
      }
      if (!c) { await fresh(); g.fillStyle = '#111'; g.textBaseline = 'alphabetic'; g.font = '400 16px Lexend, Arial, sans-serif'; if (!ink) { g.fillText('Name:', M, y + 14); g.fillRect(M + 52, y + 16, 300, 1); g.fillText('Date:', 480, y + 14); g.fillRect(526, y + 16, 180, 1); y += 34; }
        g.font = '700 23px Lexend, Arial, sans-serif'; g.textAlign = 'center'; g.fillText(set.title, W / 2, y + 22, W - 2 * M); g.textAlign = 'left'; y += 40; }
      const head = part === r.part ? 0 : 42, room = H - M - 60, k = Math.min(1, room / (h + 42));
      if (y + head + h * k > H - M && y > M) await fresh();
      if (part !== r.part) bar(part = r.part);
      for (const it of r.its) { g.save(); g.translate(it.x * W / it.pw, y + (it.y - r.t) * k); g.scale(k * W / it.pw, k * W / it.pw); g.drawImage(await it.draw(S), 0, 0, it.w, it.h); if (ink) ink(g, it); g.restore(); }
      y += h * k + 10; if (onPage) onPage(out.length + 1);
    }
    await flush();
    return write(await Promise.all(out.map(b => b.arrayBuffer())), set.title);
  }
  // the smallest PDF that holds a picture on each page
  function write(jpgs, title) {
    const enc = new TextEncoder(), bits = [], at = []; let n = 0;
    const put = b => { b = typeof b === 'string' ? enc.encode(b) : new Uint8Array(b); bits.push(b); n += b.length; };
    const obj = (i, f) => { at[i] = n; put(i + ' 0 obj\n'); f(); put('\nendobj\n'); };
    put('%PDF-1.4\n');
    obj(1, () => put('<</Type/Catalog/Pages 2 0 R>>'));
    obj(2, () => put(`<</Type/Pages/Count ${jpgs.length}/Kids[${jpgs.map((_, i) => 4 + i * 3 + ' 0 R').join(' ')}]>>`));
    obj(3, () => put('<</Title<FEFF' + [...Array(title.length)].map((_, i) => title.charCodeAt(i).toString(16).padStart(4, '0')).join('') + '>>>'));
    jpgs.forEach((j, i) => { const k = 4 + i * 3, d = 'q 595.28 0 0 841.89 0 0 cm /I Do Q';
      obj(k, () => put(`<</Type/Page/Parent 2 0 R/MediaBox[0 0 595.28 841.89]/Resources<</XObject<</I ${k + 1} 0 R>>>>/Contents ${k + 2} 0 R>>`));
      obj(k + 1, () => { put(`<</Type/XObject/Subtype/Image/Width ${W * S}/Height ${H * S}/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length ${j.byteLength}>>stream\n`); put(j); put('\nendstream'); });
      obj(k + 2, () => put(`<</Length ${d.length}>>stream\n${d}\nendstream`)); });
    const x = n; put(`xref\n0 ${at.length}\n0000000000 65535 f \n` + at.slice(1).map(a => String(a).padStart(10, '0') + ' 00000 n \n').join('') + `trailer<</Size ${at.length}/Root 1 0 R/Info 3 0 R>>\nstartxref\n${x}\n%%EOF`);
    const b = new Blob(bits, { type: 'application/pdf' }); b.pages = jpgs.length; return b;
  }
  const save = (blob, name) => { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name.replace(/[\\/:*?"<>|]+/g, ' ').replace(/\s+/g, ' ').trim() + '.pdf'; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 60000); };
  const link = o => HERE + (o.f ? '?f=' + o.f + '&x=' + o.x + '&n=' + o.n + (o.d > 1 ? '&d=' + o.d : '') : o.t ? '?t=' + o.t : '?l=' + o.l + '&p=' + PARTS.map(p => p[0]).filter(k => o.p.includes(k)).join(',') + (o.p.includes('fluency') || o.p.includes('hw') ? cg(o.l) : ''));
  window.AwsajParts = { PARTS, load, pdf, save, link, nf, titleOf };
})();
