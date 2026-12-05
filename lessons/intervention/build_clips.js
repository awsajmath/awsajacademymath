// The paperclips of the Intervention pathway (Tim, 5 Dec: "the paper clips attached to every lesson in the weekly pacing").
// Every intervention lesson gets the same outside resources its lesson has in the grade level Weekly Pacing paperclip, read
// from the home app itself (index.html: the same ResBadge panel the Weekly Pacing opens), so the links are never typed by hand.
// Kept: the White Rose files (teach the lesson, pupil practice, instructional assistant, extra), the short White Rose PD
// videos, the White Rose login, Twinkl, the MathWorksheets4Kids (WR4K) sheets, IXL skills and the standards.
// Left out: the READY box (presentation, student sheet, print, extra practice: already buttons on the row) and the Tools
// (recorded in handoff/intervention-look/TOOLS.csv, as ideas for future lessons and problems).
//   python3 -m http.server PORT   (at the repo root)   then   NODE_PATH=$(npm root -g) node lessons/intervention/build_clips.js PORT
// Writes lessons/intervention/clips.json, handoff/intervention-look/TOOLS.csv and handoff/intervention-look/missing_clips.json.
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841);
const ROOT = path.resolve(__dirname, '../..');
const SRC = { W: 'White Rose', T: 'Toy Theater', P: 'Polypad', M: 'Math Learning Center', B: 'MathsBot', D: 'Didax' };   // the tool pills' source letter
const ONLY = (process.argv.find(a => a.startsWith('--only=')) || '').slice(7);

