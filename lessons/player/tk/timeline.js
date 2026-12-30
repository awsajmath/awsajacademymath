/* Kit tool: timeline (Time line: elapsed time). It was a "coming soon" chip that opened the Clock (player.js SWAP); this file
   is the real tool. Set-up keys: { k: 'timeline', start: "3:25", end: "4:10", ticks: 5 | 10 | 30, clock: true, jumps: [...] }.
   Times may be 12-hour ("3:25", "11:30 p.m.") or 24-hour ("08:10", "15:40": a leading zero or an hour past 12 draws the
   whole line in 24-hour labels). An end before the start wraps past 12:00 (or midnight on a 24-hour line).
   Tools audit 18 Dec, round 2 (Tim: bold and easy for young students; mockups/timeline_mock.html #A-#F, 27-timeline-round2-
   before-after.png, 28-timeline-jumps-animated.gif): a thick rounded track, big o'clock time chips, 5-minute marks as small
   dots, half hours as short bars, thick jump arcs with arrowheads on the curve's end tangent, big pill labels, big start /
   end dots with yellow time chips, bold clocks (12, 3, 6, 9).
   The set-up carries only the two times, so the plan comes from the problem (P = probInfo: its words and its answers):
     A  how long      ("How long is it from 3:25 to 4:10?"): jump to the next o'clock, then on; the total (35 + 10 = 45)
     B  end time      ("starts at 11:50 and lasts 40 minutes"): + the minutes to the o'clock, then the rest; after 12 noon a
                      p.m. note; small start / end clocks when the set-up has clock: true
     C  over an hour  (07:50 to 09:05, a timetable): small jump, hour jump, small jump; a timetable chip with the two times
     D  start time    ("ends at 4:10, lasts 45 minutes"): count back from the end, the arrows point left
     E  read a clock  ("half past 9", "quarter to 9", "25 minutes past 4"): a big clock and the hour as a short line
   Whole hours are one jump each (up to 3; more are one jump "6 hours"). A trip of an hour or more whose end minutes are not
   less than its start minutes jumps the minutes first (09:10 -> 09:31 -> 10:31): the smallest unit goes first. A plan is offered only when it lands on the
   problem: the given times and minutes in its words agree with the set-up, and its answers (when it has any) hold the
   answer the plan finds (45 for 45 minutes; 1 and 15 for 1 hour 15 minutes; 12 and 30 for 12:30). Otherwise a problem
   that asks how long gets the plain how-long plan when its answers agree, and anything else has no Show me.
   Show me (def.demo, the shared frame): 2 to 4 steps on the plan's picture (s.dm). Each new jump ANIMATES (the arc draws
   itself while a ball rides it, the arrowhead and the label pop in on landing: AwsajHop, tk/hop.js, plus a Web Animations
   pop); the other new parts fade in. Nothing moves with reduced motion. The equation strip: the given numbers yellow, the
   answer box blue at the end. The last step has a Why line and a plain Class echo (TK.EQ.end).
   Try it (mockup F), 3 steps on a step card in the picture: 1 tap where the first jump lands (the o'clock), 2 tap the end
   (or, for an end or start time, where the rest of the jump lands), 3 pick the total (or the time) under the picture. A
   one-jump trip starts at step 2. Reading a clock: pick the time. A problem with no plan: the free line (tap the line to
   jump from the start; the jumps add up under it). Behind the gear: Clear (start Try it again). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { NS, HELPBTN, elC, size, esc, clamp } = TK.util;
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  // Tim's colours: first jump orange, last jump green, whole hours blue tint, the answer only blue, givens yellow
  const C = { o: '#F6B26B', oe: '#C77A1E', g: '#93C47D', ge: '#4E8A35', hb: '#CFE0F7', bl: '#1565C0', bk: '#0D47A1', ink: '#1A1614', mut: '#6B6158',
    y: '#fde68a', ye: '#C9A227', trk: '#FFF8E6', half: '#8A8074', dot: '#B9AFA2', ball: '#F28C28', q: '#B4530A', line: '#D6CDBD' };
  const JC = { o: [C.o, C.oe], g: [C.g, C.ge], b: [C.hb, C.bl] };
  if (!document.getElementById('tk-css-timeline')) {
    const st = document.createElement('style'); st.id = 'tk-css-timeline';
    st.textContent = `.wyt .tl-mat { fill: var(--paper, #F6F3EC); stroke: var(--line, #E5DED1); stroke-width: 2; }
.wyt .tl-t { pointer-events: none; font-family: Lexend, Andika, var(--ui, sans-serif); }
.wyt .tl-lab { transform-box: fill-box; transform-origin: center; }
.wyt [data-hit] { cursor: pointer; }
.wyt .tl-card { fill: #EEF4FF; } .wyt .tl-cardbar { fill: ${C.bl}; }
.wyt[data-tool="timeline"] [data-ck="pick"] .wy-seg button { font-size: calc(26px * var(--z)); font-weight: 800; min-width: 112px; justify-content: center; color: var(--ink); }
.wyt[data-tool="timeline"] [data-ck="pick"] .wy-seg button[aria-pressed="true"] { color: ${C.bl}; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="timeline"] .wy-mrow { flex-wrap: wrap; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="timeline"] .wy-eqn { flex-basis: auto; min-width: 0; }
.wyt[data-tool="timeline"] .wy-eqn .eq-op { white-space: nowrap; }
.wyt[data-tool="timeline"] .tl-eq { display: inline-flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 8px; font-size: calc(var(--k, 1) * 1em); }
.wyt.narrow[data-tool="timeline"] .tl-eq { font-size: calc(var(--kn, 1) * 1em); }
`;
    document.head.appendChild(st);
  }

  /* ---------------- times. Internally a time is minutes after midnight (a 12-hour set-up: after 12 o'clock); an end
     before its start wraps past 12:00 (12-hour) or midnight (24-hour, a.m. / p.m.) */
  const ptime = s => {
    const m = String(s == null ? '' : s).trim().match(/^(\d{1,2})\s*:\s*(\d{2})\s*(?:([ap])\.?\s*m\.?)?$/i); if (!m) return null;
    const h = +m[1], mi = +m[2]; if (h > 23 || mi > 59) return null;
    return { h, m: mi, ap: m[3] ? m[3].toLowerCase() : '', lead: /^0\d/.test(String(s).trim()) || h === 0 };
  };
  // the times in a problem's words: "3:25", "08:10", "4:15 p.m.", "6 o'clock" -> [{ v, h24 }]
  function timesIn(text) {
    const out = [], t = String(text || '').replace(/[’‘`]/g, "'");
    t.replace(/(?<![\d:.])(\d{1,2}):(\d{2})(?!\d)(\s*([ap])\.?\s*m\b\.?)?/gi, (all, h, m, x, ap) => {
      h = +h; m = +m; if (h > 23 || m > 59) return all;
      const h24 = !ap && (/^0/.test(all) || h > 12 || h === 0);
      out.push({ v: ap ? (h % 12 + (ap.toLowerCase() === 'p' ? 12 : 0)) * 60 + m : h24 ? h * 60 + m : (h % 12) * 60 + m, h24, ap: !!ap }); return all; });
    t.replace(/\b(\d{1,2})\s*o'clock/gi, (all, h) => { h = +h; if (h >= 1 && h <= 12) out.push({ v: (h % 12) * 60, h24: false }); return all; });
    return out;
  }
  // the lengths of time in a problem's words, in minutes: "40 minutes", "1 hour and 20 minutes", "2 hours", "half an hour"
  function dursIn(text) {
    // "the 24 hour clock", "a 12-hour time" are not lengths of time
    const out = [], t = String(text || '').toLowerCase().replace(/\b(?:12|24)[- ]?hours?(?= clock| time|\b)/g, ' ').replace(/\b\d+ minutes (?:past|to) \d+/g, ' ');
    t.replace(/(\d+)\s*(?:hours?|hrs?|h)\s*(?:and\s*)?(\d+)\s*(?:minutes?|mins?)\b|(\d+)\s*(?:minutes?|mins?)\b|(\d+)\s*(?:hours?|hrs?)\b|\bhalf an hour\b|\ba quarter of an hour\b|\ban hour\b/g,
      (all, h, m, mm, hh) => { out.push(h != null ? +h * 60 + +m : mm != null ? +mm : hh != null ? +hh * 60 : /half/.test(all) ? 30 : /quarter/.test(all) ? 15 : 60); return all; });
    return out;
  }
  const same12 = (x, y) => ((x % 720) + 720) % 720 === ((y % 720) + 720) % 720;
  // the set-up's two times as a model: { a, b, D (minutes), F: { ap, h24 } } or null
  function model(s, text) {
    const A = ptime(s.a), B = ptime(s.b); if (!A || !B) return null;
    const ap = !!(A.ap || B.ap), h24 = !ap && (A.lead || B.lead || A.h > 12 || B.h > 12);
    let a, b, day;
    if (ap) { const v = T => (T.h % 12 + ((T.ap || (A.ap || B.ap)) === 'p' ? 12 : 0)) * 60 + T.m; a = v(A); b = v(B); day = 1440; }
    else if (h24) { a = A.h * 60 + A.m; b = B.h * 60 + B.m; day = 1440; }
    else { a = (A.h % 12) * 60 + A.m; b = (B.h % 12) * 60 + B.m; day = 720; }
    if (b <= a) b += day;
    let tx = false;
    // 24-hour times in the problem's words that are these times on the 12-hour clock (16:45 for 4:45): a 24-hour line
    if (!ap && !h24 && text) { const ts = timesIn(text).filter(t => t.h24 && t.v >= 720); if (ts.some(t => same12(t.v, a) || same12(t.v, b))) { a += 720; b += 720; tx = true; } }
    const D = b - a; if (!(D > 0) || D > 16 * 60) return null;
    return { a, b, D, F: { ap, h24: h24 || tx, day: tx ? 1440 : day } };
  }
  const p2 = n => String(n).padStart(2, '0');
  // a time as the class writes it on this line ("3:25", "08:10", "11:30 p.m." with ap)
  function fmt(m, F, ap) {
    const mm = ((m % 1440) + 1440) % 1440, H = Math.floor(mm / 60), M = mm % 60;
    if (F && F.h24) return p2(H) + ':' + p2(M);
    return ((H % 12) || 12) + ':' + p2(M) + (ap ? (H >= 12 ? ' p.m.' : ' a.m.') : '');
  }
  const f24 = m => fmt(m, { h24: true });
  // "11:30 a.m." at the end of a sentence takes no second full stop
  const dd = t => String(t).replace(/([ap]\.m\.)(<\/span>)?\./g, '$1$2');
  const plural = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
  // a length of time: "45 minutes", "1 hour", "1 hour 15 minutes"; short: "45 min", "1 h 15 min"; minutes only: "80 minutes"
  const durL = (d, mins) => mins || d < 60 ? plural(d, 'minute') : d % 60 ? `${plural(Math.floor(d / 60), 'hour')} ${plural(d % 60, 'minute')}` : plural(d / 60, 'hour');
  const durS = (d, mins) => mins || d < 60 ? `${d} min` : d % 60 ? `${Math.floor(d / 60)} h ${d % 60} min` : plural(d / 60, 'hour');
  const jumpS = d => d % 60 === 0 && d >= 60 ? plural(d / 60, 'hour') : d > 60 ? durS(d) : `${d} min`;

  /* ---------------- the jumps. segs: from a to b, to the next o'clock first ('clock') or the minutes first, then the whole hours ('mins');
     back: from b down to a, to the o'clock before b first. Each { x1, x2 (minutes), k: 's' small | 'h' hours } */
  function hoursFrom(out, x, n, dir) { if (n <= 0) return x; if (n <= 3) { for (let i = 0; i < n; i++) { out.push({ x1: x, x2: x + dir * 60, k: 'h' }); x += dir * 60; } } else { out.push({ x1: x, x2: x + dir * 60 * n, k: 'h' }); x += dir * 60 * n; } return x; }
  function segs(a, b, mode) {
    const out = []; let x = a;
    if (mode === 'mins') { const m = a + (b - a) % 60, nx = Math.floor(a / 60) * 60 + 60; if (a % 60 && nx < m) { out.push({ x1: a, x2: nx, k: 's' }); x = nx; } if (m > x) out.push({ x1: x, x2: m, k: 's' }); hoursFrom(out, m, Math.floor((b - m) / 60), 1); return colour(out); }
    { const nx = Math.ceil(x / 60) * 60; if (nx > x && nx < b) { out.push({ x1: x, x2: nx, k: 's' }); x = nx; } x = hoursFrom(out, x, Math.floor((b - x) / 60), 1); }
    if (b > x) out.push({ x1: x, x2: b, k: 's' });
    return colour(out);
  }
  function segsBack(a, b) {
    const out = []; let x = b; const po = Math.floor(x / 60) * 60;
    if (po < x && po > a) { out.push({ x1: x, x2: po, k: 's' }); x = po; }
    else if (po === x && b - a > 60 && (b - a) % 60) { out.push({ x1: x, x2: x - (b - a) % 60, k: 's' }); x -= (b - a) % 60; }   // from an o'clock: the minutes first
    x = hoursFrom(out, x, Math.floor((x - a) / 60), -1);
    if (x > a) out.push({ x1: x, x2: a, k: 's' });
    return colour(out);
  }
  // colours by place on the line: the leftmost small jump orange, the rightmost green, hours blue; one small jump after
  // hours is green (the last jump), else orange
  function colour(L) {
    const lo = j => Math.min(j.x1, j.x2), sm = L.filter(j => j.k === 's').sort((p, q) => lo(p) - lo(q));
    L.forEach(j => { j.c = j.k === 'h' ? 'b' : 'o'; });
    if (sm.length > 1) sm[sm.length - 1].c = 'g';
    else if (sm.length === 1 && L.some(j => j.k === 'h' && lo(j) < lo(sm[0]))) sm[0].c = 'g';
    L.forEach((j, i) => { j.id = 'h' + i; j.d = Math.abs(j.x2 - j.x1); });
    return L;
  }

  /* ---------------- reading the problem */
  const norm = t => String(t || '').replace(/[’‘`]/g, "'").replace(/\s+/g, ' ').trim();
  const LONG = /how long|how many minutes|how much time|how many hours|\bduration\b|find the time from|the time between|for longer\?|minutes are in|minutes in (?:an?|\d+|half)|(?:\d+ hours?|an hour|half an hour)(?: and \d+ minutes?)? ?= ?(?:_+ )?minutes|\d:\d\d to \d{1,2}:\d\d(?::| is)|from \d{1,2}:\d\d to \d{1,2}:\d\d is/i;
  const CLAIM = /true or false|\bsays?\b|\bexplain\b|\bwho\b|\bwhich\b|\bfaster\b|\bslower\b|same time|\bnext (?:bus|train)\b|\blatest\b|does not stop|\bgr[ae]y\b|\bdash\b|\bcircle the (?:train|bus)\b/i;
  const asksMins = t => /how many minutes|minutes are in|minutes in|= ?(?:_+ )?minutes|is (?:_+ )?minutes|\bminutes\?/i.test(t) && !/hours? (?:and )?(?:_+ )?minutes\??\s*$/i.test(t);
  // reading words: "half past 9", "quarter to 9", "25 minutes past 4", "9 o'clock" -> [{ v (12-hour minutes), w (the words), to }]
  function readsIn(text) {
    // "o'clockhalf past 9" (two choices run together) reads as two; a clock face's "123456789101112" is no hour
    const t = norm(text).toLowerCase().replace(/o'clock(?=[a-z])/g, "o'clock "), out = [];
    const H = h => ((+h % 12) + 12) % 12;
    t.replace(/\bhalf past(?: (1[0-2]|[1-9])(?!\d))?/g, (a, h) => { out.push({ v: h ? H(h) * 60 + 30 : null, w: 'half past', h: h ? +h : null }); return a; });
    t.replace(/\bquarter past(?: (1[0-2]|[1-9])(?!\d))?/g, (a, h) => { out.push({ v: h ? H(h) * 60 + 15 : null, w: 'quarter past', h: h ? +h : null }); return a; });
    t.replace(/\bquarter to(?: (1[0-2]|[1-9])(?!\d))?/g, (a, h) => { out.push({ v: h ? H(+h - 1) * 60 + 45 : null, w: 'quarter to', h: h ? +h : null, to: true }); return a; });
    t.replace(/\b(\d{1,2}) minutes past (1[0-2]|[1-9])(?!\d)/g, (a, m, h) => { if (+m < 60) out.push({ v: H(h) * 60 + +m, w: `${+m} minutes past`, h: +h }); return a; });
    t.replace(/\b(\d{1,2}) minutes to (1[0-2]|[1-9])(?!\d)/g, (a, m, h) => { if (+m < 60) out.push({ v: H(+h - 1) * 60 + 60 - +m, w: `${+m} minutes to`, h: +h, to: true }); return a; });
    t.replace(/\b(1[0-2]|[1-9]) o'clock/g, (a, h) => { out.push({ v: H(h) * 60, w: "o'clock", h: +h }); return a; });
    return out;
  }
  // the answers hold this run of numbers
  const has = (ans, seq) => { for (let i = 0; i + seq.length <= ans.length; i++) if (seq.every((v, k) => Math.abs(ans[i + k] - v) < 1e-9)) return true; return false; };
  const durOK = (ans, D) => !ans.length || has(ans, [D]) || (D >= 60 && D % 60 && has(ans, [Math.floor(D / 60), D % 60])) || (D % 60 === 0 && has(ans, [D / 60]));
  const timeOK = (ans, m) => { if (!ans.length) return true; const mm = ((m % 1440) + 1440) % 1440, H = Math.floor(mm / 60), M = mm % 60, h12 = (H % 12) || 12;
    return has(ans, [H, M]) || has(ans, [h12, M]) || (M === 0 && (has(ans, [H]) || has(ans, [h12]))); };
  // which kind of problem, and does a plan land on it -> { kind: 'long' | 'end' | 'start' | 'read', ... } or null
  function readProb(s, P) {
    const text = norm(P && P.text), ans = ((P && P.ans) || []).map(Number).filter(Number.isFinite);
    const M = model(s, text); if (!M) return null;
    const ts = timesIn(text).concat(readsIn(text).filter(r => r.v != null && !/o'clock/.test(r.w)).map(r => ({ v: r.v }))), ds = dursIn(text), claim = CLAIM.test(text), isA = t => same12(t.v, M.a), isB = t => same12(t.v, M.b);
    const timesFit = ts.every(t => isA(t) || isB(t));
    const asks = LONG.test(text);
    const plain = () => asks && !/true or false|\bsays?\b/i.test(text) && durOK(ans, M.D) && (ts.length ? ts.some(isA) || ts.some(isB) : ds.includes(M.D)) ? { kind: 'long', M, mins: asksMins(text), text } : null;
    if (claim) return plain();
    if (asks) {
      // the times in the words are the set-up's; no times: the length in the words is the trip ("How many minutes in 2 hours?")
      if (!timesFit || (!ts.length && !ds.includes(M.D) && !/(?:timetable|schedule)|\bbus\b|\btrain\b|\btrip\b|\bjourney\b/i.test(text)) || !durOK(ans, M.D)) return null;
      return { kind: 'long', M, mins: asksMins(text), text };
    }
    // the length of time the trip is (a lesson title like "Tell the time to 5 minutes" may come first)
    const gd = ds.includes(M.D) ? M.D : ds.length ? ds[0] : null;
    if (gd === M.D && /\bbefore\b|\bearl(?:y|ier)\b|count back|start time|when did|what time did/i.test(text)) {
      if (!ts.some(isB) || !timeOK(ans, M.a)) return plain();
      return { kind: 'start', M, gd, text };
    }
    if (gd === M.D && /\bafter\b|\blater\b|\blasts?\b|\btakes?\b|\bends?\b|end time|arriv|finish|\+/i.test(text)) {
      if (!ts.some(isA) || !timeOK(ans, M.b)) return plain();
      return { kind: 'end', M, gd, gh: /\b\d+\s*hours?\b|\ban hour\b/i.test(text.replace(/\b(?:12|24)[- ]?hours?(?= clock| time|\b)/gi, ' ')), text, ask12: /12-hour/i.test(text), ask24: /24-hour/i.test(text), oc: /o'clock/i.test(text) && M.a % 60 === 0 && M.b % 60 === 0 };
    }
    // reading a clock: the time named in the words (one of the set-up's two times)
    const rs = readsIn(text);
    if (rs.length && !gd && !/\bafter\b|\blater\b|\bbefore\b/i.test(text)) {
      const cand = [];
      rs.forEach(r => [M.a, M.b].forEach(m => { const mm = m % 720; if (r.v != null ? same12(r.v, mm) : (r.w === 'half past' && mm % 60 === 30) || (r.w === 'quarter past' && mm % 60 === 15) || (r.w === 'quarter to' && mm % 60 === 45)) { if (!cand.some(c => same12(c.m, m))) cand.push({ m, r }); } }));
      if (cand.length !== 1) return plain();
      const { m, r } = cand[0], H = Math.floor((m % 720) / 60), hr = r.to ? ((H + 1) % 12) || 12 : (H % 12) || 12;
      if (ans.length && !has(ans, [hr]) && !timeOK(ans, m)) return null;
      const mm = m % 60;
      const words = mm === 0 ? `${hr} o'clock` : mm === 30 ? `half past ${hr}` : mm === 15 ? `quarter past ${hr}` : mm === 45 && r.to ? `quarter to ${hr}` : r.to ? `${60 - mm} minutes to ${hr}` : `${mm} minutes past ${hr}`;
      const digits = fmt(m, { h24: false });
      // the answer as asked: digits ("in digits", or the words were given), else the words
      const asDig = /in digits/i.test(text) || (/write the time/i.test(text) && !/\bor\b/i.test(text) && r.h != null);
      return { kind: 'read', M, m, words, digits, ans: asDig ? digits : words, to: !!r.to && mm !== 0, hr, text };
    }
    return plain();
  }

  /* ---------------- the pictures. A picture V: { look: 'L' | 'E', t0, t1, F, ticks, pins, hops, clocks, tt, note, ring }
     drawn DW wide and H high. Every part has a data-id (a new part fades in; a new jump plays its hop) */
  let DW = 1000;
  const setDW = rm => { DW = rm && rm.w > 40 ? clamp(Math.round(rm.w * 1.55), 660, 1000) : 1000; };
  const T = (id, x, y, t, fs, fill, o = {}) => `<text${id ? ` data-id="${id}"` : ''} class="tl-t${o.cls ? ' ' + o.cls : ''}" x="${(+x).toFixed(1)}" y="${(+y).toFixed(1)}" text-anchor="${o.a || 'middle'}" dominant-baseline="central" font-size="${Math.round(fs)}" font-weight="${o.w || 800}" fill="${fill}">${esc(t)}</text>`;
  const R = (x, y, w, h, fill, stroke, o = {}) => `<rect${o.id ? ` data-id="${o.id}"` : ''} x="${(+x).toFixed(1)}" y="${(+y).toFixed(1)}" width="${Math.max(0, w).toFixed(1)}" height="${Math.max(0, h).toFixed(1)}" rx="${o.rx != null ? o.rx : 10}" fill="${fill}" stroke="${stroke}" stroke-width="${o.sw || 4}"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''} pointer-events="none"/>`;
  // text width in drawing units (Lexend, bold)
  const tw = (s, fs) => [...String(s)].reduce((a, ch) => a + (/[:.,' ]/.test(ch) ? 0.32 : /[0-9]/.test(ch) ? 0.64 : /[mw]/.test(ch) ? 0.9 : /[A-Z−+]/.test(ch) ? 0.7 : 0.58), 0) * fs;
  const FSC = 34, CH = 54, PR = 21, TH = 38, AW = 12, PFS = 30, PH = 52;
  // a bold clock: 12, 3, 6, 9 and dots, the short hand ink, the long hand blue
  function clockG(id, cx, cy, r, m, q) {
    const mm = ((m % 720) + 720) % 720, h = mm / 60, mi = mm % 60;
    let s = `<g data-id="${id}" pointer-events="none"><circle cx="${cx}" cy="${cy}" r="${r}" fill="#fff" stroke="${C.ink}" stroke-width="${Math.max(4, r * 0.075)}"/>`;
    [[12, 0], [3, 90], [6, 180], [9, 270]].forEach(([n, d]) => { const a = d * Math.PI / 180; s += T('', cx + Math.sin(a) * r * 0.7, cy - Math.cos(a) * r * 0.7 + 1, String(n), Math.max(16, r * 0.3), C.ink); });
    for (let i = 0; i < 12; i++) { if (i % 3 === 0) continue; const a = i * Math.PI / 6; s += `<circle cx="${(cx + Math.sin(a) * r * 0.78).toFixed(1)}" cy="${(cy - Math.cos(a) * r * 0.78).toFixed(1)}" r="${(r * 0.055).toFixed(1)}" fill="${C.ink}"/>`; }
    if (q) s += T('', cx, cy, '?', r * 0.7, C.q);
    else {
      const ah = h * Math.PI / 6, am = mi * Math.PI / 30;
      s += `<line x1="${cx}" y1="${cy}" x2="${(cx + Math.sin(ah) * r * 0.46).toFixed(1)}" y2="${(cy - Math.cos(ah) * r * 0.46).toFixed(1)}" stroke="${C.ink}" stroke-width="${(r * 0.12).toFixed(1)}" stroke-linecap="round"/>` +
        `<line x1="${cx}" y1="${cy}" x2="${(cx + Math.sin(am) * r * 0.76).toFixed(1)}" y2="${(cy - Math.cos(am) * r * 0.76).toFixed(1)}" stroke="${C.bl}" stroke-width="${(r * 0.085).toFixed(1)}" stroke-linecap="round"/><circle cx="${cx}" cy="${cy}" r="${(r * 0.08).toFixed(1)}" fill="${C.ink}"/>`;
    }
    return s + '</g>';
  }
  const over = (p, q) => p.x < q.x + q.w && q.x < p.x + p.w && p.y < q.y + q.h && q.y < p.y + p.h;
  // the time line in a box: track, marks, o'clock chips, pins, jumps (arcs, heads, pills); hit rects in Try it
  function lineG(V, bx, hits) {
    const F = V.F, t0 = V.t0, t1 = V.t1, X0 = bx.x + 46, X1 = bx.x + bx.w - 46, k = (X1 - X0) / (t1 - t0), sx = m => X0 + (m - t0) * k;
    // a short room (a Guide-panel tab, the last step's tall card): everything a little smaller, no corner clocks or chip
    const cz = bx.h < 300, roomy = bx.h >= 330, long = t1 - t0 > 240;
    const { FSC, CH, PR, TH, AW, PFS, PH, AMIN, GAP } = bx.h < 160 ? { FSC: 26, CH: 38, PR: 15, TH: 28, AW: 9, PFS: 24, PH: 36, AMIN: 14, GAP: 14 } : bx.h < 200 ? { FSC: 28, CH: 42, PR: 17, TH: 30, AW: 10, PFS: 25, PH: 40, AMIN: 18, GAP: 18 } : cz ? { FSC: 30, CH: 46, PR: 18, TH: 32, AW: 11, PFS: 27, PH: 44, AMIN: 22, GAP: 20 } : { FSC: 34, CH: 54, PR: 21, TH: 38, AW: 12, PFS: 30, PH: 52, AMIN: 34, GAP: 24 };
    let g = '';
    // the corners: small clocks (clock: true) and the timetable chip; the jumps' labels keep clear of them
    const avoid = [];
    let topY = bx.y;
    if (V.clocks && roomy) {
      const r = clamp(bx.h * 0.13, 44, 64), y = bx.y + r + 4;
      V.clocks.forEach((c, i) => {
        const x = i ? bx.x + bx.w - r - 10 : bx.x + r + 10;
        g += clockG('ck' + i, x, y, r, c.m, c.q) + T('ckl' + i, x, y + r + 20, i ? 'end' : 'start', 24, C.mut, { w: 600 });
        avoid.push({ x: x - r - 6, y: bx.y, w: 2 * r + 12, h: 2 * r + 40 });
      });
    }
    if (V.tt && roomy) {
      const fs = 30, w = tw(V.tt.name, 24) + tw(V.tt.a, fs) + tw(V.tt.b, fs) + 92, h = 64, x = V.clocks ? bx.x + (bx.w - w) / 2 : bx.x + 8, y = bx.y + 2;
      g += `<g data-id="tt" pointer-events="none">${R(x, y, w, h, '#fff', C.line, { sw: 2.5, rx: 12 })}${T('', x + 20, y + h / 2, V.tt.name, 24, C.mut, { a: 'start', w: 600 })}` +
        `${T('', x + 40 + tw(V.tt.name, 24), y + h / 2, V.tt.a, fs, C.oe, { a: 'start' })}${T('', x + 64 + tw(V.tt.name, 24) + tw(V.tt.a, fs), y + h / 2, V.tt.b, fs, C.ge, { a: 'start' })}</g>`;
      avoid.push({ x: x - 4, y, w: w + 8, h: h + 6 });
    }
    // chips under the line: the pins' yellow chips first (row 1; the second goes to row 2 if they meet), then the o'clocks
    const chips = [], pinF = Math.min(V.pinFs || FSC, FSC);
    (V.pins || []).forEach(p => { if (p.show === 'n') return; const t = p.show === 'q' ? '?' : p.lab, w = Math.max(84, tw(t, pinF) + 30); chips.push({ k: 'p', p, t, x: sx(p.m) - w / 2, w, row: 1 }); });
    chips.forEach((c, i) => { if (i && chips.slice(0, i).some(d => d.row === 1 && c.x < d.x + d.w + 6 && d.x < c.x + c.w + 6)) c.row = 2; });
    const oc = [];
    for (let m = Math.ceil(t0 / 60) * 60; m <= t1; m += 60) oc.push(m);
    const ocChips = [];
    oc.forEach(m => {
      if ((V.pins || []).some(p => p.show !== 'n' && p.m === m)) return;
      const t = fmt(m, F), w = tw(t, FSC) + 28, c = { k: 'o', m, t, x: sx(m) - w / 2, w };
      const hit = row => chips.concat(ocChips).some(d => d.row === row && c.x < d.x + d.w + 8 && d.x < c.x + c.w + 8);
      if (c.x < bx.x + 2 || c.x + w > bx.x + bx.w - 2) return;
      if (!hit(1)) c.row = 1; else if (!hit(2) && !long && bx.h >= 230) c.row = 2; else return;
      ocChips.push(c);
    });
    const all = chips.concat(ocChips), rows = Math.max(1, ...all.map(c => c.row));
    const below = TH / 2 + GAP + 4 + rows * CH + (rows - 1) * 10 + 4, ly = bx.y + bx.h - below, ey = ly - TH / 2 - 2;
    const rowY = r => ly + TH / 2 + GAP + (r - 1) * (CH + 10);
    // the track and its marks: o'clock bars, half-hour bars, small dots (5 or 10 minutes; fewer when they crowd)
    g += `<rect data-id="trk" x="${(X0 - 30).toFixed(1)}" y="${(ly - TH / 2).toFixed(1)}" width="${(X1 - X0 + 60).toFixed(1)}" height="${TH}" rx="${TH / 2}" fill="${C.trk}" stroke="${C.ink}" stroke-width="5" pointer-events="none"/>`;
    const tk = +V.ticks >= 30 ? 0 : +V.ticks === 10 ? 10 : 5, dstep = [tk, 15, 30].filter(Boolean).find(st => st * k >= 15) || 0;
    const half = 30 * k >= 26 && !long;
    let marks = '';
    for (let m = Math.ceil(t0 / 5) * 5; m <= t1; m += 5) {
      const x = sx(m);
      if (m % 60 === 0) marks += `<rect x="${(x - 5.5).toFixed(1)}" y="${(ly - 34).toFixed(1)}" width="11" height="68" rx="4" fill="${C.ink}"/>`;
      else if (m % 30 === 0 && half) marks += `<rect x="${(x - 3.5).toFixed(1)}" y="${(ly - TH / 2 + 2).toFixed(1)}" width="7" height="${TH - 4}" rx="2" fill="${C.half}"/>`;
      else if (dstep && m % dstep === 0) marks += `<circle cx="${x.toFixed(1)}" cy="${ly.toFixed(1)}" r="5" fill="${C.dot}"/>`;
    }
    g += `<g data-id="marks" pointer-events="none">${marks}</g>`;
    // o'clock chips
    ocChips.forEach(c => { const y = rowY(c.row); g += `<g data-id="oc${c.m}" pointer-events="none">${R(c.x, y, c.w, CH, '#fff', C.ink, { rx: 13 })}${T('', c.x + c.w / 2, y + CH / 2 + 1, c.t, FSC, C.ink)}</g>`; });
    // the jumps: arc heights so that no two labels meet (the smallest jumps lowest), clear of the corners
    const room = ey - (bx.y + 4);
    const hops = (V.hops || []).map(j => Object.assign({}, j, { px1: sx(j.x1), px2: sx(j.x2) }));
    const placed = avoid.slice();
    hops.slice().sort((p, q) => Math.abs(p.px2 - p.px1) - Math.abs(q.px2 - q.px1)).forEach(j => {
      const span = Math.abs(j.px2 - j.px1), mx = (j.px1 + j.px2) / 2, top = Math.max(AMIN, room - PH - 4);
      let pw = Math.max(cz ? 80 : 96, tw(j.lab, PFS) + 34), hgt = clamp(span * 0.34, AMIN, Math.min(top, 120)), px = clamp(mx - pw / 2, bx.x + 4, bx.x + bx.w - pw - 4);
      const rect = () => ({ x: px - 4, y: ey - hgt - PH - 4, w: pw + 8, h: PH + 8 });
      for (let n = 0; n < 8 && placed.some(r => over(r, rect())) && hgt + 20 <= top; n++) hgt = Math.min(top, hgt + PH * 0.55);
      // still in the way: the number only ("13" for "13 min") in a narrower pill
      if (placed.some(r => over(r, rect())) && / min$/.test(j.lab)) { j.lab = j.lab.replace(/ min$/, ''); pw = Math.max(60, tw(j.lab, PFS) + 30); px = clamp(mx - pw / 2, bx.x + 4, bx.x + bx.w - pw - 4); }
      j.hgt = hgt; j.pw = pw; j.px = px; placed.push(rect());
    });
    hops.forEach(j => {
      const [fill, edge] = JC[j.c] || JC.o, x1 = j.px1, x2 = j.px2, mx = (x1 + x2) / 2, cy = ey - 2 * j.hgt;
      // the arrowhead on the curve's end tangent (the control point -> the end)
      const dx = x2 - mx, dy = ey - cy, L = Math.hypot(dx, dy) || 1, ux = dx / L, uy = dy / L, px = -uy, py = ux, a = 27, w = 15;
      const b1 = [x2 - ux * a + px * w, ey - uy * a + py * w], b2 = [x2 - ux * a - px * w, ey - uy * a - py * w], ex = x2 - ux * a * 0.55, eyy = ey - uy * a * 0.55;
      const ly2 = ey - j.hgt - PH;
      g += `<g class="tl-hop" data-id="${j.id}" pointer-events="none"><path class="tl-arc" d="M${x1.toFixed(1)} ${ey.toFixed(1)} Q ${mx.toFixed(1)} ${cy.toFixed(1)} ${ex.toFixed(1)} ${eyy.toFixed(1)}" fill="none" stroke="${edge}" stroke-width="${AW}" stroke-linecap="round"/>` +
        `<path class="tl-head" d="M${x2.toFixed(1)} ${ey.toFixed(1)} L${b1[0].toFixed(1)} ${b1[1].toFixed(1)} L${b2[0].toFixed(1)} ${b2[1].toFixed(1)}Z" fill="${edge}" stroke="${edge}" stroke-width="4" stroke-linejoin="round"/>` +
        `<g class="tl-lab">${R(j.px, ly2, j.pw, PH, fill, edge, { rx: PH / 2 })}${T('', j.px + j.pw / 2, ly2 + PH / 2 + 1, j.lab, PFS, C.ink)}</g></g>`;
    });
    // the try-it ring (step 1's target) and a hand
    if (V.ring != null) { const x = sx(V.ring); g += `<circle data-id="ring" cx="${x.toFixed(1)}" cy="${ly.toFixed(1)}" r="36" fill="none" stroke="${C.bl}" stroke-width="6" stroke-dasharray="8 7" pointer-events="none"/>` + T('hand', x + 40, ly - 64, '👆', 44, C.ink); }
    // the pins: big dots on the line, their yellow chips under it ("?" dashed brown when it is the answer)
    chips.forEach(c => {
      const p = c.p, x = sx(p.m), y = rowY(c.row), q = p.show === 'q';
      g += `<g data-id="pin${p.id || p.m}" pointer-events="none"><circle cx="${x.toFixed(1)}" cy="${ly.toFixed(1)}" r="${PR}" fill="${p.col}" stroke="#fff" stroke-width="5"/>` +
        `${R(c.x, y, c.w, CH, q ? '#fff' : p.ans ? '#E3EEFF' : C.y, q ? C.q : p.ans ? C.bl : C.ye, { rx: 13, dash: q ? '9 7' : '' })}${T('', c.x + c.w / 2, y + CH / 2 + 1, c.t, pinF, q ? C.q : p.ans ? C.bk : C.ink)}</g>`;
    });
    // taps (Try it): a rect for each place a jump can land
    if (hits) {
      const st = [5, 10, 15, 30, 60].find(s2 => s2 * k >= 30) || 60, cand = new Set();
      for (let m = Math.ceil(t0 / st) * st; m <= t1; m += st) cand.add(m);
      (V.must || []).forEach(m => cand.add(m));
      const list = [...cand].sort((p, q) => p - q), w = Math.max(24, st * k);
      list.forEach(m => { g += `<rect data-hit="m" data-m="${m}" x="${(sx(m) - w / 2).toFixed(1)}" y="${(ly - 60).toFixed(1)}" width="${w.toFixed(1)}" height="${(TH + 100).toFixed(1)}" fill="transparent" aria-label="${esc(fmt(m, F))}"/>`; });
    }
    return { g, ly, sx };
  }
  // E: reading a clock: a big clock, and the hour as a short line with the minutes as a blue arc
  function readG(V, bx) {
    const r = clamp(Math.min(bx.h * 0.44, bx.w * 0.2), 60, 170), cx = bx.x + r + 24, cy = bx.y + bx.h / 2, wordsOn = bx.h >= 300;
    let g = clockG('clk', cx, cy, r, V.m);
    // a short room: the hour line and its times fit from the bottom up (sizes from the room's height)
    const th = wordsOn ? 32 : clamp(Math.round(bx.h * 0.13), 14, 32), fl = wordsOn ? FSC : clamp(Math.round(bx.h * 0.17), 22, FSC), fa = wordsOn ? 34 : clamp(Math.round(bx.h * 0.16), 22, 34);
    const lx0 = cx + r + 70, lx1 = bx.x + bx.w - 40, h0 = Math.floor(V.m / 60) * 60, sx = m => lx0 + (m - h0) / 60 * (lx1 - lx0);
    const ly = wordsOn ? cy - 10 : Math.min(cy + 30, bx.y + bx.h - 4 - th - fl * 1.3), lby = wordsOn ? ly + 64 : ly + th + fl * 0.75;
    g += `<g data-id="hl" pointer-events="none"><line x1="${lx0 - 14}" y1="${ly}" x2="${lx1 + 14}" y2="${ly}" stroke="${C.ink}" stroke-width="${wordsOn ? 10 : 8}" stroke-linecap="round"/>`;
    for (let m = h0; m <= h0 + 60; m += 5) {
      const x = sx(m), big = m % 60 === 0, mid = m % 15 === 0;
      g += big ? `<rect x="${x - 5.5}" y="${ly - th}" width="11" height="${2 * th}" rx="4" fill="${C.ink}"/>` : mid ? `<rect x="${x - 3.5}" y="${ly - th * 0.56}" width="7" height="${th * 1.12}" rx="2" fill="${C.half}"/>` : `<circle cx="${x}" cy="${ly}" r="5" fill="${C.dot}"/>`;
    }
    g += T('', sx(h0), lby, fmt(h0, V.F), fl, C.ink) + T('', sx(h0 + 60), lby, fmt(h0 + 60, V.F), fl, C.ink) + '</g>';
    if (V.arc) {
      const a = V.to ? h0 + 60 : h0, b = V.m, x1 = sx(a), x2 = sx(b), mx = (x1 + x2) / 2, ey = ly - 8, room = ey - bx.y - fa * 1.1 - 6;
      const hgt = Math.max(8, Math.min(clamp(Math.abs(x2 - x1) * 0.4, 30, 110), room)), cyy = ey - 2 * hgt;
      const lab = `${Math.abs(b - a)} min`;
      g += `<g data-id="arc" pointer-events="none"><path d="M${x1} ${ey} Q ${mx} ${cyy} ${x2} ${ey}" fill="none" stroke="${C.bl}" stroke-width="${wordsOn ? AW : Math.min(AW, 9)}" stroke-linecap="round"/>${T('', mx, ey - hgt - fa * 0.85, lab, fa, C.bl)}</g>`;
    }
    g += `<circle data-id="dot" cx="${sx(V.m)}" cy="${ly}" r="${wordsOn ? 18 : clamp(th * 0.7, 11, 18)}" fill="${C.bl}" stroke="#fff" stroke-width="4" pointer-events="none"/>`;
    if (V.words && wordsOn) g += T('words', (lx0 + lx1) / 2, ly + 120, V.words, tw(V.words, 40) > lx1 - lx0 + 60 ? 32 : 40, C.bl);
    return { g };
  }
  // the words under the picture, in one or two lines
  function noteT(n0, cx, y, maxW, fs0) {
    if (!n0 || !n0.t) return '';
    const n = { t: dd(n0.t), c: n0.c };
    const col = n.c === 'b' ? C.bl : C.mut, w = n.c === 'b' ? 800 : 600;
    let fs = fs0; while (fs > 24 && tw(n.t, fs) > maxW * 1.9) fs -= 2;
    if (tw(n.t, fs) <= maxW) return T('note', cx, y, n.t, fs, col, { w });
    const ws = n.t.split(' '); let best = null;
    for (let i = 1; i < ws.length; i++) { const l1 = ws.slice(0, i).join(' '), l2 = ws.slice(i).join(' '), m = Math.max(tw(l1, fs), tw(l2, fs)); if (!best || m < best[2]) best = [l1, l2, m]; }
    return `<g data-id="note">${T('', cx, y - fs * 0.62, best[0], fs, col, { w })}${T('', cx, y + fs * 0.62, best[1], fs, col, { w })}</g>`;
  }
  function picture(V, H, hits, card) {
    const nt = V.note && H >= 330 ? V.note : null, two = nt && tw(nt.t, 36) > DW - 80, bot = (nt ? (two ? 104 : 66) : 10) + (card ? card.h : 0);
    const bx = { x: 18, y: 12, w: DW - 36, h: H - 12 - bot };
    const r = V.look === 'E' ? readG(V, bx) : lineG(V, bx, hits);
    const ny = H - (card ? card.h : 0) - (two ? 56 : 36);
    return `<rect class="tl-mat" x="6" y="4" width="${DW - 12}" height="${H - 8}" rx="18"/>` + r.g + noteT(nt, DW / 2, ny, DW - 80, 36) + (card ? card.g : '');
  }
  const ariaOf = V => V.look === 'E' ? `A clock at ${V.digits || ''}` : `A time line from ${fmt(V.t0, V.F)} to ${fmt(V.t1, V.F)}`;
  function renderDemo(V, H) { return `<svg viewBox="0 0 ${DW} ${H}" xmlns="${NS}" role="img" aria-label="${esc(ariaOf(V))}">${picture(V, H, false, null)}</svg>`; }

  /* ---------------- animation: each new jump plays its hop (the arc draws itself, a ball rides it, the head and the label
     pop in on landing); other new or changed parts fade in, the words last. sig: { data-id: outerHTML } of the picture before */
  // a part's look without its place: a part that only moved (the room grew or shrank between steps) does not fade again
  const looks = h => h.replace(/\s(?:x|y|cx|cy|x1|x2|y1|y2|d|transform|width|height|points|r|rx|ry|font-size|stroke-width|viewBox)="[^"]*"/g, '');
  const sigOf = html => { const d = document.createElement('div'); d.innerHTML = html; const o = {}; d.querySelectorAll('[data-id]').forEach(el => { o[el.dataset.id] = looks(el.outerHTML); }); return o; };
  function animate(ctx, sig) {
    const svg = ctx.svg && ctx.svg(); if (!svg || RMQ() || !Element.prototype.animate) return null;
    const an = [], go = (el, kf, o) => { try { an.push(el.animate(kf, Object.assign({ duration: 420, easing: 'cubic-bezier(.3,.7,.25,1)', fill: 'backwards' }, o))); } catch (e) { /* no animation */ } };
    const fresh = [...svg.querySelectorAll('g.tl-hop')].filter(g => sig[g.dataset.id] == null);
    const HOP = window.AwsajHop, MS = 900, BO = 650, GAP = 220;
    let hp = null;
    if (HOP && fresh.length) {
      hp = HOP.play(svg, fresh.map(g => ({ path: g.querySelector('.tl-arc'), head: g.querySelector('.tl-head'), show: g.querySelector('.tl-lab'), color: C.ball, r: 15 })),
        { ms: MS, bounce: BO, gap: GAP, onLand: i => { const lb = fresh[i] && fresh[i].querySelector('.tl-lab'); if (lb) go(lb, [{ transform: 'scale(.55)', opacity: 0 }, { transform: 'scale(1.15)', opacity: 1, offset: 0.6 }, { transform: 'scale(1)', opacity: 1 }], { duration: 340, fill: 'none' }); } });
    }
    const tHop = fresh.length ? fresh.length * (MS + BO + GAP) : 0, late = /^(note|words|arc|dot)$/;
    svg.querySelectorAll('[data-id]').forEach(el => {
      const id = el.dataset.id; if (el.closest('g.tl-hop') || id === 'marks' || id === 'trk' || sig[id] === looks(el.outerHTML)) return;
      const was = sig[id] != null;
      go(el, [{ opacity: was ? 0.3 : 0, transform: was ? 'none' : 'translate(0px,10px)' }, { opacity: 1, transform: 'none' }], { delay: late.test(id) ? Math.max(200, tHop) : /^pin|^ck|^oc/.test(id) && was ? tHop * 0.8 : 80, duration: 450 });
    });
    return { stop: () => { if (hp) try { hp.stop(); } catch (e) { /* */ } an.forEach(x => { try { x.finish(); } catch (e) { /* */ } }); } };
  }

  /* ---------------- the plans (Show me) */
  const Yy = x => `<span class="dm-y">${esc(x)}</span>`, Aa = x => `<span class="dm-a">${esc(x)}</span>`;
  const Jsp = (c, x) => `<span class="${c === 'g' ? 'dm-g' : c === 'b' ? 'dm-fb' : 'dm-o'}">${esc(x)}</span>`;
  // the line's range: a little before the first time and after the last, on 5-minute marks
  function range(lo, hi) { const D = hi - lo, pad = D <= 60 ? 8 : Math.min(40, Math.round(D * 0.1)); return [Math.floor((lo - pad) / 5) * 5, Math.ceil((hi + pad) / 5) * 5]; }
  function base(R0, s, opt = {}) {
    const M = R0.M, F = M.F, [t0, t1] = range(M.a, M.b), ap = F.ap;
    const pinA = { id: 'a', m: M.a, lab: fmt(M.a, F, ap), col: C.oe, show: 'y' }, pinB = { id: 'b', m: M.b, lab: fmt(M.b, F, ap), col: C.ge, show: 'y' };
    const V = { look: 'L', t0, t1, F, ticks: s.ticks, pins: [pinA, pinB], hops: [], pinFs: ap ? 28 : FSC };
    if (s.clock) V.clocks = [{ m: M.a }, { m: M.b }];
    if (opt.tt) V.tt = opt.tt;
    return V;
  }
  const cp = (V, o) => Object.assign(JSON.parse(JSON.stringify(V)), o || {});
  const pinsWith = (V, k, o) => V.pins.map(p => p.id === k ? Object.assign({}, p, o) : p);
  // a timetable problem: a chip with the two times ("Bus B  07:50  09:05")
  function ttOf(text, M) {
    if (!/(?:timetable|schedule)|\bbus\b|\btrain\b|\bmetro\b/i.test(text)) return null;
    const m = text.match(/\b(Bus|Train)\s+([A-Z0-9]\b)?/); const name = m ? (m[1] + (m[2] ? ' ' + m[2] : '')) : /train|metro/i.test(text) ? 'Train' : 'Bus';
    return { name, a: fmt(M.a, M.F), b: fmt(M.b, M.F) };
  }
  // the jumps in groups: the whole hours that follow each other are one step
  const groupsOf = J => { const out = []; J.forEach(j => { const p = out[out.length - 1]; if (j.k === 'h' && p && p[0].k === 'h') p.push(j); else out.push([j]); }); return out; };
  // A / C: how long
  function planLong(R0, s) {
    const M = R0.M, F = M.F, mins = !!R0.mins, mode = M.D >= 60 && M.b % 60 >= M.a % 60 && !(mins && M.a % 60 === 0) ? 'mins' : 'clock';
    const J = segs(M.a, M.b, mode), V = base(R0, s, { tt: ttOf(R0.text, M) }), st = [], fa = fmt(M.a, F, F.ap), fb = fmt(M.b, F, F.ap);
    const lab = j => j.k === 'h' && mins ? `${j.d} min` : jumpS(j.d);
    const hop = j => ({ id: j.id, x1: j.x1, x2: j.x2, c: j.c, lab: lab(j) });
    const tot = durL(M.D, mins), totS = durS(M.D, mins);
    // the jumps added: "35 + 10", "60 + 20", "10 min + 1 hour + 5 min"
    const G = groupsOf(J), gsum = gp => gp.reduce((a, j) => a + j.d, 0);
    const parts = mins || J.every(j => j.k === 's') ? J.map(j => String(j.d)).join(' + ') : G.map(gp => gp[0].k === 'h' ? plural(gsum(gp) / 60, 'hour') : `${gsum(gp)} min`).join(' + ');
    const allH = J.every(j => j.k === 'h'), mFirst = mode === 'mins' && !allH;
    V.note = { t: 'Start at the orange dot. Jump to the end.', c: 'm' };
    st.push({ say: `Start at ${Yy(fa)}. End at ${Yy(fb)}.`, D: cp(V) });
    const ocW = mode === 'clock' && J[0].k === 's' && J.length > 1;
    const why = J.length === 1 ? (J[0].k === 'h' && M.D === 60 ? 'The long hand goes all the way around once: 1 hour is 60 minutes.' : 'Count on from the start time to the end time.')
      : allH ? 'Each hour is 60 minutes. Add the hours.' : mFirst ? 'Jump the minutes first, then the whole hours.' : 'Jump to the o\'clock first, then add the jumps.';
    const echo = J.length === 1 ? (J[0].k === 'h' && M.D === 60 ? '1 hour is 60 minutes.' : 'Count on from the start to the end.') : allH ? '1 hour is 60 minutes.' : mFirst ? 'Jump the minutes, then the hours.' : J.some(j => j.k === 'h') && J.filter(j => j.k === 's').length === 2 ? 'Small jump, hour jump, small jump.' : 'Jump to the next o\'clock, then on.';
    const shown = [];
    G.forEach((gp, gi) => {
      gp.forEach(j => shown.push(hop(j)));
      const j0 = gp[0], jl = gp[gp.length - 1], last = gi === G.length - 1, from = fmt(j0.x1, F), to = fmt(jl.x2, F), d = gp.reduce((a, j) => a + j.d, 0);
      let say;
      if (j0.k === 'h') say = J.length === 1 ? `Jump ${plural(d / 60, 'hour')}: ${from} to ${to} is ${Aa(plural(d, 'minute'))}.` : `${mFirst ? 'Then jump' : 'Jump'} ${plural(d / 60, 'hour')} to ${to}${mins && !last ? ': ' + Jsp('b', plural(d, 'minute')) : ''}.`;
      else if (gi === 0 && ocW) say = `Jump to ${to} first: ${Jsp(j0.c, plural(d, 'minute'))}.`;
      else if (J.length === 1) say = `${from} to ${to} is ${Aa(tot)}.`;
      else if (gi === 0) say = `Jump ${Jsp(j0.c, plural(d, 'minute'))} to ${to}.`;
      else say = `Then ${Jsp(j0.c, G[gi - 1][0].k === 'h' ? plural(d, 'minute') : d + ' more')} to ${to}.`;
      const V1 = cp(V, { hops: shown.slice(), note: { t: gi === 0 && ocW ? 'Jump to the next o\'clock first.' : gi === 0 && mFirst ? 'Jump the minutes first.' : 'Then jump on.', c: 'm' } });
      if (last) {
        if (J.length > 1) say += J.length === 2 || mins || J.every(j => j.k === 's') ? ` ${parts} = ${Aa(tot)}.` : ` Total: ${Aa(tot)}.`;
        V1.note = { t: J.length > 1 ? `${parts} = ${tot}` : `${fa} to ${fb} is ${tot}`, c: 'b' };
        say += TK.EQ.end(why, echo);
      }
      st.push({ say, D: V1 });
    });
    return {
      kind: 'long', look: J.some(j => j.k === 'h') && J.length > 1 ? 'C' : 'A', steps: st, J,
      eq: done => `${TK.EQ.g(fa)}<span class="eq-op">to</span>${TK.EQ.g(fb)}${TK.EQ.op('=')}${TK.EQ.a(totS, done)}`,
      tr: { dir: 1, land: J[0].x2, end: M.b, multi: J.length > 1, pick: 'total', ans: M.D, choices: durChoices(M, J, mins), lab: x => durS(x, mins) },
    };
  }
  function durChoices(M, J, mins) {
    const F = M.F, hm = m => { const t = fmt(m, F), p = t.split(':'); return +p[0] * 100 + +p[1].slice(0, 2); };
    const out = [M.D];
    const w1 = hm(M.b) - hm(M.a);                     // an hour as 100 minutes (410 − 325 = 85)
    if (w1 > 0 && w1 !== M.D) out.push(w1);
    if (J.length > 1 && !out.includes(J[0].d)) out.push(J[0].d);
    [M.D + 10, M.D - 10, M.D + 60, M.D + 5].forEach(x => { if (out.length < 3 && x > 0 && !out.includes(x)) out.push(x); });
    return out.slice(0, 3).sort((p, q) => p - q);
  }
  // the end time as the problem asks for it
  function endStr(R0, m) { const F = R0.M.F; return R0.ask24 ? f24(m) : R0.ask12 ? fmt(m, { h24: false }, true) : R0.oc ? `${(Math.floor((m % 720) / 60) % 12) || 12} o'clock` : fmt(m, F, F.ap); }
  // after 12 noon (or midnight): a.m. / p.m.
  function noonNote(R0, m) {
    const M = R0.M, F = M.F;
    if (F.h24 && !R0.ask12) return '';
    const crossN = (M.a % 1440) < 720 && (m % 1440) >= 720 && (m % 1440) < 1440 && M.b - M.a < 720, crossM = M.a < 1440 && m >= 1440;
    if (F.ap) return crossM ? 'After 12 midnight it is a.m.' : crossN ? 'After 12 noon it is p.m.' : '';
    if (F.day === 720) return M.a < 720 && m >= 720 ? 'After 12 noon it is p.m.' : '';
    return crossN ? 'After 12 noon it is p.m.' : '';
  }
  // B: end time (+), D: start time (count back)
  function planEnd(R0, s) {
    const M = R0.M, F = M.F, mode = R0.gh || M.a % 60 === 0 ? 'mins' : 'clock';
    const J = segs(M.a, M.b, mode), V = base(R0, s), st = [], fa = R0.oc ? endStr(R0, M.a) : fmt(M.a, F, F.ap), ans = endStr(R0, M.b), gdS = durS(R0.gd), fbA = fmt(M.b, F, F.ap);
    V.pins = pinsWith(V, 'b', { show: 'n' }); if (V.clocks) V.clocks[1] = { m: M.b, q: true };
    V.note = { t: `Start at ${fa}. Add ${durL(R0.gd)}.`, c: 'm' };
    st.push({ say: `Start at ${Yy(fa)}. Add ${Yy(durL(R0.gd))}.`, D: cp(V) });
    const hop = j => ({ id: j.id, x1: j.x1, x2: j.x2, c: j.c, lab: '+' + jumpS(j.d) });
    const G = groupsOf(J), shown = [], nn = noonNote(R0, M.b), allH = J.every(j => j.k === 'h');
    G.forEach((gp, gi) => {
      gp.forEach(j => shown.push(hop(j)));
      const j0 = gp[0], jl = gp[gp.length - 1], d = gp.reduce((a, j) => a + j.d, 0), last = gi === G.length - 1;
      const from = fmt(j0.x1, F), to = fmt(jl.x2, F), toT = last && ans === to ? Aa(to) : esc(to);
      const V1 = cp(V, { hops: shown.slice(), note: { t: gi === 0 && !last ? jl.x2 % 60 === 0 && j0.k === 's' ? 'Make the hour first.' : 'Add the minutes first.' : 'Then add the rest.', c: 'm' } });
      let say = j0.k === 'h' ? `Add ${Jsp('b', plural(d / 60, 'hour'))}: ${from} + ${plural(d / 60, 'hour')} = ${toT}.`
        : `${from} + ${Jsp(j0.c, String(d))} = ${toT}.${gi === 0 && jl.x2 % 60 === 0 && !last ? ' That makes the hour.' : ''}`;
      if (last) {
        V1.pins = pinsWith(V1, 'b', { show: 'y', ans: true, lab: fbA }); if (V1.clocks) V1.clocks[1] = { m: M.b };
        if (nn) say += ' ' + nn;
        const dot = /\.$/.test(ans) && !R0.ask24 ? '' : '.';
        if (ans !== to) say += ans.indexOf(to + ' ') === 0 ? ` So it is ${Aa(ans)}${dot}` : ` ${R0.oc ? to : fbA} is ${Aa(ans)}${R0.ask24 ? ' on the 24-hour clock' : ''}${dot}`;
        const apA = /[ap]\.m\.$/.test(ans) ? ans : `${ans}${F.h24 ? '' : /midnight/.test(nn) ? ' a.m.' : ' p.m.'}`;
        V1.note = { t: R0.ask24 || (ans !== fbA && ans.indexOf(fbA) !== 0 && !nn) ? `${fbA} = ${ans}` : nn ? `${apA} (after ${/midnight/.test(nn) ? 'midnight' : 'noon'})` : `${fa} + ${gdS} = ${ans}`, c: 'b' };
        if (R0.oc) V1.note.t = `${fa} + ${gdS} = ${ans}`;
        const why = J.length === 1 ? `Count on ${durL(R0.gd)} from the start time.` : mode === 'mins' && !allH ? 'Add the minutes first, then the hours.' : 'Make the hour, then add the rest.';
        say += TK.EQ.end(why, J.length === 1 ? 'Start time, count on, end time.' : mode === 'mins' && !allH ? 'Add the minutes, then the hours.' : 'Make the hour, then add the rest.');
      }
      st.push({ say, D: V1 });
    });
    return {
      kind: 'end', look: 'B', steps: st, J,
      eq: done => `${TK.EQ.g(fa)}${TK.EQ.op('+')}${TK.EQ.g(gdS)}${TK.EQ.op('=')}${TK.EQ.a(ans, done)}`,
      tr: { dir: 1, land: J[0].x2, end: M.b, multi: J.length > 1, pick: 'time', ans: M.b, choices: timeChoices(M.b, M.a), lab: x => endStr(R0, x) },
    };
  }
  function timeChoices(m, other) { const out = [m]; [m - 60, m + 10, m - 10, m + 60].forEach(x => { if (out.length < 3 && x !== other && !out.includes(x) && x >= 0) out.push(x); }); return out.sort((p, q) => p - q); }
  function planStart(R0, s) {
    const M = R0.M, F = M.F, J = segsBack(M.a, M.b), V = base(R0, s), st = [], fb = fmt(M.b, F, F.ap), ans = fmt(M.a, F, F.ap), gdS = durS(R0.gd);
    V.pins = pinsWith(V, 'a', { show: 'n' }); if (V.clocks) V.clocks[0] = { m: M.a, q: true };
    V.note = { t: `End at ${fb}. Count back ${durL(R0.gd)}.`, c: 'm' };
    st.push({ say: `End at ${Yy(fb)}. Count back ${Yy(durL(R0.gd))}.`, D: cp(V) });
    const hop = j => ({ id: j.id, x1: j.x1, x2: j.x2, c: j.c, lab: '−' + jumpS(j.d) });
    const G = groupsOf(J), shown = [], path = [fb];
    G.forEach((gp, gi) => {
      gp.forEach(j => shown.push(hop(j)));
      const j0 = gp[0], jl = gp[gp.length - 1], d = gp.reduce((a, j) => a + j.d, 0), last = gi === G.length - 1, to = fmt(jl.x2, F, F.ap && last);
      path.push(to);
      const V1 = cp(V, { hops: shown.slice(), note: { t: 'Count back to the o\'clock first.', c: 'm' } });
      const toT = last ? Aa(to) : esc(to);
      let say = j0.k === 'h' ? `Jump back ${Jsp('b', jumpS(d))} to ${toT}.` : gi === 0 ? `Jump back ${Jsp(j0.c, plural(d, 'minute'))} to ${toT}.` : `Then ${Jsp(j0.c, d + ' more')} back to ${toT}.`;
      if (last) {
        V1.pins = pinsWith(V1, 'a', { show: 'y', ans: true }); if (V1.clocks) V1.clocks[0] = { m: M.a };
        V1.note = { t: `Count back: ${path.join(' → ')}`, c: 'b' };
        say += TK.EQ.end(`The end time take away ${durL(R0.gd)} is the start time. Count back from the end.`, 'Start time: count back.');
      }
      st.push({ say, D: V1 });
    });
    return {
      kind: 'start', look: 'D', steps: st, J,
      eq: done => `${TK.EQ.a(ans, done)}${TK.EQ.op('+')}${TK.EQ.g(gdS)}${TK.EQ.op('=')}${TK.EQ.g(fb)}`,
      tr: { dir: -1, land: J[0].x2, end: M.a, multi: J.length > 1, pick: 'time', ans: M.a, choices: timeChoices(M.a, M.b), lab: x => fmt(x, F, F.ap) },
    };
  }
  // E: reading a clock
  function planRead(R0) {
    const m = R0.m, mm = m % 60, on = mm === 0 ? 12 : mm / 5, F = { h24: false };
    const V = { look: 'E', m, F, to: R0.to, arc: false, words: '', digits: R0.digits, note: { t: 'Look at the long hand.', c: 'm' } };
    const st = [{ say: `Look at the long hand. It points to ${on}.`, D: V }];
    let say, why, echo;
    if (mm === 0) { say = `The long hand is on 12. The short hand is on ${R0.hr}. It is ${Aa(R0.ans)}.`; why = 'The long hand on 12 means o\'clock.'; echo = 'Long hand on 12: o\'clock.'; }
    else if (mm === 30) { say = `The long hand is on 6: half way around. 30 minutes after ${R0.hr} is ${Aa(R0.ans)}.`; why = 'Half way around the clock is 30 minutes: half past.'; echo = 'Half way around is half past.'; }
    else if (mm === 15) { say = `The long hand is on 3: a quarter of the way around. 15 minutes after ${R0.hr} is ${Aa(R0.ans)}.`; why = 'A quarter of the way around is 15 minutes: quarter past.'; echo = 'A quarter round is quarter past.'; }
    else if (R0.to) { say = `The long hand is on ${on}. ${60 - mm} minutes before ${R0.hr} is ${Aa(R0.ans)}.`; why = `${60 - mm} minutes before the hour is "${60 - mm === 15 ? 'quarter' : (60 - mm) + ' minutes'} to".`; echo = '“To” counts back to the next hour.'; }
    else { say = `The long hand is on ${on}. Count in 5s: ${Array.from({ length: on }, (_, i) => (i + 1) * 5).join(', ')}. ${mm} minutes past ${R0.hr} is ${Aa(R0.ans)}.`; why = 'The long hand counts the minutes in 5s from 12.'; echo = 'Count in 5s from 12.'; }
    const V1 = Object.assign({}, V, { arc: true, words: R0.words === R0.ans ? R0.words : `${R0.words} = ${R0.digits}`, note: null });
    st.push({ say: say + TK.EQ.end(why, echo), D: V1 });
    const wrongH = (R0.hr % 12) + 1, alt = mm === 30 ? `${R0.hr} o'clock` : mm === 0 ? `half past ${R0.hr}` : R0.to ? R0.words.replace(/to \d+$/, '') + `past ${R0.hr}` : R0.words.replace(/past \d+$/, '') + `to ${R0.hr}`;
    const isD = R0.ans === R0.digits, ch = isD ? [R0.digits, fmt(m + 60, F), fmt(Math.floor(m / 60) * 60 + (mm ? 60 - mm : 30), F)] : [R0.ans, R0.ans.replace(/\d+$/, String(wrongH)), alt];
    return {
      kind: 'read', look: 'E', steps: st,
      eq: done => TK.EQ.a(R0.ans, done),
      tr: { pick: 'read', ans: R0.ans, choices: [...new Set(ch)].slice(0, 3).sort(), lab: x => x },
    };
  }
  function planOf(s, P) {
    const R0 = readProb(s, P); if (!R0) return null;
    const p = R0.kind === 'long' ? planLong(R0, s) : R0.kind === 'end' ? planEnd(R0, s) : R0.kind === 'start' ? planStart(R0, s) : planRead(R0);
    p.R = R0; return p;
  }
  const frameSteps = list => list.map((x, i) => {
    const j = JSON.stringify(x.D), prev = i ? list[i - 1].D : null;
    return { say: dd(x.say), run: S => { S.dm = JSON.parse(j); }, anim: prev ? ctx => { const H = ctx._dmH || 500; ctx._tlRe = { until: performance.now() + 1500, key: j, sig: sigOf(renderDemo(prev, H)) }; return animate(ctx, ctx._tlRe.sig); } : null };
  });
/*DM*/
  /* ---------------- Show me for the other time problems (22 Dec): who is first, is it later, a claim about how long, every 25
     minutes. D: a, b (the line, in minutes), tick, pts [{ m, t, n (a name over it), c }], hops [{ a, b, t, c }], foot. */
  const SM = window.AwsajSM, dq = () => window.AwsajDataQ;
  function plan2(I) {
    if (!I) return null; const { y, o, g, a } = SM, E = TK.EQ, Q = I.low, near = SM.lower(I.exact ? I.answer : [I.answer].concat(I.how).join(' ; ')), nums = TK.numsIn(near), op = t => `<span class="eq-op">${t}</span>`, out = (kind, L, eq) => ({ kind, eq, L }), foot = t => ({ t, c: 'a' }), tm = t => { const [h, m] = t.split(':').map(Number); return h * 60 + m; }, tf = (near.match(/(?:^|circle |: )(true|false)\b/) || [])[1], W = tf && tf[0].toUpperCase() + tf.slice(1); let m;
    const two = [...I.text.matchAll(/([A-Z][a-z]+) (wakes up|goes to bed) at (half past )?(\d+)(?: o.clock)?/g)];
    if (two.length === 2 && /first\?/.test(Q)) { const T = two.map(z => ({ n: z[1], m: +z[4] * 60 + (z[3] ? 30 : 0), t: z[3] ? 'half past ' + z[4] : z[4] + " o'clock" })), f = T[0].m < T[1].m ? T[0] : T[1], v = two[0][2]; if (T[0].m === T[1].m || !near.includes(f.n.toLowerCase())) return null; const near2 = Math.abs(T[0].m - T[1].m) < 60, pad = near2 ? 15 : 60, lo = f.m - pad, hi = Math.max(T[0].m, T[1].m) + pad, D = (k, X) => Object.assign({ a: lo, b: hi, tick: near2 ? 30 : 60, pts: T.slice(0, k).map((z, i) => ({ m: z.m, t: z.t, n: z.n, c: X && z === f ? 'a' : i ? 'g' : 'o' })) }, X); return out('first', [{ say: `${T[0].n} ${v} at ${o(T[0].t)}.`, D: D(1) }, { say: `${T[1].n} ${v} at ${g(T[1].t)}.`, D: D(2) }, { say: `The time on the left comes first. ${a(f.n)} ${v} first.` + SM.end(`${T[0] === f ? T[0].t : T[1].t} is before ${T[0] === f ? T[1].t : T[0].t}.`, `<b>${f.n}</b> is first.`), D: D(2, { foot: foot(f.n + ' is first') }) }], d => `${op('First =')}${E.a(f.n, d)}`); }
    if ((m = Q.match(/"(\d+:\d\d) p\.m\. is (later|earlier) than (\d+:\d\d) p\.m\."/)) && W) { const f = t => { const v = tm(t); return v >= 720 ? v : v + 720; }, A = f(m[1]), B = f(m[3]), ok = m[2] === 'later' ? A > B : A < B; if (ok !== (W === 'True')) return null; const lo = 720, hi = Math.ceil(Math.max(A, B) / 60) * 60 + 60, D = (k, X) => Object.assign({ a: lo, b: hi, tick: 60, noon: 1, pts: [{ m: A, t: m[1], c: 'o' }, { m: B, t: m[3], c: 'g' }].slice(0, k) }, X), e = A < B ? m[1] : m[3], l = A < B ? m[3] : m[1]; return out('later', [{ say: `Both times are p.m. The p.m. times start at ${y('12 noon')}.`, D: D(0) }, { say: `${o(m[1] + ' p.m.')} is ${A - 720} minutes after noon.`, D: D(1) }, { say: `${g(m[3] + ' p.m.')} is ${Math.floor((B - 720) / 60)} hours after noon.`, D: D(2) }, { say: `${m[1]} comes ${A < B ? 'before' : 'after'} ${m[3]}. ${a(W)}.` + SM.end('After 12 noon, the next hours are 1, 2, 3 and 4.', `${e} p.m. is <b>${'earlier'}</b> than ${l} p.m.`), D: D(2, { foot: foot(W) }) }], d => `${op('Is it true?')}${E.a(W, d)}`); }
    if ((m = Q.match(/"(\d\d:\d\d) to (\d\d:\d\d) is (\d+) minutes/)) && W) { const A = tm(m[1]), B = tm(m[2]), c = +m[3], h = Math.ceil(A / 60) * 60, d = B - A; if ((d === c) !== (W === 'True') || !(h > A && h < B)) return null; const f = t => `${String(Math.floor(t / 60)).padStart(2, '0')}:${String(t % 60).padStart(2, '0')}`, D = (k, X) => Object.assign({ a: A - 10, b: B + 10, tick: 10, pts: [{ m: A, t: m[1], c: 'y' }, { m: B, t: m[2], c: 'y' }].concat(k ? [{ m: h, t: f(h), c: 'n' }] : []), hops: [{ a: A, b: h, t: `${h - A} min`, c: 'o' }, { a: h, b: B, t: `${B - h} min`, c: 'g' }].slice(0, k) }, X); return out('claim', [{ say: `Start at ${y(m[1])}. End at ${y(m[2])}.`, D: D(0) }, { say: `Jump to ${f(h)}: ${o(h - A + ' minutes')}.`, D: D(1) }, { say: `Then to ${m[2]}: ${g(B - h + ' minutes')}.`, D: D(2) }, { say: `${h - A} + ${B - h} = ${d} minutes${d === c ? '' : `, not ${c}`}. ${a(W)}.` + SM.end('An hour has 60 minutes, not 100.', `It is <b>${d} minutes</b>.`), D: D(2, { foot: foot(`${h - A} + ${B - h} = ${d} minutes: ${W}`) }) }], d1 => `${op('Is it true?')}${E.a(W, d1)}`); }
    if ((m = Q.match(/leaves every (\d+) minutes\. the first \w+ is at (\d\d:\d\d)\. write the times of the next (\d)/))) { const st = +m[1], A = tm(m[2]), n = +m[3], f = t => `${String(Math.floor(t / 60)).padStart(2, '0')}:${String(t % 60).padStart(2, '0')}`, T = Array.from({ length: n + 1 }, (_, i) => A + i * st); if (n > 4 || !T.slice(1).every(t => near.includes(f(t)))) return null; const D = (k, X) => Object.assign({ a: A - 10, b: T[n] + 10, tick: 5, pts: T.slice(0, k + 1).map((t, i) => ({ m: t, t: f(t), c: i ? 'a' : 'y' })), hops: T.slice(0, k).map((t, i) => ({ a: t, b: t + st, t: `+${st} min`, c: i % 2 ? 'g' : 'o' })) }, X), L = [{ say: `The first bus is at ${y(m[2])}. Add ${o(st + ' minutes')} each time.`, D: D(0) }]; for (let i = 1; i <= n; i++) { const p = T[i - 1], h = Math.ceil(p / 60) * 60; L.push({ say: `${f(p)} + ${st} minutes = ${a(f(T[i]))}.` + (h > p && h < T[i] ? ` (${h - p} minutes to ${f(h)}, then ${T[i] - h} more.)` : '') + (i === n ? SM.end(`Each time is ${st} minutes after the last one.`, `The times are <b>${T.slice(1).map(f).join(', ')}</b>.`) : ''), D: D(i, i === n ? { foot: foot(T.slice(1).map(f).join(', ')) } : null) }); } return out('every', L, d => `${op('Next buses:')}${E.a(T.slice(1).map(f).join(', '), d)}`); }
    return null;
  }
  /* Timetables: the stops of one bus or train on the line. When does it get there, the next one, the latest one, how long it takes; also a day of lessons and 15:40 = 3:40 p.m. */
  function planT(I) {
    if (!I || !I.text) return null; const { y, o, g, a } = SM, E = TK.EQ, T0 = I.text.replace(/^.{0,60}?★+\s*/, ''), op = t => `<span class="eq-op">${t}</span>`, tm = t => { const [h, m] = t.split(':').map(Number); return h * 60 + m; }, f = t => `${String(Math.floor(t / 60)).padStart(2, '0')}:${String(t % 60).padStart(2, '0')}`, foot = t => ({ t, c: 'a' }), A = [I.answer].concat(I.how).join(' ; '), has = t => !I.exact || A.includes(f(t)), pl = n => /^(Al |Palm|Souq R|School|City)/.test(n) ? n : 'the ' + n.toLowerCase(), out = (kind, L, eq) => ({ kind, eq, L }), dur = d => d < 60 ? `${d} minutes` : `${Math.floor(d / 60)} hour${d >= 120 ? 's' : ''}${d % 60 ? ` ${d % 60} minutes` : ''}`; let m;
    if ((m = T0.match(/^(1[3-9]|2[0-3]):(\d\d) = p\.m\./))) { const h = +m[1], n = +m[2], t = `${h - 12}:${m[2]}`; if (!A.includes(t)) return null; const D = (k, X) => Object.assign({ a: 700, b: h * 60 + 70, tick: 60, noon: 1, pts: k > 1 ? [{ m: h * 60 + n, t: k > 2 ? t : m[0].slice(0, 5), c: k > 2 ? 'a' : 'y' }] : [], hops: k ? [{ a: 720, b: h * 60, t: `${h - 12} hours`, c: 'o' }] : [] }, X); return out('pm', [{ say: `After ${y('12 noon')} the p.m. hours start again at 1.`, D: D(0) }, { say: `${h} − 12 = ${o(h - 12)}. Hour ${h} is ${h - 12} hours after noon.`, D: D(1) }, { say: `The minutes stay the same: ${g(m[2])}.`, D: D(2) }, { say: `${m[0].slice(0, 5)} is ${a(t + ' p.m.')}` + SM.end('Take away 12 from the hour.', `${h}:${m[2]} is <b>${t} p.m.</b>`), D: D(3, { foot: foot(`${h}:${m[2]} = ${t} p.m.`) }) }], d => `${op(m[0].slice(0, 5) + ' =')}${E.a(t + ' p.m.', d)}`); }
    if ((m = T0.match(/what starts at (\d\d:\d\d)\? TimeLesson((?:\d\d:\d\d[A-Z][a-z]+)+)/i))) { const L = [...m[2].matchAll(/(\d\d:\d\d)([A-Z][a-z]+)/g)].map(z => ({ m: tm(z[1]), t: z[1], n: z[2] })), w = L.find(z => z.t === m[1]); if (!w || L.length > 5) return null; const D = (k, X) => Object.assign({ alt: 1, a: L[0].m - 15, b: L[L.length - 1].m + 15, tick: 10, pts: L.slice(0, k).map(z => Object.assign({}, z, { c: X && z === w ? 'a' : 'o' })) }, X), i = L.indexOf(w); return out('starts', [{ say: `The day starts at ${o(L[0].t)} with ${L[0].n}.`, D: D(1) }, { say: `Put the other lessons on the line: ${o(L.slice(1).map(z => z.t).join(', '))}.`, D: D(9) }, { say: `Find ${y(m[1])}. It is ${a(w.n)}.` + SM.end(`${L[i - 1] ? L[i - 1].n + ' is before it.' : 'It is the first one.'}`, `<b>${w.n}</b> starts at ${m[1]}.`), D: D(9, { foot: foot(`${m[1]}: ${w.n}`) }) }], d => `${op(m[1] + ' =')}${E.a(w.n, d)}`); }
    /* the timetable: rows of a place and its times (– : it does not stop there) */
    const R = [...T0.matchAll(/([A-Z][A-Za-z]*(?: [A-Za-z]+)*?)((?:\d\d:\d\d|[–—-]){2,4})(?=[A-Z ]|$)/g)].map(z => ({ n: z[1].replace(/^.*(?:Train|Bus) [A-C1-4](?=[A-Z])/, ''), v: z[2].match(/\d\d:\d\d|[–—-]/g).map(x => x.length > 1 ? tm(x) : null) })); if (R.length < 3) return null;
    { const p = T0.lastIndexOf('?') > T0.search(/\d\d:\d\d\d\d:\d\d/) ? '' : T0.slice(0, T0.search(/[A-Z][A-Za-z ]*\d\d:\d\d[\d–]/)); void p; const c = (T0.match(/(?:Train 1Train 2Train 3|Bus ABus BBus C)([A-Z][a-z]+(?: [A-Z][a-z]+)?)\d/) || [])[1]; if (c) R[0].n = c; const w = R[0].n.match(/(Bus station|Al Bahar|Palm Street)$/); if (w) R[0].n = w[1]; }
    const Q = T0.slice(0, T0.indexOf(R[0].n + f(R[0].v[0]))), row = t => { const L = R.filter(r => Q.toLowerCase().includes(r.n.toLowerCase())); return t ? R.find(r => new RegExp(t + '(?: at)?(?: the)? ' + r.n, 'i').test(Q)) : L; }, col = (() => { let z; if ((z = Q.match(/Bus ([A-C])\b/))) return 'ABC'.indexOf(z[1]); if ((z = Q.match(/Train ([1-4])\b/))) return +z[1] - 1; return -1; })(), nmB = i => col >= 0 || /Train 1Train/.test(T0) || /Bus ABus/.test(T0) ? (/Bus A/.test(T0) ? 'Bus ' + 'ABC'[i] : 'Train ' + (i + 1)) : `the ${f(R[0].v[i])} ${/train/.test(Q) ? 'train' : 'bus'}`, up = t => t[0].toUpperCase() + t.slice(1);
    const stops = (i, r1, r2) => { const p = R.indexOf(r1), q = R.indexOf(r2); return R.slice(p, q + 1).filter(r => r.v[i] != null).map(r => ({ m: r.v[i], t: f(r.v[i]), n: r.n })); };
    const line = (S, k, X, lo) => { const P = S.slice(0, k), a0 = lo == null ? S[0].m : lo, sp = S[S.length - 1].m - a0; return Object.assign({ alt: 1, a: a0 - sp * 0.1, b: S[S.length - 1].m + sp * 0.12, tick: 10, pts: P.map((z, i) => Object.assign({}, z, { c: z.c || (X && i === S.length - 1 ? 'a' : i ? 'g' : 'o') })) }, X); };
    const arrive = (i, r1, r2, first) => { const S = stops(i, r1, r2), e = S[S.length - 1]; if (S.length < 2 || S.length > 5 || !has(e.m)) return null; const mid = S.slice(1, -1); return first.concat([{ say: `${up(r1 === R[0] ? nmB(i) : `the ${S[0].t} ${/train/.test(Q) ? 'train' : 'bus'}`)} leaves ${pl(r1.n)} at ${o(S[0].t)}.`, D: line(S, 1) }, mid.length && { say: `Next stop${mid.length > 1 ? 's' : ''}: ${mid.map(z => g(`${z.n} ${z.t}`)).join(', ')}.`, D: line(S, S.length - 1) }, { say: `It gets to ${pl(r2.n)} at ${a(e.t)}.` + SM.end(`We read the times of ${r1 === R[0] ? nmB(i) : 'this train'} only.`, `${r2.n}: <b>${e.t}</b>.`), D: line(S, 9, { foot: foot(`${r2.n}: ${e.t}`) }) }]).filter(Boolean); };
    const eqA = (r, t) => d => `${op(r.n + ' at')}${E.a(t, d)}`;
    // the next one after a time, at one place
    if ((m = Q.match(/(?:is at (?:the )?([A-Z][A-Za-z ]+?) at|It is) (\d\d:\d\d)(?: at the ([A-Z][a-z]+))?/)) && /next bus/i.test(T0)) { const r = R.find(z => z.n.toLowerCase() === String(m[1] || m[3]).toLowerCase()), t = tm(m[2]); if (!r) return null; const i = r.v.findIndex(v => v != null && v >= t); if (i < 0) return null; const n = r.v[i], V = r.v.filter(v => v != null), P = k => ({ alt: 1, a: Math.min(t, ...V) - 12, b: V[V.length - 1] + 12, tick: 10, pts: [{ m: t, t: m[2], n: 'now', c: 'y' }].concat(k ? V.map(v => ({ m: v, t: f(v), n: 'bus', c: k > 1 && v === n ? 'a' : 'o' })) : []).sort((p, q) => p.m - q.m) });
      const to = R.find(z => new RegExp('(?:arrives at|gets to) the ' + z.n, 'i').test(Q)), L = [{ say: `It is ${y(m[2])} at ${pl(r.n)}.`, D: P(0) }, { say: `The buses there are at ${V.map(v => o(f(v))).join(', ')}.`, D: P(1) }]; if (!to) { if (!has(n)) return null; return out('next', L.concat([{ say: `The first time after ${m[2]} is ${a(f(n))}.` + SM.end(i ? `The ${f(r.v[i - 1])} bus has gone.` : 'It is the first bus.', `The next bus is at <b>${f(n)}</b>.`), D: Object.assign(P(2), { foot: foot('Next bus: ' + f(n)) }) }]), d => `${op('Next bus =')}${E.a(f(n), d)}`); }
      const S = stops(i, r, to), e = S[S.length - 1]; if (!has(e.m) || S.length < 2 || S.length > 5 || (/Bus ABus/.test(T0) ? !I.answer.includes(nmB(i)) : !has(n))) return null; return out('next', L.concat([{ say: `The first time after ${m[2]} is ${o(f(n))}. ${/Bus ABus/.test(T0) ? `It is ${a(nmB(i))}.` : 'That is the next bus.'}`, D: P(2) }, { say: `Follow this bus. It gets to ${pl(to.n)} at ${a(e.t)}.` + SM.end('Stay with the same bus.', `${to.n}: <b>${e.t}</b>.`), D: line(S, 9, { foot: foot(`${to.n}: ${e.t}`) }) }]), eqA(to, e.t)); }
    // the latest one to be there by a time
    if ((m = Q.match(/must be at (?:the )?([A-Z][a-z]+) by (\d\d:\d\d)/)) && /latest/.test(T0)) { const r = R.find(z => z.n === m[1]), t = tm(m[2]), from = R.find(z => new RegExp('waits at the ' + z.n).test(Q)) || R[0]; if (!r) return null; const V = r.v, i = V.reduce((p, v, j) => v != null && v <= t ? j : p, -1); if (i < 0) return null; const s1 = from.v[i], e1 = V[i], d = e1 - s1, long = /how long/i.test(T0); if (!has(s1) || !has(e1) || long && !A.includes(d + ' minutes')) return null; const P = k => ({ alt: 1, a: Math.min(...V) - 8, b: Math.max(t, ...V) + 8, tick: 10, pts: V.map((v, j) => ({ m: v, t: f(v), n: /Train 1/.test(T0) ? nmB(j) : 'bus ' + (j + 1), c: k && j === i ? 'a' : 'o' })).concat([{ m: t, t: m[2], n: 'by', c: 'y' }]).sort((p, q) => p.m - q.m) });
      const h = Math.ceil(s1 / 60) * 60, D2 = k => ({ a: s1 - 6, b: e1 + 6, tick: 5, pts: [{ m: s1, t: f(s1), n: long ? null : 'leaves', c: long ? 'y' : 'a' }, { m: e1, t: f(e1), n: long ? null : 'arrives', c: 'y' }].concat(k && h > s1 && h < e1 ? [{ m: h, t: f(h), c: 'n' }] : []), hops: !k ? [] : h > s1 && h < e1 ? [{ a: s1, b: h, t: `${h - s1} min`, c: 'o' }, { a: h, b: e1, t: `${e1 - h} min`, c: 'g' }] : [{ a: s1, b: e1, t: d + ' min', c: 'o' }] });
      const L = [{ say: `${(Q.match(/[A-Z][a-z]+(?= must)/) || ['We'])[0]} must be at ${pl(r.n)} by ${y(m[2])}. The times there are ${V.map(v => o(f(v))).join(', ')}.`, D: P(0) }, { say: `${V[i + 1] ? `${f(V[i + 1])} is too late. ` : ''}The latest good time is ${a(f(e1))}.`, D: P(1) }]; if (!long) return out('latest', L.concat([{ say: `That bus leaves ${pl(from.n)} at ${a(f(s1))}.` + SM.end(`It gets there at ${f(e1)}.`, `Take the <b>${f(s1)}</b> bus.`), D: Object.assign(D2(0), { foot: foot(`Take the ${f(s1)} bus`) }) }]), d2 => `${op('Latest bus =')}${E.a(f(s1), d2)}`);
      return out('latest', L.concat([{ say: `That is ${a(nmB(i))}. It leaves at ${o(f(s1))}.`, D: D2(0) }, { say: `${h > s1 && h < e1 ? `${o(h - s1)} minutes to ${f(h)}, then ${g(e1 - h)} minutes. ` : ''}The trip is ${a(d + ' minutes')}.` + SM.end(h > s1 && h < e1 ? `${h - s1} + ${e1 - h} = ${d}.` : `${f(s1)} to ${f(e1)}.`, `${nmB(i)}: <b>${d} minutes</b>.`), D: Object.assign(D2(1), { foot: foot(`${nmB(i)}: ${d} minutes`) }) }]), d2 => `${op('Train, time:')}${E.a(`${nmB(i)}, ${d} min`, d2)}`); }
    // how long
    const hopsOf = (p, q) => { const H = []; let c = p; if (q - p >= 60) { H.push({ a: c, b: c + 60, t: '1 hour', c: 'o' }); c += 60; } const h = Math.ceil(c / 60) * 60; if (h > c && h < q && q - p < 60) { H.push({ a: c, b: h, t: `${h - c} min`, c: 'o' }); c = h; } if (q > c) H.push({ a: c, b: q, t: `${q - c} min`, c: H.length ? 'g' : 'o' }); return H; }, DL = (p, q, k, X) => { const H = hopsOf(p, q); return Object.assign({ a: p - 6, b: q + 6, tick: 10, pts: [{ m: p, t: f(p), c: 'y' }, { m: q, t: f(q), c: 'y' }].concat(H.slice(0, k).filter(h => h.b < q).map(h => ({ m: h.b, t: f(h.b), c: 'n' }))), hops: H.slice(0, k) }, X); }, sayH = h => `${f(h.a)} to ${f(h.b)} is ${(h.c === 'o' ? o : g)(h.t.replace('min', 'minutes'))}.`;
    const byT = t => R[0].v.indexOf(tm(t));
    if (/how long the trip/.test(Q) && (m = Q.match(/(\d\d:\d\d) train/))) { const i = byT(m[1]), z = Q.match(/from (?:the )?([A-Z][A-Za-z ]+?) to ([A-Z][a-z]+ [A-Z][a-z]+)/), r1 = z && R.find(r => r.n === z[1]), r2 = z && R.find(r => r.n === z[2]) || z && R[R.length - 1]; if (i < 0 || !r1 || r1.v[i] == null || r2.v[i] == null) return null; const p = r1.v[i], q = r2.v[i], d = q - p, H = hopsOf(p, q); if (!A.includes(f(p)) || !A.includes(f(q)) || !(d < 60 ? TK.numsIn(A).includes(d) : A.includes(dur(d)))) return null; return out('long', [{ say: `The ${m[1]} train: ${r1.n} ${y(f(p))}, ${r2.n} ${y(f(q))}.`, D: DL(p, q, 0) }].concat(H.map((h, k) => ({ say: sayH(h), D: DL(p, q, k + 1) })), [{ say: `${H.length > 1 ? H.map(h => h.t.replace(' min', '')).join(' + ').replace('1 hour +', '1 hour and') + (d < 60 ? ' = ' + d : ' minutes') + '. ' : ''}The trip takes ${a(dur(d))}.` + SM.end('We count on from the start to the end.', `It takes <b>${dur(d)}</b>.`), D: DL(p, q, 9, { foot: foot(dur(d)) }) }]), k => `${op(f(p) + ' to ' + f(q) + ' =')}${E.a(dur(d), k)}`); }
    // when does it get there
    { let i = col, r1 = R[0], r2 = null; if (i < 0 && (m = Q.match(/(?:gets on )?the (\d\d:\d\d) (?:bus|train)/i))) { const g1 = R.find(r => /gets on/.test(Q) && new RegExp('is at (?:the )?' + r.n).test(Q)); if (g1) { r1 = g1; i = r1.v.indexOf(tm(m[1])); } else i = byT(m[1]); } r2 = R.find(r => new RegExp('(?:gets to|arrives at|it is at) (?:the )?' + r.n, 'i').test(Q)); if (i < 0 || !r2 || r2 === r1 || R.indexOf(r2) < R.indexOf(r1) || r2.v[i] == null) return null; const L = arrive(i, r1, r2, []); return L && out('arrive', L, eqA(r2, f(r2.v[i]))); }
  }
  function draw2(ctx, D) {
    const { PAL, txt, foot, box } = dq(), W = 620, H = D.alt ? 340 : D.pts.some(p => D.pts.some(z => z !== p && Math.abs(z.m - p.m) / (D.b - D.a) * 560 < 84)) ? 350 : 300, Y0 = D.alt ? 140 : 150, X = m => 30 + (m - D.a) / (D.b - D.a) * 560, col = c => c === 'n' ? '#1d2733' : PAL[c][1]; let g = `<path d="M14 ${Y0}H606" stroke="#1d2733" stroke-width="6" stroke-linecap="round"/>`;
    for (let t = Math.ceil(D.a / D.tick) * D.tick; t <= D.b; t += D.tick) { const hr = t % 60 === 0; g += `<path d="M${X(t).toFixed(1)} ${Y0 - (hr ? 14 : 8)}V${Y0 + (hr ? 14 : 8)}" stroke="#1d2733" stroke-width="${hr ? 5 : 3}"/>`; if (D.tick === 60 && !D.pts.some(p => Math.abs(X(p.m) - X(t)) < 70)) g += txt(Math.max(46, X(t)), Y0 + 36, D.noon && t === 720 ? '12 noon' : t > 720 ? t / 60 - 12 : t / 60, 22, '#4a5563'); }
    (D.hops || []).forEach((h, i) => { const x1 = X(h.a), x2 = X(h.b), c = PAL[h.c][1]; g += `<path data-hop="${i}" d="M${x1.toFixed(1)} ${Y0 - 14}Q${((x1 + x2) / 2).toFixed(1)} ${Y0 - 124} ${x2.toFixed(1)} ${Y0 - 14}" fill="none" stroke="${c}" stroke-width="5" stroke-linecap="round"/><path data-hd="${i}" d="${TK.util.jumpHead(x1, Y0 - 14, (x1 + x2) / 2, Y0 - 124, x2, Y0 - 14, 5, 0, 1)}" fill="none" stroke="${c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>` + box((x1 + x2) / 2, Y0 - 88, 96, 36, h.t, 21, h.c, `data-hd="${i}"`); });
    // stops with names: one over the line, the next one under it
    if (D.alt) D.pts.forEach((p, i) => { const x = X(p.m), up = i % 2, w = 84, nw = p.n.length * 12 + 6, c0 = z => Math.max(z / 2 + 4, Math.min(W - z / 2 - 4, x)); g += `<g data-p="${p.m}"><path d="M${x.toFixed(1)} ${Y0}V${up ? Y0 - 44 : Y0 + 44}" stroke="${col(p.c)}" stroke-width="4"/><circle cx="${x.toFixed(1)}" cy="${Y0}" r="12" fill="${col(p.c)}" stroke="#fff" stroke-width="3"/>${box(c0(w), up ? Y0 - 56 : Y0 + 56, w, 38, p.t, 23, p.c)}${txt(c0(nw), up ? Y0 - 92 : Y0 + 92, p.n, 23, col(p.c))}</g>`; });
    else D.pts.forEach(p => { const x = X(p.m), dn = p.c === 'n' && D.pts.some(z => z !== p && Math.abs(X(z.m) - x) < 84) ? 46 : 0, w = p.t.length * 13 + 20, cx = Math.max(w / 2 + 4, Math.min(W - w / 2 - 4, x)); g += `<g data-p="${p.m}"><circle cx="${x.toFixed(1)}" cy="${Y0}" r="12" fill="${col(p.c)}" stroke="#fff" stroke-width="3"/>${dn ? `<path d="M${x.toFixed(1)} ${Y0}V${Y0 + 70}" stroke="#1d2733" stroke-width="3"/>` : ''}${box(cx, Y0 + 42 + dn, w, 38, p.t, 23, p.c)}${p.n ? txt(cx, Y0 - 34, p.n, 28, col(p.c)) : ''}</g>`; });
    dq().put(ctx, `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Time line">${g}${foot(D, W, H)}</svg>`, W, H);
  }
  const move2 = (D, P) => (q, svg) => { const all = k => [...svg.querySelectorAll(`[data-${k}]`)], ph = (P && P.hops || []).length; if (!P) q.fade([...svg.querySelectorAll('path, text')], { ms: 400 }); (D.hops || []).forEach((h, i) => { if (i < ph) return; q.hop(all('hop').filter(e => +e.dataset.hop === i)); q.fade(all('hd').filter(e => +e.dataset.hd === i), { ms: 250 }); }); const np = all('p').filter(e => !(P && P.pts.some(p => p.m === +e.dataset.p))); if (np.length) q.appear(np, { gap: 350 }); if (D.foot && !(P && P.foot)) { q.ring(all('p').filter(e => D.pts.some(p => p.c === 'a' && p.m === +e.dataset.p)).slice(0, 1)); q.fade(all('foot'), { ms: 500 }); } return q; };
/*DM*/
  /* Try it on the time line (the shared card): tap the first time after now, the latest good time, who is first, the time to
     find, before it lights up. The other steps keep their boxes */
  function tryOf(p, Y) {
    let used = 0; return p.L.map((x, i) => { const B = x.D, A = i && p.L[i - 1].D, say = x.say.replace(/<[^>]+>/g, ''); if (used || !A || !A.pts || !B.pts || A.pts.length !== B.pts.length || A.a !== B.a) return undefined; const w = B.pts.find((z, k) => z.c === 'a' && A.pts[k].c !== 'a' && A.pts[k].m === z.m), at = (say.match(/after (\d+:\d\d)/) || [])[1], fd = (say.match(/^Find (\d+:\d\d)/) || [])[1]; if (!w) return undefined;
      const ask = p.kind === 'next' && at ? `Which is the first time after ${at}? Tap it.` : p.kind === 'latest' && /latest good/.test(say) ? 'Which is the latest good time? Tap it.' : p.kind === 'first' ? 'Who is first? Tap the name.' : p.kind === 'starts' && fd ? `Find ${fd}. What starts then? Tap it.` : ''; if (!ask) return undefined; used = 1;
      return Y.pick({ ask, at: '[data-p]', key: 'p', want: [w.m], skip: A.pts.filter(z => z.n === 'now' || z.n === 'by').map(z => z.m), D: { ...A, foot: null }, hint: p.kind === 'latest' ? 'It is not too late, and no other good time comes after it.' : p.kind === 'next' ? 'Look at the right side of now.' : 'Look along the line again.' }); });
  }
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    try { ctx._P = P; } catch (e) { /* the problem as read (tests) */ }
    const p = planOf(S0, P);
    try { ctx._tl = p; } catch (e) { /* */ }
    if (!p || p.steps.length < 2 || p.steps.length > 6 || p.steps.some(x => /NaN|undefined/.test(x.say))) { try { ctx._tl = null; } catch (e) { /* */ } if (!SM || !dq()) return null; const q = (I => plan2(I) || planT(I))(dq().info(P)), Y = window.AwsajTry, pl = dq().demo(ctx, q, (D, P0) => move2(D, P0)); return pl && Y ? Y.on(ctx, pl, { kind: q.kind, steps: q.L.slice() }, tryOf(q, Y)) : pl; }
    return {
      kind: p.kind, look: p.look, steps: frameSteps(p.steps), tr: p.tr,
      eq: done => {
        const tryM = ctx.mode === 'try', s = ctx.s || S0, on = done || (tryM && (!!s.all || !!(s.tr && s.tr.done)));
        // one line: smaller for a long strip, and smaller again in a narrow tab (--kn)
        const h = p.eq(on), len = h.replace(/<[^>]+>/g, '').length, k = len > 17 ? Math.max(0.6, 17 / len) : 1, kn = len > 12 ? Math.max(0.55, 12 / len) : 1;
        return `<span class="tl-eq" style="--k:${k.toFixed(2)};--kn:${kn.toFixed(2)}">${h}</span>`;
      },
    };
  }

  /* ---------------- Try it: 1 tap where the first jump lands, 2 tap the end (or where the rest lands), 3 pick the total
     (or the time). A problem with no plan: the free line (tap to jump; the jumps add up). */
  const freshTr = () => ({ st: 1, done: false });
  function tryView(ctx) {
    const s = ctx.s, p = ctx._tl, M = model(s, ctx._P && ctx._P.text), fin = !!s.all || s.tr.done;
    if (!M) return { V: null, card: ['Set a start time and an end time.', ''] };
    const R0 = p ? p.R : { M, text: '' };
    if (p && p.kind === 'read') {
      const V = { look: 'E', m: p.R.m, F: { h24: false }, to: p.R.to, arc: fin, words: fin ? p.R.ans : '', digits: p.R.digits };
      return { V, card: fin ? ['Yes!', `It is ${p.R.ans}.`] : ['Look at the long hand.', 'Pick the time under the picture.'], step: fin ? 0 : 3 };
    }
    if (p) {
      const tr = p.tr, J = p.J, V = base(R0, s, { tt: p.kind === 'long' ? ttOf(R0.text, M) : null }), back = tr.dir < 0;
      if (!tr.multi && s.tr.st < 2) s.tr.st = 2;
      const st = fin ? 4 : s.tr.st, sign = p.kind === 'end' ? '+' : p.kind === 'start' ? '−' : '';
      const hop = j => ({ id: j.id, x1: j.x1, x2: j.x2, c: j.c, lab: sign + (j.k === 'h' && p.R.mins ? `${j.d} min` : jumpS(j.d)) });
      V.hops = st >= 3 ? J.map(hop) : st === 2 && tr.multi ? [hop(J[0])] : [];
      // the unknown time: hidden until it is tapped, a "?" until it is picked
      const unk = p.kind === 'end' ? 'b' : p.kind === 'start' ? 'a' : '';
      if (unk) { V.pins = pinsWith(V, unk, { show: st >= 4 ? 'y' : st === 3 ? 'q' : 'n', ans: st >= 4 }); if (V.clocks) V.clocks[unk === 'a' ? 0 : 1] = { m: unk === 'a' ? M.a : M.b, q: st < 4 }; }
      if (st === 1) V.ring = tr.land;
      V.must = [tr.land, tr.end];
      const fl = fmt(tr.land, M.F), j0 = J[0], rest = J.slice(1).reduce((a, j) => a + j.d, 0), totS = p.kind === 'long' ? durS(M.D, p.R.mins) : tr.lab(tr.ans);
      const firstW = back ? 'Count back to the o\'clock' : j0.k === 'h' ? 'Jump 1 hour' : 'Jump to the next o\'clock';
      const card = fin ? ['Yes!', p.kind === 'long' ? `${fmt(M.a, M.F, M.F.ap)} to ${fmt(M.b, M.F, M.F.ap)} is ${durL(M.D, p.R.mins)}.` : p.kind === 'end' ? `The end time is ${totS}.` : `The start time is ${totS}.`]
        : st === 1 ? ['Step 1 of 3: tap where the first jump lands.', `${firstW}: ${fl}.`]
          : st === 2 ? [p.kind === 'long' ? `Step ${tr.multi ? '2 of 3' : '1 of 2'}: tap the end time.` : `Step ${tr.multi ? '2 of 3' : '1 of 2'}: ${back ? 'count back' : 'add'} the ${tr.multi ? 'rest' : 'minutes'}. Tap where you land.`,
            p.kind === 'long' ? `It ends at ${fmt(M.b, M.F, M.F.ap)}.` : tr.multi ? `${fl} ${back ? '−' : '+'} ${jumpS(rest)}` : `${fmt(back ? M.b : M.a, M.F, M.F.ap)} ${back ? '−' : '+'} ${jumpS(M.D)}`]
            : [`Step ${tr.multi ? '3 of 3' : '2 of 2'}: pick the ${p.kind === 'long' ? 'total' : p.kind === 'end' ? 'end time' : 'start time'} under the picture.`, p.kind === 'long' ? `Add the jumps: ${J.map(j => j.k === 'h' ? (p.R.mins ? j.d : jumpS(j.d)) : j.d).join(' + ')}` : `Look where you landed.`];
      return { V, card, step: fin ? 0 : st };
    }
    // free: the start and the end, and the jumps the class taps
    const V = base({ M }, s), pts = [M.a].concat((s.fj || []).filter(m => m > M.a && m <= M.b));
    const J = []; for (let i = 1; i < pts.length; i++) J.push({ id: 'f' + i, x1: pts[i - 1], x2: pts[i], c: i === 1 ? 'o' : pts[i] === M.b ? 'g' : 'b', lab: jumpS(pts[i] - pts[i - 1]) });
    V.hops = J; V.must = [M.a, M.b].concat(s.jumpsAt || []);
    const at = pts[pts.length - 1], done = at === M.b, sum = J.map(j => j.x2 - j.x1);
    V.note = J.length ? { t: done ? `${sum.length > 1 ? sum.join(' + ') + ' = ' : ''}${durL(M.D)}` : `Jumps: ${sum.length > 1 ? sum.join(' + ') + ' = ' : ''}${durL(sum.reduce((a, b) => a + b, 0))}`, c: done ? 'b' : 'm' } : null;
    const card = done ? ['You got to the end!', `${fmt(M.a, M.F, M.F.ap)} to ${fmt(M.b, M.F, M.F.ap)} is ${durL(M.D)}.`] : [`Tap the line to jump from ${fmt(at, M.F, M.F.ap)}.`, J.length ? 'Jump again, to the end.' : 'Jump to the next o\'clock first.'];
    return { V, card, free: true };
  }
  // the step card at the bottom of the picture (mockup F): a hand, the step's words and a hint
  function cardSVG(card, H, done) {
    if (!card || !(card[0] || card[1])) return { g: '', h: 0 };
    const x = 26, w = DW - 52, l1 = dd(card[0] || ''), l2 = dd(card[1] || ''), nr = DW < 800, f1 = nr ? 28 : 31, f2 = nr ? 26 : 29, tx = x + (nr ? 84 : 100);
    const wrap = (t, fs, max) => { const ws = t.split(' '), out = []; let cur = ''; ws.forEach(wd => { if (tw((cur + ' ' + wd).trim(), fs) > max && cur) { out.push(cur); cur = wd; } else cur = (cur + ' ' + wd).trim(); }); if (cur) out.push(cur); return out; };
    const L1 = l1 ? wrap(l1, f1, x + w - tx - 16) : [], L2 = l2 ? wrap(l2, f2, x + w - tx - 16) : [], h = 26 + L1.length * f1 * 1.28 + L2.length * f2 * 1.3;
    return { h: h + 22, gfn: Hh => {
      const y = Hh - h - 12;
      let g = `<rect class="tl-card" x="${x}" y="${y}" width="${w}" height="${h}" rx="14" pointer-events="none"/><rect class="tl-cardbar" x="${x}" y="${y}" width="8" height="${h}" rx="4" pointer-events="none"/>`;
      const cr = nr ? 22 : 26, cx = x + 18 + cr + (nr ? 2 : 10);
      g += `<circle cx="${cx}" cy="${y + h / 2}" r="${cr}" fill="${done ? C.bl : '#1F4E8C'}" pointer-events="none"/>` + T('', cx, y + h / 2 + 2, done ? '✓' : '✋', done ? cr * 1.15 : cr, '#fff');
      let yy = y + 13;
      L1.forEach(t => { g += T('', tx, yy + f1 * 0.64, t, f1, done ? C.bl : C.ink, { a: 'start', w: 700 }); yy += f1 * 1.28; });
      L2.forEach(t => { g += T('', tx, yy + f2 * 0.65, t, f2, done ? C.bk : C.bl, { a: 'start', w: done ? 800 : 700 }); yy += f2 * 1.3; });
      return g;
    } };
  }
  function drawTry(ctx) {
    const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }; setDW(rm);
    const Y = tryView(ctx), fin = !!s.all || s.tr.done;
    const H = clamp(Math.round(DW * (rm.w > 40 && rm.h > 40 ? rm.h / rm.w : 0.62)), 380, 1100);
    const cd = cardSVG(Y.card, H, fin && !Y.free);
    let body;
    if (!Y.V) body = `<rect class="tl-mat" x="6" y="4" width="${DW - 12}" height="${H - 8}" rx="18"/>`;
    else body = picture(Y.V, H, !fin && (Y.free || Y.step === 1 || Y.step === 2), { h: cd.h, g: '' });
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${DW} ${H}" xmlns="${NS}" role="img" aria-label="${esc(Y.V ? ariaOf(Y.V) : 'Time line')}">${body}${cd.gfn ? cd.gfn(H) : ''}</svg>`;
    ctx._tryY = Y;
    ctx.minFs = 24; size(ctx, DW, H);
  }

  const def = {
    key: 'timeline', title: 'Time line', icon: '🕒', place: 'tab', kit: 'Measure', headH: 0, winId: 'p-timeline', fluid: 'both', ctrlAt: 'under',
    demo,
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg) {
      const s = { a: cfg.start != null ? String(cfg.start) : '3:25', b: cfg.end != null ? String(cfg.end) : '4:10', ticks: [5, 10, 15, 30].includes(+cfg.ticks) ? +cfg.ticks : 5,
        clock: !!cfg.clock, tr: freshTr(), fj: [], col: {}, rev: {} };
      // jumps: the times the line hops through (a timetable's stops): the free line starts with them
      const M = model(s, ''); if (M && Array.isArray(cfg.jumps)) { const js = cfg.jumps.map(t => { const P = ptime(t); if (!P) return null; let v = M.F.h24 ? P.h * 60 + P.m : (P.h % 12) * 60 + P.m; while (v < M.a) v += M.F.day; return v; }).filter(v => v != null && v > M.a && v < M.b).sort((p, q) => p - q); s.fj = js; s.jumpsAt = js; }
      return s;
    },
    fix(ctx) { const s = ctx.s; if (!s.tr || typeof s.tr !== 'object') s.tr = freshTr(); if (!Array.isArray(s.fj)) s.fj = []; if (!s.col) s.col = {}; if (!s.rev) s.rev = {}; },
    // the times are on the picture and the answer is in the strip: no readings row
    read: () => [],
    hasAnswer: ctx => !!model(ctx.s, ''),
    controls(ctx) {
      const s = ctx.s, p = ctx._tl, Y = ctx._tryY, fin = !!s.all || s.tr.done;
      const pick = p && Y && !Y.free && (Y.step === 3 || fin) ? { t: 'seg', k: 'pick', label: p.tr.pick === 'total' ? 'Total' : 'Time', val: fin ? String(p.tr.ans) : '', opts: p.tr.choices.map(v => [String(v), esc(p.tr.lab(v))]), pick: v => def.choose(ctx, v) } : null;
      return [pick,
        { t: 'btn', k: 'clr', label: Y && Y.free ? 'Clear: take the jumps off' : 'Clear: start Try it again', ic: 'trash', opt: true, dis: Y && Y.free ? !(s.fj || []).length : s.tr.st === 1 && !s.tr.done, why: 'Nothing to clear yet',
          run: () => { s.tr = freshTr(); s.fj = []; } }];
    },
    choose(ctx, v) {
      const s = ctx.s, p = ctx._tl; if (!p || s.tr.done) return false;
      if (String(v) === String(p.tr.ans)) { s.tr.done = true; ctx.toast(dd(p.kind === 'long' ? `Yes: ${durL(p.tr.ans, p.R.mins)}` : `Yes: ${p.tr.lab(p.tr.ans)}`)); return; }
      ctx.toast(p.kind === 'long' ? 'Look again: add the jumps.' : p.kind === 'read' ? 'Look again at the long hand.' : 'Look again: where did you land?');
      return false;
    },
    // what the model shows (tools_touch_test): the start and the end, and the time between once it is found or shown
    shows(ctx) {
      const s = ctx.s, M = model(s, ''); if (!M) return [String(s.a), String(s.b)];
      const out = [fmt(M.a, M.F, M.F.ap), fmt(M.b, M.F, M.F.ap)];
      if (ctx.shown('s') || s.tr.done) out.push(durL(M.D));
      return out;
    },
    steps: () => [],
    summary: ctx => { const s = ctx.s, M = model(s, ctx._P && ctx._P.text), p = ctx._tl, Y = ctx._tryY; return { a: s.a, b: s.b, D: M ? M.D : null, h24: M ? M.F.h24 : null, kind: p ? p.kind : null, look: p ? p.look : null, st: s.tr.st, done: s.tr.done, demo: !!s.dm, free: !!(Y && Y.free), fj: (s.fj || []).slice(), hops: Y && Y.V && Y.V.hops ? Y.V.hops.map(h => [h.x1, h.x2, h.lab]) : [], ink: (s.ink || []).length }; },
    draw(ctx) {
      const s = ctx.s;
      if (window.AwsajTry && window.AwsajTry.draw(ctx, draw2)) return;      // Try it: the student's turn
      if (s.dm && !(ctx.stp && ctx.stp.demo)) delete s.dm;
      if (s.dm && s.dm.pts) return draw2(ctx, s.dm);
      if (s.dm) {
        const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }; setDW(rm);
        const H = clamp(Math.round(DW * (rm.w > 40 && rm.h > 40 ? rm.h / rm.w : 0.5)), 150, 900);
        ctx._dmH = H; const svg = renderDemo(s.dm, H);
        if (ctx._dmSvg !== svg || !ctx.svg()) {
          // the room changed under a hop in flight (the last card is taller): the hop starts again on the new picture
          const re = ctx._tlRe, live = re && performance.now() < re.until && re.key === JSON.stringify(s.dm) && ctx.hop;
          if (live) { try { ctx.hop.stop(); } catch (e) { /* */ } ctx.hop = null; }
          ctx.v.box.innerHTML = svg; ctx._dmSvg = svg;
          if (live && !ctx._anim && !RMQ()) ctx._anim = () => { ctx.hop = animate(ctx, re.sig); };
        }
        ctx.minFs = 24; size(ctx, DW, H); return;
      }
      ctx._dmSvg = null;
      drawTry(ctx);
    },
    parts: '[data-hit]',
    partLabel: (ctx, el) => 'The time ' + (el.getAttribute('aria-label') || ''),
    getCol: (ctx, id) => (ctx.s.col || {})[id] || null,
    setCol: (ctx, id, c) => { ctx.s.col = ctx.s.col || {}; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap on the line: Try it's step 1 and 2 (a wrong place gets a gentle toast), or a jump on the free line
    tap(ctx, el) {
      TK.closePops();
      const toast = m => ctx.toast(dd(m));
      const s = ctx.s; if (s.dm || s.all || s.tr.done) return;
      const d = el && el.closest && el.closest('[data-hit="m"]'); if (!d) return;
      const m = +d.dataset.m, Y = ctx._tryY || tryView(ctx), M = model(s, ctx._P && ctx._P.text); if (!M) return;
      const sig = (() => { const sv = ctx.svg(); return sv ? sigOf(sv.outerHTML) : {}; })();
      const play = () => { if (!RMQ()) ctx._anim = () => { ctx.hop = animate(ctx, sig); }; };
      if (Y.free) {
        const pts = [M.a].concat((s.fj || []).filter(x => x > M.a && x <= M.b)), at = pts[pts.length - 1];
        if (at >= M.b) { toast('You are at the end. Clear to start again.'); return; }
        if (m <= at) { toast(`Jump forward: tap after ${fmt(at, M.F, M.F.ap)}.`); return; }
        if (m > M.b) { toast(`The end is ${fmt(M.b, M.F, M.F.ap)}. Tap it or before it.`); return; }
        play(); return ctx.act(() => { s.fj = pts.slice(1).concat(m); });
      }
      const p = ctx._tl; if (!p || !p.tr || p.kind === 'read') return;
      if (s.tr.st === 1) {
        if (m === p.tr.land) { play(); return ctx.act(() => { s.tr.st = 2; }); }
        toast(p.tr.dir < 0 ? 'Look again: count back to the o\'clock first.' : p.J[0].k === 'h' ? 'Look again: jump 1 hour.' : 'Look again: jump to the next o\'clock first.'); return;
      }
      if (s.tr.st === 2) {
        if (m === p.tr.end) { play(); return ctx.act(() => { s.tr.st = 3; }); }
        toast(p.kind === 'long' ? `Look again: the end is ${fmt(M.b, M.F, M.F.ap)}.` : p.tr.dir < 0 ? 'Look again: count back the rest.' : 'Look again: count on the rest of the minutes.');
      }
    },
    mount(ctx) { W1.gestures(ctx, { noRing: () => true, grab: () => null }); },
    // where the right tap is (tests and help)
    tryTarget(ctx) {
      const s = ctx.s, p = ctx._tl; if (!p || !p.tr || p.kind === 'read') return null;
      const m = s.tr.st === 1 ? p.tr.land : s.tr.st === 2 ? p.tr.end : null; if (m == null) return null;
      return ctx.v.box.querySelector(`[data-hit="m"][data-m="${m}"]`);
    },
    help: [
      { demo: 'tap', say: 'Step 1: tap where the first jump lands: the next o\'clock.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-hit]') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'tap', say: 'Step 2: tap the end. Step 3: pick the total under the picture.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-hit]') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'field', say: 'Show me plays the jumps: to the next o\'clock, then on, then the total.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-mode="show"]') || elC(ctx, '.wy-svg svg')] }) },
    ],
    tips: ['Ask "Where is the next o\'clock?" before anyone jumps.',
      'Say each jump: "3:25 to 4:00 is 35 minutes."',
      'An hour is 60 minutes, not 100: 4:10 − 3:25 is not 85.',
      'Start time: count back from the end time.'],
    coach: [HELPBTN],
    model, readProb, planOf, fmt, segs, segsBack, timesIn, dursIn,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    timeline: ['🕒 Time line', c => TK.open('timeline', c)],
  });
})();
