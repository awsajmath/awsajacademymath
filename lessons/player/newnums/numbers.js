/* New numbers in the slide: counting (sequences and number tracks), number lines, tens and ones pictures, more and less, compare
   and order (kit for newnums.js; read README.md first).
   Every problem is read the same way: its words are cut into known sentences (rules), and each number in them must be the number
   that the rule gives for the problem's own model. The same rules then write the words for the new model.
   A problem with one word, number or shape that no rule knows is not taken. */
(function (reg) { if (typeof module !== 'undefined' && module.exports) module.exports = reg; else reg(window.AwsajNewNums.core); })(function (C) {
  'use strict';
  const { fmt, tokens, boxHTML, pick, uniq } = C;
  const rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1)), num = s => +String(s).replace(/,/g, ''), r1 = n => String(+(+n).toFixed(2));
  const dec = s => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&'), enc = s => s.replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = rnd(0, i); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const list = a => a.length < 2 ? a.map(fmt).join('') : a.slice(0, -1).map(fmt).join(', ') + ' and ' + fmt(a[a.length - 1]);
  const gradeOf = at => { const g = String((at.params || {}).grade || at.grade || ''); return /^PK/i.test(g) ? 0 : /^K/i.test(g) ? 0 : +(/\d/.exec(g) || [NaN])[0]; };
  const sum = a => a.reduce((x, y) => x + y, 0);

  /* ================================================================ words: a block's text with # for each number */
  function view(html) {
    const tok = tokens(html), N = []; let s = '';
    for (const t of tok) {
      if (t.t === 'n') { const an = (/data-an="([^"]*)"/.exec(t.open || '') || [])[1]; N.push({ box: !!t.box, v: Number.isNaN(t.v) ? dec(an) : t.v, sch: /\[ (?:[a-d]\) )?$/.test(s) }); s += '#'; }
      else s += t.t === 'o' ? t.v : dec(t.raw.replace(/<span class="s(?:ch|pick)[^>]*>/g, ' [ ').replace(/<[^>]*>/g, ' ')).replace(/[★☆]/g, ' ');
    }
    return { tok, N, s: s.replace(/\s+/g, ' ').trim() };
  }
  // rules: [regex, (M, own, m, at) => values]. Each piece of the text must be one rule, and its numbers the rule's
  function fit(V, b, rules, M) {
    let p = 0, k = 0; const acc = [];
    outer: while (p < V.s.length) {
      if (V.s[p] === ' ') { p++; continue; }
      for (const [re, f] of rules) {
        const m = new RegExp('(?:' + re.source + ')', 'yi' ); m.lastIndex = p; const x = m.exec(V.s); if (!x || !x[0]) continue;
        const c = (x[0].match(/#/g) || []).length, own = V.N.slice(k, k + c).map(n => n.v), v = f ? f(M, own, x, { b, k }) : [];
        if (!v || v.length !== c || v.some((y, i) => own[i] !== null && own[i] !== y)) continue;
        acc.push({ f, own, x, at: { b, k } }); k += c; p = m.lastIndex; continue outer;
      }
      return null;
    }
    return acc;
  }
  const signBox = (t, v, cell) => { const an = / data-an=/.test(t.open), o = cell && !an ? t.open : t.open.replace(/ data-an="[^"]*"/, '').replace(/^<span/, `<span data-an="${enc(v)}"`); return /\bjbox\b/.test(o) ? o + `<span class="jd"><span class="kd ans">${enc(v)}</span></span></span>` : o + t.raw.slice(t.open.length); };
  // a box with a big number keeps its comma places, as the lesson's own
  const numBox = (t, v) => { const h = boxHTML(t, v), S = fmt(v); if (!S.includes(',') || !/\bjbox\b/.test(t.open)) return h; const kd = (/<span class="(kd[^"]*)"/.exec(t.raw) || [])[1] || 'kd ans'; return h.slice(0, h.indexOf('>') + 1) + S.split('').map(c => c === ',' ? '<span class="js" data-c=","></span>' : `<span class="jd"><span class="${kd}">${c}</span></span>`).join('') + '</span>'; };
  const UNIT = '(ten thousand|hundred thousand|thousand|hundred|ten|one)';
  function refill(V, acc, M, cell, sb) {
    const vals = []; for (const a of acc) { if (!a.f) continue; const v = a.f(M, a.own, a.x, a.at); if (!v || v.length !== a.own.length || v.some(y => y == null || typeof y === 'number' && !(Number.isInteger(y) && y >= 0))) return null; vals.push(...v); }
    let k = 0, last = null;
    return V.tok.map(t => {
      if (t.t !== 'n') { const l = last; last = null; return l === null || t.t === 'o' ? t.raw : t.raw.replace(new RegExp('^((?:&nbsp;|\\s)*)' + UNIT + 's?\\b'), (m, a, u) => a + u + (l.v === 1 ? '' : 's')); }
      const v = vals[k++]; last = { v, box: t.box }; if (t.box && sb && /\bsbox\b/.test(t.open)) sb.push(typeof v === 'string' ? v : fmt(v));
      return !t.box ? fmt(v) : typeof v === 'string' ? signBox(t, v, cell) : numBox(t, v);
    }).join('');
  }

  /* ---------------------------------------------------------------- the problem as parts: words and pictures of each block */
  function split(html) {
    const out = []; let i = 0;
    while (true) {
      const a = html.indexOf('<svg', i); if (a < 0) { if (html.slice(i)) out.push({ html: html.slice(i) }); return out; }
      if (a > i) out.push({ html: html.slice(i, a) }); let d = 0, m; const re = /<(\/?)svg\b/g; re.lastIndex = a; while ((m = re.exec(html))) { d += m[1] ? -1 : 1; if (!d) break; } if (!m) return null;
      i = html.indexOf('>', m.index) + 1; out.push({ svg: html.slice(a, i) });
    }
  }
  function docOf(at) {
    const B = [], tags = []; if (at.blocks.some(b => /<(?:aw-(?!more)|img|table|canvas)|class="s?frac/.test(b.html))) return null;
    for (const b of at.blocks) { if (/\bwtag\b/.test(b.cls)) { B.push(null); const c = /\bto (\d+)\b/.exec(b.html); if (c) tags.cap = +c[1]; else tags.push(...(b.html.match(/\d[\d,]*/g) || []).map(num)); continue; } const p = split(b.html); if (!p) return null; B.push(p.map(x => x.svg ? x : { V: view(x.html) })); }
    const flat = [].concat(...B.map((p, b) => (p || []).map(x => Object.assign(x, { b })))); return { B, tags, cell: at.kind === 'cell', svgs: flat.filter(x => x.svg), views: flat.filter(x => x.V), all: flat.filter(x => x.V).map(x => x.V.s).join(' ') };
  }
  const fitAll = (doc, rules, M) => doc.views.every((x, i) => (x.acc = fit(x.V, i, rules, M)));
  // the new blocks: svg(part) gives the new picture; null anywhere = try again
  function build(doc, M, svg) {
    let bad = false; const sb = doc.sb = [], bl = doc.B.map(p => p && p.map(x => { const h = x.svg ? svg(x) : refill(x.V, x.acc, M, doc.cell, sb); if (h == null) bad = true; return h; }).join('')); return bad ? null : bl;
  }
  const boxes = doc => [].concat(...doc.views.map(x => x.V.N.filter(n => n.box)));

  /* ================================================================ pictures: the drawn parts of an SVG, with their place in the whole picture */
  function parse(svg) {
    const els = [], st = [], re = /<(\/?)([\w-]+)([^>]*)>([^<]*)/g; let m, bad = false;
    while ((m = re.exec(svg))) {
      const [all, z, t, a, txt] = m;
      if (t === 'svg') { if (z) st.pop(); else { const g = k => (new RegExp('\\b' + k + '="([^"]*)"').exec(a) || [])[1], vb = (g('viewBox') || '').split(/[ ,]+/).map(Number), up = st[st.length - 1] || null, s = up && vb[2] && g('width') ? parseFloat(g('width')) / vb[2] : 1, o = up ? { x: up.x + up.s * ((+g('x') || 0) - (vb[0] || 0) * s), y: up.y + up.s * ((+g('y') || 0) - (vb[1] || 0) * s), s: up.s * s } : { x: 0, y: 0, s: 1 }; st.push(o); if (st.length === 1) els.vb = vb; } continue; }
      if (t === 'g' || t === 'title') { if (/transform/.test(a)) bad = true; continue; }
      if (z) { const e = els[els.length - 1]; if (e) e.j = re.lastIndex - txt.length; continue; }
      const A = {}; a.replace(/([\w-]+)="([^"]*)"/g, (x, k, v) => { A[k] = v; }); if (A.transform) bad = true;
      const e = { t, A, txt: dec(txt.trim()), i: m.index, j: re.lastIndex, o: st[st.length - 1] }, n = k => +A[k] || 0;
      if (t === 'rect') Object.assign(e, { x: n('x'), y: n('y'), w: n('width'), h: n('height') });
      else if (t === 'circle') Object.assign(e, { x: n('cx') - n('r'), y: n('cy') - n('r'), w: 2 * n('r'), h: 2 * n('r') });
      else if (t === 'ellipse') Object.assign(e, { x: n('cx') - n('rx'), y: n('cy') - n('ry'), w: 2 * n('rx'), h: 2 * n('ry') });
      else if (t === 'line') Object.assign(e, { x: Math.min(n('x1'), n('x2')), y: Math.min(n('y1'), n('y2')), w: Math.abs(n('x1') - n('x2')), h: Math.abs(n('y1') - n('y2')) });
      else if (t === 'text') Object.assign(e, { x: n('x'), y: n('y'), w: 0, h: 0 });
      else if (t === 'polygon') { const q = (A.points || '').split(/[ ,]+/).map(Number), X = q.filter((v, i) => i % 2 === 0), Y = q.filter((v, i) => i % 2); Object.assign(e, { x: Math.min(...X), y: Math.min(...Y), w: Math.max(...X) - Math.min(...X), h: Math.max(...Y) - Math.min(...Y) }); }
      else if (t === 'path') { const q = (A.d || '').match(/-?[\d.]+/g) || []; Object.assign(e, { x: +q[0], y: +q[1], w: 0, h: 0 }); }
      else bad = true;
      e.cx = e.x + e.w / 2; e.cy = e.y + e.h / 2; els.push(e);
    }
    return bad ? null : els;
  }
  const edit = (svg, E) => { E.sort((a, b) => b.i - a.i || b.j - a.j).forEach(e => { svg = svg.slice(0, e.i) + e.s + svg.slice(e.j); }); return svg; };
  const raw = (svg, e) => svg.slice(e.i, e.j);
  const wide = (s, fs) => fs * String(s).split('').reduce((a, c) => a + (c === ',' ? .28 : .6), 0);
  // a number's text element with a new number; the letters get smaller only when the room is too small
  function textOf(svg, e, v, room) {
    const s = typeof v === 'number' ? fmt(v) : v, fs = +e.A['font-size'] || 20, k = room ? Math.min(1, room / wide(s, fs)) : 1; if (k < .62) return null;
    let h = raw(svg, e).replace(/>[^<]*<\/text>$/, '>' + s + '</text>'); if (k < 1) h = h.replace(/font-size="[^"]*"/, `font-size="${r1(fs * k)}"`); return h;
  }
  const at2 = (e, x, y) => [e.o.x + e.o.s * x, e.o.y + e.o.s * y];

  /* ================================================================ number tracks and lists: numbers with one equal step */
  // how far up a count is, for its step and grade: 1, 2, 3, 4; 0 = outside
  function band(k, lo, hi, g) {
    const up = l => { const i = l.findIndex(x => hi <= x); return i + 1; }, m = lo % k === 0; if (lo < 0) return 0;
    if (k === 1) return up(g === 0 ? [10, 20, 50, 100] : g === 1 ? [20, 50, 100, 120] : [50, 100, 500, 1000]);
    if (k === 3 && g < 3) return up(m ? [15, 30, 60, 100] : []);
    if (k === 2) return up(g <= 1 ? [20, 50, 100] : [20, 50, 100, 200]);
    if (k === 5) return !m ? 0 : up(g <= 1 ? [50, 100, 120] : [50, 100, 200, 1000]);
    if (k === 10) return m && hi <= 100 ? 1 : g === 0 ? 0 : hi <= 100 ? 2 : hi <= (g === 1 ? 120 : 200) ? 3 : g > 1 && hi <= 1000 ? 4 : 0;
    if (k === 50) return !m || g < 2 ? 0 : up([300, 600, 1000]);
    if (k === 100) return g < 2 && !(m && hi <= 1000) ? 0 : m && hi <= 500 ? 1 : m && hi <= 1000 ? 2 : g < 2 ? 0 : hi <= 1000 ? 3 : g > 2 && hi <= 10000 ? 4 : 0;
    if (k === 1000) return g < 3 ? 0 : m && hi <= 5000 ? 1 : m && hi <= 10000 ? 2 : hi <= 10000 ? 3 : g > 3 && hi <= 100000 ? 4 : 0;
    return !m || k > 12 ? 0 : hi <= 5 * k ? 1 : hi <= 8 * k ? 2 : hi <= 12 * k ? 3 : hi <= 16 * k && k < 5 ? 4 : 0;
  }
  const TOP = (k, g) => k === 1 || k === 100 || k === 1000 || k === 10 ? 4 : k === 2 || k === 5 ? (g <= 1 ? 3 : 4) : k === 3 && g < 3 ? 4 : 3;
  // every start in a band
  function starts(k, len, back, b, g, own) {
    const o = [], span = (len - 1) * k, un = k > 2 && k !== 10 && k !== 100 && k !== 1000 ? k : k === 2 ? 2 : k >= 100 ? k / 10 : 1;
    for (let lo = k === 2 ? own % 2 : 0; lo + span <= 10000 * (k >= 1000 ? 10 : 1) && lo <= 100 * k * (k === 1 ? 10 : 1); lo += un) if (band(k, lo, lo + span, g) === b && !(k !== 1 && b > 2 && lo % k === 0 && (k === 10 || k === 100 || k === 1000) && Math.random() < .8)) o.push(back ? lo + span : lo);
    return o;
  }

  // the number tracks of a picture: rows of boxes that touch, each with its number or empty
  function tracksOf(svg) {
    const P = parse(svg); if (!P || P.some(e => !/^(rect|text|path|polygon|circle)$/.test(e.t))) return null;
    const R = P.filter(e => e.t === 'rect'), T = P.filter(e => e.t === 'text'), out = []; let used = 0;
    for (const e of R) { const l = out[out.length - 1], q = l && l[l.length - 1].e; if (q && q.o === e.o && Math.abs(q.y - e.y) < .6 && Math.abs(q.h - e.h) < .6 && Math.abs(q.w - e.w) < .6 && Math.abs(q.x + q.w - e.x) < .8) l.push({ e }); else out.push([{ e }]); }
    if (!out.length || out.some(l => l.length < 3)) return null;
    for (const l of out) for (const c of l) { const t = T.filter(t => t.o === c.e.o && Math.abs(t.x - c.e.cx) < 2 && t.y > c.e.y && t.y < c.e.y + c.e.h + 2); if (t.length > 1) return null; if (t[0]) { c.txt = t[0]; used++; if (/^\d[\d,]*$/.test(t[0].txt)) c.v = num(t[0].txt); else return null; } }
    const more = T.filter(t => !out.some(l => l.some(c => c.txt === t))), hops = more.filter(t => /^[+−-]\d+$/.test(t.txt)), names = more.filter(t => /^\d+s$/.test(t.txt)); if (hops.length + names.length !== more.length) return null;
    const ring = P.filter(e => e.t === 'circle'), dec0 = P.filter(e => /path|polygon/.test(e.t)); if (dec0.length && !hops.length) return null;
    return { svg, P, rows: out, hops: hops.map(t => num(t.txt.slice(1))), names: names.map(t => parseInt(t.txt, 10)), ring };
  }
  // the same track with new numbers: vals[row][cell], open[row] = the empty places
  function trackHTML(T, vals, open) {
    const E = [], tpl = T.rows[0].find(c => c.txt) || T.rows.map(l => l.find(c => c.txt)).find(Boolean); if (!tpl) return null; let ok = true;
    T.rows.forEach((l, r) => { const tp = l.find(c => c.txt) || tpl; l.forEach((c, i) => {
      if (open[r].has(i)) { if (c.txt) E.push({ i: c.txt.i, j: c.txt.j, s: '' }); return; }
      const s = textOf(T.svg, tp.txt, vals[r][i], c.e.w - 6); if (!s) { ok = false; return; } const h = s.replace(/ x="[^"]*"/, ` x="${r1(c.e.cx)}"`).replace(/ y="[^"]*"/, ` y="${r1(+tp.txt.A.y + c.e.y - tp.e.y)}"`);
      if (c.txt) E.push({ i: c.txt.i, j: c.txt.j, s: h }); else E.push({ i: c.e.j, j: c.e.j, s: h });
    }); }); return ok ? edit(T.svg, E) : null;
  }

  const LISTRE = /(?<![\w×÷=+−<>] ?)#(?:(?: ?, ?| · )#)+(?! ?[×÷=+−<>])/g;
  const TASK = '(?:★ ?)*(?:Then )?(?:Fill(?: in)?|Complete|Write|Find|Use) (?:the|in the|all the|each) (?:missing |empty |next )?(?:even |odd )?(?:number lines?|number tracks?|numbers?|multiples?|tracks?|boxes)(?: on the (?:number )?(?:line|track))?(?: in the boxes)?';
  const SEQR = [
    [/# groups? of # = #/, () => null],
    [/Count (?:on |forward |backward |back )?in #s(?: and(?: in)? #s)?/, (M, o) => o.length === 1 ? (M.ks.length === 1 ? [M.ks[0]] : null) : M.ks.length === 2 ? M.ks : null],
    [/Count on(?: and back|, then back|\. Then count back),?(?: in #s)?/, (M, o) => o.length ? [M.ks[0]] : []],
    [/(?:Count (?:on|forward|backward|back|to #)|Counting|Count|Keep counting|Start)/, (M, o) => o.length ? null : []],
    [/(?:, )?forward and backward/], [/on the number line/], [/in #s/, M => [M.ks[0]]],
    [/from # to #/, M => [M.S[0].v[0], M.S[0].v[M.S[0].v.length - 1]]], [/(?:from|at) #/, M => [M.S[0].v[0]]], [/to #/, M => [M.S[0].v[M.S[0].v.length - 1]]],
    [/(?:Write|Find) the (?:missing )?multiples of #/, M => [M.ks[0]]], [new RegExp(TASK)], [/Fill (?:the track|the boxes|the gaps)/], [/What (?:number )?comes next\?/], [/(?:What|Which) number is missing\?/], [/Find the jump/], [/Start from the numbers you know/], [/Complete/],
    [/What (?:number )?comes (after|before) #\?/, (M, o, m) => M.next ? [M.next[0]] : [M.S[0].v[at0(M, o[0])]]],
    [/(?:After|Before) # (?:comes|is) #/, (M, o, m) => { if (M.next) return M.next; const i = at0(M, o[0]), j = i + (/after/i.test(m[0]) === M.S[0].d > 0 ? 1 : -1); return i < 0 || j < 0 || j >= M.S[0].v.length ? null : [M.S[0].v[i], M.S[0].v[j]]; }],
    [/The (last|first) number is #/, (M, o, m) => [M.S[0].v[/last/i.test(m[0]) ? M.S[0].v.length - 1 : 0]]],
    [/It goes up in #s?/, M => [M.ks[0]]], [/The missing number is #/, M => { const i = [...M.S[0].open]; return i.length === 1 ? [M.S[0].v[i[0]]] : null; }],
    [/# × # = #/, (M, o) => { const v = M.S[0].v, h = v[v.length - 1], k = M.ks[0]; return v[0] === 0 && M.S[0].d > 0 && o[0] !== k ? [h / k, k, h] : null; }],
    [/#(?:(?: ?, ?| · )#)*/, (M, o, m, at) => { if (M.next && o.length === 1) return [M.next[1]]; const s = M.L[at.b + ':' + at.k]; return s == null ? null : M.S[s].v; }],
    [/[.:,;?]/]
  ];
  const at0 = (M, v) => { const i = M.own ? M.own.indexOf(v) : M.S[0].v.indexOf(v); return i; };

  function readSeq(at) {
    const doc = docOf(at); if (!doc) return null; const g = gradeOf(at); if (Number.isNaN(g)) return null;
    if (/#s/.test(doc.all) === false && /\bin \w+s\b/i.test(doc.all.replace(/in the \w+/g, ''))) return null;
    let T = null; if (doc.svgs.length > 1) return null;
    if (doc.svgs.length) { T = tracksOf(doc.svgs[0].svg); if (!T || T.ring.length > 1 || T.ring.length && !/(?:after|before) #/i.test(doc.all)) return null; }
    // the lists in the words and the tracks: each one a row of numbers
    const S = [], L = {}; let next = null;
    doc.views.forEach((x, b) => { let m; LISTRE.lastIndex = 0; while ((m = LISTRE.exec(x.V.s))) { const k = (x.V.s.slice(0, m.index).match(/#/g) || []).length, c = (m[0].match(/#/g) || []).length; if (c < 3) continue; const N = x.V.N.slice(k, k + c); L[b + ':' + k] = S.length; S.push({ v: N.map(n => n.v), open: new Set(N.map((n, i) => n.box ? i : -1).filter(i => i >= 0)), text: true }); } });
    if (T) T.rows.forEach((l, r) => { const o = { v: l.map(c => c.v == null ? null : c.v), open: new Set(l.map((c, i) => c.txt ? -1 : i).filter(i => i >= 0)), row: r }; if (o.v.some(v => v !== null)) S.push(o); else S.push(null); });
    if (S.some(x => !x)) return null;
    if (!S.length) {                                                                // "What comes after 20? [25]"
      const m = /^(?:Count (on |back )?in #s\. )?What (?:number )?comes (after|before) #\?(?: (?:After|Before) # is)? #(?: ?\.)?$/.exec(doc.all); if (!m || doc.views.length > 2) return null; const N = [].concat(...doc.views.map(x => x.V.N)), z = /in #s/.test(m[0]) ? 1 : 0, k = z ? N[0].v : 1, d = /back/.test(m[1] || '') !== (m[2] === 'before') ? -k : k, e = N[N.length - 1].v; if (e !== N[z].v + d) return null;
      S.push({ v: [N[z].v, e], open: new Set([1]), text: true }); next = S[0].v;
    }
    for (const s of S) { const kn = s.v.map((v, i) => [i, v]).filter(x => x[1] !== null); if (kn.length < 2 && !(kn.length === 1 && T && /count|track/i.test(doc.all))) return null;
      if (kn.length < 2) s.d = 0; else s.d = (kn[1][1] - kn[0][1]) / (kn[1][0] - kn[0][0]); s.kn = kn; if (!Number.isInteger(s.d)) return null; }
    const said = doc.views.map(x => { const m = /in #s(?: and(?: in)? #s)?/.exec(x.V.s); if (!m) return []; const k = (x.V.s.slice(0, m.index).match(/#/g) || []).length; return x.V.N.slice(k, k + (m[0].match(/#/g) || []).length).map(n => n.v); }).flat();
    for (const s of S) if (!s.d) s.d = (/\bback/i.test(doc.all) ? -1 : 1) * (said[0] || 1);
    for (const s of S) { const [i0, v0] = s.kn[0]; if (!s.d || s.v.some((v, i) => v !== null && v !== v0 + (i - i0) * s.d)) return null; s.v = s.v.map((v, i) => v0 + (i - i0) * s.d); s.k = Math.abs(s.d); s.open = new Set(s.open); if (s.v.some(v => v < 0)) return null; }
    const ks = uniq(S.map(s => s.k)); if (T && T.names.length) { if (T.names.join() !== S.filter(s => s.row != null).map(s => s.k).join()) return null; } if (T && T.hops.some(h => h !== ks[0]) || T && T.hops.length && ks.length > 1) return null;
    if (doc.tags.some(t => !ks.includes(t)) || !boxes(doc).length && !T) return null;
    if (!S.some(s => s.open.size)) {                                                // "Before 7 is [6]." beside a full track: the empty place is in the words
      const m = /(Before|After) # (?:is|comes) #/.exec(doc.all), i = m && S.length === 1 && boxes(doc).length === 1 ? S[0].v.indexOf(boxes(doc)[0].v) : -1; if (i < 0) return null; S[0].ask = i;
    }
    if (doc.tags.cap && S.some(s => Math.max(...s.v) > doc.tags.cap)) return null;
    const M = { S, L, ks, next }; if (!fitAll(doc, SEQR, M)) return null;
    // the level: how far up the count is; the same numbers in the words and on the track move together
    const b = Math.max(...S.map(s => band(s.k, Math.min(...s.v), Math.max(...s.v), g))); if (S.some(s => !band(s.k, Math.min(...s.v), Math.max(...s.v), g))) return null;
    const free = T && S.every(s => s.row != null) && !/# × #|The missing number|(?:comes|is) #/.test(doc.all) && S.every(s => s.v.length > 4);       // only a track: its empty boxes can change too
    return { fam: 'seq', cap: doc.tags.cap || 1e9, doc, M, T, g, b, free, times: /# × # = #/.test(doc.all), key: S.map(s => s.v.join()).join('|') + S.map(s => [...s.open].join()).join('|'), lv: b, harder: b, lo: free ? 0 : 1, hi: Math.max(...ks.map(k => TOP(k, g))) + (free ? 1 : 0) };
  }
  function makeSeq(D, lv) {
    const { S, L, next } = D.M, top = Math.max(...D.M.ks.map(k => TOP(k, D.g))), b = Math.max(1, Math.min(lv, top)), mv = {}, N = [];
    for (const s of S) {
      let d = mv[s.v[0]];
      if (d == null) { const lens = S.filter(x => x.v[0] === s.v[0]), back = s.d < 0;
        const ss = starts(s.k, Math.max(...lens.filter(x => x.d * s.d > 0).map(x => x.v.length)), back, b, D.g, s.v[0]).filter(x => lens.every(y => { const e = x + y.d * (y.v.length - 1); return e >= 0 && band(y.k, Math.min(x, e), Math.max(x, e), D.g) && Math.max(x, e) <= Math.min(D.cap, 1e5); }) && !(D.times && x));
        if (D.times) return null; if (!ss.length && lv !== D.b) { if (!D.free) return null; } if (!ss.length) return null; let z = s.k === 1 && s.v[0] % 10 === 0 && s.v.length > 9 ? ss.filter(x => x % 10 === 0) : s.k > 2 && !s.v.includes(0) ? ss.filter(x => x && x + s.d * (s.v.length - 1)) : ss; if (z.every(x => x === s.v[0])) z = ss; d = pick(z.length ? z : ss) - s.v[0]; mv[s.v[0]] = d; }
      const n = Object.assign({}, s, { v: s.v.map(x => x + d) }), len = s.v.length;
      // the first level has fewer empty boxes than the lesson's, the last one more
      if (D.free) { const c = s.open.size, w = lv < 1 ? Math.max(1, Math.floor(c / 2)) : lv > top ? Math.min(len - 2, c + Math.max(1, Math.ceil(c / 2))) : c;
        if (lv < 1 && w === c || lv > top && w === c) return null;
        if (w === c && !d) { const first = [...s.v.keys()].filter(i => !s.open.has(i)).slice(0, 2); n.open = new Set(shuffle([...s.v.keys()].filter(i => !first.includes(i))).slice(0, c)); if (n.open.size < c) return null; }
        if (w !== c) { const fix = new Set([...s.open]); if (w < c) n.open = new Set(shuffle([...fix]).slice(0, w)); else { const can = shuffle(s.v.map((x, i) => i).filter(i => !fix.has(i))); const keep = [...s.v.keys()].filter(i => !fix.has(i)).slice(0, 2); for (const i of can) if (fix.size < w && !(keep.length === 2 && keep.includes(i))) fix.add(i); if (fix.size < w) return null; n.open = fix; } } }
      n.open = new Set([...n.open].sort((x, y) => x - y)); N.push(n);
    }
    if (N.some((n, i) => i && n.k === N[0].k && n.d === N[0].d && n.v.length === N[0].v.length && n.v[0] === N[0].v[0] && S[i].v[0] !== S[0].v[0])) return null;
    const M = { S: N, L, ks: D.M.ks, next: next && N[0].v, own: S[0].v }; if (S.every((s, i) => s.v.join() === N[i].v.join() && [...s.open].join() === [...N[i].open].join())) return null;
    const rows = N.filter(s => s.row != null), blocks = build(D.doc, M, () => trackHTML(D.T, rows.map(s => s.v), rows.map(s => s.open))); if (!blocks) return null;
    // Show answer writes in the empty boxes of the track
    const m = []; if (D.T) rows.forEach((s, r) => s.open.forEach(i => { const c = D.T.rows[r][i].e, tp = D.T.rows[r].find(c => c.txt) || D.T.rows[0].find(c => c.txt), fs = +tp.txt.A['font-size'], z = Math.min(fs, fs * (c.w - 6) / wide(fmt(s.v[i]), fs)); m.push(['t', ...at2(c, c.cx, c.cy + 1).map(x => +r1(x)), fmt(s.v[i]), 'r', +r1(z * c.o.s)]); }));
    N.forEach(s => { if (s.ask != null) s.open = new Set([s.ask]); });
    const answers = uniq([].concat(...N.map(s => [...s.open].map(i => s.v[i])))).map(fmt);
    return Object.assign({ key: N.map(s => s.v.join()).join('|') + N.map(s => [...s.open].join()).join('|'), harder: lv, blocks, answers, marks: { v: [], pic: m.length ? { m, n: 0, u: 1 } : undefined } }, seqTalk(N));
  }
  // the words for a count: the first empty place decides what to ask
  function seqTalk(N) {
    const s = N.find(x => x.open.size), { v, k, d } = s, back = d < 0, i = [...s.open].find(i => i > 0 && !s.open.has(i - 1)), j = i == null ? [...s.open][s.open.size - 1] : i, bef = i == null, X = fmt(v[j]), near = v[bef ? j + 1 : j - 1], F = fmt(near), one = k === 1, all = v.map(fmt).join(', ');
    const more = back ? 'less' : 'more', Ks = one ? 'ones' : fmt(k) + 's', opp = back ? 'more' : 'less', way = back ? 'back' : 'on';
    const three = (() => { const a = Math.max(0, Math.min(bef ? j : j - 2, v.length - 3)), w = v.slice(a, a + 3); return w; })(), hide = three.map(x => x === v[j] ? `[${X}]` : fmt(x)).join(', ');
    const lo = Math.min(...v), hi = Math.max(...v), W = v.length > 8 ? (() => { const a = Math.max(0, Math.min(j - 4, v.length - 8)); return v.slice(a, a + 8); })() : v, ln = n => ({ k: 'line', lo: Math.min(...W), hi: Math.max(...W), step: k, jumps: W.slice(0, -1).map((x, q) => [x, W[q + 1], (back ? '− ' : '+ ') + fmt(k)]).slice(0, n) }), stop = Math.max(1, W.indexOf(v[j]));
    const wrong = one ? (back ? near + (bef ? -1 : 1) : near + (bef ? -1 : 1) * 2) : bef ? near + (back ? -1 : 1) * 1 : near + (back ? -1 : 1), W1 = fmt(Math.max(0, wrong === v[j] ? wrong + 1 : wrong));
    const goal = N.map(s => s.v.map((x, q) => s.open.has(q) ? '?' : fmt(x)).join(', ')).join(' and '), rest = N.filter(x => x !== s && x.v.join() !== s.v.join()).map(x => `The other numbers are ${x.v.map(fmt).join(', ')}.`);
    const ex = bef ? `${X} is ${fmt(k)} ${opp} than ${F}.` : `${X} is ${fmt(k)} ${more} than ${F}.`;
    return { goal, eqs: N.map(s => s.v.map(fmt).join(', ')), plain: N.map(s => s.v.map(fmt).join(', ')).join('; '),
      tools: { best: [{ k: 'numberline', from: Math.min(...W), to: Math.max(...W), step: k, labels: 'all', marks: [] }].concat(one && v.length <= 12 ? [{ k: 'numbertrack', from: Math.min(...v), to: Math.max(...v), hide: [...s.open].map(q => v[q]) }] : []), hands: [], see: [{ k: 'numberline', from: Math.min(...W), to: Math.max(...W), step: k, labels: 'all', marks: [] }] },
      talk: { intro: `In this problem we count ${way} in ${Ks}.`, point: `Each number is ${fmt(k)} ${more} than the number before it. ${ex}`,
        steps: [`Say the numbers you see: ${v.filter((x, q) => !s.open.has(q)).slice(0, 4).map(fmt).join(', ')}.`, `Each number is ${fmt(k)} ${more} than the one before.`, bef ? `Go back 1 step from ${F}: ${X}.` : `Count ${way} from ${F}: ${X}.`, s.open.size > 1 ? 'Fill in the other empty places the same way.' : `Write ${X}.`],
        idea: `Each number is *${fmt(k)} ${more}*.`, last: `${hide}.`, ask: bef ? `What number comes just before ${F}?` : `What is ${fmt(k)} ${more} than ${F}?`,
        no: `Writes ${W1} next to ${F}: ${one ? (back ? 'counts the wrong way.' : 'skips a number.') : 'counts in ones.'}`, fix: `Count ${way} in ${Ks}: ${three.map(fmt).join(', ')}.`,
        tier: `Say it together first: ${three.map(fmt).join(', ')}. Then students write the missing ${s.open.size > 1 ? 'numbers' : 'number'}.`, why: ex,
        hands: one ? ['Put number cards in a row on the table.', `Point and count: ${three.map(fmt).join(', ')}.`, 'Find the card that is missing.'] : [`Use a number line in ${Ks}.`, `Put a finger on ${F}.`, bef ? `Move back 1 step to ${X}.` : `Move 1 step to ${X}.`],
        draw: [`Draw a number line in ${Ks}.`, `Mark ${F}.`, `Draw a jump of ${fmt(k)} to ${X}.`],
        show: [[`Each jump is ${fmt(k)}. We count ${way} in ${Ks}.`, ln(Math.max(1, stop - 1))], [ex, ln(Math.max(stop, 1))], [`So the numbers are ${all}.${rest.length ? ' ' + rest.join(' ') : ''}`, N.map(s => s.v.map(fmt).join(', '))]] } };
  }


  /* ================================================================ number lines: equal marks, labels, empty boxes, arrows */
  function lineOf(svg) {
    const P = parse(svg); if (!P || P.some(e => !/^(rect|text|line|polygon|path)$/.test(e.t)) || P.some(e => e.o !== P[0].o)) return null;
    const ax = P.filter(e => e.t === 'line' && e.h < .1).sort((a, b) => b.w - a.w)[0]; if (!ax || ax.w < 100) return null;
    const V = P.filter(e => e.t === 'line' && e.w < .1), tk = V.filter(e => e.y < ax.y - 1 && e.y + e.h > ax.y + 1), X = uniq(tk.map(e => +e.x.toFixed(1))).sort((a, b) => a - b).filter((x, i, a) => !i || x - a[i - 1] > 1.5), n = X.length - 1; if (n < 2) return null;
    const dx = (X[n] - X[0]) / n; if (X.some((x, i) => Math.abs(x - X[0] - i * dx) > 1)) return null;
    const ix = x => { const i = (x - X[0]) / dx, q = Math.round(i * 2) / 2; return Math.abs(i - q) * dx < 1.6 && q >= 0 && q <= n ? q : null; };
    const T = P.filter(e => e.t === 'text'), hops = T.filter(t => /^[+−-]\d+$/.test(t.txt)), lab = T.filter(t => !hops.includes(t)).map(t => ({ e: t, i: ix(t.x), v: /^\d[\d,]*$/.test(t.txt) ? num(t.txt) : null })); if (lab.length < 2 || lab.some(l => l.v === null || l.i === null || l.i % 1)) return null;
    lab.sort((a, b) => a.i - b.i); const L = lab[0], Z = lab[lab.length - 1], step = (Z.v - L.v) / (Z.i - L.i), lo = L.v - L.i * step; if (!Number.isInteger(step) || step < 1 || lo < 0 || lab.some(l => l.v !== lo + l.i * step)) return null;
    const heads = P.filter(e => e.t === 'polygon' && Math.abs(e.cy - ax.y) > 6), ends = P.filter(e => e.t === 'polygon' && !heads.includes(e)); if (ends.some(e => e.cx > X[0] && e.cx < X[n])) return null;
    const paths = P.filter(e => e.t === 'path'); if (paths.length && !hops.length) return null;
    const shade = P.filter(e => e.t === 'rect' && Math.abs(e.x - X[0]) < 1.6 && Math.abs(e.w - dx) < 2), R = P.filter(e => e.t === 'rect' && !shade.includes(e)); if (R.some(e => !/^(white|#fff|#ffffff|none)$/i.test(e.A.fill || 'none') || e.w < 20)) return null;
    const rest = V.filter(e => !tk.includes(e)), box = R.map(e => ({ e, i: ix(e.cx) })); if (box.some(b => b.i === null)) return null;
    const arrows = heads.map(h => { const i = ix(h.cx), sh = rest.filter(e => Math.abs(e.x - h.cx) < 1.5), b = box.find(b => b.i === i && b.e.y < h.y); if (b) b.arrow = true; return { i, els: [h, ...sh, ...(b ? [b.e] : [])], box: b }; }); if (arrows.some(a => a.i === null || !a.els[1])) return null;
    if (rest.some(e => !arrows.some(a => a.els.includes(e)) && !box.some(b => Math.abs(b.e.cx - e.x) < 1.6))) return null;
    return { svg, P, ax, X, dx, n, ix, lab, lo, step, box: box.filter(b => !b.arrow), arrows: arrows.sort((a, b) => a.i - b.i), hops: hops.map(t => num(t.txt.slice(1))), jumps: paths.length };
  }
  // the same line with a new first number, a new step and its arrows on other marks
  function lineHTML(Q, lo, step, idx, mv) {
    const E = []; let ok = true; const slide = (e, d) => raw(Q.svg, e).replace(/ x="(-?[\d.]+)"/, (m, v) => ` x="${r1(+v + d)}"`);
    if (mv) { Q.lab.forEach((l, q) => { const h = textOf(Q.svg, l.e, lo + mv.lab[q] * step, Q.dx * 1.6); if (!h) ok = false; else E.push({ i: l.e.i, j: l.e.j, s: h.replace(/ x="(-?[\d.]+)"/, (m, v) => ` x="${r1(+v + (mv.lab[q] - l.i) * Q.dx)}"`) }); }); Q.box.forEach((b, q) => E.push({ i: b.e.i, j: b.e.j, s: slide(b.e, (mv.box[q] - b.i) * Q.dx) })); return ok ? edit(Q.svg, E) : null; }
    Q.lab.forEach((l, q) => { const gap = Math.min(...Q.lab.filter(o => o !== l).map(o => Math.abs(o.e.x - l.e.x)), ...Q.box.filter(b => b.e.y < +l.e.y && b.e.y + b.e.h > +l.e.y - 12).map(b => 2 * (Math.abs(b.e.cx - l.e.x) - b.e.w / 2)), 2 * Math.min(l.e.x - (Q.P.vb[0] || 0), (Q.P.vb[0] || 0) + Q.P.vb[2] - l.e.x) + 6) - 4, h = textOf(Q.svg, l.e, lo + l.i * step, gap); if (!h) ok = false; else E.push({ i: l.e.i, j: l.e.j, s: h }); });
    Q.arrows.forEach((a, k) => { const d = (idx[k] - a.i) * Q.dx; if (d) a.els.forEach(e => E.push({ i: e.i, j: e.j, s: raw(Q.svg, e).replace(/ (x|x1|x2)="(-?[\d.]+)"/g, (m, n, v) => ` ${n}="${r1(+v + d)}"`).replace(/ points="([^"]*)"/, (m, v) => ` points="${v.trim().split(/\s+/).map(q => { const [x, y] = q.split(','); return r1(+x + d) + ',' + y; }).join(' ')}"`) })); });
    return ok ? edit(Q.svg, E) : null;
  }
  const lineEnds = (M, a) => { const v = M.v[a || 0], L = M.lab.filter(x => x <= v), H = M.lab.filter(x => x >= v); return [L[L.length - 1], H[0]]; };
  const ARR = '(?:Write|Find) the (?:missing )?numbers? (?:that )?(?:the arrows? (?:is on|are on|points? to|is pointing to|are pointing to)|at the arrows?|at each arrow)';
  const NLR = [
    [/The number line goes from # to #\. Which number is the arrow at\?/, M => [M.lo, M.hi]], [new RegExp(ARR)], [/# is between # and #/, M => M.v.length === 1 && M.i[0] % 1 ? [M.v[0], M.lo + Math.floor(M.i[0]) * M.k, M.lo + Math.ceil(M.i[0]) * M.k] : null], [/#\. (?=Write|Complete|Find)/, (M, o) => o[0] < 4 ? [o[0]] : null], [/What number is at the arrow\?/], [/The arrow is at #/, M => M.v.length === 1 ? [M.v[0]] : null], [/(?:What|Which) numbers? (?:is|are) the arrows? (?:on|at|pointing to)\?/], [/What are the missing numbers\?/], [/Label the marks/], [/Find the value of each interval/],
    [/Find the midpoints/], [/Each interval is halfway/, () => null], [/The arrow is halfway between # and #/, M => M.i[0] % 1 ? [M.v[0] - M.k / 2, M.v[0] + M.k / 2] : null], [/It is halfway between # and #/, M => M.i[0] % 1 ? [M.v[0] - M.k / 2, M.v[0] + M.k / 2] : null], [/Half of # is #/, M => [M.k, M.k / 2]],
    [/It is between # and #/, M => M.v.length === 1 ? lineEnds(M) : null], [/(?:Each interval|Each mark) is(?: worth)? #/, M => [M.k]], [/It goes up in #s?/, M => [M.k]], [/What does it go up in\?/],
    [/(?:It|The arrow|The number) (?:is on|is pointing to|points to|shows|is) #/, M => M.v.length === 1 ? [M.v[0]] : null], [/The arrows (?:show|are on|point to) #(?:, #)*(?:,? and #)?/, M => M.v],
    [/# ÷ # = #(?: each)?/, (M, o) => [M.hi - M.lo, M.n, M.k]], [/# × # = #/, (M, o) => M.lo === 0 && o[0] !== M.k ? [M.n, M.k, M.hi] : null], [/# to # in #s/, M => [M.lo, M.hi, M.k]], [/Start #\. End #/, M => [M.lo, M.hi]], [/The difference is #/, M => [M.hi - M.lo]], [/(?:There are )?# intervals/, M => [M.n]],
    [/(?:Count the|How many) intervals(?: \(\w+\))? from # to #\??/, M => [M.lo, M.hi]], [/A line from # to # has # equal parts/, M => [M.lo, M.hi, M.n]], [/The line starts at #/, M => [M.lo]],
    [/The last number is #/, M => [M.hi]], [/The first number is #/, M => [M.lo]], [/The number after # is #/, (M, o) => { const j = M.own ? M.own.indexOf(o[0]) : M.all.indexOf(o[0]); return j < 0 || j >= M.n ? null : [M.all[j], M.all[j + 1]]; }],
    [/Count (?:on |back |forward |backward )?(?:in #s )?from # to #/, (M, o) => o.length === 2 ? [M.lo, M.hi] : null], [/from # to #/, M => [M.lo, M.hi]], [/Count (?:back )?from #/, (M, o) => null], [/Count (?:on|back)? ?in #s/, M => [M.k]], [/in #s/, M => [M.k]], [/Count (?:on and back|on|forward|backward|back)/], [/on the number line/],
    [new RegExp(TASK)], [/Fill the gaps on the number line/], [/Then complete # × #/, M => [M.n, M.k]], [/Complete/], [/# and #/, M => M.v.length === 2 ? M.v : null], [/#(?:, #)*/, (M, o) => M.want === 'count' ? (o.length === 1 ? [M.n] : null) : M.v.length === o.length ? M.v : null], [/\d\.(?= )/], [/[.:,;?]/]
  ];
  const DRAWR = [
    [/# is between # and #/, M => M.v.length === 1 && M.i[0] % 1 ? [M.v[0], M.lo + Math.floor(M.i[0]) * M.k, M.lo + Math.ceil(M.i[0]) * M.k] : null],
    [/Draw (?:an arrow|arrows) (?:to show(?: where)?|to estimate(?: where)?|to|at) /], [/Estimate where /], [/#(?:, #)*(?: and #)?(?: and to #)?/, (M, o) => o.length === M.v.length ? M.v : null], [/(?:belongs?|go|goes)\b/], [/Draw (?:an arrow|arrows)/],
    [/Each (?:interval|mark) is(?: worth)? #/, M => [M.k]], [/[.:,;?]/]
  ];
  // the steps a line may have, by grade: [easy (1, 10, 100), then 2s and 5s, then 25s]
  const STEPS = { 0: [[1], [], []], 1: [[1, 10], [2, 5], []], 2: [[1, 10, 100], [2, 5, 20, 50], [25]], 3: [[1, 10, 100], [2, 5, 20, 50, 200], [25, 250]], 4: [[100, 1000, 10000, 100000], [200, 500, 2000, 5000, 20000, 50000, 200000], [250, 2500, 25000, 250000]], 5: [[1000, 10000, 100000, 1000000], [20000, 50000, 200000, 500000, 2000000], [250000, 1250000, 2500000]] };
  const CAP = [20, 120, 1000, 1000, 1000000, 10000000];
  const loScore = (lo, k) => lo === 0 ? 0 : lo % (10 * k) === 0 || lo % Math.pow(10, String(lo).length - 1) === 0 ? 1 : 2;
  // the empty boxes can go to other marks: each mark has a number or a box, and boxes fit side by side
  const swapOK = Q => Q.box.length > 0 && !Q.arrows.length && Q.lab.length > 2 && Q.lab.length + Q.box.length === Q.n + 1 && Q.box.every(b => b.e.w <= Q.dx + 1 && b.i % 1 === 0 && b.e.y > Q.ax.y);
  function readNL(at) {
    const doc = docOf(at), g = gradeOf(at); if (!doc || Number.isNaN(g) || doc.svgs.length !== 1) return null; const Q = lineOf(doc.svgs[0].svg); if (!Q) return null;
    const draw = at.type === 'nl_draw'; if (draw && (Q.arrows.length || Q.box.length)) return null;
    const M = { lo: Q.lo, k: Q.step, n: Q.n, hi: Q.lo + Q.n * Q.step, lab: Q.lab.map(l => l.v), i: Q.arrows.map(a => a.i), all: Q.X.map((x, i) => Q.lo + i * Q.step), want: at.type === 'nl_interval' && !/interval is|÷/.test(doc.all) ? 'count' : '' };
    if (draw) { const m = /(?:show(?: where)?|estimate(?: where)?|Estimate where|arrow to|at) (#(?:, #)*(?: and #)?(?: and to #)?)/.exec(doc.all); if (!m) return null; const c = m[1].match(/#/g).length, V = doc.views[0].V; M.v = V.N.slice(0, c).map(x => x.v); M.i = M.v.map(v => (v - M.lo) / M.k); if (M.v.some(v => v == null || v < M.lo || v > M.hi)) return null; }
    else M.v = M.i.map(i => M.lo + i * M.k);
    if (M.v.some(v => !Number.isInteger(v)) || Q.hops.some(h => h !== M.k)) return null;
    if (doc.tags.some(t => t !== M.k)) return null; if (!fitAll(doc, draw ? DRAWR : NLR, M)) return null;
    if (!draw && !Q.box.length && !Q.arrows.length && !boxes(doc).length) return null;
    // a counting line keeps its step (count in 3s); a line to read may have another one
    const seq = at.type === 'sequence', keep = seq || Q.hops.length || g === 0, hiN = M.hi, b = keep ? band(M.k, M.lo, hiN, g) : 0; if (keep && !b) return null;
    const times = /# × #/.test(doc.all); if (times && !swapOK(Q) || Q.jumps && !Q.hops.length) return null;
    const sc = () => { const s = STEPS[g] || STEPS[4], i = s.findIndex(l => l.includes(M.k)); return i < 0 ? -1 : i + loScore(M.lo, M.k); }, z = keep ? b : sc() + 1; if (!z) return null;
    const cap = Math.max(CAP[g] || 1e7, M.hi);
    return { fam: 'nl', doc, M, Q, g, keep, draw, cap, times, need0: !!Q.hops.length && M.lo === 0, key: [M.lo, M.k, M.i].join('|'), lv: z, harder: z, lo: times ? z : 1, hi: times ? z : keep ? TOP(M.k, g) : 5 };
  }
  function makeNL(D, lv) {
    const { Q, M: m, g } = D, O = [];
    if (D.keep) for (const lo of starts(m.k, m.n + 1, false, lv, g, m.lo)) { if (m.k === 1 && m.lo % 10 === 0 && m.n >= 9 && lo % 10 && Math.random() < .95) continue; if (m.lo + m.n * m.k > 0 && lo + m.n * m.k <= Math.max(D.cap, g === 0 ? 100 : 0)) O.push([lo, m.k]); }
    else (STEPS[g] || STEPS[4]).forEach((l, i) => l.forEach(k => { if (g < 4 && k * m.n > 1000 || k * m.n > D.cap || k * m.n < (g === 2 || g === 3 ? (m.hi >= 500 ? 100 : 20) : 5)) return; for (let lo = 0, u = Math.max(k, Math.pow(10, String(k * m.n).length - 1)); lo + k * m.n <= D.cap && lo <= 90 * u; lo += k % 25 ? u : k * 4) if (i + loScore(lo, k) + 1 === lv && (lo === 0 || lo + k * m.n <= (g === 1 ? 120 : D.cap))) O.push([lo, k]);
      if (i + 3 === lv && m.n >= 9 && k * m.n <= D.cap / 4) for (let q = 0; q < 6; q++) { const lo = k * rnd(1, Math.min(60, Math.floor(D.cap / k) - m.n)); if (loScore(lo, k) === 2) O.push([lo, k]); } }));
    // the lesson's own limit (newnums.js topOf): the line stays inside it, and the empty boxes can move
    if (D.nnTop && lv <= D.lv) O.splice(0, 1e4, ...O.filter(o => o[0] + o[1] * m.n <= D.nnTop));
    let mv = null; if (D.times || D.keep && lv === D.lv && swapOK(Q) && O.every(o => o[0] === m.lo)) { O.splice(0, 1e3, [m.lo, m.k]); const al = Q.lab.map(l => l.i).concat(Q.box.map(b => b.i)).sort((a, b) => a - b), first = Q.lab.slice(0, 2).map(l => l.i), box = shuffle(al.filter(i => !first.includes(i))).slice(0, Q.box.length).sort((a, b) => a - b); mv = { box, lab: al.filter(i => !box.includes(i)) }; if (mv.lab.length !== Q.lab.length) return null; }
    // harder is not a much shorter line
    if (lv > D.lv) O.splice(0, 1e4, ...O.filter(o => o[0] + o[1] * m.n >= m.hi / 2));
    if (!O.length) return null;
    // a count of the intervals has other numbers; the same number of marks
    const by = {}; O.forEach(o => (by[o[1]] = by[o[1]] || []).push(o)); const own = by[m.k] && Math.random() < .4 ? by[m.k] : pick(Object.values(by)), [lo, k] = pick(own);
    // the arrows: on other marks, with room between them, not on a mark with a label
    let idx = m.i; if (m.i.length) { const half = m.i.map(i => i % 1 !== 0 && (i * 2) % 1 === 0), free = m.i.map(i => (i * 2) % 1 !== 0), wmin = Math.max(D.draw ? .25 : 1, ...Q.arrows.map(a => a.box ? (a.box.e.w + 5) / Q.dx : 1)), wide0 = Q.arrows.length ? Math.max(...Q.arrows.map(a => a.box ? a.box.e.w / 2 : 8)) : 0, lab = Q.lab.map(l => l.i), onLab = m.i.some(i => lab.includes(i));
      if (free.some(Boolean) && k < 5) return null;
      idx = null; for (let t = 0; t < 40 && !idx; t++) { const c = m.i.map((x, q) => half[q] ? rnd(0, m.n - 1) + .5 : free[q] ? rnd(0, m.n - 1) + pick([1, 2, 3, 4, 6, 7, 8, 9]) / 10 : rnd(1, m.n - 1)); if (!D.draw) c.sort((a, b) => a - b);
        if (c.some((x, q) => c.some((y, w) => w !== q && Math.abs(x - y) < wmin)) || !onLab && c.some(x => lab.includes(x)) || c.some(x => Q.X[0] + x * Q.dx - wide0 < (Q.P.vb[0] || 0) || Q.X[0] + x * Q.dx + wide0 > (Q.P.vb[0] || 0) + Q.P.vb[2]) || c.some(x => !Number.isInteger(+(lo + x * k).toFixed(6)))) continue; idx = c; } if (!idx) return null; }
    if (lo === m.lo && k === m.k && idx.join() === m.i.join() && (!mv || mv.box.join() === Q.box.map(b => b.i).join())) return null;
    const M = { lo, k, n: m.n, hi: lo + m.n * k, lab: Q.lab.map((l, q) => lo + (mv ? mv.lab[q] : l.i) * k), i: idx, v: idx.map(i => Math.round(lo + i * k)), all: Q.X.map((x, i) => lo + i * k), own: m.all, want: m.want };
    const blocks = build(D.doc, M, () => lineHTML(Q, lo, k, D.draw ? [] : idx, mv)); if (!blocks) return null;
    const bx = Q.box.map((b, q) => ({ e: b.e, v: Math.round(lo + (mv ? mv.box[q] : b.i) * k), d: mv ? (mv.box[q] - b.i) * Q.dx : 0 })).concat(D.draw ? [] : Q.arrows.map((a, q) => a.box && { e: a.box.e, v: M.v[q], d: (idx[q] - a.i) * Q.dx }).filter(Boolean)), mk = [];
    bx.sort((a, b) => a.e.i - b.e.i).forEach(b => { const fs = Math.min(b.e.h * .66, 26); mk.push(['t', +r1(b.e.cx + (b.d || 0)), +r1(b.e.cy + 1), fmt(b.v), 'r', +r1(Math.min(fs, fs * (b.e.w - 6) / wide(fmt(b.v), fs)))]); });
    if (D.draw) idx.forEach((i, q) => { const x = Q.X[0] + i * Q.dx, y = Q.ax.y - 14; mk.push(['arrow', +r1(x), y - 34, +r1(x), y, 'r'], ['t', +r1(x), y - 50, fmt(M.v[q]), 'r', 24]); });
    const inWords = [].concat(...D.doc.views.map(x => { let o = []; let k0 = 0; x.acc.forEach(a => { const v = a.f ? a.f(M, a.own, a.x, a.at) : []; v.forEach((y, i) => { if (x.V.N[k0 + i].box) o.push(y); }); k0 += v.length; }); return o; }));
    const place = i => { const w = Math.floor(i); return i % 1 === 0 ? (i === 0 ? 'the first mark' : `mark ${i} after ${fmt(lo)}`) : i % 1 === .5 ? `halfway between ${fmt(lo + w * k)} and ${fmt(lo + w * k + k)}` : `between ${fmt(lo + w * k)} and ${fmt(lo + w * k + k)}, closer to ${fmt(i % 1 < .5 ? lo + w * k : lo + w * k + k)}`; };
    const vals = bx.map(b => b.v).sort((a, b) => a - b), answers = D.draw ? M.v.map((v, q) => `${fmt(v)}: ${place(idx[q])}`).concat(inWords.map(fmt)) : uniq(vals.concat(inWords)).map(fmt);
    if (!answers.length) return null;
    return Object.assign({ filled: !D.draw, key: [lo, k, idx, mv ? mv.box : ''].join('|'), harder: lv, blocks, answers, marks: { v: [], pic: mk.length ? { m: mk, n: 0, u: 1 } : undefined } }, nlTalk(D, M, vals));
  }
  function nlTalk(D, M, vals) {
    const { lo, k, n, hi, v } = M, K = fmt(k), L = fmt(lo), H = fmt(hi), S = fmt(hi - lo), one = v.length ? v[0] : vals.length ? vals[0] : null, A = one === null ? null : fmt(one), cnt = M.want === 'count', i = one === null ? 0 : Math.floor((one - lo) / k + 1e-9), off = one === null ? 0 : one - lo - i * k, at = lo + i * k, half = off && off * 2 === k;
    const upTo = Math.min(n, Math.max(1, i)), full = { k: 'line', lo, hi, step: k, jumps: [] }, ln = c => Object.assign({}, full, { jumps: Array.from({ length: c }, (_, q) => [lo + q * k, lo + q * k + k, '+ ' + K]) });
    const worth = `${S} ÷ ${n} = ${K}. Each interval is ${K}.`, allV = uniq(v.concat(vals)).sort((a, b) => a - b), many = allV.length > 1, end = cnt ? `So there are ${n} intervals from ${L} to ${H}. Each interval is ${K}.` : one === null ? `So each interval from ${L} to ${H} is ${K}.` : D.draw ? `So we draw ${many ? 'arrows' : 'an arrow'} at ${list(allV)}.` : `So the ${many ? 'numbers are' : 'number is'} ${list(allV)}.`;
    const labs = M.lab.length <= 14 ? `The line has ${list(M.lab)}. ` : `The line goes from ${L} to ${H}. `;
    const where = one === null ? '' : !off ? (i === 0 ? `${A} is the first mark.` : `Count ${i} ${i === 1 ? 'jump' : 'jumps'} of ${K} from ${L}: ${A}.`) : half ? `${A} is halfway between ${fmt(at)} and ${fmt(at + k)}.` : `${A} is between ${fmt(at)} and ${fmt(at + k)}. It is closer to ${fmt(off * 2 < k ? at : at + k)}.`;
    const wrong = cnt ? fmt(n + 1) : one === null ? S : fmt(k === 1 ? one + 1 : lo + i === one ? one + 1 : lo + i || 1);
    return { goal: cnt ? 'how many intervals' : one === null ? 'the value of each interval' : D.draw ? `where to draw ${list(allV)}` : `the ${many ? 'numbers' : 'number'} on the line`, eqs: [`${S} ÷ ${n} = ${K}`], plain: `Number line from ${L} to ${H}: ${cnt ? n + ' intervals' : one === null ? 'each interval is ' + K : allV.map(fmt).join(', ')}`,
      tools: { best: [{ k: 'numberline', from: lo, to: hi, step: k, labels: 'ends', marks: allV.map(x => ({ at: x, show: '?' })) }], hands: [], see: [{ k: 'numberline', from: lo, to: hi, step: k, labels: 'all', marks: [] }] },
      talk: { intro: cnt ? 'In this problem we count intervals on a number line.' : one === null ? 'In this problem we find the value of each interval.' : D.draw ? 'In this problem we show numbers on a number line.' : 'In this problem we read numbers on a number line.',
        point: `The line goes from ${L} to ${H}. It has ${n} equal intervals. ${cnt ? 'Count the spaces, not the marks.' : worth}`, steps: [`Read the ends: ${L} and ${H}.`, `Count the intervals: ${n}.`, ...(cnt ? [`Write ${n}.`] : [worth, ...(one === null ? [`Write ${K}.`] : [where])])],
        idea: cnt ? 'Count the *spaces*, not the marks.' : `Each interval is *${K}*.`, last: cnt ? `There are [${n}] intervals.` : one === null ? `Each interval is [${K}].` : D.draw ? (off ? `${A} is after ${fmt(at)}.` : `Jump [${i}] times from ${L}.`) : `The number is [${A}].`,
        ask: cnt ? `How many spaces are there from ${L} to ${H}?` : one === null || k > 1 ? 'What is each interval worth?' : D.draw ? `Which numbers is ${A} between?` : `How many marks after ${L} is it?`,
        no: cnt ? `Writes ${wrong}: counts the marks, not the spaces.` : one === null ? `Writes ${S}: this is the whole line, not 1 interval.` : D.draw ? (half ? `Writes ${A} on a mark, not between 2 marks.` : off ? `Writes ${A} on the wrong side of halfway.` : `Writes ${A} one mark too early: counts ${L} as 1.`) : `Writes ${wrong}: ${k === 1 ? 'counts the first mark as 1.' : 'counts each interval as 1.'}`,
        fix: cnt ? 'Put a finger in each space. Count the spaces.' : k === 1 ? `Start at ${L}. Count the jumps, not the marks.` : `Each interval is ${K}. Count in ${K}s from ${L}.`,
        tier: `Count together from ${L}: ${M.all.slice(0, 4).map(fmt).join(', ')}. ${cnt ? 'Touch each space.' : 'Then students go on.'}`, why: cnt ? `${n} equal jumps go from ${L} to ${H}.` : one === null ? `${n} jumps of ${K} make ${S}.` : where,
        hands: ['Make a number line with a strip of paper.', `Write ${L} at the start and ${H} at the end.`, `Move a counter in jumps of ${K}.`], draw: [`Draw a line from ${L} to ${H}.`, `Draw ${n} equal intervals.`, `Write the numbers in ${K}s.`],
        show: [[`${labs}It has ${n} equal intervals.`, full], [worth, ln(n)], ...(one !== null && !cnt ? [[where, ln(upTo)]] : []), [end, [cnt ? `${n} intervals` : `${S} ÷ ${n} = ${K}`, ...(one === null || cnt ? [] : [allV.map(fmt).join(', ')])]]] } };
  }

  /* ================================================================ pictures of one number: ten rods and cubes, straws, ten frames, counters
     or digits in a place value chart. { n, kind, draw(new number), hl (a lit column) } */
  const PV = [['O', 'Ones'], ['T', 'Tens'], ['H', 'Hundreds'], ['Th', 'Thousands'], ['TTh'], ['HTh'], ['M', 'Millions']], digits = (n, w) => String(n).padStart(w || 1, '0').split('').map(Number);
  const move = (svg, els, dx, dy) => els.map(e => raw(svg, e).replace(/ (x|x1|x2|cx)="(-?[\d.]+)"/g, (m, k, v) => ` ${k}="${r1(+v + dx)}"`).replace(/ (y|y1|y2|cy)="(-?[\d.]+)"/g, (m, k, v) => ` ${k}="${r1(+v + dy)}"`)).join('');
  const reopen = (svg, x, y, w, h) => svg.slice(0, svg.indexOf('>') + 1).replace(/viewBox="[^"]*"/, `viewBox="${r1(x)} ${r1(y)} ${r1(w)} ${r1(h)}"`).replace(/ width="[^"]*"/, ` width="${r1(w)}"`).replace(/ height="[^"]*"/, ` height="${r1(h)}"`).replace(/ style="[^"]*"/, '');
  // the parts that touch each other are one piece: a rod with its lines, a bundle with its band, one cube
  function pieces(els) {
    const G = []; for (const e of els) { const hit = G.filter(g => g.x < e.x + e.w + .25 && e.x < g.x + g.w + .25 && g.y < e.y + e.h + .25 && e.y < g.y + g.h + .25 && g.els.some(o => o.x < e.x + e.w + .25 && e.x < o.x + o.w + .25 && o.y < e.y + e.h + .25 && e.y < o.y + o.h + .25)); const g = { x: e.x, y: e.y, w: e.w, h: e.h, els: [e] };
      for (const o of hit) { const x2 = Math.max(g.x + g.w, o.x + o.w), y2 = Math.max(g.y + g.h, o.y + o.h); g.x = Math.min(g.x, o.x); g.y = Math.min(g.y, o.y); g.w = x2 - g.x; g.h = y2 - g.y; g.els = o.els.concat(g.els); G.splice(G.indexOf(o), 1); } G.push(g); }
    const long = g => Math.max(g.w, g.h) / Math.min(g.w, g.h), bundles = G.some(g => g.els.length === 11 && g.els.every(e => e.t === 'rect'));
    for (const g of G) { const R = g.els.filter(e => e.t === 'rect'), L = g.els.length - R.length; if (g.els.some(e => !/rect|line/.test(e.t))) return null;
      g.v = R.length === 1 && L >= 18 && long(g) < 1.05 ? 100 : R.length === 1 && long(g) > 7 && (L === 9 || L === 0 && !bundles) ? 10 : R.length === 1 && !L ? 1 : R.length === 10 && !L && long(g) > 7 && uniq(R.map(e => e.A.fill)).length === 1 ? 10 : R.length === 11 && !L && uniq(R.map(e => e.A.fill)).length === 2 && bundles ? 10 : 0; if (!g.v) return null; g.els.sort((a, b) => a.i - b.i); }
    return G.sort((a, b) => a.els[0].i - b.els[0].i);
  }
  const gapOf = (l, k, s) => { const v = uniq(l.map(g => +g[k].toFixed(1))).sort((a, b) => a - b), d = v.slice(1).map((x, i) => x - v[i]).filter(x => x > s * .9); return d.length ? Math.min(...d) : 0; };
  function blocksPic(svg, P) {
    if (P.some(e => !/^(rect|line)$/.test(e.t))) return null; const G = pieces(P); if (!G) return null; const by = v => G.filter(g => g.v === v), H = by(100), T = by(10), O = by(1), n = G.reduce((a, g) => a + g.v, 0); if (!T.length && !H.length || O.length > 9 || T.length > 12) return null;
    if ([H, T, O].some(l => l.some(g => Math.abs(g.w - l[0].w) > .5 || Math.abs(g.h - l[0].h) > .5))) return null;
    const flat = T.length && T[0].w > T[0].h, straw = O.length && O[0].h > 5 * O[0].w; if (flat && H.length) return null;
    // tidy pictures only: hundreds, then tens, then ones (mixed up pieces stay as they are)
    const mx = l => Math.max(...l.map(g => g.x + g.w)), mn = l => Math.min(...l.map(g => g.x)); if (!flat && (H.length && T.length && mx(H) > mn(T) || T.length && O.length && uniq(T.map(g => Math.round(g.y))).length < 2 && mx(T) > mn(O) || H.length && O.length && mx(H) > mn(O))) return null;
    const px = P.vb[0] || 0, py = P.vb[1] || 0, x0 = Math.min(...G.map(g => g.x)), y0 = Math.min(...G.map(g => g.y)), pad = Math.min(8, x0 - px);
    const draw = m => {
      if (m < 1) return null; const hund = H.length > 0, h = hund ? Math.floor(m / 100) : 0, t = hund ? Math.floor(m / 10) % 10 : Math.floor(m / 10), o = m % 10; if (!hund && (m >= 130 || m > 99 && T[0] && T[0].els.length < 11) || t && !T.length || o && !O.length || hund && !h) return null;
      let out = '', x = x0, xm = 0, ym = 0; const put = (g, X, Y) => { out += move(svg, g.els, X - g.x, Y - g.y); xm = Math.max(xm, X + g.w); ym = Math.max(ym, Y + g.h); };
      if (flat) { const dy = gapOf(T, 'y', T[0].h) || T[0].h * 1.35; for (let i = 0; i < t; i++) put(T[0], x0, y0 + i * dy); const dx = O.length ? gapOf(O, 'x', O[0].w) || O[0].w * 1.25 : 0; for (let i = 0; i < o; i++) put(O[0], x0 + i * dx, y0 + t * dy); }
      else {
        let bot = 0;
        if (h) { const dx = gapOf(H, 'x', H[0].w) || H[0].w * 1.1, dy = gapOf(H, 'y', H[0].h) || H[0].h * 1.1, rows = uniq(H.map(g => Math.round(g.y))), per = rows.length > 1 ? H.filter(g => Math.round(g.y) === rows[0]).length : 5; for (let i = 0; i < h; i++) put(H[0], x0 + (i % per) * dx, y0 + Math.floor(i / per) * dy); x = x0 + Math.min(h, per) * dx + (T.length ? Math.max(3, mn(T) - mx(H) - (dx - H[0].w)) : 6); bot = y0 + H[0].h; }
        if (t) { const dx = gapOf(T, 'x', T[0].w) || T[0].w * 1.45, big = T[0].els.length === 11, per = big ? 5 : 10, dy = (gapOf(T, 'y', T[0].h) || T[0].h * 1.12); for (let i = 0; i < t; i++) put(T[0], x + (i % per) * dx, y0 + Math.floor(i / per) * dy); x += Math.min(t, per) * dx + (O.length ? Math.max(2, Math.min(O[0].w * 2, mn(O) - mx(T) - (dx - T[0].w))) : 6); bot = y0 + (Math.ceil(t / per) - 1) * dy + T[0].h; }
        if (o) { if (straw) { const dx = gapOf(O, 'x', O[0].w) || O[0].w * 2.4; for (let i = 0; i < o; i++) put(O[0], x + i * dx, bot - O[0].h); }
          else { const s = Math.max(gapOf(O, 'x', O[0].w), gapOf(O, 'y', O[0].h)) || O[0].w * 1.4, cols = uniq(O.map(g => Math.round(g.x))).length === 1 && o <= 5 && bot - y0 > 5 * s - (s - O[0].w) - 1 ? 1 : 2; for (let i = 0; i < o; i++) put(O[0], x + (i % cols) * s, bot - O[0].h - Math.floor(i / cols) * s); } }
      }
      return reopen(svg, px, py, xm - px + pad, ym - py + pad) + out + '</svg>';
    };
    return { n, kind: straw || T[0] && T[0].els.length === 11 ? 'straws' : 'blocks', draw, maxT: T.length && T[0].els.length === 11 ? 12 : 9 };
  }
  function framePic(svg, P) {
    if (P.some(e => !/^(rect|circle)$/.test(e.t))) return null; const R = P.filter(e => e.t === 'rect'), K = P.filter(e => e.t === 'circle'); if (R.length % 10 || !K.length || R.some(e => Math.abs(e.w - R[0].w) > .5 || Math.abs(e.h - e.w) > .5)) return null;
    const F = []; for (let i = 0; i < R.length; i += 10) { const f = R.slice(i, i + 10); if (f[0].o !== f[9].o) return null; const s = f.slice().sort((a, b) => a.y - b.y || a.x - b.x); if (Math.abs(s[4].x - s[0].x - 4 * s[0].w) > 1 || Math.abs(s[5].y - s[0].y - s[0].h) > 1) return null; F.push({ els: f, s, x: s[0].x, y: s[0].y, o: s[0].o }); }
    if (F.some(f => f.o !== F[0].o)) return null; let k = 0; for (const c of K) { const f = F[Math.floor(k / 10)], q = f && f.s[k % 10]; if (!q || Math.abs(q.cx - c.cx) > 2 || Math.abs(q.cy - c.cy) > 2) return null; k++; }
    const col = F.map((f, i) => uniq(K.slice(i * 10, i * 10 + 10).map(c => c.A.fill))); if (col.some(c => c.length > 1)) return null;
    const w = F[0].s[0].w, fw = 5 * w, per = F.length === 1 ? 2 : F.filter(f => Math.abs(f.y - F[0].y) < 1).length, dx = F.length > 1 && per > 1 ? F[1].x - F[0].x : fw + w * .5, dy = F.length > per ? F[per].y - F[0].y : 2 * w + w * .5;
    const draw = m => { const c = Math.max(1, Math.ceil(m / 10), F.length > Math.ceil(k / 10) ? F.length : 1); if (m < 1 || c > (per === 1 ? 3 : per * 2 + 1) || c > 5) return null; let out = '', xm = 0, ym = 0;
      for (let i = 0; i < c; i++) { const X = F[0].x + (i % per) * dx, Y = F[0].y + Math.floor(i / per) * dy; out += move(svg, F[0].els, X - F[0].x, Y - F[0].y); xm = Math.max(xm, X + fw); ym = Math.max(ym, Y + 2 * w);
        for (let q = i * 10; q < Math.min(m, i * 10 + 10); q++) { const s = F[0].s[q % 10], src = c > 1 && i === c - 1 && F.length > 1 && col[F.length - 1].length ? K[K.length - 1] : K[0]; out += move(svg, [src], X - F[0].x + s.cx - src.cx, Y - F[0].y + s.cy - src.cy); } }
      const px = P.vb[0] || 0, py = P.vb[1] || 0, rx = P.vb[2] + px - (F[0].x + ((Math.min(per, F.length) - 1) * dx) + fw), ry = P.vb[3] + py - Math.max(...F.map(f => f.y + 2 * w)); return reopen(svg, px, py, xm - px + Math.max(2, rx), ym - py + Math.max(2, ry)) + out + '</svg>'; };
    return { n: k, kind: 'frames', draw, max: per === 1 ? 30 : 50 };
  }
  // a chart with a name over each column: digits, counters, or rods and cubes in it; rows = the numbers in it
  function chartPic(svg, P) {
    if (P.some(e => !/^(rect|circle|text|line)$/.test(e.t)) || P.some(e => e.o !== P[0].o)) return null;
    const T = P.filter(e => e.t === 'text'), heads = T.filter(t => PV.some(p => p.includes(t.txt))), top = heads.length && Math.max(...heads.map(t => t.y)), low = heads.filter(t => Math.abs(t.y - top) < 2).sort((a, b) => a.x - b.x), N = low.length; if (N < 2 || !low.every((t, i) => (N - 1 - i < 3 || !/^(T|H|O)$/.test(t.txt)) ? PV[N - 1 - i] && PV[N - 1 - i].includes(t.txt) : PV[(N - 1 - i) % 3].includes(t.txt))) return null;
    const R = P.filter(e => e.t === 'rect'), wide0 = low.map(t => Math.max(0, ...R.filter(e => Math.abs(e.cx - t.x) < 2 && e.y > t.y - 4).map(e => e.w))), cell = low.map((t, i) => R.filter(e => Math.abs(e.cx - t.x) < 2 && e.y > t.y - 4 && e.w > wide0[i] * .9)); if (cell.some(c => !c.length || c.length !== cell[0].length)) return null; cell.forEach(c => c.sort((a, b) => a.y - b.y));
    const inC = e => { const c = cell.findIndex(l => e.cx > l[0].x && e.cx < l[0].x + l[0].w); if (c < 0) return null; const r = cell[c].findIndex(q => e.cy > q.y && e.cy < q.y + q.h + 1); return r < 0 ? null : [c, r]; };
    const frame = new Set([...heads, ...[].concat(...cell), ...R.filter(e => heads.some(t => t.x > e.x && t.x < e.x + e.w && t.y > e.y && t.y < e.y + e.h + 2))]), rest = P.filter(e => !frame.has(e)), names = rest.filter(e => e.t === 'text' && /^[AB]$/.test(e.txt)), body = rest.filter(e => !names.includes(e));
    const lit = cell.map((c, i) => c.some(q => !/^(white|#fff|#ffffff|#fefefe|none)$/i.test(q.A.fill || 'none')) ? i : -1).filter(i => i >= 0), rows = cell[0].length;
    if (!body.length) return null;
    if (body.every(e => e.t === 'text')) {                                          // digits
      const D = Array.from({ length: rows }, () => Array(N).fill(null)); for (const t of body) { const q = inC(t); if (!q || !/^\d$/.test(t.txt) || D[q[1]][q[0]]) return null; D[q[1]][q[0]] = t; }
      const ns = D.map(r => { const i = r.findIndex(Boolean); return i < 0 ? null : r.slice(i).some(t => !t) ? NaN : +r.slice(i).map(t => t.txt).join(''); }); if (ns.some(Number.isNaN)) return null;
      const draw = m => { const l = [].concat(m), E = []; let q = 0; for (let r = 0; r < rows; r++) { if (ns[r] === null) continue; const s = String(l[q++]), own = D[r].filter(Boolean); if (s.length !== own.length) return null; own.forEach((t, i) => E.push({ i: t.i, j: t.j, s: textOf(svg, t, s[i]) })); } return edit(svg, E); };
      const full = ns.filter(x => x !== null); return { n: full[0], ns: full, kind: 'digits', draw, lit: lit.map(i => N - 1 - i), same: true, cols: N };
    }
    if (names.length || lit.length) return null;
    const K = body.filter(e => e.t === 'circle');
    if (K.length) {
      const lab = body.filter(e => e.t === 'text'), C0 = Array.from({ length: N }, () => []); if (body.some(e => !/circle|text/.test(e.t)) || rows > 1 && K.some(c => (inC(c) || [0, 1])[1] > 0)) return null;
      for (const c of K) { const q = inC(c); if (!q) return null; const t = lab.find(t => Math.abs(t.x - c.cx) < 1.5 && Math.abs(t.y - c.cy) < c.h / 2); C0[q[0]].push({ c, t, els: t ? [c, t] : [c] }); if (t && t.txt.replace(/,/g, '') !== String(Math.pow(10, N - 1 - q[0]))) return null; }
      if (lab.length && lab.length !== K.length || C0.some(l => l.length > 9)) return null; const most = C0.reduce((a, l, i) => l.length > C0[a].length ? i : a, 0), Z = C0[most], X = cell[most][0], per = Z.filter(q => Math.abs(q.c.cy - Z[0].c.cy) < 1).length; if (Z.length < 2) return null;
      const mid = c => cell[c][0].cx, y0 = Z[0].c.cy - X.y, row2 = Math.abs(Z[1].c.cy - Z[0].c.cy) < 1, gx = row2 ? Z[1].c.cx - Z[0].c.cx : 0, rowY = row2 ? (Z.length > per ? Z[per].c.cy - Z[0].c.cy : gx) : Z[1].c.cy - Z[0].c.cy;
      const lay = []; if (row2) { const cap = Math.max(per, Math.floor((X.w - (Z[0].c.x - X.x)) / gx)), perR = Z.length > per ? per : cap, left = Z[0].c.cx - X.x; lay.push((i, c) => [cell[c][0].x + left + (i % perR) * gx, i / perR], (i, c, k) => [mid(c) + (i % perR - (Math.min(perR, k - Math.floor(i / perR) * perR) - 1) / 2) * gx, i / perR]); }
      else { const q = Z.findIndex(z => Math.abs(z.c.cx - Z[0].c.cx) > 1), cg = q > 0 ? Z[q].c.cx - Z[0].c.cx : rowY, n5 = q > 0 ? q : 5; lay.push((i, c, k) => [mid(c) + (Math.floor(i / n5) - (Math.ceil(k / n5) - 1) / 2) * cg, i % n5]); }
      const place = f => (i, c, k) => { const p = f(i, c, k); return [p[0], cell[c][0].y + y0 + Math.floor(p[1] + 1e-9) * rowY]; }, pos = lay.map(place).find(f => C0.every((l, c) => l.every((q, i) => { const p = f(i, c, l.length); return Math.abs(p[0] - q.c.cx) < 1.5 && Math.abs(p[1] - q.c.cy) < 1.5; }))); if (!pos) return null;
      const colr = ['#e04a3a', '#f2b705', '#3f9b3a'], draw = m => { const d = digits(m, N); if (d.length > N) return null; let out = ''; for (let c = 0; c < N; c++) for (let i = 0; i < d[c]; i++) { const [x, y] = pos(i, c, d[c]), own = C0[c][0], s = own || Z[0]; if (y + s.c.h / 2 > cell[c][0].y + cell[c][0].h - 1) return null; let h = move(svg, s.els, x - s.c.cx, y - s.c.cy); if (!own && s.t) { const v = N - 1 - c; if (v > 2) return null; h = h.replace(/fill="[^"]*"/, `fill="${colr[v]}"`).replace(/>[\d,]+<\/text>/, '>' + Math.pow(10, v) + '</text>').replace(/(<text[^>]*fill=")[^"]*"/, `$1${v === 1 ? '#222' : 'white'}"`); } out += h; }
        const E = body.map(e => ({ i: e.i, j: e.j, s: '' })), last = Math.max(...body.map(e => e.j)); E.push({ i: last, j: last, s: out }); return edit(svg, E.sort((a, b) => a.i - b.i)); };
      return { n: +C0.map(l => l.length).join(''), kind: 'counters', draw, cols: N, empty: rows > 1 ? cell.map(c => c[1]) : null };
    }
    if (N !== 2) return null; const G = pieces(body); if (!G) return null; const a = G.filter(g => g.v === 10), o = G.filter(g => g.v === 1); if (a.length + o.length !== G.length || a.some(g => (inC({ cx: g.x + g.w / 2, cy: g.y + g.h / 2 }) || [])[0] !== 0) || o.some(g => (inC({ cx: g.x + g.w / 2, cy: g.y + g.h / 2 }) || [])[0] !== 1)) return null;
    const draw = m => { const t = Math.floor(m / 10), u = m % 10; if (t > 9 || t && !a.length || u && !o.length) return null; let out = ''; const c0 = cell[0][0], c1 = cell[1][0];
      if (t) { const dx = gapOf(a, 'x', a[0].w) || a[0].w * 1.5, w = (t - 1) * dx + a[0].w; if (w > c0.w - 8) return null; for (let i = 0; i < t; i++) out += move(svg, a[0].els, c0.cx - w / 2 + i * dx - a[0].x, 0); }
      if (u) { const dx = gapOf(o, 'x', o[0].w) || o[0].w * 1.36, per = 3, w = (Math.min(u, per) - 1) * dx + o[0].w, top = Math.min(...o.map(g => g.y)); for (let i = 0; i < u; i++) { const y = top + Math.floor(i / per) * dx; if (y + o[0].h > c1.y + c1.h - 2) return null; out += move(svg, o[0].els, c1.cx - w / 2 + (i % per) * dx - o[0].x, y - o[0].y); } }
      const E = body.map(e => ({ i: e.i, j: e.j, s: '' })), last = Math.max(...body.map(e => e.j)); E.push({ i: last, j: last, s: out }); return edit(svg, E); };
    return { n: a.length * 10 + o.length, kind: 'chart', draw, cols: 2, empty: rows > 1 ? cell.map(c => c[1]) : null };
  }
  // the same drawing with no drawing inside it: moved parts get their real place (null = parts of another size)
  function flat(svg) {
    if (!/<svg\b/.test(svg.slice(4)) && !/transform=/.test(svg)) return svg; let out = '', i = 0, bad = false; const st = [], re = /<(\/?)([\w-]+)([^>]*)>/g, up = () => st[st.length - 1] || [0, 0]; let m, d = 0;
    while ((m = re.exec(svg))) {
      const [all, z, t, a] = m; out += svg.slice(i, m.index); i = re.lastIndex;
      if (t === 'svg') { if (z) { if (--d) st.pop(); else out += all; continue; } if (!d++) { out += all; continue; } const g = k => (new RegExp('\\b' + k + '="([^"]*)"').exec(a) || [])[1], vb = (g('viewBox') || '').split(/[ ,]+/).map(Number), w = parseFloat(g('width')); if (vb.length !== 4 || Math.abs(w / vb[2] - 1) > .01) bad = true; const u = up(); st.push([u[0] + (parseFloat(g('x')) || 0) - vb[0], u[1] + (parseFloat(g('y')) || 0) - vb[1]]); continue; }
      if (t === 'g') { if (z) { st.pop(); continue; } const q = /transform="([^"]*)"/.exec(a), x = q && /^translate\(\s*(-?[\d.]+)(?:[ ,]+(-?[\d.]+))?\s*\)$/.exec(q[1]), u = up(); if (q && !x || a.replace(/transform="[^"]*"/, '').trim()) bad = true; st.push(x ? [u[0] + +x[1], u[1] + +(x[2] || 0)] : u); continue; }
      const [dx, dy] = up(); if (/transform=/.test(a) || (dx || dy) && /^(path|polygon|image|use)$/.test(t)) bad = true;
      out += z || !dx && !dy ? all : all.replace(/ (x|x1|x2|cx)="(-?[\d.]+)"/g, (h, k, v) => ` ${k}="${r1(+v + dx)}"`).replace(/ (y|y1|y2|cy)="(-?[\d.]+)"/g, (h, k, v) => ` ${k}="${r1(+v + dy)}"`);
    }
    return bad ? null : out + svg.slice(i);
  }
  // cubes in one tower, with the number under it
  function towerPic(svg, P) {
    const R = P.filter(e => e.t === 'rect').sort((a, b) => b.y - a.y), T = P.filter(e => e.t === 'text'), z = R[0]; if (!z || R.length + T.length !== P.length || T.length > 1 || R.length > 10 || Math.abs(z.w - z.h) > .5 || R.some((e, i) => Math.abs(e.x - z.x) > .5 || e.w !== z.w || Math.abs(z.y - i * z.h - e.y) > .5 || e.A.fill !== z.A.fill)) return null;
    if (T.length && (T[0].txt !== String(R.length) || Math.abs(T[0].x - z.cx) > 3 || T[0].y < z.y + z.h)) return null; const [px, py, W, H] = P.vb;
    return { n: R.length, kind: 'tower', draw: m => m < 1 || m > 10 ? null : reopen(svg, px, py, W, H) + Array.from({ length: m }, (_, i) => move(svg, [z], 0, -i * z.h)).join('') + (T.length ? textOf(svg, T[0], m) : '') + '</svg>' };
  }
  // two boxes: the number, and an empty one for the answer
  function twoPic(svg, P) { const R = P.filter(e => e.t === 'rect'), T = P.filter(e => e.t === 'text'); if (P.length !== 3 || R.length !== 2 || T.length !== 1 || !/^[\d,]+$/.test(T[0].txt) || Math.abs(T[0].x - R[0].cx) > 2 || Math.abs(R[1].x - R[0].x - R[0].w) > 2) return null; return { n: num(T[0].txt), kind: 'two', out: R[1], fs: +T[0].A['font-size'], draw: m => { const h = textOf(svg, T[0], m, R[0].w - 8); return h && edit(svg, [{ i: T[0].i, j: T[0].j, s: h }]); } }; }
  function picOf(svg) { const f = flat(svg), P = f && parse(f); if (!P || !P.length) return null; return blocksPic(f, P) || framePic(f, P) || chartPic(f, P); }
  // k pictures in one drawing, side by side: { ns, draw([...]) }
  function sidePic(svg, k) {
    const f = flat(svg), P = f && parse(f); if (!P || P.length < 2) return null; const B = P.filter(e => e.t !== 'text').sort((a, b) => a.x - b.x), G = []; let x = null; for (const e of B) { if (x !== null && e.x - x > .5) G.push([e.x - x, x]); x = x === null ? e.x + e.w : Math.max(x, e.x + e.w); }
    if (G.length < k - 1) return null; const cut = G.sort((a, b) => b[0] - a[0]).slice(0, k - 1).map(g => g[1] + g[0] / 2).sort((a, b) => a - b), at = e => cut.filter(c => e.cx > c).length, S = Array.from({ length: k }, () => []); P.forEach(e => S[at(e)].push(e));
    const vb = P.vb, head = f.slice(0, f.indexOf('>') + 1), Q = S.map(l => { const h = head + l.slice().sort((a, b) => a.i - b.i).map(e => raw(f, e)).join('') + '</svg>', p = parse(h); return p && p.length ? { h, p, pic: towerPic(h, p) || picOf(h) } : null; }); if (Q.some(q => !q || !q.pic || q.pic.empty || q.pic.lit && q.pic.lit.length)) return null;
    if (uniq(Q.map(q => q.pic.kind)).length > 1) return null; const kind = Q[0].pic.kind, ext = l => { const o = l.filter(e => e.t !== 'text'); return [Math.min(...o.map(e => e.x)), Math.min(...o.map(e => e.y)), Math.max(...o.map(e => e.x + e.w)), Math.max(...o.map(e => e.y + e.h))]; }, E0 = Q.map(q => ext(q.p));
    return { ns: Q.map(q => q.pic.n), kind, same: kind === 'digits', draw: l => { let out = '', dx = 0; const E = []; for (let i = 0; i < k; i++) { const h = Q[i].pic.draw(l[i]), p = h && parse(h); if (!p) return null; const e = ext(p), sh = dx + E0[i][0] - e[0]; out += p.map(q => move(h, [q], sh, 0)).join(''); E.push([e[0] + sh, e[1], e[2] + sh, e[3]]); dx += e[2] - e[0] - (E0[i][2] - E0[i][0]); }
      const lo = (a, j) => Math.min(...a.map(e => e[j])), hi = (a, j) => Math.max(...a.map(e => e[j])), y = vb[1] + lo(E, 1) - lo(E0, 1), b = vb[1] + vb[3] + (kind === 'tower' ? 0 : hi(E, 3) - hi(E0, 3)); return reopen(f, vb[0], y, vb[2] + hi(E, 2) - hi(E0, 2), b - y) + out + '</svg>'; } };
  }
  // two pictures side by side with a name under each: { ns, draw([a, b]) }
  function pairPic(svg) {
    const one = picOf(svg); if (one && one.ns && one.ns.length === 2) return one; const two = sidePic(svg, 2); if (two) return two; const S = []; const re = /<(\/?)svg\b[^>]*>/g; let m, d = 0, a = 0; while ((m = re.exec(svg))) { if (!m[1]) { d++; if (d === 2) a = m.index; if (d === 3) S.inner = true; } else { if (d === 2) S.push([a, re.lastIndex]); d--; } }
    let L = S; if (S.inner) { L = []; const st = []; re.lastIndex = 0; while ((m = re.exec(svg))) { if (!m[1]) { if (st.length) st[st.length - 1].leaf = false; st.push({ a: m.index, leaf: true }); } else { const q = st.pop(); if (q.leaf) L.push([q.a, re.lastIndex]); } } }
    const It = L.map(([a, b]) => { const h = svg.slice(a, b), P = parse(h); return !P || !P.length ? null : P.every(e => e.t === 'text') ? { a, b, h, P, name: P.map(e => e.txt).join('') } : { a, b, h, pic: picOf(h) }; }); if (It.some(x => !x || !x.name && !x.pic)) return null; const Q = It.filter(x => x.pic), W = It.filter(x => x.name); if (Q.length !== 2 || W.some(w => !/^[AB]$/.test(w.name) && !/^\d+$/.test(w.name))) return null;
    const nm = W.filter(w => /^\d+$/.test(w.name)); if (nm.length && (nm.length !== 2 || nm.some((w, i) => +w.name !== Q[i].pic.n))) return null;
    // outside the pieces only the wrapping
    let left = svg; L.slice().sort((x, y) => y[0] - x[0]).forEach(([a, b]) => { left = left.slice(0, a) + left.slice(b); }); if (/<(?!\/?svg)/.test(left)) return null;
    const size = h => (/viewBox="([^"]*)"/.exec(h) || ['', ''])[1].split(/[ ,]+/).map(Number);
    return { ns: Q.map(x => x.pic.n), kind: 'pair', draw: l => { const E = [], ks = []; for (let i = 0; i < 2; i++) { const h = Q[i].pic.draw(l[i]); if (!h) return null; const v = size(h), o = size(Q[i].h), q = /^<svg[^>]*>/.exec(Q[i].h)[0], w = parseFloat((/ width="([^"]*)"/.exec(q) || [])[1]) || o[2], ht = parseFloat((/ height="([^"]*)"/.exec(q) || [])[1]) || o[3]; ks.push(Math.min(w / v[2], ht / v[3]));
          E.push({ i: Q[i].a, j: Q[i].b, s: q.replace(/viewBox="[^"]*"/, `viewBox="${v.join(' ')}"`) + h.slice(h.indexOf('>') + 1) }); if (nm[i]) E.push({ i: nm[i].a, j: nm[i].b, s: nm[i].h.replace(/>\d+<\/text>/, '>' + l[i] + '</text>') }); }
        // the cubes of the two pictures stay (nearly) the same size
        return Math.max(...ks) / Math.min(...ks) > 1.35 && Q[0].pic.kind === Q[1].pic.kind ? null : edit(svg, E); } };
  }

  /* ================================================================ tens and ones: what number is shown */
  const UN = '(?:ten thousands?|hundred thousands?|thousands?|hundreds?|tens?|ones?)', UP = u => { u = u.replace(/s$/, ''); return { one: 1, ten: 10, hundred: 100, thousand: 1000, 'ten thousand': 1e4, 'hundred thousand': 1e5 }[u]; };
  const partsOf = (M, o, m) => { const u = m[0].match(new RegExp('(?<=# (?:full )?)' + UN, 'g')).map(UP); if (sum(uniq(u)) !== sum(u)) return null; const v = u.map(x => Math.floor(M.n / x) % 10); return u.reduce((a, x, i) => a + x * v[i], 0) === M.n ? v : M.n >= 100 && u[0] === 10 && u[1] === 1 && Math.floor(M.n / 10) < 13 ? [Math.floor(M.n / 10), M.n % 10] : null; };
  const EXP = (M, o) => { const w = String(M.n).length, p = digits(M.n).map((d, i) => d * Math.pow(10, w - 1 - i)); return o.length === p.length + 1 ? p.concat(M.n) : null; };
  const TENR = [
    [new RegExp('# (?:full )?' + UN + '(?:(?:, and|,| and)? # ' + UN + ')*'), partsOf], [/# groups? of # and # more/, M => [Math.floor(M.n / 10), 10, M.n % 10]], [/# \+ #(?: \+ #)* = #/, EXP],
    [/Thousands(?: group)?: #\. ?Ones(?: group)?: #/, M => M.n >= 1000 ? [Math.floor(M.n / 1000), M.n % 1000] : null],
    [/(?:The number|It) is #/, M => [M.n]], [/# has /, M => [M.n]], [/(?:How many tens|How many ones|How many)\?/], [/Count the (?:tens and (?:the )?ones|straws|base 10|cubes|blocks|counters|candies|beads)/], [/Count (?=#)/], [/Count in #s/, M => M.n % 100 === 0 ? [100] : null], [/There (?:is|are) /], [/Write how many/], [/# and # make #/, M => M.n % 10 ? [M.n - M.n % 10, M.n % 10, M.n] : null], [/Counters? on the # ten frames/, () => null],
    [/Write the (?:number|numeral)(?: shown)?/], [/What (?:number|is the number)(?: is(?: shown)?)?(?: on the ten frames)?\??/], [/(?:shown|Complete the sentences?|Complete|Find the number|Write the digits(?: in the chart)?)\b/], [/A bead string has /], [/is(?= #)/], [/=(?= #)/],
    [/(?:Circle|Which number (?:has|is|shows)|What number is) (?=#)/], [/Circle (?:it|the number)?/], [/(?:\[ (?:[a-d]\) )?# ?)+/, (M, o) => M.ch], [/#/, M => [M.n]], [/[.:,;?]/]
  ];
  const tensLv = (n, g) => { if (n < 100) return g === 0 ? (n < 15 ? 1 : n < 20 ? 2 : n < 40 ? 3 : n < 70 ? 4 : 5) : n < 20 ? 1 : n < 40 ? 2 : n < 70 ? 3 : 4; const d = digits(n); return /0[1-9]/.test(String(n)) ? 4 : d.some(x => x > 5) ? 3 : d.every(x => x < 4) ? 1 : 2; };
  const wrongs = n => { const s = String(n), sw = +s.split('').reverse().join(''); return s.length === 2 ? [sw, +(s[0] + '0' + s[1]), +s[0] * 10, n + 1, n - 1, +s[0] + +s[1]] : [+(s[0] + s.slice(1).split('').reverse().join('')), +(s[1] + s[0] + s.slice(2)), sw, +(s.slice(0, -1) + '0' + s.slice(-1)), n + 10, n + 100]; };
  const choose = (n, own) => { const at = own.indexOf(n[0]), o = uniq(n[1].filter(x => x !== n[0] && x >= 0)).slice(0, own.length - 1); if (o.length < own.length - 1) return null; o.splice(at, 0, n[0]); return o; };
  function readTens(at) {
    const doc = docOf(at), g = gradeOf(at); if (!doc || Number.isNaN(g) || doc.svgs.length > 1 || doc.tags.length) return null; const Q = doc.svgs.length ? picOf(doc.svgs[0].svg) : null; if (doc.svgs.length && !Q) return null;
    const N = [].concat(...doc.views.map(x => x.V.N)), sch = [].concat(...doc.views.map(x => [...x.V.s.matchAll(/\[ (?:[a-d]\) )?#/g)].map(() => 1))).length;
    let n = Q ? Q.n : null; if (n == null) { const b = N.filter(x => x.box && x.v != null); if (b.length) n = Math.max(...b.map(x => x.v)); else { const w = doc.all, u = (w.match(new RegExp('(?<=# )' + UN, 'g')) || []).map(UP); n = u.reduce((a, x, i) => a + x * (N[i] ? N[i].v : 0), 0); } } if (!(n > 9)) return null;
    const M = { n, ch: sch ? N.slice(-sch).map(x => x.v) : null }; if (sch && (M.ch.filter(x => x === n).length !== 1 || uniq(M.ch).length !== sch || !new RegExp('\\[ (?:[a-d]\\) )?#(?: \\[ (?:[a-d]\\) )?#){' + (sch - 1) + '}$').test(doc.all))) return null;
    if (!fitAll(doc, TENR, M)) return null; if (!Q && !new RegExp('# ' + UN).test(doc.all)) return null;
    const noOnes = n % 10 === 0 && (!/ones|\+/.test(doc.all) || !!Q && !Q.draw(n + 1)), w = String(n).length; 
    const lv = noOnes ? (n < 100 ? (n / 10 < 4 ? 1 : n / 10 < 7 ? 2 : 3) : n / 100 < 4 ? 1 : n / 100 < 7 ? 2 : 3) : tensLv(n, g);
    return { fam: 'tens', doc, M, Q, g, noOnes, w, sch, ask: /How many tens/i.test(doc.all), box: boxes(doc).length, key: String(n), lv, harder: lv, lo: 1, hi: noOnes ? 3 : w === 2 ? (g === 0 ? (Q && Q.max && Q.max < 40 ? 3 : 4) : 4) : 4 };
  }
  function makeTens(D, lv) {
    const { M: m, Q, g, w } = D; let n;
    if (D.noOnes) n = (lv === 1 ? rnd(m.n % 100 ? 2 : 1, 3) : lv === 2 ? rnd(4, 6) : rnd(7, 9)) * (m.n % 100 === 0 ? 100 : 10);
    else if (w === 2) { const b = g === 0 ? [0, [11, 14], [15, 19], [21, 39], [41, 69], [71, 99]][lv] : [0, [11, 19], [21, 39], [41, 69], [71, 99]][lv]; n = rnd(b[0], b[1]); if (n % 10 === 0 && Math.random() < .8) return null; }
    else { const d = Array.from({ length: w }, (_, i) => lv === 1 ? rnd(1, 3) : lv === 2 ? rnd(1, 5) : rnd(1, 9)); if (w === 3 && m.n < 130) { d[0] = 1; d[1] = rnd(0, 1); } if (lv === 4) { d[rnd(1, w - 2)] = 0; if (d[w - 1] === 0) d[w - 1] = 3; } n = +d.join(''); if (tensLv(n, g) !== lv) return null; }
    if (n === m.n || Q && Q.max && n > Q.max) return null;
    const ch = D.sch ? choose([n, wrongs(n)], m.ch.map(x => x === m.n ? n : -x - 1)) : null; if (D.sch && !ch) return null;
    const M = { n, ch }, blocks = build(D.doc, M, x => Q.draw(n)); if (!blocks) return null;
    const mk = []; if (Q && Q.empty) digits(n, Q.cols).forEach((d, i) => { const c = Q.empty[i]; mk.push(['t', +r1(c.cx), +r1(c.cy + 1), String(d), 'r', Math.min(34, +r1(c.h * .6))]); });
    const bx = []; D.doc.views.forEach(x => { let k = 0; x.acc.forEach(a => { const v = a.f ? a.f(M, a.own, a.x, a.at) : []; v.forEach((y, i) => { if (x.V.N[k + i].box) bx.push(y); }); k += v.length; }); });
    const t = tensTalk(n, D), answers = bx.length ? bx.map(fmt) : D.ask ? [t.say] : [fmt(n)];
    if (D.sch) { answers.splice(0, 9, fmt(n)); }
    return Object.assign({ key: String(n), harder: lv, blocks, answers, marks: { v: [], pick: D.sch ? [ch.indexOf(n)] : undefined, pic: mk.length ? { m: mk, n: 0, u: 1 } : undefined } }, t);
  }
  const NAMES = ['one', 'ten', 'hundred', 'thousand', 'ten thousand', 'hundred thousand', 'million'], unit = (d, i) => `${d} ${NAMES[i]}${d === 1 ? '' : 's'}`;
  function tensTalk(n, D) {
    const d = digits(n), w = d.length, big = n >= 100 && n < 130 && D && D.w === 3 && D.Q && D.Q.kind === 'straws', P = big ? [unit(Math.floor(n / 10), 1), unit(n % 10, 0)] : d.map((x, i) => unit(x, w - 1 - i)), N = fmt(n), say = P.join(' '), all = P.length > 1 ? P.slice(0, -1).join(', ') + ' and ' + P[P.length - 1] : P[0];
    const ex = big ? `${Math.floor(n / 10) * 10} + ${n % 10} = ${n}` : d.map((x, i) => fmt(x * Math.pow(10, w - 1 - i))).join(' + ') + ' = ' + N, sw = w === 2 && d[0] !== d[1] && d[1] ? +(String(d[1]) + d[0]) : null, zero = d.indexOf(0), wr = sw ? [sw, 'the tens and the ones change places.'] : zero > 0 && zero < w - 1 ? [+d.filter(x => x).join(''), 'the 0 is missing.'] : [sum(d), 'adds the digits.'];
    const top = NAMES[w - 1], tl = Math.floor(n / 10), runs = w === 2 ? Array.from({ length: d[0] }, (_, i) => (i + 1) * 10) : null;
    const s2 = w === 2 ? `Count the tens: ${runs.join(', ')}.` : big ? `Count the tens: 10, 20 ... ${tl * 10}.` : `Start with the ${top}s: ${d[0]}.`, s3 = w === 2 || big ? (n % 10 ? `Count on the ones: ${Array.from({ length: n % 10 }, (_, i) => tl * 10 + i + 1).join(', ')}.` : 'There are 0 ones.') : `Then the next places: ${P.slice(1).join(', ')}.`;
    return { say, goal: 'the number', eqs: [ex], plain: `${all} = ${N}`,
      tools: { best: [{ k: 'pvchart', digits: n }].concat(w === 2 ? [{ k: 'bundles', tens: d[0], ones: d[1] }] : []), hands: w === 2 ? [{ k: 'bundles', tens: d[0], ones: d[1] }] : [], see: [{ k: 'pvchart', digits: n }] },
      talk: { intro: w === 2 ? 'In this problem we count tens and ones.' : 'In this problem we find a number from its places.', point: `${all.replace(/^./, c => c.toUpperCase())} make ${N}. ${ex}.`, steps: [s2, s3, `Write ${N}.`],
        idea: w === 2 ? `*${P[0]}* and *${P[1]}*.` : `*Count* each place. / Start with the ${top}s.`, last: `The number is [${N}].`, ask: w === 2 || big ? 'How many tens? How many ones?' : `How many ${top}s are there?`, no: `Writes ${fmt(wr[0])}: ${wr[1]}`, fix: `Say each place: ${all}.`,
        tier: w === 2 ? `Count the tens together: ${runs.join(', ')}. Then students count on the ones.` : `Say the places together: ${all}. Then students write the digits.`, why: `${ex}.`,
        hands: w === 2 ? [`Take ${unit(d[0], 1).replace('ten', 'ten rod')}.`, `Take ${unit(d[1], 0).replace('one', 'cube')}.`, `Count: ${N}.`] : ['Make a place value chart on the table.', `Put counters in each place: ${all}.`, `Read the number: ${N}.`], draw: ['Draw a place value chart.', `Draw a dot for each piece: ${all}.`, `Write ${N}.`],
        show: [[s2, [P[0]]], [s3, P], [`So ${all} make ${N}. ${ex}.`, [ex]]] } };
  }

  /* ================================================================ more and less: 10 more than 132 */
  const PLUS = (M, k, w) => M.n + (/more/i.test(w) ? k : -k), MW = '(more|less)';
  const MOREW = [
    [/# (more|less) than # (?:is|=) #/, (M, o, m) => [o[0], M.n, PLUS(M, o[0], m[1])]], [/# (more|less) than #/, (M, o, m) => M.ks.some(k => k[0] === o[0]) ? [o[0], M.n] : null], [/# is # (more|less) than #/, (M, o, m) => [PLUS(M, o[1], m[1]), o[1], M.n]],
    [/# more and # less than #/, (M, o) => [o[0], o[1], M.n]], [/# (more|less) and # (more|less)(?! than)/, (M, o) => o], [/# (more|less)(?: is|:) #/, (M, o, m) => [o[0], PLUS(M, o[0], m[1])]], [/# more: # \+ # = #/, (M, o) => [o[0], M.n, o[0], M.n + o[0]]],
    [new RegExp('Add # (ten|hundred|one|thousand)s?: # \\w+ become # \\w+'), (M, o, m) => { const d = Math.floor(M.n / UP(m[1])) % 10; return d < 9 ? [1, d, d + 1] : null; }], [/(Ones|Tens|Hundreds|Thousands): # \+ # = #/, (M, o, m) => { const d = Math.floor(M.n / UP(m[1].toLowerCase())) % 10; return d < 9 ? [d, 1, d + 1] : null; }],
    [/Complete(?: for)? #/, M => [M.n]], [/(?:What is|Which(?: number)? is|Find|Write|Complete|Circle(?: it| 1 answer)?|What number is)/], [/(?:Use the track|on the track|Fill in the boxes|Make each number|Make the number)/], [/(?:\[ (?:[a-d]\) )?# ?)+/, M => M.ch], [/#/, M => M.ks.length === 1 ? [M.n + M.ks[0][0] * M.ks[0][1]] : null], [/[.:,;?·]/]
  ];
  const turned = (n, k, s) => { const a = String(n), b = String(n + s * k); return a.length !== b.length ? (n < 100 ? 2 : 3) : a.split('').filter((c, i) => c !== b[i]).length; };
  // counters on ten frames with the last one crossed out
  function lastPic(svg) {
    const f = flat(svg), P = f && parse(f); if (!P) return null; const L = P.filter(e => e.t === 'line'), K = P.filter(e => e.t === 'circle'), z = K[K.length - 1]; if (L.length !== 2 || !z || L.some(e => Math.abs(e.cx - z.cx) > 2 || Math.abs(e.cy - z.cy) > 2)) return null;
    const h = edit(f, L.map(e => ({ i: e.i, j: e.j, s: '' }))), Q = picOf(h); if (!Q || Q.kind !== 'frames') return null; return Object.assign({}, Q, { cross: true, draw: m => { const g = Q.draw(m), p = g && parse(g); if (!p) return null; const q = p.filter(e => e.t === 'circle').pop(); return g.replace(/<\/svg>$/, move(f, L, q.cx - z.cx, q.cy - z.cy) + '</svg>'); } });
  }
  function readMore(at) {
    const doc = docOf(at), g = gradeOf(at); if (!doc || Number.isNaN(g) || doc.svgs.length > 1) return null; let T = null, Q = null;
    if (doc.svgs.length) { { const f = doc.svgs[0].svg, P = parse(f); Q = P && twoPic(f, P); } T = Q ? null : tracksOf(doc.svgs[0].svg); if (T && T.rows.length !== 1) return null; if (!T && !Q) { Q = picOf(doc.svgs[0].svg) || lastPic(doc.svgs[0].svg); if (!Q) return null; } }
    const m = [...doc.all.matchAll(/(?<=# )(more|less)\b/g)].map(x => x[1]); if (!m.length) return null; const N = [].concat(...doc.views.map(x => x.V.N)); let ks = [], n = null;
    // which numbers stand before "more" and "less", and which one after "than"
    const cut = doc.all.split('#'), nums = N.map(x => x.v); cut.slice(1).forEach((s, i) => { const x = /^ (more|less)\b/.exec(s); if (x) ks.push([nums[i], x[1] === 'more' ? 1 : -1]); if (/(?:more|less) than $/.test(cut[i]) && n === null) n = nums[i]; if (n === null && /Complete for $/.test(cut[i])) n = nums[i]; }); ks = ks.filter((k, i) => ks.findIndex(q => q.join() === k.join()) === i);
    if (n === null || ks.some(k => ![1, 10, 100, 1000, 10000, 100000].includes(k[0])) || doc.tags.some(t => !ks.some(k => k[0] === t))) return null; const s1 = ks[0] && ks[0][0] === 1 && ks.length === 1 ? ks[0][1] : 0; if (Q && Q.cross && s1 !== -1) return null; if (Q && Q.n === n + 1 && Q.kind === 'frames' && s1 === 1) Q = Object.assign({}, Q, { n, draw: (d => m => d(m + 1))(Q.draw) }); if (Q && Q.n !== n) return null;
    const sch = (doc.all.match(/\[ (?:[a-d]\) )?#/g) || []).length, M = { n, ks, ch: sch ? nums.slice(-sch) : null }; if (sch && (ks.length > 1 || M.ch.filter(x => x === n + ks[0][0] * ks[0][1]).length !== 1)) return null;
    if (T) { const v = T.rows[0].map(c => c.v), i = v.findIndex(x => x != null); T.v = v.map((x, q) => v[i] + q - i); if (T.hops.length || T.names.length || v.some((x, q) => x != null && x !== T.v[q]) || T.v.indexOf(n) < 0) return null; if (T.ring.length && (T.ring.length > 1 || Math.abs(T.ring[0].cx - T.rows[0][T.v.indexOf(n)].e.cx) > 2)) return null; T.open = new Set(T.rows[0].map((c, q) => c.txt ? -1 : q).filter(q => q >= 0)); }
    if (!fitAll(doc, MOREW, M) || !boxes(doc).length && !sch && !(T && T.open.size) && !(at.warm != null)) return null;
    const c = Math.max(...ks.map(k => turned(n, k[0], k[1]))), w = String(n).length, km = Math.max(...ks.map(k => k[0])), lead = ks.length === 1 && km > 1 && km === Math.pow(10, w - 1), lv = lead && c === 1 && n % km === 0 ? 1 : Math.min(3, c) + 1;
    return { fam: 'more', doc, M, T, Q, g, w, sch, km, key: String(n), lv, harder: lv, lo: 1, hi: w < 3 ? 3 : 4, lead };
  }
  const moveRing = (svg, T, by) => { const f = parse(svg), c = T.rows[0], dx = (c[1].e.cx - c[0].e.cx) * by, r = f.find(e => e.t === 'circle' && e.i === T.ring[0].i) || f.filter(e => e.t === 'circle').pop(); return edit(svg, [{ i: r.i, j: r.j, s: move(svg, [r], dx, 0) }]); };
  function makeMore(D, lv) {
    const { M: m, Q, T, w, g } = D, W = lv === 1 && !D.lead ? w - 1 : w; if (W < 1 || lv === 1 && !D.lead && (Q || Math.pow(10, W) <= D.km)) return null; const need = lv === 1 ? 1 : lv - 1; let n = rnd(W === 1 ? 1 : Math.pow(10, W - 1), Math.pow(10, W) - 1); if (T && !T.open.size && Math.random() < .5) n = pick(T.v); if (D.lead && lv === 1) n = rnd(1, 9) * D.km; if (lv > 2 && Math.random() < .7) { const [k, s] = pick(m.ks), q = Math.pow(10, lv - 2) * k; n = lv === 4 && Math.random() < .4 ? (s > 0 ? Math.pow(10, W) - k : Math.pow(10, W - 1)) + n % k : Math.floor(n / q) * q + (s > 0 ? q - k : 0) + n % k; if (String(n).length !== W) return null; } const cap = g === 0 ? 100 : g === 1 ? 120 : g < 4 ? (w < 4 ? 1000 : 10000) : 1e6;
    const c = Math.max(...m.ks.map(k => turned(n, k[0], k[1]))); if (n === m.n || (lv === 1 ? c > 1 : Math.min(3, c) !== need) || m.ks.some(k => n + k[0] * k[1] < 0 || n + k[0] * k[1] > cap)) return null; if (D.lead && lv === 2 && n % D.km === 0) return null; if (n % 10 === 0 && m.n % 10 && !(D.lead && lv === 1) && Math.random() < .7) return null;
    const [k, s] = m.ks[0], r = n + s * k; let ch = null; if (D.sch) { ch = choose([r, shuffle([n - s * k, n + s * k * 10, n + (k > 1 ? s * k / 10 : 2 * s), n]).filter(x => x > 0)], m.ch.map(x => x === m.n + s * k ? r : -x - 1)); if (!ch) return null; }
    const M = { n, ks: m.ks, ch }, stay = T && !T.open.size && T.v.includes(n) && T.v.includes(r), d = stay ? 0 : n - m.n; if (T && T.v[0] + d < 0) return null;
    const blocks = build(D.doc, M, () => stay ? (T.ring.length ? moveRing(D.doc.svgs[0].svg, T, T.v.indexOf(n) - T.v.indexOf(m.n)) : D.doc.svgs[0].svg) : T ? trackHTML(T, [T.v.map(x => x + d)], [T.open]) : Q.draw(n)); if (!blocks) return null;
    const mk = []; if (T) T.open.forEach(i => { const c = T.rows[0][i].e, tp = T.rows[0].find(c => c.txt), fs = +tp.txt.A['font-size'], v = fmt(T.v[i] + d); mk.push(['t', ...at2(c, c.cx, c.cy + 1).map(x => +r1(x)), v, 'r', +r1(Math.min(fs, fs * (c.w - 6) / wide(v, fs)))]); });
    if (Q && Q.out) { const c = Q.out, v = fmt(r); mk.push(['t', +r1(c.cx), +r1(c.cy + 1), v, 'r', +r1(Math.min(Q.fs, Q.fs * (c.w - 8) / wide(v, Q.fs)))]); }
    const res = m.ks.map(([k, s]) => [k, s, n + s * k]), nm = k => ({ 1: '1 one', 10: '1 ten', 100: '1 hundred', 1000: '1 thousand', 10000: '1 ten thousand', 100000: '1 hundred thousand' }[k]), pl = k => NAMES[String(k).length - 1], N = fmt(n), R = fmt(r), word = s > 0 ? 'more' : 'less', full = q => `${fmt(q[0])} ${q[1] > 0 ? 'more' : 'less'} than ${N} is ${fmt(q[2])}`, eq = q => `${N} ${q[1] > 0 ? '+' : '−'} ${fmt(q[0])} = ${fmt(q[2])}`;
    const dg = Math.floor(n / k) % 10, dr = Math.floor(r / k) % 10, easy = c === 1 && Math.floor(n / k) >= 1, how = easy ? `Only the ${pl(k)} digit changes: ${dg} becomes ${dr}.` : `${s > 0 ? `Add ${nm(k)}. There are 10 ${pl(k)}s, so we make a new ${pl(k * 10)}.` : `Take away ${nm(k)}. There are 0 ${pl(k)}s, so we open a ${pl(k * 10)}.`}`, how1 = !easy && !(s > 0 ? dg === 9 : dg === 0) ? `${s > 0 ? 'Add' : 'Take away'} ${nm(k)}.` : how, wr = fmt(k > 1 ? n + s * (k / 10) : Math.max(0, n - s));
    const ln = { k: 'line', lo: Math.min(n, r), hi: Math.max(n, r), step: k, jumps: [[n, r, `${s > 0 ? '+' : '−'} ${fmt(k)}`]] }; if (ln.lo >= k) ln.lo -= k; ln.hi += k;
    return { key: String(n), harder: lv, blocks, answers: uniq(res.map(q => fmt(q[2]))), marks: { v: [], pick: D.sch ? [ch.indexOf(r)] : undefined, pic: mk.length ? { m: mk, n: 0, u: 1 } : undefined }, goal: res.map(q => `${fmt(q[0])} ${q[1] > 0 ? 'more' : 'less'} than ${N}`).join(' and '), eqs: res.map(eq), plain: res.map(full).join('; '),
      tools: { best: [{ k: 'pvchart', digits: n }].concat(k === 1 && n < 120 ? [{ k: 'numbertrack', from: Math.max(0, n - 3), to: n + 3, marker: n }] : []), hands: [], see: [{ k: 'pvchart', digits: n }] },
      talk: { intro: `In this problem we find ${fmt(k)} ${word}.`, point: `${fmt(k)} ${word} means ${s > 0 ? 'add' : 'take away'} ${nm(k)}. ${how1}`, steps: [`Look at the ${pl(k)}s in ${N}: ${dg}.`, how1, `Write ${R}.`].concat(res.slice(1).map(q => `${full(q)}.`)),
        idea: `${s > 0 ? 'Add' : 'Take away'} *${nm(k)}*.`, last: `${fmt(k)} ${word} is [${R}].`, ask: easy ? 'Which digit changes?' : 'Which digits change?', no: `Writes ${wr}: ${k > 1 ? `${s > 0 ? 'adds' : 'takes away'} ${fmt(k / 10)}, not ${fmt(k)}.` : `finds 1 ${s > 0 ? 'less' : 'more'}, not 1 ${word}.`}`, fix: k === 1 ? `1 ${word} is the number just ${s > 0 ? 'after' : 'before'} ${N} when we count.` : `${fmt(k)} ${word} is ${nm(k)} ${word}. Start with the ${pl(k)}s digit.`,
        tier: `Point to the ${pl(k)}s digit in ${N}. ${s > 0 ? 'Add 1 there' : 'Take 1 away there'} together.`, why: `${eq(res[0])}.`, hands: [`Make ${N} with place value counters.`, `${s > 0 ? 'Add' : 'Take away'} 1 counter in the ${pl(k)}s place.`, 'Read the new number.'], draw: [`Write ${N} in a place value chart.`, `Change the ${pl(k)}s.`, `Write ${R}.`],
        show: [[`Start at ${N}. We find ${fmt(k)} ${word}.`, Object.assign({}, ln, { jumps: [] })], [how1, ln], ...res.slice(1).map(q => [`${full(q)}.`, res.map(eq)]), [`So ${res.map(full).join('. ')}.`, res.map(eq)]] } };
  }

  /* ================================================================ compare two numbers, and put numbers in order */
  const SG = (a, b) => a < b ? '<' : a > b ? '>' : '=', first = (a, b) => { const x = String(a), y = String(b); if (x.length !== y.length) return 0; for (let i = 0; i < x.length; i++) if (x[i] !== y[i]) return i; return x.length; };
  // how hard a pair is: 1 the first digits differ, 2 the digits change places or the number of digits does, 3 the second digit decides, 4 a later digit
  const pairLv = (a, b, g) => { const x = String(a), y = String(b); if (a === b) return 0; if (g === 0) return Math.max(a, b) <= 10 ? (Math.abs(a - b) > 2 ? 1 : 2) : Math.max(a, b) <= 20 ? 3 : 4; if (x.length !== y.length) return 2; if (x.length === 1) return Math.abs(a - b) > 2 ? 1 : 2; const f = first(a, b); return f === 0 ? (x.split('').sort().join() === y.split('').sort().join() || +x[1] > +y[1] !== a > b ? 2 : 1) : f === 1 ? 3 : 4; };
  function newPair(w, lv, g) {
    if (g === 0) { const t = lv < 3 ? [0, 10] : lv === 3 ? [11, 20] : [21, 50], a = rnd(...t), b = rnd(...t); return pairLv(a, b, 0) === lv ? [a, b] : null; }
    if (w === 1 && lv < 3) { const a = rnd(0, 10), b = rnd(0, 10); return pairLv(a, b) === lv && Math.max(a, b) < 11 && String(a).length + String(b).length < 4 ? [a, b] : null; } if (w === 1) w = 2;
    const d = Array.from({ length: w }, (_, i) => rnd(i ? 0 : 1, 9)), e = d.slice(); if (lv === 1) { e[0] = rnd(1, 9); for (let i = 1; i < w; i++) e[i] = rnd(0, 9); } else if (lv === 2) { [e[0], e[1]] = [e[1], e[0]]; } else if (lv === 3) { e[1] = rnd(0, 9); if (w > 2) { e[2] = rnd(0, 9); } } else if (w === 3) e[2] = rnd(0, 9); else { if (w < 3) return null; const i = rnd(Math.min(2, w - 2), w - 2); [e[i], e[i + 1]] = [e[i + 1], e[i]]; }
    const a = +d.join(''), b = +e.join(''); return pairLv(a, b) === lv && String(b).length === w ? [a, b] : null;
  }
  const WSIGN = "(?:Compare\\. )?(?:Then )?(?:Write|Circle) [<>=](?:(?:,| or)? [<>=])*(?: or =)?";
  const GR = 'greater|greatest|bigger|biggest|larger|largest|more', SM = 'smaller|smallest|less|least';
  const PLX = ['O', 'T', 'H', 'Th', 'TTh', 'HTh', 'M'], placeF = (M, o, m) => { const i = { Ones: 0, Tens: 1, Hundreds: 2, Thousands: 3 }[m[1]] || Math.max(0, PLX.indexOf(m[1])), d = M.P[0].map(v => Math.floor(v / Math.pow(10, i)) % 10), up = M.P[0].map(v => Math.floor(v / Math.pow(10, i + 1))); if (up[0] !== up[1]) return null; return m[2] ? (d[0] === d[1] ? d : null) : d[0] === d[1] ? null : [...d, /more/i.test(m[3]) ? Math.max(...d) : Math.min(...d)]; };
  const CMPR = [
    [new RegExp(WSIGN)], [/Count(?: the cubes)?\.?/], [/(HTh|TTh|Th|H|T|O|M|Hundreds|Tens|Thousands|Ones): # and #\. ?(?:(The same)|#(?: \w+)? (?:is|are) (more|less))/, placeF], [/(?:HTh|TTh|Th|H|T|O|M)(?:, (?:HTh|TTh|Th|H|T|O|M))*(?: and (?:HTh|TTh|Th|H|T|O|M))?(?: are|:) the same/, (M, o, m) => m[0].match(/HTh|TTh|Th|H|T|O|M(?!\w)/g).every(x => { const i = PLX.indexOf(x), d = M.P[0].map(v => Math.floor(v / Math.pow(10, i)) % 10); return d[0] === d[1]; }) ? [] : null], [/Compare(?: the numbers| # and #)?/, (M, o) => o.length ? null : []], [/(?:Circle|Which(?: number)? is|Find) (?:the )?(greater|bigger|larger|smaller|less|greatest|smallest)(?: number| one| amount)?\??/], [/Circle(?: it)?/], [/: ?which is (greater|bigger|smaller)\?/],
    [/# (is (?:less|greater) than) #/, (M, o, m) => { const p = M.P[0]; return SG(...p) === (/less/.test(m[1]) ? '<' : '>') ? p : null; }], [/# # #/, (M, o) => { const p = M.P[M.at++]; return p ? [p[0], SG(...p), p[1]] : null; }], [/# ○ #/, M => M.P[M.at++]], [/\[ (?:[a-d]\) )?# \[ (?:[a-d]\) )?#/, M => M.P[0]], [/# (?:and|or) #/, M => M.P[0]], [/[.:,;?]/]
  ];
  function readCmp(at) {
    const doc = docOf(at), g = /^p?k-/.test(at.slug || '') ? 0 : gradeOf(at); if (!doc || Number.isNaN(g) || doc.svgs.length > 1 || doc.tags.length) return null; const P = [], pick2 = /\[ (?:[a-d]\) )?# \[/.test(doc.all), Q = doc.svgs.length ? pairPic(doc.svgs[0].svg) : null; if (doc.svgs.length && !Q) return null;
    doc.views.forEach(x => { const s = x.V.s, re = /# # #|# ○ #|\[ (?:[a-d]\) )?# \[ (?:[a-d]\) )?#|# (?:and|or) #/g; let m; while ((m = re.exec(s))) { const k = (s.slice(0, m.index).match(/#/g) || []).length, N = x.V.N, t = /# # #/.test(m[0]); if (t && !N[k + 1].box) { P.push([NaN]); return; } P.push([N[k].v, N[k + (t ? 2 : 1)].v]); } });
    if (!P.length || P.some(p => p.length < 2 || p.some(v => !Number.isInteger(v))) || Q && (P.length !== 1 || P[0].join() !== Q.ns.join())) return null; const word = (new RegExp('\\b(' + GR + '|' + SM + ')\\b(?! than)', 'i').exec(doc.all) || [])[1], choice = pick2 || !boxes(doc).length && !/○/.test(doc.all); if (choice && (!word || P.length > 1 || P[0][0] === P[0][1])) return null; if (!choice && word) return null;
    const M = { P, at: 0 }; if (!fitAll(doc, CMPR, M) || M.at && M.at !== P.length) return null;
    const lvs = P.map(p => pairLv(...p, g)), lv = Math.max(1, ...lvs), W = P.map(p => Math.max(...p.map(v => String(v).length))); if (W.some(w => w > (g === 0 ? 2 : g === 1 ? 2 : g === 2 ? 3 : 7))) return null; if (Q && Q.lit && Q.lit.length > 1) return null;
    const mean = sum(lvs) / lvs.length; return { fam: 'cmp', doc, M, Q, g, W, lvs, choice, small: word && new RegExp('^(?:' + SM + ')$', 'i').test(word), key: P.join('|'), lv, harder: mean, lo: 1, hi: g === 0 ? (Q ? (Math.max(...P[0]) <= 10 ? 2 : 3) : 4) : Math.max(...W) === 1 ? 2 : Math.max(...W) === 2 ? 3 : 4, full: /\d/.test(at.warm || '') };
  }
  function makeCmp(D, lv) {
    const { Q, W } = D, P = []; for (let i = 0; i < W.length; i++) { let p = null; if (D.lvs[i] === 0 && lv <= D.lv) { const n = rnd(W[i] > 1 ? Math.pow(10, W[i] - 1) : 1, Math.pow(10, W[i]) - 1); p = [n, n]; } else for (let t = 0; t < 60 && !p; t++) p = newPair(W[i], lv, D.g); if (!p) return null; P.push(p); }
    if (P.some((p, i) => P.findIndex(q => q.join() === p.join()) !== i || p.join() === D.M.P[i].join())) return null; if (P.length > 2 && uniq(P.map(p => SG(...p))).length < 2) return null; if (Q && Q.lit && Q.lit.length && String(P[0][0]).length - 1 - first(...P[0]) !== Q.lit[0]) return null; if (Q && Q.same && Q.ns.some((n, i) => String(n).length !== String(P[0][i]).length)) return null;
    const M = { P, at: 0 }, blocks = build(D.doc, M, () => Q.draw(P[0])); if (!blocks) return null;
    const [a, b] = P[0], A = fmt(a), B = fmt(b), s = SG(a, b), big = Math.max(a, b), sm = Math.min(a, b), right = D.small ? sm : big, S = p => `${fmt(p[0])} ${SG(...p)} ${fmt(p[1])}`, w = Math.max(String(a).length, String(b).length), f = first(a, b), dl = String(a).length !== String(b).length, pl = NAMES[w - 1 - f], da = +String(a)[f], db = +String(b)[f];
    const why = s === '=' ? `Every digit is the same, so ${A} = ${B}.` : dl ? `${fmt(big)} has more digits, so ${fmt(big)} is greater.` : w === 1 ? `When we count, ${fmt(big)} comes after ${fmt(sm)}.` : `${f ? `The ${f > 2 ? `digits before the ${pl}s` : f === 1 ? NAMES[w - 1] + 's' : `${NAMES[w - 1]}s and ${NAMES[w - 2]}s`} are the same. ` : ''}${unit(Math.max(da, db), w - 1 - f)} is more than ${unit(Math.min(da, db), w - 1 - f)}.`;
    const sen = s === '<' ? `${A} is less than ${B}` : s === '>' ? `${A} is greater than ${B}` : `${A} is equal to ${B}`, ansS = P.map(S), own = D.doc.views.some(x => x.V.N.some(n => n.box && typeof n.v === 'string')), answers = D.choice ? [fmt(right)] : P.length === 1 && !own && !D.full ? [s] : ansS, look = w === 1 ? 'Find both numbers on a number track.' : dl ? 'Count the digits first.' : `Start on the left: the ${NAMES[w - 1]}s.`;
    return { key: P.join('|'), harder: D.lvs.map((l, i) => l === 0 && lv <= D.lv ? 0 : lv).reduce((x, y) => x + y, 0) / W.length, blocks, answers, marks: { v: [], pick: D.choice ? [P[0].indexOf(right)] : undefined }, goal: D.choice ? `the ${D.small ? 'smaller' : 'greater'} number: ${A} or ${B}` : P.map(p => `${fmt(p[0])} ? ${fmt(p[1])}`).join(' and '), eqs: P.map(S), plain: ansS.join('; '),
      tools: { best: [{ k: 'compare', a, b }].concat(w > 1 ? [{ k: 'pvchart', digits: a }, { k: 'pvchart', digits: b }] : []), hands: [], see: [{ k: 'compare', a, b }] },
      talk: { intro: 'In this problem we compare two numbers.', point: `${look} ${why}`, steps: [`Read ${A} and ${B}.`, look, why, D.choice ? `Circle ${fmt(right)}.` : `Write ${s}. ${sen}.`].concat(P.slice(1).map(p => `Do the same for ${fmt(p[0])} and ${fmt(p[1])}: ${S(p)}.`)),
        idea: w === 1 ? 'The number *after* is greater.' : dl ? '*More digits* means a greater number.' : 'Compare the *greatest place* first.', last: D.choice ? `The ${D.small ? 'smaller' : 'greater'} number is [${fmt(right)}].` : `${A} [${s}] ${B}.`, ask: s === '=' ? 'Are all the digits the same?' : w === 1 ? `Which comes first when we count, ${A} or ${B}?` : dl ? 'Which number has more digits?' : 'Which place is different first?',
        no: D.choice ? `Writes ${fmt(D.small ? big : sm)}: this is the ${D.small ? 'greater' : 'smaller'} number.` : s === '=' ? 'Writes > or <: the numbers are the same.' : `Writes ${s === '<' ? '>' : '<'}: ${w > 1 && !dl && a % 10 !== b % 10 && (a % 10 > b % 10) !== (a > b) ? 'looks at the ones first.' : 'the sign is the wrong way.'}`, fix: D.choice || s === '=' ? why : `The open side of the sign is next to the greater number: ${fmt(big)}.`,
        tier: w === 1 ? `Count together to ${fmt(big)}. Which number do we say last?` : `Write the numbers one under the other. Compare one place at a time.`, why, hands: w === 1 ? [`Make a tower of ${A} and a tower of ${B}.`, 'Put them side by side.', 'Find the taller one.'] : ['Make both numbers with place value cards.', 'Put one under the other.', 'Compare from the left.'], draw: w === 1 ? ['Draw a number track.', `Circle ${A} and ${B}.`] : ['Draw a place value chart.', `Write ${A} and ${B} in it.`, 'Circle the first place that is different.'],
        show: [[`Look at ${A} and ${B}. ${look}`, [A, B]], [why, [A, B]], ...P.slice(1).map(p => [`Now ${fmt(p[0])} and ${fmt(p[1])}. ${S(p)}.`, [S(p)]]), [`So ${D.choice && s === '<' && D.small ? sen : sen}.${D.choice ? ` The ${D.small ? 'smaller' : 'greater'} number is ${fmt(right)}.` : ''}`, ansS]] } };
  }

  const ASC = '(?:smallest|least|lightest|shortest|lowest) to (?:greatest|biggest|largest|most|heaviest|longest|tallest|highest)', DSC = '(?:greatest|biggest|largest|most|heaviest|longest|tallest|highest) to (?:smallest|least|lightest|shortest|lowest)', UNW = '(?: (?:g|kg|cm|m|ml|riyals|dollars))?';
  const ordF = (M, o) => { const eq = l => l.length === o.length && l.every((v, i) => o[i] === null || o[i] === v), z = M.nums0 || M.nums; return eq(z) ? M.nums : eq(M.sort0 || M.sort) ? M.sort : null; };
  const ORDR = [
    [new RegExp(`(?:Write|Order)(?: the (?:numbers|bags|prices|boxes|numbers in order))?(?: in order)?,?(?: from)? (?:${ASC}|${DSC})`)], [/Write (?:them |the numbers )?in order/], [/(?:Start with the )?(?:smallest|greatest)(?: number)?(?: first)?/], [/(?:Write|Order) (?=#)/], [/in order/], [/# < # < #(?: < #)*/, M => M.sort], [/# > # > #(?: > #)*/, M => M.sort],
    [new RegExp(`(?:\\[ #${UNW} ?)+`), ordF], [new RegExp(`#${UNW}(?:(?: ?, ?(?:and )?| · | and | )#${UNW})+`), ordF], [/[.:,;?]/]
  ];
  const WORDS = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split(' ');
  // the empty boxes for the answers, as a picture of their own
  const linePic = svg => { const P = parse(svg); if (!P) return null; const R = P.filter(e => e.t === 'rect'), T = P.filter(e => e.t === 'text'); return R.length + T.length === P.length && R.length > 2 && T.every(t => /^[,<>]$/.test(t.txt)) ? R : null; };
  function cardsOf(svg) { const P = parse(svg); if (!P || P.some(e => !/^(rect|text)$/.test(e.t))) return null; const T = P.filter(e => e.t === 'text'), R = P.filter(e => e.t === 'rect'); if (T.length !== R.length || T.some((t, i) => !(/^\d[\d,]*$/.test(t.txt) || WORDS.includes(t.txt)) || Math.abs(t.x - R[i].cx) > 2 || t.o !== R[i].o)) return null; return { ns: T.map(t => WORDS.includes(t.txt) ? WORDS.indexOf(t.txt) : num(t.txt)), draw: l => { const E = T.map((t, i) => { if (WORDS.includes(t.txt) && l[i] > 20) return null; const h = textOf(svg, t, WORDS.includes(t.txt) ? WORDS[l[i]] : l[i], R[i].w - 8); return h && { i: t.i, j: t.j, s: h }; }); return E.some(e => !e) ? null : edit(svg, E); } }; }
  const setLv = l => { const s = l.slice().sort((a, b) => a - b), p = s.slice(1).map((x, i) => pairLv(s[i], x)); return s.some((x, i) => i && x === s[i - 1]) ? 0 : Math.max(...s.map(v => String(v).length)) === 1 ? 1 : p.every(x => x <= 1) && uniq(s.map(v => String(v)[0])).length === s.length ? 1 : p.includes(4) ? 4 : p.filter(x => x === 3).length ? 3 : 2; };
  const kLv = l => Math.max(...l) <= 10 ? 1 : Math.min(...l) < 10 ? 2 : 3;
  function readOrd(at) {
    const doc = docOf(at), g = gradeOf(at); if (!doc || Number.isNaN(g) || doc.svgs.length > 2 || doc.tags.length) return null; const Q = doc.svgs.length ? cardsOf(doc.svgs[0].svg) || sidePic(doc.svgs[0].svg, (doc.all.match(/#/g) || [0, 0, 0]).length) : null, line = doc.svgs[1] ? linePic(doc.svgs[1].svg) : null; if (doc.svgs[1] && (!line || at.kind === 'cell' || line.length !== (Q ? Q.ns.length : 0))) return null; if (doc.svgs.length && !Q) return null;
    const up = new RegExp(ASC + '|(?:smallest|least)(?: number)? first|start with the smallest|# < # <', 'i').test(doc.all), dn = new RegExp(DSC + '|greatest(?: number)? first|start with the greatest|# > # >', 'i').test(doc.all); if (up === dn) return null;
    const L = []; doc.views.forEach(x => { const re = new RegExp(`(?:\\[ #${UNW} ?)+|# < # < #(?: < #)*|#${UNW}(?:(?: ?, ?(?:and )?| · | and | )#${UNW})+`, 'g'); let m; while ((m = re.exec(x.V.s))) { const k = (x.V.s.slice(0, m.index).match(/#/g) || []).length, c = m[0].match(/#/g).length; L.push(x.V.N.slice(k, k + c)); } });
    const given = L.find(l => l.every(n => !n.box)), nums = Q ? Q.ns : given && given.map(n => n.v); if (!nums || nums.length < 3 || uniq(nums).length !== nums.length || L.some(l => l.length !== nums.length)) return null; const M = { nums, sort: nums.slice().sort((a, b) => up ? a - b : b - a) }; if (Q && given && given.some((n, i) => n.v !== Q.ns[i]) || !fitAll(doc, ORDR, M)) return null; if (!boxes(doc).length && at.warm == null && !at.ans && !line) return null; if (doc.all.match(/#/g) && boxes(doc).some(n => n.v === null)) return null;
    const small = g === 0 && Math.max(...nums) <= 20, lv = small ? kLv(nums) : setLv(nums), wd = nums.map(v => String(v).length), hi = Math.max(...wd); if (!lv) return null; return { fam: 'ord', doc, M, Q, g, up, line, small, wd, key: nums.join(), lv, harder: lv, lo: 1, hi: small ? (Q && Q.kind === 'tower' ? 1 : 3) : hi === 1 ? 1 : hi === 2 ? 3 : 4 };
  }
  function makeOrd(D, lv) {
    const { M: m, wd } = D, c = wd.length, top = Math.max(...wd), nums = []; if (D.small) { nums.push(...shuffle(Array.from({ length: 21 }, (_, i) => i)).slice(0, c)); if (lv === 1) nums.splice(0, c, ...shuffle(Array.from({ length: 11 }, (_, i) => i)).slice(0, c)); if (lv === 3) nums.splice(0, c, ...shuffle(Array.from({ length: 11 }, (_, i) => i + 10)).slice(0, c)); } else if (top === 1) { nums.push(...shuffle(Array.from({ length: 10 }, (_, i) => i)).slice(0, c)); }
    else { const BB = {}, baseOf = w => BB[w] = BB[w] || Array.from({ length: w }, (_, i) => rnd(i ? 0 : 1, 9)); for (let i = 0; i < c; i++) { const w = lv > 1 ? wd[i] : top; let d = Array.from({ length: w }, (_, q) => rnd(q ? 0 : 1, 9)); const base = baseOf(w); if (w > 1 && lv > 1 && wd.filter(x => x === w).length > 1) { if (lv === 2 && Math.random() < .6) d = shuffle(base); else if (lv === 3 && Math.random() < .75) d[0] = base[0]; else if (lv === 4 && Math.random() < .75) { d[0] = base[0]; d[1] = base[1]; } } if (!d[0]) return null; nums.push(+d.join('')); } }
    if (uniq(nums).length < c || (D.small ? kLv(nums) : setLv(nums)) !== lv) return null; const sort = nums.slice().sort((a, b) => D.up ? a - b : b - a); if (nums.join() === sort.join() || nums.join() === sort.slice().reverse().join() && c > 3) return null;
    const M = { nums, sort, nums0: m.nums, sort0: m.sort }, blocks = build(D.doc, M, x => x === D.doc.svgs[0] ? D.Q.draw(nums) : x.svg); if (!blocks) return null;
    const S = sort.map(fmt), all = S.join(', '), w = Math.max(...nums.map(v => String(v).length)), pl = NAMES[w - 1], dl = uniq(nums.map(v => String(v).length)).length > 1, f = D.up ? 'smallest' : 'greatest', last = S[S.length - 1], how = dl ? 'Count the digits first. Fewer digits means a smaller number.' : w === 1 ? 'Think of the number track.' : `Compare the ${pl}s first. If they are the same, look at the next place.`, sg = D.up ? ' < ' : ' > ';
    const wr = nums.map(fmt).join(', ');
    return { key: nums.join(), harder: lv, blocks, answers: [all], marks: { v: D.line ? S : [] }, goal: `the order, ${f} first`, eqs: [S.join(sg)], plain: `${f} first: ${all}`.replace(/^./, x => x.toUpperCase()), tools: { best: [{ k: 'compare', a: sort[0], b: sort[1] }].concat(w > 1 ? sort.slice(0, 2).map(n => ({ k: 'pvchart', digits: n })) : []), hands: [], see: w > 1 ? [{ k: 'pvchart', digits: sort[0] }] : [] },
      talk: { intro: 'In this problem we put numbers in order.', point: `${how} The ${f} number is ${S[0]}.`, steps: [`Read the numbers: ${wr}.`, how, `Find the ${f}: ${S[0]}. Write it first.`, `Then find the next number each time: ${S.slice(1).join(', ')}.`], idea: w === 1 ? `Find the *${f}* first.` : dl ? '*More digits* means a greater number.' : 'Compare the *greatest place* first.', last: `The ${f} number is [${S[0]}].`,
        ask: `Which number is the ${f}? How do you know?`, no: `Writes ${last} first: starts with the ${D.up ? 'greatest' : 'smallest'} number.`, fix: `Read the problem again. The ${f} number goes first: ${S[0]}.`, tier: `Write the numbers one under the other. Find the ${f} together: ${S[0]}.`, why: `${S.join(sg)}.`, hands: ['Write each number on a card.', `Put the ${f} card first.`, 'Put the other cards in order.'], draw: ['Draw a number line.', 'Mark each number.', `Read them from the ${f}.`],
        show: [[`Look at ${wr}. ${how}`, [wr]], [`The ${f} is ${S[0]}.`, [S[0]]], ...S.slice(1, -1).map((x, i) => [`Next is ${x}.`, [S.slice(0, i + 2).join(', ')]]), [`Last is ${last}. So the order is ${all}.`, [S.join(sg)]]] } };
  }

  /* ================================================================ the kit: each family by the problem's type */
  const FAMS = [];
  const fam = (re, read, make) => FAMS.push({ re, read, make });
  fam(/^(sequence|num_next)$/, readSeq, makeSeq);
  fam(/^(numberline|nl_interval|nl_draw|sequence)$/, readNL, makeNL);
  fam(/^(tensones|tiny_tensones)$/, readTens, makeTens);
  fam(/^(moreless|sequence|num_next)$/, readMore, makeMore);
  fam(/^compare$/, readCmp, makeCmp);
  fam(/^order$/, readOrd, makeOrd);
  C.kit('numbers', {
    read(at) { for (const f of FAMS) if (f.re.test(at.type)) { const D = f.read(at); if (!D) continue; D.make = f.make; let ok = false; for (let t = 0; t < 80 && !ok; t++) ok = !!f.make(D, D.lv); if (ok) return D; } return null; },
    make(D, lv) {
      const p = D.make(D, lv); if (!p) return null;
      // Show answer: the empty boxes in order, first those in the words, then those in the picture
      if (!p.marks.v.length) p.marks.v = D.doc.sb.concat(p.filled === false || !p.marks.pic ? [] : p.marks.pic.m.filter(q => q[0] === 't').map(q => q[3])); return p;
    }
  });
});
