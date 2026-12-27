/* New numbers in the slide: written methods (kit for newnums.js; read README.md first). Add, subtract, multiply and divide with bigger
   numbers: as a number sentence, in a column picture, as short or long division, and the pictures of 2 steps and of the area model.
   How hard a sum is = [digits, exchanges]: gen() makes numbers for a class, ladder() lists the classes under and over the lesson's own. */
(function (reg) { if (typeof module !== 'undefined' && module.exports) module.exports = reg; else reg(window.AwsajNewNums.core); })(function (C) {
  'use strict';
  const { fmt, tokens, boxHTML, pick } = C, len = n => String(n).length, dig = n => String(n).split('').reverse().map(Number), rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  const PL = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands', 'millions'], cap = s => s[0].toUpperCase() + s.slice(1);
  const place = (k, n) => n === 1 ? PL[k].slice(0, -1) : PL[k], HEAD = ['O', 'T', 'H', 'Th', 'TTh', 'HTh', 'M'], HCOL = ['#f8cfca', '#fdeebd', '#d6ecd0', '#d3e3f8', '#e6dcf3', '#f3e0cf', '#eee'];
  const flat = h => h.replace(/<[^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/\s+/g, ' ').trim(), num = s => +String(s).replace(/,/g, '');
  // a digit box as the lesson writes it: with a comma place in a number of 1,000 or more
  const box = (t, v) => { const h = boxHTML(t, v); let k = String(v).length; return v > 999 && /\bjbox\b/.test(t.open) ? h.replace(/<span class="jd">/g, m => { const c = k % 3 === 0 && k < String(v).length ? '<span class="js" data-c=","></span>' : ''; k--; return c + m; }) : h; };
  const zeros = n => n ? /0*$/.exec(String(n))[0].length : 0, val = (op, a, b) => op === '+' ? a + b : op === '−' ? a - b : op === '×' ? a * b : Math.floor(a / b);

  /* ---------------------------------------------------------------- the columns of a sum */
  // add: [{ x, y, c (carried in), s }] from the ones up; the last one can be a carried 1 only
  function addCols(a, b) { const A = dig(a), B = dig(b), o = []; let c = 0; for (let i = 0; i < Math.max(A.length, B.length); i++) { const s = (A[i] || 0) + (B[i] || 0) + c; o.push({ x: A[i], y: B[i], c, s, up: s > 9 ? 1 : 0 }); c = s > 9 ? 1 : 0; } return o; }
  // subtract: the top digits after every exchange (as the written method does it), and where an exchange went across a 0
  function subCols(a, b) {
    const T = dig(a), B = dig(b), o = []; for (let i = 0; i < T.length; i++) { const y = B[i] || 0, was = T[i]; let ex = 0, across = 0;
      if (was < y) { let j = i + 1; while (T[j] === 0) { T[j] = 9; j++; across++; } T[j]--; ex = 1; } o.push({ x: was, y: B[i], t: was + (ex ? 10 : 0), ex, across, d: was + (ex ? 10 : 0) - y }); }
    return { cols: o, top: T };
  }
  function mulCols(a, b) { let c = 0; return dig(a).map(x => { const p = x * b, s = p + c, r = { x, p, c, s, up: Math.floor(s / 10) }; c = r.up; return r; }); }
  function divCols(a, b) { let r = 0; const D = String(a).split('').map(Number); return D.map((x, i) => { const t = r * 10 + x, q = Math.floor(t / b), k = D.length - 1 - i, o = { x, t, q, r: t - q * b, k, first: i === 0 }; r = o.r; return o; }); }

  /* ---------------------------------------------------------------- the class of a sum: { t: kind, n: digits, e: exchanges }
     kinds: 's' small facts, 'c' columns, 'f' a times or divide fact with zeros (or a remainder), 'L' a 2-digit divisor */
  function classOf(q) {
    const { op, a, b } = q;
    if (op === '+' || op === '−') {
      const u = Math.min(zeros(a), zeros(b)), x = a / 10 ** u, y = b / 10 ** u;
      if (op === '+' ? x <= 10 && y <= 10 : x <= 20 && y <= 10) { const top = op === '+' ? x + y : x; return { t: 's', n: 1, e: top <= 5 ? 0 : top <= 10 ? 1 : 2, u }; }
      if (op === '+') { const c = addCols(x, y); return { t: 'c', n: Math.max(len(x), len(y)), m: Math.min(len(x), len(y)), e: Math.min(3, c.filter(z => z.up).length), u, zb: zeros(y), za: zeros(x) }; }
      const c = subCols(x, y).cols, ex = c.filter(z => z.ex).length + c.reduce((s, z) => s + z.across, 0); return { t: 'c', n: len(x), m: len(y), e: c.some(z => z.across) ? 3 : Math.min(2, ex), u, zb: zeros(y), za: zeros(x) };
    }
    if (op === '×') {
      const za = zeros(a), zb = zeros(b), x = a / 10 ** za, y = b / 10 ** zb, hi = Math.max(x, y), lo = Math.min(x, y); if (lo < 2) return null;
      if (hi < 10) return { t: 'f', n: 1, e: hi <= 5 && lo <= 5 ? 0 : lo <= 5 ? 1 : 2, za, zb };
      if (lo > 9 && len(lo) > 2) return null;
      if (lo < 10) { const c = mulCols(hi, lo); return { t: 'c', n: len(hi), m: 1, e: Math.min(2, c.slice(0, -1).filter(z => z.up).length), za, zb }; }
      if (za || zb) { if (za && zb) return null; }
      const L = dig(lo); return { t: 'c', n: len(hi), m: 2, e: L.filter(d => mulCols(hi, d).slice(0, -1).some(z => z.up)).length, za: 0, zb: 0 };
    }
    const r = a % b, zq = !r ? Math.min(zeros(a), zeros(a / b)) : 0, x = a / 10 ** zq;
    if (b > 9) { if (len(b) > 2 || b % 10 === 0) return null; return { t: 'L', n: len(a), e: b < 16 ? 0 : b < 40 ? 1 : 2, r: r > 0 }; }
    if (b < 2) return null;
    if (x / b < 11 && (zq || a / b < 11)) return { t: 'f', n: 1, e: b <= 5 && x / b <= 5 ? 0 : b <= 5 ? 1 : 2, zq, r: r > 0 };
    const c = divCols(a, b), Q = String(Math.floor(a / b)); return { t: 'c', n: len(a), e: /\d0\d/.test(Q) || Q.length > 2 && /0$/.test(Q) && r ? 3 : Math.min(2, c.slice(0, -1).filter(z => z.r).length), r: r > 0, first: c[0].q === 0 };
  }
  const score = (k, op) => k.n + .2 * k.e + (k.t === 'L' ? .05 : 0) + (op ? 0 : 0);
  const sameClass = (x, y) => x && x.t === y.t && x.n === y.n && x.e === y.e && !!x.r === !!y.r;

  // new numbers of a class, in the shape of the lesson's own (which one is longer, the zeros at the end); null = none found
  function gen(q, k, ok, tries) {
    const { op } = q, own = q.k; let a, b;
    for (let i = 0; i < (tries || 400); i++) {
      if (op === '+' || op === '−') {
        const p = 10 ** own.u;
        if (k.t === 's') { if (op === '+') { a = rnd(1, 9); b = rnd(1, 9); } else { a = rnd(k.e ? k.e > 1 ? 11 : 6 : 2, k.e ? k.e > 1 ? 18 : 10 : 5); b = rnd(1, Math.min(9, a - 1)); if (k.e > 1 && a - b > 9) continue; } }
        else {
          const m = own.t === 's' ? (k.n > 2 ? k.n - 1 : 1) : own.m === own.n ? k.n : Math.min(own.m, k.n), swap = op === '+' && len(q.a / p) < len(q.b / p), same = sameClass(k, own);
          const round = op === '−' && own.t === 'c' && own.za >= own.n - 1 && k.e === 3;
          a = rnd(10 ** (k.n - 1), 10 ** k.n - 1); b = rnd(10 ** (m - 1), 10 ** m - 1);
          if (swap) [a, b] = [b, a];
          if (round) a = rnd(1, own.n > 3 && q.a / p === 10 ** (own.n - 1) ? 1 : 9) * 10 ** (k.n - 1);
          else if (own.za && op === '+' || own.za && same) { const z = 10 ** Math.min(own.za, len(a) - 1); a = Math.floor(a / z) * z; }
          if (own.zb) { const z = 10 ** Math.min(own.zb, len(b) - 1); b = Math.floor(b / z) * z; }
          if (!own.za && op === '+' && !(a % 10) || !own.zb && !(b % 10) || op === '−' && (a - b < (k.n === 2 ? 2 : 10 ** (k.n - 2)) || b < 2 || len((q.a - q.b) / p) === own.n && own.t === 'c' && len(a - b) < k.n)) continue;
          if (op === '+' && len(a + b) > k.n && !(k.e >= Math.min(3, k.n)) && !(own.t === 'c' && len(q.r / p) > own.n)) continue;
        }
        a *= p; b *= p;
      } else if (op === '×') {
        const big = q.a / 10 ** own.za >= q.b / 10 ** own.zb; let x, y;
        if (k.t === 'f') { x = rnd(2, 9); y = rnd(2, 9); if (k.e === 0 && Math.random() < .5 && x > 5) continue; }
        else { x = rnd(10 ** (k.n - 1) + 1, 10 ** k.n - 1); y = k.m === 2 ? rnd(11, 99) : rnd(2, 9); if (x % 10 === 0 || y % 10 === 0 || k.m === 2 && (k.e === 0 && /[5-9]/.test(String(y)) || k.n === 2 && y > x || y < 12 || y % 10 === 1 && q.b % 10 !== 1) || x === 11) continue; }
        [a, b] = big ? [x, y] : [y, x]; a *= 10 ** own.za; b *= 10 ** own.zb;
      } else {
        const p = 10 ** (own.zq || 0);
        if (k.t === 'f') { b = rnd(2, 9); const z = rnd(2, 10); a = b * z * p; if (own.r) a += rnd(1, b - 1); }
        else if (k.t === 'L') { b = k.e === 0 ? rnd(11, 15) : k.e === 1 ? rnd(16, 39) : rnd(41, 98); if (b % 10 === 0) continue; const z = rnd(Math.ceil(10 ** (k.n - 1) / b), Math.floor((10 ** k.n - 1) / b)); if (z < 11) continue; a = b * z + (own.r ? rnd(1, b - 1) : 0); }
        else { b = rnd(2, 9); const z = rnd(Math.max(11, Math.ceil(10 ** (k.n - 1) / b)), Math.floor((10 ** k.n - 1) / b)); a = b * z + (own.r ? rnd(1, b - 1) : 0); if (own.t === 'c' && !own.first && !q.free && divCols(a, b)[0].q === 0) continue; }
      }
      const n = { op, a, b }, kk = classOf(n); if (!kk || !(kk.t === k.t && kk.n === k.n && kk.e === k.e && !!kk.r === !!k.r)) continue;
      if (op === '×' && k.t === 'c' && kk.m !== k.m) continue;
      if (a === b || a === q.a && b === q.b || op === '−' && a === 2 * b && k.t !== 's') continue;
      n.r = val(op, a, b); if (op === '÷') n.rem = a % b; n.k = kk; if (ok && !ok(n)) continue; return n;
    }
    return null;
  }
  const CAP = { '+': [1, 2, 3, 4, 6, 7], '−': [1, 2, 3, 4, 6, 7], '×': [0, 2, 2, 3, 4, 4], '÷': [0, 2, 2, 3, 4, 5] };
  // the classes under and over a sum's own, easy to hard; fix = the lesson's words name the digits (they stay)
  function ladder(q, G, ok, fix) {
    const k = q.k, op = q.op, two = k.m === 2 && op === '×', capN = Math.max(k.n, two ? (G < 5 ? 3 : 4) : k.t === 'L' ? 4 : (CAP[op][G] || 2)), top = op === '+' ? Math.min(3, k.n) : op === '−' || op === '÷' && k.t === 'c' ? 3 : 2, L = [], mk = (t, n, e) => ({ t, n, e, r: k.r, m: two ? 2 : 1 });
    if (k.t === 's') { for (let e = 0; e < (G ? 3 : 2); e++) L.push(mk('s', 1, e)); if (G > 1 || k.u && G) L.push(mk('c', 2, 0), mk('c', 2, 1)); }
    else if (k.t === 'f') { for (let e = 0; e < 3; e++) L.push(mk('f', 1, e)); if (G > 3) L.push(mk('c', 2, 0), mk('c', 2, 1)); else if (op === '×' && G > 2 && k.za + k.zb < 2) L.push(mk('c', 2, 0)); }
    else if (k.t === 'L') { for (let n = Math.max(3, k.n - 1); n <= Math.min(capN, k.n + 1); n++) for (let e = 0; e < 3; e++) if (n === k.n || n < k.n && e === 0 || n > k.n && e >= k.e && e > 0) L.push(mk('L', n, e)); }
    else {
      if (k.n > 2) L.push(mk('c', k.n - 1, 0)); else if (op !== '÷' && !two && (k.za || k.zb || k.m === 1 && op !== '×') && G < 4) L.push(mk(op === '×' ? 'f' : 's', 1, op === '×' ? 1 : 1));
      for (let e = 0; e <= top; e++) L.push(mk('c', k.n, e));
      if (k.n < capN) for (let e = Math.max(2, k.e); e <= top; e++) L.push(mk('c', k.n + 1, e));
    }
    const out = L.filter(x => sameClass(x, k) || !(fix && x.n !== k.n) && gen(q, x, ok, 700)), at = out.findIndex(x => sameClass(x, k)); return at < 0 ? null : { list: out, at };
  }

  /* ---------------------------------------------------------------- the words of the problem: what may be there, and what it asks of the numbers.
     @ = the whole sum, # = one of its numbers */
  const some = f => q => f(q), ex = (lo, hi) => q => { const n = exch(q); return n >= lo && n <= hi; };
  const exch = q => q.op === '+' ? addCols(q.a, q.b).filter(z => z.up).length : q.op === '−' ? (S => S.filter(z => z.ex).length + S.reduce((s, z) => s + z.across, 0))(subCols(q.a, q.b).cols) : q.op === '×' ? mulCols(Math.max(q.a, q.b), Math.min(q.a, q.b)).slice(0, -1).filter(z => z.up).length : divCols(q.a, q.b).filter(z => z.r).length;
  const PH = [
    [/^(?:(?:work out|find|add|subtract|multiply|divide|calculate)(?: @)?|@|complete|work it out|find the (?:sum|difference|total|product|answers?)|write the answers?(?: under the line)?|solve in columns|solve|use a fact you know|line up the ones first|add or subtract|subtract the ones|find it|write the answer)$/i],
    [/^(?:line up the (?:digits|columns|ones)|ones first|start with the ones|(?:add|subtract|multiply|divide)? ?in columns|write it in columns|say the stem for each column|check each column|use (?:the )?(?:short|long|column) (?:method|division|multiplication)|use (?:the )?columns?|show your work|write the remainder|then complete|(?:work out|find) @ (?:in columns|with the short method|in the column method|using short division))$/i],
    [/^complete the (?:column|short|long) (?:addition|subtraction|multiplication|division|method)$/i], [/^find the difference between [\d,]+ and [\d,]+$/i, q => q.op === '−'],
    [/^(?:exchange when a column has 10 or more|show the exchange)$/i, ex(1, 9)], [/^no exchange$/i, ex(0, 0)], [/^is there an exchange$/i], [/^(?:there is a 0|exchange across it)$/i, q => q.k.e === 3],
    [/^there are no tens$/i, q => Math.floor(q.a / 10) % 10 === 0 && q.a % 10 > 0 && q.a % 10 < q.b % 10 && q.a > 100], [/^there are no tens and no ones$/i, q => q.a % 100 === 0], [/^there are 0 ones$/i, q => q.a % 10 === 0 && q.a % 100 > 0 && q.b % 10 > 0],
    [/^(?:use the )?multiples of [\d,]+$/i, q => q.op === '÷'], [/^\d+(?: ?, ?\d+){2,}$/, q => q.op === '÷'], [/^use long division$/i, q => q.op === '÷'],
    [/^keep the 0 in the ones$/i, q => q.a % 10 === 0], [/^r$/i, q => q.op === '÷']
  ];
  const TAG = /^(?:add|subtract|multiply|divide|addition|subtraction|multiplication|division|short division|long division|short multiplication|column (?:addition|subtraction|multiplication|method)|(?:add|subtract)(?:ion)? and subtract(?:ion)?|add or subtract|multiply (?:by )?(?:10s|tens)|multiply and divide|times|(?:add|subtract) in columns|(?:divide|multiply) (?:in columns|by a 1-digit number|by 1 digit)|division (?:facts|with remainders)|divide with remainders|remainders|mental math)$/i;
  const NTAG = /^(?:(?:add|subtract|addition|subtraction)(?: and subtract)? ?\(?(\d)-digit(?: numbers?)?\)?|(?:multiply|divide|multiplication|division) ?\(?(\d)-digit(?: numbers?)? (?:by|×|÷) (\d)-digits?(?: numbers?)?\)?)$/i;

  // the sums of a piece of text: { rows, tok, use (what each number of it is), words } or null
  function textOf(html) {
    const tok = tokens(html), seq = tok.map((t, i) => ({ t, i })).filter(x => x.t.t !== 'h'), use = {}, rows = [], gap = (i, j) => flat(tok.slice(i + 1, j).filter(t => t.t === 'h').map(t => t.raw).join(''));
    let i = 0; const parts = []; let last = -1; const words = to => { parts.push(flat(tok.slice(last + 1, to).map(t => t.t === 'h' ? t.raw : ' ' + t.raw + ' ').join(''))); };
    while (i < seq.length) {
      const [x, o, y, e, z, z2] = seq.slice(i, i + 6);
      if (x.t.t === 'n' && o && o.t.t === 'o' && /[+−×÷]/.test(o.t.v) && y && y.t.t === 'n' && !gap(x.i, y.i)) {
        if (x.t.box || y.t.box) return null; const q = { op: o.t.v, a: x.t.v, b: y.t.v }; if (![q.a, q.b].every(Number.isInteger) || !q.b) return null; q.r = val(q.op, q.a, q.b); if (q.op === '÷') q.rem = q.a % q.b; let n = 3, end = y.i;
        if (e && e.t.v === '=' && !gap(y.i, e.i)) {
          const joint = z && z.t.box && /^\d+ r \d+$/.test(flat(z.t.raw).replace(/ (?=\d)/g, (m, k, s) => /r\s*$/.test(s.slice(0, k)) ? ' ' : ''));
          if (!z || z.t.t !== 'n' || !z.t.box || gap(e.i, z.i) || joint) { if (z && z.t.t === 'n' && !gap(e.i, z.i) && !joint) return null; if (joint) return null; use[e.i] = 1; q.open = true; n = 4; end = e.i; }
          else { if (z.t.v !== null && z.t.v !== q.r) return null; q.box = true; n = 5; end = z.i; use[z.i] = 'r';
            if (z2 && z2.t.box && gap(z.i, z2.i) === 'r') { if (q.op !== '÷' || z2.t.v !== null && z2.t.v !== q.rem) return null; use[z2.i] = 'rem'; q.boxR = true; n = 6; end = z2.i; } else if (q.rem) return null; }
        }
        use[x.i] = 'a'; use[y.i] = 'b'; const k = rows.findIndex(w => w.op === q.op && w.a === q.a && w.b === q.b), at = k < 0 ? rows.push(q) - 1 : k; if (k >= 0) { ['box', 'boxR', 'open'].forEach(f => { if (q[f]) rows[k][f] = true; }); }
        [x, y, z, z2].forEach(w => { if (w && use[w.i] && typeof use[w.i] === 'string') use[w.i] = [at, use[w.i]]; });
        words(x.i); parts.push('@'); last = end; i += n;
      } else if (x.t.t === 'n' && !x.t.box) { use[x.i] = [-1, x.t.v]; i++; } else return null;
    }
    words(tok.length); return { rows, tok, use, words: parts.join(' ').replace(/[★☆]/g, ' ').replace(/\s+/g, ' ').trim() };
  }
  const writeText = (T, N) => T.tok.map((t, i) => { const u = T.use[i]; if (t.t !== 'n' || !u) return t.raw; const v = u[1][0] === 'm' ? N[u[0]].b * +u[1].slice(1) : N[u[0]][u[1]]; return t.box ? box(t, v) : fmt(v); }).join('');
  // every sentence is one of PH; gives its rules, or null
  function phrases(w) {
    const S = w.replace(/^@(?: @)*$/, '').split(/[.?!:;]+/).map(s => s.trim()).filter(Boolean), out = [];
    for (const s of S) { const p = PH.find(x => x[0].test(s)); if (!p) { if (/^(?:@ ?)+$/.test(s)) continue; return null; } if (p[1]) out.push(p[1]); }
    return out;
  }

  /* ---------------------------------------------------------------- the column pictures: digits on a grid of columns, one row for each number,
     the answer boxes in rows below; short and long division with the divisor on the left */
  const at = (t, k) => { const m = new RegExp('\\s' + k + '="([^"]*)"').exec(t); return m ? m[1] : null; }, set = (t, k, v) => t.replace(new RegExp('(\\s' + k + '=")[^"]*'), (m, a) => a + v);
  const r1 = n => String(+n.toFixed(2)), mode = a => a.slice().sort((x, y) => a.filter(z => z === y).length - a.filter(z => z === x).length)[0];
  function gridOf(svg) {
    const open = /^<svg[^>]*>/.exec(svg), body = svg.slice(open[0].length).replace(/<\/svg>\s*$/, ''), E = []; let i = 0; const re = /<(rect|text|line|path)\b([^>]*?)(?:\/>|>([^<]*)<\/\1>)/g; let m;
    while ((m = re.exec(body))) { if (body.slice(i, m.index).trim()) return null; i = re.lastIndex; const e = { tag: m[1], raw: m[0], s: m[3] || '' }; if (m[1] === 'text') Object.assign(e, { x: +at(m[0], 'x'), y: +at(m[0], 'y'), f: +at(m[0], 'font-size'), fill: at(m[0], 'fill') || '#222', s: m[3].trim() }); if (m[1] === 'rect') Object.assign(e, { x: +at(m[0], 'x'), y: +at(m[0], 'y'), w: +at(m[0], 'width'), h: +at(m[0], 'height'), rx: +at(m[0], 'rx') || 0 }); E.push(e); }
    if (body.slice(i).trim()) return null;
    const vb = (at(open[0], 'viewBox') || '').split(/\s+/).map(Number); if (vb.length !== 4) return null;
    const T = E.filter(e => e.tag === 'text' && e.s), head = T.filter(e => HEAD.includes(e.s)), D = T.filter(e => /^[\d,]+$/.test(e.s)), op = T.filter(e => /^[+−×]$/.test(e.s)), eqs = T.filter(e => e.s === '='), rr = T.filter(e => e.s === 'r'), lab = T.filter(e => /^[\d,]+ × [\d,]+$/.test(e.s));
    if (T.length !== head.length + D.length + op.length + rr.length + lab.length || eqs.length || !D.length) return null;
    const F = Math.max(...D.map(e => e.f)), big = D.filter(e => e.f === F && /^#?(222|222222)?$/.test(e.fill.replace('#', '')) || e.f === F && e.fill === '#222'), marks = D.filter(e => !big.includes(e)); if (!big.length) return null;
    const boxes = E.filter(e => e.tag === 'rect' && e.rx), path = E.filter(e => e.tag === 'path'), lines = E.filter(e => e.tag === 'line'), cells = E.filter(e => e.tag === 'rect' && !e.rx);
    const ys = [...new Set(big.map(e => e.y))].sort((a, b) => a - b), g = { open: open[0], vb, E, head, big, marks, boxes, path, lines, cells, op: op[0], rr: rr[0], lab, F, ys };
    if (path.length) return path.length === 1 && ys.length === 1 && !op.length && !lab.length && !marks.length ? divGrid(g) : null;
    if (op.length !== 1 || ys.length !== 2 || rr.length) return null;
    const whole = big.some(e => len(num(e.s)) > 1); g.whole = whole; if (whole && (big.length !== 2 || boxes.length !== 1 || head.length)) return null;
    // where the columns are
    let X = whole ? [big[0].x] : [...new Set((head.length ? head.map(e => e.x) : big.map(e => e.x)))].sort((a, b) => a - b); if (whole && at(big[0].raw, 'text-anchor') !== at(big[1].raw, 'text-anchor')) return null;
    if (!whole && !head.length && X.length > 1 && X.some((x, i) => i > 1 && Math.abs(x - X[i - 1] - X[1] + X[0]) > 1)) return null;
    g.X = X; g.cw = X.length > 1 ? X[1] - X[0] : 0; const col = x => X.findIndex(q => Math.abs(q - x) < 1.5);
    const rows = ys.map(y => big.filter(e => e.y === y).sort((a, b) => a.x - b.x)); if (!whole && rows.some(r => { const c = r.map(e => col(e.x)); return c.some((v, i) => v < 0 || v !== X.length - r.length + i); })) return null;
    g.top = num(rows[0].map(e => e.s).join('')); g.bot = num(rows[1].map(e => e.s).join('')); if (rows.some(r => len(num(r.map(e => e.s).join(''))) !== r.map(e => e.s).join('').replace(/,/g, '').length)) return null;
    // the answer boxes, row by row (none: the class writes on the paper)
    g.by = [...new Set(boxes.map(e => e.y))].sort((a, b) => a - b); g.brow = g.by.map(y => boxes.filter(e => e.y === y).sort((a, b) => a.x - b.x)); if (g.brow.length !== 0 && g.brow.length !== 1 && g.brow.length !== 3 || g.by.some(y => y < ys[1])) return null;
    g.one = g.brow.length === 1 && boxes.length === 1; if (!g.one && g.brow.some(r => r.some((e, i) => col(e.x + e.w / 2) !== X.length - r.length + i))) return null;
    if (g.one && !whole && X.length > 2) return null;
    return g;
  }
  function divGrid(g) {
    const px = [...at(g.path[0].raw, 'd').matchAll(/[ML] ?(-?[\d.]+)/g)].map(m => +m[1])[0], r = g.big.slice().sort((a, b) => a.x - b.x), L = r.filter(e => e.x < px), R = r.filter(e => e.x > px); if (!L.length || !R.length || L.length > 2 || r.some(e => e.s.length > 1)) return null;
    const cw = R.length > 1 ? R[1].x - R[0].x : g.cells[0].w; if (R.some((e, i) => i && Math.abs(e.x - R[i - 1].x - cw) > 1) || g.head.length && (g.head.length !== R.length || g.head.some((h, i) => Math.abs(h.x - R[i].x) > 8))) return null;
    const cell = g.cells.find(c => Math.abs(c.x + c.w / 2 - R[0].x) < 8 && R[0].y > c.y && R[0].y < c.y + c.h); if (!cell) return null;
    const up = g.cells.find(c => Math.abs(c.x - cell.x) < 1 && Math.abs(c.y + c.h - cell.y) < 1); if (!up || g.lines.length) return null;
    return Object.assign(g, { div: true, long: L.length === 2, px, cw, L, X: R.map(e => e.x), top: num(R.map(e => e.s).join('')), bot: num(L.map(e => e.s).join('')), cell, up, off: R[0].x - cell.x - cell.w / 2, by: [], brow: [] });
  }
  // the exchanges drawn on a subtraction (the lesson's worked example): crossed out digits, the new ones over them, a small 1 beside
  const subMarks = q => { const { cols, top } = subCols(q.a, q.b), o = []; cols.forEach((c, i) => { if (top[i] !== c.x) o.push([i, 'over', top[i]]); if (c.ex) o.push([i, 'one', 1]); }); return o; };
  function readMarks(g, q) {
    if (!g.marks.length) { g.how = null; return true; } if (q.op !== '−' || g.div || g.whole) return false;
    const n = g.X.length, over = g.marks.filter(e => e.y < g.ys[0] - g.F * .9), one = g.marks.filter(e => !over.includes(e)), strike = g.lines.filter(l => at(l.raw, 'x1') !== at(l.raw, 'x2') && at(l.raw, 'y1') !== at(l.raw, 'y2')), col = x => { let k = 0; g.X.forEach((c, i) => { if (Math.abs(c - x) < Math.abs(g.X[k] - x)) k = i; }); return n - 1 - k; };
    const want = subMarks(q).map(m => m.join()).sort().join(' '), have = [...over.map(e => [col(e.x), 'over', e.s]), ...one.map(e => [col(e.x + g.cw * .3), 'one', e.s])].map(m => m.join()).sort().join(' '); if (want !== have || strike.length !== over.length || !over.length || !one.length) return false;
    g.how = { over: over[0], ox: over[0].x - g.X[n - 1 - col(over[0].x)], one: one[0], nx: one[0].x - g.X[n - 1 - col(one[0].x + g.cw * .3)], line: strike[0], lx: +at(strike[0].raw, 'x1') + +at(strike[0].raw, 'x2') - 2 * g.X[n - 1 - col((+at(strike[0].raw, 'x1') + +at(strike[0].raw, 'x2')) / 2)], strike, half: (+at(strike[0].raw, 'x2') - +at(strike[0].raw, 'x1')) / 2 };
    return true;
  }
  // the numbers of each row of answer boxes: the answer, or the 2 parts of a 2-digit multiply and the answer
  const parts2 = (big, small) => { const o = small % 10, t = small - o; return [big * o, big * t, big * small]; };
  function gridRows(g, q) { const [t, b] = [g.top, g.bot]; if (g.brow.length !== 3) return [q.r]; return b > 9 ? parts2(t, b) : (P => [P[0], P[1], t * b])(partsOne(t, b)); }
  const partsOne = (t, b) => [t % 10 * b, (t - t % 10) * b];
  // the picture belongs to this sum: g gets what it needs to be drawn again
  function fitsGrid(g, q) {
    if (g.div ? q.op !== '÷' || g.top !== q.a || g.bot !== q.b || !!g.rr !== q.rem > 0 && !g.long : g.op.s !== q.op) return false;
    if (!g.div) { if (g.top === q.a && g.bot === q.b) g.turn = false; else if (/[+×]/.test(q.op) && g.top === q.b && g.bot === q.a) g.turn = true; else return false;
      if (g.brow.length === 3 && (q.op !== '×' || g.bot < 10 && len(g.top) !== 2)) return false; if (g.bot > 9 && q.op === '×' && g.brow.length === 1) return false;
      if (g.brow.length) { const R = gridRows(g, q); g.pad = g.one ? [0] : R.map((v, i) => g.brow[i].length - len(v)); if (g.pad.some(p => p < 0)) return false; if (g.one && len(q.r) > 1 && g.brow[0][0].w < g.F * 1.2) return false; }
      if (g.lab.length) { if (g.brow.length !== 3 || g.lab.length !== 2) return false; const want = labels(g.top, g.bot); if (g.lab.some((e, i) => e.s !== want[i])) return false; } }
    return readMarks(g, q);
  }
  const labels = (t, b) => b > 9 ? [`${fmt(t)} × ${b % 10}`, `${fmt(t)} × ${b - b % 10}`] : [`${t % 10} × ${b}`, `${t - t % 10} × ${b}`];
  // can the picture show these numbers? the columns to add on the left (−1, 0 or 1), or null
  const need = (g, t, b, q) => g.div ? len(t) : Math.max(len(t), len(b), g.one || g.whole ? 0 : len(q.r), ...(g.brow.length && !g.one ? gridRows(Object.assign({}, g, { top: t, bot: b }), q).map((v, i) => len(v) + g.pad[i]) : []));
  function shift(g, q) {
    const t = g.turn ? q.b : q.a, b = g.turn ? q.a : q.b; if (g.div) { if (len(b) !== len(g.bot)) return null; } else if (t < b && q.op !== '−') return null;
    if (g.whole) return len(q.r) > 2 && g.brow[0][0].w < g.F * len(q.r) * .6 || Math.max(len(t), len(b)) > 2 && g.F * .6 * len(t) > g.brow[0][0].w * 1.1 ? null : 0;
    if (g.one && len(q.r) > 1 && g.brow[0][0].w < g.F * 1.2) return null;
    const own = need(g, g.top, g.bot, g.q), now = need(g, t, b, q), have = g.X.length, d = now > have ? now - have : own === have && now < own ? now - own : 0;
    if (Math.abs(d) > 1 || d && g.inner || d && (!g.head.length && !g.div || !g.cells.length || g.cells.some(c => c.w > g.cw * 1.4))) return null; if (d && g.brow.some(r => r.some(e => e.w > g.cw))) return null; return d;
  }
  function drawGrid(g, q) {
    const d = shift(g, q); if (d == null) return null; const t = g.turn ? q.b : q.a, b = g.turn ? q.a : q.b, n = g.X.length, X = d > 0 ? [g.X[0] - g.cw, ...g.X] : d < 0 ? g.X.slice(1) : g.X, L0 = g.X[0] - g.cw / 2, move = (e, dx) => { let r = e.raw; ['x', 'x1', 'x2'].forEach(k => { if (at(r, k) != null) r = set(r, k, r1(+at(r, k) + dx)); }); return r; };
    const gone = new Set([...g.big, ...g.marks, ...g.boxes.filter(() => !g.one && !g.div), ...(g.how ? g.how.strike : []), ...g.lab]); let out = '', last = '';
    for (const e of g.E) {
      if (gone.has(e)) continue; const cx = e.tag === 'text' ? e.x : e.tag === 'rect' ? e.x + e.w / 2 : null;
      if (!d || cx != null && cx > L0 + g.cw) { out += e.raw; continue; }
      if (cx != null && cx < L0) { out += move(e, -d * g.cw); continue; }                                      // the sign, the divisor
      if (cx != null) { if (d < 0) continue; const k = g.head.includes(e); let c = move(e, -g.cw);                                                    // the first column, once more
        if (k) c = c.replace('>' + e.s + '<', '>' + HEAD[n] + '<').replace(/font-size="[^"]*"/, m => len(HEAD[n]) > 2 ? 'font-size="17"' : m); else if (g.head.length && g.head[0].y > e.y && g.head[0].y < e.y + e.h && !g.div) c = c.replace(/fill="[^"]*"/, `fill="${HCOL[n]}"`);
        out += c + e.raw; continue; }
      if (e.tag === 'line') { const x1 = +at(e.raw, 'x1'); if (x1 !== +at(e.raw, 'x2') && x1 <= L0 + 2) out += set(e.raw, 'x1', r1(x1 - d * g.cw)); else out += e.raw; continue; }
      out += e.raw.replace(/([ML] ?)(-?[\d.]+)/g, (m, a, x) => a + r1(+x <= g.px + 12 ? +x - d * g.cw : +x)).replace(/Q (-?[\d.]+)/, (m, x) => 'Q ' + r1(+x - d * g.cw));
    }
    const row = (v, y, tpl) => { const s = String(v); return g.whole ? set(tpl.raw, 'y', y).replace(/>[^<]*</, '>' + s + '<') : s.split('').map((c, i) => set(set(tpl.raw, 'x', r1(X[X.length - s.length + i])), 'y', y).replace(/>[^<]*</, '>' + c + '<')).join(''); };
    const tY = y => at(g.big.find(e => e.y === y).raw, 'y'), tm = [], u = g.F / 36, mark = (x, y, s, z) => tm.push(['t', +x.toFixed(1), +y.toFixed(1), String(s), 'r', Math.round(z / u)]);
    if (g.div) {
      const y = tY(g.ys[0]), Lx = g.L.map(e => e.x - d * g.cw); String(b).split('').forEach((c, i) => { out += set(g.big[0].raw, 'x', r1(Lx[i])).replace(/>[^<]*</, '>' + c + '<'); }); out += row(t, y, g.big[0]);
      const c = divCols(q.a, q.b), qy = g.up.y + g.up.h / 2; let on = false;
      if (g.long) String(q.r).split('').forEach((s, i, l) => mark(X[X.length - l.length + i] - g.off, qy, s, g.F)); else c.forEach((z, i) => { if (z.q) on = true; if (on || i === c.length - 1) mark(X[i] - g.off, qy, z.q, g.F); if (i && c[i - 1].r) mark(X[i] - g.off - g.cw * .33, g.cell.y + g.cell.h * .26, c[i - 1].r, g.F * .56); });
      if (g.rr) { const bx = g.boxes[0], rx = bx ? bx.x + bx.w / 2 : g.rr.x + g.cw * (len(q.rem) > 1 ? .9 : 1); mark(rx, qy, q.rem, g.F * (len(q.rem) > 1 ? .8 : 1)); }
    } else {
      out += row(t, tY(g.ys[0]), g.big.find(e => e.y === g.ys[0])) + row(b, tY(g.ys[1]), g.big.find(e => e.y === g.ys[1]));
      if (g.one) { const e = g.brow[0][0]; mark(e.x + e.w / 2, e.y + e.h / 2, q.r, g.F * .9); }
      else if (g.brow.length) gridRows(Object.assign({}, g, { top: t, bot: b }), q).forEach((v, i) => { const s = String(v), tpl = g.brow[i][0]; for (let j = 0; j < s.length + g.pad[i]; j++) { const x = X[X.length - 1 - j]; out += set(tpl.raw, 'x', r1(x - tpl.w / 2)); if (j < s.length) mark(x, tpl.y + tpl.h / 2, s[s.length - 1 - j], g.F * .9); } });
      else { const c = g.cells.filter(z => z.y > g.ys[1]), y = c.length ? Math.min(...c.map(z => z.y + z.h / 2)) : 0; if (y) String(q.r).split('').forEach((s, i, l) => X[X.length - l.length + i] != null && mark(X[X.length - l.length + i], y, s, g.F * .9)); }
      const w = labels(t, b); g.lab.forEach((e, i) => { out += e.raw.replace(/>[^<]*</, '>' + w[i] + '<'); });
      if (g.how) subMarks(q).forEach(([k, how, v]) => { const x = X[X.length - 1 - k], h = g.how; if (how === 'one') out += set(h.one.raw, 'x', r1(x + h.nx)); else { const m = x + h.lx / 2; out += set(set(h.line.raw, 'x1', r1(m - h.half)), 'x2', r1(m + h.half)) + set(h.over.raw, 'x', r1(x + h.ox)).replace(/>[^<]*</, '>' + v + '<'); } });
    }
    let op = g.open.replace(/ style="[^"]*"/, ''); if (d) { const [x, y, w, h] = g.vb; op = op.replace(/viewBox="[^"]*"/, `viewBox="${r1(x - d * g.cw)} ${y} ${r1(w + d * g.cw)} ${h}"`).replace(/ width="[^"]*"/, ` width="${r1(w + d * g.cw)}"`); }
    return { html: op + out + '</svg>', m: tm, u: +u.toFixed(3) };
  }

  /* ---------------------------------------------------------------- the words for one sum */
  const COLS = n => HEAD.slice(0, Math.max(2, n)).reverse(), eqOf = q => `${fmt(q.a)} ${q.op} ${fmt(q.b)} = ${ansOf(q)}`, ansOf = q => q.op === '÷' && q.rem ? `${fmt(q.r)} r ${q.rem}` : fmt(q.r), many = (n, k) => `${fmt(n)} ${place(k, n)}`;
  const uname = u => PL[u], units = (n, u) => many(n / 10 ** u, u);
  function say(q) {
    const { op, a, b, r, rem } = q, k = q.k || classOf(q) || { t: 'c' }, A = fmt(a), B = fmt(b), R = fmt(r), E = eqOf(q), W = { goal: `${A} ${op} ${B}`, last: `${A} ${op} ${B} = [${ansOf(q)}].` }, show = [], S = [], lines = [];
    const put = (t, l) => { S.push(t); if (l) lines.push(l); show.push([t, lines.length ? lines.slice(-4) : [`${A} ${op} ${B} = ?`]]); };
    const pv = n => ({ k: 'pvchart', cols: COLS(len(n)), digits: n }), col = { k: 'column', op: op === '−' ? '-' : op, a, b };
    if (op === '+' || op === '−') {
      const plus = op === '+', verb = plus ? 'add' : 'subtract', u = k.u; W.intro = plus ? `In this problem we add ${A} and ${B}.` : `In this problem we subtract ${B} from ${A}.`;
      W.tools = { best: [Object.assign(col, { mode: 'steps' }), ...(a < 1000 && b < 1000 && r < 1000 ? [{ k: 'base10', a, b, op: plus ? '+' : '-' }] : [pv(a)])], hands: a < 1000 && b < 1000 && r < 1000 ? [{ k: 'base10', a, b, op: plus ? '+' : '-' }] : [pv(a)], see: [pv(a)] };
      if (k.t === 's' && !u) {
        W.tools = { best: [{ k: 'numberline', from: 0, to: Math.max(a, r) > 10 ? 20 : 10, step: 1, labels: 'all', jumps: [[a, r, (plus ? '+' : '−') + b]] }], hands: [], see: [{ k: 'numberline', from: 0, to: Math.max(a, r) > 10 ? 20 : 10, step: 1, labels: 'all', jumps: [[a, r, (plus ? '+' : '−') + b]] }] };
        put(`Start at ${A}.`); put(`Count ${plus ? 'on' : 'back'} ${B}: ${Array.from({ length: b }, (_, i) => plus ? a + i + 1 : a - i - 1).join(', ')}.`, E); put(`So ${E}.`);
        return Object.assign(W, { point: `${plus ? 'Count on' : 'Count back'} ${B} from ${A}. ${E}.`, steps: S.slice(0, 2).concat(`Write ${R}.`), idea: `Start at ${A}. / *Count ${plus ? 'on' : 'back'}* ${B}.`, ask: `What is ${B} ${plus ? 'more' : 'less'} than ${A}?`, no: `Writes ${plus ? r - 1 : r + 1}: counts ${A} as the first jump.`, fix: `Say ${A} first. Then count ${B} ${b === 1 ? 'jump' : 'jumps'}.`, tier: `Use a number line. Put a finger on ${A} and make ${b} ${b === 1 ? 'jump' : 'jumps'}.`, why: `${b} ${b === 1 ? 'jump' : 'jumps'} ${plus ? 'on' : 'back'} from ${A} ${b === 1 ? 'lands' : 'land'} on ${R}.`,
          hands: plus ? [`Put out ${a} counters.`, `Put out ${b} more.`, 'Count them all.'] : [`Put out ${a} counters.`, `Take away ${b}.`, 'Count what is left.'], draw: [`Draw a number line from 0 to ${Math.max(a, r) > 10 ? 20 : 10}.`, `Start at ${A}. Draw ${b} ${b === 1 ? 'jump' : 'jumps'} ${plus ? 'on' : 'back'}.`], show });
      }
      if (k.t === 's') {
        const x = a / 10 ** u, y = b / 10 ** u, z = r / 10 ** u, N = uname(u);
        put(`${A} is ${units(a, u)}. ${B} is ${units(b, u)}.`, `${units(a, u)} ${op} ${units(b, u)}`); put(`${x} ${op} ${y} = ${z}, so we have ${units(r, u)}.`, `${units(a, u)} ${op} ${units(b, u)} = ${units(r, u)}`); put(`${units(r, u)} is ${R}. So ${E}.`, E);
        return Object.assign(W, { point: `Think in ${N}. ${units(a, u)} ${op} ${units(b, u)} = ${units(r, u)}. That is ${R}.`, steps: [S[0], `${cap(verb)} the ${N}: ${x} ${op} ${y} = ${z}.`, `Write ${R}.`], idea: `*Think in ${N}*. / ${x} ${op} ${y} = ${z}.`, ask: `How many ${N} are in ${A}? In ${B}?`, no: `Writes ${z}: forgets that these are ${N}.`, fix: `${z} what? ${z} ${place(u, z)} is ${R}.`, tier: `Say it in ${N}: ${units(a, u)} ${plus ? 'and' : 'take away'} ${units(b, u)}.`, why: `${x} ${op} ${y} = ${z}, so ${units(a, u)} ${op} ${units(b, u)} = ${units(r, u)}.`,
          hands: [`Show ${A} and ${B} with place value counters.`, plus ? 'Push them together.' : `Take ${B} away from ${A}.`, `Count in ${N}.`], draw: [`Write ${units(a, u)} ${op} ${units(b, u)}.`, `Write the answer in ${N}. Then write the number.`], show });
      }
      const n = Math.max(len(a), len(b)), hands = [a < 1000 && b < 1000 ? (plus ? `Build ${A} and ${B} with base ten blocks.` : `Build ${A} with base ten blocks.`) : `Show ${A}${plus ? ' and ' + B : ''} with place value counters.`];
      let wrong, no, fix, ask, idea, why, tier;
      if (plus) {
        const c = addCols(a, b), e = c.filter(z => z.up).length;
        c.forEach((z, i) => { const l = [z.x, z.y].filter(v => v !== undefined).concat(z.c ? [1] : []), sum = l.length > 1 ? `${l.join(' + ')} = ${z.s}` : ''; if (sum) lines.push(sum);
          const t = `${cap(PL[i])}: ${sum || z.s}. ${z.up ? i === c.length - 1 ? `Write ${z.s}.` : `Write ${z.s % 10}. Exchange 10 ${PL[i]} for 1 ${place(i + 1, 1)}.` : `Write ${z.s}.`}`; S.push(t); show.push([t, lines.length ? lines.slice(-4) : [`${A} + ${B} = ?`]]); });
        const first = c.find(z => z.up), f0 = c[0], bad = +c.map(z => (z.s - z.c) % 10).reverse().join('');
        wrong = e && bad !== r ? bad : len(a) !== len(b) && Math.max(a, b) + Math.min(a, b) * 10 !== r ? Math.max(a, b) + Math.min(a, b) * 10 : Math.abs(a - b);
        no = `Writes ${fmt(wrong)}: ${e && wrong === bad ? 'forgets to add the exchanged 1' : len(a) !== len(b) ? 'does not line up the ones' : 'subtracts, does not add'}.`; fix = e && wrong === bad ? 'Write the small 1 in the next column. Then add it.' : len(a) !== len(b) ? 'Put ones under ones. Then add.' : 'Look at the sign. The + means add.';
        const i = c.indexOf(first); ask = first ? `What is ${[first.x || 0, first.y || 0].concat(first.c ? [1] : []).join(' + ')}? Do we exchange?` : `Which column do we add first?`;
        idea = first ? `10 ${PL[i]} make *1 ${place(i + 1, 1)}*. / Then *exchange*.` : `*Ones first*. / Then the ${n > 2 ? 'other columns' : 'tens'}.`; why = first ? `A column holds only 1 digit. 10 ${PL[i]} is 1 ${place(i + 1, 1)}.` : 'Ones go with ones and tens go with tens.';
        tier = `Give the first step: the ones are done, ${f0.x} + ${f0.y} = ${f0.s}. Students do the tens next.`; hands.push(`Put the 2 numbers together, ones first.`); if (e) hands.push('When there are 10 in a column, exchange them for 1 of the next.'); hands.push(`Read the total: ${R}.`);
        W.point = first ? `Start with the ones. ${cap(PL[i])}: ${lines.find(l => +l.split('= ')[1] > 9) || first.s}, so exchange 10 ${PL[i]} for 1 ${place(i + 1, 1)}. The total is ${R}.` : `Line up the digits. Add each column. No column has 10 or more. The total is ${R}.`;
      } else {
        const { cols: c, top } = subCols(a, b), e = c.filter(z => z.ex).length, T = dig(a);
        c.forEach((z, i) => { let pre = ''; const y = z.y; if (z.ex) { let j = i + 1; const from = i + 1 + z.across; pre = `${z.t - 10} − ${y}? Not enough. `; for (j = from; j > i; j--) pre += `Exchange 1 ${place(j, 1)} for 10 ${PL[j - 1]}. `; }
          const v = y === undefined ? '' : `${z.t} − ${y} = ${z.d}`; if (v) lines.push(v); const zero = y === undefined && z.d === 0 && i === c.length - 1; if (zero) return; const t = `${cap(PL[i])}: ${pre}${v || z.d}. Write ${z.d}.`; S.push(t); show.push([t, lines.slice(-4)]); });
        void top; const first = c.find(z => z.ex), i = c.indexOf(first), swap = +dig(a).map((d, j) => Math.abs(d - (dig(b)[j] || 0))).reverse().join('');
        wrong = e ? swap : len(a) !== len(b) && a - b * 10 > 0 ? a - b * 10 : a + b; no = `Writes ${fmt(wrong)}: ${e ? 'takes the small digit from the big one each time' : wrong === a + b ? 'adds, does not subtract' : 'does not line up the ones'}.`;
        fix = e ? `Start with the top digit. ${first.t - 10} − ${first.y}? Not enough, so exchange.` : wrong === a + b ? 'Look at the sign. The − means take away.' : 'Put ones under ones. Then subtract.';
        ask = e ? `Can we take ${first.y} from ${first.t - 10}? What do we do?` : 'Which column do we subtract first?'; idea = e ? `Not enough ${PL[i]}. / *Exchange 1 ${place(i + 1, 1)}*.` : `*Ones first*. / Then the ${n > 2 ? 'other columns' : 'tens'}.`;
        if (e && first.across) idea = `There are *no ${PL[i + 1]}*. / Exchange 1 ${place(i + 1 + first.across, 1)} first.`;
        why = e ? `1 ${place(i + 1, 1)} is 10 ${PL[i]}. The number ${A} stays the same.` : 'Every top digit is big enough. No exchange.'; tier = e ? `Give the first exchange: ${first.t - 10} ${place(i, first.t - 10)} ${first.t - 10 === 1 ? 'becomes' : 'become'} ${first.t} ${PL[i]}. Students subtract.` : `Give the first step: the ones are done, ${c[0].t} − ${c[0].y} = ${c[0].d}. Students do the tens next.`;
        if (e) hands.push(`Exchange when a column does not have enough.`); hands.push(`Take away ${B}.`, `Read what is left: ${R}.`);
        W.point = e ? `Start with the ones. ${cap(PL[i])}: ${first.t - 10} − ${first.y} is not enough, so exchange. ${first.across ? `There is a 0 in the ${PL[i + 1]}, so start the exchange in the ${PL[i + 1 + first.across]}. ` : ''}The answer is ${R}.` : `Line up the digits. Subtract each column. Each top digit is big enough. The answer is ${R}.`; void T;
      }
      show.push([`So ${E}.`, [E]]);
      return Object.assign(W, { steps: S.slice(), idea, ask, no, fix, tier, why, hands, draw: [`Write ${A} and ${B} in columns, ones under ones.`, `${cap(verb)} the ones first.`, 'Then do the next columns.'], show });
    }
    if (op === '×') {
      const za = zeros(a), zb = zeros(b), z = za + zb, x = a / 10 ** za, y = b / 10 ** zb; W.intro = `In this problem we multiply ${A} by ${B}.`;
      const big = Math.max(a, b), sm = Math.min(a, b); W.tools = { best: [Object.assign(col, { a: big, b: sm, mode: 'steps' }), { k: 'areamodel', a: big, b: sm, split: 'place' }], hands: [pv(big)], see: [{ k: 'areamodel', a: big, b: sm, split: 'place' }] };
      if (z && (x < 10 || y < 10)) {
        const f = x * y, u = z, zero = z === 1 ? 'a 0' : z + ' zeros', part = za && zb ? `${A} is ${units(a, za)}. ${B} is ${units(b, zb)}.` : za ? `${A} is ${units(a, za)}.` : `${B} is ${units(b, zb)}.`; W.tools = { best: [{ k: 'areamodel', a, b, split: 'place' }, pv(r)], hands: [pv(r)], see: [{ k: 'areamodel', a, b, split: 'place' }] };
        put(part); put(`${fmt(x)} × ${y} = ${fmt(f)}.`, `${fmt(x)} × ${y} = ${fmt(f)}`); put(za && zb ? `${10 ** za} × ${10 ** zb} = ${fmt(10 ** z)}. So the answer is ${fmt(10 ** z)} times ${fmt(f)}.` : `So the answer is ${many(f, u)}. That is ${R}.`, za && zb ? `${fmt(f)} × ${fmt(10 ** z)} = ${R}` : `${many(f, u)} = ${R}`); put(`So ${E}.`, E);
        const no0 = fmt(f); return Object.assign(W, { point: `${part} ${fmt(x)} × ${y} = ${fmt(f)}, so ${E}.`, steps: [part, `Multiply: ${fmt(x)} × ${y} = ${fmt(f)}.`, za && zb ? `Make it ${fmt(10 ** z)} times as big: ${R}.` : `${cap(many(f, u))} is ${R}.`], idea: `Use *${fmt(x)} × ${y}*. / Then make it ${fmt(10 ** z)} times as big.`, ask: `What is ${fmt(x)} × ${y}? How many ${za && zb ? 'zeros do we need' : PL[u]}?`, no: `Writes ${no0}: forgets ${z === 1 ? 'that these are tens' : 'the place value'}.`, fix: za && zb ? `Tens times tens makes ${uname(z)}.` : `${fmt(f)} what? ${many(f, u)} is ${R}.`, tier: `Give the fact: ${fmt(x)} × ${y} = ${fmt(f)}. Students make it ${fmt(10 ** z)} times as big.`, why: `${fmt(10 ** z)} times as big: each digit moves ${z} ${z === 1 ? 'place' : 'places'} left.`,
          hands: [`Show ${fmt(x)} × ${y} with counters.`, `Now each counter is worth ${fmt(10 ** z)}.`, `Count: ${R}.`], draw: [`Write ${fmt(x)} × ${y} = ${fmt(f)}.`, `Under it write ${E}.`], show });
      }
      if (big < 10) { const s = `Count in ${B}s, ${A} times: ${Array.from({ length: a }, (_, i) => (i + 1) * b).join(', ')}.`; put(`${A} × ${B} is ${A} groups of ${B}.`); put(s, E); put(`So ${E}.`); W.tools = { best: [{ k: 'array', rows: a, cols: b, showTotal: true }], hands: [{ k: 'array', rows: a, cols: b, showTotal: true }], see: [{ k: 'array', rows: a, cols: b, showTotal: true }] };
        return Object.assign(W, { point: `${S[0]} ${E}.`, steps: [S[0], s, `Write ${R}.`], idea: `${A} *groups* of ${B}.`, ask: `How many is ${A} groups of ${B}?`, no: `Writes ${a + b}: adds, does not multiply.`, fix: `${A} groups of ${B}, not ${A} add ${B}.`, tier: `Give the first counts: ${[1, 2, 3].filter(i => i <= a).map(i => i * b).join(', ')}.`, why: `${A} groups of ${B} is ${R}.`, hands: [`Make ${A} groups of ${B} counters.`, 'Count them all.'], draw: [`Draw ${A} rows of ${B} dots.`, 'Count in rows.'], show }); }
      if (sm < 10) {
        const c = mulCols(big, sm), e = c.slice(0, -1).filter(v => v.up).length, bad = +c.map((v, i) => i === c.length - 1 ? v.p : v.p % 10).reverse().join('');
        c.forEach((v, i) => { const l = `${v.x} × ${sm} = ${v.p}`, end = i === c.length - 1; lines.push(l + (v.c ? `, ${v.p} + ${v.c} = ${v.s}` : '')); const t = `${cap(PL[i])}: ${l}${v.c ? `. Add the ${v.c}: ${v.s}` : ''}. ${end || !v.up ? `Write ${v.s}.` : `Write ${v.s % 10}. Exchange ${v.up * 10} ${PL[i]} for ${v.up} ${place(i + 1, v.up)}.`}`; S.push(t); show.push([t, lines.slice(-4)]); }); show.push([`So ${E}.`, [E]]);
        const f = c.slice(0, -1).find(v => v.up), i = c.indexOf(f), one = big * 1, bigS = fmt(big), wrong = e && bad !== r ? bad : big + sm; void one;
        return Object.assign(W, { point: `Multiply each digit of ${bigS} by ${sm}. Start with the ones. ${f ? `${f.x} × ${sm} = ${f.p}${f.c ? `, and ${f.c} more is ${f.s}` : ''}, so exchange. ` : 'No exchange. '}${E}.`, steps: S.slice(), idea: `*Ones first*: ${c[0].x} × ${sm} = ${c[0].p}. / ${e ? 'Exchange, then multiply the tens.' : 'Then multiply the tens.'}`, ask: f ? `What is ${f.x} × ${sm}? Do we exchange?` : `What is ${c[0].x} × ${sm}? Which column is next?`, no: `Writes ${fmt(wrong)}: ${e && wrong === bad ? 'forgets to add the exchanged number' : 'adds, does not multiply'}.`, fix: e && wrong === bad ? 'Multiply first. Then add the exchanged number.' : `${bigS} × ${sm} is ${sm} groups of ${bigS}.`, tier: `Give the ones: ${c[0].x} × ${sm} = ${c[0].p}. Students multiply the tens.`, why: `${sm} groups of ${bigS} is ${dig(big).map((d, j) => d ? fmt(d * 10 ** j) + ' × ' + sm : '').filter(Boolean).reverse().join(' and ')}.`,
          hands: [`Show ${bigS} with place value counters, ${sm} times.`, 'Put each column together, ones first.', 'Exchange 10 of one place for 1 of the next.'], draw: [`Write ${bigS} × ${sm} in columns.`, 'Multiply the ones first.', 'Write the exchanged number small.'], show });
      }
      const P = parts2(big, sm), o = sm % 10, t = sm - o, bg = fmt(big); W.tools.best[0].b = sm;
      put(`Split ${sm} into ${t} and ${o}.`); if (o) put(`Multiply by the ones: ${bg} × ${o} = ${fmt(P[0])}.`, `${bg} × ${o} = ${fmt(P[0])}`); put(`Multiply by the tens: ${bg} × ${t} = ${fmt(P[1])}.`, `${bg} × ${t} = ${fmt(P[1])}`); if (o) put(`Add the 2 parts: ${fmt(P[0])} + ${fmt(P[1])} = ${R}.`, `${fmt(P[0])} + ${fmt(P[1])} = ${R}`); put(`So ${E}.`, E); const wr = big * o + big * (t / 10);
      return Object.assign(W, { point: `${sm} is ${t} and ${o}. ${bg} × ${o} = ${fmt(P[0])} and ${bg} × ${t} = ${fmt(P[1])}. Add: ${R}.`, steps: S.slice(0, -1), idea: `${sm} is *${t} and ${o}*. / Multiply 2 times. Then add.`, ask: `What is ${bg} × ${o}? What is ${bg} × ${t}?`, no: `Writes ${fmt(wr)}: multiplies by ${t / 10}, not ${t}.`, fix: `The ${t / 10} is ${t}. Write 0 in the ones first.`, tier: `Give the first part: ${bg} × ${o} = ${fmt(P[0])}. Students find ${bg} × ${t}, then add.`, why: `${sm} groups is ${t} groups and ${o} more.`, hands: [`Draw a big rectangle. Split it into ${t} and ${o}.`, 'Find each part.', 'Add the parts.'], draw: [`Write ${bg} × ${sm} in columns.`, `First row: × ${o}. Second row: × ${t}.`, 'Add the 2 rows.'], show });
    }
    /* ÷ */
    W.intro = `In this problem we divide ${A} by ${B}.`; const left = rem ? ` ${rem} ${rem === 1 ? 'is' : 'are'} left over.` : '';
    W.tools = { best: [Object.assign(col, { op: '÷', layout: b > 9 ? 'long' : 'short' }), { k: 'barmodel', mode: 'share', total: a, groups: b, each: '?', answer: r }], hands: [pv(a)], see: [{ k: 'barmodel', mode: 'share', total: a, groups: b, each: '?', answer: r }] }; if (rem) W.tools.best.pop(), W.tools.see = [pv(a)]; if (b > 9) W.tools.best = [{ k: 'areamodel', mode: 'divide', area: a, b, a: '?', answer: r }].filter(() => !rem).concat(pv(a)), W.tools.see = [pv(a)];
    if (k.t === 'f') {
      const u = k.zq || 0, x = a / 10 ** u, m = Math.floor(x / b);
      if (u) { put(`${A} is ${units(a, u)}.`); put(`${x} ÷ ${b} = ${m}, so the answer is ${many(m, u)}.`, `${units(a, u)} ÷ ${b} = ${many(m, u)}`); put(`${cap(many(m, u))} is ${R}. So ${E}.`, E);
        return Object.assign(W, { point: `${A} is ${units(a, u)}. ${x} ÷ ${b} = ${m}, so ${E}.`, steps: [S[0], `Divide: ${x} ÷ ${b} = ${m}.`, `${cap(many(m, u))} is ${R}. Write ${R}.`], idea: `*Think in ${uname(u)}*. / ${x} ÷ ${b} = ${m}.`, ask: `How many ${uname(u)} are in ${A}?`, no: `Writes ${m}: forgets that these are ${uname(u)}.`, fix: `${m} what? ${cap(many(m, u))} is ${R}.`, tier: `Give the fact: ${x} ÷ ${b} = ${m}. Students say it in ${uname(u)}.`, why: `${B} × ${R} = ${A}.`, hands: [`Show ${units(a, u)} with place value counters.`, `Share them into ${b} equal groups.`, `Count 1 group: ${R}.`], draw: [`Write ${x} ÷ ${b} = ${m}.`, `Under it write ${E}.`], show }); }
      const mult = Array.from({ length: r }, (_, i) => (i + 1) * b), full = r * b; W.tools = { best: [{ k: 'equalgroups', groups: r, each: b, total: a, ...(rem ? { remainder: rem } : {}) }], hands: [{ k: 'sharemat', total: a, each: b, mode: 'group', answer: r }], see: [{ k: 'numberline', from: 0, to: Math.max(10, a), step: b, labels: 'all', jumps: mult.map(v => [v - b, v, '+' + b]) }] }; if (rem) W.tools.see = [];
      const grp = `${r} ${r === 1 ? 'group' : 'groups'}`; put(`How many ${b}s are in ${A}? Count in ${b}s: ${mult.join(', ')}.`); put(`${r} × ${b} = ${full}. That is ${grp}.`, `${r} × ${b} = ${full}`); if (rem) put(`${A} − ${full} = ${rem}.${left}`, `${A} − ${full} = ${rem}`); put(`So ${E}.`, E);
      return Object.assign(W, { point: `${grp} of ${b} ${r === 1 ? 'is' : 'are'} ${full}.${rem ? ` ${A} − ${full} = ${rem}, so ${rem} ${rem === 1 ? 'is' : 'are'} left over.` : ''} ${E}.`, steps: [`Count in ${b}s: ${mult.join(', ')}.`, `That is ${grp}.`].concat(rem ? [`Find what is left: ${A} − ${full} = ${rem}.`] : [], `Write ${ansOf(q)}.`), idea: rem ? `Make *groups of ${b}*. / Then count what is left.` : `*How many* ${b}s are in ${A}?`, ask: `How many groups of ${b} are in ${A}?`, no: rem ? `Writes ${r + 1} r ${b - rem}: makes one group too many.` : `Writes ${a - b}: takes away, does not divide.`, fix: rem ? `${r + 1} × ${b} = ${full + b}. That is more than ${A}.` : `How many ${b}s make ${A}? Count in ${b}s.`, tier: `Use ${A} counters. Make groups of ${b}.${rem ? ' Count what is left.' : ''}`, why: rem ? `The remainder ${rem} is less than ${b}, so there is no more full group.` : `${r} × ${b} = ${A}.`,
        hands: [`Take ${A} counters.`, `Make groups of ${b}.`, rem ? 'Count the groups and what is left.' : 'Count the groups.'], draw: [`Draw ${A} dots.`, `Ring groups of ${b}.`, rem ? 'Count the rings and the dots that are left.' : 'Count the rings.'], show });
    }
    const c = divCols(a, b); let i0 = 0, bad;
    if (b < 10) { const c0 = c[0];
      c.forEach((v, i) => { const nx = v.k - 1; if (!v.q && i === 0) { put(`${cap(PL[v.k])}: there are no groups of ${b} in ${v.t}. Exchange ${v.t} ${place(v.k, v.t)} for ${v.t * 10} ${PL[nx]}.`); i0 = 1; return; } const t = v.r ? `${v.t} ÷ ${b} is ${v.q} r ${v.r}` : `${v.t} ÷ ${b} = ${v.q}`; put(`${cap(PL[v.k])}: ${t}. Write ${v.q}.${v.r && nx >= 0 ? ` Exchange ${v.r} ${place(v.k, v.r)} for ${v.r * 10} ${PL[nx]}.` : ''}`, t); }); put(`So ${E}.`, E); void c0;
      bad = +c.map(v => Math.floor(v.x / b)).join(''); const z0 = /0/.test(String(r)); if (bad === r && z0) bad = +String(r).replace(/0/g, ''); const e = c.find((v, i) => v.r && i < c.length - 1), f = c[i0]; if (bad === r || !bad) bad = z0 ? +String(r).replace(/0/g, '') : a - b;
      return Object.assign(W, { point: `Divide each digit of ${A} by ${b}. Start on the left. ${e ? `${e.t} ÷ ${b} is ${e.q} r ${e.r}, so exchange ${e.r} ${place(e.k, e.r)} for ${e.r * 10} ${PL[e.k - 1]}. ` : ''}${E}.`, steps: S.slice(0, -1).concat(`Write ${ansOf(q)}.`), idea: `Start on the *left*. / ${e ? 'Exchange what is left.' : `${f.t} ÷ ${b} = ${f.q}.`}`, ask: `How many ${b}s are in ${f.t}?${f.r && f.k ? ' What is left?' : ''}`, no: `Writes ${fmt(bad)}: ${z0 && +String(r).replace(/0/g, '') === bad ? 'leaves out the 0' : bad === a - b ? 'takes away, does not divide' : 'forgets to exchange what is left'}.`, fix: z0 && +String(r).replace(/0/g, '') === bad ? 'Write 0 when there is no group. It holds the place.' : bad === a - b ? `Divide each digit by ${b}.` : 'Exchange what is left for 10 of the next place.', tier: `Give the first step: ${f.t} ÷ ${b} ${f.r ? 'is' : '='} ${f.q}${f.r ? ' r ' + f.r : ''}. Students do the next digit.`, why: `Check: ${R} × ${b}${rem ? ' + ' + rem : ''} = ${A}.`,
        hands: [`Show ${A} with place value counters.`, `Make groups of ${b} in each place, on the left first.`, 'Exchange what is left for the next place.'], draw: [`Write ${A} ÷ ${b} as short division.`, 'Write each answer digit above the line.', 'Write what is left small, by the next digit.'], show });
    }
    const M = c.filter((v, i) => v.q || c.slice(0, i).some(z => z.q)); M.forEach((v, i) => { const bring = i ? `Bring down the ${v.x}: ${fmt(v.t)}. ` : ''; const x = v.q * b; put(v.q ? `${bring}How many ${b}s are in ${fmt(v.t)}? ${v.q} × ${b} = ${fmt(x)}. ${fmt(v.t)} − ${fmt(x)} = ${v.r}.` : `${bring}${v.t} is less than ${b}. Write 0.`, v.q ? `${v.q} × ${b} = ${fmt(x)}` : `${v.t} ÷ ${b} is 0 r ${v.r}`); }); put(`So ${E}.`, E); const f = M[0], ten = `${b} × 10 = ${fmt(b * 10)}`;
    return Object.assign(W, { point: `Use the multiples of ${b}. ${f.q} × ${b} = ${fmt(f.q * b)}, so the first digit is ${f.q}. ${E}.`, steps: S.slice(0, -1).concat(`Write ${ansOf(q)}.`), idea: `Use the *multiples of ${b}*. / Multiply, subtract, bring down.`, ask: `How many ${b}s are in ${fmt(f.t)}?`, no: `Writes ${fmt(+String(r).split('').reverse().join('') === r ? r + 10 : r - 1)}${rem ? '' : ` r ${b}`}: ${+String(r).split('').reverse().join('') === r ? 'picks a multiple that is too big' : 'stops one group too early'}.`, fix: `What is left must be less than ${b}.`, tier: `Give a list: ${[1, 2, 3, 4, 5].map(i => i * b).join(', ')}, and ${ten}.`, why: `Check: ${R} × ${b}${rem ? ' + ' + rem : ''} = ${A}.`,
      hands: [`Write the multiples of ${b} on cards.`, `Find the biggest one that fits in ${fmt(f.t)}.`, 'Subtract. Bring down the next digit.'], draw: [`Write ${A} ÷ ${b} as long division.`, 'Write each answer digit above the line.', 'Subtract each time.'], show });
  }
  // 2 or more sums on one slide: the first one in full, then the others
  function sayAll(Q) {
    const W = Q.map(say); if (Q.length === 1) return W[0]; const E = Q.map(eqOf), ops = [...new Set(Q.map(q => ({ '+': 'add', '−': 'subtract', '×': 'multiply', '÷': 'divide' }[q.op])))];
    return Object.assign({}, W[0], { intro: `In this problem we ${ops.join(' and ')} ${Q.length} times.`, goal: W.map(w => w.goal).join(' and '), point: W[0].point + ' Do the same for each one.', steps: W[0].steps.concat(E.slice(1).map(e => `Now ${e}.`)), last: W.slice(0, 2).map(w => w.last).join(' / '),
      show: W.length < 3 ? [].concat(...W.map((w, i) => w.show.slice(0, -1).concat([[`So ${E[i]}.`, E.slice(0, i + 1)]]))) : W[0].show.slice(0, -1).concat(E.map((e, i) => [`${i ? 'Now' : 'So'} ${e}.`, E.slice(Math.max(0, i - 3), i + 1)])) });
  }
  const pack = (Q, blocks, x) => { const w = sayAll(Q); return Object.assign({ key: Q.map(q => q.a + q.op + q.b).join('|'), blocks, answers: Q.map(ansOf), goal: w.goal, eqs: Q.filter(q => !q.rem).map(eqOf), plain: Q.map(eqOf).join('; '), harder: Q.reduce((s, q) => s + score(q.k), 0) / Q.length, tools: w.tools, talk: w }, x || {}); };

  /* ---------------------------------------------------------------- 1. sums: number sentences, with or without their column pictures */
  const gradeOf = g => ({ G1: 1, G2: 2, G3: 3, G4: 4, G5: 5 }[g] || 0);
  const SVG = /<svg[^>]*>(?:(?!<svg)[\s\S])*?<\/svg>/g;            // an outer picture can hold 2 or 3 sums, each its own picture inside
  function readSums(p) {
    const rows = [], how = [], rules = []; let fix = false, tagOp = null;
    for (const b of p.blocks) {
      const bare = b.html.replace(SVG, ' '), t = flat(bare);
      if (/<svg/.test(b.html)) { const outer = /<svg/.test(bare); if (t || /<(?:img|table|aw-)/.test(b.html) || outer && flat(bare.replace(/<\/?svg[^>]*>/g, '')) + bare.replace(/<\/?svg[^>]*>|\s/g, '')) return null; const gs = b.html.match(SVG).map(gridOf); if (gs.some(g => !g)) return null; if (outer) gs.forEach(g => { const v = +at(g.open, 'width'); if (v !== g.vb[2]) g.bad = 1; g.inner = [+at(g.open, 'x') || 0, +at(g.open, 'y') || 0]; }); if (gs.some(g => g.bad)) return null; how.push({ k: 'pic', html: b.html, gs }); continue; }
      if (/\bwtag\b/.test(b.cls)) { const m = NTAG.exec(t); if (m) fix = true; else if (!TAG.test(t)) return null; tagOp = t; how.push(null); continue; }
      if (/<(?:img|table|aw-|canvas)|class="s(?:ch|pick)|class="[^"]*\b(?:sfrac|frac|wline)\b/.test(b.html)) return null;
      const T = textOf(b.html); if (!T) return null; const f = phrases(T.words); if (!f) return null; rules.push(...f);
      const map = T.rows.map(q => { const k = rows.findIndex(w => w.op === q.op && w.a === q.a && w.b === q.b); if (k < 0) return rows.push(q) - 1; ['box', 'boxR', 'open'].forEach(x => { if (q[x]) rows[k][x] = true; }); return k; });
      Object.keys(T.use).forEach(i => { if (T.use[i][0] >= 0) T.use[i] = [map[T.use[i][0]], T.use[i][1]]; }); how.push({ k: 'txt', T });
    }
    const pics = [].concat(...how.filter(h => h && h.k === 'pic').map(h => h.gs)), text = rows.length;
    for (const g of pics) {
      const op = g.div ? '÷' : g.op.s; let k = rows.findIndex((q, i) => q.op === op && (q.a === g.top && q.b === g.bot || /[+×]/.test(op) && q.a === g.bot && q.b === g.top) && !pics.some(o => o.at === i));
      if (k < 0) { if (text) return null; const q = { op, a: g.top, b: g.bot }; q.r = val(op, q.a, q.b); if (op === '÷') q.rem = q.a % q.b; k = rows.push(q) - 1; }
      g.at = k; g.q = rows[k]; rows[k].pic = g;
    }
    if (/_mental$/.test(p.type || '') || rows.some((q, i) => rows.some((w, j) => i < j && (w.a === q.a || q.op === '÷' && w.op === '÷' && w.b === q.b)))) return null;            // sums that belong together are not free
    if (!rows.length || rows.length > 4 || rows.some(q => q.r < 0 || !(q.k = classOf(q)))) return null;
    for (const q of rows) { if (q.pic && !fitsGrid(q.pic, q)) return null; if (!q.pic && !q.box && !q.open && !/slide/.test(p.kind)) return null; if (q.op === '÷' && q.rem && !q.boxR && !(q.pic && q.pic.rr)) return null; }
    // a lone number in the words is one of the sum's ("the difference between 365 and 142")
    for (const h of how) if (h && h.k === 'txt' && /multiples of/i.test(h.T.words) && rows.length === 1 && rows[0].op === '÷') { const I = Object.keys(h.T.use).map(Number).sort((x, y) => x - y).filter(i => h.T.use[i][0] < 0), q = rows[0]; if (h.T.use[I[0]][1] !== q.b || I.slice(1).some((i, k) => h.T.use[i][1] !== q.b * (k + 1))) return null; h.T.use[I[0]] = [0, 'b']; I.slice(1).forEach((i, k) => { h.T.use[i] = [0, 'm' + (k + 1)]; }); const top = I.length - 1; if (top) rules.push(n => String(n.r).split('').every(d => +d <= top)); }
    for (const h of how) if (h && h.k === 'txt') for (const i in h.T.use) { const u = h.T.use[i]; if (u[0] < 0) { const q = rows[0]; if (u[1] === 0 || u[1] === 10) { h.T.use[i] = null; continue; } if (rows.length > 1 || q.a === q.b) return null; h.T.use[i] = u[1] === q.a ? [0, 'a'] : u[1] === q.b ? [0, 'b'] : null; if (!h.T.use[i] && u[1] !== 0 && u[1] !== 10) return null; } }
    if (rows.some(q => rules.some(f => !f(q)))) return null;
    const G = gradeOf(p.grade), okOf = q => n => rules.every(f => f(n)) && (!(G < 2) || n.r <= 100 && n.a <= 100) && (!(G < 3) || n.op !== '+' || n.r <= 1000 || q.r > 1000) && (!q.pic || shift(q.pic, n) != null) && (n.op !== '×' || Math.max(len(n.a), len(n.b)) <= Math.max(len(q.a), len(q.b), G < 4 ? 3 : 4));
    const lad = rows.map(q => ladder(q, G, okOf(q), fix)); if (lad.some(l => !l)) return null;
    const down = Math.max(...lad.map(l => l.at)), up = Math.max(...lad.map(l => l.list.length - 1 - l.at));
    return { fam: 'sums', rows, how, lad, okOf, tagOp, lv: down + 1, lo: 1, hi: down + 1 + up, key: rows.map(q => q.a + q.op + q.b).join('|'), harder: rows.reduce((s, q) => s + score(q.k), 0) / rows.length };
  }
  function makeSums(D, lv) {
    const Q = []; for (let i = 0; i < D.rows.length; i++) { const l = D.lad[i], k = l.list[Math.max(0, Math.min(l.list.length - 1, l.at + lv - D.lv))], q = gen(D.rows[i], k, D.okOf(D.rows[i])); if (!q || Q.some(o => o.a === q.a && o.b === q.b)) return null; Q.push(q); }
    const more = []; let n = 0;
    const blocks = D.how.map(h => { if (!h) return null; if (h.k === 'txt') return writeText(h.T, Q); let k = 0, one = null; const out = h.html.replace(SVG, () => { const g = h.gs[k++], o = drawGrid(g, Q[g.at]); if (!o) { n = NaN; return ''; } if (g.inner) { one = one || [n++, [], o.u]; if (one[1].length === 0) more.push(one); o.m.forEach(m => one[1].push([m[0], m[1] + g.inner[0] - g.vb[0], m[2] + g.inner[1] - g.vb[1], ...m.slice(3)])); } else more.push([n++, o.m, o.u]); return o.html; });
      return one ? out.replace(/^<svg[^>]*>/, m => m.replace(/ style="[^"]*"/, '')) : out; });
    if (Number.isNaN(n)) return null; const x = {}; if (more.length) x.marks = { v: [], pick: [], pic: { m: more[0][1], n: 0, u: more[0][2], more: more.slice(1) } };
    return pack(Q, blocks, x);
  }

  /* ---------------------------------------------------------------- 2. models: 2 steps, part-whole, the area model, a fact you know. One main sum q;
     every number of the problem has a name in V(q). A pattern says which: {a} is written, [r] is a box, {10} stays. */
  const nstr = (T, on) => { let s = ''; const at = []; T.forEach((t, i) => { if (t.t === 'n') { at.push(i); s += t.box ? `[${t.v == null ? '' : t.v}]` : `{${t.v}}`; } else s += t.t === 'h' ? t.raw : t.v; }); return { s: flat(s).replace(/[★☆]/g, '').replace(/^[A-Z][a-z]+ (?=breaks apart)/, 'N ').replace(/\s*([{}[\]=+−×÷.,:?|])\s*/g, '$1').trim(), at }; };
  const tight = s => s.replace(/\s*([{}[\]=+−×÷.,:?|])\s*/g, '$1').trim(), role = (V, k) => /^\d+$/.test(k) ? +k : V[k];
  // html = one of the patterns with these values: the name of each number, or null
  function byName(html, pats, V) {
    const T = tokens(html), { s, at } = nstr(T); if (T.some(t => t.t === 'o' && /[<>]/.test(t.v))) return null;
    for (const P of pats) { const p = tight(P), names = [...p.matchAll(/[{[](\w+)[}\]]/g)].map(m => m[1]); if (names.length !== at.length || names.some(n => role(V, n) == null)) continue;
      const full = p.replace(/\{(\w+)\}/g, (m, n) => `{${role(V, n)}}`), i0 = [...s.matchAll(/\[(\d*)\]/g)].map(m => m[1]); let j = 0; const f2 = full.replace(/\[(\w+)\]/g, (m, n) => { const e = i0[j++] === ''; return e ? '[]' : `[${role(V, n)}]`; });
      if (f2 === s) return { T, names: Object.fromEntries(at.map((x, i) => [x, names[i]])) }; }
    return null;
  }
  const wordsOf = (w, V) => w.T.map((t, i) => { const n = w.names[i]; return n === undefined || /^\d+$/.test(n) && !t.box ? t.raw : t.box ? box(t, role(V, n)) : fmt(role(V, n)); }).join('');
  // the shapes of a picture, one svg or some inside each other: { t: 'text' | 'rect' | 'line' | 'circle' | 'other', at (place in the html), ox (inner svg) }
  function shapes(html) {
    const o = []; const re = /<svg([^>]*)>|<\/svg>|<(rect|text|line|path|circle|polygon)\b([^>]*?)(?:\/>|>([^<]*)<\/\2>)/g; let m, last = 0, dep = 0, ox = 0, oy = 0;
    while ((m = re.exec(html))) { if (html.slice(last, m.index).trim()) return null; last = re.lastIndex;
      if (m[0][1] === 's') { dep++; if (dep > 2) return null; if (dep === 2) { ox = +at(m[0], 'x') || 0; oy = +at(m[0], 'y') || 0; if (+at(m[0], 'width') !== +(at(m[0], 'viewBox') || '').split(' ')[2]) return null; } continue; } if (m[0] === '</svg>') { dep--; ox = oy = 0; continue; }
      const a = k => +at(m[0], k), e = { t: m[2], i: m.index, raw: m[0], ox, oy, s: (m[4] || '').trim() };
      if (e.t === 'text') Object.assign(e, { x: a('x'), y: a('y'), f: a('font-size'), end: at(m[0], 'text-anchor') }); else if (e.t === 'rect') Object.assign(e, { x: a('x'), y: a('y'), w: a('width'), h: a('height'), rx: a('rx') || 0 }); else if (e.t === 'line') Object.assign(e, { x: a('x1'), y: a('y1'), x2: a('x2'), y2: a('y2') }); else if (e.t === 'circle') Object.assign(e, { x: a('cx'), y: a('cy'), r: a('r') });
      o.push(e); }
    return dep || html.slice(last).trim() ? null : o;
  }
  const wide = (v, f) => String(v).length * f * .57 + (v > 999 ? f * .27 : 0);
  // redraw: texts [[shape, pattern]] get the new values; marks [[x, y, name, size, room]]
  const drawTexts = (html, texts, V) => { let o = '', i = 0; texts.slice().sort((a, b) => a[0].i - b[0].i).forEach(([e, p]) => { o += html.slice(i, e.i) + e.raw.replace(/>[^<]*</, '>' + p.replace(/\{(\w+)\}/g, (m, n) => fmt(role(V, n))) + '<'); i = e.i + e.raw.length; }); return o + html.slice(i); };
  const textIs = (e, p, V) => e && e.t === 'text' && e.s === p.replace(/\{(\w+)\}/g, (m, n) => fmt(role(V, n)));
  const markOf = (e, V) => { const v = role(V, e.n), z = Math.min(e.f, e.room ? e.f * e.room / wide(v, e.f) : e.f); return ['t', +(e.end ? e.x - wide(v, z) / 2 : e.x).toFixed(1), +e.y.toFixed(1), fmt(v), 'r', Math.round(z)]; };
  const inBox = (r, n, f) => ({ x: r.x + r.w / 2 + r.ox, y: r.y + r.h / 2 + r.oy, n, f, room: r.w - 10 }), firstW = b => /\b(?:prompt|etxt|ctxt)\b/.test(b.cls);

  // a problem of 1 or 2 word blocks and at most 1 picture. M: { q, V(q), pats: [for the words], frame: [for the frame], pic(shapes, V) → { texts, marks } | null, ok, fix, talk(q, V), answers(V) }
  function readModel(p, M) {
    const V = M.V(M.q); if (!V) return null; const how = []; let texts = 0;
    for (const b of p.blocks) { const has = /<svg/.test(b.html);
      if (has) { if (!M.pic || how.some(h => h.pic)) return null; const S = shapes(b.html), r = S && M.pic(S, V); if (!r) return null; if (r.texts.some(([e, s]) => !textIs(e, s, V))) return null; how.push({ pic: true, html: b.html, texts: r.texts, marks: r.marks }); continue; }
      if (/<(?:img|table|aw-|canvas)|class="s(?:ch|pick)/.test(b.html)) return null; const w = byName(b.html, texts++ ? M.frame || [] : M.pats, V); if (!w) return null; how.push({ w }); }
    if (!how.some(h => h.pic) !== !M.pic) return null; const q = M.q; if (!(q.k = classOf(q))) return null; const G = gradeOf(p.grade);
    const ok = n => { const v = M.V(n); if (!v || M.ok && !M.ok(n, v)) return false; return how.every(h => !h.pic || h.texts.every(([e, s]) => [...s.matchAll(/\{(\w+)\}/g)].every(m => String(role(v, m[1])).length <= String(role(V, m[1])).length || e.room && wide(role(v, m[1]), e.f) <= e.room))); };
    const lad = ladder(q, G, ok, M.fix); if (!lad) return null;
    return { M, how, lad, ok, lv: lad.at + 1, lo: 1, hi: lad.list.length, key: q.a + q.op + q.b, harder: score(q.k) };
  }
  function makeModel(D, lv) {
    const { M, lad } = D, q0 = M.q, k = lad.list[Math.max(0, Math.min(lad.list.length - 1, lv - 1))], q = gen(q0, k, D.ok, 600); if (!q) return null; const V = M.V(q), pics = []; let n = -1;
    const blocks = D.how.map(h => { if (!h.pic) return wordsOf(h.w, V); n++; const m = h.marks.map(e => markOf(e, V)); if (m.length) pics.push([n, m, 1]); return drawTexts(h.html, h.texts, V); });
    const E = eqOf(q), w = M.talk(q, V), x = { key: q.a + q.op + q.b, harder: score(q.k), blocks, answers: M.answers(V, q), goal: w.goal, eqs: M.eqs(V, q), plain: E, tools: w.tools, talk: w };
    x.marks = { v: [] }; if (pics.length) x.marks.pic = { n: pics[0][0], m: pics[0][1], u: 1 }; return x;
  }
  const sumOf = p => { const t = tokens((p.blocks.find(firstW) || { html: '' }).html).filter(t => t.t !== 'h'); for (let i = 0; i + 2 < t.length; i++) if (t[i].t === 'n' && t[i + 1].t === 'o' && t[i + 2].t === 'n' && !t[i].box && !t[i + 2].box && /[×÷]/.test(t[i + 1].v) && Number.isInteger(t[i].v) && Number.isInteger(t[i + 2].v)) return { op: t[i + 1].v, a: t[i].v, b: t[i + 2].v }; return null; };
  const fullq = q => { q.r = val(q.op, q.a, q.b); if (q.op === '÷') q.rem = q.a % q.b; return q; }, list = a => a.length < 3 ? a.join(' and ') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];

  /* the parts of an answer (152 is 100 + 50 + 2) and of the number we divide */
  const digitParts = r => String(r).split('').map((d, i, l) => d * 10 ** (l.length - 1 - i)).filter(Boolean);
  function partsV(q, n) { if (q.rem) return null; let Q = digitParts(q.r); if (n === 2 && Q.length === 3) Q = [Q[0], q.r - Q[0]]; if (Q.length !== n) return null; const V = { a: q.a, b: q.b, r: q.r, n, Q, P: Q.map(x => x * q.b) }; let left = q.a; Q.forEach((x, i) => { V['q' + (i + 1)] = x; V['p' + (i + 1)] = x * q.b; left -= x * q.b; V['l' + (i + 1)] = left; }); return V; }
  function partTalk(q, V, area) {
    const { a, b, r, P, Q } = V, A = fmt(a), R = fmt(r), E = eqOf(q), D = P.map((p, i) => `${fmt(p)} ÷ ${b} = ${fmt(Q[i])}`), sum = `${Q.map(fmt).join(' + ')} = ${R}`, bad = Q[0] + (a - P[0]), show = [], T = {};
    T.best = [area ? { k: 'areamodel', mode: 'divide', area: a, b, a: '?', answer: r } : { k: 'partwhole', whole: a, parts: P }, { k: 'pvchart', cols: COLS(len(a)), digits: a }];
    let steps; if (area) { steps = []; let left = a; P.forEach((p, i) => { const t = `${b} × ${fmt(Q[i])} = ${fmt(p)}. ${fmt(left)} − ${fmt(p)} = ${fmt(left - p)}.`; steps.push(t); show.push([(i ? 'What is left? ' : `How many ${b}s fit in ${A}? `) + t, [`${b} × ${fmt(Q[i])} = ${fmt(p)}`, `${fmt(left)} − ${fmt(p)} = ${fmt(left - p)}`]]); left -= p; }); }
    else { steps = [`Break apart ${A} into ${list(P.map(fmt))}.`]; show.push([steps[0], [`${P.map(fmt).join(' + ')} = ${A}`]]); D.forEach((d, i) => { steps.push(d + '.'); show.push([`Divide ${fmt(P[i])} by ${b}. ${d}.`, D.slice(0, i + 1)]); }); }
    steps.push(`Add: ${sum}.`); show.push([`Add the parts. ${sum}.`, [sum]], [`So ${E}.`, [E]]);
    return { goal: `${A} ÷ ${b}`, intro: `In this problem we divide ${A} by ${b}.`, point: area ? `Find how many ${b}s fit, part by part: ${list(P.map((p, i) => `${b} × ${fmt(Q[i])} = ${fmt(p)}`))}. Add: ${sum}.` : `${A} is ${list(P.map(fmt))}. Divide each part by ${b}: ${list(D)}. Add: ${sum}.`, steps, idea: area ? `Take away a *big part* first. / Then ask what is left.` : `*Break apart* ${A}. / Divide each part by ${b}.`, last: `${A} ÷ ${b} = [${R}].`, ask: area ? `What is ${b} × ${fmt(Q[0])}? What is left?` : `What is ${fmt(P[0])} ÷ ${b}? What is ${fmt(P[1])} ÷ ${b}?`,
      no: `Writes ${fmt(bad)}: divides only the first part.`, fix: `Divide ${fmt(a - P[0])} by ${b} too. Then add.`, tier: `Give the first part: ${D[0]}. Students do the ${P.length > 2 ? 'other parts' : 'next part'}.`, why: `${P.map(fmt).join(' + ')} = ${A}, so we can divide each part and add.`, hands: [`Show ${A} with place value counters.`, `Make ${P.length} parts: ${list(P.map(fmt))}.`, `Share each part into ${b} equal groups.`],
      draw: area ? ['Draw a rectangle. Split it into parts.', `Write ${b} on the left side.`, `Write ${list(P.map(fmt))} inside. Write each answer part on top.`] : [`Write ${A} in a circle.`, `Draw a line to each part: ${list(P.map(fmt))}.`, `Divide each part by ${b}. Add.`], show, tools: { best: T.best, hands: [T.best[1]], see: [T.best[0]] } };
  }
  function areaDiv(p) {
    const q = sumOf(p); if (!q || q.op !== '÷' || !/area model/i.test(p.blocks[0].html)) return null; fullq(q); const n = digitParts(q.r).length; if (q.rem || n < 2 || n > 3) return null;
    return { q, V: withM(x => partsV(x, n)), pats: ['Find {a} ÷ {b}. Use the area model.', 'Find {a} ÷ {b}. Use the area model. Check: multiply back.'], frame: ['{a} ÷ {b} = [r]'], talk: (x, V) => partTalk(x, V, true), answers: V => [`${fmt(V.r)} (${V.Q.map(fmt).join(' + ')})`], eqs: (V, x) => [eqOf(x), ...V.Q.map((z, i) => `${V.b} × ${fmt(z)} = ${fmt(V.P[i])}`)],
      ok: (x, V) => (x.r !== 11 && x.r !== 111 || q.r === x.r) && !(q.b > 9 && V.q1 === 10 && digitParts(q.r)[0] !== 10) && String(x.r).replace(/[1-9]/g, '1') === String(q.r).replace(/[1-9]/g, '1') && (x.b < 10) === (q.b < 10) && !(gradeOf(p.grade) < 5 && x.b > 9),
      pic(S, V) {
        const texts = [], marks = []; let i = 0; const T = s => { if (!textIs(S[i], s, V)) return false; if (/\{/.test(s)) texts.push([S[i], s]); i++; return true; }, blank = (n, f) => { const l = S[i]; if (!l || l.t !== 'line' || l.y !== l.y2) return false; marks.push({ x: (l.x + l.x2) / 2 + l.ox, y: l.y - f * .5 + l.oy, n, f, room: l.x2 - l.x + 16 }); i++; return true; };
        if (S[0].t === 'rect' && S[0].rx) { i++; if (!T('MULTIPLES OF {b}')) return null; for (const k of [1, 2, 5, 10]) { if (!T(`{b} × {${k}} = {m${k}}`)) return null; } if (!T('{b} × {q1} = {p1}')) return null; }
        if (!T('{b}')) return null; for (let k = 1; k <= n; k++) { if (!S[i] || S[i].t !== 'rect') return null; i++; const rw = S[i - 1].w - 14; for (const e of [S[i], S[i + 1]]) if (e && e.t === 'text') e.room = rw; if (!T(`{q${k}}`) && !blank('q' + k, 44) || !T(`{p${k}}`) && !blank('p' + k, 44)) return null; }
        for (let k = 1; k <= n; k++) { if (k > 1 && !T('+')) return null; if (!T(`{q${k}}`) && !blank('q' + k, 44)) return null; } if (!T('=')) return null; if (S[i] && S[i].t === 'rect') { i++; if (!T('{r}')) return null; } else if (!blank('r', 44)) return null;
        if (!T('What is left?')) return null; const top = S[i]; const side = S.slice(i).find(e => e.t === 'rect'); if (!side || !T('{a}') || top.end !== 'end') return null; S.slice(i - 1).forEach(e => { if (e.t === 'text' && e.end === 'end') e.room = side.w - 14; }); const right = (y, n) => marks.push({ x: top.x + top.ox, y: y - 44 * .35 + top.oy, n, f: 44, end: true, room: side.w - 14 });
        for (let k = 1; k <= n; k++) { if (!S[i] || S[i].t !== 'rect') return null; i++; const y = S[i] && S[i].y; if (!T('−')) return null; if (!T(`{p${k}}`)) right(y, 'p' + k); if (!S[i] || S[i].t !== 'line') return null; i++; if (!T(`{l${k}}`)) right(y + 49.3, 'l' + k); }
        return i === S.length ? { texts, marks } : null;
      } };
  }
  // V for the multiples of the area picture: b × 1, 2, 5, 10
  const withM = f => x => { const V = f(x); if (V) for (const k of [1, 2, 5, 10]) V['m' + k] = V.b * k; return V; };
  function partDiv(p) {
    const w = flat(p.blocks[0].html), q = sumOf(p) || (m => m && { op: '÷', a: num(m[1]), b: num(m[2]) })(/([\d,]+)(?: into .*?)?(?:\.| to) (?:Then )?divide by (\d+)/i.exec(w)); if (!q || q.op !== '÷' || q.b > 9) return null; fullq(q); if (q.rem) return null;
    const S0 = p.blocks.some(b => /<svg/.test(b.html)), circles = (p.blocks.map(b => b.html).join('').match(/<circle/g) || []).length, eqn = (flat((p.blocks[p.blocks.length - 1] || {}).html || '').match(/÷/g) || []).length; let n = S0 ? circles - 1 : eqn - 1; if (n < 2 || n > 3) return null; if (digitParts(q.r).length < n) return null;
    const eqs = Array.from({ length: n }, (_, i) => [`{p${i + 1}} ÷ {b} = [q${i + 1}]`, `[p${i + 1}] ÷ {b} = [q${i + 1}]`]);
    const plus = Array.from({ length: n }, (_, i) => `{p${i + 1}}`).join(' + '); let blankP = false;
    return { q, V: x => partsV(x, n), ok: (x, V) => (x.r !== 11 || q.r === 11) && x.r !== 111 && (S0 || len(x.a) <= len(q.a)) && len(x.r) === len(q.r) && (n === 3 || digitParts(x.r).length === digitParts(q.r).length || len(q.r) < 3) && V.P.every(z => z !== x.a) && V.P.every((z, i) => !i || z < V.P[0] * 10),
      pats: ['Find {a} ÷ {b}.', 'Complete. Find {a} ÷ {b}.', 'Find {a} ÷ {b}. Divide each part.', 'Find {a} ÷ {b}. Break apart.', 'Find {a} ÷ {b}. Break apart into parts {b} divides.', 'Use a part-whole model: {a} ÷ {b}.', 'Break apart {a}. Then divide by {b}.', 'N breaks apart {a} into {p1} and {p2} to divide by {b}. Complete.', `Find {a} ÷ {b}. Use {a} = ${plus}.`],
      frame: ['{a} ÷ {b} = [r]', eqs.map(e => e[0]).join('') + '{a} ÷ {b} = [r]', eqs.map(e => e[1]).join('') + '{a} ÷ {b} = [r]'], talk: (x, V) => partTalk(x, V), eqs: (V, x) => [eqOf(x), ...V.P.map((z, i) => `${fmt(z)} ÷ ${V.b} = ${fmt(V.Q[i])}`)],
      answers: V => S0 && circles === n + 1 && p.blocks.length === 2 ? [`${blankP ? list(V.P.map(fmt)) + '. ' : ''}${V.Q.map(fmt).join(' + ')} = ${fmt(V.r)}`] : [...V.Q.map(fmt), fmt(V.r)],
      pic: S0 && function (S, V) {
        const C = S.filter(e => e.t === 'circle'), R = S.filter(e => e.t === 'rect'), X = S.filter(e => e.t === 'text'), texts = [], marks = [], used = new Set(); if (C.length !== n + 1 || S.some(e => e.t === 'path')) return null;
        for (let i = 0; i <= n; i++) { const c = C[i], t = X.find(e => Math.abs(e.x - c.x) < 2 && Math.abs(e.y - c.y) < c.r * .6), nm = i ? 'p' + i : 'a'; if (t) { used.add(t); t.room = c.r * 1.75; texts.push([t, `{${nm}}`]); } else if (!i) return null; else { blankP = true; marks.push({ x: c.x, y: c.y, n: nm, f: i && X[0].f, room: c.r * 1.75 }); } }
        const rest = X.filter(e => !used.has(e)).map(e => e.s).join(' '); if (!R.length) return rest ? null : { texts, marks };
        if (n !== 2 || R.length !== 5 || rest !== `÷ ${V.b} ÷ ${V.b} + =`) return null; X.filter(e => /^÷/.test(e.s)).forEach(e => texts.push([e, '÷ {b}'])); R.forEach((r, i) => marks.push(inBox(r, ['q1', 'q2', 'q1', 'q2', 'r'][i], 30))); return { texts, marks };
      } };
  }

  /* 2 steps: a × 20 is a × 2 × 10; a ÷ 6 is a ÷ 2 ÷ 3 */
  const PAIR = { 4: [2, 2], 6: [2, 3], 8: [2, 4], 9: [3, 3], 12: [3, 4], 14: [2, 7], 15: [3, 5], 16: [2, 8], 18: [3, 6], 21: [3, 7], 24: [4, 6], 27: [3, 9], 28: [4, 7], 32: [4, 8], 35: [5, 7], 36: [4, 9], 42: [6, 7], 45: [5, 9], 48: [6, 8], 54: [6, 9], 56: [7, 8], 63: [7, 9], 72: [8, 9] };
  function chain(p) {
    const pb = p.blocks.find(b => /<svg/.test(b.html)); if (!pb) return null; const S = shapes(pb.html); if (!S) return null; const X = S.filter(e => e.t === 'text'), R = S.filter(e => e.t === 'rect'); if (X.length !== 3 || !/^[\d,]+$/.test(X[0].s) || R.length < 2 || R.length > 3 || S.some(e => e.t === 'circle')) return null;
    const m1 = /^([×÷]) (\d+)$/.exec(X[1].s), m2 = /^([×÷]) (\d+)$/.exec(X[2].s); if (!m1 || !m2 || m1[1] !== m2[1]) return null; const op = m1[1], a = num(X[0].s), f1 = +m1[2], f2 = +m2[2], t1 = /^10+$/.test(f1), t2 = /^10+$/.test(f2); if (t1 && t2) return null; const ten = t1 ? f1 : t2 ? f2 : 0;
    const q = ten ? { op, a: op === '÷' ? a / ten : a, b: t1 ? f2 : f1 } : { op, a, b: f1 * f2 }; if (!Number.isInteger(q.a) || !ten && op === '×') return null; fullq(q); if (q.rem) return null; if (!ten && !(PAIR[q.b] && PAIR[q.b].join() === [f1, f2].join())) return null;
    const V = x => { const g = ten ? t1 ? [ten, x.b] : [x.b, ten] : PAIR[x.b]; if (!g || x.b < 2 || x.rem) return null; const v = { op, f1: g[0], f2: g[1], b: g[0] * g[1], a: ten && op === '÷' ? x.a * ten : x.a }; v.m = val(op, v.a, v.f1); v.r = val(op, v.m, v.f2); return Number.isInteger(v.a / 1) && (op === '×' || v.m * v.f1 === v.a && v.r * v.f2 === v.m) ? v : null; };
    const o = op, W = R.slice(-2), big = R.length === 3; if (big) X[0].room = R[0].w - 14; const Eq = v => `${fmt(v.a)} ${o} ${v.b} = ${fmt(v.r)}`;
    return { q, V, pats: ['{a} ' + o + ' {b}', 'Find it in {2} steps.', `Find {a} ${o} {b} in {2} steps.`, `Show the {2} steps for {a} ${o} {b}.`, `Find {a} ${o} {b}. Divide by {f1}, then by {f2}.`, 'Complete. {b} = {f1} × {f2}.'], frame: [`{a} ${o} {b} = [r]`],
      ok: (x, v) => wide(v.a, X[0].f) <= Math.max(wide(a, X[0].f), big ? R[0].w - 14 : 0) && [v.m, v.r].every((z, i) => wide(z, 30) <= W[i].w + 14) && len(v.r) <= 4 && len(v.a) <= 4 && v.m !== v.r,
      pic: (s, v) => { void v; const Y = s.filter(e => e.t === 'text'), Z = s.filter(e => e.t === 'rect').slice(-2); if (big) Y[0].room = X[0].room; return { texts: [[Y[0], '{a}'], [Y[1], o + ' {f1}'], [Y[2], o + ' {f2}']], marks: Z.map((r, i) => inBox(r, i ? 'r' : 'm', 30)) }; },
      answers: v => [`${fmt(v.m)}, then ${fmt(v.r)}`], eqs: v => [Eq(v), `${fmt(v.a)} ${o} ${v.f1} = ${fmt(v.m)}`, `${fmt(v.m)} ${o} ${v.f2} = ${fmt(v.r)}`],
      talk(x, v) { const A = fmt(v.a), s1 = `${A} ${o} ${v.f1} = ${fmt(v.m)}`, s2 = `${fmt(v.m)} ${o} ${v.f2} = ${fmt(v.r)}`, E = Eq(v), verb = o === '×' ? 'Multiply' : 'Divide', f = `${v.b} = ${v.f1} × ${v.f2}`, tool = [o === '÷' && v.b < 10 ? { k: 'column', op: '÷', a: v.a, b: v.b, mode: 'steps', layout: 'short' } : { k: 'pvchart', cols: COLS(len(Math.max(v.a, v.r, v.m))), digits: v.a }];
        return { goal: `${A} ${o} ${v.b}`, intro: `In this problem we ${verb.toLowerCase()} ${A} by ${v.b} in 2 steps.`, point: `${f}. So ${verb.toLowerCase()} by ${v.f1}, then by ${v.f2}${v.f1 === v.f2 ? ' again' : ''}. ${s1}. ${s2}.`, steps: [`${verb} by ${v.f1}: ${s1}.`, `${verb} by ${v.f2}: ${s2}.`, `Write ${fmt(v.m)}, then ${fmt(v.r)}.`], idea: `${f}. / ${verb} *2 times*.`, last: `${A} ${o} ${v.b} = [${fmt(v.r)}].`, ask: `What is ${A} ${o} ${v.f1}? What do we do next?`, no: `Writes ${fmt(v.m)} as the answer: stops after the first step.`, fix: `We need ${o} ${v.b}. ${verb} by ${v.f2} too.`, tier: `Give the first step: ${s1}. Students do the next step.`, why: `${f}, so ${o} ${v.f1} and then ${o} ${v.f2} is the same as ${o} ${v.b}.`,
          hands: [`Show ${A} with place value counters.`, `${verb} by ${v.f1}. Read the number.`, `${verb} by ${v.f2}. Read the answer.`], draw: [`Draw 3 boxes. Write ${A} in the first box.`, `Write ${o} ${v.f1} and ${o} ${v.f2} between the boxes.`, 'Fill the other boxes.'], show: [[`${v.b} is ${v.f1} × ${v.f2}. We do 2 steps.`, [f]], [`Step 1. ${s1}.`, [s1]], [`Step 2. ${s2}.`, [s1, s2]], [`So ${E}.`, [E]]], tools: { best: tool, hands: [{ k: 'pvchart', cols: COLS(len(Math.max(v.a, v.r, v.m))), digits: v.a }], see: tool } }; } };
  }

  /* a × b in parts: a table of tens and ones, or the sums for each part */
  function mulTalk(E, A, B, D, P, R, split) {   // D: ['30 × 20 = 600', ...], P: the parts
    const sum = `${P.map(fmt).join(' + ')} = ${fmt(R)}`, bad = P[0] + P[P.length - 1], col = { k: 'areamodel', a: A, b: B, split: 'place' }, pv = { k: 'pvchart', cols: COLS(len(R)), digits: R };
    return { goal: `${A} × ${B}`, intro: `In this problem we multiply ${A} by ${B}.`, point: `${split} Multiply each part: ${list(D)}. Add: ${sum}.`, steps: [split, ...D.map(d => d + '.'), `Add: ${sum}.`], idea: '*Multiply each part*. / Then add the parts.', last: `${A} × ${B} = [${fmt(R)}].`, ask: `What is ${D[0].split(' = ')[0]}? What is ${D[1].split(' = ')[0]}?`,
      no: P.length > 2 ? `Writes ${fmt(bad)}: finds only ${fmt(P[0])} and ${fmt(P[P.length - 1])}.` : `Writes ${fmt(P[0])}: forgets the second part.`, fix: P.length > 2 ? 'There are 4 parts. Find each part.' : `Find ${D[1].split(' = ')[0]} too. Then add.`, tier: `Give the first part: ${D[0]}. Students find the ${P.length > 2 ? 'other parts' : 'other part'}.`, why: `${split} All the parts together make ${A} × ${B}.`, hands: ['Draw a big rectangle on paper.', 'Cut it into the parts.', 'Find each part. Add them.'], draw: ['Draw a rectangle. Split it into the parts.', 'Write the tens and ones on the sides.', 'Write the answer in each part. Add.'],
      show: [[split, [split.replace(/^.*?(\d+) is (\d+) and (\d+)\..*$/, '$1 = $2 + $3')]], ...D.map((d, i) => [d + '.', D.slice(0, i + 1)]), [`Add the parts. ${sum}.`, [sum]], [`So ${E}.`, [E]]], tools: { best: [col, pv], hands: [pv], see: [col] } };
  }
  function areaMul(p) {
    const q = sumOf(p); if (!q || q.op !== '×' || q.a < 11 || q.b < 11 || q.a > 99 || q.b > 99 || !p.blocks.some(b => /<svg/.test(b.html))) return null; fullq(q);
    const V = x => { const o = { a: x.a, b: x.b, r: x.r, at: x.a - x.a % 10, ao: x.a % 10, bt: x.b - x.b % 10, bo: x.b % 10 }; if (!o.ao || !o.bo || x.a < 10 || x.b < 10) return null; o.w = o.at * o.bt; o.x = o.ao * o.bt; o.y = o.at * o.bo; o.z = o.ao * o.bo; return o; };
    return { q, fix: true, V, ok: (x, v) => v.ao > 0 && v.bo > 0, pats: ['Find {a} × {b}. Complete the area model.', 'Use the area model: {a} × {b}.'], frame: ['Total: [r]', '[w] + [x] + [y] + [z] = [r]'], answers: v => [`${[v.w, v.x, v.y, v.z].map(fmt).join(' + ')} = ${fmt(v.r)}`], eqs: (v, x) => [eqOf(x)],
      talk: (x, v) => mulTalk(eqOf(x), x.a, x.b, [`${v.at} × ${v.bt} = ${fmt(v.w)}`, `${v.ao} × ${v.bt} = ${v.x}`, `${v.at} × ${v.bo} = ${v.y}`, `${v.ao} × ${v.bo} = ${v.z}`], [v.w, v.x, v.y, v.z], x.r, `${x.a} is ${v.at} and ${v.ao}. ${x.b} is ${v.bt} and ${v.bo}.`),
      pic(S, v) { const c = S.filter(e => e.t === 'rect' && !e.rx), X = S.filter(e => e.t === 'text'), texts = [], marks = []; if (c.length !== 9 || S.some(e => !/rect|text/.test(e.t))) return null; const N = ['×', '{at}', '{ao}', '{bt}', 'w', 'x', '{bo}', 'y', 'z']; let n = 0;
        for (let i = 0; i < 9; i++) { const r = c[i], t = X.find(e => e.x > r.x && e.x < r.x + r.w && e.y > r.y && e.y < r.y + r.h), s = N[i].length === 1 && i ? `{${N[i]}}` : N[i]; if (t) { n++; texts.push([t, s]); } else if (N[i].length > 1 || !i) return null; else marks.push(Object.assign(inBox(r, N[i], X[0].f * .95), { room: r.w - 26 })); }
        void v; return n === X.length ? { texts, marks } : null; } };
  }
  function splitMul(p) {
    if (p.blocks.length !== 2 || p.blocks.some(b => /<svg/.test(b.html))) return null; const q = sumOf(p); if (!q || q.op !== '×') return null; fullq(q); const twelve = q.b === 12, teenA = !twelve && q.a > 10 && q.a < 20 && q.b < 10; if (!twelve && !teenA) return null;
    const V = x => { const o = { a: x.a, b: x.b, r: x.r }; if (twelve) { if (x.b !== 12 || x.a < 2 || x.a > 9) return null; o.o = 2; o.x = x.a * 10; o.y = x.a * 2; } else { if (x.a < 11 || x.a > 19 || x.b > 9) return null; o.o = x.a - 10; o.x = 10 * x.b; o.y = o.o * x.b; } return o; };
    return { q, V, fix: teenA, pats: twelve ? ['Find {a} × {12}. Break apart {12} into {10} and {2}.', 'Find {a} × {12}. Split {12} into {10} + {2}.'] : ['Work out {a} × {b}. Break apart {a} into {10} and {o}.', 'Find {a} × {b}. Break apart {a} into {10} and {o}.'],
      frame: twelve ? ['{a} × {10} = [x]{a} × {2} = [y]{a} × {12} = [r]', '{a} × {10} + {a} × {2} = [x] + [y] = [r]'] : ['{10} × {b} = [x]{o} × {b} = [y][x] + [y] = [r]'], answers: (v) => [`${v.x} + ${v.y} = ${v.r}`], eqs: (v, x) => [eqOf(x), `${v.x} + ${v.y} = ${v.r}`],
      talk: (x, v) => mulTalk(eqOf(x), x.a, x.b, twelve ? [`${x.a} × 10 = ${v.x}`, `${x.a} × 2 = ${v.y}`] : [`10 × ${x.b} = ${v.x}`, `${v.o} × ${x.b} = ${v.y}`], [v.x, v.y], x.r, twelve ? '12 is 10 and 2.' : `${x.a} is 10 and ${v.o}.`) };
  }

  /* a fact you know: 3 × 4 = 12, so 3 × 40 = 120. Every other sum is the fact with one number 10, 100 or 1,000 times as big */
  function known(p) {
    const rows = [], how = []; let words = '';
    for (const b of p.blocks) { if (/<(?:svg|img|table|aw-|canvas)|class="s(?:ch|pick)|\bfrac\b/.test(b.html)) return null; const T = tokens(b.html), I = T.map((t, i) => i).filter(i => T[i].t !== 'h'), use = {}; let last = 0;
      for (let j = 0; j < I.length; j += 5) { const [x, o, y, e, z] = I.slice(j, j + 5).map(i => T[i]); if (!z || x.t !== 'n' || o.t !== 'o' || !/[×÷]/.test(o.v) || y.t !== 'n' || e.v !== '=' || z.t !== 'n' || x.box || y.box || ![x.v, y.v].every(Number.isInteger)) return null; const r = val(o.v, x.v, y.v); if (o.v === '÷' && x.v % y.v || z.v != null && z.v !== r || z.v == null && !z.box) return null; if (flat(T.slice(I[j] + 1, I[j + 4]).filter(t => t.t === 'h').map(t => t.raw).join(''))) return null;
        const n = rows.push({ op: o.v, a: x.v, b: y.v, r, box: !!z.box }) - 1; use[I[j]] = [n, 'a']; use[I[j + 2]] = [n, 'b']; use[I[j + 4]] = [n, 'r']; words += flat(T.slice(last, I[j]).filter(t => t.t === 'h').map(t => t.raw).join('')) + '@'; last = I[j + 4]; }
      words += flat(T.slice(last).filter(t => t.t === 'h').map(t => t.raw).join('')) + '|'; how.push({ T, use }); }
    words = words.replace(/[★☆]/g, '').replace(/\s+/g, ''); if (!/^(?:Use@\.\|@+\||@\.Useit\.\|@+\||@[,.][Ss]o@\.?\||Use@\.\|Iknow:@+\|)$/.test(words)) return null;
    const g = rows.filter(r => !r.box), base = g[0]; if (!base || g.some(r => r.op !== base.op || r.a !== base.a || r.b !== base.b)) return null; const NT = [1, 10, 100, 1000, 2, 3], mult = base.op === '×', A = mult ? base.a : base.r, B = base.b, C = mult ? base.r : base.a; if (A === B || A < 2 || B < 2) return null; let fixB = false;
    // each row from the fact: [form, times the first number, times the second]
    const rel = []; for (const r of rows) { let f = null; const go = (form, X, Y) => { if (f) return; for (const s of NT.concat(101)) for (const t of NT) if (!f && r.a === X * s && r.b === Y * t && (s === 1 || t === 1) && (s < 100 || s !== 101 || form[0] === 'd' && len(C) === 2 && len(form === 'dA' ? B : A) === 1)) f = [form, s, t]; };
      if (r.op === '×') { go('AB', A, B); go('BA', B, A); } else { go('dB', C, B); go('dA', C, A); } if (!f) return null; const odd = x => x === 2 || x === 3; if (odd(f[1]) || odd(f[2])) { if (f[0] !== 'AB' && f[0] !== 'dB' || odd(f[1])) return null; fixB = true; } rel.push(f); }
    if (rows.every(r => !r.box)) return null; const q = { op: base.op, a: base.a, b: base.b, r: base.r, rem: 0 }; if (!(q.k = classOf(q))) return null;
    const mk = x => { const a = x.op === '×' ? x.a : x.r, b = x.b, c = x.op === '×' ? x.r : x.a, out = rel.map(([f, s, t], i) => { const o = { op: rows[i].op, a: (f === 'AB' ? a : f === 'BA' ? b : c) * s, b: (f === 'AB' || f === 'dB' ? b : a) * t }; o.rem = o.op === '÷' ? o.a % o.b : 0; o.r = val(o.op, o.a, o.b); return o.rem || rel[i][1] === 101 && (len(c) !== 2 || len(f === 'dB' ? a : b) !== 1) ? null : o; }); return out.some(o => !o) ? null : out; };
    const ok = x => x.a !== x.b && (!fixB || x.b === B) && (x.op === '×' ? x.a : x.r) !== x.b && !!mk(x) && (!(gradeOf(p.grade) < 4) || mk(x).every((o, i) => len(o.a) <= len(rows[i].a) + 1)) && len(x.r) <= len(q.r) + 1 && mk(x).every((o, i) => o.op === '×' || o.b < 11 || o.b <= rows[i].b) && (gradeOf(p.grade) > 3 || Math.max(x.op === '×' ? x.a : x.r, x.b) < 13 || Math.max(x.a, x.b) <= Math.max(q.a, q.b)) && [x.op === '×' ? x.a : x.r, x.b].every(v => v % 10 || !(A % 10 && B % 10)); if (!ok(q)) return null;
    const lad = ladder(q, gradeOf(p.grade), ok); if (!lad) return null; return { q, lad, ok, how, rel, mk, rows, lv: lad.at + 1, lo: 1, hi: lad.list.length, key: q.a + q.op + q.b, harder: score(q.k) };
  }
  function makeKnown(D, lv) {
    const q = gen(D.q, D.lad.list[Math.max(0, Math.min(D.lad.list.length - 1, lv - 1))], D.ok, 600); if (!q) return null; const N = D.mk(q), fact = eqOf(q), mult = q.op === '×', A = mult ? q.a : q.r, B = q.b, C = mult ? q.r : q.a;
    const blocks = D.how.map(h => h.T.map((t, i) => { const u = h.use[i]; if (!u) return t.raw; const v = N[u[0]][u[1]]; return t.box ? box(t, v) : fmt(v); }).join(''));
    const T = D.rows.map((r, i) => r.box ? i : -1).filter(i => i >= 0), say1 = i => { const [f, s, t] = D.rel[i], o = N[i], b0 = f === 'AB' ? [A, B, C, '×'] : f === 'BA' ? [B, A, C, '×'] : f === 'dB' ? [C, B, A, '÷'] : [C, A, B, '÷'], fe = `${fmt(b0[0])} ${b0[3]} ${fmt(b0[1])} = ${fmt(b0[2])}`, times = x => `${fmt(x)} times as big`;
      const same = fe === fact ? '' : `${fe}, from the same fact. `; if (s === 101) return `${fmt(o.a)} is ${fmt(b0[0] * 100)} and ${b0[0]}. ${fmt(b0[2] * 100)} + ${b0[2]} = ${fmt(o.r)}.`; if (s === 1 && t === 1) return `${eqOf(o)}, from the same fact.`;
      return same + (s > 1 ? `${fmt(o.a)} is ${fmt(s)} times ${fmt(b0[0])}. So the answer is ${times(s)}: ${eqOf(o)}.` : b0[3] === '×' ? `${fmt(o.b)} is ${fmt(t)} times ${fmt(b0[1])}. So the answer is ${times(t)}: ${eqOf(o)}.` : `${fmt(o.b)} is ${fmt(t)} times ${fmt(b0[1])}. So divide the answer by ${t}: ${eqOf(o)}.`); };
    const E = T.map(i => eqOf(N[i])), steps = [`Read the fact: ${fact}.`, ...T.map(say1)], f0 = N[T[0]], s0 = D.rel[T[0]], k = Math.max(s0[1], s0[2]), down = s0[2] > 1 && f0.op === '÷', last = `${fmt(f0.a)} ${f0.op} ${fmt(f0.b)}`;
    const b1 = s0[0] === 'AB' ? [A, B, C] : s0[0] === 'BA' ? [B, A, C] : s0[0] === 'dB' ? [C, B, A] : [C, A, B], old = s0[1] > 1 ? b1[0] : b1[1], now = s0[1] > 1 ? f0.a : f0.b;
    const tool = [{ k: 'areamodel', a: A, b: B, split: 'place' }, { k: 'pvchart', cols: COLS(len(Math.max(f0.a, f0.r))), digits: Math.max(f0.a, f0.r) }]; if (!mult) tool.shift();
    const w = { goal: T.slice(0, 2).map(i => `${fmt(N[i].a)} ${N[i].op} ${fmt(N[i].b)}`).join(' and '), intro: `In this problem we use the fact ${fact}.`, point: `We know ${fact}. ${say1(T[0])}${T.length > 1 ? ' Do the same for each one.' : ''}`, steps, idea: `*Use the fact* ${fact}.`, last: `${last} = [${fmt(f0.r)}].`, ask: k > 1 && k !== 101 ? `What is the same? How many times ${fmt(old)} is ${fmt(now)}?` : 'What is the same? What is different?',
      no: k === 1 ? `Writes ${fmt(Math.abs(f0.a - f0.b))}: takes away, does not divide.` : `Writes ${fmt(b1[2])}: does not change the answer.`, fix: down ? `We divide by a bigger number. The answer gets smaller.` : k > 1 ? `One number is ${k === 101 ? 'bigger' : fmt(k) + ' times as big'}. So the answer gets bigger too.` : 'The fact has the same 3 numbers. Use it.', tier: `Write the fact on top. Write ${last} under it. Ask what changed.`, why: down ? `A number shared into more groups gives less in each group.` : k === 1 ? 'A multiplication and its divisions use the same 3 numbers.' : k === 101 ? 'We can divide each part and add.' : f0.op === '÷' ? `When there is ${fmt(k)} times as much to share, each group gets ${fmt(k)} times as much.` : `When one number is ${fmt(k)} times as big, the answer is ${fmt(k)} times as big.`,
      hands: [`Show ${mult ? `${A} × ${B}` : `${fmt(C)} ÷ ${B}`} with counters.`, k === 1 ? 'Use the same counters for the new sum.' : down ? `Now share into ${f0.b} groups.` : k === 101 ? `Now show ${fmt(f0.a)}.` : s0[1] % 10 && s0[2] % 10 ? `Now use ${k} times as many counters.` : `Now each counter is worth ${fmt(k)} times as much.`, `Read the new answer: ${fmt(f0.r)}.`], draw: [`Write ${fact}.`, 'Write the new sum under it.', 'Ring the number that changed.'], show: [[`We know ${fact}.`, [fact]], ...T.map((i, j) => [say1(i), [fact].concat(E.slice(Math.max(0, j - 2), j + 1))]), [`So ${E[E.length - 1]}.`, E.slice(-4)]], tools: { best: tool, hands: [tool[tool.length - 1]], see: [tool[0]] } };
    return { key: q.a + q.op + q.b, harder: score(q.k), blocks, answers: T.map(i => fmt(N[i].r)), goal: w.goal, eqs: [fact, ...E], plain: E.join('; '), marks: { v: [] }, tools: w.tools, talk: w };
  }
  const model = f => p => { const M = f(p); if (M) M.q.free = true; return M && readModel(p, M); };

  const FAMS = [[readSums, makeSums], ...[areaDiv, partDiv, chain, areaMul, splitMul].map(f => [model(f), makeModel]), [known, makeKnown]];
  C.kit('written', { read(p) { for (const [r, m] of FAMS) { const D = r(p); if (D) { D.maker = m; return D; } } return null; }, make: (D, lv) => D.maker(D, lv) });
});
