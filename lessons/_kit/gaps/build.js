// node lessons/_kit/gaps/build.js [PLACES.json ...]    the hand-written files of this folder -> lessons/player/tk/gaps/<grade>.js (the steps, asked by tk/gapsteps.js)
// PLACES: [{ slug, q, words, key }] of problems that are new here; their marks (words and answer) are kept in marks.json, so the rest can be built again without them.
// --rows FILE writes the row changes (swap, add, off) for best_fixes_gaps.json: [{ slug, q, items: [[old tool, new tool or null]], add: [tool] }]
const fs = require('fs'), path = require('path'), { load } = require('./dsl.js'), OUT = path.resolve(__dirname, '../../player/tk/gaps'), MF = path.join(__dirname, 'marks.json');
const A = process.argv.slice(2), ri = A.indexOf('--rows'), ROWS = ri < 0 ? null : A.splice(ri, 2)[1], M = fs.existsSync(MF) ? JSON.parse(fs.readFileSync(MF)) : {};
const mark = t => { let h = 5381; for (let i = 0; i < t.length; i++) h = ((h * 33) ^ t.charCodeAt(i)) >>> 0; return h.toString(36); }, clean = t => t.replace(/★/g, '').replace(/\s+/g, ' ').trim();
A.forEach(f => JSON.parse(fs.readFileSync(f)).forEach(p => { M[p.slug + '|' + p.q] = p.mark ? [p.mark] : [...new Set([mark(clean(p.words + '|' + (p.key || ''))), mark(clean(p.words + '|'))])]; }));
const MEND = /^(c(3[1-9]|[4-9]\d)|d\d+)\.js$/;
const D = {}, rows = {}, put = []; let n = 0, twin = 0, lost = 0;
// toplines.json: the number sentence at the top, for tools that work through 2 or 3 ways: it names every way, so it fits the last picture too (27 Dec)
const TOP = JSON.parse(fs.readFileSync(path.join(__dirname, 'toplines.json'))), TOPS = new Set(), topEq = (e, kind) => typeof e === 'string' && kind === 'cnt' ? e.replace(/\*[^*]+\*/g, s => s.replace(/ /g, '_')) : e;
fs.readdirSync(__dirname).filter(f => f.endsWith('.js') && !['dsl.js', 'check.js', 'build.js'].includes(f)).sort((a, b) => a.localeCompare(b, 'en', { numeric: true })).forEach(f => load([path.join(__dirname, f)]).forEach(x => {
  const [slug, q] = x.id.split('|'), g = slug.split('-')[0], R = rows[x.id] = rows[x.id] || { slug, q, items: [], add: [] }, m = M[x.id];
  if (x.t === 'swap') { if (x.old !== x.k || !MEND.test(f)) R.items.push([x.old, x.k]); } else if (x.t === 'off') R.items.push([x.old, null]); else if (x.t === 'add') R.add.push(x.k);
  if (!x.work) return; if (!m) { lost++; console.log('no mark', x.id); return; }
  // a table's top line has 2 parts (before, answer): a third part was never shown, so the line is made of 2
  if (x.work.do === 'table' && x.work.eq && x.work.eq[2]) { const [p, a, z] = x.work.eq.map(t => t.replace(/&lt;/g, '<').replace(/&gt;/g, '>')); x.work.eq = /^[<>=]$|\d$/.test(a) || !p ? ['', [p, a, z].join(' ').replace(/ +([,:;.])/g, '$1').trim()] : [p, `${a}${/^[,:;.]/.test(z) ? '' : ' '}${z}`]; }
  // from c31.js on (and the d files), swap(id, 'tool', 'tool', work) mends steps the tool has already: first tells tk/gapsteps.js to ask these before the tool's own, so its button stays as it is
  if (x.t === 'swap' && x.old === x.k && MEND.test(f)) x.work.first = 1;
  if (TOP[x.id + '|' + x.k]) { x.work.eq = topEq(TOP[x.id + '|' + x.k], x.work.do); TOPS.add(x.id + '|' + x.k); }
  put.push([g, slug, q, m, x]); n++;
}));
// problems of a lesson with the same words and answer can stand for different pictures: their steps go by their place too ('youdo-3@mark')
const who = {}; put.forEach(([, slug, q, m]) => m.forEach(k => { (who[slug + '|' + k] = who[slug + '|' + k] || new Set()).add(q); }));
put.forEach(([g, slug, q, m, x]) => m.forEach(k => { const many = who[slug + '|' + k].size > 1, T = ((D[g] = D[g] || {})[slug] = D[g][slug] || {}), at = many ? q + '@' + k : k; (T[at] = T[at] || {})[x.k] = x.work; if (many) twin++; }));
fs.mkdirSync(OUT, { recursive: true }); fs.writeFileSync(MF, '{\n' + Object.keys(M).filter(k => rows[k]).sort().map(k => JSON.stringify(k) + ': ' + JSON.stringify(M[k])).join(',\n') + '\n}\n');
['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5'].forEach(g => { const T = D[g] || {}; fs.writeFileSync(path.join(OUT, g + '.js'), `// made by lessons/_kit/gaps/build.js: steps for first-three tools that had none (asked by tk/gapsteps.js)\nwindow.AwsajToolSteps = {\n${Object.keys(T).sort().map(s => JSON.stringify(s) + ': ' + JSON.stringify(T[s])).join(',\n')}\n};\n`); });
if (ROWS) fs.writeFileSync(ROWS, JSON.stringify(Object.values(rows).filter(r => r.items.length || r.add.length)));
console.log(n + ' steps, ' + twin + ' kept by their place, ' + lost + ' without a mark');
Object.keys(TOP).filter(k => !TOPS.has(k)).forEach(k => console.log('top line not used', k));
