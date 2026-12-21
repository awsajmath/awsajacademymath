// Math check for the Number of the Day sheets (lessons/player/nfday.js).
// Builds many sheets per level (codes 0 to 2999, full and half page, with keys) and recomputes every answer here with
// its own arithmetic (its own number words, rounding, digit sorting, factor pairs, decimal place value), then checks that
// the key page shows each answer (in red) and the paper never shows a grade or an em dash.
// Run: node lessons/_kit/check_nfday.js
'use strict';
const path = require('path');
global.window = {};
require(path.join(__dirname, '../paper/clock.js'));
require(path.join(__dirname, '../player/nfday.js'));
const ND = window.AwsajNFDay;
const RANGE = { 1: [1, 10], 2: [11, 20], 3: [21, 99], 4: [101, 999], 5: [101, 899], 6: [1000, 9999], 7: [101, 999] };
const CODES = 3000;

/* ---- independent helpers (written apart from nfday.js) */
const SMALL = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
const DEC = { 2: 'twenty', 3: 'thirty', 4: 'forty', 5: 'fifty', 6: 'sixty', 7: 'seventy', 8: 'eighty', 9: 'ninety' };
function say(n) {   // groups of three digits, read left to right
  if (n === 0) return 'zero';
  const groups = []; let x = n; while (x > 0) { groups.unshift(x % 1000); x = Math.floor(x / 1000); }
  const out = [];
  groups.forEach((g, i) => {
    if (!g) return;
    const parts = [], h = Math.floor(g / 100), r = g % 100;
    if (h) parts.push(SMALL[h], 'hundred');
    if (r >= 20) parts.push(DEC[Math.floor(r / 10)] + (r % 10 ? '-' + SMALL[r % 10] : '')); else if (r) parts.push(SMALL[r]);
    const scale = groups.length - 1 - i;
    if (scale === 1) parts.push('thousand');
    out.push(parts.join(' '));
  });
  return out.join(' ');
}
const sayDec = s => { const [w, f] = s.split('.'); const k = parseInt(f, 10); return say(+w) + ' and ' + say(k) + (k === 1 ? ' hundredth' : ' hundredths'); };
const commas = n => { const s = String(n); let o = ''; for (let i = 0; i < s.length; i++) { if (i && (s.length - i) % 3 === 0) o += ','; o += s[i]; } return o; };
const roundTo = (n, p) => { const r = n % p; return r * 2 >= p ? n - r + p : n - r; };
function perms(a) { if (a.length <= 1) return [a]; const out = []; a.forEach((x, i) => perms(a.slice(0, i).concat(a.slice(i + 1))).forEach(p => out.push([x].concat(p)))); return out; }
function bigSmall(n) { const ps = perms(String(n).split('')).filter(p => p[0] !== '0').map(p => +p.join('')); return [Math.max(...ps), Math.min(...ps)]; }
const isPrime = m => { if (m < 2) return false; for (let d = 2; d < m; d++) if (m % d === 0) return false; return true; };
const pairsOf = m => { const o = []; for (let a = 1; a <= m; a++) for (let b = a; b <= m; b++) if (a * b === m) o.push([a, b]); return o; };
const evalSum = s => String(s).split('+').reduce((t, x) => t + Number(x.replace(/,/g, '').trim()), 0);
const tenK = s => { const [w, f = ''] = String(s).replace(/,/g, '').split('.'); return +w * 10000 + +(f + '0000').slice(0, 4); };   // value in ten-thousandths
const sign = (a, b) => a < b ? '<' : a > b ? '>' : '=';
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const shown = (html, v) => html.includes('>' + esc(v) + '<');
const count = (html, re) => (html.match(re) || []).length;

let checked = 0, sheets = 0; const wrong = [], seen = {};
const bad = (lv, code, what, got, want) => wrong.push(`Level ${lv} code ${code}: ${what} got ${JSON.stringify(got)} want ${JSON.stringify(want)}`);
function eq(lv, code, what, got, want, html) {
  checked++;
  if (JSON.stringify(got) !== JSON.stringify(want)) bad(lv, code, what, got, want);
  else if (html != null && !shown(html, want)) bad(lv, code, what + ' (not on the key page)', 'missing', want);
}

