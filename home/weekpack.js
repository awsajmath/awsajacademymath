/* Elementary Math: the week's print package for one group (Tim, 25 Dec: "You pick which parts of the lessons / homework /
   fluency you want to print for each group along with the group foldable, teacher wording etc. And prints as a package for
   that week"). Loaded by home/weekready.js (the "Get this week ready" window) when a set is made.
   window.AwsajWeekPack = { build(set, job, onStep) -> { bytes, pages, missing: [{ lesson, part, why }] } }
     set = 'student' (1 copy for each student, in teaching order) or 'teacher' (1 copy)
     job = { group, iv, grade, week: 'Week 17', seed, lessons: [{ slug, path, sheet, extra, title, date }],
             on: { warmup: true, ... } (weekready.js PARTS), hw: 'core' | 'support' | 'both', nf: 1-5 (days of fluency), tw: 'cards' | 'table',
             quiz: { paper, key, name }, duplex: true (each paper starts on a new sheet of paper) }
   Everything is made in this browser: nothing is stored on the site. Where each part comes from:
     sheet, exit ticket, Extra Practice    the lesson's PDFs (home/pack.js cuts them)
     warm-up, homework, Advanced, keys      the papers' own print pages, opened in a hidden frame
     Number Fluency                        lessons/student/fluency.js (the sheets Assign and the Number Fluency page make)
     teacher wording, small group pages    the lesson itself in a hidden frame (nav.js teacherParts, short.js print)
     cards, materials list                 lessons/materials/ (lists by grade, printables)
   A page that is HTML is drawn as a picture of the same size (as home/pack.js does), so it prints as it looks. */
