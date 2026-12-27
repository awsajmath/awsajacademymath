"""Student sheet v2: planned A4 pages that are always full (printed by Chrome).

    python3 render_sheet2.py OUT_DIR [LESSON_ID ...]      # writes <id> - Student.pdf
    (render_site.py calls build_pdf(L, path) directly)

Rules (customized-lesson spec + SPED layout):
  * Page 1 = I can + Warm-up (★ / ★★) + Check, filling the page.
  * Then Learn, I Do, We Do, You Do and the Exit ticket, packed in order onto as few pages as possible without any
    problem going below its minimum size (picture at least 26 mm tall, writing boxes 12 mm, work space kept).
    Aim: 4 pages. 5 only when the work really needs the room.
  * Every page is then stretched to full: extra height goes to the problems (bigger pictures and work space),
    never to empty margins. A section bar always stays with its first problem; the exit ticket stays whole.
"""
import render_html as RH
import json, os, re, subprocess, sys, tempfile, html as H
B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import render_sheet as RS
import center_short as CS
from lessons import LESSONS

PRINT_JS = os.path.join(B, 'print_sheet.js')
STYLE = RS.STYLES['B_Accent']

LAYOUT_CSS = """
@page { size: A4; margin: 0; }
html, body { margin: 0; padding: 0; background: #fff; }
#pool { position: absolute; left: -9999px; top: 0; width: 188mm; }
.page { width: 210mm; height: 296.5mm; padding: 9mm 11mm 7mm; box-sizing: border-box; display: flex; flex-direction: column;
  page-break-after: always; break-after: page; overflow: hidden; position: relative; }
.page:last-child { page-break-after: auto; break-after: auto; }
.phead { flex: none; }
.phead .hdr { display: flex; justify-content: space-between; align-items: flex-end; font-size: 10.5pt; margin-bottom: 1mm; }
.phead .hdr span { display: inline-block; border-bottom: 1.2px solid #111; }
/* the page number at the top right (S10, Tim 9 Dec): the last thing in the Name / Date line, placed absolutely so nothing
   else moves; its right edge on the problems' right edge, its bottom on the Name / Date line; the Date moves left by its
   width and a small gap. A student page's number is the blue circle (page_numbers.PN_CSS); an assessment keeps
   "Page n of N" (and a hidden copy in the footer, .pn.pnslot, which keeps the footer's .pn rules, so the footer
   is laid out exactly as before). */
.phead .hdr { position: relative; }
.phead .hdr > .pn { position: absolute; right: 0; bottom: 0; margin: 0; border: 0; white-space: nowrap; font: 7.5pt Andika, sans-serif; color: #777; }
.phead .hdr > .hdate { margin-right: calc(14mm + 22px); }
.phead .hdr > .hdate.hkid { margin-right: calc(11.5mm + 22px); }
.pfoot .pnslot { visibility: hidden; }
.pbody { flex: 1 1 auto; display: flex; flex-direction: column; min-height: 0; }
.pfoot { flex: none; display: flex; justify-content: space-between; font: 7.5pt Andika, sans-serif; color: #777; padding-top: 1.5mm; }
.page::after { content: "© 2027 Cultivating the Digital"; position: absolute; left: 0; right: 0; bottom: 3mm; text-align: center; font: 6pt Arial, "Liberation Sans", sans-serif; color: #666; pointer-events: none; }
.blk { flex: none; }
.fill .blk.grow { flex: 1 1 auto; }
.blk.grow { display: flex; flex-direction: column; min-height: 0; }
.row { display: flex; gap: 3mm; flex: 1 1 auto; min-height: 0; margin-top: 2.2mm; }
.row > .cell { flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; height: auto; }
.cell .vis { flex: 1 1 auto; display: flex; align-items: center; justify-content: center; min-height: 26mm; margin: 1mm 0; }
:root { --pic: 26mm; --wpic: 14mm; }
body[data-level="1"] { --pic: 21mm; --wpic: 12mm; } body[data-level="2"] { --pic: 17mm; --wpic: 11mm; }
.cell .vis > img, .cell .vis > svg { max-width: 100% !important; max-height: var(--pic) !important; width: auto; height: auto; }
.warmrow .cell .vis > img, .warmrow .cell .vis > svg, .checkrow .cell .vis > svg, .checkrow .cell .vis > img { max-height: var(--wpic) !important; }

.cell.full .wide { flex: 1 1 auto; }
.cell .frame, .cell .wline, .cell .choices, .cell .drawbox { flex: none; }
.cell .drawbox { flex: 1 1 auto; min-height: 40mm; }
.cell .gapfill { flex: 1 1 auto; min-height: 6mm; }
.warmrow .cell { min-height: 19mm; display: block; } .checkrow .cell { display: block; }
.qh { flex: none; line-height: 1.35; }
.pw { flex: 1 1 auto; display: flex; gap: 4mm; align-items: stretch; min-height: 0; }
.pw > .vis { flex: 1.3 1 0; margin: 0; } .pw > .pwork { flex: 1 1 0; display: flex; flex-direction: column; justify-content: center; }
.support .hsq svg, .support > svg { max-height: none; }
.support svg[data-hs] { height: 52mm; width: auto; max-width: 70%; }
body[data-level="2"] .support svg[data-hs] { height: 46mm; }
.support svg:not([data-hs]) { max-width: 100%; height: auto; }
.row > .cell.youdo { min-height: 34mm; } body[data-level="1"] .row > .cell.youdo { min-height: 26mm; } body[data-level="2"] .row > .cell.youdo { min-height: 0; }
.row > .cell.ex { min-height: 0; }
.warmrow .cell .vis { min-height: var(--wpic); } .checkrow .cell .vis { min-height: var(--wpic) !important; }
.warmrow .big { font-size: 21pt; }
.whead { display: flex; gap: 3mm; margin-top: 1mm; } .whead div { flex: 1; font: 700 10.5pt Lexend, sans-serif; color: #1f4e8c; padding: 0 1mm; }
.checkrow .cell { min-height: 32mm; }
.checkrow .cell .vis { height: 24mm; } body[data-level="2"] .checkrow .cell .vis { height: 20mm; }
.choices .ch { border: 1.4px solid #9aa3ad; border-radius: 3mm; padding: 0.3mm 4mm; margin: 0 2mm; }
.frame.hto { white-space: nowrap; font-size: 12.5pt; }
/* pictures students write into (part-whole models) get more room */
.cell .vis:has(svg[data-write]) { min-height: 36mm !important; } body[data-level="2"] .cell .vis:has(svg[data-write]) { min-height: 30mm !important; }

.exitblk .row .cell { min-height: 50mm; }
body[data-level="1"] .cell .vis { min-height: 21mm; }
body[data-level="1"] .exitblk .row .cell { min-height: 42mm; } body[data-level="1"] .cell .drawbox { min-height: 32mm; }
body[data-level="1"] .support { margin: 0.5mm 0 1mm; }
body[data-level="2"] .cell .vis { min-height: 17mm; }
body[data-level="2"] .exitblk .row .cell { min-height: 36mm; } body[data-level="2"] .cell .drawbox { min-height: 26mm; }
/* Teacher: the exit ticket is half a page (the other half is You Do practice), so its boxes keep their own size
   and never stretch toward a full page */
.exitblk .row .cell, body[data-level="1"] .exitblk .row .cell, body[data-level="2"] .exitblk .row .cell { min-height: 0; }
.exitblk .cut, body[data-level="1"] .exitblk .cut, body[data-level="2"] .exitblk .cut { margin: 0.5mm 0 1mm; }
.exitblk .bar.sec-exit { margin-top: 0.5mm; }
body[data-level="2"] .row { margin-top: 1.6mm; } body[data-level="2"] .bar { margin-top: 2mm; }

body[data-level="1"] .cut, body[data-level="2"] .cut { margin: 2mm 0; }
body[data-level="1"] .wline { height: 11mm; } body[data-level="1"] .frame { line-height: 12mm; } body[data-level="1"] .gapfill { min-height: 3mm; }
body[data-level="2"] .wline { height: 10mm; } body[data-level="2"] .frame { line-height: 11mm; } body[data-level="2"] .gapfill { min-height: 1mm; }
body[data-level="2"] .selfcheck { margin-top: 1.5mm; } body[data-level="2"] .cell { padding: 2mm 2.5mm; }
.remember { margin-top: 1mm; }
/* multi-digit adding and subtracting: square grid paper so digits line up in columns (spec: lessons/README.md).
   5 squares high (carry/exchange, first number, second number with its sign, answer, spare row for crossing out);
   digits + 2 squares wide (the sign, and a column for an answer that grows). 4 squares high only when a sheet is tight. */
.gridpad { --sq: 6mm; flex: 0 0 auto; align-self: center; height: calc(var(--gr, 5) * var(--sq) + 0.6mm); width: calc(var(--gc) * var(--sq) + 0.6mm); margin: 1.5mm auto 0.5mm; border: 0.3mm solid #9fb6cf; box-sizing: border-box;
  background-color: #fff; background-image: linear-gradient(#c5d5e6 0.3mm, transparent 0.3mm), linear-gradient(90deg, #c5d5e6 0.3mm, transparent 0.3mm);
  background-size: var(--sq) var(--sq); background-position: -0.3mm -0.3mm; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.cell.hasgrid { display: flex; flex-direction: column; }
.warmrow .cell.hasgrid, .checkrow .cell.hasgrid { display: block; }
body[data-level="1"] .gridpad, body[data-level="2"] .gridpad, .gwrap .gridpad { height: calc(var(--grs, 4) * var(--sq) + 0.6mm); }
/* page 1 too tall: t1 then t2 tighten page 1 only */
.p1.t1 .gwrap .gridpad { --sq: 5mm; } .p1.t1 .warmrow .big { font-size: 17pt; } .p1.t1 .warmrow .cell { padding-top: 1.5mm; padding-bottom: 1.5mm; }
.p1.t2 .warmrow .big { font-size: 15pt; } .p1.t2 .checkrow .cell { min-height: 26mm; } .p1.t2 .checkrow .cell .vis { height: 19mm; }
.p1.t2 { --wpic: 10mm; } .p1.t2 .bar { margin-top: 1.5mm; }
.p1.t3 .warmrow .cell { min-height: 15mm; } .p1.t3 .checkrow .cell { min-height: 22mm; } .p1.t3 .checkrow .cell .vis { height: 16mm; } .p1.t3 .ican { margin-bottom: 0; }
.gwrap { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 1mm 3mm; }
.gwrap > p { margin: 0; } .gwrap .gridpad { margin: 0.5mm 0; }
body[data-level="1"] .hasgrid .big, body[data-level="2"] .hasgrid .big { font-size: 17pt; margin: 0.5mm 0; }
.bar { margin: 3mm 0 0; }
.p1 .bar:first-of-type { margin-top: 2mm; }
"""

PAGINATE_JS = r"""
window.addEventListener('load', () => document.fonts.ready.then(paginate));
function paginate(){
  const mm = v => v * 96 / 25.4;
  const pool = document.getElementById('pool'), pages = document.getElementById('pages');
  const HEAD = document.getElementById('headTpl').innerHTML, FOOT = document.getElementById('footTpl').innerHTML;
  function newPage(){ const p = document.createElement('div'); p.className = 'page';
    p.innerHTML = '<div class="phead">' + HEAD + '</div><div class="pbody"></div><div class="pfoot">' + FOOT + '<span class="pn pnslot"></span></div>';
    // the page number at the top right (S10), after the Date, which moves left to make room (LAYOUT_CSS)
    const hd = p.querySelector('.phead .hdr'), dt = hd && [...hd.children].reverse().find(d => /^\s*Date:/.test(d.textContent));
    if (dt) { dt.classList.add('hdate'); hd.insertAdjacentHTML('beforeend', '<span class="pn"></span>'); }
    else p.querySelector('.pfoot .pnslot').className = 'pn';   // no Date: the number stays in the footer
    pages.appendChild(p); return p.querySelector('.pbody'); }
  const blocks = [...pool.children];
  // drawn pictures: when something in a picture reaches past the edge of its drawing (a label, the end of a bar,
  // an axis), grow the drawing's view box to take it in, so nothing is cut off (the picture shrinks a little instead).
  // Things clipped on purpose (clip-path, mask) are left alone. Runs on pictures that are on screen.
  function unclipSvgs(root) {
    root.querySelectorAll('svg').forEach(sv => {
      if (sv.dataset.unclip || sv.parentElement.closest('svg') || !sv.getBoundingClientRect().width) return;
      sv.dataset.unclip = '1';
      const W = +sv.getAttribute('width') || 0, H = +sv.getAttribute('height') || 0;
      const v = sv.viewBox && sv.viewBox.baseVal && sv.viewBox.baseVal.width ? sv.viewBox.baseVal : { x: 0, y: 0, width: W, height: H };
      if (!v.width || !v.height) return;
      const C = sv.getScreenCTM(); if (!C) return;
      const inv = C.inverse(); let x0 = v.x, y0 = v.y, x1 = v.x + v.width, y1 = v.y + v.height, grow = false;
      sv.querySelectorAll('rect, circle, ellipse, line, polyline, polygon, path, text, image, svg').forEach(el => {
        if (el.closest('defs, clipPath, mask, pattern, marker, symbol, [clip-path], [mask]')) return;
        if (el.parentElement.closest('svg') !== sv) return;      // inside a nested picture: the nested picture's box counts
        const r = el.getBoundingClientRect(); if (!r.width && !r.height) return;
        const sw = el.tagName === 'text' ? 0 : 1;
        [[r.left, r.top], [r.right, r.bottom]].forEach(([px, py], k) => {
          const p = new DOMPoint(px, py).matrixTransform(inv);
          if (k === 0) { if (p.x < x0 - 1) { x0 = p.x - 3 - sw; grow = true; } if (p.y < y0 - 1) { y0 = p.y - 3 - sw; grow = true; } }
          else { if (p.x > x1 + 1) { x1 = p.x + 3 + sw; grow = true; } if (p.y > y1 + 1) { y1 = p.y + 3 + sw; grow = true; } }
        });
      });
      if (!grow) return;
      sv.setAttribute('viewBox', `${x0.toFixed(1)} ${y0.toFixed(1)} ${(x1 - x0).toFixed(1)} ${(y1 - y0).toFixed(1)}`);
      if (W && H) { sv.setAttribute('width', (W * (x1 - x0) / v.width).toFixed(1)); sv.setAttribute('height', (H * (y1 - y0) / v.height).toFixed(1)); }
    });
  }
  unclipSvgs(document);
  // Pack with the roomiest minimum sizes first; if that needs more than 4 pages, try tighter minimums
  // (level 1, then 2). Writing boxes never shrink. Keep the level that gives the fewest pages.
  function pack(level) {
    document.body.dataset.level = level;
    blocks.forEach(b => pool.appendChild(b)); pages.innerHTML = '';
    let body = newPage();
    const fits = () => body.scrollHeight <= body.clientHeight + 1;
    for (const b of blocks) {
      if (b.dataset.newpage === '1' && body.children.length) body = newPage();
      body.appendChild(b);
      // at most 6 problems on a practice page (SPED rule: 4-6 per page)
      const nprob = body.querySelectorAll('.row:not(.warmrow):not(.checkrow) > .cell').length;
      if ((!fits() || nprob > 6) && body.children.length > 1) { body.removeChild(b); body = newPage(); body.appendChild(b); }
    }
    // a page that still overflows (page 1 cannot move its warm-up or check) counts as worse than any extra page
    const over = [...document.querySelectorAll('.pbody')].some(b => b.scrollHeight > b.clientHeight + 2);
    return document.querySelectorAll('.page').length + (over ? 100 : 0);
  }
  window.__pack = pack;
  // page 1 (I can, warm-up, check) never moves: if it is too tall, tighten page 1 itself first (t1, then t2),
  // so the other pages keep their full sizes
  const p1 = blocks.find(b => b.classList.contains('p1'));
  const p1over = () => { const b = document.querySelector('.pbody'); return b && b.scrollHeight > b.clientHeight + 2; };
  pack(0);
  for (const t of ['t1', 't2', 't3', 't4']) { if (!p1 || !p1over()) break; p1.classList.add(t); pack(0); }
  let best = 0, bestN = pack(0);
  for (const lv of [1, 2]) { if (bestN <= 4) break; const n = pack(lv); if (n < bestN) { best = lv; bestN = n; } }
  if (+document.body.dataset.level !== best) pack(best);
  // fill: every page grows its problems to the full height, then pictures grow into the room
  document.querySelectorAll('.pbody').forEach(pb => pb.classList.add('fill'));
  // grow each picture to fill its box, keeping its shape (pictures in a box share the room)
  document.querySelectorAll('.cell .vis, .remember .vis').forEach(v => {
    const els = [...v.querySelectorAll(':scope > img, :scope > svg')]; if (!els.length) return;
    const room = v.clientHeight - 6, w = v.clientWidth - 6;
    els.forEach(el => {
      let ar;
      if (el.tagName.toLowerCase() === 'img') ar = (el.naturalWidth || 1) / (el.naturalHeight || 1);
      else { const vb = (el.getAttribute('viewBox') || '').split(/[ ,]+/).map(Number); ar = vb.length === 4 && vb[3] ? vb[2] / vb[3] : (el.clientWidth || 1) / (el.clientHeight || 1); }
      const h = Math.max(20, Math.min(room, w / ar));
      el.style.setProperty('max-height', 'none', 'important'); el.style.setProperty('max-width', 'none', 'important');
      el.style.height = h + 'px'; el.style.width = (h * ar) + 'px';
    });
  });
  const all = document.querySelectorAll('.page');
  all.forEach((p, i) => p.querySelectorAll('.pn, .pnslot').forEach(e => e.textContent = 'Page ' + (i + 1) + ' of ' + all.length));
  // report: how full each page was before stretching (for the build log)
  window.__report = { pages: all.length, level: best };
  window.__done = true;
}
"""


HEADRE = re.compile(r'(<span class="num">.*?</span>(?:<span class="stars">.*?</span>)?)(<span class="prompt">)', re.S)


# a number with 2+ digits, or money and decimals such as $2.50 or 0.75
NUM_RX = r'\$?(?:\d[\d,]*\d(?:\.\d+)?|\d\.\d+)'
CALC_RE = re.compile(r'(?<![\d,.$])' + NUM_RX + r'\s*[+\u2212-]\s*' + NUM_RX + r'\s*=\s*(?:\u25a1|_+|\?|$)')


WORK_RE = re.compile(r'\b(?:work out|calculate|solve|use column (?:addition|subtraction))\b[^.?=]*?(?<![\d,])\d[\d,]*\d\s*[+\u2212-]\s*\d[\d,]*\d(?!\s*=\s*\d)', re.I)


