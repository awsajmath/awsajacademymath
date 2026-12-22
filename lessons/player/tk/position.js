/* Kit tool: position (on, under, next to, in front of, behind, above, far from). Key and set-up keys as before:
   { k: 'position', obj: 'teddy' | 'ball' | 'cat' | 'car' | 'apple' | 'cup' ..., hide: true (the position word is ? until shown), color,
   spot: 'on' | 'under' | 'next' | 'front' | 'behind' | 'above' | 'far' (or the words: 'next to', 'in front of', ...: where it starts) }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag the picture to a place (it settles on the nearest place);
   tap a dashed circle = put it there; tap the table = put it on the table; tap the picture = show the word (tap again: ?).
   Under the picture: the position word (a "?" to show when hidden) and Say it. Behind the gear: Picture (which thing),
   Hide the word after each move / Show the word. Show steps: find the table, look at the thing, then the word. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { esc, NS, P2S, elC, HELPBTN, size } = TK.util;
  const W = 900, H = 600, TB = { x0: 300, x1: 640, top: 270, floor: 480 };
  // the places: where the object sits (x, y = its feet), its scale and whether it is drawn behind the table
  const SPOTS = {
    on: { x: 470, y: TB.top, s: 1, w: 'on' }, under: { x: 410, y: TB.floor, s: 0.9, w: 'under' }, next: { x: 760, y: TB.floor, s: 1, w: 'next to' },
    front: { x: 540, y: 570, s: 1.15, w: 'in front of' }, behind: { x: 560, y: 420, s: 0.75, back: true, w: 'behind' }, above: { x: 470, y: 150, s: 1, w: 'above' },
    far: { x: 110, y: TB.floor, s: 0.85, w: 'far from' },
  };
  const ORDER = ['on', 'under', 'next', 'front', 'behind', 'above', 'far'];
  const OBJS = ['teddy', 'ball', 'cat', 'car', 'apple', 'cup', 'fish', 'flower', 'star'];
  const nm = o => o === 'teddy' ? 'teddy' : String(o);
  /* the two things and the word that the problem itself is about ("Circle the cat under the table.", "The star is to the _ of the
     circle."): the scene opens with those, never with a teddy and a table that are not in the question; null = not sure */
  const PW = 'in front of|next to|on top of|on the top of|inside|behind|under|below|above|beside|on|in', WD = { 'on top of': 'on', 'on the top of': 'on', inside: 'in', beside: 'next to' };
  const NO = /^(word|shape|shapes|animal|thing|things|fruit|picture|one|place|words|model|map|same|copy|seat|other|back|front|left|right|middle|top|bottom|dashed|slide|whole|path|end)$/;
  function fromWords(P) {
    const SM = window.AwsajSM; if (!SM || !P) return null;
    const two = x => String(x || '').replace(/(parking) (lot)|(soccer) (field)|(palm) (trees?)/g, z => z.replace(' ', '_')), I = SM.info(P), Q = two(I.low.replace(/[←→★]/g, ' ').replace(/\s+/g, ' ')), how = (I.how || []).join(' ').toLowerCase().replace(/l-hand side: ?/g, ''), A = two(String(I.answer || '').toLowerCase().replace(/[“”]/g, '')), n1 = '(?:the |a |an |my |your )?(?:blue |red |purple |green |yellow )?([a-z_]+)';
    if (/draw where|compare|sees|can see|see it|from each side|which seat|circle the seat|different|same|find where each|circle all/.test(Q)) return null;
    const mk = (a, w, b, b2) => { if (!a || !b || a === b || NO.test(a) || NO.test(b)) return null; w = WD[w] || w; [a, b, b2] = [a, b, b2].map(x => x && x.replace('_', ' ')); return /left|right/.test(w) ? { it: [a, w + ' of', b], ask: w } : { it: b2 ? [a, 'between', b, b2] : [a, w, b], ask: w }; }; let m;
    // left or right: the answer says which side
    if ((m = Q.match(/(?:draw|put|show) an? (\w+) to the (left|right) of the (\w+)/))) return mk(m[1], m[2], m[3]);
    if ((m = A.match(/the (\w+) is to the (left|right) of the (\w+)/))) return mk(m[1], m[2], m[3]);
    if ((m = Q.match(/the (\w+) is to the (left|right) of the (\w+)/)) && /^true/.test(A)) return mk(m[1], m[2], m[3]);
    if ((m = Q.match(/(?:is )?the (\w+) (?:is )?(?:to the )?(?:left (?:of )?or right of|left or right of|to the of) (?:the )?(\w+)/)) || (m = Q.match(/the (\w+) is to the of the (\w+)/))) { const s = A || how, l = /\bleft\b/.test(s), r = /\bright\b/.test(s); return l !== r ? mk(m[1], l ? 'left' : 'right', m[2]) : null; }
    if ((m = Q.match(/circle the \w+ to the (left|right) of the (\w+)/))) { const t = (A.match(/the (\w+)/) || how.match(/circle (?:the )?(\w+)\.?\s*$/) || [])[1]; return mk(t, m[1], m[2]); }
    // between two things
    if ((m = Q.match(/circle the \w+ between the (\w+) and the (\w+)/)) && A) return mk((A.match(/(?:the )?(\w+)/) || [])[1], 'between', m[1], m[2]);
    if ((m = Q.match(/the (\w+) is between the and the/)) && A) { const z = A.match(/(\w+) and (?:the )?(\w+)/); return z ? mk(m[1], 'between', z[1], z[2]) : null; }
    // two words to choose from: the answer is one of them
    if ((m = Q.match(/the (\w+) (?:is )?(on|under|above|below|behind|in) (?:or )?(on|under|above|below|behind|in) the (\w+)/))) { const s = A || how, h = [m[2], m[3]].filter(w => new RegExp('\\b' + w + '\\b').test(s)); return h.length === 1 ? mk(m[1], h[0], m[4]) : null; }
    if ((m = Q.match(new RegExp(`(?:which|circle the) \\w+ (?:is )?(above|below|under|next to) the (\\w+)`))) && NO.test((Q.match(/(?:which|circle the) (\w+)/) || [])[1])) { const t = ((A || (Q.match(/\? (.*)$/) || [])[1] || '').match(/the (\w+)/) || [])[1]; return mk(t, m[1], m[2]); }
    if ((m = Q.match(/(?:place for|draw) the (\w+)/)) && !/next to|above|below/.test(Q)) { const z = A.match(new RegExp(`(${PW}) the (\\w+)`)); return z ? mk(m[1], z[1], z[2]) : null; }
    // no words in the question (a picture): the steps of the answer name the two things
    if ((m = how.match(/find the (\w+)\. (?:look at )?the (\w+)(?: is (?:higher|lower|further \w+))?\. circle (above|below|under|left|right|on)\b(?! or)/))) return mk(m[2], m[3], m[1]);
    if ((m = how.match(/find the (\w+)\. look at the (\w+)\. circle (above|below|under|left|right|on)\b(?! or)/))) return mk(m[2], m[3], m[1]);
    if ((m = how.match(/look at the (\w+) and the (\w+)\. the \1 is (?:higher|lower)\. circle (above|below|under)/))) return mk(m[1], m[3], m[2]);
    if ((m = how.match(/find the (\w+)\. go (up|down)\. draw an? (\w+)/))) return mk(m[3], m[2] === 'up' ? 'above' : 'below', m[1]);
    // the words say it: circle, draw, show or find a thing in its place; else the answer's own sentence
    if ((m = Q.match(new RegExp(`(?:circle|draw|show|color|put|find|point to|which) ${n1} (?:is |goes )?(${PW}) (?:the |a )?(\\w+)`)))) return mk(m[1], m[2], m[3]);
    if ((m = A.match(new RegExp(`${n1} (?:is|are|goes) (?:only )?(${PW}) (?:the |a )(\\w+)`)))) return mk(m[1], m[2], m[3]);
    return null;
  }
  const def = {
    key: 'position', title: 'Position', icon: '🧸', place: 'tab', kit: 'Shapes', headH: 0, winId: 'p-position',
    winW: (ctx, AW) => Math.min(AW * 0.5, 680),
    // Tim, 13 Dec: one tool. Position opens Position scene (tk/placescene.js) with the same thing and place
    redirect(c, P) {
      if (!(window.AwsajTK.defs || {}).placescene) return null;
      const own = fromWords(P); if (own) return { k: 'placescene', scene: 'table', items: [own.it], ask: own.ask, hide: true };
      const said = P && (P.text || P.note) ? 0 : 1;   // a problem about other things: the scene is there to use, with no answer of its own
      // the word: spot / at, else the first position word in the label ("Position word: in front of"); with no word at all the
      // thing starts next to the table with no answer asked (18 Dec audit: every set-up without a spot opened as "next to")
      let w = String(c.spot || c.at || '').toLowerCase().trim();
      if (!w && c.label) { const m = String(c.label).toLowerCase().replace(/^[^:]*:/, '').match(/\b(in front of|next to|behind|under|below|above|on|in)\b/); if (m) w = m[0]; }
      if (w === 'below') w = 'under';
      if (w === 'in') return { k: 'placescene', scene: 'table', items: [[String(c.obj || 'teddy'), 'in', 'box']], ask: said ? 'in' : '', hide: c.hide !== false };
      const k = SPOTS[w] ? w : ORDER.find(x => SPOTS[x].w === w) || null, word = k ? SPOTS[k].w : 'next to';
      return { k: 'placescene', scene: 'table', items: [[String(c.obj || 'teddy'), word, 'table']], ask: k && said ? word : '', hide: c.hide !== false };
    },
    init(cfg) {
      const I = (window.AwsajTools2 || {}).ICON || {}, obj = I[String(cfg.obj || 'teddy').toLowerCase()] ? String(cfg.obj || 'teddy').toLowerCase() : 'teddy';
      const w = String(cfg.spot || cfg.at || '').toLowerCase().trim(), spot = SPOTS[w] ? w : ORDER.find(k => SPOTS[k].w === w) || 'next';
      return { obj, spot, hide: !!cfg.hide, colr: W2.colHex(cfg.color) || null, rev: cfg.hide ? {} : { w: true } };
    },
    read(ctx) { const s = ctx.s; return [{ k: 'w', label: `The ${nm(s.obj)} is … the table`, val: SPOTS[s.spot].w, big: true }]; },
    controls(ctx) {
      const s = ctx.s, I = (window.AwsajTools2 || {}).ICON || {};
      return [
        { t: 'btn', k: 'say', label: 'Say it: hear where it is', html: 'Say it', ic: 'speak', noUndo: true, run: () => this.say(ctx) },
        { t: 'seg', k: 'obj', label: 'Picture', val: s.obj, opt: true, opts: OBJS.filter(o => I[o]).map(o => [o, o]), pick: v => { s.obj = v; } },
        { t: 'seg', k: 'hide', label: 'The word', val: s.hide ? 1 : 0, opt: true, opts: [[0, 'Shows'], [1, '? after each move']], pick: v => { s.hide = !!+v; s.rev.w = !s.hide; if (s.hide) s.all = false; } },
      ];
    },
    say(ctx) { const s = ctx.s; ctx.toast(s.hide && !ctx.shown('w') ? `Where is the ${nm(s.obj)}? Say it, then tap the ? to check.` : `The ${nm(s.obj)} is ${SPOTS[s.spot].w} the table.`); },
    // what the model shows (tools_touch_test): the position word when it shows (no numbers)
    shows(ctx) { return ctx.shown('w') ? [SPOTS[ctx.s.spot].w] : []; },
    // Show steps: find the table (lit), look at the thing (lit), then the word (both lit)
    steps(ctx) {
      const s = ctx.s, p = SPOTS[s.spot], T = '[data-table] > rect', O = '[data-obj] > rect';
      return [{ say: 'Find the table.', hi: T, run: S => { S.rev.w = false; } },
        { say: `Now look at the ${nm(s.obj)}.`, hi: O, run: S => { S.rev.w = false; } },
        { say: `The ${nm(s.obj)} is ${p.w} the table.`, hi: [O, T], run: S => { S.rev.w = true; } }];
    },
    summary: ctx => { const s = ctx.s; return { obj: s.obj, spot: s.spot, word: SPOTS[s.spot].w, hide: s.hide, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    objSVG(ctx, x, y, sc) {
      const s = ctx.s, I = (window.AwsajTools2 || {}).ICON || {}, f = I[s.obj] || I.teddy, size0 = 170 * sc;
      const fill = s.col.o || s.colr || W2.COLN[W2.KIND_COL[s.obj] || 'brown'] || '#9c6b3f';
      return `<g data-obj="1" class="w4-pos${(ctx.sel || {}).obj ? ' sel' : ''}"><rect class="w2-hit" x="${x - size0 / 2 - 8}" y="${y - size0 - 8}" width="${size0 + 16}" height="${size0 + 16}" rx="18"/>` +
        `<svg class="w2-pic" x="${x - size0 / 2}" y="${y - size0}" width="${size0}" height="${size0}" viewBox="0 0 100 100" overflow="visible">${f ? f(fill) : ''}</svg></g>`;
    },
    table(ctx) {
      const c = ctx.s.col.t, st = c ? ` style="fill:${c}"` : '', hi = (ctx.sel || {}).table ? ' hi' : '';
      return `<g data-table="1"><rect class="w4-top${hi}" x="${TB.x0}" y="${TB.top}" width="${TB.x1 - TB.x0}" height="26" rx="6"${st}/>` +
        `<rect class="w4-leg" x="${TB.x0 + 14}" y="${TB.top + 26}" width="24" height="${TB.floor - TB.top - 26}"${st}/><rect class="w4-leg" x="${TB.x1 - 38}" y="${TB.top + 26}" width="24" height="${TB.floor - TB.top - 26}"${st}/></g>`;
    },
    draw(ctx) {
      const { s, v } = ctx, sp = SPOTS[s.spot], sel = ctx.sel || {};
      let g = `<rect class="w4-sky" x="0" y="0" width="${W}" height="${TB.floor}"/><rect class="w4-floor" x="0" y="${TB.floor}" width="${W}" height="${H - TB.floor}"/>`;
      ORDER.forEach(k => { if (k === s.spot) return; const p = SPOTS[k], r = 34 * p.s + 6;
        g += `<g data-spot="${k}"><circle class="w4-spot${sel.spot === k ? ' hi' : ''}" cx="${p.x}" cy="${p.y - 70 * p.s}" r="${Math.max(r, 32)}"/></g>`; });
      const o = this.objSVG(ctx, sp.x, sp.y, sp.s), t = this.table(ctx);
      g += sp.back ? o + t : t + o;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="A ${esc(nm(s.obj))} and a table">${g}</svg>`;
      size(ctx, W, H);
    },
    put(ctx, k) { const s = ctx.s; if (s.spot === k) return false; s.spot = k; if (s.hide) s.rev.w = false; },
    nearest(p) { let best = null, bd = 1e9; ORDER.forEach(k => { const q = SPOTS[k], d = Math.hypot(p[0] - q.x, p[1] - (q.y - 70 * q.s)); if (d < bd) { bd = d; best = k; } }); return best; },
    parts: '[data-obj], [data-spot], [data-table]',
    partLabel: (ctx, el) => el.dataset.obj ? 'The ' + nm(ctx.s.obj) : el.dataset.spot ? 'A place' : 'The table',
    part(ctx, el) { const o = el.closest && el.closest('.wyt [data-obj], .wyt [data-table]'); return o ? (o.dataset.obj ? 'o' : 't') : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (id !== 'o' && id !== 't') return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a dashed circle puts the picture there, the table puts it on the table, the
    // picture shows its word (tap again: the word is ? again)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const o = el.closest && el.closest('[data-obj]'), sp = el.closest && el.closest('[data-spot]'), t = el.closest && el.closest('[data-table]');
      if (sp) return ctx.act(() => this.put(ctx, sp.dataset.spot));
      if (t) { if (s.spot === 'on') return this.say(ctx); return ctx.act(() => this.put(ctx, 'on')); }
      if (o) { const on = ctx.shown('w'); ctx.act(() => { s.rev.w = !on; if (on) s.all = false; }); if (!on) this.say(ctx); }
    },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => el.closest && el.closest('[data-obj]') ? { o: 1 } : null,
        over: (ref, p) => { const k = this.nearest(p); v.box.querySelectorAll('.w4-spot').forEach(c => c.classList.toggle('hi', c.parentNode.dataset.spot === k)); return { text: ctx.s.hide && !ctx.shown('w') ? 'Put it here' : SPOTS[k].w + ' the table', go: true }; },
        drop: (ref, p) => { const k = this.nearest(p); if (!ctx.act(() => this.put(ctx, k))) ctx.draw(); },
        noRing: () => true,
      });
    },
    spotC(ctx, k) { const p = SPOTS[k]; return P2S(ctx, p.x, p.y - 70 * p.s); },
    help: [
      { demo: 'drag', say: 'Drag the picture to a new place.', show: ctx => ({ pts: [def.spotC(ctx, ctx.s.spot), def.spotC(ctx, ctx.s.spot === 'on' ? 'next' : 'on')] }) },
      { demo: 'tap', say: 'Tap a dashed circle to put the picture there.', show: ctx => ({ tap: true, pts: [def.spotC(ctx, ctx.s.spot === 'above' ? 'far' : 'above')] }) },
      { demo: 'tap', say: 'Tap the table to put the picture on it.', show: ctx => ({ tap: true, pts: [P2S(ctx, (TB.x0 + TB.x1) / 2, TB.top + 12)] }) },
      { demo: 'field', say: 'Say where it is. Tap the ? to check the word.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="w"]')] }) },
    ],
    tips: ['Move the picture and ask "Where is the teddy?" Students answer in a full sentence.',
      'In the gear, set the word to ? after each move, so students say it first; tap the ? to check.',
      'In front of and behind: the picture grows or hides behind the table, like real life.',
      'Ask a student to give directions: "Put the ball under the table."'],
    coach: [
      { at: ctx => { const p = def.spotC(ctx, ctx.s.spot); return p && { left: p[0] - 50, top: p[1] - 60, right: p[0] + 50, bottom: p[1] + 60, width: 100, height: 120 }; }, say: 'Drag the picture to a new place.', side: 'left' },
      { at: ctx => { const p = def.spotC(ctx, 'above'); return p && { left: p[0] - 36, top: p[1] - 36, right: p[0] + 36, bottom: p[1] + 36, width: 72, height: 72 }; }, say: 'Tap a dashed circle to put it there.', side: 'right' },
      HELPBTN],
    SPOTS,
  };
  TK.define(def);
})();
