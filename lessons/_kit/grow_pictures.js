// Print tiny pictures bigger on published papers (Tim 23 Dec: "A, and B only where still too small"), in place, no re-render.
//   node lessons/_kit/grow_pictures.js [--check] [--tight=14 | --tight=youdo-1:14,ido-2:30] [--firm] [--center] <paper.html> ...      then re-print the changed files and look at the PDF
// A picture is tiny when a word or number in it prints under 5.4 pt.
// A. Same page: the picture gets the empty room of its box, with a smaller answer line under it or beside it (boxes to write in stay
//    9 mm or taller). Small words inside a note or a counter get bigger type where there is room.
// B. Still tiny: the problem gets the full width and more height. Other problems on the page give up empty room only; when that is
//    not enough, the last problems move to a new page.
// --center: only put a picture with its answer beside it in the middle of its box again.
// Words, numbers, boxes and answers are unchanged. Assessments: give the page AND its -key page.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const T_ARG = (process.argv.find(a => a.startsWith('--tight=')) || '=0').split('=')[1];
const tight = q => +(T_ARG.includes(':') ? (T_ARG.split(',').find(x => x.startsWith(q + ':')) || ':0').split(':')[1] : T_ARG);   // the printer sets some lines taller than the browser: leave more room
const FIRM = process.argv.includes('--firm');              // picture boxes with a set height: the printer centers a too short one over the question
const MIN = 5.4, GOAL = 6, BODY = 950.48, MM = 96 / 25.4;

// ---------- the page source
const PAGE = '<div class="page">';
function divEnd(h, i) {
  const re = /<(\/?)div\b[^>]*>/g; let d = 0, m; re.lastIndex = i;
  while ((m = re.exec(h))) { d += m[1] ? -1 : 1; if (!d) return re.lastIndex; }
  throw new Error('open div');
}
function span(h, q) {
  const re = new RegExp(`<div\\b[^>]*data-q="${q}"[^>]*>`), m = re.exec(h);
  return m ? [m.index, divEnd(h, m.index)] : null;
}
const swap = (h, q, f) => { const s = span(h, q); return h.slice(0, s[0]) + f(h.slice(s[0], s[1])) + h.slice(s[1]); };
const setStyle = (tag, css) => / style="/.test(tag) ? tag.replace(/ style="/, ` style="${css}`) : tag.replace(/^<(\w+)/, `<$1 style="${css}"`);

// p = {n: which picture, w, h, k: answer size, side}
function layout(c, p, k0) {
  let n = -1;
  c = c.replace(/<svg\b[^>]*>/g, t => {
    if (++n !== p.n) return t;
    t = t.replace(/ style="([^"]*)"/, (m, a) => ` style="${a.split(';').filter(x => x.trim() && !/^\s*(min-|max-)?(width|height)\s*:/.test(x)).map(x => x + ';').join('')}"`);
    return setStyle(t, `width:${p.w.toFixed(1)}px;height:${p.h.toFixed(1)}px;min-height:0 !important;max-width:none !important;max-height:none !important;`);
  });
  const a = c.indexOf('<div class="vis"'), v = divEnd(c, a), end = c.lastIndexOf('</div>');
  let after = c.slice(v, end);
  if (p.k < 1) {
    after = after.replace(/<p class="(?:ans|frame)[^>]*>/g, t => {
      if (/font-size:[\d.]+mm/.test(t)) t = t.replace(/font-size:([\d.]+)mm/, (m, x) => `font-size:${(x * p.k).toFixed(2)}mm`);
      return setStyle(t, `--k:${(k0 * p.k).toFixed(3)};`);
    }).replace(/height:([\d.]+)mm;width:([\d.]+)mm;--dsq:([\d.]+)mm/g, (m, h, w, d) => {
      const f = Math.min(1, Math.max(p.k, 9.5 / h)); return `height:${(h * f).toFixed(2)}mm;width:${(w * f).toFixed(2)}mm;--dsq:${(d * f).toFixed(2)}mm`;
    });
  }
  let vis = setStyle(c.slice(a, v), 'min-height:0 !important;' + (FIRM && !p.side ? `flex:none;height:${(p.h + 4).toFixed(0)}px;` : ''));
  if (p.side) {
    vis = setStyle(vis, 'margin:0;');
    vis = `<div class="besides" style="display:table;width:100%;margin:${p.pad || 0}px 0 0"><div style="display:table-cell;vertical-align:middle;text-align:center;width:${(p.w + 10).toFixed(0)}px">${vis}</div>` +
      `<div style="display:table-cell;vertical-align:middle;text-align:center">${after.replace(/<p class="(?:ans|frame)[^>]*>/g, t => setStyle(t, 'margin:0;'))}</div></div>`;
    after = '';
  }
  return c.slice(0, a) + vis + after + c.slice(end);
}
function bumpText(c, sizes) {                             // sizes: {picture: {text: new font size}}
  let s = -1;
  return c.replace(/<svg\b[\s\S]*?<\/svg>/g, g => {
    const Z = sizes[++s]; if (!Z) return g; let n = -1;
    return g.replace(/<text\b[^>]*>/g, t => { const z = Z[++n]; if (!z) return t; return / font-size="/.test(t) ? t.replace(/ font-size="[^"]*"/, ` font-size="${z}"`) : t.replace('<text', `<text font-size="${z}"`); });
  });
}

