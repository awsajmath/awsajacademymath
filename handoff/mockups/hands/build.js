// node build.js : writes hands.html and pk4-q1.html here and screenshots them to hands.png and pk4-q1.png
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const H = require('./hands.js');
const D = __dirname, R = path.join(D, '../../../lessons/');
const TONES = [['light', 'Light'], ['brown', 'Brown'], ['dark', 'Dark brown']];
const SIDES = [['R', 'right hand (thumb on the right)'], ['L', 'left hand (thumb on the left)']];
const WORD = ['0 (fist)', '1', '2', '3', '4', '5'];
const CSS = `
@font-face { font-family: Lexend; font-weight: 400; src: url('../../../lessons/_kit/fonts/lexend-latin-400-normal.woff'); }
@font-face { font-family: Lexend; font-weight: 700; src: url('../../../lessons/_kit/fonts/lexend-latin-700-normal.woff'); }
@font-face { font-family: Andika; font-weight: 700; src: url('../../../lessons/_kit/fonts/andika-latin-700-normal.woff'); }
:root { --ink: #111; --muted: #5a6470; --rule: #c9d1da; }
* { box-sizing: border-box; } html, body { margin: 0; background: #fff; color: var(--ink); }
body { width: 210mm; padding: 9mm 11mm 12mm; font: 400 9.5pt/1.35 Lexend, sans-serif; }
h1 { font: 700 17pt/1.2 Lexend, sans-serif; margin: 0 0 1.5mm; } h2 { font: 700 12pt Lexend, sans-serif; margin: 6mm 0 1mm; border-top: 0.6mm solid #222; padding-top: 2.5mm; }
.lede { color: var(--muted); margin: 0 0 3mm; } .rowlab { font: 700 8.5pt Lexend, sans-serif; margin: 2.5mm 0 0.8mm; }
.row { display: flex; gap: 2mm; align-items: flex-end; flex-wrap: wrap; }
.row figure { margin: 0; text-align: center; } .row figcaption { font: 700 8pt Lexend, sans-serif; color: var(--muted); }
.row svg { display: block; }
.card { border: 0.3mm solid var(--rule); border-radius: 1.5mm; padding: 1mm; }
.prompt { font: 700 13pt Andika, sans-serif; margin: 1mm 0 2mm; } .num { display: inline-block; background: #1f5fa8; color: #fff; border-radius: 50%;
  width: 7mm; height: 7mm; text-align: center; line-height: 7mm; margin-right: 2mm; font-size: 10pt; }
.q { margin-bottom: 4mm; } .q .lab { font: 700 9pt Lexend, sans-serif; margin: 2mm 0 1mm; } .q .lab small { font-weight: 400; color: var(--muted); }
`;
const page = (title, body) => `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>${title}</title><style>${CSS}</style></head><body>${body}</body></html>`;

// ---- hands.html: every hand at print size (2.5 cm tall) and large (4 cm tall)
const svgH = (n, tone, side, mm) => H.hand(n, { tone, side, attrs: `style="height:${mm}mm;width:${(mm * 118 / 140).toFixed(2)}mm"` });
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
<p class="lede">Original drawings. Palm toward you, wrist at the bottom. 1 index; 2 index and middle in a V; 3 adds the ring finger;
4 all four fingers, thumb folded across the palm; 5 open hand, thumb out to the side. Folded fingers curl down into the palm
(their nails show) with the thumb resting across them. Three skin tones, each with a darker outline of the same hue; right and left hands.</p>
<h2>Print size: 2.5 cm tall</h2>${block(25)}
<h2>Large: 4 cm tall</h2>${block(40)}`));

// ---- pk4-q1.html: the PK4 Numbers 1, 2 & 3 pre-assessment Q1 card row, now and with the new hands
const src = fs.readFileSync(path.join(R, 'tests/pk-numbers-1-2-3/standard-pre.html'), 'utf8');
const row = src.match(/<svg data-wp="1"[\s\S]*?<\/svg>/)[0];
const cardStart = row.indexOf('<g transform="translate(252.00,0.00)');
const innerStart = row.indexOf('<g transform="translate(19.45,13.00)', cardStart);
let depth = 0, i = innerStart, innerEnd = -1;            // find the end of the old hand's <g>
const re = /<g\b|<\/g>/g; re.lastIndex = innerStart;
for (let m; (m = re.exec(row));) { depth += m[0] === '</g>' ? -1 : 1; if (depth === 0) { innerEnd = m.index + 4; break; } }
const withHand = (tone, side) => {
  const hs = H.hand(2, { tone, side }).replace('<svg ', '<svg x="13" y="9" width="80" height="91" ');   // keeps the 118:140 shape
  return row.slice(0, innerStart) + hs + row.slice(innerEnd);
};
const prompt = '<div class="prompt"><span class="num">1</span>Circle the cards that show 2.</div>';
fs.writeFileSync(path.join(D, 'pk4-q1.html'), page('PK4 Q1 Hands', `<h1>PK4 Numbers 1, 2 &amp; 3 unit pre-assessment, Q1</h1>
<p class="lede">The card row at its printed size (177.8 mm wide; each card 36.7 mm, the hand about 32 mm tall). Answer: the 2 stars and the hand showing 2.</p>
<div class="q"><div class="lab">Now <small>(current drawing)</small></div>${prompt}<div class="card">${row}</div></div>
<div class="q"><div class="lab">New: light skin, right hand</div>${prompt}<div class="card">${withHand('light', 'R')}</div></div>
<div class="q"><div class="lab">New: brown skin, right hand</div>${prompt}<div class="card">${withHand('brown', 'R')}</div></div>
<div class="q"><div class="lab">New: dark brown skin, left hand</div>${prompt}<div class="card">${withHand('dark', 'L')}</div></div>`));

(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const ctx = await b.newContext({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  for (const f of ['hands', 'pk4-q1']) {
    await p.goto('file://' + path.join(D, f + '.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(D, f + '.png'), fullPage: true }); console.log(f + '.png');
  }
  await b.close();
})();
