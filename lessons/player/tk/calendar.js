/* Kit tool: calendar (a month, or the months of the year). Key and set-up keys as before:
   { k: 'calendar', month: 'March' | 3, year, start: 'Tuesday' | 0-6 (the 1st's weekday), days: 28-31, highlight: [dates],
     from, to (two dates: the days between, a "?" until shown), mode: 'year', weekStart: 'Monday', hide: true }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a date = count from here (tap another date = count to
   there; a third tap starts again); drag from one date to another = the same; tap the "?" under the picture to see the
   days between; in the year, tap a month to open it. Under the picture: Month − / + (the next or last month) and
   1 week later (from the picked date). Behind the gear: Month | Year, Week starts Sunday | Monday, The 1st is a − / +,
   Days in the month − / +, Highlight the picked date. Readings: Days between (a "?"), and in the
   year, Months in the year (or Days in the year when the problem asks for days) (a "?"). highlight: [2, 1] (2 dates side by
   side): today lit, the other date is the answer (The day before / after, a "?", blue once shown). Show steps (and Show me):
   count on a week at a time from the first date, then the days left; or today, then 1 day back (or on). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const WD = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  const mLen = (m, y) => new Date(y, m + 1, 0).getDate();
  const monthIdx = v => { if (v == null || v === '') return -1; const n = +v; if (Number.isInteger(n) && n >= 1 && n <= 12) return n - 1; const s = String(v).toLowerCase().slice(0, 3); return MONTHS.findIndex(m => m.toLowerCase().startsWith(s)); };
  const dayIdx = v => { if (v == null || v === '') return -1; const n = +v; if (Number.isInteger(n) && n >= 0 && n <= 6) return n; const s = String(v).toLowerCase().slice(0, 3); return WD.findIndex(d => d.toLowerCase().startsWith(s)); };
  const CW = 110, CH = 88, X0 = 6, TT = 64, DH = 40;
  const geo = s => { const lead = (s.first - s.ws + 7) % 7, rows = Math.ceil((lead + s.len) / 7); return { lead, rows, W: 7 * CW + 2 * X0, H: TT + DH + rows * CH + 6, at: d => { const k = lead + d - 1; return [X0 + (k % 7) * CW, TT + DH + Math.floor(k / 7) * CH]; } }; };
  const span = s => [Math.min(...s.pick), Math.max(...s.pick)];
  const yearDays = s => mLen(1, s.y) === 29 ? '366' : '365';
  const between = s => s.pick.length === 2 ? Math.abs(s.pick[1] - s.pick[0]) : null;
  const daysTxt = n => { const w = Math.floor(n / 7), r = n % 7; return W2.plural(n, 'day') + (w ? ` = ${W2.plural(w, 'week')}${r ? ' and ' + W2.plural(r, 'day') : ''}` : ''); };
  const BL = x => `<span style="color:var(--dm-blue)">${TK.util.esc(x)}</span>`;          // an answer: blue
  const ansOn = s => s.view === 'month' && s.ans != null && s.ans <= s.len && !s.pick.length;
  const today = s => +Object.keys(s.hl).find(d => Math.abs(d - s.ans) === 1);
  const dayName = (s, d) => `${WD[(s.first + d - 1) % 7]} ${d}`;
/*DM*/
  /* ---------------- Show me (Tim, 22 Dec): works the problem on a row of days or months, weeks in rows, or the month itself.
     D: cells [{ t, s (small line), c (color), q (a "?" until found) }], cols, title, head, hc (lit column names), side (row
     totals), hops [[from, to, color]], count (the lit cells come in one at a time), foot. */
  const SM = window.AwsajSM, dq = () => window.AwsajDataQ, DW = 620, W3 = WD.map(d => d.slice(0, 3)), ML = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  function planOf(I, s) {
    if (!I) return null; const { y, o, g, a } = SM, E = TK.EQ, Q = I.low, near = SM.lower(I.exact ? I.answer : [I.answer].concat(I.how).join(' ; ')), nums = TK.numsIn(near), op = t => `<span class="eq-op">${t}</span>`, out = (kind, L, eq) => ({ kind, eq, L });
    const has = w => near.includes(SM.lower(w)), yn = (I.answer.match(/^\s*(?:circle )?(true|false|yes|no)\b/i) || [])[1], YN = yn && yn[0].toUpperCase() + yn.slice(1).toLowerCase(), eqv = (n, u, t) => d => `${E.g(n)}${op(t || '=')}${E.a(u, d)}`, DR = 'sunday|monday|tuesday|wednesday|thursday|friday|saturday', MR = MONTHS.join('|').toLowerCase(), ord = n => n + (['th', 'st', 'nd', 'rd'][n % 100 > 10 && n % 100 < 14 ? 0 : n % 10] || 'th'), foot = (t, c) => ({ t, c: c || 'a' });
    const monthsIn = t => (t.match(new RegExp(MR, 'gi')) || []).map(m => MONTHS.findIndex(x => x.toLowerCase() === m.toLowerCase()));
    // the month as a grid; hi: { date: color }
    const grid = (hi, X) => { X = X || {}; const lead = (s.first - s.ws + 7) % 7, cells = Array.from({ length: lead }, () => ({ t: '' })); for (let d = 1; d <= (X.len || s.len); d++) cells.push({ t: d, c: hi && hi[d], d }); return Object.assign({ cells, cols: 7, title: MONTHS[s.m], head: Array.from({ length: 7 }, (_, k) => W3[(k + s.ws) % 7]) }, X); };
    const wd = d => (s.first + d - 1) % 7, col = d => (wd(d) - s.ws + 7) % 7;
    // the 12 months in order
    const year = (c, X) => Object.assign({ cells: MONTHS.map((m, i) => ({ t: m, c: c && c[i], s: X && X.days ? X.days[i] : '' })), cols: 4 }, X, { days: 0 });
    const weeks = (n, k, X) => Object.assign({ cells: Array.from({ length: 7 * n }, (_, i) => ({ t: W3[i % 7], c: i < 7 * k ? (n > 1 && Math.floor(i / 7) % 2 ? 'g' : 'o') : '' })), cols: 7, count: n === 1, side: n > 1 ? Array.from({ length: n }, (_, i) => i < k ? String(7 * (i + 1)) : '') : null }, X);

    /* one day or month on or back */
    const step = (names, i, k, unit, X) => { X = X || {}; const N = names.length, j = (i + k + N) % N, isD = N === 7, L = isD ? (i === 6 && k > 0 ? 8 : 7) : 5, at0 = isD ? (i === 0 && k < 0 ? 6 : 0) : (i - 2 + N) % N, n2 = isD && i === 0 && k < 0 ? 8 : L, idx = p => (at0 + p) % N, pi = isD ? (i === 0 && k < 0 ? 1 : i) : 2, pj = pi + k, D = (st, Z) => Object.assign({ cells: Array.from({ length: n2 }, (_, p) => ({ t: isD ? W3[idx(p)] : names[idx(p)], c: p === pi ? 'y' : p === pj && st > 2 ? 'a' : '', q: p === pj && st < 3 && !X.open })), cols: n2, hops: st > 1 ? [[pi, pj, k > 0 ? 'g' : 'o']] : null }, Z), A = names[j], word = k > 0 ? 'after' : 'before';
      return out(word, [{ say: `${X.start || 'Start on'} ${y(names[i])}.`, D: D(1) }, { say: X.go || `${word[0].toUpperCase() + word.slice(1)} means go ${(k > 0 ? g : o)(k > 0 ? 'on 1 ' + unit : 'back 1 ' + unit)}.`, D: D(2) }, X.last ? { say: X.last(A) + SM.end(X.why, X.echo), D: D(3, { foot: foot(YN) }) } : { say: `The ${unit} is ${a(A)}.` + SM.end(isD && (i === 6 && k > 0 || i === 0 && k < 0) ? 'After Saturday, the week starts again.' : `The ${unit}s always go in the same order.`, `<b>${A}</b> comes ${word} ${names[i]}.`), D: D(3, { foot: foot(A) }) }], X.last ? d => `${op('Is it true?')}${E.a(YN, d)}` : d => `${op(`The ${unit} ${word}`)}${E.g(names[i])}${op('=')}${E.a(A, d)}`); };
    const lst = (names, r, unit) => { const ix = w => names.findIndex(n => n.toLowerCase() === w); let m, c;
      if ((c = Q.match(new RegExp(`["] ?(${r}) comes (after|before) (${r})`))) && yn) { const i = ix(c[3]), k = c[2] === 'after' ? 1 : -1, ok = names[(i + k + names.length) % names.length].toLowerCase() === c[1]; if (ok !== (YN === 'True')) return null; return step(names, i, k, unit, { open: 1, last: A => `The ${unit} ${c[2]} is ${A}, ${ok ? 'so' : 'not'} ${names[ix(c[1])]}. ${a(YN)}.`, why: `${names[i]} is ${ok ? c[2] === 'after' ? 'before' : 'after' : c[2] === 'after' ? 'after' : 'before'} ${names[ix(c[1])]}.`, echo: `<b>${names[(i + k + names.length) % names.length]}</b> comes ${c[2]} ${names[i]}.` }); }
      if (unit === 'day' && /after saturday,? the week stops/.test(Q) && YN === 'False') return step(names, 6, 1, unit, { last: () => `Sunday comes next. The week does not stop. ${a('False')}.`, why: 'After Saturday, the week starts again.', echo: 'After Saturday comes <b>Sunday</b>.' });
      if (yn) return null;
      if (unit === 'day' && /yesterday/.test(Q) && (m = Q.match(new RegExp(`today is (${r})`))) && /yesterday \(/.test(near)) { const i = ix(m[1]), D = (n, X) => Object.assign({ cells: W3.map((t, p) => ({ t, c: p === i ? 'y' : p === i - 1 && n > 1 ? 'o' : p === i + 1 && n > 2 ? 'g' : '' })), cols: 7, hops: n > 2 ? [[i, i + 1, 'g']] : n > 1 ? [[i, i - 1, 'o']] : null }, X); if (i < 1 || i > 5 || !has(names[i - 1])) return null; return out('yesterday', [{ say: `Today is ${y(names[i])}.`, D: D(1) }, { say: `Yesterday was 1 day back: ${o(names[i - 1])}. Tell what we did.`, D: D(2) }, { say: `Tomorrow is 1 day on: ${g(names[i + 1])}. Tell what we will do.` + SM.end('Yesterday is over. Tomorrow has not come yet.', `Yesterday was <b>${names[i - 1]}</b>.`), D: D(3) }], d => `${op('Yesterday =')}${E.a(names[i - 1], d)}`); }
      let i = -1, k = 0, X = {};
      if ((m = Q.match(new RegExp(`(?:the (?:day|month) |comes )(after|before) (${r})`)))) { i = ix(m[2]); k = m[1] === 'after' ? 1 : -1; }
      else if ((m = Q.match(new RegExp(`today is (${r}).*?(tomorrow|yesterday)`)))) { i = ix(m[1]); k = m[2] === 'tomorrow' ? 1 : -1; X = { start: 'Today is', go: k > 0 ? `Tomorrow is the next day. Go ${g('on 1 day')}.` : `Yesterday was the day before. Go ${o('back 1 day')}.` }; }
      else if ((m = Q.match(new RegExp(`tomorrow is (${r}).*today`)))) { i = ix(m[1]); k = -1; X = { start: 'Tomorrow is', go: `Today is the day before. Go ${o('back 1 day')}.` }; }
      if (i >= 0) return has(names[(i + k + names.length) % names.length]) || !I.exact && !names.some(has) ? step(names, i, k, unit, X) : null;
      return null; };
    const p1 = lst(WD, DR, 'day') || lst(MONTHS, MR, 'month'); if (p1) return p1;

    /* the missing day or month: say them in order up to the gap */
    if (/missing/.test(Q) && !/month ?days/.test(Q) || /[a-z], ,|, _+,/.test(Q)) { const D0 = WD.find(d => new RegExp('^' + d, 'i').test(I.answer)), M0 = MONTHS.find(d => new RegExp('^' + d, 'i').test(I.answer)) || (() => { const ms = monthsIn(Q.split(/[?.]/)[0]); return ms.length === 3 && ms[1] === ms[0] + 1 && ms[2] === ms[1] + 2 ? MONTHS[ms[1] + 1] : null; })(), isD = !!D0; if (!D0 && !M0) return null;
      const names = isD ? WD : MONTHS, i = names.indexOf(D0 || M0), un = isD ? 'day' : 'month', cells0 = isD ? W3.map((t, p) => p) : (p => p < 0 ? null : [p, p + 1, p + 2, p + 3, p + 4].filter(q => q < 12))(Math.max(0, i - 2)); if (i < 1 || i >= names.length - 1) return null;
      const seen = isD ? null : new Set(monthsIn(Q)); if (seen && (!seen.has(i - 1) || !seen.has(i + 1))) return null; const D = (n, X) => Object.assign({ cells: cells0.map(p => ({ t: isD ? W3[p] : MONTHS[p], c: p === i ? (n > 2 ? 'a' : '') : p < i && n > 0 ? 'o' : p === i + 1 && n > 1 ? 'g' : '', q: p === i && n < 3 })), cols: cells0.length, count: 1 }, X);
      return out('missing', [{ say: `Say the ${un}s in order. Stop at ${o(names[i - 1])}.`, D: D(1) }, { say: `The missing ${un} is after ${o(names[i - 1])} and before ${g(names[i + 1])}.`, D: D(2) }, { say: `The missing ${un} is ${a(names[i])}.` + SM.end(`The ${un}s always go in the same order.`, `<b>${names[i]}</b> comes after ${names[i - 1]}.`), D: D(3, { foot: foot(names[i]) }) }], d => `${op(`The missing ${un} =`)}${E.a(names[i], d)}`); }

    /* leap years, and the days in a year */
    if (/leap year has|a year has days/.test(Q) || /leap/.test(Q) && /february/.test(Q)) { if (/february/.test(Q)) { if (!nums.includes(29)) return null; const D = (n, X) => { const h = {}; if (n > 0) for (let d = 1; d <= 28; d++) h[d] = 'o'; if (n > 1) h[29] = 'a'; const d = grid(h, Object.assign({ len: n > 1 ? 29 : 28 }, X)); d.title = 'February'; return d; };
        return out('leap', [{ say: 'This is February.', D: D(0) }, { say: `In most years, February has ${o('28 days')}.`, D: D(1) }, { say: `A leap year has 1 more day. 28 + 1 = ${a(29)}.` + SM.end('A leap year has 1 extra day, in February.', 'In a leap year, February has <b>29 days</b>.'), D: D(2, { foot: foot('29 days') }) }], d => `${E.g(28)}${op('+')}${E.g(1)}${op('=')}${E.a('29 days', d)}`); }
      const tf = /true or false/.test(Q); if (tf ? YN !== 'True' : !nums.includes(366)) return null; const D = (n, X) => Object.assign({ cells: [{ t: '365 days', s: 'a year', c: 'o' }].concat(n > 1 ? [{ t: '+ 1 day', s: '29 February', c: 'g' }] : [], n > 2 ? [{ t: '366 days', s: 'a leap year', c: 'a' }] : []), cols: 3 }, X);
      return out('leap', [{ say: `A year has ${o('365 days')}.`, D: D(1) }, { say: `A leap year has ${g('1 more day')}. It is February 29.`, D: D(2) }, { say: tf ? `365 + 1 = 366. It is ${a('True')}.` + SM.end('A leap year has 1 extra day.', 'A leap year has <b>366 days</b>.') : `365 + 1 = ${a('366 days')}.` + SM.end('A leap year has 1 extra day.', 'A leap year has <b>366 days</b>.'), D: D(3, { foot: foot(tf ? 'True' : '365 days and 366 days') }) }], d => tf ? `${op('Is it true?')}${E.a('True', d)}` : `${E.g(365)}${op('+')}${E.g(1)}${op('=')}${E.a(366, d)}`); }

    /* months of the year: how many, the first, between 2 months, 30 or 31 days */
    { const cl = Q.match(/a year has (\d+) months/), W = cl && (+cl[1] === 12 ? 'True' : 'False'); if (cl ? YN === W : /count the months|how many months in (?:a|1) year|months in 1 year/.test(Q) && nums.includes(12)) { const D = (k, X) => year(MONTHS.map((_, i) => i < k ? (Math.floor(i / 4) === 1 ? 'g' : 'o') : ''), Object.assign({ count: 1, side: [4, 8, 12].map(n => n <= k ? String(n) : '') }, X)); return out('months', [{ say: 'Count the months. Go across each row.', D: D(0) }, { say: `Row 1 ends at ${o(4)}.`, D: D(4) }, { say: `Row 2 ends at ${g(8)}.`, D: D(8) }, { say: (cl ? `Row 3 ends at 12, not ${cl[1]}. ${a(W)}.` : `Row 3 ends at ${a(12)}.`) + SM.end('January is month 1. December is month 12.', 'A year has <b>12 months</b>.'), D: D(12, { foot: foot(cl ? W : '12 months') }) }], d => cl ? `${op('Is it true?')}${E.a(W, d)}` : `${op('Months in a year =')}${E.a(12, d)}`); } }
    if (/first month of the year/.test(Q) && has('January')) return out('first', [{ say: 'These are the months in order.', D: year() }, { say: `Start at number 1. It is ${a('January')}.` + SM.end('A new year starts on 1 January.', '<b>January</b> is the first month.'), D: year({ 0: 'a' }, { foot: foot('January') }) }], d => `${op('The first month =')}${E.a('January', d)}`);
    { const m = Q.match(new RegExp(`months between (${MR}) and (${MR})`)); if (m) { const i = monthIdx(m[1]), j = monthIdx(m[2]), N = MONTHS.slice(i + 1, j); if (j - i < 2 || !N.every(has)) return null; const c = {}; c[i] = 'y'; c[j] = 'y'; const c2 = Object.assign({}, c); for (let k = i + 1; k < j; k++) c2[k] = 'a'; const l = N.slice(0, -1).join(', ') + (N.length > 1 ? ' and ' : '') + N[N.length - 1]; return out('between', [{ say: 'These are the months in order.', D: year() }, { say: `Find ${y(MONTHS[i])} and ${y(MONTHS[j])}.`, D: year(c) }, { say: `Between them are ${a(l)}.` + SM.end('Do not count the months at the ends.', `<b>${N.length} months</b> are in between.`), D: year(c2, { count: 1, foot: foot(N.join(', ')) }) }], d => `${op('Between =')}${E.a(N.join(', '), d)}`); } }
    { const m = Q.match(/months with (30|31) days/); if (m) { const ms = monthsIn(I.text), N = ms.filter(i => ML[i] === +m[1]); if (ms.length < 2 || ms.length > 6 || !N.length || !N.every(i => has(MONTHS[i])) || ms.some(i => ML[i] !== +m[1] && has(MONTHS[i]))) return null; const D = (n, X) => Object.assign({ cells: ms.map(i => ({ t: MONTHS[i], s: n > 0 ? ML[i] + ' days' : '', c: n > 1 && N.includes(i) ? 'a' : '' })), cols: Math.min(4, ms.length), count: 1 }, X), l = N.map(i => MONTHS[i]).join(' and '); return out('days', [{ say: 'Look at each month.', D: D(0) }, { say: 'Write how many days each month has.', D: D(1) }, { say: `The months with ${m[1]} days are ${a(l)}.` + SM.end('Months have 30 or 31 days. February has 28 or 29.', `<b>${l}</b> have ${m[1]} days.`), D: D(2, { foot: foot(l) }) }], d => `${op(m[1] + ' days:')}${E.a(l, d)}`); } }
    if (/month ?days/.test(Q)) { const ms = monthsIn(I.text), gap = ms.filter(i => !new RegExp(MONTHS[i] + ' ?\\d', 'i').test(I.text)); if (ms.length < 3 || ms.length > 6 || !gap.length || gap.length > 2 || !gap.every(i => nums.includes(ML[i]))) return null; const D = (n, X) => Object.assign({ cells: ms.map(i => { const g0 = gap.indexOf(i); return { t: MONTHS[i], s: g0 < 0 || g0 < n ? ML[i] + ' days' : '? days', c: g0 >= 0 && g0 < n ? 'a' : g0 === n ? 'y' : '' }; }), cols: ms.length > 4 ? 3 : ms.length }, X); return out('days', [{ say: `Find the months with no number: ${gap.map(i => y(MONTHS[i])).join(' and ')}.`, D: D(0) }].concat(gap.map((i, k) => ({ say: `${MONTHS[i]} has ${a(ML[i] + ' days')}.` + (k === gap.length - 1 ? SM.end('Each month has its own number of days.', `${MONTHS[i]} has <b>${ML[i]} days</b>.`) : ''), D: D(k + 1) }))), d => `${op('Missing days:')}${E.a(gap.map(i => ML[i]).join(' and '), d)}`); }
    { const m = Q.match(new RegExp(`\\bdays (?:are )?in (${MR})`)); if (m) { const i = monthIdx(m[1]), n = ML[i]; if (i === 1 || !nums.includes(n)) return null; if (s.view !== 'year' && s.m === i) { const D = (k, X) => { const h = {}; for (let d = 1; d <= k; d++) h[d] = 'o'; if (k === n) h[n] = 'a'; return grid(h, X); }; return out('days', [{ say: `This is ${y(MONTHS[i])}. Count the days.`, D: grid() }, { say: `4 full weeks are ${o('28 days')}.`, D: D(28) }, { say: `The last date is ${a(n)}. ${MONTHS[i]} has ${n} days.` + SM.end('The last date tells how many days.', `${MONTHS[i]} has <b>${n} days</b>.`), D: D(n, { foot: foot(n + ' days') }) }], d => `${op(`Days in ${MONTHS[i]} =`)}${E.a(n, d)}`); }
      const all = ML.map((v, k) => k === 1 ? '28 or 29' : String(v)); return out('days', [{ say: 'The chart shows the days in each month.', D: year(null, { days: all.map((v, k) => k === i ? '?' : v) }) }, { say: `Find ${y(MONTHS[i])}.`, D: year({ [i]: 'y' }, { days: all.map((v, k) => k === i ? '?' : v) }) }, { say: `Read the number: ${a(n + ' days')}.` + SM.end('The number in the box tells the days.', `${MONTHS[i]} has <b>${n} days</b>.`), D: year({ [i]: 'a' }, { days: all, foot: foot(n + ' days') }) }], d => `${op(`Days in ${MONTHS[i]} =`)}${E.a(n, d)}`); } }

    /* a month against 4 weeks; 2 months in a row */
    if (/1 month the same as 4 weeks|month is always 4 weeks/.test(Q) && /^(No|False)$/.test(YN || (has('no') ? 'No' : ''))) { const W = YN || 'No', r = s.len - 28, D = (n, X) => { const h = {}; for (let d = 1; d <= s.len; d++) if (d <= 28 ? n > 0 : n > 1) h[d] = d <= 28 ? 'o' : 'g'; return grid(h, X); }; if (r < 1) return null; return out('4weeks', [{ say: `This is ${y(MONTHS[s.m])}. It has ${s.len} days.`, D: D(0) }, { say: `4 weeks = 4 × 7 = ${o('28 days')}.`, D: D(1) }, { say: `${MONTHS[s.m]} has ${g(r + ' more days')}. 28 + ${r} = ${s.len}.`, D: D(2) }, { say: `28 is not ${s.len}. ${a(W)}.` + SM.end('Only February can have just 28 days.', 'Most months are <b>more than 4 weeks</b>.'), D: D(2, { foot: foot(W) }) }], d => `${E.g(28)}${op('and')}${E.g(s.len)}${op('Same?')}${E.a(W, d)}`); }
    if (/2 months is the same as 61 days/.test(Q) && /sometimes/.test(near)) { const D = (n, X) => Object.assign({ cells: [2, 3, 6, 7].map((i, k) => ({ t: MONTHS[i], s: ML[i] + ' days', c: k < 2 ? (n > 0 ? 'o' : '') : n > 1 ? 'g' : '' })), cols: 2, side: n > 1 ? ['61', '62'] : n > 0 ? ['61', ''] : null }, X); return out('2months', [{ say: 'Try 2 months in a row. Then try 2 other months.', D: D(0) }, { say: `March and April: 31 + 30 = ${o('61 days')}. This one works.`, D: D(1) }, { say: `July and August: 31 + 31 = ${g('62 days')}. This one does not.`, D: D(2) }, { say: `It is ${a('sometimes true')}.` + SM.end('Months do not all have the same number of days.', '2 months are <b>sometimes</b> 61 days.'), D: D(2, { foot: foot('sometimes true') }) }], d => `${op('2 months = 61 days?')}${E.a('sometimes', d)}`); }

    /* weekend and school days (Friday and Saturday are the weekend in Qatar) */
    if (/weekend/.test(Q) && has('Friday') && has('Saturday')) { const D = (n, X) => Object.assign({ cells: W3.map((t, i) => ({ t, c: i > 4 ? (n > 1 ? 'a' : '') : n > 0 ? 'o' : '' })), cols: 7, count: 1 }, X); return out('weekend', [{ say: 'This is 1 week. It has 7 days.', D: D(0) }, { say: `We go to school on ${o('5 days')}: Sunday to Thursday.`, D: D(1) }, { say: `The weekend is ${a('Friday and Saturday')}.` + SM.end('5 school days + 2 weekend days = 7 days.', 'The weekend has <b>2 days</b>.'), D: D(2, { foot: foot('Friday and Saturday') }) }], d => `${op('The weekend =')}${E.a('Friday and Saturday', d)}`); }
    if (/school days/.test(Q)) { const n5 = nums.includes(5), opts = (I.text.replace(/^.*?school days\.?/i, '').match(new RegExp(DR, 'gi')) || []).map(dayIdx).sort((p, q) => p - q), N = opts.filter(i => i < 5); if (n5 ? 0 : !N.length || !N.every(i => has(WD[i])) || opts.some(i => i > 4 && has(WD[i]))) return null; const l = N.map(i => WD[i]).join(', '), D = (n, X) => Object.assign({ cells: W3.map((t, i) => ({ t, c: i > 4 ? (n > 0 ? 'g' : '') : n > 1 && (n5 || N.includes(i)) ? 'a' : '', s: n5 && n > 1 && i < 5 ? String(i + 1) : '' })), cols: 7, count: 1 }, X); return out('school', [{ say: 'This is 1 week. It has 7 days.', D: D(0) }, { say: `${g('Friday and Saturday')} are the weekend. They are not school days.`, D: D(1) }, { say: n5 ? `Count the other days: 1, 2, 3, 4, ${a(5)}.` + SM.end('7 days − 2 weekend days = 5 days.', 'We have <b>5 school days</b>.') : `The school days here are ${a(l)}.` + SM.end('School days are Sunday to Thursday.', 'Friday and Saturday are the <b>weekend</b>.'), D: D(2, { foot: foot(n5 ? '5 school days' : l) }) }], d => `${op('School days =')}${E.a(n5 ? 5 : l, d)}`); }

    /* a month's dates: count a day, the day of a date, the third Friday, two counts that meet */
    if (s.view !== 'year') { let m;
      if ((m = Q.match(new RegExp(`count the (${DR})s in (${MR})`))) && monthIdx(m[2]) === s.m) { const w = dayIdx(m[1]), L = []; for (let d = 1; d <= s.len; d++) if (wd(d) === w) L.push(d); if (!nums.includes(L.length)) return null; const h = {}; L.forEach(d => { h[d] = 'a'; }); return out('count', [{ say: `This is ${MONTHS[s.m]}. Find the ${y(WD[w])} column.`, D: grid({}, { hc: { [(w - s.ws + 7) % 7]: 'y' } }) }, { say: `Count down the column: ${L.map((_, i) => i + 1).join(', ').replace(/(\d+)$/, x => a(x))}.` + SM.end(`Each ${WD[w]} is 7 days after the last one.`, `${MONTHS[s.m]} has <b>${L.length} ${WD[w]}s</b>.`), D: grid(h, { hc: { [(w - s.ws + 7) % 7]: 'y' }, count: 1, foot: foot(`${L.length} ${WD[w]}s`) }) }], d => `${op(WD[w] + 's =')}${E.a(L.length, d)}`); }
      if ((m = Q.match(new RegExp(`(first|second|third|fourth) (${DR}) in (${MR})`))) && monthIdx(m[3]) === s.m) { const k = ['first', 'second', 'third', 'fourth'].indexOf(m[1]) + 1, w = dayIdx(m[2]), c0 = (w - s.ws + 7) % 7, L = []; for (let d = 1; d <= s.len; d++) if (wd(d) === w) L.push(d); const T = L.slice(0, k), A = T[k - 1]; if (!nums.includes(A)) return null; const h = z => { const r = {}; T.forEach((d, i) => { if (i < k - 1) r[d] = 'o'; else if (z) r[d] = 'a'; }); return r; }, hc = { [c0]: 'y' }; return out('nth', [{ say: `Find the ${y(WD[w])} column.`, D: grid({}, { hc }) }].concat(k > 1 ? [{ say: `Count down: ${T.slice(0, -1).map((d, i) => `${ord(i + 1)} is ${o(d)}`).join(', ')}.`, D: grid(h(0), { hc, count: 1 }) }] : [], [{ say: `The ${m[1]} ${WD[w]} is ${a(`${MONTHS[s.m]} ${A}`)}.` + SM.end(k > 1 ? `${T[k - 2]} + 7 = ${A}. A week has 7 days.` : 'It is the first date in the column.', `The ${m[1]} ${WD[w]} is <b>${MONTHS[s.m]} ${A}</b>.`), D: grid(h(1), { hc, foot: foot(`${MONTHS[s.m]} ${A}`) }) }]), d => `${op(`The ${m[1]} ${WD[w]} =`)}${E.a(`${MONTHS[s.m]} ${A}`, d)}`); }
      m = Q.match(new RegExp(`the day for (${MR}) (\\d+)`)); if (!m && (m = Q.match(new RegExp(`look at (\\d+) (${MR})`)))) m = [0, m[2], m[1]];
      if (m && monthIdx(m[1]) === s.m) { const d0 = +m[2], A = WD[wd(d0)], n = `${MONTHS[s.m]} ${d0}`; if (d0 > s.len || !has(A)) return null; return out('dayof', [{ say: `This is ${MONTHS[s.m]}. We want the day for ${y(d0)}.`, D: grid() }, { say: `Find ${y(d0)}.`, D: grid({ [d0]: 'y' }) }, { say: `Go up to the top of the column. It is ${a(A)}.` + SM.end('The name at the top is for the whole column.', `${n} is a <b>${A}</b>.`), D: grid({ [d0]: 'y' }, { up: d0, hc: { [col(d0)]: 'a' }, foot: foot(A) }) }], d => `${E.g(n)}${op('=')}${E.a(A, d)}`); }
      const ev = [...I.text.matchAll(/([A-Z][a-z]+) \w+ every (\d+) days/g)], fr = Q.match(new RegExp(`on (\\d+) (${MR})`)); if (ev.length === 2 && fr && monthIdx(fr[2]) === s.m) { const f = +fr[1], [p, q] = ev.map(x => +x[2]); let k = 1; while (k * p % q) k++; const A = f + k * p; if (A > s.len || !nums.includes(A)) return null; const mk = n => { const h = { [f]: 'y' }; if (n > 0) for (let d = f + p; d < A; d += p) h[d] = 'o'; if (n > 1) for (let d = f + q; d < A; d += q) h[d] = 'g'; if (n > 2) h[A] = 'a'; return h; }, ls = z => { const r = []; for (let d = f + z; d <= A; d += z) r.push(d); return r; }, P1 = ls(p), Q1 = ls(q);
        return out('meet', [{ say: `They both start on ${y(`${f} ${MONTHS[s.m]}`)}.`, D: grid(mk(0)) }, { say: `${ev[0][1]}: every ${o(p + ' days')}. ${f} + ${p} = ${f + p}. Keep adding ${p}.`, D: grid(mk(1), { count: 1 }) }, { say: `${ev[1][1]}: every ${g(q + ' days')}. ${[f].concat(Q1).slice(0, 4).join(', ')}.`, D: grid(mk(2), { count: 1 }) }, { say: `Both land on ${a(`${A} ${MONTHS[s.m]}`)}.` + SM.end(`${A - f} is the first common multiple of ${p} and ${q}.`, `They meet after <b>${A - f} days</b>.`), D: grid(mk(3), { foot: foot(`${A} ${MONTHS[s.m]}`) }) }], d => `${op('They both swim on')}${E.a(`${A} ${MONTHS[s.m]}`, d)}`); }
      if ((m = Q.match(/^count the sleeps.*?(\d) sleeps/)) || (m = near.match(/^(\d) sleeps/))) { const n = +m[1], D = (k, X) => Object.assign({ cells: Array.from({ length: n }, (_, i) => ({ t: i < k ? String(i + 1) : '', s: 'sleep', c: i < k ? 'a' : '' })).concat([{ t: 'Party', c: 'y' }]), cols: n + 1, count: 1 }, X); if (n < 1 || n > 6) return null; return out('sleeps', [{ say: `The ${y('party')} is at the end.`, D: D(0) }, { say: `Count each sleep: ${Array.from({ length: n }, (_, i) => i + 1).join(', ')}. ${a(n + ' sleeps')}.` + SM.end('1 night is 1 sleep.', `<b>${n} sleeps</b> until the party.`), D: D(n, { foot: foot(n + ' sleeps') }) }], d => `${op('Until the party =')}${E.a(n + ' sleeps', d)}`); }
    }

    /* days in 1, 2 or 3 weeks; a shop's weeks */
    { const m = Q.match(/(\d) weeks? ?(?:=|\?|juices)/) || Q.match(/(?:in|are in) (\d) weeks?/) || (/days are in a week/.test(Q) ? [0, 1] : null); if (m && +m[1] <= 4) { const n = +m[1], t = 7 * n, per = Q.match(/sells (\d+) .*?each day/), nm = I.text.match(/sells \d+ (\w+)/); if (!per && I.exact && !nums.includes(t)) return null; const L = [{ say: n > 1 ? `Show ${y(n + ' weeks')}. Each row is 1 week.` : `This is ${y('1 week')}. Count the days.`, D: weeks(n, 0) }];
      if (n === 1) { L.push({ say: `1, 2, 3, 4, 5, 6, ${a(7)}. A week has 7 days.` + SM.end('Sunday to Saturday is 1 full week.', '1 week has <b>7 days</b>.'), D: weeks(1, 1, { foot: foot('7 days') }) }); return out('weeks', L, eqv('1 week', '7 days')); }
      for (let k = 1; k <= n; k++) L.push({ say: k === 1 ? `Week 1 has ${o('7 days')}.` : `Week ${k}: ${7 * (k - 1)} + 7 = ${k < n ? (k % 2 ? o : g)(7 * k) : per ? g(7 * k + ' days') : a(t + ' days')}.` + (k === n && !per ? SM.end(`${n} × 7 = ${t}.`, `${n} weeks have <b>${t} days</b>.`) : ''), D: weeks(n, k, k === n && !per ? { foot: foot(`${n} × 7 = ${t} days`) } : null) });
      if (per) { const v = +per[1], T = v * t; if (!nums.includes(T)) return null; const Ts = T.toLocaleString('en-US'); L.push({ say: `Multiply: ${v} × ${t} = ${a(Ts)}.` + SM.end(`${v} × 10 = ${(v * 10).toLocaleString('en-US')} and ${v} × ${t - 10} = ${v * (t - 10)}.`, `${n} weeks: <b>${Ts} ${nm[1]}</b>.`), D: weeks(n, n, { foot: foot(`${v} × ${t} = ${Ts}`) }) }); return t > 10 ? out('weeks', L, d => `${E.g(v)}${op('×')}${E.g(t)}${op('=')}${E.a(Ts, d)}`) : null; }
      return out('weeks', L, eqv(n + ' weeks', t + ' days')); } }

    /* find a day: say the days in order up to it */
    { const m = Q.match(new RegExp(`find (${DR})`)); if (m) { const i = dayIdx(m[1]), D = (n, X) => Object.assign({ cells: W3.map((t, p) => ({ t, c: p === i && n > 1 ? 'a' : p < i && n > 0 ? 'o' : '' })), cols: 7, count: 1 }, X); if (i < 1 || !has(WD[i])) return null; return out('find', [{ say: 'This is 1 week.', D: D(0) }, { say: `Say the days in order: ${o(WD.slice(0, i).join(', '))}.`, D: D(1) }, { say: `The next day is ${a(WD[i])}.` + SM.end('The days always go in the same order.', `This is <b>${WD[i]}</b>.`), D: D(2, { foot: foot(WD[i]) }) }], d => `${op('Find')}${E.a(WD[i], d)}`); } }
    return null;
  }
  const geoD = D => { const rows = Math.ceil(D.cells.length / D.cols), sd = D.side ? 74 : 0, top = (D.title ? 36 : 0) + (D.head ? 28 : 0) + (D.hops ? 0 : 0), one = rows === 1, w = (DW - 8 - sd) / D.cols, hT = one ? 78 : 0, h = one ? Math.min(118, w * 1.05) : Math.min(84, (252 - top) / rows), H = one ? 256 : top + rows * h + 66; return { rows, top, w, h, hT, H, sd, at: i => [4 + (i % D.cols) * w, one ? hT : top + Math.floor(i / D.cols) * h] }; };
  function drawDm(ctx, D) {
    const { PAL, txt, foot, box } = dq(), G = geoD(D), { w, h, H } = G, tl = Math.max(...D.cells.map(c => String(c.t).length)), sub = D.cells.some(c => c.s), fs = Math.min(D.cols === 7 && G.rows > 3 ? 26 : 40, (w - 14) / (Math.max(2, tl) * (tl < 4 ? 0.72 : 0.6)), h * (sub ? 0.36 : 0.6)); let g = '';
    if (D.title) g += txt(DW / 2, 18, D.title, 28);
    (D.head || []).forEach((t, k) => { const c = D.hc && D.hc[k], x = 4 + k * w; g += `<g data-hc="${c ? k : ''}">${c ? `<rect x="${x + 2}" y="37" width="${w - 4}" height="26" rx="6" fill="${PAL[c][2]}" stroke="${PAL[c][1]}" stroke-width="3"/>` : ''}${txt(x + w / 2, 51, t, 21, c === 'a' ? PAL.a[1] : '#1d2733')}</g>`; });
    D.cells.forEach((c, i) => { const [x, y0] = G.at(i); if (c.t === '' && !c.s && !D.cells.every(q => q.t === '')) return; const P = c.c && PAL[c.c], b = `x="${(x + 2).toFixed(1)}" y="${(y0 + 2).toFixed(1)}" width="${(w - 4).toFixed(1)}" height="${(h - 4).toFixed(1)}" rx="8"`, my = y0 + h / 2 + 1, col = c.c === 'a' ? PAL.a[1] : '#1d2733';
      g += `<rect ${b} fill="#fff" stroke="#8b97a5" stroke-width="2"/>`; if (P) g += `<rect data-lit="${i}" ${b} fill="${P[2]}" stroke="${P[1]}" stroke-width="4"/>`;
      g += c.q ? txt(x + w / 2, my, '?', Math.min(44, h * 0.6), '#1857b8') : c.t !== '' ? txt(x + w / 2, my - (c.s ? h * 0.15 : 0), c.t, fs, col, 'middle', `data-ct="${i}"`) : ''; if (c.s) g += txt(x + w / 2, my + (c.t === '' ? 0 : h * 0.24), c.s, Math.min(24, h * 0.32, (w - 12) / (c.s.length * 0.56)), col, 'middle', `data-cs="${i}"`); });
    (D.side || []).forEach((t, r) => { if (t) g += txt(DW - G.sd / 2 + 2, G.top + (r + 0.5) * h, t, 32, '#1d2733', 'middle', `data-side="${r}"`); });
    (D.hops || []).forEach(([i, j, c]) => { const x1 = G.at(i)[0] + w / 2, x2 = G.at(j)[0] + w / 2, u = Math.sign(x2 - x1); g += `<path data-hop="1" d="M${x1} 72Q${(x1 + x2) / 2} 0 ${x2} 70" fill="none" stroke="${PAL[c][1]}" stroke-width="5" stroke-linecap="round"/><path data-hd="1" d="M${x2 - u * 15} 57L${x2} 71L${x2 + u * 2} 52" fill="none" stroke="${PAL[c][1]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>` + txt((x1 + x2) / 2, 17, '1', 26, PAL[c][1], 'middle', 'data-hd="1"'); });
    if (D.up) { const k = D.cells.findIndex(c => c.d === D.up), [x, y0] = G.at(k); if (k >= 0 && k >= 7) g += `<path data-up="1" d="M${x + 10} ${y0 + 4}V68" stroke="#1857b8" stroke-width="5" stroke-linecap="round" fill="none"/><path data-uh="1" d="M${x + 2} 78L${x + 10} 67L${x + 18} 78" stroke="#1857b8" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>`; }
    void box; ctx.v.box.innerHTML = `<svg viewBox="0 0 ${DW} ${H.toFixed(1)}" xmlns="${NS}" role="img" aria-label="Calendar">${g}${foot(D, DW, H)}</svg>`; size(ctx, DW, H);
  }
  const moveDm = (D, P) => (q, svg) => { const all = k => [...svg.querySelectorAll(`[data-${k}]`)], same = P && P.cols === D.cols, was = i => same && P.cells[i] ? P.cells[i] : {}; if (!P) return q.fade([...svg.querySelectorAll('rect, text')], { ms: 500 });
    if (D.hops && !(P.hops && String(P.hops) === String(D.hops))) { q.hop(all('hop')); q.fade(all('hd'), { ms: 250 }); }
    if (D.up && !P.up) { q.draw(all('up'), { ms: 700 }); q.fade(all('uh'), { ms: 150 }); } const hc = all('hc').filter(e => e.dataset.hc !== '' && !(P.hc && P.hc[+e.dataset.hc] === D.hc[+e.dataset.hc])); if (hc.length) q.fade(hc, { ms: 400 });
    const nl = all('lit').filter(e => was(+e.dataset.lit).c !== D.cells[+e.dataset.lit].c), long = nl.length > 14; if (nl.length) (D.count || nl.length < 8 ? q.appear(nl, { gap: long ? 60 : D.count ? 380 : 120 }) : q.appear(nl, { gap: 50 }));
    const nt = all('ct').filter(e => { const i = +e.dataset.ct, p = was(i); return !p || p.q || p.t !== D.cells[i].t; }), ns = all('cs').filter(e => was(+e.dataset.cs).s !== D.cells[+e.dataset.cs].s); if (nt.length) q.appear(nt, { gap: 200 }); if (ns.length) q.appear(ns, { gap: 250 });
    const sd = all('side').filter(e => !(P.side && P.side[+e.dataset.side])); if (sd.length) q.appear(sd); if (D.foot && !P.foot) q.fade(all('foot'), { ms: 500 }); return q; };
  /* Try it: tap the day or the month that the words lead to, on the picture before it lights up. The other steps keep their boxes */
  function tryOf(p, Y) {
    const S = p.steps, mon = x => x.D && x.D.cells.some(c => /^(Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Oct|Nov|Dec)/.test(c.t)); let used = 0;
    return S.map((x, i) => { const B = x.D, A = i && S[i - 1].D; if (!A || !B || used || A.cells.length !== B.cells.length || A.cols !== B.cols || B.cells.length > 12) return undefined; const W = B.cells.map((c, k) => c.c === 'a' && A.cells[k].c !== 'a' ? k : -1).filter(k => k >= 0), n = W.length, m = mon(x), one = m ? 'month' : 'day'; if (!n || n > 5 || n === B.cells.length || A.cells.some(c => c.q || c.t === '') || !W.every(k => A.cells[k].t === B.cells[k].t)) return undefined;
      const ask = { after: `Which ${one} is it? Tap it.`, before: `Which ${one} is it? Tap it.`, find: `Which ${one} is next? Tap it.`, first: `Which ${one} is it? Tap it.`, between: `Which ${one}s are between them? Tap them.`, weekend: 'Which days are the weekend? Tap them.' }[p.kind] || (p.kind === 'school' && n === 5 && !/Count/.test(x.say) ? 'Which days are the school days? Tap them.' : ''); if (!ask) return undefined; used = 1;
      const D = { ...A, foot: null }, G = geoD(D); return Y.pick({ ask: `${p.kind === 'first' ? 'Start at number 1. ' : ''}${ask}`, at: () => D.cells.map((c, k) => { const [X, y] = G.at(k); return { a: String(k), x: X + 2, y: y + 2, w: G.w - 4, h: G.h - 4, l: String(c.t) }; }), many: n > 1 ? 1 : 0, want: W, D, hint: 'Look at the order again.' }); });
  }
/*DM*/
  const def = {
    key: 'calendar', title: 'Calendar', icon: '📅', place: 'tab', kit: 'Table', headH: 0, winId: 'p-calendar',
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg) {
      const now = new Date(); let m = monthIdx(cfg.month); if (m < 0) m = now.getMonth();
      const y = Number.isFinite(num(cfg.year, NaN)) ? int(cfg.year, now.getFullYear()) : now.getFullYear();
      const s0 = dayIdx(cfg.start), first = s0 >= 0 ? s0 : new Date(y, m, 1).getDay();
      const len = Number.isFinite(num(cfg.days, NaN)) ? clamp(int(cfg.days, 30), 28, 31) : mLen(m, y);
      const hl = {}, hs = W2.list(cfg.highlight).map(x => int(x, NaN)).filter(d => d >= 1 && d <= len);
      const pick = [num(cfg.from, NaN), num(cfg.to, NaN)].filter(Number.isFinite).map(Math.round).filter(d => d >= 1 && d <= len);
      // "find yesterday" / "the day after": 2 dates side by side, the first is today, the second is the answer (a "?",
      // blue once shown) (tool audit 18 Dec: both lit gave the answer away)
      const ans = !pick.length && hs.length === 2 && Math.abs(hs[0] - hs[1]) === 1 ? hs[1] : null;
      // the year: count the months, or the days when the problem asks for the days (tool audit 18 Dec)
      let pt = ''; try { pt = TK.textOf(TK.probEl()) || ''; } catch (e) { pt = ''; }
      const miss = /missing/i.test(pt);   // the lit day is the answer
      hs.forEach(d => { if (d !== ans && !miss) hl[d] = 1; });
      const ask = cfg.ask === 'days' || cfg.ask === 'months' ? cfg.ask : /how many days|days in (a|the|1) year|\b36[56]\b|leap/i.test(pt) ? 'days' : 'months';
      return { m, y, first, len, ws: /mon/i.test(String(cfg.weekStart || '')) ? 1 : 0, hl, pick, ans, ask, view: cfg.mode === 'year' ? 'year' : 'month', title: cfg.title || null, rev: {} };
    },
    fix(ctx) { const s = ctx.s; s.hl = s.hl || {}; s.pick = s.pick || []; if (s.ans == null) s.ans = null; s.ask = s.ask || 'days'; },
    read(ctx) {
      const s = ctx.s;
      if (s.view === 'year') return s.ask === 'months' ? [{ k: 'yd', label: 'Months in the year', val: '12', html: BL('12'), big: true }] : [{ k: 'yd', label: 'Days in the year', val: yearDays(s), html: BL(yearDays(s)), big: true }];
      if (ansOn(s)) return [{ k: 'a', label: s.ans < today(s) ? 'The day before' : 'The day after', val: dayName(s, s.ans), html: BL(dayName(s, s.ans)), big: true }];
      if (s.pick.length === 2) { const [a, z] = span(s); return [{ k: 'n', label: 'Days between', val: daysTxt(z - a), html: W2.plural(z - a, 'day'), big: true }]; }
      return [];
    },
    controls(ctx) {
      const s = ctx.s, yr = s.view === 'year', d = s.pick.length === 1 ? s.pick[0] : s.pick.length === 2 ? Math.max(...s.pick) : null;
      const ws = d != null && d + 7 <= s.len;
      return [
        { t: 'step', k: 'mo', label: 'Month', val: s.m + 1, html: MONTHS[s.m].slice(0, 3), inc: () => { this.go(s, 1); }, dec: () => { this.go(s, -1); } },
        yr ? null : { t: 'btn', k: 'wk', label: '1 week later', ic: 'jump', pri: ws, dis: !ws, why: d == null ? 'Tap a date first' : 'That date is not in this month', run: () => { s.pick = [d, d + 7]; s.rev.n = false; ctx.sel = null; } },
        { t: 'seg', k: 'view', label: 'Show', val: s.view, opt: true, opts: [['month', 'Month'], ['year', 'Year']], pick: v => { s.view = v; } },
        yr ? null : { t: 'seg', k: 'ws', label: 'Week starts on', val: s.ws, opt: true, opts: [[0, 'Sunday'], [1, 'Monday']], pick: v => { s.ws = +v; } },
        yr ? null : { t: 'step', k: 'st', label: 'The 1st is a', val: s.first, html: WD[s.first].slice(0, 3), opt: true, inc: () => { s.first = (s.first + 1) % 7; }, dec: () => { s.first = (s.first + 6) % 7; } },
        yr ? null : { t: 'step', k: 'len', label: 'Days in the month', val: s.len, min: 28, max: 31, opt: true, inc: () => { s.len++; }, dec: () => { if (s.pick.some(x => x >= s.len) || s.hl[s.len]) { ctx.toast('That date is in use'); return false; } s.len--; } },
        yr ? null : { t: 'btn', k: 'hl', label: d != null && s.hl[d] ? 'Take the highlight off' : 'Highlight the picked date', ic: 'fill', opt: true, dis: d == null, why: 'Tap a date first', run: () => { if (s.hl[d]) delete s.hl[d]; else s.hl[d] = 1; } },
      ];
    },
    // what the model shows (tools_touch_test): the month and year, its last date, the highlighted and picked dates, the
    // days between on show (each date of the month is the calendar itself)
    shows(ctx) {
      const s = ctx.s, out = [];
      if (s.view === 'year') { out.push(String(s.y), '12'); if (s.ask !== 'months' && ctx.shown('yd')) out.push(yearDays(s)); return out; }
      out.push(MONTHS[s.m] + ' ' + s.y, String(s.len)); Object.keys(s.hl).forEach(d => out.push(String(d))); s.pick.forEach(d => out.push(String(d)));
      if (ansOn(s) && ctx.shown('a')) out.push(dayName(s, s.ans));
      if (s.pick.length === 2 && ctx.shown('n')) out.push(daysTxt(between(s)));
      return out;
    },
    // Show steps: the first date lit, then a week at a time (the date it lands on lit, the days so far), then the days
    // left (lit), then the days between; the year: its months, then its days
    steps(ctx) {
      const s = ctx.s, d0 = x => `[data-d="${x}"]`;
      if (s.view === 'year') return s.ask === 'months' ? [{ say: 'Point to each month and count: 1, 2, 3 ...', hi: '[data-month] rect', run: () => { } }, { say: 'A year has 12 months.', hi: '[data-month="11"] rect', run: S => { S.rev.yd = true; } }]
        : [{ say: 'A year has 12 months', hi: '[data-month]', run: () => { } }, { say: `Add the days of the 12 months: ${yearDays(s)} days`, hi: '[data-month]', run: S => { S.rev.yd = true; } }];
      if (ansOn(s)) { const t0 = today(s); return [{ say: `Start on ${dayName(s, t0)}.`, hi: d0(t0) + ' rect', run: () => { } },
        { say: `1 day ${s.ans < t0 ? 'back' : 'on'}: ${dayName(s, s.ans)}.`, run: S => { S.rev.a = true; } }]; }
      if (s.pick.length !== 2) return [];
      const [a, z] = span(s), out = [{ say: `Start on ${WD[(s.first + a - 1) % 7]} ${a}`, hi: d0(a), run: S => { S.upto = a; } }];
      let d = a, w = 0;
      while (d + 7 <= z && out.length < 8) { d += 7; w++; const dd = d, ww = w; out.push({ say: `${W2.plural(ww, 'week')} later: ${dd}. ${ww > 1 ? `${(ww - 1) * 7} + 7 = ` : ''}${ww * 7} days`, hi: d0(dd), run: S => { S.upto = dd; } }); }
      if (d < z) { const r = z - d, from = d, left = []; for (let x = from + 1; x <= z; x++) left.push(d0(x));
        out.push({ say: `${W2.plural(r, 'more day')} to ${z}${from > a ? `. ${from - a} + ${r} = ${z - a} days` : ''}`, hi: left, run: S => { S.upto = z; } }); }
      out.push({ say: `From ${a} to ${z}: ${daysTxt(z - a)}`, hi: [d0(a), d0(z)], run: S => { S.upto = null; S.rev.n = true; } });
      return out;
    },
    demo(ctx, P) { if (!SM || !dq()) return null; const s = JSON.parse(ctx.start); const p = planOf(dq().info(P), s.first == null ? ctx.s : s), Y = window.AwsajTry; const q = p && { kind: p.kind, steps: p.L.slice() }, pl = dq().demo(ctx, p, moveDm); return pl && Y ? Y.on(ctx, pl, q, tryOf(q, Y)) : pl; },
    go(s, k) { const t = new Date(s.y, s.m + k, 1); s.m = t.getMonth(); s.y = t.getFullYear(); s.first = t.getDay(); s.len = mLen(s.m, s.y); s.pick = []; s.hl = {}; s.ans = null; s.col = {}; s.title = null; },
    summary: ctx => { const s = ctx.s; return { view: s.view, month: MONTHS[s.m], first: s.first, len: s.len, ws: s.ws, pick: s.pick.slice(), between: between(s), hl: Object.keys(s.hl).map(Number), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      if (window.AwsajTry && window.AwsajTry.draw(ctx, drawDm)) return;      // Try it: the student's turn
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx;
      let g = '', W, H;
      if (s.view === 'year') {
        W = 4 * 200 + 32; H = 3 * 130 + 32;
        MONTHS.forEach((mm, i) => { const x = 16 + (i % 4) * 200, y = 16 + Math.floor(i / 4) * 130;
          g += `<g data-month="${i}"><rect class="cl-m${i === s.m ? ' on' : ''}" x="${x + 4}" y="${y + 4}" width="192" height="122" rx="14"/><text class="cl-t" x="${x + 100}" y="${y + 46}" font-size="26" text-anchor="middle" dominant-baseline="middle">${i + 1}. ${mm.slice(0, 3)}</text>` +
            `<text class="cl-dn" x="${x + 100}" y="${y + 90}" font-size="20" text-anchor="middle" dominant-baseline="middle">${mLen(i, s.y)} days</text></g>`; });
      } else {
        const G = geo(s); W = G.W; H = G.H;
        const [a, z0] = s.pick.length === 2 ? span(s) : [0, 0], z = s.upto != null && a && ctx.stp ? Math.min(z0, s.upto) : z0;   // Show steps: the count so far
        g += `<g><rect class="w2-tray" x="${X0}" y="6" width="${7 * CW}" height="${TT - 12}" rx="12"/><text class="cl-t" x="${X0 + 3.5 * CW}" y="${TT / 2}" font-size="32" text-anchor="middle" dominant-baseline="middle">${TK.util.esc(s.title || MONTHS[s.m] + ' ' + s.y)}</text></g>`;
        for (let k = 0; k < 7; k++) { const d = (k + s.ws) % 7; g += `<text class="cl-dn" x="${X0 + k * CW + CW / 2}" y="${TT + DH / 2}" font-size="22" text-anchor="middle" dominant-baseline="middle">${WD[d].slice(0, 3)}</text>`; }
        for (let d = 1; d <= s.len; d++) {
          const [x, y] = G.at(d), wd = (s.first + d - 1) % 7, h = s.hl[d], c = s.col[d], an = ansOn(s) && d === s.ans && ctx.shown('a');
          const cls = 'cl-d' + (wd === 0 || wd === 6 ? ' we' : '') + (h ? ' hl' : '') + (a && d > a && d < z ? ' rg' : '') + ((s.pick.length === 2 ? d === a || d === z : s.pick.includes(d)) ? ' pk' : '');
          g += `<g data-d="${d}"><rect class="${cls}" x="${x + 2}" y="${y + 2}" width="${CW - 4}" height="${CH - 4}" rx="10"${c ? ` style="fill:${c}"` : an ? ' style="fill:var(--dm-blue);stroke:var(--dm-blue)"' : ''}/><text class="cl-t" x="${x + CW / 2}" y="${y + CH / 2 + 1}" font-size="36" text-anchor="middle" dominant-baseline="middle"${an ? ' style="fill:#fff"' : ''}>${d}</text></g>`;
        }
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Calendar">${g}</svg>`;
      size(ctx, W, H);
    },
    pickD(s, d) { if (s.pick.length >= 2) s.pick = [d]; else if (s.pick[0] === d) s.pick = []; else s.pick.push(d); },
    parts: '[data-d], [data-month]',
    partLabel: (ctx, el) => el.dataset.d ? `${WD[(ctx.s.first + +el.dataset.d - 1) % 7]} ${el.dataset.d}` : MONTHS[+el.dataset.month],
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-d]'); return c ? 'd' + c.dataset.d : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const d = +id.slice(1); if (!(d >= 1 && d <= ctx.s.len)) return; if (c) ctx.s.col[d] = c; else delete ctx.s.col[d]; },
    // a tap acts at once (no pop-up): a date counts from (then to) here; in the year, a month opens
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const d = el.closest && el.closest('[data-d]'), mo = el.closest && el.closest('[data-month]');
      if (mo) return ctx.act(() => { const i = +mo.dataset.month; s.view = 'month'; this.go(s, i - s.m); });
      if (d) { const k = +d.dataset.d; return ctx.act(() => { this.pickD(s, k); s.rev.n = false; ctx.sel = null; }); }
    },
    dayAt(ctx, p) { const s = ctx.s, G = geo(s); for (let d = 1; d <= s.len; d++) { const [x, y] = G.at(d); if (p[0] >= x && p[0] < x + CW && p[1] >= y && p[1] < y + CH) return d; } return null; },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => { const d = ctx.s.view === 'month' && el.closest && el.closest('[data-d]'); return d ? { d: +d.dataset.d } : null; },
        over: (ref, p) => { const d = this.dayAt(ctx, p); v.box.querySelectorAll('.cl-d').forEach(r => r.classList.toggle('hi', +r.parentNode.dataset.d === d)); return d && d !== ref.d ? { text: `From ${ref.d} to ${d}: ${W2.plural(Math.abs(d - ref.d), 'day')}`, go: true } : null; },
        drop: (ref, p) => { const d = this.dayAt(ctx, p); if (!d || d === ref.d) return ctx.draw(); ctx.act(() => { ctx.s.pick = [ref.d, d]; ctx.s.rev.n = false; }); },
        noRing: () => true,
      });
    },
    dayC(ctx, d) { const G = geo(ctx.s), [x, y] = G.at(clamp(d, 1, ctx.s.len)); return P2S(ctx, x + CW / 2, y + CH / 2); },
    help: [
      { demo: 'tap', say: 'Tap a date to count from it. Tap another date to count to it.', show: ctx => ctx.s.view === 'month' ? { tap: true, pts: [def.dayC(ctx, 3), def.dayC(ctx, 10)] } : null },
      { demo: 'drag', say: 'Fast way: drag from one date to another.', show: ctx => ctx.s.view === 'month' ? { pts: [def.dayC(ctx, 3), def.dayC(ctx, 10)] } : null },
      { demo: 'step', say: 'Use Month − and + for the last or next month.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="mo"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap the ? to see how many days.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Ask "What day is the 1st? What day is the 8th?" and use 1 week later: the same day, 7 days on.',
      'Count the days between two dates (tap one, then the other); keep the answer ? until students count.',
      'The gear can highlight a special day, change the 1st of the month, or show the 12 months of the year.',
      'In the year, tap a month to open it.'],
    coach: [
      { at: ctx => { if (ctx.s.view !== 'month') return null; const G = geo(ctx.s), [x, y] = G.at(3); return R2S(ctx, x, y, CW, CH); }, say: 'Tap a date to count from it, then tap another date.', side: 'right' },
      { at: ctx => { const b = ctx.root.querySelector('[data-ck="mo"]'); return b ? b.getBoundingClientRect() : null; }, say: 'Month − and + change the month.', side: 'above' },
      HELPBTN],
    MONTHS, WD, geo,
  };
  TK.define(def);
})();
