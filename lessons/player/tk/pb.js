/* Tool kit, planned tools batch B: arrowcards (Place value arrow cards), countingstick (Counting stick), sharemat (Share and
   group: deal one by one), partmat (Part-whole mat with counters). Loaded by tools.js after tk/tk.js, tk/w1a.js and tk/w2.js
   (it uses AwsajW1.gestures / textSVG and AwsajW2.pic / arrow), before the four tool files; adds tk/pb.css.
   These four keys had no tool before (the lessons' best-tools rows showed them as "coming soon"), so this file also
   registers them in the player's tool list (LESSON_TOOLS_EXTRA): each opens its kit tool, with the problem's set-up. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK || !window.AwsajW1 || !window.AwsajW2 || window.AwsajPB) return;
  const { esc, fmt } = TK.util;
  const ME = (document.currentScript && document.currentScript.src) || '';
  if (ME && !document.querySelector('link[href*="tk/pb.css"]')) {
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = ME.replace(/pb\.js(\?.*)?$/, 'pb.css'); (document.head || document.documentElement).appendChild(l);
  }
  /* number words (US: "three hundred forty-seven"; decimals as "and forty-five hundredths") */
  const ONES = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
  const TENS = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
  function w999(n) {
    const h = Math.floor(n / 100), r = n % 100, out = [];
    if (h) out.push(ONES[h] + ' hundred');
    if (r) out.push(r < 20 ? ONES[r] : TENS[Math.floor(r / 10)] + (r % 10 ? '-' + ONES[r % 10] : ''));
    return out.join(' ');
  }
  function words(n, dec) {
    n = Math.floor(Math.abs(n));
    let s = '';
    if (!n) s = 'zero';
    else {
      const parts = [], big = [[1e9, 'billion'], [1e6, 'million'], [1e3, 'thousand']];
      for (const [v, w] of big) if (n >= v) { parts.push(w999(Math.floor(n / v) % 1000) + ' ' + w); n %= v; }
      if (n) parts.push(w999(n));
      s = parts.join(' ');
    }
    if (dec && +dec) {
      const d = String(dec), dn = parseInt(d, 10), unit = ['', 'tenth', 'hundredth', 'thousandth'][d.length];
      s += ' and ' + w999(dn) + ' ' + unit + (dn === 1 ? '' : 's');
    }
    return s;
  }
  /* a plain counter (two-colour counter look) or a picture from tools2.js */
  function counter(x, y, r, fill, cls = '') {
    return `<circle class="pb-ctr ${cls}" cx="${x}" cy="${y}" r="${r}" style="fill:${esc(fill)}"/><circle class="pb-ctr-in" cx="${x}" cy="${y}" r="${r * 0.62}"/>`;
  }
  const PICS = () => window.AwsajW2.KINDS();
  const kindOf = k => { k = String(k || '').toLowerCase().replace(/s$/, ''); if (k === 'sweet' || k === 'counter' || !k) return 'counter'; if (k === 'strawberry' || k === 'cherry') return 'apple'; return PICS().includes(k) ? k : 'counter'; };
  // the slides' own drawing of a thing (tk/slidecolors.js), when it has one color there: '' = none
  const slideKind = (k, n) => { const S = window.AwsajSlide; if (!S) return ''; k = S.kindFor(k, n); if (S.has(k) && S.eachOf(k)) return 'counter'; return S.has(k) && S.things().some(t => t.k === k) ? k : ''; };
  function item(kind, x, y, z, fill) {   // centre x, y; size z
    const sa = kind !== 'counter' && !/cube|counter/.test(kind) && window.AwsajSlide && window.AwsajSlide.has(kind) && window.AwsajSlide.art(kind); if (sa) return `<svg x="${x - z / 2}" y="${y - z / 2}" width="${z}" height="${z}" viewBox="0 0 100 100" overflow="visible">${sa}</svg>`;
    if (kind === 'counter') return counter(x, y, z * 0.46, fill || '#e5484d');
    return window.AwsajW2.pic(kind, fill || window.AwsajW2.COLN[window.AwsajW2.KIND_COL[kind] || 'red'], x - z / 2, y - z / 2, z);
  }
  // dark or white writing on a coloured card
  function inkOn(hex) {
    const m = String(hex || '').match(/^#?([0-9a-f]{6})$/i); if (!m) return '#1f2a37';
    const v = parseInt(m[1], 16), c = [v >> 16 & 255, v >> 8 & 255, v & 255].map(x => { x /= 255; return x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4; });
    const L = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
    return (L + 0.05) / 0.05 > 4.5 ? '#1f2a37' : '#ffffff';
  }
  const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
  // a fraction as text ("5/4" -> "1 1/4"): the SVG / HTML writers stack it
  function fracStr(n, d) {
    if (d === 1) return fmt(n);
    const g = gcd(n, d); n /= g; d /= g; if (d === 1) return fmt(n);
    const w = Math.floor(n / d), r = n - w * d;
    return (w ? fmt(w) + ' ' : '') + r + '/' + d;
  }
  const htmlNum = s => TK.util.fracText(String(s));
  /* SVG text centred at x, y with every a/b written stacked (never a slash), as many as the text has */
  function textSVG(x, y, str, size, cls = 't-ink') {
    const parts = String(str == null ? '' : str).split(/(\d+\/\d+)/).filter(t => t !== '');
    const fs = size * 0.8, wOf = t => /^\d+\/\d+$/.test(t) ? Math.max(...t.split('/').map(z => z.length)) * fs * 0.62 + 10 : [...t.replace(/ $/, '')].reduce((a, c) => a + (c === ' ' ? 0.3 : c === ',' || c === '.' ? 0.3 : 0.56), 0) * size + (/ $/.test(t) ? size * 0.1 : 0);
    const ws = parts.map(wOf), tot = ws.reduce((a, b) => a + b, 0); let x0 = x - tot / 2, g = '';
    parts.forEach((t, i) => {
      if (/^\d+\/\d+$/.test(t)) { const [n, d] = t.split('/'); g += window.AwsajW1.fracSVG(x0 + ws[i] / 2, y, n, d, fs, cls); }
      else g += `<text x="${x0}" y="${y}" font-size="${size}" text-anchor="start" dominant-baseline="middle" font-weight="700" class="${cls}" pointer-events="none" xml:space="preserve">${esc(t.replace(/ $/, ''))}</text>`;
      x0 += ws[i];
    });
    return g;
  }
  // register the four keys in the player (player.js copies LESSON_TOOLS_EXTRA into its TOOLS when it loads)
  const open = k => function (cfg) { return TK.open(k, cfg); };
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    arrowcards: ['🃏 Place value arrow cards', open('arrowcards')],
    countingstick: ['📏 Counting stick', open('countingstick')],
    sharemat: ['🍽️ Share and group', open('sharemat')],
    partmat: ['⚪ Part-whole mat', open('partmat')],
  });
  ['arrowcards', 'countingstick', 'sharemat', 'partmat'].forEach(k => { window.LESSON_TOOLS_EXTRA[k]._wy = true; });
  window.AwsajPB = { textSVG, words, counter, item, kindOf, slideKind, inkOn, gcd, fracStr, htmlNum };
})();
