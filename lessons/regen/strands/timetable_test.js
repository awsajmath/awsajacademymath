// Checker for the timetable types (lessons/regen/strands/timetable.js): read a timetable, how long from a timetable, how
// long on a time line, the time later on a time line.
//   node lessons/regen/strands/timetable_test.js [runs]   (runs lessons/regen/strands_test.js on this strand, plus the checks below)
// Every answer is READ FROM THE PICTURE here: the table's cells (each <rect data-cell> and the text inside it; a gray cell
// or a dash is a stop the train misses), the head row's train names or the first row's times, the time line's ticks
// (data-tick) with their labels (data-tl) or boxes (data-tb), the jump labels (data-jl) or boxes (data-jb). Never the
// engine's values. The words must agree with the picture (the start time the question names is in the table, the time
// line's ends are the question's times) and the pictures must be honest (each column goes down in time, no train passes
// another, the middle ticks are the o'clocks the jumps reach).
'use strict';

const M = (s) => +s.split(':')[0] * 60 + +s.split(':')[1];
const two0 = (n) => (n < 10 ? '0' : '') + n;
const HM = (m) => two0(Math.floor(m / 60)) + ':' + two0(m % 60);
const attr = (tag, k) => { const m = new RegExp('\\s' + k + '="([^"]*)"').exec(tag); return m ? m[1] : null; };
const FORM = (p) => (p.line ? 2 : p.choices ? 0 : 1);

// ---------------------------------------------------------------- the table
function readTable(H, svg, what) {
  const g = H.part(svg, 'ttable');
  if (!H.ok(!!g, what + ': a schedule')) return null;
  const look = attr(g.slice(0, 60), 'data-look');
  const rects = [...g.matchAll(/<rect [^>]*data-cell="0"[^>]*\/>/g)].map((m) => ({ x: +attr(m[0], 'x'), y: +attr(m[0], 'y'), w: +attr(m[0], 'width'), h: +attr(m[0], 'height'), fill: attr(m[0], 'fill') }));
  const texts = [...g.matchAll(/<text ([^>]*)>([^<]*)<\/text>/g)].map((m) => ({ x: +attr(' ' + m[1], 'x'), y: +attr(' ' + m[1], 'y'), t: m[2] }));
  const ys = [...new Set(rects.map((r) => r.y))].sort((a, b) => a - b), xs = [...new Set(rects.map((r) => r.x))].sort((a, b) => a - b);
  const grid = ys.map((y) => xs.map((x) => {
    const r = rects.find((q) => q.x === x && q.y === y);
    const t = texts.find((q) => q.x >= r.x && q.x <= r.x + r.w && q.y >= r.y && q.y <= r.y + r.h);
    return { fill: r.fill, t: t ? t.t : '' };
  }));
  const head = look === 'yb63' ? grid.shift() : null;
  if (head) H.ok(head.every((c) => c.fill === '#dcebfa'), what + ': the head row of the lesson (pale blue)');
  else H.ok(grid.every((r) => r[0].fill === '#e9f2fb'), what + ': the stop names in pale blue (the Read lesson)');
  const stops = grid.map((r) => r[0].t);
  const nc = xs.length - 1, tm = [];
  for (let c = 0; c < nc; c++) tm.push(grid.map((r) => {
    const cell = r[c + 1];
    if (cell.fill === '#d9dde2' || cell.t === '–' || cell.t === '') { H.ok(look === 'yb63' ? cell.fill === '#d9dde2' && cell.t === '' : cell.t === '–', what + ': a missed stop is the lesson\'s gray cell or dash'); return null; }
    H.ok(/^\d\d:\d\d$/.test(cell.t), what + ': a time in each cell');
    return M(cell.t);
  }));
  // honest: each column goes down in time, each row goes up (no train passes another), every train starts and ends
  tm.forEach((col) => {
    H.ok(col[0] != null && col[col.length - 1] != null, what + ': every train is at the first and last stop');
    const v = col.filter((x) => x != null);
    H.ok(v.every((x, i) => !i || x > v[i - 1]), what + ': honest: no train is earlier at a later stop');
  });
  stops.forEach((s, r) => { const v = tm.map((c) => c[r]).filter((x) => x != null); H.ok(v.every((x, i) => !i || x > v[i - 1]), what + ': honest: no train passes another'); });
  const names = head ? head.slice(1).map((c) => c.t) : tm.map((c) => HM(c[0]));
  const ringed = [...g.matchAll(/<rect [^>]*data-ring="1"[^>]*\/>/g)].length;
  return { look, stops, tm, names, ringed };
}
function stopIdx(H, T, name, what) {
  const n = name.replace(/^the /, '').toLowerCase(), i = T.stops.findIndex((s) => s.toLowerCase() === n);
  H.ok(i >= 0, what + ': the question names a stop of the table (' + name + ')');
  return i;
}
function colByName(H, T, name, what) { const c = T.names.indexOf(name); H.ok(c >= 0, what + ': the question names a train of the table'); return c; }
function colByTime(H, T, row, t, what) { const c = T.tm.findIndex((col) => col[row] === M(t)); H.ok(c >= 0, what + ': the time the question names is in the table (' + t + ')'); return c; }

