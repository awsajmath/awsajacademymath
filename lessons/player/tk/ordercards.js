/* Kit tool: ordercards (Sequence cards; Tim 13 Dec renamed it from Order cards). New tool (Job 3, 13 Dec; design: Fable 5.2 brief, look A: big cards in a row, left to right).
   Keys the lessons write: sequencecards, seqcards, sequence (all three open this tool).
   What it does: puts things in order (what happens first, then, finally), sorts picture cards into groups (day / night),
   picks one of two pictures (Pre-K), and shows the days of the week, the months of the year and a line-up (1st, 2nd, 3rd).
   Why it was made: 495 lesson set-ups named these keys, and no built tool could put cards in order.
   Set-ups (as the lessons write them):
     order   { cards: [...], slots: ['First', 'Then', 'Finally'], order: [i, j, k] }  order = the cards' right order (default: as written;
             number words and ordinals go smallest first)
     sort    { mode: 'sort', cards: [...], groups: ['day', 'night'] }
     pick    { k: 'sequence', set: 'day and night' | 'plant' | 'egg to chick' | 'house to school', ask: 'night' | 'day' | 'first' }
     week    { mode: 'week', cards: [7 days], find: 'Tuesday' }  the found day is a "?" card
     days / months  { set: 'days' | 'months', marker, ask: 'before' | 'after' | 'between', to, hide: [...], ring, count, answer }
     lineup  { set: 'lineup', items: [{ kind, color }], front: 'left', marker: n | 'last' | colour | kind, ask: 'position', remove: i }
   Touch (Try it): drag a card to a slot or a group (or tap the card, then tap the place); tap a placed card = it goes back.
   On a strip (days, months): tap a "?" card to see it; tap a card to ring it. Line-up: tap a thing to see its place (1st, 2nd ...).
   Show me: one card or one move a step; the answer in blue; the last step has a Why line and a Class echo. */
