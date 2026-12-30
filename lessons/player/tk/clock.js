/* Kit tool: clock (Analogue clock, with a second clock and the time between). Key and set-up keys as before:
   { k: 'clock', time: '3:45' (am / pm kept), to: '4:10' (a second clock and the time between), digital: true (always shown) |
   false (no digital time) | not given (? to tap), hands: false (the hands hidden until "Show the hands") }; time: '?' or
   to: '?' with answer: '4:10' hides that time (to: the end clock's hands and time are a "?", the time line fills in by steps).
   The hands never cover the numbers (the minute hand stops inside the ring of numbers).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a hand = pick it (tap again = let go); tap a number = the
   picked hand goes there (else the minute hand); tap a clock = pick that clock; tap a "?" = show or hide it (the digital
   time, the hands, a hop on the time line). Drag the minute hand (the hour hand follows) or the hour hand. Under the
   picture: Hour − / + and Minutes − / + (5 minutes) for the picked clock (their values are "?" while its time is); on the
   picture, "Time between" is a "?" under the time line (two clocks side by side, or one above the other when that draws
   them bigger: fluid); no readings (digital: false shows the time in a plain box, not a digital clock). Behind the gear: Show /
   Hide the hands, The time under the clock Digital clock | Plain, Add an end clock / Take away the end clock. Show steps: where the short
   and long hands point, then the time; two clocks: hop to each hour, then the time between. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, NS, P2S, R2S, elC, HELPBTN, size, svgPt } = TK.util;
  const DAY = 1440;
  // a narrow tab (the A+ deck): Hour and Minutes − / + fit side by side (a slimmer number between the buttons)
  if (!document.getElementById('tk-css-clock')) {
    const st = document.createElement('style'); st.id = 'tk-css-clock';
    st.textContent = `.wyt.narrow[data-tool="clock"] .wy-sg { gap: 4px; }
.wyt.narrow[data-tool="clock"] .wy-cv { min-width: 44px; padding: 0 2px; }
.wyt[data-tool="clock"] .wy-vals.wy-stack, .wyt[data-tool="clock"] .wy-vals.wy-stack > * { align-items: flex-start; }
.wyt[data-tool="clock"] .ck-face.hi { stroke: var(--accent); stroke-width: 10; }`;
    document.head.appendChild(st);
  }
  function parseTime(v) {
    const m = String(v == null ? '' : v).trim().toLowerCase().match(/^(\d{1,2})(?:[:.](\d{1,2}))?\s*(am|pm|a\.m\.|p\.m\.)?$/); if (!m) return null;
    let h = +m[1], mi = m[2] != null ? +m[2] : 0; if (h > 23 || mi > 59) return null;
    const ap = !!m[3]; if (ap) { h = h % 12 + (/^p/.test(m[3]) ? 12 : 0); }
    return { t: h * 60 + mi, ap };
  }
  const h12 = t => ((Math.floor(t / 60) + 11) % 12) + 1;
  const clockTxt = (t, ap) => { t = ((t % DAY) + DAY) % DAY; return h12(t) + ':' + String(t % 60).padStart(2, '0') + (ap ? (t < 720 ? ' am' : ' pm') : ''); };
  const minsTxt = m => { const h = Math.floor(m / 60), r = m % 60; return (h ? W2.plural(h, 'hour') : '') + (h && r ? ' ' : '') + (r || !h ? W2.plural(r, 'minute') : ''); };
  // the picture fills the tool: a big face with a thin margin. Two clocks: side by side with the arrow between, or one above
  // the other (whichever draws bigger in the room), then the time line and the time between
  const M = 14;
  function geo(s, stk) {
    const two = s.ts.length > 1, r = two ? 200 : 224, gap = 112, dg = 80;
    if (!two) { const W = 2 * r + 2 * M; return { two, r, W, C: [[W / 2, M + r, r]], H: M + 2 * r + dg }; }
    let W, C, dy;
    if (stk) { W = 2 * r + 2 * M + 80; C = [[W / 2, M + r, r], [W / 2, M + 3 * r + dg + 56, r]]; dy = C[1][1] + r + dg; }
    else { W = 2 * (2 * r + 2 * M) + gap; C = [[M + r, M + r, r], [W - M - r, M + r, r]]; dy = M + 2 * r + dg; }
    const lineY = dy + 84;
    return { two, stk, r, W, C, dg, lineY, elY: lineY + 92, H: lineY + 126 };
  }
  // the layout for the room: two clocks stack when that draws them bigger
  function lay(ctx) {
    const s = ctx.s; if (s.ts.length < 2) return geo(s);
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, A = geo(s, false), B = geo(s, true);
    if (!(rm.w > 0 && rm.h > 0)) return A;
    const sc = G => Math.min(rm.w / G.W, rm.h / G.H);
    return sc(B) > sc(A) * 1.08 ? B : A;
  }
  const gl = ctx => geo(ctx.s, !!ctx._stk);
  const span = s => { const a = s.ts[0]; let z = s.ts[1]; while (z <= a) z += s.ap ? DAY : 720; return [a, z]; };
  // the time line's points: the start, each o'clock between, the end
  const hopPts = s => { const [a, z] = span(s), pts = [a]; for (let h = Math.floor(a / 60) + 1; h * 60 < z; h++) pts.push(h * 60); pts.push(z); return pts; };
  // hidden hands: clock 0 with hands: false, the end clock when its time is the answer
  const hidH = (s, i) => i ? !!s.endQ : !s.hands;
  const hk = i => i ? 'hands1' : 'hands';
  const isQ = v => typeof v === 'string' && v.trim() === '?';

  /* ---------------- Show me (Tim, 22 Dec: every Best tool works through its own problems, step by step, animated)
     One big clock. The plan comes from the set-up and the problem's words:
       read   what time is it / circle the time / write the time / a claim about the time: the short hand, the long hand counted
              in 5s from 12 (past: the right side, orange; to: back from 12 on the left side, green), then the time
       hands  draw the hands / show 20 past 6: the long hand turns to its place, then the short hand
       span   two times (how long, the end time, minutes later): whole turns first (1 turn = 1 hour), then on to 12, then the
              rest, each sweep its own color; the jumps add up to the answer
       hour   minutes in 1 hour, half an hour, a quarter of an hour: count in 5s around the clock
       day    hours in a day: the short hand goes around 2 times, 12 + 12
       turn   quarter, half, three-quarter and full turns of the long hand (and their degrees, or the way a person faces)
       24     a.m. and p.m. times to and from the 24-hour clock: a second ring of hours, 13 to 23 (or 00 to 11)
       order  the times in order, who is first: the hands go from the earliest to the next
       parts  the two hands, the numbers, where the long hand is at half past; sec: 60 seconds in 1 minute; longer: 1 hour or
              1 minute; angle: the angle between the hands
     A claim (True or False, who is right) is worked out first, then judged; no plan when that is not the slide's answer.
     No plan when the words ask something a clock does not show (which unit) or it does not agree with the answer. */
  const SM = window.AwsajSM;
  const PC = { o: ['#ffd8b5', '#e07a1f'], g: ['#cdeedb', '#1e8a4c'], p: ['#e6d9fb', '#7b4fd1'], b: ['#dbe8fb', '#1857b8'] };
  const list5 = n => { const L = []; for (let k = 5; k <= n; k += 5) L.push(k); return L; };
  const say5 = n => { const L = list5(n); return L.length > 7 ? `${L.slice(0, 3).join(', ')} ... ${L[L.length - 1]}` : L.join(', '); };
  const oh = h => ((h + 11) % 12) + 1;
  function timesIn(t) {           // every way a time is written: 7:25, 25 minutes past 7, 25 minutes to 8, half past 7, quarter to 8, 7 o'clock
    const out = [], W = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, eleven: 11, twelve: 12 }, push = (h, m) => { if (h >= 1 && h <= 24 && m >= 0 && m < 60) out.push((h % 12) * 60 + m); };
    const N = '(\\d{1,2}|' + Object.keys(W).join('|') + ')', n = x => W[x] || +x; let m;
    let re = /(\d{1,2})\s?:\s?(\d{2})/g; while ((m = re.exec(t))) push(+m[1], +m[2]);
    re = new RegExp('half past ' + N + '\\b', 'g'); while ((m = re.exec(t))) push(n(m[1]), 30);
    re = new RegExp('quarter past ' + N + '\\b', 'g'); while ((m = re.exec(t))) push(n(m[1]), 15);
    re = new RegExp('quarter to ' + N + '\\b', 'g'); while ((m = re.exec(t))) push(n(m[1]) + 11, 45);
    re = new RegExp('(\\d{1,2})(?: minutes?)? past ' + N + '\\b', 'g'); while ((m = re.exec(t))) push(n(m[2]), +m[1]);
    re = new RegExp('(\\d{1,2})(?: minutes?)? to ' + N + '\\b', 'g'); while ((m = re.exec(t))) if (+m[1] > 0) push(n(m[2]) + 11, 60 - +m[1]);
    re = new RegExp(N + " ?o'?clock", 'g'); while ((m = re.exec(t))) push(n(m[1]), 0);
    return out.map(x => x % 720);
  }
  // the times in the order they are written, with their a.m. / p.m. when it is there: { v (0 to 1439), ap, w }
  function timeList(t) {
    const N = 'one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve'.split('|'), n = x => N.includes(x) ? N.indexOf(x) + 1 : +x, H = '(\\d{1,2}|' + N.join('|') + ')', out = []; let m;
    const re = new RegExp(`(half|quarter|\\d{1,2}(?: minutes?)?) (past|to) ${H}\\b|(\\d{1,2}):(\\d{2})(?: ?([ap])\\.?m)?|\\b${H} ?o'?clock`, 'g');
    while ((m = re.exec(t))) {
      let h, mi, ap = m[6] || '';
      if (m[1]) { mi = m[1] === 'half' ? 30 : m[1] === 'quarter' ? 15 : parseInt(m[1], 10); h = n(m[3]); if (m[2] === 'to') { h += 11; mi = 60 - mi; } } else if (m[4]) { h = +m[4]; mi = +m[5]; } else { h = n(m[7]); mi = 0; }
      if (mi > 59 || h > 24) continue;
      out.push({ v: ap ? (h % 12) * 60 + mi + (ap === 'p' ? 720 : 0) : (h % 24) * 60 + mi, ap, w: m[0], h24: !!m[4] && !ap && (h > 12 || /^0/.test(m[4])) });
    }
    return out;
  }
  const f24 = t => { t = ((t % DAY) + DAY) % DAY; return String(Math.floor(t / 60)).padStart(2, '0') + ':' + String(t % 60).padStart(2, '0'); };
  const ampm = t => clockTxt(t, true).replace(/ (a|p)m$/, ' $1.m.');
  const dot = x => /\.(<\/(span|b)>)?$/.test(x) ? x : x + '.';
  // the claim judged: true / false worked out here, in the word the problem asks for; undefined = not the slide's answer
  const judge = (I, ok) => { const A = SM.lower(I.answer), says = I.tf != null ? I.tf : /^\W*(yes|no)\b/.test(A) ? /^\W*yes/.test(A) : /\b(?:circle )?(true|false)\b/.test(A) ? /true/.test(A) : / is (wrong|not right)/.test(I.low) ? false : null; return says == null || says !== ok ? undefined : I.tf == null && /yes|no\b/.test(A) && !/true|false/.test(A) ? (ok ? 'Yes' : 'No') : !/true|false/.test(A + I.low) ? (ok ? 'Right' : 'Wrong') : ok ? 'True' : 'False'; };
  const isClaim = I => /true or false|circle true|is (he|she|[a-z]+) (right|correct)|(says|thinks|said)\s*:?\s*"/.test(I.low);
  const past = (t, to) => { const h = h12(t), m = t % 60; return !m ? `${h} o'clock` : m === 30 ? `half past ${h}` : m === 15 ? `quarter past ${h}` : m === 45 ? `quarter to ${oh(h + 1)}` : m < 30 ? `${m} minutes past ${h}` : m % 5 && !to ? `${m} minutes past ${h}` : `${60 - m} minute${m === 59 ? '' : 's'} to ${oh(h + 1)}`; };
  // the word the problem itself uses for the time (its answer first), so the last step says what the class writes
  const wordsFor = (t, I) => {
    const Q = I.low.replace(/count (back )?(from|to)[^.]*\./g, ' '), A = SM.lower(I.answer), all = SM.lower(I.how.join(' ; ') + ' ; ' + I.tp), tw = /half past|quarter (past|to)|minutes? (past|to)|\d (past|to) \d|o'?clock|past \./, dg = /\d:\d\d/;
    if (/digital/.test(Q) || dg.test(Q) && !tw.test(Q)) return clockTxt(t, false);
    if (I.exact && (tw.test(A) || dg.test(A))) return dg.test(A) && !(tw.test(A) && A.search(tw) < A.search(dg)) ? clockTxt(t, false) : past(t, /to \d/.test(A));
    if (dg.test(Q)) return clockTxt(t, false);
    if (tw.test(Q)) return past(t);
    return dg.test(all) && !(tw.test(all) && all.search(tw) < all.search(dg)) ? clockTxt(t, false) : past(t, /[1-9]( minutes?)? to \d/.test(all) && !/\d minutes? past/.test(all));
  };
  function planOf(s, I) {
    if (!I) return null;
    const { y, o, g, a } = SM, Q = I.low, A = SM.lower(I.answer), t = s.ts[0], h = h12(t), m = t % 60, two = s.ts.length > 1;
    const T0 = { hh: t, mm: t % 60 };
    if (/^\s*(your turn|make)/.test(Q) && !I.answer) return null;
    const xp = morePlan(s, I); if (xp !== undefined) return xp;
    if (!s.endQ) { const dp = dayPlan(s, I); if (dp) return dp; }
    // hours in a day
    if (/hours?.{0,12}in (1|a|one) day|1 day|new day starts|24 hours|a day is|hour hand goes a?round/.test(Q) && !/how long|unit/.test(Q) && I.ans.concat(TK.numsIn(I.how.join(' ')), TK.numsIn(I.tp)).includes(24) && !/week|\b[2-9] days/.test(Q)) {
      const cl = isClaim(I) ? (Q.replace(/^.*?(says|false)/, '').match(/(\d+) hours/) || Q.match(/(\d+) hours/) || [])[1] : '', jd = cl ? judge(I, +cl === 24) : ''; if (jd === undefined) return null;
      return { kind: 'day', eq: d => cl ? `${EQ('1 day is ' + cl + ' hours')}${TK.EQ.a(jd, d)}` : `${EQ('Hours in 1 day')}${TK.EQ.a('24', d)}`, steps: [
        { say: 'Start at 12 at night: midnight.', D: { ...T0, hh: 720, mm: 0, on: 'hm', note: 'Midnight' } },
        { say: `The short hand goes around 1 time: ${o('12 hours')}. Now it is noon.`, D: { hh: 720, mm: 0, on: 'hm', sw: [{ h: 1, a: 0, b: 360, c: 'o' }], note: '12 hours' }, turn: { h: 1 } },
        { say: `It goes round 1 more time: ${g('12 hours')}. It is midnight again.`, D: { hh: 720, mm: 0, on: 'hm', sw: [{ h: 1, a: 0, b: 360, c: 'g' }], note: '12 + 12' }, turn: { h: 1 } },
        { say: `12 + 12 = ${cl ? '24 hours' : a('24 hours')}.${cl ? ` ${+cl === 24 ? '' : `A day is not ${cl} hours. `}${a(jd)}.` : ''}` + SM.end('The short hand goes around 2 times each day.', '<b>1</b> day is <b>24</b> hours.'), D: { hh: 720, mm: 0, on: 'hm', sw: [{ h: 1, a: 0, b: 360, c: 'g' }], note: '12 + 12 = 24', ans: 1 } }] };
    }
    if (!timeList(Q).length) {
      const part = /three.quarters of an hour|3\/4 (of an )?hour/.test(Q) ? 45 : /half (of )?an hour|1\/2 (of an )?hour|half hour/.test(Q) ? 30 : /quarter of an hour|1\/4 (of an )?hour/.test(Q) ? 15 : /minutes (are )?(there )?in (1|an|a|one) (full |whole )?hour|1 hour ?(=|:|is)|count in 5s (a?round|round) the clock/.test(Q) ? 60 : 0;
      const hrs = (Q.match(/minutes (?:are )?(?:there )?in ([23]) hours|([23]) hours ?(?:=|is)/) || []).slice(1).find(Boolean);
      if (hrs && !part && SM.agrees(I, hrs * 60)) {
        const T = hrs * 60, L = Array.from({ length: +hrs }, (_, i) => (i + 1) * 60);
        return { kind: 'hour', eq: d => `${EQ(hrs + ' hours')}${TK.EQ.a(T + ' minutes', d)}`, steps: [
          { say: 'Start with the long hand on 12.', D: { hh: 0, mm: 0, on: 'm' } },
          ...L.map((v, i) => ({ say: `${i ? '1 more turn' : '1 full turn'} is 1 hour: ${i ? (i === 1 ? g : o)('+ 60 minutes') : o('60 minutes')}.`, D: { hh: 0, mm: 0, on: 'm', sw: [{ a: 0, b: 360, c: 'ogo'[i] }], note: i ? L.slice(0, i + 1).map(() => 60).join(' + ') : '60 minutes' }, turn: { from: 0, to: 60 } })),
          { say: `${L.map(() => 60).join(' + ')} = ${T}. ${hrs} hours is ${a(T + ' minutes')}.` + SM.end('Each full turn of the long hand is 60 minutes.', `<b>${hrs}</b> hours is <b>${T}</b> minutes.`), D: { hh: 0, mm: 0, on: 'm', sw: [{ a: 0, b: 360, c: 'ogo'[hrs - 1] }], note: T + ' minutes', ans: 1 } }] };
      }
      if (part && !/seconds/.test(Q) && (SM.agrees(I, part) || new RegExp('(^|\\D)' + part + ' minutes').test(A))) {
        const cl = isClaim(I) ? (Q.match(/(\d+) minutes/) || [])[1] : '', jd = cl ? judge(I, +cl === part) : ''; if (jd === undefined) return null;
        const nm = { 60: '1 hour', 30: 'Half an hour', 45: '3 quarters of an hour', 15: 'A quarter of an hour' }[part], k = part / 5;
        return { kind: 'hour', eq: d => cl ? `${EQ(nm + ' is ' + cl + ' minutes')}${TK.EQ.a(jd, d)}` : `${EQ(nm)}${TK.EQ.a(part + ' minutes', d)}`, steps: [
          { say: part === 60 ? 'Start with the long hand on 12.' : part === 30 ? 'Start on 12. Half an hour is halfway round.' : `Start on 12. A quarter is 1 of 4 equal parts of the clock.`, D: { hh: 0, mm: 0, on: 'm', cut: part < 60 ? (part === 30 ? 2 : 4) : 0 } },
          { say: `Turn the long hand to ${o(part === 60 ? '12 again' : k)}. Each number is 5 minutes.`, D: { hh: 0, mm: part % 60, on: 'm', cut: part < 60 ? (part === 30 ? 2 : 4) : 0, sw: [{ a: 0, b: part * 6, c: 'o' }] }, turn: { from: 0, to: part } },
          { say: `Count in 5s: ${say5(part)}.`, D: { hh: 0, mm: part % 60, on: 'm', sw: [{ a: 0, b: part * 6, c: 'o' }], five: [0, part] } },
          { say: `${nm} is ${cl ? part + ' minutes' : a(part + ' minutes')}.${cl ? ` ${+cl === part ? '' : `It is not ${cl} minutes. `}${a(jd)}.` : ''}` + SM.end(`${k} jumps of 5 is ${part}.`, part === 60 ? '<b>1</b> hour is <b>60</b> minutes.' : `${nm} is <b>${part}</b> minutes.`), D: { hh: 0, mm: part % 60, on: 'm', sw: [{ a: 0, b: part * 6, c: 'o' }], five: [0, part], note: part + ' minutes', ans: 1 } }] };
      }
    }
    if (two) return spanPlan(s, I);
    // one time: read it, or draw the hands
    if (/unit|could be asleep|which one do you|how many (numbers|hours|seconds)|in 1 day|acute|obtuse|which (hand|is the)/.test(Q)) return null;
    const near = SM.lower([I.answer].concat(I.exact ? [] : I.how, I.exact ? [] : [I.tp]).join(' ; ')), which = Q.match(/circle (the|all the) clocks? (?:that|which) shows?/), draws = /draws .{0,20}(half|quarter|o'?clock|\d:\d|past|\bto \d)/.test(Q), draw = !!which || draws || /draw (the|a|both)? ?.{0,12}hands?|set the clock|make the clock|draw both/.test(Q + (Q ? '' : near));
    const T = timeList(Q).filter(x => !x.h24), AT = timesIn(near);
    if (draw) {                    // the time to show is in the words: the set-up's hands may stand on another time
      const sh = timeList((Q.match(/shows? (.*)/) || ['', Q])[1]); if (Q && !sh.length) return null;
      if (Q) return handsPlan(sh[0].v % 720, I, { which, draws, v24: sh[0].h24 ? sh[0].v : null, w: wordsFor(sh[0].v % 720, { ...I, answer: '', exact: false }) });
      return handsPlan(t % 720, I, { w: clockTxt(t, false) });
    }
    const claimT = I.claim ? timesIn(SM.lower(I.claim.say)) : [], claim = I.claim && isClaim(I) ? claimT.includes(t % 720) : null;
    let jd = ''; if (claim !== null) { if (!claimT.length && !/:\d/.test(I.claim.say) && !/minutes to/.test(I.claim.say)) return null; jd = judge(I, claim); if (jd === undefined) { if (/true or false/.test(Q) || claim || !I.ans.some(x => x === m || x === 60 - m)) return null; jd = ''; } }
    const num = I.exact ? I.ans : I.ans.concat(TK.numsIn(near)), byNum = (num.includes(h) && (!m || num.includes(m) || num.includes(60 - m) || /half|quarter/.test(near + Q))) || (num.includes(oh(h + 1)) && m > 30 && /to\b/.test(near + Q) && (num.includes(60 - m) || I.exact || m === 45)) || (I.exact && num.length === 1 && [m, 60 - m].includes(num[0]) && m > 0 && /minutes? (past|to)|past|\bto\b/.test(Q));
    const said = AT.includes(t % 720) || (!(I.exact && AT.length) && (byNum || !I.exact && !AT.length && m > 0 && (num.includes(m) || num.includes(60 - m)) || /the same time/.test(Q) || /all the ways/.test(Q)));
    const asks = !Q || /what time|write the .{0,8}time|read the|circle (the|another|all the) (time|clock|way)|the time\b|half past|quarter|o'?.?clock|minutes? (past|to)|shows?\b|says?:?/.test(Q);
    if (!asks || !said || T.some(x => x.ap) && T.length > 1) return null;
    const isTo0 = !Q && s.dig === 'on' ? clockTxt(t, false) : wordsFor(t, I), ap = apOf(I), dgw = /\d:\d/.test(isTo0), w = isTo0 + (ap && dgw ? ` ${ap}.m.` : ''), isTo = m > 30 && /\bto\b/.test(isTo0), n5 = isTo ? 60 - m : m, r5 = n5 % 5, k = m / 5;
    const lng = m === 0 ? `The long hand points to ${o('12')}: o'clock.` : m === 30 ? `The long hand points to ${o('6')}. It went halfway round: half past.` : m === 15 ? `The long hand points to ${o('3')}. It went a quarter of the way around: quarter past.`
      : m === 45 && isTo ? `The long hand points to ${g('9')}. A quarter is left: quarter to.` : isTo ? `The long hand is on the left: minutes to. ${n5 < 5 ? `Count the small marks back from 12: ${g(Array.from({ length: n5 }, (_, i) => i + 1).join(', '))}` : `Count back from 12 in 5s: ${g(say5(n5 - r5))}${r5 ? `, then ${r5} more: ${g(n5 + ' minutes')}` : ''}`}.`
        : m % 5 ? (m < 5 ? `Count the small marks from 12: ${o(Array.from({ length: m }, (_, i) => i + 1).join(', '))}.` : `Count in 5s from 12: ${say5(m - m % 5)}, then ${m % 5} more: ${o(m + ' minutes')}.`) : `Count from 12 to the long hand in 5s: ${o(say5(m))}.`;
    const sweep = m ? [isTo ? { a: m * 6, b: 360, c: 'g' } : { a: 0, b: m * 6, c: 'o' }] : [], five = m === 0 || m === 15 || m === 30 || (m === 45 && isTo) ? null : isTo ? [60, m + r5] : [0, m - m % 5];
    const sh = !m ? `It points to ${y(h)}.` : isTo ? `It is ${m >= 45 ? 'nearly at' : 'going to'} ${y(oh(h + 1))}. So we say "to ${oh(h + 1)}".` : `It is past ${y(h)}, not yet at ${oh(h + 1)}.`;
    const clue = (Q.match(/just after midnight|dark|morning|evening|night|afternoon/) || [])[0], no = jd && !claim ? (/\d:7|5:75/.test(I.claim.say) ? '' : ` ${I.claim.who} is wrong.`) : jd ? ` ${I.claim.who} is right.` : '';
    const fin = `${ap && dgw && clue ? `It is ${clue === 'dark' ? 'dark' : clue}, so ${ap}.m. ` : ''}${dot(`It is ${jd ? w : a(w)}`)}${jd ? `${jd === 'Wrong' ? ` ${I.claim.who} is ${a('wrong')}.` : `${no} ${a(jd)}.`}` : /^\W*no\b/.test(SM.lower(I.answer)) ? ` ${a('No')}.` : ''}` + SM.end(!m ? 'On 12, the long hand has 0 extra minutes.' : isTo ? 'The left side tells how many minutes are left.' : m === 30 ? 'Half of 60 minutes is 30 minutes.' : r5 ? 'Numbers are 5 minutes. Small marks are 1 minute.' : 'Each number on the clock is 5 minutes.', dot(`It is <b>${w}</b>`));
    const same = /the same/.test(Q) && T.length === 2 && T[0].v % 720 === T[1].v % 720 && /same/.test(A), both = /^\W*both/.test(SM.lower(I.answer)), ways = (/all the ways/.test(Q) || both) && T.filter(x => x.v % 720 === t % 720).map(x => x.w);
    const dg = ap && dgw ? w : clockTxt(t, s.ap), E = d => jd ? `${EQ(I.claim.who + (jd === 'Wrong' ? ' is' : ' is right?'))}${TK.EQ.a(jd, d)}` : `${EQ('The time')}${TK.EQ.a(w, d)}`;
    return { kind: 'read', eq: E, steps: [
      { say: 'The short hand tells the hour. ' + sh, D: { hh: t, mm: m, on: 'hm', lit: 'h' } },
      { say: lng, D: { hh: t, mm: m, on: 'hm', lit: 'm', sw: sweep, five } },
      { say: same ? `${T[0].w} and ${T[1].w}: the long hand is on ${k} for both. It is ${a('the same')} time.` + SM.end('Half way around is 30 minutes.', `<b>${T[0].w}</b> is <b>${T[1].w}</b>.`) : ways && ways.length > 1 ? `${both ? `${ways[0]} is the same as ${ways[1]}. ${a('Both')} are correct.` : `It is ${ways.map(x => a(x)).join(' and ')}.`}` + SM.end(both ? `${m} + ${60 - m} = 60 minutes.` : 'A quarter of 60 minutes is 15 minutes.', `<b>${ways[0]}</b> is <b>${ways[1]}</b>.`) : fin, D: { hh: t, mm: m, on: 'hm', sw: sweep, five, dig: s.dig === 'off' ? w : dg, digA: 1, ans: 1 } }] };
  }
  function handsPlan(t, I, o0) {
    const { y, o, g, a } = SM, h = h12(t), m = t % 60, k = m / 5, w = o0.w || wordsFor(t, I), isTo = m > 30 && /\bto\b/.test(w), n5 = isTo ? 60 - m : m, r5 = n5 % 5, which = o0.which;
    const near = SM.lower(I.answer + (I.exact ? '' : ' ; ' + I.how.join(' ; ') + ' ; ' + I.tp)), AT = timesIn(near);
    if (I.exact && AT.length && !AT.includes(t) && !o0.draws) return null;
    const sweep = m ? [isTo ? { a: m * 6, b: 360, c: 'g' } : { a: 0, b: m * 6, c: 'o' }] : [], five = isTo ? [60, m + r5] : m >= 5 ? [0, m - m % 5] : null;
    const hw = !m ? `The short hand points right to ${y(h)}.` : `The short hand is ${m >= 45 ? 'nearly at ' + oh(h + 1) : m === 30 ? `halfway between ${h} and ${oh(h + 1)}` : m > 30 ? `between ${h} and ${oh(h + 1)}, nearer ${oh(h + 1)}` : m <= 15 ? 'just past ' + h : `between ${h} and ${oh(h + 1)}, nearer ${h}`}.`;
    let jd = ''; if (o0.draws) { jd = judge(I, I.tf === true); if (jd === undefined) return null; }
    const pick = which && I.exact && /^\W*(?:circle )?[a-f](\W+(?:and )?[a-f])*\W*$/i.test(I.answer) ? I.answer.replace(/^circle |\.$/gi, '') : ''; if (which && which[1] === 'all the' && !pick) return null;
    return { kind: 'hands', eq: d => jd ? `${EQ(jd === 'Wrong' ? 'The drawing is' : 'Drawn right?')}${TK.EQ.a(jd, d)}` : o0.dig ? `${EQ(w)}${TK.EQ.a(o0.dig, d)}` : `${EQ('Show')}${TK.EQ.g(w)}`, steps: [
      { say: o0.v24 != null ? `We want ${y(f24(o0.v24))}. ${o0.v24 >= 780 ? `${Math.floor(o0.v24 / 60)} − 12 = ${h}: ` : ''}that is ${ampm(o0.v24)} Start on 12.` : `We want ${y(w)}. Start with the long hand on 12.`, D: { hh: t, mm: 0, on: 'm', want: w } },
      { say: !m ? `O'clock: the long hand stays on ${o('12')}.` : isTo ? `Count back from 12: ${n5 < 5 ? n5 + ' small marks' : say5(n5 - r5) + (r5 ? `, then ${r5} small mark${r5 > 1 ? 's' : ''}` : '')}. The long hand goes ${r5 ? 'there' : 'to ' + g(k)}.` : m % 5 ? `Turn it to ${m} minutes: ${o(`${m < 5 ? '' : `${m - m % 5} is on the ${Math.floor(k)}, then `}${m % 5} small mark${m % 5 > 1 ? 's' : ''}`)}.` : `Count in 5s to ${m}: the long hand goes to ${o(k)}.`, D: { hh: t, mm: m, on: 'm', sw: sweep, five, want: w }, turn: isTo ? { from: 60, to: m } : { from: 0, to: m } },
      { say: hw + (jd ? ` Check the drawing: ${I.tf ? 'it is the same.' : 'its hands are not like this.'} ${a(jd)}.` : pick ? ` Circle ${a(pick)}.` : ` This is ${a(o0.dig || w)}.`) + SM.end(!m ? "At o'clock the long hand is on 12." : 'The short hand moves too, slowly.', `Long hand on <b>${m % 5 ? m + ' minutes' : k || 12}</b>.`), D: { hh: t, mm: m, on: 'hm', sw: sweep, five, want: o0.dig || w, ans: 1 }, turn: { h0: 1 } }] };
  }
  // a.m. or p.m. when the problem or its answer names only one of them
  const apOf = I => { const f = t => { const p = /p\.?m\b/.test(t), a = /a\.?m\b/.test(t); return p !== a ? (p ? 'p' : 'a') : ''; }, A = SM.lower(I.answer); return f(I.exact ? A.replace(/\(.*?\)/g, '') : SM.lower(I.how[I.how.length - 1] || '')) || f(I.low); };
  /* the time between, the end time: whole turns of the long hand (1 turn = 1 hour), on to 12, then the rest */
  function spanPlan(s, I) {
    const { y, o, g, a } = SM, Q = I.low, A = SM.lower(I.answer), near = A + (I.exact ? '' : ' ; ' + SM.lower(I.how.join(' ; ') + ' ; ' + I.tp)), cl = isClaim(I);
    if (/a\.?m\.? or p\.?m|earliest|later than|convert .*(turn|mass)|\bturns?\b|every \d|next \d|:00 is:|unit|(?:timetable|schedule).*(find the time|find when|next bus|not stop|circle the train|latest)|how long is he|which/.test(Q)) return null;
    const L = timeList(Q); let t = s.ts[0], D = s.ts[1] - s.ts[0]; while (D <= 0) D += s.ap ? DAY : 720; if (D > 720) return null; if (D === 720) return null;
    // a.m. / p.m. from the words, also when the set-up leaves them out; a 24-hour time stays a 24-hour time
    const h24 = L.some(x => x.h24), LA = L.concat(timeList(near)).filter(x => x.ap), s0 = LA.find(x => x.v % 720 === t % 720), z0 = LA.find(x => x.v % 720 === (t + D) % 720), ap = !!(s0 || z0 || s.ap);
    const f0 = h24 && L.find(x => x.h24 && x.v % 720 === t % 720);
    if (s0) t = s0.v; else if (z0) t = ((z0.v - D) % DAY + DAY) % DAY; else if (f0) t = f0.v;
    const in24 = !!f0 || (h24 && !ap), out24 = /24.?hour (clock|time)/.test(Q) && !/12.?hour/.test(Q), out12 = /12.?hour/.test(Q), end = t + D, m = t % 60;
    const wd = !in24 && !ap && !out24 && !out12 && /o.?clock|half past|quarter (past|to)/.test(SM.lower(I.answer)), txt = v => wd ? past(v % 720) : clockTxt(v, false);      // an answer in words (6 o'clock): the tool says its times in words too
    const S = v => in24 ? f24(v) : ap ? ampm(v) : txt(v), out = v => out24 ? f24(v) : out12 || ap ? ampm(v) : in24 ? f24(v) : txt(v), short = v => in24 ? f24(v) : txt(v);
    const dura = /how long|from \S+ to \S+ is minutes|how many (minutes|hours)|duration|find the minutes|how much time/.test(Q), endAsk = s.endQ || !dura && /(end|finish|arriv\w*|what) time|time is it|\blater\b|minutes? after|hours? after|time (is|will|does|it)|lasts? |ends? at _|stops at|comes out at|takes? |reads? for|\+ ?\d+ min/.test(Q);
    const startAsk = !dura && /(find|circle|write|what is|draw) the start(ing)? time|when did .* (start|begin|leave)|what time did .* (start|begin|leave)|(minutes?|hours?) (before|earlier|early)/.test(Q);
    if (startAsk) return backPlan({ ...s, ts: [t, end] }, I, D, S);
    if (L.length > 3 && /<|>/.test(Q)) return twoSpans(L, I);
    if (new Set(L.map(x => x.v % 720)).size > 2 && cl) return null; if (L.length > 4 && !dura && (!I.opts.length || /bus|train/.test(Q))) return null;
    if (/in digits/.test(Q)) return L.some(x => x.v === t % 720) ? handsPlan(t % 720, I, { w: past(t % 720), dig: clockTxt(t, false) }) : null;
    const H = Math.floor(D / 60), parts = []; let at = t;
    let r = D - H * 60;   // the minutes first, then the whole hours: the smallest unit goes first
    if (r) { const to12 = 60 - at % 60, c = 'og'; let i = 0;
      if (r > to12 && at % 60) { parts.push({ d: to12, c: c[i++], to: 12 }); at += to12; r -= to12; }
      const up = (5 - at % 5) % 5; if (up && r > up && parts.length < 2) { parts.push({ d: up, c: c[i++] }); at += up; r -= up; }
      if (r) { parts.push({ d: r, c: c[Math.min(i, 1)] }); at += r; } }
    if (H) { parts.push({ d: H * 60, turn: H, c: 'p' }); at += H * 60; }
    if (!parts.length || parts.length > 3) return null;
    // the claim: the end time or the number of minutes that was said
    let jd = '', said = '', ok;
    if (cl) { const c = SM.lower(I.claim ? I.claim.say : Q), tm = (c.match(/ends? at (\d{1,2}:\d{2})/) || [])[1], mn = (c.match(/(\d+) minutes/) || [])[1]; if (tm) { said = tm; ok = tm === clockTxt(end, false) || tm === f24(end); } else if (mn) { said = mn + ' minutes'; ok = +mn === D; } else return null;
      jd = judge(I, ok); if (jd === undefined) return null; }
    else ok = endAsk ? timesIn(near).includes(end % 720) || SM.agrees(I, [h12(end), end % 60].filter(x => x)) : I.ans.includes(D) || (H && SM.agrees(I, D % 60 ? [H, D % 60] : H)) || (!I.exact && SM.agrees(I, D));
    if (!jd && !ok) return null;
    const askEnd = jd ? /:/.test(said) : endAsk, useMin = !askEnd && (jd || I.ans.includes(D) || D < 60 || /how many minutes|find the minutes|minutes from/.test(Q)), mw = n => `${n} minute${n === 1 ? '' : 's'}`, one = x => x >= 60 && x % 60 === 0 && !useMin ? W2.plural(x / 60, 'hour') : mw(x);
    const col = { o, g, p: x => `<span class="dm-p">${x}</span>` }, tot = useMin ? one(D) : minsTxt(D), ansT = askEnd ? out(end) : tot, hand = v => v % 60 ? (v % 5 ? `at ${v % 60} minutes` : `on ${v % 60 / 5}`) : 'on 12';
    const st = [{ say: `Start at ${y(S(t))}. The long hand is ${hand(t)}.${askEnd && D >= 60 && !/hour/.test(Q) ? ` ${D} minutes is ${minsTxt(D)}.` : ''}`, D: { hh: t, mm: m, on: 'hm', dig: S(t) } }].map(x => ({ ...x, say: dot(x.say.replace(/\.m\.<\/span>\. /, '.m.</span> ')) }));
    const nT = /(minutes?|hours?) (after|later)|^\W*[\d:]+ \+/.test(Q) ? 'time' : 'end time', bf = dura && /then/.test(Q) && L[0] && L[0].v % 720 !== t % 720 && +(Q.match(/(\d+) minutes/) || [])[1]; if (bf && (L[0].v + bf) % 720 === t % 720) st[0].say = `First, ${clockTxt(L[0].v, false)} and ${bf} minutes more is ${y(S(t))}. Start there.`;
    let cur = t, sw = [];
    parts.forEach((p, i) => { const f = cur, lst = i === parts.length - 1; cur += p.d; const n = p.turn ? { a: (f % 60) * 6, b: (f % 60) * 6 + 360, c: p.c, d: p.d } : { a: (f % 60) * 6, b: (f % 60) * 6 + p.d * 6, c: p.c, d: p.d }; sw = p.turn ? [n] : sw.filter(x => x.b - x.a < 360).concat([n]);
      st.push({ say: (p.turn ? `${p.turn} full turn${p.turn > 1 ? 's' : ''} of the long hand: ${col[p.c](`${i ? '+ ' : ''}${one(p.d)}`)}.` : `Turn the long hand ${p.to === 12 ? 'on to 12' : cur % 5 ? `to ${mw(cur % 60)}` : `to ${cur % 60 ? cur % 60 / 5 : 12}`}: ${col[p.c](`${i ? '+ ' : ''}${one(p.d)}`)}.`) + (askEnd && lst ? '' : dot(` It is ${short(cur)}`)),
        D: { hh: cur, mm: cur % 60, on: 'hm', sw: sw.slice(), dig: askEnd && lst ? '?' : short(cur) }, turn: { from: f, to: cur } }); });
    const sum = parts.length > 1 ? parts.map(p => p.d).join(' + ') : '', last = st[st.length - 1], cv = askEnd && ((out24 && !in24) || (out12 && in24));
    const how = cv ? (out24 ? (end % DAY >= 780 ? 'After noon, add 12 to the hour. ' : end % DAY < 60 ? 'The hour after midnight is 00. ' : '') : (end % DAY >= 780 ? 'More than 12: take away 12, p.m. ' : '')) : '';
    const ansS = askEnd ? (cv ? `It ends at ${dot(out24 ? ampm(end) : f24(end))} ${how}` : `The long hand is ${hand(end)}. `) + (jd ? `The ${nT} is ${dot(ansT)} ${ok ? '' : `It is not ${said}. `}${a(jd)}.` : dot(`The ${nT} is ${a(ansT)}`)) : `${sum && (useMin || D < 60) ? `Add the turns: ${sum} = ` : 'In all: '}${jd ? `${tot}. ${ok ? '' : `It is not ${said}. `}${a(jd)}` : a(tot)}.`;
    st.push({ say: ansS + SM.end(askEnd ? `${sum && D < 60 ? sum + ' = ' + D + ' minutes. ' : ''}We counted on from the start time.` : 'We counted on from the start to the end.', askEnd ? dot(`${nT === 'time' ? 'Now it is' : 'It ends at'} <b>${ansT}</b>`) : `It lasts <b>${tot}</b>.`),
      D: { ...last.D, dig: askEnd ? ansT : short(end), note: askEnd ? '' : tot, ans: 1, digA: askEnd } });
    const e0 = `${TK.EQ.g(S(t))}`;
    return { kind: 'span', end: askEnd, eq: d => jd ? `${EQ(`${I.claim ? I.claim.who + ' is right?' : said}`)}${TK.EQ.a(jd, d)}` : askEnd ? `${e0}${TK.EQ.op('+')}${TK.EQ.g(minsTxt(D))}${TK.EQ.op('=')}${TK.EQ.a(ansT, d)}` : `${e0}<span class="eq-op">to</span>${TK.EQ.g(S(end))}${TK.EQ.op('=')}${TK.EQ.a(tot, d)}`, steps: st };
  }
  // two durations compared: each one a sweep on the same clock
  function twoSpans(L, I) {
    const { y, o, g, a } = SM, d = i => L[2 * i + 1].v - L[2 * i].v, p = d(0), q = d(1), c = p > q ? '>' : p < q ? '<' : '=', nm = i => `${clockTxt(L[2 * i].v, false)} to ${clockTxt(L[2 * i + 1].v, false)}`;
    if (!(p > 0 && q > 0 && p < 60 && q < 60) || (I.exact && !I.answer.includes(c))) return null;
    const sw = (i, k) => ({ a: (L[2 * i].v % 60) * 6, b: (L[2 * i].v % 60) * 6 + d(i) * 6, c: k, d: d(i) });
    return { kind: 'span', eq: x => `${TK.EQ.g(p + ' minutes')}${TK.EQ.a(c, x)}${TK.EQ.g(q + ' minutes')}`, steps: [
      { say: `Start at ${y(clockTxt(L[0].v, false))}. Then find each duration.`, D: { hh: L[0].v, mm: L[0].v % 60, on: 'hm', dig: clockTxt(L[0].v, false) } },
      { say: `${nm(0)}: the long hand turns ${o(p + ' minutes')}.`, D: { hh: L[1].v, mm: L[1].v % 60, on: 'hm', sw: [sw(0, 'o')], note: p + ' minutes' }, turn: { from: L[0].v, to: L[1].v } },
      { say: `${nm(1)}: the long hand turns ${g(q + ' minutes')}.`, D: { hh: L[3].v, mm: L[3].v % 60, on: 'hm', sw: [sw(1, 'g')], note: q + ' minutes' }, turn: { from: L[2].v, to: L[3].v } },
      { say: `${o(p)} is ${c === '=' ? 'the same as' : c === '>' ? 'more than' : 'less than'} ${g(q)}. Write ${a(c)}.` + SM.end('More minutes is a longer duration.', `<b>${p}</b> minutes ${c === '=' ? 'equals' : c === '>' ? 'is longer than' : 'is shorter than'} <b>${q}</b> minutes.`), D: { hh: L[3].v, mm: L[3].v % 60, on: 'hm', sw: [sw(1, 'g')], note: `${p} ${c} ${q}`, ans: 1 } }] };
  }
  /* the other questions a clock can show: turns, the 24-hour clock, times in order, the hands and the numbers, seconds,
     which is longer, the angle between the hands. undefined = not one of these; null = one of these, but it does not fit */
  const TURN = ['', 'a quarter turn', 'a half turn', 'a three-quarter turn', 'a full turn'];
  function morePlan(s, I) {
    const { y, o, g, a } = SM, Q = I.low, A = SM.lower(I.answer), near = A + (I.exact ? '' : ' ; ' + SM.lower(I.how.join(' ; ') + ' ; ' + I.tp)), t = s.ts[0], two = s.ts.length > 1, L = timeList(Q.replace(/a\.m\.\s*p\.m\.12 mid.*?midnight/g, ' ')), cl = isClaim(I);
    const pic = (v, x) => ({ hh: v, mm: v % 60, on: 'hm', ...x });
    // ---- turns of the long hand
    if (/\bturns?\b|degrees|°/.test(Q) && !/your turn|angle between/.test(Q)) {
      if (/a quarter turn = |and .{0,6}then|do they end|right angles|2\. then|same place|sort|counterclockwise\?/.test(Q) || (Q.match(/makes? a/g) || []).length > 1) return null;
      const nums = Q.match(/from (\d+) to (\d+)/), D = two ? ((s.ts[1] - s.ts[0]) % 60 + 60) % 60 || 60 : 0, words = near.match(/three.quarter|quarter|half|full/) , said = (Q.match(/(\d) quarter turns/) || [])[1];
      const T = said ? +said : nums ? (((+nums[2] - +nums[1]) % 12 + 12) % 12 || 12) / 3 : D ? D / 15 : { half: 2, quarter: 1, 'three-quarter': 3, full: 4 }[(Q.match(/(three-quarter|quarter|half|full) turn/) || [])[1]] || 0, from = nums ? (+nums[1] % 12) * 5 : /faces? (north|east|south|west)/.test(Q) ? ['north', 'east', 'south', 'west'].indexOf(Q.match(/faces? (north|east|south|west)/)[1]) * 15 : t % 60; if (![1, 2, 3, 4].includes(T)) return null;
      const deg = /degrees|°/.test(Q) && !/which way|draw/.test(Q), face = /face|north|east/.test(Q), way = ((from / 15 + T) % 4 + 4) % 4, dir = ['north', 'east', 'south', 'west'], arr = ['up', 'right', 'down', 'left'];
      if (from % 15 || (/counterclockwise/.test(A) && !/^\W*clockwise/.test(A)) || /counterclockwise/.test(Q) && !/clockwise counterclockwise/.test(Q)) return null;
      const askFace = face && /which way|faces? now/.test(Q), askArr = /draw/.test(Q), askDir = /direction of the turn/.test(Q) && /circle/.test(Q), nm = TURN[T], key = nm.replace(/^a | turn$/g, '');
      if (deg ? !I.ans.concat(I.exact ? [] : TK.numsIn(near)).includes(T * 90) : askFace ? !new RegExp('\\b' + dir[way] + '\\b').test(near) : askArr ? !near.includes(arr[way]) : askDir ? !/^\W*clockwise/.test(A) : said ? !/true|false/.test(A) : !(words && words[0].replace('three quarter', 'three-quarter') === key)) return null;
      const cN = said && (Q.match(/make an? (half|full|three-quarter) turn/) || [])[1], jd = said ? judge(I, cN === key) : ''; if (jd === undefined) return null;
      const cs = 'ogpb', wed = n => Array.from({ length: n }, (_, i) => ({ a: from * 6 + i * 90, b: from * 6 + (i + 1) * 90, c: cs[i], n: i + 1 })), P = x => ({ hh: 0, on: 'm', cut: 4, nesw: face, ...x });
      const st = face ? `Start facing ${y(dir[from / 15])}.` : nums ? `Start with the long hand on ${y(nums[1])}.` : `The hand starts pointing ${y(arr[from / 15])}. 1 of the 4 equal parts is a quarter turn.`;
      const cnt = Array.from({ length: T }, (_, i) => i + 1), end = (from + T * 15) % 60, dg = cnt.map(() => 90).join(' + '), ans = deg ? T * 90 + '°' : askFace ? dir[way] : askArr ? arr[way] : askDir ? 'clockwise' : nm;
      const fin = deg ? `Each quarter turn is 90°. ${T > 1 ? dg + ' = ' : 'So it turns '}${a(ans)}.` : askFace ? `Now the face is to the ${a(ans)}.` : askArr ? `Now the arrow points ${a(ans)}.` : askDir ? `The hands of a clock turn this way: ${a('clockwise')}.` : said ? `${T} quarters is ${nm}. ${a(jd)}.` : `${T > 1 ? `${T} quarters is` : '1 of 4 equal parts is'} ${a(nm)}${/direction/.test(Q) ? `, ${a('clockwise')}` : ''}.`;
      return { kind: 'turn', eq: d => deg ? `${EQ(T + ' × 90°')}${TK.EQ.a(ans, d)}` : `${EQ(said ? T + ' quarters is a ' + cN + ' turn' : askFace ? 'Now facing' : askArr ? 'The arrow points' : 'The turn')}${TK.EQ.a(said ? jd : ans, d)}`, steps: [
        { say: st, D: P({ mm: from }) },
        { say: `Turn clockwise${nums ? ' to ' + nums[2] : ''}. ${T > 1 ? `Count the quarters: ${o(cnt.join(', '))}.` : `It goes round ${o('1 quarter')} of the clock.`}`, D: P({ mm: end, sw: wed(T) }), turn: { from, to: from + T * 15, q: 1 } },
        { say: fin.replace('Now the face is to the', 'Now the way we face is') + SM.end(deg ? '4 quarter turns make 360°.' : T === 2 ? 'Half way round ends the opposite way.' : T === 4 ? 'All 4 quarters end back at the start.' : 'A full turn has 4 equal quarters.', deg ? `${T === 1 ? 'A quarter turn' : nm[0].toUpperCase() + nm.slice(1)} is <b>${T * 90}°</b>.` : askFace ? `${nm[0].toUpperCase() + nm.slice(1)}: now <b>${dir[way]}</b>.` : `<b>${T}</b> quarter${T > 1 ? 's' : ''}: ${nm}.`), D: P({ mm: end, sw: wed(T), note: deg ? T * 90 + '°' : askFace ? dir[way] : askArr ? arr[way] : askDir ? 'clockwise' : nm.replace(/^a /, ''), ans: 1 }) }] };
    }
    // ---- to and from the 24-hour clock (one time)
    const is24 = /24.?hour (clock|time)|12.?hour time|midnight is 24:00|"(\d+:\d\d) is \2 ?[ap]\.?m/.test(Q) || L.some(x => x.h24) && /[ap]\.?m/.test(Q);
    if (is24 && !/later|ends? |arrives|lasts|minutes|(?:timetable|schedule)|bus|train/.test(Q)) {
      const mid = /midnight is 24:00/.test(Q), src = mid ? { v: 0, ap: 'a' } : L.find(x => x.ap || x.h24) || L[0] || (s.ap && !two && { v: t, ap: 'a' }); if (!src) return null;
      const to24 = mid || (cl ? !!L[0].ap : !!src.ap), S = to24 ? src : L.find(x => x.h24) || L[0], v = S.v % DAY, H = Math.floor(v / 60), h = h12(v), pm = v >= 720, m2 = String(v % 60).padStart(2, '0'), r24 = f24(v), r12 = ampm(v), ans = to24 ? r24 : r12;
      const alw = /always (add|subtract)/.test(Q); let jd = '';
      if (cl && !alw) { const c = mid ? [{ v: 0 }, { v: -1 }] : timeList(SM.lower(I.claim ? I.claim.say : Q)); if (c.length < 2) return null; jd = judge(I, c[0].v === c[1].v); if (jd === undefined) return null; }
      else if (!alw && !(timeList(near).some(x => to24 ? x.v === v && !x.ap : x.v % 720 === v % 720) || (I.exact ? near : near).includes(to24 ? r24 : clockTxt(v, false)) || /add 12|keep the hour/.test(near))) return null;
      const said = jd === 'False' ? (mid ? '24:00' : (SM.lower(I.claim.say).split(/ is /)[1] || '').replace(/[."]+$/, '').replace(/([ap])\.?m$/, '$1.m.')) : '', giv = to24 ? (mid ? 'midnight' : r12) : r24, end = jd ? `${dot(ans)} ${said ? `It is not ${dot(said)} ` : ''}${a(jd)}.` : dot(a(ans));
      const ring = { p: pm, to: pm ? H - 12 : H };
      const s1 = { say: dot(`The time is ${y(giv)}`) + ` ${to24 ? (pm ? 'It is after noon.' : H ? 'It is before noon.' : 'It is the first hour of the day.') : H > 12 ? `The hour ${H} is more than 12.` : pm ? 'The hour is 12: noon.' : H ? `The hour ${H} is less than 12: before noon.` : 'The hour is 00: just after midnight.'}`, D: pic(v, { dig: giv }) };
      const s2 = { say: pm ? (h === 12 ? `Noon is ${g('12')} on both clocks. It stays 12.` : to24 ? `After noon, keep counting from 12: ${H > 15 ? `13, 14 ... ${g(H)}` : g(Array.from({ length: H - 12 }, (_, i) => 13 + i).join(', '))}. ${h} + 12 = ${g(H)}.` : `Count on from 12 to ${H}. That is ${g(h)} hours after noon: ${H} − 12 = ${g(h)}.`) : h === 12 ? `The day starts at midnight. On the 24-hour clock that hour is ${g('00')}${to24 ? '' : `, and on a 12-hour clock it is ${g('12')}`}.` : `Before noon the hour stays the same: ${g(to24 && H < 10 ? '0' + H : H)}.${to24 && H < 10 ? ' Write 2 digits.' : ''}`, D: pic(v, { ring, dig: giv }) };
      const s3 = { say: `The minutes stay the same: ${m2}. ` + (alw ? (pm ? `So ${giv} is ${a(ans)}. ` : `So ${giv} is ${dot(a(ans))} ${/subtract/.test(Q) ? 'We take away 12 only when the hour is more than 12.' : 'We add 12 only for p.m. hours.'}`) : (to24 ? 'It is ' : `${pm ? 'After' : 'Before'} noon is ${pm ? 'p.m.' : 'a.m.'} It is `) + end) + SM.end(pm ? (h === 12 ? 'Noon is already hour 12 of the day.' : '12 hours have passed by noon.') : 'The 24-hour clock counts hours from midnight.', dot(`${giv} is <b>${ans}</b>`)), D: pic(v, { ring, dig: ans, digA: 1, ans: 1 }) };
      return { kind: '24', eq: d => jd ? `${EQ(I.claim ? I.claim.who + ' is right?' : 'Right?')}${TK.EQ.a(jd, d)}` : `${TK.EQ.g(giv)}${TK.EQ.op('=')}${TK.EQ.a(ans, d)}`, steps: [s1, s2, s3] };
    }
    if (is24 && L.length === 1 && /pm|am/.test(Q) && /is:|= p/.test(Q)) return null;
    // ---- the hands and the numbers
    const parts = (rows, eqL, ans) => ({ kind: 'parts', eq: d => `${EQ(eqL)}${TK.EQ.a(ans, d)}`, steps: rows }), W0 = { hh: t, mm: t % 60, on: 'hm' };
    if (/(which|what).{0,12}(minute|hour) hand|which hand|hand (is )?(long|short)(er)?|hour hand long or short/.test(Q) && !/where|point/.test(Q)) {
      const min = /minute hand|longer/.test(Q), nm = min ? 'minute' : 'hour', ab = min ? 'long' : 'short', ok = new RegExp(min ? 'long|red|minute' : 'short|blue|hour').test(near); if (!ok) return null;
      const lg = 'The long red hand shows the minutes.', sh = 'The short blue hand shows the hour.';
      return parts([{ say: 'A clock has 2 hands. One is long. One is short.', D: { ...W0 } }, { say: min ? sh : lg, D: { ...W0, lit: min ? 'h' : 'm' } }, { say: `${min ? lg : sh} The ${nm} hand is ${a(ab)}.` + SM.end(min ? 'It goes all the way around in 1 hour.' : 'It moves slowly from number to number.', `The <b>${nm}</b> hand is <b>${ab}</b>.`), D: { ...W0, lit: min ? 'm' : 'h', note: `${nm} hand: ${ab}`, ans: 1 } }], `The ${nm} hand is`, ab);
    }
    const wh = Q.match(/at (half past|quarter past|quarter to|(\d+) o'?clock),? where (?:does|is) the minute hand/);
    if (wh) { const n = wh[2] ? 12 : { 'half past': 6, 'quarter past': 3, 'quarter to': 9 }[wh[1]], v = wh[2] ? (+wh[2] % 12) * 60 : (Math.floor(t / 60) % 12) * 60 + n * 5; if (!SM.agrees(I, n)) return null; const f = wh[2] ? '' : n === 6 ? 'halfway round' : n === 3 ? 'a quarter of the way around' : '3 quarters of the way around', X = { hh: v, mm: v % 60 };
      return parts([{ say: `Start with the long hand on ${y('12')}. That is o'clock.`, D: { hh: 0, mm: 0, on: 'm' } }, wh[2] ? { say: `Look for ${wh[2]} o'clock: the short hand points to ${y(wh[2])}.`, D: { ...X, on: 'hm', lit: 'h' } } : { say: `${wh[1][0].toUpperCase() + wh[1].slice(1)}: the long hand goes ${o(f)}.`, D: { ...X, on: 'm', cut: n === 6 ? 2 : 4, sw: [{ a: 0, b: n * 30, c: 'o' }] }, turn: { from: 0, to: n * 5 } }, { say: `The long hand points to ${a(n)}.` + SM.end(wh[2] ? 'On 12, there are 0 extra minutes.' : n === 9 ? 'A quarter is left to the next hour.' : `${n} jumps of 5 is ${n * 5} minutes.`, `${wh[1][0].toUpperCase() + wh[1].slice(1)}: long hand on <b>${n}</b>.`), D: { ...X, on: 'hm', lit: 'm', num: [n], ans: 1 } }], 'The long hand is on', n); }
    const hp = Q.match(/minute hand points to (\d+): how many minutes/);
    if (hp) { const n = +hp[1]; if (!SM.agrees(I, n * 5)) return null; return parts([{ say: `The long hand points to ${y(n)}. Each number is 5 minutes.`, D: { ...W0, mm: n * 5, lit: 'm', num: [n] } }, { say: `Count in 5s from 12: ${o(say5(n * 5))}.`, D: { ...W0, mm: n * 5, sw: [{ a: 0, b: n * 30, c: 'o' }], five: [0, n * 5] } }, { say: `It is ${a(n * 5 + ' minutes')} past.` + SM.end(`${n} jumps of 5 is ${n * 5}.`, `<b>${n}</b> on the clock is <b>${n * 5}</b> minutes.`), D: { ...W0, mm: n * 5, sw: [{ a: 0, b: n * 30, c: 'o' }], five: [0, n * 5], note: n * 5 + ' minutes', ans: 1 } }], 'Minutes past', n * 5); }
    if (/how many numbers/.test(Q) && /clock/.test(Q)) return SM.agrees(I, 12) ? parts([{ say: 'Look at the numbers around the clock.', D: { hh: 0, mm: 0, on: '' } }, { say: `Count them, 1 at a time, from ${y('1')} round to the top.`, D: { hh: 0, mm: 0, on: '', num: Array.from({ length: 12 }, (_, i) => i + 1) } }, { say: `There are ${a('12 numbers')}.` + SM.end('The short hand passes 12 hours in one turn.', 'A clock has <b>12</b> numbers.'), D: { hh: 0, mm: 0, on: '', num: Array.from({ length: 12 }, (_, i) => i + 1), note: '12 numbers', ans: 1 } }], 'Numbers on a clock', 12) : null;
    if (/number is at the (bottom|top)/.test(Q)) { const n = /bottom/.test(Q) ? 6 : 12; return SM.agrees(I, n) ? parts([{ say: `The number at the top is ${n === 12 ? a(12) : y(12)}.`, D: { hh: 0, mm: 0, on: 'm', num: [12] } }, { say: `Go halfway round. The number at the bottom is ${n === 6 ? a(6) : y(6)}.` + SM.end('The bottom is halfway round from the top.', '<b>12</b> at the top, <b>6</b> at the bottom.'), D: { hh: 0, mm: 30, on: 'm', num: [n], ans: 1 }, turn: { from: 0, to: 30 } }], 'The number', n) : null; }
    if (/half ?way between (\d+) and/.test(Q) && !two) { const h = h12(t); if (t % 60 !== 30 || !SM.agrees(I, oh(h + 1)) || !Q.includes('between ' + h)) return null; return parts([{ say: `Look at the short hand. It is past ${y(h)}.`, D: { ...W0, on: 'h', num: [h] } }, { say: `The next number after ${h} is ${a(oh(h + 1))}. The hand is halfway from ${h} to ${oh(h + 1)}.` + SM.end('Half an hour has passed since ' + h + '.', `Half way between <b>${h}</b> and <b>${oh(h + 1)}</b>.`), D: { ...W0, on: 'h', num: [h, oh(h + 1)], ans: 1 } }], `Between ${h} and`, oh(h + 1)); }
    const c5 = Q.match(/count in 5s: (\d+), (\d+),/); if (c5) { const v = +c5[2] + 5; return v <= 60 && v % 5 === 0 && SM.agrees(I, v) ? parts([{ say: `Count in 5s on the clock to ${y(c5[2])}. That is the number ${c5[2] / 5}.`, D: { hh: t, mm: +c5[2], on: 'm', five: [0, +c5[2]], num: [c5[2] / 5] } }, { say: `Go on to the next number: 5 more. ${c5[2]} + 5 = ${a(v)}.` + SM.end('Each number on the clock is 5 minutes more.', `<b>${c5[1]}</b>, <b>${c5[2]}</b>, <b>${v}</b>.`), D: { hh: t, mm: v % 60, on: 'm', five: [0, v], num: [v / 5], one5: 1, ans: 1 }, turn: { from: +c5[2], to: v } }], `${c5[1]}, ${c5[2]}, then`, v) : null; }
    // ---- all the clocks that show quarter past / a time "to" the hour
    const all = Q.match(/circle all the clocks that show (half past|quarter past|quarter to|a time "?to"? the hour)/);
    if (all && !L.length) {
      if (!I.exact || !/^\W*[a-d]\b/i.test(I.answer) || I.answer.length > 14) return null; const k = all[1], pick = I.answer.trim().replace(/\.$/, ''), n = k === 'half past' ? 6 : k === 'quarter past' ? 3 : 9, tt = /hour/.test(k), nm = tt ? '"to" the hour' : k;
      return { kind: 'hands', eq: d => `${EQ(tt ? 'Minutes to' : nm[0].toUpperCase() + nm.slice(1))}${TK.EQ.a(pick, d)}`, steps: [
        { say: `We want clocks that show ${y(nm)}. Start with the long hand on 12.`, D: { hh: 0, mm: 0, on: 'm' } },
        { say: tt ? `On the ${o('left side')} the long hand is on its way to the next hour: minutes to.` : `${n === 6 ? 'Half' : n === 3 ? 'A quarter' : '3 quarters'} of the way around: the long hand points to ${o(n)}.`, D: { hh: 0, mm: n * 5, on: 'm', cut: n === 6 || tt ? 2 : 4, sw: [tt ? { a: 180, b: 360, c: 'o' } : { a: 0, b: n * 30, c: 'o' }] }, turn: { from: 0, to: n * 5 } },
        { say: `Find every clock with the long hand ${tt ? 'on the left side' : 'on ' + n}: ${a(pick)}.` + SM.end(tt ? 'The left side has less than half an hour left.' : 'The short hand can be at any hour.', tt ? 'Left side: minutes <b>to</b>.' : `${nm[0].toUpperCase() + nm.slice(1)}: long hand on <b>${n}</b>.`), D: { hh: 0, mm: n * 5, on: 'm', cut: n === 6 || tt ? 2 : 4, sw: [tt ? { a: 180, b: 360, c: 'o' } : { a: 0, b: n * 30, c: 'o' }], ans: 1 } }] };
    }
    // ---- 60 seconds in 1 minute
    if (/1 minute ?(=|is) ?(\d+ )?seconds|1 minute = (\d+) seconds|seconds (are )?in (1|a|one) minute|59 seconds/.test(Q)) {
      const n59 = /59 seconds/.test(Q), c = (Q.match(/1 minute ?(?:=|is) ?(\d+) seconds/) || [])[1], jd = n59 ? judge(I, false) : c ? judge(I, +c === 60) : ''; if (jd === undefined || !jd && !SM.agrees(I, 60)) return null; const Z = { hh: 0, mm: 0, on: 's' };
      return { kind: 'sec', eq: d => jd ? `${EQ(n59 ? '59 seconds is longer than 1 minute' : `1 minute is ${c} seconds`)}${TK.EQ.a(jd, d)}` : `${EQ('1 minute')}${TK.EQ.a('60 seconds', d)}`, steps: [
        { say: 'This thin hand counts seconds. Start on 12.', D: { ...Z, ss: 0 } },
        { say: `It goes around 1 time in ${o('1 minute')}.`, D: { ...Z, ss: 0, sw: [{ a: 0, b: 360, c: 'o' }] }, turn: { from: 0, to: 60 } },
        { say: `Each number is 5 seconds. Count in 5s: ${say5(60)}.`, D: { ...Z, ss: 0, sw: [{ a: 0, b: 360, c: 'o' }], five: [0, 60] } },
        { say: `1 minute is ${jd ? '60 seconds' : a('60 seconds')}.${jd ? ` ${n59 ? '59 is less than 60.' : +c === 60 ? '' : `It is not ${c}.`} ${a(jd)}.` : ''}` + SM.end('12 jumps of 5 is 60.', '<b>1</b> minute is <b>60</b> seconds.'), D: { ...Z, ss: 0, sw: [{ a: 0, b: 360, c: 'o' }], five: [0, 60], note: '60 seconds', ans: 1 } }] };
    }
    // ---- 1 hour or 1 minute, 1 hour or 24 minutes
    const cmp = (/longer|shorter|compare/.test(Q) || cl) && !L.length && !/sort/.test(Q) ? (Q.match(/\d+ (hour|minute|second)s?/g) || []) : []; if (cmp.length === 2 && cmp[0].replace(/\d+ /, '') !== cmp[1].replace(/\d+ /, '')) {
      const U = /hour/.test(cmp.join()) ? ['hour', 'minute', 'm', 'long hand'] : ['minute', 'second', 's', 'thin hand']; if (!cmp.some(x => x.includes(U[0])) || !cmp.some(x => x.includes(U[1]))) return null;
      const v = x => parseInt(x, 10) * (x.includes(U[0]) ? 60 : 1), hr = cmp.find(x => x.includes(U[0])), mi = cmp.find(x => x.includes(U[1])), p = v(cmp[0]), q = v(cmp[1]), M1 = v(mi), big = '1 ' + U[0], tot = `60 ${U[1]}s`; if (v(hr) !== 60 || M1 >= 60) return null;
      const sg = p > q ? '>' : '<', askS = /<|>|compare/.test(Q), jd = cl ? judge(I, /shorter/.test(Q) ? p < q : p > q) : ''; if (jd === undefined) return null; const ans = askS ? sg : /shorter/.test(Q) ? mi : hr; if (!jd && !near.includes(askS ? sg : ans)) return null;
      const Z = x => ({ hh: 0, mm: U[2] === 'm' ? x % 60 : 0, ss: U[2] === 's' ? x % 60 : 0, on: U[2] });
      return { kind: 'longer', eq: d => jd ? `${EQ(SM.clean((I.claim || { say: 'Right' }).say).replace(/[.]$/, ''))}${TK.EQ.a(jd, d)}` : askS ? `${TK.EQ.g(cmp[0])}${TK.EQ.a(sg, d)}${TK.EQ.g(cmp[1])}` : `${EQ('Longer')}${TK.EQ.a(ans, d)}`, steps: [
        { say: `Start with the ${U[3]} on 12.${U[2] === 's' ? ' It counts seconds.' : ''}`, D: Z(0) },
        { say: `In ${o(mi)} the ${U[3]} moves ${M1 === 1 ? '1 small mark' : M1 % 5 ? M1 + ' small marks' : 'to ' + M1 / 5}.`, D: { ...Z(M1), sw: [{ a: 0, b: M1 * 6, c: 'o' }], note: mi }, turn: { from: 0, to: M1 } },
        { say: `In ${g(big)} it goes all the way around: ${g(tot)}.`, D: { ...Z(0), sw: [{ a: 0, b: 360, c: 'g' }, { a: 0, b: M1 * 6, c: 'o' }], note: tot }, turn: { from: 0, to: 60, i: 0 } },
        { say: `${tot} is more than ${M1}. ${jd ? `${big} is longer. ${a(jd)}.` : askS ? `Write ${a(sg)}.` : `The ${/shorter/.test(Q) ? 'shorter' : 'longer'} time is ${a(ans)}.`}` + SM.end(`${big} is ${tot}.`, `<b>${big}</b> is longer than <b>${mi}</b>.`), D: { ...Z(0), sw: [{ a: 0, b: 360, c: 'g' }, { a: 0, b: M1 * 6, c: 'o' }], note: `${big} is longer`, ans: 1 } }] };
    }
    // ---- the angle between the hands at an o'clock
    if (/angle between the hands/.test(Q)) {
      const h = h12(t) % 12, n = Math.min(h, 12 - h), k = n < 3 ? 'acute' : n === 3 ? 'right' : 'obtuse'; if (t % 60 || !h || n === 6 || !near.includes(k)) return null; const A0 = h * 30, sw = h <= 6 ? { a: 0, b: A0, c: 'g' } : { a: A0, b: 360, c: 'g' }, X = { hh: t, mm: 0, on: 'hm' };
      return { kind: 'angle', eq: d => `${EQ('The angle')}${TK.EQ.a(k, d)}`, steps: [
        { say: `The hands point to ${y(12)} and ${y(h)}. The angle is the space between them.`, D: { ...X, num: [12, h] } },
        { say: `Count the numbers from 12 to ${h}: the hands are ${g(n)} apart.`, D: { ...X, sw: [sw] } },
        { say: `A square corner is 3 numbers apart: ${o('a right angle')}.`, D: { ...X, sw: [sw], sq: h <= 6 ? 1 : -1 } },
        { say: `${n} is ${n < 3 ? 'less than 3. The angle is smaller' : n === 3 ? 'the same as 3. The angle is the same' : 'more than 3. The angle is wider'}: ${a(k)}.` + SM.end(n < 3 ? 'Acute is smaller than a right angle.' : n === 3 ? 'A square corner fits exactly.' : 'Obtuse is wider than a right angle.', `At <b>${h12(t)} o'clock</b> the angle is <b>${k}</b>.`), D: { ...X, sw: [sw], sq: h <= 6 ? 1 : -1, note: k, ans: 1 } }] };
    }
    // ---- in order, who is first (times with no a.m. or p.m.)
    const first = /who .{0,24}first/.test(Q), ord = /order the times/.test(Q);
    if ((first || ord) && L.length > 1 && L.length < 4 && !L.some(x => x.ap || x.h24)) {
      const who = first ? [...I.text.matchAll(/([A-Z][a-z]+) (?:wakes|goes|gets|starts|leaves|arrives|comes)[^.]*\./g)].map(x => x[1]) : [], N = L.map((x, i) => ({ v: x.v, w: past(x.v), who: who[i] })), Z = N.slice().sort((p, q) => p.v - q.v); if (first && who.length !== L.length) return null;
      const res = first ? Z[0].who : Z.map(x => x.w).join(', '), got = timeList(A).map(x => x.v % 720); if (first ? !I.answer.includes(res) && I.exact : got.length && got.join() !== Z.map(x => x.v % 720).join()) return null;
      return { kind: 'order', eq: d => `${EQ(first ? 'First' : 'In order')}${TK.EQ.a(res, d)}`, steps: [
        { say: `Start with the earliest time: ${y(Z[0].w)}.`, D: pic(Z[0].v, { note: '1st: ' + Z[0].w }) },
        ...Z.slice(1).map((x, i) => ({ say: `Turn the hands on. Next is ${(i ? g : o)(x.w)}.`, D: pic(x.v, { sw: x.v - Z[i].v < 60 ? [{ a: (Z[i].v % 60) * 6, b: (Z[i].v % 60) * 6 + (x.v - Z[i].v) * 6, c: i ? 'g' : 'o' }] : [], note: `${['2nd', '3rd'][i]}: ${x.w}` }), turn: { from: Z[i].v, to: x.v } })),
        { say: (first ? `${Z[0].w[0].toUpperCase() + Z[0].w.slice(1)} is before ${Z[1].w}. ${a(res)} is first.` : `In order: ${Z.map(x => a(x.w)).join(', ')}.`) + SM.end('The hands reach the earliest time first.', first ? `<b>${res}</b> is first.` : `First: <b>${Z[0].w}</b>.`), D: pic(Z[Z.length - 1].v, { note: first ? `First: ${res}` : `First: ${Z[0].w}`, ans: 1 }) }] };
    }
    // ---- noon, midnight, a time that comes 2 times each day
    const DB = x => ({ hh: t % 720, mm: t % 60, on: 'hm', ...x }), T = past(t % 720), at2 = [{ v: t % 720, w: clockTxt(t, false) }, { v: t % 720 + 720, w: clockTxt(t, false) }];
    const night = v => v < 300 || v >= 1260 ? 'at night' : v < 720 ? 'in the morning' : v < 1020 ? 'in the afternoon' : 'in the evening';
    if (/circle the 2 times|happens .{0,6}times a day|we cannot tell/.test(Q)) {
      const tell = /cannot tell/.test(Q), n2 = /happens/.test(Q); if (tell ? !/cannot tell/.test(A) : n2 ? !I.ans.includes(2) : !timesIn(A).length && !I.ans.includes(h12(t))) return null;
      const p = night(t % 720), q = night(t % 720 + 720).replace('evening', /night/.test(A + Q) ? 'night' : 'evening').replace('in the night', 'at night');
      return { kind: 'day bar', eq: d => `${EQ(tell ? 'Is it night' : T + ' each day')}${TK.EQ.a(tell ? 'We cannot tell' : '2 times', d)}`, steps: [
        { say: `The clock shows ${y(T)}. The short hand goes around 2 times each day.`, D: DB({ day: [] }) },
        { say: `The first time is ${o(p)}.`, D: DB({ day: at2.slice(0, 1) }) }, { say: `The second time is ${g(q)}.`, D: DB({ day: at2 }) },
        { say: (tell ? `The clock is the same 2 times. ${a('We cannot tell')}.` : n2 ? `${T[0].toUpperCase() + T.slice(1)} comes ${a('2')} times a day. a.m. is ${a(p.replace(/^in the |^at /, ''))}.` : `It shows ${a(`${h12(t)} ${p}`)} and ${a(`${h12(t)} ${q}`)}.`) + SM.end('1 day has 24 hours. The clock shows 12.', `<b>${T}</b> comes <b>2</b> times a day.`), D: DB({ day: at2, dayA: at2.map(x => x.v), ans: 1 }) }] };
    }
    if (t % 720 === 0 && !L.length && /\bnoon\b|midnight|new day|12 at night is/.test(Q) && !/24:00|hours/.test(Q)) {
      const nd = /new day/.test(Q), both = /complete/.test(Q), nn = /circle noon/.test(Q), md = /circle midnight/.test(Q); if (!(nd && /midnight/.test(near) || nd && /circle b/.test(near) || both && /midnight.*noon/.test(A) || nn || md)) return null;
      const d1 = [{ v: 720, w: '12 noon' }], d2 = [{ v: 0, w: '12 midnight' }], ans = nn ? '12 in the day' : md ? '12 at night' : nd ? 'midnight' : '';
      const s2 = { say: `12 in the middle of the day is ${both || nn ? a('noon') : y('noon')}.`, D: DB({ day: d1 }) }, s3 = { say: `12 at night is ${both || md ? a('midnight') : y('midnight')}.${both || md ? '' : ' It is dark.'}`, D: DB({ day: d2.concat(d1) }) };
      return { kind: 'day bar', eq: d => both ? `${EQ('12 at night')}${TK.EQ.a('midnight', d)}` : `${EQ(nd ? 'A new day starts at' : nn ? 'Noon' : 'Midnight')}${TK.EQ.a(ans, d)}`, steps: [
        { say: `The hands are both on ${y('12')}. This comes 2 times each day.`, D: DB({ day: [] }) }, ...(nn ? [s3, s2] : [s2, s3]),
        { say: (nd ? `The day ends at midnight, and a new day starts at ${a('midnight')}.` : both ? `At night: ${a('midnight')}. In the day: ${a('noon')}.` : `So ${nn ? 'noon' : 'midnight'} is ${a(ans)}.`) + SM.end(nd ? 'The day bar starts at midnight.' : 'Noon is in the middle of the day.', nd ? 'A new day starts at <b>midnight</b>.' : '12 in the day: <b>noon</b>. 12 at night: <b>midnight</b>.'), D: DB({ day: d2.concat(d1), dayA: nn ? [720] : nd || md ? [0] : [0, 720], ans: 1 }) }] };
    }
    // ---- "12:15 p.m. is later than 4:00 p.m.", "3:00 a.m. is in the afternoon", 8:00 p.m.: morning or evening
    if (I.claim && /(later|earlier) than/.test(Q)) {
      const c = timeList(SM.lower(I.claim.say)), lt = /later/.test(I.claim.say); if (c.length !== 2 || !c.every(x => x.ap)) return null; const ok = lt ? c[0].v > c[1].v : c[0].v < c[1].v, jd = judge(I, ok); if (jd === undefined) return null; const K = x => ({ v: x.v, w: ampm(x.v) }), z = c.slice().sort((p, q) => p.v - q.v), B = d => ({ hh: c[0].v, mm: c[0].v % 60, on: '', bare: 1, day: d });
      return { kind: 'day bar', eq: d => `${EQ(I.claim.who + ' is right?')}${TK.EQ.a(jd, d)}`, steps: [
        { say: 'The day bar starts at midnight. Noon is in the middle.', D: B([]) }, { say: `Put on ${dot(y(ampm(c[0].v)))}${c[0].v >= 720 && c[0].v < 780 ? ' It is just after noon.' : ''}`, D: B([K(c[0])]) }, { say: `Put on ${dot(y(ampm(c[1].v)))}`, D: B(c.map(K)) },
        { say: `${ampm(z[0].v)} comes first. ${ampm(c[0].v)} is ${c[0] === z[0] ? 'earlier' : 'later'}: ${a(jd)}.` + SM.end(c.some(x => x.v >= 720 && x.v < 780) ? '12 p.m. is noon, the first p.m. hour.' : 'The day bar goes from early to late.', `<b>${ampm(z[0].v)}</b> is earlier.`), D: { ...B(c.map(K)), dayA: [z[0].v], ans: 1 } }] };
    }
    if (/\d ?[ap]\.m\. is in the|is \d+:\d+ [ap]\.m\. in the/.test(Q) && L.length === 1 && L[0].ap) {
      const v = L[0].v, w = ampm(v), pt = night(v), cw = (Q.match(/is in the (\w+)/) || [])[1], ans = pt.replace(/^in the |^at /, ''), ok = near.includes(ans); if (!ok) return null; const B = d => ({ hh: v, mm: v % 60, on: 'hm', day: d });
      return { kind: 'day bar', eq: d => `${EQ(w)}${TK.EQ.a(pt, d)}`, steps: [{ say: 'a.m. is before noon. p.m. is after noon.', D: B([]) }, { say: `Put on ${dot(y(w))} It is ${o(v < 720 ? 'before' : 'after')} noon.`, D: B([{ v, w }]) },
        { say: `${w} is ${a(pt)}.${cw ? ` It is not in the ${cw}.` : ''}` + SM.end(v < 720 ? 'a.m. is midnight to noon.' : 'p.m. is noon to midnight.', `<b>${w}</b> is ${pt}.`), D: { ...B([{ v, w }]), dayA: [v], ans: 1 } }] };
    }
    return undefined;
  }
  // the start time: from the end time back to 12, then back the rest
  function backPlan(s, I, D, T) {
    const { y, o, g, a } = SM, z = s.ts[1], st0 = ((z - D) % 720 + 720) % 720, m = z % 60;
    if (D >= 60 || !timesIn(SM.lower([I.answer].concat(I.how, [I.tp]).join(' ; '))).includes(s.ts[0] % 720)) return null;
    const p1 = m && D > m ? m : D, p2 = D - p1, mid = z - p1, sw1 = { a: (mid % 60) * 6, b: (mid % 60) * 6 + p1 * 6, c: 'o', d: -p1 }, sw2 = p2 && { a: (st0 % 60) * 6, b: (st0 % 60) * 6 + p2 * 6, c: 'g', d: -p2 };
    const steps = [{ say: `${/early|earlier|before/.test(I.low) ? 'Start at' : 'Start at the end time:'} ${dot(y(T(z)))} We go back ${D} minutes.`, D: { hh: z, mm: m, on: 'hm', dig: T(z) } },
      { say: `Turn the long hand back${p2 ? ' to 12' : ''}: ${o(p1 + ' minutes')}.${p2 ? ` It is ${clockTxt(mid, false)}.` : ''}`, D: { hh: mid, mm: mid % 60, on: 'hm', sw: [sw1], dig: p2 ? T(mid) : '?' }, turn: { from: z, to: mid } }];
    if (p2) steps.push({ say: `Turn it back ${g(p2 + ' more minutes')}.`, D: { hh: s.ts[0], mm: st0 % 60, on: 'hm', sw: [sw1, sw2], dig: '?' }, turn: { from: mid, to: mid - p2 } });
    steps.push({ say: dot(`The ${/early|earlier|before/.test(I.low) ? '' : 'start '}time is ${a(T(s.ts[0]))}`) + SM.end(`${p2 ? `${p1} + ${p2} = ${D} minutes. ` : ''}We counted back.`, dot(`The time is <b>${T(s.ts[0])}</b>`)), D: { hh: s.ts[0], mm: st0 % 60, on: 'hm', sw: p2 ? [sw1, sw2] : [sw1], dig: T(s.ts[0]), digA: 1, ans: 1 } });
    return { kind: 'back', eq: d => `${TK.EQ.g(T(z))}${TK.EQ.op('−')}${TK.EQ.g(D + ' minutes')}${TK.EQ.op('=')}${TK.EQ.a(T(s.ts[0]), d)}`, steps };
  }
  // a.m. or p.m., the earliest, the latest, in order: the times on a day bar (midnight, noon, midnight) under the clock
  const AMRE = /(\d{1,2}):(\d{2})\s*(a|p)\.?m/g;
  const amList = t => { const out = []; let m; AMRE.lastIndex = 0; while ((m = AMRE.exec(t))) out.push({ v: (+m[1] % 12) * 60 + +m[2] + (m[3] === 'p' ? 720 : 0), w: `${m[1]}:${m[2]} ${m[3]}.m.` }); return out; };
  function dayPlan(s, I) {
    const { y, a } = SM, Q = I.low.replace(/a\.m\.\s*p\.m\.?/g, ' '), Q0 = I.low, A = SM.lower(I.answer), t = s.ts[0] % 720, L = amList(Q);
    const ask = /earl/.test(Q) && !/order/.test(Q) ? 'earliest' : /latest|later time/.test(Q) ? 'latest' : /order the times/.test(Q) ? 'order' : '';
    if (ask && L.length > 1) {
      const S = L.slice().sort((p, q) => p.v - q.v), am = L.filter(x => x.v < 720), pm = L.filter(x => x.v >= 720), pick = ask === 'latest' ? S[S.length - 1] : S[0], res = ask === 'order' ? S.map(x => x.w).join(', ') : pick.w, got = amList(SM.lower(I.answer || I.how.join(' ; ')));
      if (ask === 'order' ? got.length && I.exact && got.map(x => x.v).join() !== S.map(x => x.v).join() : got.length ? got[got.length - 1].v !== pick.v && !got.some(x => x.v === pick.v) : false) return null;
      const B = n => ({ hh: pick.v, mm: pick.v % 60, on: '', bare: 1, day: n });
      return { kind: 'day bar', eq: d => `${EQ(ask === 'order' ? 'In order' : ask === 'latest' ? 'Latest' : 'Earliest')}${TK.EQ.a(res, d)}`, steps: [
        { say: 'The day starts at midnight. a.m. is before noon. p.m. is after noon.', D: B([]) },
        am.length ? { say: `Put the a.m. times on first: ${am.sort((p, q) => p.v - q.v).map(x => y(x.w)).join(', ')}`, D: B(am) } : null,
        pm.length ? { say: `${am.length ? 'Then the' : 'Put on the'} p.m. times: ${pm.sort((p, q) => p.v - q.v).map(x => y(x.w)).join(', ')}`, D: B(L) } : null,
        { say: (ask === 'order' ? `Read from left to right: ${S.map(x => a(x.w)).join(', ')}` : `The ${ask} is ${ask === 'latest' ? 'last' : 'first'} on the day bar: ${a(pick.w)}`) + SM.end(S.some(x => x.v < 60 || (x.v >= 720 && x.v < 780)) ? '12 is the first hour after midnight and after noon.' : am.length && pm.length ? 'Every a.m. time comes before every p.m. time.' : 'On the day bar, left is earlier. Right is later.', am.length && pm.length ? 'First <b>a.m.</b>, then <b>p.m.</b>' : 'Left is <b>earlier</b>. Right is <b>later</b>.'), D: { ...B(L), dayA: ask === 'order' ? S.map(x => x.v) : [pick.v], ans: 1 } }].filter(Boolean) };
    }
    const hasBoth = /a\.m\.?.{0,9}p\.m|am or pm/.test(Q0), AA = I.exact ? A : SM.lower(I.how[I.how.length - 1] || ''), wAp = /p\.?m\b/.test(AA) !== /a\.?m\b/.test(AA) ? (/p\.?m\b/.test(AA) ? 'p' : 'a') : '';
    if (hasBoth && wAp && new Set(L.map(x => x.v % 720)).size < 2 && !/24.?hour|order/.test(Q0)) {
      const pm = wAp === 'p', t0 = t, tt = t0 === 0 && s.ts.length > 1 ? s.ts[1] % 720 : t0; return ampmPlan(tt, pm, Q); }
    return null;
  }
  function ampmPlan(t, pm, Q) {
    { const { y, a } = SM, v = t + (pm ? 720 : 0), w = pm ? 'p.m.' : 'a.m.', T = clockTxt(t, false);
      const clue = (Q.match(/morning|breakfast|afternoon|evening|night|lunch|dinner|supper|sunrise|sunset|noon|bed|dark|school ends/) || [])[0];
      return { kind: 'am pm', eq: d => `${TK.EQ.g(T)}${TK.EQ.a(w, d)}`, steps: [
        { say: `The clock shows ${y(T)}. This comes 2 times each day.`, D: { hh: v, mm: v % 60, on: 'hm', day: [{ v: t, w: T }, { v: t + 720, w: T }] } },
        { say: clue === 'dark' ? `Find the clue: ${y(/wakes/.test(Q) ? 'it is dark' : 'dark')}. That is night, ${pm ? 'after' : 'before'} noon.` : clue ? `Find the clue: ${y(clue)}. That is ${pm ? 'after' : 'before'} noon.` : `Think: when do we do this? It is ${pm ? 'after' : 'before'} noon.`, D: { hh: v, mm: v % 60, on: 'hm', day: [{ v, w: T }] } },
        { say: `${pm ? 'After' : 'Before'} noon is ${a(w)}` + SM.end('a.m. is midnight to noon. p.m. is noon to midnight.', `<b>${T} ${w}</b> is ${pm ? 'after' : 'before'} noon.`), D: { hh: v, mm: v % 60, on: 'hm', day: [{ v, w: `${T} ${w}` }], dayA: [v], ans: 1 } }] };
    }
    return null;
  }
  const EQ = t => `<span class="eq-op">${TK.util.esc(t)}</span><span class="eq-op">=</span>`;
  // the step's picture: one big clock with its sweeps, the 5s round the rim, the time under it
  // several times to compare: the day bar alone, big, its labels in one row that never overlap
  function drawBar(ctx, D) {
    const W = 560, H = 214, x0 = 12, x1 = W - 12, y = 134, mid = W / 2, px = v => x0 + (v / 1440) * (x1 - x0), tx = (x, yy, t, fs, c, an) => `<text x="${x.toFixed(1)}" y="${yy}" font-size="${fs}" font-weight="800" fill="${c || '#1d2733'}" text-anchor="${an || 'middle'}" dominant-baseline="middle">${TK.util.esc(t)}</text>`;
    let g = `<rect x="${x0}" y="${y - 24}" width="${mid - x0}" height="48" fill="#fff3c4" stroke="#1d2733" stroke-width="3"/><rect x="${mid}" y="${y - 24}" width="${x1 - mid}" height="48" fill="#dbe8fb" stroke="#1d2733" stroke-width="3"/>` + tx(x0, y + 48, 'midnight', 24, '', 'start') + tx(mid, y + 48, 'noon', 24) + tx(x1, y + 48, 'midnight', 24, '', 'end') + tx(184, y + 48, 'a.m.', 24, '#5b6875') + tx(376, y + 48, 'p.m.', 24, '#5b6875');
    const L = D.day.slice().sort((p, q) => p.v - q.v).map(k => { const w = k.w.length * 11.6 + 16; return { k, w, x: px(k.v) }; });
    let e = 2; L.forEach(l => { l.x = Math.max(l.x, e + l.w / 2); e = l.x + l.w / 2 + 6; }); e = W - 2; L.slice().reverse().forEach(l => { l.x = Math.min(l.x, e - l.w / 2); e = l.x - l.w / 2 - 6; });
    L.forEach(({ k, w, x }) => { const on = (D.dayA || []).includes(k.v), c = on ? '#1857b8' : '#d4a514', p = px(k.v).toFixed(1);
      g += `<g data-dk="${k.v}"><path d="M${x.toFixed(1)} 50 L${p} ${y - 24} V${y + 24}" fill="none" stroke="${c}" stroke-width="5" stroke-linejoin="round"/><rect x="${(x - w / 2).toFixed(1)}" y="10" width="${w}" height="42" rx="10" fill="${on ? '#fff' : '#fde68a'}" stroke="${c}" stroke-width="3"/>${tx(x, 32, k.w, 23, on ? '#1857b8' : '')}</g>`; });
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Day bar">${g}</svg>`;
    size(ctx, W, H);
  }
  // I to XII when the slide's clock has them (tk/slidecolors.js)
  const hour = k => window.AwsajSlide && window.AwsajSlide.hour ? window.AwsajSlide.hour(k) : k;
  function drawDm(ctx, D) {
    if (D.bare) return drawBar(ctx, D);
    const r = D.day ? 176 : 196, cx = 280, cy = D.day ? 188 : D.out ? 262 : 206, W = 560, foot = D.day ? 194 : D.ft ? 92 : 8, H = 2 * cy - 8 + foot, C = D.sw || [];
    const at = (deg, q) => [cx + Math.sin(deg * Math.PI / 180) * q, cy - Math.cos(deg * Math.PI / 180) * q];
    const wedge = (a, b, q) => { if (b - a >= 359.9) return `M${cx} ${cy - q} A${q} ${q} 0 1 1 ${cx - 0.1} ${cy - q} Z`; const p = at(a, q), z = at(b, q); return `M${cx} ${cy} L${p[0].toFixed(1)} ${p[1].toFixed(1)} A${q} ${q} 0 ${b - a > 180 ? 1 : 0} 1 ${z[0].toFixed(1)} ${z[1].toFixed(1)} Z`; };
    let g = `<circle class="ck-face" cx="${cx}" cy="${cy}" r="${r}"/>`;
    C.forEach((x, i) => { const q = x.h ? r * 0.56 : r * 0.68; g += `<path data-sw="${i}" d="${wedge(x.a, x.b, q)}" fill="${PC[x.c][0]}" stroke="${PC[x.c][1]}" stroke-width="4" stroke-linejoin="round"/>`; });
    C.forEach(x => { if (!x.n) return; const p = at((x.a + x.b) / 2, r * 0.42); g += `<text data-sn="${x.n}" x="${p[0].toFixed(1)}" y="${(p[1] + 2).toFixed(1)}" font-size="50" font-weight="800" fill="#1d2733" text-anchor="middle" dominant-baseline="middle">${x.n}</text>`; });
    if (D.sq) { const q = r * 0.68 * D.sq, k = r * 0.2 * D.sq; g += `<g data-sq="1"><path d="M${cx} ${cy} H${cx + q}" fill="none" stroke="#e07a1f" stroke-width="7" stroke-dasharray="14 9"/><path d="M${cx + k} ${cy} V${cy - Math.abs(k)} H${cx}" fill="none" stroke="#e07a1f" stroke-width="6"/></g>`; }
    if (D.cut) for (let k = 0; k < D.cut; k++) { const p = at(k * 360 / D.cut, r * 0.68); g += `<line x1="${cx}" y1="${cy}" x2="${p[0]}" y2="${p[1]}" stroke="#7b8896" stroke-width="3" stroke-dasharray="8 7"/>`; }
    for (let k = 0; k < 60; k++) { const p = at(k * 6, r - 6), q = at(k * 6, r - (k % 5 ? 14 : 22)); g += `<line class="ck-tick" x1="${p[0]}" y1="${p[1]}" x2="${q[0]}" y2="${q[1]}" stroke-width="${k % 5 ? 2 : 5}"/>`; }
    const hA = ((D.hh / 60) % 12) * 30, mA = D.mm * 6, hand = (deg, L, w, cls, id, lit) => `<g data-dh="${id}" transform="rotate(${deg} ${cx} ${cy})">${lit ? `<line x1="${cx}" y1="${cy}" x2="${cx}" y2="${cy - L}" stroke="#ffd43b" stroke-width="${w + 14}" stroke-linecap="round"/>` : ''}<line class="${cls}" x1="${cx}" y1="${cy + 18}" x2="${cx}" y2="${cy - L}" stroke-width="${w}"/></g>`;
    if (/h/.test(D.on)) g += hand(hA, r * 0.45, 17, 'ck-h', 'h', D.lit === 'h');
    if (/m/.test(D.on)) g += hand(mA, r * 0.66, 10, 'ck-m', 'm', D.lit === 'm');
    if (/s/.test(D.on)) g += `<g data-dh="s" transform="rotate(${(D.ss || 0) * 6} ${cx} ${cy})"><line x1="${cx}" y1="${cy + 26}" x2="${cx}" y2="${cy - r * 0.68}" stroke="#7b4fd1" stroke-width="5" stroke-linecap="round"/></g>`;
    for (let k = 1; k <= 12; k++) { const p = at(k * 30, r * 0.79); if ((D.num || []).includes(k)) g += `<circle data-nm="${k}" cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="27" fill="#ffe58a" stroke="#d4a514" stroke-width="3"/>`; g += `<text class="ck-num" x="${p[0].toFixed(1)}" y="${(p[1] + 1).toFixed(1)}" font-size="${isNaN(hour(k)) ? 29 : 36}" text-anchor="middle" dominant-baseline="middle">${hour(k)}</text>`; }
    g += `<circle class="ck-pin" cx="${cx}" cy="${cy}" r="11"/>`;
    // the 5s, counted round the rim: on from 12 (past), or back from 12 (to)
    if (D.five) { const [a, b] = D.five, back = b < a, c = back ? 'g' : 'o', n = Math.abs(b - a) / 5; for (let k = 1; k <= n; k++) { const p = at((back ? 60 - k * 5 : k * 5) * 6, r + 30);
      g += `<g data-five="${k}"><circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="32" fill="${PC[c][0]}" stroke="${PC[c][1]}" stroke-width="3"/><text x="${p[0].toFixed(1)}" y="${(p[1] + 1).toFixed(1)}" font-size="34" font-weight="800" fill="#1d2733" text-anchor="middle" dominant-baseline="middle">${k * 5}</text></g>`; } }
    // the hours of the 24-hour clock, a second ring: 12 to 23 after noon, 00 to 11 before noon
    if (D.ring) for (let k = 0; k <= D.ring.to; k++) { const p = at(k * 30, r + 30), on = k === D.ring.to, n = k + (D.ring.p ? 12 : 0); g += `<g data-five="${k}"><circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="${on ? 34 : 30}" fill="${on ? PC.g[0] : '#fff'}" stroke="${PC.g[1]}" stroke-width="${on ? 5 : 3}"/><text x="${p[0].toFixed(1)}" y="${(p[1] + 1).toFixed(1)}" font-size="${on ? 38 : 32}" font-weight="800" fill="#1d2733" text-anchor="middle" dominant-baseline="middle">${String(n).padStart(2, '0')}</text></g>`; }
    if (D.nesw) ['N', 'E', 'S', 'W'].forEach((w, i) => { const p = at(i * 90, r + 30); g += `<circle cx="${p[0]}" cy="${p[1]}" r="30" fill="#fff" stroke="#1d2733" stroke-width="3"/><text x="${p[0]}" y="${p[1] + 1}" font-size="36" font-weight="800" fill="#1d2733" text-anchor="middle" dominant-baseline="middle">${w}</text>`; });
    // how much each sweep is, at its middle
    C.forEach((x, i) => { if (!x.d || C.length < 2 && x.b - x.a < 40) return; const p = at((x.a + x.b) / 2, r + 32), t = (x.d < 0 ? '−' : '+') + Math.abs(x.d); g += `<g data-sl="${i}"><rect x="${(p[0] - 36).toFixed(1)}" y="${(p[1] - 22).toFixed(1)}" width="72" height="44" rx="12" fill="${PC[x.c][0]}" stroke="${PC[x.c][1]}" stroke-width="3"/><text x="${p[0].toFixed(1)}" y="${(p[1] + 1).toFixed(1)}" font-size="28" font-weight="800" fill="#1d2733" text-anchor="middle" dominant-baseline="middle">${t}</text></g>`; });
    const ft = D.note || D.dig || D.want; if (ft) { const bl = D.note ? D.ans : D.digA, fs = 42, w = Math.max(190, ft.length * fs * 0.56 + 44), yy = 2 * cy + 38; g += `<g data-ft="1"><rect x="${cx - w / 2}" y="${yy - 35}" width="${w}" height="70" rx="14" fill="${D.want ? '#fde68a' : '#fff'}" stroke="${D.want ? '#d4a514' : bl ? '#1857b8' : '#1d2733'}" stroke-width="4"/><text x="${cx}" y="${yy + 2}" font-size="${fs}" font-weight="800" fill="${bl ? '#1857b8' : '#1d2733'}" text-anchor="middle" dominant-baseline="middle">${TK.util.esc(ft)}</text></g>`; }
    if (D.day) {
      const x0 = 20, x1 = W - 20, y = 2 * cy + 110, px = v => x0 + (v / 1440) * (x1 - x0), mid = px(720), tx = (x, yy, t, fs, c, an) => `<text x="${x.toFixed(1)}" y="${yy}" font-size="${fs}" font-weight="800" fill="${c || '#1d2733'}" text-anchor="${an || 'middle'}" dominant-baseline="middle">${TK.util.esc(t)}</text>`;
      g += `<rect x="${x0}" y="${y - 22}" width="${mid - x0}" height="44" fill="#fff3c4" stroke="#1d2733" stroke-width="3"/><rect x="${mid}" y="${y - 22}" width="${x1 - mid}" height="44" fill="#dbe8fb" stroke="#1d2733" stroke-width="3"/>` + tx(px(60) + 14, y + 2, 'a.m.', 24) + tx(px(1380) - 14, y + 2, 'p.m.', 24) +
        tx(x0, y + 44, 'midnight', 24, '', 'start') + tx(mid, y + 44, 'noon', 24) + tx(x1, y + 44, 'midnight', 24, '', 'end');
      let last = -99, row = 0; D.day.slice().sort((p, q) => p.v - q.v).forEach(k => { const x = px(k.v), on = (D.dayA || []).includes(k.v), w = k.w.length * 13 + 18, bx = Math.max(x0 + w / 2, Math.min(x1 - w / 2, x)); row = bx - last < 142 ? 1 - row : 0; last = bx; const yy = y - 50 - row * 44;
        g += `<g data-dk="${k.v}"><line x1="${x.toFixed(1)}" y1="${yy + 18}" x2="${x.toFixed(1)}" y2="${y + 22}" stroke="${on ? '#1857b8' : '#d4a514'}" stroke-width="5"/><rect x="${(bx - w / 2).toFixed(1)}" y="${yy - 19}" width="${w}" height="38" rx="10" fill="${on ? '#fff' : '#fde68a'}" stroke="${on ? '#1857b8' : '#d4a514'}" stroke-width="3"/>${tx(bx, yy + 1, k.w, 24, on ? '#1857b8' : '')}</g>`; });
    }
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Clock">${g}</svg>`;
    size(ctx, W, H);
  }
  // a step's moves: the hands turn through the time that passes, the sweep fills behind them, the 5s come in one by one
  function moveDm(x) {
    return (q, svg) => {
      const D = x.D, cx = 280, cy = D.day ? 188 : D.out ? 262 : 206, hd = k => svg.querySelector(`[data-dh="${k}"]`), org = `${cx}px ${cy}px`, sw = [...svg.querySelectorAll('[data-sw]')], new1 = sw[sw.length - 1];
      const rot = (el, d0, ms, o) => el && q.to(el, Array.from({ length: 13 }, (_, i) => ({ transform: `rotate(${(d0[0] + (d0[1] - d0[0]) * i / 12).toFixed(2)}deg)`, transformOrigin: org })), Object.assign({ ms }, o));
      if (x.turn) {
        const T = x.turn, hs = /s/.test(D.on) ? 's' : 'm', wedge = T.i != null ? sw[T.i] : new1;
        if (T.h0) { q.fade(hd('h'), { ms: 600 }); q.light(hd('h').querySelectorAll('line')); }
        else if (T.h) { const h1 = ((D.hh / 60) % 12) * 30; rot(hd('h'), [h1 - 360, h1], 2200); if (new1) q.fade(new1, { with: true, ms: 1800 }); }
        else { const d = T.to - T.from, ms = Math.min(2400, 700 + Math.abs(d) * 26), hA = ((D.hh / 60) % 12) * 30; const e = hs === 's' ? (D.ss || 0) * 6 : D.mm * 6; rot(hd(hs), [e - d * 6, e], ms); if (/h/.test(D.on)) rot(hd('h'), [hA - d / 2, hA], ms, { with: true }); if (T.q) sw.forEach((w, i) => q.fade([w, svg.querySelector(`[data-sn="${i + 1}"]`)].filter(Boolean), { with: true, delay: ms * i / sw.length, ms: ms / sw.length })); else if (wedge) q.fade(wedge, { with: true, ms }); }
        const l = svg.querySelectorAll('[data-sl]'); if (l.length) q.fade(l[l.length - 1]);
      } else if (D.lit && !D.five) q.light(svg.querySelectorAll(`[data-dh="${D.lit}"] line:first-child`));
      const f = svg.querySelectorAll('[data-five]'); if (f.length && D.one5) q.appear(f[f.length - 1]); else if (f.length && !D.ans) { if (sw.length && !x.turn) q.fade(sw); q.appear(f, { gap: Math.min(420, 3600 / f.length) }); }
      { const nm = svg.querySelectorAll('[data-nm]'); if (nm.length > 2 && !D.ans) q.appear(nm, { gap: 420 }); else if (nm.length && !x.turn) q.light(nm); }
      { const c = svg.querySelector('[data-sq]'); if (c && !D.ans) q.draw(c.querySelectorAll('path')); }
      if (sw.length && !x.turn && !f.length && !D.ans) q.fade(sw);
      if (D.day) { const ks = svg.querySelectorAll('[data-dk]'); if (ks.length && !D.ans) q.appear(ks[x.last ? ks.length - 1 : 0] && x.last ? ks[ks.length - 1] : ks, { gap: 500 }); else if (D.ans) q.light(svg.querySelectorAll((D.dayA || []).map(v => `[data-dk="${v}"] rect`).join(','))); }
      if (D.ans) q.fade(svg.querySelector('[data-ft]') || []);
      return q;
    };
  }
  function demo(ctx, P) {
    if (!ctx.start || !SM) return null;
    const S0 = JSON.parse(ctx.start); let p = null; try { const I = SM.info(P); I.low = I.low.replace(/1?2?3456789101112/g, ' ').replace(/(?:12)?(?:51015|510152025303540455055|5101520)\d*/g, ' ').replace(/(\d|\.)([a-f]\) )/g, '$1 $2').replace(/hourminute/g, ' ').replace(/(from \d+:\d\d to \d+:\d\d is minutes\.) .*/, '$1'); p = planOf(S0, I); } catch (e) { p = null; }
    // the labels round the rim need room: every step of the plan then keeps the same clock size
    if (p) { const out = p.steps.some(({ D }) => D.five || D.ring || D.nesw || (D.sw || []).some(x => x.d && (D.sw.length > 1 || x.b - x.a >= 40))); const ft = p.steps.some(({ D }) => D.dig || D.note || D.want); p.steps.forEach(x => { x.D.out = out; x.D.ft = ft; }); }
    if (p) p.steps = p.steps.filter(Boolean);
    const pl = p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map(x => ({ say: x.say, run: S => { S.dm = x.D; }, mo: moveDm(x) })) }), Y = window.AwsajTry;
    return pl && Y ? Y.on(ctx, pl, p, tryOf(p, Y)) : pl;
  }
  /* Try it: the student turns the long hand (tap a number, the hand goes there), puts the short hand on the hour, counts the
     5s around the rim (+), and reads the clock. A hand that ends between two numbers keeps its question */
  const F0 = { out: false, ft: false, want: undefined }, face = { r: 196, cx: 280, cy: 206 };      // the student's clock: as big as it can be
  const numAt = () => Array.from({ length: 12 }, (_, i) => { const { r, cx, cy } = face, q = d => [cx + Math.sin(d * Math.PI / 180) * r * 1.3, cy - Math.cos(d * Math.PI / 180) * r * 1.3].map(v => v.toFixed(1)).join(' '), n = (i + 1) * 30, a = n * Math.PI / 180, w = r * 0.41;
    return { a: i + 1, path: `M${cx} ${cy}L${q(n - 15)}A${r * 1.3} ${r * 1.3} 0 0 1 ${q(n + 15)}Z`, x: cx + Math.sin(a) * r * 0.79 - w / 2, y: cy - Math.cos(a) * r * 0.79 - w / 2, w, h: w, l: 'Number ' + (i + 1) }; });
  const halo = () => `<circle cx="${face.cx}" cy="${face.cy}" r="${face.r + 3}" fill="none" stroke="#1857b8" stroke-width="7" stroke-dasharray="16 11" pointer-events="none"/>`;
  function tryOf(p, Y) {
    const T = [], S = p.steps, bare = x => x.replace(/<[^>]+>/g, ''), n12 = m => (m % 60) / 5 || 12, five = m => m % 5 === 0;
    // the long hand from one time to the next: v = the number that was tapped
    const turn = (i, ask, o) => { const x = S[i], f = x.turn.from, to = x.turn.to, B = x.D, back = to < f, L = B.sw || [], z = L[L.length - 1], pre = L.slice(0, -1);
      return Y.pick(Object.assign({ ask, halo, want: [n12(B.mm)], at: numAt, none: 'Tap the clock. The long hand goes there.', D: v => { const k = v.length ? (+v[0] % 12) * 5 : null, d = k == null ? 0 : back ? -(((f - k) % 60 + 60) % 60) : ((k - f) % 60 + 60) % 60, t = f + d, a = (f % 60) * 6;
        return { ...B, ...F0, hh: /h/.test(B.on) ? t : B.hh, mm: ((t % 60) + 60) % 60, sw: d ? pre.concat([back ? { a: a + d * 6, b: a, c: z ? z.c : 'o' } : { a, b: a + d * 6, c: z ? z.c : 'o' }]) : pre, dig: undefined, note: undefined, digA: 0, ans: 0, five: null, lit: 0 }; } }, o)); };
    const can = x => x.turn && x.turn.from != null && !x.turn.q && x.turn.i == null && /m/.test(x.D.on) && five(x.turn.from) && five(x.D.mm) && Math.abs(x.turn.to - x.turn.from) < 60 && x.turn.to !== x.turn.from;
    if (p.kind === 'read' && S.length === 3) {
      const h = h12(S[0].D.hh), m = S[0].D.mm, w = bare(S[0].say), to = /So we say|going to|nearly at/.test(w), nx = oh(h + 1), s1 = bare(S[1].say);
      T[0] = { ask: !m ? `Look at the short hand. It points to [[${h}]].` : to ? `Look at the short hand. It is going to [[${nx}]].` : `Look at the short hand. It is past [[${h}]].`, hint: 'Look at the short, thick hand.' };
      if (m === 30) T[1] = { ask: 'The long hand points to [[6]]. So we say [[half past|o\'clock:half past]].', hint: 'Look at the long, thin hand.' };
      else if (m === 15) T[1] = { ask: 'The long hand points to [[3]]. So we say [[quarter past|half past|quarter to:quarter past]].', hint: 'Look at the long, thin hand.' };
      else if (m === 45 && /quarter to/.test(s1)) T[1] = { ask: 'The long hand points to [[9]]. So we say [[quarter past|half past|quarter to:quarter to]].', hint: 'Look at the long, thin hand.' };
      else if (!m) T[1] = { ask: "The long hand points to [[12]]. So we say [[o'clock|half past:o'clock]].", hint: 'Look at the long, thin hand.' };
      else { const n = to ? 60 - m : m; T[1] = { ask: `${to ? 'Count back from 12 to the long hand' : 'Count from 12 to the long hand'}. Each number is 5 minutes. How many minutes? [[${n}]]`, hint: `Start at 12${to ? ' and go back' : ''}. Count 5 for each number${n % 5 ? ', then 1 for each small mark' : ''}.` }; }
      T[2] = timeAsk(S[2].say, h, m);
    } else if (p.kind === 'hands' && S.length > 2) {
      const D = S[S.length - 1].D, m = D.mm, h = h12(D.hh), i = S.findIndex(x => x.turn && x.turn.from != null);
      if (i > 0 && m && five(m)) T[i] = turn(i, `${bare(S[0].say).split(/(?<=\.) (?=[A-Z])/)[0]} Turn the long hand. Tap the clock.`, { hint: 'Count 5 minutes for each number.' });
      // the short hand: its hour, then it stands the right way past it
      const j = S.length - 1; if (S[j].turn && S[j].turn.h0) { 
        T[j] = Y.pick({ ask: `Now the short hand. What is the hour? Tap the clock.`, halo, want: [h], at: numAt, none: 'Tap the hour. The short hand goes there.', hint: m > 30 ? 'It is not the next hour yet.' : 'Read the hour again.', D: v => ({ ...D, ...F0, on: v.length ? 'hm' : 'm', hh: v.length ? (+v[0] % 12) * 60 + m : 0, ans: 0, five: null }) }); }
    } else {
      S.forEach((x, i) => {
        if (can(x) && /^(span|back|hour|order|(?:timetable|schedule)|compare|two)/.test(p.kind)) { const d = Math.abs(x.turn.to - x.turn.from), back = x.turn.to < x.turn.from, given = p.end || back || p.kind === 'timetable', nx = S[i + 1] && S[i + 1].D.five;
          T[i] = turn(i, p.kind === 'order' ? `${bare(x.say).replace(/^.*?(?=Next is)/, '')} Turn the long hand. Tap the clock.` : `Turn the long hand ${back ? 'back ' : ''}${given ? d + ' minutes' : `to ${n12(x.D.mm)}`}. Tap the clock.${given || nx ? '' : ` How many minutes is that? [[${d}]]`}`, { hint: given ? 'Count 5 minutes for each number.' : 'Look for the number.' }); }
        else if (p.kind === 'day' && i === 1) T[i] = { ask: 'The short hand goes around 1 time, from 12 to 12. How many hours is that? [[12]]', hint: 'Count the numbers on the clock.' };
        else if (x.D.five && !x.turn && i < S.length - 1 && x.D.five[0] === 0 && five(x.D.five[1]) && x.D.five[1] >= 15) { const n = x.D.five[1] / 5; T[i] = Y.step({ ask: 'Count in 5s around the clock. Tap + for each number.', want: n, max: 12, low: n === 12 ? 'Count all the way around.' : 'Count on to the long hand.', plusL: 'The next number', D: v => ({ ...x.D, five: [0, v * 5] }) }); }
      });
    }
    return T;
  }
  const timeAsk = (say, h, m) => { const z = window.AwsajCount.ends(say), M = z.match(/<span class="dm-a">([^<]*)<\/span>/); if (!M) return null; const w = M[1].trim(), nx = oh(h + 1); let q = '';
    if (/^\d+:\d\d$/.test(w)) return null; const u = w.match(/^(\d+:\d\d) ([ap]\.m\.)$/); if (u) q = `[[${u[1]}]] [[a.m.|p.m.:${u[2]}]]`;
    else if (w === `half past ${h}`) q = `half past [[${h}]]`; else if (w === `quarter past ${h}`) q = `quarter past [[${h}]]`; else if (w === `quarter to ${nx}`) q = `quarter to [[${nx}]]`; else if (w === `${h} o'clock`) q = `[[${h}]] o'clock`;
    else { const k = w.match(/^(\d+) minutes? (past|to) (\d+)$/); if (k) q = `[[${k[1]}]] minutes [[past|to:${k[2]}]] [[${k[3]}]]`; }
    return q && !/class="dm-a"/.test(z.replace(M[0], '')) ? { ask: z.replace(M[0], q) } : null; };
  const def = {
    demo,
    key: 'clock', title: 'Clock', icon: '🕒', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-clock', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.6, ctx.s.ts.length > 1 ? 940 : 600),
    init(cfg) {
      const ans = parseTime(cfg.answer);
      const a = (isQ(cfg.time) ? ans : parseTime(cfg.time)) || { t: 490, ap: false };
      const zq = isQ(cfg.to) && !!ans, z = zq ? ans : cfg.to != null && cfg.to !== '' ? parseTime(cfg.to) : null;
      const endQ = !!z && (zq || cfg.endQ === true);
      const dig = cfg.digital === true && !isQ(cfg.time) ? 'on' : cfg.digital === false ? 'off' : 'tap';
      const rev = dig === 'on' ? { d0: true, d1: !endQ } : {};
      if (endQ) rev.el = true;          // the time between is given: the end time is the "?"
      return { ts: z ? [a.t, z.t] : [a.t], ap: a.ap || !!(z && z.ap), dig, hands: cfg.hands !== false, endQ, cur: endQ ? 1 : 0, rev };
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.ts) || !s.ts.length) s.ts = [490]; s.cur = clamp(s.cur || 0, 0, s.ts.length - 1); },
    // no readings under the picture: the times and the time between are "?" boxes on the picture (a bigger clock)
    read: () => [],
    controls(ctx) {
      const s = ctx.s, two = s.ts.length > 1, i = clamp(s.cur || 0, 0, s.ts.length - 1), t = s.ts[i], vis = ctx.shown('d' + i), sh = !hidH(s, i) || ctx.shown(hk(i));
      const pick = () => { s.cur = i; };
      return [
        { t: 'step', k: 'h', label: two ? (i ? 'End hour' : 'Start hour') : 'Hour', val: h12(t), html: vis ? String(h12(t)) : '?', inc: () => { pick(); this.add(ctx, i, 60); }, dec: () => { pick(); this.add(ctx, i, -60); } },
        { t: 'step', k: 'm', label: two ? (i ? 'End minutes' : 'Start minutes') : 'Minutes', val: t % 60, html: vis ? String(t % 60).padStart(2, '0') : '?',
          inc: () => { pick(); this.add(ctx, i, 5 - t % 5); }, dec: () => { pick(); this.add(ctx, i, -(t % 5 || 5)); } },
        { t: 'btn', k: 'hands', label: sh ? 'Hide the hands' : 'Show the hands', ic: sh ? 'eyeoff' : 'eye', opt: true,
          run: () => { const k = hk(i); if (sh) { if (i) s.endQ = true; else s.hands = false; s.rev[k] = false; s.all = false; } else s.rev[k] = true; } },
        { t: 'seg', k: 'dig', label: 'The time under the clock', val: s.dig === 'off' ? 'off' : 'tap', opt: true, opts: [['tap', 'Digital clock'], ['off', 'Plain']], pick: v => { s.dig = v === 'off' ? 'off' : 'tap'; } },
        two ? { t: 'btn', k: 'to', label: 'Take away the end clock', ic: 'minus', opt: true, run: () => { s.ts = s.ts.slice(0, 1); s.cur = 0; s.endQ = false; ctx.sel = null; } }
          : { t: 'btn', k: 'to', label: 'Add an end clock', ic: 'plus', opt: true, run: () => { s.ts = [s.ts[0], (s.ts[0] + 60) % DAY]; s.cur = 1; ctx.toast('An end clock 1 hour later: change it, then find the time between'); } },
      ];
    },
    // what the model shows (tools_touch_test): each time its hands (or digital time) show, the time line's labels on show,
    // the time between once shown
    shows(ctx) {
      const s = ctx.s, out = [];
      s.ts.forEach((t, i) => { if (!hidH(s, i) || ctx.shown(hk(i)) || ctx.shown('d' + i)) out.push(clockTxt(t, s.ap)); });
      if (s.ts.length > 1) {
        const pts = hopPts(s), endOn = !s.endQ || ctx.shown('d1') || ctx.shown(hk(1));
        pts.forEach((t, k) => { if (!k || endOn || ctx.shown('s' + k)) out.push(clockTxt(t, false)); if (k && (endOn || ctx.shown('s' + k)) && (ctx.shown('s' + k) || ctx.shown('el'))) out.push((t - pts[k - 1]) + ' min'); });
        if (ctx.shown('el')) { const [a, z] = span(s); out.push(minsTxt(z - a)); }
      }
      return out;
    },
    // a time that is the problem's answer becomes a "?": the end time (its hands and digital time), or the one time's digital
    hideAnswer(cfg, A) {
      const hit = p => p && A.hit(h12(p.t)) && (p.t % 60 === 0 || A.hit(p.t % 60));
      const z = cfg.to != null && !isQ(cfg.to) ? parseTime(cfg.to) : null;
      if (z) { if (hit(z)) cfg.endQ = true; }
      else if (cfg.digital === true && hit(parseTime(cfg.time))) delete cfg.digital;
      return cfg;
    },
    // Show steps: the short hand, the long hand, the time (each lit); two clocks: the start, each hop on the time line
    // (lit, with the minutes so far), then the end
    steps(ctx) {
      const s = ctx.s;
      if (s.ts.length < 2) {
        const t = s.ts[0], hr = h12(t), mm = t % 60;
        return [
          { say: mm ? `The short hand is just past ${hr}: ${hr} hours` : `The short hand points to ${hr}: ${hr} o'clock`, hi: '[data-hand="h0"]', run: S => { S.rev.hands = true; } },
          { say: !mm ? 'The long hand points to 12: 0 minutes' : mm % 5 ? `The long hand shows ${mm} minutes. ${hr} hours and ${mm} minutes` : `The long hand points to ${mm / 5}: ${mm / 5} × 5 = ${mm} minutes`, hi: '[data-hand="m0"]', run: () => { } },
          { say: mm ? `${hr} hours and ${mm} minutes: it is ${clockTxt(t, s.ap)}` : `It is ${hr} o'clock: ${clockTxt(t, s.ap)}`, hi: '[data-q="d0"]', run: S => { S.rev.d0 = true; } }];
      }
      const pts = hopPts(s), n = pts.length - 1, [a, z] = span(s);
      // hops: each one a step (at most 7); a long time: the first hop, the whole hours together, the last hop
      const groups = n <= 7 ? pts.slice(1).map((_, k) => [k + 1, k + 1]) : [[1, 1], [2, n - 1], [n, n]];
      const out = [{ say: `Start at ${clockTxt(a, s.ap)}`, hi: ['[data-face="0"]', '[data-q="d0"]'], run: S => { S.rev.d0 = true; } }];
      let tot = 0;
      groups.forEach(([k0, k1], gi) => {
        const d = pts[k1] - pts[k0 - 1], last = k1 === n, prev = tot; tot += d;
        const hops = []; for (let k = k0; k <= k1; k++) hops.push(`[data-hop="${k}"]`);
        out.push({ say: `${minsTxt(d)} ${last && s.endQ ? 'more makes' : 'to'} ${clockTxt(pts[k1], false)}${gi ? `. ${prev} + ${d} = ${tot} minutes` : ''}`,
          hi: hops, run: S => { for (let k = k0; k <= k1; k++) S.rev['s' + k] = true; } });
      });
      out.push({ say: s.endQ ? `It ends at ${clockTxt(z, s.ap)}` : `${minsTxt(z - a)} in all`, hi: s.endQ ? ['[data-face="1"]', '[data-q="d1"]'] : '[data-q="el"]', run: S => { S.rev.el = true; S.rev.d1 = true; S.rev.hands1 = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { times: s.ts.map(t => clockTxt(t, s.ap)), ts: s.ts.slice(), hands: s.hands, endQ: !!s.endQ, dig: s.dig, cur: s.cur, between: s.ts.length > 1 ? span(s)[1] - span(s)[0] : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    face(ctx, i) {
      const s = ctx.s, G = gl(ctx), [cx, cy, r] = G.C[i], t = s.ts[i], sel = ctx.sel || {}, picked = G.two && s.cur === i;
      let g = `<g data-clock="${i}"><circle class="ck-face${sel.face === i || picked ? ' hi' : ''}" data-face="${i}" cx="${cx}" cy="${cy}" r="${r}"/>`;
      for (let k = 0; k < 60; k++) {
        const a = k * Math.PI / 30, l = k % 5 ? r * 0.04 : r * 0.085, w = k % 5 ? 2 : 4.5;
        g += `<line class="ck-tick" x1="${cx + Math.sin(a) * (r - 8)}" y1="${cy - Math.cos(a) * (r - 8)}" x2="${cx + Math.sin(a) * (r - 8 - l)}" y2="${cy - Math.cos(a) * (r - 8 - l)}" stroke-width="${w}"/>`;
      }
      const showH = !hidH(s, i) || ctx.shown(hk(i));
      if (showH) {
        const hA = ((t / 60) % 12) * 30, mA = (t % 60) * 6, ch = s.col['h' + i], cm = s.col['m' + i];
        g += `<g class="ck-hand${sel.hand === 'h' + i ? ' sel' : ''}" data-hand="h${i}" transform="rotate(${hA} ${cx} ${cy})"><rect class="w2-hit" x="${cx - 26}" y="${cy - r * 0.5}" width="52" height="${r * 0.5}" rx="20"/>` +
          `<line class="ck-h" x1="${cx}" y1="${cy + r * 0.08}" x2="${cx}" y2="${cy - r * 0.46}" stroke-width="${r * 0.075}"${ch ? ` style="stroke:${ch}"` : ''}/></g>` +
          `<g class="ck-hand${sel.hand === 'm' + i ? ' sel' : ''}" data-hand="m${i}" transform="rotate(${mA} ${cx} ${cy})"><rect class="w2-hit" x="${cx - 22}" y="${cy - r * 0.68}" width="44" height="${r * 0.38}" rx="18"/>` +
          `<line class="ck-m" x1="${cx}" y1="${cy + r * 0.1}" x2="${cx}" y2="${cy - r * 0.66}" stroke-width="${r * 0.045}"${cm ? ` style="stroke:${cm}"` : ''}/></g>`;
      }
      // the numbers are drawn after the hands (on top) and the minute hand stops inside their ring, so no number is ever covered
      for (let k = 1; k <= 12; k++) {
        const a = k * Math.PI / 6, nx = cx + Math.sin(a) * r * 0.8, ny = cy - Math.cos(a) * r * 0.8;
        g += `<g data-num="${k}" data-c="${i}"><circle class="ck-numhit" cx="${nx}" cy="${ny}" r="${r * 0.13}"/><text class="ck-num" x="${nx}" y="${ny + 1}" font-size="${r * (isNaN(hour(k)) ? 0.14 : 0.17)}" text-anchor="middle" dominant-baseline="middle">${hour(k)}</text></g>`;
      }
      g += `<circle class="ck-pin" cx="${cx}" cy="${cy}" r="${r * 0.05}"/>`;
      if (!showH) g += W2.qbox(cx, cy, 230, 66, hk(i), false, '', 26).replace('>?<', '>Show the hands<');
      // the time under the clock: a digital clock (a plain "?" box with digital: false), "?" until tapped
      { const y = cy + r + 42, txt = clockTxt(t, s.ap);
        g += ctx.shown('d' + i) && s.dig !== 'off' ? `<g class="ck-dig" data-q="d${i}"><rect x="${cx - 115}" y="${y - 32}" width="230" height="64" rx="10"/><text x="${cx}" y="${y + 2}" font-size="40" text-anchor="middle" dominant-baseline="middle">${txt}</text></g>`
          : W2.qbox(cx, y, 230, 64, 'd' + i, false, txt, 38);
      }
      return g + '</g>';
    },
    draw(ctx) {
      if (window.AwsajTry && window.AwsajTry.draw(ctx, drawDm)) return;      // Try it: the student's turn
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx, G = lay(ctx); ctx._stk = !!G.stk;
      let g = G.C.map((c, i) => this.face(ctx, i)).join('');
      if (G.two) {
        g += G.stk ? W2.arrow(G.W / 2, G.C[1][1] - G.r - 52, G.W / 2, G.C[1][1] - G.r - 8, { head: 20, w: 6, cls: 'ck-to' })
          : W2.arrow(G.C[0][0] + G.r + 14, G.C[0][1], G.C[1][0] - G.r - 14, G.C[1][1], { head: 24, w: 6, cls: 'ck-to' });
        // the end is a "?" (endQ): the hops and their labels come one by one (Show steps), the end label is a "?"
        const [a, z] = span(s), pts = hopPts(s), endOn = !s.endQ || ctx.shown('d1') || ctx.shown('hands1');
        const X0 = 56, X1 = G.W - 56, px = t => X0 + (t - a) / (z - a) * (X1 - X0), ly = G.lineY, small = pts.length > 7;
        g += `<line class="ck-line" x1="${X0 - 20}" y1="${ly}" x2="${X1 + 20}" y2="${ly}"/>`;
        pts.forEach((t, k) => {
          const on = !k || endOn || ctx.shown('s' + k);
          g += `<line class="ck-line" x1="${px(t)}" y1="${ly - 12}" x2="${px(t)}" y2="${ly + 12}"/>`;
          if (on || k === pts.length - 1) g += `<text class="w2-ink" x="${px(t)}" y="${ly + 34}" font-size="${small ? 18 : 24}" text-anchor="middle" dominant-baseline="middle" font-weight="${on ? 400 : 700}">${on ? clockTxt(t, false) : '?'}</text>`;
          if (k && (endOn || ctx.shown('s' + k))) {
            const x1 = px(pts[k - 1]), x2 = px(t), bend = -Math.min(60, (x2 - x1) * 0.45);
            g += `<g data-hop="${k}">` + W2.arrow(x1 + 3, ly - 6, x2 - 3, ly - 6, { bend, head: 14, w: 3.5, cls: 'ck-hop' });
            if (pts.length <= 8) { const [mx, my] = W2.arrowMid(x1, ly - 6, x2, ly - 6, bend); g += W2.qbox(mx, my - 18, Math.max(64, Math.min(110, x2 - x1 - 6)), 34, 's' + k, ctx.shown('s' + k) || ctx.shown('el'), (t - pts[k - 1]) + ' min', 18); }
            g += '</g>';
          }
        });
        // the time between: a "?" under the time line (given when the end time is the "?")
        g += `<text class="w2-ink" x="${G.W / 2 - 8}" y="${G.elY + 1}" font-size="26" text-anchor="end" dominant-baseline="middle" font-weight="700">Time between</text>` +
          W2.qbox(G.W / 2 + 118, G.elY, 236, 54, 'el', ctx.shown('el'), minsTxt(z - a), z - a >= 60 && (z - a) % 60 ? 22 : 28);
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Clock">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    setT(s, i, t) { s.ts[i] = ((t % DAY) + DAY) % DAY; },
    add(ctx, i, d) { const s = ctx.s; this.setT(s, i, s.ts[i] + d); },
    parts: '[data-hand], [data-num], [data-face], [data-q]',
    partLabel: (ctx, el) => el.dataset.q ? (ctx.shown(el.dataset.q) ? 'Hide this' : 'Show this') : el.dataset.hand ? (el.dataset.hand[0] === 'h' ? 'The hour hand' : 'The minute hand') : el.dataset.num ? 'Number ' + el.dataset.num : 'The clock face',
    part(ctx, el) { const h = el.closest && el.closest('.wyt [data-hand]'); return h ? h.dataset.hand : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^[hm][01]$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a number: the picked hand goes there (the minute hand when no hand is picked)
    toNum(ctx, i, k, hour) {
      const s = ctx.s, t = s.ts[i];
      if (hour) { const pm = t >= 720 ? 720 : 0; this.setT(s, i, pm + (k % 12) * 60 + t % 60); }
      else this.setT(s, i, Math.floor(t / 60) * 60 + (k % 12) * 5);
      if (s.ts[i] === t) return false;
    },
    // a tap acts at once (no pop-up): a "?" shows (or hides); a hand is picked; a number takes the picked hand; a clock is picked
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]');
      if (q) { const k = q.dataset.q, on = ctx.shown(k); ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); return; }
      const h = el.closest && el.closest('[data-hand]'), n = el.closest && el.closest('[data-num]'), f = el.closest && el.closest('[data-clock]');
      if (h) { const id = h.dataset.hand; s.cur = +id[1]; ctx.sel = ctx.sel && ctx.sel.hand === id ? null : { hand: id }; return ctx.draw(); }
      if (n) {
        const k = +n.dataset.num, i = +n.dataset.c, ph = ctx.sel && ctx.sel.hand && +ctx.sel.hand[1] === i ? ctx.sel.hand : null;
        s.cur = i; const r = ctx.act(() => this.toNum(ctx, i, k, ph && ph[0] === 'h'));
        if (ph) ctx.sel = { hand: ph };
        return r;
      }
      if (f) { const i = +f.dataset.clock; s.cur = i; ctx.sel = s.ts.length > 1 ? { face: i } : null; return ctx.draw(); }
    },
    angle(ctx, i, p) { const [cx, cy] = gl(ctx).C[i]; return (Math.atan2(p[0] - cx, cy - p[1]) * 180 / Math.PI + 360) % 360; },
    turn(ctx, id, p) {        // a hand dragged to the point p: the new time (minute hand: 1 minute steps, crossing 12 moves the hour)
      const s = ctx.s, i = +id[1], t = s.ts[i], a = this.angle(ctx, i, p);
      if (id[0] === 'm') { const m = Math.round(a / 6) % 60, old = t % 60; let h = Math.floor(t / 60); if (old > 45 && m < 15) h++; else if (old < 15 && m > 45) h--; return ((h * 60 + m) % DAY + DAY) % DAY; }
      const half = t >= 720 ? 720 : 0; return half + (Math.round(a * 2 / 5) * 5) % 720;
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const h = el.closest && el.closest('[data-hand]'); return h ? { id: h.dataset.hand } : null; },
        over: (ref, p) => { const s = ctx.s, i = +ref.id[1]; if (!ref.saved) { ctx.save(); ref.saved = true; } s.cur = i; this.setT(s, i, this.turn(ctx, ref.id, p)); ctx.sel = { hand: ref.id }; ctx.draw(); return { text: ctx.shown('d' + i) ? clockTxt(s.ts[i], s.ap) : 'Let go here', go: true }; },
        drop: (ref, p) => { const i = +ref.id[1]; if (!ref.saved) ctx.save(); this.setT(ctx.s, i, this.turn(ctx, ref.id, p)); ctx.sel = null; ctx.draw(); },
        noRing: () => true,
      });
    },
    handC(ctx, id, f = 0.4) { const s = ctx.s, G = gl(ctx), i = +id[1], [cx, cy, r] = G.C[i], t = s.ts[i], a = (id[0] === 'h' ? ((t / 60) % 12) * 30 : (t % 60) * 6) * Math.PI / 180; return P2S(ctx, cx + Math.sin(a) * r * f, cy - Math.cos(a) * r * f); },
    numC(ctx, k, i = 0) { const [cx, cy, r] = gl(ctx).C[i], a = k * Math.PI / 6; return P2S(ctx, cx + Math.sin(a) * r * 0.8, cy - Math.cos(a) * r * 0.8); },
    help: [
      { demo: 'drag', say: 'Drag the long red hand. The short blue hand moves too.', show: ctx => { const [cx, cy, r] = gl(ctx).C[0]; return { pts: [def.handC(ctx, 'm0', 0.55), P2S(ctx, cx + r * 0.55, cy), P2S(ctx, cx, cy + r * 0.55)] }; } },
      { demo: 'tap', say: 'Tap a number: the long hand goes there. Tap the short hand first to move it instead.', show: ctx => ({ tap: true, pts: [def.numC(ctx, 3)] }) },
      { demo: 'step', say: 'Use Hour and Minutes − and + under the picture to change the time.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="m"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap the ? under the clock to see the time.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-q="d0"]') || elC(ctx, '.wy-f [data-k="d0"]')] }) },
    ],
    tips: ['Ask "Where is the short hand? Where is the long hand?" before showing the digital time.',
      'Hide the hands (in the gear) to ask students to show a time; tap Show the hands to check.',
      'Add an end clock (in the gear) for the time between: the jumps on the time line count the hours and minutes.',
      'Color the hands with the magic pen when students mix them up: hour hand blue, minute hand red.'],
    coach: [
      { at: ctx => { const p = def.handC(ctx, 'm0', 0.5); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the long hand to change the time.', side: 'right' },
      { at: ctx => { const p = def.numC(ctx, 3); return p && { left: p[0] - 26, top: p[1] - 26, right: p[0] + 26, bottom: p[1] + 26, width: 52, height: 52 }; }, say: 'Tap a number to put the long hand on it.', side: 'right' },
      HELPBTN],
    geo, parseTime, clockTxt, span,
  };
  TK.define(def);
})();
