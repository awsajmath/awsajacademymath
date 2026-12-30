/* Elementary Math: Regenerate engine, Measurement strand, round L4: problems that READ A CLOCK or COUNT COINS AND NOTES,
 * with the picture drawn here (strand id measurement in lessons/intervention/pathways.json: its time and money lessons).
 *
 * Load after lessons/regen/regen.js and the ONE house clock (lessons/paper/clock.js, a byte copy of lessons/_kit/clock.js:
 * window.AwsajClock). Registers its types with Regen.register(type, def) and uses Regen.kit.
 *   clock_read   What time is it? The shared clock (blue hour hand, red minute hand; the hour hand moves on with the
 *                minutes). Tim, 12 Dec: the 5-minute numbers round the face appear ONLY on Easier, as a help.
 *                params.kind: past ([] minutes past []) | to ([] minutes to []) | half (It is half past [].) |
 *                oclock (It is [] o'clock.) | hour (Write the hour. []) | digital ([]:[]) | ampm (It is morning. []:[] a.m.) |
 *                h24 (It is evening. Write the time on the 24-hour clock. []:[]); params.ask: the lesson's own question;
 *                params.it: false drops "It is" from the half / o'clock frame; params.part: morning | afternoon | evening | night
 *   money_count  Count the money. The lessons' one plain gray coins and notes style (lessons.coins_svg: QR notes, dh coins,
 *                value only). Tim, 12 Dec: Easier draws them in order (notes first, then coins greatest to least); Same and
 *                Harder mix them up, so the child must find the greatest first.
 *                params.kind: dh ([] dirhams) | dhs ([] dh) | qrdhw ([] riyals and [] dirhams) | qrdh (QR [] and [] dh) |
 *                riyals ([] riyals) | dec (QR [], coins labelled 0.25 as in the lesson); params.ask: the lesson's question;
 *                params.words: true lists the money in the question ("How much money? QR 10, QR 5, 25 dh") with no picture
 *   clock_match  Match the clocks (Tim, 12 Dec: "choose, write, draw"), for the lesson problems with a digital card ("Draw the
 *                hands. Show 4:30.", "Circle all the clocks that show 6:35."): Easier circles the house clock that shows the
 *                card (A/B/C, real mistakes), Same writes the house clock's time in digital boxes, Harder draws the hands (a
 *                drawing: meta.keyPicture is the right clock, meta.check 'teacher'). params: look, h24, draw, s (see section 3)
 * clock_read and money_count climb Tim's answer ladder (11 Dec, def.formLadder): Easier = A/B/C choices whose wrong options are real mistakes (the
 * number under the minute hand read as minutes, past and to mixed up, the hour read from the next number; a note counted as
 * 1 dh, a coin forgotten, the coins counted, not their values); Same = digit boxes with the lesson's printed words; Harder =
 * a writing line whose key lists every right way ("50 minutes past 8", "10 minutes to 9", "8:50"; "QR 17", "17 riyals",
 * "1,700 dh"). Each size has three tiers (tier field af: abc, box, line), so Easier, Same and Harder are one step apart.
 * Money: 100 dh = QR 1, "QR 3" beside amounts, "riyals" and "dirhams" in words.
 * Solvers: clockmoney_test.js reads the picture (hand angles from the SVG lines, coin values from the drawn coins).
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen || !Regen.register) throw new Error('clockmoney.js: load regen.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, fmt = K.fmt;
  function clockLib() {
    var C = root && root.AwsajClock;
    if (!C && typeof require !== 'undefined') { try { C = require('../../paper/clock.js'); } catch (e) { C = null; } }
    if (!C || !C.clockSVG) throw new Error('clockmoney.js: load lessons/paper/clock.js (the house clock) first');
    return C;
  }
  function two0(n) { return (n < 10 ? '0' : '') + n; }
  function forms(sizes) {
    var out = [];
    sizes.forEach(function (t) { ['abc', 'box', 'line'].forEach(function (af) { out.push(Object.assign({}, t, { af: af, simple: 1 })); }); });
    return out;
  }
  // the lesson problem's own tier: its size class (s) in its own answer form (af, the digit boxes unless it says)
  function ownTier(P, list) {
    var af = P.af || 'box', s = P.s != null ? P.s : list[0].s;
    for (var i = 0; i < list.length; i++) if (list[i].s === s && list[i].af === af) return i;
    for (var j = 0; j < list.length; j++) if (list[j].af === af) return j;
    return 1;
  }
  // 2 or 3 lettered choices from [right, [wrong, why] ...]: no repeats; order from the problem's own numbers
  function choicesOf(seed, right, wrong) {
    var seen = {}, items = [[right, '']];
    seen[right] = 1;
    wrong.forEach(function (w) { if (w && w[0] && !seen[w[0]] && items.length < 3) { seen[w[0]] = 1; items.push(w); } });
    if (items.length < 2) throw new Error('clockmoney: no wrong choice');
    var order = shuffle(K.mulberry(seed), items.map(function (x, i) { return i; }));
    return { items: order.map(function (i) { return items[i][0]; }), right: order.indexOf(0), why: order.map(function (i) { return items[i][1]; }) };
  }
  function safeAsk(a, dflt) { return typeof a === 'string' && a.length < 90 && !/\d|[<>]/.test(a) ? a : dflt; }
  function writeIt(q) { return /\bWrite\b/.test(q) ? q : q + ' Write it.'; }

  var D = {};

  // ================================================================ 1. read a clock
  // the house clock, with the 5-minute numbers round it on Easier only (the mockup l4-clock-mockup.png, row B)
  function clockPic(h, m, fives) {
    var s = clockLib().clockSVG(h, m, { size: 200, label: 'a clock' });
    return fives ? withFives(s) : s;
  }
  function withFives(s) {
    var body = s.slice(s.indexOf('>') + 1, s.lastIndexOf('</svg>')), t = '';
    for (var n = 0; n < 12; n++) {
      var a = n * 30 * Math.PI / 180, x = 100 + 117 * Math.sin(a), y = 100 - 117 * Math.cos(a);
      t += '<text x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle" dominant-baseline="central" font-family="Andika, Lexend, Arial, sans-serif" ' +
        'font-weight="700" font-size="17" fill="#6a4c93" data-fives="1">' + n * 5 + '</text>';
    }
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-36 -36 272 272" width="272" height="272" role="img" aria-label="a clock" class="aclock">' + body + t + '</svg>';
  }
  var NEXT = function (h) { return h % 12 + 1; };
  function mins(n) { return n + (n === 1 ? ' minute' : ' minutes'); }
  // every right way to say a time in words and figures (the key of a writing line)
  function waysOf(h, m) {
    var nx = NEXT(h), w = [];
    if (m === 0) w.push(h + " o'clock", h + ':00');
    else if (m === 30) w.push('half past ' + h, '30 minutes past ' + h, h + ':30');
    else if (m === 15) w.push('quarter past ' + h, '15 minutes past ' + h, h + ':15');
    else if (m === 45) w.push('quarter to ' + nx, '15 minutes to ' + nx, '45 minutes past ' + h, h + ':45');
    else if (m < 30) w.push(m + ' minutes past ' + h, h + ':' + two0(m));
    else w.push((60 - m) + ' minutes to ' + nx, m + ' minutes past ' + h, h + ':' + two0(m));
    return w;
  }
  var PART = { morning: [6, 11], afternoon: [12, 16], evening: [17, 20], night: [21, 23] };
  var CLOCK_KINDS = {
    past: [{ s: 0, ms: [5, 10, 15, 20, 25] }],
    to: [{ s: 0, ms: [35, 40, 45, 50, 55] }],
    half: [{ s: 0, ms: [30] }],
    oclock: [{ s: 0, ms: [0] }],
    hour: [{ s: 0, ms: [0] }],
    // the digital kinds step through the minutes: o'clock, half past, quarter past and to, 5 minutes, any minute
    digital: [{ s: 0, ms: [0] }, { s: 1, ms: [30] }, { s: 2, ms: [15, 45] }, { s: 3, ms: [5, 10, 20, 25, 35, 40, 50, 55] }, { s: 4, ms: 'any' }],
    ampm: [{ s: 0, ms: [0, 15, 30, 45] }, { s: 1, ms: [5, 10, 20, 25, 35, 40, 50, 55] }, { s: 2, ms: 'any' }],
    h24: [{ s: 0, ms: [0, 15, 30, 45] }, { s: 1, ms: [5, 10, 20, 25, 35, 40, 50, 55] }, { s: 2, ms: 'any' }]
  };
  var ASK = {
    past: 'What time is it?', to: 'What time is it?', half: 'What time is it?', oclock: 'What time is it?', hour: 'Write the hour.',
    digital: 'Write the time on the digital clock.', ampm: 'Write the digital time.', h24: 'Write the time on the 24-hour clock.'
  };
  function kindOf(P) { return CLOCK_KINDS[P.kind] ? P.kind : 'digital'; }
  D.clock_read = {
    label: 'Read the clock: What time is it?', grades: ['G1', 'G2', 'G3'], formLadder: true,
    defaults: { G1: 1, G2: 1, G3: 1 },
    demo: [
      { label: 'G2 Tell the time to 5 minutes, I Do 1: [] minutes past []', params: { grade: 'G2', kind: 'past', s: 0, af: 'box', ask: 'What time is it?', tier: 1 },
        values: { kind: 'past', h: 2, H: 2, m: 10, part: 'morning', af: 'box', ask: 'What time is it?', it: true }, src: 'G2_Tell_the_time_to_5_minutes ido 1 (10 minutes past 2)' },
      { label: 'G2 Tell the time to 5 minutes, We Do 1: [] minutes to []', params: { grade: 'G2', kind: 'to', s: 0, af: 'box', ask: 'What time is it?', tier: 1 },
        values: { kind: 'to', h: 8, H: 8, m: 50, part: 'morning', af: 'box', ask: 'What time is it?', it: true }, src: 'G2_Tell_the_time_to_5_minutes wedo 1 (10 minutes to 9)' },
      { label: "G1 O'clock and half past, You Do 1: It is half past [].", params: { grade: 'G1', kind: 'half', s: 0, af: 'box', ask: 'What time is it?', it: true, tier: 1 },
        values: { kind: 'half', h: 1, H: 1, m: 30, part: 'morning', af: 'box', ask: 'What time is it?', it: true }, src: 'G1_Oclock_and_half_past youdo 1 (half past 1)' },
      { label: 'G2 Read time on a digital clock, I Do 1: []:[]', params: { grade: 'G2', kind: 'digital', s: 3, af: 'box', ask: 'Write the time on the digital clock.', tier: 10 },
        values: { kind: 'digital', h: 3, H: 3, m: 20, part: 'morning', af: 'box', ask: 'Write the time on the digital clock.', it: true }, src: 'G2_Read_time_on_a_digital_clock ido 1 (3:20)' },
      { label: 'G3 Analogue and digital times, I Do 2: []:[] p.m.', params: { grade: 'G3', kind: 'ampm', part: 'evening', s: 1, af: 'box', ask: 'Write the digital time.', tier: 4 },
        values: { kind: 'ampm', h: 7, H: 19, m: 55, part: 'evening', af: 'box', ask: 'Write the digital time.', it: true }, src: 'G3_Convert_between_analogue_and_digital_times ido 2 (7:55 p.m.)' }
    ],
    tiers: function (P) { return forms(CLOCK_KINDS[kindOf(P)]); },
    defaultTier: function (P, list) { return ownTier(P, list); },
    pick: function (r, t, P) {
      var kind = kindOf(P), part = PART[P.part] ? P.part : (kind === 'h24' ? 'evening' : 'morning');
      for (var i = 0; i < 200; i++) {
        var m = t.ms === 'any' ? ri(r, 1, 59) : pick(r, t.ms), h, H;
        if (t.ms === 'any' && m % 5 === 0) continue;
        if (kind === 'ampm' || kind === 'h24') { H = ri(r, PART[part][0], PART[part][1]); h = H % 12 || 12; }
        else { h = ri(r, 1, 12); H = h; }
        if ((kind === 'oclock' || kind === 'hour') && h === 12) continue;   // "12 o'clock" is also the long hand's number
        return { kind: kind, h: h, H: H, m: m, part: part, af: t.af, ask: safeAsk(P.ask, ASK[kind]), it: P.it !== false };
      }
      throw new Error('clock_read');
    },
    build: function (v) {
      var h = v.h, m = v.m, nx = NEXT(h), kind = v.kind, af = v.af, steps = [], M = [], ans, frame, boxAns, join = null;
      var dig = h + ':' + two0(m), pm = v.H >= 12 ? 'p.m.' : 'a.m.';
      var under = m === 0 ? 12 : m / 5;                   // the number the minute hand points to (when it is on one)
      var hourStep = m === 0 ? { text: 'Look at the short blue hand.', change: 'on ' + h, say: 'The hour hand points to ' + h + '.' } :
        // where the hand really is (6:35 is just past halfway, not "just past 6"; 22 Dec audit)
        { text: 'Look at the short blue hand.', change: hourWhere(h, m), say: 'The hour hand is ' + hourWhere(h, m) + '. ' + (kind === 'to' ? 'It is not ' + nx + " o'clock yet." : 'The hour is ' + h + '.') };
      var fives = function (n) { var o = []; for (var k = 5; k <= n; k += 5) o.push(k); return o.join(', '); };
      var minStep = m % 5 ? { text: 'Count the red hand in 5s, then 1s.', change: fives(m - m % 5) + ', then ' + (m % 5) + ' more: ' + m, say: 'Count in 5s from 12, then count the little marks.' } :
        m === 0 ? { text: 'Look at the long red hand.', change: 'on 12', say: "The minute hand on 12 means o'clock." } :
          { text: 'Count the red hand in 5s from 12.', change: fives(m), say: 'The minute hand points to ' + under + '. That is ' + m + ' minutes.' };
      if (kind === 'past') {
        ans = m + ' minutes past ' + h; frame = '[] minutes past []'; boxAns = [String(m), String(h)];
        steps = [hourStep, minStep];
        M = [[mins(under) + ' past ' + h, 'read the number under the minute hand as the minutes'], [m + ' minutes to ' + h, 'mixed up past and to'], [m + ' minutes past ' + nx, 'read the hour from the next number']];
      } else if (kind === 'to') {
        var mt = 60 - m;
        ans = mt + ' minutes to ' + nx; frame = '[] minutes to []'; boxAns = [String(mt), String(nx)];
        steps = [hourStep, { text: 'Count the red hand in 5s up to 12.', change: fives(mt), say: 'The minute hand needs ' + mt + ' more minutes to get to 12.' }];
        M = [[mt + ' minutes to ' + h, 'read the hour from the number before'], [mt + ' minutes past ' + nx, 'mixed up past and to'], [mins(12 - under) + ' to ' + nx, 'read the number of steps on the face as minutes']];
      } else if (kind === 'half') {
        ans = 'half past ' + h; frame = (v.it ? 'It is half past [].' : 'half past []'); boxAns = [String(h)];
        steps = [{ text: 'The long red hand is on 6.', change: 'half past', say: 'Half way around: half past.' }, hourStep];
        M = [['half past ' + nx, 'read the hour from the next number'], ['half past 6', 'read the minute hand as the hour'], [h + " o'clock", "mixed up o'clock and half past"]];
      } else if (kind === 'oclock' || kind === 'hour') {
        ans = h + " o'clock"; boxAns = [String(h)];
        frame = kind === 'hour' ? '[]' : (v.it ? 'It is [] o’clock.' : '[] o’clock');
        steps = [{ text: 'The long red hand is on 12.', change: "o'clock", say: "The minute hand on 12 means o'clock." }, hourStep];
        M = [["12 o'clock", 'read the long hand, not the short hand'], ['half past ' + h, "mixed up o'clock and half past"], [nx + " o'clock", 'read the next number']];
        if (kind === 'hour') M = [['12', 'read the long hand, not the short hand'], [String(nx), 'read the next number'], [String(h === 1 ? 12 : h - 1), 'read the number before']];
      } else {
        // the digital kinds: hours : minutes (2 digits)
        var hh = kind === 'h24' ? v.H : h, txt = kind === 'h24' ? two0(v.H) + ':' + two0(m) : dig + (kind === 'ampm' ? ' ' + pm : '');
        ans = txt; join = ':';
        frame = '[]:[]' + (kind === 'ampm' ? ' ' + pm : ''); boxAns = [kind === 'h24' ? two0(v.H) : String(h), two0(m)];
        steps = [hourStep, minStep];
        if (kind === 'ampm') steps.push({ text: 'It is ' + v.part + ': ' + pm, change: pm, say: (pm === 'a.m.' ? 'Morning times are a.m.' : 'After noon the times are p.m.') });
        if (kind === 'h24') steps.push(v.H === 12 ? { text: 'Noon: keep 12.', change: '12', say: 'Noon is 12 on the 24-hour clock.' } :
          v.H < 12 ? { text: 'It is ' + v.part + ': keep the hour.', change: h + ' → ' + two0(h), say: h < 10 ? 'Write the hour with 2 digits.' : 'Morning hours stay the same.' } :
          { text: 'It is ' + v.part + ': add 12 to the hour.', change: h + ' + 12 = ' + v.H, say: 'After noon the hours go on: 13, 14, 15 ...' });
        var sfx = kind === 'ampm' ? ' ' + pm : '', H2 = function (x, mm) { return kind === 'h24' ? two0(x) + ':' + two0(mm) : x + ':' + two0(mm) + sfx; };
        M = [];
        if (m % 5 === 0 && m) M.push([H2(hh, under), 'wrote the number under the minute hand as the minutes']);
        if (m > 30) M.push([H2(kind === 'h24' ? (v.H + 1) % 24 : nx, m), 'read the hour from the next number']);
        if (m > 30 && m % 5 === 0) M.push([H2(kind === 'h24' ? (v.H + 1) % 24 : nx, 60 - m), 'wrote "' + (60 - m) + ' minutes to ' + nx + '" as ' + nx + ':' + two0(60 - m)]);
        if (kind === 'ampm') M.push([dig + ' ' + (pm === 'a.m.' ? 'p.m.' : 'a.m.'), 'mixed up a.m. and p.m.']);
        if (kind === 'h24' && v.H < 12) M.push([(h + 12) + ':' + two0(m), 'added 12 to a morning hour'], [h + ':' + two0(m), 'wrote the hour with 1 digit']);
        else if (kind === 'h24') M.push([h + ':' + two0(m), 'did not add 12'], [two0(v.H - 2) + ':' + two0(m), 'added 10, not 12']);
        if (m === 0) M.push([kind === 'h24' ? '12:' + two0(h * 5 % 60) : '12:' + two0(h * 5 % 60) + sfx, 'mixed up the two hands'], [H2(hh, 12), 'wrote the 12 under the minute hand as minutes']);
        if (m % 5) M.push([H2(hh, Math.floor(m / 5)), 'counted the 5-minute steps, not the minutes']);
        if (m % 5 && Math.round(m / 5) !== Math.floor(m / 5)) M.push([H2(hh, Math.round(m / 5)), 'wrote the number near the minute hand as the minutes']);
        if (m && m < 30 && m % 5 === 0) M.push([H2(hh === 1 ? 12 : (kind === 'h24' ? v.H - 1 : hh - 1), m), 'read the hour from the number before']);
        if (m === 30 || m === 15) M.push([H2(nx, m), 'read the hour from the next number']);
      }
      M = M.filter(function (w) { return w[0] !== (kind === 'hour' ? String(h) : ans); });   // 12:00 with the hands mixed up is 12:00 again
      var last = { text: af === 'abc' ? 'Circle the time.' : 'Write the time.', change: ans, say: 'It is ' + ans + '.' };
      if (kind === 'hour') last = { text: af === 'abc' ? 'Circle the hour.' : 'Write the hour.', change: af === 'line' ? h + " o'clock" : String(h), say: "It is " + h + " o'clock." };
      steps.push(last);
      var core = { picture: clockPic(h, m, af === 'abc'), steps: steps.slice(-6), meta: { h: h, m: m, H: v.H } };
      var lead = kind === 'ampm' || kind === 'h24' ? 'It is ' + v.part + '. ' : '';
      if (af === 'abc') {
        var right = kind === 'hour' ? String(h) : ans;
        core.prompt = lead + v.ask; core.ans = [right]; core.choices = choicesOf(h * 61 + m * 7 + v.H, right, M);
      } else if (af === 'line') {
        var acc = kind === 'h24' ? [ans] : kind === 'ampm' ? [ans, dig + ' ' + pm.replace(/\./g, '')] :
          kind === 'digital' ? [dig] : kind === 'hour' ? [h + " o'clock", h + ':00'] : waysOf(h, m);
        if (kind === 'to') acc = [ans].concat(waysOf(h, m).filter(function (x) { return x !== ans; }));
        core.prompt = lead + writeIt(v.ask); core.ans = [acc[0]]; core.line = acc;
        core.steps[core.steps.length - 1] = Object.assign({}, core.steps[core.steps.length - 1], { change: acc[0] });
      } else {
        core.prompt = lead + v.ask; core.frame = frame;
        core.ans = boxAns; core.leak = 'joined'; core.meta.answerText = kind === 'hour' ? h + " o'clock" : ans;
        if (join) core.join = join;
      }
      core.mistake = M.length ? M[0][0] + ' = ' + M[0][1] + '.' : '';
      return core;
    }
  };

  // ================================================================ 2. count coins and notes
  var COIN_R = { 1: 25, 5: 27, 10: 28, 25: 30, 50: 32 }, COIN_FILL = '#efefef', NOTE_FILL = '#f4f4f4';
  var NOTE_W = 92, NOTE_H = 50, GAP = 14, ROW_H = 70;
  function coinLabel(v, dec) { return dec ? (v / 100).toFixed(2) : v + ' dh'; }
  // a row (or two) of plain gray notes and coins: lessons.coins_svg's drawing, values in dirhams (100 and up = a QR note)
  function moneyPic(vals, dec) {
    // one row, as the lessons draw it, while it stays big enough on a card; a long row breaks into 2 rows
    var wOf = function (v) { return (v >= 100 ? NOTE_W : 2 * COIN_R[v]) + GAP; }, total = vals.reduce(function (a, v) { return a + wOf(v); }, 0);
    var nr = vals.length > 2 ? Math.min(3, Math.ceil(total / 330)) : 1, rows = [], cur = [], cw = 0;
    vals.forEach(function (v, i) {
      if (cur.length && rows.length < nr - 1 && cw + wOf(v) / 2 > total / nr && vals.length - i >= 1) { rows.push(cur); cur = []; cw = 0; }
      cur.push(v); cw += wOf(v);
    });
    rows.push(cur);
    var parts = [], W = 0;
    rows.forEach(function (row, ri2) {
      var x = 6, y0 = ri2 * (ROW_H + 10);
      row.forEach(function (v) {
        if (v >= 100) {
          var fs = NOTE_H * 0.42, y = y0 + (ROW_H - NOTE_H) / 2;
          parts.push('<g data-money="note"><rect x="' + x + '" y="' + y + '" width="' + NOTE_W + '" height="' + NOTE_H + '" rx="5" fill="' + NOTE_FILL + '" stroke="#333" stroke-width="2"/>' +
            '<text x="' + (x + NOTE_W / 2) + '" y="' + (y + NOTE_H / 2 + fs * 0.36).toFixed(1) + '" font-size="' + Math.round(fs) + '" font-family="Andika, Lexend, Arial, sans-serif" font-weight="700" text-anchor="middle">QR ' + v / 100 + '</text></g>');
          x += NOTE_W + GAP;
        } else {
          var r = COIN_R[v];
          parts.push('<g data-money="coin"><circle cx="' + (x + r) + '" cy="' + (y0 + ROW_H / 2) + '" r="' + r + '" fill="' + COIN_FILL + '" stroke="#333" stroke-width="2"/>' +
            '<text x="' + (x + r) + '" y="' + (y0 + ROW_H / 2 + 5.5) + '" font-size="15" font-family="Andika, Lexend, Arial, sans-serif" font-weight="700" text-anchor="middle">' + coinLabel(v, dec) + '</text></g>');
          x += 2 * r + GAP;
        }
      });
      W = Math.max(W, x - GAP + 6);
    });
    var Hh = rows.length * ROW_H + (rows.length - 1) * 10;
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + W + ' ' + Hh + '" width="' + W + '" height="' + Hh + '" role="img" aria-label="coins and notes" style="min-height:14mm">' + parts.join('') + '</svg>';
  }
  function money(c, kind) {
    // an amount in the kind's own words: "91 dirhams", "85 dh", "6 riyals and 66 dirhams", "QR 6 and 66 dh", "7 riyals", "QR 6.62"
    var Q = Math.floor(c / 100), d = c % 100;
    if (kind === 'dh') return fmt(c) + (c === 1 ? ' dirham' : ' dirhams');
    if (kind === 'dhs') return fmt(c) + ' dh';
    if (kind === 'dec') return 'QR ' + fmt(Q) + '.' + two0(d);
    if (kind === 'qrdhw' || kind === 'riyals') return (Q ? fmt(Q) + (Q === 1 ? ' riyal' : ' riyals') : '') + (Q && d ? ' and ' : '') + (d ? d + (d === 1 ? ' dirham' : ' dirhams') : '');
    return (Q ? 'QR ' + fmt(Q) : '') + (Q && d ? ' and ' : '') + (d ? d + ' dh' : '');
  }
  function moneyWays(c, kind, grade) {
    var Q = Math.floor(c / 100), d = c % 100, out = [money(c, kind)];
    if (c >= 100) out.push(d ? 'QR ' + fmt(Q) + ' and ' + d + ' dh' : 'QR ' + fmt(Q), d ? fmt(Q) + (Q === 1 ? ' riyal' : ' riyals') + ' and ' + d + (d === 1 ? ' dirham' : ' dirhams') : fmt(Q) + (Q === 1 ? ' riyal' : ' riyals'));
    out.push(fmt(c) + ' dh', fmt(c) + ' dirhams');
    if (grade !== 'G1' && grade !== 'G2' && d && (c >= 100 || kind === 'dec')) out.push('QR ' + fmt(Q) + '.' + two0(d));
    var seen = {};
    return out.filter(function (x) { if (seen[x]) return false; seen[x] = 1; return true; });
  }
  // sizes: how many notes and coins, which notes and coins, and whether the coins make QR 1 or more (an exchange)
  var MONEY_KINDS = {
    dh: [{ s: 0, notes: [0, 0], coins: [2, 3], max: 60 }, { s: 1, notes: [0, 0], coins: [3, 5], max: 99 }, { s: 2, notes: [0, 0], coins: [5, 6], max: 99 }],
    dhs: [{ s: 0, notes: [0, 0], coins: [2, 3], max: 60 }, { s: 1, notes: [0, 0], coins: [3, 4], max: 99 }, { s: 2, notes: [0, 0], coins: [5, 6], max: 99 }],
    riyals: [{ s: 0, notes: [2, 3], coins: [0, 0], nv: [1, 5] }, { s: 1, notes: [3, 4], coins: [0, 0], nv: [1, 5, 10] }, { s: 2, notes: [4, 5], coins: [0, 0], nv: [1, 5, 10] }],
    qrdhw: [{ s: 0, notes: [1, 2], coins: [2, 3], nv: [1, 5], max: 99 }, { s: 1, notes: [2, 3], coins: [3, 4], nv: [1, 5], max: 99 }, { s: 2, notes: [2, 3], coins: [4, 5], nv: [1, 5, 10], ex: 1 }],
    qrdh: [{ s: 0, notes: [1, 2], coins: [2, 3], nv: [1, 5], max: 99 }, { s: 1, notes: [2, 3], coins: [3, 4], nv: [1, 5, 10], max: 99 }, { s: 2, notes: [2, 3], coins: [4, 5], nv: [1, 5, 10], ex: 1 }],
    dec: [{ s: 0, notes: [1, 2], coins: [2, 3], nv: [1, 5], max: 99 }, { s: 1, notes: [2, 3], coins: [3, 4], nv: [1, 5, 10], max: 99 }, { s: 2, notes: [2, 3], coins: [4, 5], nv: [1, 5, 10], ex: 1 }]
  };
  var MASK = { dh: 'Count the money.', dhs: 'How much money?', riyals: 'Count the money.', qrdhw: 'Count the money.', qrdh: 'How much money?', dec: 'Count the money. Write the amount.' };
  var COINS = [50, 25, 10, 5, 1];
  function mKind(P) { return MONEY_KINDS[P.kind] ? P.kind : 'qrdh'; }
  function sortDesc(a) { return a.slice().sort(function (x, y) { return y - x; }); }
  D.money_count = {
    label: 'Count the coins and notes', grades: ['G2', 'G3'], formLadder: true,
    defaults: { G2: 1, G3: 1 },
    demo: [
      { label: 'G2 Riyals and dirhams, I Do 3: [] riyals and [] dirhams', params: { grade: 'G2', kind: 'qrdhw', s: 1, af: 'box', ask: 'Count the money.', tier: 4 },
        values: { kind: 'qrdhw', vals: [500, 100, 50, 10, 5, 1], af: 'box', ask: 'Count the money.', words: false }, src: 'G2_Pounds_and_pence ido 3 (6 riyals and 66 dirhams)' },
      { label: 'G2 Riyals and dirhams, I Do 2: [] dirhams', params: { grade: 'G2', kind: 'dh', s: 1, af: 'box', ask: 'Count the money. Start with the greatest coin.', tier: 4 },
        values: { kind: 'dh', vals: [50, 25, 10, 5, 1], af: 'box', ask: 'Count the money. Start with the greatest coin.', words: false }, src: 'G2_Pounds_and_pence ido 2 (91 dirhams)' },
      { label: 'G2 Add money, Exit 2: QR [] and [] dh', params: { grade: 'G2', kind: 'qrdh', s: 0, af: 'box', ask: 'How much money?', tier: 1 },
        values: { kind: 'qrdh', vals: [500, 50, 25, 10], af: 'box', ask: 'How much money?', words: false }, src: 'G2_Add_money exit 2 (QR 5 and 85 dh)' },
      { label: 'G3 Write money using decimals, We Do 1: QR []', params: { grade: 'G3', kind: 'dec', s: 1, af: 'box', ask: 'Count the money. Write the amount.', tier: 4 },
        values: { kind: 'dec', vals: [1000, 500, 50, 25, 10, 5], af: 'box', ask: 'Count the money. Write the amount.', words: false }, src: 'G3_Write_money_using_decimals wedo 1 (QR 15.90)' }
    ],
    tiers: function (P) { return forms(MONEY_KINDS[mKind(P)]); },
    defaultTier: function (P, list) { return ownTier(P, list); },
    pick: function (r, t, P) {
      var kind = mKind(P);
      for (var i = 0; i < 600; i++) {
        var nn = ri(r, t.notes[0], t.notes[1]), nc = ri(r, t.coins[0], t.coins[1]), notes = [], coins = [];
        for (var a = 0; a < nn; a++) notes.push(100 * pick(r, t.nv));
        for (var b = 0; b < nc; b++) coins.push(pick(r, t.s === 0 ? [50, 25, 10, 5] : COINS));
        var cs = coins.reduce(function (x, y) { return x + y; }, 0), ns = notes.reduce(function (x, y) { return x + y; }, 0);
        if (t.max && cs > t.max) continue;
        if (t.ex && (cs < 100 || cs % 100 === 0 || cs > 190)) continue;
        if (nc && t.s === 0 && new Set(coins).size < coins.length) continue;     // the smallest size: no two coins the same
        if (nc && t.s > 0 && new Set(coins).size < 2) continue;
        if (nn && kind !== 'riyals' && ns > 1600) continue;
        var tot = cs + ns;
        if (kind !== 'riyals' && kind !== 'dh' && kind !== 'dhs' && tot % 100 === 0) continue;  // an amount with dirhams
        if (kind === 'riyals' && notes.length > 1 && new Set(notes).size < 2 && nn > 3) continue;
        var vals = sortDesc(notes.concat(coins));
        if (t.af !== 'abc') {
          // Same and Harder: mixed up (never in order, and the greatest is not first)
          var mix = vals, tries = 0;
          do { mix = shuffle(r, vals); tries++; } while ((mix[0] === vals[0] || mix.join() === vals.join()) && tries < 40);
          if (mix[0] === vals[0] && new Set(vals).size > 1) continue;
          vals = mix;
        }
        return { kind: kind, vals: vals, af: t.af, ask: safeAsk(P.ask, MASK[kind]), words: !!P.words };
      }
      throw new Error('money_count');
    },
    build: function (v, P) {
      var kind = v.kind, vals = v.vals, dec = kind === 'dec', tot = vals.reduce(function (x, y) { return x + y; }, 0);
      var srt = sortDesc(vals), notes = srt.filter(function (x) { return x >= 100; }), coins = srt.filter(function (x) { return x < 100; });
      var ns = notes.reduce(function (x, y) { return x + y; }, 0), cs = tot - ns, ordered = vals.join() === srt.join();
      var lab = function (x) { return x >= 100 ? 'QR ' + x / 100 : coinLabel(x, dec); };
      var steps = [];
      steps.push(ordered ? { text: notes.length ? 'Notes first, then the coins.' : 'Start with the greatest coin.', change: srt.map(lab).join(', '), say: 'They are in order, greatest first.' } :
        { text: 'Find the greatest first. Put them in order.', change: srt.map(lab).join(', '), say: notes.length ? 'Notes first, then the coins from the greatest.' : 'Start with the greatest coin.' });
      if (notes.length) {
        var run = [], acc = 0; notes.forEach(function (x) { acc += x / 100; run.push(acc); });
        steps.push({ text: 'Count the riyals.', change: notes.length > 1 ? notes.map(function (x) { return 'QR ' + x / 100; }).join(' + ') + ' = QR ' + ns / 100 : 'QR ' + ns / 100, say: 'Count on: ' + run.join(', ') + ' riyals.' });
      }
      if (coins.length) {
        var run2 = [], acc2 = 0; coins.forEach(function (x) { acc2 += x; run2.push(acc2); });
        steps.push({ text: 'Count on the dirhams.', change: run2.join(', ') + ' dh', say: 'Count on: ' + run2.join(', ') + ' dirhams.' });
      }
      if (notes.length && cs >= 100) steps.push({ text: 'Change 100 dh for QR 1.', change: cs + ' dh = QR 1 and ' + (cs - 100) + ' dh', say: '100 dirhams make 1 riyal.' });
      var ans = money(tot, kind);
      steps.push({ text: v.af === 'abc' ? 'Circle the amount.' : 'Write the amount.', change: ans, say: 'The total is ' + money(tot, kind === 'dhs' ? 'dh' : kind === 'qrdh' || kind === 'dec' ? 'qrdhw' : kind) + '.' });
      // the real mistakes: a note counted as its number of dirhams, a coin forgotten, the coins counted (not their values)
      var M = [];
      if (notes.length && coins.length) { var nv = notes[notes.length - 1]; M.push([money(tot - nv + nv / 100, kind), 'counted the QR ' + nv / 100 + ' note as ' + nv / 100 + ' dh']); }
      if (coins.length) { var fc = coins[coins.length - 1]; M.push([money(tot - fc, kind), 'forgot the ' + coinLabel(fc, dec) + ' coin']); }
      if (coins.length > 1) M.push([money(ns + coins.length, kind), 'counted the coins, not their values']);
      if (!coins.length) { M.push([money(notes.length * 100, kind), 'counted the notes, not their values']); M.push([money(tot - notes[notes.length - 1], kind), 'forgot the QR ' + notes[notes.length - 1] / 100 + ' note']); }
      if (coins.length) M.push([money(tot - coins[0], kind), 'forgot the ' + coinLabel(coins[0], dec) + ' coin']);
      M = M.filter(function (w) { return w[0] && w[0] !== ans && !/^QR 0\./.test(w[0]); });
      var list = vals.map(lab).join(', ');
      var core = { picture: v.words ? '' : moneyPic(vals, dec), steps: steps.slice(-6), meta: { total: tot, notes: notes.length, coins: coins.length } };
      var ask = v.words ? v.ask + ' ' + list : v.ask;
      if (v.af === 'abc') {
        core.prompt = ask; core.ans = [ans]; core.choices = choicesOf(tot * 7 + vals.length, ans, M);
      } else if (v.af === 'line') {
        var acc3 = moneyWays(tot, kind, P && P.grade);
        core.prompt = v.words ? v.ask + ' ' + list + '. Write it.' : writeIt(v.ask); core.ans = [acc3[0]]; core.line = acc3;
      } else {
        var Q = Math.floor(tot / 100), d = tot % 100;
        core.prompt = ask;
        if (kind === 'dh' || kind === 'dhs') { core.frame = '[] ' + (kind === 'dh' ? 'dirhams' : 'dh'); core.ans = [fmt(tot)]; }
        else if (kind === 'riyals') { core.frame = '[] riyals'; core.ans = [String(Q)]; }
        else if (kind === 'qrdhw') { core.frame = '[] riyals and [] dirhams'; core.ans = [String(Q), String(d)]; }
        else if (kind === 'dec') { core.frame = 'QR []'; core.ans = [Q + '.' + two0(d)]; }
        else { core.frame = 'QR [] and [] dh'; core.ans = [String(Q), String(d)]; }
        core.leak = 'joined'; core.meta.answerText = ans;
      }
      core.mistake = M.length ? M[0][0] + ' = ' + M[0][1] + '.' : '';
      return core;
    }
  };

  // ================================================================ 3. match the clocks: a digital card and the house clock
  // Tim, 12 Dec: "MATCH THE CLOCKS: choose, write, draw" (mockup l4b-digital-mockup.png, row B). For the lesson problems
  // with a digital card: "Draw the hands. Show 4:30." and "Circle all the clocks that show 6:35."
  //   Easier  the digital card and 3 house clocks, 2 by 2 so they stay big (no 5-minute ring: 3 rings would print under
  //           11 px on a card; the choices are the help): circle the clock, A, B or C. The
  //           wrong clocks are real mistakes: the hands swapped; the hour hand left on the hour (from :25 on, where it shows);
  //           past and to mixed up; on a 24-hour card, 10 taken away, not 12
  //   Same    the house clock: write the time in digital boxes "[]:[]" (24-hour: the lesson's sun or moon tile beside it)
  //   Harder  the digital card and a blank house clock: draw the hands, as the lesson does. The key is the right clock
  //           (meta.keyPicture: the hour hand moved on for the minutes), checked by the teacher (meta.check 'teacher':
  //           no boxes, nothing the app can mark)
  // params.look: the lesson's own card (g1: dark card, green digits | plain: light gray card | dframe: dark frame, pale
  // screen | light: light frame, dark screen, green digits); params.h24: a 24-hour card (G3), with its sun or moon tile;
  // params.draw: the lesson's own draw words, {t} for the time ("Draw the hands. Show {t}.", "Draw the hands to show {t}.")
  var CARDS = {
    g1: { w: 178, h: 82, b: '<rect x="4" y="4" width="170" height="74" rx="16" fill="#26313d" stroke="#222" stroke-width="3"/>', x: 89, y: 56.8, fs: 44, font: 'Andika, monospace', fill: '#7CFC9A' },
    plain: { w: 178, h: 86, b: '<rect x="4" y="4" width="170" height="78" rx="12" fill="#f4f4f4" stroke="#222" stroke-width="3"/>', x: 89, y: 59.56, fs: 46, font: 'Andika, sans-serif', fill: '#111' },
    dframe: { w: 228, h: 118, b: '<rect x="4" y="4" width="220" height="110" rx="18" fill="#3b4a5a" stroke="#222" stroke-width="3"/><rect x="19.4" y="19.4" width="189.2" height="79.2" rx="8" fill="#eef7e8"/>', x: 114, y: 79.2, fs: 56, font: 'Andika, sans-serif', fill: '#111' },
    light: { w: 258, h: 112, b: '<rect x="4" y="4" width="250" height="104" rx="16" fill="#e7ebef" stroke="#222" stroke-width="3"/><rect x="18" y="18" width="222" height="76" rx="8" fill="#1f2d3a"/>', x: 129, y: 74.7, fs: 52, font: 'Andika, sans-serif', fill: '#9ef0a0' }
  };
  var LOOKS = { G1: 'g1', G2: 'dframe', G3: 'light' };
  // the lessons' sky tile (defs/_yb47.py: a sun on blue for the day, a moon on dark blue for the evening and night)
  function skyTile(day, x, y, s) {
    var cx = x + s / 2, cy = y + s / 2, b = '<g data-sky="' + (day ? 'day' : 'night') + '">';
    if (day) {
      var r = s * 0.22;
      b += '<rect x="' + x + '" y="' + y + '" width="' + s + '" height="' + s + '" rx="12" fill="#bfe2fb" stroke="#222" stroke-width="2"/>';
      for (var i = 0; i < 8; i++) {
        var a = i * Math.PI / 4;
        b += '<line x1="' + (cx + (r + 6) * Math.cos(a)).toFixed(1) + '" y1="' + (cy + (r + 6) * Math.sin(a)).toFixed(1) + '" x2="' + (cx + (r + 16) * Math.cos(a)).toFixed(1) + '" y2="' + (cy + (r + 16) * Math.sin(a)).toFixed(1) + '" stroke="#e0a000" stroke-width="4" stroke-linecap="round"/>';
      }
      b += '<circle cx="' + cx + '" cy="' + cy + '" r="' + r.toFixed(1) + '" fill="#f6c700" stroke="#c99400" stroke-width="2"/>';
    } else {
      var rm = s * 0.25;
      b += '<rect x="' + x + '" y="' + y + '" width="' + s + '" height="' + s + '" rx="12" fill="#1f3a5f" stroke="#222" stroke-width="2"/>' +
        '<circle cx="' + cx + '" cy="' + cy + '" r="' + rm.toFixed(1) + '" fill="#f4e9a8"/><circle cx="' + (cx + rm * 0.45).toFixed(1) + '" cy="' + (cy - rm * 0.2).toFixed(1) + '" r="' + (rm * 0.9).toFixed(1) + '" fill="#1f3a5f"/>';
    }
    return b + '</g>';
  }
  // the digital card, drawn as the lesson draws it; a 24-hour card has its sky tile on the left -> { svg body, w, h }
  function card(look, txt, sky) {
    var c = CARDS[look] || CARDS.light, dx = sky ? 100 : 0, b = '';
    if (sky) b += skyTile(sky === 'day', 4, 4, c.h - 8);
    b += '<g transform="translate(' + dx + ',0)">' + c.b + '<text x="' + c.x + '" y="' + c.y + '" font-family="' + c.font + '" font-size="' + c.fs +
      '" font-weight="700" fill="' + c.fill + '" text-anchor="middle" data-digital="1">' + txt + '</text></g>';
    return { b: '<g data-part="card">' + b + '</g>', w: c.w + dx, h: c.h };
  }
  function nest(svg, x, y, w, h) {
    var vb = /viewBox="([^"]+)"/.exec(svg)[1];
    return '<svg x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" viewBox="' + vb + '">' + svg.slice(svg.indexOf('>') + 1, svg.lastIndexOf('</svg>')) + '</svg>';
  }
  function wrap(w, h, body) {
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + w + ' ' + h + '" width="' + w + '" height="' + h + '" role="img" aria-label="clocks to match">' + body + '</svg>';
  }
  // a house clock whose hands sit at the angles given (hour angle ha, minute m): a wrong clock may leave the hour hand on
  // the hour, which the house clock (the hour hand always moves on with the minutes) cannot draw by itself
  function handsAt(ha, m) {
    var s = clockLib().clockSVG(1, m, { size: 200, label: 'a clock', hourHand: false });
    var a = (ha - 90) * Math.PI / 180, x = 100 + 40 * Math.cos(a), y = 100 + 40 * Math.sin(a);
    var hl = '<line x1="100" y1="100" x2="' + x.toFixed(2) + '" y2="' + y.toFixed(2) + '" stroke="#1565C0" stroke-width="11" stroke-linecap="round"/>';
    var at = s.indexOf('<circle cx="100" cy="100" r="6.5"');
    return s.slice(0, at) + hl + s.slice(at);
  }
  function hourWhere(h, m) {
    var nx = NEXT(h);
    return m === 0 ? 'on ' + h : m <= 15 ? 'just past ' + h : m < 30 ? 'between ' + h + ' and ' + nx + ', nearer ' + h :
      m === 30 ? 'halfway between ' + h + ' and ' + nx : m <= 40 ? 'just past halfway from ' + h + ' to ' + nx : 'nearly at ' + nx;
  }
  // the wrong clocks (Easier): kind -> { h, m, ha (the hour hand's angle), why }
  function wrongClock(kind, v) {
    var h = v.h, m = v.m, nx = NEXT(h), hh, mm;
    if (kind === 'swap') { hh = m / 5 || 12; mm = (h * 5) % 60; return { h: hh, m: mm, ha: (hh % 12) * 30 + mm / 2, why: 'the hands swapped: the hour hand on ' + (m / 5 || 12) + ', the minute hand on ' + h }; }
    if (kind === 'onhour') return { h: h, m: m, ha: (h % 12) * 30, why: 'the hour hand left on ' + h + ' (at ' + v.txt + ' it has moved on: ' + hourWhere(h, m) + ')' };
    if (kind === 'pastto') {
      if (m < 30) { hh = h === 1 ? 12 : h - 1; mm = 60 - m; return { h: hh, m: mm, ha: (hh % 12) * 30 + mm / 2, why: m + ' minutes to ' + h + ', not ' + m + ' minutes past ' + h + ': past and to mixed up' }; }
      mm = 60 - m; return { h: nx, m: mm, ha: (nx % 12) * 30 + mm / 2, why: (60 - m) + ' minutes past ' + nx + ', not ' + (60 - m) + ' minutes to ' + nx + ': past and to mixed up' };
    }
    // minus10: a 24-hour card read by taking away 10, not 12 (19:50 as 9:50)
    hh = (v.H - 10) % 12 || 12;
    return { h: hh, m: m, ha: (hh % 12) * 30 + m / 2, why: (v.H - 10) + ':' + two0(m) + ': took away 10, not 12' };
  }
  function seconds(kinds, v) {
    var out = [];
    if (v.h24) out.push('minus10');
    if (v.m >= 25) out.push('onhour');
    if (v.m !== 30) out.push('pastto');
    return out.filter(function (k) { return kinds.indexOf(k) < 0; });
  }
  var MATCH_SIZES = [{ s: 0, ms: [30] }, { s: 1, ms: [15, 45] }, { s: 2, ms: [5, 10, 20, 25, 35, 40, 50, 55] }];
  var PARTN = function (H) { return H < 12 ? 'morning' : H < 17 ? 'afternoon' : H < 21 ? 'evening' : 'night'; };
  D.clock_match = {
    label: 'Match the clocks: a digital card and the house clock', grades: ['G1', 'G2', 'G3'], formLadder: true,
    defaults: { G1: 1, G2: 7, G3: 7 },
    demo: [
      { label: "G1 O'clock and half past, I Do 2: Draw the hands. Show 4:30.", params: { grade: 'G1', look: 'g1', s: 0, af: 'box', draw: 'Draw the hands. Show {t}.', tier: 1 },
        values: { h: 4, H: 4, m: 30, h24: false, look: 'g1', af: 'draw', draw: 'Draw the hands. Show {t}.', wrong: ['swap', 'onhour'], order: [0, 1, 2] }, src: 'G1_Oclock_and_half_past ido 2 (4:30)' },
      { label: 'G2 Tell the time to 5 minutes, We Do 2: Draw the hands. Show 10:40.', params: { grade: 'G2', look: 'plain', s: 2, af: 'box', draw: 'Draw the hands. Show {t}.', tier: 7 },
        values: { h: 10, H: 10, m: 40, h24: false, look: 'plain', af: 'draw', draw: 'Draw the hands. Show {t}.', wrong: ['swap', 'pastto'], order: [0, 1, 2] }, src: 'G2_Tell_the_time_to_5_minutes wedo 2 (10:40)' },
      { label: 'G2 Read time on a digital clock, You Do 6: Draw the hands. Show the time.', params: { grade: 'G2', look: 'dframe', s: 2, af: 'box', draw: 'Draw the hands. Show the time.', tier: 7 },
        values: { h: 4, H: 4, m: 25, h24: false, look: 'dframe', af: 'draw', draw: 'Draw the hands. Show the time.', wrong: ['swap', 'onhour'], order: [0, 1, 2] }, src: 'G2_Read_time_on_a_digital_clock youdo 6 (4:25)' },
      { label: 'G2 Read time on a digital clock, You Do 7: Circle all the clocks that show 6:35.', params: { grade: 'G2', look: 'dframe', s: 2, af: 'box', tier: 7 },
        values: { h: 6, H: 6, m: 35, h24: false, look: 'dframe', af: 'abc', draw: '', wrong: ['swap', 'pastto'], order: [1, 0, 2] }, src: 'G2_Read_time_on_a_digital_clock youdo 7 (6:35; the lesson has 2 right of 4)' },
      { label: 'G3 Convert from the 24-hour clock, We Do 3: Draw the hands to show 19:50.', params: { grade: 'G3', look: 'light', h24: true, s: 2, af: 'box', draw: 'Draw the hands to show {t}.', tier: 7 },
        values: { h: 7, H: 19, m: 50, h24: true, look: 'light', af: 'draw', draw: 'Draw the hands to show {t}.', wrong: ['swap', 'minus10'], order: [0, 1, 2] }, src: 'G3_Convert_from_the_24_hour_clock wedo 3 (19:50)' }
    ],
    tiers: function () { return forms(MATCH_SIZES).map(function (t) { return Object.assign({}, t, { af: t.af === 'line' ? 'draw' : t.af }); }); },
    defaultTier: function (P, list) { return ownTier(P, list); },
    pick: function (r, t, P) {
      var h24 = !!P.h24 && P.grade !== 'G1' && P.grade !== 'G2', look = CARDS[P.look] ? P.look : LOOKS[P.grade] || 'light';
      var draw = typeof P.draw === 'string' && /^Draw the hands\b/.test(P.draw) && P.draw.length < 60 && !/\d|[<>]/.test(P.draw) ? P.draw : '';
      for (var i = 0; i < 300; i++) {
        var m = pick(r, t.ms), H = h24 ? ri(r, 13, 22) : ri(r, 1, 12), h = H % 12 || 12;
        if ((h * 5) % 60 === m) continue;                        // the hands swapped would be the same clock
        var v = { h: h, H: H, m: m, h24: h24, look: look, af: t.af, draw: draw, txt: h24 ? two0(H) + ':' + two0(m) : h + ':' + two0(m) };
        var sec = seconds(['swap'], v), wrong = ['swap', pick(r, sec)];
        // the 3 clocks must look different: no two with both hands within 10 degrees
        var right = { ha: (h % 12) * 30 + m / 2, m: m }, all = [right].concat(wrong.map(function (k) { return wrongClock(k, v); })), ok = true;
        for (var a = 0; a < 3; a++) for (var b = a + 1; b < 3; b++) {
          var dh = Math.abs(((all[a].ha - all[b].ha) % 360 + 540) % 360 - 180), dm = Math.abs(((all[a].m - all[b].m) * 6 % 360 + 540) % 360 - 180);
          if (dh < 10 && dm < 10) ok = false;
        }
        if (!ok) continue;
        return { h: h, H: H, m: m, h24: h24, look: look, af: t.af, draw: draw, wrong: wrong, order: shuffle(r, [0, 1, 2]) };
      }
      throw new Error('clock_match');
    },
    build: function (v) {
      var h = v.h, m = v.m, H = v.H, af = v.af, h24 = v.h24, txt = h24 ? two0(H) + ':' + two0(m) : h + ':' + two0(m);
      var w = Object.assign({}, v, { txt: txt }), under = m === 0 ? 12 : m / 5, where = hourWhere(h, m), part = PARTN(H);
      var sky = h24 ? (part === 'morning' || part === 'afternoon' ? 'day' : 'night') : '';
      var read = h24 ? { text: 'Change the 24-hour time.', change: txt + ' is ' + h + ':' + two0(m) + (H >= 12 ? ' p.m.' : ' a.m.'), say: H + ' take away 12 is ' + h + '. It is ' + h + ':' + two0(m) + ' in the ' + (part === 'night' ? 'evening' : part) + '.' } :
        { text: 'Read the digital clock.', change: txt, say: txt + ' is ' + (m === 30 ? 'half past ' + h : m + ' minutes past ' + h) + '.' };
      var minS = { text: 'The long red hand shows the minutes.', change: 'minute hand on ' + under, say: m + ' minutes: count in 5s from 12 to ' + under + '.' };
      var hrS = { text: 'The short blue hand shows the hour.', change: 'hour hand ' + where, say: 'The hour hand moves on with the minutes.' };
      var keyText = txt + (h24 ? ' (' + h + ':' + two0(m) + ' p.m.)' : '') + ': minute hand on ' + under + '; hour hand ' + where;
      var core = { meta: { h: h, m: m, H: H, look: v.look } };
      if (af === 'abc') {
        // on a card: 2 by 2, so the clocks stay big on a narrow card: the digital card, clock A / clocks B and C (their
        // letters under them). On paper (meta.paperPicture, xpsheet.js): a half-page box, the digital card centered on top,
        // then the SAME 3 clocks in ONE row, the same size, each with its big letter under it; the child circles the clock,
        // and the paper key (meta.paperKeyPicture) loops the right one in red
        var faces = [{ s: clockLib().clockSVG(h, m, { size: 200, label: 'a clock' }), why: '' }].concat(v.wrong.map(function (k) {
          var c = wrongClock(k, w);
          return { s: handsAt(c.ha, c.m), why: c.why };
        }));
        var cd = card(v.look, txt, sky), cw = 230, chh = Math.round(cw * cd.h / cd.w), body = '';
        body += '<svg x="5" y="' + Math.round(115 - chh / 2) + '" width="' + cw + '" height="' + chh + '" viewBox="0 0 ' + cd.w + ' ' + cd.h + '">' + cd.b + '</svg>';
        var ph = 92, pw = Math.round(ph * cd.w / cd.h), W = 720, CY = ph + 14, CS = 220, PH = CY + CS + 48;
        var pbody = '<svg x="' + Math.round((W - pw) / 2) + '" y="0" width="' + pw + '" height="' + ph + '" viewBox="0 0 ' + cd.w + ' ' + cd.h + '">' + cd.b + '</svg>';
        var letter = function (L, cx, y, fs) { return '<text x="' + cx + '" y="' + y + '" text-anchor="middle" font-family="Andika, Lexend, Arial, sans-serif" font-weight="700" font-size="' + fs + '">' + L + '</text>'; };
        var items = [], why = [], right = -1;
        v.order.forEach(function (fi, i) {
          var L = 'ABC'[i], x = i === 1 ? 10 : 260, y = i === 0 ? 0 : 270, px = 10 + i * (CS + 20);
          body += '<g data-part="clock' + L + '">' + nest(faces[fi].s, x, y, 220, 220) + '</g>' + letter(L, x + 110, y + 252, 30);
          pbody += '<g data-part="clock' + L + '">' + nest(faces[fi].s, px, CY, CS, CS) + '</g>' + letter(L, px + CS / 2, CY + CS + 36, 34);
          items.push(L); why.push(faces[fi].why);
          if (fi === 0) right = i;
        });
        core.picture = wrap(490, 530, body);
        core.meta.paperPicture = wrap(W, PH, pbody);
        core.meta.paperKeyPicture = wrap(W, PH, pbody + '<ellipse data-key="1" cx="' + (10 + right * (CS + 20) + CS / 2) + '" cy="' + (CY + 131) +
          '" rx="116" ry="132" fill="none" stroke="#c62828" stroke-width="6"/>');
        core.prompt = 'Circle the clock that shows ' + txt + '.';
        core.choices = { style: 'circle', items: items, right: right, why: why };
        core.ans = [items[right]];
        core.steps = [read, minS, hrS, { text: 'Circle the clock.', change: items[right], say: 'Clock ' + items[right] + ' shows ' + txt + '.' }];
        core.mistake = '';
        return core;
      }
      if (af === 'box') {
        var cs = clockPic(h, m, false), b2 = nest(cs, 0, 0, 230, 230), W2 = 230;
        if (h24) { b2 += skyTile(sky === 'day', 258, 56, 118); W2 = 380; }
        core.picture = wrap(W2, 230, b2);
        core.prompt = h24 ? 'It is ' + part + '. Write the time on the 24-hour clock.' : 'Write the time on the digital clock.';
        core.frame = '[]:[]'; core.join = ':'; core.leak = 'joined';
        core.ans = [h24 ? two0(H) : String(h), two0(m)];
        core.meta.answerText = txt;
        var steps = [Object.assign({}, hrS, { text: 'Look at the short blue hand.', say: 'The hour hand is ' + where + '. The hour is ' + h + '.' }),
          Object.assign({}, minS, { text: 'Count the red hand in 5s from 12.' })];
        if (h24) steps.push({ text: 'It is ' + part + ': add 12 to the hour.', change: h + ' + 12 = ' + H, say: 'After noon the hours go on: 13, 14, 15 ...' });
        steps.push({ text: 'Write the time.', change: txt, say: 'It is ' + txt + '.' });
        core.steps = steps;
        var M = h24 ? h + ':' + two0(m) + ' = did not add 12' : (m / 5 || 12) + ':' + two0((h * 5) % 60) + ' = read the hands the wrong way around';
        core.mistake = M + '.';
        return core;
      }
      // draw: the lesson's own card beside a blank house clock; the key is the right clock
      // the card above the blank clock (as G1 and G2 lay it out), so the face to draw on stays big on a card
      var cd2 = card(v.look, txt, sky), cw2 = sky ? 300 : 220, ch2 = Math.round(cw2 * cd2.h / cd2.w), W3 = 300, Y = ch2 + 14;
      var cardB = '<svg x="' + (W3 - cw2) / 2 + '" y="0" width="' + cw2 + '" height="' + ch2 + '" viewBox="0 0 ' + cd2.w + ' ' + cd2.h + '">' + cd2.b + '</svg>';
      var blank = clockLib().clockSVG(h, m, { size: 200, label: 'a clock', hands: false }), full = clockPic(h, m, false);
      core.picture = wrap(W3, Y + 250, cardB + '<g data-part="face">' + nest(blank, 25, Y, 250, 250) + '</g>');
      core.meta.keyPicture = wrap(W3, Y + 250, cardB + '<g data-part="face">' + nest(full, 25, Y, 250, 250) + '</g>');
      core.meta.check = 'teacher';                 // a drawing: the teacher checks it against the key clock
      core.meta.answerText = keyText;
      core.prompt = v.draw ? v.draw.replace('{t}', txt) : 'Draw the hands. Show the time.';
      core.ans = [];
      core.steps = [read, { text: 'Draw the long red hand.', change: 'minute hand on ' + under, say: m + ' minutes: the long hand points to ' + under + '.' },
        { text: 'Draw the short blue hand.', change: 'hour hand ' + where, say: m ? 'The hour hand has moved on with the minutes.' : 'The hour hand points to ' + h + '.' },
        { text: 'Check the clock.', change: keyText, say: 'The clock shows ' + txt + '.' }];
      core.mistake = m >= 20 ? 'Hour hand drawn on ' + h + ': at ' + txt + ' it is ' + where + '.' : 'Hands swapped: the long red hand shows the minutes.';
      return core;
    }
  };

  // ================================================================ 4. circle the time: a digital card and time words
  // Tim, 13 Dec (mockup l4c-circletime-mockup.png, survey.md group 2). The lessons' own digital card (CARDS above: G2
  // _yb46.dclock 'dframe', G3 and the a.m. / p.m. lesson _yb47.dclock 'light'). G2 times are 12-hour, no a.m. / p.m.
  //   time_words    card -> words ("Circle the time the digital clock shows."). Easier: circle 1 of 3 word times (wrong:
  //                 hours and minutes swapped, "to" for "past"); Same: write the card's time in boxes with printed
  //                 words ("[] minutes past []", mixed with "to" and "quarter" as the lessons do); Harder MIXES (by the
  //                 version code): A writes the time in words on a line (the key lists every right form: minutes past,
  //                 minutes to, quarter, numbers as words, the spelling slips "quater", "minuts"), B goes the other way:
  //                 "The time is 15 minutes to 9. Write the digital time." (key 8:45 or 8.45), under an empty card
  //   time_digital  words -> digital ("Circle the digital time for 20 minutes to 3."). Easier: circle 1 of 3 small cards
  //                 (wrong: "to" read as "past", the hour not taken back); Same: an empty card and "[]:[]" boxes;
  //                 Harder: in the morning / afternoon / evening, on a line (key 6:45 p.m., 6:45 pm, 18:45).
  //                 params.part: the lesson's words have "in the evening" (Same prints the a.m. or p.m.)
  //   time_ampm     a.m. or p.m. for a card ("Circle a.m. or p.m.", "School starts in the morning. Write a.m. or p.m.").
  //                 Easier: the card and the lesson's sun or moon tile, a clue with the time of day, circle a.m. or p.m.;
  //                 Same: the clue, no tile, "7:30 a.m. p.m." to circle (the answer is a word, so no number boxes);
  //                 Harder: only the job ("Ali eats breakfast."), write the time with a.m. or p.m. (key 7:30 a.m., 7:30 am)
  // params.look: the lesson's card (dframe | light ...). Every picture is labelled "a digital clock" (the same model at
  // every level). Solvers: clockmoney_test.js reads the card's own digits and the words, never the engine's values.
  var NUMW = ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen',
    'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
  var TENW = ['', '', 'twenty', 'thirty', 'forty', 'fifty'];
  function numWord(n) { return n < 20 ? NUMW[n] : TENW[Math.floor(n / 10)] + (n % 10 ? '-' + NUMW[n % 10] : ''); }
  function lookOf(P, dflt) { return CARDS[P.look] ? P.look : dflt || LOOKS[P.grade] || 'light'; }
  // one card (txt '' = an empty screen), with the lesson's sky tile on the left when sky is 'day' or 'night'
  function cardPic(look, txt, sky, width) {
    var cd = card(look, txt, sky), w = width || (sky ? 340 : 260), h = Math.round(w * cd.h / cd.w);
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + cd.w + ' ' + cd.h + '" width="' + w + '" height="' + h + '" role="img" aria-label="a digital clock">' + cd.b + '</svg>';
  }
  // 3 small cards in a row, a letter under each (row 2 Easier)
  function threeCards(look, txts) {
    var c = CARDS[look] || CARDS.light, cw = 150, ch = Math.round(cw * c.h / c.w), gap = 18, body = '';
    txts.forEach(function (t, i) {
      var x = 4 + i * (cw + gap), cd = card(look, t, '');
      body += '<g data-part="card' + 'ABC'[i] + '"><svg x="' + x + '" y="4" width="' + cw + '" height="' + ch + '" viewBox="0 0 ' + cd.w + ' ' + cd.h + '">' + cd.b + '</svg></g>' +
        '<text x="' + (x + cw / 2) + '" y="' + (ch + 38) + '" text-anchor="middle" font-family="Andika, Lexend, Arial, sans-serif" font-weight="700" font-size="26">' + 'ABC'[i] + '</text>';
    });
    var W = 8 + 3 * cw + 2 * gap, Hh = ch + 48;
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + W + ' ' + Hh + '" width="' + W + '" height="' + Hh + '" role="img" aria-label="a digital clock">' + body + '</svg>';
  }
  // a time in words: wk past | to | qpast | qto | half
  function timeWords(h, m, wk) {
    var nx = NEXT(h);
    if (wk === 'qpast') return 'quarter past ' + h;
    if (wk === 'qto') return 'quarter to ' + nx;
    if (wk === 'half') return 'half past ' + h;
    if (wk === 'to') return (60 - m) + ' minutes to ' + nx;
    return m + ' minutes past ' + h;
  }
  // every right way to write a card's time in words (time_words Harder A): figures, number words, simple spelling slips
  function wordWays(h, m) {
    var nx = NEXT(h), w = [];
    if (m <= 30) {
      w.push(m + ' minutes past ' + h);
      if (m === 15) w.push('quarter past ' + h, 'a quarter past ' + h);
      if (m === 30) w.push('half past ' + h);
      w.push(m + ' past ' + h, numWord(m) + ' minutes past ' + numWord(h));
      if (m === 15) w.push('quarter past ' + numWord(h), 'quater past ' + h);
      if (m === 30) w.push('half past ' + numWord(h));
      w.push(m + ' minuts past ' + h);
    } else {
      w.push(m + ' minutes past ' + h, (60 - m) + ' minutes to ' + nx);
      if (m === 45) w.push('quarter to ' + nx, 'a quarter to ' + nx);
      w.push((60 - m) + ' to ' + nx, numWord(m) + ' minutes past ' + numWord(h), numWord(60 - m) + ' minutes to ' + numWord(nx));
      if (m === 45) w.push('quarter to ' + numWord(nx), 'quater to ' + nx);
      w.push((60 - m) + ' minuts to ' + nx);
    }
    return w;
  }
  var FIVES = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55];
  var readHour = function (h) { return { text: 'Read the hour: the number before the colon.', change: 'hour ' + h, say: 'The hour is ' + h + '.' }; };
  var readMin = function (h, m) { return { text: 'Read the minutes: the number after the colon.', change: m + ' minutes', say: 'It is ' + m + ' minutes past ' + h + '.' }; };

  D.time_words = {
    label: 'Circle the time the digital clock shows', grades: ['G2', 'G3'], formLadder: true,
    defaults: { G2: 1, G3: 1 },
    demo: [
      { label: 'G2 Read time on a digital clock, You Do 3: Circle the time the digital clock shows.', params: { grade: 'G2', look: 'dframe', s: 0, af: 'box', tier: 1 },
        values: { h: 9, m: 15, look: 'dframe', af: 'abc', fr: 'past', hv: 'A', wk: 'past', order: [0, 1, 2], lesson: ['15 minutes past 9', '9 minutes past 15', '15 minutes to 9'] }, src: 'G2_Read_time_on_a_digital_clock youdo 3 (9:15)' }
    ],
    tiers: function () { return forms([{ s: 0 }]); },
    defaultTier: function (P, list) { return ownTier(P, list); },
    pick: function (r, t, P) {
      var look = lookOf(P);
      for (var i = 0; i < 200; i++) {
        var h = ri(r, 1, 12), m, fr = 'past', hv = 'A', wk = 'past';
        if (t.af === 'abc') { m = pick(r, [5, 10, 15, 20, 25]); if (h === m) continue; }
        else if (t.af === 'box') {
          m = pick(r, FIVES);
          fr = m < 30 ? (m === 15 && r() < 0.35 ? 'qpast' : 'past') : m === 30 ? 'past' : pick(r, m === 45 ? ['past', 'to', 'qto'] : ['past', 'to']);
        } else {
          hv = r() < 0.5 ? 'A' : 'B';
          if (hv === 'A') m = pick(r, FIVES);
          else { m = pick(r, [35, 40, 45, 50, 55]); wk = m === 45 && r() < 0.5 ? 'qto' : 'to'; }
        }
        return { h: h, m: m, look: look, af: t.af, fr: fr, hv: hv, wk: wk, order: shuffle(r, [0, 1, 2]) };
      }
      throw new Error('time_words');
    },
    build: function (v) {
      var h = v.h, m = v.m, nx = NEXT(h), txt = h + ':' + two0(m), core = { meta: { h: h, m: m, look: v.look } };
      if (v.af === 'abc') {
        var right = m + ' minutes past ' + h, M = [[mins(h) + ' past ' + m, 'swapped the hours and the minutes'], [m + ' minutes to ' + h, 'said "to" for "past"'],
          [m + ' minutes past ' + nx, 'read the next hour']];
        var ch;
        if (v.lesson) {
          // the lesson's own 3 choices, in its order (the Original card)
          ch = { items: v.lesson.slice(), right: v.lesson.indexOf(right), why: v.lesson.map(function (x) { var w = M.filter(function (y) { return y[0] === x; })[0]; return w ? w[1] : ''; }) };
        } else ch = choicesOf(h * 61 + m * 7 + v.order[0], right, M);
        core.picture = cardPic(v.look, txt);
        core.prompt = 'Circle the time the digital clock shows.';
        core.choices = ch; core.ans = [right];
        core.steps = [readHour(h), readMin(h, m), { text: 'Circle the time.', change: right, say: txt + ' is ' + right + '.' }];
        core.mistake = M[0][0] + ' = ' + M[0][1] + '.';
        return core;
      }
      if (v.af === 'box') {
        var fr = v.fr, frame, ans, at;
        if (fr === 'to') { frame = '[] minutes to []'; ans = [String(60 - m), String(nx)]; at = (60 - m) + ' minutes to ' + nx; }
        else if (fr === 'qpast') { frame = 'quarter past []'; ans = [String(h)]; at = 'quarter past ' + h; }
        else if (fr === 'qto') { frame = 'quarter to []'; ans = [String(nx)]; at = 'quarter to ' + nx; }
        else { frame = '[] minutes past []'; ans = [String(m), String(h)]; at = m + ' minutes past ' + h; }
        var st = [readHour(h), readMin(h, m)];
        if (fr === 'to' || fr === 'qto') st.push({ text: 'Count on to the next hour.', change: '60 − ' + m + ' = ' + (60 - m), say: (60 - m) + ' more minutes make ' + nx + " o'clock." });
        if (fr === 'qpast') st.push({ text: '15 minutes is a quarter of an hour.', change: '15 = quarter', say: '15 minutes past is quarter past.' });
        st.push({ text: 'Write the time.', change: at, say: txt + ' is ' + at + '.' });
        core.picture = cardPic(v.look, txt);
        core.prompt = 'Write the time the digital clock shows.';
        core.frame = frame; core.ans = ans; core.leak = 'joined'; core.meta.answerText = at;
        core.steps = st;
        core.mistake = fr === 'to' || fr === 'qto' ? (60 - m) + ' minutes to ' + h + ' = forgot to go on to the next hour.' : mins(h) + ' past ' + m + ' = swapped the hours and the minutes.';
        return core;
      }
      if (v.hv === 'A') {
        var acc = wordWays(h, m);
        core.picture = cardPic(v.look, txt);
        core.prompt = 'Write the time the digital clock shows in words.';
        core.ans = [acc[0]]; core.line = acc;
        core.steps = [readHour(h), readMin(h, m)].concat(m > 30 ? [{ text: 'Or count on to the next hour.', change: '60 − ' + m + ' = ' + (60 - m), say: 'It is also ' + (60 - m) + ' minutes to ' + nx + '.' }] : [])
          .concat([{ text: 'Write the time in words.', change: acc[0], say: 'Any right way is good: ' + acc[0] + '.' }]);
        core.mistake = m > 30 ? m + ' minutes to ' + nx + ' = mixed up "past" and "to".' : mins(h) + ' past ' + m + ' = swapped the hours and the minutes.';
        return core;
      }
      // B: the other way round, words to the digital time, under an empty card
      var words = timeWords(h, m, v.wk), dg = [txt, h + '.' + two0(m)];
      core.picture = cardPic(v.look, '');
      core.prompt = 'The time is ' + words + '. Write the digital time.';
      core.ans = [dg[0]]; core.line = dg;
      core.steps = [{ text: v.wk === 'qto' ? 'A quarter is 15 minutes.' : '"To" means before the next hour.', change: (60 - m) + ' minutes before ' + nx, say: 'It is not ' + nx + " o'clock yet." },
        { text: 'Find the minutes past.', change: '60 − ' + (60 - m) + ' = ' + m, say: 'It is ' + m + ' minutes past ' + h + '.' },
        { text: 'The hour is one less.', change: nx + ' → ' + h, say: 'The hour is still ' + h + '.' },
        { text: 'Write the digital time.', change: txt, say: words.charAt(0).toUpperCase() + words.slice(1) + ' is ' + txt + '.' }];
      core.mistake = nx + ':' + two0(60 - m) + ' = read "to" as "past".';
      return core;
    }
  };

  var PARTH = { morning: [6, 11], afternoon: [12, 16], evening: [17, 21] };
  D.time_digital = {
    label: 'Circle the digital time for the words', grades: ['G3'], formLadder: true,
    defaults: { G3: 1 },
    demo: [
      { label: 'G3 Analogue and digital times, You Do 4: Circle the digital time for 20 minutes to 3.', params: { grade: 'G3', look: 'light', s: 0, af: 'box', tier: 1 },
        values: { h: 2, m: 40, H: 14, wk: 'to', part: '', af: 'abc', look: 'light', wrong: ['as_past', 'no_back'], order: [0, 1, 2] }, src: 'G3_Convert_between_analogue_and_digital_times youdo 4 (2:40)' },
      { label: 'G3 Analogue and digital times, You Do 5: Write the digital time for quarter past 9 in the evening.', params: { grade: 'G3', look: 'light', s: 0, af: 'box', part: true, tier: 1 },
        values: { h: 9, m: 15, H: 21, wk: 'qpast', part: 'evening', af: 'box', look: 'light', wrong: [], order: [0, 1, 2] }, src: 'G3_Convert_between_analogue_and_digital_times youdo 5 (9:15 p.m.)' }
    ],
    tiers: function () { return forms([{ s: 0 }]); },
    defaultTier: function (P, list) { return ownTier(P, list); },
    pick: function (r, t, P) {
      var look = lookOf(P, 'light');
      for (var i = 0; i < 300; i++) {
        var wk, m;
        if (t.af === 'abc') wk = r() < 0.25 ? 'qto' : 'to';
        else wk = pick(r, ['to', 'to', 'to', 'past', 'qpast', 'qto', 'half']);
        m = wk === 'to' ? pick(r, [35, 40, 50, 55]) : wk === 'qto' ? 45 : wk === 'qpast' ? 15 : wk === 'half' ? 30 : pick(r, [5, 10, 20, 25]);
        var part = t.af === 'line' || (t.af === 'box' && P.part) ? pick(r, ['morning', 'afternoon', 'evening']) : '';
        var H = part ? ri(r, PARTH[part][0], PARTH[part][1]) : ri(r, 1, 12), h = H % 12 || 12;
        if (part && H === 12 && (wk === 'to' || wk === 'qto')) continue;      // "to 1 in the afternoon" is fine, but keep 12 o'clock times plain
        var wrong = [];
        if (t.af === 'abc') {
          wrong = ['as_past', 'no_back'];
        }
        return { h: h, m: m, H: part ? H : h, wk: wk, part: part, af: t.af, look: look, wrong: wrong, order: shuffle(r, [0, 1, 2]) };
      }
      throw new Error('time_digital');
    },
    build: function (v) {
      var h = v.h, m = v.m, nx = NEXT(h), txt = h + ':' + two0(m), words = timeWords(h, m, v.wk), ap = v.H >= 12 ? 'p.m.' : 'a.m.';
      var core = { meta: { h: h, m: m, H: v.H, look: v.look } }, toward = v.wk === 'to' || v.wk === 'qto';
      var st = [];
      if (v.wk === 'qto' || v.wk === 'qpast') st.push({ text: 'A quarter is 15 minutes.', change: 'quarter = 15 minutes', say: 'A quarter of an hour is 15 minutes.' });
      if (v.wk === 'half') st.push({ text: 'Half past is 30 minutes past.', change: 'half = 30 minutes', say: 'Half an hour is 30 minutes.' });
      if (toward) st.push({ text: '"To" means before the next hour.', change: '60 − ' + (60 - m) + ' = ' + m, say: (60 - m) + ' minutes before ' + nx + ' is ' + m + ' minutes past ' + h + '.' },
        { text: 'The hour is one less.', change: nx + ' → ' + h, say: 'It is not ' + nx + " o'clock yet, so the hour is " + h + '.' });
      else st.push({ text: '"Past" means after the hour.', change: 'hour ' + h + ', ' + m + ' minutes', say: 'The hour is ' + h + '. The minutes are ' + m + '.' });
      if (v.part) st.push({ text: 'In the ' + v.part + ': ' + ap, change: ap, say: ap === 'a.m.' ? 'Morning times are a.m.' : 'After 12 noon the times are p.m.' });
      if (v.af === 'abc') {
        var cand = { right: [txt, ''], as_past: [nx + ':' + two0(60 - m), 'read "to" as "past"'], no_back: [nx + ':' + two0(m), 'did not take the hour back'] };
        var list = [cand.right].concat(v.wrong.map(function (k) { return cand[k]; })), items = [], why = [], txts = [], right = -1;
        v.order.forEach(function (fi, i) { txts.push(list[fi][0]); items.push('ABC'[i]); why.push(list[fi][1]); if (fi === 0) right = i; });
        core.picture = threeCards(v.look, txts);
        core.prompt = 'Circle the digital time for ' + words + '.';
        core.choices = { style: 'circle', items: items, right: right, why: why };
        core.ans = [items[right]];
        st.push({ text: 'Circle the card.', change: items[right] + ' (' + txt + ')', say: 'Card ' + items[right] + ' shows ' + txt + '.' });
        core.steps = st;
        core.mistake = '';
        return core;
      }
      var pt = v.part ? ' in the ' + v.part : '';
      core.picture = cardPic(v.look, '');
      if (v.af === 'box') {
        core.prompt = 'Write the digital time for ' + words + pt + '.';
        core.frame = '[]:[]' + (v.part ? ' ' + ap : ''); core.join = ':'; core.leak = 'joined';
        core.ans = [String(h), two0(m)]; core.meta.answerText = txt + (v.part ? ' ' + ap : '');
        st.push({ text: 'Write the digital time.', change: txt, say: words.charAt(0).toUpperCase() + words.slice(1) + ' is ' + txt + '.' });
      } else {
        // the 24-hour time too, for a time after 1 p.m. (18:45); a time without a.m. or p.m. (11:30, 12:45) is not enough
        var acc = [txt + ' ' + ap, txt + ' ' + ap.replace(/\./g, '')].concat(v.H >= 13 ? [two0(v.H) + ':' + two0(m)] : []);
        core.prompt = 'Write the digital time for ' + words + pt + '.';
        core.ans = [acc[0]]; core.line = acc;
        st.push({ text: 'Write the time with ' + ap, change: acc[0], say: words.charAt(0).toUpperCase() + words.slice(1) + pt + ' is ' + acc[0] + '.' });
      }
      core.steps = st.slice(-6);
      core.mistake = toward ? nx + ':' + two0(60 - m) + ' = read "to" as "past"; ' + nx + ':' + two0(m) + ' = did not take the hour back.' : (h === 1 ? 12 : h - 1) + ':' + two0(60 - m) + ' = read "past" as "to".';
      if (v.af === 'line') core.mistake = (txt + ' ' + (ap === 'a.m.' ? 'p.m.' : 'a.m.')) + ' = mixed up a.m. and p.m.; ' + core.mistake;
      return core;
    }
  };

  // the jobs of a day: [the job, the time of day, the hours it can be (24-hour, inclusive), minutes]
  var JOBS = [
    ['School starts', 'morning', 7, 7, [0, 15, 30, 45]], ['Ali eats breakfast', 'morning', 6, 8, FIVES], ['Noor wakes up', 'morning', 6, 7, FIVES],
    ['Sara eats lunch', 'afternoon', 12, 13, [10, 15, 20, 30, 40, 45]], ['School ends', 'afternoon', 13, 14, [0, 15, 30, 45]],
    ['Omar eats dinner', 'evening', 18, 19, FIVES], ['Noor goes to bed', 'evening', 19, 21, [0, 15, 30, 45]]
  ];
  D.time_ampm = {
    label: 'a.m. or p.m. for the digital clock', grades: ['G2', 'G3'], formLadder: true,
    defaults: { G2: 1, G3: 1 },
    demo: [
      { label: 'G2 Use a.m. and p.m., I Do 1: Circle a.m. or p.m.', params: { grade: 'G2', look: 'light', s: 0, af: 'box', tier: 1 },
        values: { h: 7, m: 0, H: 7, job: -1, af: 'abc', look: 'light', tile: true, order: [0, 1] }, src: 'G2_Use_am_and_pm ido 1 (7:00, a.m.)' },
      { label: 'G2 Use a.m. and p.m., You Do 3: School starts in the morning. Write a.m. or p.m.', params: { grade: 'G2', look: 'light', s: 0, af: 'box', tier: 1 },
        values: { h: 7, m: 30, H: 7, job: 0, af: 'box', look: 'light', tile: true, order: [0, 1] }, src: 'G2_Use_am_and_pm youdo 3 (7:30, a.m.)' }
    ],
    tiers: function () { return forms([{ s: 0 }]); },
    defaultTier: function (P, list) { return ownTier(P, list); },
    pick: function (r, t, P) {
      var look = lookOf(P, 'light'), j = ri(r, 0, JOBS.length - 1), J = JOBS[j];
      var H = ri(r, J[2], J[3]), m = pick(r, J[4]);
      if (H === 12 && m === 0) m = 30;
      return { h: H % 12 || 12, m: m, H: H, job: j, af: t.af, look: look, tile: t.af === 'abc', order: [0, 1] };
    },
    build: function (v) {
      var h = v.h, m = v.m, txt = h + ':' + two0(m), ap = v.H >= 12 ? 'p.m.' : 'a.m.', J = JOBS[v.job] || null, sky = v.H < 17 ? 'day' : 'night';
      var part = J ? J[1] : v.H < 12 ? 'morning' : v.H < 17 ? 'afternoon' : 'evening', core = { meta: { h: h, m: m, H: v.H, look: v.look } };
      var noon = ap === 'a.m.' ? { text: 'Before 12 noon is a.m.', change: ap, say: 'The ' + part + ' is before 12 noon, so it is a.m.' } :
        { text: 'After 12 noon is p.m.', change: ap, say: (v.H === 12 ? txt + ' is just after 12 noon' : 'The ' + part + ' is after 12 noon') + ', so it is p.m.' };
      var other = ap === 'a.m.' ? 'p.m.' : 'a.m.', why = 'mixed up a.m. and p.m. (it is the ' + part + ')';
      if (v.af === 'line') {
        var acc = [txt + ' ' + ap, txt + ' ' + ap.replace(/\./g, '')];
        core.picture = cardPic(v.look, txt);
        core.prompt = J[0] + '. Write the time with a.m. or p.m.';
        core.ans = [acc[0]]; core.line = acc;
        core.steps = [{ text: 'When in the day is it?', change: 'in the ' + part, say: J[0] + ' in the ' + part + '.' }, noon,
          { text: 'Write the time and ' + ap, change: acc[0], say: 'It is ' + acc[0] + '.' }];
        core.mistake = txt + ' ' + other + ' = ' + why + '.';
        return core;
      }
      var clue = J ? J[0] + ' in the ' + part + '. ' : '';
      core.picture = v.af === 'abc' && v.tile ? cardPic(v.look, txt, sky) : cardPic(v.look, txt);
      core.prompt = clue + 'Circle a.m. or p.m.';
      core.choices = { style: 'circle', items: ['a.m.', 'p.m.'], right: ap === 'a.m.' ? 0 : 1, why: ap === 'a.m.' ? ['', why] : [why, ''] };
      if (v.af === 'box') { core.choices.pre = txt; core.choices.post = ''; }
      core.ans = [ap];
      var first = v.af === 'abc' && v.tile ? { text: sky === 'day' ? 'Look at the sky: the sun is up.' : 'Look at the sky: the moon is out.', change: sky === 'day' ? 'sun' : 'moon', say: J ? 'It is the ' + part + '.' : 'The sun is up at ' + txt + ': it is the morning.' } :
        { text: 'Read the clue: in the ' + part + '.', change: part, say: J[0] + ' in the ' + part + '.' };
      core.steps = [first, noon, { text: 'Circle ' + ap, change: ap, say: 'It is ' + txt + ' ' + ap + '.' }];
      core.mistake = other + ' = ' + why + '.';
      return core;
    }
  };

  Object.keys(D).forEach(function (k) { Regen.register(k, D[k]); });
  Regen.moneyPic = moneyPic;   // money2.js draws the same coins and notes
})(typeof window !== 'undefined' ? window : this);
