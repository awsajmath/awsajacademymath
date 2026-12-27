/* Show answer on the mixed review days: works out the marks by itself, from the slide and its answer.
     an empty answer box in the picture gets its digit, number or sign; the right choice gets its ring; "Shade ..." with the answer
     n/d shades the first n parts of the last bar.
   It writes the entries of the review slides in drawn.json and picks.json, and puts the same marks in the last Steps picture
   (steps-write "keep", {"k": "own", "marks": []}). Then run build_show_pics.js again.
     node lessons/_kit/show_pics/build_show_pics.js --list /tmp/list.json && node lessons/_kit/show_pics/review_marks.js /tmp/list.json
   It stops with an error when a slide has empty boxes that do not match its answer. */
'use strict';
const { chromium } = require(['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } }));
const fs = require('fs'), path = require('path'), LES = path.join(__dirname, '../..');
const list = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')).filter(o => /-mixed-review-\d+$/.test(o.s));
const read = f => JSON.parse(fs.readFileSync(f, 'utf8'));

/* the empty answer boxes of the pictures of slide i, in reading order (a stacked fraction: top, then bottom), and the parts of the last bar */
function boxesOf(i) {
  const sec = document.querySelectorAll('section[data-sec]')[i]; sec.hidden = false; sec.style.cssText = 'display:block;position:static;width:1280px;height:720px';
  const v = [...sec.querySelectorAll('svg')].filter(e => !e.parentElement.closest('svg') && !e.closest('.answer, .kd, button, .bar, .badge'))[0]; if (!v) return { boxes: [], parts: [], letters: {} };
  const inv = v.getScreenCTM().inverse(), at = e => { const b = e.getBBox(), m = inv.multiply(e.getScreenCTM()), p = (x, y) => new DOMPoint(x, y).matrixTransform(m), a = p(b.x, b.y), c = p(b.x + b.width, b.y + b.height); return { x: a.x, y: a.y, w: c.x - a.x, h: c.y - a.y }; };
  const white = e => /^(white|#fff|#ffffff)$/i.test(e.getAttribute('fill') || ''), inkd = e => { const s = e.getAttribute('stroke'); return s && !/^(none|white|#fff|#ffffff)$/i.test(s); }, texts = [...v.querySelectorAll('text')].map(e => Object.assign(at(e), { s: e.textContent.trim() }));
  const free = b => !texts.some(t => t.x + t.w / 2 > b.x && t.x + t.w / 2 < b.x + b.w && t.y + t.h / 2 > b.y && t.y + t.h / 2 < b.y + b.h), R = [...v.querySelectorAll('rect')];
  const boxes = R.filter(e => { const r = +(e.getAttribute('rx') || 0); return white(e) && inkd(e) && r > 0 && r < 7 && !e.dataset.cell; }).map(at).concat([...v.querySelectorAll('circle')].filter(e => white(e) && inkd(e) && +e.getAttribute('r') > 14).map(e => Object.assign(at(e), { round: 1 }))).filter(free);
  boxes.sort((a, b) => Math.abs(a.x + a.w / 2 - b.x - b.w / 2) < 6 ? a.y - b.y : a.x - b.x);
  // a number printed right under (or over) an empty box: that box is the top (or the bottom) of a fraction we already know a part of
  boxes.forEach(q => { const near = texts.filter(t => /^\d+$/.test(t.s) && Math.abs(t.x + t.w / 2 - q.x - q.w / 2) < 8), d = near.find(t => t.y + t.h / 2 > q.y + q.h && t.y - q.y - q.h < q.h), n = near.find(t => t.y + t.h / 2 < q.y && q.y - t.y - t.h < q.h);
    if (!q.round) { if (d) q.den = d.s; else if (n) q.num = n.s; } });
  const letters = {}; texts.filter(t => /^[A-F]$/.test(t.s)).forEach(t => { letters[t.s] = R.map(at).filter(r => r.w < 90 && t.x > r.x && t.x + t.w < r.x + r.w && t.y + t.h / 2 > r.y && t.y + t.h / 2 < r.y + r.h)[0] || { x: t.x - 6, y: t.y, w: t.w + 12, h: t.h }; });
  const plain = R.filter(e => white(e) && inkd(e) && !+(e.getAttribute('rx') || 0)).map(at), low = Math.max(0, ...plain.map(b => b.y));
  // the empty circles of a part-whole model (#fefefe): the parts are written in them
  const whole = [...v.querySelectorAll('circle')].filter(e => e.getAttribute('fill') === '#fefefe' && +e.getAttribute('r') >= 30).map(at).filter(free).sort((a, b) => a.x - b.x);
  return { boxes, whole, letters, parts: plain.filter(b => Math.abs(b.y - low) < 2).sort((a, b) => a.x - b.x) };
}

(async () => {
  const b = await chromium.launch(), dF = path.join(__dirname, 'drawn.json'), pF = path.join(__dirname, 'picks.json'), D = read(dF), P = read(pF), slugs = [...new Set(list.map(o => o.s))]; let bad = 0, n = 0; const more = [];
  await Promise.all([0, 1, 2, 3].map(async w => { const p = await b.newPage({ viewport: { width: 1280, height: 720 }, javaScriptEnabled: true });
    for (const s of slugs.filter((_, i) => i % 4 === w)) {
      delete D[s]; delete P[s]; const html = fs.readFileSync(path.join(LES, s, 'index.html'), 'utf8').replace(/<script[\s\S]*?<\/script>/g, ''); await p.setContent(html);
      const wF = path.join(LES, 'steps-write', s + '.json'), W = read(wF);
      for (const o of list.filter(x => x.s === s && x.q)) { n++;
        const { boxes, whole, parts, letters } = await p.evaluate(boxesOf, o.i), a = String(o.a), marks = [], u = o.box[0] ? Math.max(o.box[0][0] / 640, o.box[0][1] / 400, .18) : 1, k = /^Shade/.test(o.p) ? parseInt(a, 10) : 0;
        if (k) parts.slice(0, k).forEach(q => marks.push(['fill', q.x, q.y, q.w, q.h, 'b']));
        if (/^[A-F](?:(?:, | and )[A-F])*$/.test(a) && !/^Order/.test(o.p)) a.match(/[A-F]/g).forEach(l => { const r = letters[l]; if (r) marks.push(['ring', r.x - r.w * .18, r.y - r.h * .14, r.w * 1.36, r.h * 1.28, 'r']); });
        { const t = a.match(/\d+/g) || []; if (whole && whole.length && !boxes.length && t.length === whole.length) whole.forEach((q, i) => marks.push(['t', q.x + q.w / 2, q.y + q.h / 2, t[i], 'r', q.h * .42 / u])); }
        const fr = a.match(/\d+\/\d+/g) || [], known = fr.length > 0 && boxes.length > 0 && boxes.every(q => q.den || q.num);
        if (boxes.length) { let t = known ? boxes.map(q => (fr.map(x => x.split('/')).find(x => q.den ? x[1] === q.den : x[0] === q.num) || [])[q.den ? 0 : 1]).filter(Boolean) :  a.match(/[<>=]|\d+(?:,\d{3})*/g) || []; const signs = boxes.filter(q => q.round).length;
          t = known ? t : signs ? t.filter(x => /[<>=]/.test(x)) : t.filter(x => /\d/.test(x)); if (!known && !signs && t.length < boxes.length) t = t.join('').replace(/,/g, '').split('');
          t = t.slice(-boxes.length); if (t.length !== boxes.length) { bad++; console.log(`${s} ${o.q}: ${boxes.length} empty boxes, the answer is ${a}`); }
          else boxes.forEach((q, i) => marks.push(['t', q.x + q.w / 2, q.y + q.h / 2, t[i], 'r', Math.min(q.h * .74, q.w * 1.25 / Math.max(1, t[i].length * .8)) / u])); }
        const m = marks.map(q => q.map(x => typeof x === 'number' ? Math.round(x * 10) / 10 : x)); if (m.length) (D[s] = D[s] || {})[o.key] = m;
        if (o.ch.length) { const want = a.split(/[;,] | and /).map(x => x.replace(/\s/g, '')), at = o.ch.map((c, i) => want.includes(c.replace(/\s/g, '')) ? i : -1).filter(i => i >= 0); if (!at.length || /^Circle all/.test(o.p) && at.length !== want.length) { bad++; console.log(`${s} ${o.q}: the choices are ${o.ch.join(' | ')}, the answer is ${a}`); } else (P[s] = P[s] || {})[o.key] = at; }
        const last = ((W[o.q] || {}).keep || []).slice(-1)[0]; if (last && last.k === 'own' && Array.isArray(last.marks)) { if (!m.length) { bad++; console.log(`${s} ${o.q}: the last picture has nothing to finish`); } last.marks = m.map(q => q[0] === 't' ? [...q.slice(0, 4), 'b', q[5]] : q); }
        // the slide's picture with a sum under it: the answer goes in the picture's empty boxes too
        const pic = Array.isArray(last) && last.find(x => x.k === 'own'); if (pic && m.some(q => q[0] === 't')) { pic.marks = m.map(q => q[0] === 't' ? [...q.slice(0, 4), 'b', q[5]] : q); more.push(`${s} ${o.q}`); }
      }
      for (const q in W) if (W[q] && W[q].asks) delete W[q].asks;   // steps_ask.py puts the questions back, on one line
      fs.writeFileSync(wF, JSON.stringify(W, null, 1)); } }));
  await b.close(); if (process.argv[3] === '-v') console.log(more.join('\n'));
  // the other lines of the 2 files stay as they are
  const out = (f, O) => { const old = fs.readFileSync(f, 'utf8').trim().split('\n').slice(1, -1).map(l => l.replace(/,$/, '')).filter(l => !/^"[^"]*-mixed-review-\d+"/.test(l));
    fs.writeFileSync(f, '{\n' + old.concat(slugs.filter(s => O[s]).map(s => JSON.stringify(s) + ': ' + JSON.stringify(O[s]))).join(',\n') + '\n}\n'); };
  out(dF, D); out(pF, P); console.log(`${n} review problems, ${bad} to look at`); process.exit(bad ? 1 : 0);
})();