// ---------------------------------------------------------------- the time line
function readLine(H, svg, what) {
  const g = H.part(svg, 'tline');
  if (!H.ok(!!g, what + ': a time line')) return null;
  const look = attr(g.slice(0, 60), 'data-look');
  const n = (g.match(/data-tick="/g) || []).length;
  const lab = [], blank = [];
  for (let i = 0; i < n; i++) {
    const t = new RegExp('<text [^>]*data-tl="' + i + '"[^>]*>([^<]*)</text>').exec(g);
    lab.push(t ? t[1] : null);
    blank.push(new RegExp('data-tb="' + i + '"').test(g));
    H.ok(!!t !== blank[i], what + ': each check mark has a time or a box');
  }
  const jl = [], jb = [];
  for (let i = 0; i + 1 < n; i++) {
    const t = new RegExp('<text [^>]*data-jl="' + i + '"[^>]*>([^<]*)</text>').exec(g);
    jl.push(t ? t[1] : null); jb.push(new RegExp('data-jb="' + i + '"').test(g));
    H.ok(!!t || jb[i], what + ': each jump has a label or a box');
  }
  if (look === 'or') H.ok(/stroke="#f08a24"/.test(g), what + ': the orange jumps of _yb63.tline');
  else H.ok(look === 'bl' && /stroke="#2f6fd1"/.test(g), what + ': the blue jumps of _yb56.tline');
  return { look, n, lab, blank, jl, jb };
}
// a 12-hour label (1:40) read as p.m.; a 24-hour label as it is
const labMin = (s, pm) => { const [h, m] = s.split(':').map(Number); return pm && h < 12 ? (h + 12) * 60 + m : h * 60 + m; };
const durMin = (s) => { const m = /^(\d+) h$/.exec(s) || /^\+?(\d+) min$/.exec(s); if (!m) return null; return /h$/.test(s) ? +m[1] * 60 : +m[1]; };

// ---------------------------------------------------------------- the answer forms
function parseTime(s, pmMode) {
  const m = /^(\d{1,2})[:.](\d{2})(?:\s*(a\.m\.|am|p\.m\.|pm))?$/.exec(String(s).trim());
  if (!m) return null;
  let h = +m[1]; const mi = +m[2];
  if (mi > 59) return null;
  if (m[3]) { if (h < 1 || h > 12) return null; const pm = /p/.test(m[3]); h = (h % 12) + (pm ? 12 : 0); }
  else if (pmMode && h < 13) return null;
  return h * 60 + mi;
}
function parseDur(s, d) {
  s = String(s).trim();
  let m = /^(\d+)$/.exec(s); if (m) return +m[1] < 60 && d < 60 ? +m[1] : null;
  m = /^(\d+) (?:min|minutes?)$/.exec(s); if (m) return +m[1];
  m = /^(\d+) (?:h|hours?) (\d+) (?:min|minutes?)$/.exec(s); if (m) return +m[1] * 60 + +m[2];
  return null;
}
const durText = (d, fw) => (d < 60 ? d + ' minutes' : fw === 'hour' ? Math.floor(d / 60) + ' hour' + (d >= 120 ? 's' : '') + ' ' + (d % 60) + ' minute' + (d % 60 === 1 ? '' : 's') : Math.floor(d / 60) + ' h ' + (d % 60) + ' min');

// a time answer in the problem's form: choices (the letter of the item that IS the time), boxes, a line
function timeAnswer(H, p, ans, what, pm) {
  const f = FORM(p), score = [f];
  const t12 = (m) => (((Math.floor(m / 60) + 11) % 12) + 1) + ':' + two0(m % 60) + ' ' + (m < 720 ? 'a.m.' : 'p.m.');
  const show = pm ? t12(ans) : HM(ans);
  if (f === 0) {
    const i = p.choices.items.indexOf(show);
    H.ok(p.choices.items.length === 3 && i >= 0, what + ': 3 times to circle, one right');
    H.ok(p.choices.items.every((x) => parseTime(x, pm) != null), what + ': every choice is a time');
    return { answer: ['ABC'[i]], right: i, score };
  }
  if (f === 1) {
    if (pm) { H.ok(/\[\]:\[\] p\.m\.$/.test(p.frame), what + ': the p.m. frame'); return { answer: [String(((Math.floor(ans / 60) + 11) % 12) + 1), two0(ans % 60)], score }; }
    H.ok(/\[\]:\[\]/.test(p.frame), what + ': [][]:[][] boxes');
    return { answer: [two0(Math.floor(ans / 60)), two0(ans % 60)], score };
  }
  return { answer: [show], value: (s) => parseTime(s, pm) === ans, score };
}
function durAnswer(H, p, d, what, fw) {
  const f = FORM(p), score = [f];
  if (f === 0) {
    const i = p.choices.items.findIndex((x) => parseDur(x, d) === d);
    H.ok(p.choices.items.length === 3 && i >= 0 && p.choices.items.filter((x) => parseDur(x, d) === d).length === 1, what + ': 3 durations to circle, one right');
    return { answer: ['ABC'[i]], right: i, score };
  }
  if (f === 1) {
    if (/\[\] (h|hours?)\b/.test(p.frame)) { H.ok(d >= 60, what + ': hours boxes for a trip over an hour'); return { answer: [String(Math.floor(d / 60)), String(d % 60)], score }; }
    H.ok(/\[\] minutes/.test(p.frame) && d < 60, what + ': a minutes box for a trip under an hour');
    return { answer: [String(d)], score };
  }
  return { answer: [d < 60 ? d + (d === 1 ? ' minute' : ' minutes') : durText(d, fw)], value: (s) => parseDur(s, d) === d, score };
}

// ---------------------------------------------------------------- the solvers
const WHO = '(?:\\w+)', PR = '(?:She|He)';
const solve = {
  tt_read(p, H) {
    const what = 'tt_read', T = readTable(H, p.picture, what);
    if (!T) return { answer: [], score: [0] };
    const q = p.prompt.replace(/^Use the (?:metro|bus) (?:timetable|schedule)\. /, '');
    let m, ans = null;
    if ((m = /^Find when ((?:Train|Bus) \w) gets to (.+?)\.(?: Circle the answer\.)?$/.exec(q))) {
      const c = colByName(H, T, m[1], what); ans = T.tm[c][stopIdx(H, T, m[2], what)];
      if (p.frame) H.ok(p.frame === m[1] + ' gets to ' + m[2] + ' at []:[].', what + ': the frame names the train and the stop');
    } else if ((m = /^((?:Train|Bus) \w) leaves (.+?) at (\d\d:\d\d)\. Find when it gets to (.+?)\.$/.exec(q))) {
      const c = colByName(H, T, m[1], what), a = stopIdx(H, T, m[2], what);
      H.ok(T.tm[c][a] === M(m[3]), what + ': the train leaves at the time the question says');
      ans = T.tm[c][stopIdx(H, T, m[4], what)];
    } else if ((m = /^The (\d\d:\d\d) (?:bus|train) leaves (.+?)\. (?:Write the time it arrives at|Circle the time it is at) (.+?)\.$/.exec(q))) {
      H.ok(stopIdx(H, T, m[2], what) === 0, what + ': it leaves the first stop');
      const c = colByTime(H, T, 0, m[1], what); ans = T.tm[c][stopIdx(H, T, m[3], what)];
    } else if ((m = new RegExp('^' + WHO + ' is at (.+?)\\. ' + PR + ' gets on the (\\d\\d:\\d\\d) (?:bus|train)\\. Write the time it arrives at (.+?)\\.$').exec(q))) {
      const a = stopIdx(H, T, m[1], what), c = colByTime(H, T, a, m[2], what), b = stopIdx(H, T, m[3], what);
      H.ok(b > a, what + ': it goes on to a later stop'); ans = T.tm[c][b];
    } else if ((m = /^It is (\d\d:\d\d) at (.+?)\. Find the time of the next (?:bus|train)\.$/.exec(q))) {
      const a = stopIdx(H, T, m[2], what), t = M(m[1]), after = T.tm.map((c) => c[a]).filter((x) => x != null && x > t);
      H.ok(after.length > 0 && T.tm.some((c) => c[a] != null && c[a] < t), what + ': a train has gone, a next one comes');
      ans = Math.min(...after);
    } else if ((m = new RegExp('^' + WHO + ' must be at (.+?) by (\\d\\d:\\d\\d)\\. ' + PR + ' waits at (.+?)\\. Find the latest (?:bus|train) (?:she|he) can take\\.$').exec(q))) {
      const b = stopIdx(H, T, m[1], what), a = stopIdx(H, T, m[3], what), dl = M(m[2]);
      const ok = T.tm.filter((c) => c[a] != null && c[b] != null && c[b] <= dl);
      H.ok(ok.length > 0 && T.tm.some((c) => c[a] != null && c[b] != null && c[b] > dl), what + ': one bus is in time, a later one is too late');
      ans = Math.max(...ok.map((c) => c[a]));
    } else if ((m = new RegExp('^' + WHO + ' is at (.+?) at (\\d\\d:\\d\\d)\\. ' + PR + ' gets on the next (?:bus|train)\\. (?:Find when it gets to|Write the time it arrives at) (.+?)\\.$').exec(q))) {
      const a = stopIdx(H, T, m[1], what), t = M(m[2]), b = stopIdx(H, T, m[3], what);
      const c = T.tm.findIndex((col) => col[a] != null && col[a] > t);
      H.ok(c >= 0 && T.tm[c][b] != null && b > a, what + ': the next train stops at both stops');
      H.ok(T.tm.some((col) => col[a] != null && col[a] < t), what + ': a train has already gone (the trap)');
      H.ok(FORM(p) === 2, what + ': the next train step is the writing line');
      ans = c >= 0 ? T.tm[c][b] : null;
    } else H.ok(false, what + ': a question the solver knows (' + q + ')');
    if (/ring/.test(p.picture)) H.ok(T.ringed <= 1, what + ': at most one ringed cell');
    return timeAnswer(H, p, ans, what, false);
  },
  tt_long(p, H) {
    const what = 'tt_long', T = readTable(H, p.picture, what);
    if (!T) return { answer: [], score: [0] };
    const q = p.prompt.replace(/^Use the (?:metro|bus) (?:timetable|schedule)\. /, '').replace(/ Circle the answer\.$/, '');
    let m, c = -1, a = -1, b = -1;
    if ((m = /^Find how long ((?:Train|Bus) \w) takes from (.+?) to (.+?)\.$/.exec(q))) { c = colByName(H, T, m[1], what); a = stopIdx(H, T, m[2], what); b = stopIdx(H, T, m[3], what); }
    else if ((m = /^Find how long the (\d\d:\d\d) (?:bus|train) takes from (.+?) to (.+?)\.$/.exec(q))) { a = stopIdx(H, T, m[2], what); c = colByTime(H, T, a, m[1], what); b = stopIdx(H, T, m[3], what); }
    else if ((m = /^The (\d\d:\d\d) (?:bus|train) is at (.+?) at (\d\d:\d\d)\. Find how long the trip from (.+?) to (.+?) takes\.$/.exec(q))) {
      c = colByTime(H, T, 0, m[1], what); a = stopIdx(H, T, m[2], what); b = stopIdx(H, T, m[5], what);
      H.ok(m[2] === m[4] && T.tm[c][a] === M(m[3]), what + ': the train is at the stop at the time the question says');
    } else if ((m = new RegExp('^' + WHO + ' takes the (\\d\\d:\\d\\d) (?:bus|train) from (.+?) to (.+?)\\. Find how long the trip takes\\.$').exec(q))) { a = stopIdx(H, T, m[2], what); c = colByTime(H, T, a, m[1], what); b = stopIdx(H, T, m[3], what); }
    else if ((m = new RegExp('^' + WHO + ' is at (.+?) at (\\d\\d:\\d\\d)\\. ' + PR + ' gets on the next (?:bus|train)\\. Find how long the trip to (.+?) takes\\.$').exec(q))) {
      a = stopIdx(H, T, m[1], what); b = stopIdx(H, T, m[3], what); const t = M(m[2]);
      c = T.tm.findIndex((col) => col[a] != null && col[a] > t);
      H.ok(T.tm.some((col) => col[a] != null && col[a] < t), what + ': a train has already gone (the trap)');
      H.ok(FORM(p) === 2, what + ': the next train step is the writing line');
    } else H.ok(false, what + ': a question the solver knows (' + q + ')');
    const ok = c >= 0 && a >= 0 && b > a && T.tm[c][a] != null && T.tm[c][b] != null;
    H.ok(ok, what + ': the train stops at both stops');
    const d = ok ? T.tm[c][b] - T.tm[c][a] : 0;
    if (p.code !== 'original') H.ok(Math.floor(T.tm[c][a] / 60) !== Math.floor(T.tm[c][b] / 60), what + ': the trip goes past an o\'clock (count on)');
    return durAnswer(H, p, d, what, /hour/.test(p.frame || '') || p.picture.indexOf('data-look="yb59"') >= 0 ? 'hour' : 'hmin');
  },
  tt_line(p, H) {
    const what = 'tt_line', L = readLine(H, p.picture, what);
    if (!L) return { answer: [], score: [0] };
    H.ok(L.lab[0] != null && L.lab[L.n - 1] != null, what + ': the two ends are times');
    const s = M(L.lab[0]), e = M(L.lab[L.n - 1]), d = e - s;
    const named = (p.prompt.match(/\d\d:\d\d/g) || []).map(M);
    H.ok(named.every((x) => x === s || x === e) && (named.length === 0 || named[0] === s), what + ': the question\'s times are the time line\'s ends');
    // the middle ticks: the o'clocks (count on) or the start plus whole hours (the Read lesson's 08:10, 09:10, 09:16)
    const mids = L.lab.slice(1, -1).map((x) => (x == null ? null : M(x)));
    mids.forEach((v) => {
      if (v == null) return;
      if (v % 60 === 0) H.ok(v > s && v < e, what + ': honest: a middle tick mark is an o\'clock between the ends');
      else H.ok(L.n === 3 && (v - s) % 60 === 0 && v > s && e - v < 60 && e > v, what + ': honest: the middle tick mark is the start plus whole hours');
    });
    if (mids.length && mids.every((v) => v != null && v % 60 === 0)) H.ok(mids.length === Math.floor(e / 60) - Math.ceil(s / 60) + 1, what + ': one tick mark for each o\'clock between the ends');
    const shown = L.jl.filter((x) => x != null && x !== '?').map(durMin);
    if (shown.length) H.ok(shown.length === L.n - 1 && shown.reduce((a, x) => a + x, 0) === d, what + ': the jumps shown add up to the trip');
    if (FORM(p) === 2) H.ok(L.n === 2 || L.blank.slice(1, -1).every(Boolean), what + ': Harder leaves the middle tick marks blank');
    if (FORM(p) === 0) H.ok(L.blank.every((x) => !x), what + ': Easier shows every tick mark');
    if (p.frame && /\d+ min \+/.test(p.frame)) {
      const parts = p.frame.split('=')[0].split('+').map((x) => durMin(x.trim()));
      H.ok(parts.length === L.n - 1 && parts.reduce((a, x) => a + x, 0) === d, what + ': the frame\'s jumps add up to the trip');
    }
    return durAnswer(H, p, d, what, L.look === 'bl' ? 'hour' : 'hmin');
  },
  tt_later(p, H) {
    const what = 'tt_later', L = readLine(H, p.picture, what);
    if (!L) return { answer: [], score: [0] };
    const m = /^It is (\d{1,2}:\d\d)( p\.m\.)?\.? Find the time (\d+) minutes later\./.exec(p.prompt);
    H.ok(!!m, what + ': It is ... Find the time N minutes later.');
    const pm = !!(m && m[2]), n = m ? +m[3] : 0;
    H.ok(L.n === 3 && L.lab[0] != null && L.blank[2], what + ': start, o\'clock, and a box at the end');
    const s = labMin(L.lab[0], pm);
    H.ok(m && labMin(m[1], pm) === s, what + ': the question\'s time is the start of the time line');
    if (L.lab[1] != null) H.ok(labMin(L.lab[1], pm) === Math.ceil(s / 60) * 60, what + ': honest: the middle tick mark is the next o\'clock');
    const shown = L.jl.filter((x) => x != null).map(durMin);
    if (shown.length) H.ok(shown.length === 2 && shown[0] === Math.ceil(s / 60) * 60 - s && shown[0] + shown[1] === n, what + ': the jumps go to the o\'clock, then the rest');
    if (FORM(p) === 2) H.ok(L.blank[1] && L.jb.every(Boolean), what + ': Harder leaves the o\'clock and the jumps blank');
    return timeAnswer(H, p, s + n, what, pm);
  }
};

// the answer may be in the table (the tool: its texts carry data-scale="1"), never in the words or the time line
function pageText(p) { return [p.story, p.prompt, (p.frame || '').replace(/\[\]/g, ' '), String(p.picture || '').replace(/<text[^>]*data-scale="1"[^>]*>[^<]*<\/text>/g, '').replace(/<[^>]+>/g, ' ')].join(' ').replace(/\s+/g, ' '); }
function has(text, s) { const e = String(s).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); return new RegExp('(?:^|[^\\d:.])' + e + '(?![\\d])', 'i').test(text); }
const leakOf = (p) => { const t = pageText(p); return p.line ? p.line.accept.some((a) => has(t, a)) : has(t, p.answer); };
const leak = { tt_read: leakOf, tt_long: leakOf, tt_line: leakOf, tt_later: leakOf };

const params = {
  tt_read: [{ net: 'metro', q: 'col' }, { net: 'bus', q: 'leaves' }, { net: 'rbus', q: 'first', ring: 1 }, { net: 'rtrain', q: 'on', ring: 1 }, { net: 'bus', q: 'nextonly' }, { net: 'rsbus', q: 'latest' }, { net: 'rsbus', q: 'first' }],
  tt_long: [{ net: 'metro', q: 'col' }, { net: 'bus', q: 'col' }, { net: 'rsbus', q: 'first' }, { net: 'rtrain', q: 'at' }, { net: 'rtrain', q: 'takes', span: 'hm', fw: 'hour' }],
  tt_line: [{ st: 'or', strat: 'oc', span: 'min' }, { st: 'or', strat: 'oc', span: 'hm', fr: 'The duration is [] h [] min.' },
    { st: 'or', strat: 'oc', span: 'hm', labs: 'show', fr: '6 min + 1 h + 12 min = [] h [] min' }, { st: 'or', strat: 'one', q: 'Find how long Bus B takes from School to the Park.' },
    { st: 'or', strat: 'oc', span: 'hm', q: 'A train leaves at {s}. It arrives at {e}. Find how long the trip is.', fr: 'The trip is [] h [] min.' },
    { st: 'bl', strat: 'oc', span: 'min', labs: 'show', q: 'Find how long the {s} bus takes from School to the Library.', fr: '[] minutes' },
    { st: 'bl', strat: 'hr', span: 'hm', labs: 'box', mid: 'blank', fw: 'hour', q: 'The {s} train leaves Al Bahar. Find how long the trip to the Museum takes.', fr: '[] hour [] minutes' },
    { st: 'bl', strat: 'hr', span: 'hm', labs: 'box', mid: 'blank', fw: 'hour', q: 'A train leaves at {s}. It arrives at {e}. Find how long the trip takes.', fr: '[] hours [] minutes' }],
  tt_later: [{}, { pm: 1 }]
};
const pages = [
  [[{ type: 'tt_read', params: { grade: 'G4', net: 'metro', q: 'col' } }, { type: 'tt_line', params: { grade: 'G4', st: 'or', strat: 'oc' } }], { count: 6, level: 'mixed' }],
  [[{ type: 'tt_long', params: { grade: 'G4', net: 'rsbus', q: 'first' } }], { count: 4, level: 'mixed' }],
  [[{ type: 'tt_later', params: { grade: 'G3' } }], { count: 6, level: 'mixed' }]
];

// each lesson's own look, and the ladder's pictures
function extra(H, runs) {
  const R = H.R;
  for (let s = 1; s <= Math.max(5, runs / 6); s++) for (const lv of ['easier', 'same', 'harder']) {
    const a = R.generate('tt_read', { grade: 'G4', net: 'metro', q: 'col' }, lv, s).picture;
    H.ok(/data-look="yb63"/.test(a) && /fill="#dcebfa"/.test(a) && /Train 1/.test(a), 'tt_read yb63: the Calculate lesson\'s table (a head row of trains)');
    const b = R.generate('tt_read', { grade: 'G4', net: 'rtrain', q: 'on' }, lv, s).picture;
    H.ok(/data-look="yb59"/.test(b) && /fill="#e9f2fb"/.test(b) && !/fill="#dcebfa"/.test(b), 'tt_read yb59: the Read lesson\'s table (no head row)');
    const l = R.generate('tt_line', { grade: 'G4', st: 'or', strat: 'oc' }, lv, s);
    const nb = (l.picture.match(/data-tb="/g) || []).length;
    H.ok(lv === 'harder' ? nb >= 1 : nb === 0, 'tt_line: the o\'clock is a blank box only on Harder (Tim: B)');
    const t = R.generate('tt_later', { grade: 'G3' }, lv, s);
    H.ok(/data-look="bl"/.test(t.picture) && (t.picture.match(/data-tb="/g) || []).length === (lv === 'harder' ? 2 : 1), 'tt_later: the lesson\'s blue time line, the end box (and the o\'clock box on Harder)');
  }
}

module.exports = { strand: 'timetable', strandId: 'measurement', solve, params, pages, extra, leak, storyNoName: true, parseTime, parseDur };

if (require.main === module) {
  const cp = require('child_process'), path = require('path');
  const r = cp.spawnSync('node', [path.join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'timetable'], { stdio: 'inherit' });
  process.exit(r.status);
}
