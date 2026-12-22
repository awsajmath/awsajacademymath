/* Kit tool: numcards (Number cards). Key and set-up keys as before: { k: 'numcards', from, to (up to 21 cards), hide: [values]
   (face down), order: 'shuffle' (mixed up), label }. Mixed-up cards are dealt the same way every time for a problem (Start
   again gives them back).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a card = turn it over (a face-down card shows its number;
   tap again turns it face down); drag a card to a new place in the row (the others make room). Under the picture: "In order?"
   (a ? until shown) and Mix them up. Behind the gear: From − / +, To − / +, Put them in order, Turn them all face up.
   Show steps: put the cards in order, then count on to each face-down card. A set-up that counts back (order: "desc", from
   bigger than to, hide listed biggest first, or a "count back" problem) lays the cards biggest first and counts back. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W3 = window.AwsajW3; if (!TK || !W1 || !W3) return;
  const { esc, clamp, int, NS, P2S, HELPBTN, elC, size } = TK.util;
  // the row of cards fits its width (no wide empty margins): fewer cards draw bigger
  // in a room (ra: its width / height) the cards widen a little (from 1.35 down to 1.1 times as tall as wide) to its shape
  // and the rows are centered in it (Tim, 4 Dec: the picture fills the tool area, large and centered)
  const geo = (n, fp, ra) => {
    const per = Math.max(1, Math.min(n, fp || 10)), rows = Math.ceil(n / per), w0 = Math.min(150, Math.floor(860 / per) - 12), h = Math.round(w0 * 1.35);
    const Hh = rows * (h + 16) - 16 + 16, Wof = w => per * (w + 12) - 12 + 16;
    let w = w0; if (ra > 0) w = clamp(((Hh * ra) - 16 + 12) / per - 12, w0, h / 1.1);
    let W = Wof(w), H = Hh; if (ra > 0) { W = Math.max(W, H * ra); H = Math.max(H, W / ra); }
    return { per, w, h, rows, x0: (W - Wof(w)) / 2 + 8, y0: (H - Hh) / 2 + 8, W, H };
  };
  const pos = (G, i) => [G.x0 + (i % G.per) * (G.w + 12), G.y0 + Math.floor(i / G.per) * (G.h + 16)];
  function deal(a, z, mix, seed) {
    const v = []; for (let x = a; x <= z; x++) v.push(x);
    if (mix) { let r = seed || 7; const rnd = () => { r = (r * 9301 + 49297) % 233280; return r / 233280; }; for (let i = v.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [v[i], v[j]] = [v[j], v[i]]; } if (v.length > 1 && v.every((x, i) => i === 0 || x > v[i - 1])) [v[0], v[1]] = [v[1], v[0]]; }
    return v;
  }
  // counting back (tool audit 18 Dec: "count back from 5" put 5 last): the cards are laid biggest first, left to right, top
  // to bottom (5, 4, 3, 2, 1, 0), and "in order" means that order. The set-up counts back when it says so (order: 'desc' |
  // 'back' | 'down' | 'reverse', back / desc: true), when from is bigger than to, when its face-down cards are listed
  // biggest first (hide: [4, 3, 2, 1, 0]), or when the problem says "count back" / "backwards"
  function countsBack(cfg) {
    const c = cfg || {}, o = String(c.order || '').toLowerCase();
    if (/^(desc|descending|back|backwards?|down|reverse)$/.test(o) || c.back === true || c.desc === true || c.reverse === true) return true;
    if (o === 'shuffle' || o === 'asc' || o === 'up') return false;
    if (c.from != null && c.to != null && int(c.from, 0) > int(c.to, 0)) return true;
    const h = Array.isArray(c.hide) ? c.hide.map(x => int(x, NaN)).filter(Number.isFinite) : [];
    if (h.length >= 2 && h.every((x, i) => i === 0 || x < h[i - 1])) return true;
    try { const P = window.AwsajPlayer, pr = P && P.currentProblem ? P.currentProblem() : null; return !!(pr && /\bcount(s|ing)?\s+(back|down)\b|\bbackwards?\b/i.test([pr.text, pr.label].filter(Boolean).join(' '))); } catch (e) { return false; }
  }
  /* Show me: the problem's own cards in a row. c.q: a card that is still a "?"; c.m: its part's colour; jumps between cards show 1 more */
  const NCC = { o: ['#fbe3cf', '#e07a1f'], g: ['#d8efdf', '#1e8a4c'], a: ['#dbe8fb', '#1857b8'] };
  function anim(ctx) {
    const M = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'), a = ctx._nc0, b = ctx._nc1; if (!M || !svg || !a || !b) return null; const q = M.seq(svg), el = v => svg.querySelector(`[data-ncv="${v}"]`);
    const ks = Object.keys(b.at), mv = ks.filter(v => a.at[v] && Math.hypot(a.at[v][0] - b.at[v][0], a.at[v][1] - b.at[v][1]) > 1), nw = ks.filter(v => !a.at[v]), ch = ks.filter(v => a.at[v] && a.at[v][2] !== b.at[v][2] && !mv.includes(v));
    mv.forEach((v, k) => q.move(el(v), { dx: a.at[v][0] - b.at[v][0], dy: a.at[v][1] - b.at[v][1], with: k > 0, ms: 800 })); if (b.jmp && !a.jmp) q.fade([...svg.querySelectorAll('[data-ncj]')], { gap: 260 });
    if (nw.length) q.appear(nw.map(el), { gap: 240 }); if (ch.length) q.appear(ch.map(el), { gap: Math.min(520, 3600 / ch.length) }); return q.play();
  }
  const seqWords = t => t.replace(/\s+/g, ' ');
  function plan(C, P, s0) {
    const st = [], go = C.goer(st, anim), SP = C.SP, bl = x => SP('a', x), R = C.read(P), t = seqWords(R.q), Js = C.jobs(P), J = Js.find(x => /^(seq|nb|mid|inv|one)$/.test(x.kind)) || Js[0];
    const has = v => new RegExp('(?<!\\d)' + v + '(?!\\d)').test(R.at + ' ' + (R.ans || []).join(' ')), known = /\d/.test(R.at + (R.ans || []).join(''));
    const cards = (vs, hid) => S => { S.c = vs.map(v => ({ v, down: false, q: hid.includes(v) })); S.jmp = 0; S.sh = 1; }, open = (S, hs, m) => S.c.forEach(c => { if (hs.includes(c.v)) { c.q = false; c.m = m || 'a'; } }), jump = (S, d) => { S.jmp = d; };
    const rng = (a, b) => Array.from({ length: Math.abs(b - a) + 1 }, (_, i) => a + (b < a ? -i : i));
    // put the numbers in order
    if (/\bin order\b|\border\b/i.test(t) && !/pictures?|days?|months?|\bfits?\b|circle all|which numbers?/i.test(t) && !(J && J.kind === 'seq' && !J.hid.every(Boolean))) {
      const N = x => (x.match(/\d+/g) || []).map(Number), q = N(t.replace(/□/g, '')), A = N(R.at).length ? N(R.at) : (R.ans || []).flatMap(N), dn = /(greatest|biggest|largest) first|from (?:the )?(greatest|biggest|largest)|start with the (greatest|biggest|largest)/i.test(t), srt = v => v.slice().sort((x, y) => dn ? y - x : x - y);
      let v = q.length >= 3 && new Set(q).size === q.length ? q : A.length >= 3 && A.length <= 6 && srt(A).join() === A.join() ? null : null; if (!v && A.length >= 3 && A.length <= 6 && srt(A).join() === A.join() && new Set(A).size === A.length) { v = A.slice(1).concat(A[0]); }
      if (!v || v.length > 6 || (A.length === v.length && srt(v).join() !== A.join())) return null; const o = srt(v), w = dn ? 'greatest' : 'smallest', J2 = { kind: 'order', o, dn };
      go('Look at the numbers.', S => { cards(v, [])(S); }); const lift = (S, i) => { S.c = o.slice(0, i + 1).map(x => ({ v: x, down: false, m: 'a' })).concat(v.filter(x => !o.slice(0, i + 1).includes(x)).map(x => ({ v: x, down: false }))); };
      go(`Find the ${w}: ${bl(o[0])}. Put it first.`, S => lift(S, 0)); go(`Find the ${w} of the rest: ${bl(o[1])}. Put it next.`, S => lift(S, 1)); if (o.length > 3) go(`Go on: ${o.slice(2, -1).map(bl).join(', ')}.`, S => lift(S, o.length - 2)); go(`${bl(o[o.length - 1])} is last. In order: ${o.map(bl).join(', ')}.`, S => lift(S, o.length - 1)); return [J2, st]; }
    if (J && J.kind === 'mid') { const n = J.n; go(`Look: ${n} and ${n + 2}. One is missing.`, cards([n, J.r, n + 2], [J.r])); go(`1 more than ${n} comes next.`, S => jump(S, 1)); go(`${bl(J.r)} is between ${n} and ${n + 2}.`, S => open(S, [J.r])); return [J, st]; }
    if (J && (J.kind === 'nb' || J.kind === 'inv' || J.kind === 'one')) { const n = J.n, w = J.kind === 'one' ? J.w : (J.kind === 'nb' ? J.dir > 0 : !J.up) ? 'more' : 'less', lo = Math.max(0, w === 'more' ? n - 2 : n - 1), hi = w === 'less' ? n + 2 : n + 1; if (n < 1 && w !== 'more') return null; const h = w === 'both' ? [n - 1, n + 1] : [w === 'more' ? n + 1 : n - 1];
      go(`Find ${SP('o', n)}.`, S => { cards(rng(lo, hi), h)(S); S.c.find(c => c.v === n).m = 'o'; }); if (w !== 'more') { go('1 less is the card before.', S => { S.jv = [n, n - 1]; }); if (w === 'both') go(`1 less than ${n} is ${bl(n - 1)}.`, S => open(S, [n - 1])); } if (w !== 'less') go('1 more is the card after.', S => { S.jv = [n, n + 1]; });
      go(J.kind === 'nb' ? `${bl(J.r)} comes ${J.dir > 0 ? 'after' : 'before'} ${n}.` : J.kind === 'inv' ? `1 ${J.up ? 'more' : 'less'} than ${bl(J.r)} is ${n}.` : `1 ${w === 'less' ? 'less' : 'more'} than ${n} is ${bl(w === 'less' ? n - 1 : n + 1)}.`, S => open(S, h)); return [J, st]; }
    let v = null, hid = null, d = 1;
    if (J && J.kind === 'seq' && J.v.length <= 10) { v = J.v; hid = v.filter((x, i) => J.hid[i]); d = J.d; }
    else if (!J || J.kind === 'nb') { const h = s0.c.filter(c => c.down).map(c => c.v); if (h.length && s0.c.length <= 12 && h.length < s0.c.length && !s0.mix && /track|missing|count|complete|fill|at (?:each|the) arrow|hidden|comes next|numbers before|the start and the end/i.test(t) && (!known || h.every(has))) { v = s0.c.map(c => c.v); hid = h; d = s0.desc ? -1 : 1; if (!s0.desc && /back/i.test(t) && !/count on|forward/i.test(t)) { v = v.slice().reverse(); d = -1; } } }
    if (v) { const i0 = v.findIndex(x => !hid.includes(x)), m = Math.abs(d), J2 = J && J.kind === 'seq' ? J : { kind: 'seq', v, d, hid: v.map(x => hid.includes(x)) }; if (i0 < 0) return null; const kn = v.filter(x => !hid.includes(x)), fw = hid.filter(x => v.indexOf(x) > i0), bk = hid.filter(x => v.indexOf(x) < i0);
      go(`Read the cards: ${kn.join(', ')}.`, cards(v, hid)); go(d > 0 ? `Count on. Each card is ${m} more.` : `Count back. Each card is ${m} less.`, S => { jump(S, d); const f = v.findIndex((x, i) => i > i0 && hid.includes(x)), c = S.c.find(q => q.v === (f > 0 ? v[f - 1] : v[i0])); if (c && !c.q) c.m = 'o'; }); const L = x => x.map(bl).join(', ');
      if (fw.length) go(fw.length === 1 ? `After ${fw[0] - d} comes ${bl(fw[0])}.` : `Count ${d > 0 ? 'on' : 'back'}. The missing cards are ${L(fw)}.`, S => open(S, fw)); if (bk.length) go(`Look at the start. Before ${v[i0]} ${bk.length === 1 ? 'is' : 'are'} ${L(bk)}.`, S => open(S, bk)); return [J2, st]; }
    if (J && J.kind === 'ord' && J.n <= 10) { const n = J.n; go('Start at the front.', S => { cards(rng(1, Math.max(n, Math.min(10, s0.c.length))), [])(S); }); go(`Count: ${rng(1, n).map(C.ordn).join(', ')}.`, S => { S.c.forEach(c => { if (c.v < n) c.m = 'g'; }); }); go(`Card ${n} is the ${bl(C.ordn(n))}.`, S => { S.c[n - 1].m = 'a'; }); return [J, st]; }
    if (J && J.kind === 'count' && J.n <= 12 && J.n === s0.c.length && s0.a === 1) { const n = J.n; go('Look at the cards. Start at 1.', S => { cards(rng(1, n), [])(S); }); go(`Count each card: ${C.upto(1, n, 1)}.`, S => { S.jmp = 1; S.c.forEach(c => { c.m = 'g'; }); }); go(`The last card is ${bl(n)}. There are ${bl(n)}.`, S => { S.c[n - 1].m = 'a'; }); return [J, st]; }
    // "Count the apples. Circle the number.": 1 number for each, then the last number is the card
    if (J && J.kind === 'count' && !J.give && J.n >= 1 && s0.z <= 10 && J.n <= s0.z && !s0.c.some(c => c.down && c.v !== J.n) && /\b(circle|point|find|write)\b|how many/i.test(t)) { const n = J.n; go('Count. Say 1 number for each one.', S => { cards(rng(1, s0.z), [])(S); }); go(`Start at 1: ${C.upto(1, n, 1)}.`, S => { S.c.forEach(c => { if (c.v <= n) c.m = 'g'; }); }); go(`The last number is ${bl(n)}. Circle ${bl(n)}.`, S => { S.c[n - 1].m = 'a'; }); return [J, st]; }
    // "Circle 7.": count on to it
    { const m = t.match(/^\W*circle (?:the )?(?:number )?(\d+)\.?\s*$/i), lo = Math.min(...s0.c.map(c => c.v)); if (m && +m[1] > lo && +m[1] <= s0.z && s0.c.length <= 11 && (!known || has(+m[1]))) { const n = +m[1]; go(`Look for ${SP('y', n)}. Start at ${lo}.`, S => { cards(rng(lo, s0.z), [])(S); }); go(`Count on: ${C.upto(lo, n, 1)}.`, S => { S.c.forEach(c => { if (c.v <= n) c.m = 'g'; }); }); go(`This is ${bl(n)}.`, S => { S.c.find(c => c.v === n).m = 'a'; }); return [{ kind: 'count', n, find: 1 }, st]; } }
    if (J && J.kind === 'sum' && J.role === 'r' && !J.same && J.tf == null && J.b >= 1 && J.b <= 9) { const { a, b, r, op } = J, u = op === '+'; go(`Start at ${SP('o', a)}.`, S => { cards(rng(a, r), rng(a, r).slice(1))(S); S.c[0].m = 'o'; }); go(`Count ${u ? 'on' : 'back'} ${b}. Jump 1 card each time.`, S => jump(S, u ? 1 : -1)); go(`${rng(a, r).slice(1, -1).concat(bl(r)).join(', ')}.<br>${C.so(J)}`, S => { open(S, rng(a, r).slice(1, -1), 'g'); open(S, [r]); }); return [J, st]; }
    return null;
  }
  const inOrder = s => s.c.every((c, i) => i === 0 || (s.desc ? c.v < s.c[i - 1].v : c.v > s.c[i - 1].v));
  const bySize = s => (x, y) => s.desc ? y.v - x.v : x.v - y.v;
  const def = {
    demo(ctx, P) { const C = window.AwsajCount; if (!C) return null; const r = plan(C, P, ctx.start ? JSON.parse(ctx.start) : ctx.s); return r && C.plan(r[0], r[1], { hint: r[0].kind === 'order' ? 'Now you try. Drag the cards in order.' : 'Say the number. Then tap the ? card.' }); },
    // the problem's own numbers when the set-up's cards do not have them
    fromProb(c, P) {
      const C = window.AwsajCount, J = C && C.jobs(P)[0]; if (!J) return null; let a = int(c.from, 1), z = int(c.to, 5); const lo = Math.min(a, z), hi = Math.max(a, z), hd = (Array.isArray(c.hide) ? c.hide : c.hide != null ? [c.hide] : []).map(Number); let v = null, h = null;
      if (J.kind === 'seq' && Math.abs(J.d) === 1) { v = J.v; h = v.filter((x, i) => J.hid[i]); } else if (J.kind === 'nb' || J.kind === 'inv') { v = [J.n, J.r]; h = [J.r]; } else if (J.kind === 'one') { v = [J.n - 1, J.n + 1]; h = J.w === 'both' ? v : [J.r]; } else if (J.kind === 'mid') { v = [J.n, J.n + 2]; h = [J.r]; }
      if (!v) return null; const x = Math.max(0, Math.min(...v)), y = Math.max(...v); if (x >= lo && y <= hi && h.every(q => hd.includes(q))) return null; if (x >= lo && y <= hi) return Object.assign({}, c, { hide: [...new Set(hd.concat(h))], order: undefined });
      return { from: x, to: Math.max(y, x + 2), hide: h, order: J.kind === 'seq' && J.d < 0 ? 'desc' : undefined };
    },
    key: 'numcards', title: 'Number cards', icon: '🃏', place: 'band', kit: 'Cards', ctrlAt: 'under', headH: 0, winId: 'p-numcards', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) {
      let a = int(cfg.from, 1), z = int(cfg.to, 5); if (z < a) [a, z] = [z, a]; z = Math.min(z, a + 20);
      const hide = (Array.isArray(cfg.hide) ? cfg.hide : cfg.hide != null ? [cfg.hide] : []).map(x => int(x, NaN)), mix = cfg.order === 'shuffle';
      const desc = !mix && countsBack(cfg), v0 = deal(a, z, mix, a * 31 + z);
      return { a, z, mix, desc, c: (desc ? v0.reverse() : v0).map(v => ({ v, down: hide.includes(v) })), rev: { a: true, z: true, o: true } };
    },
    // the cards show From and To: the one reading is "In order?" (a ? until shown)
    read: ctx => [{ k: 'ok', label: 'In order?', val: inOrder(ctx.s) ? 'Yes' : 'Not yet' }],
    controls(ctx) {
      const s = ctx.s, n = s.c.length;
      return [
        { t: 'btn', k: 'mix', label: 'Mix them up', ic: 'split', dis: n < 2, why: 'Mix needs 2 or more cards', run: () => { s.mix = true; def.redeal(s, s.a, s.z, (n * 13 + ctx.hist.length * 7 + (s.seed = (s.seed || 1) + 1)) | 0); } },
        { t: 'step', k: 'a', label: 'From', val: s.a, min: 0, max: 9999, opt: true, inc: () => { if (s.a >= s.z) { ctx.toast('From is the last card'); return false; } def.redeal(s, s.a + 1, s.z); }, dec: () => { if (s.z - (s.a - 1) > 20) { ctx.toast('Up to 21 cards'); return false; } def.redeal(s, s.a - 1, s.z); } },
        { t: 'step', k: 'z', label: 'To', val: s.z, min: 0, max: 10019, opt: true, inc: () => { if (s.z + 1 - s.a > 20) { ctx.toast('Up to 21 cards'); return false; } def.redeal(s, s.a, s.z + 1); }, dec: () => { if (s.z <= s.a) { ctx.toast('To is the first card'); return false; } def.redeal(s, s.a, s.z - 1); } },
        { t: 'btn', k: 'sort', label: 'Put them in order', ic: 'next', opt: true, dis: inOrder(s), why: 'They are in order', run: () => { s.c.sort(bySize(s)); s.mix = false; } },
        { t: 'btn', k: 'up', label: 'Turn them all face up', ic: 'eye', opt: true, dis: !s.c.some(c => c.down), why: 'Every card is face up', run: () => { s.c.forEach(c => { if (c.down) s.rev['v' + c.v] = true; }); } },
      ];
    },
    hidden: (ctx, c) => c.down && !ctx.shown('v' + c.v),
    // what the model shows (tools_touch_test): every face-up card
    shows(ctx) { return ctx.s.c.filter(c => !this.hidden(ctx, c)).map(c => String(c.v)); },
    // a card that is the problem's answer (not a number it gives) is dealt face down
    hideAnswer(cfg, A) {
      let a = int(cfg.from, 1), z = int(cfg.to, 5); if (z < a) [a, z] = [z, a]; z = Math.min(z, a + 20);
      const hide = (Array.isArray(cfg.hide) ? cfg.hide : cfg.hide != null ? [cfg.hide] : []).slice();
      for (let x = a; x <= z; x++) if (A.hit(x) && !hide.map(Number).includes(x)) hide.push(x);
      cfg.hide = hide; return cfg;
    },
    // Show steps: mixed-up cards go in order (all lit), then count on along the row, a card a step (a few when there are
    // many), each lit, up to the last face-down card, which each turns over as it is reached
    steps(ctx) {
      const s = ctx.s, out = [], all = s.c.map(c => c.v).sort((x, y) => s.desc ? y - x : x - y), down = new Set(s.c.filter(c => c.down).map(c => c.v));
      const on = s.desc ? 'Count back' : 'Count on';
      if (!inOrder(s)) out.push({ say: `Put them in order, ${s.desc ? 'biggest' : 'smallest'} first: ${all.map(v => down.has(v) ? '?' : v).join(', ')}`, hi: '[data-card]', run: X => { X.c.sort(bySize(X)); } });
      const lastDown = Math.max(-1, ...all.map((v, i) => down.has(v) ? i : -1)), end = lastDown >= 0 ? lastDown + 1 : all.length;
      const per = Math.max(1, Math.ceil(end / (10 - out.length)));
      for (let k = 0; k < end; k += per) {
        const e = Math.min(end, k + per), vs = all.slice(k, e), dn = vs.filter(v => down.has(v)), prev = k > 0 ? all[k - 1] : null;
        let say = dn.length ? (vs.length === 1 && prev != null ? (s.desc ? `1 less than ${prev} is ${vs[0]}` : `After ${prev} comes ${vs[0]}`) : vs.length === 1 && all[1] != null ? (s.desc ? `${vs[0]} is 1 more than ${all[1]}` : `${vs[0]} comes just before ${all[1]}`) : `${on}: ${vs.join(', ')}`)
          : k ? `${vs.join(', ')}. ${on}: ${all.slice(Math.max(0, e - 5), e).join(', ')}` : `Start at ${vs[0]}` + (vs.length > 1 ? `: ${vs.join(', ')}` : '');
        if (dn.length) say += `. The card is ${dn.join(' and ')}`;
        const hi = []; for (let i = k; i < e; i++) hi.push(`[data-card="${i}"]`);
        out.push({ say, hi, run: dn.length ? X => { dn.forEach(v => { X.rev['v' + v] = true; }); } : null });
      }
      if (!out.length) return [{ say: 'The cards are in order', hi: '[data-card]', run: X => { X.rev.ok = true; } }];
      const L = out[out.length - 1], r0 = L.run; L.run = X => { if (r0) r0(X); X.rev.ok = true; };
      if (!down.size) L.say += '. The cards are in order';
      return out;
    },
    redeal(s, a, z, seed) { const down = new Set(s.c.filter(c => c.down).map(c => c.v)), v0 = deal(a, z, s.mix, seed || a * 31 + z); s.a = a; s.z = z; s.c = (s.desc && !s.mix ? v0.reverse() : v0).map(v => ({ v, down: down.has(v) })); s.rev.ok = false; },
    summary: ctx => { const s = ctx.s; return { from: s.a, to: s.z, mix: s.mix, back: !!s.desc, order: s.c.map(c => c.v), down: s.c.filter(c => c.down).map(c => c.v), inOrder: inOrder(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // the cards take as many rows as draw them biggest in the tool's room (fluid); kept off the saved state
    fit(ctx) {
      const s = ctx.s, rm = ctx.room(), n = s.c.length, set = p => Object.defineProperty(s, '_per', { value: p, writable: true, configurable: true, enumerable: false });
      let best = Math.max(1, Math.min(n, 10)); set(best);
      if (!(rm.w > 0 && rm.h > 0) || n < 4) return;
      const k = p => { const G = geo(n, p, s._ra); return Math.min(rm.w / G.W, rm.h / G.H); }; let kb = k(best);
      [Math.ceil(n / 2), Math.ceil(n / 3)].filter(p => p >= 2 && p < best).forEach(p => { const kp = k(p); if (kp > kb * 1.03) { best = p; kb = kp; } });
      set(best);
    },
    draw(ctx) {
      const show = ctx.mode === 'show' && ctx.stp && ctx.stp.demo && ctx.s.sh; if (!show) ctx._nc0 = ctx._nc1 = null;
      const rm = ctx.room(); Object.defineProperty(ctx.s, '_ra', { value: rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 0, writable: true, configurable: true, enumerable: false });
      this.fit(ctx);
      const { s, v } = ctx, G = geo(s.c.length, s._per, s._ra), sel = ctx.sel || {}, H = G.H, W = G.W;
      let g = '';
      // Show me's cards, with a jump over the gap between cards that are side by side
      if (show) {
        const one = G.rows === 1, top = one ? G.w * 0.42 : 0, H1 = H + top, now = { at: {}, jmp: s.jmp || (s.jv ? 1 : 0) }, y00 = one ? G.y0 + top * 0.6 : G.y0;
        s.c.forEach((c, i) => { const [x, y1] = pos(G, i), y = y1 - G.y0 + y00, m = NCC[c.m], cx = x + G.w / 2; now.at[c.v] = [x, y, (c.q ? 'q' : '') + (c.m || '')];
          g += `<g data-ncv="${c.v}"><rect x="${x}" y="${y}" width="${G.w}" height="${G.h}" rx="12" fill="${c.q ? '#3d5a80' : m ? m[0] : '#fff'}" stroke="${m ? m[1] : '#1d2733'}" stroke-width="${m ? 6 : 3.5}"/><text x="${cx}" y="${y + G.h / 2 + 2}" font-size="${c.q ? G.w * 0.5 : Math.min(G.w * 0.55, G.w * 1.5 / Math.max(2, String(c.v).length))}" font-weight="800" fill="${c.q ? '#fff' : m ? m[1] : '#1d2733'}" text-anchor="middle" dominant-baseline="central">${c.q ? '?' : c.v}</text></g>`; });
        const J = []; if (one && s.jv) { const a = s.c.findIndex(c => c.v === s.jv[0]), b = s.c.findIndex(c => c.v === s.jv[1]); if (a >= 0 && b >= 0) J.push([a, b, b > a ? '+1' : '−1']); } else if (one && s.jmp) for (let i = 1; i < s.c.length; i++) J.push([i - 1, i, (s.jmp > 0 ? '+' : '−') + Math.abs(s.jmp)]);
        J.forEach(([a, b, t]) => { const xa = pos(G, a)[0] + G.w / 2 + (b > a ? 8 : -8), xb = pos(G, b)[0] + G.w / 2 + (b > a ? -8 : 8), y = y00 - 6, u = G.w * 0.3, s1 = b > a ? -1 : 1; g += `<g data-ncj="${a}"><path d="M${xa} ${y}Q${(xa + xb) / 2} ${y - u * 1.5} ${xb} ${y}" fill="none" stroke="#1e8a4c" stroke-width="5"/><path d="M${xb + s1 * 14} ${y - 13}L${xb} ${y}L${xb + s1 * -3} ${y - 19}" fill="none" stroke="#1e8a4c" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><text x="${(xa + xb) / 2}" y="${y - u * 0.75 - G.w * 0.13}" font-size="${G.w * (s.c.length > 6 ? 0.32 : 0.24)}" font-weight="800" fill="#1e8a4c" text-anchor="middle" stroke="#fff" stroke-width="6" paint-order="stroke">${t}</text></g>`; });
        const j = JSON.stringify(now); if (!ctx._nc1 || ctx._nc1.j !== j) { ctx._nc0 = ctx._nc1; ctx._nc1 = Object.assign(now, { j }); }
        v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H1}" xmlns="${NS}" role="img" aria-label="Number cards">${g}</svg>`; size(ctx, W, H1); return;
      }
      s.c.forEach((c, i) => {
        const [x, y] = pos(G, i), col = s.col['v' + c.v], dn = this.hidden(ctx, c);
        g += `<g data-card="${i}"><rect class="nc-card${dn ? ' down' : ''}${sel.card === i ? ' hi' : ''}" x="${x}" y="${y}" width="${G.w}" height="${G.h}" rx="12"${col && !dn ? ` style="fill:${col}"` : ''}/>` +
          (dn ? `<text class="nc-back" x="${x + G.w / 2}" y="${y + G.h / 2 + 2}" font-size="${G.w * 0.42}" text-anchor="middle" dominant-baseline="middle">?</text>` : `<text class="nc-t" x="${x + G.w / 2}" y="${y + G.h / 2 + 2}" font-size="${Math.min(G.w * 0.55, G.w * 1.5 / Math.max(2, String(c.v).length))}" text-anchor="middle" dominant-baseline="middle">${c.v}</text>`) + '</g>';
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Number cards">${g}</svg>`;
      size(ctx, W, H);
    },
    slotAt(ctx, p) { const G = geo(ctx.s.c.length, ctx.s._per, ctx.s._ra), r = clamp(Math.floor((p[1] - G.y0 + 8) / (G.h + 16)), 0, G.rows - 1), c = clamp(Math.round((p[0] - G.x0 - G.w / 2) / (G.w + 12)), 0, G.per - 1); return clamp(r * G.per + c, 0, ctx.s.c.length - 1); },
    move(ctx, from, to) { const s = ctx.s; if (from === to) return false; const [c] = s.c.splice(from, 1); s.c.splice(to, 0, c); s.rev.ok = false; },
    parts: '[data-card]',
    partLabel: (ctx, el) => { const c = ctx.s.c[+el.dataset.card]; return def.hidden(ctx, c) ? 'A card, face down' : 'Card ' + c.v; },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-card]'); return g ? 'v' + ctx.s.c[+g.dataset.card].v : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^v-?\d+$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): the card turns over (a face-down card shows its number; tap again: face down)
    tap(ctx, el) {
      TK.closePops();
      const g = el.closest && el.closest('[data-card]'); if (!g) return;
      const s = ctx.s, c = s.c[+g.dataset.card]; if (!c) return; const k = 'v' + c.v;
      ctx.sel = { card: +g.dataset.card };
      if (this.hidden(ctx, c)) return ctx.act(() => { s.rev[k] = true; });
      return ctx.act(() => { c.down = true; s.rev[k] = false; s.all = false; });
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const g = el.closest && el.closest('[data-card]'); return g ? { i: +g.dataset.card } : null; },
        over: (ref, p) => { const to = this.slotAt(ctx, p); return to === ref.i ? null : { text: 'Put it ' + (to + 1) + (to === 0 ? 'st' : to === 1 ? 'nd' : to === 2 ? 'rd' : 'th'), go: true }; },
        drop: (ref, p) => { const to = this.slotAt(ctx, p); if (to === ref.i) return ctx.draw(); ctx.act(() => this.move(ctx, ref.i, to)); },
        noRing: () => true,
      });
    },
    cardC(ctx, i) { const G = geo(ctx.s.c.length, ctx.s._per, ctx.s._ra), [x, y] = pos(G, i); return P2S(ctx, x + G.w / 2, y + G.h / 2); },
    help: [
      { demo: 'drag', say: 'Drag a card to a new place. The others make room.', show: ctx => ({ pts: [def.cardC(ctx, 0), def.cardC(ctx, Math.min(2, ctx.s.c.length - 1))] }) },
      { demo: 'tap', say: 'Tap a card to turn it over.', show: ctx => ({ tap: true, pts: [def.cardC(ctx, ctx.s.c.length - 1)] }) },
      { demo: 'field', say: 'Tap the ? under In order? to check: are the cards in order?', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="ok"]')] }) },
      { demo: 'tap', say: 'The gear has From and To, Put them in order and Turn them all face up.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Mix them up and ask students to put them in order, smallest first.',
      'Turn a card face down (tap it) and ask "Which number is hiding? How do you know?"',
      'Change From and To (the gear) for bigger numbers: 37 to 40, or count back.'],
    coach: [{ at: ctx => { const p = def.cardC(ctx, 0); return p && { left: p[0] - 34, top: p[1] - 44, right: p[0] + 34, bottom: p[1] + 44, width: 68, height: 88 }; }, say: 'Drag a card to put the cards in order. Tap a card to turn it over.', side: 'below' }, HELPBTN],
    inOrder,
  };
  TK.define(def);
})();
