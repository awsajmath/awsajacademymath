// Options everywhere (Tim, 6 Dec): every problem, everywhere, has the small corner "Options" button (probmenu.js) with
// Feedback in it; a slide with no single problem (title, Learn, vocab, I CAN, rule, answer slides) has a slide-level
// corner Options with at least Feedback; the PDF (sheet) view: every problem, and every page with no problem.
// Spot-check across the curriculum (HANDOFF.md, rule of 6 Dec): a sample from every grade PK4-G5 and intervention, in
// every form, counted per form and per slide type.
//   python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/options_scan.js PORT [--per N] [--list]
//   --per N   lessons (and papers, assessments) per grade, default 1 (about 8 minutes)
//   --list    print every miss
// Forms: lesson slides by type (Title, Warm-up, Check, Learn, I Do, We Do, You Do, Extra Practice, Exit, ...), the
// lesson's sheet (PDF) view, papers in the paper player (warm-up, homework, exit; practice = the lesson's Extra Practice
// slides), the paper's sheet view, and assessments in the paper player (unit pre/post, student and key view, weekly
// quiz, intervention rung and strand assessments).
// Counted: an item is MISSING OPTIONS when no shown corner button (.pm, on screen) belongs to it, MISSING FEEDBACK when
// its corner button has no Feedback. Exit code 1 when anything is missing.
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const argv = process.argv.slice(2);
const PORT = +(argv.find((a, i) => /^\d+$/.test(a) && argv[i - 1] !== '--per') || 8931);
const PER = argv.includes('--per') ? +argv[argv.indexOf('--per') + 1] || 1 : 1;
const LIST = argv.includes('--list');
const BASE = `http://127.0.0.1:${PORT}/`, ROOT = path.resolve(__dirname, '../../../../..');
const J = f => JSON.parse(fs.readFileSync(path.join(ROOT, f), 'utf8'));
const GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
const spread = (a, n) => a.length <= n ? a : [...Array(n)].map((_, i) => a[Math.floor((i + 0.5) * a.length / n)]);

// ---------------------------------------------------------------- the sample
const LESSONS = J('lessons/index.json').lessons.filter(l => fs.existsSync(path.join(ROOT, l.path, 'index.html')));
const lessons = [];
GRADES.forEach(g => spread(LESSONS.filter(l => l.grade === g), PER).forEach(l => lessons.push({ g, l, iv: false })));
// intervention: lessons on the strand ladders (pathways.json), one per strand pair
const pw = fs.readFileSync(path.join(ROOT, 'lessons/intervention/pathways.json'), 'utf8');
const ivIds = [...new Set(pw.match(/"(?:PK|K|G\d)_[A-Za-z0-9_]+"/g) || [])].map(s => s.slice(1, -1));
spread(ivIds.map(id => LESSONS.find(l => l.id === id)).filter(Boolean).filter(l => !lessons.some(x => x.l === l)), Math.max(2, PER)).forEach(l => lessons.push({ g: 'IV', l, iv: true }));
const papers = [];
GRADES.forEach(g => {
  const slugs = fs.readdirSync(path.join(ROOT, 'lessons/papers')).filter(s => s.startsWith(g.toLowerCase() + '-') && fs.existsSync(path.join(ROOT, 'lessons/papers', s, 'parts.json')));
  ['warmup', 'homework', 'exit'].forEach((k, ki) => {
    const has = slugs.filter(s => J(`lessons/papers/${s}/parts.json`).parts.some(p => p.key === k));
    spread(has, PER).forEach((s, i) => { const pt = J(`lessons/papers/${s}/parts.json`).parts.find(p => p.key === k), lv = Object.keys(pt.levels);
      papers.push({ g, form: 'paper ' + k, url: `lessons/paper/?src=${pt.levels[lv[(i + ki) % lv.length]]}&back=lessons/${s}/` + ((i + ki) % 2 ? '&view=key' : ''), sheet: i === 0 && k !== 'exit' }); });
  });
});
const T = J('lessons/tests/index.json');
const tdirs = fs.readdirSync(path.join(ROOT, 'lessons/tests')).filter(d => fs.existsSync(path.join(ROOT, 'lessons/tests', d, 'items.json')));
const assess = [];
GRADES.forEach(g => {
  const units = tdirs.filter(d => d.startsWith(g.toLowerCase() + '-') && fs.existsSync(path.join(ROOT, 'lessons/tests', d, 'standard-pre.pdf')));
  spread(units, PER).forEach((d, i) => {
    assess.push({ g, form: 'assessment unit pre', url: `lessons/paper/?pdf=lessons/tests/${d}/standard-pre.pdf`, sheet: i === 0 });
    assess.push({ g, form: 'assessment unit post key', url: `lessons/paper/?pdf=lessons/tests/${d}/${['standard', 'priority', 'essential'][i % 3]}-post-key.pdf` });
  });
  const rungs = tdirs.filter(d => d.startsWith('rung-') && d.endsWith('-' + g.toLowerCase()));
  spread(rungs, 1).forEach(d => assess.push({ g: 'IV', form: 'assessment rung (intervention)', url: `lessons/paper/?pdf=lessons/tests/${d}/rung-pre.pdf` }));
  const quiz = tdirs.filter(d => d.startsWith('quiz-') && d.includes('-' + g.toLowerCase() + '-'));
  spread(quiz, 1).forEach(d => { const f = fs.readdirSync(path.join(ROOT, 'lessons/tests', d)).filter(x => /^standard-w\d+\.json$/.test(x))[0];
    if (f) assess.push({ g, form: 'assessment weekly quiz', url: `lessons/paper/?src=lessons/tests/${d}/${f}` }); });
});
spread(tdirs.filter(d => d.startsWith('strand-')), Math.max(2, PER)).forEach((d, i) => assess.push({ g: 'IV', form: 'assessment strand (intervention)', url: `lessons/paper/?pdf=lessons/tests/${d}/${i % 2 ? 'B-key' : 'A'}.pdf` }));

