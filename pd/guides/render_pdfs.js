// One-page A4 PDFs of the 10 guides, plus the booklet (a cover, then guides 1 to 10).
// Usage: python3 pd/guides/build_guides.py && node pd/guides/render_pdfs.js   (needs Playwright; merges with pypdf)
// Each guide starts at 10.4 pt and shrinks (text, then pictures) until it fits on one page.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const DIR = __dirname;
const G = JSON.parse(fs.readFileSync(path.join(DIR, 'guides.json'), 'utf8'));
const pages = buf => (buf.toString('latin1').match(/\/Type\s*\/Page(?!s)/g) || []).length;

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.emulateMedia({ media: 'print' });
  const out = [];
  for (const [n, slug] of G) {
    await p.goto('file://' + path.join(DIR, slug + '.html'), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    let fsz = 10.4, img = 62, buf, k = 0;
    for (;;) {
      await p.evaluate(([f, i]) => { document.body.style.setProperty('--pfs', f + 'pt'); document.body.style.setProperty('--imgh', i + 'mm'); }, [fsz, img]);
      buf = await p.pdf({ format: 'A4', printBackground: true, preferCSSPageSize: true });
      if (pages(buf) <= 1 || ++k > 40) break;
      if (img > 40) img -= 4; else fsz = Math.round((fsz - 0.2) * 10) / 10;
      if (fsz < 7.4) { console.log('  too long:', slug); break; }
    }
    const f = path.join(DIR, slug + '.pdf'); fs.writeFileSync(f, buf); out.push(f);
    console.log(`guide ${n}: ${pages(buf)} page, ${fsz} pt, pictures ${img} mm`);
  }
  // the booklet cover
  const rows = G.map(([n, , fun, title]) => `<li><span class="disc" style="width:11mm;height:11mm;font-size:15pt">${n}</span><span><b>${fun}</b><br><small>${title}</small></span></li>`).join('');
  await p.setContent(`<!DOCTYPE html><html><head><link rel="stylesheet" href="file://${DIR}/guides.css"><style>
    ol{list-style:none;padding:0;columns:2;column-gap:8mm}li{display:flex;gap:4mm;align-items:center;margin:0 0 5mm;break-inside:avoid;font-size:12pt}
    small{color:#6B6158;font-size:10pt}</style></head><body><main class="sheet">
    <div class="hero" style="--gc:#F6C96A;padding:8mm"><span class="disc" style="background:#1A1614;color:#F6C96A">A</span><div><p class="kick">Awsaj Academy Math · December 2026</p><h1 style="font-size:28pt">Reference guides</h1><p class="sub">Ten guides, one page each. Start with 1 and 2: the lesson and the pathways.</p></div></div>
    <ol>${rows}</ol>
    <div class="tips"><b>Online.</b> Every guide is also a web page, linked from the PD page on the site.</div></main></body></html>`, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const cover = path.join(DIR, '_cover.pdf');
  fs.writeFileSync(cover, await p.pdf({ format: 'A4', printBackground: true, preferCSSPageSize: true }));
  await b.close();
  const book = path.join(DIR, 'awsaj-math-reference-guides.pdf');
  execFileSync('python3', ['-c', `import sys,pypdf
w=pypdf.PdfWriter()
for f in sys.argv[2:]: w.append(f)
w.write(sys.argv[1])
print('booklet pages', len(pypdf.PdfReader(sys.argv[1]).pages))`, book, cover, ...out], { stdio: 'inherit' });
  fs.unlinkSync(cover);
})();
