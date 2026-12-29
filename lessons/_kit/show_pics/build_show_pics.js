/* Show answer finishes the picture (Tim, 25 Dec). Makes lessons/player/showpic/<grade>.json (read by lessons/player/showpic.js) from:
     drawn.json   {slug: {key: [marks]}}      finished pictures drawn for this job (Show me had none)
                                            {"0": [marks], "1": [marks]} = an exit ticket with 2 pictures
                                            {m: [marks], n: which picture, u: line width, more: [[picture, marks, line width]], w: [words on the writing
                                            lines]} = the same, with its own line width (Show me's marks with something added keep theirs)
     picks.json   {slug: {key: [choices]}}    the right choices, by place among the choice boxes ({x: [..]} = crossed out instead)
     colors.json  {slug: {key: {"o": "#8a4a1e", "4-11": "#e85d9a"}}}   the slide's own colors on the marks: every shape of one letter,
                                            or the marks at these places (from 0). Used on drawn.json and on Show me's picture
                                            "" = this mark is left out (a red ring on a number that is not the answer)
     skip.json    {slug: {key: "why"}}        Show me's last picture is not used on this slide
     fills.json   {slug: {key: {q: [values], w: [words]}}}   what goes in the place of each "?" of the slide's pictures, in order ("3/4" and
                                            "1 3/4" are drawn as fractions, "" = the finished picture already has it; showpic.js fillAsks has the other signs), and the words
                                            on the writing lines ("because ____"). Added to whatever marks the slide has
     steps-write/<slug>.json                  Show me's own last picture of the problem (pic.write, else keep), used everywhere else
   key = slideKey + "." + picture code (AwsajMagic.slideKey, AwsajShowPic.hash).
     node lessons/_kit/show_pics/build_show_pics.js            write the files
     node lessons/_kit/show_pics/build_show_pics.js --check    say what is out of date (a changed slide, a changed Show me picture)
     node lessons/_kit/show_pics/build_show_pics.js --list F   also save every slide with its key, words and marks to F
   Run it after a lesson page or a steps-write file changes. A drawn picture or a choice whose slide changed is named: look at the
   slide, then give the new key its marks. */
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), fs = require('fs'), path = require('path');
const LES = path.join(__dirname, '../..'), A = process.argv.slice(2), CHECK = A.includes('--check'), LIST = A.includes('--list') && A[A.indexOf('--list') + 1];
const read = (f, d) => fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : d;
const [DRAWN, PICKS, SKIP, COLORS, FILLS] = ['drawn', 'picks', 'skip', 'colors', 'fills'].map(n => read(path.join(__dirname, n + '.json'), {}));
const slugs = fs.readdirSync(LES).filter(s => /^(pk|k|g\d)/.test(s) && fs.existsSync(path.join(LES, s, 'index.html'))).sort();

