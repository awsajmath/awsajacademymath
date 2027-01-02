/* Elementary Math: Regenerate engine, Counting and Place Value pilot.
 *
 * Standalone. The core has no DOM dependency: it returns plain objects and
 * SVG strings, so it runs the same in node and in the browser.
 *
 *   Regen.generate(type, params, level, seed) -> problem
 *     type   : one of Regen.TYPES (see Regen.list())
 *     params : { grade: 'PK'|'K'|'G1'..'G5', tier?, delta?, dir?, op?, power?, step?, place?, ... }
 *     level  : 'same' | 'easier' | 'harder'
 *     seed   : a version code ('v7') or a number
 *   Regen.build(type, params, values)   -> the lesson's own problem (Original)
 *   Regen.example(type, params, seed)   -> a worked twin with its steps
 *   Regen.practicePage(items, opts, seed) -> { problems, key, code }
 *
 * A problem is
 *   { type, grade, level, tier, code, prompt, story, frame, picture,
 *     answer, answerParts, answerDigits, boxes, steps[], key, meta }
 *   boxes[i] = { n: digit spaces, commas: [space index a comma follows],
 *                point: true for decimal circles, symbol: true for < > = }
 *   answerParts[i] = the digits (or symbol) that fill boxes[i].
 *   steps[i] = { text, change, say }; the last step fills the answer box.
 *
 * The same type, params, level and code always give the same problem and key.
 */
