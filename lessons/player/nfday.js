/* Number of the Day worksheets (Number Fluency > Print > Practice sheets, Tim approved round 3, 18 Dec).
   The JS twin of the approved mockup generator (number-fluency/number-of-the-day/round3/src/gen3.py): same geometry in mm.
   Three looks:  A "All about N" (Levels 1 and 2), B "Number of the Day" with the bead ring (Levels 3 and 4),
                 C "Number Detective" (Levels 5 and 6), D the same for decimals (Level 7).
   A new number every print from a seeded rng: the same 4-digit code (and level) gives the same number again.
   Full page (A4) for every level; half page (two copies and a cut line) for Levels 1 to 4.
   Answer key: the same page with the answers in red, after the sheet. Paper shows levels, never grades.
   Write-in boxes stay big (Tim: at least about 24 x 17 mm; fraction boxes 22 x 15).
   API: window.AwsajNFDay = { LEVELS, make(level, opt) -> { html, pages, number, answers } }
     opt: { code: 4-digit number, half: bool, key: bool, fonts: url of lessons/player/fonts/ }
   Checked by lessons/_kit/check_nfday.js (recomputes every answer). */
(function (W) {
  'use strict';
  if (W.AwsajNFDay) return;
  const INK = '#1C2733', BLUE = '#1F4E8C', SOFT = '#E6EEF8', GOLD = '#F6C96A', TRACE = '#C4CAD2', GUIDE = '#9AA3AE', FAINT = '#CBD2DA';
  const RED = '#C8102E', RSOFT = '#F9D5DB';
  const CAP = 0.72, XH = 0.50;   // Andika: digit/cap height 0.72 em, x-height 0.50 em
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  const ri = (r, a, b) => a + Math.floor(r() * (b - a + 1));
  const shuffle = (arr, r) => { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const d2 = v => (Math.round(v * 100) / 100).toString();
  const fmt = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');

  /* Andika advance widths (em/1000, measured in Chromium) to fit text in a line or box */
  const WCH = 'abcdefghijklmnopqrstuvwxyz0123456789-, .:+×';
  const WA = [562, 564, 498, 581, 535, 366, 549, 574, 276, 291, 505, 276, 823, 579, 557, 571, 552, 435, 471, 408, 579, 522, 757, 530, 518, 508, 586, 586, 586, 586, 586, 586, 586, 586, 586, 586, 420, 317, 269, 313, 313, 586, 586];
  const WB = [613, 593, 499, 618, 542, 391, 579, 603, 313, 327, 556, 313, 859, 608, 566, 603, 591, 486, 505, 432, 608, 539, 767, 579, 537, 518, 605, 605, 605, 605, 605, 605, 605, 605, 605, 605, 437, 325, 269, 347, 347, 586, 586];
  const em = (s, T) => { let w = 0; for (const ch of String(s).toLowerCase()) { const i = WCH.indexOf(ch); w += (i < 0 ? 600 : T[i]) / 1000; } return w; };
  // the largest pt size (at most max) at which s, Andika bold, fits in w mm
  const fitPt = (s, w, max) => Math.max(7, Math.min(max, Math.floor(w / (em(s, WB) * 0.3528) * 2) / 2));
  const kt = (s, w, max = 16, st = '') => `<b class="k" style="font-size:${fitPt(s, w, max)}pt;${st}">${esc(s)}</b>`;

  /* ---------------------------------------------------------------- number words (US, no "and" in whole numbers) */
  const ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' ');
  const TENS = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
  function words(n) {
    if (n < 20) return ONES[n];
    if (n < 100) return TENS[Math.floor(n / 10)] + (n % 10 ? '-' + ONES[n % 10] : '');
    if (n < 1000) return ONES[Math.floor(n / 100)] + ' hundred' + (n % 100 ? ' ' + words(n % 100) : '');
    return words(Math.floor(n / 1000)) + ' thousand' + (n % 1000 ? ' ' + words(n % 1000) : '');
  }
  const decWords = N => words(Math.floor(N / 100)) + ' and ' + words(N % 100) + ' hundredth' + (N % 100 === 1 ? '' : 's');
  const decStr = N => Math.floor(N / 100) + '.' + String(N % 100).padStart(2, '0');   // N hundredths -> "3.47"
  // a value in thousandths -> shortest decimal ("34.7", "347", "0.347")
  const thStr = T => { const w = Math.floor(T / 1000), f = String(T % 1000).padStart(3, '0').replace(/0+$/, ''); return fmt(w) + (f ? '.' + f : ''); };

  /* ---------------------------------------------------------------- building blocks (mm) */
  const badge = n => `<span class="n">${n}</span>`;
  let DASH = false;
  function bx(n, label, body, cls = '', style = '', bodycls = '', sub = '') {
    if (DASH) cls += ' dash';
    const lab = `<div class="lb">${n ? badge(n) : ''}<span>${label}${sub ? `<small>${sub}</small>` : ''}</span></div>`;
    return `<div class="bx ${cls}" style="${style}">${lab}<div class="c ${bodycls}">${body}</div></div>`;
  }
  const row = (cols, h, inner, style = '') => `<div class="g" style="grid-template-columns:${cols};${h};${style}">${inner}</div>`;

  /* Handwriting guide: w x h mm between top line and baseline, in one SVG so text sits exactly on the baseline.
     items: [{x, t, red, fs}] ; mode 'cap' (digits fill top line to baseline) or 'x' (x-height fills baseline to midline) */
  function hw(w, h, items = [], mode = 'cap') {
    const pad = 1.0, dsc = h * .28, H = pad + h + dsc;
    const fs0 = mode === 'cap' ? h / CAP : (h / 2) / XH;
    let s = `<svg width="${w}mm" height="${d2(H)}mm" viewBox="0 0 ${w} ${d2(H)}" style="flex:none;display:block">`;
    s += `<line x1="0" y1="${pad}" x2="${w}" y2="${pad}" stroke="${INK}" stroke-width=".3"/>`;
    s += `<line x1="0" y1="${d2(pad + h / 2)}" x2="${w}" y2="${d2(pad + h / 2)}" stroke="${GUIDE}" stroke-width=".28" stroke-dasharray="1.6 1.3"/>`;
    s += `<line x1="0" y1="${d2(pad + h)}" x2="${w}" y2="${d2(pad + h)}" stroke="${INK}" stroke-width=".45"/>`;
    for (const it of items) {
      const fs = it.fs || fs0;
      s += `<text x="${d2(it.x)}" y="${d2(pad + h)}" font-family="Andika" font-weight="${it.red ? 700 : 400}" font-size="${d2(fs)}" fill="${it.red ? RED : TRACE}" letter-spacing="${d2(fs * .02)}">${esc(it.t)}</text>`;
    }
    return s + '</svg>';
  }
  // the number in words, grey to trace on the student sheet (Tim 18 Dec: they trace the words), red on the key
  const traceWords = (t, w, h, key) => hw(w, h, [{ x: 2, t, red: key, fs: Math.min((h / 2) / XH, (w - 4) / (em(t, WB) + String(t).length * .02)) }], 'x');
  const trW = (t, fs) => (em(t, WA) + String(t).length * .02) * fs;   // width (mm) of trace text

  // digit skeletons in a 100 x 140 box, for the big hollow trace numeral
  const SK = {
    0: 'M50 20 C12 20 12 124 50 124 C88 124 88 20 50 20 Z', 1: 'M30 40 L54 20 L54 124',
    2: 'M22 46 C22 12 80 12 78 48 C76 72 40 96 22 124 L82 124',
    3: 'M24 34 C34 12 78 14 76 44 C75 62 62 70 46 70 C66 70 82 80 80 100 C78 132 32 134 22 110',
    4: 'M64 124 L64 20 L18 92 L86 92', 5: 'M76 20 L32 20 L28 64 C46 54 82 58 80 92 C78 128 34 132 22 110',
    6: 'M74 26 C52 12 22 30 22 84 C22 112 36 124 52 124 C70 124 80 110 80 94 C80 76 68 66 52 66 C36 66 24 76 22 88',
    7: 'M20 20 L82 20 L40 124', 8: 'M50 70 C26 70 26 20 50 20 C74 20 74 70 50 70 C22 70 20 124 50 124 C80 124 78 70 50 70 Z',
    9: 'M78 48 C78 30 66 20 50 20 C32 20 22 34 22 48 C22 64 34 74 50 74 C66 74 78 64 78 48 L78 124',
  };
  const START = { 0: [50, 20], 1: [30, 40], 2: [22, 46], 3: [24, 34], 4: [64, 124], 5: [76, 20], 6: [74, 26], 7: [20, 20], 8: [50, 70], 9: [78, 48] };
  function traceNumeral(n, h, key, wMax = 999) {   // h mm tall, at most wMax mm wide
    const d = String(n), adv = ch => ch === '1' && d.length > 1 ? 66 : 100, Wv = [...d].reduce((a, ch) => a + adv(ch), 0);
    h = Math.min(h, wMax * 140 / Wv);
    let s = `<svg height="${d2(h)}mm" width="${d2(h * Wv / 140)}mm" viewBox="0 0 ${Wv} 140" style="flex:none">`, at = 0;
    [...d].forEach(ch => {   // a narrow 1 takes less room, so the two digits of a teen number sit together
      const g = `transform="translate(${at - (adv(ch) < 100 ? 17 : 0)} 0)"`; at += adv(ch);
      s += `<path ${g} d="${SK[ch]}" fill="none" stroke="${INK}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>`;
      s += `<path ${g} d="${SK[ch]}" fill="none" stroke="#fff" stroke-width="20.4" stroke-linecap="round" stroke-linejoin="round"/>`;
      s += key ? `<path ${g} d="${SK[ch]}" fill="none" stroke="${RED}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>`
        : `<path ${g} d="${SK[ch]}" fill="none" stroke="${GUIDE}" stroke-width="1.6" stroke-dasharray="4 4" stroke-linecap="round"/>`;
      const [x, y] = START[ch];
      s += `<circle ${g} cx="${x}" cy="${y}" r="5.2" fill="${BLUE}"/>`;
    });
    return s + '</svg>';
  }
  function balloon(x, y, on) {
    return `<g transform="translate(${x} ${y})"><path d="M0 34 C-3 38 3 42 0 46" fill="none" stroke="${INK}" stroke-width=".9"/>`
      + `<path d="M-2.2 34.6 L2.2 34.6 L0 31.4 Z" fill="${on ? RED : '#fff'}" stroke="${on ? RED : INK}" stroke-width="1" stroke-linejoin="round"/>`
      + `<ellipse cx="0" cy="17" rx="12" ry="15" fill="${on ? RSOFT : '#fff'}" stroke="${on ? RED : INK}" stroke-width="${on ? 1.8 : 1.3}"/>`
      + `<path d="M-6.5 9 C-5 6 -3 5 -1 4.6" fill="none" stroke="${on ? RED : INK}" stroke-width=".9" stroke-linecap="round"/></g>`;
  }
  // k balloons, per in a row (a little gap after each 5), the first `fill` colored (key)
  function balloons(k, per, w, fill = 0) {
    const rows = Math.ceil(k / per), cw = 30, ch = 50, g5 = per > 5 ? 8 : 0, vw = per * cw + (Math.ceil(per / 5) - 1) * g5;
    let s = `<svg width="${w}mm" height="${d2(w * rows * ch / vw)}mm" viewBox="0 0 ${vw} ${rows * ch}" style="flex:none">`;
    for (let i = 0; i < k; i++) { const c = i % per; s += balloon(cw / 2 + c * cw + Math.floor(c / 5) * g5, 2 + Math.floor(i / per) * ch, i < fill); }
    return s + '</svg>';
  }
  function findCircles(nums, target, d, per, gap, key) {
    let s = `<div style="display:grid;grid-template-columns:repeat(${per},${d}mm);gap:${gap}mm">`;
    for (const v of nums) {
      const on = key && v === target, fs = d * (String(v).length > 1 ? 1.05 : 1.25);
      s += `<span style="width:${d}mm;height:${d}mm;border:${on ? '2.4px solid ' + RED : '1.6px solid ' + INK};${on ? 'background:' + RSOFT + ';color:' + RED + ';' : ''}border-radius:50%;font:700 ${d2(fs)}pt/1 Lexend;display:flex;align-items:center;justify-content:center">${v}</span>`;
    }
    return s + '</div>';
  }
  function tenframe(fill = 0, cell = 11, sw = .5, col = INK) {
    const Wd = cell * 5 + 1;
    let s = `<svg width="${d2(Wd)}mm" height="${d2(cell * 2 + 1)}mm" viewBox="0 0 ${d2(Wd)} ${d2(cell * 2 + 1)}" style="flex:none"><rect x=".5" y=".5" width="${d2(cell * 5)}" height="${d2(cell * 2)}" rx="1.2" fill="#fff" stroke="${INK}" stroke-width="${sw}"/>`;
    for (let i = 1; i < 5; i++) s += `<line x1="${d2(.5 + i * cell)}" y1=".5" x2="${d2(.5 + i * cell)}" y2="${d2(.5 + cell * 2)}" stroke="${INK}" stroke-width="${d2(sw * .8)}"/>`;
    s += `<line x1=".5" y1="${d2(.5 + cell)}" x2="${d2(.5 + cell * 5)}" y2="${d2(.5 + cell)}" stroke="${INK}" stroke-width="${d2(sw * .8)}"/>`;
    for (let i = 0; i < fill; i++) s += `<circle cx="${d2(.5 + (i % 5) * cell + cell / 2)}" cy="${d2(.5 + Math.floor(i / 5) * cell + cell / 2)}" r="${d2(cell * .3)}" fill="${col}"/>`;
    return s + '</svg>';
  }
  // ten frames for numbers to 20: two frames (side by side, or stacked)
  const frames = (fill, cell, sw, col, stack, gap = 3) => `<div style="display:flex;${stack ? 'flex-direction:column;' : ''}gap:${gap}mm">${tenframe(Math.min(10, fill), cell, sw, col)}${tenframe(Math.max(0, fill - 10), cell, sw, col)}</div>`;
  function die(n, sz = 13) {
    const P = { 1: [[1, 1]], 2: [[0, 0], [2, 2]], 3: [[0, 0], [1, 1], [2, 2]], 4: [[0, 0], [2, 0], [0, 2], [2, 2]], 5: [[0, 0], [2, 0], [1, 1], [0, 2], [2, 2]], 6: [[0, 0], [2, 0], [0, 1], [2, 1], [0, 2], [2, 2]] };
    let s = `<svg width="${sz}mm" height="${sz}mm" viewBox="0 0 30 30" style="flex:none"><rect x="1" y="1" width="28" height="28" rx="5" fill="#fff" stroke="${INK}" stroke-width="1.3"/>`;
    for (const [x, y] of P[n]) s += `<circle cx="${7.5 + x * 7.5}" cy="${7.5 + y * 7.5}" r="2.7" fill="${INK}"/>`;
    return s + '</svg>';
  }
  function tally(n, h = 12) {
    const groups = Math.floor(n / 5), rest = n % 5, Wd = groups * 30 + rest * 7 + 6;
    let s = `<svg height="${h}mm" width="${d2(h * Wd / 30)}mm" viewBox="0 0 ${Wd} 30" style="flex:none">`; let x = 4;
    for (let g = 0; g < groups; g++) {
      for (let i = 0; i < 4; i++) s += `<line x1="${x + i * 6}" y1="3" x2="${x + i * 6}" y2="27" stroke="${INK}" stroke-width="2.2" stroke-linecap="round"/>`;
      s += `<line x1="${x - 3}" y1="22" x2="${x + 21}" y2="8" stroke="${INK}" stroke-width="2.2" stroke-linecap="round"/>`; x += 30;
    }
    for (let i = 0; i < rest; i++) s += `<line x1="${x + i * 7}" y1="3" x2="${x + i * 7}" y2="27" stroke="${INK}" stroke-width="2.2" stroke-linecap="round"/>`;
    return s + '</svg>';
  }
  function flat(sz = 12, col = INK) {
    let s = `<svg width="${sz}mm" height="${sz}mm" viewBox="0 0 31 31" style="flex:none"><rect x=".5" y=".5" width="30" height="30" fill="#fff" stroke="${col}" stroke-width="1"/>`;
    for (let k = 1; k < 10; k++) s += `<line x1="${.5 + k * 3}" y1=".5" x2="${.5 + k * 3}" y2="30.5" stroke="${col}" stroke-width=".3"/><line x1=".5" y1="${.5 + k * 3}" x2="30.5" y2="${.5 + k * 3}" stroke="${col}" stroke-width=".3"/>`;
    return s + '</svg>';
  }
  function rod(h = 12, col = INK) {
    let s = `<svg width="${d2(h * 4 / 31)}mm" height="${h}mm" viewBox="0 0 4 31" style="flex:none"><rect x=".5" y=".5" width="3" height="30" fill="#fff" stroke="${col}" stroke-width=".5"/>`;
    for (let k = 1; k < 10; k++) s += `<line x1=".5" y1="${.5 + k * 3}" x2="3.5" y2="${.5 + k * 3}" stroke="${col}" stroke-width=".25"/>`;
    return s + '</svg>';
  }
  const unit = (sz = 1.6, col = INK) => `<svg width="${sz}mm" height="${sz}mm" viewBox="0 0 4 4" style="flex:none"><rect x=".5" y=".5" width="3" height="3" fill="#fff" stroke="${col}" stroke-width=".5"/></svg>`;
  // tens and ones as rods and cubes (a small picture for "circle the pictures")
  const rodsUnits = (t, o, h = 13) => `<div style="display:flex;align-items:flex-end;gap:1.2mm">${rod(h).repeat(t)}<div style="display:grid;grid-template-columns:repeat(2,2.6mm);gap:.7mm;margin-left:.8mm">${unit(2.6).repeat(o)}</div></div>`;

  function beadRing(num, d, label = 'My number is') {
    const r = 44, n = 40; let s = `<svg width="${d}mm" height="${d}mm" viewBox="0 0 100 100" style="flex:none">`;
    s += `<circle cx="50" cy="50" r="${r}" fill="none" stroke="${INK}" stroke-width=".5"/>`;
    for (let i = 0; i < n; i++) {
      const a = -Math.PI / 2 + (i + .5) * Math.PI * 2 / n;
      s += `<circle cx="${d2(50 + r * Math.cos(a))}" cy="${d2(50 + r * Math.sin(a))}" r="3.1" fill="${Math.floor(i / 5) % 2 ? SOFT : '#fff'}" stroke="${INK}" stroke-width=".7"/>`;
    }
    s += `<text x="50" y="37" text-anchor="middle" font-family="Andika" font-weight="700" font-size="7.2" fill="${INK}">${label}</text>`;
    const fs = num.length <= 3 ? 27 : num.length <= 5 ? 21 : 17;
    return s + `<text x="50" y="${d2(57 + fs * .36)}" text-anchor="middle" font-family="Lexend" font-weight="700" font-size="${fs}" fill="${INK}">${num}</text></svg>`;
  }
  // number line a..b; mark = the value the red key arrow points at
  function numline(a, b, major, minor, w, mark) {
    const n = Math.round((b - a) / major), L = 6, R = w - 6, h = 21, y = 10.5;
    let s = `<svg width="${w}mm" height="${h}mm" viewBox="0 0 ${w} ${h}" style="flex:none">`;
    s += `<line x1="1.5" y1="${y}" x2="${w - 1.5}" y2="${y}" stroke="${INK}" stroke-width=".55"/><path d="M${w - .5} ${y} l-3.2 -1.9 v3.8z M.5 ${y} l3.2 -1.9 v3.8z" fill="${INK}"/>`;
    const sub = Math.round(major / minor);
    for (let i = 0; i <= n; i++) {
      const x = L + i * (R - L) / n;
      s += `<line x1="${d2(x)}" y1="${y - 3.2}" x2="${d2(x)}" y2="${y + 3.2}" stroke="${INK}" stroke-width=".55"/>`;
      s += `<text x="${d2(x)}" y="${y + 9.2}" font-size="3.9" text-anchor="middle" font-family="Andika" font-weight="700" fill="${INK}">${fmt(a + i * major)}</text>`;
      if (i < n) for (let k = 1; k < sub; k++) { const xx = x + k * (R - L) / n / sub; s += `<line x1="${d2(xx)}" y1="${y - 1.6}" x2="${d2(xx)}" y2="${y + 1.6}" stroke="${INK}" stroke-width=".35"/>`; }
    }
    if (mark != null) {
      const x = L + (mark - a) / (b - a) * (R - L);
      s += `<line x1="${d2(x)}" y1="1" x2="${d2(x)}" y2="${y - 3.4}" stroke="${RED}" stroke-width=".8" stroke-linecap="round"/><path d="M${d2(x)} ${y - 1.4} l-1.7 -3 h3.4z" fill="${RED}"/>`;
      s += `<text x="${d2(x + 1.6)}" y="3.9" font-size="4.2" font-family="Andika" font-weight="700" fill="${RED}">${fmt(mark)}</text>`;
    }
    return s + '</svg>';
  }
  // the house analog clock (lessons/paper/clock.js) when it is loaded; else the same face drawn here
  function clockface(sz, hm) {
    const C = W.AwsajClock;
    if (C && C.clockSVG) return C.clockSVG(hm ? hm[0] : 3, hm ? hm[1] : 0, hm ? { size: sz + 'mm', hourCol: RED, minCol: RED } : { size: sz + 'mm', hands: false });
    const pt = (r, deg) => [100 + r * Math.cos((deg - 90) * Math.PI / 180), 100 + r * Math.sin((deg - 90) * Math.PI / 180)];
    let s = `<svg width="${sz}mm" height="${sz}mm" viewBox="0 0 200 200" style="flex:none"><circle cx="100" cy="100" r="94" fill="#fff" stroke="#222" stroke-width="5"/>`;
    for (let i = 0; i < 60; i++) { const five = i % 5 === 0, [x1, y1] = pt(90, i * 6), [x2, y2] = pt(five ? 80 : 85, i * 6); s += `<line x1="${d2(x1)}" y1="${d2(y1)}" x2="${d2(x2)}" y2="${d2(y2)}" stroke="#222" stroke-width="${five ? 3.2 : 1.4}" stroke-linecap="round"/>`; }
    if (hm) {
      const [mx, my] = pt(62, hm[1] * 6), [hx, hy] = pt(40, (hm[0] % 12) * 30 + hm[1] * .5);
      s += `<line x1="100" y1="100" x2="${d2(mx)}" y2="${d2(my)}" stroke="${RED}" stroke-width="5.5" stroke-linecap="round"/><line x1="100" y1="100" x2="${d2(hx)}" y2="${d2(hy)}" stroke="${RED}" stroke-width="11" stroke-linecap="round"/><circle cx="100" cy="100" r="6.5" fill="#222"/>`;
    }
    for (let n = 1; n <= 12; n++) { const [x, y] = pt(66, n * 30); s += `<text x="${d2(x)}" y="${d2(y)}" text-anchor="middle" dominant-baseline="central" font-family="Andika" font-weight="700" font-size="24" fill="#222" stroke="white" stroke-width="5" paint-order="stroke" stroke-linejoin="round">${n}</text>`; }
    return s + '</svg>';
  }
  function hgrid(sz, shade = 0) {
    let s = `<svg width="${sz}mm" height="${sz}mm" viewBox="0 0 101 101" style="flex:none"><rect x=".5" y=".5" width="100" height="100" fill="#fff" stroke="${INK}" stroke-width="1.2"/>`;
    for (let i = 0; i < shade; i++) s += `<rect x="${.5 + (i % 10) * 10}" y="${.5 + Math.floor(i / 10) * 10}" width="10" height="10" fill="${RSOFT}" stroke="${RED}" stroke-width=".5"/>`;
    for (let k = 1; k < 10; k++) { const sw = k === 5 ? .9 : .4; s += `<line x1="${.5 + k * 10}" y1=".5" x2="${.5 + k * 10}" y2="100.5" stroke="${INK}" stroke-width="${sw}"/><line x1=".5" y1="${.5 + k * 10}" x2="100.5" y2="${.5 + k * 10}" stroke="${INK}" stroke-width="${sw}"/>`; }
    if (shade) s += `<rect x=".5" y=".5" width="100" height="100" fill="none" stroke="${INK}" stroke-width="1.2"/>`;
    return s + '</svg>';
  }
  const magnifier = (sz = 13) => `<svg width="${sz}mm" height="${sz}mm" viewBox="0 0 40 40" style="flex:none"><line x1="25" y1="25" x2="36" y2="36" stroke="${INK}" stroke-width="5.5" stroke-linecap="round"/><circle cx="16" cy="16" r="12" fill="${SOFT}" stroke="${INK}" stroke-width="3"/><path d="M9 13 A8 8 0 0 1 15 8" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/></svg>`;
  // bubble title: white letters, a rounded ink outline and a soft offset shadow; parts: [[text, gold?]]
  function title(parts, w, h, fs, anchor = 'middle') {
    const spans = parts.map(([t, acc]) => `<tspan${acc ? ` fill="${GOLD}"` : ''}>${esc(t)}</tspan>`).join('');
    const y = h * .5 + fs * .36;
    const base = `x="${anchor === 'middle' ? w / 2 : 1}" y="${d2(y)}" text-anchor="${anchor}" font-family="Lexend" font-weight="700" font-size="${fs}" letter-spacing=".25" stroke-linejoin="round" paint-order="stroke"`;
    return `<svg width="${w}mm" height="${h}mm" viewBox="0 0 ${w} ${h}" style="flex:none;display:block;overflow:visible">`
      + `<text ${base} transform="translate(.55 .65)" fill="${SOFT}" stroke="${SOFT}" stroke-width="1.6">${esc(parts.map(p => p[0]).join(''))}</text>`
      + `<text ${base} fill="#fff" stroke="${INK}" stroke-width="1.15">${spans}</text></svg>`;
  }
  const keyHead = '<b class="fort">For the teacher</b><span class="keytag">Answer key</span><span style="flex:1"></span>';
  const topline = (lv, key, date = true) => `<div class="top">${key ? keyHead : `Name<i></i>${date ? 'Date<i style="flex:.42"></i>' : ''}`}<span class="pill">${lv}</span></div>`;
  const foot = (lv, style, code, key) => `<div class="foot"><span>Number Fluency · ${esc(style)} · code ND-${code}${key ? ' · answer key' : ''}</span><span>${lv}</span></div>`;
  const ab = (w = 24, h = 16, ans) => `<span class="ab" style="width:${w}mm;height:${h}mm">${ans != null ? kt(ans, w - 3, 17) : ''}</span>`;
  const labeledBox = (lbl, w = 26, h = 15, ans) => `<div style="display:flex;flex-direction:column;align-items:center;gap:1.6mm"><span style="font:700 11pt Andika">${lbl}</span>${ab(w, h, ans)}</div>`;
  const ov = (t, on, st = '') => `<span class="ov${on ? ' on' : ''}" style="${st}">${t}</span>`;
  // a write-on line; lw = label width; aw = room for the answer (mm)
  function line(w, lbl = '', lw = null, fs = 12, ans = null, aw = 60) {
    const l = lbl ? `<span style="font:700 ${fs}pt Andika;white-space:nowrap;${lw ? `width:${lw}mm;display:inline-block` : ''}">${lbl}</span>` : '';
    return `<div style="display:flex;align-items:flex-end;gap:2.5mm;width:100%">${l}<span class="wl" style="flex:${w === 'fill' ? 1 : 'none'};${w === 'fill' ? '' : `width:${w}mm`}">${ans != null ? kt(ans, aw, 15) : ''}</span></div>`;
  }
  const tabl = (cols, cells, h, key, widths = []) => `<table class="t" style="width:100%"><tr>${cols.map((c, i) => `<th${widths[i] ? ` style="width:${widths[i]}"` : ''}>${c}</th>`).join('')}</tr><tr>${cells.map(c => `<td style="height:${h}mm">${c}</td>`).join('')}</tr></table>`;
  const kcell = (v, key, w = 20, max = 20) => key ? kt(v, w, max) : '';

  /* ---------------------------------------------------------------- Style A: All about N (Levels 1 and 2) */
  function trackCol(vals, n, nb, label, key) {
    const cells = vals.map((v, i) => `<div style="flex:1;display:flex;align-items:center;justify-content:center;font:700 15pt Lexend;${i ? 'border-top:1.2px solid ' + INK + ';' : ''}${key && v === n ? `background:${RSOFT};color:${RED};` : ''}">${v}</div>`).join('');
    return `<div style="display:flex;flex-direction:column;align-items:center;gap:1.8mm;min-height:0">${badge(nb)}<div style="font:700 10.5pt/1.15 Andika;text-align:center">${label}</div><div style="flex:1;display:flex;flex-direction:column;border:1.5px solid ${INK};border-radius:3mm;width:100%;overflow:hidden">${cells}</div></div>`;
  }
  function picHTML(p) {
    if (p.k === 'tf') return p.v > 10 ? frames(p.v, 3.6, .35, INK, true, 1.2) : tenframe(p.v, 4.6, .4);
    if (p.k === 'dice') { const a = Math.min(p.v, 5), b = p.v - a; return `<div style="display:flex;gap:1.6mm">${die(a, 10.5)}${b ? die(b, 10.5) : ''}</div>`; }
    if (p.k === 'tally') return tally(p.v, 11);
    if (p.k === 'word') return `<span style="font:700 ${p.t.length > 7 ? 13 : 16}pt Andika;border:1.5px solid ${INK};border-radius:2.5mm;padding:1mm ${p.t.length > 7 ? 2.5 : 4}mm">${p.t}</span>`;
    if (p.k === 'ru') return rodsUnits(Math.floor(p.v / 10), p.v % 10);
    if (p.k === 'expr') return `<span style="font:700 15pt Lexend;border:1.5px solid ${INK};border-radius:2.5mm;padding:1.5mm 3mm;white-space:nowrap">${esc(p.t)}</span>`;
    return '';
  }
  function planA(level, r) {
    const L2 = level === 2, n = L2 ? ri(r, 11, 20) : ri(r, 1, 10), lo = L2 ? 10 : 0, hi = lo + 10;
    // find and color: 3 or 4 of n among 10 circles; the rest near n (and n's digits reversed at Level 2)
    const k = ri(r, 3, 4), pool = [];
    for (let v = lo; v <= hi; v++) if (v !== n) pool.push(v);
    if (L2 && n % 10 && n % 11) pool.push(+String(n).split('').reverse().join(''));
    const others = shuffle(pool, r).slice(0, 10 - k);
    const circles = shuffle(others.concat(Array(k).fill(n)), r);
    // circle every picture that shows n: 4 right, 2 wrong (one more or one less)
    const off = v => (v + 1 <= hi && (r() < .5 || v - 1 < Math.max(1, lo))) ? v + 1 : v - 1;
    let pics;
    if (!L2) pics = [{ k: 'tf', v: n }, { k: 'tf', v: off(n) }, { k: 'dice', v: n }, { k: 'word', v: n, t: words(n) }, { k: 'tally', v: off(n) }, { k: 'tally', v: n }];
    else pics = [{ k: 'tf', v: n }, { k: 'tf', v: off(n) }, { k: 'ru', v: n }, { k: 'word', v: n, t: words(n) }, { k: 'ru', v: off(n) }, { k: 'expr', v: n, t: '10 + ' + (n - 10) }];
    pics = shuffle(pics, r);
    pics.forEach(p => { p.ok = p.v === n; });
    const A = { n, before: n - 1, after: n + 1, word: words(n), track: n, balloons: n, tenframe: n, circles: circles.filter(v => v === n).length, circleList: circles, pics: pics.map(p => ({ k: p.k, v: p.v, t: p.t, ok: p.ok })) };
    return { style: 'A', level, n, number: n, lo, hi, circles, pics, A, name: 'All about ' + n };
  }
  function styleA(P, key, half, code) {
    const { n, level } = P, L2 = level === 2, lv = 'NOD Level ' + level, word = words(n), vals = []; for (let v = P.lo; v <= P.hi; v++) vals.push(v);
    // trace and write: the number traced (3 times at Level 1, twice at Level 2), then the word; the key writes red copies
    const hwRows = (w, h) => {
      const fs = h / CAP, dw = trW(n, fs), cnt = L2 ? 2 : 3, gap = L2 ? 8 : 6, it = [];
      for (let i = 0; i < cnt; i++) it.push({ x: 4 + i * (dw + gap), t: n, red: key });
      if (key) for (let x = 4 + cnt * (dw + gap); x + dw <= w - 2; x += dw + gap) it.push({ x, t: n, red: true });
      let fw = (h / 2) / XH; const ww = trW(word, 1); fw = Math.min(fw, (w * (L2 ? .6 : .46)) / ww); const hW = Math.min(h, 2 * XH * fw);
      const wit = [{ x: 4, t: word, fs: fw, red: key }];
      if (key && 4 + 2 * ww * fw + 8 <= w) wit.push({ x: 4 + ww * fw + 8, t: word, fs: fw, red: true });
      return hw(w, h, it, 'cap') + `<div style="height:${half ? 2.5 : 3}mm"></div>` + hw(w, hW, wit, 'x');
    };
    const tfBox = cell => L2 ? frames(key ? n : 0, cell, .5, RED, false) : tenframe(key ? n : 0, cell, .5, RED);
    const ttl = [['All about ', false], [String(n), true]];
    if (!half) {
      const head = topline(lv, key) + title(ttl, 190, 18, 15.5);
      const rA = row(L2 ? '66mm 1fr' : '48mm 1fr', 'grid-template-rows:1fr', bx(1, `Trace the ${n}.`, traceNumeral(n, L2 ? 40 : 54, key, L2 ? 57 : 39)) +
        bx(2, 'Trace. Then write.', hwRows(L2 ? 86 : 106, 16), '', '', 'col'));
      const rB = row('1fr 1fr', 'grid-template-rows:1fr', bx(3, `Color ${n} balloon${n === 1 ? '' : 's'}.`, balloons(L2 ? 20 : 10, L2 ? 10 : 5, L2 ? 74 : 60, key ? n : 0)) +
        bx(4, `Find and color every ${n}.`, findCircles(P.circles, n, 12.4, 5, 3.4, key)));
      const rC = row(L2 ? '1fr 74mm' : '1fr 1fr', 'grid-template-rows:1fr', bx(5, `Draw ${n} dot${n === 1 ? '' : 's'} in the ten frame${L2 ? 's' : ''}.`, tfBox(L2 ? 8 : 12)) +
        bx(6, 'What comes before and after?', `${labeledBox('before', 22, 17, key ? P.A.before : null)}<span style="font:700 26pt/1 Lexend;margin-top:6mm">${n}</span>${labeledBox('after', 22, 17, key ? P.A.after : null)}`));
      const strip = P.pics.map(p => `<div class="pi${key && p.ok ? ' on' : ''}">${picHTML(p)}</div>`).join('');
      const rD = `<div class="bx${DASH ? ' dash' : ''}"><div class="lb">${badge(7)}<span>Circle every picture that shows ${n}.</span></div><div class="c" style="justify-content:space-evenly;gap:0">${strip}</div></div>`;
      const main = `<div class="g" style="grid-template-rows:72fr 60fr 50fr 40fr;min-height:0">${rA}${rB}${rC}${rD}</div>`;
      const body = `<div class="g" style="grid-template-columns:1fr 17mm;flex:1">${main}${trackCol(vals, n, 8, `Color ${n}.`, key)}</div>`;
      return `<div class="pg">${head}${body}${foot(lv, 'All about ' + n, code, key)}</div>`;
    }
    const head = `<div style="display:flex;align-items:center;gap:5mm;flex:none;height:13mm"><div style="width:${L2 ? 70 : 62}mm">${title(ttl, L2 ? 70 : 62, 12, 10.5, 'start')}</div><div class="top" style="flex:1;align-self:center">${key ? keyHead : 'Name<i></i>'}<span class="pill">${lv}</span></div></div>`;
    const rA = row(L2 ? '58mm 1fr' : '42mm 1fr', 'grid-template-rows:1fr', bx(1, `Trace the ${n}.`, traceNumeral(n, L2 ? 34 : 42, key, L2 ? 49 : 33)) +
      bx(2, 'Trace. Then write.', hwRows(L2 ? 98 : 112, 11.5), '', '', 'col'));
    const rB = row('1fr 1fr', 'grid-template-rows:1fr', bx(3, `Color ${n} balloon${n === 1 ? '' : 's'}.`, balloons(L2 ? 20 : 10, L2 ? 10 : 5, L2 ? 72 : 50, key ? n : 0)) + bx(4, `Draw ${n} dot${n === 1 ? '' : 's'}.`, tfBox(L2 ? 7.2 : 11)));
    const main = `<div class="g" style="grid-template-rows:58fr 52fr;gap:3.2mm;min-height:0">${rA}${rB}</div>`;
    const body = `<div class="g" style="grid-template-columns:1fr 15mm;gap:3.2mm;flex:1">${main}${trackCol(vals, n, 5, `Color ${n}.`, key)}</div>`;
    return `<div class="pg half">${head}${body}${foot(lv, 'All about ' + n, code, key)}</div>`;
  }

  /* ---------------------------------------------------------------- Style B: Number of the Day (Levels 3 and 4) */
  // three comparisons, one of each sign, in a shuffled order. cands: {'<': [values bigger than n], '>': [smaller], '=': [same]}
  function cmpRows(n, lt, gt, eq, r) { return shuffle([{ b: lt, s: '<' }, { b: gt, s: '>' }, { b: eq, s: '=' }], r); }
  function planB(level, r) {
    const L3 = level === 3;
    let n;
    if (L3) { do n = ri(r, 21, 99); while (n % 10 === 0); }
    else n = ri(r, 1, 8) * 100 + ri(r, 1, 9) * 10 + ri(r, 1, 9);
    const h = Math.floor(n / 100), t = Math.floor(n / 10) % 10, o = n % 10;
    // compare: swap the tens and ones (when they differ) for one sign, a near number for the other, expanded form for =
    let lt, gt;
    const sw = L3 ? o * 10 + t : h * 100 + o * 10 + t, near = L3 ? ri(r, 2, 15) : ri(r, 3, 30);
    if (sw !== n && (!L3 || sw <= 120)) { if (sw > n) { lt = fmt(sw); gt = fmt(n - near); } else { gt = fmt(sw); lt = fmt(Math.min(L3 ? 120 : 999, n + near)); } }
    else { lt = fmt(Math.min(L3 ? 120 : 999, n + near)); gt = fmt(n - ri(r, 1, near)); }
    const eq = L3 ? (r() < .5 ? `${t * 10} + ${o}` : `${o} + ${t * 10}`) : `${h * 100} + ${t * 10} + ${o}`;
    const cmp = cmpRows(n, lt, gt, eq, r);
    const A = L3
      ? { n, '1 less': n - 1, '10 less': n - 10, '1 more': n + 1, '10 more': n + 10, tens: t, ones: o, exp: [t * 10, o], words: words(n), nextten: 10 - o, cmp, line: n, blocks: [0, t, o] }
      : { n, '10 less': n - 10, '100 less': n - 100, '10 more': n + 10, '100 more': n + 100, hundreds: h, tens: t, ones: o, exp: [h * 100, t * 10, o], words: words(n), parity: n % 2 ? 'odd' : 'even', cmp, line: n, blocks: [h, t, o] };
    return { style: 'B', level, n, number: n, A, name: 'Number of the Day' };
  }
  function ringBand(num, nb, d, boxw, boxh, labels, text, A, key) {
    const side = lb => `<div style="display:flex;flex-direction:column;justify-content:space-evenly;align-items:center;height:100%">${lb.map(l => labeledBox(l, boxw, boxh, key ? fmt(A[l]) : null)).join('')}</div>`;
    return `<div class="bx${DASH ? ' dash' : ''}"><div class="lb">${badge(nb)}<span>${text}</span></div>`
      + `<div class="c" style="display:grid;grid-template-columns:1fr ${d}mm 1fr;gap:4mm;align-items:stretch">${side(labels[0])}`
      + `<div style="display:flex;align-items:center;justify-content:center">${beadRing(fmt(num), d)}</div>${side(labels[1])}</div></div>`;
  }
  function blocksKey(h, t, o) {   // the red base ten drawing for the key
    const sz = h ? 11 : 16;
    const fl = h ? `<div style="display:flex;flex-wrap:wrap;gap:1.6mm">${flat(sz, RED).repeat(h)}</div>` : '';
    const rd = t ? `<div style="display:flex;gap:1.5mm">${rod(sz, RED).repeat(t)}</div>` : '';
    const un = o ? `<div style="display:flex;flex-wrap:wrap;gap:1.1mm;max-width:${h ? 16 : 20}mm">${unit(h ? 2.8 : 3.4, RED).repeat(o)}</div>` : '';
    return `<div style="display:flex;flex-wrap:wrap;align-items:flex-end;gap:3mm;padding:2mm">${fl}${rd}${un}</div>`;
  }
  function styleB(P, key, half, code) {
    const { n, level, A } = P, L3 = level === 3, lv = 'NOD Level ' + level;
    const PLUS = '<span style="font:700 18pt Lexend">+</span>';
    const cols = L3 ? ['tens', 'ones'] : ['hundreds', 'tens', 'ones'], dig = L3 ? [A.tens, A.ones] : [A.hundreds, A.tens, A.ones];
    const pv = hh => tabl(cols, dig.map(v => kcell(v, key)), hh, key);
    const exp = bh => `<div style="display:flex;align-items:center;gap:3mm">${A.exp.map(v => ab(L3 ? 26 : 23, bh, key ? fmt(v) : null)).join(PLUS)}</div>`;
    const oe = `<div style="display:flex;gap:5mm">${ov('odd', key && A.parity === 'odd')}${ov('even', key && A.parity === 'even')}</div>`;
    const tenUp = Math.ceil(n / 10) * 10;
    const nt = `<div style="display:flex;align-items:center;gap:3mm;font:700 16pt Lexend;white-space:nowrap"><span>${n} +</span>${ab(24, 15, key ? A.nextten : null)}<span>= ${tenUp}</span></div>`;
    const job5 = L3 ? bx(5, 'Make the next ten.', nt) : bx(5, 'Odd or even? Circle.', oe);
    const wordsHW = w => traceWords(A.words, w, 10, key);
    if (half) {
      const head = `<div style="display:flex;align-items:center;gap:5mm;flex:none;height:11mm"><div style="width:82mm">${title([['Number ', false], ['of the', true], [' Day', false]], 82, 11, 7.6, 'start')}</div><div class="top" style="flex:1;align-self:center">${key ? keyHead : 'Name<i></i>'}<span class="pill">${lv}</span></div></div>`;
      const r1 = row('1fr', 'height:49mm;flex:none', ringBand(n, 1, 34.5, 32, 13, [['10 less'], ['10 more']], 'Find 10 less and 10 more.', A, key));
      const r2 = row(L3 ? '66mm 1fr' : '76mm 1fr', 'height:33mm;flex:none', bx(2, 'Write the digits.', pv(11)) + bx(3, 'Write it in expanded form.', exp(13)));
      const r3 = row(L3 ? '1fr 76mm' : '1fr 64mm', 'flex:1;grid-template-rows:1fr', bx(4, 'Trace the words.', wordsHW(L3 ? 98 : 112)) + job5);
      return `<div class="pg half">${head}${r1}${r2}${r3}${foot(lv, 'Number of the Day', code, key)}</div>`;
    }
    const head = topline(lv, key) + title([['Number ', false], ['of the', true], [' Day', false]], 190, 18, 15.5);
    const r1 = row('1fr', 'height:66mm;flex:none', L3 ? ringBand(n, 1, 54, 34, 14, [['1 less', '10 less'], ['1 more', '10 more']], 'Find 1 and 10 more or less.', A, key)
      : ringBand(n, 1, 54, 34, 14, [['10 less', '100 less'], ['10 more', '100 more']], 'Find 10 and 100 more or less.', A, key));
    const r2 = row(L3 ? '70mm 1fr' : '84mm 1fr', 'height:37mm;flex:none', bx(2, 'Write the digits.', pv(15)) + bx(3, 'Write it in expanded form.', exp(15)));
    const r3 = row(L3 ? '1fr 76mm' : '1fr 66mm', 'height:30mm;flex:none', bx(4, 'Trace the words.', wordsHW(L3 ? 100 : 112)) + job5);
    const lo = L3 ? Math.floor(n / 10) * 10 : Math.floor(n / 100) * 100;
    const r4 = row('1fr', 'height:33mm;flex:none', bx(6, 'Draw an arrow to show where it goes.', L3 ? numline(lo, lo + 10, 1, 1, 172, key ? n : null) : numline(lo, lo + 100, 10, 5, 172, key ? n : null)));
    const cmp = A.cmp.map(c => `<div style="display:grid;grid-template-columns:15mm 11mm 1fr;align-items:center;gap:3mm;font:700 14pt Lexend;white-space:nowrap"><span style="text-align:right">${fmt(n)}</span><span class="cc">${key ? `<b class="k" style="font-size:17pt">${esc(c.s)}</b>` : ''}</span><span>${c.b}</span></div>`).join('');
    const bkey = `<div style="display:flex;flex-direction:column;justify-content:space-evenly;align-items:flex-start;gap:3mm;padding-right:4mm;border-right:1.4px dashed ${GUIDE};height:100%;font:700 12pt Andika">`
      + (L3 ? '' : `<div style="display:flex;align-items:center;gap:2.5mm">${flat(12)}<span>= 100</span></div>`)
      + `<div style="display:flex;align-items:center;gap:2.5mm"><span style="width:12mm;display:flex;justify-content:center">${rod(12)}</span><span>= 10</span></div>`
      + `<div style="display:flex;align-items:center;gap:2.5mm"><span style="width:12mm;display:flex;justify-content:center">${unit(2.2)}</span><span>= 1</span></div></div>`;
    const dots = `background-image:radial-gradient(${FAINT} .32mm,transparent .4mm);background-size:5mm 5mm;background-position:2.5mm 2.5mm;`;
    const b10 = `<div style="display:flex;width:100%;height:100%;gap:4mm">${bkey}<div style="flex:1;${dots}border-radius:2mm;display:flex;align-items:center;justify-content:center">${key ? blocksKey(...A.blocks) : ''}</div></div>`;
    const r5 = row('84mm 1fr', 'flex:1;grid-template-rows:1fr', bx(7, 'Write &lt;, &gt;, or = in the circle.', `<div style="display:flex;flex-direction:column;gap:5.5mm">${cmp}</div>`) + bx(8, 'Draw it with base ten blocks.', b10));
    return `<div class="pg">${head}${r1}${r2}${r3}${r4}${r5}${foot(lv, 'Number of the Day', code, key)}</div>`;
  }

  /* ---------------------------------------------------------------- Style C: Number Detective (Levels 5 and 6) */
  const factorPairs = m => { const p = []; for (let k = 1; k * k <= m; k++) if (m % k === 0) p.push([k, m / k]); return p; };
  function bigSmall(n) {
    const ds = String(n).split('').map(Number), hi = ds.slice().sort((a, b) => b - a), lo = ds.slice().sort((a, b) => a - b);
    if (lo[0] === 0) { const i = lo.findIndex(x => x > 0); lo.unshift(lo.splice(i, 1)[0]); }   // a number does not start with 0
    return [+hi.join(''), +lo.join('')];
  }
  const expandedInt = n => { const s = String(n), out = []; [...s].forEach((c, i) => { if (c !== '0') out.push(fmt(+c * Math.pow(10, s.length - 1 - i))); }); return out.join(' + '); };
  // Level 5 (Grade 3 default, Tim 20 Dec): a 3-digit number, 101 to 899, so every job stays within 1,000 (3.NBT).
  // The 4-digit Number Detective is Level 6, the Grade 4 default.
  function planC3(r) {
    let n; do n = ri(r, 1, 8) * 100 + ri(r, 0, 99); while (n % 100 === 0 || n % 111 === 0 || n % 10 === 0 && r() < .7);   // 444 has one largest and smallest number, so the digit job is empty
    const hd = Math.floor(n / 100), tn = Math.floor(n / 10) % 10, on = n % 10, l2 = n % 100;
    const [big, small] = bigSmall(n);
    const A = { n, parity: n % 2 ? 'odd' : 'even', expanded: expandedInt(n), words: words(n), r10: Math.round(n / 10) * 10, r100: Math.round(n / 100) * 100,
      less10: n - 10, more10: n + 10, less100: n - 100, more100: n + 100, largest: big, smallest: small, three: true };
    const ds = [hd, tn, on], pos = ['hundreds', 'tens', 'ones'];
    let pr = [0, 2]; const big2 = [[0, 1], [0, 2], [1, 2]].filter(([a, b]) => ds[a] > 1 && ds[b] > 1);
    if (big2.length) pr = big2[Math.floor(r() * big2.length)];
    A.sum = ds.reduce((a, b) => a + b, 0); A.prod = [ds[pr[0]], ds[pr[1]], ds[pr[0]] * ds[pr[1]]]; A.prodPos = [pos[pr[0]], pos[pr[1]]];
    if (l2 <= 59) A.clock = [hd, l2]; else A.skip = [n + 10, n + 20, n + 30];   // clock to the minute (3.MD.A.1), else count on by 10
    const swp = (a, b) => { const d = String(n).split(''); [d[a], d[b]] = [d[b], d[a]]; return +d.join(''); };
    const cands = [swp(0, 1), swp(1, 2), swp(0, 2)].filter(v => v !== n && v >= 100 && v <= 999);
    const sv = cands.length ? cands[Math.floor(r() * cands.length)] : null, step = r() < .5 ? 10 : 100;
    let lt, gt;
    if (sv != null && sv > n) { lt = sv; gt = n - step >= 100 ? n - step : n - 1; } else if (sv != null) { gt = sv; lt = Math.min(999, n + step); } else { lt = Math.min(999, n + step); gt = n - 1; }
    A.cmp = cmpRows(n, fmt(lt), fmt(gt), `${hd * 100} + ${l2}`, r);
    return { style: 'C', level: 5, n, number: n, A, name: 'Number Detective' };
  }
  function planC(level, r) {
    if (level === 5) return planC3(r);
    const L6 = level === 6;
    let n, tries = 0;
    for (;;) {
      n = ri(r, 1, 8) * 1000 + ri(r, 0, 999); tries++;
      const hd = Math.floor(n / 100) % 10, l2 = n % 100;
      if (n % 1000 === 0 || n % 1111 === 0) continue;
      if (L6) { if (hd < 1 || l2 > 59 || l2 < 2 || factorPairs(l2).length > 3) continue; }   // the clock job needs a real time
      break;
    }
    const th = Math.floor(n / 1000), hd = Math.floor(n / 100) % 10, tn = Math.floor(n / 10) % 10, on = n % 10, l2 = n % 100;
    const [big, small] = bigSmall(n);
    const A = { n, parity: n % 2 ? 'odd' : 'even', expanded: expandedInt(n), words: words(n), r10: Math.round(n / 10) * 10, r100: Math.round(n / 100) * 100,
      less10: n - 10, more10: n + 10, less100: n - 100, more100: n + 100, less1000: n - 1000, more1000: n + 1000, largest: big, smallest: small };
    if (L6) Object.assign(A, { r1000: Math.round(n / 1000) * 1000, fracNum: l2, dec: '0.' + String(l2).padStart(2, '0'), clock: [hd, l2], pairs: factorPairs(l2), prime: factorPairs(l2).length === 1 ? 'prime' : 'composite' });
    else {
      const ds = [th, hd, tn, on], pos = ['thousands', 'hundreds', 'tens', 'ones'];
      let pr = [0, 3]; const big2 = [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]].filter(([a, b]) => ds[a] > 1 && ds[b] > 1);
      if (big2.length) pr = big2[Math.floor(r() * big2.length)];
      A.sum = ds.reduce((a, b) => a + b, 0); A.prod = [ds[pr[0]], ds[pr[1]], ds[pr[0]] * ds[pr[1]]]; A.prodPos = [pos[pr[0]], pos[pr[1]]];
      if (hd >= 1 && l2 <= 59) A.clock = [hd, l2]; else A.skip = [n + 100, n + 200, n + 300];
      // compare: swap two digits for one sign, 100 or 1,000 away for the other, thousands + the rest for =
      const swp = (a, b) => { const d = String(n).split(''); [d[a], d[b]] = [d[b], d[a]]; return +d.join(''); };
      const cands = [swp(1, 2), swp(2, 3), swp(1, 3)].filter(v => v !== n && v >= 1000);
      const sv = cands.length ? cands[Math.floor(r() * cands.length)] : null, step = r() < .5 ? 100 : 1000;
      let lt, gt;
      if (sv != null && sv > n) { lt = sv; gt = n - step >= 1000 ? n - step : n - 10; } else if (sv != null) { gt = sv; lt = n + step; } else { lt = n + step; gt = n - 10; }
      A.cmp = cmpRows(n, fmt(lt), fmt(gt), `${fmt(th * 1000)} + ${n % 1000}`, r);
    }
    return { style: 'C', level, n, number: n, A, name: 'Number Detective' };
  }
  function detHead(numTxt, lv, sub, extra, key) {
    const t = `<div style="display:flex;align-items:center;gap:3mm">${magnifier(14)}<div style="width:106mm">${title([['Number ', false], ['Detective', true]], 106, 15, 10.6, 'start')}</div></div>`;
    const left = `<div style="display:flex;flex-direction:column;justify-content:center;gap:2.5mm">${t}<div style="font:400 12pt Andika;color:#3A4654;padding-left:17.5mm">${sub}</div></div>`;
    const hero = `<div class="bx" style="border-width:2px;border-radius:5mm;padding:0;overflow:hidden">`
      + `<div style="font:700 11pt Andika;height:8.5mm;flex:none;display:flex;align-items:center;justify-content:center;background:${SOFT};border-bottom:1.5px solid ${INK}">Today’s number</div>`
      + `<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2mm"><div style="font:700 30pt/1 Lexend">${numTxt}</div>${extra}</div></div>`;
    return topline(lv, key) + row('1fr 62mm', 'height:38mm;flex:none', left + hero);
  }
  const timeLines = (hm, key) => `<div style="display:flex;flex-direction:column;gap:2mm;font:700 13pt Andika"><span>Time</span><div style="display:flex;align-items:flex-end;gap:1.5mm;font:700 18pt Lexend"><span class="wl" style="width:14mm">${key ? kt(String(hm[0]), 12, 17) : ''}</span>:<span class="wl" style="width:14mm">${key ? kt(String(hm[1]).padStart(2, '0'), 12, 17) : ''}</span></div></div>`;
  const cmpList = (n, rows, key, c1 = 16) => `<div style="display:flex;flex-direction:column;gap:4mm">${rows.map(c => `<div style="display:grid;grid-template-columns:${c1}mm 11mm auto;align-items:center;gap:3mm;font:700 14pt Lexend;white-space:nowrap"><span style="text-align:right">${n}</span><span class="cc" style="width:10.5mm;height:10.5mm">${key ? `<b class="k" style="font-size:17pt">${esc(c.s)}</b>` : ''}</span><span>${c.b}</span></div>`).join('')}</div>`;
  function styleC(P, key, code) {
    const { n, level, A } = P, L6 = level === 6, lv = 'NOD Level ' + level;
    const oe = `<div style="display:flex;align-items:center;gap:2mm">${badge(1)}${ov('odd', key && A.parity === 'odd', 'font-size:11pt;padding:1.4mm 4mm')}${ov('even', key && A.parity === 'even', 'font-size:11pt;padding:1.4mm 4mm')}</div>`;
    const head = detHead(fmt(n), lv, 'Find out everything about today’s number.', oe, key);
    const r1 = row('1fr', 'height:23mm;flex:none', bx(2, 'Expanded form', line('fill', '', null, 12, key ? A.expanded : null, 170)));
    const r2 = row('1fr', 'height:26mm;flex:none', bx(3, 'Word form: trace it', traceWords(A.words, 168, 10, key)));
    const rk = L6 ? [['10', A.r10], ['100', A.r100], ['1,000', A.r1000]] : [['10', A.r10], ['100', A.r100]];
    const rnd = `<div style="display:flex;flex-direction:column;gap:${L6 ? 3 : 6}mm;width:100%">` + rk.map(([k, v]) => line('fill', `to the nearest ${k}`, 46, 12, key ? fmt(v) : null, 30)).join('') + '</div>';
    const tbl = `<table class="t" style="width:100%"><tr><th style="width:30%"></th><th>less</th><th>more</th></tr>`
      + [['10', A.less10, A.more10], ['100', A.less100, A.more100]].concat(A.three ? [] : [['1,000', A.less1000, A.more1000]]).map(([k, a, b]) => `<tr><th>${k}</th><td style="height:9mm">${kcell(fmt(a), key, 24, 15)}</td><td>${kcell(fmt(b), key, 24, 15)}</td></tr>`).join('') + '</table>';
    const r3 = row('1fr 1fr', 'height:48mm;flex:none', bx(4, `Round ${fmt(n)}.`, rnd) + bx(5, A.three ? '10 and 100 less and more' : '10, 100, and 1,000 less and more', tbl));
    const dig = '<div style="display:flex;flex-direction:column;gap:4mm;width:100%">' + line('fill', 'largest', 22, 12, key ? fmt(A.largest) : null, 50) + line('fill', 'smallest', 22, 12, key ? fmt(A.smallest) : null, 50) + '</div>';
    let r4, r5;
    if (L6) {
      const frac = `<div style="display:flex;align-items:center;gap:5mm;font:700 15pt Lexend"><span style="display:inline-flex;flex-direction:column;align-items:center;gap:1mm">`
        + `${ab(22, 15, key ? A.fracNum : null)}<span style="width:26mm;border-top:2px solid ${INK}"></span><span>100</span></span><span>=</span>${ab(30, 15, key ? A.dec : null)}</div>`;
      r4 = row('1fr 1fr', 'height:44mm;flex:none', bx(6, 'Use all four digits.', dig, '', '', '', 'Make the largest and smallest numbers.') +
        bx(7, 'Tens and ones digits make a fraction.', frac, '', '', '', 'Write it as a fraction and a decimal.'));
      const l2 = A.fracNum, np = A.pairs.length;
      const fac = `<div style="display:flex;flex-direction:column;gap:${np > 2 ? 2.4 : 4}mm;width:100%;font:700 13pt Lexend">`
        + A.pairs.map(([a, b]) => `<div style="display:flex;align-items:flex-end;gap:2mm"><span class="wl" style="width:15mm;height:${np > 2 ? 8 : 9}mm">${key ? kt(String(a), 13, 15) : ''}</span>×<span class="wl" style="width:15mm;height:${np > 2 ? 8 : 9}mm">${key ? kt(String(b), 13, 15) : ''}</span><span>= ${l2}</span></div>`).join('')
        + `<div style="display:flex;align-items:center;gap:3mm;margin-top:1mm">${ov('prime', key && A.prime === 'prime', 'font-size:11pt;padding:1.6mm 4mm')}${ov('composite', key && A.prime === 'composite', 'font-size:11pt;padding:1.6mm 4mm')}</div></div>`;
      const clock = `<div style="display:flex;align-items:center;gap:6mm">${clockface(45, key ? A.clock : null)}${timeLines(A.clock, key)}</div>`;
      r5 = row('1.18fr 1fr', 'flex:1;grid-template-rows:1fr', bx(8, 'Draw the hands on the clock.', clock, '', '', '', 'Hundreds digit = hour. Tens and ones = minutes.') +
        bx(9, `Find the factor pairs of ${l2}.`, fac, '', '', '', `Is ${l2} prime or composite? Circle.`));
    } else {
      const [a, b, p] = A.prod, ds = String(n).split('');
      const math = `<div style="display:flex;flex-direction:column;gap:5mm;width:100%">${line('fill', ds.join(' + ') + ' =', null, 13, key ? String(A.sum) : null, 20)}${line('fill', `${a} × ${b} =`, null, 13, key ? String(p) : null, 20)}</div>`;
      r4 = row('1fr 1fr', 'height:44mm;flex:none', bx(6, A.three ? 'Use all three digits.' : 'Use all four digits.', dig, '', '', '', 'Make the largest and smallest numbers.') +
        bx(7, 'Digit math', math, '', '', '', `Add the digits. Multiply the ${A.prodPos[0]} and ${A.prodPos[1]} digits.`));
      let job8;
      if (A.clock) {
        const clock = `<div style="display:flex;align-items:center;gap:6mm">${clockface(45, key ? A.clock : null)}${timeLines(A.clock, key)}</div>`;
        job8 = bx(8, 'Draw the hands on the clock.', clock, '', '', '', 'Hundreds digit = hour. Tens and ones = minutes.');
      } else {
        const arrow = `<span style="font:700 10pt Andika;color:#3A4654;display:flex;flex-direction:column;align-items:center;line-height:1"><span>+${A.three ? 10 : 100}</span><span style="font:700 15pt Lexend;color:${INK}">→</span></span>`;
        const chain = `<div style="display:grid;grid-template-columns:auto auto auto auto auto;align-items:center;gap:2.5mm 2mm;font:700 15pt Lexend">`
          + `<span style="border:1.5px solid ${INK};background:${SOFT};border-radius:2.2mm;padding:2.6mm 2.5mm;white-space:nowrap">${fmt(n)}</span>${arrow}${ab(26, 17, key ? fmt(A.skip[0]) : null)}${arrow}${ab(26, 17, key ? fmt(A.skip[1]) : null)}`
          + `<span></span>${arrow}${ab(26, 17, key ? fmt(A.skip[2]) : null)}</div>`;
        job8 = bx(8, A.three ? 'Count on by 10.' : 'Count on by 100.', chain, '', '', '', 'Start at today’s number.');
      }
      r5 = row('1.18fr 1fr', 'flex:1;grid-template-rows:1fr', job8 + bx(9, 'Write &lt;, &gt;, or = in the circle.', cmpList(fmt(n), A.cmp, key, 16)));
    }
    return `<div class="pg">${head}${r1}${r2}${r3}${r4}${r5}${foot(lv, 'Number Detective', code, key)}</div>`;
  }

  /* ---------------------------------------------------------------- Style D: Number Detective, decimals (Level 7) */
  function planD(level, r) {
    let N; do N = ri(r, 101, 999); while (N % 10 === 0);   // hundredths: 1.01 to 9.99, the hundredths digit not 0 (so 3.05 but not 3.40)
    const w = Math.floor(N / 100), t = Math.floor(N / 10) % 10, h = N % 10, s = decStr(N);
    // compare: one decimal place more (3.5 > 3.47), a trailing zero (=), a thousandths look-alike (3.407 < 3.47)
    const up = t < 9 ? `${w}.${t + 1}` : String(w + 1);
    const down = h ? `${w}.${t}0${h}` : `${w}.${t - 1}9`;
    const cmp = shuffle([{ b: up, s: '<' }, { b: s + '0', s: '=' }, { b: down, s: '>' }], r);
    const T = N * 10;   // thousandths
    const A = { N, s, words: decWords(N), digits: [w, t, h], rOne: String(Math.floor((N + 50) / 100)), rTenth: (() => { const v = Math.floor((N + 5) / 10); return Math.floor(v / 10) + '.' + v % 10; })(),
      x10: thStr(T * 10), x100: thStr(T * 100), d10: thStr(T / 10), cmp, shade: N % 100, riyals: w, dirhams: N % 100 };
    return { style: 'D', level, n: N, number: s, A, name: 'Number Detective' };
  }
  function styleD(P, key, code) {
    const { A } = P, num = A.s, lv = 'NOD Level ' + P.level, [w, t, hh] = A.digits, f2s = String(A.shade).padStart(2, '0');
    const head = detHead(num, lv, 'Find out everything about today’s decimal.', '', key);
    const r1 = row('1fr', 'height:27mm;flex:none', bx(1, 'Word form: trace it', traceWords(A.words, 168, 10, key)));
    const exf = fr => `<span style="display:inline-flex;flex-direction:column;align-items:center;font:700 14pt Lexend;line-height:1.05"><span>1</span><span style="border-top:1.6px solid ${INK};padding:0 .8mm">${fr}</span></span>`;
    const BX = v => ab(24, 17, key ? v : null);
    const exp = `<div style="display:flex;align-items:center;gap:2.4mm;font:700 18pt Lexend">(${BX(w)} × 1) + (${BX(t)} × ${exf(10)}) + (${BX(hh)} × ${exf(100)})</div>`;
    const r2 = row('1fr', 'height:34mm;flex:none', bx(2, 'Expanded form', exp));
    const pv = `<table class="t" style="width:100%"><tr><th>ones</th><th style="width:8mm"></th><th>tenths</th><th>hundredths</th></tr>`
      + `<tr><td style="height:15mm">${kcell(w, key)}</td><td><span style="display:inline-block;width:2.6mm;height:2.6mm;border-radius:50%;background:${INK}"></span></td><td>${kcell(t, key)}</td><td>${kcell(hh, key)}</td></tr></table>`;
    const rnd = '<div style="display:flex;flex-direction:column;gap:4mm;width:100%">' + line('fill', 'to the nearest one', 47, 12, key ? A.rOne : null, 30) + line('fill', 'to the nearest tenth', 47, 12, key ? A.rTenth : null, 30) + '</div>';
    const r3 = row('1fr 1fr', 'height:42mm;flex:none', bx(3, 'Write the digits.', pv) + bx(4, `Round ${num}.`, rnd));
    const ops = '<div style="display:flex;flex-direction:column;gap:3.2mm;width:100%">' + [['× 10 =', A.x10], ['× 100 =', A.x100], ['÷ 10 =', A.d10]].map(([op, v]) => line('fill', `${num} ${op}`, 30, 13, key ? v : null, 36)).join('') + '</div>';
    const r4 = row('1fr 1fr', 'height:53mm;flex:none', bx(5, 'Multiply and divide.', ops) + bx(6, 'Write &lt;, &gt;, or = in the circle.', cmpList(num, A.cmp, key, 16)));
    const grid = `<div style="display:flex;align-items:center;gap:5mm">${hgrid(34, key ? A.shade : 0)}<div style="font:700 12pt Andika;display:flex;flex-direction:column;gap:2mm;white-space:nowrap"><span>1 square = 0.01</span><span style="font:400 10.5pt Andika;color:#3A4654">The whole grid = 1</span>${key ? `<b class="k" style="font-size:12pt">${A.shade} square${A.shade === 1 ? '' : 's'}</b>` : ''}</div></div>`;
    const money = `<div style="display:grid;grid-template-columns:auto auto auto;align-items:end;column-gap:2.5mm;row-gap:5mm;font:700 13pt Andika">`
      + `<span style="text-align:right">QR ${num} =</span><span class="wl" style="width:18mm">${key ? kt(String(A.riyals), 16, 15) : ''}</span><span>riyals</span>`
      + `<span style="text-align:right">and</span><span class="wl" style="width:18mm">${key ? kt(String(A.dirhams), 16, 15) : ''}</span><span>dirhams</span>`
      + `<span style="grid-column:1/4;font:400 10.5pt Andika;color:#3A4654;text-align:center">1 riyal = 100 dirhams</span></div>`;
    const r5 = row('1fr 1fr', 'flex:1;grid-template-rows:1fr', bx(7, `Shade 0.${f2s} on the grid.`, grid) + bx(8, 'Show it as money.', money));
    return `<div class="pg">${head}${r1}${r2}${r3}${r4}${r5}${foot(lv, 'Number Detective', code, key)}</div>`;
  }

  /* ---------------------------------------------------------------- the document */
  const LEVELS = [
    { l: 1, style: 'A', name: 'All about N', range: '1 to 10', half: true },
    { l: 2, style: 'A', name: 'All about N', range: '11 to 20', half: true },
    { l: 3, style: 'B', name: 'Number of the Day', range: '21 to 99', half: true },
    { l: 4, style: 'B', name: 'Number of the Day', range: '111 to 899', half: true },
    { l: 5, style: 'C', name: 'Number Detective', range: '101 to 899 (within 1,000)', half: false },
    { l: 6, style: 'C', name: 'Number Detective', range: '1,002 to 8,959 (the digits make a time)', half: false },
    { l: 7, style: 'D', name: 'Number Detective', range: '1.01 to 9.99', half: false },
  ];
  function plan(level, code) {
    const r = rng((code >>> 0) * 7919 + level * 104729);
    return level <= 2 ? planA(level, r) : level <= 4 ? planB(level, r) : level <= 6 ? planC(level, r) : planD(level, r);
  }
  function page(P, key, half, code) {
    DASH = P.style === 'C' || P.style === 'D';
    const one = h => P.style === 'A' ? styleA(P, key, h, code) : P.style === 'B' ? styleB(P, key, h, code) : P.style === 'C' ? styleC(P, key, code) : styleD(P, key, code);
    const out = half ? one(true) + one(true) : one(false);
    DASH = false;
    return `<section class="sheet${key ? ' key' : ''}">${out}</section>`;
  }
  function make(level, opt) {
    opt = Object.assign({ code: 1000, half: false, key: true, fonts: '' }, opt || {});
    level = Math.max(1, Math.min(7, Math.round(+level) || 1));
    const code = Math.max(0, Math.round(+opt.code) || 0), half = !!opt.half && level <= 4;
    const P = plan(level, code);
    const pages = [page(P, false, half, code)];
    if (opt.key) pages.push(page(P, true, half, code));
    const what = `Level ${level} · ${P.name} · ${half ? 'half page, two copies to cut apart' : 'full page'} · code ND-${code}`;
    const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Number of the Day · Level ${level}</title><style>${css(opt.fonts || '')}</style></head><body>`
      + `<div class="tools"><button onclick="print()">Print or save as PDF</button> &nbsp; ${pages.length} A4 ${pages.length > 1 ? 'pages' : 'page'}${opt.key ? ': the sheet, then its answer key' : ''}. ${esc(what)}.</div>${pages.join('')}</body></html>`;
    return { html, pages: pages.length, number: P.number, answers: P.A, level, half, style: P.style };
  }
  function open(level, opt) {
    const D = make(level, opt), w = (opt && opt.win) || W.open('', '_blank'); if (!w) return D;
    w.document.write(D.html); w.document.close(); window.AwsajDocFb && window.AwsajDocFb(w); return D;
  }

  function css(F) {
    return `@font-face{font-family:Andika;src:url('${F}andika-latin-400-normal.woff');font-weight:400}
@font-face{font-family:Andika;src:url('${F}andika-latin-700-normal.woff');font-weight:700}
@font-face{font-family:Lexend;src:url('${F}lexend-latin-400-normal.woff');font-weight:400}
@font-face{font-family:Lexend;src:url('${F}lexend-latin-700-normal.woff');font-weight:700}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#E9E6DF}
body{font-family:Andika,'DejaVu Sans',sans-serif;color:${INK};-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:A4;margin:0}
.tools{padding:10px;font:15px Lexend,system-ui;text-align:center}.tools button{font:700 16px Lexend,system-ui;padding:10px 18px;border-radius:10px;border:2px solid #1F4E8C;background:#1F4E8C;color:#fff;cursor:pointer}
.sheet{width:210mm;height:297mm;background:#fff;margin:0 auto 10px;position:relative;overflow:hidden;display:flex;flex-direction:column;page-break-after:always;break-after:page}
@media print{html,body{background:#fff}.tools{display:none}.sheet{margin:0}}
.pg{flex:1;display:flex;flex-direction:column;padding:10mm 10mm 7mm;gap:4mm;min-height:0}
.pg:not(.half){position:relative}.pg:not(.half):after{content:'© 2027 Cultivating the Digital';position:absolute;left:0;right:0;bottom:4.2mm;text-align:center;font:400 6pt/2.2mm Lexend,sans-serif;color:#666}.half .foot span:first-child:after{content:'© 2027 Cultivating the Digital';position:absolute;left:0;right:0;text-align:center;font:400 6pt/3mm Lexend,sans-serif;color:#666}
.half{height:148.5mm;flex:none;padding:7mm 10mm 5mm;gap:3.2mm}
.half+.half{border-top:1.4px dashed ${GUIDE}}
.top{display:flex;align-items:flex-end;gap:3mm;font:700 11pt Andika;height:7mm;flex:none}
.top i{flex:1;border-bottom:1.3px solid ${INK};height:5mm}
.fort{font:700 11pt Lexend}
.keytag{font:700 9pt Lexend;letter-spacing:.09em;text-transform:uppercase;background:${RED};color:#fff;border-radius:1.3mm;padding:1mm 2.4mm;align-self:center}
.pill{font:700 9pt Lexend;color:${BLUE};border:1.4px solid ${BLUE};border-radius:3mm;padding:.7mm 3mm;margin-left:2mm;white-space:nowrap;align-self:center}
.g{display:grid;gap:4mm;min-height:0;min-width:0}
.bx{border:1.5px solid ${INK};border-radius:4mm;padding:2.8mm 3.5mm 3.2mm;display:flex;flex-direction:column;min-width:0;min-height:0}
.dash{border-style:dashed;border-width:1.6px}
.lb{display:flex;align-items:flex-start;gap:2mm;font:700 12pt/1.2 Andika;flex:none}
.lb small{font:400 10.5pt/1.25 Andika;display:block;color:#3A4654}
.n{flex:none;width:6.4mm;height:6.4mm;border-radius:50%;background:${BLUE};color:#fff;font:700 9.5pt/1 Lexend;display:flex;align-items:center;justify-content:center;margin-top:-.2mm}
.key .n{background:${BLUE}}
.c{flex:1;display:flex;align-items:center;justify-content:center;gap:4mm;min-height:0;padding-top:1.5mm}
.col{flex-direction:column}
.ab{display:inline-flex;align-items:center;justify-content:center;border:1.5px solid ${INK};border-radius:2.2mm;background:#fff;flex:none;overflow:hidden}
.ov{font:700 14pt/1 Lexend;border:1.6px solid ${INK};border-radius:50%;padding:2.4mm 6mm;display:inline-block}
.ov.on{border:2.6px solid ${RED};color:${RED};box-shadow:0 0 0 1px ${RED}}
.wl{display:inline-flex;align-items:flex-end;justify-content:center;border-bottom:1.4px solid ${INK};height:9mm;vertical-align:bottom;min-width:0;overflow:visible}
.wl .k{padding-bottom:.7mm;white-space:nowrap}
.k{color:${RED};font:700 15pt/1 Andika;font-style:normal}
.cc{width:11mm;height:11mm;border:1.5px solid ${INK};border-radius:50%;display:flex;align-items:center;justify-content:center}
.pi{display:flex;align-items:center;justify-content:center;padding:1.4mm;margin:0 .8mm;border-radius:3.5mm}
.pi.on{box-shadow:0 0 0 2.4px ${RED}}
table.t{border-collapse:separate;border-spacing:0;border:1.5px solid ${INK};border-radius:2.5mm;overflow:hidden}
table.t td,table.t th{border-right:1.2px solid ${INK};border-bottom:1.2px solid ${INK};text-align:center;font:700 11.5pt Andika}
table.t tr>*:last-child{border-right:0} table.t tr:last-child>*{border-bottom:0}
table.t th{background:${SOFT};height:8.5mm;padding:0 2mm}
.foot{font:400 7.5pt Lexend;color:#7A838E;display:flex;justify-content:space-between;flex:none;height:3mm;align-items:flex-end}
.key .foot span:first-child{color:${RED}}`;
  }

  W.AwsajNFDay = { LEVELS, make, open, _internal: { plan, words, decWords, bigSmall, factorPairs } };
  if (typeof module !== 'undefined' && module.exports) module.exports = W.AwsajNFDay;
})(typeof window !== 'undefined' ? window : globalThis);
