// The picture of each Google Form question (Tim, 24 Dec): the question as it is on the paper, without its number and words. The paper does not change.
// A question with a fraction shows it stacked, so its words or choices come into the picture too (AwsajForms.look). form_question_pictures.py runs this:
//   node form_question_pictures.js PORT OUTDIR SHARD SHARDS [folder ...]
const fs = require('fs'), path = require('path'), { chromium } = require('playwright'), F = require('../student/form-questions.js');
const [PORT, OUT, I, N, ...only] = process.argv.slice(2), ROOT = path.resolve(__dirname, '..', 'tests'), own = JSON.parse(fs.readFileSync(path.join(ROOT, 'form-own.json'), 'utf8')), pages = {}, seen = new Set();
fs.readdirSync(ROOT).filter(d => fs.existsSync(path.join(ROOT, d, 'items.json')) && (!only.length || only.includes(d))).sort().forEach(d => Object.entries(F.papers(JSON.parse(fs.readFileSync(path.join(ROOT, d, 'items.json'), 'utf8')))).forEach(([k, items]) => items.forEach(it => {
  const L = F.look(it, own); if (seen.has(it.id) || !(it.picture || it.image || /\(Teacher: check/.test(it.form_prompt) || (L && L.frac))) return; seen.add(it.id); (pages[`${d}/${k}`] = pages[`${d}/${k}`] || []).push([it, L || {}]);
})));
const CSS = `.pfoot,.phead{visibility:hidden!important}.gf-cut .num,.gf-cut .ccss,.gf-cut .ccssl,.gf-cut .cgrid{display:none!important}.gf-cut:not(.gf-words) .qh,.gf-cut:not(.gf-words) .cpr,.gf-cut:not(.gf-words) .prompt{display:none!important}.gf-cut .gapfill,.gf-cut .gapb{display:none!important}
.gf-cut{position:fixed!important;left:10px!important;top:10px!important;z-index:9999;height:auto!important;max-height:none!important;margin:0!important;border:0!important;box-shadow:none!important;background:#fff!important;border-radius:0!important;overflow:visible!important}.gf-cut.gf-pick:not(.gf-opts) .choices{display:none!important}
.gf-cut .cband{background:#fff!important;border:0!important}.gf-cut.gf-words .prompt,.gf-cut.gf-words .cpr{font-size:7mm!important;line-height:1.5!important;display:block!important;text-align:left;margin:0 0 3mm!important}.gf-cut.gf-words .qh{display:block!important}
.fL{display:inline-flex;align-items:center;justify-content:center;font:700 6mm/1 Andika,sans-serif;color:#0D47A1}.box>.fL{position:absolute;inset:0;background:#fff;border-radius:inherit}.sfrac+.fL{width:9mm;height:9mm;border:.6mm solid #0D47A1;border-radius:50%;margin-left:3mm;vertical-align:middle}
.gf-cut.gf-parts .ans,.gf-cut.gf-parts .frame{display:none!important}.fQ{font:400 7.5mm/1.35 Andika,sans-serif;text-align:left;margin:0 0 5mm;color:#111}.fQ p{margin:0 0 2.5mm}.fQ .fB{display:inline-block;box-sizing:border-box;min-width:11mm;height:10mm;border:.5mm solid #333;border-radius:1.5mm;vertical-align:middle;margin:.6mm 0}.fQ .fB.me{border:.9mm solid #0D47A1;background:#E3F2FD;color:#0D47A1;font-weight:700;text-align:center;line-height:8.4mm}.fO{display:flex;gap:5mm;flex-wrap:wrap;margin:4mm 0 0;font:400 8mm/1.4 Andika,sans-serif}.fO span.o{border:.4mm solid #9aa6b2;border-radius:3mm;padding:2mm 5mm;display:inline-flex;align-items:center;gap:3mm}`;
(async () => {
  const b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 1000, height: 1300 }, deviceScaleFactor: 2 })).newPage(); let bad = 0; const say = (...a) => { console.log('PROBLEM', ...a); bad++; };
  await p.emulateMedia({ media: 'print' }); await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  for (const f of Object.keys(pages).sort().filter((_, k) => k % N === +I)) {
    await p.goto(`http://127.0.0.1:${PORT}/lessons/tests/${f}.html`); await p.evaluate(() => document.fonts && document.fonts.ready); await p.addStyleTag({ content: CSS });
    for (const [it, L] of pages[f]) {
      const el = (await p.evaluateHandle(n => [...document.querySelectorAll('.num')].filter(x => x.textContent.trim() === n).map(x => x.closest('[data-q]'))[0] || null, String(it.n))).asElement(); if (!el) { say('no question', f, it.id); continue; }
      const html = await el.evaluate(e => e.innerHTML), css = await el.getAttribute('style');
      await el.evaluate(e => { const r = e.getBoundingClientRect(); e.style.width = Math.max(r.width, 700) + 'px'; e.style.minHeight = r.height + 'px'; });
      // letters in the answer boxes (a stacked pair of boxes is one answer) and on the choices; false = the boxes do not match the answers, so each answer gets its own picture with its own words
      const fits = await el.evaluate((e, { L, pick }) => {
        e.classList.add('gf-cut'); if (pick) e.classList.add('gf-pick'); if (L.words) { e.classList.add('gf-words'); const w = document.createTreeWalker(e.querySelector('.prompt, .cpr') || e, 4); while (w.nextNode()) w.currentNode.data = w.currentNode.data.replace(/\bCircle\b/g, 'Choose').replace(/\bcircle\b/g, 'choose'); }   // on a Form nobody can circle
        const mk = c => { const s = document.createElement('span'); s.className = 'fL'; s.textContent = c; return s; }, AB = 'abcdefghi';
        if (L.opts && !L.parts) { const ch = [...e.querySelectorAll('.choices .ch')]; if (ch.length !== L.all[0].options.length) return false; e.classList.add('gf-opts'); ch.forEach((c, i) => { if (!/^\s*[a-z]\)/.test(c.textContent)) c.prepend(AB[i] + ') '); }); }
        if (L.letters) {
          const U = []; e.querySelectorAll('.ans .box, .frame .box, .mleft .box').forEach(x => { const s = x.closest('.sfrac'), two = s && s.querySelectorAll('.box').length > 1; const u = two ? s : x; if (!U.includes(u)) U.push(u); });
          if (U.length !== L.letters) return false;
          U.forEach((u, i) => { if (u.classList.contains('sfrac')) u.after(mk(AB[i])); else { u.style.position = 'relative'; u.append(mk(AB[i])); } });
        }
        return !L.parts;
      }, { L, pick: (it.choices || []).length > 0 });
      if (!L.frac || fits) await el.screenshot({ path: path.join(OUT, it.id + '.png') });
      else for (const [i, q] of L.all.entries()) {
        await el.evaluate((e, { q, html, prompt }) => {
          e.innerHTML = html; e.classList.remove('gf-words', 'gf-opts'); e.classList.add('gf-pick', 'gf-parts'); if (!e.dataset.min) e.dataset.min = parseFloat(e.style.minHeight);
          const B = x => (x === '?' ? '<span class="fB me">?</span>' : /^_/.test(x) ? '<span class="fB"></span>' : x);
          const st = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/\( \? \)/g, '?').replace(/(?:(\d+) )?(\d+|\?|_{3})\s*\/\s*(\d+|\?|_{3})/g, (m, w, a, b) => (w ? `<span class="mixw">${w}</span>` : '') + `<span class="sfrac"><span class="fn">${B(a)}</span><span class="fd">${B(b)}</span></span>`).replace(/(^|[ (])(\?|_{3})(?=[ ).,]|$)/g, (m, a, b) => a + B(b));
          // the prompt, then each sentence or sum on a line of its own
          const lines = s => { const t = s.replace(/ ?\(type a fraction[^)]*\)/g, '').replace(/ ?Type the (fraction|mixed number)s? like this: [^.]*\.?/g, '').replace(/ ?For \([a-z]\), type an? [^.]*\./g, ''), h = t.startsWith(prompt) ? prompt : ''; return [h, ...t.slice(h.length).split(/(?<=[a-z0-9_)?]\.|[;]) (?=[A-Z0-9_(])/)].map(x => x.trim()).filter(Boolean); };
          const d = document.createElement('div'); d.className = 'fQ'; d.innerHTML = lines(q.q.replace(/\bCircle\b/g, 'Choose')).map(x => `<p>${st(x)}</p>`).join(''); e.prepend(d);
          e.querySelectorAll('.vis').forEach(v => { const g = v.querySelector('svg'), w = g && g.getBoundingClientRect().width, z = w ? Math.min(1.7, 640 / w) : 1; if (z > 1.1) v.style.zoom = z; });   // the drawing stays large under the words
          e.style.minHeight = +e.dataset.min + d.offsetHeight + 'px';
          if (q.options) { const o = document.createElement('div'); o.className = 'fO'; o.innerHTML = q.options.map((x, k) => `<span class="o">${'abcdefghi'[k]}) <span>${st(x.replace(/^[a-z]\) ?/, ''))}</span></span>`).join(''); e.append(o); }
        }, { q, html, prompt: it.prompt.replace(/\s+/g, ' ').trim() }); await el.screenshot({ path: path.join(OUT, `${it.id}@${i}.png`) });
      }
      await el.evaluate((e, { html, css }) => { e.innerHTML = html; e.classList.remove('gf-cut', 'gf-pick', 'gf-words', 'gf-opts', 'gf-parts'); if (css === null) e.removeAttribute('style'); else e.setAttribute('style', css); }, { html, css });
    }
  }
  await b.close(); process.exit(bad ? 1 : 0);
})();
