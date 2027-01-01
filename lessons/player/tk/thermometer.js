/* Kit tool: thermometer (an upright clip-art thermometer, °C). It was a "coming soon" chip that opened a number line
   (player.js SWAP); this file is the real tool. Set-up keys: { k: 'thermometer', min, max, step, unit: '°C', value,
   value2, lab }. value2 is the change for a warmer (+) / colder (−) problem, or the difference in a "how much warmer"
   problem (value 14, value2 18: 14 to 32). lab: a label every lab degrees (else from the picture in the problem's words,
   "01020304050°C", else a sensible spacing: 5 labels or so, always on a multiple of the marks). min may be below 0.
   Tools audit 18 Dec (Tim approved the mockup "Build it as shown": mockups/thermometer_mock.html #A-#G, 34-thermometer-
   rebuild-before-after.png). The drawings are in tk/thermometer_art.js.
   The set-up carries one or two numbers, so the plan comes from the problem (P = probInfo: its words and its answers):
     read    A  read by the mark value: count the jumps between two labels (an orange brace: "5 jumps = 10, 1 mark = 2"),
                then count up from a label (green hops), the readout blue. A mark halfway between two labels: B's braces.
                "1 mark = °C" problems find both; a claim ("Hamad says: It is 35 °C. True or False?") ends True / False.
     color   B  colour to a temperature: find the label, count on or halfway (orange / green 5 | 5 braces), "color up".
     change  C  warmer / colder: the old level dashed, hops up / down the tube, "3 colder", the readout.
     diff    D  the difference: count on to the next ten (orange), then on (green); "6 + 12 = 18".
     cmp     E  compare 2 (or 3) thermometers: a dashed level line; G below zero (the blue band, the long zero line).
     seq        a counting pattern ("10, 20, 30, , 50"): count up the marks; the missing number's label hidden until the end.
   Compare (A 18 and B 24) and the coldest of 3 (25, 9, 31) store one value: the others come from the words and the answer.
   A plan is offered only when it lands on the problem's own answer (its answers hold the plan's answer; a claim's answer
   says True / False as the plan finds; the numbers in its words are the set-up's). Otherwise no Show me (Try it is free).
   Show me (def.demo, the shared frame): 2 or 3 steps. New hops draw themselves (Web Animations) with their heads and
   numbers popping in on landing; the red line slides from its old level; other new parts fade in. Nothing moves with
   reduced motion. The equation strip: the given numbers yellow, the answer box blue at the end. The last step has a Why
   line and a plain Class echo (TK.EQ.end). Answers blue, parts orange and green, givens yellow.
   Try it (mockup F), 1 to 3 steps on a step card in the picture: drag the top of the red line (a round handle; it stops
   on each mark, a readout bubble beside it; a tap on the scale moves it there too), a gentle hint when it stops on the
   wrong mark ("40 is close. Go up 1 more mark."); read problems pick the mark value and the temperature under the picture;
   compare taps the thermometer. No plan: the free thermometer (drag the red line). Behind the gear: Clear. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, A = window.AwsajThermoArt; if (!TK || !W1 || !A) return;
  const { NS, HELPBTN, elC, size, esc, clamp } = TK.util;
  const { thermo, sun, flake, arrow, readout, chip, brace, hand, handle, TX, RR, C, fmt, f2, MINUS } = A;
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  if (!document.getElementById('tk-css-thermometer')) {
    const st = document.createElement('style'); st.id = 'tk-css-thermometer';
    st.textContent = `.wyt .th-mat { fill: var(--paper, #F6F3EC); stroke: var(--line, #E5DED1); stroke-width: 2; }
.wyt .th-t { pointer-events: none; font-family: Lexend, Andika, var(--ui, sans-serif); }
.wyt [data-th-pop] { transform-box: fill-box; transform-origin: center; }
.wyt [data-drag], .wyt [data-tube], .wyt [data-th] { cursor: pointer; }
.wyt [data-drag] { cursor: grab; touch-action: none; }
.wyt .th-card { fill: #EEF4FF; } .wyt .th-cardbar { fill: ${C.bl}; }
.wyt[data-tool="thermometer"] [data-ck="pick"] .wy-seg button { font-size: calc(26px * var(--z)); font-weight: 800; min-width: 96px; justify-content: center; color: var(--ink); }
.wyt[data-tool="thermometer"] [data-ck="pick"] .wy-seg button[aria-pressed="true"] { color: ${C.bl}; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="thermometer"] .wy-mrow { flex-wrap: wrap; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="thermometer"] .wy-eqn { flex-basis: auto; min-width: 0; }
.wyt[data-tool="thermometer"] .th-eq { display: inline-flex; align-items: center; gap: 8px; white-space: nowrap; font-size: calc(var(--k, 1) * 1em); }
.wyt.narrow[data-tool="thermometer"] .th-eq { font-size: calc(var(--kn, 1) * 1em); }
`;
    document.head.appendChild(st);
  }

  /* ---------------- numbers */
  const EPS = 1e-6, same = (a, b) => Math.abs(a - b) < EPS, r6 = v => Math.round(v * 1e6) / 1e6;
  const isMul = (v, m) => m > 0 && Math.abs(v / m - Math.round(v / m)) < EPS;
  const plural = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
  const range = (a, b, d) => { const o = []; if (d > 0) for (let v = a; v <= b + EPS; v = r6(v + d)) o.push(r6(v)); else for (let v = a; v >= b - EPS; v = r6(v + d)) o.push(r6(v)); return o; };
  // the scale: { min, max, step, lab, unit }
  function scaleOf(s) { return { min: s.min, max: s.max, step: s.step, lab: s.lab, unit: s.unit }; }
  function okScale(s) { return Number.isFinite(s.min) && Number.isFinite(s.max) && s.max > s.min && s.step > 0 && (s.max - s.min) / s.step <= 60 && isMul(s.max - s.min, s.step); }
  // a sensible label spacing: a multiple of the marks, about 5 labels (labels in 5s for marks in 1s, 10s for 2s and 5s, 20s for 10s to 100)
  function defLab(min, max, step) {
    const cand = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000].filter(L => isMul(L, step) && L >= step);
    for (const L of cand) { const n = (max - min) / L; if (isMul(max - min, L) && (isMul(min, L) || min < 0) && n <= 6) return L; }
    return step;
  }
  // the scale as the worksheet's picture writes it ("01020304050°C", "02468101214161820°C"): which label spacing makes it
  const concat = (min, max, L) => range(min, max, L).map(fmt).join('').replace(/−/g, '-');
  function labFromRun(run, s) {
    const t = run.replace(/[−–]/g, '-');
    for (let L = s.step; L <= s.max - s.min + EPS; L = r6(L + s.step)) if (isMul(s.max - s.min, L) && concat(s.min, s.max, L) === t) return L;
    return null;
  }

  /* ---------------- reading the problem */
  const norm = t => String(t || '').replace(/[’‘`]/g, "'").replace(/\s+/g, ' ').trim();
  // the answer as written (the cell's .answer), as Side and top view reads it
  function answerText(P) {
    if (P && typeof P.answer === 'string') return norm(P.answer);
    try { const el = TK.probEl && TK.probEl(); if (!el || !P || norm(TK.textOf(el)) !== norm(P.text)) return ''; const a = el.querySelector('.answer'); return a ? norm(a.textContent).replace(/^Answer:\s*/i, '') : ''; } catch (e) { return ''; }
  }
  const NUM = /(?<![\d.])(?:(?<=^|[\s(:“"])[−-])?\d+(?:\.\d+)?(?![\d])/g;
  const nums = t => (String(t).match(NUM) || []).map(x => +x.replace('−', '-'));
  // the picture's scale runs come out of the words (and say the label spacing)
  function cleanText(text, s) {
    let lab = null;
    const t = norm(text).replace(/([−-]?\d{3,}(?:[−-]\d+)*)\s*°\s*C/g, (all, run) => { const L = labFromRun(run, s); if (L) { lab = lab || L; return ' °C '; } return all; });
    return { t, lab };
  }
  const CMPW = /\bwhich\b[^?.]*?\b(warmest|hottest|coldest|coolest|greatest|biggest|largest|smallest|least|warmer|hotter|colder|cooler|greater|bigger|larger|more|higher|less|smaller|lower)\b/i;
  const HIGHW = /^(warmest|hottest|greatest|biggest|largest|warmer|hotter|greater|bigger|larger|more|higher)$/i;
  // which kind of problem, and does a plan land on it -> R or null
  function readProb(s, P) {
    if (!okScale(s) || !Number.isFinite(s.v)) return null;
    const raw = norm(P && P.text), at = answerText(P), ans = ((P && P.ans) || []).map(Number).filter(Number.isFinite);
    const { t: text, lab: runLab } = cleanText(raw, s);
    const lab = s.labSet ? s.lab : runLab || s.lab;
    const sc = Object.assign(scaleOf(s), { lab });
    const v = s.v, v2 = s.v2, inS = x => x >= s.min - EPS && x <= s.max + EPS;
    // the numbers in the words: not "1 mark", not a choice letter's
    const tn = nums(text.replace(/\b1 mark\b/gi, ' ').replace(/\b[a-c]\)\s*/g, ' '));
    const ansIn = (...xs) => !ans.length || xs.some(x => ans.some(a => same(a, x)));
    const ansSub = list => ans.every(a => list.some(x => same(a, x)));
    const deg = /°\s*C|temperature|thermometer|warm|cold|cool|hot/i.test(raw);
    // a counting pattern: "10, 20, 30, , 50"
    const sm = text.match(/(?:^|[^\d])((?:[−-]?\d+\s*,\s*|,\s*)+[−-]?\d+)/);
    if (sm && /,\s*,/.test(sm[1])) {
      const parts = sm[1].split(',').map(x => x.trim()), gap = parts.findIndex(x => x === '');
      const vals = parts.map(x => x === '' ? null : +x.replace('−', '-'));
      const known = vals.map((x, i) => [i, x]).filter(p => p[1] != null);
      if (gap > 0 && parts.filter(x => x === '').length === 1 && known.length >= 3) {
        const d = (known[1][1] - known[0][1]) / (known[1][0] - known[0][0]);
        const fits = known.every(([i, x]) => same(x, known[0][1] + (i - known[0][0]) * d));
        const miss = r6(known[0][1] + (gap - known[0][0]) * d);
        if (fits && d > 0 && same(miss, v) && isMul(d, s.step) && known.every(([, x]) => inS(x)) && ansIn(v) && ansSub([v])) {
          const before = known.filter(([i]) => i < gap).map(p => p[1]);
          return { kind: 'seq', sc, v, d, vals, gap, before, last: before[before.length - 1], text };
        }
      }
      return null;
    }
    // compare 2 or 3 temperatures (numbers)
    const cw = text.match(CMPW);
    if (cw) {
      const high = HIGHW.test(cw[1]), word = cw[1].toLowerCase();
      // the things compared: "a) 25 °C b) 9 °C c) 31 °C", "25 or 18", "Circle A or B" (the readings from the answer)
      const lettered = [...raw.matchAll(/(?<![A-Za-z]{2})([a-c])\)\s*([−-]?\d+(?:\.\d+)?)/g)].map(m => ({ name: m[1] + ')', v: +m[2].replace('−', '-') }));
      let items = null;
      const ab = /\b(?:circle|choose|pick) A or B\b/i.test(text) || (/\bA\b/.test(text) && /\bB\b/.test(text) && !tn.length);
      if (lettered.length >= 2) items = lettered;
      else if (ab) {
        // A and B: the readings come from the answer ("B (24 °C is warmer than 18 °C)")
        const L = (at.match(/^\s*\(?([AB])\b/) || [])[1], an = nums(at);
        if (!L || an.length < 2) return null;
        const win = an[0], other = an.find(x => !same(x, win));
        if (other == null) return null;
        items = L === 'A' ? [{ name: 'A', v: win }, { name: 'B', v: other }] : [{ name: 'A', v: other }, { name: 'B', v: win }];
      } else { const u = tn.filter((x, i) => !tn.slice(0, i).some(y => same(x, y))); if (u.length >= 2 && u.length <= 3) items = u.map(x => ({ name: fmt(x), v: x, num: true })); }
      if (!items || items.length < 2 || items.length > 3 || !items.every(it => inS(it.v))) return null;
      if (!items.some(it => same(it.v, v))) return null;
      const vs = items.map(it => it.v), best = high ? Math.max(...vs) : Math.min(...vs);
      if (vs.filter(x => same(x, best)).length !== 1) return null;
      const wi = vs.findIndex(x => same(x, best)), w = items[wi];
      // the answer agrees: its letter or its number
      if (at) { const L = (at.match(/^\s*\(?([A-Ca-c])\)?(?=[\s).(]|$)/) || [])[1]; if (L && !w.num && L.toLowerCase() !== w.name.replace(')', '').toLowerCase()) return null; }
      if (ans.length && !ans.some(a => same(a, best))) return null;
      return { kind: 'cmp', sc, v, items, wi, high, word, deg, text };
    }
    // warmer / colder, and how much warmer (the difference)
    if (v2 != null && Number.isFinite(v2) && v2 !== 0) {
      const b = r6(v + v2);
      if (/how much (?:warmer|colder|hotter|cooler)|difference|how many degrees/i.test(text)) {
        const d = Math.abs(v2), lo = Math.min(v, b), hi = Math.max(v, b);
        if (!inS(lo) || !inS(hi) || !tn.every(x => [lo, hi, d].some(y => same(x, y))) || !tn.some(x => same(x, lo)) || !tn.some(x => same(x, hi))) return null;
        if (!ansIn(d) || !ansSub([d, lo, hi])) return null;
        // the places ("32 °C in Doha")
        const place = x => { const m = text.match(new RegExp(`(?<![\\d])${String(x).replace('-', '[−-]')}\\s*°\\s*C in ([A-Z][a-z]+)`)); return m ? m[1] : ''; };
        return { kind: 'diff', sc, v, lo, hi, d, up: /warmer|hotter/i.test(text) || !/colder|cooler/i.test(text), plo: place(lo), phi: place(hi), text };
      }
      const warm = /\bwarmer\b|\bhotter\b|\bwarms? up\b|\brises?\b|\bgoes up\b|\bup by\b/i.test(text), cold = /\bcolder\b|\bcooler\b|\bcools? down\b|\bfalls?\b|\bdrops?\b|\bgoes down\b|\bdown by\b/i.test(text);
      if (warm === cold || (warm && v2 < 0) || (cold && v2 > 0)) return null;
      if (!inS(v) || !inS(b) || !isMul(Math.abs(v2), s.step)) return null;
      if (!tn.every(x => [v, Math.abs(v2), b].some(y => same(x, y))) || !tn.some(x => same(x, v))) return null;
      if (!ansIn(b) || !ansSub([b, v, Math.abs(v2)])) return null;
      return { kind: 'change', sc, v, b, d: Math.abs(v2), up: v2 > 0, text };
    }
    if (!inS(v)) return null;
    // colour to a temperature
    if (/\bcolou?r\b|\bshade\b|\bfill\b|\bdraw the (?:red )?line\b/i.test(text)) {
      if (!tn.length || !tn.every(x => same(x, v))) return null;
      if (!ansIn(v) || !ansSub([v])) return null;
      return Object.assign({ kind: 'color', sc, v, text }, readParts(sc, v));
    }
    // read the thermometer (a claim to check: True / False)
    if (/\bread\b|what is the temperature|what temperature|it is\s*°\s*C|1 mark|\bsays?\b/i.test(raw)) {
      const cm = raw.match(/\bsays?:?\s*[“"]([^”"]*)[”"]/i), claim = cm ? nums(cm[1].replace(/between [−-]?\d+ and [−-]?\d+/i, ' ')).pop() : null;
      if (cm && claim == null) return null;
      const askMark = /1 mark\s*=/i.test(raw);
      const okN = [v, s.step].concat(claim != null ? [claim] : []);
      // the numbers in the words (not the claim's own: "between 18 and 20, so it is 19 °C")
      const tnR = nums(text.replace(/\bsays?:?\s*[“"][^”"]*[”"]/i, ' ').replace(/\b1 mark\b/gi, ' '));
      if (!tnR.every(x => okN.some(y => same(x, y)))) return null;
      if (cm && !nums(cm[1]).every(x => inS(x))) return null;
      if (!ansSub(okN.concat(sc.lab))) return null;
      if (ans.length && !ans.some(a => same(a, v) || (askMark && same(a, s.step)))) return null;
      let verdict = null;
      if (claim != null) {
        verdict = same(claim, v);
        const tf = (at.match(/^\s*(true|false)\b/i) || [])[1];
        if (tf && (tf.toLowerCase() === 'true') !== verdict) return null;
        if (!tf && !/true or false/i.test(raw)) return null;
      }
      return Object.assign({ kind: 'read', sc, v, askMark, claim, verdict, who: cm ? ((raw.slice(0, cm.index).match(/([A-Z][a-z]+)\s*$/) || [])[1] || '') : '', deg, text }, readParts(sc, v));
    }
    return null;
  }
  // how to read v on this scale: the label at or below it, the marks from there, halfway
  function readParts(sc, v) {
    const { min, max, step, lab } = sc;
    const L0 = r6(Math.min(max, min + Math.floor((v - min) / lab + EPS) * lab)), n = Math.round((v - L0) / step);
    const mkPx = 300 / Math.round((max - min) / step), onLab = same(v, L0), half = !onLab && same(lab / step, 2) && n === 1 && L0 + lab <= max + EPS && mkPx >= 26;
    // the brace's interval: the first one under the red line (or the last when the red line is in the first)
    let J0 = min; if (v < min + lab + EPS && !(onLab && same(v, min + lab))) J0 = r6(max - lab);
    if (J0 < min) J0 = min;
    return { L0, n, onLab, half, J0, jumps: Math.round(lab / step) };
  }

  /* ---------------- the pictures. V: { look, ... } drawn W wide (the design is 440 wide, centred) and H high */
  const DW0 = 440;
  let W = DW0;
  const T = TX;
  const wOf = (t, sz) => [...String(t)].reduce((a, ch) => a + (/[ .,:]/.test(ch) ? 0.3 : /[0-9]/.test(ch) ? 0.62 : /[A-Z−+=]/.test(ch) ? 0.7 : /[mw]/.test(ch) ? 0.88 : 0.56), 0) * sz;
  const grp = (id, inner, pop) => inner ? `<g data-id="${id}"${pop ? ' data-th-pop="1"' : ''} pointer-events="none">${inner}</g>` : '';
  const unitOf = V => V.unit === '' ? '' : ' ' + (V.unit || '°C');
  // the hops along the tube: one per mark (numbers when there is room), or one long hop
  function hopsG(id, Y, x, a, b, step, c, o = {}) {
    const n = Math.round(Math.abs(b - a) / step), dir = b > a ? 1 : -1, mk = Math.abs(Y(a + step) - Y(a)), bend = (o.left === false ? -1 : 1) * dir * (o.bend || 40);
    let g = '';
    if (n >= 1 && n <= 10 && mk >= 20) {
      const head = mk >= 26 ? 12 : 10, w = 5, bd = Math.min(Math.abs(bend), mk * 1.3 + 6) * Math.sign(bend);
      for (let k = 0; k < n; k++) { const v0 = r6(a + dir * k * step), v1 = r6(v0 + dir * step); g += `<g class="th-hop" data-id="${id}h${k}">${arrow(x, Y(v0) - dir * 2, x, Y(v1) + dir * 2, { c, w, bend: bd, head })}</g>`; }
    } else if (n >= 1) {
      const len = Math.abs(Y(b) - Y(a)), head = clamp(len * 0.45, 9, 18);
      g += `<g class="th-hop" data-id="${id}h0">${arrow(x, Y(a) - dir * 2, x, Y(b) + dir * 2, { c, w: len < 40 ? 5 : 7, bend: Math.sign(bend) * clamp(len * 0.5, 14, Math.abs(bend) * 1.4), head })}</g>`;
    }
    return g;
  }
  // the decorations: a sun at the warm end, a snowflake at the cold end
  const deco = (H, yb, o = {}) => (o.sun === false ? '' : sun(398, o.sunY || 46, 0.9)) + (o.flake === false ? '' : flake(o.fx || 398, o.fy || Math.min(H - 30, yb + 80), 0.9));
  // one thermometer and its parts (looks read, color, change, diff, seq, try, free)
  function drawOne(V, H, bot) {
    const sc = V.sc, yt = V.yt || 52, yb = H - 124 - (bot || 0);
    const Tm = thermo({ cx: 200, yt, yb, min: sc.min, max: sc.max, step: sc.step, lab: sc.lab, lv: V.lv, ghost: V.ghost, noLab: V.noLab, id: 'm' });
    const Y = Tm.Y, cx = Tm.cx, hx = cx - Tm.TW - 12, mk = Tm.mk, u = unitOf(V);
    let g = Tm.s, top = '';
    const labX = v => Tm.sx0 + 42 + wOf(fmt(v), Tm.lsz);
    const isLab = v => isMul(v - sc.min, sc.lab) || (v === 0 && sc.min < 0);
    // a label so close to v that a bubble at v would cover it
    const nearLab = v => { const L = Math.round((v - sc.min) / sc.lab) * sc.lab + sc.min; return Math.abs(Y(L) - Y(v)) < Tm.lsz * 0.9 ? r6(L) : null; };
    // the readout bubble on the right (clear of a label at that height)
    const roG = (id, v, txt, c) => { const w = Math.max(104, wOf(txt, 30) + 26), nl = isLab(v) ? null : nearLab(v), x0 = isLab(v) ? labX(v) + (V.find && V.find.includes(v) ? 26 : 14) + w / 2 : nl != null ? labX(nl) + 14 + w / 2 : 370, x = clamp(x0, 330, DW0 - w / 2 - 3); return grp(id, readout(x, Y(v), txt, { px: isLab(v) ? labX(v) + 4 : nl != null ? labX(nl) + 4 : Tm.sx0 + 22, py: Y(v), w, c: c || C.bl })); };
    // A: the marks between two labels counted (orange 1, 2, 3 ...), the brace and its chips
    if (V.cnt) {
      const J0 = V.cnt.J0, J1 = r6(J0 + sc.lab), n = Math.round(sc.lab / sc.step);
      let s = '';
      if (mk >= 18 && n <= 10) for (let k = 0; k < n; k++) s += T(Tm.sx0 + 31, Y(J0 + (k + 0.5) * sc.step) + 1, String(k + 1), { sz: mk >= 22 ? 17 : 15, c: C.oe });
      s += brace(322, Y(J1), Y(J0), 1, C.oe);
      g += grp('cnt', s);
      if (V.mk) {
        const m = (Y(J0) + Y(J1)) / 2, ys = clamp(m, 64, yb + 40), one = V.ro != null && Math.abs(Y(V.ro) - ys) < 96;
        if (one) g += grp('mkc', chip(386, ys, '1 mark = ' + fmt(sc.step), C.o, C.oe, { w: 104, sz: wOf('1 mark = ' + fmt(sc.step), 17) > 92 ? 15 : 17, h: 36 }));
        else {
          // the long chip a size smaller so it stays right of the labels
          const t1 = plural(n, 'jump') + ' = ' + fmt(sc.lab), t2 = '1 mark = ' + fmt(sc.step), z = wOf(t1, 17) + 22 > 118 ? 15 : 17, w1 = Math.max(104, wOf(t1, z) + 20), w2 = Math.max(104, wOf(t2, z) + 20);
          g += grp('mkc', chip(Math.min(386, DW0 - 3 - w1 / 2), ys - 22, t1, C.o, C.oe, { w: w1, sz: z, h: 36 }) + chip(Math.min(386, DW0 - 3 - w2 / 2), ys + 22, t2, C.o, C.oe, { w: w2, sz: z, h: 36 }));
        }
      }
    }
    // find a label: a yellow ring round it
    if (V.find != null) V.find.forEach((v, i) => { const fz = Tm.lsz || 26, fh = Math.round(fz * 1.55); const w = wOf(fmt(v), fz) + 20; g += grp('find' + i, `<path d="${RR(Tm.sx0 + 34, Y(v) - fh / 2, w, fh, 12)}" fill="${C.y}" stroke="${C.ye}" stroke-width="3"/>` + T(Tm.sx0 + 44, Y(v) + 1, fmt(v), { sz: fz, a: 'start' })); });
    // halfway: orange and green braces between two labels on the left (B)
    if (V.half) {
      const { L0, v } = V.half, L1 = r6(L0 + sc.lab), bx = hx, d = fmt(sc.step);
      const room = mk >= 24;
      g += grp('half', brace(bx, Y(L1), Y(v), -1, C.oe) + brace(bx, Y(v), Y(L0), -1, C.ge) + (room ? chip(bx - 54, Y((L1 + v) / 2), d, C.o, C.oe, { w: 40 + (d.length - 1) * 12, sz: 20, h: 32 }) + chip(bx - 54, Y((v + L0) / 2), d, C.g, C.ge, { w: 40 + (d.length - 1) * 12, sz: 20, h: 32 }) : '') + T(bx - 50, Y(L1) - 24, 'halfway', { sz: 19, c: '#3B322A', w: 700 }));
    }
    // count on from a label: green hops, the numbers in green circles on the left
    if (V.on) {
      const { a, b } = V.on, x = hx, xs = x - 44;
      g += hopsG('on', Y, x, a, b, sc.step, C.ge, { bend: 32 });
      let s = Math.abs(Y(a) - Y(b)) >= 30 ? T(xs, Y(a) + 1, fmt(a), { sz: 20, c: '#3B322A', w: 700 }) : '';
      const pts = range(r6(a + sc.step), b, sc.step);
      pts.forEach((v, i) => { if (mk >= 30 || i === pts.length - 1) s += `<circle cx="${xs}" cy="${f2(Y(v))}" r="15" fill="${C.g}" stroke="${C.ge}" stroke-width="3"/>` + T(xs, Y(v) + 1, fmt(v), { sz: fmt(v).length > 2 ? 14 : 18 }); });
      g += grp('onN', s);
    }
    // colour up: a red arrow from the bulb up
    if (V.up) { const x = hx - 46, y0 = Y(sc.min) - 4, y1 = Math.max(V.half ? Y(V.half.L0) + 26 : Y(V.up) + 30, yt + 20); g += grp('up', arrow(x, y0, x, Math.min(y0 - 40, y1), { c: C.redd, w: 7, head: 20 }) + T(x - 54, (y0 + y1) / 2 - 11, 'color', { sz: 19, c: C.redd }) + T(x - 54, (y0 + y1) / 2 + 11, 'up', { sz: 19, c: C.redd })); }
    // warmer / colder: hops down or up the tube, their numbers, the start chip, "3 colder"
    if (V.chg) {
      const { a, b, d, up, hops } = V.chg, x = cx - Tm.TW - 14, xs = x - 54, dir = up ? 1 : -1;
      if (hops) {
        g += hopsG('chg', Y, x, a, b, sc.step, C.oe, { bend: 40 });
        let s = ''; const pts = range(r6(a + dir * sc.step), b, dir * sc.step);
        pts.forEach((v, i) => { if (mk >= 20 || i === pts.length - 1) s += T(xs, Y(v) + 1, fmt(v), { sz: mk >= 24 ? 22 : 18, c: C.ot }); });
        g += grp('chgN', s);
      }
      const lab = `${fmt(d)} ${up ? 'warmer' : 'colder'}`, off = hops && mk < 20 ? 40 : Math.max(26, mk * 1.2), cy = up ? Y(b) - off : Y(b) + off;
      g += grp('chgL', chip(xs, clamp(cy, 30, yb + 70), lab, C.o, C.oe, { w: wOf(lab, 19) + 22, sz: 19, h: 36 }));
    }
    if (V.start != null) g += grp('start', chip(cx - Tm.TW - 68, Y(V.start), fmt(V.start), C.y, C.ye, { w: Math.max(50, wOf(fmt(V.start), 21) + 22), sz: 21, h: 34 }));
    if (V.was != null) g += grp('was', T(376, Y(V.was), 'was ' + fmt(V.was), { sz: 19, c: C.mut, w: 700 }));
    // the difference: orange to the ten, green on; the yellow ends; the sum box
    if (V.dif) {
      const { lo, mid, hi, parts } = V.dif, x = cx - Tm.TW - 14;
      // short hops: a smaller bend and head; chips that would touch are pushed apart
      const s1 = Math.abs(Y(lo) - Y(mid)), s2 = Math.abs(Y(mid) - Y(hi));
      const y1 = Math.max(Y((lo + mid) / 2), Math.min(Y(lo) + 26, yb + 40) - 36), y2 = Math.min(Y((mid + hi) / 2), y1 - 40);
      if (parts >= 1) g += `<g class="th-hop" data-id="d1">${arrow(x, Y(lo), x, Y(mid) + 2, { c: mid === hi ? C.ge : C.oe, w: 7, bend: clamp(s1 * 0.9, 16, 34), head: clamp(s1 * 0.5, 11, 17) })}</g>` + grp('d1c', chip(x - 58, y1, '+' + fmt(mid - lo), mid === hi ? C.g : C.o, mid === hi ? C.ge : C.oe, { w: Math.max(56, wOf('+' + fmt(mid - lo), 22) + 22), sz: 22, h: 36 }));
      if (parts >= 2 && mid !== hi) g += `<g class="th-hop" data-id="d2">${arrow(x, Y(mid), x, Y(hi) + 2, { c: C.ge, w: 7, bend: clamp(s2 * 0.9, 20, 58), head: clamp(s2 * 0.5, 11, 18) })}</g>` + grp('d2c', chip(x - 84, y2, '+' + fmt(hi - mid), C.g, C.ge, { w: Math.max(66, wOf('+' + fmt(hi - mid), 22) + 22), sz: 22, h: 36 }));
      g += grp('dlo', chip(x - 30, Math.min(Y(lo) + 26, yb + 40), fmt(lo), C.y, C.ye, { w: Math.max(50, wOf(fmt(lo), 20) + 20), sz: 20, h: 32 }));
      if (!(V.dif.sum && Math.max(Y(hi) - 26, yt - 30) < 78)) g += grp('dhi', chip(x - 30, Math.max(Y(hi) - 26, yt - 30), fmt(hi), C.y, C.ye, { w: Math.max(50, wOf(fmt(hi), 20) + 20), sz: 20, h: 32 }));
      if (V.dif.sum) { const t = V.dif.sum, w = wOf(t, 23) + 34; top += grp('dsum', `<path d="${RR(8, 14, w, 44, 12)}" fill="#fff" stroke="${C.bl}" stroke-width="4"/>` + T(8 + w / 2, 37, t, { sz: 23, c: C.bl })); }
    }
    // a counting pattern: the given numbers in yellow on the left
    if (V.seqN) { let s = ''; V.seqN.forEach(v => { s += chip(hx - 36, Y(v), fmt(v), C.y, C.ye, { w: Math.max(46, wOf(fmt(v), 20) + 20), sz: 20, h: Math.min(32, Math.max(24, mk - 2)) }); }); g += grp('seqN', s); }
    if (V.seqOn) g += hopsG('sq', Y, hx + 2, V.seqOn.a, V.seqOn.b, V.seqD || sc.step, C.ge, { bend: 30 });
    if (V.seqHop) g += hopsG('sqx', Y, hx + 2, V.seqHop.a, V.seqHop.b, V.seqD || sc.step, C.oe, { bend: 30 });
    // look at the top of the red line
    if (V.look1) g += grp('look1', arrow(hx - 70, Y(V.look1) - 46, cx - Tm.TW - 8, Y(V.look1), { c: C.bl, w: 6, bend: 20, head: 18 }));
    // the answer
    if (V.ro != null) g += roG('ro', V.ro, V.roT || fmt(V.ro) + u, V.roC);
    // Try it: the handle, a bubble with the level, the hand, the hint
    if (V.handle) {
      const y = Y(V.lv == null ? sc.min : V.lv), t = fmt(V.lv == null ? sc.min : V.lv) + u, w = Math.max(104, wOf(t, 28) + 24);
      if (V.bubble) g += `<g data-id="bub">${readout(Math.max(8 + w / 2, cx - Tm.TW - 30 - w / 2), y, t, { px: cx - Tm.TW - 6, py: y, w, c: C.ink, sz: 28 })}</g>`;
      if (V.hand) g += `<g data-id="hand" pointer-events="none">${hand(cx - 2, y + 17, 0.62, -10)}</g>`;
      g += `<g data-drag="1" data-id="hdl" aria-label="The top of the red line">${handle(cx, y)}<circle cx="${cx}" cy="${f2(y)}" r="34" fill="transparent"/></g>`;
      // the tube and the scale take taps (and a drag that starts on them)
      g = `<rect data-tube="1" x="${cx - 70}" y="${f2(yt - 40)}" width="${Tm.sx0 + 90 - (cx - 70)}" height="${f2(yb - yt + 60)}" fill="transparent" aria-label="The scale"/>` + g;
    }
    if (V.hint) { const fs = wOf(V.hint, 19) > 380 ? 16 : 19, w = Math.min(430, wOf(V.hint, fs) + 40), y = H - (bot || 0) + 25; g += grp('hint', `<path d="${RR(DW0 / 2 - w / 2, y - 21, w, 42, 21)}" fill="${C.hint}" stroke="${C.hinte}" stroke-width="3"/>` + T(DW0 / 2, y, V.hint, { sz: fs, c: C.hintt, w: 700 })); }
    const roTop = V.ro != null && Y(V.ro) < 104;
    g += deco(H, yb, { flake: V.flake !== false && !(V.chg && !V.chg.up) && !V.hint, sun: V.sun !== false && !top && !roTop });
    if (V.chg && !V.chg.up) g += flake(60, Y(V.chg.a - V.chg.d / 2), 1.1) + (roTop ? '' : sun(398, 46, 0.8));
    if (top) g += top + (roTop ? '' : sun(398, 46, 0.9));
    return g;
  }
  // 2 or 3 thermometers side by side (E, G; the coldest of 3)
  function drawMany(V, H, bot) {
    const sc = V.sc, n = V.items.length, tri = n === 3, yt = tri ? 124 : 92, yb = H - 124 - (bot || 0);
    const xs = tri ? [50, 180, 310] : [78, 234], o = { yt, yb, min: sc.min, max: sc.max, step: sc.step, lab: sc.lab, tw: 22, br: 38, bw: 10, bandW: tri ? 70 : 80, lsz: tri ? 21 : 26 };
    const Ts = V.items.map((it, i) => thermo(Object.assign({}, o, { cx: xs[i], lv: it.v, id: 'c' + i })));
    const Y = Ts[0].Y;
    // the bodies first, then the labels (a dashed line goes between)
    let g = '', labs = '';
    Ts.forEach(Tm => { const k = Tm.s.indexOf('<text'); g += k >= 0 ? Tm.s.slice(0, k) : Tm.s; labs += k >= 0 ? Tm.s.slice(k) : ''; });
    // the taps (Try it)
    if (V.taps) Ts.forEach((Tm, i) => { g += `<rect data-th="${i}" x="${xs[i] - 46}" y="${f2(yt - 60)}" width="${tri ? 112 : 140}" height="${f2(yb - yt + 150)}" fill="transparent" aria-label="Thermometer ${esc(V.items[i].name)}"/>`; });
    // the names (A, B; a), b), c); or the numbers given, in yellow)
    V.items.forEach((it, i) => { g += it.num ? chip(xs[i], 30, it.name, C.y, C.ye, { w: Math.max(52, wOf(it.name, 24) + 24), sz: 24, h: 40 }) : T(xs[i], 30, it.name, { sz: 30 }); });
    if (V.ring != null) { const i = V.ring, x = xs[i]; g += grp('ring', `<path d="${RR(x - 34, 6, 68, 48, 14)}" fill="none" stroke="${C.bl}" stroke-width="5"/>`); }
    // the readings: yellow chips (A beside its tube, B on the right; 3: under the names)
    if (V.vals) {
      let s = '';
      V.items.forEach((it, i) => {
        if (it.num) return;
        const t = fmt(it.v) + (V.deg ? '' : ''), w = Math.max(46, wOf(t, 20) + 22);
        if (tri) s += chip(xs[i], 70, t + ' °C', C.y, C.ye, { w: w + 34, sz: 19, h: 32 });
        else if (i === 0) s += chip(Math.max(w / 2 + 4, xs[0] - 48), Y(it.v) - 24, t, C.y, C.ye, { w, sz: 20, h: 32 });
        else s += `<line x1="292" y1="${f2(Y(it.v))}" x2="${370 - w / 2}" y2="${f2(Y(it.v))}" stroke="${C.ye}" stroke-width="3"/>` + chip(370, Y(it.v), t, C.y, C.ye, { w, sz: 20, h: 32 });
      });
      g += grp('vals', s);
    }
    // the dashed level line at the lower of the two (or the lowest / highest of 3), and the green arrow to the other
    if (V.level != null) {
      const y = Y(V.level), x1 = xs[0] - 24, x2 = xs[n - 1] + 28;
      g += grp('lvl', `<line x1="${x1}" y1="${f2(y)}" x2="${x2}" y2="${f2(y)}" stroke="${C.bl}" stroke-width="4" stroke-dasharray="9 7" stroke-linecap="round"/>`);
    }
    g += labs;
    if (V.rise) { const { i, a, b } = V.rise, x = xs[i] - 36; if (Math.abs(Y(a) - Y(b)) > 16) g += grp('rise', arrow(x, Y(a) - 4, x, Y(b) + 1, { c: C.ge, w: 6, head: 14 })); }
    // the result box on the right ("B is warmer")
    if (V.box && !tri) {
      const l1 = V.box[0], l2 = V.box[1], w = Math.max(92, wOf(l1, 20) + 18, wOf(l2, 19) + 18), x = DW0 - 3 - w / 2;
      const hi = Math.max(...V.items.map(it => it.v)), lo = Math.min(...V.items.map(it => it.v)), chipY = V.vals ? Y(V.items[1].v) : -999;
      const want = Y((sc.min + lo) / 2);
      const mids = range(r6(sc.min + sc.lab / 2), sc.max, sc.lab).map(Y).filter(y => y > 110 && y < yb + 30 && Math.abs(y - chipY) > 62);
      let by = mids.length ? mids.reduce((a, y) => Math.abs(y - want) < Math.abs(a - want) ? y : a, mids[0]) : clamp(want, 120, yb + 30); void hi;
      g += grp('box', `<path d="${RR(x - w / 2, by - 40, w, 80, 14)}" fill="#fff" stroke="${C.bl}" stroke-width="4"/>` + T(x, by - 14, l1, { sz: 20, c: C.bl }) + T(x, by + 14, l2, { sz: 19, c: C.bl }));
    }
    if (V.hint) { const fs = wOf(V.hint, 19) > 380 ? 16 : 19, w = Math.min(430, wOf(V.hint, fs) + 40), y = H - (bot || 0) + 25; g += grp('hint', `<path d="${RR(DW0 / 2 - w / 2, y - 21, w, 42, 21)}" fill="${C.hint}" stroke="${C.hinte}" stroke-width="3"/>` + T(DW0 / 2, y, V.hint, { sz: fs, c: C.hintt, w: 700 })); }
    g += tri ? '' : sun(378, 60, 0.85);
    if (sc.min < 0 || V.cold) g += flake(tri ? 410 : 392, Math.min(H - 30, yb + 74), 0.9);
    return g;
  }
  // the step card at the bottom of the picture (Try it): a hand, the step's words and a hint
  function cardSVG(card, done) {
    if (!card || !(card[0] || card[1])) return { h: 0, g: () => '' };
    const x = 8, w = DW0 - 16, f1 = 20, f2s = 19, tx = x + 66, max = x + w - tx - 12;
    const wrap = (t, fs) => { const ws = String(t).split(' '), out = []; let cur = ''; ws.forEach(wd => { if (wOf((cur + ' ' + wd).trim(), fs) > max && cur) { out.push(cur); cur = wd; } else cur = (cur + ' ' + wd).trim(); }); if (cur) out.push(cur); return out; };
    const L1 = card[0] ? wrap(card[0], f1) : [], L2 = card[1] ? wrap(card[1], f2s) : [], h = 22 + L1.length * f1 * 1.3 + L2.length * f2s * 1.3;
    return { h: h + 14, g: Hh => {
      const y = Hh - h - 8;
      let g = `<rect class="th-card" x="${x}" y="${f2(y)}" width="${w}" height="${f2(h)}" rx="12" pointer-events="none"/><rect class="th-cardbar" x="${x}" y="${f2(y)}" width="6" height="${f2(h)}" rx="3" pointer-events="none"/>`;
      const cr = 21, ccx = x + 14 + cr;
      g += `<circle cx="${ccx}" cy="${f2(y + h / 2)}" r="${cr}" fill="${C.bl}" pointer-events="none"/>`;
      g += done ? T(ccx, y + h / 2 + 1, '✓', { sz: 24, c: '#fff' }) : `<g pointer-events="none">${hand(ccx - 4, y + h / 2 - 13, 0.21, 0, { skin: '#fff', skinD: '#D5E2F4', line: '#fff', cuff: '#FFD34D', shine: C.bl })}</g>`;
      let yy = y + 11;
      L1.forEach(t => { g += T(tx, yy + f1 * 0.65, t, { sz: f1, a: 'start', w: 700, c: done ? C.bl : C.ink }); yy += f1 * 1.3; });
      L2.forEach(t => { g += T(tx, yy + f2s * 0.65, t, { sz: f2s, a: 'start', w: done ? 800 : 700, c: done ? C.bk : C.bl }); yy += f2s * 1.3; });
      return g;
    } };
  }
  const ariaOf = V => V.look === 'cmp' ? `${V.items.length} thermometers` : `A thermometer from ${fmt(V.sc.min)} to ${fmt(V.sc.max)}`;
  function svgOf(V, H, card) {
    const cd = card || { h: 0, g: () => '' }, ox = (W - DW0) / 2;
    const body = V.look === 'cmp' ? drawMany(V, H, cd.h) : drawOne(V, H, cd.h);
    return `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${esc(ariaOf(V))}"><rect class="th-mat" x="4" y="3" width="${W - 8}" height="${H - 6}" rx="16"/><g transform="translate(${f2(ox)} 0)">${body}${cd.g(H)}</g></svg>`;
  }
  // the room: 440 wide in a tall room (taller then), wider in a wide one (the picture stays in the middle)
  function roomWH(ctx, extra) {
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, ex = extra || 0;
    if (!(rm.w > 40 && rm.h > 40)) { W = DW0; return 480 + ex; }
    const ar = rm.h / rm.w, lo = 330 + ex, hi = 860 + ex, H = Math.round(DW0 * ar);
    if (H >= lo) { W = DW0; return Math.min(H, hi); }
    // a short, wide room: the thermometer as short as it reads well, the picture wider (it stays in the middle)
    W = clamp(Math.round(lo / ar), DW0, 1000); return lo;
  }
  // the smallest text the kit keeps readable: none in a short wide room (the picture fits its room, never under the card)
  const minFsOf = () => W > DW0 ? 0 : 20;

  /* ---------------- animation: new hops draw themselves (their heads and numbers pop in on landing); the red line slides
     from its old level; other new or changed parts fade in. prev: the picture (V) of the step before */
  const looks = h => h.replace(/\s(?:x|y|cx|cy|x1|x2|y1|y2|d|transform|width|height|r|rx|ry|font-size)="[^"]*"/g, '');
  const sigOf = html => { const d = document.createElement('div'); d.innerHTML = html; const o = {}; d.querySelectorAll('[data-id]').forEach(el => { o[el.dataset.id] = { h: looks(el.outerHTML), lv: el.dataset.lv }; }); return o; };
  function animate(ctx, sig, levels) {
    const svg = ctx.svg && ctx.svg(); if (!svg || RMQ() || !Element.prototype.animate) return null;
    const an = [], go = (el, kf, o) => { try { an.push(el.animate(kf, Object.assign({ duration: 420, easing: 'cubic-bezier(.3,.7,.25,1)', fill: 'backwards' }, o))); } catch (e) { /* no animation */ } };
    const fresh = [...svg.querySelectorAll('g.th-hop')].filter(g => !sig[g.dataset.id]);
    const HOP = Math.round(clamp(1800 / Math.max(1, fresh.length), 300, 520)), GAP = 80;
    fresh.forEach((g, i) => {
      const p = g.querySelector('.th-arc'), h = g.querySelector('.th-head'), d0 = i * (HOP + GAP);
      if (p && p.getTotalLength) { const L = p.getTotalLength(); go(p, [{ strokeDasharray: `${L} ${L}`, strokeDashoffset: L }, { strokeDasharray: `${L} ${L}`, strokeDashoffset: 0 }], { duration: HOP, delay: d0, easing: 'ease-in-out', fill: 'backwards' }); }
      [...g.children].filter(x => x !== p && x !== h).forEach(x => go(x, [{ opacity: 0 }, { opacity: 1 }], { duration: HOP, delay: d0 }));
      if (h) go(h, [{ opacity: 0, transform: 'scale(.3)' }, { opacity: 1, transform: 'scale(1.25)', offset: 0.7 }, { opacity: 1, transform: 'scale(1)' }], { duration: 260, delay: d0 + HOP - 40, fill: 'backwards' });
      if (h) h.style.transformBox = 'fill-box', h.style.transformOrigin = 'center';
    });
    const tHop = fresh.length ? fresh.length * (HOP + GAP) : 0;
    // the red line slides from where it was (its group moves; the bore clips it)
    svg.querySelectorAll('.th-liq').forEach(el => {
      const id = el.dataset.id, was = sig[id], L = levels && levels[id];
      if (!was || !L || L.a == null || L.b == null || same(L.a, L.b)) return;
      go(el, [{ transform: `translate(0px, ${f2(L.dy)}px)` }, { transform: 'translate(0px, 0px)' }], { duration: Math.max(700, tHop), delay: 60, easing: 'cubic-bezier(.45,.05,.3,1)' });
    });
    const late = /^(ro|box|dsum|ring|mkc|chgL|onN|chgN)$/;
    svg.querySelectorAll('[data-id]').forEach(el => {
      const id = el.dataset.id; if (el.closest('g.th-hop') || el.classList.contains('th-liq') || /^tk-|^liq-/.test(id)) return;
      const w = sig[id]; if (w && w.h === looks(el.outerHTML)) return;
      const delay = late.test(id) ? Math.max(120, tHop - (id === 'onN' || id === 'chgN' ? HOP : 0)) : 60;
      if (el.hasAttribute('data-th-pop')) go(el, [{ opacity: 0, transform: 'scale(.6)' }, { opacity: 1, transform: 'scale(1.08)', offset: 0.65 }, { opacity: 1, transform: 'scale(1)' }], { delay, duration: 380 });
      else go(el, [{ opacity: w ? 0.3 : 0, transform: w ? 'none' : 'translate(0px,8px)' }, { opacity: 1, transform: 'none' }], { delay, duration: 450 });
    });
    return { stop: () => { an.forEach(x => { try { x.finish(); } catch (e) { /* */ } }); } };
  }
  // the levels of the red lines from one picture to the next, as y moves (dy: where the new group starts)
  function levelMoves(prev, cur, H) {
    const out = {}, yb = H - 124;
    const one = (a, b, id, yt) => { if (a == null || b == null) return; const sc = cur.sc, Y = v => yb - (v - sc.min) / (sc.max - sc.min) * (yb - yt); out['liq-' + id] = { a, b, dy: Y(a) - Y(b) }; };
    if (cur.look === 'cmp') return out;
    one(prev.lv == null ? cur.sc.min - (cur.sc.max - cur.sc.min) * 0.04 : prev.lv, cur.lv == null ? cur.sc.min : cur.lv, 'm', cur.yt || 52);
    return out;
  }

  /* ---------------- the plans (Show me) */
  const Yy = x => `<span class="dm-y">${esc(x)}</span>`, Aa = x => `<span class="dm-a">${esc(x)}</span>`, Oo = x => `<span class="dm-o">${esc(x)}</span>`, Gg = x => `<span class="dm-g">${esc(x)}</span>`;
  const cp = (V, o) => Object.assign(JSON.parse(JSON.stringify(V)), o || {});
  const degU = R => R.kind === 'seq' ? '' : '°C';
  const withU = (v, R) => fmt(v) + (degU(R) ? ' ' + degU(R) : '');
  function planRead(R) {
    const sc = R.sc, v = R.v, P = R, st = [], u = degU(R), V = { look: 'read', sc, unit: u, lv: v };
    const every = same(sc.lab, sc.step), out = withU(v, R);
    const claimEnd = () => R.claim == null ? '' : R.verdict ? ` ${R.who || 'It'} is right: ${Aa('True')}.` : ` Not ${fmt(R.claim)}: ${Aa('False')}.`;
    if (every) {
      st.push({ say: 'Look at the top of the red line.', D: cp(V, { look1: v }) });
      const say = `The red line stops at ${fmt(v)}. It is ${Aa(out)}.` + claimEnd();
      st.push({ say: say + TK.EQ.end('A higher red line means it is warmer.', 'Find the top. Read the number.'), D: cp(V, { ro: v }) });
    } else {
      const J0 = P.J0, J1 = r6(J0 + sc.lab), n = P.jumps;
      st.push({ say: `Count the jumps from ${fmt(J0)} to ${fmt(J1)}: ${range(1, n, 1).join(', ')}.`, D: cp(V, { cnt: { J0 } }) });
      st.push({ say: `${fmt(J0)} to ${fmt(J1)} is ${plural(n, 'jump')}. So ${R.askMark ? Aa('1 mark = ' + fmt(sc.step)) : '1 mark = ' + fmt(sc.step)}.`, D: cp(V, { cnt: { J0 }, mk: true }) });
      let say, D = cp(V, { cnt: { J0 }, mk: true, ro: v }), why, echo;
      if (P.onLab) { say = `The red line is on the ${fmt(v)} label. It is ${Aa(out)}.`; why = 'A higher red line means it is warmer.'; echo = 'Find the top. Read the label.'; }
      else if (P.half) { say = `${fmt(v)} is the mark halfway between ${fmt(P.L0)} and ${fmt(P.L0 + sc.lab)}. It is ${Aa(out)}.`; D.half = { L0: P.L0, v }; why = `${fmt(P.L0)} and ${fmt(sc.step)} more is ${fmt(v)}. ${fmt(v)} and ${fmt(sc.step)} more is ${fmt(P.L0 + sc.lab)}.`; echo = 'Halfway between the labels.'; }
      else { const pts = range(r6(P.L0 + sc.step), v, sc.step); say = `From ${fmt(P.L0)}, count on by ${fmt(sc.step)}: ${pts.map(x => Gg(fmt(x))).join(', ')}. It is ${Aa(out)}.`; D.on = { a: P.L0, b: v }; why = `${fmt(J0)} to ${fmt(J1)} is ${plural(n, 'jump')}. So each mark is ${fmt(sc.step)}.`; echo = 'Find one mark. Then count up.'; }
      if (R.claim != null) { why = R.verdict ? `The red line is at ${fmt(v)}, as ${R.who || 'they'} said.` : `Each mark is ${fmt(sc.step)}. The red line is at ${fmt(v)}, not ${fmt(R.claim)}.`; echo = 'Find one mark. Then count up.'; }
      st.push({ say: say + claimEnd() + TK.EQ.end(why, echo), D });
    }
    const ansT = R.claim != null ? (R.verdict ? 'True' : 'False') : out;
    const eq = done => R.claim != null ? `${esc(R.who || 'It')}: ${TK.EQ.g(fmt(R.claim))}${esc(u ? ' ' + u : '')}?${TK.EQ.a(ansT, done)}`
      : R.askMark ? `1 mark =${TK.EQ.a(fmt(sc.step), done)}<span class="eq-op">,</span>${TK.EQ.a(fmt(v), done)}${esc(u ? ' ' + u : '')}` : `It is${TK.EQ.a(fmt(v), done)}${esc(u ? ' ' + u : '')}`;
    // Try it: the mark value (when the marks have no labels), the temperature, True / False
    const picks = [];
    if (!every) picks.push({ k: 'mark', label: '1 mark', ans: sc.step, choices: markChoices(sc), lab: x => `1 mark = ${fmt(x)}`, ask: `What is 1 mark worth? Count the jumps from ${fmt(J0of(R))} to ${fmt(r6(J0of(R) + sc.lab))}.` });
    picks.push({ k: 'read', label: 'It is', ans: v, choices: readChoices(R), lab: x => withU(x, R), ask: 'Read the top of the red line. Pick the temperature.' });
    if (R.claim != null) picks.push({ k: 'tf', label: 'True or false', ans: R.verdict ? 'True' : 'False', choices: ['True', 'False'], lab: x => x, ask: `${R.who || 'It'} says ${withU(R.claim, R)}. True or false?` });
    return { kind: 'read', steps: st, eq, tr: { mode: 'pick', picks, base: { look: 'read', sc, unit: u, lv: v } } };
  }
  const J0of = R => R.J0 != null ? R.J0 : R.sc.min;
  function markChoices(sc) { const out = [sc.step]; [1, 2, 5, 10].concat([sc.step * 2, sc.lab]).forEach(x => { if (out.length < 3 && !out.some(y => same(x, y)) && x > 0) out.push(x); }); return out.sort((a, b) => a - b); }
  function readChoices(R) {
    const sc = R.sc, v = R.v, out = [v];
    if (R.L0 != null && R.n > 0 && !same(sc.step, 1)) out.push(r6(R.L0 + R.n));   // each mark counted as 1
    if (R.claim != null) out.push(R.claim);
    [v + sc.step, v - sc.step].forEach(x => { if (out.length < 3 && x >= sc.min && x <= sc.max) out.push(r6(x)); });
    return [...new Set(out)].slice(0, 3).sort((a, b) => a - b);
  }
  function planColor(R) {
    const sc = R.sc, v = R.v, st = [], V = { look: 'color', sc, unit: '°C', lv: null };
    if (R.onLab) {
      st.push({ say: `Find ${Yy(fmt(v))} on the scale.`, D: cp(V, { find: [v] }) });
      st.push({ say: `Start at the bulb. Color up to ${Aa(fmt(v))}.` + TK.EQ.end(`The top of the red line shows the temperature: ${fmt(v)} °C.`, `Start at the bulb. Color up to ${fmt(v)}.`), D: cp(V, { find: [v], lv: v, up: v, ro: v }) });
    } else if (R.half) {
      const L1 = r6(R.L0 + sc.lab);
      st.push({ say: `Find ${fmt(R.L0)} and ${fmt(L1)} on the scale. ${Yy(fmt(v))} is between them.`, D: cp(V, { find: [R.L0, L1] }) });
      st.push({ say: `${fmt(v)} is the mark halfway between ${fmt(R.L0)} and ${fmt(L1)}.`, D: cp(V, { half: { L0: R.L0, v } }) });
      st.push({ say: `Start at the bulb. Color up to ${Aa(fmt(v))}.` + TK.EQ.end(`${fmt(R.L0)} and ${fmt(sc.step)} more is ${fmt(v)}. ${fmt(v)} and ${fmt(sc.step)} more is ${fmt(L1)}.`, `Start at the bulb. Color up to ${fmt(v)}.`), D: cp(V, { half: { L0: R.L0, v }, lv: v, up: v, ro: v }) });
    } else {
      const pts = range(r6(R.L0 + sc.step), v, sc.step);
      st.push({ say: `Find ${fmt(R.L0)} on the scale. Each mark is ${fmt(sc.step)}.`, D: cp(V, { find: [R.L0] }) });
      st.push({ say: `From ${fmt(R.L0)}, count on by ${fmt(sc.step)}: ${pts.map(x => Gg(fmt(x))).join(', ')}.`, D: cp(V, { on: { a: R.L0, b: v } }) });
      st.push({ say: `Start at the bulb. Color up to ${Aa(fmt(v))}.` + TK.EQ.end(`Each mark is ${fmt(sc.step)}. ${fmt(v)} is ${plural(R.n, 'mark')} past ${fmt(R.L0)}.`, `Start at the bulb. Color up to ${fmt(v)}.`), D: cp(V, { lv: v, up: v, ro: v }) });
    }
    return { kind: 'color', steps: st, eq: done => `Color to ${TK.EQ.g(fmt(v))} °C${done ? '<span class="eq-op">✓</span>' : ''}`, tr: { mode: 'drag', from: null, target: v, card: `Drag the top of the red line up to ${fmt(v)}. It stops on each mark.`, base: { look: 'try', sc, unit: '°C' } } };
  }
  function planChange(R) {
    const sc = R.sc, { v, b, d, up } = R, st = [], V = { look: 'change', sc, unit: '°C', lv: v, start: v }, nm = Math.round(d / sc.step);
    const mkPx = 304 / Math.round((sc.max - sc.min) / sc.step), hops = nm <= 10;
    const word = up ? 'warmer' : 'colder', dirW = up ? 'up' : 'down';
    st.push({ say: `It is ${Yy(fmt(v) + ' °C')}. The red line is at ${fmt(v)}.`, D: cp(V) });
    st.push({ say: `${up ? 'Warmer' : 'Colder'} means ${dirW}. ${Yy(fmt(d))} ${word} is ${plural(nm, 'mark')} ${dirW}${same(sc.step, 1) ? '' : ` (each mark is ${fmt(sc.step)})`}.`, D: cp(V, { chg: { a: v, b, d, up, hops: false }, ghost: v }) });
    const pts = range(r6(v + (up ? 1 : -1) * sc.step), b, (up ? 1 : -1) * sc.step);
    const say = hops && pts.length <= 10 ? `Go ${dirW} ${plural(nm, 'mark')}: ${pts.map(x => Oo(fmt(x))).join(', ')}. It is ${Aa(fmt(b) + ' °C')}.` : `${fmt(v)} ${up ? '+' : MINUS} ${fmt(d)} = ${fmt(b)}. It is ${Aa(fmt(b) + ' °C')}.`;
    st.push({ say: say + TK.EQ.end(up ? 'Warmer: the red line goes up.' : 'Colder: the red line goes down.', up ? 'Warmer goes up. Colder goes down.' : 'Colder goes down. Warmer goes up.'), D: cp(V, { chg: { a: v, b, d, up, hops }, ghost: v, lv: b, start: v, was: v, ro: b }) });
    void mkPx;
    return { kind: 'change', steps: st, eq: done => `${TK.EQ.g(fmt(v))}${TK.EQ.op(up ? '+' : '-')}${TK.EQ.g(fmt(d))}${TK.EQ.op('=')}${TK.EQ.a(fmt(b), done)}<span>°C</span>`,
      tr: { mode: 'drag', from: v, target: b, ghost: v, card: `It gets ${fmt(d)} °C ${word}. Drag the red line ${dirW} ${plural(nm, 'mark')}.`, base: { look: 'try', sc, unit: '°C' } } };
  }
  function planDiff(R) {
    const sc = R.sc, { lo, hi, d } = R, st = [];
    const ten = Math.ceil((lo + EPS) / 10) * 10, mid = !isMul(lo, 10) && ten < hi ? ten : hi, two = mid !== hi;
    const V = { look: 'diff', sc, unit: '°C', lv: hi, ghost: lo, dif: { lo, mid, hi, parts: 0 } };
    const nm = (x, p) => p ? `${p} is ${fmt(x)} °C` : `${fmt(x)} °C`;
    st.push({ say: R.plo && R.phi ? `${nm(lo, R.plo)}. ${nm(hi, R.phi)}. Count up from ${Yy(fmt(lo))} to ${Yy(fmt(hi))}.` : `Count up from ${Yy(fmt(lo))} to ${Yy(fmt(hi))}.`, D: cp(V) });
    if (two) {
      st.push({ say: `Up to ${fmt(mid)} is ${Oo(fmt(mid - lo))}.`, D: cp(V, { dif: { lo, mid, hi, parts: 1 } }) });
      st.push({ say: `Up to ${fmt(mid)} is ${Oo(fmt(mid - lo))}. Then on to ${fmt(hi)} is ${Gg(fmt(hi - mid))}. ${fmt(mid - lo)} + ${fmt(hi - mid)} = ${Aa(fmt(d))}.` + TK.EQ.end('Count on to the next ten, then on.', 'Jump to the ten. Then jump on.'), D: cp(V, { dif: { lo, mid, hi, parts: 2, sum: `${fmt(mid - lo)} + ${fmt(hi - mid)} = ${fmt(d)}` } }) });
    } else {
      st.push({ say: `From ${fmt(lo)} up to ${fmt(hi)} is ${Aa(fmt(d))}.` + TK.EQ.end('Count up from the lower number to the higher one.', 'Count up from the lower one.'), D: cp(V, { dif: { lo, mid, hi, parts: 1, sum: `${fmt(lo)} to ${fmt(hi)} = ${fmt(d)}` } }) });
    }
    return { kind: 'diff', steps: st, eq: done => `${TK.EQ.g(fmt(lo))}<span class="eq-op">to</span>${TK.EQ.g(fmt(hi))}${TK.EQ.op('=')}${TK.EQ.a(fmt(d), done)}`,
      tr: { mode: 'diff', lo, mid, hi, d, two, choices: [...new Set([d, r6(d + 10), r6(Math.max(1, d - 10)), r6(lo + hi)].filter(x => x > 0))].slice(0, 3).sort((a, b) => a - b), base: { look: 'try', sc, unit: '°C' } } };
  }
  function planCmp(R) {
    const sc = R.sc, it = R.items, w = it[R.wi], st = [], n = it.length, vs = it.map(x => x.v);
    const lo = Math.min(...vs), hi = Math.max(...vs), word = R.word, u = R.deg ? ' °C' : '';
    const V = { look: 'cmp', sc, items: it, deg: R.deg, cold: !R.high };
    const named = it.some(x => !x.num);
    const wName = w.num ? fmt(w.v) : w.name;
    const sup = /est$/.test(word);
    const cmpW = { warmer: 'warmer', hotter: 'hotter', colder: 'colder', cooler: 'cooler', greater: 'greater', bigger: 'bigger', larger: 'larger', more: 'more', higher: 'higher', less: 'less', smaller: 'smaller', lower: 'lower' }[word] || word;
    const longer = R.high ? 'longer' : 'shorter';
    if (named) {
      st.push({ say: `Read each red line: ${it.map(x => `${x.name} is ${Yy(fmt(x.v) + u)}`).join(', ')}.`, D: cp(V, { vals: true }) });
    } else {
      st.push({ say: `Show ${it.map(x => Yy(fmt(x.v))).join(' and ')} on ${n === 2 ? 'two' : 'three'} thermometers.`, D: cp(V) });
    }
    const box = n === 2 ? [`${wName} is`, sup ? word : cmpW] : null;
    const lvl = R.high ? (n === 2 ? lo : vs.filter(x => !same(x, hi)).reduce((a, b) => Math.max(a, b))) : (n === 2 ? lo : lo);
    const D2 = cp(V, { vals: named, level: lvl, ring: R.wi, box });
    if (n === 2) { const oi = 1 - R.wi; if (R.high) D2.rise = { i: R.wi, a: it[oi].v, b: w.v }; }
    let say;
    if (n === 2) say = `${named ? `${wName}’s red line` : `The red line for ${wName}`} is ${longer}. ${fmt(w.v)} is ${R.high ? 'more' : 'less'} than ${fmt(it[1 - R.wi].v)}. ${Aa(named && R.deg && sc.min < 0 ? fmt(w.v) + ' °C' : wName)} is ${sup ? word : cmpW}.`;
    else say = `The ${R.high ? 'longest' : 'shortest'} red line is ${w.name}. ${fmt(w.v)} is ${R.high ? 'the most' : 'the least'}. ${Aa(w.name + ' ' + fmt(w.v) + u)} is the ${sup ? word : word}.`;
    const why = sc.min < 0 && lo < 0 ? `${fmt(R.high ? hi : lo)} is ${R.high ? 'nearer to 0' : 'further below 0'} than ${fmt(R.high ? lo : vs.find(x => !same(x, lo)))}.` : R.high ? `The ${longer} red line is ${R.deg ? 'warmer' : 'greater'}.` : `The ${longer} red line is ${R.deg ? 'colder' : 'less'}.`;
    const echo = R.high ? (R.deg ? `${longer[0].toUpperCase() + longer.slice(1)} red line. It is warmer.` : 'Higher up is greater.') : (R.deg ? (sc.min < 0 ? 'Lower red line. It is colder.' : 'Shorter red line. It is colder.') : 'Lower down is less.');
    st.push({ say: say + TK.EQ.end(why, echo), D: D2 });
    const q = word[0].toUpperCase() + word.slice(1);
    const ansT = n === 3 ? `${w.name} ${fmt(w.v)}${u}` : wName;
    return { kind: 'cmp', steps: st, eq: done => `${esc((sup ? word : cmpW).replace(/^./, z => z.toUpperCase()))}:${TK.EQ.a(ansT, done)}`, q,
      tr: { mode: 'tap', ans: R.wi, card: `Tap the ${sup ? word : cmpW} ${n === 3 || named ? 'thermometer' : 'number'}.`, hint: R.high ? `Look again: the ${R.deg ? 'warmer' : 'greater'} one has the longer red line.` : `Look again: the ${R.deg ? 'colder' : 'smaller'} one has the shorter red line.`, base: cp(V, { vals: named }) } };
  }
  function planSeq(R) {
    const sc = R.sc, v = R.v, st = [], d = R.d, first = R.before[0], last = R.last;
    const V = { look: 'seq', sc, unit: '', lv: last, noLab: [v], seqD: d };
    const cnt = R.before.map(fmt).join(', ');
    st.push({ say: `Count up the marks: ${cnt}. Each jump is ${fmt(d)}.`, D: cp(V, { seqOn: R.before.length > 1 ? { a: first, b: last } : null }) });
    st.push({ say: `${fmt(last)} and ${fmt(d)} more is ${Aa(fmt(v))}.` + TK.EQ.end(`Each mark is ${fmt(d)} more.`, `Count on ${fmt(d)} more each time.`), D: cp(V, { seqOn: R.before.length > 1 ? { a: first, b: last } : null, seqHop: { a: last, b: v }, lv: v, noLab: [], ro: v, roT: fmt(v) }) });
    return { kind: 'seq', steps: st, eq: done => R.vals.map((x, i) => i === R.gap ? TK.EQ.a(fmt(v), done) : Math.abs(i - R.gap) === 1 ? TK.EQ.g(fmt(x)) : '').filter(Boolean).join('<span class="eq-op">,</span>'),
      tr: { mode: 'drag', from: last, target: v, noLab: [v], card: `Drag the red line up to the next number after ${fmt(last)}.`, base: { look: 'try', sc, unit: '' } } };
  }
  function planOf(s, P) {
    const R = readProb(s, P); if (!R) return null;
    const p = R.kind === 'read' ? planRead(R) : R.kind === 'color' ? planColor(R) : R.kind === 'change' ? planChange(R) : R.kind === 'diff' ? planDiff(R) : R.kind === 'cmp' ? planCmp(R) : planSeq(R);
    p.R = R; return p;
  }
  /* ---------------- Show me's plain picture (Tim, 22 Dec: big and clear, few marks; no sun, snow, shine or shadow).
     It draws the same step data (look, lv, cnt, on, half, chg, dif, seq, cmp) as svgOf; Try it keeps its own picture. */
  const SM = window.AwsajSM, P_ = { ink: '#1d2733', bl: '#1857b8', or: '#e07a1f', gr: '#1e8a4c', red: '#d92d20', ye: '#b8860b' };
  function plainOf(D) {
    const sc = D.sc, tx = (t, x, y, fs, c, an, dt) => `<text x="${f2(x)}" y="${f2(y + 1)}" font-size="${fs}" font-weight="800" fill="${c || P_.ink}" text-anchor="${an || 'middle'}" dominant-baseline="middle"${dt || ''}>${esc(t)}</text>`;
    const chipP = (t, x, y, fs, fl, st, dt) => { const w = String(t).length * fs * 0.58 + 22; return `<g${dt || ''}><rect x="${f2(x - w / 2)}" y="${f2(y - fs * 0.7)}" width="${f2(w)}" height="${f2(fs * 1.4)}" rx="9" fill="${fl}" stroke="${st}" stroke-width="4"/>${tx(t, x, y, fs, fl === '#fff' ? st : P_.ink)}</g>`; };
    const cmp = D.look === 'cmp', T0 = cmp ? 76 : 30, B0 = 262, Y = v => B0 - (v - sc.min) / (sc.max - sc.min) * (B0 - T0), nL = Math.round((sc.max - sc.min) / sc.lab), nS = Math.round((sc.max - sc.min) / sc.step), gapL = (B0 - T0) / nL, HH = 340;
    // one thermometer at cx: glass, red line, marks and numbers on its right
    const th = (cx, lv, id, win) => {
      const tw = 40, fs = Math.min(cmp ? 24 : 27, gapL * 0.95), ev = gapL < 19 ? 2 : 1, top = T0 - 18; let g = '';
      g += `<path d="M${cx - tw / 2} ${B0 + 14}V${top}a${tw / 2} 14 0 0 1 ${tw} 0V${B0 + 14}" fill="#fff" stroke="${win ? P_.bl : P_.ink}" stroke-width="${win ? 9 : 5}"/><circle cx="${cx}" cy="${B0 + 38}" r="33" fill="${P_.red}" stroke="${win ? P_.bl : P_.ink}" stroke-width="${win ? 9 : 5}"/>`;
      const y = lv == null ? B0 + 10 : Y(lv); g += `<rect class="th-liq" data-liq="${id}" x="${cx - 10}" y="${f2(y)}" width="20" height="${f2(B0 + 24 - y)}" fill="${P_.red}"/>`;
      for (let k = 0; k <= nS; k++) { const v = r6(sc.min + k * sc.step), mj = isMul(r6(v - sc.min), sc.lab), yy = Y(v), x = cx + tw / 2 + 5; g += `<line x1="${x}" y1="${f2(yy)}" x2="${x + (mj ? 28 : 17)}" y2="${f2(yy)}" stroke="${P_.ink}" stroke-width="${mj ? 5 : 3}"/>`;
        if (mj && Math.round((v - sc.min) / sc.lab) % ev === 0) { const q = (D.noLab || []).some(z => same(z, v)), hl = (D.find || []).some(z => same(z, v)) ? ['#fde68a', P_.ye] : D.half && (same(v, D.half.L0) || same(v, D.half.L0 + sc.lab)) ? ['#cdeedb', P_.gr] : null, t = q ? '?' : fmt(v); if (hl) { const w = t.length * fs * 0.58 + 14; g += `<rect data-hl="1" x="${x + 32}" y="${f2(yy - fs * 0.6)}" width="${f2(w)}" height="${f2(fs * 1.2)}" rx="7" fill="${hl[0]}" stroke="${hl[1]}" stroke-width="3"/>`; } g += tx(t, x + 39, yy, fs, q ? P_.or : P_.ink, 'start'); } }
      return g;
    };
    let g = '';
    if (cmp) {
      const n = D.items.length, gp = 600 / n; D.items.forEach((it, i) => { const cx = gp * i + gp / 2 - 34, w = D.ring === i, t = it.num ? fmt(it.v) : it.name; g += `<g data-t="${i}">${th(cx, it.v, i, w)}` + tx(t, cx, 20, 32, w ? P_.bl : P_.ink) + (D.vals ? chipP(fmt(it.v) + (D.deg ? ' °C' : ''), cx + (n > 2 ? 84 : 105), B0 + 42, n > 2 ? 21 : 27, '#fde68a', P_.ye, ' data-vl="1"') : '') + '</g>'; });
      if (D.level != null) g += `<line data-lvl="1" x1="16" y1="${f2(Y(D.level))}" x2="584" y2="${f2(Y(D.level))}" stroke="${P_.gr}" stroke-width="6" stroke-dasharray="14 9"/>`;
    } else {
      const cx = 280, L = cx - 34, arcs = (a, b, st, c, nums, k0) => { const s = b > a ? 1 : -1, n = Math.round(Math.abs(b - a) / st), h = Math.abs(Y(a + st) - Y(a)); let o = ''; for (let i = 0; i < n; i++) { const p = Y(a + s * i * st), q = Y(a + s * (i + 1) * st); o += `<g class="th-hop" data-hop="${(k0 || 0) + i}"><path class="th-arc" d="M${L} ${f2(p)}Q${L - 44} ${f2((p + q) / 2)} ${L - 2} ${f2(q)}" fill="none" stroke="${c}" stroke-width="5"/><circle cx="${L - 1}" cy="${f2(q)}" r="${f2(Math.min(8, h * 0.3))}" fill="${c}"/>${nums && h > 17 ? tx(String(i + 1), L - 42, (p + q) / 2, Math.min(24, h), c) : ''}</g>`; } return o; };
      g += th(cx, D.lv, 'm');
      if (D.ghost != null) g += `<line data-gh="1" x1="${cx - 60}" y1="${f2(Y(D.ghost))}" x2="${cx + 40}" y2="${f2(Y(D.ghost))}" stroke="${P_.ink}" stroke-width="4" stroke-dasharray="9 6"/>`;
      if (D.look === 'change') g += chipP(fmt(D.start) + ' °C', 120, Y(D.start), 27, '#fde68a', P_.ye);
      if (D.look1 != null) g += `<circle data-hl="1" cx="${cx}" cy="${f2(Y(D.look1))}" r="24" fill="none" stroke="${P_.or}" stroke-width="6"/>`;
      if (D.cnt) { const n = Math.round(sc.lab / sc.step), h = gapL / n, x = cx + 112; for (let i = 0; i < n; i++) { const yy = Y(D.cnt.J0 + (i + 1) * sc.step); g += `<g data-bx="${i}"><rect x="${x}" y="${f2(yy + 1)}" width="42" height="${f2(h - 2)}" fill="${i % 2 ? '#ffe9d3' : '#ffd8b5'}" stroke="${P_.or}" stroke-width="3"/>${h > 13 ? tx(String(i + 1), x + 21, yy + h / 2, f2(Math.min(26, h * 0.98))) : ''}</g>`; } if (D.mk) g += chipP(`1 mark = ${fmt(sc.step)}`, x + 134, Y(D.cnt.J0 + sc.lab / 2), 24, '#ffd8b5', P_.or, ' data-mk="1"'); }
      if (D.on) g += arcs(D.on.a, D.on.b, sc.step, P_.gr, 1); if (D.half) g += `<circle data-hf="1" cx="${cx - 34}" cy="${f2(Y(D.half.v))}" r="10" fill="${P_.gr}"/>`;
      if (D.chg) { const c = D.chg; if (c.hops) g += arcs(c.a, c.b, sc.step, P_.or, 1); const y1 = Y((c.a + c.b) / 2); g += chipP(`${fmt(c.d)} ${c.up ? 'warmer' : 'colder'}`, 108, Math.max(24, Math.abs(y1 - Y(c.a)) < 42 ? Y(c.a) + (c.up ? -46 : 46) : y1), 25, '#ffd8b5', P_.or, ' data-hl="1"'); }
      if (D.dif) { const f = D.dif, sg = (p, q, c, i) => `<g data-hop="${i}"><rect x="${L - 26}" y="${f2(Y(q) + 1)}" width="18" height="${f2(Y(p) - Y(q) - 2)}" fill="${c}"/>${tx('+ ' + fmt(r6(q - p)), L - 38, (Y(p) + Y(q)) / 2, 27, c === P_.or ? '#a34f00' : c, 'end')}</g>`; if (f.parts > 0) g += sg(f.lo, f.mid, P_.or, 0); if (f.parts > 1) g += sg(f.mid, f.hi, P_.gr, 1); [f.lo, f.hi].forEach(v => { g += chipP(fmt(v) + ' °C', 90, Y(v), 25, '#fde68a', P_.ye); }); if (f.sum) g += chipP(f.sum, 484, 60, 28, '#fff', P_.bl, ' data-ro="1"'); }
      if (D.seqOn) g += arcs(D.seqOn.a, D.seqOn.b, D.seqD, P_.or, 0); if (D.seqHop) g += arcs(D.seqHop.a, D.seqHop.b, D.seqD, P_.gr, 0, 9);
      if (D.ro != null) g += `<line x1="${cx + 100}" y1="${f2(Y(D.ro))}" x2="${cx + (D.cnt ? 158 : 130)}" y2="${f2(Y(D.ro))}" stroke="${P_.bl}" stroke-width="4" data-ro="1"/>` + chipP(fmt(D.ro) + (D.unit ? ' ' + D.unit : ''), cx + 206, D.mk ? Math.min(Y(D.ro), Y(D.cnt.J0 + sc.lab / 2) - 48) < 30 ? Math.max(30, Y(D.ro)) : Math.abs(Y(D.ro) - Y(D.cnt.J0 + sc.lab / 2)) < 46 ? Y(D.cnt.J0 + sc.lab / 2) - 48 : Y(D.ro) : Y(D.ro), 32, '#fff', P_.bl, ' data-ro="1"');
    }
    return `<svg viewBox="0 0 600 ${HH}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Thermometer">${g}</svg>`;
  }
  // the red line rises or falls from where it was; marks, jumps and numbers come one by one
  const plainMo = (D, w0) => (q, svg) => {
    const F = t => [...svg.querySelectorAll(t)], sc = D.sc, h = v => 24 + (v - sc.min) / (sc.max - sc.min) * (D.look === 'cmp' ? 186 : 232), rise = (e, k, wi) => { e.style.transformBox = 'fill-box'; e.style.transformOrigin = '50% 100%'; q.to(e, [{ transform: `scaleY(${k})` }, { transform: 'scaleY(1)' }], { ms: 1400, with: wi }); };
    if (D.look === 'cmp') { if (D.ring != null) return q.draw(F('[data-lvl]'), { ms: 900 }).light(F(`[data-t="${D.ring}"]`)); F('[data-liq]').forEach((e, i) => rise(e, 24 / h(D.items[i].v), i > 0)); return q.fade(F('[data-vl]')); }
    const mv = D.lv != null && w0 !== undefined && !same(w0 == null ? sc.min - 1 : w0, D.lv);
    if (mv) { const e = F('[data-liq]')[0]; const hp = D.chg && D.chg.hops; if (hp) { q.draw(F('.th-arc'), { gap: 350 }); q.appear(F('.th-hop circle, .th-hop text'), { gap: 180, with: true }); } rise(e, w0 == null ? 14 / h(D.lv) : h(w0) / h(D.lv), !!hp); if (D.seqHop) q.appear(F('[data-hop="9"]')); return q.fade(F('[data-ro]')); }
    if (D.cnt && !D.mk) return q.appear(F('[data-bx]'), { gap: 380 }); if (D.mk && D.ro == null) return q.fade(F('[data-mk]')); if (D.on) q.appear(F('[data-hop]'), { gap: 420 }); if (D.dif && D.dif.parts) q.appear(F(`[data-hop="${D.dif.parts - 1}"]`), { gap: 420 }); if (D.seqOn && !D.seqHop) q.appear(F('[data-hop]'), { gap: 420 });
    if (D.half) q.appear(F('[data-hf]')); if (D.ro != null || D.dif && D.dif.sum) return q.fade(F('[data-ro]')); if (D.find || D.look1 != null || D.chg) q.appear(F('[data-hl]'), { gap: 400 }); else if (!D.on && !D.half && !D.dif && !D.seqOn) rise(F('[data-liq]')[0], 14 / h(D.lv == null ? sc.min : D.lv), false); return q;
  };
  const frameSteps = list => list.map((x, i) => {
    const j = JSON.stringify(x.D), prev = i ? list[i - 1].D : null;
    return { say: x.say, run: S => { S.dm = JSON.parse(j); }, anim: prev ? ctx => { const H = ctx._dmH || 480; const sig = sigOf(svgOf(prev, H)); return animate(ctx, sig, levelMoves(prev, x.D, H)); } : null };
  });
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    try { ctx._P = P; } catch (e) { /* the problem as read (tests) */ }
    let p = null; try { p = planOf(S0, P); } catch (e) { p = null; }
    try { ctx._th = p; } catch (e) { /* */ }
    if (!p || p.steps.length < 2 || p.steps.length > 6 || p.steps.some(x => /NaN|undefined/.test(x.say))) { try { ctx._th = null; } catch (e) { /* */ } return null; }
    const plainS = SM && SM.demo ? list => list.map((x, i) => ({ say: x.say, run: S => { S.dm = JSON.parse(JSON.stringify(x.D)); }, mo: plainMo(x.D, i ? (list[i - 1].D.lv == null ? null : list[i - 1].D.lv) : undefined) })) : frameSteps;
    const out = {
      kind: p.kind, steps: plainS(p.steps), tr: p.tr,
      eq: done => {
        const tryM = ctx.mode === 'try', s = ctx.s || S0, on = done || (tryM && (!!s.all || !!(s.tr && s.tr.done)));
        const h = p.eq(on), len = h.replace(/<[^>]+>/g, '').length, k = (len > 17 ? Math.max(0.6, 17 / len) : 1) * (p.kind === 'seq' ? 1 : p.R.askMark ? 0.84 : p.R.claim != null ? 0.86 : 1), kn = len > 12 ? Math.max(0.55, 12 / len) : 1;
        return `<span class="th-eq" style="--k:${k.toFixed(2)};--kn:${kn.toFixed(2)}">${h}</span>`;
      },
    };
    return SM && SM.demo ? Object.assign(SM.demo(ctx, out) || {}, { tr: p.tr }) : out;
  }

  /* ---------------- Try it */
  const freshTr = () => ({ st: 1, done: false, hint: '', lv: null, picked: {} });
  const snapV = (s, v) => clamp(r6(s.min + Math.round((v - s.min) / s.step) * s.step), s.min, s.max);
  // the hint for a red line that stops on the wrong mark
  function hintFor(at, target, sc) {
    const k = Math.round((target - at) / sc.step), dir = k > 0 ? 'up' : 'down', m = Math.abs(k);
    if (m <= 2) return `${fmt(at)} is close. Go ${dir} ${m} more mark${m === 1 ? '' : 's'}.`;
    return `Find ${fmt(target)} on the scale. Go ${dir}.`;
  }
  // what Try it draws now: { V, card, step, pick }
  function tryView(ctx) {
    const s = ctx.s, p = ctx._th, fin = !!s.all || s.tr.done, sc = Object.assign(scaleOf(s), { lab: p ? p.R.sc.lab : s.lab });
    const lvNow = ctx._dragLv != null ? ctx._dragLv : s.tr.lv;
    if (!p) {
      const lv = lvNow != null ? lvNow : s.v != null ? s.v : s.min;
      return { V: { look: 'try', sc, unit: s.unit || '°C', lv, handle: true, bubble: true }, card: ['Drag the top of the red line.', 'It stops on each mark.'], free: true };
    }
    const tr = p.tr;
    if (tr.mode === 'pick') {
      const n = tr.picks.length, i = fin ? n : Math.min(s.tr.st, n) - 1, pk = tr.picks[Math.min(i, n - 1)];
      const V = cp(tr.base, {});
      if (fin) { V.ro = p.R.v; }
      const card = fin ? ['Yes!', p.R.claim != null ? `It is ${withU(p.R.v, p.R)}. ${p.R.verdict ? 'True' : 'False'}.` : `It is ${withU(p.R.v, p.R)}.`]
        : [`Step ${i + 1} of ${n}: ${pk.ask}`, 'Pick under the picture.'];
      return { V, card, step: fin ? 0 : i + 1, pick: fin ? null : pk };
    }
    if (tr.mode === 'tap') {
      const V = cp(tr.base, { taps: !fin });
      if (fin) Object.assign(V, p.steps[p.steps.length - 1].D, { taps: false });
      if (s.tr.hint && !fin) V.hint = s.tr.hint;
      return { V, card: fin ? ['Yes!', `${p.R.items[p.R.wi].num ? fmt(p.R.items[p.R.wi].v) : p.R.items[p.R.wi].name} is ${p.R.word}.`] : ['Step 1 of 1: ' + tr.card, ''], step: fin ? 0 : 1 };
    }
    // drag: colour to, warmer / colder, a counting pattern; the difference (2 drags, then pick)
    const from = tr.mode === 'diff' ? tr.lo : tr.from;
    let lv = lvNow != null ? lvNow : from;
    const V = cp(tr.base, { lv, handle: !fin && !(tr.mode === 'diff' && s.tr.st >= (tr.two ? 3 : 2)), bubble: true, noLab: tr.noLab && !fin ? tr.noLab : [] });
    if (tr.ghost != null || tr.mode === 'diff') V.ghost = tr.mode === 'diff' ? tr.lo : tr.ghost;
    if (tr.mode === 'diff') {
      const st = fin ? 9 : s.tr.st, total = tr.two ? 3 : 2;
      if (st >= 2) V.dif = { lo: tr.lo, mid: tr.mid, hi: tr.hi, parts: st >= 3 || !tr.two ? 2 : 1 };
      if (st >= 2 && tr.two && st < 3) V.dif.parts = 1;
      if (fin) V.dif = { lo: tr.lo, mid: tr.mid, hi: tr.hi, parts: 2, sum: tr.two ? `${fmt(tr.mid - tr.lo)} + ${fmt(tr.hi - tr.mid)} = ${fmt(tr.d)}` : `${fmt(tr.lo)} to ${fmt(tr.hi)} = ${fmt(tr.d)}` };
      if (s.tr.hint && !fin) V.hint = s.tr.hint;
      const card = fin ? ['Yes!', `${fmt(tr.lo)} to ${fmt(tr.hi)} is ${fmt(tr.d)} °C.`]
        : st === 1 && tr.two ? [`Step 1 of ${total}: drag the red line up to the next ten.`, `From ${fmt(tr.lo)} up to ${fmt(tr.mid)}.`]
          : st < total ? [`Step ${st} of ${total}: drag on up to ${fmt(tr.hi)}.`, tr.two ? `${fmt(tr.lo)} to ${fmt(tr.mid)} is ${fmt(tr.mid - tr.lo)}.` : '']
            : [`Step ${total} of ${total}: how much ${p.R.up ? 'warmer' : 'colder'}? Pick under the picture.`, tr.two ? `Add the jumps: ${fmt(tr.mid - tr.lo)} + ${fmt(tr.hi - tr.mid)}` : `Count from ${fmt(tr.lo)} to ${fmt(tr.hi)}.`];
      if (!fin && st >= total) { V.lv = tr.hi; V.handle = false; }
      return { V, card, step: fin ? 0 : st, pick: !fin && st >= total ? { k: 'diff', label: 'How much', ans: tr.d, choices: tr.choices, lab: x => fmt(x) + ' °C' } : null };
    }
    if (fin) { V.lv = tr.target; V.ro = tr.target; V.handle = false; V.bubble = false; if (p.kind === 'seq') V.roT = fmt(tr.target); }
    if (s.tr.hint && !fin) V.hint = s.tr.hint;
    if (!fin && s.tr.lv == null && ctx._dragLv == null) V.hand = true;
    const card = fin ? ['Yes!', p.kind === 'seq' ? `${fmt(tr.target)} comes next.` : `It is ${fmt(tr.target)} °C.`] : ['Step 1 of 1: ' + tr.card, ''];
    return { V, card, step: fin ? 0 : 1 };
  }
  function drawTry(ctx) {
    const s = ctx.s, Y = tryView(ctx), fin = !!s.all || s.tr.done;
    const cd = cardSVG(Y.card, fin && !Y.free);
    // room for the hint above the card (drag the red line, tap a thermometer), so nothing moves when a hint comes
    if (Y.V && (Y.V.look === 'try' || Y.V.taps || Y.V.hint)) cd.h += 50;
    const H = roomWH(ctx, cd.h);
    ctx.v.box.innerHTML = svgOf(Y.V, H, cd);
    ctx._tryY = Y; ctx._tryH = H; ctx._tryCd = cd;
    ctx.minFs = minFsOf(); size(ctx, W, H);
  }
  // the y on the picture -> a value on the scale (Try it's single thermometer)
  function valAt(ctx, y) {
    const s = ctx.s, H = ctx._tryH || 480, cd = ctx._tryCd || { h: 0 }, yt = 52, yb = H - 124 - cd.h;
    return snapV(s, s.min + (yb - y) / (yb - yt) * (s.max - s.min));
  }
  // a level the class set (a drop or a tap): right, or a gentle hint
  function setLevel(ctx, v) {
    const s = ctx.s, p = ctx._th;
    if (!p) return ctx.act(() => { s.tr.lv = v; });
    const tr = p.tr; if (s.tr.done || s.all) return;
    if (tr.mode === 'diff') {
      const target = s.tr.st === 1 && tr.two ? tr.mid : tr.hi;
      if ((tr.two ? s.tr.st >= 3 : s.tr.st >= 2)) return;
      return ctx.act(() => { s.tr.lv = v; if (same(v, target)) { s.tr.st += 1; s.tr.hint = ''; } else s.tr.hint = hintFor(v, target, s); });
    }
    if (tr.mode !== 'drag') return;
    return ctx.act(() => { s.tr.lv = v; if (same(v, tr.target)) { s.tr.done = true; s.tr.hint = ''; ctx.toast(p.kind === 'seq' ? `Yes: ${fmt(v)}` : `Yes: ${fmt(v)} °C`); } else s.tr.hint = hintFor(v, tr.target, s); });
  }
  const canDrag = ctx => { const Y = ctx._tryY; return !!(Y && Y.V && Y.V.handle) && ctx.mode !== 'show' && !ctx.s.dm; };

  const def = {
    key: 'thermometer', title: 'Thermometer', icon: '🌡️', place: 'split', kit: 'Measure', headH: 0, winId: 'p-thermometer', fluid: 'both', ctrlAt: 'under',
    demo,
    winW: (ctx, AW) => Math.min(AW * 0.42, 560),
    init(cfg) {
      const n = x => (x === '' || x == null || x === '?' ? null : Number.isFinite(+x) ? +x : null);
      let min = n(cfg.min), max = n(cfg.max), step = n(cfg.step);
      if (min == null) min = 0; if (max == null || max <= min) max = min + 50; if (!(step > 0)) step = defLab(min, max, 1) >= 10 ? 5 : 1;
      if ((max - min) / step > 60) step = (max - min) / 50;
      const lab = n(cfg.lab) > 0 && isMul(n(cfg.lab), step) ? n(cfg.lab) : defLab(min, max, step);
      const v = n(cfg.value), v2 = n(cfg.value2);
      return { min, max, step, lab, labSet: n(cfg.lab) > 0, unit: typeof cfg.unit === 'string' ? cfg.unit : '°C', v: v != null ? clamp(v, min, max) : null, v2, tr: freshTr(), col: {}, rev: {} };
    },
    fix(ctx) { const s = ctx.s; if (!s.tr || typeof s.tr !== 'object') s.tr = freshTr(); if (!s.tr.picked) s.tr.picked = {}; if (!s.col) s.col = {}; if (!s.rev) s.rev = {}; },
    read: () => [],
    hasAnswer: ctx => ctx.s.v != null,
    controls(ctx) {
      const s = ctx.s, p = ctx._th, Y = ctx._tryY, fin = !!s.all || s.tr.done;
      const pk = Y && Y.pick;
      const pick = pk ? { t: 'seg', k: 'pick', label: pk.label, val: s.tr.picked[pk.k] != null ? String(s.tr.picked[pk.k]) : '', opts: pk.choices.map(v => [String(v), esc(pk.lab(v))]), pick: v => def.choose(ctx, v) } : null;
      void p; void fin;
      return [pick,
        { t: 'btn', k: 'clr', label: Y && Y.free ? 'Clear: the red line back' : 'Clear: start Try it again', ic: 'trash', opt: true, dis: s.tr.st === 1 && !s.tr.done && s.tr.lv == null && !s.tr.hint, why: 'Nothing to clear yet',
          run: () => { s.tr = freshTr(); } }];
    },
    choose(ctx, v) {
      const s = ctx.s, p = ctx._th, Y = ctx._tryY; if (!p || s.tr.done || !Y || !Y.pick) return false;
      const pk = Y.pick, ok = String(v) === String(pk.ans);
      if (!ok) { ctx.toast(pk.k === 'mark' ? 'Look again: count the jumps between the two labels.' : pk.k === 'tf' ? 'Look again: what does the red line show?' : pk.k === 'diff' ? 'Look again: add the jumps.' : 'Look again: count up from a label.'); return false; }
      return ctx.act(() => {
        s.tr.picked[pk.k] = v;
        if (pk.k === 'diff') { s.tr.done = true; ctx.toast(`Yes: ${fmt(pk.ans)} °C`); return; }
        const n = p.tr.picks.length; if (s.tr.st >= n) { s.tr.done = true; ctx.toast(`Yes: ${pk.lab(pk.ans)}`); } else s.tr.st += 1;
      });
    },
    // what the model shows (tools_touch_test): the scale's ends and the given level; the answer once found or shown
    shows(ctx) {
      const s = ctx.s, p = ctx._th, out = [fmt(s.min), fmt(s.max)];
      if (s.v != null && !(p && (p.kind === 'color' || p.kind === 'seq'))) out.push(fmt(s.v));
      if (s.v2 != null) out.push(fmt(Math.abs(s.v2)));
      if ((ctx.shown && ctx.shown('s')) || s.tr.done || s.all) { if (s.v2 != null) out.push(fmt(r6(s.v + s.v2))); if (p && (p.kind === 'color' || p.kind === 'seq')) out.push(fmt(s.v)); }
      return out;
    },
    steps: () => [],
    summary: ctx => { const s = ctx.s, p = ctx._th, Y = ctx._tryY; return { min: s.min, max: s.max, step: s.step, lab: p ? p.R.sc.lab : s.lab, v: s.v, v2: s.v2, kind: p ? p.kind : null, st: s.tr.st, done: s.tr.done, hint: s.tr.hint, lv: s.tr.lv, demo: !!s.dm, free: !!(Y && Y.free), pick: Y && Y.pick ? Y.pick.k : null, choices: Y && Y.pick ? Y.pick.choices.map(String) : [], W, H: ctx._tryH || ctx._dmH }; },
    draw(ctx) {
      const s = ctx.s;
      if (s.dm && !(ctx.stp && ctx.stp.demo)) delete s.dm;
      if (s.dm && SM && SM.demo) { const svg = plainOf(s.dm); if (ctx._anim || ctx._dmp !== svg || !ctx.svg() || !ctx.svg().hasAttribute('data-dmp')) { ctx.v.box.innerHTML = svg.replace('<svg ', '<svg data-dmp="1" '); ctx._dmp = svg; } /* the kit draws again when the room changes size: the same picture stays, so its motion is not cut off */ TK.util.size(ctx, 600, 340); return; }
      if (s.dm) {
        const H = roomWH(ctx, 0); ctx._dmH = H;
        const svg = svgOf(s.dm, H);
        if (ctx._dmSvg !== svg || !ctx.svg()) { ctx.v.box.innerHTML = svg; ctx._dmSvg = svg; }
        ctx.minFs = minFsOf(); size(ctx, W, H); return;
      }
      ctx._dmSvg = null;
      drawTry(ctx);
    },
    parts: '[data-th], [data-tube]',
    partLabel: (ctx, el) => el.getAttribute('aria-label') || 'The thermometer',
    getCol: (ctx, id) => (ctx.s.col || {})[id] || null,
    setCol: (ctx, id, c) => { ctx.s.col = ctx.s.col || {}; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap: on the scale (the red line moves there), on a thermometer (compare)
    tap(ctx, el, pt) {
      TK.closePops();
      const s = ctx.s; if (s.dm || s.all || s.tr.done) return;
      const th = el && el.closest && el.closest('[data-th]');
      const p = ctx._th;
      if (th && p && p.tr.mode === 'tap') {
        const i = +th.dataset.th;
        if (i === p.tr.ans) return ctx.act(() => { s.tr.done = true; s.tr.hint = ''; ctx.toast(`Yes: ${p.R.items[i].num ? fmt(p.R.items[i].v) : p.R.items[i].name}`); });
        return ctx.act(() => { s.tr.hint = p.tr.hint; });
      }
      const tb = el && el.closest && (el.closest('[data-tube]') || el.closest('[data-drag]'));
      if (!tb || !canDrag(ctx)) return;
      const sv = ctx.svg(); if (!sv) return;
      if (el.closest('[data-drag]')) return;
      const r = pt && Number.isFinite(pt.top) ? pt : tb.getBoundingClientRect ? tb.getBoundingClientRect() : null; if (!r) return;
      let y = null; try { y = TK.util.svgPt(sv, { clientX: r.left + r.width / 2, clientY: r.top + r.height / 2 })[1]; } catch (e) { return; }
      setLevel(ctx, valAt(ctx, y));
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => (el.closest && (el.closest('[data-drag]') || el.closest('[data-tube]')) && canDrag(ctx)) ? { drag: true } : null,
        over: (ref, p) => {
          const v = valAt(ctx, p[1]); if (ctx._dragLv === v) return { text: '', go: true };
          ctx._dragLv = v; const sv0 = ctx.s.tr.hint; ctx.s.tr.hint = '';
          drawTry(ctx); ctx.s.tr.hint = sv0; return { text: '', go: true };
        },
        drop: (ref, p) => { const v = valAt(ctx, p[1]); ctx._dragLv = null; setLevel(ctx, v); },
        noRing: () => true,
      });
    },
    // where the right drop or tap is (tests and help): { y } on the picture for a drag, the element for a tap
    tryTarget(ctx) {
      const s = ctx.s, p = ctx._th, Y = ctx._tryY; if (!p || !Y || s.tr.done) return null;
      if (p.tr.mode === 'tap') return ctx.v.box.querySelector(`[data-th="${p.tr.ans}"]`);
      if (p.tr.mode === 'pick') return null;
      const target = p.tr.mode === 'diff' ? (s.tr.st === 1 && p.tr.two ? p.tr.mid : p.tr.hi) : p.tr.target;
      const H = ctx._tryH || 480, cd = ctx._tryCd || { h: 0 }, yt = 52, yb = H - 124 - cd.h;
      return { value: target, y: yb - (target - s.min) / (s.max - s.min) * (yb - yt) };
    },
    help: [
      { demo: 'drag', say: 'Try it: drag the round handle on the top of the red line. It stops on each mark.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-drag]') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'field', say: 'Show me finds what one mark is worth, then counts up from a label.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-mode="show"]') || elC(ctx, '.wy-svg svg')] }) },
    ],
    tips: ['Ask "What is one mark worth?" before anyone reads.', 'Count the jumps between two labels.', 'Warmer: the red line goes up. Colder: it goes down.', 'Below 0: the lower red line is colder.'],
    coach: [HELPBTN],
    readProb, planOf, defLab, labFromRun, readParts,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    thermometer: ['🌡️ Thermometer', c => TK.open('thermometer', c)],
  });
})();