# Writing space by grade (spec: lessons/README.md "Writing space by grade"). Younger children write bigger, so every
# writing area scales up from the Grade 4/5 size: answer boxes, writing lines, sentence-frame lines, grid squares,
# drawing boxes and pictures students write on. The page-fit levels shrink from the grade's own size, not below it.
GRADE_SCALE = {'Grade 5': 'g5', 'Grade 4': 'g4', 'Grade 3': 'g3', 'Grade 2': 'g2', 'Grade 1': 'g1', 'Kindergarten': 'gk', 'PK4': 'gpk'}
GRADE_CSS = """
body { --bw: 16mm; --bh: 12.5mm; --fl: 13.5mm; --wl: 12.5mm; --sqg: 8mm; --db: 42mm; --fs: 1; --pic: 34mm; --wpic: 18mm; --k: 1; }
body.g3 { --bw: 26mm; --bh: 12.5mm; --fl: 16mm; --wl: 15mm; --sqg: 9mm; --db: 50mm; --fs: 1.12; --pic: 32mm; --wpic: 18mm; }
body.g2 { --bw: 26mm; --bh: 13.5mm; --fl: 17mm; --wl: 16mm; --sqg: 9.5mm; --db: 55mm; --fs: 1.2; --pic: 36mm; --wpic: 20mm; }
body.g1 { --bw: 26mm; --bh: 15mm; --fl: 19mm; --wl: 18mm; --sqg: 10mm; --db: 60mm; --fs: 1.3; --pic: 40mm; --wpic: 22mm; }
body.gk { --bw: 24mm; --bh: 17mm; --fl: 21mm; --wl: 20mm; --sqg: 10.5mm; --db: 68mm; --fs: 1.4; --pic: 44mm; --wpic: 24mm; }
body.gpk { --bw: 24mm; --bh: 19mm; --fl: 23mm; --wl: 22mm; --sqg: 11mm; --db: 75mm; --fs: 1.5; --pic: 48mm; --wpic: 26mm; }
body.g4[data-level="1"], body.g5[data-level="1"] { --pic: 30mm; --wpic: 16mm; } body.g4[data-level="2"], body.g5[data-level="2"] { --pic: 26mm; --wpic: 14mm; }
body.g3[data-level] { --pic: 32mm; --wpic: 18mm; } body.g2[data-level] { --pic: 36mm; --wpic: 20mm; } body.g1[data-level] { --pic: 40mm; --wpic: 22mm; }
body.gk[data-level] { --pic: 44mm; --wpic: 24mm; } body.gpk[data-level] { --pic: 48mm; --wpic: 26mm; }
/* plan pages with pictures at a small natural size; they grow into the room left on each page afterwards (never adding pages) */
body.gk div[data-level="1"], body.gk[data-level="1"] { --pic: 34mm; } body.gk div[data-level="2"], body.gk[data-level="2"] { --pic: 26mm; --wpic: 18mm; }
body.g1 div[data-level="1"], body.g1[data-level="1"] { --pic: 32mm; } body.g1 div[data-level="2"], body.g1[data-level="2"] { --pic: 25mm; --wpic: 17mm; }
body.g2 div[data-level="1"], body.g2[data-level="1"] { --pic: 30mm; } body.g2 div[data-level="2"], body.g2[data-level="2"] { --pic: 24mm; --wpic: 16mm; }
body.g3 div[data-level="1"], body.g3[data-level="1"] { --pic: 28mm; } body.g3 div[data-level="2"], body.g3[data-level="2"] { --pic: 23mm; --wpic: 15mm; }
.p1.t1 { --k: .92; } .p1.t2 { --k: .84; } .p1.t3 { --k: .76; } .p1.t4 { --k: .66; } .p1.t5 { --k: .58; } .p1.t5 .warmrow.w4 .cell:not(.calcA) { min-height: 0 !important; } .p1.t5 .checkrow .cell:not(.calcA) { min-height: 0 !important; }
.box { width: calc(var(--bw) * var(--k)); height: calc(var(--bh) * var(--k)); }
.box.sm { width: calc(var(--bw) * var(--k) - 2mm); height: calc(var(--bh) * var(--k) - 1mm); }
.frame .box { width: calc(var(--bw) * var(--k) - 3mm); }
.frame { line-height: calc(var(--fl) * var(--k)); }
.wline { height: calc(var(--wl) * var(--k)); }
.cell .drawbox { min-height: calc(var(--db) * var(--k)); }
.gridpad { --sq: calc(var(--sqx, var(--sqg)) * var(--k)); }
.p1.t1 .gwrap .gridpad { --sq: calc(var(--sqx, var(--sqg)) * var(--k) - 1mm); }
.cell { font-size: calc(12.5pt * var(--fs) * var(--k)); }
.cell .big, .cell.third .big { font-size: calc(18pt * var(--fs) * var(--k)); }
.warmrow .big, .p1.t1 .warmrow .big, .p1.t2 .warmrow .big { font-size: calc(21pt * var(--fs) * var(--k)); }
.cell .bigline { font-size: calc(17pt * var(--fs) * var(--k)); }
.ch, .choices .ch, .p1.t2 .choices .ch, .p1.t3 .choices .ch { font-size: calc(20pt * var(--fs) * var(--k)); }
.p1.t3 .checkrow .big { font-size: calc(15pt * var(--fs)); }
/* fill the box (lessons/README.md): numbers, answer boxes, sentence frames, word chips and the hundred square
   grow into the space they sit in */
body.fillg .warmrow .big, body.fillg .checkrow .big { font-size: calc(26pt * var(--fs) * var(--k)); line-height: 1.25; margin: 1mm 0; }
body.fillg .p1.t2 .warmrow .big, body.fillg .p1.t2 .checkrow .big { font-size: calc(23pt * var(--fs) * var(--k)); }
body.fillg .p1.t3 .warmrow .big, body.fillg .p1.t3 .checkrow .big { font-size: calc(20pt * var(--fs) * var(--k)); }
body.fillg .cell .big { font-size: calc(22pt * var(--fs) * var(--k)); }
body.fillg .big .box, body.fillg .big .box.sm { width: 1.8em; height: 1.3em; vertical-align: middle; }
body.fillg .cell > .frame { font-size: 1.2em; line-height: calc(var(--fl) * 1.25 * var(--k)); margin-top: auto; margin-bottom: auto; }
body.fillg .cell > .frame .box { width: calc(var(--bw) * 1.3 * var(--k)); height: calc(var(--bh) * 1.25 * var(--k)); vertical-align: middle; }
body.fillg .cell:has(> .frame) > .gapfill { flex-grow: 0; min-height: 1.5mm; }
.checkrow .cell.wide2 { flex: 2 1 0; }
body.fillg .remember .words { display: flex; flex-wrap: wrap; gap: 1.5mm; }
body.fillg .chip { flex: 1 1 auto; margin: 0; text-align: center; font-size: calc(11.5pt * var(--fs)); padding: 1mm 3mm; }
body.fillg .rule { flex: 1 1 100%; font-size: calc(13pt * var(--fs)); margin-top: 1mm; }
body.fillg .stem { flex: 1 1 100%; font-size: calc(12pt * var(--fs)); }
body.fillg .support > div { flex: 1 1 0; width: auto !important; font-size: calc(12.5pt * var(--fs)); }
body.fillg .support svg[data-hs] { height: 82mm; max-width: 62%; }
body.fillg[data-level="2"] .support svg[data-hs], div[data-level="2"] .support svg[data-hs] { height: 56mm; } body.fillg[data-level="1"] .support svg[data-hs], div[data-level="1"] .support svg[data-hs] { height: 68mm; }
/* answer lines (lessons/README.md "Design rules"): centered; a problem and its boxes stay on one line; numbers about
   the size of the boxes; boxes taller than before and as wide as the answer needs (sizes set per line by _answers) */
body.fillg p.ans { display: flex; flex-wrap: wrap; justify-content: center; align-items: center; column-gap: 0.8em; row-gap: 0.3em;
  line-height: 1.4; margin: 1.5mm 0; text-align: center; }
/* a wrapping flex row inside a column-flex cell: without a definite width WeasyPrint sizes its height as if every
   item wrapped onto its own line (the row then reserves 2x the height and starves the picture above it) */
body.fillg p.ans { min-width: 100%; box-sizing: border-box; }
/* but not in a .pwork column beside a picture (a flex: 1 1 0 item): there WeasyPrint resolves the 100% against half
   the row (89 mm in a 77 mm column), so the frame stuck out of the cell and its lines sat off center */
body.fillg .pwork > p.ans { min-width: 0; }
/* a wrapped number sentence's last line in a warm-up box (fixed height): its glyph box (Andika's tall descent) hangs below the line; hold it in the unit */
body.fillg .warmrow p.ans .u.wd.ns { padding-bottom: 0.1em; }
body.fillg p.ans .u { white-space: nowrap; } body.fillg p.ans.tight { column-gap: 0.5em; } body.fillg p.ans.tight .u:not(.wd) { word-spacing: -0.12em; } body.fillg p.ans .u.wd { white-space: normal; max-width: 100%; } body.fillg p.ans .nw { white-space: nowrap; }
body.fillg p.ans .box, body.fillg p.ans .box.sm { height: 1.35em; margin: 0 0.1em; vertical-align: middle; }
body.fillg .cell > p.frame:not(.ans), body.fillg .cell > p.big:not(.ans), body.fillg .choices { text-align: center; }
body.fillg .cell .vis { text-align: center; }
body.fillg .cell > .gridpad { width: calc(100% - 1mm); align-self: stretch; margin-left: 0.5mm; margin-right: 0.5mm; }
.nline { position: relative; height: 13mm; margin: 1mm 3mm 2mm; border-bottom: 0.5mm solid #333; }
.nline i { position: absolute; bottom: -2.2mm; width: 0; height: 4mm; border-left: 0.5mm solid #333; } .nline i + i { right: 0; }
.nline i:first-child { left: 0; }
.cell .vis > svg[data-write] { max-height: calc(var(--pic) * 1.25 * var(--k)) !important; }
.cell .vis:has(svg[data-write]) { min-height: calc(var(--pic) * 1.4 * var(--k)) !important; }
.cell .vis { min-height: calc(var(--pic) * var(--k)); }
body.g4[data-level="1"] .wline, body.g5[data-level="1"] .wline { height: calc(var(--wl) - 1mm); }
body.g4[data-level="2"] .wline, body.g5[data-level="2"] .wline { height: calc(var(--wl) - 2mm); }
body.g4[data-level="1"] .frame, body.g5[data-level="1"] .frame { line-height: calc(var(--fl) - 1mm); }
body.g4[data-level="2"] .frame, body.g5[data-level="2"] .frame { line-height: calc(var(--fl) - 2mm); }
body.g4[data-level="1"] .cell .drawbox, body.g5[data-level="1"] .cell .drawbox { min-height: calc(var(--db) - 8mm); }
body.g4[data-level="2"] .cell .drawbox, body.g5[data-level="2"] .cell .drawbox { min-height: calc(var(--db) - 14mm); }
body[data-level] .wline { height: calc(var(--wl) * var(--k)); } body[data-level] .frame { line-height: calc(var(--fl) * var(--k)); }
body[data-level] .cell .drawbox { min-height: calc(var(--db) * var(--k)); } body[data-level] .cell .vis { min-height: calc(var(--pic) * var(--k)); }
/* ---- Tim's answers, 24 Nov evening ---- */
/* Q1, Q2: the warm-up is one set of 4 big boxes, 2 x 2 (about 90 x 65 mm) */
body.gpk .warmrow.w4 .cell, body.gk .warmrow.w4 .cell { min-height: calc(36mm * var(--k)) !important; }
.warmrow.w4 .cell { min-height: calc(44mm * var(--k)); display: flex; flex-direction: column; justify-content: center; position: relative; }
.warmrow.w4 .cell:not(.calcA) { padding-top: 9mm; }
.warmrow.w4 .cell > .num, .warmrow.w4 .cell > .qh > .num { position: absolute; left: 2.5mm; top: 2.5mm; }
.warmrow.w4 .cell > .dtag { position: absolute; right: 3mm; top: 2mm; }
.warmrow.w4 .cell .vis { flex: 1 1 auto; min-height: calc(var(--wpic) * 1.2 * var(--k)); }
.warmrow.w4 .cell .vis > img, .warmrow.w4 .cell .vis > svg { max-height: calc(var(--pic) * var(--k)) !important; }
.warmrow.w4 .cell.hasgrid { display: flex; }
.warmrow.w4 .cell > .gridpad { width: calc(100% - 1mm); align-self: stretch; margin: 1mm 0.5mm 0; }
.warmrow.w4 .cell.calcA, .checkrow .cell.calcA { display: flex; justify-content: flex-start; }
.pw.pwl > .vis { flex: 1.4 1 0; width: calc((100% - 4mm) * 0.58); } .pw.pwl > .pwork { flex: 1 1 0; width: calc((100% - 4mm) * 0.42); }
.cell.sidel { display: flex; flex-direction: column; } .cell.sidel > .pw { flex: 1 1 auto; }
.pw.pwx > .vis { flex: 1 1 0; width: calc((100% - 4mm) * 0.35); } .pw.pwx > .pwork { flex: 1.9 1 0; width: calc((100% - 4mm) * 0.65); }
.pw.pwr > .vis { flex: 1 1 0; width: calc((100% - 4mm) * 0.42); } .pw.pwr > .pwork { flex: 1.4 1 0; width: calc((100% - 4mm) * 0.58); }
.cell.stack > .vis { flex: 1 1 auto; }
.cell.stack > .pw > .vis { flex: 1 1 0; min-width: 0; width: calc((100% - 4mm) / 2); }
.cell.stack > .pw > .vis > svg, .cell.stack > .pw > .vis > img { max-width: 100%; height: auto; }
.row > .cell.stack { min-width: 0; }
.exitblk .cell.stack > .vis, div[data-level] .exitblk .cell.stack > .vis { min-height: 20mm !important; } .cell.stack > .pwork { flex: none; text-align: center; }
/* working grids fill the rest of their cell: down to the bottom edge and out to both sides (teacher, 24 Nov) */
.row > .cell.hasgrid > .gridpad, .warmrow.w4 .cell.hasgrid > .gridpad { flex: 1 1 auto; align-self: stretch; height: auto !important;
  min-height: calc(var(--gr, 5) * var(--sq)); width: auto !important; margin: 1mm -3mm -2.5mm !important; border-left: 0; border-right: 0; border-bottom: 0; }
body[data-level="1"] .row > .cell.hasgrid > .gridpad, body[data-level="2"] .row > .cell.hasgrid > .gridpad,
div[data-level] .row > .cell.hasgrid > .gridpad { min-height: calc(var(--grs, 4) * var(--sq)); }
/* page 1 step t1 and on: warm-up cells have 1.5 mm bottom padding, so their grid bleeds 1.5 mm (not 2.5) to the edge */
.p1.t1 .warmrow .cell.hasgrid > .gridpad { margin-bottom: -1.5mm !important; }

/* multi-step problems: the problem on the left (40%), grid paper to work on at the right (60%), edge to edge */
.cell.mstep { display: flex !important; flex-direction: row !important; padding-right: 0 !important; padding-bottom: 0 !important; overflow: hidden; }
.cell.mstep > .mleft { flex: none; width: 40%; display: flex; flex-direction: column; justify-content: center; padding-bottom: 2.5mm; box-sizing: border-box; position: relative; }
.cell.mstep > .mgrid { flex: none; width: calc(60% - 3.2mm); margin: -2.5mm -0.3mm -0.3mm 3mm; align-self: stretch; border-left: 0.4mm solid #9fb6cf; background-color: #fff;
  background-image: linear-gradient(to top, #b9cde2 0.3mm, transparent 0.3mm), linear-gradient(to left, #b9cde2 0.3mm, transparent 0.3mm);
  background-size: var(--csq) var(--csq); background-repeat: round; background-position: 0 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.cell.mstep > .mleft > .num { position: absolute; left: 0; top: 0; } .cell.mstep > .mleft > .dtag { position: absolute; left: 8mm; top: 0.5mm; float: none; }
.cell.mstep > .mleft { padding-top: 7mm; } .cell.mstep > .mleft > p.ans { justify-content: center; text-align: center; width: 100%; margin-left: 0; margin-right: 0; } .warmrow.w4 .cell.mstep { padding-top: 2.5mm !important; }
body.fillg .cell.hasgrid > p.ans, body.fillg .cell.hasgrid > .frame { margin-top: 1mm !important; margin-bottom: 1mm !important; }
.row > .cell > .vis:only-of-type { flex: 1 1 auto; }
.row > .cell > svg { max-width: 100%; }   /* a bare picture in the work never runs past its cell */
/* Q3: option A calculation cells: grid paper edge to edge, the problem big on a white band, no answer box */
.cell.calcA { padding: 0 !important; display: flex; flex-direction: column; overflow: hidden; position: relative; }
.cell.calcA .cband { flex: none; background: #fff; border-bottom: 0.4mm solid #9fb6cf; padding: 1.5mm 14mm 0.5mm 8mm; text-align: center; position: relative; }
.cell.calcA .cband > .num { position: absolute; left: 2.5mm; top: 2.5mm; margin: 0; }
.cell.calcA .cband.ntag { padding-right: 2.5mm; }
.cell.calcA .cband .stars { position: static; margin: 0 1mm 0 0; }
.cell.calcA .cpr { text-align: left; padding-left: 1.5mm; }
.cell.calcA .cband > .dtag { position: absolute; right: 2mm; top: 1mm; float: none; line-height: 1; font-size: 7pt; }
.cell.calcA .cmulti { flex: 1 1 auto; display: flex; gap: 0; } .cell.calcA .csub { flex: 1 1 0; display: flex; flex-direction: column; border-left: 0.4mm solid #9fb6cf; }
.cell.calcA .csub:first-child { border-left: 0; } .cell.calcA .csub { min-width: 0; } .cell.calcA .csub > .cband { padding-left: 1.5mm; padding-right: 1.5mm; }   /* a column has no number or tag: calc_cell sizes its type for 6 mm of padding (k-add-or-subtract-1-or-2 card 2 ran past the margin) */
.cell.calcA .chead { min-height: 7mm; text-align: left; padding-left: 9mm; }
.cell.calcA .chead .cpr { margin-top: 0.5mm; }
.cell.calcA .cpr { font-weight: 700; font-size: calc(12.5pt * var(--fs) * var(--k)); margin: 0 0 0.5mm; }
/* a stacked fraction in a calculation band: digits have no descenders, so its two lines sit closer (same type size) */
.cell.calcA .cq .sfrac { line-height: .9; } .cell.calcA .cband:has(.sfrac) { padding-top: 0.8mm; padding-bottom: 0.3mm; } .cell.calcA .cband:has(.sfrac) .cq { margin-top: 0; }
.cell.calcA .cq { margin: 0.5mm 0 0; line-height: 1.2; white-space: nowrap; font-weight: 400; letter-spacing: 0.3px; }
/* calc grids (Tim, 4 Dec): whole, equal squares. background-repeat: round fits a whole number of squares across and down
   (no thin part column at an edge or at a .cmulti divider); each square draws its line on its right and bottom edge, and
   the grid reaches 0.3 mm under the cell border so the last line never doubles it. */
.cell.calcA .cgrid { flex: 1 1 auto; min-height: calc(2 * var(--csq)); background-color: #fff; margin: 0 -0.3mm -0.3mm 0;
  background-image: linear-gradient(to top, #b9cde2 0.3mm, transparent 0.3mm), linear-gradient(to left, #b9cde2 0.3mm, transparent 0.3mm);
  background-size: var(--csq) var(--csq); background-repeat: round; background-position: 0 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.checkrow .cell.calcA { min-height: 0; }
/* Q4: answer boxes are tall: at least the grade's box height (ANS_H), width fitted to the answer */
.box, .box.sm { height: calc(var(--ah) * var(--k)); min-width: calc(1.5 * var(--ah) * var(--k)); flex: none; }
p.choices, .cell p:not(.ans) { flex-wrap: wrap; }
.frame .box { min-width: calc(1.5 * var(--ah) * var(--k)); }
body.fillg .cell > .frame .box { min-width: calc(1.55 * max(var(--ah), var(--bh) * 1.25) * var(--k)); }
body { --ah: 15mm; } body.g3 { --ah: 16mm; } body.g2 { --ah: 17mm; } body.g1 { --ah: 18mm; } body.gk { --ah: 20mm; } body.gpk { --ah: 22mm; }
/* request 10: digit strips (one square per digit, comma / point printed) */
.box.dstrip, body.fillg p.ans .box.dstrip { display: inline-block; border: 0 !important; background: none; min-width: 0; padding: 0; margin: 0 0.15em;
  vertical-align: middle; flex: none; box-sizing: content-box; white-space: nowrap; line-height: 0; font-size: 0; }
.dstrip .dc { display: inline-block; width: var(--dsq); height: var(--dsq); border: 0.45mm solid #111; background: #fff; box-sizing: border-box;
  vertical-align: top; text-align: center; }
.dstrip .dc + .dc { margin-left: -0.45mm; }
.dstrip .dsep { display: inline-block; width: 4.2mm; height: var(--dsq); vertical-align: top; text-align: center; font-weight: 700;
  font-size: calc(var(--dsq) * .7); line-height: calc(var(--dsq) * 1.18); }
/* (the joined look, Option 2, is answer_boxes.JOINED_CSS, added to FRAC_SHEET_CSS below: it wins over these lines) */
/* answer keys: the same boxes, the digits in red */
.dstrip .dc .kd { display: block; color: #c62828; font: 700 calc(var(--dsq) * .74)/calc(var(--dsq) - 0.9mm) Andika, sans-serif; }
/* Q6: an exit ticket taller than half a page is made a little smaller first */
.exitblk.exsm { --k: .88; }

/* every cell a flex column: stem at the top, the picture area grows (teacher, 24 Nov) */
.qtxt { flex: none; }
.checkrow .cell.vcell { display: flex; flex-direction: column; }
.checkrow .cell.vcell > .vis, .warmrow.w4 .cell > .vis, .row > .cell > .vis { width: auto; align-self: stretch; box-sizing: border-box; margin-left: 0; margin-right: 0; }
.warmrow.w4 > .cell, .checkrow > .cell { flex: none; }
.checkrow > .cell.wide2 { width: calc((100% - 6mm) * .5) !important; } .checkrow > .cell.narrow { width: calc((100% - 6mm) * .25) !important; }
.checkrow .cell .vis, body[data-level="2"] .checkrow .cell .vis, .p1.t2 .checkrow .cell .vis, .p1.t3 .checkrow .cell .vis { height: auto; flex: 1 1 auto; min-height: calc(var(--wpic) * var(--k)) !important; }
.checkrow .cell .vis > img, .checkrow .cell .vis > svg { max-height: calc(var(--pic) * var(--k)) !important; }
.cell > p.choices { flex: none; }
/* choice boxes: at least the grade's box height, landscape (1.5 x as wide as tall) */
.choices .ch, .pick { display: inline-block; min-height: calc(var(--ah) * var(--k)); min-width: calc(1.5 * var(--ah) * var(--k)); box-sizing: border-box;
  line-height: calc(var(--ah) * var(--k) - 1mm); text-align: center; vertical-align: middle; }
/* a word to circle never runs past its cell: narrow cells (a third of the row) give it slimmer side padding */
.cell .pick { max-width: 100%; } .cell.third .pick, .cell.narrow .pick { padding-left: 2.5mm; padding-right: 2.5mm; margin-right: 1.5mm; }
/* Q10: Arabic key words under the Learn words (Arabic script + English-letter transliteration) */
.chip .arw { display: block; margin-top: 0.6mm; font-weight: 400; color: #1E6F66; font-size: .92em; }
.chip .arw .ar { font-family: 'DejaVu Sans', 'Noto Naskh Arabic', sans-serif; font-size: 1.05em; }
.chip .arw i { color: #555; font-size: .85em; }
/* Tim, 4 Dec (handoff/mockups/stacking/option-5): lettered choices. Numbers and words print bare beside a blue letter
   circle; a list that ends its card sits at the card's bottom, leaving the middle empty for working out. Picture choices
   keep their box with a lettered bubble beside it (option 4). */
.cell.chbot { display: flex !important; flex-direction: column; }
.cell.chbot > .gapfill { flex: 1 1 auto; min-height: 8mm; }
.lch { font-size: calc(20pt * var(--fs) * var(--k)); line-height: 1.1; flex: none; }
.lch.bot { margin-top: auto; display: grid; grid-auto-flow: column; justify-content: start; column-gap: 7mm; row-gap: 2.2mm; padding: 1mm 0 1.5mm 1mm; }
.lch.mid { display: flex; flex-wrap: wrap; justify-content: center; align-items: center; column-gap: 7mm; row-gap: 2mm; margin: 2mm 0; }
.lch.inplace { column-gap: 14mm; }
.lch .lc { display: inline-flex; align-items: center; gap: 0.55em; white-space: nowrap; }
.lch .L { flex: none; font: 700 0.575em/1 Lexend, sans-serif; width: 2.1em; height: 2.1em; border-radius: 50%; border: 1.6px solid #1f4e8c;
  color: #1f4e8c; display: inline-flex; align-items: center; justify-content: center; box-sizing: border-box; }
.lch .v { line-height: 1.1; }
.lch.pic { display: flex; flex-wrap: wrap; justify-content: center; align-items: center; column-gap: 6mm; row-gap: 2mm; }
.lch.pic .L { border: 2.4px solid #333; color: #8a94a0; width: 2.4em; height: 2.4em; }
.lch.pic .v { display: inline-flex; align-items: center; justify-content: center; border: 2.4px solid #777; border-radius: 3mm; padding: 1.5mm; }
.lch.pic .v svg, .lch.pic .v img { max-height: calc(var(--wpic) * 1.2 * var(--k)); width: auto; max-width: 100%; }
"""