// ---------- in the browser
function look(qs) {
  return qs.map(q => {
    const c = document.querySelector(`.cell[data-q="${q}"]`), C = c.getBoundingClientRect(), pg = c.closest('.page');
    const vis = c.querySelector('.vis'), V = vis && vis.getBoundingClientRect();
    const kids = [...c.children], beside = c.querySelector(':scope>.besides'), vi = kids.indexOf(beside || vis), after = kids.slice(vi + 1);
    const size = e => { const r = document.createRange(); r.selectNodeContents(e); const b = r.getBoundingClientRect(); return [b.width, b.height]; };
    const A = after.filter(e => !/gapfill|gapb/.test(e.getAttribute('class'))).map(e => [(e.getAttribute('class') || '').split(' ')[0], ...size(e)]);
    const pics = [...c.querySelectorAll('svg')].map(s => {
      const b = s.getBoundingClientRect(); let pt = 99; const small = {};
      const T = [...s.querySelectorAll('text')], box = T.map(t => t.getBBox()), shapes = [...s.querySelectorAll('rect,circle,ellipse')].map(e => e.getBBox());
      T.forEach((t, i) => {
        const fs = parseFloat(getComputedStyle(t).fontSize), m = t.getScreenCTM(); if (!t.textContent.trim() || fs < 3 || !m) return;   // under 3 units: a hidden mark
        const p = .75 * fs * Math.hypot(m.a, m.b);
        if (p < 5.95) {
          const r = Math.min(1.5, 6 / p), z = box[i], cx = z.x + z.width / 2, cy = z.y + z.height / 2, w = z.width * r, h = fs * .75 * r;
          const base = z.y + z.height * .78, n = { x: cx - w / 2, X: cx + w / 2, y: base - h, Y: base + (/[gjpqy,]/.test(t.textContent) ? fs * r * .2 : 0) };
          const inn = shapes.filter(o => o.x <= cx && o.x + o.width >= cx && o.y <= cy && o.y + o.height >= cy).sort((x, y) => x.width * x.height - y.width * y.height)[0];
          const turned = Math.abs(m.b) > .01 * Math.abs(m.a);
          if (inn && !turned && n.x > inn.x + inn.width * .05 && n.X < inn.x + inn.width * .95 && n.y > inn.y + inn.height * .03 && n.Y < inn.y + inn.height * .97 &&
            !box.some((o, j) => j !== i && T[j].textContent.trim() && Math.min(n.X, o.x + o.width) - Math.max(n.x, o.x) > 0 && Math.min(n.Y, o.y + o.height * .8) - Math.max(n.y, o.y + o.height * .22) > 0)) { small[i] = +(fs * r).toFixed(1); }
        }
        pt = Math.min(pt, p);
      });
      return { pt, w: b.width, h: b.height, small };
    });
    // anything outside its box, or two parts of the problem over each other
    let over = 0; const parts = beside ? [...beside.children].map(e => e.firstElementChild).filter(Boolean) : kids;
    const ink = parts.filter(e => !/gapfill|gapb|num|dtag|gridpad/.test(e.getAttribute('class'))).map(e => { const s = e.matches('.vis') && e.querySelector('svg'); if (s) return s.getBoundingClientRect(); const r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect(); }).filter(b => b.width > 1);
    if (beside) { const h = c.querySelector('.qh,.qtxt'); if (h) ink.push(h.getBoundingClientRect()); }
    for (const b of ink) over = Math.max(over, b.right - C.right + 5, C.left + 5 - b.left, b.bottom - C.bottom + 3);
    for (let i = 0; i < ink.length; i++) for (let j = i + 1; j < ink.length; j++) { const a = ink[i], b = ink[j]; over = Math.max(over, Math.min(Math.min(a.right, b.right) - Math.max(a.left, b.left), Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top))); }
    const need = ink.reduce((s, b) => Math.max(s, b.bottom), 0) - ink.reduce((s, b) => Math.min(s, b.top), 1e9);
    return { q, free: beside ? C.bottom - beside.getBoundingClientRect().bottom - 8 : 0, parts: ink.map(b => [b.left - C.left, b.top - C.top, b.width, b.height].map(Math.round)), W: C.width, H: C.height, top: V ? V.top - C.top : 0, after: A, pics, over, k0: parseFloat(getComputedStyle(c).getPropertyValue('--k')) || 1, page: [...document.querySelectorAll('.page')].indexOf(pg),
      plain: !!V && vis.parentElement === c && !c.matches('.mstep,.stack,.sidel'), cls: c.className, need };
  });
}
const foot = q => { const c = document.querySelector(`.cell[data-q="${q}"]`); return Math.max(...[...c.closest('.pbody').querySelectorAll('.cell')].map(e => e.getBoundingClientRect().bottom)) - c.closest('.page').getBoundingClientRect().top; };
function content([q, more]) {                                     // the height a problem needs at least, with room to work kept
  const c = document.querySelector(`.cell[data-q="${q}"]`), C = c.getBoundingClientRect(); let used = 0, open = 0;
  for (const e of c.children) {
    const n = e.getAttribute('class') || ''; if (/gapfill|gapb/.test(n)) { open += e.getBoundingClientRect().height; continue; }
    const h = e.getBoundingClientRect().height, s = e.matches('.vis') && e.querySelector('svg,img');
    if (/gridpad|drawbox|cgrid|pw/.test(n) || c.matches('.calcA')) return C.height * .86;
    used += s ? Math.min(h, s.getBoundingClientRect().height + 8) : h;
  }
  return Math.max(used + 24 + more, C.height * .7);
}

