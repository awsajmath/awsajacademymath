/* Kit tool: roman (Roman numerals). New tool (Job 3, 13 Dec; design: Fable 5.2 brief). New key: roman.
   What it does: builds a Roman numeral from I V X L C D M tiles, or reads one. Each place value is its own group (thousands,
   hundreds, tens, ones) with its value under it; a pair like IV or XC is joined as one group, so nobody reads IV as 1 + 5.
   Why it was made: 3 lessons teach Roman numerals (g2 to 12, g3, g4 to 1,000) and no tool showed them.
   Set-up: { n: 24, mode: 'build' | 'read', max: 12 | 100 | 1000 } (max sets the tiles: I V X; + L C; + D M).
   Touch (Try it): tap a tile in the bank = it goes on the end of the row; tap a tile in the row = it comes off. The value
   is a "?" until tapped. A row that breaks the rules (IIII, VV, IL) gets a short hint, never a blue answer.
   Show me: split the number by place value, one group a step (yellow, then orange), then the whole numeral in blue. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size, clamp } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0', C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f';
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const B = x => `<b>${esc(x)}</b>`;
  const VAL = { I: 1, V: 5, X: 10, L: 50, C: 100, D: 500, M: 1000 };
  const PLACE = [[1000, 'M', '', ''], [100, 'C', 'D', 'M'], [10, 'X', 'L', 'C'], [1, 'I', 'V', 'X']];
  // one place's digit as letters (place value, never "take away the biggest tile")
  function digit(d, one, five, ten) { return ['', one, one + one, one + one + one, one + five, five, five + one, five + one + one, five + one + one + one, one + ten][d]; }
  function groups(n) { const out = []; PLACE.forEach(([p, a, b, c]) => { const d = Math.floor(n / p) % 10; if (d && !(p === 1000 && d > 3)) out.push({ p, d, v: d * p, s: p === 1000 ? 'M'.repeat(d) : digit(d, a, b, c) }); }); return out; }
  const toRoman = n => groups(n).map(g => g.s).join('');
  function fromRoman(s) { let t = 0; for (let i = 0; i < s.length; i++) { const a = VAL[s[i]], b = VAL[s[i + 1]] || 0; t += a < b ? -a : a; } return t; }
  const fmt = v => String(v).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  const ONES = ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
  const TENS = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
  function words(n) { if (n < 20) return ONES[n]; if (n < 100) return TENS[Math.floor(n / 10)] + (n % 10 ? '-' + ONES[n % 10] : ''); if (n < 1000) return ONES[Math.floor(n / 100)] + ' hundred' + (n % 100 ? ' ' + words(n % 100) : ''); return words(Math.floor(n / 1000)) + ' thousand' + (n % 1000 ? ' ' + words(n % 1000) : ''); }
  const spaced = s => s.split('').join(' ');
  // the row's groups for drawing: split a row of letters at place-value groups when the row is right; else one letter a group
  function rowGroups(row) { const s = row.join(''), n = fromRoman(s); if (s && toRoman(n) === s) return groups(n); return row.map(c => ({ s: c, v: VAL[c], bad: true })); }
  function hint(row) {
    const s = row.join(''); if (!s) return '';
    if (/IIII|XXXX|CCCC|MMMM/.test(s)) return 'Not more than 3 the same. We write I V for 4.';
    if (/VV|LL|DD/.test(s)) return 'V, L and D are never doubled.';
    if (toRoman(fromRoman(s)) !== s) return 'That order is not how we write it. Try the biggest first.';
    return '';
  }

  const W = 760, H = 470, TW = 92, TH = 110;
  const def = {
    key: 'roman', title: 'Roman numerals', icon: '🏛️', place: 'tab', kit: 'Number', headH: 0, winId: 'p-roman', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.55, 900),
    init(cfg) {
      cfg = cfg || {};
      const mode = cfg.mode === 'read' ? 'read' : 'build', n = clamp(parseInt(String(cfg.n == null ? '' : cfg.n).replace(/,/g, ''), 10) || (cfg.numeral ? fromRoman(String(cfg.numeral).toUpperCase()) : 24), 1, 3999);
      const max = +cfg.max || (n <= 12 ? 12 : n <= 100 ? 100 : 1000);
      const bank = max <= 12 ? ['I', 'V', 'X'] : max <= 100 ? ['I', 'V', 'X', 'L', 'C'] : ['I', 'V', 'X', 'L', 'C', 'D', 'M'];
      return { mode, n, bank, row: mode === 'read' ? toRoman(n).split('') : [], rev: {}, lit: -1, upto: -1 };
    },
    fix(ctx) { ctx.s.rev = ctx.s.rev || {}; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    read(ctx) { const s = ctx.s, r = s.row.join(''), ok = r && toRoman(fromRoman(r)) === r; return [{ k: 'v', label: 'The value', val: ok ? fmt(fromRoman(r)) : '–', big: true }]; },
    controls(ctx) {
      const s = ctx.s;
      return [{ t: 'btn', k: 'clear', label: 'Clear the row', ic: 'rotate-ccw', clear: true, run: () => { s.row = s.mode === 'read' ? toRoman(s.n).split('') : []; s.upto = -1; s.lit = -1; s.all = false; } }];
    },
    shows(ctx) { const s = ctx.s, out = []; if (ctx.shown('v')) out.push(fmt(fromRoman(s.row.join('')))); return out; },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx) {
      const s0 = JSON.parse(ctx.start || 'null'); if (!s0) return null;
      const n = s0.n, G = groups(n), R = toRoman(n), subt = G.filter(g => g.d === 4 || g.d === 9);
      if (!G.length) return null;
      const say1 = g => { const one = g.s[0], big = g.s[1];
        if (g.d === 4 || g.d === 9) return `${fmt(g.v)} is ${one === 'I' ? 'one' : fmt(VAL[one])} less than ${fmt(VAL[big])}: ${spaced(g.s)}.`;
        return `${fmt(g.v)} is ${spaced(g.s)}.`; };
      const why = subt.length ? `A small letter before a big one means take away: ${subt[0].s[0]} before ${subt[0].s[1]} is ${VAL[subt[0].s[1]]} − ${VAL[subt[0].s[0]]}.` : 'We add the letters: a big letter, then smaller ones.';
      const echo = `${G.map(g => `${fmt(g.v)} is ${B(spaced(g.s))}.`).join(' ')}${G.length > 1 ? ` ${fmt(n)} is ${B(spaced(R))}.` : ''}`;
      let steps;
      // the letters of a step come in one at a time, then the number under them; the last step comes in together
      const moves = pl => { const SM = window.AwsajSM; if (!SM) return pl; const L = pl.steps.length;
        pl.steps.forEach((x, i) => { x.mo = (q, svg) => { const g = i > 0 && i < L - 1 ? i - 1 : -1; if (g < 0) return q.fade(svg.querySelectorAll('[data-ri], [data-gb], [data-gv]')); q.appear(svg.querySelectorAll(`[data-gb="${g}"]`)).appear(svg.querySelectorAll(`[data-rg="${g}"]`), { gap: 450 }).fade(svg.querySelectorAll(`[data-gv="${g}"]`)); return q; }; });
        return Object.assign(SM.demo(ctx, { kind: 'roman', eq: pl.eq, steps: pl.steps }), { hint: pl.hint, hidden: pl.hidden }); };
      if (s0.mode === 'build') {
        steps = [{ say: G.length > 1 ? `Split ${fmt(n)} by place value: ${G.map(g => fmt(g.v)).join(' and ')}.` : `${fmt(n)} has one part.`, run: S => { S.row = []; S.lit = -1; } }];
        G.forEach((g, i) => steps.push({ say: say1(g), run: S => { S.row = G.slice(0, i + 1).map(x => x.s).join('').split(''); S.lit = i; } }));
        steps.push({ say: `Put them together: ${fmt(n)} is ${SP('a', R)}.` + TK.EQ.end(why, echo), run: S => { S.row = R.split(''); S.lit = -1; S.done = true; S.rev.v = true; } });
        return moves({ eq: d => `${TK.EQ.g(fmt(n))}<span class="eq-op">=</span>${TK.EQ.a(R, d)}`, steps, hint: 'Tap the tiles to build the number.', hidden: true });
      }
      steps = [{ say: `Split ${R} into groups, biggest first.`, run: S => { S.upto = -1; S.lit = -1; } }];
      G.forEach((g, i) => steps.push({ say: `${spaced(g.s)} is ${fmt(g.v)}.`, run: S => { S.upto = i; S.lit = i; } }));
      steps.push({ say: `${G.map(g => fmt(g.v)).join(' + ')} = ${SP('a', fmt(n))}.` + TK.EQ.end(why, echo), run: S => { S.upto = G.length - 1; S.lit = -1; S.done = true; S.rev.v = true; } });
      return moves({ eq: d => `${TK.EQ.g(R)}<span class="eq-op">=</span>${TK.EQ.a(fmt(n), d)}`, steps, hint: 'Tap the value to check.', hidden: true });
    },
    draw(ctx) {
      const s = ctx.s, G = rowGroups(s.row), letters = s.row.length, tw = Math.min(TW, (W - 40) / Math.max(1, letters) - 8);
      let g = `<rect x="6" y="6" width="${W - 12}" height="230" rx="18" fill="#f7f9fb" stroke="#e1e6ec" stroke-width="3"/>`;
      if (!letters) g += `<text x="${W / 2}" y="130" text-anchor="middle" font-size="24" font-weight="700" fill="${GREY}">Tap the tiles below to build the number</text>`;
      // the row: tiles in their groups, the group's value under it
      const totW = letters * (tw + 8) + (G.length - 1) * 18;
      let x = (W - totW) / 2, li = 0;
      G.forEach((grp, gi) => {
        const gw = grp.s.length * (tw + 8) - 8, on = s.lit === gi, col = grp.bad ? null : gi % 2 ? [C_O, C_OB] : [C_Y, C_YB];
        const showV = !grp.bad && (s.mode === 'build' ? (s.lit >= gi || s.done || s.all) : (s.upto >= gi || s.all));
        if (col && (gi <= s.lit || s.done || s.all || s.mode === 'read')) g += `<rect data-gb="${gi}" x="${x - 8}" y="34" width="${gw + 16}" height="${tw * 1.2 + 16}" rx="16" fill="${col[0]}" stroke="${col[1]}" stroke-width="${on ? 4 : 2.5}"/>`;
        grp.s.split('').forEach(c => {
          const fin = s.done || s.all;
          g += `<g data-ri="${li}" data-rg="${gi}"><rect class="w2-hit" x="${x}" y="42" width="${tw}" height="${tw * 1.2}" rx="12" fill="#fff" stroke="${fin ? BLUE : INK}" stroke-width="${fin ? 4 : 3}"/>` +
            `<text x="${x + tw / 2}" y="${42 + tw * 0.86}" text-anchor="middle" font-size="${tw * 0.72}" font-weight="700" font-family="Georgia, 'Times New Roman', serif" fill="${fin ? BLUE : INK}" pointer-events="none">${c}</text></g>`;
          x += tw + 8; li++;
        });
        if (showV) g += `<text data-gv="${gi}" x="${x - 8 - gw / 2}" y="${42 + tw * 1.2 + 44}" text-anchor="middle" font-size="26" font-weight="800" fill="${INK}">${fmt(grp.v)}</text>`;
        x += 18 - 8 + 8;
      });
      const h = hint(s.row);
      if (h) g += `<text x="${W / 2}" y="222" text-anchor="middle" font-size="22" font-weight="700" fill="#b0471f">${esc(h)}</text>`;
      // the bank: one tile of each letter, its value under it (tap = add it to the row)
      const bw = Math.min(TW, (W - 40) / s.bank.length - 14), bx = (W - s.bank.length * (bw + 14) + 14) / 2;
      g += `<text x="20" y="276" font-size="20" font-weight="700" fill="${GREY}">Tiles</text>`;
      s.bank.forEach((c, i) => {
        const X = bx + i * (bw + 14);
        g += `<g data-bank="${c}"><rect class="w2-hit" x="${X}" y="290" width="${bw}" height="${bw * 1.15}" rx="12" fill="#fffdf6" stroke="#b9a77a" stroke-width="3"/>` +
          `<text x="${X + bw / 2}" y="${290 + bw * 0.8}" text-anchor="middle" font-size="${bw * 0.62}" font-weight="700" font-family="Georgia, 'Times New Roman', serif" fill="${INK}" pointer-events="none">${c}</text>` +
          `<text x="${X + bw / 2}" y="${290 + bw * 1.15 + 32}" text-anchor="middle" font-size="22" font-weight="800" fill="${GREY}" pointer-events="none">${fmt(VAL[c])}</text></g>`;
      });
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Roman numerals: ${esc(s.row.join(''))}">${g}</svg>`;
      size(ctx, W, H);
    },
    // taps on the picture reach def.tap through the shared touch frame
    mount(ctx) { if (window.AwsajW1 && window.AwsajW1.gestures) window.AwsajW1.gestures(ctx, { noRing: () => true }); },
    parts: '[data-bank], [data-ri]',
    partLabel: (ctx, el) => el.dataset.bank ? `Add ${el.dataset.bank}` : 'Take this tile off',
    tap(ctx, el) {
      const s = ctx.s, b = el.closest && el.closest('[data-bank]'), r = el.closest && el.closest('[data-ri]');
      if (b) { if (s.row.length >= 15) return ctx.toast('That is enough tiles.'); return ctx.act(() => { s.row.push(b.dataset.bank); s.done = false; s.rev.v = false; }); }
      if (r) return ctx.act(() => { s.row.splice(+r.dataset.ri, 1); s.done = false; s.rev.v = false; });
    },
    summary: ctx => ({ row: ctx.s.row.join(''), n: ctx.s.n }),
    help: [{ demo: 'tap', say: 'Tap a tile to add it. Tap a tile in the row to take it off.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Build by place value: the tens first, then the ones.', 'Ask "Is the small letter before or after the big one? Add or take away?"'],
    coach: [HELPBTN],
    toRoman, fromRoman, groups,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { roman: ['🏛️ Roman numerals', c => TK.open('roman', c)] });
})();
