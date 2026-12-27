/* Kit tool: numeralwrite (Write a number). New tool (Job 3, 13 Dec; design: Fable 5.2 brief).
   What it does: shows an amount (counters in ten frames) and a big writing box with handwriting lines. The class counts, then
   writes the number with a finger, on its own or over a dotted number with a green start dot and arrows.
   Why it was made: 191 K and Pre-K lesson set-ups named numeralwrite (count, then write the number) and no tool did it.
   Set-up (as the lessons write it): { n: 0 to 20, show_amount: true }.
   Touch (Try it): write with a finger in the box (blue ink); Trace shows the dotted number (and hides it again); Clear wipes the ink.
   The answer (the number) stays a "?" until it is tapped or Show me ends. There is no marking: the teacher looks at the writing.
   Show me: count the counters; write the number stroke by stroke (the stroke draws itself); the number in blue; Why and Class echo.
   The number shapes are school print: an open 4, a plain 1, a 7 with no bar, a 9 with a straight line. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size, clamp } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0', C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f', GREEN = '#22a559';
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const B = x => `<b>${esc(x)}</b>`;
  const WORD = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty'];
  // each digit's strokes in a 100 x 160 box (start at the path's first point), and the words for each stroke
  const D = {
    0: [['M50 10 C 18 10, 10 55, 10 80 C 10 125, 28 150, 50 150 C 74 150, 90 122, 90 80 C 90 40, 78 10, 50 10', 'Start at the top. Go around to the left and back up to the top.']],
    1: [['M50 10 V150', 'Start at the top. Draw a line straight down.']],
    2: [['M14 46 C 14 14, 86 8, 86 48 C 86 82, 42 110, 12 150 H90', 'Start at the top. Curve around, slant down, then go across.']],
    3: [['M16 28 C 40 2, 88 10, 84 44 C 80 70, 58 78, 42 78 C 70 78, 92 96, 88 120 C 82 156, 30 158, 12 134', 'Start at the top. Curve around to the middle. Curve around again.']],
    4: [['M62 10 L12 104 H92', 'Start at the top. Go down, then across.'], ['M68 58 V150', 'Lift. Draw a long line down.']],
    5: [['M20 12 V70 C 40 54, 86 60, 86 102 C 86 146, 36 156, 14 134', 'Start at the top. Go down. Curve around.'], ['M20 12 H86', 'Lift. Draw the top line.']],
    6: [['M76 14 C 40 20, 14 60, 14 108 C 14 140, 34 152, 52 152 C 76 152, 88 134, 88 112 C 88 88, 70 76, 52 76 C 34 76, 20 88, 15 106', 'Start at the top. Curve down and around. Close the loop.']],
    7: [['M12 12 H88 L38 150', 'Start at the top. Go across, then slant down.']],
    8: [['M82 32 C 76 4, 20 4, 20 38 C 20 70, 86 84, 86 118 C 86 152, 14 152, 14 118 C 14 84, 82 70, 82 38', 'Start at the top. Make an S. Go back up to the top.']],
    9: [['M84 44 C 84 12, 18 12, 18 44 C 18 74, 84 76, 84 44 V150', 'Start at the top. Make a circle. Then a straight line down.']],
  };
  const W = 600, AH = 196, BY = 214, BH = 300, H = BY + BH + 12;
  // the writing box: one place a digit, each 100 x 160 drawn at scale k
  function box(n) { const ds = String(n).split('').map(Number), k = 1.6, dw = 100 * k, gap = 30, tw = ds.length * dw + (ds.length - 1) * gap; return { ds, k, dw, x0: (W - tw) / 2, y0: BY + (BH - 160 * k) / 2, gap }; }
  const digitAt = (b, j) => b.x0 + j * (b.dw + b.gap);

  const def = {
    key: 'numeralwrite', title: 'Write a number', icon: '✍️', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-write', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.5, 720),
    init(cfg) { const n = clamp(parseInt(cfg && cfg.n, 10) || 0, 0, 20); return { n, amt: !cfg || cfg.show_amount !== false, guide: false, wink: [], drawn: 0, rev: {}, lit: 0, cnt: 0 }; },
    fix(ctx) { const s = ctx.s; s.wink = s.wink || []; s.rev = s.rev || {}; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    read(ctx) { return [{ k: 'n', label: 'How many?', val: String(ctx.s.n), big: true }]; },
    controls(ctx) {
      const s = ctx.s;
      return [
        { t: 'btn', k: 'trace', label: 'Trace: show the dotted number', html: 'Trace', ic: 'pen', on: !!s.guide, run: () => { s.guide = !s.guide; if (s.guide) s.rev.n = true; } },
        { t: 'btn', k: 'clear', label: 'Clear the writing', ic: 'rotate-ccw', clear: true, run: () => { s.wink = []; } },
      ];
    },
    shows(ctx) { const s = ctx.s, out = []; if (ctx.shown('n') || s.guide || s.drawn) out.push(String(s.n)); for (let k = 1; k <= s.cnt; k++) out.push(String(k)); return out; },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx) {
      const s0 = JSON.parse(ctx.start || 'null'); if (!s0) return null;
      const n = s0.n, b = box(n), strokes = [];
      b.ds.forEach((d, j) => D[d].forEach((st, k) => strokes.push({ j, d, say: st[1], first: k === 0 })));
      const cnt = n === 0 ? 'There are no counters. None is zero.' : n <= 10 ? `Count the counters: ${Array.from({ length: n }, (_, k) => k + 1).join(', ')}.` : `Count: a full ten frame is 10. Then ${n - 10} more. That is 1 ten and ${n - 10} ones.`;
      const steps = [{ say: cnt, run: S => { S.lit = 1; S.cnt = n; } }];
      strokes.forEach((st, i) => steps.push({
        say: (b.ds.length > 1 && st.first ? (st.j === 0 ? 'Write the 1 first. ' : `Then write the ${st.d}. `) : '') + st.say,
        run: S => { S.lit = 0; S.drawn = i + 1; }, anim: c => def.drawAnim(c, i),
      }));
      const why = n === 0 ? 'There are none, so we write 0.' : n > 10 ? `1 ten and ${n - 10} ones is ${n}.` : `There are ${n} counters, so we write ${n}.`;
      steps.push({ say: `This is ${SP('a', n)}: ${esc(WORD[n])}.` + TK.EQ.end(why, `${B(n)} counters. We write ${B(n)}.`), run: S => { S.drawn = strokes.length; S.rev.n = true; S.done = true; } });
      return { eq: d => `<span class="eq-op">How many?</span>${TK.EQ.a(n, d)}`, steps, hint: 'Count. Then write the number with your finger.', hidden: true };
    },
    // the stroke draws itself (Show me)
    drawAnim(ctx, i) {
      const el = ctx.v.box.querySelector(`[data-stroke="${i}"]`); if (!el || !el.getTotalLength || !el.animate) return null;
      const L = el.getTotalLength(); el.style.strokeDasharray = L;
      const a = el.animate([{ strokeDashoffset: L }, { strokeDashoffset: 0 }], { duration: 1400, easing: 'ease-in-out', fill: 'backwards' });
      return { stop() { try { a.finish(); } catch (e) { /* */ } } };
    },
    draw(ctx) {
      const s = ctx.s, b = box(s.n), show = ctx.shown('n') || s.all;
      let g = '';
      // the amount: counters in ten frames (yellow; the second frame's extra ones orange)
      if (s.amt) {
        const frames = s.n > 10 ? 2 : 1, cw = 50, fw = cw * 5, gap = 30, x0 = (W - frames * fw - (frames - 1) * gap) / 2, y0 = 40;
        g += `<rect x="6" y="6" width="${W - 12}" height="${AH - 12}" rx="18" fill="${s.lit ? C_Y : '#f7f9fb'}" stroke="${s.lit ? C_YB : '#e1e6ec'}" stroke-width="3"/>`;
        const SC = window.AwsajSlide && window.AwsajSlide.hue ? window.AwsajSlide.hue() : '', SI = SC && window.AwsajSlide.light(SC) < .55 ? '#fff' : INK;      // the slide's counters have one color
        let k = 0;
        for (let f = 0; f < frames; f++) {
          const fx = x0 + f * (fw + gap);
          g += `<rect x="${fx}" y="${y0}" width="${fw}" height="${cw * 2}" fill="#fff" stroke="${INK}" stroke-width="3"/>` +
            [1, 2, 3, 4].map(c => `<path d="M${fx + c * cw} ${y0} v${cw * 2}" stroke="${INK}" stroke-width="2"/>`).join('') + `<path d="M${fx} ${y0 + cw} h${fw}" stroke="${INK}" stroke-width="2"/>`;
          for (let c = 0; c < 10 && k < s.n; c++, k++) {
            const cx = fx + (c % 5) * cw + cw / 2, cy = y0 + Math.floor(c / 5) * cw + cw / 2, o = f === 1;
            g += `<circle cx="${cx}" cy="${cy}" r="${cw * 0.36}" fill="${SC || (o ? C_O : '#f5c518')}" stroke="${SC ? INK : o ? C_OB : C_YB}" stroke-width="3"/>`;
            if (s.cnt && k < s.cnt && s.n <= 10) g += `<text x="${cx}" y="${cy + 8}" text-anchor="middle" font-size="22" font-weight="800" fill="${SI}">${k + 1}</text>`;
          }
        }
        if (s.n === 0) g += `<text x="${W / 2}" y="${y0 + cw * 2 + 40}" text-anchor="middle" font-size="22" font-weight="700" fill="${GREY}">no counters</text>`;
      }
      // the writing box: top line, dashed middle line, base line
      const top = b.y0, base = b.y0 + 160 * b.k, mid = (top + base) / 2;
      g += `<rect data-wbox="1" x="6" y="${BY}" width="${W - 12}" height="${BH}" rx="18" fill="#fff" stroke="#c9ced6" stroke-width="3"/>` +
        `<path d="M24 ${top} H${W - 24}" stroke="#9cc3ef" stroke-width="3"/><path d="M24 ${mid} H${W - 24}" stroke="#9cc3ef" stroke-width="3" stroke-dasharray="12 10"/><path d="M24 ${base} H${W - 24}" stroke="#d64545" stroke-width="3"/>`;
      // the dotted number to trace (with a green start dot and a small arrow on each stroke), or the strokes Show me has drawn
      let i = 0;
      b.ds.forEach((d, j) => {
        const tx = digitAt(b, j);
        D[d].forEach((st, k) => {
          const tr = `transform="translate(${tx} ${b.y0}) scale(${b.k})"`;
          if (s.guide || ctx.mode === 'show') g += `<path d="${st[0]}" ${tr} fill="none" stroke="#b9c2cc" stroke-width="${7 / b.k * 1.3}" stroke-linecap="round" stroke-dasharray="${2 / b.k} ${9 / b.k}"/>`;
          if (s.guide && i >= (s.drawn || 0)) { const m = st[0].match(/M(\d+) (\d+)/); g += `<circle cx="${tx + m[1] * b.k}" cy="${b.y0 + m[2] * b.k}" r="13" fill="${GREEN}"/><text x="${tx + m[1] * b.k}" y="${b.y0 + m[2] * b.k + 6}" text-anchor="middle" font-size="16" font-weight="800" fill="#fff">${k + 1}</text>`; }
          if (i < (s.drawn || 0)) g += `<path data-stroke="${i}" d="${st[0]}" ${tr} fill="none" stroke="${s.done || s.all ? BLUE : INK}" stroke-width="${16 / b.k}" stroke-linecap="round" stroke-linejoin="round"/>`;
          i++;
        });
      });
      // the class's writing (finger ink)
      s.wink.forEach(p => { if (p.length > 1) g += `<path d="M${p.map(q => q.join(' ')).join(' L')}" fill="none" stroke="${BLUE}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" pointer-events="none"/>`; });
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Write a number${show ? ': ' + s.n : ''}" style="touch-action:none">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-wbox]',
    partLabel: () => 'Write here with your finger',
    tap() { },
    // finger ink in the writing box: one stroke a press (one finger; a second touch is ignored)
    mount(ctx) {
      const v = ctx.v; let cur = null, pid = null;
      const pt = e => { const svg = ctx.svg(); if (!svg) return null; const r = svg.getBoundingClientRect(), sc = W / r.width; return [Math.round((e.clientX - r.left) * sc), Math.round((e.clientY - r.top) * sc)]; };
      v.box.addEventListener('pointerdown', e => {
        if (pid != null || e.button) return; const p = pt(e); if (!p || p[1] < BY || p[1] > BY + BH) return;
        pid = e.pointerId; v.box.setPointerCapture(e.pointerId); ctx.save(); if (ctx.mode === 'show') ctx.mode = 'try';
        cur = [p]; ctx.s.wink.push(cur); e.preventDefault();
      });
      v.box.addEventListener('pointermove', e => { if (e.pointerId !== pid || !cur) return; const p = pt(e); const q = cur[cur.length - 1]; if (p && Math.hypot(p[0] - q[0], p[1] - q[1]) > 3) { cur.push([p[0], clamp(p[1], BY, BY + BH)]); ctx.draw(); } });
      const end = e => { if (e.pointerId !== pid) return; pid = null; if (cur && cur.length < 2) ctx.s.wink.pop(); cur = null; ctx.draw(); };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', end);
    },
    summary: ctx => ({ n: ctx.s.n, strokes: ctx.s.wink.length, guide: ctx.s.guide }),
    help: [{ demo: 'tap', say: 'Write the number with your finger. Tap Trace to see the dotted number.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Count the counters together first. Then say the number word.', 'Start at the green dot. Say the stroke words as you write.'],
    coach: [HELPBTN],
    box, D,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { numeralwrite: ['✍️ Write a number', c => TK.open('numeralwrite', c)] });
})();
