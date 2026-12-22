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
       hour   minutes in 1 hour, half an hour, a quarter of an hour: count in 5s round the clock
       day    hours in a day: the short hand goes round 2 times, 12 + 12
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
  const past = t => { const h = h12(t), m = t % 60; return !m ? `${h} o'clock` : m === 30 ? `half past ${h}` : m === 15 ? `quarter past ${h}` : m === 45 ? `quarter to ${oh(h + 1)}` : m < 30 ? `${m} minutes past ${h}` : m % 5 ? `${m} minutes past ${h}` : `${60 - m} minutes to ${oh(h + 1)}`; };
  // the word the problem itself uses for the time (its answer first), so the last step says what the class writes
  const wordsFor = (t, I) => { const a = I.answer + ' ' + I.text; return /past|\bto\b|o'?.?clock|quarter|half/i.test(a) || !/\d:\d\d/.test(a) ? past(t) : clockTxt(t, false); };
  function planOf(s, I) {
    if (!I) return null;
    const { y, o, g, a } = SM, Q = I.low, A = SM.lower(I.answer), t = s.ts[0], h = h12(t), m = t % 60, two = s.ts.length > 1;
    const T0 = { hh: t, mm: t % 60 };
    if (!s.endQ) { const dp = dayPlan(s, I); if (dp) return dp; }
    // hours in a day
    if (!two && /hours?.{0,12}in (1|a|one) day|1 day|new day starts|24 hours|a day is|hour hand goes round/.test(Q) && !/how long|unit/.test(Q) && I.ans.concat(TK.numsIn(I.how.join(' ')), TK.numsIn(I.tp)).includes(24) && !/week|\b[2-9] days/.test(Q)) {
      return { kind: 'day', eq: d => `${EQ('Hours in 1 day')}${TK.EQ.a('24', d)}`, steps: [
        { say: 'Start at 12 at night: midnight.', D: { ...T0, hh: 720, mm: 0, on: 'hm', note: 'Midnight' } },
        { say: `The short hand goes round 1 time: ${o('12 hours')}. Now it is noon.`, D: { hh: 720, mm: 0, on: 'hm', sw: [{ h: 1, a: 0, b: 360, c: 'o' }], note: '12 hours' }, turn: { h: 1 } },
        { say: `It goes round 1 more time: ${g('12 hours')}. It is midnight again.`, D: { hh: 720, mm: 0, on: 'hm', sw: [{ h: 1, a: 0, b: 360, c: 'g' }], note: '12 + 12' }, turn: { h: 1 } },
        { say: `12 + 12 = ${a('24 hours')}.` + SM.end('The short hand goes round 2 times each day.', '<b>1</b> day is <b>24</b> hours.'), D: { hh: 720, mm: 0, on: 'hm', sw: [{ h: 1, a: 0, b: 360, c: 'g' }], note: '12 + 12 = 24', ans: 1 } }] };
    }
    if (!two || (s.ts[1] - s.ts[0] + 720) % 720 === 0 || /(hour|minutes?) ?(=|in|:)/.test(Q)) {
      // minutes in an hour, or in a part of one
      const part = /three.quarters of an hour|3\/4 (of an )?hour/.test(Q) ? 45 : /half (of )?an hour|1\/2 (of an )?hour|half hour/.test(Q) ? 30 : /quarter of an hour|1\/4 (of an )?hour/.test(Q) ? 15 : /(how many minutes in|minutes in) (1|an|one) hour|1 hour ?(=|:)|count in 5s (a?round|round) the clock/.test(Q) ? 60 : 0;
      if (part && !/seconds/.test(Q) && SM.agrees(I, part)) {
        const nm = { 60: '1 hour', 30: 'Half an hour', 45: '3 quarters of an hour', 15: 'A quarter of an hour' }[part], k = part / 5;
        return { kind: 'hour', eq: d => `${EQ(nm)}${TK.EQ.a(part + ' minutes', d)}`, steps: [
          { say: part === 60 ? 'Start with the long hand on 12.' : part === 30 ? 'Start on 12. Half an hour is half way round.' : `Start on 12. A quarter is 1 of 4 equal parts of the clock.`, D: { hh: 0, mm: 0, on: 'm', cut: part < 60 ? (part === 30 ? 2 : 4) : 0 } },
          { say: `Turn the long hand to ${o(part === 60 ? '12 again' : k)}. Each number is 5 minutes.`, D: { hh: 0, mm: part % 60, on: 'm', cut: part < 60 ? (part === 30 ? 2 : 4) : 0, sw: [{ a: 0, b: part * 6, c: 'o' }] }, turn: { from: 0, to: part } },
          { say: `Count in 5s: ${say5(part)}.`, D: { hh: 0, mm: part % 60, on: 'm', sw: [{ a: 0, b: part * 6, c: 'o' }], five: [0, part] } },
          { say: `${nm} is ${a(part + ' minutes')}.` + SM.end(`${k} jumps of 5 is ${part}.`, part === 60 ? '<b>1</b> hour is <b>60</b> minutes.' : `${nm} is <b>${part}</b> minutes.`), D: { hh: 0, mm: part % 60, on: 'm', sw: [{ a: 0, b: part * 6, c: 'o' }], five: [0, part], note: part + ' minutes', ans: 1 } }] };
      }
    }
    if (two) {
      if (/true or false|a\.?m\.? or p\.?m|earl|later than|convert|turn/.test(Q) && !/minutes? later/.test(Q)) return null;
      let D = s.ts[1] - s.ts[0]; while (D <= 0) D += 720; if (s.ap) { D = s.ts[1] - s.ts[0]; while (D <= 0) D += DAY; } if (D > 720) return null;
      const end = s.ts[1], endAsk = s.endQ || /(end|finish|arriv|what) time|time is it|\blater\b|minutes? after|hours? after|time (is|will|does)|lasts? |ends? at _|takes? /.test(Q) && !/how long|how many (minutes|hours)|duration|find the minutes/.test(Q);
      const startAsk = /(find|circle|write|what is|draw) the start(ing)? time|when did .* (start|begin|leave)|what time did .* (start|begin|leave)|(minutes?|hours?) (before|earlier)/.test(Q);
      if (/every \d|next \d|24-hour|:00 is:/.test(Q) || D === 720) return null;
      if (startAsk) return backPlan(s, I, D);
      const H = Math.floor(D / 60), parts = []; let at = t;
      if (H) { parts.push({ d: H * 60, turn: H, c: 'p' }); at += H * 60; }
      let r = D - H * 60;
      if (r) { const to12 = 60 - at % 60, c = 'og'; let i = 0;
        if (r > to12 && at % 60) { parts.push({ d: to12, c: c[i++], to: 12 }); at += to12; r -= to12; }
        const up = (5 - at % 5) % 5; if (up && r > up && parts.length < 2) { parts.push({ d: up, c: c[i++] }); at += up; r -= up; }
        if (r) { parts.push({ d: r, c: c[Math.min(i, 1)] }); at += r; } }
      if (!parts.length || parts.length > 3) return null;
      const ok = endAsk ? timesIn(A + ' ; ' + (I.exact ? '' : SM.lower(I.how.join(' ; ') + ' ; ' + I.tp))).includes(end % 720) || SM.agrees(I, [h12(end), end % 60].filter(x => x)) : I.ans.includes(D) || (H && SM.agrees(I, D % 60 ? [H, D % 60] : H)) || (!I.exact && SM.agrees(I, D));
      if (!ok) return null;
      const useMin = !endAsk && (I.ans.includes(D) || D < 60 || /how many minutes|find the minutes|minutes from/.test(Q)), one = x => x >= 60 && x % 60 === 0 && !useMin ? W2.plural(x / 60, 'hour') : `${x} minutes`.replace(/^1 minutes/, '1 minute');
      const col = { o, g, p: x => `<span class="dm-p">${x}</span>` }, tot = useMin ? one(D) : minsTxt(D), ansT = endAsk ? clockTxt(end, s.ap) : tot;
      const st = [{ say: `Start at ${y(clockTxt(t, s.ap))}. ${m ? `The long hand is on ${m % 5 ? m + ' minutes' : m / 5}.` : 'The long hand is on 12.'}`, D: { hh: t, mm: m, on: 'hm', dig: clockTxt(t, s.ap) } }];
      let cur = t, sw = [];
      parts.forEach((p, i) => { const f = cur; cur += p.d; const n = p.turn ? { a: (f % 60) * 6, b: (f % 60) * 6 + 360, c: p.c, d: p.d } : { a: (f % 60) * 6, b: (f % 60) * 6 + p.d * 6, c: p.c, d: p.d }; sw = p.turn ? [n] : sw.filter(x => x.b - x.a < 360).concat([n]);
        st.push({ say: p.turn ? `${p.turn} full turn${p.turn > 1 ? 's' : ''} of the long hand: ${col[p.c](one(p.d))}. It is ${clockTxt(cur, s.ap)}.` : `Turn the long hand ${p.to === 12 ? 'on to 12' : cur % 60 % 5 ? `to ${cur % 60} minutes` : `to ${cur % 60 ? cur % 60 / 5 : 12}`}: ${col[p.c](`${i ? '+ ' : ''}${one(p.d)}`)}. It is ${clockTxt(cur, s.ap)}.`,
          D: { hh: cur, mm: cur % 60, on: 'hm', sw: sw.slice(), dig: clockTxt(cur, s.ap), digA: endAsk && i === parts.length - 1 && 0 }, turn: { from: f, to: cur } }); });
      const sum = parts.length > 1 ? parts.map(p => p.d).join(' + ') : '', last = st[st.length - 1];
      const ansS = endAsk ? `The long hand is on ${end % 60 ? (end % 60 % 5 ? end % 60 + ' minutes' : end % 60 / 5) : 12}. The end time is ${a(ansT)}.` : `${sum && (useMin || D < 60) ? `Add the turns: ${sum} = ` : 'In all: '}${a(tot)}.`;
      if (endAsk) last.D = { ...last.D, dig: '?' }, last.say = last.say.replace(/ It is [^.]+\.$/, '');
      st.push({ say: ansS + SM.end(endAsk ? `${sum && D < 60 ? sum + ' = ' + D + ' minutes. ' : ''}We counted on from the start time.` : 'We counted on from the start to the end.', endAsk ? `It ends at <b>${ansT}</b>.` : `It lasts <b>${tot}</b>.`),
        D: { ...last.D, dig: endAsk ? ansT : clockTxt(end, s.ap), note: endAsk ? '' : tot, ans: 1, digA: endAsk } });
      return { kind: 'span', eq: d => endAsk ? `${TK.EQ.g(clockTxt(t, s.ap))}${TK.EQ.op('+')}${TK.EQ.g(minsTxt(D))}${TK.EQ.op('=')}${TK.EQ.a(ansT, d)}` : `${TK.EQ.g(clockTxt(t, s.ap))}<span class="eq-op">to</span>${TK.EQ.g(clockTxt(end, s.ap))}${TK.EQ.op('=')}${TK.EQ.a(tot, d)}`, steps: st };
    }
    // one time: read it, or draw the hands
    if (/a\.?m\.? or p\.?m|a\.m\.\s?p\.m|unit|could be asleep|earli|latest|which one do you|noon|midnight|in 1 day|how many (numbers|hours|seconds)|acute|obtuse|angle|a digital clock\?/.test(Q) || /count in 5s:|= ?(hours|minutes|seconds)/.test(Q)) return null;
    const which = Q.match(/circle (the|all the) clocks? that shows?/), draw = !!which || /draw (the|a|both)? ?.{0,12}hands?|set the clock|make the clock|draws? /.test(Q), near = SM.lower([I.answer].concat(I.exact ? [] : I.how, I.exact ? [] : [I.tp]).join(' ; ')), pool = near + ' ; ' + Q;
    const asks = /what time|write the time|read the|circle the (time|clock)|circle another way|the time\b|says?:?|half past|quarter|o'?.?clock|minutes? (past|to)|show/.test(Q);
    const said = timesIn(near).includes(t % 720) || timesIn(Q).includes(t % 720) && draw || (I.ans.includes(h) && (!m || I.ans.includes(m) || I.ans.includes(60 - m) || /half|quarter/.test(near + Q))) || (I.ans.includes(oh(h + 1)) && m > 30 && (/to/.test(near + Q)));
    if (!asks || !said || !timesIn(pool).length && !I.ans.length) return null;
    const w = wordsFor(t, I), isTo = m > 30 && !(m % 5) && /\bto\b/.test(w), n5 = isTo ? 60 - m : m, k = m / 5;
    const claimT = I.claim ? timesIn(SM.lower(I.claim.say)) : [], claim = I.tf != null && claimT.length ? (claimT.includes(t % 720)) : null;
    if (claim != null && claim !== I.tf) return null;
    const lng = m === 0 ? `The long hand points to ${o('12')}: o'clock.` : m === 30 ? `The long hand points to ${o('6')}. It went half way round: half past.` : m === 15 ? `The long hand points to ${o('3')}. It went a quarter of the way round: quarter past.`
      : m === 45 && isTo ? `The long hand points to ${g('9')}. A quarter is left: quarter to.` : isTo ? `The long hand is on the left side: minutes to. Count back from 12 in 5s: ${g(say5(n5))}.`
        : m % 5 ? `Count the long hand in 5s from 12: ${say5(m - m % 5) || 'start at 0'}, then ${m % 5} more: ${o(m + ' minutes')}.` : `Count from 12 to the long hand in 5s: ${o(say5(m))}.`;
    const sweep = m ? [isTo ? { a: m * 6, b: 360, c: 'g' } : { a: 0, b: m * 6, c: 'o' }] : [], five = m === 0 || m === 15 || m === 30 || (m === 45 && isTo) ? null : isTo ? [60, m] : [0, m - m % 5];
    const sh = !m ? `The short hand points to ${y(h)}.` : isTo ? `The short hand is nearly at ${y(oh(h + 1))}. So it is "to ${oh(h + 1)}".` : `The short hand is past ${y(h)}, not yet at ${oh(h + 1)}.`;
    const fin = `${claim === null ? '' : claim ? 'Yes. ' : 'No. '}It is ${a(w)}.${claim === null ? '' : ` ${claim ? 'True' : 'False'}.`}` + SM.end(!m ? 'On 12, the long hand has 0 extra minutes.' : isTo ? 'The left side tells how many minutes are left.' : m === 30 ? 'Half of 60 minutes is 30 minutes.' : 'Each number on the clock is 5 minutes.', `It is <b>${w}</b>.`);
    const dg = clockTxt(t, s.ap), E = d => `${EQ(claim === null ? 'The time' : I.claim.who + ' is right?')}${TK.EQ.a(claim === null ? w : claim ? 'True' : 'False', d)}`;
    if (draw) {
      if (which && which[1] === 'all the' && ![0, 15, 30, 45].includes(m)) return null;
      const hw = !m ? `The short hand points right to ${y(h)}.` : `The short hand is ${m > 30 ? 'nearly at ' + oh(h + 1) : m === 30 ? `half way between ${h} and ${oh(h + 1)}` : 'just past ' + h}.`;
      return { kind: 'hands', eq: d => `${EQ('Show')}${TK.EQ.g(w)}`, steps: [
        { say: `We want ${y(w)}. Start with the long hand on 12.`, D: { hh: t, mm: 0, on: 'm', want: w } },
        { say: !m ? `O'clock: the long hand stays on ${o('12')}.` : isTo ? `Count back from 12: ${say5(n5)}. The long hand goes to ${g(k)}.` : m % 5 ? `Turn it to ${m} minutes: ${o(`${Math.floor(k)}, then ${m % 5} small marks`)}.` : `Count in 5s to ${m}: the long hand goes to ${o(k)}.`, D: { hh: t, mm: m, on: 'm', sw: sweep, five: isTo ? [60, m] : m ? [0, m - m % 5] : null }, turn: isTo ? { from: 60, to: m } : { from: 0, to: m } },
        { say: hw + (which && I.answer && I.answer.length < 14 ? ` Circle ${a(I.answer.replace(/^circle |\.$/gi, ''))}.` : '') + SM.end(!m ? "At o'clock the long hand is on 12." : 'The short hand moves too, slowly.', `Long hand on <b>${m % 5 ? m + ' minutes' : k || 12}</b>.`), D: { hh: t, mm: m, on: 'hm', sw: sweep, five: isTo ? [60, m] : m ? [0, m - m % 5] : null, ans: 1 }, turn: { h0: 1 } }] };
    }
    return { kind: 'read', eq: E, steps: [
      { say: 'Look at the short hand first. It tells the hour. ' + sh, D: { hh: t, mm: m, on: 'hm', lit: 'h' } },
      { say: lng, D: { hh: t, mm: m, on: 'hm', lit: 'm', sw: sweep, five } },
      { say: fin, D: { hh: t, mm: m, on: 'hm', sw: sweep, five, dig: s.dig === 'off' ? w : dg, digA: 1, ans: 1 } }] };
  }
  // the start time: from the end time back to 12, then back the rest
  function backPlan(s, I, D) {
    const { y, o, g, a } = SM, z = s.ts[1], st0 = ((z - D) % 720 + 720) % 720, m = z % 60;
    if (D >= 60 || !timesIn(SM.lower([I.answer].concat(I.how, [I.tp]).join(' ; '))).includes(s.ts[0] % 720)) return null;
    const p1 = m && D > m ? m : D, p2 = D - p1, mid = z - p1, sw1 = { a: (mid % 60) * 6, b: (mid % 60) * 6 + p1 * 6, c: 'o', d: -p1 }, sw2 = p2 && { a: (st0 % 60) * 6, b: (st0 % 60) * 6 + p2 * 6, c: 'g', d: -p2 };
    const T = t => clockTxt(t, s.ap), steps = [{ say: `Start at the end time: ${y(T(z))}. We go back ${D} minutes.`, D: { hh: z, mm: m, on: 'hm', dig: T(z) } },
      { say: `Turn the long hand back${p2 ? ' to 12' : ''}: ${o(p1 + ' minutes')}.${p2 ? ` It is ${T(mid)}.` : ''}`, D: { hh: mid, mm: mid % 60, on: 'hm', sw: [sw1], dig: p2 ? T(mid) : '?' }, turn: { from: z, to: mid } }];
    if (p2) steps.push({ say: `Turn it back ${g(p2 + ' more minutes')}.`, D: { hh: s.ts[0], mm: st0 % 60, on: 'hm', sw: [sw1, sw2], dig: '?' }, turn: { from: mid, to: mid - p2 } });
    steps.push({ say: `The start time is ${a(T(s.ts[0]))}.` + SM.end(`${p2 ? `${p1} + ${p2} = ${D} minutes. ` : ''}We counted back from the end time.`, `It starts at <b>${T(s.ts[0])}</b>.`), D: { hh: s.ts[0], mm: st0 % 60, on: 'hm', sw: p2 ? [sw1, sw2] : [sw1], dig: T(s.ts[0]), digA: 1, ans: 1 } });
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
      const B = n => ({ hh: pick.v, mm: pick.v % 60, on: 'hm', day: n });
      return { kind: 'day bar', eq: d => `${EQ(ask === 'order' ? 'In order' : ask === 'latest' ? 'Latest' : 'Earliest')}${TK.EQ.a(res, d)}`, steps: [
        { say: 'The day starts at midnight. a.m. is before noon. p.m. is after noon.', D: B([]) },
        am.length ? { say: `Put the a.m. times on first: ${am.sort((p, q) => p.v - q.v).map(x => y(x.w)).join(', ')}.`, D: B(am) } : null,
        pm.length ? { say: `${am.length ? 'Then the' : 'Put on the'} p.m. times: ${pm.sort((p, q) => p.v - q.v).map(x => y(x.w)).join(', ')}.`, D: B(L) } : null,
        { say: (ask === 'order' ? `Read from left to right: ${S.map(x => a(x.w)).join(', ')}.` : `The ${ask} is ${ask === 'latest' ? 'last' : 'first'} on the day bar: ${a(pick.w)}.`) + SM.end(S.some(x => x.v < 60 || (x.v >= 720 && x.v < 780)) ? '12 is the first hour after midnight and after noon.' : 'Every a.m. time comes before every p.m. time.', 'First <b>a.m.</b>, then <b>p.m.</b>'), D: { ...B(L), dayA: ask === 'order' ? S.map(x => x.v) : [pick.v], ans: 1 } }].filter(Boolean) };
    }
    if (/a\.m\.? ?(or )?p\.m|am or pm/.test(Q0) && L.length === 0 && /^\W*(a|p)\.?m/.test(A || SM.lower(I.how[I.how.length - 1] || '').replace(/^(circle|write) /, ''))) {
      const pm = /^\W*(?:circle |write )?p/.test(A), v = t + (pm ? 720 : 0), w = pm ? 'p.m.' : 'a.m.', T = clockTxt(t, false);
      const clue = (Q.match(/morning|breakfast|afternoon|evening|night|lunch|dinner|supper|sunrise|sunset|noon|bed/) || [])[0];
      return { kind: 'am pm', eq: d => `${TK.EQ.g(T)}${TK.EQ.a(w, d)}`, steps: [
        { say: `The clock shows ${y(T)}. This comes 2 times each day.`, D: { hh: v, mm: v % 60, on: 'hm', day: [{ v: t, w: T }, { v: t + 720, w: T }] } },
        { say: clue ? `Find the clue: ${y(clue)}. That is ${pm ? 'after' : 'before'} noon.` : `The picture is the clue. It is ${pm ? 'after' : 'before'} noon.`, D: { hh: v, mm: v % 60, on: 'hm', day: [{ v, w: T }] } },
        { say: `${pm ? 'After' : 'Before'} noon is ${a(w)}.` + SM.end('a.m. is midnight to noon. p.m. is noon to midnight.', `<b>${T} ${w}</b> is ${pm ? 'after' : 'before'} noon.`), D: { hh: v, mm: v % 60, on: 'hm', day: [{ v, w: `${T} ${w}` }], dayA: [v], ans: 1 } }] };
    }
    return null;
  }
  const EQ = t => `<span class="eq-op">${TK.util.esc(t)}</span><span class="eq-op">=</span>`;
  // the step's picture: one big clock with its sweeps, the 5s round the rim, the time under it
  function drawDm(ctx, D) {
    const r = D.day ? 176 : 196, cx = 280, cy = D.day ? 188 : 262, W = 560, foot = D.day ? 176 : D.dig || D.note || D.want ? 92 : 8, H = 2 * cy - 8 + foot, C = D.sw || [];
    const at = (deg, q) => [cx + Math.sin(deg * Math.PI / 180) * q, cy - Math.cos(deg * Math.PI / 180) * q];
    const wedge = (a, b, q) => { if (b - a >= 359.9) return `M${cx} ${cy - q} A${q} ${q} 0 1 1 ${cx - 0.1} ${cy - q} Z`; const p = at(a, q), z = at(b, q); return `M${cx} ${cy} L${p[0].toFixed(1)} ${p[1].toFixed(1)} A${q} ${q} 0 ${b - a > 180 ? 1 : 0} 1 ${z[0].toFixed(1)} ${z[1].toFixed(1)} Z`; };
    let g = `<circle class="ck-face" cx="${cx}" cy="${cy}" r="${r}"/>`;
    C.forEach((x, i) => { const q = x.h ? r * 0.56 : r * 0.68; g += `<path data-sw="${i}" d="${wedge(x.a, x.b, q)}" fill="${PC[x.c][0]}" stroke="${PC[x.c][1]}" stroke-width="4" stroke-linejoin="round"/>`; });
    if (D.cut) for (let k = 0; k < D.cut; k++) { const p = at(k * 360 / D.cut, r * 0.68); g += `<line x1="${cx}" y1="${cy}" x2="${p[0]}" y2="${p[1]}" stroke="#7b8896" stroke-width="3" stroke-dasharray="8 7"/>`; }
    for (let k = 0; k < 60; k++) { const p = at(k * 6, r - 6), q = at(k * 6, r - (k % 5 ? 14 : 22)); g += `<line class="ck-tick" x1="${p[0]}" y1="${p[1]}" x2="${q[0]}" y2="${q[1]}" stroke-width="${k % 5 ? 2 : 5}"/>`; }
    const hA = ((D.hh / 60) % 12) * 30, mA = D.mm * 6, hand = (deg, L, w, cls, id, lit) => `<g data-dh="${id}" transform="rotate(${deg} ${cx} ${cy})">${lit ? `<line x1="${cx}" y1="${cy}" x2="${cx}" y2="${cy - L}" stroke="#ffd43b" stroke-width="${w + 14}" stroke-linecap="round"/>` : ''}<line class="${cls}" x1="${cx}" y1="${cy + 18}" x2="${cx}" y2="${cy - L}" stroke-width="${w}"/></g>`;
    if (/h/.test(D.on)) g += hand(hA, r * 0.45, 17, 'ck-h', 'h', D.lit === 'h');
    if (/m/.test(D.on)) g += hand(mA, r * 0.66, 10, 'ck-m', 'm', D.lit === 'm');
    for (let k = 1; k <= 12; k++) { const p = at(k * 30, r * 0.79); g += `<text class="ck-num" x="${p[0].toFixed(1)}" y="${(p[1] + 1).toFixed(1)}" font-size="36" text-anchor="middle" dominant-baseline="middle">${k}</text>`; }
    g += `<circle class="ck-pin" cx="${cx}" cy="${cy}" r="11"/>`;
    // the 5s, counted round the rim: on from 12 (past), or back from 12 (to)
    if (D.five) { const [a, b] = D.five, back = b < a, c = back ? 'g' : 'o', n = Math.abs(b - a) / 5; for (let k = 1; k <= n; k++) { const p = at((back ? 60 - k * 5 : k * 5) * 6, r + 30);
      g += `<g data-five="${k}"><circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="32" fill="${PC[c][0]}" stroke="${PC[c][1]}" stroke-width="3"/><text x="${p[0].toFixed(1)}" y="${(p[1] + 1).toFixed(1)}" font-size="34" font-weight="800" fill="#1d2733" text-anchor="middle" dominant-baseline="middle">${k * 5}</text></g>`; } }
    // how much each sweep is, at its middle
    C.forEach((x, i) => { if (!x.d || C.length < 2 && x.b - x.a < 40) return; const p = at((x.a + x.b) / 2, r + 32), t = (x.d < 0 ? '−' : '+') + Math.abs(x.d); g += `<g data-sl="${i}"><rect x="${(p[0] - 36).toFixed(1)}" y="${(p[1] - 22).toFixed(1)}" width="72" height="44" rx="12" fill="${PC[x.c][0]}" stroke="${PC[x.c][1]}" stroke-width="3"/><text x="${p[0].toFixed(1)}" y="${(p[1] + 1).toFixed(1)}" font-size="28" font-weight="800" fill="#1d2733" text-anchor="middle" dominant-baseline="middle">${t}</text></g>`; });
    const ft = D.note || D.dig || D.want; if (ft) { const bl = D.note ? D.ans : D.digA, fs = 42, w = Math.max(190, ft.length * fs * 0.56 + 44), yy = 2 * cy + 38; g += `<g data-ft="1"><rect x="${cx - w / 2}" y="${yy - 35}" width="${w}" height="70" rx="14" fill="${D.want ? '#fde68a' : '#fff'}" stroke="${D.want ? '#d4a514' : bl ? '#1857b8' : '#1d2733'}" stroke-width="4"/><text x="${cx}" y="${yy + 2}" font-size="${fs}" font-weight="800" fill="${bl ? '#1857b8' : '#1d2733'}" text-anchor="middle" dominant-baseline="middle">${TK.util.esc(ft)}</text></g>`; }
    if (D.day) {
      const x0 = 20, x1 = W - 20, y = 2 * cy + 92, px = v => x0 + (v / 1440) * (x1 - x0), mid = px(720), tx = (x, yy, t, fs, c, an) => `<text x="${x.toFixed(1)}" y="${yy}" font-size="${fs}" font-weight="800" fill="${c || '#1d2733'}" text-anchor="${an || 'middle'}" dominant-baseline="middle">${TK.util.esc(t)}</text>`;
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
      const D = x.D, cx = 280, cy = 262, hd = k => svg.querySelector(`[data-dh="${k}"]`), org = `${cx}px ${cy}px`, sw = [...svg.querySelectorAll('[data-sw]')], new1 = sw[sw.length - 1];
      const rot = (el, d0, ms, o) => el && q.to(el, Array.from({ length: 13 }, (_, i) => ({ transform: `rotate(${(d0[0] + (d0[1] - d0[0]) * i / 12).toFixed(2)}deg)`, transformOrigin: org })), Object.assign({ ms }, o));
      if (x.turn) {
        const T = x.turn;
        if (T.h0) { q.fade(hd('h'), { ms: 600 }); q.light(hd('h').querySelectorAll('line')); }
        else if (T.h) { const h1 = ((D.hh / 60) % 12) * 30; rot(hd('h'), [h1 - 360, h1], 2200); if (new1) q.fade(new1, { with: true, ms: 1800 }); }
        else { const d = T.to - T.from, ms = Math.min(2400, 700 + Math.abs(d) * 26), hA = ((D.hh / 60) % 12) * 30; rot(hd('m'), [D.mm * 6 - d * 6, D.mm * 6], ms); if (/h/.test(D.on)) rot(hd('h'), [hA - d / 2, hA], ms, { with: true }); if (new1) q.fade(new1, { with: true, ms }); }
        const l = svg.querySelectorAll('[data-sl]'); if (l.length) q.fade(l[l.length - 1]);
      } else if (D.lit && !D.five) q.light(svg.querySelectorAll(`[data-dh="${D.lit}"] line:first-child`));
      const f = svg.querySelectorAll('[data-five]'); if (f.length && !D.ans) { if (sw.length && !x.turn) q.fade(sw); q.appear(f, { gap: Math.min(420, 3600 / f.length) }); }
      if (D.day) { const ks = svg.querySelectorAll('[data-dk]'); if (ks.length && !D.ans) q.appear(ks, { gap: 500 }); else if (D.ans) q.light(svg.querySelectorAll((D.dayA || []).map(v => `[data-dk="${v}"] rect`).join(','))); }
      if (D.ans) q.fade(svg.querySelector('[data-ft]') || []);
      return q;
    };
  }
  function demo(ctx, P) {
    if (!ctx.start || !SM) return null;
    const S0 = JSON.parse(ctx.start); let p = null; try { p = planOf(S0, SM.info(P)); } catch (e) { p = null; }
    return p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map(x => ({ say: x.say, run: S => { S.dm = x.D; }, mo: moveDm(x) })) });
  }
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
        g += `<g data-num="${k}" data-c="${i}"><circle class="ck-numhit" cx="${nx}" cy="${ny}" r="${r * 0.13}"/><text class="ck-num" x="${nx}" y="${ny + 1}" font-size="${r * 0.17}" text-anchor="middle" dominant-baseline="middle">${k}</text></g>`;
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
      'Add an end clock (in the gear) for the time between: the hops on the time line count the hours and minutes.',
      'Color the hands with the magic pen when students mix them up: hour hand blue, minute hand red.'],
    coach: [
      { at: ctx => { const p = def.handC(ctx, 'm0', 0.5); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the long hand to change the time.', side: 'right' },
      { at: ctx => { const p = def.numC(ctx, 3); return p && { left: p[0] - 26, top: p[1] - 26, right: p[0] + 26, bottom: p[1] + 26, width: 52, height: 52 }; }, say: 'Tap a number to put the long hand on it.', side: 'right' },
      HELPBTN],
    geo, parseTime, clockTxt, span,
  };
  TK.define(def);
})();
