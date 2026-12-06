// The paperclips of the Intervention pathway (Tim, 5 Dec: "the paper clips attached to every lesson in the weekly pacing").
// Every intervention lesson gets the same outside resources its lesson has in the grade level Weekly Pacing paperclip, read
// from the home app itself (index.html: the same ResBadge panel the Weekly Pacing opens), so the links are never typed by hand.
// Kept: the White Rose files (teach the lesson, pupil practice, instructional assistant, extra), the short White Rose PD
// videos, the White Rose login, Twinkl, the MathWorksheets4Kids (WR4K) sheets, IXL skills and the standards.
// Lessons that are not in the Weekly Pacing (Tim, round 2) get links picked from the site's own data (their own White
// Rose step, the same title, or a reviewed same-standard pacing lesson). They carry no "check" mark; why each link was
// picked goes to handoff/intervention-look/picked_clips.json.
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
  const clips = {}, tools = [], missing = [], picks = [], picked = {};
  for (const [id, lp] of want) {
    const k = lp.replace(/\/$/, '').split('/').pop();
    if (ONLY && k !== ONLY) continue;
    let props = map[k], pick = null;
    if (!props) {
      // not in the Weekly Pacing (Tim, round 2): picked by the agent, from the site's own data only
      pick = await p.evaluate(([l]) => {
        const m = /WRM Year (\d) · (Autumn|Spring|Summer) Block (\d+) · Step (\d+)/.exec(l.wrm || '');
        const bName = (gid, b) => { const g = RES[gid]; return g.yn + ', ' + String(g.b[b].n).replace(/^\d+\s*/, '').replace(/ - /, ': ') ; };
        if (m) {   // the lesson's own White Rose step (its "wrm" source in lessons/index.json)
          const gid = Object.keys(RES).find(g => RES[g].yn === 'Year ' + m[1]);
          const b = gid && Object.keys(RES[gid].b).find(x => new RegExp('^\\d+ ' + m[2] + ' Block ' + m[3] + ' -').test(RES[gid].b[x].n));
          if (b && resFor(gid, b, m[4])) return { props: { gradeId: gid, block: b, step: m[4], title: l.title }, wr: 'its own White Rose step, from the lesson source: ' + bName(gid, b) + ', Step ' + m[4] };
        }
        // a White Rose step with exactly the same title (this grade, or a grade below it)
        const hit = resForEnrich(l.grade, l.title)[0];
        if (hit && hit.stepNo) return { props: { gradeId: hit.gid, block: hit.blockNo, step: hit.stepNo, title: l.title }, wr: 'a White Rose step with the same title: ' + bName(hit.gid, hit.blockNo) + ', Step ' + hit.stepNo };
        return { props: { gradeId: l.grade, title: l.title, unitName: ' ' }, wr: '' };
      }, [ix[id]]);
      props = Object.assign(pick.props, { from: 'agent pick', wk: '', own: ix[id].grade });
    }
    await p.evaluate(pr => { window.__clipRoot.render(React.createElement(ResBadge, pr)); }, props);
    await p.waitForTimeout(30);
    const opened = await p.evaluate(() => { const bt = [...document.querySelectorAll('#clipHost button')].find(x => /resources|click to open/i.test(x.title || '')) || document.querySelector('#clipHost button'); if (!bt) return false; bt.click(); return true; });
    if (!opened) { missing.push({ id, path: lp, why: 'no paperclip on its Weekly Pacing lesson' }); continue; }
    await p.waitForTimeout(40);
    const R = await p.evaluate(pr => {
      const P = document.querySelector('[data-respanel]'); if (!P) return null;
      // the MW4K (WR4K) sheets, from the same list the panel's MW4K button opens, with everything its page previews need
      // (home/wsprev.js, the code both paperclips use): {i: Drive file id (thumbnail, preview, link), t: title, g: grade,
      // k: answer key Drive id, n: the note on how it fits, c: "a" activity / "w" loose fit}
      const W = typeof wsFind === 'function' ? wsFind(pr.gradeId, pr.unitName, pr.title) : null;
      const wl = l => (l || []).map(e => AwsajWs.sheet(e, WSD.s)).filter(Boolean);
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
    if (pick) { picks.push({ id, k, lp, pick, R, keep }); continue; }
    const n = keep.reduce((a, s) => a + (s.links || []).length + (s.ws ? s.ws.c.length + s.ws.p.length + s.ws.r.length : 0), 0);
    if (!n) missing.push({ id, path: lp, why: 'its Weekly Pacing paperclip has no outside links (only the lesson, the Tools or nothing)' });
    clips[k] = { sub: R.sub, src: props.from + ' ' + props.wk + ': ' + props.title, notes: R.notes, secs: keep };
  }
  // the agent's picks (lessons not in the Weekly Pacing). Each section says where it came from (why, in picked_clips.json).
  // What is missing from the lesson's own render is borrowed from a Weekly Pacing lesson of the same grade with the same
  // first standard (the same skill elsewhere); nothing is typed by hand.
  const codesOf = id => String(ix[id].ccss || '').split(/,\s*/).filter(Boolean);
  const pacingSame = id => { const c = codesOf(id)[0]; if (!c) return [];
    return Object.keys(ix).filter(o => o !== id && ix[o].grade === ix[id].grade && codesOf(o)[0] === c && clips[ix[o].path.replace(/\/$/, '').split('/').pop()] && !picks.some(q => q.id === o))
      .map(o => [o, clips[ix[o].path.replace(/\/$/, '').split('/').pop()]]); };
  const ee = await p.evaluate(cs => { const out = {}; cs.forEach(c => { const e = EEM().byCC[c]; out[c] = e ? (e.ee || []).concat(e.refs || []).map(eeDisp) : []; }); return out; },
    [...new Set(picks.flatMap(q => codesOf(q.id)))]);
  const WRH = /^(TEACH THE LESSON|PUPIL PRACTICE|INSTRUCTIONAL ASSISTANT|EXTRA|TEACHER PD)/;
  // the agent's review of the automatic picks: a same-standard White Rose lesson that teaches a different skill is not
  // borrowed, and an IXL skill the title matcher found that is the wrong skill is dropped (the reason goes in pick.why)
  const NO_WR = { 'g4-place-value-10-times-and-one-tenth-of-a-digit-s-value': 1, 'g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30': 1,
    'g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models': 1, 'g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left': 1,
    'g5-divide-by-a-decimal': 1, 'g5-multiply-decimals-by-decimals': 1, 'g5-multiplication-as-scaling': 1, 'g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones': 1,
    'g4-measurement-word-problems-distance-time-mass-money-and-capacity': 1, 'g5-convert-customary-units-of-length-inches-feet-yards-miles': 1, 'g5-fraction-line-plots': 1,
    'g4-points-lines-line-segments-and-rays': 1, 'g3-properties-of-multiplication-commutative-identity-and-distributive': 1, 'g4-multi-step-word-problems-divide-and-interpret-the-remainder': 1,
    'g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words': 1 };
  const IXL_BORROW = { 'g2-solve-longer-by-problems-using-bar-models': 1, 'g2-solve-shorter-by-problems-using-bar-models': 1, 'g4-thousandths-as-fractions': 1 };   // reviewed: the same skill
  const NO_IXL = { 'g3-divide-a-1-digit-number-by-10': /DIVIDE BY 1:/, 'g3-divide-a-2-digit-number-by-10': /DIVIDE BY 2:/, 'g3-divide-a-1-or-2-digit-number-by-100': /DIVIDE BY 1:/,
    'g4-thousandths-as-fractions': /FRACTIONS OF A NUMBER/, 'g3-convert-between-pounds-and-pence': /CONVERT (BETWEEN PLACE VALUES|TO\/FROM A NUMBER)/,
    'g2-solve-one-step-word-problems-using-bar-models': /TWO-STEP/, 'g3-area-as-multiplication': /UNDERSTAND FRACTIONS/ };
  for (const q of picks) {
    const { id, k, lp, pick, R } = q; let keep = q.keep; const why = [], same = pacingSame(id), T = ix[id].title;
    const at = h => keep.findIndex(s => s.h === h);
    const put = (sec, before) => { const i = before ? keep.findIndex(s => before.test(s.h)) : -1; if (i < 0) keep.push(sec); else keep.splice(i, 0, sec); };
    // White Rose
    if (keep.some(s => WRH.test(s.h))) why.push('White Rose: ' + pick.wr + '.');
    else { const o = same.find(([, c]) => c.secs.some(s => /^TEACH THE LESSON/.test(s.h)));
      if (o && NO_WR[k]) why.push('White Rose: left empty. The nearest same-standard lesson in the Weekly Pacing ("' + ix[o[0]].title + '") teaches a different skill.');
      else if (o) { R.notes = []; R.sub = 'White Rose from a lesson with the same standard'; o[1].secs.filter(s => WRH.test(s.h)).reverse().forEach(s => keep.unshift(JSON.parse(JSON.stringify(s))));
        why.push('White Rose: borrowed from "' + ix[o[0]].title + '" (same grade, same standard ' + codesOf(id)[0] + ' in the Weekly Pacing: ' + o[1].src + ').'); }
      else why.push('White Rose: no step with this title or this standard, left empty.'); }
    if (at('WHITE ROSE MATHS') < 0 && keep.some(s => WRH.test(s.h))) put({ h: 'WHITE ROSE MATHS', links: [{ t: 'WRM LOGIN', u: 'https://whiteroseeducation.com/account/resources', tip: 'If a White Rose tool will not open, sign in to White Rose once on this device - the full suite is under My Account, Resources, Digital Tools' }] }, /^(TWINKL|PRACTICE|WORKSHEETS|STANDARDS)/);
    // Twinkl: the search for the lesson title, the same link every Weekly Pacing lesson has
    if (at('TWINKL') >= 0) why.push('Twinkl: a search for the lesson title (the same link every Weekly Pacing lesson has).');
    // IXL: the site's own IXL skill list, matched to the title; a bare IXL search is replaced by the same-standard lesson's skills
    let ix1 = keep.find(s => /IXL/.test(s.h)), dropped = [];
    if (ix1 && NO_IXL[k]) { dropped = ix1.links.filter(l => NO_IXL[k].test(l.t)).map(l => l.t.replace(/^\W+/, '')); ix1.links = ix1.links.filter(l => !NO_IXL[k].test(l.t));
      if (!ix1.links.length) { keep.splice(keep.indexOf(ix1), 1); ix1 = null; }
      why.push('IXL: dropped ' + dropped.join('; ') + ' (the title matcher\'s pick, a different skill).'); }
    const onlySearch = !ix1 || ix1.links.every(l => /ixl\.com\/search/.test(l.u));
    if (ix1 && !onlySearch) why.push('IXL: the skills the site matches to this title (' + ix1.links.map(l => l.t.replace(/^\W+/, '')).join('; ') + ').');
    else { const o = same.find(([, c]) => c.secs.some(s => /IXL/.test(s.h) && s.links.some(l => !/ixl\.com\/search/.test(l.u))));
      if (o && !IXL_BORROW[k]) why.push('IXL: not borrowed, the same-standard lesson ("' + ix[o[0]].title + '") has skills for a different skill.');
      if (o && IXL_BORROW[k]) { const s2 = JSON.parse(JSON.stringify(o[1].secs.find(s => /IXL/.test(s.h)))); s2.links = s2.links.filter(l => !/ixl\.com\/search/.test(l.u));
        if (ix1) keep[keep.indexOf(ix1)] = s2; else put(s2, /^(WORKSHEETS|STANDARDS)/);
        why.push('IXL: borrowed from "' + ix[o[0]].title + '" (same grade, same standard ' + codesOf(id)[0] + ').'); }
      else if (ix1) why.push('IXL: no skill matches, so a search of IXL for the lesson title (the link the site uses when it has no match).');
      else { const qq = T.replace(/\((?:US|UK)[^)]*\)/g, '').trim(); put({ h: 'PRACTICE · IXL', links: [{ t: '◆ SEARCH IXL', u: 'https://www.ixl.com/search?q=' + encodeURIComponent(qq), tip: 'No single IXL skill honestly fits this title, so this runs an IXL search for it - school subscription' }] }, /^(WORKSHEETS|STANDARDS)/);
        why.push('IXL: no right skill, so a search of IXL for the lesson title (the link the site uses when it has no match).'); } }
    // WR4K worksheets
    if (keep.some(s => s.ws)) why.push('Worksheets: the WR4K list the site has for this title.');
    else { const o = same.find(([, c]) => c.secs.some(s => s.ws));
      if (o) { put(JSON.parse(JSON.stringify(o[1].secs.find(s => s.ws))), /^STANDARDS/); why.push('Worksheets: borrowed from "' + ix[o[0]].title + '" (same grade, same standard ' + codesOf(id)[0] + ').'); }
      else why.push('Worksheets: no WR4K list for this title or standard, left empty.'); }
    // standards: the lesson's own codes (lessons/index.json) and their EE codes
    const st = keep.find(s => /^STANDARDS/.test(s.h)), own = codesOf(id);
    if (own.length) { const chips = [...new Set(own.concat(own.slice(0, 3).flatMap(c => ee[c] || [])))].filter(t => /^(EE\.)?[0-9K][A-Z0-9.]*\.[A-Z0-9.]+$/.test(t));
      if (st) st.chips = chips; else keep.push({ h: 'STANDARDS · CC + EE', chips }); why.push('Standards: the lesson\'s own codes.'); }
    else if (st) why.push('Standards: from its White Rose step.');
    const n = keep.reduce((a, s) => a + (s.links || []).length + (s.ws ? s.ws.c.length + s.ws.p.length + s.ws.r.length : 0), 0);
    if (!n) { missing.push({ id, path: lp, why: 'not in the Weekly Pacing, and no match found' }); continue; }
    // no "check" tag or explanation in the paperclip (Tim, 6 Dec: "get rid of the check buttons/explanations on the
    // paperclips"); why each link was picked is kept for the record in handoff/intervention-look/picked_clips.json
    clips[k] = { sub: R.sub, notes: R.notes.filter(x => !/still needs to be made|This CCSS lesson is built/.test(x)), secs: keep };
    picked[k] = why;
  }
  await b.close();
  const out = path.join(__dirname, 'clips.json');
  if (!ONLY) {
    fs.writeFileSync(out, JSON.stringify({ about: 'Built by lessons/intervention/build_clips.js from the grade level Weekly Pacing paperclips (index.html). Do not edit by hand.', clips }, null, 0) + '\n');
    const H = path.join(ROOT, 'handoff/intervention-look'); fs.mkdirSync(H, { recursive: true });
    const q = v => /[",\n]/.test(v) ? '"' + String(v).replace(/"/g, '""') + '"' : v;
    fs.writeFileSync(path.join(H, 'TOOLS.csv'), 'lesson_id,grade,lesson,tool,source,link\n' + tools.map(r => r.map(q).join(',')).join('\n') + '\n');
    fs.writeFileSync(path.join(H, 'missing_clips.json'), JSON.stringify(missing, null, 1) + '\n');
    fs.writeFileSync(path.join(H, 'picked_clips.json'), JSON.stringify(picked, null, 1) + '\n');
  } else console.log(JSON.stringify(clips, null, 1));
  console.log(`clips: ${Object.keys(clips).length} lessons, ${tools.length} tools, ${missing.length} missing`);
})();
