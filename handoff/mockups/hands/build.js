// node build.js : writes hands.html and pk4-q1.html here and screenshots them to hands.png and pk4-q1.png.
// It also writes compare.png (the reference worksheet hands next to the new ones, for internal comparison only) when
// the reference PDF and pdftoppm are available; the reference is rendered to a temp folder, never stored here.
//   HAND_REF_PDF=/path/to/grade-1-counting-writing-numbers-a.pdf node build.js
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const os = require('os');
const { execFileSync } = require('child_process');
const H = require('./hands.js');
const D = __dirname, R = path.join(D, '../../../lessons/');
const REF_PDF = process.env.HAND_REF_PDF || '/root/.claude/uploads/247b426d-efe3-5ac6-b30f-2318ca640a9a/d89a9266-grade-1-counting-writing-numbers-a.pdf';
const TONES = [['light', 'Light'], ['brown', 'Brown'], ['dark', 'Dark brown']];
const SIDES = [['R', 'right hand (thumb on the right)'], ['L', 'left hand (thumb on the left)']];
const WORD = ['0 (fist)', '1', '2', '3', '4', '5'];
const BOX = 160 / 151.4;                  // the drawing fills 151.4 of the 160-unit-tall box
const CSS = `
@font-face { font-family: Lexend; font-weight: 400; src: url('../../../lessons/_kit/fonts/lexend-latin-400-normal.woff'); }
@font-face { font-family: Lexend; font-weight: 700; src: url('../../../lessons/_kit/fonts/lexend-latin-700-normal.woff'); }
@font-face { font-family: Andika; font-weight: 700; src: url('../../../lessons/_kit/fonts/andika-latin-700-normal.woff'); }
:root { --ink: #111; --muted: #5a6470; --rule: #c9d1da; }
* { box-sizing: border-box; } html, body { margin: 0; background: #fff; color: var(--ink); }
body { width: 210mm; padding: 9mm 11mm 12mm; font: 400 9.5pt/1.35 Lexend, sans-serif; }
h1 { font: 700 17pt/1.2 Lexend, sans-serif; margin: 0 0 1.5mm; } h2 { font: 700 12pt Lexend, sans-serif; margin: 6mm 0 1mm; border-top: 0.6mm solid #222; padding-top: 2.5mm; }
.lede { color: var(--muted); margin: 0 0 3mm; } .rowlab { font: 700 8.5pt Lexend, sans-serif; margin: 2.5mm 0 0.8mm; }
.row { display: flex; gap: 1.2mm; align-items: flex-end; flex-wrap: wrap; }
.row figure { margin: 0; text-align: center; } .row figcaption { font: 700 8pt Lexend, sans-serif; color: var(--muted); }
.row svg { display: block; }
.card { border: 0.3mm solid var(--rule); border-radius: 1.5mm; padding: 1mm; }
.prompt { font: 700 13pt Andika, sans-serif; margin: 1mm 0 2mm; } .num { display: inline-block; background: #1f5fa8; color: #fff; border-radius: 50%;
  width: 7mm; height: 7mm; text-align: center; line-height: 7mm; margin-right: 2mm; font-size: 10pt; }
.q { margin-bottom: 4mm; } .q .lab { font: 700 9pt Lexend, sans-serif; margin: 2mm 0 1mm; } .q .lab small { font-weight: 400; color: var(--muted); }
.cmp { display: grid; grid-template-columns: 30mm repeat(5, 1fr); gap: 1.5mm 2mm; align-items: end; }
.cmp .lab { font: 700 8.5pt Lexend, sans-serif; align-self: center; } .cmp .lab small { display: block; font-weight: 400; color: var(--muted); }
.cmp .cell { display: flex; justify-content: center; align-items: flex-end; } .cmp .head { text-align: center; font: 700 10pt Lexend, sans-serif; }
.ref { background-repeat: no-repeat; outline: 0.3mm dashed #b33; outline-offset: 0.6mm; }
.warn { color: #b33; font-weight: 700; }
`;
const page = (title, body) => `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>${title}</title><style>${CSS}</style></head><body>${body}</body></html>`;

// ---- hands.html: every hand with the hand itself 2.5 cm tall (print) and about 3.8 cm tall (large)
const svgH = (n, tone, side, mm) => { const h = mm * BOX; return H.hand(n, { tone, side, attrs: `style="height:${h.toFixed(2)}mm;width:${(h * 0.75).toFixed(2)}mm"` }); };
function block(mm) {
  let h = '';
  for (const [t, tn] of TONES) for (const [s, sn] of SIDES) {
    h += `<div class="rowlab">${tn}, ${sn}</div><div class="row">`;
    for (let n = 0; n <= 5; n++) h += `<figure>${svgH(n, t, s, mm)}<figcaption>${WORD[n]}</figcaption></figure>`;
    h += '</div>';
  }
  return h;
}
fs.writeFileSync(path.join(D, 'hands.html'), page('Counting Hands', `<h1>Counting hands 0 to 5</h1>
<p class="lede">Original drawings. Palm toward you, wrist at the bottom. 1 index; 2 index and middle in a relaxed V; 3 adds the ring finger;
4 all four fingers, thumb folded across the palm; 5 open hand, thumb out to the side; 0 a fist. Folded fingers curl down into the palm
as rounded knuckles with the fingertips tucked, and the thumb lies across them. Soft shading in the skin's own hue, a warm outline a little
darker than the skin, faint joint creases. Three skin tones; right and left hands (mirror images).</p>
<h2>Print size: hand 2.5 cm tall</h2>${block(25)}
<h2>Large: hand 3.8 cm tall</h2>${block(38)}`));