const centers = () => [...document.querySelectorAll('.cell>.besides')].map(e => {     // room left under a picture with its answer beside it
  const c = e.closest('.cell'); return [c.dataset.q, Math.max(0, ((parseFloat(getComputedStyle(e).marginTop) || 0) + c.getBoundingClientRect().bottom - e.getBoundingClientRect().bottom) / 2 - 12)];
});

// ---------- choosing the size
function plans(m, i) {                                    // every way to lay out picture i in a box m.W x m.H, best first
  const p = m.pics[i], ar = p.w / p.h, out = [], one = m.after.filter(a => /ans|frame/.test(a[0])), only = one.length === m.after.length;
  const ah = m.after.reduce((s, a) => s + a[2] + 9, 0), aw = Math.max(0, ...m.after.map(a => a[1]));
  for (const k of m.W < 500 ? [1, .85, .72, .6] : [1, .85, .72]) for (const side of [false, true]) {
    if (k < 1 && (!one.length || !only)) continue; if (side && (!m.after.length || !only)) continue;
    const w = side ? Math.min(m.W - 34 - aw * k, (m.H - m.top - 12 - tight(m.q)) * ar) : Math.min(m.W - 22, (m.H - m.top - ah * k - 10 - tight(m.q)) * ar);
    if (w > p.w * 1.04) out.push({ n: i, w, h: w / ar, k, side, pt: p.pt * w / p.w });
  }
  const good = out.filter(o => o.pt >= GOAL);
  if (good.length) { const g = good[0], c = Math.min(1, Math.max(GOAL * 1.12 / g.pt, 1.25 * p.w / g.w)); g.w *= c; g.h *= c; g.pt *= c; return [g, ...good.slice(1)]; }   // big enough, and never huge
  return out.sort((a, b) => b.pt - a.pt);
}
const worst = m => { let i = 0; m.pics.forEach((p, j) => { if (p.pt < m.pics[i].pt) i = j; }); return i; };

