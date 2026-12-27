// Slide fill audit (Tim, 4 Dec: "problems ... don't take up the full space. Make them large and centered", DESIGN_RULES
// "Slides: problems fill the space"). REPORT ONLY: it reads the slides, it changes nothing.
//   python3 -m http.server PORT   (at the repo root)
//   node lessons/_kit/handoff/team/tests/slide_fill_audit.js PORT [--only=<lesson,lesson>] [--jobs=6] [--out=<file.jsonl>]
//        [--shots=<dir> --list=<file.json>]   (screenshots of chosen slides: [{lesson, slide}] in the list file)
// Opens every lessons/<lesson>/index.html in the player at 1366 x 768 and steps through every slide. On each slide it measures,
// in slide units (the stage is 1600 x 900; "on the 1366 slide" = x 1366/1600):
//  - the usable area: below the bar, inside the slide margins (x 50..1550, y bar bottom + 10 .. 890)
//  - the problem content: text (each line box), pictures (img, svg), answer boxes (.sbox, small bordered empty boxes),
//    table cells; never the bar, badges, box tags, hidden answers, the "Then tick" line or templates
//  - its bounding box: width and height as a share of the usable area, and how far its center is from the area's center
//  - each problem box (.wcell .acell .ccell .ylist li .ecell): the same share inside the box (a grid fills the slide,
//    the problem inside each box may not)
//  - text under 28 px on the 1366 slide (32.8 slide px), answer boxes under 40 px tall (or 50 px wide) on the 1366 slide
//  - a room-to-work area: a large empty bordered or shaded box (no text, no picture), at least 8% of the usable area
// Writes one JSON line per slide (default lessons/_kit/handoff/team/qa/slide_fill/audit.jsonl).
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2);
const arg = (k, d) => { const a = argv.find(x => x.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const PORT = +(argv.find(a => /^\d+$/.test(a)) || 8977);
const BASE = `http://127.0.0.1:${PORT}/`;
const ROOT = path.resolve(__dirname, '../../../../..');
const OUT = path.resolve(arg('out', path.resolve(__dirname, '../qa/slide_fill/audit.jsonl')));
const JOBS = +arg('jobs', 6);
const SHOTS = arg('shots', null), LIST = arg('list', null);

const K1366 = 1366 / 1600;
const LIMITS = { fill: 0.45, offX: 0.12, offY: 0.15, textPx: 28, boxH: 40, boxW: 50, roomArea: 0.08 };

function lessons() {
  const only = arg('only', '');
  if (only) return only.split(',');
  return fs.readdirSync(path.join(ROOT, 'lessons')).filter(d => /^(pk|k|g\d)-/.test(d) && fs.existsSync(path.join(ROOT, 'lessons', d, 'index.html'))).sort();
}

// runs in the page: measure the slide that is on now
function measure([L, K1366, LIMITS]) {
  const stage = document.getElementById('stage'), sec = stage.querySelector('section.on');
  if (!sec) return null;
  sec.querySelectorAll('.stephide').forEach(e => e.classList.remove('stephide'));          // answer slides: show every answer
  const sr = stage.getBoundingClientRect(), z = sr.width / 1600 || 1;
  const R = r => ({ x: (r.left - sr.left) / z, y: (r.top - sr.top) / z, w: r.width / z, h: r.height / z });
  const vis = el => { for (let e = el; e && e !== sec; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0 || e.hidden) return false; } return true; };
  const SKIP = '.bar, .answer, .badge, .wtag, .tick, template, style, script, .enrbadge, #apHole';
  const PROB = '.wcell, .acell, .ccell, .ylist > li, .ecell';
  const bar = sec.querySelector(':scope .bar');
  const barB = bar ? R(bar.getBoundingClientRect()) : null;
  const top = barB ? barB.y + barB.h + 10 : 30;
  const U = { x: 50, y: top, w: 1500, h: 890 - top };
  const zoomOf = el => { let k = 1; for (let e = el; e && e !== stage; e = e.parentElement) { const zz = parseFloat(getComputedStyle(e).zoom); if (zz > 0) k *= zz; } return k; };
  const items = [];               // {r, kind, el, font}
  const texts = [];
  // text: each line box of each text node
  const tw = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT);
  for (let n = tw.nextNode(); n; n = tw.nextNode()) {
    if (!n.nodeValue.trim()) continue;
    const p = n.parentElement; if (!p || p.closest(SKIP) || p.closest('svg') || !vis(p)) continue;
    const rg = document.createRange(); rg.selectNodeContents(n);
    const fs = parseFloat(getComputedStyle(p).fontSize) * zoomOf(p);
    for (const rr of rg.getClientRects()) { if (rr.width < 1 || rr.height < 1) continue; const r = R(rr); items.push({ r, kind: 'text', el: p }); }
    texts.push({ fs, chars: n.nodeValue.trim().length, t: n.nodeValue.trim().slice(0, 40), el: p });
  }
  // pictures
  sec.querySelectorAll('img, svg, canvas, video').forEach(el => {
    if (el.closest(SKIP) || (el.tagName.toLowerCase() === 'svg' && el.parentElement.closest('svg')) || !vis(el)) return;
    const r = R(el.getBoundingClientRect()); if (r.w < 2 || r.h < 2) return;
    // a big icon font svg inside the toolbar never sits in a section; badges are skipped above
    items.push({ r, kind: 'pic', el });
  });
  // answer boxes and other bordered empty boxes; table cells; room-to-work areas
  const boxes = [], rooms = [];
  sec.querySelectorAll('*').forEach(el => {
    if (el.closest(SKIP) || el.closest('svg') || !vis(el) || el.matches(PROB) || el.matches('.fitz')) return;
    const cs = getComputedStyle(el);
    const bw = parseFloat(cs.borderTopWidth) + parseFloat(cs.borderBottomWidth) + parseFloat(cs.borderLeftWidth);
    const bg = cs.backgroundColor, shaded = bg && !/rgba\(0, 0, 0, 0\)|transparent|rgb\(255, 255, 255\)/.test(bg);
    if (!(bw > 0 || shaded)) return;
    const r = R(el.getBoundingClientRect()); if (r.w < 4 || r.h < 4) return;
    const hasText = /\S/.test(el.textContent), hasPic = !!el.querySelector('img,svg,canvas');
    if (el.matches('.sbox') || (!hasText && !hasPic && r.w * r.h < 0.08 * U.w * U.h)) {
      boxes.push({ r, sbox: el.matches('.sbox') }); items.push({ r, kind: 'box', el });
    } else if (!hasText && !hasPic) { rooms.push(r); items.push({ r, kind: 'room', el }); }
    else if (/^(TD|TH)$/.test(el.tagName)) items.push({ r, kind: 'cell', el });
  });
  const clipU = r => r;   // content past the edge still counts (it is the content's own size)
  const union = arr => { if (!arr.length) return null; let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    arr.forEach(({ r }) => { x0 = Math.min(x0, r.x); y0 = Math.min(y0, r.y); x1 = Math.max(x1, r.x + r.w); y1 = Math.max(y1, r.y + r.h); });
    return { x: x0, y: y0, w: x1 - x0, h: y1 - y0 }; };
  const content = items.filter(i => i.kind !== 'room');
  const bb = union(content);
  const fill = bb ? { w: bb.w / U.w, h: bb.h / U.h, dx: (bb.x + bb.w / 2 - (U.x + U.w / 2)) / U.w, dy: (bb.y + bb.h / 2 - (U.y + U.h / 2)) / U.h } : null;
  // problem boxes
  const pboxes = [...sec.querySelectorAll(PROB)].filter(vis).map(b => {
    const br = R(b.getBoundingClientRect()); if (br.w < 10 || br.h < 10) return null;
    const cs = getComputedStyle(b), pad = { l: parseFloat(cs.paddingLeft) + parseFloat(cs.borderLeftWidth), r: parseFloat(cs.paddingRight) + parseFloat(cs.borderRightWidth), t: parseFloat(cs.paddingTop) + parseFloat(cs.borderTopWidth), b: parseFloat(cs.paddingBottom) + parseFloat(cs.borderBottomWidth) };
    const inner = { x: br.x + pad.l, y: br.y + pad.t, w: br.w - pad.l - pad.r, h: br.h - pad.t - pad.b };
    const mine = content.filter(i => b.contains(i.el));
    const u = union(mine); if (!u) return { w: 0, h: 0, box: br };
    return { w: +(u.w / inner.w).toFixed(3), h: +(u.h / inner.h).toFixed(3), box: br, bb: u };
  }).filter(Boolean);
  const listLike = !!sec.querySelector('.ylist');      // a list's rows are the full width: their fill is the row, not the box
  // tiny text
  const T = texts.filter(t => !t.el.closest('.lead'));
  const allChars = T.reduce((s, t) => s + t.chars, 0);
  const tiny = T.filter(t => t.fs * K1366 < LIMITS.textPx);
  const tinyChars = tiny.reduce((s, t) => s + t.chars, 0);
  const minFont = T.length ? Math.min(...T.map(t => t.fs)) * K1366 : null;
  const mainFont = (() => { const m = {}; T.forEach(t => { const k = Math.round(t.fs * K1366); m[k] = (m[k] || 0) + t.chars; }); let best = null, bc = -1; for (const k in m) if (m[k] > bc) { bc = m[k]; best = +k; } return best; })();
  const tinyBoxes = boxes.filter(b => b.r.h * K1366 < LIMITS.boxH || b.r.w * K1366 < LIMITS.boxW);
  const roomArea = rooms.reduce((s, r) => s + r.w * r.h, 0) / (U.w * U.h);
  // the kind of slide (which render_html.py code made it)
  const barTxt = bar ? (bar.querySelector('span') || bar).textContent.trim() : '';
  const has = s => !!sec.querySelector(s);
  let kind = 'custom';
  if (sec.dataset.sec === 'Title') kind = 'title';
  else if (has('.w4grid')) kind = 'warmup-grid';
  else if (has('.w4ans')) kind = 'warmup-answers';
  else if (has('.cgrid')) kind = /answers/i.test(barTxt) ? 'check-answers' : 'check-grid';
  else if (has('.learn')) kind = 'learn';
  else if (has('.ylist.ans')) kind = 'youdo-answers-list';
  else if (has('.ylist')) kind = 'youdo-list';
  else if (has('.egrid')) kind = 'exit-grid';
  else if (has('.prompt')) kind = has('.bignum') ? 'problem-bignum' : has('.pvis') && has('.frame') ? 'problem-picture+lines' : has('.pvis') ? 'problem-picture'
    : has('.frame.huge') ? 'problem-lines' : has('.frame') ? 'problem-lines' : 'problem-prompt-only';
  const part = /extra practice/i.test(barTxt) ? 'Extra Practice' : sec.dataset.sec;
  const feats = [];
  if (boxes.some(b => b.sbox)) feats.push('answer-box');
  if (items.some(i => i.kind === 'pic')) feats.push('picture');
  if (items.some(i => i.kind === 'cell')) feats.push('table');
  if (rooms.length) feats.push('room-to-work');
  const prompt = (sec.querySelector('.prompt, .etxt, .ctxt, .wtxt, .ylist li') || {}).textContent || '';
  const pf = pboxes.filter(b => !listLike);
  return {
    lesson: L, part, sec: sec.dataset.sec, bar: barTxt, kind, feats,
    prompt: prompt.trim().replace(/\s+/g, ' ').slice(0, 90),
    usable: { x: U.x, y: Math.round(U.y), w: U.w, h: Math.round(U.h) },
    bb: bb && { x: Math.round(bb.x), y: Math.round(bb.y), w: Math.round(bb.w), h: Math.round(bb.h) },
    fill: fill && { w: +fill.w.toFixed(3), h: +fill.h.toFixed(3), dx: +fill.dx.toFixed(3), dy: +fill.dy.toFixed(3) },
    boxes: pf.map(b => ({ w: b.w, h: b.h })),
    boxFill: pf.length ? +(pf.map(b => Math.min(b.w, b.h)).sort((a, b) => a - b)[Math.floor(pf.length / 2)]).toFixed(3) : null,
    minFont: minFont && +minFont.toFixed(1), mainFont, tinyShare: allChars ? +(tinyChars / allChars).toFixed(3) : 0,
    tinyText: tiny.slice(0, 3).map(t => `${(t.fs * K1366).toFixed(0)}px "${t.t}"`),
    nAnswerBoxes: boxes.length, tinyBoxes: tinyBoxes.length,
    tinyBoxPx: tinyBoxes.slice(0, 1).map(b => `${Math.round(b.r.w * K1366)}x${Math.round(b.r.h * K1366)}`)[0] || null,
    roomArea: +roomArea.toFixed(3),
  };
}