# PK4: warm-up and check pictures are the whole task for 4-year-olds, so they get far more height
PK_CSS = (''
          ' body.pk .p1.t2 { --wpic: 18mm; } body.pk .p1.t3 { --wpic: 16mm; }')

def needs_grid(html):
    """A plain multi-digit addition or subtraction to work out (both numbers 2+ digits, answer to write): give it a grid."""
    if 'class="vis"' in html or '<img' in html or '<svg' in html or 'drawbox' in html: return False
    t = re.sub(r'<[^>]+>', ' ', html).replace('&nbsp;', ' ')
    t = re.sub(r'\s+', ' ', t).strip()
    # a list of 3 or more sums is a set of facts or a pattern to spot, not one sum to work out in columns
    if len(re.findall(r'\d\s*[+\u2212-]\s*\d[\d,]*\s*=', t)) >= 3: return False
    if any(CALC_RE.search(seg.strip()) for seg in re.split(r'(?<=[=□?])\s(?=\D)|\.\s', t + ' ')): return True
    return bool(WORK_RE.search(t))


def grid_digits(html):
    """Most digits in any number of the cell's addition or subtraction (commas ignored)."""
    t = re.sub(r'<[^>]+>', ' ', html).replace('&nbsp;', ' ')
    nums = []
    for rx in (CALC_RE, WORK_RE):
        for m in rx.finditer(t): nums += re.findall(r'\d[\d,.]*\d|\d', m.group(0))
    return max([len(n.replace(',', '').replace('.', '')) for n in nums] or [2])


# multiplication and division worked out in a written method (column multiplication, short division, DMSB long division):
# Grade 3 and up only (GRADE is set by build_html). Facts, ×/÷ by 10, 100 and 1,000 or multiples of them, and guided
# strategy frames (3 or more blanks, "use it", break apart, double and halve) are mental or already set out: no grid.
GRADE = ''
MD_RE = re.compile(r'(?<![\d,.$×÷/])(\$?\d[\d,]*(?:\.\d+)?)(?![\d¹²³⁴⁵⁶])\s*([×÷])\s*(\$?\d[\d,]*(?:\.\d+)?)(?![\d,.¹²³⁴⁵⁶]|\s*[×÷])')
MENTAL_RE = re.compile(r'\b(?:use it|use this|use the facts?|break apart|double|halve|halving|doubling|mental|estimate|without|do not|'
                       r'area model|array|counters?|one place at a time|split|factor pair|which|more or less|compare|efficient|how do you know)\b|[<>]|&lt;|&gt;', re.I)
METHOD_RE = re.compile(r'\b(?:column method|column multiplication|short division|long division|DMSB|written method)\b', re.I)


def _sig(n):
    """digits that need a column: no $, commas or point; a decimal keeps its digits (0.08 -> 8, 1.20 -> 12)."""
    n = n.replace('$', '').replace(',', '')
    if '.' in n: n = n.rstrip('0').rstrip('.')
    return n.replace('.', '').lstrip('0') or '0'


def _ten_multiple(n):
    n = n.replace('$', '').replace(',', '')
    return '.' not in n and len(n) > 1 and n.endswith('0')


def muldiv_grid(t):
    """(columns, rows) of grid paper for a × or ÷ to work out in columns, or None."""
    if not re.match(r'Grade [3-9]', GRADE): return None
    method = bool(METHOD_RE.search(t))
    if not method and MENTAL_RE.search(t): return None
    if not method and len(re.findall(r'=', t)) >= 3: return None
    best = None
    for m in MD_RE.finditer(t):
        a, op, b = m.groups()
        tail = t[m.end():m.end() + 12]
        bare = t.strip() == m.group(0).strip()
        if not (method or bare or tail.lstrip().startswith('=')): continue
        if '=' in tail and re.match(r'\s*=\s*\$?\d', tail): continue        # answer already given ("8 × 3 = 24")
        if _ten_multiple(a) or _ten_multiple(b): continue                       # place value: digits move
        sa, sb = _sig(a), _sig(b)
        if op == '×':
            top, bot = (sa, sb) if len(sa) >= len(sb) else (sb, sa)
            if len(top) < 2 or bot in ('0', '1'): continue
            if int(top) <= 12 and int(bot) <= 12: continue                        # a times-table fact
            if len(top) == 2 and len(bot) == 1 and all(int(d) * int(bot) < 10 for d in top): continue   # no exchange: mental
            if len(bot) == 1: g = (len(top) + 2, 5)                               # carry, number, × number, answer, spare
            else: g = (len(top) + len(bot) + 1, len(bot) + 4)                     # carry, two numbers, a row per digit, answer
        else:
            try: q = float(a.replace('$', '').replace(',', '')) / float(b.replace('$', '').replace(',', ''))
            except (ValueError, ZeroDivisionError): continue
            if q < 10 and not method: continue                                    # a division fact
            if len(sa) == 2 and len(sb) == 1 and int(sa[0]) % int(sb) == 0 and not method: continue   # no exchange: mental
            if len(sb) == 1: g = (len(sa) + 2, 4)                                 # short division: answer, number, exchanges, spare
            else: g = (len(sa) + len(sb) + 1, min(10, 2 + 2 * len(_sig(str(int(q))))))   # DMSB: answer, number, 2 rows a step
        if not best or g[0] * g[1] > best[0] * best[1]: best = g
    return best


def _text(html):
    t = re.sub(r'<[^>]+>', ' ', html).replace('&nbsp;', ' ')
    return re.sub(r'\s+', ' ', t).strip()


# grid squares (mm): (the grade's smallest, the biggest). Squares grow so the grid reaches out toward the sides
# of its cell (about 4/5 of the width); the grid stays 5 high and digits + 2 wide (lessons/README.md "Grid paper").
SQ_GRID = {'Grade 5': (8, 11), 'Grade 4': (8, 11), 'Grade 3': (9, 11), 'Grade 2': (9.5, 11.5), 'Grade 1': (10, 12),
           'Kindergarten': (10.5, 12), 'PK4': (11, 12)}
TIMESPAN = re.compile(r'(how long|how many (minutes|hours)|from)\b[^<]*\b\d{1,2}:\d{2}\b[^<]*\b\d{1,2}:\d{2}', re.I)


def workspace(html):
    """A problem that needs a calculation gets working space (spec: lessons/README.md "Fill the box").
    Elapsed time (from 8:10 to 8:45): an open number line to jump along, above the answer."""
    if 'nline' in html or 'gridpad' in html or '<svg' in html or not TIMESPAN.search(_text(html)): return html
    line = '<div class="nline"><i></i><i></i></div>'
    if '<p class="big">' in html: return html.replace('<p class="big">', line + '<p class="big">', 1)
    return html[:-len('</div>')] + line + '</div>'


def gridify(html, compact=False):
    """Add a grid work space to a cell whose problem is worked out in columns (spec: lessons/README.md "Grid paper").
    Addition and subtraction: 5 squares high, digits + 2 wide. Multiplication and division: sized by muldiv_grid.
    compact (page 1 warm-up and check): one row less (never under 4), beside the calculation when there is room."""
    if 'class="vis"' in html or '<img' in html or '<svg' in html or 'drawbox' in html: return workspace(html)
    md = muldiv_grid(_text(html))
    if md: cols, rows = md
    elif needs_grid(html): cols, rows = grid_digits(html) + 2, 5
    else: return workspace(html)
    base, cap = SQ_GRID.get(GRADE, (6.5, 10))
    if compact: cap *= .85
    sq = max(base, min(cap, (62 if compact else 66) / cols))           # stretch out toward the sides of the cell
    pin = compact and GRADE in ('Grade 4', 'Grade 5')    # Teacher: G4 and G5 squares 8 mm, also on page 1 (3 rows there)
    pad = (f'<div class="gridpad" style="--gc:{cols};--gr:{rows};--grs:{3 if pin else max(4, rows - 1)};--sqx:{sq:.2f}mm'
           f'{f";--sq:{sq:.2f}mm" if pin else ""}"></div>')
    html = html.replace('class="cell', 'class="hasgrid cell', 1)
    if compact:
        m = re.match(r'(<div[^>]*>(?:<span class="(?:num|dtag)">[^<]*</span>)*)(.*)</div>$', html, re.S)
        if m: return f'{m.group(1)}<div class="gwrap">{m.group(2).replace('<div class="gapfill"></div>', '')}{pad}</div></div>'
    if '<div class="gapfill"></div>' in html:
        return html.replace('<div class="gapfill"></div>', pad, 1)
    return html[:-len('</div>')] + pad + '</div>'


# ---------- option A calculation cells (Tim, 24 Nov, Q3): the whole cell is grid paper edge to edge (G4 and G5 8 mm
# squares, bigger for the lower grades), the problem in large type across the top on a white band, and NO answer box:
# the answer is written on the grid. Used for every bare calculation ("57 + 26 =", "8 × 7 =") in the warm-up, the check
# and any problem (calc=True on a problem forces it).
CALC_SQ = {'Grade 5': 8, 'Grade 4': 8, 'Grade 3': 9, 'Grade 2': 9.5, 'Grade 1': 10, 'Kindergarten': 10.5, 'PK4': 11}


def calc_rows(t):
    """grid rows a calculation needs (README "Grid paper"): column add / subtract 5, × and ÷ by the method, facts 3."""
    md = muldiv_grid(t)
    if md: return md[1]
    if CALC_RE.search(t + ' ='): return 5
    return 3


def calc_cell(text, q, num, tag='', cls='', avail=92.5, prompt=''):
    """One option A cell. text: the problem without its box ("57 + 26 ="), or a list of such problems (several bare
    calculations in one cell: each gets its own column of grid paper); avail: the cell width in mm (to size the type).
    prompt: a short instruction above it."""
    H_ = ANS_H.get(GRADE, 15)
    sq = CALC_SQ.get(GRADE, 8)
    texts = text if isinstance(text, list) else [text]
    cap = .45 * H_ if ('wcell' in cls or 'third' in cls) else .62 * H_   # page 1 boxes are small: a slimmer band
    colw = (avail - 3 * (len(texts) - 1)) / len(texts)
    notag = len(texts) == 1 and 'dtag' not in (tag or '') and not prompt   # no strand tag at the right: a narrower band padding
    f = min(cap, min((colw - ((12 if notag else 23) if len(texts) == 1 else 6)) / (max(_em(_text(t)), 2) * 1.25) for t in texts))
    rows = max(calc_rows(_text(t)) for t in texts) + (3 if len(texts) > 1 else 0)
    lines1 = None
    if len(texts) == 1 and f < .4 * H_:                 # a long calculation in a narrow slot: two balanced lines
        t0 = texts[0]
        ops = [m.start() for m in re.finditer(r'\s[+\u2212×÷-]\s', t0)]
        if ops:
            mid = len(t0) / 2; k = min(ops, key=lambda o: abs(o - mid))
            lines1 = [t0[:k].strip(), t0[k:].strip()]
            f = min(cap, (colw - (8 if notag else 14)) / (max(_em(_text(x)) for x in lines1) * 1.15))
    band = f * 1.3 * (2 if lines1 else 1) + 3 + (6 if prompt else 0)
    if prompt: rows += 1                                            # a short command above: one more row keeps the grid share
    if any(re.search(r'\d\s*/\s*\d', _text(t)) for t in texts):   # stacked fractions: a taller band, and more grid under it
        band += f * 1.2; rows += 2
    stars = re.match(r'(<span class="stars">.*?</span>)', tag or '')
    if stars: tag = tag.replace(stars.group(1), '')
    if prompt or stars:                                               # stars sit before the command, after the number
        pr = f'<div class="cpr">{stars.group(1) + " " if stars else ""}{prompt}</div>'; band += 0 if prompt else 6; rows += 0 if prompt else 1
    else: pr = ''
    head = f'<span class="num">{num}</span>{tag}{pr}'
    rows = max(rows, int((band + (4 if len(texts) > 1 else 0)) * 2.6 / sq) + 1)   # the band stays under about 30% of the cell
    if len(texts) == 1:
        cq1 = ''.join(f'<p class="cq" style="font-size:{f:.2f}mm">{t}</p>' for t in (lines1 or texts))
        body = (f'<div class="cband{" ntag" if notag else ""}">{head}{cq1}</div><div class="cgrid"></div>')
    else:
        cols = ''.join(f'<div class="csub"><div class="cband"><p class="cq" style="font-size:{f:.2f}mm">{t}</p></div><div class="cgrid"></div></div>'
                       for t in texts)
        body = f'<div class="cband chead">{head}</div><div class="cmulti">{cols}</div>'
        band += 4
    return (f'<div data-q="{q}" class="cell calcA {cls}" style="--csq:{sq}mm;min-height:calc({band:.1f}mm + {max(3, rows * .8):.1f} * {sq}mm)">'
            f'{body}</div>')


def calc_parts(p):
    """(prompt, problem text or list of texts) when a problem's work is bare calculation(s), else None. The prompt is
    printed small above ("Work it out.", "Use 12 × 3 = 36 to work these out."); each calculation has one answer box,
    at its end, and nothing else is in the work (no picture, no words)."""
    if p.get('calc') is False or p.get('img') or p.get('svg') or p.get('big') or p.get('wide'): return None
    pr, wk = p.get('prompt', ''), p.get('work', '')
    if '<svg' in pr + wk or '<img' in pr + wk: return None
    frames = re.findall(r'<p class="(?:frame|big)">(.*?)</p>', wk, re.S)
    if frames and re.sub(r'<p class="(?:frame|big)">.*?</p>', '', wk, flags=re.S).strip() == '' and \
            all(RH.is_calc({'q': fr}) for fr in frames):
        ts = [RH.calc_text({'q': fr}) for fr in frames]
        return pr, ts if len(ts) > 1 else ts[0]
    if not wk.strip() and RH.is_calc({'q': pr, 'calc': p.get('calc')}):
        return '', RH.calc_text({'q': pr})
    if p.get('calc'):
        return pr, RH.calc_text({'q': wk})
    # "Work out 45 + 23." with only an answer box: the calculation goes in the band, over grid paper
    m = re.search(r'(\d[\d,.]*\s*[+\u2212×÷-]\s*\d[\d,.]*)\s*[.?]?\s*$', _text(pr))
    if m and len(RH.BOXRE.findall(wk)) == 1 and not re.search(r'\w', _text(RH.BOXRE.sub('', wk))) and len(re.findall(r'\d+', _text(pr))) == 2:
        cmd = _text(pr)[:m.start()].strip()
        if len(cmd.split()) <= 4: return cmd, m.group(1).rstrip('.') + ' ='
    return None


