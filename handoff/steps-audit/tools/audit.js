// Steps audit (job 1c): every Steps run in every lesson, step by step, against the 14-point checklist.
// node audit.js PORT OUT.jsonl [workers] [slugfilter regex]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [PORT, OUT, NW, FILT] = process.argv.slice(2);
const ROOT = process.cwd();
const slugs = fs.readdirSync(path.join(ROOT, 'lessons')).filter(s => /^(pk|k|g[1-5])-/.test(s) && fs.existsSync(path.join(ROOT, 'lessons', s, 'index.html')))
  .filter(s => !FILT || new RegExp(FILT).test(s)).sort();
const out = fs.createWriteStream(OUT, { flags: 'a' });
const done = new Set(); try { fs.readFileSync(OUT, 'utf8').split('\n').filter(Boolean).forEach(l => { try { const r = JSON.parse(l); if (r.lessonDone) done.add(r.slug); } catch (e) { } }); } catch (e) { }
const queue = slugs.filter(s => !done.has(s));
console.log('lessons', slugs.length, 'to do', queue.length);

// in the page: one problem, every step; returns the record with its hits
const RUN = async ([q, vw]) => {
  const A = window.AwsajSteps, wait = ms => new Promise(r => setTimeout(r, ms)), raf = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  const btn = [...document.querySelectorAll('.ps-btn')].find(b => { const c = b.closest('[data-q]'); return c && c.dataset.q === q; });
  const host = btn ? btn.closest('.wcell, .ccell, .ecell, li, section') : null;
  const keys = host ? [...host.querySelectorAll('.jbox[data-an]')].map(j => j.dataset.an) : [];
  const hasPic = !!(host && host.querySelector('.wvis svg, .pvis svg, .cvis svg, .evis svg, .vis svg, .wvis img, .pvis img, .cvis img, .evis img'));
  const hp = host ? host.querySelector('.wvis svg, .pvis svg, .cvis svg, .evis svg, .vis svg, .wvis img, .pvis img, .cvis img, .evis img') : null, hr = hp ? hp.getBoundingClientRect() : null;
  const evs = []; const on = e => evs.push(e.detail); window.addEventListener('probsteps:step', on);
  try { const P = window.AwsajPlayer, sec = host && host.closest('section'), i = sec ? P.slides.indexOf(sec) : -1; if (i >= 0 && P.nav.mode() === 'slides' && i !== P.nav.cur()) { P.nav.go(i); await wait(90); } } catch (e) { }
  let ok = false; try { ok = await A.open(q); } catch (e) { }
  if (!ok) { window.removeEventListener('probsteps:step', on); return { q, opened: false, keys, hasPic }; }
  await raf(); await wait(60);
  const st0 = A.state(), M = st0.total, S = [];
  const box = document.querySelector('.ps-layer');
  const qline = box.querySelector('.ps-q'), qt = (qline.querySelector('.ps-qt') || qline).textContent.trim();
  for (let k = 1; k <= M; k++) {
    if (k > 1) { A.next(); await raf(); await wait(vw > 1500 ? 30 : 30); }
    const st = A.state(), parts = box.querySelector('.ps-parts'), cur = parts.querySelector('.ps-part.ps-cur') || parts.querySelector('.ps-part:last-child');
    const svgs = [...parts.querySelectorAll('.ps-vis > svg')], svg = cur ? cur.querySelector('.ps-vis > svg') : svgs[0];
    const texts = [...parts.querySelectorAll('svg text')].map(t => t.textContent.trim()).filter(Boolean);
    const allEls = svg ? [...svg.querySelectorAll('*')] : [];
    const fills = allEls.map(e => (e.getAttribute('fill') || '').toLowerCase());
    const grey = fills.filter(f => f === '#b8c2cf' || f === '#eee' || f === '#eeeeee').length;
    const dashed = allEls.some(e => e.getAttribute('stroke-dasharray'));
    const qmark = texts.includes('?');
    // number line: ticks, labels, hops
    let nl = null;
    const hs = svgs.find(s => s.classList.contains('ps-hops'));
    if (hs) {
      const lines = [...hs.querySelectorAll('line')].filter(l => +l.getAttribute('x1') === +l.getAttribute('x2') && Math.abs(l.getAttribute('y2') - l.getAttribute('y1')) < 40);
      const xs = [...new Set(lines.map(l => Math.round(+l.getAttribute('x1'))))];
      const labs = [...hs.querySelectorAll('text')].filter(t => /^[\d,.−-]+$|^\?$/.test(t.textContent.trim()));
      const labX = labs.map(t => Math.round(+t.getAttribute('x')));
      const unl = xs.filter(x => !labX.some(y => Math.abs(y - x) < 4)).length;
      const hops = hs.querySelectorAll('path.ps-hop').length, rules = [...hs.querySelectorAll('text')].filter(t => /^[+−-]\s?[\d,.]+$/.test(t.textContent.trim())).length;
      const labCol = [...hs.querySelectorAll('text')].map(t => [t.textContent.trim(), (t.getAttribute('fill') || '').toUpperCase()]);
      nl = { unl, hops, rules, labCol };
    }
    // the problem line: placeholder glyphs; the answer box
    const qtxt = qline.textContent;
    const glyph = /[□☐▢_]{1,}|\?/.test(qline.querySelector('.ps-qt') ? qline.querySelector('.ps-qt').textContent : qtxt);
    const abox = [...qline.querySelectorAll('.jbox, .ps-abox')].map(b => ({ t: b.textContent.replace(/\s/g, ''), green: b.classList.contains('ps-filled') || /2e7d32/i.test(getComputedStyle(b).color + ' ' + (b.getAttribute('style') || '')) }));
    // fit
    const sc = box.querySelector('.ps-scroll'), br = box.getBoundingClientRect(), sr = sc.getBoundingClientRect();
    let over = 0; box.querySelectorAll('.ps-parts svg, .ps-note, .ps-q, .ps-ctl button').forEach(e => { const r = e.getBoundingClientRect(); if (r.width && (r.right > br.right + 3 || r.left < br.left - 3)) over++; });
    if (sc.scrollWidth > sc.clientWidth + 3) over++;
    const ctl = box.querySelector('.ps-head'), cr = ctl.getBoundingClientRect(); if (cr.right > innerWidth + 2 || br.bottom > innerHeight + 2 || br.right > innerWidth + 2) over++;
    if (k === M && sc.scrollHeight > sc.clientHeight + 4) await wait(380);
    const note = box.querySelector('.ps-note.ps-now'), nr = note ? note.getBoundingClientRect() : null, sr2 = sc.getBoundingClientRect();
    const inView = !note || k < M || (nr.top >= sr2.top - 4 && nr.bottom <= sr2.bottom + 4);
    const sv = svg ? svg.getBoundingClientRect() : null;
    const ratio = sv ? [sv.width / Math.max(1, sr.width), sv.height / Math.max(1, sr.height)] : [0, 0];
    const qpic = box.querySelector('.ps-qpic'); const qr = qpic ? qpic.getBoundingClientRect() : null;
    S.push({ vis: st.visual, html: (h => { let x = 0; for (let i = 0; i < h.length; i++) x = (x * 31 + h.charCodeAt(i)) | 0; return h.length + ':' + x; })(parts.innerHTML), texts, grey, dashed, qmark, nl, glyph, abox, over, inView, ratio,
      thumb: qr && qr.width ? Math.round(qr.width * qr.height) : 0, together: !!parts.querySelector('.ps-together'), now: parts.querySelectorAll('.ps-now, [class*="ps-now"]').length,
      note: (box.querySelector('.ps-note.ps-now') || {}).textContent || st.steps[k - 1], pieces: parts.querySelectorAll('.ps-piece').length, styleA: parts.querySelectorAll('.ps-b10').length,
      clock: !!parts.querySelector('svg.ps-clock'), sharedClock: !!parts.querySelector('.ps-clock-shared, svg[data-clock]') });
  }
  window.removeEventListener('probsteps:step', on);
  const said = evs.map(e => (e.guide && e.guide.say) || '');
  const rec = { q, opened: true, keys, hasPic, cardArea: hr ? Math.round(hr.width * hr.height) : 0, prompt: qt, M, vis: st0.visual, source: st0.source, mode: st0.mode, steps: st0.steps, said, S };
  A.close();
  return rec;
};

