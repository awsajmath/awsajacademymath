/* Regenerate engine, CPV problem family: FINGERS AND DRAW-TO-COMPARE (lessons/regen/types/pk5.js), regen-80 round 7
 * (19 Dec). The PK and K "not yet" families with a hand picture or a teacher-checked drawing:
 *
 *   pk_fingers   params.ask 'show': things to count (dots on cards, candles on a cake, cars, cubes); "Look at the dots.
 *                Show how many on your fingers." A teacher check: meta.keyPicture draws the hands with that many
 *                fingers up. params.ask 'count': a picture of hands; "Count the fingers. Circle the number." (params.form
 *                'circle', 3 numbers) or a box. params.ask 'fold': "Show me 5 fingers. Fold 1 down. How many now?
 *                Circle the number." (the hands show 5; the answer is 1 less).                                    PK
 *   pk_drawcmp   Draw more, fewer or the same (a teacher check; the key draws one right group, "for example" when
 *                more than one number is right). params.q 'more' (Mona has 3 cubes. Draw more cubes for Khalid.),
 *                'you' (... Draw more cubes for you.), 'fewer' (Omar has 7 counters. Draw fewer counters.),
 *                'moredots' (Draw a group with more dots than this group.), 'same' (Draw the same amount of balls.),
 *                'dice' (Draw the same number of dots as the dice.).                                             PK K
 *   pk_lunch     A lunch set (a sandwich, an apple and a drink): params.q 'pick' (Circle the lunch box that is a set.,
 *                2 or 3 boxes) or 'is' (Is this a lunch set? Yes or No).                                          PK
 *   pv_cmpexpr   Write <, > or =. with sums and units: 60 + 7 [] 87 / 5 tens 1 one [] 2 tens 8 ones / 600,000 [] 599,999 (1 to
 *                3 lines; params.kinds).                                                                       G1 G2 G4
 *   pk_pattern   Circle what comes next. (a row of pictures that repeats, a "?" box, 2 or 3 pictures below)      PK
 *   pk_drawfor   Draw it for a set: params.q 'cake' (Draw 5 candles on the cake.), 'each' (Draw 1 worm for each bird.
 *                / Draw 1 ball for each cat.), 'story' (There are 7 cars. Draw 7 counters. A ten frame to fill.)  PK K
 *
 * params.d: the lesson's own number (its tier is Same). The solvers (pk5_solve.js) count the things in the picture
 * (data-thing="1" in <g data-part="things">), the fingers up (data-finger="1") and what the key picture draws.
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, svgWrap = K.svgWrap, fmt = K.fmt;
  var RED = '#e04a3a', BLUE = '#2f6fbd', INK = '#222', SKIN = '#f4c59b', SKIN_LINE = '#8a5a3a';
  function thereAre(n) { return 'There ' + (n === 1 ? 'is ' : 'are ') + n; }
  function r1(x) { return Math.round(x * 10) / 10; }
  function tierOfD(list, d, dflt) {
    if (d == null) return dflt;
    for (var i = 0; i < list.length; i++) if (list[i].dlo <= d && d <= list[i].dhi) return i;
    return d < list[0].dlo ? 0 : list.length - 1;
  }
  function pl(n, one, many) { return n === 1 ? one : many; }

  // ---------------------------------------------------------------- hands
  // 3 skin tones (the seed picks one); each hand is a palm and 5 fingers, each finger up or folded
  var TONES = [['#f4c59b', '#8a5a3a'], ['#d49a6a', '#6e4326'], ['#9c6640', '#4e2c14']];
  // one hand, 150 wide (with the thumb) and 170 tall, k fingers up (0 to 5): the index finger first, then middle,
  // ring, little, thumb
  function hand(x0, y0, k, mirror, tone) {
    var T = TONES[tone || 0], st = ' fill="' + T[0] + '" stroke="' + T[1] + '" stroke-width="2.5"', body = '';
    var fx = [34, 54, 74, 94], tops = [14, 4, 12, 30];
    for (var i = 0; i < 4; i++) {
      if (i < k) body += '<rect data-finger="1" x="' + (fx[i] - 9) + '" y="' + tops[i] + '" width="18" height="' + (96 - tops[i]) + '" rx="9"' + st + '/>';
      else body += '<rect data-fold="1" x="' + (fx[i] - 9) + '" y="62" width="18" height="34" rx="9"' + st + '/>';
    }
    if (k >= 5) body += '<rect data-finger="1" x="2" y="70" width="18" height="62" rx="9" transform="rotate(-38 11 126)"' + st + '/>';
    body += '<rect x="22" y="74" width="84" height="88" rx="26"' + st + '/>';
    if (k < 5) body += '<rect data-fold="1" x="26" y="112" width="48" height="18" rx="9"' + st + '/>';
    // the thumb reaches 34 to the left of the palm
    var tr = mirror ? 'translate(' + (x0 + 150 - 34) + ' ' + y0 + ') scale(-1 1)' : 'translate(' + (x0 + 34) + ' ' + y0 + ')';
    return '<g transform="' + tr + '">' + body + '</g>';
  }
  // n fingers (0 to 10): 1 hand to 5 (a left or a right hand), then a full hand and the rest on the other hand
  function hands(n, x0, y0, look) {
    look = look || {};
    if (n <= 5) return { body: hand(x0, y0, n, !!look.mir, look.tone), w: 150 };
    return { body: hand(x0, y0, 5, false, look.tone) + hand(x0 + 160, y0, n - 5, true, look.tone), w: 310 };
  }

  // ---------------------------------------------------------------- things to count
  var DICE = { 1: [[1, 1]], 2: [[0, 0], [2, 2]], 3: [[0, 0], [1, 1], [2, 2]], 4: [[0, 0], [2, 0], [0, 2], [2, 2]],
    5: [[0, 0], [2, 0], [1, 1], [0, 2], [2, 2]], 6: [[0, 0], [2, 0], [0, 1], [2, 1], [0, 2], [2, 2]] };
  var DOT_COLS = [RED, BLUE, '#3f9b3a'];
  function dotC(cx, cy, col) { return '<circle data-thing="1" cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="14" fill="' + col + '" stroke="' + INK + '" stroke-width="1.5"/>'; }
  function card(x, y, n, col) {
    var s = 130, body = '<rect x="' + x + '" y="' + y + '" width="' + s + '" height="' + s + '" rx="18" fill="#fff" stroke="' + INK + '" stroke-width="2.5"/>';
    (DICE[n] || []).forEach(function (q) { body += dotC(x + 27 + q[0] * 38, y + 27 + q[1] * 38, col || RED); });
    return { body: body, w: s, h: s };
  }
  // dots, by look.lay: 'dice' (a dice card to 6; 7 to 10 on 2 cards, 5 and the rest), 'line' (a row; 2 rows of 5 past 5),
  // 'frame' (a five frame, or a ten frame past 5, filled from the left)
  function dotCards(n, x0, y0, look) {
    var col = DOT_COLS[look.col || 0], lay = look.lay || 'dice', body = '', i;
    if (lay === 'line') {
      var per = n > 5 ? 5 : n, cw = per * 40 + 20, ch = Math.ceil(n / 5) * 40 + 20;
      body = '<rect x="' + x0 + '" y="' + y0 + '" width="' + cw + '" height="' + ch + '" rx="16" fill="#fff" stroke="' + INK + '" stroke-width="2.5"/>';
      for (i = 0; i < n; i++) body += dotC(x0 + 30 + (i % 5) * 40, y0 + 30 + Math.floor(i / 5) * 40, col);
      return { body: body, w: cw, h: ch };
    }
    if (lay === 'frame') {
      var s = 44, rows = n > 5 ? 2 : 1;
      for (i = 0; i < 5 * rows; i++) {
        var x = x0 + (i % 5) * s, y = y0 + Math.floor(i / 5) * s;
        body += '<rect x="' + x + '" y="' + y + '" width="' + s + '" height="' + s + '" fill="#fff" stroke="' + INK + '" stroke-width="2"/>';
        if (i < n) body += dotC(x + s / 2, y + s / 2, col);
      }
      return { body: body, w: 5 * s, h: rows * s };
    }
    if (n <= 6) return card(x0, y0, n, col);
    var a = card(x0, y0, 5, col), b = card(x0 + 146, y0, n - 5, col);
    return { body: a.body + b.body, w: 276, h: 130 };
  }
  var CANDLE_COLS = ['#7fb3e8', '#f48fb1', '#a5d6a7'];
  function candle(cx, base, col) {
    return '<g data-thing="1"><rect x="' + r1(cx - 6) + '" y="' + (base - 52) + '" width="12" height="52" rx="3" fill="' + (col || CANDLE_COLS[0]) + '" stroke="' + INK + '" stroke-width="1.5"/>' +
      '<path d="M' + r1(cx) + ' ' + (base - 74) + ' Q' + r1(cx + 9) + ' ' + (base - 62) + ' ' + r1(cx) + ' ' + (base - 55) + ' Q' + r1(cx - 9) + ' ' + (base - 62) + ' ' + r1(cx) + ' ' + (base - 74) + 'Z" fill="#f2b705" stroke="#c77700" stroke-width="1.5"/></g>';
  }
  // a cake with room for m candles; n candles drawn (in the key, or the things to count)
  var ICING = ['#f7d9e3', '#fff3c4', '#dbeafe'];
  function cake(x0, y0, m, n, col, ice) {
    var w = Math.max(200, m * 34 + 40), top = y0 + 80, body = '';
    body += '<rect x="' + x0 + '" y="' + top + '" width="' + w + '" height="76" rx="12" fill="' + ICING[ice || 0] + '" stroke="' + INK + '" stroke-width="2.5"/>';
    body += '<path d="M' + x0 + ' ' + (top + 22) + ' Q' + (x0 + w / 4) + ' ' + (top + 40) + ' ' + (x0 + w / 2) + ' ' + (top + 22) + ' Q' + (x0 + 3 * w / 4) + ' ' + (top + 40) + ' ' + (x0 + w) + ' ' + (top + 22) + '" fill="none" stroke="#c2185b" stroke-width="3"/>';
    body += '<rect x="' + (x0 - 14) + '" y="' + (top + 76) + '" width="' + (w + 28) + '" height="10" rx="5" fill="#ddd" stroke="' + INK + '" stroke-width="2"/>';
    var c = '';
    for (var i = 0; i < n; i++) c += candle(x0 + w / 2 + (i - (n - 1) / 2) * 34, top, col);
    return { body: body, candles: c, w: w + 28, h: 166 };
  }
  // lesson objects (cars, cubes ...), each one data-thing; lay 0: rows of 5, 1: a zigzag row (rows of 5),
  // 2: 2 even rows
  function objRow(kind, n, x0, y0, s, lay) {
    var body = '', per = lay === 2 && n > 1 ? Math.ceil(n / 2) : Math.min(n, 5), rows = Math.ceil(n / per), zz = lay === 1 && n > 1 ? s * 0.5 : 0;
    for (var i = 0; i < n; i++) {
      var dy = zz && (i % 2) ? zz : 0;
      body += '<g data-thing="1">' + Regen.drawObj(kind, x0 + s / 2 + (i % per) * s, y0 + s / 2 + Math.floor(i / per) * (s + zz) + dy, s * 0.9) + '</g>';
    }
    return { body: body, w: per * s, h: rows * (s + zz) };
  }
  function things(P, n, look) {
    var obj = P.obj || 'dots';
    if (obj === 'dots') return dotCards(n, 4, 4, look);
    if (obj === 'candles') { var c = cake(18, 4, n, n, CANDLE_COLS[look.col || 0]); return { body: c.body + c.candles, w: c.w + 4, h: c.h }; }
    return objRow(obj === 'cars' ? 'car' : 'cube', n, 4, 4, 70, look.row || 0);
  }
  var OBJ_WORD = { dots: 'dots', candles: 'candles', cars: 'cars', cubes: 'cubes' };

  // ======================================================================== pk_fingers
  // the steps of the PK lessons (1, 2 and 3; 4 and 5; 6, 7 and 8; 9 and 10): more than one number on each, so Same is not
  // always the same answer
  var FG_TIERS = [{ dlo: 1, dhi: 3 }, { dlo: 4, dhi: 5 }, { dlo: 6, dhi: 8 }, { dlo: 9, dhi: 10 }];
  function fgTiers(P) {
    var obj = P.obj || 'dots';
    var candles = P.ask === 'show' && obj === 'candles';   // a cake holds 7 candles
    return FG_TIERS.filter(function (t) { return !candles || t.dlo <= 7; }).map(function (t) {
      return { dlo: P.ask === 'fold' ? Math.max(2, t.dlo) : t.dlo, dhi: candles ? Math.min(7, t.dhi) : t.dhi };
    });
  }
  Regen.register('pk_fingers', {
    label: 'Fingers: show how many, count the fingers', grades: ['PK'], defaults: {},
    tiers: function (P) { return fgTiers(P); },
    ownTier: true,
    defaultTier: function (P, list) { return tierOfD(list, P.d, 1); },
    pick: function (r, t, P) { var lay = pick(r, ['dice', 'line', 'frame']); return { n: ri(r, t.dlo, t.dhi), look: { tone: ri(r, 0, 2), mir: ri(r, 0, 1), col: ri(r, 0, 2), lay: P.lay || lay, row: ri(r, 0, 2) } }; },
    build: function (v, P) {
      var n = v.n, ask = P.ask || 'show', steps, out;
      if (ask === 'show') {
        var obj = P.obj || 'dots', w = OBJ_WORD[obj] || 'dots', q = P.q || 'look', prompt;
        prompt = q === 'how' ? 'Show how many ' + w + ' on your fingers.' : q === 'countnum' ? 'Count the ' + w + '. Show the number on your fingers.' :
          q === 'countme' ? 'Count the ' + w + '. Show me on your fingers.' : q === 'howmany' ? 'How many ' + w + '? Show me on your fingers.' :
          q === 'num' ? 'Show the number on your fingers.' : q === 'flash' ? 'Show how many ' + w + '. Do not count.' : q === 'flashhow' ? 'How many ' + w + '? Do not count.' :
          q === 'flashq' ? 'How many? Do not count.' : 'Look at the ' + w + '. Show how many on your fingers.';
        var flash = /^flash/.test(q);
        var th = things(P, n, v.look), hd = hands(n, 0, 0, v.look), gap = 40;
        var pic = svgWrap(th.w + 8, th.h + 8, '<g data-part="things">' + th.body + '</g>', w);
        var kh = Math.max(th.h, 170), key = svgWrap(r1(th.w + gap + hd.w + 8), kh + 8,
          '<g data-part="things">' + th.body + '</g><g data-part="hands" transform="translate(' + (th.w + gap) + ' ' + (kh - 170 + 4) + ')">' + hd.body + '</g>', 'hands showing ' + n);
        var txt = flash ? 'There ' + pl(n, 'is ', 'are ') + n + ' ' + (n === 1 ? w.replace(/s$/, '') : w) + ': say ' + n + ' or show ' + n + ' ' + pl(n, 'finger', 'fingers') :
          n + ' ' + pl(n, 'finger', 'fingers') + ' up' + (n > 5 ? ': 5 on one hand and ' + (n - 5) + ' on the other' : '');
        if (flash) steps = [{ text: 'Look at the ' + w + ' for 2 seconds.', change: 'look', say: 'Do not count. What do you see?' },
          { text: n > 5 ? 'See 5 and ' + (n - 5) + ' more.' : 'See the shape of the ' + w + '.', change: n > 5 ? '5 and ' + (n - 5) : String(n), say: 'I can see ' + n + '.' },
          { text: 'Say the number. Show it on your fingers.', change: txt, say: thereAre(n) + '.' }];
        else steps = [{ text: 'Look at the ' + w + '. How many?', change: String(n), say: n <= 5 && obj === 'dots' ? 'Can you see it without counting?' : 'Touch and count each one.' },
          { text: n > 5 ? 'Show 5 on one hand. Show ' + (n - 5) + ' more.' : 'Hold up ' + n + ' ' + pl(n, 'finger', 'fingers') + '.', change: n + ' ' + pl(n, 'finger', 'fingers'), say: 'Count your fingers to check.' },
          { text: 'Check: the same number.', change: txt, say: thereAre(n) + ' ' + (n === 1 ? w.replace(/s$/, '') : w) + '. I show ' + n + ' ' + pl(n, 'finger', 'fingers') + '.' }];
        return { prompt: prompt, frame: '', picture: pic, ans: [], steps: steps, mistake: flash ? 'Counting one by one: look at the shape of the ' + w + '.' : 'Showing one finger too many or too few: count the ' + w + ' again.',
          meta: { keyPicture: key, check: 'teacher', answerText: txt, checkNote: 'Teacher check: ' + txt + '.', max: n } };
      }
      // count / fold: the picture is the hands
      var hp = hands(n, 0, 0, v.look), hpic = svgWrap(hp.w + 8, 178, '<g data-part="hands" transform="translate(4 4)">' + hp.body + '</g>', n + ' ' + pl(n, 'finger', 'fingers') + ' up');
      var ansN = ask === 'fold' ? n - 1 : n;
      if (ask === 'fold') {
        steps = [{ text: 'Count the fingers: ' + n + '.', change: String(n), say: 'Show me ' + n + ' fingers.' },
          { text: 'Fold 1 finger down.', change: n + ' − 1', say: '1 less.' },
          { text: 'Count the fingers up now.', change: String(ansN), say: '1 less than ' + n + ' is ' + ansN + '.' }];
      } else {
        steps = [{ text: n > 5 ? 'One hand is full: 5.' : 'Touch each finger that is up.', change: n > 5 ? '5' : 'count', say: n > 5 ? 'A full hand is 5.' : 'Say one number for each finger.' },
          { text: n > 5 ? 'Count on the other hand.' : 'The last number is how many.', change: n > 7 ? '6 ... ' + n : n === 7 ? '6, 7' : String(n), say: 'Count on to ' + n + '.' },
          { text: 'There are ' + n + ' ' + pl(n, 'finger', 'fingers') + '.', change: String(n), say: n + ' ' + pl(n, 'finger', 'fingers') + ' up.' }];
      }
      var prompt2 = ask === 'fold' ? 'Show me ' + n + ' fingers. Fold 1 down. How many now? Circle the number.' :
        P.q === 'all' ? 'Count all the fingers. Circle the number.' : P.q === 'how' ? 'How many fingers? Circle the number.' : P.q === 'howmany' ? 'Count the fingers. How many?' :
        P.form === 'circle' ? 'Count the fingers. Circle the number.' : 'Count the fingers.';
      out = { prompt: prompt2, frame: '', picture: hpic, ans: [String(ansN)], steps: steps, meta: { max: n } };
      if (ask === 'fold' || P.form === 'circle') {
        var lo = Math.max(1, ansN - 1), items = [lo, lo + 1, lo + 2], why = items.map(function (x) {
          if (x === ansN) return '';
          if (ask === 'fold') return x === n ? 'forgot to fold 1 down' : x > n ? 'counted on 1, not back' : 'folded 2 down';
          return x < n ? 'missed a finger' : x === n + 1 ? 'counted a finger twice' : 'counted 2 fingers twice';
        });
        out.choices = { style: 'circle', items: items.map(String), right: items.indexOf(ansN), why: why };
        out.mistake = items.filter(function (x) { return x !== ansN; }).map(function (x) { return x + ' = ' + why[items.indexOf(x)]; }).join('; ') + '.';
        steps[steps.length - 1] = { text: 'Circle ' + ansN + '.', change: 'circle ' + ansN, say: ansN + ' ' + pl(ansN, 'finger', 'fingers') + '.' };
        out.ans = [];
      } else out.mistake = (n + 1) + ' = counted a finger twice.';
      return out;
    }
  });

  // ======================================================================== pk_drawcmp
  var DC_TIERS = [{ dlo: 1, dhi: 3 }, { dlo: 4, dhi: 5 }, { dlo: 6, dhi: 7 }, { dlo: 8, dhi: 9 }];
  function dcTiers(P) {
    var q = P.q || 'more';
    if (q === 'dice') return [{ dlo: 1, dhi: 2 }, { dlo: 3, dhi: 4 }, { dlo: 5, dhi: 6 }];
    if (q === 'fewer') return [{ dlo: 3, dhi: 5 }].concat(DC_TIERS.slice(2));   // fewer than 2: only 1 is right
    return DC_TIERS.map(function (t) { return { dlo: q === 'moredots' ? Math.max(2, t.dlo) : t.dlo, dhi: t.dhi }; });
  }
  var DC_KIND = { cubes: 'cube', counters: 'counter', balls: 'ball', dots: 'counter', apples: 'apple', candies: 'sweet' };
  var DC_COLS = { counter: [RED, '#f2b705', '#3f9b3a'], cube: ['#3f9b3a', '#f2b705', RED] };
  function dcThing(kind, cx, cy, s, col) {
    if (kind === 'counter') return '<circle data-thing="1" cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + r1(s * 0.36) + '" fill="' + (col || RED) + '" stroke="' + INK + '" stroke-width="1.5"/>';
    if (kind === 'cube') return '<rect data-thing="1" x="' + r1(cx - s * 0.38) + '" y="' + r1(cy - s * 0.38) + '" width="' + r1(s * 0.76) + '" height="' + r1(s * 0.76) + '" fill="' + (col || '#3f9b3a') + '" stroke="' + INK + '" stroke-width="1.5"/>';
    return '<g data-thing="1">' + Regen.drawObj(kind, cx, cy, s * 0.9) + '</g>';
  }
  // 2 boxes side by side: the group given (left, its label) and the empty box (right, its label); key: the box filled
  function dcPic(n, m, kind, labA, labB, key, dice, look) {
    look = look || {};
    var s = 46, per = look.per || 5, gcol = DC_COLS[kind] ? DC_COLS[kind][look.col || 0] : null, zz = look.zz && !DC_COLS[kind] ? s * 0.4 : 0, rowsA = Math.max(2, Math.ceil(Math.max(n, m || 0, 5) / per)), bw = per * s + 30, bh = rowsA * (s + zz) + 30, gap = 36, body = '';
    function box(x, lab, cnt, col, empty, isDice) {
      var b = '<rect x="' + x + '" y="34" width="' + bw + '" height="' + bh + '" rx="16" fill="#fff" stroke="#4a7a2a" stroke-width="2.5"' + (empty ? ' stroke-dasharray="8 6"' : '') + '/>';
      if (lab) b += '<text x="' + (x + bw / 2) + '" y="24" text-anchor="middle" font-size="22" font-weight="700" font-family="Andika, sans-serif" fill="#1F4E8C">' + lab + '</text>';
      if (isDice) { var c = card(x + (bw - 130) / 2, 34 + (bh - 130) / 2, cnt, DOT_COLS[look.col || 0]); return b + c.body; }
      for (var i = 0; i < cnt; i++) b += dcThing(kind, x + 15 + s / 2 + (i % per) * s, 34 + 15 + s / 2 + Math.floor(i / per) * (s + zz) + (zz && i % 2 ? zz : 0), s, col);
      return b;
    }
    if (dice) bh = Math.max(bh, 150);
    body += '<g data-part="given">' + box(0, labA, n, gcol, false, dice) + '</g>';
    body += '<g data-part="drawn">' + box(bw + gap, labB, key ? m : 0, BLUE, true, false) + '</g>';
    return svgWrap(2 * bw + gap + 4, bh + 40, body, key ? 'the group drawn' : 'draw a group');
  }
  Regen.register('pk_drawcmp', {
    label: 'Draw more, fewer or the same', grades: ['PK', 'K'], defaults: {},
    tiers: function (P) { return dcTiers(P); },
    ownTier: true,
    defaultTier: function (P, list) { return tierOfD(list, P.d, 1); },
    pick: function (r, t, P) {
      var n = ri(r, t.dlo, t.dhi), q = P.q || 'more', names = shuffle(r, K.NAMES).slice(0, 2);
      var m = q === 'fewer' ? n - ri(r, 1, Math.min(2, n - 1)) : q === 'more' || q === 'you' || q === 'moredots' ? n + ri(r, 1, n >= 9 ? 1 : 2) : n;
      return { n: n, m: m, names: names, col: ri(r, 0, 2), per: pick(r, [5, 4, 3]), zz: ri(r, 0, 1) };
    },
    build: function (v, P) {
      var n = v.n, m = v.m, q = P.q || 'more', obj = P.obj || (q === 'fewer' ? 'counters' : q === 'same' ? 'balls' : q === 'moredots' || q === 'dice' ? 'dots' : 'cubes');
      var kind = DC_KIND[obj] || 'cube', one = obj.replace(/ies$/, 'y').replace(/s$/, ''), w = function (k) { return k === 1 ? one : obj; };
      var A = v.names[0], B = v.names[1], prompt, labA = '', labB = '', txt, rule;
      if (q === 'more' || q === 'you') { prompt = A + ' has ' + n + ' ' + w(n) + '. Draw more ' + obj + ' for ' + (q === 'you' ? 'you' : B) + '.'; labA = A; labB = q === 'you' ? 'You' : B; rule = 'more than ' + n; }
      else if (q === 'fewer') { prompt = A + ' has ' + n + ' ' + w(n) + '. Draw fewer ' + obj + '.'; labA = A; rule = 'fewer than ' + n; }
      else if (q === 'moredots') { prompt = 'Draw a group with more dots than this group.'; rule = 'more than ' + n; }
      else if (q === 'dice') { prompt = 'Draw the same number of dots as the dice.'; rule = 'the same: ' + n; }
      else { prompt = 'Draw the same amount of ' + obj + '.'; rule = 'the same: ' + n; }
      var many = q === 'same' || q === 'dice' ? false : true;
      txt = many ? rule + ' ' + w(n) + ', for example ' + m + ' ' + w(m) : n + ' ' + w(n) + ' drawn';
      var steps = [{ text: 'Count the ' + (q === 'dice' ? 'dots on the dice' : obj) + ': ' + n + '.', change: String(n), say: 'Touch and count.' },
        { text: q === 'fewer' ? 'Fewer: draw fewer than ' + n + '.' : many ? 'More: draw more than ' + n + '.' : 'The same: draw ' + n + '.', change: rule, say: q === 'fewer' ? 'Draw one and count. Stop before ' + n + '.' : many ? 'Draw one and count. Go past ' + n + '.' : 'Draw one and count. Stop at ' + n + '.' },
        { text: 'Check: count both groups.', change: txt, say: many ? 'Many numbers are right. ' + m + ' is one.' : 'Both groups have ' + n + '.' }];
      var mistake = q === 'fewer' ? 'Drawing ' + n + ' or more: that is not fewer than ' + n + '.' : many ? 'Drawing ' + n + ' (the same) or fewer: more means past ' + n + '.' : 'Drawing one too many or too few: count again.';
      return { prompt: prompt, frame: '', picture: dcPic(n, m, kind, labA, labB, false, q === 'dice', v), ans: [], steps: steps, mistake: mistake,
        meta: { keyPicture: dcPic(n, m, kind, labA, labB, true, q === 'dice', v), check: 'teacher', answerText: txt, checkNote: 'Teacher check: ' + txt + '.' + (many ? ' Any ' + rule + ' is right.' : ''), max: Math.max(n, m) } };
    }
  });

  // ======================================================================== pk_drawfor
  // 'cake': an empty cake, the key draws the candles. 'each': a row of birds or cats, the key draws a worm or a ball
  // under each one. 'story': There are 7 cars. Draw 7 counters. (an empty ten frame; the key fills the top row first)
  var DF_TIERS = { cake: [{ dlo: 1, dhi: 2 }, { dlo: 3, dhi: 5 }, { dlo: 6, dhi: 7 }],
    each: [{ dlo: 2, dhi: 3 }, { dlo: 4, dhi: 6 }, { dlo: 7, dhi: 8 }],
    story: [{ dlo: 2, dhi: 4 }, { dlo: 5, dhi: 7 }, { dlo: 8, dhi: 10 }] };
  function cat(cx, cy, look) {
    var c = ['#f0a040', '#b0b0b0', '#8d6e63'][look || 0], st = ' stroke="' + INK + '" stroke-width="2"';
    return '<g data-thing="1"><polygon points="' + (cx - 24) + ',' + (cy - 6) + ' ' + (cx - 20) + ',' + (cy - 34) + ' ' + (cx - 4) + ',' + (cy - 18) + '" fill="' + c + '"' + st + '/>' +
      '<polygon points="' + (cx + 24) + ',' + (cy - 6) + ' ' + (cx + 20) + ',' + (cy - 34) + ' ' + (cx + 4) + ',' + (cy - 18) + '" fill="' + c + '"' + st + '/>' +
      '<circle cx="' + cx + '" cy="' + cy + '" r="24" fill="' + c + '"' + st + '/>' +
      '<circle cx="' + (cx - 9) + '" cy="' + (cy - 4) + '" r="3.5" fill="' + INK + '"/><circle cx="' + (cx + 9) + '" cy="' + (cy - 4) + '" r="3.5" fill="' + INK + '"/>' +
      '<polygon points="' + (cx - 4) + ',' + (cy + 4) + ' ' + (cx + 4) + ',' + (cy + 4) + ' ' + cx + ',' + (cy + 9) + '" fill="#c2185b"/>' +
      '<path d="M' + (cx - 6) + ' ' + (cy + 8) + ' L' + (cx - 26) + ' ' + (cy + 4) + ' M' + (cx - 6) + ' ' + (cy + 11) + ' L' + (cx - 26) + ' ' + (cy + 13) + ' M' + (cx + 6) + ' ' + (cy + 8) + ' L' + (cx + 26) + ' ' + (cy + 4) + ' M' + (cx + 6) + ' ' + (cy + 11) + ' L' + (cx + 26) + ' ' + (cy + 13) + '" stroke="' + INK + '" stroke-width="1.3"/></g>';
  }
  function worm(cx, cy) {
    return '<g data-thing="1"><path d="M' + (cx - 24) + ' ' + cy + ' q6 -12 12 0 t12 0 t12 0 t12 0" fill="none" stroke="#d9668f" stroke-width="9" stroke-linecap="round"/>' +
      '<circle cx="' + (cx + 22) + '" cy="' + (cy - 2) + '" r="2" fill="' + INK + '"/></g>';
  }
  var EACH = { bird: { a: 'bird', b: 'worm' }, cat: { a: 'cat', b: 'ball' } };
  function dfPic(v, P, key) {
    var q = P.q || 'cake', n = v.n, body = '', W, H;
    if (q === 'cake') {
      var c = cake(18, 4, 7, n, null, v.look);
      body = c.body + '<g data-part="drawn">' + (key ? c.candles.replace(/#7fb3e8/g, BLUE) : '') + '</g>';
      W = c.w + 22; H = c.h + 8;
    } else if (q === 'each') {
      var e = EACH[P.pair] || EACH.bird, s = 76, top = '', bot = '';
      for (var i = 0; i < n; i++) {
        var cx = s / 2 + 8 + i * s;
        top += e.a === 'cat' ? cat(cx, 44, v.look) : '<g data-thing="1">' + Regen.drawObj('bird', cx, 40 + (v.look === 1 ? (i % 2) * 10 : v.look === 2 ? ((i + 1) % 2) * 10 : 0), s * 0.86) + '</g>';
        bot += '<rect x="' + (cx - s / 2 + 6) + '" y="92" width="' + (s - 12) + '" height="60" rx="10" fill="#fff" stroke="#4a7a2a" stroke-width="2" stroke-dasharray="6 5"/>';
        if (key) bot += e.b === 'worm' ? worm(cx, 124) : dcThing('ball', cx, 122, 52);
      }
      body = '<g data-part="things">' + top + '</g>' + '<g data-part="drawn">' + bot + '</g>';
      W = n * s + 16; H = 160;
    } else {   // story: the things in a row, an empty ten frame below
      var row = objRow(v.kind, n, 4, 4, 58, v.look), fs = 48, fy = row.h + 24, fr = '';
      for (var j = 0; j < 10; j++) {
        var x = 4 + (j % 5) * fs, y = fy + Math.floor(j / 5) * fs;
        fr += '<rect x="' + x + '" y="' + y + '" width="' + fs + '" height="' + fs + '" fill="#fff" stroke="' + INK + '" stroke-width="2"/>';
        if (key && j < n) fr += '<circle data-thing="1" cx="' + (x + fs / 2) + '" cy="' + (y + fs / 2) + '" r="17" fill="' + BLUE + '" stroke="' + INK + '" stroke-width="1.5"/>';
      }
      body = '<g data-part="things">' + row.body + '</g><g data-part="drawn">' + fr + '</g>';
      W = Math.max(row.w, 5 * fs) + 8; H = fy + 2 * fs + 8;
    }
    return svgWrap(r1(W), r1(H), body, key ? 'drawn' : 'draw it');
  }
  var STORY_KIND = { cars: 'car', candies: 'sweet', apples: 'apple', balls: 'ball', cookies: 'cookie' };
  Regen.register('pk_drawfor', {
    label: 'Draw it: candles, 1 for each, counters for a set', grades: ['PK', 'K'], defaults: {},
    tiers: function (P) { return DF_TIERS[P.q || 'cake'] || DF_TIERS.cake; },
    ownTier: true,
    defaultTier: function (P, list) { return tierOfD(list, P.d, 1); },
    pick: function (r, t, P) {
      return { n: ri(r, t.dlo, t.dhi), name: pick(r, K.NAMES), kind: STORY_KIND[P.obj] || 'car', look: ri(r, 0, 2) };
    },
    build: function (v, P) {
      var q = P.q || 'cake', n = v.n, prompt, txt, steps, mistake;
      if (q === 'cake') {
        prompt = 'Draw ' + n + ' ' + pl(n, 'candle', 'candles') + ' on the cake.';
        txt = n + ' ' + pl(n, 'candle', 'candles') + ' drawn on the cake';
        steps = [{ text: 'Say the number: ' + n + '.', change: String(n), say: 'We need ' + n + ' ' + pl(n, 'candle', 'candles') + '.' }, { text: 'Draw one candle and count.', change: '1, 2, 3 ...', say: 'Count as you draw.' }, { text: 'Stop at ' + n + '.', change: txt, say: 'The last number is ' + n + '.' }];
        mistake = 'Drawing one too many or too few: count the candles again.';
      } else if (q === 'each') {
        var e = EACH[P.pair] || EACH.bird;
        prompt = 'Draw 1 ' + e.b + ' for each ' + e.a + '.';
        txt = n + ' ' + e.b + 's, 1 under each ' + e.a;
        steps = [{ text: 'Count the ' + e.a + 's: ' + n + '.', change: String(n), say: 'Touch and count.' }, { text: 'Draw 1 ' + e.b + ' under each ' + e.a + '.', change: 'one to one', say: 'One ' + e.a + ', one ' + e.b + '.' }, { text: 'Count the ' + e.b + 's.', change: txt, say: 'The same number: ' + n + '.' }];
        mistake = 'Drawing 2 for one ' + e.a + ', or missing one: 1 for each.';
      } else {
        var obj = P.obj || 'cars', one = obj.replace(/ies$/, 'y').replace(/s$/, ''), w = n === 1 ? one : obj;
        prompt = (P.lead2 === 'has' ? v.name + ' has ' + n + ' ' + w + '.' : 'There are ' + n + ' ' + w + '.') + ' Draw ' + n + ' counters.';
        txt = n + ' counters' + (n > 5 ? ': 5 on top, ' + (n - 5) + ' below' : ' in the top row');
        steps = [{ text: 'Count the ' + obj + ': ' + n + '.', change: String(n), say: 'Touch and count.' }, { text: 'Fill the top row first.', change: Math.min(n, 5) + ' on top', say: 'Draw one counter and count.' }, { text: 'Stop at ' + n + '.', change: txt, say: n + ' ' + obj + ', ' + n + ' counters.' }];
        mistake = 'Drawing one too many or too few: count the counters again.';
      }
      return { prompt: prompt, frame: '', picture: dfPic(v, P, false), ans: [], steps: steps, mistake: mistake,
        meta: { keyPicture: dfPic(v, P, true), check: 'teacher', answerText: txt, checkNote: 'Teacher check: ' + txt + '.', max: n } };
    }
  });


  // ======================================================================== pk_lunch (a lunch set: a sandwich, an apple and a drink)
  // params.q 'pick': Circle the lunch box that is a set. (2 or 3 boxes; the others are real mistakes: a toy in place of
  // food, a thing missing, 2 of one thing and none of another); 'is': Is this a lunch set? (Yes or No, one box).
  // Tiers: 2 boxes, a thing missing | 2 boxes, a toy in place of food (the lessons' own) | 2 boxes, 2 of one thing |
  // 3 boxes (2 on top, 1 below), a toy and a missing thing | 3 boxes, a toy and 2 of one thing.
  var LS_TIERS = [{ k: 2, w: ['miss'] }, { k: 2, w: ['toy'] }, { k: 2, w: ['double'] }, { k: 3, w: ['toy', 'miss'] }, { k: 3, w: ['toy', 'double'] }];
  var LS_SET = ['sandwich', 'apple', 'drink'], LS_TOYS = ['ball', 'pencil', 'car'];
  function sandwich(cx, cy) {
    return '<g data-item="sandwich"><polygon points="' + (cx - 30) + ',' + (cy + 22) + ' ' + (cx + 30) + ',' + (cy + 22) + ' ' + cx + ',' + (cy - 28) + '" fill="#d9a35b" stroke="' + INK + '" stroke-width="2" stroke-linejoin="round"/>' +
      '<polygon points="' + (cx - 22) + ',' + (cy + 17) + ' ' + (cx + 22) + ',' + (cy + 17) + ' ' + cx + ',' + (cy - 19) + '" fill="#fbe7c0"/>' +
      '<path d="M' + (cx - 18) + ' ' + (cy + 8) + ' q9 -6 18 0 t18 0" fill="none" stroke="#3f9b3a" stroke-width="4" stroke-linecap="round"/></g>';
  }
  function drink(cx, cy) {
    return '<g data-item="drink"><rect x="' + (cx - 18) + '" y="' + (cy - 22) + '" width="36" height="48" rx="4" fill="#f59f2a" stroke="' + INK + '" stroke-width="2"/>' +
      '<rect x="' + (cx - 12) + '" y="' + (cy - 8) + '" width="24" height="18" rx="3" fill="#fff3c4"/>' +
      '<path d="M' + (cx + 6) + ' ' + (cy - 22) + ' L' + (cx + 10) + ' ' + (cy - 38) + ' L' + (cx + 20) + ' ' + (cy - 40) + '" fill="none" stroke="#2f6fbd" stroke-width="4" stroke-linecap="round"/></g>';
  }
  function lsItem(kind, cx, cy) {
    if (kind === 'sandwich') return sandwich(cx, cy);
    if (kind === 'drink') return drink(cx, cy);
    return '<g data-item="' + kind + '">' + Regen.drawObj(kind, cx, cy, 58, 1) + '</g>';
  }
  // one lunch box at x0, the things inside in a row
  function lunchBox(x0, items, set, label) {
    var w = 250, body = '<g data-set="' + set + '">';
    body += '<path d="M' + (x0 + w / 2 - 34) + ' 30 v-14 a10 10 0 0 1 10 -10 h48 a10 10 0 0 1 10 10 v14" fill="none" stroke="#6d4c41" stroke-width="6"/>';
    body += '<rect x="' + x0 + '" y="30" width="' + w + '" height="104" rx="16" fill="#e3f2fd" stroke="' + INK + '" stroke-width="2.5"/>';
    items.forEach(function (it, i) { body += lsItem(it, x0 + w / 2 + (i - (items.length - 1) / 2) * 76, 84); });
    body += '</g>';
    if (label) body += '<text x="' + (x0 + w / 2) + '" y="164" text-anchor="middle" font-size="24" font-weight="700" font-family="Andika, sans-serif" fill="#1F4E8C">' + label + '</text>';
    return body;
  }
  function lsWrong(r, kind) {
    var a = shuffle(r, LS_SET.slice());
    if (kind === 'toy') { a[ri(r, 0, 2)] = pick(r, LS_TOYS); return a; }
    if (kind === 'miss') return a.slice(0, 2);
    var keep = a.slice(0, 2); return shuffle(r, [keep[0], keep[0], keep[1]]);   // double: 2 of one thing, none of another
  }
  function lsWhy(items) {
    var toy = items.filter(function (x) { return LS_SET.indexOf(x) < 0; })[0], missing = LS_SET.filter(function (x) { return items.indexOf(x) < 0; });
    var dbl = LS_SET.filter(function (x) { return items.filter(function (y) { return y === x; }).length > 1; })[0];
    var an = function (x) { return (/^[aeiou]/.test(x) ? 'an ' : 'a ') + x; };
    if (toy) return 'it has ' + an(toy) + ', not ' + an(missing[0]);
    if (dbl) return 'it has 2 ' + (dbl === 'sandwich' ? 'sandwiches' : dbl + 's') + ' and no ' + missing[0];
    return 'it has no ' + missing[0];
  }
  var LUNCH_SAY = 'A lunch set has a sandwich, an apple and a drink.';
  Regen.register('pk_lunch', {
    label: 'A lunch set: circle the set, is it a set?', grades: ['PK'], defaults: {},
    tiers: function () { return LS_TIERS; },
    defaultTier: function () { return 1; },
    pick: function (r, t, P) {
      if (P.q === 'is') {
        var truth = r() < 0.5;
        return { boxes: [truth ? shuffle(r, LS_SET.slice()) : lsWrong(r, pick(r, t.w))], right: truth ? 0 : 1 };
      }
      var k = t.k, right = ri(r, 0, k - 1), wr = shuffle(r, t.w.slice()), boxes = [];
      for (var i = 0, j = 0; i < k; i++) boxes.push(i === right ? shuffle(r, LS_SET.slice()) : lsWrong(r, wr[j++ % wr.length]));
      return { boxes: boxes, right: right };
    },
    build: function (v, P) {
      var k = v.boxes.length, W = Math.min(k, 2) * 250 + (Math.min(k, 2) - 1) * 30 + 8, H = k > 2 ? 300 : 144, body = '';
      var names = k === 1 ? [] : k === 2 ? ['the lunch box on the left', 'the lunch box on the right'] : ['the top left lunch box', 'the top right lunch box', 'the bottom lunch box'];
      var at = function (i) { return i < 2 ? [4 + i * 280, 0] : [4 + 140, 156]; };
      v.boxes.forEach(function (b, i) { var a = at(i); body += '<g transform="translate(' + a[0] + ' ' + a[1] + ')">' + lunchBox(0, b, i, '') + '</g>'; });
      var pic = svgWrap(W, H, body, 'lunch boxes'), steps;
      if (P.q === 'is') {
        var isSet = v.right === 0, why = lsWhy(v.boxes[0]), items = ['Yes', 'No'];
        steps = [{ text: 'A lunch set: a sandwich, an apple, a drink.', change: 'sandwich, apple, drink', say: 'One of each thing.' },
          { text: 'Look in the lunch box.', change: isSet ? 'one of each' : why, say: isSet ? 'It has a sandwich, an apple and a drink.' : 'Look: ' + why + '.' },
          { text: 'So the answer is ' + items[v.right] + '.', change: items[v.right], say: 'Circle ' + items[v.right] + '.' }];
        var whyc = isSet ? ['', 'it has a sandwich, an apple and a drink'] : [why, ''];
        return { prompt: 'Is this a lunch set? Circle Yes or No.', story: LUNCH_SAY, frame: '', picture: pic, ans: [items[v.right]], steps: steps,
          mistake: items.map(function (x, i) { return i === v.right ? '' : x + ' = ' + whyc[i]; }).filter(Boolean).join('; ') + '.',
          choices: { style: 'circle', items: items, right: v.right, why: whyc }, meta: { max: 3 } };
      }
      var whys = v.boxes.map(function (b, i) { return i === v.right ? '' : lsWhy(b); });
      steps = [{ text: 'A lunch set: a sandwich, an apple, a drink.', change: 'sandwich, apple, drink', say: 'One of each thing.' },
        { text: 'Check each lunch box.', change: whys.filter(Boolean).join('; '), say: 'Is something missing? Is something not food?' },
        { text: 'Circle the lunch set.', change: 'circle ' + names[v.right], say: 'Circle ' + names[v.right] + '.' }];
      var ka = at(v.right), key = svgWrap(W, H, body + '<rect data-key="1" x="' + (ka[0] - 3) + '" y="' + (ka[1] + 2) + '" width="256" height="140" rx="22" fill="none" stroke="#d62828" stroke-width="5"/>', 'lunch boxes');
      return { prompt: 'Circle the lunch box that is a set.', story: LUNCH_SAY, frame: '', picture: pic, ans: [names[v.right]], steps: steps,
        mistake: whys.map(function (w, i) { return w ? names[i] + ': ' + w : ''; }).filter(Boolean).join('; ') + '.',
        choices: { style: 'picture', items: names, right: v.right, why: whys }, meta: { keyPicture: key, max: k } };
    }
  });


  // ======================================================================== pk_pattern (audit, 22 Dec)
  // Circle what comes next. A row of pictures that repeats, a "?" box at its end, and 2 or 3 pictures to choose from (the
  // PK warm-ups: car, ball, car, ball, ?). Before, these warm-ups gave a number track to count on.
  // Tiers: AB with 2 choices | AB with 3 (one is not in the pattern) | AAB or ABB | ABC. At least 1 whole repeat is on show.
  var PT_TIERS = [{ units: ['AB'], k: 2 }, { units: ['AB'], k: 3 }, { units: ['AAB', 'ABB'], k: 3 }, { units: ['ABC'], k: 3 }];
  var PT_OBJ = ['star', 'flower', 'apple', 'banana', 'ball', 'car', 'fish', 'duck', 'cookie', 'balloon', 'shell', 'strawberry'];
  Regen.register('pk_pattern', {
    label: 'Patterns: circle what comes next', grades: ['PK'], defaults: {},
    tiers: function () { return PT_TIERS; },
    defaultTier: function () { return 1; },
    pick: function (r, t) {
      var unit = pick(r, t.units), o = shuffle(r, PT_OBJ.slice()), L = unit.length;
      var n = L === 2 ? ri(r, 4, 5) : ri(r, 5, 6), at = function (i) { return o['ABC'.indexOf(unit[i % L])]; };
      var seq = []; for (var i = 0; i < n; i++) seq.push(at(i));
      var ans = at(n), inn = o.slice(0, unit.indexOf('C') >= 0 ? 3 : 2), ch = inn.slice();
      if (t.k > ch.length) ch.push(o[3]);
      return { seq: seq, unit: unit.split('').map(function (c) { return o['ABC'.indexOf(c)]; }), ans: ans, ch: shuffle(r, ch) };
    },
    build: function (v) {
      var s = 72, W = 508, x0 = (W - (v.seq.length + 1) * s) / 2, body = '<g data-part="row">';
      v.seq.forEach(function (o, i) { body += '<g data-item="' + o + '">' + Regen.drawObj(o, x0 + (i + 0.5) * s, 42, 64, 1) + '</g>'; });
      body += '</g><rect x="' + (x0 + v.seq.length * s + 4) + '" y="10" width="64" height="64" rx="10" fill="#fff" stroke="' + INK + '" stroke-width="2.5" stroke-dasharray="7 5"/>' +
        '<text x="' + (x0 + v.seq.length * s + 36) + '" y="54" text-anchor="middle" font-size="34" font-weight="700" font-family="Andika, sans-serif" fill="' + INK + '">?</text>';
      var k = v.ch.length, cw = 110, gap = 40, c0 = (W - k * cw - (k - 1) * gap) / 2, right = v.ch.indexOf(v.ans), key = '';
      v.ch.forEach(function (o, i) {
        var x = c0 + i * (cw + gap);
        body += '<rect x="' + x + '" y="100" width="' + cw + '" height="100" rx="16" fill="#fff" stroke="' + INK + '" stroke-width="2.5"/>' +
          '<g data-choice="' + o + '">' + Regen.drawObj(o, x + cw / 2, 150, 78, 1) + '</g>';
        if (i === right) key = '<rect data-key="1" x="' + (x - 6) + '" y="94" width="' + (cw + 12) + '" height="112" rx="20" fill="none" stroke="#d62828" stroke-width="5"/>';
      });
      var names = v.ch.map(function (o) { return 'the ' + o; });
      var why = v.ch.map(function (o) { return o === v.ans ? '' : v.seq.indexOf(o) < 0 ? 'it is not in the pattern' : 'it is in the pattern, but it does not come next'; });
      return { prompt: 'Circle what comes next.', frame: '', picture: svgWrap(W, 210, body, 'a pattern'), ans: [names[right]],
        steps: [{ text: 'Say the pattern.', change: v.seq.join(', '), say: 'Point to each picture. Say its name.' },
          { text: 'Find the part that repeats.', change: v.unit.join(', '), say: 'This part comes again and again: ' + v.unit.join(', ') + '.' },
          { text: 'Circle what comes next.', change: 'circle ' + names[right], say: 'Next is ' + names[right] + '.' }],
        mistake: names.map(function (x, i) { return why[i] ? x + ': ' + why[i] : ''; }).filter(Boolean).join('; ') + '.',
        choices: { style: 'picture', items: names, right: right, why: why },
        meta: { keyPicture: svgWrap(W, 210, body + key, 'a pattern'), max: v.unit.length } };
    }
  });


  // ======================================================================== pk_turn (G2, audit 22 Dec)
  // The arrow makes a quarter turn clockwise. Which way does it face now? N E S W (this warm-up gave a number line before).
  // Tiers: a quarter turn clockwise | a half turn | a quarter turn counterclockwise | a three-quarter turn clockwise.
  var TU_TIERS = [{ q: 1, dir: 1 }, { q: 2, dir: 1 }, { q: 1, dir: -1 }, { q: 3, dir: 1 }];
  var NESW = ['N', 'E', 'S', 'W'], TURN = { 1: 'quarter', 2: 'half', 3: 'three-quarter' };
  Regen.register('pk_turn', {
    label: 'Turns: which way does the arrow face?', grades: ['G2'], defaults: {},
    tiers: function () { return TU_TIERS.map(function (t) { return Object.assign({}, t); }); },
    namedTier: function (P, list) { return P.q == null ? -1 : list.findIndex(function (t) { return t.q === P.q && t.dir === (P.dir || 1); }); },
    defaultTier: function () { return 1; },
    pick: function (r, t) { return { from: ri(r, 0, 3), q: t.q, dir: t.dir }; },
    build: function (v) {
      var end = (v.from + v.dir * v.q + 4) % 4, back = (v.from - v.dir * v.q + 4) % 4, way = v.dir > 0 ? 'clockwise' : 'counterclockwise';
      var c = 130, R = 84, at = [[c, c - R - 12], [c + R + 26, c + 10], [c, c + R + 32], [c - R - 26, c + 10]], body = '<circle cx="' + c + '" cy="' + c + '" r="' + R + '" fill="#fff" stroke="' + INK + '" stroke-width="2.5"/>';
      NESW.forEach(function (w, i) { body += '<text x="' + at[i][0] + '" y="' + at[i][1] + '" text-anchor="middle" font-size="28" font-weight="700" font-family="Andika, sans-serif" fill="' + INK + '">' + w + '</text>'; });
      var arrow = function (i, col) { return '<g data-arrow="1" transform="rotate(' + 90 * i + ' ' + c + ' ' + c + ')"><line x1="' + c + '" y1="' + c + '" x2="' + c + '" y2="' + (c - R + 30) + '" stroke="' + col + '" stroke-width="7" stroke-linecap="round"/><polygon points="' + (c - 15) + ',' + (c - R + 32) + ' ' + (c + 15) + ',' + (c - R + 32) + ' ' + c + ',' + (c - R + 6) + '" fill="' + col + '"/></g>'; };
      var hub = '<circle cx="' + c + '" cy="' + c + '" r="7" fill="' + INK + '"/>', steps = [], path = [NESW[v.from]];
      for (var i = 1; i <= v.q; i++) path.push(NESW[(v.from + v.dir * i + 4) % 4]);
      steps.push({ text: 'See where the arrow starts.', change: NESW[v.from], say: 'The arrow faces ' + NESW[v.from] + '.' });
      steps.push({ text: v.dir > 0 ? 'Clockwise: turn the way a clock turns.' : 'Counterclockwise: turn the other way from a clock.', change: v.dir > 0 ? 'N, E, S, W' : 'N, W, S, E', say: 'Show the turn with your finger.' });
      steps.push({ text: 'A ' + TURN[v.q] + ' turn is ' + v.q + (v.q === 1 ? ' step' : ' steps') + '.', change: path.join(' → '), say: 'Each quarter turn is one step around the circle.' });
      steps.push({ text: 'Circle ' + NESW[end] + '.', change: NESW[end], say: 'Now the arrow faces ' + NESW[end] + '.' });
      var why = NESW.map(function (w, j) { return j === end ? '' : j === v.from ? 'the arrow did not turn' : v.q !== 2 && j === back ? 'turned the wrong way' : 'turned too far or not far enough'; });
      return { prompt: 'The arrow makes a ' + TURN[v.q] + ' turn ' + way + '. Which way does it face now? Circle it.', frame: '', picture: svgWrap(2 * c, 2 * c, body + arrow(v.from, BLUE) + hub, 'an arrow in a circle'), ans: [NESW[end]], steps: steps,
        mistake: NESW.map(function (w, j) { return why[j] ? w + ' = ' + why[j] : ''; }).filter(Boolean).join('; ') + '.',
        choices: { style: 'circle', items: NESW.slice(), right: end, why: why }, meta: { max: v.q } };
    }
  });


  // ======================================================================== pv_cmpexpr (Write <, > or =. with sums and units)
  // One to 3 lines, each "left [] right": params.kinds, one per line: 'ns' (a number and a place value sum: 392 [] 300 + 90
  // + 2), 'sn' (the sum first: 60 + 7 [] 87; G4 mixed order: 4,000 + 10,000 [] 13,000), 'ss' (2 sums: 10 + 20 [] 10 + 16),
  // 'uu' (units: 5 tens 1 one [] 2 tens 8 ones), 'nn' (2 numbers across a boundary: 600,000 [] 599,999; the top G4 tier 640,000 [] 639,999). The sign on each
  // line is drawn (<, > or =; never = for nn); a wrong side differs in one place. params.num: the lesson's biggest number.
  var CE_TIERS = [{ id: 's', lo: 11, hi: 50 }, { id: 'D2', lo: 51, hi: 99 }, { id: 'G1top', lo: 100, hi: 120 }, { id: 'D3', D: 3 }, { id: 'D3z', D: 3, z: 1 },
    { id: 'D4', D: 4 }, { id: 'D5', D: 5 }, { id: 'D6', D: 6 }, { id: 'D6x', D: 6, x: 1 }, { id: 'D6xm', D: 6, x: 1, m: 1 }];
  var CE_GR = { G1: 's D2 G1top', G2: 's D2 D3 D3z', G4: 'D3 D4 D5 D6 D6x D6xm' };
  var UNITW = [['one', 'ones'], ['ten', 'tens'], ['hundred', 'hundreds']];
  function pvAll(n) { var out = [], k = 0; while (n > 0) { var d = n % 10; if (d) out.unshift(d * Math.pow(10, k)); n = Math.floor(n / 10); k++; } return out; }
  function ceNum(r, t, kd) {
    if (t.x && kd === 'nn') return ri(r, 2, 9) * Math.pow(10, t.D - 1) + (t.m ? ri(r, 1, 9) * Math.pow(10, t.D - 2) : 0);   // 600,000 and 599,999 (m: 640,000 and 639,999)
    if (t.D >= 4) {   // built from its parts: the top digit, then 1 or 2 more places (2 at most from 10,000 up)
      var maxp = t.D >= 5 ? 2 : 3, np = ri(r, 2, maxp), places = shuffle(r, Array.from({ length: t.D - 1 }, function (_, k) { return k; })).slice(0, np - 1);
      return ri(r, 1, 9) * Math.pow(10, t.D - 1) + places.reduce(function (x, k) { return x + ri(r, 1, 9) * Math.pow(10, k); }, 0);
    }
    for (var i = 0; i < 400; i++) {
      var n = t.lo ? ri(r, t.lo, t.hi) : ri(r, Math.pow(10, t.D - 1), Math.pow(10, t.D) - 1);
      if (n % 10 === 0 && !t.x && (t.lo || t.D <= 3)) continue;
      if (t.D === 3 && !!t.z !== /0/.test(String(n).slice(1))) continue;
      if (t.D >= 4 && pvAll(n).length > (t.D >= 5 ? 2 : 3)) continue;   // 3 parts at most, 2 from 10,000 up (40,000 + 6): one line fits
      if ((kd === 'ns' || kd === 'sn') && pvAll(n).length < 2) continue;   // a sum has 2 parts at least
      return n;
    }
    throw new Error('pv_cmpexpr: no number');
  }
  // the other side's value: = the same; < or > one place changed (a digit up or down by 1 to 3)
  function ceOther(r, a, rel, t) {
    if (rel === '=') return a;
    var parts = String(a).length, max = t.lo ? t.hi : Math.pow(10, t.D) - 1, min = t.lo ? t.lo : Math.pow(10, t.D - 1);
    for (var i = 0; i < 200; i++) {
      var k = ri(r, 0, parts - 1), d = ri(r, 1, 3) * Math.pow(10, k) * (rel === '<' ? -1 : 1);
      var b = a - d;   // rel is the sign of a [] b: a < b means b is bigger
      if (rel === '<') b = a + Math.abs(d); else b = a - Math.abs(d);
      if (b < min || b > max || b === a) continue;
      if (t.D >= 4 && pvAll(b).length > (t.D >= 5 ? 2 : 3)) continue;
      if (pvAll(b).length < 2) continue;
      if (t.D === 3 && !t.z && /0/.test(String(b).slice(1))) continue;   // D3: no zero inside on either side (D3z has one)
      if (Math.floor(b / Math.pow(10, k + 1)) !== Math.floor(a / Math.pow(10, k + 1)) && k < parts - 1) continue;   // only that place changes
      return b;
    }
    return a;   // no fitting number: the sides are equal
  }
  function sumText(n, mix) { var p = pvAll(n); if (p.length === 1) p = [n - n % Math.pow(10, String(n).length - 1) || n]; if (mix && p.length > 1) p = p.slice(1).concat([p[0]]); return p.map(fmt).join(' + '); }
  function unitsText2(n) {
    var ds = String(n).split('').map(Number), L = ds.length, bits = [];
    ds.forEach(function (d, i) { var k = L - 1 - i; if (d || k === 0) bits.push(d + ' ' + UNITW[k][d === 1 ? 0 : 1]); });
    return bits.join(' ');
  }
  // 2 addends that are not the place value parts (10 + 16, 20 + 30): G1's sums of sums
  function twoAdd(r, n) { var a = 10 * ri(r, 1, Math.max(1, Math.floor(n / 10) - 1)); return fmt(a) + ' + ' + fmt(n - a); }
  var CEP = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands', 'millions'];
  Regen.register('pv_cmpexpr', {
    label: 'Write <, > or =: numbers, sums and units', grades: ['G1', 'G2', 'G4'], defaults: {},
    tiers: function (P) { var gr = (CE_GR[P.grade] || '').split(' '); return CE_TIERS.filter(function (t) { return gr.indexOf(t.id) >= 0; }); },
    defaultTier: function (P, list) {
      var n = P.num, id = n == null ? '' : n <= 50 ? 's' : n <= 99 ? 'D2' : n <= 120 && P.grade === 'G1' ? 'G1top' : 'D' + String(n).length + (P.x ? 'x' : String(n).length === 3 && /0/.test(String(n).slice(1)) ? 'z' : '');
      for (var i = 0; i < list.length; i++) if (list[i].id === id) return i;
      return 1;
    },
    pick: function (r, t, P) {
      var kinds = String(P.kinds || 'sn').split(' '), lines = [];
      kinds.forEach(function (kd) {
        var a = ceNum(r, t, kd), rel = kd === 'nn' ? pick(r, ['<', '>']) : pick(r, ['<', '>', '=']);
        if (kd === 'nn') { var b0 = t.x ? a - 1 : ceOther(r, a, rel === '<' ? '<' : '>', t); if (t.x && rel === '<') { lines.push({ k: kd, a: b0, b: a }); return; } lines.push({ k: kd, a: rel === '>' ? a : Math.min(a, b0), b: rel === '>' ? Math.min(a, b0) : Math.max(a, b0) }); return; }
        lines.push({ k: kd, a: a, b: ceOther(r, a, rel, t), mix: r() < 0.5 });
      });
      return { lines: lines };
    },
    build: function (v, P) {
      var mixOK = P.grade === 'G4', rr = K.mulberry(v.lines.reduce(function (x, l) { return x + l.a * 7 + l.b; }, 1));
      var text = v.lines.map(function (l) {
        if (l.k === 'ns') return [fmt(l.a), sumText(l.b, mixOK && l.mix)];
        if (l.k === 'sn') return [sumText(l.a, mixOK && l.mix), fmt(l.b)];
        if (l.k === 'ss') return [twoAdd(rr, l.a), twoAdd(rr, l.b)];
        if (l.k === 'uu') return [unitsText2(l.a), unitsText2(l.b)];
        return [fmt(l.a), fmt(l.b)];
      });
      var signs = v.lines.map(function (l) { return l.a < l.b ? '<' : l.a > l.b ? '>' : '='; });
      var frame = text.map(function (x) { return x[0] + ' [] ' + x[1]; }).join('\n');
      var vals = v.lines.map(function (l, i) { return fmt(l.a) + ' ' + signs[i] + ' ' + fmt(l.b); });
      var steps = [{ text: 'Work out the value of each side.', change: v.lines.map(function (l) { return fmt(l.a) + ' and ' + fmt(l.b); }).join('; '), say: 'Add the parts. Read the units.' },
        { text: 'Compare the values, biggest place first.', change: vals.join('; '), say: 'Which side is greater? Or are they equal?' },
        { text: 'Write the signs.', change: signs.join(', '), say: 'The open side faces the greater number.' }];
      // the slip on this problem's own numbers: a lower place that points the other way (52 and 47: 2 is less than 7)
      var trap = '';
      v.lines.forEach(function (l) {
        var a = String(l.a), b = String(l.b), L = a.length, j = 0;
        if (trap || l.a === l.b || L !== b.length || (l.k !== 'uu' && l.k !== 'nn')) return;
        while (a[j] === b[j]) j++;
        for (var i = L - 1; i > j && !trap; i--) if (a[i] !== b[i] && (a[i] > b[i]) !== (a[j] > b[j])) trap = 'Comparing the ' + CEP[L - 1 - i] + ' (' + a[i] + ' and ' + b[i] + '), not the ' + CEP[L - 1 - j] + ' (' + a[j] + ' and ' + b[j] + ').';
      });
      var mistake = trap || (v.lines.some(function (l) { return l.k === 'uu' || l.k === 'nn'; }) ? 'Turning the sign around: the open side faces the greater number.' : 'Comparing the first numbers you see, not the value of each side.');
      return { prompt: 'Write <, > or =.', frame: frame, picture: '', ans: signs, steps: steps, mistake: mistake, meta: { max: Math.max.apply(null, v.lines.map(function (l) { return Math.max(l.a, l.b); })) } };
    }
  });
  if (root && root.AwsajRegenView && root.AwsajRegenView.strand) root.AwsajRegenView.strand('pv_cmpexpr', true);

  if (typeof module !== 'undefined' && module.exports) module.exports = {};
})(typeof window !== 'undefined' ? window : this);