# ---------- every cell is a flex column (teacher, 24 Nov): stem at the top, then the picture area grows to fill the cell.
# Loose words and inline tags at the top level of a cell become one block (.qtxt), so a flex column never breaks a
# sentence into one line per word or per <b>.
_INLINE = {'b', 'i', 'em', 'strong', 'sup', 'sub', 'small', 'br', 'u', 'a', 'span'}
_KEEP = re.compile(r'<span class="(?:num|dtag|stars|prompt)\b')
_TAG = re.compile(r'<(/?)([a-zA-Z][\w-]*)\b[^>]*?(/?)>')


def _children(inner):
    """split html into top-level pieces: (kind, html) with kind 'inline' or 'block'."""
    out, i, n = [], 0, len(inner)
    while i < n:
        if inner[i] != '<':
            j = inner.find('<', i); j = n if j < 0 else j
            out.append(('inline', inner[i:j])); i = j; continue
        m = _TAG.match(inner, i)
        if not m: out.append(('inline', inner[i])); i += 1; continue
        name = m.group(2).lower()
        if m.group(1) or m.group(3) or name in ('br', 'img', 'input'):
            out.append(('inline' if name in _INLINE else 'block', m.group(0))); i = m.end(); continue
        depth, j = 0, i                                   # find the matching close tag
        for t in _TAG.finditer(inner, i):
            if t.group(2).lower() != name or t.group(3): continue
            depth += -1 if t.group(1) else 1
            if depth == 0: j = t.end(); break
        else: j = n
        piece = inner[i:j]
        kind = 'keep' if _KEEP.match(piece) else ('inline' if name in _INLINE and 'display:block' not in m.group(0) else 'block')
        out.append((kind, piece)); i = j
    return out


def _tighten(svg):
    """A picture made of nested <svg x y width height> parts with empty margins (a dot array centred in a wide box):
    its viewBox is cut to the parts, so the picture grows to fill its cell instead of the empty margins."""
    head_end = svg.index('>') + 1
    vb = re.search(r'viewBox="([-0-9. ]+)"', svg[:head_end])
    if not vb: return svg
    try: X, Y, W, Hh = [float(v) for v in vb.group(1).split()]
    except ValueError: return svg
    body = svg[head_end:svg.rindex('</svg>')]
    kids, depth, i = [], 0, 0
    for m in re.finditer(r'<(/?)(\w+)\b([^>]*?)(/?)>', body):
        closing, name, attrs, selfc = m.groups()
        if depth == 0 and not closing:
            kids.append((name, attrs))
        if not closing and not selfc: depth += 1
        elif closing: depth -= 1
    if not kids or any(n != 'svg' for n, _ in kids): return svg
    boxes = []
    for _, a in kids:
        g = {k: re.search(r'\b' + k + r'="([-0-9.]+)"', a) for k in ('x', 'y', 'width', 'height')}
        if not g['width'] or not g['height']: return svg
        x0 = float(g['x'].group(1)) if g['x'] else 0; y0 = float(g['y'].group(1)) if g['y'] else 0
        boxes.append((x0, y0, x0 + float(g['width'].group(1)), y0 + float(g['height'].group(1))))
    x0, y0 = min(b[0] for b in boxes), min(b[1] for b in boxes)
    x1, y1 = max(b[2] for b in boxes), max(b[3] for b in boxes)
    if (x1 - x0) > .85 * W and (y1 - y0) > .85 * Hh: return svg
    pad = 4
    nb = f'{x0 - pad:.1f} {y0 - pad:.1f} {x1 - x0 + 2 * pad:.1f} {y1 - y0 + 2 * pad:.1f}'
    head = svg[:head_end].replace(vb.group(0), f'viewBox="{nb}"', 1)
    head = re.sub(r'\swidth="[0-9.]+"', f' width="{x1 - x0 + 2 * pad:.1f}"', head, count=1)
    head = re.sub(r'\sheight="[0-9.]+"', f' height="{y1 - y0 + 2 * pad:.1f}"', head, count=1)
    return head + svg[head_end:]


def _flatten(svg):
    """Nested <svg x y width height viewBox> inside a picture become <g transform=...> (the browser and WeasyPrint then
    size the picture as one drawing). Scale is uniform and centred, like preserveAspectRatio="xMidYMid meet"."""
    head_end = svg.index('>') + 1
    body, tail = svg[head_end:svg.rindex('</svg>')], '</svg>'
    if '<svg' not in body: return svg
    def one(m):
        a = m.group(1)
        g = lambda k, d=None: (lambda r: float(r.group(1)) if r else d)(re.search(r'\b' + k + r'="([-0-9.]+)"', a))
        x, y, w, h = g('x', 0.0), g('y', 0.0), g('width'), g('height')
        vb = re.search(r'viewBox="([-0-9. ,]+)"', a)
        tr = f'translate({x:g},{y:g})'
        if vb and w and h:
            try: vx, vy, vw, vh = [float(v) for v in re.split(r'[ ,]+', vb.group(1).strip())]
            except ValueError: vx = vy = 0; vw, vh = w, h
            sc = min(w / vw, h / vh) if vw and vh else 1
            ox, oy = (w - vw * sc) / 2, (h - vh * sc) / 2
            tr = f'translate({x + ox:g},{y + oy:g}) scale({sc:g}) translate({-vx:g},{-vy:g})'
        keep = re.sub(r'\s(?:x|y|width|height|viewBox|xmlns|preserveAspectRatio)="[^"]*"', '', a)
        return f'<g transform="{tr}"{keep}>'
    body = re.sub(r'<svg\b([^>]*)>', one, body).replace('</svg>', '</g>')
    return svg[:head_end] + body + tail


def flatten_svgs(html):
    out, i = [], 0
    while True:
        j = html.find('<svg', i)
        if j < 0: out.append(html[i:]); break
        o = RH.outer_svg(html[j:])
        if not o: out.append(html[i:]); break
        out.append(html[i:j]); out.append(_flatten(_tighten(o))); i = j + len(o)
    return ''.join(out)


def tighten_svgs(html):
    out, i = [], 0
    while True:
        j = html.find('<svg', i)
        if j < 0: out.append(html[i:]); break
        o = RH.outer_svg(html[j:])
        if not o: out.append(html[i:]); break
        out.append(html[i:j]); out.append(_tighten(o)); i = j + len(o)
    return ''.join(out)


def side_lines(cell):
    """A full-width cell with a picture and 2 or more answer lines: the picture on the left (58%) where it can grow,
    the answer lines in a column beside it (42%). Returns None when the lines would not fit that column at full size."""
    if re.search(r'class="[^"]*\b(mstep|stack|calcA|hasgrid)\b', cell[:300]) or 'class="pw' in cell: return None
    m = re.match(r'(<div\b[^>]*class="[^"]*"[^>]*>)(.*)</div>$', cell, re.S)
    if not m: return None
    parts = _children(m.group(2))
    vis = [i for i, (k, x) in enumerate(parts) if x.startswith('<div class="vis"')]
    lines = [i for i, (k, x) in enumerate(parts) if re.match(r'<p class="(?:frame|big)', x)]
    if len(vis) != 1 or len(lines) < 2 or min(lines) < vis[0]: return None
    rest = [x for i, (k, x) in enumerate(parts) if i not in lines and i != vis[0]]
    if any(re.match(r'<(?:div|p)\b', x) and not re.match(r'<div class="(?:qh|gapfill)', x) for x in rest): return None
    work = ''.join(parts[i][1] for i in lines)
    if any(len(BOXRE_ALL.findall(parts[i][1])) > 1 or 'class="pick"' in parts[i][1] or 'class="ch"' in parts[i][1] for i in lines):
        return None                                            # only simple one-box lines go beside (no choice buttons)
    F0 = ANS_H.get(GRADE, 15) / 1.35
    side, ok = _answers(work, GRADE, 52)                       # (a margin: the column is about 70 mm)
    fs = [float(x) for x in re.findall(r'class="ans[^"]*" style="font-size:(?:calc\()?([0-9.]+)mm', side)]
    if not ok or (fs and min(fs) < .7 * F0): return None
    head = ''.join(x for x in rest if not x.startswith('<div class="gapfill"'))
    return (m.group(1).replace('class="', 'class="sidel ', 1) + head +
            f'<div class="pw pwl">{parts[vis[0]][1]}<div class="pwork">{side}</div></div></div>')


def flexcells(html):
    """wrap the loose inline content at the top level of every problem cell in <div class="qtxt">."""
    out, pos = [], 0
    for m in re.finditer(r'<div\b[^>]*class="[^"]*\bcell\b[^"]*"[^>]*>', html):
        if m.start() < pos: continue
        depth, end = 0, None
        for t in re.finditer(r'<div\b[^>]*>|</div>', html[m.start():]):
            depth += -1 if t.group() == '</div>' else 1
            if depth == 0: end = m.start() + t.start(); break
        if end is None: continue
        inner = html[m.end():end]
        parts, buf, new = _children(inner), [], []
        def flush():
            t = ''.join(buf)
            if t.strip(): new.append(f'<div class="qtxt">{t.strip()}</div>')
            elif t: new.append(t)
            buf.clear()
        for kind, piece in parts:
            if kind == 'inline': buf.append(piece)
            else: flush(); new.append(piece)
        flush()
        out.append(html[pos:m.end()] + ''.join(new)); pos = end
    out.append(html[pos:])
    return ''.join(out)


def _top_spans(s):
    """the top-level <span ...>...</span> elements of s (nested spans kept whole): [(open tag, inner)]."""
    out, i = [], 0
    for m in re.finditer(r'<span\b[^>]*>', s):
        if m.start() < i: continue
        depth, j = 0, m.start()
        for t in re.finditer(r'<span\b[^>]*>|</span>', s[m.start():]):
            depth += -1 if t.group() == '</span>' else 1
            if depth == 0: j = m.start() + t.end(); break
        out.append((m.group(0), s[m.end():j - len('</span>')])); i = j
    return out


AB = 'ABCDEFGHIJKL'


# the choices' type size before --k: .lch is 20pt * --fs (each grade's --fs is in STYLE: body.g1 ... body.gpk)
LCH_FS = {'PK4': 1.5, 'Kindergarten': 1.4, 'Grade 1': 1.3, 'Grade 2': 1.2, 'Grade 3': 1.12}
# the text width (mm) inside a card: the page body is 188 mm, cards in a row have 3 mm gaps and 2.5 mm padding a side
CELL_W = {'full': 183, 'half': 87.5, 'third': 55.5}


def _lch_fit(items, width, lettered=True, cols=1, gap=7, pad=1):
    """Width cap (S3, 10 Dec): the scale (<= 1) that keeps the widest choice on one line inside its card. Choices do
    not wrap (white-space: nowrap), so a long one ("c) half past 10 at night" at G1 size) ran past its card and the
    page margin (16 Extra Practice pages). 1 when it fits (most cards: nothing changes); 0.55 at the least."""
    if not width: return 1
    f = 20 * 25.4 / 72 * LCH_FS.get(GRADE, 1)
    room = (width - pad - gap * (cols - 1)) / cols
    need = max((_em(_text(x)) + (2.1 * .575 + .55 if lettered else 0)) * 1.05 for x in items) * f
    return max(.55, min(1, room / need)) if need else 1


def _lch_style(k):
    return f'font-size:calc(20pt * var(--fs) * var(--k) * {k:.3f})' if k < 1 else ''


