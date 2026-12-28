// Check for the Number Fluency sheets with big answer boxes, lessons/player/nfbig.js (Ana, 28 Dec: Grade 4 2 times today's box,
// Grades 1 to 3 2.5 times, Kindergarten 3 and PK4 3.5 times, wider and taller). Every level and every skill, on every kind of page:
//   (a) nothing past the bottom of its A4 page, no box, picture or problem out of its space or over the round number
//   (b) the space for one digit is the grade's size, down to 79% of it for a problem that has to shrink
//   (c) the key: the same problems as the sheet, and each box holds the answer of that very problem; chains are worked out again
//   (d) the same code makes the same sheet again; no "undefined", no em dash
//   (server from the repo root on 8123)   node lessons/_kit/check_nfbig.js [--base http://localhost:8123] [--grades G1,G2]
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
const BASE = arg('--base', 'http://localhost:8123'), GRADES = arg('--grades', 'PK,K,G1,G2,G3,G4,G5').split(','), AT_ONCE = +arg('--tabs', 3);

async function grade(g) {   // runs in the page
  const D = await (await fetch('/lessons/player/fluency/' + g + '.json')).json(), NP = window.AwsajNFPrint, mm = 96 / 25.4, F = NP.bigSize, bad = [], sum = {};
  const P = [...D.levels.map(l => ({ name: 'Level ' + l.l, level: l.l, grade: g, facts: l.facts })), ...D.skills.map(s => ({ name: s.name, level: 0, grade: g, facts: s.facts }))];
  const fr = document.createElement('iframe'); fr.style.cssText = 'width:794px;height:1200px;position:fixed;top:0;left:0'; document.body.append(fr); const doc = () => fr.contentDocument;
  const sig = t => t.replace(/½/g, '12').replace(/[\s,□=_?\/]/g, '').split('').sort().join(''), bare = a => String(a).replace(/[\s,./:]/g, '');
  const tidy = h => { const e = document.createElement('div'); e.innerHTML = h; return e.innerHTML; };
  const asked = c => { const x = c.cloneNode(true); x.querySelectorAll('.n,.db,.cmp,svg,.svg').forEach(e => e.remove()); return sig(x.textContent); };
  const OP = { '+': (a, b) => a + b, '−': (a, b) => a - b, '×': (a, b) => a * b, '÷': (a, b) => a / b }, num = s => +String(s).replace(/,/g, '');
  // a problem that can be worked out: 5 + □ = 9, a division house, a division written as a fraction
  const side = t => { const k = t.trim().split(/\s+/); if (k.length % 2 === 0 || !k.every((x, i) => i % 2 ? OP[x] : /^[\d,.]+$/.test(x))) return NaN; const v = [num(k[0])], o = []; for (let i = 1; i < k.length; i += 2) if (/[×÷]/.test(k[i])) v.push(OP[k[i]](v.pop(), num(k[i + 1]))); else { o.push(k[i]); v.push(num(k[i + 1])); } return o.reduce((r, x, i) => OP[x](r, v[i + 1]), v[0]); };
  const sum1 = (y, a) => { const T = q => (y.querySelector(q) || { textContent: '' }).textContent, near = (p, q) => Math.abs(p - q) < 1e-9; if (y.querySelector('.nld')) return near(num(T('.dd')) / num(T('.dv')), +a); const fx = y.querySelector('.fr.fx'); if (fx && !y.querySelector('.fr .db') && y.textContent.replace(fx.textContent, '').replace(/[\s=]/g, '') === a) { const [p, q] = [...fx.children].map(e => num(e.textContent)); if (near(p / q, +a)) return true; } if (y.querySelector('.fr')) return false; const S = y.textContent.split('='); return S.length === 2 && near(side(S[0]), side(S[1])); };
  let css = '';
  for (const t of ['across', 'stacked', 'eight', 'hwhalf', 'sections', 'pics', 'div3', 'ladder20', 'fourcards', 'chains'].filter(t => g !== 'G5' || !/pics|div3|ladder20|fourcards|chains/.test(t))) {   // Grade 5 keeps its old pages for these five: check_nfprint.js, check_nfpages_a.js and _b.js
    const r = sum[t] = { sheets: 0, no: 0, answers: 0, n: [] };
    for (let i = 0; i < P.length; i++) {
      const ps = t === 'sections' ? [P[i], P[(i + 1) % P.length]] : [P[i]], o = { big: true, fresh: true, mix: true, even: true, code: 1234 + i, sets: 2, key: true, fonts: location.origin + '/lessons/player/fonts/' };
      const say = w => bad.push(`${t} | ${ps.map(x => x.name).join(' + ')} | ${w}`), pl = NP.plan(t, ps, o);
      if (!pl.ok) { r.no++; if (!pl.why) say('no reason given'); continue; }
      const d = NP.doc(t, ps, o); if (!d) { say('no page'); continue; } r.sheets++; r.n.push(d.n);
      if (i % 5 === 0 && NP.doc(t, ps, o).html !== d.html) say('the same code makes another sheet');
      const st = /<style>([\s\S]*?)<\/style>/.exec(d.html)[1];
      if (st !== css) { css = st; doc().open(); doc().write(d.html); doc().close(); await doc().fonts.ready; await Promise.all([...doc().fonts].map(f => f.load().catch(() => 0))); }
      else doc().body.innerHTML = /<body>([\s\S]*)<\/body>/.exec(d.html)[1];
      const S = [...doc().querySelectorAll('.sheet')], txt = doc().body.textContent; if (/undefined|NaN|—/.test(txt)) say('a wrong word: ' + /.{0,20}(undefined|NaN|—).{0,20}/.exec(txt)[0]);
      const Q = S.filter(s => !s.classList.contains('key')), KEY = S.filter(s => s.classList.contains('key')); if (!KEY.length) say('no key');
      const cells = L => L.flatMap(s => [...s.querySelectorAll('.c,.rung')]), q = cells(Q).map(asked), facts = ps.flatMap(p => p.facts);
      const kc = cells(KEY); if (t !== 'hwhalf' && t !== 'chains' && kc.length !== q.length) say(`the key has ${kc.length} problems, the sheets ${q.length}`);
      const k0 = kc.map(asked); if (t !== 'hwhalf' && k0.some((x, j) => x !== q[j])) say('the key is not in the order of the sheet');
      cells(Q).forEach(c => { if ([...c.querySelectorAll('.db,.cmp')].some(b => /[\d<>a-z]/i.test(b.textContent))) say('an answer shows on the sheet'); });
      kc.forEach((c, j) => { const a = [...c.querySelectorAll('.db,.cmp')].map(b => bare(b.textContent)).join(''), pic = c.querySelector('.svg'), own = pic && pic.classList.contains('own') ? pic.innerHTML : '', dots = c.querySelectorAll('.tf .on,.tf i.d,.tf b').length;
        r.answers++; const same = facts.filter(f => own ? f.p && tidy(f.p) === own : k0[j] === sig(f.x && f.f === 'bracket' ? f.x.join('') : f.x && f.f === 'bar' ? f.x.join('') : NP._internal.promptOf(f).replace(/ [×÷+−] /g, m => m)) || sig(f.t) === k0[j]);
        const y = c.cloneNode(true); y.querySelectorAll('.n').forEach(e => e.remove()); if (pic && !own && facts.some(f => f.g)) { const S0 = facts.filter(f => f.g && tidy(NP.K.gPic(f.g)) === pic.innerHTML), f = S0.find(f => bare(f.a) === a), m = f && f.g.k === 'money' ? (f.g.v || []).reduce((v, x) => v + x, 0) + (f.g.c || []).reduce((v, x) => v + x, 0) / 100 : 0;
          if (S0.length) { if (!f || (m && ![String(m), bare(m.toFixed(2)), bare((m * 100).toFixed(0))].includes(a))) say(`key ${j + 1}: a picture of ${S0[0].a} says ${a}`); return; } }
        if (sum1(y, a)) return;
        if (!same.some(f => bare(f.a) === a) && !(!k0[j] && facts.some(f => f.d && bare(f.a) === a))) say(`key ${j + 1}: "${c.textContent.trim().slice(0, 40)}" says ${a}, not ${same.slice(0, 2).map(f => f.t + ' ' + f.a).join(' / ') || 'a problem of this skill'}`); });
      if (t === 'chains') KEY.forEach(s => s.querySelectorAll('.nbc').forEach((c, j) => { let v = num(c.querySelector('.nbstart').lastChild.textContent); c.querySelectorAll('.nbst').forEach(x => { if (!x.querySelector('.ncb')) return say(`chain ${j + 1}: no box in ${x.outerHTML.slice(0, 160)}`); const m = /^([+−×÷]) ([\d,.]+)$/.exec(x.querySelector('.nca b').textContent.trim()), a = num(x.querySelector('.ncb').textContent); if (m) v = OP[m[1]](v, num(m[2])); r.answers++; if (!m || v !== a) say(`chain ${j + 1}: ${x.textContent} is not ${v}`); v = a; }); }));
      S.forEach((s, k) => {
        const w = new Set(), H = s.getBoundingClientRect().height; if (H > 297 * mm + 2) w.add('the page is ' + (H / mm).toFixed(0) + ' mm tall');
        s.querySelectorAll('.c,.rung,.nbst').forEach((c, j) => {
          const b = c.getBoundingClientRect(), at = `problem ${j + 1} "${c.textContent.trim().slice(0, 22)}"`;
          c.querySelectorAll('.db,.h,.pic,.svg,.nst,.nld,.cmp,.fr,.tf,.dice,.nwk,.ncb,.nca b').forEach(e => { const x = e.getBoundingClientRect(), v = Math.max(x.right - b.right, x.bottom - b.bottom, b.left - x.left, b.top - x.top); if (v > 1.5) w.add(`${at}: ${e.className || e.tagName} is ${(v / mm).toFixed(1)} mm out of its space`); });
          const n = c.querySelector('.n'); if (!n) return; const a = n.getBoundingClientRect(), hit = (x, y) => x.width > 1 && x.left < a.right - 1 && x.right > a.left + 1 && x.top < a.bottom - y && x.bottom > a.top + y;
          c.querySelectorAll('.db i,.h,.nst b,.nld .dd,.svg,.tf').forEach(e => { let on; if (e.classList.contains('h')) { const R = doc().createRange(); R.selectNodeContents(e); on = [...R.getClientRects()].some(x => x.height < 60 && hit(x, 3)); } else on = hit(e.getBoundingClientRect(), 1); if (on) w.add(at + ': on the round number'); });
        });
        const W = [...s.querySelectorAll('.db:not(.t) i')].map(e => e.getBoundingClientRect().width / mm), m = Math.min(...W); if (W.length && m < F.W(g) * .78) w.add(`a digit has only ${m.toFixed(1)} mm, not ${F.W(g).toFixed(1)}`);
        if (w.size) say(`page ${k + 1}: ` + [...w].slice(0, 2).join('; '));
      });
    }
    r.n.sort((a, b) => a - b); r.n = r.n.length ? [r.n[0], r.n[r.n.length >> 1], r.n[r.n.length - 1]].join('/') : 'none';
  }
  return { bad, sum };
}

