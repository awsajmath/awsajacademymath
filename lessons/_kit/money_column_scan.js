// M16 scan: every money and decimal addition / subtraction problem with Steps, in all grades, and how many get the
// decimal column Steps (lessons/player/probsteps.js decAtoms). No server: the repo is served through page routes.
//   node lessons/_kit/money_column_scan.js [--write] [--json out.json] [--only slug,slug]
// --write writes the counts to handoff/money-column/LIST.md.
require('./handoff/team/tests/teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..', '..');
const args = process.argv.slice(2), WRITE = args.includes('--write'), JOUT = args.includes('--json') ? args[args.indexOf('--json') + 1] : '';
const ONLY = args.includes('--only') ? args[args.indexOf('--only') + 1].split(',') : null;
const CT = { '.html': 'text/html', '.js': 'application/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf' };
async function serve(r) { const u = decodeURIComponent(new URL(r.request().url()).pathname); let f = path.join(ROOT, u);
  try { if (fs.statSync(f).isDirectory()) f = path.join(f, 'index.html'); } catch (e) { return r.fulfill({ status: 404, body: '' }); }
  r.fulfill({ status: 200, body: fs.readFileSync(f), headers: { 'content-type': CT[path.extname(f)] || 'application/octet-stream' } }); }
// lessons whose problem text has a decimal or money amount (the rest cannot have one)
function candidates() {
  return fs.readdirSync(path.join(ROOT, 'lessons')).filter(d => /^(pk|k|g[1-5])-/.test(d) && fs.existsSync(path.join(ROOT, 'lessons', d, 'index.html'))).filter(d => {
    if (ONLY) return ONLY.includes(d);
    let s = fs.readFileSync(path.join(ROOT, 'lessons', d, 'index.html'), 'utf8');
    s = s.replace(/<style[\s\S]*?<\/style>|<script[\s\S]*?<\/script>/g, '').replace(/<b class="gdp"[^>]*>\s*\.\s*<\/b>/g, '.').replace(/<[^>]+>/g, ' ');
    return /\d\.\d|QR\s?\d|riyals?\b|dirhams?\b/.test(s);
  }).sort();
}
// in the page: each problem with Steps, its words, its numbers and the picture its Steps draw
const PROBE = async () => {
  const S = window.AwsajSteps, out = [];
  for (const x of S.list()) {
    let r = null; try { r = await Promise.race([S._resolve(x.q), new Promise(z => setTimeout(() => z('timeout'), 8000))]); } catch (e) { }
    const it = S._item(x.q), d = it && it.data; if (!d) { out.push({ q: x.q, none: true, r }); continue; }
    const m = d.model || {};
    out.push({ q: x.q, from: d.src.from, prompt: String(d.src.prompt || '').slice(0, 300), answer: String(d.src.answer || '').slice(0, 120),
      lesson: (d.src.lesson || d.src.steps || []).map(s => (s.text || '') + (s.change ? ' (' + s.change + ')' : '')).join(' | ').slice(0, 400),
      vis: m.kind === 'parts' ? m.parts.map(p => p && p.vis).join('+') : m.kind, col: !!m.dec, decWhy: d.src.decSkip || '' });
  }
  return out;
};
// a money or decimal add / subtract problem with two numbers: its words (or its steps) add or take away two amounts, at
// least one with a decimal point or in riyals (QR)
const AMT = '(?:QR\\s*)?\\d+(?:\\.\\d+)?';
function classify(p) {
  const P = (p.prompt || '').replace(/[−–]/g, '-'), A = p.answer || '', all = P + ' ' + p.lesson;
  const amts = [...P.replace(/(\d),(?=\d{3})/g, '$1').matchAll(/(QR\s*)?(\d+(?:\.\d+)?)/g)].map(m => ({ qr: !!m[1], dec: /\./.test(m[2]), v: +m[2] }));
  const money = /QR\s*\d|riyal/i.test(P), dec = amts.some(a => a.dec) || (money && /^\s*(=\s*)?(QR\s*)?\d+\.\d+\s*$/.test(A));
  const apart = /QR\s*\d+\s+and\s+\d+\s*dh/i.test(P);   // QR 3 and 45 dh: riyals and dirhams written apart (G3)
  if (!dec && !apart) return null;   // whole riyals (QR 25 + QR 50) are whole-number problems
  const sign = new RegExp(`${AMT}(?:\\s+and\\s+\\d+\\s*dh)?\\s*[-+]\\s*${AMT}`).test(P);
  const words = /\b(total|altogether|in all|sum|add|more than|less than|left|change|spend|spends|spent|difference|how much more|how much less|costs? .* and|buys?|pays?)\b/i.test(P);
  if (!sign && !words) return null;
  if (/[×÷*\/]|\btimes\b|\beach\b|\bround|\bestimate|\bnearest|\bcompare|[<>]/i.test(P) && !sign) return null;
  return { money, dec: dec || apart, sign };
}
(async () => {
  const L = candidates(), b = await chromium.launch(), rows = [], N = 6;
  let i = 0;
  async function worker() {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); await ctx.route(/^http:\/\/local\//, serve);
    while (i < L.length) { const slug = L[i++]; const p = await ctx.newPage();
      try { await p.goto(`http://local/lessons/${slug}/index.html?bar=simple`, { timeout: 30000 });
        await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 30000 });
        const res = await p.evaluate(PROBE); res.forEach(r => { const c = classify(r); if (c) rows.push(Object.assign({ slug, grade: slug.split('-')[0] }, r, c)); });
      } catch (e) { console.error('  skip', slug, e.message.split('\n')[0]); }
      await p.close(); }
    await ctx.close();
  }
  await Promise.all(Array.from({ length: N }, worker)); await b.close();
  rows.sort((x, y) => (x.slug + x.q).localeCompare(y.slug + y.q));
  const G = ['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5'], by = {};
  G.forEach(g => by[g] = { all: 0, money: 0, dec: 0, col: 0, rows: [] });
  rows.forEach(r => { const o = by[r.grade]; o.all++; if (r.money) o.money++; else o.dec++; if (r.col) o.col++; o.rows.push(r); });
  let md = `# M16: money and decimal addition / subtraction, column Steps\n\nMade by \`node lessons/_kit/money_column_scan.js --write\` (${new Date().toISOString().slice(0, 10)}). ` +
    `Scans every lesson slide problem with Steps (${L.length} lessons whose problems show a decimal or a money amount) and counts the money (QR) and ` +
    `decimal add / subtract problems with two amounts; "column" is how many now get the decimal column Steps (points lined up, right to left, the point ` +
    `brought straight down, the answer last).\n\n| Grade | Problems | Money (QR) | Decimal | Column Steps | Other Steps |\n|---|---|---|---|---|---|\n`;
  G.forEach(g => { const o = by[g]; md += `| ${g.toUpperCase()} | ${o.all} | ${o.money} | ${o.dec} | ${o.col} | ${o.all - o.col} |\n`; });
  const T = rows.length, TC = rows.filter(r => r.col).length;
  md += `| All | ${T} | ${rows.filter(r => r.money).length} | ${rows.filter(r => !r.money).length} | ${TC} | ${T - TC} |\n\n`;
  const RS = [...new Set(rows.filter(r => !r.col).map(r => r.decWhy || 'not two amounts added or taken away'))].sort();
  md += `## Why the other problems keep their own Steps (problems per grade)\n\n| Reason | ${G.map(g => g.toUpperCase()).join(' | ')} |\n|---|${G.map(() => '---').join('|')}|\n`;
  RS.forEach(w => { md += `| ${w} | ${G.map(g => by[g].rows.filter(r => !r.col && (r.decWhy || 'not two amounts added or taken away') === w).length).join(' | ')} |\n`; });
  md += `\n## Not on the column Steps (and why)\n\n`;
  rows.filter(r => !r.col).forEach(r => { md += `- ${r.slug} ${r.q}: ${r.prompt.replace(/\|/g, '/').slice(0, 110)} — ${r.decWhy || 'not two amounts added or taken away'} (now: ${r.vis})\n`; });
  md += `\n## On the column Steps\n\n`;
  rows.filter(r => r.col).forEach(r => { md += `- ${r.slug} ${r.q}: ${r.prompt.replace(/\|/g, '/').slice(0, 110)}\n`; });
  console.log(md.split('\n## Not')[0]);
  if (JOUT) fs.writeFileSync(JOUT, JSON.stringify(rows, null, 1));
  if (WRITE) fs.writeFileSync(path.join(ROOT, 'handoff/money-column/LIST.md'), md);
})();
