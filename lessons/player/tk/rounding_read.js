/* Rounding tool, part 1: what does the problem ask? (tk/rounding.js draws it.) Words in, a plan out; no pictures here.
   AwsajRoundRead.read(text, answer) -> null, or
     { kind: 'one',   items: [it] }                  "Round 6,482 to the nearest 100."
     { kind: 'list',  items: [it, ...], target }      several numbers, one after another ("4,996 -> ... 2,006 -> ...")
     { kind: 'table', items: [it, ...] }              one number to several places
     { kind: 'est',   op, items: [it, ...], ans, ansS, claim }   round each number, then + − × ÷ (34 + 44, 29 × 59)
     { kind: 'ests',  rows: [est, ...] }              several estimates (which is about 600?)
   it = item(raw, e): one number and the place 10^e it is rounded to. All the digit work is on whole-number strings
   (BigInt), so 2.675 or 1,234,567.895 never pick up a binary rounding error.
   The problem's own answer is the judge: a plan whose results are not in the answer is dropped (null), so the tool never
   shows something that disagrees with the lesson. */
(function () {
  'use strict';
  const WORD = { ten: 1, tens: 1, hundred: 2, hundreds: 2, thousand: 3, thousands: 3, 'ten thousand': 4, 'hundred thousand': 5, million: 6, 'whole number': 0, whole: 0, one: 0, ones: 0,
    riyal: 0, dollar: 0, tenth: -1, tenths: -1, hundredth: -2, hundredths: -2, thousandth: -3, thousandths: -3 };
  const NAME = { '-3': ['thousandth', 'thousandths'], '-2': ['hundredth', 'hundredths'], '-1': ['tenth', 'tenths'], 0: ['one', 'ones'], 1: ['ten', 'tens'], 2: ['hundred', 'hundreds'], 3: ['thousand', 'thousands'],
    4: ['ten thousand', 'ten thousands'], 5: ['hundred thousand', 'hundred thousands'], 6: ['million', 'millions'], 7: ['ten million', 'ten millions'] };
  const NUM = '(?:(?:QR|\\$)\\s?)?\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?(?!\\d)|QR\\s*\\d+\\s+and\\s+\\d+\\s*dh|(?:(?:QR|\\$)\\s?)?\\d+(?:\\.\\d+)?';
  const PL = '1,?000,?000|100,?000|10,?000|1,?000|100|10|hundred thousand|ten thousand|million|thousandth|hundredth|tenth|thousand|hundred|ten|whole number|whole|one|riyal|dollar';
  const place = s => { s = String(s).toLowerCase().replace(/,/g, ''); if (/^1(0+)$/.test(s)) return s.length - 1; return WORD[s] != null ? WORD[s] : null; };
  const comma = w => w.replace(/\B(?=(\d{3})+$)/g, ',');
  const name = (e, n) => (NAME[e] || ['', ''])[n === 1 ? 0 : 1];
  const placeLabel = (e, pre) => e === 0 ? (pre === 'QR ' ? 'riyal' : 'whole number') : e > 0 ? comma('1' + '0'.repeat(e)) : name(e, 1);

  // the parts of a number as written: prefix, whole digits, decimal digits
  function parse(raw) {
    raw = String(raw).trim(); let pre = '', s = raw;
    const qr = /^QR\s*(\d+)\s+and\s+(\d+)\s*dh$/i.exec(raw);
    if (qr) { pre = 'QR '; s = qr[1] + '.' + ('0' + qr[2]).slice(-2); }
    else if (/^QR/i.test(raw)) { pre = 'QR '; s = raw.replace(/^QR\s*/i, ''); } else if (/^\$/.test(raw)) { pre = '$'; s = raw.replace(/^\$\s*/, ''); }
    s = s.replace(/,/g, ''); if (!/^\d+(\.\d+)?$/.test(s)) return null;
    let [w, d = ''] = s.split('.'); w = w.replace(/^0+(?=\d)/, ''); return { pre, w, d };
  }
  /* one number to round: digits by place (dig[2] = the hundreds digit), the neighbor, up or rest, the rounded number with
     its zeros (full: 5.00) and as we write it (ansS: 5), the two neighbors on the number line and halfway */
  function item(raw, e) {
    const p = parse(raw); if (!p) return null; const { pre, w, d } = p;
    if (e - 1 < -d.length || e > w.length || e > 7) return null;       // no digit to look at, or 46 to the nearest 1,000
    const dig = {}; [...w].forEach((c, i) => { dig[w.length - 1 - i] = +c; }); [...d].forEach((c, i) => { dig[-1 - i] = +c; });
    const pad = e > w.length - 1; if (pad) dig[e] = 0;
    const n = BigInt(w + d), k = 10n ** BigInt(d.length + e), up = dig[e - 1] >= 5, loB = n / k * k, hiB = loB + k, r = up ? hiB : loB;
    const str = (v, dd) => { const t = v.toString().padStart(dd + 1, '0'); return comma(t.slice(0, t.length - dd)) + (dd ? '.' + t.slice(-dd) : ''); };
    // v (in units of the last digit) written to `keep` decimal places (its other decimals are 0)
    const wr = (v, keep) => { const t = str(v, d.length), [a, b = ''] = t.split('.'); return a + (keep > 0 ? '.' + b.slice(0, keep).padEnd(keep, '0') : ''); };
    const full = str(r, d.length), rd = {}; { const [a, b = ''] = full.replace(/,/g, '').split('.'); [...a].forEach((c, i) => { rd[a.length - 1 - i] = +c; }); [...b].forEach((c, i) => { rd[-1 - i] = +c; }); for (let k = Math.max(0, e); k >= -d.length; k--) if (rd[k] == null) rd[k] = 0; }
    const kd = Math.max(0, -e), midB = loB * 10n + k * 5n;              // halfway, one more decimal
    const mid = (() => { const t = midB.toString().padStart(d.length + 2, '0'), a = t.slice(0, t.length - d.length - 1), b = t.slice(-(d.length + 1)), nk = Math.max(0, 1 - e); return comma(a) + (nk ? '.' + b.slice(0, nk) : ''); })();
    return { raw: pre + comma(w) + (d ? '.' + d : ''), pre, w, d, e, dig, rd, pad, digit: dig[e], nb: dig[e - 1], up, top: Math.max(w.length - 1, e), bot: -d.length, full: pre + full, ansS: pre + wr(r, kd), lo: pre + wr(loB, kd), hi: pre + wr(hiB, kd), mid: pre + mid,
      f: Number(n - loB) / Number(k), half: (n - loB) * 2n === k, exact: n === loB, val: Number(r) / 10 ** d.length, carry: up && dig[e] === 9, same: false };
  }
  // a number an estimate keeps as it is (the 5 in 3,504 × 5)
  function keep(raw) { const p = parse(raw); if (!p) return null; const s = comma(p.w) + (p.d ? '.' + p.d : ''); return { raw: p.pre + s, pre: p.pre, w: p.w, d: p.d, ansS: p.pre + s, full: p.pre + s, val: +(p.w + (p.d ? '.' + p.d : '')), same: true, dig: {}, rd: {}, e: null }; }
  const val = raw => { const p = parse(raw); return p ? +(p.w + (p.d ? '.' + p.d : '')) : NaN; };
  // the place that turns raw into the number r (4,527 -> 4,500: hundreds), the biggest place first; r = raw: kept
  function toGet(raw, r) {
    const v = val(raw), g = val(r); if (!(v >= 0) || !(g >= 0)) return null; if (v === g) return keep(raw);
    const z = /^[1-9]\d*?(0*)$/.exec(String(g)), start = Number.isInteger(g) ? (z ? z[1].length : 7) : 0;
    for (let e = Math.min(7, Math.max(start, 0)); e >= -3; e--) { const x = item(raw, e); if (x && Math.abs(x.val - g) < 1e-9) return x; }
    return null;
  }
  const lead = raw => { const p = parse(raw); if (!p) return null; return p.w.length > 1 ? item(raw, p.w.length - 1) : p.d && +p.w > 0 ? item(raw, 0) : keep(raw); };
  const calc = (op, vs) => op === '+' ? vs.reduce((a, b) => a + b) : op === '−' ? vs.reduce((a, b) => a - b) : op === '×' ? vs.reduce((a, b) => a * b) : vs.reduce((a, b) => a / b);
  const show = v => { const s = String(+v.toFixed(6)), [a, b] = s.split('.'); return comma(a) + (b ? '.' + b : ''); };

  /* the words of a problem's box: no pictures, headings, number badges or topic tags; an answer box is □. boxes = what the
     answer boxes hold (a sheet has no .answer) */
  function words(el) {
    if (!el) return { text: '', answer: '', boxes: '' };
    const sp = c => { c.querySelectorAll('svg, canvas, style, script').forEach(x => x.remove()); c.querySelectorAll('div, p, li, td, th, h1, h2, h3, h4, br, button, .opt, .nw').forEach(x => x.after(document.createTextNode(' ')));
      // choices side by side ("234" "235" "239") are separate numbers
      c.querySelectorAll('span[class], b[class], i[class]').forEach(x => { const y = x.nextElementSibling; if (y && y.className === x.className && x.nextSibling === y) x.after(document.createTextNode(' ')); });
      return c.textContent.replace(/\s+/g, ' ').trim(); };
    const ANS = '.answer, li > .a, .aval', an = el.querySelector(ANS) || (el.closest && el.closest('section') && el.closest('section').querySelectorAll('.answer').length === 1 ? el.closest('section').querySelector('.answer') : null);
    const boxes = [...el.querySelectorAll('[data-an]')].filter(b => !b.closest('.answer')).map(b => b.dataset.an).join(' ; ');
    const c = el.cloneNode(true);
    // a table drawn in the picture names the places ("nearest 10", "nearest 100")
    const pic = [...el.querySelectorAll('svg text')].map(x => x.textContent.trim()).filter(x => /^nearest\s/i.test(x)).join(' □ ');
    c.querySelectorAll('.lc > .L, .aval, li > .a, .bar, .title, .badge, .num, .dtag, .wtag, .stars, .star, .hint, .ps-btn, .psb, .pm, .np-strip, .answer, .ms-n, .ms-ck, .ms-key, .wk').forEach(x => x.remove());
    c.querySelectorAll('[data-an], .box').forEach(x => { if (c.contains(x)) x.replaceWith(document.createTextNode(' □ ')); });
    return { text: sp(c) + (pic ? ' ' + pic + ' □' : ''), answer: an ? sp(an.cloneNode(true)).replace(/^\s*Answer\s*:?/i, '') : '', boxes };
  }
  const clean = t => String(t || '').replace(/[-–−]/g, '−').replace(/(\d)\.(?=\d{1,3},\d{3}|\d+\.\d)/g, '$1. ').replace(/([a-z])(?=Round\b)/g, '$1 ').replace(/(\d)(?=[A-Z][a-z])/g, '$1 ').replace(/[□_]+/g, ' □ ').replace(/(\d) \. (\d)/g, '$1.$2').replace(/(\d),\s(?=\d{3}(?!\d))/g, '$1, ').replace(/[★“”"]/g, ' ').replace(/\s+/g, ' ').trim();
  const RN = new RegExp(NUM, 'gi');
  const nums = t => [...String(t).matchAll(RN)].map(m => m[0].trim());
  const exprs = t => { const out = [], re = new RegExp(`(${NUM})((?:\\s*[+−×÷]\\s*(?:${NUM}))+)`, 'gi'); let m;
    while ((m = re.exec(t))) { const op = [...m[2].matchAll(/[+−×÷]/g)].map(x => x[0]); if (new Set(op).size !== 1) continue; const list = [m[1]].concat(m[2].split(/[+−×÷]/).slice(1)).map(s => s.trim()); if (list.length > 3) continue;
      const after = /^\s*=\s*((?:QR\s?)?\d[\d,]*(?:\.\d+)?)/.exec(t.slice(m.index + m[0].length)); out.push({ op: op[0], list, res: after ? val(after[1].replace(/,$/, '')) : null, at: m.index }); }
    return out; };
  const has = (ns, v) => ns.some(x => Math.abs(x - v) < 1e-9);

  function estOf(op, items) { if (items.some(x => !x) || items.every(x => x.same)) return null; const ans = calc(op, items.map(x => x.val)); if (!(ans >= 0) || !isFinite(ans) || (op === '÷' && !Number.isInteger(ans))) return null;
    const pre = items[0].pre; return { kind: 'est', op, items, ans, ansS: pre + show(ans) }; }

  function readEst(t, a) {
    if (!/estimat|≈|\bround (?:to|each|both|the|your)\b|\bto check\b|\babout\b/i.test(t) || /round and adjust|(?:partition|break (?:it |them )?apart)|in your head|closer estimate|holds?\b.*\bcups?\b/i.test(t)) return null;
    const Q = exprs(t), A = exprs(a), an = nums(a).map(val), all = Q.concat(A), pm = new RegExp(`nearest\\s+(${PL})\\b`, 'i').exec(t), e = pm ? place(pm[1]) : null;
    const rounded = x => x.list.every(r => /^[1-9]0*$/.test(String(val(r))) || /0$/.test(String(val(r))) || val(r) < 10);
    const claim = est => { const q = Q.find(x => x.op === est.op && x.list.length === est.items.length && x.res != null && x.list.every((r, i) => val(r) === val(est.items[i].raw))); if (q) est.claim = show(q.res); return est; };
    const given = all.filter(rounded), exact = Q.filter(x => !(rounded(x) && Q.some(y => y !== x && !rounded(y))));
    const ok = est => est && (!an.length || has(an, est.ans));
    const many = [], changes = est => est && est.items.some(x => !x.same && !x.exact);
    // a story: the numbers are in the words and only the rounded sum is written (32 children, 31 children: 30 + 30)
    const story = () => { const ns = nums(t.replace(/\b(Class|Grade|Step)\s+\d+\w*/gi, ' '));
      for (const g of given) { if (exact.some(x => x.op === g.op && !rounded(x))) continue; const it = [], left = ns.slice(); for (const r of g.list) { const j = left.findIndex(n => { const x = toGet(n, r); return x && !x.same; }); if (j < 0) break; it.push(toGet(left[j], r)); left.splice(j, 1); }
        if (it.length === g.list.length) { const est = estOf(g.op, it); if (changes(est)) return est; } } return null; };
    { const s = story(); if (s) return s; }
    for (const x of exact) {
      let est = null;
      // 1 the lesson's own rounding ("400 + 300 =", or the answer's "(500 + 300)")
      if (e == null || A.length) for (const g of given) { if (g === x || g.op !== x.op || g.list.length !== x.list.length) continue; const it = x.list.map((r, i) => toGet(r, g.list[i])); if (it.every(Boolean)) { est = estOf(x.op, it); if (est) break; } }
      // 2 the place in the words   3 each number to its first digit
      if (!est && e != null) { const it = x.list.map(r => item(r, e) || keep(r)); est = estOf(x.op, it); if (!ok(est)) est = null; }
      if (!est) { est = estOf(x.op, x.list.map(lead)); if (!ok(est)) est = null; }
      if (changes(est) && !many.some(m => m.items.every((it, i) => it.raw === est.items[i].raw))) many.push(claim(est));
    }
    const good = many.filter(Boolean); if (!good.length) return null;
    if (good.length === 1) return good[0];
    return good.length <= 4 && good.every(x => x.items.length === 2) ? { kind: 'ests', rows: good } : good[0];
  }

  function readRound(t, a, byAns) {
    if (!/\bround|nearest|which (?:ten|hundred|thousand) is each number closer/i.test(t) || /measure|angle|smallest|largest|could it be|could be|round (?:up|down)\b.*\btables?\b|rounds? to \S+\. (?:write|find)|a number (?:has|rounds)|mystery|for sure/i.test(t)) return null;
    const s = t.replace(/\b(?:rounded )?(?:to )?(1|2|3|one|two|three) decimal places?\b/gi, (m, n) => ' to the nearest ' + ({ 1: 'tenth', one: 'tenth', 2: 'hundredth', two: 'hundredth', 3: 'thousandth', three: 'thousandth' })[n.toLowerCase()] + ' ')
      .replace(/which (ten|hundred|thousand) is each number closer to\??/i, 'Round each number to the nearest $1.');
    const near = [...s.matchAll(new RegExp(`(?:the\\s+)?nearest\\s*:?\\s+(${PL})(?![\\d,]*\\d)s?\\b`, 'gi'))].map(m => ({ e: place(m[1]), i: m.index, end: m.index + m[0].length }));
    // no place in the words: the number they round to says it (760: tens; 6.2: tenths), or the answer (3.5 -> 4)
    if (!near.length) {
      const m = new RegExp(`(?:rounds?(?:\\s+(?:up|down))?\\s+to|nearest\\s*:)\\s+(${NUM})?`, 'i').exec(s), p = m && m[1] && parse(m[1]), an0 = nums(a), n1 = nums(s)[0];
      if (/nearest\s*:/i.test(s) && n1 && an0.length > 1) { const it = an0.map(r => toGet(n1, r)); return it.every(x => x && !x.same) && it.length <= 6 ? { kind: 'table', items: it.sort((x, y) => x.e - y.e) } : null; }
      if (!p || !/\d/.test(s.slice(0, m.index)) && !/numbers|amounts/i.test(s)) return null;
      let e = p.d.length ? -p.d.length : (/^\d*?[1-9](0*)$/.exec(p.w) || ['', ''])[1].length; const claimOnly = !/numbers|amounts/i.test(s);
      if (claimOnly && an0.length) { const x = [6, 5, 4, 3, 2, 1, 0, -1, -2].map(k => item(n1, k)).find(k => k && an0.some(r => k.ansS.replace(k.pre, '') === r)); if (!x) return null; e = x.e; }
      else if (claimOnly && !p.d.length) e = Math.min(e, 0);
      else if (!p.d.length && an0.length) { const c = nums(s.slice(m.index + m[0].length)), hit = k => c.filter(r => { const x = item(r, k); return x && Math.abs(x.val - val(m[1])) < 1e-9; }).map(val).join(), want = c.map(val).filter(v => has(an0.map(val), v)).join(); while (e > 0 && hit(e) !== want) e--; }
      near.push({ e, i: 0, end: 0 }); }
    // "nearest 10, 100 and 1,000"
    { const last = near[near.length - 1], m = new RegExp(`^((?:\\s*,\\s*(?:${PL}))*)\\s*,?\\s*(?:and|or)\\s+(?:the\\s+nearest\\s+)?(${PL})\\b(?!\\s*(?:to|→|rounds))`, 'i').exec(s.slice(last.end));
      if (m) { (m[1].match(new RegExp(PL, 'gi')) || []).concat(m[2]).forEach(p => near.push({ e: place(p), i: last.end, end: last.end + m[0].length })); last.end += m[0].length; } }
    const places = [...new Set(near.map(n => n.e))];
    // the words with the places rubbed out, then the numbers left in them
    let r = s; near.slice().sort((x, y) => y.i - x.i).forEach(n => { r = r.slice(0, n.i) + ' '.repeat(Math.max(0, Math.min(r.length, n.end) - n.i)) + r.slice(n.end); });
    const tgt = new RegExp(`(?:rounds?(?:\\s+(?:up|down))?\\s+to|closer\\s+to|She gets|He gets)\\s+(${NUM})(?!\\s*(?:or\\b|\\d))`, 'i').exec(r) || new RegExp(`\\s{4,}is\\s+(${NUM})`, 'i').exec(r), target = tgt ? tgt[1] : null;
    if (tgt) r = r.replace(tgt[0], ' '.repeat(tgt[0].length));
    // the lesson's own hints ("86 is between 80 and 90", "Halfway is 65,000") are not numbers to round
    r = r.replace(new RegExp(`\\bbetween\\s+(?:${NUM})\\s+and\\s+(?:${NUM})|halfway is\\s+(?:${NUM})`, 'gi'), m => ' '.repeat(m.length));
    r = r.replace(/^\s*\d+[.)]?\s+(?=[A-Z])/, m => ' '.repeat(m.length)).replace(/\b(Grade|Class|Step|Week)\s+\d+\w*/gi, m => ' '.repeat(m.length));
    const N = [...r.matchAll(RN)].map(m => ({ raw: m[0].trim(), i: m.index })), an = nums(a).map(val);
    const seen = new Set(), U = N.filter(n => { const k = val(n.raw); if (seen.has(k)) return false; seen.add(k); return true; });
    if (!U.length) return null;
    const ok = it => it && (!an.length || has(an, it.val));
    if (places.length > 1) {
      // each number has its own place ("Round 4,996 to the nearest 100 and 2,006 to the nearest 1,000")
      // ("Round 86 to the nearest 10. Then to the nearest 100. to the nearest 10: 90": 90 is the first answer, not a number to round)
      if (U.length > 1 && !U.slice(1).every(n => places.some(e => { const x = item(U[0].raw, e); return x && x.val === val(n.raw); }))) { const pair = U.map(n => { const p = near.find(x => x.i > n.i); return p ? item(n.raw, p.e) : null; });
        if (pair.every(ok) && pair.length <= 6) return { kind: 'list', items: pair }; }
      const it = places.sort((x, y) => x - y).map(e => item(U[0].raw, e)); return it.every(Boolean) && (it.every(ok) || (!byAns && it.some(ok))) && it.length <= 6 ? { kind: 'table', items: it } : null;
    }
    const e = places[0], many = /\beach\b|\bthese\b|\bthe numbers\b|\bwhich\b|\ball\b|→|\bboth\b|\bnumbers\b|\bround to\b|:\s*□|\d and \d/i.test(t);
    const good = U.map(n => item(n.raw, e)).filter(Boolean);
    if (target != null && good.length > 1) { const hit = good.filter(x => Math.abs(x.val - val(target)) < 1e-9); if (hit.length && good.length <= 6 && (!an.length || hit.every(x => has(an, val(x.raw))))) return { kind: 'list', items: good, target: hit[0].ansS }; }
    // the number right after "Round", or the only one; every other number must be a number to round too
    const m1 = new RegExp(`\\bround(?:ed)?\\s+(?:the\\s+)?(?:number\\s+)?(${NUM})`, 'i').exec(r);
    if (m1 && !(many && good.length > 1 && good.filter(ok).length > 1)) { const it = item(m1[1], e); if (ok(it)) return { kind: 'one', items: [it], claim: target }; }
    let fit = good.filter(ok);
    // "486 is closer to 400 or 500": the numbers to choose from are not numbers to round
    { const core = fit.filter(x => !(x.exact && fit.some(y => !y.exact && y.val === x.val))); if (an.length && core.length < fit.length && core.length === an.length) { fit = core; if (fit.length === 1) return { kind: 'one', items: fit, claim: target }; } }
    if (fit.length > 1 && fit.length <= 6 && (an.length || many)) { if (fit.length === good.length || an.length) return { kind: 'list', items: fit }; }
    // a story ("36,482 people come ... to the nearest 1,000"), or "6.85 rounds to 7. True or false?"
    const one = an.length ? fit.filter(x => !x.exact) : good.filter(x => !x.exact);
    return one.length === 1 ? { kind: 'one', items: one, claim: target } : null;
  }
  // "96,000 rounds to 100,000 (nearest 10,000) ... 849,999 rounds to 900,000 (nearest 100,000)": true or false, one by one
  function readClaims(t) {
    const m = [...t.matchAll(new RegExp(`(${NUM}) rounds to (${NUM}) \\((?:the )?nearest (${PL})\\)`, 'gi'))]; if (m.length < 2) return null;
    const it = m.map(x => { const i = item(x[1], place(x[3])); if (i) i.claim = x[2]; return i; }); return it.every(Boolean) && it.length <= 6 ? { kind: 'list', items: it } : null;
  }
  function read(text, answer, boxes) {
    const t = clean(text), a = clean(answer); if (!t || /[\u0600-\u06FF]/.test(t)) return null;       // (the word list is not a problem)
    const est = readEst(t, a); if (est) return est;
    if (/estimate(?!d? to the nearest)/i.test(t) && exprs(t).length) return null;
    return readClaims(t) || readRound(t, a || clean(boxes), !!a);
  }
  // several numbers' worth of table rows: every place the number can be rounded to, the smallest first
  function places(raw) { const p = parse(raw); if (!p) return []; const out = []; for (let e = 1 - p.d.length; e <= p.w.length - 1 && e <= 6; e++) if (e >= -3) out.push(e); if (out.length < 2 && p.w.length < 7) out.push(p.w.length); return out.filter(e => item(raw, e)); }
  window.AwsajRoundRead = { read, words, item, keep, parse, places, name, placeLabel, comma, show, val, calc };
})();
