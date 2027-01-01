// Mastery Practice (player/mastery.js, _kit/mastery): every problem of the sample lessons: its slide fits, Show answer shows the
// answer, its Steps open and end on the answer, each Best tool opens with a Show me that ends on the answer; the PDF view has its pages.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/mastery_test.js PORT [slug]
//   SKILL=1: only the problems of the skill page (SKILL=first: only the first one of each type), without the PDF view
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require('./long_steps'), fs = require('fs'), path = require('path');
const PORT = process.argv[2] || 8123, ONLY = process.argv[3], DIR = path.join(__dirname, '../../../..');
const SL = fs.readdirSync(DIR).filter(d => fs.existsSync(path.join(DIR, d, 'mastery.js')) && /^(pk|k|g\d)-/.test(d) && (!ONLY || d.startsWith(ONLY)));
if (!ONLY && !process.env.ALL) SL.splice(0, SL.length, ...SL.filter((d, i) => i % 95 === 20));      // every lesson has it now: a sample of 10; ALL=1 runs every lesson (hours)
let ok = 0, bad = 0; const no = (t, m) => { bad++; console.log('  ✗', t, m); }, yes = () => { ok++; };
const core = s => { s = String(s); const cmp = /^[\d./ ]+ [<>=] [\d./ ]+$/.exec(s); if (cmp || /^[\d./ ]+(, [\d./ ]+)+$/.test(s)) return s; const sm = /^(?:Yes|No)\. ([\d.]+ \+ [\d.]+ = 1)\./.exec(s); if (sm) return sm[1]; s = s.replace(/^(?:No|Yes)\. [\d.,]+ rounds to ([\d.,]+)\.(?: .*)?$/, '$1').replace(/^(?:No|Yes)\. The number is ([\d,]+)\..*$/, '$1').replace(/^No\. .*?= ([^=]+?)\. .*$|^Yes\. .*= (.*)\.$/, '$1$2').replace(/^QR /, ''); return (s.match(/^(\d+ )?\d+\/\d+/) || [s.split(' ')[0]])[0]; };   // 1 2/5 L -> 1 2/5
const tidy = s => s.replace(/(\d\.\d*[1-9])0+(?!\d)/g, '$1').replace(/(\d)\.0+(?!\d)/g, '$1').replace(/ ,/g, ',').replace(/([\d.]+) and ([\d.]+) make 1\b/g, '$1 + $2 = 1');      // 0.40 is 0.4, 1.0 is 1; "0.9 and 0.1 make 1" says 0.9 + 0.1 = 1
async function lesson(b, l) {
  const w = {}; new Function('window', fs.readFileSync(path.join(DIR, l, 'mastery.js'), 'utf8'))(w);
  const M = w.MASTERY, SK = M.skill || [], KS = process.env.SKILL, NO = [].concat(...M.types.map(t => t.finish.concat(t.own)), M.exit).length,
    A = [].concat(...M.types.map(t => t.finish.concat(t.own)), M.exit, ...SK.map(t => t.own)).map((p, i) => ({ q: 'mastery-' + (i + 1), a: p.short || core(p.atext), t: p.text, full: p.short && p.atext, tools: p.tools, p })), firsts = SK.map(t => t.own[0]),
    P = !KS ? A : A.slice(NO).filter(x => KS !== 'first' || firsts.includes(x.p)); A.forEach(x => delete x.p);
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 160)));
  await ctx.addInitScript(() => { localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); localStorage.setItem('awsajPlayer:stemsIcan', 'on'); localStorage.setItem('awsajPlayer:tk:mode', '"show"'); });
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await p.goto(`http://127.0.0.1:${PORT}/lessons/${l}/index.html?layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
  await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && window.AwsajSteps && AwsajSteps.list().length, null, { timeout: 30000 }); await p.waitForTimeout(500);
  const n = await p.evaluate(() => AwsajSteps.list().filter(x => /^mastery-/.test(x.q)).length); if (n === A.length) yes(); else no(l, `${n} of ${A.length} problems have Steps`);
  for (const x of P) {
    const t = `${l.slice(0, 2)} ${x.q} "${x.t.slice(0, 44)}" (${x.a}):`;
    const r = await p.evaluate(async x => {
      const sl = ms => new Promise(r => setTimeout(r, ms)), S = AwsajPlayer.slides, i = S.findIndex(s => s.dataset.msq === x.q);
      const flat = h => { const d = document.createElement('div'); d.innerHTML = h; d.querySelectorAll('.fr, .sfrac, .ps-fr').forEach(f => { f.textContent = ' ' + [...f.children].map(k => k.textContent).join('/') + ' '; }); return d.textContent.replace(/⁄/g, '/').replace(/[\u200a\u00a0]/g, ' ').replace(/\s+/g, ' ').trim(); };
      AwsajPlayer.nav.go(i); await sl(450);
      // a busy computer fits the words to the slide late: measure once the slide is still
      const at = () => [...S[i].querySelectorAll('.prompt, .ms-two')].map(e => { const q = e.getBoundingClientRect(); return [q.top, q.bottom, q.right].map(Math.round).join(); }).join(' ');
      for (let k = 0, was = at(), same = 0; k < 20 && same < 3; k++) { await sl(120); const now = at(); same = now === was ? same + 1 : 0; was = now; }
      const s = S[i], out = { o: [], tools: [] }, cp = AwsajPlayer.currentProblem(); if (!cp || cp.key !== x.q) out.o.push('the guide shows ' + (cp && cp.key));
      const R = s.getBoundingClientRect(), bar = s.querySelector('.bar').getBoundingClientRect();
      s.querySelectorAll('.prompt, .ms-two, .ms-ck > div, .ms-two svg').forEach(e => { const q = e.getBoundingClientRect(); if (q.right > R.right || q.bottom > R.bottom + 1 || q.top < bar.bottom - 1) out.o.push('past the slide: ' + e.className); });
      s.querySelectorAll('.ms-two > div').forEach(d => { if (d.scrollHeight > d.clientHeight + 2 || d.scrollWidth > d.clientWidth + 2) out.o.push('does not fit its block'); });
      const ic = document.querySelector('#stemLayer .st-ican'); if (ic && ic.offsetHeight) out.o.push('the "I can" line is on the slide');      // teachers have it on, test browsers off
      out.ans = flat(s.querySelector('.answer').innerHTML);
      AwsajSteps.open(x.q); await sl(350); let st = AwsajSteps.state(); out.st = st && Object.assign({}, st);
      if (st) { for (let k = 0; k < 20; k++) { const a = JSON.stringify(AwsajSteps.state()); AwsajSteps.next(); await sl(30); if (JSON.stringify(AwsajSteps.state()) === a) break; } out.end = AwsajSteps.state(); const box = document.querySelector('.ps-win, .ps-ov, .ps-layer, #psteps'); out.words = flat((box || document.body).innerHTML.replace(/<\/(div|span)>(?=<(div|span) class="ps-n)/g, '</$1> ').replace(/<\/div>/g, ' </div>').replace(/\.<\//g, '. </')); document.querySelectorAll('.ps-big .ps-note').forEach(e => { if (e.scrollWidth > e.clientWidth + 2 || [...e.querySelectorAll('*')].some(k => k.getBoundingClientRect().right > e.getBoundingClientRect().right + 2)) out.o.push('a step runs past its box: ' + flat(e.innerHTML).slice(0, 80)); }); AwsajSteps.close(); }
      for (const c of x.tools) {
        AwsajTK.live().forEach(c => { const q = c.win && c.win.querySelector('.close,.pclose,.apx,[aria-label="Close"]'); if (q) q.click(); }); await sl(40);
        localStorage.setItem('awsajPlayer:tk:mode', '"show"'); AwsajAplus.openTool(AwsajPlayer.toolSwap(Object.assign({}, c))); await sl(450);
        const t = AwsajTK.live().filter(c => c.root.isConnected).pop(); if (!t || !t.dplan) { out.tools.push([c.k, t ? 'no Show me' : 'no tool']); continue; }
        const T = t.dplan.steps.map(z => flat(typeof z.say === 'function' ? z.say() : z.say || '')), last = T[T.length - 1] + ' ' + (t.dplan.eq ? flat(typeof t.dplan.eq === 'function' ? t.dplan.eq(true) : t.dplan.eq) : '');
        out.tools.push([c.k, '', T, last]);
      }
      return out;
    }, x);
    const has = s => new RegExp('(^|[^\\d.,/])' + tidy(x.a).replace(/[.+\/()\[\]{}]/g, '\\$&') + '(?:\\.0+)?(?![\\d/]|[.,]\\d)').test(tidy(String(s)).replace(/ ?\/ ?/g, '/'));
    r.o.length ? no(t, r.o.join(' | ')) : yes(); (x.full ? r.ans.includes(x.full.replace(/\s+/g, ' ')) : has(r.ans)) ? yes() : no(t, 'Show answer: ' + r.ans);
    if (process.env.SEE) console.log(t, JSON.stringify(r.end || r.st).slice(0, 300), r.tools.map(z => z[0] + ': ' + (z[2] || [z[1]]).join(' → ')).join('\n      '));
    if (!r.st) no(t, 'Steps did not open'); else has(r.words) ? yes() : no(t, 'Steps end without the answer: ' + String(r.words).slice(0, 200));
    r.tools.forEach(z => z[1] ? no(t, `${z[0]}: ${z[1]}`) : has(z[3]) ? yes() : no(t, `${z[0]} ends: ${z[3].slice(0, 160)}`));
    if (errs.length) { no(t, errs[0]); errs.length = 0; }
  }
  if (KS) return ctx.close();
  // the PDF view: the paper's pages follow the sheet's
  await p.evaluate(() => AwsajPlayer.nav.sheet ? document.querySelector('#stage') && AwsajPlayer.nav.go(0) : 0);
  await p.evaluate(() => { location.hash = 'sheet'; }); await p.reload(); await p.waitForFunction(() => [...document.querySelectorAll('.spage .plabel')].some(x => /Advanced Practice/.test(x.textContent)), null, { timeout: 40000 }).then(yes, () => no(l, 'no Advanced Practice pages in the PDF view'));
  const v = await p.evaluate(() => ({ n: [...document.querySelectorAll('.spage .plabel')].filter(x => /Advanced Practice/.test(x.textContent)).length, q: new Set((AwsajPlayer.sheetMap || []).filter(m => /^mastery-/.test(m.q)).map(m => m.q)).size }));
  v.n === M.types.length * 2 + 1 + (M.exit.length ? 1 : 0) && v.q === P.length ? yes() : no(l, 'PDF view: ' + JSON.stringify(v));
  // there: the Advanced Practice part in the top bar opens on the first chart; Next goes through every chart and problem in order, then the skill page and its back (no exit ticket since 28 Dec),
  // each with its own teacher note; Show answer writes the answer in the problem
  const gaps = await p.evaluate(async M => {
    const sl = ms => new Promise(r => setTimeout(r, ms)), q = () => (AwsajPlayer.nav.sheetQ() || {}).q, bad = [];
    const part = [...document.querySelectorAll('#partbar .pb-name')].find(x => /Advanced Practice/.test(x.textContent)); if (!part) return ['no Advanced Practice part in the top bar'];
    part.click(); await sl(500); let n = 0, x = [].concat(...M.types.map(t => t.finish.concat(t.own))).length, k = x + M.exit.length; const s1 = (M.skill || []).flatMap(t => t.own.map(() => 'mastery-' + (++k))).concat(M.exit.map(() => 'mastery-' + (++x)));      // the back of the skill page: its problems keep their old keys
    const want = M.types.flatMap((t, i) => ['mchart-' + (i + 1)].concat(t.finish.concat(t.own).map(() => 'mastery-' + (++n)))).concat(s1);
    for (let i = 0; i < want.length; i++) {
      if (q() !== want[i]) { bad.push(`stop ${i + 1} is ${q()}, not ${want[i]}`); break; }
      if (!LESSON.guideProblems[want[i]]) bad.push(want[i] + ': no teacher note');
      if (want[i] === s1[0] || want[i] === 'mastery-1' || want[i] === 'mastery-3') { AwsajPlayer.answer.toggle();
        const find = () => [...document.querySelectorAll('#sheet iframe.hframe')].map(f => f.contentDocument.querySelector(`[data-q="${want[i]}"] .mg-note, [data-q="${want[i]}"] [data-mg-rev]`)).find(Boolean); let c; for (let t = 0; t < 50 && !(c = find()); t++) await sl(100); // a busy computer can need more than half a second
        if (!c) bad.push(want[i] + ': Show answer writes nothing'); AwsajPlayer.answer.toggle(); }
      [...document.querySelectorAll('button')].find(x => x.offsetWidth && x.innerText.trim() === 'Next').click(); await sl(150);
    }
    return bad;
  }, M);
  gaps.length ? no(l, 'PDF view: ' + gaps.join('; ')) : yes();
  if (errs.length) no(l, errs[0]);
  await ctx.close();
}
(async () => { const b = await chromium.launch(); const Q = SL.slice(); await Promise.all([0, 1, 2].map(async () => { while (Q.length) { const l = Q.shift(); await lesson(b, l).catch(e => no(l, e.message.slice(0, 200))); } }));
  await b.close(); console.log(`${SL.length} lessons, ${ok} checks passed, ${bad} failed`); process.exit(bad ? 1 : 0); })();