(async () => {
  const args = process.argv.slice(2), check = args.includes('--check'), files = args.filter(a => a.endsWith('.html'));
  const browser = await chromium.launch(), ctx = await browser.newContext({ viewport: { width: 794, height: 1123 } });
  await ctx.route(/^(?!file:)/, r => r.abort());
  let at = 0, tiny = 0;
  const work = async (id) => {
    const page = await ctx.newPage(); await page.emulateMedia({ media: 'print' });
    while (at < files.length) {
      const f = path.resolve(files[at++]), src = fs.readFileSync(f, 'utf8'), tmp = f.replace(/\.html$/, `.grow${id}.html`);
      const show = async h => { fs.writeFileSync(tmp, h); await page.goto('file://' + tmp); await page.evaluate(() => document.fonts.ready); };
      try {
        await show(src);
        const all = await page.evaluate(() => [...document.querySelectorAll('.cell[data-q]:has(svg text)')].filter(c => c.getBoundingClientRect().width).map(c => c.dataset.q));
        const M0 = await page.evaluate(look, all), T = M0.filter(m => m.pics.some(p => p.pt < MIN)); let h = src; const say = [], B = [];
        tiny += T.length; if (args.includes('--center')) { const x = await center(src, show, page); if (x !== src) { fs.writeFileSync(f, x); console.log(path.relative('.', f)); } continue; } if (check || !T.length) { for (const m of T) console.log(path.relative('.', f), m.q, Math.min(...m.pics.map(p => p.pt)).toFixed(1) + ' pt'); continue; }
        const one = async q => (await page.evaluate(look, [q]))[0];
        const words = async (h, q) => { const m = await one(q), Z = {}; m.pics.forEach((p, i) => { if (Object.keys(p.small).length) Z[i] = p.small; }); if (!Object.keys(Z).length) return h; h = swap(h, q, c => bumpText(c, Z)); await show(h); return h; };
        const fit = async (h, m) => {                     // A: the best layout that really fits; returns [html, pt]
          const base = h, i = worst(m); let best = [h, m.pics[i].pt];
          await show(h); const w0 = await words(h, m.q), p0 = Math.min(...(await one(m.q)).pics.map(p => p.pt));
          if (p0 > best[1]) best = [w0, p0];
          if (!m.plain) return best;
          for (const p of plans(m, i)) {
            let ok = false, x, r;
            for (let t = 0; t < 5 && !ok; t++) { x = swap(base, m.q, c => layout(c, p, m.k0)); await show(x); r = await one(m.q); ok = r.over <= Math.max(1, m.over);  if (!ok) { p.w *= .95; p.h *= .95; } }
            if (!ok) continue; if (p.side) { p.pad = Math.max(0, r.free / 2 - 8 - tight(m.q)); x = swap(base, m.q, c => layout(c, p, m.k0)); await show(x); } x = await words(x, m.q); const pt = Math.min(...(await one(m.q)).pics.map(q => q.pt));
            if (pt > best[1] * 1.03 && (best[1] < MIN || pt > best[1] * 1.15)) best = [x, pt];
            if (best[1] >= GOAL - .1) break;
          }
          return best;
        };
        for (const m of T) {
          const pt0 = Math.min(...m.pics.map(p => p.pt)), [x, pt] = await fit(h, m);
          if (pt >= MIN) { h = x; say.push(`${m.q} ${pt0.toFixed(1)}>${pt.toFixed(1)} A`); } else B.push({ m, pt0, x, pt });
        }
        let added = 0;
        for (const b of B) { const r = await bigger(h, b, { show, one, fit, page, test: /\/tests\//.test(f) }); h = r.h; added += r.added; say.push(`${b.m.q} ${b.pt0.toFixed(1)}>${r.pt.toFixed(1)} ${r.how}`); }
        h = await center(h, show, page); if (h !== src) fs.writeFileSync(f, h);
        console.log(path.relative('.', f), '|', say.join(', '), added ? `| +${added} page` : '');
      } catch (e) { console.log('FAIL', f, e.stack.split('\n').slice(0, 3).join(' ')); } finally { if (fs.existsSync(tmp)) fs.unlinkSync(tmp); }
    }
  };

  const center = async (h, show, page) => {
    if (!h.includes('class="besides"')) return h;
    await show(h); for (const [q, y] of await page.evaluate(centers)) h = swap(h, q, c => c.replace(/(class="besides" style="display:table;width:100%;margin:)[\d.]+px/, `$1${Math.max(0, y - tight(q) / 2).toFixed(0)}px`));
    return h;
  };
  // B: full width, more height
  async function bigger(h, b, { show, one, fit, page, test }) {
    const q = b.m.q, keep = { h: b.pt > b.pt0 * 1.05 ? swap(h, q, () => { const s = span(b.x, q); return b.x.slice(s[0], s[1]); }) : h, pt: Math.max(b.pt, b.pt0), added: 0, how: 'A (small)' };
    const why = r => { if (process.env.DBG) console.log('  no B:', q, r); return keep; };
    const P = h.split(PAGE), pi = P.findIndex((p, i) => i && span(p, q)), pg = P[pi], bi = pg.indexOf('<div class="pbody fill"'); if (bi < 0) return why('no body');
    const be = divEnd(pg, bi), open = pg.indexOf('>', bi) + 1, body = pg.slice(open, be - 6), blks = [];
    for (let i = 0; i < body.length;) { const j = divEnd(body, i); blks.push(body.slice(i, j)); i = j; }
    const at = blks.findIndex(x => span(x, q)), blk = blks[at], hOf = x => +(/height:([\d.]+)px/.exec(x) || [])[1], setH = (x, v) => x.replace(/height:[\d.]+px/, `height:${v.toFixed(3)}px`);
    if (!hOf(blk)) return why('its block has no height');
    await show(h); const real = await page.evaluate(i => [...document.querySelectorAll('.page')[i].querySelector('.pbody').children].map(e => e.getBoundingClientRect().height), pi - 1);   // the word box has its own height
    const row = blk.lastIndexOf('<div class="row', span(blk, q)[0]), rowTag = blk.slice(row, blk.indexOf('>', row) + 1);
    if (/warmrow|checkrow/.test(rowTag)) {                // warm-up and check: the box takes width from its neighbors
      const cells = [...blk.slice(row, divEnd(blk, row)).matchAll(/data-q="([^"]+)"/g)].map(m => m[1]), W = 711 - 11.4 * (cells.length - 1); let got = keep;
      await show(h); const was = await page.evaluate(look, cells);
      const rest = await page.evaluate(q => [...document.querySelector(`.cell[data-q="${q}"]`).closest('.page').querySelectorAll('.cell[data-q]')].map(c => c.dataset.q), q), all0 = await page.evaluate(look, rest), low0 = await page.evaluate(foot, q);
      for (const tall of [0, 40, 80, 110]) for (const share of cells.length === 2 ? [.6, .66] : [.44, .5, .56]) {
        if (got.pt >= MIN) break;
        const w = W * share; let x = h; for (const c of cells) x = swap(x, c, s => setStyle(s, `width:${(c === q ? w : (W - w) / (cells.length - 1)).toFixed(1)}px;flex:none;${c === q && tall ? `min-height:${(was[cells.indexOf(q)].H + tall).toFixed(0)}px;` : ''}`));
        await show(x); const [y, pt] = await fit(x, await one(q)); await show(y); const o = await page.evaluate(look, rest);
        if (o.some((m, i) => m.over > Math.max(2, all0[i].over + 1) || m.H < all0[i].H * .72) || await page.evaluate(foot, q) > low0 + 1) { why('wide ' + share + ' tall ' + tall); continue; }
        if (pt > got.pt * 1.05) got = { h: y, pt, added: 0, how: 'B wide' };
      }
      return got;
    }
    // one problem on each row
    const rs = row + rowTag.length, re = divEnd(blk, row), cells = [];
    for (let i = rs; i < re - 6;) { const j = divEnd(blk, i); cells.push(blk.slice(i, j)); i = j; }
    if (blk.slice(re) !== '</div>') return why('something under the row');          // the exit ticket keeps its half page
    const first = blk.slice(0, row), head = blk.slice(0, blk.indexOf('>') + 1), qOf = c => /data-q="([^"]+)"/.exec(c)[1];
    const parts = cells.map((c, i) => ({ q: qOf(c), s: (i ? head : first) + rowTag + (cells.length > 1 && !/class="[^"]*\bfull\b/.test(c) ? c.replace(/class="cell/, 'class="cell full') : c) + '</div></div>' }));
    await show(h); const extra = hOf(blk) - (await one(q)).H; let best = null;
    const old = (s, i) => hOf(s) ? { s } : { s, need: real[i], full: true };
    const list = [...blks.slice(0, at).map(old), ...parts, ...blks.slice(at + 1).map((s, i) => old(s, at + 1 + i))];
    for (const l of list) {
      if (l.full) continue;
      const ids = [...l.s.matchAll(/data-q="(?!learn)([^"]+)"/g)].map(m => m[1]), H = hOf(l.s), full = /exitblk|exlv/.test(l.s); let need = H;
      if (!full && l.q !== q) { need = 0; for (const c of ids) need = Math.max(need, await page.evaluate(content, [c, tight(c)])); if (!ids.length) { l.need = H; continue; } const own = await page.evaluate(look, [ids[0]]); need = Math.min(H, need + Math.max(0, H - own[0].H)); if (l.q) need = Math.min(need, H * .62 + tight(l.q)); }
      l.need = need; l.full = full;
    }
    const build = (hq) => {                               // pages of blocks, each filled to the foot
      const L = list.map(l => ({ ...l, v: l.q === q ? hq : l.need })), tot = a => a.reduce((s, l) => s + l.v, 0), out = [];
      if (tot(L) <= BODY) out.push(L);
      else if (test) return null;                         // an assessment keeps its pages
      // two pages: neither with only the word box or the exit ticket, if it can be helped
      else { let c = 1, bd = 1e9; for (let i = 1; i < L.length; i++) { const two = [L.slice(0, i), L.slice(i)], x = Math.max(...two.map(tot)) - (two.every(a => a.some(l => !l.full)) ? 1e4 : 0); if (Math.max(...two.map(tot)) <= BODY && x < bd) { bd = x; c = i; } } if (bd > BODY) return null; out.push(L.slice(0, c), L.slice(c)); }
      const pages = out.map(a => { const g = a.filter(l => !l.full), free = BODY - tot(a); let html = a.map(l => l.full && !hOf(l.s) ? l.s : setH(l.s, l.v + (l.full || !g.length ? 0 : free / g.length))).join('');
        if (!g.length && free > 1 && !/data-q="learn"/.test(html)) html = `<div style="height:${free.toFixed(3)}px"></div>` + html; return pg.slice(0, open) + html + pg.slice(be - 6); });
      return { h: [...P.slice(0, pi), ...pages, ...P.slice(pi + 1)].join(PAGE), added: pages.length - 1 };
    };
    for (const hq of [220, 260, 300, 340, 380, 430, 480, 560]) {
      const r = build(hq + extra); if (!r) { why('does not fit at ' + hq + ' needs ' + list.map(l => Math.round(l.need))); break; } if (best && r.added > best.added && best.pt >= MIN) break;
      await show(r.h); const [y, pt] = await fit(r.h, await one(q)); await show(y);
      const o = await page.evaluate(look, list.flatMap(l => [...l.s.matchAll(/data-q="(?!learn)([^"]+)"/g)].map(m => m[1])));
      if (o.some(m => m.over > 6 && m.q !== q)) { why('over ' + o.filter(m => m.over > 6).map(m => m.q + ' ' + m.over.toFixed(0))); continue; } if (process.env.DBG) console.log('  B', q, hq, pt.toFixed(1));
      if (!best || pt > best.pt) best = { h: y, pt, added: r.added, how: r.added ? 'B new page' : 'B same page' };
      if (pt >= MIN) break;
    }
    if (!best || best.pt <= keep.pt * (best.pt >= MIN ? 1 : 1.05)) return keep;
    if (best.added) { let n = 0; best.h = best.h.replace(/(<span class="pn[^"]*">)(Page )?\d+( of \d+)?(<\/span>)/g, (m, a, b1, c1, d) => `${a}${b1 || ''}${++n}${c1 ? ` of ${P.length}` : ''}${d}`); }
    return best;
  }
  await Promise.all([0, 1, 2, 3].map(work)); await browser.close();
  if (check) { console.log(tiny + ' tiny pictures'); process.exit(tiny ? 1 : 0); }
})();