def _lettered(p_inner, bottom, width=None):
    """a choice list (p.choices) as lettered choices (Tim, 4 Dec; handoff/mockups/stacking/option-5): numbers and words
    bare beside a blue letter circle (A, B, C, D); a picture choice keeps its box and gets a lettered bubble beside it
    (option 4). bottom: the choices end the card, so they sit at its bottom and leave work room above them.
    width: the card's text width in mm (CELL_W): a list too wide for it gets a smaller type size (_lch_fit)."""
    items = [x for t, x in _top_spans(p_inner) if re.search(r'class="(?:ch|pick)\b', t)]
    if not items: return None
    # the blue ring is the letter: a letter typed in the words goes ("C  c) 3 tenths" -> "C  3 tenths"; print audit, 23 Dec)
    bare = [re.sub(r'^((?:<[^>]+>)*)\(?([A-Ha-h])[.)](?:\s|&nbsp;)*(?=\S)', lambda m, L=AB[k]: m.group(1) if m.group(2).upper() == L else m.group(0), x) for k, x in enumerate(items)]
    if not bottom:
        # in the middle of a problem ("41 is [less than] [greater than] 38", "Circle <, > or ="): the choices ARE the
        # question, so they are circled in place, bare and big, with no letters (DESIGN_RULES 2, Tim, 4 Dec)
        pic = any('<svg' in x or '<img' in x for x in items)
        st = '' if pic else _lch_style(_lch_fit(items, width, lettered=False, pad=0))
        return (f'<div class="lch mid inplace"' + (f' style="{st}"' if st else '') + '>'
                + ''.join(f'<span class="lc"><span class="v">{x}</span></span>' for x in items) + '</div>')
    pic = any('<svg' in x or '<img' in x for x in items)
    n = len(items)
    longest = max(len(_text(x)) for x in items)
    if pic: cols = n                                                    # pictures side by side
    elif not bottom: cols = n                                           # in the middle of a problem: one row
    else: cols = 1 if n <= 4 else 2 if n <= 8 and longest <= 7 or n <= 4 else 3 if longest <= 3 else 2
    rows = -(-n // cols)
    items = bare
    cells = ''.join(f'<span class="lc"><span class="L">{AB[k]}</span><span class="v">{x}</span></span>' for k, x in enumerate(items))
    cls = 'lch' + (' pic' if pic else '') + (' bot' if bottom else ' mid') + (f' cols{cols}' if bottom and not pic else '')
    st = '' if pic else _lch_style(_lch_fit(items, width, cols=cols))
    # S15: 2 or 3 columns get fixed column tracks (letter + widest choice, in em); with auto tracks WeasyPrint sized each
    # column from its first choice, so a wider choice below it ran into the next column (g4-common-multiples p4: "10" over "E")
    cw = max((_em(_text(x)) for x in items), default=1) + 2.1 * .575 + .55
    gc = f';grid-template-columns:repeat({cols}, {cw * 1.05:.2f}em)' if cols > 1 else ''
    sty = f' style="grid-template-rows:repeat({rows}, auto){gc}{";" + st if st else ""}"' if bottom and not pic else ''
    return f'<div class="{cls}"{sty}>{cells}</div>'


def lettered_choices(html):
    """every choice list in the problem cells of a block, lettered (see _lettered). A list at the end of its card moves
    to the bottom of the card (the card's gap fill goes above it, as work room)."""
    out, pos = [], 0
    for m in re.finditer(r'<div\b[^>]*class="[^"]*\bcell\b[^"]*"[^>]*>', html):
        if m.start() < pos: continue
        depth, end = 0, None
        for t in re.finditer(r'<div\b[^>]*>|</div>', html[m.start():]):
            depth += -1 if t.group() == '</div>' else 1
            if depth == 0: end = m.start() + t.start(); break
        if end is None: continue
        inner = html[m.end():end]
        if 'class="choices' not in inner:
            out.append(html[pos:end]); pos = end; continue
        open_ = m.group(0)
        kls = re.search(r'class="([^"]*)"', open_).group(1).split()
        width = CELL_W['full' if 'full' in kls else 'third' if 'third' in kls else 'half']
        def one(c):
            rest = inner[c.end():]
            bottom = not re.sub(r'<div class="gapfill"></div>|</div>|\s', '', rest)
            new = _lettered(c.group(1), bottom, width)
            if new is None: return c.group(0)
            return ('<div class="gapfill"></div>' + new) if bottom else new
        inner2 = re.sub(r'<p class="choices[^"]*">((?:(?!</p>).)*)</p>', one, inner, flags=re.S)
        if 'lch' in inner2 and 'bot' in re.findall(r'<div class="lch[^"]*"', inner2)[-1]:
            # the gap fill after the choices goes (it is now above them); the card becomes a column with the choices at its foot
            last = inner2.rfind('<div class="lch')
            inner2 = inner2[:last] + inner2[last:].replace('<div class="gapfill"></div>', '')
            open_ = open_.replace('class="', 'class="chbot ', 1)
        out.append(html[pos:m.start()] + open_ + inner2); pos = end
    out.append(html[pos:])
    return ''.join(out)


def _head(html):
    """Keep the number badge, stars and question on one line (cells are flex columns). The question ends at its own
    </span>: a fraction or mixed number in it has spans inside, and the words after it belong to the same line."""
    m = HEADRE.search(html)
    if not m: return html
    depth = 0
    for t in re.finditer(r'<(/?)span\b[^>]*>', html[m.start(2):]):
        depth += -1 if t.group(1) else 1
        if not depth:
            end, close = m.start(2) + t.end(), m.start(2) + t.start()
            p = re.search(r'<(?:p|div|svg)\b', html[m.start(2):close])      # an answer line written in the question goes under it
            cut = m.start(2) + p.start() if p else close
            return f'{html[:m.start()]}<div class="qh">{html[m.start():cut]}</span></div>{html[cut:close]}{html[end:]}'
    return html


BOXRE_ALL = re.compile(r'<span class="box[^"]*"[^>]*></span>')
MSTEP_RE = re.compile(r"\b(find the change|change\b|altogether|in all|in total|left over|how many (?:more|left)|each|total)\b", re.I)


def is_multistep(p):
    if p.get('lc'): return False                           # a challenge problem: fit_lines.js gives it its room
    """A problem that needs room to work (teacher, 24 Nov): flagged multistep=True (or work=True), or a word problem
    with 3 or more numbers, or 2 or more numbers and words such as "find the change", "altogether", "how many more"."""
    if p.get('multistep') is not None: return bool(p['multistep'])
    if p.get('work') is True or p.get('work_grid'): return True
    if p.get('calc'): return False
    raw = ' '.join(str(p.get(k, '') or '') for k in ('q', 'prompt', 'work'))
    if 'drawbox' in raw or 'gridpad' in raw or 'class="ch"' in raw or 'class="pick"' in raw or 'choices' in raw: return False
    raw = re.sub(r'<svg\b.*?</svg>', ' ', raw, flags=re.S)
    t = _text(re.sub(r'<span class="box[^"]*"[^>]*></span>', ' ', raw))
    stem = _text(re.sub(r'<svg\b.*?</svg>', ' ', str(p.get('prompt') or p.get('q') or ''), flags=re.S))
    words = re.findall(r'[A-Za-z]{2,}', stem)
    nums = re.findall(r'(?<![\w./])\d[\d,.]*(?![\w/])', stem)
    story = len(re.findall(r'[.?!](?:\s|$)', stem)) >= 2 and re.search(r'\b(how (?:many|much|far|long)|find|is that|who|what is the)\b', stem, re.I)
    if len(words) < 8 or not story: return False
    return len(nums) >= 3 and bool(MSTEP_RE.search(stem)) or len(nums) >= 4


MSTEP_COMPACT = False      # set by build_html: True = the compact variant (problem on top, grid below) to keep page caps


def with_workspace(cell, avail=66):
    """The problem (stem and answer) on the left (about 40%), grid paper on the right (about 60%) to the cell edges.
    Compact (when the side-by-side layout would push the sheet past its page cap): the problem on top, grid below it
    filling the cell (the cell keeps its normal width)."""
    m = re.match(r'(<div\b[^>]*class=")([^"]*)("[^>]*>)(.*)</div>$', cell, re.S)
    if not m: return cell
    _side, side_ok = _answers(m.group(4), GRADE, avail)      # the answer lines must fit the 40% side at full size, else stack them
    F0 = ANS_H.get(GRADE, 15) / 1.35
    _fs = [float(x) for x in re.findall(r'class="ans[^"]*" style="font-size:(?:calc\()?([0-9.]+)mm', _side)]
    if _fs and min(_fs) < .7 * F0: side_ok = False             # never shrink the problem's type to fit the side
    if MSTEP_COMPACT or not side_ok:
        sq = CALC_SQ.get(GRADE, 8)
        inner = re.sub(r'<div class="gridpad"[^>]*></div>', '', m.group(4)).replace('<div class="gapfill"></div>', '')
        cls = re.sub(r'\s+', ' ', ('hasgrid ' + m.group(2).replace('hasgrid', '').replace(' full', '')).strip())
        pad = f'<div class="gridpad" style="--gc:8;--gr:4;--grs:3;--sqx:{sq}mm;--sq:{sq}mm"></div>'
        return f'{m.group(1)}{cls}{m.group(3)}{inner}{pad}</div>'
    inner = _answers(m.group(4), GRADE, avail)[0]
    cls = re.sub(r'\s+', ' ', m.group(2).replace('hasgrid', '') + ' full mstep').strip()
    inner = inner.replace('<div class="gapfill"></div>', '')
    inner = re.sub(r'<div class="gridpad"[^>]*></div>', '', inner)
    sq = CALC_SQ.get(GRADE, 8)
    return (f'{m.group(1)}{cls}{m.group(3)}<div class="mleft">{inner}</div>'
            f'<div class="mgrid" style="--csq:{sq}mm;min-height:{5 * sq}mm"></div></div>')


def _cell(p, n, cls='', stars=None):
    p = annotate_answers(p)
    wa = str(p.get('a') or '')
    expr = bool(re.search(r'(?<![A-Za-z])\d*[a-z](?![A-Za-z])', wa) and not re.search(r'[A-Za-z]{2,}', wa)
                and re.search(r'[+\u2212×÷=-]|\d[a-z]\b', wa))          # an algebraic expression such as "2x + 3"
    if isinstance(p.get('work'), str) and (expr or (re.search(r'[A-Za-z]{3,}', wa) and not re.search(r'\d', wa))) and len(BOXRE_ALL.findall(p['work'])) == 1:
        words = [w for w in re.split(r'[,;/·]|\band\b|\bor\b', wa) if w.strip()]
        alen = max(len(w.strip()) for w in words) if words else len(wa)       # (not `n`: that is the problem number)
        if expr: alen = len(wa.strip())
        p = dict(p, work=re.sub(r'<span class="box( sm)?"></span>', lambda m: f'<span class="box{m.group(1) or ""}" data-aw="{min(alen, 14)}"></span>', p['work']))
    ms = is_multistep(p)                                   # (before work=True is cleared: it is the multi-step flag)
    if p.get('work') is True: p = dict(p, work='', multistep=True)
    if ms:
        st = f'<span class="stars">{"★" * stars}</span>' if stars else ''
        body = _head(RS.cell(dict(p, wide=False, multistep=None), n, cls, stars))
        return with_workspace(body)
    if isinstance(p.get('work'), str) and p.get('work') and p.get('a'): p = dict(p, work=RH.frac_box(p['work'], p['a']))   # fraction: box over box
    # a picture and its sentence in one cell (teacher, 24 Nov): STACKED, picture full width on top and scaled up, the
    # sentence below in the grade's large type. Side by side only when the cell is wide and the sentence stays large.
    wk = p.get('work', '')
    pic = None
    if p.get('wide') and p.get('img'): pic, rest = RS.visual(p), wk
    elif p.get('wide') and wk.startswith('<div class="vis">') and 'class="box' in wk:
        o = RH.outer_svg(wk)
        if o and wk.startswith(f'<div class="vis">{o}</div>'):
            pic, rest = f'<div class="vis">{o}</div>', wk[len(f'<div class="vis">{o}</div>'):]
            if p.get('svg') or p.get('img'): pic = RS.visual(p) + pic        # keep the problem's own picture too
    if pic is not None:
        st = f'<span class="stars">{"★" * stars}</span>' if stars else ''
        head = f'<div class="qh"><span class="num">{n}</span>{st}<span class="prompt">{p["prompt"]}</span></div>'
        F = ANS_H.get(GRADE, 15) / 1.35
        side, ok = _answers(rest, GRADE, 70) if 'class="box' in rest else (rest, True)
        fs = [float(x) for x in re.findall(r'class="ans[^"]*" style="font-size:(?:calc\()?([0-9.]+)mm', side)]
        if 'class="box' in rest and ok and fs and min(fs) >= .95 * F and 'u wd"' not in side and pic.count('<svg') + pic.count('<img') <= 1:
            return f'<div class="cell {cls} full">{head}<div class="pw">{pic}<div class="pwork">{side}</div></div></div>'
        if 'ex' in cls.split() and 'class="box' in rest:       # exit ticket: keep it within half a page (picture beside)
            for av, pwc in ((96, 'pw pwr'), (108, 'pw pwx')):
                side, ok = _answers(rest, GRADE, av)
                fs = [float(x) for x in re.findall(r'class="ans[^"]*" style="font-size:(?:calc\()?([0-9.]+)mm', side)]
                if ok and fs and min(fs) >= .7 * F:
                    return f'<div class="cell {cls} full">{head}<div class="{pwc}">{pic}<div class="pwork">{side}</div></div></div>'
        below = _answers(rest, GRADE, 164)[0] if 'class="box' in rest else rest
        if pic.count('<svg') + pic.count('<img') > 1 and pic.count('<div class="vis">') > 1:   # two pictures: side by side, the line under
            pic2 = pic.replace('<div class="vis">', '<div class="vis" style="max-width:84mm;overflow:hidden">')
            return f'<div class="cell {cls} full stack">{head}<div class="pw">{pic2}</div><div class="pwork">{below}</div></div>'
        return f'<div class="cell {cls} full stack">{head}{pic}<div class="pwork">{below}</div></div>'
    cp = calc_parts(p)
    if cp:
        st = f'<span class="stars">{"★" * stars}</span>' if stars else ''
        multi = isinstance(cp[1], list)
        return calc_cell(cp[1], '', n, st, cls + (' full' if multi else ''), avail=176 if 'full' in cls or multi else 92.5, prompt=cp[0]).replace('data-q="" ', '')
    html = _head(RS.cell(p, n, cls, stars))
    if 'class="vis"' not in html and 'drawbox' not in html:   # text-only problems get a growing work space
        html = html[:-len('</div>')] + '<div class="gapfill"></div></div>'
    return gridify(html)


def _talk(html, p):
    """We Do 1 with its Talk first question (talk_first.py)"""
    t = p.get('talk')
    if not t: return html
    import talk_first as TF
    return TF.cell_talk(html, t['slug'], t, TF.words_of(t['slug']), not re.match(r'pk-|k-', t['slug']))


def _tag(html, key):
    """mark a problem cell so the player can find it on the printed page (guide follows the sheet)."""
    return re.sub(r'<div class="((?:hasgrid )?cell)', lambda m: f'<div data-q="{key}" class="{m.group(1)}', html, count=1)


def _cap_minh(html, maxw=80):
    """A picture's min-height from its def never makes it wider than a half cell (maxw mm): a wide picture with a
    tall minimum would push past its cell edge."""
    def one(m):
        tag = m.group(0)
        mh = re.search(r'min-height:\s*([0-9.]+)mm', tag); vb = re.search(r'viewBox="[-0-9.]+ [-0-9.]+ ([0-9.]+) ([0-9.]+)"', tag)
        if not mh or not vb or float(vb.group(2)) <= 0: return tag
        ar = float(vb.group(1)) / float(vb.group(2))
        if float(mh.group(1)) * ar <= maxw: return tag
        return tag.replace(mh.group(0), f'min-height:{maxw / ar:.1f}mm', 1)
    return re.sub(r'<svg\b[^>]*min-height:[^>]*>', one, html)


def _paper_minh(html):
    """data-paper-minh="mm" (defs/_pic_size, g2-sheet-pictures 5 Dec): a minimum height for the student sheet only,
    so the slides, cards and group views that use the same picture keep their own sizes."""
    if 'data-paper-minh' not in html: return html
    def one(m):
        tag = re.sub(r'\sdata-paper-minh="[0-9.]+"', '', m.group(0), count=1); mh = f'min-height:{m.group(1)}mm;'
        if re.search(r'\sstyle="', tag): return re.sub(r'\sstyle="', f' style="{mh}', tag, count=1)
        return tag.replace('<svg', f'<svg style="{mh}"', 1)
    return re.sub(r'<svg\b[^>]*?data-paper-minh="([0-9.]+)"[^>]*>', one, html)


def _cap_minh_cells(html):
    """_cap_minh, but a picture marked data-fullw (defs/_pic_size.focus_on_paper, g2-sheet-pictures 5 Dec) in a
    full-width cell keeps its min-height up to 170 mm wide, so a ruler, line plot or pair of pitchers the def asks to print
    large is not cut back to a half cell's width. Every other picture is capped as before."""
    if 'data-fullw' not in html: return _cap_minh(html)
    cuts = [m.start() for m in re.finditer(r'<div (?:data-q="[^"]*" )?class="(?:[a-z]+ )*cell\b', html)]
    if not cuts: return _cap_minh(html)
    out = [_cap_minh(html[:cuts[0]])]
    for a, b in zip(cuts, cuts[1:] + [len(html)]):
        c = html[a:b]
        if not re.match(r'<div[^>]*class="[^"]*\bfull\b', c): out.append(_cap_minh(c)); continue
        parts = re.split(r'(<svg\b[^>]*>)', c)                # marked pictures 170 mm, the rest 80 mm
        out.append(''.join(_cap_minh(s, 170 if s.startswith('<svg') and 'data-fullw' in s else 80) for s in parts))
    return ''.join(out)


def build_html(L, youdo=None, extra=None, wedo=None, exits=None, exit_small=False, mstep_compact=False):
    """youdo: indexes of the You Do problems kept on the main sheet (default all; numbered 1, 2, 3 ... in order).
    extra: indexes of the You Do problems for the "Extra Practice" sheet: that sheet holds only them (numbered 1, 2 ...),
    with the same header, boxes and grid paper. An extra item may also be a pair (kind, index) with kind 'wedo',
    'youdo' or 'exit' (a We Do or exit problem that did not fit on the main sheet).
    wedo / exits: indexes of the We Do / exit problems kept on the main sheet (default all).
    exit_small: the exit ticket a little smaller (Tim, Q6: when it is taller than half a page)."""
    global GRADE, MSTEP_COMPACT
    GRADE = L.get('grade', ''); MSTEP_COMPACT = mstep_compact
    s = STYLE
    css = RS.css(s)
    css = re.sub(r'@page\s*\{.*?\}\s*\}', '', css, flags=re.S)            # drop the weasyprint page rules
    head = (f'<div class="hdr"><div>Name: <span style="width:78mm">&nbsp;</span></div><div>Date: <span style="width:34mm">&nbsp;</span></div></div>'
            f'<div class="title">{RH.stack_fracs(L["title"])}{": Extra Practice" if extra is not None and not L.get("review") else ""}<small>{L["grade"]}</small></div>')
    foot = f'<span>{" · ".join(x for x in (L.get("grade", ""), L.get("wrm", ""), L.get("ccss", "")) if x and x.strip())}</span>'
    B_ = []                                                                 # blocks, in order
    def blk(inner, cls='', grow=False, newpage=False):
        inner = _num_space(inner, L.get('grade'), *((0.8, 55) if cls == 'p1' else (1, 180)))
        inner = RH.stack_fracs(flatten_svgs(flexcells(inner)))                # teacher: fractions are always stacked, never "4/6"
        inner = lettered_choices(inner)                                       # Tim, 4 Dec: lettered choices (A, B, C)
        inner = left_boxes(inner, L.get('grade'))                             # no number answer left in one wide box
        inner = _AB.given_points(inner)                                       # given decimals: a bold point
        inner = _cap_minh_cells(_paper_minh(inner))
        B_.append(f'<div class="blk {cls}{" grow" if grow else ""}"{" data-newpage=\"1\"" if newpage else ""}>{inner}</div>')
    G_ = L.get('grade')
    def rows(cells, per=2, cls=''):
        out, pend = [], []
        for c in cells:
            c = flatten_svgs(c)                             # nested pictures are sized as one drawing
            half, fits = _answers(c, G_, 84)
            if not L.get('review_half') and not FULL.match(c) and (not fits or _needs_full(_num_space(c, G_), G_)):
                c = re.sub(r'class="((?:hasgrid )?)cell\b', r'class="\1cell full', c, count=1)
            if FULL.match(c):
                if pend: out.append(pend); pend = []
                sl = side_lines(c)                          # a picture with 2+ answer lines: lines in a column beside it
                out.append([_num_space(sl if sl else _answers(c, G_, 164)[0], G_, avail=100 if sl else 172, hmax=64)])
            else:
                pend.append(_num_space(half, G_, avail=84, hmax=60))
                if len(pend) == per: out.append(pend); pend = []
        if pend: out.append(pend)
        return [f'<div class="row {cls}">{"".join(r)}</div>' for r in out]
    if extra is not None:                                                    # the Extra Practice sheet: moved problems only
        items = [('youdo', x) if isinstance(x, int) else tuple(x) for x in extra]
        def xcell(n, kind, i):
            p = L[kind][i]
            if L.get('review_half'): p = dict(p, wide=False)      # a review sheet that ran past 2 pages: 2 problems in a row
            c = _plain(p, n + 1) if p.get('big') else _cell(p, n + 1, 'youdo', p.get('stars') if kind == 'youdo' and not L.get('review') else None)
            return _tag(c, f'{kind}-{i}')
        rs = rows([xcell(n, k, i) for n, (k, i) in enumerate(items)])
        if L.get('review'):                                 # a mixed review day: 1 to 4 together, then 5 to 8 alone
            nw = len(L['wedo'])
            for sec, name, hint, part in (('wedo', 'We Do', f'Do 1 to {nw} together.', items[:nw]), ('youdo', 'You Do', f'Now do {nw + 1} to {len(items)} on your own.', items[nw:])):
                ps = rows([xcell(n + (nw if sec == 'youdo' else 0), k, i) for n, (k, i) in enumerate(part)])
                blk(f'<div class="bar sec-{sec}">{name}<span class="hint">{hint}</span></div>' + ps[0], grow=True, newpage=sec == 'youdo')
                for r in ps[1:]: blk(r, grow=True)
        elif rs:
            blk('<div class="bar sec-youdo">Extra Practice<span class="hint">More practice. Start at the top. Go as far as you can.</span></div>' + rs[0], grow=True)
            for r in rs[1:]: blk(r, grow=True)
    else: _main(L, blk, rows, G_, youdo, wedo, exits, exit_small)
    pk = L.get('grade') == 'PK4'; pk_css = GRADE_CSS + (PK_CSS if pk else '') + RH.FRAC_CSS + FRAC_SHEET_CSS
    pk_cls = f' class="{"pk " if pk else ""}{"fillg " if G_ in FILL_GRADES else ""}{GRADE_SCALE.get(L.get("grade"), "g4")}"'
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{css}{LAYOUT_CSS}{pk_css}</style>{CS.TAG}</head><body{pk_cls}>'
            f'<template id="headTpl">{head}</template><template id="footTpl">{foot}</template>'
            f'<div id="pages"></div><div id="pool">{"".join(B_)}</div><script>{PAGINATE_JS}</script></body></html>')


FRAC_SHEET_CSS = (".sfrac.fbox > .fn .box, .sfrac.fbox > .fd .box { margin: 0.4mm 0; }"
                  " p.ans .sfrac { vertical-align: middle; } .sfrac .box { display: inline-block; }"
                  # the denominator's glyph box (Andika's tall ascent + descent) hangs about 0.28em below its 1.05 line:
                  # pad it so the fraction's own box holds it and it never crosses the bottom edge of its cell
                  " .cell:not(.calcA) .sfrac > .fd { padding-bottom: 0.2em; }")
# Tim, 4 Dec: digit strips print as ONE joined box with dashed dividers (answer_boxes.py). Every renderer puts
# FRAC_SHEET_CSS in its page style, so the joined-box style rides along here.
import answer_boxes as _AB
FRAC_SHEET_CSS += _AB.JOINED_CSS + _AB.POINT_CSS
FULL = re.compile(r'<div (?:data-q="[^"]*" )?class="(?:hasgrid )?cell[^"]*\bfull\b')


def _plain(p, n):
    cls = 'cell full' if p.get('wide') else 'cell'
    work = p.get('work') or (f'<div class="bigline">{H.escape(p["big"])}</div>' if p.get('big') else '')
    return f'<div class="{cls}"><div class="qh"><span class="num">{n}</span><span class="prompt">{p["prompt"]}</span></div><div class="gapfill"></div>{work}<div class="gapfill"></div></div>'


