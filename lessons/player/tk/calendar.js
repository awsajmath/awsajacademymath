/* Kit tool: calendar (a month, or the months of the year). Key and set-up keys as before:
   { k: 'calendar', month: 'March' | 3, year, start: 'Tuesday' | 0-6 (the 1st's weekday), days: 28-31, highlight: [dates],
     from, to (two dates: the days between), mode: 'year', weekStart: 'Monday', hide: true }.
   Gestures: tap a date -> bubble (count from / to here, 1 week later, highlight, colour); drag from one date to another = count the
   days between; tap the month's name -> bubble (next / last month, the months of the year, week starts Monday / Sunday);
   in the year, tap a month to open it. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const WD = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  const mLen = (m, y) => new Date(y, m + 1, 0).getDate();
  const monthIdx = v => { if (v == null || v === '') return -1; const n = +v; if (Number.isInteger(n) && n >= 1 && n <= 12) return n - 1; const s = String(v).toLowerCase().slice(0, 3); return MONTHS.findIndex(m => m.toLowerCase().startsWith(s)); };
  const dayIdx = v => { if (v == null || v === '') return -1; const n = +v; if (Number.isInteger(n) && n >= 0 && n <= 6) return n; const s = String(v).toLowerCase().slice(0, 3); return WD.findIndex(d => d.toLowerCase().startsWith(s)); };
  const CW = 110, CH = 84, X0 = 16, TT = 70, DH = 44;
  const geo = s => { const lead = (s.first - s.ws + 7) % 7, rows = Math.ceil((lead + s.len) / 7); return { lead, rows, W: 7 * CW + 2 * X0, H: TT + DH + rows * CH + 16, at: d => { const k = lead + d - 1; return [X0 + (k % 7) * CW, TT + DH + Math.floor(k / 7) * CH]; } }; };
  const between = s => s.pick.length === 2 ? Math.abs(s.pick[1] - s.pick[0]) : null;
  const daysTxt = n => { const w = Math.floor(n / 7), r = n % 7; return W2.plural(n, 'day') + (w ? ` = ${W2.plural(w, 'week')}${r ? ' and ' + W2.plural(r, 'day') : ''}` : ''); };
  const def = {
    key: 'calendar', title: 'Calendar', icon: '📅', place: 'tab', kit: 'Table', headH: 0, winId: 'p-calendar',
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg) {
      const now = new Date(); let m = monthIdx(cfg.month); if (m < 0) m = now.getMonth();
      const y = Number.isFinite(num(cfg.year, NaN)) ? int(cfg.year, now.getFullYear()) : now.getFullYear();
      const s0 = dayIdx(cfg.start), first = s0 >= 0 ? s0 : new Date(y, m, 1).getDay();
      const len = Number.isFinite(num(cfg.days, NaN)) ? clamp(int(cfg.days, 30), 28, 31) : mLen(m, y);
      const hl = {}; W2.list(cfg.highlight).map(x => int(x, NaN)).filter(d => d >= 1 && d <= len).forEach(d => { hl[d] = 1; });
      const pick = [num(cfg.from, NaN), num(cfg.to, NaN)].filter(Number.isFinite).map(Math.round).filter(d => d >= 1 && d <= len);
      return { m, y, first, len, ws: /mon/i.test(String(cfg.weekStart || '')) ? 1 : 0, hl, pick, view: cfg.mode === 'year' ? 'year' : 'month', title: cfg.title || null, rev: { len: true, wd: true, m: true, a: true, z: true } };
    },
    fix(ctx) { const s = ctx.s; s.hl = s.hl || {}; s.pick = s.pick || []; },
    read(ctx) {
      const s = ctx.s;
      if (s.view === 'year') return [{ k: 'm', label: 'Months', val: '12' }, { k: 'yd', label: 'Days in the year', val: mLen(1, s.y) === 29 ? '366' : '365', big: true }];
      if (s.pick.length === 2) { const [a, z] = [Math.min(...s.pick), Math.max(...s.pick)]; return [{ k: 'a', label: 'From', val: String(a), small: true }, { k: 'z', label: 'To', val: String(z), small: true }, { k: 'n', label: 'Days between', val: daysTxt(z - a), big: true }]; }
      return [{ k: 'len', label: 'Days in ' + MONTHS[s.m], val: String(s.len) }, { k: 'wd', label: 'The 1st is a', val: WD[s.first] }];
    },
    settings: {
      mo: ctx => ({ title: 'Which month?', value: String(ctx.s.m), choice: MONTHS.map((x, i) => [String(i), x.slice(0, 3)]), ok: v => def.go(ctx.s, +v - ctx.s.m) }),
      st: ctx => ({ title: 'The 1st of the month is a', value: String(ctx.s.first), choice: WD.map((d, i) => [String(i), d.slice(0, 3)]), ok: v => { ctx.s.first = +v; ctx.s.pick = []; } }),
    },
    extras(ctx) {
      const s = ctx.s;
      return `<div class="wy-seg" role="group" aria-label="Show">` + [['month', 'Month'], ['year', 'Year']].map(([vv, l]) => `<button type="button" data-view="${vv}" aria-pressed="${s.view === vv}" title="${l}" aria-label="${l}">${l}</button>`).join('') + '</div>' +
        (s.view === 'month' ? `<span class="wy-set small">Month <button type="button" data-f="mo" aria-label="Month: ${MONTHS[s.m]}">${MONTHS[s.m].slice(0, 3)}</button> 1st <button type="button" data-f="st" aria-label="The 1st is a ${WD[s.first]}">${WD[s.first].slice(0, 3)}</button></span>` : '');
    },
    headClick(ctx, b) { if (b.dataset.view) ctx.act(() => { if (ctx.s.view === b.dataset.view) return false; ctx.s.view = b.dataset.view; }); },
    go(s, k) { const t = new Date(s.y, s.m + k, 1); s.m = t.getMonth(); s.y = t.getFullYear(); s.first = t.getDay(); s.len = mLen(s.m, s.y); s.pick = []; s.hl = {}; s.col = {}; },
    note(ctx) { const s = ctx.s; if (s.view !== 'month' || !s.pick.length) return ''; const d = s.pick[s.pick.length - 1]; return `<span>${WD[(s.first + d - 1) % 7]} ${d} ${MONTHS[s.m]}</span>`; },
    summary: ctx => { const s = ctx.s; return { view: s.view, month: MONTHS[s.m], first: s.first, len: s.len, ws: s.ws, pick: s.pick.slice(), between: between(s), hl: Object.keys(s.hl).map(Number), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {};
      let g = '', W, H;
      if (s.view === 'year') {
        W = 4 * 200 + 32; H = 3 * 130 + 32;
        MONTHS.forEach((mm, i) => { const x = 16 + (i % 4) * 200, y = 16 + Math.floor(i / 4) * 130;
          g += `<g data-month="${i}"><rect class="cl-m${i === s.m ? ' on' : ''}" x="${x + 4}" y="${y + 4}" width="192" height="122" rx="14"/><text class="cl-t" x="${x + 100}" y="${y + 46}" font-size="26" text-anchor="middle" dominant-baseline="middle">${i + 1}. ${mm.slice(0, 3)}</text>` +
            `<text class="cl-dn" x="${x + 100}" y="${y + 90}" font-size="20" text-anchor="middle" dominant-baseline="middle">${mLen(i, s.y)} days</text></g>`; });
      } else {
        const G = geo(s); W = G.W; H = G.H;
        const [a, z] = s.pick.length === 2 ? [Math.min(...s.pick), Math.max(...s.pick)] : [0, 0];
        g += `<g data-title="1"><rect class="w2-tray${sel.title ? ' hi' : ''}" x="${X0}" y="8" width="${7 * CW}" height="${TT - 16}" rx="12"/><text class="cl-t" x="${X0 + 3.5 * CW}" y="${TT / 2}" font-size="28" text-anchor="middle" dominant-baseline="middle">${TK.util.esc(s.title || MONTHS[s.m] + ' ' + s.y)}</text></g>`;
        for (let k = 0; k < 7; k++) { const d = (k + s.ws) % 7; g += `<text class="cl-dn" x="${X0 + k * CW + CW / 2}" y="${TT + DH / 2}" font-size="20" text-anchor="middle" dominant-baseline="middle">${WD[d].slice(0, 3)}</text>`; }
        for (let d = 1; d <= s.len; d++) {
          const [x, y] = G.at(d), wd = (s.first + d - 1) % 7, h = s.hl[d], c = s.col[d];
          const cls = 'cl-d' + (wd === 0 || wd === 6 ? ' we' : '') + (h ? ' hl' : '') + (a && d > a && d < z ? ' rg' : '') + (s.pick.includes(d) ? ' pk' : '') + (sel.d === d ? ' hi' : '');
          g += `<g data-d="${d}"><rect class="${cls}" x="${x + 2}" y="${y + 2}" width="${CW - 4}" height="${CH - 4}" rx="10"${c ? ` style="fill:${c}"` : ''}/><text class="cl-t" x="${x + CW / 2}" y="${y + CH / 2 + 1}" font-size="30" text-anchor="middle" dominant-baseline="middle">${d}</text></g>`;
        }
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Calendar">${g}</svg>`;
      size(ctx, W, H);
    },
    pickD(s, d) { if (s.pick.length >= 2) s.pick = [d]; else if (s.pick[0] === d) s.pick = []; else s.pick.push(d); },
    parts: '[data-d], [data-month], [data-title]',
    partLabel: (ctx, el) => el.dataset.d ? `${WD[(ctx.s.first + +el.dataset.d - 1) % 7]} ${el.dataset.d}` : el.dataset.month ? MONTHS[+el.dataset.month] : 'The month',
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-d]'); return c ? 'd' + c.dataset.d : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const d = +id.slice(1); if (!(d >= 1 && d <= ctx.s.len)) return; if (c) ctx.s.col[d] = c; else delete ctx.s.col[d]; },
    dayActs(ctx, d) {
      const s = ctx.s; ctx.sel = { d }; const one = s.pick.length === 1 && s.pick[0] !== d;
      return { title: `${WD[(s.first + d - 1) % 7]} ${d} ${MONTHS[s.m]}`, acts: [
        { id: 'pick', ic: 'jump', label: one ? 'Count to here' : 'Count from here', hint: one ? `The days from ${s.pick[0]} to ${d}` : 'Then tap another date. Or drag to it', pri: true, run: () => { if (one) s.pick.push(d); else s.pick = [d]; } },
        { id: 'week', ic: 'next', label: '1 week later', hint: d + 7 <= s.len ? `${d} to ${d + 7}: 7 days` : 'Not in this month', dis: d + 7 > s.len, why: 'That date is not in this month', run: () => { s.pick = [d, d + 7]; } },
        { id: 'hl', ic: 'fill', label: s.hl[d] ? 'Take the highlight off' : 'Highlight it', hint: 'Mark a special day', run: () => { if (s.hl[d]) delete s.hl[d]; else s.hl[d] = 1; } },
        W2.colAct(() => s.col[d] || null, c => this.setCol(ctx, 'd' + d, c), 'Colour this date')] };
    },
    titleActs(ctx) {
      const s = ctx.s; ctx.sel = { title: true };
      return { title: MONTHS[s.m] + ' ' + s.y, acts: [
        { id: 'next', ic: 'next', label: 'Next month', hint: MONTHS[(s.m + 1) % 12], pri: true, run: () => this.go(s, 1) },
        { id: 'prev', ic: 'back', label: 'Last month', hint: MONTHS[(s.m + 11) % 12], run: () => this.go(s, -1) },
        { id: 'year', ic: 'split', label: 'The months of the year', hint: 'Or tap Year at the top', close: true, run: () => { s.view = 'year'; } },
        { id: 'ws', ic: 'reset', label: s.ws ? 'Week starts on Sunday' : 'Week starts on Monday', hint: 'Moves the days of the week', run: () => { s.ws = 1 - s.ws; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s;
      const d = el.closest && el.closest('[data-d]'), mo = el.closest && el.closest('[data-month]'), t = el.closest && el.closest('[data-title]');
      if (mo) return ctx.act(() => { const i = +mo.dataset.month; s.view = 'month'; this.go(s, i - s.m); });      // open a month (nothing is lost)
      if (d) { const k = +d.dataset.d; ctx.sel = { d: k }; ctx.draw(); return ctx.bubble(at, () => this.dayActs(ctx, k)); }
      if (t) { ctx.sel = { title: true }; ctx.draw(); return ctx.bubble(at, () => this.titleActs(ctx)); }
    },
    dayAt(ctx, p) { const s = ctx.s, G = geo(s); for (let d = 1; d <= s.len; d++) { const [x, y] = G.at(d); if (p[0] >= x && p[0] < x + CW && p[1] >= y && p[1] < y + CH) return d; } return null; },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => { const d = ctx.s.view === 'month' && el.closest && el.closest('[data-d]'); return d ? { d: +d.dataset.d } : null; },
        over: (ref, p) => { const d = this.dayAt(ctx, p); v.box.querySelectorAll('.cl-d').forEach(r => r.classList.toggle('hi', +r.parentNode.dataset.d === d)); return d && d !== ref.d ? { text: `From ${ref.d} to ${d}: ${W2.plural(Math.abs(d - ref.d), 'day')}`, go: true } : null; },
        drop: (ref, p) => { const d = this.dayAt(ctx, p); if (!d || d === ref.d) return ctx.draw(); ctx.act(() => { ctx.s.pick = [ref.d, d]; }); },
        noRing: () => true,
      });
    },
    dayC(ctx, d) { const G = geo(ctx.s), [x, y] = G.at(clamp(d, 1, ctx.s.len)); return P2S(ctx, x + CW / 2, y + CH / 2); },
    help: [
      { demo: 'tap', say: 'Tap a date, then Count from here. Tap another date to count the days.', show: ctx => ctx.s.view === 'month' ? { tap: true, pts: [def.dayC(ctx, 3)] } : null },
      { demo: 'drag', say: 'Fast way: drag from one date to another.', show: ctx => ctx.s.view === 'month' ? { pts: [def.dayC(ctx, 3), def.dayC(ctx, 10)] } : null },
      { demo: 'tap', say: 'Tap the month name for the next month or the months of the year.', show: ctx => ctx.s.view === 'month' ? { tap: true, pts: [P2S(ctx, X0 + 3.5 * CW, TT / 2)] } : null },
      { demo: 'field', say: 'Tap the ? to see how many days.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Ask "What day is the 1st? What day is the 8th?" and use 1 week later: the same day, 7 days on.',
      'Count the days between two dates (drag from one to the other); keep the answer ? until students count.',
      'Highlight special days (school days, the weekend) and ask how many.',
      'Year shows the 12 months and their days; tap a month to open it.'],
    coach: [
      { at: ctx => { if (ctx.s.view !== 'month') return null; const G = geo(ctx.s), [x, y] = G.at(3); return R2S(ctx, x, y, CW, CH); }, say: 'Tap a date to see what you can do.', side: 'right' },
      { at: ctx => ctx.s.view === 'month' ? R2S(ctx, X0, 8, 7 * CW, TT - 16) : null, say: 'Tap the month name for the next month.', side: 'below' },
      HELPBTN],
    MONTHS, WD, geo,
  };
  TK.define(def);
})();