// ---------------------------------------------------------------- in the page
// the problems on a slide, found from the page itself (not from probmenu.js): the boxes of a Warm-up, Check or Exit
// slide, the rows of a You Do list, a one-problem slide (badge), a paper's question slide
async function scanSlides(p) {
  return p.evaluate(async () => {
    const P = window.AwsajPlayer, out = [], bar = s => ((s.querySelector(':scope > .bar') || {}).textContent || '').trim();
    const wait = ms => new Promise(r => setTimeout(r, ms));
    const state = (el, own) => {
      const pm = own ? [...el.querySelectorAll(':scope > .pm')] : [...el.querySelectorAll('.pm')];
      const shown = pm.filter(x => { if (!x.offsetParent || getComputedStyle(x).visibility === 'hidden') return false; const r = x.querySelector('.pm-b').getBoundingClientRect();
        return r.width > 20 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1 && r.left >= -1 && r.top >= -1; });
      return { opt: shown.length > 0, fb: shown.some(x => (x.dataset.items || '').split(' ').includes('feedback')) };
    };
    for (let i = 0; i < P.slides.length; i++) {
      P.nav.go(i); await wait(60);
      const s = P.slides[i];
      if (!s.classList.contains('on')) { await wait(200); }
      await wait(220);
      if (window.AwsajProbMenu && window.AwsajProbMenu.layout) { try { window.AwsajProbMenu.layout(); } catch (e) { } await wait(40); }
      const b = bar(s), type = /^Extra Practice/.test(b) ? 'Extra Practice' : (s.dataset.sec || (s.classList.contains('pp-q') ? 'Question' : 'Title'));
      const ansSlide = !!s.querySelector('.aval, .ylist.ans') || /answers/i.test(b);
      let probs = [];
      if (!ansSlide) {
        probs = [...s.querySelectorAll('.w4grid > .wcell, .cgrid > .ccell, .egrid > .ecell')].map(x => ({ el: x, own: false }))
          .concat([...s.querySelectorAll('.ylist > li')].map(x => ({ el: x, own: false })));
        if (!probs.length && (s.querySelector(':scope > .badge.pb') || s.classList.contains('pp-q') || s.dataset.sec === 'Question')) probs = [{ el: s, own: true }];
      }
      if (probs.length) probs.forEach((x, k) => { const st = state(x.el, x.own); out.push({ type, what: 'problem', slide: i, n: k, ...st }); });
      else { const st = state(s, false); out.push({ type, what: 'slide', slide: i, n: 0, ...st }); }
    }
    return out;
  });
}
async function scanSheet(p) {
  return p.evaluate(async () => {
    const P = window.AwsajPlayer, wait = ms => new Promise(r => setTimeout(r, ms));
    P.nav.sheet(); for (let t = 0; t < 80 && !(P.sheetPages() || []).length; t++) await wait(150);
    await wait(900); if (window.AwsajProbMenu && window.AwsajProbMenu.place) { try { window.AwsajProbMenu.place(); } catch (e) { } } await wait(200);
    const pages = P.sheetPages() || [], map = P.sheetMap || [], out = [];
    const ok = x => !!x && x.isConnected && x.offsetParent && x.querySelector('.pm-b').getBoundingClientRect().width > 20;
    const qs = [...new Set(map.map(m => m.q))];
    qs.forEach((q, k) => { const el = [...document.querySelectorAll('#sheet .pm')].find(x => x.dataset.q === q && ok(x));
      out.push({ type: 'Sheet problem', what: 'problem', slide: 'p' + ((map.find(m => m.q === q) || {}).p + 1), n: k, opt: !!el, fb: !!el && (el.dataset.items || '').split(' ').includes('feedback') }); });
    pages.forEach((pg, i) => { if (map.some(m => m.p === i)) return;
      const el = [...pg.el.parentElement.querySelectorAll('.pm')].find(x => (x.parentElement === pg.el || x._page === i) && ok(x));
      out.push({ type: 'Sheet page', what: 'page', slide: 'p' + (i + 1), n: 0, opt: !!el, fb: !!el && (el.dataset.items || '').split(' ').includes('feedback') }); });
    if (!pages.length) out.push({ type: 'Sheet page', what: 'page', slide: 'none', n: 0, opt: false, fb: false, note: 'no pages' });
    return out;
  });
}