def _main(L, blk, rows, G_, youdo=None, wedo=None, exits=None, exit_small=False):
    # Warm-up and Check boxes get their answers too (data-an), so they print as digit boxes like every other answer
    L = dict(L, prereq=[annotate_answers(p) for p in L['prereq']])
    # Tim, 4 Dec: Check problems are numbered on from the Warm-up (5, 6, 7), so their choices can be lettered A, B, C
    NW = len(RH.warm4(L))
    def CHKN(i): return str(NW + 1 + i)
    # ---- page 1: I can, warm-up, check (always one page)
    ican = L['ican'][6:] if L['ican'].startswith('I can ') else L['ican']
    # warm-up (Tim, 24 Nov, Q1 and Q2): ONE set of 4 large boxes in a 2 x 2 grid (about 90 x 65 mm), 1 and 2 easier,
    # 3 and 4 harder; a box takes the whole row only when its picture needs it. Bare calculations are option A cells.
    wc = []
    for i, w in enumerate(RH.warm4(L)):
        w = annotate_answers(w)
        tag = f'<span class="dtag">{w.get("strand", "")}</span>'
        if w['calc']:
            wc.append(calc_cell(RH.calc_text(w), f'warm-{i}', str(i + 1), tag, 'wcell', avail=92.5))
            continue
        if is_multistep(w):
            wc.append(with_workspace(f'<div data-q="warm-{i}" class="cell wcell{"" if MSTEP_COMPACT else " full"}"><span class="num">{i + 1}</span>{tag}{_vis(_pull(RH.frac_box(w["q"], w.get("a"))))}</div>', 70))
            continue
        c = f'<div data-q="warm-{i}" class="cell wcell"><span class="num">{i + 1}</span>{tag}{_vis(_pull(RH.frac_box(w["q"], w.get("a"))))}</div>'
        c, fits = _answers(gridify(c), G_, 84, .72, True)
        # PK4 (2-page sheet): warm-ups stay 2 per row, so page 1 keeps the Check with big pictures (Ana, 11 Dec)
        if L.get('grade') != 'PK4' and _half_too_small(c, G_):   # Tim, Q2: a whole row only when the picture needs it
            c = re.sub(r'class="((?:hasgrid )?)cell\b', r'class="\1cell full', c, count=1)
            c = _answers(gridify(f'<div data-q="warm-{i}" class="cell wcell full"><span class="num">{i + 1}</span>{tag}{_vis(_pull(w["q"]))}</div>'), G_, 176, .72, True)[0]
            wc.append(_num_space(c, G_, avail=176, hmax=48))
        else: wc.append(_num_space(c, G_, avail=86, hmax=48))
    wrows, pend = [], []
    for c in wc:
        if FULL.match(c) or ' wcell full' in c[:120]:
            if pend: wrows.append(pend); pend = []
            wrows.append([c])
        else:
            pend.append(c)
            if len(pend) == 2: wrows.append(pend); pend = []
    if pend: wrows.append(pend)
    warm_cells = [f'<div class="row warmrow w4">{"".join(r)}</div>' for r in wrows]
    def chk(i, p):
        if RH.is_calc(p):
            nck = len(L['prereq']) - (FULL_CHK >= 0); frac = 1 / (nck + len(WIDES))   # (a full-row check leaves the others its row)
            c = calc_cell(RH.calc_text(p), f'pre-{i}', CHKN(i), '', 'third narrow' if WIDES else 'third', avail=(182 - 3 * (nck - 1)) * frac)
            if WIDES: c = c.replace('class="cell calcA', f'style="width:calc((100% - {3 * (nck - 1)}mm) * {frac:.4f}) !important" class="cell calcA', 1)
            return c
        q = _vis(_pull(RH.frac_box(p['q'], p.get('a'))))
        wide = i in WIDES
        q = _cap_minh(q, ((182 - 3 * (len(L['prereq']) - 1)) * (2 if wide else 1) / (len(L['prereq']) + len(WIDES))) - 8)
        narrow = bool(WIDES) and not wide
        # the real share of the row (a wide check takes 2 shares): its picture and answer line are sized to it
        nck = len(L['prereq']) - (FULL_CHK >= 0); shares = nck + len(WIDES)
        frac = (2 if wide else 1) / shares
        wmm = (182 - 3 * (nck - 1)) * frac
        sty = f' style="width:calc((100% - {3 * (nck - 1)}mm) * {frac:.4f}) !important"' if WIDES else ''
        return _num_space(_answers(gridify(f'<div data-q="pre-{i}" class="cell third{" wide2" if wide else ""}{" narrow" if narrow else ""}{" vcell" if 'class="vis"' in q else ""}"{sty}><span class="num">{CHKN(i)}</span>{q}</div>', True), G_, wmm - 8, floor=True)[0], G_, avail=wmm - 6, hmax=22)
    if G_ in FILL_GRADES:                   # a check line that will not fit a third takes two thirds (one cell a row)
        _w = [not RH.is_calc(p) and not _answers(f'<div class="cell">{_vis(_pull(p["q"]))}</div>', G_, 48)[1] for p in L['prereq']]
        WIDE_CHK = _w.index(True) if True in _w else -1
    else: WIDE_CHK = -1
    # a check line that will not fit even two thirds (landscape boxes, Tim Q4) takes the whole width in a row of its own
    FULL_CHK = -1
    if WIDE_CHK >= 0:
        _f78 = [w and not _answers(f'<div class="cell">{_vis(_pull(p["q"]))}</div>', G_, 78)[1] for w, p in zip(_w, L['prereq'])]
        if True in _f78: FULL_CHK, WIDE_CHK = _f78.index(True), -1      # the check that needs the most room takes a row
        elif sum(_w) >= 2: FULL_CHK, WIDE_CHK = WIDE_CHK, -1           # (two checks too wide for a third: the first takes a row, the others share halves)
    def _track(p): return G_ in FILL_GRADES and any(_is_track(m.group(0)) for m in re.finditer(r'<svg\b.*?</svg>', _vis(_pull(p['q'])), re.S))
    WIDES = {i for i, p in enumerate(L['prereq']) if (i == WIDE_CHK or _track(p)) and i != FULL_CHK}
    if FULL_CHK >= 0: WIDES = set()                     # the other two share their row in halves
    if WIDES and FULL_CHK < 0 and any(RH.is_calc(p) for i, p in enumerate(L['prereq']) if i not in WIDES):
        FULL_CHK = min(WIDES); WIDES = set()          # a calculation never gets a narrow quarter slot: the wide one takes a row
    if WIDES and FULL_CHK < 0:                     # the other checks must fit a quarter of the row, else the wide one gets a row of its own
        if len(WIDES) > 1 or not all(RH.is_calc(p) or _answers(f'<div class="cell">{_vis(_pull(p["q"]))}</div>', G_, 32)[1]
                                     for i, p in enumerate(L['prereq']) if i not in WIDES):
            FULL_CHK = min(WIDES); WIDES = set()
    if FULL_CHK >= 0:
        p0 = L['prereq'][FULL_CHK]; q0 = _vis(_pull(p0['q']))
        top = _num_space(_answers(f'<div data-q="pre-{FULL_CHK}" class="cell third full{" vcell" if 'class="vis"' in q0 else ""}"><span class="num">{CHKN(FULL_CHK)}</span>{q0}</div>', G_, 170, floor=True)[0], G_, avail=172, hmax=22)
        # S15: the checks keep their reading order (5, 6, 7): the checks before the full-row one, its row, then the rest
        # (it went on top before, so "6" printed above "5" on g5-read-and-write-numbers-to-10000000)
        pre = ''.join(chk(i, p) for i, p in enumerate(L['prereq']) if i < FULL_CHK)
        post = ''.join(chk(i, p) for i, p in enumerate(L['prereq']) if i > FULL_CHK)
        checkrows = ''.join(f'<div class="row checkrow">{r}</div>' for r in (pre, top, post) if r)
    else:
        checkrows = f'<div class="row checkrow">{"".join(chk(i, p) for i, p in enumerate(L["prereq"]))}</div>'
    blk(f'<div class="ican">I can: {ican}</div><div class="bar sec-warmup">Warm-up<span class="hint">{"Do 1. Then try 2." if len(wc) <= 2 else "Do 1 and 2. Then try 3 and 4."}</span></div>'
        + ''.join(warm_cells) +
        f'<div class="bar sec-check">Check: what do I already know?</div>{checkrows}', 'p1', grow=True)
    skip = set(L.get('sheet_skip', ()))                                    # PK4: class-activity parts stay on the slides only
    # ---- Learn (stays with the support strip)
    I = L['intro']
    # Arabic key words (Tim, Q10): Arabic script and an English-letter transliteration under each word, key words only
    chips = ''.join(f'<span class="chip"><b>{k["w"]}</b> = {k["m"]}'
                    + (f'<span class="arw"><span class="ar" lang="ar" dir="rtl">{k["ar"]}</span> <i>({k["tr"]})</i></span>' if k['ar'] else '')
                    + '</span>' for k in RH.key_words(L))
    if 'learn' not in skip: blk(f'<div class="remember keep" data-q="learn"><div class="words">{chips}<div class="rule">Rule: {I["rule"]}</div>'
        f'<div class="stem">Say it: “{I["stem"]}”</div></div></div>' + L.get('support_p2', ''), newpage=True)
    # ---- I Do / We Do / You Do: the bar travels with the first row of its section
    def section(bar, cells, per=2, newpage=False):
        if not cells: return                                               # (every I Do on the slides only)
        rs = rows(cells, per)
        blk(bar + rs[0], grow=True, newpage=newpage)
        for r in rs[1:]: blk(r, grow=True)
    def plain(p, n):
        cls = 'cell full' if p.get('wide') else 'cell'
        work = p.get('work') or (f'<div class="bigline">{H.escape(p["big"])}</div>' if p.get('big') else '')
        return f'<div class="{cls}"><div class="qh"><span class="num">{n}</span><span class="prompt">{p["prompt"]}</span></div><div class="gapfill"></div>{work}<div class="gapfill"></div></div>'
    if 'ido' not in skip: section('<div class="bar sec-ido">I Do<span class="hint">Watch. Then write it with me.</span></div>',
            [_tag(_cell(p, n + 1) if not p.get('big') else plain(p, n + 1), f'ido-{i}')     # sheet=False: an I Do on the slides only (page caps)
             for n, (i, p) in enumerate([(i, p) for i, p in enumerate(L['ido']) if p.get('sheet', True) is not False])])
    if 'wedo' not in skip: section('<div class="bar sec-wedo">We Do<span class="hint">Work with your partner.</span></div>',
            [_tag(_talk(_cell(L['wedo'][i], n + 1) if not L['wedo'][i].get('big') else plain(L['wedo'][i], n + 1), L['wedo'][i]), f'wedo-{i}')
             for n, i in enumerate(range(len(L['wedo'])) if wedo is None else wedo)])
    ys = L['youdo']
    keep = list(range(len(ys))) if youdo is None else list(youdo)
    section('<div class="bar sec-youdo">You Do<span class="hint">★ start here &nbsp; ★★ next &nbsp; ★★★ challenge</span></div>' + L.get('support_p3', ''),
            [_tag(_cell(ys[i], n + 1, 'youdo', ys[i].get('stars', 1)), f'youdo-{i}') for n, i in enumerate(keep)],
            newpage={'learn', 'ido', 'wedo'} <= skip)                      # PK4: You Do starts page 2
    xs = list(range(len(L['exit']))) if exits is None else list(exits)
    ex = ''.join(_tag(_cell(L['exit'][i], n + 1, 'ex'), f'exit-{i}') for n, i in enumerate(xs))
    exc = [_tag(_cell(L['exit'][i], n + 1, 'ex'), f'exit-{i}') for n, i in enumerate(xs)]
    ex = ''.join(rows(exc)) if (G_ in FILL_GRADES or any(_needs_full(_num_space(c, G_), G_) for c in exc)) else f'<div class="row">{ex}</div>'
    blk(f'<div class="cut">✂ cut here</div><div class="bar sec-exit">Exit ticket</div>{ex}'
        f'<div class="selfcheck"><span><i></i>I can do this.</span><span><i></i>I need more practice.</span></div>', 'exitblk' + (' exsm' if exit_small else ''), grow=True)


# Number space by grade (Teacher: PK to G2 "1/2 inch to 3/4 inch big for numbers", G3 big too): the smallest write-in
# cell drawn inside a picture (a white box with an outline: number tracks, part-whole circles, tables) must print at
# least this tall, so the picture is given a minimum height to match.
NUM_SPACE = {'PK4': 19, 'Kindergarten': 17, 'Grade 1': 15, 'Grade 2': 13.5, 'Grade 3': 12.5, 'Grade 4': 9, 'Grade 5': 9}
_RECT = re.compile(r'<rect\b[^>]*>')
_NUM = lambda a, t: (lambda m: float(m.group(1)) if m else None)(re.search(r'\b' + a + r'="([0-9.]+)"', t))


FILL_GRADES = {'PK4', 'Kindergarten', 'Grade 1', 'Grade 2', 'Grade 3', 'Grade 4', 'Grade 5'}   # Teacher: every grade fills its box


def _cells(svg):
    """heights of the write-in cells drawn in a picture (white boxes with an outline, white circles)."""
    hs, sz = [], []
    marked = 'data-cell="1"' in svg                             # explicit write-in cells (data-cell="1") win over guessing
    for r in _RECT.findall(svg):
        if 'data-cell="0"' in r or (marked and 'data-cell="1"' not in r): continue
        if not marked and (not re.search(r'fill="(white|#fff|#ffffff)"', r) or 'stroke=' not in r): continue
        w, h = _NUM('width', r), _NUM('height', r)
        if w and h and 22 <= h <= 140 and 22 <= w <= 160 and 0.45 <= w / h <= 2.4: hs.append(h); sz.append((w, h))
    for c in re.findall(r'<circle\b[^>]*>', svg):              # part-whole circles students write in
        if 'data-cell="0"' in c or (marked and 'data-cell="1"' not in c): continue
        if 'data-cell="1"' in c:
            rr = _NUM('r', c)
            if rr: hs.append(rr * 1.4)
            continue
        if not re.search(r'fill="(white|#fff|#ffffff)"', c) or 'stroke=' not in c: continue
        rr = _NUM('r', c)
        if rr and 14 <= rr <= 80: hs.append(rr * 1.4)
    return hs, sz


def _is_track(svg):
    """a number track or number chart: 4 or more write-in boxes of the same size. Explicit markers win: data-track="1"
    on the svg, or data-cell="1" cells; an unmarked picture counts only if students write on it (data-write)."""
    head = svg[:svg.index('>') + 1] if '>' in svg else svg
    if 'data-track="1"' in head: return True
    if 'data-track="0"' in head: return False
    if 'data-cell="1"' not in svg and 'data-write' not in head: return False
    _, sz = _cells(svg)
    if len(sz) < 4: return False
    w0, h0 = sz[0]
    same = sum(1 for w, h in sz if abs(w - w0) <= .15 * w0 and abs(h - h0) <= .15 * h0)
    if same < 4: return False
    vb = re.search(r'viewBox="[-0-9. ]*?([0-9.]+)[ ,]+([0-9.]+)"', head)
    wide = vb and float(vb.group(1)) / max(float(vb.group(2)), 1) >= 3.2
    return bool(wide) or same >= 20                    # a one-row track, or a 100 / 120 chart (not a ten frame)


def _num_space(html, grade, f=1, maxw=180, avail=None, hmax=None):
    """Give each picture with write-in cells its height. Grades 4 and 5: the number space only (min-height).
    PK4 to Grade 3 (fill the box, lessons/README.md): as big as the space it sits in allows (avail mm wide,
    hmax mm tall), with write-in cells no bigger than 1.6 times the number space and never under it."""
    D = NUM_SPACE.get(grade)
    if not D: return html
    D *= f
    fill = grade in FILL_GRADES and avail
    def fix(m):
        svg = m.group(0)
        head = svg[:svg.index('>') + 1]
        vb = re.search(r'viewBox="[-0-9. ]*?([0-9.]+)[ ,]+([0-9.]+)"', head)
        if not vb or 'min-height' in head: return svg
        W, Hh = float(vb.group(1)), float(vb.group(2))
        hs, _ = _cells(svg)
        if not hs: return svg
        lo = D * Hh / min(hs)                                        # mm tall at the number space
        if fill:                     # plan at the number space only; the picture grows into the room left afterwards
            mh = min(lo, hmax or 120, avail * Hh / W)
        else:
            mh = min(lo, 120)                                        # mm; never taller than 120 mm
            if mh * W / Hh > maxw: mh = maxw * Hh / W                # never wider than its space
        return svg.replace(head, head[:-1] + f' style="min-height:{mh:.1f}mm"' + '>', 1)
    out, i = [], 0                                   # each whole picture (nested <svg> inside it are kept together)
    while True:
        j = html.find('<svg', i)
        if j < 0: out.append(html[i:]); break
        o = RH.outer_svg(html[j:])
        if not o: out.append(html[i:]); break
        out.append(html[i:j]); out.append(fix(re.match(r'.*', o, re.S))); i = j + len(o)
    return ''.join(out)



# Answer lines (Teacher, Nov 24; lessons/README.md "Design rules"): box height in mm by grade. Numbers print about the
# size of the box (font = box height / 1.35), boxes are about twice as tall as the first samples and as wide as the
# answer needs, every line is centered, and a problem never splits from its boxes.
ANS_H = {'PK4': 22, 'Kindergarten': 20, 'Grade 1': 18, 'Grade 2': 17, 'Grade 3': 16, 'Grade 4': 15, 'Grade 5': 15}
_ANS = re.compile(r'<p class="(frame|big)((?: [\w-]+)*)">(.*?)</p>', re.S)
_BOXT = re.compile(r'<span class="box( sm| dgt)?"(?: data-aw="(\d+)")?(?: data-an="([^"]*)")?></span>')   # data-aw: a word answer's length in letters; data-an: the answer
# Tim, 25 Nov (request 10): every answer box is sized from its answer: width >= characters x 9 mm (G3 to G5; 11 mm
# K to G2) + margin, landscape. Answers of 5+ characters or with a decimal point get a digit strip: one square per
# digit, the comma / decimal point printed between the squares.
CH_MM = {'PK4': 11, 'Kindergarten': 11, 'Grade 1': 11, 'Grade 2': 11, 'Grade 3': 9, 'Grade 4': 9, 'Grade 5': 9}
# Tim, 4 Dec (handoff/mockups/answer-boxes): EVERY number answer gets one square box per digit, the comma, decimal
# point or colon printed between the boxes (never one wide box). Box size by grade: PK4 and K 2.0 cm, G1 and G2 1.5 cm,
# G3 to G5 1.2 cm, joined in one box with dashed dividers (DESIGN_RULES 1, Option 2). Boxes and the text beside them
# shrink together only as much as a line needs to stay on one line (down to 80%); after that the words before "="
# move to the line above. The boxes never split. Answer keys: the same boxes with the digits in red (key=True).
DIGIT_MM = {'PK4': 20, 'Kindergarten': 20, 'Grade 1': 15, 'Grade 2': 15, 'Grade 3': 12, 'Grade 4': 12, 'Grade 5': 12}
# Joined box (Option 2, answer_boxes.JOINED_CSS): the digit spaces touch (no gap) and a comma or point sits ON a divider
# (it takes no width); the outer border adds 2 x 2.5 px. So a strip is about nd x size + 1.4 mm wide.
DGAP, DSEP, DLINE, DMIN = 0, 0, .45, .8              # gap and separator width (x the box size), line (mm), smallest scale
JOIN_MM = 1.4                                        # the joined box's outer border, both sides (mm)
KEY = False                                          # set by a key renderer: digit boxes print their digits in red


def is_strip(an):
    """a number answer (digits with commas, a decimal point or a colon): it gets one box per digit."""
    return bool(an) and bool(re.fullmatch(r'\d[\d,.:]*', an)) and an[-1].isdigit()


def strip_sq(grade, k=1):
    return DIGIT_MM.get(grade, 12) * k


def an_mm(an, grade, k=1):
    """the width in mm an answer's boxes need (digit boxes, gaps and the printed separators), at scale k."""
    if not an: return 0
    if is_strip(an):
        S = strip_sq(grade, k)
        nd = sum(c.isdigit() for c in an)
        pairs = sum(a.isdigit() and b.isdigit() for a, b in zip(an, an[1:]))
        return nd * S + pairs * DGAP * S + (len(an) - nd) * DSEP * S + JOIN_MM
    return len(an) * CH_MM.get(grade, 9) + 4


def digit_strip(an, grade, style='', k=1, key=None, dec=False):
    """one square box per digit; ',' '.' ':' printed between the boxes. k: the line's scale (0.8 to 1). key: the digits
    in red (an answer key; default the module's KEY)."""
    key = KEY if key is None else key
    S = strip_sq(grade, k)
    if '.' in an:
        # Tim, 5 Dec evening: circles only in a box whose answer has a decimal point (dec, decimals elsewhere in the
        # problem, no longer gives a whole-number answer circles)
        # a decimal answer (Tim, 4 Dec): a blank circle on EVERY divider, no printed point, so the place of the point is
        # not given away; the student fills one in. A key fills the right one red.
        ds, at = [c for c in an if c.isdigit()], len(an.split('.')[0].replace(',', ''))
        cells = ''.join((f'<span class="dpt{" on" if key and i == at else ""}"></span>' if i else '') +
                        (f'<span class="dc"><span class="kd">{c}</span></span>' if key else '<span class="dc"></span>')
                        for i, c in enumerate(ds))
    else:
        cells = ''.join(f'<span class="dsep" data-c="{c}">{c}</span>' if not c.isdigit() else
                        (f'<span class="dc"><span class="kd">{c}</span></span>' if key else '<span class="dc"></span>') for c in an)
    return (f'<span class="box dstrip" data-an="{an}" data-nd="{sum(c.isdigit() for c in an)}" '
            f'style="height:{S:.2f}mm;width:{an_mm(an, grade, k) - JOIN_MM:.2f}mm;--dsq:{S:.2f}mm">{cells}</span>')


def left_boxes(html, grade):
    """a number-answer box the answer-line pass did not reach (a line with its own inline layout, such as two facts side
    by side "7 − 2 = [ ]   7 − 5 = [ ]"): it becomes digit boxes too, at the grade size (DESIGN_RULES 1: never one wide
    box for a number)."""
    return re.sub(r'<span class="box(?! dstrip)[^"]*" data-an="([^"]*)"[^>]*></span>',
                  lambda m: digit_strip(m.group(1), grade) if is_strip(m.group(1)) else m.group(0), html)


DGT_MM = {'PK4': 20, 'Kindergarten': 20, 'Grade 1': 15, 'Grade 2': 15, 'Grade 3': 12, 'Grade 4': 12, 'Grade 5': 12}


