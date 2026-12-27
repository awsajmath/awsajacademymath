// M14 (Tim, 8 Dec, mockup D): find every rounding problem that has Steps, in lessons (slides, warm-ups, Checks, Exit),
// papers (warm-up, homework, exit) and assessments (key view), open its Steps in Chromium, step through and check:
//   - the Steps use the rounding model (kind "round": circle, decider, Rest or Up, roll up, digits to 0, number line);
//   - the last step's answer (boxes, words) equals the problem's own answer;
//   - no step before the last one shows the answer (boxes empty, no green answer mark, not in the notes);
//   - nothing overflows at 1366 x 768.
//   node lessons/_kit/handoff/team/tests/rounding_scan.js PORT pages.txt out.jsonl [jobs]
// pages.txt: one page per line (lessons/<slug>/index.html, lessons/paper/?src=..., lessons/paper/?pdf=...-key.pdf)
// Serve the repo root first: python3 -m http.server PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs');
const [PORT, LIST, OUT, JOBS] = [process.argv[2] || 8977, process.argv[3], process.argv[4] || '/dev/stdout', +(process.argv[5] || 4)];
const pages = fs.readFileSync(LIST, 'utf8').split('\n').map(s => s.trim()).filter(Boolean);
const out = fs.createWriteStream(OUT);

// in the page: every problem with Steps whose words round a number
async function scanPage() {
  const A = window.AwsajSteps, R = /\bround(s|ed|ing)?\b|\bnearest\b/i, wait = ms => new Promise(r => setTimeout(r, ms));
  const res = [];
  const txt = it => { const e = it.tpl ? (() => { const d = document.createElement('div'); d.appendChild(it.tpl.content.cloneNode(true)); return d; })() : it.el; const c = e.cloneNode(true); c.querySelectorAll('.ps-layer, .bar, .badge, .answer, .aval, template, style, script, .say').forEach(x => x.remove()); return c.textContent.replace(/\s+/g, ' ').trim(); };
  const listed = new Set(A.list().map(x => x.q));
  // rounding questions with no Steps at all (a paper's question slides; a lesson's guide problems)
  const none = [];
  const L = window.LESSON || {};
  if (L.paper) document.querySelectorAll('section[data-sec="Question"][data-q]').forEach(s => { if (!listed.has(s.dataset.q)) { const c = s.cloneNode(true); c.querySelectorAll('.bar, .badge, .answer, template, style, script').forEach(x => x.remove()); const t = c.textContent.replace(/\s+/g, ' ').trim(); if (R.test(t) && /\d/.test(t)) none.push({ q: s.dataset.q, text: t.slice(0, 160) }); } });
  for (const x of A.list()) {
    const it = A._item(x.q); if (!it) continue;
    const t0 = txt(it); if (!R.test(t0) || !/\d/.test(t0)) continue;
    const r = { q: x.q, text: t0.slice(0, 200) };
    try {
      await A.open(x.q); await wait(250);
      const st0 = A.state(), d = it.data;
      if (!d || !st0.open) { r.err = 'did not open'; res.push(r); A.close(); continue; }
      const m = d.model;
      Object.assign(r, { from: d.src.from, kind: m.kind, prompt: d.src.prompt, answer: d.src.answer, pageAns: d.src.pageAns || it.ans || '', keys: (it.boxes || []).map(b => b.an), M: d.plan.M,
        modelAns: m.items ? m.items.map(i => i.ansS) : null, items: m.items ? m.items.length : 0 });
      const box = () => document.querySelector('.ps-layer');
      const steps = [];
      for (let k = 0; k < d.plan.M; k++) {
        if (k) { A.next(); await wait(120); }
        const b = box(); if (!b) { r.err = 'no layer'; break; }
        const lr = b.getBoundingClientRect();
        const boxes = [...b.querySelectorAll('.ps-q .ps-abox')].map(e => e.classList.contains('ps-filled') ? [...e.querySelectorAll('.kd, .ps-sep.on, .js:not(.ps-sep)')].map(x => x.classList.contains('kd') ? x.textContent.trim() : x.classList.contains('jp') ? '.' : x.dataset.c || ',').join('') : '');
        const now = b.querySelector('.ps-note.ps-now'), notes = [...b.querySelectorAll('.ps-note')].map(e => e.textContent.replace(/\s+/g, ' ').trim());
        const svgT = [...b.querySelectorAll('.ps-parts svg text')].map(e => e.textContent.trim()).filter(Boolean);
        const resMarks = b.querySelectorAll('.ps-parts .rd-ans').length, zeros = b.querySelectorAll('.ps-parts .rd-zero').length, why = !!b.querySelector('.ps-why');
        // overflow: the layer inside the window, each drawing / note inside the layer, nothing wider than its box
        const over = [];
        if (lr.left < -1 || lr.top < -1 || lr.right > innerWidth + 1 || lr.bottom > innerHeight + 1) over.push('layer off screen');
        b.querySelectorAll('.ps-parts svg, .ps-note, .ps-q, .ps-head button, .ps-decide button').forEach(e => { const q = e.getBoundingClientRect(); if (!q.width) return; if (q.left < lr.left - 2 || q.right > lr.right + 2) over.push((e.className.baseVal != null ? e.tagName : e.className) + ' wider than the steps'); });
        const sc = b.querySelector('.ps-scroll'); if (sc && sc.scrollWidth > sc.clientWidth + 2) over.push('scrolls sideways');
        const nl = b.querySelector('.ps-notes'); if (nl) [...nl.querySelectorAll('.ps-note.ps-now')].forEach(e => { const q = e.getBoundingClientRect(), z = nl.getBoundingClientRect(); if (q.bottom > z.bottom + 2 && nl.scrollHeight <= nl.clientHeight + 1) over.push('note cut'); });
        steps.push({ k, boxes, now: now ? now.textContent.replace(/\s+/g, ' ').trim() : '', notes: notes.length, svgT, resMarks, zeros, why, decide: b.querySelectorAll('.ps-decide button').length, over: [...new Set(over)] });
      }
      r.steps = steps;
      A.close(); await wait(80);
    } catch (e) { r.err = String(e && e.message || e); try { A.close(); } catch (x) { } }
    res.push(r);
  }
  return { res, none };
}

(async () => {
  const b = await chromium.launch();
  let i = 0, done = 0;
  const worker = async () => {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
    while (i < pages.length) {
      const url = pages[i++];
      const p = await ctx.newPage(); const errs = [];
      p.on('pageerror', e => errs.push(e.message));
      let rec = { page: url };
      try {
        await p.goto(`http://localhost:${PORT}/${url}${url.includes('?') ? '&' : '?'}layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded', timeout: 60000 });
        await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 45000 });
        await p.waitForTimeout(300);
        const r = await p.evaluate(scanPage);
        rec = Object.assign(rec, r);
      } catch (e) { rec.err = String(e.message || e).slice(0, 200); }
      rec.errs = errs.slice(0, 3);
      out.write(JSON.stringify(rec) + '\n');
      await p.close();
      if (++done % 25 === 0) console.error(`${done}/${pages.length}`);
    }
    await ctx.close();
  };
  await Promise.all(Array.from({ length: JOBS }, worker));
  await b.close(); out.end();
})();