(function () {
  'use strict';
  if (window.AwsajWeekPack) return;
  const abs = u => new URL(u, document.baseURI).href;
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const XH = 'http://www.w3.org/1999/xhtml';
  const K = 2.5;                                                      // 240 dots an inch on A4

  /* ---------- files ---------- */
  const texts = {}, datas = {}, scripts = {};
  const text = u => texts[u] || (texts[u] = fetch(u).then(r => (r.ok ? r.text() : '')).catch(() => ''));
  const dataUrl = u => datas[u] || (datas[u] = fetch(u).then(r => (r.ok ? r.blob() : null)).then(b => (b ? new Promise(ok => { const f = new FileReader(); f.onload = () => ok(f.result); f.readAsDataURL(b); }) : '')).catch(() => ''));
  const json = u => fetch(abs(u)).then(r => (r.ok ? r.json() : null)).catch(() => null);
  const script = (u, has) => scripts[u] || (scripts[u] = new Promise((ok, no) => { if (has()) return ok(); const s = document.createElement('script'); s.src = abs(u); s.onload = ok; s.onerror = () => { delete scripts[u]; no(new Error('a file did not load')); }; document.head.appendChild(s); }));

  /* ---------- a page in a hidden frame ---------- */
  function frame(src, html) {
    const f = document.createElement('iframe');
    f.setAttribute('aria-hidden', 'true'); f.tabIndex = -1; f.title = 'Pages being made';
    f.style.cssText = 'position:fixed;left:-10000px;top:0;width:1200px;height:1200px;border:0;visibility:hidden';
    return new Promise((ok, no) => {
      const t = setTimeout(() => { f.remove(); no(new Error('the page did not load')); }, 40000);
      f.onload = () => { clearTimeout(t); f.onload = null; ok(f); };
      if (html) f.srcdoc = html; else f.src = src;
      document.body.appendChild(f);
    });
  }
  // wait until test(window) is true; false when it never is
  async function until(f, test, ms) { for (let i = 0; i < (ms || 30000) / 100; i++) { try { if (test(f.contentWindow)) return true; } catch (e) { } await sleep(100); } return false; }
  async function settled(f) {                                         // the fonts are in and the pages stopped changing
    const d = f.contentDocument; d.body.getBoundingClientRect();
    try { await Promise.race([d.fonts.ready, sleep(6000)]); } catch (e) { }
    let last = '', same = 0;
    for (let i = 0; i < 60 && same < 3; i++) { await sleep(80); const s = d.body.innerHTML.length + '|' + d.body.scrollHeight; same = s === last ? same + 1 : 0; last = s; }
  }

  /* ---------- an HTML page -> a picture ---------- */
  async function cssOf(d) {
    let css = '';
    for (const x of d.querySelectorAll('style, link[rel~="stylesheet"]')) {
      if (x.media && /print/.test(x.media)) continue;
      const base = x.tagName === 'STYLE' ? d.baseURI : x.href; let t = x.tagName === 'STYLE' ? x.textContent : await text(x.href);
      t = t.replace(/\/\*[\s\S]*?\*\//g, '');
      for (const m of new Set(t.match(/url\([^)]+\)/g) || [])) {
        const u = m.slice(4, -1).trim().replace(/^['"]|['"]$/g, ''); if (/^(data:|#|blob:)/.test(u)) continue;
        t = t.split(m).join('url("' + (await dataUrl(new URL(u, base).href)) + '")');
      }
      css += t + '\n';
    }
    return css.replace(/:root\b/g, 'html');                           // inside the picture the page is not the root
  }
  async function draw(pg, css) {
    const d = pg.ownerDocument, r = pg.getBoundingClientRect(), w = Math.round(r.width), h = Math.round(r.height);
    const live = [...pg.querySelectorAll('img,canvas')], cl = pg.cloneNode(true), copy = [...cl.querySelectorAll('img,canvas')];
    for (let i = 0; i < live.length; i++) {
      if (live[i].tagName === 'CANVAS') { const im = d.createElement('img'); im.src = live[i].toDataURL(); im.style.cssText = live[i].style.cssText; im.className = live[i].className; copy[i].replaceWith(im); }
      else if (live[i].src && !/^data:/.test(live[i].src)) copy[i].setAttribute('src', await dataUrl(live[i].src));
    }
    cl.querySelectorAll('script').forEach(x => x.remove());
    cl.style.margin = '0'; cl.style.boxShadow = 'none';
    // a picture part (a marker, a pattern) that another page of the document holds
    const ids = new Set(((cl.outerHTML.match(/url\((?:&quot;|["'])?#[^)"'&]+|href="#[^"]+/g)) || []).map(x => x.slice(x.indexOf('#') + 1)));
    const lost = [...ids].filter(id => { try { return !cl.querySelector('#' + CSS.escape(id)); } catch (e) { return false; } }).map(id => d.getElementById(id)).filter(Boolean);
    if (lost.length) cl.insertAdjacentHTML('beforeend', '<svg width="0" height="0" style="position:absolute"><defs>' + lost.map(x => x.outerHTML).join('') + '</defs></svg>');
    // the boxes around the page stay, because its styles name them; they take no room themselves
    let node = cl;
    for (let a = pg.parentElement; a && a !== d.documentElement; a = a.parentElement) {
      const c = a.cloneNode(false); c.setAttribute('style', (a.getAttribute('style') || '') + ';display:block!important;position:static!important;margin:0!important;padding:0!important;border:0!important;width:auto!important;max-width:none!important;height:auto!important;min-height:0!important;transform:none!important;zoom:1!important;background:#fff!important;visibility:visible!important;opacity:1!important;overflow:visible!important');
      c.appendChild(node); node = c;
    }
    const doc = document.implementation.createHTMLDocument(''), st = doc.createElement('style'), html = d.documentElement.cloneNode(false);
    st.textContent = css; html.appendChild(st); html.appendChild(node); html.setAttribute('style', 'display:block;margin:0;padding:0;background:#fff');
    html.setAttribute('xmlns', XH);
    const W = Math.max(1200, w), H = Math.max(1200, h);
    const xml = new XMLSerializer().serializeToString(html).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, '');
    const svg = '<svg xmlns="http://www.w3.org/2000/svg" width="' + W + '" height="' + H + '"><foreignObject x="0" y="0" width="' + W + '" height="' + H + '">' + xml + '</foreignObject></svg>';
    const img = new Image();
    await new Promise((ok, no) => { img.onload = ok; img.onerror = () => no(new Error('a page could not be drawn')); img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg); });
    const cv = document.createElement('canvas'); cv.width = Math.round(w * K); cv.height = Math.round(h * K);
    const g = cv.getContext('2d', { willReadFrequently: true }); g.fillStyle = '#fff'; g.fillRect(0, 0, cv.width, cv.height); g.setTransform(K, 0, 0, K, 0, 0); g.drawImage(img, 0, 0);
    const out = Object.assign({ w, h, W: cv.width, H: cv.height }, await pack(g.getImageData(0, 0, cv.width, cv.height).data));
    cv.width = cv.height = 0;
    return out;
  }
  // the picture's dots as the PDF keeps them: a list of its 256 most used colors and one number for each dot, zipped by the
  // browser. A page of words and drawings gets 3 times smaller; a page with photos keeps every color.
  let seen = null;
  const zip = async b => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new CompressionStream('deflate'))).arrayBuffer());
  async function pack(px) {
    const v = new Uint32Array(px.buffer, px.byteOffset, px.length / 4), n = v.length, all = [];
    seen = seen || new Uint32Array(1 << 24);
    for (let i = 0; i < n; i++) { const c = v[i] & 0xffffff; if (!seen[c]++) all.push(c); }
    all.sort((a, b) => seen[b] - seen[a]);
    const top = all.slice(0, 256); let kept = 0; top.forEach(c => { kept += seen[c]; });
    const near = kept / n > 0.96; let z, pal = null;
    if (near) {
      const m = top.length; pal = new Uint8Array(m * 3); top.forEach((c, k) => { pal[k * 3] = c & 255; pal[k * 3 + 1] = c >> 8 & 255; pal[k * 3 + 2] = c >> 16; });
      all.forEach((c, k) => { if (k < m) { seen[c] = k; return; }
        const r = c & 255, g = c >> 8 & 255, b = c >> 16; let best = 0, d = 1e9;
        for (let q = 0; q < m; q++) { const x = pal[q * 3] - r, y = pal[q * 3 + 1] - g, w = pal[q * 3 + 2] - b, e = x * x + y * y + w * w; if (e < d) { d = e; best = q; } }
        seen[c] = best; });
      const b = new Uint8Array(n); for (let i = 0; i < n; i++) b[i] = seen[v[i] & 0xffffff];
      all.forEach(c => { seen[c] = 0; }); z = await zip(b);
    } else {
      all.forEach(c => { seen[c] = 0; });
      const b = new Uint8Array(n * 3); for (let i = 0, j = 0; j < b.length; i += 4, j += 3) { b[j] = px[i]; b[j + 1] = px[i + 1]; b[j + 2] = px[i + 2]; }
      z = await zip(b);
    }
    return { pal, z };
  }
  async function drawAll(f, sel) {
    const pages = [...f.contentDocument.querySelectorAll(sel)].filter(x => x.getBoundingClientRect().height > 0); if (!pages.length) return null;
    const css = await cssOf(f.contentDocument), out = [];
    for (const p of pages) out.push(await draw(p, css));
    return out;
  }
  // an address or a whole HTML document -> its pages as pictures, or null
  async function shots(src, o) {
    o = o || {}; const f = await frame(src && abs(src), o.html);
    try {
      if (o.ready && !(await until(f, o.ready, o.wait))) return null;
      await settled(f);
      return await drawAll(f, o.sel || '.page');
    } finally { f.remove(); }
  }
  // words that run on over pages (the teacher wording): the browser sets them in columns as tall as a page, one page each
  function flow(css, body, wide, foot) {
    const [w, h, mx, mt, mb] = wide ? [297, 210, 10, 10, 13] : [210, 297, 12, 12, 15], cw = w - 2 * mx, ch = h - mt - mb, gap = 10;
    return `<!doctype html><html lang="en"><head><meta charset="utf-8"><base href="${esc(document.baseURI)}"><style>${css.replace(/@page[^{]*\{(?:[^{}]|\{[^}]*\})*\}/g, '')}</style><style>
.wk-pg{position:relative;width:${w}mm;height:${h}mm;overflow:hidden;background:#fff}.wk-cl{position:absolute;left:${mx}mm;top:${mt}mm;width:${cw}mm;height:${ch}mm;overflow:hidden}
.wk-fl{width:${cw}mm;height:${ch}mm;column-width:${cw}mm;column-gap:${gap}mm;column-fill:auto}.wk-ft{position:absolute;left:${mx}mm;right:${mx}mm;bottom:5mm;display:flex;justify-content:space-between;font:8pt Lexend,sans-serif;color:#555}
</style></head><body><div class="wk-pg"><div class="wk-cl"><div class="wk-fl">${body}</div></div><div class="wk-ft"><span>${esc(foot)}</span><span class="wk-n"></span></div></div></body></html>`;
  }
  async function flowShots(css, body, wide, foot) {
    const f = await frame('', flow(css, body, wide, foot));
    try {
      await settled(f);
      const d = f.contentDocument, pg = d.querySelector('.wk-pg'), fl = d.querySelector('.wk-fl'), cw = fl.getBoundingClientRect().width, gap = 10 * 96 / 25.4;
      const n = Math.max(1, Math.min(60, Math.round((fl.scrollWidth + gap) / (cw + gap))));
      for (let i = 1; i < n; i++) { const c = pg.cloneNode(true); c.querySelector('.wk-fl').style.marginLeft = -i * (cw + gap) + 'px'; d.body.appendChild(c); }
      d.querySelectorAll('.wk-n').forEach((x, i) => { x.textContent = 'Page ' + (i + 1) + ' of ' + n; });
      return await drawAll(f, '.wk-pg');
    } finally { f.remove(); }
  }

  /* ---------- the parts ---------- */
  const partsJson = L => json('lessons/papers/' + L.slug + '/parts.json');
  const srcOf = (pj, key, lv) => { const p = ((pj && pj.parts) || []).find(x => x.key === key); return (p && p.levels && p.levels[lv]) || ''; };
  const paper = (src, key) => shots('lessons/paper/?src=' + encodeURIComponent(src) + (key ? '&view=key' : '') + '&print=sheet.html', { ready: w => w.__report });
  const mastery = (L, key) => shots('lessons/mastery/?l=' + L.slug + (key ? '&key' : '&print'), { ready: w => w.__report });
  const levels = job => (job.hw === 'both' ? ['core', 'support'] : [job.hw === 'support' ? 'support' : 'core']);
  let masteryList;
  const hasMastery = async L => { masteryList = masteryList || json('lessons/mastery/list.json'); return ((await masteryList) || []).includes(L.slug); };
  async function pdf(url) { try { const r = await fetch(abs(url)); if (!r.ok) return null; const b = new Uint8Array(await r.arrayBuffer()); return b[0] === 0x25 && b[1] === 0x50 ? b : null; } catch (e) { return null; } }
  async function homeworks(job, L, key) {
    const pj = await partsJson(L), out = [];
    for (const lv of levels(job)) { const s = srcOf(pj, 'homework', lv) || (job.hw === 'support' ? srcOf(pj, 'homework', 'core') : ''); if (s) { const p = await paper(s, key); if (!p) throw new Error('the paper could not be drawn'); out.push(p); } }
    return out;                                                        // one paper for each level
  }
  // Number Fluency: a new page each day at the level of that day's lesson, the same problems on the page and its key
  async function fluency(job, i, key) {
    await script('lessons/student/fluency.js', () => window.AwsajPartsNF);
    const L = job.lessons[Math.min(i, job.lessons.length - 1)], NF = window.AwsajPartsNF; await NF.fits((job.grade || 'G1') + '.L1').catch(() => 0);
    let x = '';
    for (const g of [job.iv ? '' : job.grade, window.AwsajClassGrade && window.AwsajClassGrade(L.slug), L.slug.split('-')[0].toUpperCase()]) {
      const D = g && await window.AwsajNF.loadV(g).catch(() => null), l = D && (D.lessons || {})[L.slug]; if (l) { x = g + '.L' + l; break; } }
    if (!x) return null;
    const R = await NF.build({ f: 'across', x, n: String(1000 + (job.seed + i * 37) % 8999), d: 1 }, key);
    return shots('', { html: R.days[0].replace('<head>', '<head><base href="' + esc(document.baseURI) + '">'), sel: '.sheet' });
  }
  // the lesson itself in a hidden frame, for what only it can make; the documents it opens to print stay in the frame
  function inLesson(L) {
    let P = null;
    const get = () => P || (P = (async () => {
      const f = await frame(abs(L.path) + '?weekpack=1');
      if (!(await until(f, w => w.AwsajNav && w.AwsajNav.teacherParts && w.AwsajShort && w.LESSON, 40000))) { f.remove(); throw new Error('the lesson did not open'); }
      await sleep(400); return f;
    })());
    return { get, done: () => { if (P) P.then(f => f.remove(), () => { }); P = null; } };
  }
  async function wording(job, L, F) {
    const f = await F.get(), w = f.contentWindow; let tw = null;
    try { tw = JSON.parse(localStorage.getItem('awsajPlayer:printTw') || 'null'); } catch (e) { }
    const T = w.AwsajNav.teacherParts('lesson', job.tw === 'table' ? 'table' : 'cards', { tw: tw && typeof tw === 'object' ? tw : null });
    return flowShots(T.css, T.body, !T.portrait, L.title + ' \u00b7 Teacher wording');
  }
  async function group(L, F, what) {
    const f = await F.get(), d = f.contentDocument, x = d.createElement('iframe');
    x.style.cssText = 'position:fixed;left:-10000px;top:0;width:1200px;height:1200px;border:0'; d.body.appendChild(x);
    try {
      const off = { slides: false, foldR: false, foldT: false, foldP: false, keys: false, note: false };
      await f.contentWindow.AwsajShort.print('adult', { win: x.contentWindow, print: Object.assign(off, what) });
      if (!(await until(x, w => w.__shortReady, 40000))) return null;
      await settled(x); return await drawAll(x, what.slides ? '.tpage' : '.fold');
    } finally { x.remove(); }
  }
  // the week's materials: one row for each thing, however many lessons use it
  async function materials(job) {
    const by = {}, lists = {}, rows = [];
    for (let i = 0; i < job.lessons.length; i++) {
      const g = job.lessons[i].slug.split('-')[0], M = await (lists[g] = lists[g] || json('lessons/materials/lists/' + g + '.json')), d = M && M[job.lessons[i].slug];
      ((d && d.materials) || []).forEach(m => { const r = by[m.id] || (by[m.id] = { m, max: 0, in: [], main: false }); if (!by[m.id].seen) { r.seen = 1; rows.push(r); }
        if (!r.in.includes(i + 1)) r.in.push(i + 1); if (m.used_in === 'lesson') r.main = true; if (m.class_total > r.max) { r.max = m.class_total; r.m = m; } r.grade = d.grade; r.title = d.title; });
    }
    return rows;
  }
  function listHtml(job, rows) {
    const amt = m => String(m.amount || '').split(' ('), tr = r => `<tr><td class="bx"></td><td><b>${esc(r.m.item)}</b></td><td>${esc(amt(r.m)[0])}<small>${esc((amt(r.m)[1] || '').replace(/\)$/, ''))}</small></td><td>${r.in.map(n => `<i>${n}</i>`).join('')}</td></tr>`;
    const tb = (t, l) => (l.length ? `<h2>${t}</h2><table><thead><tr><th></th><th>What</th><th>How many</th><th>Lessons</th></tr></thead><tbody>${l.map(tr).join('')}</tbody></table>` : '');
    const css = `@font-face{font-family:Lexend;src:url(${abs('lessons/player/fonts/lexend-400.woff')});font-weight:400}@font-face{font-family:Lexend;src:url(${abs('lessons/player/fonts/lexend-700.woff')});font-weight:700}
*{box-sizing:border-box}body{margin:0;font:11pt/1.3 Lexend,sans-serif;color:#111}h1{margin:0;font-size:21pt;color:#1F4E8C}.sb{color:#444;margin:1mm 0 4mm}ol{list-style:none;margin:0 0 5mm;padding:0}ol li{display:flex;gap:3mm;align-items:center;margin:0 0 1.6mm}
i{display:inline-flex;align-items:center;justify-content:center;width:7mm;height:7mm;border-radius:50%;background:#1F4E8C;color:#fff;font:700 10.5pt Lexend,sans-serif;margin-right:1mm;flex:none}li small{color:#555}h2{font-size:13pt;margin:5mm 0 1mm;break-after:avoid}
table{width:100%;border-collapse:collapse}th{text-align:left;font-size:9.5pt;color:#444;border-bottom:2px solid #333;padding:1.5mm}td{border-bottom:1px solid #ccc;padding:2.2mm 1.5mm;vertical-align:middle}tr{break-inside:avoid}td small{display:block;color:#555;font-size:9pt}
.bx{width:9mm}.bx::before{content:"";display:block;width:5.5mm;height:5.5mm;border:1.6px solid #333;border-radius:1mm}td:nth-child(3){width:58mm}td:nth-child(4){width:36mm}`;
    const main = rows.filter(r => r.main), warm = rows.filter(r => !r.main);
    return [css, `<h1>Materials list</h1><div class="sb">${esc(job.group)} \u00b7 ${esc(job.week)} \u00b7 a class of 10 students and 1 teacher set</div><ol>${job.lessons.map((L, i) => `<li><i>${i + 1}</i><b>${esc(L.title)}</b><small>${esc(L.day || '')}</small></li>`).join('')}</ol>` +
      tb('For the lessons', main) + tb('Only for the warm-up or check', warm)];
  }

  /* ---------- the set ---------- */
  // the papers of a set, in order: [{ lesson, part, make() -> [paper, ...] }]; a paper = Uint8Array (a PDF) or [pictures]
  function plan(set, job) {
    const T = [], on = job.on, Ls = job.lessons, one = p => (p ? [p] : []);
    const add = (L, part, make) => T.push({ L, part, make });
    const cut = (L, ids) => async () => { const r = await window.AwsajPack.build([L], ids, { open: false, note: false }); if (!r.bytes) throw new Error(((r.missing || [])[0] || {}).why || 'it could not be made'); return [r.bytes]; };
    const warm = (L, key) => async () => { const s = srcOf(await partsJson(L), 'warmup', 'core'); return s ? one(await paper(s, key)) : key ? [] : cut(L, ['warmup'])(); };
    const days = on.fluency ? Math.max(1, Math.min(5, job.nf || 5)) : 0;
    if (set === 'student') {
      for (let i = 0; i < Math.max(Ls.length, days); i++) {
        const L = Ls[i];
        if (i < days) add(L || Ls[Ls.length - 1], 'Number Fluency', async () => one(await fluency(job, i, false)));
        if (!L) continue;
        if (on.warmup) add(L, 'Warm-up', warm(L, false));
        if (on.sheet || on.exit) add(L, on.sheet ? 'Lesson sheet' : 'Exit ticket', cut(L, [on.sheet && 'sheet', on.exit && 'exit'].filter(Boolean)));
        if (on.extra) add(L, 'Extra Practice', async () => one(await pdf(L.extra || L.path + 'extra.pdf')));
        if (on.mastery) add(L, 'Advanced Practice', async () => ((await hasMastery(L)) ? one(await mastery(L, false)) : []));
        if (on.homework) add(L, 'Homework', () => homeworks(job, L, false));
      }
      if (on.quiz) add(null, 'Weekly quiz', async () => (job.quiz && job.quiz.paper ? one(await pdf(job.quiz.paper)) : []));
      if (on.cards) add(null, 'Cards and manipulatives', async () => {
        await script('lessons/materials/printables.js', () => window.AwsajPrintables);
        const P = window.AwsajPrintables, seen = new Set(), out = [];
        for (const r of (await materials(job)).filter(r => r.main && r.m.type !== 'real')) {
          const id = P.mapId(r.m.id), v = id ? P.variantFor(id, { grade: r.grade, title: r.title, text: r.m.example }) : '', u = id && 'lessons/materials/print/' + id + (v ? '_' + v : '') + '.pdf';
          if (!u || seen.has(u)) continue; seen.add(u); const b = await pdf(u); if (b) out.push(b); }
        return out; });
    } else {
      if (on.materials) add(null, 'Materials list', async () => { const rows = await materials(job); return rows.length ? one(await flowShots(...listHtml(job, rows), false, 'Materials list \u00b7 ' + job.group + ' \u00b7 ' + job.week)) : []; });
      Ls.forEach((L, i) => {
        const F = inLesson(L), uses = [];
        const lesson = (part, make) => { uses.push(1); let n = uses.length; add(L, part, async () => { try { return one(await make()); } finally { if (n === uses.length) F.done(); } }); T[T.length - 1].same = i; };
        if (on.slides) lesson('Teaching slides', () => group(L, F, { slides: true }));
        if (on.wording) lesson('Teacher wording', () => wording(job, L, F));
        if (on.group) lesson('Small group instruction pages', () => group(L, F, { foldR: true, foldT: true }));
        if (on.keys) {
          const key = (part, make) => add(L, part + ' key', make);
          if (i < days) key('Number Fluency', async () => one(await fluency(job, i, true)));
          if (on.warmup) key('Warm-up', warm(L, true));
          if (on.sheet || on.exit) key('Lesson sheet', async () => one(await shots(L.path + 'sheet.html?key', { ready: w => w.document.querySelector('.awk'), wait: 9000 })));
          if (on.extra) key('Extra Practice', async () => one(await shots(L.path + 'extra.html?key', { ready: w => w.document.querySelector('.awk'), wait: 9000 })));
          if (on.mastery) key('Advanced Practice', async () => ((await hasMastery(L)) ? one(await mastery(L, true)) : []));
          if (on.homework) key('Homework', () => homeworks(job, L, true));
        }
      });
      if (on.keys) {
        for (let i = Ls.length; i < days; i++) add(Ls[Ls.length - 1], 'Number Fluency key', async () => one(await fluency(job, i, true)));
        if (on.quiz) add(null, 'Weekly quiz key', async () => (job.quiz && job.quiz.key ? one(await pdf(job.quiz.key)) : []));
      }
    }
    return T;
  }
  function stamp(out, page, x, n) {
    const Q = window.PDFLib, c = out.context, ref = c.register(Q.PDFRawStream.of(c.obj({ Type: 'XObject', Subtype: 'Image', Width: x.W, Height: x.H, ColorSpace: x.pal ? ['Indexed', 'DeviceRGB', x.pal.length / 3 - 1, Q.PDFHexString.of([...x.pal].map(b => b.toString(16).padStart(2, '0')).join(''))] : 'DeviceRGB', BitsPerComponent: 8, Filter: 'FlateDecode' }), x.z));
    const nm = Q.PDFName.of('Pic' + n); page.node.setXObject(nm, ref);
    page.pushOperators(Q.pushGraphicsState(), Q.concatTransformationMatrix(x.w * 0.75, 0, 0, x.h * 0.75, 0, 0), Q.drawObject(nm), Q.popGraphicsState());
  }
  // a lesson opened in a hidden frame keeps its place, its clock and its open panels in this browser, as if a teacher had taught
  // it: those notes are put back as they were
  function keepNotes() {
    const mine = k => /^(lesson:|awsajPlayer:)/.test(k), read = () => { const o = {}; try { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (mine(k)) o[k] = localStorage.getItem(k); } } catch (e) { } return o; }, was = read();
    return () => { const now = read(); try { Object.keys(now).forEach(k => { if (!(k in was)) localStorage.removeItem(k); else if (was[k] !== now[k]) localStorage.setItem(k, was[k]); }); Object.keys(was).forEach(k => { if (!(k in now)) localStorage.setItem(k, was[k]); }); } catch (e) { } };
  }
  // stop() true = the teacher closed the window: nothing more is made
  async function build(set, job, onStep, stop) {
    const back = keepNotes();
    try { return await make(set, job, onStep, stop); } finally { await sleep(60); back(); }
  }
  async function make(set, job, onStep, stop) {
    if (!window.PDFLib) await script('home/vendor/pdf-lib.min.js', () => window.PDFLib);
    const T = plan(set, job), missing = [], out = await window.PDFLib.PDFDocument.create(); let done = 0, next = 0, n = 0;
    const step = t => { if (onStep) onStep(done, T.length, t); };
    const lanes = {};                                                  // a lesson's own parts wait for each other: they share its frame
    const run = async t => {
      try { t.papers = (await t.make()).filter(p => p && p.length); if (!t.papers.length) throw new Error('not in this lesson'); }
      catch (e) { t.papers = []; missing.push({ lesson: t.L ? t.L.title : '', part: t.part, why: (e && e.message) || 'it could not be made' }); }
      done++; step(t);
    };
    step(null);
    await Promise.all([0, 1, 2].map(async () => {                      // three at a time
      while (next < T.length && !(stop && stop())) { const t = T[next++]; if (t.same != null) { const p = (lanes[t.same] || Promise.resolve()).then(() => run(t)); lanes[t.same] = p; await p; } else await run(t); }
    }));
    if (stop && stop()) return null;
    out.setTitle(job.group + ' \u00b7 ' + job.week + ' \u00b7 ' + (set === 'student' ? 'Student set' : 'Teacher set')); out.setCreator('Elementary Math');
    const list = [];
    for (const t of T) for (const p of t.papers) {
      const at = out.getPageCount();
      if (p instanceof Uint8Array) { const d = await window.PDFLib.PDFDocument.load(p); (await out.copyPages(d, d.getPageIndices())).forEach(x => out.addPage(x)); }
      else p.forEach(x => stamp(out, out.addPage([x.w * 0.75, x.h * 0.75]), x, ++n));
      const k = out.getPageCount() - at; list.push([t.part, t.L ? t.L.title : '', k]);
      if (job.duplex && k % 2) { const s = out.getPage(out.getPageCount() - 1).getSize(); out.addPage([s.width, s.height]); }
    }
    if (job.duplex && out.getPageCount() > 1) { const l = list[list.length - 1]; if (l[2] % 2) out.removePage(out.getPageCount() - 1); }
    const pages = out.getPageCount();
    return { pages, list, missing, bytes: pages ? await out.save() : null };
  }
  window.AwsajWeekPack = { build, frame, keepNotes };
})();