def dgt_strip(an, grade):
    """DESIGN_RULES 1 (Tim, 4 Dec): one box per digit, PK and K 2.0 cm, G1 and G2 1.5 cm, G3 to G5 1.2 cm; commas and
    points printed between the boxes. Used for boxes marked dgt (the audit 05 split items)."""
    S = DGT_MM.get(grade, 12)
    nd = sum(c.isdigit() for c in an)
    cells = ''.join(f'<span class="dsep" data-c="{c}">{c}</span>' if not c.isdigit() else f'<span class="dc" data-d="{c}"></span>' for c in an)
    return (f'<span class="box dstrip dgt" data-an="{an}" style="height:{S:.1f}mm;width:{nd * S + (len(an) - nd) * SEP_MM:.1f}mm;--dsq:{S:.1f}mm">'
            f'{cells}</span>')


_ANUM = re.compile(r'(?<![\d/])\d[\d,]*(?:\.\d+)?(?:[:]\d\d)?(?![\d/])')


def _an_tokens(s):
    return [x.rstrip(',') for x in _ANUM.findall(_text(re.sub(r'<svg\b.*?</svg>', ' ', s, flags=re.S)))]


def _num(t):
    try: return float(t.replace(',', '')) if ':' not in t else None
    except ValueError: return None


def _eval_before_box(w):
    """the value of a bare calculation printed right before the (only) box: "0.629 × 1,000 = [ ]" -> 629.0."""
    pre = _text(re.sub(r'<svg\b.*?</svg>', ' ', w.split('<span class="box', 1)[0], flags=re.S)).replace('&nbsp;', ' ')
    m = re.search(r'((?:\d[\d,]*(?:\.\d+)?\s*[+−×÷x*/-]\s*)+\d[\d,]*(?:\.\d+)?)\s*=\s*$', pre)
    if not m: return None
    ex = m.group(1).replace(',', '').replace('×', '*').replace('x', '*').replace('÷', '/').replace('−', '-')
    if not re.fullmatch(r'[\d.\s+*/-]+', ex): return None
    try: return float(eval(ex, {'__builtins__': {}}))
    except Exception: return None


def _one_answer(w, a, seen, new):
    """The number for a single answer box (the real answer, not the explanation after it):
    1. a calculation printed before the box ("0.629 × 1,000 = [ ]"): its value, when the answer gives it;
    2. the words around the box in the answer ("6,432 rounds to [ ]" -> "It rounds to 6,000");
    3. the first new number of the answer once its explanations are taken off: "( ... )" and what follows the first
       ". " or ":" ("8,000 (200 to 8,000, 800 to 7,000)" -> 8,000; "629. No: the digits move 3 places" -> 629);
    4. else the answer's last new number (the old rule)."""
    v = _eval_before_box(w)
    if v is not None:
        for t in _an_tokens(a):
            n_ = _num(t)
            if n_ is not None and abs(n_ - v) < 1e-9: return t
    plain = _text(re.sub(r'<svg\b.*?</svg>', ' ', w, flags=re.S).replace('<span class="box', ' \x00<span class="box')).replace('&nbsp;', ' ')
    i = plain.find('\x00')
    at = _text(a)
    if i >= 0:
        run = re.search(r'((?:[A-Za-z]{2,}\s+){1,3})(?:[=:]\s*)?$', plain[:i] + ' ')      # the words right before the box
        before = run.group(1).split()[-3:] if run else []
        after = re.findall(r'^\s*([A-Za-z]{2,})', plain[i + 1:])
        if before and (len(before) >= 2 or len(before[0]) >= 4):
            m = re.search(r'\b' + r'\s+'.join(map(re.escape, before)) + r'\s*[=:]?\s*(?:QR\s*)?(\d[\d,]*(?:\.\d+)?(?::\d\d)?)', at, re.I)
            if m and m.group(1).rstrip(',') in new: return m.group(1).rstrip(',')
        if after and after[0].lower() not in ('and', 'or', 'is', 'the', 'in', 'of', 'more', 'less'):
            ms = [x.group(1).rstrip(',') for x in re.finditer(r'(\d[\d,]*(?:\.\d+)?)\s+' + re.escape(after[0]) + r'\b', at, re.I)]
            ms = [x for x in ms if x in new]
            if len(set(ms)) == 1: return ms[0]
    # the answer opens with its number, an explanation after it: "8,000 (200 to 8,000 ...)", "629. No: ...", "About 35 (...)"
    m = re.match(r'\s*(?:about\s+|QR\s*)?(\d[\d,]*(?:\.\d+)?(?::\d\d)?)(?=\s*$|\s*[(.:;,·]|\s+(?!(?:tens?|ones?|hundreds?|thousands?|in|and|or|lots?|groups?|rows?|of|more|less|x|times)\b)[A-Za-z]+(?!\s+(?:is|are)\b))', at, re.I)
    if m and m.group(1).rstrip(',') in new: return m.group(1).rstrip(',')
    # a part of the answer that is the number alone: "3 tens 2 ones · 32", "4 in Tens, 0 in Ones. 40."
    segs = [s.strip(' .') for s in re.split(r'·|;|\.\s', at)]
    bare = [s.rstrip(',') for s in segs if re.fullmatch(r'(?:= ?)?\d[\d,]*(?:\.\d+)?', s)]
    bare = [s.lstrip('= ') for s in bare]
    if len(bare) == 1 and bare[0] in new: return bare[0]
    return new[-1]


def _asks_who(flat, a, an):
    """True when a single box asks who or which one ("[ ] has more", "[ ] is greater", "Rule: add [ ]") and the number
    found is only part of the explanation ("Noor has 42, Rami has 39. Noor has more." must not show 39 has more)."""
    at = _text(a).strip()
    if re.search(r'\x00\s*(?:has|have|is|are|scored)\s+(?:the\s+)?(?:more|most|fewer|fewest|less|least|greater|greatest|smaller|smallest|'
                 r'longer|longest|shorter|shortest|taller|tallest|heavier|heaviest|lighter|lightest|older|oldest|younger|youngest|wrong|right)\b', flat, re.I):
        return not at.startswith(an)
    m = re.search(r'\brule\b.*?\b(add|subtract|multiply by|divide by)\s*\x00', flat, re.I | re.S)
    return bool(m) and not re.search(re.escape(m.group(1)) + r'\s+' + re.escape(an) + r'(?![\d.])', at, re.I)


def _line_answers(w, a):
    """several boxes: each line's words and numbers around its boxes, found in the answer ("7,000 − [ ] = [ ]" in
    "... 7,000 − 6,000 = 1,000 ..."; "Dexter: [ ]" in "Dexter 6,000 ..."). [] unless every box gets a number."""
    at = _text(a).replace('&nbsp;', ' ')
    lines = re.findall(r'<p\b[^>]*>(.*?)</p>', w, re.S) or [w]
    ans = []
    for ln in lines:
        if 'class="box' not in ln: continue
        parts = _text(re.sub(r'<span class="box( sm| dgt)?"></span>', '\x00', ln)).replace('&nbsp;', ' ').split('\x00')
        def lit(t):
            t = re.sub(r'\s+', ' ', t).strip()
            return r'\s*'.join(re.escape(c) + ('?' if c == ':' else '') for c in t.replace(' ', '')) if t else ''
        rx = r'\s*'.join(x for x in [lit(parts[0])] + [y for t in parts[1:] for y in (r'(\d[\d,]*(?:\.\d+)?)', lit(t))] if x)
        m = re.search(rx, at, re.I)
        if m and re.match(r'\s*r\s*\d', at[m.end():]): return []      # "5 r 2": a remainder, not one number
        if not m:
            # one box on this line: a calculation before it ("9,306 ÷ 3 = [ ]" -> 3,102, when the answer gives it), or
            # the number the answer opens with for the first line ("0 (no 3s in 0 tens) ...")
            if len(parts) != 2: return []
            v = _eval_before_box(ln)
            hit = [t for t in _an_tokens(a) if v is not None and _num(t) is not None and abs(_num(t) - v) < 1e-9]
            if not hit and not ans:
                o = re.match(r'\s*(\d[\d,]*(?:\.\d+)?)(?=\s*[(.:;,]|\s*$)', at)
                hit = [o.group(1)] if o else []
            if not hit: return []
            ans.append(hit[0].rstrip(',')); continue
        ans += [g.rstrip(',') for g in m.groups()]
    return ans if len(ans) == len(re.findall(r'<span class="box( sm| dgt)?"></span>', w)) else []


def _sums_ok(w, ans):
    """True when no number sentence of w is false with ans in its boxes ("1 + 7 = 7")."""
    from fix_box_sums import false_sums, page_lines
    it = iter(ans)
    h = re.sub(r'<span class="box( sm| dgt)?"></span>', lambda m: f'<span class="box" data-an="{next(it)}"></span>', w)
    return not any(false_sums(ln) for ln in page_lines(h))


def _true_answers(w, a, ans):
    """ans, when it makes every number sentence of w true. Else the numbers next to each other in the answer that do
    ("6 + 1 = 7. 7 marbles." and three boxes: 6, 1, 7). Else [] and the boxes stay plain: a wrong number never shows."""
    if _sums_ok(w, ans): return ans
    toks, n = _an_tokens(a), len(ans)
    tries = [_line_answers(w, a)] + [toks[i:i + n] for i in range(len(toks) - n + 1)]
    if re.search(r'Answer:', w): tries += [[t] * n for t in reversed(toks)]          # "24 × 7 = [ ]  Answer: [ ] eggs"
    for c in tries:
        if len(c) == n and _sums_ok(w, c): return c
    return []


def annotate_answers(p):
    """Mark each answer box in p['work'] / p['q'] with its answer (data-an), read from p['a'] (numbers only; fractions,
    words and expressions are left as they are). One box: the real answer (_one_answer). Several boxes: only when the
    answer has exactly one new number per box (in order). A number sentence is never filled so that it is false
    (_true_answers)."""
    p = dict(p)
    for key in ('work', 'q'):                     # boxes the defs sized by hand are sized by the renderer (it can then see them)
        if isinstance(p.get(key), str) and 'class="box' in p[key]:
            p[key] = re.sub(r'<span class="box( sm)?" style="[^"]*"></span>', lambda m: f'<span class="box{m.group(1) or ""}"></span>', p[key])
    a = str(p.get('a') or '')
    if is_strip(a.strip()):                       # a bare number answer: a word-width hint (data-aw) does not apply
        for key in ('work', 'q'):
            if isinstance(p.get(key), str): p[key] = re.sub(r'(<span class="box(?: sm)?") data-aw="\d+"', r'\1', p[key])
    if not a or '/' in a or re.search(r'\d\s*[a-z]\b(?!\w)', a) and not re.search(r'\d\s*(?:cm|mm|km|kg|g|m|ml|l|h|r|s|a\.m|p\.m)\b', a): return p
    # a letter for the unknown with no number before it ("x + 5 = 9"): the box holds the expression, not 5 (merge with main, 11 Dec)
    if re.search(r"(?:^|[=+\-−×÷(]\s*)[a-fi-kn-qt-z](?![A-Za-z.])\s*[+\-−×÷=]", a): return p
    # an open answer ("Any number less than 48"): the number of digits is the student's choice, so no digit spaces
    # (the one exception to DESIGN_RULES 1: the box cannot know how many digits the answer has)
    if re.search(r'\bany (?:number|answer)\b|more than one answer', a + ' ' + str(p.get('prompt') or ''), re.I): return p
    # a negative answer ("−2", "= −3 °C"): digit spaces cannot hold the sign, and the key would show "2" for −2 (G5 read,
    # g5-negative-numbers): keep the plain box
    if re.search(r'(?:^|[\s(=,:])[−-]\d', a): return p
    # the answer is a sign, the numbers after it explain it ("< (same riyals, 20 < 27)", "= (40 dh and 40 dh)"): plain box
    if re.match(r'\s*(?:[<>=]|&[lg]t;)\s*(?:\(|$)', a): return p
    out = dict(p)
    for key in ('work', 'q'):
        w = p.get(key)
        if not isinstance(w, str) or 'class="box' not in w: continue
        boxes = re.findall(r'<span class="box( sm| dgt)?"></span>', w)     # dgt: one box per digit (audit 05 items)
        if not boxes or len(boxes) != len(BOXRE_ALL.findall(w)): continue
        # a box between two numbers ("47 [ ] 91", "81 [ ] 18") is for <, > or =, never a number: leave the line alone
        flat = '\n'.join(_text(re.sub(r'<svg\b.*?</svg>', ' ', ln, flags=re.S)).replace('&nbsp;', ' ')     # line by line
                         for ln in re.split(r'</p>|<br\s*/?>', re.sub(r'<span class="box( sm| dgt)?"></span>', '\x00', w)))
        # a box with a number right after it ("35% [ ] 3/5", "3² [ ] 2³", "The rule is [ ] 4") holds <, > or = or a sign;
        # a box inside a number ("14,[ ]00", "43[ ],500") holds one digit of it: neither is a number answer of its own
        if re.search(r'\x00[ \t]*[\u2212-]?\d|[\d,]\x00', flat): continue
        # a box that is a fraction's numerator or denominator is not a number answer; a box after a fraction sum is
        if re.search(r'class="f[nd]">\s*<span class="box', w) or 'frac' in w and 'fbox' in w: continue
        seen = _an_tokens(' '.join(str(p.get(k) or '') for k in ('prompt', 'q', 'work')))
        toks = _an_tokens(a)
        new = list(toks)
        for s_ in seen:
            if s_ in new and len(new) > len(boxes): new.remove(s_)
        if len(boxes) == 1: ans = [_one_answer(w, a, seen, new)] if new else []
        elif len(new) == len(boxes): ans = new
        else: ans = _line_answers(w, a)           # "7,000 − [ ] = [ ]": the answer's own "7,000 − 6,000 = 1,000"
        ans = ans and _true_answers(w, a, ans)
        if ans and len(boxes) == 1 and _asks_who(flat, a, ans[0]): continue
        if not ans: continue
        it = iter(ans)
        out[key] = re.sub(r'<span class="box( sm| dgt)?"></span>', lambda m: f'<span class="box{m.group(1) or ""}" data-an="{next(it)}"></span>', w)
    return out
_CW = {**{c: .56 for c in '0123456789'}, ',': .28, '.': .28, ' ': .28, '+': .62, '−': .62, '-': .4, '×': .62, '÷': .62, '=': .62,
       '<': .62, '>': .62, '¢': .5, '$': .56, '(': .33, ')': .33, '/': .4, ':': .28}


def _em(t):
    """estimated width in em of plain text (Andika)."""
    return sum(_CW.get(c, .62 if c.isupper() else .5) for c in t)


def _box_em(nd):
    return max(1.1, .56 * nd + .5)


UNIT_WORDS = re.compile(r'\b(?:ones?|tens?|hundreds?|thousands?|minutes?|hours?|seconds?|days?|weeks?|cm|mm|km|kg|ml|dirhams?|riyals?|wholes?|halves|thirds?|quarters?|fifths?|sixths?|eighths?|tenths?|groups?|rows?|degrees?)\b', re.I)


DECCTX = [False]