// ---------------------------------------------------------------- run
(async () => {
  const b = await chromium.launch();
  const rows = [], errs = [];
  async function open(url, label) {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await ctx.newPage();
    await ctx.addInitScript(() => { try { localStorage.clear(); } catch (e) { } });
    p.on('pageerror', e => errs.push(label + ': ' + String(e).slice(0, 160)));
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await p.goto(BASE + url);
    const okp = await p.waitForFunction(() => window.AwsajProbMenu && window.AwsajProbMenu.ready && window.AwsajPlayer && window.AwsajPlayer.slides, null, { timeout: 25000 }).then(() => true, () => false);
    await p.waitForTimeout(1800);
    return { ctx, p, okp };
  }
  const add = (form, g, label, list) => list.forEach(r => rows.push(Object.assign({ form, g, label }, r)));
  for (const x of lessons) {
    const { ctx, p, okp } = await open(x.l.path + 'index.html', x.l.path);
    if (!okp) { errs.push(x.l.path + ': player did not start'); await ctx.close(); continue; }
    const sl = await scanSlides(p);
    sl.forEach(r => rows.push(Object.assign({ form: (x.iv ? 'intervention ' : '') + (r.type === 'Extra Practice' ? 'paper practice (Extra Practice slides)' : 'lesson slides'), g: x.g, label: x.l.path }, r)));
    add((x.iv ? 'intervention ' : '') + 'lesson sheet (PDF view)', x.g, x.l.path, await scanSheet(p));
    await ctx.close();
  }
  for (const x of papers.concat(assess)) {
    const { ctx, p, okp } = await open(x.url + (/layout=/.test(x.url) ? '' : '&layout=aplus'), x.url);
    if (!okp) { errs.push(x.url + ': player did not start'); await ctx.close(); continue; }
    add(x.form, x.g, x.url, await scanSlides(p));
    if (x.sheet) add(x.form.replace(/ (pre|warmup|homework).*$/, ' $1') + ' sheet (PDF view)', x.g, x.url, await scanSheet(p));
    await ctx.close();
  }
  await b.close();
  // ---------------------------------------------------------------- report
  const tally = key => { const m = new Map(); rows.forEach(r => { const k = key(r); if (k == null) return; const t = m.get(k) || { n: 0, opt: 0, fb: 0 }; t.n++; if (!r.opt) t.opt++; if (!r.fb) t.fb++; m.set(k, t); }); return m; };
  const show = (title, m) => { console.log('\n' + title); console.log('  ' + 'form'.padEnd(52) + 'checked  no Options  no Feedback');
    [...m.keys()].sort().forEach(k => { const t = m.get(k); console.log('  ' + String(k).padEnd(52) + String(t.n).padStart(7) + String(t.opt).padStart(12) + String(t.fb).padStart(13)); }); };
  console.log(`options_scan: ${lessons.length} lessons (${lessons.filter(x => x.iv).length} intervention), ${papers.length} papers, ${assess.length} assessments`);
  show('Per form', tally(r => r.form));
  const ty = r => r.type + (r.what === 'slide' ? ' (no single problem)' : '');
  show('Lesson slides per slide type (all lessons, intervention too)', tally(r => /lesson slides|practice/.test(r.form) ? ty(r) : null));
  show('Papers and assessments per slide type', tally(r => /^(paper|assessment)/.test(r.form) && !/sheet/.test(r.form) ? r.form.split(' ')[0] + ' ' + ty(r) : null));
  show('Sheet (PDF) views', tally(r => /sheet/.test(r.form) ? r.type : null));
  show('Per grade', tally(r => r.g));
  const miss = rows.filter(r => !r.opt || !r.fb);
  if (LIST) miss.forEach(r => console.log(`  MISS ${r.form} | ${r.label} | slide ${r.slide} ${r.type} ${r.what} ${r.n} | ${r.opt ? '' : 'no Options '}${r.fb ? '' : 'no Feedback'}`));
  else if (miss.length) { const byT = tally(r => r.label + ' (' + r.form + ')'); console.log('\nFirst misses (--list for all):'); miss.slice(0, 12).forEach(r => console.log(`  ${r.label} | slide ${r.slide} ${r.type} ${r.what} ${r.n}`)); }
  if (errs.length) { console.log('\nPage errors:'); errs.slice(0, 10).forEach(e => console.log('  ' + e)); }
  const tot = rows.length, mo = rows.filter(r => !r.opt).length, mf = rows.filter(r => !r.fb).length;
  console.log(`\nTOTAL ${tot} checked: ${mo} with no Options, ${mf} with no Feedback`);
  process.exit(mo || mf || errs.some(e => /did not start/.test(e)) ? 1 : 0);
})();