const check = require('./checks.js');

(async () => {
  const b = await chromium.launch();
  const N = +(NW || 3);
  const work = async (wi) => {
    while (queue.length) {
      const slug = queue.shift();
      const recs = [];
      const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage();
      if (process.env.BEFORE) for (const f of ['probsteps.js', 'probsteps.css']) await p.route('**/player/' + f + '*', r => r.fulfill({ path: path.join(process.env.BEFORE, f), contentType: f.endsWith('js') ? 'text/javascript' : 'text/css' }));
      try {
        const t0 = Date.now();
        await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html`, { timeout: 60000 });
        await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 40000 }); await p.waitForTimeout(300);
        const info = await p.evaluate(() => {
          const GP = (window.LESSON || {}).guideProblems || {};
          const list = window.AwsajSteps.list().map(x => x.q);
          const probs = Object.keys(GP).filter(k => /^(warm|pre|ido|wedo|youdo|exit)-\d+$/.test(k));
          return { list, probs, labels: Object.fromEntries(Object.keys(GP).map(k => [k, String(GP[k].label || '')])) };
        });
        info.probs.filter(k => !info.list.includes(k)).forEach(k => recs.push({ slug, q: k, label: info.labels[k], vw: 1366, opened: false, nobutton: true, hits: [[1, 'no Steps button']] }));
        for (const vw of [[1366, 768], [1920, 1080]]) {
          if (vw[0] !== 1366) { await p.setViewportSize({ width: vw[0], height: vw[1] }); await p.waitForTimeout(500); }
          for (const q of info.list) {
            let rec; const tq = Date.now(); try { rec = await p.evaluate(RUN, [q, vw[0]]); rec.ms = Date.now() - tq; } catch (e) { rec = { q, opened: false, err: String(e).slice(0, 200) }; }
            rec.slug = slug; rec.label = info.labels[q] || q; rec.vw = vw[0];
            let hits = check(rec); if (vw[0] !== 1366) hits = hits.filter(h => h[0] === 13);
            rec.hits = hits;
            if (vw[0] !== 1366) { recs.push({ slug, q, label: rec.label, vw: vw[0], vis: rec.vis, prompt: rec.prompt, hits, ms: rec.ms, S: (rec.S || []).map(x => ({ over: x.over, inView: x.inView })), M: rec.M }); continue; }
            recs.push(rec);
          }
        }
        recs.push({ slug, time: Date.now() - t0, timing: true });
      } catch (e) { recs.push({ slug, err: String(e).slice(0, 300) }); }
      await ctx.close();
      recs.forEach(r => out.write(JSON.stringify(r) + '\n'));
      out.write(JSON.stringify({ slug, lessonDone: true }) + '\n');
      process.stdout.write(`${slug} ${recs.length}\n`);
    }
  };
  await Promise.all(Array.from({ length: N }, (_, i) => work(i)));
  await b.close(); out.end();
})();