for (let lv = 1; lv <= 7; lv++) {
  seen[lv] = new Set();
  for (let code = 0; code < CODES; code++) for (const half of lv <= 4 && code % 3 === 0 ? [false, true] : [false]) {
    const D = ND.make(lv, { code, key: true, half }), A = D.answers, again = ND.make(lv, { code, key: false, half });
    sheets += D.pages;
    const parts = D.html.split('<section class="sheet'), key = parts.find(p => /^ key/.test(p)) || '', stu = parts[1] || '';
    if (D.pages !== 2 || !key) bad(lv, code, 'pages', D.pages, 2);
    if (again.number !== D.number) bad(lv, code, 'same code, same number', again.number, D.number);
    if (!stu.includes('>NOD Level ' + lv + '<')) bad(lv, code, 'the pill reads "NOD Level ' + lv + '" (Tim 20 Dec)', '', '');
    if (/Grade|grade|Kindergarten|—/.test(D.html)) bad(lv, code, 'paper shows a grade or an em dash', '', '');
    if (/colour|centre/.test(D.html)) bad(lv, code, 'UK spelling', '', '');
    if (!/class="keytag">Answer key</.test(key)) bad(lv, code, 'key tag', '', '');
    if (/C8102E/.test(stu.replace(/\.key[^}]*}/g, ''))) bad(lv, code, 'red on the student page', '', '');
    seen[lv].add(String(D.number));
    const n = lv === 7 ? Math.round(parseFloat(D.number) * 100) : D.number, [lo, hi] = RANGE[lv];
    checked++; if (!(n >= lo && n <= hi)) bad(lv, code, 'range', n, [lo, hi]);
    if (lv <= 2) {
      eq(lv, code, 'before', A.before, n - 1, half ? null : key); eq(lv, code, 'after', A.after, n + 1, half ? null : key);
      eq(lv, code, 'word', A.word, say(n));
      checked++; if (A.circleList.filter(v => v === n).length !== A.circles || A.circles < 3) bad(lv, code, 'find circles', A.circles, '3 or 4');
      checked++; if (count(key, /border:2\.4px solid #C8102E/g) !== A.circles * (half ? 0 : 1)) bad(lv, code, 'red circles on the key', count(key, /border:2\.4px solid #C8102E/g), A.circles);
      checked++; const balloons = count(key, /rx="12" ry="15" fill="#F9D5DB"/g); if (balloons !== n * (half ? 2 : 1)) bad(lv, code, 'colored balloons', balloons, n);
      checked++; const dots = count(key, /<circle [^>]*fill="#C8102E"\/>/g); if (dots !== n * (half ? 2 : 1)) bad(lv, code, 'ten frame dots', dots, n);
      checked++; const tr = count(key, /font:700 15pt Lexend;border-top[^"]*background:#F9D5DB|font:700 15pt Lexend;background:#F9D5DB/g); if (tr !== (half ? 2 : 1)) bad(lv, code, 'number track', tr, 1);
      if (!half) {
        let ok = 0, no = 0;
        for (const p of A.pics) {
          const v = p.k === 'word' ? (say(p.v) === p.t ? p.v : NaN) : p.k === 'expr' ? evalSum(p.t) : p.v;
          if (p.k === 'word' && say(p.v) !== p.t) bad(lv, code, 'picture word', p.t, say(p.v));
          checked++; if ((v === n) !== p.ok) bad(lv, code, 'picture ' + p.k, p.v, n);
          if (p.ok) ok++; else no++;
          if (p.k === 'dice' && p.v > 10) bad(lv, code, 'dice', p.v, '<= 10');
        }
        checked++; if (ok < 3 || no < 1 || count(key, /class="pi on"/g) !== ok) bad(lv, code, 'pictures right/wrong', [ok, no], 'at least 3 right, 1 wrong');
      }
    } else if (lv <= 4) {
      const L3 = lv === 3, h = Math.floor(n / 100), t = Math.floor(n / 10) % 10, o = n % 10;
      const more = half ? [10] : L3 ? [1, 10] : [10, 100];
      for (const k of more) { eq(lv, code, k + ' less', A[k + ' less'], n - k, key); eq(lv, code, k + ' more', A[k + ' more'], n + k, key); }
      if (!L3) eq(lv, code, 'hundreds', A.hundreds, h, key);
      eq(lv, code, 'tens', A.tens, t, key); eq(lv, code, 'ones', A.ones, o, key);
      const ex = L3 ? [t * 10, o] : [h * 100, t * 10, o];
      eq(lv, code, 'expanded', A.exp, ex); checked++; if (ex.some(v => v === 0) || ex.reduce((a, b) => a + b) !== n) bad(lv, code, 'expanded sums', ex, n);
      ex.forEach(v => { checked++; if (!shown(key, String(v))) bad(lv, code, 'expanded on key', 'missing', v); });
      eq(lv, code, 'words', A.words, say(n), key);
      if (L3) eq(lv, code, 'make the next ten', A.nextten, Math.ceil(n / 10) * 10 - n, key);
      else { eq(lv, code, 'odd or even', A.parity, n % 2 === 0 ? 'even' : 'odd'); checked++; if (!key.includes(`class="ov on" style="">${A.parity}<`)) bad(lv, code, 'parity circled', '', A.parity); }
      if (!half) {
        checked++; if (A.cmp.map(c => c.s).sort().join('') !== '<=>') bad(lv, code, 'one of each sign', A.cmp.map(c => c.s), '<=>');
        for (const c of A.cmp) { eq(lv, code, 'compare ' + n + ' ? ' + c.b, c.s, sign(n, evalSum(c.b))); checked++; if (L3 && evalSum(c.b) > 120) bad(lv, code, 'compare within 120', c.b, '<= 120'); }
        eq(lv, code, 'number line arrow', A.line, n); checked++; if (!key.includes(`fill="#C8102E">${commas(n)}</text>`)) bad(lv, code, 'arrow label', '', n);
        checked++;
        const flats = count(key, /width="30" height="30" fill="#fff" stroke="#C8102E"/g), rods = count(key, /width="3" height="30" fill="#fff" stroke="#C8102E"/g), units = count(key, /width="3" height="3" fill="#fff" stroke="#C8102E"/g);
        if (flats !== h || rods !== t || units !== o) bad(lv, code, 'base ten drawing', [flats, rods, units], [h, t, o]);
      }
    } else if (lv <= 6) {
      const L6 = lv === 6, ds = String(n).split('').map(Number), L5 = lv === 5;   // Level 5: 3 digits, every job within 1,000 (Tim 20 Dec)
      const HI = L5 ? 0 : 1;   // the hundreds digit's place in ds
      if (L5) { checked++; if (key.includes('1,000 less') || A.more100 > 999) bad(lv, code, 'Level 5 goes past 1,000', A.more100, '<= 999'); }
      checked++; const par = key.match(/class="ov on"[^>]*>(odd|even)</); if (!par || par[1] !== (n % 2 ? 'odd' : 'even')) bad(lv, code, 'odd or even', par && par[1], n % 2 ? 'odd' : 'even');
      const exp = ds.map((d, i) => d ? commas(d * Math.pow(10, ds.length - 1 - i)) : null).filter(Boolean).join(' + ');
      eq(lv, code, 'expanded', A.expanded, exp, key); eq(lv, code, 'words', A.words, say(n), key);
      eq(lv, code, 'round 10', A.r10, roundTo(n, 10)); eq(lv, code, 'round 100', A.r100, roundTo(n, 100));
      [A.r10, A.r100].forEach(v => { checked++; if (!shown(key, commas(v))) bad(lv, code, 'rounding on key', 'missing', v); });
      if (L6) { eq(lv, code, 'round 1,000', A.r1000, roundTo(n, 1000)); checked++; if (!shown(key, commas(A.r1000))) bad(lv, code, 'round 1,000 on key', 'missing', A.r1000); }
      for (const k of L5 ? [10, 100] : [10, 100, 1000]) { eq(lv, code, k + ' less', A['less' + k], n - k); eq(lv, code, k + ' more', A['more' + k], n + k);
        checked += 2; if (!shown(key, commas(n - k)) || !shown(key, commas(n + k))) bad(lv, code, k + ' less/more on key', 'missing', [n - k, n + k]); }
      const [big, small] = bigSmall(n);
      eq(lv, code, 'largest', A.largest, big); eq(lv, code, 'smallest', A.smallest, small);
      checked += 2; if (!shown(key, commas(big)) || !shown(key, commas(small))) bad(lv, code, 'largest/smallest on key', 'missing', [big, small]);
      if (A.clock) { const [hh, mm] = A.clock; checked++; if (hh !== ds[HI] || mm !== n % 100 || hh < 1 || hh > 12 || mm > 59) bad(lv, code, 'clock', A.clock, [ds[HI], n % 100]);
        checked++; if (!shown(key, String(hh)) || !shown(key, String(mm).padStart(2, '0'))) bad(lv, code, 'time on key', 'missing', A.clock); }
      if (L6) {
        checked++; if (!A.clock) bad(lv, code, 'Level 6 needs the clock job', '', '');
        const m = n % 100;
        eq(lv, code, 'fraction', A.fracNum, m, key); eq(lv, code, 'decimal', A.dec, (m / 100).toFixed(2), key);
        eq(lv, code, 'factor pairs', A.pairs, pairsOf(m));
        A.pairs.forEach(([a, b]) => { checked++; if (!shown(key, String(a)) || !shown(key, String(b))) bad(lv, code, 'pair on key', 'missing', [a, b]); });
        eq(lv, code, 'prime or composite', A.prime, isPrime(m) ? 'prime' : 'composite');
        checked++; if (!key.includes(`>${A.prime}<`) || !new RegExp(`class="ov on"[^>]*>${A.prime}<`).test(key)) bad(lv, code, 'prime/composite circled', '', A.prime);
      } else {
        eq(lv, code, 'digit sum', A.sum, ds.reduce((a, b) => a + b, 0), key);
        const pos = L5 ? { hundreds: 0, tens: 1, ones: 2 } : { thousands: 0, hundreds: 1, tens: 2, ones: 3 }, [a, b, p] = A.prod;
        checked++; if (a !== ds[pos[A.prodPos[0]]] || b !== ds[pos[A.prodPos[1]]] || a * b !== p || !shown(key, String(p))) bad(lv, code, 'digit product', A.prod, [ds[pos[A.prodPos[0]]], ds[pos[A.prodPos[1]]]]);
        const okClock = ds[HI] >= 1 && n % 100 <= 59;
        checked++; if (!!A.clock !== okClock) bad(lv, code, 'clock only when the digits make a time', !!A.clock, okClock);
        const st = L5 ? 10 : 100;
        if (A.skip) { eq(lv, code, 'count on by ' + st, A.skip, [n + st, n + 2 * st, n + 3 * st]); A.skip.forEach(v => { checked++; if (!shown(key, commas(v))) bad(lv, code, 'skip on key', 'missing', v); }); }
        checked++; if (A.cmp.map(c => c.s).sort().join('') !== '<=>') bad(lv, code, 'one of each sign', A.cmp.map(c => c.s), '<=>');
        for (const c of A.cmp) eq(lv, code, 'compare ' + n + ' ? ' + c.b, c.s, sign(n, evalSum(c.b)));
      }
    } else {
      const s = D.number, w = Math.floor(n / 100), t = Math.floor(n / 10) % 10, h = n % 10;
      checked++; if (h === 0 && t === 0) bad(lv, code, 'tenths and hundredths both 0', s, '');
      eq(lv, code, 'word form', A.words, sayDec(s), key);
      eq(lv, code, 'digits', A.digits, [w, t, h]);
      eq(lv, code, 'round to one', A.rOne, String(roundTo(n, 100) / 100), key);
      const rt = roundTo(n, 10); eq(lv, code, 'round to tenth', A.rTenth, Math.floor(rt / 100) + '.' + (rt % 100) / 10, key);
      const v = tenK(s);
      eq(lv, code, '× 10', tenK(A.x10), v * 10); eq(lv, code, '× 100', tenK(A.x100), v * 100); eq(lv, code, '÷ 10', tenK(A.d10), v / 10);
      [A.x10, A.x100, A.d10].forEach(x => { checked++; if (!shown(key, x) || /\.\d*0$/.test(x)) bad(lv, code, 'decimal answer shown, no trailing 0', x, ''); });
      checked++; if (A.cmp.map(c => c.s).sort().join('') !== '<=>') bad(lv, code, 'one of each sign', A.cmp.map(c => c.s), '<=>');
      for (const c of A.cmp) eq(lv, code, 'compare ' + s + ' ? ' + c.b, c.s, sign(v, tenK(c.b)));
      eq(lv, code, 'shade', A.shade, n % 100); checked++; if (count(key, /fill="#F9D5DB" stroke="#C8102E" stroke-width="\.5"/g) !== n % 100) bad(lv, code, 'shaded squares', count(key, /fill="#F9D5DB" stroke="#C8102E" stroke-width="\.5"/g), n % 100);
      eq(lv, code, 'riyals', A.riyals, w, key); eq(lv, code, 'dirhams', A.dirhams, n % 100, key);
    }
  }
}
const kinds = Object.entries(seen).map(([l, s]) => `L${l} ${s.size}`).join(', ');
console.log(`${checked} answers checked on ${sheets} pages (${CODES} codes a level), ${wrong.length} wrong. Different numbers: ${kinds}.`);
const byKind = {}; wrong.forEach(w => { const k = w.replace(/^Level (\d) code \d+: ([^g]*?) got.*$/, 'L$1 $2'); (byKind[k] = byKind[k] || []).push(w); });
Object.values(byKind).forEach(ws => console.log(`  ${ws.length} x ${ws[0]}`));
process.exit(wrong.length ? 1 : 0);
