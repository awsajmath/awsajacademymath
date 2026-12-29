// Does everything in a tool stand where it belongs? (Audit 3.0, 29 Dec 2026: the Scale tool drew the slide's own things beside the pans,
// some on the wrong side, and no check saw it.) Opens lessons in the real player, opens the Scale and the other tools that draw the slide's
// own things (AwsajSlide.cut) as a teacher does, from their Best tools button, and plays Show me to the end. Then
//   every thing cut from the slide must fill the place the tool gave it, and not lie beside it;
//   every thing on a scale must stand on its own pan: over the pan from side to side, with its foot on it.
//   node lessons/_kit/tool_place_check.js               the lessons in FEW (about a minute)
//   node lessons/_kit/tool_place_check.js --all         every lesson with such a tool
//   node lessons/_kit/tool_place_check.js NAME ...      these lessons
//   ... --only scale    one tool;  --csv FILE  the faults as a table;  --workers N  lessons open at the same time (4)
// Ends with 1 when there is a fault. One part of before_publish.py ("tools").
'use strict';
const fs = require('fs'), path = require('path');
const { openPages, lessons, ROOT } = require('./check_pages.js');
const FEW = ['g1-compare-mass', 'g2-compare-mass', 'g1-interpret-pictograms-2-5-and-10', 'pk-compare-mass'];
const TK = path.join(ROOT, 'lessons/player/tk'), CUTS = [...new Set(['scale', 'balance', ...fs.readdirSync(TK).filter(f => f.endsWith('.js') && f !== 'slidecolors.js' && /\.cut\(/.test(fs.readFileSync(path.join(TK, f), 'utf8'))).map(f => f.replace(/^m_|\.js$/g, ''))])];

// runs in the page -> { n: tools played, things, bad: [{ q, label, slide, tool, what }] }
async function work(keys) {
  const P = AwsajPlayer, wait = ms => new Promise(r => setTimeout(r, ms)), bad = [], out = { n: 0, things: 0, bad };
  const until = async f => { for (let i = 0; i < 80; i++) { try { if (f()) return true; } catch (e) { /* not yet */ } await wait(25); } return false; };
  const toc = typeof AwsajNav.toc === 'function' ? AwsajNav.toc() : AwsajNav.toc, seen = new Set();
  const box = L => { const R = L.map(e => e.getBoundingClientRect()).filter(r => r.width || r.height); return R.length ? { l: Math.min(...R.map(r => r.left)), r: Math.max(...R.map(r => r.right)), t: Math.min(...R.map(r => r.top)), b: Math.max(...R.map(r => r.bottom)) } : null; };
  const shapes = e => [...e.querySelectorAll('path, rect, circle, ellipse, polygon, polyline, line, text')].filter(x => !x.closest('defs, clipPath, mask'));
  const print = r => [...r.querySelectorAll('svg *')].length + '|' + shapes(r).slice(0, 60).map(e => { const b = e.getBoundingClientRect(); return Math.round(b.left) + ',' + Math.round(b.top); }).join(' ');
  const still = async r => { let a = '', n = 0; for (let i = 0; i < 40 && n < 3; i++) { await wait(60); const b = print(r); n = a === b ? n + 1 : 0; a = b; } };
  // close the tool, so that the next one opens as the first does: the slide gets smaller while the tool reads its things. With a tool
  // left open the slide stands still, and the fault of the audit does not show
  const settle = async () => { const S = () => { const r = P.slides[P.nav.cur()].getBoundingClientRect(); return Math.round(r.left) + ',' + Math.round(r.width); }; let a = '', n = 0; for (let i = 0; i < 40 && n < 4; i++) { await wait(40); const b = S(); n = a === b ? n + 1 : 0; a = b; } };
  const close = async () => { const x = [...document.querySelectorAll('button.tx[aria-label^="Close"]')].filter(b => b.offsetWidth); x.forEach(b => b.click()); if (x.length) await wait(500); await settle(); };
  for (const it of toc.flatMap(t => t.items)) {
    if (!it.key || it.slide == null || seen.has(it.key)) continue; seen.add(it.key);
    P.nav.go(it.slide, it.pick != null ? it.pick : -1); await until(() => P.currentProblem().key === it.key); await wait(150);
    const btns = () => [...document.querySelectorAll('.gbest-top .gbb')].filter(b => keys.includes(b.dataset.k)), N = btns().length;
    for (let j = 0; j < N; j++) {
      await close();
      const b = btns()[j]; if (!b) break; const k = b.dataset.k, put = what => bad.push({ q: it.key, label: it.label, slide: it.slide + 1, tool: k, what });
      const before = new Set(AwsajTK.live()), live = () => AwsajTK.live().filter(c => !before.has(c) && c.dplan && c.root.offsetWidth).pop();
      b.click(); if (!await until(live)) continue; out.n++; await wait(700);      // (without a Show me there is nothing to play). The first Next step comes after the slide got smaller, as a teacher's does: pressed at once, the fault does not show
      for (let s = 1; s < Math.min(12, live().dplan.steps.length); s++) { const x = live() && live().root.querySelector('[data-dm="next"]'); if (!x || !x.offsetWidth) break; x.click(); await wait(80); }
      const root = live() && live().root; if (!root) continue; await still(root);
      // 1. a thing cut from the slide fills the place it was given
      for (const c of root.querySelectorAll('svg.sl-cut')) {
        const M = c.parentElement.getScreenCTM(), v = n => +c.getAttribute(n), a = box(shapes(c)); if (!M || !a) { put('a thing from the slide is not drawn'); continue; }
        const f = { l: M.e + M.a * v('x'), t: M.f + M.d * v('y') }; f.r = f.l + M.a * v('width'); f.b = f.t + M.d * v('height'); out.things++;
        const w = f.r - f.l, h = f.b - f.t, tol = Math.max(6, .2 * Math.max(w, h)), off = Math.max(Math.abs(a.l - f.l), Math.abs(a.r - f.r), Math.abs(a.t - f.t), Math.abs(a.b - f.b));
        if (off > tol) { put(`a thing from the slide is drawn ${Math.round(off)} px away from its place (it is ${Math.round(w)} px wide)`); break; }
      }
      // 2. each side of the scale: the things over their pan, their foot on it
      if (!bad.some(x => x.q === it.key && x.tool === k)) for (const side of root.querySelectorAll('[data-side]')) {
        const pan = side.querySelectorAll(':scope > path')[1], p = pan && pan.getBoundingClientRect(); if (!p) continue;
        for (const t of side.querySelectorAll('[data-t]')) {
          const a = box(shapes(t).filter(e => e.tagName !== 'text')); out.things++; if (!a) { put('a thing on the scale is not drawn'); continue; }
          const m = (a.l + a.r) / 2, u = p.width / 224, S = [...side.querySelectorAll('[data-t]')], low = Math.max(...S.map(x => { const q = box(shapes(x).filter(e => e.tagName !== 'text')); return q ? q.b : -1e9; }));
          if (m < p.left || m > p.right || a.r > p.right + 12 * u || a.l < p.left - 12 * u) put('a thing stands beside its pan'); else if (Math.abs(low - p.top) > 16 * u) put(low < p.top ? 'a thing hangs in the air over its pan' : 'a thing has sunk through its pan'); else continue; break;
        }
      }
    }
  }
  return out;
}

const has = (s, keys) => { const t = fs.readFileSync(path.join(ROOT, 'lessons', s, 'index.html'), 'utf8'); return new RegExp('(?:&quot;|")k\\\\?(?:&quot;|"): ?\\\\?(?:&quot;|")(?:' + keys.join('|') + ')\\\\?(?:&quot;|")').test(t); };
async function main(A) {
  const opt = n => { const i = A.indexOf('--' + n); return i < 0 ? null : A.splice(i, 2)[1]; }, csv = opt('csv'), workers = +opt('workers') || 4, only = opt('only'), all = A.includes('--all'), names = A.filter(a => !a.startsWith('--'));
  const keys = only ? only.split(',') : CUTS, L = names.length ? names : all ? lessons().filter(s => has(s, keys)) : FEW, rows = [], t0 = Date.now(); let n = 0, things = 0, done = 0;
  const fail = await openPages(L, { workers, ready: () => window.AwsajAplus && AwsajAplus.ready && window.AwsajTK && window.AwsajNav, seconds: 400 }, async (slug, p) => {
    await p.evaluate(() => { try { AwsajPlayer.guide(true); } catch (e) { /* open already */ } }); await p.waitForTimeout(600);
    const r = await p.evaluate(work, keys); n += r.n; things += r.things; r.bad.forEach(b => { rows.push([slug, b.label, b.slide, b.tool, b.what]); console.log(`FAULT ${slug} slide ${b.slide} (${b.label}), ${b.tool}: ${b.what}`); });
    if (++done % 20 === 0) console.log(`${done} of ${L.length} lessons, ${Math.round((Date.now() - t0) / 1000)} seconds`);
  });
  fail.forEach(([s, e]) => console.log(`FAULT ${s} slide 0: the lesson could not be checked: ${e}`));
  if (csv) fs.writeFileSync(csv, '\ufeff' + [['lesson', 'problem', 'slide', 'tool', 'what is wrong'], ...rows].map(r => r.map(v => '"' + String(v).replace(/"/g, '""') + '"').join(',')).join('\n') + '\n');
  console.log(`tools: ${n} tools played in ${L.length} lessons, ${things} things looked at, ${rows.length + fail.length} faults (${Math.round((Date.now() - t0) / 1000)} seconds)`);
  return rows.length || fail.length || !n || !things ? 1 : 0;
}
module.exports = { FEW, CUTS };
if (require.main === module) main(process.argv.slice(2)).then(c => process.exit(c), e => { console.error(e); process.exit(1); });