(function (root) {
  'use strict';

  // ------------------------------------------------------------ seeded RNG
  function fnv(str) {
    var h = 0x811c9dc5;
    for (var i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 0x01000193); }
    return h >>> 0;
  }
  function mulberry(a) {
    return function () {
      a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function stable(o) {
    if (o === null || typeof o !== 'object') return JSON.stringify(o);
    if (Array.isArray(o)) return '[' + o.map(stable).join(',') + ']';
    return '{' + Object.keys(o).sort().map(function (k) { return JSON.stringify(k) + ':' + stable(o[k]); }).join(',') + '}';
  }
  function parseCode(code) {
    if (typeof code === 'number') return code >>> 0;
    var m = /^\s*v?(\d+)\s*$/i.exec(String(code));
    if (!m) throw new Error('Version code must look like v7');
    return parseInt(m[1], 10) >>> 0;
  }
  function codeOf(seed) { return 'v' + parseCode(seed); }
  function makeRng(parts) { return mulberry(fnv(parts.join('|'))); }
  function ri(r, a, b) { return a + Math.floor(r() * (b - a + 1)); }
  function pick(r, arr) { return arr[Math.floor(r() * arr.length)]; }
  function shuffle(r, arr) {
    var a = arr.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }

  // ------------------------------------------------------------ numbers
  var GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  var GRADE_LABEL = { PK: 'PK4', K: 'KG', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' };
  function gi(g) { var i = GRADES.indexOf(g); if (i < 0) throw new Error('Unknown grade ' + g); return i; }
  function fmt(n) {
    var s = String(n), neg = s[0] === '-'; if (neg) s = s.slice(1);
    var parts = s.split('.'), w = parts[0], out = '';
    if (w.length > 3) { while (w.length > 3) { out = ',' + w.slice(-3) + out; w = w.slice(0, -3); } out = w + out; } else out = w;
    return (neg ? '-' : '') + out + (parts.length > 1 ? '.' + parts[1] : '');
  }
  function nd(n) { return String(Math.floor(Math.abs(n))).length; }
  function digitAt(n, k) { return Math.floor(n / Math.pow(10, k)) % 10; }
  var PLACE = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands', 'millions'];
  var PLACE1 = ['one', 'ten', 'hundred', 'thousand', 'ten thousand', 'hundred thousand', 'million'];
  var PLACE_SHORT = ['O', 'T', 'H', 'Th', 'TTh', 'HTh', 'M'];
  var PV_COLOR = ['#e04a3a', '#f2b705', '#3f9b3a', '#2f6fbd', '#8e44ad', '#d35400', '#16a085'];
  var BLOCK = { one: '#d62828', ten: '#f2c300', hundred: '#8cc63f' };
  function unitWord(k, count) { return count === 1 ? PLACE1[k] : PLACE[k]; }
  function randD(r, D) { return D === 1 ? ri(r, 1, 9) : ri(r, Math.pow(10, D - 1), Math.pow(10, D) - 1); }

  var ONES = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve',
    'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
  var TENS = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
  function words3(n) {
    var h = Math.floor(n / 100), rest = n % 100, out = [];
    if (h) out.push(ONES[h] + ' hundred');
    if (rest) out.push(rest < 20 ? ONES[rest] : TENS[Math.floor(rest / 10)] + (rest % 10 ? '-' + ONES[rest % 10] : ''));
    return out.join(' ');
  }
  function words(n) {
    if (n === 0) return 'zero';
    var groups = [[1000000, 'million'], [1000, 'thousand'], [1, '']], out = [];
    groups.forEach(function (g) {
      var q = Math.floor(n / g[0]) % 1000;
      if (q) out.push(words3(q) + (g[1] ? ' ' + g[1] : ''));
    });
    return out.join(', ');
  }

  // ------------------------------------------------------------ boxes
  // A number answer -> one joined box: digit spaces, commas and decimal circles.
  function numBox(str) {
    str = String(str);
    var commas = [], point = false, pointAt = -1, digits = '';
    for (var i = 0; i < str.length; i++) {
      var c = str[i];
      if (c === ',') commas.push(digits.length - 1);
      else if (c === '.') { point = true; pointAt = digits.length - 1; }
      else digits += c;
    }
    var b = { n: digits.length, commas: commas };
    if (point) { b.point = true; b.pointAt = pointAt; }
    return { box: b, fill: digits };
  }
  function answerFrom(list, join) {
    var boxes = [], parts = [];
    list.forEach(function (s) {
      if (s === '<' || s === '>' || s === '=') { boxes.push({ n: 1, commas: [], symbol: true }); parts.push(s); return; }
      var nb = numBox(s); boxes.push(nb.box); parts.push(nb.fill);
    });
    return { boxes: boxes, answerParts: parts, answerDigits: boxes.map(function (b) { return b.n; }), answer: list.join(join || ', ') };
  }

  // ------------------------------------------------------------ pictures (SVG strings)
  function svgWrap(w, h, body, label) {
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + w + ' ' + h + '" width="' + w + '" height="' + h +
      '" role="img" aria-label="' + (label || '') + '">' + body + '</svg>';
  }
  function flat(x, y, c) {
    var s = '<rect x="' + x + '" y="' + y + '" width="' + 10 * c + '" height="' + 10 * c + '" fill="' + BLOCK.hundred + '" stroke="#3d6b12" stroke-width="1.5"/>';
    for (var i = 1; i < 10; i++) {
      s += '<line x1="' + (x + i * c) + '" y1="' + y + '" x2="' + (x + i * c) + '" y2="' + (y + 10 * c) + '" stroke="#5c8f22" stroke-width=".7"/>';
      s += '<line x1="' + x + '" y1="' + (y + i * c) + '" x2="' + (x + 10 * c) + '" y2="' + (y + i * c) + '" stroke="#5c8f22" stroke-width=".7"/>';
    }
    return s;
  }
  function rod(x, y, c) {
    var s = '<rect x="' + x + '" y="' + y + '" width="' + c + '" height="' + 10 * c + '" fill="' + BLOCK.ten + '" stroke="#9a7a00" stroke-width="1.5"/>';
    for (var i = 1; i < 10; i++) s += '<line x1="' + x + '" y1="' + (y + i * c) + '" x2="' + (x + c) + '" y2="' + (y + i * c) + '" stroke="#b89200" stroke-width=".7"/>';
    return s;
  }
  function cube(x, y, c) {
    return '<rect x="' + x + '" y="' + y + '" width="' + c + '" height="' + c + '" fill="' + BLOCK.one + '" stroke="#7a1010" stroke-width="1.5"/>';
  }
  // Base-ten blocks for 0..999: flats, then rods, then cubes (2 rows of up to 5).
  function blocks(n, opts) {
    opts = opts || {};
    var h = Math.floor(n / 100), t = Math.floor(n / 10) % 10, o = n % 10;
    // ones only (no flat or rod sets the height): bigger cubes, and the picture only as tall as its rows of cubes
    var onesOnly = !h && !t && o && !opts.c, c = opts.c || (onesOnly ? 22 : 11);
    var x = 0, body = '', H = onesOnly ? Math.ceil(o / 5) * (c + 3) - 3 : 10 * c, gap = c * 0.9;
    // one row of flats, rods and cubes; a row too wide for a practice page (about 480 wide, Tim's squashed flats) puts the
    // flats in a grid (3 across) with the rods and cubes under them, so the picture prints full size
    var one = h * (10 * c + gap) + t * c * 1.55 + (t ? gap * 0.6 : 0) + Math.min(o, 5) * (c + 3);
    if (!opts.row && h >= 2 && one > 480) {
      var cols = Math.min(h, 3), rows = Math.ceil(h / cols), S = 10 * c, y0 = rows * (S + gap), W0 = cols * (S + gap) - gap;
      for (var f = 0; f < h; f++) body += flat((f % cols) * (S + gap), Math.floor(f / cols) * (S + gap), c);
      for (f = 0; f < t; f++) { body += rod(x, y0, c); x += c * 1.55; }
      if (t) x += gap * 0.6;
      for (f = 0; f < o; f++) body += cube(x + (f % 5) * (c + 3), y0 + S - c - Math.floor(f / 5) * (c + 3), c);
      if (o) x += Math.min(o, 5) * (c + 3);
      var low = t || o, wx = o ? x - 3 : t ? x - c * 0.55 - gap * 0.6 : 0;
      return svgWrap(Math.max(wx, W0) + 2, (low ? y0 + S : y0 - gap) + 2, '<g transform="translate(1,1)">' + body + '</g>', 'base ten blocks');
    }
    for (var i = 0; i < h; i++) { body += flat(x, 0, c); x += 10 * c + gap; }
    for (i = 0; i < t; i++) { body += rod(x, 0, c); x += c + c * 0.55; }
    if (t) x += gap * 0.6;
    for (i = 0; i < o; i++) {
      var col = i % 5, row = Math.floor(i / 5);
      body += cube(x + col * (c + 3), H - c - row * (c + 3), c);
    }
    if (o) x += Math.min(o, 5) * (c + 3);
    // the right edge is the last block drawn (no spacing after it)
    var w = Math.max(o ? x - 3 : t ? x - c * 0.55 - gap * 0.6 : h ? x - gap : x, c) + 2;
    return svgWrap(w, H + 2, '<g transform="translate(1,1)">' + body + '</g>', 'base ten blocks');
  }
  // Place value counters in a chart, for numbers with 4 or more digits.
  function counters(n, D) {
    var cw = 74, ch = 132, r = 10, body = '';
    for (var k = D - 1; k >= 0; k--) {
      var x = (D - 1 - k) * cw, d = digitAt(n, k);
      body += '<rect x="' + x + '" y="0" width="' + cw + '" height="' + ch + '" fill="#fff" stroke="#555" stroke-width="1.5"/>';
      body += '<rect x="' + x + '" y="0" width="' + cw + '" height="26" fill="' + PV_COLOR[k] + '" stroke="#555" stroke-width="1.5"/>';
      body += '<text x="' + (x + cw / 2) + '" y="18" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">' + PLACE_SHORT[k] + '</text>';
      for (var i = 0; i < d; i++) {
        var cx = x + 14 + (i % 3) * 23, cy = 44 + Math.floor(i / 3) * 30;
        body += '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="' + PV_COLOR[k] + '" stroke="#222" stroke-width="1.3"/>';
      }
    }
    return svgWrap(D * cw + 2, ch + 2, '<g transform="translate(1,1)">' + body + '</g>', 'place value counters');
  }
  function numPicture(n) { return n <= 999 ? blocks(n) : counters(n, nd(n)); }
  // the common mistake for x / ÷ 10, 100, 1,000: never the right answer (4 x 10 = 40 is "write a 0", so for whole numbers
  // the mistake is moving the wrong number of places; for decimals it is writing a 0 on the end without moving the digits)
  function timesMistake(v, op, p, left) {
    var a = Number(v.a), dec = /\./.test(String(v.a));
    if (!left) return fmtDec(v.a) + ' = the digits did not move ' + p + (p > 1 ? ' places.' : ' place.');
    if (dec) return fmtDec(v.a) + '0 = wrote a 0 on the end; the digits did not move.';
    return p > 1 ? fmt(a * 10) + ' = moved 1 place, not ' + p + '.' : fmt(a * 100) + ' = moved 2 places, not 1.';
  }
  // "places swapped": two different digits of n change places (the first pair from the right that makes a real number)
  function swapMistake(n) {
    var s = String(n).split('');
    for (var i = s.length - 1; i > 0; i--) {
      if (s[i] === s[i - 1] || (i - 1 === 0 && s[i] === '0')) continue;
      var t = s.slice(); t[i] = s[i - 1]; t[i - 1] = s[i];
      return fmt(Number(t.join(''))) + ' = places swapped.';
    }
    // 11, 222: every digit the same; the mistake is counting each block as 1
    if (s.length > 1 && s.indexOf('0') < 0) return s.length * s[0] + ' = counted each ten as 1' + (s.length > 2 ? ', and each hundred as 1.' : '.');
    // 100, 3,000: no two digits to swap; the mistake is leaving out a 0 that holds a place
    return s.length > 1 ? fmt(Number(s.slice(0, -1).join(''))) + ' = left out a 0 that holds a place.' : '';
  }

  var OBJECTS = {
    counters: function (x, y, s) { return '<circle cx="' + x + '" cy="' + y + '" r="' + s * 0.42 + '" fill="#e04a3a" stroke="#222" stroke-width="1.5"/>'; },
    cubes: function (x, y, s) { var a = s * 0.78; return '<rect x="' + (x - a / 2) + '" y="' + (y - a / 2) + '" width="' + a + '" height="' + a + '" fill="#2f6fbd" stroke="#222" stroke-width="1.5"/>'; },
    stars: function (x, y, s) {
      var p = [], R = s * 0.48, rr = R * 0.45;
      for (var i = 0; i < 10; i++) { var a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? rr : R; p.push((x + q * Math.cos(a)).toFixed(1) + ',' + (y + q * Math.sin(a)).toFixed(1)); }
      return '<polygon points="' + p.join(' ') + '" fill="#f2b705" stroke="#222" stroke-width="1.3"/>';
    },
    balls: function (x, y, s) {
      var R = s * 0.42;
      return '<circle cx="' + x + '" cy="' + y + '" r="' + R + '" fill="#3f9b3a" stroke="#222" stroke-width="1.5"/>' +
        '<path d="M' + (x - R) + ' ' + y + ' Q' + x + ' ' + (y - R * 0.6) + ' ' + (x + R) + ' ' + y + '" fill="none" stroke="#fff" stroke-width="1.6"/>';
    }
  };
  // Counting objects drawn with the lessons' own picture code (Tim, 4 Dec): lessons/regen/pictures/objects.js,
  // built by lessons/regen/pictures/build_pictures.js and checked by eye (handoff/regen-engine/pictures-sheet.png).
  // In the browser, load pictures/objects.js before regen.js. The list order is fixed (the seed picks from it).
  var LESSON_OBJECTS = ['apple', 'orange', 'banana', 'strawberry', 'date', 'cookie', 'sweet', 'fish', 'frog', 'duck', 'chick', 'bird',
    'camel', 'sheep', 'cow', 'shell', 'car', 'ball', 'balloon', 'star', 'flower', 'pencil', 'crayon', 'beanbag', 'cube', 'counter'];
  var LO = null;
  function lessonObjects() {
    if (LO) return LO;
    LO = root && root.RegenObjects;
    if (!LO && typeof require === 'function') { try { LO = require('./pictures/objects.js'); } catch (e) { LO = null; } }
    if (!LO) throw new Error('Load lessons/regen/pictures/objects.js before regen.js');
    return LO;
  }
  // the noun for a kind: objNoun('fish', 2) = 'fish', objNoun('apple', 1) = 'apple'
  function objNoun(kind, n) {
    if (OBJECTS[kind]) return n === 1 ? kind.replace(/s$/, '') : kind;
    var o = lessonObjects()[kind];
    return n === 1 ? o.one : o.many;
  }
  // one object centered at (x, y), about 0.86 s across; lesson objects carry data-obj="kind" (counted by the checker).
  // room: how tall a thin object (pencil, crayon) may be, as a share of s, where the layout has space (scatter, rows).
  function drawObj(kind, x, y, s, room) {
    if (OBJECTS[kind]) return OBJECTS[kind](x, y, s);
    var o = lessonObjects()[kind];
    if (!o) throw new Error('No picture for ' + kind);
    var b = o.box, thin = b[3] > 2 * b[2], k = s * (thin && room ? room : 0.86) / Math.max(b[2], b[3]), cx = b[0] + b[2] / 2, cy = b[1] + b[3] / 2;
    return '<g data-obj="' + kind + '" transform="translate(' + (x - cx * k).toFixed(2) + ' ' + (y - cy * k).toFixed(2) + ') scale(' + k.toFixed(4) + ')">' + o.body + '</g>';
  }
  function tenFrames(n, obj, s) {
    s = s || 40; var frames = Math.max(1, Math.ceil(n / 10)), body = '', fw = 5 * s, gap = 16;
    for (var f = 0; f < frames; f++) {
      var y0 = f * (2 * s + gap);
      for (var i = 0; i < 10; i++) {
        var cx = (i % 5) * s, cy = y0 + Math.floor(i / 5) * s;
        body += '<rect x="' + cx + '" y="' + cy + '" width="' + s + '" height="' + s + '" fill="#fff" stroke="#333" stroke-width="2"/>';
        if (f * 10 + i < n) body += drawObj(obj, cx + s / 2, cy + s / 2, s);
      }
    }
    return svgWrap(fw + 4, frames * 2 * s + (frames - 1) * gap + 4, '<g transform="translate(2,2)">' + body + '</g>', 'ten frame');
  }
  function rowsOf(n, obj, per, s) {
    s = s || 34; var body = '', rows = Math.ceil(n / per);
    for (var i = 0; i < n; i++) body += drawObj(obj, (i % per) * s + s / 2 + Math.floor((i % per) / 5) * 10, Math.floor(i / per) * (s + 6) + s / 2, s, 1);
    return svgWrap(per * s + (per > 5 ? 10 * Math.floor((per - 1) / 5) : 0) + 2, rows * (s + 6), body, 'objects in rows');
  }
  function scatter(r, n, obj, s) {
    s = s || 40; var cols = n > 12 ? 6 : 5, rows = Math.ceil((n + 3) / cols), cells = [];
    for (var i = 0; i < cols * rows; i++) cells.push(i);
    cells = shuffle(r, cells).slice(0, n);
    var body = '', pad = s * 0.2, ext = objExtent(obj, s, 1.05), m = 3, x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    var at = cells.map(function (c) {
      var x = (c % cols) * (s + pad * 2) + s / 2 + pad + (r() - 0.5) * pad * 1.6;
      var y = Math.floor(c / cols) * (s + pad * 2) + s / 2 + pad + (r() - 0.5) * pad * 1.6;
      x0 = Math.min(x0, x - ext[0] / 2); x1 = Math.max(x1, x + ext[0] / 2); y0 = Math.min(y0, y - ext[1] / 2); y1 = Math.max(y1, y + ext[1] / 2);
      return [x, y];
    });
    // the picture is trimmed to the objects (the grid's empty edge rows and columns go), with a small margin for the outlines
    at.forEach(function (q) { body += drawObj(obj, +(q[0] - x0 + m).toFixed(2), +(q[1] - y0 + m).toFixed(2), s, 1.05); });
    return svgWrap(Math.ceil(x1 - x0 + 2 * m), Math.ceil(y1 - y0 + 2 * m), body, 'objects');
  }
  // the width and height drawObj gives an object (its box, without the outline's half width)
  function objExtent(kind, s, room) {
    if (OBJECTS[kind]) return [s * 0.96, s * 0.96];
    var b = lessonObjects()[kind].box, thin = b[3] > 2 * b[2], k = s * (thin && room ? room : 0.86) / Math.max(b[2], b[3]);
    return [b[2] * k, b[3] * k];
  }
  // Number line: ticks, labels only where given, a down arrow on one tick.
  function numberLine(start, step, count, labels, arrowAt) {
    // room at each end for half the widest end label (Andika bold: about 0.62 em a digit, 0.32 em a comma),
    // so 100,000 to 10,000,000 stay inside the picture; the labels shrink only if the end room passes 86
    var W = 620, y = 74, body = '', FS = 30, ends = [0, count].filter(function (i) { return labels.indexOf(i) >= 0; });
    var inkW = function (str, fs) { var w = 0; for (var j = 0; j < str.length; j++) w += str[j] === ',' ? 0.32 : 0.62; return w * fs; };
    var room = function (fs) { return Math.max.apply(null, [56].concat(ends.map(function (i) { return inkW(fmt(start + i * step), fs) / 2 + 6; }))); };
    while (FS > 22 && room(FS) > 86) FS--;
    var L = Math.ceil(room(FS)), R = W - L, u = (R - L) / count;
    body += '<line x1="' + (L - 14) + '" y1="' + y + '" x2="' + (R + 14) + '" y2="' + y + '" stroke="#222" stroke-width="2.5"/>';
    for (var i = 0; i <= count; i++) {
      var x = L + i * u, big = labels.indexOf(i) >= 0;
      body += '<line x1="' + x + '" y1="' + (y - (big ? 12 : 8)) + '" x2="' + x + '" y2="' + (y + (big ? 12 : 8)) + '" stroke="#222" stroke-width="' + (big ? 2.5 : 1.8) + '"/>';
      if (big) body += '<text x="' + x + '" y="' + (y + 44) + '" text-anchor="middle" font-size="' + FS + '" font-weight="700" font-family="Andika,sans-serif">' + fmt(start + i * step) + '</text>';
    }
    if (arrowAt != null) {
      var ax = L + arrowAt * u;
      // the shaft ends exactly where the arrowhead's base starts
      body += '<line x1="' + ax + '" y1="8" x2="' + ax + '" y2="' + (y - 30) + '" stroke="#1F4E8C" stroke-width="5"/>' +
        '<polygon points="' + (ax - 12) + ',' + (y - 30) + ' ' + (ax + 12) + ',' + (y - 30) + ' ' + ax + ',' + (y - 14) + '" fill="#1F4E8C"/>';
    }
    return svgWrap(W, 128, body, 'number line');
  }
  // Rounding number line, drawn like the rounding lessons (lessons/_kit/defs/_g3_rounding.py rline):
  // the multiple before to the next multiple in 10 equal jumps, halfway as a tall red mark with its
  // number and the word "halfway", the number to round in a box with an orange arrow and a dot on the line.
  // The two end labels are the two candidates (the answer is one of them, as in the lessons), so they
  // carry data-cand="1": leaks() takes them out of the leak check for this picture only (leak: 'ends').
  var ROUND_ORANGE = '#e07b00', ROUND_RED = '#c0392b';
  function textW(s, fs) { var w = 0; for (var i = 0; i < s.length; i++) w += s[i] === ',' ? 0.3 : 0.58; return w * fs; }
  function roundLine(lo, hi, n) {
    // narrow and tall enough to show big in a card; the labels shrink only when long numbers would touch
    var W = 400, y = 120, FS = 32, BFS = 30, half = (lo + hi) / 2, F = ' font-family="Andika,sans-serif"', m, L, R;
    for (; FS > 18; FS--) {
      var we = Math.max(textW(fmt(lo), FS), textW(fmt(hi), FS));
      m = Math.max(44, we / 2 + 8); L = m; R = W - m;
      // (a clear space between the labels: about two thirds of a digit, so 865,300 865,350 865,400 never run together)
      if ((R - L) / 2 >= (we + textW(fmt(half), FS)) / 2 + 0.65 * FS) break;
    }
    var X = function (v) { return +(L + (v - lo) / (hi - lo) * (R - L)).toFixed(2); };
    var body = '<line x1="' + (L - 16) + '" y1="' + y + '" x2="' + (R + 16) + '" y2="' + y + '" stroke="#222" stroke-width="3"/>';
    for (var i = 0; i <= 10; i++) {
      if (i === 5) continue;
      var x = X(lo + i * (hi - lo) / 10), big = i === 0 || i === 10, hh = big ? 18 : 11;
      body += '<line x1="' + x + '" y1="' + (y - hh) + '" x2="' + x + '" y2="' + (y + hh) + '" stroke="#222" stroke-width="' + (big ? 3 : 2.2) + '"/>';
    }
    var hx = X(half);
    body += '<line x1="' + hx + '" y1="' + (y - 26) + '" x2="' + hx + '" y2="' + (y + 26) + '" stroke="' + ROUND_RED + '" stroke-width="4" data-half="1"/>';
    [lo, hi].forEach(function (v) {
      body += '<text x="' + X(v) + '" y="' + (y + 56) + '" text-anchor="middle" font-size="' + FS + '" font-weight="700" fill="#111"' + F + ' data-cand="1">' + fmt(v) + '</text>';
    });
    body += '<text x="' + hx + '" y="' + (y + 56) + '" text-anchor="middle" font-size="' + FS + '" font-weight="700" fill="' + ROUND_RED + '"' + F + ' data-half="1">' + fmt(half) + '</text>';
    body += '<text x="' + hx + '" y="' + (y + 90) + '" text-anchor="middle" font-size="24" font-weight="700" fill="' + ROUND_RED + '"' + F + '>halfway</text>';
    // the number: a box above the line, an arrow down to it and a dot on the line
    var ax = X(n), bw = Math.ceil(textW(fmt(n), BFS) + 28), bx = +Math.min(Math.max(ax, bw / 2 + 2), W - bw / 2 - 2).toFixed(2);
    body += '<rect x="' + +(bx - bw / 2).toFixed(2) + '" y="4" width="' + bw + '" height="44" rx="6" fill="#fff" stroke="#555" stroke-width="2"/>' +
      '<text x="' + bx + '" y="37" text-anchor="middle" font-size="' + BFS + '" font-weight="700" fill="#111"' + F + ' data-n="1">' + fmt(n) + '</text>';
    // the shaft ends exactly where the arrowhead's base starts; the tip stops just above the tallest mark
    body += '<line x1="' + ax + '" y1="48" x2="' + ax + '" y2="' + (y - 44) + '" stroke="' + ROUND_ORANGE + '" stroke-width="3.6" data-arrow="1"/>' +
      '<polygon points="' + +(ax - 9).toFixed(2) + ',' + (y - 44) + ' ' + +(ax + 9).toFixed(2) + ',' + (y - 44) + ' ' + ax + ',' + (y - 30) + '" fill="' + ROUND_ORANGE + '"/>' +
      '<circle cx="' + ax + '" cy="' + y + '" r="7" fill="' + ROUND_ORANGE + '" stroke="#fff" stroke-width="1.5"/>';
    return svgWrap(W, y + 100, body, 'rounding number line');
  }
  // Place value chart with hops (variant 1b): the leading digit hops p places.
  // the arrowhead of a jump drawn M x1 y1 Q cx cy x2 y2, sw wide: its tip `over` past the end of the curve, pointing the way the
  // curve comes in (the same head as lessons/_kit/jump_heads.py)
  function jumpHead(x1, y1, cx, cy, x2, y2, sw, over) {
    var L = Math.min(Math.max(Math.min(4.2 * sw, 9 + 2.2 * sw), 9), Math.max(Math.abs(x2 - x1) * .45, 5)), t = 1, dx = 0, dy = 0, d = 0;
    while (t > .02 && d < L) { t -= .02; var u = 1 - t; dx = x2 - (u * u * x1 + 2 * t * u * cx + t * t * x2); dy = y2 - (u * u * y1 + 2 * t * u * cy + t * t * y2); d = Math.sqrt(dx * dx + dy * dy); }
    dx /= d || 1; dy /= d || 1; var x = x2 + dx * over, y = y2 + dy * over, p = function (k) { return (x - dx * L + dy * L * k).toFixed(1) + ',' + (y - dy * L - dx * L * k).toFixed(1); };
    return x.toFixed(1) + ',' + y.toFixed(1) + ' ' + p(.5) + ' ' + p(-.5);
  }
  function hopsChart(numStr, p, dir, cols) {
    // cols: array of place indexes, high to low; place -1 = tenths, -2 = hundredths, -3 = thousandths
    // place 7 (ten millions, TM) is only in this chart: G5 reaches 10,000,000 here (10,000 × 1,000)
    var cw = 64, top = 64, body = '', W = cols.length * cw, names = { '-1': 't', '-2': 'h', '-3': 'th' };
    var SHORT = PLACE_SHORT.concat(['TM']), COLOR = PV_COLOR.concat(['#7a4a1e']);
    var digs = placeDigits(numStr);
    cols.forEach(function (k, i) {
      var x = i * cw, col = k >= 0 ? COLOR[k] : ['#e86fa6', '#7d5ba6', '#2e9fb0'][-k - 1];
      body += '<rect x="' + x + '" y="' + top + '" width="' + cw + '" height="30" fill="' + col + '" stroke="#555" stroke-width="1.5"/>';
      body += '<text x="' + (x + cw / 2) + '" y="' + (top + 21) + '" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">' + (k >= 0 ? SHORT[k] : names[k]) + '</text>';
      body += '<rect x="' + x + '" y="' + (top + 30) + '" width="' + cw + '" height="48" fill="#fff" stroke="#555" stroke-width="1.5"/>';
      if (digs[k] != null) body += '<text x="' + (x + cw / 2) + '" y="' + (top + 64) + '" text-anchor="middle" font-size="28" font-weight="700" font-family="Andika,sans-serif">' + digs[k] + '</text>';
    });
    // the decimal point, on the line between ones and tenths: drawn after the cells, so no cell covers half of it
    if (cols.indexOf(-1) >= 0) body += '<circle cx="' + cols.indexOf(-1) * cw + '" cy="' + (top + 66) + '" r="4.5" fill="#111"/>';
    var lead = Math.max.apply(null, Object.keys(digs).map(Number));
    var i0 = cols.indexOf(lead), sgn = dir === 'left' ? -1 : 1, gap = 6;
    for (var h = 0; h < p; h++) {
      var x1 = (i0 + sgn * h) * cw + cw / 2 + sgn * gap, x2 = (i0 + sgn * (h + 1)) * cw + cw / 2 - sgn * (gap + 9);
      var mx = (x1 + x2) / 2, yb = top - 4;
      body += '<path d="M' + x1 + ' ' + yb + ' Q' + mx + ' ' + (yb - 46) + ' ' + x2 + ' ' + (yb - 4) + '" fill="none" stroke="#C45500" stroke-width="2.6"/>';
      // head: its base sits on the arc end; the tip points down toward the column, short of the next arc
      body += '<polygon points="' + jumpHead(x1, yb, mx, yb - 46, x2, yb - 4, 2.6, 8) + '" fill="#C45500"/>';
      body += '<text x="' + mx + '" y="' + (yb - 30) + '" text-anchor="middle" font-size="14" font-weight="700" fill="#C45500">' + (dir === 'left' ? '×10' : '÷10') + '</text>';
    }
    return svgWrap(W + 2, top + 80, '<g transform="translate(1,0)">' + body + '</g>', 'place value chart with hops');
  }
  function placeDigits(numStr) {
    var s = String(numStr).replace(/,/g, ''), parts = s.split('.'), out = {};
    var w = parts[0];
    for (var i = 0; i < w.length; i++) out[w.length - 1 - i] = w[i];
    if (parts[1]) for (i = 0; i < parts[1].length; i++) out[-(i + 1)] = parts[1][i];
    return out;
  }
  function pvChart(n) {
    var D = nd(n), cw = 66, body = '';
    for (var k = D - 1; k >= 0; k--) {
      var x = (D - 1 - k) * cw;
      body += '<rect x="' + x + '" y="0" width="' + cw + '" height="30" fill="' + PV_COLOR[k] + '" stroke="#555" stroke-width="1.5"/>' +
        '<text x="' + (x + cw / 2) + '" y="21" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">' + PLACE_SHORT[k] + '</text>' +
        '<rect x="' + x + '" y="30" width="' + cw + '" height="50" fill="#fff" stroke="#555" stroke-width="1.5"/>' +
        '<text x="' + (x + cw / 2) + '" y="66" text-anchor="middle" font-size="30" font-weight="700" font-family="Andika,sans-serif">' + digitAt(n, k) + '</text>';
    }
    return svgWrap(D * cw + 2, 82, '<g transform="translate(1,1)">' + body + '</g>', 'place value chart');
  }
  function track(cells) {
    // each cell is wide enough for its widest number at font size 24 (Andika bold: about 0.62 em a digit, 0.32 em
    // a comma, plus 7 a side), never under 74; everything sits 1.5 in from the left so the first outline is whole
    var cw = 74, body = '', o = 1.5;
    cells.forEach(function (c) {
      if (c == null) return;
      var t = fmt(c), w = 0;
      for (var j = 0; j < t.length; j++) w += t[j] === ',' ? 0.32 : 0.62;
      cw = Math.max(cw, Math.ceil(w * 24 + 14));
    });
    // a track too wide for a practice page (about 600) goes on 2 rows, read left to right, then the next row
    var per = cells.length * (cw + 8) > 600 ? Math.ceil(cells.length / 2) : cells.length, rows = Math.ceil(cells.length / per);
    cells.forEach(function (c, i) {
      var x = o + (i % per) * (cw + 8), y = 2 + Math.floor(i / per) * 70;
      body += '<rect x="' + x + '" y="' + y + '" width="' + cw + '" height="60" rx="4" fill="#fff" stroke="#222" stroke-width="' + (c == null ? 2 : 2.5) + '"' + (c == null ? ' stroke-dasharray="6 5"' : '') + '/>';
      body += '<text x="' + (x + cw / 2) + '" y="' + (y + 40) + '" text-anchor="middle" font-size="' + (c == null ? 26 : 24) + '" font-weight="700" fill="' + (c == null ? '#1F4E8C' : '#111') + '" font-family="Andika,sans-serif">' + (c == null ? '?' : fmt(c)) + '</text>';
    });
    return svgWrap(per * (cw + 8) - 8 + 2 * o, 66 + (rows - 1) * 70, body, 'number track');
  }

  // ------------------------------------------------------------ context lines (checked lists)
  var NAMES = ['Omar', 'Noor', 'Mariam', 'Ali', 'Fatima', 'Hamad', 'Aisha', 'Yousef', 'Sara', 'Khalid', 'Maha', 'Saad'];
  function storyName(r) { return pick(r, NAMES); }
  // The find-the-mistake character (Tim, 18 Dec: no more "Tiny"; a local first name). The same 36 names, in the same
  // order, as lessons/_kit/tiny_names.py (boy, girl, boy, girl ...). The types still write "Tiny" in their text as a
  // placeholder; mistakeName() picks the problem's name from its own numbers (no draw from the problem's random
  // numbers, so every number and version code stays the same) and nameMistakes() writes it all through the problem
  // (story, question, steps, key). Option A: set MISTAKE_FIXED = 'Hamad' (any name) for one fixed name everywhere.
  var MISTAKE_NAMES = ['Ahmed', 'Amal', 'Badr', 'Amna', 'Bilal', 'Asma', 'Dawood', 'Dalal', 'Dhiyab', 'Dana', 'Faisal', 'Ebtisam',
    'Hamad', 'Eman', 'Jaber', 'Esraa', 'Jassim', 'Fatima', 'Laith', 'Joud', 'Luay', 'Khadija', 'Majid', 'Khawla', 'Nasser', 'Lulwa',
    'Rashid', 'Maha', 'Saad', 'Nouf', 'Talal', 'Rania', 'Tamim', 'Reem', 'Tariq', 'Wafa'];
  var MISTAKE_FIXED = null;
  function mistakeName(seedText, text) {
    if (MISTAKE_FIXED) return MISTAKE_FIXED;
    var i = fnv(String(seedText)) % MISTAKE_NAMES.length;
    for (var k = 0; k < MISTAKE_NAMES.length; k++) {
      var n = MISTAKE_NAMES[(i + k) % MISTAKE_NAMES.length];
      if (!text || !new RegExp('\\b' + n + '\\b').test(text)) return n;   // never a name the problem already uses
    }
    return MISTAKE_NAMES[i];
  }
  function mapStrings(o, fn) {
    if (typeof o === 'string') return fn(o);
    if (Array.isArray(o)) return o.map(function (x) { return mapStrings(x, fn); });
    if (o && typeof o === 'object') { var c = {}; Object.keys(o).forEach(function (k) { c[k] = mapStrings(o[k], fn); }); return c; }
    return o;
  }
  // the key's small words (22 Dec audit): "1 tenths" is "1 tenth", "There are 1" is "There is 1", "10:35 a.m.." has one point
  function tidyWords(core) {
    function fix(s) {
      return s.replace(/(^|[^\d.,\/])1 (one|tenth|hundredth|thousandth|jump|small mark)s\b(?! (?:place|digit|column|box))/g, '$1' + '1 $2')
        .replace(/\bThere are 1(?=\.(?!\d)| now\b)/g, 'There is 1').replace(/\bThere are 1 ([a-z]+)s\b/g, 'There is 1 $1').replace(/\b([ap]\.m)\.\.(?!\.)/g, '$1.');
    }
    var o = Object.assign({}, core);
    if (core.steps) o.steps = mapStrings(core.steps, fix);
    if (core.mistake) o.mistake = fix(core.mistake);
    return o;
  }
  function nameMistakes(type, core, values) {
    var all = JSON.stringify(core);
    if (!/\bTiny\b/.test(all)) return core;
    var name = mistakeName(type + '|' + stable(values), all.replace(/\bTiny\b/g, ''));
    return mapStrings(core, function (s) { return s.replace(/\bTiny\b/g, name); });
  }

  // ------------------------------------------------------------ problem types
  var T = {};

  // ---- 1. count objects
  T.count = {
    label: 'Count objects', grades: ['PK', 'K', 'G1'],
    defaults: { PK: 1, K: 3, G1: 6 },
    tiers: function () {
      return [
        { lo: 1, hi: 3, show: 'frame', simple: 1 }, { lo: 4, hi: 5, show: 'frame', simple: 1 }, { lo: 6, hi: 10, show: 'frame', simple: 1 },
        { lo: 6, hi: 10, show: 'scatter' }, { lo: 11, hi: 20, show: 'frame', simple: 1 }, { lo: 11, hi: 20, show: 'scatter' },
        { lo: 21, hi: 50, show: 'rows', simple: 1 }, { lo: 51, hi: 99, show: 'rows' }];
    },
    pick: function (r, t) { return { n: ri(r, t.lo, t.hi), obj: pick(r, LESSON_OBJECTS), show: t.show, layout: Math.floor(r() * 1e9) }; },
    build: function (v, P) {
      var r = mulberry(v.layout || 1), pic;
      if (v.show === 'frame') pic = tenFrames(v.n, v.obj);
      else if (v.show === 'scatter') pic = scatter(r, v.n, v.obj);
      else pic = rowsOf(v.n, v.obj, 10, 30);
      var steps = [];
      if (v.n > 20) {
        var tens = Math.floor(v.n / 10), ones = v.n % 10, seq = [];
        for (var i = 1; i <= tens; i++) seq.push(i * 10);
        steps.push({ text: 'Count the rows of 10.', change: tens + ' rows', say: 'Each row has 10. Point to each row.' });
        steps.push({ text: 'Count in tens.', change: seq.join(', '), say: 'Count in tens with me: ' + seq.join(', ') + '.' });
        steps.push({ text: 'Count on the ones.', change: ones ? ones + ' more' : 'no more', say: ones ? 'Now count on the ones from ' + tens * 10 + '.' : 'There are no more.' });
      } else {
        steps.push({ text: 'Touch each one. Say one number.', change: '1, 2, 3, ...', say: 'Touch and count. One number for each ' + objNoun(v.obj, 1) + '.' });
        if (v.show === 'frame') steps.push({ text: v.n > 5 ? 'A full row is 5.' : 'Look at the ten frame.', change: v.n > 5 ? '5 and ' + (v.n - 5 > 5 ? '5 and ' + (v.n - 10) : v.n - 5) : v.n + ' in the row', say: v.n > 5 ? 'A full row is 5. Count on.' : 'Count the row.' });
        else steps.push({ text: 'Count each one once.', change: 'no skips', say: 'Move each one as you count it.' });
      }
      steps.push({ text: 'The last number tells how many.', change: String(v.n), say: (v.n === 1 ? 'There is 1 ' : 'There are ' + v.n + ' ') + objNoun(v.obj, v.n) + '.' });
      var out = {
        prompt: 'How many ' + objNoun(v.obj, 2) + '?', picture: pic, ans: [String(v.n)],
        story: P.story ? storyName(r) + ' has some ' + objNoun(v.obj, 2) + '.' : '',
        steps: steps, mistake: 'Counting one twice gives ' + (v.n + 1) + '.', meta: { n: v.n, show: v.show, max: v.n, obj: v.obj }
      };
      if (P.form === 'circle') {
        // circle the number that tells how many: the count, a neighbor and a common miscount (DESIGN_RULES 2)
        var c = countChoices(v);
        out.prompt += ' Circle the number.';
        out.choices = { style: 'circle', items: c.items, right: c.right, why: c.why };
        steps[steps.length - 1] = { text: 'The last number tells how many. Circle it.', change: 'circle ' + v.n, say: (v.n === 1 ? 'There is 1 ' : 'There are ' + v.n + ' ') + objNoun(v.obj, v.n) + '. Circle ' + v.n + '.' };
      }
      return out;
    }
  };

  // the 3 numbers for "Circle the number": the count, and two real miscounts, in an order set by the layout seed
  function countChoices(v) {
    var n = v.n, r = mulberry(((v.layout || 1) ^ 0x5bd1e995) >>> 0), wrong;
    if (n === 1) wrong = [[2, 'counted one twice'], [3, 'kept counting past the last one']];
    else if (n <= 20) wrong = [[n - 1, 'missed one'], [n + 1, 'counted one twice']];
    else wrong = [r() < 0.5 ? [n - 1, 'missed one'] : [n + 1, 'counted one twice'], r() < 0.5 ? [n - 10, 'missed a row of 10'] : [n + 10, 'counted a row of 10 twice']];
    var all = shuffle(r, [[n, '']].concat(wrong));
    return { items: all.map(function (x) { return String(x[0]); }), why: all.map(function (x) { return x[1]; }), right: all.map(function (x) { return x[0]; }).indexOf(n) };
  }

  // ---- 2. one more / less, ten more / less, ... (params.delta, params.dir)
  function crossOK(n, k, dir) { return dir === 'more' ? digitAt(n, k) === 9 : digitAt(n, k) === 0; }
  T.moreless = {
    label: '1, 10, 100 ... more or less', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { K: 1, G1: 2, G2: 2, G3: 2, G4: 3, G5: 4 },
    tiers: function (P) {
      var k = Math.round(Math.log10(P.delta || 1)), dir = P.dir || 'more', list = [];
      for (var D = k + 1; D <= 7; D++) {
        var lo = Math.pow(10, D - 1), hi = Math.pow(10, D) - 1;
        if (dir === 'less' && D === k + 1) lo = Math.max(lo, 2 * Math.pow(10, k));
        if (D === 1) { list.push({ D: 1, lo: dir === 'less' ? 2 : 1, hi: 4, cross: false, simple: 1 }); list.push({ D: 1, lo: dir === 'less' ? 6 : 5, hi: dir === 'less' ? 9 : 8, cross: false, simple: 1 }); }
        else if (D === k + 1) {
          list.push({ D: D, lo: lo, hi: Math.floor((lo + hi) / 2), cross: false, simple: 1 }); list.push({ D: D, lo: Math.floor((lo + hi) / 2) + 1, hi: hi, cross: false, simple: 1 }); }
        else if (D === 2 && k === 0) {  // 1 more / 1 less: the teens first, then 20 to 99
          list.push({ D: 2, lo: dir === 'less' ? 11 : 10, hi: 19, cross: false, simple: 1 }); list.push({ D: 2, lo: 20, hi: 99, cross: false, simple: 1 });
        } else list.push({ D: D, lo: lo, hi: hi, cross: false, simple: 1 });
        if (dir === 'more' || D >= k + 2) list.push({ D: D, lo: lo, hi: hi, cross: true });
      }
      return list;
    },
    defaultTier: function (P, list) {
      var g = gi(P.grade), k = Math.round(Math.log10(P.delta || 1));
      var Dg = Math.max(k + 1, [1, 1, 2, 3, 3, 5, 6][g]);
      if (k === 0 && P.grade === 'K') return 1;
      var found = 1;
      for (var i = 0; i < list.length; i++) if (list[i].D === Dg && !list[i].cross) found = i;
      return found;
    },
    pick: function (r, t, P) {
      var k = Math.round(Math.log10(P.delta || 1)), dir = P.dir || 'more';
      for (var tries = 0; tries < 400; tries++) {
        var n = ri(r, t.lo, t.hi);
        if (t.cross) { n = n - digitAt(n, k) * Math.pow(10, k) + (dir === 'more' ? 9 : 0) * Math.pow(10, k); }
        else if (crossOK(n, k, dir)) continue;
        if (dir === 'less' && n - P.delta < 0) continue;
        if (n % Math.pow(10, k + 1) === 0 && !t.cross && t.D > 1) continue;
        if (nd(n) !== t.D) continue;
        var m = dir === 'more' ? n + P.delta : n - P.delta;
        return { n: n, m: m, pic: !t.cross && n <= 9999, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('moreless: no number');
    },
    build: function (v, P) {
      var k = Math.round(Math.log10(P.delta || 1)), dir = P.dir || 'more', d = digitAt(v.n, k), cross = (dir === 'more' ? d === 9 : d === 0);
      v.m = v.n + (dir === 'more' ? 1 : -1) * (P.delta || 1);   // always worked out: a problem read from a slide gives n only (audit 3: "1 more than 8 is 1")
      var steps = [{ text: 'Find the ' + PLACE[k] + ' digit.', change: PLACE[k] + ': ' + d, say: fmt(P.delta) + ' ' + dir + ': look at the ' + PLACE[k] + '.' }];
      if (!cross) {
        steps.push({ text: fmt(P.delta) + ' ' + dir + ': ' + (dir === 'more' ? 'add' : 'take away') + ' 1 ' + PLACE1[k] + '.', change: d + ' ' + unitWord(k, d) + ' → ' + (dir === 'more' ? d + 1 : d - 1) + ' ' + unitWord(k, dir === 'more' ? d + 1 : d - 1), say: 'Only the ' + PLACE[k] + ' digit changes.' });
      } else if (dir === 'more') {
        steps.push({ text: 'Add 1 ' + PLACE1[k] + ': 10 ' + PLACE[k] + '.', change: '9 ' + PLACE[k] + ' → 10 ' + PLACE[k], say: '10 ' + PLACE[k] + ' make 1 ' + PLACE1[k + 1] + '. Exchange.' });
        steps.push({ text: 'Exchange 10 ' + PLACE[k] + ' for 1 ' + PLACE1[k + 1] + '.', change: '0 ' + PLACE[k], say: 'A place holds only one digit.' });
      } else {
        steps.push({ text: 'No ' + PLACE[k] + '. Exchange 1 ' + PLACE1[k + 1] + '.', change: '0 → 10 ' + PLACE[k], say: 'There are 0 ' + PLACE[k] + ', so we exchange first.' });
        steps.push({ text: 'Take away 1 ' + PLACE1[k] + '.', change: '10 → 9 ' + PLACE[k], say: 'Now take 1 ' + PLACE1[k] + ' away.' });
      }
      steps.push({ text: 'Read the new number.', change: fmt(v.m), say: fmt(P.delta) + ' ' + dir + ' than ' + fmt(v.n) + ' is ' + fmt(v.m) + '.' });
      if (v.m < 0) {   // below 0 there are no digits to exchange: count back to 0, then on
        var below = '−' + fmt(-v.m), so = fmt(P.delta) + ' ' + dir + ' than ' + fmt(v.n) + ' is ' + below + '.';
        steps = (v.n ? [{ text: 'Count back ' + fmt(v.n) + ' to 0.', change: '0', say: 'We start at ' + fmt(v.n) + ' and count back to 0.' }] : [])
          .concat([{ text: 'Count back ' + fmt(-v.m) + (v.n ? ' more.' : ' from 0.'), change: below, say: 'Below 0 the numbers are negative.' }, { text: 'So ' + so, change: below, say: so }]);
      } else if (!k && v.n <= 20) {   // a small number is counted, not taken apart into digits
        var is = fmt(P.delta) + ' ' + dir + ' than ' + fmt(v.n) + ' is ' + fmt(v.m) + '.', cnt = dir === 'more' ? 'Count on 1' : 'Count back 1';
        steps = [{ text: 'Say ' + fmt(v.n) + '.', change: fmt(v.n), say: 'We start at ' + fmt(v.n) + '.' }, { text: cnt + '.', change: fmt(v.n) + ', ' + fmt(v.m), say: cnt + ': ' + fmt(v.n) + ', ' + fmt(v.m) + '.' }, { text: 'So ' + is, change: fmt(v.m), say: is }];
      }
      var r = mulberry(v.ctx || 1);
      return {
        prompt: 'Find ' + fmt(P.delta) + ' ' + dir + ' than ' + fmt(v.n) + '.', picture: v.pic ? numPicture(v.n) : '', ans: [fmt(v.m)], focus: v.pic ? '' : fmt(v.n),
        story: P.story ? storyName(r) + ' makes ' + fmt(v.n) + ' with ' + (v.n <= 999 ? 'blocks' : 'counters') + '.' : '',
        steps: steps,
        // the wrong place changed; a 1-digit number (or 1 less than a teen) has no other place: counted the wrong way (audit, 22 Dec)
        mistake: !k && v.n < 20 ? fmt(dir === 'more' ? v.n - 1 : v.n + 1) + ' = 1 ' + (dir === 'more' ? 'less' : 'more') + ', not 1 ' + dir + '.'
          : fmt(dir === 'more' ? v.n + (k ? P.delta / 10 : 10) : v.n - (k ? P.delta / 10 : 10)) + ' = the wrong place changed.',
        meta: { n: v.n, m: v.m, cross: cross, pic: !!v.pic, max: Math.max(v.n, v.m) }
      };
    }
  };

  // ---- 3. tens and ones (represent: write the number shown)
  T.tensones = {
    label: 'Tens and ones: write the number shown', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { K: 1, G1: 2, G2: { D: 3, zero: false }, G3: { D: 3, zero: true }, G4: { D: 5, zero: false }, G5: { D: 6, zero: false } },
    tiers: function () {
      var list = [{ D: 2, lo: 11, hi: 15, zero: false, simple: 1 }, { D: 2, lo: 16, hi: 19, zero: false, simple: 1 }];
      list.push({ D: 2, lo: 21, hi: 99, zero: false, simple: 1 });
      for (var D = 3; D <= 7; D++) { list.push({ D: D, zero: false, simple: 1 }); list.push({ D: D, zero: true }); }
      return list;
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var n = t.lo ? ri(r, t.lo, t.hi) : randD(r, t.D);
        var s = String(n), z = s.slice(1).indexOf('0') >= 0;
        if (z !== t.zero) continue;
        return { n: n };
      }
      throw new Error('tensones');
    },
    build: function (v) {
      var D = nd(v.n), steps = [];
      for (var k = D - 1; k >= 0; k--) {
        var d = digitAt(v.n, k);
        steps.push({ text: 'Count the ' + PLACE[k] + '.', change: d + ' ' + unitWord(k, d), say: (v.n <= 999 ? ['Count the cubes.', 'Count the rods. Each rod is 10.', 'Count the flats. Each flat is 100.'][k] : 'Count the ' + PLACE[k] + ' counters.') });
      }
      if (steps.length > 3) steps = [{ text: 'Count the counters in each column.', change: String(v.n).split('').join(' | '), say: 'Start with the biggest place. Say each digit.' }];
      if (/0/.test(String(v.n).slice(1))) steps.push({ text: 'No counters? Write 0 there.', change: '0 holds the place', say: 'Zero holds the place.' });
      steps.push({ text: 'Write the number.', change: fmt(v.n), say: 'The number is ' + fmt(v.n) + '.' });
      return {
        prompt: 'Write the number shown.', picture: numPicture(v.n), ans: [fmt(v.n)], steps: steps,
        mistake: D > 1 ? swapMistake(v.n) : '',
        meta: { n: v.n, zero: /0/.test(String(v.n).slice(1)), max: v.n }
      };
    }
  };

  // ---- 4. partition into place value parts
  T.partition = {
    label: 'Break apart (expanded form)', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { K: 1, G1: 2, G2: { D: 3, zero: false }, G3: { D: 3, zero: true }, G4: { D: 6, zero: false }, G5: { D: 7, zero: false } },
    tiers: function () {
      var list = [{ D: 2, lo: 11, hi: 15, simple: 1 }, { D: 2, lo: 16, hi: 19, simple: 1 }, { D: 2, lo: 21, hi: 99, simple: 1 }, { D: 3, zero: false, pic: true, simple: 1 }, { D: 3, zero: true }];
      for (var D = 4; D <= 7; D++) { list.push({ D: D, zero: false, simple: 1 }); list.push({ D: D, zero: true }); }
      return list;
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var n = t.lo ? ri(r, t.lo, t.hi) : randD(r, t.D), z = String(n).slice(1).indexOf('0') >= 0;
        if (t.lo && n % 10 === 0) continue;
        if (!t.lo && z !== t.zero) continue;
        if (t.zero && /^.0*$/.test(String(n))) continue;
        return { n: n, pic: t.D <= 2 || !!t.pic, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('partition');
    },
    build: function (v, P) {
      var D = nd(v.n), parts = [], steps = [];
      for (var k = D - 1; k >= 0; k--) {
        var d = digitAt(v.n, k);
        if (d) { parts.push(fmt(d * Math.pow(10, k))); }
      }
      if (D <= 3) {
        for (k = D - 1; k >= 0; k--) {
          d = digitAt(v.n, k);
          steps.push({ text: d ? d + ' ' + unitWord(k, d) + ' is ' + fmt(d * Math.pow(10, k)) + '.' : '0 ' + PLACE[k] + ': no part.', change: d ? fmt(d * Math.pow(10, k)) : 'skip', say: d ? 'The ' + PLACE[k] + ' digit is ' + d + '. It is worth ' + fmt(d * Math.pow(10, k)) + '.' : 'Zero: we do not write a part.' });
        }
      } else {
        steps.push({ text: 'Say the value of each digit.', change: parts.join(', '), say: 'Go from the biggest place to the ones.' });
        if (/0/.test(String(v.n).slice(1))) steps.push({ text: 'A 0 has no part.', change: 'skip the 0s', say: 'Zero: we do not write a part.' });
      }
      steps.push({ text: 'Write the parts with +.', change: parts.join(' + '), say: fmt(v.n) + ' = ' + parts.join(' + ') + '.' });
      var r = mulberry(v.ctx || 1);
      return {
        prompt: 'Break apart ' + fmt(v.n) + '.', frame: fmt(v.n) + ' = ' + parts.map(function () { return '[]'; }).join(' + '),
        story: P.story ? storyName(r) + ' makes ' + fmt(v.n) + ' with ' + (v.n <= 999 ? 'blocks' : 'counters') + '.' : '',
        picture: v.pic ? numPicture(v.n) : '', ans: parts, join: ' + ', steps: steps,
        mistake: 'Writing the digits (' + String(v.n).split('').filter(function (c) { return c !== '0'; }).join(' + ') + ') = place values missed.',
        meta: { n: v.n, parts: parts.length, max: v.n, pic: !!v.pic }
      };
    }
  };

  // ---- 5. compare with < > =
  T.compare = {
    label: 'Compare with < > =', grades: ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { PK: { D: 1, kind: 'far' }, K: { D: 2, kind: 'digits' }, G1: { D: 2, kind: 'lead' }, G2: { D: 3, kind: 'lead' }, G3: { D: 3, kind: 'inner' }, G4: { D: 5, kind: 'lead' }, G5: { D: 6, kind: 'inner' } },
    tiers: function (P) {
      // PK and K start with numbers to 5 (match audit, 4 Dec); K also compares two teens, like its lessons
      var early = P && (P.grade === 'PK' || P.grade === 'K');
      var list = (early ? [{ D: 1, kind: 'small', simple: 1 }] : []).concat([{ D: 1, kind: 'far', simple: 1 }, { D: 1, kind: 'near' }, { D: 2, kind: 'digits', simple: 1 }]);
      if (P && P.grade === 'K') list.push({ D: 2, kind: 'teen' });
      for (var D = 2; D <= 7; D++) { list.push({ D: D, kind: 'lead', simple: 1 }); list.push({ D: D, kind: 'inner' }); }
      return list;
    },
    pick: function (r, t, P) {
      // about 1 in 8 is the same number twice ("Write <, > or =": = is the answer sometimes, as in the lessons), never when circling
      var same = !(P && P.form === 'circle') && ['small', 'teen', 'lead', 'inner'].indexOf(t.kind) >= 0 && r() < 0.125;
      for (var tries = 0; tries < 400; tries++) {
        var a, b;
        if (t.kind === 'small') { a = ri(r, 1, 5); b = ri(r, 1, 5); }
        else if (t.kind === 'teen') { a = ri(r, 11, 20); b = ri(r, 11, 20); }
        else if (t.D === 1) {
          a = ri(r, 1, 9); b = ri(r, 1, 9);
          if (Math.max(a, b) < 6) continue;
          if (t.kind === 'far' && Math.abs(a - b) < 4) continue;
          if (t.kind === 'near' && Math.abs(a - b) !== 1) continue;
        } else if (t.kind === 'digits') { a = randD(r, t.D); b = randD(r, t.D - 1); if (t.D === 2 && b < 3) continue; }
        else {
          a = randD(r, t.D); b = randD(r, t.D);
          var sa = String(a), sb = String(b);
          if (t.kind === 'lead') { if (sa[0] === sb[0]) continue; }
          else {
            var j = ri(r, 1, t.D - 1); sb = sa.slice(0, j) + sb.slice(j);
            if (sb[j] === sa[j]) continue; b = Number(sb);
          }
        }
        if (a === b) continue;
        if (same) b = a;
        if (r() < 0.5) { var x = a; a = b; b = x; }
        return { a: a, b: b, pic: t.D <= 2 && t.kind !== 'inner', in: t.kind === 'inner' ? 1 : 0 };
      }
      throw new Error('compare');
    },
    build: function (v, P) {
      var sym = v.a > v.b ? '>' : v.a < v.b ? '<' : '=', steps = [], Da = nd(v.a), Db = nd(v.b);
      if (v.a === v.b) {
        steps.push({ text: Da > 1 ? 'Compare each place.' : 'Compare the numbers.', change: fmt(v.a) + ' and ' + fmt(v.b), say: Da > 1 ? 'Every digit is the same.' : 'They are the same.' });
      } else if (Da !== Db) {
        steps.push({ text: 'Count the digits.', change: digitsText(Da) + ' and ' + digitsText(Db), say: 'More digits means a greater number.' });
      } else if (Da === 1) {
        steps.push({ text: 'Find both numbers on a number line.', change: v.a + ' and ' + v.b, say: 'The number further along is greater.' });
      } else {
        var sa = String(v.a), sb = String(v.b), j = 0;
        while (sa[j] === sb[j]) j++;
        var k = Da - 1 - j;
        steps.push({ text: 'Same number of digits.', change: Da + ' and ' + Db, say: 'Start with the biggest place.' });
        if (j > 0) steps.push({ text: 'The same ' + PLACE.slice(k + 1, Da).reverse().join(', ') + '.', change: 'look further', say: 'These are the same, so we look at the next place.' });
        steps.push({ text: 'Compare the ' + PLACE[k] + '.', change: sa[j] + ' and ' + sb[j], say: (sa[j] > sb[j] ? sa[j] + ' is greater than ' + sb[j] : sa[j] + ' is less than ' + sb[j]) + '.' });
      }
      if (P.form === 'circle') {
        // circle the greater (or smaller) number, in place: the two numbers are the choices (DESIGN_RULES 2)
        var small = P.which === 'smaller', right = (v.a > v.b) !== small ? 0 : 1, nums = [v.a, v.b], other = nums[1 - right];
        var word = small ? 'smaller' : 'greater';
        steps.push({ text: 'Circle the ' + word + ' number.', change: 'circle ' + fmt(nums[right]), say: fmt(nums[right]) + ' is ' + word + ' than ' + fmt(other) + '.' });
        var why = compareMistake(nums[right], other, small), whys = ['', ''];
        whys[1 - right] = why;
        return {
          prompt: 'Circle the ' + word + ' number.', frame: '',
          picture: v.pic ? (v.a <= 10 && v.b <= 10 && gi(P.grade) <= 1 ? sideBySide(tenFrames(v.a, 'counters', 30), tenFrames(v.b, 'counters', 30)) : sideBySide(blocks(v.a, { c: 9 }), blocks(v.b, { c: 9 }))) : '',
          ans: [fmt(nums[right])], steps: steps, mistake: fmt(other) + ' = ' + why + '.',
          choices: { style: 'circle', items: [fmt(v.a), fmt(v.b)], right: right, why: whys },
          meta: { a: v.a, b: v.b, max: Math.max(v.a, v.b), pic: !!v.pic }
        };
      }
      steps.push({ text: 'Write the sign.', change: fmt(v.a) + ' ' + sym + ' ' + fmt(v.b), say: fmt(v.a) + { '>': ' is greater than ', '<': ' is less than ', '=': ' is equal to ' }[sym] + fmt(v.b) + '.' });
      return {
        prompt: 'Write <, > or =.', frame: fmt(v.a) + ' [] ' + fmt(v.b),
        picture: v.pic ? (v.a <= 10 && v.b <= 10 && gi(P.grade) <= 1 ? sideBySide(tenFrames(v.a, 'counters', 30), tenFrames(v.b, 'counters', 30)) : sideBySide(blocks(v.a, { c: 9 }), blocks(v.b, { c: 9 }))) : '',
        ans: [sym], steps: steps, mistake: sym === '=' ? 'Writing < or >: the numbers are the same.' : (sym === '>' ? '<' : '>') + ' = the sign turned around.',
        meta: { a: v.a, b: v.b, max: Math.max(v.a, v.b), pic: !!v.pic, in: v.in }
      };
    }
  };
  // the mistake behind circling the wrong one of two numbers (right = the one to circle)
  function compareMistake(right, wrong, small) {
    var sr = String(right), sw = String(wrong), word = small ? 'greater' : 'smaller';
    if (sr.length !== sw.length) return (small ? sw[0] < sr[0] : sw[0] > sr[0]) ? 'looked at the first digit, not how many digits' : 'chose the ' + word + ' number';
    var j = 0; while (sr[j] === sw[j]) j++;
    var D = sr.length, k = D - 1 - j;
    // the wrong number wins at a lower place: looked at that place first
    for (var i = j + 1; i < D; i++) if (small ? sw[i] < sr[i] : sw[i] > sr[i]) return 'looked at the ' + PLACE[D - 1 - i] + ', not the ' + PLACE[k];
    return 'chose the ' + word + ' number';
  }
  function digitsText(n) { return n + (n === 1 ? ' digit' : ' digits'); }
  function sideBySide(s1, s2) {
    var w1 = +/width="([\d.]+)"/.exec(s1)[1], w2 = +/width="([\d.]+)"/.exec(s2)[1];
    var h1 = +/height="([\d.]+)"/.exec(s1)[1], h2 = +/height="([\d.]+)"/.exec(s2)[1], g = 70, H = Math.max(h1, h2);
    var inner = function (s) { return s.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, ''); };
    return svgWrap(w1 + w2 + g, H, '<g transform="translate(0,' + (H - h1) + ')">' + inner(s1) + '</g><g transform="translate(' + (w1 + g) + ',' + (H - h2) + ')">' + inner(s2) + '</g>' +
      '<line x1="' + (w1 + g / 2) + '" y1="4" x2="' + (w1 + g / 2) + '" y2="' + (H - 4) + '" stroke="#bbb" stroke-width="2" stroke-dasharray="5 5"/>', 'two pictures');
  }

  // ---- 6. order numbers
  T.order = {
    label: 'Order numbers', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { K: { kind: 'teens' }, G1: { D: 2, kind: 'lead', n: 3 }, G2: { D: 3, kind: 'lead', n: 3 }, G3: { D: 3, kind: 'lead', n: 4 }, G4: { D: 5, kind: 'lead', n: 3 }, G5: { D: 6, kind: 'lead', n: 4 } },
    tiers: function () {
      var list = [{ D: 1, n: 3, kind: 'far', simple: 1 }, { D: 2, n: 3, kind: 'teens', lo: 11, hi: 19, simple: 1 }, { D: 2, n: 3, kind: 'lead' }, { D: 2, n: 4, kind: 'lead' }];
      for (var D = 3; D <= 7; D++) { list.push({ D: D, n: 3, kind: 'far', simple: 1 }); list.push({ D: D, n: 3, kind: 'lead' }); list.push({ D: D, n: 4, kind: 'lead' }); }
      return list;
    },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 400; tries++) {
        var nums = [], lead = ri(r, t.D === 2 ? 2 : 1, 9);
        for (var i = 0; i < t.n; i++) {
          var x = t.lo ? ri(r, t.lo, t.hi) : randD(r, t.D);
          if (t.kind === 'lead' && t.D > 1) x = Number(String(lead) + String(x).slice(1));
          nums.push(x);
        }
        var u = nums.filter(function (x, i) { return nums.indexOf(x) === i; });
        if (u.length !== t.n) continue;
        var s = u.slice().sort(function (a, b) { return a - b; });
        if (t.kind === 'far' || t.kind === 'teens') { var ok = true; for (i = 1; i < s.length; i++) if (s[i] - s[i - 1] < (t.lo || t.D === 1 ? 2 : Math.pow(10, t.D - 1))) ok = false; if (!ok) continue; }
        var dir = P.dir || 'up', sorted = dir === 'up' ? s : s.slice().reverse();
        var shown = shuffle(r, u);
        if (shown.join() === sorted.join() || shown.join() === sorted.slice().reverse().join()) continue;
        return { shown: shown, sorted: sorted, dir: dir, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('order');
    },
    build: function (v, P) {
      var up = v.dir === 'up', steps = [];
      steps.push({ text: 'Compare the biggest place first.', change: v.shown.map(fmt).join(', '), say: 'Look at the first digit of each number.' });
      steps.push({ text: up ? 'Find the smallest.' : 'Find the greatest.', change: fmt(v.sorted[0]), say: (up ? 'The smallest is ' : 'The greatest is ') + fmt(v.sorted[0]) + '.' });
      steps.push({ text: 'Find the next one.', change: fmt(v.sorted[1]), say: 'Then ' + fmt(v.sorted[1]) + '.' });
      steps.push({ text: 'Write them in order.', change: v.sorted.map(fmt).join(', '), say: 'In order: ' + v.sorted.map(fmt).join(', ') + '.' });
      var r = mulberry(v.ctx || 1);
      return {
        prompt: 'Write the numbers from ' + (up ? 'smallest to greatest.' : 'greatest to smallest.'), frame: v.shown.map(fmt).join('     '),
        story: P.story ? storyName(r) + ' has ' + v.shown.length + ' number cards.' : '',
        picture: '', ans: v.sorted.map(fmt), join: ', ', leak: 'joined', steps: steps,
        mistake: 'The order turned around (' + v.sorted.slice().reverse().map(fmt).join(', ') + ').',
        meta: { nums: v.sorted, max: v.sorted.reduce(function (a, b) { return Math.max(a, b); }), n: v.sorted.length }
      };
    }
  };

  // ---- 7. number line position
  T.numberline = {
    label: 'Number line: the number at the arrow', grades: ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { PK: { id: 'n10' }, K: { id: 'n20' }, G1: { id: 'n100' }, G2: { id: 'n1000' }, G3: { id: 'h10' }, G4: { id: 'n100k' }, G5: { id: 'n10M' } },
    tiers: function () {
      return [
        { id: 'n10e', a: 0, step: 1, count: 10, labels: 'evens', simple: 1 },
        { id: 'n10', a: 0, step: 1, count: 10, labels: 'mid', simple: 1 },
        { id: 'n20', a: 0, step: 1, count: 20, labels: 'tens', simple: 1 },
        { id: 't1', a: 'tens', step: 1, count: 10, labels: 'ends' },
        { id: 'n100m', a: 0, step: 10, count: 10, labels: 'mid', simple: 1 },
        { id: 'n100', a: 0, step: 10, count: 10, labels: 'ends' },
        { id: 'h10', a: 'hundreds', step: 10, count: 10, labels: 'ends' },
        { id: 'n1000m', a: 0, step: 100, count: 10, labels: 'mid', simple: 1 },
        { id: 'n1000', a: 0, step: 100, count: 10, labels: 'ends' },
        { id: 'q1000', a: 0, step: 250, count: 4, labels: 'ends' },
        { id: 'n10k', a: 0, step: 1000, count: 10, labels: 'ends', simple: 1 },
        { id: 'tt1000', a: 'tenthousands', step: 1000, count: 10, labels: 'ends' },
        { id: 'n100km', a: 0, step: 10000, count: 10, labels: 'mid', simple: 1 },
        { id: 'n100k', a: 0, step: 10000, count: 10, labels: 'ends' },
        { id: 'n1M', a: 0, step: 100000, count: 10, labels: 'ends', simple: 1 },
        { id: 'm100k', a: 'millions', step: 100000, count: 10, labels: 'ends' },
        { id: 'n10M', a: 0, step: 1000000, count: 10, labels: 'ends' },
        { id: 'q10M', a: 0, step: 2500000, count: 4, labels: 'ends' }];
    },
    pick: function (r, t) {
      var a = t.a;
      if (a === 'tens') a = ri(r, 1, 8) * 10;
      if (a === 'hundreds') a = ri(r, 1, 8) * 100;
      if (a === 'tenthousands') a = ri(r, 1, 8) * 10000;
      if (a === 'millions') a = ri(r, 1, 8) * 1000000;
      var labels = t.labels === 'ends' ? [0, t.count] : t.labels === 'mid' ? [0, t.count / 2, t.count] : t.labels === 'evens' ? [0, 2, 4, 6, 8, 10] : [0, 10, 20];
      var free = []; for (var i = 1; i < t.count; i++) if (labels.indexOf(i) < 0) free.push(i);
      return { a: a, step: t.step, count: t.count, labels: labels, at: pick(r, free) };
    },
    build: function (v) {
      var val = v.a + v.at * v.step, end = v.a + v.count * v.step, steps = [];
      steps.push({ text: 'Read the start and the end.', change: fmt(v.a) + ' to ' + fmt(end), say: 'The line goes from ' + fmt(v.a) + ' to ' + fmt(end) + '.' });
      steps.push({ text: 'Find what each jump is worth.', change: v.count + ' jumps of ' + fmt(v.step), say: fmt(end - v.a) + ' split into ' + v.count + ' equal jumps: each jump is ' + fmt(v.step) + '.' });
      steps.push({ text: 'Count the jumps to the arrow.', change: v.at + (v.at === 1 ? ' jump' : ' jumps'), say: v.at === 1 ? 'Count the jump with me: 1.' : 'Count the jumps with me: 1, 2' + (v.at > 2 ? ', 3' : '') + (v.at > 3 ? ' ...' : '.') });
      steps.push({ text: 'Count on from the start.', change: fmt(v.a) + ' + ' + v.at + ' × ' + fmt(v.step) + ' = ' + fmt(val), say: 'The arrow points to ' + fmt(val) + '.' });
      return {
        prompt: 'What number is the arrow pointing to?', picture: numberLine(v.a, v.step, v.count, v.labels, v.at), ans: [fmt(val)], steps: steps,
        mistake: v.step === 1 ? fmt(val + 1) + ' = counted the marks, not the jumps.' : fmt(v.a + v.at) + ' = counted jumps as 1s.', meta: { val: val, step: v.step, count: v.count, max: end, labels: v.labels.length }
      };
    }
  };

  // ---- 8. round to the nearest 10, 100, 1,000 ...
  function roundTo(n, p) { return Math.floor((n + p / 2) / p) * p; }
  T.round = {
    label: 'Round', grades: ['G2', 'G3', 'G4', 'G5'],
    defaults: { G2: 1, G3: 1, G4: 4, G5: 7 },
    tiers: function (P) {
      var p = P.place || 10, k = Math.round(Math.log10(p)), list = [];
      if (k >= 2) list.push({ D: k, kind: 'under', simple: 1 });  // e.g. 31 to the nearest 100 is 0 (G3 lessons)
      for (var D = k + 1; D <= 7; D++) { list.push({ D: D, kind: 'clear', simple: 1 }); list.push({ D: D, kind: 'half' }); list.push({ D: D, kind: 'bridge' }); }
      return list;
    },
    defaultTier: function (P, list) {
      var g = gi(P.grade), p = P.place || 10, k = Math.round(Math.log10(p));
      var D = Math.max(k + 2, [2, 2, 2, 3, 3, 5, 6][g]);
      for (var i = 0; i < list.length; i++) if (list[i].D === D && list[i].kind === 'clear') return i;
      return 1;
    },
    pick: function (r, t, P) {
      var p = P.place || 10, k = Math.round(Math.log10(p));
      for (var tries = 0; tries < 600; tries++) {
        var n = randD(r, t.D), dd = digitAt(n, k - 1), below = n % p;
        if (t.kind === 'under') { if (n * 2 >= p || n < 10) continue; return { n: n, ans: 0 }; }
        if (below === 0) continue;
        if (t.kind === 'clear') { if (dd === 5 || digitAt(n, k) === 9) continue; }
        if (t.kind === 'half') { if (dd !== 5 || digitAt(n, k) === 9) continue; }
        if (t.kind === 'bridge') { if (dd < 5 || digitAt(n, k) !== 9) continue; }
        var ans = roundTo(n, p);
        if (ans === 0) continue;
        return { n: n, ans: ans };
      }
      throw new Error('round');
    },
    build: function (v, P) {
      var p = P.place || 10, k = Math.round(Math.log10(p)), lo = Math.floor(v.n / p) * p, hi = lo + p, half = lo + p / 2, dd = digitAt(v.n, k - 1);
      // P.noline: the types that show no line (tiny_round, cb_round) do not say "the red mark" or "the arrow" (audit, 22 Dec)
      var L = !P.noline, steps = [
        { text: 'Find the two multiples of ' + fmt(p) + (L ? ' at the ends.' : '.'), change: fmt(v.n) + ' is between ' + fmt(lo) + ' and ' + fmt(hi), say: 'Which ' + fmt(p) + 's is it between?' + (L ? ' Look at the two ends of the line.' : '') },
        { text: L ? 'Find halfway: the red mark.' : 'Find halfway.', change: 'halfway is ' + fmt(half), say: 'Halfway between ' + fmt(lo) + ' and ' + fmt(hi) + ' is ' + fmt(half) + '.' },
        { text: 'Is ' + (L ? 'the arrow' : fmt(v.n)) + ' before or after halfway?', change: v.n < half ? 'before halfway: round down' : v.n === half ? 'at halfway: round up' : 'after halfway: round up',
          say: v.n === half ? 'It is on halfway. Halfway or more: we round up.' : L ? 'Which end is the arrow closer to?' : 'Which one is it closer to?' },
        { text: 'Check: look at the ' + PLACE[k - 1] + ' digit.', change: dd + (dd >= 5 ? ' : 5 or more, round up' : ' : less than 5, round down'), say: dd === 5 ? 'Halfway or more: we round up.' : 'Is it 5 or more?' },
        { text: 'Write the rounded number.', change: fmt(v.ans), say: fmt(v.n) + ' rounded to the nearest ' + fmt(p) + ' is ' + fmt(v.ans) + '.' }];
      return {
        prompt: 'Round ' + fmt(v.n) + ' to the nearest ' + fmt(p) + '.', picture: roundLine(lo, hi, v.n), ans: [fmt(v.ans)], leak: 'ends', steps: steps,
        mistake: fmt(v.ans === lo ? hi : lo) + ' = rounded the wrong way.', meta: { n: v.n, ans: v.ans, max: v.n }
      };
    }
  };

  // ---- 9. place value of a digit
  T.digitvalue = {
    label: 'Value of a digit', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { G1: 1, G2: 3, G3: 3, G4: 7, G5: 9 },
    tiers: function () {
      var list = [];
      for (var D = 2; D <= 7; D++) { list.push({ D: D, chart: true, simple: 1 }); list.push({ D: D, chart: false }); }
      return list;
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var n = randD(r, t.D), k = ri(r, 1, t.D - 1), d = digitAt(n, k);
        if (!d) continue;
        if (String(n).split('').filter(function (c) { return c === String(d); }).length !== 1) continue;
        return { n: n, k: k, chart: t.chart };
      }
      throw new Error('digitvalue');
    },
    build: function (v, P) {
      var d = digitAt(v.n, v.k), val = d * Math.pow(10, v.k);
      var steps = [
        { text: 'Find the ' + d + '.', change: fmt(v.n), say: 'Point to the ' + d + '.' },
        { text: 'Name its place.', change: PLACE[v.k], say: 'The ' + d + ' is in the ' + PLACE[v.k] + ' place.' },
        { text: d + ' ' + unitWord(v.k, d) + ' is worth ' + fmt(val) + '.', change: fmt(val), say: 'The value of the ' + d + ' is ' + fmt(val) + '.' }];
      var out = {
        prompt: 'What is the value of the ' + d + ' in ' + fmt(v.n) + '?', picture: v.chart ? pvChart(v.n) : '', ans: [fmt(val)], focus: v.chart ? '' : fmt(v.n), steps: steps,
        mistake: d + ' = the digit, not its value.', meta: { n: v.n, k: v.k, max: v.n, pic: !!v.chart }
      };
      if (P.form === 'circle') {
        // circle the value (6, 60, 600): the digit itself and the values one place off (DESIGN_RULES 2)
        var D = nd(v.n), js = [], whyOf = function (j) {
          return j === 0 ? 'the digit, not its value' : j === v.k + 1 ? 'one place too far: one 0 too many' : j === v.k - 1 ? 'one place short: one 0 too few' : 'two places short: two 0s too few';
        };
        [v.k, 0, v.k + 1 <= D - 1 ? v.k + 1 : -1, v.k - 1, v.k - 2].forEach(function (j) { if (j >= 0 && js.indexOf(j) < 0 && js.length < 4) js.push(j); });
        if (js.length < 3) js.push(v.k + 1);
        js.sort(function (a, b) { return a - b; });
        out.prompt = 'Circle the value of the ' + d + ' in ' + fmt(v.n) + '.';
        out.focus = '';  // the number is in the prompt; the values are the focus
        out.choices = { style: 'circle', items: js.map(function (j) { return fmt(d * Math.pow(10, j)); }), right: js.indexOf(v.k), why: js.map(function (j) { return j === v.k ? '' : whyOf(j); }) };
        out.mistake = js.filter(function (j) { return j !== v.k; }).map(function (j) { return fmt(d * Math.pow(10, j)) + ' = ' + whyOf(j); }).join('; ') + '.';
        steps[2] = { text: d + ' ' + unitWord(v.k, d) + ' is worth ' + fmt(val) + '. Circle it.', change: 'circle ' + fmt(val), say: 'The value of the ' + d + ' is ' + fmt(val) + '. Circle ' + fmt(val) + '.' };
      }
      return out;
    }
  };

  // ---- 10. multiply and divide by 10, 100, 1,000 (hops)
  function decStr(x, dp) { var s = x.toFixed(dp); if (s.indexOf('.') >= 0) s = s.replace(/0+$/, '').replace(/\.$/, ''); return s; }
  T.times10 = {
    label: '× and ÷ by 10, 100, 1,000 (hops)', grades: ['G3', 'G4', 'G5'],
    defaults: { G3: 1, G4: 1, G5: 2 },
    tiers: function (P) {
      var div = (P.op || '×') !== '×', p = P.power || 1, top = { G4: 1000000, G5: 10000000 }[P.grade] || 0;
      var list = [div ? { D: 2, lo: 11, hi: 49, kind: 'whole', simple: 1 } : { D: 1, kind: 'whole', simple: 1 }, div ? { D: 2, lo: 51, hi: 99, kind: 'whole', simple: 1 } : { D: 2, kind: 'whole', simple: 1 }, { D: 3, kind: 'whole' }, { D: 3, kind: 'zero' }];
      // big round numbers, as on the G4 and G5 number line lessons (100,000 ÷ 10, 5,241 × 100): only where they fit the grade
      // (not for ÷ when the only number is 1 followed by 2p zeros: 1,000,000 ÷ 1,000 = 1,000 shows its answer in the question)
      for (var e = 3 + p; Math.pow(10, e) <= top; e++) {
        if (div && e === 2 * p && Math.floor(top / Math.pow(10, e)) === 1) continue;
        list.push({ kind: 'big', e: e, top: top });
      }
      return list.concat([{ D: 2, kind: 'dec' }, { D: 3, kind: 'dec' }]);
    },
    // the tier of a lesson problem from its start number a: a decimal start or answer (4.7 × 100, 6 ÷ 10) takes the decimal
    // tiers, a whole one never does; then by the digits that move (audit, 22 Dec)
    tierOf: function (P, a) {
      var list = T.times10.tiers(P), f = Math.pow(10, P.power || 1), mul = (P.op || '×') === '×';
      var ans = Math.round(mul ? a * f * 1e6 : a / f * 1e6) / 1e6, base = mul ? a : ans, big = Math.max(a, ans), at = 0;
      var find = function (kind, D) { for (var i = 0; i < list.length; i++) if (list[i].kind === kind && (D == null || list[i].D === D)) return i; return 0; };
      if (a % 1 || ans % 1) return find('dec', String(a).replace(/[.]/g, '').replace(/^0+/, '').length <= 2 ? 2 : 3);
      if (base >= 1000 || big >= 1000 * f) {
        list.forEach(function (t, i) { if (t.kind === 'big' && Math.pow(10, t.e) <= big) at = i; });
        return at || find('whole', 3);
      }
      if (base >= 100) return /^.0[1-9]/.test(String(base)) ? find('zero') : find('whole', 3);
      return base >= (mul ? 10 : 50) ? 1 : 0;
    },
    // easy to hard: a whole-number lesson keeps whole numbers first and decimals last (Grade 3: no decimals);
    // a decimal lesson starts with whole numbers, then its decimals
    ladderOrder: function (P, tiers, at) {
      var list = T.times10.tiers(P), dec = function (i) { return list[i].kind === 'dec'; };
      return tiers.filter(function (i) { return i === at || (dec(at) ? list[i].kind !== 'big' : !(dec(i) && P.grade === 'G3')); }).sort(function (x, y) { return x - y; });
    },
    pick: function (r, t, P) {
      var op = P.op || '×', p = P.power || 1, f = Math.pow(10, p);
      for (var tries = 0; tries < 400; tries++) {
        var a, ans, dp = 0;
        if (t.kind === 'big') {
          // the bigger number (a for ÷, the answer for ×) has more digits than any 3-digit tier, and stays in the grade
          var big = ri(r, 1, Math.min(9, Math.floor(t.top / Math.pow(10, t.e)))) * Math.pow(10, t.e);
          a = op === '×' ? big / f : big; ans = op === '×' ? big : big / f;
          if (a < 1 || a % 1) continue;
          return { a: decStr(a, 6), ans: decStr(ans, 6) };
        }
        if (t.kind === 'dec') {
          if (op === '×') { dp = ri(r, 1, Math.min(2, t.D - 1)); var digits = randD(r, t.D); if (digits % 10 === 0) continue; a = digits / Math.pow(10, dp); ans = Math.round(a * f * 1e6) / 1e6; }
          else { a = randD(r, t.D); if (a % 10 === 0) continue; dp = p; ans = a / f; }
        } else {
          var base = t.lo ? ri(r, t.lo, t.hi) : randD(r, t.D);
          if (t.kind === 'zero') { var s = String(base); if (s.indexOf('0') < 0) continue; if (s[s.length - 1] === '0') continue; }
          else if (String(base).indexOf('0') >= 0 && t.D > 1) continue;
          if (op === '×') { a = base; ans = base * f; } else { a = base * f; ans = base; }
        }
        var aStr = decStr(a, 6), ansStr = decStr(ans, 6);
        if (Number(ansStr) === 0) continue;
        return { a: aStr, ans: ansStr };
      }
      throw new Error('times10');
    },
    build: function (v, P) {
      var op = P.op || '×', p = P.power || 1, f = Math.pow(10, p), left = op === '×';
      var dA = placeDigits(v.a), dR = placeDigits(v.ans), ks = Object.keys(dA).map(Number).concat(Object.keys(dR).map(Number));
      var hiK = Math.max.apply(null, ks), loK = Math.min.apply(null, ks.concat([0])), cols = [];
      for (var k = hiK; k >= loK; k--) cols.push(k);
      var steps = [
        { text: 'Put ' + fmtDec(v.a) + ' in the chart.', change: fmtDec(v.a), say: 'Say each digit and its place.' },
        { text: (left ? '× ' : '÷ ') + fmt(f) + ': each digit moves ' + p + ' place' + (p > 1 ? 's' : '') + (left ? ' left.' : ' right.'), change: p + ' hop' + (p > 1 ? 's' : ''), say: (left ? '10 times greater: one place left, ' : '10 times smaller: one place right, ') + p + (p > 1 ? ' times.' : ' time.') }];
      if (left && Number(v.ans) % 1 === 0 && Number(v.a) % 1 === 0) steps.push({ text: 'Fill the empty places with 0.', change: p + ' zero' + (p > 1 ? 's' : ''), say: 'Zero holds the place.' });
      steps.push({ text: 'Read the new number.', change: fmtDec(v.ans), say: fmtDec(v.a) + ' ' + op + ' ' + fmt(f) + ' = ' + fmtDec(v.ans) + '.' });
      return {
        prompt: 'Find ' + fmtDec(v.a) + ' ' + op + ' ' + fmt(f) + '.', frame: fmtDec(v.a) + ' ' + op + ' ' + fmt(f) + ' = []',
        picture: hopsChart(v.a, p, left ? 'left' : 'right', cols), ans: [fmtDec(v.ans)], steps: steps,
        mistake: timesMistake(v, op, p, left),
        meta: { a: Number(v.a), ans: Number(v.ans), dec: /\./.test(v.a + v.ans), max: Math.max(Number(v.a), Number(v.ans)), sig: String(v.a).replace(/[.,0]/g, '').length }
      };
    }
  };
  function fmtDec(s) { s = String(s); var p = s.split('.'); return fmt(Number(p[0])) + (p[1] ? '.' + p[1] : ''); }

  // ---- 11. count on / back in steps (number track)
  var SEQ_OK = {};
  T.sequence = {
    label: 'Count in steps: complete the number track', grades: ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { PK: 1, K: 1, G1: 1, G2: 1, G3: 1, G4: 1, G5: 1 },
    // Same is the plain count-on tier (not from 0, not the PK to-5 tier)
    defaultTier: function (P, list) { for (var i = 0; i < list.length; i++) if ((list[i].simple || P.dir === 'back') && !list[i].from0 && !list[i].upto) return i; return 1; },
    tiers: function (P) {
      var all = [{ back: false, upto: 5, len: 5, grades: 'PK', simple: 1 }, { from0: true, back: false, simple: 1 }, { back: false, simple: 1 }, { back: true }, { back: false, cross: true }, { back: true, cross: true },
        { back: false, cross: true, offset: true }, { back: true, cross: true, offset: true }, { back: false, upto: 10, grades: 'K' }, { back: false, upto: 100, grades: 'K PK' },
        { back: false, teen: true, grades: 'PK G1' }, { back: true, upto: 100, grades: 'K PK' }];  // PK to 5 and the teens (PK, G1): match audit, 4 Dec; back from 25, 32, 30 (PK, K): audit, 22 Dec
      // only the tiers that can be made for this step and grade (an offset needs a step of 10 or more,
      // crossing needs room under the grade's top number), so Harder never asks for an impossible problem
      var key = P.grade + '|' + (P.step || 1);
      if (!SEQ_OK[key]) SEQ_OK[key] = all.map(function (t) { try { T.sequence.pick(mulberry(7), t, P); return true; } catch (e) { return false; } });
      // params.dir 'on' (the lesson counts on) or 'back' (it counts back): keep only the tiers that count that way
      var ok = all.filter(function (t, i) { return SEQ_OK[key][i]; }), way = ok.filter(function (t) { return !!t.back === (P.dir === 'back'); });
      return (P.dir === 'on' && way.length >= 2) || (P.dir === 'back' && way.length) ? way : ok;
    },
    pick: function (r, t, P) {
      var s = P.step || 1, cap = Math.max(s * 12, [10, 20, 120, 1000, 1000, 100000, 1000000][gi(P.grade)]), len = t.len || 6;
      if (t.grades && t.grades.split(' ').indexOf(P.grade) < 0) throw new Error('sequence');
      // the times-table steps stay near the table (audit, 22 Dec: "Count in 7s" gave 357, 364 in G3): to 200
      if (gi(P.grade) >= 3 && s > 2 && s < 20 && s !== 5 && s !== 10) cap = Math.max(s * 12, 200);
      if (t.upto) cap = P.grade === 'PK' && t.upto === 100 ? 40 : t.upto;  // K works to 10 and counts to 100; PK counts past 20, and to 5
      if (t.upto === 5 && s !== 1) throw new Error('sequence');
      if (t.teen) {  // a track that ends in the teens: 8, 9, ... 13; 10, 12, ... 20; 3, 6, ... 18
        var lo = Math.max(s, 11 - (len - 1) * s), hi = 20 - (len - 1) * s;
        if (Math.ceil(lo / s) > Math.floor(hi / s)) throw new Error('sequence');
        var f0 = s * ri(r, Math.ceil(lo / s), Math.floor(hi / s)), tseq = [];
        for (var q = 0; q < len; q++) tseq.push(f0 + q * s);
        return { seq: tseq, blanks: P.grade === 'PK' ? [ri(r, 3, len - 1)] : shuffle(r, [2, 3, 4, 5]).slice(0, 2).sort(), back: false };
      }
      var unit = s < 10 ? (cap <= 20 ? 10 : 100) : s < 100 ? 1000 : s < 1000 ? 10000 : 100000;
      for (var tries = 0; tries < 600; tries++) {
        // a track that counts back may end at 0 (5, 4, 3, 2, 1, 0), as the lessons do
        var first = t.upto === 5 ? ri(r, 0, 1) : t.from0 ? ri(r, 0, 2) * s : ri(r, t.cross ? 1 : t.back ? 0 : 3, Math.floor(cap / s) - len) * s;
        if (t.offset) { if (s < 10) continue; first += ri(r, 1, s - 1); }
        var seq = []; for (var i = 0; i < len; i++) seq.push(first + i * s);
        if (seq[len - 1] > cap || seq[0] < 0) continue;   // never below 0 (audit, 22 Dec: K "count on in 10s" on the to-10 tier gave -10)
        var crosses = Math.floor(seq[0] / unit) !== Math.floor(seq[len - 1] / unit);
        if (t.cross && !crosses) continue;
        if (!t.cross && !t.from0 && crosses && unit < cap) continue;
        if (t.back) seq.reverse();
        var blanks = shuffle(r, [2, 3, 4, 5]).slice(0, 2).sort();
        if (P.grade === 'PK' || P.grade === 'K') blanks = [ri(r, 3, len - 1)];
        return { seq: seq, blanks: blanks, back: t.back };
      }
      throw new Error('sequence');
    },
    build: function (v, P) {
      var s = P.step || 1, cells = v.seq.map(function (x, i) { return v.blanks.indexOf(i) >= 0 ? null : x; });
      var ans = v.blanks.map(function (i) { return fmt(v.seq[i]); });
      var steps = [
        { text: 'Find the rule.', change: (v.back ? '− ' : '+ ') + fmt(s) + ' each time', say: 'Look at two numbers next to each other. What changes?' },
        { text: 'Count ' + (v.back ? 'back' : 'on') + ' in ' + fmt(s) + 's.', change: v.seq.slice(0, v.blanks[0] + 1).map(fmt).join(', '), say: 'Count ' + (v.back ? 'back' : 'on') + ' with me.' },
        { text: 'Fill the empty boxes.', change: ans.join(', '), say: ans.length > 1 ? 'The missing numbers are ' + ans.join(' and ') + '.' : 'The missing number is ' + ans[0] + '.' }];
      return {
        prompt: 'Count ' + (v.back ? 'back' : 'on') + ' in ' + fmt(s) + 's. Write the missing number' + (ans.length > 1 ? 's.' : '.'),
        picture: track(cells), ans: ans, join: ', ', steps: steps, mistake: s === 1 ? 'Counting ' + (v.back ? 'on' : 'back') + ', not ' + (v.back ? 'back' : 'on') + ', or leaving out a number.' : 'Counting in 1s, not in ' + fmt(s) + 's.',
        meta: { seq: v.seq, back: v.back, max: Math.max.apply(null, v.seq) }
      };
    }
  };

  // ---- 12. write the numeral for number words
  T.numwords = {
    label: 'Numerals from words', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { K: 0, G1: 1, G2: 3, G3: 3, G4: 7, G5: 9 },
    tiers: function () {
      var list = [{ D: 2, lo: 11, hi: 19, simple: 1 }, { D: 2, lo: 21, hi: 99, simple: 1 }];
      for (var D = 3; D <= 7; D++) { list.push({ D: D, zero: false, simple: 1 }); list.push({ D: D, zero: true }); }
      return list;
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var n = t.lo ? ri(r, t.lo, t.hi) : randD(r, t.D), z = String(n).slice(1).indexOf('0') >= 0;
        if (!t.lo && z !== t.zero) continue;
        return { n: n };
      }
      throw new Error('numwords');
    },
    build: function (v) {
      var w = words(v.n), steps = [];
      if (v.n >= 1000) steps.push({ text: 'Read up to the word before the comma.', change: w.split(', ')[0], say: 'Read the biggest group first.' });
      steps.push({ text: 'Write the digit for each place.', change: PLACE.slice(0, nd(v.n)).reverse().map(function (p, i) { return String(v.n)[i]; }).join(' '), say: 'Say the place for each digit.' });
      if (/0/.test(String(v.n).slice(1))) steps.push({ text: 'A place with no word gets a 0.', change: 'zero holds the place', say: 'No tens? Write 0 tens.' });
      steps.push({ text: 'Write the number.', change: fmt(v.n), say: w + ' is ' + fmt(v.n) + '.' });
      return {
        prompt: 'Write the number.', frame: w, picture: '', ans: [fmt(v.n)], steps: steps,
        mistake: wordsMistake(v.n), meta: { n: v.n, max: v.n }
      };
    }
  };

  // the mistake behind a number word written wrong: the 0 left out (only when the number has a 0 inside), "sixteen" as 61,
  // "sixty" as 6, "forty-seven" as 407, "two hundred thirty-five" as 20,035
  function wordsMistake(n) {
    var s = String(n), t = Math.floor(n / 10) * 10;
    if (n < 10) return 'Writing the word, not the number.';
    if (n <= 12) return n === 10 ? '1 = left out the 0.' : fmt(n === 11 ? 10 : 20) + ' = did not know the word ' + words(n) + '.';
    if (n < 20) return s[1] + s[0] + ' = wrote the ' + s[1] + ' first, as you hear it.';
    if (/^[1-9]0+$/.test(s)) return fmt(n / 10) + ' = left out a 0.';
    if (/0/.test(s.slice(1))) return fmt(Number(s.replace(/0/, ''))) + ' = left out a 0 that holds a place.';
    if (n < 100) return fmt(Number(t + s[1])) + ' = wrote ' + t + ' and then ' + s[1] + '.';
    if (n < 1000) return fmt(Number(s[0] + '00' + s.slice(1))) + ' = wrote ' + s[0] + '00 and then ' + s.slice(1) + '.';
    return swapMistake(n);
  }

  // ------------------------------------------------------------ engine
  function tiersFor(type, P) { return T[type].tiers(P); }
  function sameTier(type, P, list) {
    if (P.tier != null) return Math.max(0, Math.min(list.length - 1, P.tier));
    // def.namedTier: the lesson names its level (nl_draw lv: "Draw an arrow at 550,000"), also when it is the lowest or the highest
    var ot = T[type].namedTier ? T[type].namedTier(P, list) : -1;
    if (ot >= 0) return ot;
    var d = T[type].defaultTier ? T[type].defaultTier(P, list) : (T[type].defaults[P.grade] != null ? T[type].defaults[P.grade] : 1);
    if (d && typeof d === 'object') {
      var want = d; d = 1;
      for (var i = 0; i < list.length; i++) if (Object.keys(want).every(function (k) { return list[i][k] === want[k]; })) { d = i; break; }
    }
    // def.ownTier (the PK and K types that read the lesson's own number, params.d): Same is the tier that holds that number,
    // also when it is the lowest or the highest one ("Find the cards that show 2." stays within 1 to 3); the ladder's
    // Prerequisite and Enrichment levels are below and above it. Not on a tier with one number only.
    if (T[type].ownTier && P.d != null && list[d] && !(list[d].dlo != null && list[d].dlo === list[d].dhi) && !(list[d].hlo != null && list[d].hlo === list[d].hhi)) return d;
    // a default Same tier is never the lowest, so Easier is always a real step down
    return Math.max(list.length > 2 ? 1 : 0, Math.min(list.length - 2, d));
  }
  function levelTier(type, P, level) {
    var list = tiersFor(type, P), s = sameTier(type, P, list), t = s;
    if (level === 'easier') {
      t = -1;
      for (var i = s - 1; i >= 0; i--) if (list[i].simple) { t = i; break; }
      if (t < 0) t = Math.max(0, s - 1);
      if (t === s) t = Math.max(0, s - 1);
    } else if (level === 'harder') {
      t = Math.min(list.length - 1, s + 1);
      if (!list[s].simple) for (var j = s + 1; j < list.length; j++) if (!list[j].simple) { t = j; break; }
    }
    return { list: list, index: t, same: s };
  }
  // Tim, 4 Dec: hide Easier on a problem that is already the easiest kind (no gray-out, no same-level problem).
  // canEasier(problem): false when the problem shown sits on the lowest tier.
  // canEasier(type, params): false when the lesson problem's own Same tier is the lowest one.
  // To step down from a problem on screen, pass its tier: generate(type, Object.assign({}, params, {tier: p.tier}), 'easier').
  function canEasier(a, params) {
    if (a && typeof a === 'object') return a.tier != null ? a.tier > 0 : !!a.canEasier;
    return levelTier(a, norm(params), 'same').same > 0;
  }
  // The tier whose numbers fit a lesson problem's own number n (for tagging lesson problems: params.tier).
  // The size of a problem is compared in bands: 1 to 5, 6 to 10, 11 to 20, 21 to 99, then by number of digits.
  // Among the tiers that fit, the lowest one wins (the plainest problem of that size).
  function band(n) { n = Math.abs(n); return n <= 5 ? 0 : n <= 10 ? 1 : n <= 20 ? 2 : n <= 99 ? 3 : 2 + String(Math.floor(n)).length; }
  function sizeOf(p) {
    if (['count', 'tensones', 'numwords', 'numberline', 'est_half'].indexOf(p.type) >= 0) {
      var ns = (p.answer.match(/\d[\d,]*/g) || []).map(function (x) { return Number(x.replace(/,/g, '')); });
      return Math.max.apply(null, ns);
    }
    return p.meta.max;
  }
  function tierFor(type, params, n) {
    if (T[type].tierOf) return T[type].tierOf(norm(params), n);
    var P = norm(params), list = tiersFor(type, P), want = band(n), best = -1, bestHits = 0, near = 0, nearGap = 1e9;
    // a type with a kindParam (addsub_pwmodel k: tens, flex ...): the lesson's own kind keeps only the tiers of that kind
    var kp = T[type].kindParam, kind = function (i) { return !kp || P[kp] == null || list[i][kp] === P[kp]; };
    // the answer form (circle or write) does not change the numbers: size the tiers the same either way
    P = Object.assign({}, P); delete P.form; delete P.which;
    for (var i = 0; i < list.length; i++) {
      if (!kind(i)) continue;
      var hits = 0, gap = 1e9;
      for (var sd = 1; sd <= 4; sd++) {
        try {
          var b = band(sizeOf(generate(type, Object.assign({}, P, { tier: i }), 'same', sd)));
          if (b === want) hits++;
          gap = Math.min(gap, Math.abs(b - want));
        } catch (e) { /* this tier cannot be made for these params */ }
      }
      if (hits > bestHits) { best = i; bestHits = hits; }
      if (gap < nearGap) { near = i; nearGap = gap; }
      if (hits === 4) break;
    }
    return best >= 0 ? best : near;
  }
  // Strand types (lessons/regen/strands/*.js) are sized by all their given numbers, not one number: the size key of a
  // problem is "band of its biggest number | most decimal places", read from its story, prompt and frame (the answer
  // only when they have no number). coverage_strands.py reads a lesson problem's text the same way (size_key).
  var NUM_RX = /\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?/g;
  function keyOf(tk) {
    if (!tk.length) return null;
    var mx = 0, dp = 0;
    tk.forEach(function (x) { var v = Number(x.replace(/,/g, '')), i = x.indexOf('.'); if (v > mx) mx = v; if (i >= 0) dp = Math.max(dp, x.length - i - 1); });
    return band(mx) + '|' + dp;
  }
  function sizeKey(p) {
    // "Each big square is 1 whole." states the unit, not the problem's size: left out
    var tk = [p.story, p.prompt, p.frame].join(' ').replace(/\b1 whole\b/g, ' ').match(NUM_RX) || [];
    return keyOf(tk.length ? tk : (String(p.answer).match(NUM_RX) || []));
  }
  // The calculation of an addition or subtraction problem: "exchanges (0, 1, 2 or more) | size of its biggest number, the
  // answer too". The same reading as coverage_strands.calc_key: the instruction's calculation, else the frame's; the
  // biggest one. A lesson key with these two parts ("2|0|1|2" for 14 - 6) keeps the lesson's exchange and its answer's size.
  function calcKey(p) {
    var best = null, bandOf = function (n) { return n <= 5 ? 0 : n <= 10 ? 1 : n <= 20 ? 2 : n <= 99 ? 3 : 2 + String(n).length; };
    [p.prompt, p.frame].some(function (s) {
      var rx = /(\d[\d,]*) ([+\u2212]) (?=(\d[\d,]*))/g, m;
      while ((m = rx.exec(s || ''))) {
        var a = +m[1].replace(/,/g, ''), b = +m[3].replace(/,/g, ''), add = m[2] === '+', c = 0, n = 0, top = add ? a + b : a;
        if (!add && b > a) continue;
        for (var x = a, y = b; x > 0 || y > 0; x = Math.floor(x / 10), y = Math.floor(y / 10)) { c = add ? (x % 10 + y % 10 + c >= 10 ? 1 : 0) : (x % 10 - c < y % 10 ? 1 : 0); n += c; }
        if (!best || top > best.top) best = { top: top, ex: top > 10 ? Math.min(2, n) : 0 };
      }
      return !!best;
    });
    return best ? best.ex + '|' + bandOf(best.top) : null;
  }
  function calcGap(key, p) {
    var k = key.split('|'), c = calcKey(p); if (!c) return 3;
    c = c.split('|');
    return (k[2] === c[0] ? 0 : k[2] === '0' || c[0] === '0' ? 2 : 1) + 1.5 * Math.abs(k[3] - c[1]) + keyGap(sizeKey(p) || key, key);
  }
  function keyGap(a, b) { a = a.split('|'); b = b.split('|'); return Math.abs(a[0] - b[0]) + 2 * Math.abs(a[1] - b[1]); }
  // The tier for a strand lesson problem: the tier whose problems have the lesson's size key (most of 8 seeds); among
  // equals the one nearest the grade's usual tier. A wording param that is also a tier field (addsub_moreless d: 1, 10
  // or 100; an op) keeps only the tiers that agree with it. No tier with that key: the nearest size.
  var SIZE_CACHE = {};
  function tierForSize(type, params, key) {
    var P = norm(params); delete P.tier;
    var ck = type + '|' + stable(P) + '|' + key;
    if (SIZE_CACHE[ck] != null) return SIZE_CACHE[ck];
    var list = tiersFor(type, P), def = sameTier(type, P, list), skip = { grade: 1, story: 1, avoid: 1, form: 1, which: 1 };
    var cands = [];
    for (var i = 0; i < list.length; i++) {
      var ok = Object.keys(P).every(function (k) { return skip[k] || list[i][k] == null || list[i][k] === P[k]; });
      if (ok) cands.push(i);
    }
    if (!cands.length) cands = list.map(function (x, i) { return i; });
    var best = null;
    cands.forEach(function (i) {
      var hits = 0, gap = 1e9, made = 0, sum = 0;
      for (var sd = 1; sd <= 8; sd++) {
        try {
          var gp = generate(type, Object.assign({}, P, { tier: i }), 'same', sd), k = sizeKey(gp); made++;
          if (key.split('|').length === 4) { sum += calcGap(key, gp); continue; }
          if (k == null) continue;
          if (k === key) hits++;
          gap = Math.min(gap, keyGap(k, key));
        } catch (e) { /* this tier cannot be made for these params */ }
      }
      if (!made) return;
      var score = key.split('|').length === 4 ? [sum / made, 0, Math.abs(i - def), i] : [-hits, hits ? 0 : gap, Math.abs(i - def), i];
      if (!best || score.some(function (x, j) { return x !== best.s[j]; }) && (function () { for (var j = 0; j < 4; j++) if (score[j] !== best.s[j]) return score[j] < best.s[j]; return false; })()) best = { i: i, s: score };
    });
    return (SIZE_CACHE[ck] = best ? best.i : def);
  }
  function studentText(p) {
    var pic = (p.picture || '').replace(/<[^>]+>/g, ' ');
    return [p.story, p.prompt, (p.frame || '').replace(/\[\]/g, ' '), pic].join(' ');
  }
  function tokens(s) { return (String(s).match(/\d[\d,.]*\d|\d/g) || []).map(function (x) { return x.replace(/,/g, ''); }); }
  function leaks(p) {
    // the numbers of a measuring scale (a chart's axis, a pictogram key's "= 2") are marked data-scale="1": they are part
    // of the tool the student reads, not the answer, so they are left out of the check; so are a chart's labels when the
    // answer is one of them (data-tool="1": "Which sport ...? Write it.", strands/charts.js)
    if (/data-(?:scale|tool)="1"/.test(p.picture || '')) return leaks(Object.assign({}, p, { picture: p.picture.replace(/<text[^>]*data-(?:scale|tool)="1"[^>]*>[^<]*<\/text>/g, '') }));
    var text = studentText(p), tk = tokens(text);
    if (p.choices) return false; // the choices are on the page by design; the checker proves exactly one is right
    if (p.leak === 'given') return false; // the number to write is given on purpose: "3 × 8 = 24. Complete. 8 × 3 = []" (strands/algebra3.js)
    // a writing line (p.line): no right way to write the answer may be on the page
    if (p.line) { var flat = text.replace(/\s+/g, ' ').toLowerCase(); return p.line.accept.some(function (a) { return flat.indexOf(String(a).toLowerCase()) >= 0; }); }
    if (p.boxes.some(function (b) { return b.symbol; })) return (p.frame || '').indexOf(p.answer) >= 0;
    // round: the picture's two end labels are the two candidates (data-cand), as on the lessons' number lines.
    // Exactly two may be shown and the answer must be one of them; everything else on the page is checked as usual.
    if (p.leak === 'ends') {
      var cand = (p.picture.match(/<text[^>]*data-cand="1"[^>]*>[^<]*<\/text>/g) || []);
      if (cand.length !== 2) return true;
      var vals = cand.map(function (c) { return />([^<]*)</.exec(c)[1]; });
      if (vals.indexOf(p.answer) < 0 || vals[0] === vals[1]) return true;
      var rest = Object.assign({}, p, { picture: p.picture.replace(/<text[^>]*data-cand="1"[^>]*>[^<]*<\/text>/g, ''), leak: '' });
      return leaks(rest);
    }
    if (p.leak === 'joined') return text.replace(/\s+/g, ' ').indexOf(p.answer) >= 0 || text.replace(/\s+/g, ' ').indexOf(p.answer.replace(/, /g, ' ')) >= 0;
    return p.answerParts.some(function (part, i) {
      var b = p.boxes[i], v = b.point ? part.slice(0, b.pointAt + 1) + '.' + part.slice(b.pointAt + 1) : part;
      return tk.indexOf(String(Number(v))) >= 0 || tk.indexOf(v) >= 0;
    });
  }
  // params.lead (round 2, 11 Dec): the lesson's own instruction, when the type's own prompt is a general one ("Complete.",
  // "Find the missing part.") and the lesson says more ("Partition 67 a different way."). The matcher (coverage.py LEADS)
  // writes it as a template: {w}, {a}, {n} ... are the regenerated problem's own numbers (core.meta), so the words always
  // fit the new numbers. A template whose number the problem does not have keeps the type's own prompt.
  function leadText(lead, meta) {
    var bad = false, out = String(lead).replace(/\{(\w+)\}/g, function (m, k) {
      var v = meta ? meta[k] : null;
      if (v == null || typeof v === 'object') { bad = true; return m; }
      return typeof v === 'number' ? fmt(v) : String(v);
    });
    return bad ? null : out;
  }
  function finish(type, P, level, tierIdx, code, core, values) {
    if (P.lead) { var ld = leadText(P.lead, core.meta); if (ld) core = Object.assign({}, core, { prompt: ld }); }
    core = tidyWords(nameMistakes(type, core, values));   // the lesson's lead may say "Tiny" too, so after it
    var a = answerFrom(core.ans, core.join);
    var p = {
      type: type, grade: P.grade, gradeLabel: (core.meta && core.meta.gradeLabel) || T[type].gradeLabel || GRADE_LABEL[P.grade], level: level, tier: tierIdx, code: code,
      title: T[type].label, prompt: core.prompt, story: core.story || '', frame: core.frame || '', picture: core.picture || '', focus: core.focus || '',
      answer: a.answer, answerParts: a.answerParts, answerDigits: a.answerDigits, boxes: a.boxes,
      boxSize: ['PK', 'K'].indexOf(P.grade) >= 0 ? 2.0 : ['G1', 'G2'].indexOf(P.grade) >= 0 ? 1.5 : 1.2,
      steps: core.steps, meta: core.meta, leak: core.leak || '', readAloud: [core.story, core.prompt, (core.frame || '').replace(/\[\]/g, 'blank')].filter(Boolean).join(' ')
    };
    // A teacher-readable answer (a mixed number reads "2 3/4", not the joined "2/3/4") wins when the type gives one.
    if (core.meta && core.meta.answerText) p.answer = String(core.meta.answerText);
    p.key = { answer: p.answer, parts: a.answerParts, mistake: core.mistake || '' };
    if (core.choices) choiceAnswer(p, core.choices);
    else if (core.line) lineAnswer(p, core.line);
    return p;
  }
  // A writing line (Tim, 11 Dec, the answer-style ladder: Easier lettered choices, Same digit boxes with fixed words,
  // Harder a line): core.line = [every right way to write the answer, the usual one first] ("quarter past 3",
  // "15 minutes past 3", "3:15"). No digit boxes; the answer is the first way and the key lists them all.
  function lineAnswer(p, accept) {
    if (!accept || !accept.length) throw new Error('a line answer needs its right ways');
    var a = accept.map(String);
    p.line = { accept: a };
    p.answer = a[0]; p.answerParts = [a[0]]; p.answerDigits = []; p.boxes = [];
    p.key = { answer: a.join(' or '), parts: [a[0]], mistake: p.key.mistake };
  }
  // Lettered choices (DESIGN_RULES 2, option 5): blue letter circles A, B, C (D), one choice per line as a
  // list at the bottom of the card. core.choices = { items: [strings], right: index, why?: [the mistake each
  // wrong choice shows] }. The answer is the letter; there are no digit boxes.
  // style 'circle' (core.choices.style = 'circle', from params.form 'circle' on count, compare, digitvalue): the items
  // sit big, side by side on one line, no letters, and the student circles one; the answer is the item itself and
  // the key names the mistake behind each wrong item.
  // canHarder(problem): false when the problem shown already sits on the hardest tier.
  // canHarder(type, params): false when the lesson problem's own Same tier is the hardest one.
  function canHarder(a, params) {
    if (a && typeof a === 'object') return a.canHarder != null ? !!a.canHarder : true;
    var lt = levelTier(a, norm(params), 'same');
    return lt.same < lt.list.length - 1;
  }
  var LETTERS = ['A', 'B', 'C', 'D'];
  function choiceAnswer(p, ch) {
    // style 'rows' (True or False for each one): several lines, each with the same items to circle (choices.items, e.g.
    // True and False) and its own right one; ch.rows = [{ text, right, why }]. The answer is each line's item in order.
    if (ch.style === 'rows') {
      if (!ch.rows || ch.rows.length < 2 || ch.rows.length > 4) throw new Error('rows choices need 2 to 4 lines');
      var its = ch.items.map(String), rs = ch.rows.map(function (x) { return { text: String(x.text), right: x.right, why: x.why || '' }; });
      if (rs.some(function (x) { return !(x.right >= 0 && x.right < its.length) || (x.right > 0 && !x.why); })) throw new Error('rows: a right item per line, a mistake per wrong line');
      var parts = rs.map(function (x) { return its[x.right]; });
      p.choices = { style: 'rows', items: its, letters: [], rows: rs };
      p.answer = parts.map(function (x, i) { return (i + 1) + ' ' + x; }).join(', '); p.answerParts = parts; p.answerDigits = []; p.boxes = [];
      p.key = { answer: p.answer, parts: parts, mistake: p.key.mistake };
      p.readAloud = [p.prompt].concat(rs.map(function (x, i) { return (i + 1) + ': ' + x.text; })).join(' ');
      return;
    }
    if (!ch.items || ch.items.length < 2 || ch.items.length > 4) throw new Error('choices need 2 to 4 items');
    if (!(ch.right >= 0 && ch.right < ch.items.length)) throw new Error('choices.right is out of range');
    // choices.boxes (round 8): a row to circle AND answer boxes in one problem ("Saad says: 47 has 7 tens." Circle True or
    // False, then "47 has [] tens."). Circle style only. core.ans are the boxes' answers (one per [] in the frame); the
    // circled item is choices.right. p.answer = "False; 4"; answerParts, answerDigits and boxes stay the boxes' own.
    var bx = null;
    if (ch.boxes) {
      if (ch.style !== 'circle' || ch.pre != null || ch.post != null) throw new Error('choices.boxes: a plain circle row only');
      if (!p.boxes.length || (p.frame.match(/\[\]/g) || []).length !== p.boxes.length) throw new Error('choices.boxes: one [] in the frame for each box');
      bx = { answer: p.answer, parts: p.answerParts, digits: p.answerDigits, boxes: p.boxes };
    }
    if (ch.style === 'circle' || ch.style === 'picture') {
      // style 'picture' (strands/compare.js): the things drawn in the picture ARE the choices (PK cannot read words); the
      // child circles one in the picture, the items only name them for the key ("the pink worm (top)", or the letter A)
      // circle in place (DESIGN_RULES 2: when the choices ARE the question): no letters; the answer is the circled item
      var it = ch.items.map(String), right = it[ch.right], why = ch.why || [];
      if (it.some(function (x, i) { return i !== ch.right && !why[i]; })) throw new Error('circle choices: every wrong item names its mistake');
      p.choices = { style: ch.style, items: it, letters: [], right: ch.right, why: why };
      // circle a word in a printed sentence (L4 balances): ch.pre / ch.post are the words around the items
      // ("The melon is" heavier / lighter "than the apple."); the renderers draw them on the same line
      if (ch.pre != null || ch.post != null) { p.choices.pre = String(ch.pre || ''); p.choices.post = String(ch.post || ''); }
      p.answer = right; p.answerParts = [right]; p.answerDigits = []; p.boxes = [];
      p.key = { answer: right + ' (circled)', parts: [right], mistake: it.map(function (x, i) { return i === ch.right ? '' : x + ' = ' + String(why[i]).replace(/\.$/, ''); }).filter(Boolean).join('; ') + '.' };
      if (ch.style === 'circle') p.readAloud = [p.readAloud, p.choices.pre != null ? [p.choices.pre, it.join(' or '), p.choices.post].join(' ').trim() : it.join(', ') + '.'].join(' ');
      if (bx) {
        p.choices.boxes = true;
        p.answer = right + '; ' + bx.answer; p.answerParts = bx.parts; p.answerDigits = bx.digits; p.boxes = bx.boxes;
        p.key.answer = right + ' (circled); ' + bx.answer; p.key.parts = bx.parts;
        p.readAloud = [p.story, p.prompt, it.join(' or ') + '.', p.frame.replace(/\[\]/g, 'blank')].filter(Boolean).join(' ');
      }
      return;
    }
    var L = LETTERS[ch.right];
    p.choices = { style: 'list', items: ch.items.map(String), letters: LETTERS.slice(0, ch.items.length), right: ch.right, why: ch.why || [] };
    p.answer = L; p.answerParts = [L]; p.answerDigits = []; p.boxes = [];
    p.key = { answer: L + ' (' + ch.items[ch.right] + ')', parts: [L], mistake: p.key.mistake };
    p.readAloud = [p.readAloud].concat(p.choices.letters.map(function (l, i) { return l + ': ' + ch.items[i] + '.'; })).join(' ');
  }
  function norm(P) { P = Object.assign({}, P || {}); if (!P.grade) throw new Error('params.grade is required'); gi(P.grade); return P; }

  // params.fit (30 Dec 2026): the operations of the lesson's own problem ("+", "−", "+−", "×", "÷", "<" for a comparison).
  // A type that mixes operations (True or False: + and −; a missing number in 9 + [] = 10 or 5 − [] = 3) then only makes
  // problems with one of them: the code's next numbers are tried until one fits, so a code still always gives the same problem.
  function opsIn(s) { s = String(s || ''); return (/\+/.test(s) ? '+' : '') + (/\u2212/.test(s) ? '\u2212' : '') + (/×/.test(s) ? '×' : '') + (/÷/.test(s) ? '÷' : '') + (/[<>]/.test(s) ? '<' : ''); }
  function opsOf(p) {      // one text for each sentence to judge, else one for the whole problem
    var rows = p.choices && p.choices.rows;
    if (rows) return rows.map(function (x) { return opsIn(x.text); });
    var s = opsIn([p.story, p.prompt, p.frame].join(' '));
    var w = [p.story, p.prompt].join(' ');      // counters and stories with no signs: how many are left, how many in all
    if (!s) s = /\b(left|away|gone|eats?|gives?)\b/i.test(w) ? '\u2212' : /\b(in all|altogether|join|come)\b/i.test(w) ? '+' : '';
    return [s || opsIn(p.answer) || opsIn(p.choices && p.choices.items ? p.choices.items.join(' ') : '')];
  }
  function fits(p, fit) { return opsOf(p).every(function (o) { return !!o && fit.split('').some(function (c) { return o.indexOf(c) >= 0; }); }); }
  function generate(type, params, level, seed) {
    if (!params || !params.fit) return generateOne(type, params, level, seed);
    var P = Object.assign({}, params), fit = P.fit; delete P.fit;
    var code = codeOf(seed == null ? 1 : seed);
    for (var i = 0; i < 60; i++) {
      var p = generateOne(type, P, level, i ? 'v' + (fnv(code + '|fit|' + i) % 1000000 + 1) : code);
      if (fits(p, fit)) { p.code = code; return p; }
    }
    throw new Error('Could not make a ' + type + ' problem with ' + fit);
  }

  function generateOne(type, params, level, seed) {
    if (!T[type]) throw new Error('Unknown type ' + type);
    level = level || 'same';
    if (['same', 'easier', 'harder'].indexOf(level) < 0) throw new Error('level must be same, easier or harder');
    var P = norm(params), code = codeOf(seed == null ? 1 : seed);
    if (P.story == null) P.story = true;
    var lt = levelTier(type, P, level), t = lt.list[lt.index];
    // the circle form draws the same numbers as the written form (only how the student answers changes)
    var rk = Object.assign({}, P); delete rk.form; delete rk.which;
    var r = makeRng([type, stable(rk), level, code]);
    for (var tries = 0; tries < 60; tries++) {
      var v = T[type].pick(r, t, P), core = T[type].build(v, P);
      var p = finish(type, P, level, lt.index, code, core, v);
      p.canEasier = lt.index > 0;
      if (P.avoid && P.avoid.indexOf(sig(p)) >= 0) continue;
      if (!leaks(p)) { p.values = v; p.canEasier = lt.index > 0; p.canHarder = lt.index < lt.list.length - 1; return p; }
    }
    throw new Error('Could not make a safe ' + type + ' problem');
  }
  // The lesson's own problem, drawn by the same engine (Original).
  function build(type, params, values) {
    var P = norm(params); P.story = false;
    var core = T[type].build(values, P), p = finish(type, P, 'original', P.tier != null ? P.tier : null, 'original', core, values);
    p.values = values; p.canEasier = canEasier(type, P); p.canHarder = canHarder(type, P);
    return p;
  }
  function example(type, params, seed) {
    var p = generate(type, Object.assign({}, params, { story: false }), 'same', 'v' + (parseCode(seed == null ? 1 : seed) + 7919));
    p.example = true; p.title = 'Example: watch first';
    return p;
  }
  // a choice problem with no frame keeps its claim in the story (Saad says: "..."), so the story counts there
  // a rows card (True or False on each line) is told apart by its lines too: two cards with new sentences are new problems
  // a word circled in a sentence (choices.pre / post: "4 is [less than] 5.") is told apart by its sentence, and a drawing the
  // teacher checks (meta.check 'teacher', types/pk.js) by its picture: the things given to copy or count on from
  // a claim to circle with boxes after it (choices.boxes) is told apart by its claim (the story) too
  function sig(p) { return p.type + '|' + p.prompt + '|' + p.frame + '|' + p.answer + (p.choices ? '|' + p.choices.items.join(';') + '|' + p.picture + (p.frame ? '' : '|' + p.story) + (p.choices.rows ? '|' + p.choices.rows.map(function (x) { return x.text; }).join(';') : '') + (p.choices.pre != null || p.choices.post != null ? '|' + p.choices.pre + '|' + p.choices.post : '') + (p.choices.boxes ? '|' + p.story : '') : '') + (!p.choices && p.meta && (p.meta.check === 'teacher' || p.meta.picSig) ? '|' + p.picture : ''); }

  // items: [{type, params, level?}] ; opts: {count: 4..12, level: same|easier|harder|mixed, layout: mixed|sections}
  function practicePage(items, opts, seed) {
    opts = opts || {};
    var count = opts.count || 8, code = codeOf(seed == null ? 1 : seed), lay = opts.layout || 'mixed';
    if (count < 4 || count > 12) throw new Error('count must be 4 to 12');
    var levels = opts.level === 'mixed' || !opts.level ? null : opts.level, problems = [], seen = [];
    var mixedLevels = function (i) { var f = i / count; return f < 1 / 3 ? 'easier' : f < 2 / 3 ? 'same' : 'harder'; };
    var order = [];
    if (lay === 'sections') {
      var per = Math.floor(count / items.length), extra = count % items.length;
      items.forEach(function (it, j) { for (var i = 0; i < per + (j < extra ? 1 : 0); i++) order.push({ it: it, sec: j, i: i, n: per + (j < extra ? 1 : 0) }); });
    } else for (var i = 0; i < count; i++) order.push({ it: items[i % items.length], sec: 0, i: i, n: count });
    order.forEach(function (o, idx) {
      // M19 Extra Practice builder: an item can carry its own level (Tim, 11 Dec: easier or harder per problem type)
      var itLv = o.it.level && o.it.level !== 'mixed' ? o.it.level : null;
      var lv = itLv || levels || (lay === 'sections' ? (function (k, n) { var f = k / n; return f < 1 / 3 ? 'easier' : f < 2 / 3 ? 'same' : 'harder'; })(o.i, o.n) : mixedLevels(idx));
      var P = Object.assign({}, o.it.params, { avoid: seen.slice() }), v = 'v' + (fnv(code + '|' + idx) % 1000000), p = null;
      // a small level (1 more within 5, halfway on a 0 to 10 line) has only a few problems: when this level has none left
      // that are not already on the page, the problem comes from the nearest other level (the page never repeats a problem)
      var tryLv = [lv].concat({ easier: ['same', 'harder'], same: ['harder', 'easier'], harder: ['same', 'easier'] }[lv] || []);
      for (var k = 0; k < tryLv.length && !p; k++) {
        try { p = generate(o.it.type, P, tryLv[k], v); lv = tryLv[k]; } catch (e) { }
      }
      if (!p) { // still none: the nearest tier further away that has one left (a tiny pool such as halfway on 0 to 10 lines)
        var lt0 = levelTier(o.it.type, norm(o.it.params), 'same'), err = null;
        for (var d = 2; d < lt0.list.length && !p; d++) [lt0.same + d, lt0.same - d].forEach(function (ti) {
          if (p || ti < 0 || ti >= lt0.list.length) return;
          try { p = generate(o.it.type, Object.assign({}, P, { tier: ti }), 'same', v); lv = ti > lt0.same ? 'harder' : 'easier'; } catch (e) { err = e; }
        });
        if (!p) throw err || new Error('Could not make a safe ' + o.it.type + ' problem');
      }
      p.number = idx + 1; p.section = o.sec; p.stars = lv === 'easier' ? 1 : lv === 'same' ? 2 : 3; p.code = code;
      seen.push(sig(p)); problems.push(p);
    });
    if (lay !== 'sections' && !levels) problems.forEach(function (p, i) { p.number = i + 1; });
    return {
      code: code, count: count, layout: lay, level: opts.level || 'mixed', problems: problems,
      key: problems.map(function (p) { return { number: p.number, answer: p.answer, parts: p.answerParts, boxes: p.boxes, mistake: p.key.mistake }; })
    };
  }

  var Regen = {
    version: '0.2', TYPES: T, LESSON_OBJECTS: LESSON_OBJECTS, objNoun: objNoun, drawObj: drawObj, GRADES: GRADES, GRADE_LABEL: GRADE_LABEL,
    list: function () { return Object.keys(T).map(function (k) { return { type: k, label: T[k].label, grades: T[k].grades }; }); },
    tiers: function (type, params) { return tiersFor(type, norm(params)); },
    levelTier: function (type, params, level) { var lt = levelTier(type, norm(params), level); return { index: lt.index, same: lt.same }; },
    generate: generate, opsOf: opsOf, fits: fits, build: build, example: example, practicePage: practicePage, canEasier: canEasier, canHarder: canHarder, tierFor: tierFor, sizeOf: sizeOf, sizeKey: sizeKey, tierForSize: tierForSize,
    parseCode: parseCode, codeOf: codeOf, studentText: studentText, signature: sig,
    util: { fmt: fmt, words: words, roundTo: roundTo, mulberry: mulberry, fnv: fnv }
  };
  // Plug-in hook for other strands (lessons/regen/strands/*.js): register a type with
  // { label, grades, defaults, tiers(P), pick(r, tier, P), build(values, P), defaultTier?, demo? }.
  // build() returns { prompt, story?, frame?, picture?, focus?, ans: [strings], join?, leak?, steps, mistake, meta, choices? }.
  // demo: [{ label, params, values, src }] adds the type to demo.html (Original is Regen.build(type, params, values)).
  // CPV problem families (true or false, find the mistake, matching, sorting, estimating, story banks) live in
  // lessons/regen/types/<family>.js, with their solvers in <family>_solve.js (run by regen_test.js).
  Regen.register = function (type, def) {
    if (T[type]) throw new Error('Type already registered: ' + type);
    T[type] = def; return Regen;
  };
  Regen.kit = {
    ri: ri, pick: pick, shuffle: shuffle, mulberry: mulberry, fnv: fnv, fmt: fmt, fmtDec: fmtDec, words: words,
    nd: nd, digitAt: digitAt, randD: randD, gi: gi, PLACE: PLACE, PLACE1: PLACE1, PLACE_SHORT: PLACE_SHORT, PV_COLOR: PV_COLOR,
    unitWord: unitWord, storyName: storyName, NAMES: NAMES, MISTAKE_NAMES: MISTAKE_NAMES, mistakeName: mistakeName,
    nameMistakes: nameMistakes, OBJECTS: OBJECTS, answerFrom: answerFrom, numBox: numBox,
    svgWrap: svgWrap, blocks: blocks, counters: counters, numPicture: numPicture, tenFrames: tenFrames, rowsOf: rowsOf,
    scatter: scatter, numberLine: numberLine, hopsChart: hopsChart, placeDigits: placeDigits, pvChart: pvChart,
    track: track, sideBySide: sideBySide, decStr: decStr, LETTERS: LETTERS, roundTo: roundTo, GRADE_LABEL: GRADE_LABEL
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = Regen;
  else root.Regen = Regen;
})(typeof window !== 'undefined' ? window : this);