def _answers(cell, grade, avail, wr=.72, floor=False):
    """Size every answer line in a cell for avail mm of width. Returns (html, fits). fits is False when a line, kept
    whole, needs more room than 3/4 of its size allows (the caller then gives the problem the whole width)."""
    H_ = ANS_H.get(grade)
    if not H_ or grade not in FILL_GRADES: return cell, True
    F = H_ / 1.35                                                     # font size in mm
    runs = re.findall(r'\d[\d,]*(?:\.\d+)?', _text(re.sub(r'<svg\b.*?</svg>', ' ', cell, flags=re.S)))
    cell_nd = max((len(r.replace(',', '')) for r in runs), default=2)
    cell = re.sub(r',\s*</p>\s*<p class="frame">', ', ', cell)
    fits = [True]
    DECCTX[0] = bool(re.search(r'\d\.\d', _text(re.sub(r'<svg\b.*?</svg>', ' ', cell, flags=re.S))))   # decimals in the problem
    def one(m):
        kind, extra, inner = m.group(1), m.group(2), m.group(3)
        inner = re.sub(r'<span class="box( sm| dgt)?" style="[^"]*"></span>', lambda b: f'<span class="box{b.group(1) or ""}"></span>', inner)   # sized here, not by hand
        if 'class="box' not in inner or '<svg' in inner or 'class="pick"' in inner: return m.group(0)
        units = [u for u in _split_top(inner) if u.strip()]
        lead = re.match(r'^((?:[^<]|</?b>){4,}?[.?!:])\s+(.+)$', units[0], re.S) if units else None
        if lead and 'box' in lead.group(2): units[:1] = [lead.group(1), lead.group(2)]   # "Count in 3s." | "12, 15, 18, _"
        if len(units) > 1 and 'box' not in units[0] and not re.search(r'\d', _text(units[0])): units[0] = f'{units[0]}'
        out, widest, total, parts = [], 0, 0, []
        for u in units:
            txt = _text(_BOXT.sub(' ', u)).replace('&nbsp;', ' ')
            nums = re.findall(r'\d[\d,.]*', txt)
            nd = max((len(n) for n in nums), default=0) or min(cell_nd, 6)
            if re.search(r'[+×]', txt): nd += 1
            bw = _box_em(nd)
            nb = len(_BOXT.findall(u))
            bwf = max(bw, 1.5 * H_ / F) if nb else bw               # landscape boxes: at least 1.5 x the grade's height
            anf = max([an_mm(x, grade) for x in re.findall(r'data-an="([^"]*)"', u)] or [0])   # mm the answer needs
            awx = max([int(x) * .52 + .6 for x in re.findall(r'data-aw="(\d+)"', u)] or [0])
            if awx > bw: bw = awx                                    # a word box: estimate it at its real width
            if anf: bwf = max(bwf, anf / F)
            aw0 = max([int(x) for x in re.findall(r'data-aw="(\d+)"', u)] or [0])
            if aw0: bwf = max(bwf, aw0 * .52 + .6, 2.5 * H_ / F)     # a word or expression answer: wide, at least 2.5 x the box height
            u = _BOXT.sub(lambda b: f'<span class="box{b.group(1) or ""}{" wbx" if b.group(2) else ""}"{f" data-an=" + chr(34) + b.group(3) + chr(34) if b.group(3) else ""} style="width:{max(bw, int(b.group(2)) * .52 + .6) if b.group(2) else bw:.2f}em"></span>', u.strip())
            aw = max([int(x) for x in re.findall(r'data-aw="(\d+)"', ''.join(re.findall(r'<span class="box[^>]*>', u)))] or [0])
            FD = .5 * H_ / .725 * 1.03                               # digits at least half the box height (cap height .725)
            _nobox = re.sub(r'<span class="box[^"]*"[^>]*></span>', '', u.strip()).rstrip('.?! ')
            sumfirst = (bool(re.search(r'\s=\s*$', _nobox)) and u.strip().rstrip('.?! ').endswith('</span>')
                        and not re.search(r'[A-Za-z]{3,}', re.sub(UNIT_WORDS, ' ', _text(_nobox))))   # "□ × □ = □", "2 tens = □": "= □" may go under
            long_ = nb and ' ' in txt.strip() and (floor or avail >= 150 or sumfirst or len(re.findall(r'[A-Za-z]{2,}', txt)) >= 2) and (not re.search(r',\s', txt) or avail >= 150 or anf) and (1.2 * _em(txt) * FD + 1.06 * nb * (max(bw * FD, 1.5 * H_, anf) + .3 * FD)) > avail * .9
            # Tim, 4 Dec: a number sentence with 2+ digit boxes ("7,000 − [ ] = [ ]", "[ ] + [ ] = [ ]") stays on ONE
            # line; when it does not fit its card, the card takes the whole row (fits = False below)
            ans_u = re.findall(r'data-an="([^"]*)"', u)
            multi = (len(ans_u) >= 2 and all(is_strip(x) for x in ans_u)
                     and not re.search(r'[A-Za-z]{3,}', re.sub(UNIT_WORDS, ' ', txt)))
            if multi and avail >= 150 and (1.12 * _em(txt) * FD + sum(an_mm(x, grade) for x in ans_u) + nb * .3 * FD) * DMIN > avail * .9:
                # even a whole-width card at the smallest shrink cannot hold it on one line ("31 × 12 = [300] + [10] +
                # [60] + [2] = [372]" ran past the page, leftovers-1, 5 Dec): it wraps, only between boxes, never
                # splitting a number (SPED_ELL_DECISIONS, long number sentences)
                multi, long_ = False, True
            if multi:
                anf = sum(an_mm(x, grade) for x in ans_u) / nb               # every box at its own width (average)
            if not multi and (len(re.findall(r'[A-Za-z]{2,}', txt)) >= 3 or (nb == 0 and len(units) > 1) or long_):
                # a sentence: it may wrap between words, but each box stays with the word before it and the mark after it;
                # an amount never breaks ("QR 1.35")
                u = re.sub(r'\bQR\s+(?=\d)', 'QR&nbsp;', u)
                if long_ and not re.search(r'[A-Za-z]{3,}', re.sub(UNIT_WORDS, ' ', txt)) and re.search(r'\s=\s', u) and \
                        re.search(r'</span>[.,?!]?\s*$', u.strip()):   # only when the box ends the sentence ("= [ ] ones" wraps by words)
                    # a number sentence that will not fit: the sum on one line, "= [ ]" centered on the line under it
                    # break before the sign that gives the most even two lines (a box counts as its landscape width)
                    def _w(x): return _em(_text(re.sub(r'<span class="box[^"]*"[^>]*></span>', ' ', x))) + sum(
                        max(1.5 * H_ / F, an_mm((re.search(r'data-an="([^"]*)"', bx) or [0, ''])[1], grade) / F) + .3
                        for bx in re.findall(r'<span class="box[^"]*"[^>]*>', x))
                    cands = [m.start() for m in re.finditer(r' [=+\u2212×÷] ', u) if '<' not in u[m.start():m.start() + 3]]
                    cands = [c for c in cands if u[:c].count('<span') == u[:c].count('</span>')] or [u.rindex(' = ') if ' = ' in u else u.rindex('= ')]
                    # an equals sign first, when both lines then fit: "52 ÷ 10³ = 52 ÷ [ ]" | "= [ ]", never "= 52" | "÷ [ ] = [ ]"
                    eqs = [c for c in cands if u[c:c + 3] == ' = ' and 1.12 * max(_w(u[:c]), _w(u[c:])) * FD <= avail * .9]
                    k = min(eqs or cands, key=lambda c: max(_w(u[:c]), _w(u[c:])))
                    left, right = u[:k].strip(), u[k:].strip()
                    if 1.12 * _w(left) * FD > avail * .9:   # even the sum (with its boxes) is too wide: break it at its signs
                        lw = re.sub(r'([+\u2212×÷])\s+', '\\1&nbsp;', left)
                        u = f'<span>{lw}</span> <span class="nw">{right}</span>'
                        w = max([_em(x) for x in _text(lw).replace('&nbsp;', '~').split()] + [_em(_text(BOXRE_ALL.sub(' ', right))) + bwf * len(BOXRE_ALL.findall(right))])
                        for pc in re.split(r'\s(?=[+\u2212×÷])', left):      # each piece of the broken sum must fit too
                            parts.append((_em(_text(BOXRE_ALL.sub(' ', pc))), len(BOXRE_ALL.findall(pc)), bw, anf))
                    else:
                        u = f'<span class="nw">{left}</span> <span class="nw">{right}</span>'
                        w = max(_em(_text(BOXRE_ALL.sub(' ', left))), _em(_text(BOXRE_ALL.sub(' ', right))) + bwf * len(BOXRE_ALL.findall(right)))
                    out.append(f'<span class="u wd ns">{u}</span>'); widest = max(widest, w); total += w + .8
                    if '<span class="nw">' + left in u: parts.append((_em(_text(BOXRE_ALL.sub(' ', left))), len(BOXRE_ALL.findall(left)), bw, 0))
                    parts.append((_em(_text(BOXRE_ALL.sub(' ', right))), len(BOXRE_ALL.findall(right)), bw, max(2.5 * H_ if 'wbx' in right else 0, anf if 'data-an' in right else 0)))
                    continue
                if long_:                                            # a number sentence that must wrap: keep "= 12" together
                    u = re.sub(r'([=+\u2212×÷<>])\s+(\d)', '\\1&nbsp;\\2', u)
                    u = re.sub(r'(\d)\s+(=)', '\\1&nbsp;\\2', u)          # (a line may break before + − × ÷, never before =)
                u = re.sub(r'((?:[^\s<>"]|<(?:b|i)>|</(?:b|i)>)*\s*<span class="box[^>]*></span>[.,?!¢]?)', r'<span class="nw">\1</span>', u).replace('<span class="nw"> ', ' <span class="nw">')   # the space before a box is a break point
                w = max([_em(t) for t in txt.split()] + [_em(_text(_BOXT.sub(' ', g))) + bwf + .3 for g in re.findall(r'<span class="nw">(.*?</span>[.,?!¢]?)</span>', u)])
                out.append(f'<span class="u wd{"" if nb else " lead"}{" ns" if long_ and len(re.findall(r"[A-Za-z]{2,}", txt)) < 3 else ""}">{u}</span>')
                if not nb: parts.append((w, 0, 0, 0))
                elif 'wbx' in u: parts.append((max(_em(t) for t in txt.split()) if txt.split() else 0, 1, bw, 2.5 * H_))   # a word box keeps its 2.5 x width
                elif anf: parts.append((max(_em(t) for t in txt.split()) if txt.split() else 0, 1, bw, anf))
            else:
                w = _em(txt) + nb * (bwf + .3)
                # a number unit (digits and boxes, no sentence words) prints at least at the digit size; a unit with
                # sentence words ("10 less: [ ]") stays the sentence's size and is marked sw
                sw = bool(re.search(r'[A-Za-z]{3,}', re.sub(UNIT_WORDS, ' ', re.sub(r'^\s*[A-Z][a-z]+:', '', txt))))
                nu = bool(nb and re.search(r'\d', txt) and not sw)
                parts.append((_em(txt), nb, bw, max(2.5 * H_ if 'wbx' in u else 0, anf), nu))
                out.append(f'<span class="u{" nu" if nu else " sw" if sw else ""}">{u}</span>')
            widest = max(widest, w); total += w + .8
        wordy = any('u wd"' in o for o in out)                        # a sentence with boxes (a lead line alone is not)
        digits = (bool(re.search(r'\d', _text(_BOXT.sub(' ', inner)))) and 'class="box' in inner
                  and not re.search(r'[A-Za-z]{3,}', re.sub(UNIT_WORDS, ' ', re.sub(r'^\s*[A-Z][a-z]+:', '', _text(re.sub(r'<span class="box[^"]*"[^>]*></span>', ' ', inner))))))   # a bare number sentence (units, place-value words and a "Mo:" label allowed)
        FD = .5 * H_ / .725 * 1.03                                     # teacher: digits never under half the box height
        wordyf = any('u wd' in o and ' ns"' not in o for o in out)    # a sentence or lead line (not a wrapped number sentence)
        lo = FD if digits and not wordyf else .5 * F                   # a sentence: its digits are enlarged instead (below)
        f = max(F * (wr if wordyf else 1), lo if digits else 0)        # sentence words print a little smaller
        f0 = f                                                         # the line's full size (digit boxes at 100%)
        floor_w = 1.5 * H_                                             # boxes are never narrower than 1.5 x their height (mm)
        def need(f):
            g = max(f, FD) if digits and wordyf else f                 # number units in a sentence line print at FD
            ks = max(DMIN, min(1, f / f0))                             # digit boxes shrink with the line (to 80%)
            # a box sized from its answer (fl: digit boxes, or a word box) needs fl mm; any other box is landscape (floor_w)
            return max([1.12 * t * (max(g, FD) if pp[4:] and pp[4] else g) + 1.04 * n * (max(b * ((lambda x: min(F, 1.6 * x) if wordy else x)(max(g, FD) if pp[4:] and pp[4] else g)), fl * ks if fl else floor_w) + .3 * g)
                        for pp in parts for t, n, b, fl in [pp[:4]]] + [widest * 1.08 * f if wordy or any('u wd' in o for o in out) else 0])
        av = avail * .94                                               # room for rounding in the estimate
        strips = any(is_strip(x) for x in re.findall(r'data-an="([^"]*)"', inner))
        if need(f) > av:
            while need(f) > av and f > lo: f = max(lo, f * .97)
            if need(f) > av * 1.02: fits[0] = False                    # (the caller may give the problem more room)
            # Tim, 4 Dec: digit boxes and the text beside them shrink together, down to 80%, to stay on one line
            while strips and need(f) > av and f > DMIN * f0: f = max(DMIN * f0, f * .97)
        # a number line (or number unit) held at its digit floor that still needs more than the cell (a long sequence
        # "2, 4, 6, 8, [ ]" in a half cell): its digits and boxes keep their size, its spaces close up a little so it
        # stays inside the cell (since R8 the row is exactly the cell's width and can no longer grow past it)
        tight = ' tight' if need(f) > av and (digits or any(o.startswith('<span class="u nu"') for o in out)) else ''
        html = "".join(out)
        if wordy:                                                      # box height stays the grade's answer height
            sc = min(F / f, 1.6)
            html = re.sub(r'style="width:([0-9.]+)em"', lambda b: f'style="width:{float(b.group(1)) * sc:.2f}em;height:{1.35 * sc:.2f}em"', html)
        hmin = H_                                                      # Tim, Q4: every box at least the grade's box height
        def box(b):
            w, h = float(b.group(1)), float(b.group(2)) if b.group(2) else 1.3
            if kind != 'big' and not b.group(2):
                hh = f'max(calc(var(--bh) * 1.25 * var(--k)), {hmin:.1f}mm)'   # frames: no box under the grade's height
            else: hh = f'max({h:.2f}em, {hmin:.1f}mm)'
            # Tim (Q4 change): landscape, like a picture frame: width = max(fitted answer width, 1.5 x height)
            return f'style="width:max({w:.2f}em, calc(1.5 * {hh}));height:{hh}"'
        html = re.sub(r'style="width:([0-9.]+)em(?:;height:([0-9.]+)em)?"', box, html)
        # word and expression answers: at least 2.5 x the box height wide, for handwriting
        html = re.sub(r'(<span class="box[^"]*\bwbx\b[^"]*" style="width:)max\(', lambda m: m.group(1) + f'max({2.5 * H_:.1f}mm, ', html)
        def anbox(b):                                                  # boxes sized from their answer; long answers: a digit strip
            an, st = b.group(2), b.group(3)
            # dgt (audit 05 split items) and every other number answer: the joined digit box at the grade size
            if is_strip(an): return digit_strip(an, grade, k=max(DMIN, min(1, f / f0)), dec=DECCTX[0])
            return f'<span class="{b.group(1)}" data-an="{an}" style="width:max({an_mm(an, grade):.1f}mm, {st[len("width:max("):]}"></span>' if st.startswith('width:max(') else b.group(0)
        html = re.sub(r'<span class="(box[^"]*)" data-an="([^"]*)" style="([^"]*)"></span>', anbox, html)
        if 'class="u nu"' in html and f < FD:                         # number units keep the digit size (FD) whatever the line's type
            html = html.replace('<span class="u nu">', f'<span class="u nu" style="font-size:{FD:.2f}mm">')
        if False:                                                      # (replaced by the number-unit rule above)
            em = FD / f
            dg = lambda h: re.sub(r'(<[^>]+>)|(?<![A-Za-z])(\d[\d,.]*(?![\dA-Za-z])|[+\u2212×÷=<>](?=\s|&nbsp;|<|$))', lambda m: m.group(1) or f'<span class="dg" style="font-size:{FD:.2f}mm">{m.group(2)}</span>', h)
            parts_ = re.split(r'(<span class="u(?: wd(?: lead)?(?: ns)?)?">)', html)
            out2, mode = [], None
            for x in parts_:
                if x.startswith('<span class="u'): mode = 'wd' if 'wd' in x else 'u'
                if mode == 'u' and x == '<span class="u">': out2.append(f'<span class="u" style="font-size:{FD:.2f}mm">'); continue
                out2.append(x)                                         # words and numbers in a sentence stay the sentence's size
            html = ''.join(out2)
        fsz = f'{f:.2f}mm' if digits else f'calc({f:.2f}mm * var(--k))'   # lines with digits never shrink below their size
        return f'<p class="ans {kind}{extra}{tight}" style="font-size:{fsz}">{html}</p>'
    return _ANS.sub(one, cell), fits[0]

def _split_top(inner):
    """Split an answer line into units at runs of 3+ spaces or <br>, only at the top level (never inside a span).
    A top-level <span style="display:block"> (one number sentence a line) is a unit of its own."""
    out, cur, stack, i = [], '', [], 0
    sep = re.compile(r'(?:&nbsp;|\s){3,}|<br\s*/?>')
    def flush():
        nonlocal cur
        out.append(re.sub(r'(?:&nbsp;|\s)+$', '', cur)); cur = ''
    while i < len(inner):
        if inner[i] == '<' and not re.match(r'<br\s*/?>', inner[i:]):
            j = inner.index('>', i) + 1; tag = inner[i:j]; i = j
            if tag.startswith('</'):
                if stack and stack.pop() == 'blk': flush(); continue
            elif not tag.endswith('/>'):
                if not stack and re.match(r'<span\b[^>]*display:\s*block', tag):
                    flush(); stack.append('blk'); continue
                stack.append('t')
            cur += tag; continue
        m = sep.match(inner, i) if not stack or stack == ['blk'] else None
        if m and m.end() > i:
            flush(); i = m.end(); continue
        cur += inner[i]; i += 1
    flush()
    return out


def _half_too_small(cell, grade, half=84):
    """Warm-up (Tim, Q2): a box takes the whole row only when its picture needs it: a picture whose write-in cells would
    print under the grade's number space at half the width, or one far wider than tall."""
    D = NUM_SPACE.get(grade, 9)
    for m in re.finditer(r'<svg\b.*?</svg>', cell, re.S):
        svg = m.group(0)
        vb = re.search(r'viewBox="[-0-9. ]*?([0-9.]+)[ ,]+([0-9.]+)"', svg[:svg.index('>') + 1])
        if not vb: continue
        W, Hh = float(vb.group(1)), float(vb.group(2))
        hs, _ = _cells(svg)
        if hs and min(hs) * half / W < .85 * D: return True
        if W / Hh > 6: return True
    return False


def _needs_full(cell, grade=None):
    """A problem whose picture, at its number-space height, is wider than half the page gets the whole width.
    PK4 to Grade 3: number tracks and number charts (counting to 100 or 120) always get the whole width."""
    if grade in FILL_GRADES and any(_is_track(m.group(0)) for m in re.finditer(r'<svg\b.*?</svg>', cell, re.S)): return True
    for m in re.finditer(r'<svg\b[^>]*viewBox="[-0-9. ]*?([0-9.]+)[ ,]+([0-9.]+)"[^>]*style="min-height:([0-9.]+)mm"', cell):
        if float(m.group(3)) * float(m.group(1)) / float(m.group(2)) > 84:
            # only when its write-in cells would print under the number space at half width (a part-whole model at
            # 84 mm is still fine): pictures grow later into the room they get
            svg = cell[m.start():cell.find('</svg>', m.start()) + 6]
            if _half_too_small(svg, grade or GRADE, 84): return True
    return False

def _pull(q):
    """warm-up / check: 'text <p class="big">boxes</p>' becomes one answer line (Teacher: numbers about the size of the boxes)."""
    t = q.strip()
    if 'class="box' in t and not re.search(r'<(p|div|svg|table)\b', t) and len(_text(t)) <= 70: return f'<p class="big">{t}</p>'
    m = re.match(r'^((?:[^<]|<b>[^<]*</b>|<i>[^<]*</i>){1,60}?)\s*<p class="big">(.*?)</p>$', t, re.S)
    if not m or '<' in re.sub(r'</?(b|i)>', '', m.group(1)) or 'class="box' not in m.group(2): return q
    return f'<p class="big">{m.group(1).strip()} {m.group(2)}</p>'


def _vis(q):
    """Warm-up / check content: wrap a bare <svg> in a .vis box so it can grow."""
    if '<svg' in q and 'class="vis"' not in q:
        o = RH.outer_svg(q)
        if o: q = q.replace(o, f'<div class="vis">{o}</div>', 1)
    return q


DRAFT_BANNER_JS = """
(function () {   // draft check: shows page count and overflow on screen, for a browser without print-to-PDF
  function go() {
    if (!window.__done) return setTimeout(go, 200);
    const pages = [...document.querySelectorAll('.page')];
    const over = pages.map((p, i) => { const b = p.querySelector('.pbody'); return b && b.scrollHeight > b.clientHeight + 2 ? (i + 1) + ' by ' + ((b.scrollHeight - b.clientHeight) * 25.4 / 96).toFixed(0) + 'mm' : 0; }).filter(Boolean);
    pages.forEach((p, i) => { if (over.some(o => parseInt(o) === i + 1)) p.style.outline = '6px solid red'; });
    const d = document.createElement('div'); d.id = 'draftReport';
    d.style.cssText = 'position:sticky;top:0;z-index:9;background:#222;color:#fff;font:16px sans-serif;padding:8px 12px';
    d.textContent = 'DRAFT SHEET CHECK: ' + pages.length + ' pages; overflow: ' + (over.length ? 'page ' + over.join(', ') : 'none') + '; level ' + document.body.dataset.level;
    document.body.prepend(d);
  }
  go();
})();
"""


def build_draft_html(L, html_path):
    """No Chrome here: write the sheet as a web page (fonts beside it) to check in a browser. Chrome prints the real PDF later."""
    t = build_html(L).replace(RS.FONTS, '../_kit/fonts/')
    t = t.replace('</body></html>', f'<script>{DRAFT_BANNER_JS}</script></body></html>')
    open(html_path, 'w', encoding='utf-8').write(t)
    return {'map': [], 'pages': 0, 'youdoPage': 0, 'overflow': [], 'draft': True}


def build_pdf(L, pdf_path):
    if os.environ.get('NOCHROME'):
        return build_draft_html(L, os.path.join(os.path.dirname(pdf_path), 'sheet-draft.html'))
    if not os.environ.get('SHEET_CHROME'):          # the built-in PDF builder (WeasyPrint, no Chrome); SHEET_CHROME=1 for print_sheet.js
        import render_sheet_weasy
        return render_sheet_weasy.build_pdf(L, pdf_path)
    with tempfile.NamedTemporaryFile('w', suffix='.html', dir=B, delete=False, encoding='utf-8') as f:
        f.write(build_html(L)); tmp = f.name
    try:
        r = subprocess.run(['node', PRINT_JS, tmp, pdf_path], capture_output=True, text=True, timeout=180)
        if r.returncode: raise RuntimeError(r.stderr or r.stdout)
        return json.loads(r.stdout.strip().splitlines()[-1])
    finally:
        os.remove(tmp)


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(B, 'out')
    os.makedirs(out, exist_ok=True)
    want = set(sys.argv[2:])
    for L in LESSONS:
        if want and L['id'] not in want: continue
        rep = build_pdf(L, os.path.join(out, f'{L["id"]} - Student.pdf'))
        print(L['id'], rep)