function flags(m) {
  const f = [];
  if (m.kind === 'title') return f;
  if (!m.fill) { f.push('empty'); return f; }
  const room = m.roomArea >= LIMITS.roomArea;
  if (!room && (m.fill.w < LIMITS.fill || m.fill.h < LIMITS.fill)) f.push('small');
  if (Math.abs(m.fill.dx) > LIMITS.offX || Math.abs(m.fill.dy) > LIMITS.offY) f.push('off-center');
  if (m.boxFill != null && m.boxFill < LIMITS.fill) f.push('small-in-box');
  if (m.minFont != null && m.minFont < LIMITS.textPx) f.push('tiny-text');
  if (m.tinyBoxes) f.push('tiny-box');
  if (room) f.push('room-to-work');
  return f;
}
// how small: lower is worse (the slide's smaller side, or the median box's, whichever is smaller)
function score(m) {
  if (!m.fill) return 0;
  let s = Math.min(m.fill.w, m.fill.h);
  if (m.boxFill != null) s = Math.min(s, m.boxFill);
  return +s.toFixed(3);
}

async function run() {
  const b = await chromium.launch();
  const ctxOpts = { viewport: { width: 1366, height: 768 }, deviceScaleFactor: 1 };
  if (SHOTS) {                               // screenshots of chosen slides
    fs.mkdirSync(SHOTS, { recursive: true });
    const list = JSON.parse(fs.readFileSync(LIST, 'utf8'));
    const ctx = await b.newContext(ctxOpts);
    await ctx.addInitScript(() => { try { localStorage.clear(); localStorage.setItem('awsaj_aplus_guideOpen', 'false'); } catch (e) { } });
    const p = await ctx.newPage();
    for (const it of list) {
      await p.goto('about:blank');            // a new hash on the same page would not reload it
      await p.goto(`${BASE}lessons/${it.lesson}/index.html#slide=${it.slide}`, { waitUntil: 'load' });
      await p.waitForTimeout(900);
      await p.evaluate(() => { const c = document.querySelector('.gclose, #guideClose, [title^="Close the guide"]'); if (c) c.click(); });
      await p.keyboard.press('g').catch(() => {}); await p.waitForTimeout(150);
      // keep the guide shut: if 'g' opened it, press again
      const open = await p.evaluate(() => { const g = document.querySelector('#guide, .guide, #gpanel'); return !!(g && g.offsetWidth && getComputedStyle(g).display !== 'none'); });
      if (open) { await p.keyboard.press('g'); await p.waitForTimeout(150); }
      await p.evaluate(m => {
        if (!m.raw) document.querySelectorAll('#stage .stephide').forEach(e => e.classList.remove('stephide'));   // raw: as the slide opens
        const st = document.getElementById('stage');
        const add = (r, c, dash) => { const d = document.createElement('div'); d.className = 'sfa-ov';
          d.style.cssText = `position:absolute;left:${r.x}px;top:${r.y}px;width:${r.w}px;height:${r.h}px;border:4px ${dash ? 'dashed' : 'solid'} ${c};pointer-events:none;z-index:99;box-sizing:border-box`; st.appendChild(d); };
        if (m.usable) add(m.usable, '#1F5FA8', true);
        if (m.bb) add(m.bb, '#E0218A', false);
      }, it);
      await p.waitForTimeout(400);
      await p.screenshot({ path: path.join(SHOTS, it.file) });
      await p.evaluate(() => document.querySelectorAll('.sfa-ov').forEach(e => e.remove()));
    }
    await b.close(); return;
  }
  fs.mkdirSync(path.dirname(OUT), { recursive: true });
  const out = fs.createWriteStream(OUT);
  const queue = lessons(); const total = queue.length; let done = 0, errs = 0;
  async function worker() {
    const ctx = await b.newContext(ctxOpts);
    await ctx.addInitScript(() => { try { localStorage.clear(); } catch (e) { } });
    const p = await ctx.newPage();
    while (queue.length) {
      const L = queue.shift();
      try {
        await p.goto(`${BASE}lessons/${L}/index.html#slide=1`, { waitUntil: 'load', timeout: 30000 });
        await p.waitForTimeout(600);
        const n = await p.evaluate(() => document.querySelectorAll('#stage section').length);
        for (let i = 0; i < n; i++) {
          const curN = await p.evaluate(() => parseInt(document.getElementById('count').textContent, 10));
          if (curN !== i + 1) break;
          await p.waitForTimeout(120);
          const m = await p.evaluate(measure, [L, K1366, LIMITS]);
          if (m) { m.slide = i + 1; m.slides = n; m.flags = flags(m); m.score = score(m); out.write(JSON.stringify(m) + '\n'); }
          if (i === n - 1) break;
          for (let c = 0; c < 40; c++) {       // the next button steps through the problems (and answers) first
            await p.evaluate(() => document.getElementById('next').click());
            const k = await p.evaluate(() => parseInt(document.getElementById('count').textContent, 10));
            if (k !== i + 1) break;
          }
          await p.evaluate(() => { const x = document.querySelector('#ydhead .ypx'); if (x && !document.getElementById('ydhead').hidden) x.click(); });
        }
      } catch (e) { errs++; console.log('ERR', L, e.message.split('\n')[0]); }
      if (++done % 50 === 0) console.log(`${done} / ${total}`);
    }
    await ctx.close();
  }
  await Promise.all(Array.from({ length: Math.min(JOBS, total) }, worker));
  out.end(); await b.close();
  console.log(`done ${done} lessons, ${errs} errors -> ${OUT}`);
}
run();
