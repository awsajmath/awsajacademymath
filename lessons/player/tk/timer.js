/* Kit tool: classroom timer. Key as before: { k: 'timer', label } (no other set-up keys needed; minutes / seconds are
   optional, and left: 2 | "1:30" sets a timer part way: "How much time has passed?").
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap the dial = Start / Pause; drag the dial's handle round to
   set the minutes; tap "Used ?" on the dial to see the time used. Under the picture: Start / Pause and Minutes − / +
   (while it runs, − / + take away or add a minute). Behind the gear: Seconds − / + (10 seconds), Back to the start time.
   The time left is drawn on the dial and in the middle; "Used ?" (the time used) shows on the dial once some time has gone.
   Show steps: the time it was set to, the time left, then the time used one minute (a wedge of the dial lit) a step. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { clamp, int, num, NS, P2S, elC, HELPBTN, size } = TK.util;
  // the dial's numbers sit on the red time: dark with a white edge, readable on both
  if (!document.getElementById('tk-css-timer')) {
    const st = document.createElement('style'); st.id = 'tk-css-timer';
    st.textContent = `.wyt .tm-num { fill: var(--ink, #1f2937); stroke: #fff; stroke-width: 6px; paint-order: stroke; stroke-linejoin: round; }`;
    document.head.appendChild(st);
  }
  const R = 240, W = 2 * R + 12, H = W, CX = W / 2, CY = H / 2;
  const left = s => s.run ? Math.max(0, Math.ceil((s.endAt - Date.now()) / 1000)) : s.left;
  const mmss = t => Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0');
  const pt = (deg, r) => [CX + r * Math.sin(deg * Math.PI / 180), CY - r * Math.cos(deg * Math.PI / 180)];
  // "1:30" or 1.5 (minutes) -> seconds
  const secs = v => { const m = String(v == null ? '' : v).match(/^\s*(\d+):(\d{1,2})\s*$/); if (m) return +m[1] * 60 + +m[2]; const x = num(v, NaN); return Number.isFinite(x) ? Math.round(x * 60) : NaN; };
/*DM*/
  /* ---------------- Show me (Tim, 22 Dec): minutes to seconds (one full turn of the dial is 60), and which time is longer or
     shorter. D: dials [{ t under it, s in it, on (the ring is full), c }], ring (index), foot. */
  const SM = window.AwsajSM, dq = () => window.AwsajDataQ, DW = 620;
  function planOf(I) {
    if (!I) return null; const { y, o, g, a } = SM, E = TK.EQ, Q = I.low, near = SM.lower(I.exact ? I.answer : [I.answer].concat(I.how).join(' ; ')), nums = TK.numsIn(near), op = t => `<span class="eq-op">${t}</span>`, out = (kind, L, eq) => ({ kind, eq, L });
    const yn = (I.answer.match(/^\s*(?:circle )?(true|false)\b/i) || near.match(/circle (true|false)/) || [])[1], W = yn && yn[0].toUpperCase() + yn.slice(1).toLowerCase(), m = Q.match(/\b([1-5]) minutes? ?(?:=|is) ?(\d+)? ?seconds/), U = { second: 1, minute: 60, hour: 3600 };
    if (m) { const n = +m[1], t = n * 60, cl = m[2] && /true or false/.test(Q); if (cl ? (!W || (+m[2] === t) !== (W === 'True')) : !nums.includes(t)) return null; const D = (k, X) => Object.assign({ dials: Array.from({ length: n }, (_, i) => ({ t: i < k ? '60 seconds' : '1 minute', s: i < k ? String((i + 1) * 60) : '', on: i < k, c: 'o' })) }, X), L = [{ say: n > 1 ? `There are ${y(n + ' minutes')}.` : `This is ${y('1 minute')}. It is 1 full turn of the dial.`, D: D(0) }];
      for (let i = 1; i <= n; i++) L.push({ say: i === 1 ? `1 full turn is ${o('60 seconds')}.` : `Turn ${i}: ${(i - 1) * 60} + 60 = ${o(i * 60)}.`, D: D(i) }); if (L.length > 5) return null; L.push({ say: cl ? `1 minute is ${t} seconds. ${a(W)}.` + SM.end('The dial has 60 seconds in 1 full turn.', `1 minute is <b>60 seconds</b>.`) : `${n} minute${n > 1 ? 's' : ''} = ${a(t + ' seconds')}.` + SM.end(n > 1 ? `${n} × 60 = ${t}.` : 'The dial has 60 seconds in 1 full turn.', `${n} minute${n > 1 ? 's are' : ' is'} <b>${t} seconds</b>.`), D: D(n, { foot: { t: cl ? W : n > 1 ? `${n} × 60 = ${t} seconds` : '1 minute = 60 seconds', c: 'a' } }) }); return out('secs', L, d => cl ? `${op('Is it true?')}${E.a(W, d)}` : `${E.g(n + (n > 1 ? ' minutes' : ' minute'))}${op('=')}${E.a(t + ' seconds', d)}`); }
    const c2 = [...new Set((Q.match(/1 (?:second|minute|hour)(?![a-z])/g) || []))], lg = /longer/.test(Q), sh = /shorter/.test(Q); if (c2.length !== 2 || lg === sh || /hand/.test(Q)) return null;
    const v = c2.map(t => U[t.slice(2)]), big = v[0] > v[1] ? 0 : 1, tf = Q.match(/1 (second|minute|hour) is (longer|shorter) than 1 (second|minute|hour)/), win = tf ? null : c2[lg ? big : 1 - big]; if (tf ? !W || ((tf[2] === 'longer') === (U[tf[1]] > U[tf[3]])) !== (W === 'True') : !near.includes(win)) return null;
    const S = c2.slice().sort((p, z) => U[p.slice(2)] - U[z.slice(2)]), B = S[1], small = S[0], how = B === '1 hour' ? (small === '1 minute' ? '60 minutes' : '3,600 seconds') : '60 seconds', D = X => Object.assign({ dials: [{ t: small, s: '1', on: 1, sm: 1, c: 'o' }, { t: B, s: how.split(' ')[0], u: how.split(' ')[1], c: 'g' }] }, X), D2 = X => { const z = D(X); z.dials[1].on = 1; return z; };
    return out('compare', [{ say: `This is ${o(small)}. It is 1 small mark on the dial.`, D: D() }, { say: `${B} is ${g(how)}. That is 1 full turn.`, D: D2() }, { say: tf ? `${B} is longer than ${small}. ${a(W)}.` + SM.end(`${B} is ${how}.`, `${B} is <b>longer</b>.`) : `The ${lg ? 'longer' : 'shorter'} time is ${a(win)}.` + SM.end(`${B} is ${how}.`, `<b>${win}</b> is ${lg ? 'longer' : 'shorter'}.`), D: D2({ ring: tf ? null : lg ? 1 : 0, foot: { t: tf ? W : win, c: 'a' } }) }], d => tf ? `${op('Is it true?')}${E.a(W, d)}` : `${op(lg ? 'Longer =' : 'Shorter =')}${E.a(win, d)}`);
  }
  /* More: which unit (seconds, minutes, hours), who was faster, read the stopwatch, put times in order. A dial can stop part way: v = seconds (or minutes) of 60. */
  const ACT = [[/clap/, 0, 'Clap 1 time', 'Say "one". It is done.'], [/blink/, 0, 'Blink', 'Say "one". It is done.'], [/jump 1|star jumps/, 0, 'Jump', 'Each jump is about 1 second.'], [/wash your hands/, 0, 'Wash hands', 'It is short. We can count it: 1, 2, 3 ...'], [/write your name/, 0, 'Write a name', 'It is short. The hand goes only part of 1 turn.'],
    [/brush/, 1, 'Brush teeth', 'The hand goes around about 2 times.'], [/lunch/, 1, 'Eat lunch', 'The hand goes around many times, but not 60 times.'], [/shower/, 1, 'Have a shower', 'The hand goes around 5 times.'], [/sleep/, 2, 'Sleep', 'We sleep all night. That is a very long time.'], [/school day/, 2, 'A school day', 'We have many lessons and lunch. That is a long time.']];
  function planB(I) {
    if (!I || !I.text) return null; const { y, o, g, a } = SM, E = TK.EQ, Q = I.low.replace(/^.*?★+\s*/, ''), near = SM.lower([I.answer].concat(I.how).join(' ; ')), op = t => `<span class="eq-op">${t}</span>`, UN = ['seconds', 'minutes', 'hours'], acts = ACT.filter(x => x[0].test(Q)).sort((p, q) => Q.search(p[0]) - Q.search(q[0]));
    const DU = (k, X) => Object.assign({ dials: [{ t: '1 second', s: '1', on: k > 0, sm: 1, c: 'o' }, { t: '1 minute', s: '60', u: 'seconds', on: k > 0, c: 'g' }, { t: '1 hour', s: '60', u: 'minutes', on: k > 0, c: 'y' }] }, X), sz = ['1 small mark', '1 full turn', '60 full turns'];
    if (/circle the unit|time it takes/.test(Q) && acts.length === 1) { const [, u, nm, why] = acts[0], n = (Q.match(/(?:takes|for) (\d+) to|for (\d+) each/) || []).slice(1).find(Boolean), all = UN.map(z => new RegExp(z).test(near)); const ch = Q.match(/2 seconds2 minutes2 hours/), w = ch ? '2 ' + UN[u] : n ? `${n} ${UN[u]}` : UN[u]; if (!all[u] || all.filter(Boolean).length > 1) return null;
      return { kind: 'unit', eq: d => `${op(nm + ':')}${E.a(w, d)}`, L: [{ say: `1 second is ${o(sz[0])}. 1 minute is ${g(sz[1])}. 1 hour is ${y(sz[2])}.`, D: DU(1) }, { say: `Think: ${SM.lower(nm)}. ${why}`, D: DU(1, { foot: { t: nm, c: 'n' } }) }, { say: `${n && +n > 1 ? `${n} ${UN[(u + 1) % 3]} does not fit. ` : ''}It takes ${a(w)}.` + SM.end(['A minute is too long for this.', 'A second is too short. An hour is too long.', 'A minute is too short for this.'][u], `${nm}: <b>${UN[u]}</b>.`), D: DU(1, { ring: u, foot: { t: `${nm}: ${w}`, c: 'a' } }) }] }; }
    if (/circle all the things that take seconds/.test(Q) && acts.length > 2) { const Y = acts.filter(x => !x[1]), N = acts.filter(x => x[1]), f = x => SM.lower(x[2]).replace(/^a | 1 time/g, ''); if (!Y.length || !Y.every(x => near.includes(f(x))) || N.some(x => near.includes(f(x)))) return null;
      return { kind: 'unit', eq: d => `${op('Seconds:')}${E.a(Y.map(f).join(', '), d)}`, L: [{ say: `1 second is ${o(sz[0])}. 1 hour is ${y(sz[2])}.`, D: DU(1) }, { say: `${N.map((x, i) => i ? SM.lower(x[2]) : x[2]).join(' and ')}: these take a long time. They take ${y('hours')}.`, D: DU(1, { ring: 2, foot: { t: N.map(f).join(', '), c: 'n' } }) }, { say: `${Y.map((x, i) => i ? f(x) : x[2].replace(/ 1 time/, '')).join(' and ')}: these are very short. They take ${a('seconds')}. Circle them.` + SM.end('We can say "one" and it is done.', `<b>${Y.map(f).join('</b> and <b>')}</b> take seconds.`), D: DU(1, { ring: 0, foot: { t: Y.map(f).join(', '), c: 'a' } }) }] }; }
    if (/who was fast/.test(Q)) { const R = [...I.text.matchAll(/([A-Z][a-z]+?)(\d+) seconds/g)].map(m => [m[1].replace(/^NameTime/, ''), +m[2]]).filter(r => r[0]), S = R.slice().sort((p, q) => p[1] - q[1]); if (R.length < 2 || R.length > 3 || R.some(r => r[1] > 60) || S[0][1] === S[1][1] || !new RegExp('^\\W*' + S[0][0] + '\\b').test(I.answer)) return null; const C = 'ogy', D = (k, X) => Object.assign({ dials: R.map((r, i) => ({ t: r[0], s: String(r[1]), u: 'seconds', v: r[1], on: i < k, c: C[i] })) }, X);
      return { kind: 'fast', eq: d => `${op(R.length > 2 ? 'The fastest:' : 'Faster:')}${E.a(S[0][0], d)}`, L: [{ say: 'The timer starts at 0 for each child.', D: D(0) }].concat(R.map((r, i) => ({ say: `${r[0]} stops at ${[o, g, y][i](r[1] + ' seconds')}.`, D: D(i + 1) })), [{ say: `${S[0][1]} is the least time. ${a(S[0][0])} ${R.length > 2 ? 'is the fastest' : 'was faster'}.` + SM.end('Less time means faster.', `<b>${S[0][1]} seconds</b> is the least time.`), D: D(9, { ring: R.indexOf(S[0]), foot: { t: S[0][0], c: 'a' } }) }]) }; }
    { const m = Q.match(/read the stopwatch\. (\d+)m:(\d+)s/); if (m && +m[1] === 0 && TK.numsIn(near).includes(+m[2])) { const n = +m[2], f = n - n % 5, one = Array.from({ length: n - f }, (_, i) => f + i + 1); if (f < 10) return null; const D = (v, X) => Object.assign({ dials: [{ t: '00m : ' + m[2] + 's', s: v ? String(v) : '', u: v ? 'seconds' : '', v: v || 1, on: !!v, c: 'o' }] }, X); return { kind: 'read', eq: d => `${op('Seconds:')}${E.a(n, d)}`, L: [{ say: `m means minutes. There are ${y('0 minutes')}. s means seconds.`, D: D(0) }, { say: `Count in 5s on the dial: ${o(Array.from({ length: f / 5 }, (_, i) => i * 5 + 5).join(', '))}.`, D: D(f) }, { say: `${one.length ? `Count on in 1s: ${o(one.join(', '))}. ` : ''}It shows ${a(n + ' seconds')}.` + SM.end('0 minutes, so only seconds.', `<b>${n}</b> seconds.`), D: D(n, { foot: { t: n + ' seconds', c: 'a' } }) }] }; } }
    if (/order the times\. start with the shortest/.test(Q)) { const T0 = [[/(\d+) seconds/, m => +m[1], m => m[1] + ' seconds'], [/1 minute(?!s)/, () => 60, () => '1 minute'], [/quarter of ?an hour/, () => 900, () => 'quarter hour'], [/1 hour/, () => 3600, () => '1 hour']], F = T0.map(([re, v, t]) => { const m = Q.match(re); return m && [v(m), t(m)]; }).filter(Boolean); if (F.length !== 4) return null; const at = F.map(f => near.indexOf(f[1].replace('quarter hour', 'quarter of an hour'))); if (at.some((x, i) => x < 0 || i && x < at[i - 1])) return null;
      const D = (k, X) => Object.assign({ dials: F.map((f, i) => ({ t: f[1], s: f[0] < 3600 && f[0] > 60 ? String(f[0] / 60) : String(Math.min(60, f[0])), u: f[0] > 60 ? 'minutes' : 'seconds', v: f[0] > 60 ? f[0] / 60 : f[0], on: k.includes(i), c: f[0] > 60 ? 'g' : 'o' })) }, X);
      return { kind: 'order', eq: d => `${op('Shortest first:')}${E.a(`${F[0][0]} s, 1 min, 15 min, 1 h`, d)}`, L: [{ say: `Seconds: ${F[0][0]} seconds is less than 1 full turn. 1 minute is ${o('60 seconds')}.`, D: D([0, 1]) }, { say: `Minutes: a quarter of an hour is 60 ÷ 4 = ${g('15 minutes')}. 1 hour is ${g('60 minutes')}.`, D: D([0, 1, 2, 3]) }, { say: `Shortest first: ${F.map(f => a(f[1].replace('quarter hour', 'quarter of an hour'))).join(', ')}.` + SM.end('Change them to seconds and minutes. Then compare.', `The shortest is <b>${F[0][1]}</b>.`), D: D([0, 1, 2, 3], { foot: { t: `${F[0][0]} s, 1 min, 15 min, 60 min`, c: 'a' } }) }] }; }
    if (/takes longer\. eat a grapecook dinner/.test(Q) && /cook dinner/.test(near)) { const D = (k, X) => Object.assign({ dials: [{ t: 'Eat a grape', s: '5', u: 'seconds', v: 5, on: k > 0, c: 'o' }, { t: 'Cook dinner', s: '40', u: 'minutes', v: 40, on: k > 1, c: 'g' }] }, X); return { kind: 'longer', eq: d => `${op('Longer:')}${E.a('cook dinner', d)}`, L: [{ say: `Eat a grape: it is very quick. About ${o('5 seconds')}.`, D: D(1) }, { say: `Cook dinner: cut, cook and wait. About ${g('40 minutes')}.`, D: D(2) }, { say: `Minutes are longer than seconds. Circle ${a('cook dinner')}.` + SM.end('1 minute is 60 seconds.', '<b>Cook dinner</b> takes longer.'), D: D(2, { ring: 1, foot: { t: 'cook dinner', c: 'a' } }) }] }; }
    return null;
  }
  function drawDm(ctx, D) {
    const { PAL, txt, foot } = dq(), n = D.dials.length, ft = D.foot ? 60 : 0, sw = DW / n, r = Math.min(104, sw * 0.4, (316 - ft - 52) / 2), H = 2 * r + 60 + ft, cy = r + 12;
    let g = ''; D.dials.forEach((d, i) => { const cx = sw * (i + 0.5), P = d.c === 'y' ? [PAL.y[0], '#1d2733'] : PAL[d.c], u = n < 4 && d.u, rr = r - (n > 2 ? 9 : 14), tk = Array.from({ length: 60 }, (_, k) => { const q = k * Math.PI / 30, r1 = r - 3, r2 = r - (k % 5 ? 8 : 15); return `M${(cx + r1 * Math.sin(q)).toFixed(1)} ${(cy - r1 * Math.cos(q)).toFixed(1)}L${(cx + r2 * Math.sin(q)).toFixed(1)} ${(cy - r2 * Math.cos(q)).toFixed(1)}`; }).join('');
      g += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#fff" stroke="#1d2733" stroke-width="3"/>`; if (d.on) { const e = d.sm ? Math.PI / 30 : d.v ? Math.min(1.9999, d.v / 30) * Math.PI : Math.PI * 1.9999, x = cx + (rr - 12) * Math.sin(e), y = cy - (rr - 12) * Math.cos(e); g += `<path data-turn="${i}" d="M${cx} ${(cy - rr + 12).toFixed(1)} A${(rr - 12).toFixed(1)} ${(rr - 12).toFixed(1)} 0 ${e > Math.PI ? 1 : 0} 1 ${x.toFixed(2)} ${y.toFixed(2)}" fill="none" stroke="${P[0]}" stroke-width="${n > 2 ? 14 : 22}"/>`; } g += `<path d="${tk}" stroke="#1d2733" stroke-width="2"/>`;
      if (d.s && d.on) g += txt(cx, cy + (u ? -10 : 0), d.s, r * 0.42, P[1], 'middle', `data-in="${i}"`) + (u ? txt(cx, cy + 22, u, n > 2 ? 18 : 21, P[1], 'middle', `data-in="${i}"`) : ''); g += txt(cx, cy + r + 26, d.t, Math.min(28, sw / 7)); if (D.ring === i) g += `<circle data-rg="1" cx="${cx}" cy="${cy}" r="${r + 6}" fill="none" stroke="#1857b8" stroke-width="6"/>`; });
    dq().put(ctx, `<svg viewBox="0 0 ${DW} ${H.toFixed(1)}" xmlns="${NS}" role="img" aria-label="Timer dials">${g}${foot(D, DW, H)}</svg>`, DW, H);
  }
  const moveDm = (D, P) => (q, svg) => { const all = k => [...svg.querySelectorAll(`[data-${k}]`)], was = i => P && P.dials[i] && P.dials[i].on; D.dials.forEach((d, i) => { if (d.on && (!was(i) || P.dials[i].v !== d.v)) { q.draw(svg.querySelector(`[data-turn="${i}"]`), { ms: d.sm ? 600 : 1800 }); q.appear(all('in').filter(e => +e.dataset.in === i)); } }); if (D.ring != null) q.draw(svg.querySelector('[data-rg]'), { ms: 800 }); if (D.foot) q.fade(all('foot'), { ms: 500 }); if (!P) q.fade(all('in'), { ms: 300 }); return q; };
