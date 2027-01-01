/* Kit tool: storymat (Story mat: First, Then, Now). New key (M18, 11 Dec; Tim picked look A: one scene that changes).
   Set-up keys (as the lessons write them): { k: 'storymat', scene, item, start, change, action, show, answer }.
     scene    plate | pond | tree | bus | beach | park (any other word: a plain mat)
     item     the picture (apple, frog, bird, child, counter ...; tk/p1.js pictures, plus bird, sweet, balloon, sticker here)
     start    how many at first (0 to 20; "?" = the start is the question: no Show me)
     change   how many come or go ("?" = the change is the question: answer gives it)
     action   join (more come) | leave (some go) | together (two groups put together)
   Picture: one scene with First / Then / Now tabs on top. Items that will come wait in a box at the top right ("Coming");
   items that go move to the same box ("Gone"). Now: count them all, the number on each.
   Touch (Try it): tap a waiting item = it comes in (bounces in); tap an item in the scene = it goes (or, in a join story,
   goes back to wait); tap First / Then / Now = the story at that point. Reading: How many now? (a ? until shown).
   Show me: First (yellow), Then (orange, they hop in or out), Now count, So (answer in blue). */
(function () {
  'use strict';
  const TK = window.AwsajTK, P1 = window.AwsajP1; if (!TK || !P1) return;
  const { esc, clamp, int, NS, R2S, HELPBTN, size } = TK.util;
  const W = 600, H = 360, TOP = 54, TX = 452, TY = TOP + 8, TW = 140, TH = 96;
  const C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f';
  // one move of the Show me on the shared motion kit (tk/motion.js): it waits, then plays
  const seqOf = svg => { const M = window.AwsajMotion; if (!svg || !M || !Element.prototype.animate) return null; const q = M.seq(svg); let n = 0;
    return { go: (el, kf, delay, dur, ease) => { if (!el) return; n++; const T = delay + dur, e = ease || 'cubic-bezier(.3,.7,.25,1)'; q.to(el, [Object.assign({}, kf[0], { offset: 0 })].concat(kf.map((k, i) => Object.assign({ easing: e }, k, { offset: (delay + dur * (k.offset != null ? k.offset : i / (kf.length - 1))) / T }))), { ms: T, with: true }); }, play: () => n ? q.play() : null }; };
  const FADE = [{ opacity: 0 }, { opacity: 1 }];
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  // "Now there are 8", "Now 7", "make 7": how many now
  const nowOf = t => { const x = String(t || '').replace(/\s+/g, ' '), m = x.match(/\bnow (?:there (?:are|is) |he has |she has |has )?(\d{1,2})\b/i) || x.match(/\b(\d{1,2}) (?:are )?(?:left )?now\b/i) || x.match(/\bto make (\d{1,2})(?:\.\d|\b)/i); return m ? +m[1] : null; };
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  // the few pictures the lessons name that tk/p1.js has not got (each in a 100 x 100 box)
  const SW = 'stroke="#1f2a37" stroke-width="3"';
  const OWN = {
    bird: c => `<ellipse cx="50" cy="58" rx="32" ry="24" fill="${c}" ${SW}/><circle cx="72" cy="38" r="16" fill="${c}" ${SW}/><path d="M86 38 l12 4 l-12 4z" fill="#f5a623" ${SW}/><circle cx="75" cy="34" r="3" fill="#1f2a37"/><path d="M30 52 q14 -18 28 0" fill="none" ${SW}/><path d="M40 82 v10 M56 82 v10" ${SW}/>`,
    sweet: c => `<path d="M8 50 l16 -12 v24z M92 50 l-16 -12 v24z" fill="${c}" ${SW}/><circle cx="50" cy="50" r="26" fill="${c}" ${SW}/><path d="M36 40 q14 20 28 0" fill="none" stroke="#fff" stroke-width="4"/>`,
    balloon: c => `<ellipse cx="50" cy="40" rx="28" ry="34" fill="${c}" ${SW}/><path d="M46 74 l4 6 l4 -6z" fill="${c}" ${SW}/><path d="M50 80 q-8 10 0 18" fill="none" stroke="#1f2a37" stroke-width="2"/><ellipse cx="40" cy="28" rx="6" ry="10" fill="#fff" opacity=".5"/>`,
    sticker: c => `<path d="M50 8 l11 26 l28 2 l-21 18 l7 28 l-25 -15 l-25 15 l7 -28 l-21 -18 l28 -2z" fill="${c}" ${SW}/>`,
  };
  const COL = { bird: '#4a90e2', sweet: '#ec4f9b', balloon: '#e53935', sticker: '#f5c518' };
  function pic(kind, x, y, s, col) {
    const k = String(kind || 'counter').toLowerCase();
    const sa = window.AwsajSlide && window.AwsajSlide.art(k, col); if (sa) return `<svg x="${x}" y="${y}" width="${s}" height="${s}" viewBox="0 0 100 100" overflow="visible">${sa}</svg>`;
    if (OWN[k] && !P1.hasKind(k)) return `<svg x="${x}" y="${y}" width="${s}" height="${s}" viewBox="0 0 100 100" overflow="visible">${OWN[k](COL[k])}</svg>`;
    return P1.pic(k, P1.kindCol(k), x, y, s);
  }
  // the scene's words: where the items are, and how they come and go
  const PLACE = { plate: 'on the plate', pond: 'in the pond', tree: 'in the tree', bus: 'on the bus', beach: 'on the beach', park: 'in the park' };
  const FOOD = /^(apple|bun|cookie|sweet|strawberry|banana|raisin|date|cake|biscuit|grape|orange)$/;
  function verbs(s) {
    const it = String(s.item || '').toLowerCase(), sc = s.scene;
    if (it === 'frog') return ['jump in', 'jump out'];
    if (it === 'bird' || it === 'duck') return sc === 'pond' ? ['swim in', 'swim away'] : ['fly in', 'fly away'];
    if (sc === 'bus') return ['get on', 'get off'];
    if (sc === 'plate') return FOOD.test(it) ? ['are put on', 'are eaten'] : ['are put on', 'are taken away'];
    return ['come', 'go away'];
  }
  const third = v => v.replace(/^(\w+)/, m => /[^aeiou]y$/.test(m) ? m.slice(0, -1) + 'ies' : /(s|sh|ch|x|o)$/.test(m) ? m + 'es' : m + 's');
  const word = (s, n) => { const w = String(s.item || 'counter').toLowerCase(); return /^(fish|sheep|deer)$/.test(w) ? w : w === 'sweet' ? (n === 1 ? 'candy' : 'candies') : P1.kindWord(w, n); };
  // the numbers of the story: a at first, b change, n now (b may be the question)
  function nums(s) { const b = s.b; return { a: s.a, b, n: s.act === 'leave' ? s.a - b : s.a + b }; }
  // where each item sits: scene slots in rows of 5 (fives help counting), the box at the top right for coming / gone
  function geo(s) {
    const tot = Math.max(1, s.act === 'leave' ? s.a : s.a + s.b), per = tot <= 5 ? tot : tot <= 10 ? 5 : tot <= 20 ? (tot <= 15 ? 5 : 10) : 10;
    const rows = Math.ceil(tot / per), aw = TX - 40, ah = H - TOP - 30;
    const sz = Math.min(84, (aw - 10) / (per * 1.18), (ah - 20) / (rows * 1.3));
    const x0 = 20 + (aw - per * sz * 1.18) / 2 + sz * 0.09, y0 = TOP + 24 + (ah - rows * sz * 1.3) / 2;
    const slot = i => [x0 + (i % per) * sz * 1.18, y0 + Math.floor(i / per) * sz * 1.3 + (per === 10 && i % 10 >= 5 ? 0 : 0)];
    const bn = Math.max(1, s.b, s.in ? s.in.filter(x => !x).length : 0), bper = Math.min(5, bn), bsz = Math.min(54, (TW - 12) / (bper * 1.1), (TH - 32) / (Math.ceil(bn / bper) * 1.1));
    const tslot = j => [TX + (TW - bper * bsz * 1.1) / 2 + (j % bper) * bsz * 1.1, TY + 28 + Math.floor(j / bper) * bsz * 1.1];
    return { sz, slot, bsz, tslot };
  }
  // the state's items: i < a are the first ones; i >= a (join) are the ones that come. s.in[i]: in the scene
  function itemsAt(s, ph) {
    const tot = s.act === 'leave' ? s.a : s.a + s.b, out = [];
    for (let i = 0; i < tot; i++) out.push(s.act === 'leave' ? (ph === 0 ? true : i < s.a - s.b) : (ph === 0 ? i < s.a : true));
    return out;
  }
  const inN = s => s.in.filter(Boolean).length;
  // an item's place in the box: how many items out of the scene come before it
  const outIdx = (s, i) => s.in.slice(0, i).filter(x => !x).length;
  function scenery(sc) {
    const y = TOP + 6, h = H - y - 4;
    let g = `<rect x="6" y="${y}" width="${TX - 14}" height="${h}" rx="18" fill="#dff1ff"/>`;
    if (sc === 'plate') g = `<rect x="6" y="${y}" width="${TX - 14}" height="${h}" rx="18" fill="#f3e3c8"/><ellipse cx="${(TX - 8) / 2}" cy="${y + h / 2 + 6}" rx="${TX / 2 - 26}" ry="${h / 2 - 18}" fill="#fff" stroke="#c9ced6" stroke-width="4"/><ellipse cx="${(TX - 8) / 2}" cy="${y + h / 2 + 6}" rx="${TX / 2 - 56}" ry="${h / 2 - 44}" fill="none" stroke="#e5e8ec" stroke-width="3"/>`;
    else if (sc === 'pond') g += `<rect x="6" y="${y + h * 0.3}" width="${TX - 14}" height="${h * 0.7}" rx="18" fill="#9bd47a"/><ellipse cx="${(TX - 8) / 2}" cy="${y + h * 0.62}" rx="${TX / 2 - 20}" ry="${h * 0.34}" fill="#5bb8e8" stroke="#3a9bd0" stroke-width="3"/>`;
    else if (sc === 'tree') g += `<rect x="6" y="${y + h * 0.8}" width="${TX - 14}" height="${h * 0.2}" rx="12" fill="#9bd47a"/><rect x="${TX / 2 - 22}" y="${y + h * 0.55}" width="36" height="${h * 0.3}" fill="#8a5a2b"/><ellipse cx="${(TX - 8) / 2}" cy="${y + h * 0.42}" rx="${TX / 2 - 22}" ry="${h * 0.38}" fill="#6cc070" stroke="#4e9e53" stroke-width="3"/>`;
    else if (sc === 'bus') g += `<rect x="18" y="${y + 16}" width="${TX - 38}" height="${h - 54}" rx="26" fill="#ffd23f" stroke="#c99a00" stroke-width="4"/><circle cx="90" cy="${y + h - 32}" r="22" fill="#333"/><circle cx="${TX - 90}" cy="${y + h - 32}" r="22" fill="#333"/>`;
    else if (sc === 'beach') g += `<rect x="6" y="${y + h * 0.42}" width="${TX - 14}" height="${h * 0.58}" rx="18" fill="#f6dfa4"/><rect x="6" y="${y + h * 0.3}" width="${TX - 14}" height="${h * 0.14}" fill="#5bb8e8"/>`;
    else if (sc === 'park') g += `<rect x="6" y="${y + h * 0.3}" width="${TX - 14}" height="${h * 0.7}" rx="18" fill="#9bd47a"/>`;
    else g = `<rect x="6" y="${y}" width="${TX - 14}" height="${h}" rx="18" fill="#f4f6f9" stroke="#d5dbe3" stroke-width="3"/>`;
    return g;
  }
  const TABS = ['First', 'Then', 'Now'];
  const def = {
    key: 'storymat', title: 'Story mat', icon: '🐸', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-story', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) {
      const act = cfg.action === 'leave' ? 'leave' : cfg.action === 'together' ? 'together' : 'join';
      const qa = isQ(cfg.start), qb = isQ(cfg.change), ans = int(cfg.answer, NaN);
      const a = clamp(qa ? (Number.isFinite(ans) ? ans : 3) : int(cfg.start, 3), 0, 20);
      let b = clamp(qb ? (Number.isFinite(ans) ? ans : 1) : int(cfg.change, 1), 0, 20);
      // the change is the "?" and the set-up does not say it: the words do ("First 9. Now 7.", "Draw more to make 7")
      let nb = false;
      if (qb && !Number.isFinite(ans)) { let t = ''; try { t = TK.textOf(TK.probEl()); } catch (e) { t = ''; } const r = nowOf(cfg._words || t); if (r != null && (act === 'leave' ? r <= a : r >= a)) b = Math.abs(r - a); else nb = true; }
      if (act === 'leave') b = Math.min(b, a); else b = Math.min(b, 20 - a);
      const SL = window.AwsajSlide, own = SL ? SL.story(cfg.item || 'counter', a, b) : {};      // the slide's own thing: 3 strawberries, not 3 apples
      const s = { scene: String(cfg.scene || 'plate'), item: String(own.item || cfg.item || 'counter'), cols: act === 'leave' ? null : own.cols || null, a, b, act, qa, qb, nb, ph: 0, cnt: 0, rev: {} };
      s.in = itemsAt(s, 0);
      if (!cfg.hideNow) s.rev.n = true;
      if (!qb) s.rev.b = true;
      return s;
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.in)) s.in = itemsAt(s, s.ph || 0); s.rev = s.rev || {}; },
    // the problem's answer is how many now (or the change when it is the "?"): a ? until shown
    hideAnswer(cfg) { const c = Object.assign({}, cfg); c.hideNow = !isQ(c.change); return c; },
    read(ctx) { const s = ctx.s, n = inN(s); return [{ k: 'n', label: `How many ${word(s, 2)} now?`, val: String(n), big: true }]; },
    controls(ctx) {
      const s = ctx.s;
      return [
        { t: 'btn', k: 'count', label: 'Count them', html: 'Count', ic: 'list-ordered', opt: true, on: !!s.cnt, run: () => { s.cnt = s.cnt ? 0 : inN(s); } },
        { t: 'btn', k: 'clear', label: 'Back to First', ic: 'rotate-ccw', clear: true, run: () => { s.ph = 0; s.in = itemsAt(s, 0); s.cnt = 0; } },
      ];
    },
    shows(ctx) { const s = ctx.s, out = [String(s.a)]; if (ctx.shown('b')) out.push(String(s.b)); if (ctx.shown('n')) out.push(String(inN(s))); for (let k = 1; k <= s.cnt; k++) out.push(String(k)); return out; },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx, P) {
      const s0 = JSON.parse(ctx.start || 'null'); if (!s0 || s0.qa || s0.nb) return null;
      if (/= [−–-] \d+ =|then .* (?:eats|gives|loses) \d+ more/i.test((P && P.text) || '')) return null;      // two changes: this mat has one
      const s = s0, { a, b, n } = nums(s), [vin, vout] = verbs(s), pl = PLACE[s.scene] || 'here', leave = s.act === 'leave';
      const W1 = k => word(s, k), opS = leave ? '−' : '+';
      const set = (S, ph, cnt, more) => { S.cb = false; S.ph = ph; S.in = itemsAt(S, ph); S.cnt = cnt || 0; S.mark = more || 0; };
      // "Mo has 2 fewer than Rashid": nothing is eaten, so the step says fewer / more
      const cw = !s.qb && String((P && P.text) || '').match(/has (\d+) (more|fewer|less) than/i), cmp = cw && +cw[1] === b && (/more/i.test(cw[2]) ? !leave : leave) ? cw[2].toLowerCase() : null;
      const moved = () => { const L = []; for (let i = 0; i < (leave ? a : a + b); i++) if (leave ? i >= a - b : i >= a) L.push(i); return L; };
      const steps = [
        { say: `First: ${SP('y', a)} ${W1(a)} ${a === 1 ? 'is' : 'are'} ${pl}.`, run: S => set(S, 0, 0, 1), anim: c => def.appear(c, '[data-it]', a) },
        { say: s.qb ? (leave ? `Then some ${W1(2)} ${vout}.` : `Then some more ${W1(2)} ${vin}.`)
          : cmp ? `${SP('o', b)} ${cmp}: ${leave ? 'take' : 'put'} ${b} ${leave ? 'away' : 'more on'}.`
          : leave ? `Then ${SP('o', b)} ${W1(b)} ${b === 1 ? (/^are /.test(vout) ? vout.replace(/^are /, 'is ') : third(vout)) : vout}.`
          : s.act === 'together' ? `Then put ${SP('o', b)} more with them.`
          : `Then ${SP('o', b)} more ${b === 1 ? (/^are /.test(vin) ? vin.replace(/^are /, 'is ') : third(vin)) : vin}.`,
          run: S => { set(S, 1, 0, 2); S.rev.b = !s.qb; }, anim: c => def.hopIn(c, moved()) },
      ];
      // a big start and a small change: count on (or back) from the start, as the lessons teach (1 more: the next number)
      const on = !s.qb && a > 5 && b <= 3 && b > 0, up = Array.from({ length: n }, (_, k) => k + 1), by = Array.from({ length: b }, (_, k) => leave ? a - k - 1 : a + k + 1);
      const listed = (L, c) => (L.length > 12 ? L.slice(0, 2).concat('…', L.slice(-1)) : L).map((x, i, Z) => i === Z.length - 1 ? SP(c, x) : x).join(', ').replace('…,', '…');
      const it = W1(2), why = !b ? 'Nothing changed, so there are just as many.' : leave ? 'Some went away, so now there are fewer.' : s.act === 'together' ? `The ${it} are all in one group now.` : `We put more ${it} in, so now there are more.`;
      const echo = leave ? `<b>${a}</b> take away <b>${b}</b> is <b>${n}</b>.` : `<b>${a}</b> and <b>${b}</b> make <b>${n}</b>.`;
      if (s.qb) {
        steps.push({ say: `Now there ${n === 1 ? 'is' : 'are'} ${SP('y', n)}. How many ${leave ? 'went' : 'came'}?`, run: S => { set(S, 2, 0, 1); S.rev.n = true; S.rev.b = false; }, anim: c => def.appear(c, '[data-it]', 0) });
        steps.push({ say: b ? `Count the ${leave ? 'gone' : 'new'} ones: ${listed(Array.from({ length: b }, (_, k) => k + 1), 'a')}. ${a} ${opS} ${SP('a', b)} = ${n}.` : `None ${leave ? 'went' : 'came'}: ${SP('a', 0)}.`, run: S => { set(S, 2, 0, 2); S.cb = true; S.rev.n = true; S.rev.b = true; }, anim: c => def.appear(c, '[data-cb]', b) });
        steps[3].say += TK.EQ.end(`${a} ${opS} ${b} = ${n}, so ${b} ${leave ? 'went' : 'came'}.`, echo);
      } else steps.push({ say: (n ? on ? `Now count ${leave ? 'back' : 'on'} from ${a}: ${listed(by, 'a')}. ` : `Now count ${leave ? 'what is left' : 'them all'}: ${listed(up, 'a')}. ` : 'Now there are none. ') + `${a} ${opS} ${b} = ${SP('a', n)}.` + TK.EQ.end(why, echo),
        run: S => { set(S, 2, n && !on ? n : 0, 2); S.cb = on && !leave; S.rev.n = true; }, anim: c => def.appear(c, '[data-cn], [data-cb]', n) });
      // Try it: the student makes the story: the new ones come in, or some go, 1 tap each
      const C = window.AwsajCount;
      if (C && !s.qb && b > 0) steps[1].try = { move: true, ask: C.doSay(steps[1].say) + (leave ? ' Tap to take 1 away.' : ' Tap to put 1 in.'), start: S => { set(S, 1, 0, 0); S.in = itemsAt(S, 0); S.rev.b = true; S.cm = { t: leave ? 'out' : 'in' }; },
        check: S => { const k = inN(S), d = Math.abs(k - a); return k === n || (!d ? leave ? 'Tap 1 to take it away.' : 'Tap the blue box.' : leave ? `You took away ${d}.` : `You put in ${d}.`); } };
      if (C) { const L = C.listAsk(steps[steps.length - 1].say); if (L) steps[steps.length - 1].try = L; }
      const eq = done => `${TK.EQ.g(a)}${TK.EQ.op(leave ? '-' : '+')}${s.qb ? TK.EQ.a(b, done) : `<span class="eq-o">${b}</span>`}<span class="eq-op">=</span>${s.qb ? TK.EQ.g(n) : TK.EQ.a(n, done)}`;
      return { eq, steps, hidden: true };
    },
    // the items that move in this step bounce from the box into the scene (join) or out to the box (leave)
    hopIn(ctx, idx) {
      const s = ctx.s, G = geo(s), leave = s.act === 'leave', svg = ctx.v.box.querySelector('svg'); if (!svg || !svg.animate) return null;
      const mq = seqOf(svg); if (!mq) return null;
      idx.forEach((i, k) => {
        const el = svg.querySelector(`[data-it="${i}"]`); if (!el || !el.animate) return;
        const j = !leave && idx.length > 1 ? k : outIdx(s, i), [sx, sy] = G.slot(i), [tx, ty] = G.tslot(j);
        const from = leave ? [sx - tx, sy - ty] : [tx - sx, ty - sy], up = -60;
        const kf = leave
          ? [{ transform: `translate(${from[0]}px,${from[1]}px)` }, { transform: `translate(${from[0] * 0.5}px,${from[1] * 0.5 + up}px)`, offset: 0.5 }, { transform: 'translate(0,0)', offset: 0.8 }, { transform: 'translate(0,-8px)', offset: 0.9 }, { transform: 'translate(0,0)' }]
          : [{ transform: `translate(${from[0]}px,${from[1]}px)` }, { transform: `translate(${from[0] * 0.5}px,${from[1] * 0.5 + up}px)`, offset: 0.5 }, { transform: 'translate(0,0)', offset: 0.8 }, { transform: 'translate(0,-12px)', offset: 0.9 }, { transform: 'translate(0,0)' }];
        mq.go(el, kf, k * 280, 900, 'ease-in-out');
      });
      return mq.play();
    },
    // things come in one after another (the items at first, the count numbers); nothing new: the items light up in turn
    appear(ctx, sel, n) {
      const svg = ctx.svg(), mq = seqOf(svg); if (!mq) return null; let L = [...svg.querySelectorAll(sel)];
      if (n) L.forEach((e, i) => mq.go(e, [{ opacity: 0, transform: 'translate(0px,-14px)' }, { opacity: 1, transform: 'none' }], i * Math.min(260, 2600 / L.length), 320));
      if (!n || !L.length) [...svg.querySelectorAll('[data-it]')].forEach((e, i) => mq.go(e, [{ opacity: 1 }, { opacity: 0.3 }, { opacity: 1 }], i * 90, 420));
      return mq.play();
    },
    draw(ctx) {
      const s = ctx.s, G = geo(s), leave = s.act === 'leave', show = ctx.mode === 'show';
      let g = scenery(s.scene);
      // the tabs: First / Then / Now (a tap in Try it sets the story there)
      TABS.forEach((t, i) => { const x = 8 + i * (W - 16) / 3, w = (W - 16) / 3 - 8, on = s.ph === i;
        g += `<g data-ph="${i}" class="sm-tab"><rect x="${x}" y="4" width="${w}" height="40" rx="20" fill="${on ? '#fff' : '#eef1f5'}" stroke="${on ? '#1857b8' : 'transparent'}" stroke-width="3"/>` +
          `<text x="${x + w / 2}" y="32" text-anchor="middle" font-size="24" font-weight="800" fill="${on ? '#1857b8' : i < s.ph ? '#1d2733' : '#8a93a0'}" pointer-events="none">${t}</text></g>`; });
      // the box at the top right: who is coming (join) or who has gone (leave)
      g += `<rect x="${TX}" y="${TY}" width="${TW}" height="${TH}" rx="14" fill="#fff" stroke="#b9c2cc" stroke-width="2.5" stroke-dasharray="7 6"/>` +
        `<text x="${TX + TW / 2}" y="${TY + 20}" text-anchor="middle" font-size="22" font-weight="700" fill="#5b6570">${leave ? 'Gone' : 'Coming'}</text>`;
      const tot = s.in.length; let k = 0;
      for (let i = 0; i < tot; i++) {
        const inn = s.in[i], mover = leave ? i >= s.a - s.b : i >= s.a, j = outIdx(s, i);
        const [x, y] = inn ? G.slot(i) : G.tslot(j), z = inn ? G.sz : G.bsz;
        if (show && s.qb && !inn && !leave && !ctx.shown('b')) continue;      // how many will come is the question
        const ring = s.mark && (s.mark === 1 ? inn : true) ? (mover && !(leave && inn) ? [C_O, C_OB] : [C_Y, C_YB]) : null;
        const hideQ = mover && s.qb && !ctx.shown('b') && s.ph > 0 && show;
        g += `<g data-it="${i}" class="sm-it"><rect class="w2-hit" x="${x - 4}" y="${y - 4}" width="${z + 8}" height="${z + 8}" rx="12" fill="transparent"/>` +
          (ring && inn ? `<circle cx="${x + z / 2}" cy="${y + z / 2}" r="${z * 0.6}" fill="${ring[0]}" stroke="${ring[1]}" stroke-width="3"/>` : '') +
          `<g opacity="${!inn ? 0.55 : 1}">${pic(s.item, x, y, z, s.cols && s.cols[i < s.a ? 0 : 1])}</g>` + (hideQ && !inn ? '' : '') + '</g>';
        if (s.cb && mover && ctx.mode === 'show') { const c = s.qb ? i - (leave ? s.a - s.b : s.a) + 1 : i + 1, last = s.qb ? c === s.b : i === tot - 1; g += `<g data-cb="${c}" pointer-events="none"><circle cx="${x + z / 2}" cy="${inn ? y - 4 : y + z + 6}" r="${inn ? 16 : 11}" fill="#fff" stroke="#1d2733" stroke-width="2"/><text x="${x + z / 2}" y="${inn ? y + 3 : y + z + 11}" text-anchor="middle" font-size="${inn ? 22 : 15}" font-weight="800" fill="${last ? '#1857b8' : '#1d2733'}">${c}</text></g>`; }
        if (inn && s.cnt) { k++; if (k <= s.cnt) g += `<g data-cn="${k}" pointer-events="none"><circle cx="${x + z / 2}" cy="${y - 6}" r="16" fill="#fff" stroke="#1d2733" stroke-width="2"/><text x="${x + z / 2}" y="${y + 1}" text-anchor="middle" font-size="22" font-weight="800" fill="${k === s.cnt && ctx.shown('n') ? '#1857b8' : '#1d2733'}">${k}</text></g>`; }
      }
      const C = window.AwsajCount;
      if (C && C.moving(ctx)) {
        const out = s.cm.t === 'out', more = s.in.some((x, i) => x === out && (out || i >= s.a));
        // the big touch place: the whole Coming box (or the whole picture, when some go); a tap moves 1
        if (more) g += out ? C.hit('T', 6, TOP, TX - 14, H - TOP - 6, { bare: 1, l: 'Take 1 away' }) : `<rect x="${TX}" y="${TY}" width="${TW}" height="${TH}" rx="14" ${C.HALO} pointer-events="none"/>` + C.hit('T', TX - 6, TY - 4, TW + 12, H - TY, { bare: 1, l: 'Put 1 in' });
        s.in.forEach((inn, i) => { if (!out && i < s.a) return; const go = inn === out; if (go && !out) return; const [x, y] = inn ? G.slot(i) : G.tslot(outIdx(s, i)), z = inn ? G.sz : G.bsz, p = inn ? 5 : 1; g += C.hit('i' + i, x - p, y - p, z + 2 * p, z + 2 * p, { back: !go, bare: !go, r: 14, l: go ? out ? 'Take 1 away' : 'Put 1 in' : 'Put 1 back' }).replace('stroke-width="5"', 'stroke-width="3"').replace('13 9', '8 6'); });
        C.taps(ctx, a => { const i = a === 'T' ? out ? s.in.lastIndexOf(true) : s.in.findIndex((x, j) => !x && j >= s.a) : +a.slice(1); if (i < 0) return; if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches && s.in[i] === out) ctx._anim = () => def.hopIn(ctx, [i]); s.in[i] = !s.in[i]; });
      } else delete s.cm;
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="A story: ${esc(TABS[s.ph])}, ${inN(s)} ${esc(word(s, 2))} ${esc(PLACE[s.scene] || '')}">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-it], [data-ph]',
    partLabel: (ctx, el) => el.dataset.ph != null ? `${TABS[+el.dataset.ph]}: the story at this point` : (ctx.s.in[+el.dataset.it] ? 'Tap: it goes' : 'Tap: it comes in'),
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const t = el.closest && el.closest('[data-ph]');
      if (t) { const ph = +t.dataset.ph; return ctx.act(() => { s.ph = ph; s.in = itemsAt(s, ph); s.cnt = ph === 2 ? inN(s) : 0; s.mark = 0; }); }
      const it = el.closest && el.closest('[data-it]'); if (!it) return;
      const i = +it.dataset.it, leave = s.act === 'leave';
      // it bounces in (a join story) or out (a leave story), as in Show me
      if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches && (leave ? s.in[i] : !s.in[i])) ctx._anim = () => def.hopIn(ctx, [i]);
      return ctx.act(() => { s.in[i] = !s.in[i]; s.ph = 1; s.cnt = 0; s.mark = 0; });
    },
    mount(ctx) { if (window.AwsajW1 && window.AwsajW1.gestures) window.AwsajW1.gestures(ctx, { noRing: () => true }); },
    summary: ctx => { const s = ctx.s; return { scene: s.scene, item: s.item, a: s.a, b: s.b, act: s.act, now: inN(s), ph: s.ph, ink: s.ink.length }; },
    help: [
      { demo: 'tap', say: 'Tap one in the Coming box: it comes into the story. Tap one in the story: it goes.', show: ctx => ({ tap: true, pts: [] }) },
      { demo: 'tap', say: 'Tap First, Then or Now to see the story at that point.', show: ctx => ({ tap: true, pts: [] }) },
    ],
    tips: ['Act it out: "First 2 frogs. Then 1 more jumps in. Now how many?"', 'Ask "Did the number get bigger or smaller? Why?"'],
    coach: [{ at: ctx => R2S(ctx, 8, 4, W - 16, 40), say: 'First, Then, Now: tap one to see the story there.', side: 'below' }, HELPBTN],
    geo, nums,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    storymat: ['🐸 Story mat', c => TK.open('storymat', c)],
  });
})();
