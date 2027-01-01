/* Measurement, round 2: time.
 *
 *   ms_tclock  read the house clock: o'clock, half past, quarter past and to, minutes past and to (write, choose the clock, choose the words, True or False)
 *   ms_tdur    start time, end time and how long: find the one that is missing (words, digital clocks, clocks or a time line)
 *   ms_tcmp    compare how long 2 things take
 *   ms_day     days of the week and months of the year: the one after, before, tomorrow, yesterday, missing
 *   ms_part    half an hour, a quarter of an hour, three quarters of an hour in minutes
 *   ms_t24     12-hour and 24-hour times: choose, True or False
 * Hours come first, then minutes (Ana, 30 Dec 2026). A jump over the hour stops at the o'clock.
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  var ms = (root && root.RegenMs) || (typeof require !== 'undefined' ? require('./ms_kit.js') : null);
  if (!Regen || !ms) throw new Error('time2.js: load regen.js and ms_kit.js first');
  var ri = ms.ri, pick = ms.pick, st = ms.st, AB = 'ABCD', B = ' font-weight="700"', CIR = 'circle';
  function clock(x, y, s, h, m, name) {
    var C = (root && root.AwsajClock) || (typeof require !== 'undefined' ? require('../../paper/clock.js') : null), v = C.clockSVG(h, m, { size: 200, label: 'a clock' });
    v = v.slice(v.indexOf('>') + 1, v.lastIndexOf('</svg>')).replace(/<text /g, '<text data-scale="1" ');
    return ms.part(name || 'clock', '<g transform="translate(' + x + ' ' + y + ') scale(' + s / 200 + ')">' + v + '</g>');
  }
  function p2(n) { return (n < 10 ? '0' : '') + n; }
  function nx(h) { return h % 12 + 1; }
  function dig(t) { t = (t + 720) % 720; return (Math.floor(t / 60) || 12) + ':' + p2(t % 60); }
  function mins(n) { return n + (n === 1 ? ' minute' : ' minutes'); }
  function words(k, h, m) {
    return k === 'hour' ? h + ' o’clock' : k === 'half' ? 'half past ' + h : k === 'qp' ? 'quarter past ' + h : k === 'qt' ? 'quarter to ' + nx(h) : k === 'past' || k === 'mp' ? mins(m) + ' past ' + h : mins(60 - m) + ' to ' + nx(h);
  }
  function kindAt(k, m) { return /^(past|to|mp|mt)$/.test(k) ? (m <= 30 ? 'past' : 'to') : k; }
  var MIN = { hour: [0], half: [30], qp: [15], qt: [45], past: [5, 10, 15, 20, 25], to: [35, 40, 45, 50, 55] };
  function nameOf(k, x) { return words(/^(past|to|mp|mt)$/.test(k) ? (x[1] <= 30 ? 'past' : 'to') : x[1] === 0 ? 'hour' : x[1] === 30 ? 'half' : x[1] === 15 ? 'qp' : x[1] === 45 ? 'qt' : 'past', x[0], x[1]); }
  function minute(r, k, t) { return MIN[k] ? pick(r, MIN[k]) : t.k === 0 ? 5 * (k === 'mp' ? ri(r, 1, 5) : ri(r, 7, 11)) : k === 'mp' ? ri(r, 1, 6) * 5 - ri(r, 1, 4) : ri(r, 7, 11) * 5 + ri(r, 1, 4); }
  function wrongs(k, h, m) {   // [hour, minute, why]
    if (k === 'hour') return [[nx(h), 0, 'the short hand shows the hour'], [h, 30, 'the long hand points to 12'], h === 12 ? [6, 0, 'mixed up the 2 hands'] : [12, h * 5, 'mixed up the 2 hands'], [(h + 10) % 12 + 1, 0, 'the short hand shows the hour']];
    if (k === 'half') return [[nx(h), 30, 'the hour is the one it has passed'], [h, 0, 'the long hand points to 6'], [(h + 10) % 12 + 1, 30, 'the hour is the one it has passed'], [nx(h), 0, 'the long hand points to 6']];
    if (k === 'qp') return [[h, 45, 'past, not to'], [nx(h), 15, 'the hour is the one it has passed'], [h, 30, 'the long hand points to 3'], [(h + 10) % 12 + 1, 45, 'past, not to']];
    if (k === 'qt') return [[nx(h), 15, 'to, not past'], [(h + 10) % 12 + 1, 45, 'to means the next hour'], [h, 15, 'to, not past'], [nx(h), 45, 'to means the next hour']];
    if (k === 'past' || k === 'mp') return [[nx(h), m, 'the hour is the one it has passed'], [(h + 10) % 12 + 1, 60 - m, 'past, not to'], [h, m >= 10 ? m - 5 : m + 5, 'counted the minutes wrongly'], [h, 60 - m, 'past, not to']];
    return [[nx(h), 60 - m, 'to, not past'], [(h + 10) % 12 + 1, m, 'to means the next hour'], [h, m <= 50 ? m + 5 : m - 5, 'counted the minutes wrongly'], [h, 60 - m, 'to, not past']];
  }
  function lookSteps(k, h, m) {
    var a = k === 'hour' ? st('Look at the short hand.', String(h), 'It points to ' + h + '. That is the hour.') : m <= 30 ? st('Look at the short hand.', 'after ' + h, 'It has passed ' + h + '.') : st('Look at the short hand.', 'nearly ' + nx(h), 'It is going to ' + nx(h) + '.');
    var b = k === 'hour' ? st('Look at the long hand.', 'at 12', 'At 12 it is o’clock.') : k === 'half' ? st('Look at the long hand.', 'at 6', 'At 6 it is half past.') : k === 'qp' ? st('Look at the long hand.', 'at 3', 'At 3 it is quarter past.') : k === 'qt' ? st('Look at the long hand.', 'at 9', 'At 9 it is quarter to.') :
      m <= 30 ? st('Count the minutes past.', mins(m), m % 5 ? 'Count in 5s, then in 1s.' : 'Count in 5s from 12.') : st('Count the minutes to.', mins(60 - m), m % 5 ? 'Count back from 12 in 5s, then in 1s.' : 'Count back in 5s from 12.');
    return [a, b];
  }
  ms.fam('ms_tclock', {
    label: 'Read the clock', grades: ['K', 'G1', 'G2'], tiers: [{ n: 2 }, { n: 3 }, { n: 4 }],
    make: function (r, t, P) {
      var k = P.kind || 'hour', h = ri(r, 1, 12), m = minute(r, k, t), ask = P.ask || 'write', c = {}, w = words(k, h, m), W = wrongs(k, h, m), big = ms.svg(200, 200, clock(0, 0, 200, h, m), 'a clock');
      c.steps = lookSteps(k, h, m);
      if (ask === 'clock' || ask === 'words') {
        var it = [[h, m, '']].concat(W.slice(0, t.n - 1)), o = ms.shuffle(r, it.map(function (x, i) { return i; })), i = o.indexOf(0), nm = function (x) { return nameOf(k, x); }, sk = it.map(function (x) { return x[0] % 12 * 60 + x[1]; }); if (sk.some(function (x, a) { return sk.indexOf(x) !== a; })) return null;
        if (ask === 'clock') {
          var cols = t.n === 4 ? 2 : t.n; c.prompt = 'Circle the clock that shows ' + w + '.';
          c.picture = ms.svg(176 * cols, 206 * Math.ceil(t.n / cols), o.map(function (j, q) { return clock(8 + 176 * (q % cols), 4 + 206 * Math.floor(q / cols), 160, it[j][0], it[j][1]) + ms.txt(88 + 176 * (q % cols), 192 + 206 * Math.floor(q / cols), AB[q], 26, B); }).join(''), 'clocks');
          c.choices = { items: o.map(function (j, q) { return AB[q]; }), right: i, why: o.map(function (j) { return it[j][2]; }), style: CIR };
          c.steps = lookSteps(k, h, m); c.steps.push(st('Find that clock.', AB[i], 'Clock ' + AB[i] + ' shows ' + w + '.'));
        } else {
          var nms = it.map(nm); if (nms.some(function (x, a) { return nms.indexOf(x) !== a; })) return null;
          c.prompt = 'Circle the time.'; c.picture = big; c.choices = { items: o.map(function (j) { return nms[j]; }), right: i, why: o.map(function (j) { return it[j][2]; }), style: CIR }; c.steps.push(st('Say the time.', w, 'It is ' + w + '.'));
        }
        return c;
      }
      var add = /^(past|to|mp|mt)$/.test(k) ? 5 : 60, later = t.k === 2, T = h * 60 + m + (later ? add : 0), H2 = Math.floor(T / 60) % 12 || 12, M2 = T % 60, k2 = kindAt(k, M2), w2 = words(k2, H2, M2);
      if (later && add === 5 && (k === 'past' || k === 'mp' ? m > 24 : m > 54)) return null;
      c.picture = big;
      if (t.k === 0 && !(ask === 'write' && (k === 'mp' || k === 'mt'))) {
        c.prompt = 'What time is it? Circle.'; c.choices = ms.choices(r, w, [[nameOf(k, W[0]), W[0][2]]], 2, CIR);
        c.steps.push(st('Say the time.', w, 'It is ' + w + '.')); return c;
      }
      if (later) c.steps.push(st('Go on ' + (add === 60 ? '1 hour.' : '5 minutes.'), w + ' to ' + w2, add === 60 ? 'The short hand moves to the next number.' : 'The long hand moves 5 minutes.'));
      if (ask === 'tf') {
        var ok = r() < 0.5, x = W[ri(r, 0, 1)], z = ok ? [h, m] : x, T3 = z[0] * 60 + z[1] + (later ? add : 0), M3 = T3 % 60, s = nameOf(k, [Math.floor(T3 / 60) % 12 || 12, M3]);
        if (!ok && s === w2) return null;
        c.prompt = 'Tiny says: “' + (later ? (add === 60 ? '1 hour' : '5 minutes') + ' later it is ' : 'It is ') + s + '.” Circle True or False.'; c.choices = { items: ['True', 'False'], right: ok ? 0 : 1, why: ok ? ['', 'it is ' + w2] : [x[2], ''], style: CIR };
        c.steps.push(st('Compare with Tiny.', w2 + ': ' + (ok ? 'True' : 'False'), 'It is ' + w2 + '.')); return c;
      }
      c.prompt = later ? 'What time is it ' + (add === 60 ? '1 hour' : '5 minutes') + ' later?' : 'What time is it?'; c.leak = 'joined';
      var HH = k2 === 'to' || k2 === 'qt' ? nx(H2) : H2;
      if (add === 60) { c.frame = k === 'hour' ? 'It is [] o’clock.' : 'It is ' + words(k, 1, 0).replace(/\d+$/, '[]') + '.'; c.ans = [HH]; }
      else { c.frame = '[] minutes ' + k2 + ' []'; if (M2 === 1 || M2 === 59) return null; c.ans = [k2 === 'past' ? M2 : 60 - M2, HH]; }
      c.meta = { answerText: w2 }; c.steps.push(st('Write the time.', w2, 'It is ' + w2 + '.')); c.mistake = words(k2, (HH + (k2 === 'to' || k2 === 'qt' ? 9 : 10)) % 12 + 1, M2) + ' = the wrong hour.'; return c;
    }
  });

  // ================================================================ 2. how long
  function span(d) { var h = Math.floor(d / 60), m = d % 60; return (h ? h + (h === 1 ? ' hour' : ' hours') : '') + (h && m ? ' and ' : '') + (m ? mins(m) : ''); }
  function times(r, t, P) {   // start, length: t.c 0 inside an hour (10s), 1 inside an hour (5s), 2 over the hour, 3 one hour and some minutes, 4 that and over the hour
    var c = t.c, h = P.ap === 'a.m.' ? ri(r, 7, 9) : ri(r, 1, 8), a, d, s;
    if (c === 0) { a = 10 * ri(r, 0, 3); d = 10 * ri(r, 1, 5); } else if (c === 1) { a = 5 * ri(r, 0, 7); d = 5 * ri(r, 2, 10); if (a % 10 === 0 && d % 10 === 0) return null; } else { a = 5 * ri(r, 1, 11); d = 5 * ri(r, 3, 11); }
    s = a + d; if (c === 0 || c === 1 || c === 3 ? s >= 60 : s <= 60) return null; if (c >= 3) d += 60;
    return [h * 60 + a, d];
  }
  function jumps(s, d, lab, un) {   // the time line: hours first, then to the o'clock, then the rest; un: the unknown (s, e or d)
    var pts = [s], j = [], x = s, e = s + d; if (d >= 60) { x += 60 * Math.floor(d / 60); pts.push(x); j.push(span(60 * Math.floor(d / 60))); }
    var oc = Math.ceil(x / 60) * 60; if (oc > x && oc < e) { pts.push(oc); j.push(mins(oc - x)); x = oc; } if (x < e) { pts.push(e); j.push(mins(e - x)); }
    if (!lab) return { pts: pts, j: j };
    var X = [60]; for (var i = 1; i < pts.length; i++) X.push(X[i - 1] + Math.max(120, Math.min(190, (pts[i] - pts[i - 1]) * 4))); var W = X[X.length - 1], y = 100;
    var b = ms.line(40, y, W + 20, y, 'stroke="#222" stroke-width="3"');
    pts.forEach(function (p, i) {
      var q = un === 's' && i === 0 || un === 'e' && i === pts.length - 1 || un !== 'd' && i && i < pts.length - 1;
      b += ms.line(X[i], y - 9, X[i], y + 9, 'stroke="#222" stroke-width="3"') + ms.num(X[i], y + 34, q ? '?' : dig(p), 22, B);
      if (i) b += '<path d="M' + X[i - 1] + ' ' + (y - 10) + ' Q' + (X[i - 1] + X[i]) / 2 + ' ' + (y - 84) + ' ' + X[i] + ' ' + (y - 10) + '" fill="none" stroke="#e07b1a" stroke-width="3"/>' + (un === 'd' ? '' : ms.num((X[i - 1] + X[i]) / 2, y - 60, '+ ' + j[i - 1].replace('minutes', 'min').replace('minute', 'min'), 20, B + ' fill="#c05f00"'));
    });
    return ms.svg(W + 60, 148, ms.part('line', b), 'a time line');
  }
  function pair(s, e, how) {
    if (how === 'clocks') return ms.svg(380, 212, clock(8, 4, 170, Math.floor(s / 60), s % 60) + clock(200, 4, 170, Math.floor(e / 60) % 12 || 12, e % 60) + ms.txt(93, 204, 'start', 24, B + ' fill="#2f6fd1"') + ms.txt(285, 204, 'finish', 24, B + ' fill="#2f6fd1"'), 'the start and the finish');
    return ms.svg(360, 116, [[s, 'start'], [e, 'finish']].map(function (q, i) { var x = 10 + 180 * i; return ms.rect(x, 6, 160, 70, '#e8e8e8', 'rx="12" stroke="#222" stroke-width="2.4"') + ms.rect(x + 10, 16, 140, 50, '#22303c', 'rx="6"') + ms.num(x + 80, 53, dig(q[0]), 34, B + ' fill="#8ff0a4" data-dig="1"') + ms.txt(x + 80, 104, q[1], 24, B + ' fill="#2f6fd1"'); }).join(''), 'the start and the finish');
  }
  ms.fam('ms_tdur', {
    label: 'Start, end and how long', grades: ['G2', 'G3', 'G4'], tiers: [{ c: 0, hi: 0 }, { c: 1, hi: 1 }, { c: 2, hi: 2 }, { c: 3, hi: 3 }, { c: 4, hi: 4 }],
    make: function (r, t, P) {
      var z = times(r, t, P); if (!z) return null; var s = z[0], d = z[1], e = s + d, ask = P.ask || 'dur', ap = P.ap ? ' ' + P.ap : '', c = {}, S = dig(s) + ap, E = dig(e) + ap, J = jumps(s, d), v = { s: S, e: E, d: span(d) };
      if (P.ap === 'a.m.' && e >= 720 || P.ap !== 'a.m.' && e >= 720) return null;
      c.leak = 'joined'; c.steps = [];
      if (ask === 'dur') {
        c.prompt = P.q ? ms.say(P.q, v) : 'Find the duration.'; c.frame = d < 60 ? '[] minutes' : '[] hour and [] minutes'; if (!P.q && !P.pic) c.frame = 'From ' + S + ' to ' + E + ' is ' + c.frame + '.';
        c.ans = d < 60 ? [d] : [Math.floor(d / 60), d % 60]; c.meta = { answerText: span(d) }; if (P.pic === 'line') { c.picture = jumps(s, d, 1, 'd'); if (!P.q) c.frame = 'From ' + S + ' to ' + E + ' is ' + c.frame + '.'; } else if (P.pic) c.picture = pair(s, e, P.pic);
        if (J.j.length < 2) c.steps.push(st('Find the start and the finish.', S + ' and ' + E, 'Both are in the same hour.'));
        J.j.forEach(function (x, i) { c.steps.push(st(i === 0 && d >= 60 ? 'Count the hours first.' : J.pts[i + 1] % 60 === 0 ? 'Count on to the o’clock.' : 'Count the minutes.', dig(J.pts[i]) + ' to ' + dig(J.pts[i + 1]) + ' = ' + x, 'Jump ' + x + '.')); });
        if (J.j.length > 1) { var mm = J.j.filter(function (x) { return /minute/.test(x); }).map(function (x) { return parseInt(x, 10); }); c.steps.push(st('Put the jumps together.', (mm.length > 1 ? mm.join(' + ') + ' = ' + (d % 60) + ': ' : '') + span(d), 'It is ' + span(d) + '.')); }
        c.mistake = t.c === 2 || t.c === 4 ? 'Subtracted the times like whole numbers. There are 60 minutes in 1 hour.' : 'Read the start time as the answer.';
        return c;
      }
      if (J.j.length < 2) c.steps.push(st(ask === 'end' ? 'Find the start time.' : 'Find the end time.', ask === 'end' ? S : E, 'It lasts ' + v.d + '.'));
      if (ask === 'end') {
        c.prompt = P.q ? ms.say(P.q, v) : 'It starts at ' + S + '. It lasts ' + v.d + '. Find the end time.'; if (P.pic) c.picture = jumps(s, d, 1, 'e');
        J.j.forEach(function (x, i) { c.steps.push(st(i === 0 && d >= 60 ? 'Add the hour first.' : 'Add ' + x + '.', dig(J.pts[i]) + ' + ' + x + ' = ' + dig(J.pts[i + 1]), J.pts[i + 1] % 60 === 0 ? 'Stop at the o’clock.' : 'It is ' + dig(J.pts[i + 1]) + '.')); });
      } else {
        c.prompt = P.q ? ms.say(P.q, v) : 'It ends at ' + E + '. It lasts ' + v.d + '. Find the start time.'; if (P.pic) c.picture = jumps(s, d, 1, 's');
        var x = e, k = d, h = Math.floor(d / 60); if (h) { c.steps.push(st('Go back the hour first.', dig(x) + ' − ' + span(h * 60) + ' = ' + dig(x - h * 60), 'The minutes stay the same.')); x -= h * 60; k -= h * 60; }
        var o = x % 60; if (o && k > o) { c.steps.push(st('Go back to the o’clock.', dig(x) + ' − ' + mins(o) + ' = ' + dig(x - o), 'Stop at the o’clock.')); x -= o; k -= o; } if (k) c.steps.push(st('Go back ' + mins(k) + '.', dig(x) + ' − ' + mins(k) + ' = ' + dig(x - k), 'It is ' + dig(x - k) + '.'));
      }
      var A = ask === 'end' ? e : s; c.meta = { answerText: dig(A) + ap }; c.steps[c.steps.length - 1].change += ap && ap;
      if (P.abc) { c.leak = null; c.meta = null; c.choices = ms.choices(r, dig(A) + ap, [[dig(A + 60) + ap, 'the hour is wrong'], [dig(A + (d === 10 ? 20 : 10)) + ap, 'counted 10 minutes too many'], [dig(ask === 'end' ? s - d : e + d) + ap, 'went the wrong way']], 4); return c; }
      c.frame = '[]:[]' + ap; c.ans = [Math.floor(A / 60) % 12 || 12, p2(A % 60)]; c.meta.format = 'time'; c.join = ':'; c.mistake = ask === 'end' ? 'Went back, not on.' : 'Went on, not back.'; return c;
    }
  });
  ms.fam('ms_tcmp', {
    label: 'Compare how long', grades: ['G2', 'G3'], tiers: [{ c: 0, g: 20 }, { c: 1, g: 5 }, { c: 2, g: 5 }],
    make: function (r, t, P) {
      var a = times(r, t, P), b = times(r, t, P), c = {}; if (!a || !b) return null; var sg = a[1] < b[1] ? '<' : a[1] > b[1] ? '>' : '=', g = Math.abs(a[1] - b[1]);
      if (a[0] === b[0] || P.ask !== 'sign' && !g || g && g < t.g || g > 25 && t.k) return null;
      var A = dig(a[0]) + ' to ' + dig(a[0] + a[1]), Z = dig(b[0]) + ' to ' + dig(b[0] + b[1]);
      c.steps = [st('Find how long A is.', A + ' = ' + mins(a[1]), t.c === 2 ? 'Count on to the o’clock first.' : 'Count the minutes.'), st('Find how long B is.', Z + ' = ' + mins(b[1]), t.c === 2 ? 'Count on to the o’clock first.' : 'Count the minutes.')];
      if (P.ask === 'sign') { c.prompt = 'Compare how long A and B are. Write <, > or =.'; c.story = 'A: ' + A + ' · B: ' + Z; c.frame = 'A: [] minutes\nB: [] minutes\nA [] B'; c.ans = [a[1], b[1], sg]; c.leak = 'joined'; c.meta = { answerText: a[1] + ' ' + sg + ' ' + b[1] }; c.steps.push(st('Compare the minutes.', a[1] + ' ' + sg + ' ' + b[1], 'The open side goes to the bigger one.')); c.mistake = 'Compared the clock times, not how long.'; return c; }
      c.prompt = 'A is ' + A + '. B is ' + Z + '. Circle the longer time.'; c.choices = { items: ['A', 'B'], right: g && a[1] > b[1] ? 0 : 1, why: a[1] > b[1] ? ['', 'B is ' + mins(b[1])] : ['A is ' + mins(a[1]), ''], style: CIR };
      c.steps.push(st('Compare the minutes.', a[1] + ' ' + sg + ' ' + b[1] + ': ' + (sg === '>' ? 'A' : 'B'), (sg === '>' ? 'A' : 'B') + ' is longer.')); return c;
    }
  });

  // ================================================================ 3. days and months
  var DAY = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'], MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  ms.fam('ms_day', {
    label: 'Days and months in order', grades: ['PK', 'K', 'G1', 'G2', 'G3'], tiers: [{ n: 2, s: 1 }, { n: 3, s: 1 }, { n: 3, s: 2 }],
    make: function (r, t, P) {
      var L = P.of === 'month' ? MON : DAY, N = L.length, one = P.of === 'month' ? 'month' : 'day', ask = P.ask || 'after', i = ri(r, 0, N - 1), up = ask === 'after' || ask === 'tomorrow' || ask === 'missing', g = function (x) { return L[(x + 2 * N) % N]; }, a = i + (up ? t.s : -t.s), c = {}, two = t.s === 2;
      if (ask === 'missing') {
        var q = two ? [g(i), '___', '___', g(i + 3)] : [g(i), '___', g(i + 2)], wh = two ? ' first' : ''; a = i + 1; c.prompt = 'Which ' + one + ' is missing' + (two ? ' first' : '') + '? Circle it.'; c.story = q.join(' · ');
        c.choices = ms.choices(r, g(a), [[g(i + (two ? 2 : 3)), 'it comes later'], [g(i - 1), 'it comes before ' + g(i)]], t.n, CIR); c.steps = [st('Say the ' + one + 's in order.', g(i) + ', then ' + g(a), 'Start at ' + g(i) + '.'), st('Write the missing ' + one + '.', g(a), g(a) + ' comes after ' + g(i) + '.')]; return c;
      }
      var td = ask === 'tomorrow' || ask === 'yesterday';
      c.prompt = td ? 'Today is ' + g(i) + '. ' + (two ? 'Which day ' + (up ? 'comes in 2 days' : 'was 2 days ago') + '? Circle.' : 'Circle ' + ask + '.') : 'Circle the ' + one + ' ' + (two ? '2 ' + one + 's ' : '') + ask + ' ' + g(i) + '.';
      c.choices = ms.choices(r, g(a), [[g(i + (up ? -t.s : t.s)), 'went the wrong way'], [g(i + (two ? (up ? 1 : -1) : (up ? 2 : -2))), 'counted ' + (two ? '1 ' : '2 ') + one + (two ? '' : 's')]], t.n, CIR);
      c.steps = [st('Say the ' + one + 's in order.', up ? g(i) + ', ' + g(i + 1) + ', ' + g(i + 2) : g(i - 2) + ', ' + g(i - 1) + ', ' + g(i), 'Find ' + g(i) + '.'), st('Go ' + (up ? 'on ' : 'back ') + t.s + ' ' + one + (two ? 's' : '') + '.', g(a), 'It is ' + g(a) + '.')]; return c;
    }
  });

  // ================================================================ 4. parts of an hour
  var PARTS = [[['half an hour', 30], ['1 hour', 60]], [['a quarter of an hour', 15], ['three quarters of an hour', 45]], [['1 hour and a quarter', 75], ['1 hour and a half', 90], ['1 hour and three quarters', 105], ['2 hours', 120]]];
  var DO = ['reads', 'draws', 'plays', 'swims', 'paints', 'sings', 'cooks'], WHO = ['Sara', 'Omar', 'Dana', 'Ali', 'Noor', 'Hamad', 'Maryam', 'Jassim', 'Reem', 'Khalid'];
  ms.fam('ms_part', {
    label: 'Parts of an hour in minutes', grades: ['G1', 'G2'], tiers: [{ n: 2 }, { n: 3 }, { n: 4 }],
    make: function (r, t, P) {
      var x = pick(r, PARTS[t.k]), w = x[0], m = x[1], c = {}, base = m % 60 === 0 ? st('Think of the clock.', '1 hour = 60 minutes', 'The long hand goes all the way around.') : m % 30 === 0 ? st('Think of the clock.', 'half an hour = 30 minutes', 'The long hand goes to 6.') : st('Think of the clock.', 'a quarter of an hour = 15 minutes', 'The long hand goes to 3.');
      var how = { 15: '15', 30: '30', 45: '15 + 15 + 15 = 45', 60: '60', 75: '60 + 15 = 75', 90: '60 + 30 = 90', 105: '60 + 45 = 105', 120: '60 + 60 = 120' }[m], who = pick(r, WHO), dd = pick(r, DO);
      if (P.ask === 'pick') { c.prompt = who + ' ' + dd + ' for ' + w + '. Circle the minutes.'; c.choices = ms.choices(r, mins(m), [[mins(m === 60 ? 100 : m === 30 ? 50 : m === 15 ? 25 : m === 45 ? 34 : m + 40), 'there are 60 minutes in 1 hour'], [mins(m === 15 ? 4 : m === 60 ? 12 : m - 10), 'count in 5s on the clock'], [mins(m + 5), 'count in 5s on the clock']], t.n, CIR); c.steps = [base, st('Find the minutes.', how + ' minutes', 'It is ' + mins(m) + '.')]; return c; }
      if (P.ask === 'sign') { var o = m + pick(r, t.k ? [-10, -5, 5, 10, 0] : [-20, 20, 10]), sg = m < o ? '<' : m > o ? '>' : '='; c.prompt = 'Compare ' + w + ' and ' + mins(o) + '. Write the minutes. Write <, > or =.'; c.frame = '[] minutes [] ' + o + ' minutes'; c.ans = [m, sg]; c.leak = 'joined'; c.meta = { answerText: m + ' ' + sg + ' ' + o }; c.steps = [base, st('Find the minutes.', how + ' minutes', 'It is ' + mins(m) + '.'), st('Compare.', m + ' ' + sg + ' ' + o, 'The open side goes to the bigger one.')]; c.mistake = 'Turned the sign the wrong way.'; return c; }
      c.prompt = who + ' ' + dd + ' for ' + w + '. How many minutes is that?'; c.frame = '[] minutes'; c.ans = [m]; c.steps = [base, st('Find the minutes.', how + (how === String(m) ? ' minutes' : ''), 'It is ' + mins(m) + '.')]; c.mistake = (m === 60 ? 100 : m === 30 ? 50 : m === 15 ? 25 : m + 40) + ' = used 100 minutes for 1 hour.'; return c;
    }
  });

  // ================================================================ 5. 12-hour and 24-hour times
  ms.fam('ms_t24', {
    label: '24-hour times: choose, True or False', grades: ['G3', 'G4'], tiers: [{ n: 2 }, { n: 3 }, { n: 4 }],
    make: function (r, t, P) {
      var H = t.k === 0 ? pick(r, [ri(r, 1, 11), ri(r, 13, 17)]) : t.k === 1 ? ri(r, 13, 18) : pick(r, [0, 12, ri(r, 19, 23), ri(r, 19, 23)]), m = t.k === 0 ? pick(r, [0, 30]) : 5 * pick(r, [1, 2, 3, 4, 5, 7, 8, 9, 10, 11]), pm = H >= 12, h = H % 12 || 12, a12 = h + ':' + p2(m) + (pm ? ' p.m.' : ' a.m.'), a24 = p2(H) + ':' + p2(m), to = P.dir !== 'from24', c = {}, M = ':' + p2(m), W;
      if (to) W = [[p2((H + 12) % 24) + M, pm ? 'p.m., so the hour is 12 or more' : 'a.m., so do not add 12'], [p2((H + 10) % 24) + M, 'added 10, not 12'], [p2((H + 14) % 24) + M, 'added the wrong number']];
      else W = [[h + M + (pm ? ' a.m.' : ' p.m.'), pm ? '12:00 and after is p.m.' : 'before 12:00 is a.m.'], [(h + 1) % 12 + 1 + M + (pm ? ' p.m.' : ' a.m.'), 'take away 12, not 10'], [(h + 9) % 12 + 1 + M + (pm ? ' p.m.' : ' a.m.'), 'took away the wrong number']];
      var A = to ? a24 : a12, G = to ? a12 : a24, s1 = st(to ? 'Look at a.m. or p.m.' : 'Look at the hour.', G + ': ' + (pm ? '12:00 or after' : 'before 12:00'), pm ? 'It is after noon.' : 'It is before noon.');
      var ch = H === 0 || H === 12 ? (to ? '12 → ' + p2(H) : p2(H) + ' → 12') : pm ? (to ? h + ' + 12 = ' + H : H + ' − 12 = ' + h) : (to ? 'the hour stays ' + h : 'the hour stays ' + h);
      if (P.ask === 'tf') { var ok = r() < 0.5; c.prompt = pick(r, ['Tiny', 'Noor', 'Omar', 'Sara', 'Mo']) + ' says: “' + G + ' is ' + (ok ? A : W[0][0]) + '.” Circle True or False.'; c.choices = { items: ['True', 'False'], right: ok ? 0 : 1, why: ok ? ['', 'it is ' + A] : [W[0][1], ''], style: CIR }; c.steps = [s1, st('Change the hour.', ch + ': ' + A + ': ' + (ok ? 'True' : 'False'), 'It is ' + A + '.')]; return c; }
      c.prompt = 'Which is ' + (to ? '' : 'the same as ') + G + '? Circle one.'; c.choices = ms.choices(r, A, W, t.n); c.steps = [s1, st('Change the hour.', ch + ': ' + A, 'The minutes stay the same.')]; return c;
    }
  });
  ms.clock = clock;
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