/* the slides of one lesson page (runs in the browser, on the page as it is written) */
function slidesOf(html) {
  const D = new DOMParser().parseFromString(html, 'text/html'), P = window.AwsajShowPic;
  // the same words as magic.js slideKey
  const textOf = el => { if (!el) return ''; const c = el.cloneNode(true); c.querySelectorAll('svg, img, .answer, .aval, .a, .badge, .num, .dtag, .mg-a, style, template').forEach(x => x.remove()); c.querySelectorAll('.sfrac').forEach(f => { const n = f.querySelector('.fn'), d = f.querySelector('.fd'); f.replaceWith(' ' + (n ? n.textContent : '') + '/' + (d ? d.textContent : '') + ' '); }); c.querySelectorAll('br, p, div, li').forEach(x => x.after(' ')); return c.textContent.replace(/\s+/g, ' ').trim(); };
  const prompt = el => textOf(el.querySelector('.prompt, .cpr, .qtxt, .wtxt, .ctxt, .etxt, .atxt, .q, .cq') || el).replace(/^★+\s*/, '');
  const clean = s => String(s || '').replace(/^\s*Answers?:\s*/i, '').replace(/^\s*=\s*/, '').trim();
  const key = t => { let h = 5381; for (let i = 0; i < t.length; i++) h = (Math.imul(h, 33) ^ t.charCodeAt(i)) >>> 0; return h.toString(36); };
  // which problem of the Guide each slide is ("wedo-2"), as probsteps.js counts them
  let G = {}; for (const e of D.querySelectorAll('script')) { const t = e.textContent; if (!/guideProblems/.test(t)) continue; const W = { LESSON: {} }, at = t.indexOf('window.LESSON'); try { new Function('window', t.slice(at - (/Object\.assign\($/.test(t.slice(0, at)) ? 14 : 0)))(W); } catch (x) { } if (W.LESSON.guideProblems) G = W.LESSON.guideProblems; }
  const secs = [...D.querySelectorAll('section[data-sec]')], Q = new Map(), bar = s => { const b = s.querySelector(':scope > .bar'); return b ? b.textContent.trim() : ''; }, pb = s => s.querySelector(':scope > .badge.pb');
  const keys = p => Object.keys(G).filter(k => k.startsWith(p + '-')).map(k => +k.split('-')[1]).sort((a, b) => a - b), of = (sec, ok) => secs.filter(s => s.dataset.sec === sec && (!ok || ok(s)));
  [['ido', 'I Do'], ['wedo', 'We Do']].forEach(([p, sec]) => { const S = of(sec, pb), K = keys(p); if (S.length === K.length) K.forEach((n, i) => Q.set(S[i], p + '-' + n)); });
  const one = of('You Do', s => pb(s) && !s.dataset.ms && !/^Extra Practice/.test(bar(s))), yd = Object.keys(G).filter(k => k.startsWith('youdo-') && /^You Do \d+/.test(G[k].label));
  const yn = k => +/You Do (\d+)/.exec(G[k].label)[1], y0 = Math.min(...yd.map(yn));   // a mixed review day numbers its You Do 5 to 8
  if (one.length === yd.length) yd.forEach(k => Q.set(one[yn(k) - y0], k));
  const ex = Object.keys(G).filter(k => k.startsWith('exit-') && /^Exit \d+/.test(G[k].label)), es = of('Exit')[0]; if (es && ex.length === 1) Q.set(es, ex[0]);
  const X = of('You Do', s => /^Extra Practice/.test(bar(s))), xk = Object.keys(G).filter(k => /^Extra Practice \d+/.test(G[k].label));
  if (X.length === xk.length) xk.forEach(k => { const s = X[+/Practice (\d+)/.exec(G[k].label)[1] - 1]; if (s) Q.set(s, k); });
  return secs.map((x, i) => { const a = x.querySelector('.answer'); if (!a) return null; const p = prompt(x), an = clean(textOf(a)), v = P.pics(x);
    const box = v.map(e => { const b = (e.getAttribute('viewBox') || `0 0 ${parseFloat(e.getAttribute('width')) || 640} ${parseFloat(e.getAttribute('height')) || 400}`).trim().split(/[\s,]+/).map(Number); return [b[2], b[3]]; });
    return { i, q: Q.get(x) || '', key: key(p + '|' + an) + '.' + P.hash(x), p, a: an, ch: P.choices(x).map(textOf), box }; }).filter(Boolean);
}

/* Show me's last own picture: "=" keeps the picture of the step before, "+" changes part of it. A second picture that Show me draws
   beside the card (its crop is off the card) is not on the slide, so it is passed over */
function lastOwn(L, box) {
  const onCard = x => { const c = x.crop, b = box[x.n || 0]; if (!c || !b) return true; const w = Math.min(c[0] + c[2], b[0]) - Math.max(c[0], 0), h = Math.min(c[1] + c[3], b[1]) - Math.max(c[1], 0); return w > 0 && h > 0 && w * h > .3 * b[0] * b[1]; };
  let prev = null, out = null;
  for (let sp of L || []) { if (sp && typeof sp === 'object' && !Array.isArray(sp) && '+' in sp) { sp = Object.assign({}, prev && !Array.isArray(prev) ? prev : {}, sp); delete sp['+']; } if (sp === '=') sp = prev; if (sp) prev = sp;
    [].concat(sp || []).forEach(x => { if (x && x.k === 'own' && onCard(x)) out = x; }); }
  return out;
}
const R = x => typeof x === 'number' ? Math.round(x * 10) / 10 : x;
function showMe(e, o) {
  const w = e && (lastOwn((e.pic || {}).write, o.box) || lastOwn(e.keep, o.box)); if (!w || !w.marks) return null;
  const n = w.n || 0, b = w.crop ? w.crop.slice(2) : o.box[n]; if (!b || !o.box[n]) return null;
  const colors = /\bblue\b/i.test(o.p);       // "trace it in blue": the color is part of the answer
  const red = c => c === 'b' && !colors ? 'r' : c;
  const m = w.marks.filter(q => !(q[0] === 't' && (/^\s*\??\s*$/.test(q[3])))).map(q => { q = q.map(R); const t = q[0];
    if (t === 'ring' || t === 'oval') { q[5] = red(q[5]) || 'r'; q.length = 6; } else if (t === 't') q[4] = red(q[4] || 'k'); else if (t === 'line' || t === 'arrow') q[5] = red(q[5] || 'r'); else if (t === 'path') q[2] = red(q[2] || 'r'); else if (t === 'dot') q[3] = red(q[3] || 'r'); return q; });
  return m.length ? { m, n, u: Math.max(b[0] / 624, b[1] / (w.h || 380)) } : null;
}

// colors.json: where each kind of mark keeps its color. A letter changes the shapes only (rings, arrows and written numbers stay red)
const AT = { paint: 2, path: 2, dot: 3, c: 4, line: 5, fill: 5, t: 4, ring: 5, oval: 5, arrow: 5 };
const paintAs = (m, K) => m.map((q, i) => { let to = null; for (const k in K) { const r = /^(\d+)(?:-(\d+))?$/.exec(k); if (r ? i >= +r[1] && i <= +(r[2] || r[1]) : !/^(t|ring|oval|arrow)$/.test(q[0]) && q[AT[q[0]]] === k) to = K[k]; } if (to === '') return null; if (!to || !AT[q[0]]) return q; q = q.slice(); q[AT[q[0]]] = to; return q; }).filter(Boolean);

(async () => {
  const b = await chromium.launch(), out = {}, list = [], seen = { drawn: new Set(), picks: new Set(), skip: new Set(), colors: new Set(), fills: new Set() }; let at = 0;
  await Promise.all([0, 1, 2, 3].map(async () => { const p = await b.newPage(); await p.setContent('<p>x'); await p.addScriptTag({ path: path.join(LES, 'player/showpic.js') });
    for (let s; (s = slugs[at++]);) { const html = fs.readFileSync(path.join(LES, s, 'index.html'), 'utf8'), id = (/window\.LESSON\s*=\s*\{"id":\s*"([^"]+)"/.exec(html) || [])[1]; if (!id) continue;
      const S = await p.evaluate(slidesOf, html), W = read(path.join(LES, 'steps-write', s + '.json'), {}), L = {};
      for (const o of S) { const d = (DRAWN[s] || {})[o.key], c = (PICKS[s] || {})[o.key], no = (SKIP[s] || {})[o.key], e = {};
        if (d) { seen.drawn.add(s + ' ' + o.key); const U = i => Math.max(o.box[i][0] / 640, o.box[i][1] / 400, .18); if (d.m || d.w) { if (d.m) { e.m = d.m; e.u = d.u || U(d.n || 0); if (d.n) e.n = d.n; if (d.more) e.more = d.more; } if (d.w) e.w = d.w; } else if (Array.isArray(d)) { e.m = d; e.u = U(0); } else { const [f, ...more] = Object.keys(d).map(Number); e.m = d[f]; e.u = U(f); if (f) e.n = f; if (more.length) e.more = more.map(i => [i, d[i], Math.round(U(i) * 1000) / 1000]); } } else if (no) seen.skip.add(s + ' ' + o.key); else { const w = o.q && showMe(W[o.q], o); if (w) { e.m = w.m; e.u = w.u; if (w.n) e.n = w.n; } }
        const K = (COLORS[s] || {})[o.key]; if (K && e.m) { seen.colors.add(s + ' ' + o.key); e.m = paintAs(e.m, K); if (!e.m.length) { delete e.m; delete e.u; delete e.n; } }
        if (e.u) e.u = Math.round(e.u * 1000) / 1000;
        if (c) { seen.picks.add(s + ' ' + o.key); if (Array.isArray(c)) e.p = c; else e.x = c.x; }
        const f = (FILLS[s] || {})[o.key]; if (f) { seen.fills.add(s + ' ' + o.key); if (f.q) e.q = f.q; if (f.w) e.w = f.w; }
        if (e.m || e.p || e.x || e.w || e.q) L[o.key] = e; if (LIST) list.push(Object.assign({ s, src: d ? 'drawn' : e.m ? 'showme' : '' }, o, { m: e.m, pick: e.p, out: e.x })); }
      if (Object.keys(L).length) out[s] = { id, L }; } }));
  await b.close(); let bad = 0;
  for (const [n, F] of [['drawn', DRAWN], ['picks', PICKS], ['skip', SKIP], ['colors', COLORS], ['fills', FILLS]]) for (const s in F) for (const k in F[s]) if (!seen[n].has(s + ' ' + k)) { bad++; console.log(`  ${n}.json: no slide of ${s} has the key ${k} any more (its words, choices or picture changed)`); }
  const G = {}; for (const s of slugs) if (out[s]) (G[/^(pk|k|g\d)/.exec(s)[1]] = G[/^(pk|k|g\d)/.exec(s)[1]] || {})[out[s].id] = out[s].L;
  for (const g in G) { const f = path.join(LES, 'player/showpic', g + '.json'), t = JSON.stringify(G[g]), n = Object.values(G[g]).flatMap(Object.values), was = fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : '';
    console.log(`${g}: ${n.filter(e => e.m).length} finished pictures, ${n.filter(e => e.p || e.x).length} slides with choices, ${Math.round(t.length / 1024)} KB`);
    if (CHECK) { if (was !== t) { bad++; const O = was ? JSON.parse(was) : {}, D = Object.keys(G[g]).filter(i => JSON.stringify(O[i]) !== JSON.stringify(G[g][i])); console.log(`  showpic/${g}.json is out of date for ${D.slice(0, 8).join(', ')}${D.length > 8 ? ` and ${D.length - 8} more` : ''}: run build_show_pics.js`); } } else fs.writeFileSync(f, t); }
  if (LIST) fs.writeFileSync(LIST, JSON.stringify(list));
  console.log(bad ? `${bad} to look at` : 'all up to date'); process.exit(CHECK && bad ? 1 : 0);
})();