(async () => {
  const pw = JSON.parse(fs.readFileSync(path.join(__dirname, 'pathways.json'), 'utf8'));
  const ix = {}; JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/index.json'), 'utf8')).lessons.forEach(l => { ix[l.id] = l; });
  const want = [];   // [id, path] of every intervention lesson, in ladder order
  pw.strands.forEach(s => s.rungs.forEach(r => r.steps.forEach(st => st.lessons.forEach(id => { if (ix[id] && !want.some(w => w[0] === id)) want.push([id, ix[id].path]); }))));
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
  const p = await ctx.newPage();
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await p.goto(`http://127.0.0.1:${PORT}/index.html`); await p.waitForSelector('#maTop', { timeout: 30000 });
  // each built lesson -> the first Weekly Pacing entry that opens it (the same ResBadge props as the Weekly Pacing cell)
  const map = await p.evaluate(() => {
    const out = {}, slug = x => String(x).replace(/\/$/, '').split('/').pop();
    for (const g of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) {
      const pg = PAC.grades[g]; if (!pg) continue;
      for (const w of pg.weeks || []) for (const tr of ['standard', 'priority', 'essential']) (((w.t || {})[tr] || {}).st || []).forEach(st => {
        if (!st || !st.n || st.f === 'exam' || st.f === 'map' || st.s === 'SUP') return;
        const gid = st.g || g, cl = customLesson(gid, st.n, st.b == null ? undefined : st.b, st.s, st.wk);
        if (!cl) return; const k = slug(cl.path); if (out[k]) return;
        out[k] = st.f === 'committee' ? { gradeId: gid, title: st.n, unitName: '', flag: 'committee', wk: w.wk, from: g }
          : { gradeId: gid, block: st.b == null ? undefined : st.b, unitName: st.b == null ? ' ' : undefined, step: st.s, title: st.n, wk: w.wk, from: g, tk: trkTk(g, st) };
      });
    }
    return out;
  });
  // render the badge off screen, open its panel, open the MW4K list, and read the panel
  await p.evaluate(() => { const d = document.createElement('div'); d.id = 'clipHost'; d.style.cssText = 'position:fixed;left:20px;top:20px;z-index:99999;background:#fff'; document.body.appendChild(d); window.__clipRoot = ReactDOM.createRoot(d); });
  const clips = {}, tools = [], missing = [];
  for (const [id, lp] of want) {
    const k = lp.replace(/\/$/, '').split('/').pop();
    if (ONLY && k !== ONLY) continue;
    const props = map[k];
    if (!props) { missing.push({ id, path: lp, why: 'not in the Weekly Pacing' }); continue; }
    await p.evaluate(pr => { window.__clipRoot.render(React.createElement(ResBadge, pr)); }, props);
    await p.waitForTimeout(30);
    const opened = await p.evaluate(() => { const bt = [...document.querySelectorAll('#clipHost button')].find(x => /resources|click to open/i.test(x.title || '')) || document.querySelector('#clipHost button'); if (!bt) return false; bt.click(); return true; });
    if (!opened) { missing.push({ id, path: lp, why: 'no paperclip on its Weekly Pacing lesson' }); continue; }
    await p.waitForTimeout(40);
    const R = await p.evaluate(pr => {
      const P = document.querySelector('[data-respanel]'); if (!P) return null;
      // the MW4K (WR4K) sheets, from the same list the panel's MW4K button opens: [title, link, answer key link, grade]
      const W = typeof wsFind === 'function' ? wsFind(pr.gradeId, pr.unitName, pr.title) : null;
      const wl = l => (l || []).map(e => { const s = WSD.s[typeof e === 'number' ? e : e[0]]; return s ? [s[1], resFileUrl(s[0]), s[3] ? resFileUrl(s[3]) : '', s[2] || ''] : null; }).filter(Boolean);
      const ws = W ? { c: wl(W.c), p: wl(W.p), r: wl(W.r) } : null;
      const head = P.firstElementChild, sub = head ? (head.querySelector('.mono') || {}).textContent || '' : '';
      const body = P.children[1];
      const secs = [], tl = [];
      let cur = null;
      const isHead = e => e.classList && e.classList.contains('mono') && e.tagName === 'DIV' && !e.querySelector('a,button') && /^[A-Z0-9 ·/&+-]+$/.test(e.textContent.trim()) && e.textContent.trim().length > 3;
      const walk = e => {
        if (e.closest('[data-ready-box]')) return;            // presentation, student sheet, print, extra practice: on the row
        if (isHead(e)) { cur = { h: e.textContent.trim(), links: [], chips: [], note: '' }; secs.push(cur); return; }
        if (e.tagName === 'A' && e.href) { const t = e.textContent.replace(/\s+/g, ' ').trim(); (cur || (cur = { h: '', links: [], chips: [], note: '' }, secs.push(cur), cur)).links.push({ t, u: e.getAttribute('href'), tip: e.title || '' }); return; }
        if (e.tagName === 'BUTTON') { const t = e.textContent.replace(/\s+/g, ' ').trim(); if (cur && /STANDARDS/.test(cur.h) && t) cur.chips.push({ t, tip: e.title || '' }); return; }
        [...e.children].forEach(walk);
      };
      // the "no files" or "build" note at the top of a lesson block
      const notes = [...body.querySelectorAll('div')].filter(d => !d.children.length && /White Rose has no file|still needs to be made|This CCSS lesson is built|whole-block resources/.test(d.textContent)).map(d => d.textContent.trim());
      [...body.children].forEach(walk);
      return { sub: sub.trim(), notes, secs, ws };
    }, props);
    await p.evaluate(() => { window.__clipRoot.render(null); document.querySelectorAll('[data-respanel]').forEach(x => x.remove()); });
    if (!R) { missing.push({ id, path: lp, why: 'the paperclip did not open' }); continue; }
    // sort the sections: tools out (to TOOLS.csv) but Twinkl, the WR4K list and the White Rose login stay
    const keep = [];
    R.secs.forEach(s => {
      if (/^TEACHING TOOLS/.test(s.h)) {
        const tw = [], wr = [];
        s.links.forEach(l => { if (/TWINKL/.test(l.t)) tw.push(l); else if (/whiteroseeducation\.com\/account/.test(l.u)) wr.push(l); else tools.push([id, ix[id].grade, ix[id].title, l.t.slice(1), SRC[l.t[0]] || '', l.u]); });
        if (wr.length) keep.push({ h: 'WHITE ROSE MATHS', links: wr });
        if (tw.length) keep.push({ h: 'TWINKL', links: tw });
        return;
      }
      if (/^(STANDARDS)/.test(s.h)) { keep.push({ h: s.h, chips: s.chips.map(c => c.t).filter(t => /^(EE\.)?[0-9K][A-Z0-9.]*\.[A-Z0-9.]+$/.test(t)) }); return; }
      if (/^WORKSHEETS/.test(s.h)) return;
      if (s.links.length) keep.push({ h: s.h, links: s.links });
    });
    if (R.ws && (R.ws.c.length + R.ws.p.length + R.ws.r.length)) keep.splice(keep.findIndex(s => /^STANDARDS/.test(s.h)) < 0 ? keep.length : keep.findIndex(s => /^STANDARDS/.test(s.h)), 0, { h: 'WORKSHEETS · MATHWORKSHEETS4KIDS', ws: R.ws });
    const n = keep.reduce((a, s) => a + (s.links || []).length + (s.ws ? s.ws.c.length + s.ws.p.length + s.ws.r.length : 0), 0);
    if (!n) missing.push({ id, path: lp, why: 'its Weekly Pacing paperclip has no outside links (only the lesson, the Tools or nothing)' });
    clips[k] = { sub: R.sub, src: props.from + ' ' + props.wk + ': ' + props.title, notes: R.notes, secs: keep };
  }
  await b.close();
  const out = path.join(__dirname, 'clips.json');
  if (!ONLY) {
    fs.writeFileSync(out, JSON.stringify({ about: 'Built by lessons/intervention/build_clips.js from the grade level Weekly Pacing paperclips (index.html). Do not edit by hand.', clips }, null, 0) + '\n');
    const H = path.join(ROOT, 'handoff/intervention-look'); fs.mkdirSync(H, { recursive: true });
    const q = v => /[",\n]/.test(v) ? '"' + String(v).replace(/"/g, '""') + '"' : v;
    fs.writeFileSync(path.join(H, 'TOOLS.csv'), 'lesson_id,grade,lesson,tool,source,link\n' + tools.map(r => r.map(q).join(',')).join('\n') + '\n');
    fs.writeFileSync(path.join(H, 'missing_clips.json'), JSON.stringify(missing, null, 1) + '\n');
  } else console.log(JSON.stringify(clips, null, 1));
  console.log(`clips: ${Object.keys(clips).length} lessons, ${tools.length} tools, ${missing.length} missing`);
})();
