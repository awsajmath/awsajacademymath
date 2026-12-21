// node render.js PICS.json OUTDIR slug|q [slug|q ...]
// Before/after mockup per problem: left = the card's own Make it / See it text (what students saw before the type template),
// right = the type template's steps with pictures. Renders with resvg to PNG.
const fs = require('fs'), path = require('path');
const { Resvg } = require('@resvg/resvg-js');
const [, , IN, OUT, ...ids] = process.argv;
const all = JSON.parse(fs.readFileSync(IN, 'utf8'));
fs.mkdirSync(OUT, { recursive: true });
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
function wrap(s, n) { const w = String(s).split(/\s+/), L = []; let c = ''; for (const x of w) { if ((c + ' ' + x).trim().length > n) { if (c) L.push(c); c = x; } else c = (c + ' ' + x).trim(); } if (c) L.push(c); return L; }
function nest(svg, x, y, maxW) {
  const vb = /viewBox="([\d.\s-]+)"/.exec(svg); if (!vb) return { s: '', h: 0 };
  const [, , w, h] = vb[1].trim().split(/\s+/).map(Number);
  const sc = Math.min(1, maxW / w), W = w * sc, H = h * sc;
  const s = svg.replace(/^<svg\b[^>]*?>/, m => m.replace(/\swidth="[^"]*"/, '').replace(/\sheight="[^"]*"/, '').replace('<svg', `<svg x="${x}" y="${y}" width="${W}" height="${H}"`));
  return { s, h: H };
}
const CHIP = { make: ['Make it', '#2E7D32'], see: ['See it', '#1565C0'] };
for (const id of ids) {
  const [slug, q] = id.split('|');
  const p = all.find(x => x.slug === slug && x.q === q);
  if (!p) { console.error('missing', id); continue; }
  const W = 1400, col = 660, parts = [];
  let y = 30;
  parts.push(`<text x="30" y="${y + 10}" font-size="18" fill="#555">${esc(slug)} · ${esc(p.label || p.sec)} · mode ${esc(p.mode)}</text>`); y += 40;
  // big blue circled number + problem text
  parts.push(`<circle cx="52" cy="${y + 14}" r="22" fill="#1F4E8C"/><text x="52" y="${y + 22}" font-size="24" font-weight="700" fill="#fff" text-anchor="middle">1</text>`);
  for (const ln of wrap(p.text, 95)) { parts.push(`<text x="90" y="${y + 22}" font-size="22" fill="#222">${esc(ln)}</text>`); y += 30; }
  y += 48;
  const top = y;
  // before
  let yb = top;
  parts.push(`<text x="30" y="${yb}" font-size="24" font-weight="700" fill="#888">Before</text>`); yb += 30;
  for (const k of ['make', 'see']) {
    const L = (p.card || {})[k] || []; if (!L.length) continue;
    parts.push(`<rect x="30" y="${yb}" rx="14" width="110" height="30" fill="${CHIP[k][1]}"/><text x="85" y="${yb + 21}" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">${CHIP[k][0]}</text>`); yb += 58;
    L.forEach((s, i) => { wrap(`${i + 1}. ${s}`, 56).forEach(ln => { parts.push(`<text x="40" y="${yb}" font-size="20" fill="#333">${esc(ln)}</text>`); yb += 28; }); yb += 6; });
    yb += 10;
  }
  // the card's own pictures (dump.js --pics keeps them)
  (p.cardsvg || []).forEach(cs => { if (!/xmlns=/.test(cs)) cs = cs.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"'); const n = nest(cs, 40, yb, col - 40); parts.push(n.s); yb += n.h + 12; });
  // after
  let ya = top; const X = 30 + col + 50;
  parts.push(`<line id="divider" x1="${X - 25}" y1="${top - 20}" x2="${X - 25}" y2="${top + 2000}" stroke="#ccc" stroke-width="2"/>`);
  parts.push(`<text x="${X}" y="${ya}" font-size="24" font-weight="700" fill="#1F4E8C">After</text>`); ya += 30;
  const pics = p.pics || []; let pi = 0;
  for (const k of ['make', 'see']) {
    const L = p[k] || []; if (!L.length) continue;
    parts.push(`<rect x="${X}" y="${ya}" rx="14" width="110" height="30" fill="${CHIP[k][1]}"/><text x="${X + 55}" y="${ya + 21}" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">${CHIP[k][0]}</text>`); ya += 58;
    L.forEach((s, i) => {
      wrap(`${i + 1}. ${s}`, 56).forEach(ln => { parts.push(`<text x="${X + 10}" y="${ya}" font-size="20" fill="#333">${esc(ln)}</text>`); ya += 28; });
      const pic = pics[pi++]; if (pic) { const n = nest(pic, X + 10, ya, col - 20); parts.push(n.s); ya += n.h + 12; }
    });
    ya += 10;
  }
  const H = Math.max(yb, ya) + 30;
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" font-family="Lexend, Inter, sans-serif"><rect width="${W}" height="${H}" fill="#fff"/>${parts.join('')}</svg>`.replace(/<line id="divider"[^>]*y2="\d+"/, m => m.replace(/y2="\d+"/, `y2="${H - 20}"`));
  const png = new Resvg(svg, { font: { loadSystemFonts: true, defaultFontFamily: 'Inter' }, fitTo: { mode: 'width', value: W } }).render().asPng();
  const f = path.join(OUT, `${slug}__${q}.png`); fs.writeFileSync(f, png); console.log(f);
}