(function () {
  'use strict';
  const TK = window.AwsajTK, P1 = window.AwsajP1, PICS = window.AwsajOrderPics; if (!TK || !P1) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f', BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0';
  const DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const NUMW = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve'];
  const ORDW = { first: 1, second: 2, third: 3, fourth: 4, fifth: 5, '1st': 1, '2nd': 2, '3rd': 3, '4th': 4, '5th': 5 };
  const ORD = n => n + (n % 100 >= 11 && n % 100 <= 13 ? 'th' : ['th', 'st', 'nd', 'rd'][n % 10] || 'th');
  const COLS = { red: '#e53935', blue: '#3b82f6', green: '#22a559', yellow: '#f5c518', orange: '#f28c28', purple: '#8e5bd6', pink: '#ec4f9b', brown: '#9c6b3f' };
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const B = x => `<b>${esc(x)}</b>`;
  const lc = w => String(w || '').trim().toLowerCase();
  const cap = w => String(w).charAt(0).toUpperCase() + String(w).slice(1);
  const val = w => { const k = lc(w); if (NUMW.includes(k)) return NUMW.indexOf(k); if (ORDW[k]) return ORDW[k]; return null; };

  // the picture for a card word (the lesson slides' own pictures, tk/ordercards_pics.js), or null (a word card)
  function picOf(w) {
    if (!PICS) return null; const k = lc(w), a = PICS.alias[k] || k;
    if (PICS.pics[a]) return PICS.pics[a];
    // a thing the slide shows (the house with the red roof): its own drawing
    const S = window.AwsajSlide; if (!S || !S.has(k) || !S.found().some(q => q.k.replace(/~\d+$/, '') === k)) return null; const g = S.art(k); return g ? [100, 100, g] : null;
  }
  function picSVG(w, x, y, bw, bh) {
    const p = picOf(w); if (!p) return '';
    return `<svg x="${x}" y="${y}" width="${bw}" height="${bh}" viewBox="0 0 ${p[0]} ${p[1]}" preserveAspectRatio="xMidYMid meet">${p[2]}</svg>`;
  }

  // which group a card goes in (sort): the lessons' pairs; else card i goes in group i
  const GROUP = {
    day: ['sun', 'sun up', 'wake up', 'school', 'play', 'toys', 'playing', 'breakfast', 'lunch', 'child awake', 'noon', 'sunrise'],
    night: ['moon', 'moon up', 'bed', 'sleep', 'sleeping', 'pajamas', 'child asleep', 'story', 'bedtime story', 'night', 'go to bed'],
    morning: ['breakfast', 'wake up', 'eat breakfast', 'sunrise'], afternoon: ['school', 'lunch', 'play'], evening: ['bed', 'dinner', 'story', 'pajamas', 'go to bed'],
    'a short time': ['light toast', 'toast'], 'a long time': ['dark toast'], started: ['timer just started', 'timer full'], finished: ['timer finished'],
  };
  const WHYG = { day: 'We see the sun in the day.', night: 'We see the moon at night.', morning: 'We eat breakfast in the morning.',
    evening: 'We go to bed in the evening.', 'a long time': 'Toast gets darker the longer it cooks.', 'a short time': 'Toast gets darker the longer it cooks.' };
  function groupOf(w, groups, i) {
    const k = lc(w); let g = groups.findIndex(G => (GROUP[lc(G)] || []).includes(k));
    if (g < 0 && groups.length && i < groups.length && !Object.values(GROUP).some(L => L.includes(k))) g = i;
    return g;                 // -1: it goes in no group (bread is not toast yet)
  }
  // why one thing comes before the next (the last Show me step)
  const CHAIN = [
    [['seed', 'sprout', 'flower', 'plant'], 'A seed grows into a plant.'], [['egg', 'crack', 'chick'], 'The egg cracks, then the chick comes out.'],
    [['bread', 'cheese', 'sandwich'], 'We need the bread before the sandwich.'], [['timer just started', 'timer half way', 'timer finished', 'timer full'], 'The sand falls down as time goes by.'],
  ];
  function whyOrder(words) {
    const L = words.map(lc), c = CHAIN.find(([ws]) => L.every(w => ws.includes(w)));
    if (c) return c[1];
    if (words.every(w => val(w) != null)) return `${cap(words[0])} is the smallest. ${cap(words[words.length - 1])} is the greatest.`;
    return `We ${verb(words[0])} before we ${verb(words[1])}.`;
  }
  const VERB = { school: 'go to school', bed: 'go to bed', breakfast: 'eat breakfast', lunch: 'eat lunch', dinner: 'eat dinner', play: 'play', story: 'read a story', 'brush teeth': 'brush our teeth', 'brush my teeth': 'brush our teeth', pajamas: 'put on pajamas' };
  const verb = w => VERB[lc(w)] || lc(w);

  /* ---------------- the set-up */
  function parse(cfg) {
    const k = cfg.k || cfg.key, set = lc(cfg.set), mode = lc(cfg.mode);
    if (k === 'sequence') return pickSet(cfg);
    if (set === 'lineup') return lineup(cfg);
    if (mode === 'week' || set === 'days' || set === 'months') return strip(cfg, mode === 'week' || set === 'days' ? DAYS : MONTHS);
    if (mode === 'sort' && Array.isArray(cfg.groups)) {
      const cards = (cfg.cards || []).map(String), groups = cfg.groups.map(String);
      return { m: 'sort', cards, groups, want: cards.map((w, i) => groupOf(w, groups, i)), at: cards.map(() => -1) };
    }
    // order (events): the cards' right order
    const cards = (cfg.cards || []).map(String);
    let order = Array.isArray(cfg.order) && cfg.order.length === cards.length ? cfg.order.map(Number) : cards.map((_, i) => i);
    if (!Array.isArray(cfg.order) && cards.length && cards.every(w => val(w) != null)) order = cards.map((_, i) => i).sort((a, b) => val(cards[a]) - val(cards[b]));
    const slots = Array.isArray(cfg.slots) && cfg.slots.length >= cards.length ? cfg.slots.slice(0, Math.max(cards.length, 2)).map(String)
      : cards.length === 2 ? ['First', 'Then'] : cards.length === 3 ? ['First', 'Then', 'Finally'] : cards.map((_, i) => ORD(i + 1));
    const want = cards.map((_, i) => order.indexOf(i));
    return { m: 'order', cards, slots, want, at: cards.map(() => -1) };
  }
  const PICKS = {
    'day and night': [['sun', 'day'], ['moon', 'night']], plant: [['seed', 'first'], ['flower', 'then']],
    'egg to chick': [['egg', 'first'], ['chick', 'then']], 'house to school': [['wake up', 'first'], ['school', 'then']],
  };
  function pickSet(cfg) {
    const P = PICKS[lc(cfg.set)] || PICKS['day and night'], ask = lc(cfg.ask) || P[0][1];
    let cards = P.map(p => p[0]); const tags = P.map(p => p[1]);
    let want = tags.indexOf(ask); if (want < 0) want = 0;
    // shuffled: the answer is not always on the left
    if (lc(cfg.order) === 'shuffle') { cards = cards.slice().reverse(); want = 1 - want; tags.reverse(); }
    return { m: 'pick', cards, tags, ask, want, set: lc(cfg.set), at: -1 };
  }
  function strip(cfg, ALL) {
    const days = ALL === DAYS, find = (n) => ALL.findIndex(x => lc(x) === lc(n));
    const hide = [].concat(cfg.hide || []).concat(cfg.find ? [cfg.find] : []).map(find).filter(i => i >= 0);
    const mk = cfg.marker != null ? find(cfg.marker) : -1, to = cfg.to != null ? find(cfg.to) : -1;
    const ask = lc(cfg.ask), n = ALL.length;
    let ans = null;
    if (mk >= 0 && ask === 'after') ans = [(mk + 1) % n];
    else if (mk >= 0 && ask === 'before') ans = [(mk + n - 1) % n];
    else if (mk >= 0 && to > mk + 1 && ask === 'between') ans = Array.from({ length: to - mk - 1 }, (_, j) => mk + 1 + j);
    else if (hide.length) ans = hide.slice();
    const counting = !!cfg.count && mk < 0 && !hide.length && !ask;
    return { m: 'strip', days, items: ALL.slice(), mk, to, ask, hide, ans: ans || [], counting, ring: !!cfg.ring, open: {}, tap: -1, cnt: 0, mark: 0 };
  }
  function lineup(cfg) {
    const items = (cfg.items || []).map(it => ({ kind: lc(it.kind) || 'cube', color: lc(it.color) }));
    let mk = -1; const m = cfg.marker;
    if (typeof m === 'number') mk = m - 1; else if (lc(m) === 'last') mk = items.length - 1;
    else if (m != null) mk = items.findIndex(it => it.color === lc(m) || it.kind === lc(m));
    const rem = cfg.remove != null && +cfg.remove >= 0 && +cfg.remove < items.length ? +cfg.remove : -1;
    return { m: 'lineup', items, mk, rem, gone: false, right: lc(cfg.front) === 'right', ask: lc(cfg.ask), seen: {}, cnt: 0 };
  }

  /* ---------------- geometry: one layout per mode (the card row runs left to right, Fable / Tim's look A) */
  function geo(s) {
    if (s.m === 'order') {
      const n = s.cards.length, W = n > 4 ? 760 : 600, cw = Math.min(150, (W - 20) / n - 18), ch = cw * (picOf(s.cards[0]) ? 1.05 : 0.62);
      const gap = (W - n * cw) / (n + 1), y0 = 52, ty = y0 + ch + 72;
      return { W, H: ty + ch + 18, cw, ch, slot: i => [gap + i * (cw + gap), y0], tray: i => [gap + i * (cw + gap), ty], y0, ty };
    }
    if (s.m === 'sort') {
      const n = s.cards.length, ng = s.groups.length, W = 600 + (ng > 2 ? 120 : 0), cw = Math.min(118, (W - 20) / n - 14), ch = cw * 1.05;
      const gap = (W - n * cw) / (n + 1), gy = ch + 40, gw = (W - 16 - (ng - 1) * 14) / ng, gh = Math.max(ch * 1.05 + 70, 200);
      const inG = (g, j) => { const per = Math.max(1, Math.floor((gw - 8) / (cw * 0.72 + 6))), sc = 0.72; return [8 + g * (gw + 14) + 6 + (j % per) * (cw * sc + 6), gy + 52 + Math.floor(j / per) * (ch * sc + 6), sc]; };
      return { W, H: gy + gh + 10, cw, ch, tray: i => [gap + i * (cw + gap), 8], gy, gw, gh, gx: g => 8 + g * (gw + 14), inG };
    }
    if (s.m === 'pick') { const W = 600, cw = 250, ch = 230; return { W, H: ch + 30, cw, ch, card: i => [W / 2 - cw - 20 + i * (cw + 40), 14] }; }
    if (s.m === 'strip') {
      const n = s.items.length;
      if (s.ring) { const W = 760, H = 640, R = 240, cw = 132, ch = 60; return { W, H, cw, ch, at: i => { const a = -Math.PI / 2 + i * 2 * Math.PI / n; return [W / 2 + R * Math.cos(a) * 1.18 - cw / 2, H / 2 + R * Math.sin(a) - ch / 2]; } }; }
      if (s.days) { const W = 940, cw = 124, ch = 86, gap = (W - 7 * cw) / 8; return { W, H: ch + 120, cw, ch, at: i => [gap + i * (cw + gap), 40] }; }
      const W = 940, cw = 140, ch = 76, gap = (W - 6 * cw) / 7; return { W, H: 2 * ch + 150, cw, ch, at: i => [gap + (i % 6) * (cw + gap), 40 + Math.floor(i / 6) * (ch + 48)] };
    }
    // lineup
    const n = s.items.length, W = 680, sz = Math.min(110, (W - 120) / n - 16), gap = (W - 90 - n * sz) / (n + 1);
    return { W, H: sz + 150, sz, at: i => [s.right ? W - 90 - gap - i * (sz + gap) - sz : 90 + gap + i * (sz + gap), 60] };
  }

  /* ---------------- the answer: the place of each card, the found day, the place of the marked thing */
  const done = s => s.m === 'order' || s.m === 'sort' ? s.at.every((a, i) => a === s.want[i]) : false;
  function lineupNow(s) {        // the things still in the line (a removed one has gone)
    return s.items.map((it, i) => i).filter(i => !(s.gone && i === s.rem));
  }
  const def = {
    key: 'ordercards', title: 'Sequence cards', icon: '🃏', place: 'tab', kit: 'Counting', headH: 0, fluid: 'both', winId: 'p-order', ctrlAt: 'under',
    aliases: ['sequencecards', 'seqcards', 'sequence'],
    winW: (ctx, AW) => Math.min(AW * 0.7, 1000),
    init(cfg) { const s = parse(cfg || {}); s.rev = {}; s.sel = -1; s.lit = []; s.k = (cfg || {}).k; return s; },
    fix(ctx) { ctx.s.rev = ctx.s.rev || {}; ctx.s.lit = ctx.s.lit || []; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    read(ctx) {
      const s = ctx.s;
      if (s.m === 'strip' && s.counting) return [{ k: 'n', label: `How many ${s.days ? 'days' : 'months'}?`, val: String(s.items.length), big: true }];
      if (s.m === 'lineup' && s.mk >= 0) { const L = lineupNow(s), p = L.indexOf(s.mk); return p >= 0 ? [{ k: 'p', label: 'Its place in the line', val: ORD(p + 1), big: true }] : []; }
      return [];
    },
    controls(ctx) {
      const s = ctx.s, out = [];
      if (s.m === 'strip') out.push({ t: 'btn', k: 'count', label: 'Count them', html: 'Count', ic: 'list-ordered', opt: true, on: !!s.cnt, run: () => { s.cnt = s.cnt ? 0 : s.items.length; } });
      out.push({ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const n = JSON.parse(ctx.start || 'null') || def.init(Object.assign({ k: s.k }, ctx.cfg || {})); Object.keys(n).forEach(k => { if (k !== 'ink') s[k] = n[k]; }); s.all = false; } });
      return out;
    },
    shows(ctx) {
      const s = ctx.s, out = [];
      if (s.m === 'strip') s.items.forEach((w, i) => { if (!s.hide.includes(i) || s.open[i] || s.all) out.push(w); });
      if (s.m === 'lineup') Object.keys(s.seen).forEach(i => out.push(ORD(lineupNow(s).indexOf(+i) + 1)));
      return out;
    },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx, P) {
      const s0 = JSON.parse(ctx.start || 'null'); if (!s0) return null;
      if (SM && P && 'text' in P) return SM.demo(ctx, planOf(s0, SM.info(P)));
      return (PLAN[s0.m] || (() => null))(s0);
    },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const s = ctx.s, G = geo(s); let g = '';
      g = (DRAW[s.m])(ctx, s, G);
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Sequence cards">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    parts: '[data-c], [data-slot], [data-grp], [data-it]',
    partLabel: (ctx, el) => el.dataset.slot != null ? 'A place for a card' : el.dataset.grp != null ? 'A group' : 'A card',
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, q = sel => el.closest && el.closest(sel);
      const c = q('[data-c]'), sl = q('[data-slot]'), gr = q('[data-grp]'), it = q('[data-it]');
      if (s.m === 'order' || s.m === 'sort') {
        if (c) { const i = +c.dataset.c; if (s.at[i] >= 0) return ctx.act(() => { s.at[i] = -1; s.sel = -1; }); return ctx.act(() => { s.sel = s.sel === i ? -1 : i; }); }
        const to = sl ? +sl.dataset.slot : gr ? +gr.dataset.grp : null;
        if (to != null && s.sel >= 0) return ctx.act(() => def.put(s, s.sel, to));
        return;
      }
      if (s.m === 'pick' && c) return ctx.act(() => { s.at = +c.dataset.c; });
      if (s.m === 'strip' && c) { const i = +c.dataset.c; return ctx.act(() => { if (s.hide.includes(i) && !s.open[i]) s.open[i] = true; else s.tap = s.tap === i ? -1 : i; }); }
      if (s.m === 'lineup' && it) { const i = +it.dataset.it; return ctx.act(() => { s.seen[i] = !s.seen[i]; if (!s.seen[i]) delete s.seen[i]; }); }
    },
    // a card to a slot (order: the slot's card goes back to the tray) or a group
    put(s, i, to) {
      if (s.m === 'order') s.at.forEach((a, j) => { if (a === to) s.at[j] = -1; });
      s.at[i] = to; s.sel = -1;
    },
    mount(ctx) {
      if (!window.AwsajW1 || !window.AwsajW1.gestures) return;
      const near = p => {
        const s = ctx.s, G = geo(s);
        if (s.m === 'order') { let b = -1, bd = 1e9; s.slots.forEach((_, j) => { const [x, y] = G.slot(j), d = Math.hypot(p[0] - x - G.cw / 2, p[1] - y - G.ch / 2); if (d < bd) { bd = d; b = j; } }); return bd < G.cw * 1.4 ? b : -1; }
        if (s.m === 'sort') { if (p[1] < G.gy - 10) return -1; return s.groups.findIndex((_, j) => p[0] >= G.gx(j) && p[0] <= G.gx(j) + G.gw); }
        return -1;
      };
      window.AwsajW1.gestures(ctx, {
        grab: el => { const s = ctx.s, c = el.closest && el.closest('[data-c]'); return c && (s.m === 'order' || s.m === 'sort') ? { i: +c.dataset.c } : null; },
        over: (ref, p) => { const s = ctx.s, j = near(p); return { text: j < 0 ? '' : s.m === 'order' ? s.slots[j] : s.groups[j], go: j >= 0 }; },
        drop: (ref, p) => { const s = ctx.s, j = near(p); if (j < 0) { if (s.at[ref.i] >= 0) return ctx.act(() => { s.at[ref.i] = -1; }); return ctx.draw(); } ctx.act(() => def.put(s, ref.i, j)); },
        noRing: () => true,
      });
    },
    summary: ctx => { const s = ctx.s; return { m: s.m, at: s.at, done: done(s) }; },
    help: [{ demo: 'tap', say: 'Drag a card to its place. Or tap a card, then tap the place.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Point and say: "First ..., then ..., finally ...".', 'Ask "How do you know it comes first?"'],
    coach: [HELPBTN],
    geo, parse,
  };

  /* ---------------- drawing */
  function card(w, x, y, cw, ch, o = {}) {
    const pic = picOf(w) && !o.word, fill = o.fill || '#fff', st = o.stroke || '#b9c2cc', sw = o.sw || 2.5;
    let g = `<g data-c="${o.i}" class="oc-card"><rect class="w2-hit" x="${x - 4}" y="${y - 4}" width="${cw + 8}" height="${ch + 8}" rx="16" fill="transparent"/>` +
      `<rect x="${x}" y="${y}" width="${cw}" height="${ch}" rx="14" fill="${fill}" stroke="${st}" stroke-width="${sw}"/>`;
    if (o.q) g += `<text x="${x + cw / 2}" y="${y + ch / 2 + 16}" text-anchor="middle" font-size="${Math.min(48, ch * 0.6)}" font-weight="800" fill="${BLUE}" pointer-events="none">?</text>`;
    else if (pic) {
      const fs = Math.max(16, Math.min(22, cw * 0.16));
      g += picSVG(w, x + 6, y + 6, cw - 12, ch - fs - 16) +
        `<text x="${x + cw / 2}" y="${y + ch - 9}" text-anchor="middle" font-size="${fs}" font-weight="800" fill="${o.ink || INK}" pointer-events="none">${esc(w)}</text>`;
    } else {
      const fs = Math.min(o.fs || 30, (cw - 12) / (String(w).length * 0.56));
      g += `<text x="${x + cw / 2}" y="${y + ch / 2 + fs * 0.36}" text-anchor="middle" font-size="${fs}" font-weight="800" fill="${o.ink || INK}" pointer-events="none">${esc(w)}</text>`;
    }
    return g + (o.badge ? `<g pointer-events="none"><circle cx="${x + cw - 4}" cy="${y + 4}" r="17" fill="#fff" stroke="${o.badgeC || INK}" stroke-width="2.5"/><text x="${x + cw - 4}" y="${y + 12}" text-anchor="middle" font-size="22" font-weight="800" fill="${o.badgeC || INK}">${esc(o.badge)}</text></g>` : '') + '</g>';
  }
  const pill = (x, y, w, t, on) => `<rect x="${x}" y="${y}" width="${w}" height="34" rx="17" fill="${on ? '#e8f0fc' : '#eef1f5'}"/>` +
    `<text x="${x + w / 2}" y="${y + 25}" text-anchor="middle" font-size="22" font-weight="800" fill="${on ? BLUE : '#3a4654'}" pointer-events="none">${esc(t)}</text>`;
  const arrow = (x1, x2, y, c = GREY) => `<path d="M${x1} ${y} H${x2}" stroke="${c}" stroke-width="4" stroke-linecap="round"/><path d="M${x2 + 2} ${y} l-14 -9 v18z" fill="${c}"/>`;
  const DRAW = {
    order(ctx, s, G) {
      let g = '';
      const all = !!s.all;
      s.slots.forEach((t, j) => {
        const [x, y] = G.slot(j), filled = s.at.includes(j);
        g += pill(x + 6, y - 44, G.cw - 12, t, filled) +
          `<g data-slot="${j}"><rect x="${x}" y="${y}" width="${G.cw}" height="${G.ch}" rx="14" fill="${s.sel >= 0 ? '#f3f8ff' : '#fafbfc'}" stroke="${s.sel >= 0 ? BLUE : '#b9c2cc'}" stroke-width="2.5" stroke-dasharray="8 7"/></g>`;
      });
      const [ax0] = G.slot(0), [ax1] = G.slot(s.slots.length - 1);
      g += arrow(ax0 + 10, ax1 + G.cw - 14, G.y0 + G.ch + 28);
      g += `<text x="12" y="${G.ty - 12}" font-size="18" font-weight="700" fill="${GREY}">Cards</text>`;
      // the tray's order is mixed up, so the cards do not start in their right order
      const tray = s.cards.map((_, i) => i).sort((a, b) => ((a * 7 + 3) % 5) - ((b * 7 + 3) % 5) || a - b);
      if (tray.every((c, k) => s.want[c] === k) && tray.length > 1) tray.reverse();
      s.cards.forEach((w, i) => {
        const a = all ? s.want[i] : s.at[i], [x, y] = a >= 0 ? G.slot(a) : G.tray(tray.indexOf(i)), lit = s.lit.includes(i);
        const good = a >= 0 && a === s.want[i] && (all || s.fin);
        g += card(w, x, y, G.cw, G.ch, { i, fill: lit ? C_Y : '#fff', stroke: s.sel === i ? BLUE : good ? BLUE : lit ? C_YB : '#b9c2cc', sw: s.sel === i || good ? 4.5 : 2.5, ink: good ? BLUE : INK });
      });
      return g;
    },
    sort(ctx, s, G) {
      let g = '';
      const all = !!s.all, cnt = s.groups.map(() => 0);
      s.groups.forEach((t, j) => {
        const x = G.gx(j), sky = /^(day|night)$/.test(lc(t)) ? picOf(lc(t) === 'day' ? 'sun' : 'moon') : null;
        g += `<g data-grp="${j}"><rect x="${x}" y="${G.gy}" width="${G.gw}" height="${G.gh}" rx="20" fill="${s.sel >= 0 ? '#f3f8ff' : '#fafbfc'}" stroke="${lc(t) === 'night' ? '#1f2d5c' : lc(t) === 'day' ? '#f2a900' : '#9aa5b1'}" stroke-width="5"/></g>` +
          (sky ? `<svg x="${x + 10}" y="${G.gy + 8}" width="52" height="40" viewBox="0 0 ${sky[0]} ${sky[1]}">${sky[2]}</svg>` : '') +
          `<text x="${x + G.gw / 2 + (sky ? 20 : 0)}" y="${G.gy + 36}" text-anchor="middle" font-size="26" font-weight="800" fill="${INK}" pointer-events="none">${esc(t)}</text>`;
      });
      s.cards.forEach((w, i) => {
        const a = all ? s.want[i] : s.at[i], lit = s.lit.includes(i);
        let x, y, cw = G.cw, ch = G.ch;
        if (a >= 0) { const [gx, gy, sc] = G.inG(a, cnt[a]++); x = gx; y = gy; cw *= sc; ch *= sc; } else [x, y] = G.tray(i);
        const good = a >= 0 && a === s.want[i] && all;
        g += card(w, x, y, cw, ch, { i, fill: lit ? C_Y : '#fff', stroke: s.sel === i || good ? BLUE : lit ? C_YB : '#b9c2cc', sw: s.sel === i || good ? 4.5 : 2.5, ink: good ? BLUE : INK });
      });
      return g;
    },
    pick(ctx, s, G) {
      let g = '';
      s.cards.forEach((w, i) => {
        const [x, y] = G.card(i), on = (s.all ? s.want : s.at) === i, lit = s.lit.includes(i);
        g += card(w, x, y, G.cw, G.ch, { i, fill: lit ? C_Y : '#fff', stroke: on ? BLUE : lit ? C_YB : '#b9c2cc', sw: on ? 7 : 2.5, ink: on ? BLUE : INK });
      });
      return g;
    },
    strip(ctx, s, G) {
      let g = '';
      if (!s.ring) {
        const [x0, y0] = G.at(0);
        g += `<text x="${x0}" y="${y0 - 12}" font-size="20" font-weight="700" fill="${GREY}">${s.days ? 'The week starts on Sunday' : 'The year starts in January'}</text>`;
        if (!s.days) { const [xa, ya] = G.at(5), [xb, yb] = G.at(6); g += `<path d="M${xa + G.cw / 2} ${ya + G.ch + 4} C ${xa + G.cw / 2} ${ya + G.ch + 40}, ${xb + G.cw / 2} ${yb - 40}, ${xb + G.cw / 2} ${yb - 6}" fill="none" stroke="${GREY}" stroke-width="3" stroke-dasharray="6 6"/>`; }
      } else g += `<circle cx="${G.W / 2}" cy="${G.H / 2}" r="150" fill="none" stroke="#e5e8ec" stroke-width="3"/><text x="${G.W / 2}" y="${G.H / 2 + 8}" text-anchor="middle" font-size="24" font-weight="800" fill="${GREY}">1 year</text>`;
      const ans = s.all ? s.ans : [];
      s.items.forEach((w, i) => {
        const [x, y] = G.at(i), hid = s.hide.includes(i) && !s.open[i] && !s.all, isA = ans.includes(i) || (s.open[i] && s.ans.includes(i)) || s.lit2 === i;
        const mk = i === s.mk || i === s.to, lit = s.lit.includes(i), tap = s.tap === i;
        const fill = mk ? C_Y : lit ? C_O : (s.days && (i === 5 || i === 6)) ? '#fde7ef' : '#fff';
        const stroke = isA || tap ? BLUE : mk ? C_YB : lit ? C_OB : '#b9c2cc';
        g += card(s.days || s.ring ? w : w, x, y, G.cw, G.ch, { i, word: true, q: hid, fill, stroke, sw: isA || tap ? 5 : 2.5, ink: isA ? BLUE : INK, fs: 26,
          badge: s.cnt && i < s.cnt ? String(i + 1) : '', badgeC: s.cnt && i === s.cnt - 1 && (s.rev.n || s.all) ? BLUE : INK });
      });
      // the move: an orange arrow from the marker one card on (after) or back (before)
      if (s.mk >= 0 && (s.ask === 'after' || s.ask === 'before') && s.lit.length && !s.ring) {
        const j = s.ans[0], [xa, ya] = G.at(s.mk), [xb, yb] = G.at(j);
        if (ya === yb) { const y = ya + G.ch + 22, a = xa + G.cw / 2, b = xb + G.cw / 2; g += `<path d="M${a} ${y} Q ${(a + b) / 2} ${y + 34} ${b} ${y}" fill="none" stroke="${C_OB}" stroke-width="4"/><path d="${TK.util.jumpHead(a, y, (a + b) / 2, y + 34, b, y, 4)}" fill="${C_OB}"/>`; }
      }
      return g;
    },
    lineup(ctx, s, G) {
      let g = '';
      const L = lineupNow(s), [fx] = G.at(0);
      // the flag at the front (on the left)
      g += `<g transform="${s.right ? `translate(${G.W} 0) scale(-1 1)` : 'scale(1)'}"><path d="M30 ${G.sz + 70} V40" stroke="${INK}" stroke-width="5" stroke-linecap="round"/><path d="M32 42 h44 l-12 14 l12 14 h-44z" fill="#e53935" stroke="${INK}" stroke-width="2.5"/></g>` +
        `<text x="${s.right ? G.W - 30 : 30}" y="${G.sz + 98}" text-anchor="middle" font-size="20" font-weight="800" fill="${INK}">front</text>`;
      g += `<path d="M20 ${60 + G.sz + 8} H${G.W - 16}" stroke="#c9ced6" stroke-width="4"/>`;
      s.items.forEach((it, i) => {
        const gone = s.gone && i === s.rem, p = L.indexOf(i), slot = s.gone ? (gone ? -1 : p) : i;
        const [x, y] = slot >= 0 ? G.at(slot) : [G.at(i)[0], 4];
        const mk = i === s.mk, lit = s.lit.includes(i), seen = s.seen[i] || (s.all && mk) || s.showAll;
        const fill = COLS[it.color] || P1.kindCol(it.kind);
        g += `<g data-it="${i}" opacity="${gone ? 0.35 : 1}"><rect class="w2-hit" x="${x - 6}" y="${y - 6}" width="${G.sz + 12}" height="${G.sz + 12}" rx="14" fill="transparent"/>` +
          (mk || lit ? `<rect x="${x - 6}" y="${y - 6}" width="${G.sz + 12}" height="${G.sz + 12}" rx="16" fill="${mk ? C_Y : C_O}" stroke="${mk ? C_YB : C_OB}" stroke-width="3"/>` : '') +
          P1.pic(it.kind, fill, x, y, G.sz) + (gone ? `<path d="M${x} ${y} L${x + G.sz} ${y + G.sz} M${x + G.sz} ${y} L${x} ${y + G.sz}" stroke="#c0392b" stroke-width="6" stroke-linecap="round"/>` : '') + '</g>';
        if (!gone) {
          const isA = s.all && mk, txt = seen ? ORD(p + 1) : '?';
          g += `<g pointer-events="none"><rect x="${x + G.sz / 2 - 36}" y="${y + G.sz + 22}" width="72" height="44" rx="12" fill="#fff" stroke="${isA ? BLUE : '#b9c2cc'}" stroke-width="${isA ? 4 : 2.5}"/>` +
            `<text x="${x + G.sz / 2}" y="${y + G.sz + 53}" text-anchor="middle" font-size="26" font-weight="800" fill="${isA || (seen && !s.all && s.seen[i] && mk) ? BLUE : txt === '?' ? GREY : INK}">${txt}</text></g>`;
        }
      });
      return g;
    },
  };

  /* ---------------- Show me plans (null when the set-up has no one answer) */
  const EQ = TK.EQ;
  const PLAN = {
    order(s) {
      if (s.cards.length < 2) return null;
      const seq = s.slots.map((_, j) => s.cards[s.want.indexOf(j)]);
      if (seq.some(x => x == null)) return null;
      const steps = [{ say: `Look at the ${s.cards.length} cards. What happens first?`, run: S => { S.lit = S.cards.map((_, i) => i); } }];
      seq.forEach((w, j) => {
        const i = s.cards.indexOf(w), last = j === seq.length - 1;
        steps.push({ say: `${s.slots[j]}: ${last ? SP('a', w) : B(w)}.` + (last ? EQ.end(whyOrder(seq), seq.map((x, k) => `${s.slots[k]} ${B(x)}.`).join(' ')) : ''),
          run: S => { S.lit = []; S.at[i] = j; if (last) S.fin = true; } });
      });
      return { eq: () => '', steps, hint: 'Drag each card to its place.', hidden: true };
    },
    sort(s) {
      if (s.want.some(g => g < -1) || !s.want.some(g => g >= 0)) return null;
      const steps = [{ say: `Look at each card. Which group?`, run: S => { S.lit = S.cards.map((_, i) => i); } }];
      s.cards.forEach((w, i) => {
        const g = s.want[i];
        steps.push({ say: g >= 0 ? `${cap(w)} goes in ${B(s.groups[g])}.` : `${cap(w)}: not in a group.`, run: S => { S.lit = []; S.at[i] = g; } });
      });
      const whys = [...new Set(s.want.filter(g => g >= 0).map(g => WHYG[lc(s.groups[g])]).filter(Boolean))].join(' ') || 'Each card matches its group.';
      const last = steps[steps.length - 1];
      last.say = last.say.replace(/<b>([^<]*)<\/b>\.$/, (m, x) => `${SP('a', x)}.`) + EQ.end(whys, s.cards.map((w, i) => s.want[i] >= 0 ? `${cap(w)}: ${B(s.groups[s.want[i]])}.` : '').filter(Boolean).join(' '));
      return { eq: () => '', steps, hint: 'Drag each card to its group.', hidden: true };
    },
    pick(s) {
      const w = s.cards[s.want], other = s.cards[1 - s.want];
      const why = s.set === 'day and night' ? (s.ask === 'night' ? 'The moon and stars come out at night.' : 'The sun is out in the day.') : whyOrder([s.cards[s.tags.indexOf('first')], s.cards[s.tags.indexOf('then')]]);
      const q = s.ask === 'first' ? 'Which comes first?' : `Which one is ${s.ask === 'night' ? 'night' : 'day'}?`;
      const steps = [
        { say: `Look at both pictures. ${q}`, run: S => { S.lit = [0, 1]; } },
        { say: `This one: ${SP('a', w)}.` + EQ.end(why, s.ask === 'first' ? `First ${B(w)}. Then ${B(other)}.` : `${cap(w)} is ${B(s.ask)}.`), run: S => { S.lit = []; S.at = s.want; } },
      ];
      return { eq: d => `<span class="eq-op">${esc(q)}</span>${EQ.a(w, d)}`, steps, hint: 'Tap the picture.', hidden: true };
    },
    strip(s) {
      const it = s.items, U = s.days ? 'day' : 'month';
      if (s.counting) {
        const n = it.length;
        return { eq: d => `<span class="eq-op">${s.days ? 'Days in a week' : 'Months in a year'}</span><span class="eq-op">=</span>${EQ.a(n, d)}`, hidden: true, hint: 'Tap Count, then count the cards.',
          steps: [{ say: `Start at ${B(it[0])}.`, run: S => { S.lit = [0]; } },
            { say: `Count each card: 1, 2, 3 ... up to ${SP('a', n)}.` + EQ.end(`There are ${n} ${U}s, then it starts again.`, `${s.days ? 'A week' : 'A year'} has ${B(n)} ${U}s.`), run: S => { S.lit = []; S.cnt = n; S.rev.n = true; } }] };
      }
      if (!s.ans.length) return null;
      const A = s.ans.map(i => it[i]);
      if (s.mk >= 0 && (s.ask === 'after' || s.ask === 'before')) {
        const m = it[s.mk], a = A[0], wrap = s.ask === 'after' ? s.mk === it.length - 1 : s.mk === 0;
        return { eq: d => `<span class="eq-op">The ${U} ${s.ask}</span>${EQ.g(m)}<span class="eq-op">is</span>${EQ.a(a, d)}`, hidden: true, hint: `Find ${m}. Then tap the ${U} ${s.ask} it.`,
          steps: [{ say: `Find ${SP('y', m)}.`, run: S => { S.lit = []; } },
            { say: `${s.ask === 'after' ? 'Move 1 card on' : 'Move 1 card back'}${wrap ? (s.ask === 'after' ? ': the end, so start again' : ': the start, so go to the end') : ''}.`, run: S => { S.lit = [s.ans[0]]; } },
            { say: `The ${U} ${s.ask} ${m} is ${SP('a', a)}.` + EQ.end(s.ask === 'after' ? `${a} comes next after ${m}.` : `${a} comes just before ${m}.`, `${B(a)} is ${s.ask} ${B(m)}.`), run: S => { S.lit = []; S.lit2 = s.ans[0]; } }] };
      }
      if (s.ask === 'between') {
        const m = it[s.mk], t = it[s.to];
        return { eq: d => `<span class="eq-op">Between</span>${EQ.g(m)}<span class="eq-op">and</span>${EQ.g(t)}${EQ.a(A.join(', '), d)}`, hidden: true,
          steps: [{ say: `Find ${SP('y', m)} and ${SP('y', t)}.`, run: S => { S.lit = []; } },
            { say: `The ${U}s in the middle: ${SP('a', A.join(', '))}.` + EQ.end(`They come after ${m} and before ${t}.`, `${A.map(B).join(', ')} are between.`), run: S => { S.lit = s.ans.slice(); } }] };
      }
      // the hidden cards: say the order up to the gap
      const h = s.ans[0], from = Math.max(0, h - 2), lead = it.slice(from, h);
      return { eq: d => `<span class="eq-op">The missing ${U}</span>${EQ.a(A.join(', '), d)}`, hidden: true, hint: `Say the ${U}s in order. Tap the ? to check.`,
        steps: [{ say: `Start at ${B(it[0])}. Say the ${U}s in order.`, run: S => { S.lit = [0]; } },
          ...(lead.length ? [{ say: `${lead.map(B).join(', ')}, ...`, run: S => { S.lit = lead.map((_, k) => from + k); } }] : []),
          { say: `The missing ${U} is ${SP('a', A.join(', '))}.` + EQ.end(lead.length ? `${A[0]} comes after ${lead[lead.length - 1]}.` : `${A[0]} is the first ${U}.`, (lead.length ? `${B(lead[lead.length - 1])}, then ${B(A[0])}.` : `${B(A[0])} comes first.`)), run: S => { S.lit = []; S.open = {}; s.ans.forEach(i => { S.open[i] = true; }); } }] };
    },
    lineup(s) {
      if (s.mk < 0 && s.rem < 0) return null;
      const name = i => `${s.items[i].color ? s.items[i].color + ' ' : ''}${s.items[i].kind}`;
      const steps = [{ say: 'Find the flag. The front is next to the flag.', run: S => { S.lit = [0]; } }];
      if (s.rem >= 0) steps.push({ say: `The ${name(s.rem)} leaves the line. Count again from the flag.`, run: S => { S.lit = []; S.gone = true; S.seen = {}; } });
      if (s.mk < 0) { steps.push({ say: 'Count from the front: 1st, 2nd, 3rd ...', run: S => { S.showAll = true; } }); return { eq: () => '', steps, hidden: true }; }
      const S0 = Object.assign({}, s, { gone: s.rem >= 0 }), p = lineupNow(S0).indexOf(s.mk) + 1;
      if (p <= 0) return null;
      const L = lineupNow(S0);
      steps.push({ say: `Count from the front: ${L.slice(0, p).map((_, k) => k + 1 === p ? SP('a', ORD(k + 1)) : ORD(k + 1)).join(', ')}.`, run: S => { S.lit = L.slice(0, p - 1); } });
      steps.push({ say: `The ${name(s.mk)} is ${SP('a', ORD(p))}.` + EQ.end(`It is number ${p} from the front.`, `The ${B(name(s.mk))} is ${B(ORD(p))}.`), run: S => { S.lit = []; S.seen = {}; S.seen[s.mk] = true; } });
      return { eq: d => `<span class="eq-op">The ${esc(name(s.mk))} is</span>${EQ.a(ORD(p), d)}`, steps, hint: 'Tap a thing to see its place.', hidden: true };
    },
  };

  /* ---------------- Show me for the problem on the slide. S.dm: { k: 'o' cards to slots | 'g' cards to groups | 's' days or months in a row | 'l' a line of things, cards, at, hi, ans, res, n } */
  const SM = window.AwsajSM; let NOW = null, POS = {}, WAS = {}, NST = null;
  const els = q => NOW ? [...NOW.querySelectorAll(q)] : [], one = i => els(`[data-k="${i}"]`)[0], slide = (q, ids) => ids.forEach(i => { const a = WAS[i], b = POS[i], e = one(i); if (a && b && e) q.move(e, { dx: a[0] - b[0], dy: a[1] - b[1] }); });
  const tw = (t, z) => String(t).length * z * 0.57, TX = (x, y, t, z, c, max) => `<text x="${x}" y="${y}" font-size="${Math.min(z, max ? max / Math.max(1, tw(t, 1)) : z)}" font-weight="800" fill="${c || INK}" text-anchor="middle" dominant-baseline="middle">${esc(t)}</text>`;
  function drawDm(ctx, D) {
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, on = rm.w > 40 && rm.h > 40, W = 900, fz = on ? Math.max(26, Math.min(42, 17 * W / rm.w)) : 27, H0 = on ? Math.min(1050, W * rm.h / rm.w) : 600, g = [], C = D.cards, n = C.length, pic = C.some(w => picOf(w)) && D.k !== 's';
    const low = fz * (D.k === 'l' ? 8 : D.k === 's' ? (n > 7 ? 9 : 5.5) : (pic ? 6.5 : 4.2) + (D.at && D.at.some(a => a < 0) ? (pic ? 5 : 2.4) : 0)), rh = D.res && H0 - fz * 2.4 >= low ? fz * 2.4 : 0, H = Math.max(low, H0); if (D.n !== NST) { WAS = POS; NST = D.n; } POS = {};
    const card = (i, x, y, w, h, o = {}) => { const hi = (D.hi || []).includes(i), an = (D.ans || []).includes(i), p = pic && picOf(C[i]), tz = fz * 1.15; POS[i] = [x, y];
      g.push(`<g data-k="${i}"><rect x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="14" fill="${an ? '#eaf1fc' : o.fill || (hi ? C_Y : '#fff')}" stroke="${an ? BLUE : hi ? C_YB : INK}" stroke-width="${an ? 8 : 4}"${o.q ? ' stroke-dasharray="12 9"' : ''}/>${p ? picSVG(C[i], x - w / 2 + 8, y - h / 2 + 8, w - 16, h - tz * 1.5 - 12) + TX(x, y + h / 2 - tz * .8, C[i], tz, an ? BLUE : INK, w - 12) : o.q ? TX(x, y + 2, '?', tz * 1.4, BLUE) : TX(x, y + 2, C[i], tz * 1.15, an ? BLUE : INK, w - 12)}</g>`); };
    const slot = (x, y, w, h, t, c) => g.push(`<rect data-slot="1" x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="16" fill="#f6f8fa" stroke="${c || '#9aa5b1'}" stroke-width="5"/>`);
    if (D.k === 'o') {
      const tray = D.at.some(a => a < 0), lh = fz * 1.7, h1 = H - rh - lh - 10, y1 = lh, th = tray ? h1 * .44 : 0, sh = h1 - th - (tray ? 14 : 0), cw = Math.min(260, W / n - 16), ch = Math.min(sh - 8, pic ? cw * 1.15 : fz * 3), X = j => W / 2 + (j - (n - 1) / 2) * (cw + (n > 3 ? 14 : 34));
      D.slots.forEach((t, j) => { g.push(`<g data-lab="${j}">${TX(X(j), lh * .5, D.num ? `${t}: ${j + 1}` : t, fz * 1.2, INK, cw)}</g>`); slot(X(j), y1 + sh / 2, cw, ch); if (j) g.push(`<path d="M${X(j - 1) + cw / 2 + 3} ${y1 + sh / 2} H${X(j) - cw / 2 - 6}" stroke="${INK}" stroke-width="5"/><path d="M${X(j) - cw / 2 - 2} ${y1 + sh / 2}l-12 -10v20z" fill="${INK}"/>`); });
      const tr = D.tray.filter(i => D.at[i] < 0), tch = Math.min(th - 12, ch), tcw = Math.min(cw, pic ? Math.max(tch * 1.05, 150) : cw); if (tray) { const ty = H - rh - th / 2; g.push(`<rect x="2" y="${ty - th / 2}" width="${W - 4}" height="${th - 2}" rx="14" fill="#f1f3f6"/>`); tr.forEach((i, j) => card(i, W / 2 + (j - (tr.length - 1) / 2) * (tcw + 24), ty, tcw, tch)); } D.at.forEach((a, i) => { if (a >= 0) card(i, X(a), y1 + sh / 2, cw - 6, ch - 6); });
    } else if (D.k === 'g') {
      const G = D.groups, m = G.length, tray = D.at.some((a, i) => a < 0 && !(D.out || []).includes(i)) || D.keep, lh = fz * 1.8, th = tray ? (H - rh) * (pic ? .4 : .28) : 0, gh = H - rh - th - 8, gw = W / m - 12;
      G.forEach((t, j) => { const x = W / m * (j + .5), c = lc(t) === 'night' || lc(t) === 'evening' ? '#1f2d5c' : lc(t) === 'day' || lc(t) === 'morning' ? '#d99100' : '#1e8a4c'; slot(x, gh / 2 + 3, gw, gh - 6, t, c); g.push(`<g data-lab="${j}">${TX(x, lh * .6 + 6, t, fz * 1.35, c, gw - 20)}</g>`); const L = D.at.map((a, i) => a === j ? i : -1).filter(i => i >= 0), k = L.length, cw = Math.min(230, (gw - 24) / Math.max(1, k) - 8), ch = Math.min(gh - lh - 26, pic ? cw * 1.2 : fz * 2.4); L.forEach((i, q) => card(i, x + (q - (k - 1) / 2) * (cw + 8), lh + (gh - lh) / 2, cw, ch)); });
      if (tray) { const L = D.at.map((a, i) => a < 0 ? i : -1).filter(i => i >= 0), y = H - rh - th / 2, h = th - 14, w = Math.min(210, (W - 10) / Math.max(4, n) - 10); g.push(`<rect x="2" y="${y - th / 2 + 2}" width="${W - 4}" height="${th - 4}" rx="14" fill="#f1f3f6"/>`); L.forEach((i, j) => card(i, W / 2 + (j - (L.length - 1) / 2) * (w + 10), y, w, h)); }
    } else if (D.k === 's') {
      const per = n > 7 ? 4 : n, rows = Math.ceil(n / per), cw = W / per, ah = rows > 1 ? 0 : fz * 3.2, rhh = (H - rh - ah) / rows, ch = Math.min(rows > 1 ? rhh - 12 : 170, rows > 1 ? 130 : rhh * .8), X = i => (i % per + .5) * cw, Y = i => ah + (Math.floor(i / per) + .5) * rhh, nw = D.now || [];
      C.forEach((w, i) => { const q = (D.q || []).includes(i); card(i, X(i), Y(i), cw - 10, ch, { q, fill: D.pink && (i === 5 || i === 6) ? '#fbdce8' : D.pink === 2 && i < 5 ? '#dbe9fb' : '' }); if ((D.num || 0) > i) g.push(`<g data-num="${i}"><circle cx="${X(i) - cw / 2 + 24}" cy="${Y(i) - ch / 2 + 4}" r="${fz * .72}" fill="#fff" stroke="${BLUE}" stroke-width="4"/>${TX(X(i) - cw / 2 + 24, Y(i) - ch / 2 + 6, i + 1, fz * .95, BLUE)}</g>`); if (nw.length && nw[0] === i && !rows > 1) void 0; });
      if (nw.length && rows === 1) g.push(TX(X(nw[0]), Y(0) + ch / 2 + fz * .9, nw[1], fz * 1.1, '#8a6500')); if (D.hop) { const [a, b] = D.hop, y = Y(0) - ch / 2 - 8; if (rows === 1) { const far = Math.abs(a - b) > 1, up = far ? ah * 1.5 : ah * 1.35; g.push(`<path data-hop="1" d="M${X(a)} ${y}Q${(X(a) + X(b)) / 2} ${y - up} ${X(b)} ${y}" fill="none" stroke="${C_OB}" stroke-width="7"/>`, TX((X(a) + X(b)) / 2, y - up * .5 - fz * .8, D.hopT, fz * 1.05, INK)); } }
    } else {
      const m = D.items.length, R = D.right, lh = fz * 2.2, y = (H - rh - lh) / 2 + 4, z = Math.min(170, (W - 110) / m - 14, H - rh - lh - 30), X = i => { const x = 100 + (W - 110) / m * (i + .5); return R ? W - x : x; }, fx = R ? W - 44 : 44, d = R ? -1 : 1;
      g.push(`<path d="M${fx} ${y + z / 2} V${y - z / 2 - 6}" stroke="${INK}" stroke-width="8" stroke-linecap="round"/><path d="M${fx} ${y - z / 2 - 4}l${50 * d} 20l${-50 * d} 20z" fill="#e53935" stroke="${INK}" stroke-width="4"/>`, TX(fx, y + z / 2 + lh * .5, 'front', fz * 1.05, INK, 92), `<path d="M8 ${y + z / 2 + 8}H${W - 8}" stroke="#9aa5b1" stroke-width="6"/>`);
      let p = 0; D.items.forEach((it, i) => { const gone = D.gone === i, hi = (D.hi || []).includes(i), an = (D.ans || []).includes(i), wh = D.white && !(D.paint || []).includes(i); if (!gone) p++; POS[i] = [X(i), y];
        g.push(`<g data-k="${i}">${hi || an ? `<rect x="${X(i) - z / 2 - 6}" y="${y - z / 2 - 6}" width="${z + 12}" height="${z + 12}" rx="16" fill="${an ? '#eaf1fc' : C_Y}" stroke="${an ? BLUE : C_YB}" stroke-width="${an ? 8 : 5}"/>` : ''}<g opacity="${gone ? .3 : 1}">${P1.pic(it.kind, wh ? '#fff' : COLS[it.color] || P1.kindCol(it.kind), X(i) - z / 2 + 4, y - z / 2 + 4, z - 8)}</g>${gone ? `<path data-x="1" d="M${X(i) - z / 2} ${y - z / 2}l${z} ${z}m0 ${-z}l${-z} ${z}" stroke="#c0392b" stroke-width="9"/>` : ''}</g>`);
        if (!gone && p <= (D.num || 0)) g.push(`<g data-num="${i}">${TX(X(i), y + z / 2 + lh * .5, D.words && D.num >= p ? ORD(p) + ' ' + D.words[p - 1] : ORD(p), fz * 1.35, an ? BLUE : INK, (W - 110) / m - 4)}</g>`); });
    }
    if (rh) { const z = Math.min(fz * 1.45, (W - 60) / Math.max(1, tw(D.res, 1))), bw = Math.min(W - 16, tw(D.res, z) + 56); g.push(`<g data-res="1"><rect x="${W / 2 - bw / 2}" y="${H - rh + 6}" width="${bw}" height="${rh - 14}" rx="16" fill="#fff" stroke="${BLUE}" stroke-width="5"/>${TX(W / 2, H - rh / 2 + 1, D.res, z, BLUE)}</g>`); }
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Sequence cards">${g.join('')}</svg>`; NOW = ctx.v.box.querySelector('svg'); size(ctx, W, H);
  }
  const dot = t => /[.?!]$/.test(String(t).replace(/<[^>]+>/g, '')) ? t : t + '.', AND = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  function planOf(s, I) {
    const T = I.text, Q = I.low, near = lc(I.answer + (I.exact ? '' : ' ' + I.how.join(' ') + ' ' + T.split(/[?.]/).pop())), { y, o, a } = SM, st = []; let cur = {}, k = 0;
    const push = (say, d, mo) => { const D = JSON.parse(JSON.stringify(Object.assign(cur, d, { n: ++k + '|' + T.slice(0, 40) }))); st.push({ say, run: S => { S.dm = JSON.parse(JSON.stringify(D)); }, mo }); }, end = (say, why, echo, d, mo) => push(say + SM.end(why, echo), Object.assign({ hi: [] }, d), q => { if (mo) mo(q); q.fade(els('[data-res]')); }), ringA = q => q.ring(els('[data-k]').filter(e => (cur.ans || []).includes(+e.dataset.k)));
    const fin = (kind, l, v) => ({ kind, eq: d => `${TK.EQ.op(l)}${TK.EQ.op('=')}${TK.EQ.a(v, d)}`, steps: st }), V = /true.{0,20}false|yes.{0,8}no\b/i.test(T) ? cap((/\b(true|false|yes|no)\b/.exec(near) || [])[1] || '') : '';

    if (s.m === 'order') {
      if (/a\.m\. or p\.m\./.test(Q) || /at night|\bday after/.test(Q)) return null; const n = s.cards.length, seq = s.slots.map((_, j) => s.want.indexOf(j)), W0 = seq.map(i => s.cards[i]); if (n < 2 || n > 4 || W0.some(w => w == null)) return null;
      const time = W0.every(w => /\d.*[ap]\.m\./.test(w)), num = W0.every(w => /^[\d,]+$/.test(w)), verbs = W0.every(w => VERB[lc(w)] || /^(wake up|play|go to|eat|brush)/.test(lc(w))), find = t => W0.findIndex(w => t.includes(lc(w)) || lc(w) === 'house' && /house|home/.test(t));
      const why = time ? 'The a.m. times come first. The p.m. times come after 12:00.' : num ? `${W0[0]} is the smallest. ${W0[n - 1]} is the greatest.` : lc(W0[0]) === 'house' ? 'We leave the house. Then we get to school.' : lc(W0[0]) === 'morning' ? 'The day starts in the morning.' : whyOrder(W0), L = s.slots;
      let ans = null, l = 'Order', v = '', say = ''; const claim = /says:? ?[“"]([^”"]+)/.exec(T), numb = /write 1, 2, 3/.test(Q);
      if (claim) { let ok = null; const c = lc(claim[1]); if (/right order/.test(c)) { const p = W0.map(w => Q.indexOf(lc(w), Q.indexOf('false.') > 0 ? Q.indexOf('false.') : 0)); if (p.some(x => x < 0)) return null; ok = p.every((x, i) => !i || x > p[i - 1]); } else { const p = W0.map(w => c.search(new RegExp(lc(w).replace('wake up', 'wake up').replace('school', 'school')))), bf = /before/.test(c); if (p.some(x => x < 0) || n !== 2) return null; ok = (p[0] < p[1]) === bf; } if (V !== (ok ? 'True' : 'False')) return null; ans = []; l = 'True or False'; v = V; say = `The right order is ${AND(W0.map(w => `<b>${esc(w)}</b>`))}. ${claim && ok ? 'It matches.' : 'It does not match.'} The answer is ${a(V)}.`; }
      else if (/before\s+after/.test(Q)) { const m = /(\w[\w ]*?) before\s+after (?:the )?(\w+)/.exec(Q.replace(/.*circle the word\.\s*/, '')), i = m && find(m[1].replace(/^.*?(brush|breakfast)/, '$1')), j = m && find(m[2]); if (!m || i < 0 || j < 0 || i === j) return null; v = i < j ? 'before' : 'after'; if (I.exact && !near.includes(v)) return null; l = 'The word'; ans = [seq[i]]; say = `${cap(W0[i])} is ${i < j ? 'first' : 'next'}. So it comes ${a(v)} ${W0[j]}.`; }
      else if (/draw something you do after/.test(Q)) { const j = find(Q.slice(Q.indexOf('after'))); if (j < 0 || j === n - 1) return null; const R = W0.slice(j + 1); ans = R.map((_, i) => seq[j + 1 + i]); l = 'Draw'; v = R.join(' or '); say = `After ${W0[j]}, we can ${R.map(w => a(verb(w))).join(' or ')}. Yours can be different.`; }
      else { let j = -1; const m = [...Q.matchAll(/(before|after) (?:the )?(\w+)/g)].find(z => find(z[2]) >= 0); if (m && find(m[2]) >= 0) j = m[1] === 'before' ? find(m[2]) - 1 : find(m[2]) + 1; else if (/first\b|earlier|just starting|comes before/.test(Q) && !/order the|in order|first, then|first ,/.test(Q)) j = 0; else if (/happens next|finally\b|has finished/.test(Q) && !/order the/.test(Q)) j = n - 1; else if (/in the morning/.test(Q)) j = find(Q.replace(/^.*in the morning/, '')) >= 0 ? find(Q.replace(/^.*in the morning/, '')) : 0;
        if (j >= 0) { if (j >= n || I.exact && !near.includes(lc(W0[j])) && !/finished|starting/.test(Q)) return null; ans = [seq[j]]; l = /draw/.test(Q) ? 'Draw' : /circle/.test(Q) ? 'Circle' : 'Answer'; v = W0[j]; say = m && find(m[2]) >= 0 ? `${cap(W0[j])} comes ${m[1]} ${W0[find(m[2])]}. The answer is ${dot(a(v))}` : `${j ? 'The last one is' : time ? 'The earlier time is' : 'The first one is'} ${dot(a(v))}`; }
        else if (/order|list/.test(Q) || !T) { const op = I.opts.find(z => lc(z.t).replace(/\s/g, '') === W0.join(',').toLowerCase()); if (I.exact && !W0.every(w => near.includes(lc(w)))) return null; ans = seq.slice(); v = op ? op.id + ')' : numb ? seq.map((_, i) => i + 1).join(', ') : 'done'; l = op ? 'Circle' : numb ? 'Order' : 'In order'; say = numb ? `Write the numbers: ${W0.map((w, i) => `${esc(w)} ${a(i + 1)}`).join(', ')}.` : `${dot(`The order is ${W0.map(a).join(', ')}`)}${op ? ` That is list ${a(op.id)}.` : ''}`; if (numb && I.exact && !W0.every((w, i) => near.includes(`${lc(w)} ${i + 1}`))) return null; } else return null; }
      let tray = s.cards.map((_, i) => i).sort((p, q) => Q.lastIndexOf(lc(s.cards[p])) - Q.lastIndexOf(lc(s.cards[q])) || q - p); if (tray.every((c, i) => c === seq[i])) tray = tray.reverse(); const at = s.cards.map(() => -1); cur = { k: 'o', cards: s.cards, slots: L, at, tray, num: numb ? 1 : 0 };
      push(num ? `Look at the ${n} numbers. Which is the ${y('smallest')}?` : `Look at the ${n} ${W0.some(w => picOf(w)) ? 'pictures' : 'cards'}. Which comes ${y('first')}?`, {}, q => q.appear(els('[data-k]'), { gap: 350 }));
      const lab = j => cap(L[j]); if (n < 4) seq.forEach((i, j) => { at[i] = j; push(`${lab(j)}: ${dot((j ? o : y)(W0[j]))}`, { at: at.slice(), hi: [i] }, q => slide(q, [i])); }); else [[0, 1], [2, 3]].forEach(P => { P.forEach(j => { at[seq[j]] = j; }); push(P.map(j => `${lab(j)}: ${dot(o(W0[j]))}`).join(' '), { at: at.slice(), hi: P.map(j => seq[j]) }, q => slide(q, P.map(j => seq[j]))); });
      const lg = (/^\w/.test(L[0]) ? L : L).map((t, j) => `${lab(j)} <b>${dot(esc(W0[j]))}</b>`); end(say, why, n > 3 ? `First <b>${W0[0]}</b>, last <b>${W0[n - 1]}</b>.` : lg.join(' '), { ans, res: numb ? W0.map((w, i) => `${w} ${i + 1}`).join(', ') : l === 'In order' ? W0.join(', ') : cap(v) }, ringA); return fin('order', l, v);
    }

    if (s.m === 'sort' || s.m === 'pick') {
      const pk = s.m === 'pick', first = pk && s.ask === 'first'; if (first) return planOf({ m: 'order', cards: s.cards.map(c => c === 'seed' && /sprout/.test(near) && !/seed/.test(near.replace(/a seed grows/, '')) ? 'sprout' : c), slots: ['First', 'Then'], want: s.tags.map(t => t === 'first' ? 0 : 1) }, I);
      const cards = s.cards, G = pk ? ['day', 'night'] : s.groups, want = pk ? s.tags.map(t => G.indexOf(t)) : s.want, n = cards.length; if (!want.some(w => w >= 0) || G.length < 2) return null; const inG = j => cards.map((_, i) => i).filter(i => want[i] === j);
      let ans = [], l = 'Sorted', v = 'all', say = '', j = -1; const wh = /when do we (.*?)\?/.exec(Q);
      if (wh) { const i = cards.findIndex(c => wh[1].includes(lc(c).replace(/^(eat|go to) /, ''))); if (i < 0 || want[i] < 0 || I.exact && !near.includes(lc(G[want[i]]))) return null; ans = [i]; l = 'When'; v = G[want[i]]; say = `We ${verb(cards[i])} in the ${a(v)}.`; }
      else { if (/night/.test(Q) && !/day or night/.test(Q)) j = G.findIndex(g => /night/.test(lc(g))); else if (/morning/.test(Q)) j = G.findIndex(g => /morning/.test(lc(g))); if (/in the morning, i wake/.test(Q) || /awake|(the |in the )day( picture)?\b/.test(Q) && !/night/.test(Q)) j = G.indexOf('day'); if (/finished/.test(Q)) j = G.indexOf('finished'); if (/short time/.test(Q)) j = G.indexOf('a short time'); if (/longest|long time/.test(Q)) j = G.indexOf('a long time');
        if (j >= 0) { ans = inG(j); if (!ans.length || I.exact && !/toast|timer|picture/.test(near) && !ans.some(i => near.includes(lc(cards[i]).split(' ')[0]))) return null; if (/all the things/.test(Q) && I.exact && cards.some((c, i) => near.includes(lc(c)) !== ans.includes(i))) return null; const dr = /draw/.test(Q); l = dr ? 'Draw' : /circle/.test(Q) ? 'Circle' : 'Answer'; v = ans.map(i => cards[i]).join(dr ? ' or ' : ', '); say = `${{ night: 'At night', day: 'In the day', morning: 'In the morning' }[lc(G[j])] || cap(G[j])}: ${ans.map(i => a(cards[i])).join(', ')}.${dr ? ' Yours can be different.' : ''}`; }
        else if (/sort|match|day or night/.test(Q)) { if (I.exact && !cards.every(c => near.includes(lc(c).split(' ')[0]))) return null; say = G.map((g, q) => `${cap(g)}: ${inG(q).map(i => a(cards[i])).join(', ')}.`).join(' '); } else return null; }
      const W2 = [...new Set((j >= 0 ? [G[j]] : wh ? [v] : G).map(g => WHYG[lc(g)]).filter(Boolean))].join(' ') || (/finish/.test(G.join()) ? 'All the sand is at the bottom.' : 'Each card fits its group.'), at = cards.map(() => -1); cur = { k: 'g', cards, groups: G, at, out: cards.map((_, i) => i).filter(i => want[i] < 0), keep: want.some(w => w < 0) ? 1 : 0 };
      push(`Read the groups: ${G.map((g, q) => (q ? o : y)(g)).join(' and ').replace(/ and (?=.* and )/, ', ')}. Look at each picture.`, {}, q => { q.appear(els('[data-lab]'), { gap: 300 }); q.appear(els('[data-k]'), { gap: 200 }); });
      G.forEach((g, q) => { const L = inG(q); if (!L.length) return; L.forEach(i => { at[i] = q; }); push(`Which ${L.length > 1 ? 'go' : 'goes'} with ${(q ? o : y)(g)}? ${cap(AND(L.map(i => cards[i])))}.`, { at: at.slice(), hi: L }, z => slide(z, L)); });
      end(say, W2, ans.length ? `<b>${cap(AND(ans.map(i => cards[i])))}</b>: ${wh ? v : G[j]}.` : G.map((g, q) => `${cap(g)}: <b>${AND(inG(q).map(i => cards[i]))}</b>.`).slice(0, 2).join(' / '), { ans: ans.length ? ans : cards.map((_, i) => i).filter(i => want[i] >= 0), res: wh || j >= 0 ? cap(v) : 'All sorted' }, ringA); return fin('sort', l, v);
    }

    if (s.m === 'strip') {
      const N = s.items, n = N.length, U = s.days ? 'day' : 'month', nm = '(' + N.join('|').toLowerCase() + ')', ix = w => N.findIndex(x => lc(x) === w), M = r => { const m = new RegExp(r.replace(/@/g, nm)).exec(Q); return m && m.slice(1).map(x => ix(x)); }; cur = { k: 's', cards: N }; let m;
      const oks = L => !I.exact || /draw what/.test(Q) || L.every(i => near.includes(lc(N[i]))), start = () => push(`Say the ${U}s in order. ${s.days ? `The week starts on ${y('Sunday')}.` : `The year starts in ${y('January')}.`}`, {}, q => q.appear(els('[data-k]'), { gap: 170 }));
      const hop = (i, d, w0, l, more) => { const j = (i + d + n) % n, wrap = i + d < 0 || i + d >= n; if (!oks([j])) return null; start(); push(`Find ${y(N[i])}.${w0 ? ` That is ${w0}.` : ''}`, { hi: [i], now: w0 ? [i, w0] : [] }, q => q.ring([one(i)])); push(`${l === 'after' ? 'After' : l === 'before' ? 'Before' : cap(l)} means 1 ${U} ${d > 0 ? 'on' : 'back'}.${wrap ? (d > 0 ? ` ${N[n - 1]} is the end. Start again.` : ` ${N[0]} is the start. Go to the end.`) : ''}`, { hop: [i, j], hopT: d > 0 ? '1 on' : '1 back', q: [j] }, q => { q.draw(els('[data-hop]')); q.ring([one(j)]); }); end(more ? more(N[j]) : `The ${U} ${l} ${N[i]} is ${a(N[j])}.`, d > 0 ? `${N[j]} comes just after ${N[i]}.` : `${N[j]} comes just before ${N[i]}.`, more ? `${cap(l)} ${l === 'yesterday' ? 'was' : 'is'} <b>${N[j]}</b>.` : `<b>${N[j]}</b> is ${l} <b>${N[i]}</b>.`, { hi: [i], ans: [j], q: [], res: N[j] }, ringA); return fin(l, more ? cap(l) : `${cap(l)} ${N[i]}`, N[j]); };
      if (/order the pictures/.test(Q)) return null;
      if (s.days && (m = M('tomorrow is @'))) return hop(m[0], -1, 'tomorrow', 'today', w => `Today is ${a(w)}.`);
      if (s.days && (m = M('today is @'))) { const d = /yesterday/.test(Q) ? -1 : /tomorrow/.test(Q) ? 1 : 0; return d ? hop(m[0], d, 'today', d > 0 ? 'tomorrow' : 'yesterday', w => `${d > 0 ? 'Tomorrow is' : 'Yesterday was'} ${a(w)}.`) : null; }
      if ((m = M('@ comes (?:before|after) @'))) { const af = /comes after/.test(Q), tr = af ? m[0] > m[1] : m[0] < m[1]; if (V !== (tr ? 'True' : 'False')) return null; start(); push(`Find ${y(N[m[0]])} and ${o(N[m[1]])}.`, { hi: m }, q => q.ring(m.map(one))); end(`${N[Math.min(...m)]} is first, then ${N[Math.max(...m)]}. The answer is ${a(V)}.`, `${N[Math.min(...m)]} comes before ${N[Math.max(...m)]}.`, `${N[Math.min(...m)]} comes <b>before</b> ${N[Math.max(...m)]}.`, { ans: m, res: V }, ringA); return fin('claim', 'True or False', V); }
      if (s.days && /after saturday, the week stops/.test(Q)) { if (V !== 'False') return null; const r = hop(6, 1, '', 'after'); if (!r) return null; st.pop(); end(`After Saturday comes Sunday again. The answer is ${a('False')}.`, 'The week starts again. It does not stop.', 'After Saturday comes <b>Sunday</b>.', { hi: [6], ans: [0], q: [], res: 'False' }, ringA); return fin('claim', 'True or False', 'False'); }
      if ((m = M('between @ and @'))) { const L = N.map((_, i) => i).filter(i => i > m[0] && i < m[1]); if (!L.length || !oks(L)) return null; start(); push(`Find ${y(N[m[0]])} and ${y(N[m[1]])}.`, { hi: m }, q => q.ring(m.map(one))); end(`Between them: ${L.map(i => a(N[i])).join(', ')}.`, `They come after ${N[m[0]]} and before ${N[m[1]]}.`, `<b>${AND(L.map(i => N[i]))}</b> are between.`, { hi: m, ans: L, res: L.map(i => N[i]).join(', ') }, ringA); return fin('between', 'Between', L.map(i => N[i]).join(', ')); }
      if ((m = M(`(?:day|month)? ?after @`)) && /after/.test(Q)) return hop(m[0], 1, '', 'after'); if ((m = M(`before @`))) return hop(m[0], -1, '', 'before');
      if (s.days && /weekend/.test(Q)) { if (!oks([5, 6])) return null; start(); push(`The school days are Sunday to Thursday. They are blue.`, { pink: 2 }, q => q.light([0, 1, 2, 3, 4].map(one))); end(`The other 2 days are pink. The weekend is ${a('Friday')} and ${a('Saturday')}.`, 'We do not go to school on the weekend.', '<b>Friday and Saturday</b> are the weekend.', { ans: [5, 6], res: 'Friday and Saturday' }, ringA); return fin('weekend', 'Weekend', 'Friday, Saturday'); }
      if (s.days && /school days/.test(Q)) { const cnt = /count/.test(Q), P = cnt ? [0, 1, 2, 3, 4] : [0, 1, 2, 3, 4].filter(i => Q.replace(/.*school days\.?/, '').includes(lc(N[i]))); if (!P.length || !oks(cnt ? [] : P) || cnt && I.exact && !/^5/.test(near)) return null; start(); push(`Pink is the weekend: Friday and Saturday. Blue is a school day.`, { pink: 2 }, q => q.light([5, 6].map(one))); end(cnt ? `Count the blue days: 1, 2, 3, 4, ${a(5)}.` : `Circle the blue ones we can see: ${P.map(i => a(N[i])).join(', ')}.`, 'We go to school from Sunday to Thursday.', cnt ? 'There are <b>5</b> school days.' : `<b>${AND(P.map(i => N[i]))}</b> are school days.`, { ans: P, num: cnt ? 5 : 0, res: cnt ? '5 school days' : P.map(i => N[i]).join(', ') }, q => cnt ? q.appear(els('[data-num]'), { gap: 450 }) : ringA(q)); return fin('school days', 'School days', cnt ? '5' : P.map(i => N[i]).join(', ')); }
      if (/how many (days|months)|count|write the months in|a year has|1 week =|more hours/.test(Q)) { if (I.exact && !new RegExp(`\\b${n}\\b`).test(near)) return null; const cl = /has (\d+) months/.exec(Q), wk = /1 day =/.test(Q), mo = /more hours/.test(Q); if (cl && V !== (+cl[1] === n ? 'True' : 'False')) return null; start(); push(`Count each ${U}: 1, 2, 3 ... Stop at ${N[n - 1]}.`, { num: n }, q => q.appear(els('[data-num]'), { gap: 330 })); if (wk || mo) push(`1 day has ${o('24 hours')}.`, { hi: [0] }, q => q.ring([one(0)])); const VV = cl ? V : mo ? 'a week' : wk ? '24 and 7' : n; end(mo ? `A week is 7 days. Each day has 24 hours. So ${a('a week')} has more hours.` : wk ? `1 day = ${a('24')} hours. 1 week = ${a('7')} days.` : `The last number is ${a(n)}.${cl ? ` It is not ${cl[1]}. The answer is ${a(V)}.` : ''}`, `There are ${n} ${U}s. Then it starts again.`, `A ${s.days ? 'week' : 'year'} has <b>${n} ${U}s</b>.`, { ans: [n - 1], res: cl || mo ? cap(String(VV)) : `${n} ${U}s` }, ringA); return fin('count', cl ? 'True or False' : mo ? 'More hours' : wk ? 'Hours, days' : cap(U) + 's', String(VV)); }
      const F = (m = M('find @')) ? m[0] : /first month/.test(Q) ? 0 : -1; if (F >= 0) { if (!oks([F])) return null; if (F === 0) { start(); end(`The first ${U} is ${a(N[0])}.`, `The year starts in ${N[0]}.`, `<b>${N[0]}</b> is first.`, { ans: [0], res: N[0] }, ringA); return fin('first', 'First month', N[0]); } start(); push(`Start at ${N[0]}. Point and say: ${N.slice(0, F).join(', ')} ...`, { hi: N.slice(0, F).map((_, i) => i) }, q => q.ring(N.slice(0, F).map((_, i) => one(i)), { gap: 260 })); end(`Stop at ${a(N[F])}.`, `${N[F]} comes just after ${N[F - 1]}.`, `We found <b>${N[F]}</b>.`, { ans: [F], res: N[F] }, ringA); return fin('find', 'Find', N[F]); }
      if (s.hide.length === 1 && (/missing|, ,/.test(Q))) { const h = s.hide[0], p = h ? h - 1 : h + 1; if (!oks([h])) return null; push(`Say the ${U}s in order. One is missing.`, { q: [h] }, q => q.appear(els('[data-k]'), { gap: 170 })); push(h ? `Stop at the gap. Just before it is ${y(N[p])}.` : `It is the first ${U}. After it is ${y(N[p])}.`, { hi: [p] }, q => q.ring([one(p)])); end(`The missing ${U} is ${a(N[h])}.`, h ? `${N[h]} comes just after ${N[h - 1]}.` : `${N[h]} is first.`, `${h ? `<b>${N[h - 1]}</b>, then ` : ''}<b>${N[h]}</b>.`, { q: [], ans: [h], res: N[h] }, ringA); return fin('missing', 'Missing', N[h]); }
      if (s.mk >= 0 && /tomorrow/.test(Q)) return hop(s.mk, 1, 'today', 'tomorrow', w => `Tomorrow is ${a(w)}. Draw what you will do.`); return null;
    }

    if (s.m === 'lineup') {
      const N = s.items, n = N.length, nm = i => `${N[i].color ? N[i].color + ' ' : ''}${N[i].kind}`, R = /front is on the right/.test(Q) || s.right; cur = { k: 'l', cards: [], items: N, right: R ? 1 : 0, white: /color the/.test(Q) ? 1 : 0 }; const open = () => push(`Find the flag. The ${y('front')} is on the ${R ? 'right' : 'left'}. Start there.`, { hi: [0] }, q => q.ring([one(0)])), cnt = (p, L) => push(`Count from the front: ${Array.from({ length: p }, (_, i) => ORD(i + 1)).join(', ')}.`, { hi: L.slice(0, p), num: p }, q => { L.slice(0, p).forEach(i => { q.ring([one(i)]); q.appear(els(`[data-num="${i}"]`)); }); }); let m;
      const pos = s.mk >= 0 && /position/.test(Q); if (/means \d cubes/.test(Q)) { m = /(\d)(?:st|nd|rd|th) means (\d) cubes/.exec(Q); if (!m || V !== 'False' || +m[1] > n) return null; const p = +m[1]; open(); cnt(p, N.map((_, i) => i)); end(`${ORD(p)} is only 1 cube: the ${nm(p - 1)} in place ${p}. The answer is ${a('False')}.`, `${ORD(p)} tells the place, not how many.`, `${ORD(p)} is <b>1 cube</b>.`, { ans: [p - 1], res: 'False' }, ringA); return fin('claim', 'True or False', 'False'); }
      if (pos) { const L = N.map((_, i) => i).filter(i => i !== s.rem), p = L.indexOf(s.mk) + 1; if (p < 1 || I.exact && !near.includes(ORD(p))) return null; open(); if (s.rem >= 0) push(`The ${nm(s.rem)} goes away. Now the ${nm(L[0])} is at the front.`, { gone: s.rem, hi: [L[0]] }, q => q.draw(els('[data-x]'))); cnt(p, L); const op = I.opts.find(z => lc(z.t) === ORD(p)); end(`The ${nm(s.mk)} is ${a(ORD(p))}.${op ? ` Circle ${a(op.id + ')')}.` : ''}`, `It is number ${p} from the front.`, `The ${nm(s.mk)} is <b>${ORD(p)}</b>.`, { ans: [s.mk], res: ORD(p) }, ringA); return fin('position', 'Position', op ? `${op.id}) ${ORD(p)}` : ORD(p)); }
      if (/match the cards/.test(Q)) { if (n < 3) return null; open(); cnt(3, N.map((_, i) => i)); end(`${a('1st')} is first, ${a('2nd')} is second, ${a('3rd')} is third.`, 'The number and the word name the same place.', '<b>First, second, third.</b>', { words: ['first', 'second', 'third'], res: '1st first, 2nd second, 3rd third' }, q => q.ring(els('[data-num]'))); return fin('match', 'Match', '3 pairs'); }
      if (/draw the shapes/.test(Q)) { const L = [...Q.matchAll(/\d(?:st|nd|rd|th): an? (\w+)/g)].map(z => z[1]); if (L.length !== n || L.some((w, i) => w !== N[i].kind)) return null; open(); cnt(n, N.map((_, i) => i)); end(`Draw ${L.map(a).join(', ')} from the front.`, 'The 1st one is next to the flag.', `1st <b>${L[0]}</b>, 2nd <b>${L[1]}</b>, 3rd <b>${L[2]}</b>.`, { ans: N.map((_, i) => i), res: L.join(', ') }, ringA); return fin('draw', 'Draw', L.join(', ')); }
      const last = /the last/.test(Q) && !/is it the last/.test(Q), P = (m = /the (\d)(?:st|nd|rd|th)/.exec(Q)) ? +m[1] : last ? n : /at the front/.test(Q) ? 1 : 0; if (!P || P > n) return null; const i = P - 1, col = N[i].color; if (I.exact && (last || col) && !near.includes(col || N[i].kind) || I.exact && !last && !col && !near.includes(ORD(P)) && !near.includes(N[i].kind)) return null; const is = /is it the last/.test(Q) ? (P === n ? 'Yes' : 'No') : ''; if (is && !near.includes(lc(is))) return null; const pl = P === 1 && !m ? 'at the front' : last ? 'last' : ORD(P), clr = /color the/.test(Q), wd = col || new Set(N.map(z => z.kind)).size === n ? nm(i) : `${last ? 'last' : ORD(P)} ${N[i].kind}`;
      open(); if (last) push(`The last one is at the other end. No one is behind it.`, { hi: [i] }, q => q.ring([one(i)])); else if (P > 1) cnt(P, N.map((_, q) => q)); end(`${clr ? 'Color' : 'Circle'} the ${a(wd)}.${is ? ` Is it the last one? ${a(is)}.` : ''}`, last ? 'The last one is far from the flag.' : `It is ${P === 1 ? 'next to the flag' : `number ${P} from the front`}.`, `The ${col || is ? nm(i) : N[i].kind} is <b>${pl}</b>.`, { ans: [i], paint: [i], num: last ? n : P, res: cap(wd) + (is ? ', ' + is : '') }, ringA); return fin('nth', clr ? 'Color' : 'Circle', wd + (is ? ', ' + is : ''));
    }
    return null;
  }

