// Checker for the clock and money picture types (lessons/regen/strands/clockmoney.js).
//   node lessons/regen/strands/clockmoney_test.js [runs]   (runs lessons/regen/strands_test.js on this strand, plus the checks below)
// Every answer is worked out here from the PICTURE and the student-facing words, never from the engine's values:
//   clock: the hand angles are read from the SVG lines (red = minute hand, blue = hour hand); the hour hand must sit where
//          the minutes put it (it moves on with the minutes), and the 5-minute numbers must be there on Easier only;
//   money: every drawn note and coin is read from its own label, and its shape must fit (a note is a rectangle, a coin a
//          circle of the lessons' size for that value); Easier is in order, Same and Harder are mixed up.
'use strict';

const FORM = { abc: 0, box: 1, line: 2 };
const formOf = (p) => (p.choices ? 'abc' : p.line ? 'line' : 'box');
const two0 = (n) => (n < 10 ? '0' : '') + n;
const L = (i) => 'ABCD'[i];
const comma = (n) => Number(n).toLocaleString('en-US');

// ---------------------------------------------------------- the clock, read from the picture
function readClock(svg, H) {
  const line = (col) => {
    const m = new RegExp('<line x1="([\\d.]+)" y1="([\\d.]+)" x2="([\\d.-]+)" y2="([\\d.-]+)" stroke="' + col + '" stroke-width="([\\d.]+)"').exec(svg);
    if (!m) return null;
    const dx = +m[3] - +m[1], dy = +m[4] - +m[2];
    return { deg: (Math.atan2(dx, -dy) * 180 / Math.PI + 360) % 360, len: Math.hypot(dx, dy), w: +m[5] };
  };
  const mn = line('#D32F2F'), hr = line('#1565C0');
  H.ok(!!mn && !!hr, 'clock: both hands are drawn');
  H.ok(hr.len < mn.len && hr.w > mn.w, 'clock: the hour hand is shorter and thicker');
  const m = Math.round(mn.deg / 6) % 60;
  H.ok(Math.abs(mn.deg - m * 6) < 0.5 || Math.abs(mn.deg - m * 6 - 360) < 0.5, 'clock: the minute hand points at a minute mark');
  // the hour hand moves on with the minutes: angle = 30 x hour + minutes / 2
  let h = Math.round(((hr.deg - m / 2) + 360) % 360 / 30) % 12;
  H.ok(Math.abs(((hr.deg - m / 2 - h * 30) + 540) % 360 - 180) < 0.5, 'clock: the hour hand sits where the minutes put it');
  if (h === 0) h = 12;
  const nums = H.svgTexts(svg).map(Number);
  for (let n = 1; n <= 12; n++) H.ok(nums.includes(n), 'clock: the face shows 1 to 12');
  const fives = (svg.match(/data-fives="1"/g) || []).length;
  return { h, m, fives };
}
// a time in words or figures -> { h (1-12), m } or { H (0-23), m } for 24-hour, with a.m./p.m. kept
function timeOf(s) {
  s = String(s).trim();
  let x;
  if ((x = /^(\d{1,2}):(\d\d)( a\.?m\.?| p\.?m\.?)?$/.exec(s))) return { h: +x[1], m: +x[2], ap: x[3] ? (/a/.test(x[3]) ? 'am' : 'pm') : '', two: x[1].length === 2 };
  if ((x = /^(\d{1,2}) o'clock$/.exec(s))) return { h: +x[1], m: 0 };
  if ((x = /^(\d{1,2})$/.exec(s))) return { h: +x[1], m: 0, bare: true };
  if ((x = /^half past (\d{1,2})$/.exec(s))) return { h: +x[1], m: 30 };
  if ((x = /^quarter past (\d{1,2})$/.exec(s))) return { h: +x[1], m: 15 };
  if ((x = /^(\d{1,2}) minutes? past (\d{1,2})$/.exec(s))) return { h: +x[2], m: +x[1] };
  const back = (h, d) => ({ h: h === 1 ? 12 : h - 1, m: 60 - d });
  if ((x = /^quarter to (\d{1,2})$/.exec(s))) return back(+x[1], 15);
  if ((x = /^(\d{1,2}) minutes? to (\d{1,2})$/.exec(s))) return back(+x[2], +x[1]);
  return null;
}
const PARTS = { morning: [6, 11], afternoon: [12, 16], evening: [17, 20], night: [21, 23] };

// ---------------------------------------------------------- money, read from the picture (or the listed words)
const RADIUS = { 1: 25, 5: 27, 10: 28, 25: 30, 50: 32 };
function readMoney(p, H) {
  if (!p.picture) {
    const m = /(?:\?|\.) ((?:(?:QR \d+|\d+ dh)(?:, )?)+)(?:\. Write it\.)?$/.exec(p.prompt);
    H.ok(!!m, 'money: reads the listed money');
    return { vals: m[1].split(', ').map((x) => (/^QR/.test(x) ? 100 * +x.slice(3) : +x.replace(' dh', ''))), dec: false };
  }
  const groups = [...p.picture.matchAll(/<g data-money="(note|coin)">(.*?)<\/g>/g)];
  H.ok(groups.length >= 2, 'money: at least 2 notes or coins are drawn');
  let dec = false;
  const vals = groups.map((g) => {
    const lab = /<text[^>]*>([^<]*)<\/text>/.exec(g[2])[1];
    let v;
    if (/^QR \d+$/.test(lab)) { v = 100 * +lab.slice(3); H.ok(g[1] === 'note' && /<rect /.test(g[2]), 'money: a QR amount is a note'); }
    else if (/^\d+ dh$/.test(lab)) v = +lab.replace(' dh', '');
    else if (/^0\.\d\d$/.test(lab)) { v = Math.round(+lab * 100); dec = true; }
    else { H.ok(false, 'money: reads the label ' + lab); v = NaN; }
    if (v < 100) {
      const r = /<circle [^>]*r="([\d.]+)"/.exec(g[2]);
      H.ok(g[1] === 'coin' && r && +r[1] === RADIUS[v], 'money: a coin is a circle of its own size');
    }
    return v;
  });
  // honest drawing: nothing overlaps (each item starts right of the last one in its row)
  const xs = groups.map((g) => { const c = /<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"/.exec(g[2]); if (c) return [+c[1] - +c[3], +c[1] + +c[3], +c[2]]; const r = /<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"/.exec(g[2]); return [+r[1], +r[1] + +r[3], +r[2] + +r[4] / 2]; });
  for (let i = 1; i < xs.length; i++) if (Math.abs(xs[i][2] - xs[i - 1][2]) < 1) H.ok(xs[i][0] > xs[i - 1][1], 'money: notes and coins do not overlap');
  H.ok(vals.every((v) => v >= 100) || vals.filter((v) => v < 100).every((v) => RADIUS[v]), 'money: only real coins');
  return { vals, dec };
}
function amountOf(s) {
  s = String(s).trim();
  let x;
  if ((x = /^QR ([\d,]+) and (\d+) dh$/.exec(s))) return +x[1].replace(/,/g, '') * 100 + +x[2];
  if ((x = /^QR ([\d,]+)\.(\d\d)$/.exec(s))) return +x[1].replace(/,/g, '') * 100 + +x[2];
  if ((x = /^QR ([\d,]+)$/.exec(s))) return +x[1].replace(/,/g, '') * 100;
  if ((x = /^([\d,]+) riyals? and (\d+) dirhams?$/.exec(s))) return +x[1].replace(/,/g, '') * 100 + +x[2];
  if ((x = /^([\d,]+) riyals?$/.exec(s))) return +x[1].replace(/,/g, '') * 100;
  if ((x = /^([\d,]+) (?:dh|dirhams?)$/.exec(s))) return +x[1].replace(/,/g, '');
  return NaN;
}
// the usual way for the lesson's own words (the frame / the question): QR and dh, riyals and dirhams, dirhams, dh, QR decimal
function usual(T, style) {
  const Q = Math.floor(T / 100), d = T % 100;
  if (style === 'dh') return comma(T) + (T === 1 ? ' dirham' : ' dirhams');
  if (style === 'dhs') return comma(T) + ' dh';
  if (style === 'dec') return 'QR ' + comma(Q) + '.' + two0(d);
  if (style === 'words') return [Q ? comma(Q) + (Q === 1 ? ' riyal' : ' riyals') : '', d ? d + (d === 1 ? ' dirham' : ' dirhams') : ''].filter(Boolean).join(' and ');
  return [Q ? 'QR ' + comma(Q) : '', d ? d + ' dh' : ''].filter(Boolean).join(' and ');
}

// ---------------------------------------------------------- solvers
const solve = {
  clock_read(p, H) {
    const c = readClock(p.picture, H), form = formOf(p), out = { score: [FORM[form]] };
    const words = [p.prompt, p.frame, ...(p.choices ? p.choices.items : []), ...(p.line ? p.line.accept : [])].join(' | ');
    H.ok(!/\b1 minutes\b|\b(?:[02-9]|\d\d) minute\b/.test(words), 'clock_read: 1 minute, 2 minutes');
    H.ok(form === 'abc' ? c.fives === 12 : c.fives === 0, 'clock_read: the 5-minute numbers only on Easier');
    const part = (/^It is (morning|afternoon|evening|night)\. /.exec(p.prompt) || [])[1];
    const is24 = /24-hour/.test(p.prompt);
    let H24 = null;
    if (part) {
      const [lo, hi] = PARTS[part];
      const cand = [c.h % 12, c.h % 12 + 12].filter((x) => x >= lo && x <= hi);
      H.ok(cand.length === 1, 'clock_read: the time of day fixes a.m. or p.m.');
      H24 = cand[0];
    }
    const ap = H24 == null ? '' : H24 < 12 ? 'am' : 'pm';
    // does a written time mean the clock's time?
    const same = (t) => {
      if (!t) return false;
      if (is24) return t.two && t.h === H24 && t.m === c.m && !t.ap;
      if (part && t.ap !== ap) return false;
      if (part && (t.h < 1 || t.h > 12)) return false;
      return t.h === c.h && t.m === c.m;
    };
    if (form === 'abc') {
      const hits = p.choices.items.map((x, i) => (same(timeOf(x)) ? i : -1)).filter((i) => i >= 0);
      H.ok(hits.length === 1, 'clock_read: exactly one choice is the time');
      p.choices.items.forEach((x) => H.ok(!!timeOf(x), 'clock_read: every choice reads as a time'));
      out.right = hits[0]; out.answer = [L(hits[0])];
      return out;
    }
    if (form === 'line') {
      out.value = (x) => same(timeOf(x));
      out.answer = [p.line.accept[0]];
      const t0 = timeOf(p.line.accept[0]);
      H.ok(same(t0), 'clock_read: the usual way is the time');
      if (/digital|24-hour/.test(p.prompt)) H.ok(p.line.accept.every((x) => /^\d{1,2}:\d\d/.test(x)), 'clock_read: a digital question takes digital times');
      return out;
    }
    const f = p.frame;
    if (/^\[\] minutes past \[\]$/.test(f)) { H.ok(c.m > 0 && c.m < 30, 'clock_read: past the hour'); out.answer = [String(c.m), String(c.h)]; }
    else if (/^\[\] minutes to \[\]$/.test(f)) { H.ok(c.m > 30, 'clock_read: to the hour'); out.answer = [String(60 - c.m), String(c.h % 12 + 1)]; }
    else if (/half past \[\]/.test(f)) { H.ok(c.m === 30, 'clock_read: half past'); out.answer = [String(c.h)]; }
    else if (/^(?:It is )?\[\] o’clock\.?$/.test(f) || (f === '[]' && /hour/.test(p.prompt))) { H.ok(c.m === 0, "clock_read: o'clock"); out.answer = [String(c.h)]; }
    else if (/^\[\]:\[\]( [ap]\.m\.)?$/.test(f)) {
      if (is24) out.answer = [two0(H24), two0(c.m)];
      else {
        const fa = (/ ([ap])\.m\.$/.exec(f) || [])[1];
        if (part) H.ok(fa && fa + 'm' === ap, 'clock_read: the frame prints the right a.m. or p.m.');
        else H.ok(!fa, 'clock_read: no a.m. or p.m. without a time of day');
        out.answer = [String(c.h), two0(c.m)];
      }
    } else H.ok(false, 'clock_read: reads the frame ' + f);
    return out;
  },
  clock_match(p, H) {
    // Easier: circle the clock that shows the card's time; Same: write the house clock's time; Harder: draw the hands (the
    // key picture is read). Every clock is read from its own hand lines; the card from its own text
    const form = p.choices ? 'abc' : p.meta && p.meta.check === 'teacher' ? 'draw' : 'box', out = { score: [{ abc: 0, box: 1, draw: 2 }[form]] };
    const cardT = (svg) => { const x = /<text[^>]*data-digital="1"[^>]*>(\d{1,2}):(\d\d)<\/text>/.exec(svg); return x ? { H: +x[1], m: +x[2], two: +x[1] >= 13 || /^0/.test(x[1]) } : null; };
    const hands = (svg) => {
      const ln = (col) => { const m = new RegExp('<line x1="([\\d.]+)" y1="([\\d.]+)" x2="([\\d.-]+)" y2="([\\d.-]+)" stroke="' + col + '"').exec(svg); return m ? (Math.atan2(+m[3] - +m[1], -(+m[4] - +m[2])) * 180 / Math.PI + 360) % 360 : null; };
      return { ha: ln('#1565C0'), ma: ln('#D32F2F') };
    };
    const near = (a, b) => Math.abs(((a - b) % 360 + 540) % 360 - 180) < 0.5;
    const sky = (/data-sky="(day|night)"/.exec(p.picture) || [])[1] || '';
    if (form === 'box') {
      const c = readClock(p.picture, H);
      H.ok(c.fives === 0, 'clock_match: no 5-minute numbers on Same');
      H.ok(p.frame === '[]:[]', 'clock_match: Same writes the time in digital boxes');
      const part = (/^It is (morning|afternoon|evening|night)\. Write the time on the 24-hour clock\.$/.exec(p.prompt) || [])[1];
      if (part) {
        const [lo, hi] = PARTS[part], cand = [c.h % 12, c.h % 12 + 12].filter((x) => x >= lo && x <= hi);
        H.ok(cand.length === 1, 'clock_match: the time of day fixes the 24-hour time');
        H.ok(sky === (cand[0] < 17 ? 'day' : 'night'), 'clock_match: the sun or moon tile fits the time of day');
        out.answer = [two0(cand[0]), two0(c.m)];
      } else {
        H.ok(p.prompt === 'Write the time on the digital clock.' && !sky, 'clock_match: a 12-hour Same has the lesson words and no sky');
        out.answer = [String(c.h), two0(c.m)];
      }
      return out;
    }
    const t = cardT(p.picture);
    H.ok(!!t, 'clock_match: the digital card shows a time');
    const h12 = t.H % 12 || 12, want = { ha: (h12 % 12) * 30 + t.m / 2, ma: t.m * 6 };
    if (t.two) { H.ok(t.H >= 13 && t.H <= 23 && p.grade === 'G3', 'clock_match: a 24-hour card is a G3 afternoon or evening time'); H.ok(sky === (t.H < 17 ? 'day' : 'night'), 'clock_match: a 24-hour card has its sun or moon tile'); }
    else H.ok(t.H >= 1 && t.H <= 12 && !sky, 'clock_match: a 12-hour card, no sky tile');
    if (form === 'abc') {
      H.ok(p.prompt === 'Circle the clock that shows ' + (t.two ? two0(t.H) : t.H) + ':' + two0(t.m) + '.', 'clock_match: Easier asks for the card\'s time');
      const hits = [];
      ['A', 'B', 'C'].forEach((L, i) => {
        const g = H.part(p.picture, 'clock' + L), k = hands(g);
        H.ok(k.ha != null && k.ma != null, 'clock_match: each clock has both hands');
        H.ok(!/data-fives="1"/.test(g), 'clock_match: no 5-minute ring on the 3 small clocks');
        for (let n = 1; n <= 12; n++) H.ok(H.svgTexts(g).map(Number).includes(n), 'clock_match: each face shows 1 to 12');
        H.ok(Math.abs(k.ma / 6 - Math.round(k.ma / 6)) < 0.05, 'clock_match: the minute hand points at a minute mark');
        if (near(k.ha, want.ha) && near(k.ma, want.ma)) hits.push(i);
        // a wrong clock is a real mistake: the hands swapped, the hour hand on the hour, past / to, 10 taken away
        else {
          const mm = Math.round(k.ma / 6) % 60, sw = near(k.ha, (t.m / 5 % 12) * 30 + mm / 2) && mm === (h12 * 5) % 60;
          const onh = near(k.ha, (h12 % 12) * 30) && mm === t.m;
          const pt = t.m < 30 ? mm === 60 - t.m && near(k.ha, ((h12 + 11) % 12) * 30 + mm / 2) : mm === 60 - t.m && near(k.ha, (h12 % 12 + 1) % 12 * 30 + mm / 2);
          const m10 = t.two && mm === t.m && near(k.ha, ((t.H - 10) % 12) * 30 + mm / 2);
          H.ok(sw || onh || pt || m10, 'clock_match: every wrong clock is a real mistake');
          H.ok(!!p.choices.why[i], 'clock_match: every wrong clock names its mistake');
        }
      });
      H.ok(hits.length === 1, 'clock_match: exactly one clock shows the time');
      H.ok(p.choices.style === 'circle' && p.choices.items.join() === 'A,B,C', 'clock_match: circle A, B or C');
      // the paper picture (xpsheet.js): the same card and the same 3 clocks, in one row (A, B, C left to right, one size);
      // the paper key loops the right clock in red
      const pp = p.meta.paperPicture, pk = p.meta.paperKeyPicture, pt0 = pp && cardT(pp);
      H.ok(!!pt0 && pt0.H === t.H && pt0.m === t.m, 'clock_match: the paper picture shows the same card');
      const geo = (L) => /<svg x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"/.exec(H.part(pp, 'clock' + L)).slice(1).map(Number);
      ['A', 'B', 'C'].forEach((L, i) => {
        const a = hands(H.part(p.picture, 'clock' + L)), b = hands(H.part(pp, 'clock' + L)), g = geo(L);
        H.ok(near(a.ha, b.ha) && near(a.ma, b.ma), 'clock_match: the paper clocks are the card\'s clocks');
        H.ok(g[1] === geo('A')[1] && g[2] === geo('A')[2] && (i === 0 || g[0] > geo('ABC'[i - 1])[0] + g[2]), 'clock_match: the paper clocks are in one row, one size');
      });
      const loop = /<ellipse data-key="1" cx="([\d.]+)"/.exec(pk || ''), gr = geo('ABC'[hits[0]]);
      H.ok(!!loop && Math.abs(+loop[1] - (gr[0] + gr[2] / 2)) < 1, 'clock_match: the paper key loops the right clock');
      out.right = hits[0]; out.answer = ['ABC'[hits[0]]];
      return out;
    }
    // draw: a blank face to draw on; the key picture's clock is the card's time, the hour hand moved on for the minutes
    const k0 = hands(H.part(p.picture, 'face'));
    H.ok(k0.ha == null && k0.ma == null, 'clock_match: Harder has a blank face to draw on');
    H.ok(/^Draw the hands\b/.test(p.prompt), 'clock_match: Harder asks to draw the hands');
    const kp = p.meta.keyPicture, c = readClock(H.part(kp, 'face'), H), kt = cardT(kp);
    H.ok(kt && kt.H === t.H && kt.m === t.m, 'clock_match: the key shows the same card');
    H.ok(c.h === h12 && c.m === t.m && c.fives === 0, 'clock_match: the key clock shows the card\'s time');
    const mw = /: minute hand on (\d+); hour hand /.exec(p.answer);
    H.ok(!!mw && +mw[1] === (t.m / 5 || 12) && p.answer.indexOf((t.two ? two0(t.H) : t.H) + ':' + two0(t.m)) === 0, 'clock_match: the key words fit the key clock');
    out.answer = []; out.key = p.answer;
    return out;
  },
  money_count(p, H) {
    const { vals, dec } = readMoney(p, H), form = formOf(p), out = { score: [FORM[form]] };
    const T = vals.reduce((a, b) => a + b, 0), srt = vals.slice().sort((a, b) => b - a);
    if (form === 'abc') H.ok(vals.join() === srt.join(), 'money_count: Easier is drawn in order, notes first, greatest first');
    else if (new Set(vals).size > 1 && p.level !== 'original') H.ok(vals.join() !== srt.join() && vals[0] !== srt[0], 'money_count: Same and Harder are mixed up');
    // the style of the answer: from the frame, else from the choices / the key's first way
    const f = p.frame || '';
    let style = /^\[\] dirhams$/.test(f) ? 'dh' : /^\[\] dh$/.test(f) ? 'dhs' : /^\[\] riyals$/.test(f) ? 'words' : /riyals and \[\] dirhams/.test(f) ? 'words' :
      /^QR \[\] and \[\] dh$/.test(f) ? 'qr' : /^QR \[\]$/.test(f) ? 'dec' : null;
    if (form === 'abc') {
      const hits = p.choices.items.map((x, i) => (amountOf(x) === T ? i : -1)).filter((i) => i >= 0);
      H.ok(hits.length === 1, 'money_count: exactly one choice is the amount');
      p.choices.items.forEach((x) => H.ok(!isNaN(amountOf(x)), 'money_count: every choice reads as money'));
      out.right = hits[0]; out.answer = [L(hits[0])];
      return out;
    }
    if (form === 'line') {
      out.value = (x) => amountOf(x) === T;
      out.answer = [p.line.accept[0]];
      H.ok(amountOf(p.line.accept[0]) === T, 'money_count: the usual way is the amount');
      if (dec) H.ok(p.line.accept[0] === usual(T, 'dec'), 'money_count: a decimal lesson writes QR with a point first');
      if (p.grade === 'G2') H.ok(!p.line.accept.some((x) => /\./.test(x)), 'money_count: no decimal point in Grade 2');
      return out;
    }
    const Q = Math.floor(T / 100), d = T % 100;
    if (style === 'dh' || style === 'dhs') { H.ok(vals.every((v) => v < 100), 'money_count: coins only for an answer in dirhams'); out.answer = [comma(T)]; }
    else if (/^\[\] riyals$/.test(f)) { H.ok(d === 0, 'money_count: whole riyals'); out.answer = [String(Q)]; }
    else if (style === 'words' || style === 'qr') { H.ok(Q > 0 && d > 0, 'money_count: riyals and dirhams both'); out.answer = [String(Q), String(d)]; }
    else if (style === 'dec') { H.ok(dec, 'money_count: decimal coins for a decimal answer'); out.answer = [Q + '.' + two0(d)]; }
    else H.ok(false, 'money_count: reads the frame ' + f);
    return out;
  }
};

// ---------------------------------------------------------- what to sweep
const params = {
  clock_read: [
    { kind: 'past', grades: ['G2'] }, { kind: 'to', grades: ['G2'] }, { kind: 'half', grades: ['G1'] }, { kind: 'half', it: false, grades: ['G1'] },
    { kind: 'oclock', grades: ['G1'] }, { kind: 'oclock', it: false, grades: ['G1'] }, { kind: 'hour', grades: ['G1'] },
    { kind: 'digital', grades: ['G1', 'G2', 'G3'] }, { kind: 'digital', s: 3, grades: ['G2', 'G3'] }, { kind: 'digital', s: 4, grades: ['G2', 'G3'] },
    { kind: 'digital', ask: 'Write the time.', s: 2, grades: ['G2', 'G3'] },
    { kind: 'ampm', part: 'morning', grades: ['G2', 'G3'] }, { kind: 'ampm', part: 'evening', s: 1, grades: ['G3'] }, { kind: 'ampm', part: 'night', s: 1, grades: ['G3'] },
    { kind: 'ampm', part: 'afternoon', s: 2, grades: ['G3'] }, { kind: 'h24', part: 'evening', s: 1, grades: ['G3'] }, { kind: 'h24', part: 'afternoon', s: 2, grades: ['G3'] }
  ],
  money_count: [
    { kind: 'dh', grades: ['G2'] }, { kind: 'dh', s: 1, ask: 'Count the money. Start with the greatest coin.', grades: ['G2'] }, { kind: 'dhs', s: 1 },
    { kind: 'riyals', s: 1, grades: ['G2'] }, { kind: 'qrdhw', s: 1, grades: ['G2'] }, { kind: 'qrdhw', s: 2, grades: ['G2'] },
    { kind: 'qrdh', s: 1 }, { kind: 'qrdh', s: 2, ask: 'Write the amount.', grades: ['G3'] }, { kind: 'dec', s: 2, grades: ['G3'] },
    { kind: 'qrdhw', s: 2, words: true, ask: 'How much money?', grades: ['G2'] }, { kind: 'qrdh', s: 2, words: true, ask: 'How much money?', grades: ['G2'] }
  ]
};
params.clock_match = [
  { look: 'g1', s: 0, af: 'box', draw: 'Draw the hands. Show {t}.', grades: ['G1'] }, { look: 'plain', s: 2, af: 'box', draw: 'Draw the hands. Show {t}.', grades: ['G2'] },
  { look: 'dframe', s: 2, af: 'box', draw: 'Draw the hands. Show the time.', grades: ['G2'] }, { look: 'dframe', s: 1, af: 'box', grades: ['G2'] },
  { look: 'light', s: 0, af: 'box', draw: 'Draw the hands. Show {t}.', grades: ['G3'] }, { look: 'light', h24: true, s: 2, af: 'box', draw: 'Draw the hands to show {t}.', grades: ['G3'] }
];
const pages = [
  [[{ type: 'clock_read', params: { grade: 'G2', kind: 'past' } }, { type: 'clock_read', params: { grade: 'G2', kind: 'to' } }], { count: 8, layout: 'sections' }],
  [[{ type: 'money_count', params: { grade: 'G2', kind: 'qrdhw', s: 1 } }], { count: 6, level: 'mixed' }]
];

// ---------------------------------------------------------- strand checks the shared runner calls (extra)
function extra(H) {
  const R = H.R;
  // Easier / Same / Harder: one step each, the same size, only the answer form changes (choices, boxes, a line)
  for (const [t, P] of [['clock_read', { grade: 'G2', kind: 'past' }], ['clock_read', { grade: 'G2', kind: 'digital', s: 3 }], ['money_count', { grade: 'G2', kind: 'qrdhw', s: 1 }], ['money_count', { grade: 'G3', kind: 'dec', s: 2 }]]) {
    const list = R.tiers(t, P), e = R.generate(t, P, 'easier', 'v3'), s = R.generate(t, P, 'same', 'v3'), h = R.generate(t, P, 'harder', 'v3');
    H.ok(list[s.tier].af === 'box' && list[e.tier].af === 'abc' && list[h.tier].af === 'line' && e.tier === s.tier - 1 && h.tier === s.tier + 1 && list[e.tier].s === list[h.tier].s, t + ': Easier is choices, Same boxes, Harder a line, one step each');
  }
  // clock_match: Easier is circle A / B / C, Same digit boxes, Harder a drawing checked by the teacher, one step each
  for (const P of [{ grade: 'G1', look: 'g1', s: 0, af: 'box' }, { grade: 'G3', look: 'light', h24: true, s: 2, af: 'box' }]) {
    const list = R.tiers('clock_match', P), e = R.generate('clock_match', P, 'easier', 'v3'), s = R.generate('clock_match', P, 'same', 'v3'), h = R.generate('clock_match', P, 'harder', 'v3');
    H.ok(list[s.tier].af === 'box' && list[e.tier].af === 'abc' && list[h.tier].af === 'draw' && e.tier === s.tier - 1 && h.tier === s.tier + 1, 'clock_match: Easier circles, Same boxes, Harder draws, one step each');
    H.ok(h.meta.check === 'teacher' && !h.choices && !h.line && h.boxes.length === 0, 'clock_match: Harder is a drawing the teacher checks');
  }
  // the one house clock: the same drawing as lessons/_kit/clock.js (blue hour hand, red minute hand)
  const C = require('../../_kit/clock.js'), p = R.generate('clock_read', { grade: 'G2', kind: 'past' }, 'same', 'v5');
  H.ok(p.picture === C.clockSVG(p.meta.h, p.meta.m, { size: 200, label: 'a clock' }), 'clock_read: Same draws the shared house clock exactly');
  const fs = require('fs'), path = require('path');
  H.ok(fs.readFileSync(path.join(__dirname, '../../paper/clock.js'), 'utf8') === fs.readFileSync(path.join(__dirname, '../../_kit/clock.js'), 'utf8'), 'clock_read: lessons/paper/clock.js is the house clock');
}

module.exports = { strand: 'clockmoney', strandId: 'measurement', solve, params, pages, extra, readers: { readClock, timeOf, readMoney, amountOf, usual } };

if (require.main === module) {
  const cp = require('child_process'), path = require('path');
  const r = cp.spawnSync('node', [path.join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'clockmoney'], { stdio: 'inherit' });
  process.exit(r.status);
}
