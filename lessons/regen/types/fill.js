/* Regenerate engine, CPV family: FILL IN THE PICTURE AND OPEN ANSWERS (lessons/regen/types/fill.js).
 *
 * Round 10 (19 Dec). Lesson shapes with 3 or more problems each that no type made yet. The answer boxes of the
 * pictures sit in the picture itself (meta.slots, as pv_pwm in pk4.js): the empty cells of a track, a table, a chart.
 * Every rule sets the lesson's own tier (Same = the lesson's level).
 *
 *   fl_track    K: a number track with empty cells (1 less each time / Count in tens / This track counts backwards)
 *   fl_stairs   K: towers of cubes (or ten frames) 1 less each time; 4, 3, [], []
 *   fl_table    K: the table 1 less | Number | 1 more, some cells empty
 *   fl_chart    G1, G4, G5: Write 690,018 in the chart (an empty place value chart, one box a column)
 *   fl_square   K, G1: a piece of the hundred square (120 chart) with empty cells
 *   fl_digit    G2, G4, G5: Write a digit to make it true. 621 > 6[]4 (open: any right digit; or exactly one right digit),
 *               and The numbers are in ascending order. Write the missing digit. 325, 3[]5, 345
 *   fl_open     K: Write 2 numbers between 10 and 15. / 17 is greater than []. / Make 4 > [] true. (open answers)
 *
 * Open answers: the box holds one right answer (the key shows it) and meta.keyNote says it is an example and lists
 * every right answer; the solver works out the whole set and checks the example is in it.
 * Solver: fill_solve.js (reads only the prompt, the story, the frame and the picture; for an open answer, the key's
 * example and note too, to check them against the set it works out).
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, shuffle = K.shuffle, fmt = K.fmt, nd = K.nd, svgWrap = K.svgWrap;
  var F = ' font-family="Andika,sans-serif"', NAVY = '#1F4E8C', CREAM = '#fff8e1', HEAD = '#dbe9f8';
  var GMAX = { PK: 20, K: 100, G1: 120, G2: 1000, G3: 9999, G4: 999999, G5: 9999999 };
  var TYPES = [];
  function reg(name, def) { Regen.register(name, def); TYPES.push(name); }
  function st(text, change, say) { return { text: text, change: change, say: say }; }
  function clampTier(list, i) { return Math.max(0, Math.min(list.length - 1, i)); }
  function copy(list) { return list.map(function (t) { return Object.assign({}, t); }); }
  // keep only the tiers that can be made for these params (a few seeds each)
  var OK = {};
  function keep(type, all, P) {
    var key = type + '|' + JSON.stringify(Object.keys(P).sort().filter(function (k) { return ['tier', 'avoid', 'story', 'n'].indexOf(k) < 0; }).map(function (k) { return [k, P[k]]; }));
    if (!OK[key]) OK[key] = all.map(function (t) {
      for (var s = 1; s <= 8; s++) { try { Regen.TYPES[type].pick(K.mulberry(s * 7919), t, P); return true; } catch (e) { /* next seed */ } }
      return false;
    });
    return all.filter(function (t, i) { return OK[key][i]; });
  }
  function slot(i, x, y, w, h) { return '<foreignObject data-slot="' + i + '" x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '"></foreignObject>'; }
  function cellText(x, y, v, fs) { return '<text x="' + x + '" y="' + y + '" text-anchor="middle" font-size="' + fs + '" font-weight="700"' + F + '>' + v + '</text>'; }
  // "0, 1, 2 or 3"
  function orList(a) { a = a.map(String); return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' or ' + a[a.length - 1]; }
  function andList(a) { a = a.map(String); return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]; }
  // the numbers a student reads on the page (a [] splits a number into its pieces)
  function pageTokens(s) { return (String(s).replace(/\[\]/g, ' ').match(/\d[\d,]*\d|\d/g) || []).map(function (x) { return x.replace(/,/g, ''); }); }
  function rowOf(cells, cw, h, fs, y0) {
    // cells: numbers or null (an answer slot); one row of boxes; returns { body, slots }
    var body = '', k = 0;
    cells.forEach(function (c, i) {
      var x = 2 + i * cw;
      body += '<g data-cell="' + i + '"><rect x="' + x + '" y="' + y0 + '" width="' + cw + '" height="' + h + '" fill="#fff" stroke="#222" stroke-width="2.5"/>' +
        (c == null ? '' : cellText(x + cw / 2, y0 + h / 2 + fs * 0.36, fmt(c), fs)) + '</g>';
    });
    return body;
  }

  // ======================================================================== fl_track
  // params.step 1 | 10; params.dir 'on' | 'back'; params.pat the cells: G given, _ empty ("GG_G__");
  // params.q 'less' (1 less each time. Write the numbers.), 'tens' (Count in tens. Complete the track.), 'back' (This
  // track counts backwards. Complete it.), 'fill' (Fill in the track.), 'say' (1. Complete the number track. 2. Say: "The
  // number after 49 is ___." with params.sayw 'after' | 'before').
  var TR1 = [{ lo: 1, hi: 10, simple: 1 }, { lo: 10, hi: 20, simple: 1 }, { lo: 20, hi: 50, simple: 1 }, { lo: 45, hi: 99, big: 1, simple: 1 }, { lo: 90, hi: 100, end: 1, simple: 1 }, { lo: 100, hi: 120, simple: 1 }];
  var TR10 = [{ lo: 10, hi: 50, simple: 1 }, { lo: 10, hi: 100, simple: 1 }, { lo: 1, hi: 99, off: 1, simple: 1 }, { lo: 1, hi: 120, off: 1, simple: 1 }];
  function trackPic(cells) {
    var n = cells.length, cw = n > 7 ? 74 : 84, h = 66, body = rowOf(cells, cw, h, 28, 2), k = 0;
    cells.forEach(function (c, i) { if (c == null) body += slot(k++, 2 + i * cw + 6, 8, cw - 12, h - 12); });
    return svgWrap(n * cw + 4, h + 4, body, 'number track');
  }
  reg('fl_track', {
    label: 'Fill the number track', grades: ['K', 'G1'], defaults: {},
    tiers: function (P) {
      var all = (P.step === 10 ? TR10 : TR1).filter(function (t) { return t.lo < GMAX[P.grade] && !(P.grade === 'K' && (t.off || t.lo >= 100)); });
      return keep('fl_track', copy(all), P);
    },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 2); },
    pick: function (r, t, P) {
      var pat = P.pat || 'GG___', n = pat.length, step = P.step || 1, back = P.dir === 'back', hi = Math.min(t.hi, GMAX[P.grade]);
      for (var tries = 0; tries < 300; tries++) {
        var first, span = step * (n - 1);
        if (hi - span < t.lo) throw new Error('fl_track: too long for the tier');
        if (step === 10) {
          if (t.off) { first = ri(r, t.lo, hi - span); if (first % 10 === 0) continue; }
          else first = 10 * ri(r, Math.max(1, Math.ceil(t.lo / 10)), Math.floor((hi - span) / 10));
        } else first = ri(r, t.lo, hi - span);
        var vals = []; for (var i = 0; i < n; i++) vals.push(first + i * step);
        if (vals[0] < t.lo || vals[n - 1] > hi) continue;
        if (t.end && vals[n - 1] !== 100) continue;
        if ((t.big && vals[n - 1] <= 50) || (t.off && t.hi > 100 && vals[n - 1] <= 100)) continue;   // past 50; past 100
        if (t.hi === 100 && step === 10 && vals[n - 1] < 60) continue;
        if (back) vals.reverse();
        if (step === 1 && t.lo >= 20 && t.lo < 100 && !t.end && !vals.slice(1).some(function (x) { return x % 10 === 0; })) continue;   // the track reaches a ten
        var q = P.q || 'fill', vp = null;
        if (q !== 'say' && r() < 0.5) {   // the given cells in other places (as many): more problems to pick from
          var idx = shuffle(r, Array.from({ length: n }, function (x, i) { return i; })), gN = pat.split('G').length - 1;
          vp = Array.from({ length: n }, function (x, i) { return idx.indexOf(i) < gN ? 'G' : '_'; }).join('');
          if (vp === pat || (step === 1 && (q === 'fill') && vp.indexOf('GG') < 0)) vp = null;
        }
        return vp ? { vals: vals, pat: vp } : { vals: vals };
      }
      throw new Error('fl_track: no track');
    },
    build: function (v, P) {
      var pat = v.pat || P.pat || 'GG___', step = P.step || 1, back = P.dir === 'back', q = P.q || 'fill', vals = v.vals;
      var cells = vals.map(function (x, i) { return pat[i] === '_' ? null : x; });
      var ans = vals.filter(function (x, i) { return pat[i] === '_'; }).map(fmt), given = vals.filter(function (x, i) { return pat[i] !== '_'; }).map(fmt);
      var prompt = { less: '1 less each time. Write the numbers.', tens: 'Count in tens. Complete the track.', back: 'This track counts backward. Complete it.', fill: 'Fill in the track.' }[q];
      var sayAns = null;
      if (q === 'say') {
        var fb = pat.indexOf('_');
        if (P.sayw === 'before') { var g = pat.indexOf('G', fb); prompt = '1. Complete the number track. 2. Say: \u201cThe number before ' + fmt(vals[g]) + ' is ___.\u201d'; sayAns = fmt(vals[g] - (back ? -step : step)); }
        else { prompt = '1. Complete the number track. 2. Say: \u201cThe number after ' + fmt(vals[fb - 1]) + ' is ___.\u201d'; sayAns = fmt(vals[fb - 1] + (back ? -step : step)); }
      }
      var how = step === 10 ? (back ? '10 less each time' : '10 more each time') : back ? '1 less each time' : '1 more each time';
      var steps = [st('Read the numbers you know.', given.join(', '), 'These numbers are on the track.'),
        st('Find the rule: ' + how + '.', how, back ? 'The numbers go down.' : 'The numbers go up.'),
        st('Fill each empty box.', ans.join(', '), 'Say the numbers as you write them.')];
      if (sayAns) steps.push(st('Say the sentence.', ans.join(', ') + '; ' + sayAns, 'The answer is ' + sayAns + '.'));
      var cross = step === 1 && !back ? vals.find(function (x, i) { return pat[i] === '_' && i > 0 && x % 10 === 0 && x > 10 && x < 100; }) : null;
      var mistake = step === 10 ? 'Counting in ones (' + fmt(vals[0] + (back ? -1 : 1)) + ' after ' + fmt(vals[0]) + '): count in tens.' :
        back ? 'Writing the numbers going up: this track goes down by 1 each time.' :
        cross ? fmt(cross - 10) + ' = wrote ' + fmt(cross - 10) + ' after ' + fmt(cross - 1) + '; after ' + fmt(cross - 1) + ' comes the next ten, ' + fmt(cross) + '.' : 'Skipping a number: write every number, 1 more each time.';
      return { prompt: prompt, frame: '', picture: trackPic(cells), ans: ans, join: ', ', steps: steps, mistake: mistake,
        meta: { max: Math.max.apply(null, vals), slots: ans.length, answerText: ans.join(', ') } };
    },
    demo: [
      { label: 'K, 1 less from 10', params: { grade: 'K', step: 1, dir: 'back', pat: 'GG_G__', q: 'less', tier: 0 }, values: { vals: [10, 9, 8, 7, 6, 5] }, src: 'KG · 1 less · You Do 9: "1 less each time. Write the numbers." (10, 9, _, 7, _, _)' },
      { label: 'K, count in tens', params: { grade: 'K', step: 10, dir: 'on', pat: 'G_G_G', q: 'tens', tier: 0 }, values: { vals: [10, 20, 30, 40, 50] }, src: 'KG · 20, 30, 40 and 50 · You Do 6: "Count in tens. Complete the track."' },
      { label: 'K, after 49', params: { grade: 'K', step: 1, dir: 'on', pat: 'GG_____', q: 'say', sayw: 'after', tier: 3 }, values: { vals: [48, 49, 50, 51, 52, 53, 54] }, src: 'KG · Count from 50 to 100 · I Do 1: "1. Complete the number track. 2. Say: The number after 49 is ___."' }]
  });

  // ======================================================================== fl_stairs
  // K: towers of cubes (params.obj 'cubes') or ten frames (obj 'counters'), each 1 less than the one before.
  // params.len how many; params.given how many numbers the frame gives (4, 3, [], []). Tiers: the first tower 3 to 5, 6 to 8, 9 to 10.
  var STT = [{ lo: 3, hi: 5, simple: 1 }, { lo: 6, hi: 8, simple: 1 }, { lo: 9, hi: 10, simple: 1 }];
  var CUBE = ['#3f9b3a', '#f2c300', '#2f6fbd'];
  function stairsPic(ns, obj) {
    var body = '';
    if (obj === 'counters') {
      var s = 30, fw = 5 * s, gap = 22;
      ns.forEach(function (n, f) {
        var x0 = 2 + f * (fw + gap), g = '';
        for (var i = 0; i < 10; i++) {
          var cx = x0 + (i % 5) * s, cy = 2 + Math.floor(i / 5) * s;
          g += '<rect x="' + cx + '" y="' + cy + '" width="' + s + '" height="' + s + '" fill="#fff" stroke="#333" stroke-width="2"/>';
          if (i < n) g += '<circle cx="' + (cx + s / 2) + '" cy="' + (cy + s / 2) + '" r="' + (s * 0.4) + '" fill="#e63946" stroke="#7a1d22" stroke-width="1.5"/>';
        }
        body += '<g data-part="frame">' + g + '</g>';
      });
      return svgWrap(ns.length * (fw + gap) - gap + 4, 2 * s + 4, body, 'ten frames');
    }
    var top = ns[0], c = top > 7 ? 24 : 30, gapX = c + 22, H = top * c;
    ns.forEach(function (n, t) {
      var x = 2 + t * gapX, g = '';
      for (var i = 0; i < n; i++) g += '<rect data-cube="1" x="' + x + '" y="' + (2 + H - (i + 1) * c) + '" width="' + c + '" height="' + c + '" fill="' + CUBE[t % 3] + '" stroke="#222" stroke-width="1.8"/>';
      body += '<g data-part="tower">' + g + '</g>';
    });
    return svgWrap(ns.length * gapX - 22 + 4, H + 4, body, 'cube towers');
  }
  reg('fl_stairs', {
    label: 'Count back: towers 1 less each time', grades: ['K', 'G1'], defaults: {},
    tiers: function (P) { return keep('fl_stairs', copy(STT), P); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 0); },
    pick: function (r, t, P) {
      var len = P.len || 4;
      if (t.hi < len) throw new Error('fl_stairs: too short');
      var n = ri(r, Math.max(t.lo, len), t.hi), given = P.given == null ? 2 : P.given, giv = null;
      if (given >= 1 && given < len && r() < 0.5) {   // the given numbers in other places (the first one stays): more problems to pick from
        var rest = shuffle(r, Array.from({ length: len - 1 }, function (x, i) { return i + 1; })).slice(0, given - 1);
        giv = [0].concat(rest).sort(function (a, b) { return a - b; });
      }
      return giv ? { n: n, giv: giv } : { n: n };
    },
    build: function (v, P) {
      var len = P.len || 4, given = P.given == null ? 2 : P.given, obj = P.obj || 'cubes', ns = [];
      for (var i = 0; i < len; i++) ns.push(v.n - i);
      var isG = function (i) { return v.giv ? v.giv.indexOf(i) >= 0 : i < given; };
      var frame = ns.map(function (x, i) { return isG(i) ? String(x) : '[]'; }).join(', '), ans = ns.filter(function (x, i) { return !isG(i); }).map(String);
      var thing = obj === 'counters' ? 'counters' : 'cubes';
      var steps = [st('Count the ' + thing + ' in the first ' + (obj === 'counters' ? 'frame' : 'tower') + '.', String(ns[0]), 'Touch each one and count.'),
        st('Each one has 1 less.', ns.slice(0, Math.max(2, given)).join(', '), 'Count back 1 each time.'),
        st('Write the numbers.', ans.join(', '), 'The numbers go down: ' + ns.join(', ') + '.')];
      return { prompt: 'Count the ' + thing + '. Write the numbers.', frame: frame, picture: stairsPic(ns, obj), ans: ans, join: ', ', leak: '', steps: steps,
        mistake: 'Counting up: the ' + (obj === 'counters' ? 'frames have' : 'towers get') + ' 1 less each time, so the numbers go down.', meta: { n: v.n, max: v.n } };
    },
    demo: [
      { label: 'K, 4, 3, [], []', params: { grade: 'K', obj: 'cubes', len: 4, given: 2, tier: 0 }, values: { n: 4 }, src: 'KG · Count backward within 10 · You Do 1: "Count the cubes. Write the numbers." 4, 3, _, _' },
      { label: 'K, ten frames 4, 3, 2', params: { grade: 'K', obj: 'counters', len: 3, given: 0, tier: 0 }, values: { n: 4 }, src: 'KG · Count backward within 10 · We Do 3: "Count the counters. Write the numbers."' }]
  });

  // ======================================================================== fl_table
  // K: 1 less | Number | 1 more. params.rows 1 | 2; params.blank 'less' (the 1 less cell is empty) or 'both'.
  var TBT = [{ lo: 3, hi: 6, simple: 1 }, { lo: 3, hi: 9, six: 1, simple: 1 },   // never 2: its 1 less is the 1 of the column names
    { lo: 11, hi: 19, simple: 1 }, { lo: 21, hi: 49, simple: 1 }, { lo: 51, hi: 99, cross: 1, simple: 1 }];
  function tablePic(rows, blank) {
    var cw = 150, hh = 50, rh = 64, body = '', k = 0, W = 3 * cw;
    ['1 less', 'Number', '1 more'].forEach(function (h, c) {
      body += '<g data-head="' + c + '"><rect x="' + (2 + c * cw) + '" y="2" width="' + cw + '" height="' + hh + '" fill="' + HEAD + '" stroke="#222" stroke-width="2.5"/>' + cellText(2 + c * cw + cw / 2, 2 + hh / 2 + 8, h, 22) + '</g>';
    });
    rows.forEach(function (n, r) {
      var vals = [n - 1, n, n + 1], y = 2 + hh + r * rh;
      vals.forEach(function (x, c) {
        var empty = c === 0 || (c === 2 && blank === 'both');
        body += '<g data-cell="' + r + ',' + c + '"><rect x="' + (2 + c * cw) + '" y="' + y + '" width="' + cw + '" height="' + rh + '" fill="' + (c === 1 ? CREAM : '#fff') + '" stroke="#222" stroke-width="2.5"/>' +
          (empty ? '' : cellText(2 + c * cw + cw / 2, y + rh / 2 + 10, fmt(x), 30)) + '</g>';
        if (empty) body += slot(k++, 2 + c * cw + 30, y + 6, cw - 60, rh - 12);
      });
    });
    return svgWrap(W + 4, hh + rows.length * rh + 4, body, '1 less and 1 more table');
  }
  reg('fl_table', {
    label: 'Complete the table: 1 less and 1 more', grades: ['K', 'G1'], defaults: {},
    tiers: function (P) { return keep('fl_table', copy(TBT.filter(function (t) { return t.hi < GMAX[P.grade]; })), P); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      var k = P.rows || 1;
      for (var tries = 0; tries < 200; tries++) {
        var rows = [];
        for (var g = 0; g < 50 && rows.length < k; g++) { var n = ri(r, t.lo, t.hi); if (rows.every(function (x) { return Math.abs(x - n) >= 3; })) rows.push(n); }
        if (rows.length < k) continue;
        if (t.six && !rows.some(function (n) { return n >= 7; })) continue;
        if (t.cross && !rows.some(function (n) { return n % 10 === 0 || n % 10 === 9; })) continue;
        if (!t.cross && t.lo > 10 && rows.some(function (n) { return n % 10 === 0 || n % 10 === 9; })) continue;
        return { rows: rows };
      }
      throw new Error('fl_table');
    },
    build: function (v, P) {
      var blank = P.blank || 'less', rows = v.rows, ans = [];
      rows.forEach(function (n) { ans.push(fmt(n - 1)); if (blank === 'both') ans.push(fmt(n + 1)); });
      var steps = [st('Read the number in the middle.', rows.map(fmt).join(', '), 'Start at the number.'),
        st('1 less: count back 1.', rows.map(function (n) { return fmt(n - 1); }).join(', '), '1 less than ' + fmt(rows[0]) + ' is ' + fmt(rows[0] - 1) + '.')];
      if (blank === 'both') steps.push(st('1 more: count on 1.', rows.map(function (n) { return fmt(n + 1); }).join(', '), '1 more than ' + fmt(rows[0]) + ' is ' + fmt(rows[0] + 1) + '.'));
      steps.push(st('Write the numbers in the table.', ans.join(', '), 'Check each row.'));
      return { prompt: blank === 'both' ? 'Fill in the table.' : 'Complete the table.', frame: '', picture: tablePic(rows, blank), ans: ans, join: ', ', steps: steps,
        mistake: fmt(rows[0] + 1) + ' in the 1 less box = wrote 1 more, not 1 less.', meta: { max: Math.max.apply(null, rows) + 1, slots: ans.length, answerText: ans.join(', ') } };
    },
    demo: [
      { label: 'K, 1 less than 8', params: { grade: 'K', rows: 1, blank: 'less', tier: 1 }, values: { rows: [8] }, src: 'KG · 1 less · We Do 4: "Complete the table." (_, 8, 9)' },
      { label: 'K, 2 rows', params: { grade: 'K', rows: 2, blank: 'less', tier: 1 }, values: { rows: [6, 2] }, src: 'KG · 1 less · You Do 7: "Complete the table." (_, 6, 7 and _, 2, 3)' },
      { label: 'K, 1 less and 1 more than 45', params: { grade: 'K', rows: 1, blank: 'both', tier: 3 }, values: { rows: [45] }, src: 'KG · 1 more, 1 less · You Do 6: "Fill in the table." (_, 45, _)' }]
  });

  // ======================================================================== fl_chart
  // Write 690,018 in the chart. An empty place value chart with a column for each digit; one box a column.
  // params.head 'words' (Tens, Ones), 'short' (HTh ... O), 'groups' (Millions / Thousands / Ones over O, H T O, H T O).
  var CHT = {
    G1: [{ D: 2, z: 0 }, { D: 2, z: 1 }, { D: 3, z: -1 }], G2: [{ D: 2, z: 0 }, { D: 3, z: 0 }, { D: 3, z: 1 }], G3: [{ D: 3, z: 0 }, { D: 3, z: 1 }, { D: 4, z: 0 }, { D: 4, z: 1 }],
    G4: [{ D: 4, z: 0 }, { D: 5, z: 0 }, { D: 5, z: 1 }, { D: 6, z: 0 }, { D: 6, z: 1 }, { D: 6, z: 2 }, { D: 6, z: 3 }],
    G5: [{ D: 5, z: 0 }, { D: 6, z: 0 }, { D: 6, z: 1 }, { D: 7, z: 0 }, { D: 7, z: 1 }, { D: 7, z: 2 }, { D: 7, z: 3 }]
  };
  var KEYS = ['O', 'T', 'H', 'Th', 'TTh', 'HTh', 'M'], WORDS = ['Ones', 'Tens', 'Hundreds', 'Thousands', 'Ten thousands', 'Hundred thousands', 'Millions'];
  var TINT = { M: '#d0ede6', HTh: '#f6dcc8', TTh: '#e8d9f0', Th: '#d3e3f8', H: '#d6ecd0', T: '#fdeebd', O: '#f8cfca' };
  var GROUP = ['Ones', 'Thousands', 'Millions'], INGRP = ['O', 'T', 'H'];
  function chartPic(D, head) {
    var cw = head === 'words' ? 120 : 72, body = '', y = 2, hh = 44, ch = 78;
    if (head === 'groups') {
      for (var g = Math.floor((D - 1) / 3); g >= 0; g--) {
        var ks = [0, 1, 2].map(function (j) { return g * 3 + j; }).filter(function (k) { return k < D; }), x0 = 2 + (D - 1 - ks[ks.length - 1]) * cw, w = ks.length * cw;
        body += '<g data-group="' + GROUP[g] + '"><rect x="' + x0 + '" y="2" width="' + w + '" height="36" fill="' + TINT[KEYS[g * 3]] + '" stroke="#222" stroke-width="2"/>' + cellText(x0 + w / 2, 27, GROUP[g], ks.length === 1 ? 14 : 20) + '</g>';
      }
      y = 38; hh = 38;
    }
    for (var k = D - 1; k >= 0; k--) {
      var x = 2 + (D - 1 - k) * cw, lab = head === 'words' ? WORDS[k] : head === 'groups' ? INGRP[k % 3] : KEYS[k];
      body += '<g data-col="' + k + '"><rect x="' + x + '" y="' + y + '" width="' + cw + '" height="' + hh + '" fill="' + TINT[KEYS[k]] + '" stroke="#222" stroke-width="2"/>' + cellText(x + cw / 2, y + hh / 2 + 7, lab, head === 'words' ? 22 : 20) + '</g>' +
        '<rect x="' + x + '" y="' + (y + hh) + '" width="' + cw + '" height="' + ch + '" fill="#fff" stroke="#222" stroke-width="2"/>' + slot(D - 1 - k, x + (cw - 56) / 2, y + hh + 8, 56, ch - 16);
    }
    return svgWrap(D * cw + 4, y + hh + ch + 4, body, 'place value chart');
  }
  reg('fl_chart', {
    label: 'Write a number in the place value chart', grades: ['G1', 'G2', 'G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) { return copy(CHT[P.grade]); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 400; tries++) {
        var n;
        if (t.z < 0) n = ri(r, 100, GMAX[P.grade]);
        else {
          var ds = [ri(r, 1, 9)];
          for (var i = 1; i < t.D; i++) ds.push(ri(r, 1, 9));
          var at = shuffle(r, ds.map(function (x, i) { return i; }).slice(1)).slice(0, t.z);
          at.forEach(function (i) { ds[i] = 0; });
          n = Number(ds.join(''));
        }
        if (n > GMAX[P.grade]) continue;
        return { n: n };
      }
      throw new Error('fl_chart');
    },
    build: function (v, P) {
      var n = v.n, s = String(n), D = s.length, head = P.head || 'short', ans = s.split('');
      var cols = ans.map(function (d, i) { return (head === 'words' ? WORDS : KEYS)[D - 1 - i] + ' ' + d; });
      var zero = /0/.test(s);
      var steps = [st('Read the number: ' + fmt(n) + '.', D + ' digits, ' + D + ' columns', 'One digit goes in each column.'),
        st('Start at the left: the ' + WORDS[D - 1].toLowerCase() + ' digit.', cols[0], 'The first digit is ' + ans[0] + '.'),
        st('Write each digit in its column.', ans.join(', '), cols.join(', ') + '.')];
      return { prompt: 'Write ' + fmt(n) + ' in the chart.', frame: '', picture: chartPic(D, head), ans: ans, join: ', ', steps: steps,
        mistake: zero ? 'Leaving the 0 box empty: write 0 to hold the place.' : 'Starting at the right: the first digit goes in the ' + WORDS[D - 1].toLowerCase() + ' column.',
        meta: { n: n, max: n, slots: D, answerText: ans.join(', ') } };
    },
    demo: [
      { label: 'G1, 60', params: { grade: 'G1', head: 'words', tier: 1 }, values: { n: 60 }, src: 'Grade 1 · Use a place value chart · Exit ticket 2: "Write 60 in the chart."' },
      { label: 'G4, 690,018', params: { grade: 'G4', head: 'short', tier: 5 }, values: { n: 690018 }, src: 'Grade 4 · Numbers to 1,000,000 · You Do 5: "Write 690,018 in the chart."' },
      { label: 'G5, 1,204,514', params: { grade: 'G5', head: 'groups', tier: 4 }, values: { n: 1204514 }, src: 'Grade 5 · Numbers to 10,000,000 · You Do 6: "Write 1,204,514 in the chart."' }]
  });

  // ======================================================================== fl_square
  // A piece of the hundred square (params.q 'hundred') or the 120 chart (q '120'): 5 columns, params.rows rows, 2 empty cells a row.
  var SQT = {
    K: [{ lo: 11, hi: 50 }, { lo: 51, hi: 99 }, { lo: 51, hi: 100, last: 1 }],
    G1: [{ lo: 11, hi: 100 }, { lo: 101, hi: 120 }, { lo: 81, hi: 120, cross: 1 }]
  };
  function squarePic(grid) {
    var cw = 78, h = 64, body = '', k = 0;
    grid.forEach(function (row, r) {
      row.forEach(function (c, i) {
        var x = 2 + i * cw, y = 2 + r * h;
        body += '<g data-cell="' + r + ',' + i + '"><rect x="' + x + '" y="' + y + '" width="' + cw + '" height="' + h + '" fill="#fff" stroke="#222" stroke-width="2.2"/>' + (c == null ? '' : cellText(x + cw / 2, y + h / 2 + 10, fmt(c), 28)) + '</g>';
        if (c == null) body += slot(k++, x + 8, y + 6, cw - 16, h - 12);
      });
    });
    return svgWrap(5 * cw + 4, grid.length * h + 4, body, 'hundred square');
  }
  reg('fl_square', {
    label: 'Fill in the hundred square', grades: ['K', 'G1'], defaults: {},
    tiers: function (P) { return keep('fl_square', copy(SQT[P.grade]), P); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      var R = P.rows || 3;
      for (var tries = 0; tries < 400; tries++) {
        var s = ri(r, t.lo, t.hi), last = s + (R - 1) * 10 + 4;
        if ((s - 1) % 10 > 5 || last > t.hi) continue;
        if (t.last && last !== 100) continue;
        if (t.cross && !(s < 100 && last > 100)) continue;
        var blanks = [];
        for (var i = 0; i < R; i++) { var b = shuffle(r, [0, 1, 2, 3, 4]).slice(0, 2).sort(); blanks.push(b); }
        // the rows do not all have the same empty cells
        if (R > 1 && blanks.every(function (b) { return b.join() === blanks[0].join(); })) continue;
        return { s: s, blanks: blanks };
      }
      throw new Error('fl_square');
    },
    build: function (v, P) {
      var R = v.blanks.length, grid = [], ans = [];
      for (var r = 0; r < R; r++) {
        var row = [];
        for (var c = 0; c < 5; c++) { var x = v.s + r * 10 + c; if (v.blanks[r].indexOf(c) >= 0) { row.push(null); ans.push(fmt(x)); } else row.push(x); }
        grid.push(row);
      }
      var q = P.q || 'hundred';
      var steps = [st('Each row goes up by 1.', fmt(v.s) + ', ' + fmt(v.s + 1) + ', ' + fmt(v.s + 2), 'Count on 1 along a row.'),
        st('Each column goes up by 10.', fmt(v.s) + ', ' + fmt(v.s + 10), 'The number below is 10 more.'),
        st('Fill each empty box.', ans.join(', '), 'Check: 1 more across, 10 more down.')];
      return { prompt: q === '120' ? 'Fill in the 120 chart.' : 'Complete the hundred square.', frame: '', picture: squarePic(grid), ans: ans, join: ', ', steps: steps,
        mistake: 'Writing 1 more going down: the number below is 10 more.', meta: { max: v.s + (R - 1) * 10 + 4, slots: ans.length, answerText: ans.join(', ') } };
    },
    demo: [
      { label: 'K, 66 to 90', params: { grade: 'K', q: 'hundred', rows: 3, tier: 1 }, values: { s: 66, blanks: [[1, 4], [0, 3], [2, 4]] }, src: 'KG · Count from 50 to 100 · You Do 7: "Complete the hundred square."' },
      { label: 'G1, 103 to 117', params: { grade: 'G1', q: '120', rows: 2, tier: 1 }, values: { s: 103, blanks: [[1, 4], [0, 3]] }, src: 'Grade 1 · Count on to 120 · We Do 2: "Fill in the 120 chart."' }]
  });

  // ======================================================================== fl_digit
  // form 'cmp': Write a digit to make it true. 621 > 6[]4 (params.lines 1 | 2). The number with the box is the given number
  // with one digit hidden. params.uniq 1: exactly one digit works on each line (43[],500 > 438,500); otherwise 2 to 8 digits
  // work (the box shows one, the key note lists them all). params.sign '>' with the given number first (the lessons' open form).
  // form 'order': The numbers are in ascending order. Write the missing digit. 325, 3[]5, 345 (exactly one digit).
  function digitTiers(P) {
    var maxD = nd(GMAX[P.grade] + 1) - 1, all = [];
    if (P.form === 'order') return [{ D: 2, k: 1, simple: 1 }, { D: 3, k: 1, simple: 1 }, { D: 3, k: 2, simple: 1 }];
    for (var D = P.uniq ? 3 : 2; D <= maxD; D++) all.push({ D: D, simple: 1 });
    return all;
  }
  function cmpOk(a, sign, b) { return sign === '>' ? a > b : a < b; }
  function cmpLine(r, D, uniq, P) {
    for (var tries = 0; tries < 400; tries++) {
      var ds = [ri(r, 1, 9)]; for (var i = 1; i < D; i++) ds.push(ri(r, 0, 9));
      var N = Number(ds.join('')), at = ri(r, 0, D - 1);
      var boxFirst = uniq ? true : false, sign = uniq ? (r() < 0.5 ? '>' : '<') : (P.sign || '>');
      var set = [];
      for (var d = at === 0 ? 1 : 0; d <= 9; d++) {
        if (d === ds[at]) continue;
        var B = ds.slice(); B[at] = d; var b = Number(B.join(''));
        if (boxFirst ? cmpOk(b, sign, N) : cmpOk(N, sign, b)) set.push(d);
      }
      if (uniq ? set.length !== 1 : set.length < 2 || set.length > 8) continue;
      // write the boxed number with its commas: format a stand-in and put the box where the hidden digit is
      var s = String(N), stand = s.slice(0, at) + 'X' + s.slice(at + 1), out = '', cnt = 0;
      for (var j = stand.length - 1; j >= 0; j--) { out = stand[j] + out; cnt++; if (cnt % 3 === 0 && j > 0 && D >= 4) out = ',' + out; }
      var boxed = out.replace('X', '[]'), line = boxFirst ? boxed + ' ' + sign + ' ' + fmt(N) : fmt(N) + ' ' + sign + ' ' + boxed;
      var toks = pageTokens(line), okEx = set.filter(function (x) { return toks.indexOf(String(x)) < 0; });
      if (!okEx.length) continue;
      return { N: N, at: at, sign: sign, boxFirst: boxFirst, line: line, set: set, ex: okEx[ri(r, 0, okEx.length - 1)] };
    }
    throw new Error('fl_digit: no line');
  }
  reg('fl_digit', {
    label: 'Write a digit to make it true', grades: ['G2', 'G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) { return keep('fl_digit', digitTiers(P), P); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      if (P.form === 'order') {
        for (var tries = 0; tries < 300; tries++) {
          var p10 = Math.pow(10, t.k - 1), top = Math.pow(10, t.D), mid = ri(r, Math.pow(10, t.D - 1), top - 1), dig = Math.floor(mid / p10) % 10;
          if (dig < 1 || dig > 8 || mid - p10 < Math.pow(10, t.D - 1) || mid + p10 >= top) continue;
          if (t.D === 2 && dig < 2) continue;
          var s = String(mid), i = t.D - t.k, frame = fmt(mid - p10) + ', ' + s.slice(0, i) + '[]' + s.slice(i + 1) + ', ' + fmt(mid + p10);
          if (pageTokens(frame).indexOf(String(dig)) >= 0) continue;
          return { mid: mid, k: t.k };
        }
        throw new Error('fl_digit order');
      }
      var lines = [];
      for (var l = 0; l < (P.lines || 1); l++) { var ln = cmpLine(r, t.D, !!P.uniq, P); if (lines.some(function (x) { return x.line === ln.line; })) { l--; continue; } lines.push(ln); }
      return { lines: lines };
    },
    build: function (v, P) {
      if (P.form === 'order') {
        var p10 = Math.pow(10, v.k - 1), mid = v.mid, s = String(mid), i = s.length - v.k, dig = Math.floor(mid / p10) % 10, place = K.PLACE[v.k - 1];
        var frame = fmt(mid - p10) + ', ' + s.slice(0, i) + '[]' + s.slice(i + 1) + ', ' + fmt(mid + p10);
        var steps = [st('Ascending: smallest to greatest.', fmt(mid - p10) + ' < ? < ' + fmt(mid + p10), 'The middle number is between the other two.'),
          st('Compare the ' + place + ' digits.', (dig - 1) + ' and ' + (dig + 1), 'The ' + place + ' digit is between ' + (dig - 1) + ' and ' + (dig + 1) + '.'),
          st('Write the missing digit.', String(dig) + ' (' + fmt(mid) + ')', 'The number is ' + fmt(mid) + '.')];
        return { prompt: 'The numbers are in ascending order. Write the missing digit.', frame: frame, picture: '', ans: [String(dig)], steps: steps,
          mistake: (dig + 2) + ' = the number would be greater than ' + fmt(mid + p10) + ', not between.', meta: { n: mid, max: mid + p10 } };
      }
      var L = v.lines, ans = L.map(function (x) { return String(x.ex); }), uniq = !!P.uniq;
      var plc = function (x) { return K.PLACE[String(x.N).length - 1 - x.at]; };
      var x0 = L[0], N0 = String(x0.N), d0 = Number(N0[x0.at]);
      var steps = [st('Compare the digits from the left.', 'the ' + plc(x0) + ' decide', 'The places before the box are the same.'),
        st('The box must be ' + (x0.boxFirst === (x0.sign === '>') ? 'greater' : 'less') + ' than ' + d0 + '.', orList(x0.set), d0 + ' makes them equal, and equal is not ' + (x0.sign === '>' ? 'greater' : 'less') + '.')];
      if (L.length > 1) steps.push(st('Do the same on line 2.', orList(L[1].set), 'The ' + plc(L[1]) + ' decide on line 2.'));
      steps.push(st(uniq ? 'Write the digit.' : 'Write one digit that works.', ans.join(', '), uniq ? 'Only ' + andList(ans) + ' work' + (ans.length > 1 ? '' : 's') + '.' : 'Check: the sentence is true.'));
      var note = uniq ? null : 'For example ' + ans[0] + '. Any of these digits is right: ' + orList(x0.set) + '.';
      return { prompt: 'Write a digit to make it true.', frame: L.map(function (x) { return x.line; }).join('\n'), picture: '', ans: ans, join: ', ', steps: steps,
        mistake: L.map(function (x) { return String(x.N)[x.at]; }).join(', ') + ' = the numbers are then equal, and equal is not ' + (x0.sign === '>' ? 'greater' : 'less') + '.',
        meta: { max: Math.max.apply(null, L.map(function (x) { return x.N; })), n: x0.N, keyNote: note, open: uniq ? null : L.map(function (x) { return x.set; }) } };
    },
    demo: [
      { label: 'G2, 621 > 6[]4', params: { grade: 'G2', form: 'cmp', tier: 1 }, values: { lines: [{ N: 621, at: 1, sign: '>', boxFirst: false, line: '621 > 6[]4', set: [0, 1], ex: 1 }] }, src: 'Grade 2 · Compare numbers to 1,000 · You Do 9: "Write a digit to make it true." 621 > 6_4' },
      { label: 'G4, two lines, one digit each', params: { grade: 'G4', form: 'cmp', uniq: 1, lines: 2, tier: 3 }, values: { lines: [{ N: 438500, at: 2, sign: '>', boxFirst: true, line: '43[],500 > 438,500', set: [9], ex: 9 }, { N: 915000, at: 1, sign: '<', boxFirst: true, line: '9[]5,000 < 915,000', set: [0], ex: 0 }] }, src: 'Grade 4 · Compare and order numbers to 1,000,000 · You Do 7: "Write a digit to make it true."' },
      { label: 'G2, 425, 4[]5, 445', params: { grade: 'G2', form: 'order', tier: 1 }, values: { mid: 435, k: 2 }, src: 'Grade 2 · Order numbers to 1,000 · You Do 7: "The numbers are in ascending order. Write the missing digit." (325, 3_5, 345)' }]
  });

  // ======================================================================== fl_open
  // K open answers (the box shows one right answer; meta.keyNote: an example, and every right answer).
  // params.form 'two' (Write 2 numbers between 10 and 15. [] and []), 'one' (Write a number between 30 and 35. []),
  // 'gt' (Write a number that makes each one true. 17 is greater than []. / [] is less than 13.), 'make' (Write a number.
  // Make 4 > ___ true. 4 > []), 'cards' (Fatima writes numbers from greatest to smallest. What could the missing number be? 17, ?, 13).
  var OPT = {
    two: [{ lo: 1, hi: 10 }, { lo: 10, hi: 20 }, { lo: 20, hi: 50 }, { lo: 50, hi: 100 }], one: [{ lo: 1, hi: 10 }, { lo: 10, hi: 20 }, { lo: 20, hi: 50 }, { lo: 50, hi: 100 }],
    gt: [{ lo: 3, hi: 10 }, { lo: 11, hi: 20 }, { lo: 21, hi: 50 }], make: [{ lo: 2, hi: 5 }, { lo: 6, hi: 10 }, { lo: 11, hi: 20 }],
    cards: [{ lo: 1, hi: 10 }, { lo: 10, hi: 20 }, { lo: 20, hi: 50 }]
  };
  function cardsPic(a, b) {
    var cw = 96, h = 90, body = '';
    [a, null, b].forEach(function (c, i) {
      var x = 2 + i * (cw + 24);
      body += '<g data-card="' + i + '"><rect x="' + x + '" y="2" width="' + cw + '" height="' + h + '" rx="10" fill="' + (c == null ? '#fff' : CREAM) + '" stroke="#222" stroke-width="2.5"' + (c == null ? ' stroke-dasharray="7 5"' : '') + '/>' +
        cellText(x + cw / 2, 2 + h / 2 + 13, c == null ? '?' : fmt(c), 38) + '</g>';
    });
    return svgWrap(3 * cw + 48 + 4, h + 4, body, 'number cards');
  }
  reg('fl_open', {
    label: 'Write a number that fits (open answer)', grades: ['K', 'G1'], defaults: {},
    tiers: function (P) { return keep('fl_open', copy(OPT[P.form || 'two']).map(function (t) { t.simple = 1; return t; }), P); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      var form = P.form || 'two';
      for (var tries = 0; tries < 300; tries++) {
        var v;
        if (form === 'two' || form === 'one') { var a = 5 * ri(r, Math.floor(t.lo / 5), Math.floor((t.hi - 5) / 5)); v = { a: a, b: a + 5 }; }
        else if (form === 'cards') { var c = ri(r, t.lo, t.hi - 4); v = { a: c + 4, b: c, name: K.storyName(r) }; }
        else if (form === 'make') v = { a: ri(r, t.lo, t.hi) };
        else { v = { a: ri(r, t.lo, t.hi), b: ri(r, t.lo, t.hi) }; if (v.a === v.b || Math.abs(v.a - v.b) < 2) continue; }
        // the examples: right answers that are not on the page
        var sets = openSets(form, v), page = pageTokens(openText(form, v));
        var ex = [], bad = false;
        (form === 'two' ? [sets[0], sets[0]] : sets).forEach(function (s, i) {
          var ok = s.filter(function (x) { return page.indexOf(String(x)) < 0 && ex.indexOf(x) < 0; });
          if (!ok.length) { bad = true; return; }
          ex.push(ok[ri(r, 0, ok.length - 1)]);
        });
        if (bad) continue;
        if (form === 'two') ex.sort(function (x, y) { return x - y; });
        v.ex = ex;
        return v;
      }
      throw new Error('fl_open');
    },
    build: function (v, P) {
      var form = P.form || 'two', sets = openSets(form, v), T = openText(form, v), ans = v.ex.map(String), note, steps, mistake;
      if (form === 'two' || form === 'one') {
        steps = [st('Count on from ' + v.a + ' to ' + v.b + '.', range(v.a, v.b).join(', '), 'Say the numbers.'),
          st('Leave out ' + v.a + ' and ' + v.b + '.', 'between: ' + andList(sets[0]), 'Between means in the middle.'),
          st(form === 'two' ? 'Write 2 of them.' : 'Write 1 of them.', ans.join(', '), 'Any number between them is right.')];
        note = 'For example ' + andList(ans) + '. Any ' + (form === 'two' ? '2' : '1') + ' of ' + andList(sets[0]) + (form === 'two' ? ' are' : ' is') + ' right.';
        mistake = v.a + ' or ' + v.b + ' = these are the ends, not between.';
      } else if (form === 'cards') {
        steps = [st('Greatest to smallest: the numbers go down.', v.a + ', ?, ' + v.b, 'The missing number is less than ' + v.a + ' and greater than ' + v.b + '.'),
          st('Find the numbers between.', andList(sets[0]), 'Count back from ' + v.a + '.'),
          st('Write 1 of them.', ans[0], 'Any of them is right.')];
        note = 'For example ' + ans[0] + '. Any of ' + orList(sets[0]) + ' is right.';
        mistake = v.a + ' or ' + v.b + ' = the missing number must be between them.';
      } else if (form === 'make') {
        steps = [st('Read: ' + v.a + ' is greater than the box.', v.a + ' > ?', 'The box needs a number less than ' + v.a + '.'),
          st('Find numbers less than ' + v.a + '.', orList(sets[0].slice().reverse()), 'Count back from ' + v.a + '.'),
          st('Write 1 of them.', ans[0], ans[0] + ' is less than ' + v.a + '.')];
        note = 'For example ' + ans[0] + '. Any number less than ' + v.a + ' is right: ' + orList(sets[0].slice().reverse()) + '.';
        mistake = (v.a + 1) + ' = a number greater than ' + v.a + '; the box needs a smaller number.';
      } else {
        steps = [st('Line 1: ' + v.a + ' is greater than the box.', 'less than ' + v.a, 'Use a number less than ' + v.a + '.'),
          st('Line 2: the box is less than ' + v.b + '.', 'less than ' + v.b, 'Use a number less than ' + v.b + '.'),
          st('Write a number in each box.', ans.join(', '), 'Check each sentence.')];
        note = 'For example ' + ans[0] + ' and ' + ans[1] + '. Any number less than ' + v.a + ' is right in the first box. Any number less than ' + v.b + ' is right in the second box.';
        mistake = (v.a + 1) + ' in the first box = a number greater than ' + v.a + '; it must be less.';
      }
      return { story: T.story || '', prompt: T.prompt, frame: T.frame, picture: T.pic || '', ans: ans, join: ', ', steps: steps, mistake: mistake,
        meta: { a: v.a, b: v.b, max: Math.max(v.a, v.b || 0), keyNote: note, open: sets } };
    },
    demo: [
      { label: 'K, 2 numbers between 10 and 15', params: { grade: 'K', form: 'two', tier: 1 }, values: { a: 10, b: 15, ex: [12, 13] }, src: 'KG · Estimate on a number line to 20 · We Do 3: "Write 2 numbers between 10 and 15."' },
      { label: 'K, 17 is greater than [] / [] is less than 13', params: { grade: 'K', form: 'gt', tier: 1 }, values: { a: 17, b: 13, ex: [15, 10] }, src: 'KG · Compare numbers to 20 · You Do 9: "Write a number that makes each one true."' },
      { label: 'K, 17, ?, 13', params: { grade: 'K', form: 'cards', tier: 1 }, values: { a: 17, b: 13, ex: [15], name: 'Fatima' }, src: 'KG · Order numbers to 20 · We Do 4: "Fatima writes numbers from greatest to smallest. What could the missing number be?"' }]
  });
  function range(a, b) { var o = []; for (var i = a; i <= b; i++) o.push(i); return o; }
  function openSets(form, v) {
    if (form === 'two' || form === 'one') return [range(v.a + 1, v.b - 1)];
    if (form === 'cards') return [range(v.b + 1, v.a - 1)];
    if (form === 'make') return [range(0, v.a - 1)];
    return [range(0, v.a - 1), range(0, v.b - 1)];
  }
  function openText(form, v) {
    if (form === 'two') return { prompt: 'Write 2 numbers between ' + v.a + ' and ' + v.b + '.', frame: '[] and []', pic: K.numberLine(v.a, 1, v.b - v.a, [0, v.b - v.a], null) };
    if (form === 'one') return { prompt: 'Write a number between ' + v.a + ' and ' + v.b + '.', frame: '[]', pic: K.numberLine(v.a, 1, v.b - v.a, [0, v.b - v.a], null) };
    if (form === 'cards') return { prompt: (v.name || 'Fatima') + ' writes numbers from greatest to smallest. What could the missing number be?', frame: '[]', pic: cardsPic(v.a, v.b) };
    if (form === 'make') return { prompt: 'Write a number. Make ' + v.a + ' > ___ true.', frame: v.a + ' > []' };
    return { prompt: 'Write a number that makes each one true.', frame: v.a + ' is greater than [].\n[] is less than ' + v.b + '.' };
  }

  // ======================================================================== fl_next
  // K: 14, 15, ... Circle the next number. (2 numbers to circle: the next one and a real mistake). params.step 1 | 10;
  // params.given 2 | 3; params.wrong 'skip' (the mistake is 1 too far: 40 after 38) or the type's own mistake: digits
  // swapped (61 for 16), a ten written as "6 and 10" (610 for 70), 1 more instead of 10 more (21 for 30).
  var NXT = { 1: [{ lo: 11, hi: 20 }, { lo: 21, hi: 50 }, { lo: 51, hi: 99 }, { lo: 51, hi: 100, cross: 1 }], 10: [{ lo: 20, hi: 30 }, { lo: 40, hi: 60 }, { lo: 70, hi: 100 }] };
  function nextWrong(next, last, step, P) {
    if (step === 10) return [last + 1, 'counted on 1, not 10'];
    if (P.wrong !== 'skip') {
      if (next % 10 === 0 && next < 100) return [Number(Math.floor(last / 10) + '10'), 'wrote ' + Math.floor(last / 10) + ' and then 10. After ' + last + ' comes the next ten, ' + next];
      var rv = Number(String(next).split('').reverse().join(''));
      if (next > 10 && next % 10 && rv !== next) return [rv, 'the digits are the wrong way round'];
    }
    return [next + 1, 'skipped ' + next];
  }
  reg('fl_next', {
    label: 'Circle the next number', grades: ['K', 'G1'], defaults: {},
    tiers: function (P) { return keep('fl_next', copy(NXT[P.step === 10 ? 10 : 1]).map(function (t) { t.simple = 1; return t; }), P); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      var step = P.step === 10 ? 10 : 1, g = P.given || 2;
      for (var tries = 0; tries < 300; tries++) {
        var next = step === 10 ? 10 * ri(r, Math.ceil(t.lo / 10), Math.floor(t.hi / 10)) : ri(r, t.lo, t.hi);
        if (next - g * step < 0) continue;
        if (step === 1 && !!t.cross !== (next % 10 === 0)) continue;
        return { next: next, right: ri(r, 0, 1) };
      }
      throw new Error('fl_next');
    },
    build: function (v, P) {
      var step = P.step === 10 ? 10 : 1, g = P.given || 2, seq = [];
      for (var i = g; i >= 1; i--) seq.push(v.next - i * step);
      var last = seq[g - 1], w = nextWrong(v.next, last, step, P), items = v.right === 0 ? [v.next, w[0]] : [w[0], v.next], why = [];
      why[1 - v.right] = w[1];
      var steps = [st('Read the numbers.', seq.join(', '), 'Say them out loud.'),
        st('They go up by ' + step + '.', step === 1 ? '1 more each time' : '10 more each time', 'Each number is ' + step + ' more.'),
        st('Find ' + step + ' more than ' + last + '.', String(v.next), 'The next number is ' + v.next + '.')];
      return { prompt: 'Circle the next number.', frame: seq.join(', ') + (P.form === 'q' ? ', ?' : ', ...'), picture: '', ans: [String(v.next)], steps: steps,
        choices: { style: 'circle', items: items.map(String), right: v.right, why: why }, mistake: '', meta: { n: v.next, max: Math.max(v.next, w[0]) } };
    },
    demo: [
      { label: 'K, 14, 15, ...', params: { grade: 'K', step: 1, given: 2, tier: 0 }, values: { next: 16, right: 0 }, src: 'KG · The number line to 20 · Check 1: "14, 15, ... Circle the next number." 16 61' },
      { label: 'K, 68, 69, ...', params: { grade: 'K', step: 1, given: 2, tier: 3 }, values: { next: 70, right: 1 }, src: 'KG · The number line to 100 · Check 1: "68, 69, ... Circle the next number." 610 70' },
      { label: 'K, 0, 10, 20, ?', params: { grade: 'K', step: 10, given: 3, form: 'q', tier: 0 }, values: { next: 30, right: 1 }, src: 'KG · The number line to 50 · Check 2: "0, 10, 20, ? Circle." 21 30' }]
  });

  // ======================================================================== fl_frames
  // K: Circle the ten frame that shows 10. / Circle the ten frames that show 20. Two sets, A and B (one or two ten frames
  // each); one shows the number, the other a few less. The pictures are the choices (choices.style 'picture').
  var FRT = [{ N: 10, lo: 5, hi: 7 }, { N: 10, lo: 8, hi: 9 }, { N: 20, lo: 16, hi: 18 }, { N: 20, lo: 19, hi: 19 }];
  function framesPic(counts, N, loop) {
    var s = 30, fw = 5 * s, fh = 2 * s, gapX = 60, frames = N / 10, body = '', H = frames * fh + (frames - 1) * 14;
    counts.forEach(function (n, j) {
      var x0 = 4 + j * (fw + gapX), g = '';
      for (var f = 0; f < frames; f++) for (var i = 0; i < 10; i++) {
        var cx = x0 + (i % 5) * s, cy = 4 + f * (fh + 14) + Math.floor(i / 5) * s;
        g += '<rect x="' + cx + '" y="' + cy + '" width="' + s + '" height="' + s + '" fill="#fff" stroke="#333" stroke-width="2"/>';
        if (f * 10 + i < n) g += '<circle cx="' + (cx + s / 2) + '" cy="' + (cy + s / 2) + '" r="' + (s * 0.4) + '" fill="#e63946" stroke="#7a1d22" stroke-width="1.5"/>';
      }
      body += '<g data-part="' + 'AB'[j] + '">' + g + '</g>' + cellText(x0 + fw / 2, H + 38, 'AB'[j], 26);
      if (loop === j) body += '<ellipse cx="' + (x0 + fw / 2) + '" cy="' + (4 + H / 2 + 10) + '" rx="' + (fw / 2 + 18) + '" ry="' + (H / 2 + 34) + '" fill="none" stroke="#c62828" stroke-width="4"/>';
    });
    return svgWrap(2 * fw + gapX + 8, H + 50, body, 'ten frames A and B');
  }
  reg('fl_frames', {
    label: 'Circle the ten frames that show 10 or 20', grades: ['K', 'G1'], defaults: {},
    tiers: function () { return copy(FRT).map(function (t) { t.simple = 1; return t; }); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t) { return { w: ri(r, t.lo, t.hi), right: ri(r, 0, 1), N: t.N }; },
    build: function (v, P) {
      var N = v.N, counts = v.right === 0 ? [N, v.w] : [v.w, N], items = ['A', 'B'], why = [];
      why[1 - v.right] = 'shows ' + v.w + ': ' + (N - v.w) + (N - v.w === 1 ? ' box is' : ' boxes are') + ' empty';
      var one = N === 10;
      var steps = [st(one ? 'A full ten frame is 10.' : '2 full ten frames are 20.', one ? '10 boxes, 10 counters' : '10 and 10 make 20', 'Look for empty boxes.'),
        st('Look at A and B.', 'A: ' + counts[0] + ', B: ' + counts[1], 'Count the empty boxes.'),
        st('Circle the one with no empty box.', items[v.right], items[v.right] + ' shows ' + N + '.')];
      return { prompt: one ? 'Circle the ten frame that shows 10.' : 'Circle the ten frames that show 20.', frame: '', picture: framesPic(counts, N, null), ans: [items[v.right]], steps: steps,
        choices: { style: 'picture', items: items, right: v.right, why: why }, mistake: '', meta: { keyPicture: framesPic(counts, N, v.right), max: N } };
    },
    demo: [
      { label: 'K, 10 and 7', params: { grade: 'K', tier: 0 }, values: { N: 10, w: 7, right: 0 }, src: 'KG · Understand 10 · You Do 5: "Circle the ten frame that shows 10."' },
      { label: 'K, 20 and 19', params: { grade: 'K', tier: 3 }, values: { N: 20, w: 19, right: 1 }, src: 'KG · Understand 20 · Exit ticket 2: "Circle the ten frames that show 20."' }]
  });

  // ======================================================================== fl_words
  // G1: number words to numerals, 1 to 3 lines. params.form 'eq' (Write the numbers in numerals. fifteen = []),
  // 'as' (Write fifty-eight as a numeral. fifty-eight = []), 'colon' (Write the number. one hundred twelve: []),
  // 'read' (Read the word. Write the number. seven = []); params.lines.
  var WDT = [{ lo: 1, hi: 9 }, { lo: 11, hi: 19 }, { lo: 20, hi: 90, dec: 1 }, { lo: 21, hi: 99 }, { lo: 100, hi: 120 }];
  function unitsN(n, w) { return n + ' ' + w + (n === 1 ? '' : 's'); }
  reg('fl_words', {
    label: 'Number words to numerals', grades: ['K', 'G1'], defaults: {},
    tiers: function (P) { return copy(WDT.filter(function (t) { return t.hi <= GMAX[P.grade]; })).map(function (t) { t.simple = 1; return t; }); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 2); },
    pick: function (r, t, P) {
      var L = P.form === 'as' || P.form === 'read' ? 1 : P.lines || 2, ns = [];
      for (var tries = 0; tries < 300 && ns.length < L; tries++) {
        var n = t.dec ? 10 * ri(r, 2, 9) : ri(r, t.lo, t.hi);
        if (!t.dec && t.lo === 21 && n % 10 === 0) continue;
        if (ns.indexOf(n) < 0) ns.push(n);
      }
      if (ns.length < L) throw new Error('fl_words');
      return { ns: ns };
    },
    build: function (v, P) {
      var form = P.form || 'eq', W = v.ns.map(K.words), ans = v.ns.map(String), sep = form === 'colon' ? ': []' : ' = []';
      var prompt = form === 'as' ? 'Write ' + W[0] + ' as a numeral.' : form === 'read' ? 'Read the word. Write the number.' : form === 'colon' ? 'Write the number.' : v.ns.length > 1 ? 'Write the numbers in numerals.' : 'Write the number in numerals.';
      var n0 = v.ns[0], t0 = Math.floor(n0 / 10) * 10, o0 = n0 % 10;
      var mistake = n0 > 100 ? fmt(Number('100' + (n0 - 100))) + ' = wrote one hundred as 100, then ' + (n0 - 100) + '. ' + W[0] + ' is ' + n0 + '.'
        : n0 > 20 && o0 ? t0 + '' + o0 + ' = wrote ' + t0 + ' and then ' + o0 + '. ' + W[0] + ' is ' + t0 / 10 + ' tens and ' + o0 + (o0 === 1 ? ' one.' : ' ones.')
        : n0 > 12 && n0 < 20 && o0 ? o0 + '1 = wrote the ' + o0 + ' first. ' + W[0] + ' is 1 ten and ' + o0 + ' ones.' : 'Writing a number that sounds like the word: read every letter.';
      var steps = [st('Read the word.', W[0], 'Say the word out loud.'),
        st(n0 >= 20 ? 'Find the tens, then the ones.' : 'Think of the number it names.', n0 >= 100 ? '1 hundred, ' + unitsN(Math.floor((n0 % 100) / 10), 'ten') + ', ' + unitsN(o0, 'one') : n0 >= 10 ? unitsN(Math.floor(n0 / 10), 'ten') + ', ' + unitsN(o0, 'one') : String(n0), 'Each word is a part of the number.'),
        st('Write the numeral' + (ans.length > 1 ? 's.' : '.'), ans.join(', '), 'Check: read your number back.')];
      return { prompt: prompt, frame: W.map(function (w) { return w + sep; }).join('\n'), picture: '', ans: ans, join: ', ', steps: steps, mistake: mistake, meta: { max: Math.max.apply(null, v.ns) } };
    },
    demo: [
      { label: 'G1, fifteen and eighteen', params: { grade: 'G1', form: 'eq', lines: 2, tier: 1 }, values: { ns: [15, 18] }, src: 'Grade 1 · Numbers to 20 · Exit ticket 2: "Write the numbers in numerals." fifteen = _, eighteen = _' },
      { label: 'G1, fifty-eight', params: { grade: 'G1', form: 'as', tier: 3 }, values: { ns: [58] }, src: 'Grade 1 · Write numbers to 100 in words · I Do 3: "Write fifty-eight as a numeral."' },
      { label: 'G1, one hundred twelve', params: { grade: 'G1', form: 'colon', lines: 3, tier: 4 }, values: { ns: [112, 120, 105] }, src: 'Grade 1 · Count on to 120 · You Do 4: "Write the number." one hundred twelve: _' }]
  });

  // ======================================================================== fl_parts
  // Place value parts in number sentences, every box worked out from the sentence.
  // form 'gaps': 52,318 = 50,000 + [] + 300 + [] + 8 (params.gaps boxes among the place value parts; 0 parts left out)
  // form 'whole': [] = 700 + 5 / [] = 60 + 2 + 400 (params.lines; mix: the last line's parts out of order; z: the first has a 0)
  // form 'numeral': Write the numeral for 40 + 7 + 900. []
  // form 'flex': 62 = 50 + [] / 62 = [] + 32 (a ten moved: params.lines)
  function pvParts(n) { var s = String(n), o = []; for (var i = 0; i < s.length; i++) if (s[i] !== '0') o.push(+s[i] * Math.pow(10, s.length - 1 - i)); return o; }
  function partTiers(P) {
    var f = P.form || 'whole', maxD = nd(GMAX[P.grade] + 1) - 1, all = [];
    if (f === 'gaps') { for (var D = 4; D <= maxD; D++) all.push({ D: D }); }
    else if (f === 'flex') all = [{ D: 2, m: 1 }, { D: 2, m: 2 }, { D: 3, m: 2 }, { D: 4, m: 2 }];
    else all = [{ D: 2, z: 0, mix: 1 }, { D: 3, z: 1, mix: 0 }, { D: 3, z: 0, mix: 1 }, { D: 3, z: 1, mix: 1 }];
    return all.filter(function (t) { return t.D <= maxD; }).map(function (t) { t.simple = 1; return t; });
  }
  reg('fl_parts', {
    label: 'Place value parts: find the boxes', grades: ['G1', 'G2', 'G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) { return keep('fl_parts', partTiers(P), P); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      var f = P.form || 'whole', L = f === 'gaps' || f === 'numeral' ? 1 : P.lines || 2;
      for (var tries = 0; tries < 400; tries++) {
        var lines = [], ok = true;
        for (var l = 0; l < L && ok; l++) {
          var lo = Math.pow(10, t.D - 1), n = ri(r, lo, Math.min(10 * lo - 1, GMAX[P.grade])), s = String(n), parts = pvParts(n);
          if (f === 'gaps') {
            if (parts.length < 4) { ok = false; break; }
            var g = shuffle(r, parts.map(function (x, i) { return i; }).slice(1)).slice(0, P.gaps || 2).sort();
            lines.push({ n: n, gaps: g });
          } else if (f === 'flex') {
            var td = Math.floor(n / 10) % 10, m = t.m === 1 ? 1 : ri(r, 2, 3);
            if (n % 10 === 0 || td <= m || /0/.test(s.slice(0, -1))) { ok = false; break; }
            var b = n % 10 + 10 * m;
            lines.push({ n: n, a: n - b, b: b, box: ri(r, 0, 1) });
          } else {
            var z = /0/.test(s), wantZ = t.z && l === 0, wantMix = t.mix && l === L - 1;
            if (z !== !!wantZ || parts.length < 2 || (wantZ && parts.length < 2)) { ok = false; break; }
            var order = parts.map(function (x, i) { return i; });
            if (wantMix) { for (var k = 0; k < 20 && order.every(function (x, i) { return x === i; }); k++) order = shuffle(r, order); }
            lines.push({ n: n, order: order });
          }
        }
        if (!ok) continue;
        if (f === 'flex' && L > 1) {
          // the same number on every line, a different move each line
          var n0 = lines[0].n, td0 = Math.floor(n0 / 10) % 10;
          if (td0 < 4) continue;
          var ms = shuffle(r, [1, 2, 3]).slice(0, L).sort(), bx = [0, 1];
          lines = ms.map(function (mm, i) { var bb = n0 % 10 + 10 * mm; return { n: n0, a: n0 - bb, b: bb, box: bx[i % 2] }; });
          if (t.m === 1) continue;
        }
        if (f === 'flex' || f === 'whole') {
          // no line's answer is a number another line shows
          var shown = [], an = [];
          lines.forEach(function (x) { if (f === 'whole') { an.push(x.n); shown = shown.concat(pvParts(x.n)); } else { an.push(x.box ? x.a : x.b); shown.push(x.n, x.box ? x.b : x.a); } });
          if (an.some(function (a) { return shown.indexOf(a) >= 0; }) || new Set(an).size < an.length) continue;
        }
        return { lines: lines };
      }
      throw new Error('fl_parts');
    },
    build: function (v, P) {
      var f = P.form || 'whole', L = v.lines, ans = [], frame = [], steps, mistake, prompt;
      if (f === 'gaps') {
        var x = L[0], parts = pvParts(x.n);
        frame.push(fmt(x.n) + ' = ' + parts.map(function (p, i) { return x.gaps.indexOf(i) >= 0 ? '[]' : fmt(p); }).join(' + '));
        ans = x.gaps.map(function (i) { return fmt(parts[i]); });
        prompt = 'Complete.';
        steps = [st('Break apart ' + fmt(x.n) + ' by place.', parts.map(fmt).join(' + '), 'Each digit makes one part.'),
          st('Find the parts that are missing.', ans.join(', '), 'Say the value of each digit.')];
        mistake = ans.map(function (a) { return a.replace(/[,0]+$/, '').replace(/,/g, ''); }).join(', ') + ' = wrote the digit, not its value.';
      } else if (f === 'flex') {
        L.forEach(function (x) { frame.push(fmt(x.n) + ' = ' + (x.box ? '[] + ' + fmt(x.b) : fmt(x.a) + ' + []')); ans.push(fmt(x.box ? x.a : x.b)); });
        prompt = L.length > 1 ? 'Find the missing numbers.' : 'Find the missing number.';
        var y = L[0];
        steps = [st('The parts must make ' + fmt(y.n) + '.', fmt(y.n) + ' = ? + ?', 'The whole stays the same.'),
          st('Take the part you know from the whole.', L.map(function (x) { return fmt(x.n) + ' − ' + fmt(x.box ? x.b : x.a) + ' = ' + fmt(x.box ? x.a : x.b); }).join('; '), 'What is left is the missing part.')];
        var std = pvParts(y.n);
        mistake = fmt(y.box ? std[0] : std[std.length - 1]) + ' = wrote the usual part; the parts would not make ' + fmt(y.n) + '.';
      } else {
        L.forEach(function (x) { var parts = pvParts(x.n); frame.push((f === 'numeral' ? '' : '[] = ') + x.order.map(function (i) { return fmt(parts[i]); }).join(' + ')); ans.push(fmt(x.n)); });
        prompt = f === 'numeral' ? 'Write the numeral for ' + frame[0] + '.' : 'Find the whole.';
        if (f === 'numeral') frame = ['[]'];
        var z0 = L[0], zp = pvParts(z0.n);
        steps = [st('Find the place of each part.', zp.map(function (p) { return fmt(p) + ': ' + K.PLACE[nd(p) - 1]; }).join(', '), 'Each part is one place.'),
          st('A place with no part gets a 0.', /0/.test(String(z0.n)) ? '0 holds the place' : 'no empty place', 'Write the digits in place.')];
        var lead = z0.order.map(function (i) { return String(zp[i])[0]; }).join('');
        mistake = /0/.test(String(z0.n)) ? zp.map(function (p) { return String(p)[0]; }).join('') + ' = no 0 for the empty place.' : lead !== String(z0.n) ? lead + ' = wrote the digits in the order shown; put each one in its place.' : 'Adding the digits, not the parts.';
      }
      steps.push(st('Write the answer' + (ans.length > 1 ? 's.' : '.'), ans.join(', '), 'Check: the parts make the whole.'));
      return { prompt: prompt, frame: frame.join('\n'), picture: '', ans: ans, join: ', ', steps: steps, mistake: mistake,
        meta: { n: L[0].n, max: Math.max.apply(null, L.map(function (x) { return x.n; })) } };
    },
    demo: [
      { label: 'G4, 52,318', params: { grade: 'G4', form: 'gaps', gaps: 2, tier: 1 }, values: { lines: [{ n: 52318, gaps: [1, 3] }] }, src: 'Grade 4 · Break apart numbers to 1,000,000 · You Do 3: "Complete. 52,318 = 50,000 + _ + 300 + _ + 8"' },
      { label: 'G2, find the whole', params: { grade: 'G2', form: 'whole', lines: 2, tier: 3 }, values: { lines: [{ n: 705, order: [0, 1] }, { n: 462, order: [1, 2, 0] }] }, src: 'Grade 2 · Break apart numbers to 1,000 · You Do 8: "Find the whole." _ = 700 + 5, _ = 60 + 2 + 400' },
      { label: 'G2, 40 + 7 + 900', params: { grade: 'G2', form: 'numeral', tier: 2 }, values: { lines: [{ n: 947, order: [1, 2, 0] }] }, src: 'Grade 2 · Read and write numbers to 1,000 · You Do 7: "Write the numeral for 40 + 7 + 900."' },
      { label: 'G2, 62 two ways', params: { grade: 'G2', form: 'flex', lines: 2, tier: 0 }, values: { lines: [{ n: 62, a: 50, b: 12, box: 0 }, { n: 62, a: 30, b: 32, box: 1 }] }, src: 'Grade 2 · Break apart numbers to 100 · You Do 7: "Find the missing numbers." 62 = 50 + _, 62 = _ + 32' }]
  });

  if (root && root.AwsajRegenView && root.AwsajRegenView.strand) TYPES.forEach(function (t) { root.AwsajRegenView.strand(t, true); });
  if (typeof module !== 'undefined' && module.exports) module.exports = { TYPES: TYPES };
})(typeof window !== 'undefined' ? window : this);
