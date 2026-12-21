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
      hs.forEach(d => { if (d !== ans) hl[d] = 1; });
      // the year: count the months, or the days when the problem asks for the days (tool audit 18 Dec)
      let pt = ''; try { pt = TK.textOf(TK.probEl()) || ''; } catch (e) { pt = ''; }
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
    // Show me: the same steps (the answer, blue, on the last one)
    demo(ctx) {
      const s = ctx.s, st = def.steps(ctx); if (!st.length) return null;
      const Q = (t, a) => done => `<span class="eq-op">${t} =</span>${TK.EQ.a(a, done)}`;
      const eq = s.view === 'year' ? (s.ask === 'months' ? Q('Months in the year', '12') : Q('Days in the year', yearDays(s)))
        : ansOn(s) ? Q(`1 day ${s.ans < today(s) ? 'before' : 'after'} ${WD[(s.first + today(s) - 1) % 7]}`, WD[(s.first + s.ans - 1) % 7])
          : s.pick.length === 2 ? Q(`From ${span(s)[0]} to ${span(s)[1]}`, W2.plural(between(s), 'day')) : () => '';
      return { eq, steps: st };
    },
    go(s, k) { const t = new Date(s.y, s.m + k, 1); s.m = t.getMonth(); s.y = t.getFullYear(); s.first = t.getDay(); s.len = mLen(s.m, s.y); s.pick = []; s.hl = {}; s.ans = null; s.col = {}; s.title = null; },
    summary: ctx => { const s = ctx.s; return { view: s.view, month: MONTHS[s.m], first: s.first, len: s.len, ws: s.ws, pick: s.pick.slice(), between: between(s), hl: Object.keys(s.hl).map(Number), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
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
