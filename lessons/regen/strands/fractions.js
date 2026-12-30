/* Elementary Math: Regenerate engine, Fractions, Decimals and Percentages strand.
 *
 * Plug-in for lessons/regen/regen.js (contract: handoff/regen-strands/README.md).
 * Registers the strand's number, picture and model types (no word problems).
 *
 * Answer formats (meta.format):
 *   'number'    : one joined box per number (decimals get the blank circles between digit spaces).
 *   'fraction'  : ans = [numerator, denominator]. Drawn as STACKED BOXES (Tim, 4 Dec): the numerator
 *                 joined box, a thick bar as wide as the wider box, the denominator joined box.
 *   'mixed'     : ans = [whole, numerator, denominator]: the whole-number box to the left,
 *                 vertically centered beside the stacked fraction.
 *   'fractions' : a list of fractions (ordering): ans = [n1, d1, n2, d2, ...], meta.groups = [[0,1],[2,3],...].
 *   meta.answerText is the answer as a teacher reads it ('2 3/4', '1/9, 3/9, 5/9').
 *
 * Pictures use the site's fraction look (lessons/_kit/defs/_g4_fractions.py): shaded parts #9ecbe8,
 * white parts, #222 outlines. Every part is its own shape so a checker can count it, and equal parts
 * are drawn with exactly equal widths (bars) or equal angles (circles).
 * Picture groups: <g data-part="bar0">, "pie0", "grid0", "line", "model", "chart" ...
 * Decimal points in given numbers are drawn big and bold in pictures (a bold tspan).
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit;
  var ri = K.ri, pick = K.pick, shuffle = K.shuffle, mulberry = K.mulberry, svgWrap = K.svgWrap;

  // ------------------------------------------------------------ numbers
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a; }
  function lcm(a, b) { return a / gcd(a, b) * b; }
  function F(n, d) { return n + '/' + d; }
  function M(w, n, d) { return n === 0 ? String(w) : (w ? w + ' ' + F(n, d) : F(n, d)); }
  // n/d (any size) -> lowest terms, as a mixed number when 1 or more
  function low(n, d) { var g = gcd(n, d); return { n: n / g, d: d / g }; }
  function toMixed(n, d) { var l = low(n, d); return { w: Math.floor(l.n / l.d), n: l.n % l.d, d: l.d }; }
  // answers
  function ansFrac(n, d) { return { ans: [String(n), String(d)], join: '/', leak: 'joined', format: 'fraction', text: F(n, d) }; }
  function ansMixed(w, n, d) {
    if (!w) return ansFrac(n, d);
    return { ans: [String(w), String(n), String(d)], join: '/', leak: 'joined', format: 'mixed', text: M(w, n, d) };
  }
  function ansNum(s) { return { ans: [String(s)], format: 'number', text: String(s) }; }
  // decimals as exact strings: (integer units, dp) <-> '3.07'
  function dstr(units, dp) {
    var neg = units < 0, s = String(Math.abs(units));
    if (dp === 0) return (neg ? '-' : '') + s;
    while (s.length <= dp) s = '0' + s;
    var out = s.slice(0, s.length - dp) + '.' + s.slice(s.length - dp);
    return (neg ? '-' : '') + out;
  }
  function trim0(s) { return s.indexOf('.') >= 0 ? s.replace(/0+$/, '').replace(/\.$/, '') : s; }
  function dpOf(s) { var i = String(s).indexOf('.'); return i < 0 ? 0 : String(s).length - i - 1; }
  function units(s, dp) { s = String(s); var p = s.split('.'), f = (p[1] || ''); while (f.length < dp) f += '0'; return Number(p[0] + f); }

  // ------------------------------------------------------------ pictures
  var BLUE = '#9ecbe8', ORNG = '#f6b26b', INK = '#222', GREEN = '#9fd38a', FONT = 'Andika,sans-serif';
  var DEC = { t: '#e86fa6', h: '#7d5ba6', th: '#2e9fb0' };
  function f2(x) { return (Math.round(x * 100) / 100).toString(); }
  function txt(x, y, s, fs, extra) {
    return '<text x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="middle" font-size="' + fs + '" font-weight="700" font-family="' + FONT + '"' + (extra || '') + '>' + s + '</text>';
  }
  // a decimal in a picture: the point is big and bold
  function decTxt(x, y, s, fs) {
    s = String(s);
    var i = s.indexOf('.');
    var body = i < 0 ? s : s.slice(0, i) + '<tspan font-size="' + Math.round(fs * 1.35) + '" font-weight="900">.</tspan>' + s.slice(i + 1);
    return '<text x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="middle" font-size="' + fs + '" font-weight="700" font-family="' + FONT + '">' + body + '</text>';
  }
  // a stacked fraction label (numerator over a bar over the denominator)
  function sfrac(cx, cy, n, d, fs) {
    var w = Math.max(String(n).length, String(d).length) * fs * 0.62 + 8;
    return '<g data-part="sfrac">' + txt(cx, cy - 6, n, fs) + '<line x1="' + f2(cx - w / 2) + '" y1="' + f2(cy) + '" x2="' + f2(cx + w / 2) + '" y2="' + f2(cy) + '" stroke="' + INK + '" stroke-width="2.5"/>' +
      txt(cx, cy + fs + 2, d, fs) + '</g>';
  }
  // one bar of d equal parts; fills[i] = color of part i (null = white); crosses = parts with an X
  function barG(name, x, y, w, h, d, fills, crosses) {
    var cw = w / d, s = '<g data-part="' + name + '">';
    for (var i = 0; i < d; i++) {
      s += '<rect x="' + f2(x + i * cw) + '" y="' + y + '" width="' + f2(cw) + '" height="' + h + '" fill="' + (fills[i] || '#fff') + '" stroke="' + INK + '" stroke-width="2"/>';
    }
    (crosses || []).forEach(function (i) {
      var a = x + i * cw + 6, b = x + (i + 1) * cw - 6;
      s += '<line data-x="1" x1="' + f2(a) + '" y1="' + (y + 6) + '" x2="' + f2(b) + '" y2="' + (y + h - 6) + '" stroke="#c0392b" stroke-width="3"/>' +
        '<line data-x="2" x1="' + f2(a) + '" y1="' + (y + h - 6) + '" x2="' + f2(b) + '" y2="' + (y + 6) + '" stroke="#c0392b" stroke-width="3"/>';
    });
    return s + '</g>';
  }
  function fillsK(d, k, col) { var a = []; for (var i = 0; i < d; i++) a.push(i < k ? (col || BLUE) : null); return a; }
  // a circle cut into d equal sectors, the first k shaded (from 12 o'clock, clockwise)
  function pieG(name, cx, cy, r, d, k) {
    var s = '<g data-part="' + name + '">';
    if (d === 1) return s + '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="' + (k ? BLUE : '#fff') + '" stroke="' + INK + '" stroke-width="2.5"/></g>';
    for (var i = 0; i < d; i++) {
      var a0 = -Math.PI / 2 + 2 * Math.PI * i / d, a1 = -Math.PI / 2 + 2 * Math.PI * (i + 1) / d;
      var x0 = cx + r * Math.cos(a0), y0 = cy + r * Math.sin(a0), x1 = cx + r * Math.cos(a1), y1 = cy + r * Math.sin(a1);
      s += '<path d="M ' + cx + ' ' + cy + ' L ' + x0.toFixed(3) + ' ' + y0.toFixed(3) + ' A ' + r + ' ' + r + ' 0 0 1 ' + x1.toFixed(3) + ' ' + y1.toFixed(3) + ' Z" fill="' + (i < k ? BLUE : '#fff') + '" stroke="' + INK + '" stroke-width="2"/>';
    }
    return s + '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="none" stroke="' + INK + '" stroke-width="2.5"/></g>';
  }
  // a rectangle cut into rows x cols equal squares, the first k shaded (column by column)
  function gridG(name, x, y, rows, cols, c, k, colFirst) {
    var s = '<g data-part="' + name + '">';
    for (var j = 0; j < cols; j++) for (var i = 0; i < rows; i++) {
      var idx = colFirst === false ? i * cols + j : j * rows + i;
      s += '<rect x="' + f2(x + j * c) + '" y="' + f2(y + i * c) + '" width="' + c + '" height="' + c + '" fill="' + (idx < k ? BLUE : '#fff') + '" stroke="' + INK + '" stroke-width="' + (rows * cols >= 100 ? 1 : 2) + '"/>';
    }
    return s + '<rect x="' + x + '" y="' + y + '" width="' + cols * c + '" height="' + rows * c + '" fill="none" stroke="' + INK + '" stroke-width="2.5"/></g>';
  }
  // k parts shaded in all over several bars of d parts each (full bars first)
  function bars(d, k, nb, w, h) {
    nb = nb || Math.max(1, Math.ceil(k / d)); w = w || 420; h = h || (nb === 1 ? 130 : nb === 2 ? 100 : 76);
    var s = '';
    for (var b = 0; b < nb; b++) s += barG('bar' + b, 4, 4 + b * (h + 14), w, h, d, fillsK(d, Math.max(0, Math.min(d, k - b * d))));
    return svgWrap(w + 8, nb * (h + 14) - 6, s, 'fraction bars');
  }
  function pies(d, k, n, r) {
    n = n || Math.max(1, Math.ceil(k / d)); r = r || 70;
    // 3 or more circles: two in a row, so each circle stays big on the card
    var s = '', gap = 26, cols = n <= 2 ? n : 2, rows = Math.ceil(n / cols);
    for (var i = 0; i < n; i++) s += pieG('pie' + i, 4 + r + (i % cols) * (2 * r + gap), 4 + r + Math.floor(i / cols) * (2 * r + gap), r, d, Math.max(0, Math.min(d, k - i * d)));
    return svgWrap(8 + cols * 2 * r + (cols - 1) * gap, 8 + rows * 2 * r + (rows - 1) * gap, s, 'fraction circles');
  }
  function arrowDown(x, yTop, yTip) {
    return '<g data-part="arrow"><line x1="' + f2(x) + '" y1="' + yTop + '" x2="' + f2(x) + '" y2="' + (yTip - 16) + '" stroke="#1F4E8C" stroke-width="5"/>' +
      '<polygon points="' + f2(x - 12) + ',' + (yTip - 16) + ' ' + f2(x + 12) + ',' + (yTip - 16) + ' ' + f2(x) + ',' + yTip + '" fill="#1F4E8C"/></g>';
  }

  // ------------------------------------------------------------ shared bits
  function story(P, r, line) { return P.story ? line.replace('{name}', K.storyName(r)) : ''; }
  var THINGS = ['dates', 'pencils', 'beads', 'stickers', 'shells', 'marbles', 'cards', 'stamps'];
  function out(core, a, meta) {
    core.ans = a.ans; if (a.join) core.join = a.join; if (a.leak) core.leak = a.leak;
    core.meta = Object.assign({ format: a.format, answerText: a.text }, meta || {});
    return core;
  }
  function bandD(d) { return d <= 2 ? 0 : d <= 4 ? 1 : d <= 6 ? 2 : d <= 8 ? 3 : d <= 10 ? 4 : 5; }
  var NAMES_DEN = { 2: 'halves', 3: 'thirds', 4: 'fourths', 5: 'fifths', 6: 'sixths', 7: 'sevenths', 8: 'eighths', 9: 'ninths', 10: 'tenths', 11: 'elevenths', 12: 'twelfths' };
  // every denominator has its own name (22 Dec): "parts" is not a name ("both in parts (24)")
  var ORD_ONES = ['', 'first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth'], ORD_TENS = { 2: 'twent', 3: 'thirt', 4: 'fort', 5: 'fift', 6: 'sixt', 7: 'sevent', 8: 'eight', 9: 'ninet' };
  var ORD_TEEN = { 13: 'thirteenths', 14: 'fourteenths', 15: 'fifteenths', 16: 'sixteenths', 17: 'seventeenths', 18: 'eighteenths', 19: 'nineteenths' };
  function denWord(d) {
    if (NAMES_DEN[d]) return NAMES_DEN[d];
    if (ORD_TEEN[d]) return ORD_TEEN[d];
    if (d >= 20 && d < 100) return ORD_TENS[Math.floor(d / 10)] + (d % 10 ? 'y-' + ORD_ONES[d % 10] + 's' : 'ieths');
    return d === 100 ? 'hundredths' : d === 1000 ? 'thousandths' : 'parts';
  }
  // the words of every problem, tidied in one place (22 Dec): "1 tenths" -> "1 tenth", "1 more makes", no "?." or "..", and a
  // sentence in a step starts with a capital letter
  var ONE_OF = /(^|[^\d.,\/−+×÷]\s|[^\d.,\/\s]|[−+×÷=]\s)1 ((?:more |equal |small |shaded |full |whole |decimal )?)(halves|wholes|ones|tens|hundreds|thousands|marks|jumps|parts|places|pieces|columns|rows|bars|groups|lines|spaces|intervals|squares|people|[a-z]+ths|thirds|quarters)\b/g;
  function oneWord(w) { return w === 'halves' ? 'half' : w === 'people' ? 'person' : w.replace(/s$/, ''); }
  function tidy(x, sentence) {
    if (typeof x !== 'string' || x.indexOf('<svg') >= 0) return x;
    x = x.replace(ONE_OF, function (m, a, b, w) { return a + '1 ' + b + oneWord(w); })
      .replace(/(^|[^\d.,\/]\s|^)1 more make 1 whole/g, '$11 more makes 1 whole').replace(/\?\.(?=\s|$)/g, '?').replace(/([^.])\.\.(?=\s|$)/g, '$1.');
    if (sentence) x = x.replace(/^[a-z]/, function (c) { return c.toUpperCase(); }).replace(/([.?!] )([a-z])(?=[a-z]* )/g, function (m, a, c) { return a + c.toUpperCase(); });
    return x;
  }
  function tidyCore(c) {
    ['prompt', 'story', 'frame', 'mistake'].forEach(function (k) { if (c[k]) c[k] = tidy(c[k]); });
    if (c.steps) c.steps = c.steps.map(function (s) { return Object.assign({}, s, { text: tidy(s.text, true), change: tidy(s.change), say: tidy(s.say, true) }); });
    if (c.choices && c.choices.why) c.choices.why = c.choices.why.map(function (w) { return tidy(String(w).replace(/([^.])\.+$/, '$1')); });
    if (c.meta && c.meta.answerText) c.meta.answerText = tidy(c.meta.answerText);
    return c;
  }
  function properK(r, d, unit) { if (unit) return 1; for (var t = 0; t < 50; t++) { var k = ri(r, 2, d - 1); if (gcd(k, d) === 1 || t > 30) return k; } return d - 1; }

  var DEFS = {};
  function reg(name, def) {
    // params.form 'choices' (the lesson's "Circle the answer. | a) ... b) ... c) ..."): the same problem, answered by
    // lettered choices (regen.js choiceAnswer) instead of boxes. Only for one number, fraction or mixed number answers.
    var b0 = def.build;
    def.build = function (v, P) { var core = b0(v, P); return tidyCore(P && P.form === 'choices' ? toChoices(core, P) : core); };
    DEFS[name] = def; Regen.register(name, def);
  }
  // ------------------------------------------------------------ lettered choices (params.form 'choices')
  // a choice's value as a rational [num, den]: '6', '0.75', '1,250', '3/4', '2 3/4'
  function ratOf(s) {
    s = String(s).replace(/,/g, '');
    var m = /^(\d+) (\d+)\/(\d+)$/.exec(s); if (m) return [+m[1] * +m[3] + +m[2], +m[3]];
    m = /^(\d+)\/(\d+)$/.exec(s); if (m) return [+m[1], +m[2]];
    m = /^(\d+)(?:\.(\d+))?$/.exec(s); if (m) return [Number(m[1] + (m[2] || '')), Math.pow(10, (m[2] || '').length)];
    return null;
  }
  function sameVal(a, b) { var x = ratOf(a), y = ratOf(b); return !!x && !!y && x[0] * y[1] === y[0] * x[1]; }
  function choiceText(ans) { return ans.length === 3 ? ans[0] + ' ' + ans[1] + '/' + ans[2] : ans.length === 2 ? ans[0] + '/' + ans[1] : String(ans[0]); }
  function wrongOnes(ans, fmtName) {
    // the usual mistakes for each answer form: the place value slip, one off, upside down, the whole one off
    var c = [];
    if (fmtName === 'fraction') {
      var n = +ans[0], d = +ans[1];
      c.push(d + '/' + n, (n + 1) + '/' + d, n + '/' + (d + n), (n > 1 ? n - 1 : n + 2) + '/' + d, n + '/' + (2 * d));
    } else if (fmtName === 'mixed') {
      var w = +ans[0], n2 = +ans[1], d2 = +ans[2];
      c.push((w + 1) + ' ' + n2 + '/' + d2, w + ' ' + (n2 + 1 < d2 ? n2 + 1 : n2 - 1) + '/' + d2, (w > 1 ? w - 1 : w + 2) + ' ' + n2 + '/' + d2, w + ' ' + n2 + '/' + (d2 + 1));
    } else {
      var s = String(ans[0]).replace(/,/g, ''), dp = dpOf(s), u = units(s, dp);
      if (dp) c.push(trim0(dstr(u, dp + 1)), trim0(dstr(u, dp - 1)), trim0(dstr(u + 1, dp)), trim0(dstr(Math.max(0, u - 1), dp)), trim0(dstr(u, dp + 2)));
      else c.push(K.fmt(u * 10), K.fmt(u + 1), K.fmt(Math.max(0, u - 1)), K.fmt(u + 10), K.fmt(u * 100));
    }
    return c;
  }
  function toChoices(core, P) {
    var f = core.meta && core.meta.format;
    if (['number', 'fraction', 'mixed'].indexOf(f) < 0 || core.ans.some(function (a) { return !/^[\d,.]+$/.test(String(a)); })) throw new Error('choices: not a single number answer');
    var right = choiceText(core.ans), cand = [], m = /^(\d+ \d+\/\d+|\d+\/\d+|[\d,]*\.?\d+) = /.exec(core.mistake || '');
    if (m) cand.push(m[1]);
    cand = cand.concat(wrongOnes(core.ans, f));
    var items = [right], n = P.nch === 3 ? 3 : 4;
    cand.forEach(function (x) { if (items.length < n && ratOf(x) && ratOf(x)[1] > 0 && items.indexOf(x) < 0 && !items.some(function (y) { return sameVal(x, y); })) items.push(x); });
    if (items.length < n) throw new Error('choices: not enough wrong ones');
    var r = mulberry(K.fnv(right + '|' + (core.mistake || '') + '|' + core.prompt + (/\d/.test(core.prompt) ? '' : '|' + core.frame)));   // "Find the missing number.": the numbers are in the frame
    items = shuffle(r, items);
    var steps = core.steps.slice(), last = steps[steps.length - 1], L = 'ABCD'.charAt(items.indexOf(right));
    steps[steps.length - 1] = Object.assign({}, last, { text: last.text.split(' ').length <= 9 ? last.text.replace(/\.$/, '') + '. Circle it.' : last.text,
      change: String(last.change).indexOf(right) >= 0 ? last.change + ' (' + L + ')' : right + ' (' + L + ')' });
    return Object.assign({}, core, {
      prompt: core.prompt + ' Circle the answer.', frame: (core.frame || '').replace(/\[\]/g, '?'),
      choices: { items: items, right: items.indexOf(right) }, meta: Object.assign({}, core.meta, { form: 'choices', answerText: null, value: right })
    });
  }

  // ================================================================ 1. equal parts
  reg('fractions_parts', {
    label: 'How many equal parts?', grades: ['G1', 'G2', 'G3'], defaults: { G1: 1, G2: 4, G3: 5 },
    tiers: function () {
      return [{ ds: [2, 3, 4], shape: 'bar', simple: 1 }, { ds: [2, 3, 4], shape: 'pie', simple: 1 }, { ds: [5, 6, 8], shape: 'bar', simple: 1 },
        { ds: [5, 6, 8], shape: 'pie' }, { ds: [6, 8, 9], shape: 'grid' }, { ds: [10, 11, 12], shape: 'bar', simple: 1 }, { ds: [10, 12, 16], shape: 'grid' }];
    },
    pick: function (r, t) { return { d: pick(r, t.ds), shape: t.shape, ctx: ri(r, 1, 1e9) }; },
    build: function (v, P) {
      var pic, d = v.d;
      if (v.shape === 'bar') pic = bars(d, 0, 1, 480, 140);
      else if (v.shape === 'pie') pic = pies(d, 0, 1, 90);
      else { var rc = { 6: [2, 3], 8: [2, 4], 9: [3, 3], 10: [2, 5], 12: [3, 4], 16: [4, 4] }[d]; pic = svgWrap(rc[1] * 70 + 8, rc[0] * 70 + 8, gridG('grid0', 4, 4, rc[0], rc[1], 70, 0), 'grid'); }
      var r = mulberry(v.ctx || 1);
      return out({
        prompt: 'How many equal parts?', picture: pic,
        story: story(P, r, '{name} cuts a ' + (v.shape === 'pie' ? 'round cake' : v.shape === 'bar' ? 'long cake' : 'tray of cake') + ' into equal parts.'),
        steps: [{ text: 'Check the parts are the same size.', change: 'equal parts', say: 'Are all the parts the same size? Yes.' },
          { text: 'Touch and count each part once.', change: '1, 2, 3, ...', say: 'Count the parts with me.' },
          { text: 'Write how many equal parts.', change: String(d), say: 'There are ' + d + ' equal parts.' }],
        mistake: (d + 1) + ' = counted the lines, not the parts.'
      }, ansNum(d), { d: d, shape: v.shape });
    }
  });

  // ================================================================ 1b. equal parts, one half / one fourth shaded? (K to G3)
  // One shape (a bar, a square, a square cut in 4, a circle) cut into parts: equal (exactly) or not equal (clearly, or
  // a little at the top tiers). params.ask (the lesson's question):
  //   'equal'   Are the parts equal? (params.yn: 'unequal' equal / unequal, 'notequal' equal / not equal, 'yesno' Yes / No)
  //   'is'      Is one half shaded? / Does this show one fourth (quarter)? (params.verb 'does'): Yes / No
  //   'howmuch' How much is shaded? lettered choices (one half, one fourth (quarter), two fourths, three fourths, one whole)
  //   'groups'  {name} and {name} share 8 dates. Are the groups equal? (two plates of dates)
  // "fourths" leads, quarter in brackets (Tim, 17 Dec).
  var FR_WORD = { half: ['one half', 1, 2], quarter: ['one fourth (quarter)', 1, 4], threeq: ['three fourths (quarters)', 3, 4], third: ['one third', 1, 3] };
  var HOW = [['one half', 1, 2], ['one fourth (quarter)', 1, 4], ['two fourths', 2, 4], ['three fourths (quarters)', 3, 4], ['one whole', 1, 1]];
  function unequalW(r, n, lo, hi) {
    // n part sizes (sum 1) whose smallest / biggest ratio is between lo and hi: clearly different (lo .3, hi .55) or a little (.65, .8)
    for (var t = 0; t < 500; t++) {
      var w = [], i; for (i = 0; i < n; i++) w.push(0.5 + r());
      var mn = Math.min.apply(null, w), mx = Math.max.apply(null, w), q = mn / mx;
      if (q >= lo && q <= hi) { var S = w.reduce(function (a, b) { return a + b; }, 0); return w.map(function (x) { return x / S; }); }
    }
    var out = []; for (var j = 0; j < n; j++) out.push(j === 0 ? 2 : 1); var T = n + 1; return out.map(function (x) { return x / T; });
  }
  function eqShape(shape, sizes, shaded) {
    // sizes: part sizes (sum 1); shaded: list of part indexes. Every part is its own rect or path in <g data-part="shape0">.
    var s = '<g data-part="shape0" data-shape="' + shape + '">', n = sizes.length, i, W, H;
    var fill = function (i) { return shaded.indexOf(i) >= 0 ? BLUE : '#fff'; };
    if (shape === 'pie') {
      var cx = 124, cy = 124, R = 118, a = -Math.PI / 2;
      for (i = 0; i < n; i++) {
        var a1 = a + 2 * Math.PI * sizes[i], x0 = cx + R * Math.cos(a), y0 = cy + R * Math.sin(a), x1 = cx + R * Math.cos(a1), y1 = cy + R * Math.sin(a1);
        s += '<path d="M ' + cx + ' ' + cy + ' L ' + x0.toFixed(3) + ' ' + y0.toFixed(3) + ' A ' + R + ' ' + R + ' 0 ' + (sizes[i] > 0.5 ? 1 : 0) + ' 1 ' + x1.toFixed(3) + ' ' + y1.toFixed(3) + ' Z" fill="' + fill(i) + '" stroke="' + INK + '" stroke-width="2.5"/>';
        a = a1;
      }
      return svgWrap(248, 248, s + '<circle cx="' + cx + '" cy="' + cy + '" r="' + R + '" fill="none" stroke="' + INK + '" stroke-width="3"/></g>', 'a circle cut into parts');
    }
    if (shape === 'grid2') {
      // a square cut in 4 by one line down and one line across: sizes are [cx share, cy share] packed as 4 areas
      W = 260; var fx = sizes.fx, fy = sizes.fy, xs = [0, fx * W, W], ys = [0, fy * W, W], k = 0;
      for (var row = 0; row < 2; row++) for (var col = 0; col < 2; col++) {
        s += '<rect x="' + f2(4 + xs[col]) + '" y="' + f2(4 + ys[row]) + '" width="' + f2(xs[col + 1] - xs[col]) + '" height="' + f2(ys[row + 1] - ys[row]) + '" fill="' + fill(k) + '" stroke="' + INK + '" stroke-width="2.5"/>';
        k++;
      }
      return svgWrap(268, 268, s + '</g>', 'a square cut into 4 parts');
    }
    W = shape === 'square' ? 260 : 460; H = shape === 'square' ? 260 : 150;
    var x = 4;
    for (i = 0; i < n; i++) {
      var w = W * sizes[i];
      s += '<rect x="' + f2(x) + '" y="4" width="' + f2(w) + '" height="' + H + '" fill="' + fill(i) + '" stroke="' + INK + '" stroke-width="2.5"/>';
      x += w;
    }
    return svgWrap(W + 8, H + 8, s + '</g>', shape === 'square' ? 'a square cut into parts' : 'a bar cut into parts');
  }
  function grid2Sizes(eq, r, lo, hi) {
    var o = { fx: 0.5, fy: 0.5 };
    if (!eq) for (var t = 0; t < 200; t++) {
      o.fx = 0.5 + (r() < 0.5 ? -1 : 1) * (0.08 + 0.2 * r()); o.fy = r() < 0.5 ? 0.5 : 0.5 + (r() < 0.5 ? -1 : 1) * (0.08 + 0.2 * r());
      var A = [o.fx * o.fy, (1 - o.fx) * o.fy, o.fx * (1 - o.fy), (1 - o.fx) * (1 - o.fy)], q = Math.min.apply(null, A) / Math.max.apply(null, A);
      if (q >= lo && q <= hi) break;
    }
    var out = [o.fx * o.fy, (1 - o.fx) * o.fy, o.fx * (1 - o.fy), (1 - o.fx) * (1 - o.fy)]; out.fx = o.fx; out.fy = o.fy; return out;
  }
  function eqSizes(shape, n, eq, r, lo, hi) {
    if (shape === 'grid2') return grid2Sizes(eq, r, lo, hi);
    if (eq) { var a = []; for (var i = 0; i < n; i++) a.push(1 / n); return a; }
    return unequalW(r, n, lo, hi);
  }
  // parts that are not equal, and a shaded amount that is clearly not the fraction asked (22 Dec: 0.24 shaded was "not one fourth")
  function farSizes(shape, n, r, lo, hi, shaded, val) {
    var best = null, far = -1;
    for (var t = 0; t < 60 && far < 0.05; t++) {
      var z = eqSizes(shape, n, false, r, lo, hi), a = shaded.reduce(function (p, i) { return p + z[i]; }, 0), q = Math.abs(a - val);
      if (q > far) { far = q; best = z; }
    }
    return best;
  }
  function platesPic(a, b, nameA, nameB) {
    var s = '', per = 4, cell = 40;
    [[a, nameA], [b, nameB]].forEach(function (g, j) {
      var x0 = 10 + j * 250, rows = Math.max(1, Math.ceil(g[0] / per));
      s += '<g data-part="plate' + j + '"><ellipse cx="' + (x0 + 110) + '" cy="110" rx="112" ry="92" fill="#f4f4f4" stroke="' + INK + '" stroke-width="2.5"/>';
      for (var i = 0; i < g[0]; i++) {
        var cx = x0 + 110 - (Math.min(per, g[0]) - 1) * cell / 2 + (i % per) * cell, cy = 110 - (rows - 1) * cell / 2 + Math.floor(i / per) * cell;
        s += '<circle data-date="1" cx="' + f2(cx) + '" cy="' + f2(cy) + '" r="15" fill="#8b5a2b" stroke="' + INK + '" stroke-width="1.5"/>';
      }
      s += '</g>' + (g[1] ? txt(x0 + 110, 232, g[1], 26) : '');
    });
    return svgWrap(500, 244, s, 'two plates of dates');
  }
  reg('fractions_equal_shape', {
    label: 'Equal parts: one half, one fourth', grades: ['K', 'G1', 'G2', 'G3'], defaults: { K: 1, G1: 2, G2: 3, G3: 3 },
    tiers: function (P) {
      var ask = P.ask || 'equal';
      // every tier looks different on the card (the solver's score): the fraction asked, then a circle or not
      if (ask === 'is' && P.fr === 'third') return [{ fr: 'third', shapes: ['bar'], lo: 0.3, hi: 0.55, simple: 1 }, { fr: 'third', shapes: ['pie'], lo: 0.35, hi: 0.6, simple: 1 }];
      if (ask === 'is') return [{ fr: 'half', shapes: ['bar', 'square'], lo: 0.3, hi: 0.55, simple: 1 }, { fr: 'half', shapes: ['pie'], lo: 0.35, hi: 0.6, simple: 1 },
        { fr: 'quarter', shapes: ['bar', 'grid2'], lo: 0.3, hi: 0.55, simple: 1 }, { fr: 'quarter', shapes: ['pie'], lo: 0.45, hi: 0.7 },
        { fr: 'threeq', shapes: ['grid2', 'bar'], lo: 0.45, hi: 0.7 }, { fr: 'threeq', shapes: ['pie'], lo: 0.62, hi: 0.8 }];
      if (ask === 'howmuch') return [{ ns: [2], shapes: ['bar', 'square'], simple: 1 }, { ns: [2], shapes: ['pie'], simple: 1 },
        { ns: [4], shapes: ['bar', 'grid2'], simple: 1 }, { ns: [4], shapes: ['pie'] }];
      if (ask === 'groups') return [{ lo: 2, hi: 6, simple: 1 }, { lo: 8, hi: 10, simple: 1 }, { lo: 12, hi: 16 }];
      return [{ ns: [2], shapes: ['bar', 'square'], lo: 0.3, hi: 0.5, simple: 1 }, { ns: [3, 4], shapes: ['bar', 'square'], lo: 0.3, hi: 0.55, simple: 1 },
        { ns: [2, 3, 4], shapes: ['pie'], lo: 0.35, hi: 0.6 }, { ns: [4], shapes: ['grid2'], lo: 0.6, hi: 0.78 }, { ns: [5, 6], shapes: ['bar', 'pie'], lo: 0.65, hi: 0.8 }];
    },
    pick: function (r, t, P) {
      var ask = P.ask || 'equal', eq = r() < 0.5, shape, n;
      if (ask === 'groups') {
        for (var g = 0; g < 200; g++) { var tot = 2 * ri(r, Math.ceil(t.lo / 2), Math.floor(t.hi / 2)), a = tot / 2, b = a; if (!eq) { var d = ri(r, 1, Math.min(3, a - 1 > 0 ? a - 1 : 1)); a += d; b -= d; } if (b >= 1 && a <= 8) return { ask: ask, eq: a === b, a: a, b: b, ctx: ri(r, 1, 1e9) }; }
        return { ask: ask, eq: true, a: 3, b: 3, ctx: 1 };
      }
      if (ask === 'howmuch') {
        n = pick(r, t.ns); shape = n === 2 ? pick(r, t.shapes.filter(function (x) { return x !== 'grid2'; })) : pick(r, t.shapes);
        var k = ri(r, 1, n);
        return { ask: ask, shape: shape, n: n, k: k, sizes: eqSizes(shape, n, true, r), ctx: ri(r, 1, 1e9) };
      }
      if (ask === 'is') {
        var fw = FR_WORD[t.fr], den = fw[2], num = fw[1], why = eq ? '' : pick(r, ['unequal', 'unequal', 'count', 'shaded']);
        shape = pick(r, t.shapes); n = den; var kk = num;
        if (why === 'count') { n = den === 2 ? 3 : pick(r, (den === 3 ? [4, 5, 6] : [3, 5, 6]).filter(function (x) { return !(x === 6 && num === 3); })); kk = num; }
        if (why === 'shaded') { kk = num === 1 ? 2 : 2; if (den === 2) { n = 2; kk = 2; } }
        if (shape === 'grid2' && n !== 4) shape = 'bar';
        var sz, sh = []; for (var i = 0; i < kk; i++) sh.push(i);
        if (why === 'unequal' && r() < 0.5) sh = sh.map(function (x) { return n - 1 - x; });
        sz = why === 'unequal' ? farSizes(shape, n, r, t.lo, t.hi, sh, num / den) : eqSizes(shape, n, true, r, t.lo, t.hi);
        return { ask: ask, fr: t.fr, shape: shape, n: n, sizes: sz, shaded: sh, eq: !why, why: why, ctx: ri(r, 1, 1e9) };
      }
      n = pick(r, t.ns); shape = n === 4 ? pick(r, t.shapes) : pick(r, t.shapes.filter(function (x) { return x !== 'grid2'; }));
      return { ask: 'equal', shape: shape, n: n, sizes: eqSizes(shape, n, eq, r, t.lo, t.hi), eq: eq, ctx: ri(r, 1, 1e9) };
    },
    build: function (v, P) {
      var r = mulberry(v.ctx || 1), yn = P.yn || (P.grade === 'K' ? 'notequal' : 'unequal');
      var no = yn === 'yesno' ? 'No' : yn === 'notequal' ? 'not equal' : 'unequal', yes = yn === 'yesno' ? 'Yes' : 'equal';
      if (v.ask === 'groups') {
        var nm = shuffle(r, K.NAMES.slice()).slice(0, 2), tot = v.a + v.b, gy = v.eq ? yes : no;
        return {
          prompt: 'Are the groups equal? Circle.', story: nm[0] + ' and ' + nm[1] + ' share ' + tot + ' dates.', picture: platesPic(v.a, v.b, nm[0], nm[1]),
          steps: [{ text: 'Count the dates on each plate.', change: v.a + ' and ' + v.b, say: nm[0] + ' has ' + v.a + '. ' + nm[1] + ' has ' + v.b + '.' },
            { text: v.eq ? 'The numbers are the same.' : 'The numbers are not the same.', change: v.a + (v.eq ? ' = ' : ' ≠ ') + v.b, say: v.eq ? 'Equal groups have the same number.' : v.a + ' and ' + v.b + ' are not the same number.' },
            { text: 'Circle the answer.', change: 'circle ' + gy, say: 'The groups are ' + (v.eq ? 'equal' : 'not equal') + '.' }],
          ans: [], choices: { style: 'circle', items: [yes, no], right: v.eq ? 0 : 1, why: v.eq ? ['', 'the groups have the same number.'] : ['the numbers are different.', ''] },
          meta: { format: 'choice', ask: 'groups' }
        };
      }
      if (v.ask === 'howmuch') {
        var sh = []; for (var i = 0; i < v.k; i++) sh.push(i);
        var val = [v.k, v.n], right = HOW.filter(function (h) { return h[1] * val[1] === val[0] * h[2] && (v.n === 2 ? h[2] !== 4 : h[2] !== 2); })[0];
        // the other choices never have the same value (one half and two fourths are never both there)
        var others = HOW.filter(function (h) { return h !== right && h[1] * val[1] !== val[0] * h[2] && h[0] !== (v.n === 2 ? 'two fourths' : 'one half'); });
        others = shuffle(r, others).slice(0, P.nch === 3 ? 2 : 3);
        var items = shuffle(r, [right].concat(others)), names = items.map(function (h) { return h[0]; });
        return {
          prompt: 'How much is shaded? Circle it.', picture: eqShape(v.shape, v.sizes, sh),
          steps: [{ text: 'Count the equal parts.', change: v.n + ' equal parts', say: 'The whole has ' + v.n + ' equal parts.' },
            { text: 'Count the shaded parts.', change: v.k + ' shaded', say: v.k + (v.k === 1 ? ' part is' : ' parts are') + ' shaded.' },
            { text: 'Circle the words.', change: right[0], say: right[0] + ' is shaded.' }],
          ans: [], choices: { items: names, right: items.indexOf(right) }, mistake: 'Counted only the shaded parts, not all the equal parts.', meta: { format: 'choice', ask: 'howmuch' }
        };
      }
      var pic = eqShape(v.shape, v.sizes, v.shaded || []), m;
      if (v.ask === 'is') {
        var fw = FR_WORD[v.fr], q = P.verb === 'does' ? 'Does this show ' + fw[0] + '?' : 'Is ' + fw[0] + ' shaded?', a = v.eq ? 'Yes' : 'No';
        var reason = v.eq ? fw[2] + ' equal parts. ' + fw[1] + ' shaded.' : v.why === 'unequal' ? 'The parts are not equal.' : v.why === 'count' ? 'There are ' + v.n + ' parts, not ' + fw[2] + '.' : v.shaded.length + ' parts are shaded, not ' + fw[1] + '.';
        return {
          prompt: q + ' Circle Yes or No.', picture: pic,
          steps: [{ text: 'Are the parts equal?', change: v.why === 'unequal' ? 'not equal' : 'equal', say: v.why === 'unequal' ? 'The parts are not the same size.' : 'The parts are the same size.' },
            { text: 'Count the parts and the shaded parts.', change: v.n + ' parts, ' + v.shaded.length + ' shaded', say: 'There are ' + v.n + ' parts. ' + v.shaded.length + ' shaded.' },
            { text: reason.split(' ').length <= 12 ? reason : 'Decide.', change: 'circle ' + a, say: reason + ' Circle ' + a + '.' }],
          ans: [], choices: { style: 'circle', items: ['Yes', 'No'], right: v.eq ? 0 : 1, why: v.eq ? ['', 'it has ' + fw[2] + ' equal parts and ' + fw[1] + ' shaded.'] : [reason.toLowerCase().replace(/\.$/, '') + '.', ''] },
          meta: { format: 'choice', ask: 'is' }
        };
      }
      m = v.eq ? yes : no;
      return {
        prompt: yn === 'unequal' ? 'Are the parts equal? Circle equal or unequal.' : yn === 'notequal' ? 'Are the parts equal? Circle equal or not equal.' : 'Are the parts equal? Circle Yes or No.', picture: pic,
        steps: [{ text: 'Count the parts.', change: v.n + ' parts', say: 'This shape has ' + v.n + ' parts.' },
          { text: 'Compare the sizes of the parts.', change: v.eq ? 'all the same size' : 'not the same size', say: v.eq ? 'Every part is the same size.' : 'Some parts are bigger than others.' },
          { text: 'Circle the answer.', change: 'circle ' + m, say: 'The parts are ' + (v.eq ? 'equal' : 'not equal') + '.' }],
        ans: [], choices: { style: 'circle', items: [yes, no], right: v.eq ? 0 : 1, why: v.eq ? ['', 'all the parts are the same size.'] : ['the parts are not the same size.', ''] },
        meta: { format: 'choice', ask: 'equal' }
      };
    }
  });

  // ================================================================ 2. what fraction is shaded?
  reg('fractions_shaded', {
    label: 'What fraction is shaded?', grades: ['G1', 'G2', 'G3', 'G4'], defaults: { G1: 5, G2: 6, G3: 7, G4: 9 },
    tiers: function () {
      return [{ unit: 1, ds: [2], shape: 'bar', simple: 1 }, { unit: 1, ds: [2], shape: 'pie', simple: 1 }, { unit: 1, ds: [3, 4], shape: 'bar', simple: 1 },
        { unit: 1, ds: [3, 4], shape: 'pie' }, { unit: 1, ds: [5, 6], shape: 'bar' }, { unit: 0, ds: [3, 4], shape: 'bar', simple: 1 },
        { unit: 0, ds: [3, 4], shape: 'pie' }, { unit: 0, ds: [5, 6], shape: 'bar', simple: 1 }, { unit: 0, ds: [5, 6], shape: 'pie' },
        { unit: 0, ds: [7, 8], shape: 'bar' }, { unit: 0, ds: [9, 10], shape: 'bar' }, { unit: 0, ds: [11, 12], shape: 'bar' }];
    },
    pick: function (r, t) { var d = pick(r, t.ds); return { d: d, k: t.unit ? 1 : ri(r, 2, d - 1), shape: t.shape, ctx: ri(r, 1, 1e9) }; },
    build: function (v, P) {
      var pic = v.shape === 'pie' ? pies(v.d, v.k, 1, 92) : bars(v.d, v.k, 1, 480, 140), r = mulberry(v.ctx || 1);
      return out({
        prompt: 'What fraction is shaded?', picture: pic,
        story: story(P, r, '{name} shades part of the ' + (v.shape === 'pie' ? 'circle.' : 'bar.')),
        steps: [{ text: 'Count all the equal parts.', change: v.d + ' parts', say: 'The whole has ' + v.d + ' equal parts. That is the denominator.' },
          { text: 'Count the shaded parts.', change: v.k + ' shaded', say: v.k + (v.k === 1 ? ' part is' : ' parts are') + ' shaded. That is the numerator.' },
          { text: 'Write shaded parts over all the parts.', change: F(v.k, v.d), say: v.k + ' out of ' + v.d + (v.k === 1 ? ' part is' : ' parts are') + ' shaded.' }],
        mistake: v.d - v.k > 1 ? F(v.k, v.d - v.k) + ' = shaded over not shaded.' : F(v.d, v.k) + ' = wrote it upside down.'
      }, ansFrac(v.k, v.d), { d: v.d, k: v.k, shape: v.shape });
    }
  });

  // ================================================================ 3. fraction of an amount
  function amountPic(d, k, total, partLabel, wholeLabel) {
    // bar model: the whole above (a bracket with its label), d equal parts, k shaded; a bracket under the shaded parts
    var W = 520, x = 10, y = 54, h = 110, cw = W / d;
    var s = '<g data-part="whole"><line x1="' + x + '" y1="28" x2="' + (x + W) + '" y2="28" stroke="' + INK + '" stroke-width="2"/>' +
      '<line x1="' + x + '" y1="20" x2="' + x + '" y2="36" stroke="' + INK + '" stroke-width="2"/><line x1="' + (x + W) + '" y1="20" x2="' + (x + W) + '" y2="36" stroke="' + INK + '" stroke-width="2"/>' +
      '<rect x="' + (x + W / 2 - 36) + '" y="8" width="72" height="34" fill="#fff"/>' + txt(x + W / 2, 36, wholeLabel, 28) + '</g>';
    s += barG('bar0', x, y, W, h, d, fillsK(d, k));
    var xe = x + k * cw;
    s += '<g data-part="part"><line x1="' + x + '" y1="' + (y + h + 18) + '" x2="' + f2(xe) + '" y2="' + (y + h + 18) + '" stroke="' + INK + '" stroke-width="2"/>' +
      '<line x1="' + x + '" y1="' + (y + h + 10) + '" x2="' + x + '" y2="' + (y + h + 26) + '" stroke="' + INK + '" stroke-width="2"/><line x1="' + f2(xe) + '" y1="' + (y + h + 10) + '" x2="' + f2(xe) + '" y2="' + (y + h + 26) + '" stroke="' + INK + '" stroke-width="2"/>' +
      txt((x + xe) / 2, y + h + 54, partLabel, 28) + '</g>';
    return svgWrap(W + 20, y + h + 66, s, 'bar model');
  }
  function ofWords(k, d, G1) {
    if (G1 && k === 1 && d === 2) return 'half of';
    if (G1 && k === 1 && d === 4) return 'a quarter of';
    return F(k, d) + ' of';
  }
  reg('fractions_of_amount', {
    label: 'Find a fraction of an amount', grades: ['G1', 'G2', 'G3', 'G4', 'G5'], defaults: { G1: 1, G2: 2, G3: 3, G4: 6, G5: 7 },
    tiers: function () {
      return [{ unit: 1, ds: [2], lo: 2, hi: 10, pic: 1, simple: 1 }, { unit: 1, ds: [2, 4], lo: 12, hi: 20, pic: 1, simple: 1 },
        { unit: 1, ds: [2, 3, 4, 5], lo: 12, hi: 20, pic: 0 }, { unit: 1, ds: [3, 4, 5, 6, 8, 10], lo: 21, hi: 100, pic: 1, simple: 1 },
        { unit: 1, ds: [3, 4, 5, 6, 7, 8, 9, 10], lo: 21, hi: 100, pic: 0 }, { unit: 0, ds: [3, 4, 5], lo: 6, hi: 20, pic: 1, simple: 1 },
        { unit: 0, ds: [3, 4, 5, 6, 8, 10], lo: 21, hi: 100, pic: 1, simple: 1 }, { unit: 0, ds: [3, 4, 5, 6, 7, 8, 9, 10], lo: 21, hi: 100, pic: 0 },
        { unit: 0, ds: [3, 4, 5, 6, 7, 8, 9, 10], lo: 101, hi: 999, pic: 0 }];
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var d = pick(r, t.ds), q = ri(r, Math.ceil(t.lo / d), Math.floor(t.hi / d)), tot = q * d;
        if (tot < t.lo || tot > t.hi || q < 1) continue;
        var k = t.unit ? 1 : properK(r, d);
        return { d: d, k: k, tot: tot, pic: t.pic, obj: pick(r, THINGS), ctx: ri(r, 1, 1e9) };
      }
      throw new Error('of_amount');
    },
    build: function (v, P) {
      var q = v.tot / v.d, a = q * v.k, G1 = P.grade === 'G1', r = mulberry(v.ctx || 1), w = ofWords(v.k, v.d, G1);
      var steps = [{ text: 'Split ' + v.tot + ' into ' + v.d + ' equal parts.', change: v.tot + ' ÷ ' + v.d + ' = ' + q, say: 'The denominator is ' + v.d + '. Share ' + v.tot + ' into ' + v.d + ' equal parts.' }];
      if (v.k > 1) steps.push({ text: 'Take ' + v.k + ' parts.', change: q + ' × ' + v.k + ' = ' + a, say: 'The numerator is ' + v.k + '. We take ' + v.k + ' parts.' });
      else steps.push({ text: 'One part is the answer.', change: '1 part = ' + q, say: 'One of the ' + v.d + ' parts is ' + q + '.' });
      steps.push({ text: 'Write the answer.', change: w + ' ' + v.tot + ' = ' + a, say: w + ' ' + v.tot + ' is ' + a + '.' });
      return out({
        prompt: 'Find ' + w + ' ' + v.tot + '.', frame: w + ' ' + v.tot + ' = []',
        story: story(P, r, '{name} has ' + v.tot + ' ' + v.obj + '.'),
        picture: v.pic ? amountPic(v.d, v.k, v.tot, '?', String(v.tot)) : '',
        steps: steps, mistake: (v.k > 1 ? q + ' = found only one part.' : K.fmt(v.tot * v.d) + ' = multiplied, not divided.')
      }, ansNum(a), { d: v.d, k: v.k, tot: v.tot });
    }
  });

  // ================================================================ 4. find the whole
  reg('fractions_whole', {
    label: 'Find the whole from a part', grades: ['G1', 'G4', 'G5'], defaults: { G1: 1, G4: 2, G5: 4 },
    tiers: function () {
      return [{ unit: 1, ds: [2], lo: 2, hi: 10, pic: 1, simple: 1 }, { unit: 1, ds: [2, 3, 4], lo: 12, hi: 20, pic: 1, simple: 1 },
        { unit: 1, ds: [3, 4, 5, 6], lo: 21, hi: 100, pic: 1, simple: 1 }, { unit: 1, ds: [3, 4, 5, 6, 8, 10], lo: 21, hi: 100, pic: 0 },
        { unit: 0, ds: [3, 4, 5, 6, 8], lo: 21, hi: 100, pic: 1, simple: 1 }, { unit: 0, ds: [3, 4, 5, 6, 8, 10], lo: 21, hi: 100, pic: 0 },
        { unit: 0, ds: [3, 4, 5, 6, 8, 10], lo: 101, hi: 999, pic: 0 }];
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var d = pick(r, t.ds), q = ri(r, Math.ceil(t.lo / d), Math.floor(t.hi / d)), whole = q * d;
        if (whole < t.lo || whole > t.hi || q < 1) continue;
        return { d: d, k: t.unit ? 1 : properK(r, d), q: q, pic: t.pic };
      }
      throw new Error('whole');
    },
    build: function (v, P) {
      var part = v.q * v.k, whole = v.q * v.d, G1 = P.grade === 'G1';
      var steps = [];
      if (v.k > 1) steps.push({ text: 'Find one part.', change: part + ' ÷ ' + v.k + ' = ' + v.q, say: v.k + ' parts are ' + part + '. So 1 part is ' + v.q + '.' });
      else steps.push({ text: 'One part is ' + part + '.', change: '1 part = ' + part, say: v.pic ? 'The shaded part is ' + part + '.' : F(1, v.d) + ' is one part.' });
      steps.push({ text: 'The whole has ' + v.d + ' equal parts.', change: v.d + ' parts', say: 'The denominator tells us: ' + v.d + ' equal parts.' });
      steps.push({ text: 'Multiply one part by ' + v.d + '.', change: v.q + ' × ' + v.d + ' = ' + whole, say: 'The whole is ' + whole + '.' });
      return out({
        prompt: G1 ? 'Find the whole.' : F(v.k, v.d) + ' of a number is ' + part + '. Find the number.',
        frame: F(v.k, v.d) + ' of [] = ' + part,
        picture: v.pic ? amountPic(v.d, v.k, whole, String(part), '?') : '',
        steps: steps, mistake: (v.k > 1 ? K.fmt(part * v.d) + ' = multiplied all the parts by ' + v.d + '.' : part % v.d === 0 && part > v.d ? part / v.d + ' = divided, not multiplied.' : part + v.d !== whole ? (part + v.d) + ' = added, not multiplied.' : part + ' = wrote the part, not the whole.')
      }, ansNum(whole), { d: v.d, k: v.k });
    }
  });

  // ================================================================ 5. fraction on a number line
  function fracLine(d, wholes, at) {
    var n = d * wholes, L = 40, Wd = Math.min(520, Math.max(360, n * 46)), u = (Wd - 2 * L) / n, y = 84, s = '';
    s += '<g data-part="line"><line x1="' + (L - 14) + '" y1="' + y + '" x2="' + f2(L + n * u + 14) + '" y2="' + y + '" stroke="' + INK + '" stroke-width="3"/>';
    for (var i = 0; i <= n; i++) {
      var x = L + i * u, big = i % d === 0;
      s += '<line data-tick="1" x1="' + f2(x) + '" y1="' + (y - (big ? 14 : 10)) + '" x2="' + f2(x) + '" y2="' + (y + (big ? 14 : 10)) + '" stroke="' + INK + '" stroke-width="' + (big ? 3 : 2.2) + '"/>';
      if (big) s += txt(x, y + 46, String(i / d), 30, ' data-whole="1"');
    }
    s += '</g>' + arrowDown(L + at * u, 6, y - 14);
    return svgWrap(Wd, 140, s, 'number line');
  }
  reg('fractions_numline', {
    label: 'Fractions on a number line', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 4, G5: 5 },
    tiers: function () {
      return [{ ds: [2, 3, 4], w: 1, simple: 1 }, { ds: [5, 6], w: 1, simple: 1 }, { ds: [7, 8], w: 1 }, { ds: [9, 10, 12], w: 1 },
        { ds: [2, 3, 4], w: 2, simple: 1 }, { ds: [5, 6], w: 2 }, { ds: [8, 10], w: 2 }];
    },
    pick: function (r, t) {
      var d = pick(r, t.ds), at;
      for (var tries = 0; tries < 100; tries++) { at = t.w === 1 ? ri(r, 1, d - 1) : ri(r, d + 1, 2 * d - 1); if (at % d && (t.w === 1 || gcd(at % d, d) === 1)) break; }
      return { d: d, w: t.w, at: at };
    },
    build: function (v) {
      var mx = { w: Math.floor(v.at / v.d), n: v.at % v.d, d: v.d }, big = mx.w > 0;
      var a = big ? ansMixed(mx.w, mx.n, v.d) : ansFrac(v.at, v.d);
      return out({
        prompt: big ? 'Write the number at the arrow as a mixed number.' : 'What fraction is the arrow pointing to?',
        picture: fracLine(v.d, v.w, v.at),
        steps: [{ text: 'Count the equal parts from 0 to 1.', change: v.d + ' parts', say: 'Each whole is split into ' + v.d + ' equal parts: ' + denWord(v.d) + '.' },
          { text: big ? 'The arrow is past ' + mx.w + '.' : 'Count the jumps to the arrow.', change: big ? mx.w + ' whole' : v.at + ' jumps', say: big ? 'Start at ' + mx.w + '.' : 'Count the jumps from 0 with me.' },
          big ? { text: 'Count the jumps after ' + mx.w + '.', change: mx.n + ' jumps', say: 'Count on from ' + mx.w + '.' } : null,
          { text: 'Write the fraction.', change: a.text, say: 'The arrow points to ' + a.text + '.' }].filter(Boolean),
        mistake: big ? F(v.at, v.d) + ' = not written as a mixed number.' : F(v.at, v.d + 1) + ' = counted the marks, not the jumps.'
      }, a, { d: v.d, at: v.at });
    }
  });

  // ================================================================ 6. equivalent fractions
  function twoBars(b, a, B, shadeBottom) {
    var W = 480, h = 100;
    var s = barG('bar0', 4, 4, W, h, b, fillsK(b, a)) + barG('bar1', 4, h + 20, W, h, B, shadeBottom ? fillsK(B, shadeBottom) : []);
    return svgWrap(W + 8, 2 * h + 28, s, 'fraction bars');
  }
  reg('fractions_equiv', {
    label: 'Equivalent fractions: the missing number', grades: ['G3', 'G4', 'G5'], defaults: { G3: 2, G4: 3, G5: 5 },
    tiers: function () {
      return [{ unit: 1, fs: [2], pic: 1, simple: 1 }, { unit: 1, fs: [3, 4, 5], pic: 1, simple: 1 }, { unit: 0, fs: [2], pic: 1, simple: 1 },
        { unit: 0, fs: [3, 4], pic: 1 }, { unit: 0, fs: [2], pic: 0, simple: 1 }, { unit: 0, fs: [3, 4, 5, 6], pic: 0 },
        { unit: 0, fs: [3, 4, 5, 6], pic: 0, den: 1 }, { unit: 0, fs: [3, 4, 5, 6], pic: 0, down: 1 }];
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var b = ri(r, t.unit ? 2 : 3, t.pic ? 6 : 10), f = pick(r, t.fs), a = t.unit ? 1 : ri(r, 2, b - 1);
        if (gcd(a, b) !== 1 || b * f > (t.pic ? 24 : 100)) continue;
        return { a: a, b: b, f: f, pic: t.pic, miss: t.down ? 'down' : t.den ? 'den' : 'num' };
      }
      throw new Error('equiv');
    },
    build: function (v) {
      var A = v.a * v.f, B = v.b * v.f, frame, ans, steps;
      if (v.miss === 'num') { frame = F(v.a, v.b) + ' = []/' + B; ans = A; }
      else if (v.miss === 'den') { frame = F(v.a, v.b) + ' = ' + A + '/[]'; ans = B; }
      else { frame = F(A, B) + ' = []/' + v.b; ans = v.a; }
      if (v.miss === 'down') {
        steps = [{ text: 'Compare the denominators.', change: B + ' ÷ ' + v.f + ' = ' + v.b, say: 'What do we divide ' + B + ' by to get ' + v.b + '? By ' + v.f + '.' },
          { text: 'Divide the numerator the same way.', change: A + ' ÷ ' + v.f + ' = ' + v.a, say: 'Do the same to the top and the bottom.' },
          { text: 'Write the missing number.', change: F(A, B) + ' = ' + F(v.a, v.b), say: F(A, B) + ' is equal to ' + F(v.a, v.b) + '.' }];
      } else {
        var known = v.miss === 'num' ? [v.b, B, 'denominators'] : [v.a, A, 'numerators'];
        steps = [{ text: 'Compare the ' + known[2] + '.', change: known[0] + ' × ' + v.f + ' = ' + known[1], say: known[0] + ' times what is ' + known[1] + '? ' + v.f + '.' },
          { text: 'Multiply the other number by ' + v.f + ' too.', change: (v.miss === 'num' ? v.a : v.b) + ' × ' + v.f + ' = ' + ans, say: 'Do the same to the top and the bottom.' },
          { text: 'Write the missing number.', change: F(v.a, v.b) + ' = ' + F(A, B), say: F(v.a, v.b) + ' is equal to ' + F(A, B) + '.' }];
      }
      return out({
        prompt: 'Complete the equivalent fraction.' + (v.pic ? ' Use the bars.' : ''), frame: frame,
        picture: v.pic ? twoBars(v.b, v.a, B, 0) : '', steps: steps,
        mistake: v.miss === 'down' ? (v.a + v.f) + ' = subtracted, not divided.' : (v.miss === 'num' ? (v.a + B - v.b) : (v.b + A - v.a)) + ' = added, not multiplied.'
      }, ansNum(ans), { a: v.a, b: v.b, f: v.f, miss: v.miss });
    }
  });

  // ================================================================ 7. simplify
  reg('fractions_simplify', {
    label: 'Simplify a fraction', grades: ['G4', 'G5'], defaults: { G4: 1, G5: 1 },
    tiers: function () { return [{ gs: [2], lo: 2, hi: 6, simple: 1 }, { gs: [3, 4, 5], lo: 2, hi: 6, simple: 1 }, { gs: [3, 4, 5], lo: 7, hi: 12 }, { gs: [6, 7, 8, 9, 10, 12], lo: 2, hi: 12 }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var b = ri(r, t.lo, t.hi), a = ri(r, 1, b - 1), g = pick(r, t.gs);
        if (gcd(a, b) !== 1) continue;
        return { a: a, b: b, g: g };
      }
      throw new Error('simplify');
    },
    build: function (v) {
      var A = v.a * v.g, B = v.b * v.g;
      return out({
        prompt: 'Simplify ' + F(A, B) + '.', frame: F(A, B) + ' = []',
        steps: [{ text: 'Find the greatest common factor.', change: 'of ' + A + ' and ' + B + ': ' + v.g, say: 'What is the biggest number that divides both ' + A + ' and ' + B + '?' },
          { text: 'Divide the top and the bottom by ' + v.g + '.', change: A + ' ÷ ' + v.g + ' and ' + B + ' ÷ ' + v.g, say: 'Do the same to the numerator and the denominator.' },
          { text: 'Write the simplest form.', change: F(A, B) + ' = ' + F(v.a, v.b), say: F(A, B) + ' in simplest form is ' + F(v.a, v.b) + '.' }],
        mistake: (v.g % 2 === 0 && v.g > 2 ? F(A / 2, B / 2) + ' = not fully simplified.' : F(A - 1, B - 1) + ' = subtracted 1 from each.')
      }, ansFrac(v.a, v.b), { g: v.g });
    }
  });

  // ================================================================ 8. compare fractions
  function cmpSym(a, b, c, d) { var x = a * d, y = c * b; return x > y ? '>' : x < y ? '<' : '='; }
  reg('fractions_compare', {
    label: 'Compare fractions with < > =', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 4, G5: 5 },
    tiers: function () {
      return [{ kind: 'den', pic: 1, simple: 1 }, { kind: 'den', pic: 0, simple: 1 }, { kind: 'num', pic: 1, simple: 1 }, { kind: 'num', pic: 0 },
        { kind: 'rel', pic: 0 }, { kind: 'any', pic: 0 }, { kind: 'big', pic: 0 }];
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 600; tries++) {
        var a, b, c, d;
        if (t.kind === 'den') { b = d = ri(r, 3, 12); a = ri(r, 1, b - 1); c = ri(r, 1, b - 1); if (a === c) continue; }
        else if (t.kind === 'num') { a = c = ri(r, 1, 5); b = ri(r, a + 1, 12); d = ri(r, a + 1, 12); if (b === d) continue; }
        else if (t.kind === 'rel' || t.kind === 'big') {
          var s = ri(r, 2, 6), m = ri(r, 2, 4), L = s * m; if (L > 20) continue;
          if (t.kind === 'rel') { a = ri(r, 1, s - 1); c = ri(r, 1, L - 1); }
          else { a = ri(r, s + 1, 3 * s - 1); c = ri(r, L + 1, 3 * L - 1); if (a % s === 0 || c % L === 0) continue; }
          b = s; d = L;
          if (cmpSym(a, b, c, d) === '=' && r() < 0.7) continue;
          if (gcd(a, b) !== 1 || gcd(c, d) !== 1 && cmpSym(a, b, c, d) !== '=') continue;
          if (a === c) continue;
          if (r() < 0.5) { var x = a; a = c; c = x; x = b; b = d; d = x; }
        } else {
          b = ri(r, 3, 9); d = ri(r, 3, 9); if (b === d || b % d === 0 || d % b === 0) continue;
          a = ri(r, 1, b - 1); c = ri(r, 1, d - 1); if (a === c || gcd(a, b) !== 1 || gcd(c, d) !== 1 || cmpSym(a, b, c, d) === '=') continue;
        }
        return { a: a, b: b, c: c, d: d, pic: t.pic, kind: t.kind };
      }
      throw new Error('compare');
    },
    build: function (v) {
      var sym = cmpSym(v.a, v.b, v.c, v.d), x = F(v.a, v.b), y = F(v.c, v.d), steps = [], word = sym === '>' ? 'greater than' : sym === '<' ? 'less than' : 'equal to';
      if (v.b === v.d) steps.push({ text: 'The denominators are the same.', change: 'compare ' + v.a + ' and ' + v.c, say: 'Same size parts. More parts is greater.' });
      else if (v.a === v.c) steps.push({ text: 'The numerators are the same.', change: 'compare ' + v.b + ' and ' + v.d, say: 'Same number of parts. Bigger denominator means smaller parts.' });
      else {
        var L = lcm(v.b, v.d);
        steps.push({ text: 'Make the denominators the same.', change: 'both in ' + denWord(L) + ' (' + L + ')', say: 'Change the fractions so they have the same denominator, ' + L + '.' });
        steps.push({ text: 'Write both fractions in ' + denWord(L) + '.', change: F(v.a * L / v.b, L) + ' and ' + F(v.c * L / v.d, L), say: 'Now compare the numerators.' });
      }
      steps.push({ text: 'Write the sign.', change: x + ' ' + sym + ' ' + y, say: x + ' is ' + word + ' ' + y + '.' });
      return out({
        prompt: 'Write <, > or =.', frame: x + ' [] ' + y,
        picture: v.pic ? svgWrap(488, 222, barG('bar0', 4, 4, 480, 100, v.b, fillsK(v.b, v.a)) + barG('bar1', 4, 118, 480, 100, v.d, fillsK(v.d, v.c)), 'fraction bars') : '',
        steps: steps, mistake: (sym === '=' ? '< = thought the bigger numbers are bigger.' : (sym === '>' ? '<' : '>') + ' = the sign turned around.')
      }, { ans: [sym], format: 'number', text: sym }, { kind: v.kind });
    }
  });

  // ================================================================ 9. order fractions
  reg('fractions_order', {
    label: 'Order fractions', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 3, G5: 4 },
    tiers: function () {
      return [{ kind: 'den', n: 3, simple: 1 }, { kind: 'den', n: 4, simple: 1 }, { kind: 'num', n: 3 }, { kind: 'num', n: 4 }, { kind: 'rel', n: 3 }, { kind: 'rel', n: 4 }];
    },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 800; tries++) {
        var fr = [], i;
        if (t.kind === 'den') { var d = ri(r, t.n + 2, 12); for (i = 0; i < t.n; i++) fr.push([ri(r, 1, d - 1), d]); }
        else if (t.kind === 'num') { var a = ri(r, 1, 5); for (i = 0; i < t.n; i++) fr.push([a, ri(r, a + 1, 12)]); }
        else { var L = pick(r, [6, 8, 10, 12]), ds = []; for (i = 1; i <= L; i++) if (L % i === 0 && i > 1) ds.push(i); for (i = 0; i < t.n; i++) { var dd = pick(r, ds); fr.push([ri(r, 1, dd - 1), dd]); } }
        var vals = fr.map(function (f) { return f[0] / f[1]; });
        if (new Set(vals.map(function (x) { return x.toFixed(9); })).size !== t.n) continue;
        if (t.kind === 'rel' && new Set(fr.map(function (f) { return f[1]; })).size < 2) continue;
        if (t.kind === 'rel' && fr.some(function (f) { return gcd(f[0], f[1]) !== 1; })) continue;
        if (t.kind === 'rel' && new Set(fr.map(function (f) { return f[0]; })).size < 2) continue;
        var up = (P.dir || 'up') === 'up';
        var sorted = fr.slice().sort(function (x, y) { return up ? x[0] * y[1] - y[0] * x[1] : y[0] * x[1] - x[0] * y[1]; });
        var shown = shuffle(r, fr), key = function (l) { return l.map(function (f) { return F(f[0], f[1]); }).join(','); };
        if (key(shown) === key(sorted) || key(shown) === key(sorted.slice().reverse())) continue;
        return { shown: shown, sorted: sorted, up: up };
      }
      throw new Error('order');
    },
    build: function (v, P) {
      var list = v.sorted.map(function (f) { return F(f[0], f[1]); }), ans = [], groups = [];
      v.sorted.forEach(function (f, i) { ans.push(String(f[0]), String(f[1])); groups.push([2 * i, 2 * i + 1]); });
      var sameD = v.sorted.every(function (f) { return f[1] === v.sorted[0][1]; }), sameN = v.sorted.every(function (f) { return f[0] === v.sorted[0][0]; });
      var first = { text: sameD ? 'Same denominators: compare the numerators.' : sameN ? 'Same numerators: compare the denominators.' : 'Make the denominators the same.',
        change: sameD ? 'look at the tops' : sameN ? 'bigger bottom, smaller parts' : 'all in ' + denWord(v.sorted.reduce(function (L, f) { return lcm(L, f[1]); }, 1)),
        say: sameD ? 'The parts are the same size. Compare how many.' : sameN ? 'Fewer parts in the whole means bigger parts.' : 'Change them to the same denominator first.' };
      return {
        // params.word 'order': the lesson's own words, "in ascending order" / "in descending order"
        prompt: P && P.word === 'order' ? 'Write the fractions in ' + (v.up ? 'ascending' : 'descending') + ' order.' : 'Write the fractions from ' + (v.up ? 'smallest to greatest.' : 'greatest to smallest.'), frame: v.shown.map(function (f) { return F(f[0], f[1]); }).join(',  '),
        ans: ans, join: ', ', leak: 'joined',
        steps: [first, { text: v.up ? 'Find the smallest.' : 'Find the greatest.', change: list[0], say: (v.up ? 'The smallest is ' : 'The greatest is ') + list[0] + '.' },
          { text: 'Write them in order.', change: list.join(', '), say: 'In order: ' + list.join(', ') + '.' }],
        mistake: 'The order turned around (' + list.slice().reverse().join(', ') + ').',
        meta: { format: 'fractions', groups: groups, answerText: list.join(', '), n: list.length }
      };
    }
  });

  // ================================================================ 10, 11. improper fractions and mixed numbers
  function impTiers() {
    return [{ pic: 1, ws: [1], ds: [2, 3, 4], simple: 1 }, { pic: 1, ws: [2, 3], ds: [2, 3, 4], simple: 1 }, { pic: 1, ws: [2, 3], ds: [5, 6, 8] },
      { pic: 0, ws: [1], ds: [2, 3, 4], simple: 1 }, { pic: 0, ws: [2, 3], ds: [5, 6, 7, 8] }, { pic: 0, ws: [4, 5, 6, 7, 8, 9], ds: [3, 4, 5, 6, 7, 8] }];
  }
  function impPick(r, t) { var d = pick(r, t.ds), n = 1; for (var i = 0; i < 50; i++) { n = ri(r, 1, d - 1); if (gcd(n, d) === 1) break; } return { w: pick(r, t.ws), n: n, d: d, pic: t.pic }; }
  reg('fractions_improper_to_mixed', {
    label: 'Improper fraction to mixed number', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 4, G5: 4 },
    tiers: impTiers, pick: impPick,
    build: function (v) {
      var N = v.w * v.d + v.n, a = ansMixed(v.w, v.n, v.d);
      return out({
        prompt: 'Write ' + F(N, v.d) + ' as a mixed number.', frame: F(N, v.d) + ' = []', picture: v.pic ? pies(v.d, N, v.w + 1, v.d > 4 ? 62 : 70) : '',
        steps: [{ text: v.d + ' ' + denWord(v.d) + ' make 1 whole.', change: F(v.d, v.d) + ' = 1', say: 'How many ' + denWord(v.d) + ' make one whole? ' + v.d + '.' },
          { text: 'Find how many wholes.', change: N + ' ÷ ' + v.d + ' = ' + v.w + ' r ' + v.n, say: v.w + ' wholes, and ' + v.n + ' ' + denWord(v.d) + ' left over.' },
          { text: 'Write the mixed number.', change: F(N, v.d) + ' = ' + a.text, say: F(N, v.d) + ' is ' + a.text + '.' }],
        mistake: M(v.w, v.n, N) + ' = changed the denominator.'
      }, a, { w: v.w, d: v.d });
    }
  });
  reg('fractions_mixed_to_improper', {
    label: 'Mixed number to improper fraction', grades: ['G4', 'G5'], defaults: { G4: 4, G5: 4 },
    tiers: impTiers, pick: impPick,
    build: function (v) {
      var N = v.w * v.d + v.n, mx = M(v.w, v.n, v.d);
      return out({
        prompt: 'Write ' + mx + ' as an improper fraction.', frame: mx + ' = []', picture: v.pic ? pies(v.d, N, v.w + 1, v.d > 4 ? 62 : 70) : '',
        steps: [{ text: 'Change the wholes to ' + denWord(v.d) + '.', change: v.w + ' × ' + v.d + ' = ' + v.w * v.d, say: 'Each whole is ' + v.d + ' ' + denWord(v.d) + '.' },
          { text: 'Add the ' + denWord(v.d) + ' left over.', change: v.w * v.d + ' + ' + v.n + ' = ' + N, say: 'Add the ' + v.n + ' more.' },
          { text: 'Write the improper fraction.', change: mx + ' = ' + F(N, v.d), say: mx + ' is ' + F(N, v.d) + '.' }],
        mistake: F(v.w + v.n, v.d) + ' = added the whole number to the numerator.'
      }, ansFrac(N, v.d), { w: v.w, d: v.d });
    }
  });

  // ================================================================ 12. add and subtract fractions
  // terms: [w, n, d]; the result in lowest terms must have the common denominator (no extra simplifying)
  function addSubTiers(P) {
    var big = (P.op || '+') === '+';
    return [{ mix: 0, rel: 'same', big: 0, pic: 1, simple: 1 }, { mix: 0, rel: 'same', big: 0, pic: 0, simple: 1 }, { mix: 0, rel: 'same', big: 1, pic: 0 },
      { mix: 0, rel: 'related', big: 0, pic: 0, simple: 1 }, { mix: 0, rel: 'related', big: 1, pic: 0 }, { mix: 0, rel: 'tenhund', big: 0, pic: 0 }, { mix: 0, rel: 'any', big: 0, pic: 0 },
      { mix: 1, rel: 'same', big: 0, pic: 0, simple: 1 }, { mix: 1, rel: 'same', big: 1, pic: 0 }, { mix: 1, rel: 'related', big: 2, pic: 0 }, { mix: 1, rel: 'any', big: 2, pic: 0 }].map(function (t) { t.isAdd = big; return t; });
  }
  function dens(r, rel) {
    if (rel === 'same') { var d = ri(r, 3, 12); return [d, d]; }
    if (rel === 'tenhund') return r() < 0.5 ? [10, 100] : [100, 10]; // tenths and hundredths (3/10 + 7/100), 11 Dec
    if (rel === 'related') { var s = ri(r, 2, 6), m = ri(r, 2, 4); if (s * m > 20) m = 2; return r() < 0.5 ? [s, s * m] : [s * m, s]; }
    for (var t = 0; t < 100; t++) { var a = ri(r, 2, 8), b = ri(r, 2, 8); if (a !== b && a % b && b % a && lcm(a, b) <= 30) return [a, b]; }
    return [3, 4];
  }
  reg('fractions_addsub', {
    label: 'Add and subtract fractions', grades: ['G4', 'G5'], defaults: { G4: 2, G5: 6 },
    tiers: addSubTiers,
    pick: function (r, t, P) {
      var add = (P.op || '+') === '+';
      for (var tries = 0; tries < 2000; tries++) {
        var ds = dens(r, t.rel), d1 = ds[0], d2 = ds[1], L = lcm(d1, d2);
        var n1 = ri(r, 1, d1 - 1), n2 = ri(r, 1, d2 - 1), w1 = 0, w2 = 0;
        if ((t.rel !== 'same' || t.mix) && (gcd(n1, d1) !== 1 || gcd(n2, d2) !== 1)) continue;
        if (!t.mix && !add && t.big) { n1 = ri(r, d1 + 1, 2 * d1 - 1); if (n1 % d1 === 0 || gcd(n1, d1) !== 1 && t.rel !== 'same') continue; }
        if (t.mix) { w1 = ri(r, add ? 1 : 2, 5); w2 = ri(r, 1, add ? 4 : w1 - 1); }
        var A = (w1 * d1 + n1) * (L / d1), B = (w2 * d2 + n2) * (L / d2), R = add ? A + B : A - B;
        if (R <= 0 || R % L === 0 || gcd(R % L, L) !== 1) continue;
        if (R === B || R === A) continue;
        var f1 = n1 * L / d1, f2_ = n2 * L / d2;
        if (!t.mix) {
          if (add && (t.big ? R <= L : R >= L)) continue;
          if (!add && R >= L) continue;
        } else {
          var ex = add ? f1 + f2_ >= L : f1 < f2_;
          if (t.big !== 2 && ex !== !!t.big) continue;
          if (Math.floor(R / L) < 1) continue;
        }
        return { w1: w1, n1: n1, d1: d1, w2: w2, n2: n2, d2: d2, op: add ? '+' : '−', pic: t.pic, mix: t.mix };
      }
      throw new Error('addsub');
    },
    build: function (v) {
      var add = v.op === '+', L = lcm(v.d1, v.d2), A = (v.w1 * v.d1 + v.n1) * (L / v.d1), B = (v.w2 * v.d2 + v.n2) * (L / v.d2), R = add ? A + B : A - B;
      var x = M(v.w1, v.n1, v.d1), y = M(v.w2, v.n2, v.d2), res = toMixed(R, L), mixedOut = v.mix || R > L;
      var a = mixedOut ? ansMixed(res.w, res.n, res.d) : ansFrac(res.n, res.d), steps = [];
      if (v.d1 !== v.d2) steps.push({ text: 'Make the denominators the same.', change: 'both in ' + denWord(L) + ' (' + L + ')', say: 'Find a common denominator: ' + L + '.' });
      // a whole is broken (4 1/5 = 3 6/5) before the subtraction, and 7/5 is changed to 1 2/5 after the addition
      var g1 = v.n1 * L / v.d1, g2 = v.n2 * L / v.d2, brk = v.mix && !add && g1 < g2, carry = v.mix && add && g1 + g2 >= L, W1 = v.w1 - (brk ? 1 : 0), G1 = g1 + (brk ? L : 0), GR = add ? G1 + g2 : G1 - g2, WR = add ? W1 + v.w2 : W1 - v.w2;
      if (brk) steps.push({ text: 'Not enough ' + denWord(L) + '. Break 1 whole.', change: v.w1 + ' ' + F(g1, L) + ' = ' + W1 + ' ' + F(G1, L), say: 'Exchange one whole for ' + L + ' ' + denWord(L) + '.' });
      if (v.mix) {
        steps.push({ text: (add ? 'Add' : 'Subtract') + ' the wholes.', change: W1 + ' ' + v.op + ' ' + v.w2 + ' = ' + WR, say: (add ? 'Add' : 'Subtract') + ' the whole numbers.' });
        steps.push({ text: (add ? 'Add' : 'Subtract') + ' the fractions.', change: F(G1, L) + ' ' + v.op + ' ' + F(g2, L) + ' = ' + F(GR, L), say: 'Then the fractions. Same denominator, so we ' + (add ? 'add' : 'subtract') + ' the numerators.' });
      } else steps.push({ text: (add ? 'Add' : 'Subtract') + ' the numerators.', change: F(A, L) + ' ' + v.op + ' ' + F(B, L) + ' = ' + F(R, L), say: 'The denominator stays ' + L + '. ' + (add ? 'Add' : 'Subtract') + ' the numerators.' });
      if (carry) steps.push({ text: F(GR, L) + ' is more than 1 whole.', change: F(GR, L) + ' = 1 ' + F(GR - L, L), say: 'Add the 1 to the ' + WR + ' wholes.' });
      if (R > L && !v.mix) steps.push({ text: 'Change to a mixed number.', change: F(R, L) + ' = ' + a.text, say: L + ' ' + denWord(L) + ' make 1 whole.' });
      steps.push({ text: 'Write the answer.', change: x + ' ' + v.op + ' ' + y + ' = ' + a.text, say: 'The answer is ' + a.text + '.' });
      var pic = '';
      if (v.pic) {
        var fills = fillsK(v.d1, add ? v.n1 + v.n2 : v.n1); if (add) for (var i = v.n1; i < v.n1 + v.n2; i++) fills[i] = ORNG;
        var cr = []; if (!add) for (var j = v.n1 - v.n2; j < v.n1; j++) cr.push(j);
        pic = svgWrap(488, 148, barG('bar0', 4, 4, 480, 140, v.d1, fills, cr), 'fraction bar');
      }
      return out({
        prompt: 'Find ' + x + ' ' + v.op + ' ' + y + '.' + (mixedOut ? ' Write the answer as a mixed number.' : ''), frame: x + ' ' + v.op + ' ' + y + ' = []',
        picture: pic, steps: steps.slice(-6),
        mistake: v.mix ? 'Forgot to ' + (carry ? 'carry the whole.' : brk ? 'break a whole.' : add ? 'add the wholes.' : 'subtract the wholes.') : (add && v.d1 === v.d2 ? F(v.n1 + v.n2, 2 * v.d1) + ' = added the denominators too.' : (add ? 'Added' : 'Subtracted') + ' the denominators too.')
      }, a, { mix: v.mix, L: L });
    }
  });

  // ================================================================ 13. fraction × whole number
  reg('fractions_times_whole', {
    label: 'Multiply a fraction by a whole number', grades: ['G4', 'G5'], defaults: { G4: 1, G5: 3 },
    tiers: function () { return [{ kind: 'unit', big: 0, pic: 1, simple: 1 }, { kind: 'unit', big: 0, pic: 0, simple: 1 }, { kind: 'non', big: 0, pic: 0 }, { kind: 'non', big: 1, pic: 0 }, { kind: 'mixed', big: 1, pic: 0, small: 1 }, { kind: 'mixed', big: 1, pic: 0 }]; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 1000; tries++) {
        // small (18 Dec): a mixed number of small numbers (2 1/5 × 3: all 5 or less), the lesson's own size
        var d = t.small ? ri(r, 3, 5) : ri(r, 3, 12), n = t.kind === 'unit' ? 1 : ri(r, t.small ? 1 : 2, d - 1), k = t.small ? ri(r, 2, 5) : ri(r, 2, t.big ? 9 : 6), w = t.kind === 'mixed' ? ri(r, 1, t.small ? 3 : 4) : 0;
        if (gcd(n, d) !== 1) continue;
        var N = (w * d + n) * k;
        if (N % d === 0 || gcd(N % d, d) !== 1) continue;
        if (t.big ? N <= d : N >= d) continue;
        if (t.pic && k > 4) continue;
        var first = r() < 0.5;  // the lesson's own order when it has one (params.order: kx = 3 × 2/5, xk = 2/5 × 3)
        return { w: w, n: n, d: d, k: k, pic: t.pic, first: P && P.order ? P.order === 'kx' : first };
      }
      throw new Error('times_whole');
    },
    build: function (v) {
      var x = M(v.w, v.n, v.d), N = (v.w * v.d + v.n) * v.k, res = toMixed(N, v.d), a = res.w ? ansMixed(res.w, res.n, res.d) : ansFrac(res.n, res.d);
      var expr = v.first ? v.k + ' × ' + x : x + ' × ' + v.k, steps = [];
      if (v.w) {
        steps.push({ text: 'Multiply the whole.', change: v.w + ' × ' + v.k + ' = ' + v.w * v.k, say: 'Break apart the mixed number. Multiply the whole first.' });
        steps.push({ text: 'Multiply the fraction.', change: F(v.n, v.d) + ' × ' + v.k + ' = ' + F(v.n * v.k, v.d), say: 'Multiply the numerator. The denominator stays the same.' });
      } else steps.push({ text: 'Multiply the numerator by ' + v.k + '.', change: v.n + ' × ' + v.k + ' = ' + v.n * v.k, say: v.k + ' groups of ' + F(v.n, v.d) + '. The denominator stays ' + v.d + '.' });
      if (N > v.d) steps.push({ text: 'Change to a mixed number.', change: F(N, v.d) + ' = ' + a.text, say: v.d + ' ' + denWord(v.d) + ' make 1 whole.' });
      steps.push({ text: 'Write the answer.', change: expr + ' = ' + a.text, say: 'The answer is ' + a.text + '.' });
      var pic = '';
      if (v.pic) { var s = ''; for (var i = 0; i < v.k; i++) s += barG('bar' + i, 4, 4 + i * 84, 420, 72, v.d, fillsK(v.d, v.n)); pic = svgWrap(428, v.k * 84 - 4, s, 'fraction bars'); }
      return out({
        prompt: 'Find ' + expr + '.' + (N > v.d ? ' Write the answer as a mixed number.' : ''), frame: expr + ' = []', picture: pic, steps: steps,
        mistake: F(v.n * v.k, v.d * v.k) + ' = multiplied the denominator too.'
      }, a, { k: v.k });
    }
  });

  // ================================================================ 14. fraction × fraction
  reg('fractions_times_fraction', {
    label: 'Multiply two fractions', grades: ['G5'], defaults: { G5: 2 },
    tiers: function () { return [{ unit: 1, simp: 0, pic: 1, simple: 1 }, { unit: 1, simp: 0, pic: 0, simple: 1 }, { unit: 0, simp: 0, pic: 0 }, { unit: 0, simp: 1, pic: 0 }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 1000; tries++) {
        var b = ri(r, 2, 6), d = ri(r, 2, 6), a = t.unit ? 1 : ri(r, 1, b - 1), c = t.unit ? 1 : ri(r, 1, d - 1);
        if (!t.unit && a === 1 && c === 1) continue;
        if (gcd(a, b) !== 1 || gcd(c, d) !== 1) continue;
        var g = gcd(a * c, b * d);
        if (t.simp ? g === 1 : g !== 1) continue;
        return { a: a, b: b, c: c, d: d, pic: t.pic };
      }
      throw new Error('times_fraction');
    },
    build: function (v) {
      var P1 = v.a * v.c, Q = v.b * v.d, l = low(P1, Q), x = F(v.a, v.b) + ' × ' + F(v.c, v.d), steps = [
        { text: 'Multiply the numerators.', change: v.a + ' × ' + v.c + ' = ' + P1, say: 'Top times top.' },
        { text: 'Multiply the denominators.', change: v.b + ' × ' + v.d + ' = ' + Q, say: 'Bottom times bottom.' }];
      if (l.d !== Q) steps.push({ text: 'Simplify.', change: F(P1, Q) + ' = ' + F(l.n, l.d), say: 'Divide the top and the bottom by ' + gcd(P1, Q) + '.' });
      steps.push({ text: 'Write the answer.', change: x + ' = ' + F(l.n, l.d), say: 'The answer is ' + F(l.n, l.d) + '.' });
      var pic = '';
      if (v.pic) {
        // area model: b columns and d rows; a columns blue, c rows orange, the overlap green
        var c = 64, s = '<g data-part="grid0">';
        for (var i = 0; i < v.d; i++) for (var j = 0; j < v.b; j++) {
          var inA = j < v.a, inC = i < v.c, col = inA && inC ? GREEN : inA ? BLUE : inC ? ORNG : '#fff';
          s += '<rect x="' + (4 + j * c) + '" y="' + (4 + i * c) + '" width="' + c + '" height="' + c + '" fill="' + col + '" stroke="' + INK + '" stroke-width="2"/>';
        }
        pic = svgWrap(v.b * c + 8, v.d * c + 8, s + '</g>', 'area model');
      }
      return out({
        prompt: 'Find ' + x + '.' + (l.d !== Q ? ' Write it in simplest form.' : ''), frame: x + ' = []', picture: pic, steps: steps,
        mistake: P1 * Q === P1 * (v.b + v.d) ? F(v.a + v.c, Q) + ' = added the numerators.' : F(P1, v.b + v.d) + ' = added the denominators.'
      }, ansFrac(l.n, l.d), {});
    }
  });

  // ================================================================ 15. fraction ÷ whole number
  reg('fractions_div_whole', {
    label: 'Divide a fraction by a whole number', grades: ['G5'], defaults: { G5: 1 },
    tiers: function () { return [{ div: 1, pic: 1, simple: 1 }, { div: 1, pic: 0, simple: 1 }, { div: 0, unit: 1 }, { div: 0, unit: 0 }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 1000; tries++) {
        var b = ri(r, 3, 12), k = ri(r, 2, 5), a;
        if (t.div) { var q = ri(r, 1, 4); a = q * k; if (a >= b || gcd(q, b) !== 1 || gcd(a, b) !== 1) continue; }
        else { a = t.unit ? 1 : ri(r, 2, b - 1); if (a % k === 0 || gcd(a, b) !== 1 || gcd(a, b * k) !== 1 || b * k > 60) continue; }
        return { a: a, b: b, k: k, pic: t.pic };
      }
      throw new Error('div_whole');
    },
    build: function (v) {
      var x = F(v.a, v.b) + ' ÷ ' + v.k, div = v.a % v.k === 0, res = div ? [v.a / v.k, v.b] : [v.a, v.b * v.k];
      var steps = div ? [{ text: 'Share the ' + denWord(v.b) + ' into ' + v.k + ' groups.', change: v.a + ' ÷ ' + v.k + ' = ' + v.a / v.k, say: v.a + ' ' + denWord(v.b) + ' shared by ' + v.k + ' is ' + v.a / v.k + ' ' + denWord(v.b) + '.' },
        { text: 'The denominator stays the same.', change: F(res[0], res[1]), say: 'The parts do not change size.' }]
        : [{ text: v.a + ' does not share into ' + v.k + '.', change: 'split each part into ' + v.k, say: 'Split every part into ' + v.k + '.' },
          { text: 'Multiply the denominator by ' + v.k + '.', change: v.b + ' × ' + v.k + ' = ' + v.b * v.k, say: 'The parts are now ' + v.k + ' times smaller.' }];
      steps.push({ text: 'Write the answer.', change: x + ' = ' + F(res[0], res[1]), say: 'The answer is ' + F(res[0], res[1]) + '.' });
      return out({
        prompt: 'Find ' + x + '.', frame: x + ' = []', picture: v.pic ? bars(v.b, v.a, 1, 480, 130) : '', steps: steps,
        mistake: div ? F(v.a / v.k, v.b * v.k) + ' = changed the denominator too.' : F(v.a * v.k, v.b) + ' = multiplied, not divided.'
      }, ansFrac(res[0], res[1]), {});
    }
  });

  // ================================================================ 16. whole ÷ unit fraction
  reg('fractions_div_unit', {
    label: 'Divide a whole number by a unit fraction', grades: ['G5'], defaults: { G5: 1 },
    tiers: function () { return [{ pic: 1, lo: 2, hi: 12, simple: 1 }, { pic: 0, lo: 2, hi: 12, simple: 1 }, { pic: 0, lo: 13, hi: 40 }, { pic: 0, lo: 41, hi: 99 }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 500; tries++) {
        var w = ri(r, t.pic ? 1 : 2, t.pic ? 3 : 12), d = ri(r, 2, t.pic ? 5 : 10);
        if (w * d < t.lo || w * d > t.hi) continue;
        return { w: w, d: d, pic: t.pic };
      }
      throw new Error('div_unit');
    },
    build: function (v, P) {
      var a = v.w * v.d, x = v.w + ' ÷ ' + F(1, v.d), chk = P && P.form === 'check';
      if (chk) return out({   // params.form 'check' (round 9): "Then check." a second row [] × 1/d = w
        prompt: 'How many ' + denWord(v.d) + ' are in ' + v.w + '? Then check.', frame: x + ' = []\n[] × ' + F(1, v.d) + ' = ' + v.w, picture: v.pic ? bars(v.d, 0, v.w, 480) : '',
        steps: [{ text: 'There are ' + v.d + ' ' + denWord(v.d) + ' in 1 whole.', change: '1 = ' + F(v.d, v.d), say: 'Count the ' + denWord(v.d) + ' in one whole.' },
          { text: 'Multiply by the number of wholes.', change: v.w + ' × ' + v.d + ' = ' + a, say: v.w + ' wholes, ' + v.d + ' ' + denWord(v.d) + ' in each.' },
          { text: 'Check: multiply back.', change: a + ' × ' + F(1, v.d) + ' = ' + v.w, say: a + ' ' + denWord(v.d) + ' make ' + v.w + '.' }],
        mistake: F(v.w, v.d) + ' = divided, but we need how many fit.'
      }, { ans: [String(a), String(a)], join: ', ', leak: 'joined', format: 'number', text: a + '; ' + a + ' × ' + F(1, v.d) + ' = ' + v.w }, {});
      return out({
        prompt: 'How many ' + denWord(v.d) + ' are in ' + v.w + '?', frame: x + ' = []', picture: v.pic ? bars(v.d, 0, v.w, 480) : '',
        steps: [{ text: 'There are ' + v.d + ' ' + denWord(v.d) + ' in 1 whole.', change: '1 = ' + F(v.d, v.d), say: 'Count the ' + denWord(v.d) + ' in one whole.' },
          { text: 'Multiply by the number of wholes.', change: v.w + ' × ' + v.d + ' = ' + a, say: v.w + ' wholes, ' + v.d + ' ' + denWord(v.d) + ' in each.' },
          { text: 'Write the answer.', change: x + ' = ' + a, say: 'There are ' + a + ' ' + denWord(v.d) + ' in ' + v.w + '.' }],
        mistake: F(v.w, v.d) + ' = divided, but we need how many fit.'
      }, ansNum(a), {});
    }
  });

  // ================================================================ 17. shaded tenths / hundredths as a decimal (or fraction)
  function decGrids(k, hund) {
    // k = number of tenths (bars of 10) or hundredths (grids of 100); full ones first
    var per = hund ? 100 : 10, n = Math.max(1, Math.ceil(k / per)), s = '';
    if (hund) { for (var i = 0; i < n; i++) s += gridG('grid' + i, 4, 4 + i * 236, 10, 10, 22, Math.max(0, Math.min(100, k - i * 100))); return svgWrap(228, n * 236 - 8, s, 'hundred squares'); }
    var bh = n === 1 ? 120 : 96;
    for (var b = 0; b < n; b++) s += barG('bar' + b, 4, 4 + b * (bh + 16), 520, bh, 10, fillsK(10, Math.max(0, Math.min(10, k - b * 10))));
    return svgWrap(528, n * (bh + 16) - 8, s, 'tenths bars');
  }
  reg('fractions_dec_shaded', {
    label: 'Shaded tenths and hundredths as a decimal', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 2, G5: 2 },
    tiers: function () { return [{ hund: 0, big: 0, simple: 1 }, { hund: 0, big: 1 }, { hund: 1, big: 0, simple: 1 }, { hund: 1, big: 1 }]; },
    pick: function (r, t, P) {
      var asF = P.as === 'fraction';
      for (var tries = 0; tries < 500; tries++) {
        var per = t.hund ? 100 : 10, k = ri(r, 1, per - 1);
        if (k % 10 === 0 && t.hund) continue;
        if (asF && gcd(k, per) !== 1) continue;
        var w = t.big ? 1 : 0;
        return { k: w * per + k, hund: t.hund, ctx: ri(r, 1, 1e9) };
      }
      throw new Error('dec_shaded');
    },
    build: function (v, P) {
      var per = v.hund ? 100 : 10, dp = v.hund ? 2 : 1, asF = P.as === 'fraction', w = Math.floor(v.k / per), rest = v.k % per, d = dstr(v.k, dp);
      var unit = v.hund ? 'hundredths' : 'tenths', a = asF ? ansMixed(w, rest, per) : ansNum(d), r = mulberry(v.ctx || 1);
      return out({
        prompt: 'Write the shaded part as a ' + (asF ? (w ? 'mixed number.' : 'fraction.') : 'decimal.'), picture: decGrids(v.k, v.hund),
        story: story(P, r, '{name} shades ' + (v.hund ? 'squares' : 'bars') + '. Each ' + (v.hund ? 'big square' : 'bar') + ' is 1 whole.'),
        steps: [{ text: 'Each whole has ' + per + ' equal parts.', change: unit, say: 'Each part is one ' + unit.replace(/s$/, '') + '.' },
          w ? { text: 'Count the full wholes.', change: w + ' whole', say: 'One whole is shaded.' } : null,
          { text: 'Count the shaded ' + unit + '.', change: rest + ' ' + unit, say: 'Count the shaded parts.' },
          { text: asF ? 'Write the fraction.' : 'Write the decimal.', change: a.text, say: 'The shaded part is ' + a.text + '.' }].filter(Boolean),
        mistake: asF ? F(rest, per === 10 ? 100 : 10) + ' = wrong denominator.' : (v.hund ? dstr(v.k, 1) : dstr(v.k, 2)) + ' = the wrong place.'
      }, a, { hund: v.hund });
    }
  });

  // ================================================================ 18. fractions and decimals
  reg('fractions_dec_convert', {
    label: 'Fractions and decimals', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 2, G5: 3 },
    tiers: function (P) {
      if (P.dir === 'tofrac' || P.form === 'words') return [{ den: 10, simple: 1 }, { den: 100, lo: 10, simple: 1 }, { den: 100, lo: 1, hi: 9 }, { den: 1000 }];
      return [{ den: 10, simple: 1 }, { den: 100, lo: 10, simple: 1 }, { den: 100, lo: 1, hi: 9 }, { den: 'half' }, { den: 1000 }, { den: 8 }];
    },
    pick: function (r, t, P) {
      var tofrac = P.dir === 'tofrac';
      for (var tries = 0; tries < 500; tries++) {
        var n, d;
        if (t.den === 'half') { d = pick(r, [2, 4, 5, 20, 25]); n = ri(r, 1, d - 1); if (gcd(n, d) !== 1) continue; }
        else if (t.den === 8) { d = 8; n = pick(r, [1, 3, 5, 7]); }
        else { d = t.den; n = t.lo ? ri(r, t.lo, t.hi || d - 1) : ri(r, 1, d - 1); if (d === 1000 && n < 100 && r() < 0.6) continue; if (tofrac && gcd(n, d) !== 1) continue; if (!tofrac && n % 10 === 0 && d > 10) continue; }
        return { n: n, d: d, tofrac: tofrac, words: P.form === 'words' && !tofrac };
      }
      throw new Error('dec_convert');
    },
    build: function (v) {
      var dp = 10 % v.d === 0 ? 1 : 100 % v.d === 0 ? 2 : 3, D = Math.pow(10, dp), U = v.n * D / v.d, dec = trim0(dstr(U, dp)), f = F(v.n, v.d);
      if (v.tofrac) {
        return out({
          prompt: 'Write ' + dec + ' as a fraction.', frame: dec + ' = []', focus: '',
          steps: [{ text: 'Find the last place.', change: { 1: 'tenths', 2: 'hundredths', 3: 'thousandths' }[dp], say: 'The last digit is in the ' + { 1: 'tenths', 2: 'hundredths', 3: 'thousandths' }[dp] + ' place.' },
            { text: 'Write the digits over ' + v.d + '.', change: f, say: dec + ' is ' + v.n + ' ' + { 1: 'tenths', 2: 'hundredths', 3: 'thousandths' }[dp] + '.' },
            { text: 'Write the fraction.', change: dec + ' = ' + f, say: dec + ' is equal to ' + f + '.' }],
          mistake: F(v.n, v.d === 10 ? 100 : v.d / 10) + ' = wrong denominator.'
        }, ansFrac(v.n, v.d), { dir: 'tofrac' });
      }
      var steps = [];
      if (D !== v.d) steps.push({ text: 'Make the denominator ' + D + '.', change: f + ' = ' + F(U, D), say: 'Multiply the top and the bottom by ' + D / v.d + '.' });
      steps.push({ text: U + ' ' + { 1: 'tenths', 2: 'hundredths', 3: 'thousandths' }[dp] + '.', change: F(U, D), say: 'Put the last digit in the ' + { 1: 'tenths', 2: 'hundredths', 3: 'thousandths' }[dp] + ' place.' });
      if (U < D / 10) steps.push({ text: 'Fill the empty places with 0.', change: 'zero holds the place', say: 'Zero holds the place.' });
      steps.push({ text: 'Write the decimal.', change: f + ' = ' + dec, say: f + ' is ' + dec + '.' });
      var wf = v.n + ' ' + { 10: 'tenths', 100: 'hundredths', 1000: 'thousandths' }[v.d];
      if (v.words) wf = wf.replace(/^1 (\w+)s$/, '1 $1');
      return out({
        prompt: 'Write ' + (v.words ? wf : f) + ' as a decimal.', frame: (v.words ? wf : f) + ' = []', steps: steps,
        mistake: (D !== v.d ? '0.' + v.n + ' = wrote the numerator after the point.' : (dp > 1 && U < 10 ? '0.' + U + ' = missed the placeholder 0.' : U + '.0 = the wrong place.'))
      }, ansNum(dec), { dir: 'todec', d: v.d });
    }
  });

  // ================================================================ 19. decimal on a number line
  function decLine(a, dp, labels, at) {
    var L = 46, W = 520, u = (W - 2 * L) / 10, y = 84, s = '<g data-part="line"><line x1="' + (L - 14) + '" y1="' + y + '" x2="' + (W - L + 14) + '" y2="' + y + '" stroke="' + INK + '" stroke-width="3"/>';
    for (var i = 0; i <= 10; i++) {
      var x = L + i * u, big = labels.indexOf(i) >= 0;
      s += '<line data-tick="1" x1="' + f2(x) + '" y1="' + (y - (big ? 14 : 10)) + '" x2="' + f2(x) + '" y2="' + (y + (big ? 14 : 10)) + '" stroke="' + INK + '" stroke-width="' + (big ? 3 : 2.2) + '"/>';
      if (big) s += decTxt(x, y + 48, trim0(dstr(a + i, dp)), 32);
    }
    return svgWrap(W, 140, s + '</g>' + arrowDown(L + at * u, 6, y - 14), 'number line');
  }
  // round 10 (r6): the empty line (no arrow), and the key: a red arrow (and a letter) at each number
  function decLine10(a, dp, labels, ats, names) {
    var L = 46, W = 520, u = (W - 2 * L) / 10, y = 104, s = '<g data-part="line"><line x1="' + (L - 14) + '" y1="' + y + '" x2="' + (W - L + 14) + '" y2="' + y + '" stroke="' + INK + '" stroke-width="3"/>';
    for (var i = 0; i <= 10; i++) {
      var x = L + i * u, big = labels.indexOf(i) >= 0;
      s += '<line data-tick="1" x1="' + f2(x) + '" y1="' + (y - (big ? 14 : 10)) + '" x2="' + f2(x) + '" y2="' + (y + (big ? 14 : 10)) + '" stroke="' + INK + '" stroke-width="' + (big ? 3 : 2.2) + '"/>';
      if (big) s += decTxt(x, y + 48, trim0(dstr(a + i, dp)), 32);
    }
    s += '</g>';
    (ats || []).forEach(function (at, j) {
      var x = L + at * u;
      s += '<g data-part="key' + j + '"><line x1="' + f2(x) + '" y1="' + (names ? 34 : 14) + '" x2="' + f2(x) + '" y2="' + (y - 30) + '" stroke="#d62828" stroke-width="5"/>' +
        '<polygon points="' + f2(x - 11) + ',' + (y - 30) + ' ' + f2(x + 11) + ',' + (y - 30) + ' ' + f2(x) + ',' + (y - 15) + '" fill="#d62828"/>' +
        (names ? txt(x, 28, names[j], 26, ' fill="#d62828"') : '') + '</g>';
    });
    return svgWrap(W, 160, s, 'number line');
  }
  function listAnd10(a) { return a.length === 1 ? a[0] : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]; }
  // params.ask: to (Draw arrows to 0.7 and 0.2.), show (Draw an arrow to show 1.6.), label (Mark and label each point: A is 0.4.
  // B is 0.9.), label2 (Mark and label each point on the number line: A 0.532, B 0.535, C 0.538). The teacher checks.
  function markLine10(v, P) {
    var ask = P.ask || 'to', vals = v.ats.map(function (at) { return trim0(dstr(v.a + at, v.dp)); }), k = vals.length, lab = /^label/.test(ask);
    var names = lab ? vals.map(function (x, i) { return 'ABCD'.charAt(i); }) : null, prompt;
    if (ask === 'label') prompt = 'Mark and label each point: ' + vals.map(function (x, i) { return names[i] + ' is ' + x + '.'; }).join(' ');
    else if (ask === 'label2') prompt = 'Mark and label each point on the number line: ' + vals.map(function (x, i) { return names[i] + ' ' + x; }).join(', ');
    else prompt = (k === 1 ? 'Draw an arrow ' : 'Draw arrows ') + (ask === 'show' ? 'to show ' : 'to ') + listAnd10(vals) + '.';
    var s0 = trim0(dstr(v.a, v.dp)), s1 = trim0(dstr(v.a + 10, v.dp)), step = trim0(dstr(1, v.dp));
    var txtA = lab ? listAnd10(vals.map(function (x, i) { return names[i] + ' at ' + x; })) : (k === 1 ? 'An arrow at ' : 'Arrows at ') + listAnd10(vals);
    return { prompt: prompt, frame: '', picture: decLine10(v.a, v.dp, v.labels, [], null), ans: [],
      steps: [{ text: 'Read the start and the end.', change: s0 + ' to ' + s1, say: 'The line goes from ' + s0 + ' to ' + s1 + '.' },
        { text: 'Each mark is worth ' + step + '.', change: '10 jumps of ' + step, say: 'There are 10 equal jumps.' },
        { text: lab ? 'Count on. Mark and label each point.' : 'Count on. Draw the arrows.', change: txtA, say: 'Count the jumps from ' + s0 + '.' }],
      mistake: v.dp > 1 ? 'Each mark counted as ' + trim0(dstr(10, v.dp)) + ': the marks are ' + step + ' apart.' : (v.a ? 'Starting from 0: this line starts at ' + s0 + '.' : 'Counting the labels, not the marks.'),
      meta: { keyPicture: decLine10(v.a, v.dp, v.labels, v.ats, names), check: 'teacher', answerText: txtA, checkNote: 'Teacher check: ' + txtA + '.', dp: v.dp } };
  }
  reg('fractions_dec_numline', {
    label: 'Decimals on a number line', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 3, G5: 3 },
    tiers: function () { return [{ dp: 1, w0: 1, mid: 1, simple: 1 }, { dp: 1, w0: 1, mid: 0, simple: 1 }, { dp: 1, w0: 0 }, { dp: 2, w0: 0, simple: 1 }, { dp: 3, w0: 0 }]; },
    pick: function (r, t, P) {
      var start = t.dp === 1 ? (t.w0 ? 0 : ri(r, 1, 9) * 10) : t.dp === 2 ? ri(r, 1, 99) * 10 : ri(r, 1, 999) * 10;
      if (t.dp > 1 && start % 100 === 0) start += 10;
      var labels = t.mid ? [0, 5, 10] : [0, 10], free = [];
      for (var i = 1; i < 10; i++) if (labels.indexOf(i) < 0) free.push(i);
      // round 10: params.form 'mark' draws arrows (or labeled points) at params.k numbers on the empty line
      if (P && P.form === 'mark') { var ats = shuffle(r, free).slice(0, Math.min(4, Math.max(1, P.k || 1))); return { a: start, dp: t.dp, labels: labels, at: ats[0], ats: ats }; }
      return { a: start, dp: t.dp, labels: labels, at: pick(r, free) };
    },
    build: function (v, P) {
      if (P && P.form === 'mark') return markLine10(v, P);
      var val = trim0(dstr(v.a + v.at, v.dp)), s0 = trim0(dstr(v.a, v.dp)), s1 = trim0(dstr(v.a + 10, v.dp)), step = trim0(dstr(1, v.dp));
      return out({
        prompt: 'What number is the arrow pointing to?', picture: decLine(v.a, v.dp, v.labels, v.at),
        steps: [{ text: 'Read the start and the end.', change: s0 + ' to ' + s1, say: 'The line goes from ' + s0 + ' to ' + s1 + '.' },
          { text: 'Find what each jump is worth.', change: '10 jumps of ' + step, say: 'There are 10 equal jumps. Each jump is ' + step + '.' },
          { text: 'Count the jumps to the arrow.', change: v.at + ' jumps', say: 'Count the jumps with me.' },
          { text: 'Count on from the start.', change: s0 + ' + ' + v.at + ' × ' + step + ' = ' + val, say: 'The arrow points to ' + val + '.' }],
        mistake: trim0(dstr(v.a + v.at * 10, v.dp)) + ' = each jump counted as ' + trim0(dstr(10, v.dp)) + '.'
      }, ansNum(val), { dp: v.dp });
    }
  });

  // ================================================================ 20. compare decimals
  function rdec(r, wd, dp) { var w = wd ? ri(r, Math.pow(10, wd - 1), Math.pow(10, wd) - 1) : 0, f = ri(r, 0, Math.pow(10, dp) - 1); return dstr(w * Math.pow(10, dp) + f, dp); }
  function decCmp(x, y) { var n = Math.max(dpOf(x), dpOf(y)), a = units(x, n), b = units(y, n); return a > b ? '>' : a < b ? '<' : '='; }
  reg('fractions_dec_compare', {
    label: 'Compare decimals with < > =', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 2, G5: 3 },
    tiers: function () { return [{ pos: 0, simple: 1 }, { pos: 1, simple: 1 }, { pos: 2 }, { pos: 1, diff: 1 }, { pos: 2, diff: 1 }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 2000; tries++) {
        var wd = ri(r, 0, 1), x, y;
        if (!t.diff) {
          var dp = t.pos === 2 ? ri(r, 2, 3) : ri(r, 1, 2);
          x = rdec(r, t.pos === 0 ? 1 : wd, dp); y = rdec(r, t.pos === 0 ? 1 : wd, dp);
          if (t.pos > 0) y = x.slice(0, x.indexOf('.') + t.pos) + y.slice(x.indexOf('.') + t.pos);
        } else {
          var d1 = ri(r, 1, 2), d2 = d1 + 1;
          if (t.pos === 2 && r() < 0.2) { x = rdec(r, 0, 1); y = x + '0'; }
          else {
            x = rdec(r, wd, d1); y = rdec(r, wd, d2);
            if (t.pos === 1) y = x.slice(0, x.indexOf('.')) + y.slice(y.indexOf('.'));
            else { if (d1 < 2) continue; y = x.slice(0, x.indexOf('.') + 2) + y.slice(y.indexOf('.') + 2); }
          }
        }
        if (decCmp(x, y) === '=' && !(t.diff && t.pos === 2)) continue;
        // the first place that differs is exactly t.pos (or they are equal)
        var n = Math.max(dpOf(x), dpOf(y)), ax = x.split('.'), ay = y.split('.'), fx = (ax[1] || '') + '000', fy = (ay[1] || '') + '000', pos = -1;
        if (ax[0] !== ay[0]) pos = 0; else for (var i = 0; i < n; i++) if (fx[i] !== fy[i]) { pos = i + 1; break; }
        if (decCmp(x, y) !== '=' && pos !== t.pos && !(t.diff && t.pos === 2 && pos >= 2)) continue;
        if (!t.diff && (/0$/.test(x) || /0$/.test(y))) continue;
        if (t.diff && decCmp(x, y) !== '=' && (/0$/.test(x) || /0$/.test(y))) continue;
        if (/^0\d/.test(x) || /^0\d/.test(y)) continue;
        if (!Number(x) || !Number(y)) continue;                          // never 0.00 against 0.0
        if (r() < 0.5) { var z = x; x = y; y = z; }
        return { x: x, y: y };
      }
      throw new Error('dec_compare');
    },
    build: function (v) {
      var sym = decCmp(v.x, v.y), n = Math.max(dpOf(v.x), dpOf(v.y)), px = units(v.x, n), py = units(v.y, n), steps = [];
      if (dpOf(v.x) !== dpOf(v.y)) steps.push({ text: 'Make the same number of decimal places.', change: dstr(px, n) + ' and ' + dstr(py, n), say: 'Add a zero. It does not change the value.' });
      steps.push({ text: 'Compare from the biggest place.', change: 'ones, then tenths, then hundredths', say: 'Line up the decimal points. Start on the left.' });
      steps.push({ text: 'Write the sign.', change: v.x + ' ' + sym + ' ' + v.y, say: v.x + ' is ' + (sym === '>' ? 'greater than ' : sym === '<' ? 'less than ' : 'equal to ') + v.y + '.' });
      return out({ prompt: 'Write <, > or =.', frame: v.x + ' [] ' + v.y, steps: steps, mistake: sym === '=' ? '> = more digits is not more.' : (sym === '>' ? '<' : '>') + ' = ' + ((Number(v.x.replace('.', '')) > Number(v.y.replace('.', ''))) !== (sym === '>') ? 'compared the digits as whole numbers.' : 'turned the sign the wrong way.') },
        { ans: [sym], format: 'number', text: sym }, {});
    }
  });

  // ================================================================ 21. order decimals
  reg('fractions_dec_order', {
    label: 'Order decimals', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 2, G5: 3 },
    tiers: function () { return [{ dp: 1, mixed: 0, n: 3, simple: 1 }, { dp: 1, mixed: 0, n: 4, simple: 1 }, { dp: 2, mixed: 0, n: 4 }, { dp: 2, mixed: 1, n: 4 }, { dp: 3, mixed: 1, n: 4 }]; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 1000; tries++) {
        var w = ri(r, 0, 9), nums = [];
        for (var i = 0; i < t.n; i++) {
          var dp = t.mixed ? (i < 2 ? t.dp - (i % 2) : ri(r, 1, t.dp)) : t.dp, f = ri(r, 1, Math.pow(10, dp) - 1);
          if (f % 10 === 0) f += 1;
          nums.push(dstr(w * Math.pow(10, dp) + f, dp));
        }
        if (new Set(nums.map(function (x) { return units(x, 3); })).size !== t.n) continue;
        if (t.mixed && new Set(nums.map(dpOf)).size < 2) continue;
        var up = (P.dir || 'up') === 'up', sorted = nums.slice().sort(function (a, b) { return up ? units(a, 3) - units(b, 3) : units(b, 3) - units(a, 3); }), shown = shuffle(r, nums);
        if (shown.join() === sorted.join() || shown.join() === sorted.slice().reverse().join()) continue;
        return { shown: shown, sorted: sorted, up: up };
      }
      throw new Error('dec_order');
    },
    build: function (v) {
      return {
        prompt: 'Write the numbers from ' + (v.up ? 'smallest to greatest.' : 'greatest to smallest.'), frame: v.shown.join(',  '),
        ans: v.sorted.slice(), join: ', ', leak: 'joined',
        steps: [{ text: 'Line up the decimal points.', change: v.shown.join(', '), say: 'Compare the ones, then the tenths, then the hundredths.' },
          { text: v.up ? 'Find the smallest.' : 'Find the greatest.', change: v.sorted[0], say: (v.up ? 'The smallest is ' : 'The greatest is ') + v.sorted[0] + '.' },
          { text: 'Write them in order.', change: v.sorted.join(', '), say: 'In order: ' + v.sorted.join(', ') + '.' }],
        mistake: orderSlip(v.sorted, !v.up), meta: { format: 'number', join: ',', answerText: v.sorted.join(', ') }
      };
    }
  });

  // the mistake of an ordering: the number of digits when it can be one, or the ordering done the other way round (22 Dec)
  function orderSlip(sorted, down) {
    var len = function (x) { return String(x).replace('.', '').length; }, L = sorted.map(len), same = L.every(function (n) { return n === L[0]; });
    var up = L.every(function (n, i) { return !i || (down ? n <= L[i - 1] : n >= L[i - 1]); });
    return same || up ? 'Started with the ' + (down ? 'smallest' : 'greatest') + ' number.' : 'Ordered by the number of digits, not by value.';
  }

  // ================================================================ 22. round decimals
  reg('fractions_dec_round', {
    label: 'Round decimals', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 4, G5: 4 },
    // { from: 1, to: 0, big: 1 } (18 Dec): a whole part 20 to 99 (21.8 to the nearest whole number), the G3 lessons' own size
    tiers: function (P) { if (P && P.ask === 'dps') return [{ dps: 2, simple: 1 }, { dps: 3, simple: 1 }];
      return [{ from: 1, to: 0, kind: 'clear', simple: 1 }, { from: 1, to: 0, kind: 'half' }, { from: 1, to: 0, kind: 'clear', big: 1 }, { from: 2, to: 0, kind: 'clear', simple: 1 }, { from: 2, to: 1, kind: 'clear', simple: 1 }, { from: 2, to: 1, kind: 'bridge' }, { from: 3, to: 2, kind: 'clear' },
      { from: 3, to: 2, kind: 'clear', big: 1 }]; }, // the last (11 Dec): a whole part 20 to 99 (22.745 to the nearest hundredth)
    pick: function (r, t) {
      if (t.dps) for (;;) { var fr = ri(r, 1, t.dps), Ud = ri(r, Math.pow(10, fr), 20 * Math.pow(10, fr) - 1); if (Ud % 10) return { U: Ud, from: fr, to: 0 }; }
      for (var tries = 0; tries < 2000; tries++) {
        var U = t.big ? ri(r, 20 * Math.pow(10, t.from), 100 * Math.pow(10, t.from) - 1) : ri(r, Math.pow(10, t.from), 20 * Math.pow(10, t.from) - 1), sh = Math.pow(10, t.from - t.to), next = Math.floor(U / (sh / 10)) % 10, kept = Math.floor(U / sh) % 10;
        if (U % 10 === 0 || U % sh === 0) continue;
        if (t.kind === 'clear' && (next === 5 || (kept === 9 && next >= 5))) continue;
        if (t.kind === 'half' && (next !== 5 || kept === 9 || U % (sh / 10) !== 0)) continue;
        if (t.kind === 'bridge' && !(kept === 9 && next >= 5 && next !== 5)) continue;
        return { U: U, from: t.from, to: t.to };
      }
      throw new Error('dec_round');
    },
    build: function (v, P) {
      if (P.ask === 'dps') {   // "How many decimal places does 5.213 have?" (the G5 Check): v.from digits after the point
        var nn = dstr(v.U, v.from), all = nn.replace('.', '').length;
        return out({ prompt: 'How many decimal places does ' + nn + ' have?', frame: '[]',
          steps: [{ text: 'Find the decimal point.', change: nn, say: 'Decimal places come after the point.' },
            { text: 'Count the digits after the point.', change: nn.split('.')[1].split('').join(', '), say: 'Count each digit once.' },
            { text: 'Write how many.', change: String(v.from), say: nn + ' has ' + v.from + ' decimal place' + (v.from === 1 ? '' : 's') + '.' }],
          mistake: all + ' = counted the digits before the point too.' }, ansNum(String(v.from)), { from: v.from, ask: 'dps' });
      }
      var sh = Math.pow(10, v.from - v.to), down = Math.floor(v.U / sh), up = down + 1, rem = v.U % sh, res = rem * 2 >= sh ? up : down;
      var n = dstr(v.U, v.from), ans = dstr(res, v.to), lo = dstr(down, v.to), hi = dstr(up, v.to);
      var place = ['the nearest whole number', P.grade === 'G5' ? 'the nearest tenth' : '1 decimal place', P.grade === 'G5' ? 'the nearest hundredth' : '2 decimal places'][v.to];
      var nd = String(Math.floor(v.U / (sh / 10)) % 10);
      return out({
        prompt: 'Round ' + n + ' to ' + place + '.', frame: n + ' rounds to []', focus: '',
        steps: [{ text: 'Find the two numbers it is between.', change: n + ' is between ' + lo + ' and ' + hi, say: 'Which two numbers is it between?' },
          { text: 'Look at the next digit.', change: nd + (+nd >= 5 ? ': 5 or more, round up' : ': less than 5, round down'), say: +nd === 5 ? 'Halfway or more: we round up.' : 'Is it 5 or more?' },
          { text: 'Write the rounded number.', change: ans, say: n + ' rounded to ' + place + ' is ' + ans + '.' }],
        mistake: (res === up ? lo : hi) + ' = rounded the wrong way.'
      }, ansNum(ans), { from: v.from, to: v.to });
    }
  });

  // ================================================================ 23. add and subtract decimals
  function exchange(x, y, add) {
    var n = Math.max(dpOf(x), dpOf(y)), a = String(units(x, n)), b = String(units(y, n)), c = 0;
    var L = Math.max(a.length, b.length); while (a.length < L) a = '0' + a; while (b.length < L) b = '0' + b;
    for (var i = L - 1; i >= 0; i--) { var s = add ? +a[i] + +b[i] + c : +a[i] - +b[i] - c; if (add ? s >= 10 : s < 0) return true; c = 0; }
    return false;
  }
  reg('fractions_dec_addsub', {
    label: 'Add and subtract decimals', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 3, G5: 4 },
    // tiers 6 to 9 (the lessons' own sizes, 11 Dec): tens and ones with tenths (12.4 − 3.6) or hundredths (23.42 − 1.06,
    // 14.82 + 3.7), and thousandths (0.591 + 1.73, 15.027 + 9.58); each with an exchange, after the ones-only tiers
    tiers: function () {
      return [{ dp: 1, diff: 0, ex: 0, simple: 1 }, { dp: 1, diff: 0, ex: 1 }, { dp: 2, diff: 0, ex: 0, simple: 1 }, { dp: 2, diff: 0, ex: 1 }, { dp: 2, diff: 1, ex: 0, simple: 1 }, { dp: 2, diff: 1, ex: 1 },
        { dp: 1, diff: 0, ex: 1, tens: 1 }, { dp: 2, diff: 2, ex: 1, tens: 1 }, { dp: 3, diff: 1, ex: 1 }, { dp: 3, diff: 1, ex: 1, tens: 1 }];
    },
    pick: function (r, t, P) {
      var add = (P.op || '+') === '+';
      for (var tries = 0; tries < 3000; tries++) {
        // diff 2: the same or a different number of decimal places (14.82 + 3.7 or 23.42 − 1.06)
        var d1 = t.dp, d2 = t.diff === 2 ? ri(r, 1, t.dp) : t.diff ? (t.dp === 3 ? ri(r, 1, 2) : 1) : t.dp, wmax = t.dp === 1 && !t.ex ? 0 : 9;
        var x = rdec(r, 0, d1), y = rdec(r, 0, d2);
        if (t.tens) { x = String(ri(r, 10, 59)) + x.slice(1); y = String(ri(r, 0, 19)) + y.slice(1); }
        else if (wmax) { x = String(ri(r, 0, wmax)) + x.slice(1); y = String(ri(r, 0, wmax)) + y.slice(1); }
        if (/0$/.test(x) || /0$/.test(y) || units(x, 3) === 0 || units(y, 3) === 0) continue;
        if (r() < 0.5 && t.diff) { var z = x; x = y; y = z; }
        if (!add && units(x, 3) <= units(y, 3)) { z = x; x = y; y = z; }
        if (!add && units(x, 3) <= units(y, 3)) continue;
        if (exchange(x, y, add) !== !!t.ex) continue;
        var n = Math.max(dpOf(x), dpOf(y)), res = add ? units(x, n) + units(y, n) : units(x, n) - units(y, n), s = dstr(res, n);
        if (/0$/.test(s) || res <= 0) continue;
        return { x: x, y: y, op: add ? '+' : '−' };
      }
      throw new Error('dec_addsub');
    },
    build: function (v) {
      var add = v.op === '+', n = Math.max(dpOf(v.x), dpOf(v.y)), res = dstr(add ? units(v.x, n) + units(v.y, n) : units(v.x, n) - units(v.y, n), n), steps = [];
      steps.push({ text: 'Line up the decimal points.', change: v.x + ' ' + v.op + ' ' + v.y, say: 'Ones under ones, tenths under tenths.' });
      if (dpOf(v.x) !== dpOf(v.y)) steps.push({ text: 'Write a placeholder 0.', change: dstr(units(v.x, n), n) + ' ' + v.op + ' ' + dstr(units(v.y, n), n), say: 'A zero fills the empty place.' });
      steps.push({ text: (add ? 'Add' : 'Subtract') + ' from the right.' + (exchange(v.x, v.y, add) ? ' Exchange.' : ''), change: exchange(v.x, v.y, add) ? (add ? '10 make 1 in the next place' : 'exchange 1 for 10') : 'no exchange', say: add ? 'If a place has 10 or more, exchange.' : 'If the top digit is smaller, exchange first.' });
      steps.push({ text: 'Write the answer.', change: v.x + ' ' + v.op + ' ' + v.y + ' = ' + res, say: 'The answer is ' + res + '.' });
      return out({ prompt: 'Find ' + v.x + ' ' + v.op + ' ' + v.y + '.', frame: v.x + ' ' + v.op + ' ' + v.y + ' = []', steps: steps, mistake: dpOf(v.x) !== dpOf(v.y) ? 'Digits not lined up by the decimal point.' : 'The decimal point left out, or in the wrong place.' }, ansNum(res), { op: v.op });
    }
  });

  // ================================================================ 24. complements to 1 (and 10)
  reg('fractions_dec_complement', {
    label: 'Decimals: make 1 (or 10)', grades: ['G3', 'G4'], defaults: { G3: 1, G4: 1 },
    tiers: function () { return [{ dp: 1, to: 1, simple: 1 }, { dp: 2, to: 1, simple: 1 }, { dp: 2, to: 10 }, { dp: 3, to: 1 }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 500; tries++) {
        var D = Math.pow(10, t.dp), U = ri(r, 1, t.to * D - 1);
        if (U % 10 === 0 || (t.to === 10 && U < D)) continue;
        return { U: U, dp: t.dp, to: t.to };
      }
      throw new Error('complement');
    },
    build: function (v) {
      var D = Math.pow(10, v.dp), x = dstr(v.U, v.dp), a = dstr(v.to * D - v.U, v.dp), unit = { 1: 'tenths', 2: 'hundredths', 3: 'thousandths' }[v.dp];
      return out({
        prompt: 'Complete to make ' + v.to + '.', frame: x + ' + [] = ' + v.to,
        steps: [{ text: v.to + ' is ' + v.to * D + ' ' + unit + '.', change: v.to + ' = ' + v.to * D + ' ' + unit, say: 'Think in ' + unit + '.' },
          { text: 'Find the bond.', change: v.U + ' + ' + (v.to * D - v.U) + ' = ' + v.to * D, say: 'Use the number bond to ' + v.to * D + '.' },
          { text: 'Write the decimal.', change: x + ' + ' + a + ' = ' + v.to, say: x + ' and ' + a + ' make ' + v.to + '.' }],
        mistake: tenEach(v.U, v.dp, v.to, a)
      }, ansNum(a), {});
    }
  });

  // the common mistake for a complement: making 10 in every place (0.37 + 0.73)
  function tenEach(U, dp, to, ans) {
    var f = dstr(U, dp).split('.')[1], m = f.split('').map(function (c) { return c === '0' ? '0' : String(10 - +c); }).join('');
    var wrong = (to === 1 ? '0' : String(9 - Math.floor(U / Math.pow(10, dp)))) + '.' + m;
    return wrong !== ans ? wrong + ' = made 10 in every place.' : dstr(to * Math.pow(10, dp) - U + 1, dp) + ' = counted the start number too.';
  }

  // ================================================================ 25. decimals × and ÷ (G5)
  reg('fractions_dec_muldiv', {
    label: 'Multiply and divide decimals', grades: ['G5'], defaults: { G5: 1 },
    tiers: function (P) {
      // ÷ tier 2 (11 Dec): a 2-digit whole part with tenths and an exchange (13.2 ÷ 6, 25.6 ÷ 8), before hundredths with an exchange
      if ((P.op || '×') === '÷') return [{ dp: 1, ex: 0, simple: 1 }, { dp: 2, ex: 0, simple: 1 }, { dp: 1, ex: 1, tens: 1 }, { dp: 2, ex: 1 }];
      return [{ kind: 'int', a: '0.d', ex: 0, simple: 1 }, { kind: 'int', a: '0.d', ex: 1, simple: 1 }, { kind: 'int', a: 'd.d' }, { kind: 'int', a: 'd.dd' }, { kind: 'dec', a: '0.d' }, { kind: 'dec', a: 'd.d' }];
    },
    pick: function (r, t, P) {
      var div = (P.op || '×') === '÷';
      for (var tries = 0; tries < 2000; tries++) {
        if (div) {
          var k = ri(r, 2, 9), qd = t.dp, Q = ri(r, Math.pow(10, qd - 1) + 1, 9 * Math.pow(10, qd)), A = Q * k;
          if (Q % 10 === 0 || A % 10 === 0) continue;
          if (t.tens && (A < 100 || A > 999 || Math.floor(A / 100) >= k)) continue; // 13.2 ÷ 6: the tens digit is less than the divisor
          var digitwise = String(A).split('').every(function (c) { return +c % k === 0; });
          if (digitwise === !!t.ex) continue;
          if (t.ex && !t.tens && dpOf(dstr(A, qd)) !== 2) continue;
          return { a: dstr(A, qd), b: String(k), op: '÷' };
        }
        var a = t.a === '0.d' ? dstr(ri(r, 1, 9), 1) : t.a === 'd.d' ? dstr(ri(r, 11, 99), 1) : dstr(ri(r, 101, 999), 2);
        if (/0$/.test(a)) continue;
        var b = t.kind === 'int' ? String(ri(r, 2, 9)) : dstr(ri(r, 1, 9), 1);
        var pu = units(a, dpOf(a)) * units(b, dpOf(b)), pdp = dpOf(a) + dpOf(b);
        if (pu % 10 === 0) continue;
        if (t.kind === 'int' && t.a === '0.d' && ((+a.slice(-1) * +b >= 10) !== !!t.ex)) continue;
        return { a: a, b: b, op: '×', pu: pu, pdp: pdp };
      }
      throw new Error('dec_muldiv');
    },
    build: function (v) {
      var res, steps;
      if (v.op === '×') {
        var pu = units(v.a, dpOf(v.a)) * units(v.b, dpOf(v.b)), pdp = dpOf(v.a) + dpOf(v.b);
        res = dstr(pu, pdp);
        steps = [{ text: 'Multiply without the decimal points.', change: units(v.a, dpOf(v.a)) + ' × ' + units(v.b, dpOf(v.b)) + ' = ' + pu, say: 'Use a whole-number fact first.' },
          { text: 'Count the decimal places.', change: pdp + ' decimal place' + (pdp > 1 ? 's' : ''), say: 'Count the digits after the points in the question.' },
          { text: 'Put the point back.', change: v.a + ' × ' + v.b + ' = ' + res, say: 'The answer is ' + res + '.' }];
      } else {
        var dp = dpOf(v.a), A = units(v.a, dp), k = +v.b;
        res = dstr(A / k, dp);
        steps = [{ text: 'Think in ' + (dp === 1 ? 'tenths' : 'hundredths') + '.', change: A + ' ' + (dp === 1 ? 'tenths' : 'hundredths') + ' ÷ ' + k, say: v.a + ' is ' + A + ' ' + (dp === 1 ? 'tenths' : 'hundredths') + '.' },
          { text: 'Divide.', change: A + ' ÷ ' + k + ' = ' + A / k, say: 'Share into ' + k + ' equal groups. Exchange if a place is left over.' },
          { text: 'Write the decimal.', change: v.a + ' ÷ ' + k + ' = ' + res, say: 'The answer is ' + res + '.' }];
      }
      return out({ prompt: 'Find ' + v.a + ' ' + v.op + ' ' + v.b + '.', frame: v.a + ' ' + v.op + ' ' + v.b + ' = []', steps: steps, mistake: 'The decimal point in the wrong place.' }, ansNum(res), { op: v.op });
    }
  });

  // ================================================================ 26. × and ÷ by 10, 100, 1,000 with decimals (hops)
  var SUP = { 1: '¹', 2: '²', 3: '³' };
  function shiftStr(s, p) {
    var parts = String(s).split('.'), w = parts[0], f = parts[1] || '', d = w + f, pt = w.length + p;
    while (pt > d.length) d += '0';
    while (pt < 1) { d = '0' + d; pt++; }
    var o = d.slice(0, pt).replace(/^0+(?=\d)/, '') + (pt < d.length ? '.' + d.slice(pt) : '');
    return trim0(o);
  }
  reg('fractions_dec_shift', {
    label: '× and ÷ by 10, 100, 1,000 with decimals (hops)', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 2, G5: 2 },
    tiers: function (P) {
      var p = P.power || 1, div = (P.op || '÷') === '÷';
      var list = div ? [{ D: 1, dp: 0, simple: 1 }, { D: 2, dp: 0, simple: 1 }, { D: 3, dp: 0 }, { D: 2, dp: 1 }, { D: 3, dp: 2 }]
        : [{ D: 2, dp: 1, simple: 1 }, { D: 2, dp: 2, lead0: 1, simple: 1 }, { D: 3, dp: 2 }, { D: 3, dp: 3, lead0: 1 }];
      return list.filter(function (t) { return div ? t.dp + p <= 3 : true; });
    },
    pick: function (r, t, P) {
      var p = P.power || 1, div = (P.op || '÷') === '÷';
      for (var tries = 0; tries < 500; tries++) {
        var digits = K.randD(r, t.D);
        if (digits % 10 === 0) continue;
        if (!div && t.lead0 && String(digits).length > t.dp) continue;
        var a = trim0(dstr(digits, t.dp));
        if (dpOf(a) !== t.dp) continue;
        if (!div && t.D > t.dp && /^0/.test(a)) continue;
        return { a: a, ans: shiftStr(a, div ? -p : p) };
      }
      throw new Error('dec_shift');
    },
    build: function (v, P) {
      var p = P.power || 1, div = (P.op || '÷') === '÷', op = div ? '÷' : '×', f = Math.pow(10, p), fs = P.exp ? '10' + SUP[p] : K.fmt(f);
      var dA = K.placeDigits(v.a), dR = K.placeDigits(v.ans), ks = Object.keys(dA).map(Number).concat(Object.keys(dR).map(Number));
      // the hops start at the start number's first digit (a leading 0 counts: 0.05 starts in the ones),
      // so the chart must reach p places past it, or the last hop runs off the picture
      var lead = Math.max.apply(null, Object.keys(dA).map(Number));
      var hiK = Math.max.apply(null, ks.concat(div ? [] : [lead + p])), loK = Math.min.apply(null, ks.concat([0, -1], div ? [lead - p] : [])), cols = [];
      for (var k = hiK; k >= loK; k--) cols.push(k);
      var steps = [{ text: 'Put ' + v.a + ' in the chart.', change: v.a, say: 'Say each digit and its place.' }];
      if (P.exp) steps.push({ text: fs + ' means ' + K.fmt(f) + '.', change: fs + ' = ' + K.fmt(f), say: 'The exponent ' + p + ' tells us ' + p + ' zero' + (p > 1 ? 's' : '') + '.' });
      steps.push({ text: op + ' ' + K.fmt(f) + ': digits move ' + p + ' place' + (p > 1 ? 's ' : ' ') + (div ? 'right.' : 'left.'), change: p + ' hop' + (p > 1 ? 's' : ''), say: (div ? '10 times smaller: one place right, ' : '10 times greater: one place left, ') + p + (p > 1 ? ' times.' : ' time.') });
      steps.push({ text: 'Read the new number.', change: v.a + ' ' + op + ' ' + fs + ' = ' + K.fmtDec(v.ans), say: v.a + ' ' + op + ' ' + K.fmt(f) + ' = ' + K.fmtDec(v.ans) + '.' });
      return out({
        prompt: 'Find ' + v.a + ' ' + op + ' ' + fs + '.', frame: v.a + ' ' + op + ' ' + fs + ' = []', picture: K.hopsChart(v.a, p, div ? 'right' : 'left', cols), steps: steps,
        mistake: (div ? v.a + '0' + ' = moved the wrong way.' : shiftStr(v.a, -p) + ' = moved the wrong way.')
      }, ansNum(K.fmtDec(v.ans)), { op: op });
    }
  });

  // ================================================================ 27. decimals on a place value chart (counters)
  var COLS = { 1: { k: 'T', c: K.PV_COLOR[1] }, 0: { k: 'O', c: K.PV_COLOR[0] }, '-1': { k: 't', c: DEC.t }, '-2': { k: 'h', c: DEC.h }, '-3': { k: 'th', c: DEC.th } };
  function decChart(digs) {
    // digs: { place: digit } for places in the chart, high to low
    var places = Object.keys(digs).map(Number).sort(function (a, b) { return b - a; }), cw = 96, ch = 150, s = '';
    places.forEach(function (pl, i) {
      var x = i * cw, col = COLS[pl];
      s += '<g data-part="col' + col.k + '"><rect x="' + x + '" y="0" width="' + cw + '" height="' + ch + '" fill="#fff" stroke="#555" stroke-width="1.5"/>' +
        '<rect x="' + x + '" y="0" width="' + cw + '" height="28" fill="' + col.c + '" stroke="#555" stroke-width="1.5"/>' +
        '<text x="' + (x + cw / 2) + '" y="20" text-anchor="middle" font-size="16" font-weight="700" fill="#fff" font-family="' + FONT + '">' + col.k + '</text>';
      for (var j = 0; j < digs[pl]; j++) s += '<circle cx="' + (x + 18 + (j % 3) * 30) + '" cy="' + (46 + Math.floor(j / 3) * 34) + '" r="12" fill="' + col.c + '" stroke="#222" stroke-width="1.3"/>';
      s += '</g>';
      if (pl === 0) s += '<circle cx="' + (x + cw) + '" cy="' + (ch - 8) + '" r="7" fill="#111"/>';
    });
    return svgWrap(places.length * cw + 2, ch + 2, '<g transform="translate(1,1)">' + s + '</g>', 'place value chart with counters');
  }
  reg('fractions_dec_pv', {
    label: 'Decimals on a place value chart', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 3, G5: 3 },
    tiers: function () { return [{ hi: 0, lo: -1, zero: 0, simple: 1 }, { hi: 0, lo: -2, zero: 0, simple: 1 }, { hi: 0, lo: -2, zero: 1 }, { hi: 0, lo: -3, zero: 0 }, { hi: 1, lo: -3, zero: 1 }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 500; tries++) {
        var digs = {}, zeros = 0;
        for (var pl = t.hi; pl >= t.lo; pl--) {
          var d = pl === t.hi && t.hi > 0 ? ri(r, 1, 9) : pl === t.lo ? ri(r, 1, 9) : ri(r, pl === 0 ? 0 : 1, 9);
          if (t.zero && pl < 0 && pl > t.lo && r() < 0.6) d = 0;
          if (pl < 0 && d === 0) zeros++;
          digs[pl] = d;
        }
        if (!!zeros !== !!t.zero) continue;
        return { digs: digs };
      }
      throw new Error('dec_pv');
    },
    build: function (v, P) {
      var places = Object.keys(v.digs).map(Number).sort(function (a, b) { return b - a; }), w = '', f = '';
      places.forEach(function (pl) { if (pl >= 0) w += v.digs[pl]; else f += v.digs[pl]; });
      var n = String(Number(w)) + '.' + f, names = { 1: 'tens', 0: 'ones', '-1': 'tenths', '-2': 'hundredths', '-3': 'thousandths' };
      // round 10 (r6): params.form 'draw' (Draw counters to show 3.2.: the empty chart; the key draws the counters) or
      // 'write' (Write 7.08 in the chart.: one digit box for each column; params.one adds "One digit in each column.")
      if (P && (P.form === 'draw' || P.form === 'write')) {
        var empty = {}; places.forEach(function (pl) { empty[pl] = 0; });
        var one = { 1: 'ten', 0: 'one', '-1': 'tenth', '-2': 'hundredth', '-3': 'thousandth' }, cap = function (x) { return x.charAt(0).toUpperCase() + x.slice(1); };
        var said = places.map(function (pl) { return v.digs[pl] + ' ' + (v.digs[pl] === 1 ? one[pl] : names[pl]); });
        var sayAll = said.length === 1 ? said[0] : said.slice(0, -1).join(', ') + ' and ' + said[said.length - 1];
        var st0 = { text: 'Say the value of each digit in ' + n + '.', change: said.join(', '), say: 'Start with the biggest place.' };
        if (P.form === 'draw') {
          return { prompt: 'Draw counters to show ' + n + '.', frame: '', picture: decChart(empty), ans: [],
            steps: [st0, /0/.test(f) ? { text: 'A 0 digit: no counters there.', change: '0 counters', say: 'Leave that column empty.' } : null,
              { text: 'Draw the counters in each column.', change: sayAll, say: 'Count as you draw.' }].filter(Boolean),
            mistake: 'Drawing ' + f.split('').reverse().join('') + ' in the wrong columns: the first digit after the point is tenths.',
            meta: { keyPicture: decChart(v.digs), check: 'teacher', answerText: sayAll, checkNote: 'Teacher check: ' + sayAll + '.' } };
        }
        return out({ prompt: 'Write ' + n + ' in the chart.' + (P.one ? ' One digit in each column.' : ''), frame: places.map(function (pl) { return cap(names[pl]) + ' []'; }).join('   '), picture: decChart(empty),
          steps: [st0, { text: 'Write one digit in each column.', change: places.map(function (pl) { return v.digs[pl]; }).join(', '), say: 'The point sits after the ones.' }],
          mistake: /0/.test(f) ? 'Leaving out the 0: every column gets a digit.' : 'Writing the digits from the right: start at the biggest place.' },
        { ans: places.map(function (pl) { return String(v.digs[pl]); }), format: 'number', text: places.map(function (pl) { return cap(names[pl]) + ' ' + v.digs[pl]; }).join(', ') }, {});
      }
      return out({
        prompt: 'Write the number shown.', picture: decChart(v.digs),
        steps: [{ text: 'Count the counters in each column.', change: places.map(function (pl) { return v.digs[pl] + ' ' + names[pl]; }).join(', '), say: 'Start with the biggest place.' },
          /0/.test(f) ? { text: 'No counters? Write 0 there.', change: '0 holds the place', say: 'Zero holds the place.' } : null,
          { text: 'Write the decimal point after the ones.', change: n, say: 'The number is ' + n + '.' }].filter(Boolean),
        mistake: /0/.test(f) ? (String(Number(w)) + '.' + f.replace(/0/g, '')) + ' = left out the 0.' : String(Number(w + f)) + ' = forgot the decimal point.'
      }, ansNum(n), {});
    }
  });

  // ================================================================ 28. partition decimals
  reg('fractions_dec_partition', {
    label: 'Break apart decimals', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 2, G5: 2 },
    tiers: function () { return [{ wd: 1, dp: 1, zero: 0, simple: 1 }, { wd: 1, dp: 2, zero: 0, simple: 1 }, { wd: 2, dp: 2, zero: 1 }, { wd: 1, dp: 3, zero: 0 }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 500; tries++) {
        var s = rdec(r, t.wd, t.dp), body = s.replace('.', '');
        if (/0$/.test(s)) continue;
        if (!!/0/.test(body) !== !!t.zero) continue;
        return { s: s };
      }
      throw new Error('dec_partition');
    },
    build: function (v) {
      var w = v.s.split('.')[0], f = v.s.split('.')[1], parts = [];
      for (var i = 0; i < w.length; i++) if (w[i] !== '0') parts.push(String(+w[i] * Math.pow(10, w.length - 1 - i)));
      for (i = 0; i < f.length; i++) if (f[i] !== '0') parts.push(dstr(+f[i], i + 1));
      return {
        prompt: 'Break apart ' + v.s + '.', frame: v.s + ' = ' + parts.map(function () { return '[]'; }).join(' + '),
        ans: parts, join: ' + ',
        steps: [{ text: 'Say the value of each digit.', change: parts.join(', '), say: 'Go from the biggest place to the smallest.' },
          /0/.test(v.s.replace('.', '')) ? { text: 'A 0 has no part.', change: 'skip the 0', say: 'Zero: we do not write a part.' } : null,
          { text: 'Write the parts with +.', change: parts.join(' + '), say: v.s + ' = ' + parts.join(' + ') + '.' }].filter(Boolean),
        mistake: 'Writing the digits (' + v.s.replace('.', '').split('').filter(function (c) { return c !== '0'; }).join(' + ') + ') = place values missed.',
        meta: { format: 'number', join: '+', answerText: parts.join(' + ') }
      };
    }
  });

  // ================================================================ 29. value of a digit in a decimal (and compare two equal digits)
  var PLACE_NAME = { 2: 'hundreds', 1: 'tens', 0: 'ones', '-1': 'tenths', '-2': 'hundredths', '-3': 'thousandths' };
  var CHART_COLS = { 2: { k: 'H', c: K.PV_COLOR[2] }, 1: COLS[1], 0: COLS[0], '-1': COLS['-1'], '-2': COLS['-2'], '-3': COLS['-3'] };
  // the digits of a number in a place value chart: one column per place, the digit written big in it
  function digitChart(numStr) {
    var digs = K.placeDigits(numStr), places = Object.keys(digs).map(Number).sort(function (a, b) { return b - a; }), cw = 96, s = '';
    places.forEach(function (pl, i) {
      var x = i * cw, col = CHART_COLS[pl];
      s += '<g data-part="col' + col.k + '"><rect x="' + x + '" y="0" width="' + cw + '" height="34" fill="' + col.c + '" stroke="#555" stroke-width="1.5"/>' +
        '<text x="' + (x + cw / 2) + '" y="25" text-anchor="middle" font-size="20" font-weight="700" fill="#fff" font-family="' + FONT + '">' + col.k + '</text>' +
        '<rect x="' + x + '" y="34" width="' + cw + '" height="86" fill="#fff" stroke="#555" stroke-width="1.5"/>' + txt(x + cw / 2, 96, digs[pl], 52) + '</g>';
      if (pl === 0) s += '<circle cx="' + (x + cw) + '" cy="108" r="8" fill="#111"/>';
    });
    return svgWrap(places.length * cw + 2, 122, '<g transform="translate(1,1)">' + s + '</g>', 'place value chart');
  }
  function digitValue(d, pl) { return pl >= 0 ? K.fmt(d * Math.pow(10, pl)) : dstr(d, -pl); }
  reg('fractions_dec_digit', {
    label: 'The value of a digit in a decimal', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 2, G5: 2 },
    tiers: function (P) {
      if (P.ask === 'times') return [{ gap: 1, pic: 1, simple: 1 }, { gap: 1, pic: 0, simple: 1 }, { gap: 2, pic: 0 }, { gap: 3, pic: 0 }];
      return [{ dp: 1, pic: 1, simple: 1 }, { dp: 2, pic: 1, simple: 1 }, { dp: 2, pic: 0 }, { dp: 3, pic: 0 }];
    },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 2000; tries++) {
        var digs = {}, hi, lo, pl, d;
        if (P.ask === 'times') {
          var p2 = ri(r, t.gap === 3 ? -3 : -2, Math.min(1, 2 - t.gap)), p1 = p2 + t.gap;
          d = ri(r, 1, 9); hi = Math.max(p1, 0); lo = Math.min(p2, -1);
          for (pl = hi; pl >= lo; pl--) digs[pl] = pl === p1 || pl === p2 ? d : ri(r, pl === hi || pl === lo ? 1 : 0, 9);
          var others = Object.keys(digs).filter(function (k) { return +k !== p1 && +k !== p2; });
          if (others.some(function (k) { return digs[k] === d; })) continue;
          if (hi > 0 && digs[hi] === 0) continue;
          return { num: numOf(digs), d: d, p1: p1, p2: p2, pic: t.pic };
        }
        hi = t.dp === 3 ? ri(r, 0, 1) : t.dp === 2 ? ri(r, 0, 1) : 0; lo = -t.dp;
        for (pl = hi; pl >= lo; pl--) digs[pl] = ri(r, (pl === hi && hi > 0) || pl === lo ? 1 : 0, 9);
        var cand = Object.keys(digs).map(Number).filter(function (k) { return k !== 0 && digs[k] > 0 && Object.keys(digs).filter(function (j) { return digs[j] === digs[k]; }).length === 1; });
        if (t.dp < 3) cand = cand.filter(function (k) { return k < 0; });
        if (!cand.length) continue;
        if (Object.keys(digs).filter(function (k) { return digs[k] > 0; }).length < 2) continue;
        pl = pick(r, cand);
        return { num: numOf(digs), d: digs[pl], pl: pl, pic: t.pic };
      }
      throw new Error('dec_digit');
    },
    build: function (v, P) {
      if (v.p1 != null) {
        var big = digitValue(v.d, v.p1), small = digitValue(v.d, v.p2), g = v.p1 - v.p2, ans = K.fmt(Math.pow(10, g));
        return out({
          prompt: 'Compare the two ' + v.d + 's in ' + v.num + '.', frame: big + ' = [] × ' + small, picture: v.pic ? digitChart(v.num) : '',
          steps: [{ text: 'Find the value of each ' + v.d + '.', change: big + ' and ' + small, say: 'One ' + v.d + ' is in the ' + PLACE_NAME[v.p1] + '. One is in the ' + PLACE_NAME[v.p2] + '.' },
            { text: 'Count the places between them.', change: g + ' place' + (g > 1 ? 's' : ''), say: 'Each place to the left is 10 times greater.' },
            { text: 'Write how many times greater.', change: big + ' = ' + ans + ' × ' + small, say: big + ' is ' + ans + ' times ' + small + '.' }],
          mistake: (g === 1 ? '100' : K.fmt(Math.pow(10, g - 1))) + ' = counted the places wrong.'
        }, ansNum(ans), { ask: 'times' });
      }
      var val = digitValue(v.d, v.pl);
      return out({
        prompt: 'What is the value of the ' + v.d + ' in ' + v.num + '?', frame: 'The ' + v.d + ' is worth []', picture: v.pic ? digitChart(v.num) : '',
        steps: [{ text: 'Find the ' + v.d + ' in ' + v.num + '.', change: 'the ' + v.d, say: 'Point to the ' + v.d + '.' },
          { text: 'Say its place.', change: PLACE_NAME[v.pl], say: 'The ' + v.d + ' is in the ' + PLACE_NAME[v.pl] + ' place.' },
          { text: 'Write its value.', change: v.d + ' ' + PLACE_NAME[v.pl] + ' = ' + val, say: 'The ' + v.d + ' is worth ' + val + '.' }],
        mistake: v.pl === -1 ? dstr(v.d, 2) + ' = the wrong place.' : v.d + ' = wrote the digit, not its value.'
      }, ansNum(val), { ask: 'value' });
    }
  });
  function numOf(digs) {
    var ks = Object.keys(digs).map(Number).sort(function (a, b) { return b - a; }), w = '', f = '';
    ks.forEach(function (k) { if (k >= 0) w += digs[k]; else f += digs[k]; });
    return K.fmt(Number(w || '0')) + (f ? '.' + f : '');
  }

  // ================================================================ 30. decimals in tenths, hundredths, thousandths
  var UNITS = { 1: 'tenths', 2: 'hundredths', 3: 'thousandths' };
  var EXCH = [{ a: '1 one', u: 'tenths', ans: 10, pic: 'bar' }, { a: '1 tenth', u: 'hundredths', ans: 10, pic: 'grid10' }, { a: '1 one', u: 'hundredths', ans: 100, pic: 'grid100' },
    { a: '10 tenths', u: 'one', ans: 1, pic: 'bar' }, { a: '10 hundredths', u: 'tenth', ans: 1, pic: 'grid10' }, { a: '100 hundredths', u: 'one', ans: 1, pic: 'grid100' }];
  reg('fractions_dec_units', {
    label: 'Decimals in tenths, hundredths and thousandths', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 3, G5: 4 },
    tiers: function () {
      return [{ ex: 1, simple: 1 }, { u: 1, dp: 1, w: 0, pic: 1, simple: 1 }, { u: 1, dp: 1, w: 1, pic: 0, simple: 1 }, { u: 2, dp: 1, w: 0, pic: 1, simple: 1 },
        { u: 2, dp: 2, w: 0, pic: 0 }, { u: 3, dp: 2, w: 0, pic: 0 }, { ex: 1, grid: 1, simple: 1 }];
    },
    pick: function (r, t) {
      // the exchanges keep one picture: the tenths bar (tier 0) or the hundred square (the last tier)
      if (t.ex) { var ok = []; EXCH.forEach(function (e, i) { if ((e.pic === 'bar') !== !!t.grid) ok.push(i); }); return { ex: pick(r, ok) }; }
      for (var tries = 0; tries < 500; tries++) {
        var dp = t.u === 3 ? ri(r, 1, 3) : t.dp, D = Math.pow(10, dp), f = ri(r, 1, D - 1), w = t.w ? ri(r, 1, 9) : (t.u >= 2 && !t.pic && r() < 0.3 ? 1 : 0);
        if (f % 10 === 0 && dp > 1) continue;
        return { U: w * D + f, dp: dp, u: t.u, pic: t.pic, words: t.u === 2 && t.dp === 1 && f > 1 && r() < 0.5 };
      }
      throw new Error('dec_units');
    },
    build: function (v) {
      if (v.ex != null) {
        var e = EXCH[v.ex], pic = e.pic === 'bar' ? svgWrap(528, 128, barG('bar0', 4, 4, 520, 120, 10, fillsK(10, 10)), 'tenths bar')
          : svgWrap(236, 236, gridG('grid0', 4, 4, 10, 10, 22.8, e.pic === 'grid10' ? 10 : 100), 'hundred square');
        return out({
          prompt: 'Complete.', frame: e.a + ' = [] ' + e.u, picture: pic,
          steps: [{ text: 'Look at the picture.', change: e.pic === 'bar' ? '1 whole, 10 parts' : e.pic === 'grid10' ? '1 column = 1 tenth' : '1 whole square', say: 'Each small part is one ' + (e.pic === 'bar' ? 'tenth' : 'hundredth') + '.' },
            { text: 'Count the parts.', change: e.a + ' = ' + e.ans + ' ' + e.u, say: e.a + ' is ' + e.ans + ' ' + e.u + '.' }],
          mistake: e.ans === 1 ? '10 = copied the number.' : (e.ans === 10 ? '100' : '10') + ' = mixed up tenths and hundredths.'
        }, ansNum(e.ans), { ex: 1 });
      }
      var num = trim0(dstr(v.U, v.dp)), n = v.U * Math.pow(10, v.u - v.dp), unit = UNITS[v.u], ans = K.fmt(n);
      var left = v.words ? (v.U === 1 ? '1 tenth' : v.U + ' tenths') : num, steps = [];
      steps.push({ text: 'Know the exchange.', change: { 1: '1 one = 10 tenths', 2: '1 tenth = 10 hundredths', 3: '1 hundredth = 10 thousandths' }[v.u], say: 'Each place is worth 10 of the place on its right.' });
      if (v.dp < v.u) steps.push({ text: 'Fill the empty places with 0.', change: v.words ? v.U + ' tenths = ' + dstr(v.U, 1) : dstr(v.U * Math.pow(10, v.u - v.dp), v.u), say: 'Zeros fill the places up to the ' + unit + '.' });
      steps.push({ text: 'Read the digits as ' + unit + '.', change: left + ' = ' + ans + ' ' + unit, say: left + ' is ' + ans + ' ' + unit + '.' });
      var pic = '';
      if (v.pic) pic = v.u === 1 ? svgWrap(528, 128, barG('bar0', 4, 4, 520, 120, 10, fillsK(10, v.U)), 'tenths bar') : svgWrap(236, 236, gridG('grid0', 4, 4, 10, 10, 22.8, n), 'hundred square');
      return out({
        prompt: v.words ? 'Write ' + left + ' as ' + unit + '.' : 'Write ' + num + ' in ' + unit + '.', frame: left + ' = [] ' + unit, picture: pic, steps: steps,
        mistake: v.dp < v.u ? K.fmt(v.U) + ' = forgot the zeros in the empty places.' : (v.U >= Math.pow(10, v.dp) ? K.fmt(v.U % Math.pow(10, v.dp)) + ' = left out the ones.' : (Math.floor(v.U / 10) > 0 ? K.fmt(Math.floor(v.U / 10)) + ' = counted only the tenths.' : K.fmt(v.U * 10) + ' = one place too many.'))
      }, ansNum(ans), { u: v.u });
    }
  });

  // ================================================================ 31. missing numbers: × and ÷ by 10, 100, 1,000 with decimals
  reg('fractions_dec_missing', {
    label: 'Missing numbers: × and ÷ by 10, 100, 1,000', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 1, G5: 2 },
    tiers: function () {
      return [{ forms: ['factor'], ps: [1], simple: 1 }, { forms: ['factor', 'divisor'], ps: [2], simple: 1 }, { forms: ['factor', 'divisor'], ps: [3] },
        { forms: ['startdiv', 'startmul'], ps: [1], simple: 1 }, { forms: ['startdiv', 'startmul'], ps: [2, 3] }];
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 2000; tries++) {
        var form = pick(r, t.forms), p = pick(r, t.ps), D = ri(r, 1, 3), digits = K.randD(r, D);
        if (digits % 10 === 0) continue;
        var a = trim0(dstr(digits, ri(r, form === 'factor' || form === 'startdiv' ? 1 : 0, Math.min(2, D))));
        // factor, divisor: b is the result; startdiv, startmul: a is the given result and b the start number (the inverse)
        var mul = /mul|factor/.test(form), b = shiftStr(a, (form === 'factor' || form === 'divisor') === mul ? p : -p);
        if (dpOf(a) > 3 || dpOf(b) > 3 || units(a, 3) >= 1e8 || units(b, 3) >= 1e8) continue;
        return { form: form, p: p, a: a, b: b };
      }
      throw new Error('dec_missing');
    },
    build: function (v) {
      var f = K.fmt(Math.pow(10, v.p)), A = K.fmtDec(v.a), B = K.fmtDec(v.b), mul = /mul|factor/.test(v.form), op = mul ? '×' : '÷', frame, ans, steps;
      var dir = mul ? 'left' : 'right', pl = v.p + ' place' + (v.p > 1 ? 's' : '');
      if (v.form === 'factor' || v.form === 'divisor') {
        frame = A + ' ' + op + ' [] = ' + B; ans = f;
        steps = [{ text: 'Compare the digits.', change: A + ' and ' + B, say: 'The digits are the same. They moved.' },
          { text: 'Count the places the digits move.', change: pl + ' to the ' + dir, say: 'Each place is one ' + op + ' 10.' },
          { text: 'Write the missing number.', change: A + ' ' + op + ' ' + f + ' = ' + B, say: v.p + (v.p > 1 ? ' places is ' : ' place is ') + op + ' ' + f + '.' }];
      } else {
        // [] op f = a: the start number is found by the inverse
        frame = '[] ' + op + ' ' + f + ' = ' + A; ans = B;
        steps = [{ text: 'Undo ' + op + ' ' + f + ' with ' + (mul ? '÷' : '×') + ' ' + f + '.', change: A + ' ' + (mul ? '÷' : '×') + ' ' + f, say: 'Work backward from the answer.' },
          { text: 'Move the digits ' + pl + ' to the ' + (mul ? 'right.' : 'left.'), change: pl, say: 'The inverse moves the digits the other way.' },
          { text: 'Write the start number.', change: B + ' ' + op + ' ' + f + ' = ' + A, say: 'The start number is ' + B + '.' }];
      }
      var wrong = v.form === 'factor' || v.form === 'divisor' ? (v.p === 1 ? '100' : K.fmt(Math.pow(10, v.p - 1))) + ' = counted the places wrong.' : K.fmtDec(shiftStr(v.a, mul ? v.p : -v.p)) + ' = moved the wrong way.';
      return out({ prompt: v.form === 'factor' || v.form === 'divisor' ? 'Find the missing number.' : 'Find the start number.', frame: frame, steps: steps, mistake: wrong },
        ansNum(ans), { form: v.form });
    }
  });

  // ================================================================ 32. decimal sequences
  reg('fractions_dec_sequence', {
    label: 'Decimal sequences', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 3, G5: 3 },
    tiers: function () {
      return [{ dp: 1, s: [1, 1], sub: 0, cross: 0, n: 1, simple: 1 }, { dp: 1, s: [2, 5], sub: 0, cross: 1, n: 1, simple: 1 }, { dp: 1, s: [1, 9], sub: 1, n: 1 },
        { dp: 1, s: [1, 9], sub: 2, n: 2, simple: 1 }, { dp: 1, s: [2, 6], sub: 0, n: 2, mid: 1 }, { dp: 2, s: [1, 9], sub: 2, n: 2 }];
    },
    pick: function (r, t) {
      var D = Math.pow(10, t.dp);
      for (var tries = 0; tries < 3000; tries++) {
        var S = ri(r, t.s[0], t.s[1]), sub = t.sub === 2 ? r() < 0.5 : !!t.sub, len = t.mid ? 5 : 3 + t.n, U0 = ri(r, 1, (t.simple && t.n === 1 ? 10 : 20) * D), list = [];
        for (var i = 0; i < len; i++) list.push(U0 + (sub ? -S : S) * i);
        if (list.some(function (u) { return u <= 0 || u % D === 0 || (t.dp > 1 && u % 10 === 0); })) continue;
        var fl = list.map(function (u) { return Math.floor(u / D); }), crosses = fl[0] !== fl[len - 1];
        if (t.cross === 0 && crosses) continue;
        if (t.cross === 1 && Math.floor(list[len - 2] / D) === Math.floor(list[len - 1] / D)) continue;
        return { list: list, dp: t.dp, S: S, sub: sub, blanks: t.mid ? [1, 3] : t.n === 2 ? [len - 2, len - 1] : [len - 1] };
      }
      throw new Error('dec_sequence');
    },
    build: function (v) {
      var D = Math.pow(10, v.dp), str = function (u) { return trim0(dstr(u, v.dp)); }, st = str(v.S), sign = v.sub ? '−' : '+';
      var terms = v.list.map(function (u, i) { return v.blanks.indexOf(i) >= 0 ? '[]' : str(u); }), ans = v.blanks.map(function (i) { return str(v.list[i]); });
      var steps = [{ text: 'Find the rule.', change: (v.sub ? 'subtract ' : 'add ') + st, say: 'What changes each time? We ' + (v.sub ? 'subtract ' : 'add ') + st + '.' }];
      v.blanks.forEach(function (i, j) {
        steps.push({ text: j === 0 ? (v.blanks[0] === 1 ? 'Use the rule on the first term.' : 'Use the rule on the last term.') : (v.blanks[0] === 1 ? 'Use the rule again after the gap.' : 'Use the rule again.'),
          change: str(v.list[i - 1]) + ' ' + sign + ' ' + st + ' = ' + str(v.list[i]), say: str(v.list[i - 1]) + ' ' + (v.sub ? 'minus ' : 'plus ') + st + ' is ' + str(v.list[i]) + '.' });
      });
      var last = v.list[v.blanks[0] - 1], f = last % D + v.S, wrong;
      if (!v.sub && f >= D) wrong = Math.floor(last / D) + '.' + f + ' = did not exchange to the next place.';
      else wrong = str(v.sub ? last + v.S : last - v.S) + ' = used the rule the wrong way.';
      return {
        prompt: v.blanks[0] === 1 ? 'Find the missing terms.' : v.blanks.length === 2 ? 'Find the next 2 terms.' : 'Find the next term.', frame: terms.join(',  '),
        ans: ans, join: ', ', steps: steps, mistake: wrong, meta: { format: 'number', join: ',', answerText: ans.join(', ') }
      };
    }
  });

  // ================================================================ 32b. two-part: find the rule AND the next term (one picture)
  // Tim, 4 Dec (Practice engine 3, "the same idea for other two-part problems"): one card, one picture. The terms sit in
  // boxes in a row with a hop between each; the last hop (to the next term) carries the rule box ("+ []" or "− []"), and
  // the next term's box is where that hop lands. Both boxes are in the picture (<foreignObject data-slot="i">, meta.slots).
  var RULE_ADD = '#2E7D32', RULE_SUB = '#C62828';
  // the arrowhead of a jump drawn M x1 y1 Q cx cy x2 y2, sw wide: its tip `over` past the end of the curve, pointing the way the
  // curve comes in (the same head as lessons/_kit/jump_heads.py)
  function jumpHead(x1, y1, cx, cy, x2, y2, sw, over) {
    var L = Math.min(Math.max(Math.min(4.2 * sw, 9 + 2.2 * sw), 9), Math.max(Math.abs(x2 - x1) * .45, 5)), t = 1, dx = 0, dy = 0, d = 0;
    while (t > .02 && d < L) { t -= .02; var u = 1 - t; dx = x2 - (u * u * x1 + 2 * t * u * cx + t * t * x2); dy = y2 - (u * u * y1 + 2 * t * u * cy + t * t * y2); d = Math.sqrt(dx * dx + dy * dy); }
    dx /= d || 1; dy /= d || 1; var x = x2 + dx * over, y = y2 + dy * over, p = function (k) { return (x - dx * L + dy * L * k).toFixed(1) + ',' + (y - dy * L - dx * L * k).toFixed(1); };
    return x.toFixed(1) + ',' + y.toFixed(1) + ' ' + p(.5) + ' ' + p(-.5);
  }
  function ruleLine(terms, sub) {
    var n = terms.length + 1, long = Math.max.apply(null, terms.map(function (s) { return String(s).length; }));
    // long terms (5 characters) close the gaps a little, so the picture stays under about 660 wide (a practice page prints it)
    var cw = Math.max(100, long * 20 + 28), nw = cw + 44, g = long >= 5 ? 30 : 48, x0 = 8, top = 124, ch = 72, H = top + ch + 8;
    var cx = function (i) { return x0 + i * (cw + g) + cw / 2; }, s = '', W = cx(n - 1) + nw / 2 + x0; // the next term's box is wider, centered on its place
    var hop = function (i, c, w, name) {
      var a = cx(i) + 14, b = cx(i + 1) - 14, y = top - 2;
      return '<g data-part="' + name + '" data-from="' + f2(cx(i)) + '" data-to="' + f2(cx(i + 1)) + '"><path d="M' + f2(a) + ',' + y + ' Q' + f2((a + b) / 2) + ',' + (y - 62) + ' ' + f2(b) + ',' + (y - 4) + '" fill="none" stroke="' + c + '" stroke-width="' + w + '"/>' +
        '<polygon points="' + jumpHead(a, y, (a + b) / 2, y - 62, b, y - 4, w, 4) + '" fill="' + c + '"/></g>';
    };
    terms.forEach(function (t, i) {
      s += '<g data-part="term' + i + '"><rect x="' + f2(cx(i) - cw / 2) + '" y="' + top + '" width="' + cw + '" height="' + ch + '" rx="8" fill="#fff" stroke="' + INK + '" stroke-width="3"/>' +
        decTxt(cx(i), top + ch / 2 + 12, t, 34) + '</g>';
      if (i < terms.length - 1) s += hop(i, '#777', 3, 'hop' + i);
    });
    var c = sub ? RULE_SUB : RULE_ADD, last = terms.length - 1, mid = (cx(last) + cx(last + 1)) / 2;
    s += hop(last, c, 4.5, 'hoprule');
    s += '<g data-part="sign">' + txt(mid - 86, 62, sub ? '−' : '+', 40, ' fill="' + c + '"') + '</g>';
    s += '<foreignObject data-slot="0" x="' + f2(mid - 66) + '" y="18" width="132" height="62"></foreignObject>';
    s += '<rect data-part="nextcell" x="' + f2(cx(last + 1) - nw / 2) + '" y="' + top + '" width="' + nw + '" height="' + ch + '" rx="8" fill="#fff" stroke="' + INK + '" stroke-width="2" stroke-dasharray="7 6"/>';
    s += '<foreignObject data-slot="1" x="' + f2(cx(last + 1) - nw / 2 + 2) + '" y="' + (top + 2) + '" width="' + (nw - 4) + '" height="' + (ch - 4) + '"></foreignObject>';
    return svgWrap(W, H, s, 'sequence with the rule jump');
  }
  reg('fractions_dec_rule', {
    label: 'Find the rule and the next term (one picture)', grades: ['G3', 'G4', 'G5'], defaults: { G3: 0, G4: 1, G5: 3 },
    tiers: function () {
      return [{ dp: 1, s: [1, 1], sub: 0, cross: 0 }, { dp: 1, s: [2, 5], sub: 0, cross: 1 }, { dp: 1, s: [1, 9], sub: 1 },
        { dp: 2, s: [1, 9], sub: 2 }, { dp: 2, s: [11, 19], sub: 2 }];
    },
    pick: function (r, t) {
      var D = Math.pow(10, t.dp);
      for (var tries = 0; tries < 3000; tries++) {
        var S = ri(r, t.s[0], t.s[1]), sub = t.sub === 2 ? r() < 0.5 : !!t.sub, U0 = ri(r, 1, 20 * D), list = [];
        for (var i = 0; i < 4; i++) list.push(U0 + (sub ? -S : S) * i);
        if (list.some(function (u) { return u <= 0 || u % D === 0 || (t.dp > 1 && u % 10 === 0); })) continue;
        var crosses = Math.floor(list[0] / D) !== Math.floor(list[3] / D);
        if (t.cross === 0 && crosses) continue;
        if (t.cross === 1 && Math.floor(list[2] / D) === Math.floor(list[3] / D)) continue;
        var st = trim0(dstr(S, t.dp));
        if (list.some(function (u) { return trim0(dstr(u, t.dp)) === st; })) continue; // the rule is never one of the terms
        return { list: list, dp: t.dp, S: S, sub: sub };
      }
      throw new Error('dec_rule');
    },
    build: function (v) {
      var str = function (u) { return trim0(dstr(u, v.dp)); }, st = str(v.S), sign = v.sub ? '−' : '+', word = v.sub ? 'subtract ' : 'add ';
      var L = v.list, shown = L.slice(0, 3).map(str), next = str(L[3]);
      var D = Math.pow(10, v.dp), f = L[2] % D + v.S, wrong;
      if (!v.sub && f >= D) wrong = Math.floor(L[2] / D) + '.' + f + ' = did not exchange to the next place.';
      else wrong = str(v.sub ? L[2] + v.S : L[2] - v.S) + ' = used the rule the wrong way.';
      return {
        prompt: 'Find the rule. Find the next term.', frame: '', picture: ruleLine(shown, v.sub),
        ans: [st, next], join: '; ',
        steps: [
          { text: 'Find the step from one term to the next.', change: shown[0] + ' ' + sign + ' ' + st + ' = ' + shown[1], say: 'What changes each time? We ' + word + st + '.' },
          { text: 'Check the rule works every time.', change: shown[1] + ' ' + sign + ' ' + st + ' = ' + shown[2], say: 'The rule is ' + word + st + '.' },
          { text: 'Use the rule on the last term.', change: shown[2] + ' ' + sign + ' ' + st + ' = ' + next, say: shown[2] + (v.sub ? ' minus ' : ' plus ') + st + ' is ' + next + '.' }],
        mistake: wrong,
        meta: { format: 'number', slots: 2, answerText: word + st + '; ' + next }
      };
    }
  });

  // ================================================================ 33. decompose a fraction (a sum)
  reg('fractions_decompose', {
    label: 'Decompose a fraction', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 1, G5: 2 },
    tiers: function () { return [{ mix: 0, n: 2, pic: 1, simple: 1 }, { mix: 0, n: 2, pic: 0, simple: 1 }, { mix: 0, n: 3, pic: 0 }, { mix: 1, n: 2, pic: 0 }, { mix: 2, n: 2, pic: 0 }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 1000; tries++) {
        var d = ri(r, t.pic ? 4 : 5, t.pic ? 8 : 12);
        if (t.mix) { var W = ri(r, t.mix === 2 ? 2 : 1, t.mix === 2 ? 5 : 3), n = ri(r, 1, d - 1); if (t.mix === 1 && d > 8) continue; return { d: d, W: W, n: n, mix: t.mix }; }
        var N = ri(r, t.n + 1, d - 1), parts = [], left = N;
        for (var i = 0; i < t.n - 1; i++) { var k = ri(r, 1, left - (t.n - 1 - i)); parts.push(k); left -= k; }
        parts.push(left);
        if (parts.some(function (k) { return k < 1; })) continue;
        return { d: d, N: N, parts: parts, miss: t.pic ? 1 : ri(r, 0, t.n - 1), pic: t.pic, mix: 0 };
      }
      throw new Error('decompose');
    },
    build: function (v) {
      var d = v.d, steps, frame, ans, mist, pic = '';
      if (v.mix === 1) {
        var M1 = M(v.W, v.n, d); ans = v.W * d; frame = M1 + ' = []/' + d + ' + ' + F(v.n, d);
        steps = [{ text: '1 whole is ' + F(d, d) + '.', change: '1 = ' + F(d, d), say: d + ' ' + denWord(d) + ' make 1 whole.' },
          { text: 'Change the wholes to ' + denWord(d) + '.', change: v.W + ' × ' + d + ' = ' + ans, say: v.W + ' wholes are ' + ans + ' ' + denWord(d) + '.' },
          { text: 'Write the sum.', change: M1 + ' = ' + F(ans, d) + ' + ' + F(v.n, d), say: M1 + ' is ' + F(ans, d) + ' plus ' + F(v.n, d) + '.' }];
        mist = v.W + ' = wrote the wholes, not the ' + denWord(d) + '.';
      } else if (v.mix === 2) {
        var M2 = M(v.W, v.n, d); ans = d + v.n; frame = M2 + ' = ' + (v.W - 1) + ' + []/' + d;
        steps = [{ text: 'Keep ' + (v.W - 1) + ' wholes. Break 1 whole.', change: '1 = ' + F(d, d), say: 'One whole is ' + d + ' ' + denWord(d) + '.' },
          { text: 'Add the ' + denWord(d) + '.', change: d + ' + ' + v.n + ' = ' + ans, say: d + ' ' + denWord(d) + ' and ' + v.n + ' more.' },
          { text: 'Write the sum.', change: M2 + ' = ' + (v.W - 1) + ' + ' + F(ans, d), say: M2 + ' is ' + (v.W - 1) + ' plus ' + F(ans, d) + '.' }];
        mist = v.n + ' = forgot to break a whole.';
      } else {
        ans = v.parts[v.miss];
        var known = v.N - ans, terms = v.parts.map(function (k, i) { return i === v.miss ? '[]/' + d : F(k, d); });
        frame = F(v.N, d) + ' = ' + terms.join(' + ');
        steps = [{ text: 'The denominators stay the same.', change: 'all in ' + denWord(d), say: 'We add ' + denWord(d) + '. Only the numerators change.' },
          { text: 'Find the missing numerator.', change: v.N + ' − ' + known + ' = ' + ans, say: v.N + ' ' + denWord(d) + ' take away ' + known + ' is ' + ans + '.' },
          { text: 'Write the sum.', change: F(v.N, d) + ' = ' + v.parts.map(function (k) { return F(k, d); }).join(' + '), say: 'The parts add to ' + F(v.N, d) + '.' }];
        mist = (v.N + known) + ' = added, not found the missing part.';
        if (v.pic) { var fills = fillsK(d, v.parts[0]); for (var i = v.parts[0]; i < v.N; i++) fills[i] = ORNG; pic = svgWrap(488, 148, barG('bar0', 4, 4, 480, 140, d, fills), 'fraction bar'); }
      }
      return out({ prompt: v.pic ? 'Use the bar. Complete the sum.' : 'Complete the sum.', frame: frame, picture: pic, steps: steps, mistake: mist },
        { ans: [String(ans)], format: 'number', leak: 'joined', text: F(ans, d) }, { mix: v.mix });
    }
  });

  // ================================================================ 34. make 1 whole with fractions
  function unitWords(k, d) { var w = denWord(d); return k === 1 ? { 2: 'half', 3: 'third', 4: 'fourth' }[d] || w.replace(/s$/, '') : w; }
  reg('fractions_make_whole', {
    label: 'Make 1 whole with fractions', grades: ['G2', 'G3', 'G4'], defaults: { G2: 1, G3: 2, G4: 3 },
    tiers: function () {
      return [{ kind: 'all', pic: 1, simple: 1 }, { kind: 'words', pic: 1, simple: 1 }, { kind: 'frac', pic: 1, n: 2, simple: 1 }, { kind: 'frac', pic: 0, n: 2 }, { kind: 'frac', pic: 0, n: 3 }, { kind: 'frac', pic: 0, n: 2, hund: 1 }];
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 1000; tries++) {
        if (t.kind === 'all') return { kind: 'all', d: ri(r, 2, 8) };
        if (t.kind === 'words') { var dw = ri(r, 2, 6); return { kind: 'words', d: dw, k: ri(r, 1, dw - 1) }; }
        var d = t.hund ? 100 : ri(r, t.pic ? 3 : 5, t.pic ? 8 : 12), parts = [], left = d;
        for (var i = 0; i < t.n - 1; i++) { var k = ri(r, 1, left - (t.n - 1 - i)); parts.push(k); left -= k; }
        parts.push(left);
        if (t.hund && (parts[0] % 10 === 0 && r() < 0.5)) continue;
        return { kind: 'frac', d: d, parts: parts, miss: t.pic ? 1 : ri(r, 0, t.n - 1), pic: t.pic, front: !t.pic && r() < 0.5 };
      }
      throw new Error('make_whole');
    },
    build: function (v) {
      var d = v.d;
      if (v.kind === 'all') {
        return out({
          prompt: 'All the parts are shaded. Complete.', frame: '[] ' + denWord(d) + ' = one whole', picture: bars(d, d, 1, 480, 140),
          steps: [{ text: 'Count the equal parts.', change: d + ' parts', say: 'The whole has ' + d + ' equal parts: ' + denWord(d) + '.' },
            { text: 'All the parts make 1 whole.', change: d + ' ' + denWord(d) + ' = 1 whole', say: d + ' ' + denWord(d) + ' make 1 whole.' }],
          mistake: (d - 1) + ' = counted the lines, not the parts.'
        }, ansNum(d), { kind: 'all' });
      }
      if (v.kind === 'words') {
        var a = d - v.k;
        return out({
          prompt: 'Complete to make one whole.', frame: v.k + ' ' + unitWords(v.k, d) + ' + [] more = one whole', picture: bars(d, v.k, 1, 480, 140),
          steps: [{ text: '1 whole has ' + d + ' ' + denWord(d) + '.', change: d + ' ' + denWord(d), say: 'Count all the parts.' },
            { text: 'Count the parts that are not shaded.', change: d + ' − ' + v.k + ' = ' + a, say: a + ' more ' + unitWords(a, d) + ' make 1 whole.' }],
          mistake: d + ' = wrote all the parts.'
        }, ansNum(a), { kind: 'words' });
      }
      var ans = v.parts[v.miss], known = d - ans, terms = v.parts.map(function (k, i) { return i === v.miss ? '[]/' + d : F(k, d); }).join(' + ');
      var full = v.parts.map(function (k) { return F(k, d); }).join(' + '), pic = '';
      if (v.pic) pic = bars(d, v.parts[0], 1, 480, 140);
      var wrong;
      if (d === 100) { var t = Math.floor(known / 10), o = known % 10, m = String(10 - t) + (o ? String(10 - o) : '0'); wrong = +m !== ans ? +m + ' = made 10 in every place.' : known + ' = copied the part.'; }
      else wrong = (d + known) + ' = added the numbers, not found the missing part.';
      return out({
        prompt: v.pic ? 'Use the bar. Complete to make 1.' : 'Complete to make 1.', frame: v.front ? '1 = ' + terms : terms + ' = 1', picture: pic,
        steps: [{ text: '1 whole is ' + F(d, d) + '.', change: '1 = ' + F(d, d), say: d + ' ' + denWord(d) + ' make 1 whole.' },
          { text: 'Find the missing part.', change: d + ' − ' + known + ' = ' + ans, say: 'We need ' + ans + ' more ' + denWord(d) + '.' },
          { text: 'Write the fraction.', change: full + ' = 1', say: full + ' make 1 whole.' }],
        mistake: wrong
      }, { ans: [String(ans)], format: 'number', leak: 'joined', text: F(ans, d) }, { kind: 'frac' });
    }
  });

  // ================================================================ 35. decimal part-whole models (partition flexibly)
  function pwModel(whole, parts) {
    // the whole in a circle on top, the parts in circles under it, joined by lines; '?' marks the missing number
    var n = parts.length, W = n === 2 ? 380 : 480, r = 62, top = 4 + r, by = 2 * r + 110, s = '';
    var xs = parts.map(function (p, i) { return n === 2 ? (i ? W - r - 10 : r + 10) : r + 6 + i * (W - 2 * r - 12) / 2; });
    xs.forEach(function (x) { s += '<line x1="' + W / 2 + '" y1="' + (top + r) + '" x2="' + f2(x) + '" y2="' + (by - r) + '" stroke="' + INK + '" stroke-width="3"/>'; });
    function circ(name, cx, cy, val) {
      return '<g data-part="' + name + '"><circle cx="' + f2(cx) + '" cy="' + cy + '" r="' + r + '" fill="' + (val === '?' ? '#fff' : '#eef6fc') + '" stroke="' + INK + '" stroke-width="3"/>' +
        (val === '?' ? txt(cx, cy + 14, '?', 42) : decTxt(cx, cy + 13, val, String(val).length > 4 ? 30 : 36)) + '</g>';
    }
    s += circ('whole', W / 2, top, whole);
    xs.forEach(function (x, i) { s += circ('part' + i, x, by, parts[i]); });
    return '<g data-part="pw">' + s + '</g>';
  }
  reg('fractions_dec_partwhole', {
    label: 'Decimal part-whole models', grades: ['G3', 'G4'], defaults: { G3: 2, G4: 3 },
    tiers: function () { return [{ n: 2, flex: 0, pic: 'grid', simple: 1 }, { n: 2, flex: 1, pic: 'grid', simple: 1 }, { n: 2, flex: 1, pic: 'pw', simple: 1 }, { n: 2, flex: 1, pic: '' }, { n: 3, flex: 1, pic: '' }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 1000; tries++) {
        var w = t.n === 3 ? ri(r, 1, 9) : 0, a = ri(r, t.flex ? 2 : 1, 9), b = ri(r, 1, 9), parts;
        if (!t.flex) parts = [a * 10, b];
        else { var t1 = ri(r, t.n === 3 ? 0 : 1, a - 1); parts = t.n === 3 ? [w * 100 + t1 * 10, (a - t1) * 10, b] : [t1 * 10, (a - t1) * 10 + b]; }
        var miss = t.pic === 'grid' ? 1 : ri(r, 0, t.n - 1);
        return { U: w * 100 + a * 10 + b, parts: parts, miss: miss, pic: t.pic, front: !t.pic && r() < 0.5 };
      }
      throw new Error('dec_partwhole');
    },
    build: function (v) {
      var str = function (u) { return trim0(dstr(u, 2)); }, W = str(v.U), ansU = v.parts[v.miss], ans = str(ansU), known = v.U - ansU;
      var shown = v.parts.map(function (u, i) { return i === v.miss ? '[]' : str(u); }), sum = shown.join(' + ');
      var pic = '';
      if (v.pic) {
        var pw = pwModel(W, v.parts.map(function (u, i) { return i === v.miss ? '?' : str(u); }));
        if (v.pic === 'grid') {
          var g = '<g data-part="grid0">';
          for (var j = 0; j < 10; j++) for (var i = 0; i < 10; i++) { var idx = j * 10 + i; g += '<rect x="' + f2(76 + j * 22.8) + '" y="' + f2(314 + i * 22.8) + '" width="22.8" height="22.8" fill="' + (idx < v.parts[0] ? BLUE : idx < v.U ? ORNG : '#fff') + '" stroke="' + INK + '" stroke-width="1"/>'; }
          g += '<rect x="76" y="314" width="228" height="228" fill="none" stroke="' + INK + '" stroke-width="2.5"/></g>';
          pic = svgWrap(380, 546, pw + g, 'part-whole model and hundred square');
        } else pic = svgWrap(v.parts.length === 2 ? 380 : 480, 300, pw, 'part-whole model');
      }
      var wrong;
      if (/\.[1-9]\d$/.test(ans)) wrong = trim0(ans.slice(0, -1)) + ' = forgot the hundredths.';
      else if (/^0\.0\d$/.test(ans)) wrong = '0.' + ans.slice(-1) + ' = the wrong place.';
      else if (/^0\.\d$/.test(ans)) wrong = '0.0' + ans.slice(-1) + ' = the wrong place.';
      else wrong = str(v.U + known) + ' = added, not subtracted.';
      return out({
        prompt: v.pic ? 'Complete the part-whole model.' : 'Find the missing number.', frame: v.front ? sum + ' = ' + W : W + ' = ' + sum, picture: pic,
        steps: [{ text: 'Think in hundredths.', change: W + ' = ' + v.U + ' hundredths', say: 'The whole is ' + W + '. The parts add up to the whole.' },
          { text: 'Take away the known part' + (v.parts.length > 2 ? 's.' : '.'), change: v.U + ' − ' + known + ' = ' + ansU + ' hundredths', say: 'Whole take away the part gives the other part.' },
          { text: 'Write the missing part.', change: W + ' = ' + v.parts.map(str).join(' + '), say: 'The missing part is ' + ans + '.' }],
        mistake: wrong
      }, ansNum(ans), { n: v.parts.length });
    }
  });

  // ================================================================ 36. fractions as division (G5)
  function piesEach(d, n, r) {
    var s = '', gap = 26, cols = n <= 2 ? n : 2, rows = Math.ceil(n / cols);
    for (var i = 0; i < n; i++) s += pieG('pie' + i, 4 + r + (i % cols) * (2 * r + gap), 4 + r + Math.floor(i / cols) * (2 * r + gap), r, d, 1);
    return svgWrap(8 + cols * 2 * r + (cols - 1) * gap, 8 + rows * 2 * r + (rows - 1) * gap, s, 'fraction circles');
  }
  reg('fractions_as_division', {
    label: 'Fractions as division', grades: ['G5'], defaults: { G5: 2 },
    tiers: function () { return [{ form: 'share', pic: 1, simple: 1 }, { form: 'share', pic: 0, simple: 1 }, { form: 'todiv', simple: 1 }, { form: 'big' }, { form: 'dec' }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 1000; tries++) {
        var a, b;
        if (t.form === 'dec') { b = pick(r, [2, 4, 5, 8, 20, 25]); a = ri(r, 1, b - 1); }
        else if (t.form === 'big') { b = ri(r, 2, 9); a = ri(r, b + 1, 6 * b); if (a % b === 0) continue; }
        else { b = ri(r, 3, t.pic ? 6 : 12); a = ri(r, t.pic ? 2 : 1, Math.min(b - 1, t.pic ? 4 : 11)); }
        if (gcd(a, b) !== 1) continue;
        return { form: t.form, a: a, b: b, pic: t.pic, ctx: ri(r, 1, 1e9) };
      }
      throw new Error('as_division');
    },
    build: function (v, P) {
      var a = v.a, b = v.b, x = a + ' ÷ ' + b;
      if (v.form === 'todiv') {
        return out({
          prompt: 'Write ' + F(a, b) + ' as a division.', frame: F(a, b) + ' = [] ÷ []',
          steps: [{ text: 'The fraction bar means divide.', change: 'bar means ÷', say: 'A fraction is a division.' },
            { text: 'Numerator ÷ denominator.', change: F(a, b) + ' = ' + x, say: F(a, b) + ' is ' + a + ' divided by ' + b + '.' }],
          mistake: b + ' ÷ ' + a + ' = the numbers swapped.'
        }, { ans: [String(a), String(b)], format: 'number', leak: 'joined', text: x }, { form: 'todiv', join: '÷' });
      }
      if (v.form === 'big') {
        var w = Math.floor(a / b), rr = a % b, mx = M(w, rr, b);
        return out({
          prompt: 'Find ' + x + '. Write the answer as a mixed number.', frame: x + ' = []',
          steps: [{ text: 'Divide.', change: x + ' = ' + w + ' r ' + rr, say: b + ' goes into ' + a + ' ' + w + ' times. ' + rr + ' is left.' },
            { text: 'Share the remainder too.', change: rr + ' ÷ ' + b + ' = ' + F(rr, b), say: 'The ' + rr + ' left over is shared into ' + b + ' parts.' },
            { text: 'Write the mixed number.', change: x + ' = ' + mx, say: x + ' is ' + mx + '.' }],
          mistake: w + ' = left out the remainder.'
        }, ansMixed(w, rr, b), { form: 'big' });
      }
      if (v.form === 'dec') {
        var dp = b === 2 || b === 5 ? 1 : b === 8 ? 3 : 2, dec = trim0(dstr(a * Math.pow(10, dp) / b, dp));
        return out({
          prompt: 'Use short division. Find the decimal.', frame: F(a, b) + ' = ' + x + ' = []',
          steps: [{ text: 'Write it as a division.', change: F(a, b) + ' = ' + x, say: 'Numerator divided by denominator.' },
            { text: 'Exchange the ones for tenths. Keep dividing.', change: a + '.000 ÷ ' + b, say: b + ' does not go into ' + a + '. Write 0 and a decimal point.' },
            { text: 'Write the decimal.', change: F(a, b) + ' = ' + dec, say: F(a, b) + ' is ' + dec + '.' }],
          mistake: '0.' + a + b + ' = wrote the numbers after the point.'
        }, ansNum(dec), { form: 'dec' });
      }
      var r0 = mulberry(v.ctx || 1);
      return out({
        prompt: 'Find ' + x + '. Write a fraction.', frame: x + ' = []', picture: v.pic ? piesEach(b, a, a > 2 ? 78 : 90) : '',
        story: story(P, r0, '{name} shares ' + a + (a === 1 ? ' pizza' : ' pizzas') + ' between ' + b + ' children.'),
        steps: [{ text: 'Cut each whole into ' + b + ' equal parts.', change: denWord(b), say: 'There are ' + b + ' people, so cut each whole into ' + denWord(b) + '.' },
          { text: 'Each person gets 1 part of each whole.', change: a + ' × ' + F(1, b), say: 'One part from each of the ' + a + ' wholes.' },
          { text: 'Write the fraction.', change: x + ' = ' + F(a, b), say: x + ' is ' + F(a, b) + '.' }],
        mistake: F(b, a) + ' = divided the wrong way.'
      }, ansFrac(a, b), { form: 'share' });
    }
  });

  // ================================================================ 37. divide by a decimal (G5)
  function groupBars(w, k) {
    // w wholes of 10 tenths; the tenths are colored in groups of k (blue, orange, blue ...)
    var s = '', bh = w === 1 ? 120 : 90;
    for (var b = 0; b < w; b++) {
      var fills = []; for (var i = 0; i < 10; i++) fills.push(Math.floor((b * 10 + i) / k) % 2 ? ORNG : BLUE);
      s += barG('bar' + b, 4, 4 + b * (bh + 16), 520, bh, 10, fills);
    }
    return svgWrap(528, w * (bh + 16) - 8, s, 'tenths bars in groups');
  }
  reg('fractions_dec_div_dec', {
    label: 'Divide by a decimal', grades: ['G5'], defaults: { G5: 2 },
    tiers: function () { return [{ kind: 0, pic: 1, simple: 1 }, { kind: 0, pic: 0, simple: 1 }, { kind: 1, pic: 0 }, { kind: 2, pic: 0 }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 2000; tries++) {
        var k = ri(r, 2, 9), A, dp = t.kind === 2 ? 2 : 1, q;
        if (t.kind === 0) { var w = ri(r, 1, t.pic ? 2 : 9); A = 10 * w; if (A % k) continue; q = A / k; if (t.pic && q > 10) continue; }
        else { q = ri(r, 2, 12); A = q * k; if (A % 10 === 0 || A < 11 || A > 99) continue; }
        return { A: A, k: k, dp: dp, pic: t.pic, kind: t.kind };
      }
      throw new Error('dec_div_dec');
    },
    build: function (v) {
      var a = trim0(dstr(v.A, v.dp)), b = dstr(v.k, v.dp), q = v.A / v.k, unit = v.dp === 1 ? 'tenths' : 'hundredths', x = a + ' ÷ ' + b;
      return out({
        prompt: v.kind === 0 ? 'How many ' + b + 's are in ' + a + '?' : 'Find ' + x + '.', frame: x + ' = []', picture: v.pic ? groupBars(v.A / 10, v.k) : '',
        steps: [{ text: 'Think in ' + unit + '.', change: a + ' = ' + v.A + ' ' + unit + ', ' + b + ' = ' + v.k + ' ' + unit, say: 'Make both numbers ' + unit + '. Then they are whole numbers.' },
          { text: 'Divide the ' + unit + '.', change: v.A + ' ÷ ' + v.k + ' = ' + q, say: 'How many groups of ' + v.k + ' in ' + v.A + '?' },
          { text: 'Write the answer.', change: x + ' = ' + q, say: 'There are ' + q + ' groups of ' + b + ' in ' + a + '.' }],
        mistake: trim0(dstr(q, v.dp)) + ' = divided by ' + v.k + ', not by ' + b + '.'
      }, ansNum(String(q)), { kind: v.kind });
    }
  });

  // ================================================================ 39. write the point two ways (double number line)
  // G5 Equivalent fractions on a number line: "Write the point two ways." Two lines from 0 to 1, A and B, one cut into
  // d parts and the other into f × d parts; an orange dot sits at the same place on both. Answer: the point on A, then on B.
  function twoLines(dA, dB, atA) {
    var L = 70, W = 470, Wl = W - L - 30, y0 = 50, gap = 120, s = '';
    [[dA, atA, 'A'], [dB, atA * dB / dA, 'B']].forEach(function (ln, j) {
      var d = ln[0], y = y0 + j * gap, u = Wl / d, name = j ? 'lineB' : 'lineA';
      s += '<g data-part="' + name + '" data-d="' + d + '">' + txt(28, y + 13, ln[2], 36, ' fill="#1F4E8C" data-letter="1"') +
        '<line x1="' + L + '" y1="' + y + '" x2="' + f2(L + Wl) + '" y2="' + y + '" stroke="' + INK + '" stroke-width="3"/>';
      for (var i = 0; i <= d; i++) {
        var x = L + i * u, big = i === 0 || i === d;
        s += '<line data-tick="1" x1="' + f2(x) + '" y1="' + (y - (big ? 16 : 11)) + '" x2="' + f2(x) + '" y2="' + (y + (big ? 16 : 11)) + '" stroke="' + INK + '" stroke-width="' + (big ? 3 : 2.2) + '"/>';
      }
      s += txt(L, y + 52, '0', 32) + txt(L + Wl, y + 52, '1', 32);
      s += '<circle data-dot="1" cx="' + f2(L + ln[1] * u) + '" cy="' + y + '" r="10" fill="' + ORNG + '" stroke="' + INK + '" stroke-width="1.5"/></g>';
    });
    return svgWrap(W, y0 + gap + 62, s, 'two number lines');
  }
  // ================================================================ complete the number line (missing labels)
  // A number line counting in tenths (or hundredths), or in fractions (fifths, tenths ...): some labels are missing and
  // carry a letter in a box (A, B, C, left to right). The student writes A, B, C. params.kind 'dec' or 'frac'.
  function fillLine(n, labelOf, missing) {
    var L = 44, W = n > 10 ? 680 : 600, u = (W - 2 * L) / n, y = 70, bw = Math.min(42, Math.floor(u - 6)), s = '<g data-part="line"><line x1="' + (L - 14) + '" y1="' + y + '" x2="' + f2(W - L + 14) + '" y2="' + y + '" stroke="' + INK + '" stroke-width="3"/>';
    for (var i = 0; i <= n; i++) {
      var x = L + i * u, mi = missing.indexOf(i);
      s += '<line data-tick="1" x1="' + f2(x) + '" y1="' + (y - 13) + '" x2="' + f2(x) + '" y2="' + (y + 13) + '" stroke="' + INK + '" stroke-width="2.6"/>';
      if (mi >= 0) s += '<g data-part="blank"><rect x="' + f2(x - bw / 2) + '" y="' + (y + 22) + '" width="' + bw + '" height="42" fill="#fff" stroke="#1F4E8C" stroke-width="2.5" stroke-dasharray="5 4"/>' + txt(x, y + 52, 'ABCD'.charAt(mi), 24, ' fill="#1F4E8C" data-letter="1"') + '</g>';
      else s += labelOf(i, x, y);
    }
    return svgWrap(W, 150, s + '</g>', 'number line');
  }
  reg('fractions_line_fill', {
    label: 'Complete the number line', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 2, G5: 2 },
    tiers: function (P) {
      if (P.kind === 'frac') return [{ ds: [4, 5], w: 1, m: 2, simple: 1 }, { ds: [6, 8, 10], w: 1, m: 3, simple: 1 }, { ds: [3, 4, 5], w: 2, m: 2 }, { ds: [6], w: 2, m: 3 }];
      return [{ dp: 1, from: 'zero', m: 2, simple: 1 }, { dp: 1, from: 'zero', m: 3, simple: 1 }, { dp: 1, from: 'whole', m: 3 }, { dp: 1, from: 'half', m: 3 }, { dp: 2, from: 'tenth', m: 3 }];
    },
    pick: function (r, t, P) {
      var n, miss = [], i, cand = [];
      if (P.kind === 'frac') {
        var d = pick(r, t.ds); if (P.d && t.ds.indexOf(P.d) >= 0) d = P.d;  // the lesson's own denominator when the tier has it
        n = d * t.w;
        for (i = 1; i < n; i++) if (i % d) cand.push(i);
        miss = shuffle(r, cand).slice(0, Math.min(t.m, cand.length - 1)).sort(function (a, b) { return a - b; });
        return { kind: 'frac', d: d, n: n, miss: miss };
      }
      var start = t.from === 'zero' ? 0 : t.from === 'whole' ? ri(r, 1, 9) * 10 : t.from === 'half' ? ri(r, 0, 8) * 10 + 5 : ri(r, 1, 89) * 10;
      if (t.dp === 2 && start % 100 === 0) start += 10;
      for (i = 1; i < 10; i++) cand.push(i);
      miss = shuffle(r, cand).slice(0, t.m);
      if (t.from === 'half' && miss.indexOf(5) < 0) miss[0] = 5;  // the whole number in the middle is one of them
      miss.sort(function (a, b) { return a - b; });
      return { kind: 'dec', a: start, dp: t.dp, n: 10, miss: miss };
    },
    build: function (v) {
      var letters = v.miss.map(function (x, i) { return 'ABCD'.charAt(i); }), ans = [], groups = [], vals, pic, step, steps;
      if (v.kind === 'frac') {
        vals = v.miss.map(function (i) { return F(i, v.d); });
        v.miss.forEach(function (i, j) { ans.push(String(i), String(v.d)); groups.push([2 * j, 2 * j + 1]); });
        pic = fillLine(v.n, function (i, x, y) { return i % v.d === 0 ? txt(x, y + 50, String(i / v.d), 30, ' data-whole="1"') : sfrac(x, y + 40, i, v.d, 22); }, v.miss);
        step = F(1, v.d);
        var dw = v.d === 4 ? 'fourths (quarters)' : denWord(v.d), d1 = v.d === 4 ? 'fourth (quarter)' : denWord(v.d).replace(/s$/, '').replace(/ve$/, 'f');
        steps = [{ text: 'Count the equal jumps from 0 to 1.', change: v.d + ' jumps', say: 'From 0 to 1 there are ' + v.d + ' equal jumps. Each jump is ' + step + '.' },
          { text: 'Count on in ' + dw + '.', change: '+ ' + step + ' each jump', say: 'Count on one ' + d1 + ' at a time.' },
          { text: 'Write the missing fractions.', change: letters.map(function (l, i) { return l + ' = ' + vals[i]; }).join(', '), say: letters.map(function (l, i) { return l + ' is ' + vals[i]; }).join('. ') + '.' }];
        return { prompt: 'Complete the number line. Write ' + (letters.length === 1 ? 'A.' : letters.length === 2 ? 'A and B.' : 'A, B and C.'), frame: letters.join(', ') + ' = []', picture: pic,
          ans: ans, join: ', ', leak: 'joined', steps: steps, mistake: F(v.miss[0], v.n + 1) + ' = counted the marks, not the jumps.',
          meta: { format: 'fractions', groups: groups, answerText: vals.join(', '), n: vals.length, d: v.d } };
      }
      vals = v.miss.map(function (i) { return trim0(dstr(v.a + i, v.dp)); });
      pic = fillLine(10, function (i, x, y) { return decTxt(x, y + 50, trim0(dstr(v.a + i, v.dp)), v.dp === 2 ? 22 : 26); }, v.miss);
      step = trim0(dstr(1, v.dp));
      steps = [{ text: 'Find what each jump is worth.', change: 'each jump is ' + step, say: 'The numbers go up by ' + step + ' each time.' },
        { text: 'Count on from the number before.', change: '+ ' + step, say: 'Look at the number before each box. Add ' + step + '.' },
        { text: 'Write the missing numbers.', change: letters.map(function (l, i) { return l + ' = ' + vals[i]; }).join(', '), say: letters.map(function (l, i) { return l + ' is ' + vals[i]; }).join('. ') + '.' }];
      return { prompt: 'Complete the number line. Write ' + (letters.length === 1 ? 'A.' : letters.length === 2 ? 'A and B.' : 'A, B and C.'), frame: letters.join(', ') + ' = []', picture: pic,
        ans: vals, join: ', ', leak: 'joined', steps: steps, mistake: trim0(dstr(v.a + v.miss[0] * 10, v.dp)) + ' = counted each jump as ' + trim0(dstr(10, v.dp)) + '.',
        meta: { format: 'number', answerText: vals.join(', '), dp: v.dp } };
    }
  });

  reg('fractions_numline_two', {
    label: 'Write the point two ways', grades: ['G5'], defaults: { G5: 1 },
    // one step each: halves, thirds and twice as many parts; quarters and fifths, twice; three times as many parts
    tiers: function () { return [{ ds: [2, 3], f: 2, simple: 1 }, { ds: [4, 5], f: 2 }, { ds: [2, 3], f: 3 }, { ds: [4, 5], f: 3 }]; },
    pick: function (r, t) {
      var d = pick(r, t.ds), k = ri(r, 1, d - 1);
      return { d: d, f: t.f, k: k, fineA: r() < 0.5 };
    },
    build: function (v) {
      var D = v.d * v.f, K = v.k * v.f, A = v.fineA ? [K, D] : [v.k, v.d], B = v.fineA ? [v.k, v.d] : [K, D];
      var txtA = F(A[0], A[1]), txtB = F(B[0], B[1]);
      return {
        prompt: 'Write the point two ways.', picture: twoLines(A[1], B[1], A[0]),
        ans: [String(A[0]), String(A[1]), String(B[0]), String(B[1])], join: ', ', leak: 'joined',
        steps: [{ text: 'Count the equal parts on line A.', change: A[1] + ' parts', say: 'Line A is cut into ' + denWord(A[1]) + '.' },
          { text: 'Count the jumps to the dot on A.', change: 'A = ' + txtA, say: 'The dot is ' + A[0] + ' ' + denWord(A[1]) + ' from 0.' },
          { text: 'Do the same on line B.', change: 'B = ' + txtB, say: 'Line B is cut into ' + denWord(B[1]) + '. The dot is ' + B[0] + ' jumps from 0.' },
          { text: 'Write the point two ways.', change: txtA + ' = ' + txtB, say: txtA + ' and ' + txtB + ' are the same point. They are equal.' }],
        mistake: F(A[0], B[1]) + ' = counted the jumps on one line and the parts on the other.',
        meta: { format: 'fractions', groups: [[0, 1], [2, 3]], answerText: txtA + ', ' + txtB, n: 2, d: v.d, f: v.f }
      };
    }
  });

  // ------------------------------------------------------------ the lesson's own problems for the demo
  var demo = function (type, list) { DEFS[type].demo = list; };
  demo('fractions_shaded', [{ label: 'G3, write the fraction shaded', params: { grade: 'G3', tier: 7 }, values: { d: 6, k: 5, shape: 'bar' }, src: 'G3 Understand the numerators of non-unit fractions · We Do (like)' }]);
  demo('fractions_of_amount', [{ label: 'G1, half of 12', params: { grade: 'G1', tier: 1 }, values: { d: 2, k: 1, tot: 12, pic: 1 }, src: 'G1 Find a half · We Do 1 (exact)' },
    { label: 'G5, 5/6 of 30', params: { grade: 'G5', tier: 7 }, values: { d: 6, k: 5, tot: 30, pic: 0 }, src: 'G5 Fraction of an amount · I Do 2 (exact)' }]);
  demo('fractions_whole', [{ label: 'G5, 1/6 of a number is 30', params: { grade: 'G5', tier: 3 }, values: { d: 6, k: 1, q: 30, pic: 0 }, src: 'G5 Fraction of an amount: find the whole · I Do 2 (exact)' }]);
  demo('fractions_equiv', [{ label: 'G5, 1/5 = ?/10', params: { grade: 'G5', tier: 0 }, values: { a: 1, b: 5, f: 2, pic: 1, miss: 'num' }, src: 'G3 Equivalent fractions on a number line · We Do 1 (exact)' }]);
  demo('fractions_simplify', [{ label: 'G5, simplify 12/16', params: { grade: 'G5', tier: 1 }, values: { a: 3, b: 4, g: 4 }, src: 'G5 Equivalent fractions and simplifying · I Do 2 (exact)' }]);
  demo('fractions_compare', [{ label: 'G3, 5/7 and 2/7', params: { grade: 'G3', tier: 1 }, values: { a: 5, b: 7, c: 2, d: 7, pic: 0, kind: 'den' }, src: 'G3 Compare and order non-unit fractions · I Do 1 (exact)' }]);
  demo('fractions_order', [{ label: 'G4, order 5/9, 1/9, 8/9, 3/9', params: { grade: 'G4', tier: 1 }, values: { shown: [[5, 9], [1, 9], [8, 9], [3, 9]], sorted: [[1, 9], [3, 9], [5, 9], [8, 9]], up: true }, src: 'G4 Order fractions less than 1 · I Do 1 (exact)' }]);
  demo('fractions_improper_to_mixed', [{ label: 'G4, 23/6', params: { grade: 'G4', tier: 4 }, values: { w: 3, n: 5, d: 6, pic: 0 }, src: 'G4 Convert improper fractions to mixed numbers · I Do 2 (exact)' }]);
  demo('fractions_mixed_to_improper', [{ label: 'G4, 3 5/8', params: { grade: 'G4', tier: 4 }, values: { w: 3, n: 5, d: 8, pic: 0 }, src: 'G4 Convert mixed numbers to improper fractions · We Do 1 (exact)' }]);
  demo('fractions_addsub', [{ label: 'G4, 1/4 + 3/8', params: { grade: 'G4', op: '+', tier: 3 }, values: { w1: 0, n1: 1, d1: 4, w2: 0, n2: 3, d2: 8, op: '+', pic: 0, mix: 0 }, src: 'G4 Add fractions within 1 · We Do 1 (exact)' },
    { label: 'G5, 5 3/4 − 1 3/8', params: { grade: 'G5', op: '−', tier: 9 }, values: { w1: 5, n1: 3, d1: 4, w2: 1, n2: 3, d2: 8, op: '−', pic: 0, mix: 1 }, src: 'G5 Subtract mixed numbers · I Do 1 (exact)' }]);
  demo('fractions_dec_round', [{ label: 'G4, round 3.72 to 1 decimal place', params: { grade: 'G4', tier: 3 }, values: { U: 372, from: 2, to: 1 }, src: 'G4 Round to 1 decimal place · I Do 1 (exact)' }]);
  demo('fractions_dec_compare', [{ label: 'G3, 3.42 and 3.27', params: { grade: 'G3', tier: 1 }, values: { x: '3.42', y: '3.27' }, src: 'G3 Compare decimals · I Do 2 (exact)' }]);
  demo('fractions_dec_addsub', [{ label: 'G4, 0.85 + 0.26', params: { grade: 'G4', op: '+', tier: 3 }, values: { x: '0.85', y: '0.26', op: '+' }, src: 'G4 Add decimals with the same number of decimal places · I Do 2 (exact)' }]);
  demo('fractions_dec_shift', [{ label: 'G3, 32 ÷ 100', params: { grade: 'G3', op: '÷', power: 2, tier: 1 }, values: { a: '32', ans: '0.32' }, src: 'G3 Divide a 1 or 2-digit number by 100 · I Do 2 (exact)' }]);
  demo('fractions_dec_digit', [{ label: 'G3, the 3 in 6.31', params: { grade: 'G3', tier: 1 }, values: { num: '6.31', d: 3, pl: -1, pic: 1 }, src: 'G3 Break apart decimals · You Do 3 (exact)' },
    { label: 'G4, the 7 in 3.07', params: { grade: 'G4', tier: 2 }, values: { num: '3.07', d: 7, pl: -2, pic: 0 }, src: 'G4 Decimals up to 2 decimal places · Exit ticket 2 (exact)' },
    { label: 'G5, the two 4s in 0.44', params: { grade: 'G5', ask: 'times', tier: 1 }, values: { num: '0.44', d: 4, p1: -1, p2: -2, pic: 0 }, src: 'G5 Compare digit values · I Do 2 (exact)' }]);
  demo('fractions_dec_units', [{ label: 'G3, 6.7 in tenths', params: { grade: 'G3', tier: 2 }, values: { U: 67, dp: 1, u: 1, pic: 0, words: false }, src: 'G3 Round to the nearest whole number · Warm-up 3 (exact)' },
    { label: 'G3, 7 tenths as hundredths', params: { grade: 'G3', tier: 3 }, values: { U: 7, dp: 1, u: 2, pic: 0, words: true }, src: 'G3 Hundredths on a place value chart · We Do 4 (exact)' },
    { label: 'G4, 0.7 in hundredths', params: { grade: 'G4', tier: 3 }, values: { U: 7, dp: 1, u: 2, pic: 0, words: false }, src: 'G4 Decimal sequences · Warm-up 3 (exact)' }]);
  demo('fractions_dec_missing', [{ label: 'G4, 6.2 × ? = 620', params: { grade: 'G4', tier: 1 }, values: { form: 'factor', p: 2, a: '6.2', b: '620' }, src: 'G4 Multiply and divide decimals: missing values · I Do 1 (exact)' },
    { label: 'G4, ? ÷ 100 = 0.594', params: { grade: 'G4', tier: 4 }, values: { form: 'startdiv', p: 2, a: '0.594', b: '59.4' }, src: 'G4 Multiply and divide decimals: missing values · We Do 3 (exact)' }]);
  demo('fractions_dec_sequence', [{ label: 'G4, 2.7, 2.9, 3.1', params: { grade: 'G4', tier: 1 }, values: { list: [27, 29, 31, 33], dp: 1, S: 2, sub: false, blanks: [3] }, src: 'G4 Decimal sequences · I Do 1 (exact numbers)' },
    { label: 'G4, 7.9, 7.6, 7.3', params: { grade: 'G4', tier: 3 }, values: { list: [79, 76, 73, 70, 67], dp: 1, S: 3, sub: true, blanks: [3, 4] }, src: 'G4 Decimal sequences · You Do (exact)' }]);
  demo('fractions_dec_rule', [{ label: 'G4, 2.7, 2.9, 3.1', params: { grade: 'G4', tier: 1 }, values: { list: [27, 29, 31, 33], dp: 1, S: 2, sub: false }, src: 'G4 Decimal sequences · I Do 1: "Find the rule. Find the next term." (exact)' },
    { label: 'G4, 13.74, 13.72, 13.70', params: { grade: 'G4', tier: 3 }, values: { list: [1385, 1383, 1381, 1379], dp: 2, S: 2, sub: true }, src: 'G4 Decimal sequences · I Do 3 (like: 13.74, 13.72, 13.70)' }]);
  demo('fractions_decompose', [{ label: 'G4, 5/6 as a sum', params: { grade: 'G4', tier: 0 }, values: { d: 6, N: 5, parts: [2, 3], miss: 1, pic: 1, mix: 0 }, src: 'G4 Decompose a fraction · I Do 2 (like)' },
    { label: 'G4, 2 1/8 in wholes and eighths', params: { grade: 'G4', tier: 3 }, values: { d: 8, W: 2, n: 1, mix: 1 }, src: 'G4 Decompose a fraction · I Do 3 (like)' }]);
  demo('fractions_make_whole', [{ label: 'G2, 3 quarters and ? more', params: { grade: 'G2', tier: 1 }, values: { kind: 'words', d: 4, k: 3 }, src: 'G2 Understand the whole · You Do 4 (like)' },
    { label: 'G3, 2/7 + ? = 1', params: { grade: 'G3', tier: 3 }, values: { kind: 'frac', d: 7, parts: [2, 5], miss: 1, pic: 0, front: false }, src: 'G3 Understand the whole · You Do 5 (exact)' },
    { label: 'G3, 40/100 + ? = 1', params: { grade: 'G3', tier: 5 }, values: { kind: 'frac', d: 100, parts: [40, 60], miss: 1, pic: 0, front: false }, src: 'G3 Make a whole with hundredths · You Do 3 (exact)' }]);
  demo('fractions_dec_partwhole', [{ label: 'G3, 0.65 = 0.6 + ?', params: { grade: 'G3', tier: 2 }, values: { U: 65, parts: [60, 5], miss: 1, pic: 'pw', front: false }, src: 'G3 Break apart decimals · We Do (exact)' },
    { label: 'G3, 0.91 = 0.7 + ?', params: { grade: 'G3', tier: 3 }, values: { U: 91, parts: [70, 21], miss: 1, pic: '', front: false }, src: 'G3 Break apart decimals in different ways · Exit ticket (exact)' },
    { label: 'G3, 1.53 = 1.1 + ? + 0.03', params: { grade: 'G3', tier: 4 }, values: { U: 153, parts: [110, 40, 3], miss: 1, pic: '', front: false }, src: 'G3 Break apart decimals in different ways · You Do (exact)' }]);
  demo('fractions_as_division', [{ label: 'G5, 3 pizzas between 4', params: { grade: 'G5', tier: 0 }, values: { form: 'share', a: 3, b: 4, pic: 1, ctx: 1 }, src: 'G5 Fractions as division · I Do 1 (exact)' },
    { label: 'G5, 1/8 as a division', params: { grade: 'G5', tier: 2 }, values: { form: 'todiv', a: 1, b: 8 }, src: 'G5 Fractions as division · Exit ticket 1 (first part)' },
    { label: 'G5, 3/8 by short division', params: { grade: 'G5', tier: 4 }, values: { form: 'dec', a: 3, b: 8 }, src: 'G5 Fractions as division · You Do 4 (exact)' }]);
  demo('fractions_dec_div_dec', [{ label: 'G5, how many 0.2s in 1', params: { grade: 'G5', tier: 0 }, values: { A: 10, k: 2, dp: 1, pic: 1, kind: 0 }, src: 'G5 Divide by a decimal · I Do 1 (exact)' },
    { label: 'G5, 1.2 ÷ 0.3', params: { grade: 'G5', tier: 2 }, values: { A: 12, k: 3, dp: 1, pic: 0, kind: 1 }, src: 'G5 Divide by a decimal · I Do 2 (exact)' }]);

  // ======================================================================== ROUND 5 (18 Dec): Tiny checks, circle the
  // shape, shade it, circle all, lettered picks, grids, scaling. Sections 5a ... 5h.
  // ---- rationals (exact): {n, d}
  function q5(n, d) { d = d == null ? 1 : d; if (d < 0) { n = -n; d = -d; } var g = gcd(n, d) || 1; return { n: n / g, d: d / g }; }
  function qa5(a, b) { return q5(a.n * b.d + b.n * a.d, a.d * b.d); }
  function qs5(a, b) { return q5(a.n * b.d - b.n * a.d, a.d * b.d); }
  function qm5(a, b) { return q5(a.n * b.n, a.d * b.d); }
  function qd5(a, b) { return q5(a.n * b.d, a.d * b.n); }
  function qeq5(a, b) { return a.n * b.d === b.n * a.d; }
  function qcmp5(a, b) { return a.n * b.d - b.n * a.d; }
  function qdec5(s) { s = String(s).replace(/,/g, ''); var p = s.split('.'); return q5(Number(p[0] + (p[1] || '')), Math.pow(10, (p[1] || '').length)); }
  // a decimal string of a rational with a terminating decimal (dp places at least)
  function decOf5(a, dp) { var f = 1, k = 0; while ((a.n * f) % a.d && k < 8) { f *= 10; k++; } k = Math.max(k, dp || 0); var u = a.n * Math.pow(10, k) / a.d; var s = dstr(Math.round(u), k); var p = s.split('.'); p[0] = K.fmt(Number(p[0])); return p.join('.'); }
  // a mixed number string: "2 3/5", "3/5", "4"
  function mixOf5(a) { var w = Math.floor(a.n / a.d), n = a.n % a.d; return n === 0 ? String(w) : (w ? w + ' ' + n + '/' + a.d : n + '/' + a.d); }
  // round 5 types: a circled wrong item's reason has no full stop (regen.js adds one after the list)
  function reg5(name, def) {
    var b0 = def.build;
    def.build = function (v, P) { var c = b0(v, P); if (c.choices && c.choices.why) c.choices.why = c.choices.why.map(function (w) { return String(w).replace(/\.+$/, ''); }); return c; };
    reg(name, def);
  }
  var TF5 = ['True', 'False'], YN5 = ['Yes', 'No'], AG5 = ['Agree', 'Disagree'];
  var PLW5 = { 2: ['half', 'halves'], 3: ['third', 'thirds'], 4: ['quarter', 'quarters'], 5: ['fifth', 'fifths'], 6: ['sixth', 'sixths'], 8: ['eighth', 'eighths'], 10: ['tenth', 'tenths'] };
  function partWord5(n, d) { return n + ' ' + PLW5[d][n === 1 ? 0 : 1]; }

  // ================================================================ 5a. fractions_claim: Tiny says ... True or False / Yes or No
  // One claim, said by Tiny (the engine gives the problem's own name) or by no one; right about half the time, and when it
  // is wrong it is the real mistake of its kind. params.kind (the claim's kind), params.ask: tf (Circle True or False),
  // yesno (Is Tiny right? Circle Yes or No), agree (Do you agree?), finished (Is Tiny finished?); params.who 'none' (no
  // speaker: "True or false? ..."); params.exp (the lesson also asks Explain.); params.sym (compare with < >, not words);
  // params.eq ("=" instead of "is" in a fraction of an amount); params.form 'count' (next: "Tiny counts: 0.8, 0.9, 0.10.").
  // The tiers of each kind go from small to big numbers (every tier is a step: simple).
  var CL5 = {
    fracof: [{ f: 'half', hi: 10 }, { f: 'quarter', hi: 20 }, { f: 'unit', hi: 50 }, { f: 'non', hi: 60 }, { f: 'non', lo: 61, hi: 240 }],
    unit: [{ lo: 2, hi: 4 }, { lo: 5, hi: 10 }, { lo: 11, hi: 20 }],
    whole: [{ words: 1 }, { words: 0 }, { words: 0, imp: 1 }],
    cmpfrac: [{ k: 'den' }, { k: 'unit' }, { k: 'num' }, { k: 'rel' }, { k: 'th' }, { k: 'ht' }],
    cmpdec: [{ m: 1 }, { m: 2, mix: 1 }, { m: 3 }, { m: 3, mix: 1 }],
    next: [{ dp: 1, w: 0 }, { dp: 1, w: 1 }, { dp: 2, w: 0 }, { dp: 2, w: 1 }],
    round: [{ from: 1, to: 0, k: 'clear' }, { from: 1, to: 0, k: 'half' }, { from: 1, to: 0, k: 'big' }, { from: 2, to: 0, k: 'clear' }, { from: 2, to: 1, k: 'clear' }, { from: 2, to: 1, k: 'bridge' }],
    fracdec: [{ ds: [10] }, { ds: [100] }, { ds: [2, 4, 5] }, { ds: [20, 25, 50] }],
    pvw: [{ k: 'ot' }, { k: 'oh' }, { k: 'oth' }, { k: 'th' }],
    mixsum: [{ k: 'ff' }, { k: 'mf' }, { k: 'mfsub' }, { k: 'rel' }, { k: 'mmsub' }],
    finished: [{ k: 'same' }, { k: 'rel' }, { k: 'times' }, { k: 'any' }],
    decsum: [{ k: 'tadd' }, { k: 'sub' }, { k: 'mul' }, { k: 'div' }],
    equiv: [{ k: 'unit' }, { k: 'non' }, { k: 'big' }]
  };
  Object.keys(CL5).forEach(function (k) { CL5[k].forEach(function (t) { t.simple = 1; }); });
  function fstr5(n, d) { return n + '/' + d; }
  function claimPick5(kind, r, t, P) {
    var truth = r() < 0.5;
    for (var tries = 0; tries < 3000; tries++) {
      var s, right, why, work, d, n, a, b, x, y, A, B;
      if (kind === 'fracof') {
        var dd = t.f === 'half' ? 2 : t.f === 'quarter' ? 4 : ri(r, t.f === 'unit' ? 2 : 3, 10), aa = t.f === 'non' ? ri(r, 2, dd - 1) : 1;
        if (gcd(aa, dd) > 1 && t.f === 'non') continue;
        var tot = dd * ri(r, 1, Math.floor(t.hi / dd)); if (tot < (t.lo || 4) || tot > t.hi) continue;
        var C = tot / dd * aa, W, F = t.f === 'half' ? 'Half' : t.f === 'quarter' ? 'A quarter' : fstr5(aa, dd);
        if (t.f === 'half') { W = C + (r() < 0.5 ? 1 : -1); why = 'it is one off. Half of ' + tot + ' is ' + C + '.'; }
        else if (t.f === 'quarter') { W = tot / 2; why = 'that is half, not a quarter.'; }
        else if (t.f === 'unit') { W = tot - tot / dd; why = 'that takes 1/' + dd + ' away.'; }
        else if (tot % aa === 0 && r() < 0.5) { W = tot / aa; why = 'that divides by the numerator.'; }
        else { W = tot / dd; why = 'that is only one part, 1/' + dd + '.'; }
        if (W === C || W <= 0) continue;
        s = F + ' of ' + tot + (P.eq ? ' = ' : ' is ') + (truth ? C : W);
        right = F.replace('A quarter', 'a quarter').replace('Half', 'half') + ' of ' + tot + ' is ' + C; work = tot + ' ÷ ' + dd + ' = ' + (tot / dd) + (aa > 1 ? ', × ' + aa + ' = ' + C : '');
      } else if (kind === 'unit') {
        d = ri(r, t.lo, t.hi); n = truth ? 1 : ri(r, 2, d - 1); if (n >= d) continue;
        s = fstr5(n, d) + ' is a unit fraction'; right = n === 1 ? fstr5(n, d) + ' has 1 on top' : fstr5(n, d) + ' has ' + n + ' on top, not 1';
        why = 'a unit fraction has 1 on top.'; work = 'Look at the numerator.';
      } else if (kind === 'whole') {
        d = t.words ? pick(r, [2, 3, 4]) : ri(r, 2, t.imp ? 12 : 6);
        n = t.imp ? d + ri(r, 1, d) : d + ri(r, -1, 0); if (n < 1) continue;
        var rel = n < d ? 'less than' : n === d ? 'equal to' : 'more than', rels = ['less than', 'equal to', 'more than'];
        var said = truth ? rel : pick(r, rels.filter(function (q) { return q !== rel; }));
        var nm = t.words ? partWord5(n, d) : fstr5(n, d);
        s = nm + ' is ' + said + ' 1 whole'; right = nm + ' is ' + rel + ' 1 whole';
        why = n === d ? d + ' parts out of ' + d + ' make 1 whole.' : 'there are ' + d + ' parts in 1 whole.'; work = d + ' ' + (t.words ? PLW5[d][1] : 'parts') + ' make 1 whole.';
      } else if (kind === 'cmpfrac') {
        if (t.k === 'den') { d = ri(r, 4, 12); a = ri(r, 1, d - 1); b = ri(r, 1, d - 1); A = q5(a, d); B = q5(b, d); x = fstr5(a, d); y = fstr5(b, d); }
        else if (t.k === 'unit') { a = ri(r, 2, 12); b = ri(r, 2, 12); A = q5(1, a); B = q5(1, b); x = fstr5(1, a); y = fstr5(1, b); }
        else if (t.k === 'num') { n = ri(r, 2, 7); a = ri(r, n + 1, 12); b = ri(r, n + 1, 12); A = q5(n, a); B = q5(n, b); x = fstr5(n, a); y = fstr5(n, b); }
        else if (t.k === 'rel') { var d1 = ri(r, 2, 6), m = ri(r, 2, 3), d2 = d1 * m, a1 = ri(r, 1, d1 - 1), a2 = ri(r, 1, d2 - 1); if (a1 === a2) continue; A = q5(a2, d2); B = q5(a1, d1); x = fstr5(a2, d2); y = fstr5(a1, d1); }
        else if (t.k === 'th') { a = ri(r, 1, 9); b = ri(r, 11, 99); if (b % 10 === 0) continue; A = q5(b, 100); B = q5(a, 10); x = fstr5(b, 100); y = fstr5(a, 10); }
        else { a = ri(r, 1, 9); b = ri(r, 2, 99); if (b % 10 === 0 || a === b) continue; A = q5(b, 1000); B = q5(a, 100); x = fstr5(b, 1000); y = fstr5(a, 100); }
        if (x === y || qeq5(A, B)) continue;
        if (r() < 0.5) { var tx = x; x = y; y = tx; var tA = A; A = B; B = tA; }
        var gt = qcmp5(A, B) > 0, saysGt = truth ? gt : !gt;
        s = P.sym ? x + (saysGt ? ' > ' : ' < ') + y : x + ' is ' + (saysGt ? 'greater' : 'less') + ' than ' + y;
        right = x + (gt ? ' > ' : ' < ') + y; why = t.k === 'unit' || t.k === 'num' ? 'a bigger denominator makes smaller parts.' : t.k === 'den' ? 'the denominators are the same. Compare the numerators.' : 'compare the same size parts.';
        work = t.k === 'den' ? 'Same denominator. Compare the numerators.' : t.k === 'unit' || t.k === 'num' ? 'Same numerator. Compare the size of the parts.' : 'Make the denominators the same.';
      } else if (kind === 'cmpdec') {
        var M = Math.pow(10, t.m), N = Math.pow(10, t.mix ? t.m - 1 : t.m), w = ri(r, 0, 9), ua = ri(r, 1, N - 1), ub = ri(r, 1, M - 1);
        if (ua % 10 === 0 && N > 10 || ub % 10 === 0) continue;
        if (t.mix && !(String(ub).length > String(ua).length && ub * N < ua * M)) continue;   // the longer one is the smaller (0.16 and 0.3)
        if (!t.mix && Math.floor(ua * 10 / N) === Math.floor(ub * 10 / M)) continue;
        x = dstr(w * N + ua, t.mix ? t.m - 1 : t.m); y = dstr(w * M + ub, t.m);
        if (r() < 0.5) { var t2 = x; x = y; y = t2; }
        var gt2 = qcmp5(qdec5(x), qdec5(y)) > 0, sg = truth ? gt2 : !gt2;
        s = P.sym ? x + (sg ? ' > ' : ' < ') + y : x + ' is ' + (sg ? 'greater' : 'less') + ' than ' + y;
        right = x + (gt2 ? ' > ' : ' < ') + y; why = t.mix ? 'more digits does not mean bigger. Compare the tenths first.' : 'compare the tenths first: ' + Math.min(x.split('.')[1].charAt(0), y.split('.')[1].charAt(0)) + ' is less than ' + Math.max(x.split('.')[1].charAt(0), y.split('.')[1].charAt(0)) + '.'; work = 'Line up the decimal points. Compare the tenths.';
      } else if (kind === 'next') {
        var st = t.dp === 1 ? 10 : 100, w3 = t.w ? ri(r, 1, 9) : 0, u = w3 * st + (t.dp === 1 ? 9 : 10 * ri(r, 0, 8) + 9);
        if (t.dp === 2 && t.w) u = w3 * st + 99;
        x = dstr(u, t.dp); var nx = trim0(dstr(u + 1, t.dp)), bad = t.dp === 1 ? w3 + '.10' : t.w ? w3 + '.100' : dstr(Math.floor(u / 10), 1) + '10';
        if (P.form === 'count') { var pr = dstr(u - 1, t.dp); s = pr + ', ' + x + ', ' + (truth ? nx : bad); right = 'after ' + x + ' comes ' + nx; }
        else { s = 'After ' + x + ' comes ' + (truth ? nx : bad); right = 'after ' + x + ' comes ' + nx; }
        why = '10 ' + (t.dp === 1 ? 'tenths make 1 whole.' : 'hundredths make 1 tenth.'); work = 'Add 1 ' + (t.dp === 1 ? 'tenth' : 'hundredth') + ' to ' + x + '.';
      } else if (kind === 'round') {
        var sh = Math.pow(10, t.from - t.to), U = t.k === 'big' ? ri(r, 10 * Math.pow(10, t.from), 100 * Math.pow(10, t.from) - 1) : ri(r, Math.pow(10, t.from), 10 * Math.pow(10, t.from) - 1);
        var nd = Math.floor(U / (sh / 10)) % 10, kept = Math.floor(U / sh) % 10, rem = U % sh;
        if (U % 10 === 0 || rem === 0) continue;
        if (t.k === 'half' && (nd !== 5 || rem !== 5 * sh / 10)) continue;
        if (t.k !== 'half' && nd === 5) continue;
        if (t.k === 'bridge' && !(kept === 9 && nd > 5)) continue;
        if (t.k !== 'bridge' && kept === 9 && nd >= 5) continue;
        var dn = Math.floor(U / sh), res = rem * 2 >= sh ? dn + 1 : dn, wrong = res === dn ? dn + 1 : dn;
        var fm = function (v) { return t.to ? dstr(v, 1) : String(v); };
        var badS = t.k === 'bridge' ? Math.floor(dn / 10) + '.10' : fm(wrong);
        x = dstr(U, t.from); var place = t.to ? (P.grade === 'G5' ? ' to the nearest tenth' : ' to 1 decimal place') : '';
        s = x + ' rounds to ' + (truth ? fm(res) : badS) + place; right = x + ' rounds to ' + fm(res);
        why = t.k === 'half' ? '5 or more rounds up.' : t.k === 'bridge' ? '10 tenths make 1 whole.' : 'look at the next digit: ' + nd + (nd >= 5 ? ' rounds up.' : ' rounds down.');
        work = 'Find the two numbers ' + x + ' is between.';
      } else if (kind === 'fracdec') {
        d = pick(r, t.ds); n = ri(r, 1, d - 1); if (gcd(n, d) > 1 && d > 10 || (d === 100 && n % 10 === 0)) continue;
        var val = q5(n, d), C2 = decOf5(val), W2;
        if (d === 10) W2 = '0.0' + n; else if (d === 100) W2 = n < 10 ? '0.' + n : '0.0' + n;
        else if (d <= 5) W2 = n === 1 ? '0.' + d : '0.' + n + d;   // the denominator after the point (1/4 = 0.4, 3/4 = 0.34)
        else W2 = '0.' + n;   // the numerator after the point (3/20 = 0.3)
        if (qeq5(qdec5(W2), val)) continue;
        s = fstr5(n, d) + ' = ' + (truth ? C2 : W2); right = fstr5(n, d) + ' = ' + C2;
        why = d === 10 || d === 100 ? 'the digits are in the wrong place.' : 'make the denominator 10 or 100 first.'; work = d === 10 || d === 100 ? fstr5(n, d) + ' is ' + n + ' ' + (d === 10 ? 'tenths' : 'hundredths') + '.' : 'Make the denominator 10 or 100.';
      } else if (kind === 'pvw') {
        var o = ri(r, 2, 9), t1 = ri(r, 2, 9), h1 = ri(r, 1, 9), ws, C3, W3;
        if (t.k === 'ot') { ws = o + ' ones and ' + t1 + ' tenths'; C3 = o + '.' + t1; W3 = o + '.0' + t1; }
        else if (t.k === 'oh') { ws = o + ' ones and ' + h1 + ' hundredths'; C3 = o + '.0' + h1; W3 = o + '.' + h1; }
        else if (t.k === 'oth') { ws = o + ' ones, ' + t1 + ' tenths and ' + h1 + ' thousandths'; C3 = o + '.' + t1 + '0' + h1; W3 = o + '.' + t1 + h1; }
        else { var th = ri(r, 11, 99); if (th % 10 === 0) continue; ws = th + ' thousandths'; C3 = '0.0' + th; W3 = '0.00' + th; }
        s = ws + ' is ' + (truth ? C3 : W3); right = ws + ' is ' + C3; why = 'a digit is in the wrong place. Use a 0 for the empty place.'; work = 'Write each digit in a place value chart.';
      } else if (kind === 'mixsum' || kind === 'finished') {
        var e, val2, L2, Wv;
        d = ri(r, 3, 9);
        if (t.k === 'ff') { a = ri(r, 1, d - 1); b = ri(r, d - a + 1, d - 1); if (b < 1 || b >= d) continue; e = fstr5(a, d) + ' + ' + fstr5(b, d); val2 = q5(a + b, d); Wv = fstr5(a + b, 2 * d); why = 'that adds the denominators too.'; }
        else if (t.k === 'mf' || t.k === 'same') { var w4 = ri(r, 1, 5); a = ri(r, 1, d - 1); b = ri(r, 1, d - 1); if (t.k === 'same' && a + b <= d) continue; if (t.k === 'mf' && a + b >= d) continue;
          e = w4 + ' ' + fstr5(a, d) + ' + ' + (t.k === 'same' ? ri(r, 1, 3) + ' ' : '') + fstr5(b, d); }
        else if (t.k === 'mfsub') { var w5 = ri(r, 2, 6); a = ri(r, 1, d - 2); b = ri(r, a + 1, d - 1); e = w5 + ' ' + fstr5(a, d) + ' − ' + fstr5(b, d); Wv = w5 + ' ' + fstr5(b - a, d); why = 'that takes the smaller numerator from the bigger one.'; }
        else if (t.k === 'rel' || t.k === 'any') {
          var dA = ri(r, 2, 6), mm = ri(r, 2, 3), dB = t.k === 'rel' ? dA * mm : ri(r, 2, 6); if (dA === dB) continue;
          var aA = ri(r, 1, dA - 1), aB = ri(r, 1, dB - 1); if (gcd(aA, dA) > 1 || gcd(aB, dB) > 1 || (t.k === 'any' && (dA % dB === 0 || dB % dA === 0))) continue;
          var wa = kind === 'finished' ? ri(r, 1, 4) : 0, wb = kind === 'finished' ? ri(r, 1, 3) : 0;
          if (kind === 'finished' && qcmp5(qa5(q5(aA, dA), q5(aB, dB)), q5(1)) <= 0) continue;
          if (kind === 'mixsum' && qcmp5(qa5(q5(aA, dA), q5(aB, dB)), q5(1)) <= 0) continue;
          e = (wa ? wa + ' ' : '') + fstr5(aA, dA) + ' + ' + (wb ? wb + ' ' : '') + fstr5(aB, dB); Wv = fstr5(aA + aB, dA + dB); why = 'that adds the tops and the bottoms.';
        } else if (t.k === 'mmsub') {
          var dC = ri(r, 2, 7), m2 = 2, dE = dC * m2, wC = ri(r, 3, 6), wE = ri(r, 1, wC - 1), aC = ri(r, 1, dC - 1), aE = ri(r, aC * m2 + 1, dE - 1);
          if (aE >= dE || gcd(aE, dE) > 1) continue;
          e = wC + ' ' + fstr5(aC, dC) + ' − ' + wE + ' ' + fstr5(aE, dE); Wv = (wC - wE) + ' ' + fstr5(aE - aC * m2, dE); why = 'that takes the smaller fraction from the bigger one.';
        } else { var w6 = ri(r, 1, 4), k6 = ri(r, 2, 5); a = ri(r, 1, d - 1); if (a * k6 <= d || gcd(a, d) > 1) continue; e = w6 + ' ' + fstr5(a, d) + ' × ' + k6; }
        val2 = (function (ex) {
          var m3 = /^(?:(\d+) )?(\d+)\/(\d+) ([+−×]) (?:(\d+) )?(\d+)(?:\/(\d+))?$/.exec(ex), p1 = q5((+m3[1] || 0) * +m3[3] + +m3[2], +m3[3]);
          var p2 = m3[7] ? q5((+m3[5] || 0) * +m3[7] + +m3[6], +m3[7]) : q5(+m3[6]);
          return m3[4] === '+' ? qa5(p1, p2) : m3[4] === '−' ? qs5(p1, p2) : qm5(p1, p2);
        })(e);
        if (val2.n <= 0) continue;
        if (kind === 'mixsum') {
          if (t.k === 'mf' && !Wv) { Wv = fstr5(a + b, d); why = 'that leaves out the whole number.'; }
          var ok = mixOf5(val2);
          if (!Wv || qeq5(qdec5frac5(Wv), val2)) continue;
          s = e + ' = ' + (truth ? ok : Wv); right = e + ' = ' + ok; work = 'Work out ' + e + '.';
        } else {
          // the right value; finished = the fraction part is less than 1 (and the whole is written)
          var LD = t.k === 'rel' || t.k === 'any' ? lcm(+/\/(\d+) [+−]/.exec(e)[1], +/\/(\d+)$/.exec(e)[1]) : d, wsum = Math.floor(val2.n / val2.d);
          var fn = (val2.n - wsum * val2.d) * (LD / val2.d);
          if (fn % 1) continue;
          var wUn = wsum - 1, fUn = fn + LD;   // not finished: a whole left in the fraction
          if (wUn < 1 || fn === 0 || gcd(fn, LD) > 1) continue;
          var shown = truth ? wsum + ' ' + fstr5(fn, LD) : wUn + ' ' + fstr5(fUn, LD);
          s = e + ' = ' + shown; right = e + ' = ' + mixOf5(val2); why = fstr5(fUn, LD) + ' is more than 1 whole. Change it.'; work = 'Is the fraction part less than 1?';
        }
      } else if (kind === 'decsum') {
        if (t.k === 'tadd') { a = ri(r, 2, 9); b = ri(r, 10 - a + 1, 9); if (b > 9) continue; x = '0.' + a + ' + 0.' + b; var C4 = dstr(a + b, 1), W4 = '0.' + (a + b); s = x + ' = ' + (truth ? C4 : W4); right = x + ' = ' + C4; why = '10 tenths make 1 whole.'; }
        else if (t.k === 'sub') { var A5 = ri(r, 21, 99), B5 = ri(r, 101, A5 * 10 - 1); if (A5 % 10 === 0 || B5 % 10 === 0) continue; var C5 = A5 * 10 - B5; if (C5 <= 0) continue; var W5 = Math.abs(A5 - Math.floor(B5 / 10)) * 10 + (B5 % 10); x = dstr(A5, 1) + ' − ' + dstr(B5, 2); var c5 = dstr(C5, 2), w5s = dstr(W5, 2); if (c5 === w5s) continue; s = x + ' = ' + (truth ? c5 : w5s); right = x + ' = ' + c5; why = 'the empty hundredths place needs a 0 (' + dstr(A5 * 10, 2) + ').'; }
        else if (t.k === 'mul') { var A6 = ri(r, 11, 99), k7 = ri(r, 2, 9); if (A6 % 10 === 0 || (A6 * k7) % 10 === 0) continue; x = dstr(A6, 1) + ' × ' + k7; var c6 = decOf5(q5(A6 * k7, 10)), w6s = K.fmt(A6 * k7 * (r() < 0.5 ? 1 : 10)); s = x + ' = ' + (truth ? c6 : w6s); right = x + ' = ' + c6; why = 'the answer needs the decimal point: ' + A6 + ' × ' + k7 + ' = ' + (A6 * k7) + ', then ÷ 10.'; }
        else { var A7 = ri(r, 2, 9), dv = pick(r, ['0.5', '0.2', '0.1']), c7 = A7 / Number(dv); x = A7 + ' ÷ ' + dv; var w7 = decOf5(qm5(q5(A7), qdec5(dv))); s = x + ' = ' + (truth ? K.fmt(Math.round(c7)) : w7); right = x + ' = ' + K.fmt(Math.round(c7)); why = 'that multiplies by ' + dv + '. Find how many ' + dv + 's are in ' + A7 + '.'; }
        work = 'Work out ' + x + '.';
      } else if (kind === 'equiv') {
        var n0, d0, f0;
        if (t.k === 'unit') { n0 = 1; d0 = ri(r, 2, 6); f0 = ri(r, 2, 4); } else if (t.k === 'non') { d0 = ri(r, 3, 9); n0 = ri(r, 2, d0 - 1); f0 = ri(r, 2, 4); if (gcd(n0, d0) > 1) continue; }
        else { d0 = ri(r, 3, 12); n0 = ri(r, 2, d0 - 1); f0 = ri(r, 4, 9); if (gcd(n0, d0) > 1) continue; }
        var nb = n0 * f0, db = d0 * f0, add = nb - n0, wrongD = d0 + add;
        var big = t.k === 'big';
        var L = big ? fstr5(nb, db) : fstr5(n0, d0), Rt = big ? fstr5(n0, d0) : fstr5(nb, db), Rw = big ? fstr5(n0, d0 + ri(r, 1, 3)) : fstr5(nb, wrongD);
        s = L + ' = ' + (truth ? Rt : Rw); right = L + ' = ' + Rt; why = big ? 'divide the top and the bottom by the same number.' : 'that adds ' + add + ' to the top and the bottom. Multiply both instead.';
        work = big ? 'Divide the top and the bottom by ' + f0 + '.' : 'Multiply the top and the bottom by ' + f0 + '.';
        if (!truth && qeq5(q5(+Rw.split('/')[0], +Rw.split('/')[1]), q5(n0, d0))) continue;
      }
      return { kind: kind, s: s, truth: truth, right: right, why: why, work: work, ctx: ri(r, 1, 1e9) };
    }
    throw new Error('fractions_claim: no claim (' + kind + ')');
  }
  function qdec5frac5(s) { var m = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(s); return m ? q5((+m[1] || 0) * +m[3] + +m[2], +m[3]) : qdec5(s); }
  reg5('fractions_claim', {
    label: 'Tiny says: True or False (fractions and decimals)', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: function (P) { return CL5[P.kind] || CL5.fracof; },
    defaultTier: function (P, list) { return Math.min(1, list.length - 1); },
    pick: function (r, t, P) { return claimPick5(CL5[P.kind] ? P.kind : 'fracof', r, t, P); },
    build: function (v, P) {
      var ask = P.ask || 'tf', who = P.who === 'none' ? '' : 'Tiny';
      var items = ask === 'agree' ? AG5 : ask === 'tf' ? TF5 : YN5, right = v.truth ? 0 : 1;
      if (ask === 'finished') items = YN5;
      var it = items[right], why = ['', ''];
      why[1 - right] = v.truth ? 'checking too fast: ' + v.right + '.' : v.why;
      var prompt = ask === 'yesno' ? (who ? 'Is ' + who + ' right? Circle Yes or No.' : 'Is it right? Circle Yes or No.') : ask === 'agree' ? 'Do you agree? Circle Agree or Disagree.'
        : ask === 'finished' ? 'Is ' + (who || 'it') + ' finished? Circle Yes or No.' : 'Circle True or False.';
      if (P.exp) prompt += ' Explain.';
      var lastT = ask === 'finished' ? (v.truth ? 'The answer is finished.' : 'The answer is not finished.') : ask === 'agree' ? (v.truth ? 'So we agree.' : 'So we disagree.')
        : ask === 'yesno' && who ? (v.truth ? 'So ' + who + ' is right.' : who + ' is not right.') : (v.truth ? 'So it is true.' : 'So it is false.');
      var frame = (P.form === 'count' ? '' : '') + v.s + '.';
      return {
        story: who ? who + (P.form === 'count' ? ' counts:' : ' says:') : '', frame: frame, prompt: prompt, picture: '', ans: [it],
        choices: { style: 'circle', items: items.slice(), right: right, why: why },
        steps: [{ text: v.work, change: v.right, say: 'Work it out first. Then compare.' },
          { text: who ? 'Compare with what ' + who + ' says.' : 'Compare with the sentence.', change: v.truth ? 'the same' : 'not the same', say: v.truth ? 'It matches.' : 'It does not match.' },
          { text: lastT, change: it, say: 'Circle ' + it + '.' }],
        mistake: v.truth ? it + '. ' + v.right + '.' : it + '. ' + v.right + '. ' + (who ? who + ': ' : '') + v.why,
        meta: { kind: v.kind, truth: v.truth }
      };
    }
  });

  // ================================================================ 5b. fractions_shapepick: circle the shape (A, B, C, D)
  // Two to four lettered shapes, each cut into parts (bars, squares, circles, a square cut in 4). params.ask:
  //   'equal'  the shape with equal parts          'nparts' the shape with params.n equal parts
  //   'half', 'quarter', 'threeq', 'unit'           the shape with one half / 1 quarter / three quarters / 1 equal part shaded
  // params.all: "Circle all the shapes ..." (1 to 3 shapes are right; the answer is the letters, written on a line).
  // params.words: the lesson's own words after "shape(s)" ("that show one half", "with half shaded"); params.noun ('square').
  // Wrong shapes are the real mistakes: parts not equal, the wrong number of parts, the wrong number shaded.
  // Tiers: 2 shapes, 3 shapes, 4 shapes with parts that are only a little unequal.
  var SP5 = [{ m: 2, lo: 0.3, hi: 0.5, shapes: ['bar', 'square'] }, { m: 3, lo: 0.3, hi: 0.55, shapes: ['bar', 'square', 'pie'] }, { m: 4, lo: 0.58, hi: 0.7, shapes: ['bar', 'square', 'pie', 'grid2'] }];
  // circle all (2 shapes are right): 3 shapes, 4 shapes, 4 shapes with parts only a little unequal
  var SP5_ALL = [{ m: 3, lo: 0.3, hi: 0.5, shapes: ['bar', 'square'] }, { m: 4, lo: 0.3, hi: 0.55, shapes: ['bar', 'square', 'pie'] }, { m: 4, lo: 0.58, hi: 0.7, shapes: ['bar', 'square', 'pie', 'grid2'] }];
  SP5.concat(SP5_ALL).forEach(function (t) { t.simple = 1; });
  var SP5_FR = { half: [1, 2], quarter: [1, 4], threeq: [3, 4], third: [1, 3] };
  var SP5_WORDS = { equal: 'with equal parts', half: 'that shows one half', quarter: 'with 1 quarter shaded', third: 'with 1 third shaded', threeq: 'that shows three quarters', unit: 'with 1 equal part shaded' };
  function innerSvg5(s) { return s.replace(/^<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '').replace(/<title>[\s\S]*?<\/title>/, ''); }
  function svgSize5(s) { var m = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(s) || /width="([\d.]+)" height="([\d.]+)"/.exec(s); return [+m[1], +m[2]]; }
  // the options side by side (2 or 3), or 2 by 2 (4); each one <g data-part="optI"> with its letter above it
  function optionsPic5(svgs, keyIdx) {
    var cols = svgs.length === 4 ? 2 : svgs.length, cw = cols === 2 ? 270 : 210, ch = 200, s = '';
    svgs.forEach(function (sv, i) {
      var wh = svgSize5(sv), sc = Math.min((cw - 30) / wh[0], (ch - 60) / wh[1]), col = i % cols, row = Math.floor(i / cols);
      var x0 = col * cw + (cw - wh[0] * sc) / 2, y0 = row * ch + 48;
      s += '<g data-part="opt' + i + '">' + txt(col * cw + cw / 2, row * ch + 34, 'ABCD'.charAt(i), 30) +
        '<g transform="translate(' + f2(x0) + ',' + f2(y0) + ') scale(' + f2(sc) + ')">' + innerSvg5(sv) + '</g>' +
        ((keyIdx || []).indexOf(i) >= 0 ? '<ellipse data-key="1" cx="' + f2(col * cw + cw / 2) + '" cy="' + f2(row * ch + 108) + '" rx="' + f2(cw / 2 - 6) + '" ry="' + (ch / 2 - 6) + '" fill="none" stroke="#c0392b" stroke-width="4"/>' : '') + '</g>';
    });
    return svgWrap(cols * cw, Math.ceil(svgs.length / cols) * ch + 10, s, 'shapes to circle');
  }
  function spRight5(ask, P, o) {
    if (!o.eq) return false;
    if (ask === 'equal') return true;
    if (ask === 'nparts') return o.n === (P.n || 4);
    if (ask === 'unit') return o.k === 1;
    var f = SP5_FR[ask]; return o.n === f[1] && o.k === f[0];
  }
  function spOption5(r, t, ask, P, right, uneq) {
    for (var tries = 0; tries < 400; tries++) {
      var shape = pick(r, P.noun === 'square' ? ['square', 'grid2'] : t.shapes), n, k = 0, eq = true;
      if (ask === 'equal') n = ri(r, 2, t.m === 4 ? 6 : 4);
      else if (ask === 'nparts') n = P.n || 4;
      else if (ask === 'unit') { n = ri(r, 2, 6); k = 1; }
      else { n = SP5_FR[ask][1]; k = SP5_FR[ask][0]; }
      if (!right) {
        var how = uneq ? 'uneq' : pick(r, ask === 'equal' ? ['uneq'] : ask === 'nparts' ? ['uneq', 'count'] : ['uneq', 'count', 'shade']);
        if (how === 'uneq') eq = false;
        else if (how === 'count') { n = ask === 'nparts' ? pick(r, [n - 1, n + 1].filter(function (x) { return x >= 2; })) : pick(r, [3, 5, 6].filter(function (x) { return x !== n; })); if (ask === 'half' || ask === 'quarter' || ask === 'third') k = 1; }
        else { k = ask === 'unit' ? 2 : SP5_FR[ask][0] === 1 ? 2 : 1; if (k >= n) continue; }
        if (ask === 'unit' && how === 'count') continue;
      }
      if (shape === 'grid2' && n !== 4) shape = 'square';
      if (shape === 'pie' && n > 6) continue;
      if (k >= n && ask !== 'equal' && ask !== 'nparts') continue;
      var o = { shape: shape, n: n, k: k, eq: eq, sizes: eq || !SP5_FR[ask] ? eqSizes(shape, n, eq, r, t.lo, t.hi) : farSizes(shape, n, r, t.lo, t.hi, [0, 1, 2].slice(0, k), SP5_FR[ask][0] / SP5_FR[ask][1]) };
      if (shape !== 'grid2') o.sizes = o.sizes.slice();
      if (spRight5(ask, P, o) !== right) continue;
      // a wrong shape with the right value in other parts (2 of 4 for one half) is never shown: it would be right too
      if (!right && o.eq && ask !== 'equal' && ask !== 'nparts' && ask !== 'unit' && o.k * SP5_FR[ask][1] === SP5_FR[ask][0] * o.n) continue;
      o.shaded = []; for (var i = 0; i < k; i++) o.shaded.push(i);
      return o;
    }
    throw new Error('fractions_shapepick: no shape');
  }
  reg5('fractions_shapepick', {
    label: 'Circle the shape: equal parts, one half, one quarter', grades: ['K', 'G1', 'G2', 'G3'],
    tiers: function (P) { return P.all ? SP5_ALL : SP5; },
    defaultTier: function () { return 1; },
    pick: function (r, t, P) {
      // circle all: 1 or 2 of 3 shapes are right, 2 or 3 of 4 (so a practice page has enough different problems)
      var ask = P.ask || 'equal', m = t.m, nr = P.all ? (m === 3 ? ri(r, 1, 2) : ri(r, 2, 3)) : 1;
      var rights = shuffle(r, [0, 1, 2, 3].slice(0, m)).slice(0, nr), opts = [], firstWrong = -1;
      for (var i = 0; i < m; i++) { var ok = rights.indexOf(i) >= 0; if (!ok && firstWrong < 0) firstWrong = i; opts.push(spOption5(r, t, ask, P, ok, i === firstWrong)); }
      return { ask: ask, opts: opts };
    },
    build: function (v, P) {
      var ask = v.ask, right = [], svgs = v.opts.map(function (o) { return eqShape(o.shape, o.sizes, o.shaded); });
      v.opts.forEach(function (o, i) { if (spRight5(ask, P, o)) right.push(i); });
      var L = right.map(function (i) { return 'ABCD'.charAt(i); });
      var words = P.words || (ask === 'nparts' ? 'with ' + (P.n || 4) + ' equal parts' : SP5_WORDS[ask]);
      if (P.all) words = words.replace(/\bshows\b/, 'show');
      var noun = P.noun || 'shape', prompt = P.all ? 'Circle all the ' + noun + 's ' + words + '.' : 'Circle the ' + noun + ' ' + words + '.';
      var check = ask === 'equal' || ask === 'nparts' ? 'Are the parts the same size?' : 'Are the parts equal? Count the shaded parts.';
      var whys = v.opts.map(function (o) { return !o.eq ? 'the parts are not equal' : ask === 'nparts' && o.n !== (P.n || 4) ? 'it has ' + o.n + ' parts' : o.k ? o.k + ' of ' + o.n + ' parts ' + (o.k === 1 ? 'is' : 'are') + ' shaded' : 'it has ' + o.n + ' equal parts'; });
      var steps = [{ text: check, change: whys.map(function (w, i) { return 'ABCD'.charAt(i) + ': ' + w; }).join('; '), say: 'Look at each shape.' },
        { text: 'Circle the right ' + (P.all ? noun + 's' : noun) + '.', change: L.join(', '), say: 'Circle ' + L.join(' and ') + '.' }];
      var core = { prompt: prompt, picture: optionsPic5(svgs), steps: steps, meta: { keyPicture: optionsPic5(svgs, right), ask: ask } };
      if (P.all) {
        core.ans = L; core.join = ', '; core.leak = 'joined'; core.line = L.length === 1 ? [L[0]] : [L.join(', '), L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1]];
        core.mistake = 'Circling a shape whose parts are not equal.';
      } else {
        core.ans = [L[0]];
        core.choices = { style: 'picture', items: v.opts.map(function (o, i) { return 'ABCD'.charAt(i); }), right: right[0], why: whys.map(function (w, i) { return i === right[0] ? '' : w + '.'; }) };
        core.mistake = 'Circling a shape whose parts are not equal.';
      }
      return core;
    }
  });

  // ================================================================ 5c. fractions_shade: color a fraction of a shape (Draw it)
  // The shape is cut into equal parts; the student colors. params.form:
  //   'color'   Color one half of the square. (no boxes: the key picture shows it colored; the teacher checks)
  //   'write'   Color three quarters of the circle. Write the fraction. (the fraction in boxes, the key picture colored)
  //   'split'   Split the square into 4 equal parts. Shade 1 part. Write the fraction. (an uncut shape; the fraction in boxes)
  //   'dec'     Shade 6 tenths. Write the decimal. (a bar of 10 or a hundred square; the decimal in a box)
  //   'same'    Shade the bottom bar to show the same amount. (a/b on the top bar; the bottom bar cut in c x b: []/cb)
  // params.fw: how the fraction is said: 'words' (one half, 1 quarter, three quarters), 'digits' (3/8), 'tenths' (6 tenths), 'dec' (0.35)
  // params.bar: the lesson's word for a bar (rectangle).
  var SH5 = {
    words: [{ fr: [1, 2], sh: ['square', 'bar', 'pie'] }, { fr: [1, 4], sh: ['grid2', 'bar', 'pie'] }, { fr: [3, 4], sh: ['grid2', 'bar', 'pie'] }],
    digits: [{ ds: [3, 4, 5], sh: ['bar', 'pie'] }, { ds: [6, 8], sh: ['bar', 'pie'] }, { ds: [10], sh: ['bar'] }, { ds: [100], sh: ['h100'] }],
    split: [{ ds: [2], sh: ['square', 'bar', 'pie'] }, { ds: [3], sh: ['bar', 'pie', 'square'] }, { ds: [4], sh: ['grid2', 'bar', 'pie'] }, { ds: [6, 8], sh: ['bar', 'pie'] }],
    dec: [{ ds: [10], sh: ['bar'] }, { ds: [100], sh: ['h100'] }],
    // (top parts, bottom parts in each): the bottom bar has 4 to 6, 8 or 9, 10 to 12, 15 to 18 parts
    same: [{ pairs: [[2, 2], [3, 2], [2, 3]] }, { pairs: [[4, 2], [3, 3], [2, 4]] }, { pairs: [[5, 2], [4, 3], [6, 2], [3, 4]] }, { pairs: [[5, 3], [4, 4], [6, 3]] }]
  };
  // round 10 (r6): 'line' (Draw 1 line. Split the rectangle into 2 equal parts.: an uncut shape; the key draws the line),
  // 'bars' (Shade 8/3 on the bars. Then convert.: params.dir 'toimp' for a mixed number; full bars first), and
  // 'same' with params.ask 'find' (Shade the bottom bar. Find a fraction equivalent to 1/3.).
  SH5.line = [{ ds: [2], sh: ['square', 'bar', 'pie'] }, { ds: [4], sh: ['grid2', 'bar', 'pie'] }, { ds: [3], sh: ['bar', 'pie'] }, { ds: [8], sh: ['bar', 'pie'] }];
  SH5.bars = [{ ds: [2, 3, 4], nb: 2 }, { ds: [3, 4, 5, 6], nb: 3 }, { ds: [4, 5, 6, 8], nb: 4 }];
  Object.keys(SH5).forEach(function (k) { SH5[k].forEach(function (t) { t.simple = 1; }); });
  var SH5_NOUN = { square: 'square', grid2: 'square', bar: 'bar', pie: 'circle', h100: 'hundred square' };
  function h100Pic5(k) {
    var s = '<g data-part="shape0" data-shape="h100">', c = 26;
    for (var j = 0; j < 10; j++) for (var i = 0; i < 10; i++) { var idx = j * 10 + i; s += '<rect x="' + (4 + j * c) + '" y="' + (4 + i * c) + '" width="' + c + '" height="' + c + '" fill="' + (idx < k ? BLUE : '#fff') + '" stroke="' + INK + '" stroke-width="1"/>'; }
    return svgWrap(10 * c + 8, 10 * c + 8, s + '<rect x="4" y="4" width="' + 10 * c + '" height="' + 10 * c + '" fill="none" stroke="' + INK + '" stroke-width="2.5"/></g>', 'a hundred square');
  }
  function shadePic5(shape, n, k) {
    if (shape === 'h100') return h100Pic5(k);
    var sh = []; for (var i = 0; i < k; i++) sh.push(i);
    return eqShape(shape, eqSizes(shape, n, true), sh);
  }
  var FRW5 = { '1/2': 'one half', '1/4': '1 quarter', '3/4': 'three quarters' };
  function sayFrac5(n, d, fw) {
    if (fw === 'words') return FRW5[n + '/' + d];
    if (fw === 'tenths') return n + (d === 10 ? ' tenths' : ' hundredths');
    if (fw === 'dec') return decOf5(q5(n, d), d === 100 ? 2 : 1);
    return n + '/' + d;
  }
  reg5('fractions_shade', {
    label: 'Draw it: color a fraction of a shape', grades: ['K', 'G1', 'G2', 'G3', 'G4'],
    tiers: function (P) { var f = P.form || 'color'; return f === 'line' ? SH5.line : f === 'bars' ? SH5.bars : f === 'split' ? SH5.split : f === 'dec' || P.fw === 'dec' || P.fw === 'tenths' ? SH5.dec : f === 'same' ? SH5.same : f === 'write' || P.fw === 'words' || (!P.fw && P.grade === 'G1') ? SH5.words : SH5.digits; },
    defaultTier: function () { return 1; },
    pick: function (r, t, P) {
      var form = P.form || 'color';
      if (form === 'bars') { var db = pick(r, t.ds), kb = ri(r, 1, db - 1); if (gcd(kb, db) > 1) kb = 1; return { form: form, d: db, w: t.nb - 1, k: kb }; }
      for (var tries = 0; tries < 400; tries++) {
        if (form === 'same') { var pr = pick(r, t.pairs); return { form: form, n: ri(r, 1, pr[0] - 1), d: pr[0], c: pr[1] }; }
        var shape = pick(r, t.sh), n, d;
        if (t.fr) { n = t.fr[0]; d = t.fr[1]; }
        else {
          d = pick(r, t.ds); n = form === 'split' ? 1 : ri(r, 1, d - 1);
          if (d === 100 && n % 10 === 0) continue;
          if (form !== 'split' && d !== 100 && n === 1 && d > 3 && r() < 0.6) continue;
        }
        if (shape === 'pie' && d > 8) shape = 'bar';
        if (shape === 'grid2' && d !== 4) shape = 'square';
        return { form: form, n: n, d: d, shape: shape };
      }
      throw new Error('fractions_shade');
    },
    build: function (v, P) {
      var form = v.form, fw = form === 'write' ? 'words' : P.fw || (form === 'dec' ? 'tenths' : P.grade === 'G1' ? 'words' : 'digits');
      if (form === 'bars') {
        var nb = v.w + 1, nI = v.w * v.d + v.k, toimp = P.dir === 'toimp', mx = v.w + ' ' + F(v.k, v.d);
        var stB = [{ text: 'Each bar is 1 whole: ' + v.d + ' ' + denWord(v.d) + '.', change: '1 = ' + F(v.d, v.d), say: 'Count the parts in one bar.' },
          { text: 'Shade ' + v.w + ' whole bars and ' + v.k + ' more ' + (v.k === 1 ? 'part.' : 'parts.'), change: nI + ' parts shaded', say: 'Fill the bars from the left.' },
          { text: toimp ? 'Count all the shaded parts.' : 'Count the whole bars and the parts left.', change: toimp ? mx + ' = ' + F(nI, v.d) : F(nI, v.d) + ' = ' + mx, say: toimp ? v.w + ' × ' + v.d + ' + ' + v.k + ' = ' + nI + '.' : nI + ' ÷ ' + v.d + ' = ' + v.w + ' r ' + v.k + '.' }];
        var core = { prompt: 'Shade ' + (toimp ? mx : F(nI, v.d)) + ' on the bars. Then convert.', frame: toimp ? mx + ' = []/' + v.d : F(nI, v.d) + ' = [] []/' + v.d, picture: bars(v.d, 0, nb), steps: stB,
          mistake: toimp ? F(v.w + v.k, v.d) + ' = added the whole number to the numerator.' : v.k + ' ' + F(v.w, v.d) + ' = the whole number and the remainder swapped.' };
        return out(core, toimp ? { ans: [String(nI)], format: 'number', text: F(nI, v.d) } : { ans: [String(v.w), String(v.k)], format: 'number', text: mx, leak: 'joined' }, { keyPicture: bars(v.d, nI, nb), d: v.d });
      }
      if (form === 'line') {
        var nounL = v.shape === 'bar' && P.bar ? P.bar : SH5_NOUN[v.shape], dL = v.d;
        var picL = v.shape === 'pie' ? svgWrap(248, 248, '<g data-part="shape0" data-shape="pie"><circle cx="124" cy="124" r="118" fill="#fff" stroke="' + INK + '" stroke-width="3"/></g>', 'a circle') : eqShape(v.shape === 'grid2' ? 'square' : v.shape, [1], []);
        var promptL = P.k ? (dL === 2 ? 'Draw a line to make 2 equal parts.' : 'Draw lines to make ' + dL + ' equal parts.')
          : dL === 2 ? 'Draw 1 line. Split the ' + nounL + (P.half ? ' in half.' : ' into 2 equal parts.') : 'Draw lines. Split the ' + nounL + ' into ' + dL + ' equal parts.';
        // the lines: a bar d − 1 across it; a circle d/2 through the middle (thirds: 3 from the center); a square 1 or 2 (a cross)
        var nLines = dL === 2 ? 1 : v.shape === 'bar' ? dL - 1 : v.shape === 'pie' ? (dL % 2 ? dL : dL / 2) : 2;
        var ansL = 'For example, ' + nLines + (nLines === 1 ? ' line' : ' lines') + (v.shape === 'pie' && dL % 2 ? ' from the center' : v.shape === 'bar' && dL > 2 ? ' across the bar' : ' through the middle') + ': ' + dL + ' equal parts';
        picL = picL.replace(/aria-label="[^"]*"/, 'aria-label="a shape to split into equal parts"');
        return { prompt: promptL, frame: '', picture: picL, ans: [],
          steps: [dL % 2 ? { text: 'Make ' + dL + ' parts the same size.', change: dL + ' equal parts', say: 'Equal parts are the same size.' } : { text: 'Find the middle of the ' + nounL + '.', change: 'the middle', say: 'Equal parts are the same size.' },
            { text: 'Draw ' + (nLines === 1 ? 'the line.' : 'the lines.'), change: ansL, say: 'Check: are all the parts the same size?' }],
          mistake: dL % 2 ? 'Drawing parts that are not the same size.' : 'A line away from the middle: the parts are not equal.',
          meta: { keyPicture: shadePic5(v.shape, dL, 0), check: 'teacher', answerText: ansL, checkNote: 'Teacher check: ' + ansL + ' (any line that makes ' + dL + ' equal parts is right).', d: dL } };
      }
      if (form === 'same' && P.ask === 'find') {
        var Bf = v.c * v.d, topF = barG('bar0', 4, 4, 460, 70, v.d, fillsK(v.d, v.n)), botF = barG('bar1', 4, 94, 460, 70, Bf, []);
        return out({
          prompt: 'Shade the bottom bar. Find a fraction equivalent to ' + F(v.n, v.d) + '.', frame: F(v.n, v.d) + ' = []',
          picture: svgWrap(468, 170, topF + botF, 'two fraction bars'),
          steps: [{ text: 'Each top part is ' + v.c + ' bottom parts.', change: v.d + ' × ' + v.c + ' = ' + Bf, say: 'Split each part into ' + v.c + '.' },
            { text: 'Shade ' + v.n + ' × ' + v.c + ' bottom parts.', change: v.n * v.c + ' parts', say: 'Shade the same amount.' },
            { text: 'Write the fraction.', change: F(v.n, v.d) + ' = ' + F(v.n * v.c, Bf), say: 'They are equivalent.' }],
          mistake: F(v.n, Bf) + ' = shaded only ' + v.n + ' small ' + (v.n === 1 ? 'part.' : 'parts.')
        }, ansFrac(v.n * v.c, Bf), { keyPicture: svgWrap(468, 170, topF + barG('bar1', 4, 94, 460, 70, Bf, fillsK(Bf, v.n * v.c)), 'two fraction bars') });
      }
      if (form === 'same') {
        var B = v.c * v.d, top = barG('bar0', 4, 4, 460, 70, v.d, fillsK(v.d, v.n)), bot = barG('bar1', 4, 94, 460, 70, B, []);
        var keyBot = barG('bar1', 4, 94, 460, 70, B, fillsK(B, v.n * v.c));
        return out({
          prompt: (P.lead || 'Shade the bottom bar to show the same amount.') + ' Complete.', frame: F(v.n, v.d) + ' = []/' + B,
          picture: svgWrap(468, 170, top + bot, 'two fraction bars'),
          steps: [{ text: 'Each top part is ' + v.c + ' bottom parts.', change: v.d + ' × ' + v.c + ' = ' + B, say: 'Split each part into ' + v.c + '.' },
            { text: 'Shade ' + v.n + ' × ' + v.c + ' bottom parts.', change: v.n * v.c + ' parts', say: 'Shade the same amount.' },
            { text: 'Write the fraction.', change: F(v.n, v.d) + ' = ' + F(v.n * v.c, B), say: 'They are equivalent.' }],
          mistake: F(v.n, B) + ' = shaded only ' + v.n + ' small parts.'
        }, { ans: [String(v.n * v.c)], format: 'number', text: String(v.n * v.c) }, { keyPicture: svgWrap(468, 170, top + keyBot, 'two fraction bars') });
      }
      // params.bar: the lesson's word for a bar ('rectangle'); the shape itself changes from problem to problem
      var noun = v.shape === 'bar' && P.bar ? P.bar : SH5_NOUN[v.shape], what = sayFrac5(v.n, v.d, fw);
      var pic = form !== 'split' ? shadePic5(v.shape, v.d, 0) : v.shape === 'pie' ? svgWrap(248, 248, '<g data-part="shape0" data-shape="pie"><circle cx="124" cy="124" r="118" fill="#fff" stroke="' + INK + '" stroke-width="3"/></g>', 'a circle') : eqShape(v.shape === 'grid2' ? 'square' : v.shape, [1], []);
      var key = shadePic5(v.shape, v.d, v.n);
      if (form === 'split') {
        return out({
          prompt: 'Split the ' + noun + ' into ' + v.d + ' equal parts. Shade 1 part. Write the fraction.', picture: pic, frame: '[]',
          steps: [{ text: 'Draw lines to make ' + v.d + ' equal parts.', change: v.d + ' equal parts', say: 'All the parts are the same size.' },
            { text: 'Shade 1 part.', change: '1 part shaded', say: 'Shade one part.' },
            { text: 'Write the fraction.', change: F(1, v.d), say: '1 out of ' + v.d + ' equal parts.' }],
          mistake: F(v.d, 1) + ' = wrote it upside down.'
        }, ansFrac(1, v.d), { keyPicture: key, d: v.d });
      }
      var steps = [{ text: 'Count the equal parts.', change: v.d + ' equal parts', say: 'The ' + noun + ' has ' + v.d + ' equal parts.' },
        { text: 'Color ' + v.n + (v.n === 1 ? ' part.' : ' parts.'), change: v.n + ' of ' + v.d + ' parts colored', say: what + ' is ' + v.n + ' of the ' + v.d + ' parts.' }];
      if (form === 'color') {
        return {
          prompt: (fw === 'dec' ? 'Shade the ' + noun + ' to show ' + what + '.' : (P.verb || 'Color') + ' ' + what + ' of the ' + noun + '.'), picture: pic, ans: [], steps: steps,
          mistake: 2 * v.n === v.d ? (v.d === 2 ? 'Coloring both parts: that is 1 whole.' : 'Coloring 1 part: that is ' + F(1, v.d) + ', not ' + F(v.n, v.d) + '.') : 'Coloring ' + (v.d - v.n) + (v.d - v.n === 1 ? ' part' : ' parts') + ': the parts left white, not the parts colored.',
          meta: { keyPicture: key, check: 'teacher', answerText: v.n + ' of ' + v.d + ' parts colored', checkNote: 'Teacher check: ' + v.n + ' of the ' + v.d + ' equal parts colored.', d: v.d }
        };
      }
      if (form === 'dec') {
        var dec = decOf5(q5(v.n, v.d), v.d === 100 ? 2 : 1);
        steps.push({ text: 'Write the decimal.', change: dec, say: what + ' is ' + dec + '.' });
        return out({ prompt: 'Shade ' + what + (v.d === 100 && fw === 'digits' ? ' of the hundred square' : '') + '. Write the decimal.', picture: pic, frame: '[]', steps: steps,
          mistake: (v.d === 10 || v.n > 9 ? '0.0' + v.n : '0.' + v.n) + ' = put the digits in the wrong place.' }, ansNum(dec), { keyPicture: key, d: v.d });
      }
      steps.push({ text: 'Write the fraction.', change: F(v.n, v.d), say: v.n + ' out of ' + v.d + ' equal parts.' });
      return out({ prompt: (P.verb || 'Color') + ' ' + what + ' of the ' + noun + '. Write the fraction.', picture: pic, frame: '[]', steps: steps,
        mistake: v.d - v.n === v.n ? F(v.d, v.n) + ' = the fraction upside down.' : F(v.d - v.n, v.d) + ' = the parts not colored.' }, ansFrac(v.n, v.d), { keyPicture: key, d: v.d });
    }
  });
  // ================================================================ 5d. fractions_circleall: circle all (or the one) that ...
  // A row of numbers, fractions, sums or words. params.kind says what to look for; params.one: circle the one right item
  // (a circle card, the items in place); else "Circle all": the items are lettered A, B, C ... in the frame and the
  // answer is the right letters (a writing line: "A, C" or "A and C").
  //   between (lo and hi), greater (params.rel 'less'), roundto, eqdec (numbers equal to 2.5), digit (numbers with
  //   4 thousandths), equiv (fractions equivalent to 6/9), ftype (params.what unit, nonunit, improper, mixed, simplest),
  //   sum (sums or differences that equal X; params.op '−'; params.rel 'gt': more than X; params.bond: pairs that make 1),
  //   same (all that are equal to 6 tenths, 1/2, 0.35; params.tform dec, frac, words: how the number is said),
  //   divten (all that equal 0.5: 5 ÷ 10, 50 ÷ 100, 5 tenths), whole (G2: the ones that are 1 whole: 4 quarters),
  //   max / min (params.one: the greater or smaller number; params.vals 'frac' for fractions).
  // params.lead: the lesson's own sentence, with {x} for the number ("Circle all the sums that equal {x}.").
  // Every kind has 3 tiers (small to big numbers); the solver reads the tier from the items.
  var CA5 = {
    between: [{ half: 0, dp: [1] }, { half: 0, dp: [1, 2] }, { half: 1, dp: [2] }],
    greater: [{ xdp: 1, dp: [1] }, { xdp: 1, dp: [1, 2] }, { xdp: 2, dp: [2, 3] }],
    roundto: [{ to: 0, dp: [1] }, { to: 0, dp: [1, 2] }, { to: 1, dp: [2] }],
    eqdec: [{ dp: 1, words: 0 }, { dp: 1, words: 1 }, { dp: 2, words: 1 }],
    digit: [{ p: 1 }, { p: 2 }, { p: 3 }],
    equiv: [{ k: 'unit' }, { k: 'non' }, { k: 'red' }],
    ftype: [{ hi: 4 }, { hi: 10 }, { hi: 12 }],
    sum: [{ ones: 0, dp: 1 }, { ones: 0, dp: 2 }, { ones: 1, dp: 2 }],
    same: [{ k: 'tenths' }, { k: 'hundredths' }, { k: 'simple' }],
    divten: [{ dp: 1, ones: 0 }, { dp: 1, ones: 1 }, { dp: 2, ones: 0 }],
    whole: [{ ds: [2, 4] }, { ds: [2, 3, 4], need: 3 }, { ds: [3, 5, 6, 8], need: 5 }],
    max: [{ n: 2, mix: 0 }, { n: 2, mix: 1 }, { n: 4, mix: 1 }]
  };
  CA5.min = CA5.max;
  Object.keys(CA5).forEach(function (k) { CA5[k].forEach(function (t) { t.simple = 1; }); });
  var CA5_DEF = { between: 0, greater: 1, roundto: 1, eqdec: 1, digit: 1, equiv: 1, ftype: 1, sum: 1, same: 0, divten: 0, whole: 1, max: 1, min: 1 };
  var DIGP5 = ['ones', 'tenths', 'hundredths', 'thousandths'];
  function dq5(u, dp) { return q5(u, Math.pow(10, dp)); }
  function ds5(u, dp) { return dstr(u, dp); }
  function roundU5(u, from, to) { var sh = Math.pow(10, from - to), rem = u % sh; return (u - rem) / sh + (rem * 2 >= sh ? 1 : 0); }
  function wordsOf5(a) { // 2.5 -> "2 and 5 tenths", 0.35 -> "35 hundredths", 3.07 -> "3 and 7 hundredths"
    var dp = a.d === 1 ? 0 : a.d <= 10 && 10 % a.d === 0 ? 1 : 2, u = a.n * Math.pow(10, dp) / a.d, w = Math.floor(u / Math.pow(10, dp)), f = u % Math.pow(10, dp);
    var part = f + ' ' + (dp === 1 ? (f === 1 ? 'tenth' : 'tenths') : (f === 1 ? 'hundredth' : 'hundredths'));
    return w ? w + ' and ' + part : part;
  }
  // the items of one kind: [{s, v (true: right), why}], the lead and the rule to check each item
  function caItems5(kind, r, t, P, nRight, nAll) {
    var good = [], bad = [], lead, rule, x, i, u, dp;
    var add = function (list, s, why) { if (good.concat(bad).some(function (o) { return o.s === s; })) return; list.push({ s: s, why: why }); };
    if (kind === 'between') {
      var lo = ri(r, 1, 8), loU = t.half ? lo * 10 + 5 : lo * 10, hiU = t.half ? lo * 10 + 10 : lo * 10 + 10;
      var L = ds5(loU, 1).replace(/\.0$/, ''), H = ds5(hiU, 1).replace(/\.0$/, '');
      for (i = 0; i < 80; i++) {
        dp = pick(r, t.dp); var sc = Math.pow(10, dp - 1);
        u = ri(r, (loU - 6) * sc, (hiU + 6) * sc); if (u % 10 === 0 && dp > 1) continue;
        var s = ds5(u, dp), q = dq5(u, dp), lq = dq5(loU, 1), hq = dq5(hiU, 1);
        if (qeq5(q, lq) || qeq5(q, hq)) continue;
        if (qcmp5(q, lq) > 0 && qcmp5(q, hq) < 0) add(good, s, ''); else add(bad, s, qcmp5(q, lq) < 0 ? s + ' is less than ' + L + '.' : s + ' is more than ' + H + '.');
      }
      lead = 'Circle all the numbers between ' + L + ' and ' + H + '.'; rule = 'Is it more than ' + L + ' and less than ' + H + '?';
      x = L + ' and ' + H;
    } else if (kind === 'greater') {
      var less = P.rel === 'less', xu = t.xdp === 1 ? ri(r, 11, 89) : ri(r, 101, 899);
      if (xu % 10 === 0) xu += 1;
      x = ds5(xu, t.xdp); var xq = dq5(xu, t.xdp);
      for (i = 0; i < 120; i++) {
        dp = pick(r, t.dp); var f = Math.pow(10, dp - t.xdp), w = ri(r, -12, 12);
        u = dp >= t.xdp ? xu * f + w * Math.max(1, f / 10 * ri(r, 1, 9)) : Math.round(xu / Math.pow(10, t.xdp - dp)) + ri(r, -2, 2);
        if (u <= 0 || (dp > 0 && u % 10 === 0)) continue;
        var s2 = ds5(u, dp), q2 = dq5(u, dp), c = qcmp5(q2, xq); if (c === 0) continue;
        if ((c > 0) !== less) add(good, s2, ''); else add(bad, s2, s2 + ' is ' + (c > 0 ? 'greater' : 'less') + ' than ' + x + '.');
      }
      // the trap: a longer number that is not bigger (2.48 and 2.5) and a shorter one that is (2.6)
      lead = 'Circle all the numbers ' + (less ? 'less' : 'greater') + ' than ' + x + '.'; rule = 'Compare the ones, then the tenths, then the hundredths.';
    } else if (kind === 'roundto') {
      var T = t.to === 0 ? ri(r, 2, 9) : ri(r, 11, 89), TU = T, sh = t.to === 0 ? 1 : 10;
      x = t.to === 0 ? String(T) : ds5(T, 1);
      for (i = 0; i < 120; i++) {
        dp = pick(r, t.dp); var sc2 = Math.pow(10, dp - t.to);
        u = ri(r, (TU - 1) * sc2 + 1, (TU + 1) * sc2 - 1); if (u % 10 === 0) continue;
        if (r() < 0.3) u = TU * sc2 + (r() < 0.5 ? -1 : 1) * sc2 / 2 + (dp > 1 && t.to === 0 && r() < 0.5 ? -1 : 0);
        if (u % 10 === 0 || u <= 0) continue;
        var s3 = ds5(u, dp), ro = roundU5(u, dp, t.to);
        if (ro === TU) add(good, s3, ''); else add(bad, s3, s3 + ' rounds to ' + (t.to === 0 ? String(ro) : ds5(ro, 1)) + '.');
      }
      lead = 'Circle all the numbers that round to ' + x + '.'; rule = t.to === 0 ? 'Look at the tenths digit. 5 or more rounds up.' : 'Look at the hundredths digit. 5 or more rounds up.';
      void sh;
    } else if (kind === 'eqdec') {
      var wq = ri(r, 1, 9), fd = t.dp === 1 ? ri(r, 1, 9) : ri(r, 1, 9) + (r() < 0.5 ? 0 : 10 * ri(r, 1, 9));
      var XU = wq * Math.pow(10, t.dp) + fd; x = ds5(XU, t.dp); var XQ = dq5(XU, t.dp);
      add(good, ds5(XU * 10, t.dp + 1), ''); add(good, ds5(XU * 100, t.dp + 2), '');
      if (t.words) add(good, wordsOf5(XQ), '');
      var fs = String(fd);
      [ds5(wq * Math.pow(10, t.dp + 1) + fd, t.dp + 1), ds5(wq * Math.pow(10, t.dp + 2) + fd, t.dp + 2), String(XU), ds5(XU, t.dp + 1), wq + fs.slice(0, 1) + '.' + fs.slice(1) + (fs.length === 1 ? '0' : '')]
        .forEach(function (s, j) { var q = /^\d+(\.\d+)?$/.test(s) ? qdec5(s) : null; if (q && !qeq5(q, XQ) && !bad.some(function (o) { return /^\d+(\.\d+)?$/.test(o.s) && qeq5(qdec5(o.s), q); })) add(bad, s, j < 2 ? 'a 0 moves the ' + fs + ' to a smaller place.' : s + ' is not ' + x + '.'); });
      lead = 'Circle all the numbers equal to ' + x + '.'; rule = 'Zeros at the end change nothing. Check each place.';
    } else if (kind === 'digit') {
      var D = ri(r, 1, 9), pl = t.p;
      for (i = 0; i < 120; i++) {
        var ndp = Math.max(pl, ri(r, 1, 3)), digs = [];
        for (var j = 0; j <= ndp; j++) digs.push(j === 0 ? (r() < 0.5 ? 0 : ri(r, 1, 9)) : ri(r, 0, 9));
        var at = r() < 0.5 ? pl : ri(r, 1, ndp); if (at === pl && good.length >= nRight) at = (pl % ndp) + 1;
        digs[at] = D; for (var j2 = 1; j2 <= ndp; j2++) if (j2 !== at && digs[j2] === D) digs[j2] = (D + 1) % 10;
        if (digs[ndp] === 0 && r() < 0.7) continue;
        var s4 = digs[0] + '.' + digs.slice(1).join('');
        if (at === pl) add(good, s4, ''); else add(bad, s4, 'the ' + D + ' is in the ' + DIGP5[at] + ' place.');
      }
      x = D + ' ' + DIGP5[pl];
      lead = 'Circle all the numbers with ' + x + '.'; rule = 'Find the ' + DIGP5[pl] + ' digit.';
    } else if (kind === 'equiv') {
      var a, b, k0 = 1;
      if (t.k === 'unit') { a = 1; b = ri(r, 2, 6); } else { b = ri(r, 3, 7); a = ri(r, 2, b - 1); if (gcd(a, b) > 1) a = 1 + (a % (b - 1)); while (gcd(a, b) > 1) a = a % (b - 1) + 1; if (a === 1) a = b - 1; }
      if (t.k === 'red') k0 = ri(r, 2, 3);
      x = (a * k0) + '/' + (b * k0);
      var ks = shuffle(r, [1, 2, 3, 4, 5].filter(function (k) { return k !== k0 && b * k <= 30; }));
      ks.forEach(function (k) { add(good, (a * k) + '/' + (b * k), ''); });
      var A0 = a * k0, B0 = b * k0;
      [[A0 + 1, B0 + 1], [A0 + 2, B0 + 2], [A0 * 2, B0], [A0, B0 * 2], [A0 + 1, B0], [B0, A0 * 2 > B0 ? A0 * 3 : A0 * 2], [a * 2 + 1, b * 2]].forEach(function (p) {
        if (p[0] > 0 && p[1] > 1 && p[0] * b !== p[1] * a) add(bad, p[0] + '/' + p[1], p[0] + '/' + p[1] + ' is not ' + a + '/' + b + ' in other parts.');
      });
      lead = 'Circle the fractions equivalent to ' + x + '.'; rule = 'Multiply or divide the top and bottom by the same number.';
    } else if (kind === 'ftype') {
      var what = P.what || 'unit';
      for (i = 0; i < 200; i++) {
        var hi = what === 'simplest' ? [6, 10, 12][CA5.ftype.indexOf(t)] : t.hi, dd = ri(r, 2, hi), nn = what === 'improper' ? ri(r, 1, 2 * dd) : what === 'mixed' ? ri(r, 1, dd - 1) : ri(r, 1, dd - 1);
        if (r() < 0.25) dd = ri(r, Math.max(2, hi - 1), hi);
        var s5 = nn + '/' + dd, isR;
        if (what === 'mixed') { if (r() < 0.5) { var wm = ri(r, 1, 3); if (nn >= dd) continue; s5 = wm + ' ' + nn + '/' + dd; isR = true; } else { nn = ri(r, dd + 1, 3 * dd); if (nn % dd === 0) continue; s5 = nn + '/' + dd; isR = false; } }
        else if (what === 'unit') { if (r() < 0.45) { nn = 1; s5 = '1/' + dd; } isR = nn === 1; }
        else if (what === 'nonunit') { if (r() < 0.4) { nn = 1; s5 = '1/' + dd; } isR = nn > 1; }
        else if (what === 'simplest') { if (nn >= dd) continue; if (r() < 0.6) { var km = ri(r, 2, 3); if (dd * km > hi) continue; nn *= km; dd *= km; s5 = nn + '/' + dd; } isR = gcd(nn, dd) === 1; }
        else { if (nn === dd && r() < 0.5) continue; isR = nn >= dd; }
        if (isR) add(good, s5, ''); else add(bad, s5, what === 'unit' ? 'the numerator is not 1.' : what === 'nonunit' ? 'the numerator is 1.' : what === 'improper' ? 'the numerator is less than the denominator.' : what === 'mixed' ? 'it is an improper fraction.' : nn + ' and ' + dd + ' can both be divided by ' + gcd(nn, dd) + '.');
      }
      var W5 = { unit: 'unit fraction', nonunit: 'non-unit fraction', improper: 'improper fraction', mixed: 'mixed number', simplest: 'fraction in its simplest form' };
      lead = P.one ? 'Circle the ' + W5[what] + '.' : 'Circle all the ' + W5[what].replace('fraction in its simplest form', 'fractions in their simplest form').replace(/(fraction|number)$/, '$1s') + '.';
      // round 10: params.hint (the prerequisite says what it is first): A unit fraction has 1 on top. Circle the unit fractions.
      if (P.hint && what === 'unit' && !P.one) lead = 'A unit fraction has 1 on top. Circle the unit fractions.';
      if (P.hint && what === 'nonunit' && !P.one) lead = 'A non-unit fraction has more than 1 on top. Circle them.';
      rule = { unit: 'Is the numerator 1?', nonunit: 'Is the numerator more than 1?', improper: 'Is the numerator equal to or more than the denominator?', mixed: 'Is there a whole number and a fraction?', simplest: 'Is 1 the only common factor?' }[what];
      x = what;
    } else if (kind === 'sum') {
      var op = P.op === '−' ? '−' : '+', gt = P.rel === 'gt', bond = !!P.bond, sc5 = Math.pow(10, t.dp), XU5;
      if (bond) XU5 = (t.ones ? 10 : 1) * sc5; else if (gt) XU5 = (t.ones ? ri(r, 2, 9) : 1) * sc5; else XU5 = t.ones ? ri(r, 2, 9) * sc5 + (t.dp === 2 ? 10 * ri(r, 1, 9) : ri(r, 1, 9)) : (t.dp === 2 ? 10 * ri(r, 3, 9) : ri(r, 3, 9));
      if (op === '−' && !t.ones) XU5 = t.dp === 2 ? 10 * ri(r, 3, 9) : ri(r, 3, 9);
      x = trim0(ds5(XU5, t.dp));
      var XQ5 = dq5(XU5, t.dp), mk = function (p1, p2) { return op === '+' ? qa5(p1, p2) : qs5(p1, p2); };
      for (i = 0; i < 200; i++) {
        var da = pick(r, t.dp === 1 ? [1] : [1, 2]), db = pick(r, t.dp === 1 ? [1] : [1, 2]); if (t.dp === 2 && da === 1 && db === 1) da = 2;
        var target = gt ? XU5 + (r() < 0.5 ? 1 : -1) * ri(r, 1, 3) * (sc5 / 10) : XU5, ua, ub;
        if (op === '+') { ua = ri(r, 1, Math.floor(target * Math.pow(10, da - t.dp)) - 1); var rest = qs5(dq5(target, t.dp), dq5(ua, da)); if (rest.n <= 0) continue; ub = rest.n * Math.pow(10, db) / rest.d; if (ub % 1) continue; }
        else { ub = ri(r, 1, Math.floor(target * Math.pow(10, db - t.dp)) * 2); var tot = qa5(dq5(target, t.dp), dq5(ub, db)); ua = tot.n * Math.pow(10, da) / tot.d; if (ua % 1) continue; }
        // the real slips: one tenth (hundredth) off, or a digit in the wrong place (0.3 for 0.03)
        if (r() < 0.5) { if (t.dp === 2 && db === 1 && r() < 0.5) db = 2; else ub += (r() < 0.5 ? 1 : -1) * (db === 2 && t.dp === 1 ? 10 : 1); }
        if (ua <= 0 || ub <= 0 || ua % 10 === 0 || ub % 10 === 0) continue;
        var e = ds5(ua, da) + ' ' + op + ' ' + ds5(ub, db), v = mk(dq5(ua, da), dq5(ub, db));
        if (v.n <= 0) continue;
        var ok5 = gt ? qcmp5(v, XQ5) > 0 : qeq5(v, XQ5), vs = trim0(decOf5(v, 0));
        if (ok5) add(good, e, ''); else add(bad, e, e + ' = ' + vs + '.');
      }
      lead = bond ? 'Circle all the pairs that make ' + x + '.' : gt ? 'Circle all the sums that are more than ' + x + '.' : op === '−' ? 'Circle all the calculations with the answer ' + x + '.' : 'Circle all the sums that equal ' + x + '.';
      rule = 'Work out each one. Line up the places.';
    } else if (kind === 'same') {
      var tf = P.tform || 'dec', V, rights = [], wrongs = [];
      if (t.k === 'tenths') { var k1 = ri(r, 1, 9); V = q5(k1, 10); rights = [k1 + '/10', '0.' + k1, k1 + '0/100', k1 + (k1 === 1 ? ' tenth' : ' tenths'), k1 + '0 hundredths']; wrongs = [k1 + '/100', '0.0' + k1, k1 + (k1 === 1 ? ' hundredth' : ' hundredths'), String(k1), k1 + '0']; }
      else if (t.k === 'hundredths') { var h1 = ri(r, 11, 99); if (h1 % 10 === 0) h1++; var hs = String(h1); V = q5(h1, 100); rights = [hs + '/100', '0.' + hs, hs + ' hundredths', '0.' + hs + '0']; wrongs = [hs + '/10', hs.charAt(0) + '.' + hs.charAt(1), '0.0' + hs, hs + ' tenths', hs]; }
      else { var sv = pick(r, [[1, 2], [1, 4], [3, 4], [1, 5], [2, 5]]); V = q5(sv[0], sv[1]); var u2 = V.n * 100 / V.d, s2d = decOf5(V, 1); rights = [sv[0] + '/' + sv[1], s2d, u2 + '/100', (u2 % 10 ? '' : u2 / 10 + '/10')].filter(Boolean); wrongs = ['0.' + sv[1], '0.' + sv[0] + sv[1], sv[0] + '.' + sv[1], sv[1] + '/10', '0.' + sv[0]]; }
      var own = tf === 'frac' || t.k === 'simple' ? rights[0] : tf === 'words' ? rights.filter(function (s) { return /tenth|hundredth/.test(s); })[0] || rights[0] : rights[1];
      x = own;
      rights.forEach(function (s) { if (s !== own) add(good, s, ''); });
      wrongs.forEach(function (s) { add(bad, s, s + ' is a different number.'); });
      lead = 'Circle all that are equal to ' + x + '.'; rule = 'Change each one to a decimal. Compare.';
    } else if (kind === 'divten') {
      var XU6 = t.dp === 1 ? (t.ones ? ri(r, 1, 9) * 10 + ri(r, 1, 9) : ri(r, 1, 9)) : ri(r, 11, 99), Xq6;
      if (t.dp === 2 && XU6 % 10 === 0) XU6++;
      x = ds5(XU6, t.dp); Xq6 = dq5(XU6, t.dp);
      var w6 = Math.floor(XU6 / Math.pow(10, t.dp)), f6 = XU6 % Math.pow(10, t.dp);
      add(good, XU6 + ' ÷ ' + Math.pow(10, t.dp), ''); add(good, XU6 * 10 + ' ÷ ' + Math.pow(10, t.dp + 1), '');
      if (t.ones) add(good, w6 + ' + ' + ds5(f6, 1), ''); else add(good, wordsOf5(Xq6), '');
      add(bad, XU6 + ' ÷ ' + Math.pow(10, t.dp + 1), XU6 + ' ÷ ' + Math.pow(10, t.dp + 1) + ' = ' + decOf5(dq5(XU6, t.dp + 1), 0) + '.');
      add(bad, XU6 * 10 + ' ÷ ' + Math.pow(10, t.dp), XU6 * 10 + ' ÷ ' + Math.pow(10, t.dp) + ' = ' + decOf5(dq5(XU6 * 10, t.dp), 0) + '.');
      add(bad, ds5(XU6, t.dp + 1), ds5(XU6, t.dp + 1) + ' is ten times smaller.');
      var rev = String(XU6).split('').reverse().join(''); if (rev !== String(XU6) && rev.charAt(0) !== '0') add(bad, rev + ' ÷ ' + Math.pow(10, t.dp), 'the digits are swapped.');
      lead = 'Circle all that equal ' + x + '.'; rule = '÷ 10 moves the digits 1 place right; ÷ 100 moves 2.';
    } else if (kind === 'whole') {
      for (i = 0; i < 100; i++) {
        var d7 = pick(r, t.ds), n7 = r() < 0.5 ? d7 : ri(r, 1, d7 + 1);
        if (n7 === 0) continue;
        var s7 = partWord5(n7, d7);
        if (n7 === d7) add(good, s7, ''); else add(bad, s7, n7 < d7 ? 'it needs ' + d7 + ' ' + PLW5[d7][1] + '.' : 'it is more than 1 whole.');
      }
      lead = 'Circle all the ones that are 1 whole.'; rule = 'Are all the parts there? The top and bottom match.'; x = '1';
    } else { // max, min
      var isMax = kind === 'max', fr = P.vals === 'frac', vals = [];
      for (i = 0; i < 200 && vals.length < 8; i++) {
        var item;
        if (fr) { var dF = ri(r, 3, 12), nF = t.mix ? (r() < 0.5 ? 1 : ri(r, 1, dF - 1)) : ri(r, 1, dF - 1); if (!t.mix && vals.length) { dF = vals[0].d; nF = ri(r, 1, dF - 1); } if (t.mix && t.n === 2 && vals.length) { nF = vals[0].n; if (dF === vals[0].d) continue; } item = { s: nF + '/' + dF, q: q5(nF, dF), n: nF, d: dF }; }
        else { var dpv = t.mix ? ri(r, 1, 2) : 2, base = vals.length ? vals[0].u0 : ri(r, 1, 9); var uu = base * Math.pow(10, dpv) + ri(r, 1, Math.pow(10, dpv) - 1); if (dpv > 1 && uu % 10 === 0) continue; item = { s: ds5(uu, dpv), q: dq5(uu, dpv), u0: base, dp: dpv }; }
        if (vals.some(function (o) { return qeq5(o.q, item.q); })) continue;
        vals.push(item);
      }
      if (t.mix && !fr && t.n === 2) { vals = vals.filter(function (o) { return o.dp === 1; }).slice(0, 1).concat(vals.filter(function (o) { return o.dp === 2; }).slice(0, 1)); }
      vals = vals.slice(0, t.n);
      var best = vals.slice().sort(function (p1, p2) { return isMax ? qcmp5(p2.q, p1.q) : qcmp5(p1.q, p2.q); })[0];
      vals.forEach(function (o) { if (o === best) add(good, o.s, ''); else add(bad, o.s, o.s + ' is ' + (isMax ? 'less' : 'greater') + ' than ' + best.s + '.'); });
      var noun = fr ? 'fraction' : 'number';
      lead = t.n > 2 ? 'Circle the ' + (isMax ? 'greatest ' : 'smallest ') + noun + '.' : 'Circle the ' + (isMax ? 'greater ' : 'smaller ') + noun + '.';
      rule = fr ? 'Compare the fractions.' : 'Compare the ones, then the tenths, then the hundredths.'; x = '';
    }
    return { good: good, bad: bad, lead: lead, rule: rule, x: x };
  }
  function caCheck5(kind, t, items, P) { // the tier's own mark is there (the solver reads the tier from it)
    var ss = items.map(function (o) { return o.s; }), dps = ss.map(function (s) { return /\d\.(\d+)/.test(s) ? /\d\.(\d+)/.exec(s)[1].length : 0; });
    var mx = Math.max.apply(null, dps);
    if (kind === 'between' || kind === 'greater' || kind === 'roundto') return mx === t.dp[t.dp.length - 1] && (kind !== 'greater' || ss.some(function (s, i) { return dps[i] !== mx; }) || t.dp.length === 1);
    if (kind === 'sum') return t.dp === 1 || ss.some(function (s) { return /\.\d\d/.test(s); });
    if (kind === 'ftype') { var B5 = P.what === 'simplest' ? [6, 10, 12] : [4, 10, 12], ti = CA5.ftype.indexOf(t), den = function (s) { return +/\/(\d+)$/.exec(s)[1]; };
      return ss.some(function (s) { return ti === 0 || den(s) > B5[ti - 1]; }) && ss.every(function (s) { return den(s) <= B5[ti]; }); }
    if (kind === 'eqdec') return !t.words || ss.some(function (s) { return / and |tenth|hundredth/.test(s); });
    if (kind === 'whole') return !t.need || ss.some(function (s) { return t.need === 3 ? /third/.test(s) : /fifth|sixth|eighth/.test(s); });
    return true;
  }
  // an item of kind 'same' as a rational: 0.4, 4/10, 4 tenths, 40 hundredths, 40
  function sameVal5(s) { var m = /^(\d+) (tenth|hundredth)s?$/.exec(s); return m ? q5(+m[1], m[2] === 'tenth' ? 10 : 100) : qdec5frac5(s); }
  // params.ask 'which': the lesson asks "Which number is greater? Circle it." / "Which are equal to 0.7? Circle all that apply."
  function whichLead5(lead) {
    var m;
    if ((m = /^Circle the (greater|smaller|greatest|smallest) (number|fraction)\.$/.exec(lead))) return 'Which ' + m[2] + ' is ' + (/est$/.test(m[1]) ? 'the ' : '') + m[1] + '? Circle it.';
    if ((m = /^Circle the number (greater|less) than (.+)\.$/.exec(lead))) return 'Which number is ' + m[1] + ' than ' + m[2] + '? Circle it.';
    if ((m = /^Circle the number with (.+)\.$/.exec(lead))) return 'Which number has ' + m[1] + '? Circle it.';
    if ((m = /^Circle all that are equal to (.+)\.$/.exec(lead))) return 'Which are equal to ' + m[1] + '? Circle all that apply.';
    if ((m = /^Circle all the numbers that round to (.+)\.$/.exec(lead))) return 'Which numbers round to ' + m[1] + '? Circle all that apply.';
    return lead;
  }
  reg5('fractions_circleall', {
    label: 'Circle all (or the one): numbers, fractions, sums', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: function (P) { return CA5[P.kind] || CA5.between; },
    defaultTier: function (P) { return CA5_DEF[P.kind] || 0; },
    pick: function (r, t, P) {
      var kind = CA5[P.kind] ? P.kind : 'between', one = !!P.one || kind === 'max' || kind === 'min';
      for (var tries = 0; tries < 300; tries++) {
        var nAll = one ? (kind === 'max' || kind === 'min' ? t.n : ri(r, 3, 4)) : ri(r, 4, 5), nRight = one ? 1 : ri(r, 2, Math.min(3, nAll - 2));
        if (P.bond && !one) nRight = 2;
        var c = caItems5(kind, r, t, P, nRight, nAll);
        // circle one: no two wrong items are the same amount (4/10 and 0.4), so none can be left out for that
        if (one && c.bad.concat(c.good).every(function (o) { return kind === 'same' || /^\d+\.\d+$/.test(o.s); })) {
          var uniq5 = function (o, i, all) { return !all.slice(0, i).some(function (q) { return qeq5(sameVal5(q.s), sameVal5(o.s)); }); };
          c.bad = (kind === 'same' ? shuffle(r, c.bad) : c.bad).filter(uniq5);
        }
        if (c.good.length < nRight || c.bad.length < nAll - nRight) continue;
        var g = shuffle(r, c.good).slice(0, nRight), b = shuffle(r, c.bad).slice(0, nAll - nRight);
        if (kind === 'max' || kind === 'min') { g = c.good; b = c.bad; }
        var items = shuffle(r, g.concat(b));
        if (!caCheck5(kind, t, items, P)) continue;
        items.forEach(function (o) { o.ok = g.indexOf(o) >= 0; });
        return { kind: kind, one: one, items: items, lead: c.lead, rule: c.rule, x: c.x };
      }
      throw new Error('fractions_circleall: ' + kind);
    },
    build: function (v, P) {
      var lead = P.lead && v.x && P.lead.indexOf('{x}') >= 0 ? P.lead.replace('{x}', v.x) : v.lead;
      if (v.one) lead = lead.replace(/^Circle all the numbers that round /, 'Circle the number that rounds ').replace(/^Circle all the numbers /, 'Circle the number ').replace(/^Circle all the calculations /, 'Circle the calculation ').replace(/^Circle the fractions /, 'Circle the fraction ').replace(/^Circle all that are /, 'Circle the one that is ').replace(/^Circle all that equal /, 'Circle the one that equals ').replace(/^Circle all the (sum|pair|calculation)s that (equal|make|are)/, function (m0, a, b) { return 'Circle the ' + a + ' that ' + { equal: 'equals', make: 'makes', are: 'is' }[b]; });
      if (P.ask === 'which') lead = whichLead5(lead);
      var right = [], L = 'ABCDE';
      v.items.forEach(function (o, i) { if (o.ok) right.push(i); });
      // a wrong item's reason, said about the item ("it is less than 7."): the key shows it after the item
      var whys = v.items.map(function (o) { return o.ok ? '' : (o.why.indexOf(o.s + ' ') === 0 ? 'it ' + o.why.slice(o.s.length + 1).replace(/^= /, 'is ') : o.why); });
      if (v.one) {
        var it = v.items[right[0]].s;
        return {
          prompt: lead, ans: [it], picture: '',
          choices: { style: 'circle', items: v.items.map(function (o) { return o.s; }), right: right[0], why: whys },
          steps: [{ text: v.rule.split('. ')[0].replace(/([^?.])$/, '$1.'), change: v.items.map(function (o) { return o.s + (o.ok ? ' yes' : ' no'); }).join('; '), say: v.rule },
            { text: 'Circle the right one.', change: it, say: 'Circle ' + it + '.' }],
          mistake: whys.filter(Boolean)[0] || 'Circling the first one.', meta: { kind: v.kind }
        };
      }
      var letters = right.map(function (i) { return L.charAt(i); });
      return {
        prompt: lead + ' Write the letters.', frame: v.items.map(function (o, i) { return L.charAt(i) + ')  ' + o.s; }).join(';      '), picture: '',
        ans: letters, join: ', ', leak: 'joined', line: [letters.join(', '), letters.slice(0, -1).join(', ') + ' and ' + letters[letters.length - 1]],
        steps: [{ text: v.rule.split('. ')[0].replace(/([^?.])$/, '$1.'), change: v.items.map(function (o, i) { return L.charAt(i) + (o.ok ? ' yes' : ' no'); }).join(', '), say: v.rule },
          { text: 'Write the letters of the right ones.', change: letters.join(', '), say: 'Circle ' + letters.join(' and ') + '.' }],
        mistake: (function () { var w = v.items.filter(function (o) { return !o.ok; })[0]; return 'Circling ' + w.s + ': ' + whys[v.items.indexOf(w)]; })(), meta: { kind: v.kind }
      };
    }
  });
  // ================================================================ 5e. fractions_scale: multiplication as scaling (G5)
  // Do not multiply: is f × n greater or less than n? params.form:
  //   'gl'   Circle. Is 1/2 × 6 greater or less than 6? (greater / less)
  //   'cmp'  Compare. Do not multiply. Circle <, > or =.  3/4 × 8 ○ 8
  //   'one'  Circle. Is 5/4 greater or less than 1? (the factor alone)
  //   'prod' Circle the product that is greater than 15.  3/4 × 15   5/3 × 15   1/10 × 15
  // Tiers (the factor): a whole number, a unit fraction, a non-unit fraction less than 1, a fraction equal to or more than 1.
  var SC5 = [{ f: 'whole' }, { f: 'unit' }, { f: 'proper' }, { f: 'big' }];
  var SC5_PROD = [{ f: 'whole' }, { f: 'big' }];
  SC5.concat(SC5_PROD).forEach(function (t) { t.simple = 1; });
  function scFactor5(r, f, P) {
    for (var i = 0; i < 100; i++) {
      var d = ri(r, 2, 10), n;
      if (f === 'whole') return { s: String(ri(r, 2, 5)), q: q5(ri(r, 2, 5), 1) };
      if (f === 'unit') n = 1;
      else if (f === 'proper') { n = ri(r, 2, d - 1); if (gcd(n, d) > 1) continue; }
      else { n = P.form === 'cmp' && r() < 0.25 ? d : ri(r, d + 1, 2 * d - 1); if (n !== d && gcd(n, d) > 1) continue; if (d > 6) continue; }
      return { s: n + '/' + d, q: q5(n, d) };
    }
    throw new Error('fractions_scale: factor');
  }
  reg5('fractions_scale', {
    label: 'Multiplication as scaling: greater or less without multiplying', grades: ['G5'],
    tiers: function (P) { var f = P.form || 'gl'; return f === 'prod' ? SC5_PROD : f === 'one' ? SC5.slice(1) : SC5; },
    defaultTier: function (P) { return (P.form || 'gl') === 'prod' ? 1 : 1; },
    pick: function (r, t, P) {
      var form = P.form || 'gl';
      for (var tries = 0; tries < 300; tries++) {
        if (form === 'prod') {
          var N = 3 * ri(r, 2, 8), right = scFactor5(r, t.f, P), w1 = scFactor5(r, 'unit', P), w2 = scFactor5(r, 'proper', P);
          if (t.f === 'whole') { w2 = scFactor5(r, 'unit', P); if (w2.s === w1.s) continue; }
          if (right.q.n === right.q.d || w1.s === w2.s) continue;
          return { form: form, n: N, fs: shuffle(r, [right, w1, w2]), right: right.s };
        }
        var fa = scFactor5(r, t.f, P), n = form === 'one' ? 1 : ri(r, 2, 12) * (fa.q.d > 1 ? fa.q.d : 1);
        if (form === 'gl' && fa.q.n === fa.q.d) continue;
        if (form === 'one' && t.f === 'big' && fa.q.n === fa.q.d) continue;
        if (n > 60) continue;
        return { form: form, f: fa, n: n };
      }
      throw new Error('fractions_scale');
    },
    build: function (v, P) {
      if (v.form === 'prod') {
        var items = v.fs.map(function (f) { return f.s + ' × ' + v.n; }), ri0 = v.fs.map(function (f) { return f.s; }).indexOf(v.right);
        return {
          prompt: 'Circle the product that is greater than ' + v.n + '.', ans: [items[ri0]], picture: '',
          choices: { style: 'circle', items: items, right: ri0, why: v.fs.map(function (f, i) { return i === ri0 ? '' : f.s + ' is less than 1, so the product is less than ' + v.n + '.'; }) },
          steps: [{ text: 'Is each number more than 1?', change: v.fs.map(function (f) { return f.s + (qcmp5(f.q, q5(1, 1)) > 0 ? ' > 1' : ' < 1'); }).join(', '), say: 'Compare each number with 1.' },
            { text: 'More than 1 makes ' + v.n + ' greater.', change: items[ri0], say: 'Circle ' + items[ri0] + '.' }],
          mistake: 'Picking the biggest denominator.', meta: { form: v.form }
        };
      }
      var c = qcmp5(v.f.q, q5(1, 1)), rel = c > 0 ? 'greater' : c < 0 ? 'less' : 'equal', ex = v.f.s + ' × ' + v.n;
      var why1 = v.f.s + (c > 0 ? ' is more than 1' : c < 0 ? ' is less than 1' : ' is equal to 1');
      var steps = [{ text: 'Compare ' + v.f.s + ' with 1.', change: v.f.s + (c > 0 ? ' > 1' : c < 0 ? ' < 1' : ' = 1'), say: why1 + '.' }];
      if (v.form === 'cmp') {
        var sym = c > 0 ? '>' : c < 0 ? '<' : '=', it = ['<', '>', '='];
        steps.push({ text: 'So the product is ' + (c ? rel + ' than ' : 'equal to ') + v.n + '.', change: ex + ' ' + sym + ' ' + v.n, say: 'Circle ' + sym + '.' });
        return {
          prompt: 'Compare. Do not multiply. Circle <, > or =.', frame: ex + ' ○ ' + v.n, ans: [sym], picture: '',
          choices: { style: 'circle', items: it, right: it.indexOf(sym), why: it.map(function (s) { return s === sym ? '' : why1 + ', so the product is ' + (c ? rel + ' than ' : 'equal to ') + v.n + '.'; }) },
          steps: steps, mistake: 'Thinking multiplying always makes a number greater.', meta: { form: v.form }
        };
      }
      var subj = v.form === 'one' ? v.f.s : ex, gl = ['greater', 'less'];
      steps.push({ text: v.form === 'one' ? 'So it is ' + rel + ' than 1.' : 'So the product is ' + rel + ' than ' + v.n + '.', change: rel, say: 'Circle ' + rel + '.' });
      return {
        prompt: 'Circle. Is ' + subj + ' greater or less than ' + v.n + '?', ans: [rel], picture: '',
        choices: { style: 'circle', items: gl, right: gl.indexOf(rel), why: gl.map(function (s) { return s === rel ? '' : why1 + '.'; }) },
        steps: steps, mistake: 'Thinking multiplying always makes a number greater.', meta: { form: v.form }
      };
    }
  });

  // ================================================================ 5f. fractions_grid: rows and columns of squares (G2)
  // A rectangle cut into rows and columns of same-size squares. params.form:
  //   'count' Count the rows. Count the squares in one row. Count all the squares.  [] rows  [] in each row  [] squares
  //   'all'   Count the squares. (one box)
  //   'draw'  1. Draw lines to make 2 rows and 3 columns. 2. Count the squares. (an empty rectangle; params.part 'across'
  //           or 'down': the lines one way are drawn, the student draws the rows or the columns)
  //   'same'  Are these same-size squares? Circle. (Yes / No: one row or column is a little wider)
  // Tiers: 4 to 6 squares, 8 to 12, 15 to 20.
  var GR5 = [{ lo: 4, hi: 6 }, { lo: 8, hi: 12 }, { lo: 15, hi: 20 }];
  GR5.forEach(function (t) { t.simple = 1; });
  // the rectangle: xs, ys are the line positions (equal steps, or one step wider); lines: which inner lines are drawn
  function gridPic5(xs, ys, inner) {
    var s = '<g data-part="grid">', W = xs[xs.length - 1], H = ys[ys.length - 1], i;
    if (inner) {
      for (i = 1; i < xs.length - 1; i++) if (inner.down) s += '<line data-line="down" x1="' + f2(10 + xs[i]) + '" y1="10" x2="' + f2(10 + xs[i]) + '" y2="' + f2(10 + H) + '" stroke="' + INK + '" stroke-width="2.5"/>';
      for (i = 1; i < ys.length - 1; i++) if (inner.across) s += '<line data-line="across" x1="10" y1="' + f2(10 + ys[i]) + '" x2="' + f2(10 + W) + '" y2="' + f2(10 + ys[i]) + '" stroke="' + INK + '" stroke-width="2.5"/>';
    }
    s += '<rect x="10" y="10" width="' + f2(W) + '" height="' + f2(H) + '" fill="none" stroke="' + INK + '" stroke-width="3"/></g>';
    return svgWrap(W + 20, H + 20, s, 'a rectangle');
  }
  function steps5(n, c) { var a = [0]; for (var i = 1; i <= n; i++) a.push(i * c); return a; }
  reg5('fractions_grid', {
    label: 'Rows and columns of same-size squares', grades: ['G2'],
    tiers: function () { return GR5; },
    defaultTier: function () { return 1; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 300; tries++) {
        var rows = ri(r, 2, 5), cols = ri(r, 2, 5);
        if (rows * cols < t.lo || rows * cols > t.hi) continue;
        var wide = (P.form === 'same' && r() < 0.5) ? { dir: pick(r, ['col', 'row']), at: 0 } : null;
        if (wide) wide.at = ri(r, 0, (wide.dir === 'col' ? cols : rows) - 1);
        return { form: P.form || 'count', rows: rows, cols: cols, wide: wide, part: P.part || '' };
      }
      throw new Error('fractions_grid');
    },
    build: function (v, P) {
      var c = Math.min(70, Math.floor(380 / Math.max(v.rows, v.cols))), xs = steps5(v.cols, c), ys = steps5(v.rows, c), N = v.rows * v.cols;
      var full = gridPic5(xs, ys, { down: 1, across: 1 });
      var count = [{ text: 'Count the rows.', change: v.rows + ' rows', say: 'There are ' + v.rows + ' rows.' },
        { text: 'Count the squares in one row.', change: v.cols + ' in each row', say: v.cols + ' squares in each row.' },
        { text: 'Count all the squares.', change: v.rows + ' × ' + v.cols + ' = ' + N, say: v.rows + ' rows of ' + v.cols + ' is ' + N + '.' }];
      if (v.form === 'same') {
        if (v.wide) {
          var add = Math.round(c * 0.45), shift = function (a, k) { return a.map(function (x, i) { return i > k ? x + add : x; }); };
          if (v.wide.dir === 'col') xs = shift(xs, v.wide.at); else ys = shift(ys, v.wide.at);
        }
        var eq = !v.wide, it = ['Yes', 'No'];
        return {
          prompt: 'Are these same-size squares? Circle.', ans: [eq ? 'Yes' : 'No'], picture: gridPic5(xs, ys, { down: 1, across: 1 }),
          choices: { style: 'circle', items: it, right: eq ? 0 : 1, why: eq ? ['', 'all the squares are the same size.'] : ['one ' + (v.wide.dir === 'col' ? 'column' : 'row') + ' is wider.', ''] },
          steps: [{ text: 'Look at each row and each column.', change: eq ? 'all the same width' : 'one ' + (v.wide.dir === 'col' ? 'column' : 'row') + ' is wider', say: 'Check the sizes.' },
            { text: 'Circle Yes or No.', change: eq ? 'Yes' : 'No', say: eq ? 'They are the same size.' : 'They are not the same size.' }],
          mistake: 'Saying yes because the shape is cut into parts.', meta: { form: v.form, n: N }
        };
      }
      if (v.form === 'draw') {
        var pr = v.part === 'across' ? '1. Draw the lines across to make ' + v.rows + ' rows. 2. Count the squares.' : v.part === 'down' ? '1. Draw the lines down to make ' + v.cols + ' columns. 2. Count the squares.'
          : '1. Draw lines to make ' + v.rows + ' rows and ' + v.cols + ' columns. 2. Count the squares.';
        var pic = gridPic5(xs, ys, v.part === 'across' ? { down: 1 } : v.part === 'down' ? { across: 1 } : null);
        return {
          prompt: pr, frame: '[] squares', ans: [String(N)], picture: pic,
          steps: [{ text: 'Draw the lines. Make same-size squares.', change: v.rows + ' rows, ' + v.cols + ' columns', say: 'Space the lines evenly.' }, count[2]],
          mistake: v.rows + v.cols === N ? v.cols + ' = counted only one row.' : (v.rows + v.cols) + ' = added the rows and columns.', meta: { form: v.form, keyPicture: full, n: N }
        };
      }
      if (v.form === 'all') {
        return { prompt: 'Count the squares.', frame: '[] squares', ans: [String(N)], picture: full, steps: count,
          mistake: v.rows + v.cols === N ? v.cols + ' = counted only one row.' : (v.rows + v.cols - 1) + ' = counted one row and one column.', meta: { form: v.form, n: N } };
      }
      return {
        prompt: 'Count the rows. Count the squares in one row. Count all the squares.', frame: '[] rows   [] in each row   [] squares', ans: [String(v.rows), String(v.cols), String(N)], picture: full,
        steps: count, mistake: v.rows + v.cols === N ? v.cols + ' = counted only one row.' : (v.rows + v.cols) + ' = added the rows and columns.', meta: { form: v.form, n: N }
      };
    }
  });
  // ---------------------------------------------------------------- 5g. the lesson's own problems for the demo (round 5)
  demo('fractions_claim', [{ label: 'G4, Tiny says 4 2/9 + 5/9 = 7/9', params: { grade: 'G4', kind: 'mixsum', ask: 'yesno', tier: 1 },
    values: { kind: 'mixsum', s: '4 2/9 + 5/9 = 7/9', truth: false, right: '4 2/9 + 5/9 = 4 7/9', why: 'the whole number 4 is missing.', work: '2/9 + 5/9 = 7/9, and 4 more: 4 7/9', ctx: 7 },
    src: 'G4 Add to a mixed number · You Do (exact)' }]);
  demo('fractions_shapepick', [{ label: 'G1, circle all the shapes that show one half', params: { grade: 'G1', ask: 'half', all: 1, words: 'that show one half', tier: 0 },
    values: { ask: 'half', opts: [{ shape: 'bar', n: 2, k: 1, eq: true, sizes: [0.5, 0.5], shaded: [0] }, { shape: 'pie', n: 2, k: 1, eq: false, sizes: [0.33, 0.67], shaded: [0] }, { shape: 'square', n: 2, k: 1, eq: true, sizes: [0.5, 0.5], shaded: [0] }] },
    src: 'G1 Recognise a half · We Do 1 (like)' }]);
  demo('fractions_shade', [{ label: 'G1, color one half of the square', params: { grade: 'G1', form: 'color', fw: 'words', tier: 0 }, values: { form: 'color', n: 1, d: 2, shape: 'square' }, src: 'G1 Recognise a half · We Do 2 (exact)' },
    { label: 'G3, shade the hundred square to show 0.35', params: { grade: 'G3', form: 'color', fw: 'dec', tier: 1 }, values: { form: 'color', n: 35, d: 100, shape: 'h100' }, src: 'G3 Hundredths as decimals · You Do 3 (exact)' }]);
  demo('fractions_circleall', [{ label: 'G4, circle all the numbers that round to 8', params: { grade: 'G4', kind: 'roundto', tier: 1 },
    values: { kind: 'roundto', one: false, lead: 'Circle all the numbers that round to 8.', rule: 'Look at the tenths digit. 5 or more rounds up.', x: '8',
      items: [{ s: '7.5', ok: true, why: '' }, { s: '8.4', ok: true, why: '' }, { s: '8.5', ok: false, why: '8.5 rounds to 9.' }, { s: '7.49', ok: false, why: '7.49 rounds to 7.' }] },
    src: 'G4 Round to the nearest whole number · You Do 3 (exact)' }]);
  demo('fractions_scale', [{ label: 'G5, 3/4 × 8 ○ 8', params: { grade: 'G5', form: 'cmp', tier: 2 }, values: { form: 'cmp', f: { s: '3/4', q: { n: 3, d: 4 } }, n: 8 }, src: 'G5 Multiplication as scaling · I Do 2 (exact)' }]);
  demo('fractions_grid', [{ label: 'G2, 3 rows and 4 columns', params: { grade: 'G2', form: 'draw', tier: 1 }, values: { form: 'draw', rows: 3, cols: 4, wide: null, part: '' }, src: 'G2 Partition a rectangle into rows and columns · You Do 3 (exact)' }]);
  // ======================================================================== END ROUND 5

  // ======================================================================== ROUND 6 (r3, 18 Dec): fraction and decimal
  // word problems. One type, fractions_story; params.kind picks the story (one step each). The story has a checked Qatar
  // name (K.NAMES, no pronouns: the name is said again), the question asks for one number (or circles a name), and the
  // frame holds only the answer box and its unit. Easier and Harder stay in the same kind, so a word problem's ladder is
  // word problems all the way. Every tier is a step (simple). The solver (strands/fractions6_test.js) reads the story.
  //   add, sub, diff   fractions and mixed numbers: in all / left / how much farther (same, related, any denominators)
  //   of, ofleft       a fraction of an amount: the part, or the rest
  //   whole            the part is given: find the whole
  //   times            a fraction (or mixed number) times a whole number
  //   divunit          a whole number divided by a unit fraction (how many pieces)
  //   fdiv             a fraction shared by a whole number (what fraction each)
  //   area, recipe     a fraction times a fraction (rectangle area; part of a recipe); params.form 'pic': a labeled rectangle
  //   who              who has more? (compare two fractions; circle the name)
  //   dadd, dsub, dmul, ddiv, dround   decimals: in all, left, each times n, share, round a price or a mass
  function nm6(r) { return pick(r, K.NAMES); }
  function two6(r) { var a = pick(r, K.NAMES), b = a; while (b === a) b = pick(r, K.NAMES); return [a, b]; }
  function fill6(s, o) { return s.replace(/\{(\w+)\}/g, function (m, k) { return o[k] != null ? o[k] : m; }); }
  function qv6(w, n, d) { return q5(w * d + n, d); }
  function ansQ6(a) { var w = Math.floor(a.n / a.d), n = a.n % a.d; return n === 0 ? ansNum(String(w)) : w ? ansMixed(w, n, a.d) : ansFrac(n, a.d); }
  var ST6 = {
    add: [{ rel: 'same', mix: 0 }, { rel: 'same', mix: 1 }, { rel: 'same', mix: 2 }, { rel: 'related', mix: 0 }, { rel: 'related', mix: 1 }, { rel: 'any', mix: 0 }, { rel: 'related', mix: 2 }, { rel: 'any', mix: 2 }],
    of: [{ unit: 1, ds: [2, 3, 4, 5], lo: 4, hi: 20 }, { unit: 1, ds: [3, 4, 5, 6, 8, 10], lo: 21, hi: 100 }, { unit: 0, ds: [3, 4, 5, 6], lo: 6, hi: 60 }, { unit: 0, ds: [3, 4, 5, 6, 8, 10], lo: 61, hi: 200 }, { unit: 0, ds: [3, 4, 5, 6, 8, 9, 10], lo: 201, hi: 990 }],
    whole: [{ ds: [2], unit: 1, lo: 2, hi: 10 }, { ds: [3, 4], unit: 1, lo: 2, hi: 10 }, { ds: [3, 4, 5, 6, 8, 10], unit: 1, lo: 11, hi: 200 }, { ds: [3, 4, 5, 6, 8], unit: 0, wlo: 12, whi: 100 }, { ds: [3, 4, 5, 6, 8, 10], unit: 0, wlo: 101, whi: 9000 }],
    times: [{ k: 'unit', n: [2, 5] }, { k: 'unit', n: [6, 10] }, { k: 'non', n: [2, 6] }, { k: 'mixed', n: [2, 6] }],
    divunit: [{ c: 0 }, { c: 1 }, { c: 2 }],
    fdiv: [{ c: 0 }, { c: 1 }, { c: 2 }, { c: 3 }],
    area: [{ a: 'unit', b: 'unit' }, { a: 'non', b: 'unit' }, { a: 'non', b: 'non' }, { a: 'mixed', b: 'frac' }, { a: 'mixed', b: 'mixed' }],
    recipe: [{ f: 'half', x: 'non' }, { f: 'half', x: 'mixed' }, { f: 'unit', x: 'mixed' }, { f: 'non', x: 'mixed' }],
    who: [{ k: 'den' }, { k: 'num' }, { k: 'rel' }, { k: 'any' }, { k: 'mixed' }],
    dadd: [{ dp: [1, 1] }, { dp: [2, 2] }, { dp: [1, 2] }],
    dsub: [{ c: 'one2' }, { c: 'one3' }, { c: 'money' }, { c: 'mixdp' }],
    dmul: [{ dp: 1 }, { dp: 2, small: 1 }, { dp: 2 }],
    ddiv: [{ c: 0 }, { c: 1 }, { c: 2 }],
    dround: [{ c: 0 }, { c: 1 }, { c: 2 }]
  };
  ST6.sub = ST6.add; ST6.diff = ST6.add; ST6.ofleft = ST6.of;
  Object.keys(ST6).forEach(function (k) { ST6[k].forEach(function (t) { t.simple = 1; }); });
  var DEF6 = { add: { G4: 3, G5: 5 }, sub: { G4: 3, G5: 5 }, diff: { G4: 3, G5: 5 }, of: { G3: 1, G4: 2, G5: 3 }, ofleft: { G3: 1, G4: 2, G5: 3 },
    whole: { G1: 1, G4: 3, G5: 2 }, times: { G4: 2, G5: 3 }, divunit: { G5: 1 }, fdiv: { G5: 2 }, area: { G5: 2 }, recipe: { G5: 1 }, who: { G4: 2, G5: 3 },
    dadd: { G3: 1, G4: 1, G5: 2 }, dsub: { G3: 1, G4: 2, G5: 3 }, dmul: { G5: 1 }, ddiv: { G5: 1 }, dround: { G3: 1, G4: 1 } };

  // the stories: {A} {B} names, {x} {y} the numbers as text, {n} {k} whole numbers, {u} the unit
  var TX6 = {
    add: [['{A} walks {x} km to school. Then {A} walks {y} km to the park.', 'How far does {A} walk in all?', '[] km'],
      ['A pitcher has {x} L of juice. {A} adds {y} L of juice.', 'How much juice is in the pitcher now?', '[] L'],
      ['{A} has a red ribbon {x} m long and a blue ribbon {y} m long.', 'Find the total length.', '[] m'],
      ['{A} drinks {x} L of milk and {y} L of water.', 'How much does {A} drink in all?', '[] L'],
      ['{A} has {x} kg of rice and {y} kg of flour.', 'Find the total mass.', '[] kg']],
    sub: [['A bag has {x} kg of rice. {A} uses {y} kg.', 'How much rice is left?', '[] kg'],
      ['A pitcher has {x} L of juice. {A} drinks {y} L.', 'How much juice is left?', '[] L'],
      ['{A} has {x} m of ribbon. {A} cuts off {y} m.', 'How much ribbon is left?', '[] m'],
      ['{A} has {x} kg of flour. {A} uses {y} kg to make bread.', 'How much flour is left?', '[] kg']],
    diff: [['{A} walks {x} km. {B} walks {y} km.', 'How much farther does {A} walk?', '[] km'],
      ['{A} has a palm tree {x} m tall. {B} has a tree {y} m tall.', 'How much taller is the palm tree?', '[] m'],
      ['{A} has {x} kg of dates. {B} has {y} kg of dates.', 'How many more kg does {A} have?', '[] kg'],
      ['{A} has a rope {x} m long. {B} has a rope {y} m long.', "How much longer is {A}'s rope?", '[] m']],
    of: [['{A} is in a class of {n} students. {x} of them walk to school.', 'How many students walk?', '[] students'],
      ['{A} has QR {n}. {A} spends {x} of it on books.', 'How much money does {A} spend?', 'QR []'],
      ['A bottle holds {n} ml of water. {A} drinks {x} of it.', 'How much water does {A} drink?', '[] ml'],
      ['{A} has {n} date palms on a farm. {x} of them are tall.', 'How many palms are tall?', '[] palms']],
    ofleft: [['{A} has QR {n}. {A} spends {x} of it.', 'How much money does {A} have left?', 'QR []'],
      ['{n} people go on a trip with {A}. {x} of them are students. The rest are adults.', 'How many adults go on the trip?', '[] adults'],
      ['{A} has {n} boxes of dates. {A} sells {x} of the boxes.', 'How many boxes are left?', '[] boxes'],
      ['A bottle holds {n} ml of water. {A} drinks {x} of it.', 'How much water is left?', '[] ml']],
    whole: [['{A} runs {p} m. That is {x} of the race.', 'How long is the race?', '[] m'],
      ['{A} has a ribbon. {x} of the ribbon is {p} cm.', 'How long is the ribbon?', '[] cm'],
      ['{A} has some stickers. {x} of them are red. {A} has {p} red stickers.', 'How many stickers does {A} have?', '[] stickers'],
      ['{A} reads {p} pages. That is {x} of the book.', 'How many pages are in the book?', '[] pages']],
    times: [['{A} drinks {x} L of juice each day. {A} drinks juice for {n} days.', 'How much juice does {A} drink in all?', '[] L'],
      ['{A} uses {x} cups of rice for 1 pot. {A} makes {n} pots.', 'How many cups of rice does {A} use?', '[] cups'],
      ['A ribbon is {x} m long. {A} needs {n} ribbons.', 'How many meters of ribbon does {A} need?', '[] m'],
      ['{A} has {n} bottles of juice. Each bottle has {x} L.', 'How many liters does {A} have in all?', '[] L']],
    divunit: [['{A} has a ribbon {n} m long. {A} cuts pieces {x} m long.', 'How many pieces does {A} get?', '[] pieces'],
      ['{A} has {n} cups of rice. Each bowl gets {x} cup.', 'How many bowls does {A} fill?', '[] bowls'],
      ['{A} has {n} liters of juice. Each cup holds {x} liter.', 'How many cups does {A} fill?', '[] cups'],
      ['{A} has {n} m of rope. Each piece is {x} m long.', 'How many pieces does {A} get?', '[] pieces']],
    fdiv: [['{A} has {x} of a pizza. {A} cuts it into {n} equal pieces.', 'What fraction of the whole pizza is each piece?', '[] of the pizza'],
      ['{A} has {x} of a cake. {n} children share it equally.', 'What fraction of the cake does each child get?', '[] of the cake'],
      ['{A} has {x} of a bar of chocolate. {n} friends share it equally.', 'What fraction of the bar does each friend get?', '[] of the bar']],
    area: [['{A} has a tile. It is {x} m long and {y} m wide.', 'Find the area of the tile.', '[] m²'],
      ['{A} has a mat. It is {x} m long and {y} m wide.', 'Find the area of the mat.', '[] m²'],
      ['{A} has a card. It is {x} m long and {y} m wide.', 'Find the area of the card.', '[] m²']],
    recipe: [['A recipe needs {y} cups of flour. {A} makes {x} of the recipe.', 'How much flour does {A} need?', '[] cups'],
      ['A recipe needs {y} cups of rice. {A} makes {x} of the recipe.', 'How much rice does {A} need?', '[] cups']],
    who: [['{A} eats {x} of a cake. {B} eats {y} of the same size cake.', 'Who eats more?'],
      ['{A} runs {x} km. {B} runs {y} km.', 'Who runs farther?'],
      ['{A} drinks {x} of a bottle of water. {B} drinks {y} of the same size bottle.', 'Who drinks more?']],
    whomix: [['{A} has {x} bottles of juice. {B} has {y} bottles of juice.', 'Who has more juice?'],
      ['{A} runs {x} km. {B} runs {y} km.', 'Who runs farther?']],
    dadd: [['{A} runs {x} km. Then {A} runs {y} km more.', 'How far does {A} run in all?', '[] km'],
      ['{A} rides a bus {x} km. Then {A} rides {y} km more.', 'Find the total distance.', '[] km']],
    daddqr: [['{A} buys a book for QR {x} and a game for QR {y}.', 'Find the total cost.', 'QR []']],
    dsub: [['A ribbon is {x} m long. {A} cuts off {y} m.', 'How long is the rest of the ribbon?', '[] m'],
      ['A plank is {x} m long. {A} cuts off {y} m.', 'How long is the plank now?', '[] m'],
      ['A bottle holds {x} L of water. {A} drinks {y} L.', 'How much water is left?', '[] L']],
    dsubqr: [['{A} has QR {x}. {A} buys a pen for QR {y}.', 'How much money is left?', 'QR []'],
      ['{A} has QR {x}. {A} spends QR {y}.', 'How much money is left?', 'QR []']],
    dmul: [['{A} buys {n} bags of dates. Each bag has a mass of {x} kg.', 'What is the mass of the {n} bags?', '[] kg'],
      ['{A} runs {x} km every day for {n} days.', 'How far does {A} run in all?', '[] km']],
    dmulqr: [['A bottle of milk costs QR {x}. {A} buys {n} bottles.', 'How much does {A} pay?', 'QR []']],
    ddiv: [['{A} has {n} rods. Together they are {x} m long. The rods are all the same length.', 'How long is one rod?', '[] m'],
      ['A plank is {x} m long. {A} cuts it into {n} equal pieces.', 'How long is each piece?', '[] m']],
    ddivqr: [['{A} saves the same amount each week for {n} weeks. {A} saves QR {x} in all.', 'How much does {A} save each week?', 'QR []']],
    dround: [['{A} sees a pen. It costs QR {x}.', 'Round the price to the nearest riyal.', 'QR []'],
      ['{A} sees a book. It costs QR {x}.', 'Round the price to the nearest riyal.', 'QR []']],
    dround1: [["{A}'s bag of rice weighs {x} kg.", 'Round the mass to 1 decimal place.', '[] kg'],
      ["{A}'s bag of flour weighs {x} kg.", 'Round the mass to 1 decimal place.', '[] kg']]
  };

  function dec6(u, dp) { return dstr(u, dp); }                      // units -> '0.45'
  function lastNZ6(u) { return u % 10 !== 0; }
  function pickFr6(r, cls, dmax) {                                  // a fraction of a class: unit, non (non-unit proper), mixed
    for (var t = 0; t < 200; t++) {
      var d = ri(r, 2, dmax || 8), k = cls === 'unit' ? 1 : ri(r, cls === 'non' ? 2 : 1, d - 1), w = cls === 'mixed' ? ri(r, 1, 2) : 0;
      if (cls === 'non' && d < 3) continue;
      if (gcd(k, d) !== 1) continue;
      return qv6(w, k, d);
    }
    return q5(3, 4);
  }
  function pick6(r, t, P) {
    var kind = ST6[P.kind] ? P.kind : 'add';
    var v = { kind: kind, ctx: ri(r, 1, 1e9) }, tries, a, b, d, k, n, x, y, R, L;
    for (tries = 0; tries < 4000; tries++) {
      if (kind === 'add' || kind === 'sub' || kind === 'diff') {
        var ds = dens(r, t.rel), d1 = ds[0], d2 = ds[1];
        if (t.rel === 'same' && d1 > 10) continue;
        var n1 = ri(r, 1, d1 - 1), n2 = ri(r, 1, d2 - 1), w1 = 0, w2 = 0;
        if (gcd(n1, d1) !== 1 || gcd(n2, d2) !== 1) continue;
        if (t.mix === 1) w1 = ri(r, 1, 5);
        if (t.mix === 2) { w1 = ri(r, kind === 'add' ? 1 : 2, 6); w2 = ri(r, 1, kind === 'add' ? 4 : w1 - 1); }
        x = qv6(w1, n1, d1); y = qv6(w2, n2, d2); L = lcm(d1, d2);
        R = kind === 'add' ? qa5(x, y) : qs5(x, y);
        if (R.n <= 0 || R.d !== L) continue;
        if (kind === 'add' && P.w1 && t.mix === 0 && R.n >= R.d) continue;   // an "add within 1" lesson: the sum stays under 1
        return Object.assign(v, { x: x, y: y, R: R });
      }
      if (kind === 'of' || kind === 'ofleft') {
        d = pick(r, t.ds); n = ri(r, Math.ceil(t.lo / d), Math.floor(t.hi / d)) * d;
        if (n < t.lo || n > t.hi || n < d) continue;
        k = t.unit ? 1 : properK(r, d);
        if (!t.unit && k === 1) continue;
        return Object.assign(v, { x: q5(k, d), n: n, R: q5(kind === 'of' ? n / d * k : n - n / d * k) });
      }
      if (kind === 'whole') {
        d = pick(r, t.ds); k = t.unit ? 1 : properK(r, d);
        if (!t.unit && k === 1) continue;
        if (t.unit) { var p = ri(r, t.lo, t.hi); n = p * d; if (n > 1000) continue; }
        else { n = ri(r, Math.ceil(t.wlo / d), Math.floor(t.whi / d)) * d; if (n > 999) n = Math.round(n / (10 * d)) * 10 * d; if (n < t.wlo || n > t.whi) continue; }
        return Object.assign(v, { x: q5(k, d), p: n / d * k, R: q5(n) });
      }
      if (kind === 'times') {
        n = ri(r, t.n[0], t.n[1]); x = pickFr6(r, t.k, 8);
        if (t.k === 'unit' && x.d > 6) continue;
        R = qm5(x, q5(n));
        if (R.d !== x.d || R.d === 1) continue;
        return Object.assign(v, { x: x, n: n, R: R });
      }
      if (kind === 'divunit') {
        n = ri(r, 2, [3, 6, 10][t.c]); d = ri(r, 2, [4, 6, 10][t.c]);
        if (t.c === 1 && !(n > 3 || d > 4)) continue;
        if (t.c === 2 && (!(n > 6 || d > 6) || n * d > 60)) continue;
        return Object.assign(v, { x: q5(1, d), n: n, R: q5(n * d) });
      }
      if (kind === 'fdiv') {
        var bb = ri(r, 2, t.c === 3 ? 12 : t.c === 0 ? 9 : 6), kk = ri(r, 2, t.c === 3 ? 6 : t.c === 0 ? 3 : 4), aa = t.c === 1 ? 1 : ri(r, 2, bb - 1);
        if (gcd(aa, bb) !== 1) continue;
        if (t.c === 0 && aa % kk) continue;
        if (t.c >= 2 && (aa % kk === 0 || gcd(aa, kk) !== 1)) continue;
        if (t.c === 2 && (bb >= 7 || kk >= 5)) continue;
        if (t.c === 3 && !(bb >= 7 || kk >= 5)) continue;
        R = qd5(q5(aa, bb), q5(kk));
        if (t.c === 0 && R.d !== bb) continue;
        return Object.assign(v, { x: q5(aa, bb), n: kk, R: R });
      }
      if (kind === 'area') {
        x = pickFr6(r, t.a, t.a === 'mixed' ? 4 : 8);
        y = pickFr6(r, t.b === 'frac' ? (r() < 0.5 ? 'unit' : 'non') : t.b, t.b === 'mixed' ? 4 : 8);
        if (t.a === 'unit' && t.b === 'unit' && x.d === y.d) continue;
        R = qm5(x, y);
        if (R.d === 1 || qeq5(x, y) && t.a !== t.b) continue;
        if (qcmp5(x, y) < 0) { var sw = x; x = y; y = sw; }   // the length is the longer side
        return Object.assign(v, { x: x, y: y, R: R });
      }
      if (kind === 'recipe') {
        x = t.f === 'half' ? q5(1, 2) : t.f === 'unit' ? q5(1, pick(r, [3, 4])) : pick(r, [q5(2, 3), q5(3, 4)]);
        y = pickFr6(r, t.x, t.x === 'mixed' ? 6 : 8);
        R = qm5(x, y);
        if (R.d === 1) continue;
        return Object.assign(v, { x: x, y: y, R: R });
      }
      if (kind === 'who') {
        var D1, D2, N1, N2, W = 0, W2 = 0;
        if (t.k === 'den') { D1 = D2 = ri(r, 3, 12); N1 = ri(r, 1, D1 - 1); N2 = ri(r, 1, D1 - 1); }
        else if (t.k === 'num') { N1 = N2 = ri(r, 1, 7); D1 = ri(r, N1 + 1, 12); D2 = ri(r, N1 + 1, 12); if (D1 === D2) continue; }
        else if (t.k === 'rel') { var dd = dens(r, 'related'); D1 = dd[0]; D2 = dd[1]; N1 = ri(r, 1, D1 - 1); N2 = ri(r, 1, D2 - 1); if (N1 === N2) continue; }
        else if (t.k === 'any') { var de = dens(r, 'any'); D1 = de[0]; D2 = de[1]; N1 = ri(r, 1, D1 - 1); N2 = ri(r, 1, D2 - 1); if (N1 === N2 || D1 > 12 || D2 > 12) continue; }
        else { D1 = D2 = ri(r, 3, 10); N1 = ri(r, 1, D1 - 1); N2 = ri(r, 1, D1 - 1); W = ri(r, 1, 4); W2 = r() < 0.5 ? W : W + (r() < 0.5 ? 1 : -1); if (W2 < 1) continue; if (W2 !== W && (N1 > N2) === (W > W2)) continue; }
        if (gcd(N1, D1) !== 1 || gcd(N2, D2) !== 1) continue;
        x = qv6(W, N1, D1); y = qv6(W2, N2, D2);
        if (qeq5(x, y)) continue;
        if (t.k === 'any' && (D1 % D2 === 0 || D2 % D1 === 0)) continue;
        return Object.assign(v, { x: x, y: y, mixed: t.k === 'mixed' });
      }
      if (kind === 'dadd') {
        var dpa = t.dp[0], dpb = t.dp[1];
        var ua = dpa === 1 ? ri(r, 2, dpb === 2 ? 1999 : 99) : ri(r, 101, 1999), ub = dpb === 1 ? ri(r, 2, 99) : ri(r, dpa === 1 ? 101 : 101, 1999);
        if (!lastNZ6(ua) || !lastNZ6(ub)) continue;
        var sc = Math.max(dpa, dpb), S = ua * Math.pow(10, sc - dpa) + ub * Math.pow(10, sc - dpb);
        if (!lastNZ6(S)) continue;
        v.qr = sc === 2 && dpa === 2 && dpb === 2 && r() < 0.5;
        return Object.assign(v, { xs: dec6(ua, dpa), ys: dec6(ub, dpb), as: dec6(S, sc) });
      }
      if (kind === 'dsub') {
        var X, Y, sx, sy;
        if (t.c === 'one2') { X = 100; Y = ri(r, 11, 89); sx = 2; sy = 2; }
        else if (t.c === 'one3') { X = 1000; Y = ri(r, 101, 899); sx = 3; sy = 3; }
        else if (t.c === 'money') { X = ri(r, 2, 20) * 100 + pick(r, [0, 0, 50, 25, 75]); Y = ri(r, 101, X - 50); sx = 2; sy = 2; }
        else { X = ri(r, 11, 99) * 10; Y = ri(r, 11, X - 5); sx = 2; sy = 2; }
        if (!lastNZ6(Y) || Y >= X || !lastNZ6(X - Y)) continue;
        v.qr = t.c === 'money' || t.c === 'one2' && r() < 0.5;
        var xs = t.c === 'one2' || t.c === 'one3' ? '1' : t.c === 'mixdp' ? dec6(X / 10, 1) : dec6(X, 2);
        return Object.assign(v, { xs: xs, ys: dec6(Y, sy), as: dec6(X - Y, sx), c: t.c });
      }
      if (kind === 'dmul') {
        n = ri(r, 2, 9);
        var ux = t.dp === 1 ? ri(r, 2, 99) : t.small ? ri(r, 11, 99) : ri(r, 101, 999), dpx = t.dp;
        if (!lastNZ6(ux) || !lastNZ6(ux * n)) continue;
        v.qr = t.dp === 2 && !t.small;
        return Object.assign(v, { xs: dec6(ux, dpx), n: n, as: dec6(ux * n, dpx) });
      }
      if (kind === 'ddiv') {
        n = ri(r, 2, 9);
        var ua2 = t.c === 0 ? ri(r, 2, 29) : t.c === 1 ? ri(r, 11, 99) : ri(r, 101, 999), dpa2 = t.c === 0 ? 1 : 2;
        if (!lastNZ6(ua2) || !lastNZ6(ua2 * n) && t.c !== 2) continue;
        v.qr = t.c === 2;
        return Object.assign(v, { xs: dec6(ua2 * n, dpa2), n: n, as: dec6(ua2, dpa2) });
      }
      if (kind === 'dround') {
        var u3, ans3;
        if (t.c === 0) { u3 = ri(r, 1, 49) * 100 + ri(r, 1, 9) * 10; ans3 = String(Math.floor(u3 / 100) + (u3 % 100 >= 50 ? 1 : 0)); v.xs = dec6(u3, 2); }
        else if (t.c === 1) { u3 = ri(r, 101, 4999); if (!lastNZ6(u3) || u3 % 100 < 10) continue; ans3 = String(Math.floor(u3 / 100) + (u3 % 100 >= 50 ? 1 : 0)); v.xs = dec6(u3, 2); }
        else { u3 = ri(r, 101, 999); if (!lastNZ6(u3)) continue; var t10 = Math.floor(u3 / 10) + (u3 % 10 >= 5 ? 1 : 0); if (t10 % 10 === 0) continue; ans3 = dec6(t10, 1); v.xs = dec6(u3, 2); }
        return Object.assign(v, { as: ans3, c: t.c });
      }
    }
    throw new Error('fractions_story: no numbers (' + kind + ')');
  }
  var QW6 = { add: 'add', sub: 'subtract', diff: 'subtract' };
  function storySteps6(v, a, P) {
    var x = v.x && mixOf5(v.x), y = v.y && mixOf5(v.y), s = [], kind = v.kind;
    if (kind === 'add' || kind === 'sub' || kind === 'diff') {
      var op = kind === 'add' ? '+' : '−', L = v.R.d;
      s.push({ text: kind === 'add' ? 'Put the two amounts together: add.' : kind === 'sub' ? 'Some is used. Find what is left: subtract.' : 'Compare the two amounts: subtract.',
        change: x + ' ' + op + ' ' + y, say: 'Read the story. We ' + QW6[kind] + '.' });
      if (v.x.d !== v.y.d) s.push({ text: 'Make the denominators the same.', change: 'both in ' + denWord(L) + ' (' + L + ')', say: 'Find a common denominator: ' + L + '.' });
      s.push({ text: (kind === 'add' ? 'Add' : 'Subtract') + ' the wholes and the parts.', change: x + ' ' + op + ' ' + y + ' = ' + a.text, say: 'Exchange a whole if you need to.' });
    } else if (kind === 'of' || kind === 'ofleft') {
      var q = v.n / v.x.d, part = q * v.x.n;
      s.push({ text: 'Split ' + v.n + ' into ' + v.x.d + ' equal parts.', change: v.n + ' ÷ ' + v.x.d + ' = ' + q, say: 'The denominator is ' + v.x.d + '.' });
      if (v.x.n > 1) s.push({ text: 'Take ' + v.x.n + ' parts.', change: q + ' × ' + v.x.n + ' = ' + part, say: 'The numerator is ' + v.x.n + '.' });
      if (kind === 'ofleft') s.push({ text: 'Find the rest.', change: v.n + ' − ' + part + ' = ' + a.text, say: 'The rest is the whole take away the part.' });
      else s.push({ text: 'Write the answer.', change: x + ' of ' + v.n + ' = ' + a.text, say: 'That is the answer.' });
    } else if (kind === 'whole') {
      var one = v.p / v.x.n;
      if (v.x.n > 1) s.push({ text: 'Find one part.', change: v.p + ' ÷ ' + v.x.n + ' = ' + one, say: v.x.n + ' parts are ' + v.p + '.' });
      else s.push({ text: 'One part is ' + v.p + '.', change: '1 part = ' + v.p, say: x + ' is one part.' });
      s.push({ text: 'The whole has ' + v.x.d + ' equal parts.', change: v.x.d + ' parts', say: 'The denominator tells us.' });
      s.push({ text: 'Multiply one part by ' + v.x.d + '.', change: one + ' × ' + v.x.d + ' = ' + a.text, say: 'That is the whole.' });
    } else if (kind === 'times') {
      var im = v.x.n + '/' + v.x.d;
      s.push({ text: 'The same amount ' + v.n + ' times: multiply.', change: x + ' × ' + v.n, say: 'Equal amounts, so we multiply.' });
      if (v.x.n > v.x.d) s.push({ text: 'Change to an improper fraction.', change: x + ' = ' + im, say: 'Make the mixed number improper.' });
      s.push({ text: 'Multiply the numerator.', change: im + ' × ' + v.n + ' = ' + (v.x.n * v.n) + '/' + v.x.d, say: 'The denominator stays the same.' });
      s.push({ text: 'Write the answer.', change: a.text, say: 'Change to a mixed number if you can.' });
    } else if (kind === 'divunit') {
      s.push({ text: 'How many ' + x + ' pieces in ' + v.n + '?', change: v.n + ' ÷ ' + x, say: 'We divide by a unit fraction.' });
      s.push({ text: 'There are ' + v.x.d + ' in each whole.', change: v.x.d + ' in 1', say: 'One whole has ' + v.x.d + ' pieces.' });
      s.push({ text: 'Multiply by ' + v.x.d + '.', change: v.n + ' × ' + v.x.d + ' = ' + a.text, say: 'That is the number.' });
    } else if (kind === 'fdiv') {
      s.push({ text: 'Share ' + x + ' into ' + v.n + ' equal parts.', change: x + ' ÷ ' + v.n, say: 'We divide the fraction.' });
      if (v.x.n % v.n === 0) s.push({ text: 'Divide the numerator.', change: v.x.n + ' ÷ ' + v.n + ' = ' + (v.x.n / v.n), say: 'The numerator shares evenly.' });
      else s.push({ text: 'Multiply the denominator.', change: v.x.d + ' × ' + v.n + ' = ' + (v.x.d * v.n), say: 'Each part is smaller.' });
      s.push({ text: 'Write the answer.', change: x + ' ÷ ' + v.n + ' = ' + a.text, say: 'That is each share.' });
    } else if (kind === 'area' || kind === 'recipe') {
      var px = v.x.n + '/' + v.x.d, py = v.y.n + '/' + v.y.d, raw = (v.x.n * v.y.n) + '/' + (v.x.d * v.y.d);
      s.push({ text: kind === 'area' ? 'Area = length × width.' : x + ' of the recipe: multiply.', change: x + ' × ' + y, say: kind === 'area' ? 'Multiply the sides.' : 'Of means multiply.' });
      if (v.x.n > v.x.d || v.y.n > v.y.d) s.push({ text: 'Change mixed numbers to improper fractions.', change: px + ' × ' + py, say: 'Make them improper.' });
      s.push({ text: 'Multiply the numerators and the denominators.', change: px + ' × ' + py + ' = ' + raw, say: 'Top times top, bottom times bottom.' });
      s.push(raw === a.text ? { text: 'Write the answer.', change: a.text, say: 'It is in its simplest form.' } : { text: 'Simplify. Write the answer.', change: raw + ' = ' + a.text, say: 'Write it in its simplest form.' });
    } else if (kind === 'who') {
      if (v.mixed) s.push({ text: 'Compare the wholes first.', change: Math.floor(v.x.n / v.x.d) + ' and ' + Math.floor(v.y.n / v.y.d), say: 'More wholes means more.' });
      else if (v.x.d === v.y.d) s.push({ text: 'Same denominator. Compare the numerators.', change: v.x.n + ' and ' + v.y.n, say: 'More parts of the same size is more.' });
      else if (v.x.n === v.y.n) s.push({ text: 'Same numerator. Compare the denominators.', change: v.x.d + ' and ' + v.y.d, say: 'Fewer parts means bigger parts.' });
      else { var Lw = lcm(v.x.d, v.y.d); s.push({ text: 'Make the denominators the same.', change: x + ' = ' + (v.x.n * Lw / v.x.d) + '/' + Lw + ', ' + y + ' = ' + (v.y.n * Lw / v.y.d) + '/' + Lw, say: 'Use ' + Lw + ' as the denominator.' }); }
      s.push({ text: 'Find the greater fraction.', change: (qcmp5(v.x, v.y) > 0 ? x + ' > ' + y : x + ' < ' + y), say: 'Which one is greater?' });
      s.push({ text: 'Circle the name.', change: a.text, say: a.text + ' has more.' });
    } else if (kind === 'dadd' || kind === 'dsub') {
      var o = kind === 'dadd' ? '+' : '−';
      s.push({ text: kind === 'dadd' ? 'Put the two amounts together: add.' : 'Find what is left: subtract.', change: v.xs + ' ' + o + ' ' + v.ys, say: 'Read the story. We ' + (kind === 'dadd' ? 'add' : 'subtract') + '.' });
      s.push({ text: 'Line up the decimal points.', change: 'ones under ones, tenths under tenths', say: 'Write zeros in empty places.' });
      s.push({ text: (kind === 'dadd' ? 'Add' : 'Subtract') + ' from the right.', change: v.xs + ' ' + o + ' ' + v.ys + ' = ' + a.text, say: 'Exchange when you need to.' });
    } else if (kind === 'dmul') {
      s.push({ text: 'The same amount ' + v.n + ' times: multiply.', change: v.xs + ' × ' + v.n, say: 'Equal amounts, so we multiply.' });
      s.push({ text: 'Multiply without the point.', change: units(v.xs, dpOf(v.xs)) + ' × ' + v.n + ' = ' + units(v.xs, dpOf(v.xs)) * v.n, say: 'Work with whole numbers first.' });
      s.push({ text: 'Put the point back.', change: v.xs + ' × ' + v.n + ' = ' + a.text, say: 'The answer has ' + dpOf(v.xs) + ' decimal places.' });
    } else if (kind === 'ddiv') {
      s.push({ text: 'Share into ' + v.n + ' equal parts: divide.', change: v.xs + ' ÷ ' + v.n, say: 'Equal parts, so we divide.' });
      s.push({ text: 'Use short division. Keep the point in line.', change: 'the point stays in place', say: 'Divide each digit from the left.' });
      s.push({ text: 'Write the answer.', change: v.xs + ' ÷ ' + v.n + ' = ' + a.text, say: 'That is one part.' });
    } else {
      s.push({ text: v.c === 2 ? 'Look at the hundredths digit.' : 'Look at the tenths digit.', change: v.c === 2 ? v.xs.charAt(v.xs.length - 1) : v.xs.split('.')[1].charAt(0), say: '5 or more rounds up.' });
      s.push({ text: 'Round.', change: v.xs + ' rounds to ' + a.text, say: 'That is the rounded number.' });
    }
    return s;
  }
  function rectPic6(x, y, unit) {
    var W = 420, Hh = 200, s = '<rect data-part="rect" x="40" y="70" width="' + W + '" height="' + Hh + '" fill="#d6ecd0" stroke="' + INK + '" stroke-width="3"/>';
    function lab(cx, cy, q, nm) {
      var w = Math.floor(q.n / q.d), n = q.n % q.d, g = '<g data-part="' + nm + '" data-v="' + mixOf5(q) + '">';
      if (w) g += txt(cx - 34, cy + 10, w, 30);
      g += sfrac(cx + (w ? 4 : 0), cy, n, q.d, 26).replace('data-part="sfrac"', 'data-part="sf"') + txt(cx + (w ? 48 : 40), cy + 10, unit, 26);
      return g + '</g>';
    }
    s += lab(40 + W / 2, 36, x, 'len') + lab(40 + W + 50, 70 + Hh / 2, y, 'wid');
    return svgWrap(W + 160, Hh + 100, s, 'rectangle');
  }
  function storyFits6(list, kind, v) {
    var num = function (q) { return q ? q.n / q.d : 0; }, x = num(v.x), y = num(v.y);
    var ok = list.filter(function (t) {
      var s = t[0];
      if (kind === 'add') return !/drinks/.test(s) ? !/to school/.test(s) || x <= 3 && y <= 3 : x + y <= 2.5;
      if (kind === 'sub') return !/drinks/.test(s) || y <= 1;
      if (kind === 'times') return !/drinks/.test(s) || x <= 1.5;
      if (kind === 'of') return !/in a class/.test(s) || v.n <= 32;
      if (kind === 'area') return !/tile|card/.test(s) || x <= 1 && y <= 1;
      return true;
    });
    return ok.length ? ok : list;
  }
  reg5('fractions_story', {
    label: 'Fraction and decimal word problems', grades: ['G1', 'G3', 'G4', 'G5'],
    tiers: function (P) { return ST6[P.kind] || ST6.add; },
    defaultTier: function (P, list) { var g = (DEF6[P.kind] || DEF6.add)[P.grade]; return g != null ? Math.min(g, list.length - 1) : Math.min(1, list.length - 1); },
    pick: function (r, t, P) { return pick6(r, t, P); },
    build: function (v, P) {
      var r = mulberry(v.ctx || 7), nm = two6(r), kind = v.kind, a, tpl, list, o = { A: nm[0], B: nm[1] };
      if (kind === 'who') {
        list = v.mixed ? TX6.whomix : TX6.who; tpl = list[ri(r, 0, list.length - 1)];
        o.x = mixOf5(v.x); o.y = mixOf5(v.y);
        var right = qcmp5(v.x, v.y) > 0 ? 0 : 1, it = nm[right];
        a = { text: it };
        var steps = storySteps6(v, a, P), wq = fill6(tpl[1], o);
        return { story: fill6(tpl[0], o), prompt: wq + ' Circle the name.', frame: '', picture: '', ans: [it],
          choices: { style: 'circle', items: nm.slice(), right: right, why: right ? [nm[0] + ' has less', ''] : ['', nm[1] + ' has less'] },
          steps: steps, mistake: nm[1 - right] + '. Compared the numbers, not the fractions.', meta: { kind: kind } };
      }
      if (kind === 'area' && P.form === 'pic') {
        a = ansQ6(v.R);
        return out({ story: '', prompt: 'Find the area of the rectangle.', frame: '[] m²', picture: rectPic6(v.x, v.y, 'm'), steps: storySteps6(v, a, P),
          mistake: 'Added the sides, not multiplied.' }, a, { kind: kind });
      }
      if (kind === 'dadd') list = v.qr ? TX6.daddqr : TX6.dadd;
      else if (kind === 'dsub') list = v.qr ? TX6.dsubqr : v.c === 'one3' || v.c === 'one2' ? TX6.dsub.slice(0, 1) : TX6.dsub.slice(1);
      else if (kind === 'dmul') list = v.qr ? TX6.dmulqr : TX6.dmul;
      else if (kind === 'ddiv') list = v.qr ? TX6.ddivqr : TX6.ddiv;
      else if (kind === 'dround') list = v.c === 2 ? TX6.dround1 : TX6.dround;
      else list = TX6[kind];
      if (kind === 'whole' && v.R.n >= 1000) list = list.slice(0, 1);
      if ((kind === 'of' || kind === 'ofleft') && v.n < 100) list = list.filter(function (x) { return x[2] !== '[] ml'; });
      // the amounts must make sense (22 Dec): nobody drinks 8 L, walks 6 km to school, or sits in a class of 84
      list = storyFits6(list, kind, v);
      tpl = list[ri(r, 0, list.length - 1)];
      if (v.xs != null) { o.x = v.xs; o.y = v.ys; o.n = v.n; a = ansNum(v.as); }
      else {
        o.x = mixOf5(v.x); o.y = v.y ? mixOf5(v.y) : ''; o.n = v.n != null ? K.fmt(v.n) : ''; o.p = v.p != null ? K.fmt(v.p) : '';
        a = (kind === 'of' || kind === 'ofleft' || kind === 'whole' || kind === 'divunit') ? ansNum(K.fmt(v.R.n)) : ansQ6(v.R);
      }
      var prompt = fill6(tpl[1], o);
      if (kind === 'times' && v.R.n > v.R.d) prompt += ' Write a mixed number.';
      var mk = { add: 'Added the denominators too.', sub: 'Subtracted the denominators too.', diff: 'Added, not subtracted.', of: v.x && v.x.n > 1 ? 'Found only one part.' : 'Multiplied, not divided.', ofleft: 'Found the part, not the rest.',
        whole: 'Divided, not multiplied.', times: 'Multiplied the denominator too.', divunit: 'Divided by the denominator.', fdiv: 'Divided the denominator.', area: 'Added the sides.', recipe: 'Added, not multiplied.',
        dadd: 'Did not line up the points.', dsub: 'Did not line up the points.', dmul: 'Put the point in the wrong place.', ddiv: 'Put the point in the wrong place.', dround: Number(v.as) > Number(v.xs) ? 'Rounded down, not up.' : 'Rounded up, not down.' };
      return out({ story: fill6(tpl[0], o), prompt: prompt, frame: tpl[2], picture: '', steps: storySteps6(v, a, P), mistake: mk[kind] || '' }, a, { kind: kind });
    }
  });
  // ======================================================================== END ROUND 6

  // ======================================================================== ROUND 7 (r3, 18 Dec): decimal and fraction
  // frames. One type, fractions_frames; params.form picks the frame (each tier is a step):
  //   fdec      n/d = []/10 (100, 1,000) = []              the equal tenths (hundredths, thousandths), then the decimal
  //   part      143/1000 = []/10 + []/100 + []/1000        partition into tenths, hundredths (and thousandths)
  //   partalt   245/1000 = 2/10 + 3/100 + []/1000          partition another way (one hundredth broken); dec: 0.137 = 0.1 + 0.02 + []
  //   sumdec    7/10 + 3/100 + 9/1000 = []                 the sum as a decimal
  //   expand    2.375 = 2 × 1 + [] × 1/10 + [] × 1/100 + [] × 1/1000
  //   toword    Write 0.384 in word form. [] thousandths   fromword: Write the number: two and fifteen hundredths.
  //   pvnum     Write the number: 5 tens, 0 ones, 3 tenths, 8 hundredths.
  //   th        7/10 = []/100   80/100 = []/10             equal tenths, hundredths, thousandths (1 or 2 rows)
  //   conv      3/10 = []  9/100 = []  (f2d), 0.7 = []  (d2f, a fraction), 3 hundredths = []  (w2d), 8 hundredths = []  (w2f)
  //   digpick   Which number has a 5 worth 10 times (1/10 of) the 5 in 345.29? Circle it.
  var FT7 = {
    fdec: [{ ds: [2, 5], to: 10 }, { ds: [2, 4, 5], to: 100 }, { ds: [20, 25, 50], to: 100 }, { ds: [8], to: 1000 }],
    part: [{ k: 2 }, { k: 3, zero: 0 }, { k: 3, zero: 1 }],
    partalt: [{ k: 2 }, { k: 3 }],
    sumdec: [{ p: 'th' }, { p: 'thth' }, { p: 'gap' }, { p: 'whole' }],
    expand: [{ dp: 2 }, { dp: 3, zero: 0 }, { dp: 3, zero: 1 }],
    toword: [{ dp: 1 }, { dp: 2 }, { dp: 3 }],
    fromword: [{ dp: 1 }, { dp: 2 }, { dp: 3 }],
    pvnum: [{ hi: 0, lo: -2, zero: 0 }, { hi: 0, lo: -2, zero: 1 }, { hi: 1, lo: -2, zero: 1 }, { hi: 1, lo: -3, zero: 1 }],
    th: [{ a: 10, b: 100 }, { a: 100, b: 1000 }],
    conv: [{ ks: [1] }, { ks: [1, 2] }, { ks: [1, 2, 3] }, { ks: [1, 2], mixed: 1 }],
    digpick: [{ rel: 'ten', dec: 0 }, { rel: 'ten', dec: 1 }, { rel: 'tenth', dec: 1 }]
  };
  Object.keys(FT7).forEach(function (k) { FT7[k].forEach(function (t) { t.simple = 1; }); });
  var DEF7 = { fdec: { G3: 1, G4: 1, G5: 3 }, part: { G3: 0, G4: 1 }, partalt: { G3: 0, G4: 1 }, sumdec: { G4: 1, G5: 1 }, expand: { G4: 1, G5: 1 }, toword: { G5: 2 }, fromword: { G5: 1 },
    pvnum: { G3: 1, G4: 1, G5: 2 }, th: { G3: 0, G4: 1 }, conv: { G3: 1, G4: 1, G5: 1 }, digpick: { G5: 1 } };
  var PLACE7 = { 1: 'tens', 0: 'ones', '-1': 'tenths', '-2': 'hundredths', '-3': 'thousandths' };
  var PLACE1 = { 1: 'ten', 0: 'one', '-1': 'tenth', '-2': 'hundredth', '-3': 'thousandth' };
  var ONES7 = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
  var TENS7 = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
  function words7(n) {
    if (n < 20) return ONES7[n];
    if (n < 100) return TENS7[Math.floor(n / 10)] + (n % 10 ? '-' + ONES7[n % 10] : '');
    return ONES7[Math.floor(n / 100)] + ' hundred' + (n % 100 ? ' ' + words7(n % 100) : '');
  }
  var DW7 = { 1: 'tenths', 2: 'hundredths', 3: 'thousandths' };
  function digs7(r, n, zero, firstNZ) {             // n digits; zero: exactly one 0 (never the first or the last)
    for (var t = 0; t < 200; t++) {
      var a = []; for (var i = 0; i < n; i++) a.push(ri(r, 1, 9));
      if (zero) { if (n < 3) return a; a[ri(r, 1, n - 2)] = 0; }
      return a;
    }
    return [1, 2, 3];
  }
  function pick7(r, t, P) {
    var f = FT7[P.form] ? P.form : 'fdec', v = { form: f }, i, a;
    for (var tries = 0; tries < 2000; tries++) {
      if (f === 'fdec') {
        var d = pick(r, t.ds), n = d === 2 ? 1 : ri(r, 1, d - 1);
        if (gcd(n, d) !== 1 || t.to % d) continue;
        return Object.assign(v, { n: n, d: d, to: t.to, N: n * t.to / d });
      }
      if (f === 'part' || f === 'partalt') {
        a = digs7(r, t.k, t.zero);
        if (f === 'partalt' && (a[0] < 1 || a[1] < 1)) continue;
        return Object.assign(v, { k: t.k, a: a, dec: !!P.dec && f === 'partalt' });
      }
      if (f === 'sumdec') {
        var w = t.p === 'whole' ? ri(r, 1, 9) : 0, b = digs7(r, 3, 0);
        if (t.p === 'th') b[2] = 0;
        if (t.p === 'gap' || t.p === 'whole') b[ri(r, 0, 1)] = 0;
        if (t.p === 'whole' && b[0] !== 0 && b[1] !== 0) b[0] = 0;
        return Object.assign(v, { w: w, a: b });
      }
      if (f === 'expand') { a = digs7(r, t.dp, t.zero); if (a[a.length - 1] === 0) continue; return Object.assign(v, { w: ri(r, 1, 9), a: a }); }
      if (f === 'toword' || f === 'fromword') {
        a = digs7(r, t.dp, 0); if (t.dp > 1 && r() < 0.4) a[0] = 0;
        if (f === 'toword' && Number(a.join('')) === 1) continue;   // "[] tenths" is never 1
        return Object.assign(v, { w: f === 'fromword' ? ri(r, 1, 9) : 0, a: a });
      }
      if (f === 'pvnum') {
        var pl = []; for (i = t.hi; i >= t.lo; i--) pl.push(i);
        a = pl.map(function () { return ri(r, 1, 9); });
        if (t.zero) a[ri(r, 1, a.length - 2)] = 0;
        return Object.assign(v, { pl: pl, a: a });
      }
      if (f === 'th') {
        var rows = [], nr = P.rows === 1 ? 1 : 2;
        for (i = 0; i < nr; i++) {
          var lo = t.a === 10 ? 10 : r() < 0.5 ? 10 : 100, hi = t.b, up = i === 0 || t.b === 1000, num = ri(r, 1, lo - 1);
          if (t.b === 1000 && lo === 100 && num > 9) num = ri(r, 1, 9);
          rows.push(up ? { n: num, d: lo, to: hi } : { n: num * (hi / lo), d: hi, to: lo });
        }
        if (nr === 2 && rows[0].n === rows[1].n) continue;
        return Object.assign(v, { rows: rows });
      }
      if (f === 'conv') {
        // a whole part only where the answer stays one box (f2d, w2d); d2f / w2f use more thousandths instead
        var kind = P.kind || 'f2d', items = [], mixOK = kind === 'f2d' || kind === 'w2d', ks = t.mixed && !mixOK ? [2, 3, 3] : t.ks;
        var nn = ks.length === 1 ? (P.rows || 2) : Math.max(P.rows || 0, ks.length);
        for (i = 0; i < nn; i++) {
          var k = ks[i % ks.length], m = Math.pow(10, k), x = ri(r, 1, m - 1);
          if (x % 10 === 0 && k > 1) x += 1;
          items.push({ x: x, k: k, w: t.mixed && mixOK ? ri(r, 1, 9) : 0 });
        }
        if (new Set(items.map(function (q) { return q.x; })).size < items.length) continue;
        return Object.assign(v, { kind: kind, items: items });
      }
      if (f === 'digpick') {
        var dg = ri(r, 1, 9), base = t.dec ? ri(r, 0, 1) - 1 : ri(r, 0, 1), tgt = t.rel === 'ten' ? base + 1 : base - 1;
        if (!t.dec && tgt < 0) continue;
        var nch = P.nch === 2 ? 2 : 4, places = [], mk = function (pos) {   // a number with digit dg at place pos, other digits not dg
          var hi = Math.max(pos, t.dec ? 1 : 2), lo2 = t.dec ? Math.min(pos, -2) : Math.min(pos, 0), s = '';
          for (var q = hi; q >= lo2; q--) { var x = q === pos ? dg : ri(r, q === hi || q === lo2 ? 1 : 0, 9); if (q !== pos && x === dg) x = (x + 1) % 10; if (q === hi && x === 0) x = dg === 1 ? 2 : 1; s += x; if (q === 0 && lo2 < 0) s += '.'; }
          s = s.replace(/^0+(?=\d)/, ''); var sp = s.split('.'); sp[0] = K.fmt(Number(sp[0])); return sp.join('.');
        };
        var src = mk(base), opts = [mk(tgt)], cands = [base, base + (t.rel === 'ten' ? -1 : 1), base + (t.rel === 'ten' ? 2 : -2), base + (t.rel === 'ten' ? -2 : 2)];
        cands.forEach(function (c) { if (opts.length < nch && c !== tgt && (t.dec ? c >= -2 && c <= 2 : c >= 0 && c <= (nch === 4 ? 3 : 2))) opts.push(mk(c)); });
        if (opts.length < nch || new Set(opts).size < nch || opts.indexOf(src) >= 0) continue;
        if (opts.some(function (o) { return o.split(String(dg)).length !== 2; }) || src.split(String(dg)).length !== 2) continue;
        return Object.assign(v, { dg: dg, src: src, opts: opts, rel: t.rel, tgt: tgt, base: base });
      }
    }
    throw new Error('fractions_frames: no numbers (' + f + ')');
  }
  function decStr7(w, a) { return (w ? K.fmt(w) : '0') + '.' + a.join(''); }
  reg5('fractions_frames', {
    label: 'Decimal and fraction frames: break apart, expanded form, word form, equal fractions', grades: ['G3', 'G4', 'G5'],
    tiers: function (P) { return FT7[P.form] || FT7.fdec; },
    defaultTier: function (P, list) { var g = (DEF7[P.form] || {})[P.grade]; return g != null ? Math.min(g, list.length - 1) : Math.min(1, list.length - 1); },
    pick: function (r, t, P) { return pick7(r, t, P); },
    build: function (v, P) {
      var f = v.form, s = [], i;
      if (f === 'fdec') {
        var dec = trim0(dstr(v.N, String(v.to).length - 1)), fr = v.n + '/' + v.d, tw = DW7[String(v.to).length - 1], mul = v.to / v.d;
        s.push({ text: 'Multiply the top and the bottom by ' + mul + '.', change: fr + ' = ' + v.N + '/' + String(v.to), say: v.d + ' × ' + mul + ' = ' + String(v.to) + '.' });
        s.push({ text: 'Write ' + v.N + ' ' + tw + ' as a decimal.', change: v.N + '/' + String(v.to) + ' = ' + dec, say: 'The last digit goes in the ' + tw + ' place.' });
        var lead = P.ask === 'write' ? 'Write ' + fr + ' as ' + tw + ' and as a decimal.' : P.ask === 'make' ? 'Make the denominator ' + String(v.to) + '. Write the decimal.' : 'Complete.';
        return { prompt: lead, frame: fr + ' = []/' + String(v.to) + ' = []', picture: '', ans: [String(v.N), dec], join: ', ', steps: s,
          mistake: v.n + '/' + String(v.to) + ' = only the denominator changed.', meta: { format: 'number', answerText: v.N + '/' + String(v.to) + ', ' + dec } };
      }
      if (f === 'part' || f === 'partalt') {
        var N = Number(v.a.join('')), den = Math.pow(10, v.k), dens7 = [10, 100, 1000].slice(0, v.k), fr2 = N + '/' + String(den);
        if (f === 'part') {
          s.push({ text: 'Read each digit and its place.', change: v.a.map(function (x, j) { return x + ' ' + DW7[j + 1]; }).join(', '), say: 'Each digit has a place.' });
          s.push({ text: 'Write each part as a fraction.', change: fr2 + ' = ' + v.a.map(function (x, j) { return x + '/' + String(dens7[j]); }).join(' + '), say: 'Tenths, hundredths, thousandths.' });
          return { prompt: 'Break apart ' + fr2 + (v.k === 2 ? ' into tenths and hundredths.' : '.'), frame: fr2 + ' = ' + dens7.map(function (d) { return '[]/' + d; }).join(' + '), picture: '',
            ans: v.a.map(String), join: ', ', leak: 'joined', steps: s, mistake: 'Put the digits in the wrong places.', meta: { format: 'number', answerText: v.a.join(', ') } };
        }
        var last = v.k === 2 ? 10 + v.a[1] : 10 + v.a[2], given = v.k === 2 ? [v.a[0] - 1] : [v.a[0], v.a[1] - 1];
        if (v.dec) {
          var gd = given.map(function (x, j) { return trim0(dstr(x, j + 1)); }), x0 = trim0(dstr(N, v.k)), ans = trim0(dstr(last, v.k));
          if (gd.length > 1) s.push({ text: 'Add the parts you know.', change: gd.join(' + ') + ' = ' + trim0(dstr(N - last, v.k)), say: 'Find what is there.' });
          else s.push({ text: 'Look at the part you know.', change: gd[0], say: 'Find what is there.' });
          s.push({ text: 'Find the missing part.', change: x0 + ' − ' + trim0(dstr(N - last, v.k)) + ' = ' + ans, say: 'The parts make the whole number.' });
          return out({ prompt: 'Break apart ' + x0 + ' another way. Complete.', frame: x0 + ' = ' + gd.join(' + ') + ' + []', picture: '', steps: s, mistake: trim0(dstr(v.a[v.k - 1], v.k)) + ' = forgot the broken part.' }, ansNum(ans));
        }
        var gtxt = given.map(function (x, j) { return x + '/' + String(dens7[j]); }).join(' + ');
        s.push({ text: 'One ' + (v.k === 2 ? 'tenth' : 'hundredth') + ' less is given.', change: '1/' + (v.k === 2 ? 10 : 100) + ' = 10/' + String(den), say: 'Break it into 10 smaller parts.' });
        s.push({ text: 'Add the 10 to the last digit.', change: '10 + ' + v.a[v.k - 1] + ' = ' + last, say: 'Write the missing numerator.' });
        return out({ prompt: 'Break apart ' + fr2 + ' another way. Complete.', frame: fr2 + ' = ' + gtxt + ' + []/' + String(den), picture: '', steps: s, mistake: v.a[v.k - 1] + ' = forgot the broken part.' }, ansNum(String(last)));
      }
      if (f === 'sumdec') {
        var terms = v.w ? [String(v.w)] : [];
        v.a.forEach(function (x, j) { if (x) terms.push(x + '/' + [10, 100, 1000][j]); });
        var nd = v.a[2] ? 3 : 2, val = decStr7(v.w, v.a.slice(0, nd));
        s.push({ text: 'Put each digit in its place.', change: v.a.slice(0, nd).map(function (x, j) { return x + ' ' + DW7[j + 1]; }).join(', '), say: 'Use 0 for an empty place.' });
        s.push({ text: 'Write the decimal.', change: terms.join(' + ') + ' = ' + val, say: 'Read it back to check.' });
        return out({ prompt: 'Write the sum as a decimal.', frame: terms.join(' + ') + ' = []', picture: '', steps: s, mistake: v.a.slice(0, nd).indexOf(0) >= 0 ? decStr7(v.w, v.a.filter(function (x) { return x; })) + ' = left out the 0.' : 'Put a digit in the wrong place.' }, ansNum(val));
      }
      if (f === 'expand') {
        var xe = decStr7(v.w, v.a), fr3 = ['1/10', '1/100', '1/1000'].slice(0, v.a.length);
        s.push({ text: 'Read each digit after the point.', change: v.a.map(function (x, j) { return x + ' ' + DW7[j + 1]; }).join(', '), say: 'Tenths, hundredths, thousandths.' });
        s.push({ text: 'Write each digit before its fraction.', change: v.a.join(', '), say: 'A 0 digit is 0 × its place.' });
        var fe = v.w + ' × 1 + ' + fr3.map(function (q) { return '[] × ' + q; }).join(' + ');
        return { prompt: P.ask === 'write' ? 'Write ' + xe + ' in expanded form with fractions.' : 'Complete the expanded form of ' + xe + '.', frame: P.ask === 'write' ? fe : xe + ' = ' + fe, picture: '',
          ans: v.a.map(String), join: ', ', leak: 'joined', steps: s, mistake: 'Put the digits in the wrong places.', meta: { format: 'number', answerText: v.a.join(', ') } };
      }
      if (f === 'toword') {
        var xt = decStr7(0, v.a), cnt = Number(v.a.join('')), dw = DW7[v.a.length];
        s.push({ text: 'Find the last place.', change: dw, say: 'The last digit is in the ' + dw + ' place.' });
        s.push({ text: 'Read the digits after the point.', change: cnt + ' ' + dw, say: words7(cnt) + ' ' + (cnt === 1 ? dw.replace(/s$/, '') : dw) + '.' });
        return out({ prompt: 'Write ' + xt + ' in word form.', frame: '[] ' + dw, picture: '', steps: s, mistake: 'Used the wrong place name.' }, ansNum(String(cnt)));
      }
      if (f === 'fromword') {
        var cnt2 = Number(v.a.join('')), dw2 = DW7[v.a.length], val2 = decStr7(v.w, v.a);
        s.push({ text: 'Write the whole number.', change: v.w + '.', say: '"And" is the decimal point.' });
        s.push({ text: 'The last digit goes in the ' + dw2 + ' place.', change: val2, say: 'Use 0 for an empty place.' });
        return out({ prompt: 'Write the number: ' + words7(v.w) + ' and ' + words7(cnt2) + ' ' + (cnt2 === 1 ? dw2.replace(/s$/, '') : dw2) + '.', frame: '[]', picture: '', steps: s, mistake: String(cnt2).length < v.a.length ? v.w + '.' + cnt2 + ' = forgot the 0.' : 'Used the wrong place.' }, ansNum(val2));
      }
      if (f === 'pvnum') {
        var list = v.pl.map(function (p, j) { return v.a[j] + ' ' + (v.a[j] === 1 ? PLACE1[p] : PLACE7[p]); });
        var wv = 0, fd = [];
        v.pl.forEach(function (p, j) { if (p >= 0) wv = wv * 10 + v.a[j]; else fd.push(v.a[j]); });
        var val3 = decStr7(wv, fd);
        s.push({ text: 'Put each digit in its column.', change: list.join(', '), say: 'Start with the biggest place.' });
        s.push({ text: 'Write the number.' + (v.a.indexOf(0) >= 0 ? ' Keep the 0.' : ''), change: val3, say: 'The point goes after the ones.' });
        return out({ prompt: 'Write the number: ' + list.join(', ') + '.', frame: '[]', picture: '', steps: s, mistake: v.a.indexOf(0) >= 0 ? 'Left out the 0.' : 'Put the point in the wrong place.' }, ansNum(val3));
      }
      if (f === 'th') {
        var parts7 = v.rows.map(function (q) { return q.n + '/' + String(q.d) + ' = []/' + String(q.to); }), ans7 = v.rows.map(function (q) { return String(q.n * q.to / q.d); });
        v.rows.forEach(function (q, j) { var m = q.to > q.d ? q.to / q.d : q.d / q.to; s.push({ text: (q.to > q.d ? 'Multiply' : 'Divide') + ' the top and the bottom by ' + m + '.', change: q.n + '/' + String(q.d) + ' = ' + ans7[j] + '/' + String(q.to), say: 'The same amount, a different number of parts.' }); });
        if (s.length < 2) s.push({ text: 'Check: the same amount.', change: ans7[0] + '/' + String(v.rows[0].to), say: 'Both fractions show the same amount.' });
        return { prompt: 'Complete.', frame: parts7.join('    '), picture: '', ans: ans7, join: ', ', leak: 'joined', steps: s, mistake: 'Changed only the denominator.', meta: { format: 'number', answerText: ans7.join(', ') } };
      }
      if (f === 'conv') {
        var lefts = [], ansC = [], groups = [], txts = [];
        v.items.forEach(function (it, j) {
          var den = Math.pow(10, it.k), d7 = trim0(dstr(it.w * den + it.x, it.k));
          if (v.kind === 'f2d') { lefts.push((it.w ? it.w + ' ' : '') + it.x + '/' + String(den)); ansC.push(d7); txts.push(d7); }
          else if (v.kind === 'w2d') { lefts.push((it.w ? it.w + ' and ' : '') + it.x + ' ' + (it.x === 1 ? DW7[it.k].replace(/s$/, '') : DW7[it.k])); ansC.push(d7); txts.push(d7); }
          else { lefts.push(v.kind === 'd2f' ? d7 : it.x + ' ' + (it.x === 1 ? DW7[it.k].replace(/s$/, '') : DW7[it.k])); ansC.push(String(it.x), String(den)); groups.push([2 * j, 2 * j + 1]); txts.push(it.x + '/' + den); }
        });
        s.push({ text: v.kind === 'd2f' ? 'The last digit tells the denominator.' : 'Find the place of the last digit.', change: v.items.map(function (it) { return DW7[it.k]; }).join(', '), say: 'Tenths, hundredths, thousandths.' });
        s.push({ text: v.items.length > 1 ? 'Write each one.' : 'Write it.', change: txts.join(', '), say: 'Read ' + (v.items.length > 1 ? 'them' : 'it') + ' back to check.' });
        var frameC = lefts.map(function (l) { return l + ' = []'; }).join('    ');
        var pr = { f2d: 'Write each fraction as a decimal.', d2f: 'Write each decimal as a fraction.', w2d: 'Write each number as a decimal.', w2f: 'Write each one as a fraction.' }[v.kind];
        if (v.items.length === 1) pr = pr.replace('each fraction', 'the fraction').replace('each decimal', 'the decimal').replace('each number', 'the number').replace('each one', 'it');
        if (v.kind === 'd2f' || v.kind === 'w2f') return { prompt: pr, frame: frameC, picture: '', ans: ansC, join: ', ', leak: 'joined', steps: s, mistake: 'Used the wrong denominator.', meta: { format: 'fractions', groups: groups, answerText: txts.join(', '), n: txts.length } };
        return { prompt: pr, frame: frameC, picture: '', ans: ansC, join: ', ', steps: s, mistake: 'Put the digits in the wrong place.', meta: { format: 'number', answerText: txts.join(', ') } };
      }
      // digpick
      var r7 = mulberry(K.fnv(v.src + v.opts.join(','))), items = shuffle(r7, v.opts.slice()), right = items.indexOf(v.opts[0]);
      var val = function (p) { return trim0(dstr(v.dg * Math.pow(10, p + 3), 3)); };
      s.push({ text: 'Find the value of the ' + v.dg + ' in ' + v.src + '.', change: val(v.base), say: 'Look at its place.' });
      s.push({ text: v.rel === 'ten' ? 'Find 10 times that value.' : 'Find 1/10 of that value.', change: (v.rel === 'ten' ? val(v.base) + ' × 10 = ' : val(v.base) + ' ÷ 10 = ') + val(v.tgt), say: v.rel === 'ten' ? 'One place to the left.' : 'One place to the right.' });
      s.push({ text: 'Find the number with that value.', change: items[right], say: 'Circle it.' });
      return { prompt: 'Which number has ' + (v.dg === 8 ? 'an ' : 'a ') + v.dg + ' worth ' + (v.rel === 'ten' ? '10 times' : '1/10 of') + ' the ' + v.dg + ' in ' + v.src + '? Circle it.', frame: '', picture: '', ans: [items[right]],
        choices: { style: 'circle', items: items, right: right, why: items.map(function (o, j) { return j === right ? '' : 'its ' + v.dg + ' is not worth ' + val(v.tgt); }) },
        steps: s, mistake: 'Looked at the digit, not its place.', meta: { form: f } };
    }
  });
  demo('fractions_story', [
    { label: 'G5, a whole divided by a unit fraction', params: { grade: 'G5', kind: 'divunit', tier: 1 }, values: { kind: 'divunit', ctx: 269748631, x: { n: 1, d: 4 }, n: 4, R: { n: 16, d: 1 } }, src: 'G5 Divide a whole number by a unit fraction · We Do 2 (close)' },
    { label: 'G4, add two fractions, related denominators', params: { grade: 'G4', kind: 'add', tier: 3, w1: 1 }, values: { kind: 'add', ctx: 81554445, x: { n: 1, d: 4 }, y: { n: 9, d: 16 }, R: { n: 13, d: 16 } }, src: 'G4 Add fractions within 1 · You Do 5 (close)' }]);
  demo('fractions_frames', [
    { label: 'G4, break apart thousandths', params: { grade: 'G4', form: 'part', tier: 1 }, values: { form: 'part', k: 3, a: [1, 4, 3], dec: false }, src: 'G4 Thousandths as fractions · I Do 2 (exact)' },
    { label: 'G5, a digit worth 10 times', params: { grade: 'G5', form: 'digpick', tier: 1, nch: 4 }, values: { form: 'digpick', dg: 4, src: '86.43', opts: ['54.66', '77.48', '68.54', '43.89'], rel: 'ten', tgt: 0, base: -1 }, src: 'G5 Compare digit values · You Do 3 (close)' }]);
  // ======================================================================== END ROUND 7

  // ======================================================================== ROUND 8 (r4, 18 Dec): missing parts of fraction
  // sums, three-term sums and two-step stories. Every tier is a step (simple), so Easier and Harder move one rung.
  //   fractions_missing  a + [] = c or a − [] = c (params.op) with fractions. The tier says what is shown: the missing
  //                      numerator (its denominator is in the frame), the missing mixed number (whole and numerator boxes), or
  //                      the whole missing fraction (lowest terms, so there is one answer). params.form 'colors': a bar in 2 or
  //                      3 colors, n/d = []/d + []/d ("Look at the colors. Complete the sum.").
  //   fractions_three    three fractions added and subtracted (a + b + c, a − b + c, a − b − c); the answer in lowest terms.
  //   fractions_story2   two-step stories (params.kind): take (two or three amounts used or given away), change (buy, pay, find
  //                      the change), addsplit (put two amounts together, then share into 10 or 100 equal parts), rest (a fraction
  //                      of a part, of what is left, of the rest, or two fractions of one amount), whole (find the whole from
  //                      what is left), perim (the perimeter of a rectangle or a triangle with decimal or fraction sides).
  // Solvers: strands/fractions8_test.js (they read the frame, the picture's colors and the story only).
  function fr8(o) { return M(o.w, o.n, o.d); }
  function val8(o) { return q5(o.w * o.d + o.n, o.d); }
  var T8 = {
    '+': [{ id: 'sp' }, { id: 'si' }, { id: 'rp' }, { id: 'th' }, { id: 'rm' }, { id: 'ma' }, { id: 'ws' }, { id: 'wr' }, { id: 'nm' }, { id: 'nw' }],
    '−': [{ id: 'sp' }, { id: 'si' }, { id: 'rp' }, { id: 'rn' }],
    colors: [{ id: 'c2' }, { id: 'c2b' }, { id: 'c3' }]
  };
  Object.keys(T8).forEach(function (k) { T8[k].forEach(function (t) { t.simple = 1; }); });
  function relDen8(r) { for (var i = 0; i < 50; i++) { var b = ri(r, 2, 6), m = ri(r, 2, 4); if (b * m <= 24) return [b, m]; } return [3, 4]; }
  function coprimeIn8(r, lo, hi, d) { for (var i = 0; i < 60; i++) { var n = ri(r, lo, hi); if (gcd(n, d) === 1) return n; } return null; }
  function pickMiss8(r, t, P) {
    var sub = P.op === '−';
    for (var tries = 0; tries < 4000; tries++) {
      var id = t.id, a, x, c, d, an, xn, cn, bm, b, mlt, L, A, C;
      if (id === 'c2' || id === 'c2b' || id === 'c3') {
        var np = id === 'c3' ? 3 : 2;
        d = id === 'c2' ? ri(r, 4, 6) : ri(r, 6, 10);
        var N = ri(r, np + 1, d - 1), parts = [], left = N;
        for (var i = 0; i < np - 1; i++) { var k = ri(r, 1, left - (np - 1 - i)); parts.push(k); left -= k; }
        parts.push(left);
        if (parts.some(function (k) { return k < 1; })) continue;
        if (id === 'c2b' && d < 7) continue;
        return { form: 'colors', d: d, N: N, parts: parts };
      }
      if (id === 'sp') {
        d = ri(r, 3, 12);
        if (!sub) { an = ri(r, 1, d - 2); xn = ri(r, 1, d - 1 - an); if (xn < 1 || gcd(an, d) !== 1) continue; a = { w: 0, n: an, d: d }; x = { w: 0, n: xn, d: d }; c = { w: 0, n: an + xn, d: d }; }
        else { cn = ri(r, 1, d - 2); xn = ri(r, 1, d - 1 - cn); if (xn < 1) continue; a = { w: 0, n: cn + xn, d: d }; x = { w: 0, n: xn, d: d }; c = { w: 0, n: cn, d: d }; }
      } else if (id === 'si') {
        d = ri(r, 3, 10);
        if (!sub) { an = ri(r, 2, d - 1); cn = ri(r, d + 1, 2 * d - 1); xn = cn - an; if (xn < 1 || xn === d || gcd(an, d) !== 1) continue; a = { w: 0, n: an, d: d }; x = { w: 0, n: xn, d: d }; c = { w: 0, n: cn, d: d }; }
        else { an = ri(r, d + 1, 2 * d - 1); if (an - d + 1 > d - 1) continue; cn = ri(r, Math.max(1, an - d + 1), d - 1); xn = an - cn; if (xn < 1 || xn >= d) continue; a = { w: 0, n: an, d: d }; x = { w: 0, n: xn, d: d }; c = { w: 0, n: cn, d: d }; }
      } else if (id === 'rp' || id === 'rn' || id === 'rm' || id === 'nm' || id === 'ma') {
        bm = relDen8(r); b = bm[0]; mlt = bm[1]; L = b * mlt;
        an = coprimeIn8(r, 1, b - 1, b); if (an == null) continue;
        A = an * mlt;
        if (sub) {
          cn = coprimeIn8(r, 1, A - 1, L); if (cn == null || cn >= A) continue;
          xn = A - cn; if (id === 'rn' && gcd(xn, L) !== 1) continue;
          a = { w: 0, n: an, d: b }; x = { w: 0, n: xn, d: L }; c = { w: 0, n: cn, d: L };
        } else if (id === 'rp' || id === 'ma') {
          cn = coprimeIn8(r, A + 1, L - 1, L); if (cn == null || cn <= A) continue;
          xn = cn - A; var W8 = id === 'ma' ? ri(r, 1, 5) : 0;
          a = { w: W8, n: an, d: b }; x = { w: 0, n: xn, d: L }; c = { w: W8, n: cn, d: L };
        } else {
          var cr = coprimeIn8(r, 1, L - 1, L); if (cr == null) continue;
          xn = L + cr - A; if (xn < 1 || xn >= L) continue;
          if (id === 'nm' && gcd(xn, L) !== 1) continue;
          a = { w: 0, n: an, d: b }; x = { w: 0, n: xn, d: L }; c = { w: 1, n: cr, d: L };
        }
      } else if (id === 'th') {
        an = pick(r, [1, 3, 7]); cn = ri(r, 10 * an + 1, 99); if (cn % 10 === 0) continue;
        a = { w: 0, n: an, d: 10 }; x = { w: 0, n: cn - 10 * an, d: 100 }; c = { w: 0, n: cn, d: 100 };
      } else if (id === 'ws') {
        d = ri(r, 3, 10); var W1 = ri(r, 1, 4), W2 = ri(r, 1, 5); an = ri(r, 1, d - 2); xn = ri(r, 1, d - 1 - an); if (xn < 1) continue;
        if (W1 === W2 && an === xn) continue;
        a = { w: W1, n: an, d: d }; x = { w: W2, n: xn, d: d }; c = { w: W1 + W2, n: an + xn, d: d };
      } else if (id === 'wr') {
        var DS = [2, 3, 4, 5, 6, 8, 10]; b = pick(r, DS); var e = pick(r, DS); if (b === e) continue;
        L = lcm(b, e); if (L > 24 || L === b) continue;
        an = coprimeIn8(r, 1, b - 1, b); cn = coprimeIn8(r, 1, e - 1, e); if (an == null || cn == null) continue;
        A = an * L / b; C = cn * L / e; if (C <= A) continue;
        var V1 = ri(r, 1, 4), V2 = ri(r, 1, 5);
        a = { w: V1, n: an, d: b }; x = { w: V2, n: C - A, d: L }; c = { w: V1 + V2, n: cn, d: e };
      } else if (id === 'nw') {
        b = ri(r, 2, 8); an = coprimeIn8(r, 1, b - 1, b); if (an == null) continue;
        var Wn = ri(r, 1, 6), Nn = Wn + ri(r, 2, 7);
        a = { w: Wn, n: an, d: b }; x = { w: Nn - Wn - 1, n: b - an, d: b }; c = { w: Nn, n: 0, d: 1 };
      }
      if (!a) continue;
      var lhs = sub ? qs5(val8(a), val8(x)) : qa5(val8(a), val8(x));
      if (!qeq5(lhs, val8(c))) continue;
      return { form: 'sum', op: sub ? '−' : '+', id: id, a: a, x: x, c: c };
    }
    throw new Error('fractions_missing');
  }
  var SHOW8 = { sp: 'num', si: 'num', rp: 'num', th: 'num', rm: 'num', ma: 'num', ws: 'whole', wr: 'whole', nm: 'none', rn: 'none', nw: 'none' };
  var COL8 = [BLUE, ORNG, GREEN];
  reg5('fractions_missing', {
    label: 'Find the missing part of a fraction sum', grades: ['G4', 'G5'],
    tiers: function (P) { return P.form === 'colors' ? T8.colors : P.op === '−' ? T8['−'] : T8['+']; },
    defaultTier: function (P, list) { return P.form === 'colors' ? 1 : P.op === '−' ? 2 : 2; },
    pick: function (r, t, P) { return pickMiss8(r, t, P); },
    build: function (v, P) {
      var s = [];
      if (v.form === 'colors') {
        var d = v.d, fills = [], at = 0, g = '';
        v.parts.forEach(function (k, j) { for (var i = 0; i < k; i++) fills[at++] = COL8[j]; });
        var cw = 480 / d;
        for (var i = 0; i < d; i++) g += '<rect data-col="' + (fills[i] ? COL8.indexOf(fills[i]) : -1) + '" x="' + f2(4 + i * cw) + '" y="4" width="' + f2(cw) + '" height="140" fill="' + (fills[i] || '#fff') + '" stroke="' + INK + '" stroke-width="2"/>';
        var pic = svgWrap(488, 148, '<g data-part="bar0">' + g + '</g>', 'fraction bar in colors');
        var full = v.parts.map(function (k) { return F(k, d); }).join(' + ');
        s.push({ text: 'Count the parts of each color.', change: v.parts.join(', '), say: 'Each color is one part of the sum.' });
        s.push({ text: 'The denominator stays ' + d + '.', change: 'all in ' + denWord(d), say: 'We add ' + denWord(d) + '. Only the numerators change.' });
        s.push({ text: 'Write the sum.', change: F(v.N, d) + ' = ' + full, say: 'The colors add to ' + F(v.N, d) + '.' });
        return { prompt: 'Look at the colors. Complete the sum.', frame: F(v.N, d) + ' = ' + v.parts.map(function () { return '[]/' + d; }).join(' + '), picture: pic,
          ans: v.parts.map(String), join: ', ', leak: 'joined', steps: s, mistake: 'Counted the white parts too.', meta: { format: 'number', answerText: full, form: 'colors' } };
      }
      var a = v.a, x = v.x, c = v.c, op = v.op, sub = op === '−', show = SHOW8[v.id], L = x.d, ax = fr8(a), cx = fr8(c), xs = fr8(x);
      var xf = show === 'num' ? '[]/' + L : show === 'whole' ? '[] []/' + L : '[]';
      var frame = ax + ' ' + op + ' ' + xf + ' = ' + cx;
      var A = (a.w * a.d + a.n) * (L / a.d), Cn = c.d === 1 ? c.w * L : (c.w * c.d + c.n) * (L / c.d), X = x.w * L + x.n;
      if (show === 'whole') {
        var Af = a.n * L / a.d, Cf = c.n * L / c.d;
        if (a.d !== L || c.d !== L) s.push({ text: 'Make the denominators the same.', change: F(a.n, a.d) + ' = ' + F(Af, L) + ', ' + F(c.n, c.d) + ' = ' + F(Cf, L), say: 'Use ' + denWord(L) + '.' });
        s.push({ text: 'Find the missing wholes.', change: c.w + ' − ' + a.w + ' = ' + x.w, say: c.w + ' wholes take away ' + a.w + '.' });
        s.push({ text: 'Find the missing numerator.', change: Cf + ' − ' + Af + ' = ' + x.n, say: Cf + ' ' + denWord(L) + ' take away ' + Af + '.' });
        s.push({ text: 'Write the sum.', change: ax + ' + ' + xs + ' = ' + cx, say: 'The missing number is ' + xs + '.' });
        return out({ prompt: 'Find the missing mixed number.', frame: frame, picture: '', steps: s, mistake: (c.w + a.w) + ' ' + x.n + '/' + L + ' = added the wholes.' },
          { ans: [String(x.w), String(x.n)], join: ' ', leak: 'joined', format: 'number', text: xs }, { id: v.id });
      }
      if (show === 'none' && v.id === 'nw') {
        s.push({ text: 'Make the next whole number.', change: ax + ' + ' + F(x.n, x.d) + ' = ' + (a.w + 1), say: F(x.n, x.d) + ' more makes ' + (a.w + 1) + '.' });
        s.push({ text: 'Count on to ' + c.w + '.', change: c.w + ' − ' + (a.w + 1) + ' = ' + x.w, say: x.w + ' more wholes.' });
        s.push({ text: 'Put the parts together.', change: x.w + ' + ' + F(x.n, x.d) + ' = ' + xs, say: 'The missing number is ' + xs + '.' });
        return out({ prompt: 'Find the missing number.', frame: frame, picture: '', steps: s, mistake: (c.w - a.w) + ' ' + F(a.n, a.d) + ' = took away the whole numbers only.' }, ansMixed(x.w, x.n, x.d), { id: v.id });
      }
      if (a.d !== L || a.w) s.push({ text: a.w && a.d === L ? 'Change ' + ax + ' to ' + denWord(L) + '.' : 'Make the denominators the same.', change: ax + ' = ' + F(A, L), say: 'Use ' + denWord(L) + ' for every part.' });
      if (c.w || c.d !== L) s.push({ text: 'Change ' + cx + ' to ' + denWord(L) + '.', change: cx + ' = ' + F(Cn, L), say: 'Write it as an improper fraction.' });
      if (!s.length) s.push({ text: 'The denominators are the same.', change: 'all in ' + denWord(L), say: 'Only the numerators change.' });
      s.push({ text: 'Find the missing numerator.', change: sub ? A + ' − ' + Cn + ' = ' + X : Cn + ' − ' + A + ' = ' + X, say: sub ? 'Take away the answer from the start.' : 'Take away the part you know from the total.' });
      s.push({ text: 'Write the ' + (sub ? 'subtraction.' : 'sum.'), change: ax + ' ' + op + ' ' + F(X, L) + ' = ' + cx, say: 'Check: it makes ' + cx + '.' });
      if (show === 'num') {
        var wrong = sub ? (A + Cn) : (Cn + A), wtxt = sub ? 'added, not subtracted.' : 'added, not found the missing part.';
        if (a.d !== L && !a.w) { wrong = sub ? Math.abs(a.n - Cn) : Cn - a.n; wtxt = 'did not change ' + F(a.n, a.d) + ' to ' + (L === 100 ? 'hundredths' : denWord(L)) + '.'; }
        if (wrong === X || wrong < 1) { wrong = sub ? A + Cn : Cn + A; wtxt = 'added, not found the missing part.'; }
        return out({ prompt: 'Find the missing numerator.', frame: frame, picture: '', steps: s, mistake: wrong + ' = ' + wtxt },
          { ans: [String(X)], format: 'number', text: F(X, L) }, { id: v.id });
      }
      var res = toMixed(X, L);
      s[s.length - 1] = { text: 'Write the missing fraction.', change: ax + ' ' + op + ' ' + xs + ' = ' + cx, say: 'The missing number is ' + xs + '.' };
      return out({ prompt: res.w ? 'Find the missing number.' : 'Find the missing fraction.', frame: frame, picture: '', steps: s,
        mistake: (sub ? 'Added' : 'Subtracted') + ' the denominators too.' }, res.w ? ansMixed(res.w, res.n, res.d) : ansFrac(res.n, res.d), { id: v.id });
    }
  });

  // ---- fractions_three: three fractions with + and −
  var T8THREE = [{ k: 'same', ops: '++' }, { k: 'rel', ops: '++' }, { k: 'unit', ops: '++' }, { k: 'relmix', ops: '−+' }, { k: 'anymix', ops: '−−' }].map(function (t) { t.simple = 1; return t; });
  function pickThree8(r, t) {
    for (var tries = 0; tries < 4000; tries++) {
      var fs = [], i, L;
      if (t.k === 'same') { var d = ri(r, 5, 12); for (i = 0; i < 3; i++) fs.push({ w: 0, n: coprimeIn8(r, 1, d - 1, d) || 1, d: d }); }
      else if (t.k === 'rel' || t.k === 'relmix') {
        L = pick(r, [6, 8, 10, 12, 16, 18, 20, 24]); var dv = []; for (i = 2; i < L; i++) if (L % i === 0) dv.push(i);
        var ds = [L, pick(r, dv), pick(r, dv)];
        ds = shuffle(r, ds);
        for (i = 0; i < 3; i++) { var n = coprimeIn8(r, 1, ds[i] - 1, ds[i]); if (n == null) break; fs.push({ w: 0, n: n, d: ds[i] }); }
        if (fs.length < 3) continue;
        if (t.k === 'relmix') fs[0].w = ri(r, 1, 3);
      } else if (t.k === 'unit') {
        var u = [2, 3, 4, 5, 6, 8, 10, 12], a = pick(r, u), b = pick(r, u), c = pick(r, u);
        if (a === b || b === c || a === c || lcm(lcm(a, b), c) > 24 || lcm(lcm(a, b), c) === Math.max(a, b, c)) continue;
        fs = [{ w: 0, n: 1, d: a }, { w: 0, n: 1, d: b }, { w: 0, n: 1, d: c }];
      } else {
        var D = [2, 3, 4, 5, 6, 8, 10, 12], ds2 = [pick(r, D), pick(r, D), pick(r, D)];
        if (ds2[0] === ds2[1] && ds2[1] === ds2[2]) continue;
        if (lcm(lcm(ds2[0], ds2[1]), ds2[2]) > 30) continue;
        if (ds2[0] % ds2[1] === 0 && ds2[0] % ds2[2] === 0 || ds2[1] % ds2[0] === 0 && ds2[2] % ds2[0] === 0) continue; // not all related
        for (i = 0; i < 3; i++) { var n2 = coprimeIn8(r, 1, ds2[i] - 1, ds2[i]); if (n2 == null) break; fs.push({ w: i === 0 ? ri(r, 3, 6) : ri(r, 0, 2), n: n2, d: ds2[i] }); }
        if (fs.length < 3) continue;
        if (!fs[1].w && !fs[2].w) continue;
      }
      var ops = t.k === 'relmix' && r() < 0.5 ? ['+', '−'] : t.ops.split(''), tot = val8(fs[0]), ok = true;
      for (i = 1; i < 3; i++) { tot = ops[i - 1] === '+' ? qa5(tot, val8(fs[i])) : qs5(tot, val8(fs[i])); if (tot.n <= 0) ok = false; }
      if (!ok) continue;
      if (t.k === 'unit' || t.k === 'rel') { if (tot.n > 2 * tot.d) continue; }
      return { fs: fs, ops: ops, k: t.k };
    }
    throw new Error('fractions_three');
  }
  reg5('fractions_three', {
    label: 'Add and subtract three fractions', grades: ['G4', 'G5'], defaults: { G4: 1, G5: 1 },
    tiers: function () { return T8THREE; },
    pick: function (r, t) { return pickThree8(r, t); },
    build: function (v) {
      var fs = v.fs, ops = v.ops, L = fs.reduce(function (m, f) { return lcm(m, f.d); }, 1), s = [];
      var expr = fr8(fs[0]) + ' ' + ops[0] + ' ' + fr8(fs[1]) + ' ' + ops[1] + ' ' + fr8(fs[2]);
      var nums = fs.map(function (f) { return (f.w * f.d + f.n) * (L / f.d); });
      var T = nums[0] + (ops[0] === '+' ? nums[1] : -nums[1]) + (ops[1] === '+' ? nums[2] : -nums[2]);
      var R = q5(T, L), w = Math.floor(R.n / R.d), n = R.n % R.d;
      var a = n === 0 ? ansNum(String(w)) : w ? ansMixed(w, n, R.d) : ansFrac(n, R.d);
      var lt8 = nums.map(function (k) { return F(k, L); });
      if (fs.some(function (f) { return f.d !== L || f.w; })) s.push({ text: 'Make the denominators the same.', change: 'all in ' + denWord(L) + ' (' + L + ')', say: 'Find a common denominator: ' + L + '.' });
      s.push({ text: 'Write each fraction in ' + denWord(L) + '.', change: lt8[0] + ' ' + ops[0] + ' ' + lt8[1] + ' ' + ops[1] + ' ' + lt8[2], say: fs.some(function (f) { return f.w; }) ? 'Change mixed numbers to improper fractions.' : 'All the parts are the same size now.' });
      s.push({ text: 'Work from left to right.', change: F(T, L), say: 'Add or subtract the numerators in order.' });
      if (R.d !== L || T >= L) s.push({ text: 'Simplify.', change: F(T, L) + ' = ' + a.text, say: 'Write it in its simplest form.' });
      s.push({ text: 'Write the answer.', change: expr + ' = ' + a.text, say: 'The answer is ' + a.text + '.' });
      return out({ prompt: 'Find the answer. Write it in its simplest form.', frame: expr + ' = []', picture: '', steps: s.slice(-6),
        mistake: ops[0] === '+' && ops[1] === '+' ? 'Added the denominators too.' : 'Subtracted in the wrong order.' }, a, { k: v.k });
    }
  });

  // ---- fractions_story2: two-step stories
  var T8S = {
    tenths: [{ n: 1 }, { n: 2 }, { n: 3 }],
    cm: [{ n: 1 }, { n: 2 }, { n: 3 }],
    dec: [{ c: 'w1' }, { c: 'w2' }, { c: 'x1' }, { c: 'x2' }],
    frac: [{ c: 'f0' }, { c: 'f1' }, { c: 'f2' }, { c: 'f3' }, { c: 'f4' }],
    change: [{ c: 'two' }, { c: 'each' }, { c: 'per' }],
    addsplit: [{ c: 's0' }, { c: 's1' }, { c: 's2' }],
    rest: [{ c: 'part' }, { c: 'rest' }, { c: 'other' }, { c: 'both' }],
    whole: [{ c: 'w0' }, { c: 'w1' }, { c: 'w2' }],
    perim: [{ c: 'p0' }, { c: 'p1' }, { c: 'p2' }, { c: 'p3' }]
  };
  Object.keys(T8S).forEach(function (k) { T8S[k].forEach(function (t) { t.simple = 1; }); });
  function s8key(P) { return P.kind === 'take' ? (T8S[P.num] ? P.num : 'frac') : T8S[P.kind] ? P.kind : 'change'; }
  var DEF8 = { tenths: 1, cm: 1, dec: 1, frac: 2, change: 1, addsplit: 1, rest: 1, whole: 1, perim: 1 };
  var OBJ8 = ['straws', 'pencils', 'stickers', 'dates', 'cards', 'shells'];
  function names8(r, k) { var out = []; while (out.length < k) { var n = pick(r, K.NAMES); if (out.indexOf(n) < 0) out.push(n); } return out; }
  function pickStory8(r, t, P) {
    var key = s8key(P), i;
    for (var tries = 0; tries < 4000; tries++) {
      var v = { key: key, ctx: ri(r, 1, 1e9) };
      if (key === 'tenths' || key === 'cm') {
        var tot = key === 'tenths' ? 10 : 100, takes = [], left = tot;
        for (i = 0; i < t.n; i++) { var k = key === 'tenths' ? ri(r, 1, 4) : ri(r, 11, 39); takes.push(k); left -= k; }
        if (left < 1 || (key === 'cm' && left % 10 === 0)) continue;
        v.takes = takes; v.left = left; return v;
      }
      if (key === 'dec') {
        var dp = t.c === 'w1' || t.c === 'x1' ? 1 : 2, S, ys = [];
        if (t.c === 'w1') S = ri(r, 6, 9);
        else if (t.c === 'w2') S = ri(r, 51, 99);
        else if (t.c === 'x1') S = ri(r, 11, 19);
        else S = ri(r, 101, 199);
        var y1 = dp === 2 ? ri(r, 1, 9) * 10 : ri(r, 1, t.c === 'x1' ? 9 : 5), y2 = dp === 2 ? ri(r, 11, t.c === 'x2' ? 79 : 49) : ri(r, 1, t.c === 'x1' ? 9 : 5);
        if (dp === 2 && (S % 10 === 0 || y2 % 10 === 0)) continue;
        var L8 = S - y1 - y2; if (L8 < 1) continue;
        if ((t.c === 'x1' || t.c === 'x2') && (L8 >= (dp === 2 ? 100 : 10) || S - y1 < (dp === 2 ? 100 : 10))) continue;   // across 1: from more than 1 to less than 1
        if ((t.c === 'w2' || t.c === 'x2') && L8 % 10 === 0 && r() < 0.7) continue;
        v.dp = dp; v.S = S; v.ys = [y1, y2]; v.left = L8; v.bottle = r() < 0.5; return v;
      }
      if (key === 'frac') {
        var c = t.c, d, st, y = [];
        if (c === 'f0') { d = ri(r, 5, 12); var n0 = ri(r, 4, d - 1); y = [{ w: 0, n: ri(r, 1, n0 - 2), d: d }]; y.push({ w: 0, n: ri(r, 1, n0 - y[0].n - 1), d: d }); st = { w: 0, n: n0, d: d }; }
        else if (c === 'f1') { d = ri(r, 4, 10); var nn = ri(r, 2, d - 1); st = { w: ri(r, 3, 6), n: nn, d: d }; y = [{ w: ri(r, 1, 2), n: 0, d: 1 }, { w: 0, n: ri(r, 1, nn - 1), d: d }]; }
        else if (c === 'f2') { d = ri(r, 3, 8); st = { w: ri(r, 5, 8), n: ri(r, 1, d - 2), d: d }; y = [{ w: ri(r, 1, 2), n: ri(r, st.n + 1, d - 1), d: d }, { w: 1, n: ri(r, 1, d - 1), d: d }]; }
        else if (c === 'f3') { var bm = relDen8(r); d = bm[0] * bm[1]; st = { w: ri(r, 3, 5), n: coprimeIn8(r, 1, d - 1, d) || 1, d: d }; if (st.n >= d - 1) continue; var nb = coprimeIn8(r, 1, bm[0] - 1, bm[0]); if (nb == null) continue; y = [{ w: 0, n: ri(r, st.n + 1, d - 1), d: d }, { w: 0, n: nb, d: bm[0] }]; if (gcd(y[0].n, d) !== 1) continue; }
        else { var D8 = [2, 3, 4, 5, 6, 8, 10, 12], a8 = pick(r, D8), b8 = pick(r, D8), c8 = pick(r, D8); if (a8 === b8 || b8 === c8 || lcm(lcm(a8, b8), c8) > 24) continue;
          st = { w: 0, n: coprimeIn8(r, 1, a8 - 1, a8) || 1, d: a8 }; y = [{ w: 0, n: coprimeIn8(r, 1, b8 - 1, b8) || 1, d: b8 }, { w: 0, n: coprimeIn8(r, 1, c8 - 1, c8) || 1, d: c8 }]; }
        if (y.some(function (q) { return q.w * q.d + q.n < 1; })) continue;
        if (c !== 'f4' && c !== 'f3' && [st].concat(y).some(function (q) { return q.n > 0 && gcd(q.n, q.d) !== 1; })) continue;
        var r1 = qs5(val8(st), val8(y[0])), r2 = c === 'f4' ? qa5(r1, val8(y[1])) : qs5(r1, val8(y[1]));
        if (r1.n <= 0 || r2.n <= 0) continue;
        if (c === 'f4' && r2.n >= r2.d) continue;
        if (c !== 'f4' && c !== 'f3' && r2.d !== 1 && r2.d !== d) continue;      // same denominators: the answer is in lowest terms as it is
        if (c === 'f2' && y[1].n === 0) continue;
        v.st = st; v.y = y; v.r1 = r1; v.R = r2; v.c = c; return v;
      }
      if (key === 'change') {
        var notes = [5, 10, 20, 50, 100], cost, items;
        if (t.c === 'two') { var p1 = ri(r, 150, 1499), p2 = ri(r, 150, 999); if (p1 % 100 === 0 || p2 % 10 === 0) continue; cost = p1 + p2; items = [p1, p2]; }
        else if (t.c === 'each') { var pe = ri(r, 105, 499), ne = ri(r, 3, 6); if (pe % 10 === 0) continue; cost = pe * ne; items = [pe, ne]; }
        else { var pp = ri(r, 12, 48) * 10, ln = pick(r, [15, 25, 5, 35]); cost = pp * ln / 10; if (cost !== Math.round(cost) || pp % 100 === 0) continue; items = [pp, ln]; }
        var note = notes.filter(function (q) { return q * 100 > cost; })[0]; if (!note || note * 100 - cost < 20 || note * 100 === 2 * cost) continue;
        v.c = t.c; v.items = items; v.cost = cost; v.note = note; return v;
      }
      if (key === 'rest') {
        var fb, fd, fa, fc, N;
        if (t.c === 'rest') { fb = ri(r, 2, 4); fa = 1; fd = ri(r, 2, 5); fc = 1; N = ri(r, 4, 20) * 10; if ((N % fb) || ((N - N / fb) % fd)) continue; }
        else if (t.c === 'part') { fb = ri(r, 3, 6); fa = coprimeIn8(r, 2, fb - 1, fb); fd = ri(r, 2, 5); fc = ri(r, 1, fd - 1); if (fa == null || gcd(fc, fd) !== 1) continue; N = fb * ri(r, 2, 12); if ((N / fb * fa) % fd) continue; }
        else if (t.c === 'other') { fb = ri(r, 3, 9); fa = coprimeIn8(r, 2, fb - 1, fb); fd = ri(r, 2, 5); fc = ri(r, 1, fd - 1); if (fa == null || gcd(fc, fd) !== 1) continue; N = fb * ri(r, 10, 70); if (N > 600 || ((N - N / fb * fa) % fd) || (N - N / fb * fa) / fd * fc < 10) continue; }
        else { var D9 = [2, 3, 4, 5, 6, 8, 10]; fb = pick(r, D9); fd = pick(r, D9); if (fb === fd) continue; fa = coprimeIn8(r, 1, fb - 1, fb); fc = coprimeIn8(r, 1, fd - 1, fd); if (fa == null || fc == null || fa * fd + fc * fb >= fb * fd) continue; var L9 = lcm(fb, fd); N = L9 * ri(r, 2, Math.floor(200 / L9)); if (N < 30 || 2 * (N / fb * fa + N / fd * fc) === N) continue; }
        if (fa === fb || fc === fd) continue;
        v.c = t.c; v.N = N; v.f1 = [fa, fb]; v.f2 = [fc, fd]; return v;
      }
      if (key === 'whole') {
        var wb = ri(r, 3, 8), wa = t.c === 'w0' ? wb - 1 : coprimeIn8(r, 2, wb - 1, wb), unit9;
        if (wa == null || wa < 1 || gcd(wa, wb) !== 1) continue;
        if (t.c === 'w0') unit9 = ri(r, 2, 30) * 10; else unit9 = t.c === 'w1' ? ri(r, 2, 8) * 50 : ri(r, 3, 40);
        if (t.c !== 'w2' && unit9 * wb > (t.c === 'w0' ? 1000 : 2000)) continue;
        if (t.c === 'w2' && (wb - wa) * unit9 < 20) continue;
        if (t.c === 'w2' && (wb - wa) * unit9 > 200) continue;
        if (t.c === 'w2' && wa === wb - wa) continue;
        v.c = t.c; v.a = wa; v.b = wb; v.u = unit9; return v;
      }
      if (key === 'perim') {
        if (t.c === 'p0') { var L0 = ri(r, 21, 129), W0 = ri(r, 11, L0 - 5); if (L0 % 10 === 0 || W0 % 10 === 0) continue; v.c = t.c; v.s = [L0, W0]; return v; }
        var ss = [], dd;
        if (t.c === 'p3') { var D7 = [2, 3, 4, 5, 6, 8]; var ds = [pick(r, D7), pick(r, D7), pick(r, D7)]; if (ds[0] === ds[1] || ds[1] === ds[2] || ds[0] === ds[2] || lcm(lcm(ds[0], ds[1]), ds[2]) > 24) continue; dd = ds; }
        else { var rd = relDen8(r); dd = [rd[0], rd[0] * rd[1]]; if (dd[1] > 12) continue; if (r() < 0.5) dd.reverse(); }
        var bad = false;
        dd.forEach(function (d, j) { var n = coprimeIn8(r, 1, d - 1, d); if (n == null) bad = true; var w = t.c === 'p1' ? (j === 0 ? ri(r, 1, 3) : 0) : ri(r, 1, 4); ss.push({ w: w, n: n || 1, d: d }); });
        if (bad) continue;
        // the length is the longer side, no side is a thin strip, and 3 sides make a real triangle (22 Dec)
        if (t.c !== 'p3' && qcmp5(val8(ss[0]), val8(ss[1])) < 0) ss.reverse();
        if (t.c === 'p1' && ss.some(function (q) { return !q.w && q.n * 2 < q.d; })) continue;
        if (t.c === 'p3') { var sl = ss.map(function (q) { return q.w + q.n / q.d; }).sort(function (p, q) { return p - q; }); if (sl[0] + sl[1] < sl[2] + 0.2) continue; }
        var tot = ss.reduce(function (p, q) { return qa5(p, val8(q)); }, q5(0));
        if (t.c !== 'p3') tot = qm5(tot, q5(2));
        if (tot.d === 1 && r() < 0.8) continue;
        v.c = t.c; v.s = ss; v.R = tot; return v;
      }
      // addsplit
      var a = t.c === 's0' ? ri(r, 1, 6) : t.c === 's1' ? ri(r, 11, 49) : ri(r, 11, 49), b = t.c === 's0' ? ri(r, 1, 9 - a) : ri(r, 11, 49);
      if (t.c === 's0' && a + b > 9) continue;
      if (t.c !== 's0' && (a + b) % 10 === 0) continue;
      if (a === b) continue;
      v.c = t.c; v.a = a; v.b = b; return v;
    }
    throw new Error('fractions_story2');
  }
  function d8(u, dp) { return dstr(u, dp); }
  function qr8(u) { return dstr(u, 2); }
  reg5('fractions_story2', {
    label: 'Two-step fraction and decimal word problems', grades: ['G3', 'G4', 'G5'],
    tiers: function (P) { return T8S[s8key(P)]; },
    defaultTier: function (P, list) { return Math.min(DEF8[s8key(P)] || 1, list.length - 1); },
    pick: function (r, t, P) { return pickStory8(r, t, P); },
    build: function (v, P) {
      var r = mulberry(v.ctx || 7), nm = names8(r, 4), A = nm[0], s = [], key = v.key, i;
      if (key === 'tenths') {
        var ob = pick(r, OBJ8), st = A + ' has 10 ' + ob + '. The 10 ' + ob + ' are 1 whole.';
        v.takes.forEach(function (k, j) { st += ' ' + A + ' gives ' + k + ' ' + (k === 1 ? ob.replace(/s$/, '') : ob) + ' to ' + nm[1 + j] + '.'; });
        var used = v.takes.reduce(function (p, q) { return p + q; }, 0);
        s.push({ text: 'Find how many ' + ob + ' ' + A + ' gives away.', change: v.takes.length > 1 ? v.takes.join(' + ') + ' = ' + used : used + ' ' + (used === 1 ? ob.replace(/s$/, '') : ob), say: 'Add the ' + ob + ' that go.' });
        s.push({ text: 'Find how many are left.', change: '10 − ' + used + ' = ' + v.left, say: v.left + ' of the 10 are left.' });
        s.push({ text: 'Write it as tenths.', change: F(v.left, 10), say: 'Each ' + ob.replace(/s$/, '') + ' is 1 tenth.' });
        return out({ story: st, prompt: 'What fraction of the ' + ob + ' does ' + A + ' have left?', frame: '[] of the ' + ob, picture: '', steps: s, mistake: used === v.left ? F(10 - v.takes[0], 10) + ' = took away only the first number.' : F(used, 10) + ' = wrote the part given away.' },
          ansFrac(v.left, 10), { key: key });
      }
      if (key === 'cm') {
        var st2 = A + ' has 1 m of string (100 cm).';
        v.takes.forEach(function (k, j) { st2 += ' ' + A + ' cuts ' + k + ' cm for ' + nm[1 + j] + '.'; });
        var u2 = v.takes.reduce(function (p, q) { return p + q; }, 0), m2 = trim0(dstr(v.left, 2));
        s.push({ text: v.takes.length > 1 ? 'Add the pieces ' + A + ' cuts.' : 'Find the piece ' + A + ' cuts.', change: (v.takes.length > 1 ? v.takes.join(' + ') + ' = ' : '') + u2 + ' cm', say: 'Find how much string goes.' });
        s.push({ text: 'Take it away from 100 cm.', change: '100 − ' + u2 + ' = ' + v.left + ' cm', say: v.left + ' cm is left.' });
        s.push({ text: '100 cm is 1 m. Write it in meters.', change: v.left + ' cm = ' + m2 + ' m', say: v.left + ' hundredths of a meter.' });
        return { story: st2, prompt: 'How much string is left? Write it in cm and in m.', frame: '[] cm = [] m', picture: '', ans: [String(v.left), m2], join: ', ', leak: 'joined',
          steps: s, mistake: (100 - v.left) + ' cm = wrote the string that is cut.', meta: { format: 'number', answerText: v.left + ' cm = ' + m2 + ' m', key: key } };
      }
      if (key === 'dec') {
        var dS = v.dp, Ss = d8(v.S, dS), y1 = trim0(d8(v.ys[0], dS)), y2 = trim0(d8(v.ys[1], dS)), lf = trim0(d8(v.left, dS)), mid = trim0(d8(v.S - v.ys[0], dS));
        var st3 = v.bottle ? 'A bottle has ' + Ss + ' L of juice. ' + A + ' drinks ' + y1 + ' L. Then ' + nm[1] + ' drinks ' + y2 + ' L.' : 'A ribbon is ' + Ss + ' m long. ' + A + ' cuts off ' + y1 + ' m. Then ' + A + ' cuts off ' + y2 + ' m.';
        var u3 = v.bottle ? 'L' : 'm';
        s.push({ text: 'Take away the first amount.', change: Ss + ' − ' + y1 + ' = ' + mid, say: 'Line up the decimal points.' });
        s.push({ text: 'Take away the second amount.', change: mid + ' − ' + y2 + ' = ' + lf, say: 'Exchange if you need to.' });
        s.push({ text: 'Write the answer with the unit.', change: lf + ' ' + u3, say: 'That is what is left.' });
        return out({ story: st3, prompt: v.bottle ? 'How much juice is left?' : 'How long is the ribbon now?', frame: '[] ' + u3, picture: '', steps: s,
          mistake: v.ys[0] + v.ys[1] === v.left ? mid + ' ' + u3 + ' = took away only the first amount.' : trim0(d8(v.ys[0] + v.ys[1], dS)) + ' ' + u3 + ' = found the part used, not the part left.' }, ansNum(lf), { key: key });
      }
      if (key === 'frac') {
        var y = v.y, X = fr8(v.st), Y1 = v.y[0].n === 0 ? String(v.y[0].w) : fr8(y[0]), Y2 = fr8(y[1]), mids = mixOf5(v.r1), Rr = mixOf5(v.R), st4, q4, fr4;
        var a4 = ansQ6(v.R);
        if (v.c === 'f4') {
          st4 = 'A tank is ' + X + ' full of water. ' + A + ' uses ' + Y1 + ' of the tank. Then ' + A + ' adds ' + Y2 + ' of the tank.';
          q4 = 'How full is the tank now?'; fr4 = '[] full';
          s.push({ text: 'Take away what ' + A + ' uses.', change: X + ' − ' + Y1 + ' = ' + mids, say: 'Make the denominators the same first.' });
          s.push({ text: 'Add what ' + A + ' puts in.', change: mids + ' + ' + Y2 + ' = ' + Rr, say: 'Use a common denominator again.' });
        } else {
          var tp = pick(r, [['A bag has {x} kg of flour. {A} uses {y} kg. Then {A} uses {z} kg.', 'How much flour is left?', '[] kg'],
            ['{A} has {x} m of ribbon. {A} uses {y} m. Then {A} uses {z} m.', 'How much ribbon is left?', '[] m'],
            ['A ribbon is {x} m long. {A} cuts off {y} m. Then {A} cuts off {z} m.', 'How much ribbon is left?', '[] m']]);
          st4 = tp[0].replace('{x}', X).replace('{y}', Y1).replace('{z}', Y2).replace(/\{A\}/g, A); q4 = tp[1]; fr4 = tp[2];
          s.push({ text: 'Take away the first amount.', change: X + ' − ' + Y1 + ' = ' + mids, say: 'Break a whole if you need to.' });
          s.push({ text: 'Take away the second amount.', change: mids + ' − ' + Y2 + ' = ' + Rr, say: y[1].d !== v.st.d ? 'Make the denominators the same.' : 'Break a whole if you need to.' });
        }
        s.push({ text: 'Write the answer.', change: Rr + ' ' + fr4.replace('[] ', ''), say: 'The answer is ' + Rr + '.' });
        return out({ story: st4, prompt: q4, frame: fr4, picture: '', steps: s, mistake: v.c === 'f4' ? 'Subtracted both amounts.' : 'Took away only one amount.' }, a4, { key: key });
      }
      if (key === 'change') {
        var cost = qr8(v.cost), chg = qr8(v.note * 100 - v.cost), st5;
        if (v.c === 'two') {
          st5 = A + ' buys a book for QR ' + qr8(v.items[0]) + ' and a pen for QR ' + qr8(v.items[1]) + '. ' + A + ' pays with QR ' + v.note + '.';
          s.push({ text: 'Add the two prices.', change: qr8(v.items[0]) + ' + ' + qr8(v.items[1]) + ' = ' + cost, say: 'Line up the decimal points.' });
        } else if (v.c === 'each') {
          st5 = 'A comic costs QR ' + qr8(v.items[0]) + '. ' + A + ' buys ' + v.items[1] + ' comics. ' + A + ' pays with a QR ' + v.note + ' note.';
          s.push({ text: 'Multiply the price by ' + v.items[1] + '.', change: qr8(v.items[0]) + ' × ' + v.items[1] + ' = ' + cost, say: 'Multiply, then place the point.' });
        } else {
          var lnS = trim0(dstr(v.items[1], 1));
          st5 = 'Ribbon costs QR ' + qr8(v.items[0]) + ' for 1 m. ' + A + ' buys ' + lnS + ' m. ' + A + ' pays with QR ' + v.note + '.';
          s.push({ text: 'Multiply the price by ' + lnS + '.', change: qr8(v.items[0]) + ' × ' + lnS + ' = ' + cost, say: 'Count the decimal places.' });
        }
        s.push({ text: 'Take the cost away from QR ' + v.note + '.', change: v.note + ' − ' + cost + ' = ' + chg, say: 'The change is what is left.' });
        return { story: st5, prompt: '1. Find the cost. 2. Find the change.', frame: 'Cost: QR []   Change: QR []', picture: '', ans: [cost, chg], join: ', ',
          steps: s, mistake: 'Added the money paid to the cost.', meta: { format: 'number', answerText: 'QR ' + cost + ', QR ' + chg, key: key } };
      }
      if (key === 'rest') {
        var f1 = F(v.f1[0], v.f1[1]), f2 = F(v.f2[0], v.f2[1]), N9 = v.N, p1 = N9 / v.f1[1] * v.f1[0], st9, q9, fr9, ans9, mk9;
        var ofStep = function (f, whole, part, what) { return { text: 'Find ' + f + ' of ' + K.fmt(whole) + '.', change: K.fmt(whole) + ' ÷ ' + f.split('/')[1] + (f.split('/')[0] === '1' ? '' : ' × ' + f.split('/')[0]) + ' = ' + K.fmt(part), say: f.split('/')[0] === '1' ? 'Divide by the denominator.' : 'Divide by the denominator. Multiply by the numerator.' + (what ? ' ' + what : '') }; };
        if (v.c === 'part') {
          var cx = pick(r, [['{A}\'s class has {N} children.', 'of the children are boys.', 'of the boys wear glasses.', 'How many boys wear glasses?', 'boys'],
            ['{A}\'s farm has {N} animals.', 'of the animals are sheep.', 'of the sheep are white.', 'How many sheep are white?', 'sheep']].slice(N9 > 32 ? 1 : 0));   // a class has 32 children or fewer
          ans9 = p1 / v.f2[1] * v.f2[0];
          st9 = cx[0].replace('{N}', K.fmt(N9)).replace('{A}', A) + ' ' + f1 + ' ' + cx[1] + ' ' + f2 + ' ' + cx[2]; q9 = cx[3]; fr9 = '[] ' + cx[4];
          s.push(ofStep(f1, N9, p1, 'There are ' + K.fmt(p1) + ' ' + cx[4] + '.'));
          s.push(ofStep(f2, p1, ans9, ''));
          mk9 = (N9 * v.f2[0]) % v.f2[1] ? 'Found ' + f2 + ' of all ' + K.fmt(N9) + ', not of the ' + cx[4] + '.' : K.fmt(N9 / v.f2[1] * v.f2[0]) + ' = found ' + f2 + ' of all ' + K.fmt(N9) + '.';
        } else if (v.c === 'rest') {
          var left9 = N9 - p1; ans9 = left9 - left9 / v.f2[1] * v.f2[0];
          st9 = A + ' has QR ' + K.fmt(N9) + '. ' + A + ' spends ' + f1 + ' of it. Then ' + A + ' spends ' + f2 + ' of what is left.'; q9 = 'How much money does ' + A + ' have now?'; fr9 = 'QR []';
          s.push(ofStep(f1, N9, p1, ''));
          s.push({ text: 'Find what is left.', change: K.fmt(N9) + ' − ' + K.fmt(p1) + ' = ' + K.fmt(left9), say: 'QR ' + K.fmt(left9) + ' is left.' });
          s.push(ofStep(f2, left9, left9 / v.f2[1] * v.f2[0], ''));
          s.push({ text: 'Take it away.', change: K.fmt(left9) + ' − ' + K.fmt(left9 / v.f2[1] * v.f2[0]) + ' = ' + K.fmt(ans9), say: A + ' has QR ' + K.fmt(ans9) + ' now.' });
          mk9 = (N9 * v.f2[0]) % v.f2[1] ? 'Took ' + f2 + ' of QR ' + K.fmt(N9) + ', not of what is left.' : K.fmt(N9 - p1 - N9 / v.f2[1] * v.f2[0]) + ' = took ' + f2 + ' of QR ' + K.fmt(N9) + ', not of what is left.';
        } else if (v.c === 'other') {
          var oth = N9 - p1; ans9 = oth / v.f2[1] * v.f2[0];
          st9 = A + '\'s school has ' + K.fmt(N9) + ' students. ' + f1 + ' of them are girls. The rest are boys. ' + f2 + ' of the boys play football.'; q9 = 'How many boys play football?'; fr9 = '[] boys';
          s.push(ofStep(f1, N9, p1, 'There are ' + K.fmt(p1) + ' girls.'));
          s.push({ text: 'Find the number of boys.', change: K.fmt(N9) + ' − ' + K.fmt(p1) + ' = ' + K.fmt(oth), say: 'The rest are boys.' });
          s.push(ofStep(f2, oth, ans9, ''));
          mk9 = (p1 * v.f2[0]) % v.f2[1] ? 'Found ' + f2 + ' of the girls, not of the boys.' : K.fmt(p1 / v.f2[1] * v.f2[0]) + ' = found ' + f2 + ' of the girls.';
        } else {
          var s1 = N9 / v.f1[1] * v.f1[0], s2 = N9 / v.f2[1] * v.f2[0]; ans9 = N9 - s1 - s2;
          st9 = A + '\'s shop has ' + K.fmt(N9) + ' boxes of dates. ' + A + ' sells ' + f1 + ' of the boxes on Monday and ' + f2 + ' of the boxes on Tuesday.'; q9 = 'How many boxes are left?'; fr9 = '[] boxes';
          s.push(ofStep(f1, N9, s1, ''));
          s.push(ofStep(f2, N9, s2, ''));
          s.push({ text: 'Find the boxes sold.', change: K.fmt(s1) + ' + ' + K.fmt(s2) + ' = ' + K.fmt(s1 + s2), say: 'Add the two days.' });
          s.push({ text: 'Find the boxes left.', change: K.fmt(N9) + ' − ' + K.fmt(s1 + s2) + ' = ' + K.fmt(ans9), say: K.fmt(ans9) + ' boxes are left.' });
          mk9 = K.fmt(s1 + s2) + ' = found the boxes sold, not the boxes left.';
        }
        return out({ story: st9, prompt: q9, frame: fr9, picture: '', steps: s, mistake: mk9 }, ansNum(K.fmt(ans9)), { key: key });
      }
      if (key === 'whole') {
        var fw = F(v.a, v.b), left = v.b - v.a, tot9 = v.u * v.b;
        if (v.c === 'w0') {
          s.push({ text: 'Find the fraction that is left.', change: '1 − ' + fw + ' = ' + F(left, v.b), say: 'The part left is 1 ' + (v.b === 2 ? 'half' : 'part') + ' of ' + v.b + '.' });
          s.push({ text: 'That part is ' + K.fmt(v.u) + ' ml. Multiply by ' + v.b + '.', change: K.fmt(v.u) + ' × ' + v.b + ' = ' + K.fmt(tot9), say: 'There are ' + v.b + ' equal parts in the whole bottle.' });
          return out({ story: A + ' drinks ' + fw + ' of a bottle of juice. There is ' + K.fmt(v.u) + ' ml left.', prompt: 'How much juice was in the full bottle?', frame: '[] ml', picture: '', steps: s,
            mistake: K.fmt(v.u * v.a) + ' ml = found the part ' + A + ' drinks.' }, ansNum(K.fmt(tot9)), { key: key });
        }
        if (v.c === 'w1') {
          var spent = v.u * v.a, lf9 = tot9 - spent;
          s.push({ text: 'Find 1 part: divide by ' + v.a + '.', change: K.fmt(spent) + ' ÷ ' + v.a + ' = ' + K.fmt(v.u), say: 'QR ' + K.fmt(spent) + ' is ' + v.a + ' parts.' });
          s.push({ text: 'The whole is ' + v.b + ' parts.', change: K.fmt(v.u) + ' × ' + v.b + ' = ' + K.fmt(tot9), say: 'Multiply by the denominator.' });
          s.push({ text: 'Find what is left.', change: K.fmt(tot9) + ' − ' + K.fmt(spent) + ' = ' + K.fmt(lf9), say: 'Take away the money for books.' });
          return { story: A + '\'s school spends ' + fw + ' of its money on books. It spends QR ' + K.fmt(spent) + ' on books.', prompt: '1. How much money does the school have? 2. How much is left?',
            frame: 'Total: QR []   Left: QR []', picture: '', ans: [K.fmt(tot9), K.fmt(lf9)], join: ', ', steps: s, mistake: 'Multiplied QR ' + K.fmt(spent) + ' by ' + v.b + '.',
            meta: { format: 'number', answerText: 'QR ' + K.fmt(tot9) + ', QR ' + K.fmt(lf9), key: key } };
        }
        var have = v.u * left, cost9 = v.u * v.a;
        s.push({ text: 'Find the fraction that is left.', change: '1 − ' + fw + ' = ' + F(left, v.b), say: 'QR ' + K.fmt(have) + ' is ' + left + ' part' + (left > 1 ? 's.' : '.') });
        s.push({ text: 'Find 1 part: divide by ' + left + '.', change: K.fmt(have) + ' ÷ ' + left + ' = ' + K.fmt(v.u), say: 'Each part is QR ' + K.fmt(v.u) + '.' });
        s.push({ text: 'The book is ' + v.a + ' parts.', change: K.fmt(v.u) + ' × ' + v.a + ' = ' + K.fmt(cost9), say: 'Multiply by the numerator.' });
        return out({ story: A + ' has some money. ' + A + ' spends ' + fw + ' of it on a book. ' + A + ' has QR ' + K.fmt(have) + ' left.', prompt: 'Find the cost of the book.', frame: 'QR []', picture: '', steps: s,
          mistake: 'Used QR ' + K.fmt(have) + ' as the whole.' }, ansNum(K.fmt(cost9)), { key: key });
      }
      if (key === 'perim') {
        if (v.c === 'p0') {
          var Ls = trim0(dstr(v.s[0], 1)), Ws = trim0(dstr(v.s[1], 1)), half = trim0(dstr(v.s[0] + v.s[1], 1)), P0 = trim0(dstr(2 * (v.s[0] + v.s[1]), 1));
          s.push({ text: 'Add the length and the width.', change: Ls + ' + ' + Ws + ' = ' + half, say: 'Line up the decimal points.' });
          s.push({ text: 'A rectangle has 2 of each side.', change: half + ' × 2 = ' + P0, say: 'Double it.' });
          return out({ story: A + ' draws a rectangle. It is ' + Ls + ' cm long and ' + Ws + ' cm wide.', prompt: 'Find the perimeter.', frame: 'Perimeter = [] cm', picture: '', steps: s,
            mistake: half + ' cm = added only 2 sides.' }, ansNum(P0), { key: key });
        }
        var sides = v.s.map(fr8), sum9 = v.s.reduce(function (p, q) { return qa5(p, val8(q)); }, q5(0)), Rm = mixOf5(v.R);
        if (v.c === 'p3') {
          var L3 = lcm(lcm(v.s[0].d, v.s[1].d), v.s[2].d);
          s.push({ text: 'Use ' + L3 + ' as the common denominator.', change: v.s.map(function (q) { return q.w + ' ' + (q.n * L3 / q.d) + '/' + L3; }).join(' + '), say: 'Make the denominators the same.' });
          s.push({ text: 'Add the wholes and the fractions.', change: sides.join(' + ') + ' = ' + Rm, say: 'Exchange if the fraction is more than 1.' });
          return out({ story: A + ' draws a triangle. Its sides are ' + sides[0] + ' cm, ' + sides[1] + ' cm and ' + sides[2] + ' cm.', prompt: 'Find the perimeter.', frame: '[] cm', picture: '', steps: s,
            mistake: 'Added the denominators too.' }, ansQ6(v.R), { key: key });
        }
        s.push({ text: 'Add the length and the width.', change: sides[0] + ' + ' + sides[1] + ' = ' + mixOf5(sum9), say: 'Make the denominators the same first.' });
        s.push({ text: 'A rectangle has 2 of each side.', change: mixOf5(sum9) + ' × 2 = ' + Rm, say: 'Double it.' });
        return out({ story: A + ' has a ' + (v.s.some(function (q) { return q.w < 2; }) ? 'rug' : 'garden') + ' in the shape of a rectangle. It is ' + sides[0] + ' m long and ' + sides[1] + ' m wide.', prompt: 'Find the perimeter.', frame: 'Perimeter = [] m', picture: '', steps: s,
          mistake: mixOf5(sum9) + ' m = added only 2 sides.' }, ansQ6(v.R), { key: key });
      }
      var tot8 = v.a + v.b;
      if (v.c === 's2') {
        var qr = dstr(tot8, 2);
        s.push({ text: 'Add the two amounts.', change: v.a + ' + ' + v.b + ' = ' + tot8 + ' dh', say: 'Find the total in dirhams.' });
        s.push({ text: 'Divide by 100.', change: tot8 + ' ÷ 100 = ' + qr, say: 'Every digit moves 2 places to the right.' });
        return { story: A + ' has ' + v.a + ' dh. ' + nm[1] + ' has ' + v.b + ' dh. 100 dh = QR 1.', prompt: '1. Find the total in dirhams. 2. Divide by 100 to write it in riyals.',
          frame: '[] dh = QR []', picture: '', ans: [String(tot8), qr], join: ', ', leak: 'joined', steps: s, mistake: 'Divided by 10, not 100.', meta: { format: 'number', answerText: tot8 + ' dh = QR ' + qr, key: key } };
      }
      var each = trim0(dstr(tot8, 1));
      s.push({ text: 'Add the two amounts.', change: v.a + ' + ' + v.b + ' = ' + tot8 + ' kg', say: 'Put the rice together.' });
      s.push({ text: 'Share into 10 equal bags: divide by 10.', change: tot8 + ' ÷ 10 = ' + each, say: 'Every digit moves 1 place to the right.' });
      s.push({ text: 'Write the answer with the unit.', change: each + ' kg', say: 'Each bag has ' + each + ' kg.' });
      return out({ story: A + ' has ' + v.a + ' kg of rice and ' + v.b + ' kg of rice. ' + A + ' shares all the rice into 10 equal bags.', prompt: 'How much rice is in each bag?', frame: '[] kg', picture: '', steps: s,
        mistake: tot8 + ' = forgot to divide by 10.' }, ansNum(each), { key: key });
    }
  });

  // ---- fractions_family: a family of equivalent fractions, a/b = []/c = []/e (two missing numerators), with bars
  var T8FAM = [{ unit: 1, fs: [2, 3] }, { unit: 1, fs: [2, 4] }, { unit: 0, fs: [2, 3] }, { unit: 0, fs: [2, 4] }, { down: 1 }].map(function (t) { t.simple = 1; return t; });
  reg5('fractions_family', {
    label: 'Complete a family of equivalent fractions', grades: ['G3', 'G4'], defaults: { G3: 1, G4: 2 },
    tiers: function () { return T8FAM; },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        if (t.down) { var b0 = ri(r, 2, 4), a0 = ri(r, 1, b0 - 1); if (gcd(a0, b0) !== 1) continue; var f = pick(r, [[4, 2], [6, 2], [6, 3]]); return { down: 1, a: a0 * f[0], b: b0 * f[0], c: b0 * f[1], e: b0 }; }
        var b = ri(r, t.unit ? 2 : 3, 6), a = t.unit ? 1 : ri(r, 2, b - 1);
        if (gcd(a, b) !== 1) continue;
        return { down: 0, a: a, b: b, c: b * t.fs[0], e: b * t.fs[1] };
      }
      throw new Error('fractions_family');
    },
    build: function (v) {
      var a = v.a, b = v.b, n1 = a * v.c / b, n2 = a * v.e / b, s = [], h = 76, W = 480, g = '';
      [b, v.c, v.e].forEach(function (d, i) { g += barG('bar' + i, 4, 4 + i * (h + 12), W, h, d, i === 0 ? fillsK(d, a) : []); });
      var pic = svgWrap(W + 8, 3 * (h + 12) - 4, g, 'fraction bars');
      if (v.down) {
        s.push({ text: 'Divide the top and the bottom by the same number.', change: v.b + ' ÷ ' + v.b / v.c + ' = ' + v.c + ', ' + a + ' ÷ ' + v.b / v.c + ' = ' + n1, say: 'The parts get bigger. The amount stays the same.' });
        s.push({ text: 'Do it again for the last fraction.', change: v.b + ' ÷ ' + v.b / v.e + ' = ' + v.e + ', ' + a + ' ÷ ' + v.b / v.e + ' = ' + n2, say: 'Read straight across the bars.' });
      } else {
        s.push({ text: 'Split each part into ' + v.c / b + '.', change: a + ' × ' + v.c / b + ' = ' + n1, say: 'Multiply the top and the bottom by ' + v.c / b + '.' });
        s.push({ text: 'Split each part into ' + v.e / b + '.', change: a + ' × ' + v.e / b + ' = ' + n2, say: 'Multiply the top and the bottom by ' + v.e / b + '.' });
      }
      s.push({ text: 'Write the family.', change: F(a, b) + ' = ' + F(n1, v.c) + ' = ' + F(n2, v.e), say: 'All the fractions show the same amount.' });
      return { prompt: 'Complete the family. Use the bars.', frame: F(a, b) + ' = []/' + v.c + ' = []/' + v.e, picture: pic, ans: [String(n1), String(n2)], join: ', ', leak: 'joined',
        steps: s, mistake: v.down ? 'Subtracted, not divided.' : 'Added, not multiplied.', meta: { format: 'number', answerText: F(n1, v.c) + ', ' + F(n2, v.e) } };
    }
  });

  // ---- fractions_twoways: a fraction times a whole number, written two ways (an improper fraction and a mixed number)
  var T8TW = [{ k: 'unit', small: 1 }, { k: 'unit' }, { k: 'non' }, { k: 'mixed' }].map(function (t) { t.simple = 1; return t; });
  reg5('fractions_twoways', {
    label: 'Multiply a fraction by a whole number: write the answer 2 ways', grades: ['G4', 'G5'], defaults: { G4: 1, G5: 2 },
    tiers: function () { return T8TW; },
    pick: function (r, t) {
      for (var tries = 0; tries < 1000; tries++) {
        var d = t.small ? 2 : ri(r, 2, 8), n = t.k === 'unit' ? 1 : ri(r, 2, d - 1), k = t.small ? ri(r, 3, 5) : ri(r, 3, t.k === 'mixed' ? 5 : 9), w = t.k === 'mixed' ? ri(r, 1, 3) : 0;
        if (t.k === 'non' && d < 3) continue;
        if (gcd(n, d) !== 1) continue;
        if (!t.small && t.k === 'unit' && d === 2 && k <= 5) continue;
        var N = (w * d + n) * k;
        if (N <= d || N % d === 0) continue;
        return { w: w, n: n, d: d, k: k, first: r() < 0.5 };
      }
      throw new Error('fractions_twoways');
    },
    build: function (v) {
      var x = M(v.w, v.n, v.d), N = (v.w * v.d + v.n) * v.k, W = Math.floor(N / v.d), R = N % v.d, expr = v.first ? v.k + ' × ' + x : x + ' × ' + v.k, s = [];
      if (v.w) s.push({ text: 'Change ' + x + ' to an improper fraction.', change: x + ' = ' + F(v.w * v.d + v.n, v.d), say: v.w + ' wholes are ' + v.w * v.d + ' ' + denWord(v.d) + '.' });
      s.push({ text: 'Multiply the numerator by ' + v.k + '.', change: (v.w * v.d + v.n) + ' × ' + v.k + ' = ' + N, say: 'The denominator stays ' + v.d + '.' });
      s.push({ text: 'Find the wholes.', change: N + ' ÷ ' + v.d + ' = ' + W + ' r ' + R, say: v.d + ' ' + denWord(v.d) + ' make 1 whole.' });
      s.push({ text: 'Write it 2 ways.', change: expr + ' = ' + F(N, v.d) + ' = ' + M(W, R, v.d), say: 'An improper fraction and a mixed number.' });
      return { prompt: 'Find ' + expr + '. Write the answer 2 ways.', frame: expr + ' = []/' + v.d + ' = [] []/' + v.d, picture: '', ans: [String(N), String(W), String(R)], join: ' ', leak: 'joined',
        steps: s, mistake: F(v.n * v.k, v.d * v.k) + ' = multiplied the denominator too.', meta: { format: 'number', answerText: F(N, v.d) + ' = ' + M(W, R, v.d) } };
    }
  });
  // ---- round 8 demos (the lesson's own problems)
  demo('fractions_missing', [{ label: 'G4, the missing numerator, total more than 1', params: { grade: 'G4', tier: 4 }, values: { form: 'sum', op: '+', id: 'rm', a: { w: 0, n: 2, d: 3 }, x: { w: 0, n: 5, d: 9 }, c: { w: 1, n: 2, d: 9 } }, src: 'G4 Add fractions with a total greater than 1 · You Do 7 (exact)' }]);
  demo('fractions_three', [{ label: 'G5, three fractions, related denominators', params: { grade: 'G5', tier: 1 }, values: { fs: [{ w: 0, n: 2, d: 3 }, { w: 0, n: 1, d: 6 }, { w: 0, n: 1, d: 12 }], ops: ['+', '+'], k: 'rel' }, src: 'G5 Multi-step problems · You Do 0 (exact)' }]);
  demo('fractions_family', [{ label: 'G3, a family of equivalent fractions', params: { grade: 'G3', tier: 2 }, values: { down: 0, a: 2, b: 5, c: 10, e: 15 }, src: 'G3 Equivalent fraction families · You Do 5 (exact)' }]);
  demo('fractions_twoways', [{ label: 'G4, a whole number × a fraction, 2 ways', params: { grade: 'G4', tier: 2 }, values: { w: 0, n: 5, d: 8, k: 3, first: true }, src: 'G4 Multiply a unit fraction by an integer · We Do 2 (exact)' }]);
  demo('fractions_story2', [
    { label: 'G5, spend a fraction, then a fraction of what is left', params: { grade: 'G5', kind: 'rest', tier: 1 }, values: { key: 'rest', ctx: 358918060, c: 'rest', N: 120, f1: [1, 2], f2: [1, 4] }, src: 'G5 Fraction of an amount · We Do 3 (exact numbers)' },
    { label: 'G4, find the whole, then what is left', params: { grade: 'G4', kind: 'whole', tier: 1 }, values: { key: 'whole', ctx: 989762418, c: 'w1', a: 2, b: 5, u: 300 }, src: 'G4 Find the whole · You Do 7 (exact numbers)' },
    { label: 'G5, the perimeter of a triangle', params: { grade: 'G5', kind: 'perim', tier: 3 }, values: { key: 'perim', ctx: 395857559, c: 'p3', s: [{ w: 2, n: 1, d: 2 }, { w: 1, n: 2, d: 3 }, { w: 3, n: 1, d: 4 }], R: { n: 89, d: 12 } }, src: 'G5 Add mixed numbers · You Do 6 (exact numbers)' }]);
  // ======================================================================== END ROUND 8

  // ======================================================================== ROUND 9 (r5, 18 Dec late): parts and whole (G1),
  // how much more makes 1 whole (G2), rows of × and ÷ by powers of 10 (G5), rounding bounds (G4), measures in order (G4).
  // Every tier is a step (simple), so Easier and Harder move one rung. Solvers: strands/fractions9_test.js.
  //   fractions_partwhole  a part-whole model (circles, params.model 'pw') or a bar model ('bar') with the whole and 2 parts
  //                        (its numbers are the tool the student reads: data-tool, so the leak check leaves them out).
  //                        params.ask: which (Which number is the whole?), circle (Circle the whole.), both (Complete: the whole
  //                        and the parts), greater (Circle the greater part.), claim (Tiny says 4 is the whole. Yes or No).
  //   fractions_morewhole  a shape cut into halves, thirds, quarters ...; some parts shaded. params.ask: shade (Shade more
  //                        parts to make 1 whole: I shade [] more quarters), not (How many thirds are not shaded?), olives (a
  //                        pizza: How many thirds have no olives?), more (How much more makes 1 whole? Circle it.), eat (a
  //                        sandwich: How much is left? Circle it.).
  var T9PW = [{ lo: 3, hi: 5 }, { lo: 6, hi: 10 }, { lo: 11, hi: 20 }, { lo: 21, hi: 40 }].map(function (t) { t.simple = 1; return t; });
  function pwCircles9(whole, parts) {
    var r = 52, W = 380, top = 4 + r, by = 2 * r + 96, xs = [r + 10, W - r - 10], s = '';
    xs.forEach(function (x) { s += '<line x1="' + W / 2 + '" y1="' + (top + r) + '" x2="' + x + '" y2="' + (by - r) + '" stroke="' + INK + '" stroke-width="3"/>'; });
    function circ(name, cx, cy, val, fill) { return '<g data-part="' + name + '"><circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="' + fill + '" stroke="' + INK + '" stroke-width="3"/>' + txt(cx, cy + 14, val, 40, ' data-tool="1"') + '</g>'; }
    s += circ('whole', W / 2, top, whole, '#fff8e1');
    s += circ('part1', xs[0], by, parts[0], '#d6ecd0') + circ('part2', xs[1], by, parts[1], '#d6ecd0');
    return svgWrap(W, by + r + 4, s, 'part-whole model');
  }
  function barModel9(whole, parts) {
    var W = 440, h = 70, x0 = 4, y1 = 4, y2 = y1 + h + 12, u = W / whole, s = '', x = x0;
    s += '<g data-part="whole"><rect x="' + x0 + '" y="' + y1 + '" width="' + W + '" height="' + h + '" fill="#fff8e1" stroke="' + INK + '" stroke-width="2"/>' + txt(x0 + W / 2, y1 + h / 2 + 12, whole, 34, ' data-tool="1"') + '</g>';
    parts.forEach(function (v, i) {
      var w = v * u;
      s += '<g data-part="part' + (i + 1) + '"><rect x="' + f2(x) + '" y="' + y2 + '" width="' + f2(w) + '" height="' + h + '" fill="#d6ecd0" stroke="' + INK + '" stroke-width="2"/>' + txt(x + w / 2, y2 + h / 2 + 12, v, w < 50 ? 26 : 32, ' data-tool="1"') + '</g>';
      x += w;
    });
    return svgWrap(W + 8, y2 + h + 4, s, 'bar model');
  }
  reg5('fractions_partwhole', {
    label: 'Parts and whole: which number is the whole?', grades: ['K', 'G1'], defaults: { K: 0, G1: 1 },
    tiers: function () { return T9PW; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 500; tries++) {
        var w = ri(r, t.lo, t.hi), a = ri(r, 1, w - 1), b = w - a;
        if (a === b) continue;
        if (P.model === 'bar' && Math.min(a, b) * 440 / w < 34) continue;   // each part wide enough for its number
        return { w: w, a: a, b: b, truth: r() < 0.5, said: r() < 0.5 ? a : b, ctx: ri(r, 1, 1e9) };
      }
      throw new Error('fractions_partwhole');
    },
    build: function (v, P) {
      var ask = P.ask || 'which', bar = P.model === 'bar', pic = bar ? barModel9(v.w, [v.a, v.b]) : pwCircles9(v.w, [v.a, v.b]);
      var look = bar ? 'Look at the bar model. ' : '', W = String(v.w), A = String(v.a), B = String(v.b), big = Math.max(v.a, v.b), small = Math.min(v.a, v.b);
      var s1 = { text: bar ? 'Find the long bar on top.' : 'Find the circle on top.', change: W, say: bar ? 'The long bar is the whole.' : 'The top circle is the whole.' };
      var s2 = { text: 'The parts make the whole.', change: A + ' + ' + B + ' = ' + W, say: 'The parts together make the whole.' };
      var r = mulberry(v.ctx || 1), items, right, why, c;
      if (ask === 'which') {
        return { prompt: look + 'Which number is the whole?', frame: 'The whole is [].', picture: pic, ans: [W], steps: [s1, s2, { text: 'Write the whole.', change: W, say: 'The whole is ' + W + '.' }],
          mistake: big + ' = wrote a part, not the whole.', meta: { format: 'number', answerText: W } };
      }
      if (ask === 'both') {
        return { prompt: look + 'Complete.', frame: 'The whole is []. The parts are [] and [].', picture: pic, ans: [W, A, B], join: ', ', leak: 'joined',
          steps: [s1, { text: 'Find the parts under it.', change: A + ' and ' + B, say: 'The parts are ' + A + ' and ' + B + '.' }, { text: 'Write the whole and the parts.', change: W + ', ' + A + ', ' + B, say: A + ' and ' + B + ' make ' + W + '.' }],
          mistake: 'Wrote a part as the whole.', meta: { format: 'number', answerText: 'The whole is ' + W + '. The parts are ' + A + ' and ' + B + '.' } };
      }
      if (ask === 'circle' || ask === 'greater') {
        items = shuffle(r, [W, A, B]);
        var R = ask === 'circle' ? W : String(big);
        right = items.indexOf(R);
        why = items.map(function (x) { return x === R ? '' : x === W ? W + ' is the whole, not a part' : ask === 'circle' ? x + ' is a part' : x + ' is the smaller part'; });
        c = { text: ask === 'circle' ? 'Circle the whole.' : 'Circle the greater part.', change: R, say: ask === 'circle' ? 'The whole is ' + W + '.' : big + ' is greater than ' + small + '.' };
        return { prompt: look + (ask === 'circle' ? 'Circle the whole.' : 'Circle the greater part.'), frame: '', picture: pic, ans: [R],
          choices: { style: 'circle', items: items, right: right, why: why },
          steps: ask === 'circle' ? [s1, s2, c] : [{ text: 'Find the 2 parts.', change: A + ' and ' + B, say: 'The parts are under the whole.' }, { text: 'Compare the parts.', change: big + ' > ' + small, say: big + ' is greater.' }, c],
          mistake: ask === 'circle' ? big + ' = circled a part, not the whole.' : W + ' = circled the whole, not a part.', meta: { format: 'number' } };
      }
      // claim: Tiny says X is the whole
      var said = v.truth ? v.w : v.said, it = v.truth ? 'Yes' : 'No', ys = ['', ''];
      ys[v.truth ? 1 : 0] = v.truth ? W + ' is the whole' : said + ' is a part. ' + W + ' is the whole';
      return { story: 'Tiny says ' + said + ' is the whole.', prompt: 'Is Tiny right? Circle Yes or No.', frame: '', picture: pic, ans: [it],
        choices: { style: 'circle', items: YN5.slice(), right: v.truth ? 0 : 1, why: ys },
        steps: [s1, { text: 'Compare with what Tiny says.', change: said + (v.truth ? ' is the whole' : ' is a part'), say: v.truth ? 'It matches.' : 'It does not match.' },
          { text: v.truth ? 'So Tiny is right.' : 'Tiny is not right.', change: it, say: 'Circle ' + it + '.' }],
        mistake: v.truth ? 'No = ' + W + ' is the whole.' : 'Yes = ' + said + ' is a part, not the whole.', meta: { format: 'number' } };
    }
  });

  var PL9 = { 2: ['half', 'halves'], 3: ['third', 'thirds'], 4: ['quarter', 'quarters'], 5: ['fifth', 'fifths'], 6: ['sixth', 'sixths'], 8: ['eighth', 'eighths'] };
  function pw9(k, d) { return k + ' ' + PL9[d][k === 1 ? 0 : 1]; }
  var T9MW = [{ ds: [2, 3, 4], k1: 1 }, { ds: [3, 4, 6], k1: 0 }, { ds: [5, 8], k1: 0 }].map(function (t) { t.simple = 1; return t; });
  // round 10 (G1): params.ask 'notc' (3 quarters are shaded. How much is not shaded? Circle it.; params.q 'parts': 3 parts are
  // shaded.) and 'howc' (How much is shaded? Circle it.); params.words: one quarter, three quarters, one whole; params.letters:
  // a) b) c); params.nch 4. G1 tiers: one half, one quarter, two or three quarters.
  var T10MW1 = [{ ds: [2], k1: 1 }, { ds: [4], k1: 1 }, { ds: [4], k1: 0 }].map(function (t) { t.simple = 1; return t; });
  reg5('fractions_morewhole', {
    label: 'How much more makes 1 whole?', grades: ['G1', 'G2'], defaults: { G1: 2, G2: 1 },
    tiers: function (P) { return P.grade === 'G1' && (P.ask === 'notc' || P.ask === 'howc') ? T10MW1 : P.ask === 'more' || P.ask === 'eat' ? T9MW.slice(0, 2) : T9MW; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 300; tries++) {
        var d = pick(r, t.ds), k = t.k1 ? 1 : ri(r, d === 5 || d === 8 ? 1 : 2, d - 1);
        if ((P.ask === 'more' || P.ask === 'eat') && d === 2 && !t.k1) continue;
        return { d: d, k: k, shape: P.shape === 'bar' || P.shape === 'pie' ? P.shape : r() < 0.5 ? 'bar' : 'pie', ctx: ri(r, 1, 1e9) };
      }
      throw new Error('fractions_morewhole');
    },
    build: function (v, P) {
      var ask = P.ask || 'shade', d = v.d, k = v.k, m = d - k, pl = PL9[d][1], r = mulberry(v.ctx || 1);
      var cr = []; for (var i = 0; i < k; i++) cr.push(i);
      var pic = ask === 'eat' ? svgWrap(448, 128, barG('bar0', 4, 4, 440, 120, d, fillsK(d, 0), cr), 'fraction bar') : v.shape === 'bar' && ask !== 'olives' ? bars(d, k, 1, 440, 120) : pies(d, k, 1, 96);
      var s1 = { text: 'Count all the equal parts.', change: d + ' ' + pl, say: d + ' ' + pl + ' make 1 whole.' };
      var s2 = { text: 'Count the shaded parts.', change: pw9(k, d), say: pw9(k, d) + (k === 1 ? ' is' : ' are') + ' shaded.' };
      var s3 = { text: 'Find the rest.', change: d + ' − ' + k + ' = ' + m, say: m + (m === 1 ? ' more makes' : ' more make') + ' 1 whole.' };
      if (ask === 'and') {
        return { prompt: 'Shade more parts to make one whole.', frame: '[] ' + pl + ' and [] ' + pl + ' make one whole.', picture: pic, ans: [String(k), String(m)], join: ' and ', leak: 'joined',
          steps: [s1, s2, s3, { text: 'Write the 2 numbers.', change: k + ' and ' + m, say: pw9(k, d) + ' and ' + pw9(m, d) + ' make 1 whole.' }],
          mistake: k + ' and ' + d + ' = wrote all the parts, not the rest.', meta: { format: 'number', answerText: k + ' ' + pl + ' and ' + m + ' ' + pl } };
      }
      if (ask === 'shade' || ask === 'not' || ask === 'olives') {
        var prompt, frame = '[] ' + pl, story = '';
        if (ask === 'shade') { prompt = pw9(k, d) + (k === 1 ? ' is' : ' are') + ' shaded. Shade more parts to make one whole.'; frame = 'I shade [] more ' + pl + '.'; }
        else if (ask === 'not') { prompt = 'The ' + (v.shape === 'bar' ? 'bar' : 'circle') + ' is cut into ' + pl + '. ' + pw9(k, d) + (k === 1 ? ' is' : ' are') + ' shaded. How many ' + pl + ' are not shaded?'; }
        else { var nm = K.storyName(r); story = nm + "'s pizza is cut into " + pl + '. ' + pw9(k, d) + (k === 1 ? ' has' : ' have') + ' olives.'; prompt = 'How many ' + pl + ' have no olives?'; }
        return { story: story, prompt: prompt, frame: frame, picture: pic, ans: [String(m)], steps: [s1, s2, s3],
          mistake: (m === d ? k + 1 : d) + ' = counted all the parts, not the rest.', meta: { format: 'number', answerText: m + ' ' + PL9[d][m === 1 ? 0 : 1] } };
      }
      if (ask === 'notc' || ask === 'howc') {
        var NW10 = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight'];
        var wd = function (kk, dd) { return kk === dd ? 'one whole' : (P.words ? NW10[kk] : kk) + ' ' + PL9[dd][kk === 1 ? 0 : 1]; };
        var R0 = ask === 'notc' ? m : k, rt = wd(R0, d), od2 = d === 2 ? 4 : 2, its = [rt], wys = [''], seen = [R0 / d];
        var cands = [[d - R0, d, ask === 'notc' ? 'that is the shaded part' : 'that is the part not shaded'], [R0 + 1 < d ? R0 + 1 : R0 - 1, d, 'count the parts again'], [d, d, 'that is all of it'], [R0, od2, 'the parts are ' + pl]];
        cands.forEach(function (c) { if (its.length < (P.nch === 4 ? 4 : 3) && c[0] > 0 && seen.indexOf(c[0] / c[1]) < 0) { its.push(wd(c[0], c[1])); wys.push(c[2]); seen.push(c[0] / c[1]); } });
        var ord = shuffle(r, its.map(function (x, i) { return i; }));
        its = ord.map(function (i) { return its[i]; }); wys = ord.map(function (i) { return wys[i]; });
        var pr = ask === 'howc' ? 'How much is shaded? Circle it.' : (P.q === 'parts' ? k + (k === 1 ? ' part is' : ' parts are') : pw9(k, d) + (k === 1 ? ' is' : ' are')) + ' shaded. How much is not shaded? Circle it.';
        var ch = { items: its, right: its.indexOf(rt), why: wys }; if (!P.letters) ch.style = 'circle';
        return { prompt: pr, frame: '', picture: pic.replace(/aria-label="[^"]*"/, 'aria-label="a whole cut into equal parts"'), ans: [rt], choices: ch,
          steps: ask === 'howc' ? [s1, s2, { text: 'Circle the words.', change: rt, say: rt + (k === 1 ? ' is' : ' are') + ' shaded.' }]
            : [s1, s2, { text: 'Count the parts not shaded.', change: d + ' − ' + k + ' = ' + m, say: rt + ' is not shaded.' }, { text: 'Circle the words.', change: rt, say: 'Circle ' + rt + '.' }],
          mistake: its.filter(function (x) { return x !== rt; })[0] + ' = ' + wys[its.indexOf(its.filter(function (x) { return x !== rt; })[0])] + '.', meta: { format: 'number' } };
      }
      // more / eat: circle how much is left, from 3 choices
      var od = d === 3 ? 4 : 3, right = pw9(m, d), items = [right], vals = [m / d];
      // no two choices are the same amount (3 thirds and 4 quarters are both 1 whole)
      [[m, od], [d, d], [m + 1 < d ? m + 1 : m - 1, d], [m + 2 < d ? m + 2 : m - 2, d], [m, od + 3 === 7 ? 5 : 6]].forEach(function (c) { if (items.length < 3 && c[0] > 0 && !vals.some(function (q) { return Math.abs(q - c[0] / c[1]) < 1e-9; })) { items.push(pw9(c[0], c[1])); vals.push(c[0] / c[1]); } });
      items = shuffle(r, items);
      var why = items.map(function (x) { return x === right ? '' : x === pw9(d, d) ? 'that is all of it' : x.split(' ')[1] !== PL9[d][0] && x.split(' ')[1] !== pl ? 'the parts are ' + pl : 'count the parts again'; });
      var story2 = '', prompt2;
      if (ask === 'eat') { var nm2 = K.storyName(r); story2 = 'A sandwich is cut into ' + pl + '. ' + nm2 + ' eats ' + pw9(k, d) + '.'; prompt2 = 'How much is left? Circle it.'; }
      else prompt2 = pw9(k, d) + (k === 1 ? ' is' : ' are') + ' shaded. How much more makes 1 whole? Circle it.';
      return { story: story2, prompt: prompt2, frame: '', picture: pic, ans: [right], choices: { style: 'circle', items: items, right: items.indexOf(right), why: why },
        steps: [s1, s2, { text: 'Find the rest. Circle it.', change: right, say: right + (m === 1 ? ' more makes' : ' more make') + ' 1 whole.' }],
        mistake: pw9(d, d) + ' = chose all the parts.', meta: { format: 'number' } };
    }
  });

  //   fractions_exprows    three rows of × or ÷ by 10¹, 10², 10³. params.form 'pattern' (one number, the exponent goes up by
  //                        1 each row; params.op; params.exp: the lesson also asks Explain the pattern) or 'mixed' (three
  //                        different numbers and signs).
  var SUP9 = ['⁰', '¹', '²', '³'];
  var T9EX = {
    '×': [{ k: 'd1' }, { k: 'd2' }, { k: 'p1' }, { k: 'p2' }],
    '÷': [{ k: 'th' }, { k: 'h0' }, { k: 'd3' }, { k: 'd2' }],
    mixed: [{ k: 'w' }, { k: 'p1' }, { k: 'p2' }]
  };
  Object.keys(T9EX).forEach(function (k) { T9EX[k].forEach(function (t) { t.simple = 1; }); });
  function num9(r, k) {
    // a number as units of 1/1000 (u) and its string
    var u;
    if (k === 'd1') u = ri(r, 2, 9) * 1000;
    else if (k === 'd2') { u = ri(r, 11, 99) * 1000; if (u % 10000 === 0) return null; }
    else if (k === 'th') u = ri(r, 2, 9) * 1000000;
    else if (k === 'd3') { u = ri(r, 101, 999) * 1000; if (u % 10000 === 0) return null; }
    else if (k === 'h0') { u = ri(r, 11, 99) * 10000; if (u % 100000 === 0) return null; }
    else if (k === 'p1') { u = ri(r, 11, 99) * 100; if (u % 1000 === 0) return null; }
    else if (k === 'p2') { u = ri(r, 101, 999) * 10; if (u % 100 === 0) return null; }
    else u = ri(r, 2, 99) * 1000;
    return u;
  }
  function ustr9(u) { var s = trim0(u % 1 ? dstr(Math.round(u * 100), 5) : dstr(u, 3)), p = s.split('.'); p[0] = K.fmt(Number(p[0])); return p.join('.'); }
  reg5('fractions_exprows', {
    label: '× and ÷ by 10¹, 10², 10³: three rows', grades: ['G5'], defaults: { G5: 1 },
    tiers: function (P) { return P.form === 'mixed' ? T9EX.mixed : T9EX[P.op === '÷' ? '÷' : '×']; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 2000; tries++) {
        var rows = [];
        if (P.form === 'mixed') {
          var es = shuffle(r, [1, 2, 3]), ops = shuffle(r, ['×', '÷', r() < 0.5 ? '×' : '÷']);
          for (var i = 0; i < 3; i++) {
            var u = t.k === 'w' ? ri(r, 2, 99) * 1000 : t.k === 'p1' ? ri(r, 11, 99) * 100 : (r() < 0.5 ? ri(r, 1, 9) * 10 : ri(r, 101, 999) * 10);
            if (t.k !== 'w' && u % 1000 === 0 || t.k === 'p2' && u % 100 === 0) { rows = null; break; }
            rows.push({ u: u, op: ops[i], e: es[i] });
          }
        } else {
          var u0 = num9(r, t.k), op = P.op === '÷' ? '÷' : '×';
          if (u0 == null) continue;
          rows = [1, 2, 3].map(function (e) { return { u: u0, op: op, e: e }; });
        }
        if (!rows) continue;
        var ok = rows.every(function (w) { var res = w.op === '×' ? w.u * Math.pow(10, w.e) : w.u / Math.pow(10, w.e); return res === Math.round(res) && res >= 1 && res < 1e9; });
        if (!ok) continue;
        if (P.form === 'mixed' && new Set(rows.map(function (w) { return w.u; })).size < 3) continue;
        return { rows: rows };
      }
      throw new Error('fractions_exprows');
    },
    build: function (v, P) {
      var lines = [], ans = [], steps = [];
      v.rows.forEach(function (w) {
        var res = w.op === '×' ? w.u * Math.pow(10, w.e) : w.u / Math.pow(10, w.e), a = ustr9(res), x = ustr9(w.u);
        lines.push(x + ' ' + w.op + ' 10' + SUP9[w.e] + ' = []'); ans.push(a);
        steps.push({ text: w.op === '×' ? 'Move the digits ' + w.e + ' place' + (w.e > 1 ? 's' : '') + ' left.' : 'Move the digits ' + w.e + ' place' + (w.e > 1 ? 's' : '') + ' right.',
          change: x + ' ' + w.op + ' 10' + SUP9[w.e] + ' = ' + a, say: '10' + SUP9[w.e] + ' is ' + K.fmt(Math.pow(10, w.e)) + '.' });
      });
      var w0 = v.rows[0], wrong = ustr9(w0.op === '×' ? w0.u * Math.pow(10, w0.e + 1) : w0.u / Math.pow(10, w0.e + 1));
      return { prompt: 'Complete.' + (P.exp ? ' Explain the pattern.' : ''), frame: lines.join('\n'), picture: '', ans: ans, join: ', ', leak: 'joined',
        steps: steps, mistake: wrong + ' = moved the digits one place too many (' + w0.op + ' 10' + SUP9[w0.e] + ').', meta: { format: 'number', answerText: ans.join(', ') } };
    }
  });

  //   fractions_bounds     "A number has 1 decimal place. It rounds to 6. Find the smallest and the largest number it can be."
  var T9BD = [{ dp: 1, w: 1 }, { dp: 1, w: 2 }, { dp: 2, z: 0 }, { dp: 2, z: 1 }].map(function (t) { t.simple = 1; return t; });
  reg5('fractions_bounds', {
    label: 'Rounding: the smallest and the largest number', grades: ['G4', 'G5'], defaults: { G4: 2, G5: 2 },
    tiers: function () { return T9BD; },
    pick: function (r, t) {
      if (t.dp === 1) return { T: t.w === 1 ? ri(r, 2, 9) * 10 : ri(r, 11, 99) * 10, dp: 1 };   // T in tenths (a whole number)
      for (var i = 0; i < 100; i++) { var T = ri(r, 11, 99); if ((T % 10 === 0) === !!t.z) return { T: T * 10, dp: 2 }; }   // T in hundredths (a tenth)
      throw new Error('fractions_bounds');
    },
    build: function (v) {
      var half = 5, lo = v.T - half, hi = v.T + half - 1, Ts = v.dp === 1 ? String(v.T / 10) : dstr(v.T / 10, 1);
      var L = dstr(lo, v.dp), H = dstr(hi, v.dp), bad = dstr(v.T + half, v.dp), place = v.dp === 1 ? '1 decimal place' : '2 decimal places';
      return { prompt: 'A number has ' + place + '. It rounds to ' + Ts + '. Find the smallest and the largest number it can be.', frame: 'smallest: []  largest: []', picture: '',
        ans: [L, H], join: ' and ', leak: 'joined',
        steps: [{ text: 'Find halfway below.', change: L, say: L + ' rounds up to ' + Ts + '.' },
          { text: 'Find halfway above.', change: bad, say: bad + ' rounds up, so it is too big.' },
          { text: 'Go back one ' + (v.dp === 1 ? 'tenth' : 'hundredth') + '.', change: L + ' and ' + H, say: 'The largest is ' + H + '.' }],
        mistake: bad + ' = the largest, but ' + bad + ' rounds up.', meta: { format: 'number', answerText: L + ' and ' + H } };
    }
  });

  //   fractions_measorder  "Order the masses. Start with the smallest." Four cards with a decimal and a unit (params.unit km, m,
  //                        kg; params.word distances, heights, masses; params.start shortest or smallest).
  var T9MO = [{ dp: 1, mixed: 0 }, { dp: 2, mixed: 0 }, { dp: 2, mixed: 1 }, { dp: 3, mixed: 0 }, { dp: 3, mixed: 1 }].map(function (t) { t.simple = 1; return t; });
  reg5('fractions_measorder', {
    label: 'Order measures (decimals with units)', grades: ['G4', 'G5'], defaults: { G4: 3, G5: 3 },
    tiers: function () { return T9MO; },
    pick: function (r, t) {
      for (var tries = 0; tries < 3000; tries++) {
        var w = ri(r, 1, 9), us = [], dps = [];
        if (t.mixed) {
          // like 1.5, 1.45, 1.405, 1.54: the same digits in different places
          var a = ri(r, 1, 9), b = ri(r, 1, 9); if (a === b) continue;
          var cand = t.dp === 3 ? [[a * 100, 1], [a * 100 + b * 10, 2], [a * 100 + b, 3], [b * 100 + a * 10, 2], [a * 100 + b * 10 + a, 3]] : [[a * 100, 1], [a * 100 + b * 10, 2], [b * 100 + a * 10, 2], [b * 100, 1], [a * 100 + 10 * ((b + 1) % 10 || 1), 2]];
          cand = shuffle(r, cand).slice(0, 4);
          us = cand.map(function (c) { return w * 1000 + c[0]; }); dps = cand.map(function (c) { return c[1]; });
          if (new Set(dps).size < 2) continue;
        } else {
          for (var i = 0; i < 4; i++) { var f = ri(r, 1, Math.pow(10, t.dp) - 1); if (f % 10 === 0) f++; us.push(w * 1000 + f * Math.pow(10, 3 - t.dp)); dps.push(t.dp); }
          if (t.dp === 3 && r() < 0.5) { us[0] = (w + 1) * 1000 + ri(r, 1, 9); us[1] = w * 1000 + 900 + ri(r, 51, 99); }   // across a whole: 1.985 and 2.002
        }
        if (new Set(us).size !== 4) continue;
        var strs = us.map(function (u, i) { return dstr(u / Math.pow(10, 3 - dps[i]), dps[i]); });
        if (strs.some(function (s, i) { return dstr(units(s, 3), 3) !== dstr(us[i], 3); })) continue;
        var order = [0, 1, 2, 3].sort(function (x, y) { return us[x] - us[y]; });
        if (order.join() === '0,1,2,3' || order.join() === '3,2,1,0') continue;
        return { strs: strs, order: order };
      }
      throw new Error('fractions_measorder');
    },
    build: function (v, P) {
      var unit = P.unit || 'kg', word = P.word || 'masses', start = P.start || 'smallest', sorted = v.order.map(function (i) { return v.strs[i]; });
      var cw = 150, s = '';
      v.strs.forEach(function (x, i) {
        s += '<g data-part="card' + i + '"><rect x="' + (4 + i * (cw + 12)) + '" y="4" width="' + cw + '" height="80" rx="10" fill="#fff8e1" stroke="' + INK + '" stroke-width="2"/>' + decTxt(4 + i * (cw + 12) + cw / 2, 56, x + ' ' + unit, 30) + '</g>';
      });
      var pic = svgWrap(4 * cw + 3 * 12 + 8, 88, s, 'measure cards');
      return { prompt: 'Order the ' + word + '. Start with the ' + start + '.', frame: sorted.map(function () { return '[] ' + unit; }).join(', '), picture: pic,
        ans: sorted, join: ', ', leak: 'joined',
        steps: [{ text: 'Line up the decimal points.', change: v.strs.join(', '), say: 'Compare the ones, then the tenths, then the hundredths.' },
          { text: 'Find the ' + start + '.', change: sorted[0] + ' ' + unit, say: 'The ' + start + ' is ' + sorted[0] + ' ' + unit + '.' },
          { text: 'Write them in order.', change: sorted.join(', '), say: 'In order: ' + sorted.join(', ') + '.' }],
        mistake: orderSlip(sorted), meta: { format: 'number', join: ',', answerText: sorted.map(function (x) { return x + ' ' + unit; }).join(', ') } };
    }
  });

  //   fractions_intervals  a number line from 0 to 1 cut into d equal intervals (only 0 and 1 labeled). params.ask: count
  //                        (How many equal intervals? What is each interval?), howmany (How many equal intervals?), which
  //                        (What fraction is each interval?), over (Write the fraction over each interval.), marks (Count the
  //                        marks between 0 and 1. Then count the intervals.), need (You want 5 equal intervals: how many marks
  //                        between 0 and 1? params.rows 2: two lines), claim (Tiny says the point is 3/6: counted the marks).
  var T9IV = [{ ds: [2, 3, 4] }, { ds: [5, 6, 7] }, { ds: [8, 9, 10] }, { ds: [12, 15, 16] }].map(function (t) { t.simple = 1; return t; });
  function ivLine9(d, k) {
    var x0 = 40, W = 520, y = 60, s = '<line x1="' + x0 + '" y1="' + y + '" x2="' + (x0 + W) + '" y2="' + y + '" stroke="' + INK + '" stroke-width="4"/>';
    for (var i = 0; i <= d; i++) { var x = x0 + W * i / d; s += '<line data-t="1" x1="' + f2(x) + '" y1="' + (y - 18) + '" x2="' + f2(x) + '" y2="' + (y + 18) + '" stroke="' + INK + '" stroke-width="' + (i === 0 || i === d ? 4 : 3) + '"/>'; }
    s += txt(x0, y + 52, '0', 30) + txt(x0 + W, y + 52, '1', 30);
    if (k != null) s += '<g data-part="dot"><circle cx="' + f2(x0 + W * k / d) + '" cy="' + y + '" r="11" fill="#c0392b"/></g>';
    return svgWrap(x0 * 2 + W, 124, s, 'number line');
  }
  // round 10 (r6): params.ask 'draw' (Draw marks to split the line into 4 equal intervals.: only 0 and 1 are marked, a dot
  // shows where each mark goes) and 'drawmark' (1. Split the line into 6 equal intervals. 2. Mark 5/6 as point A.). The key
  // draws the marks (and A) in red; the teacher checks.
  function ivDraw10(d, k, key) {
    var x0 = 40, W = 520, y = 76, s = '<line x1="' + x0 + '" y1="' + y + '" x2="' + (x0 + W) + '" y2="' + y + '" stroke="' + INK + '" stroke-width="4"/>';
    [0, d].forEach(function (i) { var x = x0 + W * i / d; s += '<line data-t="1" x1="' + f2(x) + '" y1="' + (y - 18) + '" x2="' + f2(x) + '" y2="' + (y + 18) + '" stroke="' + INK + '" stroke-width="4"/>'; });
    for (var i = 1; i < d; i++) {
      var x = x0 + W * i / d;
      s += '<circle data-dot="1" cx="' + f2(x) + '" cy="' + y + '" r="6" fill="#777"/>';
      if (key) s += '<line data-k="1" x1="' + f2(x) + '" y1="' + (y - 16) + '" x2="' + f2(x) + '" y2="' + (y + 16) + '" stroke="#d62828" stroke-width="4"/>';
    }
    s += txt(x0, y + 52, '0', 30) + txt(x0 + W, y + 52, '1', 30);
    if (key && k != null) s += '<g data-part="pointA"><circle cx="' + f2(x0 + W * k / d) + '" cy="' + y + '" r="10" fill="#d62828"/>' + txt(x0 + W * k / d, y - 28, 'A', 26, ' fill="#d62828"') + '</g>';
    return svgWrap(x0 * 2 + W, 140, s, 'number line');
  }
  function ivDrawBuild10(v, P) {
    var d = v.d, mark = P.ask === 'drawmark', k = mark ? v.k : null, ans = (d - 1) + (d === 2 ? ' mark, at the dot' : ' marks, one at each dot') + (mark ? '. A at ' + v.k + '/' + d : '');
    return { prompt: mark ? '1. Split the line into ' + d + ' equal intervals. 2. Mark ' + v.k + '/' + d + ' as point A.' : 'Draw marks to split the line into ' + d + ' equal intervals.' + (P.dots ? ' Use the dots.' : ''),
      frame: '', picture: ivDraw10(d, null, false), ans: [],
      steps: [{ text: d + ' intervals need ' + (d - 1) + ' marks between 0 and 1.', change: (d - 1) + ' marks', say: 'One fewer mark than intervals.' },
        mark ? { text: 'Count ' + v.k + ' intervals from 0.', change: v.k + '/' + d, say: 'Each interval is 1/' + d + '.' } : null,
        { text: mark ? 'Draw the marks. Then mark A.' : 'Draw a mark at each dot.', change: ans, say: 'All the intervals are the same size.' }].filter(Boolean),
      mistake: 'Drawing ' + d + ' marks between 0 and 1: that makes ' + (d + 1) + ' intervals.',
      meta: { keyPicture: ivDraw10(d, k, true), check: 'teacher', answerText: ans, checkNote: 'Teacher check: ' + ans + '.' } };
  }
  reg5('fractions_intervals', {
    label: 'Equal intervals on a number line from 0 to 1', grades: ['G3', 'G4', 'G5'], defaults: { G3: 1, G4: 1, G5: 1 },
    tiers: function () { return T9IV; },
    pick: function (r, t, P) {
      var d = pick(r, t.ds), d2 = pick(r, t.ds.filter(function (x) { return x !== d; }).concat(t.ds.length === 1 ? [] : []));
      if (P.ask === 'need' && P.rows === 2 && d2 === undefined) d2 = d + 2;
      return { d: d, d2: d2, k: ri(r, 1, d - 1), truth: r() < 0.4, ctx: ri(r, 1, 1e9) };
    },
    build: function (v, P) {
      if (P.ask === 'draw' || P.ask === 'drawmark') return ivDrawBuild10(v, P);
      var ask = P.ask || 'count', d = v.d, pic = ask === 'need' ? '' : ivLine9(d, ask === 'claim' ? v.k : null), pl = denWord(d);
      var s1 = { text: 'Count the spaces between the marks.', change: d + ' equal intervals', say: 'An interval is the space between two marks.' };
      var s2 = { text: 'Each interval is 1 part of ' + d + '.', change: '1/' + d, say: 'The line from 0 to 1 is 1 whole, cut into ' + d + ' equal parts.' };
      if (ask === 'count') return { prompt: 'How many equal intervals from 0 to 1? What is each interval?', frame: 'There are [] equal intervals. Each interval is 1/[].', picture: pic, ans: [String(d), String(d)], join: ', ', leak: 'joined',
        steps: [s1, s2, { text: 'Write both numbers.', change: d + ', 1/' + d, say: 'Each interval is 1/' + d + '.' }], mistake: (d + 1) + ' = counted the marks, not the intervals.', meta: { format: 'number', answerText: d + ' equal intervals. Each interval is 1/' + d + '.' } };
      if (ask === 'howmany') return { prompt: 'How many equal intervals?', frame: '[] intervals', picture: pic, ans: [String(d)],
        steps: [s1, { text: 'Do not count the marks.', change: (d + 1) + ' marks, ' + d + ' intervals', say: 'There is one more mark than intervals.' }, { text: 'Write the number of intervals.', change: String(d), say: 'There are ' + d + ' intervals.' }], mistake: (d + 1) + ' = counted the marks, not the intervals.', meta: { format: 'number', answerText: String(d) } };
      if (ask === 'which' || ask === 'over') return { prompt: ask === 'which' ? 'What fraction is each interval?' : 'Write the fraction over each interval.', frame: '[]', picture: pic, ans: ['1', String(d)], join: '/', leak: 'joined',
        steps: [s1, s2, { text: 'Write the fraction.', change: '1/' + d, say: 'Each interval is one ' + oneWord(pl) + '.' }], mistake: '1/' + (d + 1) + ' = counted the marks, not the intervals.', meta: { format: 'fraction', answerText: '1/' + d } };
      if (ask === 'marks') return { prompt: 'Count the marks between 0 and 1. Then count the intervals.', frame: 'Marks: []  Intervals: []', picture: pic, ans: [String(d - 1), String(d)], join: ', ', leak: 'joined',
        steps: [{ text: 'Count the marks between 0 and 1.', change: (d - 1) + ' marks', say: 'Do not count the marks at 0 and 1.' }, s1, { text: 'Write both numbers.', change: (d - 1) + ', ' + d, say: 'There is one more interval than marks between.' }], mistake: (d + 1) + ' = counted the marks at 0 and 1 too.', meta: { format: 'number', answerText: (d - 1) + ' marks. ' + d + ' intervals.' } };
      if (ask === 'need') {
        var two = P.rows === 2, ds = two ? [d, v.d2] : [d];
        return { prompt: two ? 'How many marks do you draw between 0 and 1?' : 'You want ' + d + ' equal intervals from 0 to 1. How many marks do you draw between 0 and 1?',
          frame: two ? ds.map(function (x) { return x + ' equal intervals: [] marks'; }).join('\n') : '[] marks', picture: '', ans: ds.map(function (x) { return String(x - 1); }), join: ' and ', leak: 'joined',
          steps: [{ text: 'The marks at 0 and 1 are there.', change: '0 and 1', say: 'We draw only the marks between.' }, { text: 'One fewer mark than intervals.', change: ds.map(function (x) { return x + ' − 1 = ' + (x - 1); }).join(', '), say: 'Take 1 from the number of intervals.' },
            { text: 'Write the number of marks.', change: ds.map(function (x) { return String(x - 1); }).join(' and '), say: 'That many marks.' }], mistake: ds.map(function (x) { return String(x + 1); }).join(' and ') + ' = counted the marks at 0 and 1 too.', meta: { format: 'number', answerText: ds.map(function (x) { return String(x - 1); }).join(' and ') } };
      }
      // claim: the point is at k/d; Tiny counts all the marks (d + 1)
      var said = v.truth ? v.k + '/' + d : v.k + '/' + (d + 1), it = v.truth ? 'Yes' : 'No', ys = ['', ''];
      ys[v.truth ? 1 : 0] = v.truth ? 'the point is at ' + v.k + '/' + d : 'there are ' + d + ' intervals, not ' + (d + 1) + '. The point is at ' + v.k + '/' + d;
      return { story: 'Tiny says the point is at ' + said + '.', prompt: 'Is Tiny right? Circle Yes or No.', frame: '', picture: pic, ans: [it], choices: { style: 'circle', items: YN5.slice(), right: v.truth ? 0 : 1, why: ys },
        steps: [s1, { text: 'Count the intervals from 0 to the point.', change: v.k + '/' + d, say: 'The point is ' + v.k + ' intervals from 0.' }, { text: v.truth ? 'So Tiny is right.' : 'Tiny is not right.', change: it, say: 'Circle ' + it + '.' }],
        mistake: v.truth ? 'No = the point is at ' + v.k + '/' + d + '.' : 'Yes = Tiny counted the marks, not the intervals.', meta: { format: 'number' } };
    }
  });

  //   fractions_circled    a row of n equal things (balls; params.kind 'groups': n plates of m, not used by a rule yet), one ringed:
  //                        "Write the fraction that is circled." frame [] parts (or groups), 1/[].
  var T9CI = [{ ns: [2, 3, 4] }, { ns: [5, 6, 7] }, { ns: [8, 9, 10] }].map(function (t) { t.simple = 1; return t; });
  reg5('fractions_circled', {
    label: 'Write the unit fraction that is circled', grades: ['G1', 'G2'], defaults: { G1: 1, G2: 1 },
    tiers: function () { return T9CI; },
    pick: function (r, t, P) {
      var n = pick(r, t.ns);
      return { n: n, m: P.kind === 'groups' ? (n <= 4 ? ri(r, 2, 3) : 2) : 1, ring: ri(r, 0, n - 1) };
    },
    build: function (v, P) {
      var groups = P.kind === 'groups', n = v.n, cs = 0, s = '', RED = '#e63946', NAVY = '#1F4E8C';
      // groups: more than 6 plates go in 2 rows (the picture prints full size on a practice page)
      var cell = groups ? 30 * v.m + 24 : (n > 9 ? 58 : n > 6 ? 62 : 82), gap = groups ? 8 : 14, perRow = groups && n > 6 ? Math.ceil(n / 2) : n;
      var W = perRow * cell + (perRow - 1) * gap + 16, H = groups ? (perRow < n ? 224 : 110) : cell + 24;
      for (var i = 0; i < n; i++) {
        var row = Math.floor(i / perRow), y0 = row * 110, x = 8 + (i % perRow) * (cell + gap), g = '<g data-part="thing' + i + '">';
        if (groups) {
          g += '<ellipse cx="' + f2(x + cell / 2) + '" cy="' + (55 + y0) + '" rx="' + f2(cell / 2) + '" ry="38" fill="#fff8e1" stroke="' + INK + '" stroke-width="2"/>';
          for (var j = 0; j < v.m; j++) g += '<circle data-c="1" cx="' + f2(x + 27 + j * 30) + '" cy="' + (55 + y0) + '" r="12" fill="' + RED + '" stroke="' + INK + '" stroke-width="1.5"/>';
        } else g += '<circle data-c="1" cx="' + f2(x + cell / 2) + '" cy="' + f2(12 + cell / 2) + '" r="' + f2(cell / 2 - 12) + '" fill="' + RED + '" stroke="' + INK + '" stroke-width="2"/>';
        g += '</g>';
        s += g;
        var rh = groups ? 106 : H - 4;
        if (i === v.ring) s += '<g data-part="ring"><rect x="' + f2(x - 6) + '" y="' + (2 + y0) + '" width="' + f2(cell + 12) + '" height="' + rh + '" rx="' + f2(Math.min(cell, rh + 4) / 2) + '" fill="none" stroke="' + NAVY + '" stroke-width="5"/></g>';
      }
      var word = groups ? 'groups' : 'parts';
      return { prompt: (groups ? '1 group is circled. ' : '') + 'Write the fraction that is circled.', frame: '[] ' + (groups ? 'equal groups' : 'equal parts') + '\n1/[]', picture: svgWrap(W, H, s, groups ? 'plates' : 'balls'),
        ans: [String(n), String(n)], join: ', ', leak: 'joined',
        steps: [{ text: 'Count all the ' + (groups ? 'groups.' : 'things.'), change: n + ' equal ' + word, say: 'There are ' + n + ' equal ' + word + '.' },
          { text: '1 ' + (groups ? 'group' : 'part') + ' is circled.', change: '1 of ' + n, say: 'The top number is 1.' }, { text: 'Write the fraction.', change: '1/' + n, say: '1/' + n + ' is circled.' }],
        mistake: '1/' + (n - 1) + ' = counted only the parts not circled.', meta: { format: 'number', answerText: n + ' equal ' + word + '. 1/' + n + ' is circled.' } };
    }
  });
  // ---- round 9 demos (the lesson's own problems)
  demo('fractions_partwhole', [
    { label: 'G1, which number is the whole?', params: { grade: 'G1', ask: 'which', tier: 2 }, values: { w: 15, a: 9, b: 6, truth: true, said: 9, ctx: 1 }, src: 'G1 Introduction to parts and whole · We Do 2 (exact)' },
    { label: 'G1, Tiny says 4 is the whole', params: { grade: 'G1', ask: 'claim', model: 'bar', tier: 2 }, values: { w: 20, a: 16, b: 4, truth: false, said: 4, ctx: 1 }, src: 'G1 Introduction to parts and whole · We Do 3 (exact)' }]);
  demo('fractions_morewhole', [
    { label: 'G2, how many thirds are not shaded?', params: { grade: 'G2', ask: 'not', tier: 0 }, values: { d: 3, k: 1, shape: 'pie', ctx: 1 }, src: 'G2 Understand the whole · We Do 2 (exact)' },
    { label: 'G2, how much more makes 1 whole? Circle it.', params: { grade: 'G2', ask: 'more', tier: 0 }, values: { d: 2, k: 1, shape: 'pie', ctx: 7 }, src: 'G2 Understand the whole · Exit 2 (exact)' }]);
  demo('fractions_exprows', [{ label: 'G5, 7.25 × 10¹, 10², 10³', params: { grade: 'G5', form: 'pattern', op: '×', exp: 1, tier: 3 }, values: { rows: [{ u: 7250, op: '×', e: 1 }, { u: 7250, op: '×', e: 2 }, { u: 7250, op: '×', e: 3 }] }, src: 'G5 Powers of 10 with exponents · We Do 2 (exact)' }]);
  demo('fractions_bounds', [{ label: 'G4, it rounds to 4.3', params: { grade: 'G4', tier: 2 }, values: { T: 430, dp: 2 }, src: 'G4 Round to 1 decimal place · You Do 7 (exact)' }]);
  demo('fractions_measorder', [{ label: 'G4, order the heights', params: { grade: 'G4', unit: 'm', word: 'heights', tier: 4 }, values: { strs: ['1.5', '1.45', '1.405', '1.54'], order: [2, 1, 0, 3] }, src: 'G4 Order and compare any decimals · We Do 3 (exact)' }]);
  demo('fractions_intervals', [
    { label: 'G3, how many equal intervals? what is each?', params: { grade: 'G3', ask: 'count', tier: 1 }, values: { d: 6, d2: 5, k: 1, truth: false, ctx: 1 }, src: 'G3 Fractions on a number line · You Do 1 (exact)' },
    { label: 'G3, Tiny says the dot is at 1/6', params: { grade: 'G3', ask: 'claim', tier: 1 }, values: { d: 5, d2: 6, k: 1, truth: false, ctx: 1 }, src: 'G3 Fractions on a number line · You Do 6 (exact)' }]);
  demo('fractions_circled', [{ label: 'G1, write the fraction that is circled', params: { grade: 'G1', tier: 0 }, values: { n: 3, m: 1, ring: 0 }, src: 'G1 Unit fractions · We Do 1 (exact)' }]);
  // ======================================================================== END ROUND 9

  // ======================================================================== ROUND 10 (r6, 19 Dec): circle one, circle all the parts
  //   fractions_which      one right item to circle (params.kind; the items sit in place, or params.letters: a) b) c) d)):
  //     numden    Circle the numerator of 3/8. (the 2 numbers; params.w numerator | denominator; params.q of | in | colon |
  //               pic (Circle the numerator. + the fraction drawn) | picq (Which number is the denominator? + the fraction drawn))
  //     worth     In 0.34, what is the 3 worth? (params.q in | what | value; params.say words: 3 ones, 3 tenths ...)
  //     digit     Which digit of 19.08 is in the hundredths place?
  //     find      Circle 6 hundredths. (params.q circle | which | whichdec; params.nch 3: 3 items)
  //     wordform  Circle the word form of 0.7.
  //     parts     Which number has 6 ones and 3 tenths?
  //     squares   7 squares are shaded. Circle the decimal. (a hundred square)
  //     closer    Is 4.3 closer to 4 or 5? (params.tail number: Circle the number.)
  //     exch      10 ones make 1 ___. (params.q make | eq: 10 hundredths = ? with 1 tenth, 10 tenths, 1 whole)
  //     pow       10 × 10 × 10 = ? (params.q prod | exp: Which is equal to 10³?)
  //     moves     Circle how many places the digits move for × 100. (params.q places | way: which way | undo: what undoes)
  //   digit with params.write: Write the tenths digit in 8.63. (a box, not a choice; params.q 'what': The tenths digit is [].)
  //   Each kind's tiers go from the smallest place (or the smallest numbers) to the biggest; every tier is a step.
  var WH10 = {
    numden: [{ lo: 2, hi: 5 }, { lo: 6, hi: 12 }, { lo: 2, hi: 9, imp: 1 }],
    worth: [{ dp: 0 }, { dp: 1 }, { dp: 2 }, { dp: 3 }],
    digit: [{ dp: 1 }, { dp: 2 }, { dp: 3 }],
    find: [{ pl: 1 }, { pl: 2 }, { pl: 3 }],
    wordform: [{ pl: 1 }, { pl: 2 }, { pl: 3 }],
    parts: [{ dp: 1 }, { dp: 2 }, { dp: 3 }],
    squares: [{ big: 0 }, { big: 1 }],
    closer: [{ dp: 1 }, { dp: 2 }, { dp: 3 }],
    exch: [{ s: 0 }, { s: -1 }, { s: -2 }, { s: -3 }],
    pow: [{ n: 2 }, { n: 3 }, { n: 4 }, { n: 5 }],
    moves: [{ p: 1 }, { p: 2 }, { p: 3 }],
    next: [{ c: 0 }, { c: 1 }, { c: 2 }],
    ivworth: [{ ns: [10] }, { ns: [2, 5] }, { ns: [4] }],
    gt: [{ D: 10 }, { D: 100 }, { D: 100, r: 1 }],
    same0: [{ dp: 1, w: 1 }, { dp: 1, w: 2 }, { dp: 2, w: 1 }],
    half: [{ ds: [4, 6, 8] }, { ds: [5, 7, 9] }, { ds: [10, 12] }],
    factor: [{ lo: 8, hi: 12 }, { lo: 14, hi: 30 }, { lo: 32, hi: 60 }],
    common: [{ hi: 10 }, { hi: 20 }, { hi: 40 }],
    lcm: [{ hi: 5 }, { hi: 8 }, { hi: 12 }],
    mul: [{ b: [2, 5], h: 0 }, { b: [6, 9], h: 0 }, { b: [2, 9], h: 1 }],
    div: [{ z: 1 }, { z: 2 }, { z: 3 }],
    col: [{ dp: 1 }, { dp: 2 }, { dp: 3 }],
    wholes: [{ lo: 2, hi: 4 }, { lo: 5, hi: 8 }, { lo: 9, hi: 12 }],
    smallest: [{ n: 2 }, { n: 3 }, { n: 4 }]
  };
  Object.keys(WH10).forEach(function (k) { WH10[k].forEach(function (t) { t.simple = 1; }); });
  var PL10 = { 2: ['hundred', 'hundreds'], 1: ['ten', 'tens'], 0: ['one', 'ones'], '-1': ['tenth', 'tenths'], '-2': ['hundredth', 'hundredths'], '-3': ['thousandth', 'thousandths'] };
  function plw10(d, pl) { return d + ' ' + PL10[pl][d === 1 ? 0 : 1]; }
  function val10(d, pl) { return pl >= 0 ? K.fmt(d * Math.pow(10, pl)) : dstr(d, -pl); }
  // a number as its digits by place: [{ pl, d }], high to low
  function digs10(s) { var p = s.split('.'), w = p[0], f = p[1] || '', o = []; for (var i = 0; i < w.length; i++) o.push({ pl: w.length - 1 - i, d: +w[i] }); for (i = 0; i < f.length; i++) o.push({ pl: -(i + 1), d: +f[i] }); return o; }
  function randNum10(r, dp, w0) {
    var w = dp === 0 ? ri(r, 11, 99) : w0 ? 0 : ri(r, 1, dp === 1 ? 9 : 19), f = '';
    for (var i = 0; i < dp; i++) f += ri(r, i === dp - 1 ? 1 : 0, 9);
    return dp ? w + '.' + f : String(w);
  }
  reg5('fractions_which', {
    label: 'Circle the one: the numerator, a digit\'s value, the decimal', grades: ['G3', 'G4', 'G5'],
    tiers: function (P) { return WH10[P.kind] || WH10.worth; },
    defaultTier: function (P) { return P.kind === 'numden' || P.kind === 'squares' ? 0 : 1; },
    pick: function (r, t, P) {
      var kind = WH10[P.kind] ? P.kind : 'worth';
      for (var tries = 0; tries < 500; tries++) {
        if (kind === 'numden') { var d = ri(r, t.lo, t.hi), n = t.imp ? ri(r, d + 1, 2 * d - 1) : ri(r, 1, d - 1); if (gcd(n, d) > 1 && r() < 0.7) continue; return { n: n, d: d }; }
        if (kind === 'find' || kind === 'wordform') return { d: kind === 'find' && r() < 0.15 ? 1 : ri(r, 2, 9), pl: t.pl };
        if (kind === 'squares') { var k = t.big ? ri(r, 11, 99) : ri(r, 1, 9); if (k % 10 === 0) continue; return { k: k }; }
        if (kind === 'exch') return { s: t.s, ord: shuffle(r, [0, 1, 2]) };
        if (kind === 'pow') return { n: t.n, ord: shuffle(r, P.q === 'exp' ? [0, 1, 2, 3] : [0, 1, 2]) };
        if (kind === 'moves') return { p: t.p, op: r() < 0.5 ? '×' : '÷', ord: shuffle(r, P.q === 'way' ? [0, 1] : [0, 1, 2]) };
        if (kind === 'next') {
          // c 0: tenths in a whole; c 1: tenths over a whole (0.9 to 1); c 2: hundredths over a tenth (0.29 to 0.3)
          var w9 = t.c === 0 ? 0 : ri(r, 0, 3), lt9 = t.c === 0 ? ri(r, 3, 8) : 9, h9 = t.c === 2 ? ri(r, 0, 8) : -1;
          return { w: w9, t: lt9, h: h9, ord: shuffle(r, [0, 1, 2]) };
        }
        if (kind === 'ivworth') return { n: pick(r, t.ns), a: ri(r, 0, 6), ord: shuffle(r, [0, 1, 2, 3]) };
        if (kind === 'gt') {
          var D = t.D;
          if (P.q === 'pair') {
            var kk2 = ri(r, 2, 9), mm = t.r ? (r() < 0.5 ? ri(r, kk2 + 1, 10 * kk2 - 1) : ri(r, 10 * kk2 + 1, 99)) : kk2;
            if (mm % 10 === 0 || mm === kk2 && t.r) continue;
            return { D: D, a: kk2, b: mm, ord: shuffle(r, [0, 1]) };
          }
          var rr = t.r ? ri(r, 2, 5) : 1, good = ri(r, 10 * rr + 1, 10 * rr + 9), bad = [];
          var pool = t.r ? [ri(r, rr + 1, 9), ri(r, 10 * (rr - 1) + 1, 10 * rr - 1), ri(r, 1, rr)] : shuffle(r, [1, 2, 3, 4, 5, 6, 7, 8, 9]).slice(0, 3);
          pool.forEach(function (x) { if (bad.indexOf(x) < 0 && x !== good && x * 1 < 10 * rr) bad.push(x); });
          if (bad.length < 3) continue;
          return { D: D, rr: rr, good: good, bad: bad, ord: shuffle(r, [0, 1, 2, 3]) };
        }
        if (kind === 'same0') {
          var wh0 = t.w === 1 ? ri(r, 1, 9) : ri(r, 10, 99), fr0 = t.dp === 1 ? String(ri(r, 1, 9)) : ri(r, 1, 9) + '' + ri(r, 1, 9), yes0 = r() < 0.5;
          var short0 = wh0 + '.' + fr0, long0 = yes0 ? short0 + '0' : wh0 + '.0' + fr0;
          return { a: r() < 0.5 ? short0 : long0, b: 0, s0: short0, l0: long0, yes: yes0, ord: [0, 1] };
        }
        if (kind === 'half') {
          var dh = pick(r, t.ds), nh = ri(r, 1, dh - 1); if (nh * 2 === dh) continue;
          var rel = P.rel === 'less' || P.rel === 'greater' ? P.rel : r() < 0.5 ? 'less' : 'greater';
          return { n: nh, d: dh, rel: rel, ord: [0, 1] };
        }
        if (kind === 'factor' || kind === 'common') {
          var A, B, fs;
          if (kind === 'factor') { A = ri(r, t.lo, t.hi); fs = []; for (var f = 2; f < A; f++) if (A % f === 0) fs.push(f); }
          else { var g0 = ri(r, 2, 5); A = g0 * ri(r, 2, Math.floor(t.hi / g0)); B = g0 * ri(r, 2, Math.floor(t.hi / g0)); if (A === B || Math.max(A, B) <= t.hi / 2 && t.hi > 10) continue; fs = []; for (f = 2; f <= Math.min(A, B); f++) if (A % f === 0 && B % f === 0) fs.push(f); }
          if (!fs.length) continue;
          var st = ri(r, 2, Math.max(2, (kind === 'factor' ? A : Math.min(A, B)) - 3)), run = [st, st + 1, st + 2, st + 3];
          var hits = run.filter(function (x) { return fs.indexOf(x) >= 0; });
          if (hits.length !== 1) continue;
          return { A: A, B: B, run: run, f: hits[0], ord: shuffle(r, [0, 1, 2, 3]).sort(function (a, b) { return a - b; }) };
        }
        if (kind === 'lcm') {
          var b1 = ri(r, t.hi === 5 ? 3 : t.hi === 8 ? 6 : 9, t.hi), a1 = ri(r, 2, b1 - 1); if (b1 % a1 === 0) continue;
          var L1 = a1 * b1 / gcd(a1, b1), onlyB = 0; for (var mb = b1; mb < 3 * L1; mb += b1) if (mb % a1 !== 0 && mb > L1) { onlyB = mb; break; }
          var c4 = [L1, a1 * b1 === L1 ? 2 * L1 : a1 * b1, onlyB, a1 + b1].filter(function (x, i, arr) { return x && arr.indexOf(x) === i; });
          if (c4.length < 4 || (a1 + b1) % a1 === 0 && (a1 + b1) % b1 === 0) continue;
          return { a: a1, b: b1, L: L1, items: c4, ord: shuffle(r, [0, 1, 2, 3]) };
        }
        if (kind === 'mul') {
          var bm = ri(r, t.b[0], t.b[1]), am = t.h ? ri(r, 1, 9) * 100 : ri(r, 1, 9) * 10; if (am % bm !== 0 && r() < 0.6) continue;
          return { a: am, b: bm, ord: shuffle(r, [0, 1, 2]) };
        }
        if (kind === 'div') { var bd = ri(r, 2, 9), qd = ri(r, 2, 9); return { b: bd, q: qd * Math.pow(10, t.z), ord: shuffle(r, [0, 1, 2]) }; }
        if (kind === 'col') return { dp: t.dp, ord: shuffle(r, [0, 1, 2]) };
        if (kind === 'wholes') { var dw = ri(r, t.lo, t.hi), nw = ri(r, dw + 1, Math.min(dw * dw - 1, 4 * dw)); if (nw % dw === 0 || Math.floor(nw / dw) === dw) continue; return { n: nw, d: dw, ord: [0, 1, 2] }; }
        if (kind === 'smallest') {
          var dg = []; for (var j = 0; j < t.n; j++) dg.push(ri(r, j === 0 ? 1 : 0, 9));
          var base = Number(dg.join('')), set = [base];
          for (var tr2 = 0; tr2 < 40 && set.length < 4; tr2++) { var c2 = dg.slice(), i1 = ri(r, 0, t.n - 1), i2 = ri(r, 0, t.n - 1), tmp = c2[i1]; c2[i1] = c2[i2]; c2[i2] = tmp; if (r() < 0.4) c2[ri(r, 1, t.n - 1)] = ri(r, 0, 9); if (c2[0] === 0) continue; var nv = Number(c2.join('')); if (set.indexOf(nv) < 0) set.push(nv); }
          if (set.length < 4) continue;
          return { items: set, big: P.q === 'greatest' };
        }
        if (kind === 'closer') { var u = ri(r, 1, 19) * Math.pow(10, t.dp) + ri(r, 1, Math.pow(10, t.dp) - 1); if ((u % Math.pow(10, t.dp)) * 2 === Math.pow(10, t.dp)) continue; if (t.dp > 1 && u % 10 === 0) continue; return { s: dstr(u, t.dp), dp: t.dp }; }
        var s = randNum10(r, kind === 'digit' && t.dp === 1 ? 1 : t.dp, kind === 'worth' && t.dp >= 2 && r() < 0.4), ds = digs10(s);
        if (kind === 'digit') {
          if (t.dp === 1) { s = ri(r, 11, 99) + '.' + ri(r, 1, 9); ds = digs10(s); }
          var ask = ds.filter(function (x) { return x.pl === -t.dp; })[0], uniq = ds.map(function (x) { return x.d; }).filter(function (x, i, a) { return a.indexOf(x) === i; });
          if (uniq.length < 3 || ds.filter(function (x) { return x.d === ask.d; }).length > 1) continue;
          return { s: s, pl: ask.pl, d: ask.d };
        }
        if (kind === 'parts') {
          var pd = ds.map(function (x) { return x.d; });
          if (pd.indexOf(0) >= 0 || pd.filter(function (x, i, a) { return a.indexOf(x) === i; }).length !== pd.length || ds[0].pl !== 0) continue;
          return { s: s };
        }
        // worth: a nonzero digit that is in the number once, not the ones digit of a decimal (dp 0: the tens digit)
        var cand = ds.filter(function (x) { return x.d > 0 && (t.dp === 0 ? x.pl === 1 : x.pl < 0) && ds.filter(function (y) { return y.d === x.d; }).length === 1; });
        if (t.dp >= 2) cand = cand.filter(function (x) { return x.pl <= -2 || r() < 0.4; });
        if (!cand.length) continue;
        var c = pick(r, cand);
        return { s: s, pl: c.pl, d: c.d };
      }
      throw new Error('fractions_which');
    },
    build: function (v, P) {
      var kind = WH10[P.kind] ? P.kind : 'worth', items, right, why = [], prompt, pic = '', steps;
      if (kind === 'numden') {
        var w = P.w === 'numerator' ? 'numerator' : 'denominator', fr = F(v.n, v.d), isN = w === 'numerator', lead = P.q || 'of';
        items = [String(v.n), String(v.d)]; right = isN ? 0 : 1;
        why = isN ? ['', 'that is the denominator: the number of equal parts'] : ['that is the numerator: the parts we count', ''];
        prompt = lead === 'in' ? 'In ' + fr + ', which number is the ' + w + '? Circle.' : lead === 'colon' ? fr + ': which number is the ' + w + '? Circle.'
          : lead === 'pic' ? 'Circle the ' + w + '.' : lead === 'picq' ? 'Which number is the ' + w + '?' : 'Circle the ' + w + ' of ' + fr + '.';
        if (lead === 'pic' || lead === 'picq') {
          var fw10 = Math.max(String(v.n).length, String(v.d).length) * 52 * 0.62 + 8;
          pic = svgWrap(160, 170, '<g data-part="sfrac">' + txt(80, 62, v.n, 52) + '<line x1="' + f2(80 - fw10 / 2) + '" y1="80" x2="' + f2(80 + fw10 / 2) + '" y2="80" stroke="' + INK + '" stroke-width="2.5"/>' + txt(80, 146, v.d, 52) + '</g>', 'a fraction');
        }
        steps = [{ text: 'The numerator is on top. The denominator is at the bottom.', change: v.n + ' on top, ' + v.d + ' at the bottom', say: 'Denominator: down at the bottom.' },
          { text: 'Circle the ' + w + '.', change: items[right], say: 'The ' + w + ' is ' + items[right] + '.' }];
      } else if (kind === 'worth') {
        var pls = [v.pl + 1, v.pl, v.pl - 1].filter(function (p) { return p <= 2 && p >= -3; });
        if (pls.length < 3) pls = v.pl === -3 ? [-1, -2, -3] : [2, 1, 0];
        var words = P.say === 'words', lw = P.q || 'what';
        items = pls.map(function (p) { return words ? plw10(v.d, p) : val10(v.d, p); }); right = pls.indexOf(v.pl);
        why = pls.map(function (p) { return p === v.pl ? '' : 'that is the value in the ' + PL10[p][1] + ' place'; });
        prompt = lw === 'in' ? 'In ' + v.s + ', what is the ' + v.d + ' worth? Circle it.' : lw === 'value' ? 'Circle the value of the ' + v.d + ' in ' + v.s + '.' : 'What is the ' + v.d + ' in ' + v.s + ' worth? Circle it.';
        steps = [{ text: 'Find the place of the ' + v.d + '.', change: 'the ' + PL10[v.pl][1] + ' place', say: 'Count the places from the decimal point.' },
          { text: 'Say its value.', change: plw10(v.d, v.pl) + ' = ' + val10(v.d, v.pl), say: 'The ' + v.d + ' is worth ' + plw10(v.d, v.pl) + '.' },
          { text: 'Circle it.', change: items[right], say: 'Circle ' + items[right] + '.' }];
      } else if (kind === 'digit' && P.write) {
        var plw = PL10[v.pl][1];
        return { prompt: P.q === 'what' ? 'What is the ' + plw + ' digit in ' + v.s + '?' : 'Write the ' + plw + ' digit in ' + v.s + '.', frame: P.q === 'what' ? 'The ' + plw + ' digit is [].' : '[]', picture: '', ans: [String(v.d)],
          steps: [{ text: 'Start at the decimal point.', change: 'tenths, hundredths, thousandths', say: 'The first place after the point is tenths.' },
            { text: 'Find the ' + plw + ' place.', change: String(v.d), say: 'The ' + plw + ' digit is ' + v.d + '.' }],
          mistake: digs10(v.s).filter(function (x) { return x.pl === v.pl + 1; })[0].d + ' = the digit one place to the left.', meta: { kind: kind, format: 'number', answerText: String(v.d) } };
      } else if (kind === 'exch') {
        var sm = v.s, one10 = function (pl) { return pl === 0 && P.q === 'eq' ? 'whole' : PL10[pl][0]; };
        var others = [sm + 2, sm - 1].filter(function (x) { return x <= 2 && x >= -3; });
        if (others.length < 2) others = [sm + 2, sm + 3];
        if (P.q === 'eq') { items = ['1 ' + one10(sm + 1), '10 ' + PL10[sm + 1][1], '1 ' + one10(sm + 2)]; right = 0; why = ['', 'that is 100 ' + PL10[sm][1], 'that is 100 ' + PL10[sm][1]]; prompt = '10 ' + PL10[sm][1] + ' = ? Circle.'; }
        else if (P.q === 'is') { var up3 = [sm + 2, sm + 3].filter(function (x) { return x <= 2; }); if (up3.length < 2) up3 = [sm + 2, sm - 1]; items = [PL10[sm + 1][0]].concat(up3.map(function (x) { return PL10[x][0]; })); right = 0; why = ['', 'it takes ' + K.fmt(Math.pow(10, up3[0] - sm)) + ' ' + PL10[sm][1] + ' to make 1 ' + PL10[up3[0]][0], up3[1] > sm ? 'it takes ' + K.fmt(Math.pow(10, up3[1] - sm)) + ' ' + PL10[sm][1] + ' to make 1 ' + PL10[up3[1]][0] : 'a ' + PL10[up3[1]][0] + ' is smaller than a ' + PL10[sm][0]]; prompt = '10 ' + PL10[sm][1] + ' = 1 ___. Circle.'; }
        else { items = [PL10[sm + 1][0]].concat(others.map(function (x) { return PL10[x][0]; })); right = 0; why = ['', 'it takes 100 ' + PL10[sm][1] + ' to make 1 ' + PL10[others[0]][0], others[1] > sm ? 'it takes ' + K.fmt(Math.pow(10, others[1] - sm)) + ' ' + PL10[sm][1] + ' to make 1 ' + PL10[others[1]][0] : 'a ' + PL10[others[1]][0] + ' is smaller than ' + (sm === 0 ? 'one' : 'a ' + PL10[sm][0])]; prompt = '10 ' + PL10[sm][1] + ' make 1 ___. Circle.'; }
        steps = [{ text: 'Ten of a place make 1 of the next place.', change: '10 ' + PL10[sm][1] + ' = 1 ' + PL10[sm + 1][0], say: 'Exchange 10 for 1.' }, { text: 'Circle it.', change: items[right], say: 'Circle ' + items[right] + '.' }];
      } else if (kind === 'pow') {
        var tens = []; for (var q = 0; q < v.n; q++) tens.push('10');
        var pw = function (e) { return K.fmt(Math.pow(10, e)); }, prod = P.q === 'exp';
        var first = v.n <= 3 ? K.fmt(10 * v.n) : pw(v.n - 2);
        items = prod ? [first, pw(v.n - 1), pw(v.n), pw(v.n + 1)] : [first, pw(v.n - 1), pw(v.n)]; right = 2;
        why = [v.n > 3 ? 'two 10s too few' : prod ? 'that is 10 × ' + v.n : 'that is ' + v.n + ' tens added, not multiplied', 'one 10 too few', '', 'one 10 too many'];
        var SUPX = { 2: '²', 3: '³', 4: '⁴', 5: '⁵' };
        prompt = prod ? 'Which is equal to 10' + SUPX[v.n] + '? Circle it.' : tens.join(' × ') + ' = ? Circle.';
        steps = [{ text: prod ? '10' + SUPX[v.n] + ' = ' + tens.join(' × ') + '.' : 'Multiply the 10s one at a time.', change: tens.join(' × '), say: v.n + ' tens multiplied.' },
          { text: 'Count the zeros: ' + v.n + '.', change: pw(v.n), say: 'It is 1 with ' + v.n + ' zeros.' }];
      } else if (kind === 'moves') {
        var pf = K.fmt(Math.pow(10, v.p)), inv = v.op === '×' ? '÷' : '×', qm = P.q || 'places';
        if (qm === 'way') { items = ['left', 'right']; right = v.op === '×' ? 0 : 1; why = right ? ['× makes it greater: the digits move left', ''] : ['', '÷ makes it smaller: the digits move right']; prompt = 'Circle which way the digits move for ' + v.op + ' ' + pf + '.'; }
        else if (qm === 'undo') { var other = K.fmt(Math.pow(10, v.p === 1 ? 2 : v.p - 1)); items = [v.op + ' ' + pf, inv + ' ' + pf, inv + ' ' + other]; right = 1; why = ['that does it again', '', 'the wrong power of 10']; prompt = 'Circle what undoes ' + v.op + ' ' + pf + '.'; }
        else { items = ['1', '2', '3']; right = v.p - 1; why = items.map(function (x) { return +x === v.p ? '' : 'that is for ' + K.fmt(Math.pow(10, +x)); }); prompt = 'Circle how many places the digits move for ' + v.op + ' ' + pf + '.'; }
        steps = [{ text: pf + ' has ' + v.p + (v.p === 1 ? ' zero.' : ' zeros.'), change: v.p + (v.p === 1 ? ' place ' : ' places ') + (v.op === '×' ? 'left' : 'right'), say: v.op === '×' ? 'Multiply: the digits move left.' : 'Divide: the digits move right.' },
          { text: 'Circle it.', change: items[right], say: 'Circle ' + items[right] + '.' }];
      } else if (kind === 'next') {
        var hund = v.h >= 0, last = hund ? v.w + '.' + v.h + '9' : v.w + '.' + v.t, nx = hund ? v.w + '.' + (v.h + 1) : v.t === 9 ? String(v.w + 1) : v.w + '.' + (v.t + 1);
        var slip = hund ? v.w + '.' + v.h + '10' : v.w + '.10', plus = hund ? v.w + '.' + (v.h + 1) + '9' : (v.w + 1) + '.' + v.t;
        items = [nx, slip, plus]; right = 0;
        why = ['', hund ? 'ten hundredths make 1 tenth, not ' + slip : 'ten tenths make 1 whole, not ' + slip, hund ? 'that adds 1 tenth, not 1 hundredth' : 'that adds 1, not 1 tenth'];
        var stepU = hund ? '0.01' : '0.1', seq = hund ? [v.w + '.' + v.h + '7', v.w + '.' + v.h + '8', last] : [dstr(v.w * 10 + v.t - 2, 1), dstr(v.w * 10 + v.t - 1, 1), last];
        prompt = P.q === 'after' ? 'Count in ' + (hund ? 'hundredths' : 'tenths') + '. What comes after ' + last + '? Circle it.' : 'Count in ' + (hund ? 'hundredths' : 'tenths') + ': ' + seq.join(', ') + '. What comes next? Circle it.';
        steps = [{ text: 'Add 1 ' + (hund ? 'hundredth' : 'tenth') + ' to ' + last + '.', change: last + ' + ' + stepU, say: 'Count on 1 ' + (hund ? 'hundredth.' : 'tenth.') },
          { text: hund ? '10 hundredths make 1 tenth.' : (v.t === 9 ? '10 tenths make 1 whole.' : 'The tenths digit goes up 1.'), change: nx, say: 'Circle ' + nx + '.' }];
      } else if (kind === 'ivworth') {
        var each = dstr(100 / v.n, 2).replace(/0$/, ''), b0 = v.a, b1 = v.a + 1;
        items = [each, v.n === 10 ? '0.01' : '0.' + v.n, v.n === 10 ? '1' : '0.1', String(v.n)]; right = 0;
        why = ['', v.n === 10 ? 'that is for 100 intervals' : 'that is ' + v.n + ' tenths, not 1 of ' + v.n + ' parts', v.n === 10 ? 'that is the whole jump' : 'that is for 10 intervals', 'that is the number of intervals'];
        prompt = 'A number line goes from ' + b0 + ' to ' + b1 + ' in ' + v.n + ' equal intervals. What is each interval worth? Circle it.';
        steps = [{ text: 'The line goes 1 whole: ' + b0 + ' to ' + b1 + '.', change: '1 whole', say: 'Split 1 whole into ' + v.n + ' equal parts.' },
          { text: '1 ÷ ' + v.n + ' = ' + each + '.', change: each, say: 'Each interval is ' + each + '.' }];
      } else if (kind === 'gt') {
        var DD = v.D, D10 = DD * 10;
        if (P.q === 'pair') {
          var fa = v.a + '/' + DD, fb = v.b + '/' + D10, aBig = v.a * 10 > v.b;
          items = [fa, fb]; right = aBig ? 0 : 1;
          why = aBig ? ['', v.b + '/' + D10 + ' is less than ' + v.a * 10 + '/' + D10] : [fa + ' = ' + v.a * 10 + '/' + D10 + ', less than ' + fb, ''];
          prompt = 'Which is greater? Circle.';
          steps = [{ text: 'Make the denominators the same.', change: fa + ' = ' + v.a * 10 + '/' + D10, say: '1/' + DD + ' = 10/' + D10 + '.' },
            { text: 'Compare the numerators.', change: (aBig ? v.a * 10 + ' > ' + v.b : v.b + ' > ' + v.a * 10) + ', so ' + items[right], say: 'Circle ' + items[right] + '.' }];
        } else {
          var ref = v.rr + '/' + DD;
          items = [v.good + '/' + D10].concat(v.bad.map(function (x) { return x + '/' + D10; })); right = 0;
          why = ['', ].concat(v.bad.map(function (x) { return x + '/' + D10 + ' is less than ' + v.rr * 10 + '/' + D10; }));
          prompt = 'Which is greater than ' + ref + '? Circle.';
          steps = [{ text: 'Write ' + ref + ' in ' + (D10 === 1000 ? 'thousandths' : 'hundredths') + '.', change: ref + ' = ' + v.rr * 10 + '/' + D10, say: '1/' + DD + ' = 10/' + D10 + '.' },
            { text: 'Find the numerator greater than ' + v.rr * 10 + '.', change: items[0], say: 'Circle ' + items[0] + '.' }];
        }
      } else if (kind === 'same0') {
        var A0 = v.a, B0 = v.a === v.s0 ? v.l0 : v.s0;
        items = YN5.slice(); right = v.yes ? 0 : 1;
        why = v.yes ? ['', 'a 0 at the end does not change the value'] : ['the 0 moves the digits: ' + v.l0 + ' is not ' + v.s0, ''];
        prompt = 'Is ' + A0 + ' the same as ' + B0 + '? ' + (P.tail === 'yn' ? 'Circle Yes or No.' : P.tail === 'none' ? '' : 'Circle it.');
        prompt = prompt.trim();
        steps = [{ text: 'Compare the digits place by place.', change: v.yes ? 'a 0 at the end' : 'a 0 after the point', say: v.yes ? 'Zeros at the end do not change it.' : 'The 0 moves the digits.' },
          { text: v.yes ? 'They have the same value.' : 'They are not the same.', change: items[right], say: 'Circle ' + items[right] + '.' }];
      } else if (kind === 'half') {
        var lessH = v.n * 2 < v.d, yesH = v.rel === 'less' ? lessH : !lessH, fh = v.n + '/' + v.d;
        items = YN5.slice(); right = yesH ? 0 : 1;
        why = yesH ? ['', fh + (lessH ? ' is less than 1/2' : ' is greater than 1/2')] : [fh + (lessH ? ' is less than 1/2' : ' is greater than 1/2'), ''];
        prompt = 'Is ' + fh + ' ' + v.rel + ' than 1/2?' + (P.tail === 'circle' ? ' Circle.' : '');
        var hd = v.d / 2;
        steps = [{ text: 'Half of ' + v.d + ' is ' + (v.d % 2 ? dstr(v.d * 5, 1) : hd) + '.', change: '1/2 = ' + (v.d % 2 ? dstr(v.d * 5, 1) : hd) + '/' + v.d, say: 'Compare the numerator with half the denominator.' },
          { text: v.n + (lessH ? ' is less than ' : ' is more than ') + 'half of ' + v.d + '.', change: items[right], say: 'Circle ' + items[right] + '.' }];
      } else if (kind === 'factor' || kind === 'common') {
        items = v.run.map(String); right = v.run.indexOf(v.f);
        why = v.run.map(function (x) { return x === v.f ? '' : kind === 'factor' ? v.A + ' ÷ ' + x + ' has a remainder' : (v.A % x ? v.A : v.B) + ' ÷ ' + x + ' has a remainder'; });
        prompt = kind === 'factor' ? 'Circle a factor of ' + v.A + '.' : 'Circle a common factor of ' + v.A + ' and ' + v.B + '.';
        steps = [{ text: 'Divide by each number.', change: kind === 'factor' ? v.A + ' ÷ ' + v.f + ' = ' + v.A / v.f : v.A + ' ÷ ' + v.f + ' = ' + v.A / v.f + ', ' + v.B + ' ÷ ' + v.f + ' = ' + v.B / v.f, say: 'A factor divides with none left over.' },
          { text: 'Circle the factor.', change: String(v.f), say: 'Circle ' + v.f + '.' }];
      } else if (kind === 'lcm') {
        items = v.items.map(String); right = 0;
        why = v.items.map(function (x) { return x === v.L ? '' : x % v.a === 0 && x % v.b === 0 ? 'it is a common multiple, but not the first' : x % v.b === 0 ? 'it is not a multiple of ' + v.a : x % v.a === 0 ? 'it is not a multiple of ' + v.b : 'it is not a multiple of ' + v.a + ' or ' + v.b; });
        prompt = 'Circle the first common multiple of ' + v.a + ' and ' + v.b + '.';
        var la = [], lb = []; for (var q1 = 1; q1 * v.a <= v.L; q1++) la.push(q1 * v.a); for (q1 = 1; q1 * v.b <= v.L; q1++) lb.push(q1 * v.b);
        steps = [{ text: 'Count in ' + v.a + 's and in ' + v.b + 's.', change: la.slice(-4).join(', ') + '; ' + lb.slice(-4).join(', '), say: 'Find the first number in both lists.' },
          { text: 'Circle the first one in both.', change: String(v.L), say: 'Circle ' + v.L + '.' }];
      } else if (kind === 'mul') {
        var pm = v.a * v.b, alt = v.a % v.b === 0 ? v.a / v.b : v.a - v.b;
        items = [K.fmt(pm), K.fmt(v.a + v.b), K.fmt(alt)]; right = 0;
        why = ['', 'that is ' + K.fmt(v.a) + ' + ' + v.b, v.a % v.b === 0 ? 'that is ' + K.fmt(v.a) + ' ÷ ' + v.b : 'that is ' + K.fmt(v.a) + ' − ' + v.b];
        prompt = K.fmt(v.a) + ' × ' + v.b + ' = ? Circle.';
        steps = [{ text: 'Use the fact ' + v.a / (v.a >= 100 ? 100 : 10) + ' × ' + v.b + '.', change: v.a / (v.a >= 100 ? 100 : 10) + ' × ' + v.b + ' = ' + pm / (v.a >= 100 ? 100 : 10), say: 'Then put back the ' + (v.a >= 100 ? 'zeros.' : 'zero.') },
          { text: 'Make it ' + (v.a >= 100 ? '100' : '10') + ' times greater.', change: K.fmt(pm), say: 'Circle ' + K.fmt(pm) + '.' }];
      } else if (kind === 'div') {
        var dv0 = v.q * v.b, z = String(v.q).length - 1;
        items = [K.fmt(v.q / 10), K.fmt(v.q), K.fmt(v.q * 10)]; right = 1;
        why = ['one zero too few', '', 'one zero too many'];
        prompt = K.fmt(dv0) + ' ÷ ' + v.b + ' = ? Circle.';
        var f0 = dv0 / Math.pow(10, z);
        steps = [{ text: 'Use the fact ' + f0 + ' ÷ ' + v.b + '.', change: f0 + ' ÷ ' + v.b + ' = ' + f0 / v.b, say: K.fmt(dv0) + ' is ' + f0 + ' ' + (z === 1 ? 'tens' : z === 2 ? 'hundreds' : 'thousands') + '.' },
          { text: 'So it is ' + f0 / v.b + ' ' + (z === 1 ? 'tens' : z === 2 ? 'hundreds' : 'thousands') + '.', change: K.fmt(v.q), say: 'Circle ' + K.fmt(v.q) + '.' }];
      } else if (kind === 'col') {
        var cols = v.dp === 3 ? ['Tenths', 'Hundredths', 'Thousandths'] : ['Ones', 'Tenths', 'Hundredths'], wv = dstr(1, v.dp), want = ['Tenths', 'Hundredths', 'Thousandths'][v.dp - 1];
        items = cols; right = cols.indexOf(want);
        why = cols.map(function (c) { return c === want ? '' : 'that column is worth ' + { Ones: '1', Tenths: '0.1', Hundredths: '0.01', Thousandths: '0.001' }[c]; });
        prompt = 'Which column is worth ' + wv + '? Circle it.';
        steps = [{ text: wv + ' has ' + v.dp + (v.dp === 1 ? ' place' : ' places') + ' after the point.', change: wv + ' = 1 ' + want.toLowerCase().replace(/s$/, ''), say: 'Count the places after the point.' },
          { text: 'Circle the column.', change: want, say: 'Circle ' + want + '.' }];
      } else if (kind === 'wholes') {
        var ww = Math.floor(v.n / v.d), rr2 = v.n - ww * v.d;
        items = [String(ww), String(v.d), String(v.n)].sort(function (a, b) { return a - b; }); right = items.indexOf(String(ww));
        why = items.map(function (x) { return +x === ww ? '' : +x === v.d ? 'that is the number of parts in 1 whole' : 'that is the number of parts in all'; });
        prompt = 'How many wholes are in ' + v.n + '/' + v.d + '? Circle.';
        steps = [{ text: v.d + '/' + v.d + ' make 1 whole.', change: v.n + ' ÷ ' + v.d + ' = ' + ww + ' r ' + rr2, say: 'Count how many groups of ' + v.d + '.' },
          { text: ww + ' wholes and ' + rr2 + '/' + v.d + '.', change: String(ww), say: 'Circle ' + ww + '.' }];
      } else if (kind === 'smallest') {
        var best = v.items.reduce(function (b, x) { return v.big ? Math.max(b, x) : Math.min(b, x); }, v.items[0]);
        items = v.items.map(function (x) { return K.fmt(x); }); right = v.items.indexOf(best);
        why = v.items.map(function (x) { return x === best ? '' : K.fmt(x) + (v.big ? ' is less than ' : ' is more than ') + K.fmt(best); });
        prompt = v.big ? 'Circle the greatest.' : 'Circle the smallest.';
        steps = [{ text: 'Compare the digits from the left.', change: items.join(', '), say: 'The first different digit decides.' },
          { text: 'Circle the ' + (v.big ? 'greatest.' : 'smallest.'), change: K.fmt(best), say: 'Circle ' + K.fmt(best) + '.' }];
      } else if (kind === 'digit') {
        var dd = digs10(v.s).map(function (x) { return x.d; }).filter(function (x, i, a) { return a.indexOf(x) === i && x !== v.d; });
        var others = shuffle(mulberry(K.fnv(v.s)), dd).slice(0, 2);
        items = [v.d].concat(others).sort(function (a, b) { return a - b; }).map(String); right = items.indexOf(String(v.d));
        why = items.map(function (x) { if (+x === v.d) return ''; var at = digs10(v.s).filter(function (y) { return y.d === +x; })[0]; return 'that is the ' + PL10[at.pl][1] + ' digit'; });
        prompt = 'Which digit of ' + v.s + ' is in the ' + PL10[v.pl][1] + ' place? Circle.';
        steps = [{ text: 'Start at the decimal point.', change: 'tenths, hundredths, thousandths', say: 'The first place after the point is tenths.' },
          { text: 'Find the ' + PL10[v.pl][1] + ' place.', change: v.d + ' is in the ' + PL10[v.pl][1] + ' place', say: 'Point to it.' },
          { text: 'Circle the digit.', change: String(v.d), say: 'Circle ' + v.d + '.' }];
      } else if (kind === 'find' || kind === 'wordform') {
        var target = dstr(v.d, v.pl), nm = plw10(v.d, -v.pl);
        if (kind === 'find') {
          var opts = v.pl === 1 ? [String(v.d), dstr(v.d, 1), dstr(v.d, 2), String(v.d * 10)] : v.pl === 2 ? [dstr(v.d, 1), dstr(v.d, 2), dstr(v.d, 3), v.d + '.00'] : [dstr(v.d, 1), dstr(v.d, 2), dstr(v.d, 3), String(v.d)];
          if (P.nch === 3) opts = opts.slice(0, 3).indexOf(target) >= 0 ? opts.slice(0, 3) : opts.slice(1);
          items = opts; right = items.indexOf(target);
          why = items.map(function (x) { if (x === target) return ''; var m = /^(\d+)\.(\d+)$/.exec(x); return m && +m[1] === 0 ? 'that is ' + plw10(v.d, -m[2].length) : 'that is ' + (x === v.d + '.00' ? v.d + ' ' + (v.d === 1 ? 'one' : 'ones') : x === String(v.d) ? plw10(v.d, 0) : x === String(v.d * 10) ? plw10(v.d, 1) : v.d + ' thousand'); });
          var lf = P.q || 'circle';
          prompt = lf === 'which' ? 'Which is ' + nm + '? Circle one.' : lf === 'whichdec' ? 'Which decimal is ' + nm + '? Circle it.' : 'Circle ' + nm + '.';
          steps = [{ text: PL10[-v.pl][1].charAt(0).toUpperCase() + PL10[-v.pl][1].slice(1) + ': ' + v.pl + (v.pl === 1 ? ' place' : ' places') + ' after the point.', change: 'the ' + PL10[-v.pl][1] + ' place', say: 'Count the places after the point.' },
            { text: 'Circle the number.', change: target, say: nm + ' is ' + target + '.' }];
        } else {
          var pp = v.pl === 1 ? [-1, -2] : [-1, -2, -3];
          items = pp.map(function (p) { return plw10(v.d, p); }); right = pp.indexOf(-v.pl);
          why = pp.map(function (p) { return p === -v.pl ? '' : 'that is ' + dstr(v.d, -p); });
          prompt = 'Circle the word form of ' + target + '.';
          steps = [{ text: 'Find the place of the last digit.', change: 'the ' + PL10[-v.pl][1] + ' place', say: 'Count the places after the point.' },
            { text: 'Circle the words.', change: items[right], say: target + ' is ' + items[right] + '.' }];
        }
      } else if (kind === 'parts') {
        var ps = digs10(v.s), body = v.s.replace('.', ''), dp = ps.length - 1;
        var said = ps.map(function (x) { return plw10(x.d, x.pl); }), sayAll = said.slice(0, -1).join(', ') + ' and ' + said[said.length - 1];
        if (said.length === 2) sayAll = said[0] + ' and ' + said[1];
        var swp = body.slice(0, -2) + body.slice(-1) + body.slice(-2, -1), cand = [v.s, dp === 1 ? body : body.slice(0, 2) + '.' + body.slice(2), swp.slice(0, 1) + '.' + swp.slice(1), '0.' + body];
        items = cand.filter(function (x, i, a) { return a.indexOf(x) === i; });
        right = 0; var mk = mulberry(K.fnv(v.s + 'p')), sh = shuffle(mk, items.slice()); right = sh.indexOf(v.s); items = sh;
        why = items.map(function (x) { return x === v.s ? '' : x === '0.' + body ? 'it has 0 ones' : x.indexOf('.') < 0 || x.split('.')[0].length > 1 ? 'the point is in the wrong place' : 'two digits are swapped'; });
        prompt = 'Which number has ' + sayAll + '? Circle it.';
        steps = [{ text: 'Write each digit in its place.', change: said.join(', '), say: 'The ones go before the point.' },
          { text: 'Read the number.', change: v.s, say: 'Circle ' + v.s + '.' }];
      } else if (kind === 'squares') {
        var k10 = v.k, ok = dstr(k10, 2);
        items = k10 < 10 ? [dstr(k10, 1), ok] : [ok, dstr(k10, 1), dstr(k10, 3)]; right = items.indexOf(ok);
        why = items.map(function (x) { return x === ok ? '' : x === dstr(k10, 1) ? 'that is ' + k10 + ' tenths: ' + k10 * 10 + ' squares' : 'that is ' + k10 + ' thousandths'; });
        prompt = k10 + (k10 === 1 ? ' square is' : ' squares are') + ' shaded. Circle the decimal.'; pic = h100Pic5(k10);
        steps = [{ text: 'The whole square has 100 small squares.', change: '1 square = 0.01', say: 'Each small square is 1 hundredth.' },
          { text: k10 + ' hundredths.', change: ok, say: k10 + ' hundredths is ' + ok + '.' }];
      } else {
        var wh = Math.floor(units(v.s, v.dp) / Math.pow(10, v.dp)), frac = units(v.s, v.dp) % Math.pow(10, v.dp), up = frac * 2 > Math.pow(10, v.dp);
        items = [String(wh), String(wh + 1)]; right = up ? 1 : 0;
        var half = dstr(wh * 10 + 5, 1);
        why = up ? [v.s + ' is past halfway (' + half + ')', ''] : ['', v.s + ' is before halfway (' + half + ')'];
        prompt = 'Is ' + v.s + ' closer to ' + wh + ' or ' + (wh + 1) + '? ' + (P.tail === 'number' ? 'Circle the number.' : 'Circle it.');
        steps = [{ text: 'Halfway between ' + wh + ' and ' + (wh + 1) + ' is ' + half + '.', change: 'halfway ' + half, say: 'Look at the tenths digit.' },
          { text: v.s + (up ? ' is past halfway.' : ' is before halfway.'), change: items[right], say: 'It is closer to ' + items[right] + '.' }];
      }
      // the right one is not always in the same place (22 Dec: B in every problem)
      if (!v.ord && ['worth', 'find', 'wordform'].indexOf(kind) >= 0) v = Object.assign({}, v, { ord: shuffle(mulberry(K.fnv(kind + v.s + v.d + '|' + v.pl)), items.map(function (x, i) { return i; })) });
      if (v.ord && v.ord.length === items.length) {
        // exch, pow, moves: the items in the problem's own order (the lesson's order is the identity)
        var it2 = v.ord.map(function (i) { return items[i]; }), wy2 = v.ord.map(function (i) { return why[i]; });
        right = v.ord.indexOf(right); items = it2; why = wy2;
      }
      var core = { prompt: prompt, picture: pic, ans: [items[right]], steps: steps, mistake: items.map(function (x, i) { return i === right ? '' : x + ' = ' + why[i]; }).filter(Boolean)[0], meta: { kind: kind } };
      core.choices = P.letters ? { items: items, right: right, why: why } : { style: 'circle', items: items, right: right, why: why };
      return core;
    }
  });

  //   fractions_wholeparts  G1: "The house is the whole. Circle the parts of the house." Word cards, lettered A, B, C ...; the parts
  //                         of the whole are right, the other things are not (2 or 3 parts). Tiers: 3, 4, 5 and 6 cards.
  var WP10 = {
    house: { p: ['door', 'window', 'roof', 'wall', 'step'], x: ['tree', 'car', 'ball', 'cloud', 'bird', 'cat'] },
    tree: { p: ['leaf', 'trunk', 'branch', 'root'], x: ['bird', 'cloud', 'sun', 'kite', 'bench'] },
    car: { p: ['wheel', 'door', 'window', 'seat', 'light'], x: ['house', 'road', 'tree', 'bus', 'cat'] },
    hand: { p: ['finger', 'thumb', 'nail', 'palm'], x: ['shoe', 'sock', 'cup', 'hat', 'ball'] },
    bike: { p: ['wheel', 'seat', 'pedal', 'bell'], x: ['car', 'road', 'cap', 'tree', 'dog'] },
    chair: { p: ['leg', 'seat', 'back'], x: ['table', 'book', 'cup', 'bed', 'door'] }
  };
  var T10WP = [{ n: 3 }, { n: 4 }, { n: 5 }, { n: 6 }].map(function (t) { t.simple = 1; return t; });
  reg5('fractions_wholeparts', {
    label: 'Circle the parts of the whole (word cards)', grades: ['G1'], defaults: { G1: 1 },
    tiers: function () { return T10WP; },
    pick: function (r, t, P) {
      var keys = Object.keys(WP10), wh = P.keep && WP10[P.whole] ? P.whole : pick(r, keys), b = WP10[wh];
      var nP = t.n === 3 ? 2 : t.n === 6 ? 3 : ri(r, 2, 3), parts = shuffle(r, b.p).slice(0, nP), not = shuffle(r, b.x).slice(0, t.n - nP);
      return { whole: wh, cards: shuffle(r, parts.map(function (w) { return { w: w, ok: 1 }; }).concat(not.map(function (w) { return { w: w, ok: 0 }; }))) };
    },
    build: function (v, P) {
      var L = 'ABCDEF', right = [], art = v.whole === 'hand' ? 'A hand' : 'The ' + v.whole;
      v.cards.forEach(function (c, i) { if (c.ok) right.push(L.charAt(i)); });
      var letters = right, bad = v.cards.filter(function (c) { return !c.ok; })[0];
      var prompt = art + ' is the whole. ' + (P.ask === 'all' ? 'Circle all the parts.' : 'Circle the parts of the ' + v.whole + '.') + ' Write the letters.';
      return { prompt: prompt, frame: v.cards.map(function (c, i) { return L.charAt(i) + ')  ' + c.w; }).join(';      '), picture: '',
        ans: letters, join: ', ', leak: 'joined', line: [letters.join(', '), letters.slice(0, -1).join(', ') + ' and ' + letters[letters.length - 1]],
        steps: [{ text: 'Is it part of the ' + v.whole + '?', change: v.cards.map(function (c, i) { return L.charAt(i) + (c.ok ? ' yes' : ' no'); }).join(', '), say: 'A part is a piece of the whole.' },
          { text: 'Write the letters of the parts.', change: letters.join(', '), say: 'Circle ' + letters.join(' and ') + '.' }],
        mistake: 'Circling the ' + bad.w + ': a ' + bad.w + ' is not part of the ' + v.whole + '.', meta: { kind: 'wholeparts', whole: v.whole } };
    }
  });
  // ---- round 10 demos (the lesson's own problems; added to a type's older demos)
  var demo10 = function (type, list) { DEFS[type].demo = (DEFS[type].demo || []).concat(list); };
  demo10('fractions_which', [
    { label: 'G4, circle the numerator of 3/8', params: { grade: 'G4', kind: 'numden', w: 'numerator', q: 'of', tier: 1 }, values: { n: 3, d: 8 }, src: 'G4 Compare fractions less than 1 · Prereq 1 (exact)' },
    { label: 'G4, what is the 4 in 1.45 worth?', params: { grade: 'G4', kind: 'worth', q: 'what', letters: 1, tier: 2 }, values: { s: '1.45', pl: -1, d: 4 }, src: 'G4 Add decimals with the same number of decimal places · Prereq 1 (exact)' },
    { label: 'G4, which digit of 19.08 is in the hundredths place?', params: { grade: 'G4', kind: 'digit', tier: 1 }, values: { s: '19.08', pl: -2, d: 8 }, src: 'G4 Equivalent fractions and decimals (hundredths) · Prereq 2 (exact)' }]);
  demo10('fractions_wholeparts', [{ label: 'G1, the house is the whole', params: { grade: 'G1', tier: 2 }, values: { whole: 'house', cards: [{ w: 'door', ok: 1 }, { w: 'window', ok: 1 }, { w: 'tree', ok: 0 }, { w: 'roof', ok: 1 }, { w: 'car', ok: 0 }] }, src: 'G1 Introduction to parts and whole · I Do 0 (exact)' }]);
  demo10('fractions_dec_pv', [{ label: 'G3, draw counters to show 1.72', params: { grade: 'G3', form: 'draw', tier: 1 }, values: { digs: { 0: 1, '-1': 7, '-2': 2 } }, src: 'G3 Hundredths on a place value chart · You Do 3 (exact)' }]);
  demo10('fractions_dec_numline', [{ label: 'G3, mark and label A 0.4, B 0.9, C 0.1', params: { grade: 'G3', form: 'mark', ask: 'label', k: 3, tier: 1 }, values: { a: 0, dp: 1, labels: [0, 10], at: 4, ats: [4, 9, 1] }, src: 'G3 Tenths on a number line · You Do 7 (exact)' }]);
  demo10('fractions_intervals', [{ label: 'G3, split the line into 6, mark 5/6 as A', params: { grade: 'G3', ask: 'drawmark', tier: 1 }, values: { d: 6, d2: 5, k: 5, truth: false, ctx: 1 }, src: 'G3 Fractions on a number line · You Do 6 (exact)' }]);
  demo10('fractions_shade', [{ label: 'G4, shade 8/3 on the bars, then convert', params: { grade: 'G4', form: 'bars', tier: 1 }, values: { form: 'bars', d: 3, w: 2, k: 2 }, src: 'G4 Convert improper fractions to mixed numbers · You Do 2 (exact)' },
    { label: 'G1, draw 1 line: split the rectangle into 2 equal parts', params: { grade: 'G1', form: 'line', bar: 'rectangle', tier: 0 }, values: { form: 'line', n: 1, d: 2, shape: 'bar' }, src: 'G1 Equal and unequal parts · We Do 3 (exact)' }]);
  //   fractions_inwholes   how many of a unit fraction are in wholes: n wholes, each cut into d equal parts (G3, G4). params.ask:
  //     there   There are 3 thirds in 1 whole. Find the thirds in 4 wholes. ([] thirds; circles cut in thirds)
  //     cut     Saad has 3 cakes. Saad cuts each cake in half. How many halves are there? (a story; no picture)
  //     pizzas  The pizzas are cut into fifths. How many fifths are there? (the pizzas drawn)
  //     parts   5 wholes. Each whole is 6 parts. Find how many parts. (5 × 6 = [])
  //     one     How many quarters make one whole? (1 circle; params.q 'count': Count the thirds in 1 whole.)
  //   Tiers by the number of parts in all: up to 12; 13 to 30; 31 to 60 (one: the denominator only, up to 4; 5 or 6; 8 to 12).
  var IW10 = [{ lo: 4, hi: 12 }, { lo: 13, hi: 30 }, { lo: 31, hi: 60 }];
  var IW10_ONE = [{ ds: [2, 3, 4] }, { ds: [5, 6, 8] }, { ds: [9, 10, 12] }];
  IW10.concat(IW10_ONE).forEach(function (t) { t.simple = 1; });
  var IWN10 = { 2: ['half', 'halves'], 3: ['third', 'thirds'], 4: ['quarter', 'quarters'], 5: ['fifth', 'fifths'], 6: ['sixth', 'sixths'], 8: ['eighth', 'eighths'], 9: ['ninth', 'ninths'], 10: ['tenth', 'tenths'], 12: ['twelfth', 'twelfths'] };
  reg5('fractions_inwholes', {
    label: 'How many halves (thirds, quarters ...) in some wholes?', grades: ['G3', 'G4'], defaults: { G3: 0, G4: 1 },
    tiers: function (P) { return P.ask === 'one' ? IW10_ONE : IW10; },
    pick: function (r, t, P) {
      if (P.ask === 'one') return { d: pick(r, t.ds), n: 1, ctx: ri(r, 1, 1e9), bar: r() < 0.5 ? 1 : 0 };
      for (var i = 0; i < 500; i++) {
        var d = pick(r, [2, 3, 4, 5, 6, 8, 10]), n = ri(r, 2, P.ask === 'parts' || P.ask === 'cut' ? 9 : 6);
        if (n * d >= t.lo && n * d <= t.hi && n !== d) return { d: d, n: n, ctx: ri(r, 1, 1e9) };
      }
      throw new Error('fractions_inwholes');
    },
    build: function (v, P) {
      var ask = P.ask || 'there', d = v.d, n = v.n, pl = IWN10[d][1], tot = n * d, prompt, frame = '[] ' + pl, pic = '', story = '';
      if (ask === 'one') { prompt = P.q === 'count' ? 'Count the ' + pl + ' in 1 whole.' : 'How many ' + pl + ' make one whole?'; pic = (v.bar ? bars(d, 0, 1) : pies(d, 0, 1, 100)).replace(/aria-label="[^"]*"/, 'aria-label="a whole cut into equal parts"'); }
      else if (ask === 'there') { prompt = 'There are ' + d + ' ' + pl + ' in 1 whole. Find the ' + pl + ' in ' + n + ' wholes.'; pic = pies(d, 0, n, n > 4 ? 56 : 70); }
      else if (ask === 'pizzas') { prompt = 'The pizzas are cut into ' + pl + '. How many ' + pl + ' are there?'; pic = pies(d, 0, n, n > 4 ? 56 : 70); }
      else if (ask === 'parts') { prompt = n + ' wholes. Each whole is ' + d + ' parts. Find how many parts.'; frame = n + ' × ' + d + ' = []'; }
      else {
        var nm = K.storyName(mulberry(v.ctx));
        story = nm + ' has ' + n + ' cakes. ' + nm + ' cuts each cake ' + (d === 2 ? 'in half.' : 'into ' + pl + '.');
        prompt = 'How many ' + pl + ' are there?';
      }
      var steps = ask === 'one'
        ? [{ text: 'Count the equal parts in the whole.', change: d + ' equal parts', say: 'Each part is 1 ' + IWN10[d][0] + '.' }, { text: 'Write the number.', change: String(d), say: d + ' ' + pl + ' make one whole.' }]
        : [{ text: 'Each whole has ' + d + ' ' + pl + '.', change: '1 whole = ' + d + ' ' + pl, say: 'Count the parts in one whole.' },
          { text: n + ' wholes: ' + n + ' groups of ' + d + '.', change: n + ' × ' + d + ' = ' + tot, say: 'Multiply the wholes by the parts.' }];
      return { story: story, prompt: prompt, frame: frame, picture: pic, ans: [String(ask === 'one' ? d : tot)], steps: steps,
        mistake: ask === 'one' ? (d + 1) + ' = counted the lines, not the parts.' : (n + d) + ' = added the wholes and the parts, not multiplied.', meta: { format: 'number', answerText: String(ask === 'one' ? d : tot) } };
    }
  });
  demo10('fractions_inwholes', [{ label: 'G3, the thirds in 4 wholes', params: { grade: 'G3', ask: 'there', tier: 1 }, values: { d: 3, n: 4, ctx: 1 }, src: 'G3 Understand improper fractions · We Do 0 (exact)' }]);
  //   fractions_tfrows     Circle True or False for each one (2 or 3 sentences; choices style 'rows'). params.kind:
  //     frac    4/10 = 40/100; 1/100 is greater than 1/10; 25/100 = 2/10 + 5/100 (tiers: tenths and hundredths; thousandths)
  //     dec     1/5 = 0.5; 2.50 = 2.5; 0.12 = 1 tenth and 2 hundredths (params.mix 'fz' or 'zp'; tiers: tenths, hundredths, thousandths)
  //     pow     5.82 × 10² = 582; 149.3 ÷ 10¹ = 1,493 (tiers: × 10¹ 10²; × and ÷ 10¹ to 10³; ÷ to thousandths)
  //     divdec  5.6 ÷ 0.7 = 8; 4 ÷ 0.2 = 20 (tiers: tenths; and wholes; hundredths)
  //     subdec  1 tenth = 10 hundredths; 4.6 − 1.9 = 3.3 (tiers: tenths with no exchange; with an exchange; hundredths)
  //   A false sentence is a real mistake (wrong zeros, digits swapped, the wrong way, smaller from bigger); the key gives the fact.
  //   params.rows 2 or 3 (default 3); params.q 'tf' (Circle True or False.) | 'each' (Circle True or False for each one.) | 'circle' (True or false? Circle.)
  var TFR10 = {
    frac: [{ u: 2 }, { u: 3 }],
    dec: [{ dp: 1 }, { dp: 2 }, { dp: 3 }],
    pow: [{ es: [1, 2], ops: ['×'], dp: 1 }, { es: [1, 2, 3], ops: ['×', '÷'], dp: 2 }, { es: [2, 3], ops: ['÷'], dp: 1 }],
    divdec: [{ k: ['t'] }, { k: ['t', 'w'] }, { k: ['h', 'w'] }],
    subdec: [{ dp: 1, ex: 0 }, { dp: 1, ex: 1 }, { dp: 2, ex: 1 }]
  };
  Object.keys(TFR10).forEach(function (k) { TFR10[k].forEach(function (t) { t.simple = 1; }); });
  var SUP10 = { 1: '¹', 2: '²', 3: '³' };
  function dd10(u, dp) { var s = dstr(u, dp), p = s.split('.'); p[0] = K.fmt(Number(p[0])); return p.join('.'); }
  // one sentence: { s, truth, fact }
  function tfRow10(kind, sub, r, t, truth) {
    var a, b, c, k, x, u;
    if (kind === 'frac') {
      var D1 = t.u === 2 ? 10 : 100, D2 = D1 * 10, sym = t.u === 3;
      if (sub === 0) { a = ri(r, 1, 9); var right = a * 10; return { s: a + '/' + D1 + ' = ' + (truth ? right : a) + '/' + D2, truth: truth, fact: a + '/' + D1 + ' = ' + right + '/' + D2 }; }
      if (sub === 1) {
        k = ri(r, 1, 9); var big = k + '/' + D1, sm = k + '/' + D2;
        if (sym && r() < 0.6) { var n2 = truth ? ri(r, 11, 99) : ri(r, 2, 9); if (n2 % 10 === 0) n2++; return { s: n2 + '/' + D2 + ' > 1/' + D1, truth: n2 > 10, fact: n2 + '/' + D2 + (n2 > 10 ? ' > ' : ' < ') + '1/' + D1 }; }
        return { s: (truth ? big : sm) + (sym ? ' > ' : ' is greater than ') + (truth ? sm : big), truth: truth, fact: big + (sym ? ' > ' : ' is greater than ') + sm };
      }
      var ds = t.u === 2 ? [ri(r, 1, 9), ri(r, 1, 9)] : [ri(r, 1, 9), ri(r, 1, 9), ri(r, 1, 9)];
      if (ds[0] === ds[ds.length - 1]) ds[0] = ds[0] % 9 + 1;
      var tot = Number(ds.join('')), dens = t.u === 2 ? [10, 100] : [10, 100, 1000], use = truth ? ds : ds.slice().reverse();
      var rhs = use.map(function (d, i) { return d + '/' + dens[i]; }).join(' + ');
      return { s: tot + '/' + dens[dens.length - 1] + ' = ' + rhs, truth: truth, fact: tot + '/' + dens[dens.length - 1] + ' = ' + ds.map(function (d, i) { return d + '/' + dens[i]; }).join(' + ') };
    }
    if (kind === 'dec') {
      var dp = t.dp;
      if (sub === 0) {
        var FD = dp === 1 ? [[1, 2], [1, 5], [2, 5], [3, 5], [4, 5], [0, 10]] : dp === 2 ? [[1, 4], [3, 4], [1, 20], [1, 25], [0, 100]] : [[1, 8], [3, 8], [0, 1000]];
        var fd = pick(r, FD), n = fd[0] || ri(r, 1, fd[1] === 1000 ? 9 : fd[1] === 100 ? 9 : 9), d = fd[1], val = dstr(n * Math.pow(10, dp) / d, dp).replace(/^\./, '0.');
        var wrong = fd[0] ? '0.' + d : dstr(n, dp + 1);
        if (wrong === val) wrong = dstr(n, dp + 1);
        return { s: n + '/' + d + ' = ' + (truth ? val : wrong), truth: truth, fact: n + '/' + d + ' = ' + val };
      }
      if (sub === 1) {
        u = ri(r, 1, 9) * Math.pow(10, dp) + ri(r, 1, Math.pow(10, dp) - 1); if (u % 10 === 0) u++;
        x = dstr(u, dp); var w0 = x.split('.')[0], f0 = x.split('.')[1], wrongZ = w0 + '.0' + f0;
        return { s: (truth ? x + '0' : wrongZ) + ' = ' + x, truth: truth, fact: (truth ? x + '0 = ' + x : wrongZ + ' is not ' + x + ': the 0 moves the digits') };
      }
      var dgs = []; for (var i = 0; i < dp + 1; i++) dgs.push(ri(r, 1, 9));
      var whole = dp === 1 ? dgs[0] : 0, fr = dgs.slice(1), PN = ['tenth', 'hundredth', 'thousandth'];
      var prs = fr.map(function (g, j) { return [g, PN[j]]; }); if (whole) prs.unshift([whole, 'one']);
      if (prs[0][0] === prs[prs.length - 1][0]) prs[0][0] = prs[0][0] % 9 + 1;
      var num = (whole ? prs[0][0] : 0) + '.' + prs.slice(whole ? 1 : 0).map(function (x) { return x[0]; }).join('');
      var said = function (arr) { var ps = arr.map(function (x) { return x[0] + ' ' + x[1] + (x[0] === 1 ? '' : 's'); }); return ps.length === 2 ? ps.join(' and ') : ps.slice(0, -1).join(', ') + ' and ' + ps[ps.length - 1]; };
      var swp = prs.map(function (x) { return x.slice(); }); var tmp = swp[0][0]; swp[0][0] = swp[swp.length - 1][0]; swp[swp.length - 1][0] = tmp;
      return { s: num + ' = ' + said(truth ? prs : swp), truth: truth, fact: num + ' = ' + said(prs) };
    }
    if (kind === 'pow') {
      var e = pick(r, t.es), op = pick(r, t.ops), sdp = op === '×' ? t.dp : t.dp - 1;
      u = ri(r, 11, 99) * 10 + ri(r, 1, 9); if (sdp === 0 && r() < 0.5) u = ri(r, 11, 99);
      var mv = function (ee, o) { var k2 = o === '×' ? sdp - ee : sdp + ee; return k2 >= 0 ? dd10(u, k2) : dd10(u * Math.pow(10, -k2), 0); };
      var xs = dd10(u, sdp), res = mv(e, op), shown = res;
      if (!truth) shown = r() < 0.5 ? mv(e, op === '×' ? '÷' : '×') : mv(e > 1 && r() < 0.5 ? e - 1 : e + 1, op);
      if (!truth && shown === res) return null;
      return { s: xs + ' ' + op + ' 10' + SUP10[e] + ' = ' + shown, truth: truth, fact: xs + ' ' + op + ' 10' + SUP10[e] + ' = ' + res, op: op, e: e };
    }
    if (kind === 'divdec') {
      var kk = pick(r, t.k), dv, q;
      if (kk === 'w') { dv = pick(r, [1, 2, 5]); var W = ri(r, 1, 9); q = W * 10 / dv; a = String(W); b = '0.' + dv; c = String(q); }
      else { dv = ri(r, 2, 9); q = ri(r, 2, 9); if ((dv * q) % 10 === 0) return null; a = dstr(dv * q, kk === 'h' ? 2 : 1); b = (kk === 'h' ? '0.0' : '0.') + dv; c = String(q); }
      var cw = truth ? c : (r() < 0.5 ? dstr(Number(c), 1).replace(/\.0$/, '') : String(Number(c) * 10));
      if (!truth && cw === c) return null;
      return { s: a + ' ÷ ' + b + ' = ' + cw, truth: truth, fact: a + ' ÷ ' + b + ' = ' + c, kk: kk };
    }
    // subdec
    if (sub === 0) {
      var facts = t.dp === 1 ? [['1 tenth', '10 hundredths', '100 hundredths'], ['1 one', '10 tenths', '100 tenths']] : [['1 hundredth', '10 thousandths', '100 thousandths'], ['1 tenth', '10 hundredths', '100 hundredths']];
      var f = pick(r, facts);
      return { s: f[0] + ' = ' + (truth ? f[1] : f[2]), truth: truth, fact: f[0] + ' = ' + f[1] };
    }
    var P10 = Math.pow(10, t.dp);
    for (var tr = 0; tr < 200; tr++) {
      var A = ri(r, 2 * P10, 9 * P10 + P10 - 1), B = ri(r, P10, A - P10);
      var ex = (A % 10) < (B % 10) || (t.dp === 2 && Math.floor(A / 10) % 10 < Math.floor(B / 10) % 10);
      if (!!ex !== !!t.ex || A % 10 === 0 && t.dp === 2) continue;
      var sfb = 0, pp = 1, aa = A, bb = B; while (aa > 0 || bb > 0) { sfb += Math.abs(aa % 10 - bb % 10) * pp; aa = Math.floor(aa / 10); bb = Math.floor(bb / 10); pp *= 10; }
      var good = A - B, show = truth ? good : (t.ex ? sfb : good + (r() < 0.5 ? 1 : -1));
      if (!truth && (show === good || show <= 0)) continue;
      return { s: dstr(A, t.dp) + ' − ' + dstr(B, t.dp) + ' = ' + dstr(show, t.dp), truth: truth, fact: dstr(A, t.dp) + ' − ' + dstr(B, t.dp) + ' = ' + dstr(good, t.dp) };
    }
    return null;
  }
  reg5('fractions_tfrows', {
    label: 'True or False for each one (fractions and decimals)', grades: ['G3', 'G4', 'G5'],
    tiers: function (P) { return TFR10[P.kind] || TFR10.dec; },
    defaultTier: function (P) { return P.kind === 'frac' ? 0 : 1; },
    pick: function (r, t, P) {
      var kind = TFR10[P.kind] ? P.kind : 'dec', n = P.rows === 2 ? 2 : 3;
      var subs = kind === 'frac' ? [0, 1, 2] : kind === 'dec' ? (P.mix === 'zp' ? [1, 2, 0] : P.mix === 'fz' ? [0, 1, 2] : [0, 1, 2]) : kind === 'subdec' ? [0, 1, 1] : [0, 0, 0];
      for (var tries = 0; tries < 300; tries++) {
        var ts = []; for (var i = 0; i < n; i++) ts.push(r() < 0.55);
        if (ts.every(function (x) { return x === ts[0]; })) continue;
        var rows = ts.map(function (x, i) { return tfRow10(kind, subs[i], r, t, x); });
        if (rows.some(function (x) { return !x; })) continue;
        if (rows.some(function (x, i) { return rows.some(function (y, j) { return j !== i && y.s === x.s; }); })) continue;
        var has = function (f) { return rows.some(f); }, all = function (f) { return rows.every(f); };
        if (kind === 'pow' && t.ops.length > 1 && !(has(function (x) { return x.op === '÷'; }) && has(function (x) { return x.op === '×'; }))) continue;
        if (kind === 'pow' && t.ops[0] === '÷' && !has(function (x) { return x.e === 3; })) continue;
        if (kind === 'divdec' && t.k.length > 1 && !(has(function (x) { return x.kk === t.k[0]; }) && has(function (x) { return x.kk === 'w'; }))) continue;
        if (kind === 'divdec' && !all(function (x) { return t.k.indexOf(x.kk) >= 0; })) continue;
        if (rows.some(function (x, i) { return x.truth !== ts[i]; })) { ts = rows.map(function (x) { return x.truth; }); if (ts.every(function (x) { return x === ts[0]; })) continue; }
        return { kind: kind, rows: rows };
      }
      throw new Error('fractions_tfrows');
    },
    build: function (v, P) {
      var q = P.q || 'each', prompt = q === 'tf' ? 'Circle True or False.' : q === 'circle' ? 'True or false? Circle.' : 'Circle True or False for each one.';
      var tf = v.rows.map(function (x) { return x.truth ? 'True' : 'False'; }), bad = v.rows.filter(function (x) { return !x.truth; });
      return { prompt: prompt, picture: '', ans: tf,
        choices: { style: 'rows', items: TF5.slice(), rows: v.rows.map(function (x) { return { text: x.s, right: x.truth ? 0 : 1, why: x.truth ? '' : 'The right fact: ' + x.fact + '.' }; }) },
        steps: [{ text: 'Check each sentence on its own.', change: v.rows.map(function (x) { return x.fact; }).join('; '), say: 'Work it out first. Then compare.' },
          { text: 'Circle True or False each time.', change: tf.join(', '), say: 'True if it matches. False if not.' }],
        mistake: bad.map(function (x) { return x.s + ' is false: ' + x.fact + '.'; }).join(' '), meta: { kind: v.kind } };
    }
  });
  demo10('fractions_tfrows', [{ label: 'G4, 1 tenth = 10 hundredths; subtract', params: { grade: 'G4', kind: 'subdec', tier: 1 }, values: { kind: 'subdec', rows: [{ s: '1 tenth = 10 hundredths', truth: true, fact: '1 tenth = 10 hundredths' }, { s: '4.6 − 1.9 = 3.3', truth: false, fact: '4.6 − 1.9 = 2.7' }, { s: '5.0 − 2.4 = 2.6', truth: true, fact: '5.0 − 2.4 = 2.6' }] }, src: 'G4 Subtract decimals with the same number of decimal places · You Do 5 (exact)' }]);
  demo10('fractions_which', [
    { label: 'G3, count in tenths: what comes next?', params: { grade: 'G3', kind: 'next', letters: 1, tier: 0 }, values: { w: 0, t: 8, h: -1, ord: [0, 1, 2] }, src: 'G3 Tenths on a number line · Prereq 0 (exact)' },
    { label: 'G5, the first common multiple of 4 and 6', params: { grade: 'G5', kind: 'lcm', tier: 1 }, values: { a: 4, b: 6, L: 12, items: [12, 24, 18, 10], ord: [3, 0, 2, 1] }, src: 'G5 Compare and order (denominator) · Prereq 1 (exact)' }]);
  demo10('fractions_morewhole', [{ label: 'G1, 3 quarters are shaded: how much is not?', params: { grade: 'G1', ask: 'notc', words: 1, letters: 1, tier: 2 }, values: { d: 4, k: 3, shape: 'pie', ctx: 1 }, src: 'G1 Recognise three quarters · You Do 6 (exact)' }]);
  // ======================================================================== END ROUND 10

  // The ladder (Easier / Harder) of these types follows their own tiers, which climb by idea: same denominators, then related,
  // then any; unit fractions, then the others; mixed numbers last. The size of the biggest number is no guide here: it put
  // 3 4/6 + [] = 8 5/6 before 5/7 + [] = 6/7 (audit, 22 Dec).
  [
    'addsub', 'as_division', 'bounds', 'circleall', 'circled', 'claim',
    'compare', 'decompose', 'div_unit', 'div_whole', 'equal_shape', 'equiv', 'exprows', 'family', 'frames', 'grid',
    'improper_to_mixed', 'intervals', 'inwholes', 'line_fill', 'make_whole', 'measorder', 'missing', 'mixed_to_improper',
    'morewhole', 'numline', 'numline_two', 'of_amount', 'order', 'parts', 'partwhole', 'scale', 'shade', 'shaded', 'shapepick',
    'simplify', 'story', 'story2', 'tfrows', 'three', 'times_fraction', 'times_whole', 'twoways', 'which', 'whole', 'wholeparts'
  ].forEach(function (t) { var d = DEFS['fractions_' + t] || DEFS[t]; if (d) d.ownOrder = 'all'; });

  Regen.fractions = { gcd: gcd, lcm: lcm, low: low, toMixed: toMixed, dstr: dstr, types: Object.keys(DEFS) };
  if (typeof module !== 'undefined' && module.exports) module.exports = { strand: 'fractions' };
})(typeof window !== 'undefined' ? window : this);