// ---- pk4-q1.html: the PK4 Numbers 1, 2 & 3 pre-assessment Q1 card row, now and with the new hands
const src = fs.readFileSync(path.join(R, 'tests/pk-numbers-1-2-3/standard-pre.html'), 'utf8');
const row = src.match(/<svg data-wp="1"[\s\S]*?<\/svg>/)[0];
const cardStart = row.indexOf('<g transform="translate(252.00,0.00)');
const innerStart = row.indexOf('<g transform="translate(19.45,13.00)', cardStart);
let depth = 0, innerEnd = -1;            // find the end of the old hand's <g>
const re = /<g\b|<\/g>/g; re.lastIndex = innerStart;
for (let m; (m = re.exec(row));) { depth += m[0] === '</g>' ? -1 : 1; if (depth === 0) { innerEnd = m.index + 4; break; } }
const withHand = (tone, side) => {
  const hs = H.hand(2, { tone, side }).replace('<svg ', '<svg x="17" y="5" width="72" height="96" ');   // keeps the 120:160 shape
  return row.slice(0, innerStart) + hs + row.slice(innerEnd);
};
const prompt = '<div class="prompt"><span class="num">1</span>Circle the cards that show 2.</div>';
fs.writeFileSync(path.join(D, 'pk4-q1.html'), page('PK4 Q1 Hands', `<h1>PK4 Numbers 1, 2 &amp; 3 unit pre-assessment, Q1</h1>
<p class="lede">The card row at its printed size (177.8 mm wide; each card 36.7 mm, the hand about 30 mm tall). Answer: the 2 stars and the hand showing 2.</p>
<div class="q"><div class="lab">Now <small>(current drawing)</small></div>${prompt}<div class="card">${row}</div></div>
<div class="q"><div class="lab">New: light skin, right hand</div>${prompt}<div class="card">${withHand('light', 'R')}</div></div>
<div class="q"><div class="lab">New: brown skin, right hand</div>${prompt}<div class="card">${withHand('brown', 'R')}</div></div>
<div class="q"><div class="lab">New: dark brown skin, left hand</div>${prompt}<div class="card">${withHand('dark', 'L')}</div></div>`));

// ---- compare.html (temp folder): reference hands from the PDF next to the new ones, same hand height
// boxes: the reference hands on the page rendered at 300 dpi (x0, y0, x1, y1), and which hand (thumb side) each one is
const REFBOX = { 1: [255, 767, 439, 1172, 'L'], 2: [1741, 763, 1925, 1175, 'R'], 3: [241, 1328, 453, 1741, 'L'], 4: [231, 2437, 465, 2850, 'L'], 5: [1365, 1328, 1672, 1741, 'L'] };
function compareHtml(pagePng) {
  const HMM = 34, PX = 2550;                // hand height in mm; page width in px at 300 dpi
  let h = `<h1>Counting hands: reference and new</h1>
<p class="lede"><span class="warn">Internal comparison only.</span> Top row: the hands on Tim's K5 Learning worksheet, rendered from the PDF
(<span class="warn">reference, not for use</span>: a third party's copyrighted drawing). Below: the new original drawings, the same hand
(left or right) as each reference hand, all shown with the hand ${HMM} mm tall.</p><div class="cmp"><div></div>`;
  for (let n = 1; n <= 5; n++) h += `<div class="head">${n}</div>`;
  h += `<div class="lab warn">Reference, not for use<small>K5 Learning worksheet</small></div>`;
  for (let n = 1; n <= 5; n++) {
    const [x0, y0, x1, y1] = REFBOX[n], s = HMM / (y1 - y0);   // mm per px
    h += `<div class="cell"><div class="ref" style="width:${((x1 - x0) * s).toFixed(2)}mm;height:${HMM}mm;background-image:url('file://${pagePng}');` +
         `background-size:${(PX * s).toFixed(2)}mm auto;background-position:${(-x0 * s).toFixed(2)}mm ${(-y0 * s).toFixed(2)}mm"></div></div>`;
  }
  for (const [t, tn] of TONES) {
    h += `<div class="lab">New: ${tn.toLowerCase()}<small>original drawing</small></div>`;
    for (let n = 1; n <= 5; n++) h += `<div class="cell">${H.hand(n, { tone: t, side: REFBOX[n][4], attrs: `style="height:${(HMM * BOX).toFixed(2)}mm;width:${(HMM * BOX * 0.75).toFixed(2)}mm"` })}</div>`;
  }
  return page('Hands Compare', h + '</div>');
}

(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const ctx = await b.newContext({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  for (const f of ['hands', 'pk4-q1']) {
    await p.goto('file://' + path.join(D, f + '.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(D, f + '.png'), fullPage: true }); console.log(f + '.png');
  }
  if (fs.existsSync(REF_PDF)) {
    try {
      const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'handref-'));
      execFileSync('pdftoppm', ['-r', '300', '-png', '-singlefile', REF_PDF, path.join(tmp, 'page')], { stdio: 'ignore' });
      const html = path.join(D, '.compare.tmp.html');           // next to the fonts' relative path; removed below
      fs.writeFileSync(html, compareHtml(path.join(tmp, 'page.png')));
      await p.setViewportSize({ width: 794, height: 400 });      // the page is shorter than A4: shoot just the content
      await p.goto('file://' + html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
      await p.screenshot({ path: path.join(D, 'compare.png'), fullPage: true }); console.log('compare.png');
      fs.unlinkSync(html); fs.rmSync(tmp, { recursive: true, force: true });
    } catch (e) { console.log('compare.png skipped: ' + e.message); }
  } else console.log('compare.png skipped: no reference PDF (set HAND_REF_PDF)');
  await b.close();
})();
