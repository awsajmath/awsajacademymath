// dump every K-G5 problem: {slug, grade, q, slide, sec, mode, text, type, make, see}
// node dump.js REPO [slugRegex] [--pics]
const fs = require('fs'), path = require('path'); const { JSDOM } = require('jsdom');
const REPO = process.argv[2], RX = new RegExp(process.argv[3] || '^(k|g[1-5])-'), PICS = process.argv.includes('--pics');
const CPA = fs.readFileSync(path.join(REPO, 'lessons/player/cpa_types.js'), 'utf8');
const dirs = fs.readdirSync(path.join(REPO, 'lessons')).filter(s => RX.test(s) && fs.existsSync(path.join(REPO, 'lessons', s, 'index.html'))).sort();
const out = [];
for (const slug of dirs) {
  const html = fs.readFileSync(path.join(REPO, 'lessons', slug, 'index.html'), 'utf8');
  const m = /window\.LESSON = (\{.*?\});\s*<\/script>/s.exec(html); if (!m) continue;
  let L; try { L = JSON.parse(m[1]); } catch (e) { continue; }
  for (const a of html.matchAll(/Object\.assign\(window\.LESSON, (\{.*?\})\);\s*<\/script>/gs)) { try { Object.assign(L, JSON.parse(a[1])); } catch (e) {} }
  const body = html.replace(/<script\b[\s\S]*?<\/script>/g, '');
  const dom = new JSDOM(body, { runScripts: 'outside-only' }); const w = dom.window, d = w.document;
  w.LESSON = L; w.console = { warn() {}, log() {} };
  { const f = path.join(REPO, 'lessons/steps-write', slug + '.json'); try { w.AWSAJ_STEPS_WRITE = JSON.parse(fs.readFileSync(f, 'utf8')); } catch (e) { w.AWSAJ_STEPS_WRITE = {}; } }   // gaps-g4-g5 reads its steps and picture specs from there
  try { w.eval(CPA); } catch (e) { console.error('cpa eval', e.message); process.exit(1); }
  const secs = [...d.querySelectorAll('section')], GP = L.guideProblems || {}, at = {};
  const bar = s => { const b = s.querySelector(':scope > .bar'); return b ? b.textContent.trim() : ''; };
  const keys = p => Object.keys(GP).filter(k => k.startsWith(p + '-')).map(k => +k.split('-')[1]).sort((a, b) => a - b);
  const num = (k, pre) => { const mm = new RegExp('^' + pre + ' (\\d+)').exec((GP[k] || {}).label || ''); return mm ? +mm[1] - 1 : -1; };
  const sl = (sec, extra) => secs.filter(s => s.dataset.sec === sec && (!extra || extra(s)));
  const wm = sl('Warm-up', s => s.querySelector('.wcell') && !s.querySelector('.aval'))[0];
  const wc = wm ? [...wm.querySelectorAll('.wcell')] : [], wk = keys('warm');
  if (wc.length && wc.length === wk.length) wk.forEach((n, i) => { at['warm-' + n] = wc[i]; });
  const chk = sl('Check', s => s.querySelector('.ccell') && !s.querySelector('.aval'))[0];
  const cells = chk ? [...chk.querySelectorAll('.cgrid > .ccell')] : [], pre = keys('pre');
  if (cells.length && cells.length === pre.length) pre.forEach((n, i) => { at['pre-' + n] = cells[i]; });
  [['ido', 'I Do'], ['wedo', 'We Do']].forEach(([part, sec]) => { const ss = sl(sec, s => s.querySelector(':scope > .badge.pb')), ks = keys(part); if (ss.length === ks.length) ks.forEach((n, i) => { at[part + '-' + n] = ss[i]; }); });
  const yl = sl('You Do', s => s.querySelector('.ylist') && !s.querySelector('.ylist.ans'))[0];
  const lis = yl ? [...yl.querySelectorAll('.ylist > li')] : [];
  const single = sl('You Do', s => s.querySelector(':scope > .badge.pb') && !/^Extra Practice/.test(bar(s)));
  const yd = Object.keys(GP).filter(k => k.startsWith('youdo-') && /^You Do \d+/.test(GP[k].label));
  yd.forEach(k => { const i = num(k, 'You Do'), key = 'youdo-' + k.split('-')[1]; if (lis.length === yd.length) at[key] = lis[i]; else if (single.length === yd.length) at[key] = single[i]; });
  const ex = Object.keys(GP).filter(k => k.startsWith('exit-') && /^Exit \d+/.test(GP[k].label));
  const es = sl('Exit')[0], eb = es ? [...es.querySelectorAll('.egrid > .ecell')] : [];
  if (eb.length === ex.length) ex.forEach(k => { at['exit-' + k.split('-')[1]] = eb[num(k, 'Exit')]; });
  const extra = sl('You Do', s => /^Extra Practice/.test(bar(s)));
  const xp = Object.keys(GP).filter(k => /^Extra Practice \d+/.test(GP[k].label));
  if (extra.length === xp.length) xp.forEach(k => { const part = k.split('-')[0]; if (part === 'youdo' || part === 'exit') at[part + '-' + k.split('-')[1]] = extra[num(k, 'Extra Practice')]; });
  const fw = secs.findIndex(s => s.dataset.sec === 'We Do');
  const mode = i => { const sec = secs[i].dataset.sec; if (sec === 'Warm-up' || sec === 'Check') return 'quick'; if (sec === 'Exit') return 'pill';
    if (sec === 'Learn' || sec === 'I Do' || (sec === 'We Do' && i === fw)) return 'full'; if (sec === 'We Do' || sec === 'You Do') return 'line'; return ''; };
  for (const [q, el] of Object.entries(at)) { if (!el) continue;
    const sec = el.closest('section'), i = secs.indexOf(sec), md = mode(i);
    const text = w.AwsajCPATypes.words(el);
    const cellsA = [...sec.querySelectorAll('.wcell, .ccell, .ecell, .cell')], cc = el.closest('.wcell, .ccell, .ecell, .cell'), kk = cc ? Math.max(0, cellsA.indexOf(cc)) : 0;
    const gd = d.createElement('div'); gd.innerHTML = (L.guideSlides || [])[i] || ''; const gqs = [...gd.querySelectorAll(':scope > .gq')]; const gpart = (gqs.length ? gqs : (gd.querySelector('h4') ? [gd] : []))[kk];
    const tx = h => { const z = d.createElement('div'); z.innerHTML = h; return z.textContent.replace(/\s+/g, ' ').trim(); };
    const card = { tp: '', make: [], see: [] };
    if (gpart) { card.tp = [...gpart.querySelectorAll('h4')].filter(h => /^(Introduce|Teaching point|How to do it)/.test(h.textContent)).map(h => { const n = h.nextElementSibling; return n ? tx(n.innerHTML) : ''; }).join(' ');
      const sup = gpart.querySelector('details.gsupport'); if (sup) { const lines = role => { const h = [...sup.querySelectorAll('h5')].find(x => role.test(x.textContent)); if (!h) return []; let n = h.nextElementSibling; while (n && !/^(OL|UL|P|H5)$/.test(n.tagName)) n = n.nextElementSibling; if (!n || n.tagName === 'H5') return []; return (n.tagName === 'P' ? [n] : [...n.children]).map(li => tx(li.innerHTML)).filter(Boolean); };
        card.make = lines(/concrete|hands-on/i); card.see = lines(/^\s*visual/i); } }
    let ty = null; try { ty = w.AwsajCPATypes.forProblem(el, { mode: md, grade: String(L.grade || '').toUpperCase(), card }); } catch (e) { console.error(slug, q, e.message); }
    let ans = ''; const ae = el.querySelector('.answer, .aval'); if (ae) ans = ae.textContent.replace(/\s+/g, ' ').trim();
    if (!ans) { const kind = q.split('-')[0]; const ansSec = kind === 'warm' ? sl('Warm-up', s => s.querySelector('.aval'))[0] : kind === 'pre' ? sl('Check', s => s.querySelector('.aval'))[0] : null;
      if (ansSec) { const list = kind === 'warm' ? wc : cells, ix = list.indexOf(el); const c = ansSec.querySelectorAll(kind === 'warm' ? '.acell' : '.acell, .ccell')[ix]; if (c) ans = (c.querySelector('.aval') || c).textContent.replace(/\s+/g, ' ').trim(); }
      if (kind === 'youdo' && lis.includes(el)) { const ya = sl('You Do', s => s.querySelector('.ylist.ans'))[0]; const li = ya ? ya.querySelectorAll('.ylist.ans > li')[lis.indexOf(el)] : null; if (li) ans = li.textContent.replace(/\s+/g, ' ').trim(); } }
    const guide = ((GP[q] || {}).html || '').replace(/<h4>/g, ' | ').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/\s+/g, ' ').trim();
    const o = { slug, ans, guide, card, grade: L.grade, q, slide: i + 1, sec: sec.dataset.sec, label: (GP[q] || {}).label || '', mode: md, text, type: ty ? ty.type : null };
    if (ty) { o.make = ty.make.map(x => x.text); o.see = ty.see.map(x => x.text); if (PICS) o.pics = ty.make.concat(ty.see).map(x => x.pic ? x.pic() : ""); }
    if (PICS) o.cardsvg = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest('svg')) && !x.closest('.answer')).map(x => x.outerHTML);   // the card's own pictures, for render.js
    out.push(o); }
  w.close();
}
fs.writeFileSync(process.argv[4] && !process.argv[4].startsWith('--') ? process.argv[4] : 'problems.json', JSON.stringify(out));
console.log(out.length, 'problems in', dirs.length, 'lessons;', out.filter(x => x.type).length, 'typed');