(async () => {
  const b = await chromium.launch(), todo = GRADES.slice(); let fails = 0, answers = 0, sheets = 0;
  await Promise.all(Array.from({ length: AT_ONCE }, async () => { for (let g; (g = todo.shift());) {
    const p = await b.newPage({ viewport: { width: 900, height: 1200 } }); p.on('pageerror', e => { fails++; console.log('  FAIL page error', e.message); });
    await p.goto(BASE + '/number-fluency.html'); await p.waitForFunction(() => window.AwsajNF); for (const f of ['paper/clock', 'player/nfprint', 'player/nfpages-a', 'player/nfpages-b', 'player/nfpages-c', 'player/nfbig']) await p.addScriptTag({ url: `/lessons/${f}.js` });
    const R = await p.evaluate(grade, g); await p.close(); fails += R.bad.length; R.bad.slice(0, 12).forEach(x => console.log('  FAIL', g, x)); if (R.bad.length > 12) console.log(`  and ${R.bad.length - 12} more in ${g}`);
    for (const x of Object.values(R.sum)) { answers += x.answers; sheets += x.sheets; } console.log(g + ': ' + Object.entries(R.sum).map(([k, x]) => `${k} ${x.n}`).join(', ') + '   (problems on two sheets: least/middle/most)');
  } }));
  await b.close(); console.log(`check_nfbig: ${sheets} sheets, ${answers} answers on the keys, ${fails} failures`); process.exit(fails ? 1 : 0);
})();