/*TRY*/
  /* ---------------- Try it, one step at a time (AwsajDataTap, tk/tally.js): tap the card that comes first, tap the cards of a group, tap the day */
  if (window.AwsajDataTap) window.AwsajDataTap.tool(def, c => {
    const AT = window.AwsajDataTap, { D, P, say, i, n } = c, C = D.cards || [], S = AT.sents(c.html.replace(/<span class="dm-whyl[\s\S]*$/, '')), T = S.map(AT.plain), W = [...AT.el(c.html).querySelectorAll('.dm-a')].map(x => x.textContent.trim()), last = i === n - 1, low = x => String(x).toLowerCase().trim(), cand = L => L.map(j => ({ id: j, q: `[data-k="${j}"]` })), Q = AT.prob().replace(/\s+/g, ' '), all = C.map((_, j) => j), clear = o => Object.assign({}, P, { hi: [], now: [], hop: null, ans: [] }, o || {});
    if (D.k === 'o') {
      const nw = (D.at || []).map((a, j) => a >= 0 && !((P.at || [])[j] >= 0) ? j : -1).filter(j => j >= 0), left = all.filter(j => !((P.at || [])[j] >= 0));
      if (!i) return false;
      if (nw.length === 1 && left.length > 1) { const lab = String((D.slots || [])[D.at[nw[0]]] || ''), num = C.every(w => /^[\d,]+$/.test(w)); return { ask: num ? 'Which number is next? Start with the smallest. Tap it.' : /^first$/i.test(lab) ? 'Which one comes first? Tap it.' : /^\w/.test(lab) ? `${lab.charAt(0).toUpperCase() + lab.slice(1)}: which one is it? Tap it.` : 'Which one comes next? Tap it.', cand: cand(left), ans: nw, hint: num ? 'Look for the smallest number that is left.' : /[ap]\.m\./.test(C.join()) ? 'The a.m. times come before the p.m. times.' : 'Think of your day. What do you do before the others?' }; }
      if (nw.length === 2 && !last && c.m < 2) { const f = nw.slice().sort((a, b) => D.at[a] - D.at[b])[0]; return { ask: `Which one comes ${D.at[f] ? 'next' : 'first'}? Tap it.`, cand: cand(left), ans: [f], hint: 'Think of the day from start to end.' }; }
      if (nw.length === 1 && !last) return false;
      if (last && W.length === 1 && C.some(w => low(w) === low(W[0]))) return { ask: `${AT.blank(c.html).t} Tap the card.`, cand: cand(all), ans: [C.findIndex(w => low(w) === low(W[0]))], hint: 'Read the cards from left to right.', dm: clear(), alt: null };
      if (last && /^(They are in order|The order is|Write the numbers)/.test(say) && c.m > 0) return false;
    }
    if (D.k === 'g') {
      if (!i) return false; const G = D.groups, m = /^Which (?:go|goes) with (.*?)\?/.exec(say), nw = (D.at || []).map((a, j) => a >= 0 && !((P.at || [])[j] >= 0) ? j : -1).filter(j => j >= 0), left = all.filter(j => !((P.at || [])[j] >= 0)); if (m && nw.length && left.length > nw.length) return { ask: `Which ${nw.length > 1 ? 'ones go' : 'one goes'} with ${m[1]}? Tap ${nw.length > 1 ? 'them' : 'it'}.`, cand: cand(left), ans: nw, hint: `Think of ${m[1]}.` }; if (m && nw.length) return false;
      if (last && W.length === 1 && G.some(g => low(g) === low(W[0])) && G.length > 1) { const q = AT.words(c.html, w => G.some(g => low(g) === low(w)) ? G.map(g => low(g) === low(w) ? w : low(g)) : null); if (q) return { ask: q }; }
      if (last && c.m > 0) return false;
    }
    if (D.k === 's') {
      const Y = /week|day/.test(c.all[0]) ? 'day' : 'month', fh = (D.hi || []).filter(j => !(P.hi || []).includes(j)), f = T.findIndex(t => /^Find /.test(t)), sm = C.length > 7 ? 24 : 0; void sm;
      if (/^Say the/.test(say) && !last) return false;
      if (f >= 0 && fh.length === 1 && !W.length) return { ask: `Find ${C[fh[0]]}. Tap it.${T[f + 1] ? ' ' + S[f + 1] : ''}`, cand: cand(all), ans: fh, hint: 'Read the names in order.', dm: clear() };
      if (/^Stop at the gap\. Just before it is/.test(say)) return { ask: `Stop at the gap. Which ${Y} is just before it? Tap it.`, cand: cand(all.filter(j => !(D.q || []).includes(j))), ans: D.hi, hint: 'Go 1 back from the gap.', dm: clear() };
      { const m = /^(\w+) means 1 (day|month) (on|back)\./.exec(say); if (m) return { ask: `${m[1]} means 1 ${m[2]} [[on|back:${m[3]}]].`, hint: 'Think: does it come later or earlier?' }; }
      if (/^Stop at/.test(say) && W.length === 1 && last) { const j = C.findIndex(z => low(z) === low(W[0])); if (j >= 0) return { ask: `Stop at ${C[j]}. Tap it.`, cand: cand(all), ans: [j], hint: 'Say the names in order again.', dm: clear() }; }
      if (last && W.length && W.every(w => C.some(z => low(z) === low(w)))) { const A = W.map(w => C.findIndex(z => low(z) === low(w))), O = [...new Set(W)]; if ((P.q || D.q || []).some(j => A.includes(j)) && O.length === 1) { const alt = AT.rnd([W[0]].concat(C.filter(z => low(z) !== low(W[0])).filter((_, j) => j % 3 === 1).slice(0, 2))); return { ask: `${AT.blank(c.html).t.replace(/<span class="dm-a">\?<\/span>/, `[[${alt.map(AT.esc).join('|')}:${AT.esc(W[0])}]]`)}`, hint: 'Say the names in order again.' }; } return { ask: `${AT.blank(c.html).t} Tap ${O.length > 1 ? 'them' : 'it'}.`, cand: cand(all), ans: [...new Set(A)], hint: 'Say the names in order again.', dm: clear() }; }
      { const m = /^Count (.*?): (?:the blue days: )?1, 2, 3/.exec(say); if (m && !W.length) return false; }
      if (/^Count the blue days: [\d, ]+\.$/.test(say)) { const N = /(\d+)\.$/.exec(say)[1]; return { ask: `Count the blue days. How many? [[${N}]]` }; }
    }
    if (D.k === 'l') {
      const cnt = say.match(/^Count from the front: (.*?)\.$/), one = (D.ans || []).length === 1 ? D.ans[0] : null, F = [...Array(D.items.length).keys()], P2 = clear({ num: P.num || 0 });
      if (/^Find the flag\./.test(say)) return { ask: 'Find the flag. It shows the front. Which one is first? Tap it.', cand: cand(F.filter(j => D.gone !== j)), ans: D.hi, hint: 'The first one is next to the flag.', dm: Object.assign({}, D, { hi: [], num: 0 }) };
      if (cnt && one == null) return null;
      if (last && one != null && !/is only|no\b|false/i.test(say) && /^(Circle|Color)/.test(say) && c.m < 2) { const o = /the (\d(?:st|nd|rd|th))/.exec(Q.toLowerCase()), z = /the last/i.test(Q); if (o || z) return { ask: `Which one is ${o ? o[1] : 'last'}? Tap it.`, cand: cand(F), ans: [one], hint: 'Count from the flag.', dm: clear({ num: 0 }) }; }
    }
    void Q; const q = AT.count(c.html) || AT.words(c.html, (w, a) => { if (!a) return null; if (/^\d(st|nd|rd|th)$/.test(w)) { const v = +w[0], O = [v, v > 1 ? v - 1 : v + 1, v + 2]; return O.sort((x, y) => x - y).map(x => x + (x === 1 ? 'st' : x === 2 ? 'nd' : x === 3 ? 'rd' : 'th')); } const o = C.find(z => low(z) === low(w)); return o ? AT.rnd([w].concat(C.filter(z => low(z) !== low(w)).slice(0, 2).map(z => /^[A-Z]/.test(w) ? z : low(z)))) : null; }); return q ? { ask: q } : null;
  });
/*END TRY*/
  TK.define(def);
  const open = c => TK.open('ordercards', c);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    ordercards: ['🃏 Sequence cards', open], sequencecards: ['🃏 Sequence cards', open], seqcards: ['🃏 Sequence cards', open], sequence: ['🃏 Sequence cards', open],
  });
})();
