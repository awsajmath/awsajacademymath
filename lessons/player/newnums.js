/* New numbers in the slide (Tim, 27 Dec, audit item 41, "Yes, Grade 3 facts first"): Easier, Same and Harder on a multiply
   or divide fact write the new numbers in the slide itself, in the same words and the same look, in place of the problem
   maker's big view. Show answer, the pens, Show me and the Guide all work with the new numbers.
   Two halves:
     core  no page needed (tested in node): reads a problem's text, finds which family of fact it is, makes new numbers for a
           level, and writes the Guide note, the Guide's three lines and the Show me steps for them from rules.
     page  puts them in the slide, the answers slide, the guide data and Show me, and puts the lesson's own problem back.
   A problem is only taken when the family, filled with the lesson's own numbers, gives exactly the lesson's own problem.
   Any other problem (a story, a drawn chart, an "explain" problem) keeps the big view (regenbtns.js show()).
   regenbtns.js calls can(m) and go(m, level); guide3.js line() and changed(); probsteps.js write(). */
(function () {
  'use strict';
  /* ================================================================ core */
  const OPS = '×÷+−=';
  const fmt = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  const pick = a => a[Math.floor(Math.random() * a.length)];
  const uniq = a => [...new Set(a)];

  // the text of a piece of HTML as tokens: { t: 'n', v, box, raw } a number or a box, { t: 'o', v } × ÷ + − =, { t: 'h', raw } the rest
  function tokens(html) {
    const out = [], re = /<span[^>]*class="[^"]*\b(?:jbox|sbox)\b[^"]*"[^>]*>|<[^>]*>|&[a-z#0-9]+;|\d+(?:,\d{3})*(?:\.\d+)?|[×÷+−=]/gi;
    let i = 0, m; const lit = s => { if (s) { const l = out[out.length - 1]; if (l && l.t === 'h') l.raw += s; else out.push({ t: 'h', raw: s }); } };
    while ((m = re.exec(html))) {
      lit(html.slice(i, m.index)); i = re.lastIndex; const s = m[0];
      if (/^<span/i.test(s) && /\b(?:jbox|sbox)\b/.test(s)) {
        let d = 1, k; const r2 = /<(\/?)span\b[^>]*>/gi; r2.lastIndex = i;
        while (d && (k = r2.exec(html))) d += k[1] ? -1 : 1;
        i = k ? r2.lastIndex : html.length; re.lastIndex = i;
        const an = (/data-an="([^"]*)"/.exec(s) || [])[1];
        out.push({ t: 'n', box: true, v: an == null ? null : /^[\d,]+$/.test(an) ? +an.replace(/,/g, '') : NaN, raw: html.slice(m.index, i), open: s });
      } else if (OPS.includes(s)) out.push({ t: 'o', v: s, raw: s });
      else if (/^\d/.test(s)) out.push({ t: 'n', box: false, v: +s.replace(/,/g, ''), raw: s });
      else lit(s);
    }
    lit(html.slice(i)); return out;
  }
  // a box with the new answer: one digit box per digit, as the lesson's own (a blank .sbox stays as it is)
  function boxHTML(tpl, v) {
    if (!/\bjbox\b/.test(tpl.open)) return tpl.raw.replace(/ data-an="[^"]*"/, '').replace(/^<span/, '<span data-an="' + fmt(v) + '"');   // Show answer writes it in (magic.js)
    const kd = (/<span class="(kd[^"]*)"/.exec(tpl.raw) || [])[1] || 'kd ans';
    return tpl.open.replace(/data-an="[^"]*"/, 'data-an="' + fmt(v) + '"') + String(v).split('').map((d, i, a) => `<span class="jd"><span class="${kd}">${d}</span></span>` + (/data-c=","/.test(tpl.raw) && a.length > 3 && i < a.length - 1 && (a.length - 1 - i) % 3 === 0 ? '<span class="js" data-c=","></span>' : '')).join('') + '</span>';
  }
  // tokens back to HTML with the new numbers: vals[i] = { v, box } for the i-th number
  function write(tok, vals) {
    const tpl = tok.find(t => t.t === 'n' && t.box); let k = 0;
    return tok.map(t => { if (t.t !== 'n') return t.raw; const n = vals[k++]; return n.keep ? t.raw : n.box ? boxHTML(t.box ? t : tpl, n.v) : fmt(n.v); }).join('');
  }
  const words = tok => tok.filter(t => t.t === 'h').map(t => t.raw.replace(/<[^>]*>/g, ' ').replace(/&[a-z#0-9]+;/gi, ' ')).join(' ').replace(/[★☆]/g, ' ').replace(/\s+/g, ' ').trim();

  /* ---------------------------------------------------------------- the linked families: every number comes from a and b.
     f: the numbers and signs of the whole problem (its words first, then its number sentences); w: the words it may have.
     vary: the number that moves up and down the levels; the other one stays (the lesson's table). */
  const E = {
    a: v => v.a, b: v => v.b, ab: v => v.a * v.b, '10a': v => 10 * v.a, '10b': v => 10 * v.b, '10ab': v => 10 * v.a * v.b, '9a': v => 9 * v.a,
    '3a': v => 3 * v.a, '6a': v => 6 * v.a, '2b': v => 2 * v.b, '5b': v => 5 * v.b, '7b': v => 7 * v.b, '11b': v => 11 * v.b, '5+': v => v.a - 5 };
  const FAM = [
    { id: 'split11', ways: ['10 1 10 × b = 10b 1 × b = b 11 × b = 11b', '10 1 10 × b = 10b 11 × b = 11b'], vary: 'b' },
    { id: 'split7', ways: ['7 5 + 2 5 × b = 5b 2 × b = 2b 7 × b = 7b'], vary: 'b' },
    { id: 'minus', ways: ['× 10 1 a × 10 = 10a a × 9 10a − a 10a − a = 9a', '× 10 1 a × 10 = 10a a × 9 = 10a − a = 9a', 'a × 10 = 10a a × 9 a × 9 = 10a − a = 9a',
      'a × 9 a × 10 = 10a a × 9 = 10a − a = 9a 9a ÷ 9 = a', 'a × 9 a × 10 a a × 10 = 10a 10a − a = 9a', 'a × 9 a × 10 a × 10 = 10a 10a − a = 9a'], vary: 'a', fix: { b: 9 } },
    { id: 'treble', ways: ['3 a × 3 = 3a a × 9 = 3a + 3a + 3a = 9a'], vary: 'a', fix: { b: 9 } },
    { id: 'double', ways: ['3 a × 3 = 3a a × 6 = 6a', 'a × 6 3 a × 3 = 3a a × 6 = 6a'], vary: 'a', fix: { b: 6 } },
    { id: 'use3', ways: ['a × 3 = 3a a × 6 = 6a a × 9 = 9a'], vary: 'a', fix: { b: 9 } },
    { id: 'tenbig', ways: ['b × a = ab 10 10b × a = 10ab 10ab ÷ b = 10a', 'b × a = ab 10b × a = 10ab 10ab ÷ b = 10a'], vary: 'a' },
    { id: 'divfacts', ways: ['a × b = ab 2 ab ÷ a = b ab ÷ b = a', 'b × a = ab 2 ab ÷ b = a ab ÷ a = b'], vary: 'v', distinct: true },
    { id: 'family', ways: ['a × b = ab b × a = ab ab ÷ b = a ab ÷ a = b', 'a × b = ab b × a = ab ab ÷ a = b ab ÷ b = a', 'a b a × b = ab b × a = ab ab ÷ b = a ab ÷ a = b'], vary: 'v', distinct: true },
    { id: 'so', ways: ['a × b = ab ab ÷ b = a'], vary: 'v', distinct: true, words: /^(?:, )?so$/i },
    { id: 'facts3', ways: ['a × b = ab ab ÷ a = b ab ÷ b = a'], vary: 'v', distinct: true, words: /^use the array\. find each missing number\.$/i },
    { id: 'rows', ways: ['a b a × b = ab'], vary: 'v', words: /^(?:multiply )?rows of (?:dots)?\s*:$/i },
    { id: 'share', ways: ['ab a ab ÷ a = b'], vary: 'b', words: /^(?:divide )?dots in equal rows\.$/i }
  ];
  const LINKWORDS = /^(?:use|and|split|into|take away|group|is|find|then|work out|divide|treble|the|s fact|s|double|a|write|division facts?|fact family|complete|for|array|make it|times bigger|rows? of|so|each row|multiply|division|\d|[.,: ])*$/i;
  const parts = FAM.map(F => F.ways.map(w => w.split(' ')));

  const BAND = [null, [2, 5, 10], [3, 4], [6, 7, 8, 9], [11, 12]];                    // the other factor, by level
  const TEN = [null, [2, 3, 4, 5], [6, 7, 8, 9], null];                               // × 10 and ÷ 10: then 2-digit numbers
  const twoDigit = () => { let n; do n = 11 + Math.floor(Math.random() * 88); while (n % 10 === 0); return n; };
  const bandOf = n => n === 1 || n === 2 || n === 5 || n === 10 ? 1 : n === 3 || n === 4 ? 2 : n >= 6 && n <= 9 ? 3 : n === 11 || n === 12 ? 4 : 0;

  // the lesson's own table, from its name ("9-times-table", "multiply-and-divide-by-6")
  const tableOf = slug => { const m = /(?:^|-)(\d+)-times-table|divide-by-(\d+)$|multiples-of-(\d+)|multiply-by-(\d+)$/.exec(String(slug || '')); return m ? +(m[1] || m[2] || m[3] || m[4]) : 0; };

  /* a picture of dots in equal rows, and nothing else but a split line and its labels: { svg, R, C, x0, y0, dx, dy, ... } */
  function dots(svg) {
    const tags = (svg.replace(/<\/\w+>/g, '').match(/<\w+/g) || []).map(t => t.slice(1)); if (tags.some(t => !/^(svg|circle|line|text)$/.test(t))) return null;
    const cs = svg.match(/<circle\b[^>]*>(?:<\/circle>)?/g) || [], num = (c, k) => +(new RegExp('\\b' + k + '="([\\d.]+)"').exec(c) || [])[1];
    const xs = uniq(cs.map(c => num(c, 'cx'))).sort((a, b) => a - b), ys = uniq(cs.map(c => num(c, 'cy'))).sort((a, b) => a - b), C = xs.length, R = ys.length;
    const vb = (/viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(svg) || []).slice(1).map(Number);
    if (R < 2 || C < 2 || cs.length !== R * C || vb.length < 2) return null;
    const dy = ys[1] - ys[0], dx = xs[1] - xs[0]; if (ys.some((y, i) => i && Math.abs(y - ys[i - 1] - dy) > 0.6)) return null;
    const split = tags.some(t => /line|text/.test(t)), even = xs.every((x, i) => !i || Math.abs(x - xs[i - 1] - dx) <= 0.6);
    return { svg, R, C, xs, y0: ys[0], dx, dy, w: vb[0], h: vb[1], row: xs.map(x => cs.find(c => num(c, 'cx') === x)), fixed: split || !even || uniq(cs.map(c => (/fill="([^"]*)"/.exec(c) || [])[1])).length > 1 };
  }
  // the same picture with R rows and C columns
  function dotsHTML(p, R, C) {
    let out = ''; const H2 = p.h + (R - p.R) * p.dy, W2 = p.w + (C - p.C) * p.dx, down = (R - p.R) * p.dy, n1 = n => String(+n.toFixed(1));
    for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) out += p.row[Math.min(c, p.C - 1)].replace(/cx="[^"]*"/, `cx="${n1(c < p.C ? p.xs[c] : p.xs[0] + c * p.dx)}"`).replace(/cy="[^"]*"/, `cy="${n1(p.y0 + r * p.dy)}"`);
    const open = p.svg.slice(0, p.svg.indexOf('>') + 1).replace(/viewBox="[^"]*"/, `viewBox="0 0 ${n1(W2)} ${n1(H2)}"`).replace(/ width="[^"]*"/, ` width="${n1(W2)}"`).replace(/ height="[^"]*"/, ` height="${n1(H2)}"`).replace(/ style="[^"]*"/, '');
    const rest = (p.svg.match(/<(?:line|text)\b[^>]*>[^<]*<\/(?:line|text)>/g) || []).map(e => e.replace(/ (y|y2)="([\d.]+)"/g, (m, k, v) => ` ${k}="${n1(+v + down)}"`)).join('');
    return open + out + rest + '</svg>';
  }
  /* read(fields, slug, svg): what this problem is, or null. fields: the HTML of its words and number sentences, in order;
     svg: its picture, when it has one */
  function read(fields, slug, svg) {
    const toks = fields.map(tokens), all = [].concat(...toks), nums = all.filter(t => t.t === 'n'), ops = all.filter(t => t.t !== 'h');
    if (!nums.length || nums.some(t => t.v !== null && (!Number.isInteger(t.v) || Number.isNaN(t.v))) || !nums.some(t => t.box)) return null;
    if (/<(?:svg|img|aw-)/i.test(fields.join(''))) return null;
    const T0 = tableOf(slug), w = words(all);
    const D = { fields, toks, nums, words: w, table: T0 };
    const L = link(D, ops); if (!svg) return L || (D.kind = null, plain(D));
    // with a picture: only dots in rows that show this very fact
    const p = L && dots(svg); if (!p) return null;
    const { a, b } = D.v, shape = v => D.kind === 'split11' ? [v.b, 11] : D.kind === 'split7' ? [v.b, 7] : D.kind === 'minus' ? [v.a, 10] : [v.a, v.b];
    const s = shape(D.v), turn = !(s[0] === p.R && s[1] === p.C); if (turn && (!(s[1] === p.R && s[0] === p.C) || p.fixed || /^(?:rows|share)$/.test(D.kind) || a === b)) return null;
    if (p.fixed && !/^(?:split11|split7|minus)$/.test(D.kind)) return null;
    D.pic = q => { const z = shape(q.v); return turn ? dotsHTML(p, z[1], z[0]) : dotsHTML(p, z[0], z[1]); };
    return D;
  }
  function link(D, ops) {
    if (!LINKWORDS.test(D.words)) return null;
    for (let f = 0; f < FAM.length; f++) for (let k = 0; k < parts[f].length; k++) {
      const F = FAM[f], W = parts[f][k]; if (W.length !== ops.length) continue;
      if (F.words && !F.words.test(D.words)) continue;
      if (!W.every((x, i) => OPS.includes(x) === (ops[i].t === 'o') && (ops[i].t !== 'o' || ops[i].v === x))) continue;
      for (let a = 1; a <= 12; a++) for (let b = 1; b <= 12; b++) {
        const v = Object.assign({ a, b }, F.fix); if (F.fix && F.fix.b && b > 1) break;
        if (!W.every((x, i) => ops[i].t === 'o' || ops[i].v === null || ops[i].v === val(x, v))) continue;
        const vary = F.vary !== 'v' ? F.vary : v.a === D.table ? 'b' : v.b === D.table ? 'a' : 'a', lv = bandOf(v[vary]);
        if (!lv) return null;
        return Object.assign(D, { kind: F.id, F, W, v, vary, lv, lo: 1, hi: 4 });
      }
    }
    return null;
  }
  const val = (x, v) => E[x] ? E[x](v) : /^\d+$/.test(x) ? +x : null;

  // plain facts: one or more number sentences x × y = z or c ÷ d = q, each with one box
  function plain(D) {
    const all = [].concat(...D.toks), rows = []; let n = -1; const at = all.map(t => t.t === 'n' ? ++n : -1), used = new Set();
    const seq = all.map((t, i) => ({ t, i })).filter(x => x.t.t !== 'h');
    for (let i = 0; i + 4 < seq.length + 0; i++) {
      const [x, o, y, e, z] = seq.slice(i, i + 5).map(q => q.t);
      if (x.t !== 'n' || o.t !== 'o' || !/[×÷]/.test(o.v) || y.t !== 'n' || e.v !== '=' || z.t !== 'n') continue;
      if ([x, y, z].filter(q => q.box).length !== 1) return null;
      const ix = [seq[i], seq[i + 2], seq[i + 4]].map(q => at[q.i]); ix.forEach(q => used.add(q));
      rows.push({ op: o.v, ix, box: [x, y, z].findIndex(q => q.box), v: [x.v, y.v, z.v] }); i += 4;
    }
    if (!rows.length || seq.filter(q => q.t.t === 'o').length !== rows.length * 2 + (seq.length === 8 && rows.length === 1 ? 1 : 0)) return null;
    for (const r of rows) {                        // the box's own value, when the slide does not name it
      let [x, y, z] = r.v; const m = r.op === '×';
      if (z === null) z = m ? x * y : x / y; else if (x === null) x = m ? z / y : z * y; else if (y === null) y = m ? z / x : x / z;
      if (![x, y, z].every(Number.isInteger) || (m ? x * y !== z : x !== y * z || !y)) return null;
      r.v = [x, y, z];
    }
    // "Work out 26 × 10." then 26 × 10 = [ ]: the words hold the same two numbers
    const q0 = seq.slice(0, 3).map(q => q.t);
    D.twin = rows.length === 1 && seq.length === 8 && rows[0].box === 2 && rows[0].op === '×' && q0[0].t === 'n' && q0[2].t === 'n' && q0[1].v === '×' && q0[0].v === rows[0].v[0] && q0[2].v === rows[0].v[1] && /^(?:work out|find)\s*\.$/i.test(D.words);
    if (D.twin) { used.add(0); used.add(1); }
    // a number in the words ("Divide by 9.", "6 times-table") is the table, and stays
    const spare = D.nums.map((t, i) => i).filter(i => !used.has(i)).map(i => D.nums[i]);
    if (!D.twin && seq.filter(q => q.t.t === 'o').length !== rows.length * 2) return null;
    const S = uniq(spare.map(t => t.v)); if (S.length > 1 || spare.some(t => t.box)) return null;
    if (S.length && !D.twin && !/^(?:multiply by|divide by|times-table|find|the|answers?|missing|numbers?|[., ])*$/i.test(D.words)) return null;
    if (/how many|explain|\bwhy\b|\bways?\b|circle|draw|compare|equal|counters?|there (?:is|are)|\bso\b|\band\b|dots|double|halve|r\b\s*$/i.test(D.words)) return null;
    const T = S[0] || D.table;
    for (const r of rows) {
      const [x, y, z] = r.v, m = r.op === '×', fs = m ? [x, y] : [y, z];     // the two factors
      const special = m ? x < 2 || y < 2 : y === 1 || x === y;
      if (special) { r.sp = m ? (x === 0 || y === 0 ? '0' : '1') : y === 1 ? '÷1' : '÷n'; r.at = m ? (x < 2 && y > 1 ? 1 : 0) : 0;
        r.f = r.v[r.at]; r.lv = r.f < 11 ? 1 : r.f < 30 ? 2 : r.f < 100 ? 3 : 0; r.miss = r.box !== 2; if (!r.lv || r.f < 1) return null; continue; }
      const boxF = m ? r.box : r.box - 1;          // which factor the box is (÷: 0 the divisor, 1 the quotient, -1 the dividend)
      r.miss = m ? r.box !== 2 : r.box !== 2;
      // the table stays: the lesson's own when it is in the fact and not the missing number, else the second number
      let t = fs[0] === T && !(r.miss && boxF === 0) ? 0 : fs[1] === T && !(r.miss && boxF === 1) ? 1 : m ? 1 : 0;
      if (r.miss && boxF === t) t = 1 - t;
      if (S.length && fs[t] !== S[0]) return null;
      r.t = t; r.T = fs[t]; r.f = fs[1 - t]; if (r.T > 12) return null;
      const b = r.T === 10 ? (r.f < 6 ? 1 : r.f < 10 ? 2 : r.f < 100 ? 3 : 0) : bandOf(r.f); if (!b) return null;
      r.lv = r.miss ? (r.T === 10 ? b + 1 : b + 1) : r.T === 10 ? b : Math.min(b, 3); r.big = b === 4;
    }
    const sp = rows.filter(r => r.sp).length; if (sp && sp !== rows.length) return null;
    const lv = Math.max(...rows.map(r => r.lv)), miss = rows.some(r => r.miss);
    return Object.assign(D, { kind: 'plain', rows, lv, lo: miss && !sp ? 2 : 1, hi: sp || D.twin ? 3 : rows.some(r => r.T === 10) ? 4 : 5, miss });
  }

  /* ---------------------------------------------------------------- kits: the other kinds of problem, one file each (newnums/<name>.js).
     A kit reads the whole problem as blocks (its words, its number sentences, its pictures, its choices, as HTML) and gives each new
     problem ready to show: see newnums/README.md. KIT_OF: which kit file knows a problem type (its name's first match) */
  const KIT_OF = [
    [/^geo_/, 'geometry'],
    [/^addsub_(?:column|cols|kcolumn|exch|estimate|digits)$|^multdiv_(?:column|divide|remainder|remq|remstory|divcheck|area|lines|tens|placediv|units|estimate|mental|usefactors|steps10)$/, 'written'],
    [/^addsub_(?!adjust$)|^pw_|^check_addsub$|^check_as|^checkall_addsub$/, 'addsub'],
    [/^multdiv_|^check_multdiv$|^checkall_multdiv$|^yn_|^times10$/, 'multdiv'],
    [/^fractions_dec|^check_decimal$|^checkall_decimal$/, 'decimals'],
    [/^fractions_|^check_fraction$|^checkall_frac/, 'fractions'],
    [/^(?:round|digitvalue|pv|partition|numwords|sort|est|rd|qk|cb|tf|checkall)(?:_|$)/, 'place'],
    [/^(?:tensones|compare|order|moreless|numberline|nl|num|tiny|match|sequence|story)(?:_|$)/, 'numbers'],
    [/^(?:count|pk|cmp|fl|hv)(?:_|$)/, 'count'],
    [/^data_/, 'data'],
    [/^(?:measure|chart|clock|tt|ml|time|money|rj|wp|bal|stats)(?:_|$)/, 'measure']
  ];
  const KITS = {};
  const kitName = type => { const k = KIT_OF.find(x => x[0].test(type || '')); return k ? k[1] : ''; };
  const kit = (name, K) => { KITS[name] = K; };
  let FIN = null; const finisher = F => { FIN = F; };      // newnums/finish.js: Show answer finishes the new picture
  // at: { slug, q, type, params, grade, kind ('slide' or 'cell'), blocks: [{ tag, cls, html }], ans, note, intro }
  function readKit(at) {
    const K = KITS[kitName(at.type)]; if (!K) return null;
    const D = K.read(at); if (!D || D.lv == null) return null; Object.assign(D, { K, at }); return FIN && (FIN.leave(D) || !make(D, D.lv)) ? null : D;
  }

  // the levels this problem has: Easier and Harder show only when there is one
  const levels = D => { let lo = D.lv, hi = D.lv; while (lo > D.lo && make(D, lo - 1)) lo--; while (hi < D.hi && make(D, hi + 1)) hi++; return { lo, hi }; };
  /* make(D, lv, seen): new numbers at level lv: { vals (one per number in the text), rows (the facts), lv, key } */
  // 6:30 with the 2 hands mixed up is still 6:30, double 2 is also 2 more than 2: such numbers can't show the common mistake
  function mistakeIsRight(p) {
    const plain = t => String(t).replace(/<[^>]*>/g, '').replace(/,(?=\d{3})/g, '').replace(/^(?:QR|about) /, '').trim(), w = /^[A-Z][a-z]+(?: to)? (?:QR )?(\d[\d,.:\/]*(?: \d+\/\d+)?|[<>=])(?=(?: [a-zA-Z°]+)?[:.](?!\d)|$)/.exec(plain(p.talk && p.talk.no || ''));
    if (!w || p.answers.length !== 1) return false; const v = w[1].replace(/[.:]$/, ''), a = plain(p.answers[0]); return a === v || a.startsWith(v + ' ') && /^[a-z° ]+$/.test(a.slice(v.length + 1));
  }
  // "1 cubes", "a fourths": one thing has no s, and the lesson's own words do not say it
  const ONES = /(?<![\d.,/] ?|[×÷+−=] )\b1 (?:halves|thirds|fourths|quarters|fifths|sixths|sevenths|eighths|ninths|tenths|hundredths|hours|minutes|plates|apples|pencils|counters|cubes|cookies|tens|ones|hundreds|thousands|groups|rows|friends|jumps|children|rods|parts|boxes|dots|people|boys|girls)\b|\b(?:an?|one) (?:halves|thirds|fourths|quarters|fifths|sixths|sevenths|eighths|ninths|tenths|hundredths)\b/i;
  const bare = h => String(h).replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<span class="jbox"[\s\S]*?<\/span><\/span>(?:<span class="jp[^>]*><\/span>)*<\/span>/g, ' _ ').replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ');
  const oneMany = (D, p) => { const own = D.at.blocks.map(b => b.html); return ONES.test(p.blocks.map((h, i) => bare(h == null ? own[i] : h)).join(' ; ')) && !ONES.test(own.map(bare).join(' ; ')); };
  const ONE1 = /(?<![\d.,/] ?)\b1 (part|counter|dot|cube|ten|one|hundred|group|row|jump|hour|minute|half|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|hundredth|thousandth)s\b/g;      // the Guide too: 1 part, not 1 parts
  const tidy = o => typeof o === 'string' ? o.replace(ONE1, '1 $1') : Array.isArray(o) ? o.map(tidy) : o && Object.getPrototypeOf(o) === Object.prototype ? Object.fromEntries(Object.entries(o).map(([k, v]) => [k, tidy(v)])) : o;
  // a lesson whose name gives a limit ("Number line to 100", "Compare numbers to 20"): Same and Easier stay inside it (Harder may go past it)
  const TOP = /(?:^|-)(?:to|within)-(\d+)(?=-|$)(?!-(?:minutes|decimal|parts))/, NO_TOP = /time|round|decimal|fraction|shapes|angle|roman|exponent|up-to/;
  const numsIn = h => (String(h == null ? '' : h).replace(/<(?:style|defs)[\s\S]*?<\/(?:style|defs)>/g, ' ').replace(/<span class="jbox[^>]*data-an="([^"]*)"[\s\S]*?<\/span><\/span>(?:<span class="jp[^>]*><\/span>)*<\/span>/g, ' $1 ').replace(/<[^>]*? data-an="([^"]*)"[^>]*>/g, ' $1 ').replace(/<[^>]*>/g, ' ').match(/\d[\d,]*/g) || []).map(x => +x.replace(/,/g, ''));
  function topOf(D) {
    if (D.nnTop !== undefined) return D.nnTop; const at = D.at || {}, sl = at.slug || '', m = NO_TOP.test(sl) ? null : TOP.exec(sl);
    return (D.nnTop = m && D.K ? Math.max(+m[1], ...at.blocks.flatMap(b => numsIn(b.html)), ...numsIn(at.ans)) : 0);
  }
  const past = (D, p) => { const own = D.at.blocks, top = topOf(D); return p.blocks.some((h, i) => numsIn(h == null ? own[i].html : h).some(n => n > top)) || p.answers.some(a => numsIn(a).some(n => n > top)); };
  function make(D, lv, seen) {
    seen = seen || new Set(); if (lv > D.lv || !topOf(D)) return makeAny(D, lv, seen);
    // the kit's levels go up in tens, hundreds, thousands: when this level has nothing inside the limit, the one under it has
    for (let k = lv; k >= D.lo; k--) { const p = makeAny(D, k, seen, q => past(D, q)); if (p) { p.lv = lv; return p; } if (lv < D.lv) return null; }
    const up = D.K && lv < D.hi ? makeAny(D, lv + 1, seen, q => past(D, q)) : null; if (up) { up.lv = lv; return up; }
    return makeAny(D, lv, seen);
  }
  // a desk of 17 cm is no desk: things from a story keep a true size
  const SIZE = { desk: 50, table: 40, bench: 50, bed: 90, sofa: 90, door: 60 }, THING = /\b(desk|table|bench|bed|sofa|door)\b[^.?!]{0,24}?\b(\d+) (?:cm|centimeters)\b/gi;
  const tooSmall = (D, p) => { const own = D.at.blocks, t = f => own.map((b, i) => bare(f(b, i))).join(' ; '), bad = s => [...s.matchAll(THING)].some(m => +m[2] < SIZE[m[1].toLowerCase()]); return bad(t((b, i) => p.blocks[i] == null ? b.html : p.blocks[i])) && !bad(t(b => b.html)); };
  // Same keeps the size of the lesson's own numbers: double 16 does not turn into double 6, 253,471 does not turn into 5,620
  const largest = t => Math.max(0, ...(t.replace(/(\d),(?=\d{3})/g, '$1').match(/\d+(?:\.\d+)?/g) || []).map(Number));
  const near = (a, b) => a <= 5 || !b || Math.abs(a - b) <= 3 || (b >= a * .6 && b <= a * 1.7), inPics = h => (String(h).match(/<text[^>]*>[^<]*/g) || []).map(t => t.replace(/<[^>]*>/, '')).join(' ; ');
  const spread = a => { const n = (a.map(inPics).join(' ; ').replace(/,(?=\d{3})/g, '').match(/\d+/g) || []).map(Number); return n.length ? Math.max(...n) - Math.min(...n) : 0; };      // a line from 750 to 760 stays a line of 10
  const sameSize = (D, p) => { const own = D.at.blocks.map(b => b.html), now = p.blocks.map((h, i) => h == null ? own[i] : h), of = (a, f) => largest(a.map(f).join(' ; ')); return near(of(own, bare), of(now, bare)) && near(of(own, inPics), of(now, inPics)) && (D.at.type !== 'numberline' || spread(own) === spread(now)); };
  function makeAny(D, lv, seen, out) {
    let best = null, off = null;
    for (let t = 0; t < 120; t++) {
      const p = D.K ? D.K.make(D, lv) : D.kind === 'plain' ? makePlain(D, lv) : makeLink(D, lv); if (!p) continue; if (D.K) { p.kit = true; p.lv = lv; p.harder0 = D.harder; }
      if (D.K ? mistakeIsRight(p) : p.rows.some(r => r.v && r.v.slice().sort((x, y) => x - y).join() === '2,2,4')) continue;      // 2 × 2 = 2 + 2: the common mistake would be the right answer
      if (out && out(p) || D.K && tooSmall(D, p)) continue;
      if (D.K && oneMany(D, p)) continue; if (D.K) { p.talk = tidy(p.talk); if (p.plain) p.plain = tidy(p.plain); }
      if (D.K && FIN && !FIN.finish(D, p)) continue;
      if (!seen.has(p.key)) { if (!D.K || lv !== D.lv || t > 60 || sameSize(D, p)) return p; off = off || p; continue; } best = best || p;
    }
    return off || best;
  }
  function makeLink(D, lv) {
    const v = Object.assign({}, D.v), other = D.vary === 'a' ? 'b' : 'a'; v[D.vary] = pick(BAND[lv]);
    if (D.F.distinct && v[D.vary] === v[other]) return null;
    const nums = D.W.filter(x => !OPS.includes(x));
    return { kind: D.kind, v, vary: D.vary, lv, vals: nums.map((x, i) => ({ v: val(x, v), box: D.nums[i].box })), rows: factsOf(D, v), key: v.a + '|' + v.b };
  }
  function makePlain(D, lv) {
    const vals = D.nums.map(t => ({ v: t.v, box: t.box, keep: true })), used = new Set(), rows = [];
    for (const r of D.rows) {
      let f, box = r.box, q;
      if (r.sp) {
        const n = lv === 1 ? 2 + Math.floor(Math.random() * 8) : lv === 2 ? 11 + Math.floor(Math.random() * 19) : 31 + Math.floor(Math.random() * 69);
        if (used.has(n)) return null; used.add(n); f = n;
        const [x, y] = r.v, m = r.op === '×';
        q = m ? (r.at ? [x, n, x * n] : [n, y, n * y]) : y === 1 ? [n, 1, n] : [n, n, 1];
      } else {
        const miss = r.miss || lv > 3, b = r.miss ? lv - 1 : lv > 3 ? (r.T === 10 ? 3 : lv - 1) : lv;
        f = r.T === 10 ? (b === 3 ? twoDigit() : pick(TEN[b])) : pick(b === 3 && r.big && !miss ? [6, 7, 8, 9, 11, 12] : BAND[b]);
        const k = r.op + f; if (used.has(k) || (f === r.T && f < 11 && D.rows.length > 1)) return null; used.add(k);
        q = r.op === '×' ? (r.t === 0 ? [r.T, f] : [f, r.T]) : (r.t === 0 ? [r.T, f] : [f, r.T]);
        q = r.op === '×' ? [q[0], q[1], q[0] * q[1]] : [q[0] * q[1], q[0], q[1]];
        if (miss && !r.miss) box = r.op === '×' ? (r.t === 0 ? 1 : 0) : 0;                              // the missing number is the one to find
      }
      r.ix.forEach((i, j) => { vals[i] = { v: q[j], box: j === box }; }); if (D.twin) { vals[0] = { v: q[0] }; vals[1] = { v: q[1] }; }
      rows.push({ op: r.op, v: q, box, f, T: r.T, sp: r.sp });
    }
    return { kind: 'plain', lv, vals, rows, toMiss: !D.miss && lv > 3, key: rows.map(r => r.v.join(r.op)).join('|') };
  }
  function factsOf(D, v) {
    const { a, b } = v, X = (x, y) => ({ op: '×', v: [x, y, x * y], box: 2 }), Q = (c, d) => ({ op: '÷', v: [c, d, c / d], box: 2 });
    switch (D.kind) {
      case 'split11': return [X(11, b)]; case 'split7': return [X(7, b)];
      case 'minus': case 'treble': return [X(a, 9)]; case 'double': return [X(a, 6)]; case 'use3': return [X(a, 6), X(a, 9)];
      case 'rows': return [X(a, b)]; case 'share': return [Q(a * b, a)];
      case 'facts3': return [Object.assign(X(a, b), { box: 1 }), Q(a * b, a), Object.assign(Q(a * b, b), { box: 0 })];
      case 'tenbig': return [X(10 * b, a), Q(10 * a * b, b)];
      case 'divfacts': case 'so': return D.kind === 'so' ? [Q(a * b, b)] : [Q(a * b, a), Q(a * b, b)];
      default: return [X(a, b), X(b, a), Q(a * b, b), Q(a * b, a)];
    }
  }
  const eq = r => `${fmt(r.v[0])} ${r.op} ${fmt(r.v[1])} = ${fmt(r.v[2])}`;
  const ask = (r, m) => r.v.map((x, i) => i === r.box ? (m || '___') : fmt(x)).reduce((s, x, i) => s + (i === 1 ? ` ${r.op} ` : i === 2 ? ' = ' : '') + x, '');
  const lead = r => ask(r, '?').replace(/([^?])$/, '$1.');              // "6 × 9 = ?" or "? × 9 = 54."
  const answers = p => p.kit ? p.answers.map(String) : p.vals.filter(x => x.box).map(x => fmt(x.v));

  /* ---------------------------------------------------------------- the words for the new numbers */
  const count = (t, n) => Array.from({ length: n }, (_, i) => fmt(t * (i + 1)));
  const countS = (t, n) => n <= 12 ? count(t, n).join(', ') : [...count(t, 3), '...', fmt(t * n)].join(', ');
  const grp = n => n === 1 ? '1 group' : n + ' groups';
  // one fact in words: { point, steps, say (what the class says: idea, answer), ask, no, fix, tier, line }
  function fact(r) {
    const [x, y, z] = r.v, X = fmt(x), Y = fmt(y), Z = fmt(z), q = r.box;
    if (r.sp) {
      const one = { '1': [`Any number times 1 is the same number.`, `${grp(x)} of ${Y} is ${Z}.`], '0': [`Any number times 0 is 0.`, `${grp(x)} of ${Y} is 0.`],
        '÷1': ['A number divided by 1 stays the same.', `${X} in groups of 1 makes ${Z} groups.`], '÷n': ['A number divided by itself is 1.', `${X} in groups of ${Y} makes 1 group.`] }[r.sp];
      const wrong = r.sp === '0' ? fmt(Math.max(x, y)) : r.sp === '1' ? fmt(x + y) : r.sp === '÷1' ? '1' : '0';
      return { point: `${one[0]} ${eq(r)}.`, steps: [`Read ${ask(r)}.`, one[1], `Write ${fmt(r.v[q])}.`], idea: `*${one[0].replace(/\.$/, '')}*.`, ask: q === 2 ? `What is ${X} ${r.op} ${Y}?` : `What number is missing in ${ask(r)}?`,
        no: q === 2 ? `Writes ${wrong} for ${X} ${r.op} ${Y}.` : `Writes ${fmt(r.v[q] + 1)} in the box.`, fix: one[0], tier: `Say it together: “${one[0]}”`, why: one[1] };
    }
    if (r.op === '×' && q === 2) return { point: `${X} × ${Y} is ${grp(x)} of ${Y}. ${eq(r)}.`, steps: [`Read ${X} × ${Y}. That is ${grp(x)} of ${Y}.`, `Count in ${Y}s, ${x === 1 ? 'once' : X + ' times'}: ${countS(y, x)}.`, `Write ${Z}.`],
      idea: `${X} *groups* of ${Y}.`, ask: `How many is ${grp(x)} of ${Y}?`, no: `Writes ${fmt(x + y)} for ${X} × ${Y}: adds, does not multiply.`, fix: `${grp(x)} of ${Y}, not ${X} add ${Y}.`,
      tier: `Give the first counts: ${count(y, Math.min(3, x)).join(', ')}. Students count on in ${Y}s to ${Z}.`, why: `${grp(x)} of ${Y} is ${Z}.` };
    if (r.op === '÷' && q === 2) return { point: `${Z} × ${Y} = ${X}, so ${eq(r)}.`, steps: [`Read ${X} ÷ ${Y}. Think: how many ${Y}s make ${X}?`, `Count in ${Y}s to ${X}: ${countS(y, z)}. That is ${Z} ${z === 1 ? 'jump' : 'jumps'}.`, `Write ${Z}.`],
      idea: `*Divide undoes multiply*. / ${Z} × ${Y} = ${X}.`, ask: `How many ${Y}s make ${X}?`, no: `Writes ${fmt(x - y)} for ${X} ÷ ${Y}: takes away, does not divide.`, fix: `How many ${Y}s make ${X}? Count in ${Y}s.`,
      tier: `Give the fact: ${Z} × ${Y} = ${X} is written. Students say ${X} ÷ ${Y}.`, why: `${Z} jumps of ${Y} land on ${X}.` };
    // a missing number: turned into the fact that finds it
    if (r.op === '×') { const k = q === 0 ? y : x, m = r.v[q]; return { point: `${Z} ÷ ${fmt(k)} = ${fmt(m)}, so the missing number is ${fmt(m)}. ${eq(r)}.`, steps: [`Read ${ask(r)}. Think: how many ${fmt(k)}s make ${Z}?`, `Count in ${fmt(k)}s to ${Z}: ${countS(k, m)}. That is ${fmt(m)} jumps.`, `Write ${fmt(m)}.`],
      idea: `*How many* ${fmt(k)}s make ${Z}?`, ask: `How many ${fmt(k)}s make ${Z}?`, no: `Writes ${fmt(z - k)} in the box: takes away ${fmt(k)}.`, fix: `How many ${fmt(k)}s make ${Z}? Count in ${fmt(k)}s.`,
      tier: `Give the first counts: ${count(k, 3).join(', ')}. Students count on to ${Z}.`, why: `${fmt(m)} jumps of ${fmt(k)} land on ${Z}.` }; }
    if (q === 0) return { point: `Multiply to find the number we divide. ${Z} × ${Y} = ${X}, so ${eq(r)}.`, steps: [`Read ${ask(r)}. Think: ${grp(z)} of ${Y} make the missing number.`, `Count in ${Y}s, ${Z} times: ${countS(y, z)}.`, `Write ${X}.`],
      idea: `*Divide undoes multiply*. / Find ${Z} × ${Y}.`, ask: `What is ${grp(z)} of ${Y}?`, no: `Writes ${fmt(y + z)} in the box: adds ${Y} and ${Z}.`, fix: `${grp(z)} of ${Y}. Multiply to find the start number.`,
      tier: `Give the first counts: ${count(y, Math.min(3, z)).join(', ')}. Students count on in ${Y}s, ${Z} times.`, why: `${grp(z)} of ${Y} is ${X}.` };
    return { point: `${Z} × ${Y} = ${X}, so ${eq(r)}.`, steps: [`Read ${ask(r)}. Think: how many ${Z}s make ${X}?`, `Count in ${Z}s to ${X}: ${countS(z, y)}. That is ${Y} jumps.`, `Write ${Y}.`],
      idea: `*How many* ${Z}s make ${X}?`, ask: `How many ${Z}s make ${X}?`, no: `Writes ${fmt(x - z)} in the box: takes away ${Z}.`, fix: `How many ${Z}s make ${X}? Count in ${Z}s.`,
      tier: `Give the first counts: ${count(z, 3).join(', ')}. Students count on to ${X}.`, why: `${Y} jumps of ${Z} land on ${X}.` };
  }
  // the number line of one fact: jumps of the group size (the Show me picture); a long line keeps its last jumps only by its label
  function jumps(size, n) {
    if (n > 12 || size * n > 144) return null;
    return { k: 'line', lo: 0, hi: size * n, step: size, jumps: Array.from({ length: n }, (_, i) => [i * size, (i + 1) * size, '+ ' + size]) };
  }
  const eqs = (...rows) => ({ k: 'eq', rows });
  // [group size, how many groups] of a fact
  function groups(r) { const [x, y, z] = r.v; return r.op === '×' ? (r.box === 1 ? [x, y] : [y, x]) : r.box === 1 ? [z, y] : [y, z]; }

  // the linked families: { intro, point, steps, idea, more (extra echo), ask, no, fix, tier, show: [[words, picture]] }
  function linked(p) {
    const { a, b } = p.v, N = n => fmt(n), S = (x, y) => `${N(x)} × ${N(y)} = ${N(x * y)}`, D = (c, d) => `${N(c)} ÷ ${N(d)} = ${N(c / d)}`;
    if (p.kind === 'split11' || p.kind === 'split7') {
      const k = p.kind === 'split11' ? [10, 1] : [5, 2], t = k[0] + k[1];
      return { intro: `In this problem we split ${t} to multiply.`, point: `${t} × ${b} is ${k[0]} × ${b} and ${k[1]} × ${b}: ${N(k[0] * b)} + ${N(k[1] * b)} = ${N(t * b)}.`, steps: [`Find ${S(k[0], b)}.`, `Find ${S(k[1], b)}.`, `Add: ${N(k[0] * b)} + ${N(k[1] * b)} = ${N(t * b)}.`],
        idea: `${t} is *${k[0]} and ${k[1]}*. / ${N(k[0] * b)} + ${N(k[1] * b)}.`, last: `${t} × ${b} = [${N(t * b)}].`, ask: `What is ${k[0]} × ${b}? What is ${k[1]} × ${b}?`, no: `Writes ${N(k[0] * b)} for ${t} × ${b}: forgets the ${k[1]} more ${k[1] === 1 ? 'group' : 'groups'}.`,
        fix: `Add ${k[1] === 1 ? '1 more group' : k[1] + ' more groups'} of ${b}.`, tier: `Give ${S(k[0], b)}. Students find ${k[1]} × ${b}, then add.`, why: `${k[0]} groups and ${k[1]} ${k[1] === 1 ? 'group' : 'groups'} make ${t} groups.`,
        show: [[`Split ${t} into ${k[0]} and ${k[1]}. ${S(k[0], b)}.`, [`${S(k[0], b)}`]], [`${S(k[1], b)}.`, [`${S(k[0], b)}`, `${S(k[1], b)}`]], [`Add the 2 parts. So ${S(t, b)}.`, [`${N(k[0] * b)} + ${N(k[1] * b)} = ${N(t * b)}`, S(t, b)]]] };
    }
    if (p.kind === 'minus') return { intro: 'In this problem we use × 10 to find × 9.', point: `${a} × 9 is ${a} × 10 take away 1 group of ${a}: ${N(10 * a)} − ${a} = ${N(9 * a)}.`, steps: [`Find ${S(a, 10)}.`, `Take away 1 group of ${a}: ${N(10 * a)} − ${a} = ${N(9 * a)}.`, `Write ${N(9 * a)}.`],
      idea: `Use *times 10*. / Take away 1 group of ${a}.`, last: `${a} × 9 = [${N(9 * a)}].`, ask: `What is ${N(10 * a)} − ${a}?`, no: `Writes ${N(10 * a - 1)}: takes away 1, not 1 group of ${a}.`, fix: `Take away 1 group of ${a}, not 1.`,
      tier: `Give ${S(a, 10)}. Students take away ${a}.`, why: `9 groups is 1 group less than 10 groups.`,
      show: [[`Start with ${S(a, 10)}.`, [S(a, 10)]], [`9 is 1 less than 10. Take away 1 group of ${a}.`, [S(a, 10), `${N(10 * a)} − ${a} = ${N(9 * a)}`]], [`So ${S(a, 9)}.`, [`${N(10 * a)} − ${a} = ${N(9 * a)}`, S(a, 9)]]] };
    if (p.kind === 'treble') return { intro: 'In this problem we treble a 3s fact.', point: `9 is 3 times 3. So treble ${N(3 * a)}: ${N(3 * a)} + ${N(3 * a)} + ${N(3 * a)} = ${N(9 * a)}.`, steps: [`Read ${S(a, 3)}.`, `Treble means 3 times. Add ${N(3 * a)} + ${N(3 * a)} + ${N(3 * a)}.`, `Write ${N(9 * a)}.`],
      idea: `9 is *3 times 3*. / Treble ${N(3 * a)}.`, last: `${a} × 9 = [${N(9 * a)}].`, ask: `What is ${N(3 * a)} + ${N(3 * a)} + ${N(3 * a)}?`, no: `Writes ${N(6 * a)}: adds ${N(3 * a)} only 2 times.`, fix: `Treble means 3 times. Add ${N(3 * a)} one more time.`,
      tier: `Give ${N(3 * a)} + ${N(3 * a)} = ${N(6 * a)}. Students add ${N(3 * a)} more.`, why: '3 threes make 9.',
      show: [[`Start with ${S(a, 3)}.`, [S(a, 3)]], [`9 is 3 times 3. Add ${N(3 * a)} three times.`, [S(a, 3), `${N(3 * a)} + ${N(3 * a)} + ${N(3 * a)} = ${N(9 * a)}`]], [`So ${S(a, 9)}.`, [`${N(3 * a)} + ${N(3 * a)} + ${N(3 * a)} = ${N(9 * a)}`, S(a, 9)]]] };
    if (p.kind === 'double') return { intro: 'In this problem we double a 3s fact.', point: `6 is double 3. ${S(a, 3)}, so double ${N(3 * a)}: ${S(a, 6)}.`, steps: [`Find ${S(a, 3)}.`, `Double it: ${N(3 * a)} + ${N(3 * a)} = ${N(6 * a)}.`, `Write ${N(6 * a)}.`],
      idea: `6 is *double 3*. / Double ${N(3 * a)}.`, last: `${a} × 6 = [${N(6 * a)}].`, ask: `What is double ${N(3 * a)}?`, no: `Writes ${N(3 * a + 3)}: adds 3, does not double.`, fix: `Double means 2 times: ${N(3 * a)} + ${N(3 * a)}.`,
      tier: `Give ${S(a, 3)}. Students double ${N(3 * a)}.`, why: '2 threes make 6.',
      show: [[`Start with ${S(a, 3)}.`, [S(a, 3)]], [`6 is double 3. Double ${N(3 * a)}.`, [S(a, 3), `${N(3 * a)} + ${N(3 * a)} = ${N(6 * a)}`]], [`So ${S(a, 6)}.`, [`${N(3 * a)} + ${N(3 * a)} = ${N(6 * a)}`, S(a, 6)]]] };
    if (p.kind === 'use3') return { intro: 'In this problem we use a 3s fact.', point: `6 is double 3: ${S(a, 6)}. 9 is 3 times 3: ${S(a, 9)}.`, steps: [`Read ${S(a, 3)}.`, `Double ${N(3 * a)}: ${S(a, 6)}.`, `Add ${N(3 * a)} more: ${S(a, 9)}.`],
      idea: `6 is *double 3*. / 9 is 3 times 3.`, last: `${a} × 6 = [${N(6 * a)}]. / ${a} × 9 = [${N(9 * a)}].`, ask: `What is double ${N(3 * a)}?`, no: `Writes ${N(3 * a + 3)} for ${a} × 6: adds 3, does not double.`, fix: `Double means 2 times: ${N(3 * a)} + ${N(3 * a)}.`,
      tier: `Give ${N(3 * a)} + ${N(3 * a)} = ${N(6 * a)}. Students add ${N(3 * a)} more.`, why: '2 threes make 6. 3 threes make 9.',
      show: [[`Start with ${S(a, 3)}.`, [S(a, 3)]], [`Double it. So ${S(a, 6)}.`, [S(a, 3), S(a, 6)]], [`Add ${N(3 * a)} more. So ${S(a, 9)}.`, [S(a, 3), S(a, 6), S(a, 9)]]] };
    if (p.kind === 'tenbig') return { intro: 'In this problem we make a fact 10 times bigger.', point: `${S(b, a)}. ${10 * b} is ${b} tens, so ${S(10 * b, a)}. ${N(10 * a * b)} is 10 times ${N(a * b)}, so ${D(10 * a * b, b)}.`, steps: [`Read ${S(b, a)}.`, `${10 * b} is ${b} tens. ${S(10 * b, a)}.`, `${N(10 * a * b)} is 10 times ${N(a * b)}. ${D(10 * a * b, b)}.`],
      idea: `${10 * b} is *${b} tens*. / 10 times bigger.`, last: `${N(10 * b)} × ${a} = [${N(10 * a * b)}]. / ${N(10 * a * b)} ÷ ${b} = [${N(10 * a)}].`, ask: `How many tens are in ${10 * b}?`, no: `Writes ${N(a * b)} for ${10 * b} × ${a}: does not make it 10 times bigger.`, fix: `${10 * b} is ${b} tens. The answer is ${N(a * b)} tens.`,
      tier: `Say it in tens: ${b} tens × ${a} = ${N(a * b)} tens.`, why: `10 times bigger means tens, not ones.`,
      show: [[`Start with ${S(b, a)}.`, [S(b, a)]], [`${10 * b} is ${b} tens. So ${S(10 * b, a)}.`, [S(b, a), S(10 * b, a)]], [`${N(10 * a * b)} is 10 times bigger. So ${D(10 * a * b, b)}.`, [S(b, a), S(10 * b, a), D(10 * a * b, b)]]] };
    const ab = a * b, rs = p.rows;
    if (p.kind === 'rows' || p.kind === 'share') { const f = fact(rs[0]), m = p.kind === 'rows'; return Object.assign(f, { intro: m ? 'In this problem we multiply with equal rows.' : 'In this problem we divide dots into equal rows.', last: echoEnd(rs[0]),
      show: m ? [[`${a} rows of ${b}. Count in ${b}s: ${countS(b, a)}.`, jumps(b, a)], [`That is ${grp(a)} of ${b}.`, jumps(b, a)], [`So ${eq(rs[0])}.`, jumps(b, a)]] : [[`${N(ab)} dots in ${a} equal rows. Count in ${a}s to ${N(ab)}: ${countS(a, b)}.`, jumps(a, b)], [`That is ${b} in each row.`, jumps(a, b)], [`So ${eq(rs[0])}.`, jumps(a, b)]] }); }
    if (p.kind === 'facts3') return { intro: 'In this problem we use an array to find missing numbers.', point: `${a}, ${b} and ${N(ab)} make a fact family: ${rs.map(eq).join(', ')}.`, steps: [`Count the rows and the dots in each row.`, `${ask(rs[0])}. Write ${b}.`, `${ask(rs[1])}. Write ${b}.`, `${ask(rs[2])}. Write ${N(ab)}.`],
      idea: `*3 numbers*: ${a}, ${b}, ${N(ab)}. / Divide undoes multiply.`, last: rs.slice(0, 2).map(echoEnd).join(' / '), ask: 'Which 3 numbers does the array show?', no: `Writes ${N(a + b)} for the total: adds ${a} and ${b}.`, fix: `Count in ${a}s to find the total.`, tier: `Give the 3 numbers: ${a}, ${b} and ${N(ab)}. Students put them in the boxes.`, why: `The array has ${N(ab)} dots in all.`,
      show: [[`The array shows ${a}, ${b} and ${N(ab)}. ${eq(rs[0])}.`, [eq(rs[0])]], [`Divide undoes multiply. ${eq(rs[1])}.`, [eq(rs[0]), eq(rs[1])]], [`So ${eq(rs[2])}.`, [eq(rs[0]), eq(rs[1]), eq(rs[2])]]] };
    if (p.kind === 'so') { const f = fact(rs[0]); return Object.assign(f, { intro: 'In this problem we use a multiply fact to divide.', last: `${N(ab)} ÷ ${b} = [${a}].`, show: [[`Start with ${S(a, b)}.`, [S(a, b)]], [`Divide undoes multiply. ${N(ab)} is ${grp(a)} of ${b}.`, [S(a, b), `${N(ab)} ÷ ${b} = ?`]], [`So ${D(ab, b)}.`, [S(a, b), D(ab, b)]]] }); }
    const dv = p.kind === 'divfacts';
    return { intro: dv ? 'In this problem we write 2 division facts.' : 'In this problem we write a fact family.', point: `${a}, ${b} and ${N(ab)} make ${dv ? '2 division facts' : '4 facts'}: ${rs.map(eq).join(', ')}.`,
      steps: dv ? [`Read ${S(a, b)}.`, `Start with ${N(ab)}. Divide by ${rs[0].v[1]}: ${eq(rs[0])}.`, `Divide by ${rs[1].v[1]}: ${eq(rs[1])}.`] : [`Multiply: ${eq(rs[0])}.`, `Turn it around: ${eq(rs[1])}.`, `Start with ${N(ab)} and divide: ${eq(rs[2])}, ${eq(rs[3])}.`],
      idea: `*3 numbers*: ${a}, ${b}, ${N(ab)}. / Divide undoes multiply.`, last: (dv ? rs : rs.slice(0, 1).concat(rs[2])).map(r => `${fmt(r.v[0])} ${r.op} ${fmt(r.v[1])} = [${fmt(r.v[2])}].`).join(' / '), ask: `Which 3 numbers are in this fact family?`,
      no: `Writes ${a} ÷ ${N(ab)}: starts with a small number.`, fix: `Start with ${N(ab)}, the total.`, tier: `Give the 3 numbers: ${a}, ${b} and ${N(ab)}. Students put them in the boxes.`, why: `Division starts with the total, ${N(ab)}.`,
      show: (dv ? [[`Start with ${S(a, b)}. The total is ${N(ab)}.`, [S(a, b)]], [`Divide the total by ${rs[0].v[1]}. So ${eq(rs[0])}.`, [S(a, b), eq(rs[0])]], [`Divide the total by ${rs[1].v[1]}. So ${eq(rs[1])}.`, [S(a, b), eq(rs[0]), eq(rs[1])]]]
        : [[`Multiply. ${eq(rs[0])}.`, [eq(rs[0])]], [`Turn it around. ${eq(rs[1])}.`, [eq(rs[0]), eq(rs[1])]], [`Start with ${N(ab)}. ${eq(rs[2])}.`, [eq(rs[0]), eq(rs[1]), eq(rs[2])]], [`Now divide by the other number. So ${eq(rs[3])}.`, [eq(rs[0]), eq(rs[1]), eq(rs[2]), eq(rs[3])]]]) };
  }
  const echoEnd = r => `${r.v.map((x, i) => i === r.box ? `[${fmt(x)}]` : fmt(x)).reduce((s, x, i) => s + (i === 1 ? ` ${r.op} ` : i === 2 ? ' = ' : '') + x, '')}.`;
  // everything the page needs in words
  function talk(p) {
    if (p.kit) return p.talk;
    if (p.kind !== 'plain') return linked(p);
    const F = p.rows.map(fact), r0 = p.rows[0], mul = p.rows.every(r => r.op === '×'), div = p.rows.every(r => r.op === '÷'), miss = p.rows.some(r => r.box !== 2), T = uniq(p.rows.map(r => r.T).filter(Boolean));
    // Show me: the jumps on a number line, the jumps counted, then the fact ("So 9 × 7 = 63."); 2 or more facts: one step each, then all
    const show = [], many = p.rows.length > 1, all = p.rows.map(eq);
    p.rows.forEach((r, i) => {
      const [size, n] = groups(r), ln = !r.sp && jumps(size, n), cn = ln && Object.assign({}, ln, { jumps: ln.jumps.concat(ln.jumps.map((j, k) => [j[0], j[1], String(k + 1), 'b'])) });
      const known = r.op === '×' && r.box === 2 || r.op === '÷' && r.box === 0, how = `Count in ${fmt(size)}s${known ? `, ${n === 1 ? 'once' : fmt(n) + ' times'}` : ` to ${fmt(size * n)}`}: ${countS(size, n)}.`, that = `That is ${fmt(n)} ${n === 1 ? 'jump' : 'jumps'}.`;
      if (many) show.push(r.sp ? [`${lead(r)} ${F[i].why}`, eqs(...all.slice(0, i), ask(r, '?'))] : [`${lead(r)} ${how}${known ? '' : ' ' + that}`, cn || eqs(...all.slice(0, i), ask(r, '?'))]);
      else if (r.sp) show.push([`Read ${ask(r, '?')}.`, eqs(ask(r, '?'))], [F[i].why, eqs(ask(r, '?'))], [`So ${eq(r)}.`, eqs(eq(r))]);
      else show.push([how, ln || eqs(ask(r, '?'))], [that, cn || eqs(ask(r, '?'))], [`So ${eq(r)}.`, cn ? [Object.assign({ h: 180 }, cn), eqs(eq(r))] : eqs(eq(r))]);
    });
    if (many) show.push([`So ${all.slice(0, -1).join(', ')} and ${all[all.length - 1]}.`, eqs(...all)]);
    return Object.assign({}, F[0], { intro: miss ? `In this problem we find the missing ${p.rows.length > 1 ? 'numbers' : 'number'}.` : T.length === 1 ? `In this problem we ${mul ? 'multiply' : div ? 'divide' : 'multiply and divide'} by ${T[0]}.` : `In this problem we ${mul ? 'multiply' : div ? 'divide' : 'multiply and divide'}.`,
      point: F.map(f => f.point).slice(0, 2).join(' '), steps: F[0].steps.concat(...F.slice(1).map((f, i) => [`Now ${ask(p.rows[i + 1])}. ${f.steps[1]} Write ${fmt(p.rows[i + 1].v[p.rows[i + 1].box])}.`])),
      last: p.rows.slice(0, 2).map(echoEnd).join(' / '), show });
  }
  // the tools for a fact, set up with its numbers
  function toolsOf(p) {
    if (p.kit) return Object.assign({ best: [], hands: [], see: [] }, p.tools);
    const r = p.kind === 'tenbig' ? { op: '×', v: [p.v.b, p.v.a, p.v.a * p.v.b], box: 2 } : p.rows[0], [size, n] = groups(r), total = size * n;
    if (r.sp || size > 12 || n > 12) return { best: size <= 12 || n <= 12 ? [{ k: 'multchart', col: Math.min(12, Math.max(1, size > 12 ? n : size)) }] : [], hands: [], see: [] };
    const known = r.op === '×' && r.box === 2 || r.op === '÷' && r.box === 0;
    const eg = known ? { k: 'equalgroups', groups: n, each: size, total: '?', answer: total } : { k: 'equalgroups', groups: '?', each: size, total, answer: n };
    const bar = known ? { k: 'barmodel', mode: 'equal', groups: n, each: size, total: '?', answer: total } : { k: 'barmodel', mode: 'group', total, each: size, groups: '?', answer: n };
    const arr = { k: 'array', rows: n, cols: size, showTotal: true }, stick = { k: 'countingstick', step: size, ask: n <= 10 ? [n] : [] }, chart = { k: 'multchart', col: size, hit: [n, size] };
    return { best: known ? [arr, stick, chart] : [bar, stick, chart], hands: [eg], see: [known ? arr : bar] };
  }
  const H = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'), A = o => H(JSON.stringify(o)).replace(/"/g, '&quot;');
  // the Guide note, in the same parts as the lesson's own notes
  function note(p) {
    if (p.kit) return noteOf(p.talk, toolsOf(p), p.talk.hands || [], p.talk.draw || []);
    const t = talk(p), T = toolsOf(p), r = p.rows[0], [size, n] = groups(r), total = size * n, small = !r.sp && total <= 60;
    const known = r.op === '×' && r.box === 2 || r.op === '÷' && r.box === 0;
    const c1 = n => n === 1 ? '1 counter' : fmt(n) + ' counters', [sx, sy] = r.v;
    const special = r.sp && { '1': [`Make ${grp(sx)} of ${c1(sy)}.`, 'Count all the counters.'], '0': sx === 0 ? ['Make 0 groups. The table is empty.', 'There are 0 counters.'] : [`Put out ${fmt(sx)} empty plates.`, 'Each plate has 0. Count the counters: 0.'],
      '÷1': [`Take ${c1(sx)}.`, 'Put 1 in each group.', 'Count the groups.'], '÷n': [`Take ${c1(sx)}.`, `Put ${fmt(sy)} in a group.`, 'Count the groups: 1.'] }[r.sp];
    const hands = r.sp ? special : small ? (known ? [`Make ${grp(n)} of ${size} counters.`, `Count in ${size}s to find the total.`] : [`Take ${total} counters.`, `Make groups of ${size}.`, `Count the groups.`]) : [`Use the counting stick in ${size}s.`, known ? `Count ${n} jumps.` : `Count the jumps to ${fmt(total)}.`];
    const draw = r.sp ? [`Write ${ask(r)}.`] : known ? [`Draw a number line from 0.`, `Draw ${n} jumps of ${size}.`] : [`Draw a number line from 0 to ${fmt(total)}.`, `Draw jumps of ${size}.`, 'Count the jumps.'];
    // the linked families: the counters and the drawing show the link itself
    const { a, b } = p.v || {}, k = p.kind === 'split11' ? [11, 10] : p.kind === 'split7' ? [7, 5] : null;
    const own = k ? [[`Make ${k[0]} rows of ${b} counters.`, `Put a straw after row ${k[1]}.`, 'Count each part. Add the 2 parts.'], [`Draw ${k[0]} rows of ${b} dots.`, `Draw a line after row ${k[1]}.`, 'Write the total of each part.']]
      : p.kind === 'minus' ? [[`Make ${a} rows of 10 counters.`, 'Take 1 counter from each row.', 'Now each row has 9. Count what is left.'], [`Draw ${a} rows of 10 dots.`, 'Cross out the last dot in each row.', `Write ${fmt(10 * a)} − ${a}.`]]
      : p.kind === 'treble' || p.kind === 'double' || p.kind === 'use3' ? [[`Make ${a} rows of 3 counters.`, `Add 3 more to each row${p.kind === 'double' ? '' : ', 2 times'}.`, `Now each row has ${p.kind === 'double' ? 6 : 9}.`], [`Draw ${a} rows of 3 dots.`, `Draw 3 more dots in each row${p.kind === 'double' ? '' : ', 2 times'}.`, 'Write the total.']]
      : p.kind === 'tenbig' ? [[`Say ${fmt(10 * b)} as ${b} tens.`, `Make ${b} rows of ${a} ten rods.`, `Count in tens: ${fmt(a * b)} tens.`], [`Write ${b} × ${a} = ${fmt(a * b)}.`, `Under it write ${b} tens × ${a} = ${fmt(a * b)} tens.`]] : null;
    if (own) { hands.splice(0, 9, ...own[0]); draw.splice(0, 9, ...own[1]); }
    return noteOf(t, T, hands, draw);
  }
  function noteOf(t, T, hands, draw) {
    const ol = a => '<ol>' + a.map(x => `<li>${H(x)}</li>`).join('') + '</ol>';
    const tools = T.best.length ? `<div class="gtools" data-tools="${A(T.best)}"></div>` : '';
    const st = (role, l) => l.length ? `<div class="gstool" data-role="${role}" data-best="${A(l)}"></div>` : '';
    return tools + `<h4>Introduce</h4><p>${H(t.intro)}</p><h4>Teaching point</h4><p>${H(t.point)}</p><h4>How to do it</h4>${ol(t.steps)}` +
      `<h4>ELL access</h4><p>Students say: “${H(t.idea)} | ${H(t.last)}”</p><h4>Tier 2-3 access</h4><p>${H(t.tier)}</p>` +
      `<h4>Watch for</h4><p>${H(t.no.replace(/^Writes/, 'Writing'))} Response: “${H(t.fix)}”</p>` +
      `<details class="gsupport"><summary>Concrete/visual access</summary><h5>Concrete (hands-on)</h5>${ol(hands)}${st('concrete', T.hands)}<h5>Visual</h5>${ol(draw)}${st('visual', T.see)}</details>` +
      (T.best.length ? `<div class="gbest" data-src="best" data-best="${A(T.best)}"></div>` : '');
  }
  // the Guide's lines (SAY, ASK, LOOK FOR) and Show me's written steps
  const lines3 = p => { const t = talk(p); return { say: t.intro, ask: t.ask, ok: answers(p).join('; '), no: t.no }; };
  function steps(p) {
    if (p.kit) { const t = p.talk, eq = p.eqs || []; return { goal: 'We find: ' + p.goal, steps: t.show.map(s => s[0]), why: t.why, say: [t.idea.replace(/\*/g, '').split(' / ')[0], ...eq.slice(0, 2).map(x => x + '.')], answer: (eq.length ? eq.join('; ') : answers(p).join('; ')) + '.',
      keep: t.show.map(s => Array.isArray(s[1]) && typeof s[1][0] === 'string' ? eqs(...s[1]) : s[1]) }; }
    const t = talk(p), ans = p.kind === 'plain' ? p.rows.map(eq) : p.kind === 'family' || p.kind === 'divfacts' || p.kind === 'use3' || p.kind === 'tenbig' || p.kind === 'facts3' ? p.rows.map(eq) : [eq(p.rows[0])];
    const keep = t.show.map(s => Array.isArray(s[1]) && typeof s[1][0] === 'string' ? eqs(...s[1]) : s[1]);
    return { goal: 'We find: ' + (p.kind === 'plain' ? p.rows.map(r => ask(r, '?')).join(' and ') : p.rows.length === 1 ? ask(p.rows[0], '?') : p.rows.map(r => ask(r, '?')).join(' and ')), steps: t.show.map(s => s[0]), why: t.why,
      say: [t.idea.replace(/\*/g, '').split(' / ')[0], ...ans.slice(0, 2).map(x => x + '.')], answer: ans.join('; ') + '.', keep };
  }
  // one line for the lists of problems ("Find the answers: 6 × 9 = 54; ...")
  const plainText = p => p.kit ? p.plain : p.rows.map(eq).join('; ');
  const CORE = { readKit, kit, finisher, kitName, KIT_OF, fmt, pick, uniq, boxHTML, eqs, levels, tokens, write, read, make, answers, dots, note, lines3, steps, talk, plainText, tableOf };
  if (typeof module !== 'undefined' && module.exports) { module.exports = CORE; KIT_OF.concat([[0, 'finish']]).forEach(k => { try { require('./newnums/' + k[1] + '.js')(CORE); } catch (e) { if (e.code !== 'MODULE_NOT_FOUND') throw e; } }); return; }
  if (window.AwsajNewNums) return;

  /* ================================================================ page */
  const L = window.LESSON || {}, GP = L.guideProblems || {}, GS = L.guideSlides || [];
  const HERE = (document.currentScript && document.currentScript.src) || '', DIR = HERE.slice(0, HERE.lastIndexOf('/') + 1);
  if (DIR) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = DIR + 'newnums.css'; document.head.appendChild(l); }
  const SLUG = (location.pathname.match(/\/lessons\/([^/]+)\//) || [])[1] || String(L.id || '').toLowerCase().replace(/_/g, '-');
  const ON = {};                                    // the problems with new numbers now: q -> { m, D, p, els, was, ... }
  const READ = new Map();                           // each problem, read once
  const P = () => window.AwsajPlayer, slidesOf = () => (P() || {}).slides || [];
  const inProblem = (host, sel) => [...host.querySelectorAll(sel)].filter(e => !e.closest('.pm, .answer, .talkf, .nnb') && !e.parentElement.closest('.frame, .prompt'));

  // the parts of the slide that hold the problem: its words, its number sentences, its picture
  function partsOf(m) {
    const at = m.slide; if (!at || !at.el || !/^(?:cell|slide)$/.test(at.kind)) return null;
    const el = at.el; if (el.querySelector('aw-why, aw-more, img, table, canvas, .choices, .cq, .sch')) return null;
    const pics = [...el.querySelectorAll('.pvis svg, .wvis svg, .cvis svg, .evis svg')].filter(x => !x.closest('.pm')), els = inProblem(el, at.kind === 'slide' ? '.prompt, .frame' : '.wtxt, .ctxt, .etxt, .frame');
    if (!els.length || pics.length > 1 || [...el.querySelectorAll('svg')].some(x => !x.closest('.pm, .bar, .talkf, .nnb') && x !== pics[0])) return null;
    const tag = el.querySelector(':scope .wtag'); return { el, els: tag && /\d/.test(tag.textContent) ? [tag, ...els] : els, tag, pic: pics[0] || null };
  }
  // for a kit: every piece of the problem as a block, as the lesson wrote it (without the player's own fitting)
  const SKIP = '.pm,.nnb,.answer,.talkf,.badge,.bar,.goal,.aval,.wansv,style,script,template,.ps-layer,.fbb,.rgw,.rgw-same,.rgw-p,.rgb,.psb';
  function blocksOf(el) {
    const o = [], go = e => { for (const c of e.children) { if (c.matches(SKIP)) continue; if (c.matches('.fillarea,.fillin')) go(c); else {
      const k = c.cloneNode(true); k.querySelectorAll('.mglue,.eqkeep,.fillglue').forEach(x => x.replaceWith(...x.childNodes)); k.querySelectorAll('[data-mg]').forEach(x => x.remove()); k.querySelectorAll('.mg-host').forEach(x => x.classList.remove('mg-host')); o.push({ el: c, tag: c.tagName.toLowerCase(), cls: c.className || '', html: k.innerHTML }); } } };
    go(el); return o;
  }
  function kitOf(m) {
    if (!m.slide || !m.slide.el || !/^(?:cell|slide)$/.test(m.slide.kind) || !KITS[kitName(m.type)]) return null;
    const bl = blocksOf(m.slide.el), g = GP[m.q] || {}, sec = m.slide.el.closest('section'), w4 = m.part === 'warm' && Array.isArray(L.warm4) && L.warm4[m.n];
    const D = readKit({ slug: SLUG, q: m.q, type: m.type, params: m.params, grade: (m.params || {}).grade || '', kind: m.slide.kind, blocks: bl.map(b => ({ tag: b.tag, cls: b.cls, html: b.html })), ans: ((sec.querySelector('.answer') || {}).innerHTML || ''), warm: w4 ? w4.a : undefined, note: g.html || '', intro: g.intro || '' });
    return D && { el: m.slide.el, bl, tag: null, pic: null, D };
  }
  // a cell's part name ("Check 5") and its slide
  // Show answer's own marks stand in the problem now: the old sign in its box, a ring, a number in a picture (magic.js, showpic.js)
  const MARKS = '[data-mg-on], [data-mg], .mg-a, .mg-pick, .mg-one, .mg-tok, .mg-circ, .mg-out, .mg-hid', marked = m => !!(m.slide && m.slide.el) && [...m.slide.el.querySelectorAll(MARKS)].some(x => !x.closest('.pm, .answer'));
  function readOf(m) {
    if (READ.has(m.q)) return READ.get(m.q);
    const now = marked(m);      // read with its answer in it: good for "is there an Easier?", never kept (go() reads it again without the answer)
    let X = null;
    try { const at = partsOf(m), D = at && read(at.els.map(e => e.innerHTML), SLUG, at.pic ? at.pic.outerHTML : ''); if (D) { X = Object.assign(at, { D, was: at.els.map(e => e.innerHTML), picWas: at.pic ? at.pic.outerHTML : '' }, levels(D)); X.lv0 = D.lv; } else { X = kitOf(m); if (X) { Object.assign(X, levels(X.D)); X.lv0 = X.D.lv; if (X.lo === X.hi && !make(X.D, X.lo)) X = null; } } } catch (e) { console.warn('newnums', m.q, e); }
    if (!now) READ.set(m.q, X); return X;
  }
  const can = m => !!m && !!m.slide && !L.paper && /^(?:warm|pre|prereq|ido|wedo|youdo|exit)$/.test(m.part) && !!readOf(m);
  // Easier and Harder: is there one from the numbers shown now?
  const has = (m, k) => { const X = readOf(m); if (!X) return false; const lv = ON[m.q] ? ON[m.q].p.lv : X.lv0; return k === 'easier' ? lv > X.lo : k === 'harder' ? lv < X.hi : true; };

  const slideAt = m => slidesOf().indexOf(m.slide.el.closest('section'));
  const cellAt = (m, i) => { const ps = [...slidesOf()[i].querySelectorAll('.w4grid > .wcell, .cgrid > .ccell, .egrid > .ecell')]; return ps.indexOf(m.slide.el); };
  // set something and remember how it was, so that the lesson's own problem comes back exactly
  function put(X, get, set, v) { const o = get(); X.undo.push(() => set(o)); set(v); }

  /* the answers slide that shows this problem again ("Warm-up answers", "Check answers", "You Do answers") */
  function answerBox(m, i) {
    const S = slidesOf(), sec = m.slide.el.closest('section').dataset.sec, badge = ((m.slide.el.querySelector(':scope > .badge') || {}).textContent || '').trim();
    if (/^Extra Practice/.test((GP[m.q] || {}).label || '')) return null;
    for (let k = i + 1; k < S.length && S[k].dataset.sec === sec; k++) {
      const c = [...S[k].querySelectorAll('.w4ans > .acell, .cgrid > .ccell, ol.ylist.ans > li')].filter(x => x.querySelector('.aval, .a')).find(x => ((x.querySelector('.badge') || {}).textContent || '').trim() === badge);
      if (c) return c;
    }
    return null;
  }
  const gqRe = label => new RegExp('(<div class="gq">\\s*<div class="gqh">' + label.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '</div>)[\\s\\S]*?(</div>\\s*(?=<div class="gq">|$))');

  function ink(m, X, bring) {
    const A = (P().inkApi || {}).strokes; if (!A) return;
    const i = slideAt(m), l = A.get(i) || [];
    if (bring) { if (X.ink) A.set(i, l.filter(s => !inside(m, i, s)).concat(X.ink)); X.ink = null; return; }
    const mine = l.filter(s => inside(m, i, s)); if (!X.first) { X.first = true; X.ink = mine; }
    if (mine.length) A.set(i, l.filter(s => !mine.includes(s)));
  }
  // a pen line belongs to a box when most of it is in the box; a one-problem slide has all of its own
  function inside(m, i, s) {
    if (m.slide.kind === 'slide') return true;
    const a = slidesOf()[i].getBoundingClientRect(), b = m.slide.el.getBoundingClientRect(); if (!a.width) return true;
    const k = 1600 / a.width, x0 = (b.left - a.left) * k, y0 = (b.top - a.top) * k, x1 = x0 + b.width * k, y1 = y0 + b.height * k;
    return s.p.filter(q => q[0] >= x0 && q[0] <= x1 && q[1] >= y0 && q[1] <= y1).length * 2 > s.p.length;
  }
  function hideAnswer(m) {
    const A = window.AwsajMagic && window.AwsajMagic.ans; if (!A) return;
    m.slide.el.querySelectorAll('[data-mg-on]').forEach(x => x.setAttribute('data-mg-rev', '1'));      // a box filled with Magic answer empties too
    try { if (m.slide.kind === 'slide') { if (A.shown() && slideAt(m) === P().nav.cur()) A.toggle(); A.cellHide(m.slide.el); } else {
      // an exit ticket with two problems: its answer line would tell the new answer already, so the whole ticket closes
      const sec = m.slide.el.closest('section'), line = sec && sec.querySelector(':scope > .answer'); if (line && !line.hidden) { line.hidden = true; A.cellHide(sec); }
      A.cellHide(m.slide.el); } } catch (e) { }
    // an exit ticket's or a slide's own answer line
    try { if (A.shown() && slideAt(m) === P().nav.cur() && m.slide.kind === 'slide') A.reset(); } catch (e) { }
    m.slide.el.querySelectorAll('.ansoff, .lpoff').forEach(x => x.classList.remove('ansoff', 'lpoff'));
  }
  // every place that keeps what it read of the problem reads it again
  function forget(m, i) {
    const S = window.AwsajSteps, it = S && S._item && S._item(m.q);
    if (it) { it.data = null; it.own = undefined; if (S.forget) S.forget(m.q); }
    if (window.AwsajCPA && window.AwsajCPA.forget) window.AwsajCPA.forget(i);
    if (window.AwsajGuide3 && window.AwsajGuide3.forget) window.AwsajGuide3.forget(m.q);
  }
  function draw(m) {
    const p = P(); try { p.refit(); } catch (e) { } try { p.renderGuide(); } catch (e) { } try { p.redraw(); } catch (e) { } try { p.answer.sync(); } catch (e) { }
    requestAnimationFrame(() => { try { p.refit(); } catch (e) { } });
    void m;
  }
  // back to the lesson's own problem
  function restore(m, quiet) {
    const X = ON[m.q]; if (!X) return;
    hideAnswer(m); closeSteps(m);
    X.undo.reverse().forEach(f => { try { f(); } catch (e) { console.warn('newnums', e); } });
    delete ON[m.q]; ink(m, X, true); forget(m, slideAt(m)); menu(m); strip(m);
    if (window.AwsajRegen && AwsajRegen.inSlide) AwsajRegen.inSlide(m, null);
    if (!quiet) draw(m);
  }
  function closeSteps(m) { try { const S = window.AwsajSteps, st = S && S.state && S.state(); if (st && (!st.problem || st.problem === m.q)) S.close(); } catch (e) { } }

  /* new numbers in the slide: level 'easier' | 'same' | 'harder' from the numbers shown now */
  function go(m, level) {
    // the answer goes first: read with the answer in it, the old sign came along with the new numbers (37 m > 73 m; Audit 3.0)
    if (!ON[m.q] && marked(m)) { if (!readOf(m)) return false; hideAnswer(m); }
    const R0 = readOf(m); if (!R0) return false;
    const now = ON[m.q], lv = Math.max(R0.lo, Math.min(R0.hi, (now ? now.p.lv : R0.lv0) + (level === 'easier' ? -1 : level === 'harder' ? 1 : 0)));
    const seen = m.nnSeen || (m.nnSeen = new Set([ownKey(R0.D)])); if (seen.size > 14) { seen.clear(); seen.add(ownKey(R0.D)); }
    if (now) seen.add(now.p.key);
    let p = make(R0.D, lv, seen); if (!p) return false;
    if (seen.has(p.key)) { seen.clear(); seen.add(now ? now.p.key : ownKey(R0.D)); p = make(R0.D, lv, seen); }
    const keepInk = now ? { ink: now.ink, first: now.first } : null;
    if (now) { const pen = now.ink; now.ink = null; restore(m, true); keepInk.ink = pen; } else { hideAnswer(m); closeSteps(m); }
    const X = ON[m.q] = Object.assign({ m, D: R0.D, p, level, undo: [] }, keepInk || {}), i = slideAt(m), D = R0.D, ans = answers(p), one = !p.kit && p.rows.filter(r => r.box !== 2 || p.kind !== 'plain').length < 2 && p.rows.length === 1;
    // 1. the slide
    let k = 0; const nb = p.kit ? p.blocks : null;       // a kit: each block's new HTML (nothing = it stays)
    if (nb) R0.bl.forEach((b, j) => { if (nb[j] != null) put(X, () => b.el.innerHTML, v => { b.el.innerHTML = v; }, nb[j]); });
    const fields = nb ? [] : D.toks.map(t => { const c = t.filter(q => q.t === 'n').length, h = write(t, p.vals.slice(k, k + c)); k += c; return h; });
    // two number sentences on a line stay two on a line, also when the bigger picture moves beside them
    const pairs = h => /&nbsp;&nbsp;/.test(h) && /<br\s*\/?>/.test(h) && D.pic ? h.split(/<br\s*\/?>/).map(l => '<span style="white-space:nowrap">' + l + '</span>').join('<br>') : h;
    if (!nb) R0.els.forEach((e, j) => put(X, () => e.innerHTML, v => { e.innerHTML = v; }, pairs(fields[j])));
    if (p.toMiss) {                                // "Divide by 9." does not fit [ ] ÷ 9 = 6
      const t = R0.tag || m.slide.el.querySelector('.prompt, .etxt'), say = 'Find the missing number' + (one ? '.' : 's.');
      if (t && t.matches('.prompt, .etxt')) put(X, () => t.innerHTML, v => { t.innerHTML = v; }, ((t.textContent.match(/^\s*[★☆]+/) || [''])[0].trim() + ' ' + say).trim());
      else if (t) put(X, () => t.innerHTML, v => { t.innerHTML = v; }, 'Missing number');
    }
    if (R0.pic && D.pic) { const box = R0.pic.parentElement; put(X, () => box.innerHTML, v => { box.innerHTML = v; }, D.pic(p)); }
    // 2. its answers: the slide's answer line, the answers slide
    const sec = m.slide.el.closest('section'), line = sec.querySelector(':scope .answer');
    if (line && m.slide.kind === 'slide') put(X, () => line.innerHTML, v => { line.innerHTML = v; }, 'Answer: ' + (p.answerHTML || ans.join('; ')));
    else if (line && lineParts(line, sec.querySelectorAll('.ecell, .ccell, .wcell').length)[cellAt(m, i)]) { const LP = line.querySelectorAll(':scope > .lp')[cellAt(m, i)]; put(X, () => LP.innerHTML, v => { LP.innerHTML = v; }, p.answerHTML || ans.join('; ')); }
    else if (line) { const c = cellAt(m, i), n = sec.querySelectorAll('.ecell, .ccell, .wcell').length, cut = h => { if (n === 1) return [h]; const b = h.split(/\s+\|\s+/); return b.length === n ? b : h.split(/\s+[|·]\s+/); }, bits = cut(line.innerHTML);
      if (bits.length === n && c >= 0) { const sep = /\s\|\s/.test(line.innerHTML) ? ' | ' : ' · ', own = bits[c]; X.undo.push(() => { const b = cut(line.innerHTML); b[c] = own; line.innerHTML = b.join(sep); }); bits[c] = (/^\s*Answers?:\s*/i.exec(own) || [''])[0] + (p.answerHTML || ans.join('; ')); line.innerHTML = bits.join(sep); } }
    const ab = answerBox(m, i);
    if (ab) {
      ab.classList.add('nn-ans'); X.undo.push(() => ab.classList.remove('nn-ans'));     // a longer sentence keeps its size beside its answer (player.js fillCell)
      if (nb) kitAnswers(X, R0, p, ab, ans); else {
      const t = ab.querySelector('.atxt, .ctxt, .q'), a = ab.querySelector('.aval, .a'), tk = t && tokens(t.innerHTML), off = D.nums.length - (tk ? tk.filter(q => q.t === 'n').length : 0);
      if (t) put(X, () => t.innerHTML, v => { t.innerHTML = v; }, off >= 0 && tk.some(q => q.t === 'n' && q.box) ? write(tk, p.vals.slice(off)) : fields.filter((f, j) => R0.els[j] !== R0.tag).join(' '));
      if (a) put(X, () => a.innerHTML, v => { a.innerHTML = v; }, (/^\s*=/.test(a.textContent) ? '= ' : '') + ans.join('; '));
      const pic = ab.querySelector('.avis svg, .cvis svg'); if (pic && D.pic) { const b = pic.parentElement; put(X, () => b.innerHTML, v => { b.innerHTML = v; }, D.pic(p)); } }
    }
    // 3. the Guide note, wherever the lesson keeps it
    const n = note(p), g = GP[m.q], t3 = talk(p);
    if (g) { put(X, () => g.html, v => { g.html = v; }, n); put(X, () => g.intro, v => { g.intro = v; }, t3.intro);
      if (m.slide.kind === 'slide') { put(X, () => GS[i], v => { GS[i] = v; }, n); if ((L.guideIntros || [])[i]) put(X, () => L.guideIntros[i], v => { L.guideIntros[i] = v; }, t3.intro); }
      const re = gqRe(g.label || '\u0000');
      GS.forEach((h, j) => { if (h && re.test(h)) { const own = re.exec(h)[0]; X.undo.push(() => { GS[j] = GS[j].replace(re, () => own); }); GS[j] = h.replace(re, (x, a, z) => a + n + z); } }); }
    // 4. the lists of problems (Contents, Feedback), Show me's own answer
    const toc = [].concat(...(((window.AwsajNav || {}).toc) || []).map(x => x.items || [])).filter(x => x.key === m.q); toc.forEach(x => put(X, () => x.text, v => { x.text = v; }, plainText(p)));
    const it = window.AwsajSteps && AwsajSteps._item && AwsajSteps._item(m.q); if (it && it.ans) put(X, () => it.ans, v => { it.ans = v; }, ans.join('; '));
    const w4 = m.slide.el.matches('.wcell') && Array.isArray(L.warm4) && L.warm4[cellAt(m, i)]; if (w4) put(X, () => w4.a, v => { w4.a = v; }, ans.join('; '));     // Show answer reads it (magic.js)
    const wl = m.slide.el.querySelector('.wansv'); if (wl) put(X, () => wl.innerHTML, v => { wl.innerHTML = v; }, p.answerHTML || ans.join('; '));     // the answer beside a box with no space to write in (warmans.js)
    // Talk first asks about the lesson's own numbers
    const tf = sec.querySelector(':scope > .talkf'); if (tf && m.slide.kind === 'slide') { put(X, () => sec.classList.contains('tfone'), v => { sec.classList.toggle('tfone', v); }, false); put(X, () => tf.style.display, v => { tf.style.display = v; }, 'none'); }
    // the sentence start of an "explain" problem gives the lesson's own reason (whystart.js)
    m.slide.el.querySelectorAll('aw-why').forEach(w => put(X, () => w.style.display, v => { w.style.display = v; }, 'none'));
    ink(m, X); forget(m, i); menu(m); strip(m);
    if (window.AwsajRegen && AwsajRegen.inSlide) AwsajRegen.inSlide(m, p);
    draw(m); return true;
  }
  // the parts of an exit ticket's answer line, one for each problem (as magic.js lineParts)
  function lineParts(line, n) {
    const p = [...line.querySelectorAll(':scope > .lp')]; if (p.length) return p.length === n ? p : [];
    const m = line.innerHTML.match(/^(\s*Answer:\s*)?([\s\S]*)$/), t = m[2].split(/(\s\|\s)/); if (n < 2 || t.length !== 2 * n - 1) return [];
    line.innerHTML = (m[1] || '') + t.map((x, i) => `<span class="${i % 2 ? 'lps' : 'lp'}">${x}</span>`).join(''); return [...line.querySelectorAll(':scope > .lp')];
  }
  // a kit's problem on the answers slide: the blocks that repeat the slide's get the slide's new ones; the rest as the kit says (p.ansBlocks)
  function kitAnswers(X, R0, p, ab, ans) {
    const flat = h => h.replace(/<[^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim(), used = new Set(), set = (b, h) => put(X, () => b.el.innerHTML, v => { b.el.innerHTML = v; }, h);
    const left = blocksOf(ab).filter(b => { const j = R0.bl.findIndex((x, i) => !used.has(i) && (x.html === b.html || flat(x.html) && flat(x.html) === flat(b.html) && /<svg/.test(x.html) === /<svg/.test(b.html))); if (j < 0) return true; used.add(j); if (p.blocks[j] != null) set(b, p.blocks[j]); return false; });
    left.forEach((b, i) => {
      if (p.ansBlocks && p.ansBlocks[i] != null) return set(b, p.ansBlocks[i]);
      const j = R0.bl.findIndex((x, k) => !used.has(k) && /<svg/.test(x.html) === /<svg/.test(b.html) && !/wtag/.test(x.cls)); if (j < 0) return;
      used.add(j); if (p.blocks[j] != null) set(b, p.blocks[j]);
      if (!/<svg/.test(b.html)) R0.bl.forEach((x, k) => { if (!used.has(k) && !/<svg/.test(x.html) && !/wtag/.test(x.cls)) { used.add(k); const h = p.blocks[k] != null ? p.blocks[k] : x.html; b.el.innerHTML += ' ' + h; } });
    });
    const a = ab.querySelector('.aval, .a'); if (a) put(X, () => a.innerHTML, v => { a.innerHTML = v; }, (/^\s*=/.test(a.textContent) ? '= ' : '') + (p.answerHTML || ans.join('; ')));
  }
  // what Show answer fills in on a changed slide, or on an exit ticket with one problem (magic.js, showpic.js): the kit's own marks, or none
  function marks(sec) { const X = Object.values(ON).find(x => x.p.kit && (x.m.slide.kind === 'slide' ? x.m.slide.el === sec : x.m.slide.el.closest('section') === sec && sec.querySelectorAll('.wcell, .ccell, .ecell').length === 1)); return X && X.p.marks ? Object.assign({ nn: true }, X.p.marks) : null; }
  // the kits this lesson needs, before its buttons are made (regenbtns.js)
  function load(list) {
    const want = uniq(list.filter(m => /^(?:warm|pre|prereq|ido|wedo|youdo|exit)$/.test(m.part)).map(m => kitName(m.type)).filter(k => k && !KITS[k]));
    if (want.length && !FIN) want.unshift('finish');
    return DIR && !L.paper ? Promise.all(want.map(k => new Promise(done => { const s = document.createElement('script'); s.src = DIR + 'newnums/' + k + '.js'; s.onload = () => Promise.resolve((KITS[k] || {}).ready).then(done); s.onerror = done; document.head.appendChild(s); }))).then(() => Promise.all(want.map(k => KITS[k] && KITS[k].load && KITS[k].load(DIR)))) : Promise.resolve();      // geometry brings its makers
  }
  const ownKey = D => D.K ? D.key || 'own' : D.kind === 'plain' ? D.rows.map(r => r.v.join(r.op)).join('|') : D.v.a + '|' + D.v.b;

  /* the strip under a changed problem: what it is, and the way back. A box has room for the way back only */
  const LEVEL = { easier: 'Easier', same: 'Same', harder: 'Harder' };
  function strip(m) {
    const el = m.slide.el, X = ON[m.q]; let b = el.querySelector(':scope > .nnb'); el.classList.toggle('nn-on', !!X);
    if (!X) { if (b) { if (b._mo) b._mo.disconnect(); b.remove(); } return; }
    if (!b) { b = document.createElement('div'); b.className = 'nnb nnb-' + m.slide.kind; b.setAttribute('role', 'group'); b.setAttribute('aria-label', 'New numbers'); el.appendChild(b);
      ['pointerdown', 'mousedown', 'touchstart', 'pointerup'].forEach(t => b.addEventListener(t, e => e.stopPropagation(), { passive: true }));
      b.addEventListener('click', e => { e.stopPropagation(); e.preventDefault(); const x = e.target.closest('[data-nn]'); if (!x) return; if (x.dataset.nn === 'first') restore(m); else go(m, x.dataset.nn); });
      const pm = el.querySelector(':scope > .pm'), size = () => { const v = pm && pm.style.getPropertyValue('--pmu') || '1', was = el.style.getPropertyValue('--nnu'); if (v === was) return; el.style.setProperty('--nnu', v); if (was && ON[m.q]) draw(m); }; size();     // a new zoom: the problem makes room for the strip again
      if (pm) { b._mo = new MutationObserver(size); b._mo.observe(pm, { attributes: true, attributeFilter: ['style'] }); } }
    const btn = (k, w, t) => `<button type="button" data-nn="${k}" title="${t}">${w}</button>`;
    b.innerHTML = m.slide.kind === 'cell' ? btn('first', '\u2039 First problem', "Back to the lesson's own problem")
      : `<span class="nnb-t">New numbers \u00b7 ${LEVEL[X.level]}</span>` + btn('first', '\u2039 First problem', "Back to the lesson's own problem") + (has(m, 'easier') ? btn('easier', 'Easier', 'Easier numbers') : '') + btn('same', 'Same', 'New numbers, the same level') + (has(m, 'harder') ? btn('harder', 'Harder', 'Harder numbers') : '');
  }
  // the + menu of the problem: Easier and Harder only when there is one
  function menu(m) { const el = m.cl; if (!el) return; ['easier', 'harder'].forEach(k => { const b = el.querySelector(`:scope > .pm-g > [data-pm="${k}"]`); if (b) b.style.display = has(m, k) ? '' : 'none'; }); }

  /* the Guide's lines for the slide on screen (guide3.js lines()): k = the picked problem on a slide with several, or -1.
     null = the lesson's own lines */
  function line(k, multi) {
    const p = P(), i = p.nav.cur(), sec = p.slides[i], here = Object.values(ON).filter(X => slideAt(X.m) === i || (X.m.slide.el.closest('section').dataset.sec === sec.dataset.sec && answerBox(X.m, slideAt(X.m)) && sec.contains(answerBox(X.m, slideAt(X.m)))));
    if (!here.length) return null; here.sort((x, y) => x.m.n - y.m.n);
    const cells = p.probs ? p.probs() : [], own = X => { const a = answerBox(X.m, slideAt(X.m)); return cells.findIndex(c => c === X.m.slide.el || c === a); };
    if (!multi || here[0].m.slide.kind === 'slide' && slideAt(here[0].m) === i) return lines3(here[0].p);
    if (k >= 0) { const X = here.find(x => own(x) === k); return X ? lines3(X.p) : null; }
    const f = lines3(here[0].p);                   // the whole slide: its list of answers with the new ones in place
    return { ask: f.ask, no: f.no, parts: here.map(X => ({ n: ((X.m.slide.el.querySelector(':scope > .badge') || {}).textContent || '').trim(), ok: answers(X.p).join('; ') })) };
  }
  const changed = q => q ? !!ON[q] : Object.keys(ON);
  window.AwsajNewNums = Object.assign({}, { core: CORE }, { can, has, go, restore: q => { const X = ON[typeof q === 'string' ? q : q.q]; if (X) restore(X.m); }, line, load, marks, changed, changedHere: () => { const i = P().nav.cur(); return Object.values(ON).some(X => X.m.slide.kind === 'slide' && slideAt(X.m) === i); },
    write: q => ON[q] ? steps(ON[q].p) : null, problem: q => ON[q] ? ON[q].p : null, level: m => { const X = readOf(m); return X && { lv: ON[m.q] ? ON[m.q].p.lv : X.lv0, lo: X.lo, hi: X.hi, kind: X.D.kind }; } });
})();
