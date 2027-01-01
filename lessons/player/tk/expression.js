/* Kit tool: expression (Expression steps). New tool (Job 3, 13 Dec; design: Fable 5.2 brief). G5 order of operations.
   What it does: writes an expression and works it one step a line: the brackets from the inside out, then multiply and divide
   (left to right), then add and subtract (left to right). The part being worked is yellow; its value drops into the next line in
   orange; the answer is blue.
   Why it was made: 21 G5 set-ups (2 in the lessons, 19 more waiting in PR 41's best_fixes_pending.json) name expression, and no
   tool showed the order of the steps.
   Set-up (as the lessons write it): { expr: '{20 − [2 × (3 + 1)]} ÷ 4', steps: true, model: true }.
   Touch (Try it): tap the sign of the step to do next. The right sign: the step is done and a new line drops in. Another sign: a
   short hint ("Brackets first.", "Multiply or divide first.", "Left to right."). No keypad: the class says the value, the tool
   checks the order. Show me: one step a line; the last line is the answer in blue; Why and Class echo. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#9aa3ad', C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f';
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const B = x => `<b>${esc(x)}</b>`;
  const OPN = { '+': '+', '-': '−', '−': '−', '–': '−', '×': '×', 'x': '×', '*': '×', '÷': '÷', '/': '÷' };
  const OPEN = '([{', CLOSE = ')]}';
  const fmt = v => { const r = Math.round(v * 1000) / 1000; const [i, d] = String(Math.abs(r)).split('.'); return (r < 0 ? '−' : '') + i.replace(/\B(?=(\d{3})+(?!\d))/g, ',') + (d ? '.' + d : ''); };
  function lex(str) {
    const t = [], s = String(str || '').replace(/\s+/g, ' ');
    for (let i = 0; i < s.length;) {
      const c = s[i];
      if (c === ' ') { i++; continue; }
      const m = s.slice(i).match(/^\d{1,3}(?:,\d{3})+(?:\.\d+)?|^\d+(?:\.\d+)?/);
      if (m) { t.push({ t: 'n', v: parseFloat(m[0].replace(/,/g, '')) }); i += m[0].length; continue; }
      if (OPN[c]) { t.push({ t: 'o', v: OPN[c] }); i++; continue; }
      if (OPEN.includes(c)) { t.push({ t: '(', v: c }); i++; continue; }
      if (CLOSE.includes(c)) { t.push({ t: ')', v: c }); i++; continue; }
      if (c === '=') break;
      return null;
    }
    return t.length ? t : null;
  }
  const calc = (a, o, b) => o === '+' ? a + b : o === '−' ? a - b : o === '×' ? a * b : b ? a / b : NaN;
  // one step: the innermost bracket (or the whole line), its first × / ÷, else its first + / −
  function step(T) {
    let o = -1, c = T.length;
    for (let i = 0; i < T.length; i++) { if (T[i].t === '(') o = i; if (T[i].t === ')') { c = i; break; } }
    if (c < T.length && o < 0) return null;
    const lo = o + 1, hi = c;
    let k = -1;
    for (let i = lo; i < hi; i++) if (T[i].t === 'o' && (T[i].v === '×' || T[i].v === '÷')) { k = i; break; }
    if (k < 0) for (let i = lo; i < hi; i++) if (T[i].t === 'o') { k = i; break; }
    if (k < 0 || !T[k - 1] || !T[k + 1] || T[k - 1].t !== 'n' || T[k + 1].t !== 'n') return null;
    const v = calc(T[k - 1].v, T[k].v, T[k + 1].v);
    if (!Number.isFinite(v) || v < 0 || Math.abs(v * 1000 - Math.round(v * 1000)) > 1e-6) return null;
    const F = { t: 'n', v }; let N = T.slice(0, k - 1).concat([F], T.slice(k + 2));
    const inBr = o >= 0, j = k - 1;
    // a bracket with one number left: the brackets go
    if (inBr && N[j - 1] && N[j - 1].t === '(' && N[j + 1] && N[j + 1].t === ')') N = N.slice(0, j - 1).concat([N[j]], N.slice(j + 2));
    return { k, a: T[k - 1].v, op: T[k].v, b: T[k + 1].v, v, inBr, N: N.map(x => ({ t: x.t, v: x.v, fresh: x === F || undefined })) };
  }
  function solve(T) {
    const lines = [T.map(x => Object.assign({}, x))], did = [];
    for (let g = 0; g < 12; g++) {
      const L = lines[lines.length - 1];
      if (L.length === 1 && L[0].t === 'n') return { lines, did };
      const s = step(L); if (!s) return null;
      did.push(s); lines.push(s.N);
    }
    return null;
  }
  const text = L => L.map(x => x.t === 'n' ? fmt(x.v) : x.v).join(' ').replace(/([([{]) /g, '$1').replace(/ ([)\]}])/g, '$1');

  const W = 680;
  // one move of the Show me on the shared motion kit (tk/motion.js): it waits, then plays
  const seqOf = svg => { const M = window.AwsajMotion; if (!svg || !M || !Element.prototype.animate) return null; const q = M.seq(svg); let n = 0;
    return { go: (el, kf, delay, dur, ease) => { if (!el) return; n++; const T = delay + dur, e = ease || 'cubic-bezier(.3,.7,.25,1)'; q.to(el, [Object.assign({}, kf[0], { offset: 0 })].concat(kf.map((k, i) => Object.assign({ easing: e }, k, { offset: (delay + dur * (k.offset != null ? k.offset : i / (kf.length - 1))) / T }))), { ms: T, with: true }); }, play: () => n ? q.play() : null }; };
  const FADE = [{ opacity: 0 }, { opacity: 1 }];
  const def = {
    key: 'expression', title: 'Expression steps', icon: '🧮', place: 'tab', kit: 'Number', headH: 0, winId: 'p-expr', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.55, 900),
    init(cfg) {
      const T = lex(cfg && cfg.expr) || lex('5 + 3 × 4'), sol = solve(T);
      return { expr: text(T), T, sol, k: 0, rev: {}, lit: -1, bad: -1, model: !!(cfg && cfg.model), layers: cfg && cfg.layers != null ? !!cfg.layers : /[\[{]/.test(text(T)) };  // Tim 13 Dec: colour ( ) [ ] { } like the slides when there are layers
    },
    fix(ctx) { ctx.s.rev = ctx.s.rev || {}; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    read(ctx) { const s = ctx.s; return s.sol ? [{ k: 'v', label: 'The answer', val: fmt(s.sol.lines[s.sol.lines.length - 1][0].v), big: true }] : []; },
    controls(ctx) {
      const s = ctx.s;
      return [{ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { s.k = 0; s.lit = -1; s.bad = -1; s.all = false; } }];
    },
    shows(ctx) { const s = ctx.s, out = [s.expr]; if (!s.sol) return out; s.sol.did.slice(0, s.all ? s.sol.did.length : s.k).forEach(d => out.push(fmt(d.v))); return out; },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx, P) {
      const s0 = JSON.parse(ctx.start || 'null'); if (!s0 || !s0.sol) return null;
      if (/^draw (?:brackets|parentheses)/i.test(String((P && P.text) || '').trim())) return null;      // the brackets are the answer: this line has none yet
      const D = s0.sol.did, ans = D.length ? D[D.length - 1].v : s0.sol.lines[0][0].v, hasBr = s0.T.some(x => x.t === '('), mixed = D.some(d => !d.inBr && (d.op === '×' || d.op === '÷')) && D.some(d => d.op === '+' || d.op === '−');
      const addLeft = i => s0.sol.lines[i].some(x => x.t === 'o' && (x.v === '+' || x.v === '−'));
      const sq = /\[/.test(String((ctx.loaded || {}).expr || '')), lead = (d, i) => d.inBr ? (sq && i && D[i - 1].inBr ? 'Brackets next' : 'Parentheses first') : (d.op === '×' || d.op === '÷') && addLeft(i) ? (d.op === '×' ? 'Multiply before you add or subtract' : 'Divide before you add or subtract') : d.op === '+' ? 'Now add' : d.op === '−' ? 'Now subtract' : d.op === '×' ? 'Now multiply' : 'Now divide';
      const steps = [{ say: hasBr ? 'Look for parentheses. Do the inside ones first.' : mixed ? 'No parentheses. Multiply and divide first, left to right.' : 'Work left to right.', run: S => { S.lit = 0; }, anim: c => def.line(c, 0) }];
      D.forEach((d, i) => {
        const last = i === D.length - 1, eqs = `${fmt(d.a)} ${d.op} ${fmt(d.b)} = ${last ? SP('a', fmt(d.v)) : SP('o', fmt(d.v))}`;
        const why = hasBr ? 'We work from the inside parentheses out.' : mixed ? 'We multiply and divide before we add and subtract.' : 'The same kind of step goes left to right.';
        const echo = (hasBr ? 'Parentheses first. Then the rest. ' : mixed ? 'Multiply first. Then add or subtract. ' : 'Left to right. ') + `The answer is ${B(fmt(ans))}.`;
        steps.push({ say: `${lead(d, i)}: ${eqs}.` + (last ? TK.EQ.end(why, echo) : ''), run: S => { S.k = i + 1; S.lit = i + 1 < D.length ? i + 1 : -1; }, anim: c => def.line(c, i + 1) });
      });
      // Try it: the student taps the sign of the part to do first; then each step's value is a box
      if (D.length > 1) steps[0].try = { move: true, ask: 'Which part do we do first? Tap its sign.', start: S => { S.lit = -1; S.k = 0; S.cm = { t: 'sign', pk: -1 }; },
        check: S => { const i = S.cm.pk; if (i < 0) return 'Tap a sign.'; const d = D[0], L = s0.sol.lines[0]; if (i === d.k) return true; let n = 0; for (let j = 0; j < i; j++) n += L[j].t === '(' ? 1 : L[j].t === ')' ? -1 : 0;
          return d.inBr && !n ? 'Look for parentheses.' : d.inBr && n && L.slice(0, d.k).filter(x => x.t === '(').length - L.slice(0, d.k).filter(x => x.t === ')').length > n ? 'Look at the inside parentheses.' : (d.op === '×' || d.op === '÷') && (L[i].v === '+' || L[i].v === '−') ? '× and ÷ come before + and −.' : 'Work left to right.'; } };
      return { eq: dn => `<span class="eq-op">${esc(s0.expr)} =</span>${TK.EQ.a(fmt(ans), dn)}`, steps, hint: 'Tap the sign of the step to do first.', hidden: true };
    },
    // Show me: the 2 numbers of this step slide down and become 1 number; the rest of the line comes down with them
    line(ctx, r) {
      const svg = ctx.svg(), mq = seqOf(svg), L = svg && svg.querySelector(`[data-ln="${r}"]`); if (!mq || !L) return null;
      const h = +L.dataset.h || 60, old = [...L.children].filter(e => !e.dataset.fr), fr = [...L.children].filter(e => e.dataset.fr);
      if (!r) { old.forEach((e, k) => mq.go(e, FADE, k * 90, 300)); return mq.play(); }
      old.forEach(e => mq.go(e, [{ opacity: 0, transform: `translate(0px,${-h}px)` }, { opacity: 1, transform: 'none' }], 0, 800));
      fr.forEach(e => mq.go(e, [{ opacity: 0, transform: 'translate(0px,-16px)' }, { opacity: 1, transform: 'none' }], old.length ? 900 : 100, 500));
      return mq.play();
    },
    draw(ctx) {
      const s = ctx.s;
      if (!s.sol) { ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} 160" xmlns="${NS}"><text x="${W / 2}" y="90" text-anchor="middle" font-size="30" font-weight="800" fill="${INK}">${esc(s.expr)}</text></svg>`; return size(ctx, W, 160); }
      const L = s.sol.lines, n = Math.min(L.length, (s.all ? L.length - 1 : s.k) + 1), maxC = Math.max(...L.map(l => text(l).length));
      const fs = Math.max(26, Math.min(52, (W - 40) / (maxC * 0.6))), lh = fs * 1.75, H = 30 + L.length * lh + 20;
      const C = window.AwsajCount, tm = !!(C && C.moving(ctx)); if (!tm) delete s.cm; else C.taps(ctx, a => { s.cm.pk = +a.slice(1); });
      let g = '';
      for (let r = 0; r < n; r++) {
        const line = L[r], cur = r === n - 1, done = r === L.length - 1, old = !cur;
        // the tokens, centred; spaces between (none just inside a bracket)
        const parts = line.map((x, i) => ({ x, i, s: x.t === 'n' ? fmt(x.v) : x.v }));
        const gapAfter = i => line[i].t === '(' || (line[i + 1] && line[i + 1].t === ')') ? 0.06 : 0.32;
        const wOf = p => p.x.t === '(' || p.x.t === ')' ? fs * 0.36 : p.x.t === 'o' ? fs * 0.62 : p.s.length * fs * 0.6;
        const tot = parts.reduce((a, p, i) => a + wOf(p) + (i < parts.length - 1 ? gapAfter(i) * fs : 0), 0);
        let x = (W - tot) / 2; const y = 30 + r * lh + fs;
        const D = s.sol.did[r], pk = tm ? s.cm.pk : -1, nb = i => line[i] && line[i].t === 'n', hl = tm ? pk >= 0 ? nb(pk - 1) && nb(pk + 1) ? [pk - 1, pk + 1] : null : null : cur && D && (s.lit === r || ctx.mode !== 'show') ? [D.k - 1, D.k + 1] : null;
        g += `<g data-ln="${r}" data-h="${lh}">`;
        parts.forEach((p, i) => {
          const w = wOf(p), inHl = hl && i >= hl[0] && i <= hl[1];
          if (inHl && i === hl[0]) { const ww = parts.slice(hl[0], hl[1] + 1).reduce((a, q, j) => a + wOf(q) + (j < 2 ? gapAfter(hl[0] + j) * fs : 0), 0); g += `<rect x="${x - 8}" y="${y - fs * 0.92}" width="${ww + 16}" height="${fs * 1.22}" rx="12" fill="${C_Y}" stroke="${C_YB}" stroke-width="3"/>`; }
          const fresh = p.x.fresh && r > 0, LAYER = { '(': '#2f6fd1', ')': '#2f6fd1', '[': '#2e8b3a', ']': '#2e8b3a', '{': '#8e44ad', '}': '#8e44ad' };
          const fill = done && line.length === 1 ? BLUE : s.layers && LAYER[p.s] ? LAYER[p.s] : old ? GREY : fresh ? C_OB : INK;
          if (fresh && !done) g += `<rect data-fr="1" x="${x - 6}" y="${y - fs * 0.92}" width="${w + 12}" height="${fs * 1.22}" rx="10" fill="${C_O}" opacity="${old ? 0.4 : 1}"/>`;
          if (done && line.length === 1) g += `<rect data-fr="1" x="${x - 10}" y="${y - fs * 0.95}" width="${w + 20}" height="${fs * 1.3}" rx="12" fill="#fff" stroke="${BLUE}" stroke-width="4"/>`;
          g += `<text ${fresh || (done && line.length === 1) ? 'data-fr="1" ' : ''}${p.x.t === 'o' && cur ? `data-op="${i}" ` : ''}x="${x + w / 2}" y="${y}" text-anchor="middle" font-size="${fs}" font-weight="800" fill="${s.bad === i && cur ? '#c0392b' : fill}" font-family="Lexend, Andika, sans-serif">${esc(p.s)}</text>`;
          if (tm && p.x.t === 'o' && cur) g += C.hit('o' + i, x + w / 2 - fs * 0.5, y - fs * 0.98, fs, fs * 1.32, { r: 14, l: 'This part first', bare: false }).replace('<rect', `<rect x="${x + w / 2 - fs * 0.78}" y="${y - fs * 1.5}" width="${fs * 1.56}" height="${fs * 2.4}" fill="transparent"/><rect`).replace('stroke-width="5"', `stroke-width="${i === pk ? 5 : 3}"`).replace(/ stroke-dasharray="[^"]*"/, m => i === pk ? '' : m);
          else if (p.x.t === 'o' && cur && ctx.mode !== 'show') g += `<rect data-op="${i}" class="w2-hit" x="${x - fs * 0.35}" y="${y - fs}" width="${w + fs * 0.7}" height="${fs * 1.4}" fill="transparent"/>`;
          x += w + (i < parts.length - 1 ? gapAfter(i) * fs : 0);
        });
        g += '</g>';
        if (r > 0) g += `<text x="20" y="${y}" font-size="${fs * 0.8}" font-weight="800" fill="${old ? GREY : INK}">=</text>`;
      }
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Expression steps: ${esc(s.expr)}">${g}</svg>`;
      size(ctx, W, H);
    },
    // taps on the picture reach def.tap through the shared touch frame
    mount(ctx) { if (window.AwsajW1 && window.AwsajW1.gestures) window.AwsajW1.gestures(ctx, { noRing: () => true }); },
    parts: '[data-op]',
    partLabel: () => 'Tap: do this step',
    tap(ctx, el) {
      const s = ctx.s, o = el.closest && el.closest('[data-op]'); if (!o || !s.sol) return;
      const D = s.sol.did[s.k]; if (!D) return;
      const i = +o.dataset.op;
      if (i === D.k) return ctx.act(() => { s.k++; s.bad = -1; });
      const L = s.sol.lines[s.k], tk = L[i], inBr = (() => { let d = 0; for (let j = 0; j < i; j++) { if (L[j].t === '(') d++; if (L[j].t === ')') d--; } return d > 0; })();
      const hint = D.inBr && !inBr ? 'Parentheses first.' : (D.op === '×' || D.op === '÷') && (tk.v === '+' || tk.v === '−') ? 'Multiply or divide first.' : 'Left to right.';
      s.bad = i; ctx.draw(); ctx.toast(hint); setTimeout(() => { if (s.bad === i) { s.bad = -1; ctx.draw(); } }, 900);
    },
    summary: ctx => ({ expr: ctx.s.expr, k: ctx.s.k }),
    help: [{ demo: 'tap', say: 'Tap the sign of the step to do first.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Ask "Which part do we do first? Why?" before each tap.', 'Same kind of step: left to right.'],
    coach: [HELPBTN],
    lex, solve, step,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { expression: ['🧮 Expression steps', c => TK.open('expression', c)] });
})();
