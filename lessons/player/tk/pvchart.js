/* Kit tool: pvchart (Place value chart). Key and setup keys as before: { k: 'pvchart', cols: ['Th','H','T','O','t','h'], digits | n | value, show: 'hidden' | 'number' | 'digits' }.
   Columns millions to thousandths with place value counters (or digit cards), exchange 10 for 1 and break 1 into 10.
   As the old tool: the number's digits load as counters; the columns run from the highest to the lowest place the
   number needs (never losing a digit); with no cols the chart has at least H T O; show 'number' shows the number at once,
   'hidden' has no number field, 'digits' opens with digit cards. pv100 / pv10 / pv1 (the old one-counter pieces) add one
   counter to Hundreds / Tens / Ones (opening the chart in Counters mode).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. + / − over each column; tap a column (or a counter) to pick
   it; drag a counter one column left = exchange 10 for 1 (right = break 1 into 10); ring 10 counters = exchange; drag a
   counter off the chart = take it away; tap a digit's ? to show it (tap it again to hide it). Under the picture, for the
   picked column: Exchange 10 for 1, Break 1 into 10; behind the gear: Counters | Digits, Bigger places − / +, Smaller
   places − / +. Show steps: each column, biggest first (2 hundreds = 200). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { esc, clamp, fmt, icon, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  // [power, heading, name, counter label, colour, one]
  const PV = [[6, 'M', 'Millions', '1,000,000', '#16a085', 'million'], [5, 'HTh', 'Hundred thousands', '100,000', '#d35400', 'hundred thousand'], [4, 'TTh', 'Ten thousands', '10,000', '#8e44ad', 'ten thousand'],
    [3, 'Th', 'Thousands', '1,000', '#2f6fbd', 'thousand'], [2, 'H', 'Hundreds', '100', '#3f9b3a', 'hundred'], [1, 'T', 'Tens', '10', '#f2b705', 'ten'], [0, 'O', 'Ones', '1', '#e04a3a', 'one'],
    [-1, 't', 'Tenths', '0.1', '#e86fa6', 'tenth'], [-2, 'h', 'Hundredths', '0.01', '#7d5ba6', 'hundredth'], [-3, 'th', 'Thousandths', '0.001', '#2e9fb0', 'thousandth']];
  const INFO = p => PV.find(c => c[0] === p);
  const MAX = 20;
  const pvCol = x => { const s = String(x).trim(), lo = s.toLowerCase(); const e = PV.find(c => c[1] === s) || PV.find(c => c[2].toLowerCase() === lo || c[2].toLowerCase().replace(/s$/, '') === lo); return e ? e[0] : null; };
  function pvParse(v) {     // "3,045.27" -> {3: 3, 2: 0, 1: 4, 0: 5, -1: 2, -2: 7}
    const s = typeof v === 'number' ? (Number.isInteger(v) ? String(v) : v.toFixed(3).replace(/0+$/, '')) : String(v == null ? '' : v).replace(/[,\s$¢]/g, '');
    const m = s.match(/^(\d*)(?:\.(\d*))?$/); if (!m || s === '') return null;
    const I = (m[1] || '').replace(/^0+(?=\d)/, ''), F = (m[2] || '').slice(0, 3), out = {};
    for (let k = 0; k < I.length; k++) { const p = I.length - 1 - k; if (p <= 6) out[p] = +I[k]; }
    for (let k = 0; k < F.length; k++) out[-(k + 1)] = +F[k];
    return out;
  }
  const one = (p, n) => n === 1 ? INFO(p)[5] : INFO(p)[5] + 's';
  const cnt = (s, p) => s.n[p] || 0;
  // the value in thousandths (whole numbers, so no rounding errors)
  const milli = s => s.cols.reduce((a, p) => a + cnt(s, p) * Math.pow(10, p + 3), 0);
  function valueTxt(s) {
    const tot = milli(s), dec = Math.max(0, -Math.min(...s.cols)), I = Math.floor(tot / 1000), F = Math.round(tot % 1000);
    return fmt(I) + (dec ? '.' + String(F).padStart(3, '0').slice(0, dec) : '');
  }
  const range = (hi, lo) => { const o = []; for (let p = hi; p >= lo; p--) o.push(p); return o; };
  // the chart laid out for its room (Tim, 4 Dec: the picture fills the tool area): counters per row (counters) or the
  // column width (digits) chosen so the chart draws biggest in the room's shape; kept on s._fit (not saved)
  const HB = 92;           // the heading boxes (the place letter, with the − / + steppers beside it, and its name)
  function geo(s, f) {
    f = f || s._fit || {};
    const n = s.cols.length, hasPt = s.cols.includes(0) && s.cols.includes(-1), PT = hasPt ? 36 : 0, r = 23, sp = 2 * r + 6;
    if (s.mode === 'rows') {
      // one row of digit cards per number (compare), or one row whose digits move (× ÷ 10) or light (value of a digit)
      // the rows grow taller (f.rh) when the room is taller than the chart's shape (design review 12 Dec: the chart fills
      // the picture area); the digit cards are cw - 20 wide and RH - 18 tall, the digits as big as the card allows
      const R = s.rows || [], nr = Math.max(1, R.length), RH = Math.max(146, f.rh || 0), cw = Math.max(108, f.cw || 0), by = HB + 12;
      const ch = Math.max(0, ...R.map(w => rowTxt(w).length)), LW = nr > 1 ? 64 + ch * 23 : 0;
      const bodyH = nr * RH + 12 + (s.tagRow ? 74 : 0), H = by + bodyH + 6, W = n * cw + PT + 8 + LW;
      const X = p => 4 + s.cols.indexOf(p) * cw + (p < 0 && hasPt ? PT : 0);
      return { n, hasPt, PT, cw, per: 1, r, sp, by, bodyH, dy: by + bodyH, W, H, X, RH, LW, lx: n * cw + PT + 8, at: (p, k) => [X(p) + cw / 2, by + 12 + k * RH] };
    }
    const per = f.per || 3, cw = Math.max(n > 7 ? 136 : 150, f.cw || 0, per * sp + 14);
    const maxN = Math.max(9, ...s.cols.map(p => cnt(s, p))), rows = Math.ceil(maxN / per);
    const by = HB + 12, bodyH = s.mode === 'digits' ? 170 : rows * sp + 22, dy = by + bodyH + 10;
    const W = n * cw + PT + 8, H = s.mode === 'digits' ? by + bodyH + 4 : dy + 80;
    const X = p => 4 + s.cols.indexOf(p) * cw + (p < 0 && hasPt ? PT : 0);
    const at = (p, k) => [X(p) + cw / 2 + ((k % per) - (per - 1) / 2) * sp, by + 12 + r + Math.floor(k / per) * sp];
    return { n, hasPt, PT, cw, per, r, sp, by, bodyH, dy, W, H, X, at };
  }
  // the − / + steppers fit beside a heading's letter (k: screen px per drawing unit)
  const stepsFit = (G, k, s) => G.cw * k >= 146 + Math.max(...s.cols.map(p => INFO(p)[1].length)) * 27 * k && k >= 0.72;      // 2 buttons of up to 60 px, 8 px of room, the longest letters (HTh)
  function fitRoom(ctx) {
    const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
    let best = {}, bk = 0;
    if (rm.w > 40 && rm.h > 40) {
      const tries = [];
      if (s.mode === 'rows') {
        // the rows chart: the column width and row height that fill the room most (cards at most 1.8 times as tall as wide;
        // of two about as full, the shorter cards)
        let bf = 0;
        [108, 120, 140, 160, 180, 210, 240].forEach(cw => [146, 160, 175, 190, 210, 235, 260, 290, 320].forEach(rh => {
          if ((rh - 18) / (cw - 20) > 1.8 && rh > 146) return;
          const G = geo(s, { cw, rh }), k = Math.min(rm.w / G.W, rm.h / G.H), fl = G.W * G.H * k * k;
          if (fl > bf * 1.01) { bf = fl; best = { cw, rh }; }
        }));
        Object.defineProperty(s, '_fit', { value: best, writable: true, configurable: true, enumerable: false });
        return;
      }
      else if (s.mode === 'digits') [150, 180, 210, 240, 280, 330].forEach(cw => tries.push({ cw }));
      else [3, 4, 5, 6, 7, 8, 10].forEach(per => [0, 20, 40, 60, 80].forEach(d => tries.push({ per, cw: per * 52 + 14 + d })));
      // a layout with room for the − / + steppers on its headings first (so they stay put as the room changes), then the biggest
      // (and of two about as big, the one that fills more of the room)
      let bs = false, bf = 0;
      tries.forEach(f => { const G = geo(s, f), k = Math.min(rm.w / G.W, rm.h / G.H), st = s.mode !== 'rows' && stepsFit(G, k, s), fl = G.W * G.H * k * k;
        if ((st && !bs) || (st === bs && (k > bk * 1.03 || (k > bk * 0.97 && fl > bf)))) { bk = Math.max(k, st === bs ? bk : 0); best = f; bs = st; bf = fl; } });
    }
    Object.defineProperty(s, '_fit', { value: best, writable: true, configurable: true, enumerable: false });
  }
  // the column under a drawing point (or null outside the chart)
  function colAt(s, G, x, y) {
    if (y < 0 || y > G.H + 30) return null;
    for (const p of s.cols) { const x0 = G.X(p); if (x >= x0 - (p === -1 && G.hasPt ? G.PT / 2 : 0) && x < x0 + G.cw + (p === 0 && G.hasPt ? G.PT / 2 : 0)) return p; }
    return null;
  }

  /* ---------------- Show me plans (round 2 spec, 12 Dec: Fable designs, Opus builds) ---------------- */
  const SP = (k, x) => `<span class="dm-${k}">${x}</span>`, EQOP = '<span class="eq-op">=</span>';
  const near = (a, b) => Math.abs(a - b) < 1e-9 * Math.max(1, Math.abs(a));
  const plural = p => INFO(p)[5] + 's', nmN = (p, n) => n === 1 ? INFO(p)[5] : plural(p);
  // the choice keys keep room for a long word ("hundreds") in a narrow side panel (the frame's keys may shrink to 0)
  /* ================================================================ Try it with the hands (23 Dec): the moves the place
     value tools share. The student adds pieces (tap a dashed box with +; tap a piece to take it off), exchanges 10 for 1
     (tap the 10), breaks 1 into 10 (tap the 1), takes pieces away (tap them; tap again to put one back) or slides digits.
     s.tm holds the move while it is open; in it only its own touch places work (the tool's taps and drags are off).
       HAND.counts(steps, S0, A, o) gives each step that adds, exchanges, breaks or takes away a step.try, worked out from the
         picture before and after it. At most 2 moves a problem; the other steps keep their box (HAND.ask)
         A: { keys(S) (null: no pieces in this picture), n(S, key), set(S, key, n), row(key), p(key) (the place), key(row, p) }
         o: { ones: 'counters', given: the number to make in step 1 (as said to the class) or null, two: the picture has 2 rows }
       HAND.paint(ctx, A2): the touch places on the picture; A2: { plus(key), piece(key, i) } -> [x, y, w, h]
       HAND.ask(say): the step's words with the number to count as a box, for a step that only tells */
  const HAND = TK.hand = {
    MAX: 14,
    on: ctx => !!(ctx.tr && ctx.tr.move && !ctx.tr.done && ctx.s.tm),
    // targets: { b: [x, y, w, h], k: 'plus' | 'ring' | 'hit' | 'left' | 'right', l: label, f: what a tap does }; drag: { down, move, up } (points in drawing units)
    show(ctx, T, drag) {
      const box = ctx.v.box, svg = box.querySelector('svg'); if (!svg) return; HAND.wire(ctx); ctx._hand = T; ctx._handDrag = drag || null;
      const m = svg.getScreenCTM(), k = m ? m.a : 1, min = 50 / (k || 1), g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'hd-layer');
      g.innerHTML = T.map((t, i) => {
        let [x, y, w, h] = t.b; if (w < min) { x -= (min - w) / 2; w = min; } if (h < min && t.k !== 'hit') { y -= (min - h) / 2; h = min; }
        const r = Math.min(16 / k, w / 4, h / 4), cx = x + w / 2, cy = y + h / 2, a = Math.min(w, h, 60 / k) * 0.27, st = `fill:none;stroke:var(--dm-blue,#1857b8);stroke-width:${5 / k};stroke-linecap:round;stroke-linejoin:round`;
        const ar = t.k === 'left' ? -1 : t.k === 'right' ? 1 : 0;
        return `<g data-hd="${i}" ${t.k === 'hit' ? '' : 'tabindex="0" role="button"'} aria-label="${esc(t.l || '')}" style="cursor:pointer;outline-offset:3px"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" style="${t.k === 'hit' || t.quiet ? 'fill:transparent;stroke:none' : `fill:rgba(24,87,184,${t.k === 'ring' ? 0 : 0.13});stroke:var(--dm-blue,#1857b8);stroke-width:${3 / k};stroke-dasharray:${9 / k} ${6 / k}`}"/>` +
          (t.k === 'plus' || t.k === 'minus' ? `<path d="M${cx - a} ${cy}H${cx + a}${t.k === 'plus' ? `M${cx} ${cy - a}V${cy + a}` : ''}" style="${st}"/>` : ar ? `<path d="M${cx - ar * a * 1.6} ${cy}H${cx + ar * a * 1.6}M${cx + ar * a * 0.6} ${cy - a}L${cx + ar * a * 1.6} ${cy}L${cx + ar * a * 0.6} ${cy + a}" style="${st}"/>` : '') + '</g>';
      }).join('');
      svg.appendChild(g);
      // the card under the picture settles after the picture is drawn: if the picture changed size, the touch places are drawn again (never under 50 px)
      [40, 140, 350].forEach(t => setTimeout(() => { if (!g.isConnected || ctx._hand !== T) return; const q = svg.getScreenCTM(); if (q && Math.abs(q.a / k - 1) > 0.02) { g.remove(); HAND.show(ctx, T, drag); } }, t));
      if (ctx._handF != null) { const e = g.querySelector(`[data-hd="${ctx._handF}"]`); ctx._handF = null; if (e && e.focus) try { e.focus({ preventScroll: true }); } catch (x) { /* */ } }
    },
    // a white veil and an orange cross on a piece that is taken away
    gone: (b, k) => `<g pointer-events="none"><rect x="${b[0] - 2}" y="${b[1] - 2}" width="${b[2] + 4}" height="${b[3] + 4}" style="fill:var(--win,#fff);opacity:.68"/><path d="M${b[0]} ${b[1]}L${b[0] + b[2]} ${b[1] + b[3]}M${b[0] + b[2]} ${b[1]}L${b[0]} ${b[1] + b[3]}" style="stroke:#d2600f;stroke-width:${3.5 / (k || 1)};stroke-linecap:round"/></g>`,
    wire(ctx) {
      const box = ctx.v.box; if (box._hand) return; box._hand = true;
      const on = () => HAND.on(ctx), pt0 = e => { const s = ctx.svg(), m = s && s.getScreenCTM(); if (!m) return [0, 0]; const q = new DOMPoint(e.clientX, e.clientY).matrixTransform(m.inverse()); return [q.x, q.y]; };
      const run = el => { const t = ctx._hand && ctx._hand[+el.dataset.hd]; if (t && t.f) ctx.act(t.f); };
      let live = null;
      ['pointerdown', 'pointermove', 'pointerup', 'pointercancel', 'click', 'dblclick', 'keydown'].forEach(n => box.addEventListener(n, e => {
        if (!on()) return;
        if (n === 'keydown') { if (e.key !== 'Enter' && e.key !== ' ') return; const el = e.target.closest && e.target.closest('[data-hd]'); if (!el) return; e.preventDefault(); e.stopImmediatePropagation(); ctx._handF = el.dataset.hd; return run(el); }
        e.stopImmediatePropagation(); const D = ctx._handDrag;
        if (n === 'pointerdown') { if (D && D.down(pt0(e), e) !== false) { live = e.pointerId; e.preventDefault(); try { box.setPointerCapture(e.pointerId); } catch (x) { /* */ } } return; }
        if (n === 'pointermove') { if (live === e.pointerId && D) D.move(pt0(e), e); return; }
        if (n === 'pointerup' || n === 'pointercancel') { if (live === e.pointerId) { live = null; box._handUp = performance.now(); if (D) D.up(pt0(e), e); } return; }
        if (n === 'click') { if (box._handUp && performance.now() - box._handUp < 60) return; const el = e.target.closest && e.target.closest('[data-hd]'); if (el) run(el); }
      }, true));
    },
    text: h => { const d = document.createElement('div'); d.innerHTML = h; return d.textContent; },
    // the words of a step that only tells, with what the student can count (or say) as a box
    ask(say) {
      let h = String(say).replace(/<span class="dm-(whyl|echo)">[\s\S]*$/, ''); const u = '(ones?|tens?|hundreds?|thousands?|ten thousands?|hundred thousands?|millions?|tenths?|hundredths?|thousandths?)', t = HAND.text(h.replace(/<br>/g, ' '));
      const PL = w => { const all = ['thousands', 'hundreds', 'tens', 'ones', 'tenths', 'hundredths'], i = all.indexOf(w); return i < 0 ? null : (i < 1 ? all.slice(0, 3) : i > 3 ? all.slice(3) : all.slice(1, 4)).join('|') + ':' + w; };
      { const m = h.match(/in the <span class="dm-a">([a-z]+)<\/span> place/), L = m && PL(m[1]); if (L && h.split('dm-a"').length === 2) return h.replace(m[0], `in the [[${L}]] place`); }
      if (/dm-a"/.test(h) || /[+×÷=]|\d − \d/.test(t)) return null;
      const N = d => `(?:<(?:span|b)[^>]*>)?${d}(?:</(?:span|b)>)?`, box = (re, f) => { const m = h.match(re); return m ? h.slice(0, m.index) + f(m) + h.slice(m.index + m[0].length) : null; };
      let r; if ((r = t.match(/^(.*?)\b(Count[^:.]*): (\d[\d, …]*)\./)) && !/\d/.test(r[2])) {      // "Count the tens: 10, 20, 30."
        const L = r[3].split(/, | … /).map(x => x.trim()).filter(Boolean), z = L.pop(); return `${esc(r[1])}${esc(r[2])}: ${L.length > (L[0] === '1' ? 2 : 3) ? L.slice(0, 2).join(', ') + ' … ' : L.length ? L.join(', ') + (r[3].includes('…') ? ' … ' : ', ') : ''}[[${z}]].`; }
      if (/^No [a-z ]+\.\s*Write 0\. /.test(t)) return h.replace('Write 0', 'Write [[0]]');
      if (/ is \d+\. \S|So we have/.test(t)) return null;
      // "The 5 is in the tens place. 5 tens." / "Find the 7. It is in the tens place."
      if ((r = t.match(new RegExp(`(?:The \\d is|It is|^\\d) in the ${u} place`)))) { const w = r[1], L = PL(w); if (!L) return null;
        return h.replace(new RegExp(`(in the )${w}( place)`), `$1[[${L}]]$2`).replace(new RegExp(`(\\.|<br>)\\s*(?:That is )?${N('\\d')} ${u}\\.?\\s*$`), '.').replace(/\.\.$/, '.'); }
      // "4 tens and 6 tens. 6 tens is more."
      if (new RegExp(`\\d+ ${u} is (more|less|the most|the least)`).test(t)) return h.replace(new RegExp(`${N('(\\d+)')} (${u} is (?:more|less|the most|the least))`), '[[$1]] $2');
      // "every digit moves 2 places to the left"
      if ((r = t.match(/digit moves (\d) places? to the (left|right)/))) return h.replace(new RegExp(`to the ${r[2]}`), `to the [[left|right:${r[2]}]]`);
      // "Count the tens: 4 tens is 40." / "4 tens. Write 4 in the tens place." / "5 tens. We say: fifty."
      if ((r = t.match(new RegExp(`(?:^|: |\\. |^Forty.*)(\\d+) ${u}(?: is \\d| ?:? ?that is|\\.|$)`))) && !/^(Make|Put|Take|Only|No |Exchange|Look|We )/.test(t)) {
        const n = r[1]; h = h.replace(new RegExp(`(\\s*:\\s*that is|\\s+is)\\s+${N('[\\d,.]+?')}\\.?\\s*$`), '.').replace(/(<br>|\s)*That is \d[^.]*\.\s*$/, '');
        return h.replace(new RegExp(`(?<![\\d,.\\[]|dm-)${N(n)}(?![\\d,\\]]|\\.\\d)`, 'g'), `[[${n}]]`);
      }
      if ((r = t.match(new RegExp(`(?:Write|Put) (\\d) in the ${u} place`)))) return h.replace(new RegExp(`(Write |Put )${N(r[1])}( in the)`), `$1[[${r[1]}]]$2`);
      return null;
    },
    // "76 in words is seventy-six": pick the words (the digits the other way round and a near number are the other two)
    wordAsk(say) {
      const h = String(say).replace(/<span class="dm-(whyl|echo)">[\s\S]*$/, ''), m = h.match(/(\d+) in words is <span class="dm-a">([a-z -]+)<\/span>/i); if (!m) return null; const n = +m[1]; if (n < 11 || n > 99) return null; const b = +String(n).split('').reverse().join(''), L = [n]; [b, n < 20 ? (n - 10) * 10 : n - 1, n + 1, n - 1].forEach(x => { if (L.length < 3 && x > 9 && x < 100 && !L.includes(x)) L.push(x); });
      const W = x => wordsOfN(x).toLowerCase(); return h.slice(0, m.index) + `${n} in words is [[${L.sort((x, y) => x - y).map(W).join('|')}:${W(n)}]]` + h.slice(m.index + m[0].length); },
    nm: (p, n) => nmN(p, n),
    counts(steps, S0, A, o) {
      o = o || {}; const A0 = o.A0 || A, cl = x => JSON.parse(JSON.stringify(x)), st = [cl(S0)], M = [];
      steps.forEach((x, k) => { const S = cl(st[k]); try { x.run && x.run(S); } catch (e) { /* */ } st.push(S); });
      const w = (S, rows) => (A.keys(S) || []).filter(k => rows == null || A.row(k) === rows).reduce((t, k) => t + A.n(S, k) * Math.pow(10, A.p(k)), 0);
      const cut = say => { const h = String(say).replace(/<span class="dm-(whyl|echo)">[\s\S]*$/, ''), m = h.match(/^([\s\S]*?(?:<br>)?)((?:Make|Put in|Take away|Add|Show|Put)\b[\s\S]*?)(?=:|\.(?!\d)|$)/); return m && !/\. (?!<)/.test(m[1]) ? m[1] + m[2] + '.' : null; };
      steps.forEach((x, k) => {
        const S1 = st[k + 1], S = st[k], K1 = (k ? A : A0).keys(S1); if (!K1) return;
        if (!k) {          // the first step: the student builds the number (the picture opens with it there)
          const n = r => K1.filter(q => A0.row(q) === r).reduce((t, q) => t + A0.n(S1, q), 0), a = n(0), b = o.two ? n(1) : 0; let ed = null, ask = null;
          if (o.two === 'cmp') { const m = String(x.say).match(/^Make ((?:<[^>]+>|[^<.]|\.\d)*?) and ((?:<[^>]+>|[^<.]|\.\d)*)\.(?=<br>|$)/); if (m && a + b <= HAND.MAX) { ed = K1; ask = m[0]; } else if (m && b < 13) { ed = K1.filter(q => A0.row(q) === 1); ask = `Here is ${m[1]}. Put in ${m[2]}.`; } }
          else if (o.two === '+') { const m = String(x.say).match(/Make ([\s\S]*?):[\s\S]*?<br>Make ([\s\S]*?):/); if (!m) return; const pre = String(x.say).slice(0, m.index); if (a + b <= HAND.MAX) { ed = K1; ask = `${pre}Make ${m[1]} and ${m[2]}.`; } else if (b < 13) { ed = K1.filter(q => A0.row(q) === 1); ask = `${pre}Here is ${m[1]}. Put in ${m[2]}.`; } }
          else if (a && a <= HAND.MAX && o.two !== 'cmp') { ed = K1.filter(q => A0.row(q) === 0); ask = o.given ? `Make ${o.given}.` : o.given === null ? null : cut(x.say); }
          if (ed && ed.length && ask) M.push({ k, w: 1, t: 'add', to: Object.fromEntries(ed.map(q => [q, A0.n(S1, q)])), base: Object.fromEntries(ed.map(q => [q, 0])), ask }); return;
        }
        const K0 = A.keys(S); if (!K0 || K0.join() !== K1.join()) return; const d = {}; K1.forEach(q => { const v = A.n(S1, q) - A.n(S, q); if (v) d[q] = v; });
        const D = Object.keys(d), D0 = D.filter(q => A.row(q) === 0); if (!D0.length) return; const one = D.length === D0.length, sum = D0.reduce((t, q) => t + d[q], 0);
        if (one && near(w(S), w(S1))) {
          const t = sum < 0 ? 'x' : 'brk', br = {}; let L = D0.filter(q => d[q] < 0).sort((p, q) => A.p(p) - A.p(q));
          if (t === 'brk') {      // how many to break in each place, and in which order: the smallest place that has one
            let up = 0; K1.filter(q => A.row(q) === 0).sort((p, q) => A.p(q) - A.p(p)).forEach(q => { up = 10 * up - (d[q] || 0); if (up > 0) br[q] = up; else up = 0; });
            const c = {}, r = Object.assign({}, br); K1.forEach(q => { c[q] = A.n(S, q); }); L = []; for (let i = 0; i < 9; i++) { const q = Object.keys(r).filter(z => r[z] && c[z]).sort((p, z) => A.p(p) - A.p(z))[0]; if (!q) break; r[q]--; c[q]--; c[A.key(0, A.p(q) - 1)] += 10; if (!L.includes(q)) L.push(q); } }
          if (!L.length) return; const nm = q => nmN(A.p(q), t === 'x' ? 10 : 1);
          M.push({ k, w: 4, t, br, to: Object.fromEntries(D0.map(q => [q, A.n(S1, q)])), base: {}, ask: String(x.say).replace(/<span class="dm-(whyl|echo)">[\s\S]*$/, '').replace(/^We have \d+ \w+\.<br>/, '').replace(/: \d+ tens? and (?:<b>)?\d+(?:<\/b>)? ones\./, '.').replace(/ Now (?:there are )?\d+ [\s\S]*$/, '').replace(/ Count them: \d+\./, '') + (L.length < 2 ? ` Tap ${t === 'x' ? 'them' : 'it'}.` : `<br>Tap ${t === 'x' ? 'the 10' : '1'} ${L.map(nm).join(t === 'x' ? '. Then tap the 10 ' : '. Then tap 1 ')}.`) });
        } else if (one && D0.every(q => d[q] > 0) && sum <= HAND.MAX) { const a = cut(x.say); if (a) M.push({ k, w: 3, t: 'add', to: Object.fromEntries(K1.filter(q => A.row(q) === 0).map(q => [q, A.n(S1, q)])), base: Object.fromEntries(K1.filter(q => A.row(q) === 0).map(q => [q, A.n(S, q)])), ask: a }); }
        else if (D.every(q => d[q] < 0) && -sum <= HAND.MAX) {
          const a = cut(x.say); if (!a) return; const m = D0.length === 1 && HAND.text(x.say).match(/(\d+) − (\d+) = (\d+)/);
          M.push({ k, w: 2, t: 'take', to: Object.fromEntries(D0.map(q => [q, -d[q]])), base: {}, ask: `${a} Tap ${D0.length === 1 ? (sum === -1 ? 'it' : 'them') : 'the ' + (o.ones || 'counters')}.` + (m ? `<br>${m[1]} − ${m[2]} = [[${m[3]}]]` : '') });
        }
      });
      const keep = M.slice().sort((a, b) => b.w - a.w || a.k - b.k).slice(0, 2);
      keep.forEach(m => { if (!m.k) m.run = steps[0].run; steps[m.k].try = HAND.move(m, m.k ? A : A0, o); });
      steps.forEach((x, k) => { if (!('try' in x)) { const a = HAND.wordAsk(x.say) || HAND.ask(x.say); if (a && a.includes('[[')) x.try = { ask: a }; } });
      return steps;
    },
    // the next 1 to break: the smallest place that still needs it and has one
    next: (S, A) => Object.keys(S.tm.br || {}).filter(z => S.tm.br[z] > 0 && A.n(S, z)).sort((x, y) => A.p(x) - A.p(y))[0],
    move(m, A, o) {
      const E = Object.keys(m.to), sm = v => nmN(v, 2);
      return { move: true, ask: m.ask + (m.t === 'add' ? '<br>Tap +.' : ''),
        start: S => { if (m.run) m.run(S); S.lit = []; S.tm = { t: m.t, to: m.to, base: m.base, br: Object.assign({}, m.br), out: {}, fit: {} }; if (m.t === 'add') E.forEach(q => { S.tm.fit[q] = Math.max(m.to[q], 1); A.set(S, q, m.base[q]); }); },
        check: S => {
          const at = q => m.t === 'take' ? (S.tm.out[q] || []).length : A.n(S, q), bad = E.filter(q => at(q) !== m.to[q]).sort((x, y) => A.p(y) - A.p(x)); if (!bad.length) return true;
          if (m.t === 'x') { const q = bad.slice().reverse().find(z => A.n(S, z) >= 10) || bad[bad.length - 1]; return `Tap the 10 ${sm(A.p(q))} in the blue line.`; }
          if (m.t === 'brk') { const q = HAND.next(S, A); return q ? `Tap the ${nmN(A.p(q), 1)} in the blue line.` : 'Look at the picture.'; }
          const v = q => at(q) - (m.base[q] || 0), n = E.reduce((t, q) => t + v(q), 0);
          if (!n) return m.t === 'take' ? `Tap the ${o.ones || 'counters'} to take away.` : `Tap + to put in ${o.ones || 'counters'}.`;
          const q = bad[0]; return v(q) ? `You ${m.t === 'take' ? 'took away' : 'put in'} ${v(q)} ${nmN(A.p(q), v(q))}. Look at the ${sm(A.p(q))} again.` : `No ${sm(A.p(q))} yet. Look at the ${sm(A.p(q))} again.`;
        } };
    },
    paint(ctx, A, A2) {
      if (!HAND.on(ctx)) return; const s = ctx.s, m = s.tm, T = [], E = Object.keys(m.to), svg = ctx.svg(), c = svg.getScreenCTM(), k = c ? c.a : 1; let g = '';
      const uni = L => { const x = Math.min(...L.map(b => b[0])), y = Math.min(...L.map(b => b[1])); return [x - 6 / k, y - 6 / k, Math.max(...L.map(b => b[0] + b[2])) - x + 12 / k, Math.max(...L.map(b => b[1] + b[3])) - y + 12 / k]; }, bx = (q, i, n) => { const L = []; for (let j = i; j < n; j++) L.push(A2.piece(q, j)); return L; };
      if (m.t === 'add') E.forEach(q => {
        const n = A.n(s, q); T.push({ q, b: A2.plus(q), k: 'plus', l: `Add 1 ${nmN(A.p(q), 1)}`, f: () => { if (A.n(s, q) - m.base[q] >= HAND.MAX) return false; A.set(s, q, A.n(s, q) + 1); } });
        for (let i = m.base[q]; i < n; i++) T.push({ q, b: A2.piece(q, i), k: 'hit', l: 'Take it off', f: () => A.set(s, q, A.n(s, q) - 1) });
      });
      if (m.t === 'x') A.keys(s).filter(q => A.row(q) === 0 && q in m.to && A.n(s, q) - 10 >= m.to[q] /* the next place may have 10 now: its exchange is the next step */ && A.keys(s).includes(A.key(0, A.p(q) + 1))).forEach(q => { const n = A.n(s, q); T.push({ b: uni(bx(q, n - 10, n)), k: 'ring', l: `Exchange 10 ${nmN(A.p(q), 10)}`, f: () => { const u = A.key(0, A.p(q) + 1); A.set(s, q, n - 10); A.set(s, u, A.n(s, u) + 1); } }); });
      if (m.t === 'brk') { const q = HAND.next(s, A); if (q) { const n = A.n(s, q); T.push({ b: uni(bx(q, n - 1, n)), k: 'ring', l: `Break 1 ${nmN(A.p(q), 1)} into 10`, f: () => { const u = A.key(0, A.p(q) - 1); A.set(s, q, n - 1); A.set(s, u, A.n(s, u) + 10); m.br[q]--; } }); } }
      if (m.t === 'take') E.forEach(q => {
        const n = A.n(s, q), out = m.out[q] = m.out[q] || []; let nx = n - 1; while (nx >= 0 && out.includes(nx)) nx--;
        if (n) T.push({ q, b: uni(bx(q, 0, n)), k: 'ring', l: `Take away 1 ${nmN(A.p(q), 1)}`, f: () => { if (nx < 0) return false; out.push(nx); } });
        const thin = A2.piece(q, 0)[2] * k < 34; if (thin && out.length && A2.back) T.push({ q, b: A2.back(q), k: 'left', l: 'Put 1 back', f: () => { out.pop(); } });
        for (let i = 0; i < n; i++) { const b = A2.piece(q, i), off = out.includes(i); if (off) g += A2.gone ? A2.gone(b, k) : HAND.gone(b, k); if (thin) { if (!off) T.push({ q, b, k: 'hit', l: 'Take it away', f: () => { out.push(nx); } }); continue; } T.push({ q, b, k: 'hit', l: off ? 'Put it back' : 'Take it away', f: () => { if (off) out.splice(out.indexOf(i), 1); else out.push(i); } }); }
      });
      if (g) { const l = document.createElementNS(NS, 'g'); l.innerHTML = g; svg.appendChild(l); }
      HAND.show(ctx, T);
    },
  };
  // the number the class is given to make (as the problem says it), or null when the number is the answer
  function givenOf(P, v) {
    const t = probWords(P || {}), low = t.toLowerCase(), W = wordsOfN(v), n = numTxt(v), d = mkRow(v); if (!d) return null;
    if (W && v > 9 && new RegExp(`(?<![a-z-])${W.toLowerCase()}(?![a-z-])`).test(low.replace(/ and /g, ' '))) return SP('y', W.toLowerCase());
    const L = Object.keys(d.d).map(Number).filter(p => d.d[p]).sort((a, b) => b - a), said = L.map(p => `${d.d[p]} ${nmN(p, d.d[p])}`);
    if (L.length > 1 && said.every(x => low.includes(x))) return andList(said.map(x => SP('y', x)));
    if ((P.ans || []).some(x => near(x, v)) || !new RegExp(`(?<![\\d.,])${n.replace(/[.,]/g, m => m === ',' ? ',?' : '\\.')}(?![\\d]|[.,]\\d)`).test(t)) return null;
    return SP('y', n);
  }
  // the chart's counters for the moves
  const CA = { keys: S => S.mode === 'counters' && !S.pm ? S.cols.map(p => '0:' + p) : null, n: (S, k) => (S.n && S.n[+k.slice(2)]) || 0, set: (S, k, v) => { S.n[+k.slice(2)] = v; }, row: () => 0, p: k => +k.slice(2), key: (r, p) => r + ':' + p };
  const andList = L => L.length <= 1 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  const P10 = { 10: 1, 100: 2, 1000: 3 }, KTXT = { 1: '10', 2: '100', 3: '1,000' };
  // a row of digit cards: { d: { place: digit } } (only the places the number has), gap: places drawn empty (dashed)
  function mkRow(x) {
    const d = pvParse(typeof x === 'number' ? x : String(x)); if (!d) return null;
    const ks = Object.keys(d).map(Number); if (!ks.length || Math.max(...ks) > 6) return null;
    return { d };
  }
  const rowVal = w => Object.keys(w.d).reduce((a, p) => a + w.d[p] * Math.pow(10, +p + 3), 0) / 1000;
  function rowTxt(w) {
    if (!w || !w.d) return ''; if (w.l != null) return w.l;
    const ks = Object.keys(w.d).map(Number), dec = Math.max(0, -Math.min(...ks)), v = rowVal(w);
    return dec ? fmt(Math.floor(v)) + '.' + ks.filter(p => p < 0).sort((a, b) => b - a).map(p => w.d[p]).join('') : fmt(v);
  }
  const numTxt = v => rowTxt(mkRow(v)) || fmt(v);
  // the numbers in a problem's words, in order; numbers with no space between them ("0.50.450.54") are split
  function wordNums(t) {
    const out = [];
    String(t || '').replace(/\d[\d,]*(?:\.\d+)*/g, (tok, at, all) => {
      tok = tok.replace(/,+$/, '');
      if (/^\s+(numbers|digits|places)\b/i.test(all.slice(at + tok.length))) return tok;      // "Order these 3 numbers"
      let parts;
      if ((tok.match(/\./g) || []).length > 1) parts = /^0\./.test(tok) ? tok.split(/(?=0\.)/) : [];
      else if (/^\d{1,3}(,\d{3})+(\.\d+)?$|^\d+(\.\d+)?$/.test(tok)) parts = [tok];
      else parts = tok.split(',').filter(Boolean);
      parts.forEach(x => { const n = +x.replace(/,/g, ''); if (Number.isFinite(n)) out.push({ s: x.replace(/,/g, ''), n }); });
      return tok;
    });
    return out;
  }
  const startVal = cfg => { const w = mkRow(cfg.digits != null ? cfg.digits : cfg.n != null ? cfg.n : cfg.value); return w ? rowVal(w) : null; };
  // Compare (spec 1, "Compare 2 numbers"): the numbers to compare, read from the problem's words; the set-up's number is one of them
  const CMPW = /\b(greater|greatest|smaller|smallest|larger|largest|bigger|biggest|less|least|lowest|highest|compare|order|fewer|fewest|most|heavier|heaviest|lighter|lightest|taller|tallest|shorter|shortest|longer|longest|older|younger)\b|[<>]/i;
  // the lesson's name can stand in the problem's words ("Compare and order numbers to 100,000"): its numbers and words are not the problem's
  const noTitle = t => { const ti = String((window.LESSON || {}).title || '').trim(); return ti.length > 7 ? String(t || '').split(ti).join(' ') : String(t || ''); };
  function cmpNums(t, v) {
    t = noTitle(t).replace(/\bbecause \d+ (?:is (?:greater|more|less) than|[<>]) \d+(?![\d,.]*\d)/gi, ' ');      // the reason's digits ("because 7 > 4") are not numbers to compare
    t = t.replace(/\(\d+ (?:tenths|hundredths)[^)]*\)/g, ' ');
    if (/\d-digit|\bis\s*_*\s*times\b/i.test(t)) return null;
    if (/\d\s*(?:kg|km|L|m)(?![A-Za-z]).*\d\s*(?:g|mL|cm|mm|m)(?![A-Za-z])|\d\s*(?:g|mL|cm|mm|m)(?=\s|\d).*\d\s*(?:kg|km|L|m)(?![A-Za-z])/.test(t) && new Set([...t.matchAll(/\d\s*(kg|km|L|mL|cm|mm|g|m)(?![A-Za-z])/g)].map(x => x[1])).size > 1) return null;      // "800 g, 1 kg"
    // "4,597,0934,597,093": two numbers with commas run together; "8,849 mB6,190 m": a unit and the next letter
    t = String(t || '').replace(/(\d,\d{3})(?=\d{1,3},\d{3})/g, '$1 ').replace(/(?<=\d) ?(?:km|cm|mm|kg|mL|m|g|L)(?=[A-Z])/g, ' ');
    const two = t.trim().match(new RegExp(`^(?:★|\\s)*${NUM}\\s+${NUM}$`)); if (two && v != null && [two[1], two[2]].some(x => near(nv(x), v))) return [nv(two[1]), nv(two[2])];
    // no compare: a digit to fill in ("12 ,345 < 127,345"), equal numbers to find, a number said in tenths or hundredths, two units, "=" already there
    if (/\d ,\d{3}|\d,\s?[_□]|[_□]\s?,?\d/.test(t) || /\bequal to\b|=\s*(tenths|hundredths)|missing digit/i.test(t)) return null;
    // "Plank C is 0.145 m shorter than plank B": a sum with a difference in it, nothing to put in order
    if (/\d\s*(?:km|cm|mm|kg|mL|m|g|L)?\s+(?:shorter|longer|taller|heavier|lighter|older|younger|greater|smaller|bigger|larger|more|less|fewer) than (?!\s*\d)/i.test(t) && /\b(?:total|altogether|in all|how (?:long|tall|heavy|much|many))\b/i.test(t)) return null;
    if (!CMPW.test(t) || /\d\s*[+\-−–×÷*]\s*\d|\d\s+(more|less|fewer) than|\bround/i.test(t) || v == null) return null;
    let L = wordNums(t);
    if ((!L.some(x => near(x.n, v)) || L.some(x => x.n >= 1e7)) && Number.isInteger(v)) {
      // "25402600": two numbers of the same length run together (the problem's cards have no space between them)
      const sv = String(v);
      L = [].concat(...L.map(x => { const s = x.s; if (s.length > sv.length && !s.includes('.') && s.length % sv.length === 0) {
        const ch = s.match(new RegExp(`.{${sv.length}}`, 'g')); if (ch.includes(sv) && ch.every(c => !/^0\d/.test(c))) return ch.map(c => ({ s: c, n: +c })); } return [x]; }));
    }
    const last2 = /[<>]/.test(t) && t.match(new RegExp(`(?<![\\d.,])${NUM}\\s+(?:_+\\s*)?${NUM}\\s*\\.?\\s*$`));
    if (last2 && [nv(last2[1]), nv(last2[2])].some(x => near(x, v))) L = [1, 2].map(i => ({ s: last2[i], n: nv(last2[i]) }));
    // "538,204 538,402  87,650 87,560": two comparisons; the first one, or the one with the set-up's number
    if (/Write\s*[<>]/i.test(t) && L.length === 4) { const i = near(L[0].n, v) || near(L[1].n, v) ? 0 : 2; L = L.slice(i, i + 2); }
    // "247612247162 247,612 247,162": the digits in the picture's chart run together before the numbers themselves
    L = L.filter(x => x.n < 1e7 || L.length < 3);
    const out = []; L.forEach(x => { if (!out.some(y => near(y, x.n))) out.push(x.n); });
    if (out.length > 2) { const S2 = out.map(x => numTxt(x).replace(/,/g, '')), j = S2.findIndex((x, i) => x === S2.filter((_, k) => k !== i).join('')); if (j >= 0) out.splice(j, 1); }      // "14 and 20 ... 1420"
    if (out.length === 1 && L.length === 2 && /</.test(t) && near(out[0], v)) return [v, v];
    if (out.length < 2 || out.length > 4 || !out.some(x => near(x, v)) || out.some(x => !(x >= 0 && x < 1e7) || !mkRow(x))) return null;
    return out;
  }
  function cmpPlan(S0, P) {
    const t = noTitle(P.text), R = S0.rows, N = R.length, vals = R.map(rowVal), txt = R.map(rowTxt);
    if (N < 2 || N > 4) return null;
    const ord = /\border\b|\b(smallest|least|lowest) to\b|\b(greatest|largest|biggest|highest) to\b|ascending|descending/i.test(t);
    if (ord) return orderPlan(S0, P);
    const tgt = /\b(smaller|smallest|less|least|lowest|fewer|fewest|lighter|lightest|shorter|shortest|younger)\b/i.test(t) && !/\b(greater|greatest|larger|largest|bigger|biggest|more|most|heavier|taller|longer|older)\b/i.test(t) ? 'min' : 'max';
    if (N === 2 && near(vals[0], vals[1])) return /[<>]/.test(t) ? samePlan(R) : null;
    if (new Set(vals.map(v => v.toFixed(3))).size < N) return null;            // two the same: nothing to decide
    const ks = [].concat(...R.map(w => Object.keys(w.d).map(Number))), TOP = Math.max(...ks), LOW = Math.min(...ks);
    const dg = (i, p) => R[i].d[p] || 0, best = ds => tgt === 'min' ? Math.min(...ds) : Math.max(...ds);
    const hi = p => [`.pv-col[data-col="${p}"]`];
    const steps = [{ say: `Look at the biggest place first: the ${plural(TOP)}.`, run: S => { S.lit = TOP; S.blue = []; S.out = []; S.win = []; S.rank = null; }, hi: hi(TOP) }];
    let cand = R.map((_, i) => i), same = [];
    for (let p = TOP; p >= LOW && cand.length > 1; p--) {
      const ds = cand.map(i => dg(i, p)), b = best(ds);
      if (ds.every(x => x === ds[0])) { same.push(p); continue; }
      if (same.length) { const nx = p; steps.push({ say: `Same ${andList(same.map(plural))}. Look at the next place: the ${plural(nx)}.`, run: S => { S.lit = nx; }, hi: hi(nx) }); }
      same = [];
      const win = cand.filter(i => dg(i, p) === b), lose = cand.filter(i => dg(i, p) !== b), pp = p;
      const say = cand.length === 2 ? `${ds[0]} ${nmN(p, ds[0])} and ${ds[1]} ${nmN(p, ds[1])}. ${b} ${nmN(p, b)} is ${tgt === 'min' ? 'less' : 'more'}.`
        : `${andList(ds.map(String))} ${plural(p)}. ${b} ${nmN(p, b)} is the ${tgt === 'min' ? 'least' : 'most'}.`;
      steps.push({ say, run: S => { S.lit = pp; S.blue = (S.blue || []).concat(win.map(i => i + '_' + pp)); if (N > 2) S.out = (S.out || []).concat(lose); }, hi: hi(p) });
      cand = win;
    }
    if (cand.length !== 1) return null;
    const ans = (P.ans || []).filter(Number.isFinite);
    // the problem's answer is another number (an answer of single digits, "2 < 4", is the place that decides)
    if (ans.length && !ans.some(x => near(x, vals[cand[0]])) && ans.some(x => x >= 10 || x % 1 || vals.some(y => near(x, y)))) return null;
    const w = cand[0], E = TK.EQ, B = E.b, why = 'We compare the biggest place first.';
    let fin, eq;
    if (N === 2) {
      const o = 1 - w, sym = vals[0] < vals[1] ? '<' : '>', big = vals[w] > vals[o];
      fin = { say: `So ${SP('a', txt[w])} is ${tgt === 'min' ? 'smaller' : 'greater'}. ${txt[0]} ${SP('a', sym === '<' ? '&lt;' : '&gt;')} ${txt[1]}.` +
        E.end(why, `${B(txt[w])} is ${big ? 'greater' : 'less'} than ${txt[o]}.`), run: S => { S.lit = null; S.win = [w]; } };
      eq = done => `${E.g(txt[0])}${E.a(sym, done)}${E.g(txt[1])}`;
    } else {
      fin = { say: `So ${SP('a', txt[w])} is the ${tgt === 'min' ? 'smallest' : 'greatest'}.` + E.end(why, `${B(txt[w])} is the ${tgt === 'min' ? 'smallest' : 'greatest'}.`), run: S => { S.lit = null; S.win = [w]; } };
      eq = done => fitEq(`${txt.map(x => E.g(x)).join('<span class="eq-w"></span>')}<span class="eq-w">${tgt === 'min' ? 'smallest' : 'greatest'}:</span>${E.a(txt[w], done)}`, txt.join('').length + 9 + txt[w].length, N + 2);
    }
    steps.push(fin);
    if (steps.length < 3 || steps.length > 5) return null;
    return { eq, steps };
  }

  // Write <, > or =: two numbers with the same digit in every place
  function samePlan(R) {
    const T = rowTxt(R[0]), ks = Object.keys(R[0].d).map(Number).sort((x, y) => y - x), E = TK.EQ, h = Math.ceil(ks.length / 2), A = ks.slice(0, h), C = ks.slice(h); if (!C.length) return null;
    const st = (L, w) => ({ hi: L.map(p => `.pv-col[data-col="${p}"]`), say: `${w} ${andList(L.map(plural))}.<br>The digits are the same.`, run: S => { S.lit = L; S.blue = []; S.out = []; S.win = []; } });
    return { eq: done => `${E.g(T)}${E.a('=', done)}${E.g(T)}`, steps: [st(A, 'Look at the'), st(C, 'Look at the'), { say: `Every place is the same.<br>${T} ${SP('a', '=')} ${T}.` + E.end('Same digits in the same places: same number.', `The numbers are ${E.b('equal')}.`), run: S => { S.lit = null; S.win = []; S.blue = ks.flatMap(p => ['0_' + p, '1_' + p]); } }] };
  }

  // the equation row keeps one line beside Show me | Try it and the buttons (design review 12 Dec: 3 numbers pushed the
  // gear under the switch): a long equation (n chars, k chips) is drawn smaller, down to 60% of its size
  const fitEq = (h, n, k) => { const est = n * 23 + k * 42; return est <= 540 ? h : `<span class="pv-eqfit" style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap;font-size:${Math.max(0.6, 540 / est).toFixed(2)}em">${h}</span>`; };
  // the same, measured (22 Dec): the whole row, answer and all, in the width the equation has, on one line; never under 55%
  function fitRow(ctx, eq) {
    // chips that shrink with their letters; a row that would go under 58% keeps 72% and takes 2 lines
    const chip = x => x.replace(/<span class="eq-(g|a|w|op)"(?! style)/g, (m, c) => `<span class="eq-${c}" style="padding:${c === 'g' || c === 'a' ? '0 .22em' : '0'};margin:0${c === 'w' ? ' .12em' : ''}"`).replace(/<span class="eq-box"(?! style)/g, '<span class="eq-box" style="margin:0"');
    const bare = x => { const m = /^<span class="pv-eqfit"[^>]*>([\s\S]*)<\/span>$/.exec(x); return chip(m ? m[1] : x); };
    let k = null, wAt = 0;
    return done => {
      const h = eq(done), full = eq(true) || '', box = ctx.root && ctx.root.querySelector('.wy-eqn'), W = box ? box.clientWidth : 0; if (!h) return h;
      if (W > 60 && W !== wAt) {
        const m = document.createElement('span'); m.style.cssText = 'position:absolute;left:0;top:0;visibility:hidden;display:inline-flex;align-items:center;gap:.18em;white-space:nowrap;width:max-content'; box.appendChild(m);
        const wide = () => { m.innerHTML = bare(full); const a = m.offsetWidth; m.innerHTML = bare(h); return Math.max(a, m.offsetWidth); };
        k = 1; for (let i = 0; i < 4; i++) { m.style.fontSize = k + 'em'; const b = wide(); if (b <= W - 6) break; k = k * (W - 6) / b - 0.005; }
        m.remove(); wAt = W;
      }
      if (k == null) { const n = full.replace(/<[^>]+>/g, '').length, c = (full.match(/eq-(g|a|op)/g) || []).length, e = n * 19 + c * 22; k = e > 360 ? 360 / e : 1; }
      const two = k < 0.58;
      return `<span class="pv-eqfit" style="display:inline-flex;align-items:center;justify-content:center;gap:.18em;${two ? 'flex-wrap:wrap' : 'white-space:nowrap'};font-size:${(two ? 0.72 : k).toFixed(3)}em">${bare(h)}</span>`;
    };
  }
  /* which number has a 5 in the tenths? (22 Dec): the numbers in rows, the place lit, then the row with that digit */
  const pickOf = t => t.match(new RegExp(`\\b(?:has|with|have) an? (\\d) in the ${PW} (?:place|column)?`, 'i')) || t.match(new RegExp(`\\b(?:has|with|have) (\\d) in the ${PW}`, 'i')) || t.match(new RegExp(`\\b(?:has|with|have) (\\d) ${PW}\\b`, 'i'));
  function pickNums(P, v) {
    const t = probWords(P), m = pickOf(t); if (!m || !/which|circle|find/i.test(t)) return null;
    const L = []; [...t.slice(m.index + m[0].length).replace(/[a-h]\)/g, ' ').matchAll(new RegExp(NUM, 'g'))].forEach(x => { const n = nv(x[1]); if (!L.some(y => near(y, n))) L.push(n); });
    if (L.length < 2 || L.length > 4 || !L.some(x => near(x, v)) || L.some(x => !mkRow(x))) return null;
    return L.filter(x => dAt(x, pOf(m[2])) === +m[1]).length === 1 ? L : null;
  }
  function pickPlan(S0, P) {
    const m = pickOf(probWords(P)); if (!m) return null;
    const p = pOf(m[2]), d = +m[1], R = S0.rows, vals = R.map(rowVal), w = vals.findIndex(v => dAt(v, p) === d), ans = (P.ans || []).filter(Number.isFinite), T = R.map(rowTxt), E = TK.EQ;
    if (w < 0 || (ans.length && !ans.some(x => near(x, vals[w])))) return null;
    return { eq: done => `<span class="eq-w">${d} in the ${INFO(p)[5]}s place:</span>${E.a(T[w], done)}`, steps: [
      { hi: [`.pv-col[data-col="${p}"]`], say: `Look only at the ${plural(p)} place.`, run: S => { S.lit = p; S.blue = []; S.out = []; S.win = []; } },
      { say: `The digits are ${andList(vals.map(v => String(dAt(v, p))))}.<br>Find the ${SP('y', d)}.`, run: S => { S.lit = p; S.out = vals.map((_, i) => i).filter(i => i !== w); } },
      { say: `${SP('a', T[w])} has ${d} ${nmN(p, d)}.` + E.end('The place tells what the digit is worth.', `${E.b(T[w])} has ${d} ${nmN(p, d)}.`), run: S => { S.lit = null; S.blue = [w + '_' + p]; S.out = []; S.win = [w]; } }] };
  }
  /* Order 3 or 4 numbers (design review 12 Dec): one decision a step, in the direction the problem asks (smallest first for
     "smallest to greatest"): "Look at the biggest place first: the ten thousands." "5,550 has no ten thousands. It is the
     smallest." (its row numbered 1 and dimmed) "50,500 and 55,000: same ten thousands. Look at the thousands: 0 and 5."
     "0 thousands is less. So 5,550 < 50,500 < 55,000." More than 5 steps: no plan. */
  function orderPlan(S0, P) {
    const t = noTitle(P.text), R = S0.rows, N = R.length, vals = R.map(rowVal), txt = R.map(rowTxt);
    if (N < 2 || N > 4 || new Set(vals.map(v => v.toFixed(3))).size < N) return null;
    const an = (P.ans || []).filter(Number.isFinite); if (an.length > 2 && !vals.every(v => an.some(x => near(x, v)))) return null;      // the order in the answer has other numbers
    const desc = /\b(greatest|largest|biggest|highest) to\b|descending/i.test(t);
    const ks = [].concat(...R.map(w => Object.keys(w.d).map(Number))), TOP = Math.max(...ks), LOW = Math.min(...ks);
    const dg = (i, p) => R[i].d[p] || 0, has = (i, p) => R[i].d[p] != null, hi = p => [`.pv-col[data-col="${p}"]`];
    const ext = desc ? 'greatest' : 'smallest', cmpW = desc ? 'more' : 'less', byOrd = (a, b) => desc ? b - a : a - b;
    const dTxt = (p, d) => d ? `${d} ${nmN(p, d)}` : `no ${plural(p)}`;
    const steps = [{ say: `Look at the biggest place first: the ${plural(TOP)}.`, run: S => { S.lit = TOP; S.blue = []; S.out = []; S.win = []; S.rank = {}; }, hi: hi(TOP) }];
    let next = 1;
    // a step that ranks rows: they get their number (blue circle), their deciding digit blue, and dim
    const rankStep = (say, p, rk, extra) => { const st = { say, rk, p, hi: hi(p), run: S => { S.lit = p; S.rank = Object.assign({}, S.rank || {}); st.rk.forEach(([i, n]) => { S.rank[i] = n; if (has(i, p)) S.blue = (S.blue || []).concat([i + '_' + p]); }); S.out = (S.out || []).concat(st.rk.map(x => x[0])); if (extra) extra(S); } }; steps.push(st); return st; };
    const queue = [{ rows: R.map((_, i) => i), from: TOP }];
    let guard = 0;
    while (queue.length && guard++ < 20) {
      const g = queue.shift();
      if (g.rows.length === 1) { const st = steps[steps.length - 1]; if (!st.rk) return null; st.rk.push([g.rows[0], next++]); continue; }
      let p = g.from; while (p >= LOW && g.rows.every(i => dg(i, p) === dg(g.rows[0], p))) p--;
      if (p < LOW) return null;
      const subs = [...new Set(g.rows.map(i => dg(i, p)))].sort(byOrd).map(d => g.rows.filter(i => dg(i, p) === d));
      const sameP = []; for (let q = g.from; q > p; q--) sameP.push(q);
      const pp = p;
      if (g.rows.length === 2) {
        const [i, j] = g.rows, a = dg(i, p), b = dg(j, p), first = subs[0][0], d0 = dg(first, p);
        let say = `${d0} ${nmN(p, d0)} is ${cmpW}.`;
        if (sameP.length) steps.push({ say: `${txt[i]} and ${txt[j]}: same ${andList(sameP.map(plural))}. Look at the ${plural(p)}: ${a} and ${b}.`, hi: hi(p), run: S => { S.lit = pp; } });
        else say = `${txt[i]} and ${txt[j]}: ${a} and ${b} ${plural(p)}. ` + say;
        rankStep(say, p, [[first, next++], [subs[1][0], next++]]);
        continue;
      }
      if (sameP.length) steps.push({ say: `Same ${andList(sameP.map(plural))}. Look at the next place: the ${plural(p)}.`, hi: hi(p), run: S => { S.lit = pp; } });
      const rest = [].concat(...subs.slice(1)), d0 = dg(subs[0][0], p);
      if (subs[0].length === 1) {
        const x = subs[0][0];
        rankStep(`${txt[x]} has ${d0 ? `${dTxt(p, d0)}: the ${desc ? 'most' : 'fewest'}` : dTxt(p, d0)}. It is the ${ext}.`, p, [[x, next++]]);
        queue.unshift({ rows: rest, from: p });
      } else {
        // a tie at the end the problem starts from: those rows come first, the rest after them
        steps.push({ say: `${andList(subs[0].map(i => txt[i]))} have ${dTxt(p, d0)}: the ${desc ? 'most' : 'fewest'}.`, hi: hi(p), rk: [], run: S => { S.lit = pp; S.blue = (S.blue || []).concat(subs[0].filter(i => has(i, pp)).map(i => i + '_' + pp)); } });
        queue.unshift({ rows: subs[0], from: p }, { rows: rest, from: p });
      }
    }
    if (queue.length || next !== N + 1) return null;
    const up = R.map((_, i) => i).sort((a, b) => vals[a] - vals[b]), L = desc ? up.slice().reverse() : up, rel = desc ? ' &gt; ' : ' &lt; ', chain = L.map(i => txt[i]).join(rel);
    const E = TK.EQ, B = E.b, last = steps[steps.length - 1];
    if (!last.rk || steps.length < 2 || steps.length > 5) return null;
    last.say += ` So ${SP('a', chain)}.` + E.end('We compare the biggest place first.', `${B(txt[up[0]])} is the smallest. ${B(txt[up[up.length - 1]])} is the greatest.`);
    const run0 = last.run;
    last.run = S => { run0(S); S.lit = null; S.out = []; S.win = []; S.rank = {}; L.forEach((i, k) => { S.rank[i] = k + 1; }); };
    const n = txt.join('').length;
    const eq = done => fitEq(done ? L.map(i => `<span class="eq-a">${esc(txt[i])}</span>`).join(`<span class="eq-op">${rel.trim()}</span>`)
      : `${txt.map(x => E.g(x)).join('<span class="eq-w"></span>')}<span class="eq-op">→</span>${E.a('', false)}`, n + 4, N + 1);
    return { eq, steps: steps.map(st => ({ say: st.say, run: st.run, hi: st.hi })) };
  }
  /* Read or write 1 number (spec 1, the default plan for one number): one place a step, biggest first ("1 ten. Write 1
     in the tens place."), empty places on the left skipped, a 0 inside the number its own step ("No hundreds. Write 0. It
     holds the place."); 5 or more places: one step per period ("2 millions.", "83 thousands.", "12 ones."). */
  // the number in the set-up is not what the problem is about: a number line, an order, a comma, a mistake to find
  const otherJob = t => /\bhalfway|number line|missing numbers|\border\b|\bcompare\b|greater|smaller|smallest|largest|greatest|how far|commas?\b|\bexchange\b|\bcorrect\b|\btrue\b|\bestimate|\bmatch\b|\bwhich (sum|addition)|\bin the table\b/i.test(t);
  function asksNumber(P, val) {
    const t = probWords(P), W = wordNums(t);
    if (!/\b(write|read|say)\b|\bcount\b|\bhow many\b|\b(what|which) (is )?(the |this )?number\b|\bthe number (is|the arrow)\b|\bas a (decimal|number|numeral)\b|\bin (digits|numerals|words)\b|(ones?|tens?|hundreds?|tenths?|hundredths?)\s*(=|is)\s*(\?|_|\.|$)/i.test(t)) return false;
    if (/\d\s*[+\-−–×÷=]|[+\-−–×÷=]\s*[\d(]/.test(t) || otherJob(t)) return false;
    return !(W.length && !W.some(x => near(x.n, val)) && !/\b(write|what|which) (is )?(the |this )?number\b|as a (decimal|number)|\bhow many\b|\bthe number is\b|(ones?|tens?|hundreds?|thousands?|tenths?|hundredths?)\s*(=|is)/i.test(t));
  }
  const NOREAD = /Write <|[<>] or =|\bwhich number has\b|\btakes? away\b|\b(?:how many|there are) [_ ]*(?:ones|tens|hundreds|thousands|ten thousands|tenths|hundredths) (?:are|make|in|equal)\b|\d has [_ ]*(?:ones|tens|hundreds|thousands)\b/i;
  // the problem asks for this number (to read, write or count it)
  function canRead(P, val) {
    const ans = (P.ans || []).filter(Number.isFinite);
    // the problem is about another job with this number (compare it, how many tens are in it, take some away)
    if (NOREAD.test(P.text || '')) return false;
    // no answer to check (or one that is not a number, "the rod"): only when the words ask to write, read or count a
    // number (design review 12 Dec: "Circle the ten: the rod or the cube?" ended "The number is 10.")
    if (!ans.length) return asksNumber(P, val);
    // the answer is this number, and the words do not give it (a sum with 17 in it is not "write 17")
    const tx = probWords(P), sum = /\d\s*[+\-−–×÷]\s*(\d|_|=)|[+\-−–×÷]\s*=/.test(tx);
    return ans.some(x => near(x, val)) && !otherJob(tx) && !((sum || ans.length > 2) && wordNums(tx).some(x => near(x.n, val)));
  }
  function readPlan(S0, P) {
    if (!S0 || !Array.isArray(S0.cols) || (S0.mode !== 'counters' && S0.mode !== 'digits')) return null;
    const cols = S0.cols.slice(), c = p => (S0.n && S0.n[p]) || 0;
    if (cols.some(p => c(p) > 9) || !cols.some(p => c(p))) return null;
    const val = milli({ cols, n: S0.n }) / 1000, ans = (P.ans || []).filter(Number.isFinite);
    if (!canRead(P, val)) return null;
    const E = TK.EQ, B = E.b, place = p => INFO(p)[5];
    const top = cols.find(p => c(p)), use = cols.filter(p => p <= top && (p >= 0 || c(p) || cols.some(q => q < p && c(q))) || p === 0);
    const vt0 = valueTxt({ cols, n: S0.n }), txt = /\.\d*0$/.test(vt0) && !probWords(P).includes(vt0) ? numTxt(val) : vt0, lead = cols.filter(p => p > top);
    // the picture: the digits stay "?" until their step; the empty places on the left stay empty
    const base = S => { S.rev = {}; S.blank = {}; lead.forEach(q => { S.blank[q] = true; }); };
    const end = lst => E.end('Each digit tells how many are in its place.', `${lst.length <= 2 ? lst.join(' and ') : lst.join(', ')} is ${B(txt)}.`);
    let steps, gl;
    if (use.length <= 4) {
      steps = use.map((p, k) => ({ say: c(p) ? `${SP('y', c(p))} ${nmN(p, c(p))}.<br>Write ${c(p)} in the ${place(p)}s place.` : `No ${plural(p)}.<br>Write 0. It holds the place.`,
        hi: [`.pv-col[data-col="${p}"]`, `[data-dg="${p}"] rect`], run: S => { if (!k) base(S); S.rev['d' + p] = true; } }));
      const lst = use.filter(p => c(p)).map(p => `${c(p)} ${nmN(p, c(p))}`);
      steps.push({ say: `${lst.join(', ')}.<br>The number is ${SP('a', txt)}.${end(lst)}`, run: S => { use.forEach(p => { S.rev['d' + p] = true; }); S.rev.n = true; S.dmA = 'n'; } });
      gl = cols.filter(p => c(p)).map(p => `<span class="eq-pv">${E.g(c(p))}<span class="eq-w">${nmN(p, c(p))}</span></span>`);
    } else {
      if (use.some(p => p < 0)) return null;                // a long number with decimals: more than 5 steps
      const PER = [[6, 'million'], [3, 'thousand'], [0, 'one']], pers = PER.map(([lo, nm]) => ({ lo, nm, ps: use.filter(p => p >= lo && p < lo + 3) })).filter(x => x.ps.length);
      const pv = x => x.ps.reduce((a, p) => a + c(p) * Math.pow(10, p - x.lo), 0), pn = (x, v) => v === 1 ? x.nm : x.nm + 's';
      steps = pers.map((x, k) => { const v = pv(x);
        return { say: v ? `${SP('y', fmt(v))} ${pn(x, v)}.` : `No ${x.nm}s.<br>Write 0 in each place. The 0s hold the places.`,
          hi: x.ps.map(p => `.pv-col[data-col="${p}"]`), run: S => { if (!k) base(S); x.ps.forEach(p => { S.rev['d' + p] = true; }); } }; });
      const lst = pers.filter(x => pv(x)).map(x => `${fmt(pv(x))} ${pn(x, pv(x))}`);
      steps.push({ say: `${lst.join(', ')}.<br>The number is ${SP('a', txt)}.${end(lst)}`, run: S => { use.forEach(p => { S.rev['d' + p] = true; }); S.rev.n = true; S.dmA = 'n'; } });
      gl = pers.filter(x => pv(x)).map(x => `<span class="eq-pv">${E.g(fmt(pv(x)))}<span class="eq-w">${pn(x, pv(x))}</span></span>`);
    }
    if (steps.length < 2 || steps.length > 5) return null;
    const giv = gl.length > 2 ? gl.join('') : gl.join('<span class="eq-w">and</span>');
    return { eq: done => `${giv}${EQOP}${E.a(txt, done)}`, steps };
  }

  /* Value of a digit (spec 1): "What is the value of the 6 in 682?" -> "Find the 6. It is in the hundreds place." then
     "6 hundreds is 600."; "The ones digit of 5,462 is" -> "Find the ones place." then "The ones digit is 2." */
  const PLACEW = '(millions?|hundred thousands?|ten thousands?|thousands?|hundreds?|tens?|ones?|tenths?|hundredths?|thousandths?)';
  function valueOf(t) {
    t = String(t || ''); const N = '(\\d[\\d,]*(?:\\.\\d+)?)';
    let m = t.match(new RegExp(`value of (?:the )?(?:digit )?(\\d)\\s+in\\s+(?:the number )?${N}`, 'i')) || t.match(new RegExp(`\\bthe (\\d) in (?:the number )?${N}\\b[^.?]*\\b(worth|stand for|represent|mean)`, 'i'))
      || t.match(new RegExp(`what is the (\\d) worth in ${N}`, 'i')) || t.match(new RegExp(`value of the (\\d)\\.\\s+${N}(?!\\s*[:\\d])`, 'i'));
    if (!m) { const k = t.match(new RegExp(`\\bin ${N},? (?:what is |how much is )?(?:the )(\\d) (?:is )?(?:worth|stand|represent)`, 'i')); if (k) m = [0, k[2], k[1]]; }
    if (m) return { d: +m[1], n: m[2].replace(/,/g, '').replace(/\.$/, '') };
    m = t.match(new RegExp(`\\bthe ${PLACEW} digit (?:of|in) (?:the number )?${N}`, 'i')) || t.match(new RegExp(`\\bwhat digit is in the ${PLACEW} place (?:of|in) (?:the number )?${N}`, 'i'));
    if (m) { const p = pvCol(m[1].replace(/^(\w)/, x => x.toUpperCase()).replace(/s?$/, 's')); return p == null ? null : { p, n: m[2].replace(/,/g, '').replace(/\.$/, '') }; }
    return null;
  }
  function valuePlan(S0, P, q) {
    const w = mkRow(q.n); if (!w) return null;
    const ks = Object.keys(w.d).map(Number), E = TK.EQ, B = E.b, ans = (P.ans || []).filter(Number.isFinite), ntx = rowTxt(w);
    const cols = range(Math.max(...ks, 0), Math.min(...ks, 0));
    if (cols.length > 8) return null;
    const put = S => { S.mode = 'rows'; S.cols = cols.slice(); S.n = {}; cols.forEach(p => { S.n[p] = 0; }); S.rows = [{ d: Object.assign({}, w.d) }]; S.tagRow = true; S.lit = null; S.blue = []; S.out = []; S.win = []; S.tag = null; S.rev = {}; };
    const why = 'The place tells what the digit is worth.';
    if (q.p == null) {
      const at = ks.filter(p => w.d[p] === q.d); if (at.length !== 1 || !q.d) return null;    // the digit twice (or a 0): which one?
      const p = at[0], v = q.d * Math.pow(10, p), vt = numTxt(+v.toFixed(3));
      if (ans.length && !ans.some(x => near(x, v))) return null;
      return { eq: done => `<span class="eq-w">the</span>${E.g(q.d)}<span class="eq-w">in</span>${E.g(ntx)}${EQOP}${E.a(vt, done)}`, steps: [
        { say: `Find the ${SP('y', q.d)}. It is in the ${INFO(p)[5]}s place.`, run: S => { put(S); S.lit = p; }, hi: [`.pv-col[data-col="${p}"]`] },
        { say: `${q.d} ${nmN(p, q.d)} is ${SP('a', vt)}.` + E.end(why, `The ${q.d} is worth ${B(vt)}.`), run: S => { S.lit = null; S.blue = ['0_' + p]; S.tag = { p, t: vt }; } }] };
    }
    const p = q.p; if (w.d[p] == null) return null;
    const dv = w.d[p]; if (ans.length && !ans.some(x => near(x, dv))) return null;
    return { eq: done => `<span class="eq-w">${INFO(p)[5]}s digit of</span>${E.g(ntx)}${EQOP}${E.a(String(dv), done)}`, steps: [
      { say: `Find the ${INFO(p)[5]}s place.`, run: S => { put(S); S.lit = p; }, hi: [`.pv-col[data-col="${p}"]`] },
      { say: `The ${INFO(p)[5]}s digit is ${SP('a', dv)}.` + E.end('Each place holds one digit.', `The ${INFO(p)[5]}s digit of ${ntx} is ${B(dv)}.`), run: S => { S.lit = null; S.blue = ['0_' + p]; } }] };
  }

  /* × and ÷ by 10, 100, 1,000 (spec 1): "Put 47 in the chart." "Times 10: every digit moves 1 place to the left." (the
     digits slide) "Write 0 in the ones place. 47 × 10 = 470." A missing start ("? ÷ 10 = 36") puts 36 in and undoes ÷ 10. */
  function shiftOf(P) {
    const t = probWords(P), N = '(\\d[\\d,]*(?:\\.\\d+)?)', K = '(10|100|1,000|1000)(?![\\d,.]\\d|\\d)';
    const ex = P.ex;
    if (ex && (ex.op === '*' || ex.op === '/') && ex.miss !== 'b' && ex.b != null) {
      if (P10[ex.b] != null && ex.a != null) return { a: ex.a, op: ex.op, k: P10[ex.b] };
      if (ex.op === '*' && P10[ex.a] != null && ex.b != null) return { a: ex.b, op: '*', k: P10[ex.a] };
      return null;
    }
    const xa = P.exA;
    if (xa && (xa.op === '*' || xa.op === '/') && P10[xa.b] != null && xa.r != null) return { r: xa.r, op: xa.op, k: P10[xa.b], miss: true };
    let m = t.match(new RegExp(`(?<![\\d.,])${N}\\s*([×÷])\\s*${K}`));
    if (m) return { a: +m[1].replace(/,/g, ''), op: m[2] === '×' ? '*' : '/', k: P10[+m[3].replace(/,/g, '')] };
    m = t.match(new RegExp(`(?<!\\d[.,]?\\s*)([×÷])\\s*${K}\\s*=\\s*${N}`));
    if (m) return { r: +m[3].replace(/,/g, ''), op: m[1] === '×' ? '*' : '/', k: P10[+m[2].replace(/,/g, '')], miss: true };
    m = t.match(new RegExp(`(10|100|1,000) times (?:the (?:size|value) of|as (?:much|many|big) as|bigger than|greater than) ${N}`, 'i')); if (m && !/\bvalue of the\b/i.test(t)) return { a: +m[2].replace(/,/g, ''), op: '*', k: P10[+m[1].replace(/,/g, '')] };
    m = t.match(new RegExp(`one[- ](tenth|hundredth) (?:of|the size of|as much as) ${N}`, 'i')); if (m) return { a: +m[2].replace(/,/g, ''), op: '/', k: /tenth/i.test(m[1]) ? 1 : 2 };
    return null;
  }
  function shiftPlan(S0, P, q) {
    const E = TK.EQ, B = E.b, K = KTXT[q.k], f = Math.pow(10, q.k), ans = (P.ans || []).filter(Number.isFinite);
    // the chart runs a (start) -> b (end); the problem's answer is b, or the missing start
    const fwd = q.miss ? (q.op === '*' ? '/' : '*') : q.op;
    const a = q.miss ? q.r : q.a, b = +(fwd === '*' ? a * f : a / f).toFixed(6);
    const want = b, A = mkRow(a), Bw = mkRow(b);
    if (!A || !Bw || !(b < 1e7) || Math.abs(b * 1000 - Math.round(b * 1000)) > 1e-6 || Math.abs(a * 1000 - Math.round(a * 1000)) > 1e-6) return null;
    if (ans.length && !ans.some(x => near(x, want))) return null;
    const ka = Object.keys(A.d).map(Number), kb = Object.keys(Bw.d).map(Number), sh = fwd === '*' ? q.k : -q.k;
    // the cards that move: a's digits without a leading 0 ("0.48"); the ones they leave empty get a 0 written (× : the
    // places right of the digits, down to the ones; ÷ : a "0." in front)
    const mv = {}; ka.forEach(p => { if (!(p === 0 && A.d[0] === 0 && ka.length > 1)) mv[p + sh] = A.d[p]; });
    const zs = kb.filter(p => mv[p] == null);
    if (kb.some(p => mv[p] != null && mv[p] !== Bw.d[p])) return null;
    const cols = range(Math.max(...ka, ...kb, 0), Math.min(...ka, ...kb, 0));
    if (cols.length > 8) return null;
    const at = mv0 => { const o = {}; Object.keys(mv0).forEach(p => { if (+p <= 6 && +p >= -3) o[p] = mv0[p]; }); return o; };
    const put = S => { S.mode = 'rows'; S.cols = cols.slice(); S.n = {}; cols.forEach(p => { S.n[p] = 0; }); S.rows = [{ d: Object.assign({}, A.d) }]; S.tagRow = false; S.lit = null; S.blue = []; S.out = []; S.win = []; S.rev = {}; };
    const at2 = at(mv); Object.keys(at2).forEach(p => { if (Bw.d[p] == null) delete at2[p]; });     // a 0 that moves past the chart's last place goes
    const opW = fwd === '*' ? `Times ${K}` : `Divide by ${K}`, side = fwd === '*' ? 'left' : 'right', pl = q.k > 1 ? 'places' : 'place';
    zs.sort((x, y) => y - x); const zw = zs.map(plural), zTxt = zs.length ? `Write 0 in the ${andList(zw)} place${zs.length > 1 ? 's' : ''}.` : 'Read the chart.';
    const at3 = Object.assign({}, Bw.d), ta = numTxt(a), tb = numTxt(b), sym = o => o === '*' ? '×' : '÷';
    const line = q.miss ? `${ta} ${sym(fwd)} ${K} = ${tb}, so ${SP('a', tb)} ${sym(q.op)} ${K} = ${ta}.` : `${ta} ${sym(q.op)} ${K} = ${SP('a', tb)}.`;
    const echo = q.miss ? `${B(tb)} ${q.op === '*' ? 'times' : 'divided by'} ${K} is ${ta}.` : `${ta} ${q.op === '*' ? 'times' : 'divided by'} ${K} is ${B(tb)}.`;
    const steps = [
      { say: `Put ${SP('y', ta)} in the chart.`, run: S => put(S) },
      { say: `${q.miss ? `Undo ${sym(q.op)} ${K}: ${fwd === '*' ? 'times' : 'divide by'} ${K}.<br>` : `${opW}: `}${q.miss ? 'Every' : 'every'} digit moves ${q.k} ${pl} to the ${side}.`,
        run: S => { S.rows = [{ d: at2, gap: zs.slice() }]; S.slide = -sh; }, anim: ctx => slideAnim(ctx),
        // Try it: the student slides the digits (tap an arrow: 1 place)
        try: { move: true, ask: `${q.miss ? `Undo ${sym(q.op)} ${K}: ${fwd === '*' ? 'times' : 'divide by'} ${K}.` : `${opW}.`}<br>Slide the digits. Tap an arrow.`, start: S => { S.tagRow = true; S.tm = { t: 'slide', sh: 0, want: sh, d: Object.assign({}, A.d) }; },
          check: S => { const n = S.tm.sh; return n === sh ? true : !n ? 'Tap an arrow to slide the digits.' : n * sh < 0 ? `${fwd === '*' ? 'Times makes the number bigger' : 'Divide makes the number smaller'}. Slide the other way.` : `You moved ${Math.abs(n)} place${Math.abs(n) === 1 ? '' : 's'}. Count the zeros in ${K}.`; } } },
      { say: `${zTxt}<br>${line}` + E.end('Each place is 10 times the place on its right.', echo),
        run: S => { S.rows = [{ d: at3 }]; S.slide = 0; S.blue = zs.length ? zs.map(p => '0_' + p) : Object.keys(at3).map(p => '0_' + p); } }];
    const eq = q.miss ? done => `${E.a(tb, done)}${E.op(q.op)}${E.g(K)}${EQOP}${E.g(ta)}` : done => `${E.g(ta)}${E.op(q.op)}${E.g(K)}${EQOP}${E.a(tb, done)}`;
    return { eq, steps };
  }
  // Try it: the digits, and an arrow to each side under them; a tap moves every digit 1 place
  function slideHand(ctx, G) {
    const s = ctx.s, m = s.tm, y = G.by + 8 + G.RH + 2, w = Math.min(230, G.W * 0.3), at = sh => { const o = {}; let ok = true; Object.keys(m.d).map(Number).forEach(p => { if (sh && !p && !m.d[0] && Object.keys(m.d).length > 1 && Math.max(...Object.keys(m.d).map(Number)) === 0) return; if (s.cols.includes(p + sh)) o[p + sh] = m.d[p]; else if (m.d[p]) ok = false; }); return ok && Object.keys(o).length ? o : null; };
    const go = k => () => { const o = at(m.sh + k); if (!o) return false; m.sh += k; s.rows = [{ d: o }]; s.slide = -k; ctx._anim = () => { slideAnim(ctx); }; };
    HAND.show(ctx, [{ b: [G.W / 2 - w - 12, y, w, 62], k: 'left', l: 'Move the digits 1 place left', f: go(1) }, { b: [G.W / 2 + 12, y, w, 62], k: 'right', l: 'Move the digits 1 place right', f: go(-1) }]);
  }
  // the digits slide from where they were (s.slide places; a CSS move, so nothing to undo)
  function slideAnim(ctx) {
    const s = ctx.s, G = geo(s), k = s.slide || 0; if (!k || !ctx.v || !ctx.v.box) return null;
    const els = [...ctx.v.box.querySelectorAll('.pv-rc:not(.gap)')];
    els.forEach(el => { el.style.transition = 'none'; el.style.transform = `translate(${-k * G.cw}px,0)`; });
    void ctx.v.box.getBoundingClientRect();
    const t = setTimeout(() => els.forEach(el => { el.style.transition = 'transform .9s ease-in-out'; el.style.transform = 'translate(0,0)'; }), 30);
    return { stop: () => { clearTimeout(t); els.forEach(el => { el.style.transition = ''; el.style.transform = ''; }); } };
  }

  /* ================================================================ one number, one question (22 Dec): the place value
     problems that the chart, the base-ten blocks and the arrow cards share, read from the problem's words and worked
     through in the same words in all three. placeRead(P, v) -> null, or
       { kind, v: the number to show first, steps: [{ say, lit: [places], open: [places], v: the number now, blue: [places],
         tag: { p, t }, brk: a place whose 1 is broken into 10 }], eq }
     A step only says what changes; each tool draws it its own way. The answer is blue in the last step only, which ends
     with Why and Class echo. The kinds: round · times (the 5 in 500 is 10 times the 5 in 50) · value (of a digit) · words
     (76 -> seventy-six) · count (how many tens, how many ones) · parts (346 = 300 + ? + 6) · change (10 more, 3 counters
     more, the next number) · shift (× ÷ 10, 100, 1,000) · tens (70 × 4 = 28 tens) · ten (10 tens make 1 hundred) */
  const PNAME = { million: 6, 'hundred thousand': 5, 'ten thousand': 4, thousand: 3, hundred: 2, ten: 1, one: 0, tenth: -1, hundredth: -2, thousandth: -3 };
  const PW = '(hundred thousandth|ten thousandth|hundred thousand|ten thousand|thousandth|hundredth|tenth|million|thousand|hundred|ten|one)s?';
  const pOf = w => PNAME[String(w).toLowerCase().replace(/s$/, '')];
  const E3 = v => Math.round(v * 1000), fromE3 = m => numTxt(m / 1000), dAt = (v, p) => Math.floor(E3(v) / Math.pow(10, p + 3) + 1e-9) % 10;
  const topP = v => Math.max(0, String(Math.floor(v)).length - 1);
  const ORD = '(?:I Do|We Do|You Do|Extra Practice|Warm-?up|Exit(?: ticket)?|Check)';
  // the problem's own words: no lesson title, section name, stars or the Steps buttons (they have numbers and "round" in them)
  function probWords(P) {
    let t = String(P.text || '').replace(/MMake it\s*›?\s*/g, ' ').replace(/SSee it\s*›?\s*/g, ' ').replace(/WWrite it\s*›?\s*/g, ' ').replace(/KKnow it/g, ' ').replace(/★/g, ' ').replace(/\s+/g, ' ').trim();
    t = t.replace(new RegExp('^' + ORD, 'i'), '').trim();
    const ti = String((window.LESSON || {}).title || '').trim(); if (ti && t.startsWith(ti)) t = t.slice(ti.length).trim();
    // the answer printed after the problem runs into it: "Find 24 ÷ 10.24 ÷ 10 = 2.4", "37 = 30 + 3730"
    t = t.replace(/(\d[\d,.]*) ?([×÷+−]) ?(\d[\d,]*)\.\1 ?\2 ?\3(?= ?=)/g, '$1 $2 $3. $1 $2 $3').replace(/(?<![\d.])(\d+) = (\d+) \+ \1\2(?!\d)/g, '$1 = $2 + ?');
    t = t.replace(/([A-Za-z]{2}[.:])(?=\d)/g, '$1 ');
    return t.replace(/\bQR\s*(?=\d)|(?<=\d)\s*(?:dh|cm|km|kg|mL|dirhams?|riyals?)\b|\$(?=\d)/g, ' ').replace(/\s+/g, ' ').trim();
  }
  const NUM = '(\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?|\\d+(?:\\.\\d+)?)', nv = x => +String(x).replace(/,/g, '');
  const wordsOfN = n => { const W = window.AwsajP1 && window.AwsajP1.words; if (!W) return null;
    // American style, as in the lessons: "two hundred nineteen thousand, five hundred sixty-three" (no "and")
    const u = x => W(x).replace(/ and /g, ' '), th = Math.floor(n / 1000), r = n % 1000; return n < 1000 ? u(n) : u(th) + ' thousand' + (r ? ', ' + u(r) : ''); };
  const A1 = x => SP('a', x), Y1 = x => SP('y', x), EE = () => TK.EQ;
  function placeRead(P, v0) {
    const t = probWords(P), ans = (P.ans || []).filter(Number.isFinite), v = nv(v0), E = EE(), B = E.b, has = x => ans.some(y => near(y, x)), okR = x => !ans.length || has(x);
    if (!Number.isFinite(v) || !mkRow(v)) return null;
    const inT = x => { const s = String(x).replace('.', '\\.'); return new RegExp(`(?<![\\d.])${s}(?!\\d|\\.\\d)`).test(t.replace(/(\d),(?=\d{3})/g, '$1')); };
    const N = numTxt(v), pl = p => plural(p), n1 = p => INFO(p)[5];
    let m;

    /* ---- round to a place: the digit in that place, the next digit, stay or go up */
    if (/\bround|nearest|estimate/i.test(t)) {
      const TG = [...t.matchAll(new RegExp(`nearest\\s+(?:${PW}\\b|(whole number|riyal|dollar|1,000,000|100,000|10,000|1,000|1000|100|10)\\b)`, 'gi'))].map(x => x[1] ? pOf(x[1]) : /whole|riyal|dollar/i.test(x[2]) ? 0 : String(nv(x[2])).length - 1);
      const dp = t.match(/to (\d|one|two) decimal places?/i); if (dp) TG.push(-({ one: 1, two: 2 }[dp[1].toLowerCase()] || +dp[1]));
      const title = String((window.LESSON || {}).title || '').match(/nearest ([\d,]+)/i); if (!TG.length && title && /\brounds to\b/i.test(t)) TG.push(String(nv(title[1])).length - 1);
      const more = t.match(/nearest 10, 100 and 1,000/i); if (more) TG.push(1, 2, 3);
      const set = [...new Set(TG)]; if (set.length > 1) return roundAll(v, set, t, ans); if (set.length !== 1 || set[0] == null || !inT(v)) return null;
      const arrow = new RegExp(`(?<![\\d.,])${N.replace(/\./g, '\\.')} ?→`).test(t), claim = new RegExp(`${N.replace(/\./g, '\\.')} rounds to\\s*_*\\.?$`).test(t);
      if ((!arrow && /→/.test(t)) || /\bcircle all\b|true|false|smallest|greatest whole|numbers? that rounds?|which number/i.test(t)) return null;
      const plainRound = new RegExp(`\\bround\\s+\\$?${numTxt(v).replace(/[.]/g, '\\.')}(?![\\d])`, 'i').test(t) && (t.match(/\bround\b/gi) || []).length === 1;
      const others = plainRound ? [] : wordNums(t.replace(/to \d decimal places?/i, ' ').replace(/\b[a-h]\)/g, ' ')).map(x => x.n);
      const p = set[0], u = Math.pow(10, p + 3), M = E3(v); if (!(p > -3) || M % u === 0) return null;
      const lo = Math.floor(M / u) * u, hi = lo + u, d = dAt(v, p), nx = dAt(v, p - 1), up = nx >= 5, R = (up ? hi : lo) / 1000;
      if (!okR(R) || (!arrow && !claim && ans.length > 1 && ans.some(x => !near(x, R) && !inT(x))) || p > topP(v) + 1) return null;
      if (!arrow && !ans.length && others.filter(x => !near(x, v) && !near(x, Math.pow(10, p)) && Math.abs(E3(x) - M) > u * 1.01).length) return null;
      const f = x => { const s = numTxt(x / 1000); if (p >= 0) return s; const [i, k = ''] = s.split('.'); return i + '.' + k.padEnd(-p, '0'); }, near1 = p > 0 ? fmt(Math.pow(10, p)) : p === 0 ? 'whole number' : n1(p), half = f(lo / 1) && fromE3(lo + u / 2);
      return { kind: 'round', v: N, eq: done => `<span class="eq-w">Round</span>${E.g(N)}<span class="eq-op">→</span>${E.a(f(up ? hi : lo), done)}`, steps: [
        { say: `Round to the nearest ${near1}.<br>Find the ${pl(p)}: ${Y1(d)}.`, lit: [p], open: 'all' },
        { say: `${N} is between ${f(lo)} and ${f(hi)}.<br>Halfway is ${half}.`, lit: [p], open: 'all' },
        { say: `Look at the next place: ${nx} ${nmN(p - 1, nx)}.<br>${nx >= 5 ? (M === lo + u / 2 ? 'It is halfway. Halfway rounds up.' : `5 or more: ${N} is closer to ${f(hi)}.`) : `Less than 5: ${N} is closer to ${f(lo)}.`}`, lit: [p - 1], open: 'all' },
        { say: `${N} rounds to ${A1(f(up ? hi : lo))}.` + E.end(M === lo + u / 2 ? 'Halfway rounds up.' : `${N} is ${up ? 'more' : 'less'} than halfway (${half}).`, `${N} rounds to ${B(f(up ? hi : lo))}.`), v: numTxt(R), lit: [], open: 'all', blue: 'all' }] };
    }

    /* ---- the 5 in 500 and the 5 in 50: 10 times */
    m = t.match(new RegExp(`the (\\d) in ${NUM} and the \\1 in ${NUM}`, 'i'));
    let a = 0, b = 0;
    if (m) { a = nv(m[2]); b = nv(m[3].replace(new RegExp(`\\.${String(nv(m[2])).replace('.', '\\.')}$`), '')); if (!(b < a)) { const s = String(m[3]).split('.')[0]; b = nv(s); } }
    else { m = t.match(new RegExp(`the (\\d) in the ${PW} place and the \\1 in the ${PW} place`, 'i')); if (m) { a = +m[1] * Math.pow(10, pOf(m[2])); b = +m[1] * Math.pow(10, pOf(m[3])); } }
    let dvd = null;
    if (!m) { m = t.match(new RegExp(`compare the two (\\d)s in ${NUM}`, 'i')); const ps = m && near(nv(m[2]), v) ? topDown(v).filter(p => dAt(v, p) === +m[1]) : []; if (ps.length === 2) [a, b] = ps.map(p => +(m[1] * Math.pow(10, p)).toFixed(3)); else m = null; }
    if (!m) { m = t.match(new RegExp(`(?<![\\d.])${NUM} is (?:_+ )?times ${NUM}`, 'i')) || (dvd = t.match(new RegExp(`(?<![\\d.,])${NUM} ÷ ${NUM}(?![\\d,]*\\d)(?!\\s*=\\s*\\d+\\.?$)`))); const x = m && nv(m[1]), y = m && nv(m[2]), one = z => topDown(z).filter(p => dAt(z, p)), px = m && mkRow(x) && mkRow(y) ? one(x) : [], py = px.length ? one(y) : [];
      if (px.length === 1 && py.length === 1 && dAt(x, px[0]) === dAt(y, py[0]) && y >= (dvd ? 10 : 0) && (near(v, x) || near(v, y)) && !/how many|share|each/i.test(t)) { m = [0, dAt(x, px[0])]; a = x; b = y; } else { m = null; dvd = null; } }
    if (m && (dvd || /times/i.test(t)) && a > b && b > 0) {
      const d = +m[1], pa = Math.round(Math.log10(a / d)), pb = Math.round(Math.log10(b / d)), k = pa - pb, K = Math.pow(10, k);
      if (near(d * Math.pow(10, pa), a) && near(d * Math.pow(10, pb), b) && k > 0 && k < 4 && okR(K)) return { kind: 'times', v: numTxt(b), hold: pa, eq: dvd ? done => `${E.g(numTxt(a))}${E.op('/')}${E.g(numTxt(b))}${EQOP}${E.a(fmt(K), done)}` : done => `${E.g(numTxt(a))}${EQOP}${E.a(fmt(K), done)}${E.op('*')}${E.g(numTxt(b))}`, steps: [
        { say: `${numTxt(b)} is ${d} ${nmN(pb, d)}.`, lit: [pb], open: 'all', v: numTxt(b) },
        { say: `${numTxt(a)} is ${d} ${nmN(pa, d)}.<br>The ${d} moves ${k} place${k > 1 ? 's' : ''} to the left.`, lit: [pa], open: 'all', v: numTxt(a) },
        { say: `${k > 1 ? Array(k).fill('10').join(' × ') + ` = ${fmt(K)}. ` : ''}So ${numTxt(a)} is ${dvd ? fmt(K) : A1(fmt(K))} times ${numTxt(b)}.${dvd ? `<br>${numTxt(a)} ÷ ${numTxt(b)} = ${A1(fmt(K))}.` : ''}` + E.end('One place to the left is 10 times as much.', dvd ? `${numTxt(a)} divided by ${numTxt(b)} is ${B(fmt(K))}.` : `${numTxt(a)} is ${B(fmt(K))} times ${numTxt(b)}.`), v: numTxt(a), lit: [], open: 'all', blue: [pa] }] };
    }

    /* ---- the value of a digit (also "each 6 in 6,600", "the 8 is worth, the 7 is worth") */
    const q = valueOf(t);
    if (q && near(nv(q.n), v)) {
      const r = valuePlan(null, P, q); if (!r) return null;
      const p = q.p != null ? q.p : Object.keys(mkRow(v).d).map(Number).find(x => mkRow(v).d[x] === q.d), d = dAt(v, p), vt = numTxt(d * Math.pow(10, p));
      return { kind: 'value', v: N, eq: r.eq, steps: [Object.assign({}, r.steps[0], { lit: [p], open: 'all', run: null }), Object.assign({}, r.steps[1], { lit: [p], open: 'all', blue: [p], tag: q.p == null ? { p, t: vt } : null, run: null })] };
    }
    m = t.match(new RegExp(`(?:value of|write the value of) each (\\d) in ${NUM}`, 'i'));
    let D2 = m && near(nv(m[2]), v) ? topDown(v).filter(p => dAt(v, p) === +m[1]) : null;
    if (!D2) { m = t.match(/\bthe (\d) has a (greater|smaller|bigger) value than the (\d)/i); if (m && inT(v)) { const f = d => topDown(v).filter(p => dAt(v, p) === d); if (f(+m[1]).length === 1 && f(+m[3]).length === 1) D2 = [f(+m[1])[0], f(+m[3])[0]]; } }
    if (D2 && D2.length === 2) {
      const val = p => numTxt(dAt(v, p) * Math.pow(10, p)), [p1, p2] = D2;
      if (!ans.length || (has(nv(val(p1))) && has(nv(val(p2))))) return { kind: 'value', v: N, eq: null, steps: [
        { say: `Find the ${Y1(dAt(v, p1))} in the ${n1(p1)}s place.<br>${dAt(v, p1)} ${nmN(p1, dAt(v, p1))} is ${val(p1)}.`, lit: [p1], open: 'all' },
        { say: `Find the ${Y1(dAt(v, p2))} in the ${n1(p2)}s place.<br>${dAt(v, p2)} ${nmN(p2, dAt(v, p2))} is ${val(p2)}.`, lit: [p2], open: 'all' },
        { say: `The values are ${A1(val(p1))} and ${A1(val(p2))}.` + E.end('The place tells what the digit is worth.', `${B(val(p1))} and ${B(val(p2))}.`), lit: [], open: 'all', blue: [p1, p2] }] };
    }

    /* ---- which place is the 7 in? */
    m = t.match(new RegExp(`\\bin ${NUM},? (?:which|what) (?:column|place) is the (\\d)`, 'i')); if (!m) { const k = t.match(new RegExp(`${NUM}: (?:which place is the (\\d)|the (\\d) is in (?:which|what) place)`, 'i')); if (k) m = [0, k[1], k[2] || k[3]]; }
    if (m && near(nv(m[1]), v)) {
      const at = topDown(v).filter(p => dAt(v, p) === +m[2]), p = at[0]; if (at.length !== 1) return null;
      const rt = []; for (let q = Math.min(0, ...topDown(v)); q < p; q++) rt.push(q);
      return { kind: 'where', v: N, eq: done => `<span class="eq-w">the</span>${E.g(m[2])}<span class="eq-w">in</span>${E.g(N)}${EQOP}${E.a(pl(p), done)}`, steps: [
        { say: `Find the ${Y1(m[2])} in ${N}.`, lit: [p], open: 'all' },
        ...(rt.length && p > 0 && v % 1 === 0 ? [{ say: `Count the places from the right:<br>${rt.concat(p).slice(0, rt.length > 3 ? 3 : 9).map(q => INFO(q)[5] + 's').join(', ')}${rt.length > 3 ? ' ...' : ''}`, lit: rt, open: 'all' }] : []),
        { say: `The ${m[2]} is in the ${A1(pl(p))} place.` + E.end('Each place has its own name.', `The ${m[2]} is in the ${B(pl(p))} place.`), lit: [], open: 'all', blue: [p] }] };
    }
    /* ---- 832 has ? tens: the digit in that place */
    m = t.match(new RegExp(`(?<![\\d.,])${NUM} has (?:_+ )?${PW}(?=[ .]|$)`, 'i'));
    if (m && near(nv(m[1]), v) && has(dAt(v, pOf(m[2]))) && topP(v) > pOf(m[2]) && !/true|says|right/i.test(t)) {
      const p = pOf(m[2]), d = dAt(v, p);
      return { kind: 'where', v: N, eq: done => `${E.g(N)}<span class="eq-w">has</span>${E.a(d, done)}<span class="eq-w">${nmN(p, d)}</span>`, steps: [
        { say: `Look at ${Y1(N)}.<br>Find the ${n1(p)}s place.`, lit: [], open: 'all' }, { say: `Read the digit in the ${n1(p)}s place.`, lit: [p], open: 'all' },
        { say: `${N} has ${A1(d)} ${nmN(p, d)}.` + E.end('Each digit tells how many are in its place.', `${N} has ${B(d)} ${nmN(p, d)}.`), lit: [], open: 'all', blue: [p] }] };
    }

    /* ---- write it in words */
    const wide = /\bexpanded form\b/i.test(t);      // both: the parts first, then the words
    if (/\bin words\b|\bthe word\b/i.test(t) && !wide && inT(v) && Number.isInteger(v) && v < 1e6 && !has(v) && !/circle all|spell/i.test(t)) {
      const W = wordsOfN(v), C = chunks(v); if (!W || !C) return null;
      const st = v < 20 ? [{ say: v < 10 ? `${v} ${nmN(0, v)}.` : v === 10 ? '1 ten and 0 ones.' : `1 ten and ${v - 10} ${nmN(0, v - 10)}.<br>We have one word for this number.`, lit: v < 10 ? [0] : [1, 0], open: v < 10 ? [0] : [1, 0] }]
        : C.map(c => ({ say: `${c.n} ${c.name}.<br>We say: ${wordsOfN(c.val)}.`, lit: c.ps, open: c.ps }));
      if (st.length > 1 && v % 100 > 9 && v % 100 < 20) { st.splice(st.length - 2, 2, { say: `1 ten and ${v % 10} ${nmN(0, v % 10)}.<br>We say: ${wordsOfN(v % 100)}.`, lit: [1, 0], open: [1, 0] }); }
      return { kind: 'words', v: N, eq: done => `${E.g(N)}${EQOP}${E.a(W, done)}`, steps: [...st, { say: `${N} in words is ${A1(W)}.` + E.end('Say each place, biggest first.', `${N} is ${B(W)}.`), lit: [], open: 'all' }] };
    }

    /* ---- 346 = 300 + ? + 6 ; expanded form ; partition */
    const plain = t.replace(/(\d),(?=\d{3}(?!\d))/g, '$1');
    m = new RegExp(`(?<![\\d.])${String(v).replace('.', '\\.')}\\s*=\\s*([\\d.?\\s+]*\\+[\\d.?\\s+]*)`).exec(plain);
    // the answer printed after the blanks: "2156 = 2000 + + + 100, 50, 6"
    if (m && /^\s*[,;]/.test(plain.slice(m.index + m[0].length)) && /\+\s*[\d.]+\s*$/.test(m[1])) m = [m[0], m[1].replace(/[\d.]+\s*$/, '')];
    if (!m && wide && !/circle|which|match/i.test(t)) m = ['', ''];
    if (m && inT(v)) {
      const all = topDown(v).filter(p => dAt(v, p)), val = p => +(dAt(v, p) * Math.pow(10, p)).toFixed(3), gv = m[1].split('+').map(x => x.trim()).filter(x => /^\d/.test(x)).map(x => +x.split(/\s/)[0]), given = gv.length === all.length && /^\s*\+\s*\+/.test(m[1]) ? [] : gv;      // only blanks, the answer printed after them
      const miss = all.filter(p => !given.some(x => near(x, val(p)))), bad = given.some(x => !all.some(p => near(val(p), x)));
      if (!bad && miss.length && all.length > 1 && all.length < 8 && miss.every(p => okR(val(p)))) {
        const T = p => numTxt(val(p)), lst = all.map(T);
        const st = miss.length === 1 ? all.filter(p => !miss.includes(p)).slice(0, 0) : [];
        void st;
        const steps = all.length <= 4 ? all.map(p => ({ say: `The ${dAt(v, p)} is in the ${n1(p)}s place.<br>${dAt(v, p)} ${nmN(p, dAt(v, p))}${miss.includes(p) ? '.' : ` is ${T(p)}.`}`, lit: [p], open: 'all', out: [p] }))
          : miss.length > 3 ? [all.slice(0, Math.ceil(all.length / 2)), all.slice(Math.ceil(all.length / 2))].map(L => ({ say: L.map(p => `${dAt(v, p)} ${nmN(p, dAt(v, p))}`).join('<br>') + '.', lit: L, open: 'all', out: L }))
          : [{ say: `Look at each digit of ${Y1(N)}.<br>Each digit has its own value.`, lit: all, open: 'all' }, { say: `We have ${andList(all.filter(p => !miss.includes(p)).map(T)) || 'no parts yet'}.<br>Find the ${andList(miss.map(p => pl(p)))}.`, lit: miss, open: 'all', out: miss }];
        const wd = wide && /\bin words\b/i.test(t) && wordsOfN(v);
        steps.push({ say: `${N} = ${all.map(p => miss.includes(p) ? A1(T(p)) : T(p)).join(' + ')}.${wd ? `<br>In words: ${A1(wd)}.` : ''}` + E.end('The values of the digits make the number.', `${N} is ${lst.length < 5 ? lst.map((x, i) => miss.includes(all[i]) ? B(x) : x).join(' plus ') : lst.map((x, i) => miss.includes(all[i]) ? B(x) : x).join(', ')}.`), lit: [], open: 'all', blue: miss, out: all });
        return { kind: 'parts', v: N, eq: done => fitEq(`${E.g(N)}${EQOP}` + all.map(p => miss.includes(p) ? E.a(T(p), done) : E.g(T(p))).join(E.op('+')), N.length + lst.join('').length, all.length + 1), steps };
      }
    }

    /* ---- 300 + 40 + 6 = ? : one part for each place */
    m = new RegExp(`((?:\\d+(?:\\.\\d+)?\\s*\\+\\s*)+\\d+(?:\\.\\d+)?)\\s*=\\s*(?:\\?|_+)?\\s*\\.?$`).exec(plain);
    if (m) {
      const L = m[1].split('+').map(x => +x), ps = L.map(x => { const d = topDown(x).filter(p => dAt(x, p)); return d.length === 1 ? d[0] : null; }), R = +L.reduce((x, y) => x + y, 0).toFixed(3);
      if (!ps.includes(null) && new Set(ps).size === ps.length && okR(R) && mkRow(R) && L.length < 6 && (L.length > 2 || Math.abs(ps[0] - ps[1]) > 0)) {
        const O = ps.map((p, i) => [p, L[i]]).sort((x, y) => y[0] - x[0]);
        const C = O.length < 5 ? O.map(([p, x]) => ({ say: `${numTxt(x)} is ${dAt(x, p)} ${nmN(p, dAt(x, p))}.<br>Put ${dAt(x, p)} in the ${n1(p)}s place.`, ps: [p] })) : [{ say: `Each part goes in its own place.<br>${andList(O.slice(0, 3).map(([p, x]) => `${dAt(x, p)} ${nmN(p, dAt(x, p))}`))}.`, ps: O.slice(0, 3).map(x => x[0]) }, { say: `Then ${andList(O.slice(3).map(([p, x]) => `${dAt(x, p)} ${nmN(p, dAt(x, p))}`))}.`, ps: O.slice(3).map(x => x[0]) }];
        const z = topDown(R).filter(p => !dAt(R, p) && p < O[0][0]);
        let sum = 0; const st = C.map(c => { c.ps.forEach(p => { sum += O.find(x => x[0] === p)[1]; }); return { say: c.say, lit: c.ps, v: numTxt(+sum.toFixed(3)), open: c.ps, add: true }; });
        return { kind: 'join', v: numTxt(R), eq: done => fitEq(L.map(x => E.g(numTxt(x))).join(E.op('+')) + EQOP + E.a(numTxt(R), done), m[1].length + 4, L.length + 1), steps: [...st, { say: (z.length ? `Write 0 for ${andList(z.map(p => pl(p)))}.<br>` : '') + `The number is ${A1(numTxt(R))}.` + E.end('Each digit tells how many are in its place.', L.length < 4 ? `${L.map(numTxt).join(' plus ')} is ${B(numTxt(R))}.` : `The number is ${B(numTxt(R))}.`), v: numTxt(R), lit: [], open: 'all', blue: 'all' }] };
      }
    }

    /* ---- more and less: 10 more than 46; add 3 counters to the ten thousands; 300,000, 400,000, ? */
    let ch = null;
    m = t.match(new RegExp(`\\b(add|put in|take away|take|remove) (\\d) (?:more )?counters? (?:to|in|from) the ${PW}\\b`, 'i')); if (m) ch = { v, p: pOf(m[3]), n: /add|put/i.test(m[1]) ? +m[2] : -m[2] };
    if (!ch) { m = t.match(new RegExp(`(?<![\\d.,])(1,000,000|100,000|10,000|1,000|1000|100|10|1|0\\.1|0\\.01|0\\.001) (more|less) than ${NUM}`, 'i')); if (m) ch = { v: nv(m[3]), p: Math.round(Math.log10(nv(m[1]))), n: /more/i.test(m[2]) ? 1 : -1, by: m[1] }; }
    if (!ch) { m = t.match(new RegExp(`(?<![\\d.,])([2-9])(0*) (more|less) than ${NUM}`, 'i')); if (m) ch = { v: nv(m[4]), p: m[2].length, n: (/more/i.test(m[3]) ? 1 : -1) * m[1], by: m[1] + m[2] }; }
    if (!ch) { m = (t + ' ').match(new RegExp(`^(?:[A-Za-z ,.?:]|in \\d+0s)*((?:${NUM},\\s+){2,})\\s*(?:_+|\\?|□)?\\s*,?\\s*\\.?$`)); if (m) { const L = [...m[1].matchAll(new RegExp(NUM + ',\\s+', 'g'))].map(x => nv(x[1])), df = E3(L[1]) - E3(L[0]), p = Math.round(Math.log10(Math.abs(df))) - 3; if (df && L.every((x, i) => !i || E3(x) - E3(L[i - 1]) === df) && Math.pow(10, p + 3) === Math.abs(df)) ch = { v: L[L.length - 1], p, n: Math.sign(df), seq: true, near: true }; } }
    if (ch && ch.p != null && (inT(ch.v) || ch.near || near(ch.v, v))) {
      const { p, n } = ch, R = (E3(ch.v) + n * Math.pow(10, p + 3)) / 1000, d = dAt(ch.v, p), k = Math.abs(n), V = numTxt(ch.v), Rt = numTxt(R), nd = d + n;
      if (R < 0 || !okR(R) || !mkRow(R)) return null;
      const cross = nd > 9 || nd < 0, amt = `${k} ${nmN(p, k)}`;
      const mid = cross ? (nd > 9 ? `${d} ${nmN(p, d)} and ${amt} is ${nd} ${pl(p)}.<br>10 ${pl(p)} make 1 ${n1(p + 1)}.` : `There ${d === 1 ? 'is' : 'are'} ${d || 'no'} ${nmN(p, d)}: not enough.<br>Exchange 1 ${n1(nextUp(ch.v, p))} for 10 ${pl(nextUp(ch.v, p) - 1)}.`) : `${n > 0 ? 'Add' : 'Take away'} ${amt}: ${d} ${n > 0 ? '+' : '−'} ${k} = ${nd}.<br>The other digits stay the same.`;
      return { kind: 'change', v: V, eq: done => `${E.g(V)}${E.op(n > 0 ? '+' : '-')}${E.g(numTxt(k * Math.pow(10, p)))}${EQOP}${E.a(Rt, done)}`, steps: [
        { say: ch.seq ? `The numbers go ${n > 0 ? 'up' : 'down'} by ${numTxt(Math.pow(10, p))}.<br>Start at ${Y1(V)}. Look at the ${pl(p)}: ${d}.` : `Show ${Y1(V)}.<br>Look at the ${pl(p)}: ${d}.`, lit: [p], open: 'all' },
        { say: mid, lit: cross ? [p + 1, p].filter(x => x <= 6) : [p], v: Rt, open: cross ? 'all' : 'all', hideNew: true },
        { say: `${k > 1 || ch.by == null ? '' : ''}${ch.seq ? 'The next number is' : 'The number is now'} ${A1(Rt)}.` + E.end(cross ? (n > 0 ? `10 ${pl(p)} are the same amount as 1 ${n1(p + 1)}. So the next place changes too.` : `1 ${n1(p + 1)} is the same amount as 10 ${pl(p)}. So the next place changes too.`) : `We ${n > 0 ? 'added' : 'took away'} only ${pl(p)}. So only the ${pl(p)} digit changes.`, `${numTxt(k * Math.pow(10, p))} ${n > 0 ? 'more' : 'less'} than ${V} is ${B(Rt)}.`), v: Rt, lit: [], open: 'all', blue: cross ? 'all' : [p] }] };
    }

    /* ---- × and ÷ by 10, 100, 1,000 */
    const s = shiftOf(P);
    if (s && s.k) {
      const f = Math.pow(10, s.k), fwd = s.miss ? (s.op === '*' ? '/' : '*') : s.op, x = s.miss ? s.r : s.a, R = +(fwd === '*' ? x * f : x / f).toFixed(6), K = KTXT[s.k];
      if (!okR(R) || !mkRow(R) || !mkRow(x) || Math.abs(R * 1000 - Math.round(R * 1000)) > 1e-6 || x === 0) return null;
      const X = numTxt(x), Rt = numTxt(R), ps = topDown(x).filter(p => dAt(x, p)), k = fwd === '*' ? s.k : -s.k; if (ps.length > 4) return null;
      const w = fwd === '*' ? '×' : '÷', o = s.op === '*' ? '×' : '÷';
      return { kind: 'shift', v: X, eq: s.miss ? done => `${E.a(Rt, done)}${E.op(s.op)}${E.g(K)}${EQOP}${E.g(X)}` : done => `${E.g(X)}${E.op(s.op)}${E.g(K)}${EQOP}${E.a(Rt, done)}`, steps: [
        { say: s.miss ? `Undo ${o} ${K}: start at ${Y1(X)} and ${fwd === '*' ? 'multiply' : 'divide'} by ${K}.` : `Show ${Y1(X)}: ${andList(ps.map(p => `${dAt(x, p)} ${nmN(p, dAt(x, p))}`))}.`, lit: [], open: 'all' },
        { say: ps.slice(0, 3).map(p => `${dAt(x, p)} ${nmN(p, dAt(x, p))} ${w} ${K} = ${dAt(x, p)} ${nmN(p + k, dAt(x, p))}.`).join('<br>'), lit: ps.map(p => p + k), v: Rt, open: 'all', hideNew: true },
        { say: (s.miss ? `The missing number is ${A1(Rt)}.` : `${X} ${w} ${K} = ${A1(Rt)}.`) + E.end(fwd === '*' ? `Each place is 10 times the place on its right.` : `Each place is one tenth of the place on its left.`, s.miss ? `${B(Rt)} ${s.op === '*' ? 'times' : 'divided by'} ${K} is ${X}.` : `${X} ${w === '×' ? 'times' : 'divided by'} ${K} is ${B(Rt)}.`), v: Rt, lit: [], open: 'all', blue: 'all' }] };
    }

    /* ---- 70 × 4 = 28 tens; 280 ÷ 7 = 4 tens */
    const ex = P.ex;
    if (ex && ex.r == null && ex.a != null && ex.b != null && (ex.op === '*' || ex.op === '/') && (t.match(/=/g) || []).length <= 1) {
      let { a: x, b: y } = ex; if (ex.op === '*' && String(y).length > String(x).length) [x, y] = [y, x];
      const z = Number.isInteger(x) ? (String(x).match(/0+$/) || [''])[0].length : 0, dv = ex.op === '/';
      let k = Math.min(z, 3); if (dv) while (k > 0 && (x / Math.pow(10, k)) % y) k--;
      const u = x / Math.pow(10, k), r = dv ? u / y : u * y, R = r * Math.pow(10, k);
      if (k > 0 && y < 10 && y > 1 && u < 100 && Number.isInteger(r) && okR(R) && R < 1e7) return { kind: 'tens', v: numTxt(x), eq: done => `${E.g(fmt(ex.a))}${E.op(ex.op)}${E.g(fmt(ex.b))}${EQOP}${E.a(fmt(R), done)}`, steps: [
        { say: `${Y1(fmt(x))} is ${u} ${nmN(k, u)}.`, lit: [k], open: 'all' },
        { say: `${u} ${nmN(k, u)} ${dv ? '÷' : '×'} ${y} = ${r} ${nmN(k, r)}.`, lit: [k], v: fmt(R), open: 'all', hideNew: true },
        { say: `${r} ${nmN(k, r)} is ${A1(fmt(R))}.` + E.end(`${u} ${dv ? '÷' : '×'} ${y} = ${r}, so ${fmt(x)} ${dv ? '÷' : '×'} ${y} = ${fmt(R)}.`, `${fmt(ex.a)} ${dv ? 'divided by' : 'times'} ${fmt(ex.b)} is ${B(fmt(R))}.`), v: fmt(R), lit: [], open: 'all', blue: 'all' }] };
    }

    /* ---- 2.4 × 3: each place 3 times, then 10 for 1 */
    const mu = [...t.matchAll(new RegExp(`(?<![\\d.,×÷+−])(?<![×÷+−] )${NUM} × ([2-9])(?![\\d,.]*\\d)(?! ?[×÷+−])`, 'g'))].map(x => [nv(x[1]), +x[2]]).filter(([x, k]) => near(x, v) || near(+(x * k).toFixed(3), v)), m1 = mu.filter((x, i) => mu.findIndex(y => near(y[0], x[0]) && y[1] === x[1]) === i);
    if (m1.length === 1) {
      const [x, k] = m1[0], R = +(x * k).toFixed(3), w = mkRow(x), rr = mkRow(R); if (!w || !rr || !okR(R) || (x < 10 && x % 1 === 0) || topP(R) > 6) return null;
      const all = Object.keys(w.d).map(Number).sort((p, q) => q - p), ps = all.filter(p => dAt(x, p)), raw = {}, X = numTxt(x), Rt = numTxt(R), top = Math.max(topP(x), topP(R)); if (ps.length > 4 || Rt.replace(/\D/g, '').length > 6) return null;
      all.filter(p => p <= topP(x)).forEach(p => { raw[p] = dAt(x, p) * k; });
      const ln = [], xp = {}; let c = 0; for (let p = Math.min(...all); p <= top; p++) { const n = (raw[p] || 0) + c; if (raw[p] != null || c) xp[p] = n > 9 ? `${n}−${n - n % 10}` : c ? `${raw[p] || 0}+${c}` : raw[p]; if (n > 9) { const u = Math.floor(n / 10), r = n % 10; ln.push(`${c ? `${raw[p] || 0} + ${c} = ` : ''}${n} ${pl(p)} = ${u} ${nmN(p + 1, u)}${r ? ` and ${r} ${nmN(p, r)}` : ''}.`); c = u; } else c = 0; }
      const ex10 = ln.length > 0, mult = ps.map(p => ps.length > 3 ? `${dAt(x, p)} × ${k} = ${raw[p]} ${pl(p)}.` : `${dAt(x, p)} ${nmN(p, dAt(x, p))} × ${k} = ${raw[p]} ${nmN(p, raw[p])}.`), full = Object.keys(rr.d).map(Number), gap = full.filter(p => raw[p] !== rr.d[p] || !ex10);
      return { kind: 'mul', v: X, eq: done => `${E.g(X)}${E.op('*')}${E.g(k)}${EQOP}${E.a(Rt, done)}`, steps: [
        { say: `Show ${Y1(X)}: ${andList(ps.map(p => `${dAt(x, p)} ${nmN(p, dAt(x, p))}`))}.<br>We want ${k} groups of ${X}.`, lit: [], open: 'all' },
        { say: ps.length > 3 ? mult.slice(0, 2).join(' ') + '<br>' + mult.slice(2).join(' ') : mult.join('<br>'), lit: ps, cnt: raw, as: ex10 ? { d: raw } : { d: {}, gap: all.filter(p => raw[p] != null) }, open: [] },
        ...(ex10 ? [{ say: (ln.length > 2 ? '' : 'Exchange 10 for 1.<br>') + (ln.length > 3 ? ln.slice(0, 2).join('<br>') + '<br>Then ' + ln.slice(2).join(' ') : ln.join('<br>')), lit: gap, v: Rt, as: { d: xp }, open: [] }] : []),
        { say: `${X} × ${k} = ${A1(Rt)}.` + E.end(ex10 ? 'Multiply each place. Exchange 10 for 1.' : 'Multiply each place.', `${X} times ${k} is ${B(Rt)}.`), v: Rt, lit: [], open: 'all', blue: 'all' }] };
    }

    /* ---- 0.67 = ? % ; 41% as a fraction or a decimal */
    if (/%|\bpercent/i.test(t) && v > 0 && v < 1 && E3(v) % 10 === 0) {
      const h = E3(v) / 10, d1 = dAt(v, -1), d2 = dAt(v, -2), toP = new RegExp(`(?<![\\d.])(?:${String(+v).replace('.', '\\.')}0?|${h} out of 100|${d2 ? 'xx' : d1 + ' tenths?'})\\s*(?:=\\s*(?:_+\\s*)?(?:hundredths\\s*=\\s*)?(?:_+\\s*)?%|as a percent)`, 'i').test(t), fr = !toP && new RegExp(`write ${h}% as a fraction`, 'i').test(t), dc = !toP && !fr && new RegExp(`as a decimal\\b[^%]*?\\b${h}%`, 'i').test(t) || new RegExp(`write ${h}% as a decimal`, 'i').test(t);
      const V = numTxt(+v), parts = [d1 && `${d1} ${nmN(-1, d1)}`, d2 && `${d2} ${nmN(-2, d2)}`].filter(Boolean), H = `${h} ${nmN(-2, h)}`, fx = `<sup>${h}</sup>/<sub>100</sub>`;
      if (toP && okR(h)) return { kind: 'pct', v: V, eq: done => `${E.g(V)}${EQOP}${E.a(h + '%', done)}`, steps: [
        { say: `${Y1(V)} is ${andList(parts)}.`, lit: [d1 && -1, d2 && -2].filter(Boolean), open: 'all' }, { say: d1 ? `1 tenth is 10 hundredths.<br>${d1} ${nmN(-1, d1)} is ${d1 * 10} hundredths.${d2 ? ` ${d1 * 10} + ${d2} = ${h}.` : ''}` : `That is ${H}.`, lit: [-1, -2], as: { d: { '-2': h }, gap: [0, -1] }, open: 'all' },
        { say: `${H} is ${h} out of 100.<br>${V} = ${A1(h + '%')}.` + E.end('Percent means out of 100.', `${V} is ${B(h + ' percent')}.`), lit: [], open: 'all', blue: 'all' }] };
      if ((fr || dc) && (!ans.length || has(h) || has(v))) return { kind: 'pct', v: V, eq: done => `${E.g(h + '%')}${EQOP}${E.a(fr ? `${h}/100` : V, done)}`, steps: [
        { say: `Percent means out of 100.<br>${Y1(h + '%')} is ${h} out of 100.`, lit: [], as: { d: {}, gap: [0, -1, -2] }, open: 'all' }, { say: `${h} out of 100 is ${H}.${dc && d1 && d2 ? `<br>That is ${andList(parts)}.` : ''}`, lit: [-2], as: { d: { '-2': h }, gap: [0, -1] }, open: 'all' },
        { say: `${h}% = ${A1(fr ? `${h}/100` : V)}.` + E.end('Percent means out of 100.', fr ? `${h} percent is ${B(h + ' out of 100')}.` : `${h} percent is ${B(V)}.`), lit: [], open: 'all', as: fr ? { d: { '-2': h }, blue: -2 } : null, blue: 'all' }] };
    }

    /* ---- how many tens are in 2,000? (each bigger place is changed into tens) */
    m = t.match(new RegExp(`(?:how many ${PW} (?:are there in|are in|are|make|equal|in)|there are [_ ]*${PW} in) (${NUM.replace(/^\(|\)$/g, '')})(?![\\d,.]*\\d)`, 'i'));
    if (m && inT(v)) {
      const u = pOf(m[1] || m[2]), X = nv(m[3]), top = topP(X), q0 = +(X / Math.pow(10, u)).toFixed(3), ps = topDown(X).filter(p => dAt(X, p)), up = ps.filter(p => p > u);
      if (near(X, v) && u != null && Number.isInteger(q0) && ps.length < 4 && up.length < 3 && ans.every(x => near(x, q0)) && !(ps.length === 1 && dAt(X, top) === 1 && top - u === 1)) {
        const part = p => fmt(dAt(X, p) * Math.pow(10, p - u)), Q = fmt(q0), last = `${A1(Q)} ${nmN(u, q0)}`, lits = [];
        for (let p = top; p >= u; p--) lits.push(p);
        return { kind: 'many', v: N, eq: done => `${E.g(N)}${EQOP}${E.a(Q, done)}<span class="eq-w">${nmN(u, q0)}</span>`, steps: [
          { say: up.length ? `${Y1(N)} is ${andList(ps.map(p => `${dAt(X, p)} ${nmN(p, dAt(X, p))}`))}.` : `Look at ${Y1(N)}.<br>Find the ${n1(u)}s place.`, lit: ps, open: 'all' },
          ...up.map(p => ({ say: `1 ${n1(p)} is ${fmt(Math.pow(10, p - u))} ${pl(u)}.${dAt(X, p) > 1 && ps.length > 1 ? `<br>${dAt(X, p)} ${nmN(p, dAt(X, p))} is ${part(p)} ${pl(u)}.` : ''}`, lit: [p], open: 'all' })),
          { say: (ps.length > 1 ? `${ps.map(part).join(' + ')} = ${Q}.<br>` : '') + `${N} is ${last}.` + E.end(up.length ? 'One place to the left is 10 times as much.' : 'Each digit tells how many are in its place.', `${N} is ${B(Q)} ${nmN(u, q0)}.`), lit: [], open: 'all', blue: lits }] };
      }
    }

    /* ---- 10 tens make 1 hundred */
    m = t.match(new RegExp(`how many ${PW} (?:make|are in|equal|are there in|in) (?:1|one|a) ${PW}\\b`, 'i')); let hv = null;
    if (m) hv = [pOf(m[2]), pOf(m[1])];
    else if ((m = t.match(new RegExp(`how many ${PW} (?:make|are in|equal|are there in|in) (10{1,3}|1,000)(?![\\d,.]*\\d)`, 'i')))) hv = [Math.round(Math.log10(nv(m[2]))), pOf(m[1])];
    else if ((m = t.match(new RegExp(`^(?:Complete\\.?\\s*)?10 ${PW} = (?:1 |_+ |\\? )?${PW}\\.?$`, 'i')))) hv = [pOf(m[2]), pOf(m[1]), 1];
    if (hv && hv[0] - hv[1] === 1 && (!ans.length || has(hv[2] ? 1 : 10))) {
      const [p, w] = hv, V = numTxt(Math.pow(10, p));
      return { kind: 'ten', v: V, eq: done => hv[2] ? `${E.g('10')}<span class="eq-w">${pl(w)}</span>${EQOP}${E.a('1', done)}<span class="eq-w">${n1(p)}</span>` : `${E.g('1')}<span class="eq-w">${n1(p)}</span>${EQOP}${E.a('10', done)}<span class="eq-w">${pl(w)}</span>`, steps: [
        { say: `This is 1 ${n1(p)}.`, lit: [p], open: 'all' },
        { say: `Exchange 1 ${n1(p)} for ${pl(w)}.<br>Count them: 10.`, lit: [w], open: 'all', brk: p },
        { say: (hv[2] ? `10 ${pl(w)} make ${A1('1')} ${n1(p)}.` : `${A1('10')} ${pl(w)} make 1 ${n1(p)}.`) + E.end('One place to the left is 10 times as much.', hv[2] ? `10 ${pl(w)} make ${B(1)} ${n1(p)}.` : `${B(10)} ${pl(w)} make 1 ${n1(p)}.`), lit: [w], open: 'all', brk: p }] };
    }

    /* ---- 0.6 = ? hundredths, 3 hundreds = ? tens: one place smaller, 10 for each 1 */
    m = new RegExp(`(?<![\\d.])(?:${NUM}|(\\d) ${PW})\\s*(?:=|is|equals)\\s*(?:\\?|_+|how many)?\\s*${PW}[.?]?$`, 'i').exec(t);
    if (!m) { const k = t.match(new RegExp(`write (\\d) ${PW} as ${PW}`, 'i')); if (k) m = [0, null, k[1], k[2], k[3]]; }
    if (m) {
      const x = m[1] ? nv(m[1]) : m[2] * Math.pow(10, pOf(m[3])), w = pOf(m[4]), ds = topDown(x).filter(p => dAt(x, p)), p = ds[0], k = p - w, d = dAt(x, p), f = Math.pow(10, k), T = d * f;
      if (ds.length === 1 && k >= 0 && k <= 2 && okR(T) && near(x, v)) return { kind: 'name', v: numTxt(x), eq: done => `${E.g(m[1] ? numTxt(x) : `${d} ${nmN(p, d)}`)}${EQOP}${E.a(fmt(T), done)}<span class="eq-w">${pl(w)}</span>`, steps: [
        { say: k === 0 ? `Look at ${Y1(numTxt(x))}.` : `${m[1] ? `${Y1(numTxt(x))} is ` : 'Show '}${d} ${nmN(p, d)}.`, lit: [p], open: 'all' },
        k === 0 ? { say: `Read the ${n1(p)}s place: ${Y1(d)}.`, lit: [p], open: 'all' } : { say: `1 ${n1(p)} is ${k === 1 ? '10' : '10 × 10 = 100'} ${pl(w)}.<br>So we have ${d} times ${f} ${pl(w)}.`, lit: [w], as: { d: { [w]: `${d} × ${f}` }, gap: [p] }, open: 'all' },
        k === 0 ? { say: `${numTxt(x)} is ${A1(d)} ${nmN(p, d)}.` + E.end('The place tells what the digit is worth.', `${numTxt(x)} is ${B(d)} ${nmN(p, d)}.`), lit: [], open: 'all', blue: [p] } :
        { say: `${d} × ${f} = ${T}.<br>${d} ${nmN(p, d)} is ${A1(fmt(T))} ${pl(w)}.` + E.end(`Each place is 10 times the place on its right.`, `${d} ${nmN(p, d)} is ${B(fmt(T))} ${pl(w)}.`), lit: [], as: { d: { [w]: T }, gap: [p], blue: w }, open: 'all', blue: [p] }] };
    }

    /* ---- one number split into its places in a part-whole model */
    if (/part.whole model/i.test(t) && inT(v)) {
      const all2 = topDown(v).filter(p => dAt(v, p)), val = p => +(dAt(v, p) * Math.pow(10, p)).toFixed(3), T = p => numTxt(val(p));
      if (all2.length > 1 && all2.length < 5 && ans.length && ans.every(x => all2.some(p => near(val(p), x)) || near(x, v) || x === 0)) { const mi = all2.filter(p => has(val(p))), mis = mi.length ? mi : all2;
        return { kind: 'parts', v: N, eq: done => fitEq(`${E.g(N)}${EQOP}` + all2.map(p => mis.includes(p) ? E.a(T(p), done) : E.g(T(p))).join(E.op('+')), N.length + all2.map(T).join('').length, all2.length + 1), steps: [...all2.map(p => ({ say: `The ${dAt(v, p)} is in the ${n1(p)}s place.<br>${dAt(v, p)} ${nmN(p, dAt(v, p))}${mis.includes(p) ? '.' : ` is ${T(p)}.`}`, lit: [p], open: 'all', out: [p] })),
          { say: `The parts of ${N} are ${andList(all2.map(p => mis.includes(p) ? A1(T(p)) : T(p)))}.` + E.end('The values of the digits make the number.', `${N} is ${all2.length < 4 ? all2.map(p => mis.includes(p) ? B(T(p)) : T(p)).join(' plus ') : all2.map(p => mis.includes(p) ? B(T(p)) : T(p)).join(', ')}.`), lit: [], open: 'all', blue: mis, out: all2 }] }; }
    }

    /* ---- how many of each place: "How many tens? How many ones?", "Write 690,018 in the chart", "0.83 = ? tenths and ? hundredths" */
    const all = topDown(v), nz = all.filter(p => dAt(v, p)), dg = all.map(p => dAt(v, p));
    const hm = /how many (tens|ones|hundreds|thousands|tenths|hundredths)\b.*how many (tens|ones|hundreds|thousands|tenths|hundredths)/i.test(t) || (/\b(in|on) the (place value )?chart\b|\bcounters to (show|make)\b/i.test(t) && inT(v) && !/number is|what number|add|how many/i.test(t))
      || (new RegExp(`(?<![\\d.])${String(v).replace('.', '\\.')}\\s*(?:=|is equal to|in|has)\\s*(\\d (?=\\w+, ))?(\\?|_+)?\\s*${PW}\\s*(and|,|(?:_+\\s*|\\?\\s*)?${PW})`, 'i').test(plain));
    if (hm && nz.length && all.length <= 7 && (!ans.length || ans.every(x => dg.some(d => near(d, x)) || near(x, v)))) {
      const C = all.length <= 4 ? all.filter(p => p <= topP(v) || p >= 0).map(p => ({ ps: [p], say: `${dAt(v, p)} in the ${n1(p)}s place.<br>That is ${dAt(v, p) || 'no'} ${nmN(p, dAt(v, p))}.` })) : chunks(v).map(c => ({ ps: c.ps, say: `${c.n} ${c.name}: write ${c.ps.map(p => dAt(v, p)).join(', ')}.` }));
      const L = all.map(p => `${A1(dAt(v, p))} ${nmN(p, dAt(v, p))}`);
      return { kind: 'count', v: N, eq: null, steps: [...C.map(c => ({ say: c.say, lit: c.ps, open: c.ps })), { say: `${N} is ${andList(L)}.` + E.end('Each digit tells how many are in its place.', nz.length < 4 ? `${N} is ${andList(nz.map(p => `${B(dAt(v, p))} ${nmN(p, dAt(v, p))}`))}.` : `Each place holds one digit.`), lit: [], open: 'all', blue: 'all' }] };
    }
    return null;
  }
  // "Nearest hundred: Nearest thousand:": one step for each place, the answers in the last
  function roundAll(v, set, t, ans) {
    const E = EE(), B = E.b, N = numTxt(v); if (set.includes(null) || set.length > 4 || !Number.isInteger(v) || set.some(p => p < 1 || p > topP(v)) || !t.replace(/,/g, '').includes(String(v)) || /circle|true|→|smallest/i.test(t)) return null;
    const L = set.slice().sort((a, b) => a - b).map(p => { const u = Math.pow(10, p), lo = Math.floor(v / u) * u, nx = dAt(v, p - 1), R = nx >= 5 ? lo + u : lo; return { p, u, lo, nx, R }; });
    if (ans.length && L.some(x => !ans.some(y => near(y, x.R)))) return null;
    return { kind: 'round', multi: true, v: N, eq: done => `<span class="eq-w">Round</span>${E.g(N)}<span class="eq-op">→</span>${L.map(x => E.a(fmt(x.R), done)).join(' ')}`, steps: [...L.map(x => ({ say: `Nearest ${fmt(x.u)}: ${fmt(x.lo)} or ${fmt(x.lo + x.u)}?<br>Look at the ${plural(x.p - 1)}: ${SP('y', x.nx)}. ${x.nx >= 5 ? '5 or more: go up.' : 'Less than 5: stay.'}`, lit: [x.p - 1], open: 'all' })),
      { say: 'Nearest ' + L.map((x, i) => `${fmt(x.u)}: ${A1(fmt(x.R))}${i === L.length - 1 ? '' : i % 2 ? '<br>' : ' &nbsp; '}`).join('') + E.end('The next digit tells: go up or stay.', 'Look at the next digit. Go up or stay.'), lit: [], open: 'all' }] };
  }
  const topDown = v => { const d = Object.keys(mkRow(v).d).map(Number).sort((x, y) => y - x); return d.length > 1 && v < 1 && v > 0 ? d : d; };
  const nextUp = (v, p) => { let q = p + 1; while (q < 7 && !dAt(v, q)) q++; return q; };
  // a number in the parts we say: its places, or its thousands and its ones when it has 5 or more digits
  function chunks(v) {
    if (!Number.isInteger(v)) return null;
    if (v < 1e4) return topDown(v).filter(p => dAt(v, p)).map(p => ({ ps: [p], n: dAt(v, p), name: nmN(p, dAt(v, p)), val: dAt(v, p) * Math.pow(10, p) }));
    return [[6, 'million'], [3, 'thousand'], [0, 'one']].map(([lo, nm]) => { const n = Math.floor(v / Math.pow(10, lo)) % 1000; return n ? { ps: [lo + 2, lo + 1, lo].filter(p => p <= topP(v)), n, name: n === 1 ? nm : nm + 's', val: n * Math.pow(10, lo) } : null; }).filter(Boolean);
  }

  /* ---- more kinds of one number, one question (22 Dec), read only when placeRead has no plan: the number in its places
     (325 = 3 hundreds, 2 tens, 5 ones; "6 thousands, 3 tens, 7 ones ="), how many tenths / tens / hundreds in it, the ones
     digit (odd or even, a multiple of 10), an empty place, commas, halfway between two numbers, the same digit in two places
     (10 times, 1/10 of), a fact used 10 or 100 times (36 ÷ 4 → 360 ÷ 4), × 20 as × 2 × 10, two products compared, powers of
     10, Roman numerals place by place */
  const ROM = [[1000, 'M'], [900, 'CM'], [500, 'D'], [400, 'CD'], [100, 'C'], [90, 'XC'], [50, 'L'], [40, 'XL'], [10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I']];
  const toRom = n => { let o = ''; ROM.forEach(([v, r]) => { while (n >= v) { o += r; n -= v; } }); return o; }, unRom = s => { let n = 0, i = 0; ROM.forEach(([v, r]) => { while (s.startsWith(r, i)) { n += v; i += r.length; } }); return i === s.length && toRom(n) === s ? n : null; };
  const andL = L => L.length < 2 ? L.join('') : L.length === 2 ? L.join(' and ') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  const placeMore = (P, v0) => { try { return P ? claims(P, v0) || placeMore0(P, v0) || (P.again ? null : placeMore1(P, v0)) : null; } catch (e) { return null; } };
  function placeMore0(P, v0) {
    const v = nv(v0); if (!Number.isFinite(v) || !mkRow(v)) return null;
    const E = EE(), B = E.b, ans = (P.ans || []).filter(Number.isFinite), okR = x => !ans.length || ans.some(y => near(y, x)), N = numTxt(v), n = (p, k) => `${fmt(k)} ${nmN(p, k)}`, W = x => `<span class="eq-w">${x}</span>`;
    const pe = TK.probEl && TK.probEl(), sup = pe && pe.querySelector ? [...pe.querySelectorAll('sup')].map(x => x.textContent.trim()).filter(x => /^\d$/.test(x)) : [];
    let t = probWords(P).replace(/(\d),(?=\d{3}(?!\d))/g, '$1'), m; const wk = String(P.work || '').replace(/(\d),(?=\d{3}(?!\d))/g, '$1');
    const ps = topDown(v).filter(p => p <= topP(v)), used = ps.filter(p => dAt(v, p)), inT = x => new RegExp(`(?<![\\d.])${String(x).replace('.', '\\.')}(?!\\d|\\.\\d)`).test(t), val = p => numTxt(dAt(v, p) * Math.pow(10, p));
    const S = (say, lit, x) => Object.assign({ say, lit: lit || [], open: 'all' }, x || {}), eqW = (g, a) => done => `${g}${EQOP}${E.a(a, done)}`;
    const D1 = (say, why, echo, x) => S(say + E.end(why, echo), [], x);
    // × and ÷ by a power of 10 written with an exponent: 4.6 × 10² (the small number is lost in the plain words)
    if ((sup.length || /[¹²³]|exponent|powers? of 10/i.test(t + ' ' + String((window.LESSON || {}).title || ''))) && (m = [...t.matchAll(/(?<![\d.]|[×÷]\s?)(\d+(?:\.\d+)?)\s*([×÷])\s*10(\d)?(?=\s*=|[²³¹]|[,. ]|$)/g)]).some(x => near(+x[1], v))) {
      if (m.length > 3 || !m.every(x => x[3] || /[¹²³]/.test(t[x.index + x[0].length] || '') || sup.length >= m.length)) m = m.filter(x => near(+x[1], v));
      const L = m.map((x, i) => ({ a: +x[1], op: x[2], k: +(x[3] || '¹²³'.indexOf(t[x.index + x[0].length]) + 1 || sup[i]), c: ((t.slice(x.index + x[0].length).match(/^[¹²³]? ?= ?(\d+(?:\.\d+)?)/) || [])[1]) })).map(z => Object.assign(z, { c: z.c == null ? null : +z.c })).filter((z, i, A) => z.k >= 1 && z.k <= 3 && A.findIndex(y => y.k === z.k && y.op === z.op && y.a === z.a) === i), F = z => +(z.op === '×' ? z.a * Math.pow(10, z.k) : z.a / Math.pow(10, z.k)).toFixed(6);
      if (L.length && L.every(z => (z.op === L[0].op || L.length < 4) && mkRow(F(z)) && near(+F(z).toFixed(3), F(z)) && F(z) < 1e7) && (/true|false/i.test(t) || L.some(z => okR(F(z))))) {
        const ids = /order/i.test(t) && (t.match(/\b[A-C]:/g) || []).length === L.length ? L.map((z, i) => ['ABC'[i], F(z)]).sort((x, y) => /greatest to smallest/i.test(t) ? y[1] - x[1] : x[1] - y[1]).map(x => x[0]) : null, ord = ids ? `<br>Order: ${A1(ids.join(', '))}.` : '';
        const one1 = z => `${numTxt(z.a)} ${z.op} 10<sup>${z.k}</sup>`, dir = L[0].op === '×' ? 'left' : 'right', G = L.length > 3 ? L.slice(0, 3) : L;
        const st = [S(`${G.map(z => `10<sup>${z.k}</sup> = ${Array(z.k).fill('10').join(' × ')}${z.k > 1 ? ` = ${fmt(Math.pow(10, z.k))}` : ''}`).filter((x, i, A) => A.indexOf(x) === i).join('.<br>')}.`)];
        G.forEach((z, i) => { const last = i === G.length - 1, r = numTxt(F(z)), dr = z.op === '×' ? 'left' : 'right', s0 = `${z.op} 10<sup>${z.k}</sup>: every digit moves ${z.k} place${z.k > 1 ? 's' : ''} to the ${dr}.`; st.push(last && G.length > 1 ? S(`${s0}<br>${G.map(y => { const cl = /true.*false/i.test(t) && y.c != null; return cl ? `${one1(y)} = ${numTxt(y.c)} is ${A1(near(y.c, F(y)) ? 'true' : 'false')}` : `${one1(y)} = ${A1(numTxt(F(y)))}`; }).join('.<br>')}.${ord}` + E.end('The small number tells how many places.', `Move ${B(z.k)} place${z.k > 1 ? 's' : ''} to the ${dr}.`), [], { v: r, blue: 'all' }) : S(`${s0}${G.length > 1 ? `<br>${one1(z)} = ${r}.` : ''}`, [], { v: r })); });
        if (G.length === 1) st.push(D1(`${one1(G[0])} = ${A1(numTxt(F(G[0])))}.`, 'The small number tells how many places.', `The answer is ${B(numTxt(F(G[0])))}.`, { v: numTxt(F(G[0])), blue: 'all' }));
        return { kind: 'pow', v: numTxt(G[0].a), eq: G.length > 1 ? null : done => `${E.g(numTxt(v))}${E.op(G[0].op === '×' ? '*' : '/')}<span class="eq-g">10<sup>${G[0].k}</sup></span>${EQOP}${E.a(numTxt(F(G[0])), done)}`, steps: st };
      }
    }
    if ((m = t.match(/equal to 10[³²¹]/)) || (m = t.match(/power of 10/i))) { const k = Math.round(Math.log10(v)); if (k > 1 && near(Math.pow(10, k), v)) return { kind: 'pow', v: N, eq: null, steps: [S(`${N} has ${k} zeros.`), S(`${N} = ${Array(k).fill('10').join(' × ')}.<br>That is ${k} tens multiplied.`), D1(`${N} = ${A1(`10<sup>${k}</sup>`)}.`, 'The small number counts the zeros.', `${N} has ${B(k)} zeros.`)] }; }
    // Roman numerals: a number partitioned, each part written; or numerals read part by part
    if ((/roman/i.test(t + ' ' + String((window.LESSON || {}).title || '')) || /\b[IVXLCDM]{2,}\b/.test(t)) && Number.isInteger(v) && v < 4000 && v > 0) {
      const R = toRom(v), rm = p => toRom(dAt(v, p) * Math.pow(10, p)), known = [...t.matchAll(/\b[IVXLCDM]+\b/g)].map(x => unRom(x[0]));
      const wr = (/roman numeral/i.test(t) || new RegExp(`(?<!\\d)${v} =\\s*$|(?<!\\d)${v} =`).test(t)) && inT(v) && !/<|>/.test(t), rd = !wr && known.length === 1 && known[0] === v;
      const why = p => { const d = dAt(v, p); return d === 4 ? ` (${toRom(Math.pow(10, p))} before ${toRom(5 * Math.pow(10, p))}: ${fmt(5 * Math.pow(10, p))} − ${fmt(Math.pow(10, p))})` : d === 9 ? ` (${toRom(Math.pow(10, p))} before ${toRom(Math.pow(10, p + 1))}: ${fmt(Math.pow(10, p + 1))} − ${fmt(Math.pow(10, p))})` : ''; }, tag = k => used.slice(0, k).map(p => ({ p, t: rm(p) }));
      const one5 = p => { const d = dAt(v, p), I = toRom(Math.pow(10, p)), V5 = toRom(5 * Math.pow(10, p)), X = toRom(Math.pow(10, p + 1)), f = k => fmt(k * Math.pow(10, p)); return d === 4 ? `<br>${I} before ${V5}: ${f(5)} − ${f(1)}.` : d === 9 ? `<br>${I} before ${X}: ${f(10)} − ${f(1)}.` : d === 5 ? `<br>${V5} is ${f(5)}.` : `<br>${d > 5 ? `${V5} is ${f(5)}. ` : ''}${I} is ${f(1)}.`; };
      if (wr) return { kind: 'roman', v: N, eq: done => `${E.g(N)}${EQOP}${E.a(R, done)}`, steps: [S(used.length > 1 ? `Break apart ${Y1(N)}: ${used.map(val).join(' + ')}.` : `${Y1(N)} is ${n(used[0], dAt(v, used[0]))}.${one5(used[0])}`), ...(used.length < 2 ? [] : used).map((p, i) => S(`${val(p)} = ${SP(i % 2 ? 'g' : 'o', rm(p))}${why(p)}.`, [p], { tag: tag(i + 1) })), D1(`${used.length > 1 ? 'Put the parts together:<br>' : ''}${N} = ${A1(R)}.`, 'Write the biggest part first.', `${N} is ${B(R.split('').join(' '))}.`, { tag: tag(9) })] };
      if (rd) return { kind: 'roman', v: N, eq: done => `${E.g(R)}${EQOP}${E.a(N, done)}`, steps: [...used.map(p => S(used.length < 2 ? `Look at ${SP('y', rm(p))}.${one5(p)}` : `${SP('y', rm(p))} is ${val(p)}${why(p)}.`, [p], { as: { d: Object.fromEntries(used.filter(q => q >= p).map(q => [q, dAt(v, q)])), gap: ps.filter(q => q < p) }, open: used.filter(q => q >= p) })), D1(`${used.length > 1 ? `${used.map(val).join(' + ')} = ${N}.<br>` : ''}${R} = ${A1(N)}.`, 'Read the biggest part first.', `${R.split('').join(' ')} is ${B(N)}.`, { blue: 'all' })] };
    }
    if (/roman/i.test(t)) return null;
    // the same digit in two places: 10 times as much, 1/10 of it
    { let a = 0, b = 0, ask = ''; const pairs = used.filter((p, i) => used.some((q, j) => j !== i && dAt(v, q) === dAt(v, p)));
      if (pairs.length === 2 && /value of (?:each|the)|compare|times|1\/10/i.test(t) && (new RegExp(`(?:each|the(?: two)?) ${dAt(v, pairs[0])}`).test(t))) { a = dAt(v, pairs[0]) * Math.pow(10, pairs[0]); b = dAt(v, pairs[1]) * Math.pow(10, pairs[1]); ask = 'two'; }
      else if (pairs.length > 2 && (m = t.match(new RegExp(`the (\\d) in the ${PW} place and the \\1 in the ${PW} place`, 'i')))) { const x = pOf(m[2]), y = pOf(m[3]); a = +m[1] * Math.pow(10, Math.max(x, y)); b = +m[1] * Math.pow(10, Math.min(x, y)); ask = 'two'; }
      a = +a.toFixed(3); b = +b.toFixed(3);
      if (ask && a > b && b > 0) { const pa = Math.round(Math.log10(a / dAt(v, topDown(v).find(p => near(dAt(v, p) * Math.pow(10, p), a))))), pb = topDown(v).slice().reverse().find(p => near(dAt(v, p) * Math.pow(10, p), b)), d = dAt(v, pb), k = pa - pb, K = fmt(Math.pow(10, k)), part = /1\/10 of|1\/10/.test(wk) && !/10 times/.test(wk);
        return { kind: 'value', v: N, eq: null, steps: [S(`${Y1(N)}: find the two ${d}s.`, [pa, pb]), S(`The ${d} in the ${plural(pa)} is worth ${SP('o', numTxt(a))}.`, [pa], { tag: [{ p: pa, t: numTxt(a) }] }), S(`The ${d} in the ${plural(pb)} is worth ${SP('g', numTxt(b))}.`, [pb], { tag: [{ p: pa, t: numTxt(a) }, { p: pb, t: numTxt(b) }] }),
          D1(part ? `The ${d} moves ${k} place${k > 1 ? 's' : ''} right.<br>${numTxt(b)} is ${A1(`1/${K}`)} of ${numTxt(a)}.` : `The ${d} moves ${k} place${k > 1 ? 's' : ''} left.<br>${numTxt(a)} is ${A1(K)} times ${numTxt(b)}.`, 'One place to the left is 10 times as much.', part ? `${numTxt(b)} is ${B('one tenth')} of ${numTxt(a)}.` : `${numTxt(a)} is ${B(K)} times ${numTxt(b)}.`, { tag: [{ p: pa, t: numTxt(a) }, { p: pb, t: numTxt(b) }] })] }; } }
    // 1/10 of 600: one place to the right
    if ((m = t.match(new RegExp(`(?<![\\d.])1/(10|100) of ${NUM}\\s*=`)))) { const a = nv(m[2]), k = m[1].length - 1, r = +(a / nv(m[1])).toFixed(6); if (near(a, v) && okR(r) && mkRow(r) && near(+r.toFixed(3), r)) return { kind: 'shift', v: N, eq: done => `<span class="eq-g">1/${m[1]}</span>${W('of')}${E.g(N)}${EQOP}${E.a(numTxt(r), done)}`, steps: [S(`Make ${Y1(N)}: ${andL(used.map(p => n(p, dAt(v, p))))}.`, used), S(`1/${m[1]} of a number is the number ÷ ${m[1]}.`), D1(`Every digit moves ${k} place${k > 1 ? 's' : ''} right.<br>1/${m[1]} of ${N} is ${A1(numTxt(r))}.`, `${N} ÷ ${m[1]} = ${numTxt(r)}.`, `One tenth of ${N} is ${B(numTxt(r))}.`, { v: numTxt(r), blue: 'all' })] }; }
    // which number has a 5 worth 10 times (1/10 of) the 5 in 345.29?
    if ((m = t.match(new RegExp(`has an? (\\d) worth (10 times|1/10 of) the \\1 in ${NUM}`, 'i'))) && near(nv(m[3]), v)) { const d = +m[1], up = /times/.test(m[2]), p0 = topDown(v).find(p => dAt(v, p) === d), p1 = p0 + (up ? 1 : -1), a = numTxt(d * Math.pow(10, p0)), b = numTxt(d * Math.pow(10, p1)), rest = t.slice(m.index + m[0].length).replace(/\b[a-h]\)/g, ' '), C = [...rest.matchAll(/(?<![\d.])\d+(?:\.\d+)?(?![\d.]*\d)/g)].map(x => +x[0]).filter(x => mkRow(x)), win = C.filter(x => dAt(x, p1) === d);
      if (p0 != null && win.length === 1 && C.length > 1 && okR(win[0])) return { kind: 'value', v: N, eq: null, steps: [S(`Find the ${d} in ${Y1(N)}.<br>It is worth ${a}.`, [p0]), S(`${up ? '10 times' : '1/10 of'} ${a} is ${SP('g', b)}.<br>So look for a ${d} in the ${plural(p1)}.`, [p1]), D1(`${A1(numTxt(win[0]))} has a ${d} in the ${plural(p1)}.<br>It is worth ${b}.`, `One place to the ${up ? 'left' : 'right'} is ${up ? '10 times' : '1/10 of it'}.`, `The ${d} is worth ${B(b)}.`, { v: numTxt(win[0]), blue: [p1] })] }; }
    // the ones digit: odd or even, a multiple of 10
    if (Number.isInteger(v) && v < 1e4 && inT(v)) { const d = dAt(v, 0), seen = S(`${Y1(N)} is ${andL(ps.filter(p => dAt(v, p) || !p).map(p => n(p, dAt(v, p))))}.`, ps), one1 = S(`Look at the ${SP('g', 'ones')} digit: ${SP('g', d)}.`, [0]);
      if (/\bodd\b|\beven\b/i.test(t) && (t.match(/(?<![\d.])\d+/g) || []).filter(x => +x !== v && +x !== d).length === 0) { const w = d % 2 ? 'odd' : 'even', no = /true.*false/i.test(t) && (m = t.match(/\bis (odd|even)\b/i)) && m[1].toLowerCase() !== w; return { kind: 'ones', v: N, eq: null, steps: [seen, one1, S(`Even numbers end in 0, 2, 4, 6 or 8.<br>${d} is ${d % 2 ? 'not in the list' : 'in the list'}.`, [0]), D1(`${N} is ${A1(w)}.${/true.*false/i.test(t) ? `<br>So “${N} is ${no ? m[1].toLowerCase() : w}” is ${A1(no ? 'false' : 'true')}.` : ''}`, 'Tens always make pairs. Only the ones can be left over.', `${N} is ${B(w)}.`, { blue: [0] })] }; }
      if (/is \d+ a multiple of 10\b/i.test(t)) return { kind: 'ones', v: N, eq: null, steps: [seen, one1, D1(`${d ? `There are ${d} extra ones.<br>${N} is ${A1('not')} a multiple of 10.` : `There are no extra ones.<br>${N} ${A1('is')} a multiple of 10.`}`, 'A multiple of 10 has 0 ones.', `A multiple of 10 ends in ${B(0)}.`, { blue: [0] })] };
      if ((m = t.match(/(?:which|what) (?:digit )?is the (ones|units|tens|hundreds) digit/i)) && okR(dAt(v, { ones: 0, units: 0, tens: 1, hundreds: 2 }[m[1].toLowerCase()]))) { const p = { ones: 0, units: 0, tens: 1, hundreds: 2 }[m[1].toLowerCase()], k = dAt(v, p); return { kind: 'ones', v: N, eq: null, steps: [seen, S(`Find the ${plural(p)} place.${/unit/i.test(m[1]) ? '<br>Units is another word for ones.' : ''}`, [p]), D1(`The ${plural(p)} digit is ${A1(k)}.`, `${N} has ${n(p, k)}${p ? ' in that place' : ''}.`, `The ${plural(p)} digit is ${B(k)}.`, { lit: [p], blue: [p] })] }; } }
    // the empty place in 2,050
    if (/which places? (?:is|are) empty|places? are empty|needs \d zeros/i.test(t) && inT(v)) { const z = ps.filter(p => !dAt(v, p) && p < topP(v)), said = z.filter(p => new RegExp(`\\b${plural(p)}\\b`, 'i').test(t + ' ' + wk)); if (said.length) return { kind: 'ones', v: N, eq: null, steps: [S(`Read ${Y1(N)} in its places.<br>${andL(used.map(p => n(p, dAt(v, p))))}.`, used), S(`Look for the 0${said.length > 1 ? 's' : ''}.<br>A 0 keeps a place empty.`, said), D1(`${said.length > 1 ? 'The empty places are' : 'The empty place is'} the ${andL(said.map(p => A1(plural(p))))}.`, 'Without the 0 the other digits move.', `There are ${B(0)} ${plural(said[0])}.`, { blue: said })] }; }
    // commas: 4326509
    if (/comma/i.test(t) && v >= 1e4 && Number.isInteger(v)) { const C = chunks(v); return { kind: 'comma', v: N, eq: null, steps: [S('Start at the ones.<br>Count 3 digits to the left.', [2, 1, 0]), S(`Put a comma: ,${N.split(',').slice(-1)[0]}.<br>Count 3 more digits.`, [5, 4, 3].filter(p => p <= topP(v))), D1(`${v >= 1e6 ? 'Put a comma again.<br>' : ''}The number is ${A1(N)}.`, 'Each comma ends a group of 3 digits.', C.length < 4 ? `${C.map(c => B(fmt(c.n)) + (/^ones?$/.test(c.name) ? '' : ' ' + c.name.replace(/s$/, ''))).join(', ')}.` : `The number is ${B(N)}.`, { blue: 'all' })] }; }
    // the number in its places
    { const un = [...t.matchAll(new RegExp(`(\\d+) ${PW}(?![a-z])`, 'gi'))].map(x => [+x[1], pOf(x[2])]), sumU = un.reduce((x, [k, p]) => x + k * Math.pow(10, p), 0);
      const fromU = un.length > 1 && new Set(un.map(x => x[1])).size === un.length && near(sumU, v) && un.every(x => x[0] < 10) && okR(v) && !inT(v) && !/[+×÷−]/.test(t);
      const sumL = (t.match(new RegExp(`(?<![\\d.])${v} = ((?:\\d+(?:\\.\\d+)? ?\\+ ?)+)`)) || [])[1], okL = !sumL || sumL.split('+').map(x => +x.trim()).filter(x => x).every(x => used.some(p => near(x, dAt(v, p) * Math.pow(10, p))));
      const parts = okL && inT(v) && (/\b(?:partition|break (?:it |them )?apart)\b|draw counters to show|\bhas (?:\d+ )?(?:\w+ )*hundreds,? (?:and )?tens,? (?:and )?ones/i.test(t) || new RegExp(`(?<![\\d.])${v} = (?:\\d+(?:\\.\\d+)? \\+ )+`).test(t)) && !/[×÷−]|2 ways|two ways/.test(t) && ans.every(x => used.some(p => near(x, dAt(v, p)) || near(x, dAt(v, p) * Math.pow(10, p)) || near(x, v)) || used.some(p => x < v && near(v - x, +(Math.floor(v / Math.pow(10, p) + 1e-9) * Math.pow(10, p)).toFixed(3))) || !dAt(v, ps.find(p => !dAt(v, p)) || 0) && near(x, 0) || near(x, Math.pow(10, Math.min(...ps))));
      const shown = /what number is shown|count the (?:tens and ones|cubes)|circle the number\b|write how many/i.test(t) && okR(v) && !fromU;
      if ((fromU || parts || shown) && used.length >= 1 && used.length <= 5) { const L = used.map(p => n(p, dAt(v, p))), sm = used.length > 1 ? used.map(val).join(' + ') : '', at = k => ({ as: { d: Object.fromEntries(ps.filter(q => q >= used[k]).map(q => [q, dAt(v, q)])), gap: ps.filter(q => q < used[k]) }, open: ps.filter(q => q >= used[k]) });
        const st = used.map((p, i) => S(`${i || parts ? '' : ''}${Y1(n(p, dAt(v, p)))}: that is ${val(p)}.`, [p], fromU || shown ? at(i) : {})); if (parts && used.length < 5) st.unshift(S(`Read ${Y1(N)} one place at a time.`, ps));
        const z = ps.filter(p => !dAt(v, p) && p < topP(v) && p > Math.min(...used));
        st.push(parts ? D1(`${sm ? `${N} = ${sm.split(' + ').map(A1).join(' + ')}.<br>` : ''}${N} is ${andL(L)}.`, 'Each digit tells how many are in its place.', `${N} is ${andL(used.slice(0, 3).map(p => `${B(dAt(v, p))} ${nmN(p, dAt(v, p))}`))}${used.length > 3 ? ' ...' : ''}.`) : D1(`${sm ? `${sm} = ${N}.<br>` : ''}The number is ${A1(N)}.`, z.length ? `The 0 shows there are no ${andL(z.map(plural))}.` : 'Each digit tells how many are in its place.', `The number is ${B(N)}.`, { blue: 'all' }));
        return { kind: 'places', v: N, eq: parts ? null : fromU ? done => `${used.map(p => `${E.g(dAt(v, p))}${W(nmN(p, dAt(v, p)))}`).join('')}${EQOP}${E.a(N, done)}` : null, steps: st }; } }
    // how many tenths in 3.1, hundreds in 3,600; 7 tens =; 1 one = ? tenths
    { let k = 0, p = null, num = false; m = t.match(new RegExp(`(?:^|[.:] ?)(\\d[\\d.]*) =\\s*(?:_+|\\?)?\\s*${PW}s?\\s*$`, 'i')) || t.match(new RegExp(`how many ${PW}s? (?:are )?(?:there )?in (\\d[\\d.]*)`, 'i')); if (m && !/^\d/.test(m[1])) m = [0, m[2], m[1]];
      if (m && near(+m[1], v)) { p = pOf(m[2]); k = Math.round(v / Math.pow(10, p)); if (!near(k * Math.pow(10, p), v)) p = null; }
      else if ((m = t.match(new RegExp(`^\\W*(\\d+) ${PW} =`, 'i'))) && near(+m[1] * Math.pow(10, pOf(m[2])), v)) { p = pOf(m[2]); k = +m[1]; num = true; const q = t.slice(m[0].length).match(new RegExp(`^\\s*(?:_+|\\?)?\\s*${PW}`, 'i')); if (q) { const p2 = pOf(q[1]), k2 = Math.round(v / Math.pow(10, p2)); if (near(k2 * Math.pow(10, p2), v) && p2 < p) { p = p2; k = k2; num = false; } else p = null; } }
      if (p != null && k > 0 && k < 1e4 && okR(num ? v : k) && topP(v) - p <= 3) { const hi = used.filter(q => q >= p); if (hi.length && !used.some(q => q < p)) {
        if (num) return { kind: 'unit', v: N, eq: done => `${E.g(k)}${W(nmN(p, k))}${EQOP}${E.a(N, done)}`, steps: [S(`1 ${INFO(p)[5]} is ${numTxt(Math.pow(10, p))}.`, [p]), S(`${n(p, k)}: ${k > 5 ? `${k} × ${numTxt(Math.pow(10, p))}` : Array(k).fill(numTxt(Math.pow(10, p))).join(' + ')}.`, [p]), D1(`${n(p, k)} = ${A1(N)}.`, `The ${k} goes in the ${plural(p)} place.`, `${n(p, k)} is ${B(N)}.`, { blue: 'all' })] };
        return { kind: 'unit', v: N, eq: done => `${E.g(N)}${EQOP}${E.a(fmt(k), done)}${W(nmN(p, k))}`, steps: [S(`${Y1(N)} is ${andL(hi.map(q => n(q, dAt(v, q))))}.`, hi), ...hi.filter(q => q > p).map(q => S(`1 ${INFO(q)[5]} is ${fmt(Math.pow(10, q - p))} ${plural(p)}.${dAt(v, q) === 1 ? (hi.length < 2 ? `<br>Exchange 1 for 10${q - p > 1 ? ', again and again' : ''}.` : '') : `<br>${n(q, dAt(v, q))} are ${fmt(dAt(v, q) * Math.pow(10, q - p))} ${plural(p)}.`}`, [q])), D1(`${hi.length > 1 ? hi.map(q => fmt(dAt(v, q) * Math.pow(10, q - p))).join(' + ') + ` = ${fmt(k)}.<br>` : ''}${hi.length < 2 ? n(hi[0], dAt(v, hi[0])) : N} is ${A1(fmt(k))} ${nmN(p, k)}.`, `Read the number up to the ${plural(p)} place.`, `${hi.length < 2 ? n(hi[0], dAt(v, hi[0])) : N} is ${B(fmt(k))} ${nmN(p, k)}.`)].filter((x, i, A) => A.length > 2 || i < 9) }; } } }
    // halfway between two numbers
    if ((m = t.match(/(?:midpoint of|halfway between|middle of) (\d+) and (\d+)/i))) { const a = +m[1], b = +m[2], h = (a + b) / 2; if (near(h, v) && okR(h) && b > a) return { kind: 'mid', v: String(a), eq: null, steps: [S(`Start at ${Y1(fmt(a))}.<br>From ${fmt(a)} to ${fmt(b)} is ${fmt(b - a)}.`), S(`Half of ${fmt(b - a)} is ${SP('g', numTxt((b - a) / 2))}.`), D1(`${fmt(a)} + ${numTxt((b - a) / 2)} = ${A1(numTxt(h))}.<br>The midpoint is ${A1(numTxt(h))}.`, `It is ${numTxt((b - a) / 2)} from each end.`, `Halfway is ${B(numTxt(h))}.`, { v: numTxt(h), blue: 'all' })] }; }
    // a fact used 10, 100 times: "36 ÷ 4 = 9. 360 ÷ 4 =, 3600 ÷ 4 =", "7 × 6 = 42 ... 0.6 × 7 =", "42 × 3 = 126 ... 42 × 30 ="
    { const EX = [...t.replace(/(\d) ?([×÷]) ?(?=\d)/g, '$1 $2 ').matchAll(/(?<![\d.]|[+−×÷-] ?)(\d+(?:\.\d+)?) ([×÷]) (\d+(?:\.\d+)?)(?!\.?\d| ?[×÷])(?: = (\d+(?:\.\d+)?)(?!\.?\d| ?[×÷+−])(?=[.,]| [A-Z]|$|,? so|\.))?/g)].map(x => ({ a: +x[1], op: x[2], b: +x[3], r: x[4] != null ? +x[4] : null })), F = z => +(z.op === '×' ? z.a * z.b : z.a / z.b).toFixed(6), facts = EX.filter(z => z.r != null && near(F(z), z.r));
      const f = facts[0] || (/i know|use (?:the|this) fact/i.test(t) ? null : null); let Q = EX.filter(z => z.r == null || !near(F(z), z.r)).filter((z, i, A) => A.findIndex(y => y.a === z.a && y.b === z.b && y.op === z.op) === i && !(f && y1(z, f)));
      function y1(z, g) { return z.op === g.op && ((z.a === g.a && z.b === g.b) || (z.op === '×' && z.a === g.b && z.b === g.a)); }
      const ten = x => { const k = Math.round(Math.log10(x)); return near(Math.pow(10, k), x) || near(x / Math.pow(10, k), 1) ? k : null; };
      if (f && Q.length) { const L = Q.map(z => { const r = F(z), sc = z.op === f.op ? r / F(f) : 0, k = sc ? ten(sc) : null; const sw = z.op === '×' && k != null && [f.a, f.b].some(x => ten(z.a / x) != null && ten(z.b / (x === f.a ? f.b : f.a)) != null), dv = z.op === '÷' && ten(z.a / f.a) != null && ten(z.b / f.b) != null; return k && (sw || dv) && mkRow(r) && near(+r.toFixed(3), r) && okR(r) ? { z, r, k } : null; }).filter(Boolean).slice(0, 3);
        if (L.length && L.length === Math.min(3, Q.length) && (near(v, F(f)) || L.some(x => [x.r, x.z.a, x.z.b].some(y => near(y, v))) || [f.a, f.b].some(y => near(y, v)))) { const e1 = z => `${numTxt(z.a)} ${z.op} ${numTxt(z.b)}`, how = x => { const a0 = x.z.op === '÷' ? x.z.a : null, K = fmt(Math.pow(10, Math.abs(x.k))); if (a0 != null && x.z.b === f.b) return `${numTxt(x.z.a)} is ${x.k > 0 ? `${K} times` : `1/${K} of`} ${numTxt(f.a)}.`; const nw = [x.z.a, x.z.b].find(y => y !== f.a && y !== f.b), od = nw != null && [f.a, f.b].find(y => ten(nw / y)); return nw && od ? `${numTxt(nw)} is ${x.k > 0 ? `${K} times` : `1/${K} of`} ${numTxt(od)}.` : `The answer is ${x.k > 0 ? `${K} times` : `1/${K} of`} ${numTxt(F(f))}.`; };
          return { kind: 'fact', v: numTxt(F(f)), eq: L.length === 1 ? done => `${E.g(numTxt(L[0].z.a))}${E.op(L[0].z.op === '×' ? '*' : '/')}${E.g(numTxt(L[0].z.b))}${EQOP}${E.a(numTxt(L[0].r), done)}` : null, steps: [S(`Use the fact: ${Y1(`${e1(f)} = ${numTxt(F(f))}`)}.`), ...L.map((x, i) => { const last = i === L.length - 1, s0 = `${how(x)}<br>So the answer moves ${Math.abs(x.k)} place${Math.abs(x.k) > 1 ? 's' : ''} ${x.k > 0 ? 'left' : 'right'}.`; return S(last ? s0 : `${s0}<br>${e1(x.z)} = ${numTxt(x.r)}.`, [], last ? {} : { v: numTxt(x.r) }); }), D1(`${L.map(x => `${e1(x.z)} = ${A1(numTxt(x.r))}`).join('.<br>')}.`, 'The digits are the same. Only their place changes.', `${numTxt(L[L.length - 1].z.a)} ${L[0].z.op === '×' ? 'times' : 'divided by'} ${numTxt(L[L.length - 1].z.b)} is ${B(numTxt(L[L.length - 1].r))}.`, { v: numTxt(L[L.length - 1].r), blue: 'all' })] }; } }
      // two products compared: 45 × 100 ◯ 45 × 10
      const C = [...t.matchAll(/(?<![\d.])(\d+(?:\.\d+)?) ([×÷]) (\d+)/g)]; if (/compare|<, >|sign in the circle/i.test(t) && C.length >= 1) { let X = C.map(x => ({ a: +x[1], op: x[2], b: +x[3] })); const g = t.match(/(\d+) × (\d+?)(\d+) × (\d+)/); if (g && !/\d × \d+ \d/.test(t)) { const s = g[2] + g[3], o = []; for (let i = 1; i < s.length; i++) { const b = +s.slice(0, i), a = +s.slice(i); if (s[i] !== '0' && [10, 100, 1000].includes(b) || (b === +g[4] && a === +g[1])) o.push([b, a]); } const w = o.filter(([b, a]) => a === +g[1] || a * +g[4] === +g[1] * b || b === +g[4]); if (w.length !== 1) X = []; else X = [{ a: +g[1], op: '×', b: w[0][0] }, { a: w[0][1], op: '×', b: +g[4] }]; }
        if (X.length === 2 && X.every(z => mkRow(F(z)) && F(z) < 1e7) && X.some(z => near(z.a, v) || near(F(z), v) || near(z.b, v)) && X.every(z => [z.a, z.b].some(y => [10, 100, 1000].includes(y)))) { const [x, y] = X, a = F(x), b = F(y), sg = a > b ? '>' : a < b ? '<' : '=', e1 = z => `${numTxt(z.a)} × ${numTxt(z.b)}`, mv = z => { const q = [10, 100, 1000].includes(z.b) ? z.b : z.a, k = String(q).length - 1; return `${e1(z)}: move ${k} place${k > 1 ? 's' : ''} left.`; }; const base = z => numTxt([10, 100, 1000].includes(z.b) ? z.a : z.b);
          return { kind: 'fact', v: base(x), eq: done => `<span class="eq-g">${e1(x)}</span>${E.a(sg, done)}<span class="eq-g">${e1(y)}</span>`, steps: [S(`${mv(x)}<br>It is ${SP('o', numTxt(a))}.`, [], { v: numTxt(a) }), S(`${mv(y)}<br>It is ${SP('g', numTxt(b))}.`, [], { v: numTxt(b) }), D1(`${numTxt(a)} ${A1(esc(sg))} ${numTxt(b)}.<br>So ${e1(x)} ${A1(esc(sg))} ${e1(y)}.`, sg === '=' ? 'Both are the same number.' : 'More places to the left is a bigger number.', sg === '=' ? 'They are equal.' : `${numTxt(a)} is ${B(a > b ? 'greater' : 'less')} than ${numTxt(b)}.`)] }; } }
      // × 20 is × 2, then × 10
      const Z = EX.filter(z => z.r == null && Number.isInteger(z.b) && z.b >= 20 && /^[2-9]0+$/.test(String(z.b)) && okR(F(z))), z = Z.length === 1 && EX.filter(y => y.b === Z[0].b && y.a === Z[0].a).length === EX.filter(y => y.b >= 20).length ? Z[0] : null;
      if (z && !/estimate|mistake|who|match/i.test(t)) { const d = +String(z.b)[0], q = z.b / d, r = F(z), a1 = +(z.op === '×' ? z.a * d : z.a / d).toFixed(6), a2 = +(z.op === '×' ? z.a * q : z.a / q).toFixed(6), k = String(q).length - 1, seq = t.match(new RegExp(`${z.a} ?${z.op} ?(\\d+) ?${z.op} ?(\\d+)`)), qF = seq ? +seq[1] === q : false, mid = qF ? a2 : a1;
        if (Number.isInteger(r) && Number.isInteger(mid) && mkRow(r) && r < 1e7 && [z.a, mid, r, z.b, d].some(x => near(x, v))) { const sA = S(`${z.op === '×' ? 'Multiply' : 'Divide'} by ${d}:<br>${numTxt(qF ? a2 : z.a)} ${z.op} ${d} = ${numTxt(qF ? r : a1)}.`, [], { v: numTxt(qF ? r : a1) }), sB = S(`${z.op === '×' ? 'Multiply' : 'Divide'} by ${fmt(q)}: every digit moves ${k} place${k > 1 ? 's' : ''} to the ${z.op === '×' ? 'left' : 'right'}.<br>${numTxt(qF ? z.a : a1)} ${z.op} ${fmt(q)} = ${numTxt(qF ? a2 : r)}.`, [], { v: numTxt(qF ? a2 : r) });
          const two = qF ? [sB, sA] : [sA, sB], lt = two[1]; lt.say = lt.say.replace(/<br>[^<]*$/, ''); delete lt.v; if (!/moves/.test(lt.say)) lt.say = `${z.op === '×' ? 'Multiply' : 'Divide'} by ${d}: ${numTxt(a2)} ${z.op} ${d}.`;
          return { kind: 'fact', v: numTxt(z.a), eq: done => `${E.g(numTxt(z.a))}${E.op(z.op === '×' ? '*' : '/')}${E.g(numTxt(z.b))}${EQOP}${E.a(numTxt(r), done)}`, steps: [S(`Split ${Y1(fmt(z.b))}: ${fmt(z.b)} = ${d} × ${fmt(q)}.<br>Do it in 2 steps.`), two[0], two[1], D1(`${numTxt(mid)} ${z.op} ${qF ? d : fmt(q)} = ${A1(numTxt(r))}.<br>So ${numTxt(z.a)} ${z.op} ${fmt(z.b)} = ${A1(numTxt(r))}.`, `${z.op} ${d}, then ${z.op} ${fmt(q)} is the same as ${z.op} ${fmt(z.b)}.`, `${numTxt(z.a)} ${z.op === '×' ? 'times' : 'divided by'} ${fmt(z.b)} is ${B(numTxt(r))}.`, { v: numTxt(r), blue: 'all' })] }; } } }
    return null;
  }

  /* ---- and more questions of one number (22 Dec): amounts of money as dirhams (compare, order, what a digit is worth),
     a word name or places matched to a numeral, a claim checked, one place added to or taken from (632 + 4, 28,950 + 300),
     several numbers added one at a time, units exchanged (7 cm 5 mm), tenths and hundredths as fractions, digit cards made
     into the greatest number, a sum one more or 100 more than a known one, × 99 as × 100 and back */
  // "Circle True or False for each one": 2 or 3 claims, each worked out from its fact
  function claims(P, v0) {
    const v = nv(v0), t = String(probWords(P)).replace(/(\d),(?=\d{3}(?!\d))/g, '$1'), tf = /true.*false/i.test(t) || /sentences? that (?:is|are) (?:true|correct)/i.test(t), eqN = (t.match(/circle all .*?(?:equal(?: to)?|same as) (\d+(?:\.\d+)?)(?!\.?\d| ?[+−×÷])/i) || [])[1]; if (P.again || !(tf || eqN)) return null;
    const E = EE(), S = (say, x) => Object.assign({ say, lit: [], open: 'all' }, x || {});
    if (tf && !/[+×÷−]/.test(t)) { const H = { '1/2': 50, '1/4': 25, '3/4': 75 }, L = [...t.matchAll(/([13]\/[24]) = (0\.\d+)|(0\.\d+) = ([13]\/[24])/g)].map(x => ({ f: x[1] || x[4], d: x[2] || x[3] })); if (L.length > 1 && L.length < 4 && L.every(x => H[x.f]) && L.some(x => near(H[x.f] / 100, v) || near(+x.d, v))) return { kind: 'unit', v: numTxt(H[L[0].f] / 100), eq: null, steps: [...L.map((x, i) => S(`${x.f} of 100 is ${H[x.f]}.<br>So ${x.f} = ${SP(i % 2 ? 'g' : 'o', numTxt(H[x.f] / 100))}.`, { v: numTxt(H[x.f] / 100) })), S(L.map(x => `${x.f} = ${x.d} is ${A1(near(+x.d, H[x.f] / 100) ? 'true' : 'false')}.`).join('<br>') + E.end('Think of 100 hundredths in the whole.', `One quarter is ${E.b('25')} hundredths.`))] }; }
    const L = [...t.matchAll(new RegExp(`(?<![\\d.]|[+×÷−-] ?)(\\d+(?:\\.\\d+)?) ([+−×÷]) (\\d+(?:\\.\\d+)?)${eqN ? '()' : ' = (\\d+(?:\\.\\d+)?)'}(?!\\.?\\d| ?[×÷+−-])`, 'g'))].map(x => ({ a: +x[1], op: x[2], b: +x[3], c: eqN ? +eqN : +x[4] })), F = z => +(z.op === '×' ? z.a * z.b : z.op === '÷' ? z.a / z.b : z.op === '+' ? z.a + z.b : z.a - z.b).toFixed(6);
    if (L.length < 2 || L.length > 4 || (!eqN && (t.match(/=/g) || []).length !== L.length) || !L.some(z => [z.a, z.b, z.c, F(z)].some(y => near(y, v)))) return null;
    const bare = x => { let y = x; while (!near(y, Math.round(y))) y = +(y * 10).toFixed(6); y = Math.round(y); while (y > 9 && y % 10 === 0) y /= 10; return y; }, e1 = z => `${numTxt(z.a)} ${z.op} ${numTxt(z.b)}`, pw = z => /[×÷]/.test(z.op) && [10, 100, 1000].includes(z.b);
    const fact = z => { let a = bare(z.a), b = bare(z.b); if (/[+−]/.test(z.op)) { const [x, y] = z.op === '+' && z.a < z.b ? [z.b, z.a] : [z.a, z.b], d = dAt(x, 0); return y < 10 && x >= 10 && Number.isInteger(x) && (z.op === '+' ? d + y < 10 : d >= y) ? `Only the ones change: ${d} ${z.op} ${y} = ${z.op === '+' ? d + y : d - y}.` : null; }
      let r = z.op === '×' ? a * b : a / b; if (z.op === '÷' && !Number.isInteger(r)) { a *= 10; r = a / b; } if ((z.op === '÷' && bare(F(z)) !== bare(r)) || !Number.isInteger(r) || (a === z.a && b === z.b) || Math.min(a, b) > 12 || (z.op === '×' && (a === 1 || b === 1))) return null; return `Use the fact ${a} ${z.op} ${b} = ${r}.`; };
    if (!L.every(z => F(z) >= 0 && mkRow(F(z)) && near(F(z), +F(z).toFixed(3)) && F(z) < 1e7)) return null; const K = L.map(z => pw(z) ? `Move ${String(z.b).length - 1} place${z.b > 10 ? 's' : ''} to the ${z.op === '×' ? 'left' : 'right'}.` : fact(z));
    if (!K.every(Boolean)) return null; const ok = L.filter(z => near(F(z), z.c)); if (eqN && !ok.length) return null;
    return { kind: 'fact', v: numTxt(F(L[0])), eq: null, steps: [...L.map((z, i) => S(`${K[i]}<br>${e1(z)} = ${SP(i % 2 ? 'g' : 'o', numTxt(F(z)))}.`, { v: numTxt(F(z)) })), S((eqN ? `${andL(ok.map(z => A1(e1(z))))}<br>equal${ok.length > 1 ? '' : 's'} ${numTxt(+eqN)}.` : L.length > 3 ? `True: ${andL(ok.map(z => A1(`${e1(z)} = ${numTxt(z.c)}`)))}.` : L.map(z => `${e1(z)} = ${numTxt(z.c)} is ${A1(near(F(z), z.c) ? 'true' : 'false')}.`).join('<br>')) + E.end('Work it out first. Then check the claim.', 'Check the place of each digit.'), { v: numTxt(F(eqN ? ok[0] : L[L.length - 1])) })] };
  }
  function placeMore1(P, v0) {
    const v = nv(v0); if (!Number.isFinite(v) || !mkRow(v)) return null;
    const E = EE(), B = E.b, ans = (P.ans || []).filter(Number.isFinite), okR = x => !ans.length || ans.some(y => near(y, x)), N = numTxt(v), n = (p, k) => `${fmt(k)} ${nmN(p, k)}`;
    const nc = s => String(s || '').replace(/(\d),(?=\d{3}(?!\d))/g, '$1'), t = nc(probWords(P)), raw = nc(P.text).replace(/\s+/g, ' '), wk = nc(P.work), F6 = x => +x.toFixed(6); let m;
    const S = (say, lit, x) => Object.assign({ say, lit: lit || [], open: 'all' }, x || {}), D1 = (say, why, echo, x) => S(say + E.end(why, echo), [], x);
    const usedOf = x => topDown(x).filter(p => dAt(x, p)), places = x => usedOf(x).map(p => n(p, dAt(x, p))), val = (x, p) => numTxt(F6(dAt(x, p) * Math.pow(10, p)));
    const re = (text, x) => { const Q = Object.assign({}, P, { text, ans: [], work: '', ex: null, exA: null, again: 1 }); return placeRead(Q, x) || placeMore0(Q, x); };
    const plus = (K, line, f) => { if (!K) return null; sayIn(K, line); if (f) K.eq = null; return K; };
    // money: QR 37 and 40 dh
    const MO = [...raw.replace(/(QR \d+)(?= ?and)/g, '$1 ').matchAll(/(?:([A-D])\)? ?|\b([a-d])\) ?)?QR (\d+)(?: *and (\d+)(?: ?dh)?)?(?![\d.])/g)].map(x => ({ id: x[1] || (x[2] ? x[2] + ')' : ''), q: +x[3], d: +(x[4] || 0), c: +x[3] * 100 + +(x[4] || 0) }));
    if (MO.length && MO.some(x => x.d) && Number.isInteger(v)) {
      const nm = x => `QR ${x.q}${x.d ? ` and ${x.d} dh` : ''}`, how = (x, k) => `${nm(x)}:<br>${x.d ? `${fmt(x.q * 100)} + ${x.d} =` : 'that is'} ${SP(k || 'o', fmt(x.c))} dirhams.`, r1 = S('QR 1 is 100 dirhams.<br>Make each amount dirhams.', [2]);
      if (MO.length === 1 && near(MO[0].c, v) && /dh = (?:_+ ?)?dh|= *(?:_+)? *dh/.test(raw)) return { kind: 'money', v: N, eq: done => `<span class="eq-g">${nm(MO[0])}</span>${EQOP}${E.a(N, done)}<span class="eq-w">dh</span>`, steps: [S('QR 1 is 100 dirhams.', [2]), S(`QR ${MO[0].q} is ${SP('o', fmt(MO[0].q * 100))} dirhams.`, topDown(v).filter(p => p >= 2)), D1(`${fmt(MO[0].q * 100)} + ${MO[0].d} = ${A1(N)} dirhams.`, 'The riyals are hundreds of dirhams.', `It is ${B(N)} dirhams.`, { blue: 'all' })] };
      if ((m = raw.match(/what (?:is )?the (\d)(?: is)? worth/i))) { const L = MO.filter(x => String(x.q).includes(m[1]) !== String(x.d).includes(m[1])).slice(0, 4); if (L.length === MO.length && L.length) { const w = x => { const inQ = String(x.q).includes(m[1]), s = inQ ? String(x.q) : String(x.d), k = +m[1] * Math.pow(10, s.length - 1 - s.indexOf(m[1])); return { inQ, k, p: s.length - 1 - s.indexOf(m[1]) + (inQ ? 2 : 0), txt: inQ ? `QR ${k}` : `${k} dh` }; };
        if (new RegExp(`(?<![\\d])${L[0].c}`).test(String(v)) || L.some(x => x.c === v)) return { kind: 'money', v: String(L[0].c), eq: null, steps: [S('Put the money on the chart.<br>Riyals are hundreds of dirhams.', topDown(L[0].c).filter(p => p >= 2)), ...L.map((x, i) => { const y = w(x); return S(`${nm(x)}: the ${m[1]} is in the ${y.inQ ? 'riyals' : 'dirhams'}.${i < L.length - 1 ? '<br>' + `It is worth ${y.txt}.` : ''}`, [y.p], { v: String(x.c) }); }), D1(L.length > 1 ? `The ${m[1]} is worth ${andL(L.map(x => A1(w(x).txt)))}.` : `The ${m[1]} is worth ${A1(w(L[0]).txt)}.`, 'The place tells what a digit is worth.', `Here the ${m[1]} is ${B(w(L[L.length - 1]).txt)}.`, { v: String(L[L.length - 1].c), blue: [w(L[L.length - 1]).p] })] }; } }
      const ask = /<, ?>|[<>] or =/.test(raw) ? 'sign' : /\border\b/i.test(raw) ? 'order' : /true.*false/i.test(raw) && /QR[^<>]*[<>]/.test(raw) ? 'tf' : /greatest|saves more|which .*more|most\b/i.test(raw) ? 'max' : /smallest|least|less\b/i.test(raw) ? 'min' : '';
      if (ask && MO.length >= 2 && MO.length <= 4 && MO.some(x => near(x.c, v)) && MO.every(x => x.d < 100)) { const O = MO.slice().sort((x, y) => x.c - y.c), up = !/greatest to smallest/i.test(raw), G = up ? O : O.slice().reverse(), col = ['o', 'g', 'o', 'g'];
        const st = [MO.length < 4 ? r1 : null, ...MO.map((x, i) => S((MO.length > 3 && !i ? 'QR 1 is 100 dirhams.<br>' : '') + (x.id ? `${esc(x.id)} ` : '') + how(x, col[i]), [], { v: String(x.c) }))].filter(Boolean);
        if (MO.length === 2) { const [a, b] = MO, sg = a.c > b.c ? '>' : a.c < b.c ? '<' : '=', g0 = raw.match(/dh ([<>]) QR/), who = [...raw.matchAll(/Class (\w+) saves/g)].map(x => x[1]), hi = a.c > b.c ? 0 : 1;
          st.push(D1(`${fmt(a.c)} ${A1(esc(sg))} ${fmt(b.c)}.<br>So ${nm(a)} ${A1(esc(sg))} ${nm(b)}.${ask === 'tf' && g0 ? `<br>The claim is ${A1(g0[1] === sg ? 'true' : 'false')}.` : ask === 'max' && who.length === 2 ? `<br>${A1(who[hi])} saves more.` : ''}`, a.q === b.q ? 'The riyals are the same. Compare the dirhams.' : 'Compare the riyals first.', `${fmt(a.c)} is ${B(sg === '>' ? 'greater' : sg === '<' ? 'less' : 'the same')}.`, { v: String(MO[hi].c) })); return { kind: 'money', v: String(a.c), eq: ask === 'sign' ? done => `<span class="eq-g">${nm(a)}</span>${E.a(sg, done)}<span class="eq-g">${nm(b)}</span>` : null, steps: st }; }
        const top = ask === 'order' ? null : ask === 'max' ? O[O.length - 1] : O[0], q0 = O.some((x, i) => i && x.c === O[i - 1].c); if (!q0 && MO.every(x => x.id)) { const same = O.some((x, i) => i && x.q === O[i - 1].q);
          st.push(top ? D1(`${fmt(top.c)} is the ${ask === 'max' ? 'greatest' : 'smallest'}.<br>So it is ${A1(`${esc(top.id)} ${nm(top)}`)}.`, 'Compare the riyals first.', `${fmt(top.c)} is the ${B(ask === 'max' ? 'greatest' : 'smallest')}.`, { v: String(top.c), blue: 'all' }) : D1(`${G.map(x => fmt(x.c)).join(up ? ' &lt; ' : ' &gt; ')}.<br>The order is ${A1(G.map(x => x.id).join(', '))}.`, same ? 'Same riyals? Compare the dirhams.' : 'Compare the riyals first.', `The ${up ? 'smallest' : 'greatest'} is ${B(G[0].id)}.`, { v: String(G[0].c) }));
          return { kind: 'money', v: String(MO[0].c), eq: null, steps: st }; } } }
    if (MO.length) return null;
    // digits said as places: which number has 6 ones and 3 tenths; the numeral for six hundred fifty
    const CH = [...t.matchAll(/\b[a-h]\) ?(\d+(?:\.\d+)?)(?![\d.]*\d)/g)].map(x => +x[1]);
    { const un = [...t.matchAll(new RegExp(`(\\d+) ${PW}(?![a-z])`, 'gi'))].map(x => [+x[1], pOf(x[2])]), sm = F6(un.reduce((x, [k, p]) => x + k * Math.pow(10, p), 0)), build = (say0, end) => { const U = usedOf(v), ps = topDown(v), at = i => ({ as: { d: Object.fromEntries(ps.filter(q => q >= U[i]).map(q => [q, dAt(v, q)])), gap: ps.filter(q => q < U[i]) }, open: ps.filter(q => q >= U[i]) });
        return { kind: 'places', v: N, eq: null, steps: [...U.map((p, i) => S(`${i ? '' : say0 || ''}Write ${Y1(dAt(v, p))} in the ${plural(p)} place.`, [p], at(i))), D1(`The number is ${A1(N)}.${end || ''}`, 'Each digit tells how many are in its place.', `The number is ${B(N)}.`, { blue: 'all' })] }; };
      if (/which number has/i.test(t) && un.length > 1 && near(sm, v) && okR(v) && un.every(x => x[0] < 10) && (!CH.length || CH.some(x => near(x, v)))) return build();
      const wn = wordNums(t), own = Number.isInteger(v) && wordsOfN(v), asN = /numeral|which is\b|\bwrites?\b.* as (?:\d|_)|write the numbers?\b/i.test(t) && own && nc(t).toLowerCase().replace(/[-,]| and\b/g, ' ').replace(/ +/g, ' ').includes(own.toLowerCase().replace(/[-,]| and\b/g, ' ').replace(/ +/g, ' ')); void wn;
      if (asN && usedOf(v).length && v < 1e5 && okR(v) && !/after|before/i.test(t)) { const bad = (t.match(/ as (\d+)/) || [])[1], C = v < 1000 || usedOf(v).length < 3 ? null : 1; if (v >= 10 && !(C && v >= 1e4)) return build(`${esc(own[0].toUpperCase() + own.slice(1))}.<br>`, bad && +bad !== v ? `<br>${numTxt(+bad)} is ${A1('not')} right.` : ''); }
      // a wrong name for a number: "writes 57 as five-seven"
      if (/true.*false/i.test(t) && (m = t.match(/writes (\d+) (?:as|in words as) ["“]([a-z -]+)["”]/i)) && +m[1] === v && own) return plus(re(`Write ${v} in words.`, v), m[2].toLowerCase().replace(/[-, ]/g, '') === own.toLowerCase().replace(/[-, ]/g, '') ? `“${esc(m[2])}” is ${A1('true')}.` : `So “${esc(m[2])}” is ${A1('false')}.`);
      if (/true.*false/i.test(t) && (m = t.match(/["“](\d+) is ([a-z ,-]+?)[.]?["”]/i)) && +m[1] === v && own && /million|thousand|hundred|ty/i.test(m[2])) { const z = x => x.toLowerCase().replace(/ and /g, ' ').replace(/[-, .]/g, ''); return plus(re(`Write ${v} in words.`, v), z(m[2]) === z(own) ? `The claim is ${A1('true')}.` : `The claim is ${A1('false')}.`); }
    }
    // tenths and hundredths: 13 tenths; 0.36 as a fraction; 0.4 = 0.400; "3 hundreds" is not 3 hundredths
    if (!Number.isInteger(v) && v < 10 || v === 1 || /tenths|hundredths/.test(t)) {
      const T10 = [[-1, 10, 'tenth'], [-2, 100, 'hundredth'], [-3, 1000, 'thousandth']], fr = (a, b) => `<span class="eq-w">${a}/${b}</span>`, sml = T10.find(x => near(F6(v * x[1]), Math.round(v * x[1])));
      if ((m = t.match(/there are (\d+) (tenth|hundredth)s/i)) && /exchange 10/i.test(t) && near(+m[1] * Math.pow(10, pOf(m[2])), v)) { const p = pOf(m[2]), k = +m[1], a = Math.floor(k / 10), b = k % 10; if (a) return { kind: 'unit', v: N, eq: null, steps: [S(`10 ${plural(p)} make 1 ${INFO(p + 1)[5]}.`, [p + 1]), S(`${k} ${plural(p)} is ${a * 10} ${plural(p)} and ${b} more.<br>Exchange ${a * 10} ${plural(p)} for ${n(p + 1, a)}.`, [p, p + 1]), D1(`${n(p + 1, a)} and ${n(p, b)}.<br>The number is ${A1(N)}.`, `10 ${plural(p)} have the same value as 1 ${INFO(p + 1)[5]}.`, `${k} ${plural(p)} is ${B(N)}.`, { blue: 'all' })] }; }
      if (((m = t.match(/write (\d+) (tenth|hundredth|thousandth)s? as a fraction/i)) && near(+m[1] * Math.pow(10, pOf(m[2])), v)) || ((m = t.match(/write (0\.\d+) as a fraction/i)) && near(+m[1], v))) { const x = sml, k = Math.round(v * x[1]), g = (a, b) => b ? g(b, a % b) : a, G = g(k, x[1]); if (x) return { kind: 'unit', v: N, eq: null, steps: [S(`${Y1(N)} ends in the ${x[2]}s place.`, [x[0]]), S(`${N} is ${k} ${x[2]}${k === 1 ? '' : 's'}.<br>The whole has ${fmt(x[1])} equal parts.`, usedOf(v)), D1(`${N} = ${A1(`${k}/${fmt(x[1])}`)}${G > 1 && x[1] <= 100 ? ` = ${A1(`${k / G}/${x[1] / G}`)}` : ''}.`, `The last place names the parts: ${x[2]}s.`, `${N} is ${B(k)} ${x[2]}${k === 1 ? '' : 's'}.`)] }; }
      if (/halves|quarters|1\/2 = |1\/4 = /i.test(t) && /as decimals/i.test(t) && [0.5, 0.25, 0.75].some(x => near(x, v))) { const L = [['1/2', 50, 0.5], ['1/4', 25, 0.25], ['3/4', 75, 0.75]].filter(x => new RegExp(`(?<!\\d)${x[0]} =`).test(t)); if (L.length) return { kind: 'unit', v: numTxt(L[0][2]), eq: null, steps: [S('Make the whole 100 hundredths.', [-2]), ...L.map((x, i) => S(`${x[0]} of 100 is ${SP(i % 2 ? 'g' : 'o', x[1])}.<br>That is ${x[1]} hundredths.`, [-1, -2], { v: numTxt(x[2]) })), D1(`${L.map(x => `${x[0]} = ${A1(numTxt(x[2]))}`).join('. &nbsp;')}.`, 'Halves and quarters of 100 are whole numbers.', `${L[L.length - 1][0] === '3/4' ? 'Three quarters' : L[L.length - 1][0] === '1/4' ? 'One quarter' : 'One half'} is ${B(numTxt(L[L.length - 1][2]))}.`, { v: numTxt(L[L.length - 1][2]) })] }; }
      if ((m = t.match(/["““].*?(\d) hundreds\b/)) && near(+m[1] / 100, v) && /correct|right/i.test(t)) return { kind: 'unit', v: N, eq: null, steps: [S(`${n(2, +m[1])} is ${+m[1] * 100}. That is a big number.`), S(`The ${m[1]} is in the ${SP('g', 'hundredths')} place.<br>It is after the point.`, [-2]), D1(`${n(-2, +m[1])} = ${N}.<br>${A1('No')}: say hundredths, not hundreds.`, 'Hundredths are parts of 1. Hundreds are 100s.', `${N} is ${m[1]} ${B('hundredths')}.`, { lit: [-2] })] };
      if ((m = t.match(/(\d) tenths?|\b0\.(\d) is shaded/)) && /60 hundredths|(\d)0 hundredths/.test(t) && /both/i.test(t)) { const d = +(m[1] || m[2]); if (near(d / 10, v) && t.includes(`${d}0 hundredths`)) return { kind: 'unit', v: numTxt(d / 10), eq: null, steps: [S(`${d / 10} is ${n(-1, d)}.`, [-1]), S(`1 tenth is 10 hundredths.<br>${n(-1, d)} is ${d}0 hundredths.`, [-1]), D1(`${d / 10} = ${d}0 hundredths.<br>${A1('Both')} are correct.`, 'The amount is the same. The name is different.', `${d} tenths is ${B(`${d}0`)} hundredths.`)] }; }
      if ((m = [...t.matchAll(/(?<![\d.])(0\.\d+) = (0\.\d+)/g)]).length && /true.*false/i.test(t) && m.length < 3 && m.some(x => near(+x[1], v))) { const L = m.map(x => ({ a: x[1], b: x[2], ok: near(+x[1], +x[2]) })), d3 = x => (x + '000').slice(0, 5), nz = x => { const u = usedOf(+x); return u.map(p => n(p, dAt(+x, p))).join(' and '); }; return { kind: 'unit', v: L[0].a, eq: null, steps: [S(`Read ${Y1(L[0].a)}: ${nz(L[0].a)}.`, usedOf(+L[0].a)), ...L.map(x => S(`${x.b} is ${nz(x.b)}${x.ok ? `.<br>A 0 at the end adds nothing.` : `.<br>That is not ${nz(x.a)}.`}`, usedOf(+x.b), { v: numTxt(+x.b) })), D1(L.map(x => `${x.a} = ${x.b} is ${A1(x.ok ? 'true' : 'false')}.`).join('<br>'), 'Look at the place of each digit.', `The digit is in the ${B(plural(usedOf(+L[0].a)[0]))} place.`)] }; void d3; }
    }
    if ((m = t.match(/10 ones make 1 (ten),? /i)) && v === 10) return { kind: 'unit', v: '10', eq: null, steps: [S('Count 10 ones. The ones place is full.', [0]), S('Exchange 10 ones for 1 in the next place.', [0, 1]), D1(`10 ones make ${A1('1 ten')}.`, 'Each place is 10 times the place on its right.', `Ten ones make ${B('one ten')}.`, { blue: [1] })] };
    // the value of the 6 in each number; all the numbers with 4 thousandths
    if ((m = t.match(/value of the (\d) in each/i)) || (m = t.match(/numbers with (\d) (tenth|hundredth|thousandth|one|ten|hundred)s?/i))) { const d = +m[1], p = m[2] ? pOf(m[2]) : null, L = [...t.slice(m.index + m[0].length).matchAll(/(?<![\d.])\d+(?:\.\d+)?(?![\d.]*\d)/g)].map(x => x[0]).filter(x => mkRow(+x)), pl = x => usedOf(+x).filter(q => dAt(+x, q) === d);
      if (p == null && L.length > 1 && L.length < 5 && L.every(x => pl(x).length === 1) && L.some(x => near(+x, v)) && L.every(x => okR(F6(d * Math.pow(10, pl(x)[0]))))) return { kind: 'value', v: L[0], eq: null, steps: [...L.map((x, i) => S(`${Y1(numTxt(+x))}: the ${d} is in the ${plural(pl(x)[0])} place.${i < L.length - 1 ? `<br>It is worth ${val(+x, pl(x)[0])}.` : ''}`, [pl(x)[0]], { v: numTxt(+x) })), D1(`The ${d} is worth ${andL(L.map(x => A1(val(+x, pl(x)[0]))))}.`, 'The place tells what a digit is worth.', `In ${numTxt(+L[L.length - 1])} it is ${B(val(+L[L.length - 1], pl(L[L.length - 1])[0]))}.`, { v: numTxt(+L[L.length - 1]), blue: [pl(L[L.length - 1])[0]] })] };
      if (p != null && L.length > 2 && L.length <= 6 && L.some(x => near(+x, v))) { const Y = L.filter(x => dAt(+x, p) === d), no = L.filter(x => !Y.includes(x)); if (Y.length && Y.length < 4 && no.length) return { kind: 'value', v: N, eq: null, steps: [S(`Find the ${SP('g', plural(p))} place.<br>Look for a ${d} there.`, [p]), S(`${numTxt(+Y[0])} has a ${d} in the ${plural(p)} place. Yes.`, [p], { v: numTxt(+Y[0]) }), S(`${numTxt(+no[0])} has ${dAt(+no[0], p)} in the ${plural(p)} place. No.`, [p], { v: numTxt(+no[0]) }), D1(`${A1(andL(Y.map(x => numTxt(+x))))} ${Y.length > 1 ? 'have' : 'has'} ${n(p, d)}.`, 'The place matters, not only the digit.', `Look at the ${B(plural(p))} place.`, { v: numTxt(+Y[0]), blue: [p] })] }; } }
    // a sum that changes one place: 632 + 4 =, 28950 + 300 =, 503 − 10 =
    { const L = [...t.matchAll(/(?<![\d.]|[+×÷−-] ?)(\d+) ?([+−–-]) ?(\d+)(?!\.?\d| ?[+−×÷–-]|\/)(?: = ?(\d+))?/g)].map(x => ({ a: +x[1], op: x[2] === '+' ? '+' : '−', b: +x[3], g: x[4] })), z0 = L.filter(z => /^[1-9]0*$/.test(String(z.b)) && String(z.b).length <= String(z.a).length && (z.op === '+' || z.b < z.a)), hit = z0.filter(z => near(z.a, v) || near(z.op === '+' ? z.a + z.b : z.a - z.b, v)), F = z => z.op === '+' ? z.a + z.b : z.a - z.b;
      let U = hit.length ? L.filter(z => z.op && z0.includes(z) && (z.g == null || !near(+z.g, F(z)))).filter((z, i, A) => A.findIndex(y => y.a === z.a && y.b === z.b && y.op === z.op) === i) : []; if (/true.*false|circle|mistake|\d\/\d|find .*missing|start at/i.test(t)) U = [];
      if (U.length && U.length <= 2 && L.length <= 3 && L.every(z => (z.g != null && near(+z.g, F(z))) || U.some(y => y.a === z.a && y.b === z.b && y.op === z.op)) && U.every(z => okR(F(z)) && z.a >= 10 && z.a < 1e6)) { const st = [];
        U.forEach((z, i) => { const p = String(z.b).length - 1, d = +String(z.b)[0], a = dAt(z.a, p), r = F(z), c = z.op === '+' ? a + d > 9 : a < d, last = i === U.length - 1, q = nextUp(z.a, p); st.push(S(`${fmt(z.a)} has ${SP('o', n(p, a))}.<br>${z.op === '+' ? 'Add' : 'Take away'} ${SP('g', n(p, d))}.`, [p], { v: String(z.a) }));
          st.push(S(c ? (z.op === '+' ? `${a} + ${d} = ${a + d} ${plural(p)}.<br>Exchange 10 ${plural(p)} for 1 ${INFO(p + 1)[5]}.` : `${a ? `${a} is` : '0 is'} not enough.<br>Exchange 1 ${INFO(q)[5]}${q - p > 1 ? ` for ${fmt(Math.pow(10, q - p))} ${plural(p)}` : ` for 10 ${plural(p)}`}.`) : `${a} ${z.op} ${d} = ${z.op === '+' ? a + d : a - d} ${plural(p)}.<br>The other digits stay.${last ? '' : ` ${fmt(z.a)} ${z.op} ${fmt(z.b)} = ${fmt(r)}.`}`, c ? [p, z.op === '+' ? p + 1 : q] : [p], Object.assign(c && z.op !== '+' ? {} : { cells: { [p]: z.op === '+' ? a + d : a - d } }, c || last ? {} : { v: String(r) }))); });
        const z = U[U.length - 1]; if (st.length < 3) st.unshift(S(`Read ${Y1(fmt(z.a))}: ${andL(places(z.a))}.`, [])); st.push(D1(U.map(y => `${fmt(y.a)} ${y.op} ${fmt(y.b)} = ${A1(fmt(F(y)))}.`).join('<br>'), 'Change only the place you add to or take from.', `The answer is ${B(fmt(F(z)))}.`, { v: String(F(z)), blue: 'all' })); if (st.length > 6) return null;
        return { kind: 'step', v: String(U[0].a), eq: U.length > 1 ? null : done => `${E.g(fmt(z.a))}${E.op(z.op === '+' ? '+' : '-')}${E.g(fmt(z.b))}${EQOP}${E.a(fmt(F(z)), done)}`, steps: st }; } }
    // two numbers said in places: "4 thousands, 2 hundreds, 7 tens, 1 one = 6 thousands ..."
    { const G = t.split('=').map(x => [...x.matchAll(new RegExp(`(\\d+) ${PW}(?![a-z])`, 'gi'))].map(y => [+y[1], pOf(y[2])])).filter(x => x.length > 1).map(x => ({ x, r: F6(x.reduce((a, [k, p]) => a + k * Math.pow(10, p), 0)) })); if (G.length === 2 && /write the numbers?/i.test(t) && G.every(g => okR(g.r) && g.x.every(y => y[0] < 10)) && G.some(g => near(g.r, v))) { const say = g => { const z = topDown(g.r).filter(p => !dAt(g.r, p)); return `${g.x.filter(y => y[0]).map(y => n(y[1], y[0])).join(', ')}:<br>`; }; return { kind: 'step', v: String(G[0].r), eq: null, steps: [S('Each name is a place.<br>Write each digit in its place.'), ...G.map((g, i) => S(`${say(g)}${SP(i ? 'g' : 'o', numTxt(g.r))}.`, usedOf(g.r), { v: String(g.r) })), D1(`The numbers are ${A1(numTxt(G[0].r))} and ${A1(numTxt(G[1].r))}.`, 'Write 0 when a place has none.', 'Each digit goes in its place.', { v: String(G[1].r) })] }; } }
    // a long number from its words, one part between commas at a time
    if (Number.isInteger(v) && v >= 1e4 && /numeral|\bwrites?\b/i.test(t)) { const own = wordsOfN(v), z = x => x.toLowerCase().replace(/ and /g, ' ').replace(/[-, .]/g, ''); if (own && z(t).includes(z(own)) && okR(v)) { const C = chunks(v), bad = (t.match(/ as (\d+)/) || [])[1], ps = topDown(v), nm = c => fmt(c.val).split(',')[0], st = C.map((c, i) => { const lo = Math.min(...c.ps), first = !i, d3 = first ? String(c.n) : String(c.n).padStart(3, '0'); return S(`${wordsOfN(c.val)[0].toUpperCase() + wordsOfN(c.val).slice(1)}: write ${Y1(d3)}${lo >= 3 ? `, then a comma` : ''}.${!first && d3 !== String(c.n) ? '<br>A part has 3 digits. Fill it with 0.' : ''}`, c.ps, { as: { d: Object.fromEntries(ps.filter(q => q >= lo).map(q => [q, dAt(v, q)])), gap: ps.filter(q => q < lo) }, open: ps.filter(q => q >= lo) }); }); if (C.length > 1) return { kind: 'places', v: N, eq: null, steps: [...st, D1(`The number is ${A1(N)}.${bad && +bad !== v ? `<br>${fmt(+bad)} is ${A1('not')} right.` : ''}`, 'Each part after a comma has 3 digits.', 'Write 3 digits after each comma.', { blue: 'all' })] }; } }
    // how many of a unit, claimed: "There are 52 hundred thousands in 5,200,000."
    if ((m = t.match(new RegExp(`there are (\\d+) ${PW} in (\\d+)`, 'i'))) && near(+m[3], v)) { const p = pOf(m[2]), k = v / Math.pow(10, p), q = usedOf(v).filter(x => x >= p); if (Number.isInteger(k) && q.length < 4) return { kind: 'unit', v: N, eq: null, steps: [S(`${Y1(N)} is ${andL(q.map(x => n(x, dAt(v, x))))}.`, q), ...q.filter(x => x > p).map(x => S(`${n(x, dAt(v, x))} ${dAt(v, x) === 1 ? 'is' : 'are'} ${fmt(dAt(v, x) * Math.pow(10, x - p))} ${plural(p)}.`, [x])), D1(`${q.length > 1 ? `${q.map(x => fmt(dAt(v, x) * Math.pow(10, x - p))).join(' + ')} = ` : 'There are '}${A1(fmt(k))} ${nmN(p, k)}.<br>The claim is ${A1(k === +m[1] ? 'true' : 'false')}.`, `Read the number up to the ${plural(p)} place.`, `${B(fmt(k))} ${nmN(p, k)}.`)] }; }
    // the part that is not there
    if (/missing part/i.test(t) && ans.length === 1 && Number.isInteger(v)) { const p = usedOf(v).find(x => near(dAt(v, x) * Math.pow(10, x), ans[0])), O = usedOf(v).filter(x => x !== p); if (p != null && O.length && O.length < 5) return { kind: 'parts', v: N, eq: null, steps: [S(`Read ${Y1(N)} one place at a time.`, topDown(v)), S(`We have ${andL(O.map(x => SP('o', val(v, x))))}.`, O), S(`No part shows the ${plural(p)}.`, [p]), D1(`${n(p, dAt(v, p))} is ${A1(val(v, p))}.<br>The missing part is ${A1(val(v, p))}.`, 'The parts make the whole number.', `The missing part is ${B(val(v, p))}.`, { lit: [p] })] }; }
    // a digit that is there two times: "the value of the 2 in 214,254"
    if ((m = t.match(/value of the (\d) in (\d+(?:\.\d+)?)/i)) && near(+m[2], v)) { const Q = usedOf(v).filter(p => dAt(v, p) === +m[1]); if (Q.length === 2) return { kind: 'value', v: N, eq: null, steps: [S(`${Y1(N)} has two ${m[1]}s.<br>Look at the place of each one.`, Q), S(`The first ${m[1]} is in the ${plural(Q[0])} place.`, [Q[0]]), S(`The second ${m[1]} is in the ${plural(Q[1])} place.`, [Q[1]]), D1(`They are worth ${A1(val(v, Q[0]))} and ${A1(val(v, Q[1]))}.`, 'The place tells what a digit is worth.', `The place tells the ${B('value')}.`, { lit: Q, blue: Q })] }; }
    // which is the greatest? the numbers one at a time, the first place that is not the same decides
    if (/greater|greatest|smaller|smallest|largest|biggest/i.test(t) && !/[+×÷−]|estimate|cards?\b/.test(t)) { const L = [...t.replace(/(?<!\d)(\d) (\d{3})(?!\d)/g, '$1$2').matchAll(/(?<![\d.])\d+(?:\.\d+)?(?!\.?\d)/g)].map(x => +x[0]), up = /greater|greatest|largest|biggest/i.test(t); if (L.length > 1 && L.length < 5 && new Set(L).size === L.length && L.some(x => near(x, v)) && L.every(x => x >= 10 && mkRow(x))) { const O = L.slice().sort((a, b) => up ? b - a : a - b), w = O[0]; if (okR(w)) { const tp = Math.max(...L.map(topP)), lo = Math.min(...L.flatMap(topDown)), ps = range(tp, lo), p = ps.find(q => new Set(L.map(x => dAt(x, q))).size > 1);
      const same = p < tp ? `The ${andL(ps.filter(q => q > p).map(plural))} are the same.<br>` : '', q = p, tie = L.filter(x => dAt(x, q) === dAt(w, q)), st = [S(p === tp ? `Compare the ${SP('o', plural(tp))} first.` : `${same}Compare the ${SP('o', plural(p))}.`, [p], { v: String(L[0]) }), ...L.slice(0, 4).map(x => S(`${numTxt(x)} has ${SP('o', n(p, dAt(x, p)))}.`, [p], { v: String(x) }))]; let more = ''; if (tie.length > 1) { const p2 = ps.find(z => z < p && new Set(tie.map(x => dAt(x, z))).size > 1); more = `${andL(tie.map(numTxt))}: compare the ${plural(p2)}.<br>`; st.push(S(`${andL(tie.map(numTxt))} have the same ${plural(p)}.<br>Compare the ${SP('g', plural(p2))}.`, [p2], { v: String(w) })); } st.push(D1(`${A1(numTxt(w))} is the ${L.length > 2 ? (up ? 'greatest' : 'smallest') : up ? 'greater' : 'smaller'}${L.length > 2 ? '' : ' number'}.`, 'Start at the biggest place.', `${B(numTxt(w))} is ${L.length > 2 ? 'the ' + (up ? 'greatest' : 'smallest') : up ? 'greater' : 'smaller'}.`, { v: String(w), blue: 'all' })); void more; if (st.length <= 7) return { kind: 'step', v: String(L[0]), eq: null, steps: st }; } } }
    // a division done in parts the problem gives: 500 ÷ 5 =, 25 ÷ 5 =, 525 ÷ 5 =
    { const D = [...t.matchAll(/(?<![\d.])(\d+) ÷ (\d+)(?!\.?\d)/g)].map(x => ({ a: +x[1], b: +x[2] })).filter((z, i, A) => A.findIndex(y => y.a === z.a && y.b === z.b) === i), w = D.slice().sort((x, y) => y.a - x.a)[0], Q = D.filter(z => z !== w); if (w && Q.length === 2 && Q.every(z => z.b === w.b && z.a % z.b === 0) && Q[0].a + Q[1].a === w.a && okR(w.a / w.b) && [w.a, w.a / w.b].some(x => near(x, v))) return { kind: 'step', v: String(w.a), eq: done => `${E.g(fmt(w.a))}${E.op('/')}${E.g(w.b)}${EQOP}${E.a(fmt(w.a / w.b), done)}`, steps: [S(`Split ${Y1(fmt(w.a))} into ${SP('o', fmt(Q[0].a))} and ${SP('g', fmt(Q[1].a))}.`), ...Q.map((z, i) => S(`${fmt(z.a)} ÷ ${z.b} = ${SP(i ? 'g' : 'o', fmt(z.a / z.b))}.`, [], { v: String(z.a / z.b) })), D1(`${fmt(Q[0].a / w.b)} + ${fmt(Q[1].a / w.b)} = ${A1(fmt(w.a / w.b))}.<br>So ${fmt(w.a)} ÷ ${w.b} = ${A1(fmt(w.a / w.b))}.`, 'Divide each part. Then add the answers.', `The answer is ${B(fmt(w.a / w.b))}.`, { v: String(w.a / w.b), blue: 'all' })] }; }
    // several numbers, one at a time
    { let L = null, uw = ''; if ((m = t.match(/(?<![\d.=+] ?)((?:\d+ ?\+ ?){2,5}\d+)(?: =)?(?:\s*(?:_+|\?)?\s*$|(?= [A-Z]))/))) L = m[1].split('+').map(Number); else if ((m = t.match(/total of ((?:\d+, ?)+\d+,? and \d+)/i))) L = m[1].match(/\d+/g).map(Number); else if ((m = raw.match(/count the money: ((?:\d+ dh(?:, | and |\.? ))+)/i))) { L = m[1].match(/\d+/g).map(Number); uw = ' dirhams'; }
      if (L && L.length > 2 && L.length < 7) { const T = L.reduce((x, y) => x + y, 0); if ((near(T, v) || L.some(x => near(x, v))) && okR(T) && T < 1e5) { const same = L.every(x => x === L[0]), st = []; let s = L[0]; const ten = L.length === 3 && [[0, 1, 2], [0, 2, 1], [1, 2, 0]].find(([i, j]) => (L[i] + L[j]) % 10 === 0), O = ten && !same ? ten.map(i => L[i]) : L; s = O[0];
          st.push(S(`Start with ${Y1(s)}.${same ? `<br>Add ${s} again and again.` : ten && !same ? `<br>${O[0]} and ${O[1]} make tens.` : ''}`, [], { v: String(s) })); O.slice(1).forEach((x, i) => { const last = i === O.length - 2, a = s; s += x; if (!last) st.push(S(`${a} + ${SP(i % 2 ? 'g' : 'o', x)} = ${s}.`, [], { v: String(s) })); else st.push(D1(`${a} + ${SP(i % 2 ? 'g' : 'o', x)} = ${A1(s)}${uw}.${same ? `<br>${L.length} groups of ${x} is ${A1(s)}.` : ''}`, same ? 'Equal groups can be added one at a time.' : 'We can add in any order.', `The total is ${B(s)}.`, { v: String(s), blue: 'all' })); });
          if (st.length > 1) return { kind: 'step', v: String(O[0]), eq: done => `${L.map(x => E.g(x)).join('<span class="eq-op">+</span>')}${EQOP}${E.a(T, done)}`, steps: st }; } } }
    // two units: 7 cm 5 mm = ? mm; 64 mm = ? cm ? mm
    { const UT = { 'cm mm': 10, 'm cm': 100, 'kg g': 1000, 'L mL': 1000 }, full = { mm: 'millimeters', cm: 'centimeters', m: 'meters', g: 'grams', kg: 'kilograms', L: 'liters', mL: 'milliliters' };
      if ((m = raw.match(/(?<![\d.])(\d+) (cm|m|kg|L) (?:and )?(\d+) (mm|cm|g|mL) = ?_* ?(mm|cm|g|mL)/)) && m[4] === m[5] && UT[`${m[2]} ${m[4]}`]) { const k = UT[`${m[2]} ${m[4]}`], a = +m[1] * k, b = +m[3], r = a + b; if (okR(r) && [a, b, r, +m[1]].some(x => near(x, v))) return { kind: 'step', v: String(a), eq: done => `<span class="eq-g">${m[1]} ${m[2]} ${m[3]} ${m[4]}</span>${EQOP}${E.a(fmt(r), done)}<span class="eq-w">${m[4]}</span>`, steps: [S(`1 ${m[2]} is ${fmt(k)} ${m[4]}.`), S(`${m[1]} ${m[2]} is ${m[1]} × ${fmt(k)} = ${SP('o', fmt(a))} ${m[4]}.`, [], { v: String(a) }), D1(`Add the ${SP('g', b)} ${m[4]}: ${fmt(a)} + ${b} = ${A1(fmt(r))} ${m[4]}.`, `The ${full[m[2]]} are now ${full[m[4]]}.`, `It is ${B(fmt(r))} ${full[m[4]]}.`, { v: String(r), blue: 'all' })] }; }
      if ((m = raw.match(/(?<![\d.])(\d+) (mm|cm|g|mL) = ?_* ?(cm|m|kg|L) ?_* ?(?:and )?_* ?(mm|cm|g|mL)/)) && m[2] === m[4] && UT[`${m[3]} ${m[2]}`] && near(+m[1], v)) { const k = UT[`${m[3]} ${m[2]}`], a = Math.floor(v / k), b = v % k, pk = Math.round(Math.log10(k)), hp = topDown(v).filter(p => p >= pk); if (a && b) return { kind: 'step', v: N, eq: done => `<span class="eq-g">${N} ${m[2]}</span>${EQOP}${E.a(a, done)}<span class="eq-w">${m[3]}</span>${E.a(b, done)}<span class="eq-w">${m[2]}</span>`, steps: [S(`${fmt(k)} ${m[2]} is 1 ${m[3]}.`), S(`${N} is ${SP('o', fmt(a * k))} and ${SP('g', b)}.`, hp), D1(`${fmt(a * k)} ${m[2]} is ${A1(a)} ${m[3]}. ${b} ${m[2]} are left.<br>${N} ${m[2]} = ${A1(a)} ${m[3]} ${A1(b)} ${m[2]}.`, `Each group of ${fmt(k)} makes 1 ${full[m[3]].replace(/s$/, '')}.`, `${B(a)} ${full[m[3]]} and ${B(b)} ${full[m[2]]}.`, { lit: hp })] }; } }
    // digit cards: the greatest and the smallest number
    if (/cards?\b/i.test(t) && /greatest|smallest|largest/i.test(t) && (m = t.match(/cards? ((?:\d(?:, | and | or )?)+)/i))) { const D = m[1].match(/\d/g).map(Number), dp = /3 decimal places/.test(t) ? 3 : /2 decimal places/.test(t) ? 2 : /1 decimal place/.test(t) ? 1 : 0, mk = L => { const x = L.join(''); return dp ? x.slice(0, -dp) + '.' + x.slice(-dp) : x; }; let hi = D.slice().sort((a, b) => b - a), lo = D.slice().sort((a, b) => a - b); if (!dp && lo[0] === 0) { const i = lo.findIndex(x => x); lo = [lo[i], ...lo.filter((x, j) => j !== i)]; }
      const a = mk(hi), b = mk(lo), both = /greatest|largest/i.test(t) && /smallest/i.test(t), one0 = /smallest/i.test(t) ? b : a, up = one0 === a; if (D.length === new Set(D).size && D.length > 2 && D.length < 8 && (both ? okR(+a) && okR(+b) : okR(+one0)) && String(v).replace('.', '').length >= D.length - 1) { const pa = D.length - 1 - dp;
        const st = [S(`The ${INFO(pa)[5]}s place is worth the most.<br>Fill it first.`, [pa])]; if (both || up) st.push(S(`Greatest: put the biggest digit first: ${SP('o', hi[0])}.<br>Then go down: ${hi.slice(1).join(', ')}.`, [pa], { v: a })); if (both || !up) st.push(S(`Smallest: put the smallest digit first: ${SP('g', lo[0])}.<br>Then ${lo.slice(1).join(', ')}.${!dp && D.includes(0) ? ' 0 cannot go first.' : ''}`, [pa], { v: b }));
        const nt = x => dp ? x : fmt(+x); st.push(D1(both ? `The greatest is ${A1(nt(a))}.<br>The smallest is ${A1(nt(b))}.` : `The ${up ? 'greatest' : 'smallest'} is ${A1(nt(one0))}.`, 'The first place changes the number the most.', `Big digits first make a ${B('big')} number.`, { v: both ? a : one0 })); return { kind: 'step', v: both || up ? a : b, eq: null, steps: st }; } }
    // a known sum with one number a little more: 16,853 + 23,671 = 40,524, so 16,953 + 23,671
    { const A = [...t.matchAll(/(?<![\d.])(\d+(?:\.\d+)?) ([+×]) (\d+(?:\.\d+)?)(?: = (\d+(?:\.\d+)?))?(?!\.?\d)/g)].map(x => ({ a: +x[1], op: x[2], b: +x[3], r: x[4] == null ? null : +x[4] })), F = z => z.op === '+' ? z.a + z.b : z.a * z.b, f = A.find(z => z.r != null && near(F(z), z.r)), q = f && A.find(z => z.op === f.op && !(z.a === f.a && z.b === f.b) && (z.a === f.a || z.b === f.b) && okR(F(z)));
      if (q && (near(f.r, v) || near(F(q), v)) && /use|so\b|know/i.test(t) && mkRow(F(q))) { const df = F6(F(q) - f.r), dn = F6(q.a === f.a ? q.b - f.b : q.a - f.a), nw = q.a === f.a ? q.b : q.a, od = q.a === f.a ? f.b : f.a, kp = q.a === f.a ? f.a : f.b, up = df > 0, X = Math.abs(dn), Y = Math.abs(df); if (dn && (q.op === '+' ? /^[1-9]0*$/.test(String(X)) : X === 1)) return { kind: 'step', v: numTxt(f.r), eq: done => `${E.g(numTxt(q.a))}${E.op(q.op === '×' ? '*' : '+')}${E.g(numTxt(q.b))}${EQOP}${E.a(numTxt(F(q)), done)}`, steps: [S(`Use what we know:<br>${numTxt(f.a)} ${f.op} ${numTxt(f.b)} = ${Y1(numTxt(f.r))}.`), S(q.op === '+' ? `${numTxt(nw)} is ${SP('g', numTxt(X))} ${up ? 'more' : 'less'} than ${numTxt(od)}.<br>The other number is the same.` : `${numTxt(nw)} groups is 1 group ${up ? 'more' : 'less'} than ${numTxt(od)}.<br>1 group is ${SP('g', numTxt(kp))}.`, [], q.op === '+' ? {} : { v: numTxt(kp) }), D1(`${numTxt(f.r)} ${up ? '+' : '−'} ${numTxt(Y)} = ${A1(numTxt(F(q)))}.<br>So ${numTxt(q.a)} ${q.op} ${numTxt(q.b)} = ${A1(numTxt(F(q)))}.`, q.op === '+' ? `One number is ${numTxt(X)} ${up ? 'more' : 'less'}, so the total is too.` : `One ${up ? 'more' : 'less'} group changes the answer by 1 group.`, `The answer is ${B(numTxt(F(q)))}.`, { v: numTxt(F(q)), blue: 'all' })] }; } }
    // × 99 is × 100, take away one group
    if ((m = t.match(/(?<![\d.])(\d+) × (99|49|101)(?!\d)/)) && +m[1] < 1000 && okR(+m[1] * +m[2])) { const a = +m[1], b = +m[2], h = b === 49 ? 50 : 100, r = a * b, sg = b > h ? '+' : '−', cl = t.match(new RegExp(`${a} × ${b} = (\\d+) ([−+-]) (\\d+)`)); if ([a, a * h, r].some(x => near(x, v)) && (!/true.*false/i.test(t) || cl)) return { kind: 'step', v: String(a), eq: done => `${E.g(a)}${E.op('*')}${E.g(b)}${EQOP}${E.a(fmt(r), done)}`, steps: [S(`${b} is 1 ${sg === '−' ? 'less' : 'more'} than ${h}.<br>So use × ${h}.`), S(`${a} × ${h} = ${SP('o', fmt(a * h))}.`, [], { v: String(a * h) }), S(`That is 1 group too ${sg === '−' ? 'many' : 'few'}.<br>1 group is ${SP('g', a)}.`), D1(`${fmt(a * h)} ${sg} ${a} = ${A1(fmt(r))}.<br>So ${a} × ${b} = ${A1(fmt(r))}.${cl ? `<br>The claim is ${A1((cl[2] === '+' ? +cl[1] + +cl[3] : +cl[1] - +cl[3]) === r ? 'true' : 'false')}.` : ''}`, `${b} groups is ${h} groups ${sg === '−' ? 'take away' : 'and'} 1 group.`, `${a} times ${b} is ${B(fmt(r))}.`, { v: String(r), blue: 'all' })] }; }
    // which power of 10? 26 × ? = 2,600
    if ((m = t.match(/(?<![\d.])(\d+(?:\.\d+)?) ([×÷]) ?(?:_+|\?)? ?= (\d+(?:\.\d+)?)(?!\.?\d)/)) && near(+m[1], v) && !/exponent|pattern/i.test(t)) { const a = +m[1], c = +m[3], q = m[2] === '×' ? c / a : a / c, k = Math.round(Math.log10(q)); if (k > 0 && near(Math.pow(10, k), q) && okR(q)) return { kind: 'shift', v: N, eq: done => `${E.g(N)}${E.op(m[2] === '×' ? '*' : '/')}${E.a(fmt(q), done)}${EQOP}${E.g(numTxt(c))}`, steps: [S(`Start with ${Y1(N)}.`), S(`Now it is ${numTxt(c)}.<br>The digits are the same.`, [], { v: numTxt(c) }), S(`Every digit moved ${k} place${k > 1 ? 's' : ''} to the ${m[2] === '×' ? 'left' : 'right'}.`, [], { v: numTxt(c) }), D1(`${k} place${k > 1 ? 's' : ''} is ${m[2]} ${A1(fmt(q))}.<br>${N} ${m[2]} ${A1(fmt(q))} = ${numTxt(c)}.`, `Each place is ${m[2]} 10.`, `The missing number is ${B(fmt(q))}.`, { v: numTxt(c) })] }; }
    // the two 3s in 33
    if ((m = t.match(/(?:compare )?the two (\d)s in (\d+)/i)) && +m[2] === v) return placeMore0(Object.assign({}, P, { text: `Compare the value of each ${m[1]} in ${v}. 10 times`, ans: [] }), v);
    // Roman numerals: a claim, or two compared
    { const R = [...t.matchAll(/\b[IVXLCDM]{2,}\b/g)].map(x => x[0]), V = R.map(unRom), rd = (r, x) => `${r}: ${usedOf(x).map(p => val(x, p)).join(' + ')}${usedOf(x).length > 1 ? ` = ${numTxt(x)}` : ''}.`; if (/roman/i.test(t + String((window.LESSON || {}).title || '')) && R.length && V.every(x => x) && V.includes(v)) {
      const cl = [...t.matchAll(/\b([IVXLCDM]{2,}) = (\d+)/g)].map(x => [x[1], unRom(x[1]), +x[2]]); if (/true.*false/i.test(t) && cl.length && cl.length < 5) return { kind: 'roman', v: String(cl[0][1]), eq: null, steps: [...cl.map((x, i) => S(rd(SP(i % 2 ? 'g' : 'o', x[0]), x[1]), [], { v: String(x[1]) })), D1(cl.map(x => `${x[0]} = ${fmt(x[2])} is ${A1(x[1] === x[2] ? 'true' : 'false')}.`).join('<br>'), 'Read the biggest part first.', `Read the ${B('biggest')} part first.`)] };
      if (R.length === 2 && /<, ?>|[<>] or =/.test(t)) { const [a, b] = V, sg = a > b ? '>' : a < b ? '<' : '='; return { kind: 'roman', v: String(a), eq: done => `<span class="eq-g">${R[0]}</span>${E.a(sg, done)}<span class="eq-g">${R[1]}</span>`, steps: [S(rd(SP('o', R[0]), a), [], { v: String(a) }), S(rd(SP('g', R[1]), b), [], { v: String(b) }), D1(`${a} ${A1(esc(sg))} ${b}.<br>So ${R[0]} ${A1(esc(sg))} ${R[1]}.`, 'Change to numbers. Then compare.', `${a} is ${B(sg === '>' ? 'greater' : sg === '<' ? 'less' : 'the same')}.`)] }; } } }
    // two ways to partition; one part is missing
    if (/2 ways|two ways|^\W*(?:partition|break (?:it |them )?apart)/i.test(t) || /= [\d.]+ \+ *[\d.]* *\+? *(?:_+|\?)?/.test(t)) { const q0 = numTxt(v).replace(/,/g, ''), L = t.split(new RegExp(`(?<![\\d.])${q0.replace('.', '\\.')} = ?`)).slice(1).filter(x => /\+/.test(x)).map(x => { const K = (x.match(/^(?:(?:\d+(?:\.\d+)?|_+|\?)? ?\+ ?)+(?:\d+(?:\.\d+)?|_+|\?)?/) || [''])[0].split('+').map(y => y.trim()), h = K.findIndex(y => !/^\d/.test(y)), s = K.filter(y => /^\d/.test(y)).reduce((a, y) => a + +y, 0); return K.length > 1 && K.filter(y => !/^\d/.test(y)).length === 1 && s < v ? { K, h, s: F6(s), r: F6(v - s) } : null; }), U1 = t.match(new RegExp(`(?<![\\d.])${q0.replace('.', '\\.')} = ?_* ?(tenths|hundredths|thousandths)`)), u1 = U1 ? pOf(U1[1]) : null, uk = U1 && Math.round(v / Math.pow(10, u1)), u2 = U1 && near(F6(uk * Math.pow(10, u1)), v) && okR(uk) ? `<br>${N} = ${A1(uk)} ${U1[1]}.` : '';
      if (L.length && L.length < 3 && L.every(Boolean) && L.every(x => okR(x.r))) { const tx = (x, a) => x.K.map((y, i) => i === x.h ? (a ? A1(numTxt(x.r)) : '?') : numTxt(+y)).join(' + '); return { kind: 'parts', v: N, eq: null, steps: [S(`${Y1(N)} is ${andL(places(v))}.`, usedOf(v)), ...L.map((x, i) => S(`${N} = ${tx(x)}<br>We have ${SP(i ? 'g' : 'o', numTxt(x.s))}. Which part is missing?`, usedOf(x.r))), D1(L.map(x => `${N} = ${tx(x, 1)}.`).join('<br>') + u2, 'The parts make the whole number.', `The missing part is ${B(numTxt(L[0].r))}.`, { lit: usedOf(L[L.length - 1].r) })] }; } }
    return null;
  }

  // the chart draws one placeRead step: a row of digit cards (value, round, words, parts, shift ...) or counters (more and
  // less, 10 for 1)
  function drawPlace(K) {
    const cnts = K.kind === 'change' || K.kind === 'ten' || K.kind === 'count' || K.kind === 'join', vs = [K.v].concat(K.steps.map(d => d.v).filter(Boolean)), ks = [].concat(...vs.map(x => Object.keys(mkRow(x).d).map(Number)), ...K.steps.map(d => [].concat(d.lit || []))).filter(p => p <= 6 && p >= -3);
    const cols = range(Math.max(...ks, 0), Math.min(...ks, 0)), tagRow = K.kind === 'parts' || K.steps.some(d => d.tag); if (cols.length > 8) return null;
    let now = K.v;
    const steps = K.steps.map((d, i) => {
      const was = now, v = now = d.v || now, w = mkRow(v), all = Object.keys(w.d).map(Number), blue = d.blue === 'all' ? all : d.blue || [], lit = d.lit || [], last = i === K.steps.length - 1, tags = d.tag || (K.kind === 'parts' && last ? all.filter(p => w.d[p]).map(p => ({ p, t: numTxt(w.d[p] * Math.pow(10, p)) })) : null);
      return { say: d.say, hi: lit.map(p => `.pv-col[data-col="${p}"]`), run: S => {
        S.cols = cols.slice(); S.lit = lit.length === 1 && !cnts ? lit[0] : lit; S.blank = {}; S.mode = cnts ? 'counters' : 'rows'; S.tagRow = tagRow; S.out = []; S.win = []; S.tag = tags; S.n = {}; S.rev = {}; S.col = { c: {}, d: {}, k: {} };
        cols.forEach(p => { S.n[p] = cnts ? w.d[p] || 0 : 0; });
        if (cnts) {
          if (d.brk != null) { S.n[d.brk] -= 1; S.n[d.brk - 1] = 10; }
          const op = K.kind === 'ten' ? (last ? [d.brk - 1] : []) : d.hideNew ? cols.filter(p => mkRow(was).d[p] === w.d[p] && p <= topP(nv(v))) : d.open === 'all' ? cols.filter(p => p <= topP(nv(v))) : d.open || [];
          op.forEach(p => { S.rev['d' + p] = true; }); if (d.add || K.kind === 'count') K.steps.slice(0, i).forEach(x => (x.open === 'all' ? [] : x.open || []).forEach(p => { S.rev['d' + p] = true; }));
          cols.filter(p => p > Math.max(...vs.map(x => topP(nv(x))))).forEach(p => { S.blank[p] = true; });
        } else {
          const old = mkRow(was).d, ch = d.hideNew ? all.filter(p => old[p] !== w.d[p]) : [];
          S.rows = [{ d: Object.fromEntries(all.filter(p => !ch.includes(p)).map(p => [p, w.d[p]])), gap: ch }]; S.blue = blue.map(p => '0_' + p);
          if (d.as) { S.rows = [{ d: d.as.d, gap: d.as.gap || [] }]; S.blue = d.as.blue ? ['0_' + d.as.blue] : []; }
        }
      } };
    });
    return { eq: K.eq ? K.eq : () => '', steps, v: K.v };
  }
  /* what moved in a step (tk/motion.js, on the end picture): counters come in one at a time; 10 exchanged slide over from
     the next column; cards that changed drop in; the lit digit is ringed */
  /* a plan told as a list (27 Dec, tk/more/pvchart.js), carried in the set-up: _p: { cols: [highest, lowest place], tr: a row for the
     tags, eq: [[g | a | w | o, text]], st: [step], end: step with why and echo }. A step: { s: words with {y:} {o:} {g:} {a:} {b:},
     R: the rows [{ d: { place: digit }, gap: [empty places], l: words beside it }] or N: { place: counters } with sh: places whose digit
     shows, lit, blue: ['row_place'], tag: [{ p, t }], out, win: rows, rank: { row: n }, sl: places the digits slide } */
  function toldPlan(T) {
    const E = TK.EQ, tk = x => esc(x || '').replace(/\n/g, '<br>').replace(/\{([yogab]):([^}]*)\}/g, (_, c, t) => c === 'b' ? E.b(t) : SP(c, t)), cols = range(T.cols[0], T.cols[1]);
    const steps = T.st.concat(T.end).map(o => ({ say: tk(o.s) + (o === T.end ? E.end(tk(o.why), tk(o.echo)) : ''), hi: (o.lit || []).map(p => `.pv-col[data-col="${p}"]`), run: S => {
      S.cols = cols.slice(); S.mode = o.N ? 'counters' : 'rows'; S.n = {}; S.rev = {}; S.blank = {}; S.col = { c: {}, d: {}, k: {} }; cols.forEach(p => { S.n[p] = (o.N && o.N[p]) || 0; });
      if (o.N) (o.sh || cols).forEach(p => { S.rev['d' + p] = true; });
      S.rows = o.N ? [] : JSON.parse(JSON.stringify(o.R)); S.tagRow = !!T.tr; S.lit = o.lit && o.lit.length === 1 && !o.N ? o.lit[0] : o.lit || []; S.blue = o.blue || []; S.tag = o.tag || null; S.out = o.out || []; S.win = o.win || []; S.rank = o.rank || null; S.slide = o.sl || 0;
    }, anim: o.sl ? ctx => slideAnim(ctx) : null }));
    return { eq: done => T.eq ? T.eq.map(([c, x]) => c === 'a' ? E.a(x, done) : c === 'w' ? `<span class="eq-w">${esc(x)}</span>` : c === 'o' ? `<span class="eq-op">${esc(x)}</span>` : E.g(x)).join('') : '', steps };
  }
  function stepAnim(i) {
    return ctx => {
      const Mo = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'), st = ctx.stp; if (!Mo || !svg || !st) return null;
      const A = JSON.parse(st.base); for (let k = 0; k < i; k++) { const f = st.list[k].run; if (f) f(A); }
      const B = ctx.s, q = Mo.seq(svg), G = geo(B), $ = x => [...svg.querySelectorAll(x)];
      if (B.mode === 'counters') {
        if (A.mode !== 'counters') A.n = {};
        const ups = B.cols.map(p => [p, (B.n[p] || 0) - ((A.n || {})[p] || 0)]).filter(x => x[1]), gone = p => (ups.find(x => x[0] === p) || [0, 0])[1] < 0;
        ups.filter(x => x[1] > 0).forEach(([p, n]) => { const els = []; for (let k = B.n[p] - n; k < B.n[p]; k++) els.push(...$(`[data-ctr="${p}_${k}"]`));
          if (i && n >= 9 && gone(p + 1)) q.move(els, { dx: -G.cw, gap: 90, ms: 700 }); else if (i && n === 1 && gone(p - 1)) q.move(els, { dx: G.cw, ms: 900 }); else q.appear(els, { gap: Math.min(260, 1500 / els.length) }); });
        q.appear(B.cols.filter(p => ctx.shown('d' + p) && !(i && A.mode === 'counters' && A.rev && A.rev['d' + p])).map(p => $(`[data-dg="${p}"] text`)[0]), { gap: 220 });
        return q.play();
      }
      const key = (S, r, p) => { const w = S.mode === 'rows' && S.rows && S.rows[r]; return w ? w.d[p] : null; }, fresh = [], lit = [].concat(B.lit == null ? [] : B.lit);
      (B.rows || []).forEach((w, r) => Object.keys(w.d).sort((x, y) => y - x).forEach(p => { if (!i || key(A, r, p) !== w.d[p]) fresh.push(...$(`[data-rc="${r}_${p}"]`)); }));
      if (fresh.length) q.appear(fresh, { gap: Math.min(220, 1400 / fresh.length) });
      if (lit.length) q.ring((B.rows || []).flatMap((w, r) => lit.flatMap(p => $(`[data-rc="${r}_${p}"] rect`))), { gap: 550, pad: 3, sw: 6 });
      if (B.tag) q.appear($('.pv-tag'), { gap: 260 });
      const newB = (B.blue || []).filter(x => !(A.blue || []).includes(x)).flatMap(x => $(`[data-rc="${x}"] rect`)); if (newB.length && !lit.length) q.draw(newB, { gap: 200 });
      return q.play();
    };
  }

  /* + and − (M18, the Part A demo look): a + b or a − b in counters, the problem's own numbers (whole numbers). Round 2:
     the sum may also come from the words ("A is 2,000,000. B is 5,500,000. ... B − A =") or a column sum's own cards. */
  function pmOf(S0, P) {
    const t = String(P.text || ''), ex = P.ex, v = milli({ cols: S0.cols, n: S0.n || {} }) / 1000;
    if (ex && (ex.op === '+' || ex.op === '-') && ex.miss !== 'b' && ex.b != null && ex.a != null) {
      const r = ex.op === '+' ? ex.a + ex.b : ex.a - ex.b;
      // a sum read from the problem's worked lines ("4 − 1 = 3" under a column subtraction) is not the problem's sum
      if ([ex.a, ex.b, r].some(x => near(x, v)) || (t.match(/=/g) || []).length <= 1) return { a: ex.a, op: ex.op, b: ex.b };
    }
    // "Work out 201 − 37. There are no tens!", "35 + 24 = 59. Use it. 350 + 240 =": the sum that starts from the set-up's number, or whose total it is
    const tx = probWords(P), an = (P.ans || []).filter(Number.isFinite), SM = [...tx.matchAll(new RegExp(`(?<![\\d.,])(?<![+×÷−–-]\\s?)${NUM}\\s*([+−–-])\\s*${NUM}(?!\\s*[+×÷−–/-]|\\d|/)`, 'g'))].map(x => ({ a: nv(x[1]), op: x[2] === '+' ? '+' : '-', b: nv(x[3]) })).filter(z => { const r = z.op === '+' ? z.a + z.b : z.a - z.b; return r >= 0 && (near(z.a, v) || near(z.b, v) || near(r, v)) && (an.length ? an.some(x => near(x, r)) : true); });
    const uq = SM.filter((z, i) => SM.findIndex(y => near(y.a, z.a) && near(y.b, z.b) && y.op === z.op) === i);
    if (uq.length === 1 && !otherJob(tx.replace(/exchange/gi, ''))) return uq[0];
    const L = {}; t.replace(/\b([A-Z]) is (\d[\d,]*)(?![\d,]*\.\d)/g, (m, k, x) => { L[k] = +x.replace(/,/g, ''); return m; });
    const m = t.match(/\b([A-Z])\s*([+−\-–])\s*([A-Z])\s*=/);
    if (m && L[m[1]] != null && L[m[3]] != null) return { a: L[m[1]], op: m[2] === '+' ? '+' : '-', b: L[m[3]] };
    if (/\bcolumn (addition|subtraction|method)\b|\bH?TO\d/i.test(t) && Number.isInteger(v) && v > 0) {
      const s = String(v), m2 = t.match(/(\d{2,})\s*([+−\-])/);
      if (m2 && m2[1].length > s.length && m2[1].startsWith(s) && m2[1].length - s.length <= s.length) return { a: v, op: m2[2] === '+' ? '+' : '-', b: +m2[1].slice(s.length) };
    }
    return null;
  }
  // "Find 2/100 + 6/10": tenths and hundredths as counters
  function fracOf(P) {
    const m = [...probWords(P).matchAll(/(\d+)\/(10|100)\s*([+−-])\s*(\d+)\/(10|100)(?!\d)/g)][0]; if (!m) return null;
    const z = { a: m[1] / m[2], b: m[4] / m[5], op: m[3] === '+' ? '+' : '-', fr: [[+m[1], +m[2]], [+m[4], +m[5]]] };
    return z.a < 1 && z.b < 1 ? z : null;
  }
  // "7 tens + 6 tens = ? tens"
  function unitOf(P) {
    const m = probWords(P).match(new RegExp(`(?<![\\d.])(\\d{1,2}) ${PW}\\s*([+−-])\\s*(\\d{1,2}) ${PW}\\s*=\\s*(?:_+|\\?)?\\s*${PW}`, 'i')); if (!m) return null;
    const p = pOf(m[2]), f = Math.pow(10, p); if (pOf(m[5]) !== p || pOf(m[6]) !== p) return null;
    return { a: +(m[1] * f).toFixed(3), op: m[3] === '+' ? '+' : '-', b: +(m[4] * f).toFixed(3), unit: p };
  }
  // the missing part of a sum ("0.236 + ? = 1"): the whole take away the part we know
  function missOf(P) {
    const x = P.ex, y = P.exA, t = probWords(P); if ((t.match(/=/g) || []).length > 1) return null;
    if (x && x.miss === 'b' && x.r != null && x.a != null && /^[+-]$/.test(x.op)) return x.op === '+' ? { a: x.r, op: '-', b: x.a, miss: [x.a, '+', null, x.r] } : { a: x.a, op: '-', b: x.r, miss: [x.a, '-', null, x.r] };
    if (!x) { const k = t.match(new RegExp(`(?:^|find the missing number\\.\\s*)${NUM}\\s*=\\s*${NUM}\\s*\\+\\s*(?:_+|\\?)?\\s*$`, 'i')); if (k && nv(k[1]) > nv(k[2]) && !topDown(nv(k[1])).some(p => near(dAt(nv(k[1]), p) * Math.pow(10, p), nv(k[2])))) return { a: nv(k[1]), op: '-', b: nv(k[2]), miss: [nv(k[2]), '+', null, nv(k[1])] }; }
    if (!x && y && y.r != null && y.b != null && /^[+-]$/.test(y.op)) return y.op === '+' ? { a: y.r, op: '-', b: y.b, miss: [null, '+', y.b, y.r] } : { a: y.r, op: '+', b: y.b, miss: [null, '-', y.b, y.r] };
    return null;
  }
  function sumFor(S0, P) {
    const n0 = milli({ cols: S0.cols, n: S0.n || {} }) / 1000, mz = missOf(P);
    return fracOf(P) || unitOf(P) || (mz && [mz.a, mz.b, mz.op === '+' ? mz.a + mz.b : mz.a - mz.b].some(x => near(x, n0)) ? mz : null) || pmOf(S0, P);
  }
  // for the blocks and the cards: a number as the chart holds it, the sum of the problem, its last words and equation, the
  // plan that compares 2 numbers
  const chartOf = v => { const w = mkRow(v); if (!w) return null; const ks = Object.keys(w.d).map(Number), cols = range(Math.max(0, ...ks), Math.min(0, ...ks)), n = {}; cols.forEach(p => { n[p] = w.d[p] || 0; }); return { cols, n, mode: 'counters', rev: {} }; };
  const sumIn = (v, P) => { const c = chartOf(v); return c ? sumFor(c, P) : null; };
  const sumWords = (P, z) => pmPlan(chartOf(z.a), P, z);
  const cmpTwo = (L, P) => cmpPlan({ rows: L.map(mkRow) }, P);
  function pmPlan(S0, P, ex) {
    const { a, b } = ex, r = (ex.op === '+' ? E3(a) + E3(b) : E3(a) - E3(b)) / 1000;
    if (![a, b, r].every(v => v >= 0 && v < 1e7 && Math.abs(v * 1000 - Math.round(v * 1000)) < 1e-6) || !b) return null;
    const ans = (P.ans || []).filter(Number.isFinite); if (ans.length && !ans.some(x => near(x, r)) && !((ex.fr || ex.unit != null) && ans.some(x => near(x, r * 100) || near(x, r * 10)))) return null;
    const lowOf = v => Math.min(0, ...Object.keys(mkRow(v).d).map(Number)), low = Math.min(lowOf(a), lowOf(b), lowOf(r));
    const hi = Math.max(topP(a), topP(r), topP(b)), cols = range(Math.max(hi, ...S0.cols), Math.min(low, ...S0.cols)); if (cols.length > 8) return null;
    const dig = (v, q) => dAt(v, q), E = TK.EQ, tx = numTxt, places = range(hi, low), ups = places.slice().reverse();
    const nm = (q, k) => nmN(q, k), list = v => places.filter(q => dig(v, q)).map(q => `${dig(v, q)} ${nm(q, dig(v, q))}`);
    const ways = v => { const L = list(v); return L.length ? L.join(', ') : '0'; };
    const setN = (S, v) => { S.cols = cols.slice(); S.mode = 'counters'; S.n = {}; cols.forEach(q => { S.n[q] = dig(v, q); }); S.rev = {}; };
    const U = ex.unit, un = x => { const k = Math.round(x / Math.pow(10, U)); return `${k} ${nmN(U, k)}`; }, F = U != null ? [un(a), un(b)] : ex.fr && ex.fr.map(([n, d]) => `${n}/${d}`), At = F ? F[0] : tx(a), Bt = F ? F[1] : tx(b), H = F && Math.round(U != null ? r / Math.pow(10, U) : r * 100), Rt = U != null ? un(r) : F ? `${H}/100` : tx(r), pl = ex.op === '+';
    const fr = x => F ? String(x).replace(/(\d+)\/(\d+)/g, '<span class="fr"><span>$1</span><span>$2</span></span>') : x;
    const lead = ex.miss ? (pl ? 'Undo the take away: add the 2 parts.<br>' : 'Whole take away the part we know.<br>') : '';
    const steps = [{ say: `${lead}Make ${SP('y', fr(At))}: ${ways(a)}.`, run: S => setN(S, a) }];
    const n = {}; cols.forEach(q => { n[q] = dig(a, q); });
    const ex1 = [];          // the exchanges, the smallest place first
    if (pl) {
      steps.push({ say: `Put in ${SP('y', fr(Bt))}: ${ways(b)}.`, run: S => { places.forEach(q => { S.n[q] += dig(b, q); }); } });
      places.forEach(q => { n[q] += dig(b, q); });
      ups.forEach(q => { if (q < hi && n[q] >= 10) { n[q] -= 10; n[q + 1] += 1; ex1.push(q); } });
      ex1.forEach((q, i) => steps.push({ say: `${i ? 'Now ' : ''}10 ${nm(q, 10)} make 1 ${nm(q + 1, 1)}.<br>Exchange 10 for 1.`, run: S => { S.n[q] -= 10; S.n[q + 1] += 1; } }));
    } else {
      // break first, then take away (column by column, the smallest place first)
      const br = []; let why = '';
      for (const q of ups) { const want = dig(b, q); if (n[q] >= want) continue;
        if (!why) why = `${n[q] ? `Only ${n[q]}` : 'No'} ${nm(q, n[q])}: not enough to take away ${want}.`;
        let k = q + 1; while (k <= hi && !n[k]) k++; if (k > hi) return null;
        for (let j = k; j > q; j--) { n[j] -= 1; n[j - 1] += 10; br.push(j); } }
      br.forEach((j, i) => steps.push({ say: `${i ? 'Next: b' : why + '<br>B'}reak 1 ${nm(j, 1)} into 10 ${nm(j - 1, 10)}.`, run: S => { S.n[j] -= 1; S.n[j - 1] += 10; } }));
      steps.push({ say: `Take away ${SP('o', fr(Bt))}: ${ways(b)}.`, run: S => { places.forEach(q => { S.n[q] -= dig(b, q); }); } });
    }
    if (cols.some(q => n[q] > MAX)) return null;
    const B = E.b, sum = `${fr(At)} ${pl ? '+' : '−'} ${fr(Bt)} = ${ex.miss ? fr(Rt) : SP('a', fr(Rt))}`, M = ex.miss, mt = M && M.map((x, i) => i === 1 ? (x === '+' ? '+' : '−') : x == null ? SP('a', Rt) : tx(x));
    const end = E.end((!F && E.placeWhy(ex.op, [At, Bt])) || (pl ? `Check: ${fr(Rt)} − ${fr(Bt)} = ${fr(At)}.` : `Check: ${fr(Rt)} + ${fr(Bt)} = ${fr(At)}.`),
      U != null ? `${At} ${pl ? 'and' : 'take away'} ${Bt} is ${B(Rt)}.` : F ? `${ways(r)} is ${B(H + ' hundredths')}.` : pl ? `${At} plus ${Bt} is ${B(Rt)}.` : `${At} take away ${Bt} is ${B(Rt)}.`);
    steps.push({ say: `Read the chart: ${ways(r)}.<br>${U != null ? `That is ${un(r)}. ` : F ? `That is ${H} hundredths. ` : ''}${M ? `So ${mt[0]} ${mt[1]} ${mt[2]} = ${mt[3]}` : `So ${sum}`}.${end}`, run: S => { S.n = {}; cols.forEach(q => { S.n[q] = dig(r, q); }); S.rev.n = true; S.blank = {}; cols.forEach(q => { if (q > Math.max(0, topP(r))) S.blank[q] = true; else S.rev['d' + q] = true; }); } });
    if (steps.length < 2 || steps.length > 12) return null;
    const g = x => F ? `<span class="eq-g">${fr(x)}</span>` : E.g(x), eqM = M && (done => `${M[0] == null ? E.a(Rt, done) : E.g(tx(M[0]))}${E.op(M[1])}${M[2] == null ? E.a(Rt, done) : E.g(tx(M[2]))}${EQOP}${E.g(tx(M[3]))}`);
    const eqU = U != null && (done => `${E.g(Math.round(a / Math.pow(10, U)))}<span class="eq-w">${plural(U)}</span>${E.op(ex.op)}${E.g(Math.round(b / Math.pow(10, U)))}<span class="eq-w">${plural(U)}</span>${EQOP}${E.a(String(H), done)}<span class="eq-w">${plural(U)}</span>`);
    return { eq: eqM || eqU || (done => `${g(At)}${E.op(ex.op)}${g(Bt)}${EQOP}${F && done ? `<span class="eq-a">${fr(Rt)}</span>` : E.a(Rt, done)}`), steps, pm: 1 };
  }
  /* ---- equal groups with place value (22 Dec): a ÷ b shared the biggest place first (what is left is exchanged, 1 for 10),
     and a × b as b equal rows put together (10 exchanged for 1). One picture for three tools, each with its own pieces:
     counters on a chart (this tool), base-ten blocks (base10.js), sticks and bundles of 10 (bundles.js). The step's picture
     is s.pm (never on the Try it mat); a piece keeps its name (id) from step to step, so it glides from where it was. */
  // "Find 84 ÷ 4", "84 ÷ 4 =", a story whose work is 84 ÷ 4 = 21: { a, b, q, r, op: '/' }; the set-up's number is a, the
  // answer or a part of a. The same for 4.86 × 4. null when the words ask something else
  function shareOf(P, v) {
    const t = probWords(P).replace(/(\d),(?=\d{3})/g, '$1'), w = String(P.work || '').replace(/(\d),(?=\d{3})/g, '$1'), an = (P.ans || []).filter(Number.isFinite);
    if (/true or false|\btrue\b.*\bfalse\b|which (?:one|calculation|number|division)|estimate|remainder is|<|>|◯|mistake|compare|percent|%|\/\d|match|write (?:the|a) (?:division|multiplication) (?:sentence|fact)/i.test(t)) return null;
    if (/÷ \d,? then .*who is right|who is right.*÷ \d,? then|which digits|has no remainder|by dividing by \d+,? then/i.test(t)) return null; // these ask about the way, not for a quotient
    // a fact is given for another sum (36 ÷ 4 = 9, so 360 ÷ 4 = ?): that is the related facts plan, not this one
    if (!P.again && [...t.matchAll(/(?<![\d.])(\d+(?:\.\d+)?) ?([×÷]) ?(\d+(?:\.\d+)?) = (\d+(?:\.\d+)?)(?!\.?\d| ?[×÷+−])/g)].some(m => near(m[2] === '÷' ? m[1] / m[3] : m[1] * m[3], +m[4])) && (t.match(/\d ?[×÷] ?\d/g) || []).length > 1) return null;
    const tidy = [], add = (a, b, op, why) => { a = nv(a); b = nv(b); if (a > 0 && b > 0) tidy.push({ a, b, op, why }); };
    const NM = '(\\d+(?:\\.\\d+)?)', okA = `(?<![\\d.,×÷+−-]\\s?)`;
    [...t.matchAll(new RegExp(`(?:find|work out|calculate|solve|complete|divide|to do|cannot do)[:.]?\\s+${NM}\\s*([÷×])\\s*(\\d+)(?!\\d|\\.\\d)(?!\\s*[×÷+−-]\\s*\\d)`, 'gi'))].forEach(m => add(m[1], m[3], m[2], 2));
    [...t.matchAll(new RegExp(`${okA}${NM}\\s*([÷×])\\s*(\\d+)(?!\\d|\\.\\d)\\s*=`, 'g'))].forEach(m => add(m[1], m[3], m[2], 1));
    const wl = [...w.matchAll(new RegExp(`${okA}${NM}\\s*([÷×])\\s*(\\d+)\\s*=\\s*${NM}`, 'g'))]; if (wl.length) { const m = wl[wl.length - 1], inT = x => new RegExp(`(?<!\\d)${String(x).replace('.', '\\.')}(?!\\d)`).test(t); if (inT(m[1]) && (inT(m[3]) || /half|twice|double/i.test(t))) add(m[1], m[3], m[2], wl.length === 1 ? 2 : 1); }
    if (P.ex && (P.ex.op === '/' || P.ex.op === '*') && P.ex.miss !== 'b' && P.ex.a != null && P.ex.b != null) add(P.ex.a, P.ex.b, P.ex.op === '/' ? '÷' : '×', 1);
    { const hv = t.match(/^\W*(\d+) ÷ (\d)\. (?:halve|split)/i); if (hv) { tidy.length = 0; add(hv[1], hv[2], '÷', 2); } } // "468 ÷ 4. Halve, then halve again.": 468 ÷ 4 is the question
    let L = tidy.filter((z, i) => tidy.findIndex(y => y.a === z.a && y.b === z.b && y.op === z.op) === i); if (!L.length) return null;
    const res = z => z.op === '÷' ? Math.floor(E3(z.a) / z.b + 1e-9) / 1000 : +(z.a * z.b).toFixed(3);
    // parts of one problem (600 ÷ 6, 36 ÷ 6, 636 ÷ 6): the whole one
    if (L.length > 1) { const s2 = L.filter(z => tidy.some(y => y.a === z.a && y.b === z.b && y.why === 2)), big = L.slice().sort((x, y) => y.a - x.a)[0], rest = L.filter(z => z !== big);
      if (s2.length === 1 && rest.every(z => z.b === s2[0].b)) L = s2; else if (rest.every(z => z.b === big.b && z.op === big.op) && near(rest.reduce((x, z) => x + z.a, 0), big.a)) L = [big]; else return null; }
    const z = L[0]; if (!Number.isInteger(z.b) || z.b < 2 || z.b > 9) return null;
    const whole = Number.isInteger(z.a); let q, r = 0;
    if (z.op === '÷') { q = whole ? Math.floor(z.a / z.b) : +(z.a / z.b).toFixed(3); r = whole ? z.a - q * z.b : 0;
      if (whole && r && an.length && !an.some(x => near(x, r)) && near(z.a / z.b, +(z.a / z.b).toFixed(3)) && an.some(x => near(x, z.a / z.b))) { q = z.a / z.b; r = 0; }
      if (!near(q * z.b + r, z.a)) return null; } else q = res(z);
    if (an.length && !an.some(x => near(x, q))) return null;
    if (!mkRow(z.a) || !mkRow(q) || q <= 0) return null;
    const parts = topDown(z.a).map(p => dAt(z.a, p) * Math.pow(10, p));
    if (v != null && ![z.a, q].concat(parts, tidy.map(y => y.a)).some(x => near(x, v)) && !(z.op === '×' && near(v, z.b))) return null;
    return { a: z.a, b: z.b, q, r, op: z.op === '÷' ? '/' : '*' };
  }
  // the same, but only when no other plan reads the problem (round, value, × ÷ 10, + and −)
  const groupsFor = (P, v) => !P || placeRead(P, v) || shiftOf(P) || valueOf(probWords(P)) || sumIn(v, P) ? null : shareOf(P, v);
  // the plan: { eq, steps }, st: counters | blocks | sticks. lim: the most pieces of one kind on the picture
  function sharePlan(z, st, lim, word) {
    const { a, b, q, r } = z, E = EE(), B = E.b, div = z.op === '/', G = word || (st === 'counters' ? 'row' : 'group');
    const lowOf = v => Math.min(0, ...Object.keys(mkRow(v).d).map(Number)), lo = Math.min(lowOf(a), lowOf(q)), hi = Math.max(topP(a), topP(q)), ps = range(hi, lo);
    if (ps.length > (st === 'counters' ? 5 : st === 'sticks' ? 2 : 3)) return null;
    let id = 0; const it = [], sc = [], S1 = (say, lit, x) => { sc.push(Object.assign({ say, lit: lit || [], it: it.map(o => Object.assign({}, o)) }, x || {})); };
    const pool = p => it.filter(o => o.p === p && o.g < 0), n = (p, k) => `${k} ${nmN(p, k)}`, mk = (p, g, f) => { const o = { id: id++, p, g }; if (f != null) o.f = f; it.push(o); return o; }, drop = o => it.splice(it.indexOf(o), 1);
    const val = v => topDown(v).filter(p => dAt(v, p)).map(p => n(p, dAt(v, p))), join = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
    if (div) {
      ps.forEach(p => { for (let k = 0; k < dAt(a, p); k++) mk(p, -1); });
      S1(`Make ${Y1(numTxt(a))}: ${join(val(a))}.<br>Share into ${Y1(b)} equal ${G}s.`, [], { left: a });
      const many = ps.filter(p => p > lo && it.length).length; let lead = '', left = a; void many;
      for (const p of ps) {
        const P0 = pool(p), k = P0.length; if (!k) continue;
        const each = Math.floor(k / b), rest = k - each * b;
        if (each) {
          for (let i = 0; i < each * b; i++) P0[i].g = i % b; left = +(left - each * b * Math.pow(10, p)).toFixed(3);
          S1(`${lead}Share the ${plural(p)}: ${SP('g', n(p, each))} in each ${G}.${rest && p > lo ? `<br>${n(p, rest)} left.` : rest ? `<br>${rest} left over.` : ''}`, [p], { left }); lead = '';
        }
        if (rest && p > lo) {
          const X = P0.slice(each * b); X.forEach(o => { drop(o); for (let j = 0; j < 10; j++) mk(p - 1, -1, o.id); });
          const now = pool(p - 1).length; if (now > lim) return null;
          S1(`${each ? '' : `${n(p, k)}: not enough for ${b} ${G}s.<br>`}Exchange ${n(p, rest)} for ${rest * 10} ${plural(p - 1)}.<br>Now there are ${n(p - 1, now)}.`, [p - 1], { left });
        }
      }
      if (near(q, 0)) return null;
      const f = `${numTxt(a)} ÷ ${b} = ${A1(numTxt(q))}${r ? ` r ${A1(r)}` : ''}`;
      S1(`Each ${G} has ${join(val(q))}.<br>So ${f}.` + E.end(`Check: ${b} × ${numTxt(q)}${r ? ` + ${r}` : ''} = ${numTxt(a)}.`, `${numTxt(a)} shared by ${b} is ${B(numTxt(q))}${r ? `, ${B(r)} left` : ''}.`), [], { left: r, ans: numTxt(q), rem: r });
      // very long shares only: an exchange and the sharing after it are one step
      for (let i = 1; sc.length > 14 && i < sc.length - 1; i++) if (/^Exchange|not enough/.test(sc[i].say) && /^Share/.test(sc[i + 1].say)) { sc[i + 1].say = sc[i].say.replace(/<br>Now there are[^.]*\./, '') + '<br>' + sc[i + 1].say.replace(/<br>.*$/, ''); sc.splice(i, 1); }
    } else {
      for (let g = 0; g < b; g++) ps.forEach(p => { for (let k = 0; k < dAt(a, p); k++) mk(p, g); });
      S1(`Make ${Y1(b)} ${G}s of ${Y1(numTxt(a))}.<br>${join(val(a))} in each ${G}.`, []);
      it.forEach(o => { o.g = -1; }); if (ps.some(p => pool(p).length > lim)) return null;
      const all = () => ps.filter(p => pool(p).length).map(p => n(p, pool(p).length));
      S1(`Put them all together:<br>${join(all())}.`, []);
      ps.slice().reverse().forEach(p => { const k = Math.floor(pool(p).length / 10); if (!k) return; if (p === hi) return;
        for (let j = 0; j < k; j++) { const X = pool(p).slice(0, 10); X.forEach(drop); mk(p + 1, -1, X[0].id); }
        S1(`Exchange ${n(p, k * 10)} for ${n(p + 1, k)}.<br>Now: ${join(all())}.`, [p + 1]); });
      if (pool(hi).length > 9) return null;
      const why = Number.isInteger(a) ? `${b} × ${numTxt(a)} is ${b} equal ${G}s of ${numTxt(a)}.` : `10 ${plural(lo)} make 1 ${INFO(lo + 1)[5]}.`;
      S1(`${join(val(q))} is ${A1(numTxt(q))}.<br>${numTxt(a)} × ${b} = ${A1(numTxt(q))}.` + E.end(why, `${numTxt(a)} times ${b} is ${B(numTxt(q))}.`), [], { ans: numTxt(q) });
    }
    if (sc.length < 3 || sc.length > 7) return null;
    const mp = {}, mg = {}; sc.forEach(s => ps.forEach(p => { mp[p] = Math.max(mp[p] || 0, s.it.filter(o => o.p === p && o.g < 0).length); for (let g = 0; g < b; g++) mg[p] = Math.max(mg[p] || 0, s.it.filter(o => o.p === p && o.g === g).length); }));
    const base = { st, div, b, ps, mp, mg, off: lo < 0 ? 2 : 0 };
    return { eq: done => `${E.g(numTxt(a))}${E.op(div ? '/' : '*')}${E.g(b)}${EQOP}${E.a(numTxt(q), done)}${r ? `<span class="eq-w">r</span>${E.a(r, done)}` : ''}`,
      steps: sc.map((s, i) => ({ say: s.say, hi: [], run: S => { S.pm = Object.assign({}, base, { i, it: s.it, lit: s.lit, left: s.left, ans: s.ans, rem: s.rem }); }, anim: shareAnim(i) })) };
  }
  // where every piece goes, in a picture as wide and tall as the room: { W, H, at: { id: [x, y] }, piece, zones ... }
  function shareLay(m, rm) {
    const W = 1000, H = Math.round(Math.max(460, Math.min(1000, 1000 * ((rm && rm.h > 40 ? rm.h : 600) / (rm && rm.w > 40 ? rm.w : 1000))))), at = {}, by = (p, g) => m.it.filter(o => o.p === p && o.g === g);
    if (m.st === 'counters') {
      const HD = 74, gut = 128, cw = (W - gut - 8) / m.ps.length, top = HD + 12, body = H - top - 8;
      let best = null;
      for (let r = 30; r >= 7 && !best; r -= 0.5) { const pt = 2 * r + 5, per = Math.floor((cw - 16) / pt); if (per < 1) continue;
        const rows = k => Math.max(1, Math.ceil(k / per)), gh = Math.max(...m.ps.map(p => rows(m.mg[p]))) * pt + 9, ph = Math.max(...m.ps.map(p => rows(m.mp[p]))) * pt + 14; if (gh * m.b + ph + 14 <= body) best = { r, pt, per, gh, ph }; }
      if (!best) return null;
      const { r, pt, per, ph } = best, gh = Math.min((body - ph - 14) / m.b, best.gh * 1.6), py = m.div ? top : top + gh * m.b + 14, gy = m.div ? top + ph + 14 : top, X = p => 4 + m.ps.indexOf(p) * cw;
      const put = (L, p, y0, h) => { const rows = Math.max(1, Math.ceil(L.length / per)), n0 = Math.ceil(L.length / rows); L.forEach((o, i) => { at[o.id] = [X(p) + cw / 2 + ((i % n0) - (n0 - 1) / 2) * pt, y0 + h / 2 + (Math.floor(i / n0) - (rows - 1) / 2) * pt]; }); };
      m.ps.forEach(p => { put(by(p, -1), p, py, ph); for (let g = 0; g < m.b; g++) put(by(p, g), p, gy + g * gh, gh); });
      return { W, H: gy + gh * m.b + (m.div ? 8 : ph + 22), at, r, cw, X, HD, top, py, ph, gy, gh, gut };
    }
    // blocks and sticks: the pool in one box, the groups in boxes under it (over it for ×)
    const K = m.st === 'sticks', sz = p => K ? (p ? [3.4, 10] : [0.62, 10]) : [[1, 1], [1, 10], [10, 10]][p + m.off], pit = p => K ? (p ? 4 : 1.05) : [1.22, 1.5, 2.3][p + m.off], col = p => !K && p + m.off === 0 ? 5 : 1;
    const wd = (p, k) => k ? (Math.ceil(k / col(p)) - 1) * pit(p) + sz(p)[0] : 0, tot = M => { const L = m.ps.map(p => wd(p, M[p])).filter(Boolean); return L.reduce((x, y) => x + y, 0) + Math.max(0, L.length - 1) * 1.6; };
    const hh = M => Math.max(...m.ps.filter(p => M[p]).map(p => col(p) > 1 ? 5 * 1.22 : sz(p)[1]), 1), pad = 1.1, LB = 42;
    const pw = tot(m.mp) + 2 * pad, gw = Math.max(tot(m.mg) + 2 * pad, 3), ph = hh(m.mp) + 2 * pad, gh = hh(m.mg) + 2 * pad;
    let best = null; [1, 2, 3].forEach(R => { const C = Math.ceil(m.b / R), gap = 18, u = Math.min((W - 130) / pw, (W - 8 - (C - 1) * gap) / C / gw, (H - 16 - R * (LB + 14)) / (ph + R * gh), 34); if (u > 0 && (!best || u > best.u * 1.05)) best = { R, C, u, gap }; });
    if (!best) return null;
    const { R, C, u, gap } = best, PH = ph * u, GH = gh * u, gwU = Math.min((W - 8 - (C - 1) * gap) / C, gw * u * 1.5), py = m.div ? 6 : 6 + R * (GH + LB + 14), gy = m.div ? 6 + PH + 14 : 6;
    const box = g => { const c = g % C, w = Math.floor(g / C), inR = Math.min(C, m.b - w * C), x0 = (W - inR * gwU - (inR - 1) * gap) / 2; return [x0 + c * (gwU + gap), gy + w * (GH + LB + 14) + LB, gwU, GH]; };
    const put = (g, M, bx) => { const L = m.ps.filter(p => M[p]), ww = tot(M) * u; let x = bx[0] + (bx[2] - ww) / 2; const yb = bx[1] + bx[3] - pad * u;
      L.forEach(p => { by(p, g).forEach((o, i) => { const c = Math.floor(i / col(p)), k = i % col(p); at[o.id] = [x + c * pit(p) * u, yb - sz(p)[1] * u - k * 1.22 * u]; }); x += (wd(p, M[p]) + 1.6) * u; }); };
    const pb = [122, py, W - 126, PH]; put(-1, m.mp, pb); for (let g = 0; g < m.b; g++) put(g, m.mg, box(g));
    return { W, H: (m.div ? gy + R * (GH + LB + 14) : py + PH) + 4, at, u, box, pb, sz, LB, py };
  }
  const SH_O = '#e07a1f', SH_G = '#1e8a4c';
  function shareSVG(m, rm, piece) {
    const L = shareLay(m, rm); if (!L) return null; const tx = (x, y, t, fs, c, o) => `<text x="${x}" y="${y}" font-size="${fs}" font-weight="800" text-anchor="middle" dominant-baseline="middle" ${c ? `style="fill:${c}"` : 'class="t-ink"'}${o || ''}>${t}</text>`;
    let g = ''; const last = m.ans != null, left = m.left;
    if (m.st === 'counters') {
      m.ps.forEach(p => { const [, sh, name, , col] = INFO(p), x = L.X(p); g += `<g class="pv-head"><rect class="pv-hbg" x="${x + 3}" y="2" width="${L.cw - 6}" height="${L.HD}" rx="14" style="fill:${col}"/>${tx(x + L.cw / 2, 28, sh, 32)}<text x="${x + L.cw / 2}" y="60" font-size="${Math.min(19, (L.cw - 12) / (name.length * 0.52))}" text-anchor="middle" dominant-baseline="middle" class="t-muted">${name}</text></g>`; });
      const w = L.W - L.gut - 6, zone = (y, h, fill, st) => `<rect x="4" y="${y + 3}" width="${w}" height="${h - 6}" rx="14" style="${fill}" ${st || ''}/>`;
      g += zone(L.py, L.ph, 'fill:#fff3e6;stroke:' + SH_O, 'stroke-width="3" stroke-dasharray="10 8"');
      for (let k = 0; k < m.b; k++) { const hot = m.div && last && !k; g += `<g data-sh="g${k}">${zone(L.gy + k * L.gh, L.gh, hot ? `fill:${BLUE_SOFT};stroke:${BLUE}` : `fill:#eef8f1;stroke:${SH_G}`, `stroke-width="${hot ? 6 : 2.5}"`)}</g>`; }
      for (let j = 1; j < m.ps.length; j++) { const x = 4 + j * L.cw; g += `<path d="M${x} ${L.top}V${L.H - 8}" stroke="#98a2ad" stroke-width="2" stroke-dasharray="4 7"/>`; }
      if (m.ps.includes(-1)) { const x = 4 + m.ps.indexOf(-1) * L.cw; [L.py + L.ph / 2].concat(Array.from({ length: m.b }, (_, k) => L.gy + (k + 0.5) * L.gh)).forEach(y => { g += `<circle cx="${x}" cy="${y}" r="7" class="pv-pt"/>`; }); }
      const gx = L.W - L.gut / 2 + 2;
      if (m.div) g += last && !m.rem ? '' : tx(gx, L.py + L.ph / 2 - 13, last ? m.rem : numTxt(left), 38, SH_O) + tx(gx, L.py + L.ph / 2 + 20, m.i ? 'left' : 'to share', 24, SH_O);
      else if (last) g += tx(gx, L.py + L.ph / 2, m.ans, Math.min(44, 200 / String(m.ans).length), BLUE, ' data-sh="ans"');
      if (m.div && last) g += tx(gx, L.gy + L.gh / 2, m.ans, Math.min(46, L.gh * 0.8, 210 / String(m.ans).length), BLUE, ' data-sh="ans"');
      m.it.forEach(o => { const [x, y] = L.at[o.id], [, , , lab, col] = INFO(o.p), fs = Math.min(L.r * 0.95, (2 * L.r - 5) / (lab.length * 0.58)); g += `<g data-pm="${o.id}"><circle cx="${x}" cy="${y}" r="${L.r}" class="pv-disc" style="fill:${col}"/>${fs > 7 ? `<text x="${x}" y="${y + 1}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="${col === '#f2b705' ? 'pv-lab dk' : 'pv-lab'}">${lab}</text>` : ''}</g>`; });
    } else {
      const bx = (b, st) => `<rect x="${b[0]}" y="${b[1]}" width="${b[2]}" height="${b[3]}" rx="16" ${st}/>`;
      g += bx(L.pb, `fill="#fff3e6" stroke="${SH_O}" stroke-width="3" stroke-dasharray="10 8"`);
      const cy = L.pb[1] + L.pb[3] / 2;
      if (m.div) g += last && !m.rem ? '' : tx(60, cy - 16, last ? m.rem : numTxt(left), 44, SH_O) + tx(60, cy + 20, m.i ? 'left' : 'to share', 26, SH_O); else if (last) g += tx(60, cy, m.ans, Math.min(48, 190 / String(m.ans).length), BLUE, ' data-sh="ans"');
      for (let k = 0; k < m.b; k++) { const b = L.box(k), hot = m.div && last && !k; g += `<g data-sh="g${k}">${bx(b, hot ? `fill="${BLUE_SOFT}" stroke="${BLUE}" stroke-width="6"` : `fill="#eef8f1" stroke="${SH_G}" stroke-width="3"`)}</g>` + (hot ? tx(b[0] + b[2] / 2, b[1] - 20, m.ans, 40, BLUE, ' data-sh="ans"') : tx(b[0] + b[2] / 2, b[1] - 19, m.st === 'x' ? '' : `group ${k + 1}`, Math.min(25, b[2] / 5.2), '#5b6673')); }
      m.it.forEach(o => { const [x, y] = L.at[o.id]; g += `<g data-pm="${o.id}">${piece(o.p + (m.st === 'blocks' ? m.off : 0), x, y, L.u, L.sz(o.p))}</g>`; });
    }
    return { svg: `<svg viewBox="0 0 ${L.W} ${L.H}" xmlns="${NS}" role="img" aria-label="Equal groups">${g}</svg>`, W: L.W, H: L.H };
  }
  // what moved: a piece glides from where it was, an exchanged one from the piece it came from
  function shareAnim(i) {
    return ctx => {
      const Mo = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'), st = ctx.stp, B = ctx.s.pm; if (!Mo || !svg || !st || !B) return null;
      const q = Mo.seq(svg), el = o => svg.querySelector(`[data-pm="${o.id}"]`), rm = ctx._pmRoom, S = {}; if (i) st.list[i - 1].run(S);
      const A = S.pm, a = A && shareLay(A, rm), b = shareLay(B, rm); if (!b) return null;
      if (!a) q.appear(B.it.map(el), { gap: Math.min(200, 1500 / B.it.length) });
      else {
        const L = B.it.map(o => ({ o, f: a.at[o.id] || (o.f != null && a.at[o.f]) })).filter(x => { const y = b.at[x.o.id]; return x.f && (Math.abs(x.f[0] - y[0]) > 1 || Math.abs(x.f[1] - y[1]) > 1); });
        // the dealt pieces go one to each group, round after round; the rest slide together
        const deal = L.filter(x => { const w = A.it.find(y => y.id === x.o.id); return w && w.g < 0 && x.o.g >= 0; }), rest = L.filter(x => !deal.includes(x)), go = (X, gap, ms) => X.forEach((x, k) => { const y = b.at[x.o.id]; q.move(el(x.o), { dx: x.f[0] - y[0], dy: x.f[1] - y[1], ms, with: gap ? false : k > 0 }); });
        const rounds = []; deal.forEach(x => { const k = deal.filter(y => y.o.g === x.o.g).indexOf(x); (rounds[k] = rounds[k] || []).push(x); });
        go(rest, 0, 750); rounds.forEach(X => go(X, 0, Math.max(420, 800 - rounds.length * 60)));
      }
      if (B.ans != null) { const z = B.div ? svg.querySelector('[data-sh="g0"] rect') : null; if (z) q.ring([z], { gap: 700, pad: 2, sw: 7 }); q.appear([...svg.querySelectorAll('[data-sh="ans"]')]); }
      return q.play();
    };
  }
  // a tool's draw: the plan's picture instead of its own (true when drawn)
  function shareDraw(ctx, piece) {
    const s = ctx.s; if (!s.pm) return false; if (!(ctx.stp && ctx.stp.demo)) { delete s.pm; return false; }
    const rm = ctx.room ? ctx.room() : null; ctx._pmRoom = rm; const R = shareSVG(s.pm, rm, piece); if (!R) return false;
    ctx.v.box.innerHTML = R.svg; size(ctx, R.W, R.H); return true;
  }
  // the rows chart (compare, × ÷ 10, value of a digit): a digit card per place a number has; s.lit lights a column,
  // s.blue ('row_place') turns digits blue, s.out dims rows, s.win rings rows, s.rank numbers them, s.tag shows a value
  const BLUE = '#1857b8', BLUE_SOFT = '#e3edfb';
  function rowCells(s, G, p) {
    let o = ''; const R = s.rows || [], cx = G.X(p) + G.cw / 2, h = G.RH - 18, w = Math.min(G.cw - 20, Math.max(100, h * 0.78)), fs0 = Math.round(Math.min(h * 0.69, w));
    R.forEach((row, r) => {
      const y0 = G.by + 8 + r * G.RH, y = y0 + 6, d = row.d[p], fs = d != null && String(d).length > 1 ? Math.round(Math.min(fs0, w / (String(d).length * 0.72))) : fs0, bl = (s.blue || []).includes(r + '_' + p), out = (s.out || []).includes(r);
      if (d != null) {
        o += `<g class="pv-rc" data-rc="${r}_${p}"${out ? ' opacity=".3"' : ''}><rect x="${cx - w / 2}" y="${y}" width="${w}" height="${h}" rx="14" class="pv-card"${bl ? ` style="fill:${BLUE_SOFT};stroke:${BLUE};stroke-width:5"` : ''}/>` +
          `<text x="${cx}" y="${y + h / 2 + 4}" font-size="${fs}" font-weight="${bl ? 900 : 700}" text-anchor="middle" dominant-baseline="middle" class="t-ink"${bl ? ` style="fill:${BLUE}"` : ''}>${d}</text></g>`;
      } else if ((row.gap || []).includes(p)) {
        o += `<g class="pv-rc gap"><rect x="${cx - w / 2}" y="${y}" width="${w}" height="${h}" rx="14" class="pv-card" style="stroke-dasharray:10 8;opacity:.8"/></g>`;
      } else if ([].concat(s.lit).includes(p) && R.length > 1) {
        // a place this number does not have counts as 0 (shown faint while its column is lit)
        o += `<g class="pv-rc ph"${out ? ' opacity=".3"' : ''}><rect x="${cx - w / 2}" y="${y}" width="${w}" height="${h}" rx="14" class="pv-card" style="stroke-dasharray:10 8;opacity:.6"/>` +
          `<text x="${cx}" y="${y + h / 2 + 4}" font-size="${Math.round(fs * 0.9)}" font-weight="700" text-anchor="middle" dominant-baseline="middle" style="fill:#98a2ad">0</text></g>`;
      }
    });
    return o;
  }
  function rowsExtra(s, G) {
    let o = ''; const R = s.rows || [];
    R.forEach((row, r) => {
      const y0 = G.by + 8 + r * G.RH, cy = y0 + (G.RH - 6) / 2, out = (s.out || []).includes(r), win = (s.win || []).includes(r), rk = s.rank && s.rank[r];
      if (G.hasPt && Object.keys(row.d).some(p => +p < 0)) o += `<circle cx="${G.X(-1) - G.PT / 2}" cy="${y0 + G.RH - 28}" r="9" class="pv-pt"${out ? ' opacity=".3"' : ''}/>`;
      if (win) o += `<rect x="1" y="${y0 + 1}" width="${G.W - 2}" height="${G.RH - 8}" rx="18" fill="none" stroke="${BLUE}" stroke-width="6"/>`;
      if (R.length > 1) {
        const x = G.lx + 14;
        if (rk) o += `<circle cx="${x + 20}" cy="${cy}" r="20" fill="${BLUE}"/><text x="${x + 20}" y="${cy + 1}" font-size="24" font-weight="800" text-anchor="middle" dominant-baseline="middle" fill="#fff">${rk}</text>`;
        o += `<text x="${x + 48}" y="${cy + 2}" font-size="38" font-weight="${win || rk ? 900 : 700}" dominant-baseline="middle" class="t-ink"${win ? ` style="fill:${BLUE}"` : ''}${out ? ' opacity=".35"' : ''}>${esc(rowTxt(row))}</text>`;
      }
    });
    [].concat(s.tag || []).filter(g => s.cols.includes(g.p)).forEach((g, i, L) => {
      const t = String(g.t), many = L.length > 1, fs = many ? Math.min(40, (G.cw - 34) / (t.length * 0.58)) : 40, w = many ? G.cw - 22 : Math.max(110, t.length * 27 + 34), cx = many ? G.X(g.p) + G.cw / 2 : Math.min(Math.max(G.X(g.p) + G.cw / 2, w / 2 + 4), G.W - w / 2 - 4), y = G.by + 8 + R.length * G.RH + 2;
      o += `<g class="pv-tag"><rect x="${cx - w / 2}" y="${y}" width="${w}" height="60" rx="30" style="fill:${BLUE_SOFT};stroke:${BLUE};stroke-width:4"/>` +
        `<text x="${cx}" y="${y + 32}" font-size="${fs}" font-weight="900" text-anchor="middle" dominant-baseline="middle" style="fill:${BLUE}">${esc(t)}</text></g>`;
    });
    return o;
  }
  /* ---- one more look (22 Dec): a problem no plan reads is read again as the sum it asks for, and the tool's own plans are
     asked once more: the fact used for a bigger number ("3 + 5 = 8. 83 + 5 ="), a column sum whose digits run together
     ("TO435+" is 43 + 5), a True or False claim (worked out, then compared), a missing part (60 + ? = 100), the next number
     (35, 45, ?), the last line of a story's work. The set-up opens with that sum's own numbers. Never over a plan that is
     there; the answer (when the lesson has one) is the sum's */
  const cfgNums = c => { const o = []; if (!c) return o; if (c.tens != null || c.ones != null) { const n = 100 * (+c.hundreds || 0) + 10 * (+c.tens || 0) + (+c.ones || 0); if (Number.isFinite(n)) o.push(n); }
    const go = x => { if (Array.isArray(x)) x.forEach(go); else if (typeof x === 'number' || (typeof x === 'string' && /^\d[\d,]*(\.\d+)?$/.test(x.trim()))) o.push(nv(x)); }; Object.keys(c).forEach(k => { if (!/^(k|cols|ones|tens|hundreds|color|show|mode|frames|step|max|min|hide|_.*)$/.test(k)) go(c[k]); }); return o; };
  const sayIn = (d, line) => { const L = d.steps[d.steps.length - 1], i = L.say.indexOf('<span class="dm-whyl">'), j = i < 0 ? L.say.indexOf('<span class="dm-echo">') : i; L.say = j < 0 ? L.say + '<br>' + line : L.say.slice(0, j) + '<br>' + line + L.say.slice(j); return d; };
  function readAgain(P, V) {
    if (/÷ \d,? then .*who is right|who is right.*÷ \d,? then|which digits|has no remainder|by dividing by \d+,? then/i.test(String(P && P.text || ''))) return [];
    if (!P || P.again) return [];
    const t = probWords(P).replace(/(\d),(?=\d{3})/g, '$1').replace(/(\d+)\s?(?:mL|ml|g|kg|cm|m|L)(?=\s*[+−–=-])/g, '$1'), w = String(P.work || '').replace(/(\d),(?=\d{3})/g, '$1'), an = (P.ans || []).filter(Number.isFinite), out = [], M = '−';
    if (/\bround|nearest|estimate|fraction|\d\/\d|°|angle|missing digits?|\bodd\b|\beven\b/i.test(t)) return [];
    const NM = '(\\d+(?:\\.\\d+)?)', cal = (a, op, b) => +(op === '+' ? a + b : op === '-' ? a - b : op === '*' ? a * b : a / b).toFixed(6), OPN = { '+': '+', '−': '-', '–': '-', '-': '-', '×': '*', '÷': '/' };
    const near1 = (z, more) => V.some(x => [z.a, z.b, z.r].concat(more || []).some(y => near(x, y)));
    const push = (a, op, b, x) => { a = +a; b = +b; const r = cal(a, op, b); if (!(r >= 0) || !(a >= 0) || !(b > 0) || !Number.isFinite(r)) return; const z = Object.assign({ a, op, b, r }, x || {}); if (!z.any && !near1(z)) return; if (!z.free && an.length && !an.some(y => near(y, r))) return; if (!out.some(y => y.a === z.a && y.b === z.b && y.op === op)) out.push(z); };
    let m;
    // digits run together under a column heading: "TO435+", "HTO4532+", "468245−"
    if ((m = t.match(/(?:^|[^\d.])(\d{3,8})\s*([+−–-])\s*(?:$|[^\d\s]|\s+[A-Z])/)) && (/column|T?H?TO\d|O\.?t|OnesTenths/i.test(t) || an.length)) {
      const s = m[1], op = OPN[m[2]]; for (let k = 1; k < s.length; k++) { const A = s.slice(0, k), B = s.slice(k); if (B[0] === '0') continue;
        [0, 1, 2].forEach(dp => { const a = +A / Math.pow(10, dp), b = +B / Math.pow(10, dp), r = cal(a, op, b); if (V.some(x => near(x, a)) && r >= 0 && (an.some(y => near(y, r)) || (!an.length && numTxt(a).replace(/[.,]/g, '') === A && A.length === B.length))) push(a, op, b); }); } }
    // True or False: one claim
    if (/true or false|\btrue\b[\s\S]*\bfalse\b|do you agree|is (?:he|she|this) (?:right|correct)/i.test(t)) {
      const C = [...t.matchAll(new RegExp(`(?<![\\d.]|[+×÷${M}-] ?)${NM}\\s*([+−–×÷-])\\s*${NM}\\s*=\\s*${NM}(?!\\d|\\.\\d|\\s*[+−×÷-])`, 'g'))]; const wd = w.match(/^\W*(true|false|agree|disagree|yes|no)\b/i);
      C.forEach(c => { const op = OPN[c[2]], r = cal(+c[1], op, +c[3]), ok = near(r, +c[4]); if (C.length > 1 && !near(V[0], r) && !near(V[0], +c[1])) return; if (C.length === 1 && wd && /true|^agree|yes/i.test(wd[1]) !== ok) return;
        push(c[1], op, c[3], { free: 1, line: r1 => `${numTxt(+c[1])} ${SIGN[op]} ${numTxt(+c[3])} = ${numTxt(+c[4])} is ${A1(ok ? 'true' : 'false')}.` }); void r; });
      if (C.length) return out;
    }
    // a missing part: 60 + ? = 100, 100 = 60 + ?, 50 − ? = 40, ? − 6 = 4
    if ((m = t.match(new RegExp(`(?<![\\d.]|[=+−×÷-] ?)${NM}\\s*([+−–-])\\s*(?:_+|\\?|□)?\\s*=\\s*${NM}(?!\\d|\\.\\d|\\s*[+−×÷-])`))) && !new RegExp(`${NM}\\s*[+−–-]\\s*\\d`).test(m[0])) { const a = +m[1], c = +m[3], pl = m[2] === '+'; if (pl ? c > a : a > c) push(Math.max(a, c), '-', Math.min(a, c), { part: [a, pl ? '+' : '-', null, c] }); }
    // one part of three is missing: 537 = 400 + ? + 7
    if ((m = t.match(/(?<![\d.])(\d+) = ((?:(?:\d+|_+|\?)? ?\+ ?)+)(?:(\d+)|_+|\?)?(?=\s|$)/))) { const K = (m[2] + (m[3] || '')).split('+').map(x => x.trim()), nums = K.filter(x => /^\d+$/.test(x)).map(Number), hole = K.findIndex(x => !/^\d+$/.test(x)), sum = nums.reduce((x, y) => x + y, 0); if (K.length === 3 && nums.length === 2 && sum < +m[1]) { const w0 = +m[1]; push(w0, '-', sum, { line: r => `So ${numTxt(w0)} = ${K.map((x, i) => i === hole ? A1(numTxt(r)) : numTxt(+x)).join(' + ')}.` }); } }
    // sums to work out, the one the set-up is for: "3 + 5 = 8. 83 + 5 = 53 + 5 ="
    const eqN = (t.match(/(?:equal to|equals?|same as) (\d+(?:\.\d+)?)(?!\.?\d| ?[+−×÷])/i) || [])[1];
    [...t.matchAll(new RegExp(`(?<![\\d.]|[+×÷${M}-] ?)${NM}\\s*([+−–×÷-])\\s*${NM}(?!\\d|\\.\\d|\\s*[+−×÷-])\\s*=?\\s*${NM}?`, 'g'))].forEach(c => { const r = cal(+c[1], OPN[c[2]], +c[3]); if (eqN != null && /circle/i.test(t) && !near(r, +eqN)) return; if (c[4] != null && near(+c[4], r)) return; push(c[1], OPN[c[2]], c[3]); });
    // the next number: 35, 45, ?
    if (!an.length && (m = t.match(/(?<![\d.])(\d+),\s*(\d+)(?:,\s*(\d+))?,\s*(?:_+|\?)?\s*$/))) { const L = m.slice(1).filter(x => x != null).map(Number), d = L[1] - L[0]; if (d && (L.length < 3 || L[2] - L[1] === d)) { const z = L[L.length - 1]; push(z, d > 0 ? '+' : '-', Math.abs(d), { any: 1, line: r => `The next number is ${A1(numTxt(r))}.` }); } }
    // counting on a run-on line: "30, 40, 50, , 304050"
    if (!an.length && (m = t.match(/(?<![\d.])(\d+), ?(\d+)(?:, ?(\d+))?,\s*(?:_+|\?)?\s*(?:,\s*)?(\d+)?\s*$/))) { const L = m.slice(1, 4).filter(x => x != null).map(Number), d = L[1] - L[0], z = L[L.length - 1]; if (d && (m[4] == null || m[4] === L.join('')) && (L.length < 3 || L[2] - L[1] === d)) push(z, d > 0 ? '+' : '-', Math.abs(d), { any: 1, line: r => `The next number is ${A1(numTxt(r))}.` }); }
    if ((m = t.match(/start at (\d+)\. count (on|forward|up|back) (\d+)/i))) push(m[1], /back/i.test(m[2]) ? '-' : '+', m[3], { line: r => `We end at ${A1(numTxt(r))}.` });
    // partition, then divide; double; times as many
    if ((m = t.match(/(?:partitions?|breaks? apart) (\d+)\b[^÷]*?divide (?:each part )?by (\d)/i))) push(m[1], '/', m[2], { free: 1 });
    if ((m = t.match(/double (\d+)/i)) && !/\d ?[+×÷]/.test(t)) { const w0 = +m[1]; push(w0, '*', 2, { line: r => `Double ${numTxt(w0)} is ${A1(numTxt(r))}.` }); }
    if ((m = t.match(/(\d+) times as (?:many|much|long|tall|heavy|far|high|wide)/i))) { const o = [...t.matchAll(/(?<![\d.])(\d+(?:\.\d+)?)(?!\.?\d)/g)].map(x => +x[1]).filter(x => x !== +m[1]), u = [...new Set(o)], pre = t.slice(0, m.index); if (u.length === 1 && pre.includes(String(u[0]))) push(u[0], '*', m[1]); }
    // the last line of the work
    if (w) { const W = [...w.matchAll(new RegExp(`(?<![\\d.]|[+×÷${M}-] ?)${NM}\\s*([+−–×÷-])\\s*${NM}\\s*=\\s*${NM}(?!\\d|\\.\\d|\\s*[+−×÷-])`, 'g'))], c = W[W.length - 1]; if (c && near(cal(+c[1], OPN[c[2]], +c[3]), +c[4]) && !/^\W*(true|false)/i.test(w) && !/\bor\b|more than one|different/i.test(w)) push(c[1], OPN[c[2]], c[3]); }
    // a two-number story: a total, or what is left
    if (!an.length && !/[+−×÷=]/.test(t)) { const N = [...t.matchAll(/(?<![\d.])\d+(?:\.\d+)?(?!\d|\.\d)/g)].map(x => +x[0]); if (N.length === 2) { if (/\btotal\b|altogether|in all\b/i.test(t) && !/difference|each/i.test(t)) push(N[0], '+', N[1]); else if (/\bleft\b|difference|how (?:much|many) more/i.test(t) && !/each|times/i.test(t)) push(Math.max(...N), '-', Math.min(...N)); } }
    return out;
  }
  const SIGN = { '+': '+', '-': '−', '*': '×', '/': '÷' };
  const probOf = (P, z) => Object.assign({}, P, { again: 1, text: `${numTxt(z.a)} ${SIGN[z.op]} ${numTxt(z.b)} =`, ex: { a: z.a, op: z.op, b: z.b, r: null }, exA: null, ans: [z.r], work: '', gives: [z.a, z.b] });
  function finish(d, z) {
    const E = EE(); if (z.line) sayIn(d, z.line(z.r)); else if (z.op === '*' && !z.part && !/×/.test(d.steps[d.steps.length - 1].say)) sayIn(d, `So ${numTxt(z.a)} × ${numTxt(z.b)} = ${A1(numTxt(z.r))}.`);
    if (z.part) { const [a, op, , c] = z.part; sayIn(d, `So ${numTxt(a)} ${SIGN[op]} ${A1(numTxt(z.r))} = ${numTxt(c)}.`); d.eq = done => `${E.g(numTxt(a))}${E.op(op)}${E.a(numTxt(z.r), done)}${EQOP}${E.g(numTxt(c))}`; }
    return d;
  }
  // wraps a tool: its own plan first; else the problem read again (the set-up changes only when that gives a plan)
  TK.again = def => {
    const demo0 = def.demo, prob0 = def.fromProb, sum0 = def.fromSum, call = (f, ...a) => { try { return f.apply(def, a); } catch (e) { return null; } };
    const mock = c => { const s = call(def.init, c, { def, key: def.key, grade: 0 }); if (!s) return null; s.rev = s.rev || {}; s.col = s.col || {}; s.ink = []; return { s, start: JSON.stringify(s), loaded: c, def, key: def.key }; };
    const has = (c, P) => { const x = mock(c), d = x && call(demo0, x, P); return !!(d && d.steps && d.steps.length); };
    const load = (c, P) => { let o = null; if (sum0 && P.ex) o = call(sum0, Object.assign({}, c), P.ex); const b = o ? Object.assign({ k: c.k }, o) : c, q = prob0 && call(prob0, Object.assign({}, b), P); return q ? Object.assign({ k: c.k }, q) : o ? b : null; };
    def.demo = function (ctx, P) {
      const d = demo0.call(def, ctx, P); if (d && d.steps && d.steps.length) return d; if (!ctx.start || !P) return d;
      for (const z of readAgain(P, cfgNums(ctx.loaded))) { const r = call(demo0, ctx, probOf(P, z)); if (r && r.steps && r.steps.length > 1) return finish(r, z); }
      return d;
    };
    def.fromProb = function (c, P) {
      const o = prob0 ? prob0.call(def, c, P) : null; if (!c || !P || P.again || (o && has(Object.assign({ k: c.k }, o), P))) return o;
      const L = readAgain(P, cfgNums(c)); if (!L.length || (!o && has(Object.assign({}, c), P))) return o;
      for (const z of L) { const P2 = probOf(P, z); if (has(Object.assign({}, c), P2)) return null; const q = load(c, P2); if (q && has(q, P2)) return q; }
      return o;
    };
    return def;
  };
  const def = {
    key: 'pvchart', aliases: ['pv100', 'pv10', 'pv1'], title: 'Place value chart', icon: '▥', place: 'band', kit: 'Counting', headH: 0, winId: 'p-pvchart', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW, 1400, ctx.s.cols.length * 170 + 120),
    init(cfg, ctx) {
      const key = ctx.key, piece = { pv100: 2, pv10: 1, pv1: 0 }[key] != null ? { pv100: 2, pv10: 1, pv1: 0 }[key] : (cfg.k && { pv100: 2, pv10: 1, pv1: 0 }[cfg.k]);
      // rows: [46, 64]: one row of digit cards per number, places lined up (compare)
      if (Array.isArray(cfg.rows) && cfg.rows.length >= 2 && cfg.rows.length <= 4) {
        const R = cfg.rows.map(mkRow);
        if (R.every(Boolean)) {
          const ks = [].concat(...R.map(w => Object.keys(w.d).map(Number))), cols = range(Math.max(...ks, 0), Math.min(...ks, 0)), n = {};
          cols.forEach(p => { n[p] = 0; });
          ctx.def.place = cols.length >= 6 ? 'band' : 'tab';
          return { cols, n, mode: 'rows', show: 'hidden', rows: R, rev: {}, pick: !!cfg.pick };
        }
      }
      if (cfg._p) {      // a plan told as a list
        const T = cfg._p, o = T.st[0], cols = range(T.cols[0], T.cols[1]), n = {}; cols.forEach(p => { n[p] = (o.N && o.N[p]) || 0; });
        ctx.def.place = cols.length >= 6 ? 'band' : 'tab'; return { cols, n, mode: o.N ? 'counters' : 'rows', show: 'hidden', rows: o.N ? [] : JSON.parse(JSON.stringify(o.R)), rev: {}, tagRow: !!T.tr };
      }
      const has = Object.keys(cfg).length > 0;
      let dg = cfg.digits != null ? cfg.digits : cfg.n != null ? cfg.n : cfg.value;
      if (!has && dg == null && piece == null) dg = 245;
      const d = pvParse(dg) || {};
      let want = (Array.isArray(cfg.cols) ? cfg.cols : typeof cfg.cols === 'string' ? cfg.cols.split(/[\s,]+/) : []).map(pvCol).filter(p => p != null);
      if (!want.length) want = [2, 1, 0];
      if (cfg.cols == null) want.push(2, 1, 0);
      Object.keys(d).forEach(k => { if (d[k] || +k < 0) want.push(+k); });       // never lose a digit
      const cols = range(Math.max(...want), Math.min(...want)), n = {};
      cols.forEach(p => { n[p] = d[p] || 0; });
      if (piece != null) { if (!cols.includes(piece)) cols.push(piece); n[piece] = (n[piece] || 0) + 1; }
      // where it goes (TOOL_AUDIT): a wide chart (6+ columns) is a band across the stage, a smaller one a tab beside the problem
      ctx.def.place = cols.length >= 6 ? 'band' : 'tab';
      const show = cfg.show === 'hidden' || cfg.show === 'number' ? cfg.show : 'tap';
      const s = { cols, n, mode: cfg.show === 'digits' ? 'digits' : 'counters', show };
      s.rev = show === 'number' ? { n: true } : {};
      if (s.mode === 'digits') cols.forEach(p => { s.rev['d' + p] = true; });
      return s;
    },
    col0: () => ({ c: {}, d: {}, k: {} }),
    fix(ctx) { const s = ctx.s; ['c', 'd', 'k'].forEach(x => { if (!s.col[x] || typeof s.col[x] !== 'object') s.col[x] = {}; }); s.n = s.n || {}; },
    sync(s) { s.cols.forEach(p => { const a = s.col.c[p] = s.col.c[p] || [], c = cnt(s, p); if (a.length > c) a.length = c; while (a.length < c) a.push(null); }); },
    read(ctx) { const s = ctx.s; return s.show === 'hidden' || s.mode === 'rows' || (ctx.loaded && !ctx.dplan) ? [] : [{ k: 'n', label: 'Number', val: valueTxt(s), big: true }]; },
    // what the model shows (tools_touch_test): the counters' number (in Counters mode), the digits on show, the number field
    shows(ctx) { const s = ctx.s; if (s.mode === 'rows') return (s.rows || []).map(rowTxt); const out = s.mode === 'counters' ? [valueTxt(s)] : []; s.cols.forEach(p => { if (ctx.shown('d' + p)) out.push(String(cnt(s, p))); }); if (s.show !== 'hidden' && ctx.shown('n')) out.push(valueTxt(s)); return out; },
    // the number is the answer: its field and its digits stay "?" (show: 'number' would show it at once)
    // the same number as base-ten blocks (Tim, 21 Dec): whole numbers up to 9,999, decimals to hundredths (under 100, a flat
    // is 1 whole); one small Blocks button in the switch row (tk.js doSwap)
    swap(ctx) {
      const s = ctx.s; if (s.mode === 'rows') return null;
      const tot = milli(s), I = Math.floor(tot / 1000), lo = Math.min(...s.cols), dec = lo < 0;
      if (lo < -2 || tot % 10 || I > (dec ? 99 : 9999)) return null;
      const PVK = { 3: 'Th', 2: 'H', 1: 'T', 0: 'O', '-1': 't', '-2': 'h' }, cols = s.cols.filter(p => p <= (dec ? 1 : 3)).map(p => PVK[p]).filter(Boolean);
      const cfg = { a: valueTxt(s).replace(/,/g, ''), op: 'show', cols };
      if (dec) cfg.whole = 'flat';
      return { k: 'base10', label: 'Blocks', ic: 'blocks', title: 'Show this number with base-ten blocks', cfg };
    },
    hideAnswer(cfg, A) { const v = W1.num(cfg.digits != null ? cfg.digits : cfg.n != null ? cfg.n : cfg.value); if (cfg.show === 'number' && A.hit(v)) cfg.show = 'tap'; return cfg; },
    // the picked column (a tap on it, or on one of its counters): the ones, else the lowest
    pick: ctx => { const s = ctx.s, p = ctx.sel && ctx.sel.col; return s.cols.includes(p) ? p : s.cols.includes(0) ? 0 : s.cols[s.cols.length - 1]; },
    controls(ctx) {
      if (ctx.s.mode === 'rows') return [];          // the rows chart is for looking: tap a column to light it
      const s = ctx.s, p = this.pick(ctx), hi = s.cols[0], lo = s.cols[s.cols.length - 1], nm = INFO(p)[2];
      const keep = () => { ctx.sel = { col: p }; };
      return [
        { t: 'btn', k: 'up', label: `${nm}: exchange 10 for 1`, html: 'Exchange', ic: 'make', pri: cnt(s, p) >= 10, dis: !this.canUp(s, p), why: this.why(s, 'up', p), run: () => { keep(); return this.up(ctx, p); } },
        { t: 'btn', k: 'down', label: `${nm}: break 1 into 10`, html: 'Break', ic: 'brk', dis: !this.canDown(s, p), why: this.why(s, 'down', p), run: () => { keep(); return this.down(ctx, p); } },
        s.mode === 'counters' && !ctx._heads ? { t: 'step', k: 'cn', label: nm, val: cnt(s, p), min: 0, max: MAX, inc: () => { keep(); return this.step(ctx, p, 1); }, dec: () => { keep(); return this.step(ctx, p, -1); } } : null,
        { t: 'seg', k: 'mode', label: 'Show the places with', val: s.mode, opt: true, opts: [['counters', 'Counters'], ['digits', 'Digits']], pick: v => { s.mode = v; if (v === 'digits') s.cols.forEach(q => { s.rev['d' + q] = true; }); } },
        { t: 'step', k: 'hi', label: 'Bigger places', val: hi, html: INFO(hi)[1], min: lo, max: 6, opt: true, inc: () => this.cut(ctx, hi + 1, lo), dec: () => { if (this.cut(ctx, hi - 1, lo) === false) { ctx.toast(`Take the ${INFO(hi)[2].toLowerCase()} away first`); return false; } } },
        { t: 'step', k: 'lo', label: 'Smaller places', val: -lo, html: INFO(lo)[1], min: -hi, max: 3, opt: true, inc: () => this.cut(ctx, hi, lo - 1), dec: () => { if (this.cut(ctx, hi, lo + 1) === false) { ctx.toast(`Take the ${INFO(lo)[2].toLowerCase()} away first`); return false; } } },
      ];
    },
    // Show me: the plan that fits the problem (compare, × ÷ 10, + and −, read a number: round 2, 12 Dec; one number, one
    // question: placeRead, 22 Dec); none when the set-up cannot work it out. Every step moves (stepAnim)
    demo(ctx, P) {
      if (ctx.loaded && ctx.loaded._p) { const T = toldPlan(ctx.loaded._p); return { eq: fitRow(ctx, T.eq), steps: T.steps.map((st, i) => Object.assign(st, { anim: st.anim || stepAnim(i) })) }; }
      if (/missing digits?/i.test(String((P && P.text) || ''))) return null;      // the set-up has the missing digits filled in
      if (/make a division with no remainder|which is larger, \d+\s*\/\s*\d+ or \d+%/i.test(String((P && P.text) || '').replace(/\s+/g, ' '))) return null;      // the loaded number is only one part (more/pvchart.js works the problem)
      const pl = this.plan(ctx, P || {}); if (!pl) return null;
      HAND.counts(pl.steps, JSON.parse(ctx.start), CA, { ones: 'counters', given: pl.pm ? undefined : givenOf(P, pl.v == null ? milli(JSON.parse(ctx.start)) / 1000 : nv(pl.v)) });
      return Object.assign(pl, { eq: fitRow(ctx, pl.eq), steps: pl.steps.map((st, i) => Object.assign(st, { anim: st.anim || stepAnim(i) })) });
    },
    plan(ctx, P) {
      if (!ctx.start) return null;
      const S0 = JSON.parse(ctx.start), t = String(P.text || '');
      if (S0.mode === 'rows') return Array.isArray(S0.rows) && S0.rows.length > 1 ? S0.pick ? pickPlan(S0, P) : cmpPlan(S0, P) : null;
      const n0 = milli(S0) / 1000, one1 = () => { const K = placeRead(P, n0); return K ? drawPlace(K) : null; };
      if (/\bround(ed|ing|s)?\b|\bnearest\b|\bestimate/i.test(probWords(P))) return one1();
      const sh = shiftOf(P);
      if (sh) { const pl = shiftPlan(S0, P, sh); if (pl) return pl; }
      const dv = valueOf(probWords(P)); if (dv) { const pl = valuePlan(S0, P, dv); if (pl) return pl; }
      const pm = sumFor(S0, P); if (pm) { const pl = pmPlan(S0, P, pm); if (pl) return pl; }
      const K = one1(); if (K) return K;
      const z = shareOf(P, n0), zp = z && sharePlan(z, 'counters', 60); if (zp) return zp;
      const rd = P.ex || /[\d)]\s*[×÷]\s*[\d(]/.test(t) ? null : readPlan(S0, P); if (rd) return rd;
      const Km = placeMore(P, n0); return Km ? drawPlace(Km) : null;
    },
    // a problem that compares numbers ("Which is greater? 46, 64") loads them all, one row each (spec 1)
    fromProb(c, P) {
      if (!c || c._p || c.rows || /missing digits?/i.test(String((P && P.text) || ''))) return null;
      const L = /%/.test((P && P.text) || '') ? null : cmpNums(P && P.text, startVal(c)); if (L) return { k: c.k || 'pvchart', rows: L };
      const K = P && pickNums(P, startVal(c)); if (K) return { k: c.k || 'pvchart', rows: K, pick: true };
      const v = P && startVal(c), M = v != null && Number.isFinite(+v) && /×/.test(P.text || '') ? placeRead(P, v) : null; if (M && M.kind === 'mul' && nv(M.v) !== +v) return Object.assign({}, c, { digits: M.v });
      // 844 ÷ 4 with only its answer loaded: the number to share
      const z = v != null && Number.isFinite(+v) ? groupsFor(P, +v) : null; return z && !near(z.a, +v) && sharePlan(z, 'counters', 60) ? Object.assign({}, c, { digits: numTxt(z.a).replace(/,/g, ''), cols: undefined }) : null;
    },
    // no plan, no Steps: the old steps read the loaded number, which is not the answer of a rounding problem (spec 1)
    hasAnswer: ctx => !ctx.loaded || !!ctx.dplan,
    steps(ctx) {
      // a loaded problem with no Show me plan: no steps of our own (they read the loaded number, which may not be the answer)
      if (ctx.loaded && !ctx.dplan) return [];
      if (ctx.s.mode === 'rows') return [];
      const s = ctx.s, ps = s.cols.filter(p => cnt(s, p) || p >= 0), dec = Math.max(0, -Math.min(...s.cols));
      const f = m => { const I = Math.floor(m / 1000), F = Math.round(m % 1000); return fmt(I) + (dec && F ? '.' + String(F).padStart(3, '0').slice(0, dec).replace(/0+$/, '') : ''); };
      let tot = 0;
      return ps.map((p, i) => { const c = cnt(s, p), m = c * Math.pow(10, p + 3), was = tot; tot += m;
        const say = `${c} ${one(p, c)} = ${f(m)}. ` + (i ? `${f(was)} + ${f(m)} = ${f(tot)}` : `So far: ${f(tot)}`) + (i === ps.length - 1 ? `. The number is ${valueTxt(s)}.` : '');
        return { say, run: S => { S.rev['d' + p] = true; }, hi: [`.pv-col[data-col="${p}"]`, `[data-dg="${p}"] rect`] }; });
    },
    setNum(s, v) {
      if (!(v >= 0) || v >= 1e7) return false;
      const d = pvParse(String(+v.toFixed(3))); if (!d) return false;
      const ks = Object.keys(d).map(Number).filter(k => d[k] || k < 0), hi = Math.max(...s.cols, ...ks), lo = Math.min(...s.cols, ...ks);
      s.cols = range(hi, lo); s.cols.forEach(p => { s.n[p] = d[p] || 0; }); s.col.c = {};
    },
    cut(ctx, hi, lo) {
      if (hi > 6 || lo < -3 || hi < lo) return false;
      const s = ctx.s, cols = range(hi, lo);
      if (s.cols.some(p => !cols.includes(p) && cnt(s, p))) return false;
      s.cols = cols; cols.forEach(p => { if (s.n[p] == null) s.n[p] = 0; }); Object.keys(s.n).forEach(p => { if (!cols.includes(+p)) delete s.n[p]; });
    },
    answer(ctx, on) { void on; },
    readAgain, cfgNums, givenOf, groupsFor, shareOf, sharePlan, shareDraw, fitRow, canRead, placeRead, placeMore, sumIn, sumWords, cmpTwo, cmpNums, pickNums, probWords, asksNumber, numTxt, nmN, dAt, topDown, nv,
    summary: ctx => { const s = ctx.s; return { cols: s.cols.map(p => INFO(p)[1]), counts: s.cols.map(p => cnt(s, p)), number: valueTxt(s), mode: s.mode, coloured: Object.values(s.col.c).reduce((a, x) => a + x.filter(Boolean).length, 0) + Object.keys(s.col.d).length + Object.keys(s.col.k).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx; if (s.pm && shareDraw(ctx)) { v.head.innerHTML = ''; v.head.dataset.cols = ''; return; }
      this.sync(s); ctx._inDraw = true; fitRoom(ctx);
      const G = geo(s), sel = ctx.sel || {}, selIds = new Set(sel.ids || []);
      // a loaded problem with no plan: its ? digits do not offer Show answer or Show steps (the loaded number is not the
      // answer of a rounding problem); ctx.shown would count them as a hidden answer
      const shown = k => ctx.loaded && !ctx.dplan ? !!(s.all || s.rev[k]) : ctx.shown(k);
      let g = '';
      // the counters in a column
      const counters = p => {
        const [, , , lab, col] = INFO(p), c = cnt(s, p); let o = '';
        for (let k = 0; k < c; k++) {
          const [cx, cy] = G.at(p, k), cc = s.col.c[p][k], fs = Math.min(18, (2 * G.r - 8) / (lab.length * 0.58));
          o += `<g class="pv-ctr${selIds.has(p + '_' + k) ? ' sel' : ''}" data-ctr="${p}_${k}"><circle class="pv-ring" cx="${cx}" cy="${cy}" r="${G.r + 4}"/><circle cx="${cx}" cy="${cy}" r="${G.r}" class="pv-disc" style="fill:${cc || col}"/>` +
            `<circle cx="${cx}" cy="${cy}" r="${G.r - 4}" class="pv-in"/><text x="${cx}" y="${cy + 1}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="${(cc || col) === '#f2b705' || cc === '#FDD835' ? 'pv-lab dk' : 'pv-lab'}" pointer-events="none">${lab}</text></g>`;
        }
        return o;
      };
      s.cols.forEach(p => {
        const [, sh, name, , col] = INFO(p), x = G.X(p), c = cnt(s, p), kc = s.col.k[p];
        g += `<g class="pv-head" pointer-events="none"><rect class="pv-hbg" x="${x + 3}" y="2" width="${G.cw - 6}" height="${HB}" rx="14" style="fill:${kc || col}"/>` +
          `<text x="${x + G.cw / 2}" y="36" font-size="38" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="t-ink">${sh}</text>` +
          `<text x="${x + G.cw / 2}" y="76" font-size="${Math.min(19, (G.cw - 12) / (name.length * 0.52))}" text-anchor="middle" dominant-baseline="middle" class="t-muted">${name}</text></g>`;
        g += `<rect class="pv-col${sel.col === p || (s.lit != null && [].concat(s.lit).includes(p)) ? ' hi' : ''}" data-col="${p}" x="${x + 3}" y="${G.by}" width="${G.cw - 6}" height="${G.bodyH}" rx="14"${kc ? ` style="fill:${kc};fill-opacity:.18"` : ''}/>`;
        if (s.mode === 'rows') g += rowCells(s, G, p);
        else if (s.blank && s.blank[p]) g += s.mode === 'digits' ? '' : `<rect x="${x + G.cw / 2 - 40}" y="${G.dy}" width="80" height="76" rx="12" class="pv-card" style="opacity:.35;stroke-dasharray:8 7"/>` + counters(p);
        else if (s.mode === 'digits') {
          const on = shown('d' + p), dc = s.col.d[p];
          g += `<g class="pv-dig${on ? '' : ' q'}" data-dg="${p}"><rect x="${x + G.cw / 2 - 48}" y="${G.by + G.bodyH / 2 - 60}" width="96" height="120" rx="14" class="${on ? 'pv-card' : 'qbox'}"${dc ? ` style="stroke:${dc};stroke-width:6"` : ''}/>` +
            `<text x="${x + G.cw / 2}" y="${G.by + G.bodyH / 2 + 4}" font-size="${c > 9 ? 64 : 86}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="${on ? 't-ink' : 'qtxt'}"${on && dc ? ` style="fill:${dc}"` : ''}>${on ? c : '?'}</text></g>`;
        } else {
          g += counters(p);
          const on = shown('d' + p), dc = s.col.d[p], cx = x + G.cw / 2;
          if (!HAND.on(ctx) || (on && s.tm.t !== 'add')) g += `<g class="pv-dig${on ? '' : ' q'}" data-dg="${p}"><rect x="${cx - 40}" y="${G.dy}" width="80" height="76" rx="12" class="${on ? 'pv-card' : 'qbox'}"${dc ? ` style="stroke:${dc};stroke-width:5"` : ''}/>` +
            `<text x="${cx}" y="${G.dy + 40}" font-size="${c > 9 ? 40 : 50}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="${on ? 't-ink' : 'qtxt'}"${on && dc ? ` style="fill:${dc}"` : ''}>${on ? c : '?'}</text></g>`;
        }
      });
      if (s.mode === 'rows') g += rowsExtra(s, G);
      else if (G.hasPt) { const x = G.X(-1) - G.PT / 2; g += `<circle cx="${x}" cy="${G.by + G.bodyH - 18}" r="9" class="pv-pt"/>` + (s.mode === 'counters' ? `<circle cx="${x}" cy="${G.dy + 62}" r="7" class="pv-pt"/>` : ''); }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Place value chart">${g}</svg>`;
      size(ctx, G.W, G.H);
      this.heads(ctx, G); ctx._inDraw = false;
      if (HAND.on(ctx)) {
        if (s.tm.t === 'slide') slideHand(ctx, G);
        else HAND.paint(ctx, CA, { plus: k => [G.X(+k.slice(2)) + 12, G.dy, G.cw - 24, 74], piece: (k, i) => { const [x, y] = G.at(+k.slice(2), i); return [x - G.r, y - G.r, 2 * G.r, 2 * G.r]; } });
      }
    },
    // − / + on each heading, beside its letter (the heading band lies over the chart's heading boxes, so it takes no
    // height of its own); hidden when a column is too small for them (the bar then has the column's stepper)
    heads(ctx, G) {
      const { v, s } = ctx; G = G || geo(s);
      const k = (v.pic.clientWidth || 800) / G.W, steps = s.mode !== 'rows' && !HAND.on(ctx) && !(ctx.dplan && ctx.mode === 'show') && stepsFit(G, k, s), key = s.cols.join(',') + ':' + steps + ':' + G.W + 'x' + G.H;
      if (ctx._heads !== steps) { const was = ctx._heads; ctx._heads = steps; if (was != null && !ctx._inDraw) setTimeout(() => { if (ctx.root.isConnected) ctx.draw(); }, 0); }
      if (v.head.dataset.cols === key) return; v.head.dataset.cols = key;
      v.head.innerHTML = steps ? s.cols.map(p => {
        const x = G.X(p);
        return `<div class="wy-colh w1-colh" style="left:${(x + 3) / G.W * 100}%;width:${(G.cw - 6) / G.W * 100}%;top:${2 / G.H * 100}%;height:${72 / G.H * 100}%"><button type="button" class="wy-step" data-c="${p}" data-d="-1" title="Take away 1 ${one(p, 1)}" aria-label="Take away 1 ${one(p, 1)}">${icon('minus')}</button>` +
          `<button type="button" class="wy-step" data-c="${p}" data-d="1" title="Add 1 ${one(p, 1)}" aria-label="Add 1 ${one(p, 1)}">${icon('plus')}</button></div>`;
      }).join('') : '';
    },
    step(ctx, p, d) {
      const s = ctx.s, c = cnt(s, p) + d;
      if (c < 0) { ctx.toast(`There are no ${one(p, 2)} to take away`); return false; }
      if (c > MAX) { ctx.toast(`That column is full (${MAX})`); return false; }
      s.n[p] = c; if (d > 0) s.col.c[p].push(null); else s.col.c[p].pop();
    },
    why(s, op, p) {
      if (op === 'up') return p + 1 > 6 ? 'There is no bigger place' : cnt(s, p) < 10 ? `You need 10 ${one(p, 2)} to exchange` : `The ${INFO(p + 1)[2]} column is full`;
      return p - 1 < -3 ? 'There is no smaller place' : !cnt(s, p) ? `There are no ${one(p, 2)} to break` : `The ${INFO(p - 1)[2]} column is too full`;
    },
    canUp: (s, p) => p + 1 <= 6 && cnt(s, p) >= 10 && cnt(s, p + 1) < MAX,
    canDown: (s, p) => p - 1 >= -3 && cnt(s, p) >= 1 && cnt(s, p - 1) <= MAX - 10,
    addCol(s, p) { if (s.cols.includes(p)) return; if (p > s.cols[0]) s.cols.unshift(p); else s.cols.push(p); s.n[p] = 0; s.col.c[p] = []; },
    // 10 counters (these first) -> 1 counter one place left; its colour is theirs when all 10 match
    up(ctx, p, want) {
      const s = ctx.s; if (!this.canUp(s, p)) { ctx.toast(this.why(s, 'up', p)); return false; }
      this.addCol(s, p + 1); this.sync(s);
      const a = s.col.c[p], ids = (want || []).filter(i => i < a.length).slice(0, 10);
      for (let i = a.length - 1; ids.length < 10 && i >= 0; i--) if (!ids.includes(i)) ids.push(i);
      const cs = ids.map(i => a[i]), same = cs.every(x => x && x === cs[0]) ? cs[0] : null;
      ids.sort((x, y) => y - x).forEach(i => a.splice(i, 1));
      s.n[p] -= 10; s.n[p + 1] = cnt(s, p + 1) + 1; s.col.c[p + 1].push(same);
      ctx.toast(`10 ${one(p, 2)} make 1 ${one(p + 1, 1)}`);
    },
    down(ctx, p, k) {
      const s = ctx.s; if (!this.canDown(s, p)) { ctx.toast(this.why(s, 'down', p)); return false; }
      this.addCol(s, p - 1); this.sync(s);
      const a = s.col.c[p], [c] = a.splice(clamp(k == null ? a.length - 1 : k, 0, a.length - 1), 1);
      s.n[p]--; s.n[p - 1] = cnt(s, p - 1) + 10; for (let i = 0; i < 10; i++) s.col.c[p - 1].push(c || null);
      ctx.toast(`1 ${one(p, 1)} makes 10 ${one(p - 1, 2)}`);
    },
    take(ctx, p, ids) { const s = ctx.s; ids.slice().sort((x, y) => y - x).forEach(i => { if (i < cnt(s, p)) { s.n[p]--; s.col.c[p].splice(i, 1); } }); },
    parts: '[data-ctr], [data-dg], [data-col]',
    partLabel: (ctx, el) => el.dataset.ctr ? `1 ${one(+el.dataset.ctr.split('_')[0], 1)} counter` : el.dataset.dg != null ? `${INFO(+el.dataset.dg)[2]} digit` : `${INFO(+el.dataset.col)[2]} column`,
    part(ctx, el) {
      const c = el.closest && el.closest('.wyt [data-ctr], .wyt [data-dg], .wyt [data-col]'); if (!c) return null;
      return c.dataset.ctr ? 'c' + c.dataset.ctr : c.dataset.dg != null ? 'd' + c.dataset.dg : 'k' + c.dataset.col;
    },
    getCol(ctx, id) { const s = ctx.s, t = id[0], r = id.slice(1); if (t === 'c') { const [p, k] = r.split('_'); return (s.col.c[p] || [])[+k] || null; } return s.col[t][r] || null; },
    setCol(ctx, id, c) {
      const s = ctx.s, t = id[0], r = id.slice(1);
      if (t === 'c') { const [p, k] = r.split('_'), a = s.col.c[p]; if (a && +k < a.length) a[+k] = c; return; }
      if (c) s.col[t][r] = c; else delete s.col[t][r];
    },
    // a tap acts at once (no pop-up): a counter or a column picks that column; a digit's ? shows it, a shown digit hides
    tap(ctx, el) {
      TK.closePops();
      const c = el.closest && el.closest('[data-ctr]'), d = el.closest && el.closest('[data-dg]'), k = el.closest && el.closest('[data-col]'), s = ctx.s;
      if (d) { const p = +d.dataset.dg; ctx.sel = { col: p }; return ctx.act(() => { const on = ctx.shown('d' + p); s.rev['d' + p] = !on; if (on) s.all = false; }); }
      const p = c ? +c.dataset.ctr.split('_')[0] : k ? +k.dataset.col : null;
      if (p != null) { ctx.sel = { col: p }; ctx.draw(); }
    },
    // pv100 / pv10 / pv1: one more counter in that place (opens the chart if it is not open)
    piece(key) {
      const p = { pv100: 2, pv10: 1, pv1: 0 }[key];
      const live = TK.live().find(c => c.def === def && c.win);
      if (!live) return TK.open(key, { k: key });
      live.act(() => { live.s.mode = 'counters'; this.addCol(live.s, p); this.sync(live.s); return this.step(live, p, 1); });
      live.toast(`1 ${one(p, 1)} added`);
      return live;
    },
    mount(ctx) {
      const { v } = ctx;
      v.head.addEventListener('click', e => { const b = e.target.closest('[data-c]'); if (b) ctx.act(() => this.step(ctx, +b.dataset.c, +b.dataset.d)); });
      if (window.ResizeObserver) { const ro = new ResizeObserver(() => this.heads(ctx)); ro.observe(v.pic); }
      const G = () => geo(ctx.s);
      const lift = (ref, on) => { const el = v.box.querySelector(`[data-ctr="${ref.p}_${ref.k}"]`); if (el) el.classList.toggle('sel', on); };
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-ctr]'); if (!c || ctx.s.mode !== 'counters') return null; const [p, k] = c.dataset.ctr.split('_').map(Number); return { p, k }; },
        lift,
        over: (ref, pnt) => {
          const s = ctx.s, g = G(), t = colAt(s, g, pnt[0], pnt[1]), out = pnt[1] > g.H + 10 || pnt[1] < -10 || t == null && (pnt[0] < 0 || pnt[0] > g.W);
          v.box.querySelectorAll('.pv-col').forEach(r => r.classList.toggle('hi', t != null && t !== ref.p && +r.dataset.col === t));
          if (out) return { text: 'Take it away' };
          if (t === ref.p + 1 || (t == null && pnt[0] < g.X(s.cols[0]))) return this.canUp(s, ref.p) ? { text: `Exchange 10 for 1 ${one(ref.p + 1, 1)}`, go: true } : { text: this.why(s, 'up', ref.p) };
          if (t === ref.p - 1 || (t == null && pnt[0] > g.W - 10)) return this.canDown(s, ref.p) ? { text: `Break into 10 ${one(ref.p - 1, 2)}`, go: true } : { text: this.why(s, 'down', ref.p) };
          return { text: `1 ${one(ref.p, 1)}` };
        },
        drop: (ref, pnt) => {
          const s = ctx.s, g = G(), t = colAt(s, g, pnt[0], pnt[1]);
          if (pnt[1] > g.H + 10 || pnt[1] < -10 || (t == null && (pnt[0] < -20 || pnt[0] > g.W + 20))) return ctx.act(() => this.take(ctx, ref.p, [ref.k]));
          if (t === ref.p + 1 || (t == null && pnt[0] < g.X(s.cols[0]))) return ctx.act(() => this.up(ctx, ref.p, [ref.k]));
          if (t === ref.p - 1 || (t == null && pnt[0] > g.W - 10)) return ctx.act(() => this.down(ctx, ref.p, ref.k));
          ctx.draw();
        },
        ring: (ids, rect, e) => {
          const s = ctx.s, p = this._ringP; if (p == null) return ctx.draw();
          if (ids.length >= 10 && this.canUp(s, p)) return ctx.act(() => this.up(ctx, p, ids));
          ctx.sel = { col: p }; ctx.draw(); void e;
        },
        inside: r => {
          const s = ctx.s, g = G(); if (s.mode !== 'counters') return [];
          const p = colAt(s, g, r[0] + Math.min(r[2], 30), r[1] + 4); this._ringP = p; if (p == null) return [];
          const ids = [];
          for (let k = 0; k < cnt(s, p); k++) { const [cx, cy] = g.at(p, k), inn = W1.inRect(r, cx, cy); const el = v.box.querySelector(`[data-ctr="${p}_${k}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(k); }
          return ids;
        },
        good: ids => ids.length >= 10,
      });
    },
    ctrC(ctx, p, k) { const g = geo(ctx.s), [x, y] = g.at(p, k); return P2S(ctx, x, y); },
    help: [
      { demo: 'step', say: 'Tap + or − above a column to add or take away a counter.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-step[data-d="1"]') || def.ctrC(ctx, ctx.s.cols[ctx.s.cols.length - 1], 0)] }) },
      { demo: 'drag', say: 'Drag a counter one column left to exchange 10 for 1. Right breaks it into 10.', show: ctx => { const s = ctx.s, p = s.cols.find(q => cnt(s, q)) ?? s.cols[s.cols.length - 1], g = geo(s); return { pts: [def.ctrC(ctx, p, 0), P2S(ctx, g.X(p) - g.cw * 0.2, g.by + 40), P2S(ctx, g.X(p) - g.cw * 0.5, g.by + 60)] }; } },
      { demo: 'circle', say: 'Draw a ring around 10 counters. They make 1 of the next place.', show: ctx => { const s = ctx.s, p = s.cols[s.cols.length - 1], g = geo(s); return { pts: ellipse(ctx, g.X(p) + g.cw / 2, g.by + 110, g.cw * 0.5, 110) }; } },
      { demo: 'tap', say: 'Tap a column, then Exchange 10 for 1 or Break 1 into 10.', show: ctx => { const s = ctx.s, p = s.cols.find(q => cnt(s, q)) ?? s.cols[0], g = geo(s); return { tap: true, pts: [cnt(s, p) && s.mode === 'counters' ? def.ctrC(ctx, p, 0) : P2S(ctx, g.X(p) + g.cw / 2, g.by + 30)] }; } },
      { demo: 'field', say: 'Tap a ? to see the digit or the number.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]') || elC(ctx, '[data-dg]')] }) },
    ],
    tips: ['Ask "How many tens make 1 hundred?" before a student drags 10 tens to the Hundreds, then let them check.',
      'Counters mode is the concrete step; switch to Digits to read the same number as digit cards.',
      'Keep the digits hidden (?) and ask students to count each column first; 👁 shows them all.',
      'Ringing 10 counters is the same move as exchanging 10 real counters for 1.',
      'The gear adds thousands (Bigger places) or decimal places (Smaller places); counters are never lost.'],
    coach: [
      { at: ctx => { const s = ctx.s, g = geo(s), p = s.cols[s.cols.length - 1]; return R2S(ctx, g.X(p), g.by, g.cw, Math.min(g.bodyH, 160)); }, say: 'Tap a column, then use the buttons under the chart.', side: 'above' },
      { at: ctx => { const s = ctx.s, g = geo(s), p = s.cols[Math.max(0, s.cols.length - 2)]; return R2S(ctx, g.X(p), g.by, g.cw * 2, 120); }, say: 'Drag a counter one column left to exchange 10 for 1.', side: 'above' },
      HELPBTN],
    geo, valueTxt, cnt, pvParse,
  };
  TK.again(def); (TK.againQ || []).splice(0).forEach(TK.again);      // the tools that loaded before this one
  TK.define(def);
})();