/*DM*/
  const def = {
    key: 'timer', title: 'Timer', icon: '⏱', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-timer', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.45, 560),
    init(cfg) {
      const lm = String(cfg.label || '').match(/(\d+)\s*min/i), m = clamp(int(cfg.minutes, lm ? +lm[1] : 1), 0, 60), sec = clamp(int(cfg.seconds, 0), 0, 59), t = clamp(m * 60 + sec, 1, 3600);
      const l = secs(cfg.left);
      return { total: t, left: Number.isFinite(l) ? clamp(l, 0, t) : t, run: false, endAt: 0, rev: {} };
    },
    fix(ctx) { const s = ctx.s; if (s.run && left(s) <= 0) { s.run = false; s.left = 0; } },
    // the time left is on the dial, the minutes on their stepper, the time used (a "?") on the dial once some has gone
    read: () => [],
    used: s => left(s) < s.total,
    controls(ctx) {
      const s = ctx.s, m = Math.floor(s.total / 60);
      return [
        { t: 'btn', k: 'go', label: s.run ? 'Pause' : left(s) <= 0 ? 'Start again' : 'Start', ic: s.run ? 'pause' : 'play', pri: !s.run, noUndo: true, run: () => this.start(ctx) },
        { t: 'step', k: 'm', label: 'Minutes', val: m, min: 0, max: 60, inc: () => this.more(ctx, 60), dec: () => this.more(ctx, -60) },
        { t: 'step', k: 'sec', label: 'Seconds', val: s.total % 60, min: 0, max: 50, opt: true, inc: () => this.more(ctx, 10), dec: () => this.more(ctx, -10) },
        { t: 'btn', k: 'again', label: 'Back to ' + mmss(s.total), ic: 'reset', opt: true, dis: !s.run && s.left === s.total, why: 'It is at the start time', run: () => { s.run = false; s.left = s.total; } },
      ];
    },
    // add (or take away) time: the time left moves with it, a running timer keeps running
    more(ctx, d) {
      const s = ctx.s, t = s.total + d;
      if (t < 10 || t > 3600) { ctx.toast(t < 10 ? 'At least 10 seconds' : 'Up to 60 minutes'); return false; }
      const l = left(s); s.total = t;
      if (s.run) { s.endAt += d * 1000; if (left(s) <= 0) { s.run = false; s.left = 0; } } else s.left = clamp(l + d, 0, t);
    },
    set(ctx, t) { const s = ctx.s; if (!Number.isInteger(t) || t < 1 || t > 3600) return false; s.total = t; s.left = t; s.run = false; },
    // what the model shows (tools_touch_test): the minutes, the time left, the time used on show
    shows(ctx) { const s = ctx.s, out = [String(Math.floor(s.total / 60)), mmss(left(s))]; if (s.total % 60) out.push(mmss(s.total)); if (this.used(s) && ctx.shown('used')) out.push(mmss(s.total - left(s))); return out; },
    // Show steps (Tim, 4 Dec): the time it was set to (its mark lit), the time left (the red part lit), then the time used one
    // minute a step, each minute's wedge of the dial lit with the time used so far ("1 + 1 = 2 minutes used"; more than 8:
    // a few minutes a step); the last step gives the time used
    steps(ctx) {
      const s = ctx.s, t = left(s); if (t >= s.total) return [];
      const big = s.total > 600, whole = !(t % 60) && !(s.total % 60), N = x => whole ? String(x / 60) : mmss(x), M = x => whole ? x / 60 + (x === 60 ? ' minute' : ' minutes') : mmss(x);
      const cuts = this.usedCuts(s, t), k = Math.ceil(cuts.length / 8), out = [];
      const mk = s.total % (big ? 300 : 60) ? '[data-dial] .w4-face' : `[data-num="${s.total / 60}"]`;
      out.push({ say: `The timer was set to ${mmss(s.total)}`, run: () => { }, hi: mk });
      out.push({ say: `It shows ${mmss(t)} left`, run: () => { }, hi: '.w4-sec' });
      for (let i = 0; i < cuts.length; i += k) {
        const j = Math.min(cuts.length, i + k), a = cuts[i][0], b = cuts[j - 1][1], last = j === cuts.length, u0 = a - t, u1 = b - t;
        out.push({ say: `${M(b - a)}. ${u0 ? `${N(u0)} + ${N(b - a)} = ` : ''}${M(u1)} used${last ? `. ${mmss(s.total)} − ${mmss(t)} = ${mmss(s.total - t)}` : ''}`,
          run: S => { if (last) S.rev.used = true; }, hi: cuts.slice(i, j).map((_, q) => `[data-um="${i + q}"]`) });
      }
      return out;
    },
    // the time used split at the whole minutes: [from, to] in seconds (from the time left up to the time it was set to)
    usedCuts(s, t) { const out = []; let a = t; while (a < s.total) { const b = Math.min(s.total, (Math.floor(a / 60) + 1) * 60); out.push([a, b]); a = b; } return out; },
    note(ctx) { const s = ctx.s; return !s.run && left(s) === 0 ? '<span class="w2-big">Time is up!</span>' : ''; },
    summary: ctx => { const s = ctx.s; return { total: s.total, left: left(s), run: s.run, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    ang(s, t) { return Math.min(360, t / 3600 * 360 * (s.total > 600 ? 1 : 6)); },
    demo(ctx, P) { return SM && dq() ? dq().demo(ctx, (I => planOf(I) || planB(I))(dq().info(P)), moveDm) : null; },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx, t = left(s), c = s.col.d || '#e5484d', a = this.ang(s, t);
      // laid out for the room's shape (Tim, 4 Dec: the picture fills the tool area): a wide room has the time left (and the
      // time used) in big digits beside the dial, a square or tall room has them on the dial
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, ra = rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 1;
      const SW = ra > 1.3 ? Math.round(Math.min(H * ra, H * 2) - W) : 0, side = SW >= 160, VW = side ? W + SW : W;
      const SX = W + SW / 2 - 6, FS = Math.round(Math.min(150, SW / 2.3));
      // the dial: up to 10 minutes (0-10 round the face) or up to 60 minutes; the red sector is the time left
      const big = s.total > 600, max = big ? 60 : 10;
      let g = `<g data-dial="1"><circle class="w4-face${s.run ? ' hi' : ''}" cx="${CX}" cy="${CY}" r="${R}"/>`;
      if (t > 0) { const [x, y] = pt(a, R - 18), lg = a > 180 ? 1 : 0;
        g += a >= 359.9 ? `<circle cx="${CX}" cy="${CY}" r="${R - 18}" style="fill:${c}" class="w4-sec"/>` : `<path class="w4-sec" d="M${CX} ${CY} L${CX} ${CY - R + 18} A${R - 18} ${R - 18} 0 ${lg} 1 ${x.toFixed(1)} ${y.toFixed(1)} Z" style="fill:${c}"/>`; }
      for (let i = 0; i < max; i++) { const [x1, y1] = pt(i * 360 / max, R - 4), [x2, y2] = pt(i * 360 / max, R - 24); g += `<line class="w4-tk" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"/>`; }
      for (let i = 0; i < max; i += big ? 5 : 1) { const [x, y] = pt(i * 360 / max, R - 62); g += `<g data-num="${i || max}">` + W4.txt(x, y, String(i), 40, 'w4-lab tm-num') + '</g>'; }
      // the time used, a see-through wedge a minute (Show steps lights them)
      if (!s.run && t < s.total) this.usedCuts(s, t).forEach(([u0, u1], i) => { const a0 = this.ang(s, u0), a1 = this.ang(s, u1), [x0, y0] = pt(a0, R - 18), [x1, y1] = pt(a1, R - 18);
        g += `<path data-um="${i}" d="M${CX} ${CY} L${x0.toFixed(1)} ${y0.toFixed(1)} A${R - 18} ${R - 18} 0 ${a1 - a0 > 180 ? 1 : 0} 1 ${x1.toFixed(1)} ${y1.toFixed(1)} Z" fill="none" stroke="none" pointer-events="none"/>`; });
      g += side ? `<circle class="w4-mid" cx="${CX}" cy="${CY}" r="34"/></g>` + W4.txt(SX, this.used(s) ? CY - FS * 0.3 : CY + 4, mmss(t), FS, 'w4-t')
        : `<circle class="w4-mid" cx="${CX}" cy="${CY}" r="104"/>` + W4.txt(CX, CY + 4, mmss(t), 70, 'w4-t') + '</g>';
      // the time used: a "?" on the dial (tap to show), once some time has gone
      if (this.used(s)) { const on = ctx.shown('used');
        const k = side ? Math.min(1.6, SW / 200) : 1, ux = side ? SX : CX, uy = side ? CY + FS * 0.25 : CY + 106, uw = 180 * k, uh = 50 * k;
        g += `<g class="w2-q${on ? ' on' : ''}" data-q="used"><rect x="${ux - uw / 2}" y="${uy}" width="${uw}" height="${uh}" rx="${12 * k}"/><text x="${ux}" y="${uy + uh / 2 + 1}" font-size="${Math.round(34 * k)}" text-anchor="middle" dominant-baseline="middle" font-weight="700">Used ${on ? mmss(s.total - t) : '?'}</text></g>`; }
      const [hx, hy] = pt(a, R - 18);
      g += `<g data-handle="1"><circle class="w4-grip" cx="${hx}" cy="${hy}" r="26"/></g>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${VW} ${H}" xmlns="${NS}" role="img" aria-label="Timer: ${mmss(t)} left">${g}</svg>`;
      size(ctx, VW, H);
    },
    start(ctx) { const s = ctx.s; if (s.run) { s.left = left(s); s.run = false; return; } if (left(s) <= 0) s.left = s.total; s.endAt = Date.now() + s.left * 1000; s.run = true; },
    parts: '[data-dial], [data-handle], [data-q]',
    partLabel: (ctx, el) => el.dataset.q ? 'The time used' : el.dataset.handle ? 'The handle: drag to set the time' : ctx.s.run ? 'The timer: tap to pause' : 'The timer: tap to start',
    part(ctx, el) { return el.closest && el.closest('.wyt [data-dial]') ? 'd' : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (id !== 'd') return; if (c) ctx.s.col.d = c; else delete ctx.s.col.d; },
    // a tap acts at once (no pop-up): the time used shows (again: hides); the dial starts or pauses the timer
    tap(ctx, el) { TK.closePops(); const q = el.closest && el.closest('[data-q]'); if (q) { const on = ctx.shown('used'); return ctx.act(() => { ctx.s.rev.used = !on; if (on) ctx.s.all = false; }); } if (el.closest && el.closest('[data-dial], [data-handle]')) { this.start(ctx); ctx.draw(); } },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => el.closest && el.closest('[data-handle]') ? {} : null,
        over: (ref, p) => { if (!ref.saved) { ctx.save(); ref.saved = true; } const t = this.angT(ctx, p); this.set(ctx, t); ctx.draw(); return { text: mmss(t), go: true }; },
        drop: (ref, p) => { if (!ref.saved) ctx.save(); this.set(ctx, this.angT(ctx, p)); ctx.draw(); },
        noRing: () => true,
      });
      const iv = setInterval(() => { if (!ctx.root.isConnected) return clearInterval(iv); const s = ctx.s; if (!s.run) return; if (left(s) <= 0) { s.run = false; s.left = 0; ctx.toast('Time is up!'); } ctx.draw(); }, 500);
    },
    angT(ctx, p) { let a = Math.atan2(p[0] - CX, CY - p[1]) * 180 / Math.PI; if (a < 0) a += 360; const big = ctx.s.total > 600, max = big ? 3600 : 600, t = Math.round(a / 360 * max / (big ? 60 : 30)) * (big ? 60 : 30); return clamp(t || max, 30, max); },
    handC(ctx, da = 0) { const s = ctx.s, a = this.ang(s, left(s)) + da, [x, y] = pt(a, R - 18); return P2S(ctx, x, y); },
    help: [
      { demo: 'drag', say: 'Drag the handle round to set the time.', show: ctx => ({ pts: [def.handC(ctx), def.handC(ctx, 40), def.handC(ctx, 80)] }) },
      { demo: 'tap', say: 'Tap the timer to start it. Tap again to pause.', show: ctx => ({ tap: true, pts: [P2S(ctx, CX, CY)] }) },
      { demo: 'step', say: 'Use Minutes − and + to set the time, even while it runs.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="m"][data-cd="1"]')] }) },
    ],
    tips: ['The red part is the time left: students see time shrink, even before they read 2:30.',
      'Set it with the handle (half minutes up to 10 minutes, whole minutes beyond) or Minutes − / +.',
      'Use Minutes + instead of stopping when a task runs long.',
      'Pause it and ask "How much time has passed?"; tap Used ? to check.'],
    coach: [
      { at: ctx => { const p = def.handC(ctx); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the handle to set the time.', side: 'right' },
      { at: ctx => { const p = P2S(ctx, CX, CY); return { left: p[0] - 50, top: p[1] - 50, right: p[0] + 50, bottom: p[1] + 50, width: 100, height: 100 }; }, say: 'Tap the timer to start it.', side: 'right' },
      HELPBTN],
    left, mmss,
  };
  TK.define(def);
})();
