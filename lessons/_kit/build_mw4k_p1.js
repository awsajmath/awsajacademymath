/* node lessons/_kit/build_mw4k_p1.js : home/mw4k_p1/<0 to 31>.json from lessons/_kit/mw4k_p1.jsonl
   (the numbers of every problem on every page of each MW4K sheet that a lesson links; read from the pages on 23 Dec).
   A source line: { id, t: type, p: [[numbers] or [type, numbers...]], at: [[x, y] of each printed problem number, parts of the page], n: names,
   need: what our tools cannot show yet, more: [{ p, at, n } of page 2, page 3, ...; {} for a page with nothing to open] }. Types: lessons/sheet/types.js. Only numbers and places: never a sheet's words or pictures.
   Built: a further page (more) leaves out at and f when they are the same as on page 1, and is 0 when it has nothing to open.
   Here each problem also gets its frame: from its number to the next number on the right and below.
   Checks: every problem makes good numbers, one place for each problem. --check: only check, and fail when the built files are old. */
const fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '../..'), { T, shard } = require('../sheet/types.js');
const OUT = path.join(ROOT, 'home/mw4k_p1'), only = process.argv.includes('--check'), S = Array.from({ length: 32 }, () => ({})), r = v => Math.round(v * 1000);
let n = 0, pages = 0, sheets = 0, bad = 0, none = 0; const fail = (...m) => { bad++; console.log('FAIL', ...m); };
function frames(at) {
  const X = 0.02, Y = 0.016, right = Math.max(0.95, ...at.map(a => a[0] + 0.05)), rows = [...new Set(at.map(a => a[1]))].sort((a, b) => a - b);
  const box = at.map(([x, y]) => { const sameRow = at.filter(b => Math.abs(b[1] - y) < 0.03 && b[0] > x + 0.06).map(b => b[0]), x2 = sameRow.length ? Math.min(...sameRow) - X - 0.006 : Math.min(0.97, right);
    const below = at.filter(b => b[1] > y + 0.012 && b[0] > x - 0.06 && b[0] < x2).map(b => b[1]); return { x, y, x2, y2: below.length ? Math.min(...below) - Y - 0.002 : null }; });
  // the last row is as tall as the row above it
  const hs = box.filter(b => b.y2).map(b => b.y2 - b.y).sort((a, b) => a - b), typ = hs.length ? hs[Math.floor(hs.length / 2)] : 0.5;
  return box.map(b => { const x = Math.max(0.005, b.x - X), y = Math.max(0.005, b.y - Y), y2 = b.y2 || Math.min(0.95, b.y + Math.max(typ, 0.05)); return [r(x), r(y), r(b.x2 - x), r(Math.max(0.03, y2 - y))]; });
}
// one page: its problems with their types, checked, and where they are
function page(o, g, name) {
  if (g.at.length < g.p.length) { fail(name, 'has', g.p.length, 'problems,', g.at.length, 'places'); return null; }
  const p = g.p.map((x, j) => { n++; const own = typeof x[0] === 'string' && T[x[0]] && x[0] !== o.t, v = own ? x : [o.t, ...(x[0] === o.t ? x.slice(1) : x)];
    try { const m = T[v[0]](...v.slice(1)); if (/NaN|undefined|Infinity|null/.test(JSON.stringify(m))) fail(name, 'problem', j + 1, v); } catch (e) { fail(name, 'problem', j + 1, v, e.message); } return v; });
  const at = g.at.slice(0, p.length), e = { at: at.map(a => a.map(r)), f: frames(at), p }; if (g.n) e.n = g.n; pages++; return e;
}
const near = (a, b) => a.length === b.length && a.every((x, i) => Math.abs(x[0] - b[i][0]) < 5 && Math.abs(x[1] - b[i][1]) < 5);
fs.readFileSync(path.join(__dirname, 'mw4k_p1.jsonl'), 'utf8').split('\n').forEach(l => {
  if (!l.trim()) return; const o = JSON.parse(l); sheets++; if (!o.p) { none++; return; }
  const e = page(o, o, o.id); if (!e) return; S[shard(o.id)][o.id] = e;
  if (o.more) e.more = o.more.map((g, i) => { if (!g.p) return 0; const m = page(o, g, `${o.id} page ${i + 2}`); if (m && near(m.at, e.at)) { delete m.at; delete m.f; } return m || 0; });
});
let old = 0; if (!only) fs.mkdirSync(OUT, { recursive: true });
S.forEach((d, i) => { const f = path.join(OUT, i + '.json'), s = JSON.stringify(d); if (only) { if (!fs.existsSync(f) || fs.readFileSync(f, 'utf8') !== s) old++; } else fs.writeFileSync(f, s); });
if (old) fail(old, 'files are old: run node lessons/_kit/build_mw4k_p1.js');
console.log(`${sheets} sheets, ${none} with no problem to open, ${pages} pages, ${n} problems, ${bad} wrong`); process.exit(bad ? 1 : 0);
